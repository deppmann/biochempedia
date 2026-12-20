"""
EEG, ERG, and Evoked Potentials (method-eeg-and-evoked-potentials-ladder)

COLOUR MAP (one colour per concept, used across the entire film):
- GRAY   (#8B93A1): anatomy and structural lines only (skull/scalp arc, tissue outline,
                    retina cell layers, stadium wall, axes, eye/chin trace outlines)
- SILVER (#C8D0DC): surface electrodes and the stadium microphone icon
- TEAL   (#3FB8C0): cortical electrical activity and EEG scalp voltage readout
- BLUE   (#4C8DFF): retinal electrical activity and ERG voltage readout
- AMBER  (#F5A623): light flash and flash-time marker (dashed vertical line)
- MAGENTA(#D85AD8): independent random noise
- RED    (#FC6255): identified contamination (no-flash unwanted timed signal,
                    blink spike, EEG distortion, excluded trial box)
- WHITE  (#E8EAF0): blunt-ended synaptic block symbols, timing/amplitude brackets, main text
- GOLD   (#D4A843): active rung and level name on the HopLadder badge only

ONE WORLD CARRIED FROM SCENE TO SCENE:
A schematic cross-section of cortical tissue (curved GRAY skull-and-scalp arc over rows of
aligned schematic neurons, with two SILVER electrodes seated on the outside of the arc) paired
with a scrolling voltage trace on the right, and a tissue-only three-layer retina inset for ERG.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
- s00_g7_hook:     Cortical neuron TEAL glows swell/fade smoothly (sinusoidal phase); retina
                   BLUE glows appear; two SILVER electrodes settle outside the GRAY skull arc.
- s02_g7_analogy:  Single sound ripple vs. many in-unison ripples travel from inside the GRAY
                   stadium arc to the SILVER microphone, driving a computed meter needle; morphs
                   back to cortex with scrolling TEAL EEG trace computed from summed activity.
- s03_hs_sum:      Random-seed brief TEAL spikes flicker across cells (tiny unaligned wiggles
                   on the trace), then slower synchronized TEAL postsynaptic currents with
                   aligned arrows swell together, growing the computed scrolling TEAL EEG trace.
- s04_hs_variants: AMBER flash triggers an AMBER time marker and a fixed-delay TEAL evoked
                   potential bump on the scrolling trace; tissue transforms into the 3-layer
                   retina where an AMBER flash drives BLUE layer glows and a BLUE ERG trace.
- s05_hs_uses:     Carried retina/EEG sit left while 3 small labeled icons pop in one per
                   clause (seizure spike-and-wave strip, sound-click bump, flash dome + ERG).
- s06_col_readout: Single computed trial (fixed 10 µV TEAL response + 40 µV-SD MAGENTA noise,
                   fixed seed) repeats, stacks aligned to AMBER flash line, and collapses into
                   its computed finite average so the bump emerges while noise shrinks.
- s07_col_predict: Single-trial computed trace held live; y-axis label pulses on "millionths";
                   predict question card builds its numbers ("40 µV", "10 µV", "100 trials").
- s09_col_answer:  Trial counter runs 1 -> 100 (single ValueTracker) morphing the computed mean
                   of N trials (10 µV TEAL response + 40 µV-SD MAGENTA noise, seed=100), showing
                   ±4 µV typical noise band, step-by-step arithmetic, and ≈ size / ≈ timing brackets.
- s10_grad_controls: (1) No-flash control: residual MAGENTA trace then repeatable RED timed
                   bump on two averaged runs. (2) Three stacked scrolling traces (EEG, eye, chin)
                   where a RED eye blink spike coincides with RED EEG distortion; flagged trial
                   is boxed in RED, tagged "excluded", and slides out of the average stack.
- s11_grad_limits: (1) Broad TEAL cortical patch ("location: blurred") with sharp AMBER-locked
                   trace ("timing: sharp"). (2) Isolated retina with WHITE blunt-ended synaptic
                   block symbols dimming downstream layers and reshaping the BLUE ERG trace.
                   (3) Cortical TEAL wave and separate "state" box rising and falling together.
- s12_grad_enabled: Carried TEAL trace left; 3 small labeled objects pop in one per clause
                   (sleep-stage 3-trace strip, striped square + trace, slow wave + fluid pulse).
- s13_close:       Corner badge expands into the full 4-rung HopLadder filling each rung title
                   on its cue while the cortical EEG and retina ERG traces scroll calmly at right.
"""
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film colour map
C_GRAY    = GREY       # #8B93A1 anatomy & structural lines
C_SILVER  = "#C8D0DC"  # electrodes & microphone icon
C_TEAL    = TEAL       # #3FB8C0 cortical activity & EEG voltage
C_BLUE    = "#4C8DFF"  # retinal activity & ERG voltage (distinct from TEAL)
C_AMBER   = "#F5A623"  # light flash & flash-time marker
C_MAGENTA = "#D85AD8"  # independent random noise
C_RED     = RED        # #FC6255 identified contamination / excluded
C_WHITE   = TEXT       # #E8EAF0 brackets, synaptic blocks, primary labels
C_FLUID   = "#6EA6D8"  # soft blue-gray brain fluid pulse (s12 only)

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Level badge helper
def level_badge(level_index=0):
    """Compact mini HopLadder inside x [-6.3, -3.6], y [1.7, 3.5].
    Four rungs (simplest at bottom), current rung in GOLD, Hex standing on it,
    level name to its right in GOLD bold size 32.
    """
    x = -5.95
    half = 0.24
    y0 = 1.92
    sp = 0.42
    top = y0 + 3 * sp
    rails = VGroup(
        Line([x - half, y0 - 0.14, 0], [x - half, top + 0.30, 0], color=C_WHITE, stroke_width=3.2),
        Line([x + half, y0 - 0.14, 0], [x + half, top + 0.30, 0], color=C_WHITE, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x - half, y0 + i * sp, 0], [x + half, y0 + i * sp, 0], color=C_WHITE, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line([x - half * 0.85, y0 + level_index * sp, 0],
                     [x + half * 0.85, y0 + level_index * sp, 0],
                     color=GOLD, stroke_width=5.5)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(height=0.40)
    hx.layout_ok = True
    hx.move_to([x, y0 + level_index * sp + hx.height / 2 + 0.03, 0])

    # Name in GOLD, bold, size 32, kept inside x <= -3.6 (scale down only if wider than 1.95)
    name = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    if name.width > 1.95:
        name.scale(1.95 / name.width)
    name.move_to([x + half + 0.22, (y0 + top) / 2, 0], aligned_edge=LEFT)

    badge = VGroup(rails, rungs, gold_rung, hx, name)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold_rung = gold_rung
    badge.hx = hx
    badge.name = name
    badge.x_ladder = x
    badge.half = half
    badge.y0 = y0
    badge.sp = sp
    badge.level_index = level_index
    return badge


def hop_badge(scene, badge, new_index, run_time=0.6):
    """Hex hops up one rung in a 0.6 s arc, gold moves up, level name swaps cleanly, subtle pulse."""
    target_y = badge.y0 + new_index * badge.sp
    new_hx_pos = np.array([badge.x_ladder, target_y + badge.hx.height / 2 + 0.03, 0.0])
    new_name = T(LEVEL_NAMES[new_index], size=32, color=GOLD, weight=BOLD)
    if new_name.width > 1.95:
        new_name.scale(1.95 / new_name.width)
    new_name.move_to([badge.x_ladder + badge.half + 0.22, (badge.y0 + badge.y0 + 3 * badge.sp) / 2, 0], aligned_edge=LEFT)

    old_name = badge.name
    badge.remove(old_name)
    badge.name = new_name
    badge.level_index = new_index
    scene.play(
        badge.hx.animate(path_arc=-1.0).move_to(new_hx_pos),
        badge.gold_rung.animate.move_to([badge.x_ladder, target_y, 0]),
        FadeOut(old_name, run_time=run_time * 0.4),
        run_time=run_time * 0.65,
        rate_func=smooth,
    )
    scene.remove(old_name)
    badge.add(new_name)
    scene.play(
        FadeIn(new_name, run_time=run_time * 0.35),
        run_time=run_time * 0.35,
        rate_func=smooth,
    )
    scene.play(
        badge.animate.scale(1.16),
        rate_func=there_and_back,
        run_time=0.22,
    )


# ------------------------------------------------------------------ Shared world builders
def make_cortex(center=ORIGIN, width=5.6, height=4.0, n_cols=7, n_rows=2,
                electrodes=True, with_arrows=False, with_lead=False):
    """Schematic cortical tissue cross-section (tissue block only; no head/face/person).
    Curved GRAY skull-and-scalp arc over rows of aligned schematic pyramidal neurons.
    Two SILVER electrodes sit strictly on the OUTSIDE of the GRAY arc.
    """
    cx, cy = center[0], center[1]
    hw, hh = width / 2, height / 2

    # Curved skull-and-scalp arc (outer arc = scalp, inner arc = skull)
    arc_top_y = cy + hh * 0.72
    arc_edge_y = cy + hh * 0.30
    def arc_y(x, offset=0.0):
        u = np.clip((x - cx) / hw, -1.0, 1.0)
        return arc_top_y - (arc_top_y - arc_edge_y) * (u ** 2) + offset

    xs = np.linspace(cx - hw, cx + hw, 48)
    scalp_pts = [np.array([x, arc_y(x, 0.22), 0]) for x in xs]
    skull_pts = [np.array([x, arc_y(x, 0.0), 0]) for x in xs]
    inner_pts = [np.array([x, arc_y(x, -0.22), 0]) for x in xs]

    scalp_arc = VMobject(stroke_color=C_GRAY, stroke_width=3.5).set_points_smoothly(scalp_pts)
    skull_arc = VMobject(stroke_color=C_GRAY, stroke_width=5.5).set_points_smoothly(skull_pts)
    tissue_top = VMobject(stroke_color=C_GRAY, stroke_width=2.5).set_points_smoothly(inner_pts)

    # Tissue block enclosure below inner arc
    bottom_y = cy - hh * 0.85
    tissue_fill = Polygon(
        *inner_pts,
        np.array([cx + hw, bottom_y, 0]),
        np.array([cx - hw, bottom_y, 0]),
        stroke_color=C_GRAY, stroke_width=2.2,
        fill_color=C_GRAY, fill_opacity=0.09,
    )
    # Soft field shading (hidden unless turned on in s03 / s11)
    field_patch = Polygon(
        *scalp_pts,
        np.array([cx + hw * 0.92, cy - hh * 0.15, 0]),
        np.array([cx - hw * 0.92, cy - hh * 0.15, 0]),
        stroke_width=0, fill_color=C_TEAL, fill_opacity=0.0,
    )
    field_patch.layout_ok = True

    # Aligned schematic pyramidal neurons (simple triangle soma + vertical dendrite line)
    neurons = VGroup()
    glows = VGroup()
    arrows = VGroup()
    col_xs = np.linspace(cx - hw * 0.78, cx + hw * 0.78, n_cols)
    row_fracs = np.linspace(0.05, 0.52, n_rows) if n_rows > 1 else [0.22]
    for r_idx, rf in enumerate(row_fracs):
        for c_idx, nx in enumerate(col_xs):
            soma_y = bottom_y + (arc_y(nx, -0.35) - bottom_y) * (0.28 + rf * 0.55)
            dend_top_y = min(arc_y(nx, -0.38), soma_y + height * 0.34)
            # Small triangle soma
            sw = width * 0.032
            sh = height * 0.055
            soma = Polygon(
                [nx, soma_y + sh, 0],
                [nx - sw, soma_y - sh * 0.6, 0],
                [nx + sw, soma_y - sh * 0.6, 0],
                stroke_color=C_GRAY, stroke_width=2.2,
                fill_color=C_GRAY, fill_opacity=0.22,
            )
            dend = Line([nx, soma_y + sh, 0], [nx, dend_top_y, 0],
                        stroke_color=C_GRAY, stroke_width=2.4)
            # Soft glow halo centered on upper input dendrite
            glow_h = max(0.35, dend_top_y - soma_y) * 1.15
            glow = Ellipse(width=width * 0.095, height=glow_h,
                           stroke_width=0, fill_color=C_TEAL, fill_opacity=0.0)
            glow.move_to([nx, (soma_y + dend_top_y) / 2, 0])
            glow.layout_ok = True
            neurons.add(VGroup(dend, soma))
            glows.add(glow)

            if with_arrows:
                arr = Arrow([nx, dend_top_y - 0.02, 0], [nx, soma_y + sh + 0.02, 0],
                            color=C_TEAL, stroke_width=3.2, buff=0,
                            max_tip_length_to_length_ratio=0.35)
                arr.set_opacity(0.0)
                arrows.add(arr)

    # Two SILVER surface electrodes seated outside the scalp arc
    elec_group = VGroup()
    e_xs = [cx - hw * 0.56, cx + hw * 0.56] if with_lead else [cx - hw * 0.42, cx + hw * 0.42]
    e_pads = []
    for ex in e_xs:
        ey = arc_y(ex, 0.30)
        slope = -2 * (arc_top_y - arc_edge_y) * ((ex - cx) / hw) / hw
        ang = np.arctan(slope)
        pad = RoundedRectangle(corner_radius=0.05, width=0.62, height=0.16,
                               stroke_color=C_SILVER, stroke_width=2.2,
                               fill_color=C_SILVER, fill_opacity=0.88)
        pad.rotate(ang)
        pad.move_to([ex, ey, 0])
        lead_stub = Line(pad.get_top(), pad.get_top() + UP * 0.30,
                         stroke_color=C_SILVER, stroke_width=2.8)
        elec_group.add(VGroup(pad, lead_stub))
        e_pads.append(pad)

    lead_group = VGroup()
    if with_lead:
        y_top_lead = arc_top_y + 0.72
        p1 = elec_group[0][1].get_end()
        p2 = elec_group[1][1].get_end()
        meter_w = 2.85
        meter = RoundedRectangle(corner_radius=0.10, width=meter_w, height=0.50,
                                 stroke_color=C_SILVER, stroke_width=2.4,
                                 fill_color=BG, fill_opacity=1.0).move_to([cx, y_top_lead, 0])
        meter_lbl = T("voltage difference", size=22, color=C_WHITE).move_to(meter)
        l1 = Line(p1, [p1[0], y_top_lead, 0], stroke_color=C_SILVER, stroke_width=2.4)
        l2 = Line(p2, [p2[0], y_top_lead, 0], stroke_color=C_SILVER, stroke_width=2.4)
        # Split horizontal lead so it terminates at the meter edges and never passes behind the text
        h_left = Line([p1[0], y_top_lead, 0], meter.get_left(), stroke_color=C_SILVER, stroke_width=2.4)
        h_right = Line(meter.get_right(), [p2[0], y_top_lead, 0], stroke_color=C_SILVER, stroke_width=2.4)
        lead_group.add(l1, l2, h_left, h_right, meter, meter_lbl)

    g = VGroup(tissue_fill, field_patch, glows, neurons, tissue_top, skull_arc, scalp_arc)
    if electrodes:
        g.add(elec_group)
    if with_lead:
        g.add(lead_group)

    g.tissue_fill = tissue_fill
    g.field_patch = field_patch
    g.glows = glows
    g.neurons = neurons
    g.arrows = arrows
    g.skull_arc = skull_arc
    g.scalp_arc = scalp_arc
    g.electrodes = elec_group
    g.lead_group = lead_group
    g.arc_y = arc_y
    if with_arrows:
        g.add(arrows)
    return g


def make_retina(center=ORIGIN, width=3.0, height=2.2, electrodes=False, labeled=False):
    """Tissue-only 3-layer retina cross-section (no eye, face, or body)."""
    cx, cy = center[0], center[1]
    layers = VGroup()
    glows = VGroup()
    lh = height / 3.0
    layer_names = ["light-sensing", "middle layer", "output layer"]
    for i in range(3):
        ly = cy + height / 2 - (i + 0.5) * lh
        rect = RoundedRectangle(corner_radius=0.06, width=width, height=lh * 0.84,
                                stroke_color=C_GRAY, stroke_width=2.2,
                                fill_color=C_GRAY, fill_opacity=0.14).move_to([cx, ly, 0])
        glow = RoundedRectangle(corner_radius=0.06, width=width * 0.94, height=lh * 0.72,
                                stroke_width=0, fill_color=C_BLUE, fill_opacity=0.0).move_to([cx, ly, 0])
        glow.layout_ok = True
        # Simple cell pillars inside each layer
        n_cells = 6
        xs = np.linspace(cx - width * 0.38, cx + width * 0.38, n_cells)
        cells = VGroup(*[
            RoundedRectangle(corner_radius=0.04, width=width * 0.08, height=lh * 0.48,
                             stroke_color=C_GRAY, stroke_width=1.8,
                             fill_color=C_GRAY, fill_opacity=0.22).move_to([x, ly, 0])
            for x in xs
        ])
        layers.add(VGroup(rect, cells))
        glows.add(glow)

    g = VGroup(glows, layers)
    g.layers = layers
    g.glows = glows

    elec_g = VGroup()
    if electrodes:
        e_top = RoundedRectangle(corner_radius=0.04, width=0.58, height=0.14,
                                 stroke_color=C_SILVER, stroke_width=2.0,
                                 fill_color=C_SILVER, fill_opacity=0.88)
        e_top.move_to([cx, cy + height / 2 + 0.20, 0])
        e_bot = e_top.copy().move_to([cx, cy - height / 2 - 0.20, 0])
        elec_g.add(e_top, e_bot)
        g.add(elec_g)
    g.electrodes = elec_g

    if labeled:
        ls_lbl = T("light-sensing cells", size=22, color=C_WHITE)
        ls_lbl.next_to(layers[0], UP, buff=0.40 if electrodes else 0.14)
        g.add(ls_lbl)
        g.ls_label = ls_lbl
    return g


def make_flash_icon(center=ORIGIN, radius=0.28, color=C_AMBER):
    """Crisp starburst AMBER flash icon."""
    core = Dot(center, radius=radius * 0.45, color=color)
    rays = VGroup()
    for k in range(8):
        ang = k * TAU / 8
        r0 = radius * 0.62
        r1 = radius * (1.28 if k % 2 == 0 else 0.96)
        p0 = np.array(center) + np.array([np.cos(ang) * r0, np.sin(ang) * r0, 0])
        p1 = np.array(center) + np.array([np.cos(ang) * r1, np.sin(ang) * r1, 0])
        rays.add(Line(p0, p1, stroke_color=color, stroke_width=3.2))
    return VGroup(rays, core)


def make_synaptic_block(pos, width=0.34, color=C_WHITE):
    """Blunt-ended inhibition/block symbol (T-bar)."""
    stem = Line([pos[0], pos[1] + 0.18, 0], [pos[0], pos[1] - 0.04, 0],
                stroke_color=color, stroke_width=3.5)
    bar = Line([pos[0] - width / 2, pos[1] - 0.04, 0],
               [pos[0] + width / 2, pos[1] - 0.04, 0],
               stroke_color=color, stroke_width=4.5)
    return VGroup(stem, bar)


# ------------------------------------------------------------------ Computed ERP + Noise model
ERP_N_PTS = 180
ERP_T = np.linspace(0.0, 1.0, ERP_N_PTS)
ERP_FLASH_T = 0.25
ERP_PEAK_T = 0.50
# 10 µV positive evoked potential shape (Gaussian peak locked to fixed delay after flash)
ERP_SIGNAL = 10.0 * np.exp(-0.5 * ((ERP_T - ERP_PEAK_T) / 0.055) ** 2)


def generate_trials(n_trials=100, noise_sd=40.0, seed=100, signal=ERP_SIGNAL):
    """Return array of shape (n_trials, ERP_N_PTS) = signal + N(0, noise_sd^2)."""
    rng = np.random.default_rng(seed)
    noise = rng.normal(0.0, noise_sd, size=(n_trials, len(ERP_T)))
    return signal[None, :] + noise


def erp_plot(box=(-2.2, 5.8, -1.7, 2.0), y_range=(-90, 90), show_ticks=False):
    """Consistent Plot used across s06, s07, s08, s09."""
    yticks = []
    if show_ticks:
        yticks = [(-40, "-40"), (0, "0"), (40, "40")]
    P = Plot(
        box=box,
        xr=(0.0, 1.0),
        yr=y_range,
        xticks=(),
        yticks=yticks,
        xlabel="time",
        ylabel="voltage (µV)",
        color=C_GRAY,
        size=22,
        label_size=24,
        stroke=3,
    )
    flash_line = DashedLine(
        P.pt(ERP_FLASH_T, y_range[0]),
        P.pt(ERP_FLASH_T, y_range[1]),
        color=C_AMBER, stroke_width=3.2, dash_length=0.14,
    )
    baseline = Line(
        P.pt(0.0, 0.0), P.pt(1.0, 0.0),
        color=C_GRAY, stroke_width=1.4, stroke_opacity=0.45,
    )
    return P, baseline, flash_line


def trace_from_y(P, ys, color=C_MAGENTA, width=3.5, opacity=1.0):
    pts = [P.pt(t, float(np.clip(y, P.yr[0] + 1, P.yr[1] - 1))) for t, y in zip(ERP_T, ys)]
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
    m.set_points_as_corners(pts)
    return m


# ------------------------------------------------------------------ Scrolling trace helper
def scrolling_wave_box(x0, x1, y0, y1, color=C_TEAL, label=None, label_pos="top"):
    frame = RoundedRectangle(corner_radius=0.12, width=x1 - x0, height=y1 - y0,
                             stroke_color=C_GRAY, stroke_width=2.0,
                             fill_color=BG, fill_opacity=0.55).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    mid_y = (y0 + y1) / 2
    axis = Line([x0 + 0.15, mid_y, 0], [x1 - 0.15, mid_y, 0],
                stroke_color=C_GRAY, stroke_width=1.4, stroke_opacity=0.4)
    g = VGroup(frame, axis)
    if label:
        lbl = T(label, size=24, color=color)
        if label_pos == "top":
            lbl.next_to(frame, UP, buff=0.14)
        else:
            lbl.next_to(frame, DOWN, buff=0.14)
        g.add(lbl)
        g.label = lbl
    g.frame = frame
    g.bounds = (x0 + 0.15, x1 - 0.15, mid_y, (y1 - y0) * 0.38)
    return g


def live_wave(bounds, phase_tr, amp_fn, wave_fn=None, color=C_TEAL, width=4.0, n=120):
    x0, x1, mid_y, max_amp = bounds
    def build():
        ph = phase_tr.get_value()
        xs = np.linspace(x0, x1, n)
        us = (xs - x0) / (x1 - x0)
        amp = amp_fn()
        if wave_fn is None:
            ys = mid_y + max_amp * amp * (0.65 * np.sin(TAU * (2.5 * us - ph)) + 0.35 * np.sin(TAU * (5.2 * us - 1.3 * ph)))
        else:
            ys = mid_y + max_amp * amp * wave_fn(us, ph)
        pts = [np.array([x, y, 0]) for x, y in zip(xs, ys)]
        m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
        m.set_points_as_corners(pts)
        return m
    return always_redraw(build)


# ================================================================== SCENES
class S00G7Hook(SpokenScene):
    """Hook scene (badge on bottom rung per Fault 1 & script.json). Tissue block + retina inset + surface electrodes."""
    def construct(self):
        badge = level_badge(0)
        cortex = make_cortex(center=[-1.2, -0.35, 0], width=7.2, height=4.7, n_cols=9, n_rows=2, electrodes=False)
        # Position electrodes above and drop them onto the outside of the skull arc later
        elec_preview = make_cortex(center=[-1.2, -0.35, 0], width=7.2, height=4.7, n_cols=9, n_rows=2, electrodes=True).electrodes
        elec_start = elec_preview.copy().shift(UP * 1.1).set_opacity(0)

        retina = make_retina(center=[4.35, 1.35, 0], width=2.8, height=2.1, electrodes=False)
        retina_lbl = T("retina (eye)", size=24, color=C_BLUE).next_to(retina, DOWN, buff=0.14)
        stag = scope_tag("schematic", size=24, color=C_GRAY)

        phase = ValueTracker(0.0)
        glow_amp = ValueTracker(0.18)

        def update_glows(grp, dt):
            ph = phase.get_value()
            a = glow_amp.get_value()
            for i, g in enumerate(grp):
                val = 0.5 + 0.5 * np.sin(ph * 2.2 + i * 0.7)
                g.set_fill(opacity=a * (0.25 + 0.75 * val))

        cortex.glows.add_updater(update_glows)

        retina_amp = ValueTracker(0.0)
        def update_rglows(grp, dt):
            ph = phase.get_value()
            a = retina_amp.get_value()
            for i, g in enumerate(grp):
                val = 0.5 + 0.5 * np.sin(ph * 2.0 + i * 0.9)
                g.set_fill(opacity=a * (0.3 + 0.7 * val))

        retina.glows.add_updater(update_rglows)

        q_chip = chip("?", color=C_WHITE, size=34, pad=0.18).move_to([-1.2, 2.25, 0])

        self.play(FadeIn(badge), FadeIn(cortex), FadeIn(stag), run_time=0.8)
        self.add(phase)
        # Keep cortical glows swelling gently until "and eye"
        self.play(phase.animate.set_value(self.t_of("and eye") - self.elapsed()), run_time=max(0.2, self.t_of("and eye") - 0.2 - self.elapsed()), rate_func=linear)

        # On "and eye"
        self.at("and eye")
        self.play(
            FadeIn(retina, shift=LEFT * 0.2),
            FadeIn(retina_lbl),
            retina_amp.animate.set_value(0.45),
            phase.animate.set_value(phase.get_value() + 0.7),
            run_time=0.7,
        )

        # On "tiny electrical signals"
        self.at("tiny electrical signals")
        t_to_surf = max(0.6, self.t_of("from the surface") - 0.2 - self.elapsed())
        self.play(
            glow_amp.animate.set_value(0.55),
            phase.animate.set_value(phase.get_value() + t_to_surf),
            run_time=t_to_surf,
            rate_func=linear,
        )

        # On "from the surface"
        self.at("from the surface")
        self.play(
            elec_preview.animate.set_opacity(1.0),
            FadeIn(q_chip, shift=DOWN * 0.15),
            phase.animate.set_value(phase.get_value() + 0.8),
            run_time=0.8,
        )
        # Continue gentle cortical/retinal glow to end
        rest = max(0.05, self.narration_s + 0.4 - self.elapsed())
        self.play(phase.animate.set_value(phase.get_value() + rest), run_time=rest, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "EEG, ERG, and Evoked Potentials"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        cortex = make_cortex(center=[-2.4, -0.55, 0], width=5.6, height=3.8, n_cols=7, n_rows=2, electrodes=True)
        eeg_name = T("EEG = electroencephalography", size=28, color=C_TEAL).move_to([2.6, 2.55, 0])
        analogy_tag = T("analogy", size=24, color=C_GRAY).move_to([2.6, -3.15, 0])

        # Stadium wall arc (no people) + SILVER microphone outside
        stad_cx, stad_cy = 1.6, -0.35
        stad_wall = Arc(radius=2.1, start_angle=-1.15, angle=2.3, arc_center=[stad_cx, stad_cy, 0],
                        stroke_color=C_GRAY, stroke_width=6.0)
        stad_inner = Arc(radius=1.7, start_angle=-1.05, angle=2.1, arc_center=[stad_cx, stad_cy, 0],
                         stroke_color=C_GRAY, stroke_width=2.0, stroke_opacity=0.45)
        mic_pos = np.array([4.35, stad_cy, 0])
        mic_head = Circle(radius=0.22, stroke_color=C_SILVER, stroke_width=3.0, fill_color=C_SILVER, fill_opacity=0.55).move_to(mic_pos)
        mic_stem = Line(mic_pos + DOWN * 0.22, mic_pos + DOWN * 0.72, stroke_color=C_SILVER, stroke_width=4.0)
        mic_base = Line(mic_pos + DOWN * 0.72 + LEFT * 0.25, mic_pos + DOWN * 0.72 + RIGHT * 0.25, stroke_color=C_SILVER, stroke_width=4.0)
        mic = VGroup(mic_head, mic_stem, mic_base)

        # Meter bar beside microphone
        meter_tr = ValueTracker(0.08)
        meter_bg = RoundedRectangle(corner_radius=0.06, width=0.34, height=2.2,
                                    stroke_color=C_GRAY, stroke_width=2.2, fill_color=BG, fill_opacity=0.8).move_to([5.45, stad_cy, 0])
        meter_lbl = T("meter", size=22, color=C_WHITE).next_to(meter_bg, DOWN, buff=0.14)
        meter_fill = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.04, width=0.24,
            height=max(0.08, 2.04 * float(np.clip(meter_tr.get_value(), 0.04, 1.0))),
            stroke_width=0, fill_color=C_TEAL, fill_opacity=0.9,
        ).move_to([5.45, meter_bg.get_bottom()[1] + 0.08 + max(0.08, 2.04 * float(np.clip(meter_tr.get_value(), 0.04, 1.0))) / 2, 0]))
        stadium_grp = VGroup(stad_wall, stad_inner, mic, meter_bg, meter_lbl)

        # Ripple tracker
        rip_t = ValueTracker(0.0)
        rip_count = ValueTracker(0)  # 0 = none, 1 = single quiet voice, 2 = thousands cheering

        def build_ripples():
            mode = rip_count.get_value()
            if mode < 0.5:
                return VGroup()
            p = rip_t.get_value() % 1.0
            g = VGroup()
            if mode < 1.5:
                r = 0.25 + 3.0 * p
                a = max(0.18, 0.72 * (1.0 - 0.65 * p))
                c = Arc(radius=r, start_angle=-0.65, angle=1.3, arc_center=[stad_cx - 0.1, stad_cy, 0],
                        stroke_color=C_TEAL, stroke_width=2.8, stroke_opacity=a)
                g.add(c)
            else:
                for k in range(5):
                    pk = (p + k * 0.20) % 1.0
                    r = 0.25 + 3.1 * pk
                    a = max(0.22, 0.90 * (1.0 - 0.55 * pk))
                    c = Arc(radius=r, start_angle=-0.85, angle=1.7, arc_center=[stad_cx - 0.1, stad_cy, 0],
                            stroke_color=C_TEAL, stroke_width=4.6, stroke_opacity=a)
                    g.add(c)
            return g

        ripples = always_redraw(build_ripples)

        # Final EEG scrolling trace (replaces stadium on "Surface electrodes likewise")
        tbox = scrolling_wave_box(0.85, 6.2, -1.7, 1.25, color=C_TEAL, label="EEG voltage (schematic)", label_pos="top")
        wave_ph = ValueTracker(0.0)
        wave_amp = ValueTracker(0.18)
        trace = live_wave(tbox.bounds, wave_ph, lambda: wave_amp.get_value(), color=C_TEAL, width=4.2)

        glow_phase = ValueTracker(0.0)
        glow_amp = ValueTracker(0.32)
        def upd_g(grp, dt):
            ph, a = glow_phase.get_value(), glow_amp.get_value()
            for i, g in enumerate(grp):
                g.set_fill(opacity=a * (0.3 + 0.7 * (0.5 + 0.5 * np.sin(ph * 2.5 + i * 0.6))))
        cortex.glows.add_updater(upd_g)

        self.add(badge, cortex, glow_phase)
        self.play(cortex.animate.shift(LEFT * 0.9), run_time=0.6)

        self.at("electroencephalography")
        self.play(FadeIn(eeg_name, shift=DOWN * 0.15), run_time=0.6)

        self.at("microphone outside a stadium")
        self.play(FadeIn(stadium_grp), FadeIn(meter_fill), FadeIn(analogy_tag), run_time=0.7)
        self.add(ripples)

        self.at("One quiet voice")
        rip_count.set_value(1)
        t_to_th = max(0.8, self.t_of("thousands cheering") - 0.2 - self.elapsed())
        self.play(
            rip_t.animate.set_value(2.2),
            meter_tr.animate.set_value(0.16),
            glow_phase.animate.set_value(glow_phase.get_value() + t_to_th),
            run_time=t_to_th,
            rate_func=linear,
        )

        self.at("thousands cheering")
        rip_count.set_value(2)
        t_to_se = max(0.8, self.t_of("Surface electrodes likewise") - 0.2 - self.elapsed())
        self.play(
            rip_t.animate.set_value(rip_t.get_value() + 2.6),
            meter_tr.animate.set_value(0.88),
            glow_phase.animate.set_value(glow_phase.get_value() + t_to_se),
            run_time=t_to_se,
            rate_func=linear,
        )

        self.at("Surface electrodes likewise")
        rip_count.set_value(0)
        self.play(
            FadeOut(stadium_grp),
            FadeOut(meter_fill),
            FadeOut(analogy_tag),
            FadeOut(eeg_name),
            run_time=0.35,
        )
        self.play(
            cortex.animate.shift(RIGHT * 0.9),
            FadeIn(tbox),
            FadeIn(trace),
            run_time=0.55,
        )
        rest = max(0.4, self.narration_s + 0.4 - self.elapsed())
        self.play(
            wave_amp.animate.set_value(0.82),
            glow_amp.animate.set_value(0.68),
            wave_ph.animate.set_value(rest * 0.65),
            glow_phase.animate.set_value(glow_phase.get_value() + rest),
            run_time=rest,
            rate_func=linear,
        )
        self.finish()


class S03HsSum(SpokenScene):
    def construct(self):
        # Start on Grade 7 rung (0), hop to High school (1) on "flat electrodes on"
        badge = level_badge(0)
        cortex = make_cortex(center=[-2.6, -0.55, 0], width=5.9, height=4.0,
                             n_cols=7, n_rows=2, electrodes=True, with_arrows=True, with_lead=True)
        tbox = scrolling_wave_box(0.85, 6.2, -1.7, 1.25, color=C_TEAL, label="EEG voltage (schematic)", label_pos="top")
        curr_lbl = T("postsynaptic currents", size=24, color=C_TEAL).move_to([-2.6, -2.95, 0])

        wave_ph = ValueTracker(0.0)
        mode_tr = ValueTracker(0.0)  # 0 = quiet, 1 = scattered spikes, 2 = summed slow currents
        rng = np.random.default_rng(17)
        spike_offsets = rng.uniform(0.0, 1.0, size=14)

        def wave_fn(us, ph):
            m = mode_tr.get_value()
            if m < 1.5:
                # Tiny brief unaligned flickers
                s = np.zeros_like(us)
                for k in range(6):
                    pos = (k * 0.17 + ph * 0.8 + spike_offsets[k] * 0.1) % 1.0
                    s += 0.16 * np.exp(-0.5 * ((us - pos) / 0.015) ** 2) * (1 if k % 2 == 0 else -0.8)
                return s
            else:
                return 0.72 * np.sin(TAU * (2.0 * us - ph)) + 0.25 * np.sin(TAU * (3.6 * us - 1.2 * ph))

        trace = live_wave(tbox.bounds, wave_ph, lambda: 0.9 if mode_tr.get_value() >= 1.5 else 0.75,
                          wave_fn=wave_fn, color=C_TEAL, width=4.0)

        spike_ph = ValueTracker(0.0)
        def upd_cortex(grp, dt):
            m = mode_tr.get_value()
            ph = spike_ph.get_value()
            for i, g in enumerate(grp):
                if m < 1.5:
                    # Brief scattered random-time flickers
                    pulse = np.exp(-0.5 * (((ph * 1.4 + spike_offsets[i]) % 1.0 - 0.5) / 0.055) ** 2)
                    g.set_fill(opacity=0.05 + 0.65 * pulse)
                else:
                    # Broad synchronized swell across aligned cells
                    swell = 0.5 + 0.5 * np.sin(ph * 2.1)
                    g.set_fill(opacity=0.25 + 0.50 * swell)
        cortex.glows.add_updater(upd_cortex)

        self.add(badge, cortex, tbox, trace, spike_ph)
        # First cue: TASK.md requires hop on "flat electrodes on"
        self.at("flat electrodes on")
        hop_badge(self, badge, 1, run_time=0.6)

        t_to_sp = max(0.3, self.t_of("Spikes are brief") - 0.2 - self.elapsed())
        self.play(wave_ph.animate.set_value(wave_ph.get_value() + t_to_sp * 0.5),
                  spike_ph.animate.set_value(spike_ph.get_value() + t_to_sp),
                  run_time=t_to_sp, rate_func=linear)

        self.at("Spikes are brief")
        mode_tr.set_value(1.0)
        t_to_sl = max(0.5, self.t_of("slower postsynaptic currents") - 0.2 - self.elapsed())
        self.play(wave_ph.animate.set_value(wave_ph.get_value() + t_to_sl * 0.6),
                  spike_ph.animate.set_value(spike_ph.get_value() + t_to_sl),
                  run_time=t_to_sl, rate_func=linear)

        self.at("slower postsynaptic currents")
        mode_tr.set_value(2.0)
        self.play(
            *[a.animate.set_opacity(0.95) for a in cortex.arrows],
            FadeIn(curr_lbl),
            wave_ph.animate.set_value(wave_ph.get_value() + 0.6),
            spike_ph.animate.set_value(spike_ph.get_value() + 0.6),
            run_time=0.8,
        )

        self.at("add instead of cancelling")
        rest = max(0.4, self.narration_s + 0.4 - self.elapsed())
        self.play(
            cortex.field_patch.animate.set_fill(opacity=0.22),
            wave_ph.animate.set_value(wave_ph.get_value() + rest * 0.7),
            spike_ph.animate.set_value(spike_ph.get_value() + rest),
            run_time=rest,
            rate_func=linear,
        )
        self.finish()


class S04HsVariants(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        cortex = make_cortex(center=[-2.6, -0.55, 0], width=5.6, height=3.8, n_cols=7, n_rows=2, electrodes=True)
        tbox = scrolling_wave_box(0.85, 6.2, -1.7, 1.25, color=C_TEAL, label="EEG voltage (schematic)", label_pos="top")

        flash_icon = make_flash_icon(center=[-0.6, 2.3, 0], radius=0.30, color=C_AMBER).set_opacity(0)
        fx = tbox.bounds[0] + (tbox.bounds[1] - tbox.bounds[0]) * 0.30
        bx = tbox.bounds[0] + (tbox.bounds[1] - tbox.bounds[0]) * 0.56
        flash_line = DashedLine([fx, -1.62, 0], [fx, 1.18, 0], color=C_AMBER, stroke_width=3.2, dash_length=0.14).set_opacity(0)

        wave_ph = ValueTracker(0.0)
        bump_tr = ValueTracker(0.0)

        def eeg_wave_fn(us, ph):
            base = 0.16 * np.sin(TAU * (3.0 * us - ph))
            bump = bump_tr.get_value() * 0.72 * np.exp(-0.5 * ((us - 0.56) / 0.055) ** 2)
            return base + bump

        eeg_trace = live_wave(tbox.bounds, wave_ph, lambda: 1.0, wave_fn=eeg_wave_fn, color=C_TEAL, width=4.0)

        # Raise label above the timing brace so there is zero overlap
        tbox.label.next_to(tbox.frame, UP, buff=0.62)

        # WHITE bracket from AMBER flash line to evoked potential bump
        brk = BraceBetweenPoints([fx, 1.28, 0], [bx, 1.28, 0], direction=UP, color=C_WHITE)
        brk_lbl = T("evoked potential (schematic)", size=24, color=C_TEAL).move_to([3.52, -2.25, 0])

        # Retina cross-section for "At the eye"
        retina = make_retina(center=[-2.6, -0.55, 0], width=4.3, height=3.1, electrodes=True, labeled=True)
        r_flash = make_flash_icon(center=[-2.6, 2.05, 0], radius=0.30, color=C_AMBER)
        erg_box = scrolling_wave_box(0.85, 6.2, -1.7, 1.25, color=C_BLUE, label="ERG voltage (schematic)", label_pos="top")
        erg_ph = ValueTracker(0.0)
        def erg_wave_fn(us, ph):
            return 0.65 * np.exp(-0.5 * ((us - 0.45) / 0.07) ** 2) - 0.25 * np.exp(-0.5 * ((us - 0.30) / 0.035) ** 2) + 0.08 * np.sin(TAU * (2.2 * us - ph))
        erg_trace = live_wave(erg_box.bounds, erg_ph, lambda: 1.0, wave_fn=erg_wave_fn, color=C_BLUE, width=4.2)

        def upd_r(grp, dt):
            ph = erg_ph.get_value()
            for i, g in enumerate(grp):
                g.set_fill(opacity=0.22 + 0.38 * (0.5 + 0.5 * np.sin(ph * 3.0 - i * 0.8)))
        retina.glows.add_updater(upd_r)

        self.add(badge, cortex, tbox, eeg_trace, flash_icon, flash_line)

        self.at("A flash of light")
        self.play(
            flash_icon.animate.set_opacity(1.0),
            flash_line.animate.set_opacity(1.0),
            wave_ph.animate.set_value(0.8),
            run_time=0.6,
        )
        t_to_lock = max(0.3, self.t_of("locked to its timing") - 0.2 - self.elapsed())
        self.play(wave_ph.animate.set_value(wave_ph.get_value() + t_to_lock * 0.5), run_time=t_to_lock, rate_func=linear)

        self.at("locked to its timing")
        self.play(
            bump_tr.animate.set_value(1.0),
            Create(brk),
            FadeIn(brk_lbl),
            wave_ph.animate.set_value(wave_ph.get_value() + 0.5),
            run_time=0.8,
        )
        t_to_eye = max(0.3, self.t_of("At the eye") - 0.2 - self.elapsed())
        self.play(wave_ph.animate.set_value(wave_ph.get_value() + t_to_eye * 0.5), run_time=t_to_eye, rate_func=linear)

        self.at("At the eye")
        self.play(
            FadeOut(cortex), FadeOut(tbox), FadeOut(eeg_trace),
            FadeOut(flash_icon), FadeOut(flash_line), FadeOut(brk), FadeOut(brk_lbl),
            run_time=0.35,
        )
        self.play(
            FadeIn(retina), FadeIn(r_flash), FadeIn(erg_box), FadeIn(erg_trace),
            run_time=0.55,
        )
        rest = max(0.4, self.narration_s + 0.4 - self.elapsed())
        self.play(erg_ph.animate.set_value(rest * 0.65), run_time=rest, rate_func=linear)
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        # Carried retina + BLUE trace left, TEAL trace small beside it
        retina = make_retina(center=[-4.4, 0.35, 0], width=2.4, height=1.7, electrodes=True)
        for g in retina.glows:
            g.set_fill(opacity=0.30)
        mini_erg = scrolling_wave_box(-5.6, -3.2, -1.65, -0.75, color=C_BLUE, label="ERG", label_pos="down")
        mini_eeg = scrolling_wave_box(-5.6, -3.2, -3.05, -2.15, color=C_TEAL, label="EEG", label_pos="down")
        ph = ValueTracker(0.0)
        erg_w = live_wave(mini_erg.bounds, ph, lambda: 0.75, color=C_BLUE, width=3.0, n=60)
        eeg_w = live_wave(mini_eeg.bounds, ph, lambda: 0.70, color=C_TEAL, width=3.0, n=60)

        # Three small labeled objects (no people, no arrows from carried traces)
        def make_neuro():
            box = RoundedRectangle(corner_radius=0.10, width=2.7, height=1.45,
                                   stroke_color=C_TEAL, stroke_width=2.2, fill_color=BG, fill_opacity=0.8)
            xs = np.linspace(-1.1, 1.1, 50)
            ys = [0.42 * np.sin(8 * x) * (1.0 if abs(x) < 0.45 else 0.25) for x in xs]
            strip = VMobject(stroke_color=C_TEAL, stroke_width=3.2).set_points_as_corners([np.array([x, y, 0]) for x, y in zip(xs, ys)])
            lbl = T("neurologist", size=26, color=C_WHITE).next_to(box, DOWN, buff=0.18)
            return VGroup(box, strip, lbl).move_to([-0.55, 0.15, 0])

        def make_audio():
            box = RoundedRectangle(corner_radius=0.10, width=2.7, height=1.45,
                                   stroke_color=C_TEAL, stroke_width=2.2, fill_color=BG, fill_opacity=0.8)
            # Click icon (speaker arcs) + timed TEAL bump
            sp_pt = np.array([-0.85, 0.0, 0])
            arcs = VGroup(*[Arc(radius=0.14 + 0.12 * i, start_angle=-0.7, angle=1.4, arc_center=sp_pt,
                                stroke_color=C_WHITE, stroke_width=2.6) for i in range(3)])
            xs = np.linspace(-0.2, 1.1, 40)
            ys = [0.48 * np.exp(-0.5 * ((x - 0.55) / 0.12) ** 2) - 0.15 for x in xs]
            tr = VMobject(stroke_color=C_TEAL, stroke_width=3.2).set_points_as_corners([np.array([x, y, 0]) for x, y in zip(xs, ys)])
            lbl = T("audiologist", size=26, color=C_WHITE).next_to(box, DOWN, buff=0.18)
            return VGroup(box, arcs, tr, lbl).move_to([2.40, 0.15, 0])

        def make_eye_doc():
            box = RoundedRectangle(corner_radius=0.10, width=2.7, height=1.45,
                                   stroke_color=C_BLUE, stroke_width=2.2, fill_color=BG, fill_opacity=0.8)
            dome = Arc(radius=0.35, start_angle=0, angle=PI, arc_center=[-0.72, -0.18, 0],
                       stroke_color=C_AMBER, stroke_width=3.5)
            xs = np.linspace(-0.15, 1.12, 40)
            ys = [0.42 * np.exp(-0.5 * ((x - 0.55) / 0.14) ** 2) - 0.16 for x in xs]
            tr = VMobject(stroke_color=C_BLUE, stroke_width=3.2).set_points_as_corners([np.array([x, y, 0]) for x, y in zip(xs, ys)])
            lbl = T("eye doctor", size=26, color=C_WHITE).next_to(box, DOWN, buff=0.18)
            return VGroup(box, dome, tr, lbl).move_to([5.15, 0.15, 0])

        ic1, ic2, ic3 = make_neuro(), make_audio(), make_eye_doc()
        # Ensure ic3 fits inside safe x <= 6.3
        ic1.scale(0.88).move_to([-0.55, 0.25, 0])
        ic2.scale(0.88).move_to([2.15, 0.25, 0])
        ic3.scale(0.88).move_to([4.85, 0.25, 0])
        stag = T("schematic", size=24, color=C_GRAY).move_to([2.15, -1.65, 0])

        self.add(badge, retina, mini_erg, mini_eeg, erg_w, eeg_w)

        self.at("neurologists")
        self.play(FadeIn(ic1, shift=UP * 0.2), FadeIn(stag), ph.animate.set_value(0.5), run_time=0.6)

        self.at("audiologists")
        t_to_au = max(0.05, self.t_of("audiologists") - self.elapsed())
        self.play(FadeIn(ic2, shift=UP * 0.2), ph.animate.set_value(ph.get_value() + 0.6), run_time=0.6)

        self.at("eye doctors")
        self.play(FadeIn(ic3, shift=UP * 0.2), ph.animate.set_value(ph.get_value() + 0.6), run_time=0.6)

        rest = max(0.3, self.narration_s + 0.4 - self.elapsed())
        self.play(ph.animate.set_value(ph.get_value() + rest * 0.7), run_time=rest, rate_func=linear)
        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        # Start on High school rung (1), hop to College (2) on "one flash's response"
        badge = level_badge(1)
        cortex = make_cortex(center=[-4.85, -0.8, 0], width=2.8, height=2.4, n_cols=5, n_rows=2, electrodes=True)
        for g in cortex.glows:
            g.set_fill(opacity=0.28)

        P, baseline, flash_line = erp_plot(box=(-2.2, 5.8, -1.65, 1.85), y_range=(-90, 90), show_ticks=False)
        stag = scope_tag("schematic", size=24, color=C_GRAY)
        formula = T("typical noise = original noise ÷ √trials", size=26, color=C_WHITE).move_to([2.45, 2.75, 0])

        trials = generate_trials(n_trials=25, noise_sd=40.0, seed=7)
        # Keep stacked traces neatly clipped inside the plot so they never cross axis labels
        def clipped_trace(ys, offset_y, color=C_MAGENTA, width=2.0, opacity=0.45):
            pts = [P.pt(t, float(np.clip(y + offset_y, -84, 84))) for t, y in zip(ERP_T, ys)]
            m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
            m.set_points_as_corners(pts)
            return m

        single = trace_from_y(P, trials[0], color=C_MAGENTA, width=3.2)
        stacked = VGroup(*[
            clipped_trace(trials[i] * 0.65, (i - 2.5) * 14.0, color=C_MAGENTA, width=2.0, opacity=0.48)
            for i in range(6)
        ])
        n_avg_tr = ValueTracker(1.0)
        def live_s06_mean():
            n = max(1, min(25, int(round(n_avg_tr.get_value()))))
            m = trials[:n].mean(axis=0)
            return trace_from_y(P, m, color=C_MAGENTA, width=3.2, opacity=0.88)
        mean_live = always_redraw(live_s06_mean)
        mean_sig = trace_from_y(P, ERP_SIGNAL, color=C_TEAL, width=4.8, opacity=1.0)
        # Note: NO trial count numbers or noise µV numbers shown in s06

        self.add(badge, cortex, P, baseline, flash_line, stag, single)
        self.at("one flash's response")
        hop_badge(self, badge, 2, run_time=0.6)

        t_to_rep = max(0.3, self.t_of("repeat the flash") - 0.2 - self.elapsed())
        self.play(single.animate.set_stroke(opacity=0.68), run_time=t_to_rep)

        self.at("repeat the flash")
        self.play(
            FadeOut(single),
            LaggedStart(*[FadeIn(tr, shift=DOWN * 0.12) for tr in stacked], lag_ratio=0.14),
            run_time=1.0,
        )

        self.at("average")
        self.play(
            *[tr.animate.move_to(P.pt(0.5, 0.0)) for tr in stacked],
            run_time=0.9,
        )
        self.play(FadeOut(stacked), FadeIn(mean_live), run_time=0.4)
        t_to_surv = max(0.6, self.t_of("The repeating response") - 0.2 - self.elapsed())
        self.play(n_avg_tr.animate.set_value(10), run_time=t_to_surv, rate_func=linear)

        self.at("The repeating response")
        t_to_sq = max(0.8, self.t_of("square root of the trial count") - 0.2 - self.elapsed())
        self.play(
            FadeIn(mean_sig),
            n_avg_tr.animate.set_value(25),
            run_time=t_to_sq,
            rate_func=smooth,
        )

        self.at("square root of the trial count")
        self.play(FadeIn(formula, shift=DOWN * 0.15), run_time=0.7)
        self.finish()


# Helper shared by S07Predict and S08Pause so the transition frame is pixel-identical
def build_predict_backdrop():
    badge = level_badge(2)
    cortex = make_cortex(center=[-4.85, -0.8, 0], width=2.8, height=2.4, n_cols=5, n_rows=2, electrodes=True)
    for g in cortex.glows:
        g.set_fill(opacity=0.28)
    P, baseline, flash_line = erp_plot(box=(-2.2, 5.8, -1.65, 1.85), y_range=(-90, 90), show_ticks=False)
    formula = T("typical noise = original noise ÷ √trials", size=26, color=C_WHITE).move_to([2.45, 2.75, 0])
    trials = generate_trials(n_trials=1, noise_sd=40.0, seed=7)
    single = trace_from_y(P, trials[0], color=C_MAGENTA, width=3.2)
    # Place schematic tag clear of the countdown ring at (5.85, -2.95)
    stag = T("schematic", size=22, color=C_GRAY).move_to([5.15, -2.18, 0])
    return badge, cortex, P, baseline, flash_line, formula, single, stag


class S07ColPredict(SpokenScene):
    def construct(self):
        badge, cortex, P, baseline, flash_line, formula, single, stag = build_predict_backdrop()
        self.add(badge, cortex, P, baseline, flash_line, formula, single, stag)

        extra_trials = generate_trials(n_trials=3, noise_sd=40.0, seed=19)
        t_alt1 = trace_from_y(P, extra_trials[0], color=C_MAGENTA, width=3.2)
        t_alt2 = trace_from_y(P, extra_trials[1], color=C_MAGENTA, width=3.2)

        q1 = fit_text("40 µV noise;", max_w=9.8, size=28, color=GOLD).move_to([-0.5, -2.95, 0])
        q2 = fit_text("40 µV noise; 10 µV response;", max_w=9.8, size=28, color=GOLD).move_to([-0.5, -2.95, 0])
        q3 = question_card("40 µV noise; 10 µV response; 100 trials. Remaining noise?",
                           y=-2.95, color=GOLD, size=28, max_w=10.2)

        self.at("40")
        self.play(FadeIn(q1), Transform(single, t_alt1), run_time=0.6)

        self.at("millionths of a volt")
        self.play(P.ylabel.animate.scale(1.25), rate_func=there_and_back, run_time=0.65)

        self.at("10")
        self.play(swap(q1, q2, run_time=0.45), Transform(single, t_alt2, run_time=0.6))

        self.at("100 trials")
        final_single = trace_from_y(P, generate_trials(n_trials=1, noise_sd=40.0, seed=7)[0], color=C_MAGENTA, width=3.2)
        self.play(swap(q2, q3, run_time=0.5), Transform(single, final_single, run_time=0.6))
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "40 µV noise; 10 µV response; 100 trials. Remaining noise?"
    OPTIONS = ()
    CARD = {"y": -2.95, "size": 28, "max_w": 10.2}
    RING_AT = (5.85, -2.95, 0)
    SECONDS = 4.5

    def backdrop(self):
        # No level badge during PredictPause (per TASK.md)
        _, cortex, P, baseline, flash_line, formula, single, stag = build_predict_backdrop()
        return VGroup(cortex, P, baseline, flash_line, formula, single, stag)


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        cortex = make_cortex(center=[-4.85, -0.8, 0], width=2.8, height=2.4, n_cols=5, n_rows=2, electrodes=True)
        for g in cortex.glows:
            g.set_fill(opacity=0.28)
        P, baseline, flash_line = erp_plot(box=(-2.2, 5.8, -1.65, 1.85), y_range=(-90, 90), show_ticks=False)
        stag = scope_tag("schematic", size=24, color=C_GRAY)

        trials = generate_trials(n_trials=100, noise_sd=40.0, seed=100)
        n_tr = ValueTracker(1.0)
        cnt = counter("trials = {:.0f}", n_tr, at=[1.8, 2.55, 0], size=28, color=C_WHITE)

        def live_avg():
            n = max(1, min(100, int(round(n_tr.get_value()))))
            avg = trials[:n].mean(axis=0)
            return trace_from_y(P, avg, color=C_MAGENTA, width=3.2)

        avg_curve = always_redraw(live_avg)
        sig_curve = trace_from_y(P, ERP_SIGNAL, color=C_TEAL, width=4.6)

        # ±4 µV typical noise band
        p_lo = P.pt(0.0, -4.0)
        p_hi = P.pt(1.0, 4.0)
        band = Rectangle(
            width=p_hi[0] - p_lo[0],
            height=max(0.14, p_hi[1] - p_lo[1]),
            stroke_width=0, fill_color=C_MAGENTA, fill_opacity=0.28,
        ).move_to([(p_lo[0] + p_hi[0]) / 2, P.pt(0.0, 0.0)[1], 0])
        band_lbl = T("±4 µV typical noise", size=22, color=C_MAGENTA).next_to(band, RIGHT, buff=0.10)
        # Keep band_lbl inside frame
        band_lbl.move_to([4.5, P.pt(0.0, -18.0)[1], 0])

        # Arithmetic lines built as spoken, then cleared before brackets
        eq1 = T("√100 = 10", size=28, color=GOLD).move_to([-4.6, -2.55, 0])
        eq2 = T("40 ÷ 10 = 4 µV", size=28, color=GOLD).move_to([-4.6, -3.15, 0])

        # WHITE brackets on "size and timing" — place "≈ size" clearly above the curve/baseline
        peak_pt = P.pt(ERP_PEAK_T, 10.0)
        base_pt = P.pt(ERP_PEAK_T, 0.0)
        v_line = Line(base_pt + RIGHT * 0.42, peak_pt + RIGHT * 0.42, color=C_WHITE, stroke_width=3.2)
        v_cap1 = Line(v_line.get_start() + LEFT * 0.1, v_line.get_start() + RIGHT * 0.1, color=C_WHITE, stroke_width=3.2)
        v_cap2 = Line(v_line.get_end() + LEFT * 0.1, v_line.get_end() + RIGHT * 0.1, color=C_WHITE, stroke_width=3.2)
        v_lbl = T("≈ size", size=24, color=C_WHITE).move_to([peak_pt[0] + 1.35, P.pt(0.0, 32.0)[1], 0])
        v_lead = Line(v_cap2.get_center(), v_lbl.get_left() + LEFT * 0.06, color=C_WHITE, stroke_width=2.0)
        v_brk = VGroup(v_line, v_cap1, v_cap2, v_lead, v_lbl)

        h_brk = BraceBetweenPoints(P.pt(ERP_FLASH_T, 14.0), P.pt(ERP_PEAK_T, 14.0), direction=UP, color=C_WHITE)
        h_lbl = T("≈ timing", size=24, color=C_WHITE).next_to(h_brk, UP, buff=0.10)

        self.add(badge, cortex, P, baseline, flash_line, stag, cnt, avg_curve)
        t_to_sq100 = max(1.0, self.t_of("square root of 100") - 0.2 - self.elapsed())
        self.play(n_tr.animate.set_value(28), run_time=t_to_sq100, rate_func=linear)

        self.at("square root of 100")
        t_to_40 = max(0.8, self.t_of("40 divided by 10") - 0.2 - self.elapsed())
        self.play(FadeIn(eq1, shift=RIGHT * 0.15), n_tr.animate.set_value(65), run_time=t_to_40, rate_func=linear)

        self.at("40 divided by 10")
        t_to_10 = max(0.8, self.t_of("The 10") - 0.2 - self.elapsed())
        self.play(FadeIn(eq2, shift=RIGHT * 0.15), n_tr.animate.set_value(100), run_time=t_to_10, rate_func=smooth)
        self.play(FadeIn(band), FadeIn(band_lbl), run_time=0.45)

        self.at("The 10")
        self.play(FadeOut(eq1), FadeOut(eq2), FadeIn(sig_curve), run_time=0.6)

        self.at("size and timing")
        self.play(FadeIn(v_brk), FadeIn(h_brk), FadeIn(h_lbl), run_time=0.7)
        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        # Start on College rung (2), hop to Graduate (3) on "repeat the recording"
        badge = level_badge(2)
        stag = scope_tag("schematic", size=24, color=C_GRAY)

        # Panel 1: No-flash control
        P, baseline, flash_line = erp_plot(box=(-3.2, 5.2, -1.65, 1.55), y_range=(-45, 45), show_ticks=False)
        ctrl_title = T("no-flash control", size=30, color=C_WHITE).move_to([1.0, 2.55, 0])
        no_flash = make_flash_icon(center=[-4.8, 0.0, 0], radius=0.40, color=C_AMBER)
        slash = Line([-5.25, -0.45, 0], [-4.35, 0.45, 0], stroke_color=C_WHITE, stroke_width=5.5)

        rng = np.random.default_rng(202)
        resid_y = rng.normal(0.0, 4.0, size=ERP_N_PTS)
        resid_trace = trace_from_y(P, resid_y, color=C_MAGENTA, width=3.4)

        red_bump_y1 = resid_y + 26.0 * np.exp(-0.5 * ((ERP_T - 0.50) / 0.055) ** 2)
        red_bump_y2 = rng.normal(0.0, 4.0, size=ERP_N_PTS) + 25.0 * np.exp(-0.5 * ((ERP_T - 0.50) / 0.055) ** 2)
        red_tr1 = trace_from_y(P, red_bump_y1, color=C_RED, width=4.0)
        red_tr2 = trace_from_y(P, red_bump_y2, color=C_RED, width=3.4, opacity=0.75).shift(UP * 0.14)
        unw_lbl = T("unwanted timed signal", size=26, color=C_RED).move_to([1.0, -2.55, 0])

        panel1 = VGroup(P, baseline, flash_line, ctrl_title, no_flash, slash)

        # Panel 2: Three stacked scrolling traces (EEG, eye, chin)
        eeg_box = scrolling_wave_box(-3.2, 5.2, 0.80, 2.25, color=C_TEAL)
        eye_box = scrolling_wave_box(-3.2, 5.2, -0.85, 0.60, color=C_GRAY)
        chin_box = scrolling_wave_box(-3.2, 5.2, -2.50, -1.05, color=C_GRAY)
        eeg_lbl = T("EEG", size=26, color=C_TEAL).next_to(eeg_box.frame, LEFT, buff=0.22)
        eye_lbl = T("eye", size=26, color=C_GRAY).next_to(eye_box.frame, LEFT, buff=0.22)
        chin_lbl = T("chin", size=26, color=C_GRAY).next_to(chin_box.frame, LEFT, buff=0.22)

        ph = ValueTracker(0.0)
        spike_on = ValueTracker(0.0)

        def w_eeg(us, p):
            base = 0.25 * np.sin(TAU * (3.0 * us - p))
            dist = spike_on.get_value() * 0.82 * np.exp(-0.5 * ((us - 0.50) / 0.045) ** 2)
            return base + dist

        def w_eye(us, p):
            base = 0.08 * np.sin(TAU * (1.2 * us - p))
            sp = spike_on.get_value() * 0.90 * np.exp(-0.5 * ((us - 0.50) / 0.032) ** 2)
            return base + sp

        def w_chin(us, p):
            base = 0.12 * np.sin(TAU * (6.0 * us - 1.5 * p))
            env = np.exp(-0.5 * ((us - 0.50) / 0.055) ** 2)
            twitch = spike_on.get_value() * 0.78 * env * np.sin(TAU * (24.0 * us - 3.0 * p))
            return base + twitch

        def make_wave_seg(bounds, p_val, wave_fn, u0=0.37, u1=0.63, color=C_RED, width=4.4, n=64):
            x0, x1, mid_y, max_amp = bounds
            us = np.linspace(u0, u1, n)
            xs = x0 + us * (x1 - x0)
            ys = mid_y + max_amp * wave_fn(us, p_val)
            m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
            m.set_points_as_corners([np.array([x, y, 0]) for x, y in zip(xs, ys)])
            return m

        def live_red_seg(bounds, wave_fn, width=4.6):
            def build():
                op = 1.0 if spike_on.get_value() >= 0.05 else 0.0
                m = make_wave_seg(bounds, ph.get_value(), wave_fn, u0=0.37, u1=0.63, color=C_RED, width=width, n=64)
                m.set_stroke(opacity=op)
                return m
            return always_redraw(build)

        tr_eeg = live_wave(eeg_box.bounds, ph, lambda: 1.0, wave_fn=w_eeg, color=C_TEAL, width=3.8)
        tr_eye = live_wave(eye_box.bounds, ph, lambda: 1.0, wave_fn=w_eye, color=C_GRAY, width=3.2)
        tr_chin = live_wave(chin_box.bounds, ph, lambda: 1.0, wave_fn=w_chin, color=C_GRAY, width=2.8)
        red_eeg = live_red_seg(eeg_box.bounds, w_eeg, width=4.6)
        red_eye = live_red_seg(eye_box.bounds, w_eye, width=4.2)
        red_chin = live_red_seg(chin_box.bounds, w_chin, width=3.8)

        # RED distortion highlight around trial window + excluded tag
        flag_box = Rectangle(width=2.25, height=4.90, stroke_color=C_RED, stroke_width=4.0,
                             fill_color=C_RED, fill_opacity=0.10).move_to([1.0, -0.125, 0])
        excl_tag = chip("excluded", color=C_RED, size=24, pad=0.12).move_to([1.0, 2.75, 0])

        panel2 = VGroup(eeg_box, eye_box, chin_box, eeg_lbl, eye_lbl, chin_lbl)

        self.add(badge, stag, panel1, resid_trace)
        self.at("repeat the recording")
        hop_badge(self, badge, 3, run_time=0.6)

        t_to_rp = max(0.3, self.t_of("A repeatable peak") - 0.2 - self.elapsed())
        self.wait(t_to_rp)

        self.at("A repeatable peak")
        self.play(FadeOut(resid_trace), FadeIn(red_tr1), FadeIn(red_tr2), FadeIn(unw_lbl), run_time=0.8)

        self.at("Blinks and muscle twitches")
        self.play(
            FadeOut(panel1), FadeOut(red_tr1), FadeOut(red_tr2), FadeOut(unw_lbl),
            run_time=0.35,
        )
        spike_on.set_value(1.0)
        self.play(
            FadeIn(panel2), FadeIn(tr_eeg), FadeIn(tr_eye), FadeIn(tr_chin),
            FadeIn(red_eeg), FadeIn(red_eye), FadeIn(red_chin),
            run_time=0.45,
        )
        t_to_fl = max(0.5, self.t_of("Flagged trials are left out") - 0.2 - self.elapsed())
        self.play(ph.animate.set_value(t_to_fl * 0.55), run_time=t_to_fl, rate_func=linear)

        self.at("Flagged trials are left out")
        self.play(FadeIn(flag_box), FadeIn(excl_tag), run_time=0.45)
        # Capture the flagged red artifact traces inside the box, then slide out & fade away
        # while removing the artifact from the live traces so clean traces remain.
        p_snap = ph.get_value()
        snap_grp = VGroup(
            flag_box.copy(),
            excl_tag.copy(),
            make_wave_seg(eeg_box.bounds, p_snap, w_eeg, color=C_RED, width=4.6),
            make_wave_seg(eye_box.bounds, p_snap, w_eye, color=C_RED, width=4.2),
            make_wave_seg(chin_box.bounds, p_snap, w_chin, color=C_RED, width=3.8),
        )
        self.remove(flag_box, excl_tag, red_eeg, red_eye, red_chin)
        self.add(snap_grp)
        spike_on.set_value(0.0)
        self.play(
            snap_grp.animate.shift(RIGHT * 2.2 + UP * 0.20).set_opacity(0.0),
            ph.animate.set_value(ph.get_value() + 1.0),
            run_time=1.0,
        )
        self.remove(snap_grp)
        self.finish()


class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic", size=24, color=C_GRAY)

        # Beat 1: timing sharp vs location blurred
        cortex = make_cortex(center=[-2.6, -0.55, 0], width=5.6, height=3.8, n_cols=7, n_rows=2, electrodes=True)
        for g in cortex.glows:
            g.set_fill(opacity=0.38)
        cortex.field_patch.set_fill(opacity=0.22)
        loc_lbl = T("location: blurred", size=26, color=C_TEAL).move_to([-2.6, -2.95, 0])

        tbox = scrolling_wave_box(0.85, 6.2, -1.7, 1.25, color=C_TEAL, label="EEG voltage (schematic)", label_pos="top")
        fx = tbox.bounds[0] + (tbox.bounds[1] - tbox.bounds[0]) * 0.28
        bx = tbox.bounds[0] + (tbox.bounds[1] - tbox.bounds[0]) * 0.56
        fline = DashedLine([fx, -1.62, 0], [fx, 1.18, 0], color=C_AMBER, stroke_width=3.2, dash_length=0.14)
        ph = ValueTracker(0.0)
        tr1 = live_wave(tbox.bounds, ph, lambda: 1.0,
                        wave_fn=lambda us, p: 0.72 * np.exp(-0.5 * ((us - 0.56) / 0.04) ** 2) + 0.1 * np.sin(TAU * (3 * us - p)),
                        color=C_TEAL, width=4.0)
        t_brk = BraceBetweenPoints([fx, -1.78, 0], [bx, -1.78, 0], direction=DOWN, color=C_WHITE)
        t_lbl = T("timing: sharp", size=26, color=C_WHITE).next_to(t_brk, DOWN, buff=0.10)

        beat1 = VGroup(cortex, loc_lbl, tbox, fline, t_brk, t_lbl)

        # Beat 2: isolated retina + blunt-ended synaptic block symbols
        retina = make_retina(center=[-2.6, -0.45, 0], width=4.3, height=3.1, electrodes=True, labeled=True)
        iso_tag = T("isolated retina", size=24, color=C_WHITE).move_to([-2.6, -2.75, 0])
        r_flash = make_flash_icon(center=[-2.6, 2.15, 0], radius=0.28, color=C_AMBER)
        erg_box = scrolling_wave_box(0.85, 6.2, -1.7, 1.25, color=C_BLUE, label="ERG voltage (schematic)", label_pos="top")
        ls_lbl = T("light-sensing cells (schematic)", size=24, color=C_BLUE).next_to(erg_box.frame, UP, buff=0.14)

        for g in retina.glows:
            g.set_fill(opacity=0.45)

        block_tr = ValueTracker(0.0)
        def erg_fn(us, p):
            b = block_tr.get_value()
            full_w = 0.65 * np.exp(-0.5 * ((us - 0.48) / 0.07) ** 2) - 0.25 * np.exp(-0.5 * ((us - 0.30) / 0.04) ** 2)
            ls_only = -0.35 * np.exp(-0.5 * ((us - 0.30) / 0.045) ** 2)
            return (1 - b) * full_w + b * ls_only + 0.06 * np.sin(TAU * (2 * us - p))

        erg_tr = live_wave(erg_box.bounds, ph, lambda: 1.0, wave_fn=erg_fn, color=C_BLUE, width=4.2)

        blocks = VGroup(*[
            make_synaptic_block([-2.6 + dx, -0.45 + 0.52, 0], width=0.34, color=C_WHITE)
            for dx in (-1.2, 0.0, 1.2)
        ])

        beat2 = VGroup(retina, iso_tag, r_flash, erg_box)

        # Beat 3: correlation != cause (no arrows connecting wave and state box)
        wave_box3 = scrolling_wave_box(-5.2, 0.6, -1.4, 1.4, color=C_TEAL, label="surface wave", label_pos="top")
        st_tr = ValueTracker(0.0)
        w3 = live_wave(wave_box3.bounds, ph, lambda: 0.85,
                       wave_fn=lambda us, p: 0.55 * np.sin(TAU * (1.8 * us - p)), color=C_TEAL, width=4.2)
        state_box = RoundedRectangle(corner_radius=0.14, width=3.4, height=2.2,
                                     stroke_color=C_WHITE, stroke_width=2.8, fill_color=BG, fill_opacity=0.8).move_to([3.5, 0.0, 0])
        state_lbl = T("state", size=30, color=C_WHITE).move_to(state_box.get_top() + DOWN * 0.48)
        state_bar_bg = RoundedRectangle(corner_radius=0.05, width=2.4, height=0.36,
                                        stroke_color=C_GRAY, stroke_width=2.0).move_to([3.5, -0.35, 0])
        state_bar = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.04,
            width=max(0.18, 2.24 * (0.5 + 0.45 * np.sin(ph.get_value() * TAU * 0.6))),
            height=0.24, stroke_width=0, fill_color=C_WHITE, fill_opacity=0.85,
        ).move_to([2.38 + max(0.18, 2.24 * (0.5 + 0.45 * np.sin(ph.get_value() * TAU * 0.6))) / 2, -0.35, 0]))
        corr_tag = T("correlation ≠ cause", size=30, color=GOLD).move_to([0.4, -2.55, 0])

        self.add(badge, stag, beat1, tr1)
        self.at("blend many cells")
        t_to_ret = max(0.5, self.t_of("a retina") - 0.2 - self.elapsed())
        self.play(ph.animate.set_value(t_to_ret * 0.6), run_time=t_to_ret, rate_func=linear)

        self.at("a retina")
        self.play(FadeOut(beat1), FadeOut(tr1), run_time=0.35)
        self.play(FadeIn(beat2), FadeIn(erg_tr), run_time=0.45)
        t_to_blk = max(0.3, self.t_of("blocking downstream synaptic") - 0.2 - self.elapsed())
        self.play(ph.animate.set_value(ph.get_value() + t_to_blk * 0.6), run_time=t_to_blk, rate_func=linear)

        self.at("blocking downstream synaptic")
        old_erg_lbl = erg_box.label
        erg_box.remove(old_erg_lbl)
        self.play(
            FadeIn(blocks),
            retina.glows[1].animate.set_fill(opacity=0.04),
            retina.glows[2].animate.set_fill(opacity=0.04),
            block_tr.animate.set_value(1.0),
            FadeOut(old_erg_lbl, run_time=0.35),
            run_time=0.5,
        )
        self.remove(old_erg_lbl)
        erg_box.add(ls_lbl)
        erg_box.label = ls_lbl
        self.play(FadeIn(ls_lbl), run_time=0.35)
        t_to_sw = max(0.4, self.t_of("a surface wave") - 0.2 - self.elapsed())
        self.play(ph.animate.set_value(ph.get_value() + t_to_sw * 0.6), run_time=t_to_sw, rate_func=linear)

        self.at("a surface wave")
        self.play(FadeOut(beat2), FadeOut(erg_tr), FadeOut(blocks), run_time=0.35)
        self.play(
            FadeIn(wave_box3), FadeIn(w3), FadeIn(state_box), FadeIn(state_lbl),
            FadeIn(state_bar_bg), FadeIn(state_bar), FadeIn(corr_tag),
            run_time=0.45,
        )
        rest = max(0.4, self.narration_s + 0.4 - self.elapsed())
        self.play(ph.animate.set_value(ph.get_value() + rest * 0.8), run_time=rest, rate_func=linear)
        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tbox = scrolling_wave_box(-5.9, -2.5, -1.65, 1.0, color=C_TEAL, label="EEG trace", label_pos="top")
        ph = ValueTracker(0.0)
        tr = live_wave(tbox.bounds, ph, lambda: 0.78, color=C_TEAL, width=3.8, n=80)

        # 1. sleep-stage scoring (compact 3-trace strip)
        b1 = RoundedRectangle(corner_radius=0.10, width=2.45, height=1.55,
                              stroke_color=C_GRAY, stroke_width=2.2, fill_color=BG, fill_opacity=0.8)
        s_lines = VGroup()
        for k, freq in enumerate((2.0, 4.5, 1.2)):
            xs = np.linspace(-1.0, 1.0, 40)
            y_off = 0.42 - k * 0.42
            ys = [y_off + 0.12 * np.sin(freq * TAU * x / 2.0) for x in xs]
            s_lines.add(VMobject(stroke_color=C_TEAL, stroke_width=2.6).set_points_as_corners([np.array([x, y, 0]) for x, y in zip(xs, ys)]))
        l1 = T("sleep-stage scoring", size=22, color=C_WHITE).next_to(b1, DOWN, buff=0.16)
        obj1 = VGroup(b1, s_lines, l1).move_to([-0.55, 0.25, 0])

        # 2. infant vision testing (striped square + short TEAL trace)
        b2 = RoundedRectangle(corner_radius=0.10, width=2.45, height=1.55,
                              stroke_color=C_GRAY, stroke_width=2.2, fill_color=BG, fill_opacity=0.8)
        sq = VGroup(*[
            Rectangle(width=0.12, height=0.85, stroke_width=0,
                      fill_color=C_WHITE if i % 2 == 0 else BG, fill_opacity=0.95).move_to([-0.82 + i * 0.12, 0.0, 0])
            for i in range(6)
        ])
        xs2 = np.linspace(0.05, 1.05, 30)
        ys2 = [0.28 * np.exp(-0.5 * ((x - 0.55) / 0.14) ** 2) - 0.10 for x in xs2]
        tr2 = VMobject(stroke_color=C_TEAL, stroke_width=3.0).set_points_as_corners([np.array([x, y, 0]) for x, y in zip(xs2, ys2)])
        l2 = T("infant vision testing", size=22, color=C_WHITE).next_to(b2, DOWN, buff=0.16)
        obj2 = VGroup(b2, sq, tr2, l2).move_to([2.25, 0.25, 0])

        # 3. brain fluid flow (slow TEAL wave + separate soft BLUE-GRAY fluid pulse)
        b3 = RoundedRectangle(corner_radius=0.10, width=2.45, height=1.55,
                              stroke_color=C_GRAY, stroke_width=2.2, fill_color=BG, fill_opacity=0.8)
        xs3 = np.linspace(-1.0, 1.0, 40)
        ys3a = [0.28 + 0.18 * np.sin(TAU * x / 1.5) for x in xs3]
        ys3b = [-0.28 + 0.22 * np.exp(-0.5 * ((x - 0.15) / 0.35) ** 2) for x in xs3]
        w3a = VMobject(stroke_color=C_TEAL, stroke_width=3.0).set_points_as_corners([np.array([x, y, 0]) for x, y in zip(xs3, ys3a)])
        w3b = VMobject(stroke_color=C_FLUID, stroke_width=4.0).set_points_as_corners([np.array([x, y, 0]) for x, y in zip(xs3, ys3b)])
        l3 = T("brain fluid flow", size=22, color=C_WHITE).next_to(b3, DOWN, buff=0.16)
        obj3 = VGroup(b3, w3a, w3b, l3).move_to([5.05, 0.25, 0])

        stag = T("schematic", size=24, color=C_GRAY).move_to([2.25, -1.65, 0])

        self.add(badge, tbox, tr)

        self.at("sleep stage scoring")
        self.play(FadeIn(obj1, shift=UP * 0.18), FadeIn(stag), ph.animate.set_value(0.5), run_time=0.6)

        self.at("infant vision testing")
        self.play(FadeIn(obj2, shift=UP * 0.18), ph.animate.set_value(ph.get_value() + 0.6), run_time=0.6)

        self.at("brain fluid flow")
        self.play(FadeIn(obj3, shift=UP * 0.18), ph.animate.set_value(ph.get_value() + 0.6), run_time=0.6)

        rest = max(0.3, self.narration_s + 0.4 - self.elapsed())
        self.play(ph.animate.set_value(ph.get_value() + rest * 0.7), run_time=rest, rate_func=linear)
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        # Corner badge expands into full 4-rung HopLadder on the left (here=3)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.9,
            y_bottom=-2.45,
            spacing=1.32,
            text_w=5.3,
            hex_h=0.68,
            level_size=22,
            title_size=24,
            note_size=22,
        )

        # Right side: carried cortex + scrolling EEG + small retina + scrolling ERG
        cortex = make_cortex(center=[3.4, 1.35, 0], width=3.6, height=2.2, n_cols=6, n_rows=2, electrodes=True)
        for g in cortex.glows:
            g.set_fill(opacity=0.35)
        eeg_box = scrolling_wave_box(1.5, 5.7, -0.55, 0.35, color=C_TEAL, label="EEG voltage (schematic)", label_pos="down")

        retina = make_retina(center=[2.45, -2.15, 0], width=1.9, height=1.25, electrodes=True)
        for g in retina.glows:
            g.set_fill(opacity=0.35)
        erg_box = scrolling_wave_box(3.7, 5.95, -2.65, -1.70, color=C_BLUE, label="ERG (schematic)", label_pos="down")

        ph = ValueTracker(0.0)
        eeg_tr = live_wave(eeg_box.bounds, ph, lambda: 0.78, color=C_TEAL, width=3.5, n=70)
        erg_tr = live_wave(erg_box.bounds, ph, lambda: 0.70, color=C_BLUE, width=3.2, n=50)

        self.add(lad, cortex, eeg_box, eeg_tr, retina, erg_box, erg_tr)

        r0 = lad.fill(0, "Electrical signals sum at the surface")
        r1 = lad.fill(1, "Aligned cells produce larger\nsurface voltages")
        r2 = lad.fill(2, "Averaging reduces independent\nrandom noise")
        r3 = lad.fill(3, "Control noise and test\ncauses separately")

        self.at("surface")
        self.play(FadeIn(r0, shift=RIGHT * 0.15), ph.animate.set_value(0.45), run_time=0.55)

        self.at("record")
        self.play(FadeIn(r1, shift=RIGHT * 0.15), ph.animate.set_value(ph.get_value() + 0.55), run_time=0.55)

        self.at("summed")
        self.play(FadeIn(r2, shift=RIGHT * 0.15), ph.animate.set_value(ph.get_value() + 0.55), run_time=0.55)

        self.at("activity")
        self.play(FadeIn(r3, shift=RIGHT * 0.15), ph.animate.set_value(ph.get_value() + 0.55), run_time=0.55)

        rest = max(0.3, self.narration_s + 0.4 - self.elapsed())
        self.play(ph.animate.set_value(ph.get_value() + rest * 0.65), run_time=rest, rate_func=linear)
        self.finish()


class S14End(EndCard):
    LINE = "Surface electrodes record the summed electrical\nactivity of many cells without entering any cell."
