# ==============================================================================
# COLOUR MAP (one colour per concept, carried across the whole film)
#   BG           (#0f1117) : dark slate background
#   TEAL         (#3FB8C0) : individual study result (dots, bars, squares, assignment markers)
#   GOLD         (#D4A843) : combined result (diamond, weighted final grade, current ladder rung & label)
#   CORAL        (#E86A58) : problem with the evidence (offset, unpublished, missing report, overlap flag)
#   TEXT         (#E8EAF0) : labels, axes, reports, neutral brackets, checklists, ladder rails/rungs
#   SHEET_BG     (#1F2735) : filled slate surface for study/report sheets and forest plot row bands
#   SHEET_BORDER (#9AA5B8) : crisp outline for report sheets and neutral frames
#
# ONE WORLD CARRIED:
#   Two study report sheets ("Study A", "Study B") and one shared horizontal effect-size scale
#   with "No change" at x = -0.6 (Study A) and "Increase" at x = +2.6 (Study B, d = 3.2).
#   Bar half-widths: hw_A = d/2 = 1.6, hw_B = d/4 = 0.8 (exactly half as wide).
#   Weights (inverse variance): w_A : w_B = 1 : 4. Square areas match 1 : 4 (sides 0.42, 0.84).
#   Combined estimate (computed): x_D = -0.6 + 0.8*d = 1.96 (4/5 of the way to B).
#   Combined half-width (computed): hw_D = d / sqrt(20) = 0.7155.
#
# PER-SCENE MOTION PLAN (what changes, and what computes it):
#   s00_g7_hook      : Two large study sheets slide their TEAL result dots onto one shared scale;
#                      dashed guides converge to a GOLD '?' between them.
#   s01_title        : Standard TitleCard ("Methods Library" / "Meta-analysis and Systematic Review").
#   s02_g7_grade     : Assignment sheets ("Quiz", "Project") grow Project marker area 1->4 while a GOLD
#                      weighted-average marker slides to 4/5; sheets dissolve back into Study A/B with
#                      symmetric TEAL uncertainty bars growing to hw_A = 1.6, hw_B = 0.8.
#   s03_hs_review    : Hex hops to High school; sheets cover marks while Rules ticks lock in; one sweep
#                      passes through 3 separated sheets (matching A/B slide into place, off-topic slides
#                      away); quality check ticks; sheets settle side-by-side under "Systematic review".
#   s04_hs_effect    : Study sheets open into two separate axes that align horizontally and merge into
#                      one shared scale; a distance arrow grows from "No change" to B's dot ("effect size").
#   s05_hs_uses      : Study rows hold behind; three small labeled objects pop in and slide away one per
#                      clause (treatment+pill, contour map, questionnaire).
#   s06_col_plot     : Hex hops to College; rows expand into the full Forest plot; dots pulse in turn;
#                      TEAL bars grow symmetrically (A then B) to computed hw_A and hw_B; row bands
#                      highlight each width in turn; title reveals "Forest plot".
#   s07_col_weight   : TEAL dots morph to squares whose area grows to ratio 1:4 (sides 0.42, 0.84);
#                      formula builds beside rows; detached GOLD legend diamond grows with exact hw_D.
#   s08_col_predict  : Legend diamond clears; A and B bars/squares highlight on their claims; B's narrower
#                      bar thickens; question card "Closer to A or B?" enters with equal choices.
#   s09_pause        : Silent 4.5 s PredictPause holding plot, bars, squares, question, and countdown ring.
#   s10_col_answer   : Brackets compare A and B bar widths (1/2 width); 1:4 ratio highlights B's square;
#                      stacked weighted-average fraction builds; GOLD diamond draws at exact x_D = 1.96,
#                      hw_D = 0.7155; bracket marks 4/5 of the way from A to B.
#   s11_grad_bias    : Hex hops to Graduate; measurement inset plots 7 seeded repeat dots shifted from
#                      calibration line (CORAL offset); flips to checklist flagging Measurements; returns
#                      to plot and slides in hypothetical "Little change" sheet covered by CORAL "Unpublished".
#   s12_grad_checks  : "Completed studies" list flags unmatched entry CORAL "Report missing"; two mini
#                      sheets open showing CORAL "Sample 7" overlap; population tags & uncertainty band
#                      compare rows; small "schematic" inset shows two fixed Underlying effects; '?' by diamond.
#   s13_grad_enabled : Beside unchanged plot, three small labeled objects pop in and slide away one per
#                      clause (evidence report, climate graph, conservation guidelines).
#   s14_close        : Corner badge morphs into full HopLadder at frame left (here=3); four rungs fill in
#                      sequence on cues beside an unscaled right-side forest plot; emphasizes B then diamond.
#   s15_end          : Standard EndCard with exact take-home line.
# ==============================================================================

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder, fit_width

# Palette additions (distinct from TEAL and GOLD)
CORAL = "#E86A58"
SHEET_BG = "#1F2735"
SHEET_BORDER = "#9AA5B8"
BAND_BG = "#18202C"

# Shared mathematical geometry for the two-study forest plot (computed, not sketched)
X_A = -0.60                         # Study A sits at "No change"
D = 3.20                            # Distance from "No change" to Study B
X_B = X_A + D                       # +2.60 ("Increase" side)
HW_B = D / 4.0                      # 0.80 (one quarter of d)
HW_A = 2.0 * HW_B                   # 1.60 (twice B's half-width)
W_A = 1.0 / (HW_A ** 2)             # inverse-variance weight of A
W_B = 1.0 / (HW_B ** 2)             # inverse-variance weight of B (= 4 * W_A)
X_D = (W_A * X_A + W_B * X_B) / (W_A + W_B)   # +1.96 (= X_A + 4/5 * D)
HW_D = 1.0 / np.sqrt(W_A + W_B)     # D / sqrt(20) = 0.7155

# Square side lengths: area proportional to weight (1 : 4 => side ratio 1 : 2)
SIDE_A = 0.42
SIDE_B = SIDE_A * np.sqrt(W_B / W_A)  # 0.84

# Plot vertical layout (keeps y >= 1.7 completely clear for the top-left level badge)
AXIS_X0 = -3.15
AXIS_X1 = 4.35
Y_A = 0.90
Y_B = -0.22
Y_D = -1.16
Y_AXIS = -1.78
Y_LINE_TOP = 1.48
LABEL_X = -4.65

LEVELS = ["Grade 7", "High school", "College", "Graduate"]
BADGE_X = -6.00
BADGE_HALF = 0.16
BADGE_Y0 = 1.90
BADGE_SPACING = 0.38


def _safe_scope(text="schematic"):
    """Crisp bottom-right scope tag in readable TEXT color."""
    t = T(text, size=22, color=TEXT).set_opacity(0.88)
    t.move_to([FRAME_X - 0.35 - t.width / 2, -FRAME_Y + 0.38 + t.height / 2, 0])
    t.layout_ok = True
    return t


def _rung_y(i):
    return BADGE_Y0 + i * BADGE_SPACING


def _badge_label(text):
    lbl = T(text, size=32, color=GOLD, weight=BOLD)
    fit_width(lbl, 1.95)
    lbl.move_to([BADGE_X + BADGE_HALF + 0.16, _rung_y(1.5), 0], aligned_edge=LEFT)
    lbl.layout_ok = True
    return lbl


def level_badge(level_index):
    """Mini hop ladder badge inside x [-6.3, -3.6], y [1.7, 3.5]."""
    top = _rung_y(3) + 0.16
    bot = _rung_y(0) - 0.14
    rails = VGroup(*[
        Line([BADGE_X + s * BADGE_HALF, bot, 0], [BADGE_X + s * BADGE_HALF, top, 0],
             color=TEXT, stroke_width=4).set_cap_style(CapStyleType.ROUND)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([BADGE_X - BADGE_HALF, _rung_y(i), 0], [BADGE_X + BADGE_HALF, _rung_y(i), 0],
             color=TEXT, stroke_width=4.5).set_cap_style(CapStyleType.ROUND)
        for i in range(4)
    ])
    gold_rung = Line(
        [BADGE_X - BADGE_HALF * 0.9, _rung_y(level_index), 0],
        [BADGE_X + BADGE_HALF * 0.9, _rung_y(level_index), 0],
        color=GOLD, stroke_width=5.5
    ).set_cap_style(CapStyleType.ROUND)
    hx = hex_mascot(0.32)
    hx.move_to([BADGE_X, _rung_y(level_index) + hx.height / 2 + 0.03, 0])
    for m in (rails, rungs, gold_rung, hx):
        m.layout_ok = True
    lbl = _badge_label(LEVELS[level_index])
    g = VGroup(rails, rungs, gold_rung, hx, lbl)
    g.gold_rung = gold_rung
    g.hex = hx
    g.level_label = lbl
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung on the corner badge with a single 1.3x pop."""
    badge.level_index = new_level
    new_lbl = _badge_label(LEVELS[new_level])
    target_hex = np.array([BADGE_X, _rung_y(new_level) + badge.hex.height / 2 + 0.03, 0])
    target_gold = np.array([BADGE_X, _rung_y(new_level), 0])
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold_rung.animate.move_to(target_gold),
        swap(badge.level_label, new_lbl, run_time=run_time * 0.9),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.level_label = new_lbl
    scene.play(
        badge.hex.animate.scale(1.3),
        rate_func=there_and_back,
        run_time=0.22,
    )
    return badge


def make_sheet(title, w=2.55, h=1.85, qmark=False, lines=3, color=SHEET_BORDER, title_size=26):
    """A crisp slate study report sheet with generous internal padding around its title."""
    rect = RoundedRectangle(
        corner_radius=0.14, width=w, height=h,
        stroke_color=color, stroke_width=3.4,
        fill_color=SHEET_BG, fill_opacity=0.98,
    )
    ttl = T(title, size=title_size, color=TEXT, weight=BOLD)
    fit_width(ttl, w - 0.50)
    ttl.move_to(rect.get_top() + DOWN * (0.26 + ttl.height / 2))
    g = VGroup(rect, ttl)
    if qmark:
        qm = T("?", size=38, color=GOLD, weight=BOLD)
        qm.move_to(ttl.get_bottom() + DOWN * 0.34)
        g.add(qm)
        g.qmark = qm
        start_y = qm.get_bottom()[1] - 0.24
    else:
        start_y = ttl.get_bottom()[1] - 0.28
    bars = VGroup()
    for i in range(lines):
        bw = (w - 0.72) * (0.94 if i < lines - 1 else 0.64)
        ln = Line(
            [rect.get_center()[0] - (w - 0.72) / 2, start_y - i * 0.22, 0],
            [rect.get_center()[0] - (w - 0.72) / 2 + bw, start_y - i * 0.22, 0],
            color=SHEET_BORDER, stroke_width=4.5,
        ).set_cap_style(CapStyleType.ROUND)
        bars.add(ln)
    g.add(bars)
    g.rect = rect
    g.title_mob = ttl
    g.bars = bars
    return g


def make_axis(y=Y_AXIS, x0=AXIS_X0, x1=AXIS_X1, x_zero=X_A, show_sides=True, show_title=True, show_vline=True, vline_top=Y_LINE_TOP, size_lbl=24):
    """Shared horizontal effect-size scale with crisp labels."""
    line = Line([x0, y, 0], [x1, y, 0], color=TEXT, stroke_width=4.2)
    arrow_l = Arrow([x0 + 0.16, y, 0], [x0 - 0.12, y, 0], buff=0, color=TEXT, stroke_width=3.5, max_tip_length_to_length_ratio=0.55)
    arrow_r = Arrow([x1 - 0.16, y, 0], [x1 + 0.12, y, 0], buff=0, color=TEXT, stroke_width=3.5, max_tip_length_to_length_ratio=0.55)
    tick_0 = Line([x_zero, y - 0.13, 0], [x_zero, y + 0.13, 0], color=TEXT, stroke_width=4.2)
    g = VGroup(line, arrow_l, arrow_r, tick_0)
    g.axis_line = line

    nc_lbl = T("No change", size=size_lbl, color=TEXT, weight=BOLD)
    if show_vline:
        vline = DashedLine([x_zero, y, 0], [x_zero, vline_top, 0], color=TEXT, stroke_width=2.8, dash_length=0.14).set_opacity(0.72)
        vline.layout_ok = True
        nc_lbl.move_to([x_zero, vline_top + 0.24, 0])
        g.add(vline, nc_lbl)
        g.vline = vline
    else:
        nc_lbl.move_to([x_zero, y - 0.34, 0])
        g.add(nc_lbl)
        g.vline = None
    g.nc_lbl = nc_lbl

    if show_sides:
        dec = T("Decrease", size=size_lbl, color=TEXT).move_to([x0 + 0.85, y - 0.34, 0])
        inc = T("Increase", size=size_lbl, color=TEXT).move_to([x1 - 0.85, y - 0.34, 0])
        g.add(dec, inc)
        g.dec_lbl = dec
        g.inc_lbl = inc

    if show_title:
        ttl = T("Effect size", size=size_lbl + 2, color=TEXT, weight=BOLD).move_to([(x0 + x1) / 2, y - 0.72, 0])
        g.add(ttl)
        g.xlabel = ttl
    return g


def make_row_band(y, h=0.88, x0=LABEL_X - 1.05, x1=AXIS_X1 + 0.15, color=BAND_BG, stroke_color=SHEET_BORDER):
    """Subtle filled slate row band behind each study row for clear reading and visual weight."""
    b = RoundedRectangle(
        corner_radius=0.10, width=x1 - x0, height=h,
        stroke_color=stroke_color, stroke_width=1.2, stroke_opacity=0.25,
        fill_color=color, fill_opacity=0.85,
    ).move_to([(x0 + x1) / 2, y, 0])
    b.layout_ok = True
    return b


def make_bar(x_center, y, hw, color=TEAL, stroke_width=8.5, cap_h=0.26):
    """Symmetric uncertainty bar with bold end caps."""
    ln = Line([x_center - hw, y, 0], [x_center + hw, y, 0], color=color, stroke_width=stroke_width)
    cl = Line([x_center - hw, y - cap_h / 2, 0], [x_center - hw, y + cap_h / 2, 0], color=color, stroke_width=stroke_width * 0.8)
    cr = Line([x_center + hw, y - cap_h / 2, 0], [x_center + hw, y + cap_h / 2, 0], color=color, stroke_width=stroke_width * 0.8)
    g = VGroup(ln, cl, cr)
    g.layout_ok = True
    return g


def make_diamond(x_center, y, hw, hh=0.33, color=GOLD, fill_opacity=0.95):
    """Exact inverse-variance combined diamond centered at x_center with half-width hw."""
    pts = [
        [x_center - hw, y, 0],
        [x_center, y + hh, 0],
        [x_center + hw, y, 0],
        [x_center, y - hh, 0],
    ]
    d = Polygon(*pts, color=color, stroke_width=4.0, fill_color=color, fill_opacity=fill_opacity)
    d.layout_ok = True
    return d


def make_forest_state(squares=True, diamond=False, row_labels=True, show_title=True, show_overall_label=True, bands=True):
    """Build the exact carried forest plot in a single reusable function."""
    parts = []
    band_a = band_b = band_d = None
    if bands:
        band_a = make_row_band(Y_A, h=0.88)
        band_b = make_row_band(Y_B, h=1.06)
        parts.extend([band_a, band_b])
        if diamond:
            band_d = make_row_band(Y_D, h=0.80, stroke_color=GOLD)
            parts.append(band_d)

    axis = make_axis(show_sides=True, show_title=True, show_vline=True)
    bar_a = make_bar(X_A, Y_A, HW_A, TEAL)
    bar_b = make_bar(X_B, Y_B, HW_B, TEAL)
    if squares:
        mark_a = Square(side_length=SIDE_A, color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.96).move_to([X_A, Y_A, 0])
        mark_b = Square(side_length=SIDE_B, color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.96).move_to([X_B, Y_B, 0])
    else:
        mark_a = Dot([X_A, Y_A, 0], radius=0.17, color=TEAL)
        mark_b = Dot([X_B, Y_B, 0], radius=0.17, color=TEAL)
    mark_a.layout_ok = True
    mark_b.layout_ok = True

    parts.extend([axis, bar_a, bar_b, mark_a, mark_b])
    g = VGroup(*parts)
    g.axis = axis
    g.bar_a, g.bar_b = bar_a, bar_b
    g.mark_a, g.mark_b = mark_a, mark_b
    g.band_a, g.band_b, g.band_d = band_a, band_b, band_d

    if row_labels:
        la = T("Study A", size=28, color=TEXT, weight=BOLD).move_to([LABEL_X, Y_A, 0])
        lb = T("Study B", size=28, color=TEXT, weight=BOLD).move_to([LABEL_X, Y_B, 0])
        g.add(la, lb)
        g.lbl_a, g.lbl_b = la, lb
    else:
        g.lbl_a = g.lbl_b = None

    if diamond:
        dm = make_diamond(X_D, Y_D, HW_D, hh=0.32, color=GOLD)
        g.add(dm)
        g.diamond = dm
        if show_overall_label:
            ld = T("Combined", size=28, color=GOLD, weight=BOLD).move_to([LABEL_X, Y_D, 0])
            g.add(ld)
            g.lbl_d = ld
        else:
            g.lbl_d = None
    else:
        g.diamond = None
        g.lbl_d = None

    if show_title:
        ttl = T("Forest plot", size=38, color=TEXT, weight=BOLD).move_to([0.15, 2.75, 0])
        g.add(ttl)
        g.title_mob = ttl
    else:
        g.title_mob = None
    return g


def make_close_plot():
    """Dedicated unscaled right-side forest plot for S14Close (all labels >= 22 pt natively)."""
    x0, x1 = 1.65, 6.20
    xc_a, d_c = 2.95, 2.10
    xc_b = xc_a + d_c
    hw_b_c = d_c / 4.0                  # 0.525
    hw_a_c = 2.0 * hw_b_c               # 1.050
    xc_d = xc_a + 0.8 * d_c             # 4.630 (exact 4/5 of d)
    hw_d_c = d_c / np.sqrt(20.0)        # 0.4696 (exact inverse-variance)
    ya, yb, yd, yax = 0.85, -0.15, -1.05, -1.70
    lbl_x = 0.82

    band_a = make_row_band(ya, h=0.78, x0=0.05, x1=x1 + 0.1)
    band_b = make_row_band(yb, h=0.86, x0=0.05, x1=x1 + 0.1)
    band_d = make_row_band(yd, h=0.74, x0=0.05, x1=x1 + 0.1, stroke_color=GOLD)

    axis = make_axis(y=yax, x0=x0, x1=x1, x_zero=xc_a, show_sides=True, show_title=True, show_vline=True, vline_top=1.38, size_lbl=22)
    bar_a = make_bar(xc_a, ya, hw_a_c, TEAL, stroke_width=7, cap_h=0.20)
    bar_b = make_bar(xc_b, yb, hw_b_c, TEAL, stroke_width=7, cap_h=0.20)
    mark_a = Square(side_length=0.30, color=TEAL, stroke_width=2.5, fill_color=TEAL, fill_opacity=0.96).move_to([xc_a, ya, 0])
    mark_b = Square(side_length=0.60, color=TEAL, stroke_width=2.5, fill_color=TEAL, fill_opacity=0.96).move_to([xc_b, yb, 0])
    dm = make_diamond(xc_d, yd, hw_d_c, hh=0.28, color=GOLD)
    for m in (mark_a, mark_b):
        m.layout_ok = True

    la = T("Study A", size=22, color=TEXT, weight=BOLD).move_to([lbl_x, ya, 0])
    lb = T("Study B", size=22, color=TEXT, weight=BOLD).move_to([lbl_x, yb, 0])
    ld = T("Combined", size=22, color=GOLD, weight=BOLD).move_to([lbl_x, yd, 0])

    g = VGroup(band_a, band_b, band_d, axis, bar_a, bar_b, mark_a, mark_b, dm, la, lb, ld)
    g.bar_a, g.bar_b = bar_a, bar_b
    g.mark_a, g.mark_b = mark_a, mark_b
    g.diamond = dm
    return g


def make_check_icon(checked=False, color=GOLD, size=0.34):
    box = RoundedRectangle(corner_radius=0.06, width=size, height=size, stroke_color=TEXT, stroke_width=2.6, fill_opacity=0.0)
    g = VGroup(box)
    if checked:
        ck = VMobject(color=color, stroke_width=4.5).set_points_as_corners([
            box.get_left() + RIGHT * size * 0.22 + UP * size * 0.02,
            box.get_center() + DOWN * size * 0.18 + LEFT * size * 0.04,
            box.get_top() + RIGHT * size * 0.28 + DOWN * size * 0.20,
        ])
        g.add(ck)
        g.tick = ck
    else:
        g.tick = None
    g.box = box
    return g


def make_bracket(x0, x1, y, label_text, color=TEXT, up=True, label_size=24):
    """Crisp horizontal measurement bracket with centered label."""
    sgn = 1.0 if up else -1.0
    h = 0.14 * sgn
    ln = VMobject(color=color, stroke_width=3.2).set_points_as_corners([
        [x0, y - h, 0],
        [x0, y, 0],
        [x1, y, 0],
        [x1, y - h, 0],
    ])
    ln.layout_ok = True
    lbl = T(label_text, size=label_size, color=color, weight=BOLD)
    lbl.next_to([((x0 + x1) / 2), y, 0], UP if up else DOWN, buff=0.10)
    return VGroup(ln, lbl)


# ==============================================================================
# S00: Hook (Grade 7 — NO level badge)
# ==============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        scope = _safe_scope("schematic")
        self.add(scope)

        # Two large study report sheets filling the frame
        sheet_a = make_sheet("Study A", w=3.2, h=2.35, qmark=True, lines=3, title_size=30).move_to([-2.4, 1.55, 0])
        sheet_b = make_sheet("Study B", w=3.2, h=2.35, qmark=True, lines=3, title_size=30).move_to([2.4, 1.55, 0])

        axis = make_axis(y=-1.40, x0=-3.4, x1=4.4, x_zero=X_A, show_sides=True, show_title=False, show_vline=True, vline_top=-0.22)

        dot_a = Dot(sheet_a.get_bottom() + UP * 0.28, radius=0.18, color=TEAL)
        dot_b = Dot(sheet_b.get_bottom() + UP * 0.28, radius=0.18, color=TEAL)
        dot_a.layout_ok = dot_b.layout_ok = True

        self.play(
            FadeIn(sheet_a, shift=UP * 0.25),
            FadeIn(sheet_b, shift=UP * 0.25),
            Create(axis),
            run_time=1.0,
        )

        self.at("same question")
        self.play(
            sheet_a.qmark.animate.scale(1.35),
            sheet_b.qmark.animate.scale(1.35),
            rate_func=there_and_back,
            run_time=0.8,
        )
        self.play(FadeIn(dot_a, scale=0.6), FadeIn(dot_b, scale=0.6), run_time=0.5)

        self.at("different results")
        # Slide dots straight onto the shared horizontal scale; keep sheets large & unscaled (>= 22 pt!)
        self.play(
            sheet_a.animate.move_to([-2.75, 1.95, 0]),
            sheet_b.animate.move_to([2.75, 1.95, 0]),
            dot_a.animate.move_to([X_A, -0.58, 0]),
            dot_b.animate.move_to([X_B, -0.58, 0]),
            run_time=1.2,
            rate_func=smooth,
        )
        lbl_a = T("Study A", size=28, color=TEAL, weight=BOLD).next_to(dot_a, LEFT, buff=0.22)
        lbl_b = T("Study B", size=28, color=TEAL, weight=BOLD).next_to(dot_b, RIGHT, buff=0.22)
        self.play(FadeIn(lbl_a), FadeIn(lbl_b), run_time=0.45)

        self.at("combine")
        guide_a = DashedLine(dot_a.get_bottom(), [0.75, -2.55, 0], color=GOLD, stroke_width=3.5, dash_length=0.12)
        guide_b = DashedLine(dot_b.get_bottom(), [1.25, -2.55, 0], color=GOLD, stroke_width=3.5, dash_length=0.12)
        guide_a.layout_ok = guide_b.layout_ok = True
        self.play(Create(guide_a), Create(guide_b), run_time=0.95)

        self.at("one answer")
        q_comb = T("?", size=66, color=GOLD, weight=BOLD).move_to([1.0, -2.85, 0])
        q_ring = Circle(radius=0.50, color=GOLD, stroke_width=4.5, fill_color=GOLD, fill_opacity=0.18).move_to(q_comb)
        self.play(FadeIn(q_ring, scale=0.6), FadeIn(q_comb, scale=0.6), run_time=0.65)
        self.finish()


# ==============================================================================
# S01: Title card (standard, 2.0 s, NO level badge)
# ==============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Meta-analysis and Systematic Review"


# ==============================================================================
# S02: Grade 7 — School grade analogy & uncertainty bars
# ==============================================================================
class S02G7Grade(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        scope = _safe_scope("schematic")
        self.add(badge, scope)

        band_a = make_row_band(Y_A, h=0.88)
        band_b = make_row_band(Y_B, h=1.06)
        axis = make_axis(show_sides=True, show_title=False, show_vline=True)
        lbl_a = T("Study A", size=28, color=TEXT, weight=BOLD).move_to([LABEL_X, Y_A, 0])
        lbl_b = T("Study B", size=28, color=TEXT, weight=BOLD).move_to([LABEL_X, Y_B, 0])
        dot_a = Dot([X_A, Y_A, 0], radius=0.17, color=TEAL)
        dot_b = Dot([X_B, Y_B, 0], radius=0.17, color=TEAL)
        dot_a.layout_ok = dot_b.layout_ok = True
        self.add(band_a, band_b, axis, lbl_a, lbl_b, dot_a, dot_b)

        # Transform temporarily into Quiz & Project assignment sheets
        self.at("school grade")
        quiz_tag = make_sheet("Quiz", w=1.85, h=0.82, qmark=False, lines=0, title_size=26).move_to([LABEL_X, Y_A, 0])
        proj_tag = make_sheet("Project", w=1.85, h=0.82, qmark=False, lines=0, title_size=26).move_to([LABEL_X, Y_B, 0])
        low_grade_lbl = T("Lower grade", size=24, color=TEXT).move_to(axis.dec_lbl.get_center())
        high_grade_lbl = T("Higher grade", size=24, color=TEXT).move_to(axis.inc_lbl.get_center())
        saved_dec = axis.dec_lbl
        saved_inc = axis.inc_lbl
        saved_nc = axis.nc_lbl
        saved_vline = axis.vline
        self.play(
            swap(lbl_a, quiz_tag, run_time=0.55),
            swap(lbl_b, proj_tag, run_time=0.55),
            FadeOut(saved_nc),
            FadeOut(saved_vline),
            FadeOut(saved_dec),
            FadeOut(saved_inc),
            FadeIn(low_grade_lbl),
            FadeIn(high_grade_lbl),
        )

        # Weighted grade tracker: Project weight grows from 1 to 4 (area scales 1->4, side scales 1->2)
        self.at("some assignments count more")
        wt = ValueTracker(1.0)
        sq_quiz = Square(side_length=SIDE_A, color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.96).move_to([X_A, Y_A, 0])
        sq_proj = always_redraw(lambda: Square(
            side_length=SIDE_A * np.sqrt(wt.get_value()),
            color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.96
        ).move_to([X_B, Y_B, 0]))
        grade_x = lambda: (1.0 * X_A + wt.get_value() * X_B) / (1.0 + wt.get_value())
        grade_mark = always_redraw(lambda: Polygon(
            [grade_x(), Y_D + 0.25, 0],
            [grade_x() + 0.22, Y_D, 0],
            [grade_x(), Y_D - 0.25, 0],
            [grade_x() - 0.22, Y_D, 0],
            color=GOLD, stroke_width=3.5, fill_color=GOLD, fill_opacity=0.96,
        ))
        grade_lbl = always_redraw(lambda: T("Final grade", size=24, color=GOLD, weight=BOLD).next_to([grade_x() - 0.26, Y_D, 0], LEFT, buff=0.10))
        sq_quiz.layout_ok = True
        self.play(
            ReplacementTransform(dot_a, sq_quiz),
            FadeOut(dot_b),
            FadeIn(sq_proj),
            FadeIn(grade_mark),
            FadeIn(grade_lbl),
            run_time=0.55,
        )
        self.play(wt.animate.set_value(4.0), run_time=2.2, rate_func=smooth)

        # Dissolve assignment display back to Study A/B with symmetric uncertainty bars
        self.at("bar shows")
        new_lbl_a = T("Study A", size=28, color=TEXT, weight=BOLD).move_to([LABEL_X, Y_A, 0])
        new_lbl_b = T("Study B", size=28, color=TEXT, weight=BOLD).move_to([LABEL_X, Y_B, 0])
        new_dot_a = Dot([X_A, Y_A, 0], radius=0.16, color=TEAL)
        new_dot_b = Dot([X_B, Y_B, 0], radius=0.16, color=TEAL)
        new_dot_a.layout_ok = new_dot_b.layout_ok = True

        self.play(
            FadeOut(grade_mark),
            FadeOut(grade_lbl),
            FadeOut(low_grade_lbl),
            FadeOut(high_grade_lbl),
            FadeIn(saved_nc),
            FadeIn(saved_vline),
            FadeIn(saved_dec),
            FadeIn(saved_inc),
            swap(quiz_tag, new_lbl_a, run_time=0.5),
            swap(proj_tag, new_lbl_b, run_time=0.5),
            ReplacementTransform(sq_quiz, new_dot_a),
            ReplacementTransform(sq_proj, new_dot_b),
            run_time=0.75,
        )

        # Extend symmetric TEAL bars driven by a ValueTracker (A twice as wide as B)
        frac = ValueTracker(0.02)
        bar_a = always_redraw(lambda: make_bar(X_A, Y_A, HW_A * frac.get_value(), TEAL))
        bar_b = always_redraw(lambda: make_bar(X_B, Y_B, HW_B * frac.get_value(), TEAL))
        self.add(bar_a, bar_b, new_dot_a, new_dot_b)
        self.play(frac.animate.set_value(1.0), run_time=1.8, rate_func=smooth)

        self.at("because of chance")
        # Place bracket BELOW Study A's bar so it never approaches "No change"
        unc_brk = make_bracket(X_A - HW_A, X_A + HW_A, Y_A - 0.34, "Wider = more uncertain", color=TEXT, up=False, label_size=24)
        self.play(FadeIn(unc_brk), run_time=0.6)

        self.at("shorter bars usually count more")
        hi_rect = RoundedRectangle(
            corner_radius=0.12, width=HW_B * 2 + 0.70, height=0.80,
            stroke_color=GOLD, stroke_width=4.0, fill_opacity=0.0
        ).move_to([X_B, Y_B, 0])
        hi_rect.layout_ok = True
        short_lbl = T("Shorter bar counts more", size=24, color=GOLD, weight=BOLD).next_to(hi_rect, DOWN, buff=0.16)
        self.play(
            FadeOut(unc_brk),
            Create(hi_rect),
            FadeIn(short_lbl),
            run_time=0.65,
        )
        self.play(new_dot_b.animate.scale(1.30), rate_func=there_and_back, run_time=0.6)
        self.finish()


# ==============================================================================
# S03: High school — Systematic review (Hex hops Grade 7 -> High school)
# ==============================================================================
class S03HsReview(SpokenScene):
    def construct(self):
        # Start on Grade 7 so the hop to High school is visible on first spoken words
        badge = level_badge(0)
        scope = _safe_scope("schematic")
        self.add(badge, scope)

        # Study sheets covering the estimate marks
        sheet_a = make_sheet("Study A", w=2.55, h=1.9, qmark=False, lines=3).move_to([-2.4, 0.30, 0])
        sheet_b = make_sheet("Study B", w=2.55, h=1.9, qmark=False, lines=3).move_to([0.55, 0.30, 0])
        dot_a = Dot(sheet_a.get_center() + DOWN * 0.2, radius=0.15, color=TEAL)
        dot_b = Dot(sheet_b.get_center() + DOWN * 0.2, radius=0.15, color=TEAL)
        self.add(dot_a, dot_b, sheet_a, sheet_b)

        # Hop immediately on "researchers set rules"
        self.at("researchers set rules")
        hop_badge(self, badge, 1, run_time=0.6)

        # Rules checklist beside the covered sheets
        rules_box = RoundedRectangle(
            corner_radius=0.14, width=4.0, height=2.3,
            stroke_color=TEXT, stroke_width=3.0, fill_color=SHEET_BG, fill_opacity=0.98
        ).move_to([4.15, 0.30, 0])
        rules_ttl = T("Rules", size=28, color=GOLD, weight=BOLD).move_to(rules_box.get_top() + DOWN * 0.36)
        ck1 = make_check_icon(False)
        ck2 = make_check_icon(False)
        t1 = T("Same question", size=24, color=TEXT)
        t2 = T("Comparable design", size=24, color=TEXT)
        row1 = VGroup(ck1, t1).arrange(RIGHT, buff=0.2).move_to([rules_box.get_center()[0] - 0.08, rules_box.get_center()[1] + 0.08, 0])
        row2 = VGroup(ck2, t2).arrange(RIGHT, buff=0.2).move_to([rules_box.get_center()[0] - 0.08, rules_box.get_center()[1] - 0.56, 0])
        rules_grp = VGroup(rules_box, rules_ttl, row1, row2)

        self.play(
            FadeOut(dot_a), FadeOut(dot_b),
            FadeIn(rules_grp, shift=LEFT * 0.2),
            run_time=0.7,
        )

        self.at("before seeing results")
        ck1_done = make_check_icon(True, GOLD).move_to(ck1)
        ck2_done = make_check_icon(True, GOLD).move_to(ck2)
        self.play(Create(ck1_done.tick), run_time=0.45)
        self.play(Create(ck2_done.tick), run_time=0.45)
        rules_grp.add(ck1_done.tick, ck2_done.tick)

        # Search widely: fan 3 candidate sheets cleanly SIDE-BY-SIDE (zero overlap!)
        self.at("search widely")
        cand_a = make_sheet("Study A", w=2.25, h=1.55, lines=2, title_size=26).move_to([-4.2, -1.85, 0])
        cand_b = make_sheet("Study B", w=2.25, h=1.55, lines=2, title_size=26).move_to([-1.6, -1.85, 0])
        cand_x = make_sheet("Other Q", w=2.25, h=1.55, lines=2, color=CORAL, title_size=26).move_to([1.0, -1.85, 0])
        self.play(FadeOut(sheet_a), FadeOut(sheet_b), run_time=0.3)
        self.play(FadeIn(cand_a), FadeIn(cand_b), FadeIn(cand_x), run_time=0.5)

        sweep = Line([-5.55, -0.85, 0], [-5.55, -2.85, 0], color=TEAL, stroke_width=6.5)
        sweep.layout_ok = True
        self.play(Create(sweep), run_time=0.2)
        self.play(sweep.animate.shift(RIGHT * 7.85), run_time=1.35, rate_func=linear)
        self.play(FadeOut(sweep), run_time=0.15)

        # Matching sheets slide cleanly to Study A and Study B positions; off-topic slides away
        self.play(
            cand_a.animate.move_to([-2.4, 0.30, 0]),
            cand_b.animate.move_to([0.45, 0.30, 0]),
            cand_x.animate.shift(DOWN * 1.2 + RIGHT * 2.5).set_opacity(0.0),
            run_time=1.0,
            rate_func=smooth,
        )
        self.remove(cand_x)

        # Quality check
        self.at("catch flaws")
        qbox = RoundedRectangle(
            corner_radius=0.12, width=4.05, height=1.20,
            stroke_color=TEAL, stroke_width=3.0, fill_color=SHEET_BG, fill_opacity=0.98
        ).move_to([4.10, -1.75, 0])
        qck = make_check_icon(False)
        qt = T("Groups measured alike?", size=22, color=TEXT)
        qrow = VGroup(qck, qt).arrange(RIGHT, buff=0.16).move_to(qbox)
        self.play(FadeIn(qbox), FadeIn(qrow), run_time=0.45)
        qck_done = make_check_icon(True, TEAL).move_to(qck)
        self.play(Create(qck_done.tick), run_time=0.55)
        qgrp = VGroup(qbox, qrow, qck_done.tick)

        # Systematic review: remove checklist and settle the two sheets cleanly side-by-side (zero overlap!)
        self.at("systematic review")
        sr_ttl = T("Systematic review", size=38, color=GOLD, weight=BOLD).move_to([0.0, 1.85, 0])
        self.play(
            FadeOut(rules_box), FadeOut(rules_ttl), FadeOut(row1), FadeOut(row2),
            FadeOut(ck1_done.tick), FadeOut(ck2_done.tick),
            FadeOut(qbox), FadeOut(qrow), FadeOut(qck_done.tick),
            cand_a.animate.move_to([-1.45, -0.15, 0]),
            cand_b.animate.move_to([1.45, -0.15, 0]),
            FadeIn(sr_ttl, shift=UP * 0.15),
            run_time=0.95,
            rate_func=smooth,
        )
        self.finish()


# ==============================================================================
# S04: High school — Align axes & define effect size
# ==============================================================================
class S04HsEffect(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        scope = _safe_scope("schematic")
        self.add(badge, scope)

        # Two separate rows, each initially with its own misaligned axis (separate text from geometry!)
        ax_top_geom = Line([-3.6, 0.30, 0], [2.6, 0.30, 0], color=TEXT, stroke_width=4.0)
        tk_top = Line([-1.1, 0.18, 0], [-1.1, 0.42, 0], color=TEXT, stroke_width=4.0)
        nc_top = T("No change", size=24, color=TEXT).move_to([-1.1, -0.04, 0])

        ax_bot = make_axis(y=-1.45, x0=-2.6, x1=4.4, x_zero=X_A, show_sides=False, show_title=False, show_vline=False)
        la = T("Study A", size=28, color=TEXT, weight=BOLD).move_to([LABEL_X, 0.85, 0])
        lb = T("Study B", size=28, color=TEXT, weight=BOLD).move_to([LABEL_X, -0.95, 0])
        dot_a = Dot([-1.1, 0.85, 0], radius=0.17, color=TEAL)
        dot_b = Dot([X_B, -0.95, 0], radius=0.17, color=TEAL)
        dot_a.layout_ok = dot_b.layout_ok = True
        self.play(
            FadeIn(la), FadeIn(lb),
            Create(ax_top_geom), Create(tk_top), FadeIn(nc_top),
            Create(ax_bot),
            FadeIn(dot_a), FadeIn(dot_b),
            run_time=0.95,
        )

        # Align the two axes into one shared scale WITHOUT duplicating "No change"
        self.at("same scale")
        aligned_bot = make_axis(y=Y_AXIS, x0=AXIS_X0, x1=AXIS_X1, x_zero=X_A, show_sides=True, show_title=False, show_vline=True, vline_top=Y_LINE_TOP)
        band_a = make_row_band(Y_A, h=0.88)
        band_b = make_row_band(Y_B, h=0.96)
        self.play(
            ax_top_geom.animate.put_start_and_end_on([AXIS_X0, 0.30, 0], [AXIS_X1, 0.30, 0]),
            tk_top.animate.put_start_and_end_on([X_A, 0.18, 0], [X_A, 0.42, 0]),
            FadeOut(nc_top),
            FadeOut(ax_bot.nc_lbl),
            dot_a.animate.move_to([X_A, Y_A, 0]),
            la.animate.move_to([LABEL_X, Y_A, 0]),
            dot_b.animate.move_to([X_B, Y_B, 0]),
            lb.animate.move_to([LABEL_X, Y_B, 0]),
            run_time=0.95,
            rate_func=smooth,
        )
        self.remove(nc_top, ax_bot.nc_lbl)
        self.play(
            FadeOut(ax_top_geom, shift=DOWN * 0.5),
            FadeOut(tk_top, shift=DOWN * 0.5),
            FadeOut(ax_bot),
            FadeIn(aligned_bot),
            FadeIn(band_a), FadeIn(band_b),
            run_time=0.65,
        )
        self.bring_to_front(aligned_bot, dot_a, dot_b, la, lb)

        # Distance indicator from No change line to Study B's dot
        self.at("size and direction")
        dist_p = ValueTracker(0.02)
        dist_arrow = always_redraw(lambda: Arrow(
            [X_A, Y_B, 0],
            [X_A + D * dist_p.get_value(), Y_B, 0],
            buff=0.0, color=TEXT, stroke_width=5,
            max_tip_length_to_length_ratio=0.10 if dist_p.get_value() > 0.25 else 0.4,
        ))
        self.add(dist_arrow)
        self.play(dist_p.animate.set_value(0.95), run_time=1.5, rate_func=smooth)

        # Label "effect size" only as spoken
        self.at("effect size")
        es_lbl_b = T("effect size", size=26, color=GOLD, weight=BOLD).next_to(dot_b, UP, buff=0.28)
        es_lbl_a = T("effect size = 0", size=24, color=GOLD, weight=BOLD).next_to(dot_a, RIGHT, buff=0.28)
        self.play(FadeIn(es_lbl_b, shift=UP * 0.1), FadeIn(es_lbl_a, shift=RIGHT * 0.1), run_time=0.6)
        self.finish()


# ==============================================================================
# S05: High school — Common uses (quick object pops, no people, no big cards)
# ==============================================================================
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        scope = _safe_scope("schematic")
        self.add(badge, scope)

        band_a = make_row_band(Y_A, h=0.88)
        band_b = make_row_band(Y_B, h=0.96)
        axis = make_axis(show_sides=True, show_title=False, show_vline=True)
        la = T("Study A", size=28, color=TEXT, weight=BOLD).move_to([LABEL_X, Y_A, 0])
        lb = T("Study B", size=28, color=TEXT, weight=BOLD).move_to([LABEL_X, Y_B, 0])
        dot_a = Dot([X_A, Y_A, 0], radius=0.16, color=TEAL)
        dot_b = Dot([X_B, Y_B, 0], radius=0.16, color=TEAL)
        dot_a.layout_ok = dot_b.layout_ok = True
        base = VGroup(band_a, band_b, axis, la, lb, dot_a, dot_b)
        base.set_opacity(0.78)
        self.add(base)

        def pop_icon(mob, label_text, pos=(3.45, 2.38, 0)):
            lbl = T(label_text, size=26, color=GOLD, weight=BOLD).next_to(mob, DOWN, buff=0.14)
            return VGroup(mob, lbl).move_to(pos)

        # 1. Clinical researcher: treatment report + tilted two-tone capsule pill
        self.at("clinical researchers")
        rep = make_sheet("Trial", w=1.45, h=1.08, lines=2, title_size=22)
        cap_body = RoundedRectangle(
            corner_radius=0.22, width=0.96, height=0.44,
            stroke_color=TEXT, stroke_width=2.5, fill_color=TEAL, fill_opacity=0.95
        )
        cap_half_r = RoundedRectangle(
            corner_radius=0.22, width=0.48, height=0.44,
            stroke_color=TEXT, stroke_width=0.0, fill_color=TEXT, fill_opacity=0.95
        ).align_to(cap_body, RIGHT)
        cap_seam = Line([0, -0.22, 0], [0, 0.22, 0], color=BG, stroke_width=3.2).move_to(cap_body.get_center())
        cap_outline = RoundedRectangle(
            corner_radius=0.22, width=0.96, height=0.44,
            stroke_color=TEXT, stroke_width=2.6, fill_opacity=0.0
        ).move_to(cap_body.get_center())
        pill = VGroup(cap_body, cap_half_r, cap_seam, cap_outline).rotate(35 * DEGREES).next_to(rep, RIGHT, buff=0.18)
        clin_grp = pop_icon(VGroup(rep, pill), "Clinical researcher")
        self.play(FadeIn(clin_grp, shift=LEFT * 0.35), run_time=0.55)

        # 2. Ecologist: topographic/range contour map with nested irregular contour lines
        self.at("ecologists")
        cmap = RoundedRectangle(corner_radius=0.10, width=2.25, height=1.18, stroke_color=TEXT, stroke_width=2.8, fill_color=SHEET_BG, fill_opacity=0.98)
        cc = cmap.get_center()
        grid_v = DashedLine(cc + LEFT * 0.45 + DOWN * 0.56, cc + LEFT * 0.45 + UP * 0.56, color=SHEET_BORDER, stroke_width=1.4, dash_length=0.08).set_opacity(0.45)
        grid_h = DashedLine(cc + LEFT * 1.10 + UP * 0.08, cc + RIGHT * 1.10 + UP * 0.08, color=SHEET_BORDER, stroke_width=1.4, dash_length=0.08).set_opacity(0.45)
        grid_v.layout_ok = grid_h.layout_ok = True
        def _contour(pts, color, sw=2.8):
            m = VMobject(color=color, stroke_width=sw)
            m.set_points_smoothly([cc + np.array([x, y, 0]) for x, y in pts] + [cc + np.array([pts[0][0], pts[0][1], 0])])
            return m
        c1 = _contour([(-0.88, -0.18), (-0.52, -0.44), (0.12, -0.38), (0.78, -0.14), (0.86, 0.24), (0.34, 0.46), (-0.36, 0.38), (-0.82, 0.16)], TEAL, 2.8)
        c2 = _contour([(-0.56, -0.10), (-0.28, -0.28), (0.18, -0.24), (0.52, -0.06), (0.56, 0.18), (0.18, 0.32), (-0.30, 0.24)], TEAL, 2.4)
        c3 = _contour([(-0.24, -0.02), (0.04, -0.14), (0.30, -0.02), (0.28, 0.14), (0.02, 0.18)], GOLD, 2.8)
        shift_arr = Arrow(cc + RIGHT * 0.18 + UP * 0.04, cc + RIGHT * 0.62 + UP * 0.26, buff=0, color=GOLD, stroke_width=3.2, max_tip_length_to_length_ratio=0.35)
        eco_grp = pop_icon(VGroup(cmap, grid_v, grid_h, c1, c2, c3, shift_arr), "Ecologist")
        self.play(FadeOut(clin_grp, shift=RIGHT * 0.35), run_time=0.22)
        self.play(FadeIn(eco_grp, shift=LEFT * 0.30), run_time=0.33)

        # 3. Psychologist: questionnaire with checkbox lines
        self.at("psychologists")
        qsheet = RoundedRectangle(corner_radius=0.10, width=1.80, height=1.18, stroke_color=TEXT, stroke_width=2.8, fill_color=SHEET_BG, fill_opacity=0.98)
        rows = VGroup()
        for i in range(3):
            y = 0.29 - i * 0.29
            bx = Square(side_length=0.19, stroke_color=TEAL, stroke_width=2.6).move_to(qsheet.get_center() + LEFT * 0.52 + UP * y)
            ln = Line(bx.get_right() + RIGHT * 0.13, bx.get_right() + RIGHT * 0.90, color=TEXT, stroke_width=3.5)
            rows.add(VGroup(bx, ln))
        psy_grp = pop_icon(VGroup(qsheet, rows), "Psychologist")
        self.play(FadeOut(eco_grp, shift=RIGHT * 0.35), run_time=0.22)
        self.play(FadeIn(psy_grp, shift=LEFT * 0.30), run_time=0.33)
        self.wait(1.6)
        self.play(FadeOut(psy_grp, shift=RIGHT * 0.5), base.animate.set_opacity(1.0), run_time=0.55)
        self.finish()


# ==============================================================================
# S06: College — Forest plot (Hex hops High school -> College)
# ==============================================================================
class S06ColPlot(SpokenScene):
    def construct(self):
        # Start on High school so hop to College is visible on first spoken words
        badge = level_badge(1)
        scope = _safe_scope("schematic")
        self.add(badge, scope)

        band_a = make_row_band(Y_A, h=0.88)
        band_b = make_row_band(Y_B, h=1.06)
        axis = make_axis(show_sides=True, show_title=True, show_vline=True)
        la = T("Study A", size=28, color=TEXT, weight=BOLD).move_to([LABEL_X, Y_A, 0])
        lb = T("Study B", size=28, color=TEXT, weight=BOLD).move_to([LABEL_X, Y_B, 0])
        dot_a = Dot([X_A, Y_A, 0], radius=0.17, color=TEAL)
        dot_b = Dot([X_B, Y_B, 0], radius=0.17, color=TEAL)
        dot_a.layout_ok = dot_b.layout_ok = True
        self.add(band_a, band_b, axis, la, lb, dot_a, dot_b)

        # Hop immediately on "put the effect"
        self.at("put the effect")
        hop_badge(self, badge, 2, run_time=0.6)
        self.play(
            band_a.animate.set_stroke(color=TEAL, opacity=0.65),
            band_b.animate.set_stroke(color=TEAL, opacity=0.65),
            rate_func=there_and_back,
            run_time=1.8,
        )

        self.at("each dot")
        est_a = T("estimate", size=24, color=TEAL, weight=BOLD).next_to(dot_a, UP, buff=0.18)
        est_b = T("estimate", size=24, color=TEAL, weight=BOLD).next_to(dot_b, UP, buff=0.18)
        self.play(dot_a.animate.scale(1.38), FadeIn(est_a), run_time=0.7)
        self.play(dot_a.animate.scale(1.0 / 1.38), dot_b.animate.scale(1.38), FadeIn(est_b), run_time=0.7)
        self.play(dot_b.animate.scale(1.0 / 1.38), run_time=0.45)

        # Extend TEAL uncertainty bars symmetrically (A then B) before naming them
        self.at("the bars show")
        fa = ValueTracker(0.02)
        fb = ValueTracker(0.02)
        bar_a = always_redraw(lambda: make_bar(X_A, Y_A, HW_A * fa.get_value(), TEAL))
        bar_b = always_redraw(lambda: make_bar(X_B, Y_B, HW_B * fb.get_value(), TEAL))
        self.add(bar_a, bar_b, dot_a, dot_b)
        self.play(fa.animate.set_value(1.0), run_time=1.6, rate_func=smooth)
        self.play(fb.animate.set_value(1.0), run_time=1.6, rate_func=smooth)

        # Compare widths: brighten A then B in turn
        self.at("narrower bars")
        hi_a = RoundedRectangle(corner_radius=0.10, width=HW_A * 2 + 0.55, height=0.72, stroke_color=TEXT, stroke_width=3.5, fill_opacity=0.0).move_to([X_A, Y_A, 0])
        hi_b = RoundedRectangle(corner_radius=0.10, width=HW_B * 2 + 0.55, height=0.72, stroke_color=GOLD, stroke_width=4.0, fill_opacity=0.0).move_to([X_B, Y_B, 0])
        hi_a.layout_ok = hi_b.layout_ok = True
        prec_lbl = T("Greater precision", size=24, color=GOLD, weight=BOLD).next_to(hi_b, UP, buff=0.14)
        self.play(FadeOut(est_a), FadeOut(est_b), Create(hi_a), run_time=0.75)
        self.play(FadeOut(hi_a), Create(hi_b), FadeIn(prec_lbl), run_time=0.9)

        self.at("forest plot")
        title = T("Forest plot", size=38, color=TEXT, weight=BOLD).move_to([0.15, 2.75, 0])
        self.play(FadeOut(hi_b), FadeOut(prec_lbl), FadeIn(title, shift=UP * 0.15), run_time=0.7)
        self.finish()


# ==============================================================================
# S07: College — Square weights & legend diamond (detached from axis!)
# ==============================================================================
class S07ColWeight(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        scope = _safe_scope("schematic")
        self.add(badge, scope)

        state = make_forest_state(squares=False, diamond=False, row_labels=True, show_title=True)
        self.add(state)

        # Transform dots to squares BEFORE naming them; animate Study B growing to 4x area of A
        self.at("square area")
        sq_a = Square(side_length=SIDE_A, color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.96).move_to([X_A, Y_A, 0])
        wt = ValueTracker(1.0)
        sq_b = always_redraw(lambda: Square(
            side_length=SIDE_A * np.sqrt(wt.get_value()),
            color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.96
        ).move_to([X_B, Y_B, 0]))
        sq_a.layout_ok = True
        self.play(
            ReplacementTransform(state.mark_a, sq_a),
            FadeOut(state.mark_b),
            FadeIn(sq_b),
            run_time=0.85,
        )
        self.play(wt.animate.set_value(4.0), run_time=2.5, rate_func=smooth)

        # Formula builds piece by piece
        self.at("1 over")
        f1 = M("weight ∝", size=28, color=GOLD)
        f2 = M("1 / (bar width)²", size=28, color=GOLD)
        formula = VGroup(f1, f2).arrange(RIGHT, buff=0.16).move_to([0.6, -3.02, 0])
        self.play(FadeIn(f1, shift=UP * 0.1), run_time=0.55)
        self.play(FadeIn(f2, shift=UP * 0.1), run_time=0.75)
        self.play(state.bar_b.animate.set_stroke(width=11), rate_func=there_and_back, run_time=0.8)

        # Detached legend diamond (above Study A row band, never overlapping it!)
        self.at("a diamond")
        leg_box = RoundedRectangle(
            corner_radius=0.14, width=3.70, height=1.92,
            stroke_color=GOLD, stroke_width=3.0, fill_color=SHEET_BG, fill_opacity=0.98
        ).move_to([4.15, 2.52, 0])
        leg_ttl = T("Legend", size=22, color=GOLD, weight=BOLD).move_to(leg_box.get_top() + DOWN * 0.22)
        leg_d = make_diamond(4.15, 2.38, HW_D, hh=0.21, color=GOLD)
        self.play(FadeOut(formula), FadeIn(leg_box), FadeIn(leg_ttl), GrowFromCenter(leg_d), run_time=0.9)

        self.at("combined estimate")
        c_lbl = T("Combined estimate", size=22, color=TEXT).move_to([4.15, 2.86, 0])
        c_tick = Line([4.15, 2.71, 0], [4.15, 2.48, 0], color=TEXT, stroke_width=2.5)
        c_tick.layout_ok = True
        self.play(FadeIn(c_lbl), Create(c_tick), run_time=0.65)

        self.at("uncertainty across")
        u_brk = make_bracket(4.15 - HW_D, 4.15 + HW_D, 2.11, "Uncertainty", color=TEXT, up=False, label_size=22)
        self.play(FadeIn(u_brk), run_time=0.65)
        self.finish()


# ==============================================================================
# S08: College — Predict question
# ==============================================================================
class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        scope = _safe_scope("schematic")
        self.add(badge, scope)

        state = make_forest_state(squares=True, diamond=False, row_labels=True, show_title=True)
        self.add(state)

        self.at("study a estimates")
        self.play(state.mark_a.animate.scale(1.30), rate_func=there_and_back, run_time=0.9)
        self.play(state.bar_a.animate.set_stroke(width=11), rate_func=there_and_back, run_time=0.8)

        self.at("study b estimates")
        self.play(state.mark_b.animate.scale(1.25), rate_func=there_and_back, run_time=0.9)

        self.at("narrower bar")
        self.play(state.bar_b.animate.set_stroke(width=12), rate_func=there_and_back, run_time=0.95)

        self.at("closer to")
        q = question_card("Closer to A or B?", options=("A", "B"), chips_at=[4.85, -0.35, 0], y=-3.05, size=34, max_w=9.2)
        self.play(FadeIn(q.question), FadeIn(q.chips), run_time=0.65)
        self.finish()


# ==============================================================================
# S09: Silent PredictPause (4.5 s)
# ==============================================================================
class S09Pause(PredictPause):
    QUESTION = "Closer to A or B?"
    OPTIONS = ("A", "B")
    CHIPS_AT = [4.85, -0.35, 0]
    CARD = {"y": -3.05, "size": 34, "max_w": 9.2}
    RING_AT = (5.8, -3.0, 0)
    SECONDS = 4.5

    def backdrop(self):
        return VGroup(
            _safe_scope("schematic"),
            make_forest_state(squares=True, diamond=False, row_labels=True, show_title=True),
        )


# ==============================================================================
# S10: College — Answer & computed weighted-average diamond
# ==============================================================================
class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        scope = _safe_scope("schematic")
        self.add(badge, scope)

        state = make_forest_state(squares=True, diamond=False, row_labels=True, show_title=True)
        q = question_card("Closer to A or B?", options=("A", "B"), chips_at=[4.85, -0.35, 0], y=-3.05, size=34, max_w=9.2)
        self.add(state, q)

        self.at("closer to b")
        self.play(FadeOut(q), state.lbl_b.animate.set_color(GOLD), run_time=0.6)

        # Place width brackets clear of Study B's band, "No change", and the diamond zone
        self.at("half as wide")
        brk_a = make_bracket(X_A - HW_A, X_A + HW_A, Y_A + 0.34, "full width", color=TEXT, up=True, label_size=22)
        brk_a[1].move_to([-1.65, Y_A + 0.56, 0])
        brk_b = make_bracket(X_B - HW_B, X_B + HW_B, Y_B - 0.44, "½ width", color=GOLD, up=False, label_size=24)
        self.play(FadeIn(brk_a), FadeIn(brk_b), run_time=0.7)

        self.at("four times")
        ratio = M("weight A : weight B = 1 : 4", size=28, color=GOLD).move_to([0.6, -3.02, 0])
        self.play(FadeIn(ratio), state.mark_b.animate.scale(1.18), rate_func=there_and_back, run_time=0.85)

        # Stacked fraction equation cleanly below "Effect size"
        self.at("multiply each effect")
        lhs = M("Combined =", size=26, color=GOLD)
        num = M("effect A × 1 + effect B × 4", size=24, color=TEXT)
        bar = Line(LEFT * (num.width / 2 + 0.14), RIGHT * (num.width / 2 + 0.14), color=TEXT, stroke_width=3.0)
        den = M("1 + 4", size=24, color=TEXT)
        frac_grp = VGroup(num, bar, den).arrange(DOWN, buff=0.06)
        eq = VGroup(lhs, frac_grp).arrange(RIGHT, buff=0.22).move_to([0.6, -3.14, 0])
        self.play(FadeOut(ratio), FadeIn(eq), run_time=0.8)

        # Clear width brackets before drawing the GOLD diamond so they never collide
        self.at("divide by the total")
        band_d = make_row_band(Y_D, h=0.80, stroke_color=GOLD)
        dm = make_diamond(X_D, Y_D, HW_D, hh=0.32, color=GOLD)
        ld = T("Combined", size=28, color=GOLD, weight=BOLD).move_to([LABEL_X, Y_D, 0])
        self.play(FadeOut(brk_a), FadeOut(brk_b), run_time=0.25)
        self.play(FadeIn(band_d), GrowFromCenter(dm), FadeIn(ld), run_time=0.65)

        # Neutral bracket from A to B with tick at 4/5
        self.at("four")
        span_y = Y_D + 0.40
        span_line = Line([X_A, span_y, 0], [X_B, span_y, 0], color=TEXT, stroke_width=3.0)
        tick_a = Line([X_A, span_y - 0.10, 0], [X_A, span_y + 0.10, 0], color=TEXT, stroke_width=3.0)
        tick_b = Line([X_B, span_y - 0.10, 0], [X_B, span_y + 0.10, 0], color=TEXT, stroke_width=3.0)
        tick_d = Line([X_D, span_y - 0.14, 0], [X_D, span_y + 0.14, 0], color=GOLD, stroke_width=4.5)
        lbl_45 = M("4/5", size=24, color=GOLD).next_to([X_D - 0.14, span_y, 0], LEFT, buff=0.10).shift(UP * 0.16)
        span_grp = VGroup(span_line, tick_a, tick_b, tick_d, lbl_45)
        span_line.layout_ok = tick_a.layout_ok = tick_b.layout_ok = tick_d.layout_ok = True
        self.play(
            FadeIn(span_grp),
            FadeOut(eq),
            run_time=0.8,
        )
        self.finish()


# ==============================================================================
# S11: Graduate — Bias & unpublished studies (Hex hops College -> Graduate)
# ==============================================================================
class S11GradBias(SpokenScene):
    def construct(self):
        # Start on College so hop to Graduate is visible on first spoken words
        badge = level_badge(2)
        scope = _safe_scope("schematic")
        self.add(badge, scope)

        state = make_forest_state(squares=True, diamond=True, row_labels=True, show_title=True)
        self.add(state)

        self.at("a narrow bar")
        hop_badge(self, badge, 3, run_time=0.6)

        # Inset measurement diagram above Study A's row band, connected down outside Study A to Study B
        inset_box = RoundedRectangle(
            corner_radius=0.14, width=3.85, height=1.82,
            stroke_color=SHEET_BORDER, stroke_width=3.0, fill_color=SHEET_BG, fill_opacity=0.98
        ).move_to([4.15, 2.48, 0])
        inset_ttl = T("Study B: readings", size=22, color=TEXT, weight=BOLD).move_to(inset_box.get_top() + DOWN * 0.24)
        ref_line = DashedLine([3.20, 1.98, 0], [3.20, 2.86, 0], color=TEXT, stroke_width=2.8, dash_length=0.1)
        ref_lbl = T("Ref", size=22, color=TEXT).move_to([3.20, 1.78, 0])
        b_conn = VGroup(
            DashedLine([4.85, 1.57, 0], [4.85, Y_B, 0], color=CORAL, stroke_width=2.4, dash_length=0.1),
            Arrow([4.85, Y_B, 0], [AXIS_X1 + 0.15, Y_B, 0], buff=0.0, color=CORAL, stroke_width=2.4, max_tip_length_to_length_ratio=0.45),
        )
        for m in (b_conn[0], b_conn[1]):
            m.layout_ok = True
        inset_shell = VGroup(inset_box, inset_ttl, ref_line, ref_lbl, b_conn)
        self.play(FadeIn(inset_shell, shift=LEFT * 0.2), run_time=0.55)

        rng = np.random.default_rng(7)
        pts = VGroup(*[Dot([4.75 + rng.normal(0, 0.08), 2.42 + rng.normal(0, 0.13), 0], radius=0.07, color=TEAL) for _ in range(7)])
        for p in pts:
            self.play(FadeIn(p, scale=0.4), run_time=0.22)

        self.at("too high or too low")
        off_arrow = DoubleArrow([3.20, 2.42, 0], [4.65, 2.42, 0], buff=0.0, color=CORAL, stroke_width=4.5, tip_length=0.16)
        off_lbl = T("Offset", size=22, color=CORAL, weight=BOLD).next_to(off_arrow, UP, buff=0.10)
        self.play(Create(off_arrow), FadeIn(off_lbl), run_time=0.65)

        # Study-design checklist flagging Measurements (above Study A row band)
        self.at("check how groups")
        cbox = RoundedRectangle(
            corner_radius=0.14, width=3.85, height=1.82,
            stroke_color=SHEET_BORDER, stroke_width=3.0, fill_color=SHEET_BG, fill_opacity=0.98
        ).move_to([4.15, 2.48, 0])
        cttl = T("Study design check", size=22, color=TEXT, weight=BOLD).move_to(cbox.get_top() + DOWN * 0.26)
        g_row = T("• Groups chosen", size=22, color=TEXT).move_to([4.15, 2.52, 0])
        m_row = T("• Measurements", size=22, color=CORAL, weight=BOLD).move_to([4.15, 2.00, 0])
        m_flag = T("!", size=28, color=CORAL, weight=BOLD).next_to(m_row, RIGHT, buff=0.16)
        chk_grp = VGroup(cbox, cttl, g_row, m_row, m_flag)
        self.play(
            FadeOut(inset_shell), FadeOut(pts), FadeOut(off_arrow), FadeOut(off_lbl),
            FadeIn(chk_grp),
            run_time=0.65,
        )
        self.play(g_row.animate.set_color(GOLD), rate_func=there_and_back, run_time=0.7)
        self.play(m_flag.animate.scale(1.35), rate_func=there_and_back, run_time=0.7)

        # Hypothetical "Little change" sheet placed cleanly ABOVE Study A row band
        self.at("if studies showing little change")
        unpub_sheet = make_sheet("Little change", w=2.65, h=1.48, lines=2, color=TEAL, title_size=24).move_to([4.15, 2.38, 0])
        unpub_dot = Dot([4.15, 1.98, 0], radius=0.12, color=TEAL)
        self.play(FadeOut(chk_grp), FadeIn(unpub_sheet, shift=LEFT * 0.35), FadeIn(unpub_dot), run_time=0.7)

        # Stamp CORAL "Unpublished" cleanly replacing the sheet's face (zero text overlap!)
        self.at("unpublished")
        stamp = RoundedRectangle(
            corner_radius=0.12, width=2.80, height=1.52,
            stroke_color=CORAL, stroke_width=4.0, fill_color=BG, fill_opacity=0.98
        ).move_to(unpub_sheet)
        stamp_t = T("Unpublished", size=26, color=CORAL, weight=BOLD).move_to(stamp)
        self.play(
            FadeOut(unpub_sheet), FadeOut(unpub_dot),
            FadeIn(stamp, scale=1.15), FadeIn(stamp_t, scale=1.15),
            run_time=0.5,
        )

        self.at("too large")
        self.play(state.diamond.animate.scale(1.30), rate_func=there_and_back, run_time=0.7)
        self.finish()


# ==============================================================================
# S12: Graduate — Missing reports, overlapping samples, genuine differences
# ==============================================================================
class S12GradChecks(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        scope = _safe_scope("schematic")
        self.add(badge, scope)

        state = make_forest_state(squares=True, diamond=True, row_labels=True, show_title=True)
        self.add(state)

        # 1. Completed studies list with CORAL "Report missing"
        self.at("missing reports")
        lbox = RoundedRectangle(
            corner_radius=0.14, width=4.0, height=2.30,
            stroke_color=SHEET_BORDER, stroke_width=3.0, fill_color=SHEET_BG, fill_opacity=0.98
        ).move_to([4.25, 1.90, 0])
        lttl = T("Completed studies", size=22, color=TEXT, weight=BOLD).move_to(lbox.get_top() + DOWN * 0.30)
        r1 = T("Study A  — found", size=22, color=TEAL).move_to([4.25, 2.08, 0])
        r2 = T("Study B  — found", size=22, color=TEAL).move_to([4.25, 1.60, 0])
        r3 = T("Report missing", size=22, color=CORAL, weight=BOLD).move_to([4.25, 1.12, 0])
        lst_grp = VGroup(lbox, lttl, r1, r2, r3)
        self.play(FadeIn(lst_grp, shift=LEFT * 0.2), run_time=0.7)

        # 2. Overlapping samples: open two mini sheets in right inset zone both showing CORAL "Sample 7"
        self.at("overlapping samples")
        ov_a = make_sheet("Study A", w=1.95, h=1.45, lines=0, color=CORAL, title_size=22).move_to([3.20, 1.85, 0])
        ov_b = make_sheet("Study B", w=1.95, h=1.45, lines=0, color=CORAL, title_size=22).move_to([5.40, 1.85, 0])
        sa_tag = T("Sample 7", size=22, color=CORAL, weight=BOLD).move_to(ov_a.get_center() + DOWN * 0.22)
        sb_tag = T("Sample 7", size=22, color=CORAL, weight=BOLD).move_to(ov_b.get_center() + DOWN * 0.22)
        ov_grp = VGroup(ov_a, ov_b, sa_tag, sb_tag)
        self.play(FadeOut(lst_grp), FadeIn(ov_grp), run_time=0.65)

        # 3. Compare across populations, allowing for uncertainty
        self.at("compare results")
        pop_a = T("Pop. 1", size=22, color=TEXT, weight=BOLD).next_to(state.lbl_a, UP, buff=0.14)
        pop_b = T("Pop. 2", size=22, color=TEXT, weight=BOLD).next_to(state.lbl_b, UP, buff=0.14)
        self.play(FadeOut(ov_grp), FadeIn(pop_a), FadeIn(pop_b), run_time=0.6)

        self.at("allowing for uncertainty")
        # Honest geometry: A ends at 1.00, B starts at 1.80 -> show the actual gap (no overlap)
        x_a_end = X_A + HW_A
        x_b_start = X_B - HW_B
        gap_line_a = DashedLine([x_a_end, Y_A, 0], [x_a_end, Y_B, 0], color=TEXT, stroke_width=2.2, dash_length=0.09)
        gap_line_b = DashedLine([x_b_start, Y_A, 0], [x_b_start, Y_B, 0], color=TEXT, stroke_width=2.2, dash_length=0.09)
        gap_arrow = DoubleArrow([x_a_end, (Y_A + Y_B) / 2, 0], [x_b_start, (Y_A + Y_B) / 2, 0], buff=0.0, color=TEXT, stroke_width=3.2, tip_length=0.13)
        gap_lbl = T("Gap", size=22, color=TEXT, weight=BOLD).next_to(gap_arrow, UP, buff=0.08)
        for m in (gap_line_a, gap_line_b, gap_arrow):
            m.layout_ok = True
        band = VGroup(gap_line_a, gap_line_b, gap_arrow, gap_lbl)
        self.play(
            FadeIn(band),
            state.bar_a.animate.set_stroke(width=11),
            state.bar_b.animate.set_stroke(width=11),
            run_time=0.75,
        )

        # 4. Genuine differences inset (labeled "schematic")
        self.at("genuine differences")
        ibox = RoundedRectangle(
            corner_radius=0.14, width=3.95, height=1.95,
            stroke_color=TEXT, stroke_width=2.8, fill_color=SHEET_BG, fill_opacity=0.98
        ).move_to([4.25, 1.98, 0])
        ittl = T("Underlying effects", size=22, color=TEXT, weight=BOLD).move_to(ibox.get_top() + DOWN * 0.28)
        isch = T("schematic", size=22, color=GOLD).move_to(ibox.get_bottom() + UP * 0.24)
        iline = Line([2.75, 1.92, 0], [5.75, 1.92, 0], color=TEXT, stroke_width=2.8)
        mk1 = Line([3.45, 1.70, 0], [3.45, 2.14, 0], color=TEXT, stroke_width=6.5)
        mk2 = Line([5.05, 1.70, 0], [5.05, 2.14, 0], color=TEXT, stroke_width=6.5)
        diff_grp = VGroup(ibox, ittl, isch, iline, mk1, mk2)
        self.play(FadeOut(band), FadeIn(diff_grp), run_time=0.65)

        self.at("one average misleading")
        qm = T("?", size=44, color=GOLD, weight=BOLD).next_to(state.diamond, RIGHT, buff=0.28)
        self.play(FadeIn(qm, scale=0.6), run_time=0.5)
        self.finish()


# ==============================================================================
# S13: Graduate — What meta-analysis enabled (quick labeled objects)
# ==============================================================================
class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        scope = _safe_scope("schematic")
        self.add(badge, scope)

        state = make_forest_state(squares=True, diamond=True, row_labels=True, show_title=False)
        state.set_opacity(0.75)
        self.add(state)

        def make_pop(icon, text):
            lbl = T(text, size=24, color=GOLD, weight=BOLD).next_to(icon, DOWN, buff=0.12)
            return VGroup(icon, lbl).move_to([3.95, 2.38, 0])

        # 1. Evidence-based medicine
        self.at("evidence")
        ev_doc = make_sheet("Evidence", w=2.0, h=1.10, lines=2, color=TEAL, title_size=24)
        ev_grp = make_pop(ev_doc, "Evidence-based medicine")
        self.play(FadeIn(ev_grp, shift=LEFT * 0.25), run_time=0.45)

        # 2. Climate impacts (exit previous before entering next so labels never stack)
        self.at("climate")
        cbox = RoundedRectangle(corner_radius=0.12, width=2.25, height=1.10, stroke_color=TEXT, stroke_width=2.8, fill_color=SHEET_BG, fill_opacity=0.98)
        caxes = VGroup(
            Line(cbox.get_corner(DL) + RIGHT * 0.25 + UP * 0.20, cbox.get_corner(DR) + LEFT * 0.22 + UP * 0.20, color=TEXT, stroke_width=2.8),
            Line(cbox.get_corner(DL) + RIGHT * 0.25 + UP * 0.20, cbox.get_corner(UL) + RIGHT * 0.25 + DOWN * 0.20, color=TEXT, stroke_width=2.8),
        )
        ccurve = VMobject(color=TEAL, stroke_width=4.5).set_points_smoothly([
            cbox.get_corner(DL) + RIGHT * 0.32 + UP * 0.30,
            cbox.get_center() + LEFT * 0.15 + DOWN * 0.02,
            cbox.get_center() + RIGHT * 0.28 + UP * 0.14,
            cbox.get_corner(UR) + LEFT * 0.28 + DOWN * 0.24,
        ])
        cl_grp = make_pop(VGroup(cbox, caxes, ccurve), "Climate impacts")
        self.play(FadeOut(ev_grp, shift=RIGHT * 0.35), run_time=0.22)
        self.play(FadeIn(cl_grp, shift=LEFT * 0.25), run_time=0.28)

        # 3. Conservation guidelines
        self.at("conservation")
        co_doc = make_sheet("Guidelines", w=2.15, h=1.10, lines=2, color=GOLD, title_size=24)
        co_grp = make_pop(co_doc, "Conservation guidelines")
        self.play(FadeOut(cl_grp, shift=RIGHT * 0.35), run_time=0.22)
        self.play(FadeIn(co_grp, shift=LEFT * 0.25), run_time=0.28)
        self.wait(1.2)
        self.play(FadeOut(co_grp, shift=RIGHT * 0.45), state.animate.set_opacity(1.0), run_time=0.5)
        self.finish()


# ==============================================================================
# S14: Close — Corner badge expands into HopLadder with all four rungs filled
# ==============================================================================
class S14Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        scope = _safe_scope("schematic")
        self.add(badge, scope)

        state = make_close_plot()
        self.add(state)

        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(
            rungs, here=3,
            x=-5.75, y_bottom=-2.45, spacing=1.42, text_w=4.95, hex_h=0.68,
            level_size=22, title_size=22, note_size=22,
        )

        # Expand badge into full HopLadder and fill rung 0 on "imed"
        self.at("imed")
        self.play(FadeOut(badge), FadeIn(lad), run_time=0.65)
        self.play(FadeIn(lad.fill(0, "Some measurements count more")), run_time=0.4)

        self.at("gathers")
        self.play(FadeIn(lad.fill(1, "Find studies and compare results")), run_time=0.4)

        self.at("fairly")
        self.play(FadeIn(lad.fill(2, "Weight results by precision")), run_time=0.4)

        self.at("lets")
        self.play(FadeIn(lad.fill(3, "Check errors and real differences")), run_time=0.4)
        self.play(
            state.bar_b.animate.set_stroke(width=10),
            state.mark_b.animate.scale(1.20),
            rate_func=there_and_back,
            run_time=0.65,
        )
        self.play(state.diamond.animate.scale(1.30), rate_func=there_and_back, run_time=0.65)
        self.finish()


# ==============================================================================
# S15: Standard EndCard (exact endLine from script.json, no construct override)
# ==============================================================================
class S15End(EndCard):
    LINE = "Meta-analysis gathers studies fairly, then lets the more precise results count more."
