# =============================================================================
# COLOUR MAP (one colour per concept, kept across every scene)
#   TEAL        #3FB8C0  -- target "one neuron" / unit 1 (soma, spikes, ticks, bars)
#   PURPLE      #B07CD8  -- second nearby neuron / unit 2 (clearly distinct from TEAL)
#   AMBER       #F2A93B  -- extracellular electrode / microphone / bare tip sensing zone
#   STIM_BLUE   #5B8DEF  -- stimulus onset line & 1 s stimulus window (distinct from TEAL)
#   RED         #FC6255  -- refractory-period violation warning ("too close")
#   GOLD        #D4A843  -- hop ladder current rung, level name, brackets, countdown ring
#   NEURON_GRAY #70788A  -- background / neighbor neurons (shapes only, never low-opacity text)
#   INSUL_DARK  #2A303D  -- dark insulation sleeve on electrode shaft
#   TEXT        #E8EAF0  -- primary labels, voltage trace line, ladder rails & rungs
#   BG          #0f1117  -- dark background
#
# ONE PICTURE OF THE WORLD
#   A schematic patch of living nervous tissue: a larger central TEAL neuron,
#   nearby smaller neighbor neurons (including one PURPLE neighbor when pulled
#   back), and a fine AMBER metal electrode whose bare tip sits in the fluid
#   just outside the intact TEAL membrane. On the right, a scrolling light
#   voltage trace shows sharp blips timed to firing; those blips sort into
#   unit tick rows, stack into a 10-trial stimulus-aligned raster, and turn
#   into computed firing-rate bars.
#
# SCENE-BY-SCENE MOTION & COMPUTATION
#   s00_g7_hook       : 18 branching neurons flash independently from seeded Poisson times; central TEAL neuron highlights, neighbors dim, '?' pops.
#   s01_title         : Standard TitleCard.
#   s02_g7_analogy    : Speaker cones emit expanding sound rings as AMBER mic slides in; morphs into tissue + electrode; live scrolling trace draws tall TEAL & small neighbor blips.
#   s03_hs_electrode  : Badge hops to High school; closed inward/outward current loops animate across TEAL membrane; extracellular fluid shades by distance; insulation & bare tip halo revealed.
#   s04_hs_sorting    : Pulls back to reveal PURPLE neuron; shared trace sums both waveforms (incl. one overlapping blip); distance markers + overlaid waveform families; sweeping brackets sort ticks into unit 1 & unit 2.
#   s05_hs_uses       : Unit 1 train shifts left; three labeled object icons pop in one per clause (touch/light bar, nerve bundle + needle, dropper + changing spike trace).
#   s06_col_readout   : Badge hops to College; single trial plays live, two more drop in, remaining rows stack into aligned raster at BLUE stimulus onset; firing rate formula builds below.
#   s07_col_predict   : Exact 10-trial raster (40 computed ticks in 2 s rest, 40 in 1 s stimulus); running counters stop at 40; question card appears.
#   s08_pause         : PredictPause holding the exact 10-trial raster and question card for 4.5 s.
#   s09_col_rate      : Raster compresses upward; equations compute 20 s -> 2 spikes/s and 10 s -> 4 spikes/s as live TEAL bars rise to exact heights; raster clears to '2x rest' bracket.
#   s10_grad_controls : Badge hops to Graduate; PURPLE tick slides into TEAL unit 1 row inside refractory-period bracket, flagged RED 'too close'; second clean row tagged 'no violations ≠ proof'.
#   s11_grad_limits   : Tissue patch + live trace show tiny ripple from small active GRAY cell; imaging scan frame sweeps to reveal it glowing; right panel swaps 'associated' for 'compare with control'.
#   s12_grad_enabled  : AMBER electrode feeds three animated schematic icons: rotating light bar tuning, square arena place field with clustered spikes, cue + tight dopamine burst.
#   s13_close         : Corner badge grows into full HopLadder at left; TEAL neuron + electrode + estimated unit row hold gently at right; 4 rungs fill on cues.
#   s14_end           : Standard EndCard with exact endLine.
# =============================================================================
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder
from kx_manim import TAIL

# ---------------------------------------------------------------------------
# Film colour constants
# ---------------------------------------------------------------------------
PURPLE = "#B07CD8"
AMBER = "#F2A93B"
STIM_BLUE = "#5B8DEF"
NEURON_GRAY = "#70788A"
INSUL_DARK = "#2A303D"
LIGHT_TRACE = TEXT

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Tiny microphone outside one neuron",
    "Sort spike shapes into units",
    "Compare firing rate to rest",
    "Check isolation, sampling, and cause",
]

# Deterministic 10-trial raster spike data (exact counts: 40 rest, 40 stimulus)
# Rest window: [-2.0, 0.0] s (40 spikes across 10 rows: counts sum to 40)
# Stimulus window: [0.0, 1.0] s (40 spikes across 10 rows: counts sum to 40)
def _generate_raster_spikes(seed=17):
    rng = np.random.default_rng(seed)
    rest_counts = [4, 3, 5, 4, 4, 3, 5, 4, 4, 4]   # sum = 40
    stim_counts = [4, 5, 3, 4, 4, 5, 3, 4, 4, 4]   # sum = 40
    rest_rows, stim_rows = [], []
    for rc, sc in zip(rest_counts, stim_counts):
        # Stratified with slight jitter so ticks never overlap
        edges_r = np.linspace(-1.92, -0.08, rc + 1)
        rs = [float(rng.uniform(edges_r[i] + 0.03, edges_r[i + 1] - 0.03)) for i in range(rc)]
        edges_s = np.linspace(0.06, 0.94, sc + 1)
        ss = [float(rng.uniform(edges_s[i] + 0.015, edges_s[i + 1] - 0.015)) for i in range(sc)]
        rest_rows.append(rs)
        stim_rows.append(ss)
    return rest_rows, stim_rows

REST_SPIKES, STIM_SPIKES = _generate_raster_spikes(17)
assert sum(len(r) for r in REST_SPIKES) == 40
assert sum(len(r) for r in STIM_SPIKES) == 40


# ---------------------------------------------------------------------------
# Shared level badge (top-left box x: -6.3..-3.6, y: 1.7..3.5)
# ---------------------------------------------------------------------------
def level_badge(level_idx, x=-6.02, y_bottom=1.88, spacing=0.42, half=0.18):
    """Mini hop ladder in top-left corner with level name to its right in GOLD bold 32 pt."""
    g = VGroup()
    y_top = y_bottom + 3 * spacing
    rails = VGroup(
        Line([x - half, y_bottom - 0.1, 0], [x - half, y_top + 0.16, 0], color=TEXT, stroke_width=3),
        Line([x + half, y_bottom - 0.1, 0], [x + half, y_top + 0.16, 0], color=TEXT, stroke_width=3),
    )
    rungs = VGroup(*[
        Line([x - half, y_bottom + i * spacing, 0], [x + half, y_bottom + i * spacing, 0],
             color=TEXT, stroke_width=3.5)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    def rung_y(i):
        return y_bottom + i * spacing

    gold = Line([x - half * 0.85, rung_y(level_idx), 0], [x + half * 0.85, rung_y(level_idx), 0],
                color=GOLD, stroke_width=4.5)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hx = hex_mascot(0.38)
    hx.move_to([x, rung_y(level_idx) + hx.height / 2 + 0.02, 0])
    hx.layout_ok = True

    # Keep label nicely sized inside top-left zone
    label = T(LEVEL_NAMES[level_idx], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.22, (y_bottom + y_top) / 2, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.15:
        label.scale((-3.15 - label.get_left()[0]) / label.width)

    g.add(rails, rungs, gold, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = label
    g.rung_y = rung_y
    g.bx = x
    g.level_idx = level_idx
    return g


def hop_badge(scene, badge, new_level):
    """Hex hops up one rung with gold bar, label swaps cleanly, subtle single scale pulse."""
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to(old_label.get_left(), aligned_edge=LEFT)
    if new_label.get_right()[0] > -3.15:
        new_label.scale((-3.15 - new_label.get_left()[0]) / new_label.width)

    target_y = badge.rung_y(new_level)
    target_hex = np.array([badge.bx, target_y + badge.hex.height / 2 + 0.02, 0.0])
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to([badge.bx, target_y, 0]),
        swap(old_label, new_label, run_time=0.6),
        run_time=0.6,
        rate_func=smooth,
    )
    scene.play(
        badge.hex.animate.shift(DOWN * 0.04),
        rate_func=there_and_back,
        run_time=0.16,
    )
    badge.label = new_label
    badge.level_idx = new_level


# ---------------------------------------------------------------------------
# Reusable schematic drawings: neuron, electrode, voltage waveform
# ---------------------------------------------------------------------------
def make_neuron(center, radius=0.38, color=NEURON_GRAY, n_branches=5, seed=0, stroke=2.8, fill_op=0.22):
    """A stylized branching neuron (soma + radiating dendrites + axon line). No molecular structure."""
    rng = np.random.default_rng(seed)
    c = np.array([center[0], center[1], 0.0], dtype=float)
    soma = Circle(radius=radius, stroke_color=color, stroke_width=stroke,
                  fill_color=color, fill_opacity=fill_op).move_to(c)
    branches = VGroup()
    angles = np.linspace(0, TAU, n_branches, endpoint=False) + rng.uniform(-0.28, 0.28, n_branches)
    for k, ang in enumerate(angles):
        length = radius * rng.uniform(1.5, 2.3) if k != 0 else radius * rng.uniform(2.0, 2.8)
        p0 = c + radius * 0.96 * np.array([np.cos(ang), np.sin(ang), 0.0])
        mid_ang = ang + rng.uniform(-0.25, 0.25)
        p1 = p0 + length * 0.55 * np.array([np.cos(mid_ang), np.sin(mid_ang), 0.0])
        end_ang = mid_ang + rng.uniform(-0.3, 0.3)
        p2 = p1 + length * 0.55 * np.array([np.cos(end_ang), np.sin(end_ang), 0.0])
        br = VMobject(stroke_color=color, stroke_width=max(1.8, stroke * 0.8), fill_opacity=0)
        br.set_points_smoothly([p0, p1, p2])
        branches.add(br)
        # Small secondary fork on half the branches
        if k % 2 == 1:
            fork_ang = end_ang + rng.choice([-0.55, 0.55])
            pf = p1 + length * 0.42 * np.array([np.cos(fork_ang), np.sin(fork_ang), 0.0])
            fb = Line(p1, pf, stroke_color=color, stroke_width=max(1.4, stroke * 0.6))
            branches.add(fb)
    g = VGroup(branches, soma)
    g.soma = soma
    g.branches = branches
    g.base_color = color
    g.base_fill = fill_op
    return g


def flash_amount(t, spike_times, width=0.14):
    """Smooth pulse in [0, 1] peaking right at each spike time."""
    if len(spike_times) == 0:
        return 0.0
    dt = np.asarray(spike_times) - t
    v = np.exp(-0.5 * (dt / width) ** 2)
    return float(np.clip(np.max(v), 0.0, 1.0))


def extracellular_spike(dt, amp=1.0, width=0.055):
    """Realistic biphasic extracellular spike waveform (sharp negative trough + smaller positive rebound)."""
    # Negative trough centered at dt=0, smaller positive overshoot after
    s1 = -amp * np.exp(-0.5 * (dt / width) ** 2)
    s2 = 0.42 * amp * np.exp(-0.5 * ((dt - width * 1.9) / (width * 1.45)) ** 2)
    s0 = 0.16 * amp * np.exp(-0.5 * ((dt + width * 1.5) / (width * 1.15)) ** 2)
    return s0 + s1 + s2


def make_electrode(tip_pos, length=2.4, angle_deg=58, insulated=False, tip_glow=False):
    """Fine AMBER metal electrode pointing to tip_pos (sitting in extracellular fluid)."""
    tip = np.array([tip_pos[0], tip_pos[1], 0.0], dtype=float)
    ang = np.deg2rad(angle_deg)
    u = np.array([np.cos(ang), np.sin(ang), 0.0])   # direction away from tip along shaft
    n = np.array([-np.sin(ang), np.cos(ang), 0.0])  # perpendicular

    # Tapered metallic needle tip
    p_left = tip + 0.34 * u + 0.075 * n
    p_right = tip + 0.34 * u - 0.075 * n
    tip_cone = Polygon(tip, p_left, p_right, stroke_color=AMBER, stroke_width=2.5,
                       fill_color=AMBER, fill_opacity=0.95)
    # Upper shaft
    s_l0 = p_left
    s_r0 = p_right
    s_l1 = tip + length * u + 0.115 * n
    s_r1 = tip + length * u - 0.115 * n
    shaft = Polygon(s_l0, s_l1, s_r1, s_r0, stroke_color=AMBER, stroke_width=2.5,
                    fill_color=AMBER if not insulated else INSUL_DARK, fill_opacity=0.92)
    if insulated:
        shaft.set_stroke(color="#9AA3B2", width=2.4)
    g = VGroup(shaft, tip_cone)
    if tip_glow:
        glow = Circle(radius=0.18, stroke_color=AMBER, stroke_width=0,
                      fill_color=AMBER, fill_opacity=0.35).move_to(tip)
        glow.layout_ok = True
        g.add_to_back(glow)
        g.glow = glow
    g.shaft = shaft
    g.tip_cone = tip_cone
    g.tip_pt = tip
    g.u_dir = u
    g.n_dir = n
    return g


def make_speaker(center, scale=1.0, color=NEURON_GRAY):
    """Stylized speaker cone facing right (no people)."""
    c = np.array([center[0], center[1], 0.0], dtype=float)
    body = Rectangle(width=0.28 * scale, height=0.34 * scale, stroke_color=color, stroke_width=2.4,
                     fill_color=color, fill_opacity=0.25).move_to(c + LEFT * 0.12 * scale)
    cone = Polygon(
        c + UP * 0.17 * scale,
        c + RIGHT * 0.30 * scale + UP * 0.34 * scale,
        c + RIGHT * 0.30 * scale + DOWN * 0.34 * scale,
        c + DOWN * 0.17 * scale,
        stroke_color=color, stroke_width=2.4, fill_color=color, fill_opacity=0.18,
    )
    return VGroup(body, cone)


def make_microphone(tip_pos, length=1.55, angle_deg=55):
    """Tiny AMBER microphone pointing to tip_pos (morphs cleanly into electrode)."""
    tip = np.array([tip_pos[0], tip_pos[1], 0.0], dtype=float)
    ang = np.deg2rad(angle_deg)
    u = np.array([np.cos(ang), np.sin(ang), 0.0])
    n = np.array([-np.sin(ang), np.cos(ang), 0.0])
    head = Circle(radius=0.17, stroke_color=AMBER, stroke_width=2.8,
                  fill_color=AMBER, fill_opacity=0.85).move_to(tip)
    grille = Line(tip + 0.09 * n, tip - 0.09 * n, color=BG, stroke_width=2.5)
    handle = Polygon(
        tip + 0.14 * u + 0.065 * n,
        tip + length * u + 0.095 * n,
        tip + length * u - 0.095 * n,
        tip + 0.14 * u - 0.065 * n,
        stroke_color=AMBER, stroke_width=2.4, fill_color=AMBER, fill_opacity=0.75,
    )
    return VGroup(handle, head, grille)


def make_raster_10(left_x=-3.2, right_x=5.6, top_y=1.9, bottom_y=-1.45, show_rest_box=True, show_stim_box=True):
    """Build the exact 10-trial raster with 40 rest ticks (-2..0 s) and 40 stimulus ticks (0..1 s)."""
    # Time axis maps [-2.0, 1.0] -> [left_x, right_x]
    def tx(t_val):
        return left_x + (t_val - (-2.0)) / 3.0 * (right_x - left_x)

    x_onset = tx(0.0)
    ys = np.linspace(top_y - 0.18, bottom_y + 0.18, 10)
    tick_h = (ys[0] - ys[1]) * 0.62

    row_guides = VGroup(*[
        Line([left_x, y, 0], [right_x, y, 0], color=NEURON_GRAY, stroke_width=1.0).set_opacity(0.28)
        for y in ys
    ])
    for m in row_guides:
        m.layout_ok = True

    rest_ticks = VGroup()
    stim_ticks = VGroup()
    for i, y in enumerate(ys):
        for ts in REST_SPIKES[i]:
            x = tx(ts)
            tk = Line([x, y - tick_h / 2, 0], [x, y + tick_h / 2, 0], color=TEAL, stroke_width=3.0)
            tk.layout_ok = True
            rest_ticks.add(tk)
        for ts in STIM_SPIKES[i]:
            x = tx(ts)
            tk = Line([x, y - tick_h / 2, 0], [x, y + tick_h / 2, 0], color=TEAL, stroke_width=3.0)
            tk.layout_ok = True
            stim_ticks.add(tk)

    rest_box = Rectangle(
        width=(x_onset - left_x), height=(top_y - bottom_y),
        stroke_color=TEXT, stroke_width=2.0, stroke_opacity=0.65 if show_rest_box else 0.0,
        fill_opacity=0.0,
    ).move_to([(left_x + x_onset) / 2, (top_y + bottom_y) / 2, 0])
    rest_box.layout_ok = True

    stim_box = Rectangle(
        width=(right_x - x_onset), height=(top_y - bottom_y),
        stroke_color=STIM_BLUE, stroke_width=3.2 if show_stim_box else 0.0,
        fill_color=STIM_BLUE, fill_opacity=0.10 if show_stim_box else 0.0,
    ).move_to([(x_onset + right_x) / 2, (top_y + bottom_y) / 2, 0])
    stim_box.layout_ok = True

    onset_line = Line([x_onset, bottom_y - 0.06, 0], [x_onset, top_y + 0.06, 0],
                      color=STIM_BLUE, stroke_width=4.0)
    onset_line.layout_ok = True

    g = VGroup(row_guides, rest_box, stim_box, onset_line, rest_ticks, stim_ticks)
    g.row_guides = row_guides
    g.rest_box = rest_box
    g.stim_box = stim_box
    g.onset_line = onset_line
    g.rest_ticks = rest_ticks
    g.stim_ticks = stim_ticks
    g.tx = tx
    g.x_onset = x_onset
    g.ys = ys
    g.left_x = left_x
    g.right_x = right_x
    g.top_y = top_y
    g.bottom_y = bottom_y
    return g


# ===========================================================================
# SCENE 0: s00_g7_hook (9.8 s, NO level badge)
# ===========================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(7)
        # 18 background GRAY neurons scattered across the whole frame (kept clear of 'one neuron', '?' and 'schematic')
        coords = [
            (-5.0, 2.3), (-3.2, 2.7), (-1.1, 2.6), (1.3, 2.5), (3.4, 2.4), (5.0, 1.9),
            (-5.3, 0.3), (-3.4, 0.7), (-1.8, 1.1), (3.5, 1.0), (4.6, 0.2), (5.5, -0.7),
            (-4.8, -1.8), (-2.9, -1.6), (-2.1, -2.5), (2.7, -1.8), (3.9, -1.3), (5.0, -1.5),
        ]
        bg_neurons = VGroup()
        bg_spikes = []
        for idx, (cx, cy) in enumerate(coords):
            n = make_neuron((cx, cy), radius=rng.uniform(0.28, 0.38), color=NEURON_GRAY,
                            n_branches=4, seed=100 + idx, stroke=2.8, fill_op=0.28)
            bg_neurons.add(n)
            # Independent irregular firing times (0..10.5 s)
            t_cur = rng.uniform(0.2, 2.2)
            st = []
            while t_cur < 10.6:
                st.append(t_cur)
                t_cur += rng.uniform(1.6, 3.6)
            bg_spikes.append(st)

        # Central TEAL neuron (larger, focal point)
        center_n = make_neuron((0.2, 0.15), radius=0.66, color=TEAL, n_branches=5, seed=42, stroke=4.2, fill_op=0.34)
        center_spikes = [0.7, 2.3, 3.8, 5.2, 6.7, 8.1, 9.4]

        clock = ValueTracker(0.0)
        dim_factor = ValueTracker(1.0)

        def make_tissue_updater(n_mob, st, is_center=False):
            def upd(m):
                t = clock.get_value()
                f = flash_amount(t, st, width=0.13)
                d = 1.0 if is_center else dim_factor.get_value()
                col = interpolate_color(
                    ManimColor(TEAL if is_center else NEURON_GRAY),
                    ManimColor("#FFFFFF") if is_center else ManimColor("#CFD6E3"),
                    0.78 * f if is_center else 0.7 * f,
                )
                m.soma.set_fill(col, opacity=(0.34 + 0.62 * f) * d if is_center else (0.28 + 0.62 * f) * d)
                m.soma.set_stroke(col, width=(4.2 if is_center else 2.8) + 2.0 * f, opacity=0.92 * d)
                m.branches.set_stroke(col, opacity=(0.86 if is_center else 0.72) * d + 0.25 * f * d)
            return upd

        for n_mob, st in zip(bg_neurons, bg_spikes):
            n_mob.add_updater(make_tissue_updater(n_mob, st, is_center=False))
        center_n.add_updater(make_tissue_updater(center_n, center_spikes, is_center=True))

        tag = scope_tag("schematic")
        self.add(bg_neurons, center_n, tag)

        # Beat 1: highlight central TEAL neuron with label (in a crisp backed pill clear of dendrites)
        t1 = self.t_of("called neurons") - 0.2
        self.play(clock.animate.set_value(max(0.2, t1)), run_time=max(0.2, t1), rate_func=linear)
        lbl_one_txt = T("one neuron", size=32, color=TEAL, weight=BOLD).move_to([0.62, -2.42, 0])
        lbl_one_bg = RoundedRectangle(corner_radius=0.12, width=lbl_one_txt.width + 0.34,
                                      height=lbl_one_txt.height + 0.22, stroke_color=TEAL,
                                      stroke_width=1.8, fill_color=BG, fill_opacity=0.94).move_to(lbl_one_txt)
        lbl_one_bg.layout_ok = True
        lbl_one = VGroup(lbl_one_bg, lbl_one_txt)
        self.play(FadeIn(lbl_one, shift=UP * 0.1), clock.animate.set_value(self.elapsed() + 0.45), run_time=0.45)

        # Beat 2: dim surrounding GRAY neurons slightly & pop '?' chip
        t2 = self.t_of("listen to just one") - 0.2
        if t2 > self.elapsed() + 0.05:
            dt = t2 - self.elapsed()
            self.play(clock.animate.set_value(t2), run_time=dt, rate_func=linear)

        q_chip = chip("?", color=GOLD, size=36, pad=0.22, fill_opacity=0.28)
        q_chip[0].set_fill(BG, opacity=0.94)
        q_chip.move_to(center_n.soma.get_center() + RIGHT * 1.45 + UP * 1.15)
        self.play(
            dim_factor.animate.set_value(0.32),
            FadeIn(q_chip, scale=0.7),
            clock.animate.set_value(self.elapsed() + 0.5),
            run_time=0.5,
        )

        # Hold remaining narration while neurons keep firing independently
        rem = self.narration_s + TAIL - self.elapsed()
        if rem > 0.05:
            self.play(clock.animate.set_value(self.elapsed() + rem), run_time=rem, rate_func=linear)
        self.finish()


# ===========================================================================
# SCENE 1: s01_title (2.0 s, standard TitleCard)
# ===========================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Extracellular Single-Unit Recording"


# ===========================================================================
# SCENE 2: s02_g7_analogy (17.125 s, Grade 7)
# ===========================================================================
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Speaker cluster on the left half
        spk_center_pos = np.array([-3.0, -0.55, 0.0])
        spk_bg_pos = [
            (-4.9, 0.85), (-3.8, 1.05), (-1.6, 0.7),
            (-5.0, -0.85), (-1.5, -0.8),
            (-4.7, -2.15), (-3.1, -2.25), (-1.7, -2.05),
        ]
        spk_center = make_speaker(spk_center_pos, scale=1.35, color=TEAL)
        spk_bgs = VGroup(*[make_speaker(p, scale=0.85, color=NEURON_GRAY) for p in spk_bg_pos])
        mic_tip = spk_center_pos + np.array([0.52, 0.15, 0.0])
        mic = make_microphone(mic_tip, length=1.6, angle_deg=48)

        # Sound rings expanding from speakers (computed from clock)
        clock = ValueTracker(0.0)
        rings_layer = always_redraw(lambda: self._sound_rings(
            clock.get_value(), spk_center_pos, spk_bg_pos
        ))

        self.play(FadeIn(spk_bgs), FadeIn(spk_center), run_time=0.55)
        self.add(rings_layer)

        # Slide AMBER microphone right beside TEAL speaker
        t_mic = self.t_of("tiny microphone") - 0.2
        if t_mic > self.elapsed() + 0.05:
            self.play(clock.animate.set_value(t_mic), run_time=t_mic - self.elapsed(), rate_func=linear)
        mic_start = mic.copy().shift(RIGHT * 1.4 + UP * 0.9)
        self.play(
            TransformFromCopy(mic_start, mic),
            clock.animate.set_value(self.elapsed() + 0.65),
            run_time=0.65,
        )
        self.remove(mic_start)

        # Morph speakers -> tissue neurons & microphone -> electrode
        t_el = self.t_of("fine electrode") - 0.2
        if t_el > self.elapsed() + 0.05:
            self.play(clock.animate.set_value(t_el), run_time=t_el - self.elapsed(), rate_func=linear)

        self.remove(rings_layer)
        neuron_center = make_neuron(spk_center_pos, radius=0.52, color=TEAL, n_branches=5, seed=42, stroke=3.4, fill_op=0.22)
        neurons_bg = VGroup(*[
            make_neuron(p, radius=0.26, color=NEURON_GRAY, n_branches=4, seed=20 + i, stroke=2.2, fill_op=0.16)
            for i, p in enumerate(spk_bg_pos)
        ])
        el_tip = spk_center_pos + np.array([0.62, 0.22, 0.0])
        electrode = make_electrode(el_tip, length=2.1, angle_deg=48, insulated=False)

        self.play(
            ReplacementTransform(spk_center, neuron_center),
            ReplacementTransform(spk_bgs, neurons_bg),
            ReplacementTransform(mic, electrode),
            clock.animate.set_value(self.elapsed() + 0.9),
            run_time=0.9,
        )

        # Right-side scrolling voltage trace (pre-populated so it is never empty)
        t0_trace = self.elapsed()
        teal_sp = [t0_trace - 2.1, t0_trace - 0.75, t0_trace + 0.55, t0_trace + 1.85, t0_trace + 3.1,
                   t0_trace + 4.35, t0_trace + 5.6, t0_trace + 6.9, t0_trace + 8.1]
        bg_sp = [t0_trace - 1.4, t0_trace - 0.1, t0_trace + 1.2, t0_trace + 2.55, t0_trace + 3.85,
                 t0_trace + 5.05, t0_trace + 6.3, t0_trace + 7.55]

        x0, x1, y_base = 0.25, 6.1, -0.35
        trace_axis = Line([x0, y_base, 0], [x1, y_base, 0], color=NEURON_GRAY, stroke_width=1.5).set_opacity(0.4)
        trace_axis.layout_ok = True
        trace_title = T("voltage trace (schematic)", size=24, color=TEXT).move_to([(x0 + x1) / 2, 1.35, 0])

        def trace_curve():
            t_now = clock.get_value()
            win = 3.2
            xs = np.linspace(x0, x1, 180)
            ts = t_now - win * (1.0 - (xs - x0) / (x1 - x0))
            ys = np.full_like(xs, y_base)
            for st in teal_sp:
                ys += 1.05 * extracellular_spike(ts - st, amp=1.0, width=0.048)
            for st in bg_sp:
                ys += 0.26 * extracellular_spike(ts - st, amp=1.0, width=0.04)
            m = VMobject(stroke_color=LIGHT_TRACE, stroke_width=3.2, fill_opacity=0)
            m.set_points_as_corners([np.array([x, y, 0.0]) for x, y in zip(xs, ys)])
            return m

        live_trace = always_redraw(trace_curve)

        # Flash neurons synchronously with trace spikes
        def upd_center(m):
            f = flash_amount(clock.get_value(), teal_sp, width=0.11)
            col = interpolate_color(ManimColor(TEAL), ManimColor("#FFFFFF"), 0.72 * f)
            m.soma.set_fill(col, opacity=0.22 + 0.65 * f)
            m.soma.set_stroke(col, width=3.4 + 2.0 * f)
        neuron_center.add_updater(upd_center)

        def upd_bgs(m):
            f = flash_amount(clock.get_value(), bg_sp, width=0.10)
            col = interpolate_color(ManimColor(NEURON_GRAY), ManimColor("#FFFFFF"), 0.55 * f)
            for sub in m:
                sub.soma.set_fill(col, opacity=0.16 + 0.45 * f)
        neurons_bg.add_updater(upd_bgs)

        self.play(FadeIn(trace_axis), FadeIn(trace_title), run_time=0.4)
        self.add(live_trace)

        t_spikes = self.t_of("called spikes") - 0.2
        if t_spikes > self.elapsed() + 0.05:
            self.play(clock.animate.set_value(t_spikes), run_time=t_spikes - self.elapsed(), rate_func=linear)
        lbl_spikes = T("spikes", size=30, color=TEAL, weight=BOLD).move_to([3.2, -1.75, 0])
        self.play(FadeIn(lbl_spikes, shift=UP * 0.1), clock.animate.set_value(self.elapsed() + 0.45), run_time=0.45)

        t_faint = self.t_of("fainter ones") - 0.2
        if t_faint > self.elapsed() + 0.05:
            self.play(clock.animate.set_value(t_faint), run_time=t_faint - self.elapsed(), rate_func=linear)
        lbl_faint = T("smaller: neighbors", size=26, color=TEXT).move_to([3.2, -2.35, 0])
        self.play(FadeIn(lbl_faint, shift=UP * 0.1), clock.animate.set_value(self.elapsed() + 0.45), run_time=0.45)

        rem = self.narration_s + TAIL - self.elapsed()
        if rem > 0.05:
            self.play(clock.animate.set_value(self.elapsed() + rem), run_time=rem, rate_func=linear)
        self.finish()

    def _sound_rings(self, t, center_pos, bg_pos):
        g = VGroup()
        # TEAL speaker emits prominent rings
        for k in range(3):
            phase = ((t * 0.85 + k / 3.0) % 1.0)
            r = 0.28 + 0.85 * phase
            arc = Arc(radius=r, start_angle=-0.95, angle=1.9, arc_center=center_pos + RIGHT * 0.25,
                      stroke_color=TEAL, stroke_width=3.2 * (1.0 - 0.5 * phase),
                      stroke_opacity=0.85 * (1.0 - phase))
            arc.layout_ok = True
            g.add(arc)
        # GRAY speakers emit faint small rings
        for i, p in enumerate(bg_pos):
            phase = ((t * 0.65 + i * 0.21) % 1.0)
            r = 0.16 + 0.42 * phase
            arc = Arc(radius=r, start_angle=-0.85, angle=1.7, arc_center=np.array([p[0], p[1], 0.0]) + RIGHT * 0.18,
                      stroke_color=NEURON_GRAY, stroke_width=1.8, stroke_opacity=0.42 * (1.0 - phase))
            arc.layout_ok = True
            g.add(arc)
        return g


# ===========================================================================
# SCENE 3: s03_hs_electrode (16.4 s, High school -- Hex hops on "when a neuron")
# ===========================================================================
class S03HsElectrode(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # starts on Grade 7, hops to High school immediately
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Zoomed-in TEAL neuron + distant GRAY neighbor
        c_pos = np.array([-3.25, -0.55, 0.0])
        soma = Circle(radius=0.88, stroke_color=TEAL, stroke_width=4.5,
                      fill_color=TEAL, fill_opacity=0.18).move_to(c_pos)
        dend_l = Line(c_pos + LEFT * 0.88, c_pos + LEFT * 1.95 + UP * 0.35, color=TEAL, stroke_width=3.4)
        dend_b = Line(c_pos + DOWN * 0.88, c_pos + DOWN * 1.65 + LEFT * 0.35, color=TEAL, stroke_width=3.4)
        dend_r = Line(c_pos + UP * 0.88, c_pos + UP * 1.55 + LEFT * 0.4, color=TEAL, stroke_width=3.4)
        neuron = VGroup(dend_l, dend_b, dend_r, soma)

        bg_n = make_neuron((-5.2, -2.05), radius=0.28, color=NEURON_GRAY, n_branches=3, seed=31, stroke=2.0, fill_op=0.14)

        tip_pos = c_pos + np.array([1.22, 0.25, 0.0])
        electrode = make_electrode(tip_pos, length=2.4, angle_deg=44, insulated=False, tip_glow=False)

        # Right-side scrolling voltage trace
        x0, x1, y_base = 0.55, 6.1, -0.35
        trace_axis = Line([x0, y_base, 0], [x1, y_base, 0], color=NEURON_GRAY, stroke_width=1.5).set_opacity(0.4)
        trace_axis.layout_ok = True
        trace_title = T("voltage trace (schematic)", size=24, color=TEXT).move_to([(x0 + x1) / 2, 1.35, 0])

        clock = ValueTracker(0.0)
        teal_sp = [1.2, 3.3, 5.4, 7.6, 9.8, 12.0, 14.2, 16.0]
        bg_sp = [2.2, 4.5, 6.7, 8.9, 11.1, 13.3, 15.3]

        def trace_curve():
            t_now = clock.get_value()
            win = 3.2
            xs = np.linspace(x0, x1, 180)
            ts = t_now - win * (1.0 - (xs - x0) / (x1 - x0))
            ys = np.full_like(xs, y_base)
            for st in teal_sp:
                ys += 1.05 * extracellular_spike(ts - st, amp=1.0, width=0.048)
            for st in bg_sp:
                ys += 0.22 * extracellular_spike(ts - st, amp=1.0, width=0.04)
            m = VMobject(stroke_color=LIGHT_TRACE, stroke_width=3.2, fill_opacity=0)
            m.set_points_as_corners([np.array([x, y, 0.0]) for x, y in zip(xs, ys)])
            return m

        live_trace = always_redraw(trace_curve)

        # Extracellular fluid voltage shading (fades with distance)
        fluid_on = ValueTracker(0.0)
        def fluid_rings():
            lvl = fluid_on.get_value()
            f = flash_amount(clock.get_value(), teal_sp, width=0.22)
            op = lvl * (0.14 + 0.34 * f)
            g = VGroup()
            if op < 0.01:
                return g
            for rad, mul in [(1.12, 1.0), (1.42, 0.62), (1.76, 0.30)]:
                c = Circle(radius=rad, stroke_width=0, fill_color=TEAL, fill_opacity=op * mul).move_to(c_pos)
                c.layout_ok = True
                g.add(c)
            return g
        fluid_layer = always_redraw(fluid_rings)

        # Closed current loops: outward at top/bottom, curving OUT through extracellular fluid, inward at right mid patch
        # Unfilled CubicBezier strokes + explicit crisp arrowheads (never set_opacity on CurvedArrow, which fills!)
        loops_on = ValueTracker(0.0)
        def _loop_arrow(pts, tip_pos_a, tip_dir, color, stroke_w, op, tip_size=0.14):
            curve = CubicBezier(pts[0], pts[1], pts[2], pts[3], fill_opacity=0)
            curve.set_stroke(color=color, width=stroke_w, opacity=op)
            curve.layout_ok = True
            d = tip_dir / np.linalg.norm(tip_dir)
            perp = np.array([-d[1], d[0], 0.0])
            tip = Polygon(
                tip_pos_a + d * (tip_size * 0.65),
                tip_pos_a - d * (tip_size * 0.55) + perp * (tip_size * 0.48),
                tip_pos_a - d * (tip_size * 0.55) - perp * (tip_size * 0.48),
                stroke_width=0, fill_color=color, fill_opacity=op,
            )
            tip.layout_ok = True
            return VGroup(curve, tip)

        def make_current_loops():
            alpha = loops_on.get_value()
            f = flash_amount(clock.get_value(), teal_sp, width=0.26)
            op = alpha * (0.55 + 0.45 * f)
            g = VGroup()
            if op < 0.02:
                return g
            # Upper loop on TEAL soma: leaves outward near top-right, arcs wide through fluid, re-enters mid-right
            up_pts = [
                c_pos + np.array([0.42, 0.78, 0.0]),
                c_pos + np.array([0.92, 1.48, 0.0]),
                c_pos + np.array([1.72, 0.92, 0.0]),
                c_pos + np.array([0.88, 0.14, 0.0]),
            ]
            # Midpoint arrow pointing clockwise (down-right / down) through the fluid
            up_mid = CubicBezier(*up_pts).point_from_proportion(0.55)
            up_tan = CubicBezier(*up_pts).point_from_proportion(0.59) - CubicBezier(*up_pts).point_from_proportion(0.51)
            g.add(_loop_arrow(up_pts, up_mid, up_tan, TEAL, 3.2, op, tip_size=0.17))
            # Inward arrow tip at active patch (right-mid)
            up_in = CubicBezier(*up_pts).point_from_proportion(0.92)
            up_in_tan = up_pts[3] - CubicBezier(*up_pts).point_from_proportion(0.84)
            d_in = up_in_tan / np.linalg.norm(up_in_tan)
            p_in = np.array([-d_in[1], d_in[0], 0.0])
            tip_up_in = Polygon(
                up_in + d_in * 0.11,
                up_in - d_in * 0.09 + p_in * 0.08,
                up_in - d_in * 0.09 - p_in * 0.08,
                stroke_width=0, fill_color=TEAL, fill_opacity=op,
            )
            tip_up_in.layout_ok = True
            g.add(tip_up_in)

            # Lower loop on TEAL soma: leaves outward near bottom-right, arcs wide through fluid, re-enters mid-right
            lo_pts = [
                c_pos + np.array([0.42, -0.78, 0.0]),
                c_pos + np.array([0.92, -1.48, 0.0]),
                c_pos + np.array([1.72, -0.92, 0.0]),
                c_pos + np.array([0.88, -0.14, 0.0]),
            ]
            lo_mid = CubicBezier(*lo_pts).point_from_proportion(0.55)
            lo_tan = CubicBezier(*lo_pts).point_from_proportion(0.59) - CubicBezier(*lo_pts).point_from_proportion(0.51)
            g.add(_loop_arrow(lo_pts, lo_mid, lo_tan, TEAL, 3.2, op, tip_size=0.17))
            lo_in = CubicBezier(*lo_pts).point_from_proportion(0.92)
            lo_in_tan = lo_pts[3] - CubicBezier(*lo_pts).point_from_proportion(0.84)
            d_lo = lo_in_tan / np.linalg.norm(lo_in_tan)
            p_lo = np.array([-d_lo[1], d_lo[0], 0.0])
            tip_lo_in = Polygon(
                lo_in + d_lo * 0.11,
                lo_in - d_lo * 0.09 + p_lo * 0.08,
                lo_in - d_lo * 0.09 - p_lo * 0.08,
                stroke_width=0, fill_color=TEAL, fill_opacity=op,
            )
            tip_lo_in.layout_ok = True
            g.add(tip_lo_in)

            # Distant GRAY neuron current loops passing by unchanged (smaller, subtle, unfilled)
            bg_c = np.array([-5.2, -2.05, 0.0])
            bg_f = flash_amount(clock.get_value(), bg_sp, width=0.28)
            bg_op = alpha * (0.42 + 0.48 * bg_f)
            bg_up = [
                bg_c + np.array([0.14, 0.25, 0.0]),
                bg_c + np.array([0.42, 0.62, 0.0]),
                bg_c + np.array([0.74, 0.34, 0.0]),
                bg_c + np.array([0.28, 0.05, 0.0]),
            ]
            bg_up_mid = CubicBezier(*bg_up).point_from_proportion(0.55)
            bg_up_tan = CubicBezier(*bg_up).point_from_proportion(0.60) - CubicBezier(*bg_up).point_from_proportion(0.50)
            g.add(_loop_arrow(bg_up, bg_up_mid, bg_up_tan, NEURON_GRAY, 2.0, bg_op, tip_size=0.10))

            bg_lo = [
                bg_c + np.array([0.14, -0.25, 0.0]),
                bg_c + np.array([0.42, -0.62, 0.0]),
                bg_c + np.array([0.74, -0.34, 0.0]),
                bg_c + np.array([0.28, -0.05, 0.0]),
            ]
            bg_lo_mid = CubicBezier(*bg_lo).point_from_proportion(0.55)
            bg_lo_tan = CubicBezier(*bg_lo).point_from_proportion(0.60) - CubicBezier(*bg_lo).point_from_proportion(0.50)
            g.add(_loop_arrow(bg_lo, bg_lo_mid, bg_lo_tan, NEURON_GRAY, 2.0, bg_op, tip_size=0.10))
            return g
        loops_layer = always_redraw(make_current_loops)

        self.add(fluid_layer, bg_n, neuron, loops_layer, electrode, trace_axis, trace_title, live_trace)

        # Hop immediately on "when a neuron"
        self.at("when a neuron")
        hop_badge(self, badge, 1)

        # Currents cross membrane
        t_cur = self.t_of("currents cross") - 0.2
        if t_cur > self.elapsed() + 0.05:
            self.play(clock.animate.set_value(t_cur), run_time=t_cur - self.elapsed(), rate_func=linear)
        lbl_cur = T("current loops", size=24, color=TEAL).move_to([-3.2, 1.38, 0])
        self.play(loops_on.animate.set_value(1.0), FadeIn(lbl_cur),
                  clock.animate.set_value(self.elapsed() + 0.5), run_time=0.5)

        # Fluid voltage shading
        t_fl = self.t_of("change the voltage") - 0.2
        if t_fl > self.elapsed() + 0.05:
            self.play(clock.animate.set_value(t_fl), run_time=t_fl - self.elapsed(), rate_func=linear)
        self.play(fluid_on.animate.set_value(1.0), clock.animate.set_value(self.elapsed() + 0.55), run_time=0.55)

        # Bare tip + insulation
        t_tip = self.t_of("bare tip") - 0.2
        if t_tip > self.elapsed() + 0.05:
            self.play(clock.animate.set_value(t_tip), run_time=t_tip - self.elapsed(), rate_func=linear)
        glow_tip = Circle(radius=0.22, stroke_color=AMBER, stroke_width=0,
                          fill_color=AMBER, fill_opacity=0.42).move_to(tip_pos)
        glow_tip.layout_ok = True
        lbl_tip = T("bare tip", size=26, color=AMBER, weight=BOLD).move_to([-0.82, -1.05, 0])
        arr_tip = Arrow(lbl_tip.get_top() + LEFT * 0.12, tip_pos + DOWN * 0.18 + RIGHT * 0.12, buff=0.06,
                        color=AMBER, stroke_width=2.6, max_tip_length_to_length_ratio=0.22)
        self.play(FadeIn(glow_tip), FadeIn(lbl_tip), Create(arr_tip),
                  clock.animate.set_value(self.elapsed() + 0.5), run_time=0.5)

        t_ins = self.t_of("insulation") - 0.2
        if t_ins > self.elapsed() + 0.05:
            self.play(clock.animate.set_value(t_ins), run_time=t_ins - self.elapsed(), rate_func=linear)
        lbl_ins = T("insulation", size=26, color=TEXT).move_to([-0.55, 1.85, 0])
        ins_target = electrode.shaft.get_center() + LEFT * 0.05
        arr_ins = Arrow(lbl_ins.get_bottom() + DOWN * 0.02, ins_target, buff=0.08,
                        color=TEXT, stroke_width=2.4, max_tip_length_to_length_ratio=0.22)
        self.play(
            electrode.shaft.animate.set_fill(INSUL_DARK, opacity=0.95).set_stroke("#9AA3B2", width=2.4),
            FadeIn(lbl_ins), Create(arr_ins),
            clock.animate.set_value(self.elapsed() + 0.55),
            run_time=0.55,
        )

        # Sensing halo around bare tip
        t_sig = self.t_of("signal comes") - 0.2
        if t_sig > self.elapsed() + 0.05:
            self.play(clock.animate.set_value(t_sig), run_time=t_sig - self.elapsed(), rate_func=linear)
        halo = Circle(radius=0.58, stroke_color=AMBER, stroke_width=2.4, stroke_opacity=0.85,
                      fill_color=AMBER, fill_opacity=0.14).move_to(tip_pos)
        halo.layout_ok = True
        self.play(FadeIn(halo, scale=0.6), clock.animate.set_value(self.elapsed() + 0.55), run_time=0.55)

        rem = self.narration_s + TAIL - self.elapsed()
        if rem > 0.05:
            self.play(clock.animate.set_value(self.elapsed() + rem), run_time=rem, rate_func=linear)
        self.finish()


# ===========================================================================
# SCENE 4: s04_hs_sorting (16.125 s, High school)
# ===========================================================================
class S04HsSorting(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Left side: larger, closer TEAL neuron + smaller, farther PURPLE neuron + AMBER electrode
        teal_pos = np.array([-4.45, -0.35, 0.0])
        purp_pos = np.array([-2.35, -1.65, 0.0])
        tip_pos = np.array([-3.35, 0.15, 0.0])

        teal_n = make_neuron(teal_pos, radius=0.52, color=TEAL, n_branches=5, seed=42, stroke=3.4, fill_op=0.22)
        purp_n = make_neuron(purp_pos, radius=0.36, color=PURPLE, n_branches=4, seed=55, stroke=3.0, fill_op=0.22)
        electrode = make_electrode(tip_pos, length=1.8, angle_deg=72, insulated=True, tip_glow=True)

        # Shared static-window raw trace (makes spike sorting visually crystal clear!)
        tx0, tx1, ty_base = -0.35, 6.05, 0.55
        t_dur = 4.0
        def tx(t_val):
            return tx0 + (t_val / t_dur) * (tx1 - tx0)

        teal_times = [0.45, 1.30, 2.25, 3.05, 3.68]   # 2.25 collides with PURPLE!
        purp_times = [0.88, 1.78, 2.28, 3.38]         # 2.28 overlaps 2.25 -> odd summed blip

        rng = np.random.default_rng(19)
        teal_amps = [1.02, 0.94, 1.00, 1.05, 0.97]
        purp_amps = [0.48, 0.54, 0.50, 0.46]

        def raw_signal(t_arr):
            y = np.zeros_like(t_arr)
            for st, a in zip(teal_times, teal_amps):
                y += 1.05 * extracellular_spike(t_arr - st, amp=a, width=0.052)
            for st, a in zip(purp_times, purp_amps):
                y += 1.05 * extracellular_spike(t_arr - st, amp=a, width=0.032)
            return y

        xs = np.linspace(tx0, tx1, 360)
        ts = np.linspace(0, t_dur, 360)
        ys = ty_base + raw_signal(ts)
        raw_curve = VMobject(stroke_color=LIGHT_TRACE, stroke_width=3.0, fill_opacity=0)
        raw_curve.set_points_as_corners([np.array([x, y, 0.0]) for x, y in zip(xs, ys)])

        raw_axis = Line([tx0, ty_base, 0], [tx1, ty_base, 0], color=NEURON_GRAY, stroke_width=1.4).set_opacity(0.4)
        raw_axis.layout_ok = True
        raw_lbl = T("shared trace (schematic)", size=24, color=TEXT).move_to([(tx0 + tx1) / 2, 1.88, 0])

        self.add(teal_n, purp_n, electrode, raw_axis, raw_lbl)
        self.play(Create(raw_curve), run_time=1.8, rate_func=linear)

        # Live playhead scanning across the shared trace, flashing neurons synchronously
        play_t = ValueTracker(0.0)
        ph = always_redraw(lambda: Line(
            [tx(play_t.get_value()), ty_base - 0.85, 0],
            [tx(play_t.get_value()), ty_base + 0.65, 0],
            color=GOLD, stroke_width=2.4, stroke_opacity=0.75,
        ))
        def _upd_teal_s04(m):
            f = flash_amount(play_t.get_value(), teal_times, width=0.14)
            col = interpolate_color(ManimColor(TEAL), ManimColor("#FFFFFF"), 0.72 * f)
            m.soma.set_fill(col, opacity=0.26 + 0.62 * f)
        def _upd_purp_s04(m):
            f = flash_amount(play_t.get_value(), purp_times, width=0.14)
            col = interpolate_color(ManimColor(PURPLE), ManimColor("#FFFFFF"), 0.72 * f)
            m.soma.set_fill(col, opacity=0.26 + 0.62 * f)
        teal_n.add_updater(_upd_teal_s04)
        purp_n.add_updater(_upd_purp_s04)
        self.add(ph)

        # Beat 1: Differences in size and position -> dashed distance markers + overlaid waveform families
        t_diff = self.t_of("differences in size") - 0.2
        if t_diff > self.elapsed() + 0.05:
            self.play(play_t.animate.set_value(1.5), run_time=t_diff - self.elapsed(), rate_func=linear)
        d1 = DashedLine(teal_pos + RIGHT * 0.45 + UP * 0.15, tip_pos + LEFT * 0.08, color=TEAL, stroke_width=2.6)
        d2 = DashedLine(purp_pos + UP * 0.35 + LEFT * 0.15, tip_pos + DOWN * 0.08, color=PURPLE, stroke_width=2.6)

        # Overlaid waveform families (5 faint traces each)
        wf_box = VGroup()
        wf_t = np.linspace(-0.14, 0.22, 60)
        teal_wf_center = np.array([1.25, -1.65, 0.0])
        purp_wf_center = np.array([4.15, -1.65, 0.0])
        for k in range(5):
            a_t = 0.90 + 0.06 * k
            pts_t = [teal_wf_center + np.array([u * 4.5, 0.72 * extracellular_spike(u, amp=a_t, width=0.052), 0]) for u in wf_t]
            mt = VMobject(stroke_color=TEAL, stroke_width=2.2, stroke_opacity=0.45 + 0.1 * k, fill_opacity=0)
            mt.set_points_as_corners(pts_t)
            wf_box.add(mt)

            a_p = 0.43 + 0.04 * k
            pts_p = [purp_wf_center + np.array([u * 4.5, 0.72 * extracellular_spike(u, amp=a_p, width=0.032), 0]) for u in wf_t]
            mp = VMobject(stroke_color=PURPLE, stroke_width=2.2, stroke_opacity=0.45 + 0.1 * k, fill_opacity=0)
            mp.set_points_as_corners(pts_p)
            wf_box.add(mp)

        lbl_wf_t = T("larger, closer", size=24, color=TEAL).move_to([1.25, -2.55, 0])
        lbl_wf_p = T("smaller, farther", size=24, color=PURPLE).move_to([4.15, -2.55, 0])
        self.play(Create(d1), Create(d2), FadeIn(wf_box), FadeIn(lbl_wf_t), FadeIn(lbl_wf_p),
                  play_t.animate.set_value(2.0), run_time=0.7)

        # Clear distance markers and waveform families BEFORE rows appear
        t_sort = self.t_of("spike sorting") - 0.2
        if t_sort > self.elapsed() + 0.05:
            self.play(play_t.animate.set_value(3.95), run_time=t_sort - self.elapsed(), rate_func=linear)
        self.remove(ph)
        self.play(FadeOut(d1), FadeOut(d2), FadeOut(wf_box), FadeOut(lbl_wf_t), FadeOut(lbl_wf_p), run_time=0.45)

        # Colored highlight segments sweeping along trace
        colored_segs = VGroup()
        for st in teal_times:
            if abs(st - 2.25) < 0.02:
                # Combined overlapping blip: left half TEAL, right half PURPLE (dual-color cue)
                mask_l = (ts >= st - 0.12) & (ts <= 2.265)
                seg_l = VMobject(stroke_color=TEAL, stroke_width=4.2, fill_opacity=0)
                seg_l.set_points_as_corners([np.array([x, y, 0.0]) for x, y in zip(xs[mask_l], ys[mask_l])])
                mask_r = (ts >= 2.26) & (ts <= 2.28 + 0.12)
                seg_r = VMobject(stroke_color=PURPLE, stroke_width=4.2, fill_opacity=0)
                seg_r.set_points_as_corners([np.array([x, y, 0.0]) for x, y in zip(xs[mask_r], ys[mask_r])])
                colored_segs.add(seg_l, seg_r)
                continue
            mask = np.abs(ts - st) < 0.12
            seg = VMobject(stroke_color=TEAL, stroke_width=4.0, fill_opacity=0)
            seg.set_points_as_corners([np.array([x, y, 0.0]) for x, y in zip(xs[mask], ys[mask])])
            colored_segs.add(seg)
        for st in purp_times:
            if abs(st - 2.28) < 0.02:
                continue  # combined blip colored dual TEAL+PURPLE above
            mask = np.abs(ts - st) < 0.09
            seg = VMobject(stroke_color=PURPLE, stroke_width=4.0, fill_opacity=0)
            seg.set_points_as_corners([np.array([x, y, 0.0]) for x, y in zip(xs[mask], ys[mask])])
            colored_segs.add(seg)

        sweep_box = Rectangle(width=0.55, height=1.85, stroke_color=GOLD, stroke_width=3.0,
                              fill_color=GOLD, fill_opacity=0.08).move_to([tx0 + 0.28, ty_base, 0])
        sweep_box.layout_ok = True
        self.add(sweep_box)
        self.play(
            sweep_box.animate.move_to([tx1 - 0.28, ty_base, 0]),
            LaggedStart(*[Create(s) for s in colored_segs], lag_ratio=0.14),
            run_time=1.35,
        )
        overlap_lbl = T("overlap", size=22, color=GOLD, weight=BOLD).move_to([tx(2.265), ty_base + 0.82, 0])
        self.play(FadeOut(sweep_box), FadeIn(overlap_lbl), run_time=0.25)

        # Unit 1 (TEAL) and Unit 2 (PURPLE) tick rows
        y_u1, y_u2 = -0.95, -1.85
        line_u1 = Line([tx0, y_u1, 0], [tx1, y_u1, 0], color=NEURON_GRAY, stroke_width=1.4).set_opacity(0.45)
        line_u2 = Line([tx0, y_u2, 0], [tx1, y_u2, 0], color=NEURON_GRAY, stroke_width=1.4).set_opacity(0.45)
        line_u1.layout_ok = True
        line_u2.layout_ok = True
        lbl_u1 = T("unit 1", size=28, color=TEAL, weight=BOLD).next_to(line_u1, LEFT, buff=0.22)
        lbl_u2 = T("unit 2", size=28, color=PURPLE, weight=BOLD).next_to(line_u2, LEFT, buff=0.22)

        ticks_u1 = VGroup(*[
            Line([tx(st), y_u1 - 0.24, 0], [tx(st), y_u1 + 0.24, 0], color=TEAL, stroke_width=4.0)
            for st in teal_times
        ])
        ticks_u2 = VGroup(*[
            Line([tx(st), y_u2 - 0.24, 0], [tx(st), y_u2 + 0.24, 0], color=PURPLE, stroke_width=4.0)
            for st in purp_times
        ])
        self.play(FadeIn(line_u1), FadeIn(lbl_u1), Create(ticks_u1), run_time=0.65)
        self.play(FadeIn(line_u2), FadeIn(lbl_u2), Create(ticks_u2), run_time=0.65)

        # "estimate" tag
        self.at("an estimate")
        est_tag = chip("estimate", color=GOLD, size=24, pad=0.14)
        est_tag.move_to([(tx0 + tx1) / 2, -2.65, 0])
        self.play(FadeIn(est_tag, shift=UP * 0.1), run_time=0.45)

        self.finish()


# ===========================================================================
# SCENE 5: s05_hs_uses (10.525 s, High school)
# ===========================================================================
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Unit 1 spike train shifted to left edge
        u_line = Line([-6.0, -0.35, 0], [-3.4, -0.35, 0], color=NEURON_GRAY, stroke_width=1.6).set_opacity(0.5)
        u_line.layout_ok = True
        u_lbl = T("unit 1", size=28, color=TEAL, weight=BOLD).move_to([-4.7, 0.35, 0])
        spike_xs = [-5.75, -5.3, -4.95, -4.4, -4.05, -3.62]
        u_ticks = VGroup(*[
            Line([x, -0.62, 0], [x, -0.08, 0], color=TEAL, stroke_width=4.0) for x in spike_xs
        ])
        self.add(u_line, u_lbl, u_ticks)

        # Connector lines fanning right (revealed as each clause appears)
        conn_origin = np.array([-3.35, -0.35, 0.0])

        # 1. Sensory biologist: rotated light bar beside a touch-probe tip
        self.at("sensory biologists")
        c1 = np.array([-1.4, -0.35, 0.0])
        lbar = Rectangle(width=0.95, height=0.16, stroke_color=GOLD, stroke_width=2.5,
                         fill_color=GOLD, fill_opacity=0.8).rotate(np.deg2rad(32)).move_to(c1 + LEFT * 0.35 + UP * 0.1)
        probe = Polygon(
            c1 + RIGHT * 0.45 + DOWN * 0.35,
            c1 + RIGHT * 0.65 + UP * 0.42,
            c1 + RIGHT * 0.78 + UP * 0.42,
            stroke_color=AMBER, stroke_width=2.4, fill_color=AMBER, fill_opacity=0.85,
        )
        t1 = T("sensory biologist", size=24, color=TEXT).move_to([c1[0], -1.35, 0])
        a1 = Line(conn_origin, c1 + LEFT * 0.85, color=TEAL, stroke_width=2.2)
        self.play(Create(a1), FadeIn(lbar, scale=0.8), FadeIn(probe, scale=0.8), FadeIn(t1), run_time=0.55)

        # 2. Physiologist: nerve-bundle cross-section with fine needle tip
        self.at("physiologists")
        c2 = np.array([1.7, -0.35, 0.0])
        bundle = Circle(radius=0.58, stroke_color=TEXT, stroke_width=2.6, fill_color=BG, fill_opacity=1.0).move_to(c2)
        fibers = VGroup(*[
            Circle(radius=0.11, stroke_color=TEAL, stroke_width=2.0, fill_color=TEAL, fill_opacity=0.28).move_to(c2 + np.array([dx, dy, 0]))
            for dx, dy in [(-0.22, 0.2), (0.18, 0.24), (-0.25, -0.18), (0.20, -0.2), (0.0, 0.0)]
        ])
        needle = Line(c2 + RIGHT * 0.92 + UP * 0.75, c2 + RIGHT * 0.18 + UP * 0.12,
                      color=AMBER, stroke_width=3.2)
        t2 = T("physiologist", size=24, color=TEXT).move_to([c2[0], -1.35, 0])
        self.play(FadeIn(bundle), FadeIn(fibers), Create(needle), FadeIn(t2), run_time=0.55)

        # 3. Pharmacologist: dropper bottle beside spike trace changing after a drop (no overlap!)
        self.at("pharmacologists")
        c3 = np.array([4.65, -0.35, 0.0])
        bottle = RoundedRectangle(corner_radius=0.12, width=0.46, height=0.68, stroke_color=PURPLE,
                                  stroke_width=2.5, fill_color=PURPLE, fill_opacity=0.35).move_to(c3 + LEFT * 0.88 + UP * 0.18)
        cap_b = Polygon(
            c3 + LEFT * 0.98 + UP * 0.52,
            c3 + LEFT * 0.78 + UP * 0.52,
            c3 + LEFT * 0.88 + UP * 0.78,
            stroke_color=PURPLE, stroke_width=2.2, fill_color=PURPLE, fill_opacity=0.80,
        )
        drop = Dot(c3 + LEFT * 0.88 + DOWN * 0.34, radius=0.075, color=PURPLE)
        # Mini spike trace cleanly to the right of the bottle
        mini_x = [4.32, 4.56, 4.82, 5.10, 5.34, 5.48, 5.61, 5.74, 5.87]
        mini_base = Line([4.22, -0.58, 0], [5.98, -0.58, 0], color=NEURON_GRAY, stroke_width=1.4).set_opacity(0.5)
        mini_base.layout_ok = True
        # Uniform tick height (all-or-none spikes; only firing rate/spacing changes after drop)
        mini_ticks = VGroup(*[
            Line([x, -0.58, 0], [x, -0.18, 0], color=TEAL, stroke_width=3.0)
            for x in mini_x
        ])
        t3 = T("pharmacologist", size=24, color=TEXT).move_to([c3[0], -1.35, 0])
        self.play(FadeIn(bottle), FadeIn(cap_b), FadeIn(drop), FadeIn(mini_base), Create(mini_ticks), FadeIn(t3), run_time=0.6)

        self.finish()


# ===========================================================================
# SCENE 6: s06_col_readout (20.1 s, College -- Hex hops on "many neurons fire")
# ===========================================================================
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # starts High school, hops to College
        tag = scope_tag("schematic")
        self.add(badge, tag)

        R = make_raster_10(left_x=-3.2, right_x=5.6, top_y=1.95, bottom_y=-1.45,
                           show_rest_box=False, show_stim_box=False)

        self.at("many neurons fire")
        hop_badge(self, badge, 2)

        # Top single trial plays across time
        lbl_rest = T("rest", size=26, color=TEXT).move_to([(R.left_x + R.x_onset) / 2, R.top_y + 0.34, 0])
        lbl_onset = T("stimulus onset", size=24, color=STIM_BLUE, weight=BOLD).move_to([R.x_onset, R.top_y + 0.34, 0])
        row0_guide = R.row_guides[0].copy().set_opacity(0.45)
        row0_ticks = VGroup(*R.rest_ticks[:4], *R.stim_ticks[:4])
        # Build row-wise slices cleanly
        r_slices, s_slices = [], []
        ri, si = 0, 0
        for i in range(10):
            rc = len(REST_SPIKES[i])
            sc = len(STIM_SPIKES[i])
            r_slices.append(R.rest_ticks[ri:ri + rc])
            s_slices.append(R.stim_ticks[si:si + sc])
            ri += rc
            si += sc

        # Top single trial plays across time
        self.play(FadeIn(row0_guide), FadeIn(lbl_rest), FadeIn(R.onset_line), FadeIn(lbl_onset), run_time=0.55)
        self.play(
            Create(r_slices[0]), Create(s_slices[0]),
            run_time=max(1.4, self.t_of("trials vary") - 0.2 - self.elapsed()),
            rate_func=linear,
        )

        # "trials vary": two more rows drop beneath with different tick positions
        self.play(
            FadeIn(R.row_guides[1]), FadeIn(r_slices[1]), FadeIn(s_slices[1]),
            run_time=0.9,
        )
        self.play(
            FadeIn(R.row_guides[2]), FadeIn(r_slices[2]), FadeIn(s_slices[2]),
            run_time=0.9,
        )

        # "raster stacks": remaining 7 rows stack cleanly
        t_rs = self.t_of("raster stacks") - 0.2
        if t_rs > self.elapsed() + 0.1:
            self.wait(t_rs - self.elapsed())
        lbl_raster = T("raster", size=28, color=TEAL, weight=BOLD).move_to([-4.95, 0.35, 0])
        lbl_row = T("one row = one trial", size=22, color=TEXT).move_to([-4.95, -0.35, 0])
        lbl_tick = T("one tick = one spike", size=22, color=TEXT).move_to([-4.95, -0.82, 0])
        self.play(
            LaggedStart(*[
                AnimationGroup(FadeIn(R.row_guides[i]), FadeIn(r_slices[i]), FadeIn(s_slices[i]))
                for i in range(3, 10)
            ], lag_ratio=0.16),
            FadeIn(lbl_raster),
            run_time=2.2,
        )
        self.play(FadeIn(lbl_row), FadeIn(lbl_tick), run_time=0.65)

        # "firing rate is spikes divided by total time"
        t_fr = self.t_of("firing rate is") - 0.2
        if t_fr > self.elapsed() + 0.1:
            self.wait(t_fr - self.elapsed())
        formula = M("firing rate = spikes ÷ total time", size=30, color=TEXT).move_to([1.2, -2.42, 0])
        self.play(Write(formula), run_time=1.1)

        self.finish()


# ===========================================================================
# SCENE 7: s07_col_predict (13.125 s, College)
# ===========================================================================
def _s07_raster_group():
    """Exact raster + static labels shared between S07ColPredict and S08Pause."""
    R = make_raster_10(left_x=-3.2, right_x=5.6, top_y=1.95, bottom_y=-1.45,
                       show_rest_box=True, show_stim_box=True)
    lbl_trials = T("10 trials", size=28, color=TEXT, weight=BOLD).move_to([-4.55, 0.25, 0])
    lbl_rest = T("2 s rest", size=28, color=TEXT, weight=BOLD).move_to([(R.left_x + R.x_onset) / 2, R.top_y + 0.36, 0])
    lbl_stim = T("1 s stimulus", size=28, color=STIM_BLUE, weight=BOLD).move_to([(R.x_onset + R.right_x) / 2, R.top_y + 0.36, 0])
    lbl_r40 = M("40 spikes", size=26, color=TEAL).move_to([(R.left_x + R.x_onset) / 2, R.bottom_y - 0.36, 0])
    lbl_s40 = M("40 spikes", size=26, color=TEAL).move_to([(R.x_onset + R.right_x) / 2, R.bottom_y - 0.36, 0])
    return R, lbl_trials, lbl_rest, lbl_stim, lbl_r40, lbl_s40


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        R, lbl_trials, lbl_rest, lbl_stim, lbl_r40, lbl_s40 = _s07_raster_group()

        self.add(badge, tag, R.row_guides, R.onset_line, R.rest_ticks, R.stim_ticks)

        # "10 trials"
        self.at("10 trials")
        self.play(FadeIn(lbl_trials, shift=RIGHT * 0.1), run_time=0.45)

        # "40 spikes" in "2 -second rest"
        self.at("40 spikes")
        rc = ValueTracker(0)
        rc_txt = always_redraw(lambda: M(f"{int(round(rc.get_value()))} spikes", size=26, color=TEAL).move_to(lbl_r40.get_center()))
        self.play(Create(R.rest_box), FadeIn(lbl_rest), run_time=0.45)
        self.add(rc_txt)
        self.play(rc.animate.set_value(40), run_time=1.0, rate_func=linear)
        self.remove(rc_txt)
        self.add(lbl_r40)

        # "1 -second stimulus" with 40 spikes
        self.at("1 second")
        sc = ValueTracker(0)
        sc_txt = always_redraw(lambda: M(f"{int(round(sc.get_value()))} spikes", size=26, color=TEAL).move_to(lbl_s40.get_center()))
        self.play(Create(R.stim_box), FadeIn(lbl_stim), run_time=0.45)
        self.add(sc_txt)
        self.play(sc.animate.set_value(40), run_time=1.0, rate_func=linear)
        self.remove(sc_txt)
        self.add(lbl_s40)

        # Question card
        self.at("was firing faster")
        q = question_card("Was firing faster during the stimulus?", y=-2.85, color=GOLD, size=30)
        self.play(FadeIn(q, shift=UP * 0.12), run_time=0.55)

        self.finish()


# ===========================================================================
# SCENE 8: s08_pause (4.5 s, PredictPause)
# ===========================================================================
class S08Pause(PredictPause):
    QUESTION = "Was firing faster during the stimulus?"
    SECONDS = 4.5
    CARD = {"y": -2.85, "color": GOLD, "size": 30}
    RING_AT = (5.8, -2.42, 0)

    def backdrop(self):
        R, lbl_trials, lbl_rest, lbl_stim, lbl_r40, lbl_s40 = _s07_raster_group()
        return VGroup(R, lbl_trials, lbl_rest, lbl_stim, lbl_r40, lbl_s40, scope_tag("schematic"))


# ===========================================================================
# SCENE 9: s09_col_rate (18.0 s, College)
# ===========================================================================
class S09ColRate(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        R, lbl_trials, lbl_rest, lbl_stim, lbl_r40, lbl_s40 = _s07_raster_group()
        self.add(badge, tag, R, lbl_trials, lbl_rest, lbl_stim, lbl_r40, lbl_s40)

        # Compress only the raster geometry upward; keep fresh labels >= 22 pt!
        R_small = make_raster_10(left_x=-1.4, right_x=4.4, top_y=2.92, bottom_y=1.42,
                               show_rest_box=True, show_stim_box=True)
        sm_trials = T("10 trials", size=22, color=TEXT, weight=BOLD).move_to([-2.32, 2.17, 0])
        sm_rest = T("2 s rest", size=22, color=TEXT, weight=BOLD).move_to([(R_small.left_x + R_small.x_onset) / 2, 3.22, 0])
        sm_stim = T("1 s stimulus", size=22, color=STIM_BLUE, weight=BOLD).move_to([(R_small.x_onset + R_small.right_x) / 2, 3.22, 0])
        sm_r40 = M("40 spikes", size=22, color=TEAL).move_to([(R_small.left_x + R_small.x_onset) / 2, 1.12, 0])
        sm_s40 = M("40 spikes", size=22, color=TEAL).move_to([(R_small.x_onset + R_small.right_x) / 2, 1.12, 0])
        raster_top = VGroup(R_small, sm_trials, sm_rest, sm_stim, sm_r40, sm_s40)

        self.play(
            ReplacementTransform(R, R_small),
            ReplacementTransform(lbl_trials, sm_trials),
            ReplacementTransform(lbl_rest, sm_rest),
            ReplacementTransform(lbl_stim, sm_stim),
            ReplacementTransform(lbl_r40, sm_r40),
            ReplacementTransform(lbl_s40, sm_s40),
            run_time=0.8,
        )

        # Axis beneath raster: spikes/s, ticks at 0, 2, 4
        ax_x0, ax_x1 = -2.2, 4.6
        ax_y0, ax_y1 = -2.55, -0.42
        def rate_y(r):
            return ax_y0 + (r / 4.2) * (ax_y1 - ax_y0)

        y_axis = Line([ax_x0, ax_y0, 0], [ax_x0, ax_y1 + 0.14, 0], color=TEXT, stroke_width=2.6)
        x_axis = Line([ax_x0, ax_y0, 0], [ax_x1, ax_y0, 0], color=TEXT, stroke_width=2.6)
        y_ticks = VGroup()
        for v in (0, 2, 4):
            y = rate_y(v)
            y_ticks.add(Line([ax_x0 - 0.12, y, 0], [ax_x0, y, 0], color=TEXT, stroke_width=2.4))
            y_ticks.add(M(str(v), size=24, color=TEXT).move_to([ax_x0 - 0.42, y, 0]))
        y_lbl = T("spikes/s", size=24, color=TEXT).move_to([ax_x0 - 0.15, ax_y1 + 0.36, 0])

        bar_w = 1.55
        bx_rest = -0.35
        bx_stim = 2.65
        h_rest = T("rest", size=28, color=TEXT, weight=BOLD).move_to([bx_rest, ax_y0 - 0.42, 0])
        h_stim = T("stimulus", size=28, color=STIM_BLUE, weight=BOLD).move_to([bx_stim, ax_y0 - 0.42, 0])

        self.play(Create(y_axis), Create(x_axis), FadeIn(y_ticks), FadeIn(y_lbl), FadeIn(h_rest), FadeIn(h_stim), run_time=0.6)

        # Live TEAL bars driven by ValueTrackers
        v_rest = ValueTracker(0.0)
        v_stim = ValueTracker(0.0)

        def mk_bar(bx, tr):
            h = max(0.01, rate_y(tr.get_value()) - ax_y0)
            r = Rectangle(width=bar_w, height=h, stroke_color=TEAL, stroke_width=2.5,
                          fill_color=TEAL, fill_opacity=0.86)
            r.move_to([bx, ax_y0 + h / 2, 0])
            return r

        bar_rest = always_redraw(lambda: mk_bar(bx_rest, v_rest))
        bar_stim = always_redraw(lambda: mk_bar(bx_stim, v_stim))
        self.add(bar_rest, bar_stim)

        # Beat 1: rest equation (cleanly above the bar chart, zero overlap with rising '4')
        self.at("10 times 2")
        eq1a = M("10 × 2 s = 20 s", size=26, color=TEXT).move_to([1.15, 0.56, 0])
        self.play(FadeIn(eq1a, shift=UP * 0.08), run_time=0.45)

        self.at("40 divided by 20")
        eq1b = M("40 ÷ 20 s = 2 spikes/s", size=26, color=TEAL).move_to([1.15, 0.56, 0])
        r_num = always_redraw(lambda: M(f"{v_rest.get_value():.1f}", size=26, color=TEAL).move_to([bx_rest, rate_y(v_rest.get_value()) + 0.28, 0]))
        self.play(swap(eq1a, eq1b, run_time=0.5))
        self.add(r_num)
        self.play(v_rest.animate.set_value(2.0), run_time=1.0, rate_func=smooth)
        self.remove(r_num)
        r_final = M("2", size=28, color=TEAL, weight=BOLD).move_to([bx_rest, rate_y(2.0) + 0.28, 0])
        self.add(r_final)

        # Beat 2: stimulus equation (cleanly swap first equation away)
        self.at("10 times 1")
        eq2a = M("10 × 1 s = 10 s", size=26, color=STIM_BLUE).move_to([1.15, 0.56, 0])
        self.play(swap(eq1b, eq2a, run_time=0.5))

        self.at("40 divided by 10")
        eq2b = M("40 ÷ 10 s = 4 spikes/s", size=26, color=TEAL).move_to([1.15, 0.56, 0])
        s_num = always_redraw(lambda: M(f"{v_stim.get_value():.1f}", size=26, color=TEAL).move_to([bx_stim, rate_y(v_stim.get_value()) + 0.28, 0]))
        self.play(swap(eq2a, eq2b, run_time=0.5))
        self.add(s_num)
        self.play(v_stim.animate.set_value(4.0), run_time=1.0, rate_func=smooth)
        self.remove(s_num)
        s_final = M("4", size=28, color=TEAL, weight=BOLD).move_to([bx_stim, rate_y(4.0) + 0.28, 0])
        self.add(s_final)

        # Beat 3: clear raster and equations, show '2× rest' bracket
        self.play(FadeOut(raster_top), FadeOut(eq2b), run_time=0.55)
        br = BraceBetweenPoints(
            [bx_stim + bar_w / 2 + 0.25, rate_y(2.0), 0],
            [bx_stim + bar_w / 2 + 0.25, rate_y(4.0), 0],
            direction=RIGHT,
            color=GOLD,
        )
        br_ref = DashedLine([bx_rest + bar_w / 2, rate_y(2.0), 0],
                            [bx_stim + bar_w / 2 + 0.22, rate_y(2.0), 0],
                            color=GOLD, stroke_width=2.2)
        br_lbl = T("2× rest", size=32, color=GOLD, weight=BOLD).next_to(br, RIGHT, buff=0.22)
        self.play(Create(br_ref), Create(br), FadeIn(br_lbl, shift=LEFT * 0.1), run_time=0.6)

        self.finish()


# ===========================================================================
# SCENE 10: s10_grad_controls (20.0 s, Graduate -- Hex hops on "what could fool")
# ===========================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # starts College, hops to Graduate
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Row 1: unit 1 (TEAL)
        y1 = 0.55
        x0, x1 = -3.0, 5.8
        row1_line = Line([x0, y1, 0], [x1, y1, 0], color=NEURON_GRAY, stroke_width=1.8).set_opacity(0.5)
        row1_line.layout_ok = True
        lbl_u1 = T("unit 1", size=28, color=TEAL, weight=BOLD).next_to(row1_line, LEFT, buff=0.28)
        teal_xs = [-2.2, -0.8, 0.7, 2.2, 3.6, 5.0]
        ticks1 = VGroup(*[
            Line([x, y1 - 0.34, 0], [x, y1 + 0.34, 0], color=TEAL, stroke_width=4.5)
            for x in teal_xs
        ])

        self.add(row1_line, lbl_u1, ticks1)

        self.at("what could fool")
        hop_badge(self, badge, 3)

        # Beat 1: PURPLE tick slips into TEAL row and turns TEAL
        t_m = self.t_of("merge two neurons") - 0.2
        if t_m > self.elapsed() + 0.05:
            self.wait(t_m - self.elapsed())
        intruder_x = 1.04  # very close to spike at 0.7
        intruder = Line([intruder_x, y1 + 1.05, 0], [intruder_x, y1 + 1.73, 0],
                        color=PURPLE, stroke_width=4.8)
        lbl_n2 = T("neighbor spike", size=24, color=PURPLE).next_to(intruder, UP, buff=0.14)
        self.play(FadeIn(intruder), FadeIn(lbl_n2), run_time=0.4)
        self.play(
            intruder.animate.move_to([intruder_x, y1, 0]).set_color(TEAL),
            FadeOut(lbl_n2),
            run_time=0.9,
        )

        # Beat 2: absolute refractory period bracket (no number)
        t_r = self.t_of("absolute refractory period") - 0.2
        if t_r > self.elapsed() + 0.05:
            self.wait(t_r - self.elapsed())
        ref_end_x = 0.7 + 0.78
        ref_zone = Rectangle(width=0.78, height=1.06, stroke_color=GOLD, stroke_width=2.0,
                             fill_color=GOLD, fill_opacity=0.16).move_to([(0.7 + ref_end_x) / 2, y1, 0])
        ref_zone.layout_ok = True
        br = BraceBetweenPoints([0.7, y1 + 0.62, 0], [ref_end_x, y1 + 0.62, 0], direction=UP, color=GOLD)
        lbl_ref = T("absolute refractory period", size=24, color=GOLD, weight=BOLD).next_to(br, UP, buff=0.14)
        self.play(FadeIn(ref_zone), Create(br), FadeIn(lbl_ref), run_time=0.65)

        # Beat 3: spikes closer than that warn of mixed cells -> RED circle + reveal PURPLE
        t_c = self.t_of("spikes closer") - 0.2
        if t_c > self.elapsed() + 0.05:
            self.wait(t_c - self.elapsed())
        warn_circle = Circle(radius=0.34, stroke_color=RED, stroke_width=4.0, fill_opacity=0).move_to([intruder_x, y1, 0])
        warn_circle.layout_ok = True
        lbl_close = T("too close", size=28, color=RED, weight=BOLD).move_to([intruder_x, y1 - 0.82, 0])
        self.play(
            Create(warn_circle),
            intruder.animate.set_color(PURPLE),
            FadeIn(lbl_close, shift=UP * 0.08),
            run_time=0.6,
        )

        # Beat 4: second clean-looking row tagged "no violations ≠ proof"
        t_g = self.t_of("empty gap helps") - 0.2
        if t_g > self.elapsed() + 0.05:
            self.wait(t_g - self.elapsed())
        y2 = -1.65
        row2_line = Line([x0, y2, 0], [x1, y2, 0], color=NEURON_GRAY, stroke_width=1.8).set_opacity(0.5)
        row2_line.layout_ok = True
        lbl_u2 = T("unit A", size=28, color=TEAL, weight=BOLD).next_to(row2_line, LEFT, buff=0.28)
        clean_xs = [-2.2, -0.7, 0.7, 2.3, 3.8, 5.1]
        ticks2 = VGroup(*[
            Line([x, y2 - 0.34, 0], [x, y2 + 0.34, 0], color=TEAL, stroke_width=4.5)
            for x in clean_xs
        ])
        ref2 = Rectangle(width=0.78, height=1.06, stroke_color=GOLD, stroke_width=2.0,
                         fill_color=GOLD, fill_opacity=0.14).move_to([(0.7 + ref_end_x) / 2, y2, 0])
        ref2.layout_ok = True
        lbl_gap = T("no violations ≠ proof", size=28, color=GOLD, weight=BOLD).move_to([1.4, -2.58, 0])
        self.play(FadeIn(row2_line), FadeIn(lbl_u2), Create(ticks2), FadeIn(ref2), FadeIn(lbl_gap), run_time=0.75)

        self.finish()


# ===========================================================================
# SCENE 11: s11_grad_limits (18.55 s, Graduate)
# ===========================================================================
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Tissue patch on the left
        teal_pos = np.array([-3.75, -0.25, 0.0])
        purp_pos = np.array([-2.15, -1.35, 0.0])
        small_act_pos = np.array([-4.95, -1.55, 0.0])
        small_quiet_pos = np.array([-1.35, 0.55, 0.0])
        tip_pos = np.array([-2.85, 0.2, 0.0])

        teal_n = make_neuron(teal_pos, radius=0.52, color=TEAL, n_branches=5, seed=42, stroke=3.4, fill_op=0.22)
        purp_n = make_neuron(purp_pos, radius=0.38, color=PURPLE, n_branches=4, seed=55, stroke=3.0, fill_op=0.22)
        small_act = make_neuron(small_act_pos, radius=0.26, color=NEURON_GRAY, n_branches=3, seed=61, stroke=2.4, fill_op=0.22)
        small_quiet = make_neuron(small_quiet_pos, radius=0.24, color=NEURON_GRAY, n_branches=3, seed=62, stroke=2.2, fill_op=0.14)
        electrode = make_electrode(tip_pos, length=1.8, angle_deg=60, insulated=True, tip_glow=True)

        tissue = VGroup(teal_n, purp_n, small_act, small_quiet, electrode)
        self.add(tissue)

        # Right-side trace showing tall TEAL, medium PURPLE, tiny ripple from small active cell
        x0, x1, y_base = 0.5, 6.0, -0.25
        trace_axis = Line([x0, y_base, 0], [x1, y_base, 0], color=NEURON_GRAY, stroke_width=1.4).set_opacity(0.4)
        trace_axis.layout_ok = True
        trace_lbl = T("electrode trace (schematic)", size=24, color=TEXT).move_to([(x0 + x1) / 2, 1.35, 0])

        clock = ValueTracker(0.0)
        t_sp = [0.7, 2.2, 3.8, 5.4, 7.0]
        p_sp = [1.4, 3.1, 4.7, 6.3]
        s_sp = [1.0, 2.6, 4.2, 5.8, 7.4]

        def mk_trace():
            t_now = clock.get_value()
            win = 3.2
            xs = np.linspace(x0, x1, 180)
            ts = t_now - win * (1.0 - (xs - x0) / (x1 - x0))
            ys = np.full_like(xs, y_base)
            for st in t_sp:
                ys += 1.0 * extracellular_spike(ts - st, amp=1.0, width=0.048)
            for st in p_sp:
                ys += 0.55 * extracellular_spike(ts - st, amp=0.9, width=0.036)
            for st in s_sp:
                ys += 0.14 * extracellular_spike(ts - st, amp=0.8, width=0.035)
            m = VMobject(stroke_color=LIGHT_TRACE, stroke_width=3.0, fill_opacity=0)
            m.set_points_as_corners([np.array([x, y, 0.0]) for x, y in zip(xs, ys)])
            return m

        live_trace = always_redraw(mk_trace)
        self.add(trace_axis, trace_lbl, live_trace)

        self.play(clock.animate.set_value(self.t_of("imaging alongside") - 0.2),
                  run_time=max(0.3, self.t_of("imaging alongside") - 0.2 - self.elapsed()), rate_func=linear)

        # Imaging scan frame sweeps once; small active cell glows, quiet stays dark
        scan_frame = Rectangle(width=4.6, height=3.2, stroke_color=STIM_BLUE, stroke_width=3.2,
                               fill_color=STIM_BLUE, fill_opacity=0.08).move_to([-3.1, -0.45, 0])
        scan_frame.layout_ok = True
        glow_ring = Circle(radius=0.42, stroke_color=GOLD, stroke_width=3.2,
                           fill_color=GOLD, fill_opacity=0.35).move_to(small_act_pos)
        glow_ring.layout_ok = True
        lbl_missed = T("active, missed by electrode", size=24, color=GOLD, weight=BOLD).move_to([-3.3, -2.55, 0])

        self.play(FadeIn(scan_frame), FadeIn(glow_ring), FadeIn(lbl_missed),
                  clock.animate.set_value(self.elapsed() + 0.7), run_time=0.7)
        t_assoc = self.t_of("firing goes with") - 0.2
        if t_assoc > self.elapsed() + 0.05:
            self.play(clock.animate.set_value(t_assoc), run_time=t_assoc - self.elapsed(), rate_func=linear)

        # Remove imaging overlay & trace; show compact right panel: 'associated'
        self.remove(live_trace)
        row_t = Line([0.6, 0.35, 0], [3.2, 0.35, 0], color=NEURON_GRAY, stroke_width=1.6).set_opacity(0.5)
        row_t.layout_ok = True
        t_ticks = VGroup(*[
            Line([x, 0.12, 0], [x, 0.58, 0], color=TEAL, stroke_width=4.0)
            for x in [0.9, 1.35, 1.9, 2.5, 2.9]
        ])
        out_chip = chip("outcome", color=TEXT, size=28, pad=0.2).move_to([4.95, 0.35, 0])
        dbl_arr = DoubleArrow([3.32, 0.35, 0], out_chip.get_left() + LEFT * 0.1, buff=0.05,
                              color=GOLD, stroke_width=3.0, max_tip_length_to_length_ratio=0.2)
        lbl_assoc = T("associated", size=28, color=GOLD, weight=BOLD).move_to([3.0, -0.55, 0])
        assoc_panel = VGroup(row_t, t_ticks, out_chip, dbl_arr, lbl_assoc)

        self.play(
            FadeOut(scan_frame), FadeOut(glow_ring), FadeOut(lbl_missed),
            FadeOut(trace_axis), FadeOut(trace_lbl),
            FadeIn(assoc_panel),
            run_time=0.6,
        )

        # "To test cause, change the neurons' activity and compare with a control"
        self.at("to test cause")
        act_chip = chip("activate / silence", color=TEAL, size=24, pad=0.18).move_to([2.05, 0.35, 0])
        out_chip2 = chip("outcome", color=TEXT, size=28, pad=0.2).move_to([5.0, 0.35, 0])
        c_arr = Arrow(act_chip.get_right() + RIGHT * 0.08, out_chip2.get_left() + LEFT * 0.08,
                      buff=0.04, color=TEXT, stroke_width=3.0, max_tip_length_to_length_ratio=0.22)
        lbl_ctrl = T("compare with control", size=28, color=GOLD, weight=BOLD).move_to([3.4, -0.65, 0])
        cause_panel = VGroup(act_chip, out_chip2, c_arr, lbl_ctrl)

        self.play(FadeOut(assoc_panel), FadeIn(cause_panel, shift=UP * 0.1), run_time=0.65)
        self.finish()


# ===========================================================================
# SCENE 12: s12_grad_enabled (10.7 s, Graduate)
# ===========================================================================
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # AMBER electrode icon at left
        el = make_electrode((-4.9, -0.55), length=1.7, angle_deg=60, insulated=True, tip_glow=True)
        self.add(el)

        # Keep the tissue electrode visibly sensing while narration introduces discoveries
        pulse_ring = Circle(radius=0.38, stroke_color=AMBER, stroke_width=3.0,
                            fill_color=AMBER, fill_opacity=0.24).move_to((-4.9, -0.55, 0))
        pulse_ring.layout_ok = True
        self.add(pulse_ring)

        # 1. Orientation-tuned visual cells
        t_or = self.t_of("orientation") - 0.2
        if t_or > self.elapsed() + 0.05:
            self.play(pulse_ring.animate.scale(2.1).set_opacity(0.06),
                      run_time=(t_or - self.elapsed()) * 0.5, rate_func=linear)
            pulse_ring.scale(1 / 2.1).set_opacity(0.24)
            self.play(pulse_ring.animate.scale(2.1).set_opacity(0.06),
                      run_time=(t_or - self.elapsed()), rate_func=linear)
            pulse_ring.scale(1 / 2.1).set_opacity(0.24)
        c1 = np.array([-1.75, -0.15, 0.0])
        arc1 = Arc(radius=0.72, start_angle=0, angle=PI, arc_center=c1 + DOWN * 0.25,
                   stroke_color=NEURON_GRAY, stroke_width=2.6)
        bar1 = Rectangle(width=0.95, height=0.16, stroke_color=GOLD, stroke_width=2.0,
                         fill_color=GOLD, fill_opacity=0.9).rotate(np.deg2rad(35)).move_to(c1 + UP * 0.05)
        lbl1 = T("orientation-tuned cells", size=22, color=TEXT).move_to([c1[0], -1.35, 0])
        self.play(FadeIn(arc1), FadeIn(bar1), FadeIn(lbl1), run_time=0.45)
        self.play(Rotate(bar1, angle=np.deg2rad(-55), about_point=c1 + UP * 0.05),
                  run_time=max(0.8, self.t_of("spatial place") - 0.2 - self.elapsed()))

        # 2. Spatial place cells
        c2 = np.array([1.6, -0.15, 0.0])
        arena = Square(side_length=1.45, stroke_color=TEXT, stroke_width=2.4, fill_opacity=0.0).move_to(c2)
        path_pts = [
            c2 + np.array([-0.52, -0.45, 0]),
            c2 + np.array([-0.22, -0.12, 0]),
            c2 + np.array([0.22, 0.28, 0]),
            c2 + np.array([0.48, 0.12, 0]),
            c2 + np.array([0.12, 0.45, 0]),
        ]
        path = VMobject(stroke_color=NEURON_GRAY, stroke_width=2.2, fill_opacity=0)
        path.set_points_smoothly(path_pts)
        field_dots = VGroup(*[
            Dot(c2 + np.array([dx, dy, 0]), radius=0.08, color=TEAL)
            for dx, dy in [(0.16, 0.22), (0.28, 0.30), (0.35, 0.15), (0.20, 0.38), (0.42, 0.26)]
        ])
        lbl2 = T("place cells", size=22, color=TEXT).move_to([c2[0], -1.35, 0])
        self.play(FadeIn(arena), FadeIn(lbl2), Create(path), LaggedStart(*[FadeIn(d) for d in field_dots], lag_ratio=0.18),
                  run_time=max(0.8, self.t_of("reward") - 0.2 - self.elapsed()))

        # 3. Reward-predicting dopamine signals
        c3 = np.array([4.8, -0.15, 0.0])
        cue_box = chip("cue", color=GOLD, size=24, pad=0.14).move_to(c3 + LEFT * 0.55 + UP * 0.15)
        burst_base = Line([4.85, -0.35, 0], [5.85, -0.35, 0], color=NEURON_GRAY, stroke_width=1.4).set_opacity(0.5)
        burst_base.layout_ok = True
        burst_ticks = VGroup(*[
            Line([x, -0.35, 0], [x, 0.25, 0], color=TEAL, stroke_width=3.6)
            for x in [4.95, 5.10, 5.24, 5.38, 5.52, 5.68]
        ])
        lbl3 = T("dopamine signals", size=22, color=TEXT).move_to([c3[0], -1.35, 0])
        self.play(FadeIn(cue_box), FadeIn(burst_base), FadeIn(lbl3),
                  LaggedStart(*[Create(t) for t in burst_ticks], lag_ratio=0.14),
                  run_time=1.0)
        self.play(Rotate(bar1, angle=np.deg2rad(25), about_point=c1 + UP * 0.05),
                  run_time=max(0.4, self.narration_s + TAIL - self.elapsed()))

        self.finish()


# ===========================================================================
# SCENE 13: s13_close (6.3 s, Graduate -- full HopLadder)
# ===========================================================================
class S13Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        lad = HopLadder(
            [{"level": lvl} for lvl in LEVEL_NAMES],
            here=3,
            x=-5.65,
            y_bottom=-2.75,
            spacing=1.38,
            text_w=6.0,
            hex_h=0.68,
            level_size=24,
            title_size=26,
        )

        # Right side: hook's TEAL neuron + AMBER electrode + estimated unit row
        n_pos = np.array([3.65, 0.35, 0.0])
        neuron = make_neuron(n_pos, radius=0.52, color=TEAL, n_branches=5, seed=42, stroke=3.4, fill_op=0.22)
        electrode = make_electrode(n_pos + np.array([0.65, 0.22, 0.0]), length=1.8, angle_deg=50, insulated=True, tip_glow=True)
        u_line = Line([2.25, -1.65, 0], [5.45, -1.65, 0], color=NEURON_GRAY, stroke_width=1.6).set_opacity(0.5)
        u_line.layout_ok = True
        u_ticks = VGroup(*[
            Line([x, -1.92, 0], [x, -1.38, 0], color=TEAL, stroke_width=4.0)
            for x in [2.5, 3.05, 3.62, 4.18, 4.78, 5.22]
        ])
        u_lbl = T("estimated unit", size=24, color=TEAL, weight=BOLD).move_to([3.85, -2.35, 0])

        self.add(badge, neuron, electrode, u_line, u_ticks, u_lbl)
        # Grow corner badge smoothly into full HopLadder
        self.play(ReplacementTransform(badge, lad), run_time=0.55)

        # Fill four rungs on exact TASK.md single-word cues
        self.at("single")
        self.play(FadeIn(lad.fill(0, RUNG_TITLES[0]), shift=RIGHT * 0.1), run_time=0.45)

        self.at("recording")
        self.play(FadeIn(lad.fill(1, RUNG_TITLES[1]), shift=RIGHT * 0.1), run_time=0.45)

        self.at("just")
        self.play(FadeIn(lad.fill(2, RUNG_TITLES[2]), shift=RIGHT * 0.1), run_time=0.45)

        self.at("cell")
        self.play(FadeIn(lad.fill(3, RUNG_TITLES[3]), shift=RIGHT * 0.1), run_time=0.45)

        self.finish()


# ===========================================================================
# SCENE 14: s14_end (3.5 s, standard EndCard)
# ===========================================================================
class S14End(EndCard):
    LINE = "Single-unit recording listens from just outside a cell\nand sorts out when one neuron fires."
