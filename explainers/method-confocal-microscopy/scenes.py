# =============================================================================
# PLAN — "Confocal Microscopy, From Sharp Slices to Controls"
#
# COLOUR MAP (one colour per concept for the entire film):
#   C_LASER  = #4A90FF  (cobalt blue)   -> laser excitation light only
#   C_CELL   = #28C7A8  (teal)          -> the cell's label, outline, and glow
#   C_SPECK  = #FF7A59  (coral)         -> the specks' label, glow, and blocks
#   C_ACID   = #B47CFF  (purple)        -> outlines of digestive compartments
#   C_TISSUE = #8B93A1  (neutral grey)  -> tissue block and apparatus
#   C_GOLD   = #D4A843  (gold)          -> attention/selection outlines, depth
#                                          line, level badge, answer highlight
#   C_WARN   = #FF5C5C  (red)           -> warning tag / crossed-out knife
#   C_OK     = #83C167  (green)         -> check mark on dark unstained control
#
# SHARED WORLD:
#   A thick translucent GREY tissue block (schematic cross-section) holding a
#   branched TEAL cell at middle depth and CORAL specks scattered above, inside,
#   and below it. Optical scenes sit this block beneath a thin-lens + pinhole
#   barrier + detector built from the thin-lens equation (1/f = 1/so + 1/si).
#
# PER-SCENE MOTION (what changes on screen and what drives it):
#   s00_hook         : Ordinary lens lowers over tissue; out-of-focus TEAL/CORAL
#                      glow swells across the cell; '?' pops beside block.
#   s01_title        : Standard TitleCard (Methods Library).
#   s02_g7_sheets    : Block slides left as clear sheets build; top-down inset
#                      flattens them; GOLD rim steps sheet-by-sheet highlighting
#                      one crisp layer at a time; 3D stack assembles beside it.
#   s03_hs_laser     : Hex hops to High school; test BLUE patch lights one tag;
#                      computed hourglass BLUE cone sweeps focal depth while tags
#                      inside the cone glow inversely with distance from focus.
#   s04_hs_pinhole   : Thin-lens ray bundles propagate from focused speck (hits
#                      pinhole waist, passes to detector) vs. above/below specks
#                      (converge before/after barrier, mostly blocked).
#   s04b_hs_section  : Focal spot scans across layer filling pixel-by-pixel
#                      optical section; knife icon crossed out; GOLD depth line
#                      steps down through 4 depths stacking 4 finite slices.
#   s05_hs_uses      : Slice stack feeds 3 schematic clause icons one by one:
#                      nerve branch, layered leaf, cell with glowing dots.
#   s06_col_stack    : Hex hops to College; zoom on TEAL cell; flat top-down
#                      projection overlaps outer speck; GOLD depth bar sweeps
#                      showing brightness peak per speck; 3D outline excludes
#                      outer speck ('not counted') & highlights inner volume.
#   s07_col_predict  : Two volume-scaled TEAL cells (B = 2^(1/3) linear scale of
#                      A) with 4 and 6 equal CORAL blocks populate with volume
#                      labels and the predict question card.
#   s08_pause        : PredictPause holds both cells, labels, question, and ring.
#   s09_col_ratio    : GOLD highlights Cell A; formula writes; '4 ÷ 100 = 4%' and
#                      '6 ÷ 200 = 3%' build token by token; '4%' gets GOLD box.
#   s10_grad_controls: Hex hops to Graduate; unstained GRAY tissue shows nearly
#                      dark (check) then uneven tissue autofluorescence grows
#                      ('background signal', warning tag).
#   s10b_grad_acid   : Acid-sensitive dashed CORAL specks appear; speck inside
#                      PURPLE acidic compartment brightens; dark inner speck
#                      gets GOLD ring ('uptake uncertain').
#   s11_grad_limits  : Fixed-tissue snapshot freezes with '?' beside inner speck;
#                      zoom to cell edge shows finite GOLD depth band over soft
#                      TEAL boundary with overlapping CORAL speck ('inside uncertain').
#   s12_grad_enabled : Three schematic clause icons pop in: neuron branch with
#                      two stimulation sites, cell with cargo, vessel junctions.
#   s13_close        : Corner badge expands to full HopLadder (here=3) while s04
#                      pinhole optics animate live at right; 4 rungs fill on cues.
#   s14_end          : Standard EndCard with exact take-home line.
# =============================================================================

import numpy as np
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Palette
C_LASER = "#4A90FF"
C_CELL = "#28C7A8"
C_SPECK = "#FF7A59"
C_ACID = "#B47CFF"
C_TISSUE = GREY
C_GOLD = GOLD
C_WARN = "#FF5C5C"
C_OK = GREEN

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Level badge
def level_badge(level_index=0):
    """Mini HopLadder in the top-left safe box (x -6.3..-3.6, y 1.7..3.5).

    Same size, rails, rungs, Hex, and label position in every scene that shows it.
    Returns a VGroup with attributes:
      .rung_y(i), .stand(i), .hex, .gold, .label, .level_index
    """
    x_lad = -6.00
    half = 0.21
    y0 = 2.02
    dy = 0.36
    rung_y = lambda i: y0 + i * dy

    rails = VGroup(*[
        Line([x_lad + s * half, y0 - 0.14, 0], [x_lad + s * half, rung_y(3) + 0.34, 0],
             color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x_lad - half, rung_y(i), 0], [x_lad + half, rung_y(i), 0],
             color=TEXT, stroke_width=4.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line([x_lad - half * 0.85, rung_y(level_index), 0],
                [x_lad + half * 0.85, rung_y(level_index), 0],
                color=C_GOLD, stroke_width=4.8)
    gold.layout_ok = True

    hexm = hex_mascot(0.32)
    hexm.layout_ok = True

    def stand(i):
        return np.array([x_lad, rung_y(i) + hexm.height / 2 + 0.03, 0.0])

    hexm.move_to(stand(level_index))

    label = T(LEVEL_NAMES[level_index], size=32, color=C_GOLD, weight=BOLD)
    # Fit inside x <= -3.6 if wide (e.g. "High school")
    if label.width > 1.95:
        label.scale(1.95 / label.width)
    label.move_to([-5.60, 2.58, 0], aligned_edge=LEFT)
    label.layout_ok = True

    g = VGroup(rails, rungs, gold, hexm, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hexm
    g.label = label
    g.rung_y = rung_y
    g.stand = stand
    g.level_index = level_index
    return g


def badge_hop(scene, badge, new_level, run_time=0.6):
    """Hex hops up one rung in a short arc, gold moves up, level name swaps."""
    up = new_level > badge.level_index
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_level], size=32, color=C_GOLD, weight=BOLD)
    if new_label.width > 1.95:
        new_label.scale(1.95 / new_label.width)
    new_label.move_to([-5.60, 2.58, 0], aligned_edge=LEFT)
    new_label.layout_ok = True

    scene.play(
        badge.hex.animate(path_arc=(-0.9 if up else 0.9)).move_to(badge.stand(new_level)),
        badge.gold.animate.move_to([badge.gold.get_center()[0], badge.rung_y(new_level), 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)
    badge.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = new_level


# ------------------------------------------------------------------ Shared builders
def set_cell_opacity(cell, op):
    """Set cell opacity without accidentally filling open curved branch VMobjects."""
    cell.soma.set_stroke(opacity=op).set_fill(opacity=0.20 * op)
    for b in cell.branches:
        b.set_stroke(opacity=op).set_fill(opacity=0.0)
    return cell


def branched_cell(center=ORIGIN, scale=1.0, stroke_width=4.5, fill_opacity=0.22, color=C_CELL):
    """Schematic branched cell centered at `center` (not a molecular structure)."""
    c = np.array(center, dtype=float)
    soma = Ellipse(width=1.45 * scale, height=0.82 * scale,
                   stroke_color=color, stroke_width=stroke_width,
                   fill_color=color, fill_opacity=fill_opacity).move_to(c)
    # Four organic curved branches extending outward
    specs = [
        ([0.55, 0.22], [1.15, 0.50], [1.58, 0.34]),
        ([0.62, -0.14], [1.20, -0.35], [1.62, -0.58]),
        ([-0.55, 0.20], [-1.12, 0.48], [-1.52, 0.70]),
        ([-0.60, -0.16], [-1.18, -0.45], [-1.62, -0.30]),
    ]
    branches = VGroup()
    for p0, p1, p2 in specs:
        pts = [c + np.array([p[0], p[1], 0.0]) * scale for p in (p0, p1, p2)]
        b = VMobject(stroke_color=color, stroke_width=stroke_width * 0.85, fill_opacity=0)
        b.set_points_smoothly(pts)
        branches.add(b)
    # Small side twig on top-right branch
    twig = VMobject(stroke_color=color, stroke_width=stroke_width * 0.65, fill_opacity=0)
    twig.set_points_smoothly([
        c + np.array([1.08, 0.45, 0.0]) * scale,
        c + np.array([1.22, 0.74, 0.0]) * scale,
        c + np.array([1.40, 0.88, 0.0]) * scale,
    ])
    branches.add(twig)
    g = VGroup(soma, branches)
    g.soma = soma
    g.branches = branches
    return g


def make_specks(center, width, height, seed=7):
    """Fixed-seed CORAL specks scattered above, inside, and below the middle cell."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    # Deterministic relative layout covering above, inside, and below
    rel = [
        (-0.34, 0.34), (0.04, 0.36), (0.33, 0.30),     # above
        (-0.18, 0.02), (0.14, -0.02), (0.36, 0.08),    # middle / inside
        (-0.30, -0.32), (0.02, -0.35), (0.28, -0.28),  # below
    ]
    dots = VGroup()
    for rx, ry in rel:
        jitter_x = rng.uniform(-0.02, 0.02)
        jitter_y = rng.uniform(-0.02, 0.02)
        pos = c + np.array([(rx + jitter_x) * width, (ry + jitter_y) * height, 0.0])
        d = Dot(pos, radius=0.105, color=C_SPECK, stroke_width=0)
        dots.add(d)
    return dots


def tissue_block(center=(0, -0.35, 0), width=6.6, height=4.1, cell_scale=1.05, seed=7):
    """The carried-over schematic thick GREY tissue block with TEAL cell + CORAL specks."""
    c = np.array(center, dtype=float)
    box = RoundedRectangle(
        corner_radius=0.18, width=width, height=height,
        stroke_color=C_TISSUE, stroke_width=3.2,
        fill_color=C_TISSUE, fill_opacity=0.14,
    ).move_to(c)
    cell = branched_cell(c, scale=cell_scale, stroke_width=4.5, fill_opacity=0.20)
    specks = make_specks(c, width * 0.88, height * 0.84, seed=seed)
    # Soft faint tissue texture lines (horizontal depth hints, static)
    g = VGroup(box, cell, specks)
    g.box = box
    g.cell = cell
    g.specks = specks
    return g


def lens_icon(center, width=2.2, height=0.38, color=C_TISSUE):
    """Simple biconvex schematic lens icon."""
    c = np.array(center, dtype=float)
    top_arc = ArcBetweenPoints(c + LEFT * width / 2, c + RIGHT * width / 2, angle=-0.38)
    bot_arc = ArcBetweenPoints(c + LEFT * width / 2, c + RIGHT * width / 2, angle=0.38)
    pts = list(top_arc.points) + list(reversed(bot_arc.points))
    lens = Polygon(*[np.array([p[0], p[1], 0.0]) for p in pts[::4]],
                   stroke_color=color, stroke_width=3.0,
                   fill_color=color, fill_opacity=0.22)
    lens.move_to(c)
    return lens


def pinhole_apparatus(center_x=0.0, y_tissue=-1.85, tissue_w=5.8, tissue_h=2.15,
                      y_lens=-0.05, y_barrier=1.65, y_det=2.65, gap=0.32):
    """Grouped schematic confocal optical column: tissue, lens, barrier+pinhole, detector.

    Thin-lens geometry: f = (y_lens - y_tissue) * (y_barrier - y_lens) / (y_barrier - y_tissue)
    so an in-focus speck at y_tissue images EXACTLY onto y_barrier (the pinhole).
    """
    box = RoundedRectangle(
        corner_radius=0.14, width=tissue_w, height=tissue_h,
        stroke_color=C_TISSUE, stroke_width=2.8,
        fill_color=C_TISSUE, fill_opacity=0.13,
    ).move_to([center_x, y_tissue, 0])

    lens = lens_icon([center_x, y_lens, 0], width=2.7, height=0.36, color=C_TISSUE)
    bar_w = 1.9
    left_bar = Line([center_x - bar_w, y_barrier, 0], [center_x - gap / 2, y_barrier, 0],
                    color=C_TISSUE, stroke_width=10)
    right_bar = Line([center_x + gap / 2, y_barrier, 0], [center_x + bar_w, y_barrier, 0],
                     color=C_TISSUE, stroke_width=10)
    barrier = VGroup(left_bar, right_bar)

    det_box = RoundedRectangle(
        corner_radius=0.1, width=1.6, height=0.62,
        stroke_color=C_TISSUE, stroke_width=3.0,
        fill_color=C_TISSUE, fill_opacity=0.18,
    ).move_to([center_x, y_det, 0])
    det_lbl = T("detector", size=24, color=TEXT).move_to(det_box)
    detector = VGroup(det_box, det_lbl)

    so = y_lens - y_tissue
    si = y_barrier - y_lens
    f = (so * si) / (so + si)

    g = VGroup(box, lens, barrier, detector)
    g.box = box
    g.lens = lens
    g.barrier = barrier
    g.detector = detector
    g.det_box = det_box
    g.x = center_x
    g.y_tissue = y_tissue
    g.y_lens = y_lens
    g.y_barrier = y_barrier
    g.y_det = y_det
    g.gap = gap
    g.f = f
    return g


def thin_lens_rays(app, y_source, x_source=None, n_rays=5, lens_half=1.05,
                   color=C_SPECK, width=3.0, opacity=0.9):
    """Compute rays from (x_source, y_source) through app's thin lens to barrier/detector.

    Returns (rays_group, transmitted_fraction) computed geometrically from pinhole gap.
    """
    cx = app.x if x_source is None else x_source
    so = app.y_lens - y_source
    if so <= app.f + 0.05:
        si = 100.0
    else:
        si = 1.0 / (1.0 / app.f - 1.0 / so)
    y_img = app.y_lens + si
    # Image x from magnification m = -si / so
    dx = cx - app.x
    x_img = app.x - (si / so) * dx

    rays = VGroup()
    passed = 0
    for u in np.linspace(-1.0, 1.0, n_rays):
        xl = app.x + u * lens_half
        p0 = np.array([cx, y_source, 0.0])
        p1 = np.array([xl, app.y_lens, 0.0])
        # Parametric line from p1 through (x_img, y_img) to y_barrier
        t_bar = (app.y_barrier - app.y_lens) / (y_img - app.y_lens)
        x_bar = xl + t_bar * (x_img - xl)
        p2 = np.array([x_bar, app.y_barrier, 0.0])

        is_in = abs(x_bar - app.x) <= app.gap / 2 + 0.015
        if is_in:
            passed += 1
            t_det = (app.y_det - 0.31 - app.y_lens) / (y_img - app.y_lens)
            x_det = xl + t_det * (x_img - xl)
            p3 = np.array([x_det, app.y_det - 0.31, 0.0])
            ray = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
            ray.set_points_as_corners([p0, p1, p2, p3])
        else:
            ray = VMobject(stroke_color=color, stroke_width=width * 0.85,
                           stroke_opacity=opacity * 0.85, fill_opacity=0)
            ray.set_points_as_corners([p0, p1, p2])
        rays.add(ray)
    return rays, passed / n_rays


def flat_sheet(center, w=2.9, h=1.05, skew=0.55, stroke_color=C_TISSUE,
               stroke_width=2.2, fill_opacity=0.09, fill_color=TEXT):
    """Parallelogram representing a clear plastic sheet in perspective."""
    c = np.array(center, dtype=float)
    pts = [
        c + np.array([-w / 2 - skew / 2, -h / 2, 0]),
        c + np.array([w / 2 - skew / 2, -h / 2, 0]),
        c + np.array([w / 2 + skew / 2, h / 2, 0]),
        c + np.array([-w / 2 + skew / 2, h / 2, 0]),
    ]
    return Polygon(*pts, stroke_color=stroke_color, stroke_width=stroke_width,
                   fill_color=fill_color, fill_opacity=fill_opacity)


def simple_volume_cell(center, scale=1.0, n_blocks=4, seed=11, color=C_CELL, speck_color=C_SPECK):
    """Rebuilt 3D-look cell model with equal-sized CORAL volume blocks inside."""
    c = np.array(center, dtype=float)
    # 3D-feeling layered rounded blob (outer shell + inner depth oval)
    outer = Ellipse(width=2.15 * scale, height=1.65 * scale,
                    stroke_color=color, stroke_width=4.0,
                    fill_color=color, fill_opacity=0.18).move_to(c)
    inner = Ellipse(width=1.65 * scale, height=1.18 * scale,
                    stroke_color=color, stroke_width=1.8, stroke_opacity=0.45,
                    fill_color=color, fill_opacity=0.10).move_to(c + np.array([0.08 * scale, 0.08 * scale, 0]))
    lobe = Ellipse(width=1.0 * scale, height=0.82 * scale,
                   stroke_color=color, stroke_width=3.2,
                   fill_color=color, fill_opacity=0.15).move_to(c + np.array([0.62 * scale, 0.42 * scale, 0]))
    # Equal-sized CORAL blocks (same world size regardless of cell scale!)
    rng = np.random.default_rng(seed)
    offsets = [
        (-0.42, 0.16), (0.04, 0.24), (0.38, -0.10), (-0.18, -0.26),
        (0.08, -0.02), (-0.48, -0.14), (0.48, 0.28),
    ]
    blocks = VGroup()
    for i in range(n_blocks):
        ox, oy = offsets[i]
        jitter = np.array([rng.uniform(-0.02, 0.02), rng.uniform(-0.02, 0.02), 0.0])
        b = RoundedRectangle(
            corner_radius=0.05, width=0.28, height=0.28,
            stroke_color=speck_color, stroke_width=2.0,
            fill_color=speck_color, fill_opacity=0.88,
        ).move_to(c + np.array([ox, oy, 0.0]) * scale + jitter)
        blocks.add(b)
    g = VGroup(outer, lobe, inner, blocks)
    g.outer = outer
    g.lobe = lobe
    g.blocks = blocks
    return g


# ------------------------------------------------------------------ Realistic confocal micrograph helpers
def _hex_rgb(hx):
    hx = hx.lstrip("#")
    return np.array([int(hx[i:i + 2], 16) for i in (0, 2, 4)], dtype=float)


def _seg_dist(xx, yy, p0, p1):
    """Exact Euclidean distance from grid (xx, yy) to segment p0 -> p1."""
    vx, vy = p1[0] - p0[0], p1[1] - p0[1]
    wx, wy = xx - p0[0], yy - p0[1]
    denom = vx * vx + vy * vy + 1e-12
    t = np.clip((wx * vx + wy * vy) / denom, 0.0, 1.0)
    px = p0[0] + t * vx
    py = p0[1] + t * vy
    return np.sqrt((xx - px) ** 2 + (yy - py) ** 2)


def _organic_texture(xx, yy, rng, n_blobs=16, scale=0.35):
    """Smooth uneven intracellular fluorescence texture in [0.45, 1.0]."""
    tex = np.zeros_like(xx, dtype=float)
    for _ in range(n_blobs):
        cx = rng.uniform(-0.85, 0.85)
        cy = rng.uniform(-0.85, 0.85)
        sx = rng.uniform(0.18, 0.48) * scale / 0.35
        sy = rng.uniform(0.18, 0.48) * scale / 0.35
        amp = rng.uniform(0.35, 1.0)
        tex += amp * np.exp(-(((xx - cx) / sx) ** 2 + ((yy - cy) / sy) ** 2))
    mx = max(float(tex.max()), 1e-6)
    return 0.42 + 0.58 * (tex / mx)


def _make_confocal_image(teal, coral=None, autofluo=None, res=160, width=2.8, height=None,
                         center=(0, 0, 0), bg_rgb=(6, 10, 16), noise_std=0.032, seed=42):
    """Blend teal, coral, optional hazy autofluorescence, and detector shot noise into an ImageMobject."""
    if height is None:
        height = width
    rng = np.random.default_rng(seed)
    h, w = teal.shape
    c_bg = np.array(bg_rgb, dtype=float)
    c_teal = _hex_rgb(C_CELL)
    c_coral = _hex_rgb(C_SPECK)
    c_auto = np.array([196.0, 212.0, 198.0])

    # Shot-like detector noise (slightly brighter where signal is present)
    base_sig = np.clip(teal, 0.0, 1.0)
    if coral is not None:
        base_sig = np.clip(base_sig + coral, 0.0, 1.0)
    if autofluo is not None:
        base_sig = np.clip(base_sig + 0.5 * autofluo, 0.0, 1.0)
    noise = rng.normal(0.0, noise_std, size=(h, w)) + rng.normal(0.0, noise_std * 0.65, size=(h, w)) * np.sqrt(base_sig)
    noise_floor = np.clip(noise, -0.02, 0.14)

    rgb = np.zeros((h, w, 3), dtype=float)
    rgb[..., 0] = c_bg[0] + noise_floor * 95.0
    rgb[..., 1] = c_bg[1] + noise_floor * 105.0
    rgb[..., 2] = c_bg[2] + noise_floor * 120.0

    rgb += teal[..., None] * c_teal[None, None, :]
    if coral is not None:
        # Composite coral over teal so protein clusters stay vivid coral (never wash out to white)
        wc = np.clip(coral, 0.0, 1.0)[..., None] * 0.94
        rgb = rgb * (1.0 - wc) + c_coral[None, None, :] * wc
    if autofluo is not None:
        rgb += autofluo[..., None] * c_auto[None, None, :]

    arr = np.zeros((h, w, 4), dtype=np.uint8)
    arr[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    arr[..., 3] = 255
    img = ImageMobject(arr)
    img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["linear"])
    img.set_width(width)
    img.stretch_to_fit_height(height)
    img.move_to(np.array(center, dtype=float))
    img.layout_ok = True
    return img


def _branched_cell_fields(res=180, blur=0.0, scale=1.0, seed=7):
    """Return (xx, yy, teal_field) for a realistic branched confocal cell in [-1, 1]^2."""
    rng = np.random.default_rng(seed)
    xs = np.linspace(-1.0, 1.0, res)[None, :]
    ys = np.linspace(1.0, -1.0, res)[:, None]
    xx = np.broadcast_to(xs, (res, res))
    yy = np.broadcast_to(ys, (res, res))

    # Soma + organic lobe
    d_soma = np.sqrt((xx / (0.36 * scale)) ** 2 + (yy / (0.24 * scale)) ** 2) - 1.0
    # Curved branches approximated by segment chains
    branch_chains = [
        [(0.22, 0.08), (0.50, 0.22), (0.76, 0.14)],
        [(0.24, -0.06), (0.52, -0.18), (0.78, -0.34)],
        [(-0.22, 0.08), (-0.48, 0.26), (-0.74, 0.40)],
        [(-0.24, -0.07), (-0.52, -0.22), (-0.80, -0.14)],
        [(0.46, 0.20), (0.58, 0.46), (0.68, 0.62)],
    ]
    d_br = np.full_like(xx, 10.0)
    for chain in branch_chains:
        for i in range(len(chain) - 1):
            p0 = (chain[i][0] * scale, chain[i][1] * scale)
            p1 = (chain[i + 1][0] * scale, chain[i + 1][1] * scale)
            d_br = np.minimum(d_br, _seg_dist(xx, yy, p0, p1))

    sigma_soma = 0.085 + blur * 0.42
    sigma_br = 0.055 * scale + blur * 0.28
    soma_mask = 1.0 / (1.0 + np.exp(d_soma / max(sigma_soma * 1.4, 0.04)))
    br_glow = np.exp(-(d_br / sigma_br) ** 2) * 0.92
    raw = np.maximum(soma_mask * 0.88, br_glow)
    # Faint edge brightening like a confocal optical slice through a labeled membrane
    if blur < 0.15:
        edge = np.exp(-((d_soma) / (0.14)) ** 2) * 0.28
        raw = np.clip(raw + edge, 0.0, 1.0)
    tex = _organic_texture(xx, yy, rng, n_blobs=18, scale=0.38)
    teal = np.clip(raw * tex, 0.0, 1.0)
    return xx, yy, teal


def _coral_spots_field(xx, yy, spots):
    """Sum Gaussian PSF coral spots: list of (cx, cy, sigma, amp)."""
    field = np.zeros_like(xx, dtype=float)
    for cx, cy, sig, amp in spots:
        field += amp * np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2) / (2.0 * sig * sig)))
    return np.clip(field, 0.0, 1.0)


def _cell_contour_points(scale=1.0, aspect_y=0.78, n_pts=96, seed=11):
    """Parametric organic closed cell contour in normalized [-1, 1] space."""
    ts = np.linspace(0, 2 * np.pi, n_pts, endpoint=False)
    phase = 0.4 if seed % 2 == 0 else -0.2
    rad = (0.48 * scale) * (
        1.0
        + 0.14 * np.cos(2 * ts + phase)
        + 0.09 * np.sin(3 * ts - 0.5)
        + 0.05 * np.cos(4 * ts + 0.8)
    )
    xs = rad * np.cos(ts)
    ys = rad * aspect_y * np.sin(ts)
    return xs, ys


def _point_in_contour(xx, yy, xs, ys):
    """Signed radial approximation using the same parametric contour formula."""
    return None  # kept minimal; contour builder uses polygon mask below


def _poly_mask(xx, yy, xs, ys):
    """Fast vectorized even-odd point-in-polygon mask on grid (xx, yy)."""
    n = len(xs)
    inside = np.zeros(xx.shape, dtype=bool)
    j = n - 1
    for i in range(n):
        yi, yj = ys[i], ys[j]
        xi, xj = xs[i], xs[j]
        cond = ((yi > yy) != (yj > yy)) & (xx < (xj - xi) * (yy - yi) / (yj - yi + 1e-12) + xi)
        inside ^= cond
        j = i
    return inside


def _norm_to_world(nx, ny, center, w, h):
    cx, cy = center[0], center[1]
    return np.array([cx + nx * (w / 2.0), cy + ny * (h / 2.0), 0.0])


def _make_cell_comparison_panel(center_x, xy_y=0.62, sq_size=2.35, xz_y=-1.04, xz_h=0.68,
                                cell_scale=1.0, n_clusters=4, seed=11, label_name="Cell A",
                                cell_vol=100, prot_vol=4):
    """Build identical real-looking confocal XY + aligned XZ strip panel for S07/S08/S09."""
    rng = np.random.default_rng(seed)
    res_xy = 148
    xs_g = np.linspace(-1.0, 1.0, res_xy)[None, :]
    ys_g = np.linspace(1.0, -1.0, res_xy)[:, None]
    xx = np.broadcast_to(xs_g, (res_xy, res_xy))
    yy = np.broadcast_to(ys_g, (res_xy, res_xy))

    cxs, cys = _cell_contour_points(scale=cell_scale, aspect_y=0.80, n_pts=72, seed=seed)
    mask = _poly_mask(xx, yy, cxs, cys).astype(float)
    # Approximate soft membrane edge glow
    dx = np.empty_like(xx)
    dmin = np.full_like(xx, 10.0)
    for k in range(0, len(cxs), 2):
        dmin = np.minimum(dmin, np.sqrt((xx - cxs[k]) ** 2 + (yy - cys[k]) ** 2))
    tex = _organic_texture(xx, yy, rng, n_blobs=16, scale=0.35)
    soft_in = mask * (0.48 + 0.36 * np.exp(-(dmin / 0.09) ** 2))
    soft_out = (1.0 - mask) * 0.42 * np.exp(-(dmin / 0.06) ** 2)
    teal_xy = np.clip((soft_in + soft_out) * tex, 0.0, 1.0)

    # Inside coral clusters (4 or 6 bright realistic clusters)
    if n_clusters == 4:
        in_spots = [(-0.20, 0.10, 0.062, 1.0), (0.14, 0.14, 0.056, 0.95),
                    (0.08, -0.14, 0.060, 0.98), (-0.12, -0.12, 0.052, 0.92)]
    else:
        in_spots = [(-0.26, 0.16, 0.060, 1.0), (0.04, 0.22, 0.055, 0.95),
                    (0.26, 0.06, 0.058, 0.96), (0.12, -0.18, 0.056, 0.98),
                    (-0.16, -0.18, 0.058, 0.92), (-0.02, 0.01, 0.050, 0.94)]
    # One dimmed excluded spot just outside the cell contour
    ex_spot = (0.58 * cell_scale, 0.46 * cell_scale, 0.055, 0.24)
    coral_xy = _coral_spots_field(xx, yy, in_spots + [ex_spot])
    img_xy = _make_confocal_image(teal_xy, coral_xy, width=sq_size, height=sq_size,
                                  center=(center_x, xy_y, 0), noise_std=0.036, seed=seed + 1)

    frame_xy = Rectangle(width=sq_size, height=sq_size,
                         stroke_color=C_TISSUE, stroke_width=2.6, fill_opacity=0.0).move_to([center_x, xy_y, 0])
    frame_xy.layout_ok = True
    # Crisp thin TEAL segmentation contour matching pixel mask exactly
    contour_xy = VMobject(stroke_color=C_CELL, stroke_width=2.4, stroke_opacity=0.95, fill_opacity=0.0)
    contour_xy.set_points_as_corners(
        [_norm_to_world(x, y, (center_x, xy_y, 0), sq_size, sq_size) for x, y in zip(cxs, cys)]
        + [_norm_to_world(cxs[0], cys[0], (center_x, xy_y, 0), sq_size, sq_size)]
    )
    contour_xy.layout_ok = True

    # Aligned horizontal side view (XZ) strip directly beneath
    res_x, res_z = 148, 48
    xs_z = np.linspace(-1.0, 1.0, res_x)[None, :]
    zs_z = np.linspace(1.0, -1.0, res_z)[:, None]
    xxz = np.broadcast_to(xs_z, (res_z, res_x))
    zzz = np.broadcast_to(zs_z, (res_z, res_x))
    rx_xz = 0.48 * cell_scale
    rz_xz = 0.46 * (0.95 if n_clusters == 4 else 1.12)
    d_xz = np.sqrt((xxz / rx_xz) ** 2 + (zzz / rz_xz) ** 2) - 1.0
    mask_xz = (d_xz <= 0.0).astype(float)
    tex_xz = _organic_texture(xxz, zzz, np.random.default_rng(seed + 5), n_blobs=10, scale=0.35)
    teal_xz = np.clip((mask_xz * 0.55 + np.exp(-(d_xz / 0.16) ** 2) * 0.45) * tex_xz, 0.0, 1.0)

    # Coral clusters positioned at the same x coordinates inside XZ, plus excluded spot above/outside
    xz_spots = []
    for i, (cx, _, _, amp) in enumerate(in_spots):
        cz = rng.uniform(-0.22, 0.22) * rz_xz * 1.4
        xz_spots.append((cx, cz, 0.068, amp * 0.95))
    xz_spots.append((ex_spot[0], 0.68, 0.068, 0.24))
    coral_xz = _coral_spots_field(xxz, zzz, xz_spots)
    img_xz = _make_confocal_image(teal_xz, coral_xz, width=sq_size, height=xz_h,
                                  center=(center_x, xz_y, 0), noise_std=0.036, seed=seed + 9)

    frame_xz = Rectangle(width=sq_size, height=xz_h,
                         stroke_color=C_TISSUE, stroke_width=2.2, fill_opacity=0.0).move_to([center_x, xz_y, 0])
    frame_xz.layout_ok = True
    contour_xz = Ellipse(width=sq_size * rx_xz, height=xz_h * rz_xz,
                         stroke_color=C_CELL, stroke_width=2.2, stroke_opacity=0.95,
                         fill_opacity=0.0).move_to([center_x, xz_y, 0])
    contour_xz.layout_ok = True

    xz_lbl = T("side view (XZ)", size=22, color=TEXT).move_to([center_x, xz_y - xz_h / 2 - 0.29, 0])

    name_lbl = T(label_name, size=26, color=C_CELL, weight=BOLD).next_to(frame_xy, UP, buff=0.22)
    stats_lbl = T(f"cell: {cell_vol} units   protein: {prot_vol} units", size=22, color=TEXT).move_to(
        [center_x, xz_y - xz_h / 2 - 0.68, 0]
    )
    panel = Group(img_xy, frame_xy, contour_xy, img_xz, frame_xz, contour_xz, xz_lbl, name_lbl, stats_lbl)
    panel.img_xy = img_xy
    panel.frame_xy = frame_xy
    panel.contour_xy = contour_xy
    panel.img_xz = img_xz
    panel.frame_xz = frame_xz
    panel.contour_xz = contour_xz
    panel.xz_lbl = xz_lbl
    panel.name_lbl = name_lbl
    panel.stats_lbl = stats_lbl
    panel.bounds = VGroup(frame_xy, frame_xz)
    return panel


def _cell_outline(scale, center, size, res=360, soma_pad=0.12, br_pad=1.5, color=None, width=2.6):
    """TEAL outline traced from the same geometry as _branched_cell_fields: soma + every branch."""
    xs = np.linspace(-1.0, 1.0, res)[None, :]
    ys = np.linspace(1.0, -1.0, res)[:, None]
    xx = np.broadcast_to(xs, (res, res))
    yy = np.broadcast_to(ys, (res, res))
    d_soma = np.sqrt((xx / (0.36 * scale)) ** 2 + (yy / (0.24 * scale)) ** 2) - 1.0
    chains = [
        [(0.22, 0.08), (0.50, 0.22), (0.76, 0.14)],
        [(0.24, -0.06), (0.52, -0.18), (0.78, -0.34)],
        [(-0.22, 0.08), (-0.48, 0.26), (-0.74, 0.40)],
        [(-0.24, -0.07), (-0.52, -0.22), (-0.80, -0.14)],
        [(0.46, 0.20), (0.58, 0.46), (0.68, 0.62)],
    ]
    d_br = np.full_like(xx, 10.0)
    for ch in chains:
        for i in range(len(ch) - 1):
            p0 = (ch[i][0] * scale, ch[i][1] * scale)
            p1 = (ch[i + 1][0] * scale, ch[i + 1][1] * scale)
            d_br = np.minimum(d_br, _seg_dist(xx, yy, p0, p1))
    mask = (d_soma <= soma_pad) | (d_br <= 0.055 * scale * br_pad)
    mask = np.pad(mask, 1)
    # Moore-neighbour boundary trace of the one connected shape
    rr, cc = np.nonzero(mask)
    start = (rr.min(), cc[rr == rr.min()].min())
    nb = [(-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1)]
    pts = [start]
    cur = start
    prev_dir = 7
    for _ in range(200000):
        found = False
        for k in range(8):
            d = (prev_dir + 1 + k) % 8
            r, c = cur[0] + nb[d][0], cur[1] + nb[d][1]
            if mask[r, c]:
                prev_dir = (d + 5) % 8
                cur = (r, c)
                found = True
                break
        if not found or (cur == start and len(pts) > 2):
            break
        pts.append(cur)
    P = np.array(pts, dtype=float) - 1.0
    nx = P[:, 1] / (res - 1) * 2.0 - 1.0
    ny = 1.0 - P[:, 0] / (res - 1) * 2.0
    n = len(nx)
    k = 3
    sx = np.array([np.mean(nx[np.arange(i - k, i + k + 1) % n]) for i in range(n)])
    sy = np.array([np.mean(ny[np.arange(i - k, i + k + 1) % n]) for i in range(n)])
    sx, sy = sx[::3], sy[::3]
    world = [_norm_to_world(x, y, center, size, size) for x, y in zip(sx, sy)]
    world.append(world[0])
    o = VMobject(stroke_color=color or C_CELL, stroke_width=width, fill_opacity=0.0)
    o.set_points_as_corners(world)
    o.layout_ok = True
    return o


# ==================================================================
# SCENES
# ==================================================================

class S00Hook(SpokenScene):
    """Hook: hazy tissue block under an ordinary microscope, then '?'."""

    def construct(self):
        tb = tissue_block(center=(0.0, -0.35, 0), width=7.2, height=4.5, cell_scale=1.22, seed=7)
        tag = scope_tag("schematic")
        self.add(tag)

        # Build tissue block & cell immediately so frame 0 is full & clear
        self.play(FadeIn(tb.box), FadeIn(tb.cell), FadeIn(tb.specks), run_time=0.65)

        # Ordinary microscope lens enters above on 'ordinary microscope'
        lens = lens_icon([0.0, 2.55, 0], width=3.1, height=0.45, color=C_TISSUE)
        lens_lbl = T("ordinary microscope", size=28, color=TEXT).next_to(lens, UP, buff=0.18)
        self.at("ordinary microscope")
        self.play(FadeIn(lens, shift=DOWN * 0.25), FadeIn(lens_lbl), run_time=0.7)

        # Haze grows dynamically from out-of-focus specks & cell glow (smooth Gaussian field, no hard disks)
        haze_t = ValueTracker(0.0)

        # Build a continuous RGBA Gaussian haze image sized to the tissue block
        img_w, img_h = 360, 225
        bw, bh = 7.1, 4.4
        cx0, cy0 = tb.box.get_center()[0], tb.box.get_center()[1]
        xs = np.linspace(cx0 - bw / 2, cx0 + bw / 2, img_w)[None, :]
        ys = np.linspace(cy0 + bh / 2, cy0 - bh / 2, img_h)[:, None]

        # Diffuse teal haze field from cell soma + branches
        cell_cx, cell_cy = tb.cell.soma.get_center()[0], tb.cell.soma.get_center()[1]
        teal_field = 0.72 * np.exp(-(((xs - cell_cx) / 1.85) ** 2 + ((ys - cell_cy) / 1.05) ** 2))
        for br in tb.cell.branches:
            pts = br.get_points()[::max(1, len(br.get_points()) // 6)]
            for p in pts:
                teal_field += 0.14 * np.exp(-(((xs - p[0]) / 0.85) ** 2 + ((ys - p[1]) / 0.65) ** 2))
        teal_field = np.clip(teal_field, 0.0, 1.0)

        # Diffuse coral haze field from out-of-focus specks (above & below middle depth)
        coral_field = np.zeros((img_h, img_w), dtype=float)
        for i, sp in enumerate(tb.specks):
            sx, sy = sp.get_center()[:2]
            if i in (3, 4, 5):
                # In-focus middle specks: tight subtle softness
                coral_field += 0.25 * np.exp(-(((xs - sx) / 0.34) ** 2 + ((ys - sy) / 0.34) ** 2))
            else:
                # Out-of-focus specks: broad smooth Gaussian smear fading to 0
                coral_field += 0.78 * np.exp(-(((xs - sx) / 0.82) ** 2 + ((ys - sy) / 0.72) ** 2))
        coral_field = np.clip(coral_field, 0.0, 1.0)

        # Soft vignette so haze never forms a hard cut at the tissue block edge
        edge_x = np.clip(1.0 - np.maximum(0.0, (np.abs(xs - cx0) / (bw / 2) - 0.78) / 0.22), 0.0, 1.0)
        edge_y = np.clip(1.0 - np.maximum(0.0, (np.abs(ys - cy0) / (bh / 2) - 0.78) / 0.22), 0.0, 1.0)
        vignette = edge_x * edge_y

        # Combine teal (#28C7A8) and coral (#FF7A59) weighted by intensity
        teal_rgb = np.array([0x28, 0xC7, 0xA8], dtype=float)
        coral_rgb = np.array([0xFF, 0x7A, 0x59], dtype=float)
        w_t = teal_field * 0.55
        w_c = coral_field * 0.70
        w_sum = np.maximum(w_t + w_c, 1e-6)
        rgb = (w_t[..., None] * teal_rgb + w_c[..., None] * coral_rgb) / w_sum[..., None]
        alpha_base = np.clip((w_t + w_c) * vignette * 0.72, 0.0, 0.70)

        haze_arr = np.zeros((img_h, img_w, 4), dtype=np.uint8)
        haze_arr[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
        haze_arr[..., 3] = np.clip(alpha_base * 255, 0, 255).astype(np.uint8)

        haze_img = ImageMobject(haze_arr)
        haze_img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["linear"])
        haze_img.scale_to_fit_width(bw)
        haze_img.move_to([cx0, cy0, 0])
        haze_img.set_opacity(0.0)
        haze_img.set_z_index(1)
        haze_img.layout_ok = True
        self.add(haze_img)

        # Blurred soft-stroke duplicate of the teal cell (so the cell itself looks hazy!)
        cell_blur_specs = [(26, 0.14), (16, 0.22), (9, 0.30)]
        cell_blur = VGroup()
        for sw, op in cell_blur_specs:
            cp = tb.cell.copy()
            cp.soma.set_stroke(width=sw, opacity=0.0).set_fill(opacity=0.0)
            for b in cp.branches:
                b.set_stroke(width=sw * 0.85, opacity=0.0).set_fill(opacity=0.0)
            cp.set_z_index(1)
            cp.layout_ok = True
            cell_blur.add(cp)
        self.add(cell_blur)

        # Keep cell & specks layered neatly; dim crisp edges as haze grows
        tb.cell.set_z_index(2)
        tb.specks.set_z_index(2)

        def sync_blur(m, dt):
            v = haze_t.get_value()
            haze_img.set_opacity(v)
            for cp, (_, op) in zip(cell_blur, cell_blur_specs):
                cp.soma.set_stroke(opacity=op * v).set_fill(opacity=0.05 * v)
                for b in cp.branches:
                    b.set_stroke(opacity=op * v).set_fill(opacity=0.0)

        blur_drv = Mobject()
        blur_drv.add_updater(sync_blur)
        self.add(blur_drv)

        self.at("thick slice")
        self.play(
            haze_t.animate.set_value(1.0),
            tb.cell.soma.animate.set_stroke(opacity=0.28).set_fill(opacity=0.08),
            *[b.animate.set_stroke(opacity=0.28).set_fill(opacity=0.0) for b in tb.cell.branches],
            *[tb.specks[i].animate.set_opacity(0.35) for i in (0, 1, 2, 6, 7, 8)],
            run_time=2.4,
            rate_func=smooth,
        )
        blur_drv.clear_updaters()

        # '?' chip pops beside the hazy block on 'How can scientists see'
        q_chip = chip("?", color=C_GOLD, size=56, pad=0.32, fill_opacity=0.22).move_to([4.65, 0.2, 0])
        self.at("How can scientists see")
        self.play(FadeIn(q_chip, scale=0.6), run_time=0.55)
        self.play(q_chip.animate.scale(1.1), rate_func=there_and_back, run_time=0.6)

        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Confocal Microscopy, From Sharp Slices to Controls"


class S02G7Sheets(SpokenScene):
    """Grade 7: hazy tissue block shrinks left as reference; filled dark-ground
    'mixed view' and 'one layer' panels sit side by side with a pinhole barrier
    icon between them; 'one layer' snaps sharp, then separates into 4 tilted slices."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        tb = tissue_block(center=(0.0, -0.35, 0), width=7.2, height=4.5, cell_scale=1.22, seed=7)
        self.add(badge, tag, tb)

        # Shrink hazy tissue block into left third as reference
        tb_lbl = T("tissue block", size=24, color=TEXT).move_to([-4.35, -2.05, 0])
        self.play(
            tb.animate.scale(0.45).move_to([-4.35, -0.35, 0]),
            run_time=0.85,
            rate_func=smooth,
        )
        self.play(FadeIn(tb_lbl), run_time=0.35)

        # Filled dark-ground microscopy panels: 'mixed view' (hazy widefield) vs 'one layer' (sharp middle depth)
        sq = 2.95
        y_pan = -0.30
        x_mix = -0.45
        x_one = 4.25

        # Mixed view: overlapping blurred TEAL branches + hazy smeared CORAL spots from every depth
        xx, yy, teal_blur = _branched_cell_fields(res=168, blur=0.48, scale=1.08, seed=7)
        mixed_spots = [
            (-0.55, 0.48, 0.24, 0.62), (0.12, 0.56, 0.26, 0.58), (0.58, 0.34, 0.22, 0.55),
            (-0.28, 0.04, 0.14, 0.72), (0.28, -0.06, 0.15, 0.70), (0.54, 0.10, 0.14, 0.65),
            (-0.48, -0.52, 0.25, 0.58), (0.04, -0.58, 0.24, 0.62), (0.48, -0.44, 0.22, 0.56),
        ]
        coral_blur = _coral_spots_field(xx, yy, mixed_spots)
        mix_img = _make_confocal_image(
            np.clip(teal_blur * 0.92, 0.0, 1.0), coral_blur,
            width=sq, height=sq, center=(x_mix, y_pan, 0), noise_std=0.040, seed=101,
        )
        mix_frame = Rectangle(width=sq, height=sq, stroke_color=C_TISSUE, stroke_width=2.6,
                              fill_opacity=0.0).move_to([x_mix, y_pan, 0])
        mix_lbl = T("mixed view", size=28, color=TEXT, weight=BOLD).next_to(mix_frame, UP, buff=0.16)

        # One layer: crisp sharp middle-depth TEAL cell + distinct bright CORAL dots on clean dark noise
        _, _, teal_sharp = _branched_cell_fields(res=168, blur=0.0, scale=1.08, seed=7)
        sharp_spots = [
            (-0.28, 0.04, 0.058, 1.0),
            (0.28, -0.06, 0.058, 1.0),
            (0.54, 0.10, 0.052, 0.92),
        ]
        coral_sharp = _coral_spots_field(xx, yy, sharp_spots)
        one_img = _make_confocal_image(
            np.clip(teal_sharp * 1.05, 0.0, 1.0), coral_sharp,
            width=sq, height=sq, center=(x_one, y_pan, 0), noise_std=0.028, seed=102,
        )
        one_img.set_opacity(0.28)
        one_frame = Rectangle(width=sq, height=sq, stroke_color=C_TISSUE, stroke_width=2.6,
                              fill_opacity=0.0).move_to([x_one, y_pan, 0])
        one_lbl = T("one layer", size=28, color=C_CELL, weight=BOLD).next_to(one_frame, UP, buff=0.16)
        one_lbl.set_opacity(0.45)

        self.play(
            FadeIn(mix_img), FadeIn(mix_frame), FadeIn(mix_lbl),
            FadeIn(one_img), FadeIn(one_frame), FadeIn(one_lbl),
            run_time=0.85,
        )

        # Pinhole barrier icon between the two panels on 'a tiny opening called a pinhole'
        px = (x_mix + x_one) / 2.0
        bar_top = Line([px, y_pan + 1.05, 0], [px, y_pan + 0.16, 0], color=C_TISSUE, stroke_width=10)
        bar_bot = Line([px, y_pan - 0.16, 0], [px, y_pan - 1.05, 0], color=C_TISSUE, stroke_width=10)
        gap_dot = Dot([px, y_pan, 0], radius=0.06, color=TEXT)
        gap_ring = Circle(radius=0.22, stroke_color=C_GOLD, stroke_width=3.6).move_to([px, y_pan, 0])
        pin_lbl = T("pinhole", size=26, color=C_GOLD, weight=BOLD).move_to([px, y_pan - 1.48, 0])
        pinhole_icon = VGroup(bar_top, bar_bot, gap_dot, gap_ring, pin_lbl)
        for m in (bar_top, bar_bot, gap_dot, gap_ring):
            m.layout_ok = True

        self.at("a tiny opening called a pinhole")
        self.play(FadeIn(bar_top), FadeIn(bar_bot), FadeIn(gap_dot), Create(gap_ring), FadeIn(pin_lbl), run_time=0.85)

        # On 'one sharp layer at a time': GOLD depth band locks onto middle depth of left block, right panel snaps sharp
        depth_band = Rectangle(
            width=tb.box.width + 0.08, height=0.46,
            stroke_color=C_GOLD, stroke_width=3.2,
            fill_color=C_GOLD, fill_opacity=0.14,
        ).move_to([tb.box.get_center()[0], tb.box.get_center()[1], 0])
        depth_band.layout_ok = True

        self.at("one sharp layer at a time")
        self.play(
            Create(depth_band),
            one_img.animate.set_opacity(1.0),
            one_frame.animate.set_stroke(color=C_GOLD, width=3.4),
            one_lbl.animate.set_opacity(1.0),
            run_time=0.9,
        )

        # On 'then stacks those layers into depth': right panel separates into 4 tilted crisp slice frames
        self.at("then stacks those layers into depth")
        stack_slices = VGroup()
        for i in range(4):
            yc = y_pan + (1.5 - i) * 0.62
            xc = x_one + (i - 1.5) * 0.14
            sh = flat_sheet(
                [xc, yc, 0], w=2.55, h=0.80, skew=0.42,
                stroke_color=C_GOLD if i == 1 else C_CELL if i in (1, 2) else C_TISSUE,
                stroke_width=3.0 if i == 1 else 2.2,
                fill_color="#0A111A", fill_opacity=0.82,
            )
            dw = VGroup()
            if i == 0:
                dw.add(Dot([xc - 0.55, yc + 0.08, 0], radius=0.07, color=C_SPECK),
                       Dot([xc + 0.42, yc - 0.06, 0], radius=0.07, color=C_SPECK))
            elif i == 1:
                dw.add(Ellipse(width=0.95, height=0.34, stroke_color=C_CELL, stroke_width=2.8,
                               fill_color=C_CELL, fill_opacity=0.22).move_to([xc - 0.05, yc, 0]))
                dw.add(Dot([xc - 0.25, yc + 0.02, 0], radius=0.075, color=C_SPECK),
                       Dot([xc + 0.28, yc - 0.04, 0], radius=0.075, color=C_SPECK))
            elif i == 2:
                dw.add(Line([xc - 0.72, yc + 0.12, 0], [xc - 0.18, yc + 0.01, 0], color=C_CELL, stroke_width=2.8),
                       Line([xc + 0.18, yc - 0.02, 0], [xc + 0.74, yc + 0.12, 0], color=C_CELL, stroke_width=2.8),
                       Dot([xc + 0.35, yc + 0.04, 0], radius=0.065, color=C_SPECK))
            else:
                dw.add(Dot([xc - 0.20, yc + 0.06, 0], radius=0.07, color=C_SPECK),
                       Dot([xc + 0.58, yc - 0.06, 0], radius=0.07, color=C_SPECK))
            stack_slices.add(VGroup(sh, dw))

        stack_lbl = T("4-layer stack", size=26, color=C_GOLD, weight=BOLD).move_to([x_one, y_pan + 1.88, 0])
        self.play(
            FadeOut(one_img), FadeOut(one_frame), ReplacementTransform(one_lbl, stack_lbl),
            LaggedStart(*[FadeIn(s, shift=UP * 0.18) for s in stack_slices], lag_ratio=0.14),
            run_time=1.3,
        )
        self.finish()


class S03HsLaser(SpokenScene):
    """High school: Hex hops up; dyes tag structures; test patch lights one tag;
    computed BLUE hourglass cone focuses on one depth and lights tags in cone."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        tb = tissue_block(center=(0.15, -0.55, 0), width=6.6, height=4.15, cell_scale=1.08, seed=7)
        # Start tags dim until lit (keep branches unfilled!)
        set_cell_opacity(tb.cell, 0.32)
        tb.specks.set_opacity(0.32)
        self.add(badge, tag, tb)

        # Hop from Grade 7 to High school on FIRST spoken words
        self.at("fluorescent dyes tag")
        badge_hop(self, badge, 1, run_time=0.6)

        dye_lbl = T("fluorescent dye", size=26, color=C_CELL).next_to(tb.box, RIGHT, buff=0.22).shift(UP * 1.1)
        dye_lbl2 = T("tag chosen targets", size=24, color=C_SPECK).next_to(dye_lbl, DOWN, buff=0.18).align_to(dye_lbl, LEFT)
        self.play(FadeIn(dye_lbl), FadeIn(dye_lbl2), run_time=0.55)

        # Small test patch of BLUE light brightens one speck then leaves
        test_sp = tb.specks[4]
        patch = Circle(radius=0.38, stroke_color=C_LASER, stroke_width=2.5,
                       fill_color=C_LASER, fill_opacity=0.32).move_to(test_sp.get_center() + LEFT * 0.9)
        self.at("glow when lit")
        self.play(FadeIn(patch), run_time=0.2)
        self.play(patch.animate.move_to(test_sp.get_center()), test_sp.animate.set_opacity(1.0).scale(1.2), run_time=0.65)
        self.play(patch.animate.shift(RIGHT * 1.1).set_opacity(0.0), test_sp.animate.set_opacity(0.32).scale(1 / 1.2), run_time=0.65)
        self.remove(patch)

        # Double-cone BLUE laser beam entering from above to a tight focal spot
        self.at("focuses on a tiny spot")
        self.play(FadeOut(dye_lbl), FadeOut(dye_lbl2), run_time=0.3)

        # Focus the beam on a real focal speck inside the middle layer (speck 4 or center)
        cx = tb.box.get_center()[0]
        y_top = tb.box.get_top()[1] + 0.55
        y_bot = tb.box.get_bottom()[1] - 0.1
        y_foc = ValueTracker(tb.box.get_center()[1])
        slope = 0.52

        # Helper: sample polyline points and split into segments that lie inside the cone
        def lit_cell_segments(yf):
            seg_group = VGroup()

            def add_curve_in_cone(pts, sw):
                cur = []
                for p in pts:
                    px, py = p[0], p[1]
                    cone_hw = max(0.08, abs(py - yf) * slope)
                    if abs(px - cx) <= cone_hw and y_bot <= py <= y_top:
                        cur.append([px, py, 0.0])
                    else:
                        if len(cur) >= 2:
                            m = VMobject(stroke_color=C_CELL, stroke_width=sw,
                                         stroke_opacity=0.98, fill_opacity=0.0)
                            m.set_points_as_corners(cur)
                            m.layout_ok = True
                            seg_group.add(m)
                        cur = []
                if len(cur) >= 2:
                    m = VMobject(stroke_color=C_CELL, stroke_width=sw,
                                 stroke_opacity=0.98, fill_opacity=0.0)
                    m.set_points_as_corners(cur)
                    m.layout_ok = True
                    seg_group.add(m)

            # Sample soma ellipse densely
            soma_pts = [tb.cell.soma.point_from_proportion(t) for t in np.linspace(0, 1, 80)]
            add_curve_in_cone(soma_pts, 5.2)
            for b in tb.cell.branches:
                b_pts = [b.point_from_proportion(t) for t in np.linspace(0, 1, 40)]
                add_curve_in_cone(b_pts, 4.4)
            return seg_group

        # Upper/lower cone polygons + depth line + focal spot + lit cell segments ONLY inside cone
        def make_cone():
            yf = y_foc.get_value()
            w_top = max(0.08, (y_top - yf) * slope)
            w_bot = max(0.08, (yf - y_bot) * slope)
            upper = Polygon(
                [cx - w_top, y_top, 0], [cx + w_top, y_top, 0],
                [cx + 0.05, yf, 0], [cx - 0.05, yf, 0],
                stroke_color=C_LASER, stroke_width=2.0,
                fill_color=C_LASER, fill_opacity=0.22,
            )
            lower = Polygon(
                [cx - 0.05, yf, 0], [cx + 0.05, yf, 0],
                [cx + w_bot, y_bot, 0], [cx - w_bot, y_bot, 0],
                stroke_color=C_LASER, stroke_width=1.6,
                fill_color=C_LASER, fill_opacity=0.14,
            )
            depth_ln = DashedLine(
                [tb.box.get_left()[0], yf, 0], [tb.box.get_right()[0], yf, 0],
                color=C_GOLD, stroke_width=3.0, dash_length=0.14,
            )
            lit_segs = lit_cell_segments(yf)
            spot = Dot([cx, yf, 0], radius=0.12, color=C_LASER, stroke_color=C_GOLD, stroke_width=3.0)
            g = VGroup(upper, lower, depth_ln, lit_segs, spot)
            for m in g:
                m.layout_ok = True
            return g

        beam = always_redraw(make_cone)
        laser_lbl = T("laser beam", size=26, color=C_LASER).move_to([cx + 2.55, y_top - 0.05, 0])
        self.add(beam)
        # Keep the base cell DIM everywhere outside the cone!
        self.play(FadeIn(laser_lbl), run_time=0.8)

        # Nearby layers glow inversely with distance from focus inside cone (spot stays on focus, NO snap!)
        self.at("also crosses nearby layers")

        def update_speck_glow():
            yf = y_foc.get_value()
            for sp in tb.specks:
                sx, sy = sp.get_center()[:2]
                cone_hw = max(0.08, abs(sy - yf) * slope) + 0.08
                if abs(sx - cx) <= cone_hw:
                    dist = abs(sy - yf)
                    op = float(np.clip(1.0 - 0.34 * dist, 0.32, 1.0))
                    sp.set_opacity(op)
                else:
                    sp.set_opacity(0.22)

        update_speck_glow()
        # Highlight the upper and lower specks inside the cone progressively (cone stays locked on focus!)
        cone_sp_indices = []
        for i, sp in enumerate(tb.specks):
            sx, sy = sp.get_center()[:2]
            if abs(sx - cx) <= max(0.08, abs(sy - y_foc.get_value()) * slope) + 0.08:
                cone_sp_indices.append(i)

        anims = []
        for i in cone_sp_indices:
            sp = tb.specks[i]
            dist = abs(sp.get_center()[1] - y_foc.get_value())
            target_op = float(np.clip(1.0 - 0.34 * dist, 0.42, 1.0))
            anims.append(sp.animate.set_opacity(target_op))
        if anims:
            self.play(*anims, run_time=0.9, rate_func=smooth)
            self.play(
                *[tb.specks[i].animate.scale(1.22) for i in cone_sp_indices],
                rate_func=there_and_back,
                run_time=1.3,
            )

        self.finish()


class S04HsPinhole(SpokenScene):
    """High school: clean thin-lens optical stack with ONLY TWO ray bundles:
    bright in-focus bundle passes through pinhole; fainter out-of-focus bundle
    from below focus converges early and spreads wide against the opaque barrier."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        app = pinhole_apparatus(center_x=0.15, y_tissue=-1.92, tissue_w=5.6, tissue_h=2.15,
                                y_lens=-0.10, y_barrier=1.60, y_det=2.66, gap=0.20)
        # Focal plane line across middle depth of tissue block
        focal_ln = DashedLine(
            [app.box.get_left()[0] + 0.12, app.y_tissue, 0],
            [app.box.get_right()[0] - 0.12, app.y_tissue, 0],
            color=C_GOLD, stroke_width=2.8, dash_length=0.14,
        )
        focal_ln.layout_ok = True
        pin_lbl = T("pinhole", size=28, color=TEXT, weight=BOLD).move_to([app.x - 2.85, app.y_barrier, 0])

        # Only two targets: in-focus on focal line, out-of-focus clearly below
        sp_in = Dot([app.x, app.y_tissue, 0], radius=0.11, color=C_SPECK)
        sp_low = Dot([app.x, app.y_tissue - 0.80, 0], radius=0.10, color=C_SPECK).set_opacity(0.45)
        self.add(badge, tag, app, focal_ln, pin_lbl, sp_in, sp_low)

        # Returning light guide arrows
        guide = VGroup(*[
            Arrow([app.x + dx, app.y_tissue + 0.25, 0], [app.x + dx, app.y_barrier - 0.28, 0],
                  color=C_TISSUE, stroke_width=2.2, stroke_opacity=0.45,
                  max_tip_length_to_length_ratio=0.07, buff=0.0)
            for dx in (-0.55, 0.55)
        ])
        for a in guide:
            a.layout_ok = True

        self.at("Returning light travels")
        self.play(LaggedStart(*[FadeIn(a, shift=UP * 0.18) for a in guide], lag_ratio=0.12), run_time=0.9)

        # Bundle 1: ONE bright solid CORAL ray bundle from in-focus target passing cleanly through pinhole
        rays_in, _ = thin_lens_rays(app, y_source=app.y_tissue, x_source=app.x,
                                    n_rays=5, lens_half=0.92, color=C_SPECK, width=3.6, opacity=0.96)
        lbl_pass = T("in-focus passes", size=28, color=C_SPECK, weight=BOLD).move_to([app.x + 3.55, 0.65, 0])

        self.at("Light from the focus spot")
        self.play(
            FadeOut(guide),
            LaggedStart(*[Create(r) for r in rays_in], lag_ratio=0.05),
            FadeIn(lbl_pass, shift=LEFT * 0.15),
            run_time=1.35,
        )
        self.play(app.det_box.animate.set_fill(C_SPECK, opacity=0.46), run_time=0.45)

        # Bundle 2: ONE fainter translucent CORAL ray bundle from target clearly BELOW focal line
        # Geometrically 4 of 5 rays (80%) are blocked by the barrier; only the central ray passes.
        rays_low, _ = thin_lens_rays(app, y_source=app.y_tissue - 0.80, x_source=app.x,
                                     n_rays=5, lens_half=1.22, color=C_SPECK, width=2.2, opacity=0.38)
        lbl_block = T("out-of-focus blocked", size=28, color=C_GOLD, weight=BOLD).move_to([app.x + 3.70, 0.65, 0])

        self.at("Light from other depths")
        self.play(
            rays_in.animate.set_stroke(opacity=0.62),
            FadeOut(lbl_pass),
            app.det_box.animate.set_fill(C_SPECK, opacity=0.22),
            sp_low.animate.set_opacity(0.75),
            run_time=0.45,
        )
        self.play(
            LaggedStart(*[Create(r) for r in rays_low], lag_ratio=0.04),
            FadeIn(lbl_block, shift=LEFT * 0.15),
            run_time=1.35,
        )

        # Shared focus GOLD rings + vertical dashed GOLD line + 'confocal = same focus'
        r_foc = Circle(radius=0.23, stroke_color=C_GOLD, stroke_width=3.8).move_to([app.x, app.y_tissue, 0])
        r_pin = Circle(radius=0.23, stroke_color=C_GOLD, stroke_width=3.8).move_to([app.x, app.y_barrier, 0])
        conn = DashedLine(r_foc.get_top(), r_pin.get_bottom(), color=C_GOLD, stroke_width=2.8, dash_length=0.12)
        conn.layout_ok = True
        conf_lbl = T("confocal = same focus", size=28, color=C_GOLD, weight=BOLD).move_to([app.x - 3.65, 0.25, 0])

        self.at("That shared focus")
        self.play(
            Create(r_foc), Create(r_pin), Create(conn), FadeIn(conf_lbl),
            run_time=0.95,
        )
        self.finish()


class S04bHsSection(SpokenScene):
    """High school: laser spot scans layer building one pixel-by-pixel optical
    section; knife icon crossed out; GOLD depth line steps down stacking 4 slices."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        tb = tissue_block(center=(-1.6, -0.55, 0), width=5.4, height=3.8, cell_scale=0.92, seed=7)
        self.add(badge, tag, tb)

        # Scanning focal spot moving across a GOLD depth line
        scan_x = ValueTracker(tb.box.get_left()[0] + 0.25)
        y_depth = ValueTracker(tb.box.get_center()[1] + 0.2)

        def make_scanner():
            yd = y_depth.get_value()
            sx = scan_x.get_value()
            ln = DashedLine([tb.box.get_left()[0], yd, 0], [tb.box.get_right()[0], yd, 0],
                            color=C_GOLD, stroke_width=3.2, dash_length=0.14)
            cone = Polygon(
                [sx - 0.55, tb.box.get_top()[1] + 0.55, 0],
                [sx + 0.55, tb.box.get_top()[1] + 0.55, 0],
                [sx, yd, 0],
                stroke_color=C_LASER, stroke_width=2.0,
                fill_color=C_LASER, fill_opacity=0.25,
            )
            sp = Dot([sx, yd, 0], radius=0.12, color=C_LASER, stroke_color=C_GOLD, stroke_width=2.8)
            g = VGroup(cone, ln, sp)
            for m in g:
                m.layout_ok = True
            return g

        scanner = always_redraw(make_scanner)
        self.add(scanner)

        # Pixel-by-pixel optical section at right
        sec_frame = RoundedRectangle(corner_radius=0.1, width=3.5, height=2.2,
                                     stroke_color=C_TISSUE, stroke_width=2.6,
                                     fill_color=BG, fill_opacity=0.9).move_to([3.95, 0.25, 0])
        sec_lbl = T("optical section", size=26, color=C_GOLD).next_to(sec_frame, UP, buff=0.18)
        self.add(sec_frame, sec_lbl)

        # Create 6x4 pixel grid inside sec_frame
        cols, rows = 6, 4
        pw, ph = 3.2 / cols, 1.9 / rows
        rng = np.random.default_rng(13)
        pixels = VGroup()
        for r in range(rows):
            for c in range(cols):
                px = sec_frame.get_center()[0] - 1.6 + (c + 0.5) * pw
                py = sec_frame.get_center()[1] + 0.95 - (r + 0.5) * ph
                # Stylized cell + specks inside grid
                if (c in (2, 3) and r in (1, 2)):
                    col = C_CELL
                    op = 0.72
                elif (c, r) in ((1, 1), (4, 2)):
                    col = C_SPECK
                    op = 0.85
                else:
                    col = C_TISSUE
                    op = 0.14 + float(rng.uniform(0, 0.06))
                sq = Rectangle(width=pw * 0.92, height=ph * 0.90, stroke_width=0,
                               fill_color=col, fill_opacity=op).move_to([px, py, 0])
                pixels.add(sq)

        self.at("Scanning that spot")
        self.play(
            scan_x.animate.set_value(tb.box.get_right()[0] - 0.25),
            LaggedStart(*[FadeIn(p) for p in pixels], lag_ratio=0.045),
            run_time=4.8,
            rate_func=linear,
        )

        # Knife icon crossed out on 'not a blade'
        knife = VGroup(
            Polygon([-0.5, 0.0, 0], [0.45, 0.18, 0], [0.6, 0.0, 0], [0.45, -0.08, 0],
                    stroke_color=C_TISSUE, stroke_width=2.5, fill_color=C_TISSUE, fill_opacity=0.35),
            Rectangle(width=0.55, height=0.18, stroke_color=C_TISSUE, stroke_width=2.5,
                      fill_color=C_TISSUE, fill_opacity=0.6).move_to([-0.75, 0.0, 0]),
        ).move_to([-1.6, -2.95, 0])
        cross = VGroup(
            Line(knife.get_corner(DL) + LEFT * 0.1, knife.get_corner(UR) + RIGHT * 0.1, color=C_WARN, stroke_width=5),
            Line(knife.get_corner(UL) + LEFT * 0.1, knife.get_corner(DR) + RIGHT * 0.1, color=C_WARN, stroke_width=5),
        )
        blade_lbl = T("not a blade", size=26, color=C_WARN).next_to(knife, RIGHT, buff=0.25)

        self.at("not a blade")
        self.play(FadeIn(knife), Create(cross), FadeIn(blade_lbl), run_time=0.75)

        # Step deeper to build a stack of 4 finite-thickness slices
        self.at("Stepping deeper")
        self.play(
            FadeOut(sec_frame), FadeOut(pixels), FadeOut(sec_lbl),
            FadeOut(knife), FadeOut(cross), FadeOut(blade_lbl),
            run_time=0.3,
        )

        stack_lbl = T("4-slice stack", size=26, color=C_GOLD).move_to([3.95, 1.85, 0])
        slices = VGroup()
        depths = [tb.box.get_top()[1] - 0.55 - i * 0.85 for i in range(4)]
        slice_specs = [
            # (border_color, fill_color, content_list)
            (C_SPECK, C_SPECK, [("dot", -0.45, 0.06, C_SPECK, 0.11, 0.90),
                                ("dot", 0.55, -0.08, C_SPECK, 0.08, 0.65)]),
            (C_CELL, C_CELL, [("cell", 0.0, 0.02, C_CELL, 1.15, 0.24),
                              ("dot", -0.58, -0.06, C_SPECK, 0.08, 0.55)]),
            (C_CELL, C_CELL, [("cell", 0.05, 0.0, C_CELL, 1.35, 0.28),
                              ("dot", 0.35, 0.04, C_SPECK, 0.10, 0.92),
                              ("dot", -0.45, 0.10, C_SPECK, 0.07, 0.45)]),
            (C_SPECK, C_SPECK, [("cell", 0.0, -0.02, C_CELL, 0.65, 0.18),
                                ("dot", 0.48, 0.06, C_SPECK, 0.09, 0.85)]),
        ]
        for i, (bc, fc, items) in enumerate(slice_specs):
            cy = 0.9 - i * 0.72
            sl = flat_sheet([3.95, cy, 0], w=2.7, h=0.68, skew=0.40,
                            stroke_color=bc, stroke_width=2.8, fill_opacity=0.14, fill_color=fc)
            sl_grp = VGroup(sl)
            for kind, dx, dy, col, sz, op in items:
                if kind == "cell":
                    el = Ellipse(width=sz, height=sz * 0.24, stroke_color=col, stroke_width=2.0,
                                 fill_color=col, fill_opacity=op).move_to([3.95 + dx, cy + dy, 0])
                else:
                    el = Dot([3.95 + dx, cy + dy, 0], radius=sz, color=col).set_opacity(op)
                el.layout_ok = True
                sl_grp.add(el)
            slices.add(sl_grp)

        x_left = tb.box.get_left()[0] + 0.35
        x_right = tb.box.get_right()[0] - 0.35
        self.play(FadeIn(stack_lbl), run_time=0.25)
        for i, yd in enumerate(depths):
            target_x = x_left if i % 2 == 0 else x_right
            self.play(y_depth.animate.set_value(yd), run_time=0.18)
            self.play(
                scan_x.animate.set_value(target_x),
                FadeIn(slices[i], shift=DOWN * 0.18),
                run_time=0.42,
                rate_func=linear,
            )

        self.finish()


class S05HsUses(SpokenScene):
    """High school: stack of slices feeds three small labeled schematic objects."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        # Small stack at top center
        stack = VGroup(*[
            flat_sheet([0, 2.3 - i * 0.28, 0], w=1.9, h=0.42, skew=0.28,
                       stroke_color=C_CELL if i in (1, 2) else C_SPECK,
                       stroke_width=2.2, fill_opacity=0.16,
                       fill_color=C_CELL if i in (1, 2) else C_SPECK)
            for i in range(4)
        ])
        self.add(badge, tag, stack)

        # 1. Neuroscientist: branched nerve-cell outline
        n_cell = branched_cell(center=[-4.0, -0.55, 0], scale=0.82, stroke_width=4.0, fill_opacity=0.18)
        n_lbl = T("neuroscientist", size=26, color=C_CELL, weight=BOLD).move_to([-4.0, -2.05, 0])
        n_arr = Arrow(stack.get_bottom() + LEFT * 0.5, n_cell.get_top() + UP * 0.15,
                      color=C_TISSUE, stroke_width=3, buff=0.15)

        # 2. Plant biologist: layered leaf cross-section
        leaf_layers = VGroup(*[
            RoundedRectangle(corner_radius=0.06, width=2.3, height=0.34,
                             stroke_color=C_GOLD if i == 1 else C_TISSUE,
                             stroke_width=3.2 if i == 1 else 2.2,
                             fill_color=C_OK if i == 1 else C_TISSUE,
                             fill_opacity=0.38 if i == 1 else 0.14).move_to([0.0, -0.05 - i * 0.44, 0])
            for i in range(3)
        ])
        p_lbl = T("plant biologist", size=26, color=C_OK, weight=BOLD).move_to([0.0, -2.05, 0])
        p_arr = Arrow(stack.get_bottom(), leaf_layers.get_top() + UP * 0.15,
                      color=C_TISSUE, stroke_width=3, buff=0.15)

        # 3. Cell biologist: single cell with small glowing dots
        c_out = Circle(radius=0.88, stroke_color=C_CELL, stroke_width=3.8,
                       fill_color=C_CELL, fill_opacity=0.14).move_to([4.0, -0.55, 0])
        c_dots = VGroup(*[
            Dot([4.0 + dx, -0.55 + dy, 0], radius=0.09, color=C_SPECK)
            for dx, dy in ((-0.32, 0.24), (0.28, 0.18), (-0.12, -0.28), (0.35, -0.22), (0.05, 0.08))
        ])
        c_obj = VGroup(c_out, c_dots)
        c_lbl = T("cell biologist", size=26, color=C_SPECK, weight=BOLD).move_to([4.0, -2.05, 0])
        c_arr = Arrow(stack.get_bottom() + RIGHT * 0.5, c_out.get_top() + UP * 0.15,
                      color=C_TISSUE, stroke_width=3, buff=0.15)

        self.at("neuroscientists")
        self.play(GrowArrow(n_arr), FadeIn(n_cell, scale=0.85), FadeIn(n_lbl), run_time=0.8)

        self.at("plant biologists")
        self.play(GrowArrow(p_arr), FadeIn(leaf_layers, scale=0.85), FadeIn(p_lbl), run_time=0.8)

        self.at("cell biologists")
        self.play(GrowArrow(c_arr), FadeIn(c_obj, scale=0.85), FadeIn(c_lbl), run_time=0.8)

        # Subtle alive hold
        self.play(
            n_cell.animate.set_stroke(opacity=1.0),
            c_dots.animate.scale(1.12),
            rate_func=there_and_back,
            run_time=1.0,
        )
        self.finish()


class S06ColStack(SpokenScene):
    """College: Hex hops up; two-phase real-looking confocal readout with NO 'XZ' text.
    Phase 1: large centered 'flat view' panel showing two overlapping coral clusters.
    Phase 2: 1x4 horizontal strip ('slice 1'..'slice 4') above wide 'side view' panel."""

    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # ---- Phase 1: Single large centered 'flat view' panel ----
        fv_size = 4.25
        fv_center = np.array([0.25, -0.35, 0.0])
        xx, yy, teal_mid = _branched_cell_fields(res=180, blur=0.02, scale=1.18, seed=19)
        p_out_xy = (-0.18, 0.14)
        p_in_xy = (0.14, -0.06)
        coral_flat = _coral_spots_field(xx, yy, [
            (p_out_xy[0], p_out_xy[1], 0.068, 1.0),
            (p_in_xy[0], p_in_xy[1], 0.068, 1.0),
        ])
        fv_img = _make_confocal_image(
            teal_mid, coral_flat, width=fv_size, height=fv_size,
            center=fv_center, noise_std=0.035, seed=201,
        )
        fv_frame = Rectangle(width=fv_size, height=fv_size,
                             stroke_color=C_TISSUE, stroke_width=3.0, fill_opacity=0.0).move_to(fv_center)
        fv_lbl = T("flat view", size=30, color=TEXT, weight=BOLD).next_to(fv_frame, UP, buff=0.18)
        self.add(fv_img, fv_frame, fv_lbl)

        # Hop from High school to College on first spoken words
        self.at("Is a labeled protein inside")
        badge_hop(self, badge, 2, run_time=0.6)

        q_chip = chip("?", color=C_GOLD, size=52, pad=0.28, fill_opacity=0.22).move_to([3.35, 0.30, 0])
        self.play(FadeIn(q_chip, scale=0.65), run_time=0.45)

        # Gold arrow briefly points at both overlapping clusters
        pt_out = _norm_to_world(p_out_xy[0], p_out_xy[1], fv_center, fv_size, fv_size)
        pt_in = _norm_to_world(p_in_xy[0], p_in_xy[1], fv_center, fv_size, fv_size)
        arr1 = Arrow(pt_out + UP * 0.95 + LEFT * 0.35, pt_out + UP * 0.18,
                     color=C_GOLD, stroke_width=3.6, buff=0.04)
        arr2 = Arrow(pt_in + RIGHT * 0.95 + DOWN * 0.45, pt_in + RIGHT * 0.18,
                     color=C_GOLD, stroke_width=3.6, buff=0.04)
        arr1.layout_ok = True
        arr2.layout_ok = True
        self.at("In a flat view")
        self.play(GrowArrow(arr1), GrowArrow(arr2), run_time=0.7)
        self.play(arr1.animate.shift(DOWN * 0.08), arr2.animate.shift(LEFT * 0.08),
                  rate_func=there_and_back, run_time=0.7)

        # ---- Phase 2: Clear flat view completely; show 1x4 slice strip + wide 'side view' ----
        sl_size = 2.28
        sl_gap = 0.42
        sl_y = 0.22
        xs_sl = [(-1.5 + i) * (sl_size + sl_gap) for i in range(4)]

        # Four optical slices matching shallow -> deep
        _, _, t_halo = _branched_cell_fields(res=140, blur=0.55, scale=1.12, seed=19)
        _, _, t_top = _branched_cell_fields(res=140, blur=0.14, scale=0.92, seed=19)
        _, _, t_body = _branched_cell_fields(res=140, blur=0.0, scale=1.15, seed=19)
        _, _, t_bot = _branched_cell_fields(res=140, blur=0.28, scale=0.72, seed=19)

        slice_imgs_data = [
            (t_halo * 0.25, _coral_spots_field(xx[::1, ::1], yy[::1, ::1], [(p_out_xy[0], p_out_xy[1], 0.075, 1.0)])),
            (t_top * 0.62, _coral_spots_field(xx, yy, [(p_out_xy[0], p_out_xy[1], 0.14, 0.22)])),
            (t_body * 1.02, _coral_spots_field(xx, yy, [(p_in_xy[0], p_in_xy[1], 0.072, 1.0)])),
            (t_bot * 0.36, np.zeros_like(xx)),
        ]
        # Downsample coral fields to match 140x140
        slice_imgs = []
        slice_frames = VGroup()
        slice_labels = VGroup()
        for i in range(4):
            teal_i, coral_i = slice_imgs_data[i]
            if coral_i.shape[0] != teal_i.shape[0]:
                # Re-evaluate cleanly at 140
                xs140 = np.linspace(-1.0, 1.0, 140)[None, :]
                ys140 = np.linspace(1.0, -1.0, 140)[:, None]
                xx140 = np.broadcast_to(xs140, (140, 140))
                yy140 = np.broadcast_to(ys140, (140, 140))
                if i == 0:
                    coral_i = _coral_spots_field(xx140, yy140, [(p_out_xy[0], p_out_xy[1], 0.082, 1.0)])
                elif i == 1:
                    coral_i = _coral_spots_field(xx140, yy140, [(p_out_xy[0], p_out_xy[1], 0.15, 0.24)])
                elif i == 2:
                    coral_i = _coral_spots_field(xx140, yy140, [(p_in_xy[0], p_in_xy[1], 0.080, 1.0)])
                else:
                    coral_i = np.zeros_like(xx140)
            im = _make_confocal_image(teal_i, coral_i, width=sl_size, height=sl_size,
                                      center=(xs_sl[i], sl_y, 0), noise_std=0.033, seed=210 + i)
            fr = Rectangle(width=sl_size, height=sl_size,
                           stroke_color=C_TISSUE, stroke_width=2.4, fill_opacity=0.0).move_to([xs_sl[i], sl_y, 0])
            lb = T(f"slice {i + 1}", size=24, color=TEXT, weight=BOLD).next_to(fr, UP, buff=0.19)
            slice_imgs.append(im)
            slice_frames.add(fr)
            slice_labels.add(lb)

        # Wide orthogonal cross-section panel labeled 'side view' (NO 'XZ' text)
        sv_w = xs_sl[-1] - xs_sl[0] + sl_size
        sv_h = 1.72
        sv_y = -2.30
        sv_cx = 0.0
        rw, rh = 300, 68
        xs_sv = np.linspace(-1.0, 1.0, rw)[None, :]
        zs_sv = np.linspace(1.0, -1.0, rh)[:, None]
        xxs = np.broadcast_to(xs_sv, (rh, rw))
        zzs = np.broadcast_to(zs_sv, (rh, rw))
        # Cell body sits across depth ticks 2..4 (below tick 1!)
        d_sv = np.sqrt(((xxs - 0.02) / 0.56) ** 2 + ((zzs + 0.24) / 0.44) ** 2) - 1.0
        m_sv = (d_sv <= 0.0).astype(float)
        tex_sv = _organic_texture(xxs, zzs, np.random.default_rng(31), n_blobs=14, scale=0.35)
        teal_sv = np.clip((m_sv * 0.52 + np.exp(-(d_sv / 0.14) ** 2) * 0.48) * tex_sv, 0.0, 1.0)
        # Upper cluster at tick 1 (z = +0.62, clearly above membrane contour)
        # Lower cluster at tick 3 (z = -0.22, clearly inside membrane contour)
        tick_zs = [0.62, 0.20, -0.22, -0.64]
        sv_out_pos = (-0.18, tick_zs[0])
        sv_in_pos = (0.14, tick_zs[2])
        coral_sv = _coral_spots_field(xxs, zzs, [
            (sv_out_pos[0], sv_out_pos[1], 0.072, 1.0),
            (sv_in_pos[0], sv_in_pos[1], 0.072, 1.0),
        ])
        sv_img = _make_confocal_image(teal_sv, coral_sv, width=sv_w, height=sv_h,
                                      center=(sv_cx, sv_y, 0), noise_std=0.032, seed=220)
        sv_frame = Rectangle(width=sv_w, height=sv_h, stroke_color=C_TISSUE, stroke_width=2.6,
                             fill_opacity=0.0).move_to([sv_cx, sv_y, 0])
        sv_lbl = T("side view", size=24, color=TEXT, weight=BOLD).move_to([sv_cx, sv_y + sv_h / 2 + 0.22, 0])

        # Depth ticks 1, 2, 3, 4 on left edge of 'side view'
        tick_ys = [sv_y + tz * (sv_h / 2.0) for tz in tick_zs]
        ticks = VGroup()
        for i, ty in enumerate(tick_ys):
            t_ln = Line([sv_cx - sv_w / 2, ty, 0], [sv_cx - sv_w / 2 + 0.16, ty, 0],
                        color=TEXT, stroke_width=2.0)
            t_num = T(str(i + 1), size=22, color=TEXT).move_to([sv_cx - sv_w / 2 - 0.24, ty, 0])
            t_ln.layout_ok = True
            t_num.layout_ok = True
            ticks.add(t_ln, t_num)

        self.at("Check the slices and side view")
        self.play(
            FadeOut(fv_img), FadeOut(fv_frame), FadeOut(fv_lbl),
            FadeOut(q_chip), FadeOut(arr1), FadeOut(arr2),
            run_time=0.35,
        )
        self.play(
            *[FadeIn(im) for im in slice_imgs],
            FadeIn(slice_frames), FadeIn(slice_labels),
            FadeIn(sv_img), FadeIn(sv_frame), FadeIn(sv_lbl), FadeIn(ticks),
            run_time=0.75,
        )

        # Beat: 'The protein in slice one sits outside.'
        hl_s1 = Rectangle(width=sl_size + 0.08, height=sl_size + 0.08,
                          stroke_color=C_GOLD, stroke_width=4.2, fill_opacity=0.0).move_to([xs_sl[0], sl_y, 0])
        depth_ln1 = DashedLine([sv_cx - sv_w / 2, tick_ys[0], 0], [sv_cx + sv_w / 2, tick_ys[0], 0],
                               color=C_GOLD, stroke_width=2.6, dash_length=0.14)
        depth_ln1.layout_ok = True
        sv_out_w = _norm_to_world(sv_out_pos[0], sv_out_pos[1], (sv_cx, sv_y, 0), sv_w, sv_h)
        out_txt = T("OUTSIDE", size=26, color=C_SPECK, weight=BOLD)
        out_box = RoundedRectangle(corner_radius=0.08, width=out_txt.width + 0.28, height=out_txt.height + 0.16,
                                   stroke_color=C_SPECK, stroke_width=2.4,
                                   fill_color=BG, fill_opacity=0.94)
        out_stamp = VGroup(out_box, out_txt.move_to(out_box)).move_to([sv_cx + 2.15, sv_out_w[1], 0])

        self.at("The protein in slice")
        self.play(Create(hl_s1), Create(depth_ln1), FadeIn(out_stamp, scale=0.85), run_time=0.85)

        # Beat: 'The one in slice three sits inside.'
        hl_s3 = Rectangle(width=sl_size + 0.08, height=sl_size + 0.08,
                          stroke_color=C_GOLD, stroke_width=4.2, fill_opacity=0.0).move_to([xs_sl[2], sl_y, 0])
        depth_ln3 = DashedLine([sv_cx - sv_w / 2, tick_ys[2], 0], [sv_cx + sv_w / 2, tick_ys[2], 0],
                               color=C_GOLD, stroke_width=2.6, dash_length=0.14)
        depth_ln3.layout_ok = True
        sv_in_w = _norm_to_world(sv_in_pos[0], sv_in_pos[1], (sv_cx, sv_y, 0), sv_w, sv_h)
        in_txt = T("✓ INSIDE", size=26, color=C_GOLD, weight=BOLD)
        in_box = RoundedRectangle(corner_radius=0.08, width=in_txt.width + 0.28, height=in_txt.height + 0.16,
                                  stroke_color=C_GOLD, stroke_width=2.8,
                                  fill_color=BG, fill_opacity=0.94)
        in_stamp = VGroup(in_box, in_txt.move_to(in_box)).move_to([sv_cx + sv_w / 2 - 1.15, sv_in_w[1], 0])

        self.at("The one in slice")
        self.play(
            ReplacementTransform(hl_s1, hl_s3),
            ReplacementTransform(depth_ln1, depth_ln3),
            FadeOut(out_stamp),
            FadeIn(in_stamp, scale=0.85),
            run_time=0.85,
        )

        # Beat: 'Software keeps only what is inside.'
        # Crisp TEAL segmentation contour in side view and slice 3; dim outside spot + 'not counted'
        sv_seg = Ellipse(width=sv_w * 0.62, height=sv_h * 0.49,
                         stroke_color=C_CELL, stroke_width=3.0, fill_opacity=0.0).move_to(
            _norm_to_world(0.02, -0.24, (sv_cx, sv_y, 0), sv_w, sv_h)
        )
        sv_seg.layout_ok = True
        s3_seg = _cell_outline(1.15, (xs_sl[2], sl_y, 0), sl_size)

        # Clean dimmed side view image (upper coral cluster dimmed softly, NOT punched with a black disk)
        coral_sv_dim = _coral_spots_field(xxs, zzs, [
            (sv_out_pos[0], sv_out_pos[1], 0.072, 0.26),
            (sv_in_pos[0], sv_in_pos[1], 0.072, 1.0),
        ])
        sv_img_dim = _make_confocal_image(teal_sv, coral_sv_dim, width=sv_w, height=sv_h,
                                          center=(sv_cx, sv_y, 0), noise_std=0.032, seed=220)
        sv_img_dim.set_z_index(sv_img.z_index)
        not_cnt = T("not counted", size=22, color=C_SPECK).move_to([sv_out_w[0] - 1.38, sv_out_w[1], 0])
        not_cnt_arr = Arrow(
            [not_cnt.get_right()[0] + 0.08, sv_out_w[1], 0],
            [sv_out_w[0] - 0.20, sv_out_w[1], 0],
            color=C_SPECK, stroke_width=2.4, buff=0.0, max_tip_length_to_length_ratio=0.28,
        )
        not_cnt_arr.layout_ok = True

        # GOLD outline around the inside cluster in side view and slice 3
        in_ring_sv = Circle(radius=0.17, stroke_color=C_GOLD, stroke_width=3.4, fill_opacity=0.0).move_to(sv_in_w)
        s3_in_w = _norm_to_world(p_in_xy[0], p_in_xy[1], (xs_sl[2], sl_y, 0), sl_size, sl_size)
        in_ring_s3 = Circle(radius=0.16, stroke_color=C_GOLD, stroke_width=3.2, fill_opacity=0.0).move_to(s3_in_w)

        self.at("Software keeps only")
        self.play(
            Create(sv_seg), Create(s3_seg),
            FadeOut(sv_img), FadeIn(sv_img_dim), FadeIn(not_cnt), GrowArrow(not_cnt_arr),
            Create(in_ring_sv), Create(in_ring_s3),
            run_time=1.0,
        )
        self.finish()


class S07ColPredict(SpokenScene):
    """College: two real-looking confocal reconstructed cell panels (XY + side view XZ),
    Cell B scaled ~1.26x linearly for 2x volume, example tag, predict question card."""

    def construct(self):
        badge = level_badge(2)
        ex_tag = T("example", size=22, color=C_TISSUE).move_to([5.35, 3.05, 0])
        ex_tag.layout_ok = True
        self.add(badge, ex_tag)

        panel_a = _make_cell_comparison_panel(
            center_x=-2.45, xy_y=0.55, sq_size=2.25, xz_y=-1.04, xz_h=0.66,
            cell_scale=1.0, n_clusters=4, seed=11, label_name="Cell A",
            cell_vol=100, prot_vol=4,
        )
        panel_b = _make_cell_comparison_panel(
            center_x=2.75, xy_y=0.55, sq_size=2.25, xz_y=-1.04, xz_h=0.66,
            cell_scale=2 ** (1 / 3), n_clusters=6, seed=17, label_name="Cell B",
            cell_vol=200, prot_vol=6,
        )

        # Hide stats briefly until their spoken cue
        panel_a.stats_lbl.set_opacity(0.0)
        panel_b.stats_lbl.set_opacity(0.0)
        self.play(FadeIn(panel_a), FadeIn(panel_b), run_time=0.85)

        self.at("cell A's volume")
        self.play(panel_a.stats_lbl.animate.set_opacity(1.0), run_time=0.55)

        self.at("Cell B's is 200")
        self.play(panel_b.stats_lbl.animate.set_opacity(1.0), run_time=0.55)

        q = question_card("Which has a larger share filled with protein?", y=-2.85, color=C_GOLD, size=28)
        self.at("which has a larger share")
        self.play(FadeIn(q.question, shift=UP * 0.15), run_time=0.65)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Which has a larger share filled with protein?"
    CARD = {"y": -2.85, "size": 28}
    RING_AT = (5.8, -2.10, 0)
    SECONDS = 4.5

    def backdrop(self):
        ex_tag = T("example", size=22, color=C_TISSUE).move_to([5.35, 3.05, 0])
        ex_tag.layout_ok = True
        panel_a = _make_cell_comparison_panel(
            center_x=-2.45, xy_y=0.55, sq_size=2.25, xz_y=-1.04, xz_h=0.66,
            cell_scale=1.0, n_clusters=4, seed=11, label_name="Cell A",
            cell_vol=100, prot_vol=4,
        )
        panel_b = _make_cell_comparison_panel(
            center_x=2.75, xy_y=0.55, sq_size=2.25, xz_y=-1.04, xz_h=0.66,
            cell_scale=2 ** (1 / 3), n_clusters=6, seed=17, label_name="Cell B",
            cell_vol=200, prot_vol=6,
        )
        return Group(ex_tag, panel_a, panel_b)


class S09ColRatio(SpokenScene):
    """College: hold exact confocal Cell A and B panels; GOLD highlights Cell A;
    formula writes at top center; equations build token by token; GOLD boxes '4%'."""

    def construct(self):
        badge = level_badge(2)
        ex_tag = T("example", size=22, color=C_TISSUE).move_to([5.35, 3.05, 0])
        ex_tag.layout_ok = True
        panel_a = _make_cell_comparison_panel(
            center_x=-2.45, xy_y=0.55, sq_size=2.25, xz_y=-1.04, xz_h=0.66,
            cell_scale=1.0, n_clusters=4, seed=11, label_name="Cell A",
            cell_vol=100, prot_vol=4,
        )
        panel_b = _make_cell_comparison_panel(
            center_x=2.75, xy_y=0.55, sq_size=2.25, xz_y=-1.04, xz_h=0.66,
            cell_scale=2 ** (1 / 3), n_clusters=6, seed=17, label_name="Cell B",
            cell_vol=200, prot_vol=6,
        )
        self.add(badge, ex_tag, panel_a, panel_b)

        # Opening 'Cell A': crisp GOLD highlight outline wraps the Cell A frame
        a_ring = SurroundingRectangle(panel_a.bounds, color=C_GOLD, stroke_width=4.0, buff=0.08, corner_radius=0.08)
        self.at("Cell A")
        self.play(Create(a_ring), run_time=0.6)

        # Formula writes across top center above both panels
        formula = T("protein volume ÷ cell volume", size=30, color=C_GOLD, weight=BOLD).move_to([0.65, 2.58, 0])
        self.at("divide protein volume by cell volume")
        self.play(Write(formula), run_time=1.0)

        # Transform Cell A label into '4 ÷ 100 = 4%' token by token
        eq_a = VGroup(
            M("4", 34, C_SPECK), M(" ÷ ", 34, TEXT), M("100", 34, C_CELL),
            M(" = ", 34, TEXT), M("4%", 38, C_GOLD),
        ).arrange(RIGHT, buff=0.14).move_to([panel_a.frame_xy.get_center()[0], -2.22, 0])
        eq_a[-1].shift(RIGHT * 0.08)
        self.at("4 divided by 100")
        self.play(FadeOut(panel_a.stats_lbl), run_time=0.2)
        self.play(LaggedStart(*[FadeIn(tok, shift=UP * 0.1) for tok in eq_a], lag_ratio=0.26), run_time=2.1)

        # Transform Cell B label into '6 ÷ 200 = 3%' token by token
        eq_b = VGroup(
            M("6", 34, C_SPECK), M(" ÷ ", 34, TEXT), M("200", 34, C_CELL),
            M(" = ", 34, TEXT), M("3%", 38, TEXT),
        ).arrange(RIGHT, buff=0.14).move_to([panel_b.frame_xy.get_center()[0], -2.22, 0])
        eq_b[-1].shift(RIGHT * 0.08)
        self.at("6 divided by 200")
        self.play(FadeOut(panel_b.stats_lbl), run_time=0.2)
        self.play(LaggedStart(*[FadeIn(tok, shift=UP * 0.1) for tok in eq_b], lag_ratio=0.26), run_time=2.1)

        # GOLD outline boxes '4%' beneath Cell A
        pct_box = SurroundingRectangle(eq_a[-1], color=C_GOLD, stroke_width=4.0, buff=0.09, corner_radius=0.1)
        self.play(Create(pct_box), run_time=0.55)
        self.finish()


class S10GradControls(SpokenScene):
    """Graduate: Hex hops up; three matching square real-looking confocal micrograph
    frames side by side: 'stained', 'unstained — pass', and 'unstained — fail'."""

    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        def settings_icons(cx, y):
            las = Polygon([cx - 0.56, y + 0.11, 0], [cx - 0.34, y, 0], [cx - 0.56, y - 0.11, 0],
                          stroke_color=C_LASER, stroke_width=2.0, fill_color=C_LASER, fill_opacity=0.6)
            beam = Line([cx - 0.34, y, 0], [cx - 0.10, y, 0], color=C_LASER, stroke_width=2.4)
            det = RoundedRectangle(corner_radius=0.04, width=0.36, height=0.22,
                                   stroke_color=C_TISSUE, stroke_width=2.0,
                                   fill_color=C_TISSUE, fill_opacity=0.28).move_to([cx + 0.38, y, 0])
            det_dot = Dot([cx + 0.38, y, 0], radius=0.035, color=TEXT)
            g = VGroup(las, beam, det, det_dot)
            for m in g:
                m.layout_ok = True
            return g

        sq = 2.95
        py = -0.58
        xs = [-4.05, 0.0, 4.05]

        # Shared header + identical laser/detector icons above trio
        shared_hdr = T("same settings", size=28, color=TEXT, weight=BOLD).move_to([0.60, 2.25, 0])
        icons = [settings_icons(x, 1.56) for x in xs]

        # LEFT: stained reference micrograph
        xx, yy, teal_st = _branched_cell_fields(res=160, blur=0.0, scale=1.06, seed=19)
        coral_st = _coral_spots_field(xx, yy, [(-0.18, 0.06, 0.064, 1.0), (0.20, -0.08, 0.058, 0.96)])
        img_st = _make_confocal_image(teal_st, coral_st, width=sq, height=sq,
                                      center=(xs[0], py, 0), noise_std=0.032, seed=301)
        fr_st = Rectangle(width=sq, height=sq, stroke_color=C_TISSUE, stroke_width=2.6,
                          fill_opacity=0.0).move_to([xs[0], py, 0])
        lbl_st = T("stained", size=26, color=C_CELL, weight=BOLD).next_to(fr_st, UP, buff=0.14)

        # CENTER: unstained — pass (nearly dark, minimal noise, barest ghost of tissue edge)
        ghost_teal = teal_st * 0.045
        img_pass = _make_confocal_image(ghost_teal, None, width=sq, height=sq,
                                        center=(xs[1], py, 0), bg_rgb=(4, 6, 9),
                                        noise_std=0.022, seed=302)
        img_pass.set_opacity(0.32)
        fr_pass = Rectangle(width=sq, height=sq, stroke_color=C_TISSUE, stroke_width=2.6,
                            fill_opacity=0.0).move_to([xs[1], py, 0])
        lbl_pass = T("unstained — pass", size=24, color=TEXT, weight=BOLD).next_to(fr_pass, UP, buff=0.14)
        cap_pass = T("✓  nearly dark", size=26, color=C_CELL, weight=BOLD).move_to([xs[1], py - sq / 2 - 0.36, 0])

        # RIGHT: unstained — fail (diffuse, uneven hazy tissue-wide autofluorescence, NOT ray cones or dye dots)
        rng = np.random.default_rng(309)
        auto = np.zeros_like(xx)
        for _ in range(14):
            bx = rng.uniform(-0.82, 0.82)
            by = rng.uniform(-0.82, 0.82)
            sx = rng.uniform(0.30, 0.62)
            sy = rng.uniform(0.28, 0.58)
            amp = rng.uniform(0.22, 0.48)
            auto += amp * np.exp(-(((xx - bx) / sx) ** 2 + ((yy - by) / sy) ** 2))
        auto = np.clip(auto / max(float(auto.max()), 1e-6), 0.0, 1.0)
        # Subtle uneven tissue texture with soft edge falloff
        auto = np.clip((0.18 + 0.56 * auto) * _organic_texture(xx, yy, rng, n_blobs=10, scale=0.45), 0.0, 0.68)
        img_fail = _make_confocal_image(teal_st * 0.14, None, autofluo=auto, width=sq, height=sq,
                                        center=(xs[2], py, 0), bg_rgb=(6, 9, 12),
                                        noise_std=0.036, seed=303)
        img_fail.set_opacity(0.0)
        fr_fail = Rectangle(width=sq, height=sq, stroke_color=C_GOLD, stroke_width=3.6,
                            fill_opacity=0.0).move_to([xs[2], py, 0])
        lbl_fail = T("unstained — fail", size=24, color=C_GOLD, weight=BOLD).next_to(fr_fail, UP, buff=0.14)
        cap_fail = T("background signal", size=26, color=C_GOLD, weight=BOLD).move_to([xs[2], py - sq / 2 - 0.36, 0])

        self.add(img_st, fr_st, lbl_st, img_pass, fr_pass, lbl_pass, shared_hdr, *icons)

        # Hop from College to Graduate on first spoken words
        self.at("what could fool")
        badge_hop(self, badge, 3, run_time=0.6)

        self.at("same settings")
        self.play(
            *[ic.animate.scale(1.12) for ic in icons],
            rate_func=there_and_back, run_time=0.65,
        )

        # Reveal center 'unstained — pass'
        self.at("It should look nearly dark")
        self.play(
            img_pass.animate.set_opacity(1.0),
            FadeIn(cap_pass, shift=UP * 0.12),
            run_time=0.75,
        )

        # Reveal right 'unstained — fail' with GOLD warning border
        self.at("If it glows anyway")
        self.play(
            FadeIn(fr_fail), FadeIn(lbl_fail),
            img_fail.animate.set_opacity(1.0),
            run_time=0.85,
        )
        self.at("background signal")
        self.play(FadeIn(cap_fail, shift=UP * 0.12), run_time=0.6)
        self.finish()


class S11GradLimits(SpokenScene):
    """Graduate: one calm, large centered confocal micrograph framed as 'fixed tissue';
    pause/freeze glyph appears; two faint dashed GOLD candidate path arrows curl toward
    the bright inside coral protein with '?' badges."""

    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        sz = 5.15
        cx, cy = 0.25, -0.35
        xx, yy, teal = _branched_cell_fields(res=180, blur=0.0, scale=1.12, seed=19)
        p_in = (0.14, -0.06)
        coral = _coral_spots_field(xx, yy, [(p_in[0], p_in[1], 0.072, 1.0)])
        img = _make_confocal_image(teal, coral, width=sz, height=sz,
                                   center=(cx, cy, 0), noise_std=0.032, seed=401)
        frame = Rectangle(width=sz, height=sz, stroke_color=C_TISSUE, stroke_width=3.2,
                          fill_opacity=0.0).move_to([cx, cy, 0])
        seg = _cell_outline(1.12, (cx, cy, 0), sz)

        self.add(img, frame, seg)

        # Label 'fixed tissue' at top left of the frame
        lbl_fixed = T("fixed tissue", size=24, color=TEXT, weight=BOLD).move_to(
            [cx - sz / 2, cy + sz / 2 + 0.28, 0], aligned_edge=LEFT
        )
        self.at("fixed tissue")
        self.play(FadeIn(lbl_fixed), run_time=0.5)

        # Minimal pause/freeze glyph ('||') and 'single moment' tag at top right
        bar1 = Line([0, -0.12, 0], [0, 0.12, 0], color=C_GOLD, stroke_width=4.0)
        bar2 = Line([0.13, -0.12, 0], [0.13, 0.12, 0], color=C_GOLD, stroke_width=4.0)
        pause_glyph = VGroup(bar1, bar2)
        tag_moment = T("single moment", size=24, color=C_GOLD, weight=BOLD)
        moment_grp = VGroup(pause_glyph, tag_moment).arrange(RIGHT, buff=0.14).move_to(
            [cx + sz / 2, cy + sz / 2 + 0.28, 0], aligned_edge=RIGHT
        )
        for m in (bar1, bar2):
            m.layout_ok = True

        self.at("frozen at a single moment")
        self.play(FadeIn(moment_grp), run_time=0.6)

        # Two faint dashed GOLD candidate path arrows curling toward the bright inside CORAL protein
        target_pt = _norm_to_world(p_in[0], p_in[1], (cx, cy, 0), sz, sz)
        start_ul = target_pt + np.array([-1.50, 1.20, 0.0])
        end_ul = target_pt + np.array([-0.24, 0.20, 0.0])
        path_ul = DashedVMobject(
            CurvedArrow(start_ul, end_ul, angle=-0.38, color=C_GOLD, stroke_width=2.8, tip_length=0.20),
            num_dashes=10,
        )
        path_ul.set_opacity(0.62)
        path_ul.layout_ok = True
        q_ul = chip("?", color=C_GOLD, size=24, pad=0.12, fill_opacity=0.20).move_to(start_ul + UP * 0.26 + LEFT * 0.22)

        start_lr = target_pt + np.array([1.22, -1.08, 0.0])
        end_lr = target_pt + np.array([0.24, -0.20, 0.0])
        path_lr = DashedVMobject(
            CurvedArrow(start_lr, end_lr, angle=-0.38, color=C_GOLD, stroke_width=2.8, tip_length=0.20),
            num_dashes=10,
        )
        path_lr.set_opacity(0.62)
        path_lr.layout_ok = True
        q_lr = chip("?", color=C_GOLD, size=24, pad=0.12, fill_opacity=0.20).move_to(start_lr + DOWN * 0.26 + RIGHT * 0.22)

        self.at("cannot show how that labeled protein arrived")
        self.play(
            FadeIn(path_ul), FadeIn(q_ul),
            FadeIn(path_lr), FadeIn(q_lr),
            run_time=0.95,
        )
        self.play(
            path_ul.animate.set_opacity(0.32), path_lr.animate.set_opacity(0.32),
            q_ul.animate.set_opacity(0.55), q_lr.animate.set_opacity(0.55),
            rate_func=there_and_back, run_time=1.4,
        )
        self.finish()


class S13Close(SpokenScene):
    """Close: corner badge expands to full HopLadder (here=3) while pinhole
    optics animate live at right; four rungs fill on exact cues."""

    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.8, y_bottom=-2.65, spacing=1.50,
                        text_w=5.85, hex_h=0.68, level_size=22, title_size=24, note_size=22)

        app = pinhole_apparatus(center_x=3.85, y_tissue=-1.65, tissue_w=4.3, tissue_h=1.75,
                                y_lens=0.0, y_barrier=1.55, y_det=2.45, gap=0.18)
        sp_mid = Dot([app.x, app.y_tissue, 0], radius=0.10, color=C_SPECK)
        sp_low = Dot([app.x, app.y_tissue - 0.65, 0], radius=0.09, color=C_SPECK).set_opacity(0.65)
        rays_mid, _ = thin_lens_rays(app, y_source=app.y_tissue, x_source=app.x,
                                     n_rays=5, lens_half=0.85, color=C_SPECK, width=3.0, opacity=0.95)
        rays_low, _ = thin_lens_rays(app, y_source=app.y_tissue - 0.65, x_source=app.x,
                                     n_rays=5, lens_half=1.05, color=C_SPECK, width=2.2, opacity=0.42)

        self.play(ReplacementTransform(badge, lad), FadeIn(app), FadeIn(sp_mid), FadeIn(sp_low), run_time=0.85)

        t0 = lad.fill(0, "See one layer more clearly")
        t1 = lad.fill(1, "A pinhole reduces blurry light")
        t2 = lad.fill(2, "Measure depth and relative volume")
        t3 = lad.fill(3, "Controls test what images show")

        self.at("confocal")
        self.play(FadeIn(t0), Create(rays_mid), run_time=0.55)

        self.at("uses")
        self.play(FadeIn(t1), app.det_box.animate.set_fill(C_SPECK, opacity=0.4), run_time=0.55)

        self.at("pinhole")
        self.play(FadeIn(t2), Create(rays_low), run_time=0.55)

        self.at("reduce")
        self.play(FadeIn(t3), run_time=0.55)

        self.finish()


class S14End(EndCard):
    LINE = "Confocal microscopy uses a pinhole to reduce blur and reveal sharp layers inside tissue."
