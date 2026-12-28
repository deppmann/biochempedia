"""
Nerve Conduction Velocity and EMG — ladder film (15 scenes, ~199 s)

COLOUR MAP (one distinct colour per concept, kept in every scene):
    TEAL   = "#3FB8C0"   nerve fibers, motor neuron branches, nerve electrical pulses
    SKY    = "#6DA8FF"   insulating myelin segments (distinct blue, never teal)
    PURPLE = "#A875E8"   nerve-muscle junction and junction+muscle delay
    CORAL  = "#F07B67"   skeletal muscle fibers, muscle pulses, recording contact, EMG trace
    AMBER  = "#E5A832"   stimulating electrode, stimulus flash, stopwatch, timing brackets/markers, force bar
    RED    = "#E05252"   warning / failed control traces (noise or tension, flat reference nerve)
    GOLD   = "#D4A843"   level badge active rung, level name, Hex accents
    TEXT / GREY          neutral labels, axes, tissue veil, shared-time shading

SHARED WORLD:
    Schematic horizontal cross-section of a TEAL nerve fiber reaching a PURPLE nerve-muscle
    junction on parallel CORAL skeletal muscle fibers, with AMBER stimulating contact(s) on
    the nerve and a fixed CORAL recording contact feeding a CORAL voltage trace.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
    s00_g7_hook       TEAL pulse travels along nerve and stops at PURPLE junction; separate CORAL pulse spreads across muscle (computed position trackers).
    s02_g7_analogy    AMBER stopwatch hand sweeps from stimulus flash to muscle onset while EMG waveform draws; then bare (1 m/s) vs insulated (100 m/s) pulses race across equal-length paths (proportional speeds).
    s03_hs_twopoint   Hex hops to High school; Trial 1 (near) and Trial 2 (far) pulses drive two right-aligned latency bars (nerve travel + delay); shared distal segments cancel simultaneously.
    s04_hs_emg        Neutral transmitter dots cross PURPLE junctions; unit A fires alone then A+B combine into a summed multiphasic CORAL voltage trace (seeded spike convolution).
    s05_hs_uses       Carried apparatus shrinks left; three small labeled job objects appear in sequence (neurologist, physical therapist, biomechanics researcher) with animated signal marks.
    s06_col_readout   Hex hops to College; near and far trials drive two aligned computed evoked EMG traces sharing a time axis; AMBER onset markers and travel-time arrow mark the fastest-fiber arrival.
    s07_col_predict   Near onset labeled 2 ms, nerve bracket 0.5 m, far onset labeled 12 ms; heading switches to the question with pulsing onset markers.
    s09_col_answer    Shared 0-2 ms region shades grey; AMBER bracket spans 2-12 ms; math line transforms 12-2=10 ms -> 10 ms=0.01 s -> Speed=0.5 m/0.01 s=50 m/s.
    s10_grad_controls Hex hops to Graduate; three single-spot panels swap in sequence: relaxed baseline vs dashed RED noise; healthy reference response vs dashed RED flat trace; near/far same-fibers comparison.
    s11_grad_limits   AMBER force bar drives increasing recruitment (B joins A) and firing rate, making the summed CORAL EMG trace denser and larger; then two separate slow sensory fibers carry touch and pain.
    s12_grad_enabled  Apparatus feeds three small labeled objects in sequence: speed scale, decomposition box (A and B trains), and wired two-jaw robotic gripper.
    s13_close         Corner badge grows into the full HopLadder; all four rung titles fill on their cues while a pulse and EMG trace run on the carried apparatus at right.
"""

from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film colour map
SKY = "#6DA8FF"
PURPLE = "#A875E8"
CORAL = "#F07B67"
AMBER = "#E5A832"
WARN_RED = "#E05252"

LEVEL_NAMES = ("Grade 7", "High school", "College", "Graduate")


# ------------------------------------------------------------------ Shared computed signal models
def _muap(t, t0, amp=1.0, width=0.55):
    """Triphasic evoked motor unit / compound muscle action potential starting at t0 (ms)."""
    dt = t - t0
    if dt <= 0.0:
        return 0.0
    x = dt / width
    # Smooth onset (zero at dt=0), positive peak then negative trough then recovery
    return amp * (np.sin(x * 1.9) * np.exp(-0.55 * x)) * (1.0 - np.exp(-3.2 * x))


def cm_wave(t, onset_ms=2.0, amp=1.0, width=0.95):
    """Computed schematic compound evoked muscle response starting cleanly at onset_ms."""
    if t <= onset_ms:
        return 0.0
    dt = t - onset_ms
    return (
        amp * 1.05 * _muap(t, onset_ms, 1.0, width)
        - amp * 0.42 * _muap(t, onset_ms + 0.9, 1.0, width * 1.1)
        + amp * 0.18 * _muap(t, onset_ms + 2.1, 1.0, width * 1.2)
    )


def spike_train_wave(times, spike_times, amp=0.55, width=0.045):
    """Sum a list of triphasic pulses at spike_times across array `times`."""
    y = np.zeros_like(times, dtype=float)
    for ts in spike_times:
        dt = times - ts
        mask = (dt > 0.0) & (dt < width * 10.0)
        x = dt[mask] / width
        y[mask] += amp * np.sin(x * 2.1) * np.exp(-0.62 * x) * (1.0 - np.exp(-4.0 * x))
    return y


def make_curve_from_xy(plot, xs, ys, color=CORAL, width=4.0, dashed=False, dash_len=0.14):
    """Convert computed (xs, ys) into a clipped Manim curve inside `plot`."""
    y_lo, y_hi = plot.yr
    ys_c = np.clip(ys, y_lo, y_hi)
    pts = [plot.pt(float(x), float(y)) for x, y in zip(xs, ys_c)]
    m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
    if len(pts) >= 2:
        m.set_points_as_corners(pts)
    if dashed:
        return DashedVMobject(m, num_dashes=max(18, min(42, int(len(pts) / 4))))
    return m


# ------------------------------------------------------------------ Shared Level Badge
def level_badge(level_index):
    """Mini hop ladder inside x [-6.3, -3.6], y [1.7, 3.5] with level name in GOLD bold 32."""
    x_lad = -6.02
    half = 0.19
    y_bottom = 1.94
    spacing = 0.36
    rung_ys = [y_bottom + i * spacing for i in range(4)]

    rails = VGroup(
        Line([x_lad - half, y_bottom - 0.14, 0], [x_lad - half, rung_ys[-1] + 0.34, 0], color=TEXT, stroke_width=3),
        Line([x_lad + half, y_bottom - 0.14, 0], [x_lad + half, rung_ys[-1] + 0.34, 0], color=TEXT, stroke_width=3),
    )
    rungs = VGroup(
        *[Line([x_lad - half, ry, 0], [x_lad + half, ry, 0], color=TEXT, stroke_width=3.5) for ry in rung_ys]
    )
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line([x_lad - half * 0.85, rung_ys[level_index], 0], [x_lad + half * 0.85, rung_ys[level_index], 0],
                     color=GOLD, stroke_width=4.5)
    gold_rung.layout_ok = True

    hex_m = hex_mascot(height=0.33)
    hex_m.move_to([x_lad, rung_ys[level_index] + hex_m.height / 2 + 0.03, 0])
    hex_m.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([-5.62, 2.52, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.55:
        label.scale((-3.55 - label.get_left()[0]) / label.width)
        label.move_to([-5.62, 2.52, 0], aligned_edge=LEFT)

    badge = VGroup(rails, rungs, gold_rung, hex_m, label)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold_rung = gold_rung
    badge.hex_m = hex_m
    badge.label = label
    badge.rung_ys = rung_ys
    badge.x_lad = x_lad
    badge.level_index = level_index
    return badge


def hop_badge(scene, badge, new_index, run_time=0.6):
    """Animate Hex hopping up one rung on the mini badge, swapping label and pulsing once."""
    new_y = badge.rung_ys[new_index]
    new_hex_pos = np.array([badge.x_lad, new_y + badge.hex_m.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[new_index], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([-5.62, 2.52, 0], aligned_edge=LEFT)
    if new_label.get_right()[0] > -3.55:
        new_label.scale((-3.55 - new_label.get_left()[0]) / new_label.width)
        new_label.move_to([-5.62, 2.52, 0], aligned_edge=LEFT)

    old_label = badge.label
    badge.label = new_label
    badge.level_index = new_index

    scene.play(
        badge.hex_m.animate(path_arc=-0.9).move_to(new_hex_pos),
        badge.gold_rung.animate.move_to([badge.x_lad, new_y, 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
    )
    scene.play(badge.hex_m.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)


# ------------------------------------------------------------------ Shared Schematic Apparatus
def build_apparatus(y_center=0.1, x_left=-5.6, x_junc=0.35, x_right=5.6, muscle_h=2.5, n_fibers=6, nerve_w=10.0):
    """Build the carried horizontal nerve -> PURPLE junction -> CORAL muscle bundle cross-section."""
    nerve_line = Line([x_left, y_center, 0], [x_junc - 0.16, y_center, 0], color=TEAL, stroke_width=nerve_w)
    nerve_line.set_cap_style(CapStyleType.ROUND)
    terminal = Dot([x_junc - 0.14, y_center, 0], radius=0.16, color=TEAL)

    junc_bg = RoundedRectangle(corner_radius=0.22, width=0.52, height=muscle_h * 0.72,
                               stroke_color=PURPLE, stroke_width=4, fill_color=PURPLE, fill_opacity=0.28)
    junc_bg.move_to([x_junc + 0.05, y_center, 0])

    muscle_x0 = x_junc + 0.36
    muscle_w = x_right - muscle_x0
    muscle_box = RoundedRectangle(corner_radius=0.24, width=muscle_w, height=muscle_h,
                                  stroke_color=CORAL, stroke_width=3, fill_color=CORAL, fill_opacity=0.10)
    muscle_box.move_to([(muscle_x0 + x_right) / 2, y_center, 0])

    fibers = VGroup()
    ys = np.linspace(y_center - muscle_h * 0.37, y_center + muscle_h * 0.37, n_fibers)
    for fy in ys:
        fib = Line([muscle_x0 + 0.14, fy, 0], [x_right - 0.14, fy, 0], color=CORAL, stroke_width=6.0)
        fib.set_cap_style(CapStyleType.ROUND)
        fibers.add(fib)

    g = VGroup(muscle_box, fibers, junc_bg, nerve_line, terminal)
    g.nerve = nerve_line
    g.terminal = terminal
    g.junc = junc_bg
    g.muscle_box = muscle_box
    g.fibers = fibers
    g.x_left = x_left
    g.x_junc = x_junc
    g.x_right = x_right
    g.muscle_x0 = muscle_x0
    g.y_center = y_center
    g.fiber_ys = ys
    return g


def make_stim_contact(x, y_nerve, height=0.68, label=None):
    """AMBER stimulating electrode contact touching the top of the nerve."""
    stem = Line([x, y_nerve + 0.08, 0], [x, y_nerve + height, 0], color=AMBER, stroke_width=5)
    tip = Triangle(color=AMBER, fill_color=AMBER, fill_opacity=1.0).scale(0.12).rotate(PI)
    tip.move_to([x, y_nerve + 0.10, 0])
    g = VGroup(stem, tip)
    if label:
        lab = T(label, size=24, color=AMBER, weight=BOLD).next_to(stem, UP, buff=0.10)
        g.add(lab)
        g.label = lab
    g.x = x
    g.y_nerve = y_nerve
    return g


def make_record_contact(x, y_top, height=0.58, label=None):
    """CORAL recording electrode contact sitting on the muscle."""
    pad = RoundedRectangle(corner_radius=0.06, width=0.52, height=0.16,
                           stroke_color=CORAL, stroke_width=2.5, fill_color=CORAL, fill_opacity=0.85)
    pad.move_to([x, y_top + 0.06, 0])
    stem = Line([x, y_top + 0.14, 0], [x, y_top + height, 0], color=CORAL, stroke_width=4.5)
    g = VGroup(pad, stem)
    if label:
        lab = T(label, size=24, color=CORAL, weight=BOLD).next_to(stem, UP, buff=0.10)
        g.add(lab)
        g.label = lab
    return g


def flash_at(scene, pt, color=AMBER, run_time=0.35):
    """Brief expanding flash ring at a stimulus or junction site."""
    ring = Circle(radius=0.12, color=color, stroke_width=5).move_to(pt)
    ring.layout_ok = True
    scene.play(ring.animate.scale(3.4).set_opacity(0.0), run_time=run_time, rate_func=rate_functions.ease_out_cubic)
    scene.remove(ring)


def travel_nerve_pulse(scene, x0, x1, y, color=TEAL, run_time=0.9, radius=0.18):
    """Slide a bright electrical pulse along a horizontal nerve from x0 to x1."""
    t = ValueTracker(0.0)
    dot = always_redraw(lambda: VGroup(
        Dot([x0 + (x1 - x0) * t.get_value(), y, 0], radius=radius * 1.45, color=color).set_opacity(0.32),
        Dot([x0 + (x1 - x0) * t.get_value(), y, 0], radius=radius, color=color),
    ))
    scene.add(dot)
    scene.play(t.animate.set_value(1.0), run_time=run_time, rate_func=linear)
    scene.remove(dot)


def travel_muscle_pulse(scene, x0, x1, fiber_ys, color=CORAL, run_time=0.9, radius=0.10):
    """Slide separate CORAL pulses along parallel skeletal muscle fibers."""
    t = ValueTracker(0.0)
    dots = always_redraw(lambda: VGroup(*[
        Dot([x0 + (x1 - x0) * t.get_value(), fy, 0], radius=radius, color=color)
        for fy in fiber_ys
    ]))
    scene.add(dots)
    scene.play(t.animate.set_value(1.0), run_time=run_time, rate_func=linear)
    scene.remove(dots)


# ------------------------------------------------------------------ Shared Dual-Fiber Insulated Nerve Helper
def build_dual_insulated_nerve(x_left, x_junc, y_center, dy=0.22, n_seg=5, thick_w=9.0, thin_w=4.0, sheath_h_thick=0.30, sheath_h_thin=0.19):
    """Two parallel insulated motor fibers inside a nerve stretch: upper thick, lower thin (both SKY BLUE sheaths)."""
    y_thick = y_center + dy
    y_thin = y_center - dy
    x_end = x_junc - 0.14

    f_thick = Line([x_left, y_thick, 0], [x_end, y_thick, 0], color=TEAL, stroke_width=thick_w)
    f_thin = Line([x_left, y_thin, 0], [x_end, y_thin, 0], color=TEAL, stroke_width=thin_w)
    f_thick.set_cap_style(CapStyleType.ROUND)
    f_thin.set_cap_style(CapStyleType.ROUND)

    sheaths_thick = VGroup()
    sheaths_thin = VGroup()
    seg_span = (x_end - x_left) / n_seg
    for i in range(n_seg):
        sx = x_left + i * seg_span + seg_span * 0.5
        s1 = RoundedRectangle(
            corner_radius=0.06, width=seg_span * 0.72, height=sheath_h_thick,
            stroke_color=SKY, stroke_width=2.0, fill_color=SKY, fill_opacity=0.65,
        ).move_to([sx, y_thick, 0])
        s2 = RoundedRectangle(
            corner_radius=0.05, width=seg_span * 0.72, height=sheath_h_thin,
            stroke_color=SKY, stroke_width=1.8, fill_color=SKY, fill_opacity=0.58,
        ).move_to([sx, y_thin, 0])
        sheaths_thick.add(s1)
        sheaths_thin.add(s2)

    g = VGroup(f_thick, sheaths_thick, f_thin, sheaths_thin)
    g.thick_fiber = f_thick
    g.thin_fiber = f_thin
    g.sheaths_thick = sheaths_thick
    g.sheaths_thin = sheaths_thin
    g.thick_group = VGroup(f_thick, sheaths_thick)
    g.thin_group = VGroup(f_thin, sheaths_thin)
    g.y_thick = y_thick
    g.y_thin = y_thin
    return g


# ================================================================== S00: Hook
class S00G7Hook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        app = build_apparatus(y_center=-0.45, x_left=-5.8, x_junc=0.1, x_right=5.8, muscle_h=3.2, n_fibers=7, nerve_w=13.0)
        veil = RoundedRectangle(corner_radius=0.2, width=12.1, height=3.8,
                                stroke_color=GREY, stroke_width=2, fill_color=GREY, fill_opacity=0.24)
        veil.move_to([0.0, -0.45, 0])
        veil.layout_ok = True
        tag_sch = scope_tag("schematic")

        # Start with apparatus and veil visible; badge fades in on bottom rung 'Grade 7'
        self.add(app, veil, tag_sch)
        self.play(FadeIn(badge), run_time=0.45)

        self.at("how fast")
        q_nerve = chip("?", color=AMBER, size=38, pad=0.24)
        q_nerve.move_to([-2.9, 0.65, 0])
        self.play(FadeIn(q_nerve, scale=0.8), run_time=0.35)
        self.play(q_nerve.animate.scale(1.16), rate_func=there_and_back, run_time=0.9)

        self.at("nerve conduction velocity")
        ncv_lab = T("NCV", size=40, color=TEXT, weight=BOLD).move_to([-2.9, 0.65, 0])
        self.play(swap(q_nerve, ncv_lab, run_time=0.5))

        self.at("shocking the nerve")
        t_n = ValueTracker(0.0)
        n_pulse = always_redraw(lambda: VGroup(
            Dot([app.x_left + 0.1 + (app.x_junc - 0.16 - app.x_left - 0.1) * t_n.get_value(), app.y_center, 0],
                radius=0.30, color=TEAL).set_opacity(0.35),
            Dot([app.x_left + 0.1 + (app.x_junc - 0.16 - app.x_left - 0.1) * t_n.get_value(), app.y_center, 0],
                radius=0.19, color=TEAL),
        ))
        self.add(n_pulse)
        self.play(t_n.animate.set_value(1.0), run_time=0.95, rate_func=linear)
        stop_ring = Circle(radius=0.16, color=TEAL, stroke_width=4).move_to(app.terminal.get_center())
        stop_ring.layout_ok = True
        self.play(stop_ring.animate.scale(2.0).set_opacity(0.0), run_time=0.25)
        self.remove(stop_ring, n_pulse)

        self.at("timing")
        flash_at(self, app.junc.get_center(), color=PURPLE, run_time=0.32)
        travel_muscle_pulse(self, app.muscle_x0 + 0.16, app.x_right - 0.18, app.fiber_ys, color=CORAL, run_time=1.0, radius=0.12)
        self.finish()


# ================================================================== S01: Title Card
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Nerve Conduction Velocity"


# ================================================================== S02: Grade 7 Analogy
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        app = build_apparatus(y_center=-0.95, x_left=-5.8, x_junc=0.1, x_right=5.8, muscle_h=2.2, n_fibers=5, nerve_w=10.5)
        veil = RoundedRectangle(corner_radius=0.2, width=12.0, height=2.9,
                                stroke_color=GREY, stroke_width=2, fill_color=GREY, fill_opacity=0.20).move_to([0.0, -0.95, 0])
        veil.layout_ok = True
        tag_sch = scope_tag("schematic")

        self.add(app, veil, badge, tag_sch)
        self.play(FadeOut(veil), run_time=0.5)

        self.at("picture a stopwatch")
        sw_center = np.array([0.0, 1.50, 0.0])
        sw_r = 0.86
        sw_body = Circle(radius=sw_r, color=AMBER, stroke_width=5, fill_color=BG, fill_opacity=0.95).move_to(sw_center)
        sw_crown = Rectangle(width=0.26, height=0.14, color=AMBER, fill_color=AMBER, fill_opacity=0.9).next_to(sw_body, UP, buff=0.02)
        sw_ticks = VGroup(*[
            Line(
                sw_center + (sw_r - 0.14) * np.array([np.cos(a), np.sin(a), 0]),
                sw_center + (sw_r - 0.03) * np.array([np.cos(a), np.sin(a), 0]),
                color=AMBER, stroke_width=3,
            )
            for a in np.linspace(0, TAU, 12, endpoint=False)
        ])
        ang = ValueTracker(0.0)
        sw_hand = always_redraw(lambda: Line(
            sw_center,
            sw_center + (sw_r - 0.18) * np.array([np.cos(PI / 2 - ang.get_value()), np.sin(PI / 2 - ang.get_value()), 0]),
            color=AMBER, stroke_width=4.5,
        ))
        sw_hub = Dot(sw_center, radius=0.07, color=AMBER)
        stopwatch = VGroup(sw_body, sw_crown, sw_ticks, sw_hub)
        self.play(FadeIn(stopwatch), FadeIn(sw_hand), run_time=0.5)

        self.at("a shock to a nerve starts it")
        stim_x = -5.05
        flash_at(self, [stim_x, app.y_center, 0], color=AMBER, run_time=0.3)

        t_travel = ValueTracker(0.0)
        pulse_m = always_redraw(lambda: VGroup(
            Dot([stim_x + (app.x_junc - 0.15 - stim_x) * t_travel.get_value(), app.y_center, 0],
                radius=0.25, color=TEAL).set_opacity(0.35),
            Dot([stim_x + (app.x_junc - 0.15 - stim_x) * t_travel.get_value(), app.y_center, 0],
                radius=0.16, color=TEAL),
        ))
        self.add(pulse_m)
        self.play(t_travel.animate.set_value(1.0), ang.animate.set_value(1.45), run_time=1.35, rate_func=linear)
        self.remove(pulse_m)
        flash_at(self, app.junc.get_center(), color=PURPLE, run_time=0.32)
        travel_muscle_pulse(self, app.muscle_x0 + 0.15, app.x_right - 0.25, app.fiber_ys, color=CORAL, run_time=0.85, radius=0.10)

        self.at("stops it")
        tick_x = 3.2
        muscle_tick = Line([tick_x, app.y_center - 1.25, 0], [tick_x, app.y_center + 1.25, 0], color=CORAL, stroke_width=6)
        muscle_tick.layout_ok = True
        self.play(Create(muscle_tick), ang.animate.set_value(2.15), run_time=0.4)

        # Replace stopwatch, junction, and muscle with two equal-length horizontal TEAL nerve fibers
        self.at("thin")
        old_group = VGroup(app, stopwatch, sw_hand, muscle_tick)
        self.play(FadeOut(old_group), run_time=0.45)

        x0, x1 = -4.4, 4.4
        y_bare = 0.65
        y_ins = -1.15

        bare_line = Line([x0, y_bare, 0], [x1, y_bare, 0], color=TEAL, stroke_width=4.5)
        bare_line.set_cap_style(CapStyleType.ROUND)
        bare_lab = T("thin bare: about 1 m/s", size=30, color=TEAL, weight=BOLD).next_to(bare_line, UP, buff=0.32)

        t_slow = ValueTracker(0.0)
        slow_dot = always_redraw(lambda: VGroup(
            Dot([x0 + (x1 - x0) * t_slow.get_value(), y_bare, 0], radius=0.22, color=TEAL).set_opacity(0.32),
            Dot([x0 + (x1 - x0) * t_slow.get_value(), y_bare, 0], radius=0.13, color=TEAL),
        ))
        self.play(Create(bare_line), FadeIn(bare_lab), run_time=0.45)
        self.add(slow_dot)
        self.play(t_slow.animate.set_value(0.24), run_time=2.2, rate_func=linear)

        self.at("largest insulated")
        ins_line = Line([x0, y_ins, 0], [x1, y_ins, 0], color=TEAL, stroke_width=13.0)
        ins_line.set_cap_style(CapStyleType.ROUND)
        sheaths = VGroup()
        n_seg = 6
        seg_span = (x1 - x0) / n_seg
        for i in range(n_seg):
            sx = x0 + i * seg_span + seg_span * 0.5
            seg = RoundedRectangle(corner_radius=0.12, width=seg_span * 0.78, height=0.50,
                                   stroke_color=SKY, stroke_width=3, fill_color=SKY, fill_opacity=0.65).move_to([sx, y_ins, 0])
            sheaths.add(seg)
        ins_lab = T("thick insulated: about 100 m/s", size=30, color=SKY, weight=BOLD).next_to(sheaths, DOWN, buff=0.32)

        t_fast = ValueTracker(0.0)
        fast_dot = always_redraw(lambda: VGroup(
            Dot([x0 + (x1 - x0) * t_fast.get_value(), y_ins, 0], radius=0.30, color=TEAL).set_opacity(0.40),
            Dot([x0 + (x1 - x0) * t_fast.get_value(), y_ins, 0], radius=0.18, color=TEAL),
        ))
        self.play(Create(ins_line), FadeIn(sheaths), FadeIn(ins_lab), run_time=0.55)
        self.add(fast_dot)
        self.play(
            t_fast.animate.set_value(1.0),
            t_slow.animate.set_value(0.36),
            run_time=1.35,
            rate_func=linear,
        )
        self.finish()


# ================================================================== S03: High School Two-Point Subtraction
class S03HsTwopoint(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        app = build_apparatus(y_center=0.65, x_left=-5.8, x_junc=0.35, x_right=5.8, muscle_h=1.9, n_fibers=5, nerve_w=10.0)
        tag_sch = scope_tag("schematic")
        self.add(app, badge, tag_sch)

        self.at("an electrode shocks")
        hop_badge(self, badge, 1, run_time=0.6)
        x_near = -1.95
        x_far = -4.95
        stim = make_stim_contact(x_near, app.y_center, height=0.58, label="stimulate")
        self.play(FadeIn(stim), run_time=0.35)

        self.at("another records")
        rec = make_record_contact(3.6, app.muscle_box.get_top()[1], height=0.52, label="record")
        self.play(FadeIn(rec), run_time=0.35)

        # Latency bars aligned on their RIGHT edge at bar_right
        bar_right = 5.4
        bar_h = 0.56
        y_bar1 = -1.15
        y_bar2 = -2.05
        w_delay = 2.15
        w_near_nerve = 1.95
        w_extra_nerve = 2.55

        # Helper to wipe a latency bar horizontally from LEFT at full height
        def make_bar_wipe(x_left, y_center, width, height, color, fill_opacity=0.80):
            rect = Rectangle(
                width=0.001, height=height,
                stroke_color=color, stroke_width=2,
                fill_color=color, fill_opacity=fill_opacity,
            )
            rect.move_to([x_left + 0.0005, y_center, 0])

            def _wipe(m, alpha):
                w = max(0.001, width * alpha)
                m.stretch_to_fit_width(w)
                m.move_to([x_left + w / 2, y_center, 0])

            return rect, UpdateFromAlphaFunc(rect, _wipe)

        self.at("one timing")
        flash_at(self, [x_near, app.y_center, 0], color=AMBER, run_time=0.3)
        t_n1 = ValueTracker(0.0)
        p1 = always_redraw(lambda: Dot([x_near + (app.x_junc - 0.14 - x_near) * t_n1.get_value(), app.y_center, 0], radius=0.15, color=TEAL))
        bar1_nerve, w1_nerve = make_bar_wipe(bar_right - w_delay - w_near_nerve, y_bar1, w_near_nerve, bar_h, TEAL, 0.80)
        lbl_near = T("near", size=26, color=TEXT).move_to([bar_right - w_delay - w_near_nerve - 0.55, y_bar1, 0])
        self.add(p1, bar1_nerve)
        self.play(t_n1.animate.set_value(1.0), w1_nerve, FadeIn(lbl_near), run_time=1.05, rate_func=linear)
        self.remove(p1)

        flash_at(self, app.junc.get_center(), color=PURPLE, run_time=0.28)
        bar1_delay, w1_delay = make_bar_wipe(bar_right - w_delay, y_bar1, w_delay, bar_h, PURPLE, 0.80)
        lbl_delay = T("junction + muscle delay", size=24, color=PURPLE, weight=BOLD).move_to(
            [bar_right, y_bar1 + bar_h / 2 + 0.28, 0], aligned_edge=RIGHT
        )
        travel_muscle_pulse(self, app.muscle_x0 + 0.14, app.x_right - 0.2, app.fiber_ys, color=CORAL, run_time=0.65, radius=0.08)
        self.add(bar1_delay)
        self.play(w1_delay, FadeIn(lbl_delay), run_time=0.55)

        self.at("stimulate farther back")
        self.play(FadeOut(lbl_delay), run_time=0.2)
        near_marker = DashedLine([x_near, app.y_center + 0.05, 0], [x_near, app.y_center - 0.55, 0], color=AMBER, stroke_width=2.5)
        self.play(stim.animate.shift(LEFT * (x_near - x_far)), FadeIn(near_marker), run_time=0.55)
        flash_at(self, [x_far, app.y_center, 0], color=AMBER, run_time=0.28)

        bar2_extra, w2_extra = make_bar_wipe(bar_right - w_delay - w_near_nerve - w_extra_nerve, y_bar2, w_extra_nerve, bar_h, TEAL, 0.92)
        bar2_nerve, w2_nerve = make_bar_wipe(bar_right - w_delay - w_near_nerve, y_bar2, w_near_nerve, bar_h, TEAL, 0.80)
        bar2_delay, w2_delay = make_bar_wipe(bar_right - w_delay, y_bar2, w_delay, bar_h, PURPLE, 0.80)
        lbl_far = T("far", size=26, color=TEXT).move_to([bar_right - w_delay - w_near_nerve - w_extra_nerve - 0.50, y_bar2, 0])

        t_n2 = ValueTracker(0.0)
        p2 = always_redraw(lambda: Dot([x_far + (app.x_junc - 0.14 - x_far) * t_n2.get_value(), app.y_center, 0], radius=0.15, color=TEAL))
        self.add(p2, bar2_extra)
        self.play(t_n2.animate.set_value((x_near - x_far) / (app.x_junc - 0.14 - x_far)), w2_extra, FadeIn(lbl_far), run_time=0.8, rate_func=linear)
        self.add(bar2_nerve)
        self.play(t_n2.animate.set_value(1.0), w2_nerve, run_time=0.7, rate_func=linear)
        self.remove(p2)
        flash_at(self, app.junc.get_center(), color=PURPLE, run_time=0.25)
        self.add(bar2_delay)
        self.play(w2_delay, run_time=0.45)

        shared_box = SurroundingRectangle(VGroup(bar1_nerve, bar1_delay, bar2_nerve, bar2_delay), color=GREY, stroke_width=3, buff=0.10, corner_radius=0.1)
        shared_box.layout_ok = True
        shared_lab = T("shared route", size=26, color=TEXT, weight=BOLD).next_to(shared_box, DOWN, buff=0.14)
        self.play(Create(shared_box), FadeIn(shared_lab), run_time=0.45)

        self.at("everything on the shared route cancels")
        shared_all = VGroup(bar1_nerve, bar1_delay, bar2_nerve, bar2_delay, shared_box, shared_lab, lbl_near)
        self.play(FadeOut(shared_all), run_time=0.6)

        # Highlight extra segment and match to nerve stretch between far & near
        extra_brace = Brace(bar2_extra, DOWN, color=AMBER, buff=0.10)
        extra_lab = T("travel between points", size=26, color=AMBER, weight=BOLD).next_to(extra_brace, DOWN, buff=0.10)
        nerve_seg = Line([x_far, app.y_center - 0.25, 0], [x_near, app.y_center - 0.25, 0], color=AMBER, stroke_width=6)
        link_l = DashedLine([x_far, app.y_center - 0.28, 0], bar2_extra.get_corner(UL) + UP * 0.04, color=AMBER, stroke_width=2.5)
        link_r = DashedLine([x_near, app.y_center - 0.28, 0], bar2_extra.get_corner(UR) + UP * 0.04, color=AMBER, stroke_width=2.5)
        link_l.layout_ok = True
        link_r.layout_ok = True
        self.play(
            bar2_extra.animate.set_stroke(AMBER, 4),
            Create(extra_brace), FadeIn(extra_lab),
            Create(nerve_seg), Create(link_l), Create(link_r),
            run_time=0.75,
        )
        self.finish()


def build_dual_junctions(app, dual):
    """Replace the single big junction with two small PURPLE junctions, one per axon, each on its own CORAL muscle fiber."""
    app.junc.set_opacity(0.0)
    ys = list(app.fiber_ys)
    def nearest(y):
        return min(range(len(ys)), key=lambda i: abs(ys[i] - y))
    i_thick, i_thin = nearest(dual.y_thick), nearest(dual.y_thin)
    def mk(i):
        r = RoundedRectangle(corner_radius=0.09, width=0.62, height=0.20,
                             stroke_color=PURPLE, stroke_width=3.5, fill_color=PURPLE, fill_opacity=0.55)
        return r.move_to([app.x_junc + 0.18, ys[i], 0])
    j_thick, j_thin = mk(i_thick), mk(i_thin)
    g = VGroup(j_thick, j_thin)
    g.j_thick, g.j_thin = j_thick, j_thin
    g.fiber_ys = [ys[i_thick], ys[i_thin]]
    return g


def flash_pair(scene, j_thick, j_thin, run_time=0.34):
    """Thicker axon's junction blinks first, the thinner one just after."""
    rings = []
    for j in (j_thick, j_thin):
        r = Circle(radius=0.12, color=PURPLE, stroke_width=5).move_to(j.get_center())
        r.layout_ok = True
        rings.append(r)
    scene.play(
        AnimationGroup(rings[0].animate.scale(3.0).set_opacity(0.0), run_time=run_time * 0.6, rate_func=rate_functions.ease_out_cubic),
        AnimationGroup(rings[1].animate.scale(3.0).set_opacity(0.0), run_time=run_time, rate_func=rate_functions.ease_out_cubic),
        run_time=run_time,
    )
    scene.remove(*rings)


# ================================================================== Shared College Trace World (S06-S09)
def build_college_world(include_traces=False, include_labels=False, include_bracket=False):
    """Reusable apparatus + aligned near & far voltage traces for S06, S07, S08, S09."""
    app = build_apparatus(y_center=1.75, x_left=-3.15, x_junc=1.75, x_right=5.65, muscle_h=1.25, n_fibers=4, nerve_w=8.5)
    x_far = -2.45
    x_near = 0.05
    stim_far = make_stim_contact(x_far, app.y_center, height=0.46)
    stim_near = make_stim_contact(x_near, app.y_center, height=0.46)
    rec = make_record_contact(4.2, app.muscle_box.get_top()[1], height=0.40)

    p_near = Plot(box=(-4.2, 5.2, -0.45, 0.65), xr=(0, 20), yr=(-0.85, 1.05), color=GREY, stroke=3)
    p_far = Plot(box=(-4.2, 5.2, -2.45, -1.35), xr=(0, 20), yr=(-0.85, 1.05), color=GREY, stroke=3)
    axis_lab = T("time (ms)", size=24, color=TEXT).move_to([0.5, -2.92, 0])
    near_lab = T("near", size=28, color=TEXT, weight=BOLD).next_to(p_near.axes, LEFT, buff=0.25)
    far_lab = T("far", size=28, color=TEXT, weight=BOLD).next_to(p_far.axes, LEFT, buff=0.25)

    g = VGroup(app, stim_far, stim_near, rec, p_near.axes, p_far.axes, axis_lab, near_lab, far_lab)
    g.app = app
    g.stim_far = stim_far
    g.stim_near = stim_near
    g.rec = rec
    g.x_far = x_far
    g.x_near = x_near
    g.p_near = p_near
    g.p_far = p_far
    g.near_lab = near_lab
    g.far_lab = far_lab
    g.axis_lab = axis_lab

    if include_traces:
        c_near = p_near.curve(lambda t: cm_wave(t, onset_ms=2.0, amp=1.0, width=0.95), color=CORAL, width=4.2)
        c_far = p_far.curve(lambda t: cm_wave(t, onset_ms=12.0, amp=1.0, width=0.95), color=CORAL, width=4.2)
        stim_line = DashedLine(p_near.pt(0, 1.05), p_far.pt(0, -0.85), color=AMBER, stroke_width=3)
        stim_line.layout_ok = True
        on_near = DashedLine(p_near.pt(2.0, 1.05), p_near.pt(2.0, -0.85), color=AMBER, stroke_width=3)
        on_far = DashedLine(p_far.pt(12.0, 1.05), p_far.pt(12.0, -0.85), color=AMBER, stroke_width=3)
        on_near.layout_ok = True
        on_far.layout_ok = True
        g.add(c_near, c_far, stim_line, on_near, on_far)
        g.c_near, g.c_far = c_near, c_far
        g.stim_line, g.on_near, g.on_far = stim_line, on_near, on_far

    if include_labels:
        lab_2 = T("2 ms", size=28, color=AMBER, weight=BOLD).move_to(p_near.pt(2.0, 1.05) + UP * 0.28)
        lab_12 = T("12 ms", size=28, color=AMBER, weight=BOLD).move_to(p_far.pt(12.0, 1.05) + UP * 0.28)
        g.add(lab_2, lab_12)
        g.lab_2, g.lab_12 = lab_2, lab_12

    if include_bracket:
        brk = Brace(Line([x_far, app.y_center - 0.14, 0], [x_near, app.y_center - 0.14, 0]), DOWN, color=AMBER, buff=0.06)
        brk_lab = T("0.5 m", size=26, color=AMBER, weight=BOLD).next_to(brk, DOWN, buff=0.06)
        g.add(brk, brk_lab)
        g.brk, g.brk_lab = brk, brk_lab

    return g


# ================================================================== S06: College Readout
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        w = build_college_world(include_traces=False)
        # Replace single nerve line inside top-third apparatus with dual parallel insulated fibers
        dual = build_dual_insulated_nerve(w.app.x_left, w.app.x_junc, w.app.y_center, dy=0.22, n_seg=5)
        w.app.nerve.set_opacity(0.0)
        w.app.terminal.set_opacity(0.0)
        juncs = build_dual_junctions(w.app, dual)
        w.stim_far.set_opacity(0.0)
        w.stim_near.set_opacity(0.0)
        stim_far_top = make_stim_contact(w.x_far, dual.y_thick + 0.08, height=0.42)
        stim_near_top = make_stim_contact(w.x_near, dual.y_thick + 0.08, height=0.42)
        lbl_far_c = T("far", size=22, color=AMBER, weight=BOLD).next_to(stim_far_top, UP, buff=0.06)
        lbl_near_c = T("near", size=22, color=AMBER, weight=BOLD).next_to(stim_near_top, UP, buff=0.06)
        v_arrow = Arrow([-5.45, -2.35, 0], [-5.45, 0.55, 0], color=TEXT, stroke_width=3, tip_length=0.2)
        v_lab = T("voltage", size=24, color=TEXT).rotate(PI / 2).next_to(v_arrow, LEFT, buff=0.12)
        tag_sch = scope_tag("schematic")

        self.add(badge, w, dual, juncs, stim_far_top, stim_near_top, lbl_far_c, lbl_near_c, v_arrow, v_lab, tag_sch)

        self.at("college level how")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("plot of muscle voltage")
        t_n = ValueTracker(0.0)
        live_near = w.p_near.live_curve(lambda t: cm_wave(t, onset_ms=2.0, amp=1.0, width=0.95), t_n, color=CORAL, width=4.5)
        self.add(live_near)
        self.play(t_n.animate.set_value(20.0), run_time=2.2, rate_func=linear)

        self.at("from each stimulus")
        stim_tick_n = Line(w.p_near.pt(0, -0.35), w.p_near.pt(0, 0.55), color=AMBER, stroke_width=4.5)
        stim_line = DashedLine(w.p_near.pt(0, 1.05), w.p_far.pt(0, -0.85), color=AMBER, stroke_width=2.8)
        stim_line.layout_ok = True
        self.play(Create(stim_tick_n), Create(stim_line), run_time=0.65)

        self.at("first rise")
        on_near = DashedLine(w.p_near.pt(2.0, 1.05), w.p_near.pt(2.0, -0.85), color=AMBER, stroke_width=3.2)
        on_near.layout_ok = True
        on_dot = Dot(w.p_near.pt(2.0, 0.0), radius=0.10, color=AMBER)
        peak_dot = Dot(w.p_near.pt(2.72, 0.6255), radius=0.09, color=GREY).set_opacity(0.55)
        peak_dot.layout_ok = True
        self.play(Create(on_near), FadeIn(on_dot, scale=0.8), run_time=0.55)
        self.play(FadeIn(peak_dot), run_time=0.25)
        self.play(FadeOut(peak_dot), run_time=0.45)

        self.at("fastest insulated fibers")
        # Both parallel insulated fibers launch from near contact; thick fiber races ahead
        t_race = ValueTracker(0.0)
        x_end = w.app.x_junc - 0.14
        race_dots = always_redraw(lambda: VGroup(
            Dot([w.x_near + (x_end - w.x_near) * min(1.0, t_race.get_value() * 1.45), dual.y_thick, 0], radius=0.13, color=TEAL),
            Dot([w.x_near + (x_end - w.x_near) * min(1.0, t_race.get_value() * 0.72), dual.y_thin, 0], radius=0.09, color=TEAL),
        ))
        self.add(race_dots)
        self.play(t_race.animate.set_value(0.70), run_time=0.95, rate_func=linear)
        self.remove(race_dots)
        flash_pair(self, juncs.j_thick, juncs.j_thin, run_time=0.34)
        travel_muscle_pulse(self, w.app.muscle_x0 + 0.12, w.app.x_right - 0.14, juncs.fiber_ys, color=CORAL, run_time=0.65, radius=0.07)
        self.play(on_dot.animate.scale(1.35), rate_func=there_and_back, run_time=0.35)

        self.at("stimulate farther back")
        flash_at(self, [w.x_far, w.app.y_center, 0], color=AMBER, run_time=0.3)
        t_f_race = ValueTracker(0.0)
        far_dots = always_redraw(lambda: VGroup(
            Dot([w.x_far + (x_end - w.x_far) * min(1.0, t_f_race.get_value() * 1.25), dual.y_thick, 0], radius=0.13, color=TEAL),
            Dot([w.x_far + (x_end - w.x_far) * min(1.0, t_f_race.get_value() * 0.65), dual.y_thin, 0], radius=0.09, color=TEAL),
        ))
        self.add(far_dots)
        self.play(t_f_race.animate.set_value(0.80), run_time=1.0, rate_func=linear)
        self.remove(far_dots)

        stim_tick_f = Line(w.p_far.pt(0, -0.35), w.p_far.pt(0, 0.55), color=AMBER, stroke_width=4.5)
        self.play(Create(stim_tick_f), run_time=0.2)
        t_f = ValueTracker(0.0)
        live_far = w.p_far.live_curve(lambda t: cm_wave(t, onset_ms=12.0, amp=1.0, width=0.95), t_f, color=CORAL, width=4.5)
        self.add(live_far)
        self.play(t_f.animate.set_value(20.0), run_time=1.7, rate_func=linear)

        on_far = DashedLine(w.p_far.pt(12.0, 1.05), w.p_far.pt(12.0, -0.85), color=AMBER, stroke_width=3.2)
        on_far.layout_ok = True
        arr = DoubleArrow(
            w.p_far.pt(2.0, 0.88),
            w.p_far.pt(12.0, 0.88),
            buff=0.04, color=AMBER, stroke_width=4, tip_length=0.2,
        )
        arr_lab = T("travel between sites", size=24, color=AMBER, weight=BOLD).next_to(arr, UP, buff=0.08)
        self.play(Create(on_far), Create(arr), FadeIn(arr_lab), run_time=0.7)
        self.finish()


# ================================================================== S07: College Predict
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        w = build_college_world(include_traces=True, include_labels=False, include_bracket=False)
        heading = T("Response timing", size=30, color=TEXT, weight=BOLD).move_to([0.9, 3.05, 0])
        tag_sch = scope_tag("schematic")
        self.add(badge, w, heading, tag_sch)

        # Act out near stimulus travel while introducing the near onset
        flash_at(self, [w.x_near, w.app.y_center, 0], color=AMBER, run_time=0.35)
        travel_nerve_pulse(self, w.x_near, w.app.x_junc - 0.14, w.app.y_center, color=TEAL, run_time=1.0, radius=0.14)

        self.at("near the muscle")
        lab_2 = T("2 ms", size=28, color=AMBER, weight=BOLD).move_to(w.p_near.pt(2.0, 1.05) + UP * 0.28)
        self.play(FadeIn(lab_2, scale=0.85), run_time=0.55)
        self.play(w.on_near.animate.set_stroke(width=6), rate_func=there_and_back, run_time=1.4)

        self.at("half a meter")
        brk = Brace(Line([w.x_far, w.app.y_center - 0.14, 0], [w.x_near, w.app.y_center - 0.14, 0]), DOWN, color=AMBER, buff=0.06)
        brk_lab = T("0.5 m", size=26, color=AMBER, weight=BOLD).next_to(brk, DOWN, buff=0.06)
        self.play(Create(brk), FadeIn(brk_lab), run_time=0.75)
        travel_nerve_pulse(self, w.x_far, w.app.x_junc - 0.14, w.app.y_center, color=TEAL, run_time=1.35, radius=0.14)

        self.at("12 milliseconds")
        lab_12 = T("12 ms", size=28, color=AMBER, weight=BOLD).move_to(w.p_far.pt(12.0, 1.05) + UP * 0.28)
        self.play(FadeIn(lab_12, scale=0.85), run_time=0.55)
        self.play(w.on_far.animate.set_stroke(width=6), rate_func=there_and_back, run_time=1.1)

        self.at("how long")
        q_head = T("How long across 0.5 m?", size=32, color=GOLD, weight=BOLD).move_to([0.9, 3.05, 0])
        self.play(swap(heading, q_head, run_time=0.6))

        # Gentle pulse on the two onset markers as requested by script visual note
        self.play(lab_2.animate.scale(1.18), lab_12.animate.scale(1.18), rate_func=there_and_back, run_time=1.1)
        self.finish()


# ================================================================== S08: Predict Pause
class S08Pause(PredictPause):
    QUESTION = ""
    SECONDS = 4.5
    RING_AT = (5.6, -2.5, 0)

    def backdrop(self):
        w = build_college_world(include_traces=True, include_labels=True, include_bracket=True)
        q_head = T("How long across 0.5 m?", size=32, color=GOLD, weight=BOLD).move_to([0.9, 3.05, 0])
        tag_sch = scope_tag("schematic")
        return VGroup(w, q_head, tag_sch)


# ================================================================== S09: College Answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        w = build_college_world(include_traces=True, include_labels=True, include_bracket=True)
        stim_tick_n = Line(w.p_near.pt(0, -0.35), w.p_near.pt(0, 0.55), color=AMBER, stroke_width=4.0)
        stim_tick_f = Line(w.p_far.pt(0, -0.35), w.p_far.pt(0, 0.55), color=AMBER, stroke_width=4.0)
        tag_sch = scope_tag("schematic")
        self.add(badge, w, stim_tick_n, stim_tick_f, tag_sch)

        # ---- Beat 1: Worked math ----
        self.at("10 milliseconds")
        x0_s = w.p_near.pt(0, 0)[0]
        x2_s = w.p_near.pt(2.0, 0)[0]
        sh_near = Rectangle(width=x2_s - x0_s, height=1.10, stroke_width=0, fill_color=GREY, fill_opacity=0.35)
        sh_near.move_to([(x0_s + x2_s) / 2, (w.p_near.y0 + w.p_near.y1) / 2, 0])
        x10_s = w.p_far.pt(10.0, 0)[0]
        x12_s = w.p_far.pt(12.0, 0)[0]
        sh_far = Rectangle(width=x12_s - x10_s, height=1.10, stroke_width=0, fill_color=GREY, fill_opacity=0.35)
        sh_far.move_to([(x10_s + x12_s) / 2, (w.p_far.y0 + w.p_far.y1) / 2, 0])
        sh_lab = T("shared time", size=24, color=TEXT).move_to([x0_s - 0.15, w.p_near.y1 + 0.32, 0], aligned_edge=RIGHT)

        diff_arr = DoubleArrow(
            w.p_far.pt(2.0, 0.90),
            w.p_far.pt(12.0, 0.90),
            buff=0.04, color=AMBER, stroke_width=4, tip_length=0.2,
        )
        m_pos = np.array([-0.55, -3.22, 0.0])
        math1 = M("12 − 2 = 10 ms", size=30, color=AMBER).move_to(m_pos)
        self.play(
            FadeOut(w.axis_lab),
            GrowFromEdge(sh_near, LEFT), GrowFromEdge(sh_far, RIGHT),
            FadeIn(sh_lab), Create(diff_arr), FadeIn(math1),
            run_time=1.2,
        )
        travel_nerve_pulse(self, w.x_far, w.x_near, w.app.y_center, color=AMBER, run_time=1.8, radius=0.14)

        self.at("hundredth of a second")
        math2 = M("10 ms = 0.01 s", size=30, color=AMBER).move_to(m_pos)
        self.play(swap(math1, math2, run_time=0.7))

        self.at("distance over time")
        m_t1 = M("Speed =", size=28, color=TEXT)
        m_t2 = M("0.5 m", size=28, color=AMBER)
        m_t3 = M("/ 0.01 s", size=28, color=TEXT)
        m_t4 = M("= 50 m/s", size=28, color=GOLD)
        VGroup(m_t1, m_t2, m_t3, m_t4).arrange(RIGHT, buff=0.16).move_to(m_pos)
        self.play(swap(math2, m_t1, run_time=0.45))

        self.at("half a meter")
        self.play(FadeIn(m_t2), w.brk_lab.animate.scale(1.25), run_time=0.55)
        self.play(w.brk_lab.animate.scale(1 / 1.25), run_time=0.3)

        self.at("hundredth", nth=1)
        self.play(FadeIn(m_t3), run_time=0.45)

        self.at("50")
        ex_tag = T("example", size=24, color=GOLD).next_to(m_t4, RIGHT, buff=0.22)
        self.play(FadeIn(m_t4), FadeIn(ex_tag), run_time=0.55)

        # ---- Beat 2: Fiber speed scale callback ----
        self.at("50 sits between")
        top_old = VGroup(
            w.app, w.stim_far, w.stim_near, w.rec, w.brk, w.brk_lab,
            m_t1, m_t2, m_t3, m_t4, ex_tag,
        )
        self.play(FadeOut(top_old), run_time=0.45)

        sx0, sx1 = -2.75, 4.95
        sy = 1.85
        scale_line = Line([sx0, sy, 0], [sx1, sy, 0], color=TEXT, stroke_width=4)
        # Linear scale from 1 to 100 m/s
        x_1 = sx0
        x_100 = sx1
        x_50 = sx0 + (sx1 - sx0) * ((50.0 - 1.0) / 99.0)

        t1_tick = Line([x_1, sy - 0.16, 0], [x_1, sy + 0.16, 0], color=TEAL, stroke_width=4)
        t50_tick = Line([x_50, sy - 0.22, 0], [x_50, sy + 0.22, 0], color=AMBER, stroke_width=5)
        t100_tick = Line([x_100, sy - 0.16, 0], [x_100, sy + 0.16, 0], color=SKY, stroke_width=4)

        lbl_1 = T("1 m/s", size=26, color=TEAL, weight=BOLD).next_to(t1_tick, DOWN, buff=0.14)
        lbl_50 = T("50 m/s", size=30, color=AMBER, weight=BOLD).next_to(t50_tick, UP, buff=0.28)
        ex_50 = T("example", size=22, color=GOLD).next_to(lbl_50, UP, buff=0.10)
        lbl_100 = T("100 m/s", size=26, color=SKY, weight=BOLD).next_to(t100_tick, DOWN, buff=0.14)

        pin_50 = Triangle(color=AMBER, fill_color=AMBER, fill_opacity=1.0).scale(0.14).rotate(PI).move_to([x_50, sy + 0.24, 0])

        # Small fiber icons above 1 and 100
        icon_bare = Line([x_1 - 0.48, sy + 0.50, 0], [x_1 + 0.48, sy + 0.50, 0], color=TEAL, stroke_width=4.0)
        icon_ins_line = Line([x_100 - 0.52, sy + 0.50, 0], [x_100 + 0.52, sy + 0.50, 0], color=TEAL, stroke_width=8.0)
        icon_ins_sheaths = VGroup(*[
            RoundedRectangle(corner_radius=0.05, width=0.26, height=0.24, stroke_color=SKY, stroke_width=2, fill_color=SKY, fill_opacity=0.68)
            .move_to([x_100 + dx, sy + 0.50, 0])
            for dx in (-0.30, 0.0, 0.30)
        ])
        icon_ins = VGroup(icon_ins_line, icon_ins_sheaths)

        scale_grp = VGroup(
            scale_line, t1_tick, t50_tick, t100_tick,
            lbl_1, lbl_50, ex_50, lbl_100, pin_50, icon_bare, icon_ins,
        )
        self.play(FadeIn(scale_grp), run_time=0.75)

        # ---- Beat 3: Slower signal comparison and clinical use ----
        self.at("if damage slows")
        tag_50_corner = VGroup(
            T("50 m/s", size=28, color=AMBER, weight=BOLD),
            T("example", size=22, color=GOLD),
        ).arrange(DOWN, buff=0.12).move_to([4.85, 1.80, 0])
        self.play(FadeOut(scale_grp), FadeIn(tag_50_corner), run_time=0.55)

        self.at("starts later")
        slow_onset = 15.6
        c_slow = make_curve_from_xy(
            w.p_far,
            np.linspace(0, 20, 240),
            np.array([cm_wave(t, onset_ms=slow_onset, amp=0.92, width=0.95) for t in np.linspace(0, 20, 240)]),
            color=WARN_RED, width=4.0, dashed=True,
        )
        on_slow = DashedLine(w.p_far.pt(slow_onset, 1.05), w.p_far.pt(slow_onset, -0.85), color=WARN_RED, stroke_width=3.0)
        on_slow.layout_ok = True
        slow_lbl = T("slower signal", size=24, color=WARN_RED, weight=BOLD).move_to(w.p_far.pt(slow_onset + 0.6, 0.85), aligned_edge=LEFT)
        if slow_lbl.get_right()[0] > 6.2:
            slow_lbl.move_to([6.15, slow_lbl.get_center()[1], 0], aligned_edge=RIGHT)

        long_brk = DashedLine(w.p_far.pt(2.0, -1.08), w.p_far.pt(slow_onset, -1.08), color=WARN_RED, stroke_width=3.5)
        long_l = Line(w.p_far.pt(2.0, -0.95), w.p_far.pt(2.0, -1.20), color=WARN_RED, stroke_width=3.0)
        long_r = Line(w.p_far.pt(slow_onset, -0.95), w.p_far.pt(slow_onset, -1.20), color=WARN_RED, stroke_width=3.0)
        long_lbl = T("longer time", size=24, color=WARN_RED, weight=BOLD).next_to(long_brk, DOWN, buff=0.08)

        self.play(
            Create(c_slow), Create(on_slow), FadeIn(slow_lbl),
            Create(long_brk), Create(long_l), Create(long_r), FadeIn(long_lbl),
            run_time=1.1,
        )

        self.at("neurologists use this")
        clin_head = T("locate damaged nerves", size=36, color=GOLD, weight=BOLD).move_to([0.3, 1.80, 0])
        self.play(FadeIn(clin_head, shift=DOWN * 0.10), run_time=0.6)
        self.finish()


# ================================================================== S10: Graduate Controls
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag_sch = scope_tag("schematic")
        frame = RoundedRectangle(corner_radius=0.18, width=10.8, height=4.4, stroke_color=GREY, stroke_width=2.5, fill_color=BG, fill_opacity=0.6).move_to([0.2, -0.45, 0])
        intro_head = T("What could fool you?", size=34, color=GOLD, weight=BOLD).move_to([0.2, 0.90, 0])
        intro_app = build_apparatus(y_center=-0.65, x_left=-3.6, x_junc=0.3, x_right=3.8, muscle_h=1.55, n_fibers=4, nerve_w=8.0)
        self.add(badge, tag_sch, frame, intro_head, intro_app)

        self.at("graduate level what")
        hop_badge(self, badge, 3, run_time=0.6)
        travel_nerve_pulse(self, intro_app.x_left + 0.1, intro_app.x_junc - 0.14, intro_app.y_center, color=TEAL, run_time=0.9, radius=0.13)

        # Panel 1: control: healthy nerve
        self.at("known healthy nerve")
        self.play(FadeOut(VGroup(intro_head, intro_app)), run_time=0.3)
        p1_head = T("control: healthy nerve", size=34, color=TEXT, weight=BOLD).move_to([0.2, 1.25, 0])
        p1_app = build_apparatus(y_center=-0.55, x_left=-4.65, x_junc=-2.25, x_right=-0.55, muscle_h=1.50, n_fibers=4, nerve_w=7.5)
        p1_plot = Plot(box=(0.45, 4.95, -1.65, 0.55), xr=(0, 12), yr=(-0.9, 1.1), color=GREY, stroke=3)
        p1_wire = Line(p1_app.muscle_box.get_right(), [0.45, -0.55, 0], color=CORAL, stroke_width=3)
        p1_wire.layout_ok = True
        p1_tick = Line(p1_plot.pt(0, -0.3), p1_plot.pt(0, 0.45), color=AMBER, stroke_width=4.0)
        c_ref = p1_plot.curve(lambda t: cm_wave(t, onset_ms=3.0, amp=1.0, width=0.9), color=CORAL, width=4.4)
        self.play(
            FadeIn(p1_head), FadeIn(p1_app), Create(p1_wire),
            Create(p1_plot.axes), Create(p1_tick), Create(c_ref),
            run_time=0.9,
        )

        self.at("flat trace")
        c_flat = DashedLine(p1_plot.pt(0, 0), p1_plot.pt(12, 0), color=WARN_RED, stroke_width=4.4, dash_length=0.22)
        warn1 = T("check setup", size=30, color=WARN_RED, weight=BOLD).move_to([2.7, -2.12, 0])
        self.play(FadeOut(c_ref), run_time=0.25)
        self.play(Create(c_flat), FadeIn(warn1), run_time=0.55)

        # Panel 2: same fibers
        self.at("second")
        self.play(FadeOut(VGroup(p1_head, p1_app, p1_wire, p1_plot.axes, p1_tick, c_flat, warn1)), run_time=0.35)
        p2_head = T("same fibers", size=34, color=TEXT, weight=BOLD).move_to([0.2, 1.25, 0])

        app_l = build_apparatus(y_center=-0.45, x_left=-4.65, x_junc=-2.35, x_right=-0.70, muscle_h=1.55, n_fibers=4, nerve_w=6.5)
        app_r = build_apparatus(y_center=-0.45, x_left=1.10, x_junc=3.40, x_right=5.05, muscle_h=1.55, n_fibers=4, nerve_w=6.5)
        app_l.nerve.set_opacity(0.0)
        app_l.terminal.set_opacity(0.0)
        app_r.nerve.set_opacity(0.0)
        app_r.terminal.set_opacity(0.0)

        dual_l = build_dual_insulated_nerve(app_l.x_left, app_l.x_junc, app_l.y_center, dy=0.26, n_seg=3, thick_w=8.5, thin_w=3.8, sheath_h_thick=0.26, sheath_h_thin=0.17)
        dual_r = build_dual_insulated_nerve(app_r.x_left, app_r.x_junc, app_r.y_center, dy=0.26, n_seg=3, thick_w=8.5, thin_w=3.8, sheath_h_thick=0.26, sheath_h_thin=0.17)
        # Keep recording contacts at the exact same relative muscle position
        rec_l = make_record_contact(-1.45, app_l.muscle_box.get_top()[1], height=0.40)
        rec_r = make_record_contact(4.30, app_r.muscle_box.get_top()[1], height=0.40)
        lbl_l = T("near", size=28, color=TEXT, weight=BOLD).move_to([-2.65, -1.65, 0])
        lbl_r = T("far", size=28, color=TEXT, weight=BOLD).move_to([3.05, -1.65, 0])

        jn_l = build_dual_junctions(app_l, dual_l)
        jn_r = build_dual_junctions(app_r, dual_r)
        self.play(
            FadeIn(p2_head),
            FadeIn(app_l), FadeIn(app_r),
            FadeIn(dual_l), FadeIn(dual_r), FadeIn(jn_l), FadeIn(jn_r),
            FadeIn(rec_l), FadeIn(rec_r),
            FadeIn(lbl_l), FadeIn(lbl_r),
            run_time=0.45,
        )

        self.at("both shocks")
        eq_sign = T("=", size=50, color=AMBER, weight=BOLD).move_to([0.2, -0.45, 0])
        eq_lab = T("same fibers", size=26, color=AMBER, weight=BOLD).move_to([0.2, -2.18, 0])
        self.play(
            dual_l.thin_group.animate.set_opacity(0.25),
            dual_r.thin_group.animate.set_opacity(0.25),
            jn_l.j_thin.animate.set_opacity(0.25),
            jn_r.j_thin.animate.set_opacity(0.25),
            dual_l.thick_fiber.animate.set_stroke(width=11.0),
            dual_r.thick_fiber.animate.set_stroke(width=11.0),
            FadeIn(eq_sign), FadeIn(eq_lab),
            run_time=0.65,
        )

        self.at("subtraction fails")
        neq_sign = T("!=", size=48, color=WARN_RED, weight=BOLD).move_to([0.2, -0.45, 0])
        neq_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.10, width=0.92, height=0.82, stroke_color=WARN_RED, stroke_width=3).move_to([0.2, -0.45, 0]),
            num_dashes=16,
        )
        neq_lab = T("subtraction fails", size=26, color=WARN_RED, weight=BOLD).move_to([0.2, -2.18, 0])
        self.play(
            dual_r.thick_group.animate.set_opacity(0.22),
            dual_r.thin_group.animate.set_opacity(1.0),
            jn_r.j_thick.animate.set_opacity(0.22),
            jn_r.j_thin.animate.set_opacity(1.0),
            dual_r.thin_fiber.animate.set_stroke(width=6.0),
            swap(eq_sign, neq_sign, run_time=0.45),
            Create(neq_box),
            swap(eq_lab, neq_lab, run_time=0.45),
            run_time=0.65,
        )
        self.finish()


# ================================================================== S13: Close
class S13Close(SpokenScene):
    def construct(self):
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.75,
            y_bottom=-2.45,
            spacing=1.35,
            text_w=4.9,
            hex_h=0.72,
            level_size=22,
            title_size=22,
            note_size=22,
        )
        tag_sch = scope_tag("schematic")

        # Payoff readout from s09 in right two-thirds (no single EMG trace)
        p_near = Plot(box=(0.45, 5.95, 0.25, 1.35), xr=(0, 20), yr=(-0.85, 1.05), color=GREY, stroke=3)
        p_far = Plot(box=(0.45, 5.95, -1.75, -0.65), xr=(0, 20), yr=(-0.85, 1.05), color=GREY, stroke=3)
        near_lab = T("near", size=24, color=TEXT, weight=BOLD).next_to(p_near.axes, LEFT, buff=0.14)
        far_lab = T("far", size=24, color=TEXT, weight=BOLD).next_to(p_far.axes, LEFT, buff=0.14)

        c_near = p_near.curve(lambda t: cm_wave(t, onset_ms=2.0, amp=1.0, width=0.95), color=CORAL, width=4.2)
        c_far = p_far.curve(lambda t: cm_wave(t, onset_ms=12.0, amp=1.0, width=0.95), color=CORAL, width=4.2)
        stim_tick_n = Line(p_near.pt(0, -0.35), p_near.pt(0, 0.55), color=AMBER, stroke_width=4.0)
        stim_tick_f = Line(p_far.pt(0, -0.35), p_far.pt(0, 0.55), color=AMBER, stroke_width=4.0)
        stim_line = DashedLine(p_near.pt(0, 1.05), p_far.pt(0, -0.85), color=AMBER, stroke_width=2.6)
        stim_line.layout_ok = True
        on_near = DashedLine(p_near.pt(2.0, 1.05), p_near.pt(2.0, -0.85), color=AMBER, stroke_width=2.8)
        on_far = DashedLine(p_far.pt(12.0, 1.05), p_far.pt(12.0, -0.85), color=AMBER, stroke_width=2.8)
        on_near.layout_ok = True
        on_far.layout_ok = True

        lab_2 = T("2 ms", size=24, color=AMBER, weight=BOLD).move_to(p_near.pt(2.0, 1.05) + UP * 0.24)
        lab_12 = T("12 ms", size=24, color=AMBER, weight=BOLD).move_to(p_far.pt(12.0, 1.05) + UP * 0.24)
        gap_arr = DoubleArrow(p_far.pt(2.0, 0.88), p_far.pt(12.0, 0.88), buff=0.04, color=AMBER, stroke_width=3.8, tip_length=0.18)
        gap_lab = T("10 ms", size=24, color=AMBER, weight=BOLD).next_to(gap_arr, UP, buff=0.08)

        res_num = T("50 m/s", size=40, color=AMBER, weight=BOLD)
        res_ex = T("example", size=24, color=GOLD)
        res_grp = VGroup(res_num, res_ex).arrange(RIGHT, buff=0.22).move_to([3.2, -2.55, 0])

        readout = VGroup(
            p_near.axes, p_far.axes, near_lab, far_lab,
            c_near, c_far, stim_tick_n, stim_tick_f, stim_line, on_near, on_far,
            lab_2, lab_12, gap_arr, gap_lab, res_grp,
        )

        # Grade 7 text highlights as the scene opens
        g0 = lad.fill(0, "A stopwatch for nerve signals")
        self.add(lad, g0, readout, tag_sch)

        self.at("response times")
        g1 = lad.fill(1, "Stimulate and record\nmuscle responses")
        self.play(FadeIn(g1), run_time=0.55)

        self.at("known distance")
        g2 = lad.fill(2, "Distance divided by\nresponse time difference")
        self.play(FadeIn(g2), run_time=0.55)

        self.at("gives")
        g3 = lad.fill(3, "Check the setup and assumptions")
        self.play(FadeIn(g3), res_grp.animate.scale(1.08), run_time=0.65)
        self.finish()


# ================================================================== S14: End Card
class S14End(EndCard):
    LINE = "Comparing response times across a known distance\ngives nerve conduction velocity."
