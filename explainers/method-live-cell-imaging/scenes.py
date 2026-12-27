"""
Live-Cell Time-Lapse Imaging (method-live-cell-imaging-ladder)

COLOUR MAP (one colour per concept, used across every scene):
  CREAM      #EDE6D6  living untagged cell outlines, DNA bar, dark-control border
  GRAY_FIX   #7A818D  fixed / dead / frozen cells and rigid photo frame
  GREEN_GFP  #5CE65C  GFP gene segment, GFP tag dots, glowing green protein, emitted green light
  BLUE_EX    #4A8BFF  blue excitation light, flashes, light-sheet plane
  TEAL       #3FB8C0  tracking path, Cell A (distance/time comparison), ladder Deeper/Simpler accent
  AMBER      #FF9F1C  Cell B (distance/time comparison, distinct from GOLD)
  GOLD       #D4A843  active ladder rung, level name, highlight, mature organelle rim
  CORAL      #FF6B5E  phototoxicity / light damage ONLY
  WARM_STAGE #E08E45  warm stage chamber double frame and thermometer
  VIOLET     #B49BFF  background autofluorescence haze (untagged control)
  MAGENTA    #E066C0  immature organelle rim (shifts smoothly to GOLD)
  TEXT       #E8EAF0  primary text, neutral pause icon, equations

ONE WORLD CARRIED:
  A circular microscope view of a dish of schematic living cells, viewed from above
  (and in side view once for the light sheet), linked to clocks, interval rulers, tracks,
  and a computed distance-vs-time plot.

SCENE-BY-SCENE MOTION (what changes and what computes it):
  s00_g7_hook       7 living cells drift smoothly inside the dish; a flash locks them in a rigid GRAY frame and '?' chips pulse beside two cells.
  s01_title         Standard TitleCard.
  s02_g7_flipbook   Frozen photo shrinks left; living dish moves center; clock ticks 0/5/10/15 min snapping 4 frame cards with a cell moving right; playback glides the cell through the exact same positions.
  s03_hs_gfp        Hex hops 0->1; fixing droplet freezes one cell GRAY then fades; living cell gains GREEN GFP gene segment; brief BLUE flash + filter passes GREEN into eyepiece; eyepiece expands into 4-frame realistic GFP fluorescence filmstrip with white corner bracket tracking the hero cell moving and splitting.
  s04_hs_stage      Beat 1: painted plate_stage_chamber.png with warm-orange outline, thermometer chip, and 'warm chamber' label; Beat 2: stacked realistic fluorescence filmstrips (6 tight 30 s chromosome frames dimming right vs 3 sparse 5 min bright GFP cell frames).
  s06_col_track     Hex hops 1->2; realistic GFP dish with live TEAL centroid-ring tracking + '1. moved' + '2. split' branching tracks synced to dark tracking readout plot with micro-jitter dots and rise-over-run slope triangle.
  s07_col_predict   Same realistic GFP dish (with 10 µm bar) + dark tracking readout plot; organic TEAL Cell A (0,0)->(10,30) and AMBER Cell B (0,0)->(5,20) frame dots and tracks build in sync; question card pops.
  s08_pause         PredictPause holding exact rebuilt s07_col_predict final frame for 4.5 s with no answer.
  s09_col_answer    Plot shifts left; Cell B pulses with AMBER answer chip; guide compares 30 vs 20 then slope angles; three equations build in right half (3 vs 4 µm/min).
  s10_grad_controls Hex hops 2->3; two side-by-side realistic GFP panels: left filmed dish receives brief BLUE flashes raising CORAL phototoxicity meter (stalls at 2 cells); right unlit dark control checked at start/end grows 2->4 cells; CORAL border + verdict pill.
  s13_close         Corner badge grows into full HopLadder while GREEN dish advances frame by frame; four rung lines fill on cues.
  s14_end           Standard EndCard with exact endLine.
"""
from bp_parts import *
from bp_ladder import HopLadder

# ── Film Colour Map ───────────────────────────────────────────────────────
CREAM = "#EDE6D6"
GRAY_FIX = "#7A818D"
GREEN_GFP = "#5CE65C"
BLUE_EX = "#4A8BFF"
AMBER = "#FF9F1C"
CORAL = "#FF6B5E"
WARM_STAGE = "#E08E45"
VIOLET = "#B49BFF"
MAGENTA = "#E066C0"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ── Shared Level Badge (TASK.md rules) ────────────────────────────────────
def level_badge(level_index=0):
    """Mini hop ladder inside x -6.3..-3.6, y 1.7..3.5 with level name to its right in GOLD bold 32.
    Returns a VGroup with attributes: .hex, .gold, .name, .rungs_y, .lx, .level_index.
    """
    lx = -6.0
    half = 0.20
    y_bot = 1.92
    spacing = 0.44
    rungs_y = [y_bot + i * spacing for i in range(4)]
    top_y = rungs_y[-1]

    rails = VGroup(*[
        Line([lx + s * half, y_bot - 0.14, 0], [lx + s * half, top_y + 0.22, 0],
             color=TEXT, stroke_width=3.2).set_cap_style(CapStyleType.ROUND)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([lx - half, ry, 0], [lx + half, ry, 0],
             color=TEXT, stroke_width=4.0).set_cap_style(CapStyleType.ROUND)
        for ry in rungs_y
    ])
    gold_rung = Line([lx - half * 0.85, rungs_y[level_index], 0],
                     [lx + half * 0.85, rungs_y[level_index], 0],
                     color=GOLD, stroke_width=5.0).set_cap_style(CapStyleType.ROUND)
    hexm = hex_mascot(0.38)
    hexm.layout_ok = True
    gold_rung.layout_ok = True
    hexm.move_to([lx, rungs_y[level_index] + hexm.height / 2 + 0.03, 0])

    name = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    name.move_to([-5.58, 2.58, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_rung, hexm, name)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_rung
    g.hex = hexm
    g.name = name
    g.rungs_y = rungs_y
    g.lx = lx
    g.level_index = level_index
    g.set_z_index(20)
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung on the mini badge, gold moving, name swapping."""
    old_name = badge.name
    new_name = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_name.move_to([-5.58, 2.58, 0], aligned_edge=LEFT)
    target_y = badge.rungs_y[new_level]
    target_hex = np.array([badge.lx, target_y + badge.hex.height / 2 + 0.03, 0])

    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(target_hex),
        badge.gold.animate.move_to([badge.lx, target_y, 0]),
        swap(old_name, new_name, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(old_name)
    badge.add(new_name)
    badge.name = new_name
    badge.level_index = new_level
    scene.play(badge.animate.scale(1.18), rate_func=there_and_back, run_time=0.22)


# ── Shared Cell & Dish Helpers ────────────────────────────────────────────
def make_cell(radius=0.38, color=CREAM, fill_opacity=0.14, stroke_width=3.0, seed=0, granules=True):
    """A rounded living cell (schematic) with subtle internal granules."""
    rng = np.random.default_rng(seed)
    pts = []
    n = 16
    for i in range(n):
        ang = i * TAU / n
        wob = 1.0 + 0.08 * np.sin(2 * ang + rng.uniform(0, TAU)) + 0.05 * np.cos(3 * ang + seed)
        pts.append([radius * wob * np.cos(ang), radius * wob * np.sin(ang), 0.0])
    body = Polygon(*pts, color=color, stroke_width=stroke_width, fill_color=color, fill_opacity=fill_opacity)
    body.round_corners(radius=radius * 0.35)
    g = VGroup(body)
    if granules:
        n_g = 3
        for k in range(n_g):
            ga = rng.uniform(0, TAU)
            gr = rng.uniform(0.18, 0.55) * radius
            dot = Dot([gr * np.cos(ga), gr * np.sin(ga), 0.0],
                      radius=radius * 0.11, color=color).set_opacity(0.45)
            dot.layout_ok = True
            g.add(dot)
    g.body = body
    return g


def make_dish(center=(0, 0, 0), radius=2.3, color=CREAM, n_cells=7, seed=7, cell_color=CREAM,
              cell_radius=0.36, fill_color="#161B26", fill_opacity=0.92, stroke_width=4.0):
    """Circular microscope view of a dish containing schematic living cells."""
    c = np.array(center, dtype=float)
    rim = Circle(radius=radius, color=color, stroke_width=stroke_width,
                 fill_color=fill_color, fill_opacity=fill_opacity).move_to(c)
    inner_ring = Circle(radius=radius * 0.94, color=color, stroke_width=1.5,
                        stroke_opacity=0.25, fill_opacity=0).move_to(c)
    rng = np.random.default_rng(seed)
    cells = VGroup()
    placed = []
    attempts = 0
    while len(placed) < n_cells and attempts < 200:
        attempts += 1
        ang = rng.uniform(0, TAU)
        dist = np.sqrt(rng.uniform(0.05, 0.62)) * radius
        pos = np.array([dist * np.cos(ang), dist * np.sin(ang), 0.0])
        if all(np.linalg.norm(pos - p) > cell_radius * 2.15 for p in placed):
            placed.append(pos)
            cell = make_cell(radius=cell_radius, color=cell_color, seed=seed + len(placed) * 13)
            cell.move_to(c + pos)
            cells.add(cell)
    dish = VGroup(rim, inner_ring, cells)
    dish.rim = rim
    dish.cells = cells
    dish.center_pt = c
    dish.radius = radius
    return dish


def attach_cell_drift(cells, frozen_tracker=None, amp=0.10, seed=11):
    """Gentle computed sinusoidal drift for living cells inside a dish."""
    rng = np.random.default_rng(seed)
    bases = [cell.get_center().copy() for cell in cells]
    freqs = [(rng.uniform(0.55, 1.05), rng.uniform(0.50, 0.95)) for _ in cells]
    phases = [(rng.uniform(0, TAU), rng.uniform(0, TAU)) for _ in cells]
    state = {"t": 0.0}

    def drift(mob, dt):
        if frozen_tracker is not None and frozen_tracker.get_value() > 0.5:
            return
        state["t"] += dt
        t = state["t"]
        for i, cell in enumerate(mob):
            fx, fy = freqs[i]
            px, py = phases[i]
            cell.move_to(bases[i] + np.array([
                amp * np.sin(fx * t + px),
                amp * np.cos(fy * t + py),
                0.0,
            ]))

    cells.add_updater(drift)
    return drift


def dim_dish_anims(dish, stroke_op=0.45, cell_fill_op=0.06):
    """Dim a dish without filling its dark interior circle with opaque grey."""
    anims = [dish.rim.animate.set_stroke(opacity=stroke_op)]
    if len(dish) > 1 and isinstance(dish[1], Circle):
        anims.append(dish[1].animate.set_stroke(opacity=stroke_op * 0.4))
    for c in dish.cells:
        anims.append(c.body.animate.set_stroke(opacity=stroke_op).set_fill(opacity=cell_fill_op))
        for sub in c[1:]:
            anims.append(sub.animate.set_opacity(stroke_op * 0.7))
    return anims


# ── Realistic GFP Fluorescence Micrograph Helpers (deterministic numpy/PIL) ──
def _gauss_lobe(X, Y, cx, cy, sx, sy, angle=0.0):
    dx = X - cx
    dy = Y - cy
    ca, sa = np.cos(angle), np.sin(angle)
    xr = dx * ca + dy * sa
    yr = -dx * sa + dy * ca
    return np.exp(-0.5 * ((xr / max(sx, 1e-4)) ** 2 + (yr / max(sy, 1e-4)) ** 2))


def _box_blur_2d(arr, radius=2, passes=2):
    if radius <= 0:
        return arr
    out = arr.astype(np.float32)
    k = 2 * radius + 1
    for _ in range(passes):
        # Horizontal pass
        p = np.pad(out, ((0, 0), (radius, radius)), mode="edge")
        cs = np.cumsum(p, axis=1)
        out = (cs[:, k - 1:] - np.pad(cs[:, :-k], ((0, 0), (1, 0)))) / k
        # Vertical pass
        p = np.pad(out, ((radius, radius), (0, 0)), mode="edge")
        cs = np.cumsum(p, axis=0)
        out = (cs[k - 1:, :] - np.pad(cs[:-k, :], ((1, 0), (0, 0)))) / k
    return out


def _draw_single_cell_field(X, Y, cx, cy, rx, ry, angle, intensity, rng, granules=True, nuclear_dimple=True):
    # Irregular layered radial-gradient cytoplasm from 3 overlapping lobes
    f = 0.78 * _gauss_lobe(X, Y, cx, cy, rx, ry, angle)
    for _ in range(3):
        ox = rng.uniform(-0.28, 0.28) * rx
        oy = rng.uniform(-0.28, 0.28) * ry
        f += 0.24 * _gauss_lobe(X, Y, cx + ox, cy + oy, rx * rng.uniform(0.55, 0.85), ry * rng.uniform(0.55, 0.85), angle + rng.uniform(-0.6, 0.6))
    # Subtle soft outer halo
    f += 0.16 * _gauss_lobe(X, Y, cx, cy, rx * 1.45, ry * 1.45, angle)
    # Soft cytoplasm profile (flatter bright interior, crisp smooth falloff)
    f = np.clip(f, 0.0, 1.8)
    body = np.tanh(f * 1.25)
    # Subtle inner membrane rim bump
    if nuclear_dimple:
        nuc = _gauss_lobe(X, Y, cx + rng.uniform(-0.1, 0.1) * rx, cy + rng.uniform(-0.1, 0.1) * ry,
                          rx * 0.34, ry * 0.34, angle)
        body = body * (1.0 - 0.18 * nuc)
    # Bright inner granules / puncta
    if granules:
        for _ in range(4):
            ga = rng.uniform(0, TAU)
            gr = rng.uniform(0.15, 0.55)
            gx = cx + gr * rx * np.cos(ga)
            gy = cy + gr * ry * np.sin(ga)
            body += 0.42 * _gauss_lobe(X, Y, gx, gy, rx * 0.14, ry * 0.14, 0.0)
    return np.clip(body * intensity, 0.0, 2.0)


def render_gfp_micrograph(w=320, h=320, cells=(), seed=7, brightness=1.0, noise_std=5.8, vignette=0.52):
    """Render a realistic near-black GFP fluorescence micrograph as an (h, w, 3) uint8 array."""
    rng = np.random.default_rng(seed)
    xs = np.linspace(0.0, 1.0, w, dtype=np.float32)
    ys = np.linspace(0.0, 1.0, h, dtype=np.float32)
    X, Y = np.meshgrid(xs, ys)

    sharp = np.zeros((h, w), dtype=np.float32)
    blurred = np.zeros((h, w), dtype=np.float32)

    for c in cells:
        cx, cy = c["pos"]
        rx = c.get("rx", 0.075)
        ry = c.get("ry", 0.060)
        ang = c.get("angle", 0.0)
        inten = c.get("intensity", 1.0) * brightness
        split = c.get("split", 0.0)
        blur_r = c.get("blur", 0)
        gran = c.get("granules", True)
        c_rng = np.random.default_rng(c.get("seed", seed + 17))

        if split <= 0.05:
            field = _draw_single_cell_field(X, Y, cx, cy, rx, ry, ang, inten, c_rng, granules=gran)
        elif split < 0.85:
            # Rounding up / dumbbell with two bright separating inner spots
            sep = 0.045 * (split / 0.55)
            f1 = _draw_single_cell_field(X, Y, cx - sep * 0.8, cy - sep * 0.25, rx * 0.92, ry * 0.98, ang, inten * 0.88, c_rng, granules=False, nuclear_dimple=False)
            f2 = _draw_single_cell_field(X, Y, cx + sep * 0.8, cy + sep * 0.25, rx * 0.92, ry * 0.98, ang, inten * 0.88, c_rng, granules=False, nuclear_dimple=False)
            # Bright separating inner spots
            spot1 = 0.72 * inten * _gauss_lobe(X, Y, cx - sep * 0.9, cy - sep * 0.28, rx * 0.28, ry * 0.28, 0.0)
            spot2 = 0.72 * inten * _gauss_lobe(X, Y, cx + sep * 0.9, cy + sep * 0.28, rx * 0.28, ry * 0.28, 0.0)
            field = np.maximum(f1, f2) + 0.35 * np.minimum(f1, f2) + spot1 + spot2
        else:
            # Two distinct daughter cells side by side
            sep = 0.088
            f1 = _draw_single_cell_field(X, Y, cx - sep * 0.85, cy - sep * 0.32, rx * 0.80, ry * 0.80, ang - 0.2, inten * 0.98, c_rng, granules=gran)
            f2 = _draw_single_cell_field(X, Y, cx + sep * 0.85, cy + sep * 0.32, rx * 0.80, ry * 0.80, ang + 0.2, inten * 0.98, c_rng, granules=gran)
            field = np.maximum(f1, f2) + 0.15 * np.minimum(f1, f2)

        if blur_r > 0:
            blurred += _box_blur_2d(field, radius=int(blur_r), passes=2) * 0.55
        else:
            sharp += field

    sig = np.clip(sharp + blurred, 0.0, 2.2)

    # Map intensity to rich fluorescence green with hot core leaning pale mint-white
    core = np.clip((sig - 0.78) * 1.15, 0.0, 1.0)
    r_ch = 5.0 + 48.0 * np.clip(sig, 0.0, 1.0) + 150.0 * core
    g_ch = 9.0 + 215.0 * np.clip(sig * 0.95, 0.0, 1.0) + 38.0 * core
    b_ch = 7.0 + 58.0 * np.clip(sig, 0.0, 1.0) + 140.0 * core

    # Camera sensor noise (fine Gaussian + faint Poisson-like read noise)
    noise = rng.normal(0.0, noise_std, size=(h, w)).astype(np.float32)
    r_ch += noise * 0.75
    g_ch += noise * 1.10
    b_ch += noise * 0.85

    # Soft corner vignette
    dist2 = ((X - 0.5) * 1.55) ** 2 + ((Y - 0.5) * 1.55) ** 2
    vig = np.clip(1.0 - vignette * dist2, 0.28, 1.0)

    rgb = np.stack([r_ch * vig, g_ch * vig, b_ch * vig], axis=-1)
    return np.clip(rgb, 0, 255).astype(np.uint8)


def render_chromo_micrograph(w=220, h=180, sep=0.05, brightness=1.0, seed=11, noise_std=6.2):
    """Realistic near-black fluorescence frame showing paired GREEN chromosome bundles pulling apart."""
    rng = np.random.default_rng(seed)
    xs = np.linspace(0.0, 1.0, w, dtype=np.float32)
    ys = np.linspace(0.0, 1.0, h, dtype=np.float32)
    X, Y = np.meshgrid(xs, ys)

    # Very faint cell outline halo around center
    halo = 0.20 * brightness * _gauss_lobe(X, Y, 0.5, 0.5, 0.34, 0.32, 0.0)
    halo = np.clip(halo, 0.0, 0.32)

    # Two clusters of short elongated chromosome bars pulling apart from x=0.5
    chromo = np.zeros((h, w), dtype=np.float32)
    for side in (-1.0, 1.0):
        cx = 0.5 + side * sep
        for k, (oy, ang, ln) in enumerate([
            (-0.14, 0.18 * side, 0.048),
            (-0.04, -0.10 * side, 0.058),
            (0.06, 0.12 * side, 0.055),
            (0.15, -0.16 * side, 0.045),
        ]):
            ox = rng.uniform(-0.012, 0.012)
            chromo += 1.05 * _gauss_lobe(X, Y, cx + ox, 0.5 + oy, ln, 0.020, ang)

    chromo = np.clip(chromo * brightness, 0.0, 2.0)
    sig = np.clip(halo + chromo, 0.0, 2.0)
    core = np.clip((sig - 0.75) * 1.1, 0.0, 1.0)
    r_ch = 5.0 + 46.0 * np.clip(sig, 0.0, 1.0) + 145.0 * core
    g_ch = 9.0 + 220.0 * np.clip(sig * 0.96, 0.0, 1.0) + 35.0 * core
    b_ch = 7.0 + 54.0 * np.clip(sig, 0.0, 1.0) + 135.0 * core

    noise = rng.normal(0.0, noise_std, size=(h, w)).astype(np.float32)
    dist2 = ((X - 0.5) * 1.5) ** 2 + ((Y - 0.5) * 1.5) ** 2
    vig = np.clip(1.0 - 0.55 * dist2, 0.30, 1.0)
    rgb = np.stack([(r_ch + noise * 0.75) * vig, (g_ch + noise * 1.05) * vig, (b_ch + noise * 0.8) * vig], axis=-1)
    return np.clip(rgb, 0, 255).astype(np.uint8)


def make_corner_bracket(center, size=0.68, arm=0.18, color=WHITE, stroke_width=3.2):
    """Crisp white 4-corner tracking bracket around a hero cell."""
    c = np.array(center, dtype=float)
    h = size / 2.0
    g = VGroup()
    for sx in (-1, 1):
        for sy in (-1, 1):
            corner = c + np.array([sx * h, sy * h, 0.0])
            g.add(
                Line(corner, corner + np.array([-sx * arm, 0.0, 0.0]), color=color, stroke_width=stroke_width),
                Line(corner, corner + np.array([0.0, -sy * arm, 0.0]), color=color, stroke_width=stroke_width),
            )
    g.layout_ok = True
    return g


def uv_to_img(img_mob, u, v):
    """Convert normalized micrograph (u, v) with u in [0,1] left->right and v in [0,1] top->bottom to scene coords."""
    cx, cy, _ = img_mob.get_center()
    w, h = img_mob.width, img_mob.height
    return np.array([cx + (u - 0.5) * w, cy + (0.5 - v) * h, 0.0])


def make_dark_plot_grid(P, nx=4, ny=4, color=GREY, opacity=0.18):
    """Subtle minor gridlines inside a Plot box."""
    grid = VGroup()
    x0, x1 = P.xr
    y0, y1 = P.yr
    for i in range(1, nx):
        xv = x0 + (x1 - x0) * i / nx
        grid.add(Line(P.pt(xv, y0), P.pt(xv, y1), color=color, stroke_width=1.0, stroke_opacity=opacity))
    for j in range(1, ny):
        yv = y0 + (y1 - y0) * j / ny
        grid.add(Line(P.pt(x0, yv), P.pt(x1, yv), color=color, stroke_width=1.0, stroke_opacity=opacity))
    grid.layout_ok = True
    return grid


def make_tracking_dish_bg(width=5.1, height=4.4, center=(-3.55, -0.55, 0.0), cells=(), seed=29):
    """Reusable realistic GFP micrograph dish panel matching s03_hs_gfp."""
    arr = render_gfp_micrograph(w=380, h=328, cells=cells, seed=seed, noise_std=5.5, vignette=0.52)
    img = ImageMobject(arr)
    img.set_width(width)
    img.stretch_to_fit_height(height)
    img.move_to(center)
    frame = Rectangle(width=width, height=height, color=GRAY_FIX, stroke_width=2.8, fill_opacity=0).move_to(center)
    frame.layout_ok = True
    return img, frame


def _s03_neighbors():
    return [
        dict(pos=(0.18, 0.24), rx=0.072, ry=0.058, angle=0.3, intensity=0.58, blur=3, seed=101),
        dict(pos=(0.82, 0.22), rx=0.068, ry=0.055, angle=-0.4, intensity=0.52, blur=3, seed=102),
        dict(pos=(0.24, 0.78), rx=0.078, ry=0.062, angle=0.5, intensity=0.72, blur=0, seed=103),
        dict(pos=(0.76, 0.79), rx=0.065, ry=0.052, angle=-0.2, intensity=0.48, blur=4, seed=104),
    ]


# ── S00: Hook (no level badge per TASK.md) ────────────────────────────────
class S00G7Hook(SpokenScene):
    def construct(self):
        dish = make_dish(center=(0, 0.12, 0), radius=2.55, n_cells=7, seed=7,
                         cell_color=CREAM, cell_radius=0.38)
        frozen = ValueTracker(0.0)
        attach_cell_drift(dish.cells, frozen_tracker=frozen, amp=0.14, seed=21)

        tag = scope_tag("schematic")
        self.add(dish, tag)

        # Let cells drift visibly before the camera freeze
        self.at("photo freezes")
        flash = Circle(radius=2.55, color=WHITE, fill_color=WHITE, fill_opacity=0.85, stroke_width=0).move_to([0, 0.12, 0])
        photo_frame = RoundedRectangle(corner_radius=0.06, width=5.55, height=5.55,
                                       color=GRAY_FIX, stroke_width=10, fill_opacity=0).move_to([0, 0.12, 0])
        frozen.set_value(1.0)
        self.play(FadeIn(flash, run_time=0.10), Create(photo_frame, run_time=0.25))
        self.play(
            FadeOut(flash, run_time=0.35),
            dish.rim.animate.set_stroke(color=GRAY_FIX),
            *[c.body.animate.set_stroke(color=GRAY_FIX).set_fill(color=GRAY_FIX, opacity=0.18) for c in dish.cells],
            run_time=0.45,
        )

        # Small '?' chips pop beside two cells on 'hiding what moves or divides'
        self.at("hiding what moves")
        c1, c2 = dish.cells[0], dish.cells[3]
        q1 = boxed_label("?", color=GOLD, size=30, box=(0.56, 0.56), pad=0.08, fill_opacity=0.10)
        q2 = boxed_label("?", color=GOLD, size=30, box=(0.56, 0.56), pad=0.08, fill_opacity=0.10)
        q1.box.set_fill(color=BG, opacity=0.92)
        q2.box.set_fill(color=BG, opacity=0.92)
        q1.next_to(c1, RIGHT, buff=0.28)
        q2.next_to(c2, LEFT, buff=0.30).shift(DOWN * 0.25)
        self.play(FadeIn(q1, scale=0.7), FadeIn(q2, scale=0.7), run_time=0.4)

        # Gentle pulse through the question
        q_t = {"t": 0.0}
        def q_pulse(mob, dt):
            q_t["t"] += dt
            w = 2.6 + 2.0 * np.sin(5.0 * q_t["t"])
            q1.box.set_stroke(width=w)
            q2.box.set_stroke(width=w)
        q_driver = Mobject()
        q_driver.add_updater(q_pulse)
        self.add(q_driver)

        self.at("watch living cells")
        hook_q = fit_text("How can scientists watch living cells change?", max_w=9.8, size=30, color=GOLD)
        hook_q.move_to([0, -3.28, 0])
        self.play(FadeIn(hook_q, shift=UP * 0.12), run_time=0.5)
        self.finish()


# ── S01: Title Card ───────────────────────────────────────────────────────
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Live-Cell Time-Lapse Imaging"


# ── S02: Grade 7 — Flipbook ───────────────────────────────────────────────
class S02G7Flipbook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        # Start with the frozen GRAY snapshot from S00
        frozen_dish = make_dish(center=(0, -0.1, 0), radius=2.3, n_cells=7, seed=7,
                                cell_color=GRAY_FIX, cell_radius=0.33, color=GRAY_FIX)
        photo_frame = RoundedRectangle(corner_radius=0.06, width=4.9, height=4.9,
                                       color=GRAY_FIX, stroke_width=8, fill_opacity=0).move_to([0, -0.1, 0])
        frozen_grp = VGroup(frozen_dish, photo_frame)
        frozen_lbl = T("1 photo", size=24, color=GRAY_FIX).next_to(photo_frame, DOWN, buff=0.14)

        # Living dish + schematic lens
        living_center = np.array([-2.3, -0.55, 0.0])
        living_dish = make_dish(center=living_center, radius=1.95, n_cells=6, seed=13,
                                cell_color=CREAM, cell_radius=0.28)
        # Hero cell whose exact position is computed from time t in [0, 15] min
        def hero_pos(t_min):
            frac = np.clip(t_min / 15.0, 0.0, 1.0)
            return living_center + np.array([-1.05 + 2.1 * frac, 0.18 * np.sin(frac * PI), 0.0])

        t_min = ValueTracker(0.0)
        hero = make_cell(radius=0.30, color=GOLD, fill_opacity=0.22, stroke_width=3.5, seed=99)
        hero.move_to(hero_pos(0.0))
        # Clear any background cell near hero path
        for c in list(living_dish.cells):
            if abs(c.get_center()[1] - living_center[1]) < 0.72:
                living_dish.cells.remove(c)
        living_dish.cells.add(hero)

        # Schematic microscope lens above dish
        lens = VGroup(
            Polygon([-0.55, 0.55, 0], [0.55, 0.55, 0], [0.28, 0.0, 0], [-0.28, 0.0, 0],
                    color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.12),
            Line([-0.28, 0.0, 0], [0.28, 0.0, 0], color=BLUE_EX, stroke_width=4.0),
        ).move_to(living_center + UP * 2.25)

        tag = scope_tag("schematic")
        self.add(badge, frozen_grp, tag)

        # Slide frozen snapshot left & shrink; living dish moves center-left
        self.play(
            frozen_grp.animate.scale(0.32).move_to([-5.0, -1.65, 0]),
            FadeIn(living_dish, shift=RIGHT * 0.3),
            FadeIn(lens, shift=DOWN * 0.2),
            run_time=0.9,
        )
        frozen_lbl.next_to(frozen_grp, DOWN, buff=0.12)
        self.play(FadeIn(frozen_lbl), run_time=0.3)

        # Flipbook frame cards in a clean 2x2 grid beside dish (no overlap, labels always >= 22 pt)
        self.at("flipbook for living cells")
        times = [0, 5, 10, 15]
        cards = VGroup()
        card_pos = [
            np.array([2.05, 0.68, 0.0]),
            np.array([4.45, 0.68, 0.0]),
            np.array([2.05, -1.02, 0.0]),
            np.array([4.45, -1.02, 0.0]),
        ]
        for i, tm in enumerate(times):
            card_bg = RoundedRectangle(corner_radius=0.10, width=2.05, height=1.38,
                                       color=CREAM, stroke_width=2.6, fill_color="#161B26", fill_opacity=0.95)
            card_bg.move_to(card_pos[i])
            lbl = M(f"{tm} min", size=22, color=TEXT).move_to(card_bg.get_top() + DOWN * 0.24)
            # Mini cell inside card matching exact fractional position
            mini_x = (card_bg.get_center()[0] - 0.68) + 1.36 * (tm / 15.0)
            mini_y = card_bg.get_center()[1] - 0.18 + 0.12 * np.sin((tm / 15.0) * PI)
            mini_dot = Dot([mini_x, mini_y, 0.0], radius=0.16, color=GOLD, stroke_color=TEXT, stroke_width=1.5)
            mini_dot.layout_ok = True
            track_line = Line([card_bg.get_left()[0] + 0.24, card_bg.get_center()[1] - 0.18, 0.0],
                              [card_bg.get_right()[0] - 0.24, card_bg.get_center()[1] - 0.18, 0.0],
                              color=GREY, stroke_width=1.5, stroke_opacity=0.35)
            cards.add(VGroup(card_bg, track_line, lbl, mini_dot))

        # Clock readout synchronized to t_min
        clock = counter("{:2.0f} min", t_min, at=[3.25, 2.52, 0], size=34, color=GOLD)
        clock_lbl = T("interval: 5 min", size=24, color=TEXT).move_to([3.25, 2.02, 0])
        self.play(FadeIn(clock), FadeIn(clock_lbl), run_time=0.45)

        # Gentle drift of non-hero cells so the living dish feels alive before snapshots
        other_cells = VGroup(*[c for c in living_dish.cells if c is not hero])
        attach_cell_drift(other_cells, amp=0.07, seed=17)

        # Snap frame cards on each tick
        self.at("camera snaps")
        hero.add_updater(lambda m: m.move_to(hero_pos(t_min.get_value())))
        for i, tm in enumerate(times):
            if i == 0:
                self.play(FadeIn(cards[i], scale=0.85), run_time=0.55)
            else:
                self.play(t_min.animate.set_value(tm), run_time=0.75, rate_func=smooth)
                snap_flash = lens[1].copy().set_stroke(color=WHITE, width=10)
                self.play(FadeIn(snap_flash, run_time=0.08), FadeIn(cards[i], scale=0.85, run_time=0.35))
                self.play(FadeOut(snap_flash, run_time=0.18))

        # Play those frames smoothly into continuous movie playback (highlight each card in sequence)
        self.at("turns slow cell motion")
        play_lbl = T("playback movie", size=28, color=TEAL, weight=BOLD).move_to([3.25, -2.18, 0])
        # Reset cleanly to 0 min before playback starts (no backward sweep through 10 min)
        t_min.set_value(0.0)
        self.play(
            FadeIn(play_lbl),
            cards[0][0].animate.set_stroke(color=GOLD, width=5.0),
            *[cards[j][0].animate.set_stroke(color=CREAM, width=2.6) for j in range(1, 4)],
            run_time=0.45,
        )
        for i in range(1, 4):
            target_t = i * 5.0
            self.play(
                t_min.animate.set_value(target_t),
                cards[i][0].animate.set_stroke(color=GOLD, width=5.0),
                *[cards[j][0].animate.set_stroke(color=CREAM, width=2.6) for j in range(4) if j != i],
                run_time=0.65,
                rate_func=linear,
            )
        # Keep gentle smooth playback through narration end
        rem = self.narration_s - self.elapsed() - 0.1
        if rem > 0.6:
            t_min.set_value(0.0)
            self.play(
                cards[0][0].animate.set_stroke(color=GOLD, width=5.0),
                *[cards[j][0].animate.set_stroke(color=CREAM, width=2.6) for j in range(1, 4)],
                run_time=0.25,
            )
            self.play(t_min.animate.set_value(15.0), run_time=rem - 0.25, rate_func=linear)
        self.finish()


# ── S03: High School — GFP Tag, Filter & Real 4-Frame Filmstrip ──────────
class S03HsGfp(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # Start on Grade 7 so hop is visible
        self.add(badge)

        # Beat 1 (left-to-right compact setup): fixed cell -> GFP in gene -> brief blue flash + filter -> eyepiece
        self.at("fixing and staining", lead=0.1)
        fix_pos = np.array([-4.35, -0.55, 0.0])
        fix_cell = make_cell(radius=0.72, color=CREAM, seed=31).move_to(fix_pos)
        droplet = Polygon([0, 0.34, 0], [0.20, -0.05, 0], [0, -0.24, 0], [-0.20, -0.05, 0],
                          color=GRAY_FIX, fill_color=GRAY_FIX, fill_opacity=0.88, stroke_width=2)
        droplet.round_corners(radius=0.10).move_to(fix_pos + UP * 1.35)
        fix_lbl = T("fixed = dead", size=28, color=GRAY_FIX).next_to(fix_cell, DOWN, buff=0.28)
        self.add(fix_cell)
        hop_badge(self, badge, 1, run_time=0.6)

        self.play(droplet.animate.move_to(fix_pos + UP * 0.55), run_time=0.45)
        self.play(
            FadeOut(droplet, run_time=0.22),
            fix_cell.body.animate.set_stroke(color=GRAY_FIX, width=5).set_fill(color=GRAY_FIX, opacity=0.35),
            FadeIn(fix_lbl, run_time=0.32),
        )

        # On 'Instead': fixed cell quickly fades out; living cell with DNA bar + GREEN GFP segment appears
        self.at("instead", lead=0.1)
        self.play(FadeOut(VGroup(fix_cell, fix_lbl)), run_time=0.35)

        cell_pos = np.array([-1.75, -0.55, 0.0])
        cell = make_cell(radius=1.55, color=CREAM, fill_opacity=0.10, stroke_width=3.5, seed=42, granules=False)
        cell.move_to(cell_pos)
        dna_bar = RoundedRectangle(corner_radius=0.06, width=2.15, height=0.44,
                                   color=CREAM, stroke_width=2.8, fill_color=CREAM, fill_opacity=0.16)
        dna_bar.move_to(cell_pos)
        gene_lbl = T("GFP in one gene", size=28, color=GREEN_GFP).next_to(cell, DOWN, buff=0.26)
        self.play(FadeIn(cell, scale=0.92), FadeIn(dna_bar), run_time=0.55)

        self.at("green fluorescent protein")
        gfp_seg = RoundedRectangle(corner_radius=0.05, width=0.82, height=0.40,
                                   color=GREEN_GFP, stroke_width=2.8, fill_color=GREEN_GFP, fill_opacity=0.72)
        gfp_seg.move_to(dna_bar.get_center() + RIGHT * 0.20)
        gfp_txt = T("GFP", size=24, color=BG, weight=BOLD).move_to(gfp_seg)
        gfp_seg.layout_ok = True
        gfp_txt.layout_ok = True
        self.play(FadeIn(gfp_seg, scale=0.5), FadeIn(gfp_txt), FadeIn(gene_lbl), run_time=0.55)

        # Prepare Beat 1 eyepiece view (realistic GFP micrograph square)
        eyepiece_pos = np.array([3.85, -0.55, 0.0])
        neighbors = _s03_neighbors()
        hero_f1 = dict(pos=(0.30, 0.48), rx=0.092, ry=0.072, angle=0.15, intensity=1.18, split=0.0, seed=201)
        hero_f2 = dict(pos=(0.51, 0.46), rx=0.092, ry=0.072, angle=0.08, intensity=1.18, split=0.0, seed=202)
        hero_f3 = dict(pos=(0.65, 0.48), rx=0.088, ry=0.086, angle=0.05, intensity=1.22, split=0.55, seed=203)
        hero_f4 = dict(pos=(0.73, 0.48), rx=0.082, ry=0.074, angle=0.0, intensity=1.18, split=1.0, seed=204)

        arr1 = render_gfp_micrograph(w=280, h=280, cells=neighbors + [hero_f1], seed=301, noise_std=6.0)
        arr2 = render_gfp_micrograph(w=280, h=280, cells=neighbors + [hero_f2], seed=302, noise_std=6.0)
        arr3 = render_gfp_micrograph(w=280, h=280, cells=neighbors + [hero_f3], seed=303, noise_std=6.0)
        arr4 = render_gfp_micrograph(w=280, h=280, cells=neighbors + [hero_f4], seed=304, noise_std=6.0)

        eyepiece_img = ImageMobject(arr1)
        eyepiece_img.set_width(2.55)
        eyepiece_img.move_to(eyepiece_pos)
        eyepiece_border = Rectangle(width=2.55, height=2.55, color=GRAY_FIX, stroke_width=3.0, fill_opacity=0).move_to(eyepiece_pos)
        eyepiece_border.layout_ok = True
        eyepiece_lbl = T("eyepiece", size=24, color=TEXT).next_to(eyepiece_border, UP, buff=0.14)

        # Brief blue flash arrow + filter bar + green pass arrows
        self.at("brief blue flashes")
        blue_in = Arrow([-4.75, -0.55, 0], [-3.38, -0.55, 0], buff=0, color=BLUE_EX, stroke_width=8, max_tip_length_to_length_ratio=0.24)
        filter_bar = RoundedRectangle(corner_radius=0.04, width=0.20, height=2.85,
                                      color=GOLD, stroke_width=2.5, fill_color=GOLD, fill_opacity=0.70).move_to([1.25, -0.55, 0])
        filter_lbl = T("filter", size=26, color=GOLD).next_to(filter_bar, UP, buff=0.14)
        blue_stop = Line([0.05, -0.15, 0], [1.08, -0.15, 0], color=BLUE_EX, stroke_width=5)
        blue_x = VGroup(
            Line([0.92, -0.32, 0], [1.14, 0.02, 0], color=BLUE_EX, stroke_width=4),
            Line([1.14, -0.32, 0], [0.92, 0.02, 0], color=BLUE_EX, stroke_width=4),
        )
        green_pass = Arrow([1.42, -0.55, 0], [2.46, -0.55, 0], buff=0, color=GREEN_GFP, stroke_width=6, max_tip_length_to_length_ratio=0.25)

        self.play(FadeIn(filter_bar), FadeIn(filter_lbl), FadeIn(eyepiece_img), FadeIn(eyepiece_border), FadeIn(eyepiece_lbl), run_time=0.45)
        # Brief BLUE pulse: turns on briefly and turns off immediately (no always-on glow)
        self.play(GrowArrow(blue_in), Create(blue_stop), FadeIn(blue_x), run_time=0.25)
        self.play(
            cell.body.animate.set_fill(color=GREEN_GFP, opacity=0.32).set_stroke(color=GREEN_GFP, width=4.0),
            GrowArrow(green_pass),
            run_time=0.30,
        )
        self.play(FadeOut(blue_in), FadeOut(blue_stop), FadeOut(blue_x), run_time=0.22)

        # Beat 2: on 'reveal only a green glow', eyepiece expands smoothly into 4-frame fluorescence filmstrip
        self.at("reveal only a green glow")
        beat1_rest = VGroup(cell, dna_bar, gfp_seg, gfp_txt, gene_lbl, filter_bar, filter_lbl, green_pass, eyepiece_lbl)
        fw = 2.86
        gap = 0.22
        total_w = 4 * fw + 3 * gap
        xs = [-total_w / 2 + fw / 2 + i * (fw + gap) for i in range(4)]
        fy = -0.62

        strip_border = RoundedRectangle(corner_radius=0.06, width=total_w + 0.28, height=fw + 0.28,
                                        color=GRAY_FIX, stroke_width=3.2, fill_color="#0A0D10", fill_opacity=0.88).move_to([0, fy, 0])
        strip_border.layout_ok = True

        img2 = ImageMobject(arr2).set_width(fw).move_to([xs[1], fy, 0])
        img3 = ImageMobject(arr3).set_width(fw).move_to([xs[2], fy, 0])
        img4 = ImageMobject(arr4).set_width(fw).move_to([xs[3], fy, 0])
        frames_borders = VGroup(*[
            Rectangle(width=fw, height=fw, color=GRAY_FIX, stroke_width=2.0, fill_opacity=0).move_to([xs[i], fy, 0])
            for i in range(4)
        ])
        frames_borders.layout_ok = True

        headers = VGroup(*[
            T(f"frame {i + 1}", size=28, color=TEXT).move_to([xs[i], fy + fw / 2 + 0.42, 0])
            for i in range(4)
        ])
        schem_tag = T("schematic", size=24, color=GREY).move_to([5.45, 2.02, 0])

        # Expand eyepiece directly into Frame 1 position as rest of Beat 1 fades
        self.play(
            FadeOut(beat1_rest, run_time=0.45),
            FadeOut(eyepiece_border, run_time=0.25),
            eyepiece_img.animate.set_width(fw).move_to([xs[0], fy, 0]),
            run_time=0.75,
        )
        # Thin bare WHITE scale bar in bottom-right corner of first frame (no unit number yet)
        sb_p1 = np.array([xs[0] + fw / 2 - 0.78, fy - fw / 2 + 0.22, 0.0])
        sb_p2 = np.array([xs[0] + fw / 2 - 0.22, fy - fw / 2 + 0.22, 0.0])
        scale_bar = Line(sb_p1, sb_p2, color=WHITE, stroke_width=4.0)
        scale_bar.layout_ok = True

        self.play(
            FadeIn(strip_border),
            FadeIn(frames_borders),
            FadeIn(scale_bar),
            FadeIn(headers[0]),
            FadeIn(schem_tag),
            run_time=0.35,
        )
        # Bring frame 1 above strip_border background
        self.bring_to_front(eyepiece_img, scale_bar, frames_borders)

        # Pop frames 2, 3, 4 on 'snapped at set intervals'
        self.at("snapped at set")
        self.play(FadeIn(img2, shift=RIGHT * 0.12), FadeIn(headers[1]), run_time=0.45)
        self.play(FadeIn(img3, shift=RIGHT * 0.12), FadeIn(headers[2]), run_time=0.45)
        self.play(FadeIn(img4, shift=RIGHT * 0.12), FadeIn(headers[3]), run_time=0.45)
        self.bring_to_front(scale_bar, frames_borders)

        # Crisp WHITE corner brackets tracking the migrating and dividing hero cell on 'moving and dividing'
        self.at("moving and dividing")
        b1 = make_corner_bracket(uv_to_img(eyepiece_img, 0.30, 0.48), size=0.82, arm=0.20, color=WHITE, stroke_width=3.2)
        b2 = make_corner_bracket(uv_to_img(img2, 0.51, 0.46), size=0.82, arm=0.20, color=WHITE, stroke_width=3.2)
        b3 = make_corner_bracket(uv_to_img(img3, 0.65, 0.48), size=0.92, arm=0.22, color=WHITE, stroke_width=3.2)
        b4 = make_corner_bracket(uv_to_img(img4, 0.73, 0.48), size=1.06, arm=0.24, color=WHITE, stroke_width=3.2)
        self.play(FadeIn(b1, scale=1.15), run_time=0.28)
        self.play(FadeIn(b2, scale=1.15), run_time=0.28)
        self.play(FadeIn(b3, scale=1.15), run_time=0.28)
        self.play(FadeIn(b4, scale=1.15), run_time=0.28)
        self.finish()


# ── S04: High School — Warm Chamber Plate & Fluorescence Filmstrips ──────
class S04HsStage(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # Beat 1 (first ~3.5 s): painted plate plate_stage_chamber.png + warm-orange outline + thermometer chip + 'warm chamber'
        plate_path = Path("media/plate_stage_chamber.png")
        plate = ImageMobject(str(plate_path))
        plate.set_width(14.22)
        plate.move_to(ORIGIN)
        plate.set_z_index(-5)

        # Thin warm-orange highlight outline tightly matching the painted chamber top outer rim
        chamber_ring = Ellipse(width=6.45, height=3.22, color=WARM_STAGE, stroke_width=4.0, fill_opacity=0.0)
        chamber_ring.move_to([-1.78, 0.90, 0])
        chamber_ring.layout_ok = True

        # Thermometer chip & large 'warm chamber' label in clean empty right region
        temp_chip = RoundedRectangle(corner_radius=0.14, width=1.15, height=1.55,
                                     color=WARM_STAGE, stroke_width=3.0, fill_color="#12161E", fill_opacity=0.88)
        temp_chip.move_to([4.15, 0.15, 0])
        t_stem = RoundedRectangle(corner_radius=0.08, width=0.18, height=0.85, color=TEXT, stroke_width=2.2, fill_color=BG, fill_opacity=1.0).move_to([4.15, 0.30, 0])
        t_bulb = Circle(radius=0.15, color=WARM_STAGE, fill_color=WARM_STAGE, fill_opacity=1.0, stroke_width=0).move_to([4.15, -0.22, 0])
        t_fill = Rectangle(width=0.10, height=0.58, color=WARM_STAGE, fill_color=WARM_STAGE, fill_opacity=1.0, stroke_width=0).move_to([4.15, 0.15, 0])
        t_grp = VGroup(temp_chip, t_stem, t_bulb, t_fill)
        t_grp.layout_ok = True

        warm_lbl = T("warm chamber", size=34, color=WARM_STAGE, weight=BOLD).move_to([4.15, 1.48, 0])
        warm_lbl.layout_ok = True

        self.add(plate, badge)
        self.play(Create(chamber_ring), FadeIn(t_grp), FadeIn(warm_lbl), run_time=0.8)

        # Beat 2: on 'how often you take a frame', plate fades smoothly into dark ground for stacked filmstrips
        self.at("how often you take")
        self.play(
            FadeOut(plate), FadeOut(chamber_ring), FadeOut(t_grp), FadeOut(warm_lbl),
            run_time=0.65,
        )

        # Full-width stacked comparison (no 'same time span' tag, no shared timeline bar)
        fw = 1.90
        fh = 1.32
        gap = 0.14
        top_total = 6 * fw + 5 * gap
        xs6 = [-top_total / 2 + fw / 2 + i * (fw + gap) for i in range(6)]
        y_top = 0.76
        y_bot = -2.06

        schem_tag = T("schematic", size=24, color=GREY).move_to([5.55, 2.55, 0])
        top_head = T("every 30 s: chromosomes (fades)", size=28, color=CREAM).move_to([0.0, 2.16, 0])
        bot_head = T("every 5 min: slower cell (stays bright)", size=28, color=CREAM).move_to([0.0, -0.78, 0])

        # 6 tight chromosome frames pulling apart & dimming rightward
        seps = [0.055, 0.088, 0.125, 0.162, 0.200, 0.238]
        brights_initial = [1.0, 0.90, 0.78, 0.64, 0.50, 0.36]
        top_times = ["0", "30 s", "60 s", "90 s", "120 s", "150 s"]
        top_imgs = []
        top_borders = VGroup()
        top_lbls = VGroup()
        top_ticks = VGroup()
        for i in range(6):
            arr = render_chromo_micrograph(w=210, h=164, sep=seps[i], brightness=brights_initial[i], seed=400 + i)
            im = ImageMobject(arr).set_width(fw).stretch_to_fit_height(fh).move_to([xs6[i], y_top, 0])
            bd = Rectangle(width=fw, height=fh, color=GRAY_FIX, stroke_width=2.0, fill_opacity=0).move_to([xs6[i], y_top, 0])
            bd.layout_ok = True
            tl = T(top_times[i], size=24, color=TEXT).move_to([xs6[i], y_top - fh / 2 - 0.26, 0])
            tk = Line([xs6[i], y_top + fh / 2 + 0.08, 0], [xs6[i], y_top + fh / 2 + 0.32, 0], color=BLUE_EX, stroke_width=5.0)
            tk.layout_ok = True
            top_imgs.append(im)
            top_borders.add(bd)
            top_lbls.add(tl)
            top_ticks.add(tk)

        # 3 sparse GFP cell frames (exact same width & height) at left, center, right
        xs3 = [xs6[0], 0.0, xs6[5]]
        bot_times = ["0", "5 min", "10 min"]
        cell_us = [0.28, 0.52, 0.76]
        bot_imgs = []
        bot_borders = VGroup()
        bot_lbls = VGroup()
        bot_ticks = VGroup()
        nb_s = [
            dict(pos=(0.22, 0.24), rx=0.075, ry=0.065, intensity=0.45, blur=3, seed=501),
            dict(pos=(0.80, 0.78), rx=0.072, ry=0.062, intensity=0.42, blur=3, seed=502),
        ]
        for i in range(3):
            hero = dict(pos=(cell_us[i], 0.50), rx=0.115, ry=0.105, intensity=1.22, seed=520 + i)
            arr = render_gfp_micrograph(w=210, h=164, cells=nb_s + [hero], seed=550 + i, brightness=1.0, noise_std=5.6)
            im = ImageMobject(arr).set_width(fw).stretch_to_fit_height(fh).move_to([xs3[i], y_bot, 0])
            bd = Rectangle(width=fw, height=fh, color=GRAY_FIX, stroke_width=2.0, fill_opacity=0).move_to([xs3[i], y_bot, 0])
            bd.layout_ok = True
            tl = T(bot_times[i], size=24, color=TEXT).move_to([xs3[i], y_bot - fh / 2 - 0.26, 0])
            tk = Line([xs3[i], y_bot + fh / 2 + 0.08, 0], [xs3[i], y_bot + fh / 2 + 0.32, 0], color=BLUE_EX, stroke_width=5.0)
            tk.layout_ok = True
            bot_imgs.append(im)
            bot_borders.add(bd)
            bot_lbls.add(tl)
            bot_ticks.add(tk)

        self.play(FadeIn(schem_tag), FadeIn(top_head), FadeIn(top_ticks), run_time=0.45)

        # Reveal top 6 chromosome frames rapidly with brief blue flash on each tick (no always-on glow)
        self.at("fast changes")
        for i in range(6):
            flash_rect = Rectangle(width=fw, height=fh, color=BLUE_EX, fill_color=BLUE_EX, fill_opacity=0.38, stroke_width=3.5).move_to([xs6[i], y_top, 0])
            flash_rect.layout_ok = True
            self.play(
                top_ticks[i].animate.set_stroke(color=WHITE, width=8.0),
                FadeIn(top_imgs[i]), FadeIn(top_borders[i]), FadeIn(top_lbls[i]),
                FadeIn(flash_rect),
                run_time=0.18,
            )
            self.play(
                FadeOut(flash_rect),
                top_ticks[i].animate.set_stroke(color=BLUE_EX, width=4.0),
                run_time=0.16,
            )

        # Bottom row: slower cell every 5 min (stays bright)
        self.at("slower ones")
        self.play(FadeIn(bot_head), FadeIn(bot_ticks), run_time=0.35)
        for i in range(3):
            flash_rect = Rectangle(width=fw, height=fh, color=BLUE_EX, fill_color=BLUE_EX, fill_opacity=0.38, stroke_width=3.5).move_to([xs3[i], y_bot, 0])
            flash_rect.layout_ok = True
            self.play(
                bot_ticks[i].animate.set_stroke(color=WHITE, width=8.0),
                FadeIn(bot_imgs[i]), FadeIn(bot_borders[i]), FadeIn(bot_lbls[i]),
                FadeIn(flash_rect),
                run_time=0.22,
            )
            self.play(
                FadeOut(flash_rect),
                bot_ticks[i].animate.set_stroke(color=BLUE_EX, width=4.0),
                run_time=0.18,
            )

        # Emphasize dimming on top row rightward on 'frequent light fades'
        self.at("frequent light fades")
        dim_overlays = VGroup(*[
            Rectangle(width=fw, height=fh, color=BG, fill_color=BG, fill_opacity=0.12 * i, stroke_width=0).move_to([xs6[i], y_top, 0])
            for i in range(6)
        ])
        dim_overlays.layout_ok = True
        self.play(FadeIn(dim_overlays), run_time=0.75)
        self.finish()


# ── S06: College — Realistic Dish Tracking & Dark Readout Plot ───────────
class S06ColTrack(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Start on High school
        self.add(badge)

        # LEFT HALF: large square realistic GFP fluorescence dish view
        dish_c = np.array([-3.40, -0.58, 0.0])
        dw, dh = 5.15, 4.45
        neighbors = [
            dict(pos=(0.20, 0.22), rx=0.068, ry=0.056, angle=0.3, intensity=0.58, blur=3, seed=601),
            dict(pos=(0.82, 0.20), rx=0.065, ry=0.052, angle=-0.4, intensity=0.52, blur=3, seed=602),
            dict(pos=(0.18, 0.80), rx=0.072, ry=0.058, angle=0.5, intensity=0.72, blur=0, seed=603),
            dict(pos=(0.76, 0.82), rx=0.062, ry=0.050, angle=-0.2, intensity=0.48, blur=4, seed=604),
        ]
        # Background dish with steady neighbor cells
        dish_img, dish_frame = make_tracking_dish_bg(width=dw, height=dh, center=dish_c, cells=neighbors, seed=610)
        # Hero cell sprite rendered as its own transparent-feeling glowing GFP overlay (actually additive-like via ImageMobject or smooth vector halo layers)
        # Wait: Manim ImageMobject with alpha works cleanly! Let's render a small RGBA hero cell sprite.
        def make_hero_sprite(split=0.0, size_scene=1.15, seed=620):
            w_s = 128
            xs = np.linspace(0.0, 1.0, w_s, dtype=np.float32)
            ys = np.linspace(0.0, 1.0, w_s, dtype=np.float32)
            X, Y = np.meshgrid(xs, ys)
            rng_s = np.random.default_rng(seed)
            if split < 0.5:
                f = _draw_single_cell_field(X, Y, 0.5, 0.5, 0.19, 0.15, 0.08, 1.25, rng_s, granules=True)
            else:
                f1 = _draw_single_cell_field(X, Y, 0.5, 0.30, 0.15, 0.14, 0.1, 1.20, rng_s, granules=True)
                f2 = _draw_single_cell_field(X, Y, 0.5, 0.70, 0.15, 0.14, -0.1, 1.20, rng_s, granules=True)
                f = np.maximum(f1, f2)
            sig = np.clip(f, 0.0, 1.6)
            core = np.clip((sig - 0.75) * 1.15, 0.0, 1.0)
            r = np.clip(45 * sig + 165 * core, 0, 255)
            g = np.clip(235 * sig + 20 * core, 0, 255)
            b = np.clip(60 * sig + 150 * core, 0, 255)
            a = np.clip(sig * 245.0, 0, 255)
            rgba = np.stack([r, g, b, a], axis=-1).astype(np.uint8)
            im = ImageMobject(rgba)
            im.set_width(size_scene)
            return im

        # Bare WHITE corner scale bar (no unit numbers yet) & crisp 'schematic' tag top-right of dish
        sb = Line(dish_c + np.array([dw / 2 - 1.05, -dh / 2 + 0.32, 0]),
                  dish_c + np.array([dw / 2 - 0.30, -dh / 2 + 0.32, 0]), color=WHITE, stroke_width=4.0)
        sb.layout_ok = True
        dish_tag = T("schematic", size=24, color=GREY).move_to(dish_c + np.array([dw / 2 - 0.78, dh / 2 - 0.28, 0]))
        dish_tag.layout_ok = True

        # Timestamp indicator dot in bottom-left of dish
        ts_dot = Dot(dish_c + np.array([-dw / 2 + 0.32, -dh / 2 + 0.32, 0]), radius=0.07, color=TEAL)
        ts_dot.layout_ok = True

        # Hero trajectory coordinates (u, v) on the dish
        rng = np.random.default_rng(66)
        n_steps = 7
        move_uvs = [
            (0.20 + (0.44 * i / (n_steps - 1)), 0.50 + float(rng.uniform(-0.025, 0.025)))
            for i in range(n_steps)
        ]
        move_uvs[0] = (0.20, 0.50)
        move_uvs[-1] = (0.64, 0.50)
        move_pts = [uv_to_img(dish_img, u, v) for u, v in move_uvs]

        hero_sprite = make_hero_sprite(split=0.0, size_scene=1.18, seed=620).move_to(move_pts[0])
        self.add(dish_img, dish_frame, sb, dish_tag, ts_dot, hero_sprite)

        # Hop 1 -> 2 on "how do you"
        self.at("how do you", lead=0.1)
        hop_badge(self, badge, 2, run_time=0.6)

        # RIGHT HALF: clean dark scientific tracking readout plot
        P = Plot(box=(0.65, 5.95, -2.02, 1.35), xr=(0, 12), yr=(0, 12),
                 xticks=[(0, "0")], yticks=[],
                 xlabel="time (min)", ylabel="distance")
        grid = make_dark_plot_grid(P, nx=4, ny=4, color=GREY, opacity=0.18)
        plot_bg = Rectangle(width=5.30, height=3.37, color="#0C1016", fill_color="#0C1016", fill_opacity=0.85,
                            stroke_color=GRAY_FIX, stroke_width=1.4).move_to([(0.65 + 5.95) / 2, (-2.02 + 1.35) / 2, 0])
        plot_bg.layout_ok = True
        plot_schem = T("schematic", size=22, color=GREY).move_to([5.25, 1.62, 0])
        plot_schem.layout_ok = True

        # Qualitative x-axis event markers synced to the movie (no unspoken numbers)
        ev_moved_lbl = T("moved", size=22, color=TEAL).move_to(P.pt(4.0, 0) + DOWN * 0.36)
        ev_split_lbl = T("split", size=22, color=WHITE).move_to(P.pt(8.5, 0) + DOWN * 0.36)

        # Tracking overlay builds directly on top of the hero glowing cell
        self.at("linking one cell")
        rings = VGroup()
        segs = VGroup()
        for i in range(n_steps):
            ring = Circle(radius=0.11, color=TEAL, stroke_width=3.0, fill_opacity=0.0).move_to(move_pts[i])
            ring.layout_ok = True
            if i == 0:
                self.play(FadeIn(ring), run_time=0.20)
            else:
                seg = Line(move_pts[i - 1], move_pts[i], color=TEAL, stroke_width=4.0)
                seg.layout_ok = True
                self.play(
                    hero_sprite.animate.move_to(move_pts[i]),
                    Create(seg), FadeIn(ring),
                    ts_dot.animate.set_opacity(0.35 if i % 2 else 1.0),
                    run_time=0.32,
                )
                segs.add(seg)
            rings.add(ring)

        # Pill label '1. moved' under straight rightward segment
        self.at("moved first")
        moved_pill = boxed_label("1. moved", color=TEAL, size=24, fill_opacity=0.22, pad=0.14)
        moved_pill.move_to((move_pts[0] + move_pts[-1]) / 2 + DOWN * 0.62)
        moved_pill.box.set_fill(color=BG, opacity=0.88)
        moved_pill.layout_ok = True
        self.play(FadeIn(moved_pill, shift=UP * 0.10), run_time=0.35)

        # Split at division mark with bold white-rimmed TEAL marker + two daughter tracks
        self.at("then split")
        div_pt = move_pts[-1]
        d1_end = uv_to_img(dish_img, 0.80, 0.33)
        d2_end = uv_to_img(dish_img, 0.80, 0.67)
        d1_sprite = make_hero_sprite(split=0.0, size_scene=0.92, seed=621).move_to(div_pt)
        d2_sprite = make_hero_sprite(split=0.0, size_scene=0.92, seed=622).move_to(div_pt)
        branch1 = Line(div_pt, d1_end, color=TEAL, stroke_width=3.8)
        branch2 = Line(div_pt, d2_end, color=TEAL, stroke_width=3.8)
        branch1.layout_ok = True
        branch2.layout_ok = True
        div_mark = Dot(div_pt, radius=0.16, color=TEAL, stroke_color=WHITE, stroke_width=3.5)
        div_mark.layout_ok = True
        split_pill = boxed_label("2. split", color=WHITE, size=24, fill_opacity=0.20, pad=0.14)
        split_pill.move_to(div_pt + DOWN * 1.15)
        split_pill.box.set_fill(color=BG, opacity=0.88)
        split_pill.layout_ok = True
        self.play(
            FadeOut(hero_sprite, run_time=0.12),
            FadeIn(d1_sprite, run_time=0.12), FadeIn(d2_sprite, run_time=0.12),
            Create(branch1), Create(branch2),
            d1_sprite.animate.move_to(d1_end),
            d2_sprite.animate.move_to(d2_end),
            FadeIn(div_mark, scale=0.6),
            FadeIn(split_pill, shift=UP * 0.10),
            run_time=1.0,
        )

        # Right half: plotting distance against time with micro-jitter frame dots
        self.at("plotting distance")
        self.play(FadeIn(plot_bg), Create(grid), Create(P), FadeIn(plot_schem), FadeIn(ev_moved_lbl), run_time=0.55)

        rng_p = np.random.default_rng(77)
        xs_data = np.linspace(0.0, 8.5, 9)
        ys_data = np.clip(0.92 * xs_data + rng_p.uniform(-0.35, 0.35, size=9), 0.0, 9.2)
        ys_data[0] = 0.0
        ys_data[-1] = 8.0
        plot_pts = [P.pt(x, y) for x, y in zip(xs_data, ys_data)]
        data_dots = VGroup(*[
            Dot(p, radius=0.09, color=TEAL, fill_opacity=0.72, stroke_color=WHITE, stroke_width=1.2)
            for p in plot_pts
        ])
        data_dots.layout_ok = True
        trend_line = VMobject(color=TEAL, stroke_width=4.5)
        trend_line.set_points_as_corners(plot_pts)
        trend_line.layout_ok = True

        self.play(Create(trend_line), FadeIn(data_dots, lag_ratio=0.12), run_time=1.25)

        split_vline = DashedLine(P.pt(8.5, 0), P.pt(8.5, 8.0), color=WHITE, stroke_width=2.5, dash_length=0.12)
        split_vline.layout_ok = True
        self.play(Create(split_vline), FadeIn(ev_split_lbl), run_time=0.45)

        # Rise-over-run triangle labeled 'speed = distance / time'
        self.at("whose slope is speed")
        p0, px, p1 = P.pt(1.5, 1.4), P.pt(7.2, 1.4), P.pt(7.2, 6.7)
        run_ln = DashedLine(p0, px, color=GOLD, stroke_width=3.8)
        rise_ln = DashedLine(px, p1, color=GOLD, stroke_width=3.8)
        run_ln.layout_ok = True
        rise_ln.layout_ok = True
        eq = M("speed = distance / time", size=28, color=GOLD).move_to([3.3, 2.28, 0])
        self.play(Create(run_ln), Create(rise_ln), FadeIn(eq), run_time=0.8)
        self.finish()


# ── Shared Predict/Answer Realistic Dish & Dark Plot Builders ────────────
def make_ab_readout_plot(box=(0.75, 5.95, -1.60, 1.65)):
    P = Plot(box=box, xr=(0, 11.5), yr=(0, 35),
             xticks=[0, 5, 10], yticks=[0, 20, 30],
             xlabel="time (min)", ylabel="distance (µm)")
    bg = Rectangle(width=box[1] - box[0], height=box[3] - box[2],
                   color="#0C1016", fill_color="#0C1016", fill_opacity=0.88,
                   stroke_color=GRAY_FIX, stroke_width=1.4).move_to([(box[0] + box[1]) / 2, (box[2] + box[3]) / 2, 0])
    bg.layout_ok = True
    grid = make_dark_plot_grid(P, nx=4, ny=4, color=GREY, opacity=0.18)
    note = T("µm = micrometers", size=22, color=GREY).next_to(P.ylabel, RIGHT, buff=0.32)
    return bg, grid, P, note


def _ab_track_data():
    """Deterministic organic frame-to-frame drift tracks for Cell A (30 µm, 10 min) and Cell B (20 µm, 5 min)."""
    rng = np.random.default_rng(108)
    ta = np.linspace(0.0, 10.0, 9)
    ya = np.clip(3.0 * ta + rng.uniform(-0.85, 0.85, size=9), 0.0, 31.5)
    ya[0], ya[-1] = 0.0, 30.0
    tb = np.linspace(0.0, 5.0, 7)
    yb = np.clip(4.0 * tb + rng.uniform(-0.80, 0.80, size=7), 0.0, 21.5)
    yb[0], yb[-1] = 0.0, 20.0
    return ta, ya, tb, yb


def make_ab_realistic_dish(width=5.15, height=4.40, center=(-3.40, -0.35, 0.0), include_end_cells=True):
    c = np.array(center, dtype=float)
    cells = [
        dict(pos=(0.42, 0.16), rx=0.064, ry=0.052, intensity=0.45, blur=3, seed=705),
        dict(pos=(0.76, 0.84), rx=0.062, ry=0.050, intensity=0.42, blur=3, seed=706),
    ]
    if include_end_cells:
        cells = [
            dict(pos=(0.82, 0.34), rx=0.076, ry=0.062, intensity=1.18, seed=702),
            dict(pos=(0.62, 0.64), rx=0.074, ry=0.060, intensity=1.18, seed=704),
        ] + cells
    img, frame = make_tracking_dish_bg(width=width, height=height, center=c, cells=cells, seed=710)
    # Crisp WHITE corner scale bar labeled '10 µm'
    bar_w = width * (0.64 / 3.0)  # proportional: 30 µm spans 0.64 of dish width
    sb_p1 = c + np.array([width / 2 - bar_w - 0.35, -height / 2 + 0.34, 0.0])
    sb_p2 = sb_p1 + RIGHT * bar_w
    sb = Line(sb_p1, sb_p2, color=WHITE, stroke_width=4.0)
    sb_lbl = M("10 µm", size=24, color=WHITE).next_to(sb, UP, buff=0.08)
    sb.layout_ok = True
    sb_lbl.layout_ok = True

    # Dish waypoints matching Cell A (30 µm) and Cell B (20 µm)
    a0 = uv_to_img(img, 0.18, 0.34)
    a1 = uv_to_img(img, 0.82, 0.34)
    b0 = uv_to_img(img, 0.18, 0.64)
    b1 = uv_to_img(img, 0.62, 0.64)
    rng = np.random.default_rng(715)
    a_pts = [a0 + (a1 - a0) * (i / 8.0) + np.array([0.0, float(rng.uniform(-0.07, 0.07)) if 0 < i < 8 else 0.0, 0.0]) for i in range(9)]
    b_pts = [b0 + (b1 - b0) * (i / 6.0) + np.array([0.0, float(rng.uniform(-0.07, 0.07)) if 0 < i < 6 else 0.0, 0.0]) for i in range(7)]
    return img, frame, VGroup(sb, sb_lbl), a_pts, b_pts


# ── S07: College — Predict (realistic GFP dish + readout plot) ───────────
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = T("example numbers", size=24, color=GREY).move_to([5.05, 2.55, 0])
        dish_img, dish_frame, scale_bar, a_pts, b_pts = make_ab_realistic_dish(include_end_cells=False)
        plot_bg, grid, P, um_note = make_ab_readout_plot()
        ta, ya, tb, yb = _ab_track_data()

        def make_gfp_cell_sprite(rx_norm, ry_norm, intensity=1.18, seed=702):
            sw, sh = 128, 128
            xs = np.linspace(0.0, 1.0, sw, dtype=np.float32)
            ys = np.linspace(0.0, 1.0, sh, dtype=np.float32)
            X, Y = np.meshgrid(xs, ys)
            c_rng = np.random.default_rng(seed)
            # Sprite covers 0.34 x 0.34 of dish normalized dimensions so halo fades cleanly to 0
            span_u = 0.34
            field = _draw_single_cell_field(X, Y, 0.5, 0.5, rx_norm / span_u, ry_norm / span_u, 0.0, intensity, c_rng, granules=True)
            sig = np.clip(field, 0.0, 2.2)
            core = np.clip((sig - 0.78) * 1.15, 0.0, 1.0)
            r_ch = 48.0 * np.clip(sig, 0.0, 1.0) + 150.0 * core
            g_ch = 215.0 * np.clip(sig * 0.95, 0.0, 1.0) + 38.0 * core
            b_ch = 58.0 * np.clip(sig, 0.0, 1.0) + 140.0 * core
            alpha = np.clip(sig * 1.35, 0.0, 1.0) * 255.0
            rgba = np.stack([np.clip(r_ch, 0, 255), np.clip(g_ch, 0, 255), np.clip(b_ch, 0, 255), alpha], axis=-1).astype(np.uint8)
            sp = ImageMobject(rgba)
            sp.set_width(5.15 * span_u).stretch_to_fit_height(4.40 * span_u)
            sp.layout_ok = True
            return sp

        a_cell = make_gfp_cell_sprite(0.076, 0.062, intensity=1.18, seed=702).move_to(a_pts[0])
        b_cell = make_gfp_cell_sprite(0.074, 0.060, intensity=1.18, seed=704).move_to(b_pts[0])
        dish_img.set_z_index(0)
        a_cell.set_z_index(2)
        b_cell.set_z_index(2)
        dish_frame.set_z_index(4)
        scale_bar.set_z_index(5)
        self.add(badge, tag, dish_img, a_cell, b_cell, dish_frame, scale_bar, plot_bg, grid, P, um_note)

        # Cell A: 30 µm in 10 min (TEAL) — single glowing cell glides rightward leaving its track behind
        self.at("cell a")
        a_plot_pts = [P.pt(x, y) for x, y in zip(ta, ya)]
        a_track = VMobject(color=TEAL, stroke_width=4.5).set_points_as_corners(a_pts)
        a_dots_dish = VGroup(*[Dot(p, radius=0.07, color=TEAL, stroke_color=WHITE, stroke_width=1.0) for p in a_pts])
        a_end_dish = Dot(a_pts[-1], radius=0.14, color=TEAL, stroke_color=WHITE, stroke_width=2.2)
        a_line = VMobject(color=TEAL, stroke_width=5.0).set_points_as_corners(a_plot_pts)
        a_dots_plot = VGroup(*[Dot(p, radius=0.075, color=TEAL, fill_opacity=0.80) for p in a_plot_pts])
        a_end_plot = Dot(a_plot_pts[-1], radius=0.13, color=TEAL, stroke_color=WHITE, stroke_width=2.2)
        for m in (a_track, a_dots_dish, a_end_dish, a_line, a_dots_plot, a_end_plot):
            m.layout_ok = True
            m.set_z_index(3)
        self.play(
            MoveAlongPath(a_cell, a_track, rate_func=linear),
            Create(a_track, rate_func=linear),
            FadeIn(a_dots_dish, lag_ratio=0.12),
            Create(a_line, rate_func=linear),
            FadeIn(a_dots_plot, lag_ratio=0.12),
            run_time=1.8,
        )
        lbl_a = T("Cell A\n30 µm, 10 min", size=24, color=TEAL, line_spacing=0.9).next_to(a_end_plot, DOWN, buff=0.82).shift(LEFT * 0.05)
        self.play(FadeIn(a_end_dish), FadeIn(a_end_plot), FadeIn(lbl_a), run_time=0.35)

        # Cell B: 20 µm in 5 min (AMBER) — single glowing cell glides rightward leaving its track behind
        self.at("cell b")
        b_plot_pts = [P.pt(x, y) for x, y in zip(tb, yb)]
        b_track = VMobject(color=AMBER, stroke_width=4.5).set_points_as_corners(b_pts)
        b_dots_dish = VGroup(*[Dot(p, radius=0.07, color=AMBER, stroke_color=WHITE, stroke_width=1.0) for p in b_pts])
        b_end_dish = Dot(b_pts[-1], radius=0.14, color=AMBER, stroke_color=WHITE, stroke_width=2.2)
        b_line = VMobject(color=AMBER, stroke_width=5.0).set_points_as_corners(b_plot_pts)
        b_dots_plot = VGroup(*[Dot(p, radius=0.075, color=AMBER, fill_opacity=0.80) for p in b_plot_pts])
        b_end_plot = Dot(b_plot_pts[-1], radius=0.13, color=AMBER, stroke_color=WHITE, stroke_width=2.2)
        for m in (b_track, b_dots_dish, b_end_dish, b_line, b_dots_plot, b_end_plot):
            m.layout_ok = True
            m.set_z_index(3)
        self.play(
            MoveAlongPath(b_cell, b_track, rate_func=linear),
            Create(b_track, rate_func=linear),
            FadeIn(b_dots_dish, lag_ratio=0.14),
            Create(b_line, rate_func=linear),
            FadeIn(b_dots_plot, lag_ratio=0.14),
            run_time=1.6,
        )
        lbl_b = T("Cell B\n20 µm, 5 min", size=24, color=AMBER, line_spacing=0.9).next_to(b_end_plot, UL, buff=0.16)
        self.play(FadeIn(b_end_dish), FadeIn(b_end_plot), FadeIn(lbl_b), run_time=0.35)

        # Question card pops; dish dims slightly so tracks remain readable
        self.at("which cell moved")
        dim_veil = Rectangle(width=5.15, height=4.40, color=BG, fill_color=BG, fill_opacity=0.40, stroke_width=0).move_to(dish_img.get_center())
        dim_veil.layout_ok = True
        dim_veil.set_z_index(3)
        q = question_card("Which cell moved faster?", y=-3.05, color=GOLD, size=32)
        self.play(FadeIn(dim_veil), FadeIn(q), run_time=0.50)
        self.finish()


# ── S08: Predict Pause (exact final frame of s07_col_predict) ─────────────
class S08Pause(PredictPause):
    QUESTION = "Which cell moved faster?"
    SECONDS = 4.5
    CARD = {"y": -3.05, "size": 32}

    def backdrop(self):
        tag = T("example numbers", size=24, color=GREY).move_to([5.05, 2.55, 0])
        dish_img, dish_frame, scale_bar, a_pts, b_pts = make_ab_realistic_dish()
        dim_veil = Rectangle(width=5.15, height=4.40, color=BG, fill_color=BG, fill_opacity=0.40, stroke_width=0).move_to(dish_img.get_center())
        dim_veil.layout_ok = True
        plot_bg, grid, P, um_note = make_ab_readout_plot()
        ta, ya, tb, yb = _ab_track_data()

        a_plot_pts = [P.pt(x, y) for x, y in zip(ta, ya)]
        a_track = VMobject(color=TEAL, stroke_width=4.5).set_points_as_corners(a_pts)
        a_dots_dish = VGroup(*[Dot(p, radius=0.07, color=TEAL, stroke_color=WHITE, stroke_width=1.0) for p in a_pts])
        a_end_dish = Dot(a_pts[-1], radius=0.14, color=TEAL, stroke_color=WHITE, stroke_width=2.2)
        a_line = VMobject(color=TEAL, stroke_width=5.0).set_points_as_corners(a_plot_pts)
        a_dots_plot = VGroup(*[Dot(p, radius=0.075, color=TEAL, fill_opacity=0.80) for p in a_plot_pts])
        a_end_plot = Dot(a_plot_pts[-1], radius=0.13, color=TEAL, stroke_color=WHITE, stroke_width=2.2)
        lbl_a = T("Cell A\n30 µm, 10 min", size=24, color=TEAL, line_spacing=0.9).next_to(a_end_plot, DOWN, buff=0.82).shift(LEFT * 0.05)

        b_plot_pts = [P.pt(x, y) for x, y in zip(tb, yb)]
        b_track = VMobject(color=AMBER, stroke_width=4.5).set_points_as_corners(b_pts)
        b_dots_dish = VGroup(*[Dot(p, radius=0.07, color=AMBER, stroke_color=WHITE, stroke_width=1.0) for p in b_pts])
        b_end_dish = Dot(b_pts[-1], radius=0.14, color=AMBER, stroke_color=WHITE, stroke_width=2.2)
        b_line = VMobject(color=AMBER, stroke_width=5.0).set_points_as_corners(b_plot_pts)
        b_dots_plot = VGroup(*[Dot(p, radius=0.075, color=AMBER, fill_opacity=0.80) for p in b_plot_pts])
        b_end_plot = Dot(b_plot_pts[-1], radius=0.13, color=AMBER, stroke_color=WHITE, stroke_width=2.2)
        lbl_b = T("Cell B\n20 µm, 5 min", size=24, color=AMBER, line_spacing=0.9).next_to(b_end_plot, UL, buff=0.16)

        return Group(
            tag, dish_img, dish_frame, dim_veil, scale_bar,
            a_track, a_dots_dish, a_end_dish, b_track, b_dots_dish, b_end_dish,
            plot_bg, grid, P, um_note,
            a_line, a_dots_plot, a_end_plot, lbl_a,
            b_line, b_dots_plot, b_end_plot, lbl_b,
        )


# ── S09: College — Answer (shifts readout plot left + stacked equations) ──
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = T("example numbers", size=24, color=GREY).move_to([5.05, 2.55, 0])
        plot_bg, grid, P, um_note = make_ab_readout_plot(box=(-5.15, -0.05, -2.25, 0.88))
        ta, ya, tb, yb = _ab_track_data()

        a_pts = [P.pt(x, y) for x, y in zip(ta, ya)]
        la = VMobject(color=TEAL, stroke_width=5.0).set_points_as_corners(a_pts)
        adots = VGroup(*[Dot(p, radius=0.075, color=TEAL, fill_opacity=0.80) for p in a_pts])
        da = Dot(a_pts[-1], radius=0.13, color=TEAL, stroke_color=WHITE, stroke_width=2.2)
        lbl_a = T("Cell A", size=26, color=TEAL).next_to(da, UP, buff=0.18)

        b_pts = [P.pt(x, y) for x, y in zip(tb, yb)]
        lb = VMobject(color=AMBER, stroke_width=5.5).set_points_as_corners(b_pts)
        bdots = VGroup(*[Dot(p, radius=0.075, color=AMBER, fill_opacity=0.85) for p in b_pts])
        db = Dot(b_pts[-1], radius=0.13, color=AMBER, stroke_color=WHITE, stroke_width=2.2)
        lbl_b = T("Cell B", size=26, color=AMBER).next_to(db, UL, buff=0.16)

        self.add(badge, tag, plot_bg, grid, P, um_note, la, adots, da, lbl_a, lb, bdots, db, lbl_b)

        # Bold AMBER answer chip above plot on 'Cell B'
        ans_chip = boxed_label("Cell B", color=AMBER, size=34, fill_opacity=0.28).move_to([-2.35, 2.08, 0])
        self.play(FadeIn(ans_chip, scale=0.82), lb.animate.set_stroke(width=9.5), db.animate.scale(1.28), run_time=0.55)
        pulse(lb, base=8.0, amp=2.2, speed=5.0)

        # Horizontal dashed guide comparing 30 µm vs 20 µm
        self.at("went farther")
        guide_30 = DashedLine(P.pt(0, 30), P.pt(10, 30), color=TEAL, stroke_width=3.0)
        guide_20 = DashedLine(P.pt(0, 20), P.pt(5, 20), color=AMBER, stroke_width=3.0)
        guide_30.layout_ok = True
        guide_20.layout_ok = True
        self.play(Create(guide_30), Create(guide_20), run_time=0.7)

        # Three stacked equation lines in right half (size >= 28, spacious)
        self.at("speed is distance")
        eq1 = M("speed = distance / time", size=30, color=CREAM).move_to([3.20, 0.95, 0])
        self.play(FadeOut(guide_30), FadeOut(guide_20), FadeIn(eq1, shift=UP * 0.12), run_time=0.55)

        self.at("cell a moved")
        eq2 = M("Cell A: 30 / 10 = 3 µm/min", size=28, color=TEAL).move_to([3.20, -0.18, 0])
        tri_a = VGroup(
            DashedLine(P.pt(0, 0), P.pt(10, 0), color=TEAL, stroke_width=2.6),
            DashedLine(P.pt(10, 0), P.pt(10, 30), color=TEAL, stroke_width=2.6),
        )
        tri_a.layout_ok = True
        self.play(FadeIn(eq2, shift=UP * 0.12), Create(tri_a), run_time=0.7)

        self.at("cell b moved")
        eq3 = M("Cell B: 20 / 5 = 4 µm/min", size=28, color=AMBER).move_to([3.20, -1.32, 0])
        underline_b = Line(eq3.get_left() + DOWN * 0.30, eq3.get_right() + DOWN * 0.30, color=AMBER, stroke_width=5.0)
        tri_b = VGroup(
            DashedLine(P.pt(0, 0), P.pt(5, 0), color=AMBER, stroke_width=3.2),
            DashedLine(P.pt(5, 0), P.pt(5, 20), color=AMBER, stroke_width=3.2),
        )
        tri_b.layout_ok = True
        self.play(FadeIn(eq3, shift=UP * 0.12), Create(underline_b), Create(tri_b), run_time=0.75)
        self.finish()


# ── S10: Graduate — Two-Panel Phototoxicity vs Dark Control ──────────────
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Start on College
        self.add(badge)

        # Two spacious side-by-side panels
        lx, rx = -3.15, 3.15
        cy = -0.28
        pw, ph = 5.45, 3.92
        dw, dh = 4.95, 2.42
        dy = cy + 0.54

        schem_tag = T("schematic", size=24, color=GREY).move_to([5.55, 2.55, 0])
        l_panel = RoundedRectangle(corner_radius=0.12, width=pw, height=ph, color=GRAY_FIX, stroke_width=2.6, fill_color="#0D1117", fill_opacity=0.80).move_to([lx, cy, 0])
        l_panel.layout_ok = True
        l_head = T("filmed dish", size=28, color=TEXT).move_to([lx, cy + ph / 2 + 0.28, 0])

        # Realistic 2-cell GFP micrograph for filmed dish
        cells_2 = [
            dict(pos=(0.34, 0.50), rx=0.095, ry=0.135, intensity=1.18, seed=801),
            dict(pos=(0.66, 0.50), rx=0.095, ry=0.135, intensity=1.18, seed=802),
            dict(pos=(0.14, 0.24), rx=0.055, ry=0.075, intensity=0.42, blur=3, seed=803),
            dict(pos=(0.86, 0.78), rx=0.052, ry=0.070, intensity=0.38, blur=3, seed=804),
        ]
        arr_2_l = render_gfp_micrograph(w=340, h=190, cells=cells_2, seed=810, noise_std=5.6)
        l_img = ImageMobject(arr_2_l).set_width(dw).stretch_to_fit_height(dh).move_to([lx, dy, 0])
        l_img_bd = Rectangle(width=dw, height=dh, color=GRAY_FIX, stroke_width=2.0, fill_opacity=0).move_to([lx, dy, 0])
        l_img_bd.layout_ok = True
        l_count = T("2 cells", size=26, color=TEXT).move_to([lx + 1.65, dy - dh / 2 + 0.30, 0])
        l_count.layout_ok = True

        self.add(l_panel, l_img, l_img_bd, l_head, l_count, schem_tag)

        # Hop 2 -> 3 on "what could fool"
        self.at("what could fool", lead=0.1)
        hop_badge(self, badge, 3, run_time=0.6)

        # Left mini timeline + CORAL phototoxicity meter
        self.at("repeated blue light")
        tl_y = dy - dh / 2 - 0.80
        l_tl = Line([lx - 2.15, tl_y, 0], [lx + 2.15, tl_y, 0], color=TEXT, stroke_width=2.6)
        l_st = T("start", size=22, color=GREY).next_to(l_tl.get_left(), DOWN, buff=0.14)
        l_en = T("end", size=22, color=GREY).next_to(l_tl.get_right(), DOWN, buff=0.14)
        n_ticks = 8
        l_ticks = VGroup(*[
            Line([lx - 1.95 + 3.90 * (i / (n_ticks - 1)), tl_y - 0.14, 0],
                 [lx - 1.95 + 3.90 * (i / (n_ticks - 1)), tl_y + 0.14, 0], color=BLUE_EX, stroke_width=4.0)
            for i in range(n_ticks)
        ])
        l_ticks.layout_ok = True

        tox = ValueTracker(0.06)
        meter_y = dy - dh / 2 - 0.34
        meter_bg = Rectangle(width=2.65, height=0.26, color=CORAL, stroke_width=2.2, fill_opacity=0.12).move_to([lx + 0.90, meter_y, 0])
        meter_fill = always_redraw(lambda: Rectangle(
            width=max(0.05, 2.58 * tox.get_value()), height=0.19,
            color=CORAL, fill_color=CORAL, fill_opacity=0.95, stroke_width=0,
        ).move_to([lx + 0.90 - 1.29 + 1.29 * tox.get_value(), meter_y, 0]))
        meter_lbl = T("phototoxicity", size=22, color=CORAL).move_to([lx - 1.45, meter_y, 0])
        meter_bg.layout_ok = True
        meter_fill.layout_ok = True

        self.play(FadeIn(l_tl), FadeIn(l_st), FadeIn(l_en), FadeIn(l_ticks), FadeIn(meter_bg), FadeIn(meter_lbl), run_time=0.45)
        self.add(meter_fill)

        # Repeated brief BLUE flashes (turn off immediately) raising CORAL meter
        for i in range(5):
            flash_l = Rectangle(width=dw, height=dh, color=BLUE_EX, fill_color=BLUE_EX, fill_opacity=0.34, stroke_width=3.5).move_to([lx, dy, 0])
            flash_l.layout_ok = True
            self.play(FadeIn(flash_l), tox.animate.set_value(min(0.92, tox.get_value() + 0.17)), run_time=0.22)
            self.play(FadeOut(flash_l), run_time=0.20)

        # Pause icon beside '2 cells' on 'even when they look'
        self.at("even when they look")
        pause_ic = VGroup(
            Rectangle(width=0.10, height=0.32, color=WHITE, fill_color=WHITE, fill_opacity=1, stroke_width=0).shift(LEFT * 0.09),
            Rectangle(width=0.10, height=0.32, color=WHITE, fill_color=WHITE, fill_opacity=1, stroke_width=0).shift(RIGHT * 0.09),
        ).next_to(l_count, LEFT, buff=0.18)
        pause_ic.layout_ok = True
        self.play(FadeIn(pause_ic), run_time=0.30)

        # RIGHT PANEL: unlit dark control checked only at start and end
        self.at("match your filmed dish")
        r_panel = RoundedRectangle(corner_radius=0.12, width=pw, height=ph, color=CREAM, stroke_width=2.8, fill_color="#0D1117", fill_opacity=0.80).move_to([rx, cy, 0])
        r_panel.layout_ok = True
        r_head = T("dark control", size=28, color=CREAM).move_to([rx, cy + ph / 2 + 0.28, 0])

        arr_2_r = render_gfp_micrograph(w=340, h=190, cells=cells_2, seed=820, noise_std=5.6)
        cells_4 = [
            dict(pos=(0.28, 0.28), rx=0.068, ry=0.095, intensity=1.18, seed=831),
            dict(pos=(0.38, 0.72), rx=0.068, ry=0.095, intensity=1.18, seed=832),
            dict(pos=(0.62, 0.28), rx=0.068, ry=0.095, intensity=1.18, seed=833),
            dict(pos=(0.73, 0.72), rx=0.068, ry=0.095, intensity=1.18, seed=834),
            dict(pos=(0.12, 0.24), rx=0.050, ry=0.068, intensity=0.40, blur=3, seed=803),
            dict(pos=(0.88, 0.78), rx=0.048, ry=0.065, intensity=0.36, blur=3, seed=804),
        ]
        arr_4_r = render_gfp_micrograph(w=340, h=190, cells=cells_4, seed=840, noise_std=5.6)

        r_img_start = ImageMobject(arr_2_r).set_width(dw).stretch_to_fit_height(dh).move_to([rx, dy, 0])
        r_img_end = ImageMobject(arr_4_r).set_width(dw).stretch_to_fit_height(dh).move_to([rx, dy, 0])
        r_img_bd = Rectangle(width=dw, height=dh, color=CREAM, stroke_width=2.0, fill_opacity=0).move_to([rx, dy, 0])
        r_img_bd.layout_ok = True

        r_tl = Line([rx - 2.15, tl_y, 0], [rx + 2.15, tl_y, 0], color=TEXT, stroke_width=2.6)
        r_st = T("start", size=22, color=GREY).next_to(r_tl.get_left(), DOWN, buff=0.08)
        r_en = T("end", size=22, color=GREY).next_to(r_tl.get_right(), DOWN, buff=0.08)
        r_tk_s = Dot([rx - 2.00, tl_y, 0], radius=0.09, color=CREAM)
        r_tk_e = Dot([rx + 2.00, tl_y, 0], radius=0.09, color=CREAM)
        # Crossed-out blue flash icon labeled 'unlit'
        no_flash = VGroup(
            Circle(radius=0.15, color=BLUE_EX, stroke_width=2.6),
            Line([-0.11, -0.11, 0], [0.11, 0.11, 0], color=CREAM, stroke_width=2.8),
        ).move_to([rx - 0.55, meter_y, 0])
        unlit_lbl = T("unlit", size=24, color=CREAM).next_to(no_flash, RIGHT, buff=0.14)
        r_count_2 = T("2 cells", size=26, color=CREAM).move_to([rx + 1.65, dy - dh / 2 + 0.30, 0])
        r_count_2.layout_ok = True

        dark_veil = Rectangle(width=dw, height=dh, color="#06080B", fill_color="#06080B", fill_opacity=0.82, stroke_width=0).move_to([rx, dy, 0])
        dark_veil.layout_ok = True
        unlit_center = T("unlit", size=28, color=CREAM).move_to([rx, dy, 0])
        unlit_center.layout_ok = True

        self.play(
            FadeIn(r_panel), FadeIn(r_head), FadeIn(r_img_start), FadeIn(r_img_bd),
            FadeIn(r_tl), FadeIn(r_st), FadeIn(r_en), FadeIn(r_tk_s), FadeIn(r_tk_e),
            FadeIn(no_flash), FadeIn(unlit_lbl), FadeIn(r_count_2),
            run_time=0.65,
        )
        # Dim between start and end checks
        self.at("checked only at")
        self.play(FadeIn(dark_veil), FadeIn(unlit_center), run_time=0.55)

        # Final check reveals 4 cells!
        self.at("grows from two cells")
        r_count_4 = T("4 cells", size=26, color=GREEN_GFP, weight=BOLD).move_to([rx + 1.65, dy - dh / 2 + 0.30, 0])
        r_count_4.layout_ok = True
        check_flash = Rectangle(width=dw, height=dh, color=BLUE_EX, fill_color=BLUE_EX, fill_opacity=0.30, stroke_width=3.5).move_to([rx, dy, 0])
        check_flash.layout_ok = True
        self.play(
            FadeOut(dark_veil), FadeOut(unlit_center), FadeOut(r_img_start),
            FadeIn(r_img_end), FadeIn(check_flash),
            swap(r_count_2, r_count_4, run_time=0.45),
            run_time=0.45,
        )
        self.play(FadeOut(check_flash), run_time=0.25)

        # Verdict pill + crisp CORAL border on left panel on 'while filmed cells'
        self.at("while filmed cells")
        verdict = boxed_label("filmed 2 vs dark 4 = light damage", color=CORAL, size=28, fill_opacity=0.22, pad=0.18)
        verdict.move_to([0.0, -2.92, 0])
        verdict.box.set_fill(color=BG, opacity=0.92)
        self.play(
            l_panel.animate.set_stroke(color=CORAL, width=5.0),
            FadeIn(verdict, shift=UP * 0.12),
            run_time=0.60,
        )
        self.finish()


# ── S13: Close — Badge grows into full HopLadder ──────────────────────────
class S13Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        lad = HopLadder([
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ], here=3, x=-5.6, y_bottom=-2.25, spacing=1.35, text_w=5.6, hex_h=0.68,
            level_size=22, title_size=26)

        dish = make_dish(center=(3.75, -0.25, 0), radius=2.05, n_cells=6, seed=131,
                         cell_color=GREEN_GFP, cell_radius=0.28, color=CREAM)
        attach_cell_drift(dish.cells, amp=0.10, seed=131)

        self.add(badge, dish)
        # Single-word cues from words.json: live, imaging, living, change
        self.at("live", lead=0.05)
        self.play(FadeOut(badge, run_time=0.22), FadeIn(lad, run_time=0.32))
        self.play(FadeIn(lad.fill(0, "A flipbook for living cells")), run_time=0.4)

        self.at("imaging", lead=0.1)
        self.play(FadeIn(lad.fill(1, "Glowing tags and timed frames")), run_time=0.4)

        self.at("living", lead=0.1)
        self.play(FadeIn(lad.fill(2, "Track cells to measure speed")), run_time=0.4)

        self.at("change", lead=0.1)
        self.play(FadeIn(lad.fill(3, "Controls catch light damage")), run_time=0.4)
        self.finish()


# ── S14: Standard End Card ────────────────────────────────────────────────
class S14End(EndCard):
    LINE = "Live-cell imaging reveals how living cells change\nby filming them gently, frame by frame."
