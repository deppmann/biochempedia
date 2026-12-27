"""
Immunohistochemistry, From Tagged Keys to Controls (method-immunohistochemistry-ladder)

COLOUR MAP (one colour per concept for the entire film):
  TARGET_MAG   = #E056B0  target protein (MAGENTA outline, diagram highlight only)
  PROT_GRAY    = #9AA2B0  other (non-target) proteins, cell membrane, cross-links
  PRIMARY_GOLD = #D4A843  primary antibody (GOLD)
  SEC_SILVER   = #CFD6E0  secondary antibody (PALE SILVER)
  TAG_OLIVE    = #56633B  unlit tag bead (DULL OLIVE; never lit before rinse)
  TAG_GREEN    = #5BE374  lit fluorescent tag / positive green signal
  NUC_BLUE     = #4A8FE7  nuclear dye (blue, every nucleus)
  ENZYME_BROWN = #A86428  enzyme deposit (brown, brightfield)
  FAIL_RED     = #FC6255  control failure / untrusted signal (used nowhere else)
  TEXT         = #E8EAF0  labels, brackets, leader lines, checks

ONE PICTURE OF THE WORLD:
  A thin unstained tissue section on a glass slide (plate_slide -> plate_tissue)
  viewed through a right-third magnifier circle to see individual proteins and
  antibodies binding, then under the microscope (plate_microscope) and directly
  as a 12-nucleus fluorescence field (plate_fluor_field) carried identically
  through reading, counting, predicting, controlling (knockout panel), and closing.

SCENE-BY-SCENE MOTION (what changes and what computes it):
  s00_g7_hook     : plate pushes in (scale 1->1.08); magnifier circle opens; 30 gray shapes + 5 notched targets populate via seeded RNG; magenta outlines + label + '?' appear.
  s01_title       : standard TitleCard.
  s02_g7_key      : gold Y antibody enters, brushes a gray triangle, docks on 1 of 5 notched targets with click flash; dull olive tag attaches; flood adds 3 docked + 4 loose; wash sweeps loose away; retained 4 tags light bright green + cell glow.
  s03_hs_prep     : Hex hops Grade 7->High school; proteins drift gently inside membrane; cross-link ticks snap and stop drift permanently; wash sweeps past locked proteins; 3 membrane gaps open; untagged gold primary slips inside.
  s04_hs_layers   : primary docks on target; gray proteins fade; 4 silver tagged secondaries enter (3 dock arm-tips on primary stem, 1 stays loose); wash removes loose Y; vertical dim-vs-bright comparison builds.
  s05_hs_tags     : violet light cone hits stage; fluor panel fades up 4 green signals on 12 gray outlines; panel cross-fades to brightfield with 4 brown deposits; violet cone swaps to upward warm white lamp glow.
  s06_hs_uses     : three small labeled objects pop in one per clause (brown tumor slide, green nerve section, green embryo band) and clear cleanly.
  s07_col_read    : Hex hops High school->College; 12 seeded grainy blue nuclei wave on; 4 green signals fill n2,n5,n7,n11 and adjust to distinct intensities (n7 brightest, n5 dimmest); n12 stays haze-luminance; haze bracket + n7 ring pulse.
  s08_col_predict : ticks mark 12 nuclei as live counter runs 1->12; outline rings step across n2,n5,n7,n11,n12 as counter runs 1->5; matching white brackets highlight n12 vs haze; question card appears.
  s09_pause       : PredictPause holding the exact s08 frame with 4.5 s countdown ring.
  s10_col_answer  : brackets clear; dashed ring marks n12 ('haze level: not counted'); counter updates to 'counted: 4'; arithmetic '4 / 12 = 1 in 3' builds; n7 blue and green ovals separate and merge ('likely in nucleus').
  s11_grad_enabled: Hex hops College->Graduate; three small labeled objects pop in (branching green nerve fibers, receptor cluster dots at nerve ending, blue nucleus with green compartments) and clear.
  s12_grad_control: slice compresses to left framed panel; knockout panel builds right with seeded alternate 12 nuclei; gold primaries & silver secondaries wash across and rinse off leaving dark knockout; haze bracket + check.
  s13_grad_fail   : knockout flips to failed state (3 green nuclei, red frame, 'schematic'); panels shift up and magnifier shows gold primary binding unnotched gray square with lit green secondaries; slice dims with red '?'; returns to dark knockout + checks.
  s14_close       : locked slice shifts right exposing left slate; corner badge expands into full HopLadder (here=3); four rungs fill bottom to top on narration words.
  s15_end         : standard EndCard.
"""

from pathlib import Path
import numpy as np
from PIL import Image

from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ---------------------------------------------------------------------------
# Paths & Palette
# ---------------------------------------------------------------------------
MEDIA_DIR = Path(__file__).resolve().parent / "media"

TARGET_MAG = "#E056B0"
PROT_GRAY = "#9AA2B0"
PRIMARY_GOLD = GOLD          # "#D4A843"
SEC_SILVER = "#CFD6E0"
TAG_OLIVE = "#56633B"
TAG_GREEN = "#5BE374"
NUC_BLUE = "#4A8FE7"
ENZYME_BROWN = "#A86428"
FAIL_RED = "#FC6255"
VIOLET_LIGHT = "#9C78FF"
WARM_LAMP = "#FFF0C2"

LEVELS = ["Grade 7", "High school", "College", "Graduate"]

# ---------------------------------------------------------------------------
# Shared Nucleus Layout (fixed coordinates, left two-thirds, clear of badge)
# 4 across x 3 down, internal indices 0..11 => n1..n12
# Positive cells: n2 (1), n5 (4), n7 (6), n11 (10)
# Haze-only cell: n12 (11)
# ---------------------------------------------------------------------------
POS_IDX = [1, 4, 6, 10]
# Relative green brightness of positive nuclei: n7 brightest, n5 dimmest
POS_STRENGTH = {1: 0.78, 4: 0.56, 6: 1.00, 10: 0.72}
HAZE_ONLY_IDX = 11

def _make_nucleus_specs(seed=7, x_range=(-5.45, -0.55), y_range=(-2.25, 0.95)):
    rng = np.random.default_rng(seed)
    xs = np.linspace(x_range[0], x_range[1], 4)
    ys = np.linspace(y_range[1], y_range[0], 3)
    specs = []
    for r in range(3):
        for c in range(4):
            idx = r * 4 + c
            jx = float(rng.uniform(-0.22, 0.22))
            jy = float(rng.uniform(-0.18, 0.18))
            # Keep n12 clearly inside the left two-thirds near the right-third border
            x = xs[c] + jx
            y = ys[r] + jy
            rx = float(rng.uniform(0.42, 0.54))
            ry = float(rng.uniform(0.36, 0.48))
            ang = float(rng.uniform(-0.45, 0.45))
            # Subtle irregular oval Fourier coefficients
            f2 = float(rng.uniform(-0.07, 0.07))
            f3 = float(rng.uniform(-0.05, 0.05))
            p2 = float(rng.uniform(0, TAU))
            p3 = float(rng.uniform(0, TAU))
            specs.append(dict(idx=idx, pos=np.array([x, y, 0.0]), rx=rx, ry=ry,
                              ang=ang, f2=f2, f3=f3, p2=p2, p3=p3, seed=seed * 100 + idx))
    return specs

NUC_SPECS = _make_nucleus_specs(seed=7)
KO_NUC_SPECS = _make_nucleus_specs(seed=29, x_range=(-5.45, -0.55), y_range=(-2.25, 0.95))
KO_FAIL_IDX = [2, 4, 9]

# ---------------------------------------------------------------------------
# Raster helpers (plate loading, cropping, grainy soft-edged nuclei)
# ---------------------------------------------------------------------------
_IMG_CACHE = {}

def _load_rgba(name):
    if name not in _IMG_CACHE:
        im = Image.open(MEDIA_DIR / name).convert("RGBA")
        _IMG_CACHE[name] = np.array(im, dtype=np.uint8)
    return _IMG_CACHE[name]

def make_plate(name, opacity=1.0, z=-5):
    arr = _load_rgba(name).copy()
    if opacity < 1.0:
        arr[:, :, 3] = (arr[:, :, 3].astype(np.float32) * opacity).astype(np.uint8)
    img = ImageMobject(arr)
    img.set_width(config.frame_width)
    img.set_height(config.frame_height)
    img.move_to(ORIGIN)
    img.set_z_index(z)
    img.layout_ok = True
    return img

def make_plate_crop(name, frac_x1=0.64, opacity=1.0, z=-4):
    """Crop the left fraction of a plate so framed panels line up cleanly."""
    arr = _load_rgba(name)
    w = int(arr.shape[1] * frac_x1)
    crop = arr[:, :w, :].copy()
    if opacity < 1.0:
        crop[:, :, 3] = (crop[:, :, 3].astype(np.float32) * opacity).astype(np.uint8)
    img = ImageMobject(crop)
    img.set_z_index(z)
    img.layout_ok = True
    return img

def _hex_to_rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], dtype=np.float32)

def _grainy_oval_rgba(spec, color_hex, size_px=128, peak_alpha=0.88, fill_scale=1.0,
                       edge_softness=0.22, outline_only=False, grain_amt=0.20,
                       inner_bright=1.0):
    """Procedural soft-edged, slightly irregular, grainy microscopy oval."""
    rng = np.random.default_rng(spec["seed"] + int(peak_alpha * 1000) + (77 if outline_only else 0))
    yy, xx = np.mgrid[-1.0:1.0:complex(size_px), -1.0:1.0:complex(size_px)]
    # Rotate into oval frame
    ca, sa = np.cos(spec["ang"]), np.sin(spec["ang"])
    xr = xx * ca + yy * sa
    yr = -xx * sa + yy * ca
    # Normalize ellipse axes so aspect matches rx/ry
    ar = spec["ry"] / max(spec["rx"], 1e-4)
    u = xr / (0.78 * fill_scale)
    v = yr / (0.78 * ar * fill_scale)
    theta = np.arctan2(v, u)
    rmod = 1.0 + spec["f2"] * np.cos(2 * theta + spec["p2"]) + spec["f3"] * np.cos(3 * theta + spec["p3"])
    r = np.sqrt(u * u + v * v) / np.maximum(rmod, 0.5)

    # Smooth low-frequency grain via simple box-smoothed noise
    noise = rng.normal(0.0, 1.0, (size_px // 4, size_px // 4))
    n_img = Image.fromarray(np.clip((noise * 0.5 + 0.5) * 255, 0, 255).astype(np.uint8))
    n_up = np.array(n_img.resize((size_px, size_px), Image.BICUBIC), dtype=np.float32) / 255.0 - 0.5
    fine = rng.normal(0.0, 0.14, (size_px, size_px))
    grain = np.clip(1.0 + grain_amt * (1.8 * n_up + fine), 0.45, 1.35)

    if outline_only:
        ring = np.exp(-((r - 0.96) / 0.09) ** 2)
        alpha = np.clip(ring * peak_alpha, 0.0, 1.0)
        rgb = _hex_to_rgb(color_hex)
        out = np.zeros((size_px, size_px, 4), dtype=np.uint8)
        out[:, :, :3] = np.clip(rgb, 0, 255).astype(np.uint8)
        out[:, :, 3] = (alpha * 255).astype(np.uint8)
        return out

    # Bright center fading softly to edge
    core = np.clip(1.0 - (r ** 2.1), 0.0, 1.0)
    edge = np.clip((1.05 - r) / edge_softness, 0.0, 1.0)
    edge = edge * edge * (3 - 2 * edge)
    alpha = np.clip(edge * (0.55 + 0.45 * core) * grain * peak_alpha, 0.0, 1.0)

    rgb = _hex_to_rgb(color_hex) * (0.72 + 0.42 * core * inner_bright)[:, :, None] * grain[:, :, None]
    out = np.zeros((size_px, size_px, 4), dtype=np.uint8)
    out[:, :, :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    out[:, :, 3] = (alpha * 255).astype(np.uint8)
    return out

def build_nucleus_img(spec, color_hex=NUC_BLUE, peak_alpha=0.88, fill_scale=1.0,
                      outline_only=False, grain_amt=0.22, z=1):
    arr = _grainy_oval_rgba(spec, color_hex, size_px=128, peak_alpha=peak_alpha,
                            fill_scale=fill_scale, outline_only=outline_only,
                            grain_amt=grain_amt)
    img = ImageMobject(arr)
    # Match physical scene width (diameter ~2.56 * rx accounts for 0.78 fill in [-1,1])
    w = (2.0 / 0.78) * spec["rx"]
    img.set_width(w)
    img.move_to(spec["pos"])
    img.set_z_index(z)
    img.layout_ok = True
    return img

def build_oval_outline(spec, color=TEXT, stroke_width=2.5, scale=1.0, dashed=False):
    pts = []
    for t in np.linspace(0, TAU, 48, endpoint=False):
        rmod = 1.0 + spec["f2"] * np.cos(2 * t + spec["p2"]) + spec["f3"] * np.cos(3 * t + spec["p3"])
        ux = np.cos(t) * rmod * spec["rx"] * scale
        uy = np.sin(t) * rmod * spec["ry"] * scale
        ca, sa = np.cos(spec["ang"]), np.sin(spec["ang"])
        x = spec["pos"][0] + ux * ca - uy * sa
        y = spec["pos"][1] + ux * sa + uy * ca
        pts.append(np.array([x, y, 0.0]))
    poly = Polygon(*pts, stroke_color=color, stroke_width=stroke_width, fill_opacity=0)
    if dashed:
        return DashedVMobject(poly, num_dashes=18)
    return poly

def build_field_layers(specs=NUC_SPECS, pos_idx=POS_IDX, include_haze_tint=True,
                       blue_alpha=0.86, green_mult=1.0):
    """Return (blues, greens, haze_tint) as Groups of ImageMobjects."""
    blues = Group(*[build_nucleus_img(sp, NUC_BLUE, peak_alpha=blue_alpha, z=1) for sp in specs])
    greens = {}
    for i in pos_idx:
        s = POS_STRENGTH.get(i, 0.78) * green_mult
        g = build_nucleus_img(specs[i], TAG_GREEN, peak_alpha=min(0.95, 0.88 * s),
                              fill_scale=0.84, grain_amt=0.26, z=2)
        greens[i] = g
    haze_tint = None
    if include_haze_tint and HAZE_ONLY_IDX < len(specs):
        # Strictly haze-luminance faint green tint on n12 (never bright!)
        haze_tint = build_nucleus_img(specs[HAZE_ONLY_IDX], "#445A4A",
                                      peak_alpha=0.18, fill_scale=0.82,
                                      grain_amt=0.22, z=2)
    return blues, greens, haze_tint

# ---------------------------------------------------------------------------
# Level Badge (consistent size & place in every spoken scene after title/pause)
# Inside x -6.4 to -3.5, y 1.75 to 3.55
# ---------------------------------------------------------------------------
def level_badge(level_index):
    bx = -6.08
    y_bot = 2.24
    spacing = 0.34
    half = 0.19
    n = 4
    top_y = y_bot + (n - 1) * spacing

    rails = VGroup(
        Line([bx - half, y_bot - 0.10, 0], [bx - half, top_y + 0.12, 0], color=TEXT, stroke_width=2.6),
        Line([bx + half, y_bot - 0.10, 0], [bx + half, top_y + 0.12, 0], color=TEXT, stroke_width=2.6),
    )
    rungs = VGroup(*[
        Line([bx - half, y_bot + i * spacing, 0], [bx + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=3.2)
        for i in range(n)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line([bx - half * 0.85, y_bot + level_index * spacing, 0],
                [bx + half * 0.85, y_bot + level_index * spacing, 0],
                color=GOLD, stroke_width=4.5)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hx = hex_mascot(0.26)
    hx.move_to([bx, y_bot + level_index * spacing + hx.height / 2 + 0.02, 0])
    hx.layout_ok = True

    lbl = T(LEVELS[level_index], size=32, color=GOLD, weight=BOLD)
    lbl.move_to([bx + half + 0.16, y_bot + (n - 1) * spacing * 0.5, 0], aligned_edge=LEFT)

    # Dark rounded slate backing so the badge stays crisp on light tissue plates
    pill_w = 3.22
    pill_h = 1.38
    pill = RoundedRectangle(corner_radius=0.14, width=pill_w, height=pill_h,
                            fill_color=BG, fill_opacity=0.88,
                            stroke_color=PROT_GRAY, stroke_width=1.0, stroke_opacity=0.35)
    pill.move_to([bx - half + pill_w / 2 - 0.12, 2.79, 0])
    pill.layout_ok = True

    g = VGroup(pill, rails, rungs, gold, hx, lbl)
    g.bx, g.y_bot, g.spacing, g.half = bx, y_bot, spacing, half
    g.pill, g.gold, g.hex, g.label = pill, gold, hx, lbl
    g.level_index = level_index
    g.set_z_index(10)
    return g

def hop_badge(scene, badge, new_idx, run_time=0.6):
    y_new = badge.y_bot + new_idx * badge.spacing
    new_lbl = T(LEVELS[new_idx], size=32, color=GOLD, weight=BOLD)
    new_lbl.move_to([badge.bx + badge.half + 0.16, badge.y_bot + 1.5 * badge.spacing, 0], aligned_edge=LEFT)
    new_lbl.set_z_index(11)

    old_lbl = badge.label
    badge.remove(old_lbl)
    stand_new = np.array([badge.bx, y_new + badge.hex.height / 2 + 0.02, 0])
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(stand_new),
        badge.gold.animate.move_to([badge.bx, y_new, 0]),
        swap(old_lbl, new_lbl, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_lbl
    badge.level_index = new_idx
    badge.add(new_lbl)
    scene.play(badge.animate.scale(1.08, about_point=badge.get_center()),
               rate_func=there_and_back, run_time=0.20)

# ---------------------------------------------------------------------------
# Code-drawn biological shapes (no molecular structures!)
# ---------------------------------------------------------------------------
def notched_target(radius=0.22, fill_color=PROT_GRAY, stroke_color=PROT_GRAY,
                   stroke_width=2.5, fill_opacity=0.85, angle=0.0):
    """Rounded protein blob with a clean V-shaped notch on its right side."""
    pts = []
    for t in np.linspace(0.32, TAU - 0.32, 24):
        pts.append(np.array([np.cos(t) * radius, np.sin(t) * radius, 0.0]))
    # V-notch cut inward
    pts.append(np.array([radius * 0.35, 0.0, 0.0]))
    poly = Polygon(*pts, fill_color=fill_color, fill_opacity=fill_opacity,
                   stroke_color=stroke_color, stroke_width=stroke_width)
    if angle != 0.0:
        poly.rotate(angle)
    return poly

def antibody_y(scale=0.52, color=PRIMARY_GOLD, tag_color=None, show_key_tooth=False,
               stroke_width=5.5):
    """Schematic Y-shaped antibody. Stem points DOWN, arms point UP."""
    stem = Line([0, -0.55 * scale, 0], [0, 0.08 * scale, 0], color=color, stroke_width=stroke_width)
    arm_l = Line([0, 0.08 * scale, 0], [-0.42 * scale, 0.56 * scale, 0], color=color, stroke_width=stroke_width)
    arm_r = Line([0, 0.08 * scale, 0], [0.42 * scale, 0.56 * scale, 0], color=color, stroke_width=stroke_width)
    for m in (stem, arm_l, arm_r):
        m.set_cap_style(CapStyleType.ROUND)
    g = VGroup(stem, arm_l, arm_r)
    g.stem = stem
    g.arm_l = arm_l
    g.arm_r = arm_r
    g.tooth = None
    if show_key_tooth:
        tip = arm_r.get_end()
        t1 = tip + np.array([0.08 * scale, 0.14 * scale, 0])
        t2 = tip + np.array([0.20 * scale, 0.02 * scale, 0])
        tooth = Polygon(tip, t1, t2, fill_color=color, fill_opacity=0.85,
                        stroke_color=color, stroke_width=1.5)
        g.add(tooth)
        g.tooth = tooth
    g.tag = None
    if tag_color is not None:
        bead = Dot([0, -0.64 * scale, 0], radius=0.14 * scale, color=tag_color,
                   stroke_color=TEXT, stroke_width=1.2)
        g.add(bead)
        g.tag = bead
    return g

def lit_glow(point, radius=0.32, color=TAG_GREEN, opacity=0.45):
    g = VGroup(
        Dot(point, radius=radius, color=color).set_opacity(opacity * 0.28),
        Dot(point, radius=radius * 0.65, color=color).set_opacity(opacity * 0.52),
        Dot(point, radius=radius * 0.36, color=color).set_opacity(opacity),
    )
    for d in g:
        d.layout_ok = True
    return g

def bracket_mark(center, w=0.55, h=0.55, color=TEXT, stroke_width=2.6):
    """Square corner brackets around a small patch or nucleus."""
    cx, cy = center[0], center[1]
    hw, hh = w / 2, h / 2
    l = min(w, h) * 0.28
    segs = [
        ([cx - hw, cy + hh - l, 0], [cx - hw, cy + hh, 0], [cx - hw + l, cy + hh, 0]),
        ([cx + hw - l, cy + hh, 0], [cx + hw, cy + hh, 0], [cx + hw, cy + hh - l, 0]),
        ([cx - hw, cy - hh + l, 0], [cx - hw, cy - hh, 0], [cx - hw + l, cy - hh, 0]),
        ([cx + hw - l, cy - hh, 0], [cx + hw, cy - hh, 0], [cx + hw, cy - hh + l, 0]),
    ]
    g = VGroup(*[VMobject(stroke_color=color, stroke_width=stroke_width).set_points_as_corners(s) for s in segs])
    g.layout_ok = True
    return g

def build_magnifier_proteins(center, radius, seed=11):
    """30 gray protein shapes + 5 notched target shapes inside a magnifier circle."""
    rng = np.random.default_rng(seed)
    # Deterministic positions for the 5 notched targets (spread nicely inside circle)
    target_offsets = [
        (-0.52, 0.34, 0.2),
        (0.46, 0.44, -0.5),
        (0.05, -0.05, 0.0),
        (-0.48, -0.44, 0.7),
        (0.48, -0.36, -0.2),
    ]
    targets = VGroup()
    t_positions = []
    for ox, oy, ang in target_offsets:
        p = center + np.array([ox * radius * 0.9, oy * radius * 0.9, 0.0])
        t_positions.append(p)
        targets.add(notched_target(radius=0.19, fill_color=PROT_GRAY, stroke_color=PROT_GRAY,
                                   fill_opacity=0.82, angle=ang).move_to(p))
    # 30 gray non-target shapes (avoiding overlap with targets)
    others = VGroup()
    count = 0
    tries = 0
    while count < 30 and tries < 600:
        tries += 1
        rr = np.sqrt(rng.uniform(0.06, 0.80)) * radius
        th = rng.uniform(0, TAU)
        p = center + np.array([rr * np.cos(th), rr * np.sin(th), 0.0])
        if any(np.linalg.norm(p - tp) < 0.40 for tp in t_positions):
            continue
        if any(np.linalg.norm(p - q.get_center()) < 0.26 for q in others):
            continue
        kind = count % 3
        sz = float(rng.uniform(0.075, 0.115))
        if kind == 0:
            s = Circle(radius=sz, fill_color=PROT_GRAY, fill_opacity=0.68, stroke_width=0)
        elif kind == 1:
            s = Triangle(fill_color=PROT_GRAY, fill_opacity=0.68, stroke_width=0).scale(sz * 1.15).rotate(rng.uniform(0, TAU))
        else:
            s = Square(side_length=sz * 1.7, fill_color=PROT_GRAY, fill_opacity=0.68, stroke_width=0).rotate(rng.uniform(0, TAU))
        s.move_to(p)
        s.layout_ok = True
        others.add(s)
        count += 1
    return others, targets

def make_wash_bar(center, radius, color="#8ED6FF"):
    bar = Rectangle(width=0.55, height=radius * 2.02, fill_color=color, fill_opacity=0.22,
                    stroke_color=color, stroke_width=1.5, stroke_opacity=0.45)
    bar.move_to(center + LEFT * (radius + 0.1))
    bar.layout_ok = True
    return bar

def check_mark(size=0.32, color=TEXT):
    p1 = np.array([-0.45 * size, 0.0, 0.0])
    p2 = np.array([-0.10 * size, -0.35 * size, 0.0])
    p3 = np.array([0.48 * size, 0.35 * size, 0.0])
    m = VMobject(stroke_color=color, stroke_width=4.0).set_points_as_corners([p1, p2, p3])
    m.set_cap_style(CapStyleType.ROUND)
    m.joint_type = LineJointType.ROUND
    return m

def make_framed_slice(plate_name, specs, pos_idx, frame_center, panel_w=5.5,
                      border_color=TEXT, green_on=True, brown_on=False,
                      blue_on=True, haze_tint_on=False, green_mult=1.0,
                      label_top=None, label_top_color=TEXT, z=0):
    """Build a framed cropped tissue panel with exact nucleus coordinates mapped inside."""
    arr = _load_rgba(plate_name)
    frac_x = 0.62
    crop_w = int(arr.shape[1] * frac_x)
    crop = arr[:, :crop_w, :]
    img = ImageMobject(crop)
    aspect = crop.shape[0] / crop.shape[1]
    panel_h = panel_w * aspect
    img.set_width(panel_w)
    img.set_height(panel_h)
    img.move_to(frame_center)
    img.set_z_index(z)
    img.layout_ok = True

    # Map full-frame left-two-thirds coordinates into cropped panel coords
    full_w = config.frame_width
    full_h = config.frame_height
    crop_scene_left = -full_w / 2
    crop_scene_w = full_w * frac_x

    def map_pos(p):
        u = (p[0] - crop_scene_left) / crop_scene_w
        v = (p[1] + full_h / 2) / full_h
        return np.array([
            frame_center[0] - panel_w / 2 + u * panel_w,
            frame_center[1] - panel_h / 2 + v * panel_h,
            0.0,
        ])

    scale_f = panel_w / crop_scene_w
    grp = Group(img)
    blues = Group()
    greens = Group()
    browns = Group()
    outlines = VGroup()

    for sp in specs:
        msp = dict(sp)
        msp["pos"] = map_pos(sp["pos"])
        msp["rx"] = sp["rx"] * scale_f
        msp["ry"] = sp["ry"] * scale_f
        if blue_on:
            b = build_nucleus_img(msp, NUC_BLUE, peak_alpha=0.86, z=z + 1)
            blues.add(b)
            grp.add(b)
        else:
            o = build_oval_outline(msp, color=PROT_GRAY, stroke_width=1.6, scale=0.98)
            o.set_stroke(opacity=0.55)
            o.set_z_index(z + 1)
            o.layout_ok = True
            outlines.add(o)
            grp.add(o)
        if green_on and sp["idx"] in pos_idx:
            st = POS_STRENGTH.get(sp["idx"], 0.78) * green_mult
            g = build_nucleus_img(msp, TAG_GREEN, peak_alpha=min(0.95, 0.88 * st),
                                  fill_scale=0.84, grain_amt=0.26, z=z + 2)
            greens.add(g)
            grp.add(g)
        if brown_on and sp["idx"] in pos_idx:
            st = POS_STRENGTH.get(sp["idx"], 0.78)
            br = build_nucleus_img(msp, ENZYME_BROWN, peak_alpha=min(0.92, 0.85 * st),
                                   fill_scale=0.86, grain_amt=0.26, z=z + 2)
            browns.add(br)
            grp.add(br)
        if haze_tint_on and sp["idx"] == HAZE_ONLY_IDX:
            ht = build_nucleus_img(msp, "#445A4A", peak_alpha=0.18,
                                   fill_scale=0.82, grain_amt=0.22, z=z + 2)
            grp.add(ht)

    frame = Rectangle(width=panel_w, height=panel_h, stroke_color=border_color,
                      stroke_width=3.0, fill_opacity=0).move_to(frame_center)
    frame.set_z_index(z + 3)
    frame.layout_ok = True
    grp.add(frame)

    top_lbl = None
    if label_top:
        top_lbl = T(label_top, size=28, color=label_top_color, weight=BOLD)
        top_lbl.next_to(frame, UP, buff=0.16)
        top_lbl.set_z_index(z + 4)
        grp.add(top_lbl)

    grp.img = img
    grp.frame = frame
    grp.blues = blues
    grp.greens = greens
    grp.browns = browns
    grp.outlines = outlines
    grp.top_lbl = top_lbl
    grp.map_pos = map_pos
    grp.scale_f = scale_f
    grp.panel_w = panel_w
    grp.panel_h = panel_h
    return grp


# ===========================================================================
# S00: Grade 7 Hook (no level badge per TASK.md ladder override)
# ===========================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        plate = make_plate("plate_slide.png")
        self.add(plate)

        # 0-2 s: slow camera push-in (< 10% scale)
        self.play(plate.animate.scale(1.07, about_point=np.array([-1.8, 0.2, 0.0])),
                  run_time=1.8, rate_func=smooth)

        center = np.array([4.15, 0.25, 0.0])
        rad = 1.85
        circ_bg = Circle(radius=rad, fill_color=BG, fill_opacity=0.92,
                         stroke_color=TEXT, stroke_width=3.0).move_to(center)
        circ_bg.layout_ok = True
        anchor = np.array([-1.65, 0.2, 0.0])
        dot_a = Dot(anchor, radius=0.07, color=TEXT)
        dot_a.layout_ok = True
        leader_end = center + np.array([-rad, -0.02, 0.0])
        leader = Line(anchor, leader_end, color=TEXT, stroke_width=2.2)
        leader.layout_ok = True

        others, targets = build_magnifier_proteins(center, rad, seed=11)

        self.at("thousands of different proteins")
        self.play(Create(leader), FadeIn(dot_a), Create(circ_bg), run_time=0.55)
        # Quick waves of gray proteins populating
        w1 = others[:12]
        w2 = others[12:22]
        w3 = others[22:]
        self.play(LaggedStart(*[FadeIn(m, scale=0.4) for m in w1], lag_ratio=0.06),
                  run_time=0.65)
        self.play(LaggedStart(*[FadeIn(m, scale=0.4) for m in w2], lag_ratio=0.06),
                  LaggedStart(*[FadeIn(t, scale=0.5) for t in targets], lag_ratio=0.1),
                  run_time=0.75)
        self.play(LaggedStart(*[FadeIn(m, scale=0.4) for m in w3], lag_ratio=0.06),
                  run_time=0.55)

        self.at("just one")
        outlines = [t.copy().set_fill(opacity=0).set_stroke(TARGET_MAG, width=3.8) for t in targets]
        lbl = T("one protein", size=30, color=TARGET_MAG, weight=BOLD)
        lbl.next_to(circ_bg, DOWN, buff=0.28)
        self.play(*[Create(o) for o in outlines], FadeIn(lbl, shift=UP * 0.1), run_time=0.65)

        self.at("where")
        q_chip = chip("?", color=TEXT, size=30, pad=0.16)
        q_chip.next_to(lbl, RIGHT, buff=0.22)
        if q_chip.get_right()[0] > 6.3:
            lbl.shift(LEFT * 0.45)
            q_chip.next_to(lbl, RIGHT, buff=0.22)
        self.play(FadeIn(q_chip, scale=0.6), run_time=0.35)

        self.finish()


# ===========================================================================
# S01: Title Card
# ===========================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Immunohistochemistry, From Tagged Keys to Controls"


# ===========================================================================
# S02: Grade 7 — Antibody key & tag + rinse
# ===========================================================================
class S02G7Key(SpokenScene):
    def construct(self):
        plate = make_plate("plate_tissue.png")
        badge = level_badge(0)
        self.add(plate, badge)

        center = np.array([4.15, -0.05, 0.0])
        rad = 2.02
        circ_bg = Circle(radius=rad, fill_color=BG, fill_opacity=0.92,
                         stroke_color=TEXT, stroke_width=3.0).move_to(center)
        circ_bg.layout_ok = True
        anchor = np.array([-1.45, 0.1, 0.0])
        dot_a = Dot(anchor, radius=0.07, color=TEXT)
        dot_a.layout_ok = True
        leader = Line(anchor, center + LEFT * rad, color=TEXT, stroke_width=2.2)
        leader.layout_ok = True

        others, targets = build_magnifier_proteins(center, rad, seed=11)
        for t in targets:
            t.set_stroke(TARGET_MAG, width=3.2)

        self.add(leader, dot_a, circ_bg, others, targets)

        self.at("immunohistochemistry")
        ihc_lbl = T("immunohistochemistry (IHC)", size=28, color=TEXT, weight=BOLD)
        ihc_lbl.move_to([4.15, center[1] + rad + 0.36, 0])
        if ihc_lbl.get_right()[0] > 6.3:
            ihc_lbl.shift(LEFT * (ihc_lbl.get_right()[0] - 6.3))
        self.play(FadeIn(ihc_lbl, shift=DOWN * 0.1), run_time=0.55)
        self.play(targets.animate.scale(1.04, about_point=center), rate_func=there_and_back, run_time=0.8)

        self.at("an antibody")
        # Target notch directions (angle of each notched target in build_magnifier_proteins)
        target_angles = {0: 0.2, 1: -0.5, 2: 0.0, 3: 0.7, 4: -0.2}

        def _dock_antibody_to_notch(ab, target_mob, ang, use_arm="r", depth_frac=0.46):
            """Rotate ab so one antigen-binding arm tip seats directly inside the target's notch."""
            u_out = np.array([np.cos(ang), np.sin(ang), 0.0])
            notch_pt = target_mob.get_center() + u_out * (0.19 * depth_frac)
            arm = ab.arm_r if use_arm == "r" else ab.arm_l
            arm_vec = arm.get_end() - arm.get_start()
            phi_arm = np.arctan2(arm_vec[1], arm_vec[0])
            # Point the arm inward along -u_out so the antibody body stays outside the target
            rot = (ang + PI) - phi_arm
            ab.rotate(rot)
            ab.shift(notch_pt - arm.get_end())
            return ab

        ab1 = antibody_y(scale=0.58, color=PRIMARY_GOLD, tag_color=None, show_key_tooth=False)
        ab1.move_to(center + np.array([-1.35, -0.95, 0]))
        ab_lbl = T("antibody", size=28, color=PRIMARY_GOLD, weight=BOLD)
        ab_lbl.move_to([center[0], center[1] - rad - 0.36, 0])
        self.play(FadeIn(ab1, shift=RIGHT * 0.2), FadeIn(ab_lbl, shift=UP * 0.1), run_time=0.6)
        self.play(ab1.animate.shift(RIGHT * 0.45 + UP * 0.35), run_time=1.0, rate_func=smooth)

        self.at("key cut to fit")
        # Show key tooth briefly on arm tip
        ab1_tooth = antibody_y(scale=0.58, color=PRIMARY_GOLD, tag_color=None, show_key_tooth=True)
        ab1_tooth.move_to(ab1.get_center())
        self.play(Transform(ab1, ab1_tooth), run_time=0.35)
        # Brush past a gray triangle
        tri_p = others[1].get_center()
        self.play(ab1.animate.move_to(tri_p + DOWN * 0.25), run_time=0.45)
        # Dock onto target index 2 (center notched shape): arm tip seated directly in the notch
        ab1_docked = antibody_y(scale=0.52, color=PRIMARY_GOLD, tag_color=None, show_key_tooth=False)
        _dock_antibody_to_notch(ab1_docked, targets[2], target_angles[2], use_arm="r")
        self.play(Transform(ab1, ab1_docked), run_time=0.55)
        notch2_pt = targets[2].get_center() + np.array([0.19 * 0.46, 0.0, 0.0])
        click = Circle(radius=0.22, stroke_color=PRIMARY_GOLD, stroke_width=3.5).move_to(notch2_pt)
        click.layout_ok = True
        self.play(Create(click), run_time=0.2)
        self.play(FadeOut(click), run_time=0.25)

        self.at("tiny lantern")
        stem_out1 = ab1_docked.stem.get_start() - ab1_docked.stem.get_end()
        stem_out1 = stem_out1 / np.linalg.norm(stem_out1)
        tag1 = Dot(ab1_docked.stem.get_start() + stem_out1 * 0.085, radius=0.095, color=TAG_OLIVE,
                   stroke_color=TEXT, stroke_width=1.4)
        self.play(FadeIn(tag1, scale=0.4), run_time=0.4)

        self.at("called a tag")
        tag_lbl = T("tag", size=24, color=TEXT)
        tag_lbl.next_to(tag1, RIGHT, buff=0.14)
        self.play(FadeIn(tag_lbl), run_time=0.3)

        # Flood more gold antibodies with dull olive tags: 3 more dock (total 4/5), 4 float loose
        docked_extra = []
        docked_tags = [tag1]
        dock_arm_choice = {0: "l", 1: "l", 3: "l"}
        for idx in (0, 1, 3):  # leave target[4] bare!
            ab = antibody_y(scale=0.48, color=PRIMARY_GOLD, tag_color=TAG_OLIVE)
            _dock_antibody_to_notch(ab, targets[idx], target_angles[idx], use_arm=dock_arm_choice[idx])
            docked_extra.append(ab)
            docked_tags.append(ab.tag)

        loose_abs = []
        loose_offsets = [(-1.05, 0.85), (0.85, 0.95), (-0.85, -1.05), (0.15, -1.15)]
        for ox, oy in loose_offsets:
            ab = antibody_y(scale=0.48, color=PRIMARY_GOLD, tag_color=TAG_OLIVE)
            ab.rotate(0.4 if ox > 0 else -0.5)
            ab.move_to(center + np.array([ox, oy, 0]))
            loose_abs.append(ab)

        self.play(
            FadeOut(tag_lbl),
            LaggedStart(*[FadeIn(a, scale=0.6) for a in docked_extra + loose_abs], lag_ratio=0.08),
            run_time=1.0,
        )

        self.at("rinse away")
        # Soft curved liquid wash clipped mathematically inside the circular magnifier
        r_in = rad - 0.04
        wash_t = ValueTracker(-1.0)

        def _build_wash_s02():
            u = wash_t.get_value()
            cx, cy = center[0], center[1]
            xc = cx + u * (r_in + 0.55)
            bw = 1.05
            n_s = 14
            wg = VGroup()
            for i in range(n_s):
                f0, f1 = i / n_s, (i + 1) / n_s
                x0 = xc - bw * 0.5 + f0 * bw
                x1 = xc - bw * 0.5 + f1 * bw
                dx0, dx1 = x0 - cx, x1 - cx
                if abs(dx0) >= r_in and abs(dx1) >= r_in:
                    continue
                dx0c, dx1c = np.clip(dx0, -r_in, r_in), np.clip(dx1, -r_in, r_in)
                x0c, x1c = cx + dx0c, cx + dx1c
                if x1c - x0c < 1e-4:
                    continue
                h0 = np.sqrt(max(0.0, r_in * r_in - dx0c * dx0c))
                h1 = np.sqrt(max(0.0, r_in * r_in - dx1c * dx1c))
                fm = 0.5 * (f0 + f1)
                alpha = 0.34 * (np.sin(np.pi * fm) ** 1.2) * (0.65 + 0.55 * fm)
                p = Polygon([x0c, cy - h0, 0], [x1c, cy - h1, 0], [x1c, cy + h1, 0], [x0c, cy + h0, 0],
                            fill_color="#78C8FF", fill_opacity=alpha, stroke_width=0)
                p.layout_ok = True
                wg.add(p)
            mx = xc + bw * 0.30
            if abs(mx - cx) < r_in:
                mh = np.sqrt(max(0.0, r_in * r_in - (mx - cx) ** 2))
                if mh > 0.08:
                    pts = []
                    for s in np.linspace(-1.0, 1.0, 17):
                        wy = cy + s * mh
                        d_lim = np.sqrt(max(0.0, r_in * r_in - (wy - cy) ** 2))
                        wx = np.clip(mx + 0.14 * np.sin(s * 2.4 + u * 5.0) * (1.0 - s * s), cx - d_lim, cx + d_lim)
                        pts.append([wx, wy, 0])
                    wv = VMobject(stroke_color="#B8E6FF", stroke_width=2.6, stroke_opacity=0.58)
                    wv.set_points_smoothly(pts)
                    wv.layout_ok = True
                    wg.add(wv)
            return wg

        wash = always_redraw(_build_wash_s02)
        wash.layout_ok = True
        self.add(wash)
        self.play(
            wash_t.animate.set_value(1.0),
            *[a.animate.shift(RIGHT * 1.9).set_opacity(0.0) for a in loose_abs],
            run_time=1.25,
            rate_func=linear,
        )
        wash.clear_updaters()
        self.remove(wash, *loose_abs)

        self.at("lanterns left behind")
        # Dim background proteins and light ONLY the 4 retained tags bright green
        glows = VGroup(*[lit_glow(tg.get_center(), radius=0.34, color=TAG_GREEN, opacity=0.75) for tg in docked_tags])
        cell_glow = lit_glow(anchor, radius=0.55, color=TAG_GREEN, opacity=0.45)
        st_tag = scope_tag("schematic")
        self.play(
            others.animate.set_opacity(0.28),
            *[tg.animate.set_color(TAG_GREEN) for tg in docked_tags],
            FadeIn(glows),
            FadeIn(cell_glow),
            FadeIn(st_tag),
            run_time=0.9,
        )
        self.finish()


# ===========================================================================
# S03: High school — Fixation & permeabilization
# ===========================================================================
class S03HsPrep(SpokenScene):
    def construct(self):
        plate = make_plate("plate_tissue.png")
        badge = level_badge(0)  # start on Grade 7 so hop is visible
        self.add(plate, badge)

        center = np.array([4.15, -0.05, 0.0])
        rad = 2.02
        circ_bg = Circle(radius=rad, fill_color=BG, fill_opacity=0.92,
                         stroke_color=TEXT, stroke_width=3.0).move_to(center)
        circ_bg.layout_ok = True

        # Curved gray membrane across top of the cell interior (4 segments with 3 seams;
        # middle gap will open centered straight at PI/2 = x=center[0])
        mem_spec = [
            (2.18, 0.52, 2.44, 0.34),  # left
            (1.59, 0.56, 1.87, 0.22),  # left-mid
            (0.99, 0.56, 1.27, 0.22),  # right-mid
            (0.42, 0.54, 0.69, 0.34),  # right
        ]
        mem_center = center + np.array([0.0, -0.5, 0.0])
        mem_r = rad * 0.92
        mem_arcs = VGroup(*[
            Arc(radius=mem_r, start_angle=sa, angle=ang, arc_center=mem_center,
                color=PROT_GRAY, stroke_width=6.0)
            for sa, ang, _, _ in mem_spec
        ])
        for a in mem_arcs:
            a.layout_ok = True

        # Proteins inside the cell (below membrane arc)
        rng = np.random.default_rng(17)
        t_pos = [
            center + np.array([-0.68, -0.15, 0.0]),
            center + np.array([0.15, -0.55, 0.0]),
            center + np.array([0.78, -0.18, 0.0]),
        ]
        targets = VGroup(*[
            notched_target(radius=0.19, fill_color=PROT_GRAY, stroke_color=TARGET_MAG,
                           stroke_width=3.2, angle=a).move_to(p)
            for p, a in zip(t_pos, (0.15, -0.1, 0.35))
        ])

        p_offsets = [
            (-1.05, -0.55), (-0.42, -0.82), (0.58, -0.95), (-0.12, -0.12),
            (0.92, -0.68), (-0.75, -1.18), (0.18, -1.25), (0.55, 0.25),
            (-0.28, 0.32), (-1.15, 0.05), (0.98, 0.28), (-0.48, -0.45),
        ]
        others = VGroup()
        for i, (ox, oy) in enumerate(p_offsets):
            p = center + np.array([ox, oy, 0.0])
            s = Circle(radius=0.095, fill_color=PROT_GRAY, fill_opacity=0.72, stroke_width=0) if i % 2 == 0 else \
                Square(side_length=0.16, fill_color=PROT_GRAY, fill_opacity=0.72, stroke_width=0).rotate(0.4 * i)
            s.move_to(p)
            s.layout_ok = True
            others.add(s)

        all_prots = list(others) + list(targets)
        bases = [m.get_center().copy() for m in all_prots]
        phases = [float(rng.uniform(0, TAU)) for _ in all_prots]
        state = {"locked": False, "t": 0.0}

        def drift_updater(mob, dt):
            if state["locked"]:
                return
            state["t"] += dt
            for m, b, ph in zip(all_prots, bases, phases):
                m.move_to(b + np.array([
                    0.065 * np.sin(1.9 * state["t"] + ph),
                    0.055 * np.cos(1.6 * state["t"] + 1.3 * ph),
                    0.0,
                ]))

        drifter = Mobject()
        drifter.add_updater(drift_updater)

        st_tag = scope_tag("schematic")
        self.add(circ_bg, mem_arcs, others, targets, drifter, st_tag)

        self.at("first the slice")
        hop_badge(self, badge, 1, run_time=0.6)

        self.at("locks proteins")
        state["locked"] = True
        drifter.remove_updater(drift_updater)
        # Snap short gray cross-link ticks between neighboring proteins
        pairs = [(0, 1), (1, 6), (2, 4), (3, 11), (5, 1), (7, 10), (8, 3), (12, 11), (13, 2), (14, 7)]
        links = VGroup()
        for a_i, b_i in pairs:
            pa = all_prots[a_i].get_center()
            pb = all_prots[b_i].get_center()
            ln = Line(pa, pb, color=PROT_GRAY, stroke_width=2.0, stroke_opacity=0.65)
            ln.layout_ok = True
            links.add(ln)
        lbl = T("locked", size=28, color=TEXT, weight=BOLD)
        lbl.move_to([center[0], center[1] - rad - 0.36, 0])
        self.play(LaggedStart(*[Create(l) for l in links], lag_ratio=0.06),
                  FadeIn(lbl, shift=UP * 0.1), run_time=0.9)

        self.at("rinses cannot move them")
        r_in = rad - 0.04
        wash_t = ValueTracker(-1.0)

        def _build_wash_s03():
            u = wash_t.get_value()
            cx, cy = center[0], center[1]
            xc = cx + u * (r_in + 0.55)
            bw = 1.05
            n_s = 14
            wg = VGroup()
            for i in range(n_s):
                f0, f1 = i / n_s, (i + 1) / n_s
                x0 = xc - bw * 0.5 + f0 * bw
                x1 = xc - bw * 0.5 + f1 * bw
                dx0, dx1 = x0 - cx, x1 - cx
                if abs(dx0) >= r_in and abs(dx1) >= r_in:
                    continue
                dx0c, dx1c = np.clip(dx0, -r_in, r_in), np.clip(dx1, -r_in, r_in)
                x0c, x1c = cx + dx0c, cx + dx1c
                if x1c - x0c < 1e-4:
                    continue
                h0 = np.sqrt(max(0.0, r_in * r_in - dx0c * dx0c))
                h1 = np.sqrt(max(0.0, r_in * r_in - dx1c * dx1c))
                fm = 0.5 * (f0 + f1)
                alpha = 0.34 * (np.sin(np.pi * fm) ** 1.2) * (0.65 + 0.55 * fm)
                p = Polygon([x0c, cy - h0, 0], [x1c, cy - h1, 0], [x1c, cy + h1, 0], [x0c, cy + h0, 0],
                            fill_color="#78C8FF", fill_opacity=alpha, stroke_width=0)
                p.layout_ok = True
                wg.add(p)
            mx = xc + bw * 0.30
            if abs(mx - cx) < r_in:
                mh = np.sqrt(max(0.0, r_in * r_in - (mx - cx) ** 2))
                if mh > 0.08:
                    pts = []
                    for s in np.linspace(-1.0, 1.0, 17):
                        wy = cy + s * mh
                        d_lim = np.sqrt(max(0.0, r_in * r_in - (wy - cy) ** 2))
                        wx = np.clip(mx + 0.14 * np.sin(s * 2.4 + u * 5.0) * (1.0 - s * s), cx - d_lim, cx + d_lim)
                        pts.append([wx, wy, 0])
                    wv = VMobject(stroke_color="#B8E6FF", stroke_width=2.6, stroke_opacity=0.58)
                    wv.set_points_smoothly(pts)
                    wv.layout_ok = True
                    wg.add(wv)
            return wg

        wash = always_redraw(_build_wash_s03)
        wash.layout_ok = True
        self.add(wash)
        self.play(wash_t.animate.set_value(1.0), run_time=1.1, rate_func=linear)
        wash.clear_updaters()
        self.remove(wash)

        self.at("opens cell membranes")
        # Shorten membrane arc segments on the exact same circle radius to open 3 clear gaps;
        # the middle gap is centered at PI/2 (x = center[0]), directly along the antibody's path.
        open_arcs = [
            Arc(radius=mem_r, start_angle=mid - oang / 2, angle=oang, arc_center=mem_center,
                color=PROT_GRAY, stroke_width=6.0)
            for _, _, mid, oang in mem_spec
        ]
        for a in open_arcs:
            a.layout_ok = True
        lbl_open = T("membrane opened", size=28, color=TEXT, weight=BOLD)
        lbl_open.move_to(lbl.get_center())
        ab = antibody_y(scale=0.46, color=PRIMARY_GOLD, tag_color=None)
        ab.move_to(center + np.array([0.0, 1.60, 0.0]))
        self.play(
            *[Transform(mem_arcs[i], open_arcs[i]) for i in range(4)],
            swap(lbl, lbl_open, run_time=0.6),
            FadeIn(ab, shift=DOWN * 0.15),
            run_time=0.9,
        )
        # Slip straight down through the open middle gap (never touching a solid segment)
        self.play(ab.animate.move_to(center + np.array([0.0, 0.12, 0.0])), run_time=1.2, rate_func=smooth)
        self.finish()


# ===========================================================================
# S04: High school — Primary (untagged) + tagged secondaries amplify signal
# ===========================================================================
class S04HsLayers(SpokenScene):
    def construct(self):
        plate = make_plate("plate_tissue.png")
        badge = level_badge(1)
        self.add(plate, badge)

        center = np.array([4.15, -0.05, 0.0])
        rad = 2.02
        circ_bg = Circle(radius=rad, fill_color=BG, fill_opacity=0.92,
                         stroke_color=TEXT, stroke_width=3.0).move_to(center)
        circ_bg.layout_ok = True
        mem_spec = [
            (2.18, 0.52, 2.44, 0.34),
            (1.59, 0.56, 1.87, 0.22),
            (0.99, 0.56, 1.27, 0.22),
            (0.42, 0.54, 0.69, 0.34),
        ]
        mem_center = center + np.array([0.0, -0.5, 0.0])
        mem_r = rad * 0.92
        mem_arcs = VGroup(*[
            Arc(radius=mem_r, start_angle=mid - oang / 2, angle=oang, arc_center=mem_center,
                color=PROT_GRAY, stroke_width=6.0)
            for _, _, mid, oang in mem_spec
        ])
        for a in mem_arcs:
            a.layout_ok = True

        t_pos = [
            center + np.array([-0.68, -0.15, 0.0]),
            center + np.array([0.15, -0.55, 0.0]),
            center + np.array([0.78, -0.18, 0.0]),
        ]
        targets = VGroup(*[
            notched_target(radius=0.19, fill_color=PROT_GRAY, stroke_color=TARGET_MAG,
                           stroke_width=3.2, angle=a).move_to(p)
            for p, a in zip(t_pos, (0.15, -0.1, 0.35))
        ])
        p_offsets = [
            (-1.05, -0.55), (-0.42, -0.82), (0.58, -0.95), (-0.12, -0.12),
            (0.92, -0.68), (-0.75, -1.18), (0.18, -1.25), (0.55, 0.25),
            (-0.28, 0.32), (-1.15, 0.05), (0.98, 0.28), (-0.48, -0.45),
        ]
        others = VGroup(*[
            (Circle(radius=0.095, fill_color=PROT_GRAY, fill_opacity=0.65, stroke_width=0) if i % 2 == 0 else
             Square(side_length=0.16, fill_color=PROT_GRAY, fill_opacity=0.65, stroke_width=0).rotate(0.4 * i)).move_to(center + np.array([ox, oy, 0]))
            for i, (ox, oy) in enumerate(p_offsets)
        ])
        for o in others:
            o.layout_ok = True

        # Keep the gray cross-link fixation ticks from s03_hs_prep visible until "secondary antibodies"
        all_prots = list(others) + list(targets)
        pairs = [(0, 1), (1, 6), (2, 4), (3, 11), (5, 1), (7, 10), (8, 3), (12, 11), (13, 2), (14, 7)]
        links = VGroup()
        for a_i, b_i in pairs:
            ln = Line(all_prots[a_i].get_center(), all_prots[b_i].get_center(),
                      color=PROT_GRAY, stroke_width=2.0, stroke_opacity=0.65)
            ln.layout_ok = True
            links.add(ln)

        prim = antibody_y(scale=0.46, color=PRIMARY_GOLD, tag_color=None)
        prim.move_to(center + np.array([0.0, 0.12, 0.0]))
        st_tag = scope_tag("schematic")
        self.add(circ_bg, mem_arcs, links, others, targets, prim, st_tag)

        self.at("primary antibody")
        # Keep the middle magenta target FIXED at its s03_hs_prep position & orientation (t_pos[1], angle=-0.1).
        # Move and orient the gold primary so its left arm tip seats directly into that target's notch,
        # with its stem extending downward into the open lower region of the circle so all secondaries fit.
        t1_ang = -0.1
        u_out = np.array([np.cos(t1_ang), np.sin(t1_ang), 0.0])
        notch_pt = t_pos[1] + u_out * (0.19 * 0.46)
        branch_pt = notch_pt + np.array([0.30, 0.03, 0.0])
        stem_bot = branch_pt
        stem_top = branch_pt + np.array([0.0, -0.92, 0.0])
        prim_up_stem = Line(stem_bot, stem_top, color=PRIMARY_GOLD, stroke_width=6.0)
        prim_up_arm_l = Line(branch_pt, notch_pt, color=PRIMARY_GOLD, stroke_width=6.0)
        prim_up_arm_r = Line(branch_pt, branch_pt + np.array([0.24, 0.22, 0.0]), color=PRIMARY_GOLD, stroke_width=6.0)
        for m in (prim_up_stem, prim_up_arm_l, prim_up_arm_r):
            m.set_cap_style(CapStyleType.ROUND)
        prim_up = VGroup(prim_up_stem, prim_up_arm_l, prim_up_arm_r)
        prim_up.stem = prim_up_stem
        prim_up.arm_l = prim_up_arm_l
        prim_up.arm_r = prim_up_arm_r
        lbl_p = T("primary antibody", size=28, color=PRIMARY_GOLD, weight=BOLD)
        lbl_p.move_to([center[0], center[1] - rad - 0.36, 0])
        self.play(
            Transform(prim, prim_up),
            FadeIn(lbl_p, shift=UP * 0.1),
            run_time=0.85,
        )

        self.at("secondary antibodies")
        lbl_s = T("secondary antibody", size=28, color=SEC_SILVER, weight=BOLD)
        lbl_s.move_to(lbl_p.get_center())
        # Fade out gray cross-link ticks, gray proteins, and the 2 unbound targets
        self.play(
            FadeOut(links),
            FadeOut(others),
            FadeOut(targets[0]),
            FadeOut(targets[2]),
            swap(lbl_p, lbl_s, run_time=0.6),
            run_time=0.65,
        )

        # Build 3 well-spaced silver secondaries docked by ARM TIPS onto primary's stem
        # (all fitting comfortably inside the circle!)
        stem_props = [0.22, 0.56, 0.90]
        angles = [PI / 2, -PI / 2, PI / 2]
        secs = []
        for pr, ang in zip(stem_props, angles):
            sp = stem_bot + pr * (stem_top - stem_bot)
            s = antibody_y(scale=0.34, color=SEC_SILVER, tag_color=TAG_OLIVE, stroke_width=4.2)
            s.rotate(ang)
            tips_mid = 0.5 * (s.arm_l.get_end() + s.arm_r.get_end())
            s.shift(sp - tips_mid)
            secs.append(s)

        loose_s = antibody_y(scale=0.38, color=SEC_SILVER, tag_color=TAG_OLIVE, stroke_width=4.4)
        loose_s.rotate(0.55).move_to(center + np.array([-1.18, 0.72, 0.0]))

        for s in secs:
            start = s.get_center() + (RIGHT * 0.85 if s.get_x() > prim_up.get_x() else LEFT * 0.85)
            dest = s.get_center().copy()
            s.move_to(start)
            s._dest = dest

        self.play(
            LaggedStart(*[s.animate.move_to(s._dest) for s in secs], lag_ratio=0.22),
            FadeIn(loose_s, shift=RIGHT * 0.2),
            run_time=1.35,
        )

        self.at("primary's tail")
        # Soft curved liquid wash clipped strictly inside the circular magnifier
        r_in = rad - 0.04
        wash_t = ValueTracker(-1.0)

        def _build_wash_s04():
            u = wash_t.get_value()
            cx, cy = center[0], center[1]
            xc = cx + u * (r_in + 0.55)
            bw = 1.05
            n_s = 14
            wg = VGroup()
            for i in range(n_s):
                f0, f1 = i / n_s, (i + 1) / n_s
                x0 = xc - bw * 0.5 + f0 * bw
                x1 = xc - bw * 0.5 + f1 * bw
                dx0, dx1 = x0 - cx, x1 - cx
                if abs(dx0) >= r_in and abs(dx1) >= r_in:
                    continue
                dx0c, dx1c = np.clip(dx0, -r_in, r_in), np.clip(dx1, -r_in, r_in)
                x0c, x1c = cx + dx0c, cx + dx1c
                if x1c - x0c < 1e-4:
                    continue
                h0 = np.sqrt(max(0.0, r_in * r_in - dx0c * dx0c))
                h1 = np.sqrt(max(0.0, r_in * r_in - dx1c * dx1c))
                fm = 0.5 * (f0 + f1)
                alpha = 0.34 * (np.sin(np.pi * fm) ** 1.2) * (0.65 + 0.55 * fm)
                p = Polygon([x0c, cy - h0, 0], [x1c, cy - h1, 0], [x1c, cy + h1, 0], [x0c, cy + h0, 0],
                            fill_color="#78C8FF", fill_opacity=alpha, stroke_width=0)
                p.layout_ok = True
                wg.add(p)
            mx = xc + bw * 0.30
            if abs(mx - cx) < r_in:
                mh = np.sqrt(max(0.0, r_in * r_in - (mx - cx) ** 2))
                if mh > 0.08:
                    pts = []
                    for s in np.linspace(-1.0, 1.0, 17):
                        wy = cy + s * mh
                        d_lim = np.sqrt(max(0.0, r_in * r_in - (wy - cy) ** 2))
                        wx = np.clip(mx + 0.14 * np.sin(s * 2.4 + u * 5.0) * (1.0 - s * s), cx - d_lim, cx + d_lim)
                        pts.append([wx, wy, 0])
                    wv = VMobject(stroke_color="#B8E6FF", stroke_width=2.6, stroke_opacity=0.58)
                    wv.set_points_smoothly(pts)
                    wv.layout_ok = True
                    wg.add(wv)
            return wg

        wash = always_redraw(_build_wash_s04)
        wash.layout_ok = True
        self.add(wash)
        self.play(
            wash_t.animate.set_value(1.0),
            loose_s.animate.shift(RIGHT * 1.9).set_opacity(0.0),
            run_time=1.0,
            rate_func=linear,
        )
        wash.clear_updaters()
        self.remove(wash, loose_s)

        self.at("several fit")
        # Highlight each of the 3 docked secondaries' tags in turn while narrator explains amplification
        for s in secs:
            ring = Circle(radius=0.17, stroke_color=TAG_GREEN, stroke_width=3.2).move_to(s.tag.get_center())
            ring.layout_ok = True
            self.play(Create(ring), s.tag.animate.set_color(TAG_GREEN), run_time=0.28)
            self.play(FadeOut(ring), run_time=0.22)

        self.at("glows brighter")
        # Clear the circle, membrane, target, primary, secondaries & label completely — clean slate!
        cluster = VGroup(circ_bg, mem_arcs, targets[1], prim, *secs, lbl_s)
        self.play(FadeOut(cluster), run_time=0.4)

        row1_dot = VGroup(
            lit_glow(np.array([3.85, 1.02, 0]), radius=0.24, color=TAG_GREEN, opacity=0.48),
            Dot(np.array([3.85, 1.02, 0]), radius=0.10, color=TAG_GREEN),
        )
        row1_txt = T("fewer tags: dim", size=28, color=TEXT, weight=BOLD)
        row1_txt.move_to([3.85, 0.46, 0])

        # Three clearly separated glowing green dots centered on pure dark slate,
        # caption directly below so neither dots nor text ever crowd.
        row2_dots = VGroup(*[
            VGroup(
                lit_glow(np.array([3.15 + i * 0.70, -0.58, 0]), radius=0.26, color=TAG_GREEN, opacity=0.88),
                Dot(np.array([3.15 + i * 0.70, -0.58, 0]), radius=0.11, color=TAG_GREEN),
            )
            for i in range(3)
        ])
        row2_txt = T("more tags: brighter", size=28, color=TAG_GREEN, weight=BOLD)
        row2_txt.move_to([3.85, -1.16, 0])
        for m in (row1_dot, row2_dots):
            m.layout_ok = True

        self.play(FadeIn(row1_dot), FadeIn(row1_txt, shift=UP * 0.08), run_time=0.45)
        self.play(FadeIn(row2_dots), FadeIn(row2_txt, shift=UP * 0.08), run_time=0.55)
        self.finish()


# ===========================================================================
# S05: High school — Immunofluorescence vs brightfield brown deposit
# ===========================================================================
class S05HsTags(SpokenScene):
    def construct(self):
        plate = make_plate("plate_microscope.png")
        badge = level_badge(1)
        self.add(plate, badge)

        # Violet light cone running down from objective onto the slide
        obj_top = np.array([-2.05, 0.85, 0.0])
        slide_l = np.array([-2.72, -0.32, 0.0])
        slide_r = np.array([-1.38, -0.32, 0.0])
        violet_cone = Polygon(obj_top + LEFT * 0.14, obj_top + RIGHT * 0.14, slide_r, slide_l,
                              fill_color=VIOLET_LIGHT, fill_opacity=0.28, stroke_width=0)
        violet_cone.layout_ok = True

        # Warm lamp glow rising from beneath stage
        lamp_b_l = np.array([-2.62, -1.65, 0.0])
        lamp_b_r = np.array([-1.48, -1.65, 0.0])
        warm_cone = Polygon(lamp_b_l, lamp_b_r, obj_top + RIGHT * 0.18, obj_top + LEFT * 0.18,
                            fill_color=WARM_LAMP, fill_opacity=0.28, stroke_width=0)
        warm_cone.layout_ok = True

        p_center = np.array([3.65, 0.10, 0.0])
        fluor_panel = make_framed_slice("plate_fluor_field.png", NUC_SPECS, POS_IDX,
                                        p_center, panel_w=4.9, border_color=TEXT,
                                        green_on=True, blue_on=False)
        fluor_panel.greens.set_opacity(0.0)

        bf_panel = make_framed_slice("plate_brightfield.png", NUC_SPECS, POS_IDX,
                                     p_center, panel_w=4.9, border_color=TEXT,
                                     green_on=False, brown_on=True, blue_on=False)
        bf_panel.browns.set_opacity(0.0)

        self.at("microscope's light")
        self.play(FadeIn(violet_cone), FadeIn(fluor_panel), run_time=0.8)

        self.at("glows")
        lbl_if = T("immunofluorescence", size=28, color=TAG_GREEN, weight=BOLD)
        lbl_if.next_to(fluor_panel.frame, DOWN, buff=0.24)
        self.play(fluor_panel.greens.animate.set_opacity(1.0), FadeIn(lbl_if, shift=UP * 0.1), run_time=0.7)

        self.at("colorless chemical")
        self.play(
            FadeOut(violet_cone), FadeIn(warm_cone),
            FadeOut(fluor_panel), FadeOut(lbl_if), FadeIn(bf_panel),
            run_time=0.75,
        )

        self.at("often brown")
        lbl_bf = T("brown deposit", size=28, color=ENZYME_BROWN, weight=BOLD)
        lbl_bf.next_to(bf_panel.frame, DOWN, buff=0.24)
        self.play(bf_panel.browns.animate.set_opacity(1.0),
                  FadeIn(lbl_bf, shift=UP * 0.1), run_time=0.7)

        self.at("ordinary light")
        self.play(warm_cone.animate.set_opacity(0.40), rate_func=there_and_back, run_time=0.8)
        self.finish()


# ===========================================================================
# S06: High school — Common uses (3 quick icons, no people)
# ===========================================================================
class S06HsUses(SpokenScene):
    def construct(self):
        plate = make_plate("plate_slide.png", opacity=0.60)
        badge = level_badge(1)
        self.add(plate, badge)

        def icon_pathologist(at):
            slide = RoundedRectangle(corner_radius=0.08, width=1.65, height=0.88,
                                     stroke_color=TEXT, stroke_width=2.2,
                                     fill_color="#2A2F3A", fill_opacity=0.85).move_to(at)
            dots = VGroup(*[
                Dot(at + np.array([ox, oy, 0]), radius=r, color=ENZYME_BROWN)
                for ox, oy, r in [(-0.22, 0.08, 0.11), (0.04, 0.14, 0.13), (0.24, -0.04, 0.10),
                                  (-0.08, -0.14, 0.11), (0.12, -0.12, 0.08)]
            ])
            lbl = T("hospital pathologist", size=24, color=TEXT, weight=BOLD).next_to(slide, RIGHT, buff=0.28)
            return VGroup(slide, dots, lbl)

        def icon_neuro(at):
            box = RoundedRectangle(corner_radius=0.08, width=1.65, height=0.88,
                                   stroke_color=TEXT, stroke_width=2.2,
                                   fill_color="#12161E", fill_opacity=0.95).move_to(at)
            grays = VGroup(*[
                Circle(radius=0.08, stroke_color=PROT_GRAY, stroke_width=1.6, fill_opacity=0).move_to(at + np.array([ox, oy, 0]))
                for ox, oy in [(-0.48, 0.18), (-0.12, -0.18), (0.38, 0.22), (0.48, -0.18)]
            ])
            greens = VGroup(*[
                Dot(at + np.array([ox, oy, 0]), radius=0.095, color=TAG_GREEN)
                for ox, oy in [(-0.32, -0.12), (0.08, 0.16), (0.24, -0.08)]
            ])
            lbl = T("neuroscientist", size=24, color=TEXT, weight=BOLD).next_to(box, RIGHT, buff=0.28)
            return VGroup(box, grays, greens, lbl)

        def icon_dev(at):
            slide = RoundedRectangle(corner_radius=0.08, width=1.65, height=0.88,
                                     stroke_color=TEXT, stroke_width=2.2,
                                     fill_color="#1A2029", fill_opacity=0.90).move_to(at)
            embryo = Ellipse(width=1.18, height=0.58, stroke_color=PROT_GRAY, stroke_width=2.0,
                             fill_color=PROT_GRAY, fill_opacity=0.20).move_to(at)
            band = RoundedRectangle(corner_radius=0.06, width=0.28, height=0.50,
                                    fill_color=TAG_GREEN, fill_opacity=0.85, stroke_width=0).move_to(at + RIGHT * 0.08)
            lbl = T("developmental biologist", size=24, color=TEXT, weight=BOLD).next_to(slide, RIGHT, buff=0.28)
            return VGroup(slide, embryo, band, lbl)

        i1_pos = np.array([2.72, 1.55, 0])
        i2_pos = np.array([2.72, 0.0, 0])
        i3_pos = np.array([2.72, -1.55, 0])
        g1 = icon_pathologist(i1_pos)
        g2 = icon_neuro(i2_pos)
        g3 = icon_dev(i3_pos)

        # Ensure labels fit inside x <= 6.3
        for g in (g1, g2, g3):
            if g.get_right()[0] > 6.3:
                g.shift(LEFT * (g.get_right()[0] - 6.3))

        self.at("hospital pathologists")
        self.play(FadeIn(g1, scale=0.85), run_time=0.45)

        self.at("neuroscientists")
        self.play(FadeIn(g2, scale=0.85), run_time=0.45)

        self.at("developmental biologists")
        self.play(FadeIn(g3, scale=0.85), run_time=0.45)

        self.wait(0.8)
        self.play(FadeOut(g1), FadeOut(g2), FadeOut(g3), run_time=0.4)
        self.finish()


# ===========================================================================
# S07: College — Reading blue nuclei, green signal, intensity & haze
# ===========================================================================
class S07ColRead(SpokenScene):
    def construct(self):
        plate = make_plate("plate_fluor_field.png")
        badge = level_badge(1)  # start High school
        self.add(plate, badge)

        blues, greens, haze_tint = build_field_layers(NUC_SPECS, POS_IDX, include_haze_tint=True)

        self.at("on the glowing")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("blue dye marks every nucleus")
        lbl_b = T("blue: every nucleus", size=28, color=NUC_BLUE, weight=BOLD)
        lbl_b.move_to([4.15, 1.15, 0])
        self.play(
            LaggedStart(*[FadeIn(b) for b in blues], lag_ratio=0.06),
            FadeIn(lbl_b, shift=UP * 0.1),
            run_time=1.0,
        )

        self.at("green marks our protein")
        lbl_g = T("green: our protein", size=28, color=TAG_GREEN, weight=BOLD)
        lbl_g.move_to([4.15, 0.45, 0])
        g_list = [greens[i] for i in POS_IDX]
        self.play(
            *[FadeIn(g) for g in g_list],
            FadeIn(haze_tint),
            FadeIn(lbl_g, shift=UP * 0.1),
            run_time=0.9,
        )

        self.at("brighter where more antibodies")
        # Emphasize n7 brightest and n5 dimmest with clear comparison rings
        r_bright = build_oval_outline(NUC_SPECS[6], color=TAG_GREEN, stroke_width=4.0, scale=1.14)
        r_dim = build_oval_outline(NUC_SPECS[4], color=PROT_GRAY, stroke_width=3.2, scale=1.14)
        r_bright.layout_ok = True
        r_dim.layout_ok = True
        self.play(
            greens[6].animate.set_opacity(1.0),
            greens[4].animate.set_opacity(0.45),
            Create(r_bright),
            Create(r_dim),
            run_time=0.7,
        )
        self.play(
            greens[4].animate.set_opacity(0.60),
            FadeOut(r_bright),
            FadeOut(r_dim),
            run_time=0.8,
        )

        self.at("faint haze")
        haze_patch = NUC_SPECS[HAZE_ONLY_IDX]["pos"] + RIGHT * 0.88
        br = bracket_mark(haze_patch, w=0.55, h=0.55, color=TEXT)
        lbl_h = T("haze", size=26, color=TEXT, weight=BOLD).next_to(br, DOWN, buff=0.14)
        self.play(Create(br), FadeIn(lbl_h), run_time=0.55)

        self.at("stands out from that haze")
        ring = build_oval_outline(NUC_SPECS[6], color=TEXT, stroke_width=3.8, scale=1.10)
        ring.layout_ok = True
        self.play(Create(ring), run_time=0.35)
        self.play(FadeOut(ring), run_time=0.5)
        self.finish()


# ===========================================================================
# S08: College — Predict (count 12 blue, 5 with some green, ask share)
# ===========================================================================
class S08ColPredict(SpokenScene):
    def construct(self):
        plate = make_plate("plate_fluor_field.png")
        badge = level_badge(2)
        blues, greens, haze_tint = build_field_layers(NUC_SPECS, POS_IDX, include_haze_tint=True)
        self.add(plate, badge, blues, *[greens[i] for i in POS_IDX], haze_tint)

        self.at("twelve cells")
        blue_t = ValueTracker(0)
        c_blue = counter("blue: {:.0f}", blue_t, at=[4.15, 1.35, 0], size=34, color=NUC_BLUE)
        self.add(c_blue)
        ticks = VGroup()
        for sp in NUC_SPECS:
            tk = check_mark(size=0.22, color=TEXT).move_to(sp["pos"] + np.array([sp["rx"] * 0.65, sp["ry"] * 0.65, 0]))
            tk.layout_ok = True
            ticks.add(tk)
        self.play(
            LaggedStart(*[FadeIn(tk, scale=0.5) for tk in ticks], lag_ratio=0.07),
            blue_t.animate.set_value(12),
            run_time=1.35,
            rate_func=linear,
        )

        self.at("five show some green")
        green_t = ValueTracker(0)
        c_green = counter("some green: {:.0f}", green_t, at=[4.15, 0.55, 0], size=34, color=TAG_GREEN)
        self.add(c_green)
        five_idx = [1, 4, 6, 10, 11]
        for k, i in enumerate(five_idx, 1):
            ring = build_oval_outline(NUC_SPECS[i], color=TEXT, stroke_width=3.2, scale=1.10)
            ring.layout_ok = True
            self.play(Create(ring), green_t.animate.set_value(k), run_time=0.22)
            self.play(FadeOut(ring), run_time=0.14)

        # Matching white brackets on n12 and haze patch right beside it (unlabeled)
        n12_p = NUC_SPECS[HAZE_ONLY_IDX]["pos"]
        haze_p = n12_p + RIGHT * 0.88
        b_n12 = bracket_mark(n12_p, w=0.82, h=0.72, color=TEXT)
        b_haze = bracket_mark(haze_p, w=0.58, h=0.58, color=TEXT)

        # Green-channel-only inset (excludes blue dye) so viewers can verify n12 == haze
        gc_box = RoundedRectangle(corner_radius=0.12, width=3.15, height=1.60,
                                  stroke_color=TAG_GREEN, stroke_width=1.8, stroke_opacity=0.65,
                                  fill_color=BG, fill_opacity=0.92).move_to([3.50, -2.52, 0])
        gc_title = T("green channel only", size=22, color=TAG_GREEN, weight=BOLD).move_to([3.50, -1.96, 0])
        gc_left_c = np.array([2.78, -2.54, 0.0])
        gc_right_c = np.array([4.22, -2.54, 0.0])
        gc_bg_l = Rectangle(width=0.74, height=0.60, fill_color="#121814", fill_opacity=1.0, stroke_width=0).move_to(gc_left_c)
        gc_bg_r = Rectangle(width=0.74, height=0.60, fill_color="#121814", fill_opacity=1.0, stroke_width=0).move_to(gc_right_c)
        gc_br_l = bracket_mark(gc_left_c, w=0.76, h=0.62, color=TEXT, stroke_width=2.2)
        gc_br_r = bracket_mark(gc_right_c, w=0.76, h=0.62, color=TEXT, stroke_width=2.2)
        gc_lbl_l = T("n12", size=22, color=TEXT).move_to([2.78, -3.06, 0])
        gc_lbl_r = T("haze", size=22, color=TEXT).move_to([4.22, -3.06, 0])
        for m in (gc_bg_l, gc_bg_r):
            m.layout_ok = True
        gc_inset = Group(gc_box, gc_title, gc_bg_l, gc_bg_r, gc_br_l, gc_br_r, gc_lbl_l, gc_lbl_r)

        self.play(Create(b_n12), Create(b_haze), FadeIn(gc_inset), run_time=0.45)

        self.at("what share")
        q_txt = fit_text("What share show the protein?", max_w=4.2, size=32, color=GOLD, max_lines=2)
        q_txt.move_to([4.15, -0.78, 0])
        q_box = RoundedRectangle(corner_radius=0.14, width=q_txt.width + 0.45,
                                 height=q_txt.height + 0.36, stroke_color=GOLD,
                                 stroke_width=2.5, fill_color=BG, fill_opacity=0.88).move_to(q_txt)
        self.play(FadeIn(q_box), FadeIn(q_txt), run_time=0.5)
        self.finish()


# ===========================================================================
# S09: Predict Pause (silent 4.5 s — holds exact s08 picture)
# ===========================================================================
class S09Pause(NarratedScene):
    def construct(self):
        plate = make_plate("plate_fluor_field.png")
        blues, greens, haze_tint = build_field_layers(NUC_SPECS, POS_IDX, include_haze_tint=True)
        self.add(plate, blues, *[greens[i] for i in POS_IDX], haze_tint)

        for sp in NUC_SPECS:
            tk = check_mark(size=0.22, color=TEXT).move_to(sp["pos"] + np.array([sp["rx"] * 0.65, sp["ry"] * 0.65, 0]))
            tk.layout_ok = True
            self.add(tk)

        c_blue = M("blue: 12", size=34, color=NUC_BLUE).move_to([4.15, 1.35, 0])
        c_green = M("some green: 5", size=34, color=TAG_GREEN).move_to([4.15, 0.55, 0])
        n12_p = NUC_SPECS[HAZE_ONLY_IDX]["pos"]
        b_n12 = bracket_mark(n12_p, w=0.82, h=0.72, color=TEXT)
        b_haze = bracket_mark(n12_p + RIGHT * 0.88, w=0.58, h=0.58, color=TEXT)

        q_txt = fit_text("What share show the protein?", max_w=4.2, size=32, color=GOLD, max_lines=2)
        q_txt.move_to([4.15, -0.78, 0])
        q_box = RoundedRectangle(corner_radius=0.14, width=q_txt.width + 0.45,
                                 height=q_txt.height + 0.36, stroke_color=GOLD,
                                 stroke_width=2.5, fill_color=BG, fill_opacity=0.88).move_to(q_txt)
        gc_box = RoundedRectangle(corner_radius=0.12, width=3.15, height=1.60,
                                  stroke_color=TAG_GREEN, stroke_width=1.8, stroke_opacity=0.65,
                                  fill_color=BG, fill_opacity=0.92).move_to([3.50, -2.52, 0])
        gc_title = T("green channel only", size=22, color=TAG_GREEN, weight=BOLD).move_to([3.50, -1.96, 0])
        gc_left_c = np.array([2.78, -2.54, 0.0])
        gc_right_c = np.array([4.22, -2.54, 0.0])
        gc_bg_l = Rectangle(width=0.74, height=0.60, fill_color="#121814", fill_opacity=1.0, stroke_width=0).move_to(gc_left_c)
        gc_bg_r = Rectangle(width=0.74, height=0.60, fill_color="#121814", fill_opacity=1.0, stroke_width=0).move_to(gc_right_c)
        gc_br_l = bracket_mark(gc_left_c, w=0.76, h=0.62, color=TEXT, stroke_width=2.2)
        gc_br_r = bracket_mark(gc_right_c, w=0.76, h=0.62, color=TEXT, stroke_width=2.2)
        gc_lbl_l = T("n12", size=22, color=TEXT).move_to([2.78, -3.06, 0])
        gc_lbl_r = T("haze", size=22, color=TEXT).move_to([4.22, -3.06, 0])
        for m in (gc_bg_l, gc_bg_r):
            m.layout_ok = True
        gc_inset = Group(gc_box, gc_title, gc_bg_l, gc_bg_r, gc_br_l, gc_br_r, gc_lbl_l, gc_lbl_r)
        self.add(c_blue, c_green, b_n12, b_haze, q_box, q_txt, gc_inset)

        ring, run = countdown(4.5, center=(5.75, -2.85, 0), radius=0.44, color=GOLD)
        self.add(ring)
        self.play(run)
        self.finish()


# ===========================================================================
# S10: College — Answer (4 / 12 = 1 in 3, plus blue+green merge for n7)
# ===========================================================================
class S10ColAnswer(SpokenScene):
    def construct(self):
        plate = make_plate("plate_fluor_field.png")
        badge = level_badge(2)
        blues, greens, haze_tint = build_field_layers(NUC_SPECS, POS_IDX, include_haze_tint=True)
        self.add(plate, badge, blues, *[greens[i] for i in POS_IDX], haze_tint)

        c_blue = M("blue: 12", size=34, color=NUC_BLUE).move_to([4.15, 1.35, 0])
        c_green = M("some green: 5", size=34, color=TAG_GREEN).move_to([4.15, 0.55, 0])
        n12_p = NUC_SPECS[HAZE_ONLY_IDX]["pos"]
        b_n12 = bracket_mark(n12_p, w=0.82, h=0.72, color=TEXT)
        b_haze = bracket_mark(n12_p + RIGHT * 0.88, w=0.58, h=0.58, color=TEXT)
        gc_box = RoundedRectangle(corner_radius=0.12, width=3.15, height=1.60,
                                  stroke_color=TAG_GREEN, stroke_width=1.8, stroke_opacity=0.65,
                                  fill_color=BG, fill_opacity=0.92).move_to([3.50, -2.52, 0])
        gc_title = T("green channel only", size=22, color=TAG_GREEN, weight=BOLD).move_to([3.50, -1.96, 0])
        gc_left_c = np.array([2.78, -2.54, 0.0])
        gc_right_c = np.array([4.22, -2.54, 0.0])
        gc_bg_l = Rectangle(width=0.74, height=0.60, fill_color="#121814", fill_opacity=1.0, stroke_width=0).move_to(gc_left_c)
        gc_bg_r = Rectangle(width=0.74, height=0.60, fill_color="#121814", fill_opacity=1.0, stroke_width=0).move_to(gc_right_c)
        gc_br_l = bracket_mark(gc_left_c, w=0.76, h=0.62, color=TEXT, stroke_width=2.2)
        gc_br_r = bracket_mark(gc_right_c, w=0.76, h=0.62, color=TEXT, stroke_width=2.2)
        gc_lbl_l = T("n12", size=22, color=TEXT).move_to([2.78, -3.06, 0])
        gc_lbl_r = T("haze", size=22, color=TEXT).move_to([4.22, -3.06, 0])
        for m in (gc_bg_l, gc_bg_r):
            m.layout_ok = True
        gc_inset = Group(gc_box, gc_title, gc_bg_l, gc_bg_r, gc_br_l, gc_br_r, gc_lbl_l, gc_lbl_r)
        self.add(c_blue, c_green, b_n12, b_haze, gc_inset)

        self.at("the fifth")
        dash_ring = build_oval_outline(NUC_SPECS[HAZE_ONLY_IDX], color=TEXT, stroke_width=2.6,
                                       scale=1.12, dashed=True)
        dash_ring.layout_ok = True
        not_cnt = T("haze level:\nnot counted", size=24, color=TEXT, line_spacing=0.85)
        not_cnt.move_to([4.15, -0.55, 0])
        leader = Line(n12_p + RIGHT * 0.45, not_cnt.get_left() + LEFT * 0.14, color=TEXT, stroke_width=2.0)
        leader.layout_ok = True
        c_counted = M("counted: 4", size=34, color=TAG_GREEN).move_to([4.15, 0.55, 0])
        self.play(
            FadeOut(b_n12), FadeOut(b_haze), FadeOut(gc_inset),
            Create(dash_ring), Create(leader), FadeIn(not_cnt),
            swap(c_green, c_counted, run_time=0.55),
            run_time=0.8,
        )

        self.at("four out of twelve")
        eq1 = M("4 / 12", size=40, color=TEXT).move_to([4.15, -1.55, 0])
        self.play(FadeIn(eq1, shift=UP * 0.1), run_time=0.45)

        self.at("one cell in three")
        eq2 = M("= 1 in 3", size=40, color=GOLD).move_to([4.15, -2.20, 0])
        self.play(FadeIn(eq2, shift=UP * 0.1), run_time=0.45)

        self.at("sits right on the blue")
        self.play(
            FadeOut(c_blue), FadeOut(c_counted), FadeOut(not_cnt),
            FadeOut(leader), FadeOut(dash_ring), FadeOut(eq1), FadeOut(eq2),
            run_time=0.45,
        )
        # Highlight n7 and show separate blue/green oval channels merging
        n7_ring = build_oval_outline(NUC_SPECS[6], color=GOLD, stroke_width=3.6, scale=1.14)
        n7_ring.layout_ok = True
        sp_blue = dict(NUC_SPECS[6], pos=np.array([3.20, 0.15, 0.0]), rx=0.72, ry=0.64)
        sp_green = dict(NUC_SPECS[6], pos=np.array([5.10, 0.15, 0.0]), rx=0.72, ry=0.64)
        ov_b = build_nucleus_img(sp_blue, NUC_BLUE, peak_alpha=0.88, z=3)
        ov_g = build_nucleus_img(sp_green, TAG_GREEN, peak_alpha=0.88, fill_scale=0.88, z=4)
        lb_b = T("blue", size=26, color=NUC_BLUE, weight=BOLD).next_to(ov_b, DOWN, buff=0.22)
        lb_g = T("green", size=26, color=TAG_GREEN, weight=BOLD).next_to(ov_g, DOWN, buff=0.22)
        self.play(Create(n7_ring), FadeIn(ov_b), FadeIn(ov_g), FadeIn(lb_b), FadeIn(lb_g), run_time=0.75)

        # Slide together and merge
        merged_pos = np.array([4.15, 0.15, 0.0])
        lbl_loc = T("likely in nucleus", size=30, color=TEXT, weight=BOLD).move_to([4.15, -1.05, 0])
        self.play(
            FadeOut(lb_b), FadeOut(lb_g),
            ov_b.animate.move_to(merged_pos),
            ov_g.animate.move_to(merged_pos),
            FadeIn(lbl_loc, shift=UP * 0.1),
            run_time=0.95,
        )
        self.play(FadeOut(n7_ring), run_time=0.45)
        self.finish()


# ===========================================================================
# S11: Graduate — What staining enabled (3 quick icons)
# ===========================================================================
class S11GradEnabled(SpokenScene):
    def construct(self):
        plate = make_plate("plate_fluor_field.png", opacity=0.60)
        badge = level_badge(2)  # start College
        blues, greens, haze_tint = build_field_layers(NUC_SPECS, POS_IDX, include_haze_tint=True,
                                                      blue_alpha=0.52, green_mult=0.60)
        self.add(plate, badge, blues, *[greens[i] for i in POS_IDX], haze_tint)

        self.at("staining like this")
        hop_badge(self, badge, 3, run_time=0.6)

        def icon_fibers(at):
            bg = RoundedRectangle(corner_radius=0.08, width=1.65, height=0.88,
                                  stroke_color=TEXT, stroke_width=2.0, fill_color=BG, fill_opacity=0.88).move_to(at)
            lines = VGroup(
                Line(at + np.array([-0.62, -0.22, 0]), at + np.array([-0.05, 0.02, 0]), color=TAG_GREEN, stroke_width=4.0),
                Line(at + np.array([-0.05, 0.02, 0]), at + np.array([0.55, 0.28, 0]), color=TAG_GREEN, stroke_width=3.2),
                Line(at + np.array([-0.05, 0.02, 0]), at + np.array([0.52, -0.18, 0]), color=TAG_GREEN, stroke_width=3.2),
                Line(at + np.array([0.22, 0.14, 0]), at + np.array([0.46, 0.02, 0]), color=TAG_GREEN, stroke_width=2.4),
            )
            lbl = T("nerve fibers", size=24, color=TEXT, weight=BOLD).next_to(bg, RIGHT, buff=0.28)
            return VGroup(bg, lines, lbl)

        def icon_receptors(at):
            bg = RoundedRectangle(corner_radius=0.08, width=1.65, height=0.88,
                                  stroke_color=TEXT, stroke_width=2.0, fill_color=BG, fill_opacity=0.88).move_to(at)
            stalk = Line(at + np.array([-0.55, 0.0, 0]), at + np.array([0.05, 0.0, 0]), color=PROT_GRAY, stroke_width=6.0)
            tip = Arc(radius=0.24, start_angle=-PI/2, angle=PI, arc_center=at + np.array([0.05, 0.0, 0]),
                      color=PROT_GRAY, stroke_width=5.0)
            dots = VGroup(*[
                Dot(at + np.array([0.05 + 0.24 * np.cos(a), 0.24 * np.sin(a), 0]), radius=0.065, color=TAG_GREEN)
                for a in np.radians([-72, -36, 0, 36, 72])
            ])  # each dot centred on the gray tip outline
            lbl = T("receptor clusters", size=24, color=TEXT, weight=BOLD).next_to(bg, RIGHT, buff=0.28)
            return VGroup(bg, stalk, tip, dots, lbl)

        def icon_compartments(at):
            bg = RoundedRectangle(corner_radius=0.08, width=1.65, height=0.88,
                                  stroke_color=TEXT, stroke_width=2.0, fill_color=BG, fill_opacity=0.88).move_to(at)
            nuc = Ellipse(width=0.96, height=0.62, fill_color=NUC_BLUE, fill_opacity=0.65,
                          stroke_color=NUC_BLUE, stroke_width=2.0).move_to(at)
            dots = VGroup(*[
                Dot(at + np.array([ox, oy, 0]), radius=0.06, color=TAG_GREEN)
                for ox, oy in [(-0.20, 0.08), (0.14, 0.12), (0.04, -0.12)]
            ])
            lbl = T("nuclear compartments", size=24, color=TEXT, weight=BOLD).next_to(bg, RIGHT, buff=0.28)
            return VGroup(bg, nuc, dots, lbl)

        i1 = icon_fibers(np.array([2.25, 1.50, 0]))
        i2 = icon_receptors(np.array([2.25, 0.0, 0]))
        i3 = icon_compartments(np.array([2.25, -1.50, 0]))
        for g in (i1, i2, i3):
            if g.get_right()[0] > 6.3:
                g.shift(LEFT * (g.get_right()[0] - 6.3))

        self.at("nerve fibers")
        self.play(FadeIn(i1, scale=0.85), run_time=0.4)

        self.at("receptor clusters")
        self.play(FadeIn(i2, scale=0.85), run_time=0.4)

        self.at("compartments")
        self.play(FadeIn(i3, scale=0.85), run_time=0.4)

        self.wait(0.7)
        self.play(FadeOut(i1), FadeOut(i2), FadeOut(i3), run_time=0.4)
        self.finish()


# ===========================================================================
# S12: Graduate — Knockout control panel
# ===========================================================================
class S12GradControl(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        full_plate = make_plate("plate_fluor_field.png")
        blues, greens, haze_tint = build_field_layers(NUC_SPECS, POS_IDX, include_haze_tint=True)
        full_group = Group(full_plate, blues, *[greens[i] for i in POS_IDX], haze_tint)
        self.add(full_group, badge)

        p_left = make_framed_slice("plate_fluor_field.png", NUC_SPECS, POS_IDX,
                                   np.array([-3.15, -0.82, 0.0]), panel_w=4.75,
                                   border_color=TEXT, green_on=True, label_top="our slice")
        p_right = make_framed_slice("plate_fluor_field.png", KO_NUC_SPECS, [],
                                    np.array([3.15, -0.82, 0.0]), panel_w=4.75,
                                    border_color=TEXT, green_on=False, label_top="knockout: no target")

        self.at("depends on its target")
        self.play(FadeOut(full_group), FadeIn(p_left), run_time=0.8)

        self.at("knockout tissue")
        same_lbl = T("same stain, same settings", size=24, color=TEXT).next_to(p_right.frame, DOWN, buff=0.22)
        self.play(FadeIn(p_right), FadeIn(same_lbl), run_time=0.8)

        self.at("the same way")
        # Wash gold primaries then pale silver secondaries across knockout panel
        prim_wash = VGroup(*[
            antibody_y(scale=0.38, color=PRIMARY_GOLD).move_to(
                p_right.frame.get_left() + np.array([-0.1, dy, 0]))
            for dy in (-1.1, -0.35, 0.45, 1.15)
        ])
        for m in prim_wash:
            m.layout_ok = True
        self.play(prim_wash.animate.shift(RIGHT * 5.9).set_opacity(0.0), run_time=1.0, rate_func=linear)
        self.remove(prim_wash)

        sec_wash = VGroup(*[
            antibody_y(scale=0.34, color=SEC_SILVER, tag_color=TAG_OLIVE).move_to(
                p_right.frame.get_left() + np.array([-0.1, dy, 0]))
            for dy in (-0.9, 0.0, 0.9)
        ])
        for m in sec_wash:
            m.layout_ok = True
        self.play(sec_wash.animate.shift(RIGHT * 5.9).set_opacity(0.0), run_time=0.95, rate_func=linear)
        self.remove(sec_wash)

        self.at("blue nuclei")
        self.play(p_right.blues.animate.set_opacity(1.0), run_time=0.45)

        self.at("above the haze")
        hp = p_right.map_pos(KO_NUC_SPECS[5]["pos"]) + RIGHT * 0.45
        br = bracket_mark(hp, w=0.45, h=0.45, color=TEXT)
        h_lbl = T("haze", size=22, color=TEXT).next_to(br, DOWN, buff=0.08)
        ck = check_mark(size=0.30, color=TEXT)
        exp_lbl = T("expected: dark", size=26, color=TEXT, weight=BOLD)
        exp_row = VGroup(ck, exp_lbl).arrange(RIGHT, buff=0.14).move_to(same_lbl.get_center())
        self.play(Create(br), FadeIn(h_lbl), swap(same_lbl, exp_row, run_time=0.65), run_time=0.8)
        self.finish()


# ===========================================================================
# S13: Graduate — What if knockout fails vs passes
# ===========================================================================
class S13GradFail(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        p_left = make_framed_slice("plate_fluor_field.png", NUC_SPECS, POS_IDX,
                                   np.array([-3.15, -0.82, 0.0]), panel_w=4.75,
                                   border_color=TEXT, green_on=True, label_top="our slice")
        p_right = make_framed_slice("plate_fluor_field.png", KO_NUC_SPECS, [],
                                    np.array([3.15, -0.82, 0.0]), panel_w=4.75,
                                    border_color=TEXT, green_on=False, label_top="knockout: no target")
        exp_row = VGroup(check_mark(size=0.30, color=TEXT),
                         T("expected: dark", size=26, color=TEXT, weight=BOLD)).arrange(RIGHT, buff=0.14)
        exp_row.next_to(p_right.frame, DOWN, buff=0.18)
        self.add(badge, p_left, p_right, exp_row)

        # Failed knockout overlay greens
        ko_fail_greens = Group()
        for idx in KO_FAIL_IDX:
            sp = dict(KO_NUC_SPECS[idx])
            sp["pos"] = p_right.map_pos(sp["pos"])
            sp["rx"] *= p_right.scale_f
            sp["ry"] *= p_right.scale_f
            ko_fail_greens.add(build_nucleus_img(sp, TAG_GREEN, peak_alpha=0.86, fill_scale=0.85, z=3))

        self.at("stands out from the haze there")
        fail_lbl = T("if failed: green in knockout", size=24, color=FAIL_RED, weight=BOLD)
        fail_lbl.next_to(p_right.frame, DOWN, buff=0.18)
        st_tag = T("schematic", size=22, color=GREY).move_to([5.95, -3.62, 0])
        self.play(
            FadeIn(ko_fail_greens),
            p_right.frame.animate.set_stroke(FAIL_RED, width=4.0),
            swap(exp_row, fail_lbl, run_time=0.55),
            FadeIn(st_tag),
            run_time=0.75,
        )

        self.at("bind something else")
        # Scale both panels down and shift upward so there is generous dark slate below
        # for the red magnifier circle, clear of both panels and 'if failed: green in knockout'.
        p_scale = 0.66
        left_dest = np.array([-2.75, 0.22, 0.0])
        right_dest = np.array([2.75, 0.22, 0.0])
        # Track panel frames & centers before shifting
        p_right_old_c = p_right.frame.get_center().copy()
        p_left_old_c = p_left.frame.get_center().copy()

        # Detach top labels BEFORE scaling the panels so font size never dips below 22 pt
        lbl_l_old = p_left.top_lbl
        lbl_r_old = p_right.top_lbl
        p_left.remove(lbl_l_old)
        p_right.remove(lbl_r_old)
        lbl_l_sm = T("our slice", size=24, color=TEXT, weight=BOLD).move_to(
            [left_dest[0], left_dest[1] + p_left.panel_h * p_scale * 0.5 + 0.28, 0])
        lbl_r_sm = T("knockout: no target", size=24, color=TEXT, weight=BOLD).move_to(
            [right_dest[0], right_dest[1] + p_right.panel_h * p_scale * 0.5 + 0.28, 0])

        self.play(
            p_left.animate.scale(p_scale, about_point=p_left_old_c).shift(left_dest - p_left_old_c),
            p_right.animate.scale(p_scale, about_point=p_right_old_c).shift(right_dest - p_right_old_c),
            ko_fail_greens.animate.scale(p_scale, about_point=p_right_old_c).shift(right_dest - p_right_old_c),
            Transform(lbl_l_old, lbl_l_sm),
            Transform(lbl_r_old, lbl_r_sm),
            fail_lbl.animate.move_to([right_dest[0] + 0.24, right_dest[1] - p_right.panel_h * p_scale * 0.5 - 0.34, 0]),
            run_time=0.6,
        )
        p_left.top_lbl = lbl_l_old
        p_right.top_lbl = lbl_r_old
        p_left.add(lbl_l_old)
        p_right.add(lbl_r_old)

        m_center = np.array([-0.35, -2.52, 0.0])
        m_rad = 0.86
        circ = Circle(radius=m_rad, fill_color=BG, fill_opacity=0.95,
                      stroke_color=FAIL_RED, stroke_width=3.0).move_to(m_center)
        circ.layout_ok = True
        # Leader line connects circle rim cleanly to the bottom-LEFT corner of the knockout frame,
        # clearing both the nuclei and 'if failed: green in knockout' completely.
        ko_bot_pt = np.array([right_dest[0] - p_right.panel_w * p_scale * 0.5,
                              right_dest[1] - p_right.panel_h * p_scale * 0.5, 0.0])
        rim_dir = (ko_bot_pt - m_center)
        rim_dir = rim_dir / np.linalg.norm(rim_dir)
        leader = Line(m_center + rim_dir * m_rad, ko_bot_pt,
                      color=FAIL_RED, stroke_width=2.4)
        leader.layout_ok = True
        ko_dot = Dot(ko_bot_pt, radius=0.065, color=FAIL_RED)
        ko_dot.layout_ok = True

        # Wrong (unnotched) gray square protein + gold primary (arm tip contacting protein,
        # stem pointing UP away from it) + 2 lit silver secondaries (arm tips docked on stem, matching s04)
        sq_prot = Square(side_length=0.28, fill_color=PROT_GRAY, fill_opacity=0.88,
                         stroke_color=PROT_GRAY, stroke_width=2.0).move_to(m_center + np.array([0.06, -0.46, 0.0]))
        prim_stem = Line([0, 0.0, 0], [0, 0.64, 0], color=PRIMARY_GOLD, stroke_width=4.2)
        prim_arm_l = Line([0, 0.0, 0], [-0.18, -0.24, 0], color=PRIMARY_GOLD, stroke_width=4.2)
        prim_arm_r = Line([0, 0.0, 0], [0.18, -0.24, 0], color=PRIMARY_GOLD, stroke_width=4.2)
        for m in (prim_stem, prim_arm_l, prim_arm_r):
            m.set_cap_style(CapStyleType.ROUND)
        prim = VGroup(prim_stem, prim_arm_l, prim_arm_r)
        prim.stem = prim_stem
        prim.arm_l = prim_arm_l
        prim.arm_r = prim_arm_r
        prim.shift((sq_prot.get_top() + LEFT * 0.02) - prim.arm_r.get_end())

        s1 = antibody_y(scale=0.26, color=SEC_SILVER, tag_color=TAG_GREEN, stroke_width=3.2).rotate(PI / 2)
        s1_tips = 0.5 * (s1.arm_l.get_end() + s1.arm_r.get_end())
        s1.shift(prim.stem.point_from_proportion(0.32) - s1_tips)
        s2 = antibody_y(scale=0.26, color=SEC_SILVER, tag_color=TAG_GREEN, stroke_width=3.2).rotate(-PI / 2)
        s2_tips = 0.5 * (s2.arm_l.get_end() + s2.arm_r.get_end())
        s2.shift(prim.stem.point_from_proportion(0.68) - s2_tips)
        mag_lbl = T("possible cause:\noff-target binding", size=24, color=FAIL_RED, weight=BOLD, line_spacing=0.9)
        mag_lbl.next_to(circ, RIGHT, buff=0.26)
        mag = Group(circ, sq_prot, prim, s1, s2, mag_lbl)

        self.play(Create(leader), FadeIn(ko_dot), FadeIn(mag, scale=0.85), run_time=0.6)

        self.at("cannot be trusted")
        red_q = T("?", size=64, color=FAIL_RED, weight=BOLD).move_to(p_left.frame.get_center())
        self.play(
            FadeOut(mag), FadeOut(leader), FadeOut(ko_dot),
            p_left.greens.animate.set_opacity(0.28),
            FadeIn(red_q, scale=0.6),
            run_time=0.65,
        )

        self.at("a dark knockout")
        ok_l = check_mark(size=0.36, color=TEXT).next_to(p_left.frame, DOWN, buff=0.20)
        ok_r = VGroup(check_mark(size=0.28, color=TEXT),
                      T("expected: dark", size=24, color=TEXT, weight=BOLD)).arrange(RIGHT, buff=0.12)
        ok_r.next_to(p_right.frame, DOWN, buff=0.20)
        self.play(
            FadeOut(ko_fail_greens),
            FadeOut(red_q),
            p_right.frame.animate.set_stroke(TEXT, width=3.0),
            p_left.greens.animate.set_opacity(1.0),
            swap(fail_lbl, ok_r, run_time=0.5),
            FadeIn(ok_l),
            run_time=0.75,
        )
        self.finish()


# ===========================================================================
# S14: Close — Slide right, grow HopLadder, fill 4 rungs on cues
# ===========================================================================
class S14Close(SpokenScene):
    def construct(self):
        plate = make_plate("plate_fluor_field.png")
        blues, greens, haze_tint = build_field_layers(NUC_SPECS, POS_IDX, include_haze_tint=True)
        locked = Group(plate, blues, *[greens[i] for i in POS_IDX], haze_tint)
        badge = level_badge(3)
        self.add(locked, badge)

        # Slide slice right so ALL 12 nuclei (x span -6.03..+0.12) move clearly past the HopLadder mask
        slate_mask = Rectangle(width=6.60, height=config.frame_height + 0.4,
                               fill_color=BG, fill_opacity=1.0, stroke_width=0)
        slate_mask.move_to(LEFT * (config.frame_width / 2 - 3.30))
        slate_mask.set_z_index(5)
        slate_mask.layout_ok = True

        lad = HopLadder(
            [dict(level="Grade 7"), dict(level="High school"),
             dict(level="College"), dict(level="Graduate")],
            here=3, x=-6.05, y_bottom=-2.70, spacing=1.42, text_w=4.95,
            hex_h=0.60, level_size=22, title_size=22, note_size=22,
        )
        lad.set_z_index(8)

        self.play(FadeOut(badge, run_time=0.18))
        self.play(
            locked.animate.shift(RIGHT * 6.22),
            FadeIn(slate_mask),
            GrowFromPoint(lad, badge.get_center()),
            run_time=0.62,
        )

        self.at("tagged")
        r0 = lad.fill(0, "Tagged keys mark one protein").set_z_index(10)
        self.play(FadeIn(r0, shift=RIGHT * 0.12), run_time=0.4)

        self.at("show")
        r1 = lad.fill(1, "Secondaries add the lanterns").set_z_index(10)
        self.play(FadeIn(r1, shift=RIGHT * 0.12), run_time=0.4)

        self.at("one")
        r2 = lad.fill(2, "Count green cells among blue").set_z_index(10)
        self.play(FadeIn(r2, shift=RIGHT * 0.12), run_time=0.4)

        self.at("depends on it")
        r3 = lad.fill(3, "Knockout tissue should stay dark").set_z_index(10)
        self.play(FadeIn(r3, shift=RIGHT * 0.12), run_time=0.4)

        self.finish()


# ===========================================================================
# S15: End Card
# ===========================================================================
class S15End(EndCard):
    LINE = "Tagged antibodies show where one protein sits, but only if they bind nothing else."
