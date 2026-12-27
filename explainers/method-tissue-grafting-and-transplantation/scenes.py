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
    "Control grafts catch wound effects",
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


def make_color_key(items, size=24, swatch_size=0.28, buff=0.65, center=(0, -3.02, 0)):
    """Horizontal color swatch key (list of (color, label[, with_dot]))."""
    entries = VGroup()
    for item in items:
        col, text = item[0], item[1]
        with_dot = item[2] if len(item) > 2 else False
        sw = RoundedRectangle(width=swatch_size, height=swatch_size, corner_radius=0.06,
                              fill_color=col, fill_opacity=0.92, stroke_color=TEXT, stroke_width=1.6)
        sw.layout_ok = True
        if with_dot:
            dot = make_marker_dot(radius=swatch_size * 0.28, ring_stroke=1.8).move_to(sw)
            sw_grp = VGroup(sw, dot)
        else:
            sw_grp = VGroup(sw)
        lbl = T(text, size=size, color=TEXT, weight=BOLD)
        entry = VGroup(sw_grp, lbl).arrange(RIGHT, buff=0.14)
        entries.add(entry)
    entries.arrange(RIGHT, buff=buff).move_to(center)
    return entries


def make_stained_slice_plate():
    """Shared stained-slice microscopy readout for s07_col_predict, s08_pause, s09_col_answer.
    Uses media/plate_slice_bg.png as soft out-of-focus background haze.
    Left 55%: rounded 'close-up' frame with 30 organic polygonal stained cells
      (EXACTLY 3 marked donor cells at arch base + 27 unmarked host cells above).
    Right 45%: '120 marked' / '1,200 total' chips + plain 10%/90% proportion bar.
    """
    from PIL import Image as _PILImage
    im = np.array(_PILImage.open("media/plate_slice_bg.png").convert("RGB"))
    bg = ImageMobject(im)
    bg.set_width(config.frame_width + 0.08)
    if bg.height < config.frame_height + 0.08:
        bg.set_height(config.frame_height + 0.08)
    bg.move_to(ORIGIN)
    bg.set_z_index(-10)
    bg.layout_ok = True

    # Left 55% close-up frame — sits cleanly below the top-left College badge (y <= 1.65)
    frame_cx, frame_cy = -2.62, -0.70
    frame_w, frame_h = 7.15, 4.70
    frame_bg = RoundedRectangle(width=frame_w, height=frame_h, corner_radius=0.34,
                                fill_color="#0D151D", fill_opacity=0.62,
                                stroke_color="#53687C", stroke_width=2.6).move_to([frame_cx, frame_cy, 0])
    frame_bg.layout_ok = True
    closeup_lbl = T("close-up", size=24, color=TEXT, weight=BOLD).move_to(
        [frame_bg.get_center()[0], frame_bg.get_top()[1] - 0.30, 0]
    )
    slice_tag = T("schematic", size=22, color="#B8C4D0").move_to(
        [frame_bg.get_right()[0] - 0.88, frame_bg.get_bottom()[1] + 0.26, 0]
    )
    slice_tag.layout_ok = True

    # Organic polygonal arch of EXACTLY 30 cells: 9 + 8 + 6 + 4 + 3 = 30
    # 3 donor cells clustered at center of row 0 (arch base)
    rng = np.random.default_rng(7)
    row_specs = [
        (0, 9, {3, 4, 5}),  # 3 marked donor + 6 host base layer
        (1, 8, set()),
        (2, 6, set()),
        (3, 4, set()),
        (4, 3, set()),
    ]
    cw, ch = 0.56, 0.54
    dx, dy = 0.70, 0.68
    base_y = frame_cy - 1.44

    def organic_cell_poly(cx, cy, w, h, seed_idx):
        n_pts = 8
        pts = []
        for k in range(n_pts):
            ang = k * TAU / n_pts + 0.2
            rx = (w * 0.49) * (1.0 + rng.uniform(-0.05, 0.05))
            ry = (h * 0.49) * (1.0 + rng.uniform(-0.05, 0.05))
            # Slightly flatten base row bottom for tissue base layer look
            py = cy + ry * np.sin(ang)
            if seed_idx < 9 and np.sin(ang) < -0.5:
                py = cy - h * 0.46 + rng.uniform(-0.01, 0.01)
            px = cx + rx * np.cos(ang)
            pts.append([px, py, 0.0])
        poly = Polygon(*pts)
        poly.round_corners(radius=0.09)
        return poly

    cells_grp = VGroup()
    grain_grp = VGroup()
    nuclei_host = VGroup()
    nuclei_donor = VGroup()
    donor_pts = []
    idx = 0
    for r, count, d_cols in row_specs:
        for col in range(count):
            t_col = col - (count - 1) / 2.0
            cx = frame_cx + t_col * dx + rng.uniform(-0.015, 0.015)
            cy = base_y + r * dy + rng.uniform(-0.012, 0.012)
            is_donor = col in d_cols

            poly = organic_cell_poly(cx, cy, cw, ch, idx)
            if is_donor:
                poly.set_fill(DONOR_C, opacity=0.52)
                poly.set_stroke("#7FE8EE", width=2.2, opacity=0.90)
            else:
                # Slight organic shade variation in translucent amber cytoplasm
                op = rng.uniform(0.42, 0.56)
                poly.set_fill(HOST_C, opacity=op)
                poly.set_stroke("#E6A06B", width=1.9, opacity=0.82)
            poly.layout_ok = True
            cells_grp.add(poly)

            # Subtle histological grain speckles inside cytoplasm
            for _ in range(2):
                gx = cx + rng.uniform(-0.14, 0.14)
                gy = cy + rng.uniform(-0.14, 0.14)
                gd = Dot([gx, gy, 0], radius=0.022, color="#EED8C0" if not is_donor else "#B8F5F8")
                gd.set_opacity(rng.uniform(0.16, 0.26))
                gd.layout_ok = True
                grain_grp.add(gd)

            # Delicate inner membrane highlight arc
            hl = Arc(radius=0.18, start_angle=PI * 0.65, angle=PI * 0.55,
                     arc_center=[cx, cy, 0],
                     color="#C8F7FA" if is_donor else "#FAD0A8",
                     stroke_width=1.4).set_opacity(0.35)
            hl.layout_ok = True
            grain_grp.add(hl)

            # Oval stained nucleus
            angle = rng.uniform(-0.24, 0.24)
            if is_donor:
                nuc = Ellipse(width=0.26, height=0.19,
                              fill_color=MARKER_C, fill_opacity=1.0,
                              stroke_color=DARK_RING, stroke_width=3.0)
                nuc.rotate(angle).move_to([cx, cy, 0])
                nuc.layout_ok = True
                nuclei_donor.add(nuc)
                donor_pts.append(np.array([cx, cy, 0.0]))
            else:
                nuc = Ellipse(width=0.24, height=0.17,
                              fill_color="#1D2631", fill_opacity=0.88,
                              stroke_color="#4B5D70", stroke_width=1.5)
                nuc.rotate(angle).move_to([cx, cy, 0])
                nuc.layout_ok = True
                nuclei_host.add(nuc)
            idx += 1

    # Highlight rings (soft white pointer rings around the 3 donor nuclei)
    donor_rings = VGroup(*[
        Circle(radius=0.22, fill_opacity=0.0, stroke_color=MARKER_C, stroke_width=2.8)
        .move_to(pt)
        for pt in donor_pts
    ])
    for rn in donor_rings:
        rn.layout_ok = True

    slice_grp = VGroup(frame_bg, cells_grp, grain_grp, nuclei_host, nuclei_donor, closeup_lbl, slice_tag)
    slice_grp.frame_bg = frame_bg
    slice_grp.donor_nuclei = nuclei_donor
    slice_grp.donor_pts = donor_pts
    slice_grp.donor_rings = donor_rings
    slice_grp.arch_right = np.array([frame_cx + 2.45, base_y + 2.05, 0.0])

    # Right 45%: chips (top), proportion bar (middle)
    rx = 3.85
    c_marked = boxed_label("120 marked", color=DONOR_C, size=30, box=(3.4, 0.78), pad=0.16, fill_opacity=0.22)
    c_total = boxed_label("1,200 total", color=TEXT, size=30, box=(3.4, 0.78), pad=0.16, fill_opacity=0.12)
    c_marked.move_to([rx, 2.02, 0])
    c_total.move_to([rx, 1.04, 0])
    bar = make_proportion_bar(center=(rx, 0.02, 0), width=4.65, height=0.52, frac_donor=120 / 1200)

    out = VGroup(slice_grp, c_marked, c_total, bar)
    out.bg = bg
    out.slice = slice_grp
    out.c_marked = c_marked
    out.c_total = c_total
    out.bar = bar
    out.rx = rx
    return out


# ------------------------------------------------------------------------------
# S00: Hook (banner + Grade 7 badge + color key + inner plans / outside signals)
# ------------------------------------------------------------------------------
class S00Hook(SpokenScene):
    def construct(self):
        # Plain dark ground; banner fades in top center within first 0.5 s
        banner = T("Tissue Grafting and Transplantation", size=34, color=TEXT, weight=BOLD)
        banner.move_to([0.92, 2.75, 0])
        badge = level_badge(0)

        # Center schematic cross-section (~55-60% frame height)
        patch = [(1, 2), (1, 3), (1, 4), (2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (3, 4)]
        sheet = make_tissue_sheet(rows=5, cols=7, cell_w=0.90, cell_h=0.76, gap=0.075,
                                  patch_cells=patch, marked_patch=False, corner=0.16)
        sheet.move_to([0.0, -0.35, 0])
        tag = scope_tag("schematic")

        # Two-swatch horizontal color key centered just below the sheet from frame 1
        key = make_color_key([(DONOR_C, "donor patch"), (HOST_C, "host neighbors")],
                             size=26, swatch_size=0.30, buff=0.75, center=(0.0, -3.02, 0))

        self.add(sheet, key, tag)
        self.play(
            FadeIn(banner, run_time=0.45),
            FadeIn(badge, run_time=0.45),
            sheet.donor.animate.scale(1.06),
            sheet.host.animate.scale(1.018),
            run_time=1.35,
            rate_func=smooth,
        )
        # Gentle ambient growth pulsing until "inner plans"
        self.play(
            sheet.donor.animate.scale(1.0 / 1.06),
            sheet.host.animate.scale(1.0 / 1.018),
            run_time=1.6,
            rate_func=smooth,
        )
        self.play(
            sheet.donor.animate.scale(1.055),
            sheet.host.animate.scale(1.015),
            run_time=1.55,
            rate_func=there_and_back,
        )
        self.play(
            sheet.donor.animate.scale(1.045),
            sheet.host.animate.scale(1.012),
            run_time=1.45,
            rate_func=there_and_back,
        )

        # Cue: "inner plans" — small looping arrow wholly inside TEAL patch + label just above patch
        self.at("inner plans")
        dc = sheet.donor.get_center()
        loop_arc = Arc(radius=0.42, start_angle=-0.3, angle=TAU * 0.80,
                       arc_center=dc, color=MARKER_C, stroke_width=4.6)
        loop_arc.add_tip(tip_length=0.18, tip_width=0.15)
        loop_arc.layout_ok = True
        in_txt = T("inner plans", size=28, color=DONOR_C, weight=BOLD)
        in_box = RoundedRectangle(width=in_txt.width + 0.44, height=in_txt.height + 0.30,
                                  corner_radius=0.14, fill_color=BG, fill_opacity=0.95,
                                  stroke_color=DONOR_C, stroke_width=2.5).move_to(
            [dc[0], sheet.donor.get_top()[1] + 0.46, 0]
        )
        in_box.layout_ok = True
        in_txt.move_to(in_box)
        in_lbl = VGroup(in_box, in_txt)
        self.play(Create(loop_arc), FadeIn(in_lbl), run_time=0.55)
        self.play(Rotate(loop_arc, angle=PI / 3, about_point=dc), run_time=0.55, rate_func=smooth)

        # Cue: "outside signals" — clear inner loop, GOLD waves drift INWARD from AMBER host cells
        self.at("outside signals")
        self.play(FadeOut(loop_arc), FadeOut(in_lbl), run_time=0.20)
        out_txt = T("outside signals", size=28, color=SIGNAL_C, weight=BOLD)
        out_box = RoundedRectangle(width=out_txt.width + 0.44, height=out_txt.height + 0.30,
                                   corner_radius=0.14, fill_color=BG, fill_opacity=0.95,
                                   stroke_color=SIGNAL_C, stroke_width=2.5).move_to(
            [dc[0], sheet.donor.get_top()[1] + 0.46, 0]
        )
        out_box.layout_ok = True
        out_txt.move_to(out_box)
        out_lbl = VGroup(out_box, out_txt)
        in_arcs = wave_arc_burst(dc, direction="in", color=SIGNAL_C, n_dirs=4,
                                 r_start=2.35, stroke=6.0)
        in_arcs.set_opacity(1.0)
        self.play(FadeIn(out_lbl), FadeIn(in_arcs), run_time=0.35)
        self.play(
            in_arcs.animate.scale(0.62, about_point=dc).set_opacity(0.75),
            run_time=0.80,
            rate_func=linear,
        )
        self.play(
            in_arcs.animate.scale(1.0 / 0.62, about_point=dc).set_opacity(0.95),
            run_time=0.01,
        )
        self.play(
            in_arcs.animate.scale(0.62, about_point=dc).set_opacity(0.75),
            run_time=0.55,
            rate_func=linear,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S01: Title Card
# ------------------------------------------------------------------------------
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Tissue Grafting and Transplantation"


# ------------------------------------------------------------------------------
# S02: Grade 7 Analogy (pure tissue world, 3 outcomes leading spoken lines by 0.5 s)
# ------------------------------------------------------------------------------
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        key = make_color_key([(DONOR_C, "TEAL = donor"), (HOST_C, "AMBER = host")],
                             size=24, swatch_size=0.26, buff=0.65, center=(0.0, -3.05, 0))
        self.add(badge, tag, key)

        # Carried schematic tissue world: AMBER host sheet across center with open 2x2 niche
        patch_cells = [(1, 2), (1, 3), (2, 2), (2, 3)]
        sheet = make_tissue_sheet(rows=4, cols=6, cell_w=0.96, cell_h=0.80, gap=0.08,
                                  patch_cells=patch_cells, marked_patch=False, corner=0.16)
        sheet.move_to([0.35, -0.42, 0])
        niche_pos = sheet.donor.get_center().copy()
        niche_outline = DashedVMobject(
            RoundedRectangle(width=sheet.donor.width + 0.08, height=sheet.donor.height + 0.08,
                             corner_radius=0.14, stroke_color=GREY, stroke_width=2.4),
            num_dashes=18,
        ).move_to(niche_pos)
        niche_outline.layout_ok = True

        # Start compact TEAL patch off to the left (below Grade 7 badge)
        moving_patch = sheet.donor.copy().move_to([-4.55, -0.42, 0])
        self.add(sheet.host, niche_outline, moving_patch)

        # Lift cleanly from left and set down into open niche during opening line
        self.play(
            moving_patch.animate(path_arc=-0.45).move_to(niche_pos),
            run_time=1.85,
            rate_func=smooth,
        )
        self.play(FadeOut(niche_outline), run_time=0.25)
        self.remove(moving_patch)
        self.add(sheet.donor)
        orig_donor = sheet.donor.copy()
        orig_host = sheet.host.copy()
        dc = sheet.donor.get_center().copy()

        # Outcome 1 (begins 0.5 s before "If it stays the same")
        self.at("if it stays the same", lead=0.5)
        lbl1 = T("plan set inside", size=32, color=DONOR_C, weight=BOLD).move_to([0.85, 2.05, 0])
        self.play(
            FadeIn(lbl1),
            sheet.donor.animate.stretch(1.16, dim=1).shift(UP * 0.08),
            run_time=1.1,
            rate_func=smooth,
        )
        self.wait(1.6)
        self.play(
            FadeOut(lbl1),
            Transform(sheet.donor, orig_donor.copy()),
            run_time=0.35,
        )

        # Outcome 2 (begins 0.5 s before "If its fate changes")
        self.at("if its fate changes", lead=0.5)
        lbl2 = T("signaling in", size=32, color=SIGNAL_C, weight=BOLD).move_to([0.85, 2.05, 0])
        in_arcs = wave_arc_burst(dc, direction="in", color=SIGNAL_C, n_dirs=4, r_start=2.25, stroke=5.5)
        in_arrs = make_signal_arrows(dc, direction="in", color=SIGNAL_C,
                                     r_outer=2.20, r_inner=1.08, stroke=5.0, tip_len=0.22)
        self.play(FadeIn(lbl2), FadeIn(in_arrs), FadeIn(in_arcs), run_time=0.35)
        reshape_anims = []
        for c in sheet.donor:
            new_body = RoundedRectangle(width=c.body.width * 0.86, height=c.body.height * 0.86,
                                        corner_radius=0.36, fill_color=c.body.get_fill_color(),
                                        fill_opacity=c.body.get_fill_opacity(),
                                        stroke_color=c.body.get_stroke_color(), stroke_width=2.8)
            new_body.move_to(c.body.get_center())
            new_body.layout_ok = True
            reshape_anims.append(Transform(c.body, new_body))
        self.play(
            *reshape_anims,
            in_arcs.animate.scale(0.60, about_point=dc).set_opacity(0.65),
            run_time=1.1,
            rate_func=smooth,
        )
        self.play(
            in_arcs.animate.scale(1.0 / 0.60, about_point=dc).set_opacity(0.95),
            run_time=0.01,
        )
        self.play(
            in_arcs.animate.scale(0.60, about_point=dc).set_opacity(0.65),
            run_time=0.95,
            rate_func=linear,
        )
        self.play(
            FadeOut(lbl2), FadeOut(in_arrs), FadeOut(in_arcs),
            Transform(sheet.donor, orig_donor.copy()),
            run_time=0.35,
        )

        # Outcome 3 (begins 0.5 s before "If the neighbors change instead")
        self.at("if the neighbors change instead", lead=0.5)
        lbl3 = T("signaling out", size=32, color=SIGNAL_C, weight=BOLD).move_to([0.85, 2.05, 0])
        out_arrs = make_signal_arrows(dc, direction="out", color=SIGNAL_C,
                                      r_outer=2.22, r_inner=1.08, stroke=5.0, tip_len=0.22)
        out_arcs = wave_arc_burst(dc, direction="out", color=SIGNAL_C, n_dirs=4, r_start=1.15, stroke=5.5)
        self.play(FadeIn(lbl3), FadeIn(out_arrs), FadeIn(out_arcs), run_time=0.35)
        # Adjacent host cells reshape and rise into a stacked new layer above the sheet
        adj_keys = [(0, 2), (0, 3), (0, 1), (0, 4)]
        rise_anims = [
            sheet.cells[k].animate.shift(UP * 0.42).set_fill("#E68A3E", opacity=0.96).set_stroke(SIGNAL_C, width=3.2)
            for k in adj_keys
        ]
        self.play(
            *rise_anims,
            out_arcs.animate.scale(1.85, about_point=dc).set_opacity(0.60),
            run_time=1.2,
            rate_func=smooth,
        )
        self.play(
            out_arcs.animate.scale(1.0 / 1.85, about_point=dc).set_opacity(0.95),
            run_time=0.01,
        )
        self.play(
            out_arcs.animate.scale(1.85, about_point=dc).set_opacity(0.65),
            run_time=1.1,
            rate_func=linear,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S03: High school — Donor & Host (no host-age slider)
# ------------------------------------------------------------------------------
class S03HsDonorHost(SpokenScene):
    def construct(self):
        # Start on Grade 7 so Hex hops up on "how does a"
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Left third: TEAL donor sheet
        donor_sheet = make_tissue_sheet(rows=3, cols=3, cell_w=0.82, cell_h=0.76, gap=0.07,
                                        patch_cells=[(r, c) for r in range(3) for c in range(3)],
                                        marked_patch=False)
        donor_sheet.move_to([-4.35, -0.35, 0])
        donor_lbl = T("donor", size=30, color=DONOR_C, weight=BOLD).next_to(donor_sheet, UP, buff=0.26)

        # Right two-thirds: wider AMBER host sheet with two open niches
        host_sheet = VGroup()
        host_cells = {}
        niche1 = (1, 1)
        niche2 = (1, 4)
        hw, hh, hg = 0.86, 0.80, 0.08
        for r in range(3):
            for c in range(6):
                x = 1.95 + (c - 2.5) * (hw + hg)
                y = -0.35 + (1.0 - r) * (hh + hg)
                if (r, c) in (niche1, niche2):
                    slot = DashedVMobject(
                        RoundedRectangle(width=hw, height=hh, corner_radius=0.14,
                                         stroke_color=GREY, stroke_width=2.4),
                        num_dashes=14,
                    ).move_to([x, y, 0])
                    slot.layout_ok = True
                    host_cells[(r, c)] = slot
                    host_sheet.add(slot)
                else:
                    # Distinct cell shape around right-side niche 2 (crisp octagonal/square vs rounded)
                    cr = 0.03 if c >= 3 else 0.28
                    sc = "#FFD09B" if c >= 3 else "#F0A56B"
                    hc = make_cell(hw, hh, color=HOST_C, corner=cr, stroke=2.6,
                                   stroke_color=sc, opacity=0.84)
                    hc.move_to([x, y, 0])
                    host_cells[(r, c)] = hc
                    host_sheet.add(hc)
        host_lbl = T("host", size=30, color=HOST_C, weight=BOLD).move_to(
            [host_cells[(0, 1)].get_center()[0], host_sheet.get_top()[1] + 0.36, 0]
        )

        self.add(donor_sheet, donor_lbl, host_sheet, host_lbl)

        # Cue: "how does a" -> Hex hops Grade 7 -> High school
        self.at("how does a")
        badge_hop(self, badge, 1, run_time=0.6)

        # Cue: "take a small patch" — lift cleanly from donor, set down into niche 1
        self.at("take a small patch")
        patch_src = donor_sheet.cells[(1, 1)]
        moving_patch = make_cell(hw, hh, color=DONOR_C, corner=0.08, stroke=3.0,
                                 stroke_color="#7FE8EE", opacity=0.96)
        moving_patch.move_to(patch_src.get_center())
        hole = DashedVMobject(
            RoundedRectangle(width=0.82, height=0.76, corner_radius=0.08,
                             stroke_color=DONOR_C, stroke_width=2.2),
            num_dashes=12,
        ).move_to(patch_src.get_center())
        hole.layout_ok = True
        self.play(ReplacementTransform(patch_src, hole), run_time=0.25)
        self.add(moving_patch)
        self.play(moving_patch.animate.shift(UP * 0.85), run_time=0.35, rate_func=smooth)
        self.play(
            moving_patch.animate(path_arc=-0.45).move_to(host_cells[niche1].get_center() + UP * 0.85),
            run_time=1.0,
            rate_func=smooth,
        )
        self.play(moving_patch.animate.move_to(host_cells[niche1].get_center()), run_time=0.35, rate_func=smooth)

        # Cue: "new spot" — lift out of niche 1, set down in niche 2 with GOLD cues & "new neighbors" label
        self.at("new spot")
        new_lbl = T("new neighbors", size=28, color=SIGNAL_C, weight=BOLD).move_to(
            [host_cells[niche2].get_center()[0], host_sheet.get_top()[1] + 0.36, 0]
        )
        self.play(moving_patch.animate.shift(UP * 0.85), run_time=0.35, rate_func=smooth)
        self.play(
            moving_patch.animate(path_arc=-0.45).move_to(host_cells[niche2].get_center() + UP * 0.85),
            run_time=0.85,
            rate_func=smooth,
        )
        self.play(
            moving_patch.animate.move_to(host_cells[niche2].get_center()),
            FadeIn(new_lbl),
            run_time=0.35,
            rate_func=smooth,
        )
        n2c = host_cells[niche2].get_center()
        animate_waves(self, n2c, direction="in", n_dirs=4, r_outer=1.55, r_inner=0.68,
                      color=SIGNAL_C, run_time=0.95)
        animate_waves(self, n2c, direction="in", n_dirs=4, r_outer=1.55, r_inner=0.68,
                      color=SIGNAL_C, run_time=0.95)
        self.finish()


# ------------------------------------------------------------------------------
# S04: High school — Heritable Marker & Thin Slices (no pigment inset)
# ------------------------------------------------------------------------------
class S04HsMarker(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Zoomed AMBER host sheet with inserted TEAL patch
        patch_cells = [(1, 2), (1, 3), (2, 2), (2, 3)]
        sheet = make_tissue_sheet(rows=4, cols=6, cell_w=0.94, cell_h=0.84, gap=0.08,
                                  patch_cells=patch_cells, marked_patch=False, corner=0.16)
        sheet.move_to([-0.15, -0.25, 0])
        self.add(sheet)

        # Cue: "soon blend in" — TEAL fades to matching AMBER so boundary vanishes
        self.at("soon blend in")
        blend_anims = [
            c.body.animate.set_fill(HOST_C, opacity=0.80).set_stroke("#F0A56B", width=2.4)
            for c in sheet.donor
        ]
        self.play(*blend_anims, run_time=1.4, rate_func=smooth)

        # Cue: "marker" — WHITE dark-ringed nuclear dots light up, donor regains soft TEAL tint, legend appears
        self.at("marker")
        dots = VGroup(*[make_marker_dot(radius=0.125).move_to(c.get_center()) for c in sheet.donor])
        m_lbl = T("marker", size=28, color=MARKER_C, weight=BOLD).next_to(sheet, RIGHT, buff=0.45)
        m_lbl.shift(UP * 0.65)
        lead = Line(m_lbl.get_left() + LEFT * 0.08, dots[1].get_right() + RIGHT * 0.14,
                    color=MARKER_C, stroke_width=2.6)
        lead.layout_ok = True
        restore_anims = [
            c.body.animate.set_fill(DONOR_C, opacity=0.84).set_stroke("#7FE8EE", width=2.6)
            for c in sheet.donor
        ]
        legend = make_color_key(
            [(DONOR_C, "donor"), (HOST_C, "host"), (DONOR_C, "marker", True)],
            size=24, swatch_size=0.26, buff=0.55, center=(-0.15, -3.02, 0),
        )
        self.play(
            FadeIn(dots, scale=0.35),
            *restore_anims,
            FadeIn(m_lbl),
            Create(lead),
            FadeIn(legend),
            run_time=0.9,
        )

        # Cue: "passes to every daughter" — 2 marked donor cells divide cleanly into 4 marked daughters
        self.at("passes to every daughter")
        self.play(FadeOut(m_lbl), FadeOut(lead), run_time=0.25)
        c_top_l, c_top_r = sheet.cells[(1, 2)], sheet.cells[(1, 3)]
        d_top_l, d_top_r = dots[0], dots[1]
        daughters = VGroup()
        for orig_c in (c_top_l, c_top_r):
            cx, cy = orig_c.get_center()[:2]
            for s in (-1, 1):
                dc = make_cell(0.44, 0.84, color=DONOR_C, corner=0.06, stroke=2.4,
                               stroke_color="#7FE8EE", opacity=0.90, marked=True, dot_r=0.105)
                dc.move_to([cx + s * 0.25, cy, 0])
                daughters.add(dc)
        self.play(
            FadeOut(c_top_l), FadeOut(c_top_r), FadeOut(d_top_l), FadeOut(d_top_r),
            FadeIn(daughters, scale=0.90),
            run_time=1.0,
        )
        sheet.donor.remove(c_top_l, c_top_r)
        self.remove(c_top_l, c_top_r, d_top_l, d_top_r)
        tissue_grp = VGroup(sheet, daughters, dots[2], dots[3])

        # Cue: "after growth" — donor and host cells gently divide/intermingle
        self.at("after growth")
        c23, d23 = sheet.cells[(2, 3)], dots[3]
        c24 = sheet.cells[(2, 4)]
        pos_23 = c23.get_center().copy()
        pos_24 = c24.get_center().copy()
        # Also swap (1,1) host slightly inward while daughters spread gently
        self.play(
            c23.animate.move_to(pos_24),
            d23.animate.move_to(pos_24),
            c24.animate.move_to(pos_23),
            daughters[0].animate.shift(LEFT * 0.06 + UP * 0.04),
            daughters[3].animate.shift(RIGHT * 0.06 + UP * 0.04),
            run_time=0.85,
            rate_func=smooth,
        )

        # Cue: "thin slices" — crisp white cutting plane slices row 2, thin cross-section rotates forward
        self.at("thin slices")
        cut_y = pos_23[1]
        cut_line = Line([-3.45, cut_y, 0], [3.15, cut_y, 0], color=MARKER_C, stroke_width=6.0)
        cut_line.layout_ok = True
        self.play(Create(cut_line), run_time=0.45)

        row2_is_donor = [False, False, True, False, True, False]
        slice_bar = VGroup(*[
            make_cell(0.92, 0.86, color=DONOR_C if is_d else HOST_C,
                      corner=0.08 if is_d else 0.16,
                      stroke=2.6, stroke_color="#7FE8EE" if is_d else "#F0A56B",
                      opacity=0.92, marked=is_d, dot_r=0.125)
            for is_d in row2_is_donor
        ]).arrange(RIGHT, buff=0.08).move_to([sheet.get_center()[0], cut_y, 0])
        slice_bar.stretch(0.35, dim=1)
        slice_lbl = T("thin slice", size=28, color=TEXT, weight=BOLD).move_to([sheet.get_center()[0], -1.75, 0])
        self.play(
            FadeOut(tissue_grp), FadeOut(cut_line),
            FadeIn(slice_bar),
            run_time=0.35,
        )
        self.play(
            slice_bar.animate.stretch(1.0 / 0.35, dim=1).move_to([sheet.get_center()[0], -0.20, 0]),
            FadeIn(slice_lbl),
            run_time=0.65,
            rate_func=smooth,
        )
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
# S07: College — Predict (stained-slice plate, 30 cells, 1-2-3 rings, chips, bar, question)
# ------------------------------------------------------------------------------
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        bd = make_stained_slice_plate()
        self.add(bd.bg, bd.slice, badge)

        # Sequential white pointer rings + numerals '1', '2', '3' on spoken cues
        nums = VGroup()
        cues = [("one", 1, 0.10), ("two", 0, 0.05), ("three", 0, 0.05)]
        for i, (cue, nth, lead) in enumerate(cues):
            self.at(cue, lead=lead, nth=nth)
            pt = bd.slice.donor_pts[i]
            ring = bd.slice.donor_rings[i]
            num = T(str(i + 1), size=30, color=MARKER_C, weight=BOLD).move_to(pt + UP * 0.44)
            num_bg = RoundedRectangle(width=0.38, height=0.40, corner_radius=0.08,
                                      fill_color=BG, fill_opacity=0.88,
                                      stroke_color=MARKER_C, stroke_width=1.8).move_to(num)
            num_bg.layout_ok = True
            num_grp = VGroup(num_bg, num)
            nums.add(num_grp)
            self.play(FadeIn(ring, scale=1.25), FadeIn(num_grp, scale=0.8), run_time=0.18)

        # Fade numerals right after 'three', leaving soft highlight rings
        self.wait(0.55)
        self.play(FadeOut(nums), run_time=0.30)

        # Right 45%, top: '120 marked' on "120", '1,200 total' on "1200"
        self.at("120")
        self.play(FadeIn(bd.c_marked, shift=DOWN * 0.12), run_time=0.45)

        self.at("1200")
        self.play(FadeIn(bd.c_total, shift=DOWN * 0.12), run_time=0.45)
        # Plain horizontal proportion bar directly below chips (no % labels yet)
        self.play(
            GrowFromEdge(bd.bar.donor_seg, LEFT),
            GrowFromEdge(bd.bar.host_seg, LEFT),
            run_time=0.65,
        )

        # Right 45%, bottom: dark-framed question card
        self.at("did the graft")
        q_txt = fit_text("Did the graft build it,\nor induce its host neighbors?",
                         max_w=4.4, size=29, color=SIGNAL_C, max_lines=3).move_to([bd.rx, -1.72, 0])
        q_box = RoundedRectangle(width=q_txt.width + 0.50, height=q_txt.height + 0.46,
                                 corner_radius=0.18, fill_color="#0D151D", fill_opacity=0.92,
                                 stroke_color=SIGNAL_C, stroke_width=2.8).move_to(q_txt)
        self.play(FadeIn(q_box), FadeIn(q_txt), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------------------
# S08: Silent 4.5 s PredictPause (exact hold of s07 stained-slice frame)
# ------------------------------------------------------------------------------
class S08Pause(NarratedScene):
    def construct(self):
        bd = make_stained_slice_plate()
        self.add(bd.bg, bd.slice, bd.slice.donor_rings, bd.c_marked, bd.c_total, bd.bar)

        q_txt = fit_text("Did the graft build it,\nor induce its host neighbors?",
                         max_w=4.4, size=29, color=SIGNAL_C, max_lines=3).move_to([bd.rx, -1.72, 0])
        q_box = RoundedRectangle(width=q_txt.width + 0.50, height=q_txt.height + 0.46,
                                 corner_radius=0.18, fill_color="#0D151D", fill_opacity=0.92,
                                 stroke_color=SIGNAL_C, stroke_width=2.8).move_to(q_txt)
        self.add(q_box, q_txt)
        ring, run = countdown(4.5, center=(5.75, -2.95, 0), radius=0.40, color=SIGNAL_C)
        self.add(ring)
        self.play(run)
        self.finish()


# ------------------------------------------------------------------------------
# S09: College — Answer (stained-slice plate, GOLD arrows, exact math)
# ------------------------------------------------------------------------------
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        bd = make_stained_slice_plate()
        self.add(bd.bg, bd.slice, bd.slice.donor_rings, bd.c_marked, bd.c_total, bd.bar, badge)

        q_txt = fit_text("Did the graft build it,\nor induce its host neighbors?",
                         max_w=4.4, size=29, color=SIGNAL_C, max_lines=3).move_to([bd.rx, -1.72, 0])
        q_box = RoundedRectangle(width=q_txt.width + 0.50, height=q_txt.height + 0.46,
                                 corner_radius=0.18, fill_color="#0D151D", fill_opacity=0.92,
                                 stroke_color=SIGNAL_C, stroke_width=2.8).move_to(q_txt)
        self.add(q_box, q_txt)

        marked_n, total_n = 120, 1200
        donor_pct = int(round(100 * marked_n / total_n))  # 10
        host_pct = 100 - donor_pct                        # 90

        # Cue: "it induced them" — question fades, GOLD signal arrows outward from 3 donor nuclei
        self.at("it induced them")
        self.play(FadeOut(q_box), FadeOut(q_txt), run_time=0.35)
        sig_arrows = VGroup(*[
            Arrow(pt, pt + np.array([dx, 1.35, 0]), buff=0.18, color=SIGNAL_C,
                  stroke_width=4.6, max_tip_length_to_length_ratio=0.30)
            for pt, dx in zip(bd.slice.donor_pts, [-0.88, 0.0, 0.88])
        ])
        for a in sig_arrows:
            a.layout_ok = True
        self.play(Create(sig_arrows), run_time=0.85)

        # Cue: "divide marked"
        self.at("divide marked")
        eq1 = M("marked ÷ total", size=26, color=TEXT).move_to([1.25, -1.05, 0], aligned_edge=LEFT)
        self.play(FadeIn(eq1, shift=RIGHT * 0.12), run_time=0.50)

        # Cue: "120 divided"
        self.at("120 divided")
        eq2 = M(f"120 ÷ 1,200 = {donor_pct}% donor", size=26, color=DONOR_C).move_to(
            [1.25, -1.78, 0], aligned_edge=LEFT
        )
        pct10 = M(f"{donor_pct}%", size=24, color=DONOR_C).move_to(
            [bd.bar.donor_seg.get_center()[0] + 0.02, bd.bar.donor_seg.get_top()[1] + 0.42, 0]
        )
        lead10 = Line(pct10.get_bottom() + DOWN * 0.03, bd.bar.donor_seg.get_top() + UP * 0.02,
                      color=DONOR_C, stroke_width=2.2)
        lead10.layout_ok = True
        self.play(FadeIn(eq2, shift=RIGHT * 0.12), FadeIn(pct10), Create(lead10), run_time=0.75)

        # Subtle outward GOLD wave pulse during narration
        base_mid = np.mean(bd.slice.donor_pts, axis=0)
        animate_waves(self, base_mid, direction="out", n_dirs=3, r_outer=2.05, r_inner=0.78,
                      color=SIGNAL_C, run_time=1.05, angles=[PI * 0.25, PI * 0.50, PI * 0.75])
        animate_waves(self, base_mid, direction="out", n_dirs=3, r_outer=2.05, r_inner=0.78,
                      color=SIGNAL_C, run_time=1.05, angles=[PI * 0.25, PI * 0.50, PI * 0.75])

        # Cue: "100"
        self.at("100")
        eq3 = M(f"100% − {donor_pct}% = {host_pct}% host", size=26, color=HOST_C).move_to(
            [1.25, -2.52, 0], aligned_edge=LEFT
        )
        self.play(FadeIn(eq3, shift=RIGHT * 0.12), run_time=0.55)

        # Cue: "90"
        self.at("90")
        pct90 = M(f"{host_pct}%", size=26, color=TEXT).move_to(bd.bar.host_seg.get_center())
        pct90.layout_ok = True
        self.play(FadeIn(pct90, scale=1.12), run_time=0.45)

        # Cue: "redirected its neighbors" — bold "induction" glows beside AMBER host arch
        self.at("redirected its neighbors")
        ind_lbl = boxed_label("induction", color=SIGNAL_C, size=30, pad=0.14, fill_opacity=0.90)
        ind_lbl.box.set_fill("#0D151D", opacity=0.92)
        ind_lbl.move_to(bd.slice.arch_right + LEFT * 0.72 + UP * 0.65)
        self.play(
            FadeIn(ind_lbl, scale=1.08),
            sig_arrows.animate.set_color("#FFE07A"),
            run_time=0.65,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S10: Graduate — Controls (single spacious control graft panel)
# ------------------------------------------------------------------------------
class S10GradControls(SpokenScene):
    def construct(self):
        # Start on College so Hex hops to Graduate on "what could fool"
        badge = level_badge(2)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Single spacious centered schematic panel (~70% frame width)
        panel = RoundedRectangle(width=9.6, height=4.95, corner_radius=0.22,
                                 fill_color="#121A24", fill_opacity=0.72,
                                 stroke_color=DONOR_C, stroke_width=2.6).move_to([0.25, -0.42, 0])
        panel.layout_ok = True
        p_title = T("control graft", size=32, color=DONOR_C, weight=BOLD).move_to(
            [panel.get_center()[0], panel.get_top()[1] - 0.48, 0]
        )

        # Continuous flat TEAL donor sheet (no host sheet)
        sheet = make_tissue_sheet(rows=3, cols=5, cell_w=0.94, cell_h=0.80, gap=0.075,
                                  patch_cells=[(r, c) for r in range(3) for c in range(5)],
                                  marked_patch=False)
        sheet.move_to([panel.get_center()[0] - 0.85, panel.get_center()[1] - 0.25, 0])

        self.add(panel, p_title, sheet)

        # Cue: "what could fool" -> Hex hops College -> Graduate
        self.at("what could fool")
        badge_hop(self, badge, 3, run_time=0.6)

        # Cue: "surgery wounds" — central patch lifts straight up with brief CORAL wound flash
        self.at("surgery wounds")
        mid = sheet.cells[(1, 2)]
        hole_pos = mid.get_center().copy()
        cut_hole = DashedVMobject(
            RoundedRectangle(width=0.94, height=0.80, corner_radius=0.08,
                             stroke_color=WOUND_C, stroke_width=3.8),
            num_dashes=14,
        ).move_to(hole_pos)
        cut_hole.layout_ok = True
        wound_glow = RoundedRectangle(width=1.08, height=0.94, corner_radius=0.10,
                                      fill_color=WOUND_C, fill_opacity=0.45,
                                      stroke_color=WOUND_C, stroke_width=6.0).move_to(hole_pos)
        wound_glow.layout_ok = True
        mid.set_z_index(10)
        self.add(cut_hole, wound_glow)
        self.bring_to_front(mid)
        self.play(
            mid.animate.shift(UP * 1.32),
            wound_glow.animate.set_fill(opacity=0.58).set_stroke(width=7.5),
            run_time=0.70,
            rate_func=smooth,
        )
        self.play(wound_glow.animate.set_fill(opacity=0.30).set_stroke(width=4.5), run_time=0.45)

        # Cue: "return a patch" — patch lowers straight back into the exact same hole and closes neatly
        self.at("return a patch")
        self.play(
            mid.animate.move_to(hole_pos),
            wound_glow.animate.set_opacity(0.0),
            FadeOut(cut_hole),
            run_time=0.85,
            rate_func=smooth,
        )
        self.remove(wound_glow)

        # Cue: "grow normally" — bold GREEN checkmark + "pass: grows normally" at right of sheet
        self.at("grow normally")
        rx = sheet.get_right()[0] + 1.45
        ry = sheet.get_center()[1]
        chk = VMobject(stroke_color=OK_C, stroke_width=6.5).set_points_as_corners([
            [rx - 0.34, ry + 0.32, 0],
            [rx - 0.10, ry + 0.08, 0],
            [rx + 0.36, ry + 0.56, 0],
        ])
        chk.set_cap_style(CapStyleType.ROUND)
        chk.set_joint_type(LineJointType.ROUND)
        chk.layout_ok = True
        ok_lbl = T("pass:\ngrows normally", size=26, color=OK_C, weight=BOLD).move_to([rx, ry - 0.48, 0])
        self.play(Create(chk), FadeIn(ok_lbl), run_time=0.65)

        # Cue: "bulges abnormally" — clear GREEN, keep patch seated cleanly & grow dashed CORAL tissue bulge above cut site
        self.at("bulges abnormally")
        self.play(FadeOut(chk), FadeOut(ok_lbl), run_time=0.25)
        cut_mark = DashedVMobject(
            RoundedRectangle(width=0.94, height=0.80, corner_radius=0.08,
                             stroke_color=WOUND_C, stroke_width=3.6),
            num_dashes=16,
        ).move_to(hole_pos)
        cut_mark.layout_ok = True

        # Filled abnormal tissue bulge dome sitting flush on top edge of row 0 directly above the cut patch
        bx = hole_pos[0]
        by_top = sheet.get_top()[1]
        dome_fill = Polygon(
            [bx - 1.15, by_top - 0.02, 0],
            [bx - 0.85, by_top + 0.34, 0],
            [bx - 0.38, by_top + 0.62, 0],
            [bx,        by_top + 0.70, 0],
            [bx + 0.38, by_top + 0.62, 0],
            [bx + 0.85, by_top + 0.34, 0],
            [bx + 1.15, by_top - 0.02, 0],
            fill_color=WOUND_C, fill_opacity=0.30, stroke_width=0,
        )
        dome_fill.make_smooth()
        dome_fill.layout_ok = True
        dome_outline_raw = VMobject(stroke_color=WOUND_C, stroke_width=4.6)
        dome_outline_raw.set_points_smoothly([
            [bx - 1.15, by_top, 0],
            [bx - 0.85, by_top + 0.34, 0],
            [bx - 0.38, by_top + 0.62, 0],
            [bx,        by_top + 0.70, 0],
            [bx + 0.38, by_top + 0.62, 0],
            [bx + 0.85, by_top + 0.34, 0],
            [bx + 1.15, by_top, 0],
        ])
        dome_outline = DashedVMobject(dome_outline_raw, num_dashes=18)
        dome_outline.layout_ok = True

        # Three small swollen coral-tinted cell blobs inside the bulge dome
        swollen = VGroup(
            RoundedRectangle(width=0.52, height=0.30, corner_radius=0.14,
                             fill_color=WOUND_C, fill_opacity=0.52,
                             stroke_color=WOUND_C, stroke_width=2.0).move_to([bx - 0.38, by_top + 0.19, 0]),
            RoundedRectangle(width=0.52, height=0.30, corner_radius=0.14,
                             fill_color=WOUND_C, fill_opacity=0.52,
                             stroke_color=WOUND_C, stroke_width=2.0).move_to([bx + 0.38, by_top + 0.19, 0]),
            RoundedRectangle(width=0.50, height=0.28, corner_radius=0.13,
                             fill_color=WOUND_C, fill_opacity=0.60,
                             stroke_color="#FF9C9C", stroke_width=2.0).move_to([bx, by_top + 0.44, 0]),
        )
        for sw in swollen:
            sw.layout_ok = True

        bulge_grp = VGroup(dome_fill, swollen, dome_outline)
        fail_lbl = T("fail:\nwound effect", size=26, color=WOUND_C, weight=BOLD).move_to([rx, ry - 0.10, 0])
        self.play(
            FadeIn(cut_mark),
            GrowFromEdge(bulge_grp, DOWN),
            FadeIn(fail_lbl),
            run_time=0.60,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S11: Graduate — Limits (3 overlapping GOLD wave patterns + '?' + caption)
# ------------------------------------------------------------------------------
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Single centered schematic diagram: carried TEAL donor patch with WHITE nuclei in AMBER host sheet
        patch_cells = [(1, 2), (1, 3), (2, 2), (2, 3)]
        sheet = make_tissue_sheet(rows=4, cols=6, cell_w=0.92, cell_h=0.78, gap=0.075,
                                  patch_cells=patch_cells, marked_patch=True, corner=0.16)
        sheet.move_to([0.0, -0.35, 0])
        self.add(sheet)

        dc = sheet.donor.get_center()

        # Cue: "sends many signals together" — 3 distinct GOLD wave patterns overlapping outward
        self.at("sends many signals together")
        arc_solid = Arc(radius=1.18, start_angle=0.14 * PI, angle=0.72 * PI,
                        arc_center=dc, color=SIGNAL_C, stroke_width=5.6)
        arc_dash = DashedVMobject(
            Arc(radius=1.55, start_angle=0.12 * PI, angle=0.76 * PI,
                arc_center=dc, color=SIGNAL_C, stroke_width=5.0),
            num_dashes=16,
        )
        arc_dot = DashedVMobject(
            Arc(radius=1.92, start_angle=0.10 * PI, angle=0.80 * PI,
                arc_center=dc, color=SIGNAL_C, stroke_width=4.6),
            num_dashes=26, dashed_ratio=0.30,
        )
        for a in (arc_solid, arc_dash, arc_dot):
            a.layout_ok = True
        self.play(
            Create(arc_solid),
            Create(arc_dash),
            Create(arc_dot),
            run_time=0.95,
        )
        self.play(
            arc_solid.animate.scale(1.42, about_point=dc),
            arc_dash.animate.scale(1.26, about_point=dc),
            arc_dot.animate.scale(1.16, about_point=dc),
            run_time=1.15,
            rate_func=smooth,
        )

        # Cue: "cannot name one molecule" — bold white '?' chip + bottom caption "many signals at once"
        self.at("cannot name one molecule")
        q_chip = boxed_label("?", color=MARKER_C, size=40, box=(0.82, 0.82), pad=0.10, fill_opacity=0.90)
        q_chip.box.set_fill(BG, opacity=0.94)
        q_chip.move_to([dc[0], 2.48, 0])
        cap = T("many signals at once", size=32, color=SIGNAL_C, weight=BOLD).move_to([0.0, -3.02, 0])
        self.play(FadeIn(q_chip, scale=0.8), FadeIn(cap, shift=UP * 0.12), run_time=0.55)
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
        self.play(FadeIn(lad), run_time=0.30)

        # Four rung lines illuminate evenly bottom-to-top across the closing sentence
        self.play(FadeIn(lad.fill(0, RUNG_TITLES[0]), shift=RIGHT * 0.12), run_time=0.45)
        self.wait(0.60)
        self.play(FadeIn(lad.fill(1, RUNG_TITLES[1]), shift=RIGHT * 0.12), run_time=0.45)
        self.wait(0.60)
        self.play(FadeIn(lad.fill(2, RUNG_TITLES[2]), shift=RIGHT * 0.12), run_time=0.45)
        animate_waves(self, sheet.donor.get_center(), direction="out", n_dirs=4,
                      r_outer=1.95, r_inner=0.95, color=SIGNAL_C, run_time=0.60)
        self.play(FadeIn(lad.fill(3, RUNG_TITLES[3]), shift=RIGHT * 0.12), run_time=0.45)
        animate_waves(self, sheet.donor.get_center(), direction="out", n_dirs=4,
                      r_outer=1.95, r_inner=0.95, color=SIGNAL_C, run_time=0.60)
        self.finish()


# ------------------------------------------------------------------------------
# S14: End Card
# ------------------------------------------------------------------------------
class S14End(EndCard):
    LINE = "Move marked tissue somewhere new, and you learn who is giving the instructions."
