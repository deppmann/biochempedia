# COLOUR MAP (one colour per concept for the whole film)
# - TEAL      (#3FB8C0): the target protein (smooth 3-lobed asymmetric pod), its flat images, and 3D contour maps (incl. Map A)
# - PALE_BLUE (#9BD4F0): water drop, liquid water, vitreous ice film, frozen cell slice
# - AMBER     (#F2B134): electrons (passing through thin ice, exposure beams)
# - SAND      (#C7B299): other (contaminant) molecules removed during purification
# - CREAM     (#F5E9D3): the analogy mug under the light
# - PURPLE    (#B07AE6): Map B ONLY (s07_col_predict, s08_pause, s09_col_answer; used nowhere else)
# - RED       (#FC6255): radiation damage marks, slow-cooling ice crystals crossed out, overfitting fake bump, poor agreement '?', missing views
# - GREEN     (#83C167): checkmarks for reproduced features and good angular coverage
# - GOLD      (#D4A843): active rung and label in level badge, Hex mascot details, countdown ring
# - TEXT      (#E8EAF0): primary text, labels, dashed cutoff line, viewing-angle dots, brackets, arrows, ladder rails/rungs
# - GREY      (#8B93A1): plot axes, tick marks/labels, grid lines, schematic scope tag
#
# ONE PICTURE OF THE WORLD:
# A single asymmetric three-lobed TEAL protein (tall curved arm, central body, short side lobe) in PALE_BLUE water/vitreous ice.
# Through all four ladder levels, copies of this exact protein are frozen in place, imaged by AMBER electrons into noisy flat
# projections, aligned/averaged, split into independent halves to compute an agreement curve (schematic FSC), checked for
# viewing-angle coverage on a globe, and paired with an activity test to link static shapes to function.
#
# PER-SCENE CHANGES (what moves and what it is computed from):
# - s00_g7_hook:     Water drop zooms in; 14 TEAL protein copies drift and tumble along seeded sinusoidal paths (rng seed=7); '?' pulses beside one copy.
# - s01_title:       Standard TitleCard ("Methods Library" / "Single-Particle Cryo-Electron Microscopy").
# - s02_g7_analogy:  Water drop slides left; copies freeze in ice; CREAM mug rotates from side to top casting a computed shadow; flat internal-feature images feed a rotating schematic 3D contour map.
# - s03_hs_freeze:   Hex hops Grade 7->High school; SAND blobs exit during purification; AMBER electrons pass through thin grid film; grid plunges into liquid ethane; slow cooling grows jagged crystals (crossed out) vs fast cooling forms smooth vitreous ice.
# - s04_hs_average:  AMBER electrons transmit through ice onto detector; heavy vs sparse exposure comparison accumulates RED damage vs intact noisy image; noisy images align while computed 1/sqrt(k) noise fades; arrows feed rotating 3D map.
# - s05_hs_uses:     Map shrinks left; 3 schematic labeled icons pop in and settle/pulse once per clause (structural biologist, drug designer, virologist).
# - s06_col_readout: Hex hops High school->College; images split randomly (seed=42) into half 1 & half 2 trays building two maps; computed logistic agreement curve draws live across reciprocal x-axis (1 and 0.5 nm); cutoff & resolution tick drop.
# - s07_col_predict: Same reciprocal plot; computed logistic curves for Map A (TEAL, crossing at 0.5 nm) and Map B (PURPLE, crossing at 1 nm) draw live with crossing dots lighting as spoken; question appears above.
# - s08_pause:       PredictPause (4.5 s) holding the exact s07 plot and question above it while countdown ring empties.
# - s09_col_answer:  Map A dot pulses; crisp (A) vs blurred (B) previews of same TEAL protein appear and clear; arithmetic builds step by step (1 nm ÷ 0.5 nm = 2); crossing label swaps to 'estimate'; single map preview highlights sharper lobe.
# - s10_grad_overfit:Hex hops College->Graduate; noise images aligned to reference grow a fake RED bump ('overfitting'); independent split refines half 1 & half 2 separately, showing GREEN checks on genuine lobes and RED '?' on unsupported bump.
# - s11_grad_angles: Computed orthographic viewing-angle globe (seed=19) shifts dots from uniform coverage (GREEN check) to clustered bands when proteins stick to air-water surface, exposing RED 'missing views'; map softens along missing direction.
# - s12_grad_limits: Two still reconstructed maps ('shape A', 'shape B') hold side by side with NO connecting arrow; 'Working sequence?' appears above; fresh sample + 'measure activity' assay appears linked by 'test together' bracket.
# - s13_grad_enabled:Map shrinks left; 'membrane channels' and 'spliceosome' icons pop in per clause; clear to thin PALE_BLUE frozen cell slice ('cryo-electron tomography') with complexes in place.
# - s14_close:       Corner badge expands into full HopLadder at left (here=3), filling rungs 0..3 on cues; center-right shows frozen copies in ice feeding a rotating schematic 3D map.
# - s15_end:         Standard EndCard with script.json endLine.

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ COLOUR MAP
PALE_BLUE = "#9BD4F0"
AMBER = "#F2B134"
SAND = "#C7B299"
CREAM = "#F5E9D3"
PURPLE = "#B07AE6"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ LEVEL BADGE
class LevelBadge(VGroup):
    """Mini hop ladder inside x: -6.3..-3.6, y: 1.7..3.5, with GOLD bold level name to its right."""

    def __init__(self, level_index=0, **kw):
        super().__init__(**kw)
        self.level_index = level_index
        self.x = -5.98
        self.half = 0.20
        self.y_bottom = 1.90
        self.spacing = 0.36
        top = self.rung_y(3)

        self.rails = VGroup(*[
            Line([self.x + s * self.half, self.y_bottom - 0.12, 0],
                 [self.x + s * self.half, top + 0.42, 0],
                 color=TEXT, stroke_width=3)
            for s in (-1, 1)
        ])
        self.rungs = VGroup(*[
            Line([self.x - self.half, self.rung_y(i), 0],
                 [self.x + self.half, self.rung_y(i), 0],
                 color=TEXT, stroke_width=4)
            for i in range(4)
        ])
        for m in (*self.rails, *self.rungs):
            m.set_cap_style(CapStyleType.ROUND)

        self.gold = Line([self.x - self.half * 0.85, self.rung_y(level_index), 0],
                         [self.x + self.half * 0.85, self.rung_y(level_index), 0],
                         color=GOLD, stroke_width=4.5)
        self.gold.layout_ok = True

        self.hex = hex_mascot(0.36)
        self.hex.layout_ok = True
        self.hex.move_to(self.stand(level_index))

        self.name_label = self._make_name(level_index)
        self.name_label.layout_ok = True
        self.add(self.rails, self.rungs, self.gold, self.hex, self.name_label)

    def rung_y(self, i):
        return self.y_bottom + i * self.spacing

    def stand(self, i):
        return np.array([self.x, self.rung_y(i) + self.hex.height / 2 + 0.02, 0.0])

    def _make_name(self, i):
        lbl = T(LEVEL_NAMES[i], size=32, color=GOLD, weight=BOLD)
        if lbl.width > 1.98:
            lbl.scale(1.98 / lbl.width)
        lbl.move_to([self.x + self.half + 0.16, 2.55, 0], aligned_edge=LEFT)
        lbl.layout_ok = True
        return lbl

    def hop_to(self, scene, new_index, run_time=0.6):
        """Hex hops up one rung in a short arc, gold moves, name swaps cleanly, subtle pop once."""
        new_lbl = self._make_name(new_index)
        old_lbl = self.name_label
        self.level_index = new_index
        self.name_label = new_lbl
        scene.play(
            self.hex.animate(path_arc=-1.0).move_to(self.stand(new_index)),
            self.gold.animate.move_to([self.x, self.rung_y(new_index), 0]),
            FadeOut(old_lbl, run_time=run_time * 0.45),
            run_time=run_time,
            rate_func=smooth,
        )
        self.remove(old_lbl)
        scene.remove(old_lbl)
        self.add(new_lbl)
        scene.play(FadeIn(new_lbl), run_time=0.20)
        scene.play(
            self.animate.scale(1.10),
            rate_func=there_and_back,
            run_time=0.22,
        )


def level_badge(level_index):
    return LevelBadge(level_index)


# ------------------------------------------------------------------ PROTEIN SHAPE HELPERS
def _protein_control_pts(scale=1.0, bent=False):
    """Smooth asymmetric 3-lobed pod (tall curved arm, central body, short side lobe).
    No molecular structures: pure smooth geometric pod."""
    if bent:
        raw = [
            (-0.18, -0.45), (0.28, -0.42), (0.58, -0.14),   # base -> short side lobe
            (0.62, 0.12), (0.34, 0.24), (0.22, 0.16),       # side lobe top -> neck
            (0.28, 0.50), (0.14, 0.88), (-0.18, 0.90),      # bent tall arm
            (-0.40, 0.72), (-0.30, 0.36), (-0.42, 0.08),    # arm inner -> central body
            (-0.46, -0.22),
        ]
    else:
        raw = [
            (-0.20, -0.46), (0.28, -0.42), (0.64, -0.16),   # base -> short side lobe
            (0.66, 0.12), (0.36, 0.26), (0.18, 0.18),       # side lobe top -> neck
            (0.10, 0.58), (-0.16, 0.94), (-0.42, 0.82),     # tall curved arm
            (-0.50, 0.50), (-0.34, 0.24), (-0.46, -0.02),   # arm inner -> central body
            (-0.42, -0.28),
        ]
    return [np.array([x * scale, y * scale, 0.0]) for x, y in raw]


def protein_pod(scale=0.55, color=TEAL, fill_opacity=0.88, stroke_width=2.5,
                stroke_color=TEXT, angle=0.0, bent=False):
    """Our film's consistent asymmetric 3-lobed TEAL protein shape."""
    pts = _protein_control_pts(scale=scale, bent=bent)
    pod = VMobject()
    pod.set_points_smoothly(pts + [pts[0]])
    pod.make_smooth()
    pod.set_fill(color, opacity=fill_opacity)
    pod.set_stroke(stroke_color, width=stroke_width, opacity=0.65)
    # Subtle inner lobe ridge lines (schematic volume hint, not atomic)
    inner = VMobject()
    ipts = [p * 0.58 + np.array([-0.03 * scale, -0.02 * scale, 0]) for p in pts]
    inner.set_points_smoothly(ipts + [ipts[0]])
    inner.set_fill(WHITE, opacity=0.14)
    inner.set_stroke(opacity=0)
    g = VGroup(pod, inner)
    g.body = pod
    if angle != 0.0:
        g.rotate(angle)
    return g


def protein_projection(size=1.05, angle=0.0, noise=0.0, blur=0.0, seed=1,
                       frame_color=GREY, tint=TEAL, show_bump=False, sharp_lobe=False):
    """Flat 2D cryo-EM projection tile: lighter/darker internal density features (not a solid
    silhouette) plus computed Gaussian-like noise speckles."""
    rng = np.random.default_rng(seed)
    box = Square(side_length=size, fill_color="#131822", fill_opacity=0.95,
                 stroke_color=frame_color, stroke_width=2.0)

    # Soft internal density blobs representing projected protein mass
    opacity_scale = max(0.18, 0.72 - 0.52 * min(noise, 1.0))
    spread = 1.0 + 0.35 * blur
    core = protein_pod(scale=size * 0.42 * spread, color=tint,
                       fill_opacity=opacity_scale * 0.42, stroke_width=0, angle=angle)
    core.move_to(box.get_center())

    # Internal density peaks (brighter & darker sub-regions)
    peaks = VGroup()
    peak_specs = [
        (-0.10, 0.16, 0.11, 0.18, 0.85),   # tall arm density
        (-0.04, -0.06, 0.16, 0.14, 0.95),  # central body density
        (0.16, -0.05, 0.11, 0.09, 0.78),   # side lobe density
    ]
    for dx, dy, rx, ry, w in peak_specs:
        # Rotate peak around center
        ca, sa = np.cos(angle), np.sin(angle)
        px = (dx * ca - dy * sa) * size
        py = (dx * sa + dy * ca) * size
        if sharp_lobe and dy > 0.1:
            e = Ellipse(width=rx * size * 1.15, height=ry * size * 1.15,
                        fill_color=TEAL, fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.8)
        elif blur > 0.4:
            e = Ellipse(width=rx * size * (1.2 + 0.9 * blur), height=ry * size * (1.2 + 0.9 * blur),
                        fill_color=tint, fill_opacity=opacity_scale * 0.38 * w, stroke_width=0)
        else:
            e = Ellipse(width=rx * size * 1.35, height=ry * size * 1.35,
                        fill_color=tint, fill_opacity=opacity_scale * 0.65 * w, stroke_width=0)
        e.rotate(angle).move_to(box.get_center() + np.array([px, py, 0]))
        peaks.add(e)

    # Dark phase-contrast ring hint inside clean images
    g = VGroup(box, core, peaks)

    if show_bump:
        bump = Dot(box.get_center() + np.array([0.22 * size, 0.18 * size, 0]),
                   radius=size * 0.09, color=RED, fill_opacity=0.9)
        g.add(bump)

    # Computed random speckle noise
    if noise > 0.01:
        n_dots = int(14 + 48 * min(noise, 1.3))
        sp = VGroup()
        for _ in range(n_dots):
            nx = rng.uniform(-0.44 * size, 0.44 * size)
            ny = rng.uniform(-0.44 * size, 0.44 * size)
            shade = rng.choice(["#C8CED8", "#6B7280", "#E8EAF0"])
            d = Dot(box.get_center() + np.array([nx, ny, 0]),
                    radius=size * rng.uniform(0.016, 0.032),
                    color=shade, fill_opacity=min(0.82, 0.25 + 0.55 * noise))
            sp.add(d)
        g.add(sp)
        g.speckles = sp
    else:
        g.speckles = VGroup()

    return g


def contour_map_3d(scale=1.1, rot=0.0, softness=0.0, color=TEAL, bent=False,
                   fake_bump=False, sharp_arm=False, blur_axis=None):
    """Layered iso-contour schematic 3D density map of our protein pod.
    rot varies perspective foreshortening horizontally to read as a rotating 3D map."""
    sx = 0.72 + 0.28 * np.cos(rot)
    skew = 0.18 * np.sin(rot)
    layers = VGroup()
    n_layers = 4
    for i in range(n_layers):
        frac = 1.0 - i * 0.17
        op = 0.22 + i * 0.18 - 0.10 * softness
        sw = max(0.0, 2.2 - i * 0.35 - 1.2 * softness)
        if blur_axis == "x":
            w_scale = scale * frac * (1.0 + 0.18 * (1.0 - i / n_layers)) * sx
            h_scale = scale * frac
        else:
            w_scale = scale * frac * sx
            h_scale = scale * frac
        pts = _protein_control_pts(scale=h_scale, bent=bent)
        pts = [np.array([p[0] * (w_scale / max(h_scale, 1e-6)) + skew * p[1], p[1], 0.0]) for p in pts]
        m = VMobject()
        m.set_points_smoothly(pts + [pts[0]])
        m.make_smooth()
        shade = interpolate_color(ManimColor(color), ManimColor(WHITE), i * 0.16)
        m.set_fill(shade, opacity=max(0.14, op))
        m.set_stroke(TEXT if i == 0 else shade, width=sw, opacity=max(0.12, 0.55 - 0.35 * softness))
        m.shift(np.array([0.04 * np.sin(rot) * i, 0.03 * i, 0.0]))
        layers.add(m)

    if sharp_arm:
        # Crisper contour outline on tall curved arm only
        arm_ring = Arc(radius=0.34 * scale, start_angle=0.2, angle=2.4,
                       color=TEXT, stroke_width=3.5).move_to(np.array([-0.16 * scale * sx, 0.52 * scale, 0]))
        layers.add(arm_ring)

    if fake_bump:
        bump = Ellipse(width=0.36 * scale, height=0.28 * scale,
                       fill_color=RED, fill_opacity=0.88, stroke_color=TEXT, stroke_width=2.0)
        bump.move_to(np.array([0.42 * scale * sx, 0.34 * scale, 0]))
        layers.add(bump)

    if blur_axis == "x":
        # Soft translucent blur bands on the side direction indicating reduced directional detail
        for s in (-1, 1):
            b = Ellipse(width=0.28 * scale, height=0.95 * scale,
                        fill_color=color, fill_opacity=0.18, stroke_width=0)
            b.move_to(np.array([s * 0.55 * scale, 0.12 * scale, 0]))
            layers.add(b)

    return layers


def water_drop_shape(radius=2.55, color=PALE_BLUE):
    """Smooth schematic water droplet."""
    pts = [
        np.array([0.0, radius * 1.18, 0]),
        np.array([radius * 0.56, radius * 0.42, 0]),
        np.array([radius * 0.96, -radius * 0.25, 0]),
        np.array([radius * 0.72, -radius * 0.88, 0]),
        np.array([0.0, -radius * 1.06, 0]),
        np.array([-radius * 0.72, -radius * 0.88, 0]),
        np.array([-radius * 0.96, -radius * 0.25, 0]),
        np.array([-radius * 0.56, radius * 0.42, 0]),
    ]
    d = VMobject()
    d.set_points_smoothly(pts + [pts[0]])
    d.make_smooth()
    d.set_fill(color, opacity=0.18)
    d.set_stroke(color, width=3.5, opacity=0.85)
    return d


def make_check(color=GREEN, size=0.34):
    """Clean geometric checkmark."""
    m = VMobject(color=color, stroke_width=5)
    m.set_points_as_corners([
        np.array([-0.5 * size, 0.0, 0]),
        np.array([-0.15 * size, -0.38 * size, 0]),
        np.array([0.55 * size, 0.42 * size, 0]),
    ])
    m.set_cap_style(CapStyleType.ROUND)
    return m


def make_cross(color=RED, size=0.45):
    """Clean geometric X mark."""
    l1 = Line([-size, -size, 0], [size, size, 0], color=color, stroke_width=6)
    l2 = Line([-size, size, 0], [size, -size, 0], color=color, stroke_width=6)
    return VGroup(l1, l2)


# ------------------------------------------------------------------ AGREEMENT PLOT (RECIPROCAL X-AXIS)
# Spatial frequency s = 1 / d (nm^-1) increases linearly to the right:
# d = 1.0 nm -> s = 1.0 ; d = 0.5 nm -> s = 2.0 (exactly twice as far from origin!)
CUTOFF = 0.30
_C_LOGIT = float(np.log(1.0 / CUTOFF - 1.0))


def agreement_fn(s_cut, k=4.8):
    """Computed smooth logistic FSC-like agreement curve crossing CUTOFF at s = s_cut."""
    return lambda s: 1.0 / (1.0 + np.exp(k * (s - s_cut) + _C_LOGIT))


def build_agreement_plot(box=(-4.1, 2.6, -1.9, 1.45)):
    """Reciprocal-x agreement plot shared by s06, s07, s08, s09."""
    x0, x1, y0, y1 = box
    P = Plot(
        box=box,
        xr=(0.0, 2.5),
        yr=(0.0, 1.08),
        xticks=[(1.0, "1"), (2.0, "0.5")],
        yticks=[],
        xlabel="detail size (nm)",
        ylabel="agreement",
        color=GREY,
        size=24,
        label_size=26,
        stroke=3,
    )
    # y-axis qualitative labels
    more_lbl = T("more", size=22, color=TEXT).next_to(P.pt(0.0, 0.96), LEFT, buff=0.16)
    less_lbl = T("less", size=22, color=TEXT).next_to(P.pt(0.0, 0.08), LEFT, buff=0.16)
    # x-axis qualitative direction labels (well below "detail size (nm)")
    coarse_lbl = T("coarse", size=22, color=TEXT).move_to([P.pt(0.32, 0.0)[0], y0 - 1.15, 0])
    fine_lbl = T("fine", size=22, color=TEXT).move_to([P.pt(2.22, 0.0)[0], y0 - 1.15, 0])
    dir_arrow = Arrow(
        coarse_lbl.get_right() + RIGHT * 0.14,
        fine_lbl.get_left() + LEFT * 0.14,
        buff=0, color=TEXT, stroke_width=3, max_tip_length_to_length_ratio=0.09,
    )
    P.more_lbl = more_lbl
    P.less_lbl = less_lbl
    P.coarse_lbl = coarse_lbl
    P.fine_lbl = fine_lbl
    P.dir_arrow = dir_arrow
    P.add(more_lbl, less_lbl, coarse_lbl, fine_lbl, dir_arrow)
    return P


def build_predict_backdrop():
    """Exact shared backdrop for s07_col_predict and s08_pause."""
    P = build_agreement_plot(box=(-4.1, 2.5, -1.9, 1.45))
    fn_a = agreement_fn(s_cut=2.0, k=4.8)  # 0.5 nm
    fn_b = agreement_fn(s_cut=1.0, k=4.8)  # 1.0 nm

    cutoff_line = DashedLine(P.pt(0.0, CUTOFF), P.pt(2.5, CUTOFF),
                             color=TEXT, stroke_width=3, dash_length=0.14)
    cutoff_lbl = T("cutoff", size=24, color=TEXT).next_to(P.pt(2.5, CUTOFF), RIGHT, buff=0.14)

    curve_a = P.curve(fn_a, color=TEAL, width=6)
    curve_b = P.curve(fn_b, color=PURPLE, width=6)

    dot_a = Dot(P.pt(2.0, CUTOFF), radius=0.12, color=TEAL, stroke_color=TEXT, stroke_width=3)
    dot_b = Dot(P.pt(1.0, CUTOFF), radius=0.12, color=PURPLE, stroke_color=TEXT, stroke_width=3)

    lbl_a = T("Map A", size=28, color=TEAL, weight=BOLD).move_to(P.pt(2.12, 0.78))
    lbl_b = T("Map B", size=28, color=PURPLE, weight=BOLD).move_to(P.pt(0.32, 0.44))

    tag_a = M("0.5 nm", size=24, color=TEAL).move_to(dot_a.get_center() + np.array([0.74, 0.48, 0]))
    tag_b = M("1 nm", size=24, color=PURPLE).move_to(dot_b.get_center() + np.array([0.50, 0.36, 0]))

    stag = scope_tag("schematic")
    return VGroup(P, cutoff_line, cutoff_lbl, curve_a, curve_b, dot_a, dot_b, lbl_a, lbl_b, tag_a, tag_b, stag)


# ------------------------------------------------------------------ SCENE 00: HOOK
class S00G7Hook(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(7)
        badge = level_badge(0)
        drop_center = np.array([0.0, -0.08, 0.0])
        drop_base = water_drop_shape(radius=2.55, color=PALE_BLUE)

        # 14 identical TEAL 3-lobed proteins drifting and tumbling smoothly inside the drop
        proteins = VGroup()
        params = []
        for i in range(14):
            r = rng.uniform(0.28, 1.48)
            theta = i * (TAU / 14.0) + rng.uniform(-0.16, 0.16)
            base_rel = np.array([r * np.cos(theta) * 1.12, r * np.sin(theta) * 0.82 - 0.12, 0.0])
            ang0 = rng.uniform(0, TAU)
            spd_ang = rng.uniform(0.65, 1.25) * rng.choice([-1, 1])
            spd_x = rng.uniform(0.42, 0.72)
            spd_y = rng.uniform(0.38, 0.68)
            ph = rng.uniform(0, TAU)
            p = protein_pod(scale=0.34, color=TEAL, angle=ang0)
            p.move_to(drop_center + base_rel)
            proteins.add(p)
            params.append((base_rel, spd_ang, spd_x, spd_y, ph))

        clock = ValueTracker(0.0)
        zoom = ValueTracker(0.86)

        # Drive drop zoom and protein drift/tumble from shared ValueTrackers so nothing conflicts
        drop = always_redraw(lambda: water_drop_shape(radius=2.55 * zoom.get_value(), color=PALE_BLUE).move_to(drop_center))

        def make_drift_updater(idx):
            base_rel, spd_ang, spd_x, spd_y, ph = params[idx]
            prev_t = [0.0]
            prev_z = [1.0]

            def updater(m, dt=0):
                t = clock.get_value()
                z = zoom.get_value()
                d_ang = (t - prev_t[0]) * spd_ang
                prev_t[0] = t
                if abs(d_ang) > 1e-6:
                    m.rotate(d_ang)
                scale_ratio = z / prev_z[0]
                if abs(scale_ratio - 1.0) > 1e-6:
                    m.scale(scale_ratio)
                    prev_z[0] = z
                drift = np.array([
                    0.26 * np.sin(spd_x * t + ph),
                    0.22 * np.cos(spd_y * t + ph * 1.25),
                    0.0,
                ])
                m.move_to(drop_center + z * (base_rel + drift))
            return updater

        for i, p in enumerate(proteins):
            p.add_updater(make_drift_updater(i))
            make_drift_updater(i)(p, 0)

        self.play(FadeIn(badge), FadeIn(drop), FadeIn(proteins), run_time=0.6)
        self.play(
            clock.animate.set_value(4.0),
            zoom.animate.set_value(1.18),
            run_time=4.0,
            rate_func=linear,
        )

        # On "How can scientists see a shape this small?", highlight one inner protein with '?' inside drop
        self.at("how can scientists")
        # Pick the protein closest to the center of the drop so '?' stays clearly inside the wide middle
        target = min(proteins, key=lambda p: np.linalg.norm(p.get_center() - np.array([-0.25, -0.10, 0.0])))
        hl_ring = always_redraw(lambda: Circle(radius=0.38 * zoom.get_value(), color=GOLD, stroke_width=3.2).move_to(target.get_center()))
        q_chip = boxed_label("?", color=TEXT, size=34, box=(0.64, 0.64), fill_opacity=0.28)
        q_chip.add_updater(lambda m: m.next_to(target, DR, buff=0.34))
        pointer = always_redraw(lambda: Line(
            q_chip.get_corner(UL) + np.array([-0.06, 0.06, 0]),
            target.get_center() + (q_chip.get_corner(UL) - target.get_center()) / max(np.linalg.norm(q_chip.get_corner(UL) - target.get_center()), 1e-6) * (0.40 * zoom.get_value()),
            color=TEXT, stroke_width=2.5,
        ))
        self.play(Create(hl_ring), FadeIn(pointer), FadeIn(q_chip), run_time=0.35)
        self.play(
            clock.animate.set_value(5.6),
            q_chip.animate.scale(1.14),
            run_time=0.85,
            rate_func=there_and_back,
        )
        self.play(clock.animate.set_value(7.1), run_time=1.0, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ SCENE 01: TITLE
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Single-Particle Cryo-Electron Microscopy"


# ------------------------------------------------------------------ SCENE 02: GRADE 7 ANALOGY
def _build_mug_and_shadow(angle_rad):
    """Schematic CREAM mug under fixed light above, casting computed flat shadow below.
    Keeps the mug's right-side handle visible in BOTH side view and top view;
    side-view shadow includes the handle silhouette, top-view shadow is a plain circle."""
    # Fixed light source indicator
    light_bulb = Circle(radius=0.16, color=GOLD, fill_color=GOLD, fill_opacity=0.85).move_to([2.4, 2.55, 0])
    rays = VGroup(
        Line([2.25, 2.38, 0], [1.45, -1.65, 0], color=GOLD, stroke_width=1.5, stroke_opacity=0.3),
        Line([2.55, 2.38, 0], [3.35, -1.65, 0], color=GOLD, stroke_width=1.5, stroke_opacity=0.3),
    )

    # Rotate mug between side view (angle=0) and top view (angle=PI/2)
    t = float(np.clip(angle_rad / (PI / 2), 0.0, 1.0))
    center = np.array([2.35, 0.55, 0])

    body_w = 1.24
    body_h = 1.44 * (1.0 - t) + 1.24 * t
    sh_center = np.array([2.35, -1.65, 0])

    if t < 0.85:
        mug_body = RoundedRectangle(corner_radius=0.10 + 0.52 * t, width=body_w, height=body_h,
                                    color=CREAM, fill_color=CREAM, fill_opacity=0.90, stroke_width=2.5)
        mug_body.move_to(center)
        # Rim opening grows smoothly as mug tilts toward top view
        rim = Ellipse(width=body_w * 0.86, height=0.18 + 0.84 * t,
                      color="#3A3128", fill_color="#2A241E", fill_opacity=0.85, stroke_width=2.0)
        rim.move_to(center + UP * (body_h * 0.43 * (1.0 - t)))
        # Handle: full C-arc in side view, smoothly shortening into top-view stub protruding on right
        handle_arc = Arc(radius=0.34, start_angle=-PI / 2, angle=PI,
                         color=CREAM, stroke_width=12)
        handle_arc.stretch(1.0 - 0.15 * t, dim=0)
        handle_arc.stretch(1.0 - 0.72 * t, dim=1)
        handle_arc.move_to(center + RIGHT * (body_w / 2 + handle_arc.width / 2 - 0.14))
        mug = VGroup(handle_arc, mug_body, rim)

        # Shadow directly below matches side silhouette (including handle!) and rounds toward circle
        sh_w = 1.26
        sh_h = 1.46 * (1.0 - t) + 1.26 * t
        sh_body = RoundedRectangle(corner_radius=0.10 + 0.53 * t, width=sh_w, height=sh_h,
                                   color=GREY, fill_color="#252A36", fill_opacity=0.92, stroke_width=2.2)
        sh_body.move_to(sh_center)
        if t < 0.75:
            fade = max(0.0, 1.0 - t / 0.75)
            sh_handle_outer = Arc(radius=0.34 * (0.4 + 0.6 * fade), start_angle=-PI / 2, angle=PI,
                                  color=GREY, stroke_width=16)
            sh_handle_inner = Arc(radius=0.34 * (0.4 + 0.6 * fade), start_angle=-PI / 2, angle=PI,
                                  color="#252A36", stroke_width=11.5)
            sh_h_grp = VGroup(sh_handle_outer, sh_handle_inner)
            sh_h_grp.stretch(0.35 + 0.65 * fade, dim=1)
            sh_h_grp.move_to(sh_center + RIGHT * (sh_w / 2 + sh_h_grp.width / 2 - 0.14))
            shadow = VGroup(sh_h_grp, sh_body)
        else:
            shadow = sh_body
    else:
        # Pure top view: CREAM circle WITH its handle visibly sticking out on the right;
        # the shadow directly below is a plain circle hiding the handle and height.
        mug_body = Circle(radius=0.62, color=CREAM, fill_color=CREAM, fill_opacity=0.90, stroke_width=2.5).move_to(center)
        rim = Circle(radius=0.51, color="#3A3128", fill_color="#2A241E", fill_opacity=0.85, stroke_width=2.0).move_to(center)
        top_handle = RoundedRectangle(corner_radius=0.09, width=0.46, height=0.22,
                                      color=CREAM, fill_color=CREAM, fill_opacity=0.90, stroke_width=2.0)
        top_handle.move_to(center + RIGHT * (0.62 + 0.14))
        mug = VGroup(top_handle, mug_body, rim)
        shadow = Circle(radius=0.64, color=GREY, fill_color="#252A36", fill_opacity=0.92, stroke_width=2.2).move_to(sh_center)

    screen = Line([1.15, -2.55, 0], [3.65, -2.55, 0], color=GREY, stroke_width=3)
    return VGroup(rays, light_bulb, mug, shadow, screen), shadow


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge)

        # Ice slab at left holding frozen TEAL proteins in fixed poses
        ice_box = RoundedRectangle(corner_radius=0.28, width=4.4, height=3.1,
                                   color=PALE_BLUE, fill_color=PALE_BLUE, fill_opacity=0.16,
                                   stroke_width=3).move_to([-3.2, -0.5, 0])
        ice_lbl = T("frozen ice", size=24, color=PALE_BLUE).next_to(ice_box, DOWN, buff=0.18)

        poses = [
            (-4.45, 0.25, 0.35),
            (-3.20, 0.48, -0.95),
            (-2.05, 0.12, 1.85),
            (-4.35, -1.15, -2.10),
            (-3.05, -1.25, 0.85),
            (-1.90, -1.22, -0.35),
        ]
        particles = VGroup()
        for x, y, ang in poses:
            p = protein_pod(scale=0.38, color=TEAL, angle=ang).move_to([x, y, 0])
            particles.add(p)

        self.play(FadeIn(ice_box), FadeIn(particles), FadeIn(ice_lbl), run_time=0.55)

        # On "cryo-em" show acronym expansion (well clear of gold light bulb at (2.4, 2.55))
        self.at("cryo em")
        eq_lbl = T("cryo-EM = cryo-electron microscopy", size=28, color=TEXT).move_to([1.2, 3.12, 0])
        self.play(FadeIn(eq_lbl, shift=DOWN * 0.12), run_time=0.45)

        # On "called particles" tag one frozen copy cleanly above ice border
        self.at("called particles")
        p_tag = boxed_label("particle", color=TEXT, size=24, pad=0.14).next_to(ice_box, UP, buff=0.22)
        self.play(FadeIn(p_tag), run_time=0.35)

        # On "like a mug's shadow" show rotating mug & computed shadow at center-right
        self.at("like a mug's shadow")
        self.play(FadeOut(p_tag), run_time=0.2)
        mug_t = ValueTracker(0.0)
        mug_group = always_redraw(lambda: _build_mug_and_shadow(mug_t.get_value())[0])
        shadow_lbl = T("shadow", size=24, color=TEXT).move_to([2.4, -2.92, 0])
        self.play(FadeIn(mug_group), FadeIn(shadow_lbl), run_time=0.4)
        self.play(mug_t.animate.set_value(PI / 2), run_time=1.35, rate_func=smooth)

        # On "one view hides the full shape" pulse the plain circle top-view shadow
        self.at("one view hides")
        ring = Circle(radius=0.78, color=GOLD, stroke_width=4.5).move_to([2.4, -1.65, 0])
        self.play(Create(ring), run_time=0.35)
        self.play(ring.animate.scale(1.16), rate_func=there_and_back, run_time=0.6)

        # On "combining thousands of views" replace mug with flat internal-feature images feeding rotating 3D map
        self.at("combining thousands")
        self.play(FadeOut(mug_group), FadeOut(shadow_lbl), FadeOut(ring), FadeOut(eq_lbl), run_time=0.35)

        # Three flat TEAL-toned projection images under frozen ice (particles stay fixed in ice!)
        img_specs = [(-4.3, -2.65, 0.35, 11), (-3.15, -2.65, -0.95, 12), (-2.0, -2.65, 1.85, 13)]
        proj_imgs = VGroup()
        view_lines = VGroup()
        for (px, py, ang, sd), part in zip(img_specs, particles[:3]):
            im = protein_projection(size=0.92, angle=ang, noise=0.18, seed=sd).move_to([px, py, 0])
            ln = Line(part.get_bottom() + DOWN * 0.04, im.get_top() + UP * 0.04,
                      color=TEXT, stroke_width=1.8, stroke_opacity=0.65)
            proj_imgs.add(im)
            view_lines.add(ln)

        self.play(FadeOut(ice_lbl), FadeIn(view_lines), FadeIn(proj_imgs), run_time=0.45)

        # Rotating schematic 3D contour map at right fed by those flat images
        rot_t = ValueTracker(0.0)
        map_center = np.array([2.75, -0.35, 0])
        map_mob = always_redraw(lambda: contour_map_3d(scale=1.65, rot=rot_t.get_value()).move_to(map_center))
        map_lbl = T("3D map", size=28, color=TEAL, weight=BOLD).move_to([2.75, -2.25, 0])
        stag = scope_tag("schematic")

        feed_arrows = VGroup(*[
            Arrow(im.get_right() + RIGHT * 0.06, map_center + LEFT * 1.15 + DOWN * (0.25 * (i - 1)),
                  buff=0.04, color=TEXT, stroke_width=2.2, max_tip_length_to_length_ratio=0.08)
            for i, im in enumerate(proj_imgs)
        ])
        self.play(FadeIn(feed_arrows), FadeIn(map_mob), FadeIn(map_lbl), FadeIn(stag), run_time=0.55)
        self.play(rot_t.animate.set_value(TAU * 0.75), run_time=2.6, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ SCENE 03: HIGH SCHOOL FREEZE
class S03HsFreeze(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(23)
        badge = level_badge(0)
        self.add(badge)

        # Step 1: Purify the protein — Hex hops Grade 7 -> High school on "purify the protein"
        self.at("purify the protein")
        mix_box = RoundedRectangle(corner_radius=0.22, width=3.9, height=3.1,
                                   color=PALE_BLUE, fill_color=PALE_BLUE, fill_opacity=0.14,
                                   stroke_width=2.8).move_to([-2.7, -0.4, 0])
        teals = VGroup(*[
            protein_pod(scale=0.34, color=TEAL, angle=rng.uniform(0, TAU)).move_to(
                [-2.7 + dx, -0.4 + dy, 0])
            for dx, dy in [(-1.05, 0.72), (0.05, 0.58), (1.02, -0.05), (-0.65, -0.68), (0.62, -0.82)]
        ])
        sands = VGroup(*[
            Circle(radius=rng.uniform(0.18, 0.28), color=SAND, fill_color=SAND, fill_opacity=0.82,
                   stroke_width=1.5).move_to([-2.7 + dx, -0.4 + dy, 0])
            for dx, dy in [(-0.25, 1.0), (0.95, 0.85), (-1.15, -0.08), (0.05, -0.25), (1.15, -0.95)]
        ])
        self.add(mix_box, teals, sands)
        badge.hop_to(self, 1, run_time=0.6)

        # SAND contaminant blobs removed, TEAL stays
        purified_lbl = T("purified protein", size=28, color=TEAL, weight=BOLD).next_to(mix_box, DOWN, buff=0.22)
        self.play(
            *[s.animate.shift(DOWN * 2.4).set_opacity(0.0) for s in sands],
            FadeIn(purified_lbl),
            run_time=1.2,
        )
        self.remove(sands)

        # Step 2: Spread it thinly on a grid so electrons pass through
        self.at("spread it thinly")
        self.play(FadeOut(mix_box), FadeOut(teals), FadeOut(purified_lbl), run_time=0.35)

        grid_ring = Circle(radius=1.85, color=GREY, stroke_width=8).move_to([-1.2, -0.3, 0])
        grid_lines = VGroup()
        for off in (-1.1, -0.55, 0.0, 0.55, 1.1):
            half_chord = np.sqrt(max(0.0, 1.85 ** 2 - off ** 2))
            grid_lines.add(Line([-1.2 + off, -0.3 - half_chord, 0], [-1.2 + off, -0.3 + half_chord, 0],
                                color=GREY, stroke_width=2.0))
            grid_lines.add(Line([-1.2 - half_chord, -0.3 + off, 0], [-1.2 + half_chord, -0.3 + off, 0],
                                color=GREY, stroke_width=2.0))
        film = Circle(radius=1.80, color=PALE_BLUE, fill_color=PALE_BLUE, fill_opacity=0.24,
                      stroke_width=0).move_to([-1.2, -0.3, 0])
        grid_lbl = T("thin film on grid", size=28, color=PALE_BLUE).next_to(grid_ring, DOWN, buff=0.2)
        grid_grp = VGroup(film, grid_lines, grid_ring)
        self.play(FadeIn(grid_grp), FadeIn(grid_lbl), run_time=0.55)

        self.at("electrons pass through")
        e_dots = VGroup(*[
            Dot(radius=0.09, color=AMBER).move_to([-1.2 + dx, 2.25, 0])
            for dx in (-0.75, -0.25, 0.25, 0.75)
        ])
        self.add(e_dots)
        self.play(
            *[d.animate.move_to([d.get_x(), -2.35, 0]) for d in e_dots],
            run_time=1.35,
            rate_func=linear,
        )
        self.play(FadeOut(e_dots), run_time=0.15)

        # Step 3: Plunge into liquid ethane
        self.at("plunge it into liquid ethane")
        bath = RoundedRectangle(corner_radius=0.2, width=4.6, height=1.75,
                                color=PALE_BLUE, fill_color=PALE_BLUE, fill_opacity=0.32,
                                stroke_width=3).move_to([-1.2, -1.75, 0])
        bath_lbl = T("liquid ethane", size=28, color=PALE_BLUE, weight=BOLD).next_to(bath, DOWN, buff=0.22)
        self.play(FadeOut(grid_lbl), FadeIn(bath), FadeIn(bath_lbl), run_time=0.4)
        self.play(grid_grp.animate.scale(0.55).move_to([-1.2, -1.55, 0]), run_time=0.75, rate_func=rush_into)

        # Step 4: Two separate schematic outcomes: slow cooling (crystals X'd out) vs fast cooling (vitreous ice)
        self.at("damaging crystals")
        self.play(FadeOut(grid_grp), FadeOut(bath), FadeOut(bath_lbl), run_time=0.3)

        stag = scope_tag("schematic")
        slow_box = RoundedRectangle(corner_radius=0.22, width=4.3, height=3.1,
                                    color=RED, fill_color="#1A151B", fill_opacity=0.92,
                                    stroke_width=2.8).move_to([-2.8, -0.45, 0])
        slow_lbl = T("slow cooling", size=28, color=RED, weight=BOLD).next_to(slow_box, UP, buff=0.18)

        # Jagged crystals pushing proteins
        crystals = VGroup()
        for cx, cy in [(-3.7, -0.15), (-2.0, 0.2), (-2.9, -1.1)]:
            c = Polygon(
                [cx, cy + 0.48, 0], [cx + 0.28, cy + 0.14, 0], [cx + 0.48, cy - 0.18, 0],
                [cx + 0.08, cy - 0.44, 0], [cx - 0.34, cy - 0.20, 0], [cx - 0.24, cy + 0.22, 0],
                color=PALE_BLUE, fill_color=PALE_BLUE, fill_opacity=0.52, stroke_width=2.2,
            )
            crystals.add(c)
        pushed_p = VGroup(
            protein_pod(scale=0.30, color=TEAL, angle=0.5).move_to([-3.2, 0.6, 0]),
            protein_pod(scale=0.30, color=TEAL, angle=-0.8).move_to([-1.6, -1.1, 0]),
        )
        red_x = make_cross(color=RED, size=0.85).move_to(slow_box.get_center())

        fast_box = RoundedRectangle(corner_radius=0.22, width=4.3, height=3.1,
                                    color=PALE_BLUE, fill_color=PALE_BLUE, fill_opacity=0.20,
                                    stroke_width=2.8).move_to([2.9, -0.45, 0])
        fast_lbl = T("fast cooling", size=28, color=PALE_BLUE, weight=BOLD).next_to(fast_box, UP, buff=0.18)
        vit_lbl = T("vitreous ice", size=28, color=PALE_BLUE, weight=BOLD).next_to(fast_box, DOWN, buff=0.18)
        good_p = VGroup(
            protein_pod(scale=0.34, color=TEAL, angle=0.3).move_to([1.85, 0.2, 0]),
            protein_pod(scale=0.34, color=TEAL, angle=-1.1).move_to([3.05, 0.35, 0]),
            protein_pod(scale=0.34, color=TEAL, angle=1.8).move_to([3.95, -0.45, 0]),
            protein_pod(scale=0.34, color=TEAL, angle=-0.4).move_to([2.15, -1.05, 0]),
            protein_pod(scale=0.34, color=TEAL, angle=2.4).move_to([3.45, -1.2, 0]),
        )

        self.play(FadeIn(stag), FadeIn(slow_box), FadeIn(slow_lbl), FadeIn(crystals), FadeIn(pushed_p), run_time=0.6)
        self.play(Create(red_x), run_time=0.4)

        self.at("vitreous ice")
        self.play(FadeOut(slow_box), FadeOut(slow_lbl), FadeOut(crystals), FadeOut(pushed_p), FadeOut(red_x),
                  FadeIn(fast_box), FadeIn(fast_lbl), FadeIn(vit_lbl), FadeIn(good_p), run_time=0.7)

        self.at("keeps proteins hydrated")
        self.play(fast_box.animate.move_to([0.2, -0.35, 0]).scale(1.18),
                  fast_lbl.animate.move_to([0.2, 1.85, 0]),
                  vit_lbl.animate.move_to([0.2, -2.55, 0]),
                  good_p.animate.move_to([0.2, -0.35, 0]).scale(1.18),
                  run_time=0.9)
        self.finish()


# ------------------------------------------------------------------ SCENE 04: HIGH SCHOOL AVERAGE
class S04HsAverage(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # Cross-section of thin PALE_BLUE film near top, AMBER electrons passing through to detector
        film = RoundedRectangle(corner_radius=0.1, width=6.4, height=0.85,
                                color=PALE_BLUE, fill_color=PALE_BLUE, fill_opacity=0.24,
                                stroke_width=2.5).move_to([0.2, 1.75, 0])
        prot = protein_pod(scale=0.32, color=TEAL, angle=0.3).move_to([0.2, 1.75, 0])
        detector = Line([-2.9, -1.65, 0], [3.3, -1.65, 0], color=GREY, stroke_width=4.5)
        det_lbl = T("detector", size=24, color=GREY).next_to(detector, DOWN, buff=0.14)
        proj = protein_projection(size=1.35, angle=0.3, noise=0.85, seed=31).move_to([0.2, -0.55, 0])

        self.play(FadeIn(film), FadeIn(prot), FadeIn(detector), FadeIn(det_lbl), run_time=0.45)
        beam = VGroup(*[Dot(radius=0.07, color=AMBER).move_to([dx, 2.75, 0]) for dx in (-0.8, -0.2, 0.4, 1.0)])
        self.add(beam)
        self.play(*[b.animate.move_to([b.get_x() + (0.28 if i == 2 else 0), -1.60, 0]) for i, b in enumerate(beam)],
                  FadeIn(proj), run_time=1.35, rate_func=linear)
        self.play(FadeOut(beam), run_time=0.15)

        # Side-by-side damage comparison on "they damage proteins"
        self.at("they damage proteins")
        self.play(FadeOut(film), FadeOut(prot), FadeOut(detector), FadeOut(det_lbl), FadeOut(proj), run_time=0.35)

        left_lbl = T("heavy exposure", size=28, color=RED, weight=BOLD).move_to([-2.7, 1.35, 0])
        right_lbl = T("low exposure", size=28, color=AMBER, weight=BOLD).move_to([2.9, 1.35, 0])
        p_heavy = protein_pod(scale=0.72, color=TEAL, angle=0.15).move_to([-2.7, -0.25, 0])
        p_low = protein_pod(scale=0.72, color=TEAL, angle=0.15).move_to([2.9, -0.25, 0])
        dmg_marks = VGroup(
            make_cross(RED, 0.14).move_to([-2.9, 0.28, 0]),
            make_cross(RED, 0.14).move_to([-2.4, -0.35, 0]),
            make_cross(RED, 0.14).move_to([-2.8, -0.68, 0]),
            make_cross(RED, 0.14).move_to([-2.15, -0.05, 0]),
        )
        damaged_lbl = T("damaged", size=26, color=RED).next_to(p_heavy, DOWN, buff=0.32)
        noisy_lbl = T("intact, noisy image", size=26, color=TEXT).next_to(p_low, DOWN, buff=0.22)

        self.play(FadeIn(left_lbl), FadeIn(right_lbl), FadeIn(p_heavy), FadeIn(p_low), run_time=0.45)
        heavy_e = VGroup(*[Dot(radius=0.07, color=AMBER).move_to([-3.3 + i * 0.24, 0.85, 0]) for i in range(6)])
        low_e = VGroup(*[Dot(radius=0.07, color=AMBER).move_to([2.55 + i * 0.7, 0.85, 0]) for i in range(2)])
        self.add(heavy_e, low_e)
        self.play(
            *[d.animate.move_to([d.get_x(), -0.55, 0]) for d in heavy_e],
            *[d.animate.move_to([d.get_x(), -0.55, 0]) for d in low_e],
            LaggedStart(*[Create(mk) for mk in dmg_marks], lag_ratio=0.25),
            FadeIn(damaged_lbl),
            run_time=1.3,
        )
        self.play(FadeOut(heavy_e), FadeOut(low_e), run_time=0.15)

        self.at("low exposure")
        noisy_tile = protein_projection(size=1.22, angle=0.15, noise=0.95, seed=32).move_to([2.9, -2.28, 0])
        self.play(FadeIn(noisy_lbl), FadeIn(noisy_tile), run_time=0.6)

        # Aligning & averaging matching views on "aligning and averaging"
        self.at("aligning and averaging")
        self.play(FadeOut(left_lbl), FadeOut(right_lbl), FadeOut(p_heavy), FadeOut(p_low),
                  FadeOut(dmg_marks), FadeOut(damaged_lbl), FadeOut(noisy_lbl), FadeOut(noisy_tile),
                  run_time=0.35)

        angles = [0.65, -0.55, 1.10, -0.90]
        starts = [(-4.2, 0.2), (-4.2, -1.5), (-2.3, 0.2), (-2.3, -1.5)]
        tiles = VGroup(*[
            protein_projection(size=1.18, angle=a, noise=0.9, seed=40 + i).move_to([x, y, 0])
            for i, (a, (x, y)) in enumerate(zip(angles, starts))
        ])
        k_tracker = ValueTracker(1.0)
        avg_tile = always_redraw(lambda: protein_projection(
            size=1.85, angle=0.0, noise=max(0.14, 0.92 / np.sqrt(k_tracker.get_value())),
            seed=99, frame_color=TEAL,
        ).move_to([2.6, -0.55, 0]))
        avg_lbl = counter("average of {:.0f} views", k_tracker, at=[2.6, -1.95, 0], size=26, color=TEAL, mono=False)

        self.play(FadeIn(tiles), FadeIn(avg_tile), FadeIn(avg_lbl), run_time=0.45)
        self.play(
            *[t.animate.rotate(-a).move_to([0.2, -0.55, 0]) for t, a in zip(tiles, angles)],
            k_tracker.animate.set_value(16.0),
            run_time=3.2,
            rate_func=smooth,
        )
        self.play(
            FadeOut(tiles),
            k_tracker.animate.set_value(25.0),
            avg_tile.animate.shift(LEFT * 0.2),
            run_time=2.2,
            rate_func=linear,
        )

        # Viewing angle arrows feeding rotating 3D map — start on "software estimates" (no 5s dead hold)
        self.at("software estimates")
        self.play(FadeOut(avg_tile), FadeOut(avg_lbl), run_time=0.3)
        ang_tiles = VGroup(*[
            protein_projection(size=0.92, angle=a, noise=0.22, seed=60 + i).move_to([-3.2, -1.6 + i * 1.18, 0])
            for i, a in enumerate((-0.7, 0.2, 1.35))
        ])
        arrows = VGroup(*[
            Arrow(t.get_right() + RIGHT * 0.1, [1.15, -0.45 + (i - 1) * 0.35, 0],
                  buff=0.05, color=TEXT, stroke_width=2.5, max_tip_length_to_length_ratio=0.08)
            for i, t in enumerate(ang_tiles)
        ])
        rot_t = ValueTracker(0.0)
        map_m = always_redraw(lambda: contour_map_3d(scale=1.55, rot=rot_t.get_value(), softness=0.28).move_to([2.85, -0.35, 0]))
        map_lbl = T("3D map", size=28, color=TEAL, weight=BOLD).move_to([2.85, -2.25, 0])
        stag = scope_tag("schematic")
        self.play(FadeIn(ang_tiles), FadeIn(arrows), FadeIn(map_m), FadeIn(map_lbl), FadeIn(stag), run_time=0.6)
        self.play(rot_t.animate.set_value(TAU * 0.9), run_time=4.2, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ SCENE 05: HIGH SCHOOL USES
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # Map shrinks to left
        rot_t = ValueTracker(0.0)
        map_m = always_redraw(lambda: contour_map_3d(scale=0.95, rot=rot_t.get_value()).move_to([-4.6, -0.6, 0]))
        self.play(FadeIn(map_m), run_time=0.4)

        # 1. Structural biologist — schematic multi-lobe cell machine assembly (lobes fitted tightly together)
        self.at("structural biologists")
        lobe_grp = VGroup(
            protein_pod(scale=0.44, color=TEAL, angle=0.15).move_to([-1.18, -0.22, 0]),
            protein_pod(scale=0.40, color=TEAL, angle=2.15).move_to([-0.68, -0.44, 0]),
            protein_pod(scale=0.38, color=TEAL, angle=-1.65).move_to([-0.82, 0.18, 0]),
        )
        hub = Circle(radius=0.22, color=TEAL, fill_color=TEAL, fill_opacity=0.92, stroke_width=0).move_to([-0.88, -0.18, 0])
        lobe_grp.add(hub)
        lbl1 = T("structural biologist", size=26, color=TEXT).move_to([-0.9, -1.65, 0])
        g1 = VGroup(lobe_grp, lbl1)
        self.play(FadeIn(g1, shift=UP * 0.12), rot_t.animate.set_value(1.2), run_time=0.6)
        self.play(lobe_grp.animate.scale(1.12), rate_func=there_and_back, run_time=0.45)

        # 2. Drug designer — smooth TEAL notched binding pocket + abstract WHITE-outlined small molecule fitting inside
        self.at("drug designers")
        pocket_pts = [
            np.array([1.50, -0.68, 0]),
            np.array([1.50, 0.22, 0]),
            np.array([2.28, 0.22, 0]),
            np.array([2.28, 0.04, 0]),
            np.array([1.96, -0.02, 0]),
            np.array([1.92, -0.25, 0]),
            np.array([1.96, -0.48, 0]),
            np.array([2.28, -0.54, 0]),
            np.array([2.28, -0.72, 0]),
        ]
        pocket = Polygon(*pocket_pts, color=TEAL, fill_color=TEAL, fill_opacity=0.82, stroke_color=TEXT, stroke_width=2.0)
        pocket.round_corners(radius=0.09)
        # Abstract WHITE-outlined small molecule (compact rounded peanut/capsule shape, NOT a play triangle!)
        mol_a = Circle(radius=0.16, color=TEXT, fill_color=TEXT, fill_opacity=0.22, stroke_width=3.0).move_to([2.42, -0.25, 0])
        mol_b = Circle(radius=0.12, color=TEXT, fill_color=TEXT, fill_opacity=0.22, stroke_width=3.0).move_to([2.64, -0.14, 0])
        mol_c = Circle(radius=0.12, color=TEXT, fill_color=TEXT, fill_opacity=0.22, stroke_width=3.0).move_to([2.64, -0.36, 0])
        drug = VGroup(mol_a, mol_b, mol_c)
        drug_grp = VGroup(pocket, drug)
        lbl2 = T("drug designer", size=26, color=TEXT).move_to([2.15, -1.65, 0])
        g2 = VGroup(drug_grp, lbl2)
        self.play(FadeIn(g2, shift=UP * 0.12), drug.animate.shift(LEFT * 0.30), rot_t.animate.set_value(2.4), run_time=0.7)

        # 3. Virologist — geometric icosahedral virus shell icon
        self.at("virologists")
        outer = RegularPolygon(n=6, radius=0.66, color=TEAL, fill_color=TEAL, fill_opacity=0.18, stroke_width=3.2).move_to([4.95, -0.25, 0])
        inner = RegularPolygon(n=3, radius=0.40, color=TEXT, stroke_width=2.0).move_to(outer.get_center())
        spokes = VGroup(*[Line(inner.get_vertices()[i], outer.get_vertices()[i * 2], color=TEXT, stroke_width=1.8) for i in range(3)])
        vir_grp = VGroup(outer, inner, spokes)
        lbl3 = T("virologist", size=26, color=TEXT).move_to([4.95, -1.65, 0])
        g3 = VGroup(vir_grp, lbl3)
        self.play(FadeIn(g3, shift=UP * 0.12), rot_t.animate.set_value(3.6), run_time=0.6)
        self.play(vir_grp.animate.scale(1.12), rate_func=there_and_back, run_time=0.45)

        self.play(rot_t.animate.set_value(4.5), run_time=0.8, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ SCENE 06: COLLEGE READOUT
class S06ColReadout(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(42)
        badge = level_badge(1)
        self.add(badge)

        # Hex hops High school -> College on "build two maps"
        self.at("build two maps")
        tiles = VGroup(*[
            protein_projection(size=0.74, angle=rng.uniform(-1.0, 1.0), noise=0.35, seed=100 + i).move_to(
                [-1.3 + (i % 4) * 0.88, 0.35 - (i // 4) * 0.92, 0])
            for i in range(8)
        ])
        self.add(tiles)
        badge.hop_to(self, 2, run_time=0.6)

        # Split randomly into half 1 and half 2 trays
        self.at("random halves")
        perm = rng.permutation(8)
        tray1 = RoundedRectangle(corner_radius=0.16, width=2.8, height=1.35, color=TEAL, stroke_width=2.5).move_to([-2.4, -0.5, 0])
        tray2 = RoundedRectangle(corner_radius=0.16, width=2.8, height=1.35, color=TEAL, stroke_width=2.5).move_to([2.4, -0.5, 0])
        lbl1 = T("half 1", size=26, color=TEAL, weight=BOLD).next_to(tray1, UP, buff=0.15)
        lbl2 = T("half 2", size=26, color=TEAL, weight=BOLD).next_to(tray2, UP, buff=0.15)
        self.play(FadeIn(tray1), FadeIn(tray2), FadeIn(lbl1), FadeIn(lbl2), run_time=0.35)
        anims = []
        for idx, t_idx in enumerate(perm):
            target_tray = tray1 if idx < 4 else tray2
            col = idx % 4
            tx = target_tray.get_center()[0] - 0.9 + col * 0.60
            ty = target_tray.get_center()[1]
            anims.append(tiles[t_idx].animate.scale(0.68).move_to([tx, ty, 0]))
        self.play(*anims, run_time=0.95)

        map1 = contour_map_3d(scale=0.65, rot=0.15).move_to([-2.4, -2.05, 0])
        map2 = contour_map_3d(scale=0.65, rot=0.15).move_to([2.4, -2.05, 0])
        self.play(FadeIn(map1), FadeIn(map2), run_time=0.45)

        # On "measure their agreement", transition into the computed reciprocal agreement plot
        self.at("measure their agreement")
        self.play(FadeOut(tiles), FadeOut(tray1), FadeOut(tray2), FadeOut(lbl1), FadeOut(lbl2),
                  FadeOut(map1), FadeOut(map2), run_time=0.35)

        P = build_agreement_plot(box=(-3.7, 3.1, -1.9, 1.45))
        stag = scope_tag("schematic")
        fn = agreement_fn(s_cut=1.45, k=4.5)
        s_tr = ValueTracker(0.18)
        live = P.live_curve(fn, s_tr, color=TEAL, width=6)
        dot = P.dot(lambda: s_tr.get_value(), lambda: fn(s_tr.get_value()), color=TEAL, ring=TEXT)

        self.add(live, dot)
        self.play(Create(P), FadeIn(stag), s_tr.animate.set_value(0.65), run_time=0.75)
        self.play(s_tr.animate.set_value(1.25), run_time=2.5, rate_func=linear)

        # On "smaller sizes mean finer detail" pulse directional arrow and finish drawing curve forward (NO rewind!)
        self.at("smaller sizes mean finer detail")
        self.play(P.dir_arrow.animate.set_color(GOLD), s_tr.animate.set_value(2.45), run_time=3.2, rate_func=linear)
        self.play(P.dir_arrow.animate.set_color(TEXT), run_time=0.6, rate_func=smooth)

        # On "below a cutoff", draw dashed WHITE horizontal line labeled "cutoff"
        self.at("below a cutoff")
        cut_line = DashedLine(P.pt(0.0, CUTOFF), P.pt(2.5, CUTOFF), color=TEXT, stroke_width=3, dash_length=0.14)
        cut_lbl = T("cutoff", size=24, color=TEXT).next_to(P.pt(2.5, CUTOFF), RIGHT, buff=0.16)
        self.play(Create(cut_line), FadeIn(cut_lbl), run_time=0.6)

        # On "estimates resolution", mark crossing on the completed curve and drop tick to x-axis
        self.at("estimates resolution")
        cross_pt = P.pt(1.45, CUTOFF)
        axis_pt = P.pt(1.45, 0.0)
        drop_line = DashedLine(cross_pt, axis_pt, color=GOLD, stroke_width=3.5, dash_length=0.10)
        cross_dot = Dot(cross_pt, radius=0.12, color=GOLD, stroke_color=TEXT, stroke_width=3)
        res_lbl = T("estimated resolution", size=24, color=GOLD, weight=BOLD).next_to(cross_pt, UR, buff=0.22).shift(RIGHT * 0.12)
        self.play(FadeIn(cross_dot), Create(drop_line), FadeIn(res_lbl), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ SCENE 07: COLLEGE PREDICT
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        P = build_agreement_plot(box=(-4.1, 2.5, -1.9, 1.45))
        fn_a = agreement_fn(s_cut=2.0, k=4.8)  # 0.5 nm
        fn_b = agreement_fn(s_cut=1.0, k=4.8)  # 1.0 nm

        cutoff_line = DashedLine(P.pt(0.0, CUTOFF), P.pt(2.5, CUTOFF),
                                 color=TEXT, stroke_width=3, dash_length=0.14)
        cutoff_lbl = T("cutoff", size=24, color=TEXT).next_to(P.pt(2.5, CUTOFF), RIGHT, buff=0.14)
        stag = scope_tag("schematic")

        sa = ValueTracker(0.0)
        sb = ValueTracker(0.0)
        live_a = P.live_curve(fn_a, sa, color=TEAL, width=6)
        live_b = P.live_curve(fn_b, sb, color=PURPLE, width=6)

        self.add(P, cutoff_line, cutoff_lbl, stag, live_a, live_b)

        self.at("suppose map a")
        lbl_a = T("Map A", size=28, color=TEAL, weight=BOLD).move_to(P.pt(2.12, 0.78))
        self.play(sa.animate.set_value(2.45), FadeIn(lbl_a), run_time=1.8, rate_func=linear)
        dot_a = Dot(P.pt(2.0, CUTOFF), radius=0.12, color=TEAL, stroke_color=TEXT, stroke_width=3)
        tag_a = M("0.5 nm", size=24, color=TEAL).move_to(dot_a.get_center() + np.array([0.74, 0.48, 0]))
        self.play(FadeIn(dot_a), FadeIn(tag_a), run_time=0.35)

        self.at("map b")
        lbl_b = T("Map B", size=28, color=PURPLE, weight=BOLD).move_to(P.pt(0.32, 0.44))
        self.play(sb.animate.set_value(2.45), FadeIn(lbl_b), run_time=1.4, rate_func=linear)
        dot_b = Dot(P.pt(1.0, CUTOFF), radius=0.12, color=PURPLE, stroke_color=TEXT, stroke_width=3)
        tag_b = M("1 nm", size=24, color=PURPLE).move_to(dot_b.get_center() + np.array([0.50, 0.36, 0]))
        self.play(FadeIn(dot_b), FadeIn(tag_b), run_time=0.35)

        self.at("which map shows finer detail")
        q = question_card("Which map shows finer detail?", color=GOLD, size=32, y=2.95, max_w=7.8)
        self.play(FadeIn(q.question, shift=DOWN * 0.1), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ SCENE 08: PREDICT PAUSE
class S08Pause(PredictPause):
    QUESTION = "Which map shows finer detail?"
    OPTIONS = ()
    CARD = {"y": 2.95, "size": 32, "color": GOLD, "max_w": 7.8}
    RING_AT = (5.9, -2.7, 0)
    SECONDS = 4.5

    def backdrop(self):
        return build_predict_backdrop()


# ------------------------------------------------------------------ SCENE 09: COLLEGE ANSWER
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        backdrop = build_predict_backdrop()
        self.add(backdrop)

        # Pulse Map A's dot
        self.at("map a")
        dot_a = backdrop[5]
        tag_a = backdrop[9]
        ring = Circle(radius=0.22, color=GOLD, stroke_width=4).move_to(dot_a.get_center())
        self.play(Create(ring), run_time=0.25)
        self.play(ring.animate.scale(1.45), rate_func=there_and_back, run_time=0.65)
        self.play(FadeOut(ring), run_time=0.2)

        # On "agree at finer detail", two small schematic previews beside plot (A crisp, B blurred; both TEAL!)
        self.at("agree at finer detail")
        prev_a = protein_projection(size=1.28, angle=0.0, noise=0.0, blur=0.0, seed=1, frame_color=TEAL).move_to([5.0, 0.92, 0])
        prev_b = protein_projection(size=1.28, angle=0.0, noise=0.0, blur=0.85, seed=1, frame_color=TEAL).move_to([5.0, -1.05, 0])
        pa_lbl = T("A", size=26, color=TEAL, weight=BOLD).next_to(prev_a, UP, buff=0.10)
        pb_lbl = T("B", size=26, color=TEAL, weight=BOLD).next_to(prev_b, UP, buff=0.10)
        previews = VGroup(prev_a, prev_b, pa_lbl, pb_lbl)
        self.play(FadeIn(previews), run_time=0.55)

        # Clear previews before arithmetic
        self.at("1 divided by")
        self.play(FadeOut(previews), run_time=0.3)
        eq1 = M("1 nm ÷ 0.5 nm = 2", size=26, color=TEXT).move_to([4.95, 0.65, 0])
        self.play(FadeIn(eq1, shift=RIGHT * 0.1), run_time=0.55)

        self.at("resolves details half as large")
        eq2 = T("half the detail size", size=26, color=TEAL, weight=BOLD).next_to(eq1, DOWN, buff=0.35)
        self.play(FadeIn(eq2, shift=UP * 0.1), run_time=0.55)

        self.at("overall estimate")
        est_lbl = M("estimate", size=24, color=TEAL).move_to(dot_a.get_center() + np.array([0.82, 0.48, 0]))
        self.play(swap(tag_a, est_lbl, run_time=0.55))

        self.at("some regions may be sharper")
        self.play(FadeOut(eq1), FadeOut(eq2), run_time=0.3)
        rot_t = ValueTracker(0.0)
        local_map = always_redraw(lambda: contour_map_3d(scale=1.05, rot=rot_t.get_value(), sharp_arm=True).move_to([4.95, -0.15, 0]))
        local_lbl = T("sharper lobe", size=24, color=TEXT).move_to([4.95, -1.55, 0])
        self.play(FadeIn(local_map), FadeIn(local_lbl), run_time=0.45)
        self.play(rot_t.animate.set_value(1.2), run_time=1.0, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ SCENE 10: GRADUATE OVERFIT
class S10GradOverfit(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        # Hex hops College -> Graduate on "what could fool"
        self.at("what could fool")
        stag = scope_tag("schematic")
        bad_map = contour_map_3d(scale=1.25, rot=0.15).move_to([1.6, -0.3, 0])
        self.add(bad_map, stag)
        badge.hop_to(self, 3, run_time=0.6)

        # Noise images aligned to reference draw a fake RED bump ('overfitting')
        self.at("aligning noise")
        noise_tiles = VGroup(*[
            protein_projection(size=0.88, angle=0.0, noise=1.05, seed=70 + i, show_bump=True).move_to(
                [-3.2, 0.7 - i * 1.15, 0])
            for i in range(3)
        ])
        arrows = VGroup(*[
            Arrow(t.get_right() + RIGHT * 0.1, [0.45, -0.1 + (1 - i) * 0.25, 0],
                  buff=0.05, color=RED, stroke_width=2.5, max_tip_length_to_length_ratio=0.08)
            for i, t in enumerate(noise_tiles)
        ])
        self.play(FadeIn(noise_tiles), FadeIn(arrows), run_time=0.55)

        self.at("fake features")
        bump = Ellipse(width=0.45, height=0.35, fill_color=RED, fill_opacity=0.9,
                       stroke_color=TEXT, stroke_width=2.2).move_to([2.12, 0.12, 0])
        ovf_lbl = T("overfitting", size=28, color=RED, weight=BOLD).next_to(bad_map, DOWN, buff=0.35)
        self.play(GrowFromCenter(bump), FadeIn(ovf_lbl), run_time=0.65)

        # Independent halves check on "refining": split raw particle images FIRST, then refine separately
        self.at("refining")
        self.play(FadeOut(noise_tiles), FadeOut(arrows), FadeOut(bad_map), FadeOut(bump), FadeOut(ovf_lbl), run_time=0.35)

        raw_rng = np.random.default_rng(101)
        raw_tiles = VGroup(*[
            protein_projection(size=0.68, angle=raw_rng.uniform(-0.8, 0.8), noise=0.42, seed=120 + i).move_to(
                [-0.95 + (i % 3) * 0.82, 0.15 - (i // 3) * 0.82, 0])
            for i in range(6)
        ])
        tray1 = RoundedRectangle(corner_radius=0.14, width=2.55, height=1.02, color=TEAL, stroke_width=2.2).move_to([-2.4, 0.9, 0])
        tray2 = RoundedRectangle(corner_radius=0.14, width=2.55, height=1.02, color=TEAL, stroke_width=2.2).move_to([2.5, 0.9, 0])
        l1 = T("half 1", size=28, color=TEAL, weight=BOLD).next_to(tray1, UP, buff=0.20)
        l2 = T("half 2", size=28, color=TEAL, weight=BOLD).next_to(tray2, UP, buff=0.20)
        self.play(FadeIn(raw_tiles), FadeIn(tray1), FadeIn(tray2), FadeIn(l1), FadeIn(l2), run_time=0.45)

        perm = raw_rng.permutation(6)
        split_anims = []
        for idx, t_idx in enumerate(perm):
            target_tray = tray1 if idx < 3 else tray2
            col = idx % 3
            split_anims.append(raw_tiles[t_idx].animate.scale(0.84).move_to(
                [target_tray.get_center()[0] - 0.68 + col * 0.68, target_tray.get_center()[1], 0]))
        self.play(*split_anims, run_time=0.75)

        m1 = contour_map_3d(scale=1.12, rot=0.1, fake_bump=True).move_to([-2.4, -0.75, 0])
        m2 = contour_map_3d(scale=1.12, rot=0.1, fake_bump=False).move_to([2.5, -0.75, 0])
        self.play(FadeIn(m1), FadeIn(m2), run_time=0.6)

        self.at("real features")
        # GREEN checks placed beside the genuine TEAL tall arm on BOTH maps (NOT underneath the fake bump map!)
        chk1 = make_check(GREEN, 0.28).move_to([-3.28, -0.15, 0])
        chk2 = make_check(GREEN, 0.28).move_to([1.62, -0.15, 0])
        q_bump = T("?", size=30, color=RED, weight=BOLD).move_to([2.98, -0.32, 0])
        poor_lbl = T("poor agreement", size=26, color=RED, weight=BOLD).move_to([0.05, -2.35, 0])
        bump_link = DashedLine([-1.72, -0.36, 0], [1.45, -0.36, 0], color=RED, stroke_width=2.0, dash_length=0.10, stroke_opacity=0.65)
        self.play(Create(chk1), Create(chk2), FadeIn(q_bump), Create(bump_link), FadeIn(poor_lbl), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ SCENE 11: GRADUATE ANGLES
def _project_sphere_pts(angles_uv):
    """Orthographic front-hemisphere projection onto circle of radius R=1.7."""
    R = 1.65
    center = np.array([-1.65, -0.35, 0.0])
    dots = VGroup()
    for theta, phi in angles_uv:
        x = R * np.sin(theta) * np.cos(phi)
        y = R * np.cos(theta)
        z = np.sin(theta) * np.sin(phi)
        op = 0.92 if z >= 0 else 0.28
        dots.add(Dot(center + np.array([x, y, 0.0]), radius=0.068, color=TEXT, fill_opacity=op))
    return dots


class S11GradAngles(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(19)
        badge = level_badge(3)
        self.add(badge)

        # Viewing-angle globe (orthographic sphere)
        center = np.array([-1.65, -0.35, 0.0])
        R = 1.65
        sphere = Circle(radius=R, color=GREY, stroke_width=3, fill_color="#141822", fill_opacity=0.85).move_to(center)
        eq = Ellipse(width=R * 2, height=R * 0.62, color=GREY, stroke_width=1.8, stroke_opacity=0.55).move_to(center)
        mer = Ellipse(width=R * 0.72, height=R * 2, color=GREY, stroke_width=1.8, stroke_opacity=0.55).move_to(center)
        stag = scope_tag("schematic")

        # Uniform good coverage via Fibonacci sphere (golden-angle spiral) so globe is evenly covered
        n_pts = 36
        golden_angle = PI * (3.0 - np.sqrt(5.0))
        good_uv = []
        for i in range(n_pts):
            y_val = 1.0 - (i / float(n_pts - 1)) * 2.0
            theta = np.arccos(np.clip(y_val * 0.94, -0.98, 0.98))
            phi = golden_angle * i + rng.uniform(-0.08, 0.08)
            good_uv.append((theta, phi))
        dots = _project_sphere_pts(good_uv)
        chk = make_check(GREEN, 0.42).move_to(center + np.array([1.45, 1.35, 0]))
        cov_lbl = T("good coverage", size=26, color=GREEN, weight=BOLD).next_to(sphere, DOWN, buff=0.22)

        self.play(FadeIn(sphere), FadeIn(eq), FadeIn(mer), FadeIn(dots), Create(chk), FadeIn(cov_lbl), FadeIn(stag),
                  run_time=0.7)

        # On "proteins stuck at", show failed air-water surface cross-section + regroup dots into clusters
        self.at("proteins stuck at")
        aw_box = RoundedRectangle(corner_radius=0.14, width=3.8, height=1.25,
                                  color=PALE_BLUE, fill_color=PALE_BLUE, fill_opacity=0.18,
                                  stroke_width=2.5).move_to([3.25, 1.05, 0])
        aw_line = Line([1.35, 1.68, 0], [5.15, 1.68, 0], color=TEXT, stroke_width=2.5)
        aw_lbl = T("air-water surface", size=24, color=PALE_BLUE).next_to(aw_line, UP, buff=0.12)
        stuck = VGroup(*[
            protein_pod(scale=0.26, color=TEAL, angle=rng.uniform(-0.22, 0.22)).move_to(
                [1.95 + i * 0.65, 1.38, 0])
            for i in range(5)
        ])

        bad_uv = []
        for i in range(n_pts):
            c_theta, c_phi = (0.42, 0.65) if i < n_pts // 2 else (2.70, 0.65)
            bad_uv.append((np.clip(c_theta + rng.normal(0, 0.16), 0.1, PI - 0.1),
                           c_phi + rng.normal(0, 0.32)))
        bad_dots = _project_sphere_pts(bad_uv)

        self.play(FadeIn(aw_box), FadeIn(aw_line), FadeIn(aw_lbl), FadeIn(stuck), FadeOut(chk), FadeOut(cov_lbl),
                  *[d.animate.move_to(bd.get_center()).set_opacity(bd.get_fill_opacity())
                    for d, bd in zip(dots, bad_dots)],
                  run_time=1.35)

        self.at("preferred orientation")
        gap_lbl = T("missing views", size=26, color=RED, weight=BOLD).next_to(sphere, DOWN, buff=0.24)
        self.play(FadeIn(gap_lbl), run_time=0.45)

        # On "blurring detail", show map losing crispness along affected direction
        self.at("blurring detail")
        sharp_m = contour_map_3d(scale=1.18, rot=0.15).move_to([3.25, -1.2, 0])
        blur_m = contour_map_3d(scale=1.18, rot=0.15, softness=0.72, blur_axis="x").move_to([3.25, -1.2, 0])
        self.play(FadeIn(sharp_m), run_time=0.25)
        self.play(Transform(sharp_m, blur_m), run_time=0.95)
        self.finish()


# ------------------------------------------------------------------ SCENE 12: GRADUATE LIMITS
class S12GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        stag = scope_tag("schematic")
        map_a = contour_map_3d(scale=1.25, rot=0.08, bent=False).move_to([-2.4, -0.25, 0])
        map_b = contour_map_3d(scale=1.25, rot=0.08, bent=True).move_to([2.4, -0.25, 0])
        lbl_a = T("shape A", size=28, color=TEAL, weight=BOLD).next_to(map_a, DOWN, buff=0.35)
        lbl_b = T("shape B", size=28, color=TEAL, weight=BOLD).next_to(map_b, DOWN, buff=0.35)

        self.play(FadeIn(map_a), FadeIn(lbl_a), FadeIn(stag), run_time=0.55)
        self.at("sort several shapes")
        self.play(FadeIn(map_b), FadeIn(lbl_b), run_time=0.55)

        # NO arrow between shape A and shape B!
        self.at("dead ends")
        q = T("Working sequence?", size=32, color=TEXT, weight=BOLD).move_to([0.0, 2.05, 0])
        self.play(FadeIn(q, shift=DOWN * 0.1), run_time=0.45)

        # On "add activity tests", fresh sample + measure activity icon, bracket linking maps & assay
        self.at("add activity tests")
        assay_box = RoundedRectangle(corner_radius=0.16, width=3.35, height=1.05,
                                     color=GOLD, fill_color=GOLD, fill_opacity=0.14, stroke_width=2.5).move_to([0.0, -2.55, 0])
        assay_lbl = T("measure activity", size=26, color=GOLD, weight=BOLD).move_to(assay_box.get_center())
        sample_p = protein_pod(scale=0.32, color=TEAL).next_to(assay_box, LEFT, buff=0.25)
        bracket = Brace(VGroup(map_a, map_b), DOWN, color=TEXT, buff=0.78)
        br_lbl = T("test together", size=24, color=TEXT).move_to([2.75, -2.55, 0])
        self.play(FadeIn(sample_p), FadeIn(assay_box), FadeIn(assay_lbl), FadeIn(bracket), FadeIn(br_lbl),
                  run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ SCENE 13: GRADUATE ENABLED
class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        rot_t = ValueTracker(0.0)
        map_m = always_redraw(lambda: contour_map_3d(scale=0.92, rot=rot_t.get_value()).move_to([-4.6, -0.5, 0]))
        self.play(FadeIn(map_m), run_time=0.4)

        # 1. Membrane channels — double-layer membrane with curved TEAL pore
        self.at("membrane channels")
        top_mem = Line([-2.0, 0.25, 0], [0.6, 0.25, 0], color=PALE_BLUE, stroke_width=5)
        bot_mem = Line([-2.0, -0.35, 0], [0.6, -0.35, 0], color=PALE_BLUE, stroke_width=5)
        pore_l = RoundedRectangle(corner_radius=0.14, width=0.45, height=1.25, color=TEAL, fill_color=TEAL, fill_opacity=0.82).move_to([-1.05, -0.05, 0])
        pore_r = RoundedRectangle(corner_radius=0.14, width=0.45, height=1.25, color=TEAL, fill_color=TEAL, fill_opacity=0.82).move_to([-0.35, -0.05, 0])
        mem_grp = VGroup(top_mem, bot_mem, pore_l, pore_r)
        lbl1 = T("membrane channels", size=26, color=TEXT).move_to([-0.7, -1.6, 0])
        self.play(FadeIn(mem_grp, shift=UP * 0.12), FadeIn(lbl1), rot_t.animate.set_value(1.2), run_time=0.6)

        # 2. Spliceosome — multi-lobe ring complex holding a looped strand
        self.at("spliceosome")
        ring_lobes = VGroup(*[
            protein_pod(scale=0.22, color=TEAL, angle=a).move_to(
                [3.2 + 0.58 * np.cos(a), -0.05 + 0.58 * np.sin(a), 0])
            for a in np.linspace(0, TAU, 5, endpoint=False)
        ])
        strand = Arc(radius=0.38, start_angle=-0.4, angle=4.1, color=GOLD, stroke_width=4).move_to([3.2, -0.05, 0])
        spl_grp = VGroup(ring_lobes, strand)
        lbl2 = T("spliceosome", size=26, color=TEXT).move_to([3.2, -1.6, 0])
        self.play(FadeIn(spl_grp, shift=UP * 0.12), FadeIn(lbl2), rot_t.animate.set_value(2.4), run_time=0.6)

        # 3. Clear to separate schematic thin PALE_BLUE frozen cell slice (cryo-electron tomography)
        self.at("a related method")
        self.play(FadeOut(map_m), FadeOut(mem_grp), FadeOut(lbl1), FadeOut(spl_grp), FadeOut(lbl2), run_time=0.35)

        slice_box = RoundedRectangle(corner_radius=0.22, width=7.2, height=3.15,
                                     color=PALE_BLUE, fill_color=PALE_BLUE, fill_opacity=0.16,
                                     stroke_width=3.2).move_to([0.35, -0.45, 0])
        cell_complexes = VGroup(
            protein_pod(scale=0.42, color=TEAL, angle=0.4).move_to([-1.6, 0.1, 0]),
            protein_pod(scale=0.36, color=TEAL, angle=-1.2).move_to([0.4, -0.7, 0]),
            protein_pod(scale=0.44, color=TEAL, angle=2.0).move_to([2.1, 0.25, 0]),
            Circle(radius=0.42, color=SAND, fill_color=SAND, fill_opacity=0.35, stroke_width=2.5).move_to([-0.3, 0.55, 0]),
            Circle(radius=0.30, color=SAND, fill_color=SAND, fill_opacity=0.35, stroke_width=2.5).move_to([1.6, -1.15, 0]),
        )
        tomo_lbl = T("cryo-electron tomography", size=30, color=PALE_BLUE, weight=BOLD).next_to(slice_box, DOWN, buff=0.24)
        stag = scope_tag("schematic")
        self.play(FadeIn(slice_box), FadeIn(cell_complexes), FadeIn(tomo_lbl), FadeIn(stag), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ SCENE 14: CLOSE
class S14Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        # Full HopLadder at frame left (here=3)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.9,
            y_bottom=-2.45,
            spacing=1.35,
            text_w=5.8,
            hex_h=0.68,
            level_size=22,
            title_size=22,
        )

        # Frozen copies in ice at center-right feeding a rotating schematic 3D map
        ice = RoundedRectangle(corner_radius=0.2, width=2.7, height=2.2,
                               color=PALE_BLUE, fill_color=PALE_BLUE, fill_opacity=0.16,
                               stroke_width=2.5).move_to([1.85, 0.75, 0])
        copies = VGroup(
            protein_pod(scale=0.28, color=TEAL, angle=0.3).move_to([1.25, 1.15, 0]),
            protein_pod(scale=0.28, color=TEAL, angle=-1.1).move_to([2.42, 0.95, 0]),
            protein_pod(scale=0.28, color=TEAL, angle=1.8).move_to([1.65, 0.15, 0]),
        )
        imgs = VGroup(
            protein_projection(size=0.68, angle=0.3, noise=0.15, seed=201).move_to([1.15, -1.25, 0]),
            protein_projection(size=0.68, angle=-1.1, noise=0.15, seed=202).move_to([2.0, -1.25, 0]),
            protein_projection(size=0.68, angle=1.8, noise=0.15, seed=203).move_to([2.85, -1.25, 0]),
        )
        v_lines = VGroup(*[
            Line(p.get_bottom() + DOWN * 0.03, im.get_top() + UP * 0.03,
                 color=TEXT, stroke_width=1.6, stroke_opacity=0.55)
            for p, im in zip(copies, imgs)
        ])
        rot_t = ValueTracker(0.0)
        final_map = always_redraw(lambda: contour_map_3d(scale=1.22, rot=rot_t.get_value()).move_to([4.65, -0.15, 0]))
        map_lbl = T("3D map", size=24, color=TEAL, weight=BOLD).move_to([4.65, -1.65, 0])
        stag = scope_tag("schematic")

        # Exact single-word cues from TASK.md:
        # rung 0 on "single", rung 1 on "cryo", rung 2 on "a", rung 3 on "by"
        self.at("single")
        self.play(ReplacementTransform(badge, lad), FadeIn(ice), FadeIn(copies), FadeIn(v_lines),
                  FadeIn(imgs), FadeIn(final_map), FadeIn(map_lbl), FadeIn(stag), run_time=0.65)
        self.play(FadeIn(lad.fill(0, "Combine many views")), rot_t.animate.set_value(0.8), run_time=0.45)

        self.at("cryo")
        self.play(FadeIn(lad.fill(1, "Freeze, image, average")), rot_t.animate.set_value(1.8), run_time=0.65)

        self.at("a")
        self.play(FadeIn(lad.fill(2, "Estimate the finest reliable detail")), rot_t.animate.set_value(2.8), run_time=0.65)

        self.at("by")
        self.play(FadeIn(lad.fill(3, "Check halves, angles, and function")), rot_t.animate.set_value(4.4), run_time=1.4)
        self.finish()


# ------------------------------------------------------------------ SCENE 15: END CARD
class S15End(EndCard):
    LINE = "Single-particle cryo-EM maps a protein's shape\nby combining thousands of images of frozen copies."
