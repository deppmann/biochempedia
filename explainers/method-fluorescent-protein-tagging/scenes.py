"""Fluorescent Protein Tagging, From Glow to Controls (STEMhop ladder film).

COLOUR MAP (one colour per concept across the whole film):
    TARGET_TEAL     = "#3FB8C0"   chosen kind of protein (capsule / protein gene)
    OTHER_GREY      = "#8B93A1"   other proteins / DNA backbone
    GFP_GREEN       = "#83C167"   GFP tag itself (barrel outline, GFP gene segment, loose strand)
    HALO_GREEN      = "#5CE67A"   green fluorescence light being given off (soft halo & emitted arrow)
    LAMP_BLUE       = "#58C4DD"   stationary blue excitation lamp & absorbed blue wave arrow
    LEVEL_GOLD      = "#D4A843"   ladder current rung, level badge name, address signal segment
    MISMATCH_RED    = "#FC6255"   mismatch dashed border & interference chip (s10)

ONE WORLD CARRIED:
    A dark-background schematic living cell (large rounded outline with drifting protein capsules)
    transitions at College into realistic continuous-intensity simulated fluorescence micrographs
    (#020604 detector background, organic irregular adherent cells, dark oval nuclei, smooth GFP
    green emission colormap). The mini hop-ladder level badge sits at top left
    (x -6.3..-3.6, y 1.7..3.5) on spoken scenes; top right stays empty for the encode-time Hex mark.

WHAT CHANGES IN EACH SPOKEN SCENE (and what computes it):
    s00_g7_hook       Method title + question on frame 1; seeded mixed proteins drift inside schematic cell; 6 same-shape capsules pulse TEAL.
    s02_g7_lantern    GREEN barrels clip onto TEAL capsules; stationary BLUE lamp turns on; soft GREEN halos ignite only on tagged TEAL capsules as they glide across the cell.
    s03_hs_fusion     Hex hops to High school; GFP gene joins DNA flush; mRNA copy peels off; ribosome pulls out linked TEAL+GREEN chain.
    s04_hs_glow       Loose GREEN strand folds into compact barrel (no extra enzyme); BLUE lamp triggers blue/green wave arrows & halos on all 5 tagged TEAL proteins.
    s06_col_readout   Hex hops to College; side-by-side diffuse vs edge-enriched simulated micrographs; zooms edge-enriched with sampling windows; doubles intensity (20->40, 10->20) while ratio stays 2.
    s07_col_predict   Side-by-side simulated micrographs: Cell A (60/60 uniform) and Cell B (40/10 edge-enriched) with sampling windows; question card enters.
    s09_col_answer    Cell B rim pulses, Cell A edge: 60 pulses; 60÷60=1 (edge = inside) and 40÷10=4 (edge 4× inside) appear beneath each micrograph.
    s10_grad_controls Hex hops to Graduate; two separate protein constructs (end 1 hidden vs end 2 exposed) sit above diffuse vs edge-enriched simulated micrographs; mismatch chip.
    s11_grad_limits   Untagged control micrograph with constant faint autofluorescence vs washed-out tagged cell; '− background' chip slides across and sharpens contrast.
    s13_close         Corner badge expands to full HopLadder (here=Graduate); 4 rung titles fill in sequence beside the rim-tagged schematic cell.
"""
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Palette
TARGET_TEAL = "#3FB8C0"
OTHER_GREY = "#8B93A1"
GFP_GREEN = "#83C167"
HALO_GREEN = "#5CE67A"
LAMP_BLUE = "#58C4DD"
LEVEL_GOLD = "#D4A843"
MARKER_MAGENTA = "#E066FF"
MISMATCH_RED = "#FC6255"
OXYGEN_WHITE = "#E8EAF0"
FRET_CYAN = "#4CE0F5"
FRET_YELLOW = "#F5D547"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Light up one kind of protein",
    "Fuse genes so cells build GFP",
    "Ratios compare edge and inside",
    "Controls check what glow means",
]
TITLE_TEXT = "Fluorescent Protein Tagging, From Glow to Controls"
END_LINE = "Fluorescent protein tagging lets scientists watch one kind of protein inside living cells."


# ------------------------------------------------------------------ Level badge (top-left)
def level_badge(level_index):
    """Mini hop ladder inside x -6.3..-3.6, y 1.7..3.5 with level name in GOLD, bold, size 32."""
    x_lad = -6.02
    half = 0.16
    y_bot = 1.98
    spacing = 0.36
    top = y_bot + 3 * spacing
    rails = VGroup(*[
        Line([x_lad + s * half, y_bot - 0.12, 0], [x_lad + s * half, top + 0.30, 0],
             color=TEXT, stroke_width=3.0)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x_lad - half, y_bot + i * spacing, 0], [x_lad + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=3.8)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True
    gold = Line([x_lad - half * 0.85, y_bot + level_index * spacing, 0],
                [x_lad + half * 0.85, y_bot + level_index * spacing, 0],
                color=LEVEL_GOLD, stroke_width=4.2)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hx = hex_mascot(0.32)
    hx.move_to([x_lad, y_bot + level_index * spacing + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    name = T(LEVEL_NAMES[level_index], size=32, color=LEVEL_GOLD, weight=BOLD)
    name.move_to([x_lad + half + 0.22, y_bot + 1.5 * spacing, 0], aligned_edge=LEFT)
    name.layout_ok = True

    g = VGroup(rails, rungs, gold, hx, name)
    g.x_lad = x_lad
    g.half = half
    g.y_bot = y_bot
    g.spacing = spacing
    g.gold = gold
    g.hex = hx
    g.label = name
    g.level_index = level_index
    return g


def badge_hop(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung, gold moving up, label swapping, and one gentle pop."""
    target_y = badge.y_bot + new_level * badge.spacing
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_level], size=32, color=LEVEL_GOLD, weight=BOLD)
    new_label.move_to([badge.x_lad + badge.half + 0.22, badge.y_bot + 1.5 * badge.spacing, 0], aligned_edge=LEFT)
    new_label.layout_ok = True
    stand_pos = np.array([badge.x_lad, target_y + badge.hex.height / 2 + 0.03, 0])
    # Detach old label before swapping so later badge.scale() never brings it back.
    badge.remove(old_label)
    scene.add(old_label)
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(stand_pos),
        badge.gold.animate.move_to([badge.x_lad, target_y, 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = new_level
    scene.play(
        badge.animate.scale(1.16),
        rate_func=there_and_back,
        run_time=0.22,
    )


# ------------------------------------------------------------------ Shared shapes
def cell_outline(center=ORIGIN, width=8.6, height=5.3, stroke_color=OTHER_GREY, stroke_width=4.6,
                 fill_color="#182230", fill_opacity=0.88, corner_radius=2.2):
    c = RoundedRectangle(
        corner_radius=corner_radius, width=width, height=height,
        stroke_color=stroke_color, stroke_width=stroke_width,
        fill_color=fill_color, fill_opacity=fill_opacity,
    ).move_to(center)
    return c


def capsule(color=OTHER_GREY, length=0.46, thickness=0.22, kind=0, opacity=0.65, stroke_width=2.0):
    """Several distinct simple protein shapes (no molecular structures)."""
    if kind == 0:
        m = RoundedRectangle(corner_radius=thickness / 2, width=length, height=thickness,
                             stroke_color=color, stroke_width=stroke_width,
                             fill_color=color, fill_opacity=opacity)
    elif kind == 1:
        m = Ellipse(width=length * 0.92, height=thickness * 1.15,
                    stroke_color=color, stroke_width=stroke_width,
                    fill_color=color, fill_opacity=opacity)
    elif kind == 2:
        pts = [LEFT * length * 0.52, UP * thickness * 0.65, RIGHT * length * 0.52, DOWN * thickness * 0.65]
        m = Polygon(*pts, stroke_color=color, stroke_width=stroke_width,
                    fill_color=color, fill_opacity=opacity)
    else:
        m = RoundedRectangle(corner_radius=thickness * 0.28, width=length * 1.1, height=thickness * 0.85,
                             stroke_color=color, stroke_width=stroke_width,
                             fill_color=color, fill_opacity=opacity)
    return m


def gfp_barrel(height=0.24, width=0.18, core_color=OTHER_GREY, core_opacity=0.55):
    """Simple GREEN-outlined barrel icon with an inner core dot."""
    body = RoundedRectangle(corner_radius=0.05, width=width, height=height,
                            stroke_color=GFP_GREEN, stroke_width=2.8,
                            fill_color=BG, fill_opacity=0.95)
    core = Dot(radius=min(width, height) * 0.24, color=core_color).set_opacity(core_opacity).move_to(body)
    g = VGroup(body, core)
    g.body = body
    g.core = core
    return g


def green_halo(radius=0.34, opacity=0.55):
    """Soft layered green fluorescence glow."""
    outer = Circle(radius=radius, stroke_width=0, fill_color=HALO_GREEN, fill_opacity=opacity * 0.35)
    mid = Circle(radius=radius * 0.66, stroke_width=0, fill_color=HALO_GREEN, fill_opacity=opacity * 0.60)
    inner = Circle(radius=radius * 0.38, stroke_width=0, fill_color="#C9FFD5", fill_opacity=opacity * 0.72)
    g = VGroup(outer, mid, inner)
    g.layout_ok = True
    return g


def tagged_protein(scale=1.0, lit=False, halo_opacity=0.6, core_mature=True):
    """TEAL capsule + attached GREEN-outlined GFP barrel + optional soft GREEN halo."""
    cap = capsule(TARGET_TEAL, length=0.48 * scale, thickness=0.22 * scale, kind=0, opacity=0.92, stroke_width=2.2)
    bar = gfp_barrel(height=0.24 * scale, width=0.19 * scale,
                     core_color=HALO_GREEN if core_mature else OTHER_GREY,
                     core_opacity=0.95 if core_mature else 0.45)
    bar.next_to(cap, RIGHT, buff=0.02 * scale)
    halo = green_halo(radius=0.36 * scale, opacity=halo_opacity if lit else 0.0).move_to(bar)
    g = VGroup(halo, cap, bar)
    g.halo = halo
    g.cap = cap
    g.bar = bar
    return g


def blue_lamp(on=True, scale=1.0):
    """Small stationary BLUE lamp icon (no sweep)."""
    base = RoundedRectangle(corner_radius=0.06, width=0.36 * scale, height=0.18 * scale,
                            stroke_color=TEXT, stroke_width=2.0, fill_color="#222a38", fill_opacity=1.0)
    bulb = Arc(radius=0.14 * scale, start_angle=PI, angle=PI,
               stroke_color=LAMP_BLUE, stroke_width=2.5,
               fill_color=LAMP_BLUE if on else "#1a2230", fill_opacity=0.95 if on else 0.4)
    bulb.next_to(base, DOWN, buff=-0.02 * scale)
    rays = VGroup()
    if on:
        for ang in (-0.45, 0.0, 0.45):
            start = bulb.get_bottom() + RIGHT * (0.14 * scale * np.sin(ang))
            end = start + np.array([0.28 * scale * np.sin(ang), -0.34 * scale * np.cos(ang), 0])
            rays.add(Line(start, end, color=LAMP_BLUE, stroke_width=2.6))
    glow = Circle(radius=0.26 * scale, stroke_width=0, fill_color=LAMP_BLUE, fill_opacity=0.26 if on else 0.0).move_to(bulb)
    g = VGroup(glow, rays, bulb, base)
    g.bulb = bulb
    g.rays = rays
    g.glow = glow
    g.layout_ok = True
    return g


def attach_drift(mob, vel, bounds, phase=0.0):
    """Bounded continuous drift updater inside an elliptical cell region (bounds = (cx, cy, rx, ry))."""
    cx, cy, rx, ry = bounds
    vx, vy = vel

    def upd(m, dt):
        nonlocal vx, vy
        p = m.get_center()
        nx = p[0] + vx * dt
        ny = p[1] + vy * dt
        # Soft bounce inside ellipse
        ex = (nx - cx) / max(rx, 0.1)
        ey = (ny - cy) / max(ry, 0.1)
        r2 = ex * ex + ey * ey
        if r2 > 0.92:
            scale = 0.92 / max(r2, 1e-6)
            nx = cx + (nx - cx) * np.sqrt(scale)
            ny = cy + (ny - cy) * np.sqrt(scale)
            dot = vx * ex + vy * ey
            if dot > 0:
                vx -= 2 * dot * ex / max(r2, 1e-6)
                vy -= 2 * dot * ey / max(r2, 1e-6)
        m.move_to([nx, ny, 0])

    mob.add_updater(upd)
    return mob


def wave_arrow(start, end, color=LAMP_BLUE, amp=0.08, cycles=2.5, stroke_width=3.5):
    """Simple sinusoidal wave line with an arrowhead."""
    s = np.array(start, dtype=float)
    e = np.array(end, dtype=float)
    d = e - s
    length = np.linalg.norm(d)
    u = d / max(length, 1e-6)
    n = np.array([-u[1], u[0], 0.0])
    ts = np.linspace(0, 0.86, 48)
    pts = [s + u * (t * length) + n * (amp * np.sin(t * cycles * TAU)) for t in ts]
    wave = VMobject(stroke_color=color, stroke_width=stroke_width)
    wave.set_points_as_corners(pts)
    tip = Arrow(s + u * (0.80 * length), e, buff=0, color=color, stroke_width=stroke_width,
                max_tip_length_to_length_ratio=0.75)
    g = VGroup(wave, tip)
    g.layout_ok = True
    return g


def make_sampling_window(center, size_w=1.05, label_text="edge", label_dir=UP):
    box = Square(side_length=size_w, stroke_color=TEXT, stroke_width=2.6, fill_opacity=0.06, fill_color=TEXT).move_to(center)
    box.layout_ok = True
    lab = T(label_text, size=24, color=TEXT, weight=BOLD).next_to(box, label_dir, buff=0.10)
    g = VGroup(box, lab)
    g.box = box
    g.lab = lab
    return g


def seeded_cell_proteins(rng, center, rx, ry, n_grey=22, n_teal=6, speed=0.42, teal_kind=0,
                         teal_lit=False, teal_tagged=False):
    cx, cy = center[0], center[1]
    greys = VGroup()
    teals = VGroup()
    for i in range(n_grey):
        ang = rng.uniform(0, TAU)
        rad = np.sqrt(rng.uniform(0.05, 0.82))
        px = cx + rx * rad * np.cos(ang)
        py = cy + ry * rad * np.sin(ang)
        kind = int(rng.integers(1, 4))
        c = capsule(OTHER_GREY, length=0.44, thickness=0.20, kind=kind, opacity=0.42, stroke_width=1.8)
        c.rotate(rng.uniform(0, PI))
        c.move_to([px, py, 0])
        fang = rng.uniform(0, TAU)
        attach_drift(c, (speed * np.cos(fang), speed * np.sin(fang)), (cx, cy, rx * 0.90, ry * 0.88))
        greys.add(c)
    for i in range(n_teal):
        ang = rng.uniform(0, TAU)
        rad = np.sqrt(rng.uniform(0.08, 0.72))
        px = cx + rx * rad * np.cos(ang)
        py = cy + ry * rad * np.sin(ang)
        if teal_tagged:
            tp = tagged_protein(scale=1.0, lit=teal_lit)
            tp.move_to([px, py, 0])
            fang = rng.uniform(0, TAU)
            attach_drift(tp, (speed * 0.9 * np.cos(fang), speed * 0.9 * np.sin(fang)), (cx, cy, rx * 0.84, ry * 0.82))
            teals.add(tp)
        else:
            c = capsule(OTHER_GREY, length=0.48, thickness=0.22, kind=teal_kind, opacity=0.52, stroke_width=2.0)
            c.move_to([px, py, 0])
            fang = rng.uniform(0, TAU)
            attach_drift(c, (speed * 0.9 * np.cos(fang), speed * 0.9 * np.sin(fang)), (cx, cy, rx * 0.86, ry * 0.84))
            teals.add(c)
    return greys, teals


# ------------------------------------------------------------------ Realistic fluorescence micrographs
def _gaussian_blur_2d(arr, sigma=1.6):
    """Gaussian blur using scipy.ndimage."""
    if sigma <= 0:
        return arr.copy()
    from scipy.ndimage import gaussian_filter
    return gaussian_filter(arr.astype(np.float32), sigma=sigma, mode="nearest")


def _gfp_colormap(val):
    """Map normalized intensity [0, 1] -> RGB uint8 via #020604 -> #0a4d22 -> #00e860."""
    v = np.clip(val, 0.0, 1.0)[..., None]
    c0 = np.array([2.0, 6.0, 4.0], dtype=np.float32)
    c1 = np.array([10.0, 77.0, 34.0], dtype=np.float32)
    c2 = np.array([0.0, 232.0, 96.0], dtype=np.float32)
    mid = 0.30
    low_t = np.clip(v / mid, 0.0, 1.0)
    high_t = np.clip((v - mid) / (1.0 - mid), 0.0, 1.0)
    rgb = np.where(v <= mid, c0 + (c1 - c0) * low_t, c1 + (c2 - c1) * high_t)
    return np.clip(rgb, 0, 255).astype(np.uint8)


def render_micrograph_rgba(
    W=320,
    H=240,
    edge_level=0.50,
    inside_level=0.25,
    bg_offset=0.0,
    seed=101,
    shape_phase=0.0,
    rim_sigma=0.075,
    psf_sigma=2.0,
    noise_sigma=0.014,
):
    """Render a continuous-intensity simulated darkfield GFP fluorescence micrograph.

    Returns (rgba, info) where info gives normalized (dx, dy) fractions for placing
    'edge' and 'inside' sampling windows clear of the dark oval nucleus.
    """
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    xn = (xx - W * 0.5) / (W * 0.5)
    yn = (yy - H * 0.5) / (H * 0.5)

    # Organic irregular adherent living cell silhouette
    ang = np.arctan2(yn, xn)
    r_mod = (
        1.0
        + 0.11 * np.cos(2.0 * ang + 0.35 + shape_phase)
        + 0.07 * np.sin(3.0 * ang - 0.55 + shape_phase * 0.7)
        + 0.04 * np.cos(5.0 * ang + 1.10 - shape_phase * 0.4)
    )
    ex = xn / 0.72
    ey = yn / 0.68
    d_norm = np.sqrt(ex * ex + ey * ey) / r_mod

    cell_mask = (d_norm <= 1.0).astype(np.float32)
    rim_dist = np.abs(d_norm - 0.90)
    rim_profile = np.exp(-0.5 * (rim_dist / rim_sigma) ** 2) * (d_norm <= 1.04).astype(np.float32)

    # Dark oval unlit nucleus slightly left-of-center (protein excluded)
    nuc_cx, nuc_cy = -0.17, -0.04
    ca, sa = np.cos(0.22), np.sin(0.22)
    nxp = (xn - nuc_cx) * ca + (yn - nuc_cy) * sa
    nyp = -(xn - nuc_cx) * sa + (yn - nuc_cy) * ca
    nuc_d = np.sqrt((nxp / 0.25) ** 2 + (nyp / 0.19) ** 2)
    nuc_exclude = np.clip((nuc_d - 0.85) / 0.28, 0.0, 1.0)

    # Subtle intracellular mottling
    mottle_raw = rng.normal(0.0, 1.0, (H, W)).astype(np.float32)
    mottle = _gaussian_blur_2d(mottle_raw, sigma=7.0)
    mottle = mottle / (np.std(mottle) + 1e-6)
    mottle_factor = np.clip(1.0 + 0.09 * mottle, 0.78, 1.22)

    cyto_field = inside_level * cell_mask * nuc_exclude * mottle_factor
    if edge_level > inside_level:
        rim_boost = (edge_level - inside_level) * rim_profile * (0.92 + 0.08 * mottle_factor)
        signal = np.maximum(cyto_field, cyto_field + rim_boost * nuc_exclude)
    else:
        signal = cyto_field

    if bg_offset > 0:
        signal = signal + bg_offset * cell_mask * np.clip(nuc_exclude * 0.85 + 0.15, 0.0, 1.0)

    blurred = _gaussian_blur_2d(signal, sigma=psf_sigma)
    noise = rng.normal(0.0, noise_sigma, (H, W)).astype(np.float32)
    img_val = np.clip(blurred + noise, 0.0, 1.0)

    rgb = _gfp_colormap(img_val)
    alpha = np.full((H, W, 1), 255, dtype=np.uint8)
    rgba = np.concatenate([rgb, alpha], axis=2)

    r0 = (
        1.0
        + 0.11 * np.cos(0.35 + shape_phase)
        + 0.07 * np.sin(-0.55 + shape_phase * 0.7)
        + 0.04 * np.cos(1.10 - shape_phase * 0.4)
    )
    edge_dx = 0.5 * 0.72 * r0 * 0.94
    edge_dy = 0.0
    in_dx = 0.14
    in_dy = 0.06
    return rgba, dict(edge=(edge_dx, edge_dy), inside=(in_dx, in_dy))



def _cell_dnorm(xn, yn, shape_phase):
    ang = np.arctan2(yn, xn)
    r_mod = (1.0 + 0.11 * np.cos(2.0 * ang + 0.35 + shape_phase)
             + 0.07 * np.sin(3.0 * ang - 0.55 + shape_phase * 0.7)
             + 0.04 * np.cos(5.0 * ang + 1.10 - shape_phase * 0.4))
    return np.sqrt((xn / 0.72) ** 2 + (yn / 0.68) ** 2) / r_mod


def edge_window_pos(panel, size_w):
    """Centre of a square window on the rim, every pixel of it inside the cell outline."""
    cx, cy = panel.center_xy
    w, h = panel.pw, panel.ph
    half = size_w / 2.0
    for fx in np.arange(0.50, 0.0, -0.002):
        x = fx * w
        ok = True
        for sx in (-1, 1):
            for sy in (-1, 1):
                xn = (x + sx * half) / (w / 2.0)
                yn = (sy * half) / (h / 2.0)
                if _cell_dnorm(xn, yn, panel.phase) > 0.96:
                    ok = False
        if ok:
            return np.array([cx + x, cy, 0.0])
    return panel.edge_pos


def win_size(panel):
    return 0.09 * panel.pw


def micrograph_panel(
    center=ORIGIN,
    width=4.65,
    height=3.48,
    edge_level=0.50,
    inside_level=0.25,
    bg_offset=0.0,
    seed=101,
    shape_phase=0.0,
    border_color="#2a3642",
    border_width=2.6,
    dashed=False,
):
    """Framed simulated fluorescence micrograph ImageMobject + window helper anchors."""
    img_w = 320
    img_h = max(120, int(round(img_w * height / width)))
    rgba, info = render_micrograph_rgba(
        W=img_w,
        H=img_h,
        edge_level=edge_level,
        inside_level=inside_level,
        bg_offset=bg_offset,
        seed=seed,
        shape_phase=shape_phase,
    )
    im = ImageMobject(rgba)
    im.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
    im.width = width
    im.height = height
    im.move_to(center)
    im.layout_ok = True

    rect = RoundedRectangle(
        corner_radius=0.08, width=width + 0.04, height=height + 0.04,
        stroke_color=border_color, stroke_width=border_width, fill_opacity=0.0,
    ).move_to(center)
    frame = DashedVMobject(rect, num_dashes=34) if dashed else rect
    frame.layout_ok = True

    g = Group(im, frame)
    g.im = im
    g.frame = frame
    g.edge_pos = np.array([center[0] + info["edge"][0] * width, center[1] - info["edge"][1] * height, 0.0])
    g.inside_pos = np.array([center[0] + info["inside"][0] * width, center[1] - info["inside"][1] * height, 0.0])
    g.info = info
    g.center_xy = (center[0], center[1])
    g.pw, g.ph, g.phase = width, height, shape_phase
    return g


# ================================================================== S00 HOOK
class S00G7Hook(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(7)
        badge = level_badge(0)
        method_title = T("Fluorescent protein tagging", size=36, color=TEXT, weight=BOLD).move_to([0.45, 3.22, 0])
        prompt = T("Watch just one kind?", size=28, color=LEVEL_GOLD, weight=BOLD).move_to([0.45, 2.66, 0])
        stag = T("schematic", size=22, color=GREY).move_to([-5.65, -3.28, 0])

        cell_c = np.array([0.45, -0.52, 0.0])
        cell = cell_outline(center=cell_c, width=9.4, height=5.25, corner_radius=2.3)
        greys, teals = seeded_cell_proteins(
            rng, center=cell_c, rx=4.05, ry=2.15,
            n_grey=32, n_teal=6, speed=0.46, teal_kind=0,
        )
        self.add(method_title, prompt, stag, cell, greys, teals)
        self.play(FadeIn(badge), run_time=0.55)

        self.at("thousands of invisible proteins")
        for c in greys:
            c.clear_updaters()
            ang = rng.uniform(0, TAU)
            attach_drift(c, (0.64 * np.cos(ang), 0.64 * np.sin(ang)), (cell_c[0], cell_c[1], 4.0, 2.1))

        self.at("just one kind")
        anims = [
            c.animate.set_color(TARGET_TEAL).set_fill(TARGET_TEAL, opacity=0.95).set_stroke(TARGET_TEAL, width=2.8)
            for c in teals
        ]
        self.play(*anims, run_time=0.45)
        self.play(*[c.animate.scale(1.18) for c in teals], rate_func=there_and_back, run_time=0.45)
        self.finish()


# ================================================================== S01 TITLE
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = TITLE_TEXT


# ================================================================== S02 G7 LANTERN
class S02G7Lantern(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(11)
        badge = level_badge(0)
        stag = T("schematic", size=22, color=GREY).move_to([-5.65, -3.28, 0])
        cell_c = np.array([0.45, -0.45, 0.0])
        cell = cell_outline(center=cell_c, width=9.0, height=5.2, corner_radius=2.2)
        greys, teals = seeded_cell_proteins(
            rng, center=cell_c, rx=3.85, ry=2.05,
            n_grey=24, n_teal=6, speed=0.40, teal_kind=0,
        )
        for c in teals:
            c.set_fill(TARGET_TEAL, opacity=0.92).set_stroke(TARGET_TEAL, width=2.5)
        self.add(badge, stag, cell, greys, teals)

        self.at("green fluorescent protein")
        gfp_note = T("GFP = green fluorescent protein", size=28, color=GFP_GREEN, weight=BOLD).move_to([0.45, 3.08, 0])
        barrels = VGroup()
        pairs = VGroup()
        for c in teals:
            c.clear_updaters()
            bar = gfp_barrel(height=0.23, width=0.18, core_color=OTHER_GREY, core_opacity=0.60)
            bar.next_to(c, RIGHT, buff=0.01)
            halo = green_halo(radius=0.38, opacity=0.0).move_to(bar)
            barrels.add(bar)
            pairs.add(VGroup(halo, c, bar))

        self.play(FadeIn(barrels, scale=0.65), FadeIn(gfp_note), run_time=0.65)
        for g in pairs:
            ang = rng.uniform(0, TAU)
            attach_drift(g, (0.36 * np.cos(ang), 0.36 * np.sin(ang)), (cell_c[0], cell_c[1], 3.45, 1.85))
        self.add(pairs)

        self.at("shine blue light")
        lamp_pos = np.array([-2.95, 1.72, 0.0])
        lamp_on = blue_lamp(on=True, scale=1.05).move_to(lamp_pos)
        lamp_on.rotate(0.55)
        self.play(FadeIn(lamp_on, scale=0.85), run_time=0.45)

        self.at("gfp glows green")
        halo_anims = []
        for g in pairs:
            halo_anims.append(g[0][0].animate.set_fill(opacity=0.32))
            halo_anims.append(g[0][1].animate.set_fill(opacity=0.56))
            halo_anims.append(g[0][2].animate.set_fill(opacity=0.72))
            halo_anims.append(g[2].core.animate.set_color(HALO_GREEN).set_opacity(0.95))
        self.play(*halo_anims, run_time=0.5)

        self.at("wherever that protein goes")
        for idx, g in enumerate(pairs):
            g.clear_updaters()
            phase = rng.uniform(0, TAU)
            spd = 0.58 + 0.14 * (idx % 3)
            rx_p = 2.6 + 0.35 * (idx % 3)
            ry_p = 1.25 + 0.25 * (idx % 2)
            freq_x = 0.42 + 0.08 * (idx % 3)
            freq_y = 0.56 + 0.10 * ((idx + 1) % 3)

            def make_curve_drift(ph, sp, rxp, ryp, fx, fy):
                state = {"t": 0.0}
                def upd(m, dt):
                    state["t"] += dt * sp
                    t = state["t"]
                    x = cell_c[0] + rxp * np.cos(fx * t + ph)
                    y = cell_c[1] + ryp * np.sin(fy * t + ph * 1.3)
                    m.move_to([x, y, 0.0])
                return upd

            g.add_updater(make_curve_drift(phase, spd, rx_p, ry_p, freq_x, freq_y))
        self.finish()


# ================================================================== S03 HS FUSION
class S03HsFusion(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = scope_tag("schematic")
        cell_bg = cell_outline(center=[0.35, -0.72, 0], width=11.0, height=4.9,
                               stroke_color=OTHER_GREY, stroke_width=3.6, fill_opacity=0.55, corner_radius=1.85)
        lamp_off = blue_lamp(on=False, scale=0.9).move_to([4.85, 2.05, 0])
        self.add(badge, stag, cell_bg, lamp_off)

        # DNA strip split around gene segments so no line ever crosses text
        dna_y = 0.35
        p_gene = RoundedRectangle(corner_radius=0.08, width=2.8, height=0.62,
                                  stroke_color=TARGET_TEAL, stroke_width=3.0,
                                  fill_color=TARGET_TEAL, fill_opacity=0.35).move_to([-0.8, dna_y, 0])
        p_gene_lab = T("protein gene", size=26, color=TARGET_TEAL, weight=BOLD).move_to(p_gene)
        dna_left = Line([-3.8, dna_y, 0], [p_gene.get_left()[0], dna_y, 0], color=OTHER_GREY, stroke_width=9.0)
        dna_right = Line([p_gene.get_right()[0], dna_y, 0], [4.4, dna_y, 0], color=OTHER_GREY, stroke_width=9.0)
        dna_tag = T("DNA", size=24, color=GREY).next_to(dna_left, LEFT, buff=0.22)
        self.add(dna_left, dna_right, dna_tag, p_gene, p_gene_lab)

        # Hop Grade 7 -> High school on first words
        self.at("how do you")
        badge_hop(self, badge, 1, run_time=0.6)

        # Join GFP gene flush to right end of protein gene
        self.at("join the gfp gene")
        g_gene = RoundedRectangle(corner_radius=0.08, width=1.9, height=0.62,
                                  stroke_color=GFP_GREEN, stroke_width=3.2,
                                  fill_color=GFP_GREEN, fill_opacity=0.22)
        g_gene_lab = T("GFP gene", size=26, color=GFP_GREEN, weight=BOLD)
        g_grp = VGroup(g_gene, g_gene_lab.move_to(g_gene))
        g_grp.move_to([3.3, dna_y + 0.72, 0])
        target_gx = p_gene.get_right()[0] + g_gene.width / 2
        dna_right_joined = Line([p_gene.get_right()[0] + g_gene.width, dna_y, 0], [4.4, dna_y, 0],
                                color=OTHER_GREY, stroke_width=9.0)
        self.play(FadeIn(g_grp, shift=DOWN * 0.2), run_time=0.35)
        self.play(
            g_grp.animate.move_to([target_gx, dna_y, 0]),
            Transform(dna_right, dna_right_joined),
            run_time=0.85,
            rate_func=smooth,
        )

        # Single continuous instruction arrow + single end mark after GREEN segment
        inst_arrow = Arrow(
            [p_gene.get_left()[0], dna_y + 0.58, 0],
            [g_gene.get_right()[0], dna_y + 0.58, 0],
            buff=0, color=TEXT, stroke_width=3.5, max_tip_length_to_length_ratio=0.06,
        )
        inst_lab = T("one continuous instruction", size=24, color=TEXT).next_to(inst_arrow, UP, buff=0.10)
        end_mark = VGroup(
            Line([g_gene.get_right()[0] + 0.10, dna_y - 0.38, 0],
                 [g_gene.get_right()[0] + 0.10, dna_y + 0.38, 0],
                 color=TEXT, stroke_width=4.0),
            T("end", size=22, color=GREY).move_to([g_gene.get_right()[0] + 0.45, dna_y + 0.46, 0]),
        )
        self.play(Create(inst_arrow), FadeIn(inst_lab), FadeIn(end_mark), run_time=0.65)

        # Copy strip peels off DNA; two-lobed ribosome moves along it pulling out TEAL + loose GREEN strand
        self.at("reads both as one")
        copy_y = -0.95
        copy_teal = Line([-2.2, copy_y, 0], [0.6, copy_y, 0], color=TARGET_TEAL, stroke_width=8.0)
        copy_green = Line([0.6, copy_y, 0], [2.5, copy_y, 0], color=GFP_GREEN, stroke_width=8.0)
        copy_strip = VGroup(copy_teal, copy_green)
        copy_strip.move_to([p_gene.get_left()[0] + 2.35, dna_y, 0])
        self.play(copy_strip.animate.move_to([0.15, copy_y, 0]), run_time=0.75)

        copy_lab = T("copy", size=22, color=GREY).next_to(copy_strip, LEFT, buff=0.38)
        ribo_top = Ellipse(width=0.72, height=0.38, stroke_color=TEXT, stroke_width=2.5, fill_color="#2a3242", fill_opacity=0.95)
        ribo_bot = Ellipse(width=0.58, height=0.30, stroke_color=TEXT, stroke_width=2.5, fill_color="#2a3242", fill_opacity=0.95)
        ribo = VGroup(ribo_top, ribo_bot)
        ribo_top.move_to([-2.1, copy_y + 0.24, 0])
        ribo_bot.move_to([-2.1, copy_y - 0.20, 0])
        self.play(FadeIn(copy_lab), FadeIn(ribo), run_time=0.35)

        # Linked chain pulled out: TEAL capsule followed by loose unfolded GREEN strand
        self.at("builds the protein")
        chain_y = -2.02
        chain_teal = capsule(TARGET_TEAL, length=1.25, thickness=0.40, kind=0, opacity=0.95, stroke_width=2.5)
        chain_teal.move_to([-0.55, chain_y, 0])
        strand_pts = [
            np.array([0.08, chain_y, 0]),
            np.array([0.38, chain_y + 0.22, 0]),
            np.array([0.66, chain_y - 0.18, 0]),
            np.array([0.96, chain_y + 0.20, 0]),
            np.array([1.28, chain_y - 0.15, 0]),
            np.array([1.58, chain_y + 0.11, 0]),
        ]
        loose_strand = VMobject(stroke_color=GFP_GREEN, stroke_width=5.5)
        loose_strand.set_points_smoothly(strand_pts)
        chain = VGroup(chain_teal, loose_strand)
        chain_lab = T("protein + unfolded GFP", size=24, color=TEXT).move_to([0.5, chain_y - 0.56, 0])

        self.play(
            ribo.animate.shift(RIGHT * 4.5),
            FadeIn(chain_teal, shift=RIGHT * 0.15),
            Create(loose_strand),
            run_time=1.35,
            rate_func=linear,
        )
        self.play(
            FadeIn(chain_lab),
            chain.animate.shift(DOWN * 0.14 + RIGHT * 0.55),
            run_time=0.85,
        )
        self.finish()


# ================================================================== S04 HS GLOW
class S04HsGlow(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(19)
        badge = level_badge(1)
        stag = T("schematic", size=22, color=GREY).move_to([-5.65, -3.28, 0])
        cell_c = np.array([0.45, -0.42, 0.0])
        cell = cell_outline(center=cell_c, width=9.0, height=5.15, corner_radius=2.2)
        cell.set_z_index(-2)

        # Stationary BLUE lamp icon at cell's upper-left corner (starts OFF)
        lamp_pos = np.array([-2.95, 1.72, 0.0])
        lamp = blue_lamp(on=False, scale=1.05).move_to(lamp_pos).rotate(0.55)

        # Crowd of drifting GRAY capsules + 4 already-tagged TEAL proteins (all unlit at start)
        greys = VGroup()
        for _ in range(18):
            ang = rng.uniform(0, TAU)
            rad = np.sqrt(rng.uniform(0.18, 0.85))
            c = capsule(OTHER_GREY, length=0.42, thickness=0.19, kind=int(rng.integers(1, 4)), opacity=0.42)
            c.rotate(rng.uniform(0, PI)).move_to([cell_c[0] + 3.8 * rad * np.cos(ang), cell_c[1] + 2.0 * rad * np.sin(ang), 0])
            fang = rng.uniform(0, TAU)
            attach_drift(c, (0.36 * np.cos(fang), 0.36 * np.sin(fang)), (cell_c[0], cell_c[1], 3.7, 1.95))
            greys.add(c)

        glow_t = ValueTracker(0.0)
        others = VGroup()
        other_positions = [
            [-2.25, 0.72, 0], [2.85, -1.08, 0], [-1.85, -1.52, 0], [2.55, 0.92, 0],
        ]
        for pos in other_positions:
            tp = tagged_protein(scale=0.95, lit=False, core_mature=True).move_to(pos)
            tp.set_z_index(2)
            ang = rng.uniform(0, TAU)
            attach_drift(tp, (0.28 * np.cos(ang), 0.28 * np.sin(ang)), (cell_c[0], cell_c[1], 3.5, 1.85))

            def make_halo_sync():
                def sync(m, dt):
                    g = glow_t.get_value()
                    m.halo.move_to(m.bar.get_center())
                    m.halo[0].set_fill(opacity=g * 0.35)
                    m.halo[1].set_fill(opacity=g * 0.60)
                    m.halo[2].set_fill(opacity=g * 0.72)
                return sync

            tp.add_updater(make_halo_sync())
            others.add(tp)

        # Carry forward central linked TEAL-and-GREEN chain from s03
        teal_part = capsule(TARGET_TEAL, length=1.45, thickness=0.52, kind=0, opacity=0.95, stroke_width=3.0).move_to([-0.25, -0.35, 0])
        strand_pts = [
            np.array([0.48, -0.35, 0]),
            np.array([0.82, 0.08, 0]),
            np.array([1.14, -0.68, 0]),
            np.array([1.48, 0.04, 0]),
            np.array([1.82, -0.58, 0]),
            np.array([2.10, -0.15, 0]),
        ]
        loose_strand = VMobject(stroke_color=GFP_GREEN, stroke_width=6.8).set_points_smoothly(strand_pts)
        teal_part.set_z_index(2)
        loose_strand.set_z_index(2)

        self.add(badge, stag, cell, greys, others, teal_part, loose_strand, lamp)

        # Fold loose GREEN strand smoothly into compact GREEN-outlined barrel + brief 'no extra enzyme' tag
        self.at("folds into a working tag")
        barrel_body = RoundedRectangle(
            corner_radius=0.14, width=0.68, height=0.92,
            stroke_color=GFP_GREEN, stroke_width=4.6,
            fill_color=BG, fill_opacity=0.95,
        ).move_to([0.92, -0.35, 0]).set_z_index(2)
        core = Dot(radius=0.16, color=GFP_GREEN).set_opacity(0.95).move_to(barrel_body).set_z_index(3)
        linker = Line(teal_part.get_right(), barrel_body.get_left(), color=GFP_GREEN, stroke_width=4.0).set_z_index(2)
        no_enz = boxed_label("no extra enzyme", TEXT, size=24, pad=0.16).move_to([3.75, 2.52, 0])
        self.play(
            ReplacementTransform(loose_strand, barrel_body),
            Create(linker),
            FadeIn(core),
            FadeIn(no_enz),
            run_time=0.85,
        )

        # Next sentence: fade 'no extra enzyme', switch lamp ON, short BLUE wave arrow to central barrel
        self.at("absorbs blue light")
        lamp_on = blue_lamp(on=True, scale=1.05).move_to(lamp_pos).rotate(0.55)
        b_center = barrel_body.get_center()
        blue_wave = wave_arrow(
            lamp_pos + np.array([0.42, -0.25, 0]),
            b_center + np.array([-0.32, 0.34, 0]),
            color=LAMP_BLUE, amp=0.09, cycles=2.5, stroke_width=3.8,
        )
        self.play(
            FadeOut(no_enz, run_time=0.35),
            FadeOut(lamp, run_time=0.15),
            FadeIn(lamp_on, run_time=0.25),
            Create(blue_wave),
            run_time=0.70,
        )

        # Short GREEN wave arrow leaves barrel; soft GREEN halos ignite on all 5 tagged TEAL proteins
        self.at("gives off green light")
        green_wave = wave_arrow(
            barrel_body.get_bottom() + np.array([0.10, -0.06, 0]),
            np.array([b_center[0] + 0.72, -2.18, 0]),
            color=HALO_GREEN, amp=0.09, cycles=2.5, stroke_width=3.8,
        )
        hero_halo = green_halo(radius=0.72, opacity=0.82).move_to(b_center).set_z_index(1)
        fl_lab = T("fluorescence", size=34, color=HALO_GREEN, weight=BOLD).move_to([0.45, 3.05, 0])
        self.play(
            Create(green_wave),
            FadeIn(hero_halo),
            glow_t.animate.set_value(0.82),
            run_time=0.65,
        )

        self.at("fluorescence")
        self.play(FadeIn(fl_lab), run_time=0.35)
        self.finish()


# ================================================================== S06 COL READOUT
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = T("simulated micrograph", size=22, color=GREY).move_to([-5.05, -3.28, 0])
        lamp = blue_lamp(on=True, scale=0.92).move_to([0.35, 3.05, 0])

        # Equal-sized side-by-side micrographs (diffuse 40% left, edge-enriched 50/25 right)
        cL = np.array([-2.95, -0.22, 0.0])
        cR = np.array([2.95, -0.22, 0.0])
        pw, ph = 4.65, 3.48
        p_diff = micrograph_panel(
            center=cL, width=pw, height=ph,
            edge_level=0.40, inside_level=0.40, seed=201, shape_phase=0.15,
        )
        p_edge = micrograph_panel(
            center=cR, width=pw, height=ph,
            edge_level=0.50, inside_level=0.25, seed=202, shape_phase=-0.25,
        )
        lab_diff = T("diffuse", size=28, color=TEXT, weight=BOLD).move_to([cL[0], -2.32, 0])
        lab_edge = T("edge-enriched", size=28, color=HALO_GREEN, weight=BOLD).move_to([cR[0], -2.32, 0])
        self.add(badge, stag, lamp, p_diff, p_edge, lab_diff, lab_edge)

        self.at("how do you")
        badge_hop(self, badge, 2, run_time=0.6)

        self.at("spreads out")
        self.play(p_diff.frame.animate.set_stroke(HALO_GREEN, width=5.0), run_time=0.35)
        self.play(p_diff.frame.animate.set_stroke("#2a3642", width=2.6), run_time=0.35)

        self.at("gathers at the edge")
        self.play(p_edge.frame.animate.set_stroke(HALO_GREEN, width=5.0), run_time=0.35)
        self.play(p_edge.frame.animate.set_stroke("#2a3642", width=2.6), run_time=0.35)

        # Fade diffuse panel, slide & enlarge edge-enriched micrograph to left-center 2/3
        self.at("under the same light")
        zoom_c = np.array([-1.65, -0.25, 0.0])
        zw, zh = 6.20, 4.64
        p_edge_zoom = micrograph_panel(
            center=zoom_c, width=zw, height=zh,
            edge_level=0.50, inside_level=0.25, seed=202, shape_phase=-0.25,
        )
        p_edge_dbl = micrograph_panel(
            center=zoom_c, width=zw, height=zh,
            edge_level=1.00, inside_level=0.50, seed=202, shape_phase=-0.25,
        )
        self.play(
            FadeOut(p_diff), FadeOut(lab_diff), FadeOut(lab_edge),
            p_edge.animate.scale(zw / pw).move_to(zoom_c),
            run_time=0.95,
            rate_func=smooth,
        )
        # Swap to full-res enlarged mobject cleanly
        self.remove(p_edge)
        self.add(p_edge_zoom)

        # Thin WHITE square sampling windows directly on image pixels (clear of dark nucleus)
        win_edge = make_sampling_window(edge_window_pos(p_edge_zoom, win_size(p_edge_zoom)), size_w=win_size(p_edge_zoom), label_text="edge", label_dir=UP)
        win_in = make_sampling_window(p_edge_zoom.inside_pos, size_w=win_size(p_edge_zoom), label_text="inside", label_dir=DOWN)
        self.play(FadeIn(win_edge), FadeIn(win_in), run_time=0.45)

        # Readouts and formula header
        self.at("so divide edge by inside")
        edge_v = ValueTracker(20.0)
        in_v = ValueTracker(10.0)
        edge_read = always_redraw(
            lambda: M(f"edge: {edge_v.get_value():.0f}", size=26, color=HALO_GREEN)
            .move_to([p_edge_zoom.edge_pos[0] - 0.25, p_edge_zoom.edge_pos[1] - 1.45, 0])
        )
        in_read = always_redraw(
            lambda: M(f"inside: {in_v.get_value():.0f}", size=26, color=TARGET_TEAL)
            .move_to([p_edge_zoom.inside_pos[0] - 0.70, p_edge_zoom.inside_pos[1] + 0.72, 0])
        )
        f_head = M("edge ÷ inside = ratio", size=28, color=TEXT).move_to([4.15, 1.05, 0])
        self.play(FadeIn(edge_read), FadeIn(in_read), FadeIn(f_head), run_time=0.5)

        self.at("20 divided by 10")
        f_eq1 = M("20 ÷ 10 = 2", size=34, color=LEVEL_GOLD).move_to([4.15, -0.05, 0])
        self.play(FadeIn(f_eq1), run_time=0.45)

        # Double both: brightness smoothly doubles (50/25 -> 100/50), readings 20/10 -> 40/20
        self.at("double both")
        x2_chip = boxed_label("×2", LEVEL_GOLD, size=28, pad=0.16).move_to([zoom_c[0] - 2.35, zoom_c[1] + 1.85, 0])
        p_edge_dbl.im.set_opacity(0.0)
        p_edge_dbl.set_z_index(-1)
        p_edge_zoom.set_z_index(-2)
        win_edge.set_z_index(2)
        win_in.set_z_index(2)
        self.add(p_edge_dbl)
        self.play(
            FadeIn(x2_chip, scale=0.85),
            p_edge_dbl.im.animate.set_opacity(1.0),
            edge_v.animate.set_value(40.0),
            in_v.animate.set_value(20.0),
            run_time=1.0,
        )
        self.remove(p_edge_zoom)

        self.at("40 divided by 20")
        f_eq2 = M("40 ÷ 20 = 2", size=34, color=LEVEL_GOLD).move_to([4.15, -0.05, 0])
        self.play(swap(f_eq1, f_eq2, run_time=0.45))
        self.play(f_eq2[-1].animate.scale(1.42), rate_func=there_and_back, run_time=0.45)
        self.finish()


# ================================================================== S07/S08/S09 SHARED TWO-CELL MICROGRAPHS
def build_ab_micrographs():
    cA = np.array([-3.15, 0.08, 0.0])
    cB = np.array([3.15, 0.08, 0.0])
    pw, ph = 4.70, 3.45

    # Cell A: bright uniform fluorescence (matching 60 / 60, brighter edge than Cell B!)
    panelA = micrograph_panel(
        center=cA, width=pw, height=ph,
        edge_level=0.82, inside_level=0.82, seed=301, shape_phase=0.10,
    )
    # Cell B: medium-bright rim (40) and visibly dim interior (10)
    panelB = micrograph_panel(
        center=cB, width=pw, height=ph,
        edge_level=0.55, inside_level=0.14, seed=302, shape_phase=-0.20,
    )

    # Extra crisp rim pulse outline matching Cell B's organic membrane contour (invisible until pulsed)
    yy_ang = np.linspace(0, TAU, 128, endpoint=False)
    r_mod_b = (
        1.0
        + 0.11 * np.cos(2.0 * yy_ang + 0.35 - 0.20)
        + 0.07 * np.sin(3.0 * yy_ang - 0.55 - 0.20 * 0.7)
        + 0.04 * np.cos(5.0 * yy_ang + 1.10 + 0.20 * 0.4)
    )
    pts_b = [
        np.array([
            cB[0] + 0.5 * pw * 0.72 * 0.94 * rm * np.cos(a),
            cB[1] - 0.5 * ph * 0.68 * 0.94 * rm * np.sin(a),
            0.0,
        ])
        for a, rm in zip(yy_ang, r_mod_b)
    ]
    rimB_pulse = VMobject(stroke_color=HALO_GREEN, stroke_width=6.0).set_points_as_corners(pts_b + [pts_b[0]])
    rimB_pulse.set_stroke(opacity=0.0)
    rimB_pulse.layout_ok = True

    lamp = blue_lamp(on=True, scale=0.90).move_to([0.0, 2.35, 0])
    headA = T("Cell A", size=30, color=TEXT, weight=BOLD).move_to([cA[0], 2.15, 0])
    headB = T("Cell B", size=30, color=TEXT, weight=BOLD).move_to([cB[0], 2.15, 0])

    wAe = make_sampling_window(edge_window_pos(panelA, win_size(panelA)), size_w=win_size(panelA), label_text="edge", label_dir=UP)
    wAi = make_sampling_window(panelA.inside_pos, size_w=win_size(panelA), label_text="inside", label_dir=DOWN)
    wBe = make_sampling_window(edge_window_pos(panelB, win_size(panelB)), size_w=win_size(panelB), label_text="edge", label_dir=UP)
    wBi = make_sampling_window(panelB.inside_pos, size_w=win_size(panelB), label_text="inside", label_dir=DOWN)

    return dict(
        cA=cA, cB=cB, panelA=panelA, panelB=panelB, rimB_pulse=rimB_pulse,
        lamp=lamp, headA=headA, headB=headB,
        wAe=wAe, wAi=wAi, wBe=wBe, wBi=wBi,
    )


def ab_readings(ab):
    rAi = M("inside: 60", size=24, color=HALO_GREEN).move_to([ab["cA"][0] - 1.05, -2.02, 0])
    rAe = M("edge: 60", size=24, color=HALO_GREEN).move_to([ab["cA"][0] + 1.05, -2.02, 0])
    rBi = M("inside: 10", size=24, color=TARGET_TEAL).move_to([ab["cB"][0] - 1.05, -2.02, 0])
    rBe = M("edge: 40", size=24, color=HALO_GREEN).move_to([ab["cB"][0] + 1.05, -2.02, 0])
    return rAe, rAi, rBe, rBi


# ================================================================== S07 COL PREDICT
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = T("simulated micrograph", size=22, color=GREY).move_to([-5.05, -3.28, 0])
        ab = build_ab_micrographs()
        rAe, rAi, rBe, rBi = ab_readings(ab)
        self.add(
            badge, stag,
            ab["panelA"], ab["panelB"], ab["rimB_pulse"],
            ab["lamp"], ab["headA"], ab["headB"],
            ab["wAe"], ab["wAi"], ab["wBe"], ab["wBi"],
        )

        self.at("60 at its edge")
        self.play(FadeIn(rAe), run_time=0.3)
        self.at("60 inside")
        self.play(FadeIn(rAi), run_time=0.3)
        self.at("40 at its edge")
        self.play(FadeIn(rBe), run_time=0.3)
        self.at("10 inside")
        self.play(FadeIn(rBi), run_time=0.3)

        self.at("which cell's protein")
        q = question_card("Which cell favors its edge?", y=-2.95, size=32)
        self.play(FadeIn(q), run_time=0.4)
        self.finish()


# ================================================================== S08 PAUSE
class S08Pause(PredictPause):
    QUESTION = "Which cell favors its edge?"
    CARD = {"y": -2.95, "size": 32}
    RING_AT = (5.95, -2.95, 0)
    SECONDS = 4.5

    def backdrop(self):
        ab = build_ab_micrographs()
        rAe, rAi, rBe, rBi = ab_readings(ab)
        stag = T("simulated micrograph", size=22, color=GREY).move_to([-5.05, -3.28, 0])
        return Group(
            stag,
            ab["panelA"], ab["panelB"], ab["rimB_pulse"],
            ab["lamp"], ab["headA"], ab["headB"],
            ab["wAe"], ab["wAi"], ab["wBe"], ab["wBi"],
            rAe, rAi, rBe, rBi,
        )


# ================================================================== S09 COL ANSWER
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = T("simulated micrograph", size=22, color=GREY).move_to([-5.05, -3.48, 0])
        ab = build_ab_micrographs()
        rAe, rAi, rBe, rBi = ab_readings(ab)
        self.add(
            badge, stag,
            ab["panelA"], ab["panelB"], ab["rimB_pulse"],
            ab["lamp"], ab["headA"], ab["headB"],
            ab["wAe"], ab["wAi"], ab["wBe"], ab["wBi"],
            rAe, rAi, rBe, rBi,
        )

        self.at("cell b")
        self.play(ab["rimB_pulse"].animate.set_stroke(opacity=0.92, width=10.0), rate_func=there_and_back, run_time=0.7)

        self.at("edge glows brighter")
        self.play(rAe.animate.scale(1.28), rate_func=there_and_back, run_time=0.55)

        self.at("cell a's ratio")
        calcA = M("60 ÷ 60 = 1", size=32, color=TEXT).move_to([ab["cA"][0], -2.50, 0])
        self.play(FadeIn(calcA), run_time=0.45)

        self.at("edge matches inside")
        tagA = T("edge = inside", size=26, color=GREY, weight=BOLD).next_to(calcA, DOWN, buff=0.08)
        self.play(FadeIn(tagA), run_time=0.4)

        self.at("cell b's")
        calcB = M("40 ÷ 10 = 4", size=32, color=HALO_GREEN).move_to([ab["cB"][0], -2.50, 0])
        self.play(FadeIn(calcB), run_time=0.45)

        self.at("4 times as bright")
        tagB = T("edge 4× inside", size=26, color=HALO_GREEN, weight=BOLD).next_to(calcB, DOWN, buff=0.08)
        self.play(FadeIn(tagB), run_time=0.4)
        self.finish()


# ================================================================== S10 GRAD CONTROLS
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = T("simulated micrograph", size=22, color=GREY).move_to([-5.05, -3.42, 0])
        lamp = blue_lamp(on=True, scale=0.86).move_to([0.42, 0.25, 0])

        # Single column headers above each construct (clearly below the top-left Graduate badge)
        col1_x, col2_x = -2.25, 3.10
        hdr_y = 1.94
        construct_y = 1.24
        hdr1 = T("end 1 tagged", size=26, color=TEXT, weight=BOLD).move_to([col1_x, hdr_y, 0])
        hdr2 = T("end 2 tagged", size=26, color=TEXT, weight=BOLD).move_to([col2_x, hdr_y, 0])

        # Upper-left construct: TEAL protein with GOLD 'address signal'; GFP barrel moves to cover it
        c1_p = capsule(TARGET_TEAL, length=2.05, thickness=0.58, kind=0, opacity=0.95, stroke_width=2.8).move_to([col1_x - 0.15, construct_y, 0])
        c1_addr = RoundedRectangle(
            corner_radius=0.12, width=0.50, height=0.58,
            stroke_color=LEVEL_GOLD, stroke_width=2.8, fill_color=LEVEL_GOLD, fill_opacity=0.90,
        ).move_to(c1_p.get_right() + LEFT * 0.18)
        c1_gfp_target = c1_addr.get_center() + RIGHT * 0.06
        c1_gfp = gfp_barrel(height=0.68, width=0.54, core_color=GFP_GREEN, core_opacity=0.85).move_to(c1_addr.get_right() + RIGHT * 0.48)
        c1_addr_lab = T("address signal", size=24, color=LEVEL_GOLD, weight=BOLD).next_to(c1_p, DOWN, buff=0.12).shift(RIGHT * 0.45)

        # Upper-right construct (separate construct, fades in on 'tag the other end')
        c2_p = capsule(TARGET_TEAL, length=2.05, thickness=0.58, kind=0, opacity=0.95, stroke_width=2.8).move_to([col2_x + 0.15, construct_y, 0])
        c2_addr = RoundedRectangle(
            corner_radius=0.12, width=0.50, height=0.58,
            stroke_color=LEVEL_GOLD, stroke_width=2.8, fill_color=LEVEL_GOLD, fill_opacity=0.95,
        ).move_to(c2_p.get_right() + LEFT * 0.18)
        c2_gfp = gfp_barrel(height=0.68, width=0.54, core_color=GFP_GREEN, core_opacity=0.85).next_to(c2_p, LEFT, buff=0.04)
        c2_addr_lab = T("address signal", size=24, color=LEVEL_GOLD, weight=BOLD).next_to(c2_addr, DOWN, buff=0.12)
        c2_grp = VGroup(c2_p, c2_addr, c2_gfp, c2_addr_lab)

        # Lower-band simulated fluorescence micrographs
        mw, mh = 4.05, 2.58
        m_y = -1.06
        m1_before = micrograph_panel(
            center=[col1_x, m_y, 0], width=mw, height=mh,
            edge_level=0.28, inside_level=0.28, seed=401, shape_phase=0.12,
        )
        m1 = micrograph_panel(
            center=[col1_x, m_y, 0], width=mw, height=mh,
            edge_level=0.28, inside_level=0.28, seed=401, shape_phase=0.12,
            border_color=MISMATCH_RED, border_width=3.6, dashed=True,
        )
        m1_tag = T("diffuse", size=24, color=MISMATCH_RED, weight=BOLD).move_to([col1_x, -2.62, 0])

        m2 = micrograph_panel(
            center=[col2_x, m_y, 0], width=mw, height=mh,
            edge_level=0.82, inside_level=0.20, seed=402, shape_phase=-0.22,
        )
        m2_tag = T("edge-enriched", size=24, color=HALO_GREEN, weight=BOLD).move_to([col2_x, -2.62, 0])

        self.add(badge, stag, lamp, hdr1, c1_p, c1_addr, c1_addr_lab, c1_gfp, m1_before)

        self.at("what could fool")
        badge_hop(self, badge, 3, run_time=0.6)

        self.at("hide a protein's")
        self.play(c1_gfp.animate.move_to(c1_gfp_target), run_time=0.65)

        self.at("keeping it from the edge")
        self.play(
            FadeOut(m1_before),
            FadeIn(m1),
            FadeIn(m1_tag),
            run_time=0.6,
        )

        self.at("tag the other end")
        self.play(FadeIn(hdr2), FadeIn(c2_grp), FadeIn(m2), FadeIn(m2_tag), run_time=0.65)

        self.at("disagree")
        chip = boxed_label("mismatch = interference?", MISMATCH_RED, size=26, pad=0.16).move_to([0.42, -3.18, 0])
        self.play(FadeIn(chip, shift=UP * 0.12), run_time=0.45)
        self.finish()


# ================================================================== S11 GRAD LIMITS
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = T("simulated micrograph", size=22, color=GREY).move_to([-5.05, -3.48, 0])
        cL, cR = np.array([-3.15, -0.18, 0.0]), np.array([3.15, -0.18, 0.0])
        pw, ph = 4.65, 3.42

        # Left: untagged control with faint autofluorescence from the very first frame
        bg_haze = 0.22
        panelL = micrograph_panel(
            center=cL, width=pw, height=ph,
            edge_level=0.0, inside_level=0.0, bg_offset=bg_haze, seed=501, shape_phase=0.18,
        )
        headL = T("untagged control", size=28, color=TEXT, weight=BOLD).move_to([cL[0] - 0.35, 1.98, 0])
        lampL = blue_lamp(on=True, scale=0.80).move_to([cL[0] + 1.95, 1.98, 0])
        wLe = make_sampling_window(edge_window_pos(panelL, win_size(panelL)), size_w=win_size(panelL), label_text="edge", label_dir=UP)
        wLi = make_sampling_window(panelL.inside_pos, size_w=win_size(panelL), label_text="inside", label_dir=DOWN)

        # Right: tagged cell carrying that same faint background (washed out), then subtracted
        panelR_raw = micrograph_panel(
            center=cR, width=pw, height=ph,
            edge_level=0.80, inside_level=0.07, bg_offset=bg_haze, seed=502, shape_phase=-0.22,
        )
        panelR_clean = micrograph_panel(
            center=cR, width=pw, height=ph,
            edge_level=0.80, inside_level=0.07, bg_offset=0.0, seed=502, shape_phase=-0.22,
        )
        headR = T("tagged cell", size=28, color=TARGET_TEAL, weight=BOLD).move_to([cR[0] - 0.25, 1.98, 0])
        lampR = blue_lamp(on=True, scale=0.80).move_to([cR[0] + 1.95, 1.98, 0])
        wRe = make_sampling_window(edge_window_pos(panelR_raw, win_size(panelR_raw)), size_w=win_size(panelR_raw), label_text="edge", label_dir=UP)
        wRi = make_sampling_window(panelR_raw.inside_pos, size_w=win_size(panelR_raw), label_text="inside", label_dir=DOWN)

        self.add(
            badge, stag,
            panelL, headL, lampL, wLe, wLi,
            panelR_raw, headR, lampR, wRe, wRi,
        )

        self.at("any faint glow")
        bg_lab = T("background", size=26, color=HALO_GREEN, weight=BOLD).move_to([cL[0], -2.22, 0])
        self.play(FadeIn(bg_lab), run_time=0.45)

        self.at("subtract it")
        sub_chip = boxed_label("− background", HALO_GREEN, size=24, pad=0.14).move_to([cL[0], -2.76, 0])
        self.play(FadeIn(sub_chip), run_time=0.25)
        panelR_clean.im.set_opacity(0.0)
        panelR_clean.set_z_index(-1)
        panelR_raw.set_z_index(-2)
        wRe.set_z_index(2)
        wRi.set_z_index(2)
        self.add(panelR_clean)
        self.play(
            sub_chip.animate.move_to([cR[0], -2.28, 0]),
            panelR_clean.im.animate.set_opacity(1.0),
            run_time=0.95,
            rate_func=smooth,
        )
        self.remove(panelR_raw)
        done_lab = T("background subtracted", size=24, color=HALO_GREEN, weight=BOLD).move_to([cR[0], -2.90, 0])
        self.play(FadeIn(done_lab), run_time=0.35)
        self.finish()


# ================================================================== S13 CLOSE
class S13Close(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(61)
        badge = level_badge(3)
        stag = scope_tag("schematic")

        # Schematic edge-and-inside cell on the right
        cell_c = np.array([3.35, -0.35, 0.0])
        cell = cell_outline(center=cell_c, width=5.1, height=4.1, corner_radius=1.7)
        lamp = blue_lamp(on=True, scale=0.95).move_to([5.25, 1.95, 0])
        greys = VGroup()
        for i in range(12):
            ang = rng.uniform(0, TAU)
            rad = np.sqrt(rng.uniform(0.08, 0.65))
            c = capsule(OTHER_GREY, length=0.38, thickness=0.17, kind=int(rng.integers(1, 4)), opacity=0.42)
            c.rotate(rng.uniform(0, PI)).move_to([cell_c[0] + 1.85 * rad * np.cos(ang), cell_c[1] + 1.45 * rad * np.sin(ang), 0])
            fang = rng.uniform(0, TAU)
            attach_drift(c, (0.30 * np.cos(fang), 0.30 * np.sin(fang)), (cell_c[0], cell_c[1], 1.95, 1.5))
            greys.add(c)
        rim = VGroup()
        for i in range(10):
            ang = i * TAU / 10
            tp = tagged_protein(scale=0.58, lit=True, halo_opacity=0.68)
            tp.move_to([cell_c[0] + 2.15 * np.cos(ang), cell_c[1] + 1.68 * np.sin(ang), 0])
            rim.add(tp)

        # Corner badge grows into full HopLadder at frame left
        lad = HopLadder(
            [dict(level=lv) for lv in LEVEL_NAMES],
            here=3,
            x=-5.65,
            y_bottom=-2.45,
            spacing=1.32,
            text_w=5.0,
            hex_h=0.62,
            level_size=22,
            title_size=24,
        )
        self.add(stag, cell, greys, rim, lamp, badge)
        self.play(ReplacementTransform(badge, lad), run_time=0.45)

        cues = ["fluorescent", "tagging", "scientists", "one"]
        for i, cue in enumerate(cues):
            self.at(cue)
            row = lad.fill(i, RUNG_TITLES[i])
            self.play(FadeIn(row, shift=RIGHT * 0.15), run_time=0.35)
        self.finish()


# ================================================================== S14 END
class S14End(EndCard):
    LINE = "Fluorescent protein tagging lets scientists watch one kind of protein inside living cells."
