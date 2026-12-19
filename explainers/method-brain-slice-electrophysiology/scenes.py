"""Brain Slice Electrophysiology, From Test Bench to Controls.

COLOUR MAP (one colour per concept for the whole film, clearly distinct):
  SLATE_WHITE  #CBD5E1   living brain slice tissue (schematic cross-section)
  BATH_BLUE    #58C4DD   flowing oxygenated salt water bath (BLUE)
  TEAL         #3FB8C0   electrical pulses and baseline field EPSP trace
  ORANGE       #FF8C42   later test trace (after burst, stronger slope)
  PURPLE       #A678DE   control pathway (second pathway, no burst)
  AMBER        #F5B841   transmitter molecules only (round dots)
  MAGENTA      #E662C8   positive ions ('+' dots flowing inward through gates)
  GREEN        #83C167   bath drug (droplet entering bath)
  RED          #FC6255   warning / failure traces (drift, more fibers)
  GREY         #8B93A1   inactive or cut fibers, axes, muted structure
  GOLD         #D4A843   level badge current rung & level name, key highlights
  TEXT         #E8EAF0   receiving cell outlines, electrodes, labels

CARRIED WORLD:
  A schematic living brain slice sitting flat in a shallow dish of gently flowing
  BLUE oxygenated salt water, with incoming nerve fibers entering from the left,
  synapsing onto receiving cells, and a paired extracellular voltage trace at right.
  Every scene carries, zooms, or pulls back from this same slice-and-bath setup.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
  s00_g7_hook       TEAL pulses travel down incoming GRAY branching fibers to deep
                    junctions while a probe hovers far above; '?' chip appears.
  s02_g7_bench      A thin slice separates and lays flat in flowing BLUE streamlines;
                    oxygen dots diffuse into the tissue (exponential penetration);
                    TEAL pathway lights up; probes lower; a GREEN drop enters bath.
  s03_hs_stimulate  Hex hops 0->1. Zoom on one TEAL bundle; stimulating electrode
                    fires recruited fibers together (neighbors stay GRAY); AMBER
                    transmitter dots cross the synaptic gaps onto receiving cells.
  s04_hs_field      AMBER dots dock on schematic gates; gates swing open; MAGENTA
                    '+' ions stream inward; live dual-exponential fEPSP trace draws
                    in TEAL timed with the inward current.
  s05_hs_uses       Living slice pulses at left while three small icons animate one
                    per clause: GREEN dropper vial, jagged TEAL spike monitor, and
                    paired fiber + evoked TEAL trace.
  s06_col_slope     Hex hops 1->2. Live TEAL fEPSP draws with early-slope tangent;
                    fast burst of TEAL pulses flashes; live ORANGE fEPSP draws over
                    it with a 1.5x steeper tangent (same dual-exponential model).
  s07_col_predict   Exact 1 ms horizontal brackets draw on TEAL (0.4 mV drop) and
                    ORANGE (0.6 mV drop) curves computed to match those drops
                    exactly; question card appears below.
  s09_col_answer    Slope segments pulse; arithmetic builds step by step
                    (0.6 ÷ 0.4 = 1.5 -> 150% of baseline -> +50% rise).
  s10_grad_controls Hex hops 2->3. Alternating TEAL & PURPLE test pulses; burst on
                    TEAL only; live slope-over-time graph (steady PURPLE + dashed
                    RED drift); zoomed fiber-blip trace (steady TEAL vs dashed RED
                    larger blip with extra fibers flashing RED).
  s11_grad_limits   Cut stubs fade outward around the dish; zoom on 5 receiving
                    cells with varied MAGENTA ion inflow while one field electrode
                    shows the combined TEAL dip; glass pipette records one cell.
  s12_grad_enabled  Slice pulses at left while three small icons animate one per
                    clause: opening gate + MAGENTA ions, stepped-down weakening
                    trace, cut dendrite with new protein dots near a junction.
  s13_close         Corner badge expands into the full HopLadder at left (here=3)
                    filling each rung on cue while the living slice glows at right.
"""

from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# Concept colours (overriding/extending bp_style defaults)
SLATE_WHITE = "#CBD5E1"
BATH_BLUE = BLUE        # #58C4DD
AMBER = "#F5B841"
MAGENTA = "#E662C8"
ORANGE = "#FF8C42"
PURPLE = "#A678DE"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ---------------------------------------------------------------------------
# Electrophysiology model (computed, never hand-sketched)
# ---------------------------------------------------------------------------
def _fepsp_raw(dt, tau_r=0.80, tau_d=2.60):
    dt = np.asarray(dt, dtype=float)
    return np.where(dt > 0, np.exp(-dt / tau_d) - np.exp(-dt / tau_r), 0.0)


def _fepsp_peak(tau_r=0.80, tau_d=2.60):
    tp = (tau_r * tau_d / (tau_d - tau_r)) * np.log(tau_d / tau_r)
    return float(np.exp(-tp / tau_d) - np.exp(-tp / tau_r))


def _fepsp_scale_for_drop(t_a, t_b, drop, t0=1.2, tau_r=0.80, tau_d=2.60):
    """Return peak amplitude so that V(t_a) - V(t_b) == drop (mV)."""
    pk = _fepsp_peak(tau_r, tau_d)
    va = -_fepsp_raw(t_a - t0, tau_r, tau_d) / pk
    vb = -_fepsp_raw(t_b - t0, tau_r, tau_d) / pk
    return float(drop / (va - vb))


# Calibrated so over [SLOPE_T0, SLOPE_T1] (exact 1.0 ms window):
#   baseline (TEAL) drops EXACTLY 0.40 mV
#   1 hr later (ORANGE) drops EXACTLY 0.60 mV (+50% slope rise)
FEPSP_T0 = 1.2
FEPSP_TAU_R = 0.80
FEPSP_TAU_D = 2.60
SLOPE_T0 = 1.45
SLOPE_T1 = 2.45
AMP_BASE = _fepsp_scale_for_drop(SLOPE_T0, SLOPE_T1, 0.40, FEPSP_T0, FEPSP_TAU_R, FEPSP_TAU_D)
AMP_LTP = _fepsp_scale_for_drop(SLOPE_T0, SLOPE_T1, 0.60, FEPSP_T0, FEPSP_TAU_R, FEPSP_TAU_D)


def fepsp_base(t):
    pk = _fepsp_peak(FEPSP_TAU_R, FEPSP_TAU_D)
    return float(-AMP_BASE * _fepsp_raw(t - FEPSP_T0, FEPSP_TAU_R, FEPSP_TAU_D) / pk)


def fepsp_ltp(t):
    pk = _fepsp_peak(FEPSP_TAU_R, FEPSP_TAU_D)
    return float(-AMP_LTP * _fepsp_raw(t - FEPSP_T0, FEPSP_TAU_R, FEPSP_TAU_D) / pk)


def fiber_and_fepsp(t, volley_amp=0.22, epsp_amp=None):
    """Fiber volley blip (t ~ 0.65 ms) visibly separate from later fEPSP (t0 = 1.55 ms)."""
    if epsp_amp is None:
        epsp_amp = AMP_BASE * 0.9
    fv = -volley_amp * np.exp(-0.5 * ((t - 0.65) / 0.085) ** 2)
    pk = _fepsp_peak(FEPSP_TAU_R, FEPSP_TAU_D)
    ep = -epsp_amp * _fepsp_raw(t - 1.55, FEPSP_TAU_R, FEPSP_TAU_D) / pk
    return float(fv + ep)


# ---------------------------------------------------------------------------
# Mini Level Badge (identical size & position in every spoken ladder scene)
# Fits inside x: -6.3..-3.6, y: 1.7..3.5
# ---------------------------------------------------------------------------
def level_badge(level_index):
    """Mini hop ladder + GOLD level name inside x -6.3..-3.6, y 1.7..3.5."""
    x = -5.85
    half = 0.24
    y_bot = 1.92
    spacing = 0.42
    n = 4
    top = y_bot + (n - 1) * spacing

    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, top + 0.28, 0],
             color=TEXT, stroke_width=3)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=4)
        for i in range(n)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    def rung_y(i):
        return y_bot + i * spacing

    gold = Line([x - half * 0.85, rung_y(level_index), 0],
                [x + half * 0.85, rung_y(level_index), 0],
                color=GOLD, stroke_width=5)
    gold.set_cap_style(CapStyleType.ROUND)

    hx = hex_mascot(0.42)
    hx.move_to([x, rung_y(level_index) + hx.height / 2 + 0.03, 0])

    label = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    label.move_to([-5.42 + label.width / 2, (y_bot + top) / 2, 0])

    if label.get_right()[0] > -3.62:
        label.scale_to_fit_width(-3.62 - label.get_left()[0])

    g = VGroup(rails, rungs, gold, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = label
    g.rung_y = rung_y
    g.x_center = x
    g.level_index = level_index
    for obj in (gold, hx, label):
        obj.layout_ok = True
    return g


def hop_badge(scene, badge, new_index, run_time=0.6):
    """Hop Hex up one rung, move GOLD bar, cleanly swap level name (zero overlap)."""
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_index], size=30, color=GOLD, weight=BOLD)
    new_label.move_to([-5.42 + new_label.width / 2, old_label.get_center()[1], 0])
    if new_label.get_right()[0] > -3.62:
        new_label.scale_to_fit_width(-3.62 - new_label.get_left()[0])
    new_label.layout_ok = True

    target_y = badge.rung_y(new_index)
    target_hex = np.array([badge.x_center, target_y + badge.hex.height / 2 + 0.03, 0])

    # Phase 1: hop arc + move gold + fade out old label completely
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to([badge.x_center, target_y, 0]),
        FadeOut(old_label),
        run_time=run_time * 0.65,
        rate_func=smooth,
    )
    scene.remove(old_label)
    if old_label in badge.submobjects:
        badge.remove(old_label)
    # Phase 2: fade in new label cleanly, update reference
    scene.play(FadeIn(new_label), run_time=run_time * 0.35)
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = new_index
    scene.play(
        badge.animate.scale(1.12),
        rate_func=there_and_back,
        run_time=0.22,
    )


# ---------------------------------------------------------------------------
# Reusable schematic drawing helpers
# ---------------------------------------------------------------------------
def make_flowing_bath(center=(-2.6, -0.35, 0), width=5.6, height=3.1,
                      speed=1.35, n_lines=6, slice_box=None, seed=7):
    """Shallow dish of gently flowing BLUE salt water with moving streamlines.
    Streamlines flow around slice_box (if given) rather than through it."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    dish = RoundedRectangle(
        corner_radius=0.28, width=width, height=height,
        stroke_color=BATH_BLUE, stroke_width=3.5,
        fill_color=BATH_BLUE, fill_opacity=0.16,
    ).move_to(c)

    left = c[0] - width / 2 + 0.24
    right = c[0] + width / 2 - 0.24
    ys = np.linspace(c[1] - height / 2 + 0.28, c[1] + height / 2 - 0.28, n_lines)

    streams = VGroup()
    for y in ys:
        if slice_box is not None:
            sx0, sx1, sy0, sy1 = slice_box
            if sy0 + 0.12 < y < sy1 - 0.12:
                for seg_l, seg_r in ((left, sx0 - 0.12), (sx1 + 0.12, right)):
                    if seg_r - seg_l < 0.35:
                        continue
                    ln = Line([seg_l, y, 0], [seg_l + 0.42, y, 0],
                              color=BATH_BLUE, stroke_width=4.5, stroke_opacity=0.68)
                    ln.set_cap_style(CapStyleType.ROUND)
                    ln._phase = float(rng.uniform(0, 1))
                    ln._sl, ln._sr, ln._y, ln._spd = seg_l, seg_r, y, speed * float(rng.uniform(0.88, 1.15))

                    def u_seg(m, dt):
                        m._phase = (m._phase + dt * m._spd * 0.68) % 1.0
                        span = max(0.05, (m._sr - m._sl) - 0.42)
                        x0 = m._sl + m._phase * span
                        m.put_start_and_end_on([x0, m._y, 0], [x0 + 0.42, m._y, 0])
                    ln.add_updater(u_seg)
                    streams.add(ln)
                continue
        for k in range(2):
            dash_len = min(0.85, (right - left) * 0.24)
            ln = Line([left, y, 0], [left + dash_len, y, 0],
                      color=BATH_BLUE, stroke_width=4.5, stroke_opacity=0.68)
            ln.set_cap_style(CapStyleType.ROUND)
            ln._phase = (float(rng.uniform(0, 1)) + 0.5 * k) % 1.0
            ln._sl, ln._sr, ln._y = left, right, y
            ln._dl = dash_len
            ln._spd = speed * float(rng.uniform(0.88, 1.15))

            def u_full(m, dt):
                m._phase = (m._phase + dt * m._spd * 0.34) % 1.0
                span = max(0.05, (m._sr - m._sl) - m._dl)
                x0 = m._sl + m._phase * span
                m.put_start_and_end_on([x0, m._y, 0], [x0 + m._dl, m._y, 0])
            ln.add_updater(u_full)
            streams.add(ln)

    g = VGroup(dish, streams)
    g.dish = dish
    g.streams = streams
    return g


def make_mini_slice_panel(center=(-3.3, -0.55, 0), width=4.6, height=2.9,
                          show_purple=False, pulse_teal=True, pulse_purple=False,
                          seed=11):
    """Carried schematic living slice sitting in its flowing BLUE bath."""
    c = np.array(center, dtype=float)
    sw, sh = width * 0.72, height * 0.66
    sbox = (c[0] - sw / 2, c[0] + sw / 2, c[1] - sh / 2, c[1] + sh / 2)
    bath = make_flowing_bath(center=c, width=width, height=height, slice_box=sbox, seed=seed)

    slice_body = RoundedRectangle(
        corner_radius=0.35, width=sw, height=sh,
        stroke_color=SLATE_WHITE, stroke_width=3.5,
        fill_color=SLATE_WHITE, fill_opacity=0.22,
    ).move_to(c)

    stubs = VGroup()
    for s in (-1, 1):
        for dy in (-0.42, 0.0, 0.42):
            sx = c[0] + s * sw / 2
            stubs.add(Line([sx, c[1] + dy, 0], [sx - s * 0.18, c[1] + dy + 0.06, 0],
                           color=GREY, stroke_width=3))

    x_l = c[0] - sw / 2 + 0.35
    x_r = c[0] + sw / 2 - 0.50
    y_t = c[1] + (0.28 if show_purple else 0.08)
    teal_path = CubicBezier(
        [x_l, y_t - 0.12, 0], [c[0] - 0.4, y_t + 0.25, 0],
        [c[0] + 0.3, y_t + 0.15, 0], [x_r, y_t, 0],
        color=TEAL, stroke_width=5,
    )
    pad_l = Dot([x_l, y_t - 0.12, 0], radius=0.09, color=TEAL)
    cell_t = Circle(radius=0.15, color=TEXT, stroke_width=3, fill_color=BG, fill_opacity=0.88).move_to([x_r + 0.12, y_t, 0])

    extra = VGroup()
    pulses = VGroup()

    if pulse_teal:
        p = Dot(radius=0.11, color=TEAL)
        p._t = 0.0
        p._path = teal_path

        def u_teal(m, dt):
            m._t = (m._t + dt * 0.72) % 1.0
            m.move_to(m._path.point_from_proportion(m._t))
        p.add_updater(u_teal)
        pulses.add(p)

    purple_path = None
    if show_purple:
        y_p = c[1] - 0.34
        purple_path = CubicBezier(
            [x_l, y_p + 0.05, 0], [c[0] - 0.35, y_p - 0.22, 0],
            [c[0] + 0.35, y_p - 0.10, 0], [x_r, y_t - 0.08, 0],
            color=PURPLE, stroke_width=5,
        )
        pad_p = Dot([x_l, y_p + 0.05, 0], radius=0.09, color=PURPLE)
        extra.add(purple_path, pad_p)
        if pulse_purple:
            pp = Dot(radius=0.11, color=PURPLE)
            pp._t = 0.5
            pp._path = purple_path

            def u_purp(m, dt):
                m._t = (m._t + dt * 0.72) % 1.0
                m.move_to(m._path.point_from_proportion(m._t))
            pp.add_updater(u_purp)
            pulses.add(pp)

    stim_e = Line([x_l - 0.10, c[1] + sh / 2 + 0.38, 0], [x_l + 0.02, y_t - 0.04, 0],
                  color=TEXT, stroke_width=3.5)
    rec_e = Line([x_r + 0.06, c[1] + sh / 2 + 0.38, 0], [x_r - 0.08, y_t + 0.18, 0],
                 color=TEAL, stroke_width=3.5)

    g = VGroup(bath, slice_body, stubs, teal_path, extra, pad_l, cell_t, stim_e, rec_e, pulses)
    g.bath = bath
    g.slice_body = slice_body
    g.teal_path = teal_path
    g.purple_path = purple_path
    g.stim_e = stim_e
    g.rec_e = rec_e
    g.cell = cell_t
    g.stubs = stubs
    g.pulses = pulses
    return g


def make_electrode(tip, angle_deg=65, length=1.5, color=TEXT, shaft_w=0.13):
    """Clean schematic glass/metal electrode tapering to `tip`."""
    ang = np.deg2rad(angle_deg)
    d = np.array([np.cos(ang), np.sin(ang), 0])
    n = np.array([-np.sin(ang), np.cos(ang), 0])
    tip = np.array(tip, dtype=float)
    base = tip + d * length
    return Polygon(
        tip,
        base + n * shaft_w,
        base - n * shaft_w,
        color=color, stroke_width=2.5,
        fill_color=color, fill_opacity=0.28,
    )


def make_pulse_dot(path, delay=0.0, speed=0.85, color=TEAL, radius=0.11):
    """Returns a dot that travels along `path` continuously with offset `delay`."""
    d = Dot(radius=radius, color=color)
    d.move_to(path.point_from_proportion(0.0))
    d._t = -delay
    d._spd = speed
    d._path = path

    def u(m, dt):
        m._t += dt * m._spd
        if 0.0 <= m._t <= 1.0:
            m.set_opacity(1.0)
            m.move_to(m._path.point_from_proportion(m._t))
        else:
            m.set_opacity(0.0)
            if m._t > 1.25:
                m._t = -delay
    d.add_updater(u)
    return d


def slope_tangent(plot, fn, x_a, x_b, color, width=5):
    """Line segment extending slightly past (x_a, fn(x_a)) -> (x_b, fn(x_b))."""
    p_a = plot.pt(x_a, fn(x_a))
    p_b = plot.pt(x_b, fn(x_b))
    d = p_b - p_a
    return Line(p_a - 0.12 * d, p_b + 0.18 * d, color=color, stroke_width=width)


# ---------------------------------------------------------------------------
# S00: Hook (Grade 7 — NO level badge per TASK.md ladder rule)
# ---------------------------------------------------------------------------
class S00G7Hook(SpokenScene):
    def construct(self):
        layers = VGroup()
        layer_specs = [
            (2.05, 0.95, 0.10),
            (1.00, 1.15, 0.14),
            (-0.25, 1.35, 0.18),
            (-1.60, 1.35, 0.12),
        ]
        for y, h, op in layer_specs:
            rect = RoundedRectangle(
                corner_radius=0.18, width=10.8, height=h,
                stroke_color=SLATE_WHITE, stroke_width=1.5, stroke_opacity=0.35,
                fill_color=SLATE_WHITE, fill_opacity=op,
            ).move_to([0, y, 0])
            layers.add(rect)
        tissue_tag = T("neural tissue (schematic)", size=24, color=GREY).move_to([3.55, 2.88, 0])

        fibers = VGroup()
        junctions = VGroup()
        fiber_paths = [
            [[-4.8, 1.4, 0], [-2.8, 0.5, 0], [-1.3, -0.5, 0], [-0.4, -1.0, 0]],
            [[-4.6, 0.1, 0], [-2.5, -0.2, 0], [-1.0, -0.9, 0], [0.2, -1.45, 0]],
            [[4.8, 0.9, 0], [2.8, 0.15, 0], [1.4, -0.6, 0], [0.65, -1.15, 0]],
            [[-3.6, -1.6, 0], [-2.0, -1.2, 0], [-0.7, -1.35, 0], [0.05, -1.75, 0]],
            [[3.9, -1.5, 0], [2.3, -1.0, 0], [1.2, -1.25, 0], [0.45, -1.6, 0]],
        ]
        for pts in fiber_paths:
            cb = CubicBezier(*pts, color=GREY, stroke_width=4.5)
            fibers.add(cb)
            end = np.array(pts[-1])
            j = Circle(radius=0.12, color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.92).move_to(end)
            junctions.add(j)

        for p0, p1 in (
            ([-2.8, 0.5, 0], [-2.2, 1.4, 0]),
            ([2.8, 0.15, 0], [3.5, 1.3, 0]),
            ([-2.0, -1.2, 0], [-2.5, -2.0, 0]),
            ([2.3, -1.0, 0], [2.9, -2.0, 0]),
        ):
            fibers.add(Line(p0, p1, color=GREY, stroke_width=2.5, stroke_opacity=0.55))

        pulses = VGroup()
        for i in range(5):
            p = Dot(radius=0.12, color=TEAL)
            p._t = (i * 0.22) % 1.0
            p._path = fibers[i]

            def u(m, dt):
                m._t = (m._t + dt * 0.58) % 1.0
                m.move_to(m._path.point_from_proportion(min(0.95, m._t)))
            p.add_updater(u)
            pulses.add(p)

        # Probe hovering near tissue surface, completely inside frame (y < 3.45)
        probe = make_electrode([0.1, 2.38, 0], angle_deg=78, length=0.95, color=TEXT, shaft_w=0.12)
        probe_label = T("probe", size=28, color=TEXT).next_to(probe, LEFT, buff=0.22)

        self.add(layers, fibers, junctions, pulses, tissue_tag)
        self.wait(0.2)

        self.at("tiny junctions")
        j_ring = DashedVMobject(
            Circle(radius=0.92, color=TEAL, stroke_width=3.5).move_to([0.15, -1.35, 0]),
            num_dashes=18,
        )
        j_label = T("deep junctions", size=28, color=TEXT).next_to(j_ring, DOWN, buff=0.22)
        self.play(Create(j_ring), FadeIn(j_label), run_time=0.6)

        self.at("hard to reach")
        self.play(FadeIn(probe, shift=DOWN * 0.22), FadeIn(probe_label), run_time=0.5)
        gap_line = DashedLine([0.1, 2.30, 0], [0.1, -0.35, 0], color=GREY, stroke_width=3)
        self.play(Create(gap_line), run_time=0.45)

        self.at("How can scientists listen in")
        # Clear spot below tissue right side, completely clear of fibers & outlines
        q_chip = chip("?", GOLD, size=44, pad=0.28, fill_opacity=0.28).move_to([3.85, -2.75, 0])
        self.play(FadeIn(q_chip, scale=0.8), run_time=0.45)

        self.finish()


# ---------------------------------------------------------------------------
# S01: Title Card (standard)
# ---------------------------------------------------------------------------
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Brain Slice Electrophysiology, From Test Bench to Controls"


# ---------------------------------------------------------------------------
# S02: Grade 7 Bench
# ---------------------------------------------------------------------------
class S02G7Bench(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge)

        cx, cy = 0.25, -0.25
        tissue_block = RoundedRectangle(
            corner_radius=0.25, width=5.0, height=3.3,
            stroke_color=SLATE_WHITE, stroke_width=2.5,
            fill_color=SLATE_WHITE, fill_opacity=0.22,
        ).move_to([cx, cy, 0])

        slice_rect = RoundedRectangle(
            corner_radius=0.28, width=4.6, height=1.15,
            stroke_color=SLATE_WHITE, stroke_width=3.5,
            fill_color=SLATE_WHITE, fill_opacity=0.30,
        ).move_to([cx, cy, 0])

        sw, sh = 4.6, 1.85
        sbox = (cx - sw / 2, cx + sw / 2, cy - sh / 2, cy + sh / 2)
        bath = make_flowing_bath(center=(cx, cy, 0), width=6.7, height=3.5, slice_box=sbox, seed=3)
        bath_label = T("oxygenated salt water", size=28, color=BATH_BLUE).move_to([cx, -2.42, 0])

        self.add(tissue_block, slice_rect)
        self.at("brain slice electrophysiology")
        title_chip = T("brain slice electrophysiology", size=34, color=TEXT, weight=BOLD).move_to([0.9, 2.65, 0])
        self.play(
            FadeOut(tissue_block),
            FadeIn(bath),
            slice_rect.animate.stretch_to_fit_width(sw).stretch_to_fit_height(sh).move_to([cx, cy, 0]),
            FadeIn(title_chip, shift=DOWN * 0.12),
            FadeIn(bath_label),
            run_time=1.0,
        )

        x_l, x_r = cx - 1.75, cx + 1.80
        y_c = cy
        teal_path = CubicBezier(
            [x_l, y_c - 0.18, 0], [cx - 0.45, y_c + 0.42, 0],
            [cx + 0.75, y_c + 0.30, 0], [x_r, y_c + 0.05, 0],
            color=TEAL, stroke_width=6,
        )
        pads = VGroup(
            Dot([x_l, y_c - 0.18, 0], radius=0.14, color=TEAL),
            Circle(radius=0.20, color=TEXT, stroke_width=3, fill_color=BG, fill_opacity=0.88).move_to([x_r + 0.18, y_c + 0.05, 0]),
        )
        stubs = VGroup()
        for s in (-1, 1):
            for dy in (-0.52, 0.0, 0.52):
                sx = cx + s * sw / 2
                stubs.add(Line([sx, y_c + dy, 0], [sx - s * 0.28, y_c + dy + 0.09, 0],
                               color=GREY, stroke_width=3))

        pulse_dot = make_pulse_dot(teal_path, delay=0.05, speed=0.85, color=TEAL, radius=0.13)

        self.at("circuit board on a bench")
        self.play(Create(teal_path), FadeIn(pads), FadeIn(stubs), run_time=0.8)
        self.add(pulse_dot)

        # Thinness tick placed clearly OUTSIDE dish left edge
        self.at("The slice is thin")
        tick_x = cx - 3.65
        tick_line = Line([tick_x, y_c - 0.92, 0], [tick_x, y_c + 0.92, 0], color=GOLD, stroke_width=4)
        tick_top = Line([tick_x - 0.14, y_c + 0.92, 0], [tick_x + 0.14, y_c + 0.92, 0], color=GOLD, stroke_width=4)
        tick_bot = Line([tick_x - 0.14, y_c - 0.92, 0], [tick_x + 0.14, y_c - 0.92, 0], color=GOLD, stroke_width=4)
        thin_label = T("thin slice", size=26, color=GOLD).next_to(tick_line, LEFT, buff=0.22)
        self.play(Create(tick_line), Create(tick_top), Create(tick_bot), FadeIn(thin_label), run_time=0.5)
        self.play(
            slice_rect.animate.stretch_to_fit_height(1.26),
            tick_line.animate.put_start_and_end_on([tick_x, y_c - 0.63, 0], [tick_x, y_c + 0.63, 0]),
            tick_top.animate.move_to([tick_x, y_c + 0.63, 0]),
            tick_bot.animate.move_to([tick_x, y_c - 0.63, 0]),
            run_time=0.6,
        )

        # Oxygen dots diffusing inward from flowing bath; label outside dish right edge
        self.at("oxygen from flowing salt water")
        rng = np.random.default_rng(14)
        o2_dots = VGroup()
        for i in range(18):
            side_y = 1 if i % 2 == 0 else -1
            dx = float(rng.uniform(-1.9, 1.9))
            y_edge = y_c + side_y * 0.85
            d = Dot([cx + dx, y_edge, 0], radius=0.07, color=BATH_BLUE)
            d._t = float(rng.uniform(0, 1))
            d._x = cx + dx
            d._side = side_y
            d._depth = float(rng.uniform(0.32, 0.66))

            def u_o2(m, dt):
                m._t = (m._t + dt * 0.62) % 1.0
                f = 1.0 - np.exp(-3.2 * m._t)
                m.move_to([m._x, y_c + m._side * (0.86 - f * m._depth), 0])
                m.set_opacity(0.95 * (1.0 - 0.40 * f))
            d.add_updater(u_o2)
            o2_dots.add(d)
        o2_label = T("O₂ diffuses in", size=24, color=BATH_BLUE).move_to([4.95, 0.15, 0])
        self.play(FadeIn(o2_dots), FadeIn(o2_label), run_time=0.5)

        self.at("Many local connections")
        extra_branch = CubicBezier(
            [cx - 1.05, y_c - 0.35, 0], [cx - 0.25, y_c - 0.12, 0],
            [cx + 0.55, y_c - 0.28, 0], [cx + 1.35, y_c - 0.05, 0],
            color=TEAL, stroke_width=4.5,
        )
        p2 = make_pulse_dot(extra_branch, delay=0.35, speed=0.85, color=TEAL, radius=0.10)
        self.play(Create(extra_branch), run_time=0.6)
        self.add(p2)

        self.at("probes and drugs")
        p_left = make_electrode([x_l + 0.05, y_c - 0.02, 0], angle_deg=110, length=1.18, color=TEXT, shaft_w=0.10)
        p_right = make_electrode([x_r - 0.10, y_c + 0.22, 0], angle_deg=65, length=1.18, color=TEAL, shaft_w=0.10)
        drug_drop = Dot([cx - 2.3, 1.05, 0], radius=0.15, color=GREEN)
        drug_label = T("drug", size=24, color=GREEN).move_to([cx - 3.95, 1.48, 0])
        self.play(
            FadeIn(p_left, shift=DOWN * 0.4),
            FadeIn(p_right, shift=DOWN * 0.4),
            FadeIn(drug_drop),
            FadeIn(drug_label),
            run_time=0.55,
        )
        self.play(
            drug_drop.animate.move_to([cx - 1.25, 0.72, 0]).scale(1.65).set_opacity(0.45),
            run_time=0.8,
        )

        self.finish()


# ---------------------------------------------------------------------------
# S03: High school — Stimulate fibers, release transmitter
# ---------------------------------------------------------------------------
class S03HsStimulate(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge)

        sbox = (-5.5, 5.5, -2.30, 1.15)
        bath = make_flowing_bath(center=(0.0, -0.58, 0), width=12.4, height=4.2,
                                 slice_box=sbox, n_lines=7, seed=19)
        slice_bg = RoundedRectangle(
            corner_radius=0.35, width=11.0, height=3.45,
            stroke_color=SLATE_WHITE, stroke_width=2.5,
            fill_color=SLATE_WHITE, fill_opacity=0.16,
        ).move_to([0.0, -0.58, 0])

        recruited_ys = [0.37, -0.13, -0.63, -1.13]
        gray_ys = [0.82, -1.63]

        recruited_fibers = VGroup()
        terminals = VGroup()
        for y in recruited_ys:
            ln = CubicBezier(
                [-5.1, y, 0], [-2.5, y + 0.12, 0],
                [-0.5, y - 0.08, 0], [1.25, y, 0],
                color=GREY, stroke_width=5.5,
            )
            term = Arc(radius=0.16, start_angle=-PI / 2, angle=PI,
                       color=GREY, stroke_width=4).move_to([1.30, y, 0])
            recruited_fibers.add(ln)
            terminals.add(term)

        neighbor_fibers = VGroup()
        for y in gray_ys:
            ln = CubicBezier(
                [-5.1, y, 0], [-2.5, y - 0.05, 0],
                [-0.5, y + 0.05, 0], [1.25, y, 0],
                color=GREY, stroke_width=3.5, stroke_opacity=0.7,
            )
            neighbor_fibers.add(ln)

        cells = VGroup()
        for y in recruited_ys:
            cell = RoundedRectangle(
                corner_radius=0.32, width=2.4, height=0.40,
                stroke_color=TEXT, stroke_width=3,
                fill_color=BG, fill_opacity=0.88,
            ).move_to([3.05, y, 0])
            cells.add(cell)

        self.add(bath, slice_bg, neighbor_fibers, recruited_fibers, terminals, cells)

        self.at("How do you")
        hop_badge(self, badge, 1, run_time=0.6)

        # Shorter electrode so it stays completely inside the bath dish
        self.at("A stimulating electrode")
        stim = make_electrode([-3.3, 0.44, 0], angle_deg=68, length=1.05, color=TEXT, shaft_w=0.13)
        stim_label = T("stimulating electrode", size=28, color=TEXT).move_to([-0.85, 2.55, 0])
        self.play(FadeIn(stim, shift=DOWN * 0.35), FadeIn(stim_label), run_time=0.6)

        self.at("sends a pulse")
        self.play(
            *[f.animate.set_stroke(color=TEAL, width=6) for f in recruited_fibers],
            *[t.animate.set_stroke(color=TEAL, width=4.5) for t in terminals],
            run_time=0.4,
        )
        pulses = VGroup(*[make_pulse_dot(f, delay=0.0, speed=0.88, color=TEAL, radius=0.13) for f in recruited_fibers])
        self.add(pulses)

        self.at("fire together")
        ring = Circle(radius=0.22, color=TEAL, stroke_width=4).move_to([-3.3, -0.13, 0])
        self.play(ring.animate.scale(2.4).set_opacity(0.0), run_time=0.65)
        self.remove(ring)

        self.at("At their synapses")
        syn_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.18, width=0.85, height=2.25,
                             color=GOLD, stroke_width=3).move_to([1.60, -0.38, 0]),
            num_dashes=22,
        )
        syn_label = T("synapse", size=28, color=GOLD).move_to([1.60, -1.96, 0])
        self.play(Create(syn_box), FadeIn(syn_label), run_time=0.55)

        self.at("release a chemical messenger")
        rng = np.random.default_rng(23)
        tx_dots = VGroup()
        for y in recruited_ys:
            for k in range(5):
                d = Dot([1.36, y + float(rng.uniform(-0.10, 0.10)), 0], radius=0.065, color=AMBER)
                d._t = float(rng.uniform(0, 1))
                d._y = y + float(rng.uniform(-0.10, 0.10))

                def u_tx(m, dt):
                    m._t = (m._t + dt * 0.98) % 1.0
                    m.move_to([1.36 + 0.48 * m._t, m._y, 0])
                    m.set_opacity(1.0 - 0.30 * m._t)
                d.add_updater(u_tx)
                tx_dots.add(d)
        self.play(FadeIn(tx_dots), run_time=0.45)

        # Clearly ABOVE bath dish top edge (y=2.05)
        self.at("called transmitter")
        tx_label = T("transmitter", size=28, color=AMBER).move_to([2.65, 2.55, 0])
        self.play(FadeIn(tx_label), run_time=0.4)

        self.finish()


# ---------------------------------------------------------------------------
# S04: High school — Excitatory channels, inward positive ions, field EPSP
# ---------------------------------------------------------------------------
class S04HsField(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        sbox = (-6.15, -0.05, -2.05, 1.25)
        bath = make_flowing_bath(center=(-3.1, -0.45, 0), width=6.2, height=4.2,
                                 slice_box=sbox, n_lines=6, seed=31)

        cell_ys = [0.22, -1.02]
        cells = VGroup()
        gates = VGroup()
        gate_ys = []
        for y in cell_ys:
            cell = RoundedRectangle(
                corner_radius=0.25, width=2.85, height=0.86,
                stroke_color=TEXT, stroke_width=3,
                fill_color=BG, fill_opacity=0.88,
            ).move_to([-1.75, y, 0])
            cells.add(cell)

            term = Arc(radius=0.28, start_angle=-PI / 2, angle=PI,
                       color=TEAL, stroke_width=5).move_to([-4.28, y, 0])
            axon = Line([-5.65, y, 0], [-4.28, y, 0], color=TEAL, stroke_width=5)
            cells.add(axon, term)

            for dy in (-0.18, 0.18):
                gy = y + dy
                gate_ys.append(gy)
                top_flap = Line([-3.18, gy + 0.08, 0], [-3.18, gy + 0.01, 0], color=TEXT, stroke_width=5)
                bot_flap = Line([-3.18, gy - 0.08, 0], [-3.18, gy - 0.01, 0], color=TEXT, stroke_width=5)
                gates.add(VGroup(top_flap, bot_flap))

        tx_dots = VGroup()
        for gy in gate_ys:
            tx_dots.add(Dot([-3.86, gy, 0], radius=0.07, color=AMBER))

        # Recording electrode OUTSIDE cells, tip above upper cell cleft so ions never cross its shaft
        rec_e = make_electrode([-3.65, 0.88, 0], angle_deg=72, length=1.12, color=TEAL, shaft_w=0.11)
        rec_label = T("recording electrode", size=24, color=TEAL).move_to([-2.45, 2.15, 0])

        plot = Plot(
            box=(1.35, 6.15, -1.45, 1.75),
            xr=(0.0, 9.0), yr=(-1.15, 0.25),
            xticks=[0, 3, 6, 9], yticks=[(-1.0, "-1"), (-0.5, "-0.5"), (0, "0")],
            xlabel="time (ms)", ylabel="outside voltage (mV)",
            color=GREY, size=22, label_size=24,
        )
        base_line = plot.hline(0.0, color=GREY, dashed=True)
        scope = scope_tag("schematic")
        trace_title = T("field EPSP (schematic)", size=28, color=TEAL).move_to([3.75, 2.58, 0])

        t_track = ValueTracker(0.0)
        live_epsp = plot.live_curve(fepsp_base, t_track, color=TEAL, width=6)
        lead_dot = plot.dot(lambda: t_track.get_value(), lambda: fepsp_base(t_track.get_value()),
                            color=TEAL, ring=TEXT, radius=0.08)

        self.add(bath, cells, gates, tx_dots, scope)
        self.at("At excitatory synapses")
        self.play(FadeIn(plot), FadeIn(base_line), FadeIn(trace_title), run_time=0.6)
        self.add(live_epsp, lead_dot)

        self.at("transmitter opens channels")
        self.play(
            *[d.animate.move_to([-3.44, gy, 0]) for d, gy in zip(tx_dots, gate_ys)],
            run_time=0.55,
        )
        gate_anims = []
        for g in gates:
            top_flap, bot_flap = g[0], g[1]
            gate_anims.append(top_flap.animate.rotate(1.15, about_point=top_flap.get_start()))
            gate_anims.append(bot_flap.animate.rotate(-1.15, about_point=bot_flap.get_start()))
        self.play(*gate_anims, run_time=0.45)

        self.at("positive ions flow")
        ion_group = VGroup()
        rng = np.random.default_rng(41)
        for gy in gate_ys:
            for k in range(2):
                plus = T("+", size=22, color=MAGENTA, weight=BOLD)
                # Ions flow deliberately through the open membrane gate into the cell
                plus.layout_ok = True
                plus._t = (k / 2.0 + float(rng.uniform(0, 0.1))) % 1.0
                plus._gy = gy
                plus.move_to([-3.55 + plus._t * 1.40, gy, 0])

                def u_ion(m, dt):
                    m._t = (m._t + dt * 0.78) % 1.0
                    m.move_to([-3.55 + m._t * 1.40, m._gy, 0])
                    m.set_opacity(1.0 if m._t < 0.85 else (1.0 - m._t) / 0.15)
                plus.add_updater(u_ion)
                ion_group.add(plus)
        ion_label = T("positive ions (+)", size=24, color=MAGENTA).move_to([-2.05, -2.90, 0])
        in_arrows = VGroup(*[
            Arrow([-3.65, y, 0], [-2.55, y, 0], color=MAGENTA, stroke_width=3.5,
                  buff=0, max_tip_length_to_length_ratio=0.22)
            for y in cell_ys
        ])
        self.play(FadeIn(ion_group), FadeIn(ion_label), FadeIn(in_arrows), run_time=0.5)

        self.at("That inward current")
        self.play(t_track.animate.set_value(2.4), run_time=1.3, rate_func=linear)

        self.at("voltage just outside dip")
        self.play(t_track.animate.set_value(4.5), run_time=1.4, rate_func=linear)

        self.at("A nearby recording electrode")
        self.play(FadeIn(rec_e, shift=DOWN * 0.2), FadeIn(rec_label), run_time=0.5)

        self.at("the combined dip")
        self.play(t_track.animate.set_value(7.5), run_time=1.6, rate_func=linear)

        self.at("the field EPSP")
        self.play(t_track.animate.set_value(9.0), run_time=0.9, rate_func=linear)
        epsp_note = T("excitatory postsynaptic potential", size=24, color=TEXT).move_to([3.45, -2.85, 0])
        self.play(FadeIn(epsp_note), run_time=0.5)

        self.finish()


# ---------------------------------------------------------------------------
# S05: High school — Quick uses (3 small objects, one per clause)
# ---------------------------------------------------------------------------
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        slice_panel = make_mini_slice_panel(center=(-3.1, -0.35, 0), width=4.8, height=3.1, seed=55)
        self.add(slice_panel)

        def make_vial():
            body = RoundedRectangle(corner_radius=0.09, width=0.52, height=0.66,
                                    stroke_color=TEXT, stroke_width=3, fill_color=GREEN, fill_opacity=0.28)
            neck = Rectangle(width=0.22, height=0.14, stroke_color=TEXT, stroke_width=3).next_to(body, UP, buff=0)
            # Dropper cap: collar + rubber squeeze bulb + thin glass tip angled right
            collar = Rectangle(width=0.30, height=0.08, stroke_color=TEXT, stroke_width=2.5,
                               fill_color=BG, fill_opacity=1.0).next_to(neck, UP, buff=0)
            bulb = RoundedRectangle(corner_radius=0.08, width=0.20, height=0.24,
                                    stroke_color=TEXT, stroke_width=2.5,
                                    fill_color=TEXT, fill_opacity=0.85).next_to(collar, UP, buff=0)
            # Angled dropper pipette emerging beside the bottle so droplets fall cleanly
            d_bulb = RoundedRectangle(corner_radius=0.06, width=0.14, height=0.18,
                                      stroke_color=TEXT, stroke_width=2,
                                      fill_color=TEXT, fill_opacity=0.85)
            d_tube = Polygon([-0.05, 0.0, 0], [0.05, 0.0, 0], [0.018, -0.36, 0], [-0.018, -0.36, 0],
                             stroke_color=TEXT, stroke_width=2.5, fill_color=GREEN, fill_opacity=0.45)
            d_bulb.next_to(d_tube, UP, buff=0)
            dropper = VGroup(d_bulb, d_tube).next_to(body, RIGHT, buff=0.14).shift(UP * 0.14)
            tip_anchor = d_tube

            drop = Dot(radius=0.075, color=GREEN)
            drop._t = 0.0
            drop._tip = tip_anchor

            def u_drop(m, dt):
                m._t = (m._t + dt * 1.1) % 1.0
                tip_pt = np.array([m._tip.get_center()[0], m._tip.get_bottom()[1], 0.0])
                m.move_to(tip_pt + DOWN * (0.07 + m._t * 0.24))
                m.set_opacity(1.0 - 0.65 * m._t)
            drop.move_to([tip_anchor.get_center()[0], tip_anchor.get_bottom()[1] - 0.07, 0.0])
            drop.add_updater(u_drop)

            icon = VGroup(body, neck, collar, bulb, dropper, drop)
            lab = T("pharmacologist", size=28, color=GREEN)
            return VGroup(icon, lab).arrange(RIGHT, buff=0.40)

        def make_spike_monitor():
            frame = RoundedRectangle(corner_radius=0.10, width=1.6, height=0.85,
                                     stroke_color=TEXT, stroke_width=3, fill_color=BG, fill_opacity=0.9)
            xs = np.linspace(-0.68, 0.68, 60)
            ys = 0.28 * np.sin(24 * xs) * np.exp(-0.3 * (xs * 1.5) ** 2) + 0.14 * np.sin(45 * xs)
            pts = [frame.get_center() + np.array([x, y, 0]) for x, y in zip(xs, ys)]
            wave = VMobject(stroke_color=TEAL, stroke_width=3.5).set_points_as_corners(pts)
            tag = T("schematic", size=22, color=GREY).next_to(frame, DOWN, buff=0.08)
            icon = VGroup(frame, wave, tag)
            lab = T("epilepsy researcher", size=28, color=TEAL)
            return VGroup(icon, lab).arrange(RIGHT, buff=0.45)

        def make_dev_pair():
            p1 = Line([-0.65, 0.2, 0], [0.0, 0.2, 0], color=TEAL, stroke_width=4)
            c1 = Circle(radius=0.12, color=TEXT, stroke_width=2.5).move_to([0.22, 0.2, 0])
            xs = np.linspace(-0.65, 0.55, 36)
            ys = -0.26 * np.exp(-0.5 * ((xs + 0.05) / 0.18) ** 2)
            tr = VMobject(stroke_color=TEAL, stroke_width=3.5).set_points_as_corners(
                [np.array([x, -0.18 + y, 0]) for x, y in zip(xs, ys)]
            )
            tag = T("schematic", size=22, color=GREY).next_to(tr, DOWN, buff=0.08)
            icon = VGroup(p1, c1, tr, tag)
            lab = T("developmental biologist", size=28, color=TEXT)
            return VGroup(icon, lab).arrange(RIGHT, buff=0.45)

        item1 = make_vial().move_to([2.45, 1.35, 0])
        item2 = make_spike_monitor().move_to([2.55, -0.20, 0])
        item3 = make_dev_pair().move_to([2.65, -1.75, 0])

        self.at("pharmacologists test drugs")
        self.play(FadeIn(item1, shift=LEFT * 0.2), run_time=0.45)
        self.play(item1[0].animate.scale(1.12), rate_func=there_and_back, run_time=0.35)

        self.at("epilepsy researchers")
        self.play(FadeIn(item2, shift=LEFT * 0.2), run_time=0.45)
        self.play(item2[0].animate.scale(1.10), rate_func=there_and_back, run_time=0.35)

        self.at("developmental biologists")
        self.play(FadeIn(item3, shift=LEFT * 0.2), run_time=0.45)
        self.play(item3[0].animate.scale(1.10), rate_func=there_and_back, run_time=0.35)

        self.finish()


# ---------------------------------------------------------------------------
# S06: College — Early slope & long-term potentiation
# ---------------------------------------------------------------------------
class S06ColSlope(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        slice_panel = make_mini_slice_panel(center=(-3.85, -0.55, 0), width=4.4, height=3.0, seed=61)
        self.add(slice_panel)

        plot = Plot(
            box=(0.15, 6.05, -1.55, 1.85),
            xr=(0.0, 9.0), yr=(-1.35, 0.22),
            xticks=[0, 3, 6, 9], yticks=[(-1.0, "-1.0"), (-0.5, "-0.5"), (0, "0")],
            xlabel="time (ms)", ylabel="outside voltage (mV)",
            color=GREY, size=22, label_size=24,
        )
        plot.ylabel.shift(UP * 0.28)
        base_line = plot.hline(0.0, color=GREY, dashed=True)
        scope = scope_tag("schematic")

        p_mark = Arrow(
            plot.pt(FEPSP_T0, 0.20) + UP * 0.28, plot.pt(FEPSP_T0, 0.06),
            color=TEAL, stroke_width=4, buff=0, max_tip_length_to_length_ratio=0.32,
        )
        p_lab = T("test pulse", size=22, color=TEAL).next_to(p_mark, RIGHT, buff=0.14)

        t_base = ValueTracker(0.0)
        t_ltp = ValueTracker(0.0)
        c_base = plot.live_curve(fepsp_base, t_base, color=TEAL, width=6)
        c_ltp = plot.live_curve(fepsp_ltp, t_ltp, color=ORANGE, width=6)

        self.add(plot, base_line, scope, c_base, c_ltp)

        self.at("How do you")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("Measure the field EPSP's")
        self.play(FadeIn(p_mark), FadeIn(p_lab), run_time=0.35)
        self.play(t_base.animate.set_value(9.0), run_time=1.8, rate_func=linear)

        # Place 'early slope' cleanly above the dashed 0 mV baseline (y ~ 1.37)
        self.at("early slope")
        tan_base = slope_tangent(plot, fepsp_base, SLOPE_T0, SLOPE_T1, TEAL, width=5)
        tan_lab = T("early slope", size=24, color=TEAL).move_to([4.05, 1.72, 0])
        tan_ptr = Arrow(tan_lab.get_left() + LEFT * 0.08, plot.pt(SLOPE_T0 + 0.5, fepsp_base(SLOPE_T0 + 0.5)),
                        color=TEAL, stroke_width=2.5, buff=0.04, max_tip_length_to_length_ratio=0.14)
        self.play(Create(tan_base), FadeIn(tan_lab), Create(tan_ptr), run_time=0.55)

        self.at("With the same input")
        self.play(p_mark.animate.shift(DOWN * 0.10), rate_func=there_and_back, run_time=0.4)
        same_chip = T("same input", size=24, color=TEXT).move_to([4.15, 2.55, 0])
        self.play(FadeIn(same_chip), run_time=0.35)

        self.at("stronger transmission")
        self.play(tan_base.animate.set_stroke(width=8), rate_func=there_and_back, run_time=0.6)

        self.at("A fast burst")
        burst_tip = slice_panel.stim_e.get_end()
        burst_ring = Circle(radius=0.16, color=TEAL, stroke_width=4).move_to(burst_tip)
        self.add(burst_ring)
        for _ in range(4):
            self.play(burst_ring.animate.scale(2.1).set_opacity(0.2), run_time=0.18)
            burst_ring.scale(1 / 2.1).set_opacity(1.0)
        self.remove(burst_ring)

        self.at("lasting steeper slope")
        self.play(t_ltp.animate.set_value(9.0), run_time=1.6, rate_func=linear)
        tan_ltp = slope_tangent(plot, fepsp_ltp, SLOPE_T0, SLOPE_T1, ORANGE, width=5)
        self.play(Create(tan_ltp), run_time=0.45)

        lbl_before = T("before burst", size=24, color=TEAL).move_to([4.95, 0.05, 0])
        lbl_later = T("later test", size=24, color=ORANGE).move_to([4.95, -0.58, 0])
        self.play(FadeIn(lbl_before), FadeIn(lbl_later), run_time=0.45)

        self.at("long term potentiation")
        ltp_lab = T("long-term potentiation", size=26, color=ORANGE, weight=BOLD).move_to([3.05, -2.95, 0])
        self.play(FadeIn(ltp_lab), run_time=0.45)

        self.finish()


# ---------------------------------------------------------------------------
# S07 / S08 / S09 shared schematic example builder
# ---------------------------------------------------------------------------
def build_example_plot():
    """Shared calibrated plot for s07_col_predict & s08_pause."""
    plot = Plot(
        box=(-3.5, 2.3, -1.65, 1.55),
        xr=(0.0, 9.0), yr=(-1.35, 0.22),
        xticks=[0, 3, 6, 9], yticks=[(-1.0, "-1.0"), (-0.5, "-0.5"), (0, "0")],
        xlabel="time (ms)", ylabel="outside voltage (mV)",
        color=GREY, size=22, label_size=24,
    )
    title = T("schematic example", size=26, color=GREY).move_to([-0.6, 2.65, 0])
    base_line = plot.hline(0.0, color=GREY, dashed=True)
    c_base = plot.curve(fepsp_base, color=TEAL, width=6)
    c_ltp = plot.curve(fepsp_ltp, color=ORANGE, width=6)

    def bracket_pair(fn, color):
        pa = plot.pt(SLOPE_T0, fn(SLOPE_T0))
        pb = plot.pt(SLOPE_T1, fn(SLOPE_T1))
        corner = plot.pt(SLOPE_T1, fn(SLOPE_T0))
        h = Line(pa, corner, color=color, stroke_width=4)
        v = Line(corner, pb, color=color, stroke_width=4)
        d_a = Dot(pa, radius=0.09, color=color)
        d_b = Dot(pb, radius=0.09, color=color)
        return VGroup(h, v, d_a, d_b)

    br_base = bracket_pair(fepsp_base, TEAL)
    br_ltp = bracket_pair(fepsp_ltp, ORANGE)

    # Labels in open space to the RIGHT of the plot (zero curve overlap)
    lab_base = T("before: 0.4 mV in 1 ms", size=26, color=TEAL).move_to([4.45, 0.35, 0])
    lab_ltp = T("1 hr later: 0.6 mV in 1 ms", size=26, color=ORANGE).move_to([4.45, -0.55, 0])
    return VGroup(plot, title, base_line, c_base, c_ltp), br_base, br_ltp, lab_base, lab_ltp


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        world, br_base, br_ltp, lab_base, lab_ltp = build_example_plot()
        self.add(world)

        self.at("drops voltage")
        self.play(Create(br_base), FadeIn(lab_base), run_time=0.8)

        self.at("An hour later")
        self.play(Create(br_ltp), FadeIn(lab_ltp), run_time=0.8)

        self.at("By what percent")
        q = question_card("By what percent did the slope rise?", y=-3.05, color=GOLD, size=30)
        self.play(FadeIn(q.question), run_time=0.5)

        self.finish()


class S08Pause(PredictPause):
    QUESTION = "By what percent did the slope rise?"
    SECONDS = 4.5
    CARD = {"y": -3.05, "size": 30}
    RING_AT = (5.8, -3.0, 0)

    def backdrop(self):
        world, br_base, br_ltp, lab_base, lab_ltp = build_example_plot()
        return VGroup(world, br_base, br_ltp, lab_base, lab_ltp)


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        # Plot sits cleanly below the College level badge (y <= 1.65)
        plot = Plot(
            box=(-5.7, -0.45, -1.75, 0.85),
            xr=(0.0, 9.0), yr=(-1.35, 0.22),
            xticks=[0, 3, 6, 9], yticks=[(-1.0, "-1.0"), (-0.5, "-0.5"), (0, "0")],
            xlabel="time (ms)", ylabel="voltage (mV)",
            color=GREY, size=22, label_size=22,
        )
        title = T("schematic example", size=24, color=GREY).move_to([-2.05, 1.32, 0])
        base_line = plot.hline(0.0, color=GREY, dashed=True)
        c_base = plot.curve(fepsp_base, color=TEAL, width=5)
        c_ltp = plot.curve(fepsp_ltp, color=ORANGE, width=5)
        seg_base = slope_tangent(plot, fepsp_base, SLOPE_T0, SLOPE_T1, TEAL, width=6)
        seg_ltp = slope_tangent(plot, fepsp_ltp, SLOPE_T0, SLOPE_T1, ORANGE, width=6)
        self.add(plot, title, base_line, c_base, c_ltp, seg_base, seg_ltp)

        ax = 2.95
        ans_head = M("50%", size=54, color=ORANGE).move_to([ax, 1.55, 0])

        self.at("50")
        self.play(FadeIn(ans_head, scale=0.85), run_time=0.45)

        self.at("Divide the new slope")
        n_new = M("0.6", size=38, color=ORANGE)
        div_sym = M("÷", size=38, color=TEXT)
        n_old = M("0.4", size=38, color=TEAL)
        eq_res = M("= 1.5", size=38, color=TEXT)
        row1 = VGroup(n_new, div_sym, n_old, eq_res).arrange(RIGHT, buff=0.22).move_to([ax, 0.35, 0])
        self.play(
            FadeIn(n_new),
            seg_ltp.animate.set_stroke(width=10),
            rate_func=smooth,
            run_time=0.5,
        )
        self.play(seg_ltp.animate.set_stroke(width=6), run_time=0.25)

        self.at("by the old one")
        self.play(
            FadeIn(div_sym), FadeIn(n_old),
            seg_base.animate.set_stroke(width=10),
            run_time=0.5,
        )
        self.play(seg_base.animate.set_stroke(width=6), run_time=0.25)

        self.at("That gives")
        self.play(FadeIn(eq_res), run_time=0.45)

        self.at("of baseline")
        row2 = M("150% of baseline", size=34, color=TEXT).move_to([ax, -0.55, 0])
        self.play(FadeIn(row2), run_time=0.45)

        self.at("rise")
        row3 = M("150% − 100% = +50%", size=32, color=ORANGE).move_to([ax, -1.40, 0])
        self.play(FadeIn(row3), run_time=0.5)

        self.at("If the input stayed the same")
        cond = chip("if input unchanged", GOLD, size=26, pad=0.18).move_to([ax, -2.35, 0])
        self.play(FadeIn(cond), run_time=0.45)

        self.at("stronger synapses")
        self.play(row3.animate.scale(1.08), rate_func=there_and_back, run_time=0.5)

        self.finish()


# ---------------------------------------------------------------------------
# S10: Graduate — Controls (second pathway + fiber signal)
# ---------------------------------------------------------------------------
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        slice_panel = make_mini_slice_panel(
            center=(-3.85, -0.45, 0), width=4.4, height=3.1,
            show_purple=True, pulse_teal=True, pulse_purple=True, seed=71,
        )
        slice_panel.purple_path.set_stroke(opacity=0.0)
        slice_panel.pulses[1].set_opacity(0.0)
        self.add(slice_panel)

        g1 = Plot(
            box=(0.15, 6.05, -1.65, 1.55),
            xr=(0.0, 60.0), yr=(0.0, 1.8),
            xticks=[0, 20, 40, 60], yticks=[(0.5, "0.5"), (1.0, "1.0"), (1.5, "1.5")],
            xlabel="elapsed time (min)", ylabel="control slope (norm.)",
            color=GREY, size=22, label_size=24,
        )
        g1_title = T("control pathway slope (schematic)", size=24, color=PURPLE).move_to([3.10, 2.38, 0])
        t_ctrl = ValueTracker(0.0)
        steady_fn = lambda x: 1.0
        drift_fn = lambda x: 1.0 + 0.009 * x
        steady_curve = g1.live_curve(steady_fn, t_ctrl, color=PURPLE, width=5)
        steady_lab = T("expected: steady", size=24, color=PURPLE).move_to([4.55, -0.18, 0])
        drift_curve = DashedVMobject(g1.curve(drift_fn, color=RED, width=5), num_dashes=24)
        drift_lab = T("possible drift", size=24, color=RED).move_to([4.55, 1.38, 0])

        self.at("What could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("second pathway")
        ctrl_label = T("control pathway", size=24, color=PURPLE).move_to([-3.85, -2.38, 0])
        self.play(
            slice_panel.purple_path.animate.set_stroke(opacity=1.0),
            slice_panel.pulses[1].animate.set_opacity(1.0),
            FadeIn(ctrl_label),
            FadeIn(g1), FadeIn(g1_title),
            run_time=0.65,
        )
        self.add(steady_curve)

        self.at("give it no burst")
        btip = slice_panel.stim_e.get_end()
        bring = Circle(radius=0.14, color=TEAL, stroke_width=4).move_to(btip)
        self.add(bring)
        for _ in range(3):
            self.play(bring.animate.scale(2.0).set_opacity(0.2), run_time=0.16)
            bring.scale(0.5).set_opacity(1.0)
        self.remove(bring)

        self.at("Its slope should stay steady")
        self.play(t_ctrl.animate.set_value(60.0), run_time=1.3, rate_func=linear)
        self.play(FadeIn(steady_lab), run_time=0.35)

        self.at("whole slice is drifting")
        self.play(Create(drift_curve), FadeIn(drift_lab), run_time=0.7)

        self.at("The brief blip")
        self.play(
            FadeOut(g1), FadeOut(g1_title), FadeOut(steady_curve),
            FadeOut(steady_lab), FadeOut(drift_curve), FadeOut(drift_lab),
            FadeOut(ctrl_label),
            run_time=0.45,
        )

        g2 = Plot(
            box=(0.15, 6.05, -1.65, 1.55),
            xr=(0.0, 7.5), yr=(-1.15, 0.20),
            xticks=[0, 2, 4, 6], yticks=[(-1.0, "-1"), (-0.5, "-0.5"), (0, "0")],
            xlabel="time (ms)", ylabel="outside voltage (mV)",
            color=GREY, size=22, label_size=24,
        )
        g2_title = T("fiber signal vs field EPSP (schematic)", size=24, color=TEAL).move_to([3.10, 2.38, 0])
        fv_curve = g2.curve(lambda t: fiber_and_fepsp(t, volley_amp=0.26), color=TEAL, width=5)
        fv_arrow = Arrow(
            g2.pt(0.65, 0.14) + UP * 0.22, g2.pt(0.65, -0.02),
            color=TEAL, stroke_width=3.5, buff=0, max_tip_length_to_length_ratio=0.35,
        )
        fv_lab = T("fiber signal", size=24, color=TEAL).next_to(fv_arrow, RIGHT, buff=0.16)
        self.play(FadeIn(g2), FadeIn(g2_title), Create(fv_curve), run_time=0.7)

        self.at("stay steady", nth=1)
        self.play(FadeIn(fv_arrow), FadeIn(fv_lab), run_time=0.4)

        self.at("Growth suggests more fibers")
        fv_big = DashedVMobject(
            g2.curve(lambda t: fiber_and_fepsp(t, volley_amp=0.58), x0=0.25, x1=1.15, color=RED, width=5),
            num_dashes=16,
        )
        more_lab = T("more fibers?", size=24, color=RED).move_to([1.55, -0.82, 0])
        tp = slice_panel.teal_path
        extra_fibers = VGroup()
        for dy in (0.14, -0.14):
            pts = [
                tp.point_from_proportion(u) + np.array([0.0, dy * (0.35 + 0.65 * np.sin(np.pi * u)), 0.0])
                for u in np.linspace(0.0, 1.0, 18)
            ]
            f_curve = VMobject(color=RED, stroke_width=4).set_points_smoothly(pts)
            extra_fibers.add(DashedVMobject(f_curve, num_dashes=14))
        self.play(Create(fv_big), FadeIn(more_lab), Create(extra_fibers), run_time=0.65)

        self.finish()


# ---------------------------------------------------------------------------
# S11: Graduate — Limits (cut stubs + combined local signal vs one cell)
# ---------------------------------------------------------------------------
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        slice_panel = make_mini_slice_panel(center=(0.0, -0.35, 0), width=6.4, height=3.8, seed=83)
        self.add(slice_panel)

        self.at("Cutting severs")
        cut_stubs = VGroup()
        for s in (-1, 1):
            for dy in (-0.85, -0.30, 0.25, 0.80):
                x0 = s * 2.30
                x1 = s * 3.85
                dl = DashedLine([x0, -0.35 + dy, 0], [x1, -0.35 + dy + 0.14 * s, 0],
                                color=GREY, stroke_width=3, dash_length=0.14)
                cut_stubs.add(dl)
        self.play(Create(cut_stubs), run_time=0.65)
        self.play(cut_stubs.animate.set_opacity(0.35), run_time=0.5)

        self.at("not whole brain behavior")
        local_lab = T("local circuit only", size=28, color=TEAL).move_to([0.0, -2.65, 0])
        self.play(FadeIn(local_lab), run_time=0.45)

        self.at("A field electrode")
        self.play(FadeOut(slice_panel), FadeOut(cut_stubs), FadeOut(local_lab), run_time=0.45)

        cell_xs = [-5.0, -3.7, -2.4, -1.1, 0.2]
        strengths = [1.0, 0.35, 0.90, 0.20, 0.70]
        cells = VGroup()
        ion_in = VGroup()
        for x, st in zip(cell_xs, strengths):
            c = RoundedRectangle(
                corner_radius=0.22, width=0.95, height=1.85,
                stroke_color=TEXT, stroke_width=3, fill_color=BG, fill_opacity=0.88,
            ).move_to([x, -0.75, 0])
            cells.add(c)
            n_ions = max(1, int(round(st * 3)))
            for k in range(n_ions):
                p = T("+", size=22, color=MAGENTA, weight=BOLD)
                # Ions enter the receiving cell across its top membrane
                p.layout_ok = True
                p._t = k / float(n_ions)
                p._x = x
                p.move_to([x, 0.48 - p._t * 1.15, 0])

                def u_in(m, dt):
                    m._t = (m._t + dt * 0.72) % 1.0
                    m.move_to([m._x, 0.48 - m._t * 1.15, 0])
                p.add_updater(u_in)
                ion_in.add(p)

        field_e = make_electrode([-2.4, 0.68, 0], angle_deg=90, length=1.02, color=TEAL, shaft_w=0.11)
        f_plot = Plot(
            box=(1.35, 6.05, 0.32, 1.88),
            xr=(0.0, 9.0), yr=(-1.15, 0.20),
            xticks=[0, 4, 8], yticks=[(-1, "-1"), (0, "0")],
            xlabel="", ylabel="field",
            color=GREY, size=22, label_size=22,
        )
        f_curve = f_plot.curve(fepsp_base, color=TEAL, width=5)
        f_lab = T("combined local signal (schematic)", size=24, color=TEAL).move_to([3.70, 2.68, 0])

        self.play(FadeIn(cells), FadeIn(ion_in), FadeIn(field_e),
                  FadeIn(f_plot), Create(f_curve), FadeIn(f_lab), run_time=0.75)

        self.at("hides how single cells differ")
        self.play(
            *[cells[i].animate.set_stroke(color=MAGENTA, width=4) for i in (0, 2, 4)],
            rate_func=there_and_back, run_time=0.7,
        )

        self.at("Recording inside one cell")
        pipette = make_electrode([-1.1, -0.35, 0], angle_deg=-15, length=1.75, color=GOLD, shaft_w=0.09)
        o_plot = Plot(
            box=(1.35, 6.05, -2.70, -1.05),
            xr=(0.0, 9.0), yr=(-0.20, 1.15),
            xticks=[0, 4, 8], yticks=[(0, "0"), (1, "+1")],
            xlabel="time (ms)", ylabel="one cell",
            color=GREY, size=22, label_size=22,
        )
        o_curve = o_plot.curve(lambda t: -1.0 * fepsp_base(t), color=GOLD, width=5)
        o_lab = T("EPSP (schematic)", size=22, color=GOLD).move_to([4.15, -0.58, 0])
        self.play(FadeIn(pipette, shift=LEFT * 0.25), FadeIn(o_plot),
                  Create(o_curve), FadeIn(o_lab), run_time=0.7)

        self.finish()


# ---------------------------------------------------------------------------
# S12: Graduate — What the method enabled (3 quick objects)
# ---------------------------------------------------------------------------
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        slice_panel = make_mini_slice_panel(center=(-3.35, -0.35, 0), width=4.5, height=3.0, seed=97)
        self.add(slice_panel)

        def make_gate_icon():
            top = Line([0.0, 0.35, 0], [0.0, 0.08, 0], color=TEXT, stroke_width=5)
            bot = Line([0.0, -0.35, 0], [0.0, -0.08, 0], color=TEXT, stroke_width=5)
            ion = T("+", size=24, color=MAGENTA, weight=BOLD)
            ion.move_to([0.0, 0.0, 0])
            ion._t = 0.0
            icon = VGroup(top, bot, ion)
            lab = T("receptor roles", size=28, color=MAGENTA)
            grp = VGroup(icon, lab).arrange(RIGHT, buff=0.55)
            grp.ion = ion
            grp.gate_top = top
            return grp

        def make_weak_icon():
            pts = [[-0.75, 0.22, 0], [-0.15, 0.22, 0], [-0.15, -0.18, 0], [0.60, -0.18, 0]]
            tr = VMobject(stroke_color=TEAL, stroke_width=4.5).set_points_as_corners(pts)
            tag = T("schematic", size=22, color=GREY).next_to(tr, DOWN, buff=0.08)
            icon = VGroup(tr, tag)
            lab = T("synaptic weakening", size=28, color=TEAL)
            return VGroup(icon, lab).arrange(RIGHT, buff=0.45)

        def make_protein_icon():
            branch = Line([-0.75, 0.0, 0], [0.55, 0.0, 0], color=SLATE_WHITE, stroke_width=6)
            junc = Circle(radius=0.14, color=TEAL, stroke_width=3).move_to([0.42, 0.0, 0])
            dots = VGroup(
                Dot([-0.25, 0.04, 0], radius=0.075, color=AMBER),
                Dot([-0.05, -0.04, 0], radius=0.075, color=AMBER),
                Dot([0.10, 0.05, 0], radius=0.075, color=AMBER),
            )
            icon = VGroup(branch, junc, dots)
            lab = T("protein made near synapses", size=26, color=AMBER)
            return VGroup(icon, lab).arrange(RIGHT, buff=0.38)

        # Shifted right so nothing ever touches the slice dish right edge (-1.1)
        i1 = make_gate_icon().move_to([2.65, 1.30, 0])
        i1.ion._gx = float(i1.gate_top.get_center()[0])
        i1.ion._gy = float(i1.get_center()[1])
        i1.ion.layout_ok = True

        def u_gate_ion(m, dt):
            m._t = (m._t + dt * 0.9) % 1.0
            m.move_to([m._gx - 0.32 + m._t * 0.68, m._gy, 0])
        i1.ion.add_updater(u_gate_ion)

        i2 = make_weak_icon().move_to([2.85, -0.25, 0])
        i3 = make_protein_icon().move_to([2.95, -1.80, 0])

        self.at("receptor roles")
        self.play(FadeIn(i1, shift=LEFT * 0.2), run_time=0.45)

        self.at("synaptic weakening")
        self.play(FadeIn(i2, shift=LEFT * 0.2), run_time=0.45)

        self.at("protein synthesis near synapses")
        self.play(FadeIn(i3, shift=LEFT * 0.2), run_time=0.45)

        self.finish()


# ---------------------------------------------------------------------------
# S13: Close — badge grows into full HopLadder at left; living slice at right
# ---------------------------------------------------------------------------
class S13Close(SpokenScene):
    def construct(self):
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(
            rungs, here=3,
            x=-5.85, y_bottom=-2.45, spacing=1.35, text_w=6.8,
            hex_h=0.72, level_size=22, title_size=22, note_size=22,
        )
        slice_panel = make_mini_slice_panel(center=(4.10, -0.25, 0), width=4.3, height=3.1, seed=103)

        self.add(lad, slice_panel)

        self.at("Brain")
        self.play(FadeIn(lad.fill(0, "Keep thin brain slices alive")), run_time=0.45)

        self.at("keep")
        self.play(FadeIn(lad.fill(1, "Stimulate fibers, record field EPSP")), run_time=0.45)

        self.at("alive")
        self.play(FadeIn(lad.fill(2, "Steeper slope suggests stronger transmission")), run_time=0.45)

        self.at("a")
        self.play(FadeIn(lad.fill(3, "Controls test for misleading changes")), run_time=0.45)

        self.finish()


# ---------------------------------------------------------------------------
# S14: End Card (standard, no construct override)
# ---------------------------------------------------------------------------
class S14End(EndCard):
    LINE = "Brain slices keep local circuits alive in a dish, so scientists can test their synapses."
