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


# ================================================================== S00: Hook
class S00G7Hook(SpokenScene):
    def construct(self):
        app = build_apparatus(y_center=-0.1, x_left=-5.8, x_junc=0.1, x_right=5.8, muscle_h=3.6, n_fibers=7, nerve_w=13.0)
        veil = RoundedRectangle(corner_radius=0.2, width=12.1, height=4.5,
                                stroke_color=GREY, stroke_width=2, fill_color=GREY, fill_opacity=0.26)
        veil.move_to([0.0, -0.1, 0])
        veil.layout_ok = True

        nerve_tag = T("nerve fiber", size=28, color=TEAL, weight=BOLD).move_to([-2.9, 0.58, 0])
        junc_tag = T("junction", size=26, color=PURPLE, weight=BOLD).move_to([-0.38, 1.80, 0])
        muscle_tag = T("muscle fibers", size=28, color=CORAL, weight=BOLD).move_to([3.1, 2.48, 0])
        tag_sch = scope_tag("schematic")

        self.add(app, veil, nerve_tag, junc_tag, muscle_tag, tag_sch)

        self.at("nerves carry electrical pulses")
        # TEAL pulse travels along the nerve and stops at the terminal
        t_n = ValueTracker(0.0)
        n_pulse = always_redraw(lambda: VGroup(
            Dot([app.x_left + 0.1 + (app.x_junc - 0.16 - app.x_left - 0.1) * t_n.get_value(), app.y_center, 0],
                radius=0.30, color=TEAL).set_opacity(0.35),
            Dot([app.x_left + 0.1 + (app.x_junc - 0.16 - app.x_left - 0.1) * t_n.get_value(), app.y_center, 0],
                radius=0.19, color=TEAL),
        ))
        self.add(n_pulse)
        self.play(t_n.animate.set_value(1.0), run_time=2.2, rate_func=linear)
        stop_ring = Circle(radius=0.16, color=TEAL, stroke_width=4).move_to(app.terminal.get_center())
        stop_ring.layout_ok = True
        self.play(stop_ring.animate.scale(2.1).set_opacity(0.0), run_time=0.45)
        self.remove(stop_ring, n_pulse)

        self.at("muscles make their own")
        flash_at(self, app.junc.get_center(), color=PURPLE, run_time=0.45)
        travel_muscle_pulse(self, app.muscle_x0 + 0.16, app.x_right - 0.18, app.fiber_ys, color=CORAL, run_time=2.2, radius=0.12)

        self.at("nerve speed")
        q_nerve = chip("?", color=AMBER, size=34, pad=0.24)
        q_nerve.move_to([-2.9, 1.38, 0])
        self.play(FadeIn(q_nerve, scale=0.8), run_time=0.35)

        self.at("muscle activity")
        q_muscle = chip("?", color=AMBER, size=34, pad=0.24)
        q_muscle.move_to([3.1, -2.78, 0])
        self.play(FadeIn(q_muscle, scale=0.8), run_time=0.35)

        self.play(q_nerve.animate.scale(1.12), q_muscle.animate.scale(1.12), rate_func=there_and_back, run_time=0.7)
        self.finish()


# ================================================================== S01: Title Card
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Nerve Conduction Velocity and EMG"


# ================================================================== S02: Grade 7 Analogy
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        app = build_apparatus(y_center=0.45, x_left=-5.8, x_junc=0.1, x_right=5.8, muscle_h=2.2, n_fibers=5, nerve_w=10.5)
        veil = RoundedRectangle(corner_radius=0.2, width=12.0, height=2.9,
                                stroke_color=GREY, stroke_width=2, fill_color=GREY, fill_opacity=0.20).move_to([0.0, 0.45, 0])
        veil.layout_ok = True
        tag_sch = scope_tag("schematic")

        self.add(app, veil, badge, tag_sch)
        self.play(FadeOut(veil), run_time=0.8)

        self.at("ncv")
        ncv_lab = chip("NCV", color=TEAL, size=28, pad=0.18).move_to([-2.9, 1.25, 0])
        self.play(FadeIn(ncv_lab, shift=DOWN * 0.12), run_time=0.4)

        self.at("emg")
        rec = make_record_contact(3.2, app.muscle_box.get_top()[1], height=0.52)
        emg_plot = Plot(box=(0.4, 5.7, -2.55, -1.25), xr=(0, 12), yr=(-1.2, 1.2), color=CORAL, stroke=3)
        emg_flat = emg_plot.curve(lambda t: 0.0, color=CORAL, width=3.5)
        emg_lab = T("EMG", size=28, color=CORAL, weight=BOLD).next_to(emg_plot.axes, LEFT, buff=0.22)
        wire = Line(rec.get_bottom(), [3.2, -1.25, 0], color=CORAL, stroke_width=2.5)
        wire.set_opacity(0.0)
        lead_wire = VMobject(stroke_color=CORAL, stroke_width=2.5).set_points_as_corners(
            [rec.get_top(), rec.get_top() + RIGHT * 2.85, [6.05, -1.9, 0], [5.7, -1.9, 0]]
        )
        lead_wire.layout_ok = True
        self.play(FadeIn(rec), Create(lead_wire), Create(emg_plot.axes), FadeIn(emg_flat), FadeIn(emg_lab), run_time=0.65)

        self.at("picture a stopwatch")
        sw_center = np.array([-3.0, -1.85, 0.0])
        sw_r = 0.88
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
        self.play(FadeIn(stopwatch), FadeIn(sw_hand), run_time=0.45)

        self.at("a shock to a nerve starts it")
        stim_x = -4.8
        stim = make_stim_contact(stim_x, app.y_center, height=0.62)
        self.play(FadeIn(stim), run_time=0.2)
        flash_at(self, [stim_x, app.y_center, 0], color=AMBER, run_time=0.3)

        # Sweep hand while TEAL pulse travels, then CORAL pulse spreads
        t_travel = ValueTracker(0.0)
        pulse_m = always_redraw(lambda: Dot(
            [stim_x + (app.x_junc - 0.15 - stim_x) * t_travel.get_value(), app.y_center, 0],
            radius=0.17, color=TEAL,
        ))
        self.add(pulse_m)
        self.play(t_travel.animate.set_value(1.0), ang.animate.set_value(1.55), run_time=1.0, rate_func=linear)
        self.remove(pulse_m)
        flash_at(self, app.junc.get_center(), color=PURPLE, run_time=0.28)
        travel_muscle_pulse(self, app.muscle_x0 + 0.15, app.x_right - 0.2, app.fiber_ys, color=CORAL, run_time=0.65, radius=0.09)

        self.at("stops it")
        self.remove(emg_flat)
        t_emg = ValueTracker(0.0)
        live_emg = emg_plot.live_curve(lambda t: cm_wave(t, onset_ms=2.2, amp=0.95, width=0.85), t_emg, color=CORAL, width=4.5)
        self.add(live_emg)
        self.play(t_emg.animate.set_value(12.0), ang.animate.set_value(2.15), run_time=0.9, rate_func=linear)

        # Replace stopwatch/apparatus with two equal-length nerve paths
        self.at("thin bare fibers")
        old_group = VGroup(app, ncv_lab, rec, lead_wire, emg_plot.axes, emg_lab, live_emg, stopwatch, sw_hand, stim)
        self.play(FadeOut(old_group), run_time=0.45)

        x0, x1 = -4.3, 4.3
        y_bare = 0.55
        y_ins = -1.35

        bare_line = Line([x0, y_bare, 0], [x1, y_bare, 0], color=TEAL, stroke_width=4.0)
        bare_lab = T("about 1 m/s", size=30, color=TEAL, weight=BOLD).next_to(bare_line, UP, buff=0.35).align_to(bare_line, RIGHT)
        bare_name = T("thin bare fiber", size=28, color=TEXT).next_to(bare_line, UP, buff=0.35).align_to(bare_line, LEFT)

        t_slow = ValueTracker(0.0)
        slow_dot = always_redraw(lambda: VGroup(
            Dot([x0 + (x1 - x0) * t_slow.get_value(), y_bare, 0], radius=0.22, color=TEAL).set_opacity(0.32),
            Dot([x0 + (x1 - x0) * t_slow.get_value(), y_bare, 0], radius=0.13, color=TEAL),
        ))
        self.play(Create(bare_line), FadeIn(bare_name), FadeIn(bare_lab), run_time=0.45)
        self.add(slow_dot)
        self.play(t_slow.animate.set_value(0.22), run_time=2.3, rate_func=linear)

        self.at("largest insulated ones")
        ins_line = Line([x0, y_ins, 0], [x1, y_ins, 0], color=TEAL, stroke_width=13.0)
        sheaths = VGroup()
        n_seg = 6
        seg_span = (x1 - x0) / n_seg
        for i in range(n_seg):
            sx = x0 + i * seg_span + seg_span * 0.5
            seg = RoundedRectangle(corner_radius=0.12, width=seg_span * 0.78, height=0.50,
                                   stroke_color=SKY, stroke_width=3, fill_color=SKY, fill_opacity=0.65).move_to([sx, y_ins, 0])
            sheaths.add(seg)
        ins_name = T("thick insulated fiber", size=28, color=SKY, weight=BOLD).next_to(sheaths, UP, buff=0.28).align_to(bare_line, LEFT)
        ins_lab = T("about 100 m/s", size=30, color=SKY, weight=BOLD).next_to(sheaths, UP, buff=0.28).align_to(bare_line, RIGHT)

        t_fast = ValueTracker(0.0)
        fast_dot = always_redraw(lambda: VGroup(
            Dot([x0 + (x1 - x0) * t_fast.get_value(), y_ins, 0], radius=0.30, color=TEAL).set_opacity(0.40),
            Dot([x0 + (x1 - x0) * t_fast.get_value(), y_ins, 0], radius=0.18, color=TEAL),
        ))
        self.play(Create(ins_line), FadeIn(sheaths), FadeIn(ins_name), FadeIn(ins_lab), run_time=0.55)
        self.add(fast_dot)
        self.play(
            t_fast.animate.set_value(1.0),
            t_slow.animate.set_value(0.32),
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


# ================================================================== S04: High School Motor Units & EMG
class S04HsEmg(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag_sch = scope_tag("schematic")

        # Two motor neuron branches feeding two separate muscle fiber groups A (top) and B (bottom)
        y_a = 1.25
        y_b = -0.35
        x_stem = -5.6
        x_fork = -3.4
        x_junc = -1.25
        x_m0 = -0.62
        x_m1 = 5.2

        stem = Line([x_stem, (y_a + y_b) / 2, 0], [x_fork, (y_a + y_b) / 2, 0], color=TEAL, stroke_width=7.5)
        branch_a = Line([x_fork, (y_a + y_b) / 2, 0], [x_junc - 0.12, y_a, 0], color=TEAL, stroke_width=7.5)
        branch_b = Line([x_fork, (y_a + y_b) / 2, 0], [x_junc - 0.12, y_b, 0], color=TEAL, stroke_width=7.5)
        # Keep the two motor neurons visually separate at the left (two separate axons!)
        axon_a = Line([x_stem, y_a, 0], [x_junc - 0.15, y_a, 0], color=TEAL, stroke_width=8)
        axon_b = Line([x_stem, y_b, 0], [x_junc - 0.15, y_b, 0], color=TEAL, stroke_width=8)

        junc_a = RoundedRectangle(corner_radius=0.14, width=0.40, height=1.05, stroke_color=PURPLE, stroke_width=3.5, fill_color=PURPLE, fill_opacity=0.25).move_to([x_junc + 0.10, y_a, 0])
        junc_b = RoundedRectangle(corner_radius=0.14, width=0.40, height=1.05, stroke_color=PURPLE, stroke_width=3.5, fill_color=PURPLE, fill_opacity=0.25).move_to([x_junc + 0.10, y_b, 0])

        fib_a_ys = [y_a + 0.34, y_a, y_a - 0.34]
        fib_b_ys = [y_b + 0.34, y_b, y_b - 0.34]
        fib_a = VGroup(*[Line([x_m0, fy, 0], [x_m1, fy, 0], color=CORAL, stroke_width=7.5) for fy in fib_a_ys])
        fib_b = VGroup(*[Line([x_m0, fy, 0], [x_m1, fy, 0], color=CORAL, stroke_width=7.5) for fy in fib_b_ys])
        for f in (*fib_a, *fib_b):
            f.set_cap_style(CapStyleType.ROUND)

        tag_a = T("A", size=30, color=TEXT, weight=BOLD).move_to([x_m1 + 0.42, y_a, 0])
        tag_b = T("B", size=30, color=TEXT, weight=BOLD).move_to([x_m1 + 0.42, y_b, 0])

        self.add(badge, tag_sch, axon_a, axon_b, junc_a, junc_b, fib_a, fib_b, tag_a, tag_b)

        # Show incoming nerve pulses arriving at both junctions right as the narration starts
        t_in = ValueTracker(0.0)
        p_in = always_redraw(lambda: VGroup(
            Dot([x_stem + 0.1 + (x_junc - 0.18 - x_stem - 0.1) * t_in.get_value(), y_a, 0], radius=0.14, color=TEAL),
            Dot([x_stem + 0.1 + (x_junc - 0.18 - x_stem - 0.1) * t_in.get_value(), y_b, 0], radius=0.14, color=TEAL),
        ))
        self.add(p_in)
        self.play(t_in.animate.set_value(1.0), run_time=2.0, rate_func=linear)
        self.remove(p_in)

        self.at("releases a chemical")
        rng = np.random.default_rng(7)
        dots_a = VGroup(*[Dot([x_junc + 0.02, y_a + rng.uniform(-0.34, 0.34), 0], radius=0.055, color=TEXT) for _ in range(10)])
        dots_b = VGroup(*[Dot([x_junc + 0.02, y_b + rng.uniform(-0.34, 0.34), 0], radius=0.055, color=TEXT) for _ in range(10)])
        self.add(dots_a, dots_b)
        self.play(
            dots_a.animate.shift(RIGHT * 0.48),
            dots_b.animate.shift(RIGHT * 0.48),
            run_time=1.35,
            rate_func=linear,
        )
        self.play(FadeOut(dots_a), FadeOut(dots_b), run_time=0.25)

        self.at("triggers electrical pulses")
        travel_muscle_pulse(self, x_m0 + 0.1, x_m1 - 0.1, fib_a_ys + fib_b_ys, color=CORAL, run_time=2.2, radius=0.10)

        self.at("motor unit")
        unit_box = SurroundingRectangle(VGroup(axon_a, junc_a, fib_a, tag_a), color=GOLD, stroke_width=3, buff=0.14, corner_radius=0.14)
        unit_box.layout_ok = True
        unit_lab = T("motor unit", size=28, color=GOLD, weight=BOLD).next_to(unit_box, UP, buff=0.14).move_to([0.2, y_a + 0.90, 0])
        self.play(
            Create(unit_box), FadeIn(unit_lab),
            axon_b.animate.set_opacity(0.32), junc_b.animate.set_opacity(0.32),
            fib_b.animate.set_opacity(0.32), tag_b.animate.set_opacity(0.32),
            run_time=0.65,
        )
        # Keep motor unit A active while the narrator finishes defining it
        travel_nerve_pulse(self, x_stem + 0.1, x_junc - 0.18, y_a, color=TEAL, run_time=1.6, radius=0.14)
        travel_muscle_pulse(self, x_m0 + 0.1, x_m1 - 0.1, fib_a_ys, color=CORAL, run_time=1.5, radius=0.10)

        self.at("fire together")
        travel_nerve_pulse(self, x_stem + 0.1, x_junc - 0.18, y_a, color=TEAL, run_time=0.85, radius=0.14)
        travel_muscle_pulse(self, x_m0 + 0.1, x_m1 - 0.1, fib_a_ys, color=CORAL, run_time=1.0, radius=0.10)

        self.at("emg")
        self.play(
            FadeOut(unit_box), FadeOut(unit_lab),
            axon_b.animate.set_opacity(1.0), junc_b.animate.set_opacity(1.0),
            fib_b.animate.set_opacity(1.0), tag_b.animate.set_opacity(1.0),
            run_time=0.4,
        )
        rec = make_record_contact(3.2, y_a + 0.42, height=0.48)
        emg_plot = Plot(box=(-4.2, 4.9, -2.95, -1.45), xr=(0, 3.0), yr=(-1.6, 1.6), color=CORAL, stroke=3)
        emg_title = T("EMG", size=28, color=CORAL, weight=BOLD).next_to(emg_plot.axes, LEFT, buff=0.25)

        times = np.linspace(0, 3.0, 260)
        spikes_a = [0.25, 0.72, 1.18, 1.62, 2.08, 2.52]
        spikes_b = [1.50, 1.88, 2.24, 2.66, 2.86]
        wave_a = spike_train_wave(times, spikes_a, amp=0.58, width=0.042)
        wave_ab = wave_a + spike_train_wave(times, spikes_b, amp=0.68, width=0.036)

        def emg_fn(t):
            idx = int(np.clip(t / 3.0 * (len(times) - 1), 0, len(times) - 1))
            return float(wave_ab[idx])

        t_emg = ValueTracker(0.0)
        live_emg = emg_plot.live_curve(emg_fn, t_emg, color=CORAL, width=4.0)

        def active_pulses():
            t = t_emg.get_value()
            grp = VGroup()
            nerve_dur = 0.16
            mus_dur = 0.24
            for st_list, y_ax, fib_ys in (
                (spikes_a, y_a, fib_a_ys),
                (spikes_b, y_b, fib_b_ys),
            ):
                for ts in st_list:
                    if ts - nerve_dur <= t < ts:
                        u = (t - (ts - nerve_dur)) / nerve_dur
                        px = (x_stem + 0.1) + (x_junc - 0.18 - (x_stem + 0.1)) * u
                        grp.add(Dot([px, y_ax, 0], radius=0.14, color=TEAL))
                    elif ts <= t <= ts + mus_dur:
                        u = (t - ts) / mus_dur
                        px = (x_m0 + 0.1) + (x_m1 - 0.1 - (x_m0 + 0.1)) * u
                        for fy in fib_ys:
                            grp.add(Dot([px, fy, 0], radius=0.095, color=CORAL))
            return grp

        live_pulses = always_redraw(active_pulses)
        self.play(
            FadeIn(rec), Create(emg_plot.axes), FadeIn(emg_title),
            axon_b.animate.set_opacity(0.32), junc_b.animate.set_opacity(0.32),
            fib_b.animate.set_opacity(0.32), tag_b.animate.set_opacity(0.32),
            run_time=0.35,
        )
        self.add(live_emg, live_pulses)

        # Phase 1: A fires alone (0 -> 1.45 s)
        self.play(t_emg.animate.set_value(1.45), run_time=1.35, rate_func=linear)
        # Phase 2: B joins and overlaps (1.45 -> 3.0 s)
        self.play(
            t_emg.animate.set_value(3.0),
            UpdateFromAlphaFunc(
                VGroup(axon_b, fib_b, tag_b),
                lambda m, a: m.set_opacity(0.32 + 0.68 * min(1.0, a * 5.0)),
            ),
            UpdateFromAlphaFunc(
                junc_b,
                lambda m, a: m.set_stroke(opacity=0.32 + 0.68 * min(1.0, a * 5.0)).set_fill(
                    opacity=0.08 + 0.17 * min(1.0, a * 5.0)
                ),
            ),
            run_time=2.2,
            rate_func=linear,
        )
        self.remove(live_pulses)
        self.finish()


# ================================================================== S05: High School Uses
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag_sch = scope_tag("schematic")

        app = build_apparatus(y_center=-0.25, x_left=-5.9, x_junc=-3.55, x_right=-1.35, muscle_h=1.85, n_fibers=5, nerve_w=9.0)
        self.add(badge, tag_sch, app)

        def make_job_row(y, title, icon):
            lab = T(title, size=29, color=TEXT, weight=BOLD).move_to([1.35, y, 0], aligned_edge=LEFT)
            icon.move_to([0.1, y, 0])
            return VGroup(icon, lab)

        # 1. Neurologist: nerve line with AMBER timing mark
        self.at("neurologists")
        i_nerve = VGroup(
            Line([-0.82, 0, 0], [0.82, 0, 0], color=TEAL, stroke_width=7),
            Line([-0.38, -0.30, 0], [-0.38, 0.30, 0], color=AMBER, stroke_width=4.5),
            Line([0.38, -0.30, 0], [0.38, 0.30, 0], color=AMBER, stroke_width=4.5),
        )
        row1 = make_job_row(1.50, "neurologist", i_nerve)
        self.play(FadeIn(row1, shift=RIGHT * 0.2), run_time=0.45)
        travel_nerve_pulse(self, app.x_left + 0.1, app.x_junc - 0.14, app.y_center, color=TEAL, run_time=1.8, radius=0.13)

        # 2. Physical therapist: small muscle monitor with neutral CORAL activity trace
        self.at("physical therapists")
        mon_box = RoundedRectangle(corner_radius=0.10, width=1.60, height=0.92, stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.95)
        xs = np.linspace(-0.64, 0.64, 60)
        ys = np.array([0.28 * np.sin(x * 15.0) * np.exp(-abs(x) * 2.2) for x in xs])
        mon_trace = VMobject(stroke_color=CORAL, stroke_width=3.2).set_points_as_corners([[x, y, 0] for x, y in zip(xs, ys)])
        i_pt = VGroup(mon_box, mon_trace)
        row2 = make_job_row(-0.20, "physical therapist", i_pt)
        self.play(FadeIn(row2, shift=RIGHT * 0.2), run_time=0.45)
        travel_muscle_pulse(self, app.muscle_x0 + 0.12, app.x_right - 0.14, app.fiber_ys, color=CORAL, run_time=1.8, radius=0.08)

        # 3. Biomechanics researcher: two stacked CORAL traces with AMBER timing marks
        self.at("biomechanics")
        tr1 = VMobject(stroke_color=CORAL, stroke_width=3.0).set_points_as_corners(
            [[x, 0.26 + 0.19 * np.sin((x + 0.2) * 14.0) * np.exp(-((x + 0.2) * 5.0) ** 2), 0] for x in np.linspace(-0.78, 0.78, 50)]
        )
        tr2 = VMobject(stroke_color=CORAL, stroke_width=3.0).set_points_as_corners(
            [[x, -0.26 + 0.19 * np.sin((x - 0.2) * 14.0) * np.exp(-((x - 0.2) * 5.0) ** 2), 0] for x in np.linspace(-0.78, 0.78, 50)]
        )
        mk1 = Line([-0.26, 0.04, 0], [-0.26, 0.46, 0], color=AMBER, stroke_width=3.5)
        mk2 = Line([0.16, -0.46, 0], [0.16, -0.04, 0], color=AMBER, stroke_width=3.5)
        i_bio = VGroup(tr1, tr2, mk1, mk2)
        row3 = make_job_row(-1.90, "biomechanics researcher", i_bio)
        self.play(FadeIn(row3, shift=RIGHT * 0.2), run_time=0.45)
        travel_nerve_pulse(self, app.x_left + 0.1, app.x_junc - 0.14, app.y_center, color=TEAL, run_time=1.5, radius=0.13)
        self.finish()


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
        tag_sch = scope_tag("schematic")
        self.add(badge, w, tag_sch)

        self.at("college level how")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("plot of muscle voltage")
        travel_nerve_pulse(self, w.x_near, w.app.x_junc - 0.14, w.app.y_center, color=TEAL, run_time=0.7, radius=0.13)
        t_n = ValueTracker(0.0)
        live_near = w.p_near.live_curve(lambda t: cm_wave(t, onset_ms=2.0, amp=1.0, width=0.95), t_n, color=CORAL, width=4.5)
        self.add(live_near)
        self.play(t_n.animate.set_value(20.0), run_time=2.3, rate_func=linear)

        self.at("from each stimulus")
        stim_line = DashedLine(w.p_near.pt(0, 1.05), w.p_far.pt(0, -0.85), color=AMBER, stroke_width=3)
        stim_line.layout_ok = True
        self.play(Create(stim_line), run_time=0.7)

        self.at("responses start")
        on_near = DashedLine(w.p_near.pt(2.0, 1.05), w.p_near.pt(2.0, -0.85), color=AMBER, stroke_width=3)
        on_near.layout_ok = True
        self.play(Create(on_near), run_time=0.7)

        self.at("fastest fibers")
        travel_nerve_pulse(self, w.x_near, w.app.x_junc - 0.14, w.app.y_center, color=TEAL, run_time=1.35, radius=0.15)
        travel_muscle_pulse(self, w.app.muscle_x0 + 0.12, w.app.x_right - 0.14, w.app.fiber_ys, color=CORAL, run_time=0.7, radius=0.07)

        self.at("stimulate farther back")
        flash_at(self, [w.x_far, w.app.y_center, 0], color=AMBER, run_time=0.35)
        travel_nerve_pulse(self, w.x_far, w.app.x_junc - 0.14, w.app.y_center, color=TEAL, run_time=1.3, radius=0.14)
        t_f = ValueTracker(0.0)
        live_far = w.p_far.live_curve(lambda t: cm_wave(t, onset_ms=12.0, amp=1.0, width=0.95), t_f, color=CORAL, width=4.5)
        self.add(live_far)
        self.play(t_f.animate.set_value(20.0), run_time=2.0, rate_func=linear)

        on_far = DashedLine(w.p_far.pt(12.0, 1.05), w.p_far.pt(12.0, -0.85), color=AMBER, stroke_width=3)
        on_far.layout_ok = True
        self.play(Create(on_far), run_time=0.45)

        self.at("travel time between sites")
        arr = DoubleArrow(
            w.p_far.pt(2.0, 0.90),
            w.p_far.pt(12.0, 0.90),
            buff=0.04, color=AMBER, stroke_width=4, tip_length=0.2,
        )
        arr_lab = T("travel between sites", size=24, color=AMBER, weight=BOLD).next_to(arr, UP, buff=0.08)
        self.play(Create(arr), FadeIn(arr_lab), run_time=0.8)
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
        tag_sch = scope_tag("schematic")
        self.add(badge, w, tag_sch)

        self.at("10 milliseconds")
        # Shade shared 0..2 ms on both traces
        x0_s = w.p_near.pt(0, 0)[0]
        x2_s = w.p_near.pt(2.0, 0)[0]
        sh_near = Rectangle(width=x2_s - x0_s, height=1.10, stroke_width=0, fill_color=GREY, fill_opacity=0.35)
        sh_near.move_to([(x0_s + x2_s) / 2, (w.p_near.y0 + w.p_near.y1) / 2, 0])
        sh_far = Rectangle(width=x2_s - x0_s, height=1.10, stroke_width=0, fill_color=GREY, fill_opacity=0.35)
        sh_far.move_to([(x0_s + x2_s) / 2, (w.p_far.y0 + w.p_far.y1) / 2, 0])
        sh_lab = T("shared time", size=24, color=TEXT).move_to([(x0_s + x2_s) / 2 + 0.05, w.p_near.y1 + 0.30, 0])
        # Shift 2 ms label right slightly so it doesn't touch shared time
        sh_lab.move_to([x0_s - 0.15, w.p_near.y1 + 0.32, 0], aligned_edge=RIGHT)

        diff_arr = DoubleArrow(
            w.p_far.pt(2.0, 0.90),
            w.p_far.pt(12.0, 0.90),
            buff=0.04, color=AMBER, stroke_width=4, tip_length=0.2,
        )
        m_pos = np.array([-0.55, -3.28, 0.0])
        math1 = M("12 − 2 = 10 ms", size=30, color=AMBER).move_to(m_pos)
        self.play(FadeOut(w.axis_lab), GrowFromEdge(sh_near, LEFT), GrowFromEdge(sh_far, LEFT), FadeIn(sh_lab), Create(diff_arr), FadeIn(math1), run_time=1.3)

        # Show the pulse traveling between the two sites while explaining subtraction
        travel_nerve_pulse(self, w.x_far, w.x_near, w.app.y_center, color=AMBER, run_time=1.9, radius=0.14)

        self.at("100th of a second")
        math2 = M("10 ms = 0.01 s", size=30, color=AMBER).move_to(m_pos)
        self.play(swap(math1, math2, run_time=0.8))

        self.at("distance over time")
        m_t1 = M("Speed =", size=28, color=TEXT)
        m_t2 = M("0.5 m", size=28, color=AMBER)
        m_t3 = M("/ 0.01 s", size=28, color=TEXT)
        m_t4 = M("= 50 m/s", size=28, color=GOLD)
        eq = VGroup(m_t1, m_t2, m_t3, m_t4).arrange(RIGHT, buff=0.16).move_to(m_pos)
        self.play(swap(math2, m_t1, run_time=0.5))

        self.at("half a meter")
        self.play(FadeIn(m_t2), w.brk_lab.animate.scale(1.22), run_time=0.55)
        self.play(w.brk_lab.animate.scale(1 / 1.22), run_time=0.35)

        self.at("hundredth", nth=1)
        self.play(FadeIn(m_t3), run_time=0.5)

        self.at("50")
        ex_tag = T("example", size=24, color=GOLD).next_to(m_t4, RIGHT, buff=0.22)
        self.play(FadeIn(m_t4), FadeIn(ex_tag), run_time=0.6)
        self.finish()


# ================================================================== S10: Graduate Controls
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag_sch = scope_tag("schematic")
        frame = RoundedRectangle(corner_radius=0.18, width=10.6, height=4.2, stroke_color=GREY, stroke_width=2.5, fill_color=BG, fill_opacity=0.6).move_to([0.2, -0.45, 0])
        intro_head = T("What could fool you?", size=34, color=GOLD, weight=BOLD).move_to([0.2, 0.85, 0])
        intro_app = build_apparatus(y_center=-0.65, x_left=-3.6, x_junc=0.3, x_right=3.8, muscle_h=1.55, n_fibers=4, nerve_w=8.0)
        self.add(badge, tag_sch, frame, intro_head, intro_app)

        self.at("graduate level what")
        hop_badge(self, badge, 3, run_time=0.6)
        travel_nerve_pulse(self, intro_app.x_left + 0.1, intro_app.x_junc - 0.14, intro_app.y_center, color=TEAL, run_time=1.0, radius=0.13)

        # Panel 1: Relaxed baseline vs noise or tension
        self.at("relaxed")
        self.play(FadeOut(VGroup(intro_head, intro_app)), run_time=0.3)
        p1_head = T("relaxed baseline", size=32, color=TEXT, weight=BOLD).move_to([0.2, 1.22, 0])
        p1_plot = Plot(box=(-4.2, 4.6, -1.78, 0.72), xr=(0, 10), yr=(-1.2, 1.2), color=GREY, stroke=3)
        rng1 = np.random.default_rng(11)
        xs = np.linspace(0, 10, 180)
        ys_quiet = 0.08 * np.sin(xs * 4.5) + rng1.normal(0, 0.025, size=len(xs))
        c_quiet = make_curve_from_xy(p1_plot, xs, ys_quiet, color=CORAL, width=4.2)
        self.play(FadeIn(p1_head), Create(p1_plot.axes), Create(c_quiet), run_time=1.6)

        self.at("extra signal warns")
        ys_busy = 0.55 * np.sin(xs * 14.0) + 0.32 * np.cos(xs * 23.0) + rng1.normal(0, 0.16, size=len(xs))
        c_busy = make_curve_from_xy(p1_plot, xs, ys_busy, color=WARN_RED, width=4.0, dashed=False)
        warn1 = T("noise or tension", size=28, color=WARN_RED, weight=BOLD).move_to([0.2, -2.20, 0])
        self.play(FadeOut(c_quiet), run_time=0.25)
        self.play(FadeIn(c_busy), FadeIn(warn1), run_time=0.65)

        # Panel 2: Reference nerve vs flat trace
        self.at("known healthy nerve")
        self.play(FadeOut(VGroup(p1_head, p1_plot.axes, c_busy, warn1)), run_time=0.35)
        p2_head = T("reference nerve", size=32, color=TEXT, weight=BOLD).move_to([0.2, 1.22, 0])
        ref_nerve = Line([-4.2, 0.62, 0], [-1.2, 0.62, 0], color=TEAL, stroke_width=8)
        p2_plot = Plot(box=(-4.2, 4.6, -1.78, 0.32), xr=(0, 12), yr=(-1.0, 1.2), color=GREY, stroke=3)
        c_ref = p2_plot.curve(lambda t: cm_wave(t, onset_ms=3.0, amp=1.0, width=0.9), color=CORAL, width=4.4)
        self.play(FadeIn(p2_head), Create(ref_nerve), Create(p2_plot.axes), Create(c_ref), run_time=1.0)

        self.at("if not")
        c_flat = DashedLine(p2_plot.pt(0, 0), p2_plot.pt(12, 0), color=WARN_RED, stroke_width=4.4, dash_length=0.22)
        warn2 = T("check setup", size=28, color=WARN_RED, weight=BOLD).move_to([0.2, -2.20, 0])
        self.play(FadeOut(c_ref), run_time=0.25)
        self.play(Create(c_flat), FadeIn(warn2), run_time=0.55)

        # Panel 3: Same fibers activated in near and far trials
        self.at("subtracting only works")
        self.play(FadeOut(VGroup(p2_head, ref_nerve, p2_plot.axes, c_flat, warn2)), run_time=0.35)
        p3_head = T("same fibers", size=32, color=TEXT, weight=BOLD).move_to([0.2, 1.15, 0])
        app_l = build_apparatus(y_center=-0.55, x_left=-4.65, x_junc=-2.25, x_right=-0.65, muscle_h=1.55, n_fibers=4, nerve_w=6.5)
        app_r = build_apparatus(y_center=-0.55, x_left=1.05, x_junc=3.45, x_right=5.05, muscle_h=1.55, n_fibers=4, nerve_w=6.5)
        stim_l = make_stim_contact(-2.95, app_l.y_center, height=0.45)
        stim_r = make_stim_contact(1.65, app_r.y_center, height=0.45)
        rec_l = make_record_contact(-1.35, app_l.muscle_box.get_top()[1], height=0.40)
        rec_r = make_record_contact(4.35, app_r.muscle_box.get_top()[1], height=0.40)
        eq_sign = T("=", size=48, color=AMBER, weight=BOLD).move_to([0.2, -0.55, 0])
        lbl_l = T("near", size=26, color=TEXT).next_to(app_l.muscle_box, DOWN, buff=0.22).set_x(-2.65)
        lbl_r = T("far", size=26, color=TEXT).next_to(app_r.muscle_box, DOWN, buff=0.22).set_x(3.05)

        self.play(
            FadeIn(p3_head), FadeIn(app_l), FadeIn(app_r),
            FadeIn(stim_l), FadeIn(stim_r), FadeIn(rec_l), FadeIn(rec_r),
            FadeIn(eq_sign), FadeIn(lbl_l), FadeIn(lbl_r),
            run_time=0.7,
        )
        # Highlight matching fiber bundles simultaneously
        self.play(
            app_l.fibers.animate.set_color(AMBER),
            app_r.fibers.animate.set_color(AMBER),
            rate_func=there_and_back,
            run_time=1.0,
        )
        self.finish()


# ================================================================== S11: Graduate Limits
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag_sch = scope_tag("schematic")

        # Muscle groups A & B with single combined CORAL recording trace
        y_a, y_b = 1.45, 0.25
        fib_a_ys = [y_a + 0.24, y_a, y_a - 0.24]
        fib_b_ys = [y_b + 0.24, y_b, y_b - 0.24]
        fib_a = VGroup(*[Line([-2.8, fy, 0], [3.2, fy, 0], color=CORAL, stroke_width=7) for fy in fib_a_ys])
        fib_b = VGroup(*[Line([-2.8, fy, 0], [3.2, fy, 0], color=CORAL, stroke_width=7).set_opacity(0.32) for fy in fib_b_ys])
        tag_a = T("A", size=28, color=TEXT, weight=BOLD).move_to([-3.2, y_a, 0])
        tag_b = T("B", size=28, color=TEXT, weight=BOLD).move_to([-3.2, y_b, 0])

        # Force bar on right
        fb_bg = RoundedRectangle(corner_radius=0.08, width=0.45, height=2.2, stroke_color=AMBER, stroke_width=2.5).move_to([4.5, 0.85, 0])
        force_t = ValueTracker(0.18)
        fb_fill = always_redraw(lambda: Rectangle(
            width=0.35, height=max(0.12, 2.04 * force_t.get_value()),
            stroke_width=0, fill_color=AMBER, fill_opacity=0.85,
        ).move_to([4.5, 0.85 - 1.02 + max(0.12, 2.04 * force_t.get_value()) / 2, 0]))
        fb_lab = T("force", size=24, color=AMBER, weight=BOLD).next_to(fb_bg, DOWN, buff=0.12)

        emg_plot = Plot(box=(-4.2, 4.6, -2.85, -0.95), xr=(0, 6.0), yr=(-1.8, 1.8), color=CORAL, stroke=3)
        emg_lab = T("EMG", size=26, color=CORAL, weight=BOLD).next_to(emg_plot.axes, LEFT, buff=0.22)

        times = np.linspace(0, 6.0, 360)
        spikes_low = [0.35, 1.05, 1.75]
        spikes_high = [2.20, 2.48, 2.75, 3.00, 3.22, 3.45, 3.68, 3.92, 4.16, 4.40, 4.64, 4.88, 5.12, 5.36, 5.60, 5.84]
        spikes_b = [2.35, 2.66, 2.94, 3.18, 3.42, 3.64, 3.88, 4.12, 4.38, 4.62, 4.85, 5.10, 5.32, 5.56, 5.78]
        wave_all = (
            spike_train_wave(times, spikes_low, amp=0.52, width=0.05)
            + spike_train_wave(times, spikes_high, amp=0.72, width=0.042)
            + spike_train_wave(times, spikes_b, amp=0.78, width=0.038)
        )

        def emg_fn(t):
            idx = int(np.clip(t / 6.0 * (len(times) - 1), 0, len(times) - 1))
            return float(wave_all[idx])

        t_emg = ValueTracker(0.0)
        live_emg = emg_plot.live_curve(emg_fn, t_emg, color=CORAL, width=4.0)

        self.add(badge, tag_sch, fib_a, fib_b, tag_a, tag_b, fb_bg, fb_fill, fb_lab, emg_plot.axes, emg_lab, live_emg)

        self.at("stronger contractions")
        self.play(t_emg.animate.set_value(2.0), run_time=1.4, rate_func=linear)
        self.play(
            force_t.animate.set_value(0.95),
            fib_b.animate.set_opacity(1.0),
            t_emg.animate.set_value(6.0),
            run_time=3.2,
            rate_func=linear,
        )

        self.at("their signals overlap")
        t_left = chip("more units", color=TEXT, size=24, pad=0.14)
        t_q = T("?", size=34, color=AMBER, weight=BOLD)
        t_right = chip("faster firing", color=TEXT, size=24, pad=0.14)
        amb = VGroup(t_left, t_q, t_right).arrange(RIGHT, buff=0.22).move_to([0.2, -3.22, 0])
        self.play(FadeIn(amb), run_time=0.55)

        self.at("speed alone")
        old_all = VGroup(fib_a, fib_b, tag_a, tag_b, fb_bg, fb_fill, fb_lab, emg_plot.axes, emg_lab, live_emg, amb)
        self.play(FadeOut(old_all), run_time=0.45)

        # Two separate thin TEAL sensory fibers running at the same slow illustrative speed
        fx0, fx1 = -4.2, 4.2
        y1, y2 = 0.75, -1.15
        sf1 = Line([fx0, y1, 0], [fx1, y1, 0], color=TEAL, stroke_width=4.5)
        sf2 = Line([fx0, y2, 0], [fx1, y2, 0], color=TEAL, stroke_width=4.5)
        t_sf = ValueTracker(0.0)
        d1 = always_redraw(lambda: Dot([fx0 + (fx1 - fx0) * t_sf.get_value(), y1, 0], radius=0.14, color=TEAL))
        d2 = always_redraw(lambda: Dot([fx0 + (fx1 - fx0) * t_sf.get_value(), y2, 0], radius=0.14, color=TEAL))
        self.play(Create(sf1), Create(sf2), run_time=0.45)
        self.add(d1, d2)
        self.play(t_sf.animate.set_value(0.58), run_time=2.3, rate_func=linear)

        self.at("touch")
        lab_touch = T("touch", size=30, color=TEXT, weight=BOLD).next_to(sf1, UP, buff=0.28).align_to(sf1, LEFT)
        self.play(FadeIn(lab_touch), t_sf.animate.set_value(0.76), run_time=0.7, rate_func=linear)

        self.at("pain")
        lab_pain = T("pain", size=30, color=TEXT, weight=BOLD).next_to(sf2, UP, buff=0.28).align_to(sf2, LEFT)
        self.play(FadeIn(lab_pain), t_sf.animate.set_value(0.95), run_time=0.8, rate_func=linear)
        self.finish()


# ================================================================== S12: Graduate Enabled
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag_sch = scope_tag("schematic")
        app = build_apparatus(y_center=-0.25, x_left=-5.9, x_junc=-3.55, x_right=-1.35, muscle_h=1.85, n_fibers=5, nerve_w=9.0)
        self.add(badge, tag_sch, app)

        def row(y, icon, label):
            icon.move_to([0.1, y, 0])
            lab = T(label, size=28, color=TEXT, weight=BOLD).move_to([1.50, y, 0], aligned_edge=LEFT)
            return VGroup(icon, lab)

        # 1. Fiber speed mapping
        self.at("mapping nerve fiber speeds")
        sc_line = Line([-0.82, 0, 0], [0.82, 0, 0], color=TEXT, stroke_width=4)
        sc_ticks = VGroup(*[Line([x, -0.18, 0], [x, 0.18, 0], color=TEAL, stroke_width=3.5) for x in np.linspace(-0.65, 0.65, 5)])
        r1 = row(1.50, VGroup(sc_line, sc_ticks), "fiber speed mapping")
        self.play(FadeIn(r1, shift=RIGHT * 0.2), run_time=0.45)

        # 2. Motor unit decomposition
        self.at("motor unit decomposition")
        box = RoundedRectangle(corner_radius=0.08, width=0.72, height=0.72, stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.9)
        in_w = VMobject(stroke_color=CORAL, stroke_width=2.8).set_points_as_corners(
            [[x, 0.20 * np.sin((x + 0.68) * 28.0), 0] for x in np.linspace(-0.88, -0.38, 22)]
        )
        out_a = VGroup(Line([0.38, 0.20, 0], [0.80, 0.20, 0], color=TEXT, stroke_width=3), T("A", size=24, color=TEXT, weight=BOLD).move_to([0.98, 0.20, 0]))
        out_b = VGroup(Line([0.38, -0.20, 0], [0.80, -0.20, 0], color=TEXT, stroke_width=3), T("B", size=24, color=TEXT, weight=BOLD).move_to([0.98, -0.20, 0]))
        r2 = row(-0.20, VGroup(box, in_w, out_a, out_b), "motor unit decomposition")
        self.play(FadeIn(r2, shift=RIGHT * 0.2), run_time=0.45)

        # 3. EMG robotics: boxy mechanical two-jaw gripper wired to CORAL EMG wave
        self.at("emg")
        wave = VMobject(stroke_color=CORAL, stroke_width=3.0).set_points_as_corners(
            [[x, 0.18 * np.sin((x + 0.68) * 26.0), 0] for x in np.linspace(-0.92, -0.40, 22)]
        )
        wire = Line([-0.40, 0, 0], [-0.08, 0, 0], color=CORAL, stroke_width=3)
        palm = Rectangle(width=0.38, height=0.58, stroke_color=TEXT, stroke_width=2.5, fill_color=GREY, fill_opacity=0.4).move_to([0.14, 0, 0])
        jaw_t = Line([0.33, 0.20, 0], [0.76, 0.30, 0], color=TEXT, stroke_width=5.5)
        jaw_b = Line([0.33, -0.20, 0], [0.76, -0.30, 0], color=TEXT, stroke_width=5.5)
        r3 = row(-1.90, VGroup(wave, wire, palm, jaw_t, jaw_b), "EMG robotics")
        self.play(FadeIn(r3, shift=RIGHT * 0.2), run_time=0.45)
        travel_nerve_pulse(self, app.x_left + 0.1, app.x_junc - 0.14, app.y_center, color=TEAL, run_time=1.0, radius=0.13)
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
            text_w=5.7,
            hex_h=0.72,
            level_size=22,
            title_size=23,
            note_size=22,
        )
        tag_sch = scope_tag("schematic")

        # Carried apparatus and single combined CORAL trace on the right side
        app = build_apparatus(y_center=0.65, x_left=1.35, x_junc=3.75, x_right=6.05, muscle_h=1.45, n_fibers=4, nerve_w=7.5)
        s1 = make_stim_contact(1.80, app.y_center, height=0.42)
        s2 = make_stim_contact(2.90, app.y_center, height=0.42)
        rec = make_record_contact(5.1, app.muscle_box.get_top()[1], height=0.38)
        emg_plot = Plot(box=(1.4, 6.05, -2.05, -0.75), xr=(0, 12), yr=(-1.1, 1.2), color=CORAL, stroke=3)
        emg_lab = T("EMG", size=24, color=CORAL, weight=BOLD).next_to(emg_plot.axes, UP, buff=0.08).align_to(emg_plot.axes, LEFT)

        t_emg = ValueTracker(0.0)
        live_emg = emg_plot.live_curve(lambda t: cm_wave(t, onset_ms=2.2, amp=0.95, width=0.9), t_emg, color=CORAL, width=4.2)

        self.add(lad, app, s1, s2, rec, emg_plot.axes, emg_lab, live_emg, tag_sch)

        self.at("comparing")
        g0 = lad.fill(0, "A stopwatch for nerve signals")
        self.play(FadeIn(g0), t_emg.animate.set_value(2.5), run_time=0.65)

        self.at("times")
        g1 = lad.fill(1, "Stimulate and record\nmuscle responses")
        self.play(FadeIn(g1), t_emg.animate.set_value(5.0), run_time=0.65)

        self.at("known")
        g2 = lad.fill(2, "Distance divided by\nresponse time difference")
        self.play(FadeIn(g2), t_emg.animate.set_value(8.0), run_time=0.65)

        self.at("gives")
        g3 = lad.fill(3, "Check the setup and assumptions")
        self.play(FadeIn(g3), t_emg.animate.set_value(12.0), run_time=0.75)

        travel_nerve_pulse(self, 1.80, app.x_junc - 0.14, app.y_center, color=TEAL, run_time=0.9, radius=0.14)
        travel_muscle_pulse(self, app.muscle_x0 + 0.12, app.x_right - 0.14, app.fiber_ys, color=CORAL, run_time=0.85, radius=0.08)
        self.finish()


# ================================================================== S14: End Card
class S14End(EndCard):
    LINE = "Comparing response times across a known distance\ngives nerve speed, while EMG tracks muscle activity."
