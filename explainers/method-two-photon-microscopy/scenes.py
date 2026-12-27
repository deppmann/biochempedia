# COLOUR MAP (one colour per concept for the whole film)
#   TISSUE_FILL / TISSUE_EDGE : SLATE-BLUE (#2B4257 / #567B9C) — intact living tissue block
#   VISIBLE                   : CYAN (#3FB8C0) — ordinary visible light (shorter wave, scatters)
#   IR                        : CRIMSON (#E05263) — infrared laser beam & photons (longer wave)
#   FLUOR                     : GREEN (#4ADE80) — fluorescent dye, fluorescence glow, signal traces
#   CELL_A                    : GOLD (#D4A843) — Cell A tag/trace (higher baseline), rung highlight, Hex
#   CELL_B                    : PURPLE (#B07CFF) — Cell B tag/trace (lower baseline)
#   BG_LIGHT                  : GRAY (#94A3B8) — background light / unwanted haze / background floor
#   TEXT                      : near-white — subject labels, formulas, titles
#   GREY                      : muted neutral — axis lines, ticks, scope tags
#
# ONE WORLD CARRIED ACROSS SCENES:
#   A schematic cross-section of a thick SLATE-BLUE block of intact living tissue containing
#   anchored layered cells. It transforms into magnifying/objective focusing (s02), splits for
#   visible-vs-infrared comparison (s03), fills with streaming crimson photons (s04), shrinks
#   left to feed application icons (s05), sits beside live ΔF/F0 traces for Cells A & B (s06–s09),
#   becomes control panels (s10), wide-field noisy scans & electrical probe (s11), enabled map
#   icons (s12), and sweeps cleanly beside the full HopLadder (s13).
#
# SCENE-BY-SCENE MOTION (what changes & what it is computed from):
#   s00_g7_hook       : CYAN light rays propagate into tissue and scatter by a seeded random walk
#                       in the upper layer, building a hazy cloud while hiding the deep cell.
#   s01_title         : Standard TitleCard (LESSON="Methods Library", TITLE from script.json).
#   s02_g7_focus      : Parallel rays focus through a magnifying glass, morph into an objective lens
#                       with a single CRIMSON hyperbolic beam waist w(z), then sweep across deep cells
#                       lighting a 2D pixel map wherever the focal waist passes over a cell mask.
#   s03_hs_infrared   : Zoom ring enlarges one deep cell with dye dots & absorb/emit arrows; tissue
#                       splits into left CYAN short-wave sin(kx) ray scattering sideways vs right
#                       CRIMSON long-wave sin(kx/2) ray penetrating deep; energy bars scale to E ∝ 1/λ.
#   s04_hs_paired     : CRIMSON photons stream along the hyperbolic cone density n(z) ∝ 1/w(z)²;
#                       inset energy meter nudges to 0.5 and decays on a lone hit, then jumps to 1.0
#                       and bursts GREEN on two simultaneous hits; only the waist gets paired hits.
#   s05_hs_uses       : Deep scanned plane shrinks left; three small schematic patches pop in per clause
#                       with moving GREEN elements (branching neuron pulse, crawling immune cells,
#                       expanding tumor cluster).
#   s06_col_readout   : Live Cell A (GOLD) and Cell B (PURPLE) brightness trace draws in time; a GRAY
#                       background floor drops out and shifts F & F0 down together; formula builds;
#                       laser-power slider scales F & F0 proportionally while computed ΔF/F0 holds constant.
#   s07_col_predict   : Computed Cell A (20→30) and Cell B (8→16) traces draw live over time as the
#                       two tissue cells brighten proportionally; question card appears.
#   s08_pause         : PredictPause holding cells, both traces, formula, and question for 4.5 s.
#   s09_col_answer    : Computed arithmetic builds (10/20=0.5, 8/8=1, 2× larger); y-axis smoothly
#                       interpolates from raw background-removed brightness to ΔF/F0 so B towers 2× over A.
#   s10_grad_controls : Unlabeled tissue panel develops rising GRAY background haze; sharp-pattern
#                       panel blurs via Gaussian convolution of band intensities; extra-dye inset shows
#                       GREEN dye dots latching onto pale signal dots while response curve flattens/stretches.
#   s11_grad_limits   : Fixed-clock scan box expands so dwell time falls and Poisson shot noise (seeded)
#                       grows on the GREEN trace until the bump disappears; coarse frame ticks smear a
#                       fast spike; pipette records crisp direct spike ticks above the slower glow curve.
#   s12_grad_enabled  : Deep plane shifts left; three small schematic icons pop in per clause (color-banded
#                       brain layout grid, clustered retinal scatter, GREEN activity dots onto B&W wiring).
#   s13_close         : Mini corner badge morphs into the full HopLadder at left (here=3), filling rungs
#                       on cues while the CRIMSON cone cleanly sweeps deep cells at right.
#   s14_end           : Standard EndCard with verbatim endLine from script.json.

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film colour map
TISSUE_FILL = "#2B4257"
TISSUE_EDGE = "#567B9C"
CELL_DARK = "#1E3040"
VISIBLE = "#3FB8C0"       # cyan
IR = "#E05263"            # crimson
FLUOR = "#4ADE80"         # green
CELL_A = GOLD             # gold (#D4A843)
CELL_B = "#B07CFF"        # purple
BG_LIGHT = "#94A3B8"      # gray

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Shared helpers
def level_badge(level_index, x=-5.88, y_bottom=1.96, spacing=0.36):
    """Mini HopLadder in the top-left safe box (x -6.3..-3.6, y 1.7..3.5).
    Returns a VGroup with attributes: .hex, .gold, .label, .rung_y(i), .stand(i), .label_pos."""
    half = 0.21
    top = y_bottom + 3 * spacing
    rails = VGroup(
        Line([x - half, y_bottom - 0.10, 0], [x - half, top + 0.22, 0], color=TEXT, stroke_width=2.8),
        Line([x + half, y_bottom - 0.10, 0], [x + half, top + 0.22, 0], color=TEXT, stroke_width=2.8),
    )
    rungs = VGroup(*[
        Line([x - half, y_bottom + i * spacing, 0], [x + half, y_bottom + i * spacing, 0],
             color=TEXT, stroke_width=3.6)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    def rung_y(i):
        return y_bottom + i * spacing

    gold = Line([x - half * 0.85, rung_y(level_index), 0], [x + half * 0.85, rung_y(level_index), 0],
                color=GOLD, stroke_width=4.0)
    gold.layout_ok = True
    hexm = hex_mascot(0.36)
    hexm.layout_ok = True

    def stand(i):
        return np.array([x, rung_y(i) + hexm.height / 2 + 0.03, 0.0])

    hexm.move_to(stand(level_index))
    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label_pos = np.array([x + half + 0.24, (y_bottom + top) / 2, 0.0])
    label.move_to(label_pos, aligned_edge=LEFT)
    label.layout_ok = True

    badge = VGroup(rails, rungs, gold, hexm, label)
    badge.rails, badge.rungs, badge.gold, badge.hex, badge.label = rails, rungs, gold, hexm, label
    badge.rung_y = rung_y
    badge.stand = stand
    badge.label_left = label_pos
    badge.level_index = level_index
    badge.layout_ok = True
    return badge


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hex hops up one rung on the badge, gold moves up, level name swaps, quick 1.18x pulse once."""
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to(badge.label_left, aligned_edge=LEFT)
    new_label.layout_ok = True

    ladder_part = VGroup(badge.rails, badge.rungs, badge.gold, badge.hex)
    scene.play(
        badge.hex.animate(path_arc=-0.95).move_to(badge.stand(new_level)),
        badge.gold.animate.move_to([badge.gold.get_center()[0], badge.rung_y(new_level), 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = new_level
    scene.play(ladder_part.animate.scale(1.15), rate_func=there_and_back, run_time=0.22)


def make_tissue_block(center=(0.0, -0.45, 0.0), w=9.2, h=4.8, show_cells=True, deep_highlight=False,
                      seed=7):
    """Build the carried SLATE-BLUE cross-section of living tissue with anchored layered cells."""
    cx, cy, _ = center
    rect = RoundedRectangle(
        corner_radius=0.18, width=w, height=h,
        fill_color=TISSUE_FILL, fill_opacity=0.88,
        stroke_color=TISSUE_EDGE, stroke_width=3.2
    ).move_to([cx, cy, 0.0])
    top_y = cy + h / 2
    bot_y = cy - h / 2
    # subtle tissue layer lines (depth cues)
    layers = VGroup()
    for frac in (0.28, 0.56, 0.80):
        ly = top_y - frac * h
        ln = Line([cx - w / 2 + 0.08, ly, 0], [cx + w / 2 - 0.08, ly, 0],
                  color=TISSUE_EDGE, stroke_width=1.4, stroke_opacity=0.35)
        ln.layout_ok = True
        layers.add(ln)
    cells = VGroup()
    deep_cell = None
    if show_cells:
        rng = np.random.default_rng(seed)
        row_fracs = [0.16, 0.38, 0.59, 0.78]
        for r_idx, rf in enumerate(row_fracs):
            ry = top_y - rf * h
            ncols = 5 if r_idx < 3 else 4
            for c_idx in range(ncols):
                fx = (c_idx + 0.5) / ncols
                rx = cx - w / 2 + 0.45 + fx * (w - 0.9) + rng.uniform(-0.18, 0.18)
                ry_j = ry + rng.uniform(-0.10, 0.10)
                cw = rng.uniform(0.68, 0.92) * (w / 9.2)
                ch = rng.uniform(0.38, 0.52) * (h / 4.8)
                is_deep_target = (r_idx == 3 and c_idx == ncols // 2)
                cell = Ellipse(
                    width=cw, height=ch,
                    fill_color=CELL_DARK, fill_opacity=0.72,
                    stroke_color=TISSUE_EDGE, stroke_width=1.8 if not (is_deep_target and deep_highlight) else 3.0
                ).move_to([rx, ry_j, 0.0])
                cell.layout_ok = True
                cells.add(cell)
                if is_deep_target:
                    deep_cell = cell
    g = VGroup(rect, layers, cells)
    g.rect, g.layers, g.cells, g.deep_cell = rect, layers, cells, deep_cell
    g.top_y, g.bot_y, g.cx, g.cy, g.w, g.h = top_y, bot_y, cx, cy, w, h
    return g


def hyperbolic_cone_polygon(x_focus, y_focus, y_top, y_bot, w0=0.10, z_r=0.58, color=IR, opacity=0.26, n=28):
    """Single laser cone polygon with physical Gaussian-beam hyperbolic waist w(z) = w0 * sqrt(1 + ((z-z0)/z_r)^2)."""
    zs_down = np.linspace(y_top, y_bot, n)
    zs_up = zs_down[::-1]
    left_pts = [[x_focus - w0 * np.sqrt(1.0 + ((z - y_focus) / z_r) ** 2), z, 0.0] for z in zs_down]
    right_pts = [[x_focus + w0 * np.sqrt(1.0 + ((z - y_focus) / z_r) ** 2), z, 0.0] for z in zs_up]
    poly = Polygon(*(left_pts + right_pts), fill_color=color, fill_opacity=opacity, stroke_color=color,
                   stroke_width=1.8, stroke_opacity=0.75)
    poly.layout_ok = True
    return poly


def beam_half_width(z, z_focus, w0=0.10, z_r=0.58):
    return w0 * np.sqrt(1.0 + ((z - z_focus) / z_r) ** 2)


def make_objective_lens(center, width=2.4, height=0.55):
    """Clean schematic microscope objective lens trapezoid + curved lower glass element."""
    cx, cy, _ = center
    body = Polygon(
        [cx - width * 0.56, cy + height * 0.85, 0],
        [cx + width * 0.56, cy + height * 0.85, 0],
        [cx + width * 0.36, cy - height * 0.25, 0],
        [cx - width * 0.36, cy - height * 0.25, 0],
        fill_color="#3B4D61", fill_opacity=0.95, stroke_color=TEXT, stroke_width=2.6
    )
    glass = ArcBetweenPoints(
        [cx - width * 0.32, cy - height * 0.25, 0],
        [cx + width * 0.32, cy - height * 0.25, 0],
        angle=0.55, stroke_color=TEXT, stroke_width=2.8, fill_color=VISIBLE, fill_opacity=0.22
    )
    return VGroup(body, glass)


# ------------------------------------------------------------------ Procedural two-photon image tiles
def _calcium_shape(x, t0=3.4, tau_rise=0.22, tau_decay=1.55):
    """Realistic brisk-rise, slower-exponential-decay calcium transient shape, peak normalized to 1."""
    dt = np.maximum(0.0, x - t0)
    raw = (1.0 - np.exp(-dt / tau_rise)) * np.exp(-dt / tau_decay)
    peak_dt = tau_rise * np.log(1.0 + tau_decay / tau_rise)
    peak = (1.0 - np.exp(-peak_dt / tau_rise)) * np.exp(-peak_dt / tau_decay)
    return raw / max(1e-6, peak)


def make_tp_tile_data(w_px=340, h_px=220, cells=None, n_cells=0, seed=501, noise_std=9.0,
                      neuropil=20.0, bg_level=8.0, min_r=5.5, max_r=9.5, pack_margin=0.05):
    """Generate authentic procedural two-photon microscopy uint8 RGB image + cell metadata.
    Each cell is an irregular GREEN cytoplasmic ring (donut) surrounding a darker round nucleus."""
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:h_px, 0:w_px].astype(np.float32)

    field = np.full((h_px, w_px), bg_level, dtype=np.float32)
    if neuropil > 0:
        for _ in range(10):
            kx = rng.uniform(0.008, 0.032) * (1 if rng.random() > 0.5 else -1)
            ky = rng.uniform(0.008, 0.032) * (1 if rng.random() > 0.5 else -1)
            ph = rng.uniform(0, 2 * np.pi)
            field += (neuropil / 10.0) * (0.5 + 0.5 * np.sin(kx * xx + ky * yy + ph))

    cell_list = []
    if cells is not None:
        cell_list = list(cells)
    elif n_cells > 0:
        attempts = 0
        max_attempts = n_cells * 35
        mx = pack_margin * w_px
        my = pack_margin * h_px
        while len(cell_list) < n_cells and attempts < max_attempts:
            attempts += 1
            cx = rng.uniform(mx, w_px - mx)
            cy = rng.uniform(my, h_px - my)
            r = rng.uniform(min_r, max_r)
            ok = True
            for c in cell_list:
                min_dist = (r + c["r"]) * 1.15
                if (cx - c["cx"]) ** 2 + (cy - c["cy"]) ** 2 < min_dist ** 2:
                    ok = False
                    break
            if ok:
                cell_list.append({
                    "cx": float(cx),
                    "cy": float(cy),
                    "r": float(r),
                    "inner": float(rng.uniform(0.42, 0.56)),
                    "bright": float(rng.uniform(78.0, 158.0)),
                    "aspect": float(rng.uniform(0.84, 1.16)),
                    "angle": float(rng.uniform(0, np.pi)),
                })

    for c in cell_list:
        cx, cy, r = c["cx"], c["cy"], c["r"]
        inner = c.get("inner", 0.48)
        bright = c.get("bright", 120.0)
        aspect = c.get("aspect", 1.0)
        ang = c.get("angle", 0.0)
        pad = int(np.ceil(r * 1.65))
        x0, x1 = max(0, int(cx) - pad), min(w_px, int(cx) + pad + 1)
        y0, y1 = max(0, int(cy) - pad), min(h_px, int(cy) + pad + 1)
        if x1 <= x0 or y1 <= y0:
            continue
        dx = xx[y0:y1, x0:x1] - cx
        dy = yy[y0:y1, x0:x1] - cy
        ca, sa = np.cos(ang), np.sin(ang)
        ux = (ca * dx + sa * dy) / max(0.5, aspect)
        uy = (-sa * dx + ca * dy) * max(0.5, aspect)
        d = np.sqrt(ux * ux + uy * uy) / max(1.0, r)
        ring = np.exp(-((d - 0.73) / 0.24) ** 2)
        nuc_mask = 1.0 - 0.72 * np.exp(-(d / max(0.15, inner)) ** 2.6)
        field[y0:y1, x0:x1] += bright * ring * nuc_mask

    noise_g = rng.normal(0.0, noise_std, (h_px, w_px)).astype(np.float32)
    noise_rb = rng.normal(0.0, noise_std * 0.45, (h_px, w_px)).astype(np.float32)
    shot = np.sqrt(np.clip(field, 0.0, 255.0)) * rng.normal(0.0, 0.42, (h_px, w_px)).astype(np.float32)

    g_ch = np.clip(field + noise_g + shot, 0, 255).astype(np.uint8)
    r_ch = np.clip(bg_level * 0.85 + 0.14 * np.clip(field - bg_level, 0, 255) + noise_rb, 0, 255).astype(np.uint8)
    b_ch = np.clip(bg_level * 0.92 + 0.18 * np.clip(field - bg_level, 0, 255) + noise_rb, 0, 255).astype(np.uint8)
    rgb = np.stack([r_ch, g_ch, b_ch], axis=-1)
    return rgb, cell_list


def build_tp_tile(rgb, width, height, center=(0, 0, 0), border_color=TEXT, border_width=2.0, border_opacity=0.82):
    """Wrap a uint8 RGB array in an ImageMobject with a thin crisp pale microscope border."""
    img = ImageMobject(rgb)
    img.set_width(width)
    img.stretch_to_fit_height(height)
    img.move_to(center)
    border = Rectangle(width=width, height=height, fill_opacity=0,
                       stroke_color=border_color, stroke_width=border_width, stroke_opacity=border_opacity)
    border.move_to(center)
    border.layout_ok = True
    grp = Group(img, border)
    grp.img = img
    grp.border = border
    grp.w_px = rgb.shape[1]
    grp.h_px = rgb.shape[0]
    grp.tile_w = width
    grp.tile_h = height
    grp.tile_center = np.array(center, dtype=float)
    return grp


def tp_cell_pos(tile, cell):
    """Map pixel (cx, cy) in tile image to Manim scene coordinates."""
    fx = (cell["cx"] / tile.w_px) - 0.5
    fy = 0.5 - (cell["cy"] / tile.h_px)
    return tile.tile_center + np.array([fx * tile.tile_w, fy * tile.tile_h, 0.0])


def tp_cell_radius(tile, cell):
    return (cell["r"] / tile.w_px) * tile.tile_w


def make_glow_ring_mob(tile, cell, color=FLUOR, opacity=0.0):
    """Soft glowing ring overlay matched to a donut cell's exact position and radius."""
    r_scene = tp_cell_radius(tile, cell)
    ring = Annulus(inner_radius=r_scene * 0.42, outer_radius=r_scene * 1.04,
                   fill_color=color, fill_opacity=opacity, stroke_width=0)
    ring.move_to(tp_cell_pos(tile, cell))
    ring.layout_ok = True
    return ring


# ------------------------------------------------------------------ S00: Hook
class S00G7Hook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        tissue = make_tissue_block(center=(0.0, -0.78, 0.0), w=9.2, h=4.95, show_cells=True, deep_highlight=True, seed=11)
        deep = tissue.deep_cell
        deep.set_stroke(FLUOR, 2.5, opacity=0.7)
        deep_label = T("deep cell", size=26, color=TEXT).next_to(deep, DOWN, buff=0.14)
        surface_label = T("living tissue", size=28, color=TEXT).next_to(tissue.rect, UP, buff=0.16).shift(LEFT * 3.0)

        # Subtle background speckles shimmering gently inside the tissue block (schematic)
        rng_sp = np.random.default_rng(13)
        sp_pos = [np.array([rng_sp.uniform(-tissue.w / 2 + 0.3, tissue.w / 2 - 0.3),
                            rng_sp.uniform(tissue.bot_y + 0.25, tissue.top_y - 0.25), 0.0])
                  for _ in range(18)]
        sp_phase = rng_sp.uniform(0, 2 * np.pi, len(sp_pos))
        shimmer_t = ValueTracker(0.0)

        def build_speckles():
            tt = shimmer_t.get_value()
            g = VGroup()
            for p, ph in zip(sp_pos, sp_phase):
                op = 0.08 + 0.12 * (0.5 + 0.5 * np.sin(2.4 * tt + ph))
                d = Dot(p, radius=0.035, color=TISSUE_EDGE, fill_opacity=op)
                d.layout_ok = True
                g.add(d)
            return g

        speckles = always_redraw(build_speckles)

        # Seeded scattering random-walk trajectories for ordinary CYAN light entering from above
        rng = np.random.default_rng(17)
        n_rays = 24
        ray_paths = []
        for _ in range(n_rays):
            x0 = rng.uniform(-0.85, 0.85)
            pts = [np.array([x0, tissue.top_y + 0.95, 0.0]), np.array([x0, tissue.top_y - 0.15, 0.0])]
            x, y = x0, tissue.top_y - 0.15
            dx, dy = rng.uniform(-0.22, 0.22), -rng.uniform(0.32, 0.48)
            for _ in range(7):
                ang = np.arctan2(dy, dx) + rng.normal(0.0, 0.82)
                step = rng.uniform(0.42, 0.65)
                x = np.clip(x + step * np.cos(ang), -tissue.w / 2 + 0.35, tissue.w / 2 - 0.35)
                y = np.clip(y + step * np.sin(ang), tissue.cy + 0.15, tissue.top_y - 0.12)
                dx, dy = np.cos(ang), np.sin(ang)
                pts.append(np.array([x, y, 0.0]))
            ray_paths.append(pts)

        prog = ValueTracker(0.0)

        def build_rays():
            p = prog.get_value()
            g = VGroup()
            if p <= 0.01:
                return g
            in_frac = min(1.0, p / 0.22)
            beam_bot = (tissue.top_y + 0.95) - in_frac * 0.95
            beam = Rectangle(width=1.8, height=max(0.04, (tissue.top_y + 0.95) - beam_bot),
                             fill_color=VISIBLE, fill_opacity=0.28, stroke_width=0)
            beam.move_to([0.0, (tissue.top_y + 0.95 + beam_bot) / 2, 0.0])
            beam.layout_ok = True
            g.add(beam)
            sp = np.clip((p - 0.18) / 0.82, 0.0, 1.0)
            if sp > 0.01:
                haze_w = 1.9 + 6.3 * sp
                haze_h = 0.4 + 1.90 * sp
                haze = Ellipse(width=haze_w, height=haze_h, fill_color=VISIBLE,
                               fill_opacity=0.30 * sp, stroke_width=0).move_to([0.0, tissue.top_y - 0.88 * sp - 0.28, 0.0])
                haze.layout_ok = True
                g.add(haze)
                for pts in ray_paths:
                    segs = len(pts) - 1
                    exact = sp * segs
                    k = int(exact)
                    frac = exact - k
                    sub = pts[:k + 1]
                    if k < segs:
                        sub.append(pts[k] + (pts[k + 1] - pts[k]) * frac)
                    if len(sub) >= 2:
                        m = VMobject(stroke_color=VISIBLE, stroke_width=2.6, stroke_opacity=0.72, fill_opacity=0)
                        m.set_points_as_corners(sub)
                        m.layout_ok = True
                        g.add(m)
            return g

        rays_live = always_redraw(build_rays)
        light_lab = T("ordinary light", size=28, color=VISIBLE).move_to([2.6, tissue.top_y + 0.50, 0.0])
        title_lab = T("two-photon microscopy", size=34, color=TEXT, weight=BOLD).move_to([0.35, 3.05, 0.0])

        self.play(FadeIn(badge), FadeIn(tissue), FadeIn(surface_label), FadeIn(deep_label), FadeIn(tag), run_time=0.7)
        self.add(speckles, rays_live)
        self.at("scatters ordinary light")
        self.play(FadeIn(light_lab), prog.animate.set_value(0.82), shimmer_t.animate.set_value(2.6),
                  run_time=2.5, rate_func=linear)
        self.play(prog.animate.set_value(1.0), shimmer_t.animate.set_value(3.8), run_time=1.0, rate_func=linear)

        q_chip = chip("?", color=GOLD, size=38, pad=0.18, fill_opacity=0.25).next_to(deep, RIGHT, buff=0.45)
        self.at("How does")
        self.play(FadeIn(q_chip, scale=0.8), shimmer_t.animate.set_value(4.5), run_time=0.6)
        self.at("microscopy")
        self.play(FadeIn(title_lab, shift=DOWN * 0.12), shimmer_t.animate.set_value(5.6), run_time=0.65)
        self.play(q_chip.animate.scale(1.12), rate_func=there_and_back, run_time=0.55)
        self.play(shimmer_t.animate.set_value(7.2), run_time=1.0, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ S01: Title
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Two-Photon Microscopy, From Deep Focus to Controls"


# ------------------------------------------------------------------ S02: Grade 7 Focus
class S02G7Focus(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        heading = T("two-photon microscopy", size=26, color=TEXT, weight=BOLD).move_to([-0.55, 3.05, 0.0])
        self.add(badge, tag, heading)

        # Same SLATE-BLUE tissue block centered (no magnifying-glass analogy)
        tissue = make_tissue_block(center=(0.0, -0.82, 0.0), w=9.2, h=4.35, show_cells=True, seed=21)
        deep_cells = sorted([c for c in tissue.cells if c.get_center()[1] < tissue.cy - 0.78],
                            key=lambda c: c.get_center()[0])
        upper_cells = [c for c in tissue.cells if c.get_center()[1] > tissue.cy + 0.1]
        y_focus = float(np.mean([c.get_center()[1] for c in deep_cells]))
        lens_x = 0.0
        y_lens_bot = tissue.top_y + 0.52
        obj_lens = make_objective_lens([lens_x, y_lens_bot + 0.28, 0.0], width=2.5, height=0.50)
        obj_lens.set_z_index(10)

        focus_x = ValueTracker(lens_x)

        def build_cone():
            fx = focus_x.get_value()
            y_top = y_lens_bot
            y_bot = tissue.bot_y + 0.12
            w0, z_r = 0.09, 0.48
            zs_down = np.linspace(y_top, y_bot, 28)
            zs_up = zs_down[::-1]
            slope = (fx - lens_x) / (y_focus - y_top)
            left_pts = [
                [lens_x + slope * (z - y_top) - w0 * np.sqrt(1.0 + ((z - y_focus) / z_r) ** 2), z, 0.0]
                for z in zs_down
            ]
            right_pts = [
                [lens_x + slope * (z - y_top) + w0 * np.sqrt(1.0 + ((z - y_focus) / z_r) ** 2), z, 0.0]
                for z in zs_up
            ]
            poly = Polygon(*(left_pts + right_pts), fill_color=IR, fill_opacity=0.30,
                           stroke_color=IR, stroke_width=1.8, stroke_opacity=0.78)
            poly.layout_ok = True
            return poly

        def build_spot():
            fx = focus_x.get_value()
            halo = Circle(radius=0.34, fill_color=FLUOR, fill_opacity=0.34, stroke_width=0).move_to([fx, y_focus, 0.0])
            core = Dot([fx, y_focus, 0.0], radius=0.10, color=FLUOR)
            halo.layout_ok = True
            core.layout_ok = True
            return VGroup(halo, core)

        cone_live = always_redraw(build_cone)
        spot_live = always_redraw(build_spot)

        self.add(tissue, obj_lens)
        self.at("A lens focuses")
        self.add(cone_live)
        self.play(FadeIn(cone_live), run_time=1.0)

        # Tiny faint GREEN dye dots inside deep cell shapes + label 'dye'
        rng = np.random.default_rng(22)
        dye_dots = VGroup()
        for c in deep_cells:
            cc = c.get_center()
            for _ in range(5):
                d = Dot(cc + [rng.uniform(-0.26, 0.26), rng.uniform(-0.14, 0.14), 0.0],
                        radius=0.042, color=FLUOR, fill_opacity=0.72)
                d.layout_ok = True
                dye_dots.add(d)
        target_dc = deep_cells[len(deep_cells) // 2]
        dye_lab = T("dye", size=28, color=FLUOR, weight=BOLD).move_to([target_dc.get_center()[0] + 1.45, y_focus + 0.55, 0.0])
        dye_arrow = Arrow(dye_lab.get_left() + LEFT * 0.06, target_dc.get_center() + RIGHT * 0.32 + UP * 0.12,
                          color=FLUOR, buff=0, stroke_width=2.8, max_tip_length_to_length_ratio=0.22)
        dye_arrow.layout_ok = True

        self.at("where a dye")
        self.play(FadeIn(dye_dots), FadeIn(dye_lab), GrowArrow(dye_arrow), run_time=0.8)
        self.add(spot_live)
        self.play(FadeIn(spot_live, scale=0.6), run_time=0.5)

        # Cells inside wide upper cone briefly pulse faint dim outlines showing they contain dye too, yet stay dark
        self.at("Above and below")
        dim_outlines = VGroup()
        for c in upper_cells:
            if abs(c.get_center()[0] - lens_x) < 1.6:
                o = Ellipse(width=c.width * 1.03, height=c.height * 1.03, fill_opacity=0,
                            stroke_color=FLUOR, stroke_width=2.2, stroke_opacity=0.45).move_to(c.get_center())
                o.layout_ok = True
                dim_outlines.add(o)
        spread_lab = chip("too spread out", color=TEXT, size=24, pad=0.12, fill_opacity=0.20).move_to(
            [2.65, tissue.top_y - 0.58, 0.0])
        self.at("too spread out")
        self.play(FadeIn(dim_outlines), FadeIn(spread_lab), run_time=0.6)
        self.play(dim_outlines.animate.set_stroke(opacity=0.18), run_time=0.9)
        self.play(FadeOut(dim_outlines), FadeOut(spread_lab), FadeOut(dye_lab), FadeOut(dye_arrow), run_time=0.45)

        # Sweeping the pinpoint horizontally spot by spot painting sharp GREEN glowing shapes of deep cells
        sweep_lab = T("spot-by-spot scan", size=26, color=FLUOR).move_to([0.0, tissue.bot_y - 0.34, 0.0])
        scan_active = ValueTracker(0.0)

        # Recorded image: flat square GREEN pixels (no halo) wherever the moving focus has already
        # passed over a deep cell. Computed from the deep cells' own ellipses.
        pitch = 0.15
        pixels = VGroup()
        for c in deep_cells:
            cx, cy = c.get_center()[0], c.get_center()[1]
            hw, hh = c.width / 2, c.height / 2
            for px in np.arange(cx - hw, cx + hw, pitch):
                for py in np.arange(cy - hh, cy + hh, pitch):
                    qx, qy = px + pitch / 2, py + pitch / 2
                    if ((qx - cx) / hw) ** 2 + ((qy - cy) / hh) ** 2 <= 1.0:
                        sq = Square(side_length=pitch * 0.92, fill_color=FLUOR, fill_opacity=0.0,
                                    stroke_width=0).move_to([qx, qy, 0.0])
                        sq.layout_ok = True
                        pixels.add(sq)
        pixels.layout_ok = True

        def update_pixels(g):
            fx = focus_x.get_value()
            on = scan_active.get_value() > 0.5
            for sq in g:
                sq.set_fill(opacity=1.0 if (on and sq.get_center()[0] <= fx) else 0.0)

        pixels.add_updater(update_pixels)
        rec_tag = T("recorded image", size=28, color=FLUOR, weight=BOLD).move_to([2.9, tissue.bot_y - 0.34, 0.0])
        sweep_lab.move_to([-2.3, tissue.bot_y - 0.34, 0.0])
        self.at("Sweeping the pinpoint")
        self.play(FadeIn(sweep_lab), focus_x.animate.set_value(-3.6), run_time=0.45)
        scan_active.set_value(1.0)
        self.add(pixels, spot_live)
        self.play(FadeIn(rec_tag), focus_x.animate.set_value(3.8), run_time=2.6, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ S03: High school Infrared
class S03HsInfrared(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # starts on Grade 7 so Hex hops up
        tag = scope_tag("schematic")
        tissue = make_tissue_block(center=(-0.95, -0.55, 0.0), w=6.9, h=4.5, show_cells=True, deep_highlight=True, seed=21)
        deep = tissue.deep_cell
        self.add(badge, tag, tissue)

        self.at("Scientists label cells")
        hop_badge(self, badge, 1, run_time=0.6)

        # Zoom ring highlighting one labeled deep cell containing added GREEN dye dots (well clear of tissue)
        zoom_ring = Circle(radius=0.52, stroke_color=FLUOR, stroke_width=3.2, fill_opacity=0).move_to(deep)
        zoom_circle = Circle(radius=1.22, fill_color=CELL_DARK, fill_opacity=0.95,
                             stroke_color=FLUOR, stroke_width=3.5).move_to([4.55, -0.35, 0.0])
        zoom_line = Line(zoom_ring.get_right(), zoom_circle.get_left(), color=FLUOR, stroke_width=2.2)
        rng = np.random.default_rng(31)
        dye_dots = VGroup(*[
            Dot(zoom_circle.get_center() + np.array([rng.uniform(-0.68, 0.68), rng.uniform(-0.68, 0.68), 0.0]),
                radius=0.09, color=FLUOR)
            for _ in range(9)
        ])
        dye_lab = T("fluorescent dye", size=28, color=FLUOR).next_to(zoom_circle, UP, buff=0.22)

        self.at("fluorescent dye")
        self.play(Create(zoom_ring), Create(zoom_line), FadeIn(zoom_circle), FadeIn(dye_dots), FadeIn(dye_lab),
                  run_time=0.9)

        # Absorption & emission arrows on one dye dot (clear labels)
        target_dot = dye_dots[0].get_center()
        in_arrow = Arrow(target_dot + LEFT * 0.90 + UP * 0.42, target_dot + LEFT * 0.12 + UP * 0.06,
                         color=TEXT, buff=0, stroke_width=4.0, max_tip_length_to_length_ratio=0.25)
        out_arrow = Arrow(target_dot + RIGHT * 0.12 + UP * 0.06, target_dot + RIGHT * 0.90 + UP * 0.48,
                          color=FLUOR, buff=0, stroke_width=4.0, max_tip_length_to_length_ratio=0.25)
        abs_lab = T("absorbs", size=24, color=TEXT).move_to(zoom_circle.get_bottom() + LEFT * 0.95 + DOWN * 0.36)
        emit_lab = T("glows back", size=24, color=FLUOR).move_to(zoom_circle.get_bottom() + RIGHT * 0.80 + DOWN * 0.36)

        self.at("absorbs light")
        self.play(GrowArrow(in_arrow), FadeIn(abs_lab), run_time=0.55)
        self.at("glows back")
        self.play(GrowArrow(out_arrow), FadeIn(emit_lab), run_time=0.50)
        self.play(dye_dots[0].animate.scale(1.5), rate_func=there_and_back, run_time=0.55)
        self.wait(0.35)

        # Side-by-side tissue split: CYAN visible light vs CRIMSON infrared (wide center gap for energy bars)
        self.play(
            FadeOut(zoom_ring), FadeOut(zoom_line), FadeOut(zoom_circle), FadeOut(dye_dots),
            FadeOut(dye_lab), FadeOut(in_arrow), FadeOut(out_arrow), FadeOut(abs_lab), FadeOut(emit_lab),
            FadeOut(tissue), run_time=0.5
        )

        left_tissue = make_tissue_block(center=(-3.25, -0.85, 0.0), w=4.1, h=3.6, show_cells=True,
                                        deep_highlight=True, seed=32)
        right_tissue = make_tissue_block(center=(3.25, -0.85, 0.0), w=4.1, h=3.6, show_cells=True,
                                         deep_highlight=True, seed=32)
        left_head = T("visible light", size=28, color=VISIBLE, weight=BOLD).move_to([-3.25, 1.55, 0.0])
        right_head = T("infrared", size=28, color=IR, weight=BOLD).move_to([3.25, 1.55, 0.0])

        self.play(FadeIn(left_tissue), FadeIn(right_tissue), FadeIn(left_head), FadeIn(right_head), run_time=0.6)

        # Animated wavy rays: CYAN shorter wavelength scatters; CRIMSON longer wavelength reaches deep
        wave_p = ValueTracker(0.0)
        rng2 = np.random.default_rng(41)
        scatter_dirs = [rng2.uniform(-1.35, 1.35) for _ in range(8)]

        def build_left_wave():
            p = wave_p.get_value()
            g = VGroup()
            if p <= 0.01:
                return g
            depth = min(1.0, p / 0.55) * 1.45
            y_top_w = left_tissue.top_y + 0.16
            ys = np.linspace(y_top_w, y_top_w - depth, 60)
            xs = -3.25 + 0.20 * np.sin(10.0 * (y_top_w - ys))
            w = VMobject(stroke_color=VISIBLE, stroke_width=3.6, fill_opacity=0)
            w.set_points_as_corners([[x, y, 0.0] for x, y in zip(xs, ys)])
            w.layout_ok = True
            g.add(w)
            sp = np.clip((p - 0.35) / 0.65, 0.0, 1.0)
            if sp > 0.01:
                haze = Ellipse(width=0.9 + 2.4 * sp, height=0.45 + 1.05 * sp, fill_color=VISIBLE,
                               fill_opacity=0.30 * sp, stroke_width=0).move_to([-3.25, left_tissue.top_y - 0.72, 0.0])
                haze.layout_ok = True
                g.add(haze)
                for ang in scatter_dirs:
                    start = np.array([-3.25, left_tissue.top_y - 0.66, 0.0])
                    end = start + np.array([np.sin(ang) * 1.45 * sp, -np.abs(np.cos(ang)) * 0.80 * sp, 0.0])
                    ln = Line(start, end, stroke_color=VISIBLE, stroke_width=2.4, stroke_opacity=0.65 * (1.0 - 0.4 * sp))
                    ln.layout_ok = True
                    g.add(ln)
            return g

        ir_p = ValueTracker(0.0)

        def build_right_wave():
            p = ir_p.get_value()
            g = VGroup()
            if p <= 0.01:
                return g
            y_start = right_tissue.top_y + 0.16
            y_end = right_tissue.deep_cell.get_center()[1]
            y_cur = y_start - p * (y_start - y_end)
            ys = np.linspace(y_start, y_cur, 70)
            xs = 3.25 + 0.22 * np.sin(5.0 * (y_start - ys))  # half spatial frequency = longer wavelength
            w = VMobject(stroke_color=IR, stroke_width=3.8, fill_opacity=0)
            w.set_points_as_corners([[x, y, 0.0] for x, y in zip(xs, ys)])
            w.layout_ok = True
            g.add(w)
            return g

        self.at("Ordinary visible light")
        self.add(always_redraw(build_left_wave))
        self.play(wave_p.animate.set_value(0.65), run_time=1.8, rate_func=linear)
        haze_lab = T("scatters → haze", size=24, color=VISIBLE).move_to([-3.25, left_tissue.bot_y - 0.36, 0.0])
        self.at("creating haze")
        self.play(wave_p.animate.set_value(1.0), FadeIn(haze_lab), run_time=1.0, rate_func=linear)

        self.at("Infrared")
        self.add(always_redraw(build_right_wave))
        self.play(ir_p.animate.set_value(1.0), run_time=2.2, rate_func=linear)
        deep_lab = T("reaches deeper", size=24, color=IR).move_to([3.25, right_tissue.bot_y - 0.36, 0.0])
        self.at("reach deeper")
        self.play(FadeIn(deep_lab), run_time=0.45)

        # Energy per photon bars centered cleanly inside the gap (-1.20 to +1.20)
        bar_base_y = -1.95
        vis_bar = Rectangle(width=0.46, height=1.50, fill_color=VISIBLE, fill_opacity=0.88,
                            stroke_color=TEXT, stroke_width=1.6).move_to([-0.30, bar_base_y + 0.75, 0.0])
        ir_bar = Rectangle(width=0.46, height=0.75, fill_color=IR, fill_opacity=0.88,
                           stroke_color=TEXT, stroke_width=1.6).move_to([0.30, bar_base_y + 0.375, 0.0])
        e_base = Line([-0.68, bar_base_y, 0.0], [0.68, bar_base_y, 0.0], color=TEXT, stroke_width=2.5)
        e_lab = T("energy\nper photon", size=22, color=TEXT, line_spacing=0.85).move_to([0.0, 0.08, 0.0])

        self.at("carry less energy")
        self.play(FadeIn(e_base), GrowFromEdge(vis_bar, DOWN), GrowFromEdge(ir_bar, DOWN), FadeIn(e_lab),
                  run_time=0.9)
        self.finish()


# ------------------------------------------------------------------ S04: High school Paired Photons
class S04HsPaired(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Left two thirds: full SLATE-BLUE tissue block + single CRIMSON laser cone focused deep inside
        tissue = make_tissue_block(center=(-1.65, -0.95, 0.0), w=6.8, h=4.15, show_cells=True, deep_highlight=True, seed=21)
        fx = -1.65
        y_focus = tissue.cy - 0.58
        y_lens_bot = tissue.top_y + 0.42
        obj = make_objective_lens([fx, y_lens_bot + 0.24, 0.0], width=1.95, height=0.40)
        cone = hyperbolic_cone_polygon(fx, y_focus, y_lens_bot, tissue.bot_y + 0.12, w0=0.14, z_r=0.52,
                                       color=IR, opacity=0.22)
        self.add(badge, tag, tissue, obj, cone)

        # Streaming CRIMSON photon dots following physical hyperbolic cone width w(z)
        # Use evenly spaced phase + low-discrepancy horizontal offsets so dots stay sparse
        # in the wide upper/lower cones and visibly crowd ONLY at the tight focal waist.
        n_photons = 22
        golden = 0.61803398875
        p_u = np.array([(((i * golden) % 1.0) * 1.64 - 0.82) for i in range(n_photons)])
        p_phase = np.linspace(0.0, 1.0, n_photons, endpoint=False)
        clk = ValueTracker(0.0)
        y_hi, y_lo = y_lens_bot - 0.04, tissue.bot_y + 0.18

        def build_photons():
            t = clk.get_value()
            g = VGroup()
            for u, ph in zip(p_u, p_phase):
                s = (ph + t * 0.42) % 1.0
                z = y_hi - s * (y_hi - y_lo)
                hw = beam_half_width(z, y_focus, w0=0.14, z_r=0.52)
                x = fx + u * hw * 0.86
                d = Dot([x, z, 0.0], radius=0.055, color=IR)
                d.layout_ok = True
                g.add(d)
            return g

        photon_stream = always_redraw(build_photons)
        photon_lab = T("photon", size=24, color=IR, weight=BOLD).move_to([fx + 2.0, tissue.top_y - 0.48, 0.0])
        self.add(photon_stream)

        # Right third: enlarged phone-readable vertical energy meter spanning ~50% height and ~20% width
        meter_w = 2.55
        meter_h = 3.85
        meter_cx = 4.35
        meter_bot = -2.35
        meter_bg = Rectangle(width=meter_w, height=meter_h, fill_color=CELL_DARK, fill_opacity=0.92,
                             stroke_color=TEXT, stroke_width=4.0).move_to([meter_cx, meter_bot + meter_h / 2, 0.0])
        top_dash = DashedLine([meter_cx - meter_w / 2 - 0.12, meter_bot + meter_h, 0.0],
                              [meter_cx + meter_w / 2 + 0.12, meter_bot + meter_h, 0.0],
                              color=FLUOR, stroke_width=3.6, dash_length=0.16)
        need_lbl = T("full energy needed", size=22, color=FLUOR, weight=BOLD).next_to(top_dash, UP, buff=0.12)
        half_y = meter_bot + meter_h / 2
        half_tick = DashedLine([meter_cx - meter_w / 2 - 0.14, half_y, 0.0],
                               [meter_cx + meter_w / 2 + 0.14, half_y, 0.0],
                               color=GOLD, stroke_width=3.6, dash_length=0.14)
        half_lbl = T("half\nenergy", size=22, color=GOLD, weight=BOLD, line_spacing=0.82).move_to(
            [meter_cx - meter_w / 2 - 0.66, half_y, 0.0])

        # Zoomed GREEN dye dot above the meter, connected to the tight focus by a thin dotted leader line
        # routed steeply up and then across to stay clear of labels inside the tissue block.
        dye_dot = Circle(radius=0.28, fill_color=FLUOR, fill_opacity=0.48, stroke_color=FLUOR,
                         stroke_width=3.2).move_to([meter_cx, 2.55, 0.0])
        elbow = np.array([1.75, 2.55, 0.0])
        leader = VGroup(
            DashedLine([fx + 0.16, y_focus + 0.22, 0.0], elbow,
                       color=FLUOR, stroke_width=2.0, dash_length=0.12, stroke_opacity=0.65),
            DashedLine(elbow, dye_dot.get_left() + LEFT * 0.08,
                       color=FLUOR, stroke_width=2.0, dash_length=0.12, stroke_opacity=0.65),
        )
        for seg in leader:
            seg.layout_ok = True
        leader.layout_ok = True

        # Stacked bold CRIMSON half-bars (bar2 anchored directly atop bar1 so there is never a gap)
        bar_w = meter_w - 0.08
        bar1_h = ValueTracker(0.0)
        bar2_h = ValueTracker(0.0)
        bar1_live = always_redraw(lambda: (
            Rectangle(width=bar_w, height=max(0.01, bar1_h.get_value() * (meter_h / 2)),
                      fill_color=IR, fill_opacity=0.96 if bar1_h.get_value() > 0.01 else 0.0, stroke_width=0)
            .move_to([meter_cx, meter_bot + max(0.01, bar1_h.get_value() * (meter_h / 2)) / 2, 0.0])
        ))
        bar2_live = always_redraw(lambda: (
            Rectangle(width=bar_w, height=max(0.01, bar2_h.get_value() * (meter_h / 2)),
                      fill_color=IR, fill_opacity=0.96 if bar2_h.get_value() > 0.01 else 0.0, stroke_width=0)
            .move_to([
                meter_cx,
                meter_bot + bar1_h.get_value() * (meter_h / 2) + max(0.01, bar2_h.get_value() * (meter_h / 2)) / 2,
                0.0
            ])
        ))
        bar1_live.layout_ok = True
        bar2_live.layout_ok = True

        self.add(leader, meter_bg, bar1_live, bar2_live, top_dash, half_tick, need_lbl, half_lbl, dye_dot)

        # Beat 1: lone CRIMSON photon hits zoomed dye dot -> bar reaches exact halfway mark, pauses, drops
        self.at("Each infrared photon")
        self.play(FadeIn(photon_lab), clk.animate.set_value(1.2), run_time=2.2, rate_func=linear)

        lone_p = Dot(dye_dot.get_left() + LEFT * 0.95, radius=0.095, color=IR)
        # small half-height bar the lone photon carries through the dye dot (outline = full, fill = half)
        carry_out = Rectangle(width=0.26, height=0.70, fill_opacity=0, stroke_color=TEXT, stroke_width=2.0)
        carry_fill = Rectangle(width=0.26, height=0.35, fill_color=IR, fill_opacity=0.96, stroke_width=0)
        carry_out.move_to(lone_p.get_center() + UP * 0.55)
        carry_fill.align_to(carry_out, DOWN).align_to(carry_out, LEFT)
        carry = VGroup(lone_p, carry_out, carry_fill)
        for m in carry:
            m.layout_ok = True
        carry.layout_ok = True
        carry_lbl = T("half energy", size=24, color=IR, weight=BOLD).move_to([4.2, 3.2, 0.0])
        no_store_lbl = T("not absorbed", size=22, color=TEXT).move_to([meter_cx, meter_bot - 0.34, 0.0])
        self.at("carries about half")
        self.add(carry)
        self.play(carry.animate.shift(RIGHT * 1.23),clk.animate.set_value(1.5), run_time=0.4, rate_func=linear)
        self.play(carry.animate.shift(RIGHT * 1.05),FadeIn(carry_lbl), clk.animate.set_value(1.75),
                  run_time=0.35, rate_func=linear)
        self.play(FadeIn(no_store_lbl), clk.animate.set_value(2.45), run_time=0.7)
        self.play(FadeOut(carry), FadeOut(carry_lbl), clk.animate.set_value(3.05), run_time=0.45, rate_func=linear)

        # Beat 2: Two CRIMSON photons hit dye dot simultaneously -> two half-bars stack solidly to full -> GREEN burst
        p_a = Dot(dye_dot.get_center() + LEFT * 0.95 + UP * 0.32, radius=0.095, color=IR)
        p_b = Dot(dye_dot.get_center() + LEFT * 0.95 + DOWN * 0.32, radius=0.095, color=IR)
        self.at("Two arriving together")
        self.play(FadeOut(no_store_lbl), p_a.animate.move_to(dye_dot.get_center()),
                  p_b.animate.move_to(dye_dot.get_center()), clk.animate.set_value(3.8), run_time=0.6, rate_func=linear)
        self.remove(p_a, p_b)

        sum_lbl = T("half + half = full", size=22, color=TEXT, weight=BOLD).move_to([meter_cx, meter_bot - 0.34, 0.0])
        self.at("add up to full")
        self.play(bar1_h.animate.set_value(1.0), bar2_h.animate.set_value(1.0), FadeIn(sum_lbl),
                  clk.animate.set_value(4.5), run_time=0.40, rate_func=linear)

        burst = Circle(radius=0.58, fill_color=FLUOR, fill_opacity=0.45, stroke_color=FLUOR,
                       stroke_width=3.5).move_to(dye_dot.get_center())
        burst.layout_ok = True
        glow_lab = T("fluorescence", size=22, color=FLUOR, weight=BOLD).next_to(burst, LEFT, buff=0.22).shift(UP * 0.14)
        self.at("trigger a glow")
        self.play(meter_bg.animate.set_stroke(FLUOR, 6.0), FadeIn(burst, scale=0.4), FadeIn(glow_lab),
                  dye_dot.animate.set_fill(opacity=1.0), clk.animate.set_value(5.6), run_time=0.75)

        # Beat 3: Photons crowd closely only at the focus; tissue above and below stays dark
        focus_glow = Circle(radius=0.30, fill_color=FLUOR, fill_opacity=0.55, stroke_width=0).move_to([fx, y_focus, 0.0])
        focus_core = Dot([fx, y_focus, 0.0], radius=0.09, color=FLUOR)
        crowd_txt = T("double hits\nat focus", size=22, color=FLUOR, line_spacing=0.85).move_to([fx + 1.80, y_focus, 0.0])
        crowd_bg = BackgroundRectangle(crowd_txt, color=TISSUE_FILL, fill_opacity=0.92, buff=0.07)
        crowd_bg.layout_ok = True
        crowd_lab = VGroup(crowd_bg, crowd_txt)
        self.at("Photons crowd closely")
        self.play(FadeIn(focus_glow), FadeIn(focus_core), FadeIn(crowd_lab), clk.animate.set_value(6.5),
                  run_time=1.0, rate_func=linear)

        upper_hi = Ellipse(width=2.10, height=0.88, fill_opacity=0, stroke_color=TEXT, stroke_width=2.2,
                           stroke_opacity=0.55).move_to([fx, tissue.top_y - 0.85, 0.0])
        upper_hi.layout_ok = True
        lower_hi = Ellipse(width=1.85, height=0.72, fill_opacity=0, stroke_color=TEXT, stroke_width=2.2,
                           stroke_opacity=0.55).move_to([fx, tissue.bot_y + 0.55, 0.0])
        lower_hi.layout_ok = True
        dark_txt = T("lone hits: dark", size=22, color=TEXT).move_to(
            [lower_hi.get_right()[0] + 0.22, tissue.bot_y + 0.55, 0.0], aligned_edge=LEFT)
        dark_bg = BackgroundRectangle(dark_txt, color=TISSUE_FILL, fill_opacity=0.92, buff=0.06)
        dark_bg.layout_ok = True
        dark_lab = VGroup(dark_bg, dark_txt)
        self.at("tissue above and below")
        self.play(FadeIn(upper_hi), FadeIn(lower_hi), FadeIn(dark_lab), clk.animate.set_value(7.9),
                  run_time=1.8, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ S05: High school Uses (Real-looking population tile)
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # Large centered real-looking procedural two-photon microscopy image tile (~60% height = 4.8)
        rgb, cells = make_tp_tile_data(
            w_px=420, h_px=265, n_cells=180, seed=505,
            noise_std=10.5, neuropil=24.0, bg_level=9.0,
            min_r=5.2, max_r=8.8, pack_margin=0.035,
        )
        tile_w, tile_h = 8.4, 4.95
        tile_center = (0.35, -0.35, 0.0)
        tile = build_tp_tile(rgb, tile_w, tile_h, center=tile_center, border_color=TEXT, border_width=2.2)

        corner_tag = T("simulated two-photon image", size=22, color=TEXT).move_to(
            [tile.border.get_right()[0] - 0.14, tile.border.get_top()[1] + 0.24, 0.0], aligned_edge=RIGHT)
        corner_tag.layout_ok = True
        foot_lab = T("living brain (simulated)", size=28, color=FLUOR, weight=BOLD).next_to(tile.border, DOWN, buff=0.24)

        # Choose ~16 scattered cells to brighten briskly in GREEN and decay smoothly at staggered times
        rng = np.random.default_rng(506)
        active_idx = rng.choice(len(cells), size=min(18, len(cells)), replace=False)
        active_meta = [(cells[i], float(rng.uniform(0.3, 4.6))) for i in active_idx]

        t_clk = ValueTracker(0.0)

        def build_flashes():
            tt = t_clk.get_value()
            g = VGroup()
            for c, t0 in active_meta:
                amp = float(_calcium_shape(tt, t0=t0, tau_rise=0.18, tau_decay=1.05))
                if amp > 0.04:
                    r_sc = tp_cell_radius(tile, c)
                    ring = Annulus(inner_radius=r_sc * 0.38, outer_radius=r_sc * 1.12,
                                   fill_color=FLUOR, fill_opacity=0.78 * amp, stroke_width=0)
                    ring.move_to(tp_cell_pos(tile, c))
                    ring.layout_ok = True
                    g.add(ring)
            return g

        flashes = always_redraw(build_flashes)

        self.play(FadeIn(tile, scale=0.92), FadeIn(corner_tag), run_time=0.8)
        self.add(flashes)

        self.at("watched hundreds")
        self.play(tile.animate.scale(1.035), t_clk.animate.set_value(2.8), run_time=2.4, rate_func=linear)
        self.at("living brain")
        self.play(FadeIn(foot_lab), t_clk.animate.set_value(5.6), run_time=1.8, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ Shared College Tile Builder (S06-S09)
def make_college_tp_tile(center=(-3.85, -0.55, 0.0), width=4.85, height=3.85, seed=601):
    """Dark real-looking two-photon field tile with ~20 irregular GREEN donut neurons,
    featuring a visibly brighter Cell A (GOLD ROI ring) and dimmer Cell B (PURPLE ROI ring)."""
    w_px, h_px = 260, 206
    cell_a_meta = {"cx": 92.0, "cy": 78.0, "r": 18.0, "inner": 0.46, "bright": 195.0, "aspect": 1.05, "angle": 0.3}
    cell_b_meta = {"cx": 176.0, "cy": 134.0, "r": 16.5, "inner": 0.48, "bright": 98.0, "aspect": 0.92, "angle": 1.1}
    rng = np.random.default_rng(seed)
    cells = [cell_a_meta, cell_b_meta]
    attempts = 0
    while len(cells) < 20 and attempts < 600:
        attempts += 1
        cx = rng.uniform(20, w_px - 20)
        cy = rng.uniform(20, h_px - 20)
        r = rng.uniform(10.5, 16.0)
        if all((cx - c["cx"]) ** 2 + (cy - c["cy"]) ** 2 > ((r + c["r"]) * 1.28) ** 2 for c in cells):
            cells.append({
                "cx": float(cx), "cy": float(cy), "r": float(r),
                "inner": float(rng.uniform(0.42, 0.56)),
                "bright": float(rng.uniform(75.0, 145.0)),
                "aspect": float(rng.uniform(0.84, 1.16)),
                "angle": float(rng.uniform(0, np.pi)),
            })
    rgb, _ = make_tp_tile_data(w_px=w_px, h_px=h_px, cells=cells, seed=seed + 1,
                               noise_std=9.5, neuropil=20.0, bg_level=8.0)
    tile = build_tp_tile(rgb, width, height, center=center, border_color=TEXT, border_width=2.0)

    pos_a = tp_cell_pos(tile, cell_a_meta)
    pos_b = tp_cell_pos(tile, cell_b_meta)
    ra = tp_cell_radius(tile, cell_a_meta) * 1.22
    rb = tp_cell_radius(tile, cell_b_meta) * 1.22
    roi_a = Circle(radius=ra, stroke_color=CELL_A, stroke_width=3.2, fill_opacity=0).move_to(pos_a)
    roi_b = Circle(radius=rb, stroke_color=CELL_B, stroke_width=3.2, fill_opacity=0).move_to(pos_b)
    roi_a.layout_ok = True
    roi_b.layout_ok = True

    lab_a = T("Cell A", size=24, color=CELL_A, weight=BOLD).next_to(roi_a, UP, buff=0.08)
    lab_b = T("Cell B", size=24, color=CELL_B, weight=BOLD).next_to(roi_b, DOWN, buff=0.08)
    lab_a.layout_ok = True
    lab_b.layout_ok = True

    tile.cell_a_meta = cell_a_meta
    tile.cell_b_meta = cell_b_meta
    tile.roi_a, tile.roi_b = roi_a, roi_b
    tile.lab_a, tile.lab_b = lab_a, lab_b
    tile.pos_a, tile.pos_b = pos_a, pos_b
    return tile


# ------------------------------------------------------------------ S06: College Readout
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # starts on High school so Hex hops up
        tag = scope_tag("schematic")

        # Left 42% of frame: dark real-looking two-photon image tile (~20 donut neurons, NO laser slider)
        tile = make_college_tp_tile(center=(-3.80, -0.55, 0.0), width=4.95, height=3.95, seed=601)
        glow_a_op = ValueTracker(0.0)
        glow_a = always_redraw(lambda: make_glow_ring_mob(tile, tile.cell_a_meta, color=FLUOR, opacity=glow_a_op.get_value()))
        self.add(badge, tag, tile, glow_a, tile.roi_a, tile.roi_b, tile.lab_a, tile.lab_b)

        # Right 52% of frame: real-looking noisy fluorescence trace plot (no invented numeric y-axis ticks)
        px0, px1, py0, py1 = -0.55, 6.05, -1.95, 1.55
        P = Plot(box=(px0, px1, py0, py1), xr=(0, 10), yr=(0, 62),
                 xticks=[0, 5, 10], yticks=[(0, "0")],
                 xlabel="time", ylabel="brightness")
        self.add(P)

        bg_shift = ValueTracker(10.0)
        dye_scale = ValueTracker(1.0)
        t_tr = ValueTracker(0.0)

        rng = np.random.default_rng(602)
        xs_all = np.linspace(0.0, 10.0, 140)
        noise_all = rng.normal(0.0, 1.05, len(xs_all))
        peak_t = 4.25

        def sig_base(x):
            return 16.0 + 21.0 * _calcium_shape(x, t0=3.55, tau_rise=0.26, tau_decay=1.65)

        def build_noisy_trace():
            tmax = max(0.08, t_tr.get_value())
            bg = bg_shift.get_value()
            sc = dye_scale.get_value()
            mask = xs_all <= tmax
            xs = xs_all[mask]
            ns = noise_all[mask]
            if len(xs) < 2:
                xs = xs_all[:2]
                ns = noise_all[:2]
            pts = [P.pt(x, np.clip(bg + sc * (sig_base(x) + n), 0.5, 61.5)) for x, n in zip(xs, ns)]
            m = VMobject(stroke_color=CELL_A, stroke_width=3.6, fill_opacity=0)
            m.set_points_as_corners(pts)
            m.layout_ok = True
            return m

        live = always_redraw(build_noisy_trace)
        f0_line = always_redraw(lambda: DashedLine(
            P.pt(0, bg_shift.get_value() + dye_scale.get_value() * 16.0),
            P.pt(10, bg_shift.get_value() + dye_scale.get_value() * 16.0),
            color=CELL_A, stroke_width=2.4, dash_length=0.14
        ))
        bg_band = always_redraw(lambda: Rectangle(
            width=(px1 - px0), height=max(0.01, (bg_shift.get_value() / 62.0) * (py1 - py0)),
            fill_color=BG_LIGHT, fill_opacity=0.32, stroke_width=0
        ).move_to([(px0 + px1) / 2, py0 + ((bg_shift.get_value() / 62.0) * (py1 - py0)) / 2, 0.0]))
        bg_lab = T("background", size=22, color=BG_LIGHT, weight=BOLD).move_to([(px0 + px1) / 2, py0 + 0.28, 0.0])
        self.add(bg_band, live, bg_lab)

        self.at("A sensing dye")
        hop_badge(self, badge, 2, run_time=0.6)
        self.play(t_tr.animate.set_value(4.35), glow_a_op.animate.set_value(0.75), run_time=1.8, rate_func=linear)
        self.play(t_tr.animate.set_value(9.8), glow_a_op.animate.set_value(0.08), run_time=1.6, rate_func=linear)

        self.at("extra dye")
        self.play(dye_scale.animate.set_value(1.22), run_time=1.0, rate_func=smooth)
        self.play(dye_scale.animate.set_value(1.0), run_time=0.8, rate_func=smooth)

        # Remove background light: gray band drops away, trace & dashed F0 shift down together
        self.at("removing background light")
        self.add(f0_line)
        self.play(bg_shift.animate.set_value(0.0), FadeOut(bg_lab), run_time=1.1, rate_func=smooth)

        # Vertical bracket marking F - F0 between dashed F0 and glowing dot F at noisy peak
        peak_y_now = lambda: bg_shift.get_value() + dye_scale.get_value() * sig_base(peak_t)
        f0_y_now = lambda: bg_shift.get_value() + dye_scale.get_value() * 16.0

        f_dot = always_redraw(lambda: Dot(P.pt(peak_t, peak_y_now()), radius=0.11, color=FLUOR,
                                          stroke_color=TEXT, stroke_width=1.8))
        f_tag = always_redraw(lambda: T("F", size=24, color=FLUOR, weight=BOLD).next_to(
            P.pt(peak_t, peak_y_now()), UP, buff=0.26))
        f0_tag = always_redraw(lambda: T("F0", size=24, color=CELL_A, weight=BOLD).next_to(
            P.pt(0.7, f0_y_now()), UP, buff=0.14))
        diff_br = always_redraw(lambda: Line(
            P.pt(peak_t, f0_y_now()), P.pt(peak_t, peak_y_now()),
            color=FLUOR, stroke_width=3.6
        ))
        diff_lab = always_redraw(lambda: T("F − F0", size=22, color=FLUOR, weight=BOLD).next_to(
            P.pt(peak_t, (f0_y_now() + peak_y_now()) / 2), LEFT, buff=0.16))

        form_a = M("(F − F0)", size=28, color=TEXT).move_to([-0.35, 2.75, 0.0])
        form_b = M("/ F0", size=28, color=CELL_A).next_to(form_a, RIGHT, buff=0.10)
        form_c = M("= ΔF/F0", size=28, color=FLUOR).next_to(form_b, RIGHT, buff=0.10)

        self.at("brightness now")
        self.play(FadeIn(f_dot), FadeIn(f_tag), FadeIn(f0_tag), run_time=0.6)
        self.at("minus baseline")
        self.play(Create(diff_br), FadeIn(diff_lab), FadeIn(form_a), run_time=0.75)
        self.at("divided by")
        self.play(FadeIn(form_b), run_time=0.65)
        self.at("That ratio")
        self.play(FadeIn(form_c), run_time=0.65)

        # Scale up trace height and F0 together tagged 'more dye' (no numeric multiplier, no laser slider)
        more_dye_tag = chip("more dye", color=FLUOR, size=22, pad=0.10).move_to([4.65, -1.45, 0.0])
        ratio_pill = Readout(
            [("ΔF/F0", lambda: round(
                (peak_y_now() - f0_y_now()) / max(0.1, f0_y_now()), 6), "{:.2f}", FLUOR)],
            at=[5.25, 2.75, 0.0], size=22, pad=0.14, widest=[1.15]
        )
        self.at("cancels differences")
        self.play(FadeIn(ratio_pill), FadeIn(more_dye_tag), run_time=0.45)
        self.play(dye_scale.animate.set_value(1.48), run_time=1.8, rate_func=smooth)
        self.finish()


# ------------------------------------------------------------------ Helper for S07/S08/S09 shared plot
def build_ab_world(show_curves=True, t_val=10.0, seed=701):
    """Shared real-looking two-photon field tile + noisy Cell A (20->30) and Cell B (8->16) plot."""
    tile = make_college_tp_tile(center=(-4.05, -0.45, 0.0), width=4.65, height=3.85, seed=seed)
    formula = M("(F − F0) / F0", size=28, color=TEXT).move_to([2.05, 2.75, 0.0])

    px0, px1, py0, py1 = -0.85, 5.95, -1.70, 1.85
    P = Plot(box=(px0, px1, py0, py1), xr=(0, 10), yr=(0, 34),
             xticks=[0, 5, 10], yticks=[(0, "0"), (8, "8"), (16, "16"), (20, "20"), (30, "30")],
             xlabel="time", ylabel="brightness, background removed")

    guide_lines = VGroup(*[
        DashedLine(P.pt(0, yv), P.pt(10, yv), color=GREY, stroke_width=1.4,
                   stroke_opacity=0.40, dash_length=0.12)
        for yv in (8, 16, 20, 30)
    ])
    for gl in guide_lines:
        gl.layout_ok = True

    noise_note = T("realistic noise, schematic values", size=22, color=GREY).next_to(
        tile.border, UP, buff=0.14)
    noise_note.layout_ok = True

    rng = np.random.default_rng(702)
    xs = np.linspace(0.0, 10.0, 130)
    # Gentle noise (< +/- 0.8 units) so 20->30 and 8->16 remain unmistakable on a phone
    noise_a = np.clip(rng.normal(0.0, 0.36, len(xs)), -0.75, 0.75)
    noise_b = np.clip(rng.normal(0.0, 0.30, len(xs)), -0.68, 0.68)

    def shape_a(x):
        return 20.0 + 10.0 * _calcium_shape(x, t0=3.2, tau_rise=0.25, tau_decay=1.9)

    def shape_b(x):
        return 8.0 + 8.0 * _calcium_shape(x, t0=3.6, tau_rise=0.25, tau_decay=1.9)

    grp = Group(tile, tile.roi_a, tile.roi_b, tile.lab_a, tile.lab_b, formula, P, guide_lines, noise_note)
    grp.tile, grp.P, grp.formula = tile, P, formula
    grp.xs, grp.noise_a, grp.noise_b = xs, noise_a, noise_b
    grp.shape_a, grp.shape_b = shape_a, shape_b
    grp.guide_lines = guide_lines

    def make_noisy_curve(plot, x_max, shape_fn, n_arr, color):
        mask = xs <= max(0.15, x_max)
        xm = xs[mask]
        nm = n_arr[mask]
        pts = [plot.pt(x, shape_fn(x) + n) for x, n in zip(xm, nm)]
        m = VMobject(stroke_color=color, stroke_width=4.0, fill_opacity=0)
        m.set_points_as_corners(pts)
        m.layout_ok = True
        return m

    grp.make_noisy_curve = make_noisy_curve

    if show_curves:
        ca = make_noisy_curve(P, t_val, shape_a, noise_a, CELL_A)
        cb = make_noisy_curve(P, t_val, shape_b, noise_b, CELL_B)
        la = T("A: 20 → 30", size=24, color=CELL_A, weight=BOLD).move_to([P.x1 - 1.05, P.pt(10, 30)[1] + 0.24, 0.0])
        lb = T("B: 8 → 16", size=24, color=CELL_B, weight=BOLD).move_to([P.x1 - 1.05, P.pt(10, 16)[1] + 0.24, 0.0])
        grp.add(ca, cb, la, lb)
        grp.ca, grp.cb, grp.la, grp.lb = ca, cb, la, lb
    return grp


# ------------------------------------------------------------------ S07: College Predict
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        w = build_ab_world(show_curves=False)
        P = w.P
        tile = w.tile
        t_a = ValueTracker(0.0)
        t_b = ValueTracker(0.0)
        ga = ValueTracker(0.0)
        gb = ValueTracker(0.0)

        live_a = always_redraw(lambda: w.make_noisy_curve(P, t_a.get_value(), w.shape_a, w.noise_a, CELL_A))
        live_b = always_redraw(lambda: w.make_noisy_curve(P, t_b.get_value(), w.shape_b, w.noise_b, CELL_B))
        glow_a = always_redraw(lambda: make_glow_ring_mob(tile, tile.cell_a_meta, color=FLUOR, opacity=ga.get_value()))
        glow_b = always_redraw(lambda: make_glow_ring_mob(tile, tile.cell_b_meta, color=FLUOR, opacity=gb.get_value()))

        la = T("A: 20 → 30", size=24, color=CELL_A, weight=BOLD).move_to([P.x1 - 1.05, P.pt(10, 30)[1] + 0.24, 0.0])
        lb = T("B: 8 → 16", size=24, color=CELL_B, weight=BOLD).move_to([P.x1 - 1.05, P.pt(10, 16)[1] + 0.24, 0.0])

        self.add(badge, w, glow_a, glow_b, live_a, live_b)
        self.at("Cell A rises")
        self.play(t_a.animate.set_value(4.5), ga.animate.set_value(0.65), run_time=1.3, rate_func=linear)
        self.play(t_a.animate.set_value(10.0), ga.animate.set_value(0.05), FadeIn(la), run_time=1.2, rate_func=linear)

        self.at("while dimmer cell B")
        self.play(t_b.animate.set_value(4.8), gb.animate.set_value(0.65), run_time=1.3, rate_func=linear)
        self.play(t_b.animate.set_value(10.0), gb.animate.set_value(0.05), FadeIn(lb), run_time=1.2, rate_func=linear)

        self.at("Which cell")
        q = question_card("Which cell had the larger relative glow change?", color=GOLD, size=28, max_w=10.5)
        self.play(FadeIn(q.question), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S08: Silent Predict Pause
class S08Pause(PredictPause):
    QUESTION = "Which cell had the larger relative glow change?"
    SECONDS = 4.5
    CARD = {"color": GOLD, "size": 28, "max_w": 10.5}
    RING_AT = (6.15, -2.92, 0)

    def backdrop(self):
        return Group(level_badge(2), build_ab_world(show_curves=True, t_val=10.0))


# ------------------------------------------------------------------ S09: College Answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        w = build_ab_world(show_curves=True, t_val=10.0)
        P = w.P
        tile = w.tile
        self.add(badge, w)

        self.at("Cell B")
        self.play(
            tile.roi_b.animate.set_stroke(width=6.5),
            w.cb.animate.set_stroke(width=7.5),
            rate_func=there_and_back, run_time=0.8
        )

        # Computed arithmetic placed cleanly in open bottom band under the plot
        arith_a1 = M("30 − 20 = 10", size=24, color=CELL_A).move_to([-0.75, -2.86, 0.0], aligned_edge=LEFT)
        arith_a2 = M("10 / 20 = 0.5", size=24, color=CELL_A).next_to(arith_a1, DOWN, buff=0.10, aligned_edge=LEFT)
        arith_b1 = M("16 − 8 = 8", size=24, color=CELL_B).move_to([2.45, -2.86, 0.0], aligned_edge=LEFT)
        arith_b2 = M("8 / 8 = 1", size=24, color=CELL_B).next_to(arith_b1, DOWN, buff=0.10, aligned_edge=LEFT)
        twice_tag = chip("2× larger", color=CELL_B, size=22, pad=0.10).next_to(arith_b2, RIGHT, buff=0.22)

        self.at("Cell A gains")
        self.play(FadeIn(arith_a1), run_time=0.6)
        self.at("giving 0")
        self.play(FadeIn(arith_a2), w.ca.animate.set_stroke(width=6.2), run_time=0.6)

        self.at("Cell B gains")
        self.play(FadeIn(arith_b1), w.ca.animate.set_stroke(width=4.0), run_time=0.6)
        self.at("giving 1")
        self.play(FadeIn(arith_b2), w.cb.animate.set_stroke(width=6.2), run_time=0.6)
        self.at("twice as large")
        self.play(FadeIn(twice_tag), run_time=0.5)

        # Smoothly rescale y-axis to ΔF/F0 (ticks at 0, 0.5, 1) shifting both baselines to 0
        self.at("Dividing by baseline")
        P2 = Plot(box=(P.x0, P.x1, P.y0, P.y1), xr=(0, 10), yr=(0, 1.2),
                  xticks=[0, 5, 10], yticks=[(0, "0"), (0.5, "0.5"), (1.0, "1.0")],
                  xlabel="time", ylabel="ΔF/F0")
        guides2 = VGroup(*[
            DashedLine(P2.pt(0, yv), P2.pt(10, yv), color=GREY, stroke_width=1.4,
                       stroke_opacity=0.40, dash_length=0.12)
            for yv in (0.5, 1.0)
        ])
        for gl in guides2:
            gl.layout_ok = True

        new_ca = w.make_noisy_curve(P2, 10.0, lambda x: (w.shape_a(x) - 20.0) / 20.0, w.noise_a / 20.0, CELL_A)
        new_cb = w.make_noisy_curve(P2, 10.0, lambda x: (w.shape_b(x) - 8.0) / 8.0, w.noise_b / 8.0, CELL_B)
        la2 = T("A = 0.5", size=24, color=CELL_A, weight=BOLD).move_to([P2.x1 - 1.0, P2.pt(10, 0.5)[1] + 0.22, 0.0])
        lb2 = T("B = 1.0", size=24, color=CELL_B, weight=BOLD).move_to([P2.x1 - 1.0, P2.pt(10, 1.0)[1] + 0.22, 0.0])

        self.play(
            FadeOut(w.la), FadeOut(w.lb), FadeOut(w.guide_lines),
            FadeOut(P.ticks), FadeOut(P.tick_labels), FadeOut(P.ylabel),
            run_time=0.40,
        )
        self.play(
            FadeIn(P2.ticks), FadeIn(P2.tick_labels), FadeIn(P2.ylabel), FadeIn(guides2),
            ReplacementTransform(w.ca, new_ca),
            ReplacementTransform(w.cb, new_cb),
            run_time=0.95, rate_func=smooth
        )
        self.play(FadeIn(la2), FadeIn(lb2), run_time=0.35)
        self.at("on one scale")
        self.play(new_cb.animate.set_stroke(width=6.8), rate_func=there_and_back, run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ S10: Graduate Controls (1 / 3 Unlabeled control)
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # starts on College so Hex hops up
        tag = scope_tag("schematic")
        header = chip("1 / 3  Unlabeled control", color=BG_LIGHT, size=26, pad=0.14).move_to([0.65, 2.85, 0.0])
        self.add(badge, tag)

        # Two large side-by-side real-looking two-photon image tiles (~48% height = 3.85), zero cell rings
        tile_w, tile_h = 4.95, 3.85
        rgb_left, _ = make_tp_tile_data(w_px=260, h_px=202, n_cells=0, seed=1001,
                                        noise_std=10.5, neuropil=0.0, bg_level=9.0)
        rgb_right, _ = make_tp_tile_data(w_px=260, h_px=202, n_cells=0, seed=1002,
                                         noise_std=10.5, neuropil=0.0, bg_level=9.0)
        left_tile = build_tp_tile(rgb_left, tile_w, tile_h, center=(-2.95, -0.35, 0.0), border_color=TEXT, border_width=2.2)
        right_tile = build_tp_tile(rgb_right, tile_w, tile_h, center=(2.75, -0.35, 0.0), border_color=TEXT, border_width=2.2)

        l_top = T("expected: dark", size=26, color=TEXT, weight=BOLD).next_to(left_tile.border, UP, buff=0.18)
        r_top = T("failure: background", size=26, color=IR, weight=BOLD).next_to(right_tile.border, UP, buff=0.18)
        l_bot = T("no dye", size=24, color=GREY).next_to(left_tile.border, DOWN, buff=0.16)
        r_bot = T("no dye", size=24, color=GREY).next_to(right_tile.border, DOWN, buff=0.16)

        haze_lvl = ValueTracker(0.0)
        r_haze = always_redraw(lambda: Rectangle(
            width=tile_w - 0.04, height=tile_h - 0.04,
            fill_color=BG_LIGHT, fill_opacity=haze_lvl.get_value() * 0.58, stroke_width=0
        ).move_to(right_tile.tile_center))
        r_haze.layout_ok = True

        self.at("What could fool")
        hop_badge(self, badge, 3, run_time=0.6)
        self.play(FadeIn(header), FadeIn(left_tile), FadeIn(right_tile),
                  FadeIn(l_top), FadeIn(r_top), FadeIn(l_bot), FadeIn(r_bot), run_time=0.75)

        self.at("check unlabeled tissue")
        self.add(r_haze)
        self.play(left_tile.border.animate.set_stroke(FLUOR, 3.4), rate_func=there_and_back, run_time=0.8)

        self.at("With no dye")
        self.play(left_tile.border.animate.set_stroke(TEXT, 2.2), run_time=0.35)

        # Unwanted hazy GRAY background glow rises uniformly across right tile
        self.at("Any glow there")
        self.play(haze_lvl.animate.set_value(0.95), run_time=1.35, rate_func=smooth)

        # Crisp downward arrow pulls a small GRAY 'background' bar back down to '0 baseline'
        bar_x = right_tile.border.get_right()[0] + 0.55
        bar_bot = right_tile.border.get_bottom()[1] + 0.25
        bar_h = ValueTracker(1.6)
        sub_bar = always_redraw(lambda: Rectangle(
            width=0.42, height=max(0.04, bar_h.get_value()),
            fill_color=BG_LIGHT, fill_opacity=0.85, stroke_color=TEXT, stroke_width=1.4
        ).move_to([bar_x, bar_bot + max(0.04, bar_h.get_value()) / 2, 0.0]))
        sub_bar.layout_ok = True
        zero_line = Line([bar_x - 0.36, bar_bot, 0.0], [bar_x + 0.36, bar_bot, 0.0], color=TEXT, stroke_width=2.6)
        zero_lbl = T("0", size=22, color=TEXT).next_to(zero_line, DOWN, buff=0.08)
        down_arr = Arrow([bar_x, bar_bot + 2.35, 0.0], [bar_x, bar_bot + 0.55, 0.0],
                         color=GOLD, buff=0, stroke_width=3.6, max_tip_length_to_length_ratio=0.22)
        bg_lbl = T("background", size=22, color=BG_LIGHT).move_to([bar_x - 0.15, bar_bot + 2.65, 0.0])

        self.at("so subtract it first")
        self.add(sub_bar, zero_line, zero_lbl)
        self.play(GrowArrow(down_arr), FadeIn(bg_lbl), bar_h.animate.set_value(0.04),
                  haze_lvl.animate.set_value(0.05), run_time=1.2, rate_func=smooth)
        self.finish()


# ------------------------------------------------------------------ S11: Graduate Limits (Part A + Part B)
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        header_a = chip("2 / 3  Flat is not quiet", color=GOLD, size=26, pad=0.14).move_to([0.65, 2.85, 0.0])
        self.add(badge, tag, header_a)

        # ---- PART A: Flat is not quiet ----
        w_px, h_px = 230, 200
        rgb_a, cells_a = make_tp_tile_data(w_px=w_px, h_px=h_px, n_cells=28, seed=1101,
                                           noise_std=9.5, neuropil=20.0, bg_level=8.0, min_r=8.0, max_r=12.5)
        tile_a = build_tp_tile(rgb_a, 4.1, 3.6, center=(-3.95, -0.55, 0.0), border_color=TEXT, border_width=2.0)
        # Pick a cell near the center of the tile
        center_cell = min(cells_a, key=lambda c: (c["cx"] - w_px / 2) ** 2 + (c["cy"] - h_px / 2) ** 2)
        c_pos = tp_cell_pos(tile_a, center_cell)
        c_roi = Circle(radius=tp_cell_radius(tile_a, center_cell) * 1.35,
                       stroke_color=FLUOR, stroke_width=2.8, fill_opacity=0).move_to(c_pos)
        c_roi.layout_ok = True

        box_w = ValueTracker(1.25)
        scan_box = always_redraw(lambda: Rectangle(
            width=box_w.get_value(), height=box_w.get_value() * 0.86,
            stroke_color=FLUOR, stroke_width=3.2, fill_color=FLUOR, fill_opacity=0.08
        ).move_to(tile_a.tile_center))
        scan_box.layout_ok = True

        # Small fixed clock icon labeled 'same time' (no numbers)
        clock_c = Circle(radius=0.22, stroke_color=TEXT, stroke_width=2.4, fill_color=CELL_DARK,
                         fill_opacity=0.9).move_to([-2.45, 1.58, 0.0])
        clock_h = Line(clock_c.get_center(), clock_c.get_center() + UP * 0.14, color=GOLD, stroke_width=2.4)
        clock_m = Line(clock_c.get_center(), clock_c.get_center() + RIGHT * 0.11, color=GOLD, stroke_width=2.0)
        clock_lab = T("same time", size=22, color=TEXT).next_to(clock_c, LEFT, buff=0.14)

        # Right two thirds: noisy GREEN fluorescence trace (no numeric y-axis ticks)
        P_a = Plot(box=(-0.95, 6.05, -1.85, 1.45), xr=(0, 10), yr=(0, 1.2),
                   xticks=[0, 5, 10], yticks=[(0, "")],
                   xlabel="time", ylabel="glow trace")
        noise_amp = ValueTracker(0.025)
        rng = np.random.default_rng(1102)
        xs = np.linspace(0.0, 10.0, 120)
        unit_n = rng.normal(0.0, 1.0, len(xs))

        def build_noisy_a():
            amp = noise_amp.get_value()
            pts = []
            for x, z in zip(xs, unit_n):
                sig = 0.45 + 0.24 * _calcium_shape(x, t0=3.6, tau_rise=0.22, tau_decay=1.35) + amp * z
                pts.append(P_a.pt(x, np.clip(sig, 0.04, 1.16)))
            m = VMobject(stroke_color=FLUOR, stroke_width=3.6, fill_opacity=0)
            m.set_points_as_corners(pts)
            m.layout_ok = True
            return m

        noisy_a = always_redraw(build_noisy_a)
        part_a_objs = Group(tile_a, c_roi, scan_box, clock_c, clock_h, clock_m, clock_lab, P_a, noisy_a, header_a)
        self.add(tile_a, c_roi, scan_box, clock_c, clock_h, clock_m, clock_lab, P_a, noisy_a)

        flat_badge = chip("flat ≠ quiet", color=GOLD, size=24, pad=0.12).move_to([2.55, 1.88, 0.0])
        self.at("a flat trace")
        self.play(FadeIn(flat_badge), run_time=0.6)

        noise_lbl = T("noise hides small signal", size=22, color=FLUOR).move_to([2.55, -3.05, 0.0])
        self.at("wider fields")
        self.play(box_w.animate.set_value(3.85), noise_amp.animate.set_value(0.24), run_time=2.3, rate_func=linear)
        self.at("flicker hides")
        self.play(noise_amp.animate.set_value(0.32), FadeIn(noise_lbl), run_time=1.0, rate_func=linear)

        # ---- Clean horizontal wipe into PART B ----
        self.at("Third")
        self.play(
            FadeOut(tile_a), FadeOut(c_roi), FadeOut(scan_box),
            FadeOut(clock_c), FadeOut(clock_h), FadeOut(clock_m), FadeOut(clock_lab),
            FadeOut(P_a), FadeOut(noisy_a), FadeOut(header_a),
            FadeOut(flat_badge), FadeOut(noise_lbl),
            run_time=0.50
        )

        # ---- PART B: Indirect readout ----
        header_b = chip("3 / 3  Indirect readout", color=FLUOR, size=26, pad=0.14).move_to([0.65, 2.85, 0.0])
        zoom_cell_meta = {"cx": 110.0, "cy": 100.0, "r": 38.0, "inner": 0.48, "bright": 165.0, "aspect": 1.0, "angle": 0.2}
        rgb_b, _ = make_tp_tile_data(w_px=220, h_px=200, cells=[zoom_cell_meta], seed=1103,
                                     noise_std=10.0, neuropil=16.0, bg_level=8.0)
        tile_b = build_tp_tile(rgb_b, 3.9, 3.55, center=(-4.05, -0.55, 0.0), border_color=TEXT, border_width=2.0)
        zc_pos = tp_cell_pos(tile_b, zoom_cell_meta)
        zc_r = tp_cell_radius(tile_b, zoom_cell_meta)

        # Two aligned stacked tracks sharing same time axis (no numeric ticks)
        tx0, tx1 = -0.85, 6.05
        # Top track: electrical probe (spikes)
        sp_y0, sp_y1 = 0.20, 1.55
        sp_axis = Line([tx0, sp_y0, 0.0], [tx1, sp_y0, 0.0], color=GREY, stroke_width=2.2)
        sp_lbl = T("electrical probe (spikes)", size=22, color=GOLD, weight=BOLD).move_to([tx0 + 0.05, sp_y1 + 0.20, 0.0], aligned_edge=LEFT)
        # Bottom track: glow trace (indirect)
        gl_y0, gl_y1 = -1.85, -0.40
        gl_axis = Line([tx0, gl_y0, 0.0], [tx1, gl_y0, 0.0], color=GREY, stroke_width=2.2)
        gl_lbl = T("glow trace (indirect)", size=22, color=FLUOR, weight=BOLD).move_to([tx0 + 0.05, gl_y1 + 0.18, 0.0], aligned_edge=LEFT)
        time_lbl = T("time", size=22, color=GREY).move_to([(tx0 + tx1) / 2, gl_y0 - 0.34, 0.0])

        # Slower noisy GREEN rise-and-decay wave
        P_gl = Plot(box=(tx0, tx1, gl_y0, gl_y1), xr=(0, 10), yr=(0, 1.1), xticks=[], yticks=[], xlabel="", ylabel="")
        P_gl.set_opacity(0)  # geometry helper only
        rng_b = np.random.default_rng(1104)
        xs_b = np.linspace(0.0, 10.0, 120)
        n_b = rng_b.normal(0.0, 0.032, len(xs_b))
        glow_pts = [P_gl.pt(x, np.clip(0.14 + 0.80 * _calcium_shape(x, t0=2.55, tau_rise=0.45, tau_decay=2.2) + nb, 0.05, 1.05))
                    for x, nb in zip(xs_b, n_b)]
        glow_wave = VMobject(stroke_color=FLUOR, stroke_width=3.8, fill_opacity=0)
        glow_wave.set_points_as_corners(glow_pts)
        glow_wave.layout_ok = True

        self.play(FadeIn(header_b), FadeIn(tile_b), FadeIn(sp_axis), FadeIn(sp_lbl),
                  FadeIn(gl_axis), FadeIn(gl_lbl), FadeIn(time_lbl), run_time=0.55)

        self.at("glow is a slower")
        self.play(Create(glow_wave), run_time=1.8, rate_func=linear)

        # Thin clean glass pipette outline pressed gently against outside edge of cell (never piercing it)
        edge_pt = zc_pos + RIGHT * (zc_r * 1.02)
        pipette = Polygon(
            edge_pt + UP * 0.03,
            edge_pt + DOWN * 0.03,
            edge_pt + RIGHT * 1.35 + UP * 0.42,
            edge_pt + RIGHT * 1.35 + UP * 0.64,
            fill_color=TEXT, fill_opacity=0.22, stroke_color=TEXT, stroke_width=2.2
        )
        pipette.layout_ok = True
        probe_lab = T("electrical probe", size=22, color=TEXT).next_to(tile_b.border, DOWN, buff=0.16)

        # Crisp sharp vertical spike ticks on top track directly ahead of the slower GREEN glow wave
        spike_xs = [2.15, 2.30, 2.44, 2.58]
        spike_ticks = VGroup(*[
            Line([tx0 + (sx / 10.0) * (tx1 - tx0), sp_y0 + 0.04, 0.0],
                 [tx0 + (sx / 10.0) * (tx1 - tx0), sp_y0 + 1.15, 0.0],
                 color=GOLD, stroke_width=3.8)
            for sx in spike_xs
        ])
        for st in spike_ticks:
            st.layout_ok = True

        self.at("check it against")
        self.play(FadeIn(pipette), FadeIn(probe_lab), run_time=0.65)
        self.at("direct electrical")
        self.play(LaggedStart(*[Create(st) for st in spike_ticks], lag_ratio=0.18), run_time=0.95)
        self.finish()


# ------------------------------------------------------------------ S13: Close
class S13Close(SpokenScene):
    def construct(self):
        # Corner badge grows into the full HopLadder at frame left (here=3)
        mini = level_badge(3)
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.95, y_bottom=-2.65, spacing=1.50, text_w=6.25,
                        hex_h=0.72, level_size=22, title_size=22)

        # Tissue block at right with objective lens + single CRIMSON cone sweeping together cleanly
        tissue = make_tissue_block(center=(4.15, -0.35, 0.0), w=4.1, h=4.3, show_cells=True, seed=21)
        # Ensure no cells touch or overlap inside this narrower tissue block
        for i in range(len(tissue.cells)):
            for j in range(i + 1, len(tissue.cells)):
                ci, cj = tissue.cells[i], tissue.cells[j]
                dy = abs(ci.get_center()[1] - cj.get_center()[1])
                if dy < (ci.height + cj.height) * 0.55:
                    dx = cj.get_center()[0] - ci.get_center()[0]
                    min_dx = (ci.width + cj.width) * 0.5 + 0.16
                    if abs(dx) < min_dx:
                        push = (min_dx - abs(dx)) * 0.5
                        sgn = 1.0 if dx >= 0 else -1.0
                        ci.shift(LEFT * sgn * push)
                        cj.shift(RIGHT * sgn * push)
        y_focus = tissue.cy - 0.55
        y_lens_bot = tissue.top_y + 0.55
        fx = ValueTracker(3.10)
        obj = always_redraw(lambda: make_objective_lens(
            [fx.get_value(), y_lens_bot + 0.28, 0.0], width=1.8, height=0.42
        ))
        cone = always_redraw(lambda: hyperbolic_cone_polygon(
            fx.get_value(), y_focus, y_lens_bot, tissue.bot_y + 0.12, w0=0.09, z_r=0.46, color=IR, opacity=0.28
        ))
        spot = always_redraw(lambda: VGroup(
            Circle(radius=0.28, fill_color=FLUOR, fill_opacity=0.38, stroke_width=0).move_to([fx.get_value(), y_focus, 0.0]),
            Dot([fx.get_value(), y_focus, 0.0], radius=0.09, color=FLUOR),
        ))
        tag = scope_tag("schematic")

        self.add(mini, tissue, cone, obj, spot, tag)

        # Fill rung titles on single-word cues from TASK.md (all within first ~3.2 s)
        self.at("2")
        self.play(ReplacementTransform(mini, lad), FadeIn(lad.fill(0, "Light only one deep pinpoint")),
                  fx.animate.set_value(3.10), run_time=0.75)

        self.at("microscopy")
        self.play(FadeIn(lad.fill(1, "Two infrared photons light one spot")),
                  fx.animate.set_value(3.85), run_time=0.75)

        self.at("cells")
        self.play(FadeIn(lad.fill(2, "Divide glow change by resting baseline")),
                  fx.animate.set_value(4.55), run_time=0.65)

        self.at("in")
        self.play(FadeIn(lad.fill(3, "Check background, noise and spikes")),
                  fx.animate.set_value(5.15), run_time=0.75)

        self.play(fx.animate.set_value(3.25), run_time=2.2, rate_func=smooth)
        self.finish()


# ------------------------------------------------------------------ S14: End Card
class S14End(EndCard):
    LINE = "Two-photon microscopy watches living cells\ndeep in tissue by making only one pinpoint glow."
