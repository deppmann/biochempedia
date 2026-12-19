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
    """Grade 7: tissue block slides left, clear sheets stack, overlay mixes,
    GOLD rim selects each layer, and a 3D stack builds beside it."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        tb = tissue_block(center=(0.0, -0.35, 0), width=7.2, height=4.5, cell_scale=1.22, seed=7)
        self.add(badge, tag, tb)

        # Slide hazy block left and shrink slightly
        self.play(tb.animate.scale(0.50).move_to([-4.35, -0.55, 0]), run_time=1.3, rate_func=smooth)

        # Build 4 clear sheets at center with separate teal/coral drawings
        n_sheets = 4
        sy0 = -1.65
        sdy = 0.88
        cx = -0.2
        sheets = VGroup()
        drawings = VGroup()
        for i in range(n_sheets):
            yc = sy0 + i * sdy
            sh = flat_sheet([cx, yc, 0], w=2.75, h=0.92, skew=0.45,
                            stroke_color=C_TISSUE, stroke_width=2.0, fill_opacity=0.07)
            dw = VGroup()
            if i == 0:
                dw.add(Dot([cx - 0.65, yc - 0.08, 0], radius=0.09, color=C_SPECK),
                       Dot([cx + 0.55, yc + 0.12, 0], radius=0.09, color=C_SPECK))
            elif i == 1:
                dw.add(Ellipse(width=1.05, height=0.40, stroke_color=C_CELL, stroke_width=3.5,
                               fill_color=C_CELL, fill_opacity=0.14).move_to([cx - 0.1, yc, 0]))
                dw.add(Dot([cx + 0.15, yc - 0.05, 0], radius=0.08, color=C_SPECK))
            elif i == 2:
                br1 = Line([cx - 0.85, yc + 0.15, 0], [cx - 0.25, yc + 0.02, 0], color=C_CELL, stroke_width=3.5)
                br2 = Line([cx + 0.25, yc - 0.02, 0], [cx + 0.88, yc + 0.18, 0], color=C_CELL, stroke_width=3.5)
                dw.add(br1, br2, Dot([cx - 0.45, yc - 0.12, 0], radius=0.09, color=C_SPECK))
            else:
                dw.add(Dot([cx - 0.25, yc + 0.08, 0], radius=0.09, color=C_SPECK),
                       Dot([cx + 0.72, yc - 0.08, 0], radius=0.09, color=C_SPECK))
            sheets.add(sh)
            drawings.add(dw)

        self.at("Picture a stack")
        self.play(
            LaggedStart(*[FadeIn(VGroup(sheets[i], drawings[i]), shift=UP * 0.2) for i in range(n_sheets)],
                        lag_ratio=0.18),
            run_time=1.8,
        )

        # Top-down tangled overlay inset on 'Looking through them mixes'
        inset_box = RoundedRectangle(corner_radius=0.12, width=2.85, height=2.25,
                                     stroke_color=C_TISSUE, stroke_width=2.6,
                                     fill_color=BG, fill_opacity=0.92).move_to([4.15, -0.35, 0])
        inset_lbl = T("mixed view", size=24, color=TEXT).next_to(inset_box, UP, buff=0.15)
        mixed = VGroup()
        for i in range(n_sheets):
            cp = drawings[i].copy().move_to(inset_box.get_center() + np.array([0, (i - 1.5) * 0.06, 0]))
            cp.set_opacity(0.62)
            mixed.add(cp)
        inset = VGroup(inset_box, inset_lbl, mixed)

        self.at("Looking through them mixes")
        self.play(FadeIn(inset_box), FadeIn(inset_lbl),
                  LaggedStart(*[TransformFromCopy(drawings[i], mixed[i]) for i in range(n_sheets)], lag_ratio=0.1),
                  run_time=1.5)

        # Step GOLD rim sheet by sheet, crisp/bright on selected, dim on others
        gold_rim = flat_sheet([cx, sy0, 0], w=2.75, h=0.92, skew=0.45,
                              stroke_color=C_GOLD, stroke_width=4.8, fill_opacity=0.0)
        self.at("makes one layer clearer")
        self.play(
            FadeIn(gold_rim),
            *[drawings[j].animate.set_opacity(1.0 if j == 0 else 0.22) for j in range(n_sheets)],
            run_time=0.55,
        )
        for i in range(1, n_sheets):
            self.play(
                gold_rim.animate.move_to([cx, sy0 + i * sdy, 0]),
                *[drawings[j].animate.set_opacity(1.0 if j == i else 0.22) for j in range(n_sheets)],
                run_time=0.52,
            )

        # Reconstructed 3D picture replaces the overlay inset on 'build a picture with depth'
        rx, ry = 4.15, -0.35
        recon_lbl = T("3D picture", size=26, color=C_CELL, weight=BOLD).move_to([rx, 1.55, 0])

        # Perspective 3D bounding cube (reconstructed volume, clearly distinct from flat sheets)
        bw, bh, dx, dy = 2.45, 2.35, 0.50, 0.42
        front_rect = Polygon(
            [rx - bw / 2, ry - bh / 2, 0],
            [rx + bw / 2, ry - bh / 2, 0],
            [rx + bw / 2, ry + bh / 2, 0],
            [rx - bw / 2, ry + bh / 2, 0],
            stroke_color=C_TISSUE, stroke_width=2.0, stroke_opacity=0.65,
            fill_color=C_CELL, fill_opacity=0.05,
        )
        back_rect = Polygon(
            [rx - bw / 2 + dx, ry - bh / 2 + dy, 0],
            [rx + bw / 2 + dx, ry - bh / 2 + dy, 0],
            [rx + bw / 2 + dx, ry + bh / 2 + dy, 0],
            [rx - bw / 2 + dx, ry + bh / 2 + dy, 0],
            stroke_color=C_TISSUE, stroke_width=1.4, stroke_opacity=0.35,
            fill_opacity=0.0,
        )
        cube_edges = VGroup(
            back_rect,
            *[Line(front_rect.get_vertices()[k], back_rect.get_vertices()[k],
                   color=C_TISSUE, stroke_width=1.4, stroke_opacity=0.4) for k in range(4)],
            front_rect,
        )
        for m in cube_edges:
            m.layout_ok = True

        # Reconstructed 3D branched cell (depth-shaded back shadow + crisp soma + front branches)
        vol_c = np.array([rx + 0.15, ry - 0.02, 0.0])
        cell_back = branched_cell(center=vol_c + np.array([0.22, 0.18, 0.0]), scale=0.66,
                                  stroke_width=3.0, fill_opacity=0.14)
        set_cell_opacity(cell_back, 0.35)
        cell_front = branched_cell(center=vol_c, scale=0.70, stroke_width=4.2, fill_opacity=0.30)
        # Reconstructed 3D depth rings connecting back & front soma
        soma_mid = Ellipse(width=0.98, height=0.55, stroke_color=C_CELL, stroke_width=2.2,
                           stroke_opacity=0.55, fill_color=C_CELL, fill_opacity=0.18).move_to(
            vol_c + np.array([0.11, 0.09, 0.0])
        )
        recon_cell = VGroup(cell_back, soma_mid, cell_front)

        # Reconstructed CORAL specks positioned in 3D depth (with subtle drop-stems to show depth)
        speck_specs = [
            # (x, y, z_depth_label_offset, radius)
            (vol_c[0] - 0.55, vol_c[1] + 0.85, 0.12, 0.10),   # top layer
            (vol_c[0] + 0.52, vol_c[1] + 0.72, 0.10, 0.095),
            (vol_c[0] + 0.16, vol_c[1] + 0.02, 0.00, 0.105),  # inside cell
            (vol_c[0] - 0.32, vol_c[1] - 0.05, 0.00, 0.095),
            (vol_c[0] - 0.25, vol_c[1] - 0.82, -0.10, 0.095), # bottom layer
            (vol_c[0] + 0.60, vol_c[1] - 0.74, -0.10, 0.09),
        ]
        recon_specks = VGroup()
        stems = VGroup()
        for sx, sy, _, sr in speck_specs:
            d = Dot([sx, sy, 0], radius=sr, color=C_SPECK, stroke_width=1.2, stroke_color=TEXT)
            recon_specks.add(d)
            st = DashedLine([sx, sy - sr, 0], [sx, ry - bh / 2 + 0.18, 0],
                            color=C_SPECK, stroke_width=1.1, stroke_opacity=0.28, dash_length=0.07)
            st.layout_ok = True
            stems.add(st)

        # Clean in-place build (no sliding sheets crossing through the middle stack!)
        self.at("build a picture with depth")
        self.play(FadeOut(inset), FadeIn(recon_lbl), FadeIn(cube_edges), run_time=0.45)
        self.play(
            FadeIn(recon_specks[4:], shift=UP * 0.08),
            FadeIn(stems[4:]),
            run_time=0.35,
        )
        self.play(
            FadeIn(cell_back, shift=UP * 0.08),
            FadeIn(soma_mid, shift=UP * 0.08),
            FadeIn(cell_front, shift=UP * 0.08),
            FadeIn(recon_specks[2:4], shift=UP * 0.08),
            run_time=0.55,
        )
        self.play(
            FadeIn(recon_specks[:2], shift=UP * 0.08),
            FadeIn(stems[:2]),
            run_time=0.35,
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
    """High school: thin-lens rays from in-focus speck pass pinhole to detector;
    rays from above/below specks converge before/after barrier and mostly stop."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        app = pinhole_apparatus(center_x=0.6, y_tissue=-1.85, tissue_w=5.8, tissue_h=2.15,
                                y_lens=-0.05, y_barrier=1.65, y_det=2.65, gap=0.34)
        self.add(badge, tag, app)

        # Specks: in-focus at middle, above focus, below focus (kept near axis so rays stay well inside barrier)
        sp_mid = Dot([app.x, app.y_tissue, 0], radius=0.11, color=C_SPECK)
        sp_top = Dot([app.x - 0.18, app.y_tissue + 0.68, 0], radius=0.10, color=C_SPECK).set_opacity(0.65)
        sp_bot = Dot([app.x + 0.18, app.y_tissue - 0.68, 0], radius=0.10, color=C_SPECK).set_opacity(0.65)
        self.add(sp_mid, sp_top, sp_bot)

        pin_lbl = T("pinhole", size=26, color=TEXT).move_to([app.x + 2.75, app.y_barrier, 0])
        self.at("tiny opening")
        self.play(FadeIn(pin_lbl, shift=LEFT * 0.2), run_time=0.55)

        # In-focus ray bundle passes through pinhole into detector
        rays_mid, _ = thin_lens_rays(app, y_source=app.y_tissue, x_source=app.x,
                                     n_rays=5, lens_half=0.95, color=C_SPECK, width=3.4, opacity=0.95)
        self.at("focus spot")
        self.play(LaggedStart(*[Create(r) for r in rays_mid], lag_ratio=0.06), run_time=1.3)
        self.play(app.det_box.animate.set_fill(C_SPECK, opacity=0.45), run_time=0.5)

        # Shared focus gold rings & dashed line on 'shared focus names confocal'
        r1 = Circle(radius=0.22, color=C_GOLD, stroke_width=3.8).move_to([app.x, app.y_tissue, 0])
        r2 = Circle(radius=0.22, color=C_GOLD, stroke_width=3.8).move_to([app.x, app.y_barrier, 0])
        conf_lbl = T("confocal = same focus", size=26, color=C_GOLD, weight=BOLD).move_to([app.x - 3.65, 0.25, 0])
        conn = DashedLine(r1.get_left(), r2.get_left(), color=C_GOLD, stroke_width=2.8, dash_length=0.12)
        conn.layout_ok = True

        self.at("shared focus")
        self.play(Create(r1), Create(r2), Create(conn), FadeIn(conf_lbl), run_time=0.95)

        # Clear focused rays & rings cleanly so each out-of-focus beam is unmistakable
        self.at("other depths")
        self.play(
            rays_mid.animate.set_stroke(opacity=0.12),
            FadeOut(conf_lbl), FadeOut(conn), FadeOut(r1), FadeOut(r2),
            app.det_box.animate.set_fill(C_SPECK, opacity=0.12),
            run_time=0.40,
        )

        # Beam 1 (below focus): converges BEFORE the barrier, then spreads wide & mostly stops
        rays_bot, _ = thin_lens_rays(app, y_source=app.y_tissue - 0.68, x_source=app.x + 0.18,
                                     n_rays=5, lens_half=0.88, color=C_SPECK, width=3.0, opacity=0.88)
        bot_lbl = T("below: converges early", size=24, color=C_SPECK).move_to([app.x - 3.65, app.y_barrier - 0.55, 0])
        self.play(
            sp_bot.animate.set_opacity(1.0),
            sp_top.animate.set_opacity(0.28),
            LaggedStart(*[Create(r) for r in rays_bot], lag_ratio=0.04),
            FadeIn(bot_lbl),
            run_time=1.35,
        )

        # Clear beam 1 before showing beam 2 (no tangled crossing web!)
        rays_top, _ = thin_lens_rays(app, y_source=app.y_tissue + 0.68, x_source=app.x - 0.18,
                                     n_rays=5, lens_half=0.82, color=C_SPECK, width=3.0, opacity=0.88)
        top_lbl = T("above: not yet converged", size=24, color=C_SPECK).move_to([app.x - 3.65, app.y_barrier - 0.55, 0])
        self.play(
            FadeOut(rays_bot), FadeOut(bot_lbl),
            sp_bot.animate.set_opacity(0.28),
            run_time=0.35,
        )
        self.play(
            sp_top.animate.set_opacity(1.0),
            LaggedStart(*[Create(r) for r in rays_top], lag_ratio=0.04),
            FadeIn(top_lbl),
            run_time=1.35,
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
        self.play(FadeOut(sec_frame), FadeOut(pixels), FadeOut(sec_lbl), run_time=0.3)

        stack_lbl = T("4-slice stack", size=26, color=C_GOLD).move_to([3.95, 1.85, 0])
        slices = VGroup()
        depths = [tb.box.get_top()[1] - 0.55 - i * 0.85 for i in range(4)]
        for i in range(4):
            sl = flat_sheet([3.95, 0.9 - i * 0.72, 0], w=2.7, h=0.68, skew=0.40,
                            stroke_color=C_CELL if i in (1, 2) else C_SPECK,
                            stroke_width=2.8, fill_opacity=0.18,
                            fill_color=C_CELL if i in (1, 2) else C_SPECK)
            slices.add(sl)

        self.play(FadeIn(stack_lbl), run_time=0.25)
        for i, yd in enumerate(depths):
            self.play(
                y_depth.animate.set_value(yd),
                FadeIn(slices[i], shift=DOWN * 0.2),
                run_time=0.42,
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
    """College: Hex hops up; zoom on cell with outer speck above + inner specks;
    flat projection overlaps; GOLD depth line sweeps showing peak brightness;
    3D outline excludes outer speck ('not counted') & highlights inner volume."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        cell = branched_cell(center=(-0.6, -0.55, 0), scale=1.45, stroke_width=4.8, fill_opacity=0.18)
        # Outer speck perched just above upper surface
        sp_out = Dot([-0.35, 1.05, 0], radius=0.13, color=C_SPECK)
        # Inner specks truly inside
        sp_in = VGroup(
            Dot([-0.98, -0.52, 0], radius=0.12, color=C_SPECK),
            Dot([-0.22, -0.68, 0], radius=0.12, color=C_SPECK),
            Dot([-0.52, -0.22, 0], radius=0.12, color=C_SPECK),
        )
        self.add(badge, tag, cell, sp_out, sp_in)

        # Hop from High school to College on FIRST spoken words
        self.at("a spec inside")
        badge_hop(self, badge, 2, run_time=0.6)

        # Flat top-down projection inset flashes outer speck overlapping squarely
        proj_box = RoundedRectangle(corner_radius=0.12, width=2.85, height=2.1,
                                    stroke_color=C_TISSUE, stroke_width=2.6,
                                    fill_color=BG, fill_opacity=0.92).move_to([4.25, 0.25, 0])
        proj_lbl = T("flat view", size=24, color=TEXT).next_to(proj_box, UP, buff=0.14)
        proj_cell = Ellipse(width=1.7, height=1.05, stroke_color=C_CELL, stroke_width=3.2,
                            fill_color=C_CELL, fill_opacity=0.22).move_to(proj_box.get_center())
        proj_dots = VGroup(
            Dot(proj_box.get_center() + np.array([0.12, 0.08, 0]), radius=0.11, color=C_SPECK),
            Dot(proj_box.get_center() + np.array([-0.28, -0.02, 0]), radius=0.10, color=C_SPECK),
            Dot(proj_box.get_center() + np.array([0.36, -0.14, 0]), radius=0.10, color=C_SPECK),
        )
        proj = VGroup(proj_box, proj_lbl, proj_cell, proj_dots)

        self.at("flat image")
        self.play(FadeIn(proj), run_time=0.65)
        self.play(proj_dots[0].animate.scale(1.45), rate_func=there_and_back, run_time=0.85)
        self.play(proj_cell.animate.set_stroke(width=5.0), rate_func=there_and_back, run_time=1.0)

        # GOLD depth indicator sweeps down through slices; each speck peaks in brightness
        y_d = ValueTracker(1.55)
        dline = always_redraw(lambda: DashedLine(
            [-3.45, y_d.get_value(), 0], [2.15, y_d.get_value(), 0],
            color=C_GOLD, stroke_width=3.4, dash_length=0.14,
        ))
        self.at("each spec is brightest")
        self.play(FadeOut(proj), run_time=0.35)
        self.add(dline)

        def update_brightness(m, dt):
            yd = y_d.get_value()
            for sp in (sp_out, *sp_in):
                dist = abs(sp.get_center()[1] - yd)
                op = float(np.clip(1.0 - 0.55 * dist, 0.28, 1.0))
                sp.set_opacity(op)

        drv = Mobject()
        drv.add_updater(update_brightness)
        self.add(drv)
        self.play(y_d.animate.set_value(-1.65), run_time=3.2, rate_func=linear)
        drv.clear_updaters()
        self.remove(dline)
        sp_out.set_opacity(0.35)
        for sp in sp_in:
            sp.set_opacity(1.0)

        # Software outlines cell; outer speck gets 'not counted'; inner specks get GOLD highlight
        outline = SurroundingRectangle(cell.soma, color=C_CELL, stroke_width=3.8, buff=0.22, corner_radius=0.35)
        not_cnt = T("not counted", size=24, color=C_SPECK).next_to(sp_out, RIGHT, buff=0.22)
        self.at("outlines the cell")
        self.play(Create(outline), FadeIn(not_cnt), run_time=0.9)

        hl = VGroup(*[Circle(radius=0.20, stroke_color=C_GOLD, stroke_width=4.0).move_to(sp.get_center())
                      for sp in sp_in])
        vol_lbl = T("speck volume inside", size=26, color=C_GOLD, weight=BOLD).move_to([-0.6, -2.25, 0])
        self.at("measures the spec volume")
        self.play(LaggedStart(*[Create(h) for h in hl], lag_ratio=0.12), FadeIn(vol_lbl), run_time=1.0)
        self.finish()


class S07ColPredict(SpokenScene):
    """College: two volume-scaled TEAL cells (B = 2^(1/3) linear scale of A),
    4 vs 6 equal-sized CORAL blocks, grouped labels, question card."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        # Cell B scaled to 2x volume -> 2^(1/3) ~= 1.26x linear size
        cell_a = simple_volume_cell([-3.1, 0.35, 0], scale=1.0, n_blocks=4, seed=11)
        cell_b = simple_volume_cell([3.0, 0.35, 0], scale=2 ** (1 / 3), n_blocks=6, seed=17)

        self.add(badge, tag)
        self.play(
            FadeIn(cell_a.outer), FadeIn(cell_a.lobe), FadeIn(cell_a[2]),
            FadeIn(cell_b.outer), FadeIn(cell_b.lobe), FadeIn(cell_b[2]),
            run_time=0.9,
        )

        lbl_a = T("Cell A: cell volume 100,\nspeck volume 4", size=24, color=TEXT, line_spacing=0.9).move_to([-3.1, -1.35, 0])
        lbl_b = T("Cell B: cell volume 200,\nspeck volume 6", size=24, color=TEXT, line_spacing=0.9).move_to([3.0, -1.35, 0])

        self.at("Cell A's volume")
        self.play(FadeIn(cell_a.blocks, scale=0.6), FadeIn(lbl_a), run_time=0.85)

        self.at("Cell B's is 200")
        self.play(FadeIn(cell_b.blocks, scale=0.6), FadeIn(lbl_b), run_time=0.85)

        q = question_card("Which has a larger share filled with specks?", y=-2.85, color=C_GOLD, size=28)
        self.at("Which has a larger share")
        self.play(FadeIn(q.question, shift=UP * 0.15), run_time=0.65)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Which has a larger share filled with specks?"
    CARD = {"y": -2.85, "size": 28}
    RING_AT = (5.8, -2.05, 0)
    SECONDS = 4.5

    def backdrop(self):
        cell_a = simple_volume_cell([-3.1, 0.35, 0], scale=1.0, n_blocks=4, seed=11)
        cell_b = simple_volume_cell([3.0, 0.35, 0], scale=2 ** (1 / 3), n_blocks=6, seed=17)
        lbl_a = T("Cell A: cell volume 100,\nspeck volume 4", size=24, color=TEXT, line_spacing=0.9).move_to([-3.1, -1.35, 0])
        lbl_b = T("Cell B: cell volume 200,\nspeck volume 6", size=24, color=TEXT, line_spacing=0.9).move_to([3.0, -1.35, 0])
        return VGroup(scope_tag("schematic"), cell_a, cell_b, lbl_a, lbl_b)


class S09ColRatio(SpokenScene):
    """College: GOLD highlights Cell A; formula writes at top center;
    '4 ÷ 100 = 4%' and '6 ÷ 200 = 3%' build token by token; '4%' gets GOLD outline."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        cell_a = simple_volume_cell([-3.1, 0.25, 0], scale=1.0, n_blocks=4, seed=11)
        cell_b = simple_volume_cell([3.0, 0.25, 0], scale=2 ** (1 / 3), n_blocks=6, seed=17)
        lbl_a = T("Cell A: cell volume 100,\nspeck volume 4", size=24, color=TEXT, line_spacing=0.9).move_to([-3.1, -1.45, 0])
        lbl_b = T("Cell B: cell volume 200,\nspeck volume 6", size=24, color=TEXT, line_spacing=0.9).move_to([3.0, -1.45, 0])
        self.add(badge, tag, cell_a, cell_b, lbl_a, lbl_b)

        # Opening 'Cell A' gets GOLD outline
        a_ring = SurroundingRectangle(VGroup(cell_a.outer, cell_a.lobe), color=C_GOLD,
                                      stroke_width=4.5, buff=0.18, corner_radius=0.35)
        self.at("Cell A")
        self.play(Create(a_ring), run_time=0.6)

        # Formula writes across top center
        formula = T("speck volume ÷ cell volume", size=30, color=C_GOLD, weight=BOLD).move_to([0.65, 2.35, 0])
        self.at("divide spec volume")
        self.play(Write(formula), run_time=1.0)

        # Build '4 ÷ 100 = 4%' token by token under Cell A
        eq_a = VGroup(M("4", 34, C_SPECK), M(" ÷ ", 34, TEXT), M("100", 34, C_CELL),
                      M(" = ", 34, TEXT), M("4%", 38, C_GOLD)).arrange(RIGHT, buff=0.14).move_to([-3.1, -1.45, 0])
        eq_a[-1].shift(RIGHT * 0.08)
        self.at("Four divided by")
        self.play(FadeOut(lbl_a), run_time=0.2)
        self.play(LaggedStart(*[FadeIn(tok, shift=UP * 0.1) for tok in eq_a], lag_ratio=0.26), run_time=2.2)

        # Build '6 ÷ 200 = 3%' token by token under Cell B
        eq_b = VGroup(M("6", 34, C_SPECK), M(" ÷ ", 34, TEXT), M("200", 34, C_CELL),
                      M(" = ", 34, TEXT), M("3%", 38, TEXT)).arrange(RIGHT, buff=0.14).move_to([3.0, -1.45, 0])
        eq_b[-1].shift(RIGHT * 0.08)
        self.at("Six divided by")
        self.play(FadeOut(lbl_b), run_time=0.2)
        self.play(LaggedStart(*[FadeIn(tok, shift=UP * 0.1) for tok in eq_b], lag_ratio=0.26), run_time=2.2)

        # GOLD outline around 4%
        pct_box = SurroundingRectangle(eq_a[-1], color=C_GOLD, stroke_width=4.0, buff=0.09, corner_radius=0.1)
        self.play(Create(pct_box), run_time=0.55)
        self.finish()


class S10GradControls(SpokenScene):
    """Graduate: Hex hops up; unstained GRAY tissue shows nearly dark (check),
    then uneven tissue background signal glows with warning tag."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        # Helper: small identical laser + detector icon pair placed under each panel
        def settings_icons(cx, y):
            las = Polygon([cx - 0.68, y + 0.14, 0], [cx - 0.42, y, 0], [cx - 0.68, y - 0.14, 0],
                          stroke_color=C_LASER, stroke_width=2.0, fill_color=C_LASER, fill_opacity=0.55)
            beam = Line([cx - 0.42, y, 0], [cx - 0.16, y, 0], color=C_LASER, stroke_width=2.6)
            det = RoundedRectangle(corner_radius=0.04, width=0.40, height=0.26,
                                   stroke_color=C_TISSUE, stroke_width=2.0,
                                   fill_color=C_TISSUE, fill_opacity=0.28).move_to([cx + 0.45, y, 0])
            det_dot = Dot([cx + 0.45, y, 0], radius=0.04, color=TEXT)
            g = VGroup(las, beam, det, det_dot)
            for m in g:
                m.layout_ok = True
            return g

        # Three side-by-side schematic panels: stained reference, unstained (expected), background signal
        pw, ph = 3.55, 2.75
        py = -0.35
        x_ref, x_l, x_r = -4.05, 0.0, 4.05

        panel_ref = RoundedRectangle(corner_radius=0.14, width=pw, height=ph,
                                     stroke_color=C_TISSUE, stroke_width=2.8,
                                     fill_color=C_TISSUE, fill_opacity=0.08).move_to([x_ref, py, 0])
        ref_cell = branched_cell([x_ref, py, 0], scale=0.68, stroke_width=3.2, fill_opacity=0.20)
        ref_dots = VGroup(
            Dot([x_ref - 0.35, py + 0.12, 0], radius=0.075, color=C_SPECK),
            Dot([x_ref + 0.25, py - 0.18, 0], radius=0.075, color=C_SPECK),
            Dot([x_ref + 0.62, py + 0.45, 0], radius=0.07, color=C_SPECK),
        )
        lbl_ref = T("stained sample", size=24, color=C_CELL, weight=BOLD).next_to(panel_ref, UP, buff=0.16)
        icons_ref = settings_icons(x_ref, py - ph / 2 - 0.36)

        panel_l = RoundedRectangle(corner_radius=0.14, width=pw, height=ph,
                                   stroke_color=C_TISSUE, stroke_width=2.8,
                                   fill_color=C_TISSUE, fill_opacity=0.08).move_to([x_l, py, 0])
        lbl_l = T("unstained (expected)", size=24, color=TEXT).next_to(panel_l, UP, buff=0.16)
        icons_l = settings_icons(x_l, py - ph / 2 - 0.36)

        panel_r = RoundedRectangle(corner_radius=0.14, width=pw, height=ph,
                                   stroke_color=C_TISSUE, stroke_width=2.8,
                                   fill_color=C_TISSUE, fill_opacity=0.08).move_to([x_r, py, 0])
        lbl_r = T("background signal", size=24, color=C_WARN, weight=BOLD).next_to(panel_r, UP, buff=0.16)
        icons_r = settings_icons(x_r, py - ph / 2 - 0.36)

        # Identical settings caption centered beneath all icon pairs
        settings_lbl = T("same imaging settings  (laser + detector)", size=24, color=TEXT).move_to([0.0, -2.72, 0])
        self.add(badge, tag, panel_ref, ref_cell, ref_dots, lbl_ref, icons_ref,
                 panel_l, lbl_l, icons_l, settings_lbl)

        # Hop from College to Graduate on FIRST spoken words
        self.at("what could fool")
        badge_hop(self, badge, 3, run_time=0.6)

        # Nearly dark with check mark
        check = T("✓  nearly dark", size=26, color=C_OK, weight=BOLD).move_to(panel_l.get_center())
        self.at("nearly dark")
        self.play(FadeIn(check, scale=0.85), run_time=0.65)

        # Smooth, diffuse, uneven autofluorescence glow (continuous Gaussian field via ImageMobject, NO hard circles!)
        iw, ih = 220, 170
        gx = np.linspace(-pw / 2, pw / 2, iw)[None, :]
        gy = np.linspace(ph / 2, -ph / 2, ih)[:, None]
        rng = np.random.default_rng(23)
        field = np.zeros((ih, iw), dtype=float)
        for _ in range(10):
            bx = rng.uniform(-0.95, 0.95)
            by = rng.uniform(-0.62, 0.62)
            sx = rng.uniform(0.45, 0.85)
            sy = rng.uniform(0.38, 0.72)
            amp = rng.uniform(0.28, 0.55)
            field += amp * np.exp(-(((gx - bx) / sx) ** 2 + ((gy - by) / sy) ** 2))
        field = np.clip(field / np.maximum(field.max(), 1e-6), 0.0, 1.0) ** 1.15
        # Soft fade to zero at panel borders
        ex = np.clip(1.0 - np.maximum(0.0, (np.abs(gx) / (pw / 2) - 0.72) / 0.28), 0.0, 1.0)
        ey = np.clip(1.0 - np.maximum(0.0, (np.abs(gy) / (ph / 2) - 0.72) / 0.28), 0.0, 1.0)
        alpha = np.clip(field * ex * ey * 0.78, 0.0, 0.78)

        glow_arr = np.zeros((ih, iw, 4), dtype=np.uint8)
        glow_arr[..., 0] = 0xC8
        glow_arr[..., 1] = 0xD0
        glow_arr[..., 2] = 0xDC
        glow_arr[..., 3] = np.clip(alpha * 255, 0, 255).astype(np.uint8)

        bg_glow_img = ImageMobject(glow_arr)
        bg_glow_img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["linear"])
        bg_glow_img.scale_to_fit_width(pw - 0.10)
        bg_glow_img.move_to(panel_r.get_center())
        bg_glow_img.set_opacity(0.0)
        bg_glow_img.layout_ok = True

        warn_lbl = T("! not all signal is dye", size=22, color=C_WARN, weight=BOLD)
        warn_box = RoundedRectangle(corner_radius=0.12, width=warn_lbl.width + 0.36, height=warn_lbl.height + 0.28,
                                    stroke_color=C_WARN, stroke_width=2.5,
                                    fill_color=BG, fill_opacity=0.92).move_to(panel_r.get_center())
        warn_tag = VGroup(warn_box, warn_lbl.move_to(warn_box))

        self.at("extra glow")
        self.play(FadeIn(panel_r), FadeIn(lbl_r), FadeIn(icons_r), run_time=0.45)
        self.add(bg_glow_img)
        self.play(bg_glow_img.animate.set_opacity(1.0), run_time=1.2, rate_func=smooth)
        self.play(FadeIn(warn_tag, scale=0.85), run_time=0.5)
        self.finish()


class S10bGradAcid(SpokenScene):
    """Graduate: TEAL cell with PURPLE acidic compartment; dashed unlit CORAL
    specks; speck inside compartment brightens; dark inner speck gets GOLD ring."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        cell = branched_cell(center=(0.2, -0.45, 0), scale=1.55, stroke_width=4.8, fill_opacity=0.16)
        comp = Circle(radius=0.62, stroke_color=C_ACID, stroke_width=4.8,
                      fill_color=C_ACID, fill_opacity=0.12).move_to([-0.25, -0.42, 0])
        comp_lbl = T("acidic compartment", size=24, color=C_ACID).next_to(comp, DOWN, buff=0.58)
        self.add(badge, tag, cell, comp, comp_lbl)

        # Dashed CORAL outlines (unlit, emit no light)
        sp_acid = DashedVMobject(Circle(radius=0.16, stroke_color=C_SPECK, stroke_width=3.2), num_dashes=10).move_to(comp.get_center())
        sp_dark_in = DashedVMobject(Circle(radius=0.16, stroke_color=C_SPECK, stroke_width=3.2), num_dashes=10).move_to([0.92, -0.35, 0])
        sp_out = DashedVMobject(Circle(radius=0.16, stroke_color=C_SPECK, stroke_width=3.2), num_dashes=10).move_to([3.45, 0.72, 0])
        out_lbl = T("outside", size=24, color=C_TISSUE).next_to(sp_out, RIGHT, buff=0.18)

        self.at("brightens")
        self.play(FadeIn(sp_acid), FadeIn(sp_dark_in), FadeIn(sp_out), FadeIn(out_lbl), run_time=0.8)

        # Speck inside PURPLE compartment lights up solid bright coral
        lit_acid = Dot(comp.get_center(), radius=0.18, color=C_SPECK, stroke_color=C_GOLD, stroke_width=3.0)
        lit_lbl = T("bright in acid", size=24, color=C_SPECK).next_to(comp, UP, buff=0.62)
        self.at("Bright specks")
        self.play(Transform(sp_acid, lit_acid), FadeIn(lit_lbl), run_time=1.8)

        # Dark speck inside cell gets GOLD ring + 'uptake uncertain'
        u_ring = Circle(radius=0.30, stroke_color=C_GOLD, stroke_width=4.0).move_to(sp_dark_in.get_center())
        u_lbl = T("uptake uncertain", size=24, color=C_GOLD, weight=BOLD).next_to(u_ring, RIGHT, buff=0.28)
        self.at("Dark specks")
        self.play(Create(u_ring), FadeIn(u_lbl), run_time=1.2)
        self.finish()


class S11GradLimits(SpokenScene):
    """Graduate: fixed-tissue snapshot with '?' beside inner speck; zoom to
    cell edge showing finite GOLD depth band over soft TEAL edge + speck."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        snap_frame = RoundedRectangle(corner_radius=0.16, width=7.2, height=4.35,
                                      stroke_color=C_TISSUE, stroke_width=3.2,
                                      fill_color=BG, fill_opacity=0.0).move_to([0.4, -0.35, 0])
        snap_lbl = T("fixed tissue", size=26, color=TEXT, weight=BOLD).next_to(snap_frame, UP, buff=0.15)
        cell = branched_cell(center=(0.4, -0.35, 0), scale=1.35, stroke_width=4.8, fill_opacity=0.18)
        sp_in = Dot([0.75, -0.28, 0], radius=0.13, color=C_SPECK)
        self.add(badge, tag, snap_frame, snap_lbl, cell, sp_in)

        q_mark = T("?", size=42, color=C_GOLD, weight=BOLD).move_to([1.15, 0.85, 0])
        arr_lbl = T("cannot show arrival", size=26, color=C_GOLD).move_to([0.4, -2.05, 0])
        self.at("cannot show")
        self.play(FadeIn(q_mark, scale=0.7), FadeIn(arr_lbl), run_time=0.75)

        # Zoom to cell edge: soft finite-width TEAL boundary + finite GOLD depth band (simultaneous transition, no blank frame!)
        edge_group = VGroup()
        for w, op in ((34, 0.14), (20, 0.25), (10, 0.55)):
            ln = Line([0.4, -1.75, 0], [0.4, 1.3, 0], color=C_CELL, stroke_width=w, stroke_opacity=op)
            ln.layout_ok = True
            edge_group.add(ln)
        in_lbl = T("inside cell", size=24, color=C_CELL).move_to([-1.25, 1.00, 0])
        out_lbl = T("outside cell", size=24, color=C_TISSUE).move_to([2.15, 1.00, 0])

        band_y = ValueTracker(-0.25)
        band = always_redraw(lambda: Rectangle(
            width=6.6, height=1.15,
            stroke_color=C_GOLD, stroke_width=3.0,
            fill_color=C_GOLD, fill_opacity=0.14,
        ).move_to([0.4, band_y.get_value(), 0]))
        edge_sp = Dot([0.4, -0.25, 0], radius=0.22, color=C_SPECK)
        edge_lbl = T("inside uncertain", size=26, color=C_GOLD, weight=BOLD).move_to([0.4, -2.12, 0])

        self.at("Sections have thickness")
        # Clear old beat completely first so '?' never overlaps 'outside cell'
        self.play(FadeOut(q_mark), FadeOut(arr_lbl), FadeOut(cell), FadeOut(sp_in), run_time=0.35)
        self.play(FadeIn(edge_group), FadeIn(in_lbl), FadeIn(out_lbl), FadeIn(edge_sp), run_time=0.45)
        self.add(band)
        self.play(band_y.animate.set_value(0.10), run_time=1.4, rate_func=smooth)
        self.at("hard to place")
        self.play(FadeIn(edge_lbl), band_y.animate.set_value(-0.42), run_time=1.5, rate_func=smooth)
        self.finish()


class S12GradEnabled(SpokenScene):
    """Graduate: three small labeled schematic objects pop in one per clause."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # 1. Thin neuron branch with two marked sites
        nb_line = VMobject(stroke_color=C_CELL, stroke_width=4.5, fill_opacity=0)
        nb_line.set_points_smoothly([[-5.2, 0.15, 0], [-4.5, 0.55, 0], [-3.8, -0.05, 0], [-3.1, 0.35, 0]])
        nb_s1 = Circle(radius=0.18, stroke_color=C_GOLD, stroke_width=3.5).move_to([-4.5, 0.55, 0])
        nb_s2 = Circle(radius=0.18, stroke_color=C_GOLD, stroke_width=3.5).move_to([-3.8, -0.05, 0])
        nb_obj = VGroup(nb_line, nb_s1, nb_s2)
        nb_lbl = T("targeted stimulation", size=26, color=C_CELL, weight=BOLD).move_to([-4.1, -1.25, 0])

        # 2. Reconstructed cell containing coral cargo
        up_obj = simple_volume_cell([0.0, 0.25, 0], scale=0.82, n_blocks=3, seed=5)
        up_lbl = T("uptake measurements", size=26, color=C_SPECK, weight=BOLD).move_to([0.0, -1.25, 0])

        # 3. Vessel segment with dotted cell junctions
        v_top = Line([2.9, 0.65, 0], [5.4, 0.65, 0], color=C_TISSUE, stroke_width=4.0)
        v_bot = Line([2.9, -0.15, 0], [5.4, -0.15, 0], color=C_TISSUE, stroke_width=4.0)
        j1 = DashedLine([3.7, -0.15, 0], [3.7, 0.65, 0], color=C_GOLD, stroke_width=3.5, dash_length=0.1)
        j2 = DashedLine([4.6, -0.15, 0], [4.6, 0.65, 0], color=C_GOLD, stroke_width=3.5, dash_length=0.1)
        v_obj = VGroup(v_top, v_bot, j1, j2)
        v_lbl = T("vessel junctions", size=26, color=C_GOLD, weight=BOLD).move_to([4.15, -1.25, 0])

        # Start first icon faintly drawing immediately so frame 0 isn't empty
        self.play(Create(nb_line), run_time=0.9)
        self.at("also enabled")
        self.play(Create(nb_s1), Create(nb_s2), FadeIn(nb_lbl), run_time=0.8)

        self.at("uptake measurements")
        self.play(FadeIn(up_obj, scale=0.85), FadeIn(up_lbl), run_time=0.85)

        self.at("vessel junctions")
        self.play(Create(v_top), Create(v_bot), Create(j1), Create(j2), FadeIn(v_lbl), run_time=0.85)

        self.play(nb_s1.animate.scale(1.25), nb_s2.animate.scale(1.25),
                  rate_func=there_and_back, run_time=0.75)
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
                                y_lens=0.0, y_barrier=1.55, y_det=2.45, gap=0.30)
        sp_mid = Dot([app.x, app.y_tissue, 0], radius=0.10, color=C_SPECK)
        sp_top = Dot([app.x - 0.45, app.y_tissue + 0.58, 0], radius=0.09, color=C_SPECK).set_opacity(0.65)
        rays_mid, _ = thin_lens_rays(app, y_source=app.y_tissue, x_source=app.x,
                                     n_rays=5, lens_half=0.85, color=C_SPECK, width=3.0, opacity=0.95)
        rays_top, _ = thin_lens_rays(app, y_source=app.y_tissue + 0.58, x_source=app.x - 0.45,
                                     n_rays=3, lens_half=0.80, color=C_SPECK, width=2.4, opacity=0.6)

        self.play(ReplacementTransform(badge, lad), FadeIn(app), FadeIn(sp_mid), FadeIn(sp_top), run_time=0.85)

        t0 = lad.fill(0, "See one layer more clearly")
        t1 = lad.fill(1, "A pinhole reduces blurry light")
        t2 = lad.fill(2, "Measure depth and relative volume")
        t3 = lad.fill(3, "Controls test what images show")

        self.at("confocal")
        self.play(FadeIn(t0), Create(rays_mid), run_time=0.55)

        self.at("uses")
        self.play(FadeIn(t1), app.det_box.animate.set_fill(C_SPECK, opacity=0.4), run_time=0.55)

        self.at("pinhole")
        self.play(FadeIn(t2), Create(rays_top), run_time=0.55)

        self.at("reduce")
        self.play(FadeIn(t3), run_time=0.55)

        self.finish()


class S14End(EndCard):
    LINE = "Confocal microscopy uses a pinhole to reduce blur and reveal sharp layers inside tissue."
