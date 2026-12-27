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


# ------------------------------------------------------------------ Publication-style case panel & dot-and-bar chart
BAND_LO = 0.68
BAND_HI = 0.94
BAND_MED = 0.81


def _make_bar_and_dot(box_left, box_w, row_y, value, color, bar_h=0.26, dot_r=0.11):
    """Solid horizontal bar + dark-outlined circular data marker at tip."""
    v = float(np.clip(value, 0.03, 1.0))
    tip_x = box_left + box_w * v
    bar = RoundedRectangle(corner_radius=0.05, width=max(0.08, tip_x - box_left), height=bar_h,
                           stroke_width=0, fill_color=color, fill_opacity=0.95)
    bar.move_to([box_left + (tip_x - box_left) / 2, row_y, 0])
    bar.layout_ok = True
    dot = Circle(radius=dot_r, stroke_color="#0F172A", stroke_width=2.8, fill_color=color, fill_opacity=1.0)
    dot.move_to([tip_x, row_y, 0])
    dot.layout_ok = True
    g = VGroup(bar, dot)
    g.bar = bar
    g.dot = dot
    g.tip_x = tip_x
    g.value = v
    return g


def pub_dot_bar_chart(box_left, box_bottom, box_w=3.82, box_h=1.46,
                      val_a=LOW_SCORE, val_b=NEAR_NORMAL,
                      show_band=True, show_bars=True, show_q=False,
                      show_axis_labels=True, seed=7):
    """Publication-style horizontal dot-and-bar score chart inside a thin bordered plot box."""
    box_top = box_bottom + box_h
    box_cx = box_left + box_w / 2
    box_cy = box_bottom + box_h / 2

    plot_box = Rectangle(width=box_w, height=box_h, stroke_color=REF, stroke_width=2.0,
                         fill_color="#0B1220", fill_opacity=0.92)
    plot_box.move_to([box_cx, box_cy, 0])
    plot_box.layout_ok = True

    grid = VGroup()
    for frac in (0.2, 0.4, 0.6, 0.8):
        gx = box_left + box_w * frac
        ln = Line([gx, box_bottom, 0], [gx, box_top, 0],
                  color=TISSUE, stroke_width=1.1, stroke_opacity=0.25)
        ln.layout_ok = True
        grid.add(ln)

    row_a_y = box_bottom + box_h * 0.72
    row_b_y = box_bottom + box_h * 0.28

    # Vertical translucent light-gray reference band with ~8 jittered gray dots per row & median ticks
    band_x0 = box_left + box_w * BAND_LO
    band_x1 = box_left + box_w * BAND_HI
    band_rect = Rectangle(width=band_x1 - band_x0, height=box_h - 0.04,
                          stroke_color=REF, stroke_width=1.0, stroke_opacity=0.35,
                          fill_color=REF, fill_opacity=0.20)
    band_rect.move_to([(band_x0 + band_x1) / 2, box_cy, 0])
    band_rect.layout_ok = True

    rng = np.random.default_rng(seed)
    dots_a = VGroup()
    dots_b = VGroup()
    for ry, dgrp in ((row_a_y, dots_a), (row_b_y, dots_b)):
        xs = rng.uniform(band_x0 + 0.09, band_x1 - 0.09, size=8)
        ys = rng.uniform(ry - 0.20, ry + 0.20, size=8)
        for dx, dy in zip(xs, ys):
            d = Dot([dx, dy, 0], radius=0.042, color=REF, fill_opacity=0.72)
            d.layout_ok = True
            dgrp.add(d)

    med_x = box_left + box_w * BAND_MED
    med_a = Line([med_x, row_a_y - 0.23, 0], [med_x, row_a_y + 0.23, 0], color=TEXT, stroke_width=2.6)
    med_b = Line([med_x, row_b_y - 0.23, 0], [med_x, row_b_y + 0.23, 0], color=TEXT, stroke_width=2.6)
    med_a.layout_ok = True
    med_b.layout_ok = True

    band_group = VGroup(band_rect, dots_a, dots_b, med_a, med_b)

    band_lab = T("Undamaged range", size=22, color=REF)
    band_lab.move_to([(band_x0 + band_x1) / 2 - 0.16, box_top + 0.22, 0])
    if band_lab.get_right()[0] > box_left + box_w + 0.08:
        band_lab.shift(LEFT * (band_lab.get_right()[0] - (box_left + box_w + 0.08)))
    if show_axis_labels:
        band_group.add(band_lab)

    # Row labels
    lab_a = T("Task A", size=24, color=TASK_A, weight=BOLD).move_to([box_left - 0.16, row_a_y, 0], aligned_edge=RIGHT)
    lab_b = T("Task B", size=24, color=TASK_B, weight=BOLD).move_to([box_left - 0.16, row_b_y, 0], aligned_edge=RIGHT)

    # Qualitative x-axis labels
    low_lab = T("low", size=22, color=REF).move_to([box_left + 0.02, box_bottom - 0.24, 0], aligned_edge=LEFT)
    better_lab = T("better →", size=22, color=REF).move_to([box_left + box_w - 0.02, box_bottom - 0.24, 0], aligned_edge=RIGHT)

    # Bars and dots
    res_a = _make_bar_and_dot(box_left, box_w, row_a_y, val_a, TASK_A)
    res_b = _make_bar_and_dot(box_left, box_w, row_b_y, val_b, TASK_B)

    # Question marks when bars are hidden
    q_a = T("?", size=40, color=GOLD, weight=BOLD).move_to([box_left + box_w * 0.42, row_a_y, 0])
    q_b = T("?", size=40, color=GOLD, weight=BOLD).move_to([box_left + box_w * 0.42, row_b_y, 0])

    g = VGroup(plot_box, grid, lab_a, lab_b)
    if show_axis_labels:
        g.add(low_lab, better_lab)
    if show_band:
        g.add(band_group)
    if show_bars:
        g.add(res_a, res_b)
    if show_q:
        g.add(q_a, q_b)

    g.plot_box = plot_box
    g.grid = grid
    g.band_group = band_group
    g.band_rect = band_rect
    g.band_lab = band_lab
    g.med_a = med_a
    g.med_b = med_b
    g.lab_a = lab_a
    g.lab_b = lab_b
    g.low_lab = low_lab
    g.better_lab = better_lab
    g.res_a = res_a
    g.res_b = res_b
    g.q_a = q_a
    g.q_b = q_b
    g.box_left = box_left
    g.box_w = box_w
    g.box_bottom = box_bottom
    g.box_h = box_h
    g.row_a_y = row_a_y
    g.row_b_y = row_b_y
    g.med_x = med_x
    return g


def make_pub_case_panel(center_x, title, lesion_which=1, val_a=LOW_SCORE, val_b=NEAR_NORMAL,
                        show_band=True, show_bars=True, show_q=False,
                        show_axis_labels=True, show_panel_tag=True,
                        width=5.62, top=1.60, bottom=-2.96, border_color=REF, seed=7,
                        brain_y=0.28, brain_scale=0.49):
    """Framed publication-style case profile panel: abstract brain map above dot-and-bar score chart."""
    h = top - bottom
    cy = (top + bottom) / 2
    frame = RoundedRectangle(corner_radius=0.18, width=width, height=h,
                             stroke_color=border_color, stroke_width=2.5,
                             fill_color="#0F172A", fill_opacity=0.65)
    frame.move_to([center_x, cy, 0])

    head = T(title, size=28, color=TEXT, weight=BOLD).move_to([center_x - width / 2 + 0.28, top - 0.30, 0], aligned_edge=LEFT)
    panel_tag = T("schematic", size=22, color=REF).move_to([center_x + width / 2 - 0.26, top - 0.30, 0], aligned_edge=RIGHT)

    brain = schematic_brain(center=[center_x, brain_y, 0], scale=brain_scale, lesion=lesion_which, show_sulci=False)

    box_w = 3.74
    box_h = 1.44
    box_left = center_x - box_w / 2 + 0.62
    box_bottom = bottom + 0.56
    chart = pub_dot_bar_chart(box_left, box_bottom, box_w=box_w, box_h=box_h,
                              val_a=val_a, val_b=val_b,
                              show_band=show_band, show_bars=show_bars, show_q=show_q,
                              show_axis_labels=show_axis_labels, seed=seed)

    g = VGroup(frame, head, brain, chart)
    if show_panel_tag:
        g.add(panel_tag)
    g.frame = frame
    g.head = head
    g.panel_tag = panel_tag
    g.brain = brain
    g.chart = chart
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
    """Hook: corner ladder on Grade 7, schematic brain map + two generic vertical ability bars."""

    def construct(self):
        badge = level_badge(0)
        stag = tag_schematic("schematic")

        brain = schematic_brain(center=[-2.10, -0.08, 0], scale=1.18, lesion=None, show_sulci=False)
        patch = make_lesion_patch(1, scale=1.18, center=[-2.10, -0.08, 0])

        # Subtle gray ring & bold question mark inside the target region before damage
        ring_gray = patch.outline.copy().set_fill(opacity=0).set_stroke(color=REF, width=4.0)
        ring_gray.layout_ok = True
        patch_center = patch.outline.get_center()
        q_mark = T("?", size=56, color=TEXT, weight=BOLD).move_to(patch_center)

        t_a = ValueTracker(REF_SCORE)
        t_b = ValueTracker(REF_SCORE)
        ind_a = vertical_ability_bar(t_a, x=2.85, y_bot=-1.68, height=3.40, width=0.88, color=TASK_A, label="Ability")
        ind_b = vertical_ability_bar(t_b, x=4.55, y_bot=-1.68, height=3.40, width=0.88, color=TASK_B, label="Ability")
        ind_head = T("Abilities", size=28, color=REF, weight=BOLD).move_to([3.70, 2.08, 0])

        # Start immediately with plain dark ground, badge, brain map, and high ability bars
        self.add(badge, brain, ind_head, ind_a, ind_b, stag)

        # On 'What is a brain region needed for?': highlight one region outline with gray ring + bold '?'
        self.at("what is a brain", lead=0.05)
        self.play(Create(ring_gray), FadeIn(q_mark, scale=0.85), run_time=0.8)

        # On 'Lesion studies and patient case studies': display method title cleanly above brain map
        self.at("lesion studies", lead=0.15)
        title_txt = T("Lesion studies and\npatient case studies", size=28, color=GOLD, weight=BOLD, line_spacing=0.95)
        title_txt.move_to([-1.25, 2.48, 0])
        self.play(FadeIn(title_txt, shift=UP * 0.1), run_time=0.65)

        # On 'check what stops working after damage': fill patch with magenta hatch & drop teal bar sharply
        self.at("check what stops", lead=0.15)
        self.play(
            FadeOut(q_mark),
            FadeIn(patch.outline), Create(patch.hatch),
            t_a.animate.set_value(LOW_SCORE),
            run_time=1.05,
            rate_func=smooth,
        )
        self.play(title_txt.animate.set_opacity(0.68), run_time=0.4)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Lesion Studies and Patient Case Studies"


class S02G7Fuse(SpokenScene):
    """Grade 7: return directly to brain map + two vertical ability bars (no fuse/circuit analogy)."""

    def construct(self):
        badge = level_badge(0)
        stag = tag_schematic("schematic")

        brain = schematic_brain(center=[-2.10, -0.08, 0], scale=1.18, lesion=None, show_sulci=False)
        patch = make_lesion_patch(1, scale=1.18, center=[-2.10, -0.08, 0])
        target_outline = patch.outline.copy().set_fill(opacity=0).set_stroke(color=REF, width=3.2)
        target_outline.layout_ok = True

        t_a = ValueTracker(REF_SCORE)
        t_b = ValueTracker(REF_SCORE)
        ind_a = vertical_ability_bar(t_a, x=2.85, y_bot=-1.68, height=3.40, width=0.88, color=TASK_A, label="Ability")
        ind_b = vertical_ability_bar(t_b, x=4.55, y_bot=-1.68, height=3.40, width=0.88, color=TASK_B, label="Ability")
        ind_head = T("Abilities", size=28, color=REF, weight=BOLD).move_to([3.70, 2.08, 0])

        self.add(badge, brain, target_outline, ind_head, ind_a, ind_b, stag)

        # On 'A lesion is an area of damaged brain tissue': fill magenta hatch, crisp border, callout 'lesion'
        self.at("a lesion is", lead=0.05)
        crisp_border = patch.outline.copy().set_fill(opacity=0).set_stroke(color=LESION, width=4.8)
        crisp_border.layout_ok = True
        les_lab = T("lesion", size=32, color=LESION, weight=BOLD).move_to([-2.55, 2.22, 0])
        self.play(
            FadeOut(target_outline),
            FadeIn(patch.outline),
            Create(patch.hatch),
            Create(crisp_border),
            FadeIn(les_lab, shift=UP * 0.1),
            run_time=1.0,
        )

        # On 'When that patch is lost': dim magenta hatch slightly inside its border
        self.at("when that patch", lead=0.15)
        self.play(
            patch.hatch.animate.set_stroke(opacity=0.38),
            patch.outline.animate.set_fill(opacity=0.14),
            run_time=0.65,
        )

        # On 'abilities that need it drop': immediately drop teal bar cleanly downward with no connector pulse
        self.at("abilities that need", lead=0.15)
        self.play(t_a.animate.set_value(LOW_SCORE), run_time=0.85, rate_func=smooth)

        # On 'while others keep working': keep orange bar full and brighten its edge briefly
        self.at("while others keep", lead=0.15)
        edge_hi = ind_b.track.copy().set_fill(opacity=0).set_stroke(color=TASK_B, width=5.6)
        edge_hi.layout_ok = True
        self.play(Create(edge_hi), run_time=0.45)
        self.play(FadeOut(edge_hi), run_time=0.55)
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


class S06ColScores(SpokenScene):
    """College: Hex hops High school -> College; framed publication-style 'First case' panel on left."""

    def construct(self):
        badge = level_badge(1)

        # Start from previous world (patient brain + score tracks)
        brain = schematic_brain(center=[-3.05, -0.15, 0], scale=1.06, lesion=1)
        t_a = ValueTracker(LOW_SCORE)
        t_b = ValueTracker(NEAR_NORMAL)
        tr_a = horiz_score_track(t_a, 1.65, y=0.75, width=4.15, height=0.58,
                                 color=TASK_A, label="task score", label_pos="above", show_ref=True)
        tr_b = horiz_score_track(t_b, 1.65, y=-0.95, width=4.15, height=0.58,
                                 color=TASK_B, label="task score", label_pos="above", show_ref=True)
        self.add(badge, brain, tr_a, tr_b)

        # Hop immediately on 'call those same'
        self.at("call those same", lead=0.10)
        badge_hop(self, badge, 2, run_time=0.6)

        # Build framed publication-style First case panel in left half (leaving right half open)
        self.at("task a", lead=0.15)
        panel1 = make_pub_case_panel(
            -3.22, "First case", lesion_which=1,
            val_a=LOW_SCORE, val_b=NEAR_NORMAL,
            show_band=False, show_bars=False, show_q=False,
            show_axis_labels=True, show_panel_tag=True, seed=11,
        )
        self.play(
            FadeOut(brain), FadeOut(tr_a), FadeOut(tr_b),
            FadeIn(panel1),
            run_time=0.75,
        )

        # Reveal vertical translucent light-gray reference band labeled 'Undamaged range'
        self.at("the gray band", lead=0.15)
        self.play(FadeIn(panel1.chart.band_group), run_time=0.85)

        # Subtle highlight on lesion patch during 'Our first case, with damage in one region'
        self.at("our first case", lead=0.15)
        l_ring = panel1.brain.lesion_patch.outline.copy().set_fill(opacity=0).set_stroke(color=GOLD, width=3.8)
        l_ring.layout_ok = True
        self.play(Create(l_ring), run_time=0.65)
        self.play(FadeOut(l_ring), run_time=0.4)

        # Extend solid teal Task A bar with dark-outlined circular marker well left of gray band
        self.at("scores low on", lead=0.15)
        self.play(FadeIn(panel1.chart.res_a, shift=RIGHT * 0.2), run_time=0.75)

        # Extend solid orange Task B bar with matching circular marker cleanly into gray band
        self.at("near normal on", lead=0.15)
        self.play(FadeIn(panel1.chart.res_b, shift=RIGHT * 0.35), run_time=0.75)
        self.finish()


class S07ColPredict(SpokenScene):
    """College: hold 'First case' left, slide in matching 'Second case' right with '?' rows."""

    def construct(self):
        badge = level_badge(2)
        panel1 = make_pub_case_panel(
            -3.22, "First case", lesion_which=1,
            val_a=LOW_SCORE, val_b=NEAR_NORMAL,
            show_band=True, show_bars=True, show_q=False,
            show_axis_labels=True, show_panel_tag=True, seed=11,
        )
        self.add(badge, panel1)

        self.at("a second person", lead=0.15)
        panel2 = make_pub_case_panel(
            3.22, "Second case", lesion_which=2,
            val_a=NEAR_NORMAL, val_b=LOW_SCORE,
            show_band=True, show_bars=False, show_q=True,
            show_axis_labels=True, show_panel_tag=True, seed=23,
        )
        self.play(FadeIn(panel2, shift=LEFT * 1.4), run_time=0.95, rate_func=smooth)

        self.at("what opposite pattern", lead=0.15)
        q_head = T("What opposite pattern might you see?", size=30, color=GOLD, weight=BOLD)
        q_head.move_to([1.25, 2.38, 0])
        self.play(FadeIn(q_head, shift=UP * 0.1), run_time=0.6)
        self.finish()


class S08Pause(PredictPause):
    """Silent 4.5 s pause holding both matching framed case panels and the question."""
    QUESTION = ""
    OPTIONS = ()
    RING_AT = (-5.35, 2.38, 0)
    SECONDS = 4.5

    def backdrop(self):
        panel1 = make_pub_case_panel(
            -3.22, "First case", lesion_which=1,
            val_a=LOW_SCORE, val_b=NEAR_NORMAL,
            show_band=True, show_bars=True, show_q=False,
            show_axis_labels=True, show_panel_tag=True, seed=11,
        )
        panel2 = make_pub_case_panel(
            3.22, "Second case", lesion_which=2,
            val_a=NEAR_NORMAL, val_b=LOW_SCORE,
            show_band=True, show_bars=False, show_q=True,
            show_axis_labels=True, show_panel_tag=True, seed=23,
        )
        q_head = T("What opposite pattern might you see?", size=30, color=GOLD, weight=BOLD)
        q_head.move_to([1.25, 2.38, 0])
        return VGroup(panel1, panel2, q_head)

    def construct(self):
        self.add(self.backdrop())
        ring, run = countdown(self.SECONDS, center=self.RING_AT)
        self.add(ring)
        self.play(run)
        self.finish()


class S09ColAnswer(SpokenScene):
    """College: hold both framed panels, reveal reversal, outline low then spared, name double dissociation."""

    def construct(self):
        badge = level_badge(2)
        panel1 = make_pub_case_panel(
            -3.22, "First case", lesion_which=1,
            val_a=LOW_SCORE, val_b=NEAR_NORMAL,
            show_band=True, show_bars=True, show_q=False,
            show_axis_labels=True, show_panel_tag=True, seed=11,
        )
        panel2 = make_pub_case_panel(
            3.22, "Second case", lesion_which=2,
            val_a=NEAR_NORMAL, val_b=LOW_SCORE,
            show_band=True, show_bars=False, show_q=True,
            show_axis_labels=True, show_panel_tag=True, seed=23,
        )
        q_head = T("What opposite pattern might you see?", size=30, color=GOLD, weight=BOLD)
        q_head.move_to([1.25, 2.38, 0])
        self.add(badge, panel1, panel2, q_head)

        # Fill second panel Task A -> near normal inside gray band
        self.at("near normal on a", lead=0.10)
        self.play(FadeOut(panel2.chart.q_a), FadeIn(panel2.chart.res_a, shift=RIGHT * 0.3), run_time=0.8)

        # Fill second panel Task B -> low well left of gray band
        self.at("low on b", lead=0.10)
        self.play(FadeOut(panel2.chart.q_b), FadeIn(panel2.chart.res_b, shift=RIGHT * 0.2), run_time=0.8)

        # Outline the two low bars/markers together
        self.at("one task simply", lead=0.15)
        low_r1 = SurroundingRectangle(panel1.chart.res_a, color=LESION, stroke_width=3.8, buff=0.07, corner_radius=0.10)
        low_r2 = SurroundingRectangle(panel2.chart.res_b, color=LESION, stroke_width=3.8, buff=0.07, corner_radius=0.10)
        low_r1.layout_ok = True
        low_r2.layout_ok = True
        self.play(Create(low_r1), Create(low_r2), run_time=0.9)

        # Then briefly outline the two spared bars inside the gray bands
        self.at("explain that reversal", lead=0.15)
        sp_r1 = SurroundingRectangle(panel1.chart.res_b, color=REF, stroke_width=3.8, buff=0.07, corner_radius=0.10)
        sp_r2 = SurroundingRectangle(panel2.chart.res_a, color=REF, stroke_width=3.8, buff=0.07, corner_radius=0.10)
        sp_r1.layout_ok = True
        sp_r2.layout_ok = True
        self.play(FadeOut(low_r1), FadeOut(low_r2), Create(sp_r1), Create(sp_r2), run_time=0.9)

        # Replace question at top with 'Double dissociation' ONLY when spoken
        self.at("double dissociation", lead=0.15)
        dd_head = T("Double dissociation", size=34, color=GOLD, weight=BOLD).move_to([1.25, 2.38, 0])
        self.play(swap(q_head, dd_head, run_time=0.7), FadeOut(sp_r1), FadeOut(sp_r2))

        # Gently highlight both distinct lesion patches
        self.at("partly different", lead=0.15)
        l1_ring = panel1.brain.lesion_patch.outline.copy().set_fill(opacity=0).set_stroke(color=GOLD, width=4.0)
        l2_ring = panel2.brain.lesion_patch.outline.copy().set_fill(opacity=0).set_stroke(color=GOLD, width=4.0)
        l1_ring.layout_ok = True
        l2_ring.layout_ok = True
        self.play(Create(l1_ring), Create(l2_ring), run_time=1.0)
        self.finish()


class S10GradExtent(SpokenScene):
    """Graduate: Hex hops College -> Graduate; single slow beat showing 'Wider damage' past 'Region studied'."""

    def construct(self):
        badge = level_badge(2)
        stag = tag_schematic("schematic")

        bx, by, bscale = -0.65, -0.25, 1.32
        brain = schematic_brain(center=[bx, by, 0], scale=bscale, lesion=1, show_sulci=False, show_adjacent=True)
        # Dashed light-gray ring outlining the studied region
        studied_ring = DashedVMobject(
            brain.lesion_patch.outline.copy().set_fill(opacity=0).set_stroke(color=REF, width=4.2),
            num_dashes=26,
        )
        studied_ring.layout_ok = True
        studied_lab = T("Region studied", size=28, color=TEXT, weight=BOLD).move_to([bx - 0.55, 2.48, 0])
        studied_lead = Line([bx - 0.55, 2.22, 0], brain.lesion_patch.outline.get_top() + DOWN * 0.02,
                            color=REF, stroke_width=2.6)
        studied_lead.layout_ok = True

        self.add(badge, brain, studied_ring, studied_lab, studied_lead, stag)

        # Hop immediately on 'how certain is'
        self.at("how certain is", lead=0.10)
        badge_hop(self, badge, 3, run_time=0.6)

        # On 'Damage can reach past the region you are studying, into nearby tissue too'
        self.at("damage can reach", lead=0.15)
        wider_ctrl = [
            (-1.82, 0.28),
            (-1.42, 1.32),
            (-0.18, 1.48),
            (0.65, 0.88),
            (0.76, -0.18),
            (-0.12, -0.78),
            (-1.26, -0.68),
        ]
        wider_pts2 = _smooth_closed(wider_ctrl, n_samples=48) * bscale
        wider_pts3 = np.column_stack([wider_pts2, np.zeros(len(wider_pts2))])
        wider_fill = Polygon(*wider_pts3, color=LESION, stroke_width=3.2, stroke_opacity=0.75,
                             fill_color=LESION, fill_opacity=0.22)
        wider_hatch = _poly_clip_diag_lines(wider_pts2, spacing=0.22,
                                            stroke_color=LESION, stroke_width=2.4, opacity=0.52)
        wider_patch = VGroup(wider_fill, wider_hatch).shift(np.array([bx, by, 0]))
        for m in wider_patch.family_members_with_points():
            m.layout_ok = True

        wider_lab = T("Wider damage", size=28, color=LESION, weight=BOLD).move_to([4.05, 0.15, 0])
        wider_lead = Line([2.65, 0.15, 0], [0.32, 0.15, 0], color=LESION, stroke_width=2.8)
        wider_lead.layout_ok = True

        self.play(
            FadeIn(wider_patch.submobjects[0]),
            Create(wider_patch.submobjects[1]),
            Create(wider_lead),
            FadeIn(wider_lab, shift=RIGHT * 0.1),
            run_time=1.8,
            rate_func=smooth,
        )
        self.finish()


class S11GradControl(SpokenScene):
    """Graduate: Lesion group vs Control group side by side, shared 'Same operation' bracket."""

    def construct(self):
        badge = level_badge(3)
        stag = tag_schematic("schematic")

        # Left panel: Lesion group (already filled: Task A low, Task B near normal)
        les_p = make_pub_case_panel(
            -3.22, "Lesion group", lesion_which=1,
            val_a=LOW_SCORE, val_b=NEAR_NORMAL,
            show_band=True, show_bars=True, show_q=False,
            show_axis_labels=False, show_panel_tag=False,
            width=5.62, top=1.42, bottom=-2.96, seed=11,
            brain_y=0.25, brain_scale=0.35,
        )

        # Right panel: Control group (intact gray brain + empty outline 'No damage', bars filled on cue)
        ctl_p = make_pub_case_panel(
            3.22, "Control group", lesion_which=None,
            val_a=NEAR_NORMAL, val_b=NEAR_NORMAL,
            show_band=True, show_bars=False, show_q=False,
            show_axis_labels=False, show_panel_tag=False,
            width=5.62, top=1.42, bottom=-2.96, seed=31,
            brain_y=0.25, brain_scale=0.35,
        )
        # Raise both charts inside the panels so status pills sit cleanly centered inside the card
        chart_shift = 0.22
        for p in (les_p, ctl_p):
            p.chart.shift(UP * chart_shift)
            p.chart.box_bottom += chart_shift
            p.chart.row_a_y += chart_shift
            p.chart.row_b_y += chart_shift

        # Empty light-gray outline on intact Control brain map + 'No damage' label
        no_dmg_patch = make_lesion_patch(1, scale=0.35, center=[3.22, 0.25, 0])
        no_dmg_outline = no_dmg_patch.outline.copy().set_fill(opacity=0).set_stroke(color=REF, width=2.8)
        no_dmg_outline.layout_ok = True
        no_dmg_lab = T("No target damage", size=22, color=REF, weight=BOLD).move_to([3.22, -0.55, 0])

        # Shared gray bracket above both panels labeled 'Same operation'
        brk_y = 1.72
        brk = VGroup(
            Line([-3.22, brk_y - 0.16, 0], [-3.22, brk_y, 0], color=REF, stroke_width=2.8),
            Line([-3.22, brk_y, 0], [3.22, brk_y, 0], color=REF, stroke_width=2.8),
            Line([3.22, brk_y, 0], [3.22, brk_y - 0.16, 0], color=REF, stroke_width=2.8),
        )
        for m in brk:
            m.layout_ok = True
        same_lab = T("Same operation", size=26, color=TEXT, weight=BOLD).move_to([0.0, 2.08, 0])

        # Status tags cleanly centered inside Control panel between chart bottom (-2.18) and frame bottom (-2.96)
        ok_tag_txt = T("Expected: normal", size=22, color=TASK_A, weight=BOLD)
        ok_tag_box = RoundedRectangle(corner_radius=0.08, width=ok_tag_txt.width + 0.34, height=0.42,
                                      stroke_color=TASK_A, stroke_width=2.2, fill_color="#0B1220", fill_opacity=0.95)
        ok_tag = VGroup(ok_tag_box, ok_tag_txt.move_to(ok_tag_box)).move_to([3.22, -2.57, 0])

        fail_tag_txt = T("Failed: operation?", size=22, color=LESION, weight=BOLD)
        fail_tag_box = RoundedRectangle(corner_radius=0.08, width=fail_tag_txt.width + 0.34, height=0.42,
                                        stroke_color=LESION, stroke_width=2.8, fill_color="#0B1220", fill_opacity=0.95)
        fail_tag = VGroup(fail_tag_box, fail_tag_txt.move_to(fail_tag_box)).move_to([3.22, -2.57, 0])

        # Add world immediately
        self.add(badge, les_p, ctl_p, no_dmg_outline, no_dmg_lab, brk, same_lab, stag)

        # On 'control group': gently emphasize right panel & bracket
        self.at("control group", lead=0.15)
        ctl_hi = ctl_p.frame.copy().set_fill(opacity=0).set_stroke(color=REF, width=4.2)
        ctl_hi.layout_ok = True
        self.play(Create(ctl_hi), run_time=0.55)
        self.play(FadeOut(ctl_hi), run_time=0.45)

        # On 'no target damage': highlight empty outline + 'No damage'
        self.at("no target damage", lead=0.15)
        self.play(no_dmg_outline.animate.set_stroke(color=TEXT, width=3.8), run_time=0.5)
        self.play(no_dmg_outline.animate.set_stroke(color=REF, width=2.8), run_time=0.4)

        # On 'Both scores should stay near normal': fill both Control group bars solidly inside gray band
        self.at("both scores should", lead=0.15)
        ctl_res_a_ok = _make_bar_and_dot(ctl_p.chart.box_left, ctl_p.chart.box_w, ctl_p.chart.row_a_y, NEAR_NORMAL, TASK_A)
        ctl_res_b_ok = _make_bar_and_dot(ctl_p.chart.box_left, ctl_p.chart.box_w, ctl_p.chart.row_b_y, NEAR_NORMAL, TASK_B)
        self.play(
            FadeIn(ctl_res_a_ok, shift=RIGHT * 0.25),
            FadeIn(ctl_res_b_ok, shift=RIGHT * 0.25),
            FadeIn(ok_tag, shift=UP * 0.08),
            run_time=0.95,
        )

        # On 'If task A also drops, the operation may explain the loss':
        # Cross-fade to solid filled failure readout with faint thin tick mark at expected position inside gray band
        self.at("if task a", lead=0.15)
        exp_x = ctl_p.chart.box_left + ctl_p.chart.box_w * NEAR_NORMAL
        exp_tick = Line([exp_x, ctl_p.chart.row_a_y - 0.22, 0], [exp_x, ctl_p.chart.row_a_y + 0.22, 0],
                        color=REF, stroke_width=2.0, stroke_opacity=0.65)
        exp_tick.layout_ok = True
        ctl_res_a_fail = _make_bar_and_dot(ctl_p.chart.box_left, ctl_p.chart.box_w, ctl_p.chart.row_a_y, LOW_SCORE, TASK_A)
        self.play(
            ReplacementTransform(ctl_res_a_ok, ctl_res_a_fail),
            Create(exp_tick),
            swap(ok_tag, fail_tag, run_time=0.6),
            run_time=1.0,
            rate_func=smooth,
        )
        self.finish()


class S12GradInference(SpokenScene):
    """Graduate: single calm beat — confined lesion breaks pathway; 'Needed link' + bracket whole chain."""

    def construct(self):
        badge = level_badge(3)
        stag = tag_schematic("schematic")

        # Left/centre: same abstract gray schematic brain map (no cortex rim or ventricles)
        brain = schematic_brain(center=[-2.45, -0.05, 0], scale=1.18, lesion=None, show_sulci=False)

        # Horizontal gray signal pathway inside brain map
        y_path = 0.05
        n_up = np.array([-4.02, y_path, 0])
        n_mid = np.array([-2.45, y_path, 0])
        n_down = np.array([-0.82, y_path, 0])

        node_up = Circle(radius=0.26, color=TISSUE, stroke_width=3.2, fill_color="#334155", fill_opacity=0.95).move_to(n_up)
        node_down = Circle(radius=0.36, color=REF, stroke_width=3.2, fill_color="#475569", fill_opacity=0.95).move_to(n_down)
        mid_patch = RoundedRectangle(corner_radius=0.14, width=1.05, height=0.82,
                                     stroke_color=REF, stroke_width=2.6, fill_color="#1E293B", fill_opacity=0.90).move_to(n_mid)
        mid_outline = DashedVMobject(mid_patch.copy().set_fill(opacity=0).set_stroke(color=REF, width=2.8), num_dashes=18)
        mid_outline.layout_ok = True

        seg_1 = Line(n_up + RIGHT * 0.26, n_mid + LEFT * 0.525, color=REF, stroke_width=4.5)
        seg_mid = Line(n_mid + LEFT * 0.525, n_mid + RIGHT * 0.525, color=REF, stroke_width=4.5)
        seg_2 = Line(n_mid + RIGHT * 0.525, n_down + LEFT * 0.36, color=REF, stroke_width=4.5)
        for m in (seg_1, seg_mid, seg_2):
            m.layout_ok = True

        target_lab = T("Target region", size=22, color=TEXT, weight=BOLD).move_to([-2.45, 0.88, 0])
        other_lab = T("Another\nregion", size=22, color=REF, weight=BOLD, line_spacing=0.9).move_to([-1.12, -0.76, 0])

        # Right third: matching compact horizontal score bars (Task A teal, Task B orange) + gray band
        chart = pub_dot_bar_chart(2.10, -0.82, box_w=3.65, box_h=1.60,
                                  val_a=NEAR_NORMAL, val_b=NEAR_NORMAL,
                                  show_band=True, show_bars=True, show_q=False,
                                  show_axis_labels=True, seed=41)

        # Live signal pulse tracker
        clk = ValueTracker(0.0)
        clk.add_updater(lambda m, dt: m.increment_value(dt))
        self.add(clk)
        is_cut = ValueTracker(0.0)

        w_full = PathWalker([n_up + RIGHT * 0.26, n_down + LEFT * 0.36])
        w_in = PathWalker([n_up + RIGHT * 0.26, n_mid + LEFT * 0.525])

        def _make_pulse(off):
            def mk():
                if is_cut.get_value() < 0.5:
                    u = (clk.get_value() * 0.48 + off) % 1.0
                    return Dot(w_full.point_at(u * w_full.length), radius=0.09, color=TEXT)
                else:
                    u = (clk.get_value() * 0.55 + off) % 1.0
                    op = 1.0 if u < 0.65 else max(0.0, (1.0 - u) / 0.35)
                    return Dot(w_in.point_at(u * w_in.length), radius=0.09, color=TEXT, fill_opacity=op)
            return always_redraw(mk)

        pulses = VGroup(_make_pulse(0.0), _make_pulse(0.33), _make_pulse(0.66))
        for m in pulses:
            m.layout_ok = True

        self.add(badge, brain, seg_1, seg_mid, seg_2, node_up, mid_patch, mid_outline, node_down,
                 target_lab, other_lab, chart, pulses, stag)

        # On 'interrupt signals': drop crisp magenta hatched lesion strictly inside middle target patch & break pathway
        self.at("interrupt signals", lead=0.15)
        rect_pts = np.array([
            [-2.94, y_path - 0.37],
            [-1.96, y_path - 0.37],
            [-1.96, y_path + 0.37],
            [-2.94, y_path + 0.37],
        ])
        les_fill = RoundedRectangle(corner_radius=0.11, width=0.98, height=0.74,
                                    stroke_color=LESION, stroke_width=3.6,
                                    fill_color=LESION, fill_opacity=0.30).move_to(n_mid)
        les_hatch = _poly_clip_diag_lines(rect_pts, spacing=0.15, stroke_color=LESION, stroke_width=2.4)
        les_strict = VGroup(les_fill, les_hatch)
        for m in les_strict.family_members_with_points():
            m.layout_ok = True

        self.play(
            FadeOut(mid_outline), FadeOut(seg_mid),
            FadeIn(les_fill), Create(les_hatch),
            run_time=0.8,
        )
        is_cut.set_value(1.0)

        # On 'poorer performance': drop solid teal Task A bar well left of gray range while orange stays inside
        self.at("poorer performance", lead=0.15)
        res_a_low = _make_bar_and_dot(chart.box_left, chart.box_w, chart.row_a_y, LOW_SCORE, TASK_A)
        self.play(ReplacementTransform(chart.res_a, res_a_low), run_time=0.95, rate_func=smooth)

        # On 'a needed link, not where the ability lives': highlight middle patch 'Needed link' & bracket whole chain
        self.at("a needed link", lead=0.15)
        link_ring = les_fill.copy().set_fill(opacity=0).set_stroke(color=GOLD, width=4.6)
        link_ring.layout_ok = True
        link_lab = T("Needed link", size=26, color=LESION, weight=BOLD).move_to([-2.45, 1.32, 0])
        chain_group = VGroup(node_up, node_down)
        chain_brace = Brace(chain_group, DOWN, buff=0.92, color=REF)
        chain_brace.layout_ok = True
        self.play(
            FadeOut(target_lab),
            Create(link_ring),
            FadeIn(link_lab, shift=UP * 0.08),
            Create(chain_brace),
            run_time=0.85,
        )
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

        t0 = lad.fill(0, "Damage shows what depends on it")
        t1 = lad.fill(1, "Map damage and measure abilities")
        t2 = lad.fill(2, "Crossed scores suggest\ndifferent processes")
        t3 = lad.fill(3, "Check damage, controls,\nand connections")

        self.add(badge, panel, stag)
        # Expand corner badge rails/rungs/gold/hex cleanly 1-to-1 into full HopLadder, then fade labels in cleanly
        self.play(
            ReplacementTransform(badge[0][0], lad.rails[0]),
            ReplacementTransform(badge[0][1], lad.rails[1]),
            *[ReplacementTransform(badge[1][i], lad.rung_lines[i]) for i in range(4)],
            ReplacementTransform(badge[2], lad.gold),
            ReplacementTransform(badge[3], lad.hex),
            FadeOut(badge[4]),
            run_time=0.35,
        )
        self.play(
            FadeIn(VGroup(lad.deeper, lad.simpler, lad.levels)),
            run_time=0.20,
        )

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
