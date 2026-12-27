# =============================================================================
# PLAN: X-ray Microtomography, From Shadows to Controls (method-x-ray-microct-ladder)
#
# COLOUR MAP (one colour per concept for the entire film):
#   SAGE   = #74A57F  plant stem outer wall & living plant tissue
#   WATER  = #3FB8C0  water, water-filled schematic conduits, underwater cut bar
#   AIR    = #1B1F27  (with crisp #EEF2F6 light rim) air-filled schematic conduits, gas bubbles
#   XRAY   = #E5A93C  amber X-ray beam, flashlight cone, X-ray source, back-projection lines
#   CUT    = #E85D4A  coral red cuts, cut-line flashes, cut-made embolism rings
#   GOLD   = #D4A843  level badge current rung, level name, question card highlight
#   TEXT   = #EEF2F6  primary labels, numbers, detector/slice frames, "already there" rings
#   CT grays:
#     outer air #12161B | cortex rim #9BA4AE | wall matrix #6E7781
#     water conduit #DCE2E8 (edge #8A939E) | air conduit #0B0E12 (rim #384049)
#
# WORLD PICTURE CARRIED ACROSS SCENES:
#   A schematic upright SAGE plant stem and its X-ray imaging stage (AMBER source at left,
#   rotating stem holder at center, detector / virtual-slice reconstruction window at right).
#   The realistic grayscale procedural CT cross-section slice with EXACTLY 10 conduits on a
#   clean ring is identical in s04, s06, s07, s08, s09, and s10.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what computes it):
#   s00_g7_hook       Badge fades in on Grade 7; upright stem shows pulsing dashed tube outlines
#                     and a flashing coral cut-line without cutting; microCT label & '?' chip pop.
#   s02_g7_analogy    Stem glides left as frosted jar slides in with cylinder + block; amber
#                     flashlight orbits 4 ticks dropping 4 flat shadow cards; back-projection lines
#                     sweep back into a rising 3D stack of the same two shapes, morphing to X-ray stage.
#   s03_hs_contrast   Badge hops to High school; top-down Beer-Lambert rays dim through wall & water
#                     and pass brightly through air onto a grayscale detector strip; air fades and
#                     two water tubes align front-to-back (1 dip) then rotate 90 deg (2 dips).
#   s04_hs_reconstruct 3-column flow: spinning stem yields raw shadows, computer arrow pulls 4
#                     angled strips into a realistic grayscale CT virtual slice, 6 slices stack into 3D.
#   s06_col_readout   Badge hops to College; raw-shadow inversion widget flips dark->bright into
#                     hero realistic grayscale CT slice; legend + xylem + embolism + side-view bubble.
#   s07_col_predict   Intact stem with fixed scan plane feeds 'Before cut' (2 dark / 10); underwater
#                     coral cut below plane feeds 'After cut' (6 dark / 10); question card slides in.
#   s08_pause         PredictPause holds exact s07 grayscale slices and question card for 4.5 s.
#   s09_col_answer    Equation builds '6 - 2 = 4' below s07/s08 slices while highlighting all 6 dark,
#                     2 dashed 'already there', and 4 coral 'made by cut' conduits.
#   s10_grad_controls Badge hops to Graduate; water column under tension breaks on underwater cut;
#                     clears to matched low (3 dark / 10) vs high (7 dark / 10) tension grayscale slices;
#                     failure state adds separate dimmed 'if instead' pair below (both 7 dark / 10).
#   s11_grad_limits   Calm large longitudinal grayscale CT tube view: 'structure: shown' with check
#                     mark brackets, then 'flow: not shown' with faint dotted arrow and '?' badge.
#   s13_close         Corner badge grows into the full HopLadder at left while the 3D sliced stem
#                     rotates slowly at right; all four rung titles fill on their spoken cues.
# =============================================================================

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# -----------------------------------------------------------------------------
# Concept colours
# -----------------------------------------------------------------------------
SAGE = "#74A57F"
WATER = TEAL        # "#3FB8C0"
AIR_FILL = "#1B1F27"
AIR_RIM = "#EEF2F6"
XRAY = "#E5A93C"
CUT = "#E85D4A"
STAGE_BG = "#191E28"

# Procedural grayscale CT palette (exact hexes)
CT_AIR_BG = (0x12, 0x16, 0x1B)       # #12161B
CT_RIM = (0x9B, 0xA4, 0xAE)          # #9BA4AE
CT_MATRIX = (0x6E, 0x77, 0x81)       # #6E7781
CT_WATER = (0xDC, 0xE2, 0xE8)        # #DCE2E8
CT_WATER_EDGE = (0x8A, 0x93, 0x9E)   # #8A939E
CT_DARK = (0x0B, 0x0E, 0x12)         # #0B0E12
CT_DARK_EDGE = (0x38, 0x40, 0x49)    # #384049

# -----------------------------------------------------------------------------
# Exact 10-conduit cross-section layout on a clean ring (normalized in unit circle)
#   0: ~10:30 (135 deg) always dark (top-left)
#   1: ~4:30  (315 deg) always dark (bottom-right)
#   2..5: switched water -> air by standard underwater cut (s07/s08/s09)
#   6:    also switched in high-tension cut (s10: 2 old + 5 new = 7 dark)
#   7..9: remain water
# -----------------------------------------------------------------------------
_R_RING = 0.56
_CONDUIT_ANGLES_DEG = [
    135.0,  # 0: top-left (~10:30, always dark)
    315.0,  # 1: bottom-right (~4:30, always dark)
    99.0,   # 2: cut-new #1 (also low-tension new)
    63.0,   # 3: cut-new #2
    27.0,   # 4: cut-new #3
    351.0,  # 5: cut-new #4
    279.0,  # 6: high-tension #5
    243.0,  # 7: water
    207.0,  # 8: water
    171.0,  # 9: water
]
CONDUIT_POS = [
    (float(_R_RING * np.cos(np.deg2rad(a))), float(_R_RING * np.sin(np.deg2rad(a))))
    for a in _CONDUIT_ANGLES_DEG
]
CONDUIT_R_NORM = 0.115
OLD_DARK = {0, 1}
CUT_NEW = {2, 3, 4, 5}
AFTER_CUT_DARK = OLD_DARK | CUT_NEW
LOW_T_NEW = {2}
HIGH_T_NEW = {2, 3, 4, 5, 6}

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# -----------------------------------------------------------------------------
# Procedural grayscale X-ray microCT slice generators
# -----------------------------------------------------------------------------
def _make_ct_slice_array(dark_set=OLD_DARK, size=360, seed=7, dim=1.0):
    """Return RGBA uint8 array of a realistic grayscale microCT cross-section slice."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:size, 0:size]
    nx = (xx - (size - 1) / 2.0) / (size / 2.0)
    ny = -((yy - (size - 1) / 2.0) / (size / 2.0))  # +y up
    r = np.hypot(nx, ny)
    theta = np.arctan2(ny, nx)

    # Slightly organic rounded outer cortex radius (~0.84)
    r_outer = 0.84 + 0.016 * np.cos(3 * theta + 0.4) + 0.010 * np.sin(5 * theta - 0.8) + 0.008 * np.cos(2 * theta)
    r_cortex_in = r_outer - 0.068

    img = np.zeros((size, size, 3), dtype=np.float32)
    alpha = np.zeros((size, size), dtype=np.float32)

    # Outer dark air background inside circular CT field of view
    fov = r <= 0.985
    img[:] = CT_AIR_BG
    alpha[fov] = 255.0
    # Soft circular FOV edge feathering
    edge_fov = (r > 0.965) & (r <= 1.0)
    alpha[edge_fov] = np.clip((1.0 - r[edge_fov]) / 0.035, 0.0, 1.0) * 255.0

    # Cellular wall matrix with subtle low-frequency biological variation
    cell_tex = (
        4.5 * np.sin(nx * 24.0 + 0.5) * np.cos(ny * 24.0 - 0.3)
        + 3.0 * np.sin((nx + ny) * 38.0)
        + 3.5 * np.cos(r * 32.0 + 2.0 * theta)
    )
    in_stem = r <= r_outer
    for c in range(3):
        ch = img[:, :, c]
        ch[in_stem] = CT_MATRIX[c] + cell_tex[in_stem]

    # Slightly brighter outer cortex rim (#9BA4AE)
    in_cortex = (r <= r_outer) & (r >= r_cortex_in)
    t_rim = np.clip((r - r_cortex_in) / 0.068, 0.0, 1.0)
    rim_blend = np.sin(t_rim * np.pi * 0.85)
    for c in range(3):
        ch = img[:, :, c]
        ch[in_cortex] = CT_MATRIX[c] * (1.0 - 0.85 * rim_blend[in_cortex]) + CT_RIM[c] * (0.85 * rim_blend[in_cortex])

    # Subtle pith texture near center
    in_pith = r < 0.28
    pith_factor = np.clip((0.28 - r) / 0.28, 0.0, 1.0) * 0.22
    for c in range(3):
        ch = img[:, :, c]
        ch[in_pith] = ch[in_pith] * (1.0 - pith_factor[in_pith]) + (CT_MATRIX[c] - 24.0) * pith_factor[in_pith]

    # Soft anti-aliased edge on stem perimeter
    rim_aa = (r > r_outer - 0.015) & (r <= r_outer + 0.015)
    t_aa = np.clip((r_outer[rim_aa] + 0.015 - r[rim_aa]) / 0.030, 0.0, 1.0)
    for c in range(3):
        img[rim_aa, c] = CT_AIR_BG[c] * (1.0 - t_aa) + CT_RIM[c] * t_aa

    # Draw the EXACT 10 conduits on the normalized ring (scaled to match outer stem radius ~0.84)
    scale_pos = 0.84
    cr = CONDUIT_R_NORM * scale_pos
    for idx, (cx_n, cy_n) in enumerate(CONDUIT_POS):
        cx = cx_n * scale_pos
        cy = cy_n * scale_pos
        d = np.hypot(nx - cx, ny - cy)
        is_dark = idx in dark_set
        if is_dark:
            # Near-black #0B0E12 with soft #384049 partial-volume rim
            rim_w = 0.022
            outer_d = cr + rim_w
            mask_core = d <= cr - 0.012
            mask_rim = (d > cr - 0.012) & (d <= outer_d)
            for c in range(3):
                img[mask_core, c] = CT_DARK[c]
            t_p = np.clip((d[mask_rim] - (cr - 0.012)) / (rim_w + 0.012), 0.0, 1.0)
            for c in range(3):
                # Blend from near-black -> #384049 -> matrix
                mid = np.where(t_p < 0.55,
                               CT_DARK[c] + (CT_DARK_EDGE[c] - CT_DARK[c]) * (t_p / 0.55),
                               CT_DARK_EDGE[c] + (CT_MATRIX[c] - CT_DARK_EDGE[c]) * ((t_p - 0.55) / 0.45))
                img[mask_rim, c] = mid
        else:
            # Bright light-gray #DCE2E8 with soft thin #8A939E edge
            rim_w = 0.018
            outer_d = cr + rim_w
            mask_core = d <= cr - 0.010
            mask_rim = (d > cr - 0.010) & (d <= outer_d)
            for c in range(3):
                img[mask_core, c] = CT_WATER[c]
            t_p = np.clip((d[mask_rim] - (cr - 0.010)) / (rim_w + 0.010), 0.0, 1.0)
            for c in range(3):
                mid = np.where(t_p < 0.55,
                               CT_WATER[c] + (CT_WATER_EDGE[c] - CT_WATER[c]) * (t_p / 0.55),
                               CT_WATER_EDGE[c] + (CT_MATRIX[c] - CT_WATER_EDGE[c]) * ((t_p - 0.55) / 0.45))
                img[mask_rim, c] = mid

    # Subtle monochrome reconstruction noise (~4% grain)
    grain = rng.normal(0.0, 9.5, size=(size, size))
    for c in range(3):
        img[:, :, c] = np.clip((img[:, :, c] + grain) * dim, 0.0, 255.0)

    rgba = np.zeros((size, size, 4), dtype=np.uint8)
    rgba[:, :, :3] = img.astype(np.uint8)
    rgba[:, :, 3] = np.clip(alpha, 0.0, 255.0).astype(np.uint8)
    return rgba


def make_ct_slice_mobj(radius=1.35, dark_set=OLD_DARK, center=ORIGIN, seed=7, dim=1.0):
    """Create a realistic grayscale CT slice ImageMobject positioned at `center`.
    NOTE: Outer FOV circle has radius 0.985 * half-width, so image width = radius * 2 / 0.84.
    Using radius * 2.0 / 0.84 aligns the stem outer cortex directly with `radius`.
    """
    arr = _make_ct_slice_array(dark_set=dark_set, size=360, seed=seed, dim=dim)
    m = ImageMobject(arr)
    m.set_width(radius * 2.0 / 0.84)
    m.move_to(center)
    return m


def ct_conduit_world_pos(idx, center, radius):
    """Return exact world coordinates of conduit `idx` inside a `make_ct_slice_mobj` slice."""
    nx, ny = CONDUIT_POS[idx]
    return np.array([center[0] + nx * radius, center[1] + ny * radius, 0.0])


def ct_conduit_world_r(radius):
    """Return exact world radius of each conduit inside a `make_ct_slice_mobj` slice."""
    return CONDUIT_R_NORM * radius


def make_ct_conduit_rings(indices, center, radius, color=CUT, width=4.0, dashed=False, scale=1.38):
    """Vector overlay rings aligned accurately to the procedural CT slice conduits."""
    cr = ct_conduit_world_r(radius) * scale
    g = VGroup()
    for i in indices:
        pos = ct_conduit_world_pos(i, center, radius)
        if dashed:
            r = DashedVMobject(
                Circle(radius=cr, stroke_color=color, stroke_width=width, fill_opacity=0),
                num_dashes=10,
            ).move_to(pos)
        else:
            r = Circle(radius=cr, stroke_color=color, stroke_width=width, fill_opacity=0).move_to(pos)
        r.layout_ok = True
        g.add(r)
    return g


def make_ct_longitudinal_mobj(width=2.2, height=3.8, bubble=True, seed=19, plug=False):
    """Realistic grayscale longitudinal CT tube view (bright water lumen, optional dark gas bubble)."""
    w_px = 260
    h_px = max(260, int(w_px * (height / width)))
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:h_px, 0:w_px]
    nx = (xx - (w_px - 1) / 2.0) / (w_px / 2.0)
    ny = -((yy - (h_px - 1) / 2.0) / (h_px / 2.0))

    img = np.zeros((h_px, w_px, 3), dtype=np.float32)
    img[:] = CT_AIR_BG

    ax = np.abs(nx)
    wall_out = 0.78 + 0.012 * np.sin(ny * 7.5 + 0.3)
    wall_in = 0.34 + 0.008 * np.cos(ny * 9.0)

    # Outer cortex + mid-gray cell wall matrix
    in_wall = ax <= wall_out
    wall_tex = 4.0 * np.sin(ny * 26.0) * np.cos(nx * 18.0) + 2.5 * np.cos(ny * 42.0)
    for c in range(3):
        ch = img[:, :, c]
        ch[in_wall] = CT_MATRIX[c] + wall_tex[in_wall]

    # Slightly brighter outer rim (#9BA4AE)
    in_rim = (ax >= wall_out - 0.09) & (ax <= wall_out)
    t_r = np.clip((ax - (wall_out - 0.09)) / 0.09, 0.0, 1.0)
    blend = np.sin(t_r * np.pi * 0.85)
    for c in range(3):
        ch = img[:, :, c]
        ch[in_rim] = CT_MATRIX[c] * (1.0 - 0.8 * blend[in_rim]) + CT_RIM[c] * (0.8 * blend[in_rim])

    # Bright light-gray water-filled xylem conduit down the center
    in_lumen = ax <= wall_in
    lumen_edge = (ax > wall_in - 0.035) & (ax <= wall_in + 0.025)
    t_l = np.clip((ax[lumen_edge] - (wall_in[lumen_edge] - 0.035)) / 0.060, 0.0, 1.0)
    for c in range(3):
        img[in_lumen, c] = CT_WATER[c]
        img[lumen_edge, c] = CT_WATER[c] * (1.0 - t_l) + CT_WATER_EDGE[c] * t_l

    # Optional elongated near-black gas bubble inside the bright water lumen
    if bubble:
        by = (ny - 0.05) / 0.42
        bx = nx / 0.29
        bd = np.hypot(bx, by)
        b_core = bd <= 0.88
        b_rim = (bd > 0.88) & (bd <= 1.08)
        t_b = np.clip((bd[b_rim] - 0.88) / 0.20, 0.0, 1.0)
        for c in range(3):
            img[b_core, c] = CT_DARK[c]
            img[b_rim, c] = CT_DARK_EDGE[c] * (1.0 - t_b) + CT_WATER[c] * t_b

    # Gas plug: near-black, fills the lumen wall to wall, curved (meniscus) ends,
    # so no bright water path runs past it.
    if plug:
        half = 0.20 + 0.17 * np.sqrt(np.clip(1.0 - (ax / (wall_in + 0.03)) ** 2, 0.0, 1.0))
        dy = np.abs(ny - 0.05)
        p_core = (ax <= wall_in + 0.03) & (dy <= half)
        p_rim = (ax <= wall_in + 0.03) & (dy > half) & (dy <= half + 0.035)
        for c in range(3):
            img[p_rim, c] = CT_DARK_EDGE[c]
            img[p_core, c] = CT_DARK[c]

    # Subtle monochrome grain (~4%)
    grain = rng.normal(0.0, 9.5, size=(h_px, w_px))
    for c in range(3):
        img[:, :, c] = np.clip(img[:, :, c] + grain, 0.0, 255.0)

    rgba = np.zeros((h_px, w_px, 4), dtype=np.uint8)
    rgba[:, :, :3] = img.astype(np.uint8)
    rgba[:, :, 3] = 255
    m = ImageMobject(rgba)
    m.stretch_to_fit_width(width)
    m.stretch_to_fit_height(height)
    return m


def _make_detector_strip_mobj(intensities, width=0.42, height=3.2):
    """Vertical grayscale raw shadow detector strip from a 1D array of intensity values in [0, 1]."""
    h_px = len(intensities)
    w_px = 48
    vals = np.clip(np.asarray(intensities, dtype=np.float32), 0.05, 1.0)
    col = (vals[:, None] * 238.0).astype(np.uint8)
    rgb = np.repeat(col[:, :, None], 3, axis=2)
    rgb = np.repeat(rgb, w_px, axis=1)
    # Reverse vertically so index 0 is bottom (-y) and index -1 is top (+y)
    rgb = rgb[::-1, :, :]
    m = ImageMobject(rgb)
    m.stretch_to_fit_width(width)
    m.stretch_to_fit_height(height)
    return m


# -----------------------------------------------------------------------------
# Shared helpers (kept consistent with original film)
# -----------------------------------------------------------------------------
def level_badge(level_index):
    """Mini hop ladder badge inside x -6.3..-3.6, y 1.7..3.5 (top-left safe zone)."""
    g = VGroup()
    x = -5.92
    half = 0.24
    y_bot = 1.98
    step = 0.40
    top = y_bot + 3 * step + 0.14
    rails = VGroup(
        Line([x - half, y_bot - 0.12, 0], [x - half, top, 0], color=TEXT, stroke_width=3.2),
        Line([x + half, y_bot - 0.12, 0], [x + half, top, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x - half, y_bot + i * step, 0], [x + half, y_bot + i * step, 0],
             color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True
    gold = Line([x - half * 0.85, y_bot + level_index * step, 0],
                [x + half * 0.85, y_bot + level_index * step, 0],
                color=GOLD, stroke_width=4.8)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True
    hx = hex_mascot(0.42)
    hx.layout_ok = True
    hx.move_to([x, y_bot + level_index * step + hx.height / 2 + 0.03, 0])
    lbl = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    lbl.move_to([x + half + 0.18, y_bot + 1.5 * step, 0], aligned_edge=LEFT)
    g.add(rails, rungs, gold, hx, lbl)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = lbl
    g._x = x
    g._y_bot = y_bot
    g._step = step
    g._half = half
    return g


def hop_badge(scene, badge, to_index, run_time=0.6):
    """Hop Hex up one rung, move the gold line, swap the level label cleanly with no overlap."""
    old_lbl = badge.label
    new_y = badge._y_bot + to_index * badge._step
    new_hx_pos = np.array([badge._x, new_y + badge.hex.height / 2 + 0.03, 0])
    new_lbl = T(LEVEL_NAMES[to_index], size=32, color=GOLD, weight=BOLD)
    new_lbl.move_to([badge._x + badge._half + 0.18, badge._y_bot + 1.5 * badge._step, 0], aligned_edge=LEFT)
    badge.remove(old_lbl)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(new_hx_pos),
        badge.gold.animate.move_to([badge._x, new_y, 0]),
        FadeOut(old_lbl, run_time=run_time * 0.45),
        run_time=run_time * 0.55,
        rate_func=smooth,
    )
    badge.add(new_lbl)
    badge.label = new_lbl
    scene.play(FadeIn(new_lbl), run_time=run_time * 0.45, rate_func=smooth)
    scene.play(
        badge.animate.scale(1.08, about_point=badge.get_center()),
        rate_func=there_and_back,
        run_time=0.22,
    )


def make_stem_upright(height=4.2, width=1.45, color=SAGE, tubes=False):
    """Schematic upright plant stem cylinder."""
    body = RoundedRectangle(
        corner_radius=width * 0.22, width=width, height=height,
        stroke_color=color, stroke_width=3.5, fill_color=color, fill_opacity=0.28,
    )
    top_cap = Ellipse(width=width * 0.88, height=width * 0.20, stroke_color=color,
                      stroke_width=2.6, fill_color=color, fill_opacity=0.45)
    top_cap.move_to([0, height / 2 - width * 0.18, 0])
    bot_cap = Arc(
        radius=width * 0.44, start_angle=PI, angle=PI,
        stroke_color=color, stroke_width=2.6,
    ).stretch(0.20, 1).move_to([0, -height / 2 + width * 0.14, 0])
    g = VGroup(body, top_cap, bot_cap)
    g.body = body
    g.top_cap = top_cap
    if tubes:
        t_lines = VGroup()
        for dx in (-0.34, -0.10, 0.14, 0.36):
            ln = DashedLine(
                [dx * width, height / 2 - 0.22, 0],
                [dx * width, -height / 2 + 0.16, 0],
                color=AIR_RIM, stroke_width=2.2, dash_length=0.14,
            ).set_opacity(0.65)
            ln.layout_ok = True
            t_lines.add(ln)
        g.add(t_lines)
        g.tubes = t_lines
    return g


def make_xray_source(color=XRAY, label="X-ray source"):
    """Schematic X-ray tube box with nozzle at right."""
    box = RoundedRectangle(corner_radius=0.14, width=1.15, height=1.55,
                           stroke_color=color, stroke_width=3.0,
                           fill_color=STAGE_BG, fill_opacity=0.95)
    nozzle = Polygon(
        box.get_right() + UP * 0.34,
        box.get_right() + RIGHT * 0.28 + UP * 0.16,
        box.get_right() + RIGHT * 0.28 + DOWN * 0.16,
        box.get_right() + DOWN * 0.34,
        stroke_color=color, stroke_width=2.8, fill_color=color, fill_opacity=0.35,
    )
    emitter = Dot(nozzle.get_right() + LEFT * 0.06, radius=0.09, color=color)
    lbl = T(label, size=24, color=color).next_to(box, DOWN, buff=0.18)
    g = VGroup(box, nozzle, emitter, lbl)
    g.nozzle_tip = nozzle.get_right()
    g.box = box
    g.nozzle = nozzle
    g.emitter = emitter
    g.label = lbl
    return g


def make_3d_stem_stack(n_slices=6, radius=0.82, dy=0.34, y_shift=0.0, show_tubes=True):
    """Schematic stacked virtual slices forming a 3D cutaway cylinder."""
    slices = VGroup()
    for k in range(n_slices):
        y = y_shift + (k - (n_slices - 1) / 2) * dy
        el_outer = Ellipse(width=radius * 2.0, height=radius * 0.56,
                           stroke_color=SAGE, stroke_width=3.0,
                           fill_color=SAGE, fill_opacity=0.18 + 0.04 * (k / max(n_slices - 1, 1))).move_to([0, y, 0])
        dots = VGroup()
        for idx, (nx, ny) in enumerate([(-0.42, 0.25), (0.38, -0.22), (0.02, 0.45), (-0.28, -0.35), (0.25, 0.22)]):
            is_dark = idx in (0, 1)
            d = Ellipse(
                width=radius * 0.24, height=radius * 0.08,
                fill_color=AIR_FILL if is_dark else WATER, fill_opacity=0.95,
                stroke_color=AIR_RIM if is_dark else "#8BE5EB",
                stroke_width=1.8 if is_dark else 1.2,
            ).move_to([nx * radius, y + ny * radius * 0.26, 0])
            dots.add(d)
        slices.add(VGroup(el_outer, dots))
    g = VGroup(slices)
    if show_tubes:
        y_bot = y_shift - ((n_slices - 1) / 2) * dy
        y_top = y_shift + ((n_slices - 1) / 2) * dy
        rails = VGroup(
            Line([-radius, y_bot, 0], [-radius, y_top, 0], color=SAGE, stroke_width=2.6),
            Line([radius, y_bot, 0], [radius, y_top, 0], color=SAGE, stroke_width=2.6),
        )
        g.add(rails)
    g.slices = slices
    return g


def make_ct_3d_stack(n_slices=6, radius=0.95, dy=0.36, y_shift=0.0):
    """Grayscale CT 3D cutaway cylinder showing vertical bright water columns and dark air shafts."""
    slices = VGroup()
    col_specs = [
        (-0.42, 0.22, True),   # dark air shaft (top-left)
        (0.40, -0.22, True),   # dark air shaft (bottom-right)
        (0.0, 0.42, False),    # bright water column
        (0.45, 0.16, False),   # bright water column
        (-0.44, -0.18, False), # bright water column
        (0.04, -0.40, False),  # bright water column
    ]
    for k in range(n_slices):
        y = y_shift + (k - (n_slices - 1) / 2) * dy
        el_outer = Ellipse(
            width=radius * 2.0, height=radius * 0.56,
            stroke_color="#9BA4AE", stroke_width=2.4,
            fill_color="#6E7781", fill_opacity=0.28 + 0.05 * (k / max(n_slices - 1, 1)),
        ).move_to([0, y, 0])
        dots = VGroup()
        for cx, cy, is_dark in col_specs:
            d = Ellipse(
                width=radius * 0.22, height=radius * 0.075,
                fill_color="#0B0E12" if is_dark else "#DCE2E8", fill_opacity=0.96,
                stroke_color="#384049" if is_dark else "#8A939E",
                stroke_width=1.4,
            ).move_to([cx * radius, y + cy * radius * 0.26, 0])
            dots.add(d)
        slices.add(VGroup(el_outer, dots))
    y_bot = y_shift - ((n_slices - 1) / 2) * dy
    y_top = y_shift + ((n_slices - 1) / 2) * dy
    shafts = VGroup()
    for cx, cy, is_dark in col_specs:
        x_p = cx * radius
        dy_p = cy * radius * 0.26
        sh = Line(
            [x_p, y_bot + dy_p, 0], [x_p, y_top + dy_p, 0],
            color="#0B0E12" if is_dark else "#DCE2E8",
            stroke_width=5.5 if is_dark else 4.5,
        ).set_opacity(0.45 if is_dark else 0.55)
        sh.layout_ok = True
        shafts.add(sh)
    rails = VGroup(
        Line([-radius, y_bot, 0], [-radius, y_top, 0], color="#9BA4AE", stroke_width=2.2),
        Line([radius, y_bot, 0], [radius, y_top, 0], color="#9BA4AE", stroke_width=2.2),
    )
    g = VGroup(shafts, rails, slices)
    g.slices = slices
    g.shafts = shafts
    return g


# -----------------------------------------------------------------------------
# Scenes
# -----------------------------------------------------------------------------
class S00G7Hook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        stem = make_stem_upright(height=5.0, width=1.80, color=SAGE, tubes=False).move_to([-0.25, -0.10, 0])
        stem.body.set_fill(SAGE, opacity=0.62)  # opaque sage outer wall

        # Faint dashed vertical tube outlines beneath the outer wall
        tubes = VGroup()
        for dx in (-0.34, -0.10, 0.14, 0.36):
            ln = DashedLine(
                [-0.25 + dx * 1.80, -0.10 + 5.0 / 2 - 0.36, 0],
                [-0.25 + dx * 1.80, -0.10 - 5.0 / 2 + 0.24, 0],
                color=AIR_RIM, stroke_width=2.6, dash_length=0.18,
            ).set_opacity(0.32)
            ln.layout_ok = True
            tubes.add(ln)

        self.add(tag)
        self.play(FadeIn(badge), FadeIn(stem, shift=UP * 0.12), FadeIn(tubes), run_time=0.55)

        # Beat 1: 'Slicing a stem can change its tubes'
        self.at("slicing a stem")
        cut_line = Line([-1.85, -0.10, 0], [1.35, -0.10, 0], color=CUT, stroke_width=6.5)
        cut_line.layout_ok = True
        self.play(
            tubes.animate.set_opacity(0.72),
            Create(cut_line),
            run_time=0.65,
        )
        self.play(
            tubes.animate.set_opacity(0.35),
            FadeOut(cut_line),
            run_time=0.85,
        )
        self.play(tubes.animate.set_opacity(0.65), run_time=0.55, rate_func=there_and_back)

        # Beat 2: 'X-ray microtomography, or microCT'
        self.at("x ray")
        label = T("X-ray microtomography\n(microCT)", size=30, color=TEXT, weight=BOLD,
                  line_spacing=1.18).move_to([3.55, -0.10, 0])
        self.play(FadeIn(label, shift=LEFT * 0.15), run_time=0.65)

        # Beat 3: 'see inside without cutting?'
        self.at("see inside")
        q_chip = chip("?", color=TEXT, size=48, pad=0.26, fill_opacity=0.18).move_to([-0.25, 2.90, 0])
        self.play(FadeIn(q_chip, scale=0.72), run_time=0.45)
        self.play(q_chip.animate.scale(1.10), rate_func=there_and_back, run_time=0.65)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "X-ray Microtomography, From Shadows to Controls"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        stem = make_stem_upright(height=4.4, width=1.55, color=SAGE, tubes=True).move_to([-0.25, -0.10, 0])
        self.add(badge, tag, stem)

        # Center third frosted glass jar with two distinct schematic solid shapes inside:
        #   taller cylinder (light warm-gray #C5C2BC) & shorter block (cool slate-white #DCE4EC)
        jar_c = np.array([-0.15, -0.15, 0.0])
        jar_r = 1.48
        cyl_off = np.array([-0.42, 0.08, 0.0])
        blk_off = np.array([0.42, -0.28, 0.0])

        def make_jar_shapes(center, scale=1.0, opacity=0.92):
            # Taller cylinder (warm gray)
            cw, ch = 0.42 * scale, 1.38 * scale
            cyl_body = RoundedRectangle(corner_radius=0.06 * scale, width=cw, height=ch,
                                        fill_color="#C5C2BC", fill_opacity=opacity,
                                        stroke_color="#E8E4DC", stroke_width=2.0)
            cyl_top = Ellipse(width=cw, height=0.14 * scale, fill_color="#D9D5CE", fill_opacity=opacity,
                              stroke_color="#E8E4DC", stroke_width=1.6).move_to([0, ch / 2 - 0.02 * scale, 0])
            cyl = VGroup(cyl_body, cyl_top).move_to(center + cyl_off * scale)
            # Shorter block (cool slate-white)
            bw, bh = 0.56 * scale, 0.72 * scale
            blk = RoundedRectangle(corner_radius=0.05 * scale, width=bw, height=bh,
                                   fill_color="#DCE4EC", fill_opacity=opacity,
                                   stroke_color=TEXT, stroke_width=2.0).move_to(center + blk_off * scale)
            return VGroup(cyl, blk)

        jar_bg = Circle(radius=jar_r, stroke_color="#DCE4EC", stroke_width=3.2,
                        fill_color="#DCE4EC", fill_opacity=0.12).move_to(jar_c)
        jar_glint = Arc(radius=jar_r * 0.88, start_angle=2.15, angle=0.65, arc_center=jar_c,
                        stroke_color=TEXT, stroke_width=2.6, stroke_opacity=0.40)
        jar_shapes = make_jar_shapes(jar_c, scale=1.0, opacity=0.72)
        jar_grp = VGroup(jar_bg, jar_shapes, jar_glint)

        self.play(
            stem.animate.scale(0.55).move_to([-4.65, -0.75, 0]).set_opacity(0.45),
            FadeIn(jar_grp, shift=LEFT * 0.35),
            run_time=1.1,
        )

        # Orbit track with 4 crisp dot ticks
        orbit_r = 2.02
        orbit_track = DashedVMobject(
            Circle(radius=orbit_r, stroke_color=TEXT, stroke_width=2.0, stroke_opacity=0.42),
            num_dashes=36,
        ).move_to(jar_c)
        orbit_angles = [0.0, PI / 2, PI, 3 * PI / 2]
        ticks = VGroup(*[
            Dot(jar_c + orbit_r * np.array([np.cos(a), np.sin(a), 0.0]), radius=0.075, color=TEXT)
            for a in orbit_angles
        ])

        self.at("circle a frosted jar")
        theta = ValueTracker(0.0)

        def make_lamp():
            a = theta.get_value()
            d = np.array([np.cos(a), np.sin(a), 0.0])
            perp = np.array([-d[1], d[0], 0.0])
            pos = jar_c + d * (orbit_r + 0.14)
            cone = Polygon(
                pos,
                jar_c - d * (jar_r * 0.85) + perp * (jar_r * 0.62),
                jar_c - d * (jar_r * 0.85) - perp * (jar_r * 0.62),
                fill_color=XRAY, fill_opacity=0.18, stroke_color=XRAY, stroke_width=1.6,
            )
            bulb = Dot(pos, radius=0.14, color=XRAY, stroke_color=AIR_RIM, stroke_width=1.8)
            cone.layout_ok = bulb.layout_ok = True
            return VGroup(cone, bulb)

        lamp = always_redraw(make_lamp)
        self.add(orbit_track, ticks, lamp)
        self.play(theta.animate.set_value(0.55 * PI), run_time=1.4, rate_func=smooth)

        # Helper to build 4 flat 2D silhouette shadow cards on right third
        card_xs = 4.35
        card_ys = [1.55, 0.45, -0.65, -1.75]
        # Card 1: overlapping; Cards 2 & 3: separated; Card 4: shifted
        card_specs = [
            # (cyl_dx, cyl_h, blk_dx, blk_h)
            (0.00, 0.56, 0.06, 0.30),   # card 1: overlapping
            (-0.34, 0.56, 0.32, 0.30),  # card 2: separated
            (0.32, 0.56, -0.34, 0.30),  # card 3: separated (opposite side)
            (-0.14, 0.56, 0.24, 0.30),  # card 4: shifted
        ]
        cards = VGroup()
        for k, (cdx, ch, bdx, bh) in enumerate(card_specs):
            cy = card_ys[k]
            frame = RoundedRectangle(corner_radius=0.09, width=1.95, height=0.88,
                                     stroke_color=TEXT, stroke_width=2.2,
                                     fill_color="#46505E", fill_opacity=0.96).move_to([card_xs, cy, 0])
            s_cyl = Rectangle(width=0.28, height=ch, fill_color="#0B0E12", fill_opacity=0.96,
                              stroke_color="#6E7781", stroke_width=1.4).move_to([card_xs + cdx, cy - 0.06, 0])
            s_blk = Rectangle(width=0.38, height=bh, fill_color="#0B0E12", fill_opacity=0.96,
                              stroke_color="#6E7781", stroke_width=1.4).move_to([card_xs + bdx, cy - 0.18, 0])
            cards.add(VGroup(frame, s_cyl, s_blk))

        self.at("each angle casts")
        shadow_lbl = T("shadow", size=28, color=XRAY, weight=BOLD).move_to([card_xs, 2.35, 0])
        self.play(FadeIn(shadow_lbl), run_time=0.35)
        stop_targets = [0.0, PI / 2, PI, 3 * PI / 2]
        for k, tgt in enumerate(stop_targets):
            if k == 0:
                self.play(theta.animate.set_value(TAU), run_time=0.45, rate_func=smooth)
                theta.set_value(0.0)
            else:
                self.play(theta.animate.set_value(tgt), run_time=0.42, rate_func=smooth)
            flash = Circle(radius=0.30, stroke_color=XRAY, stroke_width=4.0, fill_opacity=0).move_to(
                jar_c + (orbit_r + 0.14) * np.array([np.cos(tgt), np.sin(tgt), 0.0])
            )
            flash.layout_ok = True
            self.play(
                FadeIn(cards[k], shift=LEFT * 0.25),
                FadeIn(flash, scale=0.6),
                run_time=0.28,
            )
            self.play(FadeOut(flash, scale=1.3), run_time=0.14)

        # Beat 3: back-projection lines sweep back from all 4 shadow cards into rising 3D stack
        self.at("combining those angles")
        self.remove(lamp)
        bp_lines = VGroup(*[
            Polygon(
                cards[k].get_left() + UP * 0.18,
                cards[k].get_left() + DOWN * 0.18,
                jar_c + DOWN * 0.55,
                jar_c + UP * 0.55,
                fill_color=XRAY, fill_opacity=0.09,
                stroke_color=XRAY, stroke_width=1.4, stroke_opacity=0.45,
            )
            for k in range(4)
        ])
        for pl in bp_lines:
            pl.layout_ok = True

        rings_3d = VGroup(*[
            Ellipse(width=jar_r * 1.82, height=0.34, stroke_color=XRAY, stroke_width=1.6,
                    stroke_opacity=0.38, fill_color=XRAY, fill_opacity=0.04)
            .move_to([jar_c[0], jar_c[1] - 0.85 + i * 0.34, 0])
            for i in range(6)
        ])
        stack_lbl = T("3D stack", size=28, color=GOLD, weight=BOLD).move_to([jar_c[0], 2.25, 0])
        solid_shapes = make_jar_shapes(jar_c, scale=1.06, opacity=1.0)
        jar_outline = RoundedRectangle(corner_radius=0.28, width=jar_r * 1.86, height=2.25,
                                       stroke_color="#DCE4EC", stroke_width=2.6,
                                       fill_opacity=0).move_to(jar_c)

        self.play(
            FadeOut(orbit_track), FadeOut(ticks), FadeOut(jar_bg), FadeOut(jar_glint),
            FadeIn(bp_lines),
            run_time=0.55,
        )
        self.play(
            LaggedStart(*[FadeIn(r, shift=UP * 0.10) for r in rings_3d], lag_ratio=0.10),
            Transform(jar_shapes, solid_shapes),
            FadeIn(jar_outline),
            FadeIn(stack_lbl),
            run_time=1.35,
        )
        self.play(FadeOut(bp_lines), run_time=0.45)

        # Beat 4: 'MicroCT spins a stem in X-rays'
        self.at("micro ct spins")
        src = make_xray_source(XRAY, "X-rays").move_to([-4.65, -0.25, 0])
        stage_stem = make_stem_upright(height=3.0, width=1.15, color=SAGE, tubes=True).move_to([0.0, -0.20, 0])
        holder = RoundedRectangle(corner_radius=0.06, width=1.65, height=0.22,
                                  stroke_color=TEXT, stroke_width=2.4,
                                  fill_color=STAGE_BG, fill_opacity=1.0).move_to([0.0, -1.85, 0])
        det_arr = _make_detector_strip_mobj(
            np.array([0.85, 0.85, 0.55, 0.30, 0.25, 0.55, 0.82, 0.35, 0.28, 0.55, 0.85, 0.85]),
            width=0.46, height=3.15,
        ).move_to([4.15, -0.20, 0])
        det_border = RoundedRectangle(corner_radius=0.06, width=0.52, height=3.22,
                                      stroke_color=TEXT, stroke_width=2.4, fill_opacity=0).move_to([4.15, -0.20, 0])

        self.play(
            FadeOut(stem), FadeOut(cards), FadeOut(shadow_lbl),
            FadeOut(rings_3d), FadeOut(jar_shapes), FadeOut(jar_outline), FadeOut(stack_lbl),
            FadeIn(src), FadeIn(stage_stem), FadeIn(holder),
            FadeIn(det_arr), FadeIn(det_border),
            run_time=0.80,
        )

        spin = ValueTracker(0.0)
        self.remove(stage_stem)

        def make_spin_stem():
            ang = spin.get_value()
            body = RoundedRectangle(
                corner_radius=1.15 * 0.22, width=1.15, height=3.0,
                stroke_color=SAGE, stroke_width=3.5, fill_color=SAGE, fill_opacity=0.35,
            ).move_to([0.0, -0.20, 0])
            top_cap = Ellipse(width=1.15 * 0.88, height=1.15 * 0.20, stroke_color=SAGE,
                              stroke_width=2.6, fill_color=SAGE, fill_opacity=0.50).move_to([0.0, 1.09, 0])
            t_lines = VGroup()
            for off in (0.0, PI / 2, PI, 3 * PI / 2):
                a = ang + off
                dx = 0.38 * np.sin(a)
                op = float(np.clip(0.25 + 0.65 * (0.5 + 0.5 * np.cos(a)), 0.25, 0.90))
                ln = DashedLine([dx, 1.05, 0], [dx, -1.55, 0], color=AIR_RIM,
                                stroke_width=2.2, dash_length=0.14).set_opacity(op)
                ln.layout_ok = True
                t_lines.add(ln)
            beam = Polygon(
                src.nozzle.get_right(), [3.90, 1.32, 0], [3.90, -1.72, 0],
                fill_color=XRAY, fill_opacity=0.18, stroke_color=XRAY, stroke_width=1.8,
            )
            beam.layout_ok = True
            return VGroup(beam, body, t_lines, top_cap)

        live_stage = always_redraw(make_spin_stem)
        self.add(live_stage)
        self.play(spin.animate.set_value(TAU), run_time=1.8, rate_func=linear)
        self.finish()


class S03HsContrast(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        src = make_xray_source(XRAY, "X-ray source").move_to([-5.05, -0.25, 0])
        det_c = np.array([4.35, -0.25, 0.0])
        det_h = 3.55
        det_w = 0.52
        det_border = RoundedRectangle(corner_radius=0.06, width=det_w, height=det_h,
                                      stroke_color=TEXT, stroke_width=2.6,
                                      fill_color="#1A1E24", fill_opacity=1.0).move_to(det_c)
        det_lbl = T("raw shadow\n(detector)", size=24, color=TEXT, weight=BOLD,
                    line_spacing=1.1).move_to([det_c[0], 2.15, 0])
        self.add(badge, tag, src, det_border, det_lbl)

        stem_c = np.array([-0.55, -0.25, 0.0])
        stem_r = 1.55
        tube_r = 0.34

        # Beat 1: clear water vs air contrast (3 thick parallel rays)
        outer = Circle(radius=stem_r, stroke_color=SAGE, stroke_width=5.5,
                       fill_color=SAGE, fill_opacity=0.22).move_to(stem_c)
        inner = Circle(radius=stem_r * 0.88, stroke_color=SAGE, stroke_width=1.8, fill_opacity=0).move_to(stem_c)
        y_wall = 1.12
        y_water = 0.05
        y_air = -0.95
        w_tube = Circle(radius=tube_r, fill_color=WATER, fill_opacity=1.0,
                        stroke_color="#8BE5EB", stroke_width=2.4).move_to([stem_c[0], stem_c[1] + y_water, 0])
        a_tube = Circle(radius=tube_r, fill_color=AIR_FILL, fill_opacity=1.0,
                        stroke_color=AIR_RIM, stroke_width=3.2).move_to([stem_c[0], stem_c[1] + y_air, 0])
        w_lbl = T("water", size=24, color=WATER, weight=BOLD).next_to(w_tube, UP, buff=0.08)
        a_lbl = T("air", size=22, color=AIR_RIM, weight=BOLD).move_to(a_tube.get_center())
        a_lbl.layout_ok = True

        # Build grayscale detector strip for Beat 1
        ys_det = np.linspace(-det_h / 2, det_h / 2, 120)
        vals_b1 = np.ones_like(ys_det) * 0.85
        for i, yv in enumerate(ys_det):
            if abs(yv - y_wall) < 0.28:
                vals_b1[i] = 0.26  # dense wall blocks -> dark notch
            elif abs(yv - y_water) < tube_r:
                vals_b1[i] = 0.16  # water blocks -> dark notch
            elif abs(yv - y_air) < tube_r:
                vals_b1[i] = 0.88  # air barely blocks -> bright band
            elif abs(yv) < stem_r:
                vals_b1[i] = 0.56  # cortex/stem background
        det_b1 = _make_detector_strip_mobj(vals_b1, width=det_w - 0.06, height=det_h - 0.06).move_to(det_c)

        def make_ray(y_off, out_width, out_op):
            yw = stem_c[1] + y_off
            dx = np.sqrt(max(0.0, stem_r * stem_r - y_off * y_off))
            l_in = Line([-3.95, yw, 0], [stem_c[0] - dx, yw, 0], color=XRAY, stroke_width=5.5).set_opacity(0.95)
            l_mid = Line([stem_c[0] - dx, yw, 0], [stem_c[0] + dx, yw, 0],
                         color=XRAY, stroke_width=(5.5 + out_width) * 0.5).set_opacity(0.55)
            l_out = Line([stem_c[0] + dx, yw, 0], [det_c[0] - det_w / 2, yw, 0],
                         color=XRAY, stroke_width=out_width).set_opacity(out_op)
            for l in (l_in, l_mid, l_out):
                l.layout_ok = True
            return VGroup(l_in, l_mid, l_out)

        ray_wall = make_ray(y_wall, out_width=1.6, out_op=0.28)
        ray_water = make_ray(y_water, out_width=1.4, out_op=0.22)
        ray_air = make_ray(y_air, out_width=4.6, out_op=0.86)

        self.add(outer, inner, w_tube, a_tube, w_lbl, a_lbl)

        self.at("why do x")
        hop_badge(self, badge, 1, run_time=0.6)

        # Beat 1a: wall & water block -> dark
        self.at("dense walls and water")
        blk_line = Line([det_c[0] + 0.36, stem_c[1] + y_water - 0.18, 0],
                        [det_c[0] + 0.36, stem_c[1] + y_wall + 0.18, 0], color=TEXT, stroke_width=2.6)
        blk_lbl = T("blocked\n= dark", size=24, color=TEXT, weight=BOLD,
                    line_spacing=1.1).move_to([det_c[0] + 1.25, stem_c[1] + 0.62, 0])
        self.play(
            FadeIn(det_b1),
            Create(ray_wall), Create(ray_water),
            Create(blk_line), FadeIn(blk_lbl),
            run_time=1.0,
        )

        # Beat 1b: air barely blocks -> bright band
        self.at("while air barely")
        air_band_lbl = T("air barely\nblocks", size=24, color=XRAY, weight=BOLD,
                         line_spacing=1.1).move_to([det_c[0] + 1.28, stem_c[1] + y_air, 0])
        self.play(Create(ray_air), FadeIn(air_band_lbl), run_time=0.85)
        self.wait(0.8)

        # Beat 2: overlap — air tube fades, two matching bright teal water tubes line up front-to-back
        self.at("one flat shadow")
        self.play(
            FadeOut(a_tube), FadeOut(a_lbl), FadeOut(w_tube), FadeOut(w_lbl),
            FadeOut(ray_wall), FadeOut(ray_water), FadeOut(ray_air),
            FadeOut(blk_line), FadeOut(blk_lbl), FadeOut(air_band_lbl),
            FadeOut(det_b1),
            run_time=0.55,
        )

        rot = ValueTracker(0.0)
        w1_loc = np.array([-0.68, 0.0])
        w2_loc = np.array([0.68, 0.0])
        r2 = 0.30

        def rot_pt(v, a):
            c, s = np.cos(a), np.sin(a)
            return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])

        def make_overlap_dyn():
            a = rot.get_value()
            p1 = rot_pt(w1_loc, a)
            p2 = rot_pt(w2_loc, a)
            t1 = Circle(radius=r2, fill_color=WATER, fill_opacity=1.0,
                        stroke_color="#8BE5EB", stroke_width=2.2).move_to([stem_c[0] + p1[0], stem_c[1] + p1[1], 0])
            t2 = Circle(radius=r2, fill_color=WATER, fill_opacity=1.0,
                        stroke_color="#8BE5EB", stroke_width=2.2).move_to([stem_c[0] + p2[0], stem_c[1] + p2[1], 0])

            rays = VGroup()
            for yr in np.linspace(-1.25, 1.25, 11):
                yw = stem_c[1] + yr
                dx = np.sqrt(max(0.0, stem_r * stem_r - yr * yr))
                d1 = 2.0 * np.sqrt(max(0.0, r2 * r2 - (yr - p1[1]) ** 2))
                d2 = 2.0 * np.sqrt(max(0.0, r2 * r2 - (yr - p2[1]) ** 2))
                I = float(np.exp(-0.28 * max(0.0, 2 * dx - d1 - d2) - 1.9 * (d1 + d2)))
                l_in = Line([-3.95, yw, 0], [stem_c[0] - dx, yw, 0], color=XRAY, stroke_width=3.2).set_opacity(0.85)
                l_out = Line([stem_c[0] + dx, yw, 0], [det_c[0] - det_w / 2, yw, 0],
                             color=XRAY, stroke_width=1.0 + 2.4 * I).set_opacity(0.10 + 0.78 * I)
                l_in.layout_ok = l_out.layout_ok = True
                rays.add(l_in, l_out)

            # Dynamic grayscale detector bars matching current rotation angle
            strip = VGroup()
            n_b = 36
            bh = (det_h - 0.08) / n_b
            for k in range(n_b):
                yr = -det_h / 2 + 0.04 + (k + 0.5) * bh
                if abs(yr) > stem_r:
                    I = 0.86
                else:
                    dx = np.sqrt(max(0.0, stem_r * stem_r - yr * yr))
                    d1 = 2.0 * np.sqrt(max(0.0, r2 * r2 - (yr - p1[1]) ** 2))
                    d2 = 2.0 * np.sqrt(max(0.0, r2 * r2 - (yr - p2[1]) ** 2))
                    I = float(np.exp(-0.24 * max(0.0, 2 * dx - d1 - d2) - 2.1 * (d1 + d2)))
                g_val = int(np.clip(22 + I * 215, 18, 240))
                col_hex = f"#{g_val:02X}{g_val:02X}{g_val:02X}"
                bar = Rectangle(width=det_w - 0.06, height=bh + 0.01,
                                fill_color=col_hex, fill_opacity=1.0, stroke_width=0).move_to([det_c[0], det_c[1] + yr, 0])
                bar.layout_ok = True
                strip.add(bar)
            return VGroup(rays, t1, t2, strip)

        ov_dyn = always_redraw(make_overlap_dyn)
        dip1_lbl = T("1 dip (overlap)", size=26, color=GOLD, weight=BOLD).move_to([det_c[0] - 0.15, -2.55, 0])
        self.add(ov_dyn)
        self.play(FadeIn(dip1_lbl), run_time=0.55)

        self.at("rotates the sample")
        dip2_lbl = T("2 dips", size=26, color=GOLD, weight=BOLD).move_to([det_c[0] - 0.15, -2.55, 0])
        self.play(
            rot.animate.set_value(PI / 2),
            swap(dip1_lbl, dip2_lbl, run_time=0.7),
            run_time=1.35, rate_func=smooth,
        )
        self.wait(0.55)
        dip1_back = T("1 dip (overlap)", size=26, color=GOLD, weight=BOLD).move_to([det_c[0] - 0.15, -2.55, 0])
        self.play(
            rot.animate.set_value(PI),
            swap(dip2_lbl, dip1_back, run_time=0.55),
            run_time=1.2, rate_func=smooth,
        )
        self.finish()


class S04HsReconstruct(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Clean three-column flow (NO synchrotron, NO insect tube, NO stopwatch)
        # Left third: compact schematic X-ray stage spinning steadily + narrow grayscale strip
        src = make_xray_source(XRAY, "X-ray source")
        src.remove(src.label)
        src.scale(0.68).move_to([-5.55, -0.25, 0])
        src_lbl = T("X-ray source", size=22, color=XRAY).next_to(src, DOWN, buff=0.18)
        stem_c = np.array([-3.95, -0.25, 0.0])
        det_c = np.array([-2.68, -0.25, 0.0])
        det_raw = _make_detector_strip_mobj(
            np.array([0.85, 0.72, 0.42, 0.20, 0.55, 0.78, 0.28, 0.22, 0.62, 0.85]),
            width=0.34, height=2.65,
        ).move_to(det_c)
        det_raw_b = RoundedRectangle(corner_radius=0.05, width=0.40, height=2.72,
                                     stroke_color=TEXT, stroke_width=2.2, fill_opacity=0).move_to(det_c)
        raw_lbl = T("raw shadows", size=24, color=TEXT, weight=BOLD).move_to([-3.65, -2.25, 0])
        ang_ring = Circle(radius=0.88, stroke_color=XRAY, stroke_width=2.0, stroke_opacity=0.55).move_to(stem_c)
        spin = ValueTracker(0.0)

        def make_spin_stage():
            a = spin.get_value()
            beam = Polygon(
                src.nozzle.get_right(),
                [det_c[0] - 0.22, 0.95, 0],
                [det_c[0] - 0.22, -1.45, 0],
                fill_color=XRAY, fill_opacity=0.18, stroke_color=XRAY, stroke_width=1.4,
            )
            body = RoundedRectangle(corner_radius=0.18, width=0.86, height=2.25,
                                    stroke_color=SAGE, stroke_width=3.0,
                                    fill_color=SAGE, fill_opacity=0.38).move_to(stem_c)
            dot = Dot(stem_c + 0.88 * np.array([np.cos(a), np.sin(a), 0.0]), radius=0.07, color=XRAY)
            beam.layout_ok = body.layout_ok = dot.layout_ok = True
            return VGroup(beam, body, dot)

        stage_dyn = always_redraw(make_spin_stage)
        self.add(src, src_lbl, ang_ring, stage_dyn, det_raw, det_raw_b, raw_lbl)
        self.play(spin.animate.set_value(PI * 0.95), run_time=2.6, rate_func=linear)

        # Center third: computer arrow pulls 4 narrow angled grayscale strips inward into ONE CT slice
        self.at("a computer combines")
        slice_c = np.array([0.45, -0.25, 0.0])
        comp_arrow = Arrow([-2.38, -0.25, 0], [-1.08, -0.25, 0], color=TEXT, stroke_width=4.2, buff=0)
        comp_lbl = T("computer", size=22, color=TEXT, weight=BOLD).move_to([-1.66, -0.78, 0])
        self.play(GrowArrow(comp_arrow), FadeIn(comp_lbl), spin.animate.set_value(PI * 1.15), run_time=0.55, rate_func=linear)

        # Four angled grayscale strips + intersecting faint back-projection lines
        strips = Group()
        bp_lines = VGroup()
        for k, deg in enumerate((0, 45, 90, 135)):
            ang = np.deg2rad(deg)
            d = np.array([np.cos(ang), np.sin(ang), 0.0])
            st = _make_detector_strip_mobj(
                np.array([0.85, 0.55, 0.22, 0.72, 0.30, 0.22, 0.68, 0.85]),
                width=0.22, height=1.65,
            ).rotate(ang).move_to(slice_c + d * 1.38)
            strips.add(st)
            ln = Line(slice_c - d * 1.48, slice_c + d * 1.48, color=XRAY, stroke_width=1.6).set_opacity(0.32)
            ln.layout_ok = True
            bp_lines.add(ln)

        ct_slice = make_ct_slice_mobj(radius=1.18, dark_set=OLD_DARK, center=slice_c, seed=7)
        vslice_lbl = T("virtual slice", size=24, color=TEXT, weight=BOLD).move_to([slice_c[0], -2.25, 0])

        self.play(FadeIn(strips), FadeIn(bp_lines), spin.animate.set_value(PI * 1.45), run_time=0.65, rate_func=linear)
        self.play(
            *[st.animate.move_to(slice_c).set_opacity(0.15) for st in strips],
            FadeIn(ct_slice),
            FadeIn(vslice_lbl),
            spin.animate.set_value(PI * 1.85),
            run_time=1.05, rate_func=smooth,
        )
        self.play(FadeOut(strips), FadeOut(bp_lines), spin.animate.set_value(PI * 2.0), run_time=0.35, rate_func=linear)

        # Right third: 6 identical thin horizontal grayscale slices peel upward into a 3D stack
        self.at("and stacks them")
        stack_c = np.array([4.35, -0.25, 0.0])
        stack3d = make_ct_3d_stack(n_slices=6, radius=1.05, dy=0.36, y_shift=-0.25).move_to(stack_c)
        stack_lbl = T("3D stack", size=24, color=GOLD, weight=BOLD).move_to([stack_c[0], -2.25, 0])
        arr_r = Arrow([1.95, -0.25, 0], [3.05, -0.25, 0], color=TEXT, stroke_width=3.6, buff=0)
        self.play(
            GrowArrow(arr_r),
            LaggedStart(*[FadeIn(s, shift=UP * 0.14) for s in stack3d.slices], lag_ratio=0.14),
            FadeIn(stack3d.shafts), FadeIn(stack_lbl),
            spin.animate.set_value(PI * 2.6),
            run_time=1.55, rate_func=linear,
        )
        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Beat 1: inversion widget on left third -> realistic grayscale CT slice at center-right
        det_c = np.array([-4.45, 0.0, 0.0])
        det_h = 2.85
        det_w = 0.48
        ys_d = np.linspace(-det_h / 2, det_h / 2, 100)
        vals = np.ones_like(ys_d) * 0.72
        for i, yv in enumerate(ys_d):
            if abs(yv - 0.55) < 0.34:
                vals[i] = 0.14  # dark notch next to water dot
            elif abs(yv + 0.55) < 0.34:
                vals[i] = 0.90  # bright band next to air dot
        det_img = _make_detector_strip_mobj(vals, width=det_w - 0.06, height=det_h - 0.06).move_to(det_c)
        det_b = RoundedRectangle(corner_radius=0.06, width=det_w, height=det_h,
                                 stroke_color=TEXT, stroke_width=2.4, fill_opacity=0).move_to(det_c)
        det_lbl = T("raw shadow", size=24, color=TEXT, weight=BOLD).next_to(det_b, UP, buff=0.18)

        w_dot = Dot([-5.25, 0.55, 0], radius=0.16, color=WATER, stroke_color="#8BE5EB", stroke_width=1.8)
        w_dot_lbl = T("water", size=22, color=WATER).next_to(w_dot, LEFT, buff=0.14)
        a_dot = Dot([-5.25, -0.55, 0], radius=0.16, color=AIR_FILL, stroke_color=AIR_RIM, stroke_width=2.4)
        a_dot_lbl = T("air", size=22, color=AIR_RIM).next_to(a_dot, LEFT, buff=0.14)

        flip_arrow = CurvedArrow([-3.85, 0.30, 0], [-0.95, 0.30, 0], angle=-0.35, color=TEXT, stroke_width=4.0)
        flip_lbl = T("flip to slice", size=24, color=TEXT, weight=BOLD).move_to([-2.40, 0.92, 0])
        cue_lines = T("shadow: blocked = dark\nslice: blocked = bright", size=22, color=GOLD,
                      line_spacing=1.22).move_to([-2.40, -0.45, 0])

        slice_c1 = np.array([1.75, -0.10, 0.0])
        slice_r1 = 1.95
        ct_slice = make_ct_slice_mobj(radius=slice_r1, dark_set=OLD_DARK, center=slice_c1, seed=7)

        self.add(det_img, det_b, det_lbl, w_dot, w_dot_lbl, a_dot, a_dot_lbl, ct_slice)

        self.at("now read one")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("slices flip the raw")
        self.play(Create(flip_arrow), FadeIn(flip_lbl), FadeIn(cue_lines), run_time=0.8)

        # Beat 2: fade out left inversion widget, shift slice smoothly to left-center (hero ~60% height)
        self.at("water filled xylem")
        left_widgets = Group(det_img, det_b, det_lbl, w_dot, w_dot_lbl, a_dot, a_dot_lbl,
                             flip_arrow, flip_lbl, cue_lines)
        slice_c2 = np.array([-1.25, -0.15, 0.0])
        slice_r2 = 2.08  # ~4.16 units diameter (~60% of frame height)
        self.play(
            FadeOut(left_widgets),
            ct_slice.animate.scale(slice_r2 / slice_r1).move_to(slice_c2),
            run_time=0.85, rate_func=smooth,
        )

        # Vertical grayscale legend bar on right third
        leg_x = 3.05
        leg_h = 2.05
        leg_arr = np.linspace(0.05, 0.92, 64)
        leg_img = _make_detector_strip_mobj(leg_arr, width=0.34, height=leg_h).move_to([leg_x, 1.35, 0])
        leg_b = RoundedRectangle(corner_radius=0.05, width=0.38, height=leg_h + 0.04,
                                 stroke_color=TEXT, stroke_width=2.0, fill_opacity=0).move_to([leg_x, 1.35, 0])
        lbl_bw = T("bright = water", size=24, color=TEXT, weight=BOLD).move_to([leg_x + 0.42, 2.02, 0], aligned_edge=LEFT)
        lbl_da = T("dark = air", size=24, color=TEXT, weight=BOLD).move_to([leg_x + 0.42, 0.68, 0], aligned_edge=LEFT)

        # Thin WHITE leader lines tagging two bright-gray conduits with 'xylem'
        p_x1 = ct_conduit_world_pos(3, slice_c2, slice_r2)
        p_x2 = ct_conduit_world_pos(4, slice_c2, slice_r2)
        xylem_lbl = T("xylem", size=26, color=TEXT, weight=BOLD).move_to([1.72, 1.38, 0])
        lx1 = Line(xylem_lbl.get_left() + LEFT * 0.08, p_x1 + RIGHT * 0.16, color=TEXT, stroke_width=2.4)
        lx2 = Line(xylem_lbl.get_left() + LEFT * 0.08, p_x2 + RIGHT * 0.16, color=TEXT, stroke_width=2.4)
        x_rings = make_ct_conduit_rings([3, 4], slice_c2, slice_r2, color=TEXT, width=3.2, scale=1.35)
        self.play(
            FadeIn(leg_img), FadeIn(leg_b), FadeIn(lbl_bw), FadeIn(lbl_da),
            Create(x_rings), Create(lx1), Create(lx2), FadeIn(xylem_lbl),
            run_time=0.85,
        )
        self.play(x_rings.animate.scale(1.06), rate_func=there_and_back, run_time=0.6)

        # Beat 3: Air-filled ones look dark -> highlight both with WHITE rings & 'embolism'
        self.at("air filled ones")
        emb_rings = make_ct_conduit_rings([0, 1], slice_c2, slice_r2, color=TEXT, width=4.2, scale=1.42)
        emb_lbl = T("embolism", size=26, color=TEXT, weight=BOLD).move_to([-4.62, 0.55, 0])
        emb_ptr = Line(emb_lbl.get_right() + RIGHT * 0.08,
                       ct_conduit_world_pos(0, slice_c2, slice_r2) + LEFT * 0.24,
                       color=TEXT, stroke_width=2.6)
        self.play(Create(emb_rings), Create(emb_ptr), FadeIn(emb_lbl), run_time=0.85)

        # Beat 4: longitudinal CT side-view inset with elongated near-black gas bubble, NO arrow
        self.at("marking an embolism")
        inset_c = np.array([4.35, -1.24, 0.0])
        inset_img = make_ct_longitudinal_mobj(width=1.45, height=2.25, bubble=False, seed=19, plug=True).move_to(inset_c)
        inset_b = RoundedRectangle(corner_radius=0.08, width=1.50, height=2.30,
                                   stroke_color=TEXT, stroke_width=2.2, fill_opacity=0).move_to(inset_c)
        inset_lbl = T("side view", size=24, color=TEXT, weight=BOLD).next_to(inset_b, DOWN, buff=0.14)
        self.play(FadeIn(inset_img), FadeIn(inset_b), FadeIn(inset_lbl), run_time=0.85)
        self.finish()


def _s07_ct_world(after=True):
    """Shared builder so s07_col_predict, s08_pause, and s09_col_answer match pixel for pixel."""
    stem = make_stem_upright(height=3.25, width=1.20, color=SAGE, tubes=False).move_to([-5.05, -0.58, 0])
    scan_plane = DashedLine([-5.95, 0.18, 0], [-4.15, 0.18, 0],
                            color=TEXT, stroke_width=3.2, dash_length=0.14)
    scan_plane.layout_ok = True
    scan_lbl = T("scan plane", size=22, color=TEXT).move_to([-5.05, 1.38, 0])

    water_bar = Rectangle(width=1.85, height=0.95, stroke_color=WATER, stroke_width=2.4,
                          fill_color=WATER, fill_opacity=0.28).move_to([-5.05, -1.65, 0])
    cut_line = Line([-5.88, -1.55, 0], [-4.22, -1.55, 0], color=CUT, stroke_width=5.2)
    cut_line.layout_ok = True

    b_center = np.array([-1.25, 0.10, 0.0])
    a_center = np.array([3.05, 0.10, 0.0])
    s_rad = 1.36

    before = make_ct_slice_mobj(radius=s_rad, dark_set=OLD_DARK, center=b_center, seed=7)
    b_head = T("Before cut", size=28, color=TEXT, weight=BOLD).move_to([b_center[0], b_center[1] + s_rad + 0.56, 0])
    b_cnt = M("2 dark / 10", size=26, color=TEXT).move_to([b_center[0], b_center[1] - s_rad - 0.50, 0])

    after_s = make_ct_slice_mobj(radius=s_rad, dark_set=AFTER_CUT_DARK, center=a_center, seed=7)
    a_head = T("After cut", size=28, color=TEXT, weight=BOLD).move_to([a_center[0], a_center[1] + s_rad + 0.56, 0])
    a_cnt = M("6 dark / 10", size=26, color=TEXT).move_to([a_center[0], a_center[1] - s_rad - 0.50, 0])

    parts = dict(
        stem=stem, scan_plane=scan_plane, scan_lbl=scan_lbl,
        water_bar=water_bar, cut_line=cut_line,
        before=before, b_head=b_head, b_cnt=b_cnt, b_center=b_center,
        after_s=after_s, a_head=a_head, a_cnt=a_cnt, a_center=a_center,
        s_rad=s_rad,
    )
    return parts


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        p = _s07_ct_world(after=True)
        self.add(badge, tag, p["stem"])

        self.at("scan one spot twice")
        self.play(Create(p["scan_plane"]), FadeIn(p["scan_lbl"]), run_time=0.7)

        self.at("suppose a slice")
        self.play(FadeIn(p["before"]), FadeIn(p["b_head"]), FadeIn(p["b_cnt"]), run_time=0.8)
        dark_pulse = make_ct_conduit_rings(OLD_DARK, p["b_center"], p["s_rad"],
                                           color=TEXT, width=4.0, scale=1.42)
        self.play(Create(dark_pulse), run_time=0.45)
        self.play(FadeOut(dark_pulse), run_time=0.35)

        self.at("cut under water")
        self.play(FadeIn(p["water_bar"]), Create(p["cut_line"]), run_time=0.8)

        self.at("and six are dark")
        after_pre = make_ct_slice_mobj(radius=p["s_rad"], dark_set=OLD_DARK, center=p["a_center"], seed=7)
        self.play(FadeIn(after_pre, shift=RIGHT * 0.25), FadeIn(p["a_head"]), run_time=0.55)
        # Transition smoothly from 2 dark to 6 dark so the 4 switching conduits visibly darken
        self.play(FadeIn(p["after_s"]), FadeOut(after_pre), FadeIn(p["a_cnt"]), run_time=0.95)

        self.at("how many embolisms")
        q = question_card("How many embolisms did the cut create?", y=-2.85, color=GOLD, size=30, max_w=10.0)
        self.play(FadeIn(q, shift=UP * 0.12), run_time=0.6)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "How many embolisms did the cut create?"
    CARD = {"y": -2.85, "color": GOLD, "size": 30, "max_w": 10.0}
    RING_AT = (5.65, -2.55, 0)
    SECONDS = 4.5

    def backdrop(self):
        p = _s07_ct_world(after=True)
        dim_stem = VGroup(p["stem"], p["scan_plane"], p["scan_lbl"], p["water_bar"], p["cut_line"]).set_opacity(0.45)
        return Group(dim_stem, p["before"], p["b_head"], p["b_cnt"], p["after_s"], p["a_head"], p["a_cnt"],
                     scope_tag("schematic"))


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        p = _s07_ct_world(after=True)
        self.add(badge, tag, p["stem"], p["scan_plane"], p["scan_lbl"], p["water_bar"], p["cut_line"],
                 p["before"], p["b_head"], p["b_cnt"], p["after_s"], p["a_head"], p["a_cnt"])

        self.at("four")
        ans_4 = M("4", size=54, color=TEXT).move_to([0.90, -2.78, 0])
        self.play(FadeIn(ans_4, scale=0.8), run_time=0.45)

        self.at("6 minus 2")
        eq_6 = M("6", size=48, color=TEXT).move_to([-1.05, -2.78, 0])
        eq_m2 = M("− 2", size=48, color=TEXT).move_to([0.25, -2.78, 0])
        eq_eq4 = M("= 4", size=48, color=CUT).move_to([1.85, -2.78, 0])

        # Soft highlight rings all 6 near-black conduits in 'After cut'
        rings_6 = make_ct_conduit_rings(AFTER_CUT_DARK, p["a_center"], p["s_rad"],
                                        color=TEXT, width=3.4, scale=1.38)
        self.play(FadeOut(ans_4), FadeIn(eq_6), Create(rings_6), run_time=0.55)

        # Light-gray dashed rings highlight the 2 pre-existing dark conduits in BOTH slices
        rings_old_b = make_ct_conduit_rings(OLD_DARK, p["b_center"], p["s_rad"],
                                            color="#DCE2E8", width=4.0, dashed=True, scale=1.45)
        rings_old_a = make_ct_conduit_rings(OLD_DARK, p["a_center"], p["s_rad"],
                                            color="#DCE2E8", width=4.0, dashed=True, scale=1.45)
        self.play(FadeIn(eq_m2), Create(rings_old_b), Create(rings_old_a), run_time=0.7)

        # CORAL RED rings snap onto the 4 newly dark conduits
        rings_new = make_ct_conduit_rings(CUT_NEW, p["a_center"], p["s_rad"],
                                          color=CUT, width=4.6, scale=1.45)
        self.play(FadeOut(rings_6), FadeIn(eq_eq4), Create(rings_new), run_time=0.7)

        self.at("emptied by the cut")
        lbl_cut = T("made by cut", size=26, color=CUT, weight=BOLD).move_to([3.95, -2.78, 0])
        self.play(FadeIn(lbl_cut), rings_new.animate.scale(1.06), rate_func=there_and_back, run_time=0.8)
        self.add(lbl_cut)

        self.at("already empty")
        lbl_old = T("already there", size=26, color="#DCE2E8", weight=BOLD).move_to([-3.25, -2.78, 0])
        self.play(FadeIn(lbl_old), rings_old_b.animate.scale(1.06), rings_old_a.animate.scale(1.06),
                  rate_func=there_and_back, run_time=0.8)
        self.add(lbl_old)
        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Beat 1: simple vertical schematic conduit filled with light-gray water submerged at base in teal bar
        tube_box = Rectangle(width=1.18, height=3.85, stroke_color="#9BA4AE", stroke_width=4.0,
                             fill_color="#DCE2E8", fill_opacity=0.85).move_to([-0.25, -0.10, 0])
        ten_up = VGroup(
            Arrow([-0.25, 0.25, 0], [-0.25, 1.55, 0], color=TEXT, stroke_width=4.8, buff=0),
            Arrow([-0.68, -0.45, 0], [-0.68, 0.65, 0], color=TEXT, stroke_width=3.8, buff=0),
        )
        ten_lbl = T("tension", size=28, color=TEXT, weight=BOLD).next_to(tube_box, RIGHT, buff=0.36).shift(UP * 0.65)
        self.add(tube_box)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("evaporation pulls")
        self.play(GrowArrow(ten_up[0]), GrowArrow(ten_up[1]), FadeIn(ten_lbl), run_time=0.85)

        self.at("underwater cuts")
        wbar = Rectangle(width=3.15, height=0.95, stroke_color=WATER, stroke_width=2.4,
                         fill_color=WATER, fill_opacity=0.28).move_to([-0.25, -1.62, 0])
        cut_ln = Line([-1.72, -1.58, 0], [1.22, -1.58, 0], color=CUT, stroke_width=5.5)
        cut_ln.layout_ok = True
        bubble = Ellipse(width=0.92, height=1.05, fill_color="#0B0E12", fill_opacity=1.0,
                         stroke_color="#384049", stroke_width=3.5).move_to([-0.25, 0.12, 0])
        self.play(FadeIn(wbar), Create(cut_ln), FadeIn(bubble, scale=0.3), run_time=0.95)

        # Beat 2: clear Beat 1 cleanly to two side-by-side realistic grayscale CT slices
        self.at("cut two")
        p1_grp = VGroup(tube_box, ten_up, ten_lbl, wbar, cut_ln, bubble)

        low_c = np.array([-1.65, 0.56, 0.0])
        high_c = np.array([2.65, 0.56, 0.0])
        s_rad = 1.00

        # Clean bracket above the pair reading 'matched handling & timing'
        br_l = Line([-1.65, 2.58, 0], [-1.65, 2.74, 0], color=TEXT, stroke_width=2.4)
        br_m = Line([-1.65, 2.74, 0], [2.65, 2.74, 0], color=TEXT, stroke_width=2.4)
        br_r = Line([2.65, 2.58, 0], [2.65, 2.74, 0], color=TEXT, stroke_width=2.4)
        bracket = VGroup(br_l, br_m, br_r)
        br_lbl = T("matched handling & timing", size=24, color=TEXT, weight=BOLD).move_to([0.50, 3.06, 0])

        low_border = RoundedRectangle(corner_radius=0.14, width=2.70, height=2.70,
                                      stroke_color=TEXT, stroke_width=2.6, fill_opacity=0).move_to(low_c)
        low_head = T("Low tension cut", size=24, color=TEXT, weight=BOLD).next_to(low_border, UP, buff=0.12)
        low_base = make_ct_slice_mobj(radius=s_rad, dark_set=OLD_DARK, center=low_c, seed=7)
        low_old_r = make_ct_conduit_rings(OLD_DARK, low_c, s_rad, color="#DCE2E8", width=3.0, dashed=True, scale=1.42)
        low_cnt = M("2 dark / 10", size=24, color=TEXT).next_to(low_border, DOWN, buff=0.12)

        high_border = RoundedRectangle(corner_radius=0.14, width=2.70, height=2.70,
                                       stroke_color=TEXT, stroke_width=2.6, fill_opacity=0).move_to(high_c)
        high_head = T("High tension cut", size=24, color=TEXT, weight=BOLD).next_to(high_border, UP, buff=0.12)
        high_base = make_ct_slice_mobj(radius=s_rad, dark_set=OLD_DARK, center=high_c, seed=7)
        high_old_r = make_ct_conduit_rings(OLD_DARK, high_c, s_rad, color="#DCE2E8", width=3.0, dashed=True, scale=1.42)
        high_cnt = M("2 dark / 10", size=24, color=TEXT).next_to(high_border, DOWN, buff=0.12)

        self.play(
            FadeOut(p1_grp),
            Create(bracket), FadeIn(br_lbl),
            FadeIn(low_border), FadeIn(low_head), FadeIn(low_base), Create(low_old_r), FadeIn(low_cnt),
            FadeIn(high_border), FadeIn(high_head), FadeIn(high_base), Create(high_old_r), FadeIn(high_cnt),
            run_time=0.85,
        )

        # 'Suppose low ends at 3 dark'
        self.at("suppose low ends")
        low_end = make_ct_slice_mobj(radius=s_rad, dark_set=OLD_DARK | LOW_T_NEW, center=low_c, seed=7)
        low_new_r = make_ct_conduit_rings(LOW_T_NEW, low_c, s_rad, color=CUT, width=3.8, scale=1.42)
        low_cnt3 = M("3 dark / 10", size=24, color=TEXT).next_to(low_border, DOWN, buff=0.12)
        self.play(
            FadeIn(low_end), FadeOut(low_base),
            Create(low_new_r),
            swap(low_cnt, low_cnt3, run_time=0.45),
            run_time=0.65,
        )
        self.bring_to_front(low_old_r, low_new_r)

        # 'and high ends at 7'
        self.at("and high ends")
        high_end = make_ct_slice_mobj(radius=s_rad, dark_set=OLD_DARK | HIGH_T_NEW, center=high_c, seed=7)
        high_new_r = make_ct_conduit_rings(HIGH_T_NEW, high_c, s_rad, color=CUT, width=3.8, scale=1.42)
        high_cnt7 = M("7 dark / 10", size=24, color=TEXT).next_to(high_border, DOWN, buff=0.12)
        self.play(
            FadeIn(high_end), FadeOut(high_base),
            Create(high_new_r),
            swap(high_cnt, high_cnt7, run_time=0.45),
            run_time=0.65,
        )
        self.bring_to_front(high_old_r, high_new_r)

        # 'Then tension is the likely cause.' — hold real slices cleanly
        self.at("then tension")
        self.wait(0.8)

        # Beat 3: 'If both had ended at 7, this test would not blame tension.'
        # NEVER recolour or overwrite the real slices above! Add a separate dimmed 'if instead' pair below.
        self.at("if both had")
        if_lbl = T("if instead", size=24, color=TEXT, weight=BOLD).move_to([-2.75, -2.35, 0])
        if_r = 0.58
        if_c1 = np.array([-0.75, -2.35, 0.0])
        if_c2 = np.array([1.75, -2.35, 0.0])
        if_s1 = make_ct_slice_mobj(radius=if_r, dark_set=OLD_DARK | HIGH_T_NEW, center=if_c1, seed=7, dim=0.58)
        if_s2 = make_ct_slice_mobj(radius=if_r, dark_set=OLD_DARK | HIGH_T_NEW, center=if_c2, seed=7, dim=0.58)
        if_b1 = RoundedRectangle(corner_radius=0.10, width=1.60, height=1.60,
                                 stroke_color="#6E7781", stroke_width=2.0, fill_opacity=0).move_to(if_c1)
        if_b2 = RoundedRectangle(corner_radius=0.10, width=1.60, height=1.60,
                                 stroke_color="#6E7781", stroke_width=2.0, fill_opacity=0).move_to(if_c2)
        if_t1 = M("7 dark / 10", size=22, color="#9BA4AE").next_to(if_b1, DOWN, buff=0.08)
        if_t2 = M("7 dark / 10", size=22, color="#9BA4AE").next_to(if_b2, DOWN, buff=0.08)
        self.play(
            FadeIn(if_lbl),
            FadeIn(if_s1), FadeIn(if_b1), FadeIn(if_t1),
            FadeIn(if_s2), FadeIn(if_b2), FadeIn(if_t2),
            run_time=0.85,
        )
        self.finish()


class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # ONE calm, large centered longitudinal grayscale CT-style tube view (~55% of frame height)
        tube_c = np.array([0.0, -0.15, 0.0])
        tube_w, tube_h = 2.65, 4.10
        tube_img = make_ct_longitudinal_mobj(width=tube_w, height=tube_h, bubble=False, seed=29).move_to(tube_c)
        tube_b = RoundedRectangle(corner_radius=0.10, width=tube_w + 0.08, height=tube_h + 0.08,
                                  stroke_color=TEXT, stroke_width=2.4, fill_opacity=0).move_to(tube_c)
        self.play(FadeIn(tube_img), FadeIn(tube_b), run_time=0.75)

        # On 'structure': crisp thin WHITE callout brackets hug open tube walls + bright lumen, check + label
        self.at("structure")
        br_left = VGroup(
            Line([-1.65, 1.35, 0], [-1.42, 1.35, 0], color=TEXT, stroke_width=2.8),
            Line([-1.65, -1.65, 0], [-1.42, -1.65, 0], color=TEXT, stroke_width=2.8),
            Line([-1.65, -1.65, 0], [-1.65, 1.35, 0], color=TEXT, stroke_width=2.8),
        )
        st_lbl = T("✓  structure: shown", size=28, color=TEXT, weight=BOLD).move_to([-3.95, -0.15, 0])
        self.play(Create(br_left), FadeIn(st_lbl, shift=RIGHT * 0.10), run_time=0.45)

        # On 'not flow': muted dotted WHITE upward arrow glides faintly inside conduit + large '?' badge
        self.at("not flow")
        flow_arrow = DashedLine([0.0, -1.35, 0], [0.0, 1.10, 0], color=TEXT, stroke_width=4.0,
                                dash_length=0.18).set_opacity(0.45)
        flow_arrow.layout_ok = True
        flow_tip = Triangle(fill_color=TEXT, fill_opacity=0.45, stroke_width=0).scale(0.18).move_to([0.0, 1.22, 0])
        flow_tip.layout_ok = True
        q_badge = chip("?", color=TEXT, size=44, pad=0.22, fill_opacity=0.18).move_to([2.45, 0.35, 0])
        fl_lbl = T("flow: not shown", size=28, color=TEXT, weight=BOLD).move_to([3.85, -0.45, 0])
        self.play(
            Create(flow_arrow), FadeIn(flow_tip),
            FadeIn(q_badge, scale=0.75), FadeIn(fl_lbl, shift=LEFT * 0.10),
            run_time=0.55,
        )
        self.play(
            flow_arrow.animate.shift(UP * 0.22),
            flow_tip.animate.shift(UP * 0.22),
            rate_func=there_and_back, run_time=0.75,
        )
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        tag = scope_tag("schematic")
        badge = level_badge(3)
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.65, y_bottom=-2.45, spacing=1.22,
                        text_w=5.8, hex_h=0.65, level_size=24, title_size=24, note_size=22)
        stack3d = make_3d_stem_stack(n_slices=6, radius=1.18, dy=0.44, y_shift=-0.1).move_to([3.85, -0.1, 0])
        rot_t = ValueTracker(0.0)
        ring_ind = always_redraw(lambda: Dot(
            np.array([3.85 + 1.18 * np.cos(rot_t.get_value()),
                      -0.1 + 1.18 * 0.28 * np.sin(rot_t.get_value()), 0.0]),
            radius=0.09, color=XRAY,
        ))
        self.add(tag, badge, stack3d, ring_ind)
        self.play(FadeOut(badge, shift=DOWN * 0.12, scale=0.95), run_time=0.25)
        self.play(FadeIn(lad, shift=RIGHT * 0.10), run_time=0.40)

        self.at("x")
        self.play(FadeIn(lad.fill(0, "Map hidden insides from shadows")),
                  rot_t.animate.set_value(0.8), run_time=0.55)

        self.at("microtomography")
        self.play(FadeIn(lad.fill(1, "Angled shadows rebuild 3D slices")),
                  rot_t.animate.set_value(2.0), run_time=0.65)

        self.at("angled")
        self.play(FadeIn(lad.fill(2, "Compare intact scans before cutting")),
                  rot_t.animate.set_value(3.4), run_time=0.65)

        self.at("into")
        self.play(FadeIn(lad.fill(3, "Controls catch artifacts; know limits")),
                  rot_t.animate.set_value(TAU), run_time=1.2)
        self.finish()


class S14End(EndCard):
    LINE = "X-ray microtomography turns angled shadows into\n3D maps without cutting a specimen open."
