# =============================================================================
# PLAN: "Neuronal Tract Tracing, From Cargo to Controls"
# =============================================================================
# COLOUR MAP (one colour per concept, distinct across the whole film):
#   UNLABELED (GREY)  #9AA3B2  Unlabeled neurons, axons, vesicles, schematic structures
#   TISSUE_FILL       #171D29  Dark schematic tissue slab background
#   TISSUE_STROKE     #4A556A  Subtle tissue border and region pod outlines
#   MICRO_GROUND      #11151D  Simulated fluorescence micrograph slate-charcoal ground
#   TRACER_GOLD (GOLD)#D4A843  Generic / two-way tracer, observed post-transport label, badge highlight
#   ANTERO (CYAN)     #58C4DD  Forward (anterograde) tracer and transport (cell body -> terminals)
#   RETRO (AMBER)     #F28C28  Backward (retrograde) tracer and transport (terminals -> cell body)
#   PROJ_GREEN (GREEN)#83C167  Inferred projection arrows ONLY (A->B, B->C); never used in s03/s04/s06/s10
#   WARN_RED (RED)    #FC6255  Control failure / warning outline
#   TEXT              #E8EAF0  All primary labels (full opacity, never grey)
#   CHECK_WHITE       #FFFFFF  White check marks on passing controls and crisp micrograph borders
#
# CARRIED WORLD:
#   Schematic brain tissue cross-section (Regions A left, B center, C right) with
#   tangled pale-gray nerve fibers, carried identically from s00 -> s02 -> s03 -> s04
#   -> s06 intro -> s07 intro. Code-drawn simulated fluorescence micrograph panels
#   (numpy textured dark slate-charcoal tissue ground + curving dim fiber tracks +
#   sparse dim speckles + Gaussian GOLD bolus + varied teardrop cell bodies with dimmer
#   oval nuclei and short tapering stumps + wavy branching fibers with beaded boutons)
#   carried identically from s06 -> s07 -> s08_pause -> s09 -> s10 -> s13.
#   Top-left box (x: -6.3..-3.6, y: 1.7..3.5) is reserved for the level badge;
#   top-right corner is kept empty for the Hex encode mark.
#
# SCENE-BY-SCENE MOTION (what changes on screen and what drives it):
#   s00_g7_hook       LEVEL BADGE fades in on Grade 7; title chip 'neuronal tract tracing';
#                     faint gray vesicles drift continuously along tangled fibers; white '?' pulses.
#   s01_title         Standard TitleCard (LESSON="Methods Library").
#   s02_g7_analogy    Carried tissue stays on screen (no road grid). '?' fades out; GOLD tracer dots
#                     enter 3 Region A cells; highlighted gray axon carries bidirectional gray cargo;
#                     tagged cells and attached axons glow steady GOLD while neighbors stay muted GRAY.
#   s03_hs_anterograde Badge hops Grade 7->High school. Hero neuron A->B shows soma/axon/terminals
#                     with white signal pulse left-to-right. Pipette releases CYAN pool in A; A soma
#                     turns CYAN, CYAN packets glide A->B, B terminals brighten strongest CYAN;
#                     CYAN labels 'anterograde' and 'output to B' appear.
#   s04_hs_retrograde CYAN clears to GRAY. Faint gray packets drift B->A. Pipette releases AMBER
#                     pool in B around terminals; terminals brighten AMBER, AMBER packets glide B->A
#                     leaving AMBER trail, distant A cell bodies glow bright AMBER; AMBER labels
#                     'retrograde' and 'input from A' appear.
#   s06_col_readout   Badge hops High school->College. GOLD two-way packets travel both ways from B.
#                     Clean cut to two side-by-side simulated fluorescence micrographs ('traced slice'
#                     left, 'no-tracer control' right). White highlight pulses around right control.
#                     Direct labels 'cell bodies = inputs' (right side) and 'terminals = outputs' (left).
#   s07_col_predict   Brief (~3s) schematic pipette releasing GOLD pool into B, then full-width
#                     simulated fluorescence micrograph (Region A/B/C). GOLD injection bolus in B;
#                     teardrop GOLD cell bodies fade into A; branching beaded GOLD terminals fade into C;
#                     white question chip at bottom center.
#   s08_pause         PredictPause holding exact simulated micrograph and question chip for 4.5 s.
#   s09_col_answer    Question clears; two SEPARATE solid GREEN projection arrows (A->B, B->C) with
#                     visible gap inside B draw over lower part; dashed AMBER backward arrow (B->A)
#                     and dashed CYAN forward arrow (B->C) draw cleanly above the tissue track.
#   s10_grad_controls Badge hops College->Graduate. Two sequential side-by-side simulated micrograph
#                     pass/fail comparisons (~9 s each, NO GREEN): Control 1 injection site (confined
#                     vs spill) and Control 2 no-tracer control (dim vs background glow haze).
#   s13_close         Corner badge expands into full HopLadder at left (here=3); compact exact
#                     simulated micrograph result from s09 with separate GREEN arrows at right;
#                     four rung lines fill bottom to top on cues.
#   s14_end           Standard EndCard with the take-home line.
# =============================================================================

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# Film-specific palette constants
UNLABELED = "#9AA3B2"
UNLABELED_DIM = "#697385"
TISSUE_FILL = "#171D29"
TISSUE_STROKE = "#4A556A"
MICRO_GROUND = "#11151D"
TRACER_GOLD = GOLD          # #D4A843
ANTERO = "#58C4DD"          # cyan
RETRO = "#F28C28"           # amber
PROJ_GREEN = "#83C167"      # green (ONLY for inferred projection arrows in s09/s13)
WARN_RED = "#FC6255"        # red warning outlines
CHECK_WHITE = "#FFFFFF"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]

# Shared schematic tissue geometry constants (clear of top-left badge y>=1.7 and bottom band y<=-2.7)
TISSUE_CX = 0.0
TISSUE_CY = -0.60
TISSUE_W = 11.7
TISSUE_H = 4.05
REG_X = {"A": -4.05, "B": 0.0, "C": 4.05}
REG_Y = -0.60
REG_W = 2.75
REG_H = 3.15


# -----------------------------------------------------------------------------
# Geometry & vector helpers
# -----------------------------------------------------------------------------
def _eval_cubic(p0, p1, p2, p3, t):
    u = 1.0 - t
    return (u ** 3) * p0 + 3 * (u ** 2) * t * p1 + 3 * u * (t ** 2) * p2 + (t ** 3) * p3


def _make_bezier_path(p0, p1, p2, p3, n=28, color=UNLABELED_DIM, stroke_width=2.8, opacity=0.85):
    pts = [_eval_cubic(np.array(p0), np.array(p1), np.array(p2), np.array(p3), t) for t in np.linspace(0, 1, n)]
    c = VMobject(color=color, stroke_width=stroke_width, stroke_opacity=opacity)
    c.set_points_smoothly(pts)
    c._bez = (np.array(p0), np.array(p1), np.array(p2), np.array(p3))
    return c


def _make_branches(tip_pt, direction=1.0, color=UNLABELED, stroke_width=2.8, scale=1.0):
    """Fine branching axonal terminals fanning out from tip_pt (for schematic views)."""
    tip = np.array(tip_pt, dtype=float)
    d = direction
    specs = [
        [(0.0, 0.0), (0.32 * d, 0.24), (0.58 * d, 0.42)],
        [(0.32 * d, 0.24), (0.55 * d, 0.14)],
        [(0.0, 0.0), (0.36 * d, 0.0), (0.64 * d, 0.06)],
        [(0.0, 0.0), (0.32 * d, -0.24), (0.56 * d, -0.40)],
        [(0.32 * d, -0.24), (0.54 * d, -0.14)],
    ]
    g = VGroup()
    for seg in specs:
        pts = [tip + scale * np.array([dx, dy, 0.0]) for dx, dy in seg]
        m = VMobject(color=color, stroke_width=stroke_width)
        m.set_points_smoothly(pts)
        g.add(m)
    for dx, dy in [(0.58 * d, 0.42), (0.55 * d, 0.14), (0.64 * d, 0.06), (0.56 * d, -0.40), (0.54 * d, -0.14)]:
        g.add(Dot(tip + scale * np.array([dx, dy, 0.0]), radius=0.058 * scale, color=color))
    return g


def _make_pipette(tip_pt, angle=-0.55, length=1.65, color=ANTERO):
    """Simple schematic glass pipette pointing down toward tip_pt."""
    tip = np.array(tip_pt, dtype=float)
    d = np.array([-np.sin(angle), np.cos(angle), 0.0])
    n = np.array([d[1], -d[0], 0.0])
    p_tip = tip
    p_mid_l = tip + d * 0.65 + n * 0.075
    p_mid_r = tip + d * 0.65 - n * 0.075
    p_top_l = tip + d * length + n * 0.13
    p_top_r = tip + d * length - n * 0.13
    body = Polygon(p_tip, p_mid_l, p_top_l, p_top_r, p_mid_r,
                   stroke_color=TEXT, stroke_width=2.5, fill_color=color, fill_opacity=0.25)
    liquid = Polygon(p_tip, tip + d * 0.45 + n * 0.055, tip + d * 0.45 - n * 0.055,
                     stroke_width=0, fill_color=color, fill_opacity=0.9)
    g = VGroup(body, liquid)
    g.layout_ok = True
    return g


def _make_checkmark(center, size=0.45, color=CHECK_WHITE):
    c = np.array(center, dtype=float)
    pts = [c + np.array([-0.42, 0.02, 0]) * size,
           c + np.array([-0.10, -0.32, 0]) * size,
           c + np.array([0.46, 0.36, 0]) * size]
    m = VMobject(color=color, stroke_width=5.5)
    m.set_points_as_corners(pts)
    m.set_cap_style(CapStyleType.ROUND)
    m.joint_type = LineJointType.ROUND
    return m


# -----------------------------------------------------------------------------
# Level badge helper (exact spec: x -6.3..-3.6, y 1.7..3.5, ~1.6 units tall)
# -----------------------------------------------------------------------------
def level_badge(level_index):
    """Mini HopLadder badge at top-left with Hex on current rung and level name in GOLD size 32."""
    x = -6.02
    half = 0.20
    y0 = 1.88
    spacing = 0.36
    rung_ys = [y0 + i * spacing for i in range(4)]
    rail_bot = y0 - 0.14
    rail_top = rung_ys[3] + 0.42

    rails = VGroup(*[
        Line([x + s * half, rail_bot, 0], [x + s * half, rail_top, 0], color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, ry, 0], [x + half, ry, 0], color=TEXT, stroke_width=4.0)
        for ry in rung_ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line([x - half * 0.85, rung_ys[level_index], 0],
                     [x + half * 0.85, rung_ys[level_index], 0],
                     color=TRACER_GOLD, stroke_width=4.8)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hexm = hex_mascot(0.32)
    hexm.move_to([x, rung_ys[level_index] + hexm.height / 2 + 0.02, 0])
    hexm.layout_ok = True

    name = T(LEVEL_NAMES[level_index], size=32, color=TRACER_GOLD, weight=BOLD)
    name.move_to([x + half + 0.20, (rail_bot + rail_top) / 2, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_rung, hexm, name)
    g.rails = rails
    g.rungs = rungs
    g.gold_rung = gold_rung
    g.hex = hexm
    g.level_name = name
    g.rung_ys = rung_ys
    g.lx = x
    g.half = half
    g.name_anchor = np.array([x + half + 0.20, (rail_bot + rail_top) / 2, 0])
    g.level_index = level_index
    return g


def animate_badge_hop(scene, badge, new_index, run_time=0.6):
    """Hex hops up one rung in a short arc, gold moves up, and level name swaps."""
    target_y = badge.rung_ys[new_index]
    hex_target = np.array([badge.lx, target_y + badge.hex.height / 2 + 0.02, 0])
    new_name = T(LEVEL_NAMES[new_index], size=32, color=TRACER_GOLD, weight=BOLD)
    new_name.move_to(badge.name_anchor, aligned_edge=LEFT)
    old_name = badge.level_name
    scene.play(
        badge.hex.animate(path_arc=-1.1).move_to(hex_target),
        badge.gold_rung.animate.move_to([badge.lx, target_y, 0]),
        swap(old_name, new_name, run_time=run_time),
        run_time=run_time,
    )
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)
    badge.level_name = new_name
    badge.level_index = new_index


# -----------------------------------------------------------------------------
# Carried schematic brain tissue builder (Regions A, B, C + tangled bundles)
# -----------------------------------------------------------------------------
def build_tissue(seed=7, show_labels=True):
    rng = np.random.default_rng(seed)

    slab = RoundedRectangle(
        corner_radius=0.35, width=TISSUE_W, height=TISSUE_H,
        stroke_color=TISSUE_STROKE, stroke_width=3.2,
        fill_color=TISSUE_FILL, fill_opacity=0.98,
    ).move_to([TISSUE_CX, TISSUE_CY, 0])

    pods = VGroup()
    labels = VGroup()
    for name in ("A", "B", "C"):
        cx = REG_X[name]
        pod = RoundedRectangle(
            corner_radius=0.28, width=REG_W, height=REG_H,
            stroke_color=TISSUE_STROKE, stroke_width=2.4,
            fill_color="#1F2738", fill_opacity=0.92,
        ).move_to([cx, REG_Y, 0])
        pods.add(pod)
        if show_labels:
            lab = T(f"Region {name}", size=26, color=TEXT, weight=BOLD)
            lab.move_to([cx, REG_Y + REG_H / 2 - 0.30, 0])
            labels.add(lab)

    # Dense tangled bundles connecting A-B and B-C
    bundle_ab = VGroup()
    bundle_bc = VGroup()
    ab_paths = []
    bc_paths = []
    for k in range(15):
        ya = REG_Y - 1.12 + (k / 14.0) * 2.02 + rng.uniform(-0.07, 0.07)
        yb = REG_Y - 1.12 + ((k + rng.integers(-2, 3)) % 15) / 14.0 * 2.02
        y1 = ya + rng.uniform(-0.45, 0.45)
        y2 = yb + rng.uniform(-0.45, 0.45)
        p0 = (REG_X["A"] + 0.90, ya, 0.0)
        p1 = (-2.50 + rng.uniform(-0.15, 0.15), y1, 0.0)
        p2 = (-1.55 + rng.uniform(-0.15, 0.15), y2, 0.0)
        p3 = (REG_X["B"] - 0.90, yb, 0.0)
        c = _make_bezier_path(p0, p1, p2, p3, color=UNLABELED_DIM, stroke_width=rng.uniform(2.2, 3.2), opacity=0.80)
        c.layout_ok = True
        bundle_ab.add(c)
        ab_paths.append(c._bez)

    for k in range(15):
        yb = REG_Y - 1.12 + (k / 14.0) * 2.02 + rng.uniform(-0.07, 0.07)
        yc = REG_Y - 1.12 + ((k + rng.integers(-2, 3)) % 15) / 14.0 * 2.02
        y1 = yb + rng.uniform(-0.45, 0.45)
        y2 = yc + rng.uniform(-0.45, 0.45)
        p0 = (REG_X["B"] + 0.90, yb, 0.0)
        p1 = (1.55 + rng.uniform(-0.15, 0.15), y1, 0.0)
        p2 = (2.50 + rng.uniform(-0.15, 0.15), y2, 0.0)
        p3 = (REG_X["C"] - 0.90, yc, 0.0)
        c = _make_bezier_path(p0, p1, p2, p3, color=UNLABELED_DIM, stroke_width=rng.uniform(2.2, 3.2), opacity=0.80)
        c.layout_ok = True
        bundle_bc.add(c)
        bc_paths.append(c._bez)

    cell_coords = {
        "A": [(-4.58, 0.12), (-3.95, 0.25), (-3.45, -0.15), (-4.45, -0.65),
              (-3.72, -0.82), (-4.52, -1.42), (-3.85, -1.52), (-3.32, -1.16)],
        "B": [(-0.58, 0.20), (0.05, 0.28), (0.58, 0.00), (-0.48, -0.55),
              (0.15, -0.68), (0.62, -0.84), (-0.42, -1.38), (0.35, -1.48)],
        "C": [(3.42, 0.08), (4.05, 0.22), (4.60, -0.12), (3.52, -0.62),
              (4.25, -0.78), (4.65, -1.34), (3.88, -1.50), (3.35, -1.20)],
    }
    cells = {}
    all_cells = VGroup()
    for reg, coords in cell_coords.items():
        grp = VGroup()
        for cx, cy in coords:
            dot = Circle(radius=0.18, stroke_color=UNLABELED, stroke_width=2.4,
                         fill_color="#2C3548", fill_opacity=1.0).move_to([cx, cy, 0])
            grp.add(dot)
        cells[reg] = grp
        all_cells.add(grp)

    g = VGroup(slab, pods, bundle_ab, bundle_bc, all_cells, labels)
    g.slab = slab
    g.pods = pods
    g.bundle_ab = bundle_ab
    g.bundle_bc = bundle_bc
    g.ab_paths = ab_paths
    g.bc_paths = bc_paths
    g.cells = cells
    g.labels = labels
    return g


def _make_vesicles(paths, count=14, speed=0.25, color=UNLABELED, radius=0.06, seed=11, bidirectional=True):
    rng = np.random.default_rng(seed)
    dots = VGroup()
    for i in range(count):
        bez = paths[i % len(paths)]
        t0 = rng.uniform(0.0, 1.0)
        direction = 1.0 if (not bidirectional or i % 2 == 0) else -1.0
        spd = abs(speed) * rng.uniform(0.80, 1.25)
        d = Dot(radius=radius, color=color, fill_opacity=0.9)
        d._t = t0
        d._bez = bez
        d._dir = direction
        d._spd = spd
        d.move_to(_eval_cubic(*bez, t0))

        def step(mob, dt):
            mob._t = (mob._t + mob._dir * mob._spd * dt) % 1.0
            mob.move_to(_eval_cubic(*mob._bez, mob._t))

        d.add_updater(step)
        dots.add(d)
    return dots


# -----------------------------------------------------------------------------
# Simulated fluorescence micrograph helpers (shared across s06, s07, s08, s09, s10, s13)
# -----------------------------------------------------------------------------
def _smooth_2d(arr, passes=3):
    """Fast box/binomial smoothing without scipy dependency."""
    out = arr.astype(np.float32)
    for _ in range(passes):
        out = (
            out
            + np.roll(out, 1, axis=0) + np.roll(out, -1, axis=0)
            + np.roll(out, 1, axis=1) + np.roll(out, -1, axis=1)
        ) / 5.0
    return out


def _make_micrograph_image(width_u, height_u, seed=42, boluses=None, bg_haze=False, px_w=440):
    """Generate a deterministic dark slate-charcoal fluorescence tissue texture ImageMobject.

    boluses: list of dicts with keys cx, cy (normalized 0..1 from top-left? No: x in 0..1 left-right,
             y in 0..1 bottom-top), sx, sy (gaussian sigma in normalized units), intensity (0..1.2),
             optional color_rgb tuple (defaults to TRACER_GOLD).
    bg_haze: if True, overlays patchy bright GOLD autofluorescence haze across the whole frame.
    """
    rng = np.random.default_rng(seed)
    px_h = max(120, int(round(px_w * height_u / width_u)))
    # Base slate-charcoal ground (#11151D)
    img = np.zeros((px_h, px_w, 3), dtype=np.float32)
    base_rgb = np.array([17.0, 21.0, 30.0], dtype=np.float32)
    img[:, :, :] = base_rgb

    # Soft multi-scale tissue grain
    fine = rng.normal(0.0, 4.5, (px_h, px_w)).astype(np.float32)
    coarse = _smooth_2d(rng.normal(0.0, 14.0, (px_h, px_w)), passes=6)
    very_coarse = _smooth_2d(rng.normal(0.0, 22.0, (px_h, px_w)), passes=14)
    grain = fine + coarse * 0.75 + very_coarse * 0.55
    for c in range(3):
        img[:, :, c] += grain * (0.85 if c == 0 else (0.95 if c == 1 else 1.15))

    # Subtle curving dim gray fiber tracks across tissue
    yy, xx = np.mgrid[0:px_h, 0:px_w].astype(np.float32)
    xn = xx / max(1, px_w - 1)
    yn = 1.0 - yy / max(1, px_h - 1)  # 0 bottom .. 1 top
    for i in range(11):
        y0 = 0.08 + 0.84 * (i / 10.0) + rng.uniform(-0.04, 0.04)
        amp = rng.uniform(0.025, 0.07)
        freq = rng.uniform(0.8, 1.8)
        phase = rng.uniform(0, 2 * np.pi)
        slope = rng.uniform(-0.10, 0.10)
        yc = y0 + slope * (xn - 0.5) + amp * np.sin(2 * np.pi * freq * xn + phase)
        thick = rng.uniform(0.005, 0.011)
        band = np.exp(-0.5 * ((yn - yc) / thick) ** 2)
        strength = rng.uniform(5.0, 12.0)
        img[:, :, 0] += band * strength * 0.88
        img[:, :, 1] += band * strength * 0.94
        img[:, :, 2] += band * strength * 1.12

    # Sparse dim background speckles (looks like stained slice autofluorescence noise)
    n_spec = int(px_w * px_h * 0.0012)
    sx_idx = rng.integers(0, px_w, size=n_spec)
    sy_idx = rng.integers(0, px_h, size=n_spec)
    amp_spec = rng.uniform(14.0, 42.0, size=n_spec)
    img[sy_idx, sx_idx, 0] += amp_spec * 0.95
    img[sy_idx, sx_idx, 1] += amp_spec * 0.92
    img[sy_idx, sx_idx, 2] += amp_spec * 0.80

    gold_rgb = np.array([212.0, 168.0, 67.0], dtype=np.float32)  # #D4A843
    core_rgb = np.array([248.0, 224.0, 140.0], dtype=np.float32)

    # Optional diffuse Gaussian GOLD injection bolus(es)
    if boluses:
        for b in boluses:
            cx, cy = b["cx"], b["cy"]
            sx, sy = b["sx"], b["sy"]
            inten = b.get("intensity", 1.0)
            dist2 = ((xn - cx) / sx) ** 2 + ((yn - cy) / sy) ** 2
            halo = np.exp(-0.5 * dist2)
            tight = np.exp(-1.7 * dist2)
            # Subtle organic irregularity so it looks like diffused dye, not a geometric circle
            mod = np.clip(0.88 + 0.16 * _smooth_2d(rng.normal(0.0, 1.0, (px_h, px_w)), passes=8), 0.65, 1.18)
            halo *= mod * inten
            tight *= mod * inten
            col = np.array(b.get("color_rgb", gold_rgb), dtype=np.float32)
            for c in range(3):
                img[:, :, c] += halo * col[c] * 0.72 + tight * core_rgb[c] * 0.55

    # Optional patchy bright GOLD background haze (Control 2 fail)
    if bg_haze:
        p1 = _smooth_2d(rng.normal(0.0, 1.0, (px_h, px_w)), passes=18)
        p1 = (p1 - p1.min()) / max(1e-5, (p1.max() - p1.min()))
        p2 = _smooth_2d(rng.normal(0.0, 1.0, (px_h, px_w)), passes=7)
        p2 = (p2 - p2.min()) / max(1e-5, (p2.max() - p2.min()))
        patch = np.clip(0.28 + 0.75 * p1 + 0.35 * p2, 0.0, 1.0) ** 1.35
        for c in range(3):
            img[:, :, c] += patch * gold_rgb[c] * 0.68

    # Gentle vignette near frame edges
    vig = 1.0 - 0.18 * (((xn - 0.5) * 2.0) ** 2 + ((yn - 0.5) * 2.0) ** 2)
    vig = np.clip(vig, 0.72, 1.0)
    img *= vig[:, :, None]

    arr = np.clip(img, 0, 255).astype(np.uint8)
    mob = ImageMobject(arr)
    mob.scale_to_fit_width(width_u)
    mob.stretch_to_fit_height(height_u)
    mob.layout_ok = True
    return mob


def _make_fluorescent_soma(center, angle=0.2, scale=1.0, color=TRACER_GOLD, dim=False):
    """Teardrop/ovoid fluorescent cell body with soft halo, dimmer oval nucleus, and short tapering stump."""
    c = np.array(center, dtype=float)
    # Local coords facing +X (stump extends toward +X)
    ca, sa = np.cos(angle), np.sin(angle)
    rot = lambda x, y: c + scale * np.array([x * ca - y * sa, x * sa + y * ca, 0.0])

    # Teardrop soma silhouette (smooth polygon)
    pts_local = [
        (-0.22, 0.00), (-0.19, 0.13), (-0.08, 0.19), (0.06, 0.16),
        (0.18, 0.08), (0.34, 0.025), (0.34, -0.025), (0.18, -0.08),
        (0.06, -0.16), (-0.08, -0.19), (-0.19, -0.13),
    ]
    halo = Polygon(*[rot(x * 1.32, y * 1.32) for x, y in pts_local],
                   stroke_width=0, fill_color=color,
                   fill_opacity=(0.06 if dim else 0.24))
    halo.round_corners(0.08 * scale)

    body = Polygon(*[rot(x, y) for x, y in pts_local],
                   stroke_color=color, stroke_width=(1.2 if dim else 1.8),
                   stroke_opacity=(0.35 if dim else 0.90),
                   fill_color=color, fill_opacity=(0.22 if dim else 0.88))
    body.round_corners(0.06 * scale)

    # Short tapering axon/dendrite stump extending further from teardrop tip
    stump = VMobject(color=color, stroke_width=(2.2 if dim else 3.2),
                     stroke_opacity=(0.28 if dim else 0.82))
    stump.set_points_smoothly([rot(0.22, 0.0), rot(0.46, 0.05), rot(0.68, -0.02)])

    # Dimmer oval nucleus core inside the ovoid soma
    nuc_pts = [rot(-0.04 + 0.095 * np.cos(th), 0.072 * np.sin(th)) for th in np.linspace(0, 2 * np.pi, 16, endpoint=False)]
    nuc = Polygon(*nuc_pts, stroke_width=0,
                  fill_color=("#202632" if dim else "#5B4820"),
                  fill_opacity=(0.82 if dim else 0.86))

    g = VGroup(halo, stump, body, nuc)
    g.layout_ok = True
    return g


def _make_soma_cluster(center, count=4, spread=0.55, scale=1.0, seed=101, color=TRACER_GOLD, dim=False):
    """Varied teardrop/ovoid cell body cluster with natural angles and slight size variation."""
    rng = np.random.default_rng(seed)
    cx, cy = center[0], center[1]
    offsets = [
        (-0.42, 0.42), (0.36, 0.28), (-0.28, -0.36), (0.40, -0.44),
        (0.02, 0.04),
    ][:count]
    grp = VGroup()
    for i, (ox, oy) in enumerate(offsets):
        ang = rng.uniform(-0.85, 0.85) + (0.0 if i % 2 == 0 else np.pi * 0.15)
        sc = scale * rng.uniform(0.86, 1.16)
        px = cx + ox * spread + rng.uniform(-0.06, 0.06)
        py = cy + oy * spread + rng.uniform(-0.06, 0.06)
        grp.add(_make_fluorescent_soma([px, py, 0], angle=ang, scale=sc, color=color, dim=dim))
    grp.layout_ok = True
    return grp


def _make_beaded_terminals(center, width=1.9, height=2.2, direction=1.0, seed=202, color=TRACER_GOLD, n_main=5, scale=1.0):
    """Delicate spray of fine wavy branching GOLD fibers dotted with bright beaded boutons/varicosities."""
    rng = np.random.default_rng(seed)
    cx, cy = center[0], center[1]
    grp = VGroup()
    d = direction

    for i in range(n_main):
        frac = (i / max(1, n_main - 1)) - 0.5
        y_start = cy + frac * height * 0.56 + rng.uniform(-0.08, 0.08)
        x_start = cx - d * width * 0.44
        # Build wavy primary axon curving across the terminal field
        pts = []
        n_seg = 7
        for s in range(n_seg):
            t = s / (n_seg - 1)
            px = x_start + d * t * width * rng.uniform(0.88, 1.04)
            py = y_start + frac * height * 0.42 * t + np.sin(t * 2.4 * np.pi + i * 1.3) * 0.14 * scale + rng.uniform(-0.04, 0.04)
            pts.append(np.array([px, py, 0.0]))
        halo_w = VMobject(color=color, stroke_width=4.6 * scale, stroke_opacity=0.22)
        halo_w.set_points_smoothly(pts)
        fiber = VMobject(color=color, stroke_width=1.8 * scale, stroke_opacity=0.88)
        fiber.set_points_smoothly(pts)
        grp.add(halo_w, fiber)

        # Beaded boutons / varicosities along the main wavy fiber
        for s in (1, 2, 3, 4, 5, 6):
            pt = pts[s]
            rad = rng.uniform(0.032, 0.056) * scale
            b_halo = Dot(pt, radius=rad * 2.0, color=color, fill_opacity=0.24)
            b_core = Dot(pt, radius=rad, color="#F8E29B", fill_opacity=0.95)
            grp.add(b_halo, b_core)

        # Two delicate side branches per fiber with terminal boutons
        for b_idx in (2, 4):
            base = pts[b_idx]
            ang_sign = 1.0 if (i + b_idx) % 2 == 0 else -1.0
            b_pts = [
                base,
                base + np.array([d * 0.24 * scale, ang_sign * rng.uniform(0.16, 0.30) * scale, 0.0]),
                base + np.array([d * 0.48 * scale, ang_sign * rng.uniform(0.28, 0.48) * scale, 0.0]),
            ]
            bf = VMobject(color=color, stroke_width=1.35 * scale, stroke_opacity=0.78)
            bf.set_points_smoothly(b_pts)
            grp.add(bf)
            for bp in (b_pts[1], b_pts[2]):
                rad = rng.uniform(0.028, 0.050) * scale
                grp.add(
                    Dot(bp, radius=rad * 1.9, color=color, fill_opacity=0.24),
                    Dot(bp, radius=rad, color="#F8E29B", fill_opacity=0.95),
                )

    grp.layout_ok = True
    return grp


def build_micrograph_panel(width_u, height_u, center=(0.0, 0.0), seed=42, boluses=None, bg_haze=False,
                           border_color=CHECK_WHITE, border_width=2.6, px_w=440):
    """Framed simulated fluorescence micrograph panel with dark slate-charcoal textured ground."""
    img = _make_micrograph_image(width_u, height_u, seed=seed, boluses=boluses, bg_haze=bg_haze, px_w=px_w)
    border = Rectangle(width=width_u, height=height_u, stroke_color=border_color, stroke_width=border_width,
                       fill_opacity=0.0)
    border.layout_ok = True
    img.move_to([center[0], center[1], 0])
    border.move_to([center[0], center[1], 0])
    g = Group(img, border)
    g.img = img
    g.border = border
    return g


def build_abc_micrograph(width_u=12.1, height_u=4.95, center=(0.0, -0.18),
                         show_a_bodies=True, show_c_terminals=True, show_region_labels=True,
                         show_top_label=True, top_label_text="simulated micrograph, after transport",
                         px_w=540, seed=77, soma_scale=1.08, term_scale=1.02):
    """Full-width 3-column (Region A / B / C) simulated fluorescence micrograph used in s07, s08, s09, s13."""
    cx, cy = center
    panel = build_micrograph_panel(
        width_u, height_u, center=center, seed=seed,
        boluses=[{"cx": 0.50, "cy": 0.48, "sx": 0.115, "sy": 0.25, "intensity": 1.05}],
        px_w=px_w,
    )

    # Subtle vertical dashed column dividers between A | B | C
    div_l = DashedLine([cx - width_u / 6, cy - height_u / 2 + 0.08, 0],
                       [cx - width_u / 6, cy + height_u / 2 - 0.08, 0],
                       color=UNLABELED_DIM, stroke_width=1.4, stroke_opacity=0.45, dash_length=0.14)
    div_r = DashedLine([cx + width_u / 6, cy - height_u / 2 + 0.08, 0],
                       [cx + width_u / 6, cy + height_u / 2 - 0.08, 0],
                       color=UNLABELED_DIM, stroke_width=1.4, stroke_opacity=0.45, dash_length=0.14)
    div_l.layout_ok = True
    div_r.layout_ok = True

    reg_labels = VGroup()
    if show_region_labels:
        for name, dx in (("Region A", -width_u / 3), ("Region B", 0.0), ("Region C", width_u / 3)):
            lbl = T(name, size=28, color=TEXT, weight=BOLD)
            lbl.move_to([cx + dx, cy + height_u / 2 - 0.34, 0])
            reg_labels.add(lbl)

    top_tag = VGroup()
    if show_top_label:
        tt = T(top_label_text, size=24, color=TEXT)
        tt.move_to([cx, cy + height_u / 2 + 0.30, 0])
        top_tag.add(tt)

    a_bodies = _make_soma_cluster(
        [cx - width_u / 3, cy - 0.12, 0],
        count=4, spread=min(0.95, width_u * 0.082), scale=soma_scale, seed=107,
    ) if show_a_bodies else VGroup()

    c_terms = _make_beaded_terminals(
        [cx + width_u / 3, cy - 0.12, 0],
        width=width_u * 0.24, height=height_u * 0.56, direction=1.0, seed=209, n_main=5, scale=term_scale,
    ) if show_c_terminals else VGroup()

    g = Group(panel, div_l, div_r, reg_labels, top_tag, a_bodies, c_terms)
    g.panel = panel
    g.divs = VGroup(div_l, div_r)
    g.reg_labels = reg_labels
    g.top_tag = top_tag
    g.a_bodies = a_bodies
    g.c_terms = c_terms
    return g


# =============================================================================
# S00: Hook (LEVEL BADGE fades in on Grade 7; title chip; tangled gray fibers + white '?')
# =============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tissue = build_tissue(seed=7, show_labels=True)
        tag = scope_tag("schematic", size=24, color=GREY)

        ves_ab = _make_vesicles(tissue.ab_paths, count=14, speed=0.26, color=UNLABELED, radius=0.056, seed=21)
        ves_bc = _make_vesicles(tissue.bc_paths, count=14, speed=0.26, color=UNLABELED, radius=0.056, seed=22)

        self.add(tissue, tag, ves_ab, ves_bc)
        self.play(FadeIn(badge), run_time=0.45)

        title_bg = RoundedRectangle(corner_radius=0.14, width=5.6, height=0.72,
                                    stroke_color=TEXT, stroke_width=2.4,
                                    fill_color=BG, fill_opacity=0.95).move_to([0.25, 2.55, 0])
        title_txt = T("neuronal tract tracing", size=34, color=TEXT, weight=BOLD).move_to(title_bg)
        title_chip = VGroup(title_bg, title_txt)

        self.at("neuronal track tracing")
        self.play(FadeIn(title_chip, shift=DOWN * 0.12), run_time=0.55)

        self.at("how can anyone follow")
        q_bg = RoundedRectangle(corner_radius=0.18, width=0.96, height=0.96,
                                stroke_color=CHECK_WHITE, stroke_width=3.6,
                                fill_color=BG, fill_opacity=0.96).move_to([-2.02, -0.60, 0])
        q_txt = T("?", size=56, color=CHECK_WHITE, weight=BOLD).move_to(q_bg)
        q_chip = VGroup(q_bg, q_txt)
        q_chip.layout_ok = True
        self.play(FadeIn(q_chip, scale=0.8), run_time=0.5)
        self.play(q_chip.animate.scale(1.16), rate_func=there_and_back, run_time=0.65)
        self.play(q_chip.animate.scale(1.10), rate_func=there_and_back, run_time=0.55)
        self.finish()


# =============================================================================
# S01: Title Card
# =============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Neuronal Tract Tracing, From Cargo to Controls"


# =============================================================================
# S02: Grade 7 Analogy (EXACT carried schematic brain tissue — NO road grid, NO hub diagram)
# =============================================================================
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tissue = build_tissue(seed=7, show_labels=True)
        tag = scope_tag("schematic", size=24, color=GREY)

        q_bg = RoundedRectangle(corner_radius=0.18, width=0.96, height=0.96,
                                stroke_color=CHECK_WHITE, stroke_width=3.6,
                                fill_color=BG, fill_opacity=0.96).move_to([-2.02, -0.60, 0])
        q_txt = T("?", size=56, color=CHECK_WHITE, weight=BOLD).move_to(q_bg)
        q_chip = VGroup(q_bg, q_txt)
        q_chip.layout_ok = True

        # Keep faint baseline vesicle traffic moving on the gray fibers
        bg_ves_ab = _make_vesicles(tissue.ab_paths[:8], count=8, speed=0.22, color=UNLABELED, radius=0.048, seed=5)
        bg_ves_bc = _make_vesicles(tissue.bc_paths[:8], count=8, speed=0.22, color=UNLABELED, radius=0.048, seed=6)
        self.add(badge, tissue, bg_ves_ab, bg_ves_bc, q_chip, tag)

        # '?' chip fades out as narration begins
        self.play(FadeOut(q_chip), run_time=0.4)

        # On 'labels, called tracers', small GOLD dots appear beside 3 Region A cell bodies and move inside
        self.at("labels called tracers")
        chosen_idx = [1, 3, 6]
        tracer_dots = VGroup()
        targets = []
        for idx in chosen_idx:
            cpos = tissue.cells["A"][idx].get_center()
            start = cpos + np.array([-0.55, 0.16, 0.0])
            tracer_dots.add(Dot(start, radius=0.105, color=TRACER_GOLD))
            targets.append(cpos)
        tracer_lbl = T("tracer", size=30, color=TRACER_GOLD, weight=BOLD).move_to([-4.05, -3.02, 0])
        leader = Line([-4.05, -2.74, 0], tissue.cells["A"][6].get_center() + DOWN * 0.22,
                      color=TRACER_GOLD, stroke_width=2.6)
        leader.layout_ok = True
        self.play(FadeIn(tracer_dots), FadeIn(tracer_lbl), Create(leader), run_time=0.55)
        self.play(*[d.animate.move_to(pos) for d, pos in zip(tracer_dots, targets)], run_time=1.0)
        self.play(
            *[tissue.cells["A"][idx].animate.set_fill(TRACER_GOLD, opacity=0.95).set_stroke(TRACER_GOLD)
              for idx in chosen_idx],
            FadeOut(tracer_dots),
            run_time=0.55,
        )

        # Build the three attached axons from the tagged Region A cell bodies into the central bundle
        def _axon_end(cell_idx, ctrl):
            # end just outside the gray B cell outline (radius 0.18) with a visible gap
            c = tissue.cells["B"][cell_idx].get_center()
            u = ctrl - c
            u = u / np.linalg.norm(u)
            return c + u * (0.18 + 0.32)

        _c2 = [np.array([-1.55, -0.05, 0.0]), np.array([-1.55, -0.92, 0.0]), np.array([-1.50, -1.10, 0.0])]
        attached_bezs = [
            (tissue.cells["A"][1].get_center() + RIGHT * 0.18,
             np.array([-2.60, 0.42, 0.0]), _c2[0], _axon_end(0, _c2[0])),
            (tissue.cells["A"][3].get_center() + RIGHT * 0.18,
             np.array([-2.55, -0.18, 0.0]), _c2[1], _axon_end(3, _c2[1])),
            (tissue.cells["A"][6].get_center() + RIGHT * 0.18,
             np.array([-2.50, -1.65, 0.0]), _c2[2], _axon_end(6, _c2[2])),
        ]
        hero_bez = attached_bezs[1]
        hero_axon = _make_bezier_path(*hero_bez, color="#DCE2EC", stroke_width=5.4, opacity=1.0)
        hero_axon.layout_ok = True
        other_attached = VGroup(
            _make_bezier_path(*attached_bezs[0], color=UNLABELED_DIM, stroke_width=3.2, opacity=0.85),
            _make_bezier_path(*attached_bezs[2], color=UNLABELED_DIM, stroke_width=3.2, opacity=0.85),
        )
        for m in other_attached:
            m.layout_ok = True

        axon_lbl = T("axon", size=30, color=TEXT, weight=BOLD).move_to([-2.02, 1.82, 0])
        axon_mid = _eval_cubic(*hero_bez, 0.50)
        axon_leader = Line(
            [axon_lbl.get_center()[0], axon_lbl.get_bottom()[1] - 0.06, 0],
            axon_mid + UP * 0.08,
            color=TEXT, stroke_width=2.6,
        )
        axon_leader.layout_ok = True
        cargo_fwd = _make_vesicles([hero_bez], count=3, speed=0.44, color=TEXT, radius=0.078, seed=3, bidirectional=False)
        cargo_bwd = _make_vesicles([hero_bez], count=3, speed=0.44, color=UNLABELED, radius=0.078, seed=4, bidirectional=False)
        for d in cargo_bwd:
            d._dir = -1.0

        self.at("haul cargo both ways")
        self.add(cargo_fwd, cargo_bwd)

        self.at("long fibers called axons")
        self.play(
            Create(hero_axon), FadeIn(other_attached),
            FadeIn(axon_lbl), Create(axon_leader),
            run_time=0.65,
        )

        # Tagged cell bodies AND their attached axons glow steady GOLD; neighbors stay muted GRAY
        self.at("lighting up only cells that took it in")
        self.play(
            hero_axon.animate.set_stroke(color=TRACER_GOLD, width=5.4, opacity=1.0),
            *[m.animate.set_stroke(color=TRACER_GOLD, width=4.6, opacity=0.95) for m in other_attached],
            *[tissue.cells["A"][idx].animate.set_fill(TRACER_GOLD, opacity=1.0).set_stroke(TRACER_GOLD, width=3.4)
              for idx in chosen_idx],
            run_time=0.85,
        )
        self.finish()


# =============================================================================
# S03: High school — Anterograde (badge hops 0 -> 1; NO GREEN)
# =============================================================================
class S03HsAnterograde(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tissue = build_tissue(seed=7, show_labels=True)
        tag = scope_tag("schematic", size=24, color=GREY)

        # Briefly carry GOLD glow from s02 on the 3 Region A cells, clearing gently to GRAY
        chosen_idx = [1, 3, 6]
        for idx in chosen_idx:
            tissue.cells["A"][idx].set_fill(TRACER_GOLD, opacity=0.95).set_stroke(TRACER_GOLD)

        self.add(badge, tissue, tag)

        soma_pos = tissue.cells["A"][3].get_center()
        hero_bez = (
            soma_pos + np.array([0.18, 0.0, 0.0]),
            np.array([-2.35, -0.18, 0.0]),
            np.array([-1.55, -0.68, 0.0]),
            np.array([-0.88, -0.50, 0.0]),
        )
        hero_soma = Circle(radius=0.23, stroke_color=TEXT, stroke_width=3.2,
                           fill_color="#2C3548", fill_opacity=1.0).move_to(soma_pos)
        hero_axon = _make_bezier_path(*hero_bez, color=TEXT, stroke_width=4.4, opacity=1.0)
        hero_axon.layout_ok = True
        hero_terms = _make_branches([-0.88, -0.50, 0.0], direction=1.0, color=TEXT, stroke_width=3.4, scale=0.86)
        hero_terms.layout_ok = True

        self.at("signals travel one way")
        animate_badge_hop(self, badge, 1, run_time=0.6)
        self.play(
            *[tissue.cells["A"][idx].animate.set_fill("#2C3548", opacity=1.0).set_stroke(UNLABELED)
              for idx in chosen_idx],
            run_time=0.5,
        )

        self.at("cell body")
        cb_lbl = T("cell body", size=28, color=TEXT, weight=BOLD).move_to([-4.05, -3.02, 0])
        self.play(FadeIn(hero_soma), FadeIn(cb_lbl), run_time=0.5)

        self.at("along its axon")
        ax_lbl = T("axon", size=28, color=TEXT, weight=BOLD).move_to([-2.02, -3.02, 0])
        self.play(Create(hero_axon), FadeIn(ax_lbl), run_time=0.45)

        self.at("to the tips called terminals")
        tm_lbl = T("terminals", size=28, color=TEXT, weight=BOLD).move_to([0.0, -3.02, 0])
        sig_dot = Dot(_eval_cubic(*hero_bez, 0.0), radius=0.11, color=CHECK_WHITE)
        self.play(Create(hero_terms), FadeIn(tm_lbl), FadeIn(sig_dot), run_time=0.4)
        self.play(MoveAlongPath(sig_dot, hero_axon), run_time=1.05, rate_func=linear)
        self.play(FadeOut(sig_dot), run_time=0.2)

        # Pipette lowers into Region A and releases soft CYAN tracer pool
        self.at("inject a forward")
        pip = _make_pipette(soma_pos + np.array([-0.20, 0.14, 0.0]), angle=0.65, length=1.40, color=ANTERO)
        pool = Ellipse(width=1.55, height=1.35, stroke_color=ANTERO, stroke_width=2.2,
                       fill_color=ANTERO, fill_opacity=0.0).move_to(soma_pos + np.array([0.05, -0.05, 0.0]))
        pool.layout_ok = True
        self.play(FadeIn(pip, shift=DOWN * 0.4), run_time=0.5)
        self.play(pool.animate.set_fill(ANTERO, opacity=0.34), run_time=0.6)

        self.at("anterograde")
        self.play(hero_soma.animate.set_fill(ANTERO, opacity=0.92).set_stroke(ANTERO), run_time=0.45)
        cyan_pkts = _make_vesicles([hero_bez], count=5, speed=0.56, color=ANTERO, radius=0.088, seed=31, bidirectional=False)
        self.add(cyan_pkts)
        self.play(hero_axon.animate.set_stroke(color=ANTERO, width=5.2), run_time=0.8)

        self.at("to their terminals")
        term_glow = Circle(radius=0.60, stroke_width=0, fill_color=ANTERO, fill_opacity=0.42).move_to([-0.55, -0.50, 0])
        self.play(hero_terms.animate.set_color(ANTERO), FadeIn(term_glow), run_time=0.65)
        head_lbl = T("anterograde", size=34, color=ANTERO, weight=BOLD).move_to([-0.6, 2.55, 0])
        out_lbl = T("output to B", size=30, color=ANTERO, weight=BOLD).move_to([2.4, 2.55, 0])
        self.play(FadeIn(head_lbl, shift=DOWN * 0.1), FadeIn(out_lbl, shift=DOWN * 0.1), run_time=0.45)
        self.finish()


# =============================================================================
# S04: High school — Retrograde (NO GREEN)
# =============================================================================
class S04HsRetrograde(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tissue = build_tissue(seed=7, show_labels=True)
        tag = scope_tag("schematic", size=24, color=GREY)

        soma_pos = tissue.cells["A"][3].get_center()
        hero_bez = (
            soma_pos + np.array([0.18, 0.0, 0.0]),
            np.array([-2.35, -0.18, 0.0]),
            np.array([-1.55, -0.68, 0.0]),
            np.array([-0.88, -0.50, 0.0]),
        )
        # Start with CYAN state from s03 and clear gently to GRAY
        hero_soma = Circle(radius=0.23, stroke_color=ANTERO, stroke_width=3.2,
                           fill_color=ANTERO, fill_opacity=0.9).move_to(soma_pos)
        hero_axon = _make_bezier_path(*hero_bez, color=ANTERO, stroke_width=4.6, opacity=0.95)
        hero_axon.layout_ok = True
        hero_terms = _make_branches([-0.88, -0.50, 0.0], direction=1.0, color=ANTERO, stroke_width=3.4, scale=0.86)
        hero_terms.layout_ok = True
        old_head = T("anterograde", size=34, color=ANTERO, weight=BOLD).move_to([-0.6, 2.55, 0])
        old_out = T("output to B", size=30, color=ANTERO, weight=BOLD).move_to([2.4, 2.55, 0])

        self.add(badge, tissue, hero_soma, hero_axon, hero_terms, old_head, old_out, tag)

        # Clear CYAN to GRAY; faint GRAY packets drift right-to-left from terminals to cell body
        self.at("transport also runs backward")
        ret_pkts = _make_vesicles([hero_bez], count=5, speed=0.44, color=UNLABELED, radius=0.078, seed=9, bidirectional=False)
        for d in ret_pkts:
            d._dir = -1.0
        self.play(
            FadeOut(old_head), FadeOut(old_out),
            hero_soma.animate.set_fill("#2C3548", opacity=1.0).set_stroke(TEXT),
            hero_axon.animate.set_stroke(color=TEXT, width=4.0),
            hero_terms.animate.set_color(TEXT),
            run_time=0.6,
        )
        self.add(ret_pkts)

        # Pipette moves over Region B (center third) and releases soft AMBER tracer pool around terminals
        self.at("inject a backward")
        for d in ret_pkts:
            d.clear_updaters()
        self.play(FadeOut(ret_pkts), run_time=0.3)
        pip = _make_pipette([0.15, -0.42, 0.0], angle=-0.68, length=1.45, color=RETRO)
        pool = Ellipse(width=1.65, height=1.40, stroke_color=RETRO, stroke_width=2.2,
                       fill_color=RETRO, fill_opacity=0.0).move_to([-0.25, -0.52, 0])
        pool.layout_ok = True
        self.play(FadeIn(pip, shift=DOWN * 0.4), run_time=0.55)
        self.play(pool.animate.set_fill(RETRO, opacity=0.36), run_time=0.75)

        # Terminals absorb AMBER
        self.at("terminals there absorb the dye")
        self.play(
            pool.animate.scale(1.08).set_fill(RETRO, opacity=0.42),
            hero_terms.animate.set_color(RETRO),
            run_time=0.7,
        )

        # AMBER packets glide right-to-left along the axon leaving AMBER trail until A soma glows bright AMBER
        self.at("and axons carry it back to distant cell bodies")
        amb_pkts = _make_vesicles([hero_bez], count=5, speed=0.58, color=RETRO, radius=0.088, seed=32, bidirectional=False)
        for d in amb_pkts:
            d._dir = -1.0
        self.add(amb_pkts)
        soma_glow = Circle(radius=0.50, stroke_width=0, fill_color=RETRO, fill_opacity=0.42).move_to(soma_pos)
        self.play(hero_axon.animate.set_stroke(color=RETRO, opacity=0.80, width=4.8), run_time=0.85)
        self.play(
            FadeIn(soma_glow),
            hero_soma.animate.set_fill(RETRO, opacity=0.96).set_stroke(RETRO),
            run_time=0.55,
        )
        head_lbl = T("retrograde", size=34, color=RETRO, weight=BOLD).move_to([-0.6, 2.55, 0])
        in_lbl = T("input from A", size=30, color=RETRO, weight=BOLD).move_to([2.4, 2.55, 0])
        self.play(FadeIn(head_lbl, shift=DOWN * 0.1), FadeIn(in_lbl, shift=DOWN * 0.1), run_time=0.45)
        self.finish()


# =============================================================================
# S06: College — Two-way tracer & side-by-side simulated fluorescence micrographs
# =============================================================================
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tissue = build_tissue(seed=7, show_labels=True)
        tag = scope_tag("schematic", size=24, color=GREY)
        self.add(badge, tissue, tag)

        # Hop to College on first words; GOLD two-way packets move both left and right from B
        self.at("a two way tracer")
        animate_badge_hop(self, badge, 2, run_time=0.6)

        head_lbl = T("two-way tracer", size=32, color=TRACER_GOLD, weight=BOLD).move_to([0.2, 2.55, 0])
        pool = Ellipse(width=1.55, height=1.40, stroke_color=TRACER_GOLD, stroke_width=2.2,
                       fill_color=TRACER_GOLD, fill_opacity=0.42).move_to([0.0, -0.65, 0])
        pool.layout_ok = True
        pkts_l = _make_vesicles(tissue.ab_paths[:7], count=7, speed=0.46, color=TRACER_GOLD, radius=0.078, seed=41, bidirectional=False)
        for d in pkts_l:
            d._dir = -1.0
        pkts_r = _make_vesicles(tissue.bc_paths[:7], count=7, speed=0.46, color=TRACER_GOLD, radius=0.078, seed=42, bidirectional=False)
        self.play(FadeIn(head_lbl), FadeIn(pool), run_time=0.45)
        self.add(pkts_l, pkts_r)

        # Clean transition to TWO side-by-side simulated fluorescence micrograph panels
        # LEFT (~56% frame width = 7.2 u) "traced slice"
        # RIGHT (~38% frame width = 4.9 u) "no-tracer control"
        # NO Region A/B/C labels here! NO zoom insets, NO leader lines!
        self.at("under a microscope")
        for d in (*pkts_l, *pkts_r):
            d.clear_updaters()
        self.play(FadeOut(pkts_l), FadeOut(pkts_r), FadeOut(pool), FadeOut(head_lbl), run_time=0.35)

        left_w, right_w, panel_h = 7.15, 4.85, 4.10
        left_cx, right_cx, panel_cy = -2.72, 3.85, -0.62

        traced_panel = build_micrograph_panel(
            left_w, panel_h, center=(left_cx, panel_cy), seed=61,
            boluses=[{"cx": 0.50, "cy": 0.78, "sx": 0.14, "sy": 0.19, "intensity": 1.08}],
            px_w=460,
        )
        ctrl_panel = build_micrograph_panel(
            right_w, panel_h, center=(right_cx, panel_cy), seed=62,
            boluses=None, bg_haze=False, px_w=320,
        )

        # Injection label at center-top of traced slice (with subtle dark backing for crisp readability)
        inj_txt = T("injection", size=26, color=TRACER_GOLD, weight=BOLD).move_to([left_cx, panel_cy + 1.68, 0])
        inj_pill = RoundedRectangle(corner_radius=0.08, width=inj_txt.width + 0.24, height=inj_txt.height + 0.12,
                                    fill_color=MICRO_GROUND, fill_opacity=0.80, stroke_width=0).move_to(inj_txt)
        inj_lbl = VGroup(inj_pill, inj_txt)

        # RIGHT portion of traced slice: 3-4 varied teardrop GOLD cell bodies
        soma_grp = _make_soma_cluster([left_cx + 1.95, panel_cy - 0.15, 0], count=4, spread=0.88, scale=1.06, seed=111)
        # LEFT portion of traced slice: spray of fine wavy branching GOLD fibers with beaded boutons
        term_grp = _make_beaded_terminals([left_cx - 2.00, panel_cy - 0.25, 0],
                                          width=2.35, height=2.20, direction=1.0, seed=211, n_main=5, scale=0.95)

        left_hdr = T("traced slice", size=28, color=TEXT, weight=BOLD).move_to([left_cx, panel_cy + panel_h / 2 + 0.34, 0])
        right_hdr = T("no-tracer control", size=28, color=TEXT, weight=BOLD).move_to([right_cx, panel_cy + panel_h / 2 + 0.34, 0])
        footer = T("simulated micrograph, same settings", size=24, color=TEXT).move_to([0.35, panel_cy - panel_h / 2 - 0.36, 0])

        # Clean cut (no muddy crossfade stacking Regions A/B/C behind the micrographs)
        self.remove(tissue, tag)
        self.add(traced_panel, ctrl_panel, soma_grp, term_grp, inj_lbl, left_hdr, right_hdr, footer)

        # Guide viewer's eye during the traced slice vs. no-tracer control comparison
        self.at("compare")
        traced_hi = Rectangle(width=left_w + 0.16, height=panel_h + 0.16,
                              stroke_color=TRACER_GOLD, stroke_width=8.0, fill_opacity=0.0).move_to([left_cx, panel_cy, 0])
        traced_hi.layout_ok = True
        self.play(Create(traced_hi), left_hdr.animate.set_color(TRACER_GOLD), run_time=0.45)
        self.play(traced_hi.animate.set_stroke(opacity=0.35), rate_func=there_and_back, run_time=0.75)

        self.at("no tracer control")
        ctrl_hi = Rectangle(width=right_w + 0.16, height=panel_h + 0.16,
                            stroke_color=TRACER_GOLD, stroke_width=9.0, fill_opacity=0.0).move_to([right_cx, panel_cy, 0])
        ctrl_hi.layout_ok = True
        self.play(
            FadeOut(traced_hi), left_hdr.animate.set_color(TEXT),
            Create(ctrl_hi), right_hdr.animate.set_color(TRACER_GOLD),
            run_time=0.45,
        )
        self.play(ctrl_hi.animate.set_stroke(color=CHECK_WHITE, width=11.0, opacity=1.0), rate_func=there_and_back, run_time=0.75)

        # Unmistakable border highlight pulse around RIGHT control panel on 'The control stays dim'
        self.at("the control stays dim")
        self.play(ctrl_hi.animate.set_stroke(color=CHECK_WHITE, width=12.0, opacity=1.0), rate_func=there_and_back, run_time=0.7)
        self.play(ctrl_hi.animate.set_stroke(color=TRACER_GOLD, width=12.0, opacity=1.0), rate_func=there_and_back, run_time=0.7)
        self.play(FadeOut(ctrl_hi), right_hdr.animate.set_color(TEXT), run_time=0.35)

        # Emphasize the cell bodies and terminals as the narrator names them
        self.at("cell bodies")
        self.play(soma_grp.animate.scale(1.09), rate_func=there_and_back, run_time=0.65)

        self.at("terminals")
        self.play(term_grp.animate.scale(1.07), rate_func=there_and_back, run_time=0.65)

        # Direct phone-readable labels inside traced panel (no leader lines, no zoom insets)
        self.at("glowing bodies mark inputs")
        in_lbl = T("cell bodies = inputs", size=25, color=TRACER_GOLD, weight=BOLD).move_to([left_cx + 1.80, panel_cy - 1.50, 0])
        self.play(FadeIn(in_lbl), run_time=0.5)

        self.at("and branching tips mark outputs")
        out_lbl = T("terminals = outputs", size=25, color=TRACER_GOLD, weight=BOLD).move_to([left_cx - 1.80, panel_cy - 1.50, 0])
        self.play(FadeIn(out_lbl), run_time=0.5)
        self.finish()


# =============================================================================
# S07: College — Predict (brief schematic injection -> full-width simulated micrograph)
# =============================================================================
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tissue = build_tissue(seed=7, show_labels=True)
        tag = scope_tag("schematic", size=24, color=GREY)
        self.add(badge, tissue, tag)

        # Brief first ~3 s: schematic tissue with pipette releasing GOLD pool into Region B
        self.at("suppose you inject")
        pip = _make_pipette([0.30, -0.48, 0.0], angle=-0.68, length=1.45, color=TRACER_GOLD)
        pool = Ellipse(width=1.55, height=1.40, stroke_color=TRACER_GOLD, stroke_width=2.2,
                       fill_color=TRACER_GOLD, fill_opacity=0.42).move_to([0.0, -0.68, 0])
        pool.layout_ok = True
        self.play(FadeIn(pip, shift=DOWN * 0.35), run_time=0.45)
        self.play(FadeIn(pool, scale=0.6), run_time=0.65)
        self.wait(0.8)

        # Cut cleanly to FULL-WIDTH simulated fluorescence micrograph (86% width, 60%+ height, clear of level badge)
        micro = build_abc_micrograph(
            width_u=12.1, height_u=4.45, center=(0.0, -0.58),
            show_a_bodies=False, show_c_terminals=False,
            show_region_labels=True, show_top_label=True,
            top_label_text="simulated micrograph, after transport",
        )
        # Keep top label cleanly clear of top-left badge
        micro.top_tag.move_to([0.85, 2.02, 0])

        self.remove(tag)
        self.play(
            FadeOut(pip), FadeOut(pool), FadeOut(tissue),
            FadeIn(micro),
            run_time=0.5,
        )

        # Region A glowing GOLD teardrop cell bodies
        self.at("region a shows glowing cell bodies")
        a_bodies = _make_soma_cluster([0.0 - 12.1 / 3, -0.58 - 0.10, 0], count=4, spread=0.92, scale=1.05, seed=107)
        self.play(FadeIn(a_bodies, scale=0.92), run_time=0.65)

        # Region C delicate wavy branching GOLD beaded terminals
        self.at("while region c shows glowing terminals")
        c_terms = _make_beaded_terminals([12.1 / 3, -0.58 - 0.10, 0],
                                         width=12.1 * 0.24, height=4.45 * 0.56,
                                         direction=1.0, seed=209, n_main=5, scale=1.00)
        self.play(FadeIn(c_terms), run_time=0.65)

        # Crisp phone-readable WHITE question chip at bottom center
        self.at("which way do the axons point")
        q_bg = RoundedRectangle(corner_radius=0.14, width=6.6, height=0.68,
                                stroke_color=CHECK_WHITE, stroke_width=2.8,
                                fill_color=BG, fill_opacity=0.96).move_to([0.0, -3.22, 0])
        q_txt = T("Which way do the axons point?", size=30, color=CHECK_WHITE, weight=BOLD).move_to(q_bg)
        q_chip = VGroup(q_bg, q_txt)
        self.play(FadeIn(q_chip, shift=UP * 0.1), run_time=0.5)
        self.finish()


# =============================================================================
# S08: Silent PredictPause (4.5 s holding EXACT micrograph from s07)
# =============================================================================
class S08Pause(PredictPause):
    QUESTION = "Which way do the axons point?"
    SECONDS = 4.5
    CARD = {"y": -3.22, "size": 30}
    RING_AT = (5.55, -3.19, 0)

    def backdrop(self):
        micro = build_abc_micrograph(
            width_u=12.1, height_u=4.45, center=(0.0, -0.58),
            show_a_bodies=True, show_c_terminals=True,
            show_region_labels=True, show_top_label=True,
            top_label_text="simulated micrograph, after transport",
            soma_scale=1.05, term_scale=1.00,
        )
        micro.top_tag.move_to([0.85, 2.02, 0])
        return micro

    def construct(self):
        badge = level_badge(2)
        micro = self.backdrop()
        q_bg = RoundedRectangle(corner_radius=0.14, width=6.6, height=0.68,
                                stroke_color=CHECK_WHITE, stroke_width=2.8,
                                fill_color=BG, fill_opacity=0.96).move_to([0.0, -3.22, 0])
        q_txt = T(self.QUESTION, size=30, color=CHECK_WHITE, weight=BOLD).move_to(q_bg)
        q_chip = VGroup(q_bg, q_txt)
        ring, run = countdown(self.SECONDS, center=self.RING_AT, radius=0.25, color=TRACER_GOLD)
        self.add(badge, micro, q_chip, ring)
        self.play(run)
        self.finish()


# =============================================================================
# S09: College — Answer (EXACT micrograph + separate GREEN projection arrows + AMBER/CYAN transport)
# =============================================================================
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        micro = build_abc_micrograph(
            width_u=12.1, height_u=4.45, center=(0.0, -0.58),
            show_a_bodies=True, show_c_terminals=True,
            show_region_labels=True, show_top_label=True,
            top_label_text="simulated micrograph, after transport",
            soma_scale=1.05, term_scale=1.00,
        )
        micro.top_tag.move_to([0.85, 2.02, 0])

        q_bg = RoundedRectangle(corner_radius=0.14, width=6.6, height=0.68,
                                stroke_color=CHECK_WHITE, stroke_width=2.8,
                                fill_color=BG, fill_opacity=0.96).move_to([0.0, -3.22, 0])
        q_txt = T("Which way do the axons point?", size=30, color=CHECK_WHITE, weight=BOLD).move_to(q_bg)
        q_chip = VGroup(q_bg, q_txt)
        self.add(badge, micro, q_chip)

        # Two SEPARATE solid GREEN projection arrows over the LOWER part of the micrograph panel
        # with a clear visible gap between their tips inside Region B
        proj_y = -2.26
        proj_ab = Arrow([-4.15, proj_y, 0], [-0.55, proj_y, 0], buff=0, color=PROJ_GREEN,
                        stroke_width=7.0, max_tip_length_to_length_ratio=0.12)
        proj_bc = Arrow([0.55, proj_y, 0], [4.15, proj_y, 0], buff=0, color=PROJ_GREEN,
                        stroke_width=7.0, max_tip_length_to_length_ratio=0.12)
        proj_lbl = T("separate inferred pathways", size=26, color=PROJ_GREEN, weight=BOLD).move_to([0.0, -3.20, 0])

        self.at("axons run from a into b")
        self.play(FadeOut(q_chip), GrowArrow(proj_ab), run_time=0.8)

        self.at("and from b into c")
        self.play(GrowArrow(proj_bc), FadeIn(proj_lbl), run_time=0.8)

        # Dashed AMBER backward transport arrow cleanly BELOW 'Region A/B/C' labels (B -> A)
        self.at("rode backward from b")
        arrow_y = 0.62
        back_line = DashedLine([-0.75, arrow_y, 0], [-3.40, arrow_y, 0], color=RETRO, stroke_width=4.8, dash_length=0.18)
        back_tip = Triangle(color=RETRO, fill_color=RETRO, fill_opacity=1.0).scale(0.16).rotate(PI / 2).move_to([-3.48, arrow_y, 0])
        back_lbl = T("backward transport", size=24, color=RETRO, weight=BOLD).move_to([-2.08, arrow_y + 0.34, 0])
        back_line.layout_ok = True
        back_tip.layout_ok = True
        self.play(Create(back_line), FadeIn(back_tip), FadeIn(back_lbl), run_time=0.85)

        # Dashed CYAN forward transport arrow cleanly BELOW 'Region A/B/C' labels (B -> C)
        self.at("rode forward from b")
        fwd_line = DashedLine([0.75, arrow_y, 0], [3.40, arrow_y, 0], color=ANTERO, stroke_width=4.8, dash_length=0.18)
        fwd_tip = Triangle(color=ANTERO, fill_color=ANTERO, fill_opacity=1.0).scale(0.16).rotate(-PI / 2).move_to([3.48, arrow_y, 0])
        fwd_lbl = T("forward transport", size=24, color=ANTERO, weight=BOLD).move_to([2.08, arrow_y + 0.34, 0])
        fwd_line.layout_ok = True
        fwd_tip.layout_ok = True
        self.play(Create(fwd_line), FadeIn(fwd_tip), FadeIn(fwd_lbl), run_time=0.85)
        self.finish()


# =============================================================================
# S10: Graduate — Controls (badge hops 2 -> 3; 2 sequential side-by-side micrograph comparisons; NO GREEN)
# =============================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        # Show Control 1 panel outline right away so frame is never empty during/after hop
        panel_w, panel_h = 5.85, 3.80
        lx, rx, py = -3.15, 3.15, -0.58

        c1_left_panel = build_micrograph_panel(
            panel_w, panel_h, center=(lx, py), seed=81,
            boluses=[{"cx": 0.36, "cy": 0.50, "sx": 0.11, "sy": 0.22, "intensity": 1.05}],
            px_w=360,
        )
        # Dashed white Region B boundary inside LEFT panel
        b_rect_l = DashedVMobject(
            RoundedRectangle(corner_radius=0.18, width=2.35, height=2.55,
                             stroke_color=CHECK_WHITE, stroke_width=2.6, fill_opacity=0.0),
            num_dashes=26,
        ).move_to([lx - 0.85, py, 0])
        b_rect_l.layout_ok = True
        nb_dark_l = _make_soma_cluster([lx + 1.45, py, 0], count=3, spread=0.68, scale=0.92,
                                       seed=301, color=UNLABELED, dim=True)
        b_lbl_l = T("Region B", size=24, color=CHECK_WHITE, weight=BOLD).move_to([lx - 0.85, py + 1.54, 0])
        c1_pass_grp = VGroup(
            _make_checkmark([lx - 1.55, py - panel_h / 2 - 0.42, 0], size=0.46, color=CHECK_WHITE),
            T("confined: pass", size=28, color=CHECK_WHITE, weight=BOLD).move_to([lx + 0.15, py - panel_h / 2 - 0.42, 0]),
        )

        c1_right_panel = build_micrograph_panel(
            panel_w, panel_h, center=(rx, py), seed=82,
            boluses=[
                {"cx": 0.36, "cy": 0.50, "sx": 0.13, "sy": 0.26, "intensity": 1.08},
                {"cx": 0.62, "cy": 0.48, "sx": 0.17, "sy": 0.30, "intensity": 0.88},
            ],
            border_color=WARN_RED, border_width=4.8, px_w=360,
        )
        b_rect_r = DashedVMobject(
            RoundedRectangle(corner_radius=0.18, width=2.35, height=2.55,
                             stroke_color=CHECK_WHITE, stroke_width=2.6, fill_opacity=0.0),
            num_dashes=26,
        ).move_to([rx - 0.85, py, 0])
        b_rect_r.layout_ok = True
        nb_lit_r = _make_soma_cluster([rx + 1.45, py, 0], count=3, spread=0.68, scale=0.96,
                                      seed=301, color=TRACER_GOLD, dim=False)
        b_lbl_r = T("Region B", size=24, color=CHECK_WHITE, weight=BOLD).move_to([rx - 0.85, py + 1.54, 0])
        c1_fail_lbl = T("spill: false labels", size=28, color=WARN_RED, weight=BOLD).move_to([rx, py - panel_h / 2 - 0.42, 0])

        c1_chip_bg = RoundedRectangle(corner_radius=0.12, width=5.35, height=0.66,
                                      stroke_color=CHECK_WHITE, stroke_width=2.4,
                                      fill_color=BG, fill_opacity=0.96).move_to([0.35, 2.38, 0])
        c1_chip_txt = T("Control 1: injection site", size=28, color=CHECK_WHITE, weight=BOLD).move_to(c1_chip_bg)
        c1_chip = VGroup(c1_chip_bg, c1_chip_txt)

        # Show Control 1 left panel outline immediately so the opening frame is never empty
        self.add(c1_left_panel, b_rect_l, b_lbl_l, nb_dark_l, c1_chip)

        self.at("what could fool a map")
        animate_badge_hop(self, badge, 3, run_time=0.6)

        self.at("first tracer must stay inside b")
        self.play(FadeIn(c1_pass_grp), run_time=0.55)

        self.at("if it spills past")
        self.play(
            FadeIn(c1_right_panel), FadeIn(b_rect_r), FadeIn(b_lbl_r), FadeIn(nb_lit_r),
            FadeIn(c1_fail_lbl),
            run_time=0.75,
        )

        # Control 2: no-tracer control
        c2_chip_bg = RoundedRectangle(corner_radius=0.12, width=6.15, height=0.66,
                                      stroke_color=CHECK_WHITE, stroke_width=2.4,
                                      fill_color=BG, fill_opacity=0.96).move_to([0.35, 2.38, 0])
        c2_chip_txt = T("Control 2: no-tracer control", size=28, color=CHECK_WHITE, weight=BOLD).move_to(c2_chip_bg)
        c2_chip = VGroup(c2_chip_bg, c2_chip_txt)

        c2_left_panel = build_micrograph_panel(
            panel_w, panel_h, center=(lx, py), seed=91, boluses=None, bg_haze=False, px_w=360,
        )
        c2_pass_grp = VGroup(
            _make_checkmark([lx - 1.15, py - panel_h / 2 - 0.42, 0], size=0.46, color=CHECK_WHITE),
            T("dim: pass", size=28, color=CHECK_WHITE, weight=BOLD).move_to([lx + 0.15, py - panel_h / 2 - 0.42, 0]),
        )

        c2_right_panel = build_micrograph_panel(
            panel_w, panel_h, center=(rx, py), seed=92, boluses=None, bg_haze=True,
            border_color=WARN_RED, border_width=4.8, px_w=360,
        )
        c2_fail_lbl = T("background glow: fail", size=28, color=WARN_RED, weight=BOLD).move_to([rx, py - panel_h / 2 - 0.42, 0])

        self.at("second a no tracer control")
        self.play(
            FadeOut(c1_chip), FadeOut(c1_left_panel), FadeOut(b_rect_l), FadeOut(b_lbl_l), FadeOut(nb_dark_l),
            FadeOut(c1_pass_grp), FadeOut(c1_right_panel), FadeOut(b_rect_r), FadeOut(b_lbl_r),
            FadeOut(nb_lit_r), FadeOut(c1_fail_lbl),
            FadeIn(c2_chip), FadeIn(c2_left_panel), FadeIn(c2_pass_grp),
            run_time=0.65,
        )

        self.at("any bright glow there is background")
        self.play(
            FadeIn(c2_right_panel), FadeIn(c2_fail_lbl),
            run_time=0.75,
        )
        self.finish()


# =============================================================================
# S13: Close — Full HopLadder + compact exact simulated micrograph from s09
# =============================================================================
class S13Close(SpokenScene):
    def construct(self):
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.85, y_bottom=-2.85, spacing=1.38,
                        text_w=5.15, hex_h=0.58, level_size=22, title_size=22)

        # Compact exact simulated fluorescence micrograph result from s09_col_answer
        micro = build_abc_micrograph(
            width_u=5.85, height_u=3.10, center=(3.35, -0.25),
            show_a_bodies=True, show_c_terminals=True,
            show_region_labels=False, show_top_label=False,
            px_w=420, seed=77, soma_scale=0.62, term_scale=0.62,
        )
        # Fresh unscaled Region labels above compact micrograph
        reg_lbls = VGroup(
            T("A", size=24, color=TEXT, weight=BOLD).move_to([3.35 - 5.85 / 3, 1.56, 0]),
            T("B", size=24, color=TEXT, weight=BOLD).move_to([3.35, 1.56, 0]),
            T("C", size=24, color=TEXT, weight=BOLD).move_to([3.35 + 5.85 / 3, 1.56, 0]),
        )
        # Two separate solid GREEN projection arrows with visible gap inside Region B
        arrow_y = -2.28
        proj_ab = Arrow([1.05, arrow_y, 0], [3.00, arrow_y, 0], buff=0, color=PROJ_GREEN,
                        stroke_width=6.0, max_tip_length_to_length_ratio=0.18)
        proj_bc = Arrow([3.70, arrow_y, 0], [5.65, arrow_y, 0], buff=0, color=PROJ_GREEN,
                        stroke_width=6.0, max_tip_length_to_length_ratio=0.18)
        tag = scope_tag("simulated micrograph", size=22, color=GREY)
        self.add(lad, micro, reg_lbls, proj_ab, proj_bc, tag)

        def add_rung_title(i, line1, line2):
            t = T(f"{line1}\n{line2}", size=22, color=TEXT, weight=BOLD, line_spacing=0.88)
            y = lad.rung_y(i) + 0.14
            t.move_to([lad.text_x, y, 0], aligned_edge=DL)
            lad.texts[i] = VGroup(t)
            lad.levels[i].move_to([lad.text_x, t.get_top()[1] + 0.08, 0], aligned_edge=DL)
            return t

        self.at("track")
        self.play(FadeIn(add_rung_title(0, "Tagged cargo shows", "where fibers go")), run_time=0.4)

        self.at("maps")
        self.play(FadeIn(add_rung_title(1, "Forward and backward", "tracers map paths")), run_time=0.4)

        self.at("nerve")
        self.play(FadeIn(add_rung_title(2, "Label shapes reveal", "projection direction")), run_time=0.4)

        self.at("go")
        self.play(FadeIn(add_rung_title(3, "Check spread and", "background controls")), run_time=0.4)
        self.finish()


# =============================================================================
# S14: End Card (exact line from script.json, no construct override)
# =============================================================================
class S14End(EndCard):
    LINE = "Tract tracing maps where nerve fibers go, and other tests reveal what they do."
