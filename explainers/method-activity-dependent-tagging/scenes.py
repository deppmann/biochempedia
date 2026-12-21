"""Activity-Dependent Genetic Tagging — STEMhop ladder film.

COLOUR MAP (one colour per concept, kept identical in every scene):
- GRAY_CELL (#8B93A1)  : nerve cells at rest, neutral structural lines, inactive gene bar
- AMBER     (#F5A623)  : firing / electrical activity pulses
- CYAN      (#38D9E6)  : lasting genetic tag, name tag, ring, label gene, marker protein
- INPUT_W   (#F2F4F8)  : outside input arrows, neutral "Tagging window" outlines, "gene on"
- LIGHT_G   (#63D471)  : applied light beams ("Viewing light" and "Switch light")
- OUTPUT_P  (#B57EDC)  : measured output spike traces and recording electrode signal
- GOLD      (#D4A843)  : hop ladder active rung and level label ONLY

ONE WORLD:
A schematic 9-neuron connected cluster (cells 0..8, cell 8 = output cell) with synaptic edges,
paired with an equal-duration PURPLE output spike trace when recording.

WHAT CHANGES ON SCREEN (per spoken scene):
- s00_g7_hook          : AMBER firing pulses shift from subset A ("Now") to subset B ("Tomorrow") as the time marker slides.
- s02_g7_tag           : Firing cells receive CYAN name tags that settle into CYAN rings; moving to "Tomorrow", rings persist while new cells fire.
- s03_hs_genes         : Push into one neuron; AMBER pulse triggers WHITE "gene on" -> CYAN "label gene" (stays on) -> CYAN protein dots accumulate -> GREEN beam makes them glow.
- s04_hs_window        : Timeline cursor sweeps across Drug-controlled Closed/Open/Closed window; only AMBER firing inside Open adds CYAN rings.
- s05_hs_uses          : Network shrinks left; 3 small object icons (cue card, electrode trace, solution bottles) pop in on each clause.
- s06_col_readout      : GREEN viewing light reveals rings; switch icons attach; WHITE input drives AMBER pulses and a live PURPLE spike trace; brief slow-vs-fast trace comparison.
- s07_col_sufficiency  : Usual input dimmed; GREEN switch light drives AMBER pulses in tagged cells and a live PURPLE spike trace, then drops to sparse baseline spikes.
- s08_col_predict      : Quieting version: usual input produces normal PURPLE trace; repeat with GREEN quieting light silences tagged cells and flattens trace.
- s10_col_necessity    : Highlights unchanged WHITE input and missing PURPLE spikes between the two traces; labels "May be needed" / "Necessity test".
- s11_grad_light       : Marker-only control: usual input with and without GREEN light produces two matching PURPLE traces, then lit trace swaps to dotted flat "If control fails".
- s12_grad_specificity : "Other activity" tags cell 2 inside open window; then control network tags a different 4-cell set; light-on trace matches, then swaps to dotted flat "If control fails".
- s13_grad_limit       : Open window tags 4 firing cells but leaves 1 firing cell unringed ("Missed"); marker shifts to "Tomorrow" with traces and "Time of test" clock.
- s14_grad_methods     : Network glides left; 3 schematic object icons (cell-cluster map, pain-circuit trace, gut-brain diagram) pop in per clause.
- s15_close            : Corner badge grows into full HopLadder; 4 rung titles fill bottom-to-top on cues; network and traces run usual input then quieting test at right.
"""
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film colour map
GRAY_CELL = "#8B93A1"
AMBER = "#F5A623"
CYAN = "#38D9E6"
INPUT_W = "#F2F4F8"
LIGHT_G = "#63D471"
OUTPUT_P = "#B57EDC"
GOLD = "#D4A843"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]

# Fixed schematic network geometry (local coordinates centred near ORIGIN)
NODE_POS = [
    np.array([-2.55, 1.05, 0.0]),   # 0: input-upper
    np.array([-2.45, -0.30, 0.0]),  # 1: input-lower
    np.array([-2.05, -1.55, 0.0]),  # 2: other-activity entry
    np.array([-0.75, 1.35, 0.0]),   # 3: upper-mid
    np.array([-0.55, 0.10, 0.0]),   # 4: centre
    np.array([-0.65, -1.15, 0.0]),  # 5: lower-mid
    np.array([0.95, 0.85, 0.0]),    # 6: downstream-upper
    np.array([1.05, -0.65, 0.0]),   # 7: downstream-lower
    np.array([2.55, 0.10, 0.0]),    # 8: output cell
]
EDGES = [
    (0, 3), (0, 4), (1, 4), (1, 5), (2, 5),
    (3, 6), (4, 6), (4, 7), (5, 7), (6, 8), (7, 8),
]
MAIN_TAGGED = [0, 3, 4, 6]
TOMORROW_FIRE = [1, 4, 5, 7]
OTHER_TAGGED = [1, 2, 5, 7]
OUT_IDX = 8

# Deterministic spike times in [0, 1] (equal-height spikes, equal duration)
SPIKES_NORMAL = [0.06, 0.15, 0.24, 0.33, 0.42, 0.51, 0.60, 0.69, 0.78, 0.87, 0.95]
SPIKES_SLOW = [0.16, 0.48, 0.80]
SPIKES_FAST = [0.05, 0.12, 0.20, 0.28, 0.35, 0.43, 0.51, 0.59, 0.67, 0.75, 0.83, 0.91]
SPIKES_SUFF_ON = [0.07, 0.16, 0.25, 0.34, 0.43, 0.52, 0.61]
SPIKES_SUFF_BG = [0.78, 0.93]
SPIKES_FLAT = []


# ------------------------------------------------------------------ Shared level badge
def level_badge(level_index):
    """Consistent mini HopLadder in the top-left box x in [-6.3, -3.6], y in [1.7, 3.5]."""
    x_rail = -6.02
    half = 0.20
    y_bot = 1.98
    step = 0.35
    y_top = y_bot + 3 * step

    rails = VGroup(
        Line([x_rail - half, y_bot - 0.12, 0], [x_rail - half, y_top + 0.36, 0], color=TEXT, stroke_width=3.5),
        Line([x_rail + half, y_bot - 0.12, 0], [x_rail + half, y_top + 0.36, 0], color=TEXT, stroke_width=3.5),
    )
    rungs = VGroup(*[
        Line([x_rail - half, y_bot + i * step, 0], [x_rail + half, y_bot + i * step, 0], color=TEXT, stroke_width=4.5)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_bar = Line(
        [x_rail - half * 0.85, y_bot + level_index * step, 0],
        [x_rail + half * 0.85, y_bot + level_index * step, 0],
        color=GOLD, stroke_width=5,
    )
    gold_bar.layout_ok = True

    hx = hex_mascot(0.42)
    hx.layout_ok = True
    hx.move_to([x_rail, y_bot + level_index * step + hx.height / 2 + 0.03, 0])

    lab = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    if lab.width > 2.02:
        lab.scale(2.02 / lab.width)
    lab.move_to([x_rail + half + 0.18, y_bot + 1.5 * step, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_bar, hx, lab)
    g.rails, g.rungs, g.gold_bar, g.hex, g.label = rails, rungs, gold_bar, hx, lab
    g.x_rail, g.y_bot, g.step, g.half = x_rail, y_bot, step, half
    g.level_index = level_index
    return g


def badge_hop(scene, badge, new_level, run_time=0.6):
    """Hop Hex up one rung, move the gold rung bar, and swap the level name."""
    y_new = badge.y_bot + new_level * badge.step
    new_lab = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    if new_lab.width > 2.02:
        new_lab.scale(2.02 / new_lab.width)
    new_lab.move_to(badge.label.get_left(), aligned_edge=LEFT)
    old_lab = badge.label
    badge.label = new_lab
    badge.level_index = new_level
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to([badge.x_rail, y_new + badge.hex.height / 2 + 0.03, 0]),
        badge.gold_bar.animate.move_to([badge.x_rail, y_new, 0]),
        swap(old_lab, new_lab, run_time=run_time),
        run_time=run_time,
    )
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)


# ------------------------------------------------------------------ Schematic neuron cluster
def build_network(center=ORIGIN, scale=1.0, tagged=(), switch_mode=None, with_electrode=False, cell_radius=0.33):
    """Build the 9-cell schematic cluster.

    switch_mode: None | "activate" | "quiet"
    """
    edges = VGroup()
    edge_map = {}
    for a, b in EDGES:
        pa, pb = NODE_POS[a], NODE_POS[b]
        v = pb - pa
        d = v / np.linalg.norm(v)
        ln = Line(pa + d * cell_radius, pb - d * cell_radius, color=GRAY_CELL, stroke_width=3.6)
        edges.add(ln)
        edge_map[(a, b)] = ln

    cells = VGroup()
    rings = {}
    switches = {}
    for i, p in enumerate(NODE_POS):
        stroke_c = TEXT if i == OUT_IDX else GRAY_CELL
        c = Circle(radius=cell_radius, stroke_color=stroke_c, stroke_width=3.6,
                   fill_color=GRAY_CELL, fill_opacity=0.34).move_to(p)
        cells.add(c)
        if i in tagged:
            r = Circle(radius=cell_radius + 0.11, stroke_color=CYAN, stroke_width=4.5, fill_opacity=0).move_to(p)
            r.layout_ok = True
            rings[i] = r
            if switch_mode is not None:
                sw = _switch_icon(switch_mode).move_to(p + np.array([0.0, cell_radius + 0.24, 0.0]))
                switches[i] = sw

    net = VGroup(edges, cells)
    for r in rings.values():
        net.add(r)
    for sw in switches.values():
        net.add(sw)

    electrode = None
    if with_electrode:
        op = NODE_POS[OUT_IDX]
        tip = op + np.array([cell_radius + 0.04, 0.0, 0.0])
        shaft = Line(tip, tip + np.array([0.65, 0.0, 0.0]), color=OUTPUT_P, stroke_width=4)
        cap = Dot(tip, radius=0.07, color=OUTPUT_P)
        electrode = VGroup(shaft, cap)
        net.add(electrode)

    net.scale(scale).move_to(center)
    net.edges = edges
    net.edge_map = edge_map
    net.cells = cells
    net.rings = rings
    net.switches = switches
    net.electrode = electrode
    net.cell_radius = cell_radius * scale
    return net


def _switch_icon(mode="activate"):
    """Small schematic light-switch icon (no molecular structure)."""
    box = RoundedRectangle(corner_radius=0.06, width=0.34, height=0.18,
                           stroke_color=LIGHT_G, stroke_width=2.2, fill_color=BG, fill_opacity=0.95)
    if mode == "activate":
        sym = Line(LEFT * 0.08, RIGHT * 0.08, color=AMBER, stroke_width=2.5)
        sym2 = Line(DOWN * 0.06, UP * 0.06, color=AMBER, stroke_width=2.5)
        g = VGroup(box, sym, sym2)
    else:
        sym = Line(LEFT * 0.09, RIGHT * 0.09, color=LIGHT_G, stroke_width=2.8)
        g = VGroup(box, sym)
    g.layout_ok = True
    return g


def add_ring(net, idx):
    c = net.cells[idx]
    r = Circle(radius=net.cell_radius + 0.11 * (net.cell_radius / 0.33), stroke_color=CYAN, stroke_width=4.5, fill_opacity=0)
    r.move_to(c.get_center())
    r.layout_ok = True
    net.rings[idx] = r
    return r


def make_pulse_anims(net, active_indices, color=AMBER, run_time=0.9):
    """Return animations that briefly light active cells and send amber dots down their outgoing edges."""
    anims = []
    dots = VGroup()
    for i in active_indices:
        c = net.cells[i]
        anims.append(c.animate.set_fill(color, opacity=0.78).set_stroke(color, width=4.0))
        for (a, b), ln in net.edge_map.items():
            if a == i:
                d = Dot(ln.get_start(), radius=0.075, color=color)
                d.layout_ok = True
                dots.add(d)
                anims.append(MoveAlongPath(d, ln, run_time=run_time))
    return anims, dots


def reset_cells(net, indices=None):
    idxs = range(len(net.cells)) if indices is None else indices
    return [
        net.cells[i].animate.set_fill(GRAY_CELL, opacity=0.34).set_stroke(TEXT if i == OUT_IDX else GRAY_CELL, width=3.6)
        for i in idxs
    ]


def flash_network(scene, net, active_indices, run_time=1.0, stay_lit=False, color=AMBER):
    """Play one firing pulse across active_indices and optionally reset back to gray."""
    anims, dots = make_pulse_anims(net, active_indices, color=color, run_time=run_time * 0.68)
    scene.add(dots)
    scene.play(*anims, run_time=run_time * 0.68)
    scene.remove(dots)
    if not stay_lit:
        scene.play(*reset_cells(net, active_indices), run_time=run_time * 0.32)


def input_arrow(net, label_text="Usual input", color=INPUT_W, size=24, y_shift=0.0, targets=(0, 1)):
    """Input arrow pointing toward the left side of the network, cleanly wrapped beside it."""
    left_pt = np.mean([net.cells[i].get_left() for i in targets], axis=0) + UP * y_shift
    end = left_pt + LEFT * 0.14
    start = end + LEFT * 0.65
    arr = Arrow(start, end, buff=0, color=color, stroke_width=5, max_tip_length_to_length_ratio=0.32)
    wrapped = label_text.replace(" ", "\n") if " " in label_text else label_text
    lab = T(wrapped, size=size, color=color, line_spacing=0.85).next_to(arr, LEFT, buff=0.14)
    g = VGroup(arr, lab)
    g.arr, g.lab = arr, lab
    return g


def light_beam(target_mob, label_text="Switch light", direction="top", size=24, height=0.85, angle=0.0):
    """Schematic GREEN beam aimed at target_mob (never claiming wavelength)."""
    c = target_mob.get_center()
    if direction == "top":
        w_top = 0.55
        w_bot = target_mob.width * 0.85
        y_bot = target_mob.get_top()[1] + 0.08
        y_top = y_bot + height
        poly = Polygon(
            [c[0] - w_top / 2, y_top, 0],
            [c[0] + w_top / 2, y_top, 0],
            [c[0] + w_bot / 2, y_bot, 0],
            [c[0] - w_bot / 2, y_bot, 0],
            stroke_color=LIGHT_G, stroke_width=2.0, fill_color=LIGHT_G, fill_opacity=0.24,
        )
        lab = T(label_text, size=size, color=LIGHT_G, weight=BOLD).next_to(poly, UP, buff=0.10)
    else:
        poly = Polygon(
            [c[0] - 0.35, target_mob.get_top()[1] + height, 0],
            [c[0] + 0.35, target_mob.get_top()[1] + height, 0],
            [c[0] + target_mob.width * 0.42, target_mob.get_top()[1] + 0.08, 0],
            [c[0] - target_mob.width * 0.42, target_mob.get_top()[1] + 0.08, 0],
            stroke_color=LIGHT_G, stroke_width=2.0, fill_color=LIGHT_G, fill_opacity=0.24,
        )
        lab = T(label_text, size=size, color=LIGHT_G, weight=BOLD).next_to(poly, UP, buff=0.10)
    poly.layout_ok = True
    g = VGroup(poly, lab)
    g.poly, g.lab = poly, lab
    return g


# ------------------------------------------------------------------ Spike trace builder
def build_trace_frame(center, width=4.4, height=1.35, label="Usual input", color=OUTPUT_P, label_size=24):
    """Framed equal-duration spike trace box."""
    box = RoundedRectangle(corner_radius=0.12, width=width, height=height,
                           stroke_color=GRAY_CELL, stroke_width=2.2, fill_color=BG, fill_opacity=0.92).move_to(center)
    y_base = box.get_bottom()[1] + 0.32
    x0 = box.get_left()[0] + 0.25
    x1 = box.get_right()[0] - 0.25
    base = Line([x0, y_base, 0], [x1, y_base, 0], color=color, stroke_width=2.6, stroke_opacity=0.55)
    lab = T(label, size=label_size, color=color, weight=BOLD).next_to(box, UP, buff=0.10)
    lab.align_to(box, LEFT)
    g = VGroup(box, base, lab)
    g.box, g.base, g.lab = box, base, lab
    g.x0, g.x1, g.y_base = x0, x1, y_base
    g.spike_h = height - 0.60
    return g


def static_trace_curve(frame, spike_times, color=OUTPUT_P, dashed=False):
    """Equal-height spikes drawn from spike_times in [0, 1] inside frame."""
    x0, x1, yb, sh = frame.x0, frame.x1, frame.y_base, frame.spike_h
    if dashed and not spike_times:
        return DashedLine([x0, yb, 0], [x1, yb, 0], color=color, stroke_width=4.0, dash_length=0.14)
    pts = [[x0, yb, 0]]
    hw = 0.012
    for t in spike_times:
        px = x0 + (t - hw) * (x1 - x0)
        cx = x0 + t * (x1 - x0)
        qx = x0 + (t + hw) * (x1 - x0)
        pts.append([max(x0, px), yb, 0])
        pts.append([cx, yb + sh, 0])
        pts.append([min(x1, qx), yb, 0])
    pts.append([x1, yb, 0])
    m = VMobject(stroke_color=color, stroke_width=3.6, fill_opacity=0)
    m.set_points_as_corners(pts)
    m.layout_ok = True
    return m


def live_trace_curve(frame, spike_times, tracker, color=OUTPUT_P):
    """Trace drawn progressively as tracker goes 0 -> 1."""
    x0, x1, yb, sh = frame.x0, frame.x1, frame.y_base, frame.spike_h

    def mk():
        prog = float(np.clip(tracker.get_value(), 0.0, 1.0))
        if prog <= 0.005:
            m = VMobject(stroke_color=color, stroke_width=3.6, fill_opacity=0)
            m.set_points_as_corners([[x0, yb, 0], [x0 + 0.01, yb, 0]])
            return m
        pts = [[x0, yb, 0]]
        hw = 0.012
        for t in spike_times:
            if t <= prog:
                px = x0 + max(0.0, t - hw) * (x1 - x0)
                cx = x0 + t * (x1 - x0)
                qx = x0 + min(prog, t + hw) * (x1 - x0)
                pts.append([px, yb, 0])
                pts.append([cx, yb + sh, 0])
                pts.append([qx, yb, 0])
        pts.append([x0 + prog * (x1 - x0), yb, 0])
        m = VMobject(stroke_color=color, stroke_width=3.6, fill_opacity=0)
        m.set_points_as_corners(pts)
        m.layout_ok = True
        return m

    return always_redraw(mk)


# ------------------------------------------------------------------ Time marker
def build_time_marker(center, left_label="Now", right_label="Tomorrow", width=4.6, initial=0.0):
    """Horizontal time bar with sliding GOLD marker dot."""
    t_val = ValueTracker(initial)
    x0, x1 = center[0] - width / 2, center[0] + width / 2
    y = center[1]
    line = Line([x0, y, 0], [x1, y, 0], color=TEXT, stroke_width=3.5)
    t_left = Line([x0, y - 0.12, 0], [x0, y + 0.12, 0], color=TEXT, stroke_width=3.5)
    t_right = Line([x1, y - 0.12, 0], [x1, y + 0.12, 0], color=TEXT, stroke_width=3.5)
    l_lab = T(left_label, size=24, color=TEXT, weight=BOLD).next_to(t_left, LEFT, buff=0.26)
    r_lab = T(right_label, size=24, color=TEXT, weight=BOLD).next_to(t_right, RIGHT, buff=0.26)
    dot = always_redraw(lambda: Dot(
        [x0 + float(np.clip(t_val.get_value(), 0.0, 1.0)) * width, y, 0],
        radius=0.13, color=GOLD, stroke_color=TEXT, stroke_width=2.0,
    ))
    dot.layout_ok = True
    g = VGroup(line, t_left, t_right, l_lab, r_lab, dot)
    g.tracker = t_val
    g.left_lab, g.right_lab, g.dot = l_lab, r_lab, dot
    g.x0, g.x1, g.y = x0, x1, y
    return g


# ------------------------------------------------------------------ Tagging window bar + vial
def _lock_icon(open_lock=False, color=INPUT_W):
    body = RoundedRectangle(corner_radius=0.04, width=0.26, height=0.22,
                            stroke_color=color, stroke_width=2.5, fill_color=BG, fill_opacity=0.95)
    if open_lock:
        shackle = Arc(radius=0.085, start_angle=0.25 * PI, angle=0.95 * PI, color=color, stroke_width=2.5)
        shackle.next_to(body, UP, buff=-0.02).shift(LEFT * 0.05)
    else:
        shackle = Arc(radius=0.085, start_angle=0, angle=PI, color=color, stroke_width=2.5)
        shackle.next_to(body, UP, buff=-0.02)
    return VGroup(shackle, body)


def build_window_bar(center, width=9.0, height=0.62, with_drug=True):
    """Three neutral WHITE-outline intervals: Closed | Open | Closed (no cyan/gray fills)."""
    seg_w = width / 3.0
    segs = VGroup()
    labs = VGroup()
    locks = VGroup()
    labels_txt = ["Closed", "Open", "Closed"]
    for i, name in enumerate(labels_txt):
        sx = center[0] + (i - 1) * seg_w
        rect = Rectangle(width=seg_w, height=height, stroke_color=INPUT_W, stroke_width=2.8, fill_opacity=0)
        rect.move_to([sx, center[1], 0])
        lk = _lock_icon(open_lock=(i == 1), color=INPUT_W)
        lb = T(name, size=24, color=INPUT_W, weight=BOLD)
        inner = VGroup(lk, lb).arrange(RIGHT, buff=0.14).move_to(rect)
        segs.add(rect)
        locks.add(lk)
        labs.add(lb)

    title = T("Tagging window", size=24, color=INPUT_W, weight=BOLD)
    title.next_to(segs, LEFT, buff=0.26)
    g = VGroup(segs, locks, labs, title)

    drug = None
    if with_drug:
        vial_body = RoundedRectangle(corner_radius=0.07, width=0.38, height=0.48,
                                     stroke_color=INPUT_W, stroke_width=2.5, fill_color=INPUT_W, fill_opacity=0.14)
        cap = Rectangle(width=0.26, height=0.10, stroke_color=INPUT_W, stroke_width=2.2,
                        fill_color=INPUT_W, fill_opacity=0.45).next_to(vial_body, UP, buff=0)
        v_lab = T("Drug", size=24, color=INPUT_W, weight=BOLD)
        drug = VGroup(VGroup(vial_body, cap), v_lab).arrange(RIGHT, buff=0.12)
        drug.next_to(segs[1], UP, buff=0.38)
        arr = Arrow(drug.get_bottom() + DOWN * 0.03, segs[1].get_top() + UP * 0.04,
                    buff=0, color=INPUT_W, stroke_width=2.8, max_tip_length_to_length_ratio=0.3)
        drug.add(arr)
        g.add(drug)

    g.segs = segs
    g.drug = drug
    g.x0 = segs[0].get_left()[0]
    g.x1 = segs[2].get_right()[0]
    g.y_center = center[1]
    g.bar_h = height
    return g


# ------------------------------------------------------------------ Small object icons (s05 & s14)
def _cue_card_icon():
    card = RoundedRectangle(corner_radius=0.10, width=1.25, height=0.82,
                            stroke_color=CYAN, stroke_width=3, fill_color=BG, fill_opacity=0.9)
    l1 = Line(LEFT * 0.38, RIGHT * 0.38, color=AMBER, stroke_width=4).move_to(card.get_center() + UP * 0.14)
    l2 = Line(LEFT * 0.38, RIGHT * 0.18, color=TEXT, stroke_width=3).move_to(card.get_center() + DOWN * 0.06)
    l3 = Line(LEFT * 0.38, RIGHT * 0.28, color=TEXT, stroke_width=3).move_to(card.get_center() + DOWN * 0.22)
    return VGroup(card, l1, l2, l3)


def _electrode_icon():
    box = RoundedRectangle(corner_radius=0.10, width=1.35, height=0.82,
                           stroke_color=OUTPUT_P, stroke_width=3, fill_color=BG, fill_opacity=0.9)
    pts = [[-0.50, -0.18, 0], [-0.30, -0.18, 0], [-0.24, 0.22, 0], [-0.18, -0.18, 0],
           [0.02, -0.18, 0], [0.08, 0.22, 0], [0.14, -0.18, 0], [0.34, -0.18, 0],
           [0.40, 0.22, 0], [0.46, -0.18, 0], [0.54, -0.18, 0]]
    tr = VMobject(stroke_color=OUTPUT_P, stroke_width=3.2)
    tr.set_points_as_corners([np.array(p) + box.get_center() for p in pts])
    return VGroup(box, tr)


def _bottles_icon():
    b1 = VGroup(
        RoundedRectangle(corner_radius=0.08, width=0.44, height=0.66, stroke_color=TEXT, stroke_width=2.8, fill_color=CYAN, fill_opacity=0.22),
        Rectangle(width=0.24, height=0.14, stroke_color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.3).shift(UP * 0.40),
    )
    b2 = VGroup(
        RoundedRectangle(corner_radius=0.08, width=0.44, height=0.66, stroke_color=TEXT, stroke_width=2.8, fill_color=AMBER, fill_opacity=0.22),
        Rectangle(width=0.24, height=0.14, stroke_color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.3).shift(UP * 0.40),
    )
    return VGroup(b1, b2).arrange(RIGHT, buff=0.24)


def _brain_map_icon():
    frame = RoundedRectangle(corner_radius=0.18, width=1.45, height=0.88,
                             stroke_color=GRAY_CELL, stroke_width=2.5, fill_color=BG, fill_opacity=0.9)
    rng = np.random.default_rng(7)
    dots = VGroup()
    links = VGroup()
    pts = [[-0.45, 0.16, 0], [-0.12, 0.24, 0], [0.22, 0.10, 0], [0.46, -0.12, 0], [-0.28, -0.18, 0], [0.06, -0.20, 0]]
    for a, b in [(0, 1), (1, 2), (2, 3), (0, 4), (4, 5), (5, 2)]:
        links.add(Line(pts[a], pts[b], color=GRAY_CELL, stroke_width=2.0))
    for i, p in enumerate(pts):
        col = CYAN if i in (0, 2, 5) else GRAY_CELL
        dots.add(Dot(p, radius=0.07 + 0.01 * rng.uniform(-1, 1), color=col))
    return VGroup(frame, links, dots)


def _pain_trace_icon():
    frame = RoundedRectangle(corner_radius=0.12, width=1.45, height=0.88,
                             stroke_color=AMBER, stroke_width=2.6, fill_color=BG, fill_opacity=0.9)
    pts = [[-0.55, 0.0, 0], [-0.30, 0.0, 0], [-0.20, 0.24, 0], [-0.10, -0.20, 0], [0.0, 0.0, 0],
           [0.20, 0.0, 0], [0.30, 0.24, 0], [0.40, -0.20, 0], [0.55, 0.0, 0]]
    tr = VMobject(stroke_color=OUTPUT_P, stroke_width=3.2)
    tr.set_points_as_corners([np.array(p) for p in pts])
    return VGroup(frame, tr)


def _gut_brain_icon():
    top = RoundedRectangle(corner_radius=0.12, width=0.52, height=0.38,
                           stroke_color=CYAN, stroke_width=2.6, fill_color=CYAN, fill_opacity=0.15).shift(LEFT * 0.45)
    bot = RoundedRectangle(corner_radius=0.12, width=0.52, height=0.38,
                           stroke_color=AMBER, stroke_width=2.6, fill_color=AMBER, fill_opacity=0.15).shift(RIGHT * 0.45)
    a1 = Arrow(top.get_right() + UP * 0.08, bot.get_left() + UP * 0.08, buff=0.04, color=TEXT, stroke_width=2.4, max_tip_length_to_length_ratio=0.35)
    a2 = Arrow(bot.get_left() + DOWN * 0.08, top.get_right() + DOWN * 0.08, buff=0.04, color=TEXT, stroke_width=2.4, max_tip_length_to_length_ratio=0.35)
    return VGroup(top, bot, a1, a2)


def _clock_icon(radius=0.40):
    face = Circle(radius=radius, stroke_color=GOLD, stroke_width=3.5, fill_color=BG, fill_opacity=0.95)
    h = Line(face.get_center(), face.get_center() + np.array([0.14, 0.16, 0]), color=GOLD, stroke_width=3.5)
    m = Line(face.get_center(), face.get_center() + np.array([0.0, 0.27, 0]), color=TEXT, stroke_width=2.8)
    d = Dot(face.get_center(), radius=0.04, color=GOLD)
    return VGroup(face, h, m, d)


# ------------------------------------------------------------------ Scene classes
class S00G7Hook(SpokenScene):
    def construct(self):
        net = build_network(center=[0.0, 0.35, 0.0], scale=1.22)
        tm = build_time_marker([0.0, -2.60, 0.0], left_label="Now", right_label="Tomorrow", width=4.6, initial=0.0)
        tag = scope_tag("schematic", size=22)
        self.add(net, tm, tag)

        # Send signals: firing subset A right away
        self.at("nerve cells")
        flash_network(self, net, MAIN_TAGGED, run_time=1.35)
        flash_network(self, net, [1, 4, 6], run_time=1.15)

        self.at("right now")
        flash_network(self, net, MAIN_TAGGED, run_time=1.15, stay_lit=True)

        self.at("how could")
        q = T("How could you find them tomorrow?", size=30, color=GOLD, weight=BOLD).move_to([0.0, 3.05, 0.0])
        self.play(
            tm.tracker.animate.set_value(1.0),
            *reset_cells(net, MAIN_TAGGED),
            FadeIn(q, shift=DOWN * 0.1),
            run_time=0.9,
        )
        flash_network(self, net, TOMORROW_FIRE, run_time=1.2)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Activity-Dependent Genetic Tagging"


class S02G7Tag(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        net = build_network(center=[0.35, 0.10, 0.0], scale=1.10)
        tm = build_time_marker([0.35, -2.70, 0.0], left_label="Today", right_label="Tomorrow", width=4.6, initial=0.0)
        title = T("Activity-Dependent Genetic Tagging", size=30, color=TEXT, weight=BOLD).move_to([0.65, 3.10, 0.0])
        tag = scope_tag("schematic", size=22)
        self.add(badge, net, tm, title, tag)

        self.at("activity")
        flash_network(self, net, MAIN_TAGGED, run_time=1.4, stay_lit=True)

        self.at("named tags")
        chips = VGroup()
        rings = VGroup()
        for idx in MAIN_TAGGED:
            ch = RoundedRectangle(corner_radius=0.08, width=0.80, height=0.40,
                                  stroke_color=CYAN, stroke_width=2.5, fill_color=CYAN, fill_opacity=0.35)
            lb = T("tag", size=22, color=TEXT)
            tg = VGroup(ch, lb).next_to(net.cells[idx], UP, buff=0.10)
            chips.add(tg)
            rings.add(add_ring(net, idx))
        self.play(FadeIn(chips, shift=DOWN * 0.08), run_time=0.6)
        self.play(*reset_cells(net, MAIN_TAGGED), run_time=0.45)

        self.at("tags last")
        self.play(FadeOut(chips, run_time=0.35), Create(rings, run_time=0.65))

        self.at("found again")
        self.play(tm.tracker.animate.set_value(1.0), run_time=0.85)
        flash_network(self, net, TOMORROW_FIRE, run_time=1.35)
        self.finish()


class S03HsGenes(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic", size=22)
        self.add(badge, tag)

        # Big single neuron schematic
        soma = Circle(radius=2.18, stroke_color=GRAY_CELL, stroke_width=4.0, fill_color=GRAY_CELL, fill_opacity=0.14).move_to([-0.15, -0.22, 0.0])
        dend_l1 = Line(soma.get_left() + UP * 0.85, soma.get_left() + LEFT * 1.35 + UP * 1.35, color=GRAY_CELL, stroke_width=4.0)
        dend_l2 = Line(soma.get_left() + DOWN * 0.05, soma.get_left() + LEFT * 1.55 + DOWN * 0.05, color=GRAY_CELL, stroke_width=4.0)
        dend_l3 = Line(soma.get_left() + DOWN * 0.90, soma.get_left() + LEFT * 1.35 + DOWN * 1.35, color=GRAY_CELL, stroke_width=4.0)
        axon = Line(soma.get_right(), soma.get_right() + RIGHT * 2.4, color=GRAY_CELL, stroke_width=5.0)
        nuc = RoundedRectangle(corner_radius=0.32, width=3.75, height=2.20,
                               stroke_color=TEXT, stroke_width=3.0, fill_color=BG, fill_opacity=0.88).move_to([-0.15, -0.22, 0.0])
        nuc_lab = T("nucleus", size=24, color=TEXT).move_to([-0.15, 0.62, 0.0])
        neuron = VGroup(dend_l1, dend_l2, dend_l3, axon, soma, nuc, nuc_lab)
        self.add(neuron)

        # Hex hops G7 -> High school on "nerve cells called"
        self.at("nerve cells called")
        badge_hop(self, badge, 1, run_time=0.6)

        self.at("turn on certain")
        # AMBER firing pulse crosses the neuron
        pulse_dot = Dot(dend_l2.get_start(), radius=0.13, color=AMBER)
        pulse_dot.layout_ok = True
        self.add(pulse_dot)
        self.play(
            MoveAlongPath(pulse_dot, Line(dend_l2.get_start(), axon.get_end())),
            soma.animate.set_stroke(AMBER, width=5.5),
            run_time=1.35,
        )
        self.remove(pulse_dot)
        self.play(soma.animate.set_stroke(GRAY_CELL, width=4.0), run_time=0.35)

        act_gene = RoundedRectangle(corner_radius=0.10, width=1.95, height=0.50,
                                    stroke_color=GRAY_CELL, stroke_width=3.0, fill_color=GRAY_CELL, fill_opacity=0.25).move_to([-0.86, 0.06, 0.0])
        act_lab = T("activity gene", size=22, color=TEXT).move_to(act_gene)
        gene_on = SurroundingRectangle(act_gene, color=INPUT_W, stroke_width=3.5, buff=0.06, corner_radius=0.12)
        on_txt = T("gene on", size=22, color=INPUT_W, weight=BOLD).move_to([1.02, 0.06, 0.0])
        self.play(FadeIn(act_gene), FadeIn(act_lab), Create(gene_on), FadeIn(on_txt), run_time=0.75)

        self.at("at a chosen time")
        allowed = boxed_label("Tagging allowed", color=INPUT_W, size=24, pad=0.16).move_to([-0.15, 2.55, 0.0])
        lbl_gene = RoundedRectangle(corner_radius=0.10, width=1.95, height=0.50,
                                    stroke_color=GRAY_CELL, stroke_width=3.0, fill_color=GRAY_CELL, fill_opacity=0.20).move_to([-0.86, -0.82, 0.0])
        lbl_txt = T("label gene", size=22, color=TEXT).move_to(lbl_gene)
        sig_arr = Arrow(act_gene.get_bottom() + DOWN * 0.06, lbl_gene.get_top() + UP * 0.06,
                        buff=0, color=INPUT_W, stroke_width=3.5, max_tip_length_to_length_ratio=0.35)
        self.play(FadeIn(allowed), FadeIn(lbl_gene), FadeIn(lbl_txt), Create(sig_arr), run_time=0.8)

        self.at("lasting label")
        self.play(
            lbl_gene.animate.set_stroke(CYAN, width=4.0).set_fill(CYAN, opacity=0.35),
            FadeOut(gene_on), FadeOut(on_txt), FadeOut(sig_arr),
            run_time=0.85,
        )
        lasting_txt = T("stays on", size=22, color=CYAN, weight=BOLD).move_to([1.02, -0.82, 0.0])
        self.play(FadeIn(lasting_txt), run_time=0.5)

        self.at("keep making")
        rng = np.random.default_rng(11)
        prot_dots = VGroup()
        placed = 0
        while placed < 18:
            ang = rng.uniform(0, TAU)
            rad = rng.uniform(1.38, 1.98)
            dx, dy = rad * np.cos(ang), rad * np.sin(ang)
            if abs(dx) < 2.02 and abs(dy) < 1.24:
                continue
            p = soma.get_center() + np.array([dx, dy, 0.0])
            d = Dot(p, radius=0.075, color=CYAN)
            d.layout_ok = True
            prot_dots.add(d)
            placed += 1
        self.play(LaggedStart(*[FadeIn(d, scale=0.6) for d in prot_dots], lag_ratio=0.07), run_time=1.35)

        self.at("glows under special")
        beam = light_beam(soma, label_text="Viewing light", direction="top", size=24, height=0.65)
        beam.move_to([-0.15, soma.get_top()[1] + 0.40, 0.0])
        beam.lab.next_to(beam.poly, UP, buff=0.08)
        # Fluorescent glow halos behind each marker dot
        glow_halos = VGroup()
        for d in prot_dots:
            outer = Circle(radius=0.26, stroke_width=0, fill_color=CYAN, fill_opacity=0.26).move_to(d.get_center())
            inner = Circle(radius=0.16, stroke_width=0, fill_color="#C8FBFF", fill_opacity=0.55).move_to(d.get_center())
            outer.layout_ok = True
            inner.layout_ok = True
            glow_halos.add(outer, inner)
        glow_halos.set_z_index(-1)
        glow_halos.set_opacity(0)
        self.add(glow_halos)
        self.play(
            FadeOut(allowed),
            FadeIn(beam),
            glow_halos.animate.set_opacity(1),
            *[d.animate.set_color("#E6FFFF").scale(1.55) for d in prot_dots],
            run_time=0.75,
        )
        self.finish()


class S04HsWindow(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        net = build_network(center=[0.45, 0.70, 0.0], scale=0.86)
        wbar = build_window_bar([0.55, -2.55, 0.0], width=7.5, height=0.62, with_drug=True)
        tag = scope_tag("schematic", size=22)
        self.add(badge, net, wbar, tag)

        cursor = Triangle(color=GOLD, fill_color=GOLD, fill_opacity=1.0).scale(0.14)
        cursor.move_to([wbar.x0, wbar.y_center - 0.48, 0])
        cursor.layout_ok = True
        self.add(cursor)

        self.at("a drug")
        # First Closed interval: firing yields NO rings
        self.play(cursor.animate.move_to([wbar.segs[0].get_center()[0], wbar.y_center - 0.48, 0]), run_time=0.6)
        flash_network(self, net, [1, 2], run_time=1.1)

        self.at("chosen time")
        # Open interval: move cursor to middle and fire MAIN_TAGGED
        self.play(cursor.animate.move_to([wbar.segs[1].get_center()[0], wbar.y_center - 0.48, 0]), run_time=0.75)
        flash_network(self, net, MAIN_TAGGED, run_time=1.15, stay_lit=True)

        self.at("tags made inside")
        rings = VGroup(*[add_ring(net, i) for i in MAIN_TAGGED])
        self.play(Create(rings), *reset_cells(net, MAIN_TAGGED), run_time=0.95)

        self.at("activity outside")
        self.play(cursor.animate.move_to([wbar.segs[2].get_center()[0], wbar.y_center - 0.48, 0]), run_time=0.8)
        flash_network(self, net, [5, 7], run_time=1.1)
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        net = build_network(center=[0.35, 0.15, 0.0], scale=1.00, tagged=MAIN_TAGGED)
        tag = scope_tag("schematic", size=22)
        self.add(badge, net, tag)

        # Glide network left for the 3 small object icons
        self.play(net.animate.scale(0.68).move_to([-3.55, -0.35, 0.0]), run_time=0.7)

        r1 = VGroup(_cue_card_icon(), T("Behavioral scientist", size=26, color=TEXT, weight=BOLD)).arrange(RIGHT, buff=0.35)
        r2 = VGroup(_electrode_icon(), T("Sensory physiologist", size=26, color=TEXT, weight=BOLD)).arrange(RIGHT, buff=0.35)
        r3 = VGroup(_bottles_icon(), T("Nutrition researcher", size=26, color=TEXT, weight=BOLD)).arrange(RIGHT, buff=0.35)
        rows = VGroup(r1, r2, r3).arrange(DOWN, buff=0.72, aligned_edge=LEFT).move_to([2.35, -0.15, 0.0])

        self.at("behavioral scientists")
        self.play(FadeIn(r1, shift=LEFT * 0.2), run_time=0.55)

        self.at("sensory physiologists")
        self.play(FadeIn(r2, shift=LEFT * 0.2), run_time=0.55)

        self.at("nutrition researchers")
        self.play(FadeIn(r3, shift=LEFT * 0.2), run_time=0.55)

        rest = max(0.2, self.narration_s - 0.7 - self.elapsed())
        self.wait(rest)
        self.play(FadeOut(rows), net.animate.scale(1.0 / 0.68).move_to([0.35, 0.15, 0.0]), run_time=0.65)
        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        net = build_network(center=[0.35, 0.10, 0.0], scale=1.00, tagged=MAIN_TAGGED)
        tag = scope_tag("schematic", size=22)
        self.add(badge, net, tag)

        # Hop HS -> College on "the glow lets"
        self.at("the glow lets")
        badge_hop(self, badge, 2, run_time=0.6)

        vbeam = light_beam(net, label_text="Viewing light", direction="top", size=24, height=0.65)
        # Fluorescent glow halos and bright rings on tagged cells while viewing light is on
        glow_halos = VGroup()
        glow_anims = []
        reset_glow_anims = []
        for idx in MAIN_TAGGED:
            c = net.cells[idx]
            r = net.rings[idx]
            outer = Circle(radius=0.58, stroke_width=0, fill_color=CYAN, fill_opacity=0.22).move_to(c.get_center())
            inner = Circle(radius=0.44, stroke_width=0, fill_color="#C8FBFF", fill_opacity=0.48).move_to(c.get_center())
            outer.layout_ok = True
            inner.layout_ok = True
            glow_halos.add(outer, inner)
            glow_anims.append(c.animate.set_fill("#B8FAFF", opacity=0.72).set_stroke("#E6FFFF", width=4.5))
            glow_anims.append(r.animate.set_stroke("#E6FFFF", width=6.5))
            reset_glow_anims.append(c.animate.set_fill(GRAY_CELL, opacity=0.34).set_stroke(GRAY_CELL, width=3.6))
            reset_glow_anims.append(r.animate.set_stroke(CYAN, width=4.5))
        glow_halos.set_z_index(-1)
        glow_halos.set_opacity(0)
        self.add(glow_halos)
        # Pointer indicating the tagged cells
        ptr_target = net.rings[6].get_right() + RIGHT * 0.06
        ptr_start = ptr_target + np.array([0.95, 0.25, 0.0])
        ptr_arr = Arrow(ptr_start, ptr_target, buff=0, color=CYAN, stroke_width=4.5, max_tip_length_to_length_ratio=0.32)
        ptr_lab = T("Tagged cells", size=24, color=CYAN, weight=BOLD).next_to(ptr_start, RIGHT, buff=0.10)
        pointer = VGroup(ptr_arr, ptr_lab)
        self.play(
            FadeIn(vbeam),
            glow_halos.animate.set_opacity(1),
            *glow_anims,
            FadeIn(pointer),
            run_time=0.55,
        )
        self.wait(1.15)
        self.play(
            FadeOut(vbeam),
            FadeOut(glow_halos),
            FadeOut(pointer),
            *reset_glow_anims,
            run_time=0.45,
        )

        self.at("light")
        # Add light-sensitive switch icons beside each ringed cell (cells stay at rest: no light beam is on)
        sw_group = VGroup()
        for idx in MAIN_TAGGED:
            sw = _switch_icon("activate").move_to(net.cells[idx].get_top() + UP * 0.22)
            net.switches[idx] = sw
            sw_group.add(sw)
        sw_lab = T("Light switch protein", size=24, color=LIGHT_G, weight=BOLD).move_to([0.35, 2.35, 0.0])
        self.play(FadeIn(sw_group, shift=DOWN * 0.10), FadeIn(sw_lab), run_time=0.75)

        self.at("now record pulses")
        # Shift existing network + switch icons smoothly left (no Transform morphing)
        moving = VGroup(net, sw_group)
        self.play(
            FadeOut(sw_lab),
            moving.animate.scale(0.84).move_to([-1.55, -0.20, 0.0]),
            run_time=0.65,
        )
        net.cell_radius = 0.33 * 0.84
        tip = net.cells[OUT_IDX].get_right() + RIGHT * 0.03
        shaft = Line(tip, tip + RIGHT * (0.65 * 0.84), color=OUTPUT_P, stroke_width=4)
        cap = Dot(tip, radius=0.07 * 0.84, color=OUTPUT_P)
        electrode = VGroup(shaft, cap)
        net.electrode = electrode

        in_arr = input_arrow(net, "Usual input", color=INPUT_W, size=24)
        tf = build_trace_frame([3.75, -0.20, 0.0], width=4.4, height=1.55, label="Usual input", color=OUTPUT_P)
        prog = ValueTracker(0.0)
        lt = live_trace_curve(tf, SPIKES_NORMAL, prog, color=OUTPUT_P)
        self.play(FadeIn(electrode), FadeIn(in_arr), FadeIn(tf), run_time=0.45)
        self.add(lt)

        # Drive live trace alongside clean pulses (no leftover dots)
        flash_network(self, net, MAIN_TAGGED, run_time=0.85)
        self.play(prog.animate.set_value(0.55), run_time=0.95)
        flash_network(self, net, MAIN_TAGGED, run_time=0.85)
        self.play(prog.animate.set_value(1.0), run_time=0.90)
        static_ref = static_trace_curve(tf, SPIKES_NORMAL, color=OUTPUT_P)
        self.remove(lt)
        self.add(static_ref)

        self.at("more pulses")
        # Brief equal-duration slow vs fast trace comparison, drawn live
        tf_slow = build_trace_frame([3.75, 0.90, 0.0], width=4.4, height=1.20, label="Slower firing", color=OUTPUT_P)
        tf_fast = build_trace_frame([3.75, -1.25, 0.0], width=4.4, height=1.20, label="Faster firing", color=OUTPUT_P)
        p_slow = ValueTracker(0.0)
        p_fast = ValueTracker(0.0)
        l_slow = live_trace_curve(tf_slow, SPIKES_SLOW, p_slow, color=OUTPUT_P)
        l_fast = live_trace_curve(tf_fast, SPIKES_FAST, p_fast, color=OUTPUT_P)
        self.play(FadeOut(VGroup(tf, static_ref)), run_time=0.25)
        self.play(FadeIn(tf_slow), FadeIn(tf_fast), run_time=0.35)
        self.add(l_slow, l_fast)
        self.play(p_slow.animate.set_value(1.0), p_fast.animate.set_value(1.0), run_time=1.35)
        tr_slow = static_trace_curve(tf_slow, SPIKES_SLOW, color=OUTPUT_P)
        tr_fast = static_trace_curve(tf_fast, SPIKES_FAST, color=OUTPUT_P)
        self.remove(l_slow, l_fast)
        self.add(tr_slow, tr_fast)
        self.wait(0.75)
        self.play(FadeOut(VGroup(tf_slow, tr_slow, tf_fast, tr_fast)), run_time=0.3)
        self.play(FadeIn(tf), FadeIn(static_ref), run_time=0.35)
        self.finish()


class S07ColSufficiency(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        net = build_network(center=[-1.55, -0.25, 0.0], scale=0.84, tagged=MAIN_TAGGED, switch_mode="activate", with_electrode=True)
        in_arr = input_arrow(net, "Usual input", color=INPUT_W, size=24).set_opacity(0.22)
        ref_tf = build_trace_frame([3.75, 1.00, 0.0], width=4.3, height=1.15, label="Usual input (ref)", color=OUTPUT_P, label_size=22)
        ref_tr = static_trace_curve(ref_tf, SPIKES_NORMAL, color=OUTPUT_P)
        cur_tf = build_trace_frame([3.75, -1.05, 0.0], width=4.3, height=1.35, label="Light on tagged cells", color=OUTPUT_P, label_size=22)
        tag = scope_tag("schematic, this network", size=22)
        self.add(badge, net, in_arr, ref_tf, ref_tr, cur_tf, tag)

        sbeam = light_beam(net, label_text="Switch light", direction="top", size=24, height=0.62)
        prog = ValueTracker(0.0)
        lt = live_trace_curve(cur_tf, SPIKES_SUFF_ON + SPIKES_SUFF_BG, prog, color=OUTPUT_P)
        self.add(lt)

        self.at("activating the tagged")
        self.play(FadeIn(sbeam), run_time=0.45)
        self.play(prog.animate.set_value(0.36), run_time=1.0)
        flash_network(self, net, MAIN_TAGGED, run_time=1.0)
        self.play(prog.animate.set_value(0.68), run_time=0.95)
        # Light ends -> back to sparse background spikes
        self.play(FadeOut(sbeam), prog.animate.set_value(1.0), run_time=1.0)
        st = static_trace_curve(cur_tf, SPIKES_SUFF_ON + SPIKES_SUFF_BG, color=OUTPUT_P)
        self.remove(lt)
        self.add(st)

        self.at("enough to drive it")
        lbl1 = T("Enough to drive it", size=28, color=GOLD, weight=BOLD).move_to([3.75, -2.25, 0.0])
        self.play(FadeIn(lbl1, shift=UP * 0.08), run_time=0.55)

        self.at("sufficiency")
        lbl2 = T("Sufficiency test", size=28, color=TEXT, weight=BOLD).move_to([-1.55, -2.65, 0.0])
        self.play(FadeIn(lbl2, shift=UP * 0.08), run_time=0.55)
        self.finish()


class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        net = build_network(center=[-1.55, -0.10, 0.0], scale=0.82, tagged=MAIN_TAGGED, switch_mode="quiet", with_electrode=True)
        ver_lab = T("Quieting version", size=26, color=LIGHT_G, weight=BOLD).move_to([-1.55, -2.08, 0.0])
        in_arr = input_arrow(net, "Usual input", color=INPUT_W, size=24)
        tf_ref = build_trace_frame([3.75, 1.00, 0.0], width=4.3, height=1.20, label="Usual input", color=OUTPUT_P, label_size=24)
        tf_q = build_trace_frame([3.75, -0.95, 0.0], width=4.3, height=1.20, label="Tagged cells quiet", color=OUTPUT_P, label_size=24)
        tag = scope_tag("schematic", size=22)
        self.add(badge, net, ver_lab, in_arr, tf_ref, tf_q, tag)

        # First: usual input drives normal response
        prog1 = ValueTracker(0.0)
        lt1 = live_trace_curve(tf_ref, SPIKES_NORMAL, prog1, color=OUTPUT_P)
        self.add(lt1)
        self.at("usual input drives")
        flash_network(self, net, MAIN_TAGGED, run_time=1.05)
        self.play(prog1.animate.set_value(1.0), run_time=1.15)
        st1 = static_trace_curve(tf_ref, SPIKES_NORMAL, color=OUTPUT_P)
        self.remove(lt1)
        self.add(st1)

        # Second: same input with quieting light -> flat baseline
        sbeam = light_beam(net, label_text="Switch light", direction="top", size=24, height=0.58)
        prog2 = ValueTracker(0.0)
        lt2 = live_trace_curve(tf_q, SPIKES_FLAT, prog2, color=OUTPUT_P)
        self.add(lt2)
        self.at("quieted")
        self.play(FadeIn(sbeam), run_time=0.4)
        self.play(prog2.animate.set_value(1.0), run_time=1.1)
        st2 = static_trace_curve(tf_q, SPIKES_FLAT, color=OUTPUT_P)
        self.remove(lt2)
        self.add(st2)

        self.at("did we test")
        q = question_card("Enough, or needed?", y=-2.85, color=GOLD, size=32)
        self.play(FadeIn(q, shift=UP * 0.08), run_time=0.55)
        self.finish()


class S09Pause(PredictPause):
    QUESTION = "Enough, or needed?"
    SECONDS = 4.5
    CARD = {"y": -2.90, "size": 32}
    RING_AT = (5.85, -2.42, 0)

    def backdrop(self):
        net = build_network(center=[-1.55, -0.10, 0.0], scale=0.82, tagged=MAIN_TAGGED, switch_mode="quiet", with_electrode=True)
        ver_lab = T("Quieting version", size=26, color=LIGHT_G, weight=BOLD).move_to([-1.55, -2.08, 0.0])
        in_arr = input_arrow(net, "Usual input", color=INPUT_W, size=24)
        sbeam = light_beam(net, label_text="Switch light", direction="top", size=24, height=0.58)
        tf_ref = build_trace_frame([3.75, 1.00, 0.0], width=4.3, height=1.20, label="Usual input", color=OUTPUT_P, label_size=24)
        st1 = static_trace_curve(tf_ref, SPIKES_NORMAL, color=OUTPUT_P)
        tf_q = build_trace_frame([3.75, -0.95, 0.0], width=4.3, height=1.20, label="Tagged cells quiet", color=OUTPUT_P, label_size=24)
        st2 = static_trace_curve(tf_q, SPIKES_FLAT, color=OUTPUT_P)
        tag = scope_tag("schematic", size=22)
        return VGroup(net, ver_lab, in_arr, sbeam, tf_ref, st1, tf_q, st2, tag)


class S10ColNecessity(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        net = build_network(center=[-1.55, -0.10, 0.0], scale=0.82, tagged=MAIN_TAGGED, switch_mode="quiet", with_electrode=True)
        ver_lab = T("Quieting version", size=26, color=LIGHT_G, weight=BOLD).move_to([-1.55, -2.08, 0.0])
        in_arr = input_arrow(net, "Usual input", color=INPUT_W, size=24)
        sbeam = light_beam(net, label_text="Switch light", direction="top", size=24, height=0.58)
        tf_ref = build_trace_frame([3.75, 1.00, 0.0], width=4.3, height=1.20, label="Usual input", color=OUTPUT_P, label_size=24)
        st1 = static_trace_curve(tf_ref, SPIKES_NORMAL, color=OUTPUT_P)
        tf_q = build_trace_frame([3.75, -0.95, 0.0], width=4.3, height=1.20, label="Tagged cells quiet", color=OUTPUT_P, label_size=24)
        st2 = static_trace_curve(tf_q, SPIKES_FLAT, color=OUTPUT_P)
        tag = scope_tag("schematic", size=22)
        self.add(badge, net, ver_lab, in_arr, sbeam, tf_ref, st1, tf_q, st2, tag)

        self.at("seem to be needed")
        ans = T("May be needed", size=30, color=GOLD, weight=BOLD).move_to([3.75, -2.15, 0.0])
        self.play(FadeIn(ans, shift=UP * 0.08), run_time=0.55)

        self.at("same input")
        hl_left = in_arr.get_left()[0] - 0.08
        hl_right = min(in_arr.get_right()[0] + 0.02, net.rings[0].get_left()[0] - 0.08)
        hl_bot = in_arr.get_bottom()[1] - 0.09
        hl_top = in_arr.get_top()[1] + 0.09
        hl_in = RoundedRectangle(
            corner_radius=0.10,
            width=hl_right - hl_left,
            height=hl_top - hl_bot,
            color=INPUT_W,
            stroke_width=3.5,
        ).move_to([(hl_left + hl_right) / 2, (hl_bot + hl_top) / 2, 0.0])
        hl_in.layout_ok = True
        self.play(Create(hl_in), run_time=0.55)

        self.at("response disappeared")
        hl_q = SurroundingRectangle(tf_q.box, color=GOLD, stroke_width=4.0, buff=0.06, corner_radius=0.12)
        hl_q.layout_ok = True
        self.play(Create(hl_q), FadeOut(hl_in), run_time=0.6)

        self.at("necessity")
        nt = T("Necessity test", size=28, color=TEXT, weight=BOLD).move_to([-1.55, -2.65, 0.0])
        self.play(FadeIn(nt, shift=UP * 0.08), run_time=0.55)
        self.finish()


class S11GradLight(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        net = build_network(center=[-1.55, -0.10, 0.0], scale=0.82, tagged=MAIN_TAGGED, switch_mode=None, with_electrode=True)
        lbl = T("Marker only", size=26, color=CYAN, weight=BOLD).move_to([-1.55, -2.10, 0.0])
        in_arr = input_arrow(net, "Usual input", color=INPUT_W, size=24)
        tf_off = build_trace_frame([3.75, 1.00, 0.0], width=4.3, height=1.20, label="No light", color=OUTPUT_P, label_size=24)
        tf_on = build_trace_frame([3.75, -0.95, 0.0], width=4.3, height=1.20, label="With light", color=OUTPUT_P, label_size=24)
        tag = scope_tag("schematic", size=22)
        self.add(badge, net, lbl, in_arr, tf_off, tf_on, tag)

        # Hop College -> Graduate on "that conclusion needs"
        self.at("that conclusion needs")
        badge_hop(self, badge, 3, run_time=0.6)

        self.at("test cells tagged")
        prog1 = ValueTracker(0.0)
        lt1 = live_trace_curve(tf_off, SPIKES_NORMAL, prog1, color=OUTPUT_P)
        self.add(lt1)
        flash_network(self, net, MAIN_TAGGED, run_time=1.05)
        self.play(prog1.animate.set_value(1.0), run_time=1.0)
        st1 = static_trace_curve(tf_off, SPIKES_NORMAL, color=OUTPUT_P)
        self.remove(lt1)
        self.add(st1)

        sbeam = light_beam(net, label_text="Switch light", direction="top", size=24, height=0.58)
        self.at("with and without")
        self.play(FadeIn(sbeam), run_time=0.45)
        flash_network(self, net, MAIN_TAGGED, run_time=1.0)

        self.at("should stay the same")
        prog2 = ValueTracker(0.0)
        lt2 = live_trace_curve(tf_on, SPIKES_NORMAL, prog2, color=OUTPUT_P)
        self.add(lt2)
        flash_network(self, net, MAIN_TAGGED, run_time=1.05)
        self.play(prog2.animate.set_value(1.0), run_time=0.9)
        st2 = static_trace_curve(tf_on, SPIKES_NORMAL, color=OUTPUT_P)
        self.remove(lt2)
        self.add(st2)

        self.at("a drop")
        hypo = static_trace_curve(tf_on, SPIKES_FLAT, color=OUTPUT_P, dashed=True)
        fail_lab = T("If control fails", size=26, color=GOLD, weight=BOLD).move_to([3.75, -2.15, 0.0])
        self.play(FadeOut(st2, run_time=0.25), Create(hypo, run_time=0.55), FadeIn(fail_lab, shift=UP * 0.08, run_time=0.55))
        self.finish()


class S12GradSpecificity(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic", size=22)
        # Part 1: Open window + "Other activity" tags cell 2
        net1 = build_network(center=[0.45, 0.70, 0.0], scale=0.86, tagged=MAIN_TAGGED)
        wbar = build_window_bar([0.55, -2.55, 0.0], width=7.5, height=0.60, with_drug=True)
        other_arr = input_arrow(net1, "Other activity", color=INPUT_W, size=22, targets=(2,))
        self.add(badge, net1, wbar, tag)

        self.at("also tags cells")
        self.play(FadeIn(other_arr), run_time=0.45)
        flash_network(self, net1, [2], run_time=1.05, stay_lit=True)
        r2 = add_ring(net1, 2)
        self.play(Create(r2), *reset_cells(net1, [2]), run_time=0.7)

        # Part 2: Control network tagged in a different situation
        self.at("different situation")
        net2 = build_network(center=[-1.55, -0.10, 0.0], scale=0.82, tagged=OTHER_TAGGED, switch_mode="quiet", with_electrode=True)
        lbl = T("Tagged in a different situation", size=24, color=CYAN, weight=BOLD).move_to([-1.45, -2.85, 0.0])
        in_arr = input_arrow(net2, "Usual input", color=INPUT_W, size=24)
        tf_off = build_trace_frame([3.75, 1.00, 0.0], width=4.3, height=1.20, label="No light", color=OUTPUT_P, label_size=24)
        tf_on = build_trace_frame([3.75, -0.95, 0.0], width=4.3, height=1.20, label="With light", color=OUTPUT_P, label_size=24)
        self.play(
            FadeOut(net1), FadeOut(r2), FadeOut(wbar), FadeOut(other_arr),
            FadeIn(net2), FadeIn(lbl), FadeIn(in_arr), FadeIn(tf_off), FadeIn(tf_on),
            run_time=0.65,
        )

        prog1 = ValueTracker(0.0)
        lt1 = live_trace_curve(tf_off, SPIKES_NORMAL, prog1, color=OUTPUT_P)
        self.add(lt1)
        anims1, dots1 = make_pulse_anims(net2, MAIN_TAGGED, run_time=0.90)
        self.add(dots1)
        self.play(*anims1, prog1.animate.set_value(1.0), run_time=0.90)
        self.remove(dots1)
        self.play(*reset_cells(net2, MAIN_TAGGED), run_time=0.25)
        st1 = static_trace_curve(tf_off, SPIKES_NORMAL, color=OUTPUT_P)
        self.remove(lt1)
        self.add(st1)

        # Aim the green Switch light beam at the tagged bottom row (OTHER_TAGGED = [1, 2, 5, 7])
        tagged_bot_group = VGroup(*[net2.cells[i] for i in OTHER_TAGGED])
        bx_left = tagged_bot_group.get_left()[0] - 0.12
        bx_right = tagged_bot_group.get_right()[0] + 0.12
        bx_mid = (bx_left + bx_right) / 2
        by_top = net2.cells[1].get_center()[1] + 0.15
        by_bot = tagged_bot_group.get_bottom()[1] - 0.58
        sbeam_poly = Polygon(
            [bx_mid - 0.55, by_bot, 0],
            [bx_mid + 0.55, by_bot, 0],
            [bx_right, by_top, 0],
            [bx_left, by_top, 0],
            stroke_color=LIGHT_G, stroke_width=2.0, fill_color=LIGHT_G, fill_opacity=0.24,
        )
        sbeam_poly.layout_ok = True
        sbeam_lab = T("Switch light", size=24, color=LIGHT_G, weight=BOLD).next_to(sbeam_poly, DOWN, buff=0.08)
        sbeam = VGroup(sbeam_poly, sbeam_lab)
        self.at("quiet them")
        self.play(FadeIn(sbeam), run_time=0.45)

        self.at("should remain")
        prog2 = ValueTracker(0.0)
        lt2 = live_trace_curve(tf_on, SPIKES_NORMAL, prog2, color=OUTPUT_P)
        self.add(lt2)
        anims2, dots2 = make_pulse_anims(net2, MAIN_TAGGED, run_time=0.90)
        self.add(dots2)
        self.play(*anims2, prog2.animate.set_value(1.0), run_time=0.90)
        self.remove(dots2)
        self.play(*reset_cells(net2, MAIN_TAGGED), run_time=0.25)
        st2 = static_trace_curve(tf_on, SPIKES_NORMAL, color=OUTPUT_P)
        self.remove(lt2)
        self.add(st2)

        self.at("if it disappears")
        hypo = static_trace_curve(tf_on, SPIKES_FLAT, color=OUTPUT_P, dashed=True)
        fail_lab = T("If control fails", size=26, color=GOLD, weight=BOLD).move_to([3.75, -2.15, 0.0])
        self.play(FadeOut(st2, run_time=0.25), Create(hypo, run_time=0.55), FadeIn(fail_lab, shift=UP * 0.08, run_time=0.55))
        self.finish()


class S13GradLimit(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic", size=22)
        net1 = build_network(center=[0.45, 0.70, 0.0], scale=0.86)
        wbar = build_window_bar([0.55, -2.55, 0.0], width=7.5, height=0.60, with_drug=True)
        self.add(badge, net1, wbar, tag)

        # Today: 5 firing cells, 4 gain rings, 1 missed
        firing = MAIN_TAGGED + [1]
        self.at("imperfect")
        flash_network(self, net1, firing, run_time=1.25, stay_lit=True)
        rings = VGroup(*[add_ring(net1, i) for i in MAIN_TAGGED])
        missed_lab = T("Missed", size=24, color=AMBER, weight=BOLD).next_to(net1.cells[1], LEFT, buff=0.22)
        self.play(Create(rings), *reset_cells(net1, MAIN_TAGGED), FadeIn(missed_lab), run_time=0.85)

        self.at("applies to the tagged")
        net2 = build_network(center=[-1.55, -0.05, 0.0], scale=0.82, tagged=MAIN_TAGGED, switch_mode="quiet", with_electrode=True)
        tm = build_time_marker([-1.55, -2.75, 0.0], left_label="Today", right_label="Tomorrow", width=3.8, initial=1.0)
        tf_ref = build_trace_frame([3.75, 1.00, 0.0], width=4.3, height=1.20, label="Usual input", color=OUTPUT_P, label_size=24)
        st1 = static_trace_curve(tf_ref, SPIKES_NORMAL, color=OUTPUT_P)
        tf_q = build_trace_frame([3.75, -0.95, 0.0], width=4.3, height=1.20, label="Tagged cells quiet", color=OUTPUT_P, label_size=24)
        st2 = static_trace_curve(tf_q, SPIKES_FLAT, color=OUTPUT_P)
        self.play(
            FadeOut(net1), FadeOut(rings), FadeOut(wbar), FadeOut(missed_lab),
            FadeIn(net2), FadeIn(tm), FadeIn(tf_ref), FadeIn(st1), FadeIn(tf_q), FadeIn(st2),
            run_time=0.65,
        )

        self.at("at this time")
        clk = VGroup(_clock_icon(0.36), T("Time of test", size=26, color=GOLD, weight=BOLD)).arrange(RIGHT, buff=0.20)
        clk.move_to([3.75, -2.35, 0.0])
        self.play(FadeIn(clk, shift=UP * 0.08), run_time=0.55)
        self.finish()


class S14GradMethods(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        net = build_network(center=[0.35, 0.10, 0.0], scale=1.00, tagged=MAIN_TAGGED)
        tag = scope_tag("schematic", size=22)
        self.add(badge, net, tag)

        self.play(net.animate.scale(0.68).move_to([-3.55, -0.35, 0.0]), run_time=0.65)

        r1 = VGroup(_brain_map_icon(), T("Learning-activated cell map", size=24, color=TEXT, weight=BOLD)).arrange(RIGHT, buff=0.30)
        r2 = VGroup(_pain_trace_icon(), T("Pain circuits", size=24, color=TEXT, weight=BOLD)).arrange(RIGHT, buff=0.30)
        r3 = VGroup(_gut_brain_icon(), T("Gut-brain signaling", size=24, color=TEXT, weight=BOLD)).arrange(RIGHT, buff=0.30)
        rows = VGroup(r1, r2, r3).arrange(DOWN, buff=0.68, aligned_edge=LEFT).move_to([2.45, -0.15, 0.0])

        self.at("brain")
        self.play(FadeIn(r1, shift=LEFT * 0.2), run_time=0.55)

        self.at("causal tests")
        self.play(FadeIn(r2, shift=LEFT * 0.2), run_time=0.55)

        self.at("gut")
        self.play(FadeIn(r3, shift=LEFT * 0.2), run_time=0.55)

        rest = max(0.2, self.narration_s - 0.65 - self.elapsed())
        self.wait(rest)
        self.play(FadeOut(rows), net.animate.scale(1.0 / 0.68).move_to([0.35, 0.10, 0.0]), run_time=0.60)
        self.finish()


class S15Close(SpokenScene):
    def construct(self):
        # Right side: tagged network + two traces
        net = build_network(center=[3.70, 1.48, 0.0], scale=0.55, tagged=MAIN_TAGGED, switch_mode="quiet", with_electrode=True)
        in_arr = input_arrow(net, "Usual", color=INPUT_W, size=22)
        tf_ref = build_trace_frame([3.70, -0.82, 0.0], width=4.0, height=1.00, label="Usual input", color=OUTPUT_P, label_size=22)
        st1 = static_trace_curve(tf_ref, SPIKES_NORMAL, color=OUTPUT_P)
        tf_q = build_trace_frame([3.70, -2.42, 0.0], width=4.0, height=1.00, label="Tagged cells quiet", color=OUTPUT_P, label_size=22)

        # Left side: full HopLadder grown from the corner badge
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.65, y_bottom=-2.15, spacing=1.22, text_w=4.6, hex_h=0.58,
                        level_size=22, title_size=22, note_size=22)
        tag = scope_tag("schematic", size=22)

        self.add(lad, net, in_arr, tf_ref, st1, tf_q, tag)

        # Fill rungs bottom to top on the exact single-word cues from TASK.md
        self.at("activity")
        f0 = lad.fill(0, "Mark busy cells for later")
        self.play(FadeIn(f0, shift=RIGHT * 0.12), run_time=0.45)

        self.at("tagging")
        f1 = lad.fill(1, "Drug sets the tagging window")
        self.play(FadeIn(f1, shift=RIGHT * 0.12), run_time=0.45)

        self.at("active")
        f2 = lad.fill(2, "Test enough and needed")
        self.play(FadeIn(f2, shift=RIGHT * 0.12), run_time=0.45)

        self.at("chosen")
        f3 = lad.fill(3, "Check the result with controls")
        self.play(FadeIn(f3, shift=RIGHT * 0.12), run_time=0.45)

        self.at("test")
        sbeam = light_beam(net, label_text="Switch light", direction="top", size=22, height=0.45)
        prog = ValueTracker(0.0)
        lt = live_trace_curve(tf_q, SPIKES_FLAT, prog, color=OUTPUT_P)
        self.add(lt)
        self.play(FadeIn(sbeam), prog.animate.set_value(1.0), run_time=0.8)
        st2 = static_trace_curve(tf_q, SPIKES_FLAT, color=OUTPUT_P)
        self.remove(lt)
        self.add(st2)
        self.finish()


class S16End(EndCard):
    LINE = "Activity-dependent tagging marks cells active\nat a chosen time, so scientists can test them later."
