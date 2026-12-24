# ==============================================================================
# Tissue Grafting and Transplantation — Ladder Film
# ==============================================================================
#
# COLOUR MAP (one concept per colour, distinct on the dark background):
#   DONOR_C   = TEAL (#3FB8C0)    donor tissue / grafted patch
#   HOST_C    = #C96A2B (AMBER)   host tissue / surrounding neighbors
#   SIGNAL_C  = GOLD (#D4A843)    inductive signal waves, arrows, active rung
#   MARKER_C  = WHITE (#FFFFFF)   heritable nuclear marker dot (with dark ring)
#   WOUND_C   = #E05A5A (CORAL)   wound flash, abnormal bulge, artifact, shifted bar
#   OK_C      = #4CC47B (GREEN)   normal control check, steady host share
#   SOIL_OLD  = #455261           original slate soil box (s02 analogy)
#   SOIL_NEW  = #6D7C8C           new paler soil box (s02 analogy)
#   PIGMENT_C = #8B5A2B           brown pigment speckles (s04 inset only)
#   NEUTRAL_C = #6A7685           unfilled neutral arch outline (s06)
#
# ONE WORLD CARRIED:
#   A schematic cross-section sheet of rounded AMBER host cells holding a
#   compact patch of TEAL donor cells (each marked with a WHITE dark-ringed
#   nuclear dot from s04 onward). It zooms in for cell division and thin
#   slicing, arches upward into a counted 30-cell dome (3 donor, 27 host)
#   for the College readout, and splits into control/limit views at Graduate.
#
# SCENE-BY-SCENE MOTION (what changes & what it is computed from):
#   s00_hook          Patch expands in growth; inner loop arrow draws inside
#                     patch, then GOLD signal waves travel inward from host.
#   s01_title         Standard TitleCard (2.0 s).
#   s02_g7_analogy    Seedling arcs from old to new soil, morphs to tissue
#                     world; patch sequentially grows upright, receives inward
#                     GOLD waves (changes shape), then sends outward GOLD waves
#                     (raises adjacent host layer).
#   s03_hs_donor_host Hex hops 0->1; patch lifts from donor to host niche 1,
#                     moves to distinct-neighbor niche 2 with GOLD cues, then
#                     host stage slider advances young->older thickening borders.
#   s04_hs_marker     TEAL fades to AMBER (blends in); WHITE dots light up; 2
#                     marked cells divide into 4 marked daughters; pigment inset
#                     splits unevenly (rng seed 7: 7 vs 2); growth mixes cells;
#                     white cutting plane slices out a thin cross-section.
#   s05_hs_uses       Tissue emblem shrinks left; scalpel+patch, grafted plant
#                     stem, and microscope slide animate in one per clause.
#   s06_col_readout   Hex hops 1->2; neutral arch rises over slice; scan line
#                     sweeps arch; two thumbnails fill (mostly marked vs mostly
#                     unmarked with outward GOLD arrows).
#   s07_col_predict   30-cell counted arch (3 donor, 27 host = 10%/90%) enlarges;
#                     live counters run 0->120 and 0->1,200; proportion bar grows
#                     to exact 0.10 / 0.90 split; question card appears.
#   s08_pause         Silent 4.5 s PredictPause holding exact s07 picture + ring.
#   s09_col_answer    GOLD arrows pulse outward from the 3 donor cells; math
#                     lines compute 120÷1200=10% and 100%−10%=90% synced to bar.
#   s10_grad_controls Hex hops 2->3; control graft cuts/replaces patch with CORAL
#                     wound flash, toggles GREEN normal vs CORAL bulge; marker
#                     swap moves WHITE dots to host cells, toggles 90% bar vs
#                     shorter CORAL "share shifted" bar.
#   s11_grad_limits   Artifact ring highlights distorted cut edge vs intact host;
#                     zoomed patch emits solid/dashed/dotted GOLD waves + '?';
#                     intact cell lights up and single drop emits one GOLD arrow.
#   s12_grad_enabled  Emblem feeds 3 schematic icons animating in per clause:
#                     embryonic organizer sheet, cell fate map, daily rhythm dial.
#   s13_close         Corner badge expands into full HopLadder; 4 rungs fill
#                     bottom-to-top on exact cues while tissue sheet emits waves.
#   s14_end           Standard EndCard (3.5 s).
# ==============================================================================

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------------------
# Film Palette
# ------------------------------------------------------------------------------
DONOR_C = TEAL              # "#3FB8C0"
HOST_C = "#C96A2B"          # rich amber, distinct from GOLD
SIGNAL_C = GOLD             # "#D4A843"
MARKER_C = WHITE            # heritable nuclear dot
DARK_RING = "#0D131A"       # dark ring around nuclear dot
WOUND_C = "#E05A5A"         # coral for wound / artifact / shift
OK_C = "#4CC47B"            # green for normal / steady checks
SOIL_OLD = "#455261"        # slate soil (left)
SOIL_NEW = "#6D7C8C"        # paler slate soil (right)
PIGMENT_C = "#8B5A2B"       # brown pigment speckles
NEUTRAL_C = "#6A7685"       # uncolored arch outline

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Move a patch to test fate",
    "Mark donor cells before moving",
    "Count marked cells to spot induction",
    "Controls catch wounds and artifacts",
]


# ------------------------------------------------------------------------------
# Shared Helpers
# ------------------------------------------------------------------------------
def level_badge(level_index=0):
    """Mini hop ladder + GOLD bold level name in the top-left corner.
    Occupies roughly x: -6.3..-3.6, y: 1.7..3.5.
    """
    bx = -6.00
    half = 0.22
    y_bot = 1.92
    sp = 0.40
    top = y_bot + 3 * sp
    rails = VGroup(
        Line([bx - half, y_bot - 0.14, 0], [bx - half, top + 0.22, 0], color=TEXT, stroke_width=3.2),
        Line([bx + half, y_bot - 0.14, 0], [bx + half, top + 0.22, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([bx - half, y_bot + i * sp, 0], [bx + half, y_bot + i * sp, 0], color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    active_y = y_bot + level_index * sp
    gold_rung = Line([bx - half * 0.9, active_y, 0], [bx + half * 0.9, active_y, 0], color=SIGNAL_C, stroke_width=5.5)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hexm = hex_mascot(0.36)
    hexm.move_to([bx, active_y + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=SIGNAL_C, weight=BOLD)
    label.move_to([bx + half + 0.18, active_y, 0], aligned_edge=LEFT)
    # Clamp vertically so bottom/top rungs keep label nicely inside y 1.75..3.45
    cy = np.clip(active_y, 2.02, 3.16)
    label.move_to([bx + half + 0.18, cy, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_rung, hexm, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_rung
    g.hex = hexm
    g.label = label
    g.bx = bx
    g.y_bot = y_bot
    g.sp = sp
    g.level_index = level_index
    return g


def badge_hop(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung on the mini badge, gold moving, label swapping."""
    old_label = badge.label
    new_y = badge.y_bot + new_level * badge.sp
    target_hex = np.array([badge.bx, new_y + badge.hex.height / 2 + 0.03, 0])
    cy = np.clip(new_y, 2.02, 3.16)
    new_label = T(LEVEL_NAMES[new_level], size=32, color=SIGNAL_C, weight=BOLD)
    new_label.move_to([badge.bx + 0.22 + 0.18, cy, 0], aligned_edge=LEFT)

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to([badge.bx, new_y, 0]),
        FadeOut(old_label, run_time=run_time * 0.45),
        run_time=run_time * 0.65,
        rate_func=smooth,
    )
    badge.remove(old_label)
    scene.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = new_level
    scene.play(FadeIn(new_label, run_time=run_time * 0.35))
    scene.play(badge.animate.scale(1.18), rate_func=there_and_back, run_time=0.22)


def make_marker_dot(radius=0.085, ring_stroke=2.5):
    """WHITE nuclear dot with a crisp dark ring — the film's heritable marker."""
    outer = Circle(radius=radius, fill_color=MARKER_C, fill_opacity=1.0,
                   stroke_color=DARK_RING, stroke_width=ring_stroke)
    outer.layout_ok = True
    return outer


def make_cell(w=0.68, h=0.68, color=HOST_C, corner=0.14, stroke=2.4, opacity=0.88,
              stroke_color=None, marked=False, dot_r=0.085):
    """A single rounded schematic cell, optionally carrying the nuclear marker dot."""
    sc = stroke_color if stroke_color is not None else color
    body = RoundedRectangle(width=w, height=h, corner_radius=corner,
                            fill_color=color, fill_opacity=opacity,
                            stroke_color=sc, stroke_width=stroke)
    body.layout_ok = True
    if marked:
        d = make_marker_dot(radius=dot_r).move_to(body.get_center())
        g = VGroup(body, d)
        g.body = body
        g.dot = d
        return g
    g = VGroup(body)
    g.body = body
    g.dot = None
    return g


def make_tissue_sheet(rows=5, cols=7, cell_w=0.86, cell_h=0.80, gap=0.07,
                      patch_cells=(), marked_patch=False, corner=0.16,
                      host_color=HOST_C, donor_color=DONOR_C,
                      host_stroke_w=2.4, host_corner=None):
    """Grid of rounded host cells with selected (r, c) indices as donor patch cells."""
    hc = corner if host_corner is None else host_corner
    patch_set = set(patch_cells)
    host_grp = VGroup()
    donor_grp = VGroup()
    all_cells = {}
    for r in range(rows):
        for c in range(cols):
            x = (c - (cols - 1) / 2.0) * (cell_w + gap)
            y = ((rows - 1) / 2.0 - r) * (cell_h + gap)
            if (r, c) in patch_set:
                cell = make_cell(cell_w, cell_h, color=donor_color, corner=0.08,
                                 stroke=2.8, stroke_color="#7FE8EE", opacity=0.92,
                                 marked=marked_patch, dot_r=min(cell_w, cell_h) * 0.14)
                cell.move_to([x, y, 0])
                donor_grp.add(cell)
            else:
                cell = make_cell(cell_w, cell_h, color=host_color, corner=hc,
                                 stroke=host_stroke_w, stroke_color="#F0A56B", opacity=0.80,
                                 marked=False)
                cell.move_to([x, y, 0])
                host_grp.add(cell)
            all_cells[(r, c)] = cell
    sheet = VGroup(host_grp, donor_grp)
    sheet.host = host_grp
    sheet.donor = donor_grp
    sheet.cells = all_cells
    return sheet


def wave_arc_burst(center, direction="in", color=SIGNAL_C, n_dirs=4, r_start=1.35, r_end=0.85,
                   stroke=4.0, angles=None):
    """Group of GOLD arcs around `center` for directional signal wave animations."""
    if angles is None:
        angles = [k * TAU / n_dirs for k in range(n_dirs)]
    arcs = VGroup()
    for a in angles:
        arc = Arc(radius=r_start, start_angle=a - 0.35, angle=0.70,
                  arc_center=center, color=color, stroke_width=stroke)
        arc.set_cap_style(CapStyleType.ROUND)
        arc.layout_ok = True
        arcs.add(arc)
    return arcs


def animate_waves(scene, center, direction="in", n_dirs=4, r_outer=1.65, r_inner=0.92,
                  color=SIGNAL_C, run_time=0.9, angles=None, stroke=4.2):
    """One clean directional wave pulse (inward or outward) without decorative clutter."""
    r0, r1 = (r_outer, r_inner) if direction == "in" else (r_inner, r_outer)
    arcs = wave_arc_burst(center, direction, color=color, n_dirs=n_dirs, r_start=r0, stroke=stroke, angles=angles)
    arcs.set_opacity(0.95)
    scale_factor = r1 / r0
    scene.add(arcs)
    scene.play(
        arcs.animate.scale(scale_factor, about_point=center).set_opacity(0.05),
        run_time=run_time,
        rate_func=linear,
    )
    scene.remove(arcs)


def make_signal_arrows(center, direction="in", color=SIGNAL_C, r_outer=2.25, r_inner=1.18,
                       stroke=5.0, angles=None, tip_len=0.22):
    """Directional GOLD arrows with clear arrowheads pointing inward or outward."""
    if angles is None:
        angles = [0, PI / 2, PI, 3 * PI / 2]
    c = np.array(center, dtype=float)
    arrs = VGroup()
    for a in angles:
        u = np.array([np.cos(a), np.sin(a), 0.0])
        p_out = c + r_outer * u
        p_in = c + r_inner * u
        start, end = (p_out, p_in) if direction == "in" else (p_in, p_out)
        arr = Arrow(start, end, buff=0.0, color=color, stroke_width=stroke,
                    tip_length=tip_len, max_tip_length_to_length_ratio=0.45)
        arr.layout_ok = True
        arrs.add(arr)
    return arrs


def make_counted_arch_slice(center=(-2.55, 0.25, 0), scale=1.0, show_bracket=True,
                            show_counts=True, show_bar_labels=False, filled=True,
                            neutral=False, distinct_rows=False, show_count_label=False):
    """Shared builder for s07/s08/s09 (and base for s06):
    A thin cross-section with a domed arch containing EXACTLY 30 counted cells:
      3 dotted TEAL donor cells at the base + 27 undotted AMBER host cells filling the arch.
    Ratio: 3 / 30 = 1/10 = 120 / 1,200 = 10% donor, 90% host.
    """
    c = np.array(center, dtype=float)
    base_cells = VGroup()
    arch_donor = VGroup()
    arch_host = VGroup()

    cw, ch, gap = 0.44 * scale, 0.42 * scale, 0.055 * scale
    dx, dy = cw + gap, ch + gap

    # Flanking host base strip (outside the counted bracket) — 2 cells left, 2 right
    for side in (-1, 1):
        for k in range(2):
            bx = c[0] + side * (5.0 + k) * dx
            by = c[1] - 1.5 * dy
            fl = make_cell(cw, ch, color=HOST_C if filled else BG, corner=0.10 * scale,
                           stroke=2.0, stroke_color="#F0A56B" if filled else NEUTRAL_C,
                           opacity=0.62 if filled else 0.0)
            fl.move_to([bx, by, 0])
            base_cells.add(fl)

    if distinct_rows:
        # Strictly tapering dome: every row has a distinct count (9 + 8 + 6 + 4 + 3 = 30)
        row_specs = [
            (0, 9, [3, 4, 5]),   # 3 donor centered + 6 host
            (1, 8, []),          # 8 host
            (2, 6, []),          # 6 host
            (3, 4, []),          # 4 host
            (4, 3, []),          # 3 host top cap  (9+8+6+4+3 = 30)
        ]
    else:
        row_specs = [
            (0, 9, [3, 4, 5]),   # 3 donor centered + 6 host
            (1, 7, []),          # 7 host
            (2, 7, []),          # 7 host
            (3, 5, []),          # 5 host
            (4, 2, []),          # 2 host top cap  (9+7+7+5+2 = 30!)
        ]
    donor_pts = []
    host_pts = []
    all_counted = VGroup()
    for r, count, d_cols in row_specs:
        for col in range(count):
            px = c[0] + (col - (count - 1) / 2.0) * dx
            py = c[1] + (r - 1.5) * dy
            is_d = col in d_cols
            if neutral:
                cell = make_cell(cw, ch, color=BG, corner=0.10 * scale,
                                 stroke=2.2, stroke_color=NEUTRAL_C, opacity=0.0, marked=False)
            elif is_d:
                cell = make_cell(cw, ch, color=DONOR_C, corner=0.07 * scale,
                                 stroke=2.5, stroke_color="#7FE8EE", opacity=0.95,
                                 marked=True, dot_r=0.085 * scale)
                donor_pts.append(np.array([px, py, 0]))
            else:
                cell = make_cell(cw, ch, color=HOST_C, corner=0.11 * scale,
                                 stroke=2.0, stroke_color="#F0A56B", opacity=0.86, marked=False)
                host_pts.append(np.array([px, py, 0]))
            cell.move_to([px, py, 0])
            all_counted.add(cell)
            if is_d:
                arch_donor.add(cell)
            else:
                arch_host.add(cell)

    grp = VGroup(base_cells, all_counted)
    grp.base = base_cells
    grp.counted = all_counted
    grp.donor = arch_donor
    grp.host = arch_host
    grp.donor_pts = donor_pts
    grp.host_pts = host_pts

    if show_bracket:
        b_left = all_counted.get_left()[0] - 0.14 * scale
        b_right = all_counted.get_right()[0] + 0.14 * scale
        b_top = all_counted.get_top()[1] + 0.14 * scale
        b_bot = all_counted.get_bottom()[1] - 0.14 * scale
        br_l = VMobject(stroke_color=TEXT, stroke_width=2.6).set_points_as_corners([
            [b_left + 0.16, b_top, 0], [b_left, b_top, 0],
            [b_left, b_bot, 0], [b_left + 0.16, b_bot, 0],
        ])
        br_r = VMobject(stroke_color=TEXT, stroke_width=2.6).set_points_as_corners([
            [b_right - 0.16, b_top, 0], [b_right, b_top, 0],
            [b_right, b_bot, 0], [b_right - 0.16, b_bot, 0],
        ])
        bracket = VGroup(br_l, br_r)
        for bm in bracket:
            bm.layout_ok = True
        grp.bracket = bracket
        grp.add(bracket)
        if show_count_label:
            cnt_lbl = T("sample, 1 in 10 drawn", size=22, color=TEXT, weight=BOLD)
            cnt_lbl.move_to([c[0], b_top + 0.24 * scale, 0])
            grp.count_label = cnt_lbl
            grp.add(cnt_lbl)
    return grp


def make_proportion_bar(center=(-2.55, -2.55, 0), width=4.6, height=0.46, frac_donor=0.10):
    """Plain horizontal proportion bar: 10% TEAL segment + 90% AMBER segment."""
    c = np.array(center, dtype=float)
    w_d = width * frac_donor
    w_h = width - w_d
    x0 = c[0] - width / 2.0
    seg_d = Rectangle(width=w_d, height=height, fill_color=DONOR_C, fill_opacity=0.95,
                      stroke_color="#7FE8EE", stroke_width=2.0).move_to([x0 + w_d / 2.0, c[1], 0])
    seg_h = Rectangle(width=w_h, height=height, fill_color=HOST_C, fill_opacity=0.90,
                      stroke_color="#F0A56B", stroke_width=2.0).move_to([x0 + w_d + w_h / 2.0, c[1], 0])
    seg_d.layout_ok = True
    seg_h.layout_ok = True
    bar = VGroup(seg_d, seg_h)
    bar.donor_seg = seg_d
    bar.host_seg = seg_h
    return bar


def predict_backdrop():
    """Exact picture held across s07_col_predict, s08_pause, and s09_col_answer."""
    sl = make_counted_arch_slice(center=(-2.65, 0.22, 0), scale=1.0, show_bracket=True, filled=True,
                                 distinct_rows=True, show_count_label=True)
    # Two counter chips above/below slice, aligned neatly
    c_marked = boxed_label("120 marked", color=DONOR_C, size=26, pad=0.18, fill_opacity=0.18)
    c_total = boxed_label("1,200 total", color=TEXT, size=26, pad=0.18, fill_opacity=0.12)
    chips = VGroup(c_marked, c_total).arrange(RIGHT, buff=0.35).move_to([-2.65, -1.78, 0])
    bar = make_proportion_bar(center=(-2.65, -2.62, 0), width=4.6, height=0.46, frac_donor=120 / 1200)
    tag = scope_tag("schematic")
    g = VGroup(sl, chips, bar, tag)
    g.slice = sl
    g.c_marked = c_marked
    g.c_total = c_total
    g.bar = bar
    g.tag = tag
    return g


# ------------------------------------------------------------------------------
# S00: Hook (with opening Grade 7 badge fading in per fix list)
# ------------------------------------------------------------------------------
class S00Hook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        patch = [(1, 2), (1, 3), (1, 4), (2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (3, 4)]
        sheet = make_tissue_sheet(rows=5, cols=7, cell_w=0.92, cell_h=0.78, gap=0.075,
                                  patch_cells=patch, marked_patch=False, corner=0.16)
        sheet.move_to([0.25, -0.35, 0])
        tag = scope_tag("schematic")

        # Fade in the opening Grade 7 badge and show tissue sheet with gentle growth pulsing
        sheet.scale(0.90)
        self.add(sheet, tag)
        self.play(
            FadeIn(badge, run_time=0.55),
            sheet.animate.scale(1.0 / 0.90),
            run_time=1.8,
            rate_func=smooth,
        )

        # Gentle ambient growth pulsing across 0-5 s while narrator sets up the scene
        self.play(sheet.donor.animate.scale(1.08), sheet.host.animate.scale(1.02),
                  run_time=1.25, rate_func=there_and_back)
        self.play(sheet.donor.animate.scale(1.07), sheet.host.animate.scale(1.018),
                  run_time=1.25, rate_func=there_and_back)
        self.play(sheet.donor.animate.scale(1.06), sheet.host.animate.scale(1.015),
                  run_time=1.15, rate_func=there_and_back)

        # Cue: "inner plans"
        self.at("inner plans")
        q_in = boxed_label("?", color=DONOR_C, size=32, box=(0.58, 0.58), pad=0.08, fill_opacity=0.92)
        q_in.box.set_fill(BG, opacity=0.94)
        q_in.move_to(sheet.donor.get_center() + UP * 0.42)
        loop_arc = Arc(radius=0.28, start_angle=-0.4, angle=TAU * 0.80,
                       arc_center=sheet.donor.get_center() + DOWN * 0.36,
                       color=MARKER_C, stroke_width=4.0)
        loop_arc.add_tip(tip_length=0.15, tip_width=0.13)
        loop_arc.layout_ok = True
        self.play(FadeIn(q_in, scale=0.8), Create(loop_arc), run_time=0.75)

        # Cue: "outside signals" — unmistakable high-opacity inward GOLD signal waves & arrows
        self.at("outside signals")
        q_out = boxed_label("?", color=SIGNAL_C, size=32, box=(0.62, 0.62), pad=0.10, fill_opacity=0.92)
        q_out.box.set_fill(BG, opacity=0.95)
        q_out.move_to(sheet.donor.get_right() + RIGHT * 1.38 + UP * 0.62)

        dc = sheet.donor.get_center()
        in_arcs = wave_arc_burst(dc, direction="in", color=SIGNAL_C, n_dirs=4,
                                 r_start=2.12, stroke=6.0)
        in_arrs = make_signal_arrows(dc, direction="in", color=SIGNAL_C,
                                     r_outer=2.28, r_inner=1.32, stroke=5.5, tip_len=0.24)
        in_arcs.set_opacity(1.0)
        in_arrs.set_opacity(1.0)
        self.play(FadeIn(q_out, scale=0.8), FadeIn(in_arrs), FadeIn(in_arcs), run_time=0.45)
        # Keep waves crisp and bright (opacity >= 0.72) as they pulse inward from amber neighbors
        self.play(
            in_arcs.animate.scale(0.68, about_point=dc).set_opacity(0.75),
            in_arrs.animate.shift(ORIGIN).set_opacity(1.0),
            run_time=0.75,
            rate_func=smooth,
        )
        self.play(
            in_arcs.animate.scale(1.0 / 0.68, about_point=dc).set_opacity(0.95),
            run_time=0.55,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S01: Title Card
# ------------------------------------------------------------------------------
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Tissue Grafting and Transplantation"


# ------------------------------------------------------------------------------
# S02: Grade 7 Analogy
# ------------------------------------------------------------------------------
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Left soil box + right soil box
        soil_l = RoundedRectangle(width=3.6, height=1.8, corner_radius=0.18,
                                  fill_color=SOIL_OLD, fill_opacity=0.92,
                                  stroke_color=GREY, stroke_width=2.5).move_to([-3.2, -1.25, 0])
        soil_r = RoundedRectangle(width=3.6, height=1.8, corner_radius=0.18,
                                  fill_color=SOIL_NEW, fill_opacity=0.92,
                                  stroke_color=TEXT, stroke_width=2.5).move_to([3.2, -1.25, 0])
        soil_l.layout_ok = True
        soil_r.layout_ok = True

        # Geometric TEAL seedling
        stem = Line([0, 0, 0], [0, 1.35, 0], color=DONOR_C, stroke_width=7)
        leaf_l = Polygon([0, 0.95, 0], [-0.65, 1.45, 0], [-0.15, 1.55, 0],
                         fill_color=DONOR_C, fill_opacity=0.95, stroke_color="#7FE8EE", stroke_width=2)
        leaf_r = Polygon([0, 0.95, 0], [0.65, 1.45, 0], [0.15, 1.55, 0],
                         fill_color=DONOR_C, fill_opacity=0.95, stroke_color="#7FE8EE", stroke_width=2)
        root = VGroup(
            Line([0, 0, 0], [-0.28, -0.45, 0], color=DONOR_C, stroke_width=4),
            Line([0, 0, 0], [0.28, -0.45, 0], color=DONOR_C, stroke_width=4),
            Line([0, 0, 0], [0.0, -0.58, 0], color=DONOR_C, stroke_width=4),
        )
        seedling = VGroup(stem, leaf_l, leaf_r, root).move_to([-3.2, 0.15, 0])
        for m in seedling.family_members_with_points():
            m.layout_ok = True

        self.play(FadeIn(soil_l), FadeIn(soil_r), FadeIn(seedling), run_time=0.8)

        # Cue: "tissue grafting"
        self.at("tissue grafting")
        self.play(seedling.animate(path_arc=-0.65).move_to([3.2, 0.15, 0]), run_time=1.8, rate_func=smooth)

        # Cue: "cell patch" — morph soil boxes into carried tissue world
        self.at("cell patch")
        patch_cells = [(1, 2), (1, 3), (2, 2), (2, 3)]
        sheet = make_tissue_sheet(rows=4, cols=6, cell_w=0.98, cell_h=0.84, gap=0.08,
                                  patch_cells=patch_cells, marked_patch=False, corner=0.16)
        sheet.move_to([0.2, -0.35, 0])
        self.play(
            FadeOut(soil_l),
            FadeOut(soil_r),
            FadeOut(seedling),
            FadeIn(sheet.host),
            FadeIn(sheet.donor.copy().shift(LEFT * 2.5 + UP * 1.1)),
            run_time=0.01,
        )
        self.remove(self.mobjects[-1])
        # Start patch below-left, completely clear of the top-left Grade 7 badge
        patch_start = sheet.donor.copy().move_to([-3.2, -0.35, 0])
        self.add(patch_start)
        self.play(patch_start.animate(path_arc=0.25).move_to(sheet.donor.get_center()), run_time=1.4, rate_func=smooth)
        self.remove(patch_start)
        self.add(sheet.donor)

        # Outcome 1: "keeps its fate"
        self.at("keeps its fate")
        lbl1 = T("keeps its fate", size=30, color=DONOR_C, weight=BOLD).move_to([1.2, 2.35, 0])
        orig_donor = sheet.donor.copy()
        self.play(
            FadeIn(lbl1),
            sheet.donor.animate.stretch(1.12, dim=1).shift(UP * 0.05),
            run_time=1.2,
            rate_func=smooth,
        )
        self.wait(0.8)

        # Outcome 2: "changes" — clear outcome 1, persistent INWARD GOLD arrows, clear shape change
        self.at("changes")
        self.play(
            FadeOut(lbl1),
            Transform(sheet.donor, orig_donor.copy()),
            run_time=0.45,
        )
        lbl2 = T("neighbors signal in", size=30, color=SIGNAL_C, weight=BOLD).move_to([1.2, 2.35, 0])
        dc = sheet.donor.get_center()
        in_arrs = make_signal_arrows(dc, direction="in", color=SIGNAL_C,
                                     r_outer=2.05, r_inner=1.02, stroke=5.5, tip_len=0.24)
        self.play(FadeIn(lbl2), FadeIn(in_arrs), run_time=0.45)

        # Clearly reshape TEAL cells from crisp squares into soft rounded host-like shapes
        anims = []
        for c in sheet.donor:
            new_body = RoundedRectangle(width=c.body.width * 0.86, height=c.body.height * 0.86,
                                        corner_radius=0.34, fill_color=HOST_C, fill_opacity=0.80,
                                        stroke_color="#F0A56B", stroke_width=2.8)
            new_body.move_to(c.body.get_center())
            new_body.layout_ok = True
            anims.append(Transform(c.body, new_body))
        self.play(*anims, in_arrs.animate.scale(0.92, about_point=dc), run_time=1.0, rate_func=smooth)
        self.play(in_arrs.animate.scale(1.0 / 0.92, about_point=dc), run_time=0.65, rate_func=there_and_back)

        # Outcome 3: "redirects them" — clear outcome 2 & inward arrows, reset patch, persistent OUTWARD GOLD arrows
        self.at("redirects them")
        self.play(
            FadeOut(lbl2),
            FadeOut(in_arrs),
            Transform(sheet.donor, orig_donor.copy()),
            run_time=0.4,
        )
        lbl3 = T("signals out to neighbors", size=30, color=SIGNAL_C, weight=BOLD).move_to([1.2, 2.35, 0])
        out_arrs = make_signal_arrows(dc, direction="out", color=SIGNAL_C,
                                      r_outer=2.12, r_inner=1.02, stroke=5.5, tip_len=0.24)
        self.play(FadeIn(lbl3), FadeIn(out_arrs), run_time=0.45)
        # Adjacent host cells lift clearly into a raised new layer
        adj_keys = [(0, 2), (0, 3), (1, 1), (1, 4), (2, 1), (2, 4)]
        raise_anims = [sheet.cells[k].animate.shift(UP * 0.30).set_opacity(1.0) for k in adj_keys]
        self.play(*raise_anims, out_arrs.animate.scale(1.06, about_point=dc), run_time=0.85)
        self.finish()


# ------------------------------------------------------------------------------
# S03: High school — Donor & Host
# ------------------------------------------------------------------------------
class S03HsDonorHost(SpokenScene):
    def construct(self):
        # Start on Grade 7 so Hex hops up on "how does a"
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Left donor sheet (TEAL)
        donor_sheet = make_tissue_sheet(rows=3, cols=3, cell_w=0.82, cell_h=0.76, gap=0.07,
                                        patch_cells=[(r, c) for r in range(3) for c in range(3)],
                                        marked_patch=False)
        donor_sheet.move_to([-4.2, -0.35, 0])
        donor_lbl = T("donor", size=30, color=DONOR_C, weight=BOLD).next_to(donor_sheet, UP, buff=0.22)

        # Right host sheet (AMBER) with two open niches
        host_sheet = VGroup()
        host_cells = {}
        niche1 = (1, 1)
        niche2 = (1, 4)
        hw, hh, hg = 0.78, 0.74, 0.07
        for r in range(3):
            for c in range(6):
                x = 2.0 + (c - 2.5) * (hw + hg)
                y = -0.35 + (1.0 - r) * (hh + hg)
                if (r, c) in (niche1, niche2):
                    slot = RoundedRectangle(width=hw, height=hh, corner_radius=0.14,
                                            fill_color=BG, fill_opacity=0.6,
                                            stroke_color=GREY, stroke_width=2.2)
                    slot = DashedVMobject(slot, num_dashes=12)
                    slot.move_to([x, y, 0])
                    slot.layout_ok = True
                    host_cells[(r, c)] = slot
                    host_sheet.add(slot)
                else:
                    # Distinct shape around niche 2 (octagonal-ish sharper corners)
                    cr = 0.04 if c >= 3 else 0.24
                    hc = make_cell(hw, hh, color=HOST_C, corner=cr, stroke=2.4,
                                   stroke_color="#F0A56B", opacity=0.82)
                    hc.move_to([x, y, 0])
                    host_cells[(r, c)] = hc
                    host_sheet.add(hc)
        host_lbl = T("host", size=30, color=HOST_C, weight=BOLD).next_to(host_sheet, UP, buff=0.22)

        self.add(donor_sheet, donor_lbl, host_sheet, host_lbl)

        # Cue: "how does a" -> Hex hops Grade 7 -> High school
        self.at("how does a")
        badge_hop(self, badge, 1, run_time=0.6)

        # Cue: "move a small patch"
        self.at("move a small patch")
        patch_src = donor_sheet.cells[(1, 1)]
        moving_patch = make_cell(hw, hh, color=DONOR_C, corner=0.07, stroke=2.8,
                                 stroke_color="#7FE8EE", opacity=0.95)
        moving_patch.move_to(patch_src.get_center())
        # Leave empty hole in donor sheet
        hole = DashedVMobject(RoundedRectangle(width=0.82, height=0.76, corner_radius=0.08,
                                               stroke_color=DONOR_C, stroke_width=2.0), num_dashes=12)
        hole.move_to(patch_src.get_center())
        hole.layout_ok = True
        self.play(ReplacementTransform(patch_src, hole), run_time=0.25)
        self.add(moving_patch)
        self.play(moving_patch.animate(path_arc=-0.55).move_to(host_cells[niche1].get_center()),
                  run_time=1.3, rate_func=smooth)

        # Cue: "new spot" — lift cleanly and place into niche 2
        self.at("new spot")
        self.play(moving_patch.animate(path_arc=-0.75).move_to(host_cells[niche2].get_center()),
                  run_time=1.25, rate_func=smooth)
        animate_waves(self, host_cells[niche2].get_center(), direction="in", n_dirs=4,
                      r_outer=1.35, r_inner=0.62, color=SIGNAL_C, run_time=0.85)
        animate_waves(self, host_cells[niche2].get_center(), direction="in", n_dirs=4,
                      r_outer=1.35, r_inner=0.62, color=SIGNAL_C, run_time=0.85)

        # Cue: "different host age" — stage slider young -> older, host borders thicken
        self.at("different host age")
        sl_y = -2.35
        track = Line([0.2, sl_y, 0], [3.8, sl_y, 0], color=GREY, stroke_width=5)
        track.set_cap_style(CapStyleType.ROUND)
        lbl_young = T("young", size=24, color=TEXT).next_to(track, LEFT, buff=0.22)
        lbl_older = T("older", size=24, color=SIGNAL_C).next_to(track, RIGHT, buff=0.22)
        age_t = ValueTracker(0.0)
        knob = always_redraw(lambda: Dot(
            [0.2 + 3.6 * age_t.get_value(), sl_y, 0], radius=0.14,
            color=SIGNAL_C, stroke_color=TEXT, stroke_width=2.5,
        ))
        self.play(FadeIn(track), FadeIn(lbl_young), FadeIn(lbl_older), FadeIn(knob), run_time=0.55)

        border_anims = [
            cell.body.animate.set_stroke(width=5.8, color="#FFD09B")
            for k, cell in host_cells.items()
            if k not in (niche1, niche2)
        ]
        self.play(age_t.animate.set_value(1.0), *border_anims, run_time=2.6, rate_func=smooth)
        self.play(moving_patch.animate.shift(UP * 0.45), run_time=0.35)
        self.play(moving_patch.animate.shift(DOWN * 0.45), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------------------
# S04: High school — Heritable Marker & Thin Slices
# ------------------------------------------------------------------------------
class S04HsMarker(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Zoomed host sheet with inserted TEAL patch
        patch_cells = [(1, 2), (1, 3), (2, 2), (2, 3)]
        sheet = make_tissue_sheet(rows=4, cols=6, cell_w=0.92, cell_h=0.82, gap=0.08,
                                  patch_cells=patch_cells, marked_patch=False, corner=0.16)
        sheet.move_to([-0.2, -0.30, 0])
        self.add(sheet)

        # Cue: "soon blend in" — TEAL fades to matching AMBER
        self.at("soon blend in")
        blend_anims = [
            c.body.animate.set_fill(HOST_C, opacity=0.80).set_stroke("#F0A56B", width=2.4)
            for c in sheet.donor
        ]
        self.play(*blend_anims, run_time=1.4, rate_func=smooth)

        # Cue: "marker" — WHITE dark-ringed nuclear dots light up in donor cells
        self.at("marker")
        dots = VGroup(*[make_marker_dot(radius=0.115).move_to(c.get_center()) for c in sheet.donor])
        m_lbl = T("marker", size=28, color=MARKER_C, weight=BOLD).next_to(sheet, RIGHT, buff=0.35)
        m_lbl.shift(UP * 0.8)
        lead = Line(m_lbl.get_left() + LEFT * 0.08, dots[1].get_right() + RIGHT * 0.14,
                    color=MARKER_C, stroke_width=2.5)
        lead.layout_ok = True
        restore_anims = [
            c.body.animate.set_fill(DONOR_C, opacity=0.88).set_stroke("#7FE8EE", width=2.8)
            for c in sheet.donor
        ]
        self.play(FadeIn(dots, scale=0.3), *restore_anims, FadeIn(m_lbl), Create(lead), run_time=0.9)

        # Cue: "passes to every daughter" — 2 marked cells divide into 4 marked daughters
        self.at("passes to every daughter")
        self.play(FadeOut(m_lbl), FadeOut(lead), run_time=0.3)
        c_top_l, c_top_r = sheet.cells[(1, 2)], sheet.cells[(1, 3)]
        d_top_l, d_top_r = dots[0], dots[1]
        # Replace top 2 cells with 4 narrower half-cells side by side, each with a dot
        daughters = VGroup()
        for orig_c in (c_top_l, c_top_r):
            cx, cy = orig_c.get_center()[:2]
            for s in (-1, 1):
                dc = make_cell(0.43, 0.82, color=DONOR_C, corner=0.06, stroke=2.4,
                               stroke_color="#7FE8EE", opacity=0.92, marked=True, dot_r=0.095)
                dc.move_to([cx + s * 0.24, cy, 0])
                daughters.add(dc)
        self.play(
            FadeOut(c_top_l), FadeOut(c_top_r), FadeOut(d_top_l), FadeOut(d_top_r),
            FadeIn(daughters, scale=0.92),
            run_time=1.0,
        )
        sheet.donor.remove(c_top_l, c_top_r)
        self.remove(c_top_l, c_top_r, d_top_l, d_top_r)
        tissue_grp = VGroup(sheet, daughters, dots[2], dots[3])

        # Cue: "natural pigment" — side inset showing uneven speckle division
        self.at("natural pigment")
        self.play(tissue_grp.animate.scale(0.82).shift(LEFT * 2.15), run_time=0.65)
        inset_box = RoundedRectangle(width=4.3, height=3.6, corner_radius=0.18,
                                     fill_color=BG, fill_opacity=0.94,
                                     stroke_color=GREY, stroke_width=2.5).move_to([4.0, -0.30, 0])
        inset_title = T("pigment: uneven", size=26, color=TEXT, weight=BOLD).next_to(inset_box.get_top(), DOWN, buff=0.22)
        rng = np.random.default_rng(7)
        parent = Circle(radius=0.52, fill_color="#2D3642", fill_opacity=0.95, stroke_color=TEXT, stroke_width=2.4)
        parent.move_to([4.0, 0.40, 0])
        p_dots = VGroup(*[
            Dot(parent.get_center() + np.array([rng.uniform(-0.28, 0.28), rng.uniform(-0.28, 0.28), 0]),
                radius=0.062, color="#E0A060")
            for _ in range(9)
        ])
        d_left = Circle(radius=0.42, fill_color="#2D3642", fill_opacity=0.95, stroke_color=TEXT, stroke_width=2.2).move_to([3.05, -1.05, 0])
        d_right = Circle(radius=0.42, fill_color="#2D3642", fill_opacity=0.95, stroke_color=TEXT, stroke_width=2.2).move_to([4.95, -1.05, 0])
        dl_dots = VGroup(*[p_dots[i].copy() for i in range(7)])
        dr_dots = VGroup(*[p_dots[i].copy() for i in range(7, 9)])
        inset_arr_l = Arrow(parent.get_bottom() + LEFT * 0.15, d_left.get_top(), buff=0.08, color=GREY, stroke_width=2.5)
        inset_arr_r = Arrow(parent.get_bottom() + RIGHT * 0.15, d_right.get_top(), buff=0.08, color=GREY, stroke_width=2.5)
        for m in (inset_box, parent, d_left, d_right, inset_arr_l, inset_arr_r):
            m.layout_ok = True
        self.play(FadeIn(inset_box), FadeIn(inset_title), FadeIn(parent), FadeIn(p_dots), run_time=0.55)
        self.play(FadeIn(d_left), FadeIn(d_right), Create(inset_arr_l), Create(inset_arr_r), run_time=0.4)
        self.add(dl_dots, dr_dots)
        self.play(
            *[dl_dots[i].animate.move_to(d_left.get_center() + np.array([rng.uniform(-0.22, 0.22), rng.uniform(-0.22, 0.22), 0])) for i in range(7)],
            *[dr_dots[i].animate.move_to(d_right.get_center() + np.array([rng.uniform(-0.18, 0.18), rng.uniform(-0.18, 0.18), 0])) for i in range(2)],
            run_time=1.0,
        )

        # Cue: "after growth" — inset clears, tissue returns center & visibly divides/intermingles
        self.at("after growth")
        inset_all = VGroup(inset_box, inset_title, parent, p_dots, d_left, d_right,
                           dl_dots, dr_dots, inset_arr_l, inset_arr_r)
        self.play(
            FadeOut(inset_all),
            tissue_grp.animate.shift(RIGHT * 2.15).scale(1 / 0.82),
            run_time=0.55,
        )
        # Visible intermingling in row 2: donor cell (2,3) and host cell (2,4) swap positions
        # so row 2 becomes [AMBER, AMBER, TEAL*, AMBER, TEAL*, AMBER] — exact match for thin slice!
        c23, d23 = sheet.cells[(2, 3)], dots[3]
        c24 = sheet.cells[(2, 4)]
        pos_23 = c23.get_center().copy()
        pos_24 = c24.get_center().copy()
        self.play(
            c23.animate.move_to(pos_24),
            d23.animate.move_to(pos_24),
            c24.animate.move_to(pos_23),
            run_time=0.75,
            rate_func=smooth,
        )

        # Cue: "thin slices" — crisp white cutting plane slices row 2, extracted slice matches row 2 1-to-1
        self.at("thin slices")
        cut_y = pos_23[1]
        cut_line = Line([-3.4, cut_y, 0], [3.0, cut_y, 0], color=MARKER_C, stroke_width=5.5)
        cut_line.layout_ok = True
        self.play(Create(cut_line), run_time=0.5)
        # Exact 6-cell sequence matching row 2 after growth: [A, A, T*, A, T*, A]
        row2_is_donor = [False, False, True, False, True, False]
        slice_bar = VGroup(*[
            make_cell(0.84, 0.76, color=DONOR_C if is_d else HOST_C,
                      corner=0.08 if is_d else 0.16,
                      stroke=2.6, stroke_color="#7FE8EE" if is_d else "#F0A56B",
                      opacity=0.92, marked=is_d, dot_r=0.115)
            for is_d in row2_is_donor
        ]).arrange(RIGHT, buff=0.08).move_to([sheet.get_center()[0], cut_y, 0])
        slice_lbl = T("thin slice", size=28, color=TEXT, weight=BOLD).next_to(slice_bar, DOWN, buff=0.35)
        self.play(
            FadeOut(tissue_grp), FadeOut(cut_line),
            FadeIn(slice_bar, shift=DOWN * 0.18), FadeIn(slice_lbl),
            run_time=0.8,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S05: High school — Common Uses (quick, 3 labeled schematic icons)
# ------------------------------------------------------------------------------
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Left small carried patch emblem
        emblem = make_tissue_sheet(rows=3, cols=3, cell_w=0.46, cell_h=0.42, gap=0.05,
                                   patch_cells=[(1, 1)], marked_patch=True)
        emblem.move_to([-4.6, -0.35, 0])
        self.add(emblem)

        # 1. Surgeon: sterile patch + grid + scalpel silhouette
        g_grid = VGroup(*[
            Square(side_length=0.34, stroke_color=GREY, stroke_width=1.6, fill_color=HOST_C, fill_opacity=0.35)
            for _ in range(9)
        ]).arrange_in_grid(3, 3, buff=0.02)
        sterile = RoundedRectangle(width=0.68, height=0.68, corner_radius=0.08,
                                   fill_color=DONOR_C, fill_opacity=0.90,
                                   stroke_color=MARKER_C, stroke_width=2.2).move_to(g_grid.get_center() + UP * 0.45)
        scalpel = VGroup(
            Line([0, -0.45, 0], [0, 0.20, 0], color=TEXT, stroke_width=5),
            Polygon([-0.06, 0.20, 0], [0.06, 0.20, 0], [0.02, 0.65, 0],
                    fill_color=TEXT, fill_opacity=0.9, stroke_width=0),
        ).rotate(-0.45).next_to(g_grid, RIGHT, buff=0.18)
        icon1 = VGroup(g_grid, sterile, scalpel).move_to([-1.8, -0.15, 0])
        lbl1 = T("surgeon", size=26, color=TEXT, weight=BOLD).move_to([-1.8, -1.55, 0])

        # 2. Orchard grower: cut plant stem joining rooted stem with wrap band
        root_stem = Rectangle(width=0.28, height=0.85, fill_color=HOST_C, fill_opacity=0.9,
                              stroke_color="#F0A56B", stroke_width=2).move_to([0.95, -0.55, 0])
        roots = VGroup(
            Line([0.95, -0.97, 0], [0.65, -1.25, 0], color=HOST_C, stroke_width=3.5),
            Line([0.95, -0.97, 0], [1.25, -1.25, 0], color=HOST_C, stroke_width=3.5),
            Line([0.95, -0.97, 0], [0.95, -1.30, 0], color=HOST_C, stroke_width=3.5),
        )
        scion = Rectangle(width=0.26, height=0.78, fill_color=DONOR_C, fill_opacity=0.92,
                          stroke_color="#7FE8EE", stroke_width=2).move_to([0.95, 0.28, 0])
        leaf = Polygon([1.08, 0.45, 0], [1.55, 0.78, 0], [1.20, 0.85, 0],
                       fill_color=DONOR_C, fill_opacity=0.92, stroke_color="#7FE8EE", stroke_width=1.8)
        wrap = RoundedRectangle(width=0.46, height=0.26, corner_radius=0.06,
                                fill_color=SIGNAL_C, fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.5).move_to([0.95, -0.10, 0])
        icon2 = VGroup(root_stem, roots, scion, leaf, wrap).move_to([1.3, -0.25, 0])
        lbl2 = T("orchard grower", size=26, color=TEXT, weight=BOLD).move_to([1.3, -1.55, 0])

        # 3. Biologist: glass slide with thin TEAL-and-AMBER slice
        slide = RoundedRectangle(width=2.1, height=0.78, corner_radius=0.08,
                                 fill_color="#1D2A38", fill_opacity=0.9,
                                 stroke_color=TEXT, stroke_width=2.6)
        mini_slice = VGroup(*[
            Square(side_length=0.28, fill_color=DONOR_C if i == 2 else HOST_C,
                   fill_opacity=0.9, stroke_color=MARKER_C if i == 2 else "#F0A56B", stroke_width=1.4)
            for i in range(5)
        ]).arrange(RIGHT, buff=0.03).move_to(slide)
        dot_s = make_marker_dot(radius=0.055, ring_stroke=1.5).move_to(mini_slice[2])
        icon3 = VGroup(slide, mini_slice, dot_s).move_to([4.5, -0.25, 0])
        lbl3 = T("biologist", size=26, color=TEXT, weight=BOLD).move_to([4.5, -1.55, 0])

        for m in (icon1, icon2, icon3):
            for sub in m.family_members_with_points():
                sub.layout_ok = True

        self.play(emblem.animate.scale(0.88), run_time=0.6)

        self.at("surgeons")
        self.play(FadeIn(icon1, shift=UP * 0.2), FadeIn(lbl1), run_time=0.55)
        self.play(sterile.animate.move_to(g_grid.get_center()), run_time=0.75)

        self.at("orchard growers")
        self.play(FadeIn(icon2, shift=UP * 0.2), FadeIn(lbl2), run_time=0.55)
        self.play(wrap.animate.scale(1.12), rate_func=there_and_back, run_time=0.55)

        self.at("biologists")
        self.play(FadeIn(icon3, shift=RIGHT * 0.35), FadeIn(lbl3), run_time=0.65)
        self.play(icon3.animate.shift(UP * 0.12), rate_func=there_and_back, run_time=0.65)
        self.finish()


# ------------------------------------------------------------------------------
# S06: College — Readout & Induction
# ------------------------------------------------------------------------------
class S06ColReadout(SpokenScene):
    def construct(self):
        # Start on High school so Hex hops to College on "suppose a new"
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Neutral domed arch rising above the slice (no fill yet)
        arch = make_counted_arch_slice(center=(0.6, 1.05, 0), scale=0.80,
                                       show_bracket=False, filled=False, neutral=True)
        self.add(arch)

        self.at("suppose a new")
        badge_hop(self, badge, 2, run_time=0.6)
        self.play(arch.counted.animate.shift(UP * 0.18), run_time=1.0, rate_func=smooth)

        # Cue: "count cells" — crisp scan line sweeps horizontally across arch
        self.at("count cells")
        scan = Line([arch.get_left()[0] - 0.15, arch.get_bottom()[1] - 0.08, 0],
                    [arch.get_left()[0] - 0.15, arch.get_top()[1] + 0.08, 0],
                    color=DONOR_C, stroke_width=5)
        scan.layout_ok = True
        self.add(scan)
        # Real stained slice inset (own dark surround, cropped to its round field), right of the arch
        from PIL import Image as _PILImage
        _im = np.array(_PILImage.open("media/real_slice.png").convert("RGB"))[:, 290:1054]
        real = ImageMobject(_im).set_height(2.8).move_to([4.8, 0.6, 0])
        real_cap = T("what a stained\nslice looks like", size=28, color=TEXT).next_to(real, DOWN, buff=0.2)
        real.layout_ok = True
        self.play(scan.animate.move_to([arch.get_right()[0] + 0.15, arch.get_center()[1], 0]),
                  FadeIn(real), FadeIn(real_cap),
                  run_time=1.3, rate_func=linear)
        self.play(FadeOut(scan), run_time=0.25)
        self.at("mostly marked", lead=0.7)
        self.play(FadeOut(real), FadeOut(real_cap), run_time=0.45)

        # Two side-by-side compact thumbnails beneath
        # Left thumbnail: built itself (mostly marked TEAL)
        def mini_arch(all_donor=True, cx=-3.0, cy=-1.75):
            g = VGroup()
            r_specs = [(0, 5), (1, 5), (2, 3), (3, 1)]
            d_pts = []
            for r, cnt in r_specs:
                for col in range(cnt):
                    px = cx + (col - (cnt - 1) / 2.0) * 0.42
                    py = cy + (r - 1.5) * 0.36
                    if all_donor:
                        is_d = not (r == 0 and col in (0, 4))
                    else:
                        is_d = (r == 0 and col == 2)
                    c = make_cell(0.37, 0.32, color=DONOR_C if is_d else HOST_C,
                                  corner=0.05 if is_d else 0.08, stroke=1.8,
                                  stroke_color="#7FE8EE" if is_d else "#F0A56B",
                                  opacity=0.92, marked=is_d, dot_r=0.065)
                    c.move_to([px, py, 0])
                    if is_d:
                        d_pts.append(np.array([px, py, 0]))
                    g.add(c)
            g.donor_pts = d_pts
            return g

        thumb_l = mini_arch(all_donor=True, cx=-2.8, cy=-1.72)
        lbl_l = T("built itself", size=28, color=DONOR_C, weight=BOLD).next_to(thumb_l, DOWN, buff=0.22)

        thumb_r = mini_arch(all_donor=False, cx=2.8, cy=-1.72)
        lbl_r = T("induction", size=28, color=SIGNAL_C, weight=BOLD).next_to(thumb_r, DOWN, buff=0.22)

        self.at("mostly marked")
        self.play(FadeIn(thumb_l, shift=UP * 0.15), FadeIn(lbl_l), run_time=0.8)

        self.at("mostly unmarked")
        self.play(FadeIn(thumb_r, shift=UP * 0.15), run_time=0.65)
        origin = thumb_r.donor_pts[0]
        arrows = VGroup(*[
            Arrow(origin, origin + np.array([dx, dy, 0]), buff=0.14,
                  color=SIGNAL_C, stroke_width=3.8, max_tip_length_to_length_ratio=0.35)
            for dx, dy in [(-0.78, 0.52), (0.0, 0.92), (0.78, 0.52)]
        ])
        for a in arrows:
            a.layout_ok = True
        self.play(Create(arrows), run_time=0.85)

        self.at("induction")
        self.play(FadeIn(lbl_r, scale=1.08), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------------------
# S07: College — Predict
# ------------------------------------------------------------------------------
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        bd = predict_backdrop()
        # Reveal slice + bracket + tag immediately; counters and bar animate in on cues
        self.add(bd.slice, bd.tag)

        # Cue: "120" — live counter runs 0 -> 120
        self.at("120")
        n_m = ValueTracker(0)
        live_m_box = RoundedRectangle(width=2.25, height=0.68, corner_radius=0.12,
                                      fill_color=DONOR_C, fill_opacity=0.18,
                                      stroke_color=DONOR_C, stroke_width=2.5).move_to(bd.c_marked.get_center())
        live_m_txt = always_redraw(lambda: T(f"{int(round(n_m.get_value())):,} marked", size=26, color=DONOR_C).move_to(live_m_box))
        self.add(live_m_box, live_m_txt)
        self.play(n_m.animate.set_value(120), run_time=0.8, rate_func=smooth)

        # Cue: "1 200" (split as "1" ",200" in words.json)
        self.at("1 200")
        n_t = ValueTracker(0)
        live_t_box = RoundedRectangle(width=2.25, height=0.68, corner_radius=0.12,
                                      fill_color=TEXT, fill_opacity=0.12,
                                      stroke_color=TEXT, stroke_width=2.5).move_to(bd.c_total.get_center())
        live_t_txt = always_redraw(lambda: T(f"{int(round(n_t.get_value())):,} total", size=26, color=TEXT).move_to(live_t_box))
        self.add(live_t_box, live_t_txt)
        self.play(n_t.animate.set_value(1200), run_time=0.9, rate_func=smooth)

        # Plain horizontal proportion bar grows in (no % labels yet)
        self.play(GrowFromEdge(bd.bar.donor_seg, LEFT), GrowFromEdge(bd.bar.host_seg, LEFT), run_time=0.8)

        # Cue: "did the graft" — question card at right
        self.at("did the graft")
        q_txt = fit_text("Did the graft build it,\nor induce its host neighbors?",
                         max_w=4.8, size=32, color=SIGNAL_C, max_lines=3).move_to([3.35, 0.25, 0])
        q_box = RoundedRectangle(width=q_txt.width + 0.55, height=q_txt.height + 0.55,
                                 corner_radius=0.18, fill_color=BG, fill_opacity=0.92,
                                 stroke_color=SIGNAL_C, stroke_width=2.8).move_to(q_txt)
        self.play(FadeIn(q_box), FadeIn(q_txt), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------------------
# S08: Silent 4.5 s PredictPause (exact hold of s07, no level badge)
# ------------------------------------------------------------------------------
class S08Pause(NarratedScene):
    def construct(self):
        bd = predict_backdrop()
        self.add(bd)
        q_txt = fit_text("Did the graft build it,\nor induce its host neighbors?",
                         max_w=4.8, size=32, color=SIGNAL_C, max_lines=3).move_to([3.35, 0.25, 0])
        q_box = RoundedRectangle(width=q_txt.width + 0.55, height=q_txt.height + 0.55,
                                 corner_radius=0.18, fill_color=BG, fill_opacity=0.92,
                                 stroke_color=SIGNAL_C, stroke_width=2.8).move_to(q_txt)
        self.add(q_box, q_txt)
        ring, run = countdown(4.5, center=(3.35, -1.85, 0), radius=0.46, color=SIGNAL_C)
        self.add(ring)
        self.play(run)
        self.finish()


# ------------------------------------------------------------------------------
# S09: College — Answer (computed 120 / 1,200 = 10%, 100% - 10% = 90%)
# ------------------------------------------------------------------------------
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        bd = predict_backdrop()
        self.add(bd)

        q_txt = fit_text("Did the graft build it,\nor induce its host neighbors?",
                         max_w=4.8, size=32, color=SIGNAL_C, max_lines=3).move_to([3.35, 0.25, 0])
        q_box = RoundedRectangle(width=q_txt.width + 0.55, height=q_txt.height + 0.55,
                                 corner_radius=0.18, fill_color=BG, fill_opacity=0.92,
                                 stroke_color=SIGNAL_C, stroke_width=2.8).move_to(q_txt)
        self.add(q_box, q_txt)

        # Computed numbers from the lesson
        marked_n, total_n = 120, 1200
        donor_pct = int(round(100 * marked_n / total_n))   # 10
        host_pct = 100 - donor_pct                          # 90

        # Cue: "it induced them" — clear question, GOLD arrows outward from the 3 donor cells
        self.at("it induced them")
        self.play(FadeOut(q_box), FadeOut(q_txt), run_time=0.4)
        base_mid = np.mean(bd.slice.donor_pts, axis=0)
        sig_arrows = VGroup(*[
            Arrow(pt, pt + np.array([dx, 0.95, 0]), buff=0.14, color=SIGNAL_C,
                  stroke_width=4.0, max_tip_length_to_length_ratio=0.32)
            for pt, dx in zip(bd.slice.donor_pts, [-0.62, 0.0, 0.62])
        ])
        for a in sig_arrows:
            a.layout_ok = True
        self.play(Create(sig_arrows), run_time=0.9)

        # Cue: "divide marked"
        self.at("divide marked")
        eq1 = M("marked ÷ total", size=28, color=TEXT).move_to([1.15, 1.35, 0], aligned_edge=LEFT)
        self.play(FadeIn(eq1, shift=RIGHT * 0.15), run_time=0.55)

        # Cue: "120 divided"
        self.at("120 divided")
        eq2 = M(f"120 ÷ 1,200 = {donor_pct}% donor", size=28, color=DONOR_C).move_to([1.15, 0.55, 0], aligned_edge=LEFT)
        pct10 = M(f"{donor_pct}%", size=24, color=DONOR_C).move_to([bd.bar.donor_seg.get_center()[0], -3.18, 0])
        lead10 = Line(pct10.get_top() + UP * 0.04, bd.bar.donor_seg.get_bottom() + DOWN * 0.03,
                      color=DONOR_C, stroke_width=2.2)
        lead10.layout_ok = True
        self.play(FadeIn(eq2, shift=RIGHT * 0.15), FadeIn(pct10), Create(lead10), run_time=0.8)
        animate_waves(self, base_mid, direction="out", n_dirs=3,
                      r_outer=1.65, r_inner=0.65, color=SIGNAL_C, run_time=1.0,
                      angles=[PI * 0.25, PI * 0.50, PI * 0.75])
        animate_waves(self, base_mid, direction="out", n_dirs=3,
                      r_outer=1.65, r_inner=0.65, color=SIGNAL_C, run_time=1.0,
                      angles=[PI * 0.25, PI * 0.50, PI * 0.75])

        # Cue: "100"
        self.at("100")
        eq3 = M(f"100% − {donor_pct}% = {host_pct}% host", size=28, color=HOST_C).move_to([1.15, -0.25, 0], aligned_edge=LEFT)
        pct90 = M(f"{host_pct}%", size=26, color=TEXT).move_to(bd.bar.host_seg.get_center())
        pct90.layout_ok = True
        self.play(FadeIn(eq3, shift=RIGHT * 0.15), run_time=0.6)

        # Cue: "90"
        self.at("90")
        self.play(FadeIn(pct90, scale=1.1), run_time=0.5)

        # Cue: "redirected its neighbors"
        self.at("redirected its neighbors")
        ind_lbl = T("induction", size=34, color=SIGNAL_C, weight=BOLD).move_to([3.35, -1.55, 0])
        self.play(FadeIn(ind_lbl, scale=1.08), sig_arrows.animate.set_color("#FFE07A"), run_time=0.75)
        self.finish()


# ------------------------------------------------------------------------------
# S10: Graduate — Controls (control graft + marker swap)
# ------------------------------------------------------------------------------
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        tp = TwoPanel("control graft", "marker swap", colors=(DONOR_C, SIGNAL_C),
                      top=1.55, bottom=-3.05, gap=0.45, width=12.6, size=30)
        self.add(tp)

        # Left panel contents: TEAL sheet cut & replaced
        lc, _, _ = tp.area("left")
        cg_sheet = make_tissue_sheet(rows=3, cols=5, cell_w=0.76, cell_h=0.66, gap=0.07,
                                     patch_cells=[(r, c) for r in range(3) for c in range(5)],
                                     marked_patch=False)
        cg_sheet.move_to(lc + UP * 0.45)
        self.add(cg_sheet)

        # Right panel contents: donor + host strip with marker dots moving from donor -> host
        rc, _, _ = tp.area("right")
        swap_cells = VGroup()
        swap_dots = VGroup()
        for i in range(6):
            is_d = i < 2
            cell = make_cell(0.72, 0.72, color=DONOR_C if is_d else HOST_C,
                             corner=0.07 if is_d else 0.14, stroke=2.4,
                             stroke_color="#7FE8EE" if is_d else "#F0A56B", opacity=0.92)
            cell.move_to([rc[0] + (i - 2.5) * 0.80, rc[1] + 0.62, 0])
            swap_cells.add(cell)
            if is_d:
                swap_dots.add(make_marker_dot(radius=0.105).move_to(cell.get_center()))
        self.add(swap_cells, swap_dots)

        # Cue: "what could fool" -> Hex hops College -> Graduate
        self.at("what could fool")
        badge_hop(self, badge, 3, run_time=0.6)

        # Cue: "surgery wounds" — clear cut-out hole, bright CORAL wound flash, patch lifts up and returns
        self.at("surgery wounds")
        mid = cg_sheet.cells[(1, 2)]
        hole_pos = mid.get_center().copy()
        cut_hole = DashedVMobject(
            RoundedRectangle(width=0.76, height=0.66, corner_radius=0.08,
                             stroke_color=WOUND_C, stroke_width=3.6),
            num_dashes=12,
        ).move_to(hole_pos)
        cut_hole.layout_ok = True
        wound_glow = RoundedRectangle(width=0.88, height=0.78, corner_radius=0.10,
                                      fill_color=WOUND_C, fill_opacity=0.38,
                                      stroke_color=WOUND_C, stroke_width=6.0).move_to(hole_pos)
        wound_glow.layout_ok = True
        mid.set_z_index(10)
        self.add(cut_hole, wound_glow)
        self.bring_to_front(mid)
        self.play(
            mid.animate.shift(UP * 1.15).scale(1.12),
            wound_glow.animate.set_fill(opacity=0.52).set_stroke(width=7.5),
            run_time=0.65,
            rate_func=smooth,
        )
        self.wait(0.35)
        self.play(
            mid.animate.scale(1.0 / 1.12).move_to(hole_pos),
            wound_glow.animate.set_opacity(0.0),
            FadeOut(cut_hole),
            run_time=0.75,
            rate_func=smooth,
        )
        self.remove(wound_glow)

        # Cue: "grow normally" — GREEN check + flat normal layer
        self.at("grow normally")
        ok_bar = RoundedRectangle(width=3.6, height=0.38, corner_radius=0.08,
                                  fill_color=OK_C, fill_opacity=0.82,
                                  stroke_color=OK_C, stroke_width=2.5).move_to(lc + DOWN * 1.15)
        ok_lbl = T("normal layer", size=24, color=OK_C, weight=BOLD).next_to(ok_bar, DOWN, buff=0.14)
        self.play(FadeIn(ok_bar), FadeIn(ok_lbl), run_time=0.65)

        # Cue: "injury may" — toggle cleanly to CORAL dashed bulge "wound effect"
        self.at("injury may")
        self.play(FadeOut(ok_bar), FadeOut(ok_lbl), run_time=0.25)
        bulge = Arc(radius=1.15, start_angle=0.22 * PI, angle=0.56 * PI,
                    color=WOUND_C, stroke_width=4.5).move_to(lc + DOWN * 1.05)
        bulge = DashedVMobject(bulge, num_dashes=14)
        bulge.layout_ok = True
        w_lbl = T("wound effect", size=24, color=WOUND_C, weight=BOLD).next_to(bulge, DOWN, buff=0.14)
        self.play(FadeIn(bulge), FadeIn(w_lbl), run_time=0.45)

        # Cue: "swapping which" — WHITE dots move from donor cells onto host cells
        self.at("swapping which")
        host_dots = VGroup(*[make_marker_dot(radius=0.105).move_to(swap_cells[i].get_center()) for i in range(2, 6)])
        self.play(FadeOut(swap_dots), FadeIn(host_dots, scale=0.6), run_time=0.85)

        # Cue: "keep the" — GREEN steady 90% host bar
        self.at("keep the")
        bar_bg = Rectangle(width=4.0, height=0.38, fill_color=BG, fill_opacity=0.5,
                           stroke_color=GREY, stroke_width=2.0).move_to(rc + DOWN * 1.05)
        bar_ok = Rectangle(width=3.6, height=0.38, fill_color=OK_C, fill_opacity=0.88,
                           stroke_color=OK_C, stroke_width=2.2).align_to(bar_bg, LEFT).move_to(
                               [bar_bg.get_left()[0] + 1.8, bar_bg.get_center()[1], 0])
        lbl_90 = T("90% host", size=24, color=OK_C, weight=BOLD).next_to(bar_bg, DOWN, buff=0.14)
        bar_bg.layout_ok = True
        bar_ok.layout_ok = True
        self.play(FadeIn(bar_bg), GrowFromEdge(bar_ok, LEFT), FadeIn(lbl_90), run_time=0.7)

        # Cue: "marker itself" — toggle cleanly to shorter dashed CORAL bar "share shifted"
        self.at("marker itself")
        self.play(FadeOut(bar_ok), FadeOut(lbl_90), run_time=0.25)
        bar_bad = DashedVMobject(Rectangle(width=2.2, height=0.38, stroke_color=WOUND_C, stroke_width=3.5), num_dashes=18)
        bar_bad.move_to([bar_bg.get_left()[0] + 1.1, bar_bg.get_center()[1], 0])
        bar_bad.layout_ok = True
        lbl_sh = T("share shifted", size=24, color=WOUND_C, weight=BOLD).next_to(bar_bg, DOWN, buff=0.14)
        self.play(FadeIn(bar_bad), FadeIn(lbl_sh), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------------------
# S11: Graduate — Limits
# ------------------------------------------------------------------------------
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Comparison pair: grafted slice with cut-edge artifact vs smooth intact host
        graft_sl = make_tissue_sheet(rows=3, cols=5, cell_w=0.78, cell_h=0.68, gap=0.07,
                                     patch_cells=[(1, 2)], marked_patch=True)
        graft_sl.move_to([-3.0, -0.35, 0])
        # Distort one cut-edge cell slightly
        graft_sl.cells[(1, 3)].shift(UP * 0.28 + RIGHT * 0.10).rotate(0.18)
        ring = DashedVMobject(Circle(radius=0.58, color=WOUND_C, stroke_width=4.0), num_dashes=14)
        ring.move_to(graft_sl.cells[(1, 3)].get_center())
        ring.layout_ok = True
        art_lbl = T("artifact", size=26, color=WOUND_C, weight=BOLD).next_to(graft_sl, DOWN, buff=0.30)

        intact_sl = make_tissue_sheet(rows=3, cols=5, cell_w=0.78, cell_h=0.68, gap=0.07,
                                      patch_cells=[], marked_patch=False)
        intact_sl.move_to([3.0, -0.35, 0])
        int_lbl = T("intact host", size=26, color=HOST_C, weight=BOLD).next_to(intact_sl, DOWN, buff=0.30)

        self.add(graft_sl, intact_sl)

        self.at("moving tissue")
        self.play(Create(ring), FadeIn(art_lbl), FadeIn(int_lbl), run_time=0.85)
        self.play(ring.animate.rotate(PI / 4), run_time=1.8, rate_func=linear)
        self.play(ring.animate.rotate(PI / 4), run_time=1.8, rate_func=linear)

        # Cue: "many signals together" — clear comparison, zoom onto patch emitting 3 distinct GOLD waves
        self.at("many signals together")
        self.play(FadeOut(graft_sl), FadeOut(ring), FadeOut(art_lbl),
                  FadeOut(intact_sl), FadeOut(int_lbl), run_time=0.45)

        patch = make_cell(1.55, 1.35, color=DONOR_C, corner=0.14, stroke=3.5,
                          stroke_color="#7FE8EE", opacity=0.95, marked=True, dot_r=0.18)
        patch.move_to([0.0, -0.95, 0])
        arc_solid = Arc(radius=1.55, start_angle=0.22 * PI, angle=0.56 * PI,
                        arc_center=patch.get_center(), color=SIGNAL_C, stroke_width=5.0)
        arc_dash = DashedVMobject(Arc(radius=2.15, start_angle=0.20 * PI, angle=0.60 * PI,
                                      arc_center=patch.get_center(), color=SIGNAL_C, stroke_width=4.5), num_dashes=16)
        arc_dot = DashedVMobject(Arc(radius=2.75, start_angle=0.18 * PI, angle=0.64 * PI,
                                     arc_center=patch.get_center(), color=SIGNAL_C, stroke_width=4.0),
                                 num_dashes=26, dashed_ratio=0.30)
        for a in (arc_solid, arc_dash, arc_dot):
            a.layout_ok = True

        self.play(FadeIn(patch, scale=0.85), run_time=0.4)
        self.play(Create(arc_solid), Create(arc_dash), Create(arc_dot), run_time=1.0)

        # Cue: "cannot name" — '?' chip above waves
        self.at("cannot name")
        q_chip = boxed_label("?", color=SIGNAL_C, size=36, box=(0.76, 0.76), pad=0.12, fill_opacity=0.20)
        q_chip.move_to([0.0, 2.38, 0])
        self.play(FadeIn(q_chip, scale=0.8), run_time=0.5)

        # Cue: "labeling intact cells" — patch shrinks aside left, build verification icon 1
        self.at("labeling intact cells")
        waves_all = VGroup(patch, arc_solid, arc_dash, arc_dot)
        self.play(FadeOut(q_chip), waves_all.animate.scale(0.50).move_to([-4.2, -0.35, 0]), run_time=0.65)

        v1_sheet = make_tissue_sheet(rows=3, cols=4, cell_w=0.58, cell_h=0.52, gap=0.06,
                                     patch_cells=[], marked_patch=False).move_to([0.3, -0.15, 0])
        lit = v1_sheet.cells[(1, 1)]
        lit_dot = make_marker_dot(radius=0.11).move_to(lit.get_center())
        v1_lbl = T("label intact cells", size=24, color=TEXT, weight=BOLD).next_to(v1_sheet, DOWN, buff=0.26)
        self.play(FadeIn(v1_sheet), lit.body.animate.set_fill(DONOR_C, opacity=0.95).set_stroke(MARKER_C, width=3.0),
                  FadeIn(lit_dot, scale=0.4), FadeIn(v1_lbl), run_time=0.75)

        # Cue: "testing single signals" — icon 2: single drop emitting one solid GOLD arrow
        self.at("testing single signals")
        drop = Circle(radius=0.36, fill_color=SIGNAL_C, fill_opacity=0.92,
                      stroke_color=MARKER_C, stroke_width=2.5).move_to([4.1, -0.15, 0])
        one_arr = Arrow(drop.get_right() + RIGHT * 0.08, drop.get_right() + RIGHT * 1.15,
                        buff=0.05, color=SIGNAL_C, stroke_width=5.0)
        one_arr.layout_ok = True
        v2_lbl = T("single signal", size=24, color=SIGNAL_C, weight=BOLD).move_to([4.5, -1.25, 0])
        self.play(FadeIn(drop, scale=0.8), Create(one_arr), FadeIn(v2_lbl), run_time=0.75)
        self.finish()


# ------------------------------------------------------------------------------
# S12: Graduate — What the Method Enabled
# ------------------------------------------------------------------------------
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Left small emblem
        emblem = make_tissue_sheet(rows=3, cols=3, cell_w=0.46, cell_h=0.42, gap=0.05,
                                   patch_cells=[(1, 1)], marked_patch=True)
        emblem.move_to([-4.8, -0.35, 0])
        self.add(emblem)

        # 1. Embryonic organizers: curved tissue sheet + glowing GOLD center + twin arrows
        curve_sheet = Arc(radius=1.05, start_angle=PI * 0.15, angle=PI * 0.70,
                          color=HOST_C, stroke_width=14).move_to([-1.8, -0.15, 0])
        org_dot = Dot(curve_sheet.get_center() + DOWN * 0.02, radius=0.18, color=SIGNAL_C)
        org_arr_l = Arrow(org_dot.get_center(), org_dot.get_center() + np.array([-0.82, 0.35, 0]),
                          buff=0.18, color=SIGNAL_C, stroke_width=3.8)
        org_arr_r = Arrow(org_dot.get_center(), org_dot.get_center() + np.array([0.82, 0.35, 0]),
                          buff=0.18, color=SIGNAL_C, stroke_width=3.8)
        icon1 = VGroup(curve_sheet, org_dot, org_arr_l, org_arr_r)
        lbl1 = fit_text("embryonic\norganizers", max_w=2.4, size=24, color=TEXT, weight=BOLD).move_to([-1.8, -1.60, 0])

        # 2. Cell fate maps: color-coded strip + branching migration arrows
        strip_cols = [DONOR_C, HOST_C, SIGNAL_C, OK_C]
        strip = VGroup(*[
            Square(side_length=0.38, fill_color=sc, fill_opacity=0.92, stroke_color=TEXT, stroke_width=1.6)
            for sc in strip_cols
        ]).arrange(RIGHT, buff=0.04).move_to([1.3, -0.95, 0])
        mig = VGroup(*[
            Arrow(strip[i].get_top(), strip[i].get_top() + np.array([(i - 1.5) * 0.25, 0.85, 0]),
                  buff=0.08, color=strip_cols[i], stroke_width=3.2)
            for i in range(4)
        ])
        icon2 = VGroup(strip, mig)
        lbl2 = fit_text("cell fate\nmaps", max_w=2.2, size=24, color=TEXT, weight=BOLD).move_to([1.3, -1.60, 0])

        # 3. Daily rhythms: plain circular dial with ticks and sine wave (no numbers)
        dial_c = np.array([4.5, -0.25, 0])
        dial_ring = Circle(radius=0.88, stroke_color=TEXT, stroke_width=3.0, fill_color=BG, fill_opacity=0.7).move_to(dial_c)
        ticks = VGroup(*[
            Line(dial_c + 0.72 * np.array([np.cos(a), np.sin(a), 0]),
                 dial_c + 0.86 * np.array([np.cos(a), np.sin(a), 0]),
                 color=GREY, stroke_width=2.5)
            for a in np.linspace(0, TAU, 12, endpoint=False)
        ])
        sine = FunctionGraph(lambda x: 0.26 * np.sin(4.2 * x), x_range=[-0.62, 0.62],
                             color=SIGNAL_C, stroke_width=3.8).move_to(dial_c)
        icon3 = VGroup(dial_ring, ticks, sine)
        lbl3 = fit_text("daily\nrhythms", max_w=2.0, size=24, color=TEXT, weight=BOLD).move_to([4.5, -1.60, 0])

        for m in (icon1, icon2, icon3):
            for sub in m.family_members_with_points():
                sub.layout_ok = True

        self.play(emblem.animate.scale(0.9), run_time=0.8)
        animate_waves(self, emblem.get_center(), direction="out", n_dirs=4,
                      r_outer=1.35, r_inner=0.65, color=SIGNAL_C, run_time=0.9)

        self.at("embryonic organizers")
        self.play(FadeIn(icon1, shift=UP * 0.2), FadeIn(lbl1), run_time=0.7)

        self.at("cell fate maps")
        self.play(FadeIn(icon2, shift=UP * 0.2), FadeIn(lbl2), run_time=0.75)

        self.at("daily rhythms")
        self.play(FadeIn(icon3, shift=UP * 0.2), FadeIn(lbl3), run_time=0.75)
        self.play(sine.animate.scale(1.08), rate_func=there_and_back, run_time=0.55)
        self.finish()


# ------------------------------------------------------------------------------
# S13: Close — Full HopLadder + carried tissue sheet
# ------------------------------------------------------------------------------
class S13Close(SpokenScene):
    def construct(self):
        rungs = [{"level": lv} for lv in LEVEL_NAMES]
        lad = HopLadder(rungs, here=3, x=-5.65, y_bottom=-2.45, spacing=1.35,
                        text_w=6.2, hex_h=0.62, level_size=22, title_size=24, note_size=22)
        sheet = make_tissue_sheet(rows=4, cols=5, cell_w=0.72, cell_h=0.66, gap=0.06,
                                  patch_cells=[(1, 2), (2, 2)], marked_patch=True)
        sheet.move_to([3.95, -0.05, 0])
        tag = scope_tag("schematic")

        # Grow badge into full ladder immediately on scene entry
        self.add(sheet, tag)
        self.play(FadeIn(lad), run_time=0.35)

        # Rung 0: "move"
        self.at("move")
        self.play(FadeIn(lad.fill(0, RUNG_TITLES[0]), shift=RIGHT * 0.12), run_time=0.45)

        # Rung 1: "tissue"
        self.at("tissue")
        self.play(FadeIn(lad.fill(1, RUNG_TITLES[1]), shift=RIGHT * 0.12), run_time=0.45)

        # Rung 2: "new"
        self.at("new")
        self.play(FadeIn(lad.fill(2, RUNG_TITLES[2]), shift=RIGHT * 0.12), run_time=0.45)
        animate_waves(self, sheet.donor.get_center(), direction="out", n_dirs=4,
                      r_outer=1.95, r_inner=0.95, color=SIGNAL_C, run_time=0.75)

        # Rung 3: "you"
        self.at("you")
        self.play(FadeIn(lad.fill(3, RUNG_TITLES[3]), shift=RIGHT * 0.12), run_time=0.45)
        animate_waves(self, sheet.donor.get_center(), direction="out", n_dirs=4,
                      r_outer=1.95, r_inner=0.95, color=SIGNAL_C, run_time=0.75)
        self.finish()


# ------------------------------------------------------------------------------
# S14: End Card
# ------------------------------------------------------------------------------
class S14End(EndCard):
    LINE = "Move marked tissue somewhere new, and you learn who is giving the instructions."
