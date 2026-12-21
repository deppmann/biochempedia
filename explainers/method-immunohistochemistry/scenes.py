"""
Immunohistochemistry, From Tags to Controls
Lesson: method-immunohistochemistry-ladder

COLOUR MAP (one colour per concept for the entire film):
- SLATE (#29303C): tissue background panel (schematic dark slate)
- TISSUE (#8D99AE): cell outlines, faint nuclei, colorless proteins, cross-links,
                    sticky patches, filler blobs, organelles
- PRIMARY_GOLD (#D4A843): primary antibody (Y-shape, notched key-tip); also
                          GOLD for HopLadder active rung & level name
- SECONDARY_BLUE (#7CB8E8): anti-rabbit secondary antibody (smaller Y-shape)
- TAG_GREEN (#38D67A): fluorescent dye tag for protein A / glowing lantern
                       (unlit state: UNLIT_GREEN #2D5E43)
- TAG_MAGENTA (#E856B8): fluorescent dye tag for protein B / organelle marker
- ENZYME_ORANGE (#F08C3A): enzyme tag
- DEPOSIT_BROWN (#9E6334): localized enzyme deposit / brown biopsy stain
- OVERLAP_WHITE (#F5F7FA): merged green + magenta fluorescence glow spot
- WARN_RED (#E55353): control warning frames ONLY (possible background,
                      possible unwanted binding, control failed)

ONE WORLD CARRIED:
A schematic thin slice of tissue (fixed-seed cluster of rounded-polygon cells
with faint nuclei on dark slate). Before fixing (s00, s02), proteins drift
gently around their home coordinates. From s03 onward ("locks proteins in place"),
every tissue protein, target site, and bound antibody stays at fixed registered
coordinates inside this same cell layout; motion comes from camera zooms,
incoming unbound reagents, rinsing washes, light beams/pulses, and insets.

WHAT CHANGES ON SCREEN IN EACH SPOKEN SCENE (and what it is computed from):
- s00_g7_hook: Tissue slice zooms into 3 cells; colorless shapes drift via
  deterministic sinusoidal paths; '?' chip pops beside one notched target.
- s02_g7_analogy: Gold antibodies enter, test non-matching shapes, dock on
  notched targets; rinse wash sweeps unbound antibodies right; illumination
  wash lights only retained green tags.
- s03_hs_prepare: Hex hops G7 -> HS. Cross-links snap and protein drift halts
  immediately; membrane gaps open with dotted path; waiting antibody stays
  outside; filler blobs cover sticky patches, then excess filler rinses away.
- s04_hs_antibodies: Tagged antibody simplifies to untagged gold primary;
  'rabbit' tail tag appears; 3 pale-blue secondaries dock along primary tail;
  rinse removes unbound secondaries; additive green glow brightens 3x vs 1 tag.
- s05_hs_tags: Microscope beam excites green dye tags (glow); tags swap to
  orange enzymes; colorless wash deposits tight brown spots; white-light view
  reveals brown stain; returns to fluorescence view.
- s06_hs_uses: Stained slice shrinks left; 3 schematic object icons pop in one
  per clause and clear before the next (biopsy slide, neuro section, embryo).
- s07_col_readout: Hex hops HS -> College. Region 2 tag count steps 3 -> 6 -> 12;
  emitted light and recorded brightness bars rise together from ValueTrackers,
  clipping flat at the camera maximum line while emission keeps rising.
- s08_col_colors: Protein A (notched, green) and B (hexagon, magenta) are each
  stained by their antibody pair; optical inset widens a point source into a
  computed radial Gaussian blur spot.
- s09_col_predict: Zooms to merged white overlap spot (radial RGB sum of green +
  magenta) with separate channel swatches, pulsing ring, and question card.
- s11_col_answer: White spot morphs into translucent 3D PSF ellipsoid (aspect
  ratio scaled to 230 nm x 800 nm); two side-by-side volumes compare apart vs
  touching targets giving identical merged white blurs.
- s12_grad_controls: Hex hops College -> Graduate. No-primary wash/rinse shows
  dark expected vs red-framed patchy green background example; knockout tissue
  (no notched targets) wash/rinse shows dark expected vs red-framed unwanted
  binding example.
- s13_grad_limits: Dark test section holds left; insets show capped cross-link
  deflecting primary and altered notch deflecting primary; known-positive shows
  expected green glow vs red-framed dark failed control.
- s14_grad_enabled: Stained slice shrinks left; 3 fixed-stain schematic icons
  pop in one per clause (activated pathways, protein sorting, protein location).
- s15_close: Corner badge expands into full HopLadder at left; four rungs fill
  on cue; right stained slice eases in, swaps briefly to no-primary and
  knockout controls, and returns.
"""

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ COLOUR MAP
SLATE = "#29303C"
TISSUE = "#8D99AE"
TISSUE_DIM = "#525D70"
PRIMARY_GOLD = GOLD          # #D4A843
SECONDARY_BLUE = "#7CB8E8"
TAG_GREEN = "#38D67A"
UNLIT_GREEN = "#2D5E43"
TAG_MAGENTA = "#E856B8"
ENZYME_ORANGE = "#F08C3A"
DEPOSIT_BROWN = "#9E6334"
OVERLAP_WHITE = "#F5F7FA"
WARN_RED = "#E55353"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
BADGE_BOX_X = (-6.3, -3.6)
BADGE_BOX_Y = (1.7, 3.5)


# ------------------------------------------------------------------ LEVEL BADGE
def level_badge(level_index):
    """Mini HopLadder inside x [-6.3, -3.6], y [1.7, 3.5] with level name at size 32 bold GOLD.
    Returns VGroup with .hex, .gold, .label, .rungs, .rung_y(i), .stand(i) attached.
    """
    x_lad = -6.0
    half = 0.17
    y0 = 1.92
    sp = 0.34
    hex_h = 0.32

    rung_ys = [y0 + i * sp for i in range(4)]
    rails = VGroup(
        Line([x_lad - half, y0 - 0.12, 0], [x_lad - half, rung_ys[-1] + 0.36, 0], color=TEXT, stroke_width=2.6),
        Line([x_lad + half, y0 - 0.12, 0], [x_lad + half, rung_ys[-1] + 0.36, 0], color=TEXT, stroke_width=2.6),
    )
    rungs = VGroup(*[
        Line([x_lad - half, ry, 0], [x_lad + half, ry, 0], color=TEXT, stroke_width=3.2)
        for ry in rung_ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line(
        [x_lad - half * 0.85, rung_ys[level_index], 0],
        [x_lad + half * 0.85, rung_ys[level_index], 0],
        color=GOLD, stroke_width=4.0,
    )
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hx = hex_mascot(hex_h)
    hx.move_to([x_lad, rung_ys[level_index] + hex_h / 2 + 0.03, 0])
    hx.layout_ok = True

    # Level name to the right in GOLD, bold, size 32.
    # For "High school", cap width smoothly if needed while staying >= 22; keep size 32 by placing close.
    lbl = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    max_lbl_w = 1.98
    if lbl.width > max_lbl_w:
        lbl.scale(max_lbl_w / lbl.width)
    lbl.move_to([x_lad + half + 0.14, y0 + 1.5 * sp, 0], aligned_edge=LEFT)
    lbl.layout_ok = True

    g = VGroup(rails, rungs, gold, hx, lbl)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = lbl
    g.x_lad = x_lad
    g.rung_ys = rung_ys
    g.hex_h = hex_h
    g.level_index = level_index

    def stand(i):
        return np.array([x_lad, rung_ys[i] + hex_h / 2 + 0.03, 0])

    g.stand = stand
    g.set_z_index(40)
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung, moving the gold bar, swapping the level name,
    and doing one gentle 1.12x scale pulse on the badge. Removes old label cleanly
    from badge so the two level names never stack or overlap."""
    old_lbl = badge.label
    new_lbl = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    if new_lbl.width > 1.98:
        new_lbl.scale(1.98 / new_lbl.width)
    new_lbl.move_to(old_lbl.get_left(), aligned_edge=LEFT)
    new_lbl.layout_ok = True

    badge.remove(old_lbl)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(badge.stand(new_level)),
        badge.gold.animate.move_to([badge.x_lad, badge.rung_ys[new_level], 0]),
        FadeOut(old_lbl, run_time=run_time * 0.4),
        run_time=run_time * 0.65,
        rate_func=smooth,
    )
    scene.remove(old_lbl)
    badge.add(new_lbl)
    badge.label = new_lbl
    badge.level_index = new_level
    scene.play(FadeIn(new_lbl, run_time=run_time * 0.35))
    scene.play(badge.animate.scale(1.12), rate_func=there_and_back, run_time=0.22)


def make_scope(text="schematic"):
    t = scope_tag(text, size=22, color=TEXT)
    t.set_z_index(45)
    return t


# ------------------------------------------------------------------ REUSABLE SHAPES
def notched_target(scale=1.0, color=TISSUE, stroke_width=2.2, alt=False, fill_opacity=0.28):
    """Simple rounded protein shape with a V-notch (or altered rounded-bump notch if alt=True)."""
    if not alt:
        pts = [
            [-0.22, -0.18, 0], [0.22, -0.18, 0], [0.24, 0.08, 0],
            [0.12, 0.22, 0], [0.0, 0.04, 0], [-0.12, 0.22, 0], [-0.24, 0.08, 0],
        ]
    else:
        # Altered species notch: flat/shallow skewed ridge so primary cannot dock
        pts = [
            [-0.22, -0.18, 0], [0.22, -0.18, 0], [0.24, 0.08, 0],
            [0.10, 0.26, 0], [0.0, 0.20, 0], [-0.08, 0.25, 0], [-0.24, 0.08, 0],
        ]
    p = Polygon(*pts, color=color, stroke_width=stroke_width, fill_color=color, fill_opacity=fill_opacity)
    p.scale(scale)
    return p


def hex_target(scale=1.0, color=TISSUE, stroke_width=2.2, fill_opacity=0.28):
    """Protein B schematic shape: clean hexagon."""
    p = RegularPolygon(n=6, radius=0.22, color=color, stroke_width=stroke_width,
                       fill_color=color, fill_opacity=fill_opacity)
    p.scale(scale)
    return p


def antibody_y(color=PRIMARY_GOLD, scale=1.0, tag_color=None, tag_kind="dye",
               lit=False, notched_tip=False, stroke_width=5.0, glow_scale=1.0):
    """Y-shaped antibody schematic. Origin sits at the crotch of the Y.
    Upper tips are roughly at (-0.28, 0.34)*scale and (0.28, 0.34)*scale.
    Tail bottom is at (0, -0.42)*scale.
    """
    sw = max(2.2, stroke_width * scale)
    stem = Line([0, 0, 0], [0, -0.40, 0], color=color, stroke_width=sw)
    arm_l = Line([0, 0, 0], [-0.26, 0.30, 0], color=color, stroke_width=sw)
    arm_r = Line([0, 0, 0], [0.26, 0.30, 0], color=color, stroke_width=sw)
    for ln in (stem, arm_l, arm_r):
        ln.set_cap_style(CapStyleType.ROUND)
    parts = [stem, arm_l, arm_r]

    if notched_tip:
        tip = Polygon([-0.34, 0.38, 0], [-0.26, 0.28, 0], [-0.18, 0.38, 0],
                      color=color, stroke_width=max(1.8, 2.5 * scale), fill_color=color, fill_opacity=0.35)
        parts.append(tip)

    tag_grp = None
    if tag_color is not None:
        tail_pt = np.array([0, -0.47, 0])
        if tag_kind == "enzyme":
            tg = Square(side_length=0.16, color=tag_color, fill_color=tag_color,
                        fill_opacity=0.95, stroke_width=1.8).rotate(PI / 4).move_to(tail_pt)
            tag_grp = VGroup(tg)
        else:
            tg = Circle(radius=0.095, color=tag_color, fill_color=tag_color,
                        fill_opacity=0.95 if lit else 0.72, stroke_width=1.5).move_to(tail_pt)
            if lit:
                halo = glow_spot(tail_pt, 0.42 * glow_scale, tag_color, peak_opacity=0.65, rings=6)
                tag_grp = VGroup(halo, tg)
            else:
                tag_grp = VGroup(tg)
        parts.append(tag_grp)

    g = VGroup(*parts)
    g.scale(scale, about_point=ORIGIN)
    g.stem, g.arm_l, g.arm_r = stem, arm_l, arm_r
    g.tag_grp = tag_grp
    return g


def glow_spot(center, radius, color, peak_opacity=0.75, rings=7):
    """Gaussian-profile concentric glow spot (computed from exp(-r^2 / 2 sigma^2))."""
    g = VGroup()
    sigma = radius / 2.2
    for i in range(rings, 0, -1):
        r = radius * (i / rings)
        op = peak_opacity * np.exp(-(r ** 2) / (2 * sigma ** 2))
        c = Circle(radius=r, stroke_width=0, fill_color=color, fill_opacity=min(0.9, op))
        c.move_to(center)
        c.layout_ok = True
        g.add(c)
    return g


def make_crosslink(p1, p2, color=TISSUE):
    ln = Line(p1, p2, color=color, stroke_width=2.0)
    ln.set_stroke(opacity=0.75)
    return ln


def make_sticky_patch(pos, angle=0.0, scale=1.0):
    pts = [[-0.24, 0, 0], [-0.14, 0.12, 0], [-0.04, 0.01, 0],
           [0.06, 0.13, 0], [0.16, 0.0, 0], [0.24, 0.10, 0]]
    m = VMobject(color=TISSUE, stroke_width=2.8)
    m.set_points_as_corners(pts)
    m.scale(scale).rotate(angle).move_to(pos)
    return m


def make_filler_blob(pos, angle=0.0, scale=1.0):
    m = RoundedRectangle(width=0.44 * scale, height=0.20 * scale, corner_radius=0.09 * scale,
                         color=TISSUE, fill_color=TISSUE, fill_opacity=0.55, stroke_width=1.8)
    return m.rotate(angle).move_to(pos)


def make_rinse_wave(x_start=-4.5, x_end=5.0, y_center=-0.1, height=5.8, width=1.15):
    band = Rectangle(width=width, height=height, stroke_width=0,
                     fill_color=SECONDARY_BLUE, fill_opacity=0.14)
    streaks = VGroup(*[
        Line([-width * 0.25 + i * 0.22, -height * 0.42, 0],
             [-width * 0.25 + i * 0.22, height * 0.42, 0],
             color=SECONDARY_BLUE, stroke_width=1.6, stroke_opacity=0.28)
        for i in range(3)
    ])
    g = VGroup(band, streaks).move_to([x_start, y_center, 0])
    g.layout_ok = True
    return g


def make_microscope_beam(top_pt, bot_center, bot_w=2.4, color=TEAL, opacity=0.16):
    pts = [top_pt, bot_center + LEFT * (bot_w / 2), bot_center + RIGHT * (bot_w / 2)]
    p = Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=opacity)
    p.layout_ok = True
    return p


def add_drift(mob, amp=0.08, speed=1.1, phase=0.0, enabled=None):
    """Deterministic gentle drift around home position until enabled() returns False."""
    base = mob.get_center().copy()
    mob._drift_t = phase

    def u(m, dt):
        if enabled is not None and not enabled():
            return
        m._drift_t += dt
        t = m._drift_t
        dx = amp * np.sin(speed * t + phase)
        dy = amp * 0.72 * np.cos(speed * 0.85 * t + phase * 1.7)
        m.move_to(base + np.array([dx, dy, 0.0]))

    mob.add_updater(u)
    return mob


def build_tissue_slice(center=ORIGIN, scale=1.0, include_targets=True,
                       include_b_targets=False, show_glow=False, glow_color=TAG_GREEN,
                       knockout=False, seed=7):
    """Fixed-seed schematic tissue slice with 3 central hero cells and 4 partial neighbors.
    Returns VGroup with .panel, .cells, .nuclei, .proteins, .targets_a, .targets_b,
    .target_positions, .sticky_positions, .all_drifters.
    """
    rng = np.random.default_rng(seed)

    panel = RoundedRectangle(width=9.2, height=5.8, corner_radius=0.22,
                             stroke_color=TISSUE_DIM, stroke_width=2.4,
                             fill_color=SLATE, fill_opacity=1.0)
    panel.layout_ok = True

    cell_defs = [
        # (center_xy, rx, ry, angle)
        ((0.0, 0.15), 2.15, 1.55, 0.06),     # hero center cell (index 0)
        ((-2.55, -0.55), 1.65, 1.35, -0.10), # left hero cell (index 1)
        ((2.65, -0.45), 1.65, 1.32, 0.12),   # right hero cell (index 2)
        ((-2.25, 1.65), 1.30, 0.90, 0.08),
        ((2.25, 1.65), 1.35, 0.88, -0.05),
        ((-0.25, -2.05), 1.60, 0.72, 0.04),
        ((0.15, 2.08), 1.45, 0.65, -0.03),
    ]

    cells = VGroup()
    nuclei = VGroup()
    for (cx, cy), rx, ry, ang in cell_defs:
        angles = np.linspace(0, 2 * np.pi, 14, endpoint=False)
        pts = []
        for a in angles:
            wobble = 1.0 + rng.uniform(-0.08, 0.08)
            px = rx * wobble * np.cos(a)
            py = ry * wobble * np.sin(a)
            pts.append([px, py, 0])
        poly = Polygon(*pts, color=TISSUE, stroke_width=3.0,
                       fill_color=SLATE, fill_opacity=0.35)
        poly.round_corners(0.32).rotate(ang).move_to([cx, cy, 0])
        cells.add(poly)

        nuc = Ellipse(width=rx * 0.62, height=ry * 0.56,
                      color=TISSUE_DIM, stroke_width=2.0,
                      fill_color=TISSUE_DIM, fill_opacity=0.18)
        nuc.rotate(ang + 0.1).move_to([cx + rng.uniform(-0.18, 0.18), cy + rng.uniform(-0.12, 0.12), 0])
        nuclei.add(nuc)

    # Fixed registered coordinates for proteins inside the 3 hero cells
    proteins = VGroup()
    targets_a = VGroup()
    targets_b = VGroup()
    glows = VGroup()
    all_drifters = []

    hero_targets_a = [
        (-0.95, 0.62), (0.88, 0.55), (-0.52, -0.68), (0.98, -0.58),  # center cell
        (-2.85, -0.10), (-2.10, -1.05),                               # left cell
        (2.35, 0.10), (3.08, -0.82),                                  # right cell
    ]
    hero_targets_b = [
        (-0.20, 0.92), (0.45, -0.78),
        (-3.10, -0.92), (2.95, 0.25),
    ]

    if include_targets and not knockout:
        for tx, ty in hero_targets_a:
            nt = notched_target(scale=0.95, color=TISSUE)
            nt.move_to([tx, ty, 0])
            targets_a.add(nt)
            all_drifters.append(nt)
            if show_glow:
                gs = glow_spot([tx, ty + 0.28, 0], 0.48, glow_color, peak_opacity=0.68, rings=6)
                glows.add(gs)

    if include_b_targets:
        for bx, by in hero_targets_b:
            ht = hex_target(scale=0.90, color=TISSUE)
            ht.move_to([bx, by, 0])
            targets_b.add(ht)
            all_drifters.append(ht)

    # Colorless non-target proteins (circles, triangles, squares)
    for ci in range(3):
        (cx, cy), rx, ry, _ = cell_defs[ci]
        for _ in range(9):
            for _try in range(15):
                px = cx + rng.uniform(-rx * 0.72, rx * 0.72)
                py = cy + rng.uniform(-ry * 0.68, ry * 0.68)
                too_close = any(np.hypot(px - tx, py - ty) < 0.48 for tx, ty in hero_targets_a)
                if not too_close:
                    break
            kind = int(rng.integers(0, 3))
            if kind == 0:
                s = Circle(radius=0.10, color=TISSUE, stroke_width=1.8, fill_color=TISSUE, fill_opacity=0.28)
            elif kind == 1:
                s = Triangle(color=TISSUE, stroke_width=1.8, fill_color=TISSUE, fill_opacity=0.28).scale(0.12)
            else:
                s = Square(side_length=0.17, color=TISSUE, stroke_width=1.8, fill_color=TISSUE, fill_opacity=0.28)
            s.rotate(rng.uniform(0, PI)).move_to([px, py, 0])
            proteins.add(s)
            all_drifters.append(s)

    slice_g = VGroup(panel, cells, nuclei, proteins, targets_a, targets_b, glows)
    slice_g.scale(scale).move_to(center)
    slice_g.panel = panel
    slice_g.cells = cells
    slice_g.nuclei = nuclei
    slice_g.proteins = proteins
    slice_g.targets_a = targets_a
    slice_g.targets_b = targets_b
    slice_g.glows = glows
    slice_g.all_drifters = all_drifters
    return slice_g


def build_mini_stained_slice(center=ORIGIN, width=2.8, variant="stained", seed=11):
    """Compact fixed stained section used as anchor (s06, s14, s15) or control card."""
    rng = np.random.default_rng(seed)
    h = width * 0.72
    border_color = WARN_RED if variant in ("bad_bg", "bad_ub", "failed") else TISSUE_DIM
    border_w = 4.0 if border_color == WARN_RED else 2.2
    panel = RoundedRectangle(width=width, height=h, corner_radius=0.14,
                             stroke_color=border_color, stroke_width=border_w,
                             fill_color=SLATE, fill_opacity=1.0)
    panel.layout_ok = True
    cells = VGroup()
    for (cx, cy), rx, ry in [((-0.22, 0.08), 0.24, 0.20), ((0.20, 0.12), 0.22, 0.19),
                             ((0.0, -0.18), 0.24, 0.16)]:
        c = Ellipse(width=rx * 2 * width * 0.85, height=ry * 2 * h * 0.95,
                    color=TISSUE, stroke_width=1.8, fill_color=SLATE, fill_opacity=0.4)
        c.move_to([cx * width, cy * h, 0])
        cells.add(c)

    marks = VGroup()
    if variant == "stained":
        for _ in range(7):
            p = [rng.uniform(-0.34 * width, 0.34 * width), rng.uniform(-0.28 * h, 0.28 * h), 0]
            marks.add(glow_spot(p, width * 0.12, TAG_GREEN, peak_opacity=0.72, rings=5))
    elif variant == "bad_bg":
        for p in [(-0.25 * width, 0.15 * h, 0), (0.18 * width, -0.12 * h, 0), (0.05 * width, 0.22 * h, 0)]:
            marks.add(glow_spot(p, width * 0.24, TAG_GREEN, peak_opacity=0.40, rings=5))
    elif variant == "bad_ub":
        p = np.array([0.12 * width, -0.05 * h, 0])
        sq = Square(side_length=width * 0.10, color=TISSUE, fill_color=TISSUE, fill_opacity=0.35, stroke_width=1.8).move_to(p)
        ab = antibody_y(PRIMARY_GOLD, scale=width * 0.16).move_to(p + UP * width * 0.09)
        gl = glow_spot(p + UP * width * 0.04, width * 0.15, TAG_GREEN, peak_opacity=0.62, rings=5)
        marks.add(sq, gl, ab)
    elif variant in ("dark", "failed"):
        pass

    g = VGroup(panel, cells, marks).move_to(center)
    g.panel = panel
    return g


# ------------------------------------------------------------------ S00 HOOK
class S00G7Hook(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        slice_g = build_tissue_slice(center=ORIGIN, scale=1.08, include_targets=True)
        scope = make_scope("schematic")
        self.add(slice_g, scope)

        # Gentle colorless protein drift before fixing
        for i, m in enumerate(slice_g.all_drifters):
            add_drift(m, amp=0.075, speed=1.0 + 0.15 * (i % 4), phase=i * 0.7)

        self.at("thin slice of tissue")
        self.play(slice_g.animate.scale(1.18).move_to(UP * 0.05), run_time=3.2, rate_func=smooth)

        self.at("How can scientists spot just one")
        target = slice_g.targets_a[0]
        q_chip = chip("?", color=GOLD, size=34, pad=0.16)
        q_chip.move_to([target.get_center()[0], target.get_center()[1] + 0.92, 0])
        ring = Circle(radius=0.40, color=GOLD, stroke_width=3.2).move_to(target)
        ring.layout_ok = True
        pulse(ring, base=3.2, amp=1.4, speed=3.5)
        self.play(Create(ring), FadeIn(q_chip, scale=0.8), run_time=0.7)

        self.finish()


# ------------------------------------------------------------------ S01 TITLE
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Immunohistochemistry, From Tags to Controls"


# ------------------------------------------------------------------ S02 G7 ANALOGY
class S02G7Analogy(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        badge = level_badge(0)
        scope = make_scope("schematic")
        slice_g = build_tissue_slice(center=RIGHT * 0.65 + DOWN * 0.15, scale=0.92, include_targets=True)
        self.add(slice_g, badge, scope)

        for i, m in enumerate(slice_g.all_drifters):
            add_drift(m, amp=0.055, speed=0.95 + 0.12 * (i % 3), phase=i * 0.9)

        self.at("immunohistochemistry")
        ihc_lbl = T("immunohistochemistry (IHC)", size=30, color=TEXT, weight=BOLD)
        ihc_lbl.move_to([0.25, 3.15, 0])
        self.play(FadeIn(ihc_lbl, shift=DOWN * 0.1), run_time=0.6)

        self.at("Think of an antibody")
        hero_target = slice_g.targets_a[1]
        ab = antibody_y(PRIMARY_GOLD, scale=0.88, tag_color=UNLIT_GREEN, lit=False, notched_tip=True)
        ab.move_to(RIGHT * 5.7 + UP * 0.8)
        ab_lbl = T("antibody", size=28, color=PRIMARY_GOLD, weight=BOLD)
        ab_lbl.move_to([5.45, 2.95, 0])
        self.play(FadeIn(ab), FadeIn(ab_lbl), run_time=0.55)

        # Slide past non-matching shapes toward target
        mid_pt = hero_target.get_center() + np.array([1.2, 1.0, 0])
        self.play(ab.animate.move_to(mid_pt), run_time=1.0)

        self.at("cut to fit one protein")
        dock_pt = hero_target.get_center() + np.array([0.22, -0.34, 0])
        self.play(
            ab.animate.move_to(dock_pt).rotate(-0.18),
            FadeOut(ab_lbl),
            run_time=0.75,
        )

        # Additional gold antibodies wash across: most dock on targets, some stay loose
        docked_abs = VGroup(ab)
        loose_abs = VGroup()
        rng = np.random.default_rng(19)
        for idx, t in enumerate(slice_g.targets_a):
            if idx == 1:
                continue
            if idx == 5:
                continue  # leave one target unfilled ("some, not necessarily all")
            a = antibody_y(PRIMARY_GOLD, scale=0.78, tag_color=UNLIT_GREEN, lit=False)
            start = t.get_center() + np.array([rng.uniform(-1.5, 1.5), 2.1, 0])
            end = t.get_center() + np.array([0.18, -0.16, 0])
            a.move_to(start)
            docked_abs.add(a)
            self.add(a)
            self.play(a.animate.move_to(end), run_time=0.22, rate_func=smooth)

        for lx, ly in [(-1.8, 0.9), (0.2, -1.2), (3.5, 0.9), (-0.7, 1.8), (1.9, -1.5)]:
            la = antibody_y(PRIMARY_GOLD, scale=0.74, tag_color=UNLIT_GREEN, lit=False)
            la.move_to([lx, ly, 0]).rotate(rng.uniform(-0.8, 0.8))
            loose_abs.add(la)
        self.play(FadeIn(loose_abs, lag_ratio=0.12), run_time=0.7)

        self.at("Rinse away loose keys")
        wave = make_rinse_wave(x_start=-4.1, x_end=5.4, y_center=-0.15, height=5.5)
        self.add(wave)
        self.play(
            wave.animate.move_to([5.4, -0.15, 0]),
            loose_abs.animate.shift(RIGHT * 6.5).set_opacity(0),
            run_time=1.8,
            rate_func=linear,
        )
        self.remove(wave, loose_abs)

        self.at("the lanterns that stay")
        # Pale illumination wash + retained tags light up green
        illum = RoundedRectangle(width=8.6, height=5.4, corner_radius=0.2,
                                 stroke_width=0, fill_color=TEAL, fill_opacity=0.08).move_to(slice_g.panel)
        illum.layout_ok = True
        lit_glows = VGroup()
        for a in docked_abs:
            tp = a.tag_grp.get_center()
            lit_glows.add(glow_spot(tp, 0.45, TAG_GREEN, peak_opacity=0.78, rings=6))
            dot = Circle(radius=0.08, color=TAG_GREEN, fill_color=TAG_GREEN, fill_opacity=1.0, stroke_width=0).move_to(tp)
            lit_glows.add(dot)

        self.play(FadeIn(illum), FadeIn(lit_glows, lag_ratio=0.08), FadeOut(ihc_lbl), run_time=1.2)
        self.finish()


# ------------------------------------------------------------------ S03 HS PREPARE
class S03HsPrepare(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        badge = level_badge(0)  # Starts at Grade 7, hops to High school on "first a chemical"
        scope = make_scope("schematic")

        # One hero cell zoomed in
        cell_center = np.array([0.85, -0.15, 0])
        cell_pts = [
            [-2.8, -1.8, 0], [2.8, -1.7, 0], [3.1, 0.1, 0],
            [2.4, 1.9, 0], [-2.5, 1.8, 0], [-3.0, 0.2, 0],
        ]
        membrane = Polygon(*cell_pts, color=TISSUE, stroke_width=5.5,
                           fill_color=SLATE, fill_opacity=0.92)
        membrane.round_corners(0.65).move_to(cell_center)
        nuc = Ellipse(width=1.8, height=1.2, color=TISSUE_DIM, stroke_width=2.2,
                      fill_color=TISSUE_DIM, fill_opacity=0.18).move_to(cell_center + LEFT * 0.5 + DOWN * 0.1)

        rng = np.random.default_rng(23)
        proteins = VGroup()
        home_pts = [
            (-1.2, 0.9), (0.3, 1.0), (1.5, 0.7),
            (-1.5, -0.7), (0.4, -0.8), (1.6, -0.6),
            (0.9, 0.1), (-0.1, 0.5),
        ]
        for px, py in home_pts:
            if (px, py) in [(0.9, 0.1), (-1.2, 0.9)]:
                p = notched_target(scale=1.05, color=TISSUE)
            else:
                p = Circle(radius=0.15, color=TISSUE, stroke_width=2.2, fill_color=TISSUE, fill_opacity=0.30)
            p.move_to(cell_center + np.array([px, py, 0]))
            proteins.add(p)

        self.add(membrane, nuc, proteins, badge, scope)

        drifting = [True]
        for i, p in enumerate(proteins):
            add_drift(p, amp=0.11, speed=1.4 + 0.15 * (i % 3), phase=i * 0.8, enabled=lambda: drifting[0])

        self.at("first a chemical")
        hop_badge(self, badge, 1, run_time=0.6)

        self.at("locks proteins in place")
        drifting[0] = False
        links = VGroup(
            make_crosslink(proteins[0].get_center(), proteins[1].get_center()),
            make_crosslink(proteins[1].get_center(), proteins[2].get_center()),
            make_crosslink(proteins[2].get_center(), proteins[6].get_center()),
            make_crosslink(proteins[6].get_center(), proteins[5].get_center()),
            make_crosslink(proteins[4].get_center(), proteins[6].get_center()),
            make_crosslink(proteins[3].get_center(), proteins[4].get_center()),
            make_crosslink(proteins[0].get_center(), proteins[7].get_center()),
            make_crosslink(proteins[7].get_center(), proteins[1].get_center()),
        )
        step1_lbl = T("lock in place", size=30, color=TEXT, weight=BOLD).move_to([0.9, 3.05, 0])
        self.play(Create(links, lag_ratio=0.1), FadeIn(step1_lbl), run_time=1.0)

        self.at("opens cell membranes")
        # Open two clean gaps on the right membrane wall (covered by SLATE gap patches)
        gap_top = Rectangle(width=0.55, height=0.58, stroke_width=0, fill_color=BG, fill_opacity=1.0)
        gap_top.move_to(cell_center + np.array([2.92, 0.72, 0]))
        gap_top.layout_ok = True
        gap_bot = Rectangle(width=0.55, height=0.58, stroke_width=0, fill_color=BG, fill_opacity=1.0)
        gap_bot.move_to(cell_center + np.array([2.92, -0.52, 0]))
        gap_bot.layout_ok = True

        dotted_path = DashedLine(
            cell_center + np.array([3.95, 0.72, 0]),
            cell_center + np.array([1.75, 0.72, 0]),
            color=PRIMARY_GOLD, stroke_width=3.0, dash_length=0.14,
        )
        ab_wait = antibody_y(PRIMARY_GOLD, scale=0.88).move_to(cell_center + np.array([4.35, 0.72, 0]))
        ab_wait.rotate(PI / 2)
        step2_lbl = T("open membranes", size=30, color=TEXT, weight=BOLD).move_to([0.9, 3.05, 0])

        self.play(
            swap(step1_lbl, step2_lbl, run_time=0.6),
            FadeIn(gap_top), FadeIn(gap_bot),
            Create(dotted_path), FadeIn(ab_wait, shift=LEFT * 0.2),
            run_time=1.0,
        )
        # Gentle bob along outside access path (never enters cell before s04)
        self.play(ab_wait.animate.shift(LEFT * 0.45), rate_func=there_and_back, run_time=2.2)

        self.at("Filler protein covers sticky spots")
        sticky_pts = [
            (cell_center + np.array([-1.9, 1.45, 0]), 0.15),
            (cell_center + np.array([-0.5, -1.52, 0]), -0.05),
            (cell_center + np.array([1.65, -1.42, 0]), 0.22),
        ]
        stickies = VGroup(*[make_sticky_patch(p, a) for p, a in sticky_pts])
        fillers = VGroup(*[make_filler_blob(p + UP * 0.06, a) for p, a in sticky_pts])
        excess = VGroup(*[
            make_filler_blob(cell_center + np.array([x, y, 0]), rng.uniform(-0.4, 0.4), scale=0.82)
            for x, y in [(-0.8, 0.1), (0.6, 1.4), (-1.4, -0.15), (1.1, -1.0)]
        ])
        step3_lbl = T("block sticky spots", size=30, color=TEXT, weight=BOLD).move_to([0.9, 3.05, 0])

        self.play(
            swap(step2_lbl, step3_lbl, run_time=0.6),
            FadeOut(dotted_path), FadeOut(ab_wait),
            Create(stickies),
            run_time=0.8,
        )
        self.play(FadeIn(fillers, shift=DOWN * 0.25), FadeIn(excess), run_time=0.9)

        wave = make_rinse_wave(x_start=-2.4, x_end=4.5, y_center=cell_center[1], height=4.4)
        self.add(wave)
        self.play(
            wave.animate.move_to([4.5, cell_center[1], 0]),
            excess.animate.shift(RIGHT * 4.5).set_opacity(0),
            run_time=1.4,
            rate_func=linear,
        )
        self.remove(wave, excess)
        self.finish()


# ------------------------------------------------------------------ S04 HS ANTIBODIES
class S04HsAntibodies(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        badge = level_badge(1)
        scope = make_scope("schematic")

        # Close-up inside fixed cell (clear of level badge box x -6.3..-3.6)
        cell_bg = RoundedRectangle(width=8.8, height=5.4, corner_radius=0.28,
                                   stroke_color=TISSUE_DIM, stroke_width=2.4,
                                   fill_color=SLATE, fill_opacity=1.0).move_to([1.25, -0.3, 0])
        cell_bg.layout_ok = True
        target_pt = np.array([1.15, 1.15, 0])
        target = notched_target(scale=2.2, color=TISSUE, stroke_width=3.2).move_to(target_pt)
        tgt_lbl = T("target protein", size=24, color=TEXT).next_to(target, UP, buff=0.16)

        # Starts with brief tagged primary from s02, simplifies to untagged primary
        old_tag = Circle(radius=0.15, color=UNLIT_GREEN, fill_color=UNLIT_GREEN, fill_opacity=0.85)
        prim = antibody_y(PRIMARY_GOLD, scale=2.2, tag_color=None, stroke_width=5.5)
        prim.move_to(target_pt + np.array([0.56, -0.58, 0]))
        old_tag.move_to(prim.get_bottom() + DOWN * 0.14)

        self.add(cell_bg, target, tgt_lbl, prim, old_tag, badge, scope)

        self.at("untagged primary antibody")
        prim_lbl = T("primary antibody", size=28, color=PRIMARY_GOLD, weight=BOLD)
        prim_lbl.move_to([4.25, 1.35, 0])
        self.play(FadeOut(old_tag, scale=0.4), FadeIn(prim_lbl), run_time=0.8)

        self.at("from a rabbit")
        rabbit_tag = chip("rabbit", color=PRIMARY_GOLD, size=24, pad=0.12)
        rabbit_tag.move_to(prim.get_bottom() + RIGHT * 1.15 + UP * 0.35)
        self.play(FadeIn(rabbit_tag, shift=LEFT * 0.15), run_time=0.6)

        self.at("tagged anti")
        # 3 smaller PALE BLUE secondary antibodies dock along primary's tail
        tail_x = prim.get_center()[0]
        dock_spots = [
            (np.array([tail_x - 0.36, -0.45, 0]), -0.78),
            (np.array([tail_x + 0.42, -0.85, 0]), 0.78),
            (np.array([tail_x - 0.34, -1.35, 0]), -0.68),
        ]
        secs = VGroup()
        sec_lbl = T("secondary antibody", size=28, color=SECONDARY_BLUE, weight=BOLD)
        sec_lbl.move_to([-1.25, -2.05, 0])
        for i, (pt, ang) in enumerate(dock_spots):
            s = antibody_y(SECONDARY_BLUE, scale=1.18, tag_color=UNLIT_GREEN, lit=False, stroke_width=4.6)
            s.rotate(ang).move_to(pt + np.array([2.2 if i == 1 else -2.2, -0.8, 0]))
            secs.add(s)

        self.add(secs)
        self.play(
            LaggedStart(
                *[s.animate.move_to(pt) for s, (pt, _) in zip(secs, dock_spots)],
                lag_ratio=0.18,
            ),
            FadeIn(sec_lbl),
            run_time=1.4,
        )

        # Unbound secondaries washed away
        loose = VGroup(
            antibody_y(SECONDARY_BLUE, scale=1.05, tag_color=UNLIT_GREEN).move_to([-2.6, 0.35, 0]).rotate(0.6),
            antibody_y(SECONDARY_BLUE, scale=1.05, tag_color=UNLIT_GREEN).move_to([3.8, -0.95, 0]).rotate(-0.5),
        )
        self.play(FadeIn(loose), run_time=0.4)
        wave = make_rinse_wave(x_start=-3.5, x_end=5.4, y_center=-0.25, height=5.0)
        self.add(wave)
        self.play(
            wave.animate.move_to([5.4, -0.25, 0]),
            loose.animate.shift(RIGHT * 5.2).set_opacity(0),
            run_time=1.2,
            rate_func=linear,
        )
        self.remove(wave, loose)

        self.at("faint targets stand out")
        # Illumination pulses on -> bright additive cluster glow
        glows = VGroup()
        for s in secs:
            tp = s.tag_grp.get_center()
            glows.add(glow_spot(tp, 0.85, TAG_GREEN, peak_opacity=0.80, rings=7))
            glows.add(Circle(radius=0.11, color=TAG_GREEN, fill_color=TAG_GREEN, fill_opacity=1.0, stroke_width=0).move_to(tp))

        beam = make_microscope_beam(np.array([1.15, 3.6, 0]), np.array([1.15, -1.2, 0]), bot_w=4.4, color=TEAL, opacity=0.14)
        self.play(FadeIn(beam), FadeIn(glows), run_time=1.0)
        self.finish()


# ------------------------------------------------------------------ S05 HS TAGS
class S05HsTags(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        badge = level_badge(1)
        scope = make_scope("schematic")

        cell_bg = RoundedRectangle(width=8.8, height=5.4, corner_radius=0.26,
                                   stroke_color=TISSUE_DIM, stroke_width=2.4,
                                   fill_color=SLATE, fill_opacity=1.0).move_to([1.25, -0.3, 0])
        cell_bg.layout_ok = True
        target_pt = np.array([1.15, 1.15, 0])
        target = notched_target(scale=2.2, color=TISSUE, stroke_width=3.2).move_to(target_pt)
        prim = antibody_y(PRIMARY_GOLD, scale=2.2, tag_color=None, stroke_width=5.5).move_to(target_pt + np.array([0.56, -0.58, 0]))
        tail_x = prim.get_center()[0]
        dock_spots = [
            (np.array([tail_x - 0.36, -0.45, 0]), -0.78),
            (np.array([tail_x + 0.42, -0.85, 0]), 0.78),
            (np.array([tail_x - 0.34, -1.35, 0]), -0.68),
        ]
        secs_dye = VGroup()
        for pt, ang in dock_spots:
            s = antibody_y(SECONDARY_BLUE, scale=1.18, tag_color=TAG_GREEN, lit=False, stroke_width=4.6).rotate(ang).move_to(pt)
            secs_dye.add(s)

        self.add(cell_bg, target, prim, secs_dye, badge, scope)

        self.at("dye tags glow")
        beam = make_microscope_beam(np.array([1.15, 3.6, 0]), np.array([1.15, -1.3, 0]), bot_w=4.4, color=TEAL, opacity=0.18)
        dye_glows = VGroup(*[
            glow_spot(s.tag_grp.get_center(), 0.85, TAG_GREEN, peak_opacity=0.82, rings=7)
            for s in secs_dye
        ])
        if_lbl = T("immunofluorescence", size=30, color=TAG_GREEN, weight=BOLD).move_to([1.1, 3.05, 0])
        self.play(FadeIn(beam), FadeIn(dye_glows), FadeIn(if_lbl), run_time=0.9)

        self.at("Enzyme tags")
        secs_enz = VGroup()
        for pt, ang in dock_spots:
            s = antibody_y(SECONDARY_BLUE, scale=1.18, tag_color=ENZYME_ORANGE, tag_kind="enzyme", stroke_width=4.6).rotate(ang).move_to(pt)
            secs_enz.add(s)
        enz_lbl = T("enzyme stain", size=30, color=ENZYME_ORANGE, weight=BOLD).move_to([1.1, 3.05, 0])
        self.play(
            FadeOut(beam), FadeOut(dye_glows),
            swap(if_lbl, enz_lbl, run_time=0.6),
            ReplacementTransform(secs_dye, secs_enz),
            run_time=0.9,
        )

        self.at("colorless chemical")
        wave = make_rinse_wave(x_start=-3.5, x_end=4.8, y_center=-0.25, height=4.8, width=1.4)
        self.add(wave)
        self.play(wave.animate.move_to([4.8, -0.25, 0]), run_time=1.0, rate_func=linear)
        self.remove(wave)

        # Tightly localized BROWN deposits right beside each enzyme tag
        deposits = VGroup(*[
            Circle(radius=0.28, color=DEPOSIT_BROWN, fill_color=DEPOSIT_BROWN, fill_opacity=0.92, stroke_width=0)
            .move_to(s.tag_grp.get_center() + DOWN * 0.14)
            for s in secs_enz
        ])
        self.play(GrowFromCenter(deposits, lag_ratio=0.15), run_time=0.9)

        # Switch to plain white microscope light view
        self.at("ordinary microscopes")
        white_bg = cell_bg.copy().set_fill("#EDEFF2", opacity=0.96).set_stroke(TISSUE_DIM, 2.4)
        white_bg.layout_ok = True
        self.play(FadeIn(white_bg), run_time=0.65)
        self.bring_to_front(target, prim, secs_enz, deposits, badge, scope, enz_lbl)
        self.wait(0.8)

        # Return to fluorescence image at end (keep registered Y positions via lit=False)
        secs_back = VGroup()
        for pt, ang in dock_spots:
            s = antibody_y(SECONDARY_BLUE, scale=1.18, tag_color=TAG_GREEN, lit=False, stroke_width=4.6).rotate(ang).move_to(pt)
            secs_back.add(s)
        dye_glows_back = VGroup(*[
            glow_spot(s.tag_grp.get_center(), 0.85, TAG_GREEN, peak_opacity=0.82, rings=7)
            for s in secs_back
        ])
        beam_back = make_microscope_beam(np.array([1.15, 3.6, 0]), np.array([1.15, -1.3, 0]), bot_w=4.4, color=TEAL, opacity=0.18)
        if_lbl_back = T("immunofluorescence", size=30, color=TAG_GREEN, weight=BOLD).move_to([1.1, 3.05, 0])
        self.play(
            FadeOut(white_bg), FadeOut(deposits),
            FadeIn(beam_back), FadeIn(dye_glows_back),
            swap(enz_lbl, if_lbl_back, run_time=0.6),
            ReplacementTransform(secs_enz, secs_back),
            run_time=0.75,
        )
        self.bring_to_front(target, prim, secs_back, badge, scope, if_lbl_back)
        self.finish()


# ------------------------------------------------------------------ S06 HS USES
class S06HsUses(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        badge = level_badge(1)
        scope = make_scope("schematic")
        anchor = build_mini_stained_slice(center=[-4.4, -0.5, 0], width=2.8, variant="stained")
        self.add(badge, scope, anchor)

        def make_slide_icon():
            slide = RoundedRectangle(width=4.4, height=2.2, corner_radius=0.1,
                                     stroke_color=TEXT, stroke_width=2.5, fill_color="#E9ECEF", fill_opacity=0.92)
            slide.layout_ok = True
            cluster = VGroup(*[
                Circle(radius=0.22 + 0.04 * (i % 2), color=DEPOSIT_BROWN, fill_color=DEPOSIT_BROWN, fill_opacity=0.88, stroke_width=0)
                .move_to([x, y, 0])
                for i, (x, y) in enumerate([(-0.45, 0.15), (0.05, 0.28), (0.45, 0.05), (-0.1, -0.22), (0.28, -0.28)])
            ])
            lbl = T("hospital pathologist", size=30, color=TEXT, weight=BOLD).next_to(slide, DOWN, buff=0.35)
            return VGroup(slide, cluster, lbl).move_to([1.6, 0.0, 0])

        def make_neuro_icon():
            panel = RoundedRectangle(width=4.4, height=2.7, corner_radius=0.16,
                                     stroke_color=TISSUE, stroke_width=2.5, fill_color=SLATE, fill_opacity=1.0)
            panel.layout_ok = True
            g_spots = VGroup(*[glow_spot(p, 0.42, TAG_GREEN, peak_opacity=0.80, rings=5) for p in [(-0.9, 0.45, 0), (0.2, -0.55, 0), (1.0, 0.50, 0)]])
            m_spots = VGroup(*[glow_spot(p, 0.42, TAG_MAGENTA, peak_opacity=0.80, rings=5) for p in [(-0.4, -0.35, 0), (0.65, 0.05, 0), (-1.1, -0.45, 0)]])
            lbl = T("neuroscientist", size=30, color=TEXT, weight=BOLD).next_to(panel, DOWN, buff=0.35)
            return VGroup(panel, g_spots, m_spots, lbl).move_to([1.6, 0.0, 0])

        def make_embryo_icon():
            panel = RoundedRectangle(width=4.4, height=2.7, corner_radius=0.16,
                                     stroke_color=TISSUE, stroke_width=2.5, fill_color=SLATE, fill_opacity=1.0)
            panel.layout_ok = True
            body = Ellipse(width=2.5, height=1.6, color=TISSUE, stroke_width=2.8, fill_color=SLATE, fill_opacity=0.5)
            stains = VGroup(*[glow_spot(p, 0.36, TAG_GREEN, peak_opacity=0.82, rings=5) for p in [(-0.55, 0.2, 0), (0.0, 0.35, 0), (0.62, 0.08, 0)]])
            lbl = T("developmental biologist", size=30, color=TEXT, weight=BOLD).next_to(panel, DOWN, buff=0.35)
            return VGroup(panel, body, stains, lbl).move_to([1.6, 0.0, 0])

        self.at("hospital pathologists")
        ic1 = make_slide_icon()
        self.play(FadeIn(ic1, scale=0.9), run_time=0.55)

        self.at("neuroscientists")
        ic2 = make_neuro_icon()
        self.play(swap(ic1, ic2, run_time=0.65))

        self.at("developmental biologists")
        ic3 = make_embryo_icon()
        self.play(swap(ic2, ic3, run_time=0.65))

        self.wait(1.6)
        self.play(FadeOut(ic3), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S07 COL READOUT
class S07ColReadout(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        badge = level_badge(1)  # Starts at High school; hops to College on "with match settings"
        scope = make_scope("schematic")
        self.add(badge, scope)

        tag_setting = chip("same settings", color=TEAL, size=24, pad=0.14).move_to([1.5, 3.05, 0])

        # Region 1 (fixed 3 tags) & Region 2 (steps 3 -> 6 -> 12 tags)
        r1_box = RoundedRectangle(width=3.2, height=2.1, corner_radius=0.16,
                                  stroke_color=TISSUE, stroke_width=2.4, fill_color=SLATE, fill_opacity=1.0).move_to([-2.4, 0.5, 0])
        r2_box = RoundedRectangle(width=3.2, height=2.1, corner_radius=0.16,
                                  stroke_color=TISSUE, stroke_width=2.4, fill_color=SLATE, fill_opacity=1.0).move_to([1.5, 0.5, 0])
        r1_box.layout_ok = True
        r2_box.layout_ok = True
        r1_lbl = T("region 1", size=26, color=TEXT, weight=BOLD).next_to(r1_box, UP, buff=0.15)
        r2_lbl = T("region 2", size=26, color=TEXT, weight=BOLD).next_to(r2_box, UP, buff=0.15)

        def tag_dots(center, count):
            rng = np.random.default_rng(100 + count)
            pts = [center + np.array([rng.uniform(-1.1, 1.1), rng.uniform(-0.65, 0.65), 0]) for _ in range(count)]
            dots = VGroup(*[Circle(radius=0.09, color=TAG_GREEN, fill_color=TAG_GREEN, fill_opacity=1.0, stroke_width=0).move_to(p) for p in pts])
            return dots

        # Recorded brightness bar chart driven by ValueTrackers (clipped at camera max = 1.0)
        emit1 = ValueTracker(0.35)
        emit2 = ValueTracker(0.35)
        bar_base_y = -2.45
        max_bar_h = 1.35
        cam_max_y = bar_base_y + max_bar_h

        base_line = Line([-3.9, bar_base_y, 0], [3.0, bar_base_y, 0], color=TISSUE, stroke_width=2.5)
        max_line = DashedLine([-3.9, cam_max_y, 0], [3.2, cam_max_y, 0], color=GOLD, stroke_width=2.8, dash_length=0.14)
        max_lbl = T("camera maximum", size=24, color=GOLD, weight=BOLD).next_to(max_line, RIGHT, buff=0.16)
        bars_lbl = T("recorded brightness", size=24, color=TEXT).move_to([-0.45, -2.85, 0])

        def mk_bar(x, tracker):
            def build():
                h = max(0.06, min(1.0, tracker.get_value()) * max_bar_h)
                col = GOLD if tracker.get_value() >= 0.999 else TAG_GREEN
                r = Rectangle(width=1.2, height=h, stroke_width=0, fill_color=col, fill_opacity=0.92)
                r.move_to([x, bar_base_y + h / 2, 0])
                return r
            return always_redraw(build)

        bar1 = mk_bar(-2.4, emit1)
        bar2 = mk_bar(1.5, emit2)
        glow1 = always_redraw(lambda: glow_spot(r1_box.get_center(), 0.72 + 0.32 * emit1.get_value(), TAG_GREEN, peak_opacity=min(0.85, 0.32 + 0.45 * emit1.get_value()), rings=5))
        glow2 = always_redraw(lambda: glow_spot(r2_box.get_center(), 0.72 + 0.48 * emit2.get_value(), TAG_GREEN, peak_opacity=min(0.95, 0.32 + 0.48 * emit2.get_value()), rings=6))

        dots1 = tag_dots(r1_box.get_center(), 3)
        dots2 = tag_dots(r2_box.get_center(), 3)

        self.add(r1_box, r2_box, glow1, glow2, dots1, dots2, r1_lbl, r2_lbl,
                 tag_setting, base_line, max_line, max_lbl, bars_lbl, bar1, bar2)

        self.at("with match settings")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("more bound tags")
        dots2_6 = tag_dots(r2_box.get_center(), 6)
        self.play(
            ReplacementTransform(dots2, dots2_6),
            emit2.animate.set_value(0.68),
            run_time=1.3,
        )

        self.at("past the camera's maximum")
        dots2_12 = tag_dots(r2_box.get_center(), 12)
        self.play(
            ReplacementTransform(dots2_6, dots2_12),
            emit2.animate.set_value(1.45),
            run_time=1.8,
        )
        # Clear bars at the end of the scene
        self.wait(0.8)
        self.play(FadeOut(bar1), FadeOut(bar2), FadeOut(base_line), FadeOut(max_line), FadeOut(max_lbl), FadeOut(bars_lbl), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S08 COL COLORS
class S08ColColors(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        badge = level_badge(2)
        scope = make_scope("schematic")

        cell_bg = RoundedRectangle(width=9.2, height=5.1, corner_radius=0.25,
                                   stroke_color=TISSUE_DIM, stroke_width=2.4,
                                   fill_color=SLATE, fill_opacity=1.0).move_to([0.7, -0.3, 0])
        cell_bg.layout_ok = True

        # Protein A (notched, green) & Protein B (hexagon, magenta)
        pa_pt = np.array([-1.3, 1.05, 0])
        pb_pt = np.array([2.2, 1.05, 0])
        pa = notched_target(scale=1.5, color=TISSUE).move_to(pa_pt)
        pb = hex_target(scale=1.45, color=TISSUE).move_to(pb_pt)
        pa_lbl = T("protein A", size=28, color=TAG_GREEN, weight=BOLD).next_to(pa, UP, buff=0.18)
        pb_lbl = T("protein B", size=28, color=TAG_MAGENTA, weight=BOLD).next_to(pb, UP, buff=0.18)

        ab_a = antibody_y(PRIMARY_GOLD, scale=1.32).move_to(pa_pt + np.array([0.34, -0.36, 0]))
        sec_a = antibody_y(SECONDARY_BLUE, scale=0.82, tag_color=TAG_GREEN, lit=True).move_to(ab_a.get_bottom() + LEFT * 0.22 + DOWN * 0.1)
        ab_b = antibody_y(PRIMARY_GOLD, scale=1.32).move_to(pb_pt + np.array([0.34, -0.36, 0]))
        sec_b = antibody_y(SECONDARY_BLUE, scale=0.82, tag_color=TAG_MAGENTA, lit=True).move_to(ab_b.get_bottom() + RIGHT * 0.22 + DOWN * 0.1)

        self.add(cell_bg, pa, pb, pa_lbl, pb_lbl, badge, scope)

        self.at("green and magenta tags")
        self.play(
            FadeIn(ab_a, shift=DOWN * 0.3), FadeIn(sec_a, shift=UP * 0.2),
            run_time=0.9,
        )
        self.play(
            FadeIn(ab_b, shift=DOWN * 0.3), FadeIn(sec_b, shift=UP * 0.2),
            run_time=0.9,
        )

        self.at("each tiny point of light")
        # Optical inset: single tiny MAGENTA tag -> wide soft Gaussian blur spot
        inset = RoundedRectangle(width=4.8, height=2.25, corner_radius=0.16,
                                 stroke_color=GOLD, stroke_width=2.6, fill_color=SLATE, fill_opacity=1.0).move_to([0.7, -1.65, 0])
        inset.layout_ok = True
        pt_src = Circle(radius=0.06, color=TAG_MAGENTA, fill_color=TAG_MAGENTA, fill_opacity=1.0, stroke_width=0).move_to([-0.85, -1.65, 0])
        arr = Arrow([-0.55, -1.65, 0], [0.55, -1.65, 0], color=TEXT, stroke_width=3.0, buff=0.05)
        blur = glow_spot([1.9, -1.65, 0], 0.96, TAG_MAGENTA, peak_opacity=0.88, rings=8)
        in_lbl = T("schematic", size=22, color=TEXT).next_to(inset, RIGHT, buff=0.18)
        inset_grp = VGroup(inset, pt_src, arr, in_lbl).set_z_index(20)
        blur.set_z_index(21)
        self.play(FadeIn(inset_grp), run_time=0.6)
        self.play(GrowFromCenter(blur), run_time=1.0)
        self.wait(0.8)
        self.play(FadeOut(inset_grp), FadeOut(blur), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S09 COL PREDICT
def _build_overlap_scene():
    """Shared builder for s09_col_predict and s10_pause."""
    frame = RoundedRectangle(width=6.0, height=3.8, corner_radius=0.22,
                             stroke_color=TISSUE_DIM, stroke_width=2.4,
                             fill_color=SLATE, fill_opacity=1.0).move_to([-0.2, 0.2, 0])
    frame.layout_ok = True
    center = frame.get_center()
    # Radial sum appearance: green + magenta outer halos merging into bright white core
    g_halo = glow_spot(center + LEFT * 0.26, 1.45, TAG_GREEN, peak_opacity=0.68, rings=7)
    m_halo = glow_spot(center + RIGHT * 0.26, 1.45, TAG_MAGENTA, peak_opacity=0.68, rings=7)
    w_core = glow_spot(center, 1.05, OVERLAP_WHITE, peak_opacity=0.92, rings=6)

    # Separate channel swatches at right
    sw_g = RoundedRectangle(width=1.6, height=1.35, corner_radius=0.12,
                            stroke_color=TAG_GREEN, stroke_width=2.4, fill_color=SLATE, fill_opacity=1.0).move_to([4.25, 1.0, 0])
    sw_g.layout_ok = True
    sw_g_spot = glow_spot(sw_g.get_center(), 0.56, TAG_GREEN, peak_opacity=0.85, rings=6)
    sw_g_lbl = T("protein A", size=24, color=TAG_GREEN, weight=BOLD).next_to(sw_g, RIGHT, buff=0.16)

    sw_m = RoundedRectangle(width=1.6, height=1.35, corner_radius=0.12,
                            stroke_color=TAG_MAGENTA, stroke_width=2.4, fill_color=SLATE, fill_opacity=1.0).move_to([4.25, -0.75, 0])
    sw_m.layout_ok = True
    sw_m_spot = glow_spot(sw_m.get_center(), 0.56, TAG_MAGENTA, peak_opacity=0.85, rings=6)
    sw_m_lbl = T("protein B", size=24, color=TAG_MAGENTA, weight=BOLD).next_to(sw_m, RIGHT, buff=0.16)

    return VGroup(frame, g_halo, m_halo, w_core, sw_g, sw_g_spot, sw_g_lbl, sw_m, sw_m_spot, sw_m_lbl)


class S09ColPredict(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        badge = level_badge(2)
        scope = make_scope("schematic")
        world = _build_overlap_scene()
        self.add(world, badge, scope)

        ring = Circle(radius=1.55, color=OVERLAP_WHITE, stroke_width=3.4).move_to([-0.2, 0.2, 0])
        ring.layout_ok = True
        pulse(ring, base=3.6, amp=2.8, speed=4.2)
        self.add(ring)

        self.at("In one spot")
        self.play(ring.animate.scale(0.92), rate_func=there_and_back, run_time=0.9)

        self.at("Must the two proteins touch")
        q = question_card("Must the proteins touch?", color=GOLD, size=32)
        self.play(FadeIn(q.question, shift=UP * 0.15), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ S10 PAUSE
class S10Pause(PredictPause):
    QUESTION = "Must the proteins touch?"
    SECONDS = 4.5

    def backdrop(self):
        sc = T("schematic", 22, TEXT).move_to([-5.75, -3.33, 0])
        sc.set_z_index(45)
        return VGroup(_build_overlap_scene(), sc)


# ------------------------------------------------------------------ S11 COL ANSWER
class S11ColAnswer(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        badge = level_badge(2)
        scope = make_scope("schematic, this example")
        self.add(badge, scope)

        no_chip = chip("No", color=GOLD, size=34, pad=0.20).move_to([0.3, 2.75, 0])
        self.play(FadeIn(no_chip, scale=0.85), run_time=0.45)

        # Schematic 3D PSF blur volume (aspect ratio 230 nm wide x 800 nm deep -> 1 : 3.48)
        vol_w = 1.05
        vol_h = 3.65
        vol = Ellipse(width=vol_w, height=vol_h, color=OVERLAP_WHITE, stroke_width=2.6,
                      fill_color=OVERLAP_WHITE, fill_opacity=0.20).move_to([-0.2, -0.15, 0])
        vol.layout_ok = True
        core = Ellipse(width=vol_w * 0.55, height=vol_h * 0.55, stroke_width=0,
                       fill_color=OVERLAP_WHITE, fill_opacity=0.35).move_to(vol)
        core.layout_ok = True

        self.play(GrowFromCenter(vol), GrowFromCenter(core), run_time=0.9)

        self.at("230 nm across")
        w_br = Line([vol.get_left()[0], vol.get_bottom()[1] - 0.28, 0],
                    [vol.get_right()[0], vol.get_bottom()[1] - 0.28, 0], color=TEAL, stroke_width=3.2)
        w_lbl = T("about 230 nm", size=26, color=TEAL, weight=BOLD).next_to(w_br, DOWN, buff=0.12)
        self.play(Create(w_br), FadeIn(w_lbl), run_time=0.65)

        self.at("800 nm deep")
        d_br = Line([vol.get_right()[0] + 0.34, vol.get_bottom()[1], 0],
                    [vol.get_right()[0] + 0.34, vol.get_top()[1], 0], color=GOLD, stroke_width=3.2)
        d_lbl = T("about 800 nm", size=26, color=GOLD, weight=BOLD).next_to(d_br, RIGHT, buff=0.14)
        scan = Line([vol.get_left()[0], vol.get_bottom()[1] + 0.3, 0],
                    [vol.get_right()[0], vol.get_bottom()[1] + 0.3, 0], color=TEAL, stroke_width=2.6)
        scan.layout_ok = True
        self.play(Create(d_br), FadeIn(d_lbl), FadeIn(scan), run_time=0.6)
        self.play(scan.animate.shift(UP * 3.05), rate_func=there_and_back, run_time=1.4)
        self.remove(scan)

        self.at("Separate proteins can fit")
        # Side-by-side comparison inside identical blur volumes
        self.play(FadeOut(vol), FadeOut(core), FadeOut(w_br), FadeOut(w_lbl), FadeOut(d_br), FadeOut(d_lbl), FadeOut(no_chip), run_time=0.45)

        def make_case(cx, apart=True):
            ev = Ellipse(width=1.45, height=3.8, color=OVERLAP_WHITE, stroke_width=2.6,
                         fill_color=OVERLAP_WHITE, fill_opacity=0.22).move_to([cx, 0.05, 0])
            ev.layout_ok = True
            wg = glow_spot([cx, 0.05, 0], 1.15, OVERLAP_WHITE, peak_opacity=0.35, rings=5)
            dy = 0.88 if apart else 0.14
            pa = Circle(radius=0.18, color=TAG_GREEN, fill_color=TAG_GREEN, fill_opacity=1.0, stroke_width=2.0).move_to([cx - (0.22 if apart else 0.14), 0.05 + dy, 0])
            pb = Circle(radius=0.18, color=TAG_MAGENTA, fill_color=TAG_MAGENTA, fill_opacity=1.0, stroke_width=2.0).move_to([cx + (0.22 if apart else 0.14), 0.05 - dy, 0])
            head = T("apart" if apart else "touching", size=28, color=TEXT, weight=BOLD).next_to(ev, UP, buff=0.22)
            foot = T("possible", size=26, color=TEAL, weight=BOLD).next_to(ev, DOWN, buff=0.22)
            return VGroup(wg, ev, pa, pb, head, foot)

        left_case = make_case(-1.7, apart=True)
        right_case = make_case(2.1, apart=False)
        self.play(FadeIn(left_case), FadeIn(right_case), run_time=1.0)

        self.at("proving direct binding")
        end_chip = chip("Overlap suggests the proteins sit close", color=GOLD, size=25, pad=0.15).move_to([-1.25, -3.05, 0])
        self.play(FadeIn(end_chip, shift=UP * 0.15), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ S12 GRAD CONTROLS
class S12GradControls(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        badge = level_badge(2)  # Starts at College; hops to Graduate on "glow can also"
        scope = make_scope("schematic")
        anchor = build_mini_stained_slice(center=[-4.4, -0.5, 0], width=2.7, variant="stained")
        anchor_lbl = T("stained slice", size=24, color=TEXT).next_to(anchor, DOWN, buff=0.16)
        settings_tag = chip("same settings", color=TEAL, size=24, pad=0.12).move_to([2.0, 3.05, 0])
        self.add(badge, scope, anchor, anchor_lbl, settings_tag)

        self.at("glow can also")
        hop_badge(self, badge, 3, run_time=0.6)

        # Case 1: no primary
        self.at("Leave out the primary")
        np_panel = build_mini_stained_slice(center=[1.9, -0.1, 0], width=4.3, variant="dark")
        np_head = T("no primary", size=30, color=TEXT, weight=BOLD).next_to(np_panel, UP, buff=0.2)
        np_exp = T("expected", size=26, color=TEAL, weight=BOLD).next_to(np_panel, DOWN, buff=0.2)
        self.play(FadeIn(np_panel), FadeIn(np_head), FadeIn(np_exp), run_time=0.6)

        secs = VGroup(*[
            antibody_y(SECONDARY_BLUE, scale=0.82, tag_color=UNLIT_GREEN).move_to([x, 0.3, 0])
            for x in (0.9, 1.9, 2.9)
        ])
        wave = make_rinse_wave(x_start=-0.5, x_end=4.3, y_center=-0.1, height=3.0)
        self.play(FadeIn(secs, shift=DOWN * 0.25), run_time=0.6)
        self.add(wave)
        self.play(wave.animate.move_to([4.3, -0.1, 0]), secs.animate.shift(RIGHT * 2.8).set_opacity(0), run_time=1.0, rate_func=linear)
        self.remove(wave, secs)

        self.at("any glow is background")
        bg_panel = build_mini_stained_slice(center=[1.9, -0.1, 0], width=4.3, variant="bad_bg")
        bg_lbl = T("possible background", size=28, color=WARN_RED, weight=BOLD).next_to(bg_panel, DOWN, buff=0.2)
        self.play(swap(np_panel, bg_panel, run_time=0.6), swap(np_exp, bg_lbl, run_time=0.6))

        # Case 2: knockout
        self.at("Matched knockout tissue")
        ko_panel = build_mini_stained_slice(center=[1.9, -0.1, 0], width=4.3, variant="dark")
        ko_head = T("knockout (no target)", size=30, color=TEXT, weight=BOLD).next_to(ko_panel, UP, buff=0.2)
        ko_exp = T("expected", size=26, color=TEAL, weight=BOLD).next_to(ko_panel, DOWN, buff=0.2)
        self.play(
            ReplacementTransform(bg_panel[0], ko_panel[0], run_time=0.5),
            ReplacementTransform(bg_panel[1], ko_panel[1], run_time=0.5),
            FadeOut(bg_panel[2], run_time=0.4),
            swap(np_head, ko_head, run_time=0.6),
            swap(bg_lbl, ko_exp, run_time=0.6),
        )

        # Wash in untagged gold primaries and pale-blue tagged secondaries, then rinse out
        ko_prims = VGroup(*[
            antibody_y(PRIMARY_GOLD, scale=0.80, tag_color=None).move_to([x, 0.55, 0])
            for x in (0.9, 2.0, 3.0)
        ])
        ko_secs = VGroup(*[
            antibody_y(SECONDARY_BLUE, scale=0.72, tag_color=UNLIT_GREEN).move_to([x, -0.32, 0])
            for x in (1.2, 2.3, 3.25)
        ])
        ko_reagents = VGroup(ko_prims, ko_secs)
        ko_wave = make_rinse_wave(x_start=-0.5, x_end=4.3, y_center=-0.1, height=3.0)
        self.play(FadeIn(ko_reagents, shift=DOWN * 0.25), run_time=0.7)
        self.add(ko_wave)
        self.play(
            ko_wave.animate.move_to([4.3, -0.1, 0]),
            ko_reagents.animate.shift(RIGHT * 2.8).set_opacity(0),
            run_time=1.3,
            rate_func=linear,
        )
        self.remove(ko_wave, ko_reagents)

        self.at("Leftover signal")
        # Separate example: untagged gold primary on unrelated gray square + pale-blue secondary with green tag & glow
        ub_w = 4.3
        ub_h = ub_w * 0.72
        ub_center = np.array([1.9, -0.1, 0])
        ub_border = RoundedRectangle(width=ub_w, height=ub_h, corner_radius=0.14,
                                     stroke_color=WARN_RED, stroke_width=4.0,
                                     fill_color=SLATE, fill_opacity=0.0).move_to(ub_center)
        ub_border.layout_ok = True
        sq_pt = ub_center + np.array([0.0, -0.58, 0])
        ub_sq = Square(side_length=0.40, color=TISSUE, fill_color=TISSUE, fill_opacity=0.35, stroke_width=2.2).move_to(sq_pt)
        ub_prim = antibody_y(PRIMARY_GOLD, scale=0.82, tag_color=None, stroke_width=4.6).move_to(sq_pt + np.array([0.0, 0.42, 0]))
        ub_sec = antibody_y(SECONDARY_BLUE, scale=0.72, tag_color=TAG_GREEN, lit=False, stroke_width=4.2)
        ub_sec.rotate(0.75).move_to(ub_prim.get_bottom() + np.array([0.36, -0.12, 0]))
        ub_tag_pt = ub_sec.tag_grp.get_center()
        ub_glow = glow_spot(ub_tag_pt, 0.68, TAG_GREEN, peak_opacity=0.72, rings=6)
        ub_tag_dot = Circle(radius=0.085, color=TAG_GREEN, fill_color=TAG_GREEN, fill_opacity=1.0, stroke_width=0).move_to(ub_tag_pt)
        ub_complex = VGroup(ub_glow, ub_sq, ub_prim, ub_sec, ub_tag_dot)
        ub_lbl = T("possible unwanted binding", size=28, color=WARN_RED, weight=BOLD).next_to(ub_border, DOWN, buff=0.2)
        self.play(
            FadeIn(ub_border, run_time=0.45),
            FadeIn(ub_complex, run_time=0.55),
            swap(ko_exp, ub_lbl, run_time=0.6),
        )
        self.finish()


# ------------------------------------------------------------------ S13 GRAD LIMITS
class S13GradLimits(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        badge = level_badge(3)
        scope = make_scope("schematic")
        dark_sec = build_mini_stained_slice(center=[-4.4, -0.5, 0], width=2.7, variant="dark")
        dark_lbl = T("dark test section", size=24, color=TEXT).next_to(dark_sec, DOWN, buff=0.16)
        self.add(badge, scope, dark_sec, dark_lbl)

        self.at("locking chemical")
        in1_box = RoundedRectangle(width=4.6, height=3.2, corner_radius=0.16,
                                   stroke_color=TISSUE, stroke_width=2.4, fill_color=SLATE, fill_opacity=1.0).move_to([1.9, -0.1, 0])
        in1_box.layout_ok = True
        t1 = notched_target(scale=1.85, color=TISSUE).move_to([1.9, -0.78, 0])
        cap = RoundedRectangle(width=0.95, height=0.22, corner_radius=0.06, color=TISSUE, fill_color=TISSUE, fill_opacity=0.85).move_to([1.9, -0.32, 0])
        ab1 = antibody_y(PRIMARY_GOLD, scale=1.18).move_to([1.9, 0.52, 0])
        lbl1 = T("hidden site", size=30, color=TEXT, weight=BOLD).next_to(in1_box, DOWN, buff=0.22)
        in1 = VGroup(in1_box, t1, cap, ab1, lbl1)
        self.play(FadeIn(in1), run_time=0.55)
        self.play(ab1.animate.shift(DOWN * 0.36), run_time=0.45)
        self.play(ab1.animate.shift(UP * 0.36 + RIGHT * 0.55), run_time=0.45)

        self.at("miss another")
        in2_box = in1_box.copy()
        t2 = notched_target(scale=1.85, color=TISSUE, alt=True).move_to([1.9, -0.78, 0])
        ab2 = antibody_y(PRIMARY_GOLD, scale=1.18).move_to([1.9, 0.52, 0])
        lbl2 = T("another species", size=30, color=TEXT, weight=BOLD).next_to(in2_box, DOWN, buff=0.22)
        in2 = VGroup(in2_box, t2, ab2, lbl2)
        self.play(swap(in1, in2, run_time=0.6))
        self.play(ab2.animate.shift(DOWN * 0.36), run_time=0.45)
        self.play(ab2.animate.shift(UP * 0.36 + LEFT * 0.55), run_time=0.45)

        self.at("Tissue known to hold")
        pos_panel = build_mini_stained_slice(center=[1.9, -0.1, 0], width=4.3, variant="stained")
        pos_head = T("known positive, same run", size=28, color=TEXT, weight=BOLD).next_to(pos_panel, UP, buff=0.22)
        self.play(swap(in2, VGroup(pos_panel, pos_head), run_time=0.65))

        self.at("If not")
        fail_panel = build_mini_stained_slice(center=[1.9, -0.1, 0], width=4.3, variant="failed")
        fail_lbl = T("control failed", size=30, color=WARN_RED, weight=BOLD).next_to(fail_panel, DOWN, buff=0.22)
        self.play(swap(pos_panel, fail_panel, run_time=0.6), FadeIn(fail_lbl))
        self.finish()


# ------------------------------------------------------------------ S14 GRAD ENABLED
class S14GradEnabled(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        badge = level_badge(3)
        scope = make_scope("schematic")
        anchor = build_mini_stained_slice(center=[-4.4, -0.5, 0], width=2.7, variant="stained")
        self.add(badge, scope, anchor)

        def make_pathways():
            panel = RoundedRectangle(width=4.6, height=2.9, corner_radius=0.16,
                                     stroke_color=TISSUE, stroke_width=2.4, fill_color=SLATE, fill_opacity=1.0)
            panel.layout_ok = True
            pts = [(-1.3, 0.5, 0), (0.0, 0.75, 0), (1.3, 0.25, 0), (-0.6, -0.65, 0), (0.8, -0.7, 0)]
            edges = VGroup(
                Line(pts[0], pts[1], color=TISSUE_DIM, stroke_width=2.5),
                Line(pts[1], pts[2], color=TISSUE_DIM, stroke_width=2.5),
                Line(pts[0], pts[3], color=TISSUE_DIM, stroke_width=2.5),
                Line(pts[1], pts[4], color=TISSUE_DIM, stroke_width=2.5),
            )
            nodes = VGroup()
            for i, p in enumerate(pts):
                lit = i in (0, 1, 4)
                c = Circle(radius=0.26, color=TISSUE, stroke_width=2.2, fill_color=SLATE, fill_opacity=0.9).move_to(p)
                if lit:
                    nodes.add(VGroup(c, glow_spot(p, 0.24, TAG_GREEN, peak_opacity=0.88, rings=4)))
                else:
                    nodes.add(c)
            lbl = T("activated pathways", size=30, color=TEXT, weight=BOLD).next_to(panel, DOWN, buff=0.3)
            return VGroup(panel, edges, nodes, lbl).move_to([1.7, 0.0, 0])

        def make_sorting():
            p1 = Circle(radius=0.95, color=TISSUE, stroke_width=2.8, fill_color=SLATE, fill_opacity=1.0).move_to([0.2, 0.1, 0])
            cresc = Arc(radius=0.82, start_angle=-PI / 2, angle=PI, color=TAG_GREEN, stroke_width=10.0).move_to([0.55, 0.1, 0])
            arr = Arrow([1.3, 0.1, 0], [2.05, 0.1, 0], color=TEXT, stroke_width=3.0)
            p2a = Circle(radius=0.58, color=TISSUE, stroke_width=2.8, fill_color=SLATE, fill_opacity=1.0).move_to([2.85, 0.72, 0])
            p2b = Circle(radius=0.58, color=TISSUE, stroke_width=2.8, fill_color=SLATE, fill_opacity=1.0).move_to([2.85, -0.52, 0])
            fill_g = Circle(radius=0.40, stroke_width=0, fill_color=TAG_GREEN, fill_opacity=0.85).move_to(p2a)
            lbl = T("protein sorting", size=30, color=TEXT, weight=BOLD).move_to([1.7, -1.65, 0])
            return VGroup(p1, cresc, arr, p2a, p2b, fill_g, lbl)

        def make_location():
            panel = RoundedRectangle(width=4.6, height=2.9, corner_radius=0.16,
                                     stroke_color=TISSUE, stroke_width=2.4, fill_color=SLATE, fill_opacity=1.0)
            panel.layout_ok = True
            org = Ellipse(width=2.0, height=1.15, color=TISSUE, stroke_width=2.8, fill_color=SLATE, fill_opacity=0.5)
            m_spots = VGroup(*[Circle(radius=0.11, color=TAG_MAGENTA, fill_color=TAG_MAGENTA, fill_opacity=0.95, stroke_width=0).move_to(p)
                               for p in [(-0.85, 0.2, 0), (0.85, -0.2, 0)]])
            g_spots = VGroup(*[glow_spot(p, 0.26, TAG_GREEN, peak_opacity=0.90, rings=4)
                               for p in [(-1.0, 0.65, 0), (0.95, 0.55, 0), (-0.1, -0.82, 0)]])
            lbl = T("protein location", size=30, color=TEXT, weight=BOLD).next_to(panel, DOWN, buff=0.3)
            return VGroup(panel, org, m_spots, g_spots, lbl).move_to([1.7, 0.0, 0])

        self.at("activated brain pathways")
        ic1 = make_pathways()
        self.play(FadeIn(ic1, scale=0.92), run_time=0.55)

        self.at("dividing cells sort")
        ic2 = make_sorting()
        self.play(swap(ic1, ic2, run_time=0.65))

        self.at("locating proteins")
        ic3 = make_location()
        self.play(swap(ic2, ic3, run_time=0.65))
        self.finish()


# ------------------------------------------------------------------ S15 CLOSE
class S15Close(SpokenScene):
    def construct(self):
        self.camera.background_color = BG
        scope = make_scope("schematic")

        # Corner badge grows smoothly into full HopLadder at left (here=3, Graduate)
        badge = level_badge(3)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3, x=-5.75, y_bottom=-2.45, spacing=1.35, text_w=6.5, hex_h=0.62,
            level_size=22, title_size=24, note_size=22,
        )
        slice_r = build_mini_stained_slice(center=[4.55, -0.25, 0], width=3.3, variant="stained")
        slice_lbl = T("stained slice", size=24, color=TEXT).next_to(slice_r, DOWN, buff=0.2)

        self.add(badge, slice_r, slice_lbl, scope)
        self.play(ReplacementTransform(badge, lad), run_time=0.45)

        # Cue rung fills bottom-to-top per TASK.md
        self.at("tagged")
        f0 = lad.fill(0, "Tagged keys mark one protein")
        self.play(FadeIn(f0), run_time=0.35)

        self.at("show")
        f1 = lad.fill(1, "Secondary antibodies amplify the signal")
        self.play(FadeIn(f1), slice_r.animate.scale(1.06), run_time=0.35)

        self.at("a")
        f2 = lad.fill(2, "Overlap suggests the proteins sit close")
        self.play(FadeIn(f2), run_time=0.35)

        self.at("sits")
        f3 = lad.fill(3, "Controls test both glow and darkness")
        self.play(FadeIn(f3), run_time=0.35)

        self.at("controls check the picture")
        np_r = build_mini_stained_slice(center=[4.55, -0.25, 0], width=3.3, variant="dark")
        np_lbl = T("no primary", size=24, color=TEXT).next_to(np_r, DOWN, buff=0.2)
        ko_r = build_mini_stained_slice(center=[4.55, -0.25, 0], width=3.3, variant="dark")
        ko_lbl = T("knockout", size=24, color=TEXT).next_to(ko_r, DOWN, buff=0.2)
        back_r = build_mini_stained_slice(center=[4.55, -0.25, 0], width=3.3, variant="stained")
        back_lbl = T("stained slice", size=24, color=TEXT).next_to(back_r, DOWN, buff=0.2)

        self.play(swap(slice_r, np_r, run_time=0.45), swap(slice_lbl, np_lbl, run_time=0.45))
        self.play(swap(np_r, ko_r, run_time=0.45), swap(np_lbl, ko_lbl, run_time=0.45))
        self.play(swap(ko_r, back_r, run_time=0.45), swap(ko_lbl, back_lbl, run_time=0.45))
        self.finish()


# ------------------------------------------------------------------ S16 END
class S16End(EndCard):
    LINE = "Tagged antibodies show where a protein sits in tissue, and controls check the picture."
