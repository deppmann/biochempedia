"""
Transmission Electron Microscopy: Seeing Inside Cells
=====================================================

COLOUR MAP (one colour per concept for the entire film):
- Dark slate background : BG (#0f1117)
- Light / light limit   : VIOLET (#B07CFF)
- Electrons / TEM beam  : CYAN (#3CE0F5)
- Cell membranes        : GOLD (#D4A843)  (diagrams, and gold leaders in grayscale images)
- Plastic / block       : BLUE (#3B78D8)  (distinct royal blue, far from CYAN)
- Distance measurements : GREEN (#6ED46E)
- Prep damage/artifact  : ORANGE (#F28C38)
- Grayscale TEM images  : TEM_FIELD (#C8CED8) bright field, TEM_DARK (#1E222A) stained membranes,
                          TEM_MID (#7A8290) light tissue, STAIN_GRAY (#4A515E) heavy metal stain

ONE WORLD, CARRIED:
A schematic cell cross-section with a signature pair of close parallel GOLD internal membranes.
Every light-microscope view blurs those two membranes into one fuzzy band; every TEM view resolves
them into two distinct dark parallel lines separated by a pale gap.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
- s00_g7_hook          : Cell view zooms smoothly into the fuzzy internal patch; question mark appears.
- s02_g7_tiles         : Side-by-side LM vs sharp TEM view; tile mosaic computed from the two GOLD shapes
                         subdivides from 5×5 (joined) to 10×10 to 20×20 (distinct gap), then dissolves back.
- s03_g7_waves         : Traveling VIOLET light wave and CYAN electron wave (phase ValueTracker) with
                         crest-to-crest markers; fuzzy patch morphs into sharp two-line TEM view.
- s04_hs_preserve      : Hex hops Grade 7→High school. Cell zooms out; translucent slice outline + CYAN
                         beam arrows appear & fade; fixing liquid diffuses inward stopping internal drift;
                         clear replacement liquid enters as H₂O symbols leave; BLUE plastic infiltrates & hardens.
- s05_hs_image         : Schematic knife cuts a thin slice onto a support grid; heavy-metal stain darkens
                         the membranes; side-view TEM column streams CYAN electrons through lenses; scattered
                         rays stop at the aperture while transmitted rays build the bright-field detector image.
- s06_hs_uses          : Three compact schematic icons (pathologist, virologist, cell biologist) pop in
                         in spoken order beside the central TEM image and exit when the sentence ends.
- s07_col_readout      : Hex hops High school→College. Column inset streams CYAN electrons (transmitted vs
                         aperture-blocked) mapped to bright vs dark detector bands; swaps to side-view depth
                         projection onto a flat plane; expands to grayscale membranes with temporary GOLD leaders.
- s08_col_predict      : Exact-scale GREEN 100 nm bar (BAR_100 = 1.6) below two membranes separated by
                         EXACTLY GAP_50 = 0.8 (computed = BAR_100 / 2). Ticks, dotted guides & half-span proof.
- s10_col_answer       : Scale bar splits in half and slides over the gap (100 nm ÷ 2 = 50 nm); 50 nm bracket
                         is joined by a 4× wider (LIMIT_200 = 3.2) "Light limit: about 200 nm" bracket; both
                         clear to equal-scale LM (lines merge/blur) vs TEM (lines stay sharp) views.
- s11_grad_preservation: Hex hops College→Graduate. Left chemical sample diffuses fixative slowly and shows
                         ORANGE distortion outline; right rapid-freezing sample halts internal drift instantly,
                         is carried frozen into BLUE plastic, both sectioned to reveal matching TEM gaps.
- s12_grad_limit       : Freezing panel swaps to dashed hypothetical (no gap) while chemical gap gets ORANGE
                         "possible damage"; 4 cell sections highlight matched features in sequence; collapses
                         to one static "Single snapshot"; 3 static snapshots sit under timeline "time 1, 2, 3".
- s13_grad_enabled     : Three compact static schematic icons (ER sheets, vesicle recycling, apoptosis) pop in
                         in spoken order below the TEM image and exit as the line ends.
- s14_close            : Corner badge expands into full HopLadder (here=3) revealing all four rungs on cue
                         as the cell zooms into the patch and resolves into the sharp two-line TEM image.
"""
import numpy as np
from bp_parts import *       # noqa: F401,F403
from bp_ladder import HopLadder

# ---------------------------------------------------------------------------
# Film Colour Map
# ---------------------------------------------------------------------------
VIOLET = "#B07CFF"       # light / light wave / light-microscope limit
CYAN = "#3CE0F5"         # electrons / TEM beam / electron wave
BLUE_PLASTIC = "#3B78D8" # plastic embedding medium & hardened block
GREEN_MEAS = "#6ED46E"   # distance measurements, scale bar, ticks, brackets
ORANGE_DMG = "#F28C38"   # damage / distortion during preparation
TEM_FIELD = "#C8CED8"    # bright-field grayscale TEM background
TEM_DARK = "#1E222A"     # stained membranes in grayscale TEM views
TEM_MID = "#7A8290"      # lightly stained cytoplasm/structures
STAIN_GRAY = "#4A515E"   # heavy metal stain marks
LM_BG = "#2A2538"        # soft violet-tinted light-microscope field
LM_BAND = "#8D84A8"      # fuzzy unresolved band in light-microscope view

# Exact geometry constants for s08_col_predict, s09_pause, s10_col_answer
BAR_100 = 1.60                  # scene units for 100 nm scale bar
GAP_50 = BAR_100 / 2.0          # EXACTLY 0.80 scene units (50 nm)
LIMIT_200 = BAR_100 * 2.0       # EXACTLY 3.20 scene units (200 nm = 4 × 50 nm)

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ---------------------------------------------------------------------------
# Level Badge (single helper used by every spoken scene after title & pause)
# Box target: x in [-6.3, -3.6], y in [1.7, 3.5]
# Top-right corner stays completely empty for the encode-time Hex mark.
# ---------------------------------------------------------------------------
def level_badge(level_idx, x=-6.02, y_bottom=1.90, spacing=0.40):
    half = 0.17
    n = 4
    top = y_bottom + (n - 1) * spacing
    rails = VGroup(*[
        Line([x + s * half, y_bottom - 0.12, 0], [x + s * half, top + 0.30, 0],
             color=TEXT, stroke_width=2.6)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bottom + i * spacing, 0], [x + half, y_bottom + i * spacing, 0],
             color=TEXT, stroke_width=3.2)
        for i in range(n)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([x - half * 0.85, y_bottom + level_idx * spacing, 0],
                [x + half * 0.85, y_bottom + level_idx * spacing, 0],
                color=GOLD, stroke_width=3.6)
    hx = hex_mascot(0.36)
    hx.move_to([x, y_bottom + level_idx * spacing + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True
    gold.layout_ok = True
    ladder = VGroup(rails, rungs, gold, hx)
    label = T(LEVEL_NAMES[level_idx], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.22, y_bottom + 1.5 * spacing + 0.04, 0], aligned_edge=LEFT)
    g = VGroup(ladder, label)
    g.ladder = ladder
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = label
    g.x = x
    g.y_bottom = y_bottom
    g.spacing = spacing
    g.half = half
    g.level_idx = level_idx
    return g


def badge_hop(scene, badge, new_idx, run_time=0.6):
    """Hop Hex up one rung in a short arc, move GOLD line, swap label, pulse scale briefly."""
    new_y = badge.y_bottom + new_idx * badge.spacing
    new_pos = np.array([badge.x, new_y + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[new_idx], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([badge.x + badge.half + 0.22, badge.y_bottom + 1.5 * badge.spacing + 0.04, 0],
                      aligned_edge=LEFT)
    old_label = badge.label
    center_lad = np.array([badge.x, badge.y_bottom + 1.5 * badge.spacing, 0])
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(new_pos),
        badge.gold.animate.move_to([badge.x, new_y, 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_label
    badge.level_idx = new_idx
    scene.play(
        badge.ladder.animate.scale(1.18, about_point=center_lad),
        rate_func=there_and_back,
        run_time=0.22,
    )


# ---------------------------------------------------------------------------
# Reusable Schematic Cell / Patch / Wave / Mosaic Builders
# ---------------------------------------------------------------------------
def make_membrane_pair(center=ORIGIN, height=1.8, gap=0.38, thickness=0.14, color=GOLD, opacity=1.0):
    """Two parallel slightly curved or straight schematic membrane bars facing each other."""
    c = np.array(center, dtype=float)
    w_bar = thickness
    left_bar = RoundedRectangle(
        corner_radius=0.05, width=w_bar, height=height,
        stroke_color=color, stroke_width=0, fill_color=color, fill_opacity=opacity,
    ).move_to(c + LEFT * (gap / 2 + w_bar / 2))
    right_bar = RoundedRectangle(
        corner_radius=0.05, width=w_bar, height=height,
        stroke_color=color, stroke_width=0, fill_color=color, fill_opacity=opacity,
    ).move_to(c + RIGHT * (gap / 2 + w_bar / 2))
    return VGroup(left_bar, right_bar)


def make_cell_cross_section(center=ORIGIN, radius=2.1, membrane_color=GOLD, bg_fill="#1A202C",
                            show_patch_ring=False):
    """Generic schematic cell cross-section with nucleus, faint organelles, and signature GOLD membrane pair."""
    c = np.array(center, dtype=float)
    outer = Ellipse(width=radius * 2.25, height=radius * 1.75,
                    stroke_color=membrane_color, stroke_width=4.0,
                    fill_color=bg_fill, fill_opacity=0.92).move_to(c)
    nucleus = Ellipse(width=radius * 0.72, height=radius * 0.58,
                      stroke_color=membrane_color, stroke_width=2.6,
                      fill_color="#252D3D", fill_opacity=0.85).move_to(c + LEFT * (radius * 0.42) + UP * (radius * 0.08))
    mito1 = Ellipse(width=radius * 0.36, height=radius * 0.18,
                    stroke_color=membrane_color, stroke_width=2.0,
                    fill_color="#222938", fill_opacity=0.7).rotate(0.4).move_to(c + RIGHT * (radius * 0.12) + DOWN * (radius * 0.48))
    mito2 = Ellipse(width=radius * 0.30, height=radius * 0.16,
                    stroke_color=membrane_color, stroke_width=2.0,
                    fill_color="#222938", fill_opacity=0.7).rotate(-0.5).move_to(c + LEFT * (radius * 0.18) + UP * (radius * 0.52))
    # Signature parallel internal membranes on the right-center of the cell
    pair_center = c + RIGHT * (radius * 0.46) + UP * (radius * 0.04)
    pair = make_membrane_pair(pair_center, height=radius * 0.62, gap=radius * 0.14,
                              thickness=radius * 0.055, color=membrane_color)
    g = VGroup(outer, nucleus, mito1, mito2, pair)
    g.outer = outer
    g.nucleus = nucleus
    g.organelles = VGroup(nucleus, mito1, mito2)
    g.pair = pair
    g.pair_center = pair_center
    if show_patch_ring:
        ring = Circle(radius=radius * 0.38, stroke_color=VIOLET, stroke_width=2.5,
                      fill_opacity=0).move_to(pair_center)
        g.add(ring)
        g.patch_ring = ring
    return g


def make_lm_patch(center=ORIGIN, width=3.4, height=2.6, blur_level=1.0):
    """Schematic light-microscope view: two close membranes blurred into one fuzzy band."""
    c = np.array(center, dtype=float)
    frame = RoundedRectangle(corner_radius=0.14, width=width, height=height,
                             stroke_color=VIOLET, stroke_width=3.0,
                             fill_color=LM_BG, fill_opacity=1.0).move_to(c)
    layers = VGroup()
    h = height * 0.72
    if blur_level > 0.01:
        for i, (bw, op) in enumerate([(1.35, 0.14), (1.05, 0.22), (0.78, 0.32), (0.54, 0.42), (0.34, 0.52)]):
            layers.add(RoundedRectangle(
                corner_radius=bw * 0.42, width=bw * blur_level + 0.12, height=h + bw * 0.22,
                stroke_width=0, fill_color=LM_BAND, fill_opacity=op,
            ).move_to(c))
    g = VGroup(frame, layers)
    g.frame = frame
    g.layers = layers
    return g


def make_tem_patch(center=ORIGIN, width=3.4, height=2.6, gap=0.52, bar_w=0.22, stroke_color=GREY):
    """Schematic bright-field grayscale TEM view with EXACT inner facing gap = `gap`."""
    c = np.array(center, dtype=float)
    frame = RoundedRectangle(corner_radius=0.14, width=width, height=height,
                             stroke_color=stroke_color, stroke_width=2.8,
                             fill_color=TEM_FIELD, fill_opacity=1.0).move_to(c)
    bar_h = height * 0.74
    left_bar = Rectangle(width=bar_w, height=bar_h, stroke_width=0,
                         fill_color=TEM_DARK, fill_opacity=0.96).move_to(c + LEFT * (gap / 2 + bar_w / 2))
    right_bar = Rectangle(width=bar_w, height=bar_h, stroke_width=0,
                          fill_color=TEM_DARK, fill_opacity=0.96).move_to(c + RIGHT * (gap / 2 + bar_w / 2))
    bars = VGroup(left_bar, right_bar)
    g = VGroup(frame, bars)
    g.frame = frame
    g.left_bar = left_bar
    g.right_bar = right_bar
    g.bars = bars
    return g


def make_mosaic_grid(center, side, n_grid, color=GOLD):
    """Compute an n_grid × n_grid mosaic sampling two neighboring GOLD shapes inside [-0.5, 0.5]^2."""
    c = np.array(center, dtype=float)
    # Underlying true shapes in normalized patch coords [-0.5, 0.5]:
    # Left shape: x in [-0.36, -0.10], y in [-0.36, 0.36]
    # Right shape: x in [0.10, 0.36], y in [-0.36, 0.36]
    # Gap width = 0.20 -> at n=5 (tile width 0.20), center tiles touch/bridge; at n=10/20, gap opens cleanly!
    cell_s = side / n_grid
    tiles = VGroup()
    x0 = c[0] - side / 2
    y0 = c[1] - side / 2
    for r in range(n_grid):
        for col in range(n_grid):
            nx = (col + 0.5) / n_grid - 0.5
            ny = (r + 0.5) / n_grid - 0.5
            if n_grid <= 6:
                half = 0.5 / n_grid
                in_left = (nx + half > -0.36 and nx - half < -0.10 and abs(ny) < 0.36)
                in_right = (nx + half > 0.10 and nx - half < 0.36 and abs(ny) < 0.36)
            else:
                in_left = (-0.36 <= nx <= -0.10 and abs(ny) < 0.36)
                in_right = (0.10 <= nx <= 0.36 and abs(ny) < 0.36)
            hit = in_left or in_right
            fill_c = color if hit else "#1B202B"
            op = 0.92 if hit else 0.72
            sq = Square(side_length=cell_s * 0.96, stroke_color="#0f1117", stroke_width=1.2 if n_grid <= 10 else 0.5,
                        fill_color=fill_c, fill_opacity=op)
            sq.move_to([x0 + (col + 0.5) * cell_s, y0 + (r + 0.5) * cell_s, 0])
            tiles.add(sq)
    return tiles


def make_wave(x0, x1, y, amp, wavelength, color, phase_tracker, width=4.8):
    """Traveling sine wave moving right as phase_tracker increases."""
    def _build():
        ph = phase_tracker.get_value()
        xs = np.linspace(x0, x1, 140)
        pts = [np.array([x, y + amp * np.sin(TAU * (x - x0) / wavelength - ph), 0.0]) for x in xs]
        m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
        m.set_points_as_corners(pts)
        return m
    return always_redraw(_build)


def make_double_arrow_marker(x0, x1, y, color, label_text=None):
    """Horizontal double-ended crest-to-crest wavelength marker."""
    arr = DoubleArrow([x0, y, 0], [x1, y, 0], buff=0, color=color, stroke_width=3.5,
                      tip_length=0.14, max_tip_length_to_length_ratio=0.35)
    t1 = Line([x0, y - 0.14, 0], [x0, y + 0.14, 0], color=color, stroke_width=2.8)
    t2 = Line([x1, y - 0.14, 0], [x1, y + 0.14, 0], color=color, stroke_width=2.8)
    g = VGroup(arr, t1, t2)
    if label_text:
        lab = T(label_text, size=24, color=color).next_to(arr, UP, buff=0.08)
        g.add(lab)
    return g


def make_bracket(x0, x1, y, color=GREEN_MEAS, label=None, label_parts=None, tick_dir=DOWN, buff=0.12):
    """Clean horizontal measurement bracket with optional single-colour or multi-colour label."""
    h = 0.18 * (1 if tick_dir[1] < 0 else -1)
    line = Line([x0, y, 0], [x1, y, 0], color=color, stroke_width=3.8)
    l_tick = Line([x0, y, 0], [x0, y + h, 0], color=color, stroke_width=3.8)
    r_tick = Line([x1, y, 0], [x1, y + h, 0], color=color, stroke_width=3.8)
    g = VGroup(line, l_tick, r_tick)
    mid = (x0 + x1) / 2
    if label is not None:
        lab = T(label, size=28, color=color, weight=BOLD).move_to([mid, y - h - 0.24, 0])
        g.add(lab)
    elif label_parts is not None:
        # list of (text, color)
        parts = VGroup(*[T(txt, size=26, color=col, weight=BOLD if col == color else NORMAL) for txt, col in label_parts])
        parts.arrange(RIGHT, buff=0.09).move_to([mid, y - h - 0.24, 0])
        g.add(parts)
    return g


def make_predict_backdrop(include_badge=True):
    """Exact shared backdrop for s08_col_predict end and s09_pause."""
    g = VGroup()
    if include_badge:
        g.add(level_badge(2))
    g.add(scope_tag("schematic"))
    img_c = np.array([0.0, 0.55, 0.0])
    tem = make_tem_patch(img_c, width=6.2, height=3.4, gap=GAP_50, bar_w=0.34, stroke_color=GREY)
    g.add(tem)

    bar_y = img_c[1] - 2.08
    bar = Line([img_c[0] - BAR_100 / 2, bar_y, 0], [img_c[0] + BAR_100 / 2, bar_y, 0],
               color=GREEN_MEAS, stroke_width=6.0)
    bar_l = Line([img_c[0] - BAR_100 / 2, bar_y - 0.12, 0], [img_c[0] - BAR_100 / 2, bar_y + 0.12, 0],
                 color=GREEN_MEAS, stroke_width=3.5)
    bar_r = Line([img_c[0] + BAR_100 / 2, bar_y - 0.12, 0], [img_c[0] + BAR_100 / 2, bar_y + 0.12, 0],
                 color=GREEN_MEAS, stroke_width=3.5)
    bar_lab = M("100 nm", size=26, color=GREEN_MEAS).next_to(bar, DOWN, buff=0.14)
    g.add(bar, bar_l, bar_r, bar_lab)

    # Measurement ticks at facing edges + dotted guides down to bar
    gx0 = img_c[0] - GAP_50 / 2
    gx1 = img_c[0] + GAP_50 / 2
    edge_y = img_c[1] - 0.65
    t_l = Line([gx0, edge_y - 0.12, 0], [gx0, edge_y + 0.12, 0], color=GREEN_MEAS, stroke_width=4.0)
    t_r = Line([gx1, edge_y - 0.12, 0], [gx1, edge_y + 0.12, 0], color=GREEN_MEAS, stroke_width=4.0)
    d_l = DashedLine([gx0, edge_y - 0.14, 0], [gx0, bar_y + 0.08, 0], color=GREEN_MEAS, stroke_width=2.6, dash_length=0.10)
    d_r = DashedLine([gx1, edge_y - 0.14, 0], [gx1, bar_y + 0.08, 0], color=GREEN_MEAS, stroke_width=2.6, dash_length=0.10)
    span_hl = Line([gx0, bar_y, 0], [gx1, bar_y, 0], color=TEXT, stroke_width=3.0)
    g.add(t_l, t_r, d_l, d_r, span_hl)
    return g


def make_electron_stream(x_positions, y_top, y_bot, phase_tracker, color=CYAN, radius=0.065, speed=1.0):
    """Animated row/columns of CYAN electron dots traveling vertically downward."""
    def _build():
        ph = phase_tracker.get_value() * speed
        grp = VGroup()
        span = y_top - y_bot
        for i, x in enumerate(x_positions):
            for k in range(3):
                frac = (ph + k / 3.0 + (i * 0.17)) % 1.0
                y = y_top - frac * span
                grp.add(Dot([x, y, 0], radius=radius, color=color, fill_opacity=0.92))
        return grp
    return always_redraw(_build)


# ===========================================================================
# SCENES
# ===========================================================================

class S00G7Hook(SpokenScene):
    def construct(self):
        # No level badge on the hook (TASK.md rule)
        cell = make_cell_cross_section(ORIGIN + DOWN * 0.15, radius=2.35, show_patch_ring=False)
        lm_title = T("Light microscope", size=30, color=VIOLET, weight=BOLD).move_to([0, 3.15, 0])
        tag = scope_tag("schematic")

        # Soft fuzzy patch inside the cell at the pair_center
        fuzzy_in_cell = VGroup()
        for bw, op in [(0.75, 0.22), (0.52, 0.34), (0.34, 0.48)]:
            fuzzy_in_cell.add(RoundedRectangle(
                corner_radius=bw * 0.4, width=bw, height=1.25,
                stroke_width=0, fill_color=LM_BAND, fill_opacity=op,
            ).move_to(cell.pair_center))
        patch_ring = Circle(radius=0.82, stroke_color=VIOLET, stroke_width=3.0, fill_opacity=0).move_to(cell.pair_center)
        world = VGroup(cell, fuzzy_in_cell, patch_ring)

        self.play(FadeIn(world), FadeIn(lm_title), FadeIn(tag), run_time=0.7)

        self.at("tiny parts blur")
        # Smoothly zoom into the fuzzy patch; enlarge patch while keeping its blur!
        target_shift = -cell.pair_center + DOWN * 0.1
        self.play(
            world.animate.shift(target_shift).scale(2.55, about_point=DOWN * 0.1),
            run_time=1.8,
            rate_func=smooth,
        )

        self.at("how can we see")
        q_mark = T("?", size=96, color=GOLD, weight=BOLD).move_to([2.9, 0.2, 0])
        self.play(FadeIn(q_mark, scale=0.7), run_time=0.5)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Transmission Electron Microscopy: Seeing Inside Cells"


class S02G7Tiles(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")

        # Left fuzzy view labeled 'Light microscope'
        lm_c = np.array([-2.3, -0.25, 0.0])
        lm_view = make_lm_patch(lm_c, width=3.5, height=2.9, blur_level=1.0)
        lm_lbl = T("Light microscope", size=28, color=VIOLET, weight=BOLD).next_to(lm_view, UP, buff=0.22)

        self.add(badge, tag)
        self.play(FadeIn(lm_view), FadeIn(lm_lbl), run_time=0.6)

        self.at("electrons instead of light")
        tem_c = np.array([2.5, -0.25, 0.0])
        tem_view = make_tem_patch(tem_c, width=3.5, height=2.9, gap=0.60, bar_w=0.28, stroke_color=CYAN)
        tem_lbl = T("TEM", size=30, color=CYAN, weight=BOLD).next_to(tem_view, UP, buff=0.22)
        self.play(FadeIn(tem_view, shift=RIGHT * 0.2), FadeIn(tem_lbl), run_time=0.7)

        def build_tile_mosaic(center, side, n_grid, color=GOLD):
            """Area-sampled n_grid × n_grid mosaic of the same two GOLD shapes.

            Shapes in normalized [-0.5, 0.5]^2:
              left  = x in [-0.36, -0.06], y in [-0.36, 0.36]
              right = x in [ 0.06,  0.36], y in [-0.36, 0.36]
            At n=5 (tile width 0.20), the center column [-0.10, 0.10] overlaps both shapes
            (40% coverage), so coarse tiles blend the two shapes into one joined gold block.
            At n=15 and n=21, the center column(s) fall inside the [-0.06, 0.06] gap (0% coverage),
            revealing the two separate shapes with a clear dark gap.
            """
            c = np.array(center, dtype=float)
            cell_s = side / n_grid
            x0 = c[0] - side / 2
            y0 = c[1] - side / 2
            tiles = VGroup()
            shapes_x = [(-0.36, -0.06), (0.06, 0.36)]
            stroke_w = 1.6 if n_grid <= 5 else (0.9 if n_grid <= 15 else 0.5)
            for r in range(n_grid):
                ny0 = r / n_grid - 0.5
                ny1 = (r + 1) / n_grid - 0.5
                oy = max(0.0, min(ny1, 0.36) - max(ny0, -0.36))
                for col in range(n_grid):
                    nx0 = col / n_grid - 0.5
                    nx1 = (col + 1) / n_grid - 0.5
                    ox = sum(max(0.0, min(nx1, sx1) - max(nx0, sx0)) for sx0, sx1 in shapes_x)
                    cov = (ox * oy) / (cell_s / side) ** 2
                    if cov >= 0.38:
                        fill_c = color
                        op = 0.92 if cov >= 0.7 else 0.80
                    else:
                        fill_c = "#1B202B"
                        op = 0.78
                    sq = Square(
                        side_length=cell_s * 0.96,
                        stroke_color="#0f1117",
                        stroke_width=stroke_w,
                        fill_color=fill_c,
                        fill_opacity=op,
                    )
                    sq.move_to([x0 + (col + 0.5) * cell_s, y0 + (r + 0.5) * cell_s, 0])
                    tiles.add(sq)
            return tiles

        self.at("picture made of tiles")
        # Clear LM/TEM side by side and assemble coarse tile mosaic (5x5 -> blended into one block)
        mosaic_c = np.array([0.3, -0.35, 0.0])
        mosaic_side = 4.1
        m5 = build_tile_mosaic(mosaic_c, mosaic_side, 5, color=GOLD)
        mosaic_lbl = T("Coarse tiles (analogy)", size=28, color=GOLD, weight=BOLD).next_to(m5, UP, buff=0.22)
        self.play(
            FadeOut(VGroup(lm_view, lm_lbl, tem_view, tem_lbl)),
            FadeIn(m5, lag_ratio=0.02),
            FadeIn(mosaic_lbl),
            run_time=1.3,
        )

        self.at("smaller tiles")
        m15 = build_tile_mosaic(mosaic_c, mosaic_side, 15, color=GOLD)
        fine_lbl = T("Smaller tiles (analogy)", size=28, color=GOLD, weight=BOLD).next_to(m15, UP, buff=0.22)
        self.play(
            FadeOut(m5, run_time=0.35),
            FadeIn(m15, run_time=0.55),
            swap(mosaic_lbl, fine_lbl, run_time=0.6),
        )

        self.at("separate shapes")
        m21 = build_tile_mosaic(mosaic_c, mosaic_side, 21, color=GOLD)
        self.play(FadeOut(m15, run_time=0.35), FadeIn(m21, run_time=0.55))

        self.at("blend together")
        # Dissolve tiles back into the clear two-line grayscale image
        clear_tem = make_tem_patch(mosaic_c, width=4.2, height=3.3, gap=0.76, bar_w=0.36, stroke_color=CYAN)
        clear_lbl = T("TEM: separate shapes", size=28, color=CYAN, weight=BOLD).next_to(clear_tem, UP, buff=0.22)
        self.play(
            FadeOut(m21, run_time=0.45),
            FadeIn(clear_tem, run_time=0.55),
            swap(fine_lbl, clear_lbl, run_time=0.55),
        )
        self.finish()


class S03G7Waves(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Right side: patch starting blurry
        patch_c = np.array([3.65, -0.30, 0.0])
        lm_patch = make_lm_patch(patch_c, width=3.4, height=2.9, blur_level=1.0)
        patch_lbl = T("Light microscope", size=26, color=VIOLET, weight=BOLD).next_to(lm_patch, UP, buff=0.2)

        # Left side: traveling waves
        phase = ValueTracker(0.0)
        x0, x1 = -5.6, 1.05
        y_light = 0.50
        y_elec = -1.65
        wl_light = 2.60
        wl_elec = 0.82

        light_wave = make_wave(x0, x1, y_light, 0.42, wl_light, VIOLET, phase, width=5.0)
        elec_wave = make_wave(x0, x1, y_elec, 0.42, wl_elec, CYAN, phase, width=5.0)
        light_lbl = T("light", size=28, color=VIOLET, weight=BOLD).move_to([-4.9, y_light + 0.78, 0], aligned_edge=LEFT)
        elec_lbl = T("fast electrons", size=28, color=CYAN, weight=BOLD).move_to([-4.9, y_elec + 0.78, 0], aligned_edge=LEFT)

        self.add(lm_patch, patch_lbl, light_wave, elec_wave, light_lbl, elec_lbl)
        self.play(phase.animate.set_value(4.0), run_time=2.5, rate_func=linear)

        self.at("peaks are much closer")
        # Horizontal double-ended crest-to-crest markers BELOW each wave so labels above never collide
        c_l0 = x0 + wl_light * 0.65
        c_l1 = c_l0 + wl_light
        c_e0 = x0 + wl_elec * 2.2
        c_e1 = c_e0 + wl_elec
        m_light = make_double_arrow_marker(c_l0, c_l1, y_light - 0.68, VIOLET)
        m_elec = make_double_arrow_marker(c_e0, c_e1, y_elec - 0.68, CYAN)
        self.play(
            phase.animate.set_value(9.0),
            FadeIn(m_light),
            FadeIn(m_elec),
            run_time=2.4,
            rate_func=linear,
        )

        self.at("tiny details")
        tem_patch = make_tem_patch(patch_c, width=3.4, height=2.9, gap=0.62, bar_w=0.28, stroke_color=CYAN)
        tem_lbl = T("TEM", size=28, color=CYAN, weight=BOLD).next_to(tem_patch, UP, buff=0.2)
        self.play(
            phase.animate.set_value(13.5),
            FadeOut(lm_patch),
            FadeIn(tem_patch),
            swap(patch_lbl, tem_lbl, run_time=0.6),
            run_time=2.0,
            rate_func=linear,
        )
        # Continue gentle wave travel until end of narration
        rem = max(0.3, self.narration_s - self.elapsed())
        self.play(phase.animate.set_value(13.5 + rem * 2.1), run_time=rem, rate_func=linear)
        self.finish()


class S04HsPreserve(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # starts on Grade 7!
        tag = scope_tag("schematic")
        cell_c = np.array([0.4, -0.35, 0.0])
        cell = make_cell_cross_section(cell_c, radius=2.15, membrane_color=GOLD)

        self.add(badge, tag, cell)
        self.at("to see inside")
        badge_hop(self, badge, 1, run_time=0.6)

        # Translucent slice outline + hypothetical parallel CYAN electron arrows
        slice_box = Rectangle(width=0.65, height=4.4, stroke_color=CYAN, stroke_width=2.6,
                              fill_color=CYAN, fill_opacity=0.14).move_to(cell.pair_center)
        arrows = VGroup(*[
            Arrow(cell.pair_center + LEFT * 1.45 + UP * dy,
                  cell.pair_center + RIGHT * 1.45 + UP * dy,
                  buff=0, color=CYAN, stroke_width=3.2, tip_length=0.16)
            for dy in (-0.9, -0.3, 0.3, 0.9)
        ])
        self.play(FadeIn(slice_box), FadeIn(arrows), run_time=0.7)

        self.at("chemicals hold")
        # Fade hypothetical guides out with cell intact
        self.play(FadeOut(slice_box), FadeOut(arrows), run_time=0.5)

        # Fixing liquid diffuses inward from edges; structures settle
        fix_ring = Ellipse(width=cell.outer.width + 1.1, height=cell.outer.height + 0.9,
                           stroke_color=GREY, stroke_width=0, fill_color=GREY, fill_opacity=0.22).move_to(cell_c)
        fix_lbl = T("Fixing liquid", size=28, color=TEXT, weight=BOLD).move_to([3.7, 2.2, 0])
        self.play(FadeIn(fix_ring), FadeIn(fix_lbl), run_time=0.6)
        self.play(fix_ring.animate.scale(0.84), run_time=1.0, rate_func=smooth)

        self.at("membranes")
        # GOLD leaders label the two neighboring internal membranes
        p_left = cell.pair[0]
        p_right = cell.pair[1]
        mem_lbl_l = T("membrane", size=24, color=GOLD, weight=BOLD).move_to([cell.pair_center[0] - 0.1, -2.55, 0])
        lead_l = Line(mem_lbl_l.get_top() + LEFT * 0.18 + UP * 0.04, p_left.get_bottom() + DOWN * 0.04,
                      color=GOLD, stroke_width=2.5)
        lead_r = Line(mem_lbl_l.get_top() + RIGHT * 0.18 + UP * 0.04, p_right.get_bottom() + DOWN * 0.04,
                      color=GOLD, stroke_width=2.5)
        self.play(FadeIn(mem_lbl_l), Create(lead_l), Create(lead_r), run_time=0.6)

        self.at("another liquid")
        # Replacement liquid flows in as water symbols flow out (positioned clear of membrane leaders!)
        rep_lbl = T("Replace water", size=28, color=TEXT, weight=BOLD).move_to([3.7, 2.2, 0])
        water_dots = VGroup(*[
            T("H₂O", size=22, color=TEAL).move_to(cell_c + np.array([dx, dy, 0]))
            for dx, dy in [(-2.95, 1.05), (2.95, 1.05), (-2.95, -0.95), (2.95, -0.85)]
        ])
        self.play(
            swap(fix_lbl, rep_lbl, run_time=0.5),
            FadeIn(water_dots, run_time=0.4),
        )
        self.play(
            *[w.animate.shift((w.get_center() - cell_c) * 0.40).set_opacity(0.0) for w in water_dots],
            FadeOut(fix_ring),
            FadeOut(VGroup(mem_lbl_l, lead_l, lead_r)),
            run_time=1.3,
            rate_func=smooth,
        )

        self.at("plastic can soak")
        # BLUE plastic infiltrates and hardens into a cuttable block
        block = RoundedRectangle(corner_radius=0.14, width=5.6, height=4.1,
                                 stroke_color=BLUE_PLASTIC, stroke_width=4.0,
                                 fill_color=BLUE_PLASTIC, fill_opacity=0.28).move_to(cell_c)
        plastic_lbl = T("Plastic block", size=28, color=BLUE_PLASTIC, weight=BOLD).move_to([3.7, 2.2, 0])
        self.play(
            FadeIn(block, scale=1.08),
            swap(rep_lbl, plastic_lbl, run_time=0.6),
            run_time=1.2,
            rate_func=smooth,
        )
        self.finish()


class S05HsImage(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Hardened BLUE block carried from S04 with the full intact cell (outer, nucleus, organelles, GOLD pair)
        cell_c = np.array([0.1, -0.35, 0.0])
        cell = make_cell_cross_section(cell_c, radius=2.05, membrane_color=GOLD)
        block_w, block_h = 5.4, 3.9
        block = RoundedRectangle(corner_radius=0.14, width=block_w, height=block_h,
                                 stroke_color=BLUE_PLASTIC, stroke_width=4.0,
                                 fill_color=BLUE_PLASTIC, fill_opacity=0.28).move_to(cell_c)
        blk_lbl = T("Plastic block", size=28, color=BLUE_PLASTIC, weight=BOLD).next_to(block, UP, buff=0.2)
        self.add(cell, block, blk_lbl)

        self.at("knife")
        # Schematic blade aligned to slice through the GOLD membrane pair
        slice_x = cell.pair_center[0]
        slice_w = 0.68
        block_top = cell_c[1] + block_h / 2
        block_bot = cell_c[1] - block_h / 2
        cut_x_left = slice_x - slice_w / 2
        cut_x_right = slice_x + slice_w / 2

        blade_w = max(0.95, (block.get_right()[0] + 0.18) - cut_x_right)
        knife_blade = Polygon(
            [0.0, 0.0, 0], [blade_w, 0.55, 0], [blade_w, 0.12, 0],
            color=TEXT, stroke_width=2.4, fill_color=GREY, fill_opacity=0.92,
        )
        knife_lbl = T("knife", size=24, color=TEXT, weight=BOLD).next_to(knife_blade, RIGHT, buff=0.14)
        knife = VGroup(knife_blade, knife_lbl).move_to([cut_x_right + blade_w / 2, block_top + 0.35, 0])
        # Shift so blade tip points right at the cut plane while label stays clear outside the block
        knife.shift(LEFT * (knife_blade.get_left()[0] - cut_x_right))

        # Cut line and detached thin section (grows downward as knife slices)
        cut_progress = ValueTracker(0.0)
        def _build_cut_strip():
            f = cut_progress.get_value()
            h = max(0.01, block_h * f)
            y_mid = block_top - h / 2
            strip = Rectangle(
                width=slice_w, height=h,
                stroke_color=CYAN, stroke_width=2.4,
                fill_color=BLUE_PLASTIC, fill_opacity=0.42,
            ).move_to([slice_x, y_mid, 0])
            return strip

        def _build_cut_line():
            f = cut_progress.get_value()
            y_end = block_top - block_h * f
            return Line([cut_x_left, block_top, 0], [cut_x_left, y_end, 0],
                        color=CYAN, stroke_width=3.2)

        cut_strip_dyn = always_redraw(_build_cut_strip)
        cut_line_dyn = always_redraw(_build_cut_line)

        self.play(FadeIn(knife), run_time=0.35)
        self.add(cut_strip_dyn, cut_line_dyn)
        self.play(
            cut_progress.animate.set_value(1.0),
            knife.animate.shift(DOWN * (block_h + 0.35)),
            run_time=1.35,
            rate_func=linear,
        )

        # Replace dynamic strip with solid movable thin section + its copy of the GOLD membrane pair
        self.remove(cut_strip_dyn, cut_line_dyn)
        slice_strip = Rectangle(
            width=slice_w, height=block_h,
            stroke_color=CYAN, stroke_width=2.8,
            fill_color=BLUE_PLASTIC, fill_opacity=0.45,
        ).move_to([slice_x, cell_c[1], 0])
        slice_pair = make_membrane_pair(cell.pair_center, height=cell.pair.height, gap=0.32,
                                        thickness=cell.pair[0].width, color=GOLD)
        detached_slice = VGroup(slice_strip, slice_pair)
        self.add(detached_slice)

        # Visibly detach the cut slice to the right off the block face while knife withdraws
        self.play(
            detached_slice.animate.shift(RIGHT * 2.15),
            knife.animate.shift(RIGHT * 0.55 + DOWN * 0.3),
            FadeOut(knife),
            run_time=0.75,
            rate_func=smooth,
        )

        # Clear the plastic block, cell remainder, and 'Plastic block' label BEFORE the support grid enters
        self.play(
            FadeOut(block),
            FadeOut(cell),
            FadeOut(blk_lbl),
            run_time=0.45,
        )

        # Thin slice settles cleanly onto the centered support grid (no lingering 'Plastic block' label!)
        grid_c = np.array([0.3, -0.1, 0.0])
        grid = Circle(radius=1.35, stroke_color=GREY, stroke_width=4.5, fill_opacity=0).move_to(grid_c)
        grid_bars = VGroup(
            Line(grid_c + LEFT * 1.35, grid_c + RIGHT * 1.35, stroke_color=GREY, stroke_width=2.6),
            Line(grid_c + DOWN * 1.35, grid_c + UP * 1.35, stroke_color=GREY, stroke_width=2.6),
        )
        grid_lbl = T("Support grid", size=26, color=GREY).next_to(grid, DOWN, buff=0.22)
        self.play(
            FadeIn(grid),
            FadeIn(grid_bars),
            FadeIn(grid_lbl),
            detached_slice.animate.move_to(grid_c).rotate(PI / 2).scale(0.62),
            run_time=0.95,
            rate_func=smooth,
        )
        pair = slice_pair

        self.at("heavy metal stains")
        # Dense gray stain marks darken the GOLD membranes
        stain_marks = VGroup(*[
            Dot(grid_c + np.array([dx, dy, 0]), radius=0.075, color=STAIN_GRAY, fill_opacity=0.95)
            for dx in (-0.42, -0.18, 0.14, 0.40) for dy in (-0.16, 0.16)
        ])
        stain_lbl = T("Heavy metal stain", size=28, color=TEXT, weight=BOLD).next_to(grid, UP, buff=0.22)
        self.play(FadeIn(stain_marks, lag_ratio=0.1), FadeIn(stain_lbl), run_time=1.0)

        self.at("magnetic lenses")
        # Transition into vertical side-view TEM column (shifted left so detector image never touches labels)
        self.play(FadeOut(VGroup(grid, grid_bars, grid_lbl, slice_strip, pair, stain_marks, stain_lbl)), run_time=0.5)

        col_x = -2.1
        gun = RoundedRectangle(corner_radius=0.1, width=1.1, height=0.45, stroke_color=CYAN,
                               stroke_width=2.8, fill_color=CYAN, fill_opacity=0.18).move_to([col_x, 2.75, 0])
        gun_lbl = T("electrons", size=24, color=CYAN).next_to(gun, RIGHT, buff=0.22)

        def make_lens(y, txt):
            l_box = VGroup(
                RoundedRectangle(corner_radius=0.12, width=1.0, height=0.34, stroke_color=GREY, stroke_width=2.5,
                                 fill_color="#252C3A", fill_opacity=0.9).move_to([col_x - 1.0, y, 0]),
                RoundedRectangle(corner_radius=0.12, width=1.0, height=0.34, stroke_color=GREY, stroke_width=2.5,
                                 fill_color="#252C3A", fill_opacity=0.9).move_to([col_x + 1.0, y, 0]),
            )
            lbl = T(txt, size=24, color=TEXT).next_to(l_box[0], LEFT, buff=0.2)
            return VGroup(l_box, lbl)

        lens1 = make_lens(1.75, "lens")
        sample = VGroup(
            Rectangle(width=1.8, height=0.16, stroke_color=BLUE_PLASTIC, stroke_width=2.0,
                      fill_color=BLUE_PLASTIC, fill_opacity=0.45).move_to([col_x, 0.72, 0]),
            Rectangle(width=0.24, height=0.20, stroke_width=0, fill_color=GOLD).move_to([col_x - 0.35, 0.72, 0]),
            Rectangle(width=0.24, height=0.20, stroke_width=0, fill_color=GOLD).move_to([col_x + 0.35, 0.72, 0]),
        )
        sample_lbl = T("thin slice", size=24, color=GOLD).next_to(sample[0], RIGHT, buff=0.22)

        # Aperture with central opening
        ap_y = -0.35
        ap = VGroup(
            Line([col_x - 1.5, ap_y, 0], [col_x - 0.42, ap_y, 0], color=TEXT, stroke_width=5.0),
            Line([col_x + 0.42, ap_y, 0], [col_x + 1.5, ap_y, 0], color=TEXT, stroke_width=5.0),
        )
        ap_lbl = T("aperture", size=24, color=TEXT).next_to(ap[1], RIGHT, buff=0.2)

        lens2 = make_lens(-1.35, "lens")
        detector = Rectangle(width=2.2, height=0.22, stroke_color=CYAN, stroke_width=2.5,
                             fill_color=TEM_FIELD, fill_opacity=0.95).move_to([col_x, -2.55, 0])
        det_lbl = T("detector", size=24, color=TEXT).next_to(detector, LEFT, buff=0.22)

        col_parts = VGroup(gun, gun_lbl, lens1, sample, sample_lbl, ap, ap_lbl, lens2, detector, det_lbl)
        self.play(FadeIn(col_parts), run_time=0.7)

        # Transmitted CYAN electron paths (center) + scattered blocked paths
        trans_rays = VGroup(*[
            Line([col_x + dx, 2.52, 0], [col_x + dx, -2.44, 0], color=CYAN, stroke_width=2.6)
            for dx in (-0.12, 0.0, 0.12)
        ])
        scat_l = Line([col_x - 0.35, 0.62, 0], [col_x - 1.05, ap_y, 0], color=CYAN, stroke_width=2.4)
        scat_r = Line([col_x + 0.35, 0.62, 0], [col_x + 1.05, ap_y, 0], color=CYAN, stroke_width=2.4)
        phase = ValueTracker(0.0)
        dots = make_electron_stream([col_x - 0.12, col_x, col_x + 0.12], 2.5, -2.4, phase, color=CYAN, radius=0.055)
        self.add(trans_rays, scat_l, scat_r, dots)
        self.play(phase.animate.set_value(1.5), run_time=1.8, rate_func=linear)

        self.at("detector to form")
        det_view = make_tem_patch([3.8, -0.4, 0], width=3.1, height=2.5, gap=0.62, bar_w=0.28, stroke_color=CYAN)
        dv_lbl = T("Image", size=28, color=TEXT, weight=BOLD).next_to(det_view, UP, buff=0.18)
        self.play(FadeIn(det_view), FadeIn(dv_lbl), phase.animate.set_value(3.0), run_time=1.6, rate_func=linear)
        self.finish()


class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        tem = make_tem_patch([0.3, 0.95, 0], width=4.1, height=2.7, gap=0.72, bar_w=0.32, stroke_color=CYAN)
        self.add(badge, tag, tem)

        row_y = -1.55

        # 1. Pathologist: tissue section with interrupted membrane
        p_c = np.array([-3.8, row_y, 0])
        p_box = RoundedRectangle(corner_radius=0.12, width=1.45, height=1.15, stroke_color=GREY,
                                 stroke_width=2.2, fill_color=TEM_FIELD, fill_opacity=0.22).move_to(p_c)
        p_mem = VGroup(
            Line(p_c + LEFT * 0.55, p_c + LEFT * 0.14, color=GOLD, stroke_width=4.5),
            Line(p_c + RIGHT * 0.14, p_c + RIGHT * 0.55, color=GOLD, stroke_width=4.5),
        )
        p_lbl = T("pathologist", size=26, color=TEXT).next_to(p_box, DOWN, buff=0.18)
        path_icon = VGroup(p_box, p_mem, p_lbl)

        # 2. Virologist: grid with tiny round virus particles
        v_c = np.array([0.0, row_y, 0])
        v_box = Circle(radius=0.60, stroke_color=GREY, stroke_width=2.6, fill_color=TEM_FIELD, fill_opacity=0.16).move_to(v_c)
        v_dots = VGroup(*[
            Circle(radius=0.10, stroke_color=CYAN, stroke_width=2.2, fill_color=TEM_DARK, fill_opacity=0.8).move_to(v_c + [dx, dy, 0])
            for dx, dy in [(-0.22, 0.18), (0.20, 0.14), (0.0, -0.20), (-0.22, -0.18), (0.24, -0.16)]
        ])
        v_lbl = T("virologist", size=26, color=TEXT).next_to(v_box, DOWN, buff=0.18)
        viro_icon = VGroup(v_box, v_dots, v_lbl)

        # 3. Cell biologist: cell section with GOLD internal membranes
        c_c = np.array([3.8, row_y, 0])
        c_box = Ellipse(width=1.55, height=1.15, stroke_color=GOLD, stroke_width=2.6, fill_color="#1A202C", fill_opacity=0.9).move_to(c_c)
        c_pair = make_membrane_pair(c_c, height=0.62, gap=0.20, thickness=0.07, color=GOLD)
        c_lbl = T("cell biologist", size=26, color=TEXT).next_to(c_box, DOWN, buff=0.18)
        cell_icon = VGroup(c_box, c_pair, c_lbl)

        self.at("pathologists")
        self.play(FadeIn(path_icon, shift=UP * 0.15), run_time=0.5)
        self.at("virologists")
        self.play(FadeIn(viro_icon, shift=UP * 0.15), run_time=0.5)
        self.at("cell biologists")
        self.play(FadeIn(cell_icon, shift=UP * 0.15), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(VGroup(path_icon, viro_icon, cell_icon)), run_time=0.5)
        self.finish()


class S07ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # starts on High school
        tag = scope_tag("schematic")
        tem_c = np.array([2.6, -0.25, 0.0])
        tem = make_tem_patch(tem_c, width=4.6, height=3.1, gap=0.78, bar_w=0.34, stroke_color=GREY)
        self.add(badge, tag, tem)

        self.at("regions that scatter")
        badge_hop(self, badge, 2, run_time=0.6)

        # Left column inset showing transmitted vs scattered rays
        ic = np.array([-3.0, -0.65, 0.0])
        i_frame = RoundedRectangle(corner_radius=0.14, width=3.5, height=3.2,
                                   stroke_color=GREY, stroke_width=2.2, fill_color="#141923", fill_opacity=0.95).move_to(ic)
        slice_bar = Rectangle(width=2.6, height=0.22, stroke_color=BLUE_PLASTIC, stroke_width=2.0,
                              fill_color=BLUE_PLASTIC, fill_opacity=0.55).move_to(ic + UP * 0.65)
        stained = Rectangle(width=0.44, height=0.26, stroke_width=0, fill_color=GOLD,
                            fill_opacity=1.0).move_to(ic + RIGHT * 0.55 + UP * 0.65).set_z_index(2)
        ap_l = Line(ic + LEFT * 1.45 + DOWN * 0.35, ic + LEFT * 0.22 + DOWN * 0.35, color=TEXT, stroke_width=4.0)
        ap_r = Line(ic + RIGHT * 0.22 + DOWN * 0.35, ic + RIGHT * 1.45 + DOWN * 0.35, color=TEXT, stroke_width=4.0)
        det = Line(ic + LEFT * 1.3 + DOWN * 1.25, ic + RIGHT * 1.3 + DOWN * 1.25, color=TEM_FIELD, stroke_width=5.0)
        scat_ray = Line(ic + RIGHT * 0.55 + UP * 0.52, ic + RIGHT * 1.15 + DOWN * 0.35, color=CYAN, stroke_width=2.8)
        phase = ValueTracker(0.0)
        stream = make_electron_stream([ic[0] - 0.55], ic[1] + 1.35, ic[1] - 1.20, phase, color=CYAN, radius=0.06)
        dark_lbl = T("fewer arrive → darker", size=24, color=TEXT).next_to(i_frame, UP, buff=0.16)
        inset1 = VGroup(i_frame, slice_bar, stained, ap_l, ap_r, det, scat_ray, dark_lbl)
        self.add(inset1, stream)
        rem_to_swap = max(0.5, self.t_of("through the slice's thickness") - self.elapsed() - 0.2)
        self.play(phase.animate.set_value(rem_to_swap * 1.1), run_time=rem_to_swap, rate_func=linear)

        self.at("through the slice's thickness")
        # Swap inset for side-view depth projection: two features at different depths -> SAME flat spot
        self.remove(stream)
        s_frame = RoundedRectangle(corner_radius=0.14, width=3.5, height=3.2,
                                   stroke_color=GREY, stroke_width=2.2, fill_color="#141923", fill_opacity=0.95).move_to(ic)
        thick_box = Rectangle(width=2.2, height=1.55, stroke_color=BLUE_PLASTIC, stroke_width=2.6,
                              fill_color=BLUE_PLASTIC, fill_opacity=0.25).move_to(ic + UP * 0.25)
        f1 = Dot(ic + UP * 0.72, radius=0.14, color=GOLD)
        f2 = Dot(ic + DOWN * 0.12, radius=0.14, color=GOLD)
        beam_line = DashedLine(ic + UP * 1.25, ic + DOWN * 1.12, color=CYAN, stroke_width=3.0, dash_length=0.12)
        plane = Line(ic + LEFT * 1.25 + DOWN * 1.15, ic + RIGHT * 1.25 + DOWN * 1.15, color=TEM_FIELD, stroke_width=6.0)
        proj_spot = Dot(ic + DOWN * 1.15, radius=0.14, color=TEM_DARK)
        flat_lbl = T("flattened image", size=24, color=TEXT).next_to(s_frame, DOWN, buff=0.16)
        proj_phase = ValueTracker(0.0)
        proj_dot = always_redraw(lambda: Dot(
            ic + UP * (1.20 - 2.35 * (proj_phase.get_value() % 1.0)),
            radius=0.075, color=CYAN, fill_opacity=0.95,
        ))
        inset2 = VGroup(s_frame, thick_box, beam_line, f1, f2, plane, proj_spot, flat_lbl)
        self.play(FadeOut(inset1), FadeIn(inset2), run_time=0.6)
        self.add(proj_dot)
        rem_to_mem = max(0.5, self.t_of("two neighboring membranes") - self.elapsed() - 0.2)
        self.play(proj_phase.animate.set_value(rem_to_mem * 0.9), run_time=rem_to_mem, rate_func=linear)
        self.remove(proj_dot)

        self.at("two neighboring membranes")
        # Retire inset, expand grayscale image cleanly at center, briefly show GOLD leaders OUTSIDE box
        big_c = np.array([0.0, 0.25, 0.0])
        big_tem = make_tem_patch(big_c, width=6.2, height=3.4, gap=GAP_50, bar_w=0.34, stroke_color=GREY)
        self.play(FadeOut(inset2), Transform(tem, big_tem), run_time=0.9, rate_func=smooth)

        l_lbl = T("membrane", size=26, color=GOLD, weight=BOLD).move_to([big_c[0] - 4.45, big_c[1] + 0.55, 0])
        r_lbl = T("membrane", size=26, color=GOLD, weight=BOLD).move_to([big_c[0] + 4.45, big_c[1] + 0.55, 0])
        l_arr = Line(l_lbl.get_right() + RIGHT * 0.10, big_tem.left_bar.get_left() + LEFT * 0.08 + UP * 0.55,
                     color=GOLD, stroke_width=3.0)
        r_arr = Line(r_lbl.get_left() + LEFT * 0.10, big_tem.right_bar.get_right() + RIGHT * 0.08 + UP * 0.55,
                     color=GOLD, stroke_width=3.0)
        leaders = VGroup(l_lbl, r_lbl, l_arr, r_arr)
        self.play(FadeIn(leaders), run_time=0.5)
        self.play(Indicate(big_tem.bars, color=GOLD, scale_factor=1.02), run_time=1.0)
        self.play(FadeOut(leaders), run_time=0.5)
        self.finish()


class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        img_c = np.array([0.0, 0.55, 0.0])
        tem = make_tem_patch(img_c, width=6.2, height=3.4, gap=GAP_50, bar_w=0.34, stroke_color=GREY)
        self.add(badge, tag, tem)

        bar_y = img_c[1] - 2.08
        bar = Line([img_c[0] - BAR_100 / 2, bar_y, 0], [img_c[0] + BAR_100 / 2, bar_y, 0],
                   color=GREEN_MEAS, stroke_width=6.0)
        bar_l = Line([img_c[0] - BAR_100 / 2, bar_y - 0.12, 0], [img_c[0] - BAR_100 / 2, bar_y + 0.12, 0],
                     color=GREEN_MEAS, stroke_width=3.5)
        bar_r = Line([img_c[0] + BAR_100 / 2, bar_y - 0.12, 0], [img_c[0] + BAR_100 / 2, bar_y + 0.12, 0],
                     color=GREEN_MEAS, stroke_width=3.5)
        bar_lab = M("100 nm", size=26, color=GREEN_MEAS).next_to(bar, DOWN, buff=0.14)

        self.at("scale bar")
        self.play(Create(bar), Create(bar_l), Create(bar_r), FadeIn(bar_lab), run_time=1.4)

        self.at("billionth")
        nm_note = T("1 nm = 1 billionth of a meter", size=24, color=TEXT).move_to([0.0, -2.55, 0])
        self.play(FadeIn(nm_note, shift=UP * 0.1), run_time=0.8)

        self.at("half the bar")
        gx0 = img_c[0] - GAP_50 / 2
        gx1 = img_c[0] + GAP_50 / 2
        edge_y = img_c[1] - 0.65
        t_l = Line([gx0, edge_y - 0.12, 0], [gx0, edge_y + 0.12, 0], color=GREEN_MEAS, stroke_width=4.0)
        t_r = Line([gx1, edge_y - 0.12, 0], [gx1, edge_y + 0.12, 0], color=GREEN_MEAS, stroke_width=4.0)
        d_l = DashedLine([gx0, edge_y - 0.14, 0], [gx0, bar_y + 0.08, 0], color=GREEN_MEAS, stroke_width=2.6, dash_length=0.10)
        d_r = DashedLine([gx1, edge_y - 0.14, 0], [gx1, bar_y + 0.08, 0], color=GREEN_MEAS, stroke_width=2.6, dash_length=0.10)
        span_hl = Line([gx0, bar_y, 0], [gx1, bar_y, 0], color=TEXT, stroke_width=3.0)
        self.play(FadeOut(nm_note), Create(t_l), Create(t_r), run_time=0.5)
        self.play(Create(d_l), Create(d_r), Create(span_hl), run_time=1.4)

        self.at("how wide")
        q = question_card("How wide is the gap?", y=-2.95, color=GOLD, size=32)
        self.play(FadeIn(q, shift=UP * 0.1), run_time=0.7)
        self.finish()


class S09Pause(PredictPause):
    QUESTION = "How wide is the gap?"
    CARD = {"y": -2.95, "size": 32}
    RING_AT = (5.8, -2.15, 0)
    SECONDS = 4.5

    def backdrop(self):
        return make_predict_backdrop(include_badge=True)


class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        img_c = np.array([0.0, 0.55, 0.0])
        tem = make_tem_patch(img_c, width=6.2, height=3.4, gap=GAP_50, bar_w=0.34, stroke_color=GREY)

        bar_y = img_c[1] - 2.08
        gx0 = img_c[0] - GAP_50 / 2
        gx1 = img_c[0] + GAP_50 / 2
        bar_left_half = Line([img_c[0] - BAR_100 / 2, bar_y, 0], [img_c[0], bar_y, 0],
                             color=GREEN_MEAS, stroke_width=6.0)
        bar_right_half = Line([img_c[0], bar_y, 0], [img_c[0] + BAR_100 / 2, bar_y, 0],
                              color=GREEN_MEAS, stroke_width=6.0)
        bar_lab = M("100 nm", size=26, color=GREEN_MEAS).next_to([img_c[0], bar_y, 0], DOWN, buff=0.14)
        self.add(badge, tag, tem, bar_left_half, bar_right_half, bar_lab)

        self.at("half")
        # Split the scale bar and slide one half directly over the gap
        self.play(
            bar_left_half.animate.move_to([img_c[0], img_c[1] - 0.15, 0]),
            bar_right_half.animate.set_opacity(0.35),
            run_time=0.9,
            rate_func=smooth,
        )

        # Build "100 nm ÷ 2 = 50 nm" term by term
        eq_y = -2.75
        t100 = M("100 nm", size=32, color=GREEN_MEAS)
        tdiv = M("÷ 2", size=32, color=TEXT)
        teq = M("= 50 nm", size=32, color=GREEN_MEAS)
        eq_grp = VGroup(t100, tdiv, teq).arrange(RIGHT, buff=0.22).move_to([0.0, eq_y, 0])
        self.play(FadeIn(t100), run_time=0.35)
        self.play(FadeIn(tdiv), run_time=0.35)
        self.at("50 nanometers")
        self.play(FadeIn(teq), run_time=0.4)

        # Replace calculation & scale bar with GREEN 50 nm bracket cleanly BELOW the TEM box (high contrast!)
        br_50 = make_bracket(gx0, gx1, img_c[1] - 1.90, color=GREEN_MEAS, label="50 nm", tick_dir=DOWN)
        self.play(
            FadeOut(VGroup(eq_grp, bar_left_half, bar_right_half, bar_lab)),
            Create(br_50[0]), Create(br_50[1]), Create(br_50[2]), FadeIn(br_50[3]),
            run_time=1.0,
        )

        self.at("resolution")
        # Second GREEN bracket EXACTLY 4x as wide (LIMIT_200 = 3.20), only "Light limit" in VIOLET
        br_200 = make_bracket(
            img_c[0] - LIMIT_200 / 2, img_c[0] + LIMIT_200 / 2,
            img_c[1] - 2.90, color=GREEN_MEAS,
            label_parts=[("Light limit:", VIOLET), ("about 200 nm", GREEN_MEAS)],
            tick_dir=DOWN,
        )
        self.play(Create(br_200[0]), Create(br_200[1]), Create(br_200[2]), FadeIn(br_200[3]), run_time=1.2)

        self.at("this gap is smaller")
        self.play(FadeOut(br_50), FadeOut(br_200), run_time=0.5)

        self.at("blur together")
        # Equal-scale side-by-side: Light microscope (fuzzy merged) vs TEM (sharp distinct)
        lm_c = np.array([-2.3, -0.25, 0.0])
        tm_c = np.array([2.3, -0.25, 0.0])
        lm_cmp = make_lm_patch(lm_c, width=3.5, height=2.9, blur_level=1.0)
        tm_cmp = make_tem_patch(tm_c, width=3.5, height=2.9, gap=GAP_50, bar_w=0.34, stroke_color=CYAN)
        lm_lbl = T("Light microscope", size=28, color=VIOLET, weight=BOLD).next_to(lm_cmp, UP, buff=0.2)
        tm_lbl = T("TEM", size=28, color=CYAN, weight=BOLD).next_to(tm_cmp, UP, buff=0.2)
        self.play(FadeOut(tem), FadeIn(lm_cmp), FadeIn(lm_lbl), FadeIn(tm_cmp), FadeIn(tm_lbl), run_time=0.8)
        self.finish()


class S11GradPreservation(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # starts on College
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Two matched cell-region panels side by side
        lc = np.array([-2.6, -0.15, 0.0])
        rc = np.array([2.6, -0.15, 0.0])
        pw, ph = 4.2, 3.0

        l_frame = RoundedRectangle(corner_radius=0.14, width=pw, height=ph, stroke_color=GREY,
                                   stroke_width=2.6, fill_color="#191F2B", fill_opacity=0.95).move_to(lc)
        r_frame = RoundedRectangle(corner_radius=0.14, width=pw, height=ph, stroke_color=GREY,
                                   stroke_width=2.6, fill_color="#191F2B", fill_opacity=0.95).move_to(rc)
        l_head = T("Chemical preparation", size=26, color=TEXT, weight=BOLD).next_to(l_frame, UP, buff=0.18)
        r_head = T("Rapid freezing", size=26, color=CYAN, weight=BOLD).next_to(r_frame, UP, buff=0.18)

        l_pair = make_membrane_pair(lc, height=1.8, gap=0.44, thickness=0.16, color=GOLD)
        r_pair = make_membrane_pair(rc, height=1.8, gap=0.44, thickness=0.16, color=GOLD)

        self.add(l_frame, r_frame, l_head, r_head, l_pair, r_pair)

        self.at("chemical preparation can")
        badge_hop(self, badge, 3, run_time=0.6)

        # Fixative diffuses slowly on left; ORANGE outline shows possible distortion pulling apart
        fix_l = Rectangle(width=pw - 0.16, height=ph - 0.16, stroke_width=0, fill_color=GREY, fill_opacity=0.16).move_to(lc)
        dist_out = VGroup(
            SurroundingRectangle(l_pair[0], color=ORANGE_DMG, stroke_width=3.5, buff=0.06),
            SurroundingRectangle(l_pair[1], color=ORANGE_DMG, stroke_width=3.5, buff=0.06),
        )
        self.play(
            FadeIn(fix_l),
            l_pair[0].animate.shift(LEFT * 0.22),
            l_pair[1].animate.shift(RIGHT * 0.22),
            FadeIn(dist_out),
            run_time=1.3,
            rate_func=smooth,
        )

        self.at("rapid freezing")
        # Gentle drift on right halts instantly as frost tint appears (no ice crystals!)
        self.play(r_pair.animate.shift(RIGHT * 0.08 + UP * 0.04), run_time=0.35)
        self.play(r_pair.animate.shift(LEFT * 0.08 + DOWN * 0.04), run_time=0.35)
        frost = RoundedRectangle(corner_radius=0.14, width=pw, height=ph, stroke_color=CYAN,
                                 stroke_width=3.6, fill_color=CYAN, fill_opacity=0.10).move_to(rc)
        frozen_cap = T("replaced and embedded while frozen", size=22, color=TEXT).next_to(r_frame, DOWN, buff=0.18)
        self.play(FadeIn(frost), FadeIn(frozen_cap), run_time=0.45)

        # Carry both into BLUE plastic blocks
        l_blk = RoundedRectangle(corner_radius=0.14, width=pw, height=ph, stroke_color=BLUE_PLASTIC,
                                 stroke_width=3.0, fill_color=BLUE_PLASTIC, fill_opacity=0.22).move_to(lc)
        r_blk = RoundedRectangle(corner_radius=0.14, width=pw, height=ph, stroke_color=BLUE_PLASTIC,
                                 stroke_width=3.0, fill_color=BLUE_PLASTIC, fill_opacity=0.22).move_to(rc)
        self.play(FadeIn(l_blk), FadeIn(r_blk), run_time=0.7)

        self.at("if both preparations")
        # Reveal matching-scale grayscale TEM images showing the gap in both
        l_tem = make_tem_patch(lc, width=pw, height=ph, gap=0.72, bar_w=0.30, stroke_color=GREY)
        r_tem = make_tem_patch(rc, width=pw, height=ph, gap=0.72, bar_w=0.30, stroke_color=CYAN)
        self.play(
            FadeOut(VGroup(l_frame, r_frame, l_pair, r_pair, fix_l, dist_out, frost, l_blk, r_blk)),
            FadeIn(l_tem),
            FadeIn(r_tem),
            run_time=0.8,
        )
        self.finish()


class S12GradLimit(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        lc = np.array([-2.6, -0.15, 0.0])
        rc = np.array([2.6, -0.15, 0.0])
        pw, ph = 4.2, 3.0

        l_head = T("Chemical preparation", size=26, color=TEXT, weight=BOLD).move_to([lc[0], lc[1] + ph / 2 + 0.34, 0])
        r_head = T("Rapid freezing", size=26, color=CYAN, weight=BOLD).move_to([rc[0], rc[1] + ph / 2 + 0.34, 0])
        l_tem = make_tem_patch(lc, width=pw, height=ph, gap=0.72, bar_w=0.30, stroke_color=GREY)
        r_tem = make_tem_patch(rc, width=pw, height=ph, gap=0.72, bar_w=0.30, stroke_color=CYAN)
        self.add(badge, tag, l_head, r_head, l_tem, r_tem)

        self.at("only after chemical")
        # Right panel switches to dashed hypothetical with NO gap
        r_hyp_frame = DashedVMobject(
            RoundedRectangle(corner_radius=0.14, width=pw, height=ph, stroke_color=CYAN, stroke_width=2.8).move_to(rc),
            num_dashes=28,
        )
        r_hyp_bg = RoundedRectangle(corner_radius=0.14, width=pw, height=ph, stroke_width=0,
                                    fill_color=TEM_FIELD, fill_opacity=1.0).move_to(rc)
        r_no_gap = Rectangle(width=0.60, height=ph * 0.74, stroke_width=0, fill_color=TEM_DARK, fill_opacity=1.0).move_to(rc)
        hyp_lbl = T("hypothetical", size=24, color=CYAN).next_to(r_hyp_bg, DOWN, buff=0.18)
        self.play(FadeOut(r_tem), FadeIn(r_hyp_bg), FadeIn(r_hyp_frame), FadeIn(r_no_gap), FadeIn(hyp_lbl), run_time=0.7)

        self.at("suspect damage")
        dmg_box = Rectangle(width=0.74, height=ph * 0.74, stroke_color=ORANGE_DMG, stroke_width=4.0,
                            fill_opacity=0).move_to(lc)
        dmg_lbl = T("possible damage", size=26, color=ORANGE_DMG, weight=BOLD).next_to(l_tem, DOWN, buff=0.18)
        self.play(Create(dmg_box), FadeIn(dmg_lbl), run_time=0.5)

        self.at("check many cells")
        # Show 4 schematic cell-section panels at once, highlighting matched feature in sequence
        pair_group = VGroup(l_head, r_head, l_tem, r_hyp_bg, r_hyp_frame, r_no_gap, hyp_lbl, dmg_box, dmg_lbl)
        centers = [[-2.0, 0.85, 0], [2.0, 0.85, 0], [-2.0, -1.55, 0], [2.0, -1.55, 0]]
        panels = VGroup(*[make_tem_patch(c, width=2.8, height=1.85, gap=0.44, bar_w=0.22, stroke_color=GREY) for c in centers])
        self.play(FadeOut(pair_group), FadeIn(panels), run_time=0.6)
        hl_ring = Circle(radius=0.55, stroke_color=GOLD, stroke_width=3.8, fill_opacity=0).move_to(centers[0])
        self.play(FadeIn(hl_ring), run_time=0.25)
        for c in centers[1:]:
            self.play(hl_ring.animate.move_to(c), run_time=0.35)

        self.at("one snapshot")
        snap = make_tem_patch([0.0, 0.15, 0], width=4.4, height=2.9, gap=0.66, bar_w=0.30, stroke_color=GREY)
        snap_lbl = T("Single snapshot", size=28, color=TEXT, weight=BOLD).next_to(snap, UP, buff=0.2)
        self.play(FadeOut(panels), FadeOut(hl_ring), FadeIn(snap), FadeIn(snap_lbl), run_time=0.6)

        self.at("samples preserved at")
        # 3 still framed snapshots in a row under timeline 'preserved at time 1, 2, 3' (nothing moves inside!)
        self.play(FadeOut(snap), FadeOut(snap_lbl), run_time=0.4)
        xs = [-3.9, 0.0, 3.9]
        ves_offsets = [[-0.55, 0.35, 0], [0.0, 0.0, 0], [0.55, -0.35, 0]]
        tl_line = Line([-4.6, 1.35, 0], [4.6, 1.35, 0], color=GREY, stroke_width=3.5)
        tl_title = T("preserved at time 1, 2, 3", size=28, color=TEXT, weight=BOLD).move_to([0.0, 1.80, 0])
        snaps = VGroup()
        for idx, (x, vo) in enumerate(zip(xs, ves_offsets)):
            c = np.array([x, -0.55, 0])
            f = RoundedRectangle(corner_radius=0.12, width=2.9, height=2.3, stroke_color=GREY,
                                 stroke_width=2.6, fill_color=TEM_FIELD, fill_opacity=1.0).move_to(c)
            ves = Circle(radius=0.26, stroke_color=TEM_DARK, stroke_width=3.5,
                         fill_color=TEM_MID, fill_opacity=0.6).move_to(c + np.array(vo))
            tk = Line([x, 1.22, 0], [x, 1.48, 0], color=GOLD, stroke_width=3.5)
            t_num = T(f"time {idx + 1}", size=24, color=GOLD, weight=BOLD).next_to(f, UP, buff=0.18)
            snaps.add(VGroup(f, ves, tk, t_num))
        self.play(Create(tl_line), FadeIn(tl_title), FadeIn(snaps, lag_ratio=0.18), run_time=1.0)
        self.finish()


class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        tem = make_tem_patch([0.3, 1.0, 0], width=4.1, height=2.6, gap=0.72, bar_w=0.32, stroke_color=GREY)
        self.add(badge, tag, tem)

        row_y = -1.55

        # 1. Folded GOLD intracellular membrane sheets (ER)
        er_c = np.array([-3.9, row_y, 0])
        er_box = RoundedRectangle(corner_radius=0.12, width=1.6, height=1.15, stroke_color=GREY,
                                  stroke_width=2.0, fill_color="#1A202C", fill_opacity=0.9).move_to(er_c)
        er_sheets = VGroup(*[
            Line(er_c + LEFT * 0.55 + UP * dy, er_c + RIGHT * 0.55 + UP * dy, color=GOLD, stroke_width=3.8)
            for dy in (-0.30, -0.10, 0.10, 0.30)
        ])
        er_lbl = T("endoplasmic reticulum", size=24, color=TEXT).next_to(er_box, DOWN, buff=0.18)
        er_icon = VGroup(er_box, er_sheets, er_lbl)

        # 2. Static TEM-like section with round vesicle profiles (no arrows, nothing moving)
        v_c = np.array([0.0, row_y, 0])
        v_box = RoundedRectangle(corner_radius=0.12, width=1.6, height=1.15, stroke_color=GREY,
                                 stroke_width=2.0, fill_color=TEM_FIELD, fill_opacity=0.95).move_to(v_c)
        v_line = Line(v_c + LEFT * 0.62 + DOWN * 0.25, v_c + RIGHT * 0.62 + DOWN * 0.25,
                      color=TEM_DARK, stroke_width=4.0)
        v_circles = VGroup(*[
            Circle(radius=0.12, stroke_color=TEM_DARK, stroke_width=2.6, fill_color=TEM_FIELD, fill_opacity=1.0).move_to(v_c + [dx, dy, 0])
            for dx, dy in [(-0.32, 0.15), (0.0, 0.26), (0.32, 0.12)]
        ])
        v_lbl = T("vesicle recycling", size=24, color=TEXT).next_to(v_box, DOWN, buff=0.18)
        ves_icon = VGroup(v_box, v_line, v_circles, v_lbl)

        # 3. Condensed membrane-bound cell fragments (apoptosis)
        a_c = np.array([3.9, row_y, 0])
        a_box = RoundedRectangle(corner_radius=0.12, width=1.6, height=1.15, stroke_color=GREY,
                                 stroke_width=2.0, fill_color="#1A202C", fill_opacity=0.9).move_to(a_c)
        a_frags = VGroup(
            Circle(radius=0.22, stroke_color=GOLD, stroke_width=2.6, fill_color="#2A303E", fill_opacity=0.95).move_to(a_c + LEFT * 0.24 + UP * 0.14),
            Circle(radius=0.17, stroke_color=GOLD, stroke_width=2.4, fill_color="#2A303E", fill_opacity=0.95).move_to(a_c + RIGHT * 0.26 + UP * 0.18),
            Circle(radius=0.14, stroke_color=GOLD, stroke_width=2.2, fill_color="#2A303E", fill_opacity=0.95).move_to(a_c + RIGHT * 0.08 + DOWN * 0.22),
        )
        a_lbl = T("apoptosis", size=24, color=TEXT).next_to(a_box, DOWN, buff=0.18)
        apop_icon = VGroup(a_box, a_frags, a_lbl)

        self.at("endoplasmic reticulum")
        self.play(FadeIn(er_icon, shift=UP * 0.14), run_time=0.5)
        self.at("vesicle recycling")
        self.play(FadeIn(ves_icon, shift=UP * 0.14), run_time=0.5)
        self.at("apoptosis")
        self.play(FadeIn(apop_icon, shift=UP * 0.14), run_time=0.5)
        self.wait(0.8)
        self.play(FadeOut(VGroup(er_icon, ves_icon, apop_icon)), run_time=0.45)
        self.finish()


class S14Close(SpokenScene):
    def construct(self):
        tag = scope_tag("schematic")
        badge = level_badge(3)

        # Full closing HopLadder on the left (grows from corner badge!)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.65,
            y_bottom=-2.45,
            spacing=1.42,
            text_w=6.2,
            hex_h=0.68,
            level_size=22,
            title_size=25,
            note_size=22,
        )

        # Right side: cell patch starts fuzzy, sharpens into TEM view on 'reveals cell details'
        right_c = np.array([3.9, -0.05, 0.0])
        lm_view = make_lm_patch(right_c, width=4.2, height=3.3, blur_level=1.0)
        tem_view = make_tem_patch(right_c, width=4.2, height=3.3, gap=0.76, bar_w=0.36, stroke_color=CYAN)
        self.add(tag, badge, lm_view)

        self.at("transmission")
        self.play(ReplacementTransform(badge.ladder, lad), FadeOut(badge.label), run_time=0.75)
        self.play(FadeIn(lad.fill(0, "See finer detail with electrons")), run_time=0.45)

        self.at("microscopy")
        self.play(FadeIn(lad.fill(1, "Prepare a slice for electrons")), run_time=0.45)

        self.at("reveals cell details")
        self.play(FadeOut(lm_view), FadeIn(tem_view), run_time=0.65)

        self.at("cell")
        self.play(FadeIn(lad.fill(2, "Measure the details you see")), run_time=0.45)

        self.at("too")
        self.play(FadeIn(lad.fill(3, "Check for damage during preparation")), run_time=0.45)
        self.finish()


class S15End(EndCard):
    LINE = "Transmission electron microscopy reveals cell details\ntoo fine for an ordinary light microscope."
