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
from bp_parts import *
from bp_ladder import HopLadder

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
END_LINE = "Golgi staining reveals scattered neuron shapes, while tiny gaps and motion need other tools."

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

    def construct(self):
        slc = brain_slice(center=(0, 0.1, 0), width=9.6, height=5.3)
        stag = scope_tag("schematic")

        # 16 deterministic tangled slate-gray nerve cells across 3 depth layers
        rng = np.random.default_rng(42)
        layers = [VGroup(), VGroup(), VGroup()]
        coords = [
            (-3.2, -1.2), (-1.8, 0.9), (-0.4, -0.9), (1.1, 1.0), (2.8, -0.6), (3.4, 1.1),
            (-2.5, 0.1), (-0.9, 0.3), (0.3, 0.2), (1.9, -0.2), (-1.2, -1.4), (0.8, -1.3),
            (-3.0, 1.3), (0.0, 1.4), (2.4, 1.3), (3.1, -1.5),
        ]
        for i, (x, y) in enumerate(coords):
            li = i % 3
            n = make_neuron(
                (x + rng.uniform(-0.15, 0.15), y + 0.1 + rng.uniform(-0.12, 0.12), 0),
                seed=100 + i, scale=0.88 + 0.12 * li, color=SLATE,
                stroke=3.6, opacity=0.42 + 0.18 * li, soma_r=0.14, n_dendrites=5
            )
            layers[li].add(n)

        all_neurons = VGroup(*layers)
        # Hero thread to try tracing (a polyline woven through the tangle)
        trace_pts = [
            [-0.9, 0.4, 0], [-0.45, 0.78, 0], [-0.05, 0.65, 0], [0.28, 0.35, 0],
            [0.65, 0.58, 0], [1.05, 0.32, 0], [1.38, 0.05, 0]
        ]
        trace_path = VMobject(color=CORAL, stroke_width=6.5)
        trace_path.set_points_smoothly([np.array(p) for p in trace_pts])

        q_chip = chip("?", color=GOLD, size=46, pad=0.28, fill_opacity=0.22)
        q_chip.move_to([5.65, 0.1, 0])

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

        self.play(focus.animate.set_value(1.0), run_time=self.t_of("trace the shape") - 0.25, rate_func=smooth)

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
    """Forest analogy: crowded trees all inked -> tangle; only 3 inked -> morph into 3 neurons."""

    def construct(self):
        badge = level_badge(0)
        slc = brain_slice(center=(0.65, -0.25, 0), width=8.9, height=5.0)
        stag = scope_tag("schematic")
        stain_lbl = T("Golgi stain", size=32, color=GOLD, weight=BOLD).move_to([0.65, 2.75, 0])

        # 12 crowded leafless tree outlines inside slice
        tree_positions = [
            (-2.7, -2.05), (-1.9, -2.15), (-1.1, -2.05), (-0.3, -2.12), (0.5, -2.05),
            (1.3, -2.12), (2.1, -2.05), (2.9, -2.15), (3.7, -2.05),
            (-1.5, -1.65), (0.9, -1.65), (3.2, -1.65),
        ]
        # Shift relative to slice center
        trees = [
            make_tree((bx, by, 0), seed=200 + i, scale=1.25 if i % 3 == 0 else 1.15,
                      color=SLATE, stroke=2.8, opacity=0.42)
            for i, (bx, by) in enumerate(tree_positions)
        ]
        trees_grp = VGroup(*trees)
        keep_idx = [1, 4, 7]  # 3 scattered trees to ink from trunk to twig

        self.add(badge, slc, stag)
        self.at("golgi")
        self.play(
            FadeIn(stain_lbl, shift=DOWN * 0.12),
            LaggedStart(*[Create(t) for t in trees], lag_ratio=0.06, run_time=2.6),
            run_time=2.6,
        )

        # Ink every tree -> unreadable overlapping black tangle
        self.at("ink every tree")
        self.play(
            *[t.animate.set_stroke(color=INK_BLACK, opacity=1.0, width=3.8) for t in trees],
            run_time=1.8, rate_func=smooth
        )

        # Reset pale, ink only 3 scattered trees from trunk (depth=3) to twig (depth=0)
        self.at("ink only a few")
        self.play(
            *[t.animate.set_stroke(color=SLATE, opacity=0.30, width=2.4) for t in trees],
            run_time=0.55,
        )
        # Progressive trunk-to-twig darkening across the 3 selected trees
        for depth_val in (3, 2, 1, 0):
            anims = []
            for idx in keep_idx:
                for d, seg in zip(trees[idx].depths, trees[idx].segs):
                    if d == depth_val:
                        anims.append(seg.animate.set_stroke(color=INK_BLACK, opacity=1.0, width=1.6 + depth_val * 1.1))
            if anims:
                self.play(*anims, run_time=0.38, rate_func=linear)

        # Transform those 3 inked trees into 3 complete jet-black nerve cells
        self.at("whole shape stands")
        neuron_centers = [(-1.45, -0.25, 0), (0.65, 0.05, 0), (2.75, -0.35, 0)]
        neurons = VGroup(*[
            make_neuron(nc, seed=300 + i, scale=1.22, color=INK_BLACK, stroke=4.6, opacity=1.0, soma_r=0.16)
            for i, nc in enumerate(neuron_centers)
        ])
        other_trees = VGroup(*[t for i, t in enumerate(trees) if i not in keep_idx])
        kept_trees = VGroup(*[trees[i] for i in keep_idx])
        self.play(
            FadeOut(other_trees, run_time=0.65),
            ReplacementTransform(kept_trees, neurons, run_time=1.15),
        )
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
        stained_idx = [1, 4, 7]  # 3 cells that form silver chromate deposits
        deposits = VGroup(*[
            make_neuron(n_positions[idx] + (0,), seed=400 + idx, scale=0.92, color=INK_BLACK,
                        stroke=4.8, opacity=1.0, soma_r=0.15)
            for idx in stained_idx
        ])

        # Rising soft light beams strictly inside the cream slice
        ray_xs = np.linspace(-3.05, 4.35, 16)
        ray_phase = ValueTracker(0.0)
        blocked_mode = ValueTracker(0.0)

        # Precompute exact lowest blocking y-coordinate for each ray against all 3 stained deposits
        # (both soma circle and every branch segment) so no ray ever passes through a stained cell.
        ray_stop_ys = {}
        y_bot = slc.get_bottom()[1] + 0.10
        y_top = slc.get_top()[1] - 0.10
        for rx in ray_xs:
            min_y = y_top
            for dep in deposits:
                sc = dep.soma.get_center()
                sr = dep.soma.width / 2.0 + 0.04
                if abs(rx - sc[0]) <= sr:
                    dy = np.sqrt(max(0.0, sr ** 2 - (rx - sc[0]) ** 2))
                    min_y = min(min_y, sc[1] - dy)
                for seg in dep.segs:
                    p0 = seg.get_start()
                    p1 = seg.get_end()
                    x0, y0 = p0[0], p0[1]
                    x1, y1 = p1[0], p1[1]
                    lo, hi = min(x0, x1) - 0.04, max(x0, x1) + 0.04
                    if lo <= rx <= hi:
                        if abs(x1 - x0) > 1e-4:
                            t = np.clip((rx - x0) / (x1 - x0), 0.0, 1.0)
                            hy = y0 + t * (y1 - y0)
                        else:
                            hy = min(y0, y1)
                        min_y = min(min_y, hy - 0.05)
            ray_stop_ys[float(rx)] = max(y_bot, min_y)

        def mk_rays():
            ph = ray_phase.get_value() % 1.0
            bm = blocked_mode.get_value()
            g = VGroup()
            for rx in ray_xs:
                # Smoothly lower top of blocked rays from y_top down to exact deposit underside
                target_stop = ray_stop_ys[float(rx)]
                stop_y = y_top - bm * (y_top - target_stop)
                # Subtle beam column fading near top
                n_seg = 5
                for k in range(n_seg):
                    frac0 = (k / n_seg + ph * 0.42) % 1.0
                    frac1 = min(1.0, frac0 + 0.085)
                    ya = y_bot + frac0 * (y_top - y_bot)
                    yb = y_bot + frac1 * (y_top - y_bot)
                    if ya >= stop_y:
                        continue
                    yb = min(yb, stop_y)
                    if yb - ya < 0.04:
                        continue
                    ln = Line([rx, ya, 0], [rx, yb, 0], color="#D69F3A", stroke_width=2.1, stroke_opacity=0.38)
                    ln.set_cap_style(CapStyleType.ROUND)
                    ln.layout_ok = True
                    g.add(ln)
            return g

        rays = always_redraw(mk_rays)
        rays.layout_ok = True

        # Add base layers
        self.add(badge, slc, rays, VGroup(*neurons), stag)
        ray_phase.add_updater(lambda m, dt: m.increment_value(dt * 0.55))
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
        self.at("the two react")
        dep_lbl = chip("silver chromate", color=INK_BLACK, size=24, pad=0.14, fill_opacity=0.9)
        dep_lbl[0].set_fill(SLICE_CREAM, opacity=0.98).set_stroke(INK_BLACK, width=2.2)
        dep_lbl[1].set_color(INK_BLACK)
        dep_lbl.move_to([3.15, -2.05, 0])
        amber_wash.clear_updaters()
        silver_wash.clear_updaters()
        self.play(
            FadeOut(amber_wash, run_time=0.5),
            FadeOut(silver_wash, run_time=0.5),
            FadeOut(silver_lbl, run_time=0.35),
            FadeIn(deposits, run_time=0.8),
            FadeIn(dep_lbl, run_time=0.5),
        )

        # Rising rays stop cleanly at jet-black deposits
        self.at("blocks light")
        block_lbl = T("blocks light", size=28, color=GOLD, weight=BOLD).move_to([-1.85, 2.75, 0])
        self.play(
            blocked_mode.animate.set_value(1.0),
            FadeIn(block_lbl, run_time=0.35),
            run_time=0.7,
            rate_func=smooth,
        )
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
        br_arr = Arrow(br_lbl.get_right() + RIGHT * 0.08, soma_c + LEFT * 0.48 + UP * 0.82,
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


class S05HsUses(SpokenScene):
    """Hero neuron shrinks left; 3 small labeled schematic icons pop in one per clause (no people)."""

    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")

        # Hero black neuron in a compact cream slice chip on the left
        left_slice = brain_slice(center=(-4.25, -0.35, 0), width=3.1, height=3.8, corner=0.22)
        hero = make_neuron((-4.25, -0.55, 0), seed=514, scale=1.35, color=INK_BLACK, stroke=4.6, opacity=1.0, soma_r=0.15)
        left_grp = VGroup(left_slice, hero)

        # Three small labeled objects in a neat horizontal row on the right
        # 1. neuroanatomist: brain-region outline holding a branching black neuron
        anat_bg = RoundedRectangle(corner_radius=0.35, width=2.45, height=2.25,
                                   fill_color=SLICE_CREAM, fill_opacity=1.0, stroke_color=SLICE_EDGE, stroke_width=3.0)
        anat_brain = Ellipse(width=1.85, height=1.35, stroke_color=SLATE, stroke_width=2.8, fill_opacity=0.0).move_to(anat_bg)
        anat_n = make_neuron(anat_bg.get_center() + DOWN * 0.12, seed=601, scale=0.68, color=INK_BLACK, stroke=3.4, soma_r=0.10)
        anat_lbl = T("neuroanatomist", size=24, color=TEXT, weight=BOLD).next_to(anat_bg, DOWN, buff=0.24)
        card1 = VGroup(anat_bg, anat_brain, anat_n, anat_lbl).move_to([-0.8, -0.2, 0])

        # 2. neuropathologist: microscope slide with a thinned, broken-branch neuron
        path_bg = RoundedRectangle(corner_radius=0.14, width=2.45, height=1.55,
                                   fill_color=SLICE_CREAM, fill_opacity=1.0, stroke_color=SLICE_EDGE, stroke_width=3.0)
        path_soma = Circle(radius=0.10, fill_color=INK_BLACK, fill_opacity=1.0, stroke_width=0).move_to(path_bg.get_center() + LEFT * 0.35)
        # Thinned, broken segments with clear gaps
        p_segs = VGroup(
            Line(path_soma.get_center(), path_soma.get_center() + np.array([0.45, 0.22, 0]), color=INK_BLACK, stroke_width=2.5),
            Line(path_soma.get_center() + np.array([0.62, 0.30, 0]), path_soma.get_center() + np.array([1.02, 0.42, 0]), color=INK_BLACK, stroke_width=2.2),
            Line(path_soma.get_center(), path_soma.get_center() + np.array([0.38, -0.24, 0]), color=INK_BLACK, stroke_width=2.5),
            Line(path_soma.get_center() + np.array([0.55, -0.34, 0]), path_soma.get_center() + np.array([0.85, -0.42, 0]), color=INK_BLACK, stroke_width=2.0),
            Line(path_soma.get_center(), path_soma.get_center() + np.array([-0.42, 0.16, 0]), color=INK_BLACK, stroke_width=2.3),
        )
        path_lbl = T("neuropathologist", size=24, color=TEXT, weight=BOLD).next_to(path_bg, DOWN, buff=0.59)
        card2 = VGroup(path_bg, path_soma, p_segs, path_lbl).move_to([2.25, -0.2, 0])

        # 3. developmental biologist: stationary stained fiber tip with swollen spiky end
        dev_bg = RoundedRectangle(corner_radius=0.22, width=2.45, height=2.25,
                                  fill_color=SLICE_CREAM, fill_opacity=1.0, stroke_color=SLICE_EDGE, stroke_width=3.0)
        dev_cone = make_growth_cone(tip_pos=dev_bg.get_center() + RIGHT * 0.28, stem_dir=RIGHT, scale=0.88, color=INK_BLACK)
        dev_lbl = fit_text("developmental\nbiologist", max_w=2.4, size=24, color=TEXT, weight=BOLD).next_to(dev_bg, DOWN, buff=0.20)
        card3 = VGroup(dev_bg, dev_cone, dev_lbl).move_to([5.15, -0.2, 0])

        # Start slightly bigger then shrink left
        left_big = left_grp.copy().scale(1.18).move_to([0.2, -0.2, 0])
        self.add(badge, left_big, stag)
        self.play(ReplacementTransform(left_big, left_grp), run_time=0.9, rate_func=smooth)

        self.at("neuroanatomists")
        self.play(FadeIn(card1, scale=0.92), run_time=0.65)

        self.at("neuropathologists")
        self.play(FadeIn(card2, scale=0.92), run_time=0.65)

        self.at("developmental biologists")
        self.play(FadeIn(card3, scale=0.92), run_time=0.65)
        self.finish()


class S06ColReadout(SpokenScene):
    """Thick slab readout: cut branch at top edge, sweeping focus plane, computed ~200 nm blur inset."""

    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")

        # Tilted thick section slab on left-center
        slab_front = Polygon(
            [-4.6, -1.65, 0], [1.4, -1.65, 0], [2.25, 0.95, 0], [-3.75, 0.95, 0],
            fill_color=SLICE_CREAM, fill_opacity=1.0, stroke_color=SLICE_EDGE, stroke_width=3.2
        )
        slab_side = Polygon(
            [1.4, -1.65, 0], [1.85, -1.35, 0], [2.70, 1.25, 0], [2.25, 0.95, 0],
            fill_color=SLICE_SHADE, fill_opacity=1.0, stroke_color=SLICE_EDGE, stroke_width=2.6
        )
        slab_top = Polygon(
            [-3.75, 0.95, 0], [2.25, 0.95, 0], [2.70, 1.25, 0], [-3.30, 1.25, 0],
            fill_color="#F7F0DE", fill_opacity=1.0, stroke_color=SLICE_EDGE, stroke_width=2.6
        )
        slab_lbl = T("thick section", size=28, color=TEXT, weight=BOLD).move_to([-1.0, -2.25, 0])

        # 3 depth layers of jet-black neuron trees inside the slab
        layer_back = make_neuron((-2.5, -0.35, 0), seed=701, scale=0.92, color=INK_BLACK, stroke=4.0, opacity=0.35, soma_r=0.12)
        layer_mid = make_neuron((-0.9, -0.55, 0), seed=702, scale=1.05, color=INK_BLACK, stroke=4.6, opacity=0.85, soma_r=0.14)
        layer_front = make_neuron((0.55, -0.45, 0), seed=703, scale=0.95, color=INK_BLACK, stroke=4.2, opacity=0.35, soma_r=0.13)
        layers = [layer_back, layer_mid, layer_front]
        layer_y = [0.45, -0.25, -0.95]

        # Cut branch reaching the top surface edge
        cut_branch = Line([-0.75, 0.15, 0], [-0.45, 1.12, 0], color=INK_BLACK, stroke_width=4.6)
        cut_tick = Line([-0.68, 1.12, 0], [-0.22, 1.12, 0], color=CORAL, stroke_width=4.5)
        cut_lbl = T("cut", size=26, color=CORAL, weight=BOLD).move_to([0.25, 1.52, 0])

        # Sweeping horizontal focus plane
        focus_y = ValueTracker(-0.25)

        def mk_focus_bar():
            fy = focus_y.get_value()
            ln = Line([-4.5, fy, 0], [2.45, fy, 0], color=TEAL, stroke_width=4.2, stroke_opacity=0.85)
            ln.layout_ok = True
            return ln

        focus_line = always_redraw(mk_focus_bar)
        for grp, ly in zip(layers, layer_y):
            def mk_up(g=grp, target_y=ly):
                def upd(mob):
                    d = abs(focus_y.get_value() - target_y)
                    mob.set_opacity(np.clip(1.0 - 0.65 * d, 0.25, 1.0))
                return upd
            grp.add_updater(mk_up())

        self.add(badge, slab_side, slab_top, slab_front, slab_lbl, *layers, stag)

        # Hop High school -> College on first words
        self.at("how do you")
        badge_hop(self, badge, 2, run_time=0.6)

        # Cut branch tick
        self.at("some still run")
        self.play(Create(cut_branch), Create(cut_tick), FadeIn(cut_lbl), run_time=0.8)

        # Focus plane sweeps up and down through the slab
        self.at("focusing at different")
        self.add(focus_line)
        self.play(focus_y.animate.set_value(0.65), run_time=1.3, rate_func=smooth)
        self.play(focus_y.animate.set_value(-1.05), run_time=1.5, rate_func=smooth)
        self.play(focus_y.animate.set_value(-0.25), run_time=0.9, rate_func=smooth)

        # Right-side computed blur inset: two dots soften into one blurred ~200 nm spot
        self.at("blurs points closer")
        inset_box = RoundedRectangle(corner_radius=0.18, width=3.45, height=3.15,
                                     fill_color=BG, fill_opacity=0.92, stroke_color=CORAL, stroke_width=2.8)
        inset_box.move_to([4.55, -0.25, 0])
        sep_t = ValueTracker(1.1)

        def mk_spots():
            s = sep_t.get_value()
            c = inset_box.get_center() + UP * 0.72
            # Soft concentric Gaussian glow spots (no hard outlines, no white dot pupils)
            g = VGroup()
            for r_rad, op in ((0.62, 0.10), (0.46, 0.16), (0.32, 0.25), (0.20, 0.36), (0.10, 0.55)):
                g.add(Circle(radius=r_rad, fill_color=CORAL, fill_opacity=op, stroke_width=0).move_to(c + LEFT * s / 2))
                g.add(Circle(radius=r_rad, fill_color=CORAL, fill_opacity=op, stroke_width=0).move_to(c + RIGHT * s / 2))
            # Separate baseline axis and individual + summed computed 1D PSF profile below
            plot_base = inset_box.get_center() + DOWN * 1.15
            axis_line = Line(plot_base + LEFT * 1.28, plot_base + RIGHT * 1.28, color=SLATE, stroke_width=2.0)
            xs = np.linspace(-1.25, 1.25, 65)
            y_l = 0.55 * np.exp(-((xs + s / 2) ** 2) / (2 * 0.38 ** 2))
            y_r = 0.55 * np.exp(-((xs - s / 2) ** 2) / (2 * 0.38 ** 2))
            ys = y_l + y_r
            pts_sum = [plot_base + np.array([x, y * 0.92, 0]) for x, y in zip(xs, ys)]
            pts_l = [plot_base + np.array([x, y * 0.92, 0]) for x, y in zip(xs, y_l)]
            pts_r = [plot_base + np.array([x, y * 0.92, 0]) for x, y in zip(xs, y_r)]
            prof_l = DashedVMobject(VMobject(color=SLATE, stroke_width=1.8, stroke_opacity=0.65).set_points_as_corners(pts_l), num_dashes=16)
            prof_r = DashedVMobject(VMobject(color=SLATE, stroke_width=1.8, stroke_opacity=0.65).set_points_as_corners(pts_r), num_dashes=16)
            prof = VMobject(color=CORAL, stroke_width=3.6)
            prof.set_points_as_corners(pts_sum)
            g.add(axis_line, prof_l, prof_r, prof)
            return g

        blur_viz = always_redraw(mk_spots)
        blur_lbl = T("about 200 nm", size=28, color=CORAL, weight=BOLD).move_to([4.55, -2.25, 0])
        self.play(FadeIn(inset_box), FadeIn(blur_lbl), run_time=0.45)
        self.add(blur_viz)
        self.play(sep_t.animate.set_value(0.22), run_time=2.2, rate_func=smooth)
        self.finish()


class S07ColPredict(SpokenScene):
    """Zoom onto unresolved junction of two black branches; comparison chips + predict question."""

    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")

        # Left zoomed pale cream slice showing unresolved junction (clear of right-side chips)
        slc = brain_slice(center=(-2.35, 0.25, 0), width=4.9, height=3.8)
        junc = junction_picture(center=(-2.35, 0.25, 0), scale=1.05)

        self.add(badge, slc, junc, stag)
        # Subtle initial zoom settle
        self.play(junc.animate.scale(1.06), run_time=1.0, rate_func=smooth)

        # Comparison chips beside the junction with generous clear gap from slice
        c_coral = chip("light blur: ~200 nm", color=CORAL, size=24, pad=0.16, fill_opacity=0.18)
        c_teal = chip("chemical synapse gap: ~20 nm", color=TEAL, size=23, pad=0.16, fill_opacity=0.18)
        chips = VGroup(c_coral, c_teal).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        chips.move_to([3.35, 0.25, 0])

        self.at("chemical synapse")
        self.play(FadeIn(c_coral, shift=LEFT * 0.12), run_time=0.55)
        self.play(FadeIn(c_teal, shift=LEFT * 0.12), run_time=0.55)

        q = question_card("Can light resolve this gap?", y=-2.85, size=32, color=GOLD, max_w=9.8)
        self.at("can this light")
        self.play(FadeIn(q.question, shift=UP * 0.1), run_time=0.6)
        self.finish()


class S08Pause(NarratedScene):
    """Silent 4.5 s predict pause holding the exact junction, chips, question, and slim progress bar."""

    def construct(self):
        stag = scope_tag("schematic")
        slc = brain_slice(center=(-2.35, 0.25, 0), width=4.9, height=3.8)
        junc = junction_picture(center=(-2.35, 0.25, 0), scale=1.05 * 1.06)
        c_coral = chip("light blur: ~200 nm", color=CORAL, size=24, pad=0.16, fill_opacity=0.18)
        c_teal = chip("chemical synapse gap: ~20 nm", color=TEAL, size=23, pad=0.16, fill_opacity=0.18)
        chips = VGroup(c_coral, c_teal).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        chips.move_to([3.35, 0.25, 0])
        q = question_card("Can light resolve this gap?", y=-2.85, size=32, color=GOLD, max_w=9.8)

        # Slim bottom progress bar filling over 4.5 seconds
        bar_bg = RoundedRectangle(corner_radius=0.05, width=9.2, height=0.12,
                                  fill_color=SLATE, fill_opacity=0.35, stroke_width=0).move_to([0, -3.48, 0])
        prog = ValueTracker(0.01)

        def mk_fill():
            w = max(0.06, 9.2 * prog.get_value())
            r = RoundedRectangle(corner_radius=0.05, width=w, height=0.12,
                                 fill_color=GOLD, fill_opacity=0.95, stroke_width=0)
            r.move_to([bar_bg.get_left()[0] + w / 2, -3.48, 0])
            r.layout_ok = True
            return r

        bar_fill = always_redraw(mk_fill)
        self.add(slc, junc, chips, q, bar_bg, bar_fill, stag)
        self.play(prog.animate.set_value(1.0), run_time=4.5, rate_func=linear)
        self.finish()


class S09ColAnswer(SpokenScene):
    """Exact 10x scale bar comparison (20 nm teal gap vs 200 nm coral bar), separate/fused thumbnails, depth tilt."""

    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")

        # Keep original blurred junction at left
        slc_l = brain_slice(center=(-3.85, 0.05, 0), width=4.6, height=3.4)
        junc_l = junction_picture(center=(-3.85, 0.05, 0), scale=0.95)

        # Right side: schematic chemical synapse with exact 10:1 ratio
        gap_w = 0.24          # 20 nm in scene units
        bar_w = gap_w * 10.0  # 200 nm = exactly 10× gap_w = 2.40 scene units
        syn_c = np.array([2.25, 0.85, 0.0])

        pre_mem = RoundedRectangle(corner_radius=0.14, width=1.15, height=1.25,
                                   fill_color=INK_BLACK, fill_opacity=0.92, stroke_color=TEXT, stroke_width=2.2)
        pre_mem.move_to(syn_c + LEFT * (gap_w / 2 + 1.15 / 2))
        post_mem = RoundedRectangle(corner_radius=0.14, width=1.15, height=1.25,
                                    fill_color=INK_BLACK, fill_opacity=0.92, stroke_color=TEXT, stroke_width=2.2)
        post_mem.move_to(syn_c + RIGHT * (gap_w / 2 + 1.15 / 2))
        gap_rect = Rectangle(width=gap_w, height=1.25, fill_color=TEAL, fill_opacity=0.85, stroke_width=0).move_to(syn_c)
        gap_lbl = T("20 nm", size=24, color=TEAL, weight=BOLD).next_to(gap_rect, UP, buff=0.18)

        # 200 nm coral scale bar exactly 10× gap width beneath the synapse
        coral_bar = Line(syn_c + DOWN * 0.95 + LEFT * bar_w / 2,
                         syn_c + DOWN * 0.95 + RIGHT * bar_w / 2,
                         color=CORAL, stroke_width=8.0)
        coral_ticks = VGroup(
            Line(coral_bar.get_left() + UP * 0.12, coral_bar.get_left() + DOWN * 0.12, color=CORAL, stroke_width=4),
            Line(coral_bar.get_right() + UP * 0.12, coral_bar.get_right() + DOWN * 0.12, color=CORAL, stroke_width=4),
        )
        bar_lbl = T("200 nm", size=26, color=CORAL, weight=BOLD).next_to(coral_bar, DOWN, buff=0.18)

        self.add(badge, slc_l, junc_l, pre_mem, post_mem, gap_rect, gap_lbl, coral_bar, coral_ticks, bar_lbl, stag)

        # Build '200 nm ÷ 20 nm = 10' as each number is spoken
        eq_200 = M("200 nm", size=34, color=CORAL).move_to([0.55, -1.65, 0])
        eq_div = M("÷ 20 nm", size=34, color=TEAL).next_to(eq_200, RIGHT, buff=0.22)
        eq_res = M("= 10", size=36, color=GOLD).next_to(eq_div, RIGHT, buff=0.22)

        self.at("200")
        self.play(FadeIn(eq_200), run_time=0.45)
        self.at("20")
        self.play(FadeIn(eq_div), run_time=0.45)
        self.at("10")
        self.play(FadeIn(eq_res), run_time=0.45)

        # Synapse blurs to one spot matching the left junction (opaque blur fully obscures the 20 nm gap)
        self.at("gap is 10")
        syn_blur = VGroup(
            Circle(radius=0.88, fill_color=CORAL, fill_opacity=0.42, stroke_width=0).move_to(syn_c),
            Circle(radius=0.68, fill_color=CORAL, fill_opacity=1.0, stroke_width=0).move_to(syn_c),
        )
        self.play(
            FadeOut(gap_rect, run_time=0.5),
            FadeIn(syn_blur, scale=0.6, run_time=0.8),
        )

        # Tiny separate / fused thumbnails both resolve to the EXACT SAME opaque blurred spot
        self.at("either way")
        sep_box = RoundedRectangle(corner_radius=0.12, width=1.9, height=1.0, fill_color=SLICE_CREAM, fill_opacity=1.0, stroke_color=SLICE_EDGE, stroke_width=2.2).move_to([0.95, -2.75, 0])
        sep_l = Line(sep_box.get_center() + LEFT * 0.72, sep_box.get_center() + LEFT * 0.14, color=INK_BLACK, stroke_width=6)
        sep_r = Line(sep_box.get_center() + RIGHT * 0.14, sep_box.get_center() + RIGHT * 0.72, color=INK_BLACK, stroke_width=6)
        sep_t = T("separate", size=22, color=TEXT, weight=BOLD).next_to(sep_box, UP, buff=0.10)

        fus_box = RoundedRectangle(corner_radius=0.12, width=1.9, height=1.0, fill_color=SLICE_CREAM, fill_opacity=1.0, stroke_color=SLICE_EDGE, stroke_width=2.2).move_to([3.55, -2.75, 0])
        fus_ln = Line(fus_box.get_center() + LEFT * 0.72, fus_box.get_center() + RIGHT * 0.72, color=INK_BLACK, stroke_width=6)
        fus_t = T("fused", size=22, color=TEXT, weight=BOLD).next_to(fus_box, UP, buff=0.10)

        self.play(FadeOut(eq_200, run_time=0.25), FadeOut(eq_div, run_time=0.25), FadeOut(eq_res, run_time=0.25),
                  FadeIn(sep_box), FadeIn(sep_l), FadeIn(sep_r), FadeIn(sep_t),
                  FadeIn(fus_box), FadeIn(fus_ln), FadeIn(fus_t), run_time=0.55)
        # Opaque coral blur completely hides both the gap in 'separate' and the solid middle in 'fused'
        blur_s = VGroup(
            Circle(radius=0.40, fill_color=CORAL, fill_opacity=0.45, stroke_width=0).move_to(sep_box),
            Circle(radius=0.33, fill_color=CORAL, fill_opacity=1.0, stroke_width=0).move_to(sep_box),
        )
        blur_f = VGroup(
            Circle(radius=0.40, fill_color=CORAL, fill_opacity=0.45, stroke_width=0).move_to(fus_box),
            Circle(radius=0.33, fill_color=CORAL, fill_opacity=1.0, stroke_width=0).move_to(fus_box),
        )
        self.play(
            FadeOut(sep_l, run_time=0.45), FadeOut(sep_r, run_time=0.45),
            FadeOut(fus_ln, run_time=0.45),
            FadeIn(blur_s, run_time=0.55), FadeIn(blur_f, run_time=0.55),
        )

        # Tilted thick slice showing two non-touching fibers passing at different depths,
        # then tilting back to top-down view so they appear joined from above.
        self.at("different depths")
        tilt_grp = VGroup(pre_mem, post_mem, gap_lbl, coral_bar, coral_ticks, bar_lbl, syn_blur)
        tilt_t = ValueTracker(1.0)  # 1.0 = tilted side-perspective showing depth gap; 0.0 = flat top-down

        def mk_depth_slab():
            tt = tilt_t.get_value()
            cx, cy = 2.25, 0.55
            # Front/top slab thickness shrinks smoothly as we tilt to top-down view
            half_w = 2.25
            half_h = 1.05 + (1.0 - tt) * 0.25
            shear = tt * 0.36
            thick = tt * 0.72
            tl = np.array([cx - half_w + shear, cy + half_h, 0.0])
            tr = np.array([cx + half_w + shear, cy + half_h, 0.0])
            br = np.array([cx + half_w - shear, cy - half_h + thick, 0.0])
            bl = np.array([cx - half_w - shear, cy - half_h + thick, 0.0])
            top_face = Polygon(tl, tr, br, bl, fill_color=SLICE_CREAM, fill_opacity=1.0, stroke_color=SLICE_EDGE, stroke_width=2.8)
            front_face = Polygon(bl, br, br + DOWN * thick, bl + DOWN * thick,
                                 fill_color=SLICE_SHADE, fill_opacity=1.0 if tt > 0.03 else 0.0,
                                 stroke_color=SLICE_EDGE, stroke_width=2.2 if tt > 0.03 else 0.0)
            # Two continuous non-touching fibers at different depths:
            # upper fiber runs horizontally across the top plane;
            # lower fiber runs diagonally across the bottom plane.
            y_sep = tt * 0.62
            f_upper = Line(
                np.array([cx - 1.65, cy + 0.12 + y_sep * 0.5, 0.0]),
                np.array([cx + 1.65, cy + 0.12 + y_sep * 0.5, 0.0]),
                color=INK_BLACK, stroke_width=6.8
            )
            f_lower = Line(
                np.array([cx - 0.55, cy - 0.58 - y_sep * 0.45, 0.0]),
                np.array([cx + 0.55, cy + 0.55 - y_sep * 0.45, 0.0]),
                color="#3A3A44", stroke_width=6.4
            )
            f_upper.set_cap_style(CapStyleType.ROUND)
            f_lower.set_cap_style(CapStyleType.ROUND)
            # Subtle dashed vertical guide connecting their crossing x-coord when tilted
            g = VGroup(front_face, top_face)
            if tt > 0.12:
                # Midpoint vertical separation indicator
                y_u = cy + 0.12 + y_sep * 0.5
                y_l = cy - 0.015 - y_sep * 0.45
                gap_guide = DashedLine([cx, y_l + 0.08, 0], [cx, y_u - 0.08, 0],
                                       color=TEAL, stroke_width=2.8, dash_length=0.09)
                g.add(gap_guide)
            g.add(f_lower, f_upper)
            return g

        depth_slab = always_redraw(mk_depth_slab)
        d_lbl = T("different depths", size=26, color=TEXT, weight=BOLD).move_to([2.25, -1.18, 0])
        self.play(FadeOut(tilt_grp, run_time=0.45), FadeIn(d_lbl, run_time=0.45))
        self.add(depth_slab)
        self.wait(0.85)
        # Tilt smoothly from separated side-perspective to flat top-down view where fibers overlap
        self.play(tilt_t.animate.set_value(0.0), run_time=2.2, rate_func=smooth)
        self.finish()


class S10GradSampling(SpokenScene):
    """Golgi clear patch + violet Nissl companion slice + blank-gap control check."""

    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")

        # Left Golgi slice: 3 jet-black neurons + wide clear patch
        golgi_slc = brain_slice(center=(-2.65, -0.35, 0), width=4.6, height=4.1)
        g_neurons = VGroup(
            make_neuron((-4.05, 0.55, 0), seed=901, scale=0.82, color=INK_BLACK, stroke=4.0, soma_r=0.13),
            make_neuron((-3.75, -1.15, 0), seed=902, scale=0.78, color=INK_BLACK, stroke=4.0, soma_r=0.13),
            make_neuron((-1.25, 0.65, 0), seed=903, scale=0.76, color=INK_BLACK, stroke=4.0, soma_r=0.12),
        )
        clear_outline = DashedVMobject(
            RoundedRectangle(corner_radius=0.2, width=1.8, height=1.55, stroke_color=CORAL, stroke_width=2.8).move_to([-1.65, -0.95, 0]),
            num_dashes=18
        )
        g_lbl = T("unstained ≠ absent", size=26, color=CORAL, weight=BOLD).move_to([-2.65, -2.75, 0])

        self.add(badge, golgi_slc, g_neurons, clear_outline, g_lbl, stag)

        # Hop College -> Graduate on first words
        self.at("what could fool")
        badge_hop(self, badge, 3, run_time=0.6)

        # Companion Nissl slice slides in beside it
        self.at("companion")
        nissl_slc = brain_slice(center=(3.2, -0.35, 0), width=4.6, height=4.1)
        rng = np.random.default_rng(123)
        nissl_dots = VGroup()
        for r in range(6):
            for c in range(7):
                x = 1.4 + c * 0.60 + rng.uniform(-0.14, 0.14)
                y = -1.9 + r * 0.62 + rng.uniform(-0.14, 0.14)
                d = Dot([x, y, 0], radius=rng.uniform(0.08, 0.12), color=VIOLET)
                nissl_dots.add(d)
        n_lbl = T("cells detected", size=26, color=VIOLET, weight=BOLD).move_to([3.2, -2.75, 0])
        nissl_grp = VGroup(nissl_slc, nissl_dots, n_lbl)
        self.play(FadeIn(nissl_slc, shift=LEFT * 0.4), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(d, scale=0.6) for d in nissl_dots], lag_ratio=0.015, run_time=1.8))
        self.play(FadeIn(n_lbl), run_time=0.4)

        # Alternative companion strip: blank violet gap -> check staining first
        self.at("blank")
        blank_dots = VGroup()
        surrounding_dots = VGroup()
        for r in range(6):
            for c in range(7):
                x = 1.4 + c * 0.60 + rng.uniform(-0.12, 0.12)
                y = -1.9 + r * 0.62 + rng.uniform(-0.12, 0.12)
                if 2.25 < x < 4.15 and -1.35 < y < 0.55:
                    continue
                surrounding_dots.add(Dot([x, y, 0], radius=rng.uniform(0.08, 0.12), color=VIOLET))
        gap_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.18, width=1.85, height=1.75, stroke_color=VIOLET, stroke_width=2.8).move_to([3.2, -0.4, 0]),
            num_dashes=18
        )
        check_lbl = T("check staining first", size=26, color=GOLD, weight=BOLD).move_to([3.2, -2.75, 0])
        self.play(
            FadeOut(nissl_dots, run_time=0.5),
            FadeIn(gap_box, run_time=0.5),
            swap(n_lbl, check_lbl, run_time=0.6),
        )

        # Surrounding tissue lights up normally (high-contrast bright lavender text, early cue)
        self.at("only if")
        nearby_lbl = T("nearby stains normally", size=26, color="#E2CBFF", weight=BOLD).move_to([3.2, -2.75, 0])
        self.play(
            LaggedStart(*[FadeIn(d, scale=0.6) for d in surrounding_dots], lag_ratio=0.015, run_time=0.85),
            swap(check_lbl, nearby_lbl, run_time=0.35),
        )
        self.finish()


class S11GradLimits(SpokenScene):
    """Preserved frozen slice + EM two-outcome inset + live-imaging gold panel with extending fiber."""

    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")

        # Frozen preserved tissue slice at left
        slc = brain_slice(center=(-3.1, -0.45, 0), width=4.8, height=3.9)
        pres_tag = chip("preserved tissue", color=TEXT, size=22, pad=0.12, fill_opacity=0.18).move_to([-3.1, -2.85, 0])
        # Stationary row of short, medium, long jet-black fibers
        f_short = Line([-4.6, 0.65, 0], [-3.5, 0.65, 0], color=INK_BLACK, stroke_width=6.0)
        f_med = Line([-4.6, -0.35, 0], [-2.6, -0.35, 0], color=INK_BLACK, stroke_width=6.0)
        f_long = Line([-4.6, -1.35, 0], [-1.3, -1.35, 0], color=INK_BLACK, stroke_width=6.0)
        fibers = VGroup(f_short, f_med, f_long)

        # Subtle sweeping focus bar (fibers themselves remain completely frozen)
        fy = ValueTracker(0.95)
        fbar = always_redraw(lambda: Line([-5.35, fy.get_value(), 0], [-0.85, fy.get_value(), 0],
                                          color=TEAL, stroke_width=2.8, stroke_opacity=0.55))
        fbar.layout_ok = True

        self.add(badge, slc, pres_tag, fibers, fbar, stag)
        self.play(fy.animate.set_value(-1.65), run_time=4.0, rate_func=smooth)
        self.play(fy.animate.set_value(0.25), run_time=3.2, rate_func=smooth)

        # EM inset: two possible outcomes side by side
        self.at("electron microscopy")
        em_box = RoundedRectangle(corner_radius=0.18, width=5.65, height=3.8,
                                  fill_color=BG, fill_opacity=0.95, stroke_color=TEAL, stroke_width=3.2).move_to([3.0, -0.45, 0])
        em_title = T("test the apparent contact", size=26, color=TEAL, weight=BOLD).move_to([3.0, 1.0, 0])
        # Outcome A: distinct membranes separated by gap
        a_l = RoundedRectangle(corner_radius=0.08, width=0.85, height=1.2, fill_color=SLATE, fill_opacity=0.28, stroke_color=TEAL, stroke_width=2.8).move_to([1.15, -0.4, 0])
        a_r = RoundedRectangle(corner_radius=0.08, width=0.85, height=1.2, fill_color=SLATE, fill_opacity=0.28, stroke_color=TEAL, stroke_width=2.8).move_to([2.35, -0.4, 0])
        a_lbl = T("distinct gap", size=22, color=TEXT).move_to([1.75, -1.5, 0])
        # Outcome B: branches passing at different depths
        b_h = Line([3.45, -0.1, 0], [5.15, -0.1, 0], color=TEXT, stroke_width=5.5)
        b_v = Line([4.3, -1.0, 0], [4.3, -0.3, 0], color=TEAL, stroke_width=5.5)
        b_v2 = Line([4.3, 0.1, 0], [4.3, 0.5, 0], color=TEAL, stroke_width=5.5)
        b_lbl = T("separate depths", size=22, color=TEXT).move_to([4.3, -1.5, 0])
        em_grp = VGroup(em_box, em_title, a_l, a_r, a_lbl, b_h, b_v, b_v2, b_lbl)
        self.play(FadeIn(em_grp, scale=0.94), run_time=0.8)

        # Replaced by gold live-imaging panel with fiber tip genuinely extending over time
        self.at("watch living cells")
        live_box = RoundedRectangle(corner_radius=0.18, width=5.65, height=3.8,
                                    fill_color=SLICE_CREAM, fill_opacity=0.96, stroke_color=GOLD, stroke_width=3.5).move_to([3.0, -0.45, 0])
        live_title = T("living cells: motion", size=28, color=GOLD, weight=BOLD).move_to([3.0, 1.9, 0])
        ext = ValueTracker(0.15)

        def mk_live_fiber():
            p0 = np.array([0.85, -0.45, 0.0])
            p1 = p0 + RIGHT * (0.9 + ext.get_value() * 3.15)
            stem = Line(p0, p1, color=INK_BLACK, stroke_width=7.5)
            stem.set_cap_style(CapStyleType.ROUND)
            tip = Dot(p1, radius=0.16, color=GOLD, stroke_color=INK_BLACK, stroke_width=2.5)
            return VGroup(stem, tip)

        live_fiber = always_redraw(mk_live_fiber)
        self.play(FadeOut(em_grp, run_time=0.45), FadeIn(live_box, run_time=0.45), FadeIn(live_title, run_time=0.45))
        self.add(live_fiber)
        self.play(ext.animate.set_value(1.0), run_time=3.6, rate_func=linear)
        self.finish()


class S12GradEnabled(SpokenScene):
    """Slice shifts left; 3 small labeled schematic objects pop in one per clause (no people, years, authors)."""

    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")

        # Left cream slice anchor
        slc = brain_slice(center=(-4.45, -0.35, 0), width=2.8, height=3.6, corner=0.2)
        hero = make_neuron((-4.45, -0.5, 0), seed=1201, scale=1.15, color=INK_BLACK, stroke=4.2, soma_r=0.13)
        left_grp = VGroup(slc, hero)

        # 1. neuron doctrine: isolated black neuron shapes, no resolved junction
        c1_bg = RoundedRectangle(corner_radius=0.18, width=2.45, height=2.25, fill_color=SLICE_CREAM, fill_opacity=1.0, stroke_color=SLICE_EDGE, stroke_width=2.8)
        n1a = make_neuron(c1_bg.get_center() + LEFT * 0.52 + DOWN * 0.15, seed=1210, scale=0.48, color=INK_BLACK, stroke=3.0, soma_r=0.09)
        n1b = make_neuron(c1_bg.get_center() + RIGHT * 0.52 + UP * 0.12, seed=1211, scale=0.46, color=INK_BLACK, stroke=3.0, soma_r=0.09)
        c1_lbl = T("neuron doctrine", size=24, color=TEXT, weight=BOLD).next_to(c1_bg, DOWN, buff=0.24)
        obj1 = VGroup(c1_bg, n1a, n1b, c1_lbl).move_to([-0.9, -0.25, 0])

        # 2. growth cone: stationary blackened fiber ending in swollen spiky club
        c2_bg = RoundedRectangle(corner_radius=0.18, width=2.45, height=2.25, fill_color=SLICE_CREAM, fill_opacity=1.0, stroke_color=SLICE_EDGE, stroke_width=2.8)
        gc = make_growth_cone(tip_pos=c2_bg.get_center() + RIGHT * 0.28, stem_dir=RIGHT, scale=0.88, color=INK_BLACK)
        c2_lbl = T("growth cone", size=24, color=TEXT, weight=BOLD).next_to(c2_bg, DOWN, buff=0.24)
        obj2 = VGroup(c2_bg, gc, c2_lbl).move_to([2.15, -0.25, 0])

        # 3. radial migration: stationary small black young neuron alongside long vertical radial fiber
        c3_bg = RoundedRectangle(corner_radius=0.18, width=2.45, height=2.25, fill_color=SLICE_CREAM, fill_opacity=1.0, stroke_color=SLICE_EDGE, stroke_width=2.8)
        rad_fiber = Line(c3_bg.get_center() + DOWN * 0.85, c3_bg.get_center() + UP * 0.85, color=SLATE, stroke_width=4.0)
        young_n = VGroup(
            Circle(radius=0.14, fill_color=INK_BLACK, fill_opacity=1.0, stroke_width=0).move_to(c3_bg.get_center() + RIGHT * 0.26 + DOWN * 0.1),
            Line(c3_bg.get_center() + RIGHT * 0.26 + DOWN * 0.1, c3_bg.get_center() + RIGHT * 0.26 + UP * 0.48, color=INK_BLACK, stroke_width=3.2),
        )
        c3_lbl = T("radial migration", size=24, color=TEXT, weight=BOLD).next_to(c3_bg, DOWN, buff=0.24)
        obj3 = VGroup(c3_bg, rad_fiber, young_n, c3_lbl).move_to([5.15, -0.25, 0])

        self.add(badge, left_grp, stag)

        self.at("neuron doctrine")
        self.play(FadeIn(obj1, scale=0.92), run_time=0.65)

        self.at("growth cones")
        self.play(FadeIn(obj2, scale=0.92), run_time=0.65)

        self.at("radial migration")
        self.play(FadeIn(obj3, scale=0.92), run_time=0.65)
        self.finish()


class S13Close(SpokenScene):
    """Corner badge grows into full HopLadder at left (here=3); 4 rungs fill on cues while focus sweeps hero neuron."""

    def construct(self):
        stag = scope_tag("schematic")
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

        # Right-side cream slice holding one traced jet-black neuron with sweeping focus bar
        slc = brain_slice(center=(3.75, -0.15, 0), width=4.3, height=4.4)
        hero = make_neuron((3.75, -0.45, 0), seed=1301, scale=1.45, color=INK_BLACK, stroke=4.8, soma_r=0.16)
        fy = ValueTracker(1.2)
        fbar = always_redraw(lambda: Line([1.75, fy.get_value(), 0], [5.75, fy.get_value(), 0],
                                          color=TEAL, stroke_width=3.2, stroke_opacity=0.65))
        fbar.layout_ok = True

        self.add(lad, slc, hero, fbar, stag)

        # Start gentle focus sweep immediately
        self.at("golgi")
        r0 = lad.fill(0, "Stain only scattered cells")
        self.play(FadeIn(r0, shift=RIGHT * 0.15), fy.animate.set_value(0.25), run_time=0.75)

        self.at("reveals")
        r1 = lad.fill(1, "Silver chromate fills whole branches")
        self.play(FadeIn(r1, shift=RIGHT * 0.15), fy.animate.set_value(-0.55), run_time=0.75)

        self.at("neuron")
        r2 = lad.fill(2, "Light blurs 20 nm synapse gaps")
        self.play(FadeIn(r2, shift=RIGHT * 0.15), fy.animate.set_value(-1.25), run_time=0.75)

        self.at("while")
        r3 = lad.fill(3, "Check gaps, counts, and motion")
        self.play(FadeIn(r3, shift=RIGHT * 0.15), fy.animate.set_value(0.4), run_time=0.95)
        self.finish()


class S14End(EndCard):
    LINE = "Golgi staining reveals scattered neuron shapes,\nwhile tiny gaps and motion need other tools."
