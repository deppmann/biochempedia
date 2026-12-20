"""Lesion Studies and Patient Case Studies — STEMhop ladder film.

COLOUR MAP (one colour per concept, kept identical across all scenes):
  TISSUE       #94A3B8  neutral light-gray schematic brain tissue outlines & healthy pathways
  TISSUE_FILL  #243040  subtle dark interior fill for schematic tissue silhouettes
  LESION       #E84D9E  magenta: damaged tissue / hatched lesion patch / cut pathway gap
  TASK_A       #3FB8C0  teal: Ability 1 / Task A indicator & score bar (TEAL)
  TASK_B       #F97316  orange: Ability 2 / Task B indicator & score bar
  REF          #CBD5E1  light gray: usual-score (undamaged) reference marks, neutral outlines, scope tags
  CURRENT      #FACC15  bright yellow: electric current dots in the fuse analogy only
  GOLD         #D4A843  gold: level badge active rung, level name, double dissociation title, predict question
  TEXT         #F1F5F9  off-white: primary labels, signal pulses along neural pathways

ONE WORLD CARRIED THROUGH THE FILM:
  An abstract, isolated schematic brain map (no head or body) paired with two ability/task indicators
  (teal and orange) and the compact hop-ladder level badge in the top-left corner.

WHAT CHANGES ON SCREEN IN EACH SPOKEN SCENE (and what computes it):
  s00_g7_hook          Magenta hatched lesion grows over the schematic tissue; teal Ability 1 tracker drops from 0.85 to 0.24 while orange stays at 0.85; boundary trace highlights lesion on the question.
  s02_g7_fuse          Lesion outline traces and is labeled; morphs into a parallel battery-fuse-lamp circuit with arc-length-parameterized moving current dots; teal fuse slides out, magenta gap stops ONLY teal-branch dots and dims teal lamp while orange loop keeps running; returns to brain map.
  s03_hs_damage        Hex arc-hops Grade 7 -> High school; lesion boundary traces for stroke/surgery; swaps to "Planned lesion" map where target patch is outlined then filled with magenta while indicators show "?"; returns to patient map.
  s04_hs_measure       Vertical indicators morph into horizontal score tracks; teal bar grows across track with "better" arrow; usual-score (undamaged) reference ticks drop at 0.85; teal settles at 0.24 below mark and orange settles at 0.83 near mark.
  s05_hs_uses          Patient map stays while score tracks tuck up; three small labeled objects (pathway gap, test sheet, mini tissue map) pop in one per spoken job and fade out together.
  s06_col_scores       Hex arc-hops High school -> College; labels swap to Task A / Task B; layout compacts into left "First case" panel; bars animate to low A (0.24) and near-normal B (0.83) against 0.85 usual-score marks.
  s07_col_predict      Matching "Second case" panel slides in on right with lesion in a different region and empty "?" tracks; question card appears above both panels.
  s09_col_answer       Second case tracks clear "?" and animate to near-normal A (0.83) and low B (0.24); outlines highlight the two low scores then the two spared scores; title swaps to "Double dissociation".
  s10_grad_extent      Hex arc-hops College -> Graduate; first-case map enlarges with adjacent region outlines; dashed "Possible wider damage" outline expands; gray fiber through lesion carries live signal pulses that fade at the cut while downstream pulses finish; schematic scan inset traces visible damage; dashed outline clears.
  s11_grad_control     Matched "Lesion group" and "Control group" panels (3 mini brain maps each) share "Same procedure"; control bars rise to near-normal (0.83), then control teal bar morphs down to 0.26 with dashed outline "Possible result" and "?" on "Same procedure".
  s12_grad_inference   Before-damage pathway replays live pulses through future lesion site to intact distant region and Task A track (0.83); magenta lesion cuts pathway, incoming pulses fade, downstream finish, then Task A drops to 0.24; "later" beat grows thin dashed detour with sparse pulses and Task A creeps partway back to 0.58.
  s13_grad_discoveries Patient brain map stays (magenta only on tissue); three neutral-gray schematic objects pop in one per item (overlapping test sheets, running unnumbered clock, dual-width sensory fibers with pulses) and fade together.
  s14_close            Corner badge expands into full HopLadder (here=3) on the left while combined brain map + Task A/B score panel sits on the right; the four rung lines reveal in order on the script cues.
"""

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film palette
TISSUE = "#94A3B8"
TISSUE_FILL = "#243040"
LESION = "#E84D9E"
TASK_A = TEAL          # #3FB8C0
TASK_B = "#F97316"     # vivid orange, clearly distinct from GOLD and LESION
REF = "#CBD5E1"        # high-contrast light gray for marks, ticks, and scope tags
CURRENT = "#FACC15"    # bright yellow for fuse-analogy electric current dots
LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
REF_SCORE = 0.85
LOW_SCORE = 0.24
NEAR_NORMAL = 0.83


# ------------------------------------------------------------------ Level badge (shared across ladder scenes)
def level_badge(level_index):
    """Compact hop-ladder badge placed strictly inside x [-6.3, -3.6], y [1.7, 3.5]."""
    x_lad = -6.02
    y_bot = 1.92
    spacing = 0.39
    half = 0.18
    top_y = y_bot + 3 * spacing

    rails = VGroup(
        Line([x_lad - half, y_bot - 0.14, 0], [x_lad - half, top_y + 0.24, 0], color=TEXT, stroke_width=3.2),
        Line([x_lad + half, y_bot - 0.14, 0], [x_lad + half, top_y + 0.24, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x_lad - half, y_bot + i * spacing, 0], [x_lad + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    active_y = y_bot + level_index * spacing
    gold_bar = Line([x_lad - half * 0.85, active_y, 0], [x_lad + half * 0.85, active_y, 0],
                    color=GOLD, stroke_width=5.0)
    gold_bar.set_cap_style(CapStyleType.ROUND)
    gold_bar.layout_ok = True

    hx = hex_mascot(0.36)
    hx.move_to([x_lad, active_y + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    if label.width > 1.95:
        label.scale(1.95 / label.width)
    label.move_to([x_lad + half + 0.20, (y_bot + top_y) / 2, 0], aligned_edge=LEFT)
    label.layout_ok = True

    g = VGroup(rails, rungs, gold_bar, hx, label)
    g.x_lad = x_lad
    g.y_bot = y_bot
    g.spacing = spacing
    g.half = half
    g.gold_bar = gold_bar
    g.hex = hx
    g.label = label
    g.level = level_index
    return g


def badge_hop(scene, badge, new_level, run_time=0.6):
    """Arc-hop Hex up one rung, move gold highlight, swap level name, single subtle bump."""
    old_level = badge.level
    new_y = badge.y_bot + new_level * badge.spacing
    new_hex_pos = np.array([badge.x_lad, new_y + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[new_level], size=30, color=GOLD, weight=BOLD)
    if new_label.width > 1.95:
        new_label.scale(1.95 / new_label.width)
    new_label.move_to([badge.x_lad + badge.half + 0.20, (badge.y_bot + badge.y_bot + 3 * badge.spacing) / 2, 0],
                      aligned_edge=LEFT)
    new_label.layout_ok = True
    up = new_level > old_level
    scene.play(
        badge.hex.animate(path_arc=(-1.05 if up else 1.05)).move_to(new_hex_pos),
        badge.gold_bar.animate.move_to([badge.x_lad, new_y, 0]),
        swap(badge.label, new_label, run_time=run_time),
        run_time=run_time,
    )
    badge.remove(badge.label)
    badge.add(new_label)
    badge.label = new_label
    badge.level = new_level
    scene.play(badge.hex.animate.shift(DOWN * 0.05), rate_func=there_and_back, run_time=0.18)


def tag_schematic(text="schematic", size=22):
    t = T(text, size=size, color=REF)
    return t.move_to([FRAME_X - 0.22 - t.width / 2, -FRAME_Y + 0.30 + t.height / 2, 0])


# ------------------------------------------------------------------ Geometry helpers for hatched lesion patches
def _poly_clip_diag_lines(pts_2d, spacing=0.15, stroke_color=LESION, stroke_width=2.6, opacity=0.85):
    """Exact diagonal hatch lines (slope +1, i.e. y - x = c) clipped inside a polygon."""
    pts = np.asarray(pts_2d, dtype=float)
    n = len(pts)
    vals = pts[:, 1] - pts[:, 0]
    c_min, c_max = vals.min(), vals.max()
    lines = VGroup()
    c = c_min + spacing * 0.55
    while c < c_max - spacing * 0.15:
        xs = []
        for i in range(n):
            p1, p2 = pts[i], pts[(i + 1) % n]
            d1 = (p1[1] - p1[0]) - c
            d2 = (p2[1] - p2[0]) - c
            if (d1 <= 0 < d2) or (d2 <= 0 < d1):
                t = -d1 / (d2 - d1)
                x_int = p1[0] + t * (p2[0] - p1[0])
                xs.append(x_int)
        xs.sort()
        for j in range(0, len(xs) - 1, 2):
            xa, xb = xs[j], xs[j + 1]
            if xb - xa > 0.02:
                ln = Line([xa, xa + c, 0], [xb, xb + c, 0],
                          color=stroke_color, stroke_width=stroke_width, stroke_opacity=opacity)
                ln.layout_ok = True
                lines.add(ln)
        c += spacing
    return lines


def _smooth_closed(ctrl_pts, n_samples=48):
    """Catmull-Rom closed curve sampled into dense 2D polygon points."""
    p = np.asarray(ctrl_pts, dtype=float)
    m = len(p)
    out = []
    per = max(4, n_samples // m)
    for i in range(m):
        p0, p1, p2, p3 = p[(i - 1) % m], p[i], p[(i + 1) % m], p[(i + 2) % m]
        for k in range(per):
            t = k / per
            t2, t3 = t * t, t * t * t
            pt = 0.5 * (
                (2 * p1)
                + (-p0 + p2) * t
                + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2
                + (-p0 + 3 * p1 - 3 * p2 + p3) * t3
            )
            out.append(pt)
    return np.array(out)


# Canonical abstract brain outline & two clearly separated lesion patches (centered near origin, width ~4.2, height ~3.2)
_BRAIN_CTRL = [
    (-2.05, 0.25),
    (-1.82, 1.12),
    (-0.95, 1.56),
    (0.08, 1.62),
    (1.05, 1.48),
    (1.88, 0.96),
    (2.12, 0.12),
    (1.75, -0.78),
    (1.12, -1.24),
    (0.42, -1.08),
    (0.02, -1.52),
    (-0.56, -1.48),
    (-0.92, -0.98),
    (-1.62, -0.82),
]

_LESION_1_CTRL = [
    (-1.26, 0.24),
    (-0.96, 0.98),
    (-0.22, 1.10),
    (0.18, 0.56),
    (-0.18, -0.02),
    (-0.90, -0.10),
]

_LESION_2_CTRL = [
    (0.40, -0.04),
    (1.04, 0.26),
    (1.56, -0.18),
    (1.40, -0.78),
    (0.76, -0.92),
    (0.28, -0.52),
]


def make_lesion_patch(which=1, scale=1.0, center=ORIGIN, color=LESION, spacing=0.14, fill_opacity=0.28, stroke_width=3.2):
    """Build a hatched irregular magenta lesion patch matching the brain coordinates."""
    ctrl = _LESION_1_CTRL if which == 1 else _LESION_2_CTRL
    pts2 = _smooth_closed(ctrl, n_samples=42) * scale
    pts3 = np.column_stack([pts2, np.zeros(len(pts2))])
    outline = Polygon(*pts3, color=color, stroke_width=stroke_width, fill_color=color, fill_opacity=fill_opacity)
    hatch = _poly_clip_diag_lines(pts2, spacing=max(0.08, spacing * scale),
                                  stroke_color=color, stroke_width=max(1.8, 2.5 * scale))
    g = VGroup(outline, hatch)
    g.shift(np.array(center, dtype=float))
    g.outline = outline
    g.hatch = hatch
    for m in g.family_members_with_points():
        m.layout_ok = True
    return g


def schematic_brain(center=ORIGIN, scale=1.0, lesion=None, show_sulci=True, show_adjacent=False):
    """Isolated abstract schematic brain map (no head or body)."""
    pts2 = _smooth_closed(_BRAIN_CTRL, n_samples=56) * scale
    pts3 = np.column_stack([pts2, np.zeros(len(pts2))])
    contour = Polygon(*pts3, color=TISSUE, stroke_width=max(2.2, 4.0 * scale),
                      fill_color=TISSUE_FILL, fill_opacity=0.92)
    g = VGroup(contour)

    if show_sulci:
        sulci_defs = [
            [(-1.25, 0.05), (-0.45, -0.18), (0.35, -0.05), (1.05, 0.35)],
            [(0.08, 1.32), (0.02, 0.52), (0.28, 0.08)],
            [(-0.78, 1.18), (-0.65, 0.65)],
            [(0.88, 1.10), (0.72, 0.58)],
            [(-0.22, -0.56), (0.48, -0.68)],
        ]
        sulci = VGroup()
        for sd in sulci_defs:
            sp = [np.array([x * scale, y * scale, 0]) for x, y in sd]
            vm = VMobject(color=TISSUE, stroke_width=max(1.5, 2.2 * scale), stroke_opacity=0.55)
            vm.set_points_smoothly(sp)
            sulci.add(vm)
        g.add(sulci)
        g.sulci = sulci

    if show_adjacent:
        adj_defs = [
            [(-1.68, 0.40), (-1.45, 0.92), (-1.05, 1.28)],
            [(0.22, 0.78), (0.52, 1.26), (1.12, 1.02)],
            [(-1.12, -0.26), (-0.48, -0.78), (0.18, -0.66)],
        ]
        adj = VGroup()
        for ad in adj_defs:
            ap = [np.array([x * scale, y * scale, 0]) for x, y in ad]
            vm = VMobject(color=REF, stroke_width=max(1.5, 2.2 * scale), stroke_opacity=0.6)
            vm.set_points_smoothly(ap)
            adj.add(vm)
        g.add(adj)
        g.adjacent = adj

    g.shift(np.array(center, dtype=float))
    g.contour = contour
    g.lesion_patch = None
    if lesion in (1, 2):
        lp = make_lesion_patch(lesion, scale=scale, center=center)
        g.add(lp)
        g.lesion_patch = lp
    return g


# ------------------------------------------------------------------ Ability indicators & horizontal score tracks
def vertical_ability_bar(tracker, x, y_bot=-1.9, height=3.4, width=0.82, color=TASK_A, label="Ability 1", show_q=False):
    """Vertical ability indicator bar with live ValueTracker (0..1)."""
    track = RoundedRectangle(corner_radius=0.18, width=width, height=height,
                             stroke_color=REF, stroke_width=2.8, fill_color="#111827", fill_opacity=0.92)
    track.move_to([x, y_bot + height / 2, 0])

    def _make_fill():
        v = float(np.clip(tracker.get_value(), 0.03, 1.0))
        pad = 0.08
        fh = max(0.12, (height - 2 * pad) * v)
        r = RoundedRectangle(corner_radius=0.12, width=width - 2 * pad, height=fh,
                             stroke_width=0, fill_color=color, fill_opacity=0.92)
        r.move_to([x, y_bot + pad + fh / 2, 0])
        return r

    fill = always_redraw(_make_fill)
    lab = T(label, size=26, color=color, weight=BOLD).next_to(track, DOWN, buff=0.22)
    g = VGroup(track, fill, lab)
    g.track = track
    g.fill = fill
    g.label = lab
    if show_q:
        q = T("?", size=56, color=GOLD, weight=BOLD).move_to(track)
        g.add(q)
        g.q = q
    return g


def horiz_score_track(tracker, left_x, y, width=3.8, height=0.58, color=TASK_A, label="Task A",
                      label_pos="left", show_ref=True, ref_val=REF_SCORE):
    """Horizontal score track driven by tracker (0..1), no numbers or axes."""
    track = RoundedRectangle(corner_radius=0.12, width=width, height=height,
                             stroke_color=REF, stroke_width=2.4, fill_color="#111827", fill_opacity=0.92)
    track.move_to([left_x + width / 2, y, 0])

    def _make_fill():
        v = float(np.clip(tracker.get_value(), 0.02, 1.0))
        pad = 0.07
        fw = max(0.10, (width - 2 * pad) * v)
        r = RoundedRectangle(corner_radius=0.08, width=fw, height=height - 2 * pad,
                             stroke_width=0, fill_color=color, fill_opacity=0.92)
        r.move_to([left_x + pad + fw / 2, y, 0])
        r.layout_ok = True
        return r

    fill = always_redraw(_make_fill)
    ref_x = left_x + 0.07 + (width - 0.14) * ref_val
    ref_tick = Line([ref_x, y - height / 2 - 0.11, 0], [ref_x, y + height / 2 + 0.11, 0],
                    color=REF, stroke_width=3.6)
    ref_tick.set_cap_style(CapStyleType.ROUND)
    ref_tick.layout_ok = True

    lab = T(label, size=24, color=color, weight=BOLD)
    if label_pos == "left":
        lab.next_to(track, LEFT, buff=0.22)
    else:
        lab.next_to(track, UP, buff=0.10).align_to(track, LEFT)

    g = VGroup(track, fill, lab)
    if show_ref:
        g.add(ref_tick)
    g.track = track
    g.fill = fill
    g.ref_tick = ref_tick
    g.ref_x = ref_x
    g.label = lab
    return g


def static_horiz_track(value, left_x, y, width=3.2, height=0.46, color=TASK_A, label="Task A",
                       show_bar=True, show_q=False, ref_val=REF_SCORE):
    """Static (or animatable) horizontal score track for case panels and PredictPause."""
    track = RoundedRectangle(corner_radius=0.10, width=width, height=height,
                             stroke_color=REF, stroke_width=2.2, fill_color="#111827", fill_opacity=0.92)
    track.move_to([left_x + width / 2, y, 0])
    pad = 0.06
    fw = max(0.08, (width - 2 * pad) * float(np.clip(value, 0.02, 1.0)))
    bar = RoundedRectangle(corner_radius=0.07, width=fw, height=height - 2 * pad,
                           stroke_width=0, fill_color=color, fill_opacity=0.92)
    bar.move_to([left_x + pad + fw / 2, y, 0])
    bar.layout_ok = True

    ref_x = left_x + pad + (width - 2 * pad) * ref_val
    ref_tick = Line([ref_x, y - height / 2 - 0.09, 0], [ref_x, y + height / 2 + 0.09, 0],
                    color=REF, stroke_width=3.4)
    ref_tick.set_cap_style(CapStyleType.ROUND)
    ref_tick.layout_ok = True

    lab = T(label, size=26, color=color, weight=BOLD).next_to(track, LEFT, buff=0.18)

    g = VGroup(track, ref_tick, lab)
    if show_bar:
        g.add(bar)
    q_mark = T("?", size=26, color=GOLD, weight=BOLD).move_to(track)
    if show_q:
        g.add(q_mark)

    g.track = track
    g.bar = bar
    g.ref_tick = ref_tick
    g.ref_x = ref_x
    g.label = lab
    g.q_mark = q_mark
    g.left_x = left_x
    g.track_w = width
    g.track_h = height
    g.y = y
    g.bar_color = color
    return g


def bar_for_value(track_obj, value, color=None):
    pad = 0.06
    w = track_obj.track_w
    h = track_obj.track_h
    fw = max(0.08, (w - 2 * pad) * float(np.clip(value, 0.02, 1.0)))
    bar = RoundedRectangle(corner_radius=0.07, width=fw, height=h - 2 * pad,
                           stroke_width=0, fill_color=(color or track_obj.bar_color), fill_opacity=0.92)
    bar.move_to([track_obj.left_x + pad + fw / 2, track_obj.y, 0])
    bar.layout_ok = True
    return bar


def make_case_panel(center_x, title, lesion_which=1, val_a=LOW_SCORE, val_b=NEAR_NORMAL,
                    show_bars=True, show_q=False, width=5.6, top=1.48, bottom=-2.95, color=REF):
    """Compact case panel: framed title, schematic brain map above aligned Task A / Task B tracks."""
    h = top - bottom
    cy = (top + bottom) / 2
    frame = RoundedRectangle(corner_radius=0.20, width=width, height=h,
                             stroke_color=color, stroke_width=2.6, fill_color="#0F172A", fill_opacity=0.55)
    frame.move_to([center_x, cy, 0])
    head = T(title, size=28, color=TEXT, weight=BOLD).move_to([center_x, top - 0.36, 0])

    brain = schematic_brain(center=[center_x, cy + 0.42, 0], scale=0.66, lesion=lesion_which)

    track_w = 3.25
    left_x = center_x - track_w / 2 + 0.62
    ta_y = bottom + 1.20
    tb_y = bottom + 0.48
    ta = static_horiz_track(val_a, left_x, ta_y, width=track_w, height=0.44,
                            color=TASK_A, label="Task A", show_bar=show_bars, show_q=show_q)
    tb = static_horiz_track(val_b, left_x, tb_y, width=track_w, height=0.44,
                            color=TASK_B, label="Task B", show_bar=show_bars, show_q=show_q)

    g = VGroup(frame, head, brain, ta, tb)
    g.frame = frame
    g.head = head
    g.brain = brain
    g.ta = ta
    g.tb = tb
    return g


# ------------------------------------------------------------------ Arc-length polyline walker (for current dots & pulses)
class PathWalker:
    """Samples points cleanly by arc length along a piecewise-linear path."""

    def __init__(self, vertices):
        pts = np.asarray(vertices, dtype=float)
        if pts.shape[1] == 2:
            pts = np.column_stack([pts, np.zeros(len(pts))])
        segs = np.linalg.norm(pts[1:] - pts[:-1], axis=1)
        self.pts = pts
        self.cum = np.concatenate([[0.0], np.cumsum(segs)])
        self.length = float(self.cum[-1])

    def point_at(self, s):
        s = float(np.clip(s, 0.0, self.length))
        idx = int(np.searchsorted(self.cum, s, side="right")) - 1
        idx = max(0, min(idx, len(self.pts) - 2))
        seg_len = max(self.cum[idx + 1] - self.cum[idx], 1e-9)
        t = (s - self.cum[idx]) / seg_len
        return self.pts[idx] * (1 - t) + self.pts[idx + 1] * t


def _build_circuit(center=ORIGIN):
    """Build schematic battery + two independent parallel fuse-and-lamp branches."""
    cx, cy = center[0], center[1]
    x_bat = cx - 4.0
    x_l = cx - 2.25
    x_r = cx + 3.75
    y_a = cy + 1.05
    y_b = cy - 0.85
    y_bot = cy - 2.00
    y_mid = (y_a + y_b) / 2.0

    # Battery symbol on left (+ top plate, - bottom plate)
    bat_top_plate = Line([x_bat - 0.42, y_mid + 0.16, 0], [x_bat + 0.42, y_mid + 0.16, 0], color=TEXT, stroke_width=5)
    bat_bot_plate = Line([x_bat - 0.22, y_mid - 0.16, 0], [x_bat + 0.22, y_mid - 0.16, 0], color=TEXT, stroke_width=7)
    bat_plus = T("+", size=24, color=CURRENT, weight=BOLD).move_to([x_bat - 0.62, y_mid + 0.34, 0])
    bat_minus = T("−", size=24, color=REF, weight=BOLD).move_to([x_bat - 0.62, y_mid - 0.34, 0])
    bat_lab = T("battery", size=24, color=REF).next_to([x_bat - 0.48, y_mid, 0], LEFT, buff=0.32)
    battery = VGroup(bat_top_plate, bat_bot_plate, bat_plus, bat_minus, bat_lab)
    battery.set_z_index(3)

    # Shared supply (+ rail from battery to left split node) and shared return (- rail from right node to battery)
    wires_shared = VGroup(
        Line([x_bat, y_mid + 0.16, 0], [x_bat, y_a, 0], color=REF, stroke_width=4),
        Line([x_bat, y_a, 0], [x_l, y_a, 0], color=REF, stroke_width=4),
        Line([x_r, y_b, 0], [x_r, y_bot, 0], color=REF, stroke_width=4),
        Line([x_r, y_bot, 0], [x_bat, y_bot, 0], color=REF, stroke_width=4),
        Line([x_bat, y_bot, 0], [x_bat, y_mid - 0.16, 0], color=REF, stroke_width=4),
    )
    wires_shared.set_z_index(0)

    # Two independent parallel branches between the + split node (x_l, y_a) and the - return node (x_r, y_b)
    x_f0, x_f1 = cx - 1.10, cx + 0.10
    x_lamp = cx + 2.05
    branch_a_wires = VGroup(
        Line([x_l, y_a, 0], [x_f0, y_a, 0], color=TASK_A, stroke_width=4),
        Line([x_f1, y_a, 0], [x_lamp - 0.44, y_a, 0], color=TASK_A, stroke_width=4),
        Line([x_lamp + 0.44, y_a, 0], [x_r, y_a, 0], color=TASK_A, stroke_width=4),
        Line([x_r, y_a, 0], [x_r, y_b, 0], color=TASK_A, stroke_width=4),
    )
    branch_a_wires.set_z_index(0)

    branch_b_wires = VGroup(
        Line([x_l, y_a, 0], [x_l, y_b, 0], color=TASK_B, stroke_width=4),
        Line([x_l, y_b, 0], [x_f0, y_b, 0], color=TASK_B, stroke_width=4),
        Line([x_f1, y_b, 0], [x_lamp - 0.44, y_b, 0], color=TASK_B, stroke_width=4),
        Line([x_lamp + 0.44, y_b, 0], [x_r, y_b, 0], color=TASK_B, stroke_width=4),
    )
    branch_b_wires.set_z_index(0)

    # Parallel split and rejoin junction dots
    j_split = Dot([x_l, y_a, 0], radius=0.075, color=REF).set_z_index(3)
    j_rejoin = Dot([x_r, y_b, 0], radius=0.075, color=REF).set_z_index(3)
    junctions = VGroup(j_split, j_rejoin)

    # Fuse holders and removable fuses
    def _make_fuse(y, col):
        c0 = Dot([x_f0, y, 0], radius=0.075, color=REF).set_z_index(3)
        c1 = Dot([x_f1, y, 0], radius=0.075, color=REF).set_z_index(3)
        body = RoundedRectangle(corner_radius=0.09, width=x_f1 - x_f0 - 0.14, height=0.38,
                                stroke_color=col, stroke_width=3, fill_color="#111827", fill_opacity=0.95)
        body.move_to([(x_f0 + x_f1) / 2, y, 0]).set_z_index(3)
        fil = Line([x_f0 + 0.10, y, 0], [x_f1 - 0.10, y, 0], color=CURRENT, stroke_width=3.2).set_z_index(4)
        fuse = VGroup(body, fil).set_z_index(3)
        return VGroup(c0, c1), fuse

    holder_a, fuse_a = _make_fuse(y_a, TASK_A)
    holder_b, fuse_b = _make_fuse(y_b, TASK_B)

    fuse_a_lab = T("fuse", size=24, color=TASK_A).next_to(fuse_a, DOWN, buff=0.14).set_z_index(5)
    fuse_b_lab = T("fuse", size=24, color=TASK_B).next_to(fuse_b, DOWN, buff=0.14).set_z_index(5)

    # Lamps
    def _make_lamp(y, col, lab_text):
        bulb = Circle(radius=0.44, stroke_color=col, stroke_width=3.8, fill_color=col, fill_opacity=0.65)
        bulb.move_to([x_lamp, y, 0]).set_z_index(3)
        glow = Circle(radius=0.64, stroke_color=col, stroke_width=0, fill_color=col, fill_opacity=0.22)
        glow.move_to([x_lamp, y, 0]).set_z_index(1)
        cross1 = Line(bulb.get_center() + np.array([-0.18, -0.18, 0]),
                      bulb.get_center() + np.array([0.18, 0.18, 0]), color=TEXT, stroke_width=3).set_z_index(4)
        cross2 = Line(bulb.get_center() + np.array([-0.18, 0.18, 0]),
                      bulb.get_center() + np.array([0.18, -0.18, 0]), color=TEXT, stroke_width=3).set_z_index(4)
        lab = T(lab_text, size=24, color=col, weight=BOLD).next_to(glow, UP, buff=0.14).set_z_index(5)
        lamp = VGroup(glow, bulb, cross1, cross2, lab)
        lamp.bulb = bulb
        lamp.glow = glow
        lamp.cross = VGroup(cross1, cross2)
        lamp.lab = lab
        return lamp

    lamp_a = _make_lamp(y_a, TASK_A, "Ability 1")
    lamp_b = _make_lamp(y_b, TASK_B, "Ability 2")

    # Electrically accurate current paths:
    # Shared supply from + terminal to split node (x_l, y_a)
    seg_sup = PathWalker([(x_bat, y_mid + 0.16), (x_bat, y_a), (x_l, y_a)])
    # Upper parallel branch A (teal): split node -> fuse A -> lamp A -> return node (x_r, y_b)
    seg_a = PathWalker([(x_l, y_a), (x_r, y_a), (x_r, y_b)])
    # Lower parallel branch B (orange): split node -> fuse B -> lamp B -> return node (x_r, y_b)
    seg_b = PathWalker([(x_l, y_a), (x_l, y_b), (x_r, y_b)])
    # Shared return from return node (x_r, y_b) back to battery - terminal
    seg_ret = PathWalker([(x_r, y_b), (x_r, y_bot), (x_bat, y_bot), (x_bat, y_mid - 0.16)])

    # Open gap mark (magenta, revealed when teal fuse slides out)
    gap_x = DashedLine([x_f0 + 0.08, y_a, 0], [x_f1 - 0.08, y_a, 0],
                       color=LESION, stroke_width=4, dash_length=0.1).set_z_index(3)
    gap_label = T("open gap", size=24, color=LESION, weight=BOLD).next_to(gap_x, DOWN, buff=0.18).set_z_index(5)

    g = VGroup(
        wires_shared, branch_a_wires, branch_b_wires, junctions,
        holder_a, holder_b, fuse_a, fuse_b,
        fuse_a_lab, fuse_b_lab, lamp_a, lamp_b, battery,
    )
    g.fuse_a = fuse_a
    g.fuse_b = fuse_b
    g.fuse_a_lab = fuse_a_lab
    g.lamp_a = lamp_a
    g.lamp_b = lamp_b
    g.gap_mark = gap_x
    g.gap_label = gap_label
    g.seg_a = seg_a
    g.seg_b = seg_b
    g.seg_sup = seg_sup
    g.seg_ret = seg_ret
    g.y_a = y_a
    g.y_b = y_b
    g.x_f0 = x_f0
    g.x_f1 = x_f1
    return g


# ================================================================== SCENES
class S00G7Hook(SpokenScene):
    """Hook: isolated schematic brain map + two generic ability indicators; NO level badge."""

    def construct(self):
        brain = schematic_brain(center=[-2.15, 0.20, 0], scale=1.22, lesion=None)
        patch = make_lesion_patch(1, scale=1.22, center=[-2.15, 0.20, 0])

        t_a = ValueTracker(REF_SCORE)
        t_b = ValueTracker(REF_SCORE)
        ind_a = vertical_ability_bar(t_a, x=2.65, y_bot=-1.45, height=3.45, width=0.88, color=TASK_A, label="Ability 1")
        ind_b = vertical_ability_bar(t_b, x=4.45, y_bot=-1.45, height=3.45, width=0.88, color=TASK_B, label="Ability 2")
        ind_head = T("Abilities", size=28, color=REF, weight=BOLD).move_to([3.55, 2.38, 0])
        stag = tag_schematic("schematic")

        # Show world immediately, no black frame
        self.add(brain, ind_head, ind_a, ind_b, stag)
        self.play(Create(brain.contour), run_time=0.55)

        self.at("injuries", lead=0.2)
        self.play(FadeIn(patch.outline, scale=0.85), Create(patch.hatch), run_time=0.85)

        self.at("change what a person", lead=0.15)
        self.play(t_a.animate.set_value(LOW_SCORE), run_time=1.3, rate_func=smooth)

        self.at("How can scientists", lead=0.2)
        q_text = fit_text("Which parts do these abilities depend on?", max_w=9.8, size=32, color=GOLD, weight=BOLD)
        q_text.move_to([-0.55, -2.75, 0])
        self.play(FadeIn(q_text, shift=UP * 0.12), run_time=0.6)

        self.at("which parts", lead=0.15)
        ring = patch.outline.copy().set_fill(opacity=0).set_stroke(color=GOLD, width=5.5)
        ring.layout_ok = True
        self.play(Create(ring), run_time=0.9)

        self.at("abilities depend on", lead=0.15)
        self.play(FadeOut(ring), run_time=0.6)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Lesion Studies and Patient Case Studies"


class S02G7Fuse(SpokenScene):
    """Grade 7: define lesion, transform into parallel battery-fuse-lamp analogy, return to brain."""

    def construct(self):
        badge = level_badge(0)
        stag = tag_schematic("schematic")

        brain = schematic_brain(center=[-2.15, -0.05, 0], scale=1.18, lesion=1)
        t_a = ValueTracker(LOW_SCORE)
        t_b = ValueTracker(REF_SCORE)
        ind_a = vertical_ability_bar(t_a, x=2.65, y_bot=-1.72, height=3.35, width=0.86, color=TASK_A, label="Ability 1")
        ind_b = vertical_ability_bar(t_b, x=4.45, y_bot=-1.72, height=3.35, width=0.86, color=TASK_B, label="Ability 2")
        ind_head = T("Abilities", size=28, color=REF, weight=BOLD).move_to([3.55, 2.02, 0])
        brain_group = VGroup(brain, ind_head, ind_a, ind_b)

        self.add(badge, brain_group, stag)

        # Beat 1: define lesion
        self.at("use damage", lead=0.2)
        dmg_trace = brain.lesion_patch.outline.copy().set_fill(opacity=0).set_stroke(color=LESION, width=6.0)
        dmg_trace.layout_ok = True
        self.play(Create(dmg_trace), run_time=1.1)

        self.at("A lesion is", lead=0.18)
        les_ring = brain.lesion_patch.outline.copy().set_fill(opacity=0).set_stroke(color=GOLD, width=5.2)
        les_ring.layout_ok = True
        les_lab = T("lesion", size=30, color=LESION, weight=BOLD)
        les_lab.move_to([-2.70, 2.26, 0])
        self.play(FadeOut(dmg_trace), Create(les_ring), FadeIn(les_lab, shift=UP * 0.1), run_time=0.9)

        # Beat 2: transform to fuse circuit analogy
        self.at("Think of removing", lead=0.25)
        ckt = _build_circuit(center=[0.35, -0.15, 0])
        phase_a = ValueTracker(0.0)
        phase_b = ValueTracker(0.0)
        speed_a = ValueTracker(1.65)
        speed_b = ValueTracker(1.65)
        op_a = ValueTracker(1.0)

        def _advance_a(mob, dt):
            mob.increment_value(speed_a.get_value() * dt)

        def _advance_b(mob, dt):
            mob.increment_value(speed_b.get_value() * dt)

        phase_a.add_updater(_advance_a)
        phase_b.add_updater(_advance_b)
        self.add(phase_a, phase_b, op_a)

        dots_a = VGroup()
        for k in range(5):
            off = k / 5.0
            d = always_redraw(lambda o=off: Dot(
                ckt.seg_a.point_at(((phase_a.get_value() * 0.42 + o) % 1.0) * ckt.seg_a.length),
                radius=0.09, color=CURRENT, fill_opacity=op_a.get_value(), stroke_width=0,
            ).set_z_index(2))
            dots_a.add(d)

        dots_b = VGroup()
        for k in range(6):
            off = k / 6.0
            d = always_redraw(lambda o=off: Dot(
                ckt.seg_b.point_at(((phase_b.get_value() * 0.42 + o) % 1.0) * ckt.seg_b.length),
                radius=0.09, color=CURRENT, stroke_width=0,
            ).set_z_index(2))
            dots_b.add(d)

        dots_sup = VGroup()
        for k in range(3):
            off = k / 3.0
            d = always_redraw(lambda o=off: Dot(
                ckt.seg_sup.point_at(((phase_b.get_value() * 0.48 + o) % 1.0) * ckt.seg_sup.length),
                radius=0.09, color=CURRENT, stroke_width=0,
            ).set_z_index(2))
            dots_sup.add(d)

        dots_ret = VGroup()
        for k in range(5):
            off = k / 5.0
            d = always_redraw(lambda o=off: Dot(
                ckt.seg_ret.point_at(((phase_b.get_value() * 0.36 + o) % 1.0) * ckt.seg_ret.length),
                radius=0.09, color=CURRENT, stroke_width=0,
            ).set_z_index(2))
            dots_ret.add(d)

        all_dots = VGroup(dots_sup, dots_a, dots_b, dots_ret)
        for m in all_dots.family_members_with_points():
            m.layout_ok = True

        self.play(
            FadeOut(brain_group), FadeOut(les_ring), FadeOut(les_lab),
            FadeIn(ckt),
            run_time=0.7,
        )
        self.add(all_dots)

        # Slide out teal fuse leaving magenta open gap; remove 'fuse' label before 'open gap' enters,
        # and fade+remove teal-branch dots so zero current dots remain on the dead branch.
        self.at("removing a fuse", lead=0.1)
        self.play(
            ckt.fuse_a.animate.shift(UP * 0.92),
            FadeOut(ckt.fuse_a_lab, run_time=0.25),
            Create(ckt.gap_mark),
            op_a.animate.set_value(0.0),
            run_time=0.75,
        )
        ckt.remove(ckt.fuse_a_lab)
        self.remove(ckt.fuse_a_lab)
        for d in dots_a:
            d.clear_updaters()
        all_dots.remove(dots_a)
        self.remove(dots_a)
        phase_a.clear_updaters()
        self.play(FadeIn(ckt.gap_label), run_time=0.35)

        # Dim teal lamp when narrator says "lights depending on that link go out"
        self.at("The lights", lead=0.15)
        self.play(
            ckt.lamp_a.bulb.animate.set_fill(color="#1E293B", opacity=0.85).set_stroke(color=TISSUE),
            ckt.lamp_a.glow.animate.set_fill(opacity=0.0),
            ckt.lamp_a.cross.animate.set_stroke(color=TISSUE, opacity=0.45),
            run_time=0.75,
        )

        # Return to original brain map as sentence ends
        self.at("go out", lead=0.05)
        phase_a.clear_updaters()
        phase_b.clear_updaters()
        self.play(
            FadeOut(ckt), FadeOut(all_dots), FadeOut(ckt.gap_mark), FadeOut(ckt.gap_label),
            FadeIn(brain_group),
            run_time=0.75,
        )
        self.finish()


class S03HsDamage(SpokenScene):
    """High school: Hex hops from Grade 7 to High school on 'in patient studies'."""

    def construct(self):
        badge = level_badge(0)
        stag = tag_schematic("schematic")

        brain = schematic_brain(center=[-2.15, -0.05, 0], scale=1.18, lesion=1)
        t_a = ValueTracker(LOW_SCORE)
        t_b = ValueTracker(REF_SCORE)
        ind_a = vertical_ability_bar(t_a, x=2.65, y_bot=-1.72, height=3.35, width=0.86, color=TASK_A, label="Ability 1")
        ind_b = vertical_ability_bar(t_b, x=4.45, y_bot=-1.72, height=3.35, width=0.86, color=TASK_B, label="Ability 2")
        ind_head = T("Abilities", size=28, color=REF, weight=BOLD).move_to([3.55, 2.02, 0])

        self.add(badge, brain, ind_head, ind_a, ind_b, stag)

        # Hop immediately on "in patient studies"
        self.at("in patient studies", lead=0.15)
        badge_hop(self, badge, 1, run_time=0.6)

        # Trace boundary of existing irregular magenta lesion
        self.at("map damage", lead=0.2)
        trace = brain.lesion_patch.outline.copy().set_fill(opacity=0).set_stroke(color=GOLD, width=5.6)
        trace.layout_ok = True
        map_lab = T("stroke or surgery", size=26, color=LESION, weight=BOLD).move_to([-2.15, -2.35, 0])
        self.play(Create(trace), FadeIn(map_lab, shift=UP * 0.1), run_time=1.8)
        self.at("which regions", lead=0.2)
        self.play(Uncreate(trace), run_time=1.0)

        # Swap to "Planned lesion" map
        self.at("In animal studies", lead=0.2)
        plan_head = T("Planned lesion", size=30, color=GOLD, weight=BOLD).move_to([-2.15, 2.15, 0])
        plan_brain = schematic_brain(center=[-2.15, -0.05, 0], scale=1.18, lesion=None)
        plan_patch = make_lesion_patch(1, scale=1.18, center=[-2.15, -0.05, 0])
        plan_outline = DashedVMobject(plan_patch.outline.copy().set_fill(opacity=0).set_stroke(color=LESION, width=4.0), num_dashes=26)
        plan_outline.layout_ok = True

        q_a = T("?", size=58, color=GOLD, weight=BOLD).move_to(ind_a.track)
        q_b = T("?", size=58, color=GOLD, weight=BOLD).move_to(ind_b.track)
        self.play(
            FadeOut(brain), FadeOut(trace), FadeOut(map_lab),
            FadeIn(plan_brain), FadeIn(plan_head),
            t_a.animate.set_value(0.02),
            t_b.animate.set_value(0.02),
            FadeIn(q_a), FadeIn(q_b),
            run_time=0.75,
        )

        # Outline selected patch first, then fill with magenta hatching
        self.at("deliberately damage", lead=0.15)
        self.play(Create(plan_outline), run_time=0.8)
        self.play(FadeIn(plan_patch.outline), Create(plan_patch.hatch), run_time=0.85)

        # Return to original patient map and indicators
        self.at("to test its role", lead=0.1)
        self.play(
            FadeOut(plan_brain), FadeOut(plan_head), FadeOut(plan_outline), FadeOut(plan_patch),
            FadeOut(q_a), FadeOut(q_b),
            FadeIn(brain),
            t_a.animate.set_value(LOW_SCORE),
            t_b.animate.set_value(REF_SCORE),
            run_time=0.75,
        )
        self.finish()


class S04HsMeasure(SpokenScene):
    """High school: turn ability indicators into horizontal score tracks with usual-score marks."""

    def construct(self):
        badge = level_badge(1)
        stag = tag_schematic("schematic")

        brain = schematic_brain(center=[-3.05, -0.15, 0], scale=1.06, lesion=1)
        self.add(badge, brain, stag)

        t_a = ValueTracker(LOW_SCORE)
        t_b = ValueTracker(REF_SCORE)
        left_x = 1.65
        width = 4.35
        track_a = horiz_score_track(t_a, left_x, y=0.75, width=width, height=0.62,
                                    color=TASK_A, label="task score", label_pos="above", show_ref=False)
        track_b = horiz_score_track(t_b, left_x, y=-0.95, width=width, height=0.62,
                                    color=TASK_B, label="task score", label_pos="above", show_ref=False)

        self.play(FadeIn(track_a), FadeIn(track_b), run_time=0.65)

        # Grow top bar along track with arrow labeled "better" pointing right
        self.at("Higher scores", lead=0.2)
        better_arrow = Arrow([left_x + 0.1, 1.90, 0], [left_x + width - 0.1, 1.90, 0],
                             color=REF, stroke_width=3.6, buff=0)
        better_lab = T("better", size=24, color=REF, weight=BOLD).next_to(better_arrow, UP, buff=0.10)
        self.play(
            GrowArrow(better_arrow), FadeIn(better_lab),
            t_a.animate.set_value(0.92),
            run_time=1.35,
            rate_func=smooth,
        )

        # Reveal usual score (undamaged) reference mark on each track
        self.at("Scores from undamaged", lead=0.2)
        ref_lab = T("usual score\n(undamaged)", size=24, color=REF, line_spacing=0.9)
        ref_lab.move_to([track_a.ref_x - 0.15, 1.72, 0])
        self.play(
            FadeOut(better_arrow), FadeOut(better_lab),
            Create(track_a.ref_tick), Create(track_b.ref_tick),
            FadeIn(ref_lab, shift=DOWN * 0.1),
            run_time=0.9,
        )

        # Emphasize teal stopping well below mark, orange near mark
        self.at("show which abilities", lead=0.2)
        self.play(t_a.animate.set_value(LOW_SCORE), run_time=1.0, rate_func=smooth)
        gap_line = Line([left_x + 0.07 + (width - 0.14) * LOW_SCORE, 0.75, 0],
                        [track_a.ref_x, 0.75, 0], color=LESION, stroke_width=4.5)
        gap_line.layout_ok = True
        self.play(Create(gap_line), run_time=0.55)
        self.play(t_b.animate.set_value(NEAR_NORMAL), run_time=0.65)
        self.finish()


class S05HsUses(SpokenScene):
    """High school: three small labeled objects pop in one per job, then fade together."""

    def construct(self):
        badge = level_badge(1)
        stag = tag_schematic("schematic")

        brain = schematic_brain(center=[-3.25, -0.05, 0], scale=0.96, lesion=1)
        t_a = ValueTracker(LOW_SCORE)
        t_b = ValueTracker(NEAR_NORMAL)
        tr_a = horiz_score_track(t_a, 1.35, y=2.05, width=3.45, height=0.40,
                                 color=TASK_A, label="Ability 1", label_pos="left", show_ref=True)
        tr_b = horiz_score_track(t_b, 1.35, y=1.35, width=3.45, height=0.40,
                                 color=TASK_B, label="Ability 2", label_pos="left", show_ref=True)

        self.add(badge, brain, tr_a, tr_b, stag)

        # Object 1: pathway map with magenta gap — neurologist
        p_l = Line([-0.68, 0, 0], [-0.18, 0, 0], color=REF, stroke_width=5)
        p_gap = DashedLine([-0.18, 0, 0], [0.18, 0, 0], color=LESION, stroke_width=5, dash_length=0.09)
        p_r = Line([0.18, 0, 0], [0.68, 0, 0], color=REF, stroke_width=5)
        n1 = Dot([-0.68, 0, 0], radius=0.10, color=REF)
        n2 = Dot([0.68, 0, 0], radius=0.10, color=REF)
        icon1 = VGroup(p_l, p_gap, p_r, n1, n2).move_to([0.90, -0.78, 0])
        lab1 = T("neurologist", size=24, color=TEXT, weight=BOLD).move_to([0.90, -1.78, 0])
        obj1 = VGroup(icon1, lab1)

        # Object 2: test sheet with short teal score bar — neuropsychologist
        sheet = RoundedRectangle(corner_radius=0.08, width=1.06, height=1.12,
                                 stroke_color=REF, stroke_width=2.6, fill_color="#111827", fill_opacity=0.9)
        b_top = Line([-0.36, 0.26, 0], [0.02, 0.26, 0], color=TASK_A, stroke_width=8)
        b_mid = Line([-0.36, 0.00, 0], [0.34, 0.00, 0], color=TASK_B, stroke_width=8)
        b_bot = Line([-0.36, -0.26, 0], [0.20, -0.26, 0], color=REF, stroke_width=5)
        icon2 = VGroup(sheet, b_top, b_mid, b_bot).move_to([3.25, -0.78, 0])
        lab2 = T("neuro-\npsychologist", size=24, color=TEXT, weight=BOLD, line_spacing=0.9).move_to([3.25, -1.92, 0])
        obj2 = VGroup(icon2, lab2)

        # Object 3: small schematic tissue map with magenta patch — neuroscientist
        mini_brain = schematic_brain(center=[5.55, -0.78, 0], scale=0.35, lesion=1, show_sulci=False)
        lab3 = T("neuroscientist", size=24, color=TEXT, weight=BOLD).move_to([5.55, -1.78, 0])
        obj3 = VGroup(mini_brain, lab3)

        self.at("Neurologists", lead=0.18)
        self.play(FadeIn(obj1, scale=0.88), run_time=0.6)

        self.at("neuropsychologists", lead=0.18)
        self.play(FadeIn(obj2, scale=0.88), run_time=0.6)

        self.at("neuroscientists", lead=0.18)
        self.play(FadeIn(obj3, scale=0.88), run_time=0.6)

        self.at("brain regions", lead=0.05)
        self.play(FadeOut(obj1), FadeOut(obj2), FadeOut(obj3), run_time=0.55)
        self.finish()


class S06ColScores(SpokenScene):
    """College: Hex hops High school -> College; compact First case panel on left."""

    def construct(self):
        badge = level_badge(1)
        stag = tag_schematic("schematic")

        # Start from previous world (patient brain + score tracks)
        brain = schematic_brain(center=[-3.25, -0.05, 0], scale=0.96, lesion=1)
        t_a = ValueTracker(LOW_SCORE)
        t_b = ValueTracker(NEAR_NORMAL)
        tr_a = horiz_score_track(t_a, 1.35, y=1.05, width=3.65, height=0.48,
                                 color=TASK_A, label="Ability 1", label_pos="left", show_ref=True)
        tr_b = horiz_score_track(t_b, 1.35, y=-0.45, width=3.65, height=0.48,
                                 color=TASK_B, label="Ability 2", label_pos="left", show_ref=True)
        self.add(badge, brain, tr_a, tr_b, stag)

        # Hop immediately on "call those same"
        self.at("call those same", lead=0.15)
        badge_hop(self, badge, 2, run_time=0.6)

        # Swap labels to Task A and Task B
        self.at("Task A", lead=0.18)
        la_new = T("Task A", size=24, color=TASK_A, weight=BOLD).next_to(tr_a.track, LEFT, buff=0.22)
        lb_new = T("Task B", size=24, color=TASK_B, weight=BOLD).next_to(tr_b.track, LEFT, buff=0.22)
        self.play(swap(tr_a.label, la_new, run_time=0.5), swap(tr_b.label, lb_new, run_time=0.5))

        # Compact into First case panel on left
        self.at("Our first case", lead=0.2)
        panel1 = make_case_panel(-3.25, "First case", lesion_which=1,
                                 val_a=0.05, val_b=0.05, show_bars=True, show_q=False)
        self.play(
            FadeOut(brain), FadeOut(tr_a), FadeOut(tr_b), FadeOut(la_new), FadeOut(lb_new),
            FadeIn(panel1.frame), FadeIn(panel1.head), FadeIn(panel1.brain),
            FadeIn(panel1.ta), FadeIn(panel1.tb),
            run_time=0.85,
        )

        # Animate bars to low A and near-normal B
        self.at("low on A", lead=0.15)
        bar_a_final = bar_for_value(panel1.ta, LOW_SCORE)
        self.play(Transform(panel1.ta.bar, bar_a_final), run_time=0.9, rate_func=smooth)

        self.at("near normal on B", lead=0.15)
        bar_b_final = bar_for_value(panel1.tb, NEAR_NORMAL)
        self.play(Transform(panel1.tb.bar, bar_b_final), run_time=0.9, rate_func=smooth)
        self.finish()


class S07ColPredict(SpokenScene):
    """College: second case panel slides in with empty '?' tracks and question above."""

    def construct(self):
        badge = level_badge(2)
        stag = tag_schematic("schematic")
        panel1 = make_case_panel(-3.25, "First case", lesion_which=1,
                                 val_a=LOW_SCORE, val_b=NEAR_NORMAL, show_bars=True, show_q=False)
        self.add(badge, panel1, stag)

        self.at("A second person", lead=0.2)
        panel2 = make_case_panel(3.25, "Second case", lesion_which=2,
                                 val_a=0.05, val_b=0.05, show_bars=False, show_q=True)
        panel2_start = panel2.copy().shift(RIGHT * 2.5)
        self.play(FadeIn(panel2, shift=LEFT * 1.6), run_time=0.95, rate_func=smooth)

        self.at("what opposite pattern", lead=0.2)
        q_head = T("What opposite pattern might you see?", size=30, color=GOLD, weight=BOLD)
        q_head.move_to([1.35, 2.35, 0])
        self.play(FadeIn(q_head, shift=UP * 0.1), run_time=0.6)
        self.finish()


class S08Pause(PredictPause):
    """Silent 4.5 s pause holding both case panels and the question."""
    QUESTION = ""
    OPTIONS = ()
    RING_AT = (5.95, -2.95, 0)
    SECONDS = 4.5

    def backdrop(self):
        panel1 = make_case_panel(-3.25, "First case", lesion_which=1,
                                 val_a=LOW_SCORE, val_b=NEAR_NORMAL, show_bars=True, show_q=False)
        panel2 = make_case_panel(3.25, "Second case", lesion_which=2,
                                 val_a=0.05, val_b=0.05, show_bars=False, show_q=True)
        q_head = T("What opposite pattern might you see?", size=30, color=GOLD, weight=BOLD)
        q_head.move_to([1.35, 2.35, 0])
        return VGroup(panel1, panel2, q_head)

    def construct(self):
        self.add(self.backdrop())
        ring, run = countdown(self.SECONDS, center=self.RING_AT)
        self.add(ring)
        self.play(run)
        self.finish()


class S09ColAnswer(SpokenScene):
    """College: reveal second case bars, highlight reversal, name double dissociation."""

    def construct(self):
        badge = level_badge(2)
        stag = tag_schematic("schematic")
        panel1 = make_case_panel(-3.25, "First case", lesion_which=1,
                                 val_a=LOW_SCORE, val_b=NEAR_NORMAL, show_bars=True, show_q=False)
        panel2 = make_case_panel(3.25, "Second case", lesion_which=2,
                                 val_a=0.05, val_b=0.05, show_bars=False, show_q=True)
        q_head = T("What opposite pattern might you see?", size=30, color=GOLD, weight=BOLD)
        q_head.move_to([1.35, 2.35, 0])
        self.add(badge, panel1, panel2, q_head, stag)

        # Fill second panel A -> near normal
        self.at("near normal on A", lead=0.15)
        bar2a = bar_for_value(panel2.ta, NEAR_NORMAL)
        self.play(FadeOut(panel2.ta.q_mark), FadeIn(bar2a), run_time=0.85)

        # Fill second panel B -> low
        self.at("low on B", lead=0.15)
        bar2b = bar_for_value(panel2.tb, LOW_SCORE)
        self.play(FadeOut(panel2.tb.q_mark), FadeIn(bar2b), run_time=0.85)

        # Highlight comparable tracks briefly before reversal
        self.at("comparable tests", lead=0.2)
        low_r1 = SurroundingRectangle(panel1.ta.track, color=LESION, stroke_width=4.0, buff=0.07, corner_radius=0.12)
        low_r2 = SurroundingRectangle(panel2.tb.track, color=LESION, stroke_width=4.0, buff=0.07, corner_radius=0.12)
        low_r1.layout_ok = True
        low_r2.layout_ok = True
        self.play(Create(low_r1), Create(low_r2), run_time=1.1)

        # Then outline the two spared scores
        self.at("being harder", lead=0.15)
        sp_r1 = SurroundingRectangle(panel1.tb.track, color=REF, stroke_width=4.0, buff=0.07, corner_radius=0.12)
        sp_r2 = SurroundingRectangle(panel2.ta.track, color=REF, stroke_width=4.0, buff=0.07, corner_radius=0.12)
        sp_r1.layout_ok = True
        sp_r2.layout_ok = True
        self.play(FadeOut(low_r1), FadeOut(low_r2), Create(sp_r1), Create(sp_r2), run_time=1.1)

        # Swap question to "Double dissociation" ONLY when spoken
        self.at("double dissociation", lead=0.15)
        dd_head = T("Double dissociation", size=34, color=GOLD, weight=BOLD).move_to([1.35, 2.35, 0])
        self.play(swap(q_head, dd_head, run_time=0.75), FadeOut(sp_r1), FadeOut(sp_r2))

        # Highlight both distinct lesion patches
        self.at("partly different", lead=0.15)
        l1_ring = panel1.brain.lesion_patch.outline.copy().set_fill(opacity=0).set_stroke(color=GOLD, width=4.5)
        l2_ring = panel2.brain.lesion_patch.outline.copy().set_fill(opacity=0).set_stroke(color=GOLD, width=4.5)
        l1_ring.layout_ok = True
        l2_ring.layout_ok = True
        self.play(Create(l1_ring), Create(l2_ring), run_time=1.2)
        self.finish()


class S10GradExtent(SpokenScene):
    """Graduate: Hex hops College -> Graduate; wider damage, cut passing fiber, schematic scan."""

    def construct(self):
        badge = level_badge(2)
        stag = tag_schematic("schematic")

        brain = schematic_brain(center=[-2.15, -0.15, 0], scale=1.22, lesion=1, show_adjacent=True)
        self.add(badge, brain, stag)

        # Hop immediately on "how certain is"
        self.at("how certain is", lead=0.15)
        badge_hop(self, badge, 3, run_time=0.6)

        # Possible wider damage dashed magenta outline
        self.at("several nearby regions", lead=0.2)
        wider_pts = np.array([
            [-4.10, 0.25, 0], [-3.75, 1.35, 0], [-2.55, 1.65, 0],
            [-1.30, 1.25, 0], [-1.05, 0.05, 0], [-1.68, -0.82, 0],
            [-3.18, -0.78, 0], [-3.95, -0.35, 0],
        ])
        wider_poly = Polygon(*wider_pts, stroke_width=0, fill_opacity=0)
        wider_dash = DashedVMobject(
            Polygon(*wider_pts, color=LESION, stroke_width=3.8, fill_opacity=0),
            num_dashes=34,
        )
        wider_dash.layout_ok = True
        wider_lab = T("Possible wider damage", size=24, color=LESION, weight=BOLD).move_to([-2.05, -2.55, 0])
        self.play(Create(wider_dash), FadeIn(wider_lab, shift=UP * 0.1), run_time=0.9)

        # Fiber passing through lesion: cut only where it crosses the lesion
        self.at("fibers just passing", lead=0.2)
        f_y = 0.35
        fib_in = Line([-4.35, f_y, 0], [-3.25, f_y, 0], color=REF, stroke_width=5)
        fib_out = Line([-2.05, f_y, 0], [0.05, f_y, 0], color=REF, stroke_width=5)
        fib_lab = T("passing\nfiber", size=24, color=REF, line_spacing=0.9).move_to([1.22, f_y, 0])
        self.play(Create(fib_in), Create(fib_out), FadeIn(fib_lab), run_time=0.65)

        # Live pulses: incoming reach gap and fade; downstream finish and disappear
        pt_t = ValueTracker(0.0)
        pt_t.add_updater(lambda m, dt: m.increment_value(dt))
        self.add(pt_t)

        in_walk = PathWalker([(-4.35, f_y), (-3.25, f_y)])
        out_walk = PathWalker([(-2.05, f_y), (0.05, f_y)])

        def _in_pulse(off):
            def mk():
                u = (pt_t.get_value() * 0.72 + off) % 1.0
                pos = in_walk.point_at(u * in_walk.length)
                op = 1.0 if u < 0.78 else max(0.0, (1.0 - u) / 0.22)
                return Dot(pos, radius=0.095, color=TEXT, fill_opacity=op)
            return always_redraw(mk)

        def _out_pulse(off):
            def mk():
                u = pt_t.get_value() * 0.60 + off
                if u > 1.0:
                    return Dot(out_walk.point_at(out_walk.length), radius=0.001, fill_opacity=0)
                pos = out_walk.point_at(u * out_walk.length)
                op = 1.0 if u < 0.85 else max(0.0, (1.0 - u) / 0.15)
                return Dot(pos, radius=0.095, color=TEXT, fill_opacity=op)
            return always_redraw(mk)

        pulses_in = VGroup(_in_pulse(0.0), _in_pulse(0.5))
        pulses_out = VGroup(_out_pulse(0.15), _out_pulse(0.55))
        for m in (*pulses_in, *pulses_out):
            m.layout_ok = True
        self.add(pulses_in, pulses_out)

        # Schematic scan inset on the right
        self.at("Brain scans", lead=0.2)
        scan_frame = RoundedRectangle(corner_radius=0.16, width=3.75, height=3.05,
                                      stroke_color=REF, stroke_width=2.6, fill_color="#0B1220", fill_opacity=0.95)
        scan_frame.move_to([3.85, 0.05, 0])
        scan_head = T("Brain scan (schematic)", size=22, color=REF, weight=BOLD).next_to(scan_frame, UP, buff=0.16)
        scan_brain = schematic_brain(center=[3.85, -0.02, 0], scale=0.68, lesion=1, show_sulci=False)
        scan_trace = scan_brain.lesion_patch.outline.copy().set_fill(opacity=0).set_stroke(color=GOLD, width=3.8)
        scan_trace.layout_ok = True
        self.play(
            FadeIn(scan_frame), FadeIn(scan_head), FadeIn(scan_brain),
            Create(scan_trace),
            run_time=0.9,
        )

        # End by removing dashed wider-damage outline
        self.at("injured too", lead=0.1)
        pt_t.clear_updaters()
        self.play(FadeOut(wider_dash), FadeOut(wider_lab), run_time=0.65)
        self.finish()


class S11GradControl(SpokenScene):
    """Graduate: Lesion group vs Control group (3 mini brain maps each), shared 'Same procedure'."""

    def _group_panel(self, cx, title, has_lesion, val_a, val_b):
        top, bottom, width = 1.48, -2.85, 5.55
        frame = RoundedRectangle(corner_radius=0.20, width=width, height=top - bottom,
                                 stroke_color=REF, stroke_width=2.5, fill_color="#0F172A", fill_opacity=0.55)
        frame.move_to([cx, (top + bottom) / 2, 0])
        head = T(title, size=28, color=TEXT, weight=BOLD).move_to([cx, top - 0.36, 0])

        minis = VGroup(*[
            schematic_brain(center=[cx + dx, 0.12, 0], scale=0.33, lesion=(1 if has_lesion else None), show_sulci=False)
            for dx in (-1.62, 0.0, 1.62)
        ])

        track_w = 3.15
        left_x = cx - track_w / 2 + 0.62
        ta = static_horiz_track(val_a, left_x, bottom + 1.22, width=track_w, height=0.44,
                                color=TASK_A, label="Task A", show_bar=True, show_q=False)
        tb = static_horiz_track(val_b, left_x, bottom + 0.50, width=track_w, height=0.44,
                                color=TASK_B, label="Task B", show_bar=True, show_q=False)
        g = VGroup(frame, head, minis, ta, tb)
        g.frame = frame
        g.head = head
        g.minis = minis
        g.ta = ta
        g.tb = tb
        return g

    def construct(self):
        badge = level_badge(3)
        stag = tag_schematic("schematic")

        les_p = self._group_panel(-3.20, "Lesion group", True, LOW_SCORE, NEAR_NORMAL)
        ctl_p = self._group_panel(3.20, "Control group", False, 0.06, 0.06)
        same_lab = T("Same procedure", size=26, color=REF, weight=BOLD).move_to([0.0, 2.32, 0])
        same_line = Line([-2.80, 1.94, 0], [2.80, 1.94, 0], color=REF, stroke_width=2.6)
        same_line.layout_ok = True

        self.add(badge, les_p, stag)

        # Bring in control group cleanly on cue
        self.at("control group", lead=0.2)
        self.play(
            FadeIn(ctl_p.frame), FadeIn(ctl_p.head),
            LaggedStart(*[FadeIn(m, scale=0.88) for m in ctl_p.minis], lag_ratio=0.18),
            FadeIn(ctl_p.ta), FadeIn(ctl_p.tb),
            run_time=1.4,
        )

        # Shared "Same procedure" span
        self.at("same operation", lead=0.2)
        self.play(Create(same_line), FadeIn(same_lab, shift=UP * 0.1), run_time=0.85)

        # Control scores should stay near normal
        self.at("should stay near normal", lead=0.2)
        self.play(
            Transform(ctl_p.ta.bar, bar_for_value(ctl_p.ta, NEAR_NORMAL)),
            Transform(ctl_p.tb.bar, bar_for_value(ctl_p.tb, NEAR_NORMAL)),
            run_time=1.2,
            rate_func=smooth,
        )

        # If their performance also declines: morph control Task A bar down with dashed outline
        self.at("if their performance", lead=0.2)
        target_bar = bar_for_value(ctl_p.ta, 0.26)
        dash_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.09, width=ctl_p.ta.track_w + 0.12, height=ctl_p.ta.track_h + 0.12,
                             color=REF, stroke_width=3.2),
            num_dashes=22,
        ).move_to(ctl_p.ta.track)
        dash_box.layout_ok = True
        poss_lab = T("Possible result", size=22, color=REF, weight=BOLD).next_to(dash_box, UP, buff=0.16)
        self.play(
            Transform(ctl_p.ta.bar, target_bar),
            Create(dash_box),
            FadeIn(poss_lab),
            run_time=1.35,
            rate_func=smooth,
        )

        # Question mark appears on "Same procedure"
        self.at("operation itself", lead=0.15)
        q_proc = T("?", size=38, color=GOLD, weight=BOLD).next_to(same_lab, RIGHT, buff=0.18)
        self.play(FadeIn(q_proc, scale=1.2), run_time=0.7)
        self.finish()


class S12GradInference(SpokenScene):
    """Graduate: replay before damage, break pathway, lower Task A, then 'later' detour + partial recovery."""

    def construct(self):
        badge = level_badge(3)
        stag = tag_schematic("schematic")
        beat_tag = T("Possible explanation", size=28, color=GOLD, weight=BOLD).move_to([1.25, 2.38, 0])

        # Pathway nodes (left -> middle future lesion -> distant intact region -> Task A track)
        n_up = np.array([-4.95, 0.35, 0])
        n_mid = np.array([-2.15, 0.35, 0])
        n_dist = np.array([0.85, 0.35, 0])
        n_score = np.array([3.30, 0.35, 0])

        node_up = Circle(radius=0.38, color=TISSUE, stroke_width=3.2, fill_color=TISSUE_FILL, fill_opacity=0.95).move_to(n_up)
        node_dist = Circle(radius=0.46, color=TISSUE, stroke_width=3.2, fill_color=TISSUE_FILL, fill_opacity=0.95).move_to(n_dist)
        dist_lab = T("distant\nregion", size=22, color=REF, line_spacing=0.9).next_to(node_dist, DOWN, buff=0.18)
        up_lab = T("upstream", size=22, color=REF).next_to(node_up, DOWN, buff=0.18)

        line_1 = Line(n_up + RIGHT * 0.38, n_mid + LEFT * 0.55, color=REF, stroke_width=4.5)
        line_mid = Line(n_mid + LEFT * 0.55, n_mid + RIGHT * 0.55, color=REF, stroke_width=4.5)
        line_2 = Line(n_mid + RIGHT * 0.55, n_dist + LEFT * 0.46, color=REF, stroke_width=4.5)
        line_3 = Arrow(n_dist + RIGHT * 0.46, [1.85, 0.35, 0], color=TASK_A, stroke_width=4.0, buff=0.05)

        t_a = ValueTracker(NEAR_NORMAL)
        t_b = ValueTracker(NEAR_NORMAL)
        tr_a = horiz_score_track(t_a, 2.05, y=0.35, width=3.65, height=0.50,
                                 color=TASK_A, label="Task A", label_pos="above", show_ref=True)
        tr_b = horiz_score_track(t_b, 2.05, y=-1.15, width=3.65, height=0.50,
                                 color=TASK_B, label="Task B", label_pos="above", show_ref=True)

        # Future lesion dashed circle
        fut_site = DashedVMobject(Circle(radius=0.55, color=REF, stroke_width=2.6), num_dashes=16).move_to(n_mid)
        fut_site.layout_ok = True

        # Live signal pulse clocks
        clk = ValueTracker(0.0)
        clk.add_updater(lambda m, dt: m.increment_value(dt))
        self.add(clk)

        is_cut = ValueTracker(0.0)   # 0 = intact, 1 = broken
        cut_time = [None]
        detour_on = ValueTracker(0.0)

        w_full = PathWalker([n_up + RIGHT * 0.38, n_dist + LEFT * 0.46])
        w_in = PathWalker([n_up + RIGHT * 0.38, n_mid + LEFT * 0.55])
        w_out = PathWalker([n_mid + RIGHT * 0.55, n_dist + LEFT * 0.46])
        w_detour = PathWalker([
            n_up + UP * 0.36,
            np.array([-3.6, 1.55, 0]),
            np.array([-2.15, 1.72, 0]),
            np.array([-0.7, 1.55, 0]),
            n_dist + UP * 0.42,
        ])

        def _make_pulse(off):
            def mk():
                if is_cut.get_value() < 0.5:
                    u = (clk.get_value() * 0.42 + off) % 1.0
                    pos = w_full.point_at(u * w_full.length)
                    return Dot(pos, radius=0.10, color=TEXT)
                else:
                    u = (clk.get_value() * 0.55 + off) % 1.0
                    pos = w_in.point_at(u * w_in.length)
                    op = 1.0 if u < 0.72 else max(0.0, (1.0 - u) / 0.28)
                    return Dot(pos, radius=0.10, color=TEXT, fill_opacity=op)
            return always_redraw(mk)

        def _make_detour_pulse(off):
            def mk():
                if detour_on.get_value() < 0.5:
                    return Dot(w_detour.point_at(0), radius=0.001, fill_opacity=0)
                u = (clk.get_value() * 0.34 + off) % 1.0
                pos = w_detour.point_at(u * w_detour.length)
                return Dot(pos, radius=0.095, color=TASK_A, fill_opacity=0.95)
            return always_redraw(mk)

        pulses = VGroup(_make_pulse(0.0), _make_pulse(0.33), _make_pulse(0.66))
        d_pulses = VGroup(_make_detour_pulse(0.0), _make_detour_pulse(0.5))
        for m in (*pulses, *d_pulses):
            m.layout_ok = True

        self.add(badge, beat_tag, node_up, node_dist, up_lab, dist_lab,
                 line_1, line_mid, line_2, line_3, fut_site, tr_a, tr_b, pulses, d_pulses, stag)

        # Lesion patch covers middle location and breaks pathway
        self.at("interrupt signals", lead=0.2)
        lesion_patch = make_lesion_patch(1, scale=0.62, center=n_mid + RIGHT * 0.16 + DOWN * 0.18)
        self.play(
            FadeOut(fut_site), FadeOut(line_mid),
            FadeIn(lesion_patch.outline), Create(lesion_patch.hatch),
            run_time=0.8,
        )
        is_cut.set_value(1.0)
        cut_time[0] = self.elapsed()

        # After interruption, lower teal Task A score
        self.at("poorer performance", lead=0.1)
        self.play(t_a.animate.set_value(LOW_SCORE), run_time=1.0, rate_func=smooth)

        # Highlight lesion as "needed link" (never naming any region as home of ability)
        self.at("a needed link", lead=0.15)
        link_lab = T("needed link", size=26, color=LESION, weight=BOLD).move_to([n_mid[0], -0.82, 0])
        link_ring = lesion_patch.outline.copy().set_fill(opacity=0).set_stroke(color=GOLD, width=4.6)
        link_ring.layout_ok = True
        self.play(Create(link_ring), FadeIn(link_lab, shift=UP * 0.1), run_time=0.7)

        # Later beat: thin dashed detour + partial Task A recovery (not all the way)
        self.at("With time", lead=0.2)
        later_tag = T("later", size=28, color=GOLD, weight=BOLD).move_to([1.25, 2.38, 0])
        detour_pts = [n_up + UP * 0.36, np.array([-3.6, 1.55, 0]), np.array([-2.15, 1.72, 0]),
                      np.array([-0.7, 1.55, 0]), n_dist + UP * 0.42]
        detour_curve = VMobject().set_points_smoothly(detour_pts)
        detour_dash = DashedVMobject(detour_curve.set_stroke(color=REF, width=3.2), num_dashes=26)
        detour_dash.layout_ok = True
        detour_lab = T("neighboring region detour", size=22, color=REF).move_to([-2.15, 2.04, 0])
        self.play(
            swap(beat_tag, later_tag, run_time=0.55),
            FadeOut(link_ring),
            Create(detour_dash),
            FadeIn(detour_lab),
        )
        detour_on.set_value(1.0)
        self.play(t_a.animate.set_value(0.58), run_time=1.8, rate_func=smooth)
        self.finish()


class S13GradDiscoveries(SpokenScene):
    """Graduate: patient brain map stays (magenta ONLY on tissue); three neutral-gray objects pop in."""

    def construct(self):
        badge = level_badge(3)
        stag = tag_schematic("schematic")
        brain = schematic_brain(center=[-3.35, -0.05, 0], scale=0.98, lesion=1)
        self.add(badge, brain, stag)

        # Object 1: pair of test sheets ("memory systems")
        sh_b = RoundedRectangle(corner_radius=0.08, width=0.92, height=1.10,
                                stroke_color=REF, stroke_width=2.4, fill_color="#111827", fill_opacity=0.92).shift(LEFT * 0.22 + UP * 0.14)
        sh_f = RoundedRectangle(corner_radius=0.08, width=0.92, height=1.10,
                                stroke_color=REF, stroke_width=2.4, fill_color="#1E293B", fill_opacity=0.96).shift(RIGHT * 0.22 + DOWN * 0.10)
        sh_lines = VGroup(*[Line([-0.08, y, 0], [0.52, y, 0], color=REF, stroke_width=2.6) for y in (0.18, -0.04, -0.26)])
        obj1 = VGroup(VGroup(sh_b, sh_f, sh_lines), T("memory systems", size=24, color=TEXT, weight=BOLD)).arrange(DOWN, buff=0.22)
        obj1.move_to([0.75, 0.05, 0])

        # Object 2: unnumbered clock face ("daily timing") with moving hands
        clk_face = Circle(radius=0.58, stroke_color=REF, stroke_width=3.2, fill_color="#111827", fill_opacity=0.92)
        ticks = VGroup(*[
            Line(0.45 * np.array([np.cos(a), np.sin(a), 0]), 0.56 * np.array([np.cos(a), np.sin(a), 0]),
                 color=REF, stroke_width=2.4)
            for a in np.linspace(0, TAU, 12, endpoint=False)
        ])
        hand_t = ValueTracker(0.0)
        hand_t.add_updater(lambda m, dt: m.increment_value(dt))
        self.add(hand_t)
        h_min = always_redraw(lambda: Line(
            clk_face.get_center(),
            clk_face.get_center() + 0.40 * np.array([np.cos(PI / 2 - hand_t.get_value() * 1.4),
                                                     np.sin(PI / 2 - hand_t.get_value() * 1.4), 0]),
            color=REF, stroke_width=3.2,
        ))
        h_hr = always_redraw(lambda: Line(
            clk_face.get_center(),
            clk_face.get_center() + 0.26 * np.array([np.cos(PI / 2 - hand_t.get_value() * 0.25),
                                                     np.sin(PI / 2 - hand_t.get_value() * 0.25), 0]),
            color=REF, stroke_width=4.2,
        ))
        clk_icon = VGroup(clk_face, ticks, h_min, h_hr)
        obj2 = VGroup(clk_icon, T("daily timing", size=24, color=TEXT, weight=BOLD)).arrange(DOWN, buff=0.22)
        obj2.move_to([3.20, 0.05, 0])

        # Object 3: two parallel sensory fiber lines of different widths ("gentle touch")
        fib_w = Line([-0.68, 0.22, 0], [0.68, 0.22, 0], color=REF, stroke_width=6.5)
        fib_n = Line([-0.68, -0.22, 0], [0.68, -0.22, 0], color=REF, stroke_width=2.5)
        touch_icon = VGroup(fib_w, fib_n)
        obj3 = VGroup(touch_icon, T("gentle touch", size=24, color=TEXT, weight=BOLD)).arrange(DOWN, buff=0.22)
        obj3.move_to([5.45, 0.05, 0])

        self.at("memory systems", lead=0.18)
        self.play(FadeIn(obj1, scale=0.88), run_time=0.55)

        self.at("daily timing", lead=0.18)
        self.play(FadeIn(obj2, scale=0.88), run_time=0.55)

        self.at("gentle touch", lead=0.18)
        self.play(FadeIn(obj3, scale=0.88), run_time=0.55)
        # Single pulse running across each fiber line
        p1 = Dot(fib_w.get_left(), radius=0.07, color=TEXT)
        p2 = Dot(fib_n.get_left(), radius=0.055, color=TEXT)
        p1.layout_ok = True
        p2.layout_ok = True
        self.play(p1.animate.move_to(fib_w.get_right()), p2.animate.move_to(fib_n.get_right()), run_time=0.75)
        self.play(FadeOut(obj1), FadeOut(obj2), FadeOut(obj3), FadeOut(p1), FadeOut(p2), run_time=0.55)
        hand_t.clear_updaters()
        self.finish()


class S14Close(SpokenScene):
    """Close: corner badge expands to full HopLadder (here=3) on left; combined schematic panel on right."""

    def construct(self):
        badge = level_badge(3)
        stag = tag_schematic("schematic")

        # Right side familiar combined panel: brain map + Task A (low) / Task B (near normal)
        panel = make_case_panel(3.92, "First case", lesion_which=1,
                                val_a=LOW_SCORE, val_b=NEAR_NORMAL, show_bars=True, show_q=False,
                                width=4.95, top=1.65, bottom=-2.80)

        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.85, y_bottom=-2.50, spacing=1.30,
                        text_w=5.9, hex_h=0.62, level_size=26, title_size=26)

        self.add(badge, panel, stag)
        # Expand corner badge into full HopLadder
        self.play(ReplacementTransform(badge, lad), run_time=0.55)

        t0 = lad.fill(0, "Damage shows what depends on it")
        t1 = lad.fill(1, "Map damage and measure abilities")
        t2 = lad.fill(2, "Crossed scores suggest\ndifferent processes")
        t3 = lad.fill(3, "Check damage, controls,\nand connections")

        self.at("what", lead=0.15)
        self.play(FadeIn(t0, shift=RIGHT * 0.1), run_time=0.45)

        self.at("working", lead=0.15)
        self.play(FadeIn(t1, shift=RIGHT * 0.1), run_time=0.45)

        self.at("brain", lead=0.15)
        self.play(FadeIn(t2, shift=RIGHT * 0.1), run_time=0.45)

        self.at("shows", lead=0.15)
        self.play(FadeIn(t3, shift=RIGHT * 0.1), run_time=0.45)

        # Keep magenta lesion and low teal score prominent
        l_ring = panel.brain.lesion_patch.outline.copy().set_fill(opacity=0).set_stroke(color=GOLD, width=4.6)
        l_ring.layout_ok = True
        self.play(Create(l_ring), run_time=0.65)
        self.finish()


class S15End(EndCard):
    LINE = "What stops working after brain damage shows what that tissue was needed for."
