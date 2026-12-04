"""Mass spectrometry from the sample tube to a sequence and a detection limit.

Colour map from the reference: blue apparatus, grey neutral material, purple
electric field and collision gas, yellow measured signal, teal and amber
contrasting ions, gold the target. Beads are schematic tokens.
"""
from bp_parts import *
from bp_style import EndCard


PURPLE = "#B58CD9"
AMBER = "#F29E4C"
CABINET = "#233C54"
SCREEN = "#172A3C"
WINDOW = "#1E3045"
METAL = "#56768E"
SLATE = "#8B93A1"

QUESTION = "Same peak – how to tell them apart?"
QUESTION_STYLE = dict(y=2.94, size=42)
SHARED_MZ = 68
SHARED_COUNT = 8
# Mass, charge, schematic ion count, and colour.
ION_DATA = ((40, 2, 6, TEAL), (68, 1, 3, GOLD))
# Monoisotopic residue masses (Da), from the reference's y-ion calculation.
# Ordered from the peptide's C-terminus. Singly charged y ions add H₂O + H⁺.
RESIDUES = (("Lys", 128.09496, GOLD), ("Ala", 71.03711, AMBER), ("Gly", 57.02146, TEAL))
Y_ION_OFFSET = 19.01784


def xy(x, y):
    return np.array([x, y, 0.0])


def label(text, x, y, size=32, color=TEXT):
    return T(text, size, color).move_to(xy(x, y))


def panel(x, y, w, h, fill=CABINET, edge=METAL, radius=.22, stroke=2.5):
    return RoundedRectangle(width=w, height=h, corner_radius=radius,
                            stroke_color=edge, stroke_width=stroke,
                            fill_color=fill, fill_opacity=1).move_to(xy(x, y))


def bead(x, y, radius=.2, color=GOLD):
    body = Circle(radius=radius, color=color, stroke_width=2, fill_opacity=.86)
    glint = Dot(xy(-.29 * radius, .30 * radius), radius=.21 * radius,
                color=TEXT).set_opacity(.64)
    return VGroup(body, glint).move_to(xy(x, y))


def ion(kind, x, y, radius=.40, charge=1):
    color = {"hex": TEAL, "diamond": AMBER, "light": TEAL, "heavy": GOLD}[kind]
    if kind == "hex":
        body = RegularPolygon(6, radius=radius, color=color, fill_opacity=.88)
    elif kind == "diamond":
        body = Square(side_length=radius * 1.53, color=color, fill_opacity=.88).rotate(PI / 4)
    else:
        body = Circle(radius, color=color, fill_opacity=.88)
    marks = VGroup()
    for px in np.linspace(-.22, .22, 2) * radius if charge == 2 else [0]:
        center = xy(px, 0)
        half = radius * (.17 if charge == 2 else .32)
        marks.add(Line(center + LEFT * half, center + RIGHT * half, color=BG, stroke_width=3.5),
                  Line(center + DOWN * half, center + UP * half, color=BG, stroke_width=3.5))
    return VGroup(body, marks).move_to(xy(x, y))


def tube(x, y, w, h, liquid=.55):
    shell = panel(x, y, w, h, WINDOW, BLUE, min(.25, w / 3))
    level = Rectangle(width=w - .14, height=h * liquid, stroke_width=0,
                      fill_color=BLUE, fill_opacity=.26)
    level.move_to(xy(x, y - h / 2 + .075 + level.height / 2))
    rim = Line(xy(x - w * .4, y + h / 2 - .16), xy(x + w * .4, y + h / 2 - .16),
               color=BLUE, stroke_width=3)
    return VGroup(shell, level, rim)


def bench():
    """The same inlet, analyser chamber and detector at fixed coordinates."""
    cabinet = panel(0, -.10, 12.96, 5.12)
    inlet = panel(-5.46, .03, 1.43, 4.05, WINDOW, radius=.16, stroke=0)
    chamber = panel(-2.64, .03, 3.92, 4.05, WINDOW, radius=.16, stroke=0)
    detector = panel(3.16, .01, 6.12, 4.18, SCREEN, radius=.18)
    rail = Line(xy(-6.15, -2.36), xy(6.15, -2.36), color=METAL, stroke_width=3)
    return VGroup(cabinet, inlet, chamber, detector, rail)


def stages():
    rails = VGroup()
    for x, w, color in [(-4.34, .94, BLUE), (-3.12, 1.08, PURPLE), (-1.72, .91, BLUE)]:
        for y, flip in [(1.45, -1), (-1.45, 1)]:
            rail = VMobject(stroke_color=color, stroke_width=5)
            rail.set_points_as_corners([xy(x, y + flip * .24), xy(x, y),
                                       xy(x + w, y), xy(x + w, y + flip * .24)])
            rails.add(rail)
    return rails


def lc_column():
    return tube(-5.46, .16, .75, 3.20, .82)


def scope():
    return scope_tag("Schematic", size=28, color=TEXT)


def spectrum(xr=(0, 100), yr=(0, 10), box=(.58, 5.87, -1.51, 1.56), xticks=()):
    return Plot(box=box, xr=xr, yr=yr, xticks=xticks, color=GREY)


def ion_source_label():
    return label("Ion source", -5.46, 2.92, 37, BLUE)


def detector_axis_labels():
    return VGroup(label("Mass-to-charge", 3.25, -1.80, 29),
                  label("Ion count", 1.74, 1.75, 28))


def detector_focus():
    world = bench()
    world[1].set_opacity(0)
    world[2].set_opacity(0)
    world[3].stretch_to_fit_width(12.05).stretch_to_fit_height(4.82).move_to(xy(0, .03))
    return world


def sticks(plot, data, width=14):
    """Draw count sticks at the supplied mass-to-charge values."""
    return VGroup(*(Line(plot.pt(mz, 0), plot.pt(mz, height),
                         stroke_color=color, stroke_width=width)
                    for mz, height, color in data))


def draw_sticks(bars, lag=.28):
    return LaggedStart(*(Create(bar) for bar in bars), lag_ratio=lag)


def cloud(n, x, y, w, h, colors, seed, radii=(.12, .24)):
    rng = np.random.default_rng(seed)
    group = VGroup()
    for i in range(n):
        dot = bead(x + rng.uniform(-w, w), y + rng.uniform(-h, h),
                   rng.uniform(*radii), colors[i % len(colors)])
        bob(dot, amp=.14 + .04 * (i % 3), speed=1.0 + .18 * (i % 4), seed=i)
        group.add(dot)
    return group


def inlet_bead():
    return bead(-5.04, .08, .24, GOLD)


def bead_chain(colors, radius=.19):
    return VGroup(*(bead(0, 0, radius, color) for color in colors)).arrange(RIGHT, buff=.045)


def limit_world():
    plot = spectrum()
    return plot, plot.hline(4.6, color=TEXT)


def shared_pair():
    return VGroup(ion("hex", 3.50, 1.13), ion("diamond", 4.85, 1.13))


def shared_peak(plot, count=SHARED_COUNT, width=22):
    return sticks(plot, [(SHARED_MZ, count, YELLOW)], width)[0]


def peak_bracket(plot):
    x = plot.pt(SHARED_MZ, 0)[0]
    return VMobject(stroke_color=YELLOW, stroke_width=2.5).set_points_as_corners(
        [xy(x - .21, .74), xy(x - .42, .74), xy(x - .42, -1.30), xy(x - .21, -1.30)])


def predict_world():
    plot = spectrum()
    return VGroup(bench(), plot, shared_peak(plot), shared_pair(), scope(), detector_axis_labels())


class S01Hook(SpokenScene):
    def construct(self):
        sample = tube(-2.57, -.08, 4.90, 5.25, .73)
        extract = cloud(31, -2.57, -.44, 1.94, 1.42,
                        [TEAL, BLUE, GREY, PURPLE, AMBER], 8)
        target = bead(-2.57, .44, .47).set_z_index(1)
        bob(target, .19, 1.7)
        pulse(target[0], 4, 2.2, 2.4)
        question = label("?", -2.57, 3.12, 67, GOLD)
        self.add(sample, extract, target, scope())
        self.at("holds thousands", lead=.52)
        self.play(FadeIn(question), run_time=.45)
        self.at("Which one")
        self.play(question.animate.scale(1.11), rate_func=there_and_back, run_time=1.7)

        self.at("An enzyme assay", lead=.45)
        activity_value = ValueTracker(.08)
        activity = dial(activity_value, xy(3.25, -.12), radius=1.44,
                        label="Activity", color=GREEN)
        # This qualitative assay has no numerical reading.
        activity.remove(activity[3])
        self.play(FadeIn(activity), run_time=.48)
        self.play(activity_value.animate.set_value(.81), rate_func=linear, run_time=2.35)

        self.at("A gel sorts", lead=.45)
        gel = panel(3.30, -.16, 2.72, 4.67, WINDOW, BLUE)
        bands = VGroup(*(RoundedRectangle(width=w, height=.18, corner_radius=.055,
                        stroke_width=0, fill_color=c, fill_opacity=1).move_to(xy(3.30, y))
                        for w, y, c in [(1.82, 1.57, PURPLE), (1.35, 1.22, BLUE),
                                        (1.55, .87, GOLD), (1.07, .52, TEAL)]))
        self.play(FadeOut(activity), FadeIn(gel), FadeIn(bands), run_time=.42)
        self.play(*(b.animate.move_to(xy(3.30, y)) for b, y in zip(bands, [.98, .25, -.56, -1.74])),
                  run_time=1.92, rate_func=linear)
        self.at("Neither names")
        gel_question = label("?", 5.41, -.56, 62, GOLD)
        self.play(swap(question, gel_question, run_time=.56))
        pulse(bands[2], 2, 1.1, 2.7).set_stroke(GOLD)

        self.at("Mass spectrometry", lead=.5)
        extract.clear_updaters(recursive=True)
        target.clear_updaters(recursive=True)
        bands.clear_updaters(recursive=True)
        instrument = bench()
        self.play(FadeOut(gel_question), run_time=.23)
        self.play(FadeOut(extract), FadeOut(sample),
                  FadeOut(bands), FadeIn(instrument),
                  gel.animate.become(instrument[1].copy()),
                  target.animate.move_to(xy(-5.46, .36)).scale(.52), run_time=1.18)
        self.remove(gel)
        self.bring_to_front(target)
        self.play(target.animate.move_to(inlet_bead()), run_time=1.15)
        self.finish()


class S02Title(TitleCard):
    LESSON = "Mass Spectrometry"
    TITLE = "Weighing Molecules to Name Them"

    def construct(self):
        instrument = bench()
        sample = inlet_bead()
        title = T(self.TITLE, 51, font=TITLE_FONT).move_to(xy(0, .5))
        lesson = label(self.LESSON, 0, -.48, 31, BLUE)
        self.add(instrument, sample, scope())
        self.play(instrument.animate.set_opacity(.10), sample.animate.shift(DOWN * .45),
                  run_time=.22)
        self.play(FadeIn(title), FadeIn(lesson), sample.animate.shift(RIGHT * .29),
                  run_time=.43)
        self.wait(.76)
        self.play(FadeOut(title), FadeOut(lesson), run_time=.27)
        self.play(Transform(instrument, bench()), sample.animate.move_to(inlet_bead()),
                  run_time=.32)


class S03Source(SpokenScene):
    def construct(self):
        sample = inlet_bead()
        plates = VGroup(*(Line(xy(-4.33, y), xy(-.90, y), color=PURPLE, stroke_width=7)
                         for y in (-1.4, 1.44)))
        for plate in plates:
            pulse(plate, 7, 2, 2.8)
        self.add(bench(), scope(), sample)
        self.at("Electric fields")
        neutral = VGroup(*(bead(-4.37 - i * .43, .01 + (i % 2) * .33, .17, GREY)
                           for i in range(3)))
        self.play(FadeIn(plates), FadeIn(neutral), FadeOut(sample), run_time=.46)
        self.play(neutral.animate.shift(RIGHT * 1.36), run_time=1.35, rate_func=linear)
        no_push = label("No charge, no push", -2.73, 2.91, 34)
        self.play(FadeIn(no_push), neutral.animate.shift(RIGHT * 1.52),
                  run_time=1.17, rate_func=linear)
        self.at("first enters an ion source", lead=.55)
        plates.clear_updaters(recursive=True)
        nozzle = Polygon(xy(-5.93, .31), xy(-5.16, .17), xy(-5.16, -.19), xy(-5.93, -.31),
                         color=BLUE, fill_color=METAL, fill_opacity=1)
        source_tag = ion_source_label()
        self.play(FadeOut(plates), FadeOut(neutral),
                  FadeIn(nozzle, shift=RIGHT * .28),
                  swap(no_push, source_tag, run_time=.72), run_time=.72)

        self.at("Electrospray", lead=.72)
        spray = VGroup(*(ion("heavy", -4.84, 0, .115 + .017 * (i % 3))
                         for i in range(8)))
        positions = [xy(-4.22 + j * .49, y) for j, y in
                     [(0, .20), (1, -.28), (1, .57), (2, -.67),
                      (3, .92), (4, -.90), (6, .47), (7, -.63)]]
        self.play(LaggedStart(*(FadeIn(d, scale=.3) for d in spray), lag_ratio=.14),
                  run_time=.50)
        source_label = label("Electrospray", -2.16, 2.92, 38, BLUE)
        self.play(*(d.animate.move_to(p) for d, p in zip(spray, positions)),
                  FadeIn(source_label, run_time=.62), run_time=1.6, rate_func=linear)
        self.at("leaving proteins and peptides", lead=.58)
        protein = bead_chain([GOLD, TEAL, BLUE, PURPLE, AMBER], .23).move_to(xy(-3.27, .38))
        peptide = bead_chain([GOLD, TEAL], .23).move_to(xy(-3.33, -.45))
        self.play(FadeIn(protein, shift=RIGHT * .30), FadeIn(peptide, shift=RIGHT * .36),
                  FadeOut(spray), run_time=.49)
        protein_tag = label("Protein", -3.25, 1.30, 28, TEXT)
        peptide_tag = label("Peptide", -3.25, -1.56, 28, TEXT)
        self.play(FadeIn(protein_tag), FadeIn(peptide_tag),
                  protein.animate.shift(RIGHT * .79 + UP * .16),
                  peptide.animate.shift(RIGHT * .65 + DOWN * .12), run_time=1.55)

        self.at("MALDI", lead=.48)
        matrix = panel(-4.02, -1.18, 2.35, .23, METAL, BLUE, .07)
        crystals = VGroup(*(Square(side_length=.22 + .06 * (i % 3), color=PURPLE,
                                   fill_opacity=.78).rotate(PI / 4 + i * .32)
                            .move_to(xy(-4.89 + .29 * i, -.98 + .07 * (i % 2)))
                            for i in range(7)))
        self.play(FadeOut(nozzle), FadeOut(source_label), FadeOut(protein), FadeOut(peptide),
                  FadeOut(protein_tag), FadeOut(peptide_tag),
                  FadeIn(matrix), FadeIn(crystals), run_time=.49)
        maldi = label("MALDI", -3.20, 2.92, 39, BLUE)
        self.play(FadeIn(maldi), run_time=.55)
        self.at("laser pulse", lead=.45)
        beam = Line(xy(-5.42, 1.30), xy(-4.30, -.85), color=PURPLE, stroke_width=11)
        flash = Circle(radius=.43, color=PURPLE, stroke_width=8).move_to(xy(-4.30, -.85))
        lifted = VGroup(ion("light", -4.27, -.83, .30, 2), ion("heavy", -4.81, -.83, .34))
        self.play(ShowPassingFlash(beam, time_width=.85), ShowPassingFlash(flash),
                  FadeIn(lifted), run_time=.62)
        self.play(lifted[0].animate.become(ion("light", -4.53, -.48, .46, 2)),
                  lifted[1].animate.become(ion("heavy", -4.53, .70, .51)),
                  FadeOut(matrix), FadeOut(crystals), FadeOut(maldi), run_time=1.83)
        self.finish()


def field_path(x, y, mass, charge, t0, t1):
    # At fixed field and longitudinal speed, transverse deflection ∝ (q/m)t².
    return ParametricFunction(lambda t: xy(x + 2.73 * t, y - 14.0 * charge / mass * t**2),
                              t_range=[t0, t1, .025], color=PURPLE, stroke_width=3)


class S04Sort(SpokenScene):
    def construct(self):
        light = ion("light", -4.53, -.48, .46, 2)
        heavy = ion("heavy", -4.53, .70, .51)
        self.add(bench(), light, heavy, scope(), ion_source_label())
        self.at("molecules are ions", lead=.50)
        ions_tag = label("Ions", -2.68, 2.92, 38, BLUE)
        self.play(FadeIn(ions_tag), light.animate.shift(RIGHT * .61),
                  heavy.animate.shift(RIGHT * .61), run_time=1.86, rate_func=linear)

        self.at("An analyzer sorts", lead=.45)
        analyser_tag = label("Analyser", -2.64, 2.92, 37, BLUE)
        plates = VGroup(*(Line(xy(-4.32, y), xy(-.89, y), color=PURPLE, stroke_width=6)
                         for y in (-1.80, 1.35)))
        self.play(Create(plates), swap(ions_tag, analyser_tag, run_time=.56),
                  light.animate.shift(RIGHT * .24), heavy.animate.shift(RIGHT * .24),
                  run_time=1.55, rate_func=linear)
        origins = [(-3.68, -.48, *ION_DATA[0][:2]), (-3.68, .70, *ION_DATA[1][:2])]
        first = [field_path(*args, 0, .46) for args in origins]
        second = [field_path(*args, .46, 1) for args in origins]
        self.at("mass divided by")
        formula = label("mass / charge", -2.65, 1.73, 32, BLUE)
        self.play(FadeIn(formula, run_time=.56),
                  *(Create(p) for p in first),
                  MoveAlongPath(light, first[0]), MoveAlongPath(heavy, first[1]), run_time=3.54,
                  rate_func=linear)
        self.at("More charge pushes")
        self.play(*(Create(p) for p in second),
                  MoveAlongPath(light, second[0]), MoveAlongPath(heavy, second[1]),
                  run_time=2.94, rate_func=linear)

        self.at("A detector counts", lead=.45)
        clock = ValueTracker(0)
        interval, transit = .20, .52
        flight_times = []
        packets = VGroup()
        ions = [light, heavy]
        all_counts = [n for _, _, n, _ in ION_DATA]
        for i in range(max(all_counts)):
            for stream, (_, q, count, _) in enumerate(ION_DATA):
                if i >= count:
                    continue
                start = ions[stream].get_center()
                end = xy(.76, start[1] + (.46 if stream == 0 else .09))
                departure = interval * len(flight_times)
                flight_times.append(departure + transit)
                arriving = ion("light" if stream == 0 else "heavy", *start[:2], .115, q)

                def advance(mob, start=start, end=end, departure=departure):
                    fraction = (clock.get_value() - departure) / transit
                    mob.move_to(interpolate(start, end, np.clip(fraction, 0, 1)))
                    opacity = min(1, fraction * 6, (1 - fraction) * 7)
                    mob.set_opacity(max(0, opacity))

                arriving.add_updater(advance, call_updater=True)
                packets.add(arriving)
        count_arrivals = lambda: float(np.searchsorted(flight_times, clock.get_value(), side="right"))
        readout = Readout([("Ion count", count_arrivals, "{:02.0f}", TEXT)],
                          at=xy(3.22, .13), size=34, widest=[sum(all_counts)])
        detector_tag = label("Detector", 3.16, 2.92, 37, BLUE)
        self.play(FadeIn(readout), FadeOut(formula), FadeIn(detector_tag), run_time=.30)
        self.add(packets)
        self.play(clock.animate.set_value(flight_times[-1] + .06),
                  FadeOut(light), FadeOut(heavy), FadeOut(VGroup(plates, *first, *second)),
                  run_time=2.29, rate_func=linear)
        self.remove(packets)

        self.at("tally is drawn", lead=.32)
        plot = spectrum()
        bars = sticks(plot, [(m / q, n, c) for m, q, n, c in ION_DATA], 16)
        self.play(FadeOut(readout), run_time=.33)
        self.play(Create(plot.axes), draw_sticks(bars), run_time=1.26)
        x_label, y_label = detector_axis_labels()
        self.at("along the bottom", lead=.38)
        self.play(FadeIn(x_label), run_time=.44)
        self.at("ion counts up", lead=.48)
        self.play(FadeIn(y_label), run_time=.64)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        plot = spectrum()
        old = sticks(plot, [(m / q, n, c) for m, q, n, c in ION_DATA], 16)
        self.add(bench(), scope(), plot, old, detector_axis_labels())
        self.at("A peak is")
        bracket = peak_bracket(plot)
        height = ValueTracker(ION_DATA[1][2])
        bar = always_redraw(lambda: shared_peak(plot, height.get_value()))
        self.play(FadeOut(old), FadeIn(bar), run_time=.48)
        # Each incoming icon adds one count to the same bin.
        for i in range(3):
            particle = ion("heavy", -1.15, .25 - .21 * i, .17)
            self.add(particle)
            self.play(particle.animate.move_to(plot.pt(SHARED_MZ, height.get_value())),
                      run_time=.73, rate_func=linear)
            self.remove(particle)
            self.play(height.animate.increment_value(1), run_time=.16)
        peak_tag = label("Peak = ions of one mass-to-charge", 1.35, 2.93, 34, YELLOW)
        self.play(Create(bracket), FadeIn(peak_tag), run_time=.64)

        self.at("Suppose two different", lead=.35)
        pair = shared_pair()
        pair[0].move_to(xy(-3.94, .57))
        pair[1].move_to(xy(-3.94, -.47))
        self.play(FadeIn(pair), FadeOut(bracket), FadeOut(peak_tag), run_time=.55)
        same_mass = label("Same mass", -2.63, 2.95, 37)
        self.at("the same mass", lead=.55)
        self.play(FadeIn(same_mass), pair.animate.shift(RIGHT * 1.30), run_time=1.45)

        self.at("They pile into", lead=.55)
        dest = shared_pair()
        self.play(FadeOut(same_mass), *(m.animate.move_to(p) for m, p in zip(pair, dest)),
                  height.animate.set_value(SHARED_COUNT), run_time=2.16)
        self.remove(bar)
        self.add(shared_peak(plot))
        self.at("How could the instrument", lead=.45)
        self.play(FadeIn(question_card(QUESTION, **QUESTION_STYLE)), run_time=.70)
        self.finish()


class S06Pause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_STYLE
    SECONDS = 4.5

    def backdrop(self):
        return predict_world()

    def construct(self):
        world = self.backdrop()
        self.add(world, question_card(self.QUESTION, **self.CARD))
        for shape in world[3]:
            pulse(shape[0], 4, 1.4, 2.2)
        track = Line(xy(-4.8, -3.25), xy(3.5, -3.25), color=METAL, stroke_width=12)
        timer = track.copy().set_stroke(GOLD, 12)
        self.add(track)
        self.play(Create(timer), rate_func=linear, run_time=self.SECONDS)


class S07Tandem(SpokenScene):
    def construct(self):
        world = predict_world()
        pair = world[3]
        question = question_card(QUESTION, **QUESTION_STYLE)
        self.add(*world, question)
        self.at("Break them")
        self.play(FadeOut(question), FadeOut(world[2]), run_time=.48)
        self.play(pair[0].animate.move_to(xy(-5.43, .46)),
                  pair[1].animate.move_to(xy(-5.43, -.51)), run_time=1.90)

        self.at("A tandem instrument", lead=.42)
        rails = stages()
        self.play(LaggedStart(*(Create(r) for r in (rails[0], rails[1], rails[4], rails[5], rails[2], rails[3])),
                              lag_ratio=.31), run_time=2.68)
        title = label("Tandem MS", -2.68, 2.94, 41, BLUE)
        self.play(FadeIn(title), pair.animate.shift(RIGHT * .91), run_time=2.64)

        self.at("The first passes", lead=.40)
        gate = Line(xy(-3.33, -.96), xy(-3.33, .96), color=BLUE, stroke_width=5)
        other = VGroup(bead(-4.45, .97, .16, GREY), bead(-4.45, -.96, .16, GREY))
        first = label("Stage 1", -3.92, -3.03, 30, BLUE)
        self.play(Create(gate), FadeIn(other), FadeIn(first), run_time=.40)
        self.play(pair.animate.shift(RIGHT * 1.00), other.animate.shift(RIGHT * .81),
                  run_time=1.04, rate_func=linear)
        self.play(FadeOut(other, shift=LEFT * .49), FadeOut(gate),
                  pair.animate.shift(RIGHT * .93), run_time=1.18)

        self.at("ions hit gas", lead=.50)
        gas = cloud(7, -2.56, 0, .37, 1.0, [PURPLE], 37, (.068, .115))
        collision = label("Collision cell", -2.60, -3.03, 30, PURPLE)
        self.play(FadeIn(gas), swap(first, collision, run_time=.51), run_time=.56)
        self.play(gas.animate.shift(RIGHT * .13), run_time=.76)
        # Illustrative fragment patterns, with three teal and two amber shards.
        fragments_data = [(23, 5, TEAL), (49, 8, TEAL), (76, 6, TEAL),
                          (34, 7, AMBER), (71, 8.4, AMBER)]
        shards = VGroup(*(Triangle(color=c, fill_opacity=.9, stroke_width=1)
                          .rotate(.88 * i).scale(.19 + .03 * (i % 3))
                          .move_to(pair[0 if c == TEAL else 1])
                          for i, (_, _, c) in enumerate(fragments_data)))
        centers = [xy(x, y) for x, y in [(-2.12, .95), (-1.81, .55), (-2.01, .12),
                                         (-1.80, -.40), (-2.08, -.93)]]
        gas.clear_updaters(recursive=True)
        self.play(FadeOut(pair), FadeIn(shards), run_time=.27)
        self.play(*(s.animate.move_to(pos) for s, pos in zip(shards, centers)),
                  FadeOut(gas), run_time=1.04)

        self.at("The second analyzer", lead=.45)
        second = label("Stage 2", -1.20, -3.03, 30, BLUE)
        left = spectrum(box=(.68, 3.02, -1.51, 1.56))
        right = spectrum(box=(3.59, 5.87, -1.51, 1.56))
        teal_bars = sticks(left, fragments_data[:3], 13)
        amber_bars = sticks(right, fragments_data[3:], 13)
        self.play(swap(collision, second, run_time=.58), FadeOut(world[1]), FadeOut(world[5]),
                  *(s.animate.move_to(xy(-.89, y)) for s, y in zip(shards, [.91, .51, .12, -.38, -.83])),
                  run_time=1.07)
        self.play(FadeOut(shards, shift=RIGHT*.44), Create(left.axes), Create(right.axes),
                  run_time=.65)
        self.play(draw_sticks(teal_bars), draw_sticks(amber_bars), run_time=1.59)

        self.at("Two molecules of equal")
        spectra_tag = label("Schematic fragment spectra", 3.15, 2.94, 32)
        self.play(FadeOut(title), FadeIn(spectra_tag), run_time=.59)
        for i, bar in enumerate([*teal_bars, *amber_bars]):
            pulse(bar, 13, 2.0, 1.55 + .25 * i)
        self.play(LaggedStart(*(Indicate(bar, scale_factor=1.04, color=bar.get_color())
                                for bar in [*teal_bars, *amber_bars]), lag_ratio=.57),
                  run_time=2.64)
        self.finish()


def scissors(x, y):
    handles = VGroup(*(Circle(radius=.12, stroke_width=3, color=BLUE).move_to(xy(x + dx, y + .20))
                       for dx in (-.19, .19)))
    blades = VGroup(*(Line(xy(x + dx, y + .10), xy(x - dx * 1.3, y - .37),
                           color=TEXT, stroke_width=4) for dx in (-.15, .15)))
    return VGroup(handles, blades)


def gap_bracket(x1, x2, y, color):
    return VMobject(stroke_color=color, stroke_width=3).set_points_as_corners(
        [xy(x1, y - .12), xy(x1, y), xy(x2, y), xy(x2, y - .12)])


class S08Sequencing(SpokenScene):
    def construct(self):
        colors = [color for _, _, color in RESIDUES]
        masses = np.cumsum([mass for _, mass, _ in RESIDUES]) + Y_ION_OFFSET
        # Read from the intact precursor to y₂ and y₁, with ticks showing the direction.
        plot = spectrum(xr=(303, 111), xticks=(300, 120))
        rails = stages()
        peptide = bead_chain(colors[::-1], .23)
        head = bead_chain([GREY, BLUE, GOLD], .23)
        tail = bead_chain([PURPLE, GREY, BLUE], .23)
        protein = VGroup(head, peptide, tail).arrange(RIGHT, buff=.12).move_to(xy(-2.89, .29))
        self.add(bench(), rails, scope())
        self.at("The same move")
        self.play(FadeIn(protein, shift=RIGHT * .73), FadeIn(plot), run_time=1.08)
        self.play(protein.animate.shift(DOWN * .21), run_time=1.37)

        self.at("The enzyme trypsin", lead=.36)
        shears = VGroup(scissors((head.get_right()[0]+peptide.get_left()[0])/2, 1.03),
                        scissors((peptide.get_right()[0]+tail.get_left()[0])/2, 1.03))
        trypsin = label("Trypsin", -2.82, 2.94, 38, BLUE)
        self.play(FadeIn(shears), FadeIn(trypsin), run_time=.57)
        self.at("cuts a protein", lead=.22)
        self.play(shears.animate.shift(DOWN * .36), run_time=.48)
        self.play(FadeOut(shears), head.animate.shift(UP * .50), tail.animate.shift(DOWN * .53),
                  run_time=.85)
        peptides_tag = label("Peptides", -2.82, 2.94, 38, BLUE)
        self.play(swap(trypsin, peptides_tag, run_time=.62))

        self.at("One peptide ion", lead=.47)
        precursor = label("Selected peptide (precursor)", -3.1, 2.94, 33, BLUE)
        self.play(FadeOut(head), FadeOut(tail), peptide.animate.move_to(xy(-3.84, .01)),
                  swap(peptides_tag, precursor, run_time=.79), run_time=.94)
        halo = SurroundingRectangle(peptide, buff=.14, color=BLUE, stroke_width=2.5, corner_radius=.1)
        self.play(Create(halo), run_time=.43)
        self.at("broken into a ladder", lead=.35)
        self.play(FadeOut(halo), peptide.animate.move_to(xy(-2.53, .63)), run_time=.65)
        pieces = VGroup(*(bead_chain(colors[:n][::-1], .20).move_to(xy(-2.49, y))
                          for n, y in [(2, -.04), (1, -.71)]))
        self.play(LaggedStart(*(FadeIn(p, shift=DOWN * .16) for p in pieces), lag_ratio=.53),
                  run_time=.98)

        self.at("Each rung is", lead=.50)
        all_pieces = [peptide, *pieces]
        order = [2, 1, 0]
        ys = [7.4, 6.9, 6.0]
        bars = sticks(plot, [(masses[j], h, YELLOW) for j, h in zip(order, ys)], 15)
        destinations = [plot.pt(masses[j], h) + UP * .30 for j, h in zip(order, ys)]
        self.play(FadeOut(precursor), *(p.animate.scale(.73).move_to(pos) for p, pos in zip(all_pieces, destinations)),
                  draw_sticks(bars), run_time=1.98)
        axis = detector_axis_labels()
        self.play(FadeIn(axis), run_time=.44)

        self.at("the gap's mass", lead=.60)
        gap_title = label("Mass gap = one amino acid", -3.09, 2.93, 33)
        xs = [plot.pt(masses[j], 0)[0] for j in order]
        gaps = VGroup(gap_bracket(xs[0], xs[1], 2.68, colors[2]),
                      gap_bracket(xs[1], xs[2], 2.68, colors[1]))
        gap_labels = VGroup(*(label(f"{RESIDUES[j][1]:.2f} Da", (a+b)/2, 3.02, 28, colors[j])
                              for j, a, b in [(2, xs[0], xs[1]), (1, xs[1], xs[2])]))
        one_bead = label(f"{masses[0]:.2f} m/z", xs[2], 1.51, 28, colors[0])
        peak_leader = Line(xy(xs[2], all_pieces[-1].get_top()[1] + .08),
                           one_bead.get_bottom() + DOWN * .08, color=colors[0], stroke_width=2.5)
        sequence = VGroup(*(bead(x, .50, .29, colors[j]) for x, j in zip((-4.04, -3.04, -2.04), order)))
        names = VGroup(*(label(RESIDUES[j][0], x, -.13, 30, colors[j])
                         for x, j in zip((-4.04, -3.04, -2.04), order)))
        self.play(FadeIn(gap_title), Create(gaps[0]), run_time=.53)
        self.play(FadeIn(gap_labels[0]), FadeIn(sequence[0]), FadeIn(names[0]), run_time=.51)
        self.play(Create(gaps[1]), FadeIn(gap_labels[1]), run_time=.57)
        self.play(FadeIn(sequence[1]), FadeIn(names[1]), run_time=.51)
        self.play(FadeIn(one_bead), Create(peak_leader),
                  FadeIn(sequence[2]), FadeIn(names[2]), run_time=.73)

        self.at("and isoleucin weigh", lead=.76)
        twins = VGroup(bead(-3.95, .40, .54, TEAL), bead(-1.78, .40, .54, TEAL))
        names2 = VGroup(label("Leucine", -3.95, -.53, 32),
                        label("Isoleucine", -1.78, -.53, 32))
        equal = label("Same mass", -2.86, 2.93, 39)
        self.play(FadeOut(sequence), FadeOut(names), FadeOut(gap_title),
                  FadeOut(gap_labels), FadeOut(gaps), FadeOut(one_bead), FadeOut(peak_leader),
                  FadeOut(bars), FadeOut(VGroup(*all_pieces)), FadeOut(axis), FadeOut(plot),
                  run_time=.47)
        self.play(FadeIn(twins), run_time=.46)
        self.play(FadeIn(names2), FadeIn(equal), run_time=.60)
        for b in twins:
            bob(b, .16, 1.48)
            pulse(b[0], 4, 1.8, 2.15)
        self.finish()


class S09Scarcity(SpokenScene):
    def construct(self):
        plot = spectrum()
        albumin = cloud(26, -2.74, .04, 1.48, 1.39, [GREY], 42, (.12, .23))
        target = bead(-5.45, .05, .29)
        bob(target, .22, 1.71)
        self.add(bench(), plot, scope(), albumin, target)
        self.at("Fasting blood holds", lead=.36)
        insulin = label("Insulin", -5.27, 2.94, 37, GOLD)
        self.play(FadeIn(insulin), run_time=.46)
        self.at("a few tens", lead=.33)
        amount = label("Tens of picomolar", -4.33, -3.09, 31, GOLD)
        self.play(FadeIn(amount), run_time=.63)

        self.at("Albumin outnumbers", lead=.37)
        albumin_tag = label("Albumin", -2.45, 2.94, 37)
        ratio = label("Roughly 10 million to 1", -4.21, -3.09, 31)
        self.play(FadeIn(albumin_tag), swap(amount, ratio, run_time=.76), run_time=.76)
        self.at("a signal that weak", lead=.27)
        albumin.clear_updaters(recursive=True)
        target.clear_updaters(recursive=True)
        weak, crowded = sticks(plot, [(58, .30, GOLD), (59, 9.4, GREY)], 22)
        self.play(FadeOut(albumin, shift=RIGHT * .92), FadeOut(target, shift=RIGHT * 1.12),
                  run_time=.84)
        self.play(Create(weak), Create(crowded), run_time=1.21)

        self.at("Liquid chromatography", lead=.49)
        column = lc_column()
        outlet = VMobject(stroke_color=BLUE, stroke_width=3).set_points_as_corners(
            [xy(-5.46, -1.44), xy(-5.46, -1.67), xy(-4.70, -1.67)])
        chrom = label("Liquid chromatography", -3.56, 2.94, 37, BLUE)
        self.play(FadeOut(insulin), FadeOut(albumin_tag), FadeOut(ratio),
                  FadeOut(weak), FadeOut(crowded), FadeIn(column, shift=UP * .42), FadeIn(outlet),
                  run_time=.59)
        first = VGroup(*(bead(-5.46 + dx, 2.15 + dy, .115, GREY)
                         for dx, dy in [(-.16, .11), (.14, .15), (-.12, -.15)]))
        later = bead(-5.32, 2.04, .13, GOLD)
        self.play(FadeIn(chrom), FadeIn(first), FadeIn(later), run_time=.42)
        self.play(first.animate.shift(DOWN * .89), later.animate.shift(DOWN * .89),
                  run_time=.77, rate_func=linear)

        self.at("feeding the mixture", lead=.44)
        grey = sticks(plot, [(59, 8.6, GREY)], 21)[0]
        gold = sticks(plot, [(58, 7.6, GOLD)], 22)[0]
        outlet_path = [xy(-5.46, -1.67), xy(-4.70, -1.67), xy(-3.09, -.21)]
        first_path = VMobject().set_points_as_corners([first.get_center(), *outlet_path])
        self.play(MoveAlongPath(first, first_path),
                  later.animate.move_to(xy(-5.46, .16)), run_time=.78, rate_func=linear)
        self.play(FadeOut(first, shift=RIGHT * 1.2), Create(grey),
                  later.animate.shift(DOWN * 1.12), run_time=.66, rate_func=linear)
        later_path = VMobject().set_points_as_corners([later.get_center(), *outlet_path])
        self.play(FadeOut(grey), MoveAlongPath(later, later_path), run_time=.79, rate_func=linear)
        self.play(FadeOut(later, shift=RIGHT * 1.12), Create(gold),
                  FadeOut(outlet), FadeIn(label("Insulin", 3.27, 2.93, 34, GOLD)), run_time=1.02)
        self.finish()


class S10Limits(SpokenScene):
    def construct(self):
        full_bench = bench()
        column = lc_column()
        bench_plot = spectrum()
        prior = sticks(bench_plot, [(58, 7.6, GOLD)], 22)
        insulin = label("Insulin", 3.27, 2.93, 34, GOLD)
        self.add(full_bench, column, bench_plot, scope(), prior, insulin)
        self.at("A missing peak")
        plot = spectrum(box=(-5.15, 5.48, -1.76, 1.75))
        weak = sticks(plot, [(58, 2.9, GOLD)], 24)[0]
        self.play(Transform(full_bench, detector_focus()), Transform(bench_plot, plot),
                  Transform(prior, VGroup(weak)), FadeOut(column), FadeOut(insulin),
                  run_time=1.94)

        self.at("Every instrument has", lead=.40)
        floor = plot.hline(4.6, color=TEXT)
        floor.set_stroke(width=4.5)
        self.play(Create(floor), run_time=1.22)
        self.at("detection limit", lead=.10)
        limit = label("Detection limit", 2.93, 2.94, 40)
        self.play(FadeIn(limit), run_time=.53)
        self.at("the lowest level")
        small = sticks(plot, [(58, 1.28, GOLD)], 17)[0]
        self.play(Transform(prior, VGroup(small)), run_time=2.60, rate_func=linear)

        self.at("Not detected means", lead=.37)
        below = label("Below the limit, not zero", -3.38, 2.94, 31, GOLD)
        self.play(FadeIn(below), run_time=.54)
        noise = Line(plot.pt(57.5, .17), plot.pt(58.5, .17), color=GREY, stroke_width=4)
        self.play(Transform(prior, VGroup(noise)), run_time=1.66)
        self.play(FadeOut(prior), run_time=.62)

        self.at("the question is", lead=.43)
        question = question_card("What may this reading claim?", **QUESTION_STYLE)
        self.play(FadeOut(below), FadeOut(limit), run_time=.45)
        self.play(full_bench.animate.set_opacity(.58),
                  bench_plot.animate.set_opacity(.42), FadeIn(question), run_time=1.26)
        self.finish()


def vial():
    body = tube(0, 0, .62, 1.16, .48)
    cap = panel(0, .64, .62, .23, BLUE, BLUE, .06, 0)
    return VGroup(body, cap, bead(0, -.22, .12, GOLD))


def baseline_trace(plot):
    return Line(plot.pt(4, .38), plot.pt(98, .38), stroke_color=GREY, stroke_width=4)


class S11Drug(SpokenScene):
    def construct(self):
        plot, floor = limit_world()
        sample = vial().scale(1.72).move_to(xy(-3.08, .24))
        dose = label("Isoguvacine", -3.31, 2.93, 40, GOLD)
        amount = label("20 mg/kg", -2.57, -1.37, 37)
        self.add(bench(), lc_column(), plot, floor, scope())
        self.at("Male mice received")
        self.play(FadeIn(sample, shift=UP * .60), run_time=.89)
        self.at("the compound", lead=.35)
        self.play(FadeIn(dose), sample.animate.shift(DOWN * .22), run_time=.70)
        self.at("20 milligrams per", lead=.18)
        self.play(FadeIn(amount), sample.animate.move_to(xy(-4.34, .01)).scale(.72),
                  run_time=2.16)
        self.at("Liquid chromatography", lead=.42)
        method = label("Liquid chromatography", -3.48, 2.94, 36, BLUE)
        self.play(FadeOut(sample), FadeOut(amount),
                  swap(dose, method, run_time=.67), run_time=.67)
        self.at("mass spectrometry", lead=.38)
        self.play(Indicate(Dot(xy(-5.46, 1.18), radius=.13, color=GOLD),
                           color=GOLD, scale_factor=1.28, remover=True), run_time=.69)

        def read(name, detected):
            container = vial().move_to(xy(-4.51, 1.08))
            tag = label(name, 3.14, 2.92, 34)
            signal = (sticks(plot, [(63, 8.2, GOLD)], 19)[0] if detected
                      else baseline_trace(plot))
            self.play(FadeIn(container), FadeIn(tag), run_time=.19)
            self.play(container.animate.move_to(xy(-5.46, 1.31)).scale(.72), run_time=.23)
            self.play(FadeOut(container, shift=DOWN * .44), Create(signal), run_time=.29)
            return tag, signal

        self.at("detected it in", lead=.12)
        tag, signal = read("Blood", True)
        self.at("and liver", lead=.17)
        self.play(FadeOut(tag), FadeOut(signal), run_time=.18)
        tag, signal = read("Liver", True)
        self.at("but not in brain", lead=.15)
        self.play(FadeOut(tag), FadeOut(signal), run_time=.19)
        tag, signal = read("Brain", False)
        self.at("or cerebrospinal fluid", lead=.12)
        self.play(FadeOut(tag), FadeOut(signal), run_time=.19)
        tag, signal = read("Cerebrospinal fluid", False)
        absent = label("Not detected", -2.60, -.38, 34, GOLD)
        self.play(FadeIn(absent), run_time=.56)

        self.at("The limits were", lead=.38)
        limit_title = label("Detection limits", 3.20, 2.93, 36)
        self.play(swap(tag, limit_title, run_time=.70), run_time=.70)
        fluids = label("640 picomolar (fluids)", 3.12, .28, 29, BLUE)
        tissue = label("16 nanomolar (tissue)", 3.12, .96, 29, BLUE)
        self.at("640 picomolar")
        self.play(FadeIn(fluids), run_time=.59)
        self.at("16 nanomolar")
        self.play(FadeIn(tissue), run_time=.62)
        self.at("the honest claim", lead=.35)
        claim = label("Below those limits", -2.58, -.38, 34, GOLD)
        low, high = plot.pt(0, 0), plot.pt(100, 4.6)
        below_limits = Rectangle(width=high[0] - low[0], height=high[1] - low[1],
                                 fill_color=BLUE, fill_opacity=.28, stroke_width=0)
        below_limits.move_to((low + high) / 2)
        plot.set_z_index(1)
        floor.set_z_index(1)
        signal.set_z_index(1)
        self.play(swap(absent, claim, run_time=.78),
                  FadeIn(below_limits), run_time=1.64)
        self.finish()


def heel_drop():
    drop = VMobject(stroke_color=GOLD, stroke_width=4, fill_color=GOLD, fill_opacity=.93)
    drop.start_new_path(xy(0, 1.02))
    drop.add_cubic_bezier_curve_to(xy(-.22, .64), xy(-.74, .09), xy(-.68, -.28))
    drop.add_cubic_bezier_curve_to(xy(-.61, -1.01), xy(.61, -1.01), xy(.68, -.28))
    drop.add_cubic_bezier_curve_to(xy(.74, .09), xy(.22, .64), xy(0, 1.02))
    glint = Dot(xy(-.27, -.16), radius=.105, color=TEXT).set_opacity(.76)
    return VGroup(drop, glint).move_to(xy(-3.05, .30))


def infant_icon(x, y):
    head = Dot(xy(x, y + .20), radius=.15, color=SLATE)
    blanket = RoundedRectangle(width=.35, height=.47, corner_radius=.16,
                               color=SLATE, fill_opacity=1, stroke_width=0)
    blanket.move_to(xy(x, y - .19))
    fold = Line(xy(x - .13, y - .06), xy(x + .13, y - .25),
                color=SCREEN, stroke_width=2)
    return VGroup(head, blanket, fold)


def flag_badge(x, y, filled):
    pole = Line(xy(x - .13, y - .16), xy(x - .13, y + .16), color=BLUE, stroke_width=2.8)
    pennant = Polygon(xy(x - .13, y + .16), xy(x + .15, y + .11),
                      xy(x - .13, y - .045), color=BLUE, stroke_width=2.8,
                      fill_opacity=1 if filled else 0)
    return VGroup(pole, pennant)


def clock_face(x, y):
    center = xy(x, y)
    rim = Circle(radius=.52, stroke_color=BLUE, stroke_width=3.5).move_to(center)
    hand = Line(center, center + UP * .39, stroke_color=TEXT, stroke_width=3.5)
    hour = Line(center, center + RIGHT * .23 + UP * .10, stroke_color=BLUE, stroke_width=3)
    return VGroup(rim, hand, hour), hand


class S12Mcad(SpokenScene):
    def construct(self):
        plot = spectrum()
        rails = stages()
        drop = heel_drop()
        newborn = label("Newborn heel prick", -3.45, 2.94, 35, GOLD)
        self.add(bench(), scope(), plot, rails)
        self.at("A newborn needs")
        self.play(FadeIn(drop, shift=UP * .40), run_time=.95)
        bob(drop, .24, 1.48)
        pulse(drop[0], 4, 1.8, 1.94)
        self.at("MCAD deficiency", lead=.47)
        mcad = label("MCAD deficiency", 3.17, 2.94, 37, BLUE)
        self.play(FadeIn(mcad), run_time=.58)
        self.at("a faulty fat", lead=.35)
        enzyme = label("Fat-burning enzyme", 3.13, .61, 34)
        self.play(FadeIn(enzyme), run_time=.57)
        self.at("affects roughly", lead=.38)
        frequency = label("1 in 10,000–20,000 births", -3.24, -3.07, 31)
        self.play(FadeIn(frequency), FadeOut(enzyme), run_time=.70)

        self.at("A heel prick", lead=.46)
        drop.clear_updaters(recursive=True)
        self.play(FadeIn(newborn), FadeOut(frequency),
                  drop.animate.move_to(xy(-5.46, 1.09)).scale(.40), run_time=.47)
        self.play(drop.animate.move_to(xy(-5.46, .06)), run_time=.35)
        marker_ions = VGroup(*(ion("light", -5.43, y, .14) for y in (-.39, .01, .39)))
        self.play(FadeOut(drop), FadeIn(marker_ions), run_time=.23)
        self.at("tandem mass", lead=.40)
        self.play(marker_ions.animate.shift(RIGHT * 2.85), run_time=.56, rate_func=linear)
        self.play(*(p.animate.move_to(xy(-.92, y))
                    for p, y in zip(marker_ions, [-.62, .09, .65])), run_time=.65)
        marker = sticks(plot, [(67, 8.8, YELLOW)], 23)[0]
        self.play(FadeOut(marker_ions, shift=RIGHT*.5), Create(marker), run_time=.49)

        self.at("catches most cases", lead=.30)
        flag = label("Flag", 4.12, 1.50, 30, YELLOW)
        row_panel = panel(-3.20, .03, 5.91, 4.05, WINDOW, radius=.16, stroke=0)
        positions = np.linspace(-5.91, -.55, 14)
        babies = VGroup(*(infant_icon(x, .01) for x in positions))
        early = VGroup(*(flag_badge(x, .76, True) for x in positions[:-2]))
        late = VGroup(*(flag_badge(x, .76, False) for x in positions[-2:]))
        population = label("Babies with MCAD deficiency", -3.26, -1.72, 29)
        on_time = label("Flagged in time", -4.03, 1.49, 29, BLUE)
        self.play(FadeOut(rails), FadeOut(newborn), FadeOut(mcad),
                  FadeIn(row_panel), FadeIn(babies), FadeIn(population), FadeIn(flag), run_time=.65)
        self.play(LaggedStart(*(FadeIn(b) for b in early), lag_ratio=.26),
                  FadeIn(on_time), run_time=1.20)

        self.at("A few babies", lead=.32)
        too_late = VGroup(label("A few", -.97, 1.68, 29, BLUE),
                          label("too late", -.97, 1.29, 29, BLUE))
        clock, minute = clock_face(np.mean(positions[-2:]), -.88)
        clock.scale(.67)
        self.play(FadeIn(late), FadeIn(clock), FadeIn(too_late), run_time=.57)
        self.play(Rotate(minute, angle=-TAU*.77, about_point=clock[0].get_center()),
                  run_time=2.10, rate_func=linear)
        self.play(FadeOut(row_panel), FadeOut(babies), FadeOut(early), FadeOut(late), FadeOut(clock),
                  FadeOut(population), Succession(
                      FadeOut(VGroup(on_time, too_late), run_time=.38),
                      FadeIn(rails, run_time=.38),
                  ), run_time=.76)
        self.finish()


class S13End(EndCard):
    LINE = "Fragment masses point to the molecule; no peak means below the limit."
