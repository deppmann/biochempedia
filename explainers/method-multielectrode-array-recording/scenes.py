"""
COLOUR MAP (one colour per concept for the entire film):
- CELL  = #3FB8C0 (TEAL)   : nerve cells and their short extensions
- ELEC  = #F59E42 (ORANGE) : electrodes, electrode pads, probe pads, microphones, leads
- SIG   = #B48CF2 (VIOLET) : electrical signals, extracellular spikes, voltage traces, waves
- UNIT  = #83C167 (GREEN)  : sorted spike groups, unit rows, raster ticks
- WARN  = #FC6255 (RED)    : warning marks (mixed cells, split cell, short-gap violations)
- GOLD  = #D4A843 (GOLD)   : level badge current rung/label, time alignment sweep, countdown ring
- TEXT  = #E8EAF0 (WHITE)  : primary labels, axes, sound rings
- GREY  = #8B93A1 (GREY)   : structural outlines (dish rim, floor plan, subtle axes, schematic tag)

CARRIED WORLD:
A shallow circular culture dish containing TEAL nerve cells over a grid of ORANGE electrode pads.
Signals travel as VIOLET flashes and extracellular negative-going voltage deflections on a shared
time axis; sorted events collect into GREEN unit rows directly below the same clock.

PER-SCENE CHANGE PLAN (what changes on screen and what computes it):
- s00_g7_hook      : 12 seeded TEAL cells fire staggered VIOLET pulses computed from event schedule t_clock; ease back to reveal simultaneous activity across dish.
- s01_title        : Standard TitleCard (LESSON="Methods Library", TITLE=script title).
- s02_g7_array     : Room floor plan emits expanding sound rings from 2 speakers; 4 ORANGE microphones light up by computed 1/d attenuation, then morph into ORANGE pads inside the carried dish as nearby cells fire.
- s03_hs_placement : Hex hops to High school; dish tilts to cross-section where computed distance decay atten(d) drives VIOLET pulse strength across 5 pads; probe inset slides into tissue slab as depth-distributed cells fire.
- s04_hs_spike     : Live scrolling VIOLET extracellular waveforms computed from ext_spike_wave() travel along 4 aligned tracks driven by t_clock, with simultaneous firing guides on the shared time axis.
- s05_hs_uses      : Carried dish and scrolling traces continue while 3 small schematic icons (neuroscientist, pharmacologist, tissue engineer) pop in on their clauses and fade out together.
- s06_col_sort     : Hex hops to College; live t_scan sweeps 6 non-overlapping seeded events (3 from A early, 3 from B late) across 3 pads with computed amplitudes atten(d) and distinct shapes A/B, then collects them into 2 GREEN groups.
- s07_col_units    : GREEN groups link back to cells A and B by dashed lines; vertical alignment guides drop 1 GREEN tick per event onto aligned unit A and unit B raster rows on the same time axis.
- s08_col_predict  : Each unit row's 3 ticks highlight sequentially as live counts "3 spikes" appear; predict question card appears below the shared time axis.
- s09_pause        : PredictPause holds dish, both unit rows, counts, shared time axis, and question while countdown ring empties over 4.5 s.
- s10_col_answer   : GOLD vertical time sweep crosses t=0..10, hitting all 3 Unit A ticks before any Unit B tick; live phase indicator confirms sequential firing, then pulses link back to cells A and B.
- s11_grad_quality : Hex hops to Graduate; 2 similar-waveform cells collapse into 1 flagged GREEN group with RED mark; magnified time row compares recovery-time-spaced spikes vs repeated short-gap pairs bracketed in RED.
- s12_grad_limits  : 1 cell with shifting shape splits into 2 GREEN groups (RED mark); dish highlights 1 silent and 1 rare cell; zoom out to 3 independent seeded dishes showing recurring early-then-late pattern and dish 1 collapsing to "1 sample".
- s13_grad_enabled : Carried array/traces stay live while 2 schematic objects run computed signals: a traveling VIOLET retinal wave across a sheet and an evolving population rhythm trace on a lab-grown tissue blob.
- s14_close        : Corner badge expands into full HopLadder (here=3) with rungs filled on cue while right-half dish fires cells into live GREEN unit rows on a shared clock.
- s15_end          : Standard EndCard with exact endLine.
"""
import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ concept palette
CELL = TEAL        # "#3FB8C0"
ELEC = "#F59E42"   # ORANGE
SIG = "#B48CF2"    # VIOLET
UNIT = GREEN       # "#83C167"
WARN = RED         # "#FC6255"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ signal math
def atten(d, d0=0.45):
    """Inverse-distance extracellular amplitude decay."""
    return float(d0 / np.sqrt(d * d + d0 * d0))


def ext_spike_wave(t, t0, amp=1.0, width=0.055, shape="A"):
    """Schematic negative-going extracellular voltage deflection (not intracellular AP)."""
    dt = (t - t0) / width
    if shape == "A":
        return amp * (-np.exp(-0.5 * dt * dt) + 0.35 * np.exp(-0.5 * (dt - 1.55) ** 2))
    elif shape == "B":
        return amp * (0.28 * np.exp(-0.5 * (dt + 1.35) ** 2)
                      - 0.95 * np.exp(-0.5 * (dt / 1.35) ** 2)
                      + 0.42 * np.exp(-0.5 * (dt - 2.05) ** 2))
    else:  # "B2" slightly broadened/shifted waveform from same cell
        return amp * (0.10 * np.exp(-0.5 * (dt + 1.15) ** 2)
                      - 0.72 * np.exp(-0.5 * (dt / 1.65) ** 2)
                      + 0.56 * np.exp(-0.5 * (dt - 2.30) ** 2))


def pulse_env(t, t0, dur=0.55):
    """Smooth flash envelope [0, 1] peaking just after t0."""
    dt = t - t0
    if dt < 0 or dt > dur:
        return 0.0
    u = dt / dur
    return float(np.sin(np.pi * u) ** 0.7 * np.exp(-1.8 * u))


# ------------------------------------------------------------------ shared dataset (s06-s10)
T_SORT_MAX = 10.0
EVENTS_A = [1.2, 2.5, 3.9]
EVENTS_B = [6.3, 7.6, 9.0]
SORT_CELL_A = np.array([-0.52, 0.32])   # relative to dish radius
SORT_CELL_B = np.array([0.48, -0.34])
SORT_PADS = [
    np.array([-0.52, 0.08]),  # pad 1: close to A
    np.array([0.00, 0.00]),   # pad 2: middle, sees both A and B clearly
    np.array([0.48, -0.10]),  # pad 3: close to B
]
PAD_D_A = [float(np.linalg.norm(SORT_CELL_A - p)) for p in SORT_PADS]
PAD_D_B = [float(np.linalg.norm(SORT_CELL_B - p)) for p in SORT_PADS]
PAD_AMP_A = [atten(d, 0.42) for d in PAD_D_A]
PAD_AMP_B = [atten(d, 0.42) for d in PAD_D_B]


# ------------------------------------------------------------------ level badge helper
def level_badge(level_index):
    """Mini hop ladder inside x -6.3..-3.6, y 1.7..3.5. Same size and spot in every scene."""
    rx = -5.94
    half = 0.17
    yb = 1.94
    sp = 0.34
    rungs_y = [yb + i * sp for i in range(4)]

    rails = VGroup(
        Line([rx - half, yb - 0.12, 0], [rx - half, rungs_y[-1] + 0.18, 0], color=TEXT, stroke_width=3.0),
        Line([rx + half, yb - 0.12, 0], [rx + half, rungs_y[-1] + 0.18, 0], color=TEXT, stroke_width=3.0),
    )
    rungs = VGroup(*[
        Line([rx - half, y, 0], [rx + half, y, 0], color=TEXT, stroke_width=3.6)
        for y in rungs_y
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line([rx - half * 0.85, rungs_y[level_index], 0],
                     [rx + half * 0.85, rungs_y[level_index], 0],
                     color=GOLD, stroke_width=5.5)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.38)
    hx.move_to([rx, rungs_y[level_index] + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    fit(label, max_w=1.95)
    label.move_to([-5.62, 2.50, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_rung, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold_rung = gold_rung
    g.hex = hx
    g.label = label
    g.rx = rx
    g.rungs_y = rungs_y
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_level, run_time=0.65):
    """Hex hops up one rung with gold sliding up, label swap, and a single subtle pulse."""
    target_y = badge.rungs_y[new_level]
    new_hx_pos = np.array([badge.rx, target_y + badge.hex.height / 2 + 0.03, 0])
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_level], size=30, color=GOLD, weight=BOLD)
    fit(new_label, max_w=1.95)
    new_label.move_to([-5.62, 2.50, 0], aligned_edge=LEFT)

    scene.play(
        badge.hex.animate(path_arc=-0.95).move_to(new_hx_pos),
        badge.gold_rung.animate.move_to([badge.rx, target_y, 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
    )
    badge.remove(old_label)
    scene.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = new_level
    scene.play(badge.animate.scale(1.12), rate_func=there_and_back, run_time=0.22)


# ------------------------------------------------------------------ dish & cell builders
def make_neuron(pos, radius=0.14, seed=0, color=CELL, stroke_width=2.6):
    """Simple schematic neuron silhouette: cell body circle + 4 short radiating extensions."""
    rng = np.random.default_rng(seed)
    c = np.array([pos[0], pos[1], 0.0])
    body = Circle(radius=radius, color=color, stroke_width=stroke_width,
                  fill_color=color, fill_opacity=0.24).move_to(c)
    exts = VGroup()
    base_ang = rng.uniform(0, TAU)
    for k in range(4):
        ang = base_ang + k * (TAU / 4) + rng.uniform(-0.35, 0.35)
        length = radius * rng.uniform(1.4, 2.2)
        p0 = c + radius * np.array([np.cos(ang), np.sin(ang), 0.0])
        p1 = c + (radius + length * 0.55) * np.array([np.cos(ang + 0.14), np.sin(ang + 0.14), 0.0])
        p2 = c + (radius + length) * np.array([np.cos(ang - 0.06), np.sin(ang - 0.06), 0.0])
        ext = VMobject(stroke_color=color, stroke_width=max(1.8, stroke_width * 0.72), fill_opacity=0)
        ext.set_points_smoothly([p0, p1, p2])
        exts.add(ext)
    g = VGroup(exts, body)
    g.body = body
    g.center_pt = c
    return g


def make_dish_base(center=ORIGIN, radius=2.5, n_grid=4, pad_size=0.13, rim_color=GREY):
    """Circular culture dish rim + grid of ORANGE electrode pads."""
    c = np.array([center[0], center[1], 0.0])
    outer = Circle(radius=radius, color=rim_color, stroke_width=3.5,
                   fill_color="#161b26", fill_opacity=0.92).move_to(c)
    inner = Circle(radius=radius * 0.93, color=rim_color, stroke_width=1.4,
                   stroke_opacity=0.45, fill_opacity=0).move_to(c)
    pads = VGroup()
    pad_pts = []
    if n_grid > 1:
        span = radius * 0.96
        xs = np.linspace(-span / 2, span / 2, n_grid)
        ys = np.linspace(-span / 2, span / 2, n_grid)
        for y in ys[::-1]:
            for x in xs:
                p = c + np.array([x, y, 0.0])
                sq = Square(side_length=pad_size, color=ELEC, stroke_width=2.0,
                            fill_color=ELEC, fill_opacity=0.35).move_to(p)
                pads.add(sq)
                pad_pts.append(p)
    g = VGroup(outer, inner, pads)
    g.outer = outer
    g.pads = pads
    g.pad_pts = pad_pts
    g.center_pt = c
    g.radius = radius
    return g


def dish_cells_layout(center, radius, n_cells=12, seed=7):
    """Deterministic positions of nerve cells distributed inside a dish."""
    rng = np.random.default_rng(seed)
    c = np.array([center[0], center[1], 0.0])
    pts = []
    attempts = 0
    while len(pts) < n_cells and attempts < 800:
        attempts += 1
        r = radius * np.sqrt(rng.uniform(0.06, 0.68))
        th = rng.uniform(0, TAU)
        p = c + np.array([r * np.cos(th), r * np.sin(th), 0.0])
        if all(np.linalg.norm(p - q) > radius * 0.25 for q in pts):
            pts.append(p)
    return pts


def make_warning_mark(pos, size=0.26):
    """Small crisp RED warning triangle with exclamation mark."""
    tri = RegularPolygon(n=3, radius=size, color=WARN, stroke_width=2.8,
                         fill_color=WARN, fill_opacity=0.22).move_to(pos)
    ex = T("!", size=max(22, int(size * 92)), color=WARN, weight=BOLD).move_to(
        tri.get_center() + DOWN * size * 0.16
    )
    return VGroup(tri, ex)


def make_zoomed_sort_dish(center=(-4.05, -0.35, 0), radius=1.78):
    """Shared zoomed dish for s06, s07, s08, s09, s10, showing 2 cells (A, B) and 3 pads."""
    c = np.array(center, dtype=float)
    outer = Circle(radius=radius, color=GREY, stroke_width=3.2,
                   fill_color="#161b26", fill_opacity=0.92).move_to(c)
    inner = Circle(radius=radius * 0.92, color=GREY, stroke_width=1.2,
                   stroke_opacity=0.4, fill_opacity=0).move_to(c)

    pads = VGroup()
    pad_centers = []
    pad_labels = VGroup()
    for idx, rel in enumerate(SORT_PADS):
        p = c + np.array([rel[0] * radius, rel[1] * radius, 0.0])
        sq = Square(side_length=0.22, color=ELEC, stroke_width=2.4,
                    fill_color=ELEC, fill_opacity=0.42).move_to(p)
        pads.add(sq)
        pad_centers.append(p)
        lb = M(f"e{idx+1}", size=22, color=ELEC)
        if idx == 0:
            lb.next_to(sq, LEFT, buff=0.20)
        elif idx == 1:
            lb.next_to(sq, DOWN, buff=0.16)
        else:
            lb.next_to(sq, UP, buff=0.38)
        pad_labels.add(lb)

    pA = c + np.array([SORT_CELL_A[0] * radius, SORT_CELL_A[1] * radius, 0.0])
    pB = c + np.array([SORT_CELL_B[0] * radius, SORT_CELL_B[1] * radius, 0.0])
    cellA = make_neuron(pA, radius=0.18, seed=11, color=CELL)
    cellB = make_neuron(pB, radius=0.18, seed=23, color=CELL)
    labA = T("A", size=24, color=CELL, weight=BOLD).next_to(cellA.body, UP, buff=0.22)
    labB = T("B", size=24, color=CELL, weight=BOLD).next_to(cellB.body, DOWN, buff=0.26)

    g = VGroup(outer, inner, pads, pad_labels, cellA, cellB, labA, labB)
    g.outer = outer
    g.pads = pads
    g.pad_centers = pad_centers
    g.cellA = cellA
    g.cellB = cellB
    g.labA = labA
    g.labB = labB
    g.center_pt = c
    g.radius = radius
    return g


def make_unit_raster_group(x0=-0.75, x1=5.65, yA=0.45, yB=-0.65, y_axis=-1.65, show_counts=False):
    """Shared GREEN unit rows + horizontal time axis used in s07, s08, s09, s10."""
    def tx(t):
        return x0 + (t / T_SORT_MAX) * (x1 - x0)

    row_A_line = Line([x0, yA, 0], [x1, yA, 0], color=GREY, stroke_width=2.0, stroke_opacity=0.65)
    row_B_line = Line([x0, yB, 0], [x1, yB, 0], color=GREY, stroke_width=2.0, stroke_opacity=0.65)
    lab_A = T("unit A", size=26, color=UNIT, weight=BOLD).next_to([x0, yA, 0], LEFT, buff=0.22)
    lab_B = T("unit B", size=26, color=UNIT, weight=BOLD).next_to([x0, yB, 0], LEFT, buff=0.22)

    ticks_A = VGroup(*[
        Line([tx(t), yA - 0.24, 0], [tx(t), yA + 0.24, 0], color=UNIT, stroke_width=6.0)
        for t in EVENTS_A
    ])
    ticks_B = VGroup(*[
        Line([tx(t), yB - 0.24, 0], [tx(t), yB + 0.24, 0], color=UNIT, stroke_width=6.0)
        for t in EVENTS_B
    ])

    axis = Line([x0, y_axis, 0], [x1 + 0.18, y_axis, 0], color=TEXT, stroke_width=2.8)
    arrow_tip = Polygon(
        [x1 + 0.18, y_axis, 0],
        [x1 + 0.02, y_axis + 0.09, 0],
        [x1 + 0.02, y_axis - 0.09, 0],
        color=TEXT, fill_color=TEXT, fill_opacity=1.0, stroke_width=0
    )
    axis_lab = T("time", size=24, color=TEXT).next_to(axis, DOWN, buff=0.14)
    early_lab = T("earlier", size=22, color=TEXT).next_to([x0, y_axis, 0], DOWN, buff=0.14).align_to([x0, 0, 0], LEFT)
    late_lab = T("later", size=22, color=TEXT).next_to([x1, y_axis, 0], DOWN, buff=0.14).align_to([x1, 0, 0], RIGHT)

    g = VGroup(row_A_line, row_B_line, lab_A, lab_B, ticks_A, ticks_B,
               axis, arrow_tip, axis_lab, early_lab, late_lab)
    if show_counts:
        cnt_A = M(f"{len(EVENTS_A)} spikes", size=24, color=UNIT).next_to([x1, yA, 0], RIGHT, buff=0.18)
        cnt_B = M(f"{len(EVENTS_B)} spikes", size=24, color=UNIT).next_to([x1, yB, 0], RIGHT, buff=0.18)
        g.add(cnt_A, cnt_B)
        g.cnt_A = cnt_A
        g.cnt_B = cnt_B
    g.tx = tx
    g.yA, g.yB, g.y_axis = yA, yB, y_axis
    g.x0, g.x1 = x0, x1
    g.ticks_A, g.ticks_B = ticks_A, ticks_B
    g.lab_A, g.lab_B = lab_A, lab_B
    return g


# ================================================================== S00 HOOK
class S00G7Hook(SpokenScene):
    def construct(self):
        # Full-frame shallow culture dish (no level badge on hook per TASK.md)
        dish = make_dish_base(center=ORIGIN + DOWN * 0.1, radius=2.95, n_grid=4, pad_size=0.12)
        dish.pads.set_opacity(0.28)
        pts = dish_cells_layout(dish.center_pt, dish.radius, n_cells=12, seed=7)
        cells = VGroup(*[make_neuron(p, radius=0.16, seed=100 + i) for i, p in enumerate(pts)])

        # Deterministic firing schedule across the 8.9 s hook
        rng = np.random.default_rng(19)
        events = []
        for i in range(len(pts)):
            t1 = float(rng.uniform(0.2, 4.2))
            events.append((i, t1))
        # Coordinated simultaneous waves across the dish during the question (~4.9 s - 8.8 s)
        for wave_t in (5.05, 6.25, 7.45):
            for i in range(len(pts)):
                events.append((i, wave_t + float(rng.uniform(0.0, 0.22))))

        t_clk = ValueTracker(0.0)
        tag = scope_tag("schematic")

        # Dynamic violet flashes tied directly to t_clk and live scaled cell positions
        def mk_flashes():
            t = t_clk.get_value()
            fg = VGroup()
            for idx, te in events:
                e = pulse_env(t, te, dur=0.72)
                if e > 0.03:
                    c = cells[idx].body.get_center()
                    u = min(1.0, max(0.0, (t - te) / 0.72))
                    r = 0.14 + 0.42 * u
                    ring = Circle(radius=r, color=SIG, stroke_width=3.4 * e,
                                  stroke_opacity=e, fill_color=SIG, fill_opacity=0.28 * e).move_to(c)
                    glow = Dot(c, radius=0.11 + 0.05 * e, color=SIG, fill_opacity=0.92 * e)
                    fg.add(ring, glow)
            fg.set_z_index(10)
            return fg

        flashes = always_redraw(mk_flashes)
        flashes.set_z_index(10)
        title_hint = T("nerve cells in a dish", size=28, color=CELL).move_to([0, 3.25, 0])

        self.add(dish, cells, flashes, tag)
        self.play(FadeIn(title_hint, shift=DOWN * 0.1), t_clk.animate(rate_func=linear).set_value(0.9), run_time=0.9)

        self.at("tiny electrical signals")
        self.play(t_clk.animate(rate_func=linear).set_value(4.5), run_time=max(0.2, 4.5 - self.elapsed()))

        self.at("How can scientists")
        q_label = T("Record all cells at once?", size=34, color=GOLD, weight=BOLD).move_to([0, 3.25, 0])
        self.play(
            swap(title_hint, q_label, run_time=0.5),
            VGroup(dish, cells).animate.scale(0.84),
            t_clk.animate(rate_func=linear).set_value(5.6),
            run_time=0.9,
        )
        self.bring_to_front(flashes)
        # Keep dish and simultaneous signals running until end
        rem = self.narration_s - self.elapsed()
        if rem > 0.1:
            self.play(t_clk.animate(rate_func=linear).set_value(t_clk.get_value() + rem), run_time=rem)
        self.finish()


# ================================================================== S01 TITLE
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Multielectrode Arrays and High-Density Recording"


# ================================================================== S02 ARRAY ANALOGY
class S02G7Array(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")

        # Carried dish on the left
        dish = make_dish_base(center=[-2.75, -0.35, 0], radius=2.25, n_grid=4, pad_size=0.12)
        dish.pads.set_opacity(0.32)
        pts = dish_cells_layout(dish.center_pt, dish.radius, n_cells=10, seed=7)
        cells = VGroup(*[make_neuron(p, radius=0.13, seed=100 + i) for i, p in enumerate(pts)])

        # Schematic room floor plan at right
        room = RoundedRectangle(corner_radius=0.12, width=4.6, height=4.0,
                                color=GREY, stroke_width=2.8, fill_color="#141821", fill_opacity=0.85)
        room.move_to([3.35, -0.20, 0])
        room_lab = T("room analogy", size=24, color=TEXT).next_to(room, UP, buff=0.16)

        # Two speaker icons inside room
        spk1_pt = np.array([2.05, 0.90, 0.0])
        spk2_pt = np.array([4.65, -1.10, 0.0])

        def make_speaker(pos):
            body = Rectangle(width=0.22, height=0.34, color=TEXT, fill_color=TEXT, fill_opacity=0.85, stroke_width=1.5)
            cone = Polygon([0.11, 0.14, 0], [0.30, 0.28, 0], [0.30, -0.28, 0], [0.11, -0.14, 0],
                           color=TEXT, fill_color=TEXT, fill_opacity=0.65, stroke_width=1.5)
            return VGroup(body, cone).move_to(pos)

        spk1 = make_speaker(spk1_pt)
        spk2 = make_speaker(spk2_pt)

        # 4 ORANGE microphone icons
        mic_pts = [
            np.array([2.15, -0.80, 0.0]),
            np.array([3.35, 0.95, 0.0]),
            np.array([4.50, 0.80, 0.0]),
            np.array([3.45, -1.05, 0.0]),
        ]

        def make_mic(pos):
            head = Circle(radius=0.14, color=ELEC, stroke_width=2.5, fill_color=ELEC, fill_opacity=0.25)
            stem = Line(DOWN * 0.14, DOWN * 0.30, color=ELEC, stroke_width=2.8)
            base = Line(DL * 0.10 + DOWN * 0.20, DR * 0.10 + DOWN * 0.20, color=ELEC, stroke_width=2.8)
            return VGroup(head, stem, base).move_to(pos)

        mics = VGroup(*[make_mic(p) for p in mic_pts])
        mic_lab = T("microphone", size=24, color=ELEC).next_to(room, DOWN, buff=0.20)

        t_snd = ValueTracker(0.0)

        def mk_sound_rings():
            t = t_snd.get_value()
            g = VGroup()
            if t <= 0.01:
                return g
            for sp, t0 in ((spk1_pt, 0.0), (spk2_pt, 0.55)):
                dt = t - t0
                if dt > 0:
                    for k in range(3):
                        r = ((dt + k * 0.5) % 1.4) * 1.15
                        if 0.12 < r < 1.55:
                            op = max(0.0, 1.0 - r / 1.55) * 0.85
                            g.add(Circle(radius=r, color=TEXT, stroke_width=2.4, stroke_opacity=op).move_to(sp))
            # Mic response proportional to inverse distance to active speakers
            for mp in mic_pts:
                d1 = np.linalg.norm(mp - spk1_pt)
                d2 = np.linalg.norm(mp - spk2_pt)
                s = atten(d1, 0.85) * (0.5 + 0.5 * np.sin(t * 5.0)) + atten(d2, 0.85) * (0.5 + 0.5 * np.sin((t - 0.55) * 5.0))
                s = float(np.clip(s, 0.0, 1.0))
                g.add(Circle(radius=0.16 + 0.22 * s, color=ELEC, stroke_width=3.0 * s, stroke_opacity=s).move_to(mp))
            return g

        snd_fx = always_redraw(mk_sound_rings)

        self.add(badge, dish, cells, tag)
        mea_title = T("multielectrode array (MEA)", size=30, color=ELEC, weight=BOLD).move_to([0.9, 3.15, 0])
        self.play(FadeIn(mea_title, shift=DOWN * 0.1), run_time=0.5)

        self.at("set of microphones")
        self.play(Create(room), FadeIn(room_lab), FadeIn(spk1), FadeIn(spk2), FadeIn(mics), FadeIn(mic_lab), run_time=0.9)

        self.at("nearby sounds")
        self.add(snd_fx)
        self.play(t_snd.animate(rate_func=linear).set_value(3.0), run_time=2.6)

        self.at("Each electrode")
        elec_title = T("electrode", size=30, color=ELEC, weight=BOLD).move_to([0.9, 3.15, 0])
        target_pads = [dish.pad_pts[i] for i in (5, 6, 9, 10)]
        self.remove(snd_fx)
        self.play(
            swap(mea_title, elec_title, run_time=0.5),
            FadeOut(room), FadeOut(room_lab), FadeOut(spk1), FadeOut(spk2), FadeOut(mic_lab),
            *[mics[k].animate.scale(0.32).move_to(target_pads[k]) for k in range(4)],
            dish.pads.animate.set_opacity(1.0),
            run_time=1.0,
        )
        self.play(FadeOut(mics), run_time=0.25)

        # Shift dish toward center and fill frame while nearby cells fire onto pads
        dish_shift = RIGHT * 2.55
        self.play(
            VGroup(dish, cells).animate.shift(dish_shift).scale(1.16),
            run_time=0.85,
        )
        pad_label = T("electrode", size=26, color=ELEC, weight=BOLD).next_to(dish.outer, RIGHT, buff=0.35).shift(UP * 0.25)
        pad_ptr = Arrow(pad_label.get_left() + LEFT * 0.06, dish.pads[6].get_right() + RIGHT * 0.06,
                        color=ELEC, stroke_width=2.6, buff=0.04, max_tip_length_to_length_ratio=0.14)
        self.play(FadeIn(pad_label), GrowArrow(pad_ptr), run_time=0.35)

        t_cell = ValueTracker(0.0)
        fire_seq = [(1, 0.2), (4, 0.9), (7, 1.6), (2, 2.3), (5, 3.0), (8, 3.6)]

        def mk_dish_activity():
            t = t_cell.get_value()
            g = VGroup()
            for idx, te in fire_seq:
                e = pulse_env(t, te, dur=0.65)
                if e > 0.04:
                    cpos = cells[idx].body.get_center()
                    u = min(1.0, max(0.0, (t - te) / 0.65))
                    g.add(Circle(radius=0.14 + 0.42 * u,
                                 color=SIG, stroke_width=3.2 * e, stroke_opacity=e).move_to(cpos))
                    g.add(Dot(cpos, radius=0.11 + 0.04 * e, color=SIG, fill_opacity=0.85 * e))
                    # Nearest pads light up proportionally to atten(d)
                    for pad in dish.pads:
                        p = pad.get_center()
                        d = float(np.linalg.norm(cpos - p))
                        a = atten(d, 0.55) * e
                        if a > 0.30:
                            g.add(Square(side_length=max(0.18, pad.width + 0.04), color=SIG,
                                         fill_color=SIG, fill_opacity=min(0.92, a),
                                         stroke_width=0).move_to(p))
            return g

        act = always_redraw(mk_dish_activity)
        self.add(act)
        rem = self.narration_s - self.elapsed()
        if rem > 0.1:
            self.play(t_cell.animate(rate_func=linear).set_value(4.2), run_time=rem)
        self.finish()


# ================================================================== S03 PLACEMENT & PROBE
class S03HsPlacement(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")

        # Start with Grade 7 badge and hop to High school on "growing cells over"
        # Cross-section dish on the left/center
        cx = -1.65
        base_y = -1.55
        dish_w = 5.6
        medium_h = 2.65
        dish_base = Rectangle(width=dish_w, height=0.28, color=GREY,
                              fill_color="#2a303d", fill_opacity=0.95, stroke_width=2.5).move_to([cx, base_y, 0])
        medium = Rectangle(width=dish_w - 0.12, height=medium_h, color=CELL,
                           fill_color=CELL, fill_opacity=0.07, stroke_width=1.4, stroke_opacity=0.45).move_to(
            [cx, base_y + 0.14 + medium_h / 2, 0]
        )
        side_l = Line([cx - dish_w / 2, base_y - 0.14, 0], [cx - dish_w / 2, base_y + 0.14 + medium_h + 0.15, 0],
                      color=GREY, stroke_width=3.2)
        side_r = Line([cx + dish_w / 2, base_y - 0.14, 0], [cx + dish_w / 2, base_y + 0.14 + medium_h + 0.15, 0],
                      color=GREY, stroke_width=3.2)

        pad_xs = np.linspace(cx - 2.1, cx + 2.1, 5)
        pads = VGroup(*[
            Rectangle(width=0.52, height=0.14, color=ELEC, fill_color=ELEC,
                      fill_opacity=0.85, stroke_width=1.8).move_to([x, base_y + 0.16, 0])
            for x in pad_xs
        ])
        med_lab = T("culture medium", size=24, color=CELL).move_to([cx + 1.35, base_y + 2.40, 0])
        pad_lab = T("electrodes", size=24, color=ELEC).move_to([cx, base_y - 1.12, 0])

        # Cells suspended above pads (cell 1 directly over pad 1 fires strongly)
        cell_pts = [
            np.array([pad_xs[1], base_y + 0.62, 0.0]),
            np.array([pad_xs[3] - 0.18, base_y + 1.30, 0.0]),
            np.array([pad_xs[0] + 0.12, base_y + 1.05, 0.0]),
            np.array([pad_xs[4] - 0.10, base_y + 0.78, 0.0]),
        ]
        cells = VGroup(*[make_neuron(p, radius=0.16, seed=30 + i) for i, p in enumerate(cell_pts)])

        self.add(badge, dish_base, medium, side_l, side_r, pads, cells, pad_lab, tag)

        # Hop badge on exact TASK.md cue
        self.at("growing cells over")
        hop_badge(self, badge, 1, run_time=0.65)
        self.play(FadeIn(med_lab), run_time=0.4)

        # Pulse from cell 0 directly above pad 1 showing computed distance decay
        t_pulse = ValueTracker(0.0)
        src = cell_pts[0]

        def mk_decay_fx():
            t = t_pulse.get_value()
            g = VGroup()
            if t <= 0.01:
                return g
            # Expanding wave from firing cell (skip tiny modulo-zero speck)
            r = (t % 1.4) * 1.9
            if r > 0.22:
                op = min(1.0, (r - 0.22) / 0.25) * max(0.0, 1.0 - r / 2.65) * 0.85
                g.add(Circle(radius=r, color=SIG, stroke_width=3.2, stroke_opacity=op).move_to(src))
            # Bars below each pad showing computed relative signal strength atten(d)
            for idx, x in enumerate(pad_xs):
                d = float(np.linalg.norm(src - np.array([x, base_y + 0.16, 0.0])))
                amp = atten(d, 0.55)
                h = amp * 0.68 * min(1.0, (t % 1.4) / 0.35 + 0.15)
                if h > 0.04:
                    bar = Rectangle(width=0.30, height=h, color=SIG, fill_color=SIG,
                                    fill_opacity=0.82, stroke_width=1.2).move_to(
                        [x, base_y - 0.18 - h / 2, 0]
                    )
                    g.add(bar)
            return g

        decay_fx = always_redraw(mk_decay_fx)
        self.at("signals fade quickly")
        fade_note = T("signal fades with distance", size=26, color=SIG).move_to([cx, base_y - 1.60, 0])
        self.add(decay_fx)
        self.play(FadeIn(fade_note, shift=UP * 0.08),
                  t_pulse.animate(rate_func=linear).set_value(2.8),
                  run_time=2.6)

        # Tissue slab + thin probe inset on the right
        self.at("Thin probes")
        slab_c = np.array([3.95, -0.35, 0.0])
        slab = RoundedRectangle(corner_radius=0.14, width=3.5, height=3.8,
                                color=CELL, stroke_width=2.6, fill_color=CELL, fill_opacity=0.11).move_to(slab_c)
        slab_lab = T("neural tissue", size=24, color=CELL).next_to(slab, DOWN, buff=0.16)

        # Cells at different depths in slab
        depth_cells_pts = [
            slab_c + np.array([-0.75, 1.05, 0.0]),
            slab_c + np.array([0.72, 0.25, 0.0]),
            slab_c + np.array([-0.68, -0.65, 0.0]),
            slab_c + np.array([0.78, -1.25, 0.0]),
        ]
        depth_cells = VGroup(*[make_neuron(p, radius=0.13, seed=50 + i) for i, p in enumerate(depth_cells_pts)])

        # Probe shaft with 8 closely spaced ORANGE pads
        shaft = Rectangle(width=0.18, height=3.2, color=GREY, fill_color="#404856",
                          fill_opacity=0.95, stroke_width=2.0)
        probe_pads = VGroup(*[
            Rectangle(width=0.14, height=0.14, color=ELEC, fill_color=ELEC,
                      fill_opacity=0.95, stroke_width=0.8).move_to([0, y, 0])
            for y in np.linspace(-1.35, 1.05, 8)
        ])
        probe = VGroup(shaft, probe_pads).move_to(slab_c + UP * 2.15)
        probe_lab = T("probe", size=26, color=ELEC, weight=BOLD).next_to(slab, UP, buff=0.18).shift(LEFT * 0.9)

        self.play(
            FadeIn(slab), FadeIn(slab_lab), FadeIn(depth_cells),
            FadeIn(probe), FadeIn(probe_lab),
            run_time=0.7,
        )
        self.play(probe.animate.move_to(slab_c + UP * 0.35), run_time=1.3)

        t_pr = ValueTracker(0.0)
        pr_events = [(0, 0.15), (1, 0.75), (2, 1.35), (3, 1.95)]

        def mk_probe_fx():
            t = t_pr.get_value()
            g = VGroup()
            for idx, te in pr_events:
                e = pulse_env(t, te, dur=0.78)
                if e > 0.04:
                    p = depth_cells_pts[idx]
                    u = min(1.0, max(0.0, (t - te) / 0.78))
                    g.add(Circle(radius=0.14 + 0.40 * u,
                                 color=SIG, stroke_width=3.0 * e, stroke_opacity=e).move_to(p))
                    g.add(Dot(p, radius=0.10 + 0.04 * e, color=SIG, fill_opacity=0.85 * e))
                    for pp in probe_pads:
                        pc = pp.get_center()
                        d = float(np.linalg.norm(p - pc))
                        if d < 1.35:
                            amp = min(1.0, atten(d, 0.55) * e * 1.65)
                            g.add(Rectangle(width=0.20, height=0.20, color=SIG, fill_color=SIG,
                                            fill_opacity=min(0.96, amp), stroke_width=1.4,
                                            stroke_opacity=min(1.0, amp)).move_to(pc))
                            # Small horizontal violet deflection beside each active pad
                            def_dir = -1.0 if p[0] < pc[0] else 1.0
                            def_len = 0.14 + 0.42 * amp
                            pts_d = [
                                [pc[0] + def_dir * 0.11, pc[1], 0.0],
                                [pc[0] + def_dir * (0.11 + def_len * 0.45), pc[1] - 0.11 * amp, 0.0],
                                [pc[0] + def_dir * (0.11 + def_len * 0.78), pc[1] + 0.05 * amp, 0.0],
                                [pc[0] + def_dir * (0.11 + def_len), pc[1], 0.0],
                            ]
                            wv = VMobject(stroke_color=SIG, stroke_width=2.8, stroke_opacity=min(1.0, amp), fill_opacity=0)
                            wv.set_points_smoothly(pts_d)
                            g.add(wv)
            return g

        pr_fx = always_redraw(mk_probe_fx)
        self.add(pr_fx)
        rem = self.narration_s - self.elapsed()
        if rem > 0.1:
            self.play(
                t_pr.animate(rate_func=linear).set_value(2.8),
                t_pulse.animate(rate_func=linear).set_value(5.4),
                run_time=rem,
            )
        self.finish()


# ================================================================== S04 SPIKE & SHARED CLOCK
class S04HsSpike(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Dish on left: 4 distinct pads wired cleanly with no pad crossings or shared bus
        dish = make_dish_base(center=[-3.95, -0.35, 0], radius=1.82, n_grid=3, pad_size=0.16)
        sel_idxs = [2, 5, 4, 8]
        sel_pts = [dish.pad_pts[i] for i in sel_idxs]
        sel_marks = VGroup(*[
            Square(side_length=0.22, color=ELEC, stroke_width=2.6, fill_color=ELEC, fill_opacity=0.65).move_to(p)
            for p in sel_pts
        ])
        # Neurons placed near selected pads
        n_pts = [
            dish.pad_pts[2] + np.array([-0.42, 0.34, 0.0]),
            dish.pad_pts[5] + np.array([-0.30, 0.32, 0.0]),
            dish.pad_pts[4] + np.array([-0.42, -0.25, 0.0]),
            dish.pad_pts[8] + np.array([-0.42, -0.22, 0.0]),
        ]
        cells = VGroup(*[make_neuron(p, radius=0.15, seed=70 + i) for i, p in enumerate(n_pts)])
        cell_shapes = ["A", "B", "B2", "A"]
        cell_widths = [0.10, 0.13, 0.16, 0.075]

        # 4 scrolling trace rows on right with non-crossing, pad-clear routing
        tx0, tx1 = -0.35, 6.05
        row_ys = [1.55, 0.50, -0.55, -1.60]
        leads = VGroup()
        routes = [
            # Trace 0 <- pad 2 (row 0, col 2)
            [sel_pts[0], [-1.65, sel_pts[0][1], 0], [-1.65, row_ys[0], 0], [tx0, row_ys[0], 0]],
            # Trace 1 <- pad 5 (row 1, col 2)
            [sel_pts[1], [-1.40, sel_pts[1][1], 0], [-1.40, row_ys[1], 0], [tx0, row_ys[1], 0]],
            # Trace 2 <- pad 4 (row 1, col 1): jog down between rows 1 and 2 to avoid pad 5
            [sel_pts[2], [sel_pts[2][0], sel_pts[2][1] - 0.41, 0],
             [-1.15, sel_pts[2][1] - 0.41, 0], [-1.15, row_ys[2], 0], [tx0, row_ys[2], 0]],
            # Trace 3 <- pad 8 (row 2, col 2)
            [sel_pts[3], [-0.90, sel_pts[3][1], 0], [-0.90, row_ys[3], 0], [tx0, row_ys[3], 0]],
        ]
        for rpts in routes:
            ln = VMobject(stroke_color=ELEC, stroke_width=2.2, stroke_opacity=0.88)
            ln.set_points_as_corners(rpts)
            leads.add(ln)

        # Shared spike events (t_event, cell_idx); includes simultaneous pairs at 6.8 and 11.5
        ev_list = [
            (0.9, 0), (1.7, 1), (2.7, 2), (3.5, 0), (4.2, 3),
            (4.9, 1), (5.6, 3), (6.5, 2), (6.8, 0), (6.8, 2),
            (7.6, 1), (8.4, 0), (9.3, 3), (10.3, 2), (11.5, 0), (11.5, 3),
            (12.6, 1), (13.6, 2), (14.4, 0),
        ]
        t_label_ev = 6.8   # simultaneous event on row 0 (and row 2) tracked by 'spike' label
        t_sim_ev = 11.5    # simultaneous pair tracked by GOLD alignment guide
        win_w = 5.5
        t_clk = ValueTracker(2.0)

        def trace_y(row_i, t_val):
            s = 0.0
            p = sel_pts[row_i]
            for te, ci in ev_list:
                d = float(np.linalg.norm(n_pts[ci] - p))
                amp = atten(d, 0.52)
                if amp > 0.25:
                    s += ext_spike_wave(t_val, te, amp=amp * 0.56,
                                        width=cell_widths[ci], shape=cell_shapes[ci])
            return s

        def x_of(t_val, t_now):
            return tx0 + (t_val - (t_now - win_w)) / win_w * (tx1 - tx0)

        def mk_traces():
            t_now = t_clk.get_value()
            ts = np.linspace(t_now - win_w, t_now, 150)
            g = VGroup()
            for r_i, ry in enumerate(row_ys):
                pts_line = [[x_of(t_val, t_now), ry + trace_y(r_i, t_val), 0.0] for t_val in ts]
                m = VMobject(stroke_color=SIG, stroke_width=3.0, fill_opacity=0)
                m.set_points_as_corners(pts_line)
                g.add(m)
            # Flash firing cells and their nearby selected pads
            for te, ci in ev_list:
                e = pulse_env(t_now, te, dur=0.58)
                if e > 0.05:
                    cp = cells[ci].body.get_center()
                    u = min(1.0, max(0.0, (t_now - te) / 0.58))
                    g.add(Circle(radius=0.16 + 0.30 * u,
                                 color=SIG, stroke_width=3.0 * e, stroke_opacity=e).move_to(cp))
                    g.add(Dot(cp, radius=0.11 + 0.04 * e, color=SIG, fill_opacity=0.88 * e))
                    for sp in sel_pts:
                        if float(np.linalg.norm(cp - sp)) < 1.15:
                            g.add(Square(side_length=0.22, color=SIG, fill_color=SIG,
                                         fill_opacity=min(0.9, e), stroke_width=0).move_to(sp))
            return g

        traces = always_redraw(mk_traces)

        self.add(badge, dish, sel_marks, cells, leads, traces, tag)
        # Keep scrolling smoothly all the way to "called a spike" (7.76s) with no freeze
        t_spike_cue = 7.76
        self.play(t_clk.animate(rate_func=linear).set_value(t_spike_cue),
                  run_time=max(0.2, t_spike_cue - self.elapsed()))
        self.at("called a spike")

        # Moving 'spike' label + arrow that rides along with the actual trough at t_label_ev
        def mk_spike_tracker():
            t_now = t_clk.get_value()
            sx = x_of(t_label_ev, t_now)
            if sx < tx0 + 0.35 or sx > tx1 - 0.35:
                return VGroup()
            sy = row_ys[0] + trace_y(0, t_label_ev)
            lbl = T("spike", size=28, color=SIG, weight=BOLD).move_to([sx, row_ys[0] + 0.78, 0])
            arr = Arrow([sx, row_ys[0] + 0.52, 0], [sx, sy + 0.08, 0],
                        color=SIG, stroke_width=2.8, buff=0.02, max_tip_length_to_length_ratio=0.30)
            return VGroup(lbl, arr)

        spike_tracker = always_redraw(mk_spike_tracker)
        self.add(spike_tracker)
        self.play(t_clk.animate(rate_func=linear).set_value(10.12),
                  run_time=max(0.2, 10.12 - self.elapsed()))

        self.at("share a clock")
        axis_y = -2.35
        time_axis = Line([tx0, axis_y, 0], [tx1 + 0.2, axis_y, 0], color=TEXT, stroke_width=3.0)
        time_tip = Polygon([tx1 + 0.2, axis_y, 0], [tx1 + 0.02, axis_y + 0.09, 0],
                           [tx1 + 0.02, axis_y - 0.09, 0], color=TEXT, fill_color=TEXT, fill_opacity=1, stroke_width=0)
        time_lab = T("time", size=26, color=TEXT).next_to(time_axis, DOWN, buff=0.14)
        self.remove(spike_tracker)
        self.play(Create(time_axis), FadeIn(time_tip), FadeIn(time_lab),
                  t_clk.animate(rate_func=linear).set_value(12.06),
                  run_time=max(0.2, 12.06 - self.elapsed()))

        self.at("compare the timing")
        # Vertical GOLD dashed guide tracks the simultaneous pair at t_sim_ev as it scrolls
        def mk_sim_guide():
            t_now = t_clk.get_value()
            gx = x_of(t_sim_ev, t_now)
            if gx < tx0 + 0.05 or gx > tx1 - 0.05:
                return VGroup()
            return DashedLine([gx, 2.05, 0], [gx, axis_y, 0], color=GOLD, stroke_width=3.2)

        vguide = always_redraw(mk_sim_guide)
        self.add(vguide)
        rem = self.narration_s - self.elapsed()
        if rem > 0.1:
            self.play(t_clk.animate(rate_func=linear).set_value(self.narration_s), run_time=rem)
        self.finish()


# ================================================================== S05 USES
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Background carried dish and softly scrolling traces
        dish = make_dish_base(center=[-3.95, -0.35, 0], radius=1.82, n_grid=3, pad_size=0.16)
        row_ys = [1.55, 0.50, -0.55, -1.60]
        t_clk = ValueTracker(0.0)

        def mk_bg_traces():
            t = t_clk.get_value()
            ts = np.linspace(t, t + 5.5, 100)
            g = VGroup()
            for idx, ry in enumerate(row_ys):
                pts_line = [[ -0.35 + (u - t) / 5.5 * 6.4,
                              ry + 0.30 * ext_spike_wave(u % 2.4, 0.8 + 0.45 * idx, width=0.09), 0.0]
                            for u in ts]
                m = VMobject(stroke_color=SIG, stroke_width=2.2, stroke_opacity=0.35, fill_opacity=0)
                m.set_points_as_corners(pts_line)
                g.add(m)
            return g

        bg_traces = always_redraw(mk_bg_traces)
        dish.set_opacity(0.22)

        self.add(badge, dish, bg_traces, tag)

        # 3 small schematic objects with clean dark backing pills, no people
        def _wrap_card(pic, text):
            lbl = T(text, size=24, color=TEXT, weight=BOLD).next_to(pic, DOWN, buff=0.18)
            content = VGroup(pic, lbl)
            bg = RoundedRectangle(corner_radius=0.16, width=content.width + 0.44, height=content.height + 0.38,
                                  color=GREY, stroke_width=1.6, stroke_opacity=0.45,
                                  fill_color=BG, fill_opacity=0.92).move_to(content)
            return VGroup(bg, content)

        def make_neuro_icon():
            grid = VGroup(*[
                Rectangle(width=1.45, height=0.22, color=SIG, stroke_width=1.6, fill_opacity=0.08)
                for _ in range(3)
            ]).arrange(DOWN, buff=0.10)
            for i, box in enumerate(grid):
                pts_w = [box.get_left() + RIGHT * (0.12 + k * 0.14) + UP * (0.06 if (k + i) % 3 == 0 else -0.05 if (k + i) % 3 == 1 else 0.0)
                         for k in range(9)]
                w = VMobject(stroke_color=SIG, stroke_width=2.2).set_points_as_corners(pts_w)
                grid.add(w)
            return _wrap_card(grid, "neuroscientist")

        def make_pharm_icon():
            vial = RoundedRectangle(corner_radius=0.08, width=0.48, height=0.82,
                                    color=TEXT, stroke_width=2.4, fill_color=CELL, fill_opacity=0.25)
            cap = Rectangle(width=0.34, height=0.16, color=GOLD, fill_color=GOLD, fill_opacity=0.85, stroke_width=0).next_to(vial, UP, buff=0.02)
            mini_dish = Circle(radius=0.36, color=ELEC, stroke_width=2.4, fill_color="#161b26", fill_opacity=0.9).next_to(vial, RIGHT, buff=0.24)
            dots = VGroup(*[Dot(mini_dish.get_center() + np.array([dx, dy, 0]), radius=0.04, color=ELEC)
                            for dx in (-0.12, 0.12) for dy in (-0.12, 0.12)])
            pic = VGroup(vial, cap, mini_dish, dots)
            return _wrap_card(pic, "pharmacologist")

        def make_eng_icon():
            well = RoundedRectangle(corner_radius=0.14, width=1.15, height=0.82,
                                    color=CELL, stroke_width=2.4, fill_color=CELL, fill_opacity=0.22)
            bars = VGroup(*[
                Line(well.get_bottom() + RIGHT * dx + UP * 0.02, well.get_bottom() + RIGHT * dx + UP * 0.34,
                     color=ELEC, stroke_width=4.0)
                for dx in (-0.30, 0.0, 0.30)
            ])
            pic = VGroup(well, bars)
            return _wrap_card(pic, "tissue engineer")

        ic1 = make_neuro_icon().move_to([-3.85, -0.15, 0])
        ic2 = make_pharm_icon().move_to([0.0, -0.15, 0])
        ic3 = make_eng_icon().move_to([3.85, -0.15, 0])

        self.at("Neuroscientists")
        self.play(FadeIn(ic1, scale=0.9), t_clk.animate(rate_func=linear).set_value(0.8), run_time=0.55)
        self.play(t_clk.animate(rate_func=linear).set_value(2.6), run_time=max(0.1, self.t_of("pharmacologists") - 0.2 - self.elapsed()))

        self.at("pharmacologists")
        self.play(FadeIn(ic2, scale=0.9), t_clk.animate(rate_func=linear).set_value(3.4), run_time=0.55)
        self.play(t_clk.animate(rate_func=linear).set_value(5.6), run_time=max(0.1, self.t_of("tissue engineers") - 0.2 - self.elapsed()))

        self.at("tissue engineers")
        self.play(FadeIn(ic3, scale=0.9), t_clk.animate(rate_func=linear).set_value(6.5), run_time=0.55)
        hold_t = max(0.2, self.narration_s - 0.7 - self.elapsed())
        self.play(t_clk.animate(rate_func=linear).set_value(t_clk.get_value() + hold_t), run_time=hold_t)
        self.play(FadeOut(ic1), FadeOut(ic2), FadeOut(ic3), run_time=0.45)
        self.finish()


# ================================================================== S06 SPIKE SORTING
class S06ColSort(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        dish = make_zoomed_sort_dish()

        tx0, tx1 = -0.75, 5.65
        row_ys = [1.55, 0.45, -0.65]
        axis_y = -1.65

        # Leads from 3 pads routed cleanly with zero pad crossings or shared bus
        leads = VGroup()
        pad_row_labs = VGroup(*[
            M(f"e{i+1}", size=22, color=ELEC).next_to([tx0, ry, 0], LEFT, buff=0.16)
            for i, ry in enumerate(row_ys)
        ])
        p1, p2, p3 = dish.pad_centers
        sort_routes = [
            # e1 -> top trace: exit right edge, rise clear of cell A & pads e2/e3
            [[p1[0] + 0.11, p1[1], 0], [-4.45, p1[1], 0], [-4.45, row_ys[0], 0], [pad_row_labs[0].get_left()[0] - 0.10, row_ys[0], 0]],
            # e2 -> mid trace: exit right edge, rise between e2 and e3 to row 1
            [[p2[0] + 0.11, p2[1], 0], [-3.65, p2[1], 0], [-3.65, row_ys[1], 0], [pad_row_labs[1].get_left()[0] - 0.10, row_ys[1], 0]],
            # e3 -> bottom trace: exit right edge straight out and drop to row 2
            [[p3[0] + 0.11, p3[1], 0], [-2.05, p3[1], 0], [-2.05, row_ys[2], 0], [pad_row_labs[2].get_left()[0] - 0.10, row_ys[2], 0]],
        ]
        for rpts in sort_routes:
            ln = VMobject(stroke_color=ELEC, stroke_width=2.0, stroke_opacity=0.80)
            ln.set_points_as_corners(rpts)
            leads.add(ln)

        axis = Line([tx0, axis_y, 0], [tx1 + 0.18, axis_y, 0], color=TEXT, stroke_width=2.6)
        axis_tip = Polygon([tx1 + 0.18, axis_y, 0], [tx1 + 0.02, axis_y + 0.09, 0],
                           [tx1 + 0.02, axis_y - 0.09, 0], color=TEXT, fill_color=TEXT, fill_opacity=1, stroke_width=0)
        axis_lab = T("time", size=24, color=TEXT).next_to(axis, DOWN, buff=0.14)

        def tx(t):
            return tx0 + (t / T_SORT_MAX) * (tx1 - tx0)

        def sig_val(pad_i, t):
            s = 0.0
            for te in EVENTS_A:
                s += ext_spike_wave(t, te, amp=PAD_AMP_A[pad_i] * 0.62, width=0.14, shape="A")
            for te in EVENTS_B:
                s += ext_spike_wave(t, te, amp=PAD_AMP_B[pad_i] * 0.62, width=0.15, shape="B")
            return s

        t_scan = ValueTracker(0.0)

        def mk_scan_traces():
            tc = t_scan.get_value()
            g = VGroup()
            if tc <= 0.05:
                return g
            ts = np.linspace(0, tc, max(12, int(28 * tc)))
            for p_i, ry in enumerate(row_ys):
                pts_l = [[tx(u), ry + sig_val(p_i, u), 0.0] for u in ts]
                m = VMobject(stroke_color=SIG, stroke_width=2.8, fill_opacity=0)
                m.set_points_as_corners(pts_l)
                g.add(m)
            # Cell flash at current scan time
            for te in EVENTS_A:
                e = pulse_env(tc, te, dur=0.55)
                if e > 0.05:
                    g.add(Circle(radius=0.22 + 0.25 * (1 - e), color=SIG, stroke_width=3.0 * e,
                                 stroke_opacity=e).move_to(dish.cellA.center_pt))
            for te in EVENTS_B:
                e = pulse_env(tc, te, dur=0.55)
                if e > 0.05:
                    g.add(Circle(radius=0.22 + 0.25 * (1 - e), color=SIG, stroke_width=3.0 * e,
                                 stroke_opacity=e).move_to(dish.cellB.center_pt))
            return g

        scan_traces = always_redraw(mk_scan_traces)
        self.add(badge, dish, leads, pad_row_labs, axis, axis_tip, axis_lab, scan_traces, tag)

        # Hop badge on exact TASK.md cue
        self.at("one electrode can")
        hop_badge(self, badge, 2, run_time=0.65)
        self.play(t_scan.animate(rate_func=linear).set_value(5.0), run_time=3.0)
        self.play(t_scan.animate(rate_func=linear).set_value(T_SORT_MAX), run_time=2.8)

        # Highlight e2 detecting both shapes
        e2_box = RoundedRectangle(corner_radius=0.10, width=tx1 - tx0 + 0.12, height=0.82,
                                  color=GOLD, stroke_width=2.4, fill_opacity=0).move_to([(tx0 + tx1) / 2, row_ys[1], 0])
        self.play(Create(e2_box), run_time=0.5)
        self.play(FadeOut(e2_box), run_time=0.35)

        self.at("groups spikes")
        # Group the 3 events of A and 3 events of B across all 3 pads with GREEN outlines
        box_A = RoundedRectangle(corner_radius=0.14, width=tx(4.35) - tx(0.75), height=3.12,
                                 color=UNIT, stroke_width=3.4, fill_color=UNIT, fill_opacity=0.07).move_to(
            [(tx(0.75) + tx(4.35)) / 2, 0.45, 0]
        )
        box_B = RoundedRectangle(corner_radius=0.14, width=tx(9.55) - tx(5.85), height=3.12,
                                 color=UNIT, stroke_width=3.4, fill_color=UNIT, fill_opacity=0.07).move_to(
            [(tx(5.85) + tx(9.55)) / 2, 0.45, 0]
        )
        grp_lab_A = T("group A (3 events)", size=24, color=UNIT, weight=BOLD).next_to(box_A, UP, buff=0.14)
        grp_lab_B = T("group B (3 events)", size=24, color=UNIT, weight=BOLD).next_to(box_B, UP, buff=0.14)
        self.play(Create(box_A), FadeIn(grp_lab_A), run_time=0.9)
        self.play(Create(box_B), FadeIn(grp_lab_B), run_time=0.9)
        self.finish()


# ================================================================== S07 UNITS & RASTER ROWS
class S07ColUnits(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        dish = make_zoomed_sort_dish()

        tx0, tx1 = -0.75, 5.65
        row_ys = [1.55, 0.65, -0.25]
        axis_y = -2.25

        def tx(t):
            return tx0 + (t / T_SORT_MAX) * (tx1 - tx0)

        def sig_val(pad_i, t):
            s = 0.0
            for te in EVENTS_A:
                s += ext_spike_wave(t, te, amp=PAD_AMP_A[pad_i] * 0.46, width=0.14, shape="A")
            for te in EVENTS_B:
                s += ext_spike_wave(t, te, amp=PAD_AMP_B[pad_i] * 0.46, width=0.15, shape="B")
            return s

        ts = np.linspace(0, T_SORT_MAX, 240)
        raw_traces = VGroup(*[
            VMobject(stroke_color=SIG, stroke_width=2.4, fill_opacity=0).set_points_as_corners(
                [[tx(u), ry + sig_val(i, u), 0.0] for u in ts]
            )
            for i, ry in enumerate(row_ys)
        ])

        box_A = RoundedRectangle(corner_radius=0.14, width=tx(4.35) - tx(0.75), height=2.42,
                                 color=UNIT, stroke_width=3.2, fill_color=UNIT, fill_opacity=0.07).move_to(
            [(tx(0.75) + tx(4.35)) / 2, 0.65, 0]
        )
        box_B = RoundedRectangle(corner_radius=0.14, width=tx(9.55) - tx(5.85), height=2.42,
                                 color=UNIT, stroke_width=3.2, fill_color=UNIT, fill_opacity=0.07).move_to(
            [(tx(5.85) + tx(9.55)) / 2, 0.65, 0]
        )
        old_gA = T("group A", size=24, color=UNIT, weight=BOLD).next_to(box_A, UP, buff=0.14)
        old_gB = T("group B", size=24, color=UNIT, weight=BOLD).next_to(box_B, UP, buff=0.14)

        self.add(badge, dish, raw_traces, box_A, box_B, old_gA, old_gB, tag)

        self.at("spike sorting")
        ss_title = T("spike sorting", size=30, color=UNIT, weight=BOLD).move_to([2.45, 2.95, 0])
        self.play(FadeIn(ss_title, shift=DOWN * 0.1), run_time=0.5)

        self.at("called a unit")
        uA_lab = T("unit A", size=26, color=UNIT, weight=BOLD).next_to(box_A, UP, buff=0.14)
        uB_lab = T("unit B", size=26, color=UNIT, weight=BOLD).next_to(box_B, UP, buff=0.14)
        link_A = DashedLine(box_A.get_left(), dish.cellA.body.get_right() + RIGHT * 0.08, color=UNIT, stroke_width=2.4)
        link_B = DashedLine(box_B.get_bottom() + LEFT * 0.5, dish.cellB.body.get_right() + RIGHT * 0.08, color=UNIT, stroke_width=2.4)
        self.play(
            swap(old_gA, uA_lab, run_time=0.5),
            swap(old_gB, uB_lab, run_time=0.5),
            Create(link_A), Create(link_B),
            run_time=0.85,
        )

        self.at("separate row")
        raster = make_unit_raster_group(x0=tx0, x1=tx1, yA=-0.95, yB=-1.60, y_axis=axis_y, show_counts=False)
        self.play(
            FadeOut(link_A), FadeOut(link_B), FadeOut(ss_title),
            FadeIn(raster[0]), FadeIn(raster[1]), FadeIn(raster[2]), FadeIn(raster[3]),
            FadeIn(raster[6]), FadeIn(raster[7]), FadeIn(raster[8]), FadeIn(raster[9]), FadeIn(raster[10]),
            run_time=0.7,
        )

        # Drop vertical guides from original event times straight down to unit ticks
        for idx, te in enumerate(EVENTS_A):
            gline = DashedLine([tx(te), 1.55, 0], [tx(te), raster.yA, 0], color=GOLD, stroke_width=2.0)
            self.play(Create(gline), FadeIn(raster.ticks_A[idx], scale=1.2), run_time=0.32)
            self.play(FadeOut(gline), run_time=0.12)
        for idx, te in enumerate(EVENTS_B):
            gline = DashedLine([tx(te), 1.55, 0], [tx(te), raster.yB, 0], color=GOLD, stroke_width=2.0)
            self.play(Create(gline), FadeIn(raster.ticks_B[idx], scale=1.2), run_time=0.32)
            self.play(FadeOut(gline), run_time=0.12)

        # Remove raw traces and waveform boxes once both rows are complete; move rows cleanly into center band
        self.play(
            FadeOut(raw_traces), FadeOut(box_A), FadeOut(box_B), FadeOut(uA_lab), FadeOut(uB_lab),
            raster.animate.shift(UP * 1.15),
            run_time=0.9,
        )
        self.finish()


# ================================================================== S08 PREDICT
class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        dish = make_zoomed_sort_dish()
        raster = make_unit_raster_group(x0=-0.75, x1=5.05, yA=0.20, yB=-0.45, y_axis=-1.10, show_counts=True)
        raster.cnt_A.set_opacity(0)
        raster.cnt_B.set_opacity(0)
        q_card = question_card("Do their cells appear to fire together?", y=-2.85, size=32, color=GOLD)

        self.add(badge, dish, raster, tag)

        self.at("three spikes each")
        # Highlight Unit A ticks then Unit B ticks
        for tk in raster.ticks_A:
            self.play(tk.animate.scale(1.4).set_color(GOLD), rate_func=there_and_back, run_time=0.25)
        self.play(raster.cnt_A.animate.set_opacity(1.0), run_time=0.3)
        for tk in raster.ticks_B:
            self.play(tk.animate.scale(1.4).set_color(GOLD), rate_func=there_and_back, run_time=0.25)
        self.play(raster.cnt_B.animate.set_opacity(1.0), run_time=0.3)

        self.at("Do their cells")
        self.play(FadeIn(q_card, shift=UP * 0.1), run_time=0.6)
        self.finish()


# ================================================================== S09 PAUSE
class S09Pause(PredictPause):
    QUESTION = "Do their cells appear to fire together?"
    CARD = {"y": -2.85, "size": 32, "color": GOLD}
    RING_AT = (5.85, -2.55, 0)
    SECONDS = 4.5

    def backdrop(self):
        dish = make_zoomed_sort_dish()
        raster = make_unit_raster_group(x0=-0.75, x1=5.05, yA=0.20, yB=-0.45, y_axis=-1.10, show_counts=True)
        tag = scope_tag("schematic")
        return VGroup(dish, raster, tag)


# ================================================================== S10 ANSWER
class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        dish = make_zoomed_sort_dish()
        raster = make_unit_raster_group(x0=-0.75, x1=5.05, yA=0.20, yB=-0.45, y_axis=-1.10, show_counts=True)

        self.add(badge, dish, raster, tag)

        # Headline answer (Whisper heard "No." as "Now," so cue on "counts match" after highlighting dish)
        ans = T("No — they fire at different times", size=30, color=GOLD, weight=BOLD).move_to([1.95, 2.55, 0])
        self.play(FadeIn(ans, shift=DOWN * 0.1), run_time=0.5)

        self.at("counts match")
        self.play(
            raster.cnt_A.animate.set_color(GOLD).scale(1.22),
            raster.cnt_B.animate.set_color(GOLD).scale(1.22),
            rate_func=there_and_back, run_time=1.0,
        )

        self.at("before")
        t_sw = ValueTracker(0.0)
        sweep_band = always_redraw(lambda: Rectangle(
            width=0.45, height=raster.yA - raster.y_axis + 0.72,
            color=GOLD, stroke_width=0, fill_color=GOLD, fill_opacity=0.25,
        ).move_to([raster.tx(t_sw.get_value()), (raster.yA + 0.55 + raster.y_axis - 0.05) / 2, 0]))
        sweep = always_redraw(lambda: Line(
            [raster.tx(t_sw.get_value()), raster.yA + 0.55, 0],
            [raster.tx(t_sw.get_value()), raster.y_axis - 0.05, 0],
            color=GOLD, stroke_width=4.0,
        ))
        phase = always_redraw(lambda: T(
            "unit A firing" if t_sw.get_value() < 5.0 else "unit B firing",
            size=26, color=UNIT
        ).move_to([raster.tx(t_sw.get_value()), raster.yA + 0.90, 0]))

        def mk_sweep_glow():
            t = t_sw.get_value()
            g = VGroup()
            for te in EVENTS_A:
                e = pulse_env(t, te, dur=0.95)
                if e > 0.04:
                    g.add(Circle(radius=0.22 + 0.34 * (1 - e), color=GOLD, stroke_width=3.5 * e,
                                 stroke_opacity=e).move_to(dish.cellA.center_pt))
            for te in EVENTS_B:
                e = pulse_env(t, te, dur=0.95)
                if e > 0.04:
                    g.add(Circle(radius=0.22 + 0.34 * (1 - e), color=GOLD, stroke_width=3.5 * e,
                                 stroke_opacity=e).move_to(dish.cellB.center_pt))
            return g

        sw_glow = always_redraw(mk_sweep_glow)
        self.add(sweep_band, sweep, phase, sw_glow)
        self.play(t_sw.animate(rate_func=linear).set_value(T_SORT_MAX), run_time=3.6)
        self.play(FadeOut(sweep_band), FadeOut(sweep), FadeOut(phase), FadeOut(sw_glow), run_time=0.35)

        self.at("reveals timing patterns")
        # Pulse separated groups in order, linking back to cells A and B (no arrow between cells!)
        link_A = DashedLine(raster.lab_A.get_left() + LEFT * 0.06, dish.cellA.body.get_right() + RIGHT * 0.08,
                            color=UNIT, stroke_width=2.6)
        link_B = DashedLine(raster.lab_B.get_left() + LEFT * 0.06, dish.cellB.body.get_right() + RIGHT * 0.08,
                            color=UNIT, stroke_width=2.6)
        self.play(Create(link_A), raster.ticks_A.animate.set_color(GOLD), run_time=0.6)
        self.play(raster.ticks_A.animate.set_color(UNIT), run_time=0.35)
        self.play(Create(link_B), raster.ticks_B.animate.set_color(GOLD), run_time=0.6)
        self.play(raster.ticks_B.animate.set_color(UNIT), run_time=0.35)
        self.finish()


# ================================================================== S11 GRADUATE QUALITY
class S11GradQuality(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        # Stage 1: two cells with similar waveforms mistakenly grouped into one GREEN unit
        dish = make_zoomed_sort_dish(center=[-3.95, -0.35, 0], radius=1.72)
        tx0, tx1 = -0.75, 5.25
        ts = np.linspace(0, 1.0, 100)
        w1 = VMobject(stroke_color=SIG, stroke_width=3.6).set_points_as_corners(
            [[1.0 + u * 2.2, 0.85 + ext_spike_wave(u, 0.42, amp=0.65, width=0.09, shape="A"), 0] for u in ts]
        )
        w2 = VMobject(stroke_color=SIG, stroke_width=3.6).set_points_as_corners(
            [[1.0 + u * 2.2, -0.35 + ext_spike_wave(u, 0.42, amp=0.60, width=0.095, shape="A"), 0] for u in ts]
        )
        merged_box = RoundedRectangle(corner_radius=0.18, width=3.4, height=3.0,
                                      color=UNIT, stroke_width=3.4, fill_color=UNIT, fill_opacity=0.08).move_to([2.1, 0.25, 0])
        merged_lab = T("1 mixed unit?", size=26, color=UNIT, weight=BOLD).next_to(merged_box, UP, buff=0.16)
        warn = make_warning_mark(merged_box.get_corner(UR) + LEFT * 0.45 + DOWN * 0.42, size=0.28)

        self.add(badge, dish, tag)
        self.at("two cells with")
        hop_badge(self, badge, 3, run_time=0.65)
        self.play(FadeIn(w1), FadeIn(w2), Create(merged_box), FadeIn(merged_lab), FadeIn(warn), run_time=0.9)

        # Stage 2: magnified recovery time row & comparison
        self.at("needs time to recover")
        self.play(FadeOut(dish), FadeOut(w1), FadeOut(w2), FadeOut(merged_box), FadeOut(merged_lab), FadeOut(warn), run_time=0.55)

        x0, x1 = -4.2, 5.2
        y_top, y_exp, y_sus = 1.05, -0.35, -1.75

        def tx(u):
            return x0 + u * (x1 - x0)

        # Isolated spike (VIOLET extracellular pulse + GREEN tick) + shaded recovery interval
        base_top = Line([x0, y_top, 0], [x1, y_top, 0], color=GREY, stroke_width=2.5)
        iso_x = tx(0.18)
        ts_iso = np.linspace(0.0, 1.0, 60)
        iso_wave = VMobject(stroke_color=SIG, stroke_width=3.8, fill_opacity=0).set_points_as_corners(
            [[iso_x - 0.55 + u * 0.90, y_top + ext_spike_wave(u, 0.58, amp=0.58, width=0.11, shape="A"), 0]
             for u in ts_iso]
        )
        iso_tk = Line([iso_x, y_top - 0.36, 0], [iso_x, y_top + 0.36, 0], color=UNIT, stroke_width=6.0)
        iso_lab = T("spike", size=22, color=SIG, weight=BOLD).next_to(iso_wave, LEFT, buff=0.16).shift(UP * 0.04)
        rec_w = tx(0.32) - tx(0.18)
        rec_box = Rectangle(width=rec_w, height=0.66, color=GOLD, fill_color=GOLD,
                            fill_opacity=0.26, stroke_width=2.0).move_to([iso_x + 0.05 + rec_w / 2, y_top, 0])
        rec_lab = T("recovery time", size=24, color=GOLD, weight=BOLD).next_to(rec_box, UP, buff=0.14)

        self.play(Create(base_top), FadeIn(iso_wave), FadeIn(iso_tk), FadeIn(iso_lab),
                  FadeIn(rec_box), FadeIn(rec_lab), run_time=0.9)

        # Expected row vs suspect row on aligned symbolic time axes
        self.at("should rarely contain")
        base_exp = Line([x0, y_exp, 0], [x1, y_exp, 0], color=GREY, stroke_width=2.2)
        lab_exp = T("expected", size=26, color=UNIT, weight=BOLD).next_to(base_exp, LEFT, buff=0.22)
        exp_ts = [0.12, 0.36, 0.62, 0.88]
        exp_tks = VGroup(*[Line([tx(u), y_exp - 0.25, 0], [tx(u), y_exp + 0.25, 0], color=UNIT, stroke_width=5.5) for u in exp_ts])

        base_sus = Line([x0, y_sus, 0], [x1, y_sus, 0], color=GREY, stroke_width=2.2)
        lab_sus = T("suspect", size=26, color=WARN, weight=BOLD).next_to(base_sus, LEFT, buff=0.22)
        sus_ts = [0.12, 0.17, 0.48, 0.53, 0.81, 0.86]
        sus_tks = VGroup(*[Line([tx(u), y_sus - 0.25, 0], [tx(u), y_sus + 0.25, 0], color=UNIT, stroke_width=5.5) for u in sus_ts])

        self.play(
            Create(base_exp), FadeIn(lab_exp), FadeIn(exp_tks, lag_ratio=0.15),
            Create(base_sus), FadeIn(lab_sus), FadeIn(sus_tks, lag_ratio=0.12),
            run_time=1.4,
        )

        # Slide recovery-window template along expected then suspect row to show the check in action
        probe_win = Rectangle(width=rec_w, height=0.58, color=GOLD, fill_color=GOLD,
                              fill_opacity=0.22, stroke_width=2.2).move_to([tx(exp_ts[0]) + rec_w / 2, y_exp, 0])
        self.play(FadeIn(probe_win), run_time=0.25)
        self.play(probe_win.animate.move_to([tx(exp_ts[2]) + rec_w / 2, y_exp, 0]), run_time=1.3)
        self.play(probe_win.animate.move_to([tx(sus_ts[0]) + rec_w / 2, y_sus, 0]), run_time=0.45)

        # RED brackets on short-gap pairs
        self.at("Repeated violations")
        brackets = VGroup()
        for a, b in ((0.12, 0.17), (0.48, 0.53), (0.81, 0.86)):
            ln = Line([tx(a), y_sus - 0.34, 0], [tx(b), y_sus - 0.34, 0], color=WARN, stroke_width=4.0)
            l_end = Line([tx(a), y_sus - 0.34, 0], [tx(a), y_sus - 0.22, 0], color=WARN, stroke_width=3.5)
            r_end = Line([tx(b), y_sus - 0.34, 0], [tx(b), y_sus - 0.22, 0], color=WARN, stroke_width=3.5)
            brackets.add(VGroup(ln, l_end, r_end))
        sg_lab = T("short gaps", size=26, color=WARN, weight=BOLD).next_to(brackets[1], DOWN, buff=0.16)
        self.play(
            probe_win.animate.move_to([tx(sus_ts[4]) + rec_w / 2, y_sus, 0]),
            Create(brackets), FadeIn(sg_lab),
            run_time=1.5,
        )
        self.play(FadeOut(probe_win), run_time=0.3)
        self.finish()


# ================================================================== S12 GRADUATE LIMITS
class S12GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Stage 1: 1 cell split into 2 GREEN units because spike shape changed
        one_cell = make_neuron([-3.25, -0.25, 0], radius=0.28, seed=41, color=CELL)
        one_lab = T("1 cell", size=26, color=CELL, weight=BOLD).next_to(one_cell, DOWN, buff=0.20)
        ts = np.linspace(0, 1.0, 90)
        wA = VMobject(stroke_color=SIG, stroke_width=3.6).set_points_as_corners(
            [[0.1 + u * 2.0, 0.95 + ext_spike_wave(u, 0.42, amp=0.65, width=0.09, shape="B"), 0] for u in ts]
        )
        wB = VMobject(stroke_color=SIG, stroke_width=3.6).set_points_as_corners(
            [[0.1 + u * 2.0, -1.05 + ext_spike_wave(u, 0.42, amp=0.65, width=0.09, shape="B2"), 0] for u in ts]
        )
        g1 = RoundedRectangle(corner_radius=0.14, width=2.55, height=1.35, color=UNIT, stroke_width=3.2).move_to([1.1, 0.95, 0])
        g2 = RoundedRectangle(corner_radius=0.14, width=2.55, height=1.35, color=UNIT, stroke_width=3.2).move_to([1.1, -1.05, 0])
        g1_lab = T("unit 1", size=24, color=UNIT).next_to(g1, RIGHT, buff=0.16)
        g2_lab = T("unit 2", size=24, color=UNIT).next_to(g2, RIGHT, buff=0.16)
        arr1 = Arrow(one_cell.body.get_right() + RIGHT * 0.14, g1.get_left() + LEFT * 0.10, color=SIG, stroke_width=2.6)
        arr2 = Arrow(one_cell.body.get_right() + RIGHT * 0.14, g2.get_left() + LEFT * 0.10, color=SIG, stroke_width=2.6)
        warn = make_warning_mark([1.1, -0.05, 0], size=0.28)
        warn_ln = VGroup(
            DashedLine(g1.get_bottom(), warn.get_top() + UP * 0.04, color=WARN, stroke_width=2.6),
            DashedLine(warn.get_bottom() + DOWN * 0.04, g2.get_top(), color=WARN, stroke_width=2.6),
        )

        self.add(badge, one_cell, one_lab, tag)
        self.at("split one cell")
        self.play(GrowArrow(arr1), GrowArrow(arr2), FadeIn(wA), FadeIn(wB),
                  Create(g1), Create(g2), FadeIn(g1_lab), FadeIn(g2_lab),
                  Create(warn_ln), FadeIn(warn), run_time=1.2)

        # Stage 2: silent and rare cells
        self.at("Silent or rarely")
        self.play(
            FadeOut(one_cell), FadeOut(one_lab), FadeOut(arr1), FadeOut(arr2),
            FadeOut(wA), FadeOut(wB), FadeOut(g1), FadeOut(g2),
            FadeOut(g1_lab), FadeOut(g2_lab), FadeOut(warn_ln), FadeOut(warn),
            run_time=0.5,
        )
        dish = make_dish_base(center=[0.0, -0.30, 0], radius=2.35, n_grid=4, pad_size=0.12)
        pts = dish_cells_layout(dish.center_pt, dish.radius, n_cells=8, seed=13)
        cells = VGroup(*[make_neuron(p, radius=0.15, seed=200 + i) for i, p in enumerate(pts)])
        silent_lab = T("silent", size=26, color=TEXT, weight=BOLD).next_to(dish.outer, RIGHT, buff=0.45).shift(DOWN * 0.85)
        silent_ptr = Arrow(silent_lab.get_left() + LEFT * 0.06, cells[0].body.get_right() + RIGHT * 0.08,
                           color=TEXT, stroke_width=2.2, buff=0.04, max_tip_length_to_length_ratio=0.14)
        rare_lab = T("rare (1 spike)", size=26, color=SIG, weight=BOLD).next_to(dish.outer, LEFT, buff=0.45).shift(UP * 0.75)
        rare_ptr = Arrow(rare_lab.get_right() + RIGHT * 0.06, cells[1].body.get_left() + LEFT * 0.08,
                         color=SIG, stroke_width=2.2, buff=0.04, max_tip_length_to_length_ratio=0.14)

        self.play(FadeIn(dish), FadeIn(cells), FadeIn(silent_lab), GrowArrow(silent_ptr),
                  FadeIn(rare_lab), GrowArrow(rare_ptr), run_time=0.7)
        t_sr = ValueTracker(0.0)
        sr_evs = [(2, 0.3), (3, 0.9), (1, 1.4), (4, 1.8), (5, 2.2), (6, 2.6), (7, 3.0)]

        def mk_sr():
            t = t_sr.get_value()
            g = VGroup()
            for idx, te in sr_evs:
                e = pulse_env(t, te, dur=0.55)
                if e > 0.04:
                    g.add(Circle(radius=0.18 + 0.34 * (1 - e), color=SIG, stroke_width=3.0 * e,
                                 stroke_opacity=e).move_to(cells[idx].center_pt))
            return g

        sr_fx = always_redraw(mk_sr)
        self.add(sr_fx)
        self.play(t_sr.animate(rate_func=linear).set_value(3.4), run_time=2.8)
        self.remove(sr_fx)

        # Stage 3: zoom out to 3 independent preparations
        self.at("Repeat with independent")
        self.play(FadeOut(dish), FadeOut(cells), FadeOut(silent_lab), FadeOut(silent_ptr),
                  FadeOut(rare_lab), FadeOut(rare_ptr), run_time=0.45)

        prep_xs = [-4.05, 0.0, 4.05]
        rng = np.random.default_rng(77)
        preps = VGroup()
        row_groups = []
        for k, px in enumerate(prep_xs):
            d_k = make_dish_base(center=[px, 0.55, 0], radius=1.18, n_grid=3, pad_size=0.09)
            dl = T(f"dish {k+1}", size=24, color=TEXT, weight=BOLD).next_to(d_k.outer, UP, buff=0.12)
            ax = Line([px - 1.25, -2.05, 0], [px + 1.25, -2.05, 0], color=TEXT, stroke_width=2.2)
            # Early-then-late pattern with seeded variation
            r_g = VGroup()
            for ri, ry in enumerate((-1.10, -1.55)):
                r_g.add(Line([px - 1.25, ry, 0], [px + 1.25, ry, 0], color=GREY, stroke_width=1.6, stroke_opacity=0.6))
                base_ts = [0.18, 0.30, 0.42] if ri == 0 else [0.62, 0.74, 0.86]
                for bt in base_ts:
                    jt = float(np.clip(bt + rng.uniform(-0.06, 0.06), 0.08, 0.94))
                    r_g.add(Line([px - 1.25 + jt * 2.5, ry - 0.14, 0],
                                 [px - 1.25 + jt * 2.5, ry + 0.14, 0],
                                 color=UNIT, stroke_width=4.5))
            preps.add(VGroup(d_k, dl, ax, r_g))
            row_groups.append(r_g)

        self.play(FadeIn(preps, lag_ratio=0.2), run_time=1.4)

        self.at("one sample")
        brace = Brace(row_groups[0], DOWN, color=GOLD)
        samp_lab = T("1 sample", size=28, color=GOLD, weight=BOLD).next_to(brace, DOWN, buff=0.12)
        self.play(Create(brace), FadeIn(samp_lab), run_time=0.8)
        self.finish()


# ================================================================== S13 ENABLED
class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Subtle carried array in background
        dish = make_dish_base(center=[-3.95, -0.35, 0], radius=1.75, n_grid=3, pad_size=0.14)
        dish.set_opacity(0.32)
        self.add(badge, dish, tag)

        # Object 1: developing retina sheet with traveling VIOLET wave
        sheet = RoundedRectangle(corner_radius=0.16, width=4.6, height=2.55,
                                 color=CELL, stroke_width=2.8, fill_color="#141a26", fill_opacity=0.92).move_to([-2.35, -0.15, 0])
        ret_lab = T("retinal waves", size=28, color=SIG, weight=BOLD).next_to(sheet, DOWN, buff=0.20)
        xs = np.linspace(-4.25, -0.45, 8)
        ys = np.linspace(-1.05, 0.75, 5)
        ret_pts = [np.array([x, y, 0.0]) for x in xs for y in ys]
        t_wave = ValueTracker(0.0)

        def mk_wave():
            tw = t_wave.get_value()
            wf = -4.8 + (tw % 2.4) * 2.45
            g = VGroup()
            for p in ret_pts:
                a = float(np.exp(-0.5 * ((p[0] - wf) / 0.52) ** 2))
                g.add(Dot(p, radius=0.06 + 0.07 * a,
                          color=SIG if a > 0.25 else CELL,
                          fill_opacity=0.35 + 0.65 * a))
            return g

        wave_dots = always_redraw(mk_wave)

        # Object 2: rounded lab-grown tissue culture with evolving population rhythm trace
        blob = Circle(radius=1.18, color=CELL, stroke_width=2.8, fill_color=CELL, fill_opacity=0.16).move_to([3.35, 0.55, 0])
        tis_lab = T("tissue rhythms", size=28, color=SIG, weight=BOLD).move_to([3.35, -1.78, 0])
        t_rhy = ValueTracker(0.0)

        def mk_rhythm():
            tr = t_rhy.get_value()
            us = np.linspace(0, 1, 90)
            pts_r = [[1.25 + u * 4.2,
                      -1.10 + 0.30 * np.sin(2.8 * (u * 4.0 + tr)) * (0.6 + 0.4 * np.sin(0.8 * (u * 4.0 + tr))),
                      0.0] for u in us]
            m = VMobject(stroke_color=SIG, stroke_width=3.2, fill_opacity=0).set_points_as_corners(pts_r)
            pulse_r = 0.72 + 0.24 * np.sin(2.8 * tr)
            glow = Circle(radius=pulse_r, color=SIG, stroke_width=0, fill_color=SIG, fill_opacity=0.22).move_to(blob.get_center())
            return VGroup(glow, m)

        rhy_fx = always_redraw(mk_rhythm)

        self.at("waves of activity")
        self.play(FadeOut(dish), FadeIn(sheet), FadeIn(ret_lab), run_time=0.5)
        self.add(wave_dots)
        self.play(t_wave.animate(rate_func=linear).set_value(2.4), run_time=2.4)

        self.at("complex rhythms")
        self.play(FadeIn(blob), FadeIn(tis_lab), run_time=0.5)
        self.add(rhy_fx)
        hold = max(0.3, self.narration_s - 0.6 - self.elapsed())
        self.play(
            t_wave.animate(rate_func=linear).set_value(t_wave.get_value() + hold),
            t_rhy.animate(rate_func=linear).set_value(hold * 1.4),
            run_time=hold,
        )
        self.play(FadeOut(sheet), FadeOut(ret_lab), FadeOut(wave_dots),
                  FadeOut(blob), FadeOut(tis_lab), FadeOut(rhy_fx), run_time=0.45)
        self.finish()


# ================================================================== S14 CLOSE
class S14Close(SpokenScene):
    def construct(self):
        # Corner badge expands into full HopLadder on the left (here=3, Graduate)
        badge = level_badge(3)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3, x=-5.85, y_bottom=-2.45, spacing=1.35, text_w=5.15, hex_h=0.68,
            level_size=22, title_size=24, note_size=22,
        )

        # Right half: carried dish + live unit rows on shared clock
        dish = make_dish_base(center=[3.75, 1.05, 0], radius=1.55, n_grid=3, pad_size=0.12)
        cA = make_neuron(dish.center_pt + np.array([-0.55, 0.35, 0]), radius=0.15, seed=11)
        cB = make_neuron(dish.center_pt + np.array([0.55, -0.35, 0]), radius=0.15, seed=23)
        raster = make_unit_raster_group(x0=1.55, x1=5.95, yA=-1.35, yB=-2.05, y_axis=-2.70, show_counts=False)
        tag = scope_tag("schematic")

        self.add(badge, dish, cA, cB, raster, tag)
        self.play(ReplacementTransform(badge, lad), run_time=0.55)

        t_cl = ValueTracker(0.0)
        # Single-word cues matching TASK.md exactly: "multi", "arrays", "many", "cells"
        self.at("multi")
        f0 = lad.fill(0, "Record many cells at once")
        self.play(FadeIn(f0), t_cl.animate(rate_func=linear).set_value(0.25), run_time=0.55)

        self.at("arrays")
        f1 = lad.fill(1, "Detect spikes across tissue")
        self.play(FadeIn(f1), t_cl.animate(rate_func=linear).set_value(0.5), run_time=0.55)

        self.at("many")
        f2 = lad.fill(2, "Sort spikes and compare timing")
        self.play(FadeIn(f2), t_cl.animate(rate_func=linear).set_value(0.75), run_time=0.55)

        self.at("cells")
        f3 = lad.fill(3, "Check sorting and repeat")
        self.play(FadeIn(f3), t_cl.animate(rate_func=linear).set_value(1.0), run_time=0.55)

        # Live pulse on dish cells to close
        self.play(
            cA.body.animate.set_fill(SIG, opacity=0.8),
            cB.body.animate.set_fill(SIG, opacity=0.8),
            rate_func=there_and_back, run_time=0.8,
        )
        self.finish()


# ================================================================== S15 END
class S15End(EndCard):
    LINE = "Multielectrode arrays record many nerve cells at once, revealing patterns in their firing."
