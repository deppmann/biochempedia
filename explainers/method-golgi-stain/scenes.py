"""
Golgi Stain, From Sparse Ink to Limits (method-golgi-stain-ladder)
==================================================================

COLOUR MAP (one colour per concept for the whole film)
- SLICE_CREAM  (#EFE5CC) : Illuminated pale cream brain tissue slice
- SLICE_EDGE   (#BFA97A) : Tissue slice border and slab edge shading
- INK_BLACK    (#111114) : Golgi-stained neurons, jet-black silver chromate deposits, inked trees
- SLATE        (#6E7B8B) : Unstained nerve cell bodies and branches (soft slate-gray)
- AMBER        (#E3A84B) : Chromate soak wash
- SILVER_WHITE (#D8E0E8) : Silver soak wash
- CORAL        (#E86F5A) : Light microscope lateral blur (~200 nm)
- TEAL         (#3FB8C0) : Chemical synapse gap (~20 nm) & EM fine-detail test inset
- VIOLET       (#A878E6) : Nissl-stained cell bodies (companion counting stain)
- GOLD         (#D4A843) : Level ladder active rung & live-imaging motion panel
- TEXT         (from bp_style) : Labels on dark background
- DARK_TEXT    (#18181B) : Labels placed directly inside the pale cream slice

ONE WORLD PICTURE (carried across scenes)
A pale cream schematic cross-section of a brain tissue slice filling most of the frame
height, containing deterministic procedural nerve cells (soma + branching primary/secondary
trees, fixed integer seeds, no molecular structures).

WHAT CHANGES ON SCREEN IN EACH SPOKEN SCENE
- s00_g7_hook       : Depth-focus sweep brings 16 tangled slate-gray neurons in/out of sharpness; a coral trace line follows one branch and stalls in the crowd with a '?' chip.
- s02_g7_analogy    : 12 pale leafless tree outlines draw in, all turn black into an unreadable tangle, reset pale, 3 scattered trees ink from trunk to twig and morph into 3 black neurons.
- s03_hs_chemistry  : Badge hops Grade 7→High school; rising pale light rays pass through tissue; amber chromate and silver-white washes sweep across; jet-black silver chromate deposits form in 3 cells and visibly block/terminate the rays beneath them.
- s04_hs_sparse     : 24 faint slate-gray neurons sit in the slice; distributed jet-black deposits pop in simultaneously across 3 scattered cells and merge (leaving pale stubs); zooms to one hero neuron while neighbors dim.
- s05_hs_uses       : Hero black neuron shrinks left; 3 compact labeled schematic objects pop in sequentially (neuroanatomist brain outline, neuropathologist broken-branch slide, developmental biologist spiky fiber tip).
- s06_col_readout   : Badge hops High school→College; slice tilts into a thick slab with a cut branch at the top; a horizontal focus plane sweeps up and down sharpening depth layers; computed 1D/2D Gaussian blur inset merges two close dots into one ~200 nm coral spot.
- s07_col_predict   : Slice zooms to two black branches appearing to touch at a stationary junction; ~200 nm coral and ~20 nm teal chips appear, then the predict question card.
- s09_col_answer    : Left blurred junction holds; right schematic synapse draws a 20 nm teal gap and an exact 10× wider 200 nm coral bar; equation builds 200 ÷ 20 = 10; synapse blurs to one spot; separate/fused thumbnails both blur identically; tilted slab shows two depth-separated branches appearing joined from above.
- s10_grad_sampling : Badge hops College→Graduate; Golgi slice with clear patch slides beside a violet Nissl companion slice filling the patch with bodies; swaps to a blank-gap Nissl strip whose surrounding tissue lights up normally.
- s11_grad_limits   : Frozen preserved slice with stationary fibers; teal EM inset shows two possible contact outcomes side by side; replaced by a gold live-imaging panel where one fiber tip genuinely extends over time.
- s12_grad_enabled  : Slice shifts left; 3 compact labeled schematic objects pop in sequentially (neuron doctrine isolated shapes, growth cone club, radial migration neuron + fiber).
- s13_close         : Corner badge grows into the full 4-rung HopLadder (here=Graduate) filling each rung on its cue while a focus plane sweeps across one traced black neuron in the cream slice.
"""

import numpy as np
from pathlib import Path
from PIL import Image, ImageFilter, ImageEnhance
from bp_parts import *
from bp_ladder import HopLadder

PLATE_GOLGI = str(Path(__file__).resolve().parent / "media" / "plate_golgi_slice.png")
PLATE_NISSL = str(Path(__file__).resolve().parent / "media" / "plate_nissl_slice.png")


def plate_coord(img_mob, u, v):
    """Map normalized image coords (u, v) in [0,1]^2 (top-left origin) to scene coords."""
    left = img_mob.get_left()[0]
    right = img_mob.get_right()[0]
    top = img_mob.get_top()[1]
    bottom = img_mob.get_bottom()[1]
    return np.array([left + u * (right - left), top - v * (top - bottom), 0.0])


def load_plate(path, crop=None, blur_radius=0.0, height=5.2, width=None, center=(0, 0, 0),
               focus_mask=None, dim_rect=None, dim_alpha=0.0, contrast=1.0):
    """Load a painted brightfield plate via PIL, with optional crop/blur/dimming, into ImageMobject."""
    im = Image.open(path).convert("RGB")
    w, h = im.size
    if crop is not None:
        u0, v0, u1, v1 = crop
        im = im.crop((int(w * u0), int(h * v0), int(w * u1), int(h * v1)))
        w, h = im.size
    if contrast != 1.0:
        im = ImageEnhance.Contrast(im).enhance(contrast)
    if focus_mask is not None:
        # focus_mask = (u_center, v_center, rx, ry, blur_r) — keep inside sharp, blur outside
        uc, vc, rx, ry, br = focus_mask
        blurred = im.filter(ImageFilter.GaussianBlur(radius=br))
        yy, xx = np.mgrid[0:h, 0:w]
        dist = ((xx / w - uc) / rx) ** 2 + ((yy / h - vc) / ry) ** 2
        alpha = np.clip((dist - 0.55) / 0.85, 0.0, 1.0)
        arr_sharp = np.array(im, dtype=np.float32)
        arr_blur = np.array(blurred, dtype=np.float32)
        out = (arr_sharp * (1.0 - alpha[..., None]) + arr_blur * alpha[..., None]).astype(np.uint8)
        im = Image.fromarray(out)
    elif blur_radius > 0.0:
        im = im.filter(ImageFilter.GaussianBlur(radius=blur_radius))
    if dim_rect is not None and dim_alpha > 0.0:
        u0, v0, u1, v1 = dim_rect
        arr = np.array(im, dtype=np.float32)
        yy, xx = np.mgrid[0:h, 0:w]
        inside = (xx / w >= u0) & (xx / w <= u1) & (yy / h >= v0) & (yy / h <= v1)
        scale = np.where(inside, 1.0, 1.0 - dim_alpha)[..., None]
        im = Image.fromarray((arr * scale).astype(np.uint8))
    mob = ImageMobject(np.array(im))
    if width is not None:
        mob.width = width
    else:
        mob.height = height
    mob.move_to(center)
    return mob


def framed_plate(mob, color="#BFA97A", stroke_width=2.6, corner_radius=0.14):
    """Thin crisp frame around a brightfield plate ImageMobject."""
    fr = RoundedRectangle(
        corner_radius=corner_radius, width=mob.width + 0.04, height=mob.height + 0.04,
        stroke_color=color, stroke_width=stroke_width, fill_opacity=0.0,
    ).move_to(mob.get_center())
    fr.layout_ok = True
    return fr

# ------------------------------------------------------------------ concept colours
SLICE_CREAM = "#EFE5CC"
SLICE_EDGE = "#BFA97A"
SLICE_SHADE = "#DED0B0"
INK_BLACK = "#111114"
SLATE = "#6E7B8B"
AMBER = "#E3A84B"
SILVER_WHITE = "#D8E0E8"
CORAL = "#E86F5A"
VIOLET = "#A878E6"
DARK_TEXT = "#18181B"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
END_LINE = "Golgi staining reveals scattered neuron shapes; blank patches need a check, and tiny gaps need other tools."

# ------------------------------------------------------------------ level badge helper
def level_badge(level_index=0):
    """Mini HopLadder inside x -6.3..-3.6, y 1.7..3.5 with level name to its right in GOLD bold 32.
    No decorative motion; only .hop_to() moves Hex when crossing levels.
    """
    g = VGroup()
    x_lad = -5.92
    half = 0.22
    y_bot = 2.02
    spacing = 0.38
    top_y = y_bot + 3 * spacing

    rails = VGroup(
        Line([x_lad - half, y_bot - 0.14, 0], [x_lad - half, top_y + 0.20, 0], color=TEXT, stroke_width=2.6),
        Line([x_lad + half, y_bot - 0.14, 0], [x_lad + half, top_y + 0.20, 0], color=TEXT, stroke_width=2.6),
    )
    rungs = VGroup(*[
        Line([x_lad - half, y_bot + i * spacing, 0], [x_lad + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=3.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line(
        [x_lad - half * 0.85, y_bot + level_index * spacing, 0],
        [x_lad + half * 0.85, y_bot + level_index * spacing, 0],
        color=GOLD, stroke_width=4.2
    )
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hexm = hex_mascot(0.42)
    hexm.move_to([x_lad, y_bot + level_index * spacing + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=28, color=GOLD, weight=BOLD)
    # Keep badge compact inside x -6.3..-3.6
    max_label_w = 1.95
    if label.width > max_label_w:
        label.scale(max_label_w / label.width)
    label.move_to([x_lad + half + 0.18 + label.width / 2, (y_bot + top_y) / 2, 0])
    label.layout_ok = True

    g.add(rails, rungs, gold_rung, hexm, label)
    g.x_lad = x_lad
    g.y_bot = y_bot
    g.spacing = spacing
    g.gold_rung = gold_rung
    g.hex = hexm
    g.label = label
    g.level_index = level_index
    g.layout_ok = True
    return g


def badge_hop(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung, gold rung sliding, label swapping, subtle 1.16x pulse once."""
    old_lab = badge.label
    new_y = badge.y_bot + new_level * badge.spacing
    new_hex_pos = np.array([badge.x_lad, new_y + badge.hex.height / 2 + 0.03, 0.0])
    new_lab = T(LEVEL_NAMES[new_level], size=28, color=GOLD, weight=BOLD)
    max_label_w = 1.95
    if new_lab.width > max_label_w:
        new_lab.scale(max_label_w / new_lab.width)
    new_lab.move_to([badge.x_lad + 0.22 + 0.18 + new_lab.width / 2, (badge.y_bot + badge.y_bot + 3 * badge.spacing) / 2, 0])
    new_lab.layout_ok = True

    badge.remove(old_lab)
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(new_hex_pos),
        badge.gold_rung.animate.move_to([badge.x_lad, new_y, 0]),
        swap(old_lab, new_lab, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.remove(old_lab)
    badge.add(new_lab)
    badge.label = new_lab
    badge.level_index = new_level
    scene.play(badge.animate.scale(1.14), rate_func=there_and_back, run_time=0.25)


# ------------------------------------------------------------------ world picture helpers
def brain_slice(center=(0.35, -0.15, 0), width=8.6, height=4.9, corner=0.28, opacity=1.0):
    """Pale cream schematic cross-section of a brain tissue slice."""
    rect = RoundedRectangle(
        corner_radius=corner, width=width, height=height,
        fill_color=SLICE_CREAM, fill_opacity=opacity,
        stroke_color=SLICE_EDGE, stroke_width=3.5,
    ).move_to(center)
    return rect


def _branch_segments(origin, angle, length, depth, rng, spread=0.55, decay=0.68, w=4.0, color=INK_BLACK, opacity=1.0):
    """Recursively generate deterministic tree/neuron branch Line segments."""
    segs = []
    p0 = np.array(origin, dtype=float)
    p1 = p0 + np.array([np.cos(angle) * length, np.sin(angle) * length, 0.0])
    ln = Line(p0, p1, color=color, stroke_width=w, stroke_opacity=opacity)
    ln.set_cap_style(CapStyleType.ROUND)
    segs.append((depth, ln))
    if depth <= 0:
        return segs
    n_child = 2 if depth > 1 else rng.integers(1, 3)
    for k in range(n_child):
        side = -1 if (k == 0 and n_child == 2) else (1 if n_child == 2 else rng.choice([-1, 1]))
        da = side * rng.uniform(spread * 0.55, spread * 1.15) + rng.uniform(-0.12, 0.12)
        child_len = length * rng.uniform(decay * 0.88, decay * 1.12)
        segs.extend(_branch_segments(p1, angle + da, child_len, depth - 1, rng,
                                     spread=spread * 0.92, decay=decay, w=max(1.4, w * 0.68),
                                     color=color, opacity=opacity))
    return segs


def make_neuron(origin, seed=7, scale=1.0, color=INK_BLACK, stroke=4.2, opacity=1.0, soma_r=0.14, n_dendrites=4):
    """Deterministic schematic neuron (soma + branched dendrites + one longer axon-like branch)."""
    rng = np.random.default_rng(seed)
    c = np.array(origin, dtype=float)
    soma = Circle(radius=soma_r * scale, fill_color=color, fill_opacity=opacity,
                  stroke_color=color, stroke_width=1.2, stroke_opacity=opacity).move_to(c)
    all_segs = []
    # Main apical-like branch upward
    base_ang = PI / 2 + rng.uniform(-0.22, 0.22)
    all_segs.extend(_branch_segments(
        c + np.array([np.cos(base_ang) * soma_r * scale * 0.7, np.sin(base_ang) * soma_r * scale * 0.7, 0]),
        base_ang, 0.58 * scale, 2, rng, spread=0.58, decay=0.68, w=stroke, color=color, opacity=opacity
    ))
    # Other dendritic branches
    other_angles = np.linspace(0, TAU, n_dendrites, endpoint=False) + rng.uniform(-0.35, 0.35, n_dendrites)
    for ang in other_angles:
        if abs((ang - base_ang + PI) % TAU - PI) < 0.55:
            continue
        start = c + np.array([np.cos(ang) * soma_r * scale * 0.7, np.sin(ang) * soma_r * scale * 0.7, 0])
        all_segs.extend(_branch_segments(
            start, ang, rng.uniform(0.32, 0.48) * scale, 1, rng, spread=0.62, decay=0.65,
            w=max(1.8, stroke * 0.75), color=color, opacity=opacity
        ))
    branches = VGroup(*[s[1] for s in all_segs])
    g = VGroup(branches, soma)
    g.soma = soma
    g.branches = branches
    g.segs = [s[1] for s in all_segs]
    g.depths = [s[0] for s in all_segs]
    return g


def clip_neuron_to_slice(n, slc, margin=0.12):
    """Cut every branch of neuron n at the drawn slice outline (inset by margin); drop branches fully outside."""
    xmin = slc.get_left()[0] + margin
    xmax = slc.get_right()[0] - margin
    ymin = slc.get_bottom()[1] + margin
    ymax = slc.get_top()[1] - margin
    kept = []
    for seg in n.segs:
        c = S00G7Hook._clip_segment(seg.get_start(), seg.get_end(), xmin, xmax, ymin, ymax)
        if c is not None and np.linalg.norm(c[1] - c[0]) > 0.03:
            seg.put_start_and_end_on(c[0], c[1])
            kept.append(seg)
    n.branches = VGroup(*kept)
    n.segs = kept
    n.submobjects = [n.branches, n.soma]
    return n


def make_tree(base, seed=7, scale=1.0, color=SLATE, stroke=2.6, opacity=0.45):
    """Leafless tree outline for the crowded-forest analogy in s02."""
    rng = np.random.default_rng(seed)
    segs = _branch_segments(
        base, PI / 2 + rng.uniform(-0.1, 0.1), 0.72 * scale, 3, rng,
        spread=0.55, decay=0.68, w=stroke, color=color, opacity=opacity
    )
    g = VGroup(*[s[1] for s in segs])
    g.segs = [s[1] for s in segs]
    g.depths = [s[0] for s in segs]  # 3=trunk, 2/1=branches, 0=twigs
    return g


def make_growth_cone(tip_pos=(0, 0, 0), stem_dir=RIGHT, scale=1.0, color=INK_BLACK):
    """Stationary swollen spiky growth cone club at the end of a fiber."""
    c = np.array(tip_pos, dtype=float)
    d = np.array(stem_dir, dtype=float)
    d = d / max(np.linalg.norm(d), 1e-6)
    perp = np.array([-d[1], d[0], 0.0])

    stem = Line(c - d * 1.1 * scale, c - d * 0.15 * scale, color=color, stroke_width=5.5 * scale)
    stem.set_cap_style(CapStyleType.ROUND)
    # Swollen club polygon with spiky filopodia projections
    pts = [
        c - d * 0.22 * scale + perp * 0.08 * scale,
        c - d * 0.04 * scale + perp * 0.24 * scale,
        c + d * 0.34 * scale + perp * 0.36 * scale,  # spike 1
        c + d * 0.14 * scale + perp * 0.16 * scale,
        c + d * 0.50 * scale + perp * 0.12 * scale,  # spike 2
        c + d * 0.22 * scale + perp * 0.00 * scale,
        c + d * 0.54 * scale - perp * 0.08 * scale,  # spike 3
        c + d * 0.18 * scale - perp * 0.14 * scale,
        c + d * 0.38 * scale - perp * 0.34 * scale,  # spike 4
        c - d * 0.02 * scale - perp * 0.22 * scale,
        c - d * 0.22 * scale - perp * 0.08 * scale,
    ]
    club = Polygon(*pts, fill_color=color, fill_opacity=1.0, stroke_color=color, stroke_width=1.5)
    return VGroup(stem, club)


def junction_picture(center=(0, 0, 0), scale=1.0):
    """Zoomed unresolved junction where two jet-black branches appear to touch."""
    c = np.array(center, dtype=float)
    b1 = CubicBezier(
        c + np.array([-1.8, -0.7, 0]) * scale,
        c + np.array([-0.8, -0.15, 0]) * scale,
        c + np.array([-0.3, 0.02, 0]) * scale,
        c + np.array([0.004, 0.0, 0]) * scale,
        color=INK_BLACK, stroke_width=12 * scale
    )
    b2 = CubicBezier(
        c + np.array([1.8, 0.68, 0]) * scale,
        c + np.array([0.82, 0.14, 0]) * scale,
        c + np.array([0.30, -0.02, 0]) * scale,
        c + np.array([-0.004, 0.0, 0]) * scale,
        color=INK_BLACK, stroke_width=12 * scale
    )
    # Soft coral diffraction halo around the unresolved contact
    halo_outer = Circle(radius=0.68 * scale, fill_color=CORAL, fill_opacity=0.22, stroke_width=0).move_to(c)
    halo_inner = Circle(radius=0.40 * scale, fill_color=CORAL, fill_opacity=0.35, stroke_width=0).move_to(c)
    g = VGroup(halo_outer, halo_inner, b1, b2)
    g.halo = VGroup(halo_outer, halo_inner)
    g.branches = VGroup(b1, b2)
    return g


def blur_profile_curve(x_vals, sep, sigma=0.42):
    """Computed sum of two Gaussians representing diffraction-limited light microscopy blur."""
    return 0.55 * (np.exp(-((x_vals - sep / 2) ** 2) / (2 * sigma ** 2))
                   + np.exp(-((x_vals + sep / 2) ** 2) / (2 * sigma ** 2)))


# ================================================================== SCENES
class S00G7Hook(SpokenScene):
    """Hook: dense tangled nerve cells inside illuminated pale cream slice; one trace gets lost."""

    @staticmethod
    def _clip_segment(p0, p1, xmin, xmax, ymin, ymax):
        """Liang-Barsky line segment clip strictly inside [xmin,xmax]x[ymin,ymax]."""
        x0, y0 = p0[0], p0[1]
        x1, y1 = p1[0], p1[1]
        dx, dy = x1 - x0, y1 - y0
        t0, t1 = 0.0, 1.0
        for p, q in ((-dx, x0 - xmin), (dx, xmax - x0), (-dy, y0 - ymin), (dy, ymax - y0)):
            if abs(p) < 1e-9:
                if q < 0:
                    return None
            else:
                r = q / p
                if p < 0:
                    if r > t1:
                        return None
                    if r > t0:
                        t0 = r
                else:
                    if r < t0:
                        return None
                    if r < t1:
                        t1 = r
        return (
            np.array([x0 + t0 * dx, y0 + t0 * dy, 0.0]),
            np.array([x0 + t1 * dx, y0 + t1 * dy, 0.0]),
        )

    def construct(self):
        badge = level_badge(0)
        slc = brain_slice(center=(0.65, -0.30, 0), width=9.0, height=4.9)
        stag = scope_tag("schematic")

        # Strict inner bounds so no upper/side/lower branch ever pokes past the rounded cream slice
        xmin = slc.get_left()[0] + 0.22
        xmax = slc.get_right()[0] - 0.22
        ymin = slc.get_bottom()[1] + 0.22
        ymax = slc.get_top()[1] - 0.22

        # 16 deterministic tangled slate-gray nerve cells across 3 depth layers
        rng = np.random.default_rng(42)
        layers = [VGroup(), VGroup(), VGroup()]
        coords = [
            (-2.55, -1.35), (-1.20, 0.55), (0.15, -1.05), (1.45, 0.60), (2.95, -0.65), (3.55, 0.72),
            (-1.90, -0.15), (-0.30, 0.05), (0.85, -0.10), (2.25, -0.25), (-0.75, -1.55), (1.20, -1.45),
            (-2.25, 0.85), (0.45, 0.88), (2.65, 0.85), (3.35, -1.55),
        ]
        for i, (x, y) in enumerate(coords):
            li = i % 3
            cx = float(np.clip(x + rng.uniform(-0.14, 0.14), xmin + 0.35, xmax - 0.35))
            cy = float(np.clip(y + rng.uniform(-0.12, 0.12), ymin + 0.35, ymax - 0.35))
            n = make_neuron(
                (cx, cy, 0),
                seed=100 + i, scale=0.84 + 0.10 * li, color=SLATE,
                stroke=3.6, opacity=0.42 + 0.18 * li, soma_r=0.13, n_dendrites=5
            )
            # Clip every branch segment strictly inside the slice rectangle
            kept_segs = VGroup()
            for seg in n.segs:
                clipped = self._clip_segment(seg.get_start(), seg.get_end(), xmin, xmax, ymin, ymax)
                if clipped is not None and np.linalg.norm(clipped[1] - clipped[0]) > 0.03:
                    seg.put_start_and_end_on(clipped[0], clipped[1])
                    kept_segs.add(seg)
            n_clipped = VGroup(kept_segs, n.soma)
            layers[li].add(n_clipped)

        all_neurons = VGroup(*layers)
        # Hero thread to try tracing (a polyline woven through the tangle inside the slice)
        trace_pts = [
            [-0.45, 0.05, 0], [0.00, 0.42, 0], [0.40, 0.30, 0], [0.75, 0.02, 0],
            [1.12, 0.25, 0], [1.55, 0.00, 0], [1.92, -0.25, 0]
        ]
        trace_path = VMobject(color=CORAL, stroke_width=6.5)
        trace_path.set_points_smoothly([np.array(p) for p in trace_pts])

        q_chip = chip("?", color=GOLD, size=46, pad=0.28, fill_opacity=0.22)
        q_chip.move_to([5.72, -0.30, 0])

        self.add(slc, all_neurons, stag)

        # Continuous depth-focus shift during the opening sentence (computed per-layer opacity)
        focus = ValueTracker(0.0)
        for li, grp in enumerate(layers):
            target_z = li / 2.0

            def mk_up(g=grp, tz=target_z):
                def upd(mob):
                    d = abs(focus.get_value() - tz)
                    mob.set_opacity(np.clip(0.95 - 0.55 * d, 0.30, 0.95))
                return upd
            grp.add_updater(mk_up())

        # LEVEL BADGE fades in on its bottom rung, 'Grade 7'
        self.play(FadeIn(badge, run_time=0.45))
        self.play(focus.animate.set_value(1.0), run_time=max(0.4, self.t_of("trace the shape") - self.elapsed() - 0.15), rate_func=smooth)

        self.at("trace the shape")
        self.play(Create(trace_path), run_time=1.05, rate_func=linear)
        self.play(
            FadeOut(trace_path, run_time=0.45),
            FadeIn(q_chip, scale=0.85, run_time=0.45),
        )
        # Gentle focus return while holding the question
        self.play(focus.animate.set_value(0.2), run_time=max(0.2, self.narration_s - self.elapsed()), rate_func=smooth)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Golgi Stain, From Sparse Ink to Limits"


class S02G7Analogy(SpokenScene):
    """NO blank opening frame: crowded slate nerve cells inside cream slice -> all darken to tangle -> reset -> 3 cells darken completely."""

    @staticmethod
    def _clip_segment(p0, p1, xmin, xmax, ymin, ymax):
        x0, y0 = p0[0], p0[1]
        x1, y1 = p1[0], p1[1]
        dx, dy = x1 - x0, y1 - y0
        t0, t1 = 0.0, 1.0
        for p, q in ((-dx, x0 - xmin), (dx, xmax - x0), (-dy, y0 - ymin), (dy, ymax - y0)):
            if abs(p) < 1e-9:
                if q < 0:
                    return None
            else:
                r = q / p
                if p < 0:
                    if r > t1:
                        return None
                    if r > t0:
                        t0 = r
                else:
                    if r < t0:
                        return None
                    if r < t1:
                        t1 = r
        return (
            np.array([x0 + t0 * dx, y0 + t0 * dy, 0.0]),
            np.array([x0 + t1 * dx, y0 + t1 * dy, 0.0]),
        )

    def construct(self):
        badge = level_badge(0)
        slc = brain_slice(center=(0.65, -0.32, 0), width=9.4, height=5.0)
        stag = scope_tag("schematic")
        stain_lbl = T("Golgi stain", size=34, color=GOLD, weight=BOLD).move_to([-1.65, 2.75, 0])

        xmin = slc.get_left()[0] + 0.20
        xmax = slc.get_right()[0] - 0.20
        ymin = slc.get_bottom()[1] + 0.20
        ymax = slc.get_top()[1] - 0.20

        # Organic scattered nerve cells with varied orientations & overlapping branches (no stiff column grid)
        rng = np.random.default_rng(314)
        coords = [
            # Kept hero cells placed clearly at center-left, upper-right, lower-center
            (-1.95, -0.15), (3.15, 0.92), (0.85, -1.55),
            # Dense interlacing background tangle filling every corridor organically
            (-3.25, 1.05), (-2.65, -1.55), (-1.45, 1.18), (-0.62, -0.85), (-0.35, 0.42),
            (0.28, 1.25), (0.55, -0.12), (1.35, 0.72), (1.85, -0.45), (2.45, -1.62),
            (3.45, -0.32), (4.05, 0.45), (4.15, -1.25), (-3.15, -0.35), (-1.05, -1.72),
            (-0.12, -1.85), (1.78, 1.38), (2.32, 0.18), (-2.25, 0.78), (0.05, 0.92),
            (1.15, -0.78), (2.85, -0.92), (-1.55, -0.92), (3.85, 1.35), (-0.95, 0.08),
            (0.92, 0.35), (3.08, 0.12),
        ]
        keep_idx = [0, 1, 2]

        neurons = []
        for i, (x, y) in enumerate(coords):
            sc = (1.06 if i in keep_idx else float(rng.uniform(0.84, 1.18)))
            n_den = int(rng.integers(4, 7))
            n = make_neuron(
                (x, y, 0), seed=310 + i, scale=sc,
                color=SLATE, stroke=3.4, opacity=0.46, soma_r=0.12, n_dendrites=n_den,
            )
            # Rotate non-hero cells organically so they don't read as cloned vertical stamps
            rot = rng.uniform(-0.35, 0.35) if i in keep_idx else rng.uniform(0, TAU)
            n.rotate(rot, about_point=np.array([x, y, 0.0]))
            # Clip every branch segment strictly inside the cream slice
            kept_segs = []
            for seg in n.segs:
                clipped = self._clip_segment(seg.get_start(), seg.get_end(), xmin, xmax, ymin, ymax)
                if clipped is not None and np.linalg.norm(clipped[1] - clipped[0]) > 0.03:
                    seg.put_start_and_end_on(clipped[0], clipped[1])
                    kept_segs.append(seg)
            n.branches = VGroup(*kept_segs)
            n.segs = kept_segs
            n.submobjects = [n.branches, n.soma]
            neurons.append(n)

        all_neurons = VGroup(*neurons)

        # Frame 0 immediately populated (no blank beige rectangle!)
        self.add(badge, slc, all_neurons, stag)

        self.at("the golgi stain")
        self.play(FadeIn(stain_lbl, shift=DOWN * 0.1), run_time=0.55)

        # On 'Stain every nerve cell', all cells darken simultaneously in place to JET BLACK tangle
        self.at("stain every nerve cell")
        tangle_chip = chip("all stained: tangled", color=CORAL, size=24, pad=0.16, fill_opacity=0.22)
        tangle_chip.move_to([1.85, -3.16, 0])
        self.play(
            *[n.soma.animate.set_fill(INK_BLACK, opacity=1.0).set_stroke(INK_BLACK, opacity=1.0) for n in neurons],
            *[seg.animate.set_stroke(color=INK_BLACK, opacity=1.0, width=4.4) for n in neurons for seg in n.segs],
            FadeIn(tangle_chip, shift=UP * 0.1),
            run_time=1.35,
            rate_func=smooth,
        )

        # Reset smoothly to faint outlines AND immediately clear the contradicting 'all stained: tangled' pill
        self.at("instead a few cells")
        reset_anims = [FadeOut(tangle_chip, run_time=0.45)]
        for n in neurons:
            reset_anims.append(n.soma.animate.set_fill(SLATE, opacity=0.15).set_stroke(SLATE, opacity=0.15))
            for seg in n.segs:
                reset_anims.append(seg.animate.set_stroke(color=SLATE, opacity=0.15, width=2.0))
        self.play(*reset_anims, run_time=0.55, rate_func=smooth)

        # Each selected cell darkens across body and finest branches together (no traveling fill wave)
        for idx in keep_idx:
            kn = neurons[idx]
            self.play(
                kn.soma.animate.set_fill(INK_BLACK, opacity=1.0).set_stroke(INK_BLACK, opacity=1.0),
                *[seg.animate.set_stroke(color=INK_BLACK, opacity=1.0, width=4.5) for seg in kn.segs],
                run_time=0.58,
                rate_func=smooth,
            )

        # On 'each whole shape stands out', fade in TEAL 'sparse stain: readable' + gentle breathing contrast
        self.at("each whole shape")
        sparse_chip = chip("sparse stain: readable", color=TEAL, size=24, pad=0.16, fill_opacity=0.22)
        sparse_chip.move_to([1.85, -3.16, 0])
        kept = VGroup(*[neurons[i] for i in keep_idx])
        self.play(FadeIn(sparse_chip, shift=UP * 0.08), run_time=0.45)
        rem = max(0.3, self.narration_s - self.elapsed())
        self.play(kept.animate.scale(1.03), rate_func=there_and_back, run_time=min(1.6, rem))
        self.finish()


class S03HsChemistry(SpokenScene):
    """Chemistry steps: preserved -> chromate amber wash -> silver-white wash -> black deposits block light."""

    def construct(self):
        badge = level_badge(0)
        slc = brain_slice(center=(0.65, -0.15, 0), width=8.7, height=4.7)
        stag = scope_tag("schematic")

        # Stationary unstained neurons
        n_positions = [
            (-1.9, 0.4), (-0.7, -0.8), (0.5, 0.7), (1.7, -0.5), (2.8, 0.6), (3.5, -0.9),
            (-2.3, -1.1), (-0.1, 0.1), (1.2, 1.0), (2.4, -1.2),
        ]
        neurons = [
            make_neuron((x, y, 0), seed=400 + i, scale=0.92, color=SLATE, stroke=3.4, opacity=0.45, soma_r=0.13)
            for i, (x, y) in enumerate(n_positions)
        ]
        for _n in neurons:
            clip_neuron_to_slice(_n, slc)
        stained_idx = [1, 4, 7]  # 3 cells that form silver chromate deposits
        deposits = VGroup(*[
            make_neuron(n_positions[idx] + (0,), seed=400 + idx, scale=0.92, color=INK_BLACK,
                        stroke=4.8, opacity=1.0, soma_r=0.15)
            for idx in stained_idx
        ])
        for _n in deposits:
            clip_neuron_to_slice(_n, slc)

        # Rising soft light beams strictly inside the cream slice (continuous motion + clear blocking)
        ray_xs = np.linspace(-2.95, 4.25, 10)
        ray_phase = ValueTracker(0.0)
        blocked_mode = ValueTracker(0.0)

        # Precompute exact lowest blocking y-coordinate for each beam against all 3 stained deposits
        ray_stop_ys = {}
        y_bot = slc.get_bottom()[1] + 0.08
        y_top = slc.get_top()[1] - 0.08
        beam_half_w = 0.16
        for rx in ray_xs:
            min_y = y_top
            for dep in deposits:
                sc = dep.soma.get_center()
                sr = dep.soma.width / 2.0 + 0.05
                if abs(rx - sc[0]) <= sr + beam_half_w:
                    dy = np.sqrt(max(0.0, sr ** 2 - min(sr, abs(rx - sc[0])) ** 2))
                    min_y = min(min_y, sc[1] - dy)
                for seg in dep.segs:
                    p0 = seg.get_start()
                    p1 = seg.get_end()
                    x0, y0 = p0[0], p0[1]
                    x1, y1 = p1[0], p1[1]
                    lo, hi = min(x0, x1) - beam_half_w * 0.7, max(x0, x1) + beam_half_w * 0.7
                    if lo <= rx <= hi:
                        if abs(x1 - x0) > 1e-4:
                            t = np.clip((rx - x0) / (x1 - x0), 0.0, 1.0)
                            hy = y0 + t * (y1 - y0)
                        else:
                            hy = min(y0, y1)
                        min_y = min(min_y, hy - 0.04)
            ray_stop_ys[float(rx)] = max(y_bot + 0.35, min_y)

        def mk_rays():
            ph = ray_phase.get_value() % 1.0
            bm = blocked_mode.get_value()
            g = VGroup()
            for idx_r, rx in enumerate(ray_xs):
                target_stop = ray_stop_ys[float(rx)]
                is_blocked = target_stop < y_top - 0.25
                stop_y = y_top - bm * (y_top - target_stop)
                h_col = max(0.04, stop_y - y_bot)
                # Dim blocked column slightly and leave a clear shadow gap above the deposit
                col_op = (0.14 - 0.06 * bm) if is_blocked else (0.14 + 0.08 * bm)
                beam_rect = Rectangle(
                    width=beam_half_w * 2, height=h_col,
                    fill_color="#F4C75E", fill_opacity=col_op, stroke_width=0,
                ).move_to([rx, y_bot + h_col / 2.0, 0])
                beam_rect.layout_ok = True
                g.add(beam_rect)

                # Clear shadow band above blocked deposits once 'blocks light' is active
                if is_blocked and bm > 0.05 and y_top - stop_y > 0.08:
                    sh_h = y_top - stop_y
                    shadow = Rectangle(
                        width=beam_half_w * 2.1, height=sh_h,
                        fill_color=SLATE, fill_opacity=0.22 * bm, stroke_width=0,
                    ).move_to([rx, stop_y + sh_h / 2.0, 0])
                    shadow.layout_ok = True
                    g.add(shadow)

                # Rising bright light pulses (unmistakably rising upward, stopping at deposit underside)
                n_pulses = 3
                for k in range(n_pulses):
                    frac = (k / n_pulses + ph + idx_r * 0.11) % 1.0
                    py = y_bot + frac * (y_top - y_bot)
                    if py > stop_y - 0.12:
                        continue
                    pulse_op = (0.78 - 0.30 * bm) if is_blocked else (0.85 + 0.14 * bm)
                    pulse = Polygon(
                        [rx - beam_half_w * 0.85, py - 0.11, 0],
                        [rx, py + 0.14, 0],
                        [rx + beam_half_w * 0.85, py - 0.11, 0],
                        [rx, py + 0.01, 0],
                        fill_color="#FFE082", fill_opacity=pulse_op,
                        stroke_color="#D4941E", stroke_width=0.9, stroke_opacity=pulse_op * 0.55,
                    )
                    pulse.layout_ok = True
                    g.add(pulse)
            return g

        rays = always_redraw(mk_rays)
        rays.layout_ok = True

        # Add base layers
        self.add(badge, slc, rays, VGroup(*neurons), stag)
        ray_phase.add_updater(lambda m, dt: m.increment_value(dt * 0.52))
        self.add(ray_phase)

        # Hop to High school on first words
        self.at("how does it")
        badge_hop(self, badge, 1, run_time=0.6)

        preserved_tag = chip("preserved", color=TEXT, size=26, pad=0.16, fill_opacity=0.18).move_to([0.65, 2.75, 0])
        self.at("first preserved")
        self.play(FadeIn(preserved_tag, shift=DOWN * 0.1), run_time=0.45)

        # Chromate amber wash sweeping left to right strictly inside the tissue slice
        self.at("chromate")
        slice_left_x = slc.get_left()[0]
        slice_cy = slc.get_center()[1]
        amber_prog = ValueTracker(0.01)

        def mk_amber():
            w = max(0.04, 8.7 * amber_prog.get_value())
            r = RoundedRectangle(corner_radius=0.22, width=w, height=4.7,
                                 fill_color=AMBER, fill_opacity=0.30, stroke_width=0)
            r.move_to([slice_left_x + w / 2, slice_cy, 0])
            r.layout_ok = True
            return r

        amber_wash = always_redraw(mk_amber)
        amber_lbl = T("chromate", size=28, color="#F6C465", weight=BOLD).move_to([3.55, 2.75, 0])
        self.add(amber_wash)
        self.play(
            amber_prog.animate.set_value(1.0),
            FadeIn(amber_lbl, run_time=0.3),
            run_time=1.0, rate_func=smooth
        )

        # Silver-white wash following strictly inside the tissue slice
        self.at("then in silver")
        silver_prog = ValueTracker(0.01)

        def mk_silver():
            w = max(0.04, 8.7 * silver_prog.get_value())
            r = RoundedRectangle(corner_radius=0.22, width=w, height=4.7,
                                 fill_color=SILVER_WHITE, fill_opacity=0.30, stroke_width=0)
            r.move_to([slice_left_x + w / 2, slice_cy, 0])
            r.layout_ok = True
            return r

        silver_wash = always_redraw(mk_silver)
        silver_lbl = T("silver", size=28, color=SILVER_WHITE, weight=BOLD).move_to([3.55, 2.75, 0])
        self.add(silver_wash)
        self.play(
            silver_prog.animate.set_value(1.0),
            swap(amber_lbl, silver_lbl, run_time=0.4),
            run_time=1.0, rate_func=smooth
        )

        # Reaction forms dark jet-black solid silver chromate deposits inside 3 cells
        # Pill points directly to the lower-left black deposit soma with a crisp leader arrow
        self.at("the two react")
        dep_lbl = chip("silver chromate", color=INK_BLACK, size=24, pad=0.14, fill_opacity=0.9)
        dep_lbl[0].set_fill(SLICE_CREAM, opacity=0.98).set_stroke(INK_BLACK, width=2.2)
        dep_lbl[1].set_color(INK_BLACK)
        dep_lbl.move_to([1.35, -2.00, 0])
        dep_target = deposits[0].soma.get_center() + RIGHT * 0.16 + DOWN * 0.08
        dep_arrow = Arrow(
            dep_lbl.get_left() + UP * 0.10, dep_target,
            color=INK_BLACK, stroke_width=3.2, buff=0.05, max_tip_length_to_length_ratio=0.14,
        )
        dep_arrow.layout_ok = True
        amber_wash.clear_updaters()
        silver_wash.clear_updaters()
        self.play(
            FadeOut(amber_wash, run_time=0.5),
            FadeOut(silver_wash, run_time=0.5),
            FadeOut(silver_lbl, run_time=0.35),
            FadeIn(deposits, run_time=0.8),
            FadeIn(dep_lbl, run_time=0.5),
            Create(dep_arrow, run_time=0.5),
        )

        # Replace 'preserved' cleanly with boxed 'blocks light' pill as rising beams dim/stop at deposits
        # Explicitly drive ray_phase through the hold before and after 'blocks light' so beams visibly rise continuously
        ray_phase.clear_updaters()
        wait_before_block = max(0.05, self.t_of("blocks light") - self.elapsed())
        if wait_before_block > 0.1:
            self.play(ray_phase.animate.increment_value(wait_before_block * 0.48), run_time=wait_before_block, rate_func=linear)
        self.at("blocks light")
        block_lbl = chip("blocks light", color=GOLD, size=26, pad=0.16, fill_opacity=0.22).move_to([0.65, 2.75, 0])
        self.play(
            blocked_mode.animate.set_value(1.0),
            ray_phase.animate.increment_value(0.75 * 0.48),
            swap(preserved_tag, block_lbl, run_time=0.4),
            run_time=0.75,
            rate_func=linear,
        )
        # Keep the light beams visibly rising through the end of the scene
        rem = max(0.2, self.narration_s - self.elapsed())
        self.play(ray_phase.animate.increment_value(rem * 0.48), run_time=rem, rate_func=linear)
        self.finish()


class S04HsSparse(SpokenScene):
    """Sparse unpredictable filling: distributed spots appear simultaneously and merge; zoom to one hero."""

    def construct(self):
        badge = level_badge(1)
        slc = brain_slice(center=(0.65, -0.2, 0), width=8.7, height=4.9)
        stag = scope_tag("schematic")

        rng = np.random.default_rng(77)
        bg_coords = []
        for row in range(4):
            for col in range(6):
                x = -2.9 + col * 1.42 + rng.uniform(-0.22, 0.22)
                y = -1.9 + row * 1.15 + rng.uniform(-0.18, 0.18)
                bg_coords.append((x, y))

        bg_neurons = VGroup(*[
            make_neuron((x, y, 0), seed=500 + i, scale=0.72, color=SLATE, stroke=2.4, opacity=0.38, soma_r=0.10)
            for i, (x, y) in enumerate(bg_coords)
        ])

        # 3 scattered cells to stain (index 14 is central hero)
        pick = [1, 14, 21]
        hero_pos = np.array([bg_coords[14][0], bg_coords[14][1], 0.0])
        black_neurons = VGroup(*[
            make_neuron((bg_coords[idx][0], bg_coords[idx][1], 0), seed=500 + idx,
                        scale=0.82 if idx == 14 else 0.72, color=INK_BLACK, stroke=4.2, opacity=1.0, soma_r=0.12)
            for idx in pick
        ])
        for _n in list(bg_neurons) + list(black_neurons):
            clip_neuron_to_slice(_n, slc)
        hero_black = black_neurons[1]

        # Build distributed irregular spots across soma + branches (no traveling front!)
        spot_groups = [[], [], []]
        for gi, bn in enumerate(black_neurons):
            for seg in bn.segs:
                mid = (seg.get_start() + seg.get_end()) / 2
                d = Dot(mid, radius=0.055, color=INK_BLACK)
                spot_groups[gi].append(d)
            spot_groups[gi].append(Dot(bn.soma.get_center(), radius=0.09, color=INK_BLACK))
        all_spots = VGroup(*[d for grp in spot_groups for d in grp])

        neurons_layer = VGroup(bg_neurons, black_neurons)
        self.add(badge, slc, bg_neurons, stag)

        self.at("small unpredictable fraction")
        self.play(
            LaggedStart(*[FadeIn(d, scale=1.2) for d in all_spots], lag_ratio=0.02, run_time=1.8),
        )
        # Merge spots into nearly fully black neurons, then remove spot objects completely
        self.play(
            FadeOut(all_spots, run_time=0.5),
            FadeIn(black_neurons, run_time=0.9),
        )
        self.remove(all_spots)

        # Gentle zoom onto the hero black neuron while keeping the pale cream slice fixed
        self.at("each fills almost")
        others = VGroup(black_neurons[0], black_neurons[2], bg_neurons)
        hero_target = np.array([0.65, -0.35, 0.0])
        self.play(
            others.animate.set_opacity(0.18),
            hero_black.animate.scale(2.05).move_to(hero_target),
            run_time=1.8, rate_func=smooth
        )

        # Labels 'cell body' and 'branches' placed cleanly in open cream space
        self.at("body and long")
        soma_c = hero_black.soma.get_center()
        body_lbl = T("cell body", size=28, color=DARK_TEXT, weight=BOLD).move_to([3.35, -0.55, 0])
        body_arr = Arrow(body_lbl.get_left() + LEFT * 0.08, soma_c + RIGHT * 0.32,
                         color=DARK_TEXT, stroke_width=3.2, buff=0.04, max_tip_length_to_length_ratio=0.18)
        br_lbl = T("branches", size=28, color=DARK_TEXT, weight=BOLD).move_to([-2.15, 0.95, 0])
        # aim at the midpoint of a long black branch of the hero, on its left/upper side
        cand = [sg for sg in hero_black.segs
                if (sg.get_start()[0] + sg.get_end()[0]) / 2 < soma_c[0] - 0.2
                and (sg.get_start()[1] + sg.get_end()[1]) / 2 > soma_c[1] - 0.2]
        cand = cand or list(hero_black.segs)
        tgt_seg = max(cand, key=lambda sg: np.linalg.norm(sg.get_end() - sg.get_start()))
        br_tip = (tgt_seg.get_start() + tgt_seg.get_end()) / 2
        br_arr = Arrow(br_lbl.get_right() + RIGHT * 0.08, br_tip,
                       color=DARK_TEXT, stroke_width=3.2, buff=0.04, max_tip_length_to_length_ratio=0.18)
        self.play(
            FadeIn(body_lbl), Create(body_arr),
            FadeIn(br_lbl), Create(br_arr),
            run_time=0.9,
        )

        # Dim unstained neighbors further so black neuron stands out crisply
        self.at("leaving most cells")
        self.play(others.animate.set_opacity(0.08), run_time=1.4)
        self.finish()


class S06ColReadout(SpokenScene):
    """Brightfield plate readout: cut edge with clear glass, second soma X crossing, focus rack, smooth ~200 nm PSF blur inset."""

    @staticmethod
    def _build_readout_plate(u_cut=0.865):
        """Composite a clean slice cut edge (clear glass beyond) and a second stained soma on the right half (in memory only)."""
        from PIL import ImageDraw
        im = Image.open(PLATE_GOLGI).convert("RGB")
        w, h = im.size
        arr = np.array(im, dtype=np.float32)

        # Measure exact v where the upper-right black branch intersects u_cut
        col = int(u_cut * w)
        gray = arr.mean(axis=2)
        dark = np.where(gray[:int(0.35 * h), col] < 65)[0]
        v_cut = float(np.median(dark) / h) if len(dark) else 0.19

        # Draw a second distinct stained neuron cell body (soma + short radiating dendrites) on the lower-right arm
        # at (u=0.77, v=0.64) so the X crossing at (0.635, 0.468) reads unmistakably as two separate neurons
        ink_layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        dr = ImageDraw.Draw(ink_layer)
        sx, sy = int(0.77 * w), int(0.64 * h)
        # Organic tapered soma blob
        dr.ellipse((sx - 28, sy - 24, sx + 28, sy + 24), fill=(18, 16, 15, 245))
        dr.ellipse((sx - 18, sy - 30, sx + 16, sy + 28), fill=(18, 16, 15, 245))
        # Short radiating dendrites matching the painted neuron style
        rng_d = np.random.default_rng(606)
        for base_ang in [0.45, 1.35, 2.20, 3.85, 4.95, 5.65]:
            ang = base_ang + rng_d.uniform(-0.14, 0.14)
            px, py = float(sx), float(sy)
            wid = 11
            for step in range(4):
                seg_l = rng_d.uniform(28, 44) * (0.82 ** step)
                nx = px + np.cos(ang) * seg_l
                ny = py + np.sin(ang) * seg_l
                dr.line((px, py, nx, ny), fill=(20, 18, 16, 235), width=max(2, wid))
                px, py = nx, ny
                ang += rng_d.uniform(-0.32, 0.32)
                wid = max(2, int(wid * 0.68))
                if step == 2:
                    sa = ang + rng_d.choice([-0.55, 0.55])
                    dr.line((px, py, px + np.cos(sa) * 28, py + np.sin(sa) * 28),
                            fill=(22, 20, 18, 220), width=2)
        ink_layer = ink_layer.filter(ImageFilter.GaussianBlur(radius=0.8))
        base_rgba = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
        base_rgba.alpha_composite(ink_layer)
        arr = np.array(base_rgba.convert("RGB"), dtype=np.float32)

        # Build an organic, slightly wavy vertical slice cut edge at u_cut with clear glass beyond
        yy, xx = np.mgrid[0:h, 0:w]
        wave = 0.004 * np.sin(yy / h * 15.0) + 0.002 * np.sin(yy / h * 37.0 + 0.7)
        cut_x = (u_cut + wave) * w
        dist_past = xx - cut_x

        # Clear cool-white glass beyond the cut edge
        glass_rgb = np.array([232.0, 238.0, 242.0], dtype=np.float32)
        # Soft edge vignette on far right of glass to harmonize with plate frame
        edge_vig = 1.0 - 0.12 * np.clip((xx / w - 0.94) / 0.06, 0.0, 1.0) ** 2
        glass_img = glass_rgb[None, None, :] * edge_vig[..., None]

        # Crisp bevel shadow right along the tissue thickness edge (makes the cut edge unmistakable)
        bevel = np.exp(-((dist_past + 5.0) / 8.0) ** 2) * (dist_past <= 1.5)
        arr = arr * (1.0 - 0.28 * bevel[..., None])

        # Sharp-blunt alpha transition across the cut edge (clips the branch bluntly right at u_cut!)
        alpha_glass = np.clip((dist_past + 1.0) / 2.2, 0.0, 1.0)[..., None]
        out = (arr * (1.0 - alpha_glass) + glass_img * alpha_glass).astype(np.uint8)
        return Image.fromarray(out), v_cut

    @staticmethod
    def _render_psf_panel(sep_u, pw=340, ph=128):
        """Smooth, banding-free 2D Gaussian PSF pair on BG (#0D1117)."""
        # Panel spans x in [-2.0, 2.0] scene-like units, y in [-0.75, 0.75]
        yy, xx = np.mgrid[0:ph, 0:pw]
        x = (xx / (pw - 1) - 0.5) * 4.0
        y = (yy / (ph - 1) - 0.5) * (4.0 * ph / pw)
        sigma = 0.34
        g1 = np.exp(-(((x + sep_u / 2.0) ** 2) + y ** 2) / (2.0 * sigma ** 2))
        g2 = np.exp(-(((x - sep_u / 2.0) ** 2) + y ** 2) / (2.0 * sigma ** 2))
        intensity = np.clip(g1 + g2, 0.0, 1.0) ** 0.85
        bg_rgb = np.array([13.0, 17.0, 23.0], dtype=np.float32)
        # Warm soft white core with subtle coral outer diffraction tint
        hi_rgb = np.array([250.0, 248.0, 244.0], dtype=np.float32)
        rgb = bg_rgb[None, None, :] + (hi_rgb - bg_rgb)[None, None, :] * intensity[..., None]
        return ImageMobject(np.clip(rgb, 0, 255).astype(np.uint8))

    def construct(self):
        badge = level_badge(1)

        u_cut = 0.865
        base_im, v_cut = self._build_readout_plate(u_cut=u_cut)
        w, h = base_im.size

        def _make_focus_im(im, uc, vc, rx, ry, br):
            blurred = im.filter(ImageFilter.GaussianBlur(radius=br))
            yy, xx = np.mgrid[0:h, 0:w]
            dist = ((xx / w - uc) / rx) ** 2 + ((yy / h - vc) / ry) ** 2
            alpha = np.clip((dist - 0.55) / 0.85, 0.0, 1.0)
            out = (np.array(im, dtype=np.float32) * (1.0 - alpha[..., None])
                   + np.array(blurred, dtype=np.float32) * alpha[..., None]).astype(np.uint8)
            return Image.fromarray(out)

        p_center = (1.15, -0.32, 0)
        p_h = 5.38
        plate_sharp = ImageMobject(np.array(base_im))
        plate_sharp.height = p_h
        plate_sharp.move_to(p_center)

        plate_left_f = ImageMobject(np.array(_make_focus_im(base_im, 0.14, 0.38, 0.16, 0.30, 8.0)))
        plate_left_f.height = p_h
        plate_left_f.move_to(p_center)

        plate_right_f = ImageMobject(np.array(_make_focus_im(base_im, 0.68, 0.52, 0.25, 0.32, 8.0)))
        plate_right_f.height = p_h
        plate_right_f.move_to(p_center)

        fr = framed_plate(plate_sharp, color=SLICE_EDGE, stroke_width=2.8, corner_radius=0.16)

        slice_pill = chip("stained slice", color=SLICE_CREAM, size=22, pad=0.12, fill_opacity=0.88)
        slice_pill[0].set_fill(BG, opacity=0.86).set_stroke(SLICE_EDGE, width=2.0)
        slice_pill[1].set_color(SLICE_CREAM)
        slice_pill.move_to([plate_sharp.get_left()[0] + 1.25, plate_sharp.get_bottom()[1] + 0.38, 0])
        slice_pill.layout_ok = True

        self.add(badge, plate_sharp, fr, slice_pill)

        # Hop High school -> College on first words
        self.at("how do you")
        badge_hop(self, badge, 2, run_time=0.6)

        # Focus up and down across the plate
        self.at("it is thick")
        refocus_chip = chip("thick section: refocus", color=TEAL, size=22, pad=0.12, fill_opacity=0.22)
        refocus_chip.move_to([3.75, 2.78, 0])
        self.play(
            FadeIn(refocus_chip, shift=DOWN * 0.08),
            FadeIn(plate_left_f, run_time=0.55),
            run_time=0.55,
        )
        self.play(
            FadeOut(plate_left_f, run_time=0.65),
            FadeIn(plate_right_f, run_time=0.65),
            run_time=0.65,
        )
        self.play(FadeOut(plate_right_f, run_time=0.45), run_time=0.45)

        # Whole black cell (complete neuron in left third: soma at u=0.133, v=0.390)
        self.at("whole black cell")
        wc_pos = plate_coord(plate_sharp, 0.133, 0.390)
        wc_circle = Circle(radius=0.92, color=GOLD, stroke_width=4.0).move_to(wc_pos)
        wc_circle.layout_ok = True
        wc_pill = chip("whole cell", color=GOLD, size=26, pad=0.14, fill_opacity=0.90)
        wc_pill[0].set_fill(BG, opacity=0.92).set_stroke(GOLD, width=2.4)
        wc_pill[1].set_color(GOLD)
        wc_pill.move_to(wc_pos + DOWN * 1.48 + RIGHT * 0.45)
        wc_line = Line(wc_pill.get_top() + LEFT * 0.15, wc_circle.get_bottom() + RIGHT * 0.25,
                       color=GOLD, stroke_width=3.2)
        wc_line.layout_ok = True
        self.play(Create(wc_circle), Create(wc_line), FadeIn(wc_pill), run_time=0.65)

        # Cut branch stopping bluntly right at the visible slice cut edge (u_cut, v_cut) with clear glass beyond
        self.at("a branch cut")
        cb_pos = plate_coord(plate_sharp, u_cut, v_cut)
        cb_tick = Line(cb_pos + UP * 0.28, cb_pos + DOWN * 0.28, color=AMBER, stroke_width=5.5)
        cb_tick.layout_ok = True
        cb_pill = chip("cut branch", color=AMBER, size=26, pad=0.14, fill_opacity=0.90)
        cb_pill[0].set_fill(BG, opacity=0.92).set_stroke(AMBER, width=2.4)
        cb_pill[1].set_color(AMBER)
        cb_pill.move_to(cb_pos + LEFT * 1.80 + DOWN * 0.52)
        cb_line = Line(cb_pill.get_right(), cb_pos + LEFT * 0.08 + DOWN * 0.04, color=AMBER, stroke_width=3.0)
        cb_line.layout_ok = True
        self.play(Create(cb_tick), Create(cb_line), FadeIn(cb_pill), run_time=0.6)

        # Apparent touch around the X crossing of the two stained neurons (u=0.635, v=0.468)
        self.at("and two branches")
        at_pos = plate_coord(plate_sharp, 0.635, 0.468)
        at_ring = Circle(radius=0.58, color=TEAL, stroke_width=4.4).move_to(at_pos)
        at_ring.layout_ok = True
        at_pill = chip("apparent touch", color=TEAL, size=26, pad=0.14, fill_opacity=0.90)
        at_pill[0].set_fill(BG, opacity=0.92).set_stroke(TEAL, width=2.4)
        at_pill[1].set_color(TEAL)
        at_pill.move_to(at_pos + DOWN * 1.15 + LEFT * 0.55)
        self.play(Create(at_ring), FadeIn(at_pill), run_time=0.6)

        # Before 'Yet light blurs...', clear all labels/overlays except TEAL 'apparent touch' ring
        self.at("yet light blurs")
        self.play(
            FadeOut(refocus_chip),
            FadeOut(wc_circle), FadeOut(wc_line), FadeOut(wc_pill),
            FadeOut(cb_tick), FadeOut(cb_line), FadeOut(cb_pill),
            FadeOut(at_pill),
            FadeOut(slice_pill),
            run_time=0.4,
        )

        # Place inset card cleanly in the wide pale lower-left patch BELOW the left neuron's soma (no overlap!)
        dim_patch = RoundedRectangle(
            corner_radius=0.16, width=4.65, height=2.25,
            fill_color=BG, fill_opacity=0.96, stroke_color=CORAL, stroke_width=3.0,
        ).move_to([-0.55, -1.78, 0])

        panel_w = 4.00
        # 1.0 panel unit = 1.0 scene unit, so sep_u matches the coral bar's exact length!
        psf_img = self._render_psf_panel(1.65)
        psf_img.width = panel_w
        psf_img.move_to(dim_patch.get_center() + UP * 0.34)

        # Coral bar width exactly equals the ~200 nm merge threshold (sep_limit = 0.85 scene units)
        sep_limit = 0.85
        c_bar = Line(dim_patch.get_center() + DOWN * 0.28 + LEFT * sep_limit / 2,
                     dim_patch.get_center() + DOWN * 0.28 + RIGHT * sep_limit / 2,
                     color=CORAL, stroke_width=6.0)
        c_ticks = VGroup(
            Line(c_bar.get_left() + UP * 0.10, c_bar.get_left() + DOWN * 0.10, color=CORAL, stroke_width=3.5),
            Line(c_bar.get_right() + UP * 0.10, c_bar.get_right() + DOWN * 0.10, color=CORAL, stroke_width=3.5),
        )
        c_lbl = T("~200 nm limit (side to side)", size=24, color=CORAL, weight=BOLD).next_to(c_bar, DOWN, buff=0.22)

        self.play(FadeIn(dim_patch), FadeIn(psf_img), FadeIn(c_bar), FadeIn(c_ticks), FadeIn(c_lbl), run_time=0.45)

        def _update_psf(mob, alpha):
            s = smooth(alpha)
            cur_sep = 1.65 + (0.28 - 1.65) * s
            new_im = self._render_psf_panel(cur_sep)
            new_im.width = panel_w
            new_im.move_to(dim_patch.get_center() + UP * 0.34)
            mob.become(new_im)

        self.play(UpdateFromAlphaFunc(psf_img, _update_psf), run_time=2.0, rate_func=linear)
        self.finish()


class S07ColPredict(SpokenScene):
    """Zoomed plate_golgi_slice.png apparent-touch junction (still) + comparison chips + question banner."""

    def construct(self):
        badge = level_badge(2)

        # Exact zoomed crop around apparent-touch junction (u=0.635, v=0.468)
        crop_box = (0.46, 0.25, 0.81, 0.69)
        plate_zoom = load_plate(PLATE_GOLGI, crop=crop_box, height=4.05, center=(-2.05, -0.22, 0))
        fr = framed_plate(plate_zoom, color=TEAL, stroke_width=3.0, corner_radius=0.16)

        at_chip = chip("apparent touch", color=TEAL, size=22, pad=0.12, fill_opacity=0.88)
        at_chip[0].set_fill(BG, opacity=0.90).set_stroke(TEAL, width=2.2)
        at_chip[1].set_color(TEAL)
        at_chip.move_to([plate_zoom.get_left()[0] + 1.38, plate_zoom.get_top()[1] - 0.36, 0])
        at_chip.layout_ok = True

        self.add(badge, plate_zoom, fr, at_chip)

        # Comparison chips in the right third
        c_coral = chip("light blur: ~200 nm", color=CORAL, size=25, pad=0.16, fill_opacity=0.20)
        c_teal = chip("chemical synapse gap: ~20 nm", color=TEAL, size=23, pad=0.16, fill_opacity=0.20)
        chips = VGroup(c_coral, c_teal).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        chips.move_to([3.45, -0.22, 0])

        self.at("chemical synapse")
        self.play(FadeIn(c_coral, shift=LEFT * 0.12), run_time=0.55)
        self.play(FadeIn(c_teal, shift=LEFT * 0.12), run_time=0.55)

        q = question_card("Can light resolve this gap?", y=-2.85, size=32, color=GOLD, max_w=9.8)
        self.at("can this light")
        self.play(FadeIn(q.question, shift=UP * 0.1), run_time=0.6)
        self.finish()


class S08Pause(NarratedScene):
    """Silent 4.5 s predict pause holding the exact zoomed plate junction, chips, question, and slim progress bar."""

    def construct(self):
        crop_box = (0.46, 0.25, 0.81, 0.69)
        plate_zoom = load_plate(PLATE_GOLGI, crop=crop_box, height=4.05, center=(-2.05, -0.22, 0))
        fr = framed_plate(plate_zoom, color=TEAL, stroke_width=3.0, corner_radius=0.16)

        at_chip = chip("apparent touch", color=TEAL, size=22, pad=0.12, fill_opacity=0.88)
        at_chip[0].set_fill(BG, opacity=0.90).set_stroke(TEAL, width=2.2)
        at_chip[1].set_color(TEAL)
        at_chip.move_to([plate_zoom.get_left()[0] + 1.38, plate_zoom.get_top()[1] - 0.36, 0])
        at_chip.layout_ok = True

        c_coral = chip("light blur: ~200 nm", color=CORAL, size=25, pad=0.16, fill_opacity=0.20)
        c_teal = chip("chemical synapse gap: ~20 nm", color=TEAL, size=23, pad=0.16, fill_opacity=0.20)
        chips = VGroup(c_coral, c_teal).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        chips.move_to([3.45, -0.22, 0])

        q = question_card("Can light resolve this gap?", y=-2.85, size=32, color=GOLD, max_w=9.8)

        bar_bg = RoundedRectangle(corner_radius=0.05, width=9.4, height=0.12,
                                  fill_color=SLATE, fill_opacity=0.35, stroke_width=0).move_to([0, -3.45, 0])
        prog = ValueTracker(0.01)

        def mk_fill():
            w = max(0.06, 9.4 * prog.get_value())
            r = RoundedRectangle(corner_radius=0.05, width=w, height=0.12,
                                 fill_color=GOLD, fill_opacity=0.95, stroke_width=0)
            r.move_to([bar_bg.get_left()[0] + w / 2, -3.45, 0])
            r.layout_ok = True
            return r

        bar_fill = always_redraw(mk_fill)
        self.add(plate_zoom, fr, at_chip, chips, q, bar_bg, bar_fill)
        self.play(prog.animate.set_value(1.0), run_time=4.5, rate_func=linear)
        self.finish()


class S09ColAnswer(SpokenScene):
    """Blurred plate junction left; exact 10:1 scale bar synapse right; blur envelope; separate/fused thumbnails."""

    def construct(self):
        badge = level_badge(2)

        # Left third: exact blurred apparent-touch crop unchanged
        crop_box = (0.46, 0.25, 0.81, 0.69)
        plate_zoom = load_plate(PLATE_GOLGI, crop=crop_box, blur_radius=1.5, width=4.0, center=(-4.05, -0.15, 0))
        fr = framed_plate(plate_zoom, color=TEAL, stroke_width=2.8, corner_radius=0.16)
        view_chip = chip("light microscope view", color=TEXT, size=22, pad=0.12, fill_opacity=0.85)
        view_chip[0].set_fill(BG, opacity=0.88).set_stroke(SLATE, width=1.8)
        view_chip[1].set_color(TEXT)
        view_chip.move_to([plate_zoom.get_center()[0], plate_zoom.get_bottom()[1] - 0.38, 0])

        # Right two-thirds: dark-ground diagram with exact 10:1 scale (20 nm gap vs 200 nm bar)
        stag = T("schematic", size=22, color=SLATE).move_to([4.95, 2.55, 0])
        gap_w = 0.26          # 20 nm in scene units
        bar_w = gap_w * 10.0  # 200 nm = exactly 10× gap_w = 2.60 scene units
        syn_c = np.array([2.25, 0.95, 0.0])

        pre_mem = RoundedRectangle(corner_radius=0.14, width=1.18, height=1.25,
                                   fill_color=SLATE, fill_opacity=0.35, stroke_color=TEXT, stroke_width=2.4)
        pre_mem.move_to(syn_c + LEFT * (gap_w / 2 + 1.18 / 2))
        post_mem = RoundedRectangle(corner_radius=0.14, width=1.18, height=1.25,
                                    fill_color=SLATE, fill_opacity=0.35, stroke_color=TEXT, stroke_width=2.4)
        post_mem.move_to(syn_c + RIGHT * (gap_w / 2 + 1.18 / 2))
        gap_rect = Rectangle(width=gap_w, height=1.25, fill_color=TEAL, fill_opacity=0.92, stroke_width=0).move_to(syn_c)
        gap_lbl = T("20 nm gap", size=24, color=TEAL, weight=BOLD).next_to(gap_rect, UP, buff=0.16)

        coral_bar = Line(syn_c + DOWN * 0.95 + LEFT * bar_w / 2,
                         syn_c + DOWN * 0.95 + RIGHT * bar_w / 2,
                         color=CORAL, stroke_width=8.0)
        coral_ticks = VGroup(
            Line(coral_bar.get_left() + UP * 0.13, coral_bar.get_left() + DOWN * 0.13, color=CORAL, stroke_width=4),
            Line(coral_bar.get_right() + UP * 0.13, coral_bar.get_right() + DOWN * 0.13, color=CORAL, stroke_width=4),
        )
        bar_lbl = T("200 nm blur bar", size=25, color=CORAL, weight=BOLD).next_to(coral_bar, DOWN, buff=0.16)

        self.add(badge, plate_zoom, fr, view_chip, stag,
                 pre_mem, post_mem, gap_rect, gap_lbl, coral_bar, coral_ticks, bar_lbl)

        # On 'No' (ASR writes 'Now'), stamp crisp CORAL 'No' pill above the diagram
        no_pill = chip("No", color=CORAL, size=34, pad=0.18, fill_opacity=0.25)
        no_pill[0].set_fill(CORAL, opacity=0.24).set_stroke(CORAL, width=3.0)
        no_pill.move_to([2.25, 2.55, 0])
        self.at("now")
        self.play(FadeIn(no_pill, scale=0.85), run_time=0.4)

        # Build '200 nm ÷ 20 nm = 10' in large phone-readable type
        eq_200 = M("200 nm", size=34, color=CORAL).move_to([0.55, -1.35, 0])
        eq_div = M("÷ 20 nm", size=34, color=TEAL).next_to(eq_200, RIGHT, buff=0.22)
        eq_res = M("= 10", size=36, color=GOLD).next_to(eq_div, RIGHT, buff=0.22)

        self.at("200")
        self.play(FadeIn(eq_200), run_time=0.4)
        self.at("20")
        self.play(FadeIn(eq_div), run_time=0.4)
        self.at("10")
        self.play(FadeIn(eq_res), run_time=0.4)

        # On 'gap is 10 times smaller', smooth feathered CORAL blur envelope matches the 200 nm bar width
        # and stays cleanly contained vertically without touching '20 nm gap' or '200 nm blur bar'
        def _make_coral_blur_rgba(width_u, height_u, pw=320, ph=160, sigma_x=0.33, sigma_y=0.31):
            yy, xx = np.mgrid[0:ph, 0:pw]
            nx = (xx / (pw - 1) - 0.5) * 2.0
            ny = (yy / (ph - 1) - 0.5) * 2.0
            g = np.exp(-0.5 * ((nx / sigma_x) ** 2 + (ny / sigma_y) ** 2))
            # Soft opaque-ish center to mask the 20 nm gap cleanly, smoothly feathering to 0 at edges
            alpha = np.clip(g * 1.15, 0.0, 1.0) ** 0.9
            rgba = np.zeros((ph, pw, 4), dtype=np.uint8)
            rgba[..., 0] = 232
            rgba[..., 1] = 111
            rgba[..., 2] = 90
            rgba[..., 3] = (alpha * 255).astype(np.uint8)
            mob = ImageMobject(rgba)
            mob.width = width_u
            mob.height = height_u
            return mob

        self.at("gap is 10")
        syn_blur = _make_coral_blur_rgba(bar_w * 1.18, 1.32, pw=320, ph=160, sigma_x=0.44, sigma_y=0.36).move_to(syn_c)
        self.play(
            FadeOut(gap_rect, run_time=0.5),
            FadeIn(syn_blur, scale=0.65, run_time=0.85),
        )

        # On 'either way', two side-by-side thumbnails below ('separate' / 'fused') both blur into identical single spot
        self.at("either way")
        sep_box = RoundedRectangle(corner_radius=0.12, width=2.05, height=1.05,
                                   fill_color=SLICE_CREAM, fill_opacity=1.0, stroke_color=SLICE_EDGE, stroke_width=2.2).move_to([0.95, -2.75, 0])
        sep_l = Line(sep_box.get_center() + LEFT * 0.78, sep_box.get_center() + LEFT * 0.14, color=INK_BLACK, stroke_width=6)
        sep_r = Line(sep_box.get_center() + RIGHT * 0.14, sep_box.get_center() + RIGHT * 0.78, color=INK_BLACK, stroke_width=6)
        sep_gap = Rectangle(width=0.18, height=0.32, fill_color=TEAL, fill_opacity=0.95, stroke_width=0).move_to(sep_box.get_center())
        sep_t = T("separate", size=22, color=TEXT, weight=BOLD).next_to(sep_box, UP, buff=0.10)

        fus_box = RoundedRectangle(corner_radius=0.12, width=2.05, height=1.05,
                                   fill_color=SLICE_CREAM, fill_opacity=1.0, stroke_color=SLICE_EDGE, stroke_width=2.2).move_to([3.65, -2.75, 0])
        fus_ln = Line(fus_box.get_center() + LEFT * 0.78, fus_box.get_center() + RIGHT * 0.78, color=INK_BLACK, stroke_width=6)
        fus_t = T("fused", size=22, color=TEXT, weight=BOLD).next_to(fus_box, UP, buff=0.10)

        self.play(
            FadeOut(eq_200, run_time=0.25), FadeOut(eq_div, run_time=0.25), FadeOut(eq_res, run_time=0.25),
            FadeIn(sep_box), FadeIn(sep_l), FadeIn(sep_r), FadeIn(sep_gap), FadeIn(sep_t),
            FadeIn(fus_box), FadeIn(fus_ln), FadeIn(fus_t),
            run_time=0.5,
        )
        blur_s = _make_coral_blur_rgba(1.38, 0.82, pw=180, ph=110, sigma_x=0.38, sigma_y=0.36).move_to(sep_box)
        blur_f = _make_coral_blur_rgba(1.38, 0.82, pw=180, ph=110, sigma_x=0.38, sigma_y=0.36).move_to(fus_box)
        self.play(
            FadeOut(sep_l, run_time=0.45), FadeOut(sep_r, run_time=0.45), FadeOut(sep_gap, run_time=0.45),
            FadeOut(fus_ln, run_time=0.45),
            FadeIn(blur_s, run_time=0.55), FadeIn(blur_f, run_time=0.55),
        )
        self.finish()


class S10GradSampling(SpokenScene):
    """Golgi plate left + companion cropped Nissl plate (left 62%) right; matching box reveals cells are present."""

    def construct(self):
        badge = level_badge(2)

        # Left half: Golgi brightfield plate framed cleanly
        golgi_p = load_plate(PLATE_GOLGI, width=5.35, center=(-2.95, -0.35, 0))
        golgi_fr = framed_plate(golgi_p, color=SLICE_EDGE, stroke_width=2.6, corner_radius=0.14)
        golgi_hdr = T("Golgi slice", size=26, color=TEXT, weight=BOLD).next_to(golgi_fr, UP, buff=0.16)

        self.add(badge, golgi_p, golgi_fr, golgi_hdr)

        # Hop College -> Graduate on first words
        self.at("what could fool")
        badge_hop(self, badge, 3, run_time=0.6)

        # Highlight wide open unstained pale patch in lower-left/center-bottom of Golgi plate
        u0, v0, u1, v1 = 0.16, 0.62, 0.56, 0.94
        p_tl = plate_coord(golgi_p, u0, v0)
        p_br = plate_coord(golgi_p, u1, v1)
        g_rect = DashedVMobject(
            Rectangle(width=p_br[0] - p_tl[0], height=p_tl[1] - p_br[1],
                      stroke_color=AMBER, stroke_width=4.0).move_to((p_tl + p_br) / 2),
            num_dashes=20,
        )
        g_rect.layout_ok = True
        no_cells_chip = chip("No cells?", color=AMBER, size=24, pad=0.12, fill_opacity=0.90)
        no_cells_chip[0].set_fill(BG, opacity=0.90).set_stroke(AMBER, width=2.2)
        no_cells_chip[1].set_color(AMBER)
        no_cells_chip.move_to([p_tl[0] + (p_br[0] - p_tl[0]) / 2, p_tl[1] + 0.34, 0])
        no_cells_chip.layout_ok = True

        self.at("a blank patch")
        self.play(Create(g_rect), FadeIn(no_cells_chip), run_time=0.7)

        # Right half: crop plate_nissl_slice.png to tissue only (left 62%) so NO dark block shows
        nissl_p = load_plate(PLATE_NISSL, crop=(0.0, 0.0, 0.62, 1.0),
                             width=5.35, height=golgi_p.height, center=(3.15, -0.35, 0))
        # Match height strictly to Golgi plate for clean side-by-side layout
        nissl_p.scale_to_fit_height(golgi_p.height)
        if nissl_p.width > 5.45:
            nissl_p.scale_to_fit_width(5.45)
        nissl_p.move_to([3.15, -0.35, 0])
        nissl_fr = framed_plate(nissl_p, color=VIOLET, stroke_width=2.8, corner_radius=0.14)
        nissl_hdr = T("companion Nissl slice", size=26, color=VIOLET, weight=BOLD).next_to(nissl_fr, UP, buff=0.16)

        n_tl = plate_coord(nissl_p, u0, v0)
        n_br = plate_coord(nissl_p, u1, v1)
        n_rect = DashedVMobject(
            Rectangle(width=n_br[0] - n_tl[0], height=n_tl[1] - n_br[1],
                      stroke_color=VIOLET, stroke_width=4.2).move_to((n_tl + n_br) / 2),
            num_dashes=20,
        )
        n_rect.layout_ok = True

        # Start slightly right and slide in cleanly
        self.at("a companion")
        nissl_slide = Group(nissl_p, nissl_fr, nissl_hdr, n_rect)
        nissl_slide.shift(RIGHT * 1.1)
        self.play(FadeIn(nissl_slide, shift=LEFT * 1.1), run_time=0.85, rate_func=smooth)

        # Softly dim Nissl plate outside the dashed VIOLET box + coral X on 'No cells?' + verdict chip
        self.at("checking whether")
        nissl_dim = load_plate(PLATE_NISSL, crop=(0.0, 0.0, 0.62, 1.0),
                               height=nissl_p.height, center=nissl_p.get_center(),
                               dim_rect=(u0, v0, u1, v1), dim_alpha=0.52)
        nissl_dim.scale_to_fit_height(nissl_p.height)
        if nissl_dim.width > nissl_p.width:
            nissl_dim.scale_to_fit_width(nissl_p.width)
        nissl_dim.move_to(nissl_p.get_center())

        x_mark = VGroup(
            Line(no_cells_chip.get_corner(UL) + RIGHT * 0.08 + DOWN * 0.06,
                 no_cells_chip.get_corner(DR) + LEFT * 0.08 + UP * 0.06, color=CORAL, stroke_width=5.0),
            Line(no_cells_chip.get_corner(DL) + RIGHT * 0.08 + UP * 0.06,
                 no_cells_chip.get_corner(UR) + LEFT * 0.08 + DOWN * 0.06, color=CORAL, stroke_width=5.0),
        )
        x_mark.layout_ok = True

        verdict = chip("unstained ≠ absent", color=VIOLET, size=28, pad=0.18, fill_opacity=0.22)
        verdict[0].set_fill(BG, opacity=0.92).set_stroke(VIOLET, width=2.8)
        verdict[1].set_color("#E2CBFF")
        verdict.move_to([0.1, -2.95, 0])

        self.play(
            FadeIn(nissl_dim, run_time=0.6),
            Create(x_mark, run_time=0.5),
            FadeIn(verdict, shift=UP * 0.1, run_time=0.55),
        )
        # Keep the VIOLET box and frame crisp on top
        self.bring_to_front(n_rect, nissl_fr)
        self.finish()


class S13Close(SpokenScene):
    """Corner badge grows into full HopLadder left (here=3); right half shows calm crop of complete black neuron."""

    def construct(self):
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3, x=-5.6, y_bottom=-2.45, spacing=1.32, text_w=5.8, hex_h=0.65,
            level_size=22, title_size=24, note_size=22,
        )

        # Right half: cropped calm frame of plate_golgi_slice.png centered on the complete jet-black neuron
        crop_neuron = (0.0, 0.0, 0.36, 0.82)
        n_plate = load_plate(PLATE_GOLGI, crop=crop_neuron, height=4.8, center=(3.95, -0.15, 0))
        n_plate_hi = load_plate(PLATE_GOLGI, crop=crop_neuron, height=4.8, center=(3.95, -0.15, 0), contrast=1.18)
        n_fr = framed_plate(n_plate, color=SLICE_EDGE, stroke_width=2.8, corner_radius=0.16)

        self.add(lad, n_plate, n_fr)

        self.at("golgi")
        r0 = lad.fill(0, "Stain only scattered cells")
        self.play(FadeIn(r0, shift=RIGHT * 0.15), FadeIn(n_plate_hi), run_time=0.75)

        self.at("reveals")
        r1 = lad.fill(1, "Silver chromate fills whole branches")
        self.play(FadeIn(r1, shift=RIGHT * 0.15), FadeOut(n_plate_hi), run_time=0.75)

        self.at("neuron")
        r2 = lad.fill(2, "Light blurs 20 nm synapse gaps")
        self.play(FadeIn(r2, shift=RIGHT * 0.15), FadeIn(n_plate_hi), run_time=0.75)

        self.at("blank")
        r3 = lad.fill(3, "Unstained does not mean absent")
        self.play(FadeIn(r3, shift=RIGHT * 0.15), FadeOut(n_plate_hi), run_time=0.85)
        self.finish()


class S14End(EndCard):
    LINE = "Golgi staining reveals scattered neuron shapes;\nblank patches need a check, and tiny gaps need other tools."
