"""X-ray Crystallography, From Spots to Structure  (method-x-ray-crystallography-ladder)

COLOUR MAP (one colour per concept for the whole film):
    TEAL   (#3FB8C0)  the protein, its electron-density map, and its model
    AMBER  (#F6C84C)  X-ray waves, spot data, and the fitting-error curve
    WHITE  (#F4F5F7)  visible light (microscope and laser analogy)
    GRAY   (#9AA3B2)  equipment, neutral frames, and career icons
    ORANGE (#FF6B2B)  heavy-atom tags
    GREEN  (#83C167)  resolution-limit rings
    PURPLE (#B57BFF)  reserved validation spots and the R-free curve only
    RED    (#FC6255)  warnings and possible artifacts
    GOLD   (#D4A843)  level badge active rung and level name only

ONE PICTURE OF THE WORLD:
    A smooth, folded TEAL silhouette represents our protein throughout, carried across scenes
    from single molecule -> repeating crystal -> electron-density map -> fitted model, paired
    with its computed AMBER diffraction spots on a GRAY detector.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
    s00_g7_hook        Speckle cloud drifts inside the protein silhouette (seeded RNG); white
                       light rays travel from microscope onto sample and produce a soft blur.
    s02_g7_analogy     Traveling AMBER wave hits 1 protein (dim haze) -> multiplies to 3x3 crystal
                       (sharp spots) -> morphs to white laser + mesh (spots) -> back to crystal.
    s03_hs_diffraction Incoming wave matches atomic spacing -> concentric scattered wavelets expand;
                       two component waves shift phase 0 -> pi so computed sum goes tall -> flat.
    s04_hs_pattern     Crystal rotates on spindle while partial spot sets accumulate; bar compares
                       heavy-atom vs native spot height; '?' dial becomes a broad wedge.
    s05_hs_uses        Strength bar and dial shrink left; three static career icons pop in per clause.
    s06_col_readout    Bars + dials feed combine box -> nested density contours glow; plane spacing
                       tightens so straight outgoing ray swings to wider angle; GREEN ring & 1 Å bar.
    s07_col_predict    Computed 6 Å and 2 Å diffraction spot sets populate neutral detector plates.
    s09_col_answer     2 Å ring pulses; 6 Å vs 2 Å maps build with 6 / 2 = 3 arithmetic; zoom shows
                       two dots 1.4 Å apart inside one unresolved density blob.
    s10_grad_rfree     Model settles into map; ~10% of spots turn PURPLE and pull aside; live error
                       curves drop together, then diverge (AMBER drops, PURPLE stays high).
    s11_grad_limits    Trial drops stay empty except one crystal; flexible loop flexes then gets
                       pinned at a crystal contact; model links to cell-experiment icon.
    s12_grad_enabled   Three static objects pop in from crystal icon, one per spoken clause.
    s13_close          Corner badge expands into full HopLadder; 4 rung titles fill in order;
                       spots + dials transform through density map into the protein model.
"""

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film palette
TEAL = "#3FB8C0"     # protein, density map, model
AMBER = "#F6C84C"    # X-ray waves, spot data, fitting-error curve
WHITE = "#F4F5F7"    # visible light (microscope & laser)
GRAY = "#9AA3B2"     # equipment, neutral frames, career icons
ORANGE = "#FF6B2B"   # heavy-atom tags
GREEN = "#83C167"    # resolution-limit rings
PURPLE = "#B57BFF"   # reserved validation spots & R-free curve
RED = "#FC6255"      # warnings & possible artifacts
GOLD = "#D4A843"     # level badge active rung & name only

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Level badge
def level_badge(level_idx):
    """Mini HopLadder in the top-left safe zone (x -6.3..-3.6, y 1.7..3.5).
    Rails and rungs in TEXT, current rung in GOLD, Hex standing on it, level name in GOLD 32 pt.
    """
    x_c = -6.02
    half = 0.19
    y_bot = 1.94
    spacing = 0.35
    rung_ys = [y_bot + i * spacing for i in range(4)]
    top_y = rung_ys[-1] + 0.42
    bot_y = y_bot - 0.10

    rails = VGroup(*[
        Line([x_c + s * half, bot_y, 0], [x_c + s * half, top_y, 0],
             color=TEXT, stroke_width=3.0)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x_c - half, ry, 0], [x_c + half, ry, 0],
             color=TEXT, stroke_width=3.8)
        for ry in rung_ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line([x_c - half * 0.85, rung_ys[level_idx], 0],
                     [x_c + half * 0.85, rung_ys[level_idx], 0],
                     color=GOLD, stroke_width=4.5)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.36)
    hx.move_to([x_c, rung_ys[level_idx] + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_idx], size=32, color=GOLD, weight=BOLD)
    label.move_to([x_c + half + 0.18, 2.52, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_rung, hx, label)
    g.rails, g.rungs, g.gold_rung, g.hx, g.label = rails, rungs, gold_rung, hx, label
    g.rung_ys, g.x_c = rung_ys, x_c
    g.level_idx = level_idx
    return g


def hop_badge(scene, badge, new_idx, run_time=0.6):
    """Hex hops up one rung in a short arc, gold moves up, level name swaps, quick 1.3x pop."""
    target_y = badge.rung_ys[new_idx]
    target_hex = np.array([badge.x_c, target_y + badge.hx.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[new_idx], size=32, color=GOLD, weight=BOLD)
    new_label.move_to(badge.label.get_left(), aligned_edge=LEFT)

    scene.play(
        badge.hx.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold_rung.animate.move_to([badge.x_c, target_y, 0]),
        swap(badge.label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_label
    badge.level_idx = new_idx
    scene.play(
        badge.hx.animate.shift(DOWN * 0.03),
        rate_func=there_and_back,
        run_time=0.14,
    )


# ------------------------------------------------------------------ Shared geometry helpers
def _protein_points(scale=1.0, phase=0.0, alt=False):
    """Closed smooth folded protein silhouette (deterministic harmonic profile)."""
    angles = np.linspace(0, TAU, 36, endpoint=False)
    if not alt:
        r = 1.0 + 0.24 * np.cos(2 * angles - 0.5) + 0.16 * np.sin(3 * angles + 0.4 + phase) \
            - 0.10 * np.cos(4 * angles + 0.9)
    else:
        # Alternative conformation (for s12 compare shapes)
        r = 1.0 + 0.20 * np.sin(2 * angles + 0.6) + 0.22 * np.cos(3 * angles - 0.3) \
            + 0.08 * np.sin(5 * angles)
    pts = [np.array([scale * ri * np.cos(a) * 1.12, scale * ri * np.sin(a) * 0.88, 0.0])
           for ri, a in zip(r, angles)]
    return pts


def protein_silhouette(scale=1.0, color=TEAL, fill_opacity=0.22, stroke_width=3.5, alt=False):
    pts = _protein_points(scale=scale, alt=alt)
    mob = VMobject(stroke_color=color, stroke_width=stroke_width,
                   fill_color=color, fill_opacity=fill_opacity)
    mob.set_points_smoothly(pts + [pts[0]])
    return mob


def density_map_contours(scale=1.0, color=TEAL, coarse=False):
    """Nested contour map shaped like our protein silhouette.
    coarse=True mimics a low-resolution (6 Å) blobby map; coarse=False mimics finer (2 Å) contours.
    """
    g = VGroup()
    if coarse:
        radii = [1.06, 0.72, 0.42]
        opac = [0.12, 0.18, 0.24]
        sw = [3.0, 3.2, 3.5]
        for s, op, w in zip(radii, opac, sw):
            angles = np.linspace(0, TAU, 24, endpoint=False)
            r = s * (1.0 + 0.20 * np.cos(2 * angles - 0.5) + 0.08 * np.sin(3 * angles + 0.4))
            pts = [np.array([scale * ri * np.cos(a) * 1.12, scale * ri * np.sin(a) * 0.88, 0.0])
                   for ri, a in zip(r, angles)]
            m = VMobject(stroke_color=color, stroke_width=w, fill_color=color, fill_opacity=op)
            m.set_points_smoothly(pts + [pts[0]])
            g.add(m)
    else:
        radii = [1.04, 0.82, 0.60, 0.40, 0.22]
        opac = [0.09, 0.12, 0.16, 0.22, 0.30]
        sw = [2.4, 2.6, 2.8, 3.0, 2.8]
        for s, op, w in zip(radii, opac, sw):
            m = protein_silhouette(scale=scale * s, color=color, fill_opacity=op, stroke_width=w)
            g.add(m)
        # Inner coil-like peak lobes (still smooth schematic contours, no ball-and-stick)
        for ox, oy, rad in [(-0.28, 0.12, 0.16), (0.18, 0.20, 0.14), (0.28, -0.15, 0.15), (-0.12, -0.22, 0.13)]:
            lobe = Ellipse(width=rad * 1.5 * scale, height=rad * 0.9 * scale,
                           stroke_color=color, stroke_width=2.0, fill_color=color, fill_opacity=0.28)
            lobe.move_to([ox * scale, oy * scale, 0])
            lobe.rotate(0.4 if ox > 0 else -0.3)
            g.add(lobe)
    return g


def crystal_grid(rows=3, cols=3, scale=0.40, spacing_x=0.92, spacing_y=0.72, color=TEAL,
                 fill_opacity=0.20, stroke_width=2.4):
    g = VGroup()
    for r in range(rows):
        for c in range(cols):
            p = protein_silhouette(scale=scale, color=color, fill_opacity=fill_opacity,
                                   stroke_width=stroke_width)
            p.move_to([(c - (cols - 1) / 2) * spacing_x, (r - (rows - 1) / 2) * spacing_y, 0])
            g.add(p)
    return g


def make_spots(center, max_radius, n_rings=6, seed=7, color=AMBER, min_r_frac=0.14,
               spot_scale=1.0, keep_frac=1.0):
    """Computed 2D reciprocal-lattice diffraction spots with realistic protein-like intensity variation."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    step = max_radius / max(n_rings, 1)
    spots = []
    # Synthetic Gaussian scatterers matching a rough asymmetric shape
    centers = np.array([[0.18, 0.12], [-0.22, 0.08], [0.05, -0.20]])
    for h in range(-n_rings, n_rings + 1):
        for k in range(-n_rings, n_rings + 1):
            if h == 0 and k == 0:
                continue
            dx, dy = h * step, k * step
            dist = np.hypot(dx, dy)
            if dist > max_radius or dist < max_radius * min_r_frac:
                continue
            if rng.random() > keep_frac:
                continue
            # Deterministic structure-factor-like magnitude
            qx, qy = h * 0.95, k * 0.95
            f = sum(np.exp(-0.18 * (h ** 2 + k ** 2)) * np.cos(2.0 * (qx * cx + qy * cy))
                    for cx, cy in centers)
            amp = np.clip(0.32 + 0.68 * abs(f) / 2.2, 0.18, 1.0)
            rad = (0.032 + 0.048 * amp) * spot_scale
            op = 0.38 + 0.62 * amp
            d = Dot(c + np.array([dx, dy, 0.0]), radius=rad, color=color, fill_opacity=op)
            d.amp = float(amp)
            d.hk = (h, k)
            d.dist = float(dist)
            spots.append(d)
    return VGroup(*spots)


def make_wave(x0, x1, y0, amp=0.3, wavelength=0.9, phase=0.0, color=AMBER, width=3.5, n=120):
    xs = np.linspace(x0, x1, n)
    ys = y0 + amp * np.sin(TAU * (xs - x0) / wavelength - phase)
    pts = [np.array([x, y, 0.0]) for x, y in zip(xs, ys)]
    m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
    m.set_points_as_corners(pts)
    return m


def detector_plate(center, w=2.2, h=3.2, color=GRAY):
    frame = RoundedRectangle(corner_radius=0.12, width=w, height=h,
                             stroke_color=color, stroke_width=2.8,
                             fill_color=BG, fill_opacity=0.85).move_to(center)
    return frame


def alignment_dial(center, radius=0.95, mode="unknown", wedge_angle=0.85, color=GRAY):
    """Alignment (phase) dial:
    mode='unknown' -> '?' inside circle
    mode='wedge'   -> broad wedge of likely directions (no single locked needle)
    """
    c = np.array(center, dtype=float)
    ring = Circle(radius=radius, stroke_color=color, stroke_width=3.5,
                  fill_color=BG, fill_opacity=0.8).move_to(c)
    ticks = VGroup(*[
        Line(c + (radius - 0.12) * np.array([np.cos(a), np.sin(a), 0]),
             c + radius * np.array([np.cos(a), np.sin(a), 0]),
             color=color, stroke_width=2.5)
        for a in np.linspace(0, TAU, 8, endpoint=False)
    ])
    g = VGroup(ring, ticks)
    if mode == "unknown":
        q = T("?", size=int(radius * 46), color=TEXT, weight=BOLD).move_to(c)
        g.add(q)
    else:
        wedge = Sector(radius=radius * 0.88, start_angle=0.65 - wedge_angle / 2,
                       angle=wedge_angle, arc_center=c,
                       fill_color=color, fill_opacity=0.45,
                       stroke_color=TEXT, stroke_width=2.2)
        g.add(wedge)
    return g


def build_predict_plates():
    """Shared builder for s07_col_predict and s08_pause so both match pixel-for-pixel."""
    tag = T("same protein, same setup", size=26, color=GRAY).move_to([0.45, 2.95, 0])

    # Left: Crystal A (6 Å, central spots only)
    c_a = np.array([-2.65, 0.15, 0.0])
    plate_a = RoundedRectangle(corner_radius=0.14, width=3.8, height=3.35,
                               stroke_color=GRAY, stroke_width=3.0,
                               fill_color=BG, fill_opacity=0.9).move_to(c_a)
    ring_a = Circle(radius=0.62, stroke_color=GREEN, stroke_width=3.8).move_to(c_a)
    spots_a = make_spots(c_a, max_radius=0.56, n_rings=2, seed=11, color=AMBER,
                         min_r_frac=0.22, spot_scale=1.15)
    head_a = T("Crystal A", size=30, color=TEXT, weight=BOLD).next_to(plate_a, UP, buff=0.18)
    lab_a = T("6 Å", size=28, color=GREEN, weight=BOLD).next_to(plate_a, DOWN, buff=0.16)

    # Right: Crystal B (2 Å, farther-out spots)
    c_b = np.array([2.65, 0.15, 0.0])
    plate_b = RoundedRectangle(corner_radius=0.14, width=3.8, height=3.35,
                               stroke_color=GRAY, stroke_width=3.0,
                               fill_color=BG, fill_opacity=0.9).move_to(c_b)
    ring_b = Circle(radius=1.42, stroke_color=GREEN, stroke_width=3.8).move_to(c_b)
    spots_b = make_spots(c_b, max_radius=1.32, n_rings=5, seed=11, color=AMBER,
                         min_r_frac=0.10, spot_scale=0.92)
    head_b = T("Crystal B", size=30, color=TEXT, weight=BOLD).next_to(plate_b, UP, buff=0.18)
    lab_b = T("2 Å", size=28, color=GREEN, weight=BOLD).next_to(plate_b, DOWN, buff=0.16)

    grp = VGroup(tag, plate_a, spots_a, ring_a, head_a, lab_a,
                 plate_b, spots_b, ring_b, head_b, lab_b)
    grp.ring_b = ring_b
    grp.plate_a, grp.plate_b = plate_a, plate_b
    return grp


def build_microscope(center):
    """Simple GRAY schematic light microscope (no people)."""
    c = np.array(center, dtype=float)
    base = RoundedRectangle(corner_radius=0.06, width=2.2, height=0.28,
                            stroke_color=GRAY, stroke_width=2.8, fill_color=GRAY, fill_opacity=0.28)
    base.move_to(c + DOWN * 1.65)
    arm = VGroup(
        Line(c + np.array([0.85, -1.52, 0]), c + np.array([0.85, 0.85, 0]), color=GRAY, stroke_width=7),
        Line(c + np.array([0.85, 0.85, 0]), c + np.array([0.1, 0.85, 0]), color=GRAY, stroke_width=7),
    )
    stage = Rectangle(width=1.45, height=0.14, stroke_color=GRAY, stroke_width=2.5,
                      fill_color=GRAY, fill_opacity=0.35).move_to(c + DOWN * 0.58)
    tube = Rectangle(width=0.52, height=1.22, stroke_color=GRAY, stroke_width=2.8,
                     fill_color=GRAY, fill_opacity=0.22).move_to(c + UP * 0.52)
    obj = Rectangle(width=0.32, height=0.32, stroke_color=GRAY, stroke_width=2.5,
                    fill_color=GRAY, fill_opacity=0.35).move_to(c + DOWN * 0.18)
    eyep = Rectangle(width=0.62, height=0.22, stroke_color=GRAY, stroke_width=2.5,
                     fill_color=GRAY, fill_opacity=0.35).move_to(c + UP * 1.24)
    sample = Dot(c + DOWN * 0.46, radius=0.08, color=TEAL)
    lamp = RoundedRectangle(corner_radius=0.05, width=0.52, height=0.22,
                            stroke_color=WHITE, stroke_width=2.0, fill_color=WHITE, fill_opacity=0.35)
    lamp.move_to(c + DOWN * 1.38)
    return VGroup(base, arm, stage, tube, obj, eyep, lamp, sample), sample


# ================================================================== SCENES

class S00G7Hook(SpokenScene):
    def construct(self):
        # No level badge on hook (per TASK.md override)
        stag = scope_tag("schematic")
        self.add(stag)

        # Center-left: large TEAL protein silhouette with drifting speckle cloud inside
        prot_c = np.array([-3.0, -0.05, 0.0])
        prot = protein_silhouette(scale=1.95, color=TEAL, fill_opacity=0.18, stroke_width=4.0).move_to(prot_c)
        prot_lab = T("protein", size=30, color=TEAL, weight=BOLD).next_to(prot, UP, buff=0.24)

        rng = np.random.default_rng(7)
        speckles = VGroup()
        # Deterministic points placed inside the silhouette radius
        for _ in range(52):
            ang = rng.uniform(0, TAU)
            rr = np.sqrt(rng.uniform(0.05, 0.72)) * 1.50
            px = prot_c[0] + rr * np.cos(ang) * 1.05
            py = prot_c[1] + rr * np.sin(ang) * 0.80
            d = Dot([px, py, 0], radius=rng.uniform(0.032, 0.052), color=TEAL, fill_opacity=rng.uniform(0.45, 0.85))
            d.base_xy = np.array([px, py, 0.0])
            d.phase = rng.uniform(0, TAU)
            d.amp = rng.uniform(0.04, 0.09)
            d.spd = rng.uniform(1.6, 2.8)
            speckles.add(d)

        clock = ValueTracker(0.0)

        def drift_speckles(mob):
            t = clock.get_value()
            for d in mob:
                d.move_to(d.base_xy + np.array([
                    d.amp * np.cos(d.spd * t + d.phase),
                    d.amp * np.sin(d.spd * 0.9 * t + d.phase),
                    0.0,
                ]))

        speckles.add_updater(drift_speckles)

        # Right: GRAY light microscope + visible light beam + featureless blur eyepiece view
        scope, sample = build_microscope([2.45, 0.1, 0])
        scope_lab = T("light microscope", size=28, color=GRAY).next_to(scope, DOWN, buff=0.18)

        # WHITE visible light beam from lamp through sample up into objective
        beam_lo = Polygon(
            [2.22, -1.27, 0], [2.68, -1.27, 0],
            [2.51, -0.36, 0], [2.39, -0.36, 0],
            fill_color=WHITE, fill_opacity=0.28, stroke_width=0,
        )
        beam_hi = Polygon(
            [2.39, -0.36, 0], [2.51, -0.36, 0],
            [2.60, 0.0, 0], [2.30, 0.0, 0],
            fill_color=WHITE, fill_opacity=0.20, stroke_width=0,
        )

        # Eyepiece view circle showing a soft featureless WHITE blur
        eye_c = np.array([4.95, 0.55, 0.0])
        eye_ring = Circle(radius=0.95, stroke_color=GRAY, stroke_width=3.2,
                          fill_color=BG, fill_opacity=0.92).move_to(eye_c)
        blur = VGroup(*[
            Circle(radius=0.68 - i * 0.10, fill_color=WHITE, fill_opacity=0.08 + i * 0.04, stroke_width=0).move_to(eye_c)
            for i in range(6)
        ])
        eye_lab = T("blur only", size=28, color=WHITE).next_to(eye_ring, DOWN, buff=0.22)
        eye_link = DashedLine([2.76, 1.34, 0], [4.05, 0.90, 0], color=GRAY, stroke_width=2.2)

        # Play scene in sync with words
        self.add(prot, speckles, prot_lab)
        self.play(clock.animate.set_value(3.4), run_time=3.4, rate_func=linear)

        self.at("too small")
        self.play(
            FadeIn(scope, shift=UP * 0.15),
            FadeIn(scope_lab),
            FadeIn(beam_lo),
            FadeIn(beam_hi),
            clock.animate.set_value(self.elapsed() + 0.9),
            run_time=0.9,
        )
        self.play(
            Create(eye_link),
            FadeIn(eye_ring),
            FadeIn(blur),
            FadeIn(eye_lab),
            clock.animate.set_value(self.elapsed() + 1.0),
            run_time=1.0,
        )

        self.at("how can scientists")
        q_chip = chip("?", color=AMBER, size=44, pad=0.24, fill_opacity=0.22).move_to([0.22, 1.55, 0])
        self.play(FadeIn(q_chip, scale=0.8), run_time=0.45)
        self.play(
            q_chip.animate.scale(1.18),
            clock.animate.set_value(self.elapsed() + 0.45),
            rate_func=there_and_back,
            run_time=0.45,
        )
        rest = self.narration_s + 0.35 - self.elapsed()
        if rest > 0.05:
            self.play(clock.animate.set_value(self.elapsed() + rest), run_time=rest, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "X-ray Crystallography, From Spots to Structure"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        # Top heading for opening phrase
        hdr = T("X-ray crystallography", size=34, color=TEXT, weight=BOLD).move_to([0.9, 2.75, 0])

        # Left beam emitter (X-ray source)
        src_pos = np.array([-4.9, -0.35, 0.0])
        source_box = RoundedRectangle(corner_radius=0.1, width=0.9, height=0.65,
                                      stroke_color=GRAY, stroke_width=2.8,
                                      fill_color=GRAY, fill_opacity=0.25).move_to(src_pos)
        source_lab = T("X-rays", size=26, color=AMBER).next_to(source_box, DOWN, buff=0.18)

        # Single TEAL protein at center-left
        c_prot = np.array([-1.65, -0.35, 0.0])
        one_prot = protein_silhouette(scale=0.82, color=TEAL, fill_opacity=0.22, stroke_width=3.5).move_to(c_prot)

        # GRAY detector plate on right
        det_c = np.array([3.55, -0.35, 0.0])
        det = detector_plate(det_c, w=2.7, h=3.1, color=GRAY)
        det_lab = T("detector", size=26, color=GRAY).next_to(det, DOWN, buff=0.18)

        # Dim haze on detector for single protein
        haze = VGroup(*[
            Circle(radius=1.05 - i * 0.14, fill_color=AMBER, fill_opacity=0.035 + i * 0.012, stroke_width=0).move_to(det_c)
            for i in range(5)
        ])

        # Traveling beam from source to protein (0 = AMBER X-ray, 1 = WHITE laser)
        phase = ValueTracker(0.0)
        beam_mix = ValueTracker(0.0)
        beam_in = always_redraw(lambda: make_wave(
            -4.42,
            -2.48 + 0.30 * beam_mix.get_value(),
            -0.35,
            amp=0.18 - 0.08 * beam_mix.get_value(),
            wavelength=0.58 - 0.10 * beam_mix.get_value(),
            phase=phase.get_value(),
            color=interpolate_color(ManimColor(AMBER), ManimColor(WHITE), beam_mix.get_value()),
            width=3.2 + 0.2 * beam_mix.get_value(),
            n=60,
        ))
        # Faint scattered waves reaching detector plate (never vanish in flight)
        scat_faint = VGroup(*[
            DashedLine([-0.82, -0.35, 0], [2.20, -0.35 + dy, 0],
                       color=AMBER, stroke_width=2.0, stroke_opacity=0.40, dash_length=0.16)
            for dy in (-0.85, -0.35, 0.0, 0.35, 0.85)
        ])

        self.add(source_box, source_lab, one_prot, det, det_lab, beam_in)
        self.at("use x ray")
        self.play(FadeIn(hdr, shift=UP * 0.1), phase.animate.set_value(4.0), run_time=0.9, rate_func=linear)

        self.at("one protein scatters")
        self.play(
            FadeIn(scat_faint),
            FadeIn(haze),
            phase.animate.set_value(phase.get_value() + 8.0),
            run_time=1.8,
            rate_func=linear,
        )

        # Beat 2: multiply into repeating crystal grid -> sharp AMBER spots
        self.at("many copies")
        cryst = crystal_grid(rows=3, cols=3, scale=0.36, spacing_x=0.80, spacing_y=0.72,
                             color=TEAL, fill_opacity=0.22, stroke_width=2.4).move_to(c_prot)
        cryst_lab = T("crystal", size=28, color=TEAL, weight=BOLD).next_to(cryst, UP, buff=0.20)
        scat_strong = VGroup(*[
            Line([-0.48, -0.35 + sy, 0], [2.20, -0.35 + dy, 0],
                 color=AMBER, stroke_width=2.6, stroke_opacity=0.75)
            for sy, dy in [(-0.7, -1.0), (-0.35, -0.45), (0.0, 0.0), (0.35, 0.45), (0.7, 1.0)]
        ])
        amber_spots = make_spots(det_c, max_radius=1.18, n_rings=4, seed=7, color=AMBER, spot_scale=1.0)

        self.play(
            FadeOut(hdr),
            FadeOut(scat_faint),
            FadeOut(haze),
            ReplacementTransform(one_prot, cryst),
            FadeIn(cryst_lab),
            FadeIn(scat_strong),
            FadeIn(amber_spots),
            phase.animate.set_value(phase.get_value() + 6.0),
            run_time=1.4,
        )
        t_hold = max(0.2, self.t_of("a laser") - self.elapsed() - 0.25)
        self.play(phase.animate.set_value(phase.get_value() + t_hold * 4.0), run_time=t_hold, rate_func=linear)

        # Beat 3: Laser through a window screen makes spots
        self.at("a laser")
        laser_box = RoundedRectangle(corner_radius=0.08, width=0.95, height=0.44,
                                     stroke_color=GRAY, stroke_width=2.8,
                                     fill_color=GRAY, fill_opacity=0.35).move_to(src_pos)
        laser_lab = T("laser", size=26, color=WHITE).next_to(laser_box, DOWN, buff=0.18)
        # Mesh grid
        mesh = VGroup()
        for ox in np.linspace(-0.82, 0.82, 5):
            mesh.add(Line([c_prot[0] + ox, c_prot[1] - 0.90, 0], [c_prot[0] + ox, c_prot[1] + 0.90, 0],
                          color=GRAY, stroke_width=2.6))
        for oy in np.linspace(-0.90, 0.90, 5):
            mesh.add(Line([c_prot[0] - 0.82, c_prot[1] + oy, 0], [c_prot[0] + 0.82, c_prot[1] + oy, 0],
                          color=GRAY, stroke_width=2.6))
        mesh_lab = T("window screen", size=26, color=GRAY).next_to(mesh, UP, buff=0.20)
        white_rays = VGroup(*[
            Line([-0.82, -0.35, 0], [2.20, -0.35 + dy, 0], color=WHITE, stroke_width=2.2, stroke_opacity=0.6)
            for dy in (-0.95, -0.48, 0.0, 0.48, 0.95)
        ])
        white_spots = make_spots(det_c, max_radius=1.08, n_rings=3, seed=5, color=WHITE,
                                 min_r_frac=0.0, spot_scale=1.05)

        self.play(
            beam_mix.animate.set_value(1.0),
            ReplacementTransform(source_box, laser_box),
            swap(source_lab, laser_lab, run_time=0.6),
            ReplacementTransform(cryst, mesh),
            swap(cryst_lab, mesh_lab, run_time=0.6),
            ReplacementTransform(scat_strong, white_rays),
            ReplacementTransform(amber_spots, white_spots),
            phase.animate.set_value(phase.get_value() + 5.0),
            run_time=1.0,
        )
        t_hold2 = max(0.2, self.t_of("so do x rays") - self.elapsed() - 0.25)
        self.play(phase.animate.set_value(phase.get_value() + t_hold2 * 4.5), run_time=t_hold2, rate_func=linear)

        # Beat 4: Back to X-rays through a crystal
        self.at("so do x rays")
        source_box2 = RoundedRectangle(corner_radius=0.1, width=0.9, height=0.65,
                                       stroke_color=GRAY, stroke_width=2.8,
                                       fill_color=GRAY, fill_opacity=0.25).move_to(src_pos)
        source_lab2 = T("X-rays", size=26, color=AMBER).next_to(source_box2, DOWN, buff=0.18)
        cryst2 = crystal_grid(rows=3, cols=3, scale=0.36, spacing_x=0.80, spacing_y=0.72,
                              color=TEAL, fill_opacity=0.22, stroke_width=2.4).move_to(c_prot)
        cryst_lab2 = T("crystal", size=28, color=TEAL, weight=BOLD).next_to(cryst2, UP, buff=0.20)
        scat2 = VGroup(*[
            Line([-0.48, -0.35 + sy, 0], [2.20, -0.35 + dy, 0],
                 color=AMBER, stroke_width=2.6, stroke_opacity=0.78)
            for sy, dy in [(-0.7, -1.0), (-0.35, -0.45), (0.0, 0.0), (0.35, 0.45), (0.7, 1.0)]
        ])
        amber_spots2 = make_spots(det_c, max_radius=1.18, n_rings=4, seed=7, color=AMBER, spot_scale=1.0)
        self.play(
            beam_mix.animate.set_value(0.0),
            ReplacementTransform(laser_box, source_box2),
            swap(laser_lab, source_lab2, run_time=0.6),
            ReplacementTransform(mesh, cryst2),
            swap(mesh_lab, cryst_lab2, run_time=0.6),
            ReplacementTransform(white_rays, scat2),
            ReplacementTransform(white_spots, amber_spots2),
            phase.animate.set_value(phase.get_value() + 5.0),
            run_time=1.0,
        )

        self.at("protein's shape")
        inset = VGroup(
            Circle(radius=0.68, stroke_color=TEAL, stroke_width=2.8, fill_color=BG, fill_opacity=0.9),
            protein_silhouette(scale=0.45, color=TEAL, fill_opacity=0.28, stroke_width=3.0),
        ).move_to([3.55, 2.02, 0])
        self.play(FadeIn(inset, scale=0.8), run_time=0.4)
        self.play(inset.animate.scale(1.12), rate_func=there_and_back, run_time=0.5)
        rest = self.narration_s + 0.35 - self.elapsed()
        if rest > 0.05:
            self.play(phase.animate.set_value(phase.get_value() + rest * 4.0), run_time=rest, rate_func=linear)
        self.finish()


class S03HsDiffraction(SpokenScene):
    def construct(self):
        # Start on Grade 7 so Hex hops to High school on "y x rays"
        badge = level_badge(0)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        # Zoomed repeating grid of TEAL protein silhouettes with electron clouds inside
        centers = [
            np.array([-1.5 + c * 2.1, -0.35 + r * 1.55, 0.0])
            for r in (0, 1) for c in (0, 1)
        ]
        # Shift centered vertically
        grid = VGroup()
        clouds = VGroup()
        for cx, cy, _ in centers:
            cx_s, cy_s = cx - 0.15, cy - 0.55
            p = protein_silhouette(scale=0.62, color=TEAL, fill_opacity=0.14, stroke_width=3.0).move_to([cx_s, cy_s, 0])
            cl = Circle(radius=0.42, fill_color=TEAL, fill_opacity=0.22, stroke_width=0).move_to([cx_s, cy_s, 0])
            dt = Dot([cx_s, cy_s, 0], radius=0.06, color=TEXT)
            grid.add(p)
            clouds.add(VGroup(cl, dt))

        self.add(grid, clouds)
        self.at("y x rays")
        hop_badge(self, badge, 1, run_time=0.6)

        # Incoming AMBER X-ray wave whose wavelength ~ spacing between dots (2.1)
        phase = ValueTracker(0.0)
        in_wave = always_redraw(lambda: make_wave(
            -5.8, -2.55, -0.15, amp=0.36, wavelength=1.05,
            phase=phase.get_value(), color=AMBER, width=4.0, n=90,
        ))
        self.at("atomic spacings")
        self.add(in_wave)
        # Bracket showing spacing between neighboring repeats
        b_y = -1.78
        br = DoubleArrow([-1.65, b_y, 0], [0.45, b_y, 0], color=TEXT, stroke_width=2.5, buff=0,
                         tip_length=0.16)
        br_lab = T("atomic spacing", size=26, color=TEXT).next_to(br, DOWN, buff=0.18)
        self.play(Create(br), FadeIn(br_lab), phase.animate.set_value(8.0), run_time=1.8, rate_func=linear)

        # Electrons scatter concentric AMBER wavelets
        self.at("electrons scatter")
        w_rad = ValueTracker(0.15)

        def make_wavelets():
            g = VGroup()
            r0 = w_rad.get_value()
            for cl in clouds:
                cc = cl[1].get_center()
                for k in range(3):
                    rk = (r0 + k * 0.36) % 0.96 + 0.12
                    op = max(0.0, 0.78 * (1.0 - rk / 1.12))
                    g.add(Circle(radius=rk, stroke_color=AMBER, stroke_width=2.6,
                                 stroke_opacity=op).move_to(cc))
            return g

        wavelets = always_redraw(make_wavelets)
        self.add(wavelets)
        self.play(
            w_rad.animate.set_value(2.8),
            phase.animate.set_value(phase.get_value() + 10.0),
            run_time=2.5,
            rate_func=linear,
        )

        # Transition cleanly to wave interference comparison (crests add -> crests/troughs cancel)
        self.at("crests lining up")
        self.remove(wavelets, in_wave)
        self.play(FadeOut(grid), FadeOut(clouds), FadeOut(br), FadeOut(br_lab), run_time=0.4)

        delta_phi = ValueTracker(0.0)  # 0 = in phase (add), PI = out of phase (cancel)
        w_phase = ValueTracker(0.0)

        y1_line = always_redraw(lambda: make_wave(
            -4.15, 2.55, 1.30, amp=0.34, wavelength=1.68,
            phase=w_phase.get_value(), color=AMBER, width=3.6, n=120,
        ))
        y2_line = always_redraw(lambda: make_wave(
            -4.15, 2.55, 0.18, amp=0.34, wavelength=1.68,
            phase=w_phase.get_value() + delta_phi.get_value(), color=AMBER, width=3.6, n=120,
        ))

        def sum_wave():
            xs = np.linspace(-4.15, 2.55, 140)
            p1 = w_phase.get_value()
            p2 = p1 + delta_phi.get_value()
            ys = -1.35 + 0.34 * (np.sin(TAU * (xs + 4.15) / 1.68 - p1)
                                 + np.sin(TAU * (xs + 4.15) / 1.68 - p2))
            m = VMobject(stroke_color=AMBER, stroke_width=5.0, fill_opacity=0)
            m.set_points_as_corners([np.array([x, y, 0.0]) for x, y in zip(xs, ys)])
            return m

        ysum = always_redraw(sum_wave)
        sum_zero = DashedLine([-4.15, -1.35, 0], [2.55, -1.35, 0], color=GRAY, stroke_width=2.0, dash_length=0.14)
        l_w1 = T("wave 1", size=26, color=TEXT).move_to([-4.45, 1.30, 0], aligned_edge=RIGHT)
        l_w2 = T("wave 2", size=26, color=TEXT).move_to([-4.45, 0.18, 0], aligned_edge=RIGHT)
        l_sum = T("sum", size=28, color=AMBER, weight=BOLD).move_to([-4.45, -1.35, 0], aligned_edge=RIGHT)

        # Detector bar on right showing bright spot when waves add, dark when they cancel
        det_bar = RoundedRectangle(corner_radius=0.12, width=1.6, height=3.6,
                                   stroke_color=GRAY, stroke_width=2.8,
                                   fill_color=BG, fill_opacity=0.92).move_to([4.15, -0.05, 0])
        spot_add = always_redraw(lambda: Dot(
            [4.15, 0.65, 0],
            radius=0.34,
            color=AMBER,
            fill_opacity=float(np.clip(np.cos(delta_phi.get_value() / 2.0) ** 2, 0.05, 1.0)),
        ))
        state_add = T("add", size=32, color=AMBER, weight=BOLD).move_to([4.15, -0.35, 0])
        state_cancel = T("cancel", size=32, color=GRAY, weight=BOLD).move_to([4.15, -0.35, 0])

        self.add(sum_zero, y1_line, y2_line, ysum, l_w1, l_w2, l_sum, det_bar, spot_add, state_add)
        self.play(w_phase.animate.set_value(5.0), run_time=1.3, rate_func=linear)

        # Now shift to crest-to-trough (cancel)
        self.at("crests meeting troughs")
        self.play(
            delta_phi.animate.set_value(PI),
            w_phase.animate.set_value(w_phase.get_value() + 6.0),
            swap(state_add, state_cancel, run_time=0.9),
            run_time=1.5,
            rate_func=smooth,
        )

        self.at("diffraction")
        diff_det = detector_plate([1.85, -0.15, 0], w=3.35, h=3.35, color=GRAY)
        diff_spots = make_spots([1.85, -0.15, 0], max_radius=1.28, n_rings=4, seed=7,
                                color=AMBER, spot_scale=1.05)
        diff_lab = T("diffraction", size=38, color=TEXT, weight=BOLD).next_to(diff_det, LEFT, buff=0.65)
        self.play(
            FadeOut(VGroup(sum_zero, y1_line, y2_line, ysum, l_w1, l_w2, l_sum,
                           det_bar, spot_add, state_cancel)),
            FadeIn(diff_det),
            FadeIn(diff_lab, shift=RIGHT * 0.12),
            LaggedStart(*[FadeIn(s, scale=0.6) for s in diff_spots], lag_ratio=0.03),
            run_time=0.95,
        )
        self.finish()


class S04HsPattern(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        # Beat 1: Rotating crystal on spindle flashes partial spot sets onto detector
        sp_c = np.array([-2.3, -0.35, 0.0])
        spindle = Line([sp_c[0], -2.35, 0], [sp_c[0], 1.45, 0], color=GRAY, stroke_width=4.5)
        sp_base = RoundedRectangle(corner_radius=0.06, width=1.4, height=0.28,
                                   stroke_color=GRAY, stroke_width=2.5, fill_color=GRAY, fill_opacity=0.3).move_to([sp_c[0], -2.42, 0])
        cryst = crystal_grid(rows=3, cols=3, scale=0.34, spacing_x=0.72, spacing_y=0.66,
                             color=TEAL, fill_opacity=0.24, stroke_width=2.4).move_to(sp_c)
        cryst_lab = T("rotating crystal", size=28, color=TEAL, weight=BOLD).move_to([sp_c[0], 1.92, 0])

        det_c = np.array([2.85, -0.35, 0.0])
        det = detector_plate(det_c, w=3.2, h=3.4, color=GRAY)
        det_lab = T("detector", size=28, color=GRAY).next_to(det, DOWN, buff=0.18)

        self.add(spindle, sp_base, cryst, cryst_lab, det, det_lab)

        sets = [
            make_spots(det_c, max_radius=1.35, n_rings=4, seed=21 + k, color=AMBER, keep_frac=0.34, spot_scale=0.95)
            for k in range(3)
        ]
        accum = VGroup()
        for k, s in enumerate(sets):
            self.play(
                Rotate(cryst, angle=0.45, about_point=sp_c),
                FadeIn(s),
                run_time=1.35,
            )
            accum.add(s)
        t_b2 = max(0.1, self.t_of("spot brightness") - self.elapsed() - 0.25)
        if t_b2 > 0.1:
            self.play(Rotate(cryst, angle=0.25, about_point=sp_c), run_time=t_b2, rate_func=linear)

        # Beat 2: Close view of ONE spot + strength bar + '?' alignment dial
        self.at("spot brightness")
        self.play(FadeOut(VGroup(spindle, sp_base, cryst, cryst_lab, det, det_lab, accum)), run_time=0.4)

        big_spot = Dot([-3.2, -0.15, 0], radius=0.68, color=AMBER, fill_opacity=0.95)
        spot_lab = T("one spot", size=28, color=AMBER).next_to(big_spot, DOWN, buff=0.28)
        bar_bg = Rectangle(width=0.9, height=2.6, stroke_color=GRAY, stroke_width=2.5,
                           fill_color=BG, fill_opacity=0.7).move_to([-0.6, 0.0, 0])
        bar_h = ValueTracker(0.1)
        bar_fill = always_redraw(lambda: Rectangle(
            width=0.82, height=max(0.08, 2.52 * bar_h.get_value()),
            stroke_width=0, fill_color=AMBER, fill_opacity=0.88,
        ).align_to(bar_bg, DOWN).shift(UP * 0.04).move_to([-0.6, -1.26 + max(0.08, 2.52 * bar_h.get_value()) / 2, 0]))
        bar_lab = T("wave strength", size=28, color=AMBER, weight=BOLD).next_to(bar_bg, DOWN, buff=0.24)

        self.add(big_spot, spot_lab, bar_bg, bar_fill, bar_lab)
        self.play(bar_h.animate.set_value(0.72), run_time=1.3, rate_func=smooth)

        self.at("miss how waves")
        q_dial = alignment_dial([3.15, 0.0, 0], radius=1.18, mode="unknown", color=GRAY)
        d_lab = T("alignment?", size=28, color=GRAY, weight=BOLD).next_to(q_dial, DOWN, buff=0.24)
        self.play(FadeIn(q_dial, scale=0.9), FadeIn(d_lab), run_time=0.6)

        t_hold = max(0.1, self.t_of("heavy atoms") - self.elapsed() - 0.25)
        if t_hold > 0.1:
            self.play(bar_h.animate.set_value(0.62), rate_func=there_and_back, run_time=t_hold)

        # Beat 3: Two schematic crystals side by side (native vs heavy atoms)
        self.at("heavy atoms")
        self.play(FadeOut(VGroup(big_spot, spot_lab, bar_bg, bar_fill, bar_lab, q_dial, d_lab)), run_time=0.4)

        c1_c = np.array([-2.6, 0.95, 0.0])
        c2_c = np.array([2.6, 0.95, 0.0])
        cr1 = crystal_grid(rows=2, cols=2, scale=0.38, spacing_x=0.84, spacing_y=0.72,
                           color=TEAL, fill_opacity=0.22, stroke_width=2.5).move_to(c1_c)
        cr2 = crystal_grid(rows=2, cols=2, scale=0.38, spacing_x=0.84, spacing_y=0.72,
                           color=TEAL, fill_opacity=0.22, stroke_width=2.5).move_to(c2_c)
        heavy_dots = VGroup(*[
            Dot(c2_c + np.array([ox, oy, 0]), radius=0.11, color=ORANGE)
            for ox, oy in [(-0.26, 0.44), (0.58, -0.28), (-0.45, -0.35)]
        ])
        cr1_lab = T("without", size=28, color=TEXT).next_to(cr1, UP, buff=0.18)
        cr2_lab = T("heavy atoms", size=28, color=ORANGE, weight=BOLD).next_to(cr2, UP, buff=0.18)

        # Spot + strength bar under each
        s1 = Dot([-3.2, -1.55, 0], radius=0.28, color=AMBER, fill_opacity=0.72)
        s2 = Dot([2.0, -1.55, 0], radius=0.40, color=AMBER, fill_opacity=1.0)
        b1 = Rectangle(width=0.68, height=1.15, fill_color=AMBER, fill_opacity=0.82, stroke_width=0).move_to([-2.15, -1.80, 0])
        b2 = Rectangle(width=0.68, height=1.85, fill_color=AMBER, fill_opacity=0.92, stroke_width=0).move_to([3.05, -1.45, 0])
        b1_base = Line([-2.6, -2.38, 0], [-1.7, -2.38, 0], color=GRAY, stroke_width=2.5)
        b2_base = Line([2.6, -2.38, 0], [3.5, -2.38, 0], color=GRAY, stroke_width=2.5)

        cmp_arrow = DoubleArrow([-1.35, -1.55, 0], [1.30, -1.55, 0], color=TEXT, stroke_width=3.0, buff=0.1)
        cmp_lab = T("compare", size=28, color=TEXT).next_to(cmp_arrow, UP, buff=0.14)

        self.play(
            FadeIn(cr1), FadeIn(cr1_lab), FadeIn(cr2), FadeIn(heavy_dots), FadeIn(cr2_lab),
            FadeIn(s1), FadeIn(b1), FadeIn(b1_base),
            FadeIn(s2), FadeIn(b2), FadeIn(b2_base),
            run_time=1.0,
        )
        self.at("comparing patterns")
        self.play(Create(cmp_arrow), FadeIn(cmp_lab), run_time=0.8)

        # Final beat: hold one strength bar + estimated-alignment wedge dial
        self.at("estimate alignment")
        self.play(
            FadeOut(VGroup(cr1, cr1_lab, cr2, heavy_dots, cr2_lab, s1, s2, b1, b2, b1_base, b2_base, cmp_arrow, cmp_lab)),
            run_time=0.45,
        )
        end_bar_bg = Rectangle(width=1.0, height=2.6, stroke_color=GRAY, stroke_width=2.5,
                               fill_color=BG, fill_opacity=0.7).move_to([-2.0, -0.15, 0])
        end_bar = Rectangle(width=0.92, height=1.82, stroke_width=0, fill_color=AMBER, fill_opacity=0.9).move_to([-2.0, -0.50, 0])
        end_bar_lab = T("wave strength", size=28, color=AMBER, weight=BOLD).next_to(end_bar_bg, DOWN, buff=0.22)
        est_dial = alignment_dial([2.0, -0.15, 0], radius=1.22, mode="wedge", wedge_angle=1.0, color=GRAY)
        est_lab = T("estimated alignment", size=28, color=TEXT, weight=BOLD).next_to(est_dial, DOWN, buff=0.22)
        self.play(FadeIn(end_bar_bg), FadeIn(end_bar), FadeIn(end_bar_lab),
                  FadeIn(est_dial), FadeIn(est_lab), run_time=0.65)
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        # Carry bar + dial from end of s04, then shrink shapes to center-left (keep labels >= 22 pt)
        end_bar_bg = Rectangle(width=1.0, height=2.6, stroke_color=GRAY, stroke_width=2.5,
                               fill_color=BG, fill_opacity=0.7).move_to([-2.0, -0.15, 0])
        end_bar = Rectangle(width=0.92, height=1.82, stroke_width=0, fill_color=AMBER, fill_opacity=0.9).move_to([-2.0, -0.50, 0])
        end_bar_lab = T("wave strength", size=28, color=AMBER, weight=BOLD).next_to(end_bar_bg, DOWN, buff=0.22)
        est_dial = alignment_dial([2.0, -0.15, 0], radius=1.22, mode="wedge", wedge_angle=1.0, color=GRAY)
        est_lab = T("estimated alignment", size=28, color=TEXT, weight=BOLD).next_to(est_dial, DOWN, buff=0.22)
        carried_shapes = VGroup(end_bar_bg, end_bar, est_dial)
        self.add(carried_shapes, end_bar_lab, est_lab)

        sm_bar_lab = T("strength", size=22, color=AMBER, weight=BOLD).move_to([-5.15, -1.12, 0])
        sm_dial_lab = T("alignment", size=22, color=TEXT, weight=BOLD).move_to([-3.35, -1.12, 0])
        self.play(
            carried_shapes.animate.scale(0.52).move_to([-4.25, -0.25, 0]),
            swap(end_bar_lab, sm_bar_lab, run_time=0.8),
            swap(est_lab, sm_dial_lab, run_time=0.8),
            run_time=0.9,
        )

        # Three small GRAY objects pop in one per clause (no people, no big cards)
        # 1. Drug designer: GRAY capsule beside schematic TEAL protein pocket (no success signal)
        self.at("drug designers")
        pocket = protein_silhouette(scale=0.58, color=TEAL, fill_opacity=0.24, stroke_width=3.0).move_to([-0.55, -0.25, 0])
        capsule = RoundedRectangle(corner_radius=0.14, width=0.56, height=0.26,
                                   stroke_color=GRAY, stroke_width=2.5, fill_color=GRAY, fill_opacity=0.65)
        capsule.move_to([0.12, -0.18, 0]).rotate(0.25)
        drug_g = VGroup(pocket, capsule)
        drug_lab = T("drug\ndesigner", size=26, color=TEXT, line_spacing=0.9).move_to([-0.25, -1.55, 0])
        self.play(FadeIn(drug_g, scale=0.85), FadeIn(drug_lab), run_time=0.5)

        # 2. Materials scientist: GRAY layered wafer
        self.at("materials scientists")
        wafer = VGroup(*[
            Polygon([1.65, -0.7 + k * 0.26, 0], [2.95, -0.7 + k * 0.26, 0],
                    [3.25, -0.45 + k * 0.26, 0], [1.95, -0.45 + k * 0.26, 0],
                    stroke_color=GRAY, stroke_width=2.4,
                    fill_color=GRAY, fill_opacity=0.28 + k * 0.14)
            for k in range(3)
        ])
        mat_lab = T("materials\nscientist", size=26, color=TEXT, line_spacing=0.9).move_to([2.45, -1.55, 0])
        self.play(FadeIn(wafer, scale=0.85), FadeIn(mat_lab), run_time=0.5)

        # 3. Geologist: GRAY faceted mineral
        self.at("geologists")
        mineral = Polygon(
            [4.75, -0.82, 0], [5.38, -0.62, 0], [5.65, 0.10, 0],
            [5.10, 0.58, 0], [4.42, 0.18, 0], [4.38, -0.48, 0],
            stroke_color=GRAY, stroke_width=2.8, fill_color=GRAY, fill_opacity=0.35,
        )
        facets = VGroup(
            Line([5.10, 0.58, 0], [4.96, -0.10, 0], color=GRAY, stroke_width=2.2),
            Line([4.42, 0.18, 0], [4.96, -0.10, 0], color=GRAY, stroke_width=2.2),
            Line([5.65, 0.10, 0], [4.96, -0.10, 0], color=GRAY, stroke_width=2.2),
            Line([4.96, -0.10, 0], [4.75, -0.82, 0], color=GRAY, stroke_width=2.2),
            Line([4.96, -0.10, 0], [5.38, -0.62, 0], color=GRAY, stroke_width=2.2),
        )
        geo_g = VGroup(mineral, facets)
        geo_lab = T("geologist", size=26, color=TEXT).move_to([5.02, -1.42, 0])
        self.play(FadeIn(geo_g, scale=0.85), FadeIn(geo_lab), run_time=0.5)

        rest = self.narration_s + 0.35 - self.elapsed()
        if rest > 0.7:
            self.wait(rest - 0.55)
        self.play(FadeOut(VGroup(drug_g, drug_lab, wafer, mat_lab, geo_g, geo_lab)), run_time=0.45)
        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        # Start on High school so Hex hops to College on "combining wave strengths"
        badge = level_badge(1)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        # Beat 1: Strength bars + alignment dials -> 'combine (math)' -> electron-density map
        in_bar_bg = Rectangle(width=0.6, height=1.35, stroke_color=GRAY, stroke_width=2.2,
                              fill_color=BG, fill_opacity=0.8).move_to([-4.6, 0.42, 0])
        in_bar = Rectangle(width=0.52, height=0.95, fill_color=AMBER, fill_opacity=0.9, stroke_width=0).move_to([-4.6, 0.24, 0])
        in_bar_lab = T("strengths", size=24, color=AMBER).next_to(in_bar_bg, RIGHT, buff=0.14)
        in_dial = alignment_dial([-4.6, -1.32, 0], radius=0.56, mode="wedge", wedge_angle=1.0, color=GRAY)
        in_dial_lab = T("alignments", size=24, color=TEXT).next_to(in_dial, RIGHT, buff=0.14)

        math_box = boxed_label("combine (math)", color=GRAY, size=28, pad=0.24).move_to([-0.55, -0.45, 0])
        arr_in1 = Arrow([-3.1, 0.25, 0], [math_box.get_left()[0] - 0.12, -0.22, 0],
                        color=GRAY, stroke_width=2.8, buff=0, max_tip_length_to_length_ratio=0.18)
        arr_in2 = Arrow([-3.0, -1.18, 0], [math_box.get_left()[0] - 0.12, -0.68, 0],
                        color=GRAY, stroke_width=2.8, buff=0, max_tip_length_to_length_ratio=0.18)
        arr_out = Arrow(math_box.get_right() + RIGHT * 0.10, [1.85, -0.45, 0],
                        color=GRAY, stroke_width=3.0, buff=0, max_tip_length_to_length_ratio=0.18)

        self.add(in_bar_bg, in_bar, in_bar_lab, in_dial, in_dial_lab)
        self.at("combining wave strengths")
        hop_badge(self, badge, 2, run_time=0.6)

        self.play(FadeIn(math_box), Create(arr_in1), Create(arr_in2), run_time=0.8)

        self.at("electron density map")
        dmap = density_map_contours(scale=1.45, color=TEAL, coarse=False).move_to([3.55, -0.42, 0])
        dmap_lab = T("electron-density map", size=28, color=TEAL, weight=BOLD).next_to(dmap, DOWN, buff=0.22)
        self.play(Create(arr_out), FadeIn(dmap, scale=0.88), FadeIn(dmap_lab), run_time=1.0)

        self.at("marking the atoms")
        atom_dots = VGroup(*[
            Dot([3.55 + ox, -0.42 + oy, 0], radius=0.075, color=TEXT)
            for ox, oy in [(-0.40, 0.18), (0.26, 0.28), (0.40, -0.22), (-0.18, -0.30)]
        ])
        self.play(FadeIn(atom_dots, scale=1.4), run_time=0.6)
        self.wait(max(0.1, self.t_of("finer spacings") - self.elapsed() - 0.25))

        # Beat 2: Plane spacing tightens -> straight outgoing ray swings to wider angle!
        self.at("finer spacings")
        self.play(
            FadeOut(VGroup(in_bar_bg, in_bar, in_bar_lab, in_dial, in_dial_lab,
                           math_box, arr_in1, arr_in2, arr_out, dmap, dmap_lab, atom_dots)),
            run_time=0.4,
        )

        # Horizontal parallel planes centered at (-1.5, -0.25)
        px_c, py_c = -1.5, -0.25
        sep = ValueTracker(0.95)  # wide spacing -> small angle, tight spacing -> wide angle

        def make_planes():
            d = sep.get_value()
            g = VGroup()
            for k in (-1.5, -0.5, 0.5, 1.5):
                yy = py_c + k * d
                g.add(Line([px_c - 1.5, yy, 0], [px_c + 1.5, yy, 0], color=TEAL, stroke_width=3.2))
            return g

        planes = always_redraw(make_planes)
        det_line = Line([3.5, -2.35, 0], [3.5, 2.25, 0], color=GRAY, stroke_width=5.0)
        det_lab = T("detector", size=26, color=GRAY).next_to(det_line, DOWN, buff=0.14)

        # Incoming straight ray along horizontal centerline from left
        ray_in = Line([-5.2, py_c, 0], [px_c, py_c, 0], color=AMBER, stroke_width=4.0)
        # Straight outgoing ray (never kinked at a plane or bracket): angle inversely proportional to sep
        def out_end():
            # wide sep=0.95 -> small angle (y_det = py_c + 0.58)
            # tight sep=0.42 -> wide angle (y_det = py_c + 1.98)
            frac = np.clip((0.95 - sep.get_value()) / (0.95 - 0.42), 0.0, 1.0)
            y_hit = py_c + 0.58 + frac * 1.42
            return np.array([3.5, y_hit, 0.0])

        ray_out = always_redraw(lambda: Line([px_c, py_c, 0], out_end(), color=AMBER, stroke_width=4.0))
        ref_line = DashedLine([px_c, py_c, 0], [3.5, py_c, 0], color=GRAY, stroke_width=2.0, dash_length=0.14)
        spot_live = always_redraw(lambda: Dot(out_end(), radius=0.16, color=AMBER))
        sp_lab = T("wide spacing", size=28, color=TEAL).move_to([px_c, -2.05, 0])
        sp_lab2 = T("tight spacing", size=28, color=TEAL).move_to([px_c, -2.05, 0])
        ang_lab = T("inner spot", size=26, color=AMBER).move_to([4.65, py_c + 0.58, 0])
        ang_lab2 = T("outer spot", size=26, color=AMBER).move_to([4.65, py_c + 2.00, 0])

        self.add(planes, ref_line, det_line, det_lab, ray_in, ray_out, spot_live, sp_lab, ang_lab)
        self.wait(0.8)
        self.at("outer spots")
        self.play(
            sep.animate.set_value(0.42),
            swap(sp_lab, sp_lab2, run_time=0.9),
            swap(ang_lab, ang_lab2, run_time=0.9),
            run_time=1.8,
            rate_func=smooth,
        )
        self.wait(max(0.1, self.t_of("resolution") - self.elapsed() - 0.25))

        # Beat 3: GREEN resolution ring + separate 1 Å scale bar
        self.at("resolution")
        self.play(
            FadeOut(VGroup(planes, ref_line, det_line, det_lab, ray_in, ray_out, spot_live, sp_lab2, ang_lab2)),
            run_time=0.4,
        )
        dc = np.array([-0.4, -0.15, 0.0])
        circ_det = Circle(radius=2.05, stroke_color=GRAY, stroke_width=3.2, fill_color=BG, fill_opacity=0.9).move_to(dc)
        det_spots = make_spots(dc, max_radius=1.78, n_rings=5, seed=7, color=AMBER, spot_scale=0.95)
        res_ring = Circle(radius=1.86, stroke_color=GREEN, stroke_width=4.5).move_to(dc)
        res_lab = T("resolution", size=30, color=GREEN, weight=BOLD).next_to(res_ring, UP, buff=0.36)
        self.play(FadeIn(circ_det), FadeIn(det_spots), Create(res_ring), FadeIn(res_lab), run_time=1.0)

        self.at("angstroms")
        sb_c = np.array([3.95, -0.15, 0.0])
        bar = Line(sb_c + LEFT * 0.75, sb_c + RIGHT * 0.75, color=TEXT, stroke_width=4.5)
        ticks = VGroup(
            Line(sb_c + LEFT * 0.75 + UP * 0.16, sb_c + LEFT * 0.75 + DOWN * 0.16, color=TEXT, stroke_width=4.0),
            Line(sb_c + RIGHT * 0.75 + UP * 0.16, sb_c + RIGHT * 0.75 + DOWN * 0.16, color=TEXT, stroke_width=4.0),
        )
        bar_lab = T("1 Å", size=34, color=TEXT, weight=BOLD).next_to(bar, UP, buff=0.22)
        bar_note = T("about one atom wide", size=26, color=GRAY).next_to(bar, DOWN, buff=0.22)
        self.play(Create(bar), Create(ticks), FadeIn(bar_lab), FadeIn(bar_note), run_time=0.8)
        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        plates = build_predict_plates()
        tag, plate_a, spots_a, ring_a, head_a, lab_a, plate_b, spots_b, ring_b, head_b, lab_b = plates

        self.add(badge, stag, tag, plate_a, head_a, plate_b, head_b)

        self.at("crystal a")
        spots_a_sorted = sorted(list(spots_a), key=lambda d: d.dist)
        self.play(
            LaggedStart(*[FadeIn(d, scale=0.6) for d in spots_a_sorted], lag_ratio=0.12),
            Create(ring_a, run_time=1.8),
            FadeIn(lab_a),
            run_time=2.6,
        )

        self.at("crystal b")
        spots_b_sorted = sorted(list(spots_b), key=lambda d: d.dist)
        self.play(
            LaggedStart(*[FadeIn(d, scale=0.6) for d in spots_b_sorted], lag_ratio=0.05),
            Create(ring_b, run_time=2.4),
            FadeIn(lab_b),
            run_time=3.4,
        )

        self.at("which can give")
        q = question_card("Which can give the sharper map?", y=-2.85, color=GOLD, size=32)
        self.play(FadeIn(q.question, shift=UP * 0.12), run_time=0.55)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Which can give the sharper map?"
    CARD = {"y": -2.85, "size": 32}
    RING_AT = (6.0, -2.35, 0)
    SECONDS = 4.5

    def backdrop(self):
        return VGroup(build_predict_plates(), scope_tag("schematic"))


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        plates = build_predict_plates()
        self.add(badge, stag, plates)

        # Beat 1: Crystal B GREEN 2 Å ring pulses once
        self.at("crystal b")
        self.play(
            plates.ring_b.animate.scale(1.09).set_stroke(width=7.0),
            rate_func=there_and_back,
            run_time=0.85,
        )

        # Beat 2: Two schematic TEAL maps (6 Å coarse vs 2 Å finer) + 6 ÷ 2 = 3 arithmetic
        self.at("smaller is better")
        self.play(FadeOut(plates), run_time=0.4)

        m_a = density_map_contours(scale=1.35, color=TEAL, coarse=True).move_to([-3.45, 0.25, 0])
        m_a_lab = T("6 Å", size=32, color=GREEN, weight=BOLD).next_to(m_a, DOWN, buff=0.28)
        m_b = density_map_contours(scale=1.35, color=TEAL, coarse=False).move_to([0.65, 0.25, 0])
        m_b_lab = T("2 Å", size=32, color=GREEN, weight=BOLD).next_to(m_b, DOWN, buff=0.28)
        self.play(FadeIn(m_a), FadeIn(m_a_lab), FadeIn(m_b), FadeIn(m_b_lab), run_time=0.9)

        self.at("six divided by two")
        eq = M("6 ÷ 2 = 3", size=36, color=TEXT).move_to([4.25, 0.55, 0])
        self.play(FadeIn(eq, shift=UP * 0.1), run_time=0.6)

        self.at("finer detail")
        eq2 = T("3× finer detail", size=30, color=GREEN, weight=BOLD).next_to(eq, DOWN, buff=0.28)
        self.play(FadeIn(eq2, shift=UP * 0.1), run_time=0.55)

        # Beat 3: Clear left map & arithmetic, zoom into right 2 Å map showing two dots 1.4 Å apart
        self.at("coiled parts")
        self.play(FadeOut(VGroup(m_a, m_a_lab, eq, eq2)), run_time=0.4)
        self.play(m_b.animate.scale(1.45).move_to([0.0, 0.15, 0]),
                  m_b_lab.animate.move_to([0.0, -2.35, 0]),
                  run_time=0.8)

        self.at("1")
        # Overlapping unresolved density blob containing two TEAL dots 1.4 Å apart (no stick bonds)
        blob = Ellipse(width=3.6, height=1.72, stroke_color=TEAL, stroke_width=3.8,
                       fill_color=TEAL, fill_opacity=0.26).move_to([0.0, 0.15, 0])
        d1 = Dot([-0.82, 0.15, 0], radius=0.20, color=TEAL, stroke_color=TEXT, stroke_width=2.0)
        d2 = Dot([0.82, 0.15, 0], radius=0.20, color=TEAL, stroke_color=TEXT, stroke_width=2.0)
        brk = DoubleArrow([-0.82, 1.24, 0], [0.82, 1.24, 0], color=TEXT, stroke_width=3.0, buff=0.05, tip_length=0.16)
        brk_lab = T("1.4 Å", size=32, color=TEXT, weight=BOLD).next_to(brk, UP, buff=0.18)
        map_lab = T("2 Å map", size=30, color=TEAL, weight=BOLD).next_to(blob, DOWN, buff=0.30)
        self.play(
            ReplacementTransform(m_b, blob),
            FadeOut(m_b_lab),
            FadeIn(d1), FadeIn(d2),
            Create(brk), FadeIn(brk_lab), FadeIn(map_lab),
            run_time=0.9,
        )
        self.finish()


class S10GradRfree(SpokenScene):
    def construct(self):
        # Start on College so Hex hops to Graduate on "a model built"
        badge = level_badge(2)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        # Beat 1: Model settles into map -> predicted spots compared to measured spots
        dmap = density_map_contours(scale=1.22, color=TEAL, coarse=False).move_to([-3.5, -0.35, 0])
        model = protein_silhouette(scale=1.18, color=TEXT, fill_opacity=0.0, stroke_width=3.8).move_to([-3.5, 0.95, 0])
        fit_arrow = Arrow([-1.95, -0.35, 0], [-0.45, -0.35, 0], color=GRAY, stroke_width=3.2, buff=0)
        pred_box = RoundedRectangle(corner_radius=0.12, width=1.9, height=2.2,
                                    stroke_color=GRAY, stroke_width=2.6, fill_color=BG, fill_opacity=0.85).move_to([0.75, -0.35, 0])
        pred_spots = make_spots([0.75, -0.35, 0], max_radius=0.78, n_rings=3, seed=7, color=AMBER, spot_scale=0.85)
        pred_lab = T("predicted", size=26, color=AMBER).next_to(pred_box, UP, buff=0.16)

        meas_box = RoundedRectangle(corner_radius=0.12, width=1.9, height=2.2,
                                    stroke_color=GRAY, stroke_width=2.6, fill_color=BG, fill_opacity=0.85).move_to([4.15, -0.35, 0])
        meas_spots = make_spots([4.15, -0.35, 0], max_radius=0.78, n_rings=3, seed=7, color=AMBER, spot_scale=0.85)
        meas_lab = T("measured", size=26, color=AMBER).next_to(meas_box, UP, buff=0.16)
        cmp_mark = T("compare", size=24, color=TEXT).move_to([2.45, -0.35, 0])

        self.add(dmap, model, pred_box, pred_spots, pred_lab, meas_box, meas_spots, meas_lab)
        self.at("a model built")
        hop_badge(self, badge, 3, run_time=0.6)

        self.play(model.animate.move_to([-3.5, -0.35, 0]), Create(fit_arrow), FadeIn(cmp_mark), run_time=1.4)
        self.play(
            *[s.animate.scale(1.18) for s in pred_spots[:8]],
            rate_func=there_and_back,
            run_time=1.1,
        )
        t_hold_10 = max(0.1, self.t_of("about 10") - self.elapsed() - 0.25)
        if t_hold_10 > 0.15:
            self.play(model.animate.scale(1.04), rate_func=there_and_back, run_time=t_hold_10)

        # Beat 2: ~10% of measured spots turn PURPLE and move aside (reserved spots)
        self.at("about 10")
        n_res = max(3, int(round(0.11 * len(meas_spots))))
        rng = np.random.default_rng(7)
        pick_idx = list(rng.choice(len(meas_spots), size=n_res, replace=False))
        res_spots = VGroup(*[meas_spots[i] for i in pick_idx])

        res_box = RoundedRectangle(corner_radius=0.12, width=2.25, height=1.05,
                                   stroke_color=PURPLE, stroke_width=2.8,
                                   fill_color=BG, fill_opacity=0.85).move_to([4.15, -2.42, 0])
        res_box.set_z_index(1)
        res_lab = T("reserved spots", size=24, color=PURPLE, weight=BOLD).next_to(res_box, LEFT, buff=0.24)
        pct_lab = T("about 10%", size=24, color=PURPLE, weight=BOLD).next_to(res_box, UP, buff=0.12)

        for s in res_spots:
            s.set_z_index(10)
        self.bring_to_front(res_spots)
        targets = [np.array([4.15 + (j - (n_res - 1) / 2) * 0.48, -2.42, 0.0]) for j in range(n_res)]
        self.play(
            FadeIn(res_box), FadeIn(res_lab), FadeIn(pct_lab),
            *[
                s.animate.set_color(PURPLE).set_fill(PURPLE, opacity=1.0).scale_to_fit_width(0.22).move_to(t)
                for s, t in zip(res_spots, targets)
            ],
            run_time=1.1,
        )
        self.wait(max(0.1, self.t_of("r free") - self.elapsed() - 0.25))

        # Beat 3: Schematic error plot (no numbers on axes)
        self.at("r free")
        self.play(
            FadeOut(VGroup(dmap, model, fit_arrow, pred_box, pred_spots, pred_lab,
                           meas_box, meas_spots, meas_lab, cmp_mark,
                           res_box, res_lab, pct_lab)),
            run_time=0.45,
        )

        P = Plot(box=(-4.1, 4.6, -2.15, 1.50), xr=(0, 10), yr=(0, 1),
                 xticks=(), yticks=(), xlabel="fitting steps", ylabel="error",
                 color=GRAY, label_size=28, stroke=3.2)
        self.play(Create(P), run_time=0.6)

        t1 = ValueTracker(0.05)
        fit_fn = lambda x: 0.14 + 0.78 * np.exp(-0.42 * x)
        rfree_good_fn = lambda x: 0.21 + 0.72 * np.exp(-0.38 * x)
        rfree_bad_fn = lambda x: 0.68 + 0.22 * np.exp(-0.55 * x) + 0.04 * np.sin(0.9 * x)

        c_fit = P.live_curve(fit_fn, t1, color=AMBER, width=5.5)
        c_rf_good = P.live_curve(rfree_good_fn, t1, color=PURPLE, width=5.5)
        leg_fit = T("fitting error", size=28, color=AMBER, weight=BOLD).move_to([3.3, 1.65, 0])
        leg_rf = T("R-free", size=28, color=PURPLE, weight=BOLD).move_to([3.3, 1.12, 0])

        self.add(c_fit, c_rf_good, leg_fit, leg_rf)
        self.play(t1.animate.set_value(10.0), run_time=1.8, rate_func=linear)

        # Second example: AMBER keeps falling while PURPLE stays high -> RED "may be fitting noise"
        self.at("if it stays high")
        self.remove(c_rf_good)
        t2 = ValueTracker(0.05)
        c_rf_bad = P.live_curve(rfree_bad_fn, t2, color=PURPLE, width=5.5)
        self.add(c_rf_bad)
        noise_lab = T("may be fitting noise", size=30, color=RED, weight=BOLD).move_to([2.4, 2.35, 0])
        self.play(t2.animate.set_value(10.0), run_time=1.6, rate_func=linear)
        self.play(FadeIn(noise_lab, shift=UP * 0.1), run_time=0.45)
        self.finish()


class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        # Beat 1: Row of GRAY trial drops; 3 empty, 1 grows a small TEAL crystal throwing AMBER spots
        drops_x = [-4.2, -1.6, 1.0, 3.6]
        drops = VGroup(*[
            Ellipse(width=1.45, height=0.88, stroke_color=GRAY, stroke_width=2.8,
                    fill_color=GRAY, fill_opacity=0.14).move_to([x, 0.0, 0])
            for x in drops_x
        ])
        mini_cryst = crystal_grid(rows=2, cols=2, scale=0.22, spacing_x=0.38, spacing_y=0.32,
                                  color=TEAL, fill_opacity=0.35, stroke_width=2.2).move_to([drops_x[2], 0.02, 0])
        mini_spots = make_spots([drops_x[2], 1.38, 0], max_radius=0.52, n_rings=2, seed=7, color=AMBER, spot_scale=0.68)
        self.play(FadeIn(drops), FadeIn(mini_cryst, scale=0.7), FadeIn(mini_spots), run_time=1.1)

        # Flexible protein with gently flexing loop beside empty drop
        self.at("flexible proteins")
        flex_c = np.array([drops_x[3], -0.95, 0.0])
        flex_body = protein_silhouette(scale=0.44, color=TEAL, fill_opacity=0.25, stroke_width=3.0).move_to(flex_c)
        loop_t = ValueTracker(0.0)

        def make_loop():
            a = 0.25 * np.sin(loop_t.get_value())
            p0 = flex_c + np.array([0.38, 0.12, 0])
            p1 = flex_c + np.array([0.82, 0.42 + a, 0])
            p2 = flex_c + np.array([0.62, -0.22 + a * 0.6, 0])
            m = VMobject(stroke_color=TEAL, stroke_width=4.0, fill_opacity=0)
            m.set_points_smoothly([p0, p1, p2])
            return m

        flex_loop = always_redraw(make_loop)
        hard_tag = T("hard to crystallize", size=28, color=RED, weight=BOLD).move_to([drops_x[3] - 0.15, -2.05, 0])
        self.add(flex_body, flex_loop, hard_tag)
        self.play(loop_t.animate.set_value(TAU * 1.5), run_time=2.5, rate_func=linear)

        # Beat 2: Zoom into one crystal contact holding a flexible loop in one position
        self.at("packed in a crystal")
        self.remove(flex_loop)
        self.play(FadeOut(VGroup(drops, mini_cryst, mini_spots, flex_body, hard_tag)), run_time=0.4)

        left_c = np.array([-1.75, -0.15, 0.0])
        right_c_final = np.array([1.75, -0.15, 0.0])
        left_p = protein_silhouette(scale=1.22, color=TEAL, fill_opacity=0.22, stroke_width=3.6).move_to(left_c)
        right_p = protein_silhouette(scale=1.22, color=TEAL, fill_opacity=0.22, stroke_width=3.6).move_to(right_c_final)

        # Compute exact anchor points on left_p's right flank and right_p's left flank
        r_pts = np.array([right_p.point_from_proportion(u) for u in np.linspace(0, 1, 200)])
        contact_mask = np.abs(r_pts[:, 1] - (-0.15)) < 0.25
        contact_pt = r_pts[contact_mask][np.argmin(r_pts[contact_mask, 0])]

        l_pts = np.array([left_p.point_from_proportion(u) for u in np.linspace(0, 1, 200)])
        l_top_mask = (l_pts[:, 1] > 0.08) & (l_pts[:, 1] < 0.42) & (l_pts[:, 0] > -1.2)
        l_bot_mask = (l_pts[:, 1] < -0.32) & (l_pts[:, 1] > -0.70) & (l_pts[:, 0] > -1.2)
        l_top = l_pts[l_top_mask][np.argmax(l_pts[l_top_mask, 0])]
        l_bot = l_pts[l_bot_mask][np.argmax(l_pts[l_bot_mask, 0])]

        # Start right_p slightly farther away while the loop flexes, then slide into crystal contact
        pack_t = ValueTracker(0.0)   # 0 = separated & flexing, 1 = packed & pinned
        flex_t = ValueTracker(0.0)

        right_start_x = right_c_final[0] + 0.42
        right_p.move_to([right_start_x, -0.15, 0.0])

        def make_packed_loop():
            p = pack_t.get_value()
            sway = (1.0 - p) * 0.28 * np.sin(flex_t.get_value())
            # Tip smoothly reaches the exact boundary contact point on right_p as p -> 1
            tip_x = (1.0 - p) * (contact_pt[0] - 0.30 + 0.08 * np.cos(flex_t.get_value())) + p * contact_pt[0]
            tip_y = (1.0 - p) * (contact_pt[1] + sway) + p * contact_pt[1]
            c_top = np.array([l_top[0] + 0.42 * (tip_x - l_top[0]), l_top[1] + 0.16 * (1.0 - p), 0.0])
            c_bot = np.array([l_bot[0] + 0.42 * (tip_x - l_bot[0]), l_bot[1] - 0.14 * (1.0 - p), 0.0])
            m = VMobject(stroke_color=TEAL, stroke_width=4.5, fill_opacity=0)
            m.set_points_smoothly([l_top, c_top, np.array([tip_x, tip_y, 0.0]), c_bot, l_bot])
            return m

        pinned_loop = always_redraw(make_packed_loop)
        contact_dot = Dot(contact_pt, radius=0.14, color=RED, fill_opacity=0.95)
        contact_ring = Circle(radius=0.28, stroke_color=RED, stroke_width=3.2).move_to(contact_pt)
        contact_dot.set_z_index(10)
        contact_ring.set_z_index(10)
        q_lab = T("same shape in a cell?", size=30, color=RED, weight=BOLD).move_to([0.0, -2.05, 0])

        self.add(pinned_loop)
        self.play(FadeIn(left_p), FadeIn(right_p), FadeIn(q_lab), run_time=0.65)
        # First let the loop flex freely in the gap
        self.play(flex_t.animate.set_value(TAU * 1.1), run_time=1.8, rate_func=linear)
        # Slide neighboring protein in to pin the loop at the exact boundary contact
        self.play(
            right_p.animate.move_to(right_c_final),
            pack_t.animate.set_value(1.0),
            flex_t.animate.set_value(TAU * 1.6),
            run_time=1.3,
            rate_func=smooth,
        )
        self.play(FadeIn(contact_dot), Create(contact_ring), run_time=0.45)
        t_rem = max(0.2, self.t_of("test its predictions") - self.elapsed() - 0.25)
        n_pulses = max(1, int(round(t_rem / 1.1)))
        for _ in range(n_pulses):
            self.play(contact_ring.animate.scale(1.22), rate_func=there_and_back, run_time=min(1.0, t_rem / n_pulses))
        self.remove(pinned_loop)

        # Beat 3: Model linked by GRAY arrow 'test prediction' to GRAY cell-experiment icon 'test function'
        self.at("test its predictions")
        self.play(FadeOut(VGroup(left_p, right_p, pinned_loop, contact_dot, contact_ring, q_lab)), run_time=0.4)

        m_left = protein_silhouette(scale=1.08, color=TEAL, fill_opacity=0.26, stroke_width=3.6).move_to([-3.2, -0.25, 0])
        m_lab = T("model", size=28, color=TEAL, weight=BOLD).next_to(m_left, DOWN, buff=0.24)
        arr = Arrow([-1.65, -0.25, 0], [1.45, -0.25, 0], color=GRAY, stroke_width=4.0, buff=0)
        arr_lab = T("test prediction", size=28, color=TEXT).next_to(arr, UP, buff=0.18)

        cell = Ellipse(width=2.55, height=1.85, stroke_color=GRAY, stroke_width=3.5,
                       fill_color=GRAY, fill_opacity=0.16).move_to([3.25, -0.25, 0])
        nuc = Circle(radius=0.45, stroke_color=GRAY, stroke_width=2.5,
                     fill_color=GRAY, fill_opacity=0.26).move_to([3.25, -0.25, 0])
        cell_lab = T("test function", size=28, color=TEXT, weight=BOLD).next_to(cell, DOWN, buff=0.24)

        self.play(FadeIn(m_left), FadeIn(m_lab), Create(arr), FadeIn(arr_lab),
                  FadeIn(cell), FadeIn(nuc), FadeIn(cell_lab), run_time=0.9)
        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        # Small TEAL crystal icon at left
        cryst = crystal_grid(rows=2, cols=2, scale=0.30, spacing_x=0.58, spacing_y=0.52,
                             color=TEAL, fill_opacity=0.28, stroke_width=2.4).move_to([-4.6, -0.25, 0])
        self.add(cryst)

        # Three small static objects pop in, one per spoken clause
        self.at("structural biology")
        sb_obj = protein_silhouette(scale=0.80, color=TEAL, fill_opacity=0.24, stroke_width=3.2).move_to([-1.55, -0.25, 0])
        sb_lab = T("structural biology", size=26, color=TEXT).move_to([-1.55, -1.55, 0])
        self.play(FadeIn(sb_obj, scale=0.85), FadeIn(sb_lab), run_time=0.5)

        self.at("ion channels")
        # Static TEAL pore silhouette (two side walls with open channel between, no moving ions)
        left_wall = RoundedRectangle(corner_radius=0.14, width=0.52, height=1.55,
                                     stroke_color=TEAL, stroke_width=3.0, fill_color=TEAL, fill_opacity=0.24).move_to([1.12, -0.25, 0])
        right_wall = RoundedRectangle(corner_radius=0.14, width=0.52, height=1.55,
                                      stroke_color=TEAL, stroke_width=3.0, fill_color=TEAL, fill_opacity=0.24).move_to([1.98, -0.25, 0])
        pore_g = VGroup(left_wall, right_wall)
        pore_lab = T("ion channels", size=26, color=TEXT).move_to([1.55, -1.55, 0])
        self.play(FadeIn(pore_g, scale=0.85), FadeIn(pore_lab), run_time=0.5)

        self.at("different shapes")
        sh1 = protein_silhouette(scale=0.54, color=TEAL, fill_opacity=0.24, stroke_width=3.0, alt=False).move_to([4.05, -0.25, 0])
        sh2 = protein_silhouette(scale=0.54, color=TEAL, fill_opacity=0.24, stroke_width=3.0, alt=True).move_to([5.35, -0.25, 0])
        sh_g = VGroup(sh1, sh2)
        sh_lab = T("compare shapes", size=26, color=TEXT).move_to([4.70, -1.55, 0])
        self.play(FadeIn(sh_g, scale=0.85), FadeIn(sh_lab), run_time=0.5)

        rest = self.narration_s + 0.35 - self.elapsed()
        if rest > 0.7:
            self.wait(rest - 0.55)
        self.play(FadeOut(VGroup(sb_obj, sb_lab, pore_g, pore_lab, sh_g, sh_lab)), run_time=0.45)
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        # Full HopLadder at frame left (here=3, 4 rungs fitted cleanly at >= 22 pt)
        lad = HopLadder([
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ], here=3, x=-5.85, y_bottom=-2.45, spacing=1.28, text_w=7.1,
           hex_h=0.62, level_size=22, title_size=22)

        # Right side: spots + dials -> density map -> model
        rc = np.array([4.35, -0.25, 0.0])
        spots = make_spots(rc, max_radius=1.28, n_rings=4, seed=7, color=AMBER, spot_scale=0.90)
        dials = VGroup(
            alignment_dial(rc + np.array([-1.05, -1.28, 0]), radius=0.40, mode="wedge", color=GRAY),
            alignment_dial(rc + np.array([1.05, -1.28, 0]), radius=0.40, mode="wedge", color=GRAY),
        )
        dmap = density_map_contours(scale=1.22, color=TEAL, coarse=False).move_to(rc)
        model = protein_silhouette(scale=1.22, color=TEAL, fill_opacity=0.28, stroke_width=4.2).move_to(rc)

        self.play(ReplacementTransform(badge, lad), FadeIn(spots), run_time=0.55)

        self.at("x")
        r0 = lad.fill(0, "Repeating molecules give detectable spots")
        self.play(FadeIn(r0, shift=RIGHT * 0.1), run_time=0.45)

        self.at("crystallography")
        r1 = lad.fill(1, "Wave interference creates diffraction spots")
        self.play(FadeIn(r1, shift=RIGHT * 0.1), FadeIn(dials), run_time=0.55)

        self.at("crystal's")
        r2 = lad.fill(2, "Outer spots give finer detail")
        self.play(
            FadeIn(r2, shift=RIGHT * 0.1),
            FadeOut(dials),
            ReplacementTransform(spots, dmap),
            run_time=0.75,
        )

        self.at("to")
        r3 = lad.fill(3, "Check models and test function")
        self.play(
            FadeIn(r3, shift=RIGHT * 0.1),
            ReplacementTransform(dmap, model),
            run_time=0.85,
        )
        self.finish()


class S14End(EndCard):
    LINE = "X-ray crystallography reads a crystal's spots to build a model of a molecule's shape."
