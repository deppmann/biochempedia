"""RNAi Knockdown, From Dimmer Switch to Rescue — ladder film (16 scenes, ~195 s).

COLOUR MAP (one colour per concept for the whole film, clearly distinct):
  C_DNA     = "#5B8DF6"  (BLUE)   — DNA (target gene and rescue copy)
  C_TARGET  = "#2EC4B6"  (TEAL)   — target gene region, its mRNAs, and target protein dots/bands
  C_OTHER   = "#8B93A1"  (GRAY)   — unrelated cellular material (other genes, non-target mRNAs,
                                     bystander proteins, equal sample loaded marks, dish rims)
  C_SIRNA   = "#F59E42"  (ORANGE) — every siRNA and guide strand (siRNA 1 flat tip, siRNA 2 pointed tip)
  C_AGO2    = "#B388EB"  (PURPLE) — Argonaute2 cutting enzyme
  C_WARN    = "#FC6255"  (RED)    — warnings only ('off-target', 'off-target not fully ruled out')
  C_SUPPORT = "#83C167"  (GREEN)  — 'Supports target role' only
  GOLD / TEXT from bp_style       — level badge active rung/label, Hex accents, predict question/ring

WORLD CARRIED ACROSS SCENES:
  A schematic mammalian cell culture dish holding growing cells -> zoomed into one schematic cell
  (nucleus with intact BLUE DNA + TEAL gene region, cytoplasm with TEAL and GRAY protein dots) ->
  paired two/three/four-lane schematic protein blot and Growth bar display -> back to the opening
  dish and dimmer slider beside the full HopLadder.

WHAT CHANGES IN EACH SPOKEN SCENE (and what drives it):
  s00_g7_hook       : Dish cells drift and slowly divide (fixed-seed drift + split); camera zooms
                      into one cell; TEAL protein dots drift independently; '?' chip pops & dots pulse.
  s02_g7_dimmer     : Schematic dimmer slider (ValueTracker) moves down; fewer new TEAL dots spawn
                      and existing TEAL dots fade out one by one while GRAY dots keep drifting;
                      BLUE DNA gently pulses unbroken.
  s03_hs_sirna      : Hex hops Grade 7->High school; TEAL & GRAY mRNAs copy off DNA and exit nucleus;
                      TEAL mRNA makes a TEAL dot at protein-making spot; ORANGE ds-siRNAs enter;
                      matching letter pattern highlights on ORANGE bar and TEAL mRNA.
  s04_hs_cut        : PURPLE Argonaute2 binds ORANGE ds-siRNA, peels off passenger strand; zoom inset
                      pairs ORANGE guide with TEAL mRNA (A-U, G-C) while GRAY drifts past; cuts TEAL
                      mRNA in middle, fragments separate; glides to 2nd TEAL mRNA and cuts it too;
                      existing TEAL protein dots stay put.
  s05_hs_uses       : Zoom collapses to small plain cell at left; 3 labeled schematic objects pop in
                      one per clause (petri dish, branching neuron, flask+virus) and clear cleanly.
  s06a_col_control  : Hex hops High school->College; two identical dishes receive ORANGE siRNAs
                      (control tagged 'matches no gene'); calendar ticks forward; Target TEAL dots
                      fade one by one; cells divide in both dishes.
  s06b_col_blot     : Dishes morph into 2-lane blot ('Control', 'Target siRNA') + paired Growth bars;
                      Y-shaped antibodies dock onto lanes and TEAL bands light up (bright vs dim).
  s07_col_predict   : Blot bands update to Control 100 units vs Treated 20 units (20% brightness);
                      Growth bars rise to equal height; predict question card fades in.
  s09_col_answer    : Question card clears; 'No.' pulses; arithmetic '100 - 20 = 80' then
                      '80 / 100 = 80% knockdown' builds; bracket marks '20% left' linked by dashed
                      '?' connector to equal growth bars.
  s10_grad_offtarget: Hex hops College->Graduate; 'Alternative result' blot+low growth bar;
                      cell close-up shows Argonaute2+guide 1 cutting TEAL, then short-stretch docking
                      to GRAY bystander (no cut, fewer GRAY dots, RED 'off-target'); guide 2 (pointed
                      tip) cuts another site on TEAL, ignores GRAY; 3-lane blot+growth GREEN tag.
  s11_grad_rescue   : Cell close-up adds intact BLUE 'Rescue copy' with outlined silent-change site;
                      rescue mRNA exits; inset links original & changed sites to same TEAL amino-acid
                      beads; Argonaute2 cuts original mRNA, misses rescue mRNA which makes TEAL dots;
                      4-lane blot + growth returns GREEN 'Supports target role' + RED warning note.
  s12_grad_enabled  : Rescue collapses to plain cell at left; 3 labeled schematic objects pop in one
                      per phrase (screening plate, membrane ion pore, medicine vial) and clear.
  s13_close         : Corner badge expands into full HopLadder (here=3) at left; cell dish + dimmer
                      slider run gently at right; four rung titles fill on the specified cues.
"""

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film colour map
C_DNA = "#5B8DF6"       # BLUE   — DNA (target and rescue)
C_TARGET = "#2EC4B6"    # TEAL   — target gene region, mRNA, protein
C_OTHER = "#8B93A1"     # GRAY   — unrelated genes, mRNA, bystander protein, sample load
C_SIRNA = "#F59E42"     # ORANGE — every siRNA and guide strand
C_AGO2 = "#B388EB"      # PURPLE — Argonaute2 enzyme
C_WARN = "#FC6255"      # RED    — warnings only
C_SUPPORT = "#83C167"   # GREEN  — 'Supports target role' only

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Level badge helper
def level_badge(level_index):
    """Mini HopLadder in the fixed top-left zone: x in [-6.3, -3.6], y in [1.7, 3.5]."""
    x = -6.02
    half = 0.20
    y0 = 1.92
    sp = 0.36
    top_y = y0 + 3 * sp
    rails = VGroup(*[
        Line([x + s * half, y0 - 0.14, 0], [x + s * half, top_y + 0.36, 0], color=TEXT, stroke_width=3)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y0 + i * sp, 0], [x + half, y0 + i * sp, 0], color=TEXT, stroke_width=4)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([x - half * 0.85, y0 + level_index * sp, 0],
                [x + half * 0.85, y0 + level_index * sp, 0],
                color=GOLD, stroke_width=4)
    gold.layout_ok = True
    hexm = hex_mascot(0.32)
    hexm.move_to([x, y0 + level_index * sp + hexm.height / 2 + 0.02, 0])
    hexm.layout_ok = True
    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    # Keep label comfortably inside x <= -3.6
    max_w = 1.98
    if label.width > max_w:
        label.scale(max_w / label.width)
    label.move_to([x + half + 0.18, y0 + 1.5 * sp, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold, hexm, label)
    g.rails, g.rungs, g.gold, g.hex, g.label = rails, rungs, gold, hexm, label
    g.x, g.half, g.y0, g.sp, g.idx = x, half, y0, sp, level_index
    return g


def badge_hop(scene, badge, new_idx, run_time=0.58):
    """Hop Hex up one rung on the badge, move gold, swap the level name, subtle pulse."""
    target_y = badge.y0 + new_idx * badge.sp
    target_hex = np.array([badge.x, target_y + badge.hex.height / 2 + 0.02, 0.0])
    new_label = T(LEVEL_NAMES[new_idx], size=32, color=GOLD, weight=BOLD)
    max_w = 1.98
    if new_label.width > max_w:
        new_label.scale(max_w / new_label.width)
    new_label.move_to([badge.x + badge.half + 0.18, badge.y0 + 1.5 * badge.sp, 0], aligned_edge=LEFT)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to([badge.x, target_y, 0]),
        swap(badge.label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(badge.label)
    badge.label = new_label
    badge.add(new_label)
    badge.idx = new_idx
    scene.play(badge.animate.scale(1.12), rate_func=there_and_back, run_time=0.22)


# ------------------------------------------------------------------ Reusable schematic builders
def make_dna(center=ORIGIN, width=2.8, target_frac=(0.38, 0.62), seed=7, stroke_w=5, label_target=False):
    """Intact BLUE DNA double-line bar with GRAY gene bands and one highlighted TEAL target region."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    x0, x1 = -width / 2, width / 2
    y_off = 0.09
    top = Line([x0, y_off, 0], [x1, y_off, 0], color=C_DNA, stroke_width=stroke_w)
    bot = Line([x0, -y_off, 0], [x1, -y_off, 0], color=C_DNA, stroke_width=stroke_w)
    bands = VGroup()
    t0 = x0 + target_frac[0] * width
    t1 = x0 + target_frac[1] * width
    for i in range(9):
        bx = x0 + (i + 0.5) * width / 9
        if t0 - 0.04 <= bx <= t1 + 0.04:
            continue
        bw = rng.uniform(0.08, 0.14)
        b = Rectangle(width=bw, height=0.24, stroke_width=0, fill_color=C_OTHER, fill_opacity=0.85)
        b.move_to([bx, 0, 0])
        bands.add(b)
    target = RoundedRectangle(
        corner_radius=0.05, width=(t1 - t0), height=0.28,
        stroke_color=C_TARGET, stroke_width=2.5, fill_color=C_TARGET, fill_opacity=0.55
    ).move_to([(t0 + t1) / 2, 0, 0])
    g = VGroup(bands, target, top, bot).move_to(c)
    g.top, g.bot, g.target, g.bands = top, bot, target, bands
    if label_target:
        lab = T("target gene", size=24, color=C_TARGET).next_to(target, DOWN, buff=0.16)
        g.add(lab)
        g.target_label = lab
    return g


def make_drift_dots(center, n, r_inner, r_outer, color, radius=0.08, seed=11, speed=0.28):
    """Create n schematic protein dots drifting softly inside the annulus [r_inner, r_outer]."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    dots = VGroup()
    for _ in range(n):
        ang = rng.uniform(0, TAU)
        rad = rng.uniform(r_inner, r_outer)
        d = Dot(c + np.array([rad * np.cos(ang), rad * np.sin(ang), 0.0]),
                radius=radius, color=color, fill_opacity=0.95)
        d._phase = rng.uniform(0, TAU)
        d._vx = rng.uniform(-speed, speed)
        d._vy = rng.uniform(-speed, speed)
        d._c = c
        d._ri = r_inner
        d._ro = r_outer
        dots.add(d)
    return dots


def attach_drift(dots, speed_scale=1.0, active_tracker=None):
    """Attach gentle bounded cytoplasm drift updater to a VGroup of dots."""
    def _update(mob, dt):
        mult = speed_scale if active_tracker is None else active_tracker.get_value()
        for d in mob:
            pos = d.get_center()
            nxt = pos + np.array([d._vx * dt * mult, d._vy * dt * mult, 0.0])
            rel = nxt - d._c
            dist = np.linalg.norm(rel[:2])
            if dist > d._ro:
                nrm = rel[:2] / max(dist, 1e-6)
                d._vx, d._vy = -d._vx, -d._vy
                nxt = d._c + np.array([nrm[0] * (d._ro - 0.03), nrm[1] * (d._ro - 0.03), 0.0])
            elif dist < d._ri:
                nrm = rel[:2] / max(dist, 1e-6)
                d._vx, d._vy = -d._vx, -d._vy
                nxt = d._c + np.array([nrm[0] * (d._ri + 0.03), nrm[1] * (d._ri + 0.03), 0.0])
            d.move_to(nxt)
    dots.add_updater(_update)
    return dots


def make_cell_zoom(center=(0.0, -0.15, 0.0), radius=2.65, nuc_r=1.18, dna_w=2.0, seed=7,
                   n_teal=10, n_gray=14):
    """Zoomed schematic cell with intact nucleus, intact BLUE DNA+TEAL target, and drifting protein dots."""
    c = np.array(center, dtype=float)
    outer = Circle(radius=radius, stroke_color=TEXT, stroke_width=3.5,
                   fill_color="#1d2436", fill_opacity=0.96).move_to(c)
    outer.layout_ok = True
    nucleus = DashedVMobject(
        Circle(radius=nuc_r, stroke_color=C_OTHER, stroke_width=2.5,
               fill_color="#25304a", fill_opacity=0.92),
        num_dashes=36
    ).move_to(c)
    nucleus.layout_ok = True
    nuc_bg = Circle(radius=nuc_r, stroke_width=0, fill_color="#25304a", fill_opacity=0.88).move_to(c)
    dna = make_dna(center=c, width=dna_w, seed=seed, stroke_w=4.5)
    teal_dots = make_drift_dots(c, n_teal, nuc_r + 0.25, radius - 0.28, C_TARGET, radius=0.095, seed=seed + 1)
    gray_dots = make_drift_dots(c, n_gray, nuc_r + 0.25, radius - 0.28, C_OTHER, radius=0.075, seed=seed + 2)
    g = VGroup(outer, nuc_bg, nucleus, dna, gray_dots, teal_dots)
    g.outer, g.nuc, g.dna = outer, nucleus, dna
    g.teal_dots, g.gray_dots = teal_dots, gray_dots
    g.center_pt, g.radius, g.nuc_r = c, radius, nuc_r
    return g


def make_dish(center=ORIGIN, radius=2.1, n_cells=10, seed=7, include_dots=True, label=None):
    """Schematic petri dish holding gently drifting cells."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    rim_out = Circle(radius=radius, stroke_color=C_OTHER, stroke_width=5,
                     fill_color="#1a2132", fill_opacity=0.94).move_to(c)
    rim_in = Circle(radius=radius * 0.94, stroke_color=C_OTHER, stroke_width=1.5,
                    fill_opacity=0).move_to(c).set_stroke(opacity=0.45)
    rim_out.layout_ok = True
    rim_in.layout_ok = True
    cells = VGroup()
    for i in range(n_cells):
        ang = rng.uniform(0, TAU)
        dist = rng.uniform(0.15, radius * 0.72)
        cr = rng.uniform(0.24, 0.30)
        pos = c + np.array([dist * np.cos(ang), dist * np.sin(ang), 0.0])
        mem = Circle(radius=cr, stroke_color=TEXT, stroke_width=2,
                     fill_color="#202736", fill_opacity=0.9).move_to(pos)
        nuc = Circle(radius=cr * 0.42, stroke_color=C_DNA, stroke_width=1.8,
                     fill_color=C_DNA, fill_opacity=0.25).move_to(pos)
        mem.layout_ok = True
        nuc.layout_ok = True
        cell = VGroup(mem, nuc)
        if include_dots:
            for j in range(2):
                a2 = rng.uniform(0, TAU)
                d2 = cr * 0.68
                p = Dot(pos + np.array([d2 * np.cos(a2), d2 * np.sin(a2), 0.0]),
                        radius=0.032, color=C_TARGET)
                cell.add(p)
        cell._vx = rng.uniform(-0.14, 0.14)
        cell._vy = rng.uniform(-0.14, 0.14)
        cell._c = c
        cell._rmax = radius * 0.80 - cr
        cells.add(cell)
    g = VGroup(rim_out, rim_in, cells)
    g.rim, g.cells, g.center_pt, g.radius = rim_out, cells, c, radius
    if label:
        lab = T(label, size=26, color=TEXT).next_to(rim_out, DOWN, buff=0.22)
        g.add(lab)
        g.label = lab
    return g


def attach_dish_drift(dish, speed=1.0):
    def _u(mob, dt):
        for cell in mob:
            pos = cell.get_center()
            nxt = pos + np.array([cell._vx * dt * speed, cell._vy * dt * speed, 0.0])
            rel = nxt - cell._c
            dist = np.linalg.norm(rel[:2])
            if dist > cell._rmax:
                nrm = rel[:2] / max(dist, 1e-6)
                cell._vx, cell._vy = -cell._vx, -cell._vy
                nxt = cell._c + np.array([nrm[0] * (cell._rmax - 0.02), nrm[1] * (cell._rmax - 0.02), 0.0])
            cell.move_to(nxt)
    dish.cells.add_updater(_u)
    return dish.cells


def make_dimmer_slider(pos=(4.1, -0.15, 0.0), height=3.1, tracker=None):
    """Schematic vertical dimmer slider tagged 'knockdown' (NO numbers)."""
    if tracker is None:
        tracker = ValueTracker(1.0)
    c = np.array(pos, dtype=float)
    y_bot, y_top = c[1] - height / 2, c[1] + height / 2
    track_bg = RoundedRectangle(corner_radius=0.14, width=0.28, height=height,
                                stroke_color=C_OTHER, stroke_width=2.5,
                                fill_color="#1c2230", fill_opacity=0.95).move_to(c)
    fill_bar = always_redraw(lambda: RoundedRectangle(
        corner_radius=0.10, width=0.18,
        height=max(0.08, (height - 0.08) * tracker.get_value()),
        stroke_width=0, fill_color=C_TARGET, fill_opacity=0.85
    ).move_to([c[0], y_bot + 0.04 + max(0.08, (height - 0.08) * tracker.get_value()) / 2, 0]))
    knob = always_redraw(lambda: RoundedRectangle(
        corner_radius=0.10, width=0.72, height=0.26,
        stroke_color=TEXT, stroke_width=2.5, fill_color="#2a3245", fill_opacity=1.0
    ).move_to([c[0], y_bot + 0.14 + (height - 0.28) * tracker.get_value(), 0]))
    tag = T("knockdown", size=26, color=C_TARGET, weight=BOLD).next_to(track_bg, UP, buff=0.26)
    g = VGroup(track_bg, fill_bar, knob, tag)
    g.tracker = tracker
    g.track_bg = track_bg
    g.tag = tag
    return g


def make_sirna(length=0.95, double=True, tip_shape="flat", color=C_SIRNA, pos=ORIGIN):
    """Short ORANGE siRNA bar (double- or single-stranded). tip_shape='flat' (1) or 'pointed' (2)."""
    s1 = Line([-length / 2, 0.055 if double else 0, 0], [length / 2, 0.055 if double else 0, 0],
              color=color, stroke_width=7).set_cap_style(CapStyleType.ROUND)
    g = VGroup(s1)
    if double:
        s2 = Line([-length / 2, -0.055, 0], [length / 2, -0.055, 0],
                  color=color, stroke_width=7).set_cap_style(CapStyleType.ROUND)
        g.add(s2)
        for rx in np.linspace(-length * 0.36, length * 0.36, 5):
            rung = Line([rx, -0.045, 0], [rx, 0.045, 0], color=color, stroke_width=2)
            g.add(rung)
        g.s1, g.s2 = s1, s2
    else:
        g.s1 = s1
    if tip_shape == "pointed":
        tip = Polygon([length / 2 - 0.02, 0.12, 0], [length / 2 + 0.20, 0, 0],
                      [length / 2 - 0.02, -0.12, 0],
                      stroke_color=color, stroke_width=2, fill_color=color, fill_opacity=0.95)
        g.add(tip)
    return g.move_to(pos)


def make_mrna(start, end, color=C_TARGET, amp=0.06, waves=4, stroke_w=5):
    """Wavy schematic mRNA strand between two points."""
    a, b = np.array(start, dtype=float), np.array(end, dtype=float)
    vec = b - a
    length = max(np.linalg.norm(vec[:2]), 1e-4)
    u = vec[:2] / length
    perp = np.array([-u[1], u[0]])
    ts = np.linspace(0, 1, 60)
    pts = [np.array([a[0] + vec[0] * t + perp[0] * amp * np.sin(t * waves * TAU),
                     a[1] + vec[1] * t + perp[1] * amp * np.sin(t * waves * TAU), 0.0]) for t in ts]
    m = VMobject(stroke_color=color, stroke_width=stroke_w, fill_opacity=0)
    m.set_points_as_corners(pts)
    return m


def make_ago2(pos=ORIGIN, radius=0.58, label=True):
    """PURPLE Argonaute2 notched enzyme cup (no molecular structure)."""
    c = np.array(pos, dtype=float)
    body = Sector(radius=radius, start_angle=0.45, angle=TAU - 0.90,
                  stroke_color=C_AGO2, stroke_width=3.5,
                  fill_color=C_AGO2, fill_opacity=0.35).move_to(c)
    g = VGroup(body)
    g.body = body
    if label:
        lab = T("Argonaute2", size=24, color=C_AGO2, weight=BOLD).next_to(body, UP, buff=0.12)
        g.add(lab)
        g.label = lab
    return g


def make_antibody(pos=ORIGIN, scale=0.42, color=TEXT):
    """Simple Y-shaped schematic antibody icon."""
    stem = Line([0, -0.5, 0], [0, 0.05, 0], color=color, stroke_width=4)
    arm_l = Line([0, 0.05, 0], [-0.42, 0.48, 0], color=color, stroke_width=4)
    arm_r = Line([0, 0.05, 0], [0.42, 0.48, 0], color=color, stroke_width=4)
    g = VGroup(stem, arm_l, arm_r).scale(scale).move_to(pos)
    return g


def make_cell_icon(pos=ORIGIN, radius=0.55):
    """Small plain schematic cell for quick example scenes."""
    c = np.array(pos, dtype=float)
    outer = Circle(radius=radius, stroke_color=TEXT, stroke_width=3,
                   fill_color="#161b26", fill_opacity=0.95).move_to(c)
    nuc = Circle(radius=radius * 0.45, stroke_color=C_DNA, stroke_width=2.5,
                 fill_color="#1c2434", fill_opacity=0.9).move_to(c)
    dna = Line(c + LEFT * radius * 0.28, c + RIGHT * radius * 0.28, color=C_DNA, stroke_width=4)
    seg = Line(c + LEFT * radius * 0.08, c + RIGHT * radius * 0.08, color=C_TARGET, stroke_width=5)
    return VGroup(outer, nuc, dna, seg)


def make_blot_group(lanes, bands_op, growth_h, lane_label_size=24, center=(0.0, 0.1, 0.0),
                    show_load=True, lane_w=1.75, gap=0.95, blot_h=1.75, growth_max_h=1.55):
    """Reusable schematic protein blot + paired Growth bars (no maximum scale implied).

    lanes: list of str labels
    bands_op: list of float in [0, 1] (TEAL brightness relative to Control)
    growth_h: list of float in [0, 1] (bar height proportion, no axis max shown)
    """
    n = len(lanes)
    total_w = n * lane_w + (n - 1) * gap
    x0 = center[0] - total_w / 2 + lane_w / 2
    blot_y = center[1] + 0.95
    frame_w = total_w + 0.60
    frame = RoundedRectangle(corner_radius=0.14, width=frame_w, height=blot_h,
                             stroke_color=C_OTHER, stroke_width=2.5,
                             fill_color="#192030", fill_opacity=0.96).move_to([center[0], blot_y, 0])
    frame.layout_ok = True
    blot_title = T("protein blot", size=24, color=TEXT, weight=BOLD).next_to(frame, UP, buff=0.24)
    bands = VGroup()
    loads = VGroup()
    labels = VGroup()
    g_bars = VGroup()
    g_base_y = blot_y - blot_h / 2 - 2.45
    g_axis = Line([center[0] - total_w / 2 - 0.15, g_base_y, 0],
                  [center[0] + total_w / 2 + 0.15, g_base_y, 0],
                  color=C_OTHER, stroke_width=2.5)
    g_title = T("Growth", size=24, color=TEXT, weight=BOLD).next_to(g_axis, LEFT, buff=0.22)

    for i, (name, op, gh) in enumerate(zip(lanes, bands_op, growth_h)):
        lx = x0 + i * (lane_w + gap)
        # TEAL protein band
        b = RoundedRectangle(corner_radius=0.06, width=lane_w * 0.72, height=0.28,
                             stroke_color=C_TARGET, stroke_width=1.5 if op > 0.05 else 0,
                             stroke_opacity=max(0.25, op),
                             fill_color=C_TARGET, fill_opacity=op).move_to([lx, blot_y + 0.34, 0])
        bands.add(b)
        # Equal sample loaded GRAY mark
        ld = RoundedRectangle(corner_radius=0.04, width=lane_w * 0.72, height=0.16,
                              stroke_width=0, fill_color=C_OTHER, fill_opacity=0.82).move_to([lx, blot_y - 0.36, 0])
        loads.add(ld)
        # Lane label below blot (supports newline for clean two-line stacking)
        lab = T(name, size=lane_label_size, color=TEXT, line_spacing=0.85).move_to([lx, blot_y - blot_h / 2 - 0.42, 0])
        labels.add(lab)
        # Growth bar
        bh = max(0.08, gh * growth_max_h)
        gb = RoundedRectangle(corner_radius=0.05, width=lane_w * 0.56, height=bh,
                              stroke_color=TEXT, stroke_width=2,
                              fill_color=C_OTHER, fill_opacity=0.68).move_to([lx, g_base_y + bh / 2, 0])
        g_bars.add(gb)

    g = VGroup(frame, blot_title, bands, loads, labels, g_axis, g_title, g_bars)
    if show_load:
        load_note = T("equal sample loaded", size=22, color=C_OTHER).next_to(frame, RIGHT, buff=0.22)
        load_note.move_to([load_note.get_center()[0], blot_y - 0.36, 0])
        g.add(load_note)
        g.load_note = load_note
    g.frame, g.blot_title, g.bands, g.loads, g.labels = frame, blot_title, bands, loads, labels
    g.g_axis, g.g_title, g.g_bars = g_axis, g_title, g_bars
    g.g_base_y = g_base_y
    g.lane_xs = [x0 + i * (lane_w + gap) for i in range(n)]
    return g


# ================================================================== SCENES

class S00G7Hook(SpokenScene):
    """Opening hook: dish of dividing cells -> zoom into one cell -> '?' beside TEAL gene."""
    def construct(self):
        badge = level_badge(0)
        dish = make_dish(center=(0.45, -0.1, 0.0), radius=2.75, n_cells=11, seed=7)
        attach_dish_drift(dish, speed=1.0)
        stag = scope_tag("schematic")

        # Start with dish and badge already on screen (no empty frame)
        self.add(dish, stag)
        self.play(FadeIn(badge), run_time=0.45)

        # Two cells gently divide while "growing cells" plays
        c0 = dish.cells[0]
        c0_pos = c0.get_center().copy()
        daughter = c0.copy()
        daughter.move_to(c0_pos)
        daughter._vx = -c0._vx
        daughter._vy = -c0._vy
        daughter._c = c0._c
        daughter._rmax = c0._rmax
        self.play(daughter.animate.shift(RIGHT * 0.48 + UP * 0.16), run_time=1.0, rate_func=smooth)
        dish.cells.add(daughter)

        self.at("uses thousands of genes")
        # Smoothly transition/zoom into one zoomed cell
        dish.cells.clear_updaters()
        cell = make_cell_zoom(center=(0.45, -0.1, 0.0), radius=2.65, nuc_r=1.18, dna_w=2.0, seed=7)
        attach_drift(cell.teal_dots, speed_scale=1.0)
        attach_drift(cell.gray_dots, speed_scale=0.85)
        dna_lab = T("DNA", size=26, color=C_DNA, weight=BOLD).next_to(cell.dna, UP, buff=0.22)
        gene_lab = T("one gene", size=24, color=C_TARGET, weight=BOLD).next_to(cell.dna.target, DOWN, buff=0.18)

        self.play(
            FadeOut(dish, scale=1.85),
            FadeIn(cell, scale=0.55),
            run_time=1.2,
            rate_func=smooth,
        )
        self.play(FadeIn(dna_lab), FadeIn(gene_lab), run_time=0.5)

        self.at("turn just one down")
        q_chip = chip("?", color=GOLD, size=34, pad=0.18, fill_opacity=0.22)
        q_chip.next_to(cell.dna, RIGHT, buff=0.35)
        self.play(
            FadeIn(q_chip, scale=0.7),
            cell.teal_dots.animate.scale(1.12),
            run_time=0.45,
        )
        self.play(cell.teal_dots.animate.scale(1 / 1.12), run_time=0.35)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "RNAi Knockdown, From Dimmer Switch to Rescue"


class S02G7Dimmer(SpokenScene):
    """Same zoomed cell + dimmer slider tagged 'knockdown' lowers TEAL dots while DNA stays intact."""
    def construct(self):
        badge = level_badge(0)
        stag = scope_tag("schematic")
        cell = make_cell_zoom(center=(-0.45, -0.15, 0.0), radius=2.60, nuc_r=1.15, dna_w=1.95, seed=7,
                              n_teal=12, n_gray=14)
        speed_tr = ValueTracker(1.0)
        attach_drift(cell.teal_dots, active_tracker=speed_tr)
        attach_drift(cell.gray_dots, speed_scale=0.95)
        dna_lab = T("DNA", size=26, color=C_DNA, weight=BOLD).next_to(cell.dna, UP, buff=0.20)
        gene_lab = T("one gene", size=24, color=C_TARGET, weight=BOLD).next_to(cell.dna.target, DOWN, buff=0.16)
        self.add(badge, cell, dna_lab, gene_lab, stag)

        self.at("RNA interference")
        rnai_tag = T("RNAi = RNA interference", size=28, color=TEXT, weight=BOLD).move_to([1.2, 3.05, 0])
        self.play(FadeIn(rnai_tag, shift=UP * 0.1), run_time=0.5)

        self.at("a dimmer switch")
        slider_tr = ValueTracker(1.0)
        slider = make_dimmer_slider(pos=(3.85, -0.15, 0.0), height=3.1, tracker=slider_tr)
        self.play(FadeIn(slider, shift=LEFT * 0.2), run_time=0.6)

        self.at("Proteins do much")
        prot_lab = T("proteins", size=26, color=C_TARGET, weight=BOLD).next_to(cell.outer, LEFT, buff=0.22)
        prot_lab.shift(DOWN * 0.9)
        self.play(
            FadeIn(prot_lab),
            speed_tr.animate.set_value(2.2),
            run_time=0.55,
        )

        self.at("lowers how much protein")
        # Slide dimmer down while TEAL dots fade out one by one
        self.play(slider_tr.animate.set_value(0.22), run_time=1.8, rate_func=smooth)
        fade_anims = []
        for i in range(9):
            fade_anims.append(cell.teal_dots[i].animate.set_opacity(0.08))
        self.play(LaggedStart(*fade_anims, lag_ratio=0.16), run_time=1.6)
        speed_tr.set_value(1.0)

        self.at("leaving its DNA intact")
        intact_lab = T("DNA intact", size=26, color=C_DNA, weight=BOLD).next_to(dna_lab, UP, buff=0.16)
        self.play(FadeIn(intact_lab), run_time=0.35)
        self.play(
            cell.dna.animate.scale(1.10),
            run_time=0.45,
            rate_func=there_and_back,
        )
        self.finish()


class S03HsSirna(SpokenScene):
    """Hex hops to High school; DNA -> mRNA -> protein spot; ds-siRNA enters and matches TEAL mRNA."""
    def construct(self):
        badge = level_badge(0)
        stag = scope_tag("schematic")
        cell = make_cell_zoom(center=(0.15, -0.25, 0.0), radius=2.70, nuc_r=1.18, dna_w=2.0, seed=7,
                              n_teal=5, n_gray=12)
        attach_drift(cell.teal_dots, speed_scale=0.8)
        attach_drift(cell.gray_dots, speed_scale=0.85)
        dna_lab = T("DNA", size=26, color=C_DNA, weight=BOLD).next_to(cell.dna, UP, buff=0.18)
        self.add(badge, cell, dna_lab, stag)

        # Hop cue from TASK.md: "to make protein"
        self.at("to make protein", lead=0.0)
        badge_hop(self, badge, 1, run_time=0.58)

        self.at("copy a gene's DNA")
        # Small protein-making spot in the cytoplasm
        spot = RoundedRectangle(corner_radius=0.18, width=0.58, height=0.38,
                                stroke_color=C_OTHER, stroke_width=2.5,
                                fill_color="#2a3245", fill_opacity=0.95).move_to([1.68, -0.78, 0.0])
        spot_lab = T("protein spot", size=22, color=TEXT).next_to(spot, DOWN, buff=0.12).shift(LEFT * 0.22)
        self.play(FadeIn(spot), FadeIn(spot_lab), run_time=0.45)

        self.at("messenger RNA")
        # TEAL mRNA copied off target region & exits nucleus toward protein spot
        t_mrna = make_mrna(cell.dna.target.get_center() + UP * 0.14, [1.38, -0.72, 0.0], color=C_TARGET, waves=4)
        g_mrna1 = make_mrna(cell.dna.get_left() + RIGHT * 0.35, [-1.85, 0.85, 0.0], color=C_OTHER, waves=3)
        g_mrna2 = make_mrna(cell.dna.get_left() + RIGHT * 0.55, [-1.65, -1.35, 0.0], color=C_OTHER, waves=3)
        mrna_lab = T("mRNA", size=26, color=C_TARGET, weight=BOLD).move_to([1.35, 0.10, 0.0])
        self.play(Create(t_mrna), Create(g_mrna1), Create(g_mrna2), FadeIn(mrna_lab), run_time=1.2)

        # A TEAL protein dot appears at the protein-making spot
        new_prot = Dot(spot.get_center() + RIGHT * 0.45 + UP * 0.15, radius=0.10, color=C_TARGET)
        self.play(FadeIn(new_prot, scale=0.4), run_time=0.45)

        self.at("small interfering RNA")
        # Short ORANGE double-stranded bars enter from outside
        sirna1 = make_sirna(length=1.05, double=True, pos=[-4.2, 0.55, 0.0])
        sirna2 = make_sirna(length=1.05, double=True, pos=[-4.5, -0.35, 0.0])
        sirna_lab = T("siRNA", size=28, color=C_SIRNA, weight=BOLD).next_to(sirna1, UP, buff=0.16)
        self.play(FadeIn(sirna1, shift=RIGHT * 0.4), FadeIn(sirna2, shift=RIGHT * 0.4), FadeIn(sirna_lab), run_time=0.6)
        self.play(
            sirna1.animate.move_to([0.95, 1.15, 0.0]),
            sirna2.animate.move_to([-1.15, -1.75, 0.0]),
            sirna_lab.animate.move_to([0.95, 1.55, 0.0]),
            run_time=1.3,
            rate_func=smooth,
        )

        self.at("matches one gene's message")
        # Show matching letter pair in a clean callout outside the cell membrane with leader lines
        match_s = M("AUCG", size=24, color=C_SIRNA).move_to([4.15, 0.95, 0.0])
        match_m = M("UAGC", size=24, color=C_TARGET).move_to([4.15, 0.08, 0.0])
        hi_line = DashedLine(match_s.get_bottom() + DOWN * 0.04, match_m.get_top() + UP * 0.04,
                             color=GOLD, stroke_width=2.5)
        lead_s = Line(sirna1.get_right() + RIGHT * 0.06, match_s.get_left() + LEFT * 0.12,
                      color=C_SIRNA, stroke_width=2.2)
        lead_m = Line(t_mrna.point_from_proportion(0.68), match_m.get_left() + LEFT * 0.12,
                      color=C_TARGET, stroke_width=2.2)
        self.play(
            Create(lead_s), Create(lead_m),
            FadeIn(match_s), FadeIn(match_m), Create(hi_line),
            run_time=0.65,
        )
        self.wait(0.6)
        self.finish()


class S04HsCut(SpokenScene):
    """Argonaute2 keeps one guide strand, base-pairs A-U/G-C, cuts TEAL mRNA, reuses guide."""
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        # Zoomed cytoplasm frame clear of top-left badge; intact DNA strip bottom-left, existing protein dots inside
        cyto_bg = RoundedRectangle(corner_radius=0.35, width=11.8, height=4.25,
                                   stroke_color=TEXT, stroke_width=2.5,
                                   fill_color="#1a2132", fill_opacity=0.94).move_to([0.2, -0.58, 0.0])
        cyto_bg.layout_ok = True
        dna_keep = make_dna(center=[-3.9, -1.95, 0.0], width=2.2, seed=7, stroke_w=3.5)
        dna_keep_lab = T("DNA intact", size=22, color=C_DNA).next_to(dna_keep, UP, buff=0.12)
        # Five well-separated existing teal protein dots that gently sway without overlapping
        prot_offsets = [(-0.55, 0.22), (-0.18, -0.18), (0.05, 0.36), (0.42, 0.05), (0.58, -0.28)]
        existing_prot = VGroup()
        for idx, (ox, oy) in enumerate(prot_offsets):
            d = Dot([4.05 + ox, -1.52 + oy, 0.0], radius=0.095, color=C_TARGET, fill_opacity=0.95)
            d._base = d.get_center().copy()
            d._phase = idx * 1.25
            existing_prot.add(d)
        _ep_t = [0.0]

        def _sway_ep(mob, dt):
            _ep_t[0] += dt
            for d in mob:
                d.move_to(d._base + np.array([
                    0.06 * np.sin(_ep_t[0] * 1.1 + d._phase),
                    0.05 * np.cos(_ep_t[0] * 0.9 + d._phase),
                    0.0,
                ]))
        existing_prot.add_updater(_sway_ep)
        prot_note = T("existing protein stays", size=22, color=C_TARGET).move_to([4.05, -2.38, 0.0])

        ago = make_ago2(pos=[-2.2, 0.25, 0.0], radius=0.62, label=True)
        ds_rna = make_sirna(length=1.25, double=True, pos=[-0.65, 0.25, 0.0])
        self.add(badge, cyto_bg, dna_keep, dna_keep_lab, existing_prot, prot_note, ago, ds_rna, stag)

        self.at("a cutting enzyme")
        self.play(ds_rna.animate.move_to(ago.body.get_center() + RIGHT * 0.25), run_time=0.8)

        self.at("keeps")
        # Peel passenger strand away and fade out; leave guide strand inside Argonaute2
        pass_strand = ds_rna.s1.copy()
        guide_strand = ds_rna.s2
        self.play(
            FadeOut(ds_rna),
            FadeIn(guide_strand),
            FadeIn(pass_strand),
            run_time=0.05,
        )
        self.play(
            pass_strand.animate.shift(UP * 1.15 + RIGHT * 0.9).set_opacity(0.0),
            guide_strand.animate.move_to(ago.body.get_center() + RIGHT * 0.28),
            run_time=0.95,
        )
        guide_lab = T("guide strand", size=24, color=C_SIRNA, weight=BOLD).next_to(ago, DOWN, buff=0.16)
        self.play(FadeIn(guide_lab), run_time=0.35)

        self.at("finds matching mRNA")
        mrna1 = make_mrna([0.85, 0.15, 0.0], [4.95, 0.15, 0.0], color=C_TARGET, waves=5, stroke_w=6)
        gray_m = make_mrna([1.2, 1.05, 0.0], [4.6, 1.05, 0.0], color=C_OTHER, waves=4, stroke_w=4.5)
        mrna1_lab = T("target mRNA", size=24, color=C_TARGET, weight=BOLD).next_to(mrna1, UP, buff=0.22)
        gray_lab = T("other mRNA", size=22, color=C_OTHER).next_to(gray_m, UP, buff=0.08)
        self.play(Create(mrna1), FadeIn(mrna1_lab), Create(gray_m), FadeIn(gray_lab), run_time=0.9)
        # Non-matching gray mRNA drifts past untouched
        self.play(
            gray_m.animate.shift(LEFT * 2.2),
            gray_lab.animate.shift(LEFT * 2.2),
            run_time=1.0,
        )

        self.at("base pairing")
        # Zoom inset showing full-length base pairing (A opposite U, G opposite C)
        inset = RoundedRectangle(corner_radius=0.16, width=4.6, height=1.55,
                                 stroke_color=GOLD, stroke_width=2.5,
                                 fill_color="#1d2536", fill_opacity=0.97).move_to([1.05, 2.55, 0.0])
        top_seq = VGroup(*[M(ch, size=26, color=C_SIRNA) for ch in "AUGCGU"]).arrange(RIGHT, buff=0.28)
        bot_seq = VGroup(*[M(ch, size=26, color=C_TARGET) for ch in "UACGCA"]).arrange(RIGHT, buff=0.28)
        top_seq.move_to(inset.get_center() + UP * 0.34)
        bot_seq.move_to(inset.get_center() + DOWN * 0.34)
        bars = VGroup(*[
            Line(t.get_bottom() + DOWN * 0.04, b.get_top() + UP * 0.04, color=TEXT, stroke_width=2)
            for t, b in zip(top_seq, bot_seq)
        ])
        inset_grp = VGroup(inset, top_seq, bot_seq, bars)
        self.play(FadeOut(gray_m), FadeOut(gray_lab), FadeIn(inset_grp), run_time=0.5)

        self.at("A with U")
        pair_anims = []
        for idx in range(6):
            pair_anims.append(AnimationGroup(
                top_seq[idx].animate.set_color(GOLD),
                bot_seq[idx].animate.set_color(GOLD),
                bars[idx].animate.set_color(GOLD),
            ))
        self.play(LaggedStart(*pair_anims, lag_ratio=0.35), run_time=2.2)

        self.at("cuts that message")
        # Clear target mRNA label before Argonaute2 slides in to cut
        ago_grp = VGroup(ago, guide_strand)
        self.play(
            FadeOut(inset_grp),
            FadeOut(guide_lab),
            FadeOut(mrna1_lab),
            run_time=0.3,
        )
        self.play(ago_grp.animate.move_to([2.65, 0.25, 0.0]), run_time=0.6)
        cut_mark1 = Line([2.90, 0.52, 0.0], [2.90, -0.22, 0.0], color=GOLD, stroke_width=4.5)
        frag_l = make_mrna([0.85, 0.15, 0.0], [2.72, 0.15, 0.0], color=C_TARGET, waves=2.5, stroke_w=6)
        frag_r = make_mrna([3.08, 0.15, 0.0], [4.95, 0.15, 0.0], color=C_TARGET, waves=2.5, stroke_w=6)
        self.play(Create(cut_mark1), run_time=0.18)
        self.remove(mrna1)
        self.add(frag_l, frag_r)
        self.play(
            FadeOut(cut_mark1),
            frag_l.animate.shift(LEFT * 0.65 + DOWN * 0.28),
            frag_r.animate.shift(RIGHT * 0.65 + DOWN * 0.28),
            run_time=0.55,
            rate_func=smooth,
        )
        self.play(FadeOut(frag_l), FadeOut(frag_r), run_time=0.4)

        self.at("reuses the guide")
        # Second TEAL mRNA arrives and gets cut too
        mrna2 = make_mrna([-2.6, -0.75, 0.0], [1.2, -0.75, 0.0], color=C_TARGET, waves=4, stroke_w=6)
        self.play(Create(mrna2), run_time=0.4)
        self.play(ago_grp.animate.move_to([-0.7, -0.65, 0.0]), run_time=0.55)
        cut_mark2 = Line([-0.68, -0.38, 0.0], [-0.68, -1.12, 0.0], color=GOLD, stroke_width=4.5)
        f2_l = make_mrna([-2.6, -0.75, 0.0], [-0.88, -0.75, 0.0], color=C_TARGET, waves=2, stroke_w=6)
        f2_r = make_mrna([-0.48, -0.75, 0.0], [1.2, -0.75, 0.0], color=C_TARGET, waves=2, stroke_w=6)
        self.play(Create(cut_mark2), run_time=0.16)
        self.remove(mrna2)
        self.add(f2_l, f2_r)
        self.play(
            FadeOut(cut_mark2),
            f2_l.animate.shift(LEFT * 0.55 + DOWN * 0.24),
            f2_r.animate.shift(RIGHT * 0.55 + DOWN * 0.24),
            run_time=0.5,
            rate_func=smooth,
        )
        self.play(FadeOut(f2_l), FadeOut(f2_r), run_time=0.35)
        self.finish()


class S05HsUses(SpokenScene):
    """Quick uses row: plain cell at left + 3 labeled objects (no people, no big cards)."""
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        cell_icon = make_cell_icon(pos=[-3.8, -0.35, 0.0], radius=0.95)
        bob(cell_icon, amp=0.05, speed=1.6)
        self.add(badge, cell_icon, stag)

        # 1. Petri dish of dividing cells — 'cancer researcher'
        self.at("cancer researchers")
        dish_mini = make_dish(center=[-0.85, -0.15, 0.0], radius=0.88, n_cells=5, seed=3, include_dots=False)
        lbl1 = T("cancer researcher", size=24, color=TEXT, weight=BOLD).next_to(dish_mini, DOWN, buff=0.22)
        grp1 = VGroup(dish_mini, lbl1)
        self.play(FadeIn(grp1, scale=0.75), run_time=0.45)

        # 2. Schematic branching neuron — 'neuroscientist'
        self.at("neuroscientists")
        nc = np.array([2.25, -0.15, 0.0])
        soma = Circle(radius=0.30, stroke_color=TEAL, stroke_width=3,
                      fill_color=TEAL, fill_opacity=0.28).move_to(nc)
        branches = VGroup(
            Line(nc + UP * 0.30, nc + UP * 0.85 + LEFT * 0.35, color=TEAL, stroke_width=3),
            Line(nc + UP * 0.30, nc + UP * 0.82 + RIGHT * 0.32, color=TEAL, stroke_width=3),
            Line(nc + LEFT * 0.30, nc + LEFT * 0.85 + UP * 0.15, color=TEAL, stroke_width=3),
            Line(nc + RIGHT * 0.30, nc + RIGHT * 0.85 + DOWN * 0.25, color=TEAL, stroke_width=3),
            Line(nc + DOWN * 0.30, nc + DOWN * 0.78, color=TEAL, stroke_width=3.5),
        )
        neuron = VGroup(branches, soma)
        lbl2 = T("neuroscientist", size=24, color=TEXT, weight=BOLD).move_to([2.25, -1.25, 0.0])
        grp2 = VGroup(neuron, lbl2)
        self.play(FadeIn(grp2, scale=0.75), run_time=0.45)

        # 3. Flask with schematic virus icon — 'virologist'
        self.at("virologists")
        fc = np.array([5.05, -0.15, 0.0])
        flask = Polygon(
            fc + np.array([-0.22, 0.65, 0]), fc + np.array([0.22, 0.65, 0]),
            fc + np.array([0.22, 0.22, 0]), fc + np.array([0.65, -0.62, 0]),
            fc + np.array([-0.65, -0.62, 0]), fc + np.array([-0.22, 0.22, 0]),
            stroke_color=TEXT, stroke_width=3, fill_color="#1c2434", fill_opacity=0.9
        )
        v_body = RegularPolygon(n=6, radius=0.22, stroke_color=C_SIRNA, stroke_width=2.5,
                                fill_color=C_SIRNA, fill_opacity=0.35).move_to(fc + DOWN * 0.20)
        lbl3 = T("virologist", size=24, color=TEXT, weight=BOLD).move_to([5.05, -1.25, 0])
        grp3 = VGroup(flask, v_body, lbl3)
        self.play(FadeIn(grp3, scale=0.75), run_time=0.45)

        self.wait(1.0)
        self.play(FadeOut(grp1), FadeOut(grp2), FadeOut(grp3), run_time=0.45)
        self.finish()


class S06aColControl(SpokenScene):
    """Hex hops to College; two identical dishes receive ORANGE siRNAs; calendar ticks; growth."""
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        d_ctrl = make_dish(center=[-2.65, -0.35, 0.0], radius=1.95, n_cells=6, seed=10,
                           include_dots=True, label="Control siRNA")
        d_targ = make_dish(center=[2.65, -0.35, 0.0], radius=1.95, n_cells=6, seed=10,
                           include_dots=True, label="Target siRNA")
        attach_dish_drift(d_ctrl, speed=0.8)
        attach_dish_drift(d_targ, speed=0.8)
        self.add(badge, d_ctrl, d_targ, stag)

        # Hop cue from TASK.md: "how do you"
        self.at("how do you", lead=0.0)
        badge_hop(self, badge, 2, run_time=0.58)

        self.at("Control cells get")
        ctrl_si = make_sirna(length=0.75, double=True, pos=[-2.65, 2.25, 0.0])
        targ_si = make_sirna(length=0.75, double=True, pos=[2.65, 2.25, 0.0])
        self.play(FadeIn(ctrl_si), FadeIn(targ_si), run_time=0.4)
        self.play(
            ctrl_si.animate.move_to([-2.65, 0.95, 0.0]),
            targ_si.animate.move_to([2.65, 0.95, 0.0]),
            run_time=0.9,
        )

        self.at("match no gene")
        no_gene = T("matches no gene", size=24, color=C_OTHER).next_to(d_ctrl, UP, buff=0.18)
        self.play(FadeIn(no_gene), FadeOut(ctrl_si), FadeOut(targ_si), run_time=0.5)

        self.at("Days later")
        # Small calendar badge ticking forward
        cal_box = RoundedRectangle(corner_radius=0.10, width=1.45, height=1.1,
                                   stroke_color=TEXT, stroke_width=2.5,
                                   fill_color="#1a2130", fill_opacity=0.95).move_to([0.0, 2.0, 0.0])
        cal_top = Rectangle(width=1.45, height=0.28, stroke_width=0, fill_color=GOLD,
                            fill_opacity=0.85).move_to([0.0, 2.41, 0.0])
        day_tr = ValueTracker(0)
        cal_num = always_redraw(lambda: M(f"Day {int(round(day_tr.get_value()))}", size=24, color=TEXT).move_to([0.0, 1.86, 0.0]))
        self.play(FadeIn(cal_box), FadeIn(cal_top), FadeIn(cal_num), run_time=0.4)
        self.play(day_tr.animate.set_value(3), run_time=0.9, rate_func=linear)

        self.at("old protein has broken down")
        # In Target dish, TEAL protein dots fade out gradually one by one; Control keeps them
        fade_dots = []
        for cell in d_targ.cells:
            for sub in cell[2:]:
                fade_dots.append(sub.animate.set_opacity(0.08))
        self.play(LaggedStart(*fade_dots, lag_ratio=0.10), run_time=1.4)

        self.at("compare cell growth")
        # Cells multiply in both dishes over the same interval
        new_ctrl, new_targ = [], []
        for i in range(4):
            sc = d_ctrl.cells[i].copy().shift(RIGHT * 0.36 + UP * (0.22 if i % 2 == 0 else -0.22))
            st = d_targ.cells[i].copy().shift(RIGHT * 0.36 + UP * (0.22 if i % 2 == 0 else -0.22))
            d_ctrl.cells.add(sc)
            d_targ.cells.add(st)
            new_ctrl.append(FadeIn(sc, scale=0.5))
            new_targ.append(FadeIn(st, scale=0.5))
        self.play(*new_ctrl, *new_targ, run_time=0.8)
        self.finish()


class S06bColBlot(SpokenScene):
    """Dishes become 2-lane blot + paired Growth bars; Y-shaped antibodies dock & light up bands."""
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        # Match end state of s06a_col_control: 6 + 4 grown cells, labels, faded TEAL dots in Target
        d_ctrl = make_dish(center=[-2.65, -0.35, 0.0], radius=1.95, n_cells=6, seed=10,
                           include_dots=True, label="Control siRNA")
        d_targ = make_dish(center=[2.65, -0.35, 0.0], radius=1.95, n_cells=6, seed=10,
                           include_dots=True, label="Target siRNA")
        for cell in d_targ.cells:
            for sub in cell[2:]:
                sub.set_opacity(0.08)
        for i in range(4):
            sc = d_ctrl.cells[i].copy().shift(RIGHT * 0.36 + UP * (0.22 if i % 2 == 0 else -0.22))
            st = d_targ.cells[i].copy().shift(RIGHT * 0.36 + UP * (0.22 if i % 2 == 0 else -0.22))
            d_ctrl.cells.add(sc)
            d_targ.cells.add(st)
        self.add(badge, d_ctrl, d_targ, stag)

        self.at("on a protein blot")
        blot = make_blot_group(
            lanes=["Control", "Target siRNA"],
            bands_op=[0.08, 0.05],
            growth_h=[0.12, 0.12],
            center=(0.1, -0.10, 0.0),
            show_load=False,
        )
        self.play(
            FadeOut(VGroup(d_ctrl, d_targ), scale=0.65),
            FadeIn(blot, scale=0.92),
            run_time=1.0,
            rate_func=smooth,
        )

        self.at("An antibody binds")
        ab1 = make_antibody(pos=[blot.lane_xs[0], blot.bands[0].get_top()[1] + 0.18, 0.0], scale=0.38)
        ab2 = make_antibody(pos=[blot.lane_xs[1], blot.bands[1].get_top()[1] + 0.18, 0.0], scale=0.38)
        ab_lab = T("antibody", size=24, color=TEXT).next_to(blot.frame, LEFT, buff=0.22)
        ab_lab.move_to([ab_lab.get_center()[0], blot.bands[0].get_center()[1], 0])
        self.play(FadeIn(ab1, shift=LEFT * 0.15), FadeIn(ab2, shift=RIGHT * 0.15), FadeIn(ab_lab), run_time=0.6)

        self.at("equal sample loaded")
        load_note = T("equal sample loaded", size=22, color=C_OTHER).next_to(blot.frame, RIGHT, buff=0.25)
        load_note.move_to([load_note.get_center()[0], blot.loads[0].get_center()[1], 0])
        self.play(FadeIn(load_note), run_time=0.45)

        self.at("a brighter band")
        self.play(
            blot.bands[0].animate.set_fill(opacity=1.0).set_stroke(opacity=1.0),
            blot.bands[1].animate.set_fill(opacity=0.22).set_stroke(opacity=0.45),
            run_time=1.4,
        )
        self.play(FadeOut(ab1), FadeOut(ab2), FadeOut(ab_lab), run_time=0.5)
        self.finish()


class S07ColPredict(SpokenScene):
    """Control: 100 units, Treated: 20 units (20% brightness), equal Growth bars, question card."""
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        blot = make_blot_group(
            lanes=["Control", "Target siRNA"],
            bands_op=[1.0, 0.20],
            growth_h=[0.12, 0.12],
            center=(0.0, 0.20, 0.0),
            show_load=True,
        )
        self.add(badge, blot, stag)

        self.at("100 units")
        new_c_lab = T("Control\n100 units", size=24, color=TEXT, weight=BOLD, line_spacing=0.85).move_to(blot.labels[0])
        self.play(swap(blot.labels[0], new_c_lab, run_time=0.45))

        self.at("20 units")
        new_t_lab = T("Treated\n20 units", size=24, color=TEXT, weight=BOLD, line_spacing=0.85).move_to(blot.labels[1])
        self.play(swap(blot.labels[1], new_t_lab, run_time=0.45))

        self.at("still grow normally")
        g_target_h = 0.78 * 1.55
        self.play(
            blot.g_bars[0].animate.stretch_to_fit_height(g_target_h, about_edge=DOWN),
            blot.g_bars[1].animate.stretch_to_fit_height(g_target_h, about_edge=DOWN),
            run_time=0.8,
        )

        self.at("Does this prove")
        q = question_card("Does this prove the gene is unneeded for growth?", y=-3.05, size=28, max_w=9.8)
        self.play(FadeIn(q.question, shift=UP * 0.12), run_time=0.55)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Does this prove the gene is unneeded for growth?"
    CARD = {"y": -3.05, "size": 28, "max_w": 9.8}
    RING_AT = (5.85, -2.10, 0)
    SECONDS = 4.5

    def backdrop(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        blot = make_blot_group(
            lanes=["Control\n100 units", "Treated\n20 units"],
            bands_op=[1.0, 0.20],
            growth_h=[0.78, 0.78],
            center=(0.0, 0.20, 0.0),
            show_load=True,
        )
        return VGroup(badge, blot, stag)


class S09ColAnswer(SpokenScene):
    """Question clears -> 'No.' -> arithmetic 100-20=80, 80/100=80% knockdown -> 20% left connector."""
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        blot = make_blot_group(
            lanes=["Control\n100 units", "Treated\n20 units"],
            bands_op=[1.0, 0.20],
            growth_h=[0.78, 0.78],
            center=(-1.55, 0.20, 0.0),
            show_load=False,
        )
        q = question_card("Does this prove the gene is unneeded for growth?", y=-3.05, size=28, max_w=9.8)
        self.add(badge, blot, stag, q.question)

        # Clear question card first, pulse bold 'No.' chip
        no_chip = chip("No.", color=GOLD, size=36, pad=0.22, fill_opacity=0.22).move_to([3.65, 1.95, 0.0])
        self.play(FadeOut(q.question), FadeIn(no_chip, scale=0.8), run_time=0.55)
        self.play(no_chip.animate.scale(1.12), rate_func=there_and_back, run_time=0.3)

        self.at("100 minus 20")
        eq1 = M("100 − 20 = 80", size=30, color=TEXT).move_to([3.65, 0.95, 0.0])
        # Live animated subtraction counter below eq1
        rem_tr = ValueTracker(100)
        rem_bar_bg = RoundedRectangle(corner_radius=0.08, width=3.8, height=0.26,
                                      stroke_color=C_OTHER, stroke_width=2,
                                      fill_color="#1d2436", fill_opacity=0.95).move_to([3.65, 0.25, 0.0])
        rem_bar = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.06,
            width=max(0.10, 3.72 * rem_tr.get_value() / 100.0),
            height=0.18, stroke_width=0, fill_color=C_TARGET, fill_opacity=0.9
        ).move_to([3.65 - 1.86 + max(0.10, 3.72 * rem_tr.get_value() / 100.0) / 2, 0.25, 0.0]))
        self.play(FadeIn(eq1, shift=UP * 0.1), FadeIn(rem_bar_bg), FadeIn(rem_bar), run_time=0.55)
        self.play(rem_tr.animate.set_value(20), run_time=1.8, rate_func=smooth)

        self.at("80 out of 100")
        eq2 = M("80 / 100 = 80% knockdown", size=26, color=C_TARGET).move_to([3.65, -0.45, 0.0])
        self.play(FadeIn(eq2, shift=UP * 0.1), run_time=0.65)
        self.wait(1.0)

        self.at("remains")
        self.play(FadeOut(eq1), FadeOut(eq2), FadeOut(rem_bar_bg), FadeOut(rem_bar), run_time=0.35)
        brace = Brace(blot.bands[1], RIGHT, color=C_TARGET, buff=0.14)
        left_tag = T("20% left", size=26, color=C_TARGET, weight=BOLD).next_to(brace, RIGHT, buff=0.16)
        self.play(Create(brace), FadeIn(left_tag), run_time=0.55)

        self.at("may still be enough")
        # Route connector to the right of the lane label so it never touches text
        rx = left_tag.get_center()[0] + 0.15
        p_top = np.array([rx, left_tag.get_bottom()[1] - 0.10, 0.0])
        p_mid = np.array([rx, blot.g_bars[1].get_center()[1], 0.0])
        p_bar = np.array([blot.g_bars[1].get_right()[0] + 0.08, blot.g_bars[1].get_center()[1], 0.0])
        conn = VGroup(
            DashedLine(p_top, p_mid, color=GOLD, stroke_width=3),
            DashedLine(p_mid, p_bar, color=GOLD, stroke_width=3),
        )
        q_dot = T("?", size=30, color=GOLD, weight=BOLD).next_to(conn[0], RIGHT, buff=0.14)
        self.play(Create(conn), FadeIn(q_dot), run_time=0.75)

        self.at("A knockdown lowers protein")
        take = T("lowers protein — rarely removes all", size=26, color=TEXT).move_to([0.2, -3.05, 0.0])
        self.play(FadeIn(take, shift=UP * 0.1), run_time=0.65)
        self.finish()


class S10GradOfftarget(SpokenScene):
    """Hex hops to Graduate; Alternative result -> off-target close-up -> guide 2 -> 3-lane blot."""
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        # Alternative result: treated growth bar starts LOW from the start
        alt_tag = T("Alternative result", size=28, color=GOLD, weight=BOLD).move_to([0.0, 2.75, 0.0])
        blot2 = make_blot_group(
            lanes=["Control", "Target siRNA"],
            bands_op=[1.0, 0.22],
            growth_h=[0.78, 0.28],
            center=(0.0, 0.0, 0.0),
            show_load=True,
        )
        self.add(badge, alt_tag, blot2, stag)

        # Hop cue from TASK.md: "what if treated"
        self.at("what if treated", lead=0.0)
        badge_hop(self, badge, 3, run_time=0.58)

        self.at("A short matching stretch")
        # Clear blot and show large cell close-up
        self.play(FadeOut(alt_tag), FadeOut(blot2), run_time=0.45)

        ago = make_ago2(pos=[-2.6, 0.55, 0.0], radius=0.58, label=True)
        g1 = make_sirna(length=1.15, double=False, tip_shape="flat", pos=[-2.2, 0.55, 0.0])
        g1_lab = T("guide 1", size=24, color=C_SIRNA, weight=BOLD).next_to(ago, DOWN, buff=0.14)
        t_mrna = make_mrna([0.3, 0.55, 0.0], [4.2, 0.55, 0.0], color=C_TARGET, waves=5, stroke_w=6)
        t_lab = T("target mRNA", size=24, color=C_TARGET, weight=BOLD).move_to([4.05, 0.95, 0.0])
        gray_m = make_mrna([0.3, -1.05, 0.0], [4.2, -1.05, 0.0], color=C_OTHER, waves=5, stroke_w=5.5)
        g_lab = T("bystander mRNA", size=24, color=C_OTHER).next_to(gray_m, DOWN, buff=0.14)
        byst_dots = make_drift_dots([4.9, -1.05, 0.0], 5, 0.12, 0.65, C_OTHER, radius=0.08, seed=42, speed=0.12)
        attach_drift(byst_dots, speed_scale=0.6)

        self.play(FadeIn(ago), FadeIn(g1), FadeIn(g1_lab), Create(t_mrna), FadeIn(t_lab),
                  Create(gray_m), FadeIn(g_lab), FadeIn(byst_dots), run_time=0.8)

        # Move Argonaute2 + guide 1 onto target mRNA, visibly cut and separate fragments
        ago1_grp = VGroup(ago, g1, g1_lab)
        self.play(ago1_grp.animate.move_to([2.05, 0.36, 0.0]), run_time=0.65, rate_func=smooth)
        cut_mark = Line([2.30, 0.80, 0.0], [2.30, 0.30, 0.0], color=GOLD, stroke_width=4.5)
        f1 = make_mrna([0.3, 0.55, 0.0], [2.10, 0.55, 0.0], color=C_TARGET, waves=2.2, stroke_w=6)
        f2 = make_mrna([2.50, 0.55, 0.0], [4.2, 0.55, 0.0], color=C_TARGET, waves=2.2, stroke_w=6)
        self.play(Create(cut_mark), run_time=0.18)
        self.remove(t_mrna)
        self.add(f1, f2)
        self.play(
            FadeOut(cut_mark),
            f1.animate.shift(LEFT * 0.55 + UP * 0.16),
            f2.animate.shift(RIGHT * 0.55 + DOWN * 0.16),
            run_time=0.5,
            rate_func=smooth,
        )
        self.play(FadeOut(f1), FadeOut(f2), FadeOut(t_lab), run_time=0.4)

        self.at("the wrong message")
        # Same guide 1 docks to GRAY bystander mRNA by only a short matching stretch (NO cut!)
        short_hi = RoundedRectangle(corner_radius=0.05, width=0.55, height=0.22,
                                    stroke_color=C_WARN, stroke_width=2.5,
                                    fill_color=C_WARN, fill_opacity=0.25).move_to([1.3, -1.05, 0.0])
        self.play(ago1_grp.animate.move_to([-0.15, -0.95, 0.0]), FadeIn(short_hi), run_time=0.7)
        self.play(*[byst_dots[i].animate.set_opacity(0.15) for i in range(3)], run_time=0.5)

        self.at("an off")
        off_tag = chip("off-target", color=C_WARN, size=26, pad=0.14, fill_opacity=0.22).next_to(short_hi, DOWN, buff=0.62).shift(RIGHT * 0.55)
        self.play(FadeIn(off_tag, scale=0.8), run_time=0.4)

        self.at("A second siRNA")
        # Clear old target label so it doesn't linger beside guide 2
        t_mrna2 = make_mrna([0.3, 1.35, 0.0], [4.6, 1.35, 0.0], color=C_TARGET, waves=5, stroke_w=6)
        g2 = make_sirna(length=1.15, double=False, tip_shape="pointed", pos=[-0.65, 1.35, 0.0])
        g2_lab = T("guide 2", size=24, color=C_SIRNA, weight=BOLD).next_to(g2, UP, buff=0.16)
        site2 = RoundedRectangle(corner_radius=0.05, width=0.85, height=0.22,
                                 stroke_color=C_TARGET, stroke_width=2.5,
                                 fill_color=C_TARGET, fill_opacity=0.35).move_to([3.45, 1.35, 0.0])
        self.play(FadeOut(t_lab), Create(t_mrna2), FadeIn(g2), FadeIn(g2_lab), FadeIn(site2), run_time=0.65)
        self.play(VGroup(g2, g2_lab).animate.shift(RIGHT * 3.30), run_time=0.7)

        self.at("If both lower")
        closeup = VGroup(ago1_grp, gray_m, g_lab, byst_dots, short_hi, off_tag,
                         t_mrna2, g2, g2_lab, site2)
        blot3 = make_blot_group(
            lanes=["Control", "siRNA 1", "siRNA 2"],
            bands_op=[1.0, 0.22, 0.24],
            growth_h=[0.78, 0.30, 0.30],
            center=(-0.45, 0.05, 0.0),
            lane_w=1.55,
            gap=0.40,
            show_load=False,
        )
        self.play(FadeOut(closeup), FadeIn(blot3), run_time=0.65)

        self.at("supports the gene's role")
        sup_tag = chip("Supports target role", color=C_SUPPORT, size=26, pad=0.16, fill_opacity=0.22)
        sup_tag.move_to([4.15, -0.55, 0.0])
        self.play(FadeIn(sup_tag, scale=0.85), run_time=0.5)
        self.finish()


class S11GradRescue(SpokenScene):
    """Rescue copy with silent changes -> escapes guide -> makes protein -> 4-lane blot + warning."""
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        # Cell close-up starts on screen
        orig_dna = make_dna(center=[-3.3, 1.15, 0.0], width=2.5, seed=7, stroke_w=4.5)
        orig_lab = T("Original gene", size=24, color=C_DNA, weight=BOLD).next_to(orig_dna, UP, buff=0.14)
        self.add(badge, orig_dna, orig_lab, stag)

        self.at("rescue")
        res_dna = make_dna(center=[-3.3, -0.65, 0.0], width=2.5, seed=9, stroke_w=4.5)
        res_outline = SurroundingRectangle(res_dna.target, color=GOLD, stroke_width=3, buff=0.06)
        res_lab = T("Rescue copy", size=24, color=C_DNA, weight=BOLD).next_to(res_dna, DOWN, buff=0.14)
        self.play(FadeIn(res_dna), Create(res_outline), FadeIn(res_lab), run_time=0.65)

        self.at("silent changes")
        ch_lab = T("changed letters", size=22, color=GOLD).next_to(res_lab, DOWN, buff=0.12)
        self.play(FadeIn(ch_lab), run_time=0.45)

        self.at("same amino acids")
        # Small schematic inset: original and changed sites both point to same row of TEAL beads
        inset = RoundedRectangle(corner_radius=0.14, width=4.6, height=1.55,
                                 stroke_color=C_OTHER, stroke_width=2.5,
                                 fill_color="#181f2e", fill_opacity=0.95).move_to([3.3, 1.80, 0.0])
        row_orig = RoundedRectangle(corner_radius=0.06, width=1.4, height=0.22,
                                    stroke_color=C_TARGET, stroke_width=2,
                                    fill_color=C_TARGET, fill_opacity=0.5).move_to([2.2, 2.16, 0.0])
        row_chg = RoundedRectangle(corner_radius=0.06, width=1.4, height=0.22,
                                   stroke_color=GOLD, stroke_width=2.5,
                                   fill_color=C_TARGET, fill_opacity=0.5).move_to([2.2, 1.44, 0.0])
        beads = VGroup(*[Circle(radius=0.12, stroke_color=C_TARGET, stroke_width=2,
                                fill_color=C_TARGET, fill_opacity=0.85) for _ in range(4)]).arrange(RIGHT, buff=0.10)
        beads.move_to([4.55, 1.80, 0.0])
        a1 = Arrow(row_orig.get_right(), beads.get_left() + UP * 0.12, buff=0.08, color=TEXT, stroke_width=2.5)
        a2 = Arrow(row_chg.get_right(), beads.get_left() + DOWN * 0.12, buff=0.08, color=TEXT, stroke_width=2.5)
        aa_lab = T("same amino acids", size=22, color=TEXT).next_to(inset, UP, buff=0.10)
        aa_grp = VGroup(inset, row_orig, row_chg, beads, a1, a2, aa_lab)
        self.play(FadeIn(aa_grp), run_time=0.6)

        self.at("escapes the guide")
        # Rescue mRNA exits carrying outline tag; Argonaute2 (well below inset) cuts original mRNA, misses rescue mRNA
        ago = make_ago2(pos=[0.65, -0.22, 0.0], radius=0.46, label=False)
        guide = make_sirna(length=0.92, double=False, pos=[0.98, -0.22, 0.0])
        orig_m = make_mrna([0.3, -0.25, 0.0], [3.1, -0.25, 0.0], color=C_TARGET, waves=3.5, stroke_w=5.5)
        res_m = make_mrna([0.3, -1.42, 0.0], [3.1, -1.42, 0.0], color=C_TARGET, waves=3.5, stroke_w=5.5)
        res_m_tag = RoundedRectangle(corner_radius=0.05, width=0.55, height=0.22,
                                     stroke_color=GOLD, stroke_width=2.5, fill_opacity=0).move_to([1.7, -1.42, 0.0])
        self.play(FadeIn(ago), FadeIn(guide), Create(orig_m), Create(res_m), Create(res_m_tag), run_time=0.6)
        self.play(VGroup(ago, guide).animate.move_to([1.65, -0.22, 0.0]), run_time=0.5)
        cut_mark = Line([1.95, 0.08, 0.0], [1.95, -0.58, 0.0], color=GOLD, stroke_width=4.5)
        orig_fl = make_mrna([0.3, -0.25, 0.0], [1.78, -0.25, 0.0], color=C_TARGET, waves=2, stroke_w=5.5)
        orig_fr = make_mrna([2.12, -0.25, 0.0], [3.1, -0.25, 0.0], color=C_TARGET, waves=1.5, stroke_w=5.5)
        self.play(Create(cut_mark), run_time=0.16)
        self.remove(orig_m)
        self.add(orig_fl, orig_fr)
        self.play(
            FadeOut(cut_mark),
            orig_fl.animate.shift(LEFT * 0.42 + UP * 0.14),
            orig_fr.animate.shift(RIGHT * 0.42 + UP * 0.14),
            run_time=0.45,
            rate_func=smooth,
        )
        self.play(FadeOut(orig_fl), FadeOut(orig_fr), run_time=0.35)

        self.at("makes the protein")
        new_dots = VGroup(*[Dot([3.6 + i * 0.35, -1.42 + (0.18 if i % 2 == 0 else -0.15), 0.0],
                                radius=0.095, color=C_TARGET) for i in range(4)])
        self.play(LaggedStart(*[FadeIn(d, scale=0.4) for d in new_dots], lag_ratio=0.15), run_time=0.65)

        self.at("If growth returns")
        closeup = VGroup(orig_dna, orig_lab, res_dna, res_outline, res_lab, ch_lab,
                         aa_grp, ago, guide, res_m, res_m_tag, new_dots)
        blot4 = make_blot_group(
            lanes=["Control", "siRNA 1", "siRNA 2", "siRNA + rescue"],
            bands_op=[1.0, 0.22, 0.24, 0.96],
            growth_h=[0.78, 0.30, 0.30, 0.74],
            center=(0.0, 0.20, 0.0),
            lane_w=1.70,
            gap=0.35,
            lane_label_size=22,
            show_load=False,
        )
        sup_tag = chip("Supports target role", color=C_SUPPORT, size=24, pad=0.14, fill_opacity=0.22)
        sup_tag.move_to([-2.3, -2.95, 0.0])
        self.play(FadeOut(closeup), FadeIn(blot4), FadeIn(sup_tag), run_time=0.7)

        self.at("could still contribute")
        warn_box = chip("off-target not fully ruled out", color=C_WARN, size=24, pad=0.14, fill_opacity=0.14)
        warn_box.move_to([2.4, -2.95, 0.0])
        self.play(FadeIn(warn_box), run_time=0.5)
        self.finish()


class S12GradEnabled(SpokenScene):
    """Quick enabled row: plain cell at left + 3 labeled objects (no people, no big cards)."""
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        cell_icon = make_cell_icon(pos=[-4.0, -0.35, 0.0], radius=0.92)
        bob(cell_icon, amp=0.05, speed=1.6)
        self.add(badge, cell_icon, stag)

        # 1. Multi-well screening plate grid — 'genome-wide screens'
        self.at("genome")
        plate_box = RoundedRectangle(corner_radius=0.10, width=1.65, height=1.15,
                                     stroke_color=TEXT, stroke_width=2.5,
                                     fill_color="#1c2434", fill_opacity=0.95).move_to([-0.95, -0.15, 0.0])
        wells = VGroup(*[
            Circle(radius=0.095, stroke_color=C_OTHER, stroke_width=1.5,
                   fill_color=C_TARGET if (r + c) % 3 == 0 else "#2a3245",
                   fill_opacity=0.85)
            for r in range(3) for c in range(4)
        ]).arrange_in_grid(3, 4, buff=0.14).move_to(plate_box)
        lbl1 = T("genome-wide\nscreens", size=22, color=TEXT, weight=BOLD, line_spacing=0.85).next_to(plate_box, DOWN, buff=0.22)
        grp1 = VGroup(plate_box, wells, lbl1)
        self.play(FadeIn(grp1, scale=0.75), run_time=0.45)

        # 2. Schematic membrane with opening ion pore — 'force-sensing channels'
        self.at("force")
        mc = np.array([2.05, -0.15, 0.0])
        mem_l = RoundedRectangle(corner_radius=0.06, width=0.65, height=0.26,
                                 stroke_color=TEXT, stroke_width=2, fill_color=C_OTHER, fill_opacity=0.7).move_to(mc + LEFT * 0.56)
        mem_r = RoundedRectangle(corner_radius=0.06, width=0.65, height=0.26,
                                 stroke_color=TEXT, stroke_width=2, fill_color=C_OTHER, fill_opacity=0.7).move_to(mc + RIGHT * 0.56)
        pore_l = RoundedRectangle(corner_radius=0.05, width=0.20, height=0.62,
                                  stroke_color=C_TARGET, stroke_width=2.5, fill_color=C_TARGET, fill_opacity=0.45).move_to(mc + LEFT * 0.22)
        pore_r = RoundedRectangle(corner_radius=0.05, width=0.20, height=0.62,
                                  stroke_color=C_TARGET, stroke_width=2.5, fill_color=C_TARGET, fill_opacity=0.45).move_to(mc + RIGHT * 0.22)
        ion_arr = Arrow(mc + UP * 0.65, mc + DOWN * 0.65, buff=0.05, color=GOLD, stroke_width=3.5)
        lbl2 = T("force-sensing\nchannels", size=22, color=TEXT, weight=BOLD, line_spacing=0.85).move_to([2.05, -1.32, 0.0])
        grp2 = VGroup(mem_l, mem_r, pore_l, pore_r, ion_arr, lbl2)
        self.play(FadeIn(grp2, scale=0.75), run_time=0.45)

        # 3. Medicine vial with short ORANGE RNA strand — 'siRNA medicines'
        self.at("medicines")
        vc = np.array([5.0, -0.15, 0.0])
        vial = RoundedRectangle(corner_radius=0.10, width=0.78, height=1.10,
                                stroke_color=TEXT, stroke_width=2.5,
                                fill_color="#1c2434", fill_opacity=0.95).move_to(vc)
        cap = RoundedRectangle(corner_radius=0.04, width=0.52, height=0.22,
                               stroke_color=TEXT, stroke_width=2,
                               fill_color=GOLD, fill_opacity=0.85).next_to(vial, UP, buff=0.02)
        rna_in = make_sirna(length=0.52, double=True, pos=vc + DOWN * 0.08)
        lbl3 = T("siRNA\nmedicines", size=22, color=TEXT, weight=BOLD, line_spacing=0.85).move_to([5.0, -1.32, 0.0])
        grp3 = VGroup(vial, cap, rna_in, lbl3)
        self.play(FadeIn(grp3, scale=0.75), run_time=0.45)

        self.wait(0.3)
        self.play(FadeOut(grp1), FadeOut(grp2), FadeOut(grp3), run_time=0.35)
        self.finish()


class S13Close(SpokenScene):
    """Corner badge expands into full HopLadder at left; cell dish + dimmer slider at right."""
    def construct(self):
        badge = level_badge(3)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.55,
            y_bottom=-2.45,
            spacing=1.42,
            text_w=6.2,
            hex_h=0.68,
            level_size=24,
            title_size=22,
        )
        # Opening cell dish with intact BLUE DNA + dimmer slider at frame right
        cell = make_cell_zoom(center=(3.0, 0.05, 0.0), radius=1.82, nuc_r=0.86, dna_w=1.48, seed=7,
                              n_teal=8, n_gray=9)
        attach_drift(cell.teal_dots, speed_scale=0.85)
        attach_drift(cell.gray_dots, speed_scale=0.75)
        slider_tr = ValueTracker(0.45)
        slider = make_dimmer_slider(pos=(5.45, 0.05, 0.0), height=2.45, tracker=slider_tr)
        stag = scope_tag("schematic")

        self.add(badge, cell, slider, stag)
        self.play(ReplacementTransform(badge, lad), run_time=0.65)

        # TASK.md cues for the four rungs (single-word cues, first occurrence in scene)
        self.at("rnai", lead=0.0)
        f0 = lad.fill(0, "Lower protein, leave DNA intact")
        self.play(FadeIn(f0, shift=RIGHT * 0.12), run_time=0.45)

        self.at("a")
        f1 = lad.fill(1, "Guide directs cutting of matching RNA")
        self.play(FadeIn(f1, shift=RIGHT * 0.12), run_time=0.4)

        self.at("role")
        f2 = lad.fill(2, "Measure protein left after knockdown")
        self.play(FadeIn(f2, shift=RIGHT * 0.12), run_time=0.4)

        self.at("lowering")
        f3 = lad.fill(3, "Two guides and rescue test cause")
        self.play(
            FadeIn(f3, shift=RIGHT * 0.12),
            slider_tr.animate.set_value(0.28),
            run_time=0.6,
        )
        self.finish()


class S14End(EndCard):
    LINE = "RNAi tests a gene's role by lowering its protein while leaving the DNA intact."
