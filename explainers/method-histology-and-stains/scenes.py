"""
Histology and Tissue Stains, From Contrast to Controls
Ladder teaching film (15 scenes, Grade 7 -> High school -> College -> Graduate)

COLOUR MAP (one colour per concept for the whole film)
  PALE       = #C8D0D8   unstained tissue block, clear sheets, glass slide tint
  PURPLE     = #A86FD9   Nissl stain (RNA-rich cell bodies) and Gram-positive bacteria
  PINK       = #E57A9B   Gram-negative pink rods (only in s05_hs_uses Gram stain)
  BLUE       = #4A90E2   chemical fixative wash
  CREAM      = #EDE2C8   hardening wax infiltrating tissue
  TEAL       = #3FB8C0   target protein (dots / notched binding sites)
  WHITE_AB   = #F4F6F8   antibody (Y-shape)
  GOLD       = #D4A843   visible signal dot attached to antibody; level ladder highlight
  AMBER      = #F28C28   blur scale bar ("about 200 nm")
  GREEN      = #5CCB7A   control check mark (expected outcome)
  RED        = #E55353   control warning icon (unexpected outcome)
  SLIDE_EDGE = #8FA6B8   glass slide rim, microscope frame, silver blade

WORLD PICTURE
  One schematic PALE tissue block on a glass slide under a light microscope is sliced thin,
  stained to make parts stand out, inspected up to the ~200 nm light limit, checked with
  controls, and echoed back in the close scene. No molecular structures. All randomness uses
  fixed integer seeds via numpy.random.default_rng.

SCENE-BY-SCENE MOTION (what changes on screen and what drives it)
  s00_g7_hook       Plane-of-focus ValueTracker sweeps down through 5 fixed cell layers, sharpening
                    only the focal layer while neighbours stay faint/blurred; '?' pulses on cue.
  s01_title         Standard TitleCard (silent 2.0 s).
  s02_g7_analogy    Thick block slides left and morphs into a stack of clear sheets; one sheet
                    pulls out to center; light rays pass through; purple highlighter sweeps and
                    sticks only to chosen shapes inside the sheet.
  s03_hs_prep       Badge hops to High school; BLUE fixative seeps inward stopping outline sag;
                    CREAM wax fills around/between cells; silver blade slices one thin section onto
                    a slide beside a thick-vs-thin overlap comparison.
  s04_hs_stains     PURPLE Nissl wash settles unevenly around nuclei revealing rows & layer border;
                    fades to reveal TEAL target dots; WHITE Y antibodies with GOLD dots drift in,
                    some bind TEAL, rinse washes unbound antibodies away leaving GOLD on targets.
  s05_hs_uses       Stained slide shrinks left; three schematic use-slides swap in one by one at
                    right (biopsy/pathologist, Gram stain/microbiologist, root tip/plant biologist).
  s06_col_readout   Badge hops to College; cell ticks, layer line, and shape highlight mark the
                    PURPLE slice; zoom into two fixed pairs of points beside AMBER 200 nm bar that
                    cross-fade into Gaussian optical blur discs (far = two blobs, close = one blob).
  s07_col_predict   TwoPanel comparison: blurred 'microscope view' seam vs sharp 'possible gap'
                    (20 nm = 1/10 of AMBER 200 nm bar), plus question_card.
  s08_pause         PredictPause holds both panels and the question card still for 4.5 s (no badge).
  s09_col_answer    '200 nm ÷ 20 nm = 10' builds term by term as ten 20 nm ticks fill the AMBER bar;
                    gap toggles to touching showing same blur; schematic electron microscope inset
                    resolves the 20 nm gap sharply.
  s10_grad_controls Badge hops to Graduate; 'No target' slide passes (pale, green check) then shows
                    unwanted GOLD smear (red warning); 'Known target' slide passes (GOLD, green
                    check) then loses GOLD (red warning).
  s11_grad_limits   TEAL target notch morphs under BLUE fixative tint so WHITE Y antibody misses;
                    'chick' target notch differs from 'made for mouse' antibody which misses; clears
                    to stained slice beside static 'one moment' clock.
  s12_grad_enabled  Stained slide at left; three schematic objects swap in one by one at right
                    (cell theory, neuron doctrine, cell origins).
  s13_close         Corner badge expands into full HopLadder at left filling all 4 rungs on cue;
                    thick block becomes thin slice showing PURPLE Nissl, then separate GOLD view.
  s14_end           Standard EndCard (silent 3.5 s).
"""
import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ film palette
PALE = "#C8D0D8"
PURPLE = "#A86FD9"
PINK = "#E57A9B"
BLUE = "#4A90E2"
CREAM = "#EDE2C8"
TEAL = "#3FB8C0"
WHITE_AB = "#F4F6F8"
GOLD = "#D4A843"
AMBER = "#F28C28"
GREEN = "#5CCB7A"
RED = "#E55353"
SLIDE_EDGE = "#8FA6B8"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ shared helpers
def level_badge(level_index):
    """Mini HopLadder in the top-left safe box (x -6.3..-3.6, y 1.7..3.5).
    Four rungs, simplest at bottom; Hex stands on the active rung laid in GOLD.
    Level name sits to the right in GOLD, bold, size 32.
    """
    x = -6.02
    half = 0.20
    y_bot = 1.92
    spacing = 0.36
    rung_ys = [y_bot + i * spacing for i in range(4)]
    top_y = rung_ys[-1] + 0.42
    bot_y = y_bot - 0.14

    rails = VGroup(
        Line([x - half, bot_y, 0], [x - half, top_y, 0], color=TEXT, stroke_width=3.5),
        Line([x + half, bot_y, 0], [x + half, top_y, 0], color=TEXT, stroke_width=3.5),
    )
    rungs = VGroup(*[
        Line([x - half, ry, 0], [x + half, ry, 0], color=TEXT, stroke_width=4.5)
        for ry in rung_ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line(
        [x - half * 0.85, rung_ys[level_index], 0],
        [x + half * 0.85, rung_ys[level_index], 0],
        color=GOLD,
        stroke_width=5.5,
    )
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.36)
    hx.move_to([x, rung_ys[level_index] + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    # Keep label right edge comfortably inside x = -3.6 if needed
    max_lab_w = 2.0
    if label.width > max_lab_w:
        label.scale(max_lab_w / label.width)
    label.move_to([x + half + 0.16, 2.52, 0], aligned_edge=LEFT)

    badge = VGroup(rails, rungs, gold_rung, hx, label)
    badge.x = x
    badge.rung_ys = rung_ys
    badge.gold_rung = gold_rung
    badge.hex = hx
    badge.label = label
    badge.level_index = level_index
    return badge


def badge_hop(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung, moving gold bar, swapping level name, and pulsing once."""
    x = badge.x
    ry = badge.rung_ys[new_level]
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    if new_label.width > 2.0:
        new_label.scale(2.0 / new_label.width)
    new_label.move_to([x + 0.20 + 0.16, 2.52, 0], aligned_edge=LEFT)

    badge.level_index = new_level
    old_label = badge.label
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to([x, ry + badge.hex.height / 2 + 0.03, 0]),
        badge.gold_rung.animate.move_to([x, ry, 0]),
        FadeOut(old_label, run_time=run_time * 0.4),
        run_time=run_time * 0.65,
    )
    badge.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    scene.play(FadeIn(new_label, run_time=0.22))
    scene.play(
        badge.animate.scale(1.10),
        run_time=0.16,
        rate_func=there_and_back,
    )


def make_glass_slide(width=6.6, height=0.34, stroke_w=3.0):
    """A thin schematic glass slide seen edge-on."""
    rect = RoundedRectangle(
        corner_radius=0.06,
        width=width,
        height=height,
        stroke_color=SLIDE_EDGE,
        stroke_width=stroke_w,
        fill_color=SLIDE_EDGE,
        fill_opacity=0.16,
    )
    return rect


def make_antibody(scale=1.0, has_gold=True):
    """Simple schematic Y-shaped antibody (WHITE_AB): Fab arms point DOWN toward target,
    Fc stem points UP with optional prominent GOLD visible signal dot at its tip.
    """
    stem = Line([0, -0.02, 0], [0, 0.22, 0], color=WHITE_AB, stroke_width=4.0)
    arm_l = Line([0, -0.02, 0], [-0.18, -0.22, 0], color=WHITE_AB, stroke_width=4.0)
    arm_r = Line([0, -0.02, 0], [0.18, -0.22, 0], color=WHITE_AB, stroke_width=4.0)
    y_shape = VGroup(stem, arm_l, arm_r)
    for m in y_shape:
        m.set_cap_style(CapStyleType.ROUND)
    if has_gold:
        halo = Circle(radius=0.18, stroke_width=0, fill_color=GOLD, fill_opacity=0.35).move_to([0, 0.27, 0])
        halo.layout_ok = True
        dot = Dot([0, 0.27, 0], radius=0.105, color=GOLD)
        dot.set_stroke(BG, 1.5)
        y_shape.add(halo, dot)
    y_shape.scale(scale)
    y_shape.layout_ok = True
    return y_shape


def make_blur_spot(center, radius=0.55, color=PURPLE, peak_opacity=0.45, layers=10):
    """Soft Gaussian-like optical blur spot built from concentric translucent discs."""
    c = np.array(center, dtype=float)
    g = VGroup()
    for i in range(layers, 0, -1):
        frac = i / layers
        # Gaussian falloff
        r = radius * frac
        op = peak_opacity * np.exp(-2.8 * (frac - 0.15) ** 2) / layers * 2.1
        d = Circle(radius=r, stroke_width=0, fill_color=color, fill_opacity=float(np.clip(op, 0.02, 0.35)))
        d.move_to(c)
        d.layout_ok = True
        g.add(d)
    return g


def make_soft_edge(x_pos, y_min, y_max, width=0.55, color=PURPLE, peak_opacity=0.55, layers=12):
    """Soft vertical optical blur band for a cell edge."""
    g = VGroup()
    h = y_max - y_min
    cy = (y_min + y_max) / 2
    for i in range(layers, 0, -1):
        frac = i / layers
        w = width * frac
        op = peak_opacity * np.exp(-2.6 * (frac - 0.1) ** 2) / layers * 2.4
        r = Rectangle(width=w, height=h, stroke_width=0, fill_color=color, fill_opacity=float(np.clip(op, 0.02, 0.35)))
        r.move_to([x_pos, cy, 0])
        r.layout_ok = True
        g.add(r)
    return g


def make_check_icon(center, size=0.45):
    """GREEN check mark inside a subtle circle."""
    c = np.array(center, dtype=float)
    ring = Circle(radius=size, stroke_color=GREEN, stroke_width=4, fill_color=GREEN, fill_opacity=0.14).move_to(c)
    tick = VMobject(color=GREEN, stroke_width=6)
    tick.set_points_as_corners([
        c + np.array([-size * 0.42, -size * 0.02, 0]),
        c + np.array([-size * 0.10, -size * 0.34, 0]),
        c + np.array([size * 0.44, size * 0.32, 0]),
    ])
    tick.set_cap_style(CapStyleType.ROUND)
    tick.joint_type = LineJointType.ROUND
    return VGroup(ring, tick)


def make_warn_icon(center, size=0.48):
    """RED warning triangle with '!'."""
    c = np.array(center, dtype=float)
    tri = RegularPolygon(n=3, radius=size, stroke_color=RED, stroke_width=4, fill_color=RED, fill_opacity=0.16).move_to(c)
    tri.joint_type = LineJointType.ROUND
    bang = T("!", size=32, color=RED, weight=BOLD).move_to(c + DOWN * 0.06)
    return VGroup(tri, bang)


def make_cell_block(center=(0, -0.1, 0), width=5.6, height=2.9, n_layers=5, seed=7):
    """Build a thick PALE tissue block with fixed cell outlines across depth layers."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    outer = RoundedRectangle(
        corner_radius=0.12,
        width=width,
        height=height,
        stroke_color=PALE,
        stroke_width=3,
        fill_color=PALE,
        fill_opacity=0.12,
    ).move_to(c)

    layers = []
    for li in range(n_layers):
        ly = c[1] - height / 2 + (li + 0.5) * (height / n_layers)
        layer_g = VGroup()
        n_cells = 7
        inner_w = width - 0.55
        for ci in range(n_cells):
            cx = c[0] - inner_w / 2 + (ci + 0.5) * (inner_w / n_cells) + rng.uniform(-0.08, 0.08)
            cy = ly + rng.uniform(-0.06, 0.06)
            rx = rng.uniform(0.24, 0.34)
            ry = rng.uniform(0.16, 0.23)
            cell = Ellipse(
                width=2 * rx,
                height=2 * ry,
                stroke_color=PALE,
                stroke_width=1.8,
                stroke_opacity=0.28,
                fill_color=PALE,
                fill_opacity=0.04,
            ).move_to([cx, cy, 0])
            nuc = Ellipse(
                width=rx * 0.65,
                height=ry * 0.65,
                stroke_color=PALE,
                stroke_width=1.2,
                stroke_opacity=0.20,
                fill_opacity=0.0,
            ).move_to([cx + rng.uniform(-0.04, 0.04), cy + rng.uniform(-0.03, 0.03), 0])
            layer_g.add(cell, nuc)
        layers.append(layer_g)
    return outer, layers


def make_thin_slice_cells(center=(0, 0.0, 0), width=6.0, height=2.2, seed=19):
    """Schematic partial cell profiles cut at different depths (varied sizes, slight overlap)."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    # Mix of large, medium, and small partial profiles in two loose rows
    profiles = []
    specs = [
        # (dx, dy, rx, ry, is_large)
        (-2.2, 0.55, 0.46, 0.34, True),
        (-1.1, 0.62, 0.28, 0.22, False),
        (0.0, 0.50, 0.48, 0.36, True),
        (1.15, 0.58, 0.32, 0.25, False),
        (2.15, 0.48, 0.44, 0.33, True),
        (-1.85, -0.48, 0.35, 0.26, False),
        (-0.65, -0.52, 0.50, 0.37, True),
        (0.55, -0.46, 0.30, 0.23, False),
        (1.55, -0.54, 0.46, 0.34, True),
        (2.35, -0.42, 0.25, 0.20, False),
        # A couple slight overlaps to look like a true cut slice
        (-1.35, 0.12, 0.24, 0.18, False),
        (0.92, -0.05, 0.22, 0.17, False),
    ]
    for dx, dy, rx, ry, is_large in specs:
        px, py = c[0] + dx, c[1] + dy
        cell = Ellipse(
            width=2 * rx,
            height=2 * ry,
            stroke_color=PALE,
            stroke_width=2.0,
            stroke_opacity=0.65,
            fill_color=PALE,
            fill_opacity=0.07,
        ).move_to([px, py, 0])
        nuc = Ellipse(
            width=rx * 0.62,
            height=ry * 0.62,
            stroke_color=PALE,
            stroke_width=1.4,
            stroke_opacity=0.45,
            fill_color=BG,
            fill_opacity=0.0,
        ).move_to([px + rng.uniform(-0.04, 0.04), py + rng.uniform(-0.03, 0.03), 0])
        profiles.append((cell, nuc, is_large, np.array([px, py, 0]), rx, ry))
    return profiles


def make_predict_panels():
    """Shared TwoPanel builder for S07ColPredict, S08Pause, and S09ColAnswer."""
    tp = TwoPanel(
        "microscope view",
        "possible gap",
        colors=(PURPLE, AMBER),
        top=1.55,
        bottom=-2.05,
        gap=0.45,
        width=12.4,
        size=30,
    )
    lc, lw, lh = tp.area("left")
    rc, rw, rh = tp.area("right")

    # Left panel: two PURPLE cell edges blurred together into one soft seam
    left_group = VGroup()
    l_cell_a = RoundedRectangle(corner_radius=0.14, width=1.8, height=1.8, stroke_width=0, fill_color=PURPLE, fill_opacity=0.22).move_to(lc + LEFT * 0.92)
    l_cell_b = RoundedRectangle(corner_radius=0.14, width=1.8, height=1.8, stroke_width=0, fill_color=PURPLE, fill_opacity=0.22).move_to(lc + RIGHT * 0.92)
    blur_seam = make_soft_edge(lc[0], lc[1] - 0.95, lc[1] + 0.95, width=0.95, color=PURPLE, peak_opacity=0.80, layers=14)
    left_group.add(l_cell_a, l_cell_b, blur_seam)

    # Right panel: sharp edges with 20 nm gap = 1/10 of AMBER 200 nm bar
    BAR_LEN = 2.4
    GAP = BAR_LEN / 10.0  # exactly 0.24 scene units (1/10 of 200 nm bar)
    edge_h = 1.28
    edge_y = rc[1] + 0.08
    r_left = RoundedRectangle(
        corner_radius=0.10,
        width=1.7,
        height=edge_h,
        stroke_color=PURPLE,
        stroke_width=3.2,
        fill_color=PURPLE,
        fill_opacity=0.20,
    ).move_to([rc[0] - GAP / 2 - 0.85, edge_y, 0])
    r_right = RoundedRectangle(
        corner_radius=0.10,
        width=1.7,
        height=edge_h,
        stroke_color=PURPLE,
        stroke_width=3.2,
        fill_color=PURPLE,
        fill_opacity=0.20,
    ).move_to([rc[0] + GAP / 2 + 0.85, edge_y, 0])

    # Gap callout bracket above gap, well below panel heading
    gap_y = edge_y + edge_h / 2 + 0.12
    gap_tick_l = Line([rc[0] - GAP / 2, edge_y + edge_h / 2 + 0.03, 0], [rc[0] - GAP / 2, gap_y, 0], color=TEXT, stroke_width=2.5)
    gap_tick_r = Line([rc[0] + GAP / 2, edge_y + edge_h / 2 + 0.03, 0], [rc[0] + GAP / 2, gap_y, 0], color=TEXT, stroke_width=2.5)
    gap_lab = M("20 nm gap", size=22, color=TEXT).move_to([rc[0], gap_y + 0.20, 0])

    # AMBER 200 nm scale bar below the edges, safely inside the panel bottom
    bar_y = edge_y - edge_h / 2 - 0.30
    bar_line = Line([rc[0] - BAR_LEN / 2, bar_y, 0], [rc[0] + BAR_LEN / 2, bar_y, 0], color=AMBER, stroke_width=6)
    bar_cap_l = Line([rc[0] - BAR_LEN / 2, bar_y - 0.11, 0], [rc[0] - BAR_LEN / 2, bar_y + 0.11, 0], color=AMBER, stroke_width=4)
    bar_cap_r = Line([rc[0] + BAR_LEN / 2, bar_y - 0.11, 0], [rc[0] + BAR_LEN / 2, bar_y + 0.11, 0], color=AMBER, stroke_width=4)
    bar_lab = M("about 200 nm", size=22, color=AMBER).next_to(bar_line, DOWN, buff=0.20)

    right_group = VGroup(r_left, r_right, gap_tick_l, gap_tick_r, gap_lab, bar_line, bar_cap_l, bar_cap_r, bar_lab)
    return tp, left_group, right_group, {
        "rc": rc,
        "lc": lc,
        "r_left": r_left,
        "r_right": r_right,
        "gap_lab": gap_lab,
        "gap_ticks": VGroup(gap_tick_l, gap_tick_r),
        "bar_line": bar_line,
        "bar_y": bar_y,
        "bar_len": BAR_LEN,
        "gap": GAP,
    }


# ------------------------------------------------------------------ S00 Hook (no level badge)
class S00G7Hook(SpokenScene):
    def construct(self):
        # Microscope objective lens frame at top
        lens_body = Rectangle(width=2.6, height=0.85, stroke_color=SLIDE_EDGE, stroke_width=3, fill_color=SLIDE_EDGE, fill_opacity=0.18).move_to([0, 2.55, 0])
        lens_tip = Polygon(
            [-1.3, 2.125, 0], [1.3, 2.125, 0], [0.75, 1.55, 0], [-0.75, 1.55, 0],
            stroke_color=SLIDE_EDGE, stroke_width=3, fill_color=SLIDE_EDGE, fill_opacity=0.22,
        )
        lens_glass = Arc(radius=0.82, start_angle=-PI * 0.72, angle=PI * 0.44, arc_center=[0, 2.25, 0], stroke_color=TEAL, stroke_width=3.5)
        scope = VGroup(lens_body, lens_tip, lens_glass)

        # Glass slide below the block
        slide = make_glass_slide(width=8.2, height=0.38).move_to([0, -2.05, 0])

        # Thick PALE tissue block filling >= 60% of frame height together with scope + slide
        block_outer, layers = make_cell_block(center=(0, -0.35, 0), width=5.8, height=3.0, n_layers=5, seed=7)

        # Light rays entering from below, scattering faintly inside the thick block
        rays = VGroup(*[
            Arrow([x, -3.05, 0], [x, -2.28, 0], buff=0, stroke_width=3, color=CREAM, max_tip_length_to_length_ratio=0.18)
            for x in (-2.0, -1.0, 0.0, 1.0, 2.0)
        ])
        dim_cone = Polygon(
            [-2.2, -1.86, 0], [2.2, -1.86, 0], [0.75, 1.55, 0], [-0.75, 1.55, 0],
            stroke_width=0, fill_color=CREAM, fill_opacity=0.05,
        )
        dim_cone.layout_ok = True

        # Focus plane tracker sweeps down through the 5 fixed layers (starts inside top layer, not like a lid)
        layer_ys = [-0.35 - 1.5 + (i + 0.5) * 0.6 for i in range(5)]
        focus_y = ValueTracker(layer_ys[3] + 0.15)

        focal_line = always_redraw(
            lambda: DashedLine(
                [-3.25, focus_y.get_value(), 0],
                [3.25, focus_y.get_value(), 0],
                color=GOLD,
                stroke_width=2.5,
                dash_length=0.16,
            ).set_opacity(0.65)
        )
        focal_band = always_redraw(
            lambda: Rectangle(
                width=5.8,
                height=0.52,
                stroke_width=0,
                fill_color=GOLD,
                fill_opacity=0.09,
            ).move_to([0, focus_y.get_value(), 0])
        )
        focal_band.layout_ok = True
        focal_line.layout_ok = True

        # Updaters sharpen only the layer near the focal plane; all cells stay fixed
        for li, ly in enumerate(layer_ys):
            def make_updater(target_y):
                def _upd(mob):
                    dist = abs(focus_y.get_value() - target_y)
                    sharp = float(np.clip(1.0 - dist / 0.65, 0.0, 1.0))
                    cell_op = 0.20 + 0.68 * sharp
                    nuc_op = 0.14 + 0.50 * sharp
                    sw = 1.4 + 2.0 * sharp
                    for idx, sub in enumerate(mob):
                        if idx % 2 == 0:
                            sub.set_stroke(opacity=cell_op, width=sw)
                        else:
                            sub.set_stroke(opacity=nuc_op, width=max(1.0, sw * 0.65))
                return _upd
            layers[li].add_updater(make_updater(ly))

        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(dim_cone, scope, slide, block_outer, *layers, rays, focal_band, focal_line, tag)

        # Fade in Grade 7 badge and immediately begin gentle focus sweep inside the block
        self.play(
            FadeIn(badge, run_time=0.45),
            focus_y.animate.set_value(layer_ys[3] - 0.15),
            run_time=1.4,
            rate_func=smooth,
        )

        # Smoothly sweep focus down through the thick block while narrator describes it
        self.at("too thick")
        self.play(focus_y.animate.set_value(layer_ys[2]), run_time=2.4, rate_func=smooth)
        self.at("nearly clear")
        self.play(focus_y.animate.set_value(layer_ys[0]), run_time=2.4, rate_func=smooth)

        # Question mark chip pulses beside the block on the hook question
        self.at("how can scientists see")
        q_box = RoundedRectangle(
            corner_radius=0.18,
            width=1.25,
            height=1.25,
            stroke_color=GOLD,
            stroke_width=4,
            fill_color=GOLD,
            fill_opacity=0.18,
        ).move_to([4.15, -0.2, 0])
        q_mark = T("?", size=56, color=GOLD, weight=BOLD).move_to(q_box)
        q_chip = VGroup(q_box, q_mark)
        self.play(FadeIn(q_chip, scale=0.8), run_time=0.4)
        self.play(q_chip.animate.scale(1.16), rate_func=there_and_back, run_time=0.55)
        self.play(q_chip.animate.scale(1.10), rate_func=there_and_back, run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S01 Title Card
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Histology and Tissue Stains, From Contrast to Controls"


# ------------------------------------------------------------------ S02 Grade 7 Analogy
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")

        # Start with the thick PALE block centered
        block_outer, layers = make_cell_block(center=(0, -0.25, 0), width=4.8, height=2.6, n_layers=5, seed=7)
        self.add(badge, tag, block_outer, *layers)

        # Build the target stack of clear sheets at left
        sheet_w, sheet_h = 3.1, 2.2
        stack_center = np.array([-3.25, -0.45, 0])
        sheets = VGroup()
        sheet_offsets = [(-0.28, -0.32), (-0.17, -0.19), (-0.06, -0.06), (0.05, 0.07), (0.16, 0.20), (0.27, 0.33)]
        for dx, dy in sheet_offsets:
            s_rect = RoundedRectangle(
                corner_radius=0.08,
                width=sheet_w,
                height=sheet_h,
                stroke_color=PALE,
                stroke_width=2.2,
                fill_color=PALE,
                fill_opacity=0.09,
            ).move_to(stack_center + np.array([dx, dy, 0]))
            sheets.add(s_rect)

        self.at("histology")
        hist_label = T("histology", size=34, color=TEXT, weight=BOLD).move_to([1.2, 2.35, 0])
        self.play(
            ReplacementTransform(VGroup(block_outer, *layers), sheets),
            FadeIn(hist_label, shift=DOWN * 0.12),
            run_time=1.1,
        )

        # Pull one thin clear sheet out to center-right
        self.at("pulling one clear sheet")
        pull_sheet_pos = np.array([2.25, -0.45, 0])
        top_sheet = sheets[-1]
        active_sheet = RoundedRectangle(
            corner_radius=0.10,
            width=4.4,
            height=3.0,
            stroke_color=PALE,
            stroke_width=3,
            fill_color=PALE,
            fill_opacity=0.08,
        ).move_to(pull_sheet_pos)

        # Round cell-part shapes inside the sheet (unstained initially)
        rng = np.random.default_rng(11)
        part_specs = [
            (-1.25, 0.65, 0.34, True),
            (-0.15, 0.72, 0.24, False),
            (0.95, 0.55, 0.38, True),
            (-0.85, -0.45, 0.40, True),
            (0.35, -0.35, 0.28, True),
            (1.30, -0.58, 0.22, False),
            (0.05, 0.12, 0.20, False),
        ]
        parts = VGroup()
        part_chosen = []
        for dx, dy, rad, chosen in part_specs:
            p = Circle(
                radius=rad,
                stroke_color=PALE,
                stroke_width=2.0,
                stroke_opacity=0.45,
                fill_color=PALE,
                fill_opacity=0.06,
            ).move_to(pull_sheet_pos + np.array([dx, dy, 0]))
            parts.add(p)
            part_chosen.append(chosen)

        self.play(
            top_sheet.animate.move_to(pull_sheet_pos).stretch_to_fit_width(4.4).stretch_to_fit_height(3.0),
            FadeIn(parts),
            run_time=1.0,
        )
        # Swap out top_sheet for clean active_sheet handle
        self.remove(top_sheet)
        self.add(active_sheet)

        # Highlighter sweep glides across sheet; PURPLE sticks only to chosen shapes
        self.at("highlighting chosen parts")
        sweep_x = ValueTracker(pull_sheet_pos[0] - 2.3)
        bar = always_redraw(
            lambda: Rectangle(
                width=0.38,
                height=3.1,
                stroke_width=0,
                fill_color=PURPLE,
                fill_opacity=0.30,
            ).move_to([sweep_x.get_value(), pull_sheet_pos[1], 0])
        )
        bar.layout_ok = True
        self.add(bar)

        for p, chosen in zip(parts, part_chosen):
            if chosen:
                def mk_stain(px):
                    def _u(mob):
                        if sweep_x.get_value() >= px - 0.1:
                            t = float(np.clip((sweep_x.get_value() - (px - 0.1)) / 0.35, 0.0, 1.0))
                            mob.set_fill(PURPLE, opacity=0.06 + 0.62 * t)
                            mob.set_stroke(PURPLE, opacity=0.45 + 0.55 * t, width=2.0 + 1.5 * t)
                    return _u
                p.add_updater(mk_stain(p.get_center()[0]))

        self.play(sweep_x.animate.set_value(pull_sheet_pos[0] + 2.35), run_time=1.6, rate_func=linear)
        self.play(FadeOut(bar), run_time=0.25)

        # Clear light rays pass through the thin sheet (start above bottom label)
        self.at("lets light through")
        rays = VGroup(*[
            Arrow(
                [pull_sheet_pos[0] + dx, -2.02, 0],
                [pull_sheet_pos[0] + dx, 1.55, 0],
                buff=0,
                color=CREAM,
                stroke_width=2.8,
                stroke_opacity=0.65,
                max_tip_length_to_length_ratio=0.09,
            )
            for dx in (-1.45, -0.5, 0.5, 1.45)
        ])
        for r in rays:
            r.layout_ok = True
            r.set_z_index(-2)
        self.play(LaggedStart(*[GrowArrow(r) for r in rays], lag_ratio=0.12), run_time=1.1)

        # Sharpen purple shapes and add "parts stand out" label cleanly below rays
        self.at("so they stand out")
        out_label = T("parts stand out", size=32, color=PURPLE, weight=BOLD).move_to([pull_sheet_pos[0], -2.52, 0])
        self.play(
            *[p.animate.set_fill(PURPLE, opacity=0.88).set_stroke(TEXT, width=2.6, opacity=0.95) for p, c in zip(parts, part_chosen) if c],
            FadeIn(out_label, shift=UP * 0.12),
            run_time=0.85,
        )
        self.finish()


# ------------------------------------------------------------------ S03 High school Prep
class S03HsPrep(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")

        # Soft sagging tissue block at center
        center = np.array([0.0, -0.25, 0])
        bw, bh = 5.0, 2.7
        outer = RoundedRectangle(
            corner_radius=0.18,
            width=bw,
            height=bh,
            stroke_color=PALE,
            stroke_width=3,
            fill_color=PALE,
            fill_opacity=0.12,
        ).move_to(center)

        rng = np.random.default_rng(13)
        cells = VGroup()
        base_positions = []
        for row in range(3):
            for col in range(5):
                cx = center[0] - 1.9 + col * 0.95 + rng.uniform(-0.1, 0.1)
                cy = center[1] - 0.8 + row * 0.8 + rng.uniform(-0.08, 0.08)
                rx = rng.uniform(0.28, 0.36)
                ry = rng.uniform(0.20, 0.26)
                el = Ellipse(
                    width=2 * rx, height=2 * ry,
                    stroke_color=PALE, stroke_width=2.0, stroke_opacity=0.6,
                    fill_color=PALE, fill_opacity=0.05,
                ).move_to([cx, cy, 0])
                cells.add(el)
                base_positions.append((np.array([cx, cy, 0]), rx, ry))

        # Slight sag while soft (clearly visible droop + slight flatten; stops once fixed)
        sag_t = ValueTracker(0.0)
        sag_amp = ValueTracker(1.0)
        for idx, (el, (bp, rx, ry)) in enumerate(zip(cells, base_positions)):
            phase = idx * 0.55
            def mk_sag(b, ph, h0):
                def _u(mob):
                    a = sag_amp.get_value()
                    wave = 0.5 + 0.5 * np.sin(sag_t.get_value() * 2.6 + ph)
                    dy = -0.14 * a * wave
                    mob.stretch_to_fit_height(h0 * (1.0 - 0.16 * a * wave))
                    mob.move_to(b + np.array([0, dy, 0]))
                return _u
            el.add_updater(mk_sag(bp, phase, 2 * ry))

        self.add(badge, tag, outer, cells)

        # Hop to High school on exact cue "how do you"
        self.at("how do you")
        badge_hop(self, badge, 1, run_time=0.6)
        self.play(sag_t.animate.set_value(2.4), run_time=1.8, rate_func=linear)

        # Chemical fixative seeps inward from all four outer edges through the cells
        self.at("chemical fixative")
        fix_depth = ValueTracker(0.0)
        fix_label = T("fixative", size=32, color=BLUE, weight=BOLD).move_to([0.0, 1.55, 0])

        # Translucent BLUE seepage front advancing from the edges toward the center
        def _fix_fill():
            d = float(np.clip(fix_depth.get_value(), 0.0, 1.0))
            t = max(0.02, 0.5 * d)
            g = VGroup()
            # Top, bottom, left, right inward-sweeping bands meeting smoothly at center
            top_b = Rectangle(width=bw, height=bh * t, stroke_width=0, fill_color=BLUE, fill_opacity=0.28).move_to([center[0], center[1] + bh / 2 - bh * t / 2, 0])
            bot_b = Rectangle(width=bw, height=bh * t, stroke_width=0, fill_color=BLUE, fill_opacity=0.28).move_to([center[0], center[1] - bh / 2 + bh * t / 2, 0])
            inner_h = max(0.01, bh * (1.0 - 2 * t))
            left_b = Rectangle(width=bw * t, height=inner_h, stroke_width=0, fill_color=BLUE, fill_opacity=0.28).move_to([center[0] - bw / 2 + bw * t / 2, center[1], 0])
            right_b = Rectangle(width=bw * t, height=inner_h, stroke_width=0, fill_color=BLUE, fill_opacity=0.28).move_to([center[0] + bw / 2 - bw * t / 2, center[1], 0])
            if d < 0.99:
                front = Rectangle(width=max(0.05, bw * (1.0 - d)), height=max(0.05, bh * (1.0 - d)), stroke_color=BLUE, stroke_width=2.5, stroke_opacity=0.75 * (1.0 - 0.5 * d), fill_opacity=0.0).move_to(center)
                front.layout_ok = True
                g.add(front)
            for m in (top_b, bot_b, left_b, right_b):
                m.layout_ok = True
                g.add(m)
            g.layout_ok = True
            return g

        fix_wash = always_redraw(_fix_fill)
        self.add(fix_wash)
        # Re-add cells on top so outlines stay visible inside the blue seepage
        self.remove(cells)
        self.add(cells)
        self.play(
            FadeIn(fix_label, shift=DOWN * 0.1),
            fix_depth.animate.set_value(1.0),
            sag_amp.animate.set_value(0.0),
            sag_t.animate.set_value(3.2),
            run_time=3.2,
            rate_func=smooth,
        )
        # Outlines firm up and clear sag updaters so cells move cleanly with the block later
        for c, (bp, rx, ry) in zip(cells, base_positions):
            c.clear_updaters()
        self.play(
            outer.animate.set_stroke(BLUE, width=3.8),
            *[c.animate.set_stroke(PALE, opacity=0.95, width=2.8).stretch_to_fit_height(2 * ry).move_to(bp) for c, (bp, rx, ry) in zip(cells, base_positions)],
            run_time=0.9,
        )

        # Wax soaks through and hardens (solid pale CREAM filling between and around every cell)
        self.at("wax soaks through")
        wax_label = T("wax", size=32, color=CREAM, weight=BOLD).move_to([0.0, 1.55, 0])
        wax_bg = RoundedRectangle(
            corner_radius=0.14,
            width=bw,
            height=bh,
            stroke_color=CREAM,
            stroke_width=4,
            fill_color=CREAM,
            fill_opacity=0.0,
        ).move_to(center)
        wax_bg.layout_ok = True
        self.add(wax_bg)
        self.remove(cells)
        self.add(cells)
        self.play(FadeOut(fix_label, run_time=0.25), FadeOut(fix_wash, run_time=0.55))
        self.play(
            FadeIn(wax_label, run_time=0.35),
            wax_bg.animate.set_fill(CREAM, opacity=0.58),
            outer.animate.set_stroke(CREAM, width=4.0),
            *[c.animate.set_fill(BG, opacity=0.55).set_stroke(PALE, opacity=0.95, width=2.4) for c in cells],
            run_time=1.8,
        )

        # Fade out wax label cleanly BEFORE blade appears (no ghosting, no collision)
        self.at("a blade can cut")
        self.play(FadeOut(wax_label, run_time=0.2))
        cut_x = center[0] + bw / 2 - 0.55
        blade = VGroup(
            Polygon(
                [-0.14, 0.45, 0], [0.14, 0.45, 0], [0.0, -0.42, 0],
                stroke_color=TEXT, stroke_width=2.0, fill_color=SLIDE_EDGE, fill_opacity=0.95,
            ),
            Rectangle(width=0.34, height=0.28, stroke_color=TEXT, stroke_width=1.8, fill_color=PALE, fill_opacity=0.85).move_to([0, 0.58, 0]),
        )
        blade.move_to([cut_x, center[1] + bh / 2 + 0.55, 0])
        blade.layout_ok = True
        cut_line = DashedLine([cut_x, center[1] + bh / 2, 0], [cut_x, center[1] - bh / 2, 0], color=TEXT, stroke_width=2.5, dash_length=0.14)
        cut_line.layout_ok = True
        self.add(blade)
        self.play(
            blade.animate.move_to([cut_x, center[1] - bh / 2 - 0.45, 0]),
            Create(cut_line),
            run_time=1.0,
            rate_func=smooth,
        )
        # Peel a thin vertical slice strip off the right edge and carry it onto the glass slide
        strip_bg = RoundedRectangle(
            corner_radius=0.04, width=0.52, height=bh,
            stroke_color=CREAM, stroke_width=3.0, fill_color=CREAM, fill_opacity=0.50,
        ).move_to([cut_x + 0.28, center[1], 0])
        strip_cells = VGroup(*[
            Ellipse(width=0.32, height=0.24, stroke_color=PALE, stroke_width=2.0, fill_color=BG, fill_opacity=0.55)
            .move_to([cut_x + 0.28, center[1] + dy, 0])
            for dy in (-0.8, 0.0, 0.78)
        ])
        strip = VGroup(strip_bg, strip_cells)
        self.play(FadeOut(blade, run_time=0.2), FadeOut(cut_line, run_time=0.2), FadeIn(strip, run_time=0.2))
        self.play(strip.animate.shift(RIGHT * 0.9 + UP * 0.25).rotate(-PI / 2), run_time=0.55, rate_func=smooth)

        # Slide comparison: dense overlapping thick block (left) vs few partial cut profiles (right)
        slice_slide = make_glass_slide(width=4.6, height=0.32).move_to([3.3, -1.65, 0])
        slice_box = RoundedRectangle(
            corner_radius=0.06,
            width=4.0,
            height=1.9,
            stroke_color=PALE,
            stroke_width=2.5,
            fill_color=PALE,
            fill_opacity=0.10,
        ).move_to([3.3, -0.50, 0])

        # Left thick block: add extra back-layer overlapping cell outlines so stacking/overlap is unmistakable
        rng_back = np.random.default_rng(31)
        back_cells = VGroup()
        for row in range(3):
            for col in range(4):
                cx = center[0] - 1.45 + col * 0.96 + rng_back.uniform(-0.18, 0.18)
                cy = center[1] - 0.62 + row * 0.66 + rng_back.uniform(-0.14, 0.14)
                el = Ellipse(
                    width=rng_back.uniform(0.68, 0.88),
                    height=rng_back.uniform(0.48, 0.64),
                    stroke_color=PALE, stroke_width=1.8, stroke_opacity=0.52,
                    fill_color=BG, fill_opacity=0.30,
                ).move_to([cx, cy, 0])
                back_cells.add(el)

        # Right thin slice: only 6 varied partial cut profiles (grazing cuts without nuclei, cut edge sliver, 1 slight overlap)
        sc = np.array([3.3, -0.50, 0])
        slice_cells = VGroup(
            # Large cut with off-center nucleus
            Ellipse(width=0.92, height=0.66, stroke_color=PALE, stroke_width=2.4, fill_color=PALE, fill_opacity=0.08).move_to(sc + np.array([-1.05, 0.35, 0])),
            Ellipse(width=0.34, height=0.24, stroke_color=PALE, stroke_width=1.6, fill_opacity=0.0).move_to(sc + np.array([-1.14, 0.39, 0])),
            # Slightly overlapping neighbor cut (no nucleus visible at this depth)
            Ellipse(width=0.58, height=0.40, stroke_color=PALE, stroke_width=2.2, fill_color=PALE, fill_opacity=0.06).move_to(sc + np.array([-0.52, 0.12, 0])),
            # Small grazing cut (no nucleus)
            Ellipse(width=0.42, height=0.28, stroke_color=PALE, stroke_width=2.0, fill_color=PALE, fill_opacity=0.06).move_to(sc + np.array([0.35, -0.42, 0])),
            # Medium cut with partial nucleus
            Ellipse(width=0.72, height=0.52, stroke_color=PALE, stroke_width=2.3, fill_color=PALE, fill_opacity=0.08).move_to(sc + np.array([0.95, 0.32, 0])),
            Ellipse(width=0.24, height=0.18, stroke_color=PALE, stroke_width=1.5, fill_opacity=0.0).move_to(sc + np.array([1.05, 0.36, 0])),
            # Tiny clipped arc flush with the bottom edge of the slice
            Arc(radius=0.36, start_angle=0.0, angle=PI, arc_center=sc + np.array([-1.25, -0.95, 0]), stroke_color=PALE, stroke_width=2.2),
            # Small round grazing profile near right edge
            Ellipse(width=0.34, height=0.26, stroke_color=PALE, stroke_width=2.0, fill_color=PALE, fill_opacity=0.06).move_to(sc + np.array([1.42, -0.35, 0])),
        )

        block_group = VGroup(outer, wax_bg, back_cells, cells)
        self.play(
            block_group.animate.scale(0.68).move_to([-3.2, -0.50, 0]),
            ReplacementTransform(strip, slice_box),
            FadeIn(slice_slide),
            FadeIn(slice_cells, shift=RIGHT * 0.2),
            run_time=1.0,
        )

        self.at("fewer overlapping cells")
        lbl_thick = T("thick block", size=26, color=PALE, weight=BOLD).next_to(block_group, DOWN, buff=0.28)
        lbl_thin = T("thin slice", size=26, color=TEAL, weight=BOLD).next_to(slice_slide, DOWN, buff=0.22)
        self.play(FadeIn(lbl_thick), FadeIn(lbl_thin), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S04 High school Stains
class S04HsStains(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        slide = make_glass_slide(width=8.2, height=0.38).move_to([0, -1.95, 0])
        slice_frame = RoundedRectangle(
            corner_radius=0.08,
            width=7.4,
            height=3.0,
            stroke_color=PALE,
            stroke_width=2.8,
            fill_color=PALE,
            fill_opacity=0.08,
        ).move_to([0, -0.25, 0])

        profiles = make_thin_slice_cells(center=(0, -0.25, 0), width=7.0, height=2.6, seed=19)
        cell_mobs = VGroup(*[VGroup(c, n) for c, n, _lg, _p, _rx, _ry in profiles])

        self.add(badge, tag, slide, slice_frame, cell_mobs)

        # Nissl stain sweeps across (transcript writes "nistle")
        self.at("nistle")
        sweep_x = ValueTracker(-3.9)
        wash = always_redraw(
            lambda: Rectangle(
                width=0.55, height=3.1, stroke_width=0, fill_color=PURPLE, fill_opacity=0.28
            ).move_to([sweep_x.get_value(), -0.25, 0])
        )
        wash.layout_ok = True
        self.add(wash)

        # Uneven RNA-rich PURPLE staining around nuclei (asymmetric clumps, never uniform rings)
        nissl_blobs = VGroup()
        rng_n = np.random.default_rng(42)
        for idx, (cell, nuc, is_large, pos, rx, ry) in enumerate(profiles):
            blob_group = VGroup()
            if is_large:
                # 3 asymmetric darker RNA-rich clumps hugging sides/base of the nucleus
                for dx_f, dy_f, wf, hf, op in [
                    (-0.34, -0.12, 1.05, 0.85, 0.84),
                    (0.32, 0.10, 0.90, 0.72, 0.74),
                    (0.06, -0.32, 1.12, 0.58, 0.78),
                ]:
                    cl = Ellipse(
                        width=rx * wf,
                        height=ry * hf,
                        stroke_width=0,
                        fill_color=PURPLE,
                        fill_opacity=0.0,
                    ).rotate(rng_n.uniform(-0.4, 0.4)).move_to(pos + np.array([rx * dx_f, ry * dy_f, 0]))
                    cl.target_op = op
                    cl.px = pos[0]
                    cl.layout_ok = True
                    blob_group.add(cl)
            elif idx % 2 == 0:
                # Lighter off-center RNA patches in medium cells
                for dx_f, dy_f, wf, hf, op in [
                    (-0.26, -0.08, 0.82, 0.68, 0.46),
                    (0.22, 0.12, 0.64, 0.52, 0.34),
                ]:
                    cl = Ellipse(
                        width=rx * wf,
                        height=ry * hf,
                        stroke_width=0,
                        fill_color=PURPLE,
                        fill_opacity=0.0,
                    ).rotate(rng_n.uniform(-0.5, 0.5)).move_to(pos + np.array([rx * dx_f, ry * dy_f, 0]))
                    cl.target_op = op
                    cl.px = pos[0]
                    cl.layout_ok = True
                    blob_group.add(cl)
            else:
                # Small cell: faint uneven wisp + subtle purple tint inside the small nucleus
                cl = Ellipse(
                    width=rx * 0.78,
                    height=ry * 0.56,
                    stroke_width=0,
                    fill_color=PURPLE,
                    fill_opacity=0.0,
                ).rotate(rng_n.uniform(-0.4, 0.4)).move_to(pos + np.array([rx * 0.24, -ry * 0.14, 0]))
                cl.target_op = 0.24
                cl.px = pos[0]
                cl.layout_ok = True
                nuc_tint = Ellipse(
                    width=rx * 0.56,
                    height=ry * 0.56,
                    stroke_width=0,
                    fill_color=PURPLE,
                    fill_opacity=0.0,
                ).move_to(nuc.get_center())
                nuc_tint.target_op = 0.28
                nuc_tint.px = pos[0]
                nuc_tint.layout_ok = True
                blob_group.add(cl, nuc_tint)
            blob_group.layout_ok = True
            nissl_blobs.add(blob_group)

        self.add(nissl_blobs)
        # Keep nuclei crisp on top
        for c, n, _lg, _p, _rx, _ry in profiles:
            self.remove(n)
            self.add(n)

        for bg in nissl_blobs:
            for pb in bg:
                def mk_n(px, top_op):
                    def _u(mob):
                        if sweep_x.get_value() >= px - 0.15:
                            t = float(np.clip((sweep_x.get_value() - (px - 0.15)) / 0.45, 0.0, 1.0))
                            mob.set_fill(PURPLE, opacity=top_op * t)
                    return _u
                pb.add_updater(mk_n(pb.px, pb.target_op))

        nissl_label = T("Nissl stain", size=32, color=PURPLE, weight=BOLD).move_to([0, 1.75, 0])
        self.play(
            FadeIn(nissl_label, shift=DOWN * 0.1),
            sweep_x.animate.set_value(4.0),
            run_time=2.5,
            rate_func=linear,
        )
        self.play(FadeOut(wash), run_time=0.25)

        # Highlight layer border weaving cleanly between cell rows (never cutting a cell body)
        self.at("marking cell bodies")
        cy = -0.25
        border_pts = [
            [-3.45, cy + 0.00, 0],
            [-2.30, cy + 0.00, 0],
            [-1.75, cy - 0.10, 0],
            [-1.35, cy - 0.16, 0],
            [-0.92, cy - 0.06, 0],
            [0.00, cy + 0.00, 0],
            [0.55, cy + 0.16, 0],
            [0.92, cy + 0.22, 0],
            [1.35, cy + 0.14, 0],
            [1.85, cy + 0.02, 0],
            [3.45, cy + 0.00, 0],
        ]
        layer_curve = VMobject(color=PURPLE, stroke_width=3.2)
        layer_curve.set_points_smoothly(border_pts)
        layer_line = DashedVMobject(layer_curve, num_dashes=26, dashed_ratio=0.55)
        layer_line.layout_ok = True
        self.play(Create(layer_line), run_time=1.0)

        # Clear Nissl stain, switch to immunostaining with TEAL target dots
        self.at("to find one protein")
        for bg in nissl_blobs:
            for pb in bg:
                pb.clear_updaters()
        self.play(
            FadeOut(nissl_blobs),
            FadeOut(layer_line),
            FadeOut(nissl_label),
            run_time=0.8,
        )

        # TEAL target dots inside a small subset of cells (4 cells)
        target_indices = [0, 2, 6, 8]
        target_dots = VGroup()
        target_positions = []
        for ti in target_indices:
            pos = profiles[ti][3]
            d = Dot(pos + np.array([0.08, 0.02, 0]), radius=0.11, color=TEAL)
            d.set_stroke(BG, 1.5)
            d.layout_ok = True
            target_dots.add(d)
            target_positions.append(d.get_center())

        self.play(LaggedStart(*[GrowFromCenter(d) for d in target_dots], lag_ratio=0.15), run_time=0.9)

        # Immunostaining: WHITE Y antibodies (Fab arms DOWN) with prominent GOLD dots drift in
        self.at("immunostaining")
        immuno_label = T("immunostaining", size=32, color=GOLD, weight=BOLD).move_to([0, 2.28, 0])
        bound_abs = VGroup()
        for tp in target_positions:
            ab = make_antibody(scale=0.85, has_gold=True)
            ab.move_to(tp + UP * 1.45 + LEFT * 0.12)
            # Y-arms bottom at -0.22*0.85 = -0.19; placing at tp + UP*0.21 puts arms right on TEAL dot
            ab.target_pos = tp + UP * 0.21
            bound_abs.add(ab)

        free_specs = [
            np.array([-2.8, 0.9, 0]),
            np.array([-1.05, 0.15, 0]),
            np.array([1.2, 0.95, 0]),
            np.array([2.6, 0.2, 0]),
            np.array([-0.15, -1.0, 0]),
        ]
        free_abs = VGroup()
        for fp in free_specs:
            ab = make_antibody(scale=0.85, has_gold=True)
            ab.move_to([fp[0], min(fp[1] + 1.0, 1.65), 0])
            ab.target_pos = fp
            free_abs.add(ab)

        # Attach 'antibody' label with a short leader line directly to the rightmost bound antibody
        anchor_tp = target_positions[-1] + UP * 0.38
        ab_tag = T("antibody", size=24, color=WHITE_AB).move_to([2.95, 1.68, 0])
        ab_leader = Line(ab_tag.get_bottom() + DOWN * 0.04, anchor_tp + RIGHT * 0.12, color=WHITE_AB, stroke_width=2.0)
        ab_leader.layout_ok = True
        self.play(
            FadeIn(immuno_label, shift=DOWN * 0.1),
            *[ab.animate.move_to(ab.target_pos) for ab in bound_abs],
            *[ab.animate.move_to(ab.target_pos) for ab in free_abs],
            run_time=2.5,
            rate_func=smooth,
        )
        self.play(FadeIn(ab_tag), Create(ab_leader), run_time=0.55)

        # Rinse washes unbound antibodies away; GOLD remains brightly on target cells
        self.at("unbound antibody washes away")
        rinse = Rectangle(width=1.0, height=3.2, stroke_width=0, fill_color=BLUE, fill_opacity=0.20).move_to([-4.2, -0.25, 0])
        rinse.layout_ok = True
        self.add(rinse)
        self.play(
            FadeOut(ab_tag, run_time=0.35),
            FadeOut(ab_leader, run_time=0.35),
            rinse.animate.move_to([4.5, -0.25, 0]),
            *[ab.animate.shift(RIGHT * 6.5).set_opacity(0.0) for ab in free_abs],
            run_time=1.9,
            rate_func=smooth,
        )
        self.remove(rinse, free_abs)
        # Subtle glow pulse on the remaining bound GOLD signal dots
        self.play(
            *[ab.animate.scale(1.16) for ab in bound_abs],
            rate_func=there_and_back,
            run_time=0.7,
        )
        self.finish()


# ------------------------------------------------------------------ S05 High school Uses
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Main stained slide starts centered then shrinks left
        slide = make_glass_slide(width=6.0, height=0.34).move_to([0, -1.5, 0])
        slice_box = RoundedRectangle(
            corner_radius=0.08, width=5.2, height=2.2,
            stroke_color=PALE, stroke_width=2.5, fill_color=PALE, fill_opacity=0.09,
        ).move_to([0, -0.25, 0])
        dots = VGroup(*[
            Dot([-1.6 + i * 0.8, -0.25 + (0.35 if i % 2 == 0 else -0.35), 0], radius=0.14, color=GOLD)
            for i in range(5)
        ])
        main_slide = VGroup(slide, slice_box, dots)
        self.add(badge, tag, main_slide)

        self.play(main_slide.animate.scale(0.62).move_to([-3.35, -0.45, 0]), run_time=0.8)

        right_c = np.array([2.45, -0.25, 0])

        # 1. Pathologist: biopsy slide with dense cell cluster
        self.at("pathologists")
        p_slide = RoundedRectangle(corner_radius=0.1, width=4.8, height=2.5, stroke_color=SLIDE_EDGE, stroke_width=3, fill_color=PALE, fill_opacity=0.10).move_to(right_c)
        rng = np.random.default_rng(31)
        cluster = VGroup(*[
            Circle(radius=rng.uniform(0.16, 0.25), stroke_color=PURPLE, stroke_width=2, fill_color=PURPLE, fill_opacity=0.55)
            .move_to(right_c + np.array([rng.uniform(-0.85, 0.85), rng.uniform(-0.6, 0.6), 0]))
            for _ in range(14)
        ])
        p_lbl = T("pathologist", size=30, color=TEXT, weight=BOLD).next_to(p_slide, DOWN, buff=0.25)
        path_g = VGroup(p_slide, cluster, p_lbl)
        self.play(FadeIn(path_g, shift=LEFT * 0.25), run_time=0.45)
        self.play(path_g.animate.scale(1.06), rate_func=there_and_back, run_time=0.45)

        # 2. Microbiologist: Gram stain (purple & pink rods and spheres)
        self.at("microbiologists")
        self.play(FadeOut(path_g), run_time=0.3)
        m_slide = RoundedRectangle(corner_radius=0.1, width=4.8, height=2.5, stroke_color=SLIDE_EDGE, stroke_width=3, fill_color=PALE, fill_opacity=0.10).move_to(right_c)
        bact = VGroup()
        for dx, dy, ang, col, is_rod in [
            (-1.3, 0.45, 0.4, PURPLE, True),
            (-0.6, -0.35, -0.6, PINK, True),
            (0.2, 0.55, 0.2, PURPLE, True),
            (0.95, -0.25, 0.9, PINK, True),
            (1.45, 0.35, -0.3, PINK, True),
            (-1.1, -0.55, 0.0, PURPLE, False),
            (-0.2, 0.10, 0.0, PURPLE, False),
            (0.55, -0.65, 0.0, PURPLE, False),
            (1.2, -0.7, 0.0, PINK, False),
        ]:
            if is_rod:
                r = RoundedRectangle(corner_radius=0.09, width=0.55, height=0.18, stroke_width=0, fill_color=col, fill_opacity=0.90)
                r.rotate(ang).move_to(right_c + np.array([dx, dy, 0]))
                bact.add(r)
            else:
                d = Circle(radius=0.12, stroke_width=0, fill_color=col, fill_opacity=0.90).move_to(right_c + np.array([dx, dy, 0]))
                bact.add(d)
        gram_lbl = T("Gram stain", size=24, color=PURPLE, weight=BOLD).next_to(m_slide, UP, buff=0.18)
        m_lbl = T("microbiologist", size=30, color=TEXT, weight=BOLD).next_to(m_slide, DOWN, buff=0.25)
        micro_g = VGroup(m_slide, bact, gram_lbl, m_lbl)
        self.play(FadeIn(micro_g, shift=LEFT * 0.25), run_time=0.45)
        self.play(micro_g.animate.scale(1.06), rate_func=there_and_back, run_time=0.45)

        # 3. Plant biologist: root-tip slide with rows of dividing plant cells
        self.at("plant biologists")
        self.play(FadeOut(micro_g), run_time=0.3)
        r_slide = RoundedRectangle(corner_radius=0.1, width=4.8, height=2.5, stroke_color=SLIDE_EDGE, stroke_width=3, fill_color=PALE, fill_opacity=0.10).move_to(right_c)
        plant_cells = VGroup()
        for row in range(3):
            for col in range(6):
                box = Rectangle(width=0.62, height=0.55, stroke_color=GREEN, stroke_width=2.2, fill_color=GREEN, fill_opacity=0.12)
                box.move_to(right_c + np.array([-1.65 + col * 0.66, -0.6 + row * 0.60, 0]))
                nuc = Dot(box.get_center(), radius=0.09, color=PURPLE)
                if (row + col) % 3 == 0:
                    # Dividing cell shows two separating dark dots
                    nuc = VGroup(
                        Dot(box.get_center() + LEFT * 0.11, radius=0.065, color=PURPLE),
                        Dot(box.get_center() + RIGHT * 0.11, radius=0.065, color=PURPLE),
                    )
                plant_cells.add(box, nuc)
        pl_lbl = T("plant biologist", size=30, color=TEXT, weight=BOLD).next_to(r_slide, DOWN, buff=0.25)
        plant_g = VGroup(r_slide, plant_cells, pl_lbl)
        self.play(FadeIn(plant_g, shift=LEFT * 0.25), run_time=0.45)
        self.play(plant_g.animate.scale(1.06), rate_func=there_and_back, run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S06 College Readout
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # PURPLE stained slice at center
        slide = make_glass_slide(width=8.0, height=0.36).move_to([0, -2.05, 0])
        slice_box = RoundedRectangle(
            corner_radius=0.08, width=7.2, height=2.9,
            stroke_color=PALE, stroke_width=2.5, fill_color=PALE, fill_opacity=0.07,
        ).move_to([0, -0.35, 0])
        profiles = make_thin_slice_cells(center=(0, -0.35, 0), width=6.8, height=2.6, seed=19)
        slice_cells = VGroup()
        stained_patches = VGroup()
        for idx, (cell, nuc, is_large, pos, rx, ry) in enumerate(profiles):
            patch = Ellipse(
                width=rx * (1.72 if is_large else 1.40),
                height=ry * (1.60 if is_large else 1.32),
                stroke_width=0,
                fill_color=PURPLE,
                fill_opacity=0.72 if is_large else 0.38,
            ).move_to(pos)
            patch.layout_ok = True
            stained_patches.add(patch)
            slice_cells.add(cell, nuc)

        slice_all = VGroup(slide, slice_box, stained_patches, slice_cells)
        self.add(badge, tag, slice_all)

        # Hop to College on exact cue "how do you"
        self.at("how do you")
        badge_hop(self, badge, 2, run_time=0.6)

        # Count cells: crisp TEXT ticks one by one (keep GOLD reserved for immunostaining signal)
        self.at("count cells")
        ticks = VGroup(*[
            Line(
                profiles[i][3] + np.array([-0.06, profiles[i][5] * 0.72 - 0.02, 0]),
                profiles[i][3] + np.array([0.08, profiles[i][5] * 0.72 + 0.10, 0]),
                color=TEXT, stroke_width=4.0,
            )
            for i in range(6)
        ])
        self.play(LaggedStart(*[Create(tk) for tk in ticks], lag_ratio=0.18), run_time=1.0)

        # Trace layers: PURPLE dashed curve weaving cleanly between cell rows (keep TEAL for target protein)
        self.at("trace layers")
        cy = -0.35
        border_pts = [
            [-3.45, cy + 0.00, 0],
            [-2.30, cy + 0.00, 0],
            [-1.75, cy - 0.10, 0],
            [-1.35, cy - 0.16, 0],
            [-0.92, cy - 0.06, 0],
            [0.00, cy + 0.00, 0],
            [0.55, cy + 0.16, 0],
            [0.92, cy + 0.22, 0],
            [1.35, cy + 0.14, 0],
            [1.85, cy + 0.02, 0],
            [3.45, cy + 0.00, 0],
        ]
        border_curve = VMobject(color=PURPLE, stroke_width=4.0)
        border_curve.set_points_smoothly(border_pts)
        border_line = DashedVMobject(border_curve, num_dashes=26, dashed_ratio=0.55)
        border_line.layout_ok = True
        self.play(Create(border_line), run_time=0.85)

        # Compare shapes: highlight one cell outline in crisp TEXT (keep GOLD for immunostaining signal)
        self.at("compare shapes")
        hi_cell = profiles[2][0].copy().set_stroke(TEXT, width=5.5, opacity=1.0)
        self.play(Create(hi_cell), run_time=0.65)
        self.play(hi_cell.animate.scale(1.12), rate_func=there_and_back, run_time=0.45)

        # Zoom into resolution limit: two FIXED pairs of points side by side + AMBER 200 nm bar
        self.at("blurs points closer")
        self.play(FadeOut(slice_all), FadeOut(ticks), FadeOut(border_line), FadeOut(hi_cell), run_time=0.65)

        left_c = np.array([-3.0, 0.25, 0])
        right_c = np.array([3.0, 0.25, 0])
        far_sep = 2.0
        close_sep = 0.55

        p_far = VGroup(
            Dot(left_c + LEFT * (far_sep / 2), radius=0.13, color=PURPLE),
            Dot(left_c + RIGHT * (far_sep / 2), radius=0.13, color=PURPLE),
        )
        p_close = VGroup(
            Dot(right_c + LEFT * (close_sep / 2), radius=0.13, color=PURPLE),
            Dot(right_c + RIGHT * (close_sep / 2), radius=0.13, color=PURPLE),
        )
        lbl_far = T("far apart", size=28, color=TEXT, weight=BOLD).move_to([left_c[0], 1.35, 0])
        lbl_close = T("close together", size=28, color=TEXT, weight=BOLD).move_to([right_c[0], 1.35, 0])

        # AMBER scale bar: 1.5 units = about 200 nm (far_sep > 1.5, close_sep < 1.5)
        bar_len = 1.5
        bar_y = -1.35
        scale_bar = Line([-bar_len / 2, bar_y, 0], [bar_len / 2, bar_y, 0], color=AMBER, stroke_width=6)
        cap_l = Line([-bar_len / 2, bar_y - 0.14, 0], [-bar_len / 2, bar_y + 0.14, 0], color=AMBER, stroke_width=4)
        cap_r = Line([bar_len / 2, bar_y - 0.14, 0], [bar_len / 2, bar_y + 0.14, 0], color=AMBER, stroke_width=4)
        scale_lbl = M("about 200 nm", size=26, color=AMBER).next_to(scale_bar, DOWN, buff=0.16)

        self.play(
            FadeIn(p_far), FadeIn(p_close),
            FadeIn(lbl_far), FadeIn(lbl_close),
            Create(scale_bar), Create(cap_l), Create(cap_r), FadeIn(scale_lbl),
            run_time=0.8,
        )

        # Cross-fade fixed points into soft optical blur discs
        self.at("about 200 nanometers")
        blur_far = VGroup(
            make_blur_spot(left_c + LEFT * (far_sep / 2), radius=0.72, color=PURPLE, peak_opacity=0.85),
            make_blur_spot(left_c + RIGHT * (far_sep / 2), radius=0.72, color=PURPLE, peak_opacity=0.85),
        )
        blur_close = VGroup(
            make_blur_spot(right_c + LEFT * (close_sep / 2), radius=0.72, color=PURPLE, peak_opacity=0.85),
            make_blur_spot(right_c + RIGHT * (close_sep / 2), radius=0.72, color=PURPLE, peak_opacity=0.85),
        )
        two_lbl = T("two blobs", size=26, color=GREEN, weight=BOLD).move_to([left_c[0], -0.78, 0])
        one_lbl = T("one blob", size=26, color=AMBER, weight=BOLD).move_to([right_c[0], -0.78, 0])

        self.play(
            FadeIn(blur_far), FadeIn(blur_close),
            p_far.animate.set_opacity(0.25),
            p_close.animate.set_opacity(0.25),
            FadeIn(two_lbl), FadeIn(one_lbl),
            run_time=1.35,
        )
        self.finish()


# ------------------------------------------------------------------ S07 College Predict
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        tp, left_g, right_g, _meta = make_predict_panels()
        self.add(badge, tag, tp, left_g, right_g)

        self.at("would this microscope")
        q = question_card("Would this microscope show it?", y=-2.85, color=GOLD, size=32)
        self.play(FadeIn(q, shift=UP * 0.12), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S08 Silent Predict Pause (no badge)
class S08Pause(PredictPause):
    QUESTION = "Would this microscope show it?"
    SECONDS = 4.5
    CARD = {"y": -2.85, "size": 32}
    RING_AT = (4.10, -2.82, 0)

    def backdrop(self):
        tp, left_g, right_g, _meta = make_predict_panels()
        return VGroup(tp, left_g, right_g, scope_tag("schematic"))


# ------------------------------------------------------------------ S09 College Answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        tp, left_g, right_g, meta = make_predict_panels()
        self.add(badge, tag, tp, left_g, right_g)

        # Transcript transcribes "No." as "Now,"
        self.at("now")
        ans_chip = chip("No", color=RED, size=34, pad=0.22)
        ans_chip.move_to([-4.6, 2.35, 0])
        # Shift slightly right of badge area (badge right edge <= -3.6)
        ans_chip.move_to([0.0, 2.25, 0])
        self.play(FadeIn(ans_chip, scale=0.85), run_time=0.4)

        # Arithmetic builds term by term beside the AMBER bar + 10 ticks along the bar
        self.at("divide 200")
        eq_y = -2.85
        eq_200 = M("200 nm", size=34, color=AMBER).move_to([-2.0, eq_y, 0])
        eq_div = M("÷", size=34, color=TEXT).next_to(eq_200, RIGHT, buff=0.24)
        eq_20 = M("20 nm", size=34, color=TEXT).next_to(eq_div, RIGHT, buff=0.24)
        eq_eq = M("=", size=34, color=TEXT).next_to(eq_20, RIGHT, buff=0.24)
        eq_10 = M("10", size=36, color=GOLD).next_to(eq_eq, RIGHT, buff=0.24)

        bar_x0 = meta["rc"][0] - meta["bar_len"] / 2
        bar_y = meta["bar_y"]
        step = meta["bar_len"] / 10.0
        ticks = VGroup(*[
            Line([bar_x0 + i * step, bar_y - 0.11, 0], [bar_x0 + i * step, bar_y + 0.11, 0], color=TEXT, stroke_width=2.5)
            for i in range(1, 10)
        ])

        self.play(FadeIn(eq_200), run_time=0.45)
        self.at("by 20")
        self.play(FadeIn(eq_div), FadeIn(eq_20), run_time=0.4)
        self.at("you get 10")
        self.play(
            FadeIn(eq_eq),
            FadeIn(eq_10, scale=1.2),
            LaggedStart(*[Create(tk) for tk in ticks], lag_ratio=0.07),
            run_time=1.0,
        )

        # Briefly show no-gap (touching) version in right panel -> same blurry seam
        self.at("look joined either way")
        r_left = meta["r_left"]
        r_right = meta["r_right"]
        touch_shift = meta["gap"] / 2.0
        no_gap_lbl = M("0 nm gap", size=22, color=RED).move_to(meta["gap_lab"].get_center())
        orig_gap_lbl = meta["gap_lab"]
        self.play(
            r_left.animate.shift(RIGHT * touch_shift),
            r_right.animate.shift(LEFT * touch_shift),
            swap(orig_gap_lbl, no_gap_lbl, run_time=0.5),
            FadeOut(meta["gap_ticks"], run_time=0.3),
            run_time=0.75,
        )
        self.wait(0.35)
        restored_gap_lbl = M("20 nm gap", size=22, color=TEXT).move_to(no_gap_lbl.get_center())
        self.play(
            r_left.animate.shift(LEFT * touch_shift),
            r_right.animate.shift(RIGHT * touch_shift),
            swap(no_gap_lbl, restored_gap_lbl, run_time=0.5),
            FadeIn(meta["gap_ticks"], run_time=0.3),
            run_time=0.75,
        )

        # Small label "joined? unproven"
        self.at("cannot prove they fused")
        unproven = T("joined? unproven", size=26, color=GOLD, weight=BOLD).move_to([meta["lc"][0], -1.62, 0])
        self.play(FadeIn(unproven, shift=UP * 0.1), run_time=0.55)

        # Arithmetic clears; schematic electron microscope inset sharply resolves the 20 nm gap
        self.at("electron microscope")
        eq_all = VGroup(eq_200, eq_div, eq_20, eq_eq, eq_10)
        self.play(FadeOut(eq_all), run_time=0.45)

        em_box = RoundedRectangle(
            corner_radius=0.14, width=6.7, height=1.52,
            stroke_color=TEAL, stroke_width=3, fill_color=BG, fill_opacity=0.95,
        ).move_to([0.0, -2.85, 0])
        em_lbl = T("electron microscope", size=24, color=TEAL, weight=BOLD).move_to([-1.42, -2.85, 0])
        em_edge_l = RoundedRectangle(corner_radius=0.05, width=0.82, height=0.72, stroke_color=TEXT, stroke_width=3, fill_color=PALE, fill_opacity=0.25).move_to([1.32, -2.98, 0])
        em_edge_r = RoundedRectangle(corner_radius=0.05, width=0.82, height=0.72, stroke_color=TEXT, stroke_width=3, fill_color=PALE, fill_opacity=0.25).move_to([2.52, -2.98, 0])
        em_gap_lbl = M("20 nm", size=22, color=TEAL).move_to([1.92, -2.36, 0])
        em_inset = VGroup(em_box, em_lbl, em_edge_l, em_edge_r, em_gap_lbl)
        self.play(FadeIn(em_inset, shift=UP * 0.15), run_time=0.75)
        self.finish()


# ------------------------------------------------------------------ S10 Graduate Controls
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        # Small test slice stays at left
        test_slide = make_glass_slide(width=3.6, height=0.26).move_to([-4.05, -1.65, 0])
        test_box = RoundedRectangle(
            corner_radius=0.08, width=3.2, height=2.2,
            stroke_color=PALE, stroke_width=2.5, fill_color=PALE, fill_opacity=0.08,
        ).move_to([-4.05, -0.35, 0])
        test_dots = VGroup(*[
            Dot([-4.8 + i * 0.75, -0.35 + (0.35 if i % 2 == 0 else -0.35), 0], radius=0.13, color=GOLD)
            for i in range(3)
        ])
        test_all = VGroup(test_slide, test_box, test_dots)
        self.add(badge, tag, test_all)

        # Hop to Graduate on exact cue "how can you"
        self.at("how can you")
        badge_hop(self, badge, 3, run_time=0.6)

        self.at("two controls")
        ctrl_head = T("controls", size=34, color=TEXT, weight=BOLD).move_to([2.15, 2.35, 0])
        self.play(FadeIn(ctrl_head, shift=DOWN * 0.1), run_time=0.5)

        right_c = np.array([2.15, -0.35, 0])

        # Control 1: "No target"
        self.at("tissue known to lack")
        c1_slide = make_glass_slide(width=5.6, height=0.30).move_to([right_c[0], -1.75, 0])
        c1_box = RoundedRectangle(
            corner_radius=0.10, width=5.0, height=2.4,
            stroke_color=PALE, stroke_width=2.8, fill_color=PALE, fill_opacity=0.08,
        ).move_to(right_c)
        c1_cells = VGroup(*[
            Ellipse(width=0.9, height=0.62, stroke_color=PALE, stroke_width=2.0, fill_color=PALE, fill_opacity=0.05)
            .move_to(right_c + np.array([dx, dy, 0]))
            for dx, dy in [(-1.35, 0.48), (0.0, 0.42), (1.35, 0.50), (-0.85, -0.52), (0.85, -0.48)]
        ])
        c1_lbl = T("No target", size=30, color=TEXT, weight=BOLD).move_to([right_c[0], 1.25, 0])
        c1_group = VGroup(c1_slide, c1_box, c1_cells, c1_lbl)
        self.play(FadeIn(c1_group, shift=LEFT * 0.3), run_time=0.6)

        self.at("should stay blank")
        chk1 = make_check_icon([right_c[0] + 3.05, right_c[1], 0])
        self.play(FadeIn(chk1, scale=0.8), run_time=0.45)

        # Transcript writes "color their warns"
        self.at("color their warns")
        smears = VGroup(*[
            Ellipse(width=1.45, height=0.85, stroke_width=0, fill_color=GOLD, fill_opacity=0.42)
            .rotate(ang).move_to(right_c + np.array([dx, dy, 0]))
            for dx, dy, ang in [(-1.1, 0.35, 0.3), (0.2, -0.1, -0.25), (1.25, 0.25, 0.15), (-0.4, -0.55, 0.4)]
        ])
        for sm in smears:
            sm.layout_ok = True
        warn1 = make_warn_icon([right_c[0] + 3.05, right_c[1], 0])
        self.play(FadeIn(smears), swap(chk1, warn1, run_time=0.6), run_time=0.75)

        # Clear Control 1 and bring in Control 2: "Known target"
        self.at("tissue known to carry")
        self.play(FadeOut(c1_group), FadeOut(smears), FadeOut(warn1), run_time=0.45)

        c2_slide = make_glass_slide(width=5.6, height=0.30).move_to([right_c[0], -1.75, 0])
        c2_box = RoundedRectangle(
            corner_radius=0.10, width=5.0, height=2.4,
            stroke_color=PALE, stroke_width=2.8, fill_color=PALE, fill_opacity=0.08,
        ).move_to(right_c)
        c2_cells = VGroup()
        c2_dots = VGroup()
        c2_golds = VGroup()
        for dx, dy in [(-1.35, 0.48), (0.0, 0.42), (1.35, 0.50), (-0.85, -0.52), (0.85, -0.48)]:
            p = right_c + np.array([dx, dy, 0])
            c2_cells.add(Ellipse(width=0.9, height=0.62, stroke_color=PALE, stroke_width=2.0, fill_color=PALE, fill_opacity=0.05).move_to(p))
            c2_dots.add(Dot(p, radius=0.10, color=TEAL))
            # Soft GOLD cell glow + properly oriented Y-antibody (arms DOWN on TEAL, GOLD signal dot UP)
            glow = Ellipse(width=0.84, height=0.56, stroke_width=0, fill_color=GOLD, fill_opacity=0.38).move_to(p)
            glow.layout_ok = True
            ab = make_antibody(scale=0.68, has_gold=True).move_to(p + UP * 0.17)
            c2_golds.add(VGroup(glow, ab))
        c2_lbl = T("Known target", size=30, color=TEAL, weight=BOLD).move_to([right_c[0], 1.25, 0])
        c2_group = VGroup(c2_slide, c2_box, c2_cells, c2_dots, c2_lbl)
        self.play(FadeIn(c2_group, shift=LEFT * 0.3), FadeIn(c2_golds), run_time=0.6)

        self.at("should color")
        chk2 = make_check_icon([right_c[0] + 3.05, right_c[1], 0])
        self.play(FadeIn(chk2, scale=0.8), run_time=0.45)

        self.at("blank means detection failed")
        warn2 = make_warn_icon([right_c[0] + 3.05, right_c[1], 0])
        self.play(FadeOut(c2_golds), swap(chk2, warn2, run_time=0.6), run_time=0.75)
        self.finish()


# ------------------------------------------------------------------ S11 Graduate Limits
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # One large PALE test cell at center with two TEAL targets
        cell = RoundedRectangle(
            corner_radius=0.55, width=7.2, height=3.8,
            stroke_color=PALE, stroke_width=3.5, fill_color=PALE, fill_opacity=0.08,
        ).move_to([0, -0.35, 0])

        # Target 1 (left): notched square -> notch masked under BLUE fixative tint
        t1_pos = np.array([-1.75, -0.85, 0])
        t1_open = Polygon(
            [-0.55, -0.45, 0], [0.55, -0.45, 0], [0.55, 0.45, 0], [0.22, 0.45, 0],
            [0.22, 0.05, 0], [-0.22, 0.05, 0], [-0.22, 0.45, 0], [-0.55, 0.45, 0],
            stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.35,
        ).move_to(t1_pos)
        t1_masked = Polygon(
            [-0.55, -0.45, 0], [0.55, -0.45, 0], [0.55, 0.45, 0], [0.22, 0.45, 0],
            [0.22, 0.45, 0], [-0.22, 0.45, 0], [-0.22, 0.45, 0], [-0.55, 0.45, 0],
            stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.25,
        ).move_to(t1_pos)

        # Target 2 (right): 'chick' with a slightly different pointed notch
        t2_pos = np.array([1.75, -0.85, 0])
        t2_chick = Polygon(
            [-0.55, -0.45, 0], [0.55, -0.45, 0], [0.55, 0.45, 0], [0.32, 0.45, 0],
            [0.0, 0.12, 0], [-0.32, 0.45, 0], [-0.55, 0.45, 0],
            stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.35,
        ).move_to(t2_pos)
        t2_lbl = T("chick", size=24, color=TEAL, weight=BOLD).next_to(t2_chick, DOWN, buff=0.18)

        self.add(badge, tag, cell, t1_open, t2_chick)

        self.at("blank does not mean absent")
        headline = T("blank ≠ absent", size=34, color=GOLD, weight=BOLD).move_to([0.0, 2.25, 0])
        self.play(FadeIn(headline, shift=DOWN * 0.1), run_time=0.55)

        # Fixing can mask the site (subtle translucent BLUE wash so TEAL notch remains clearly visible)
        self.at("fixing can mask")
        blue_tint = RoundedRectangle(
            corner_radius=0.32, width=1.65, height=1.25,
            stroke_color=BLUE, stroke_width=1.5, stroke_opacity=0.35,
            fill_color=BLUE, fill_opacity=0.14,
        ).move_to(t1_pos + UP * 0.04)
        blue_tint.layout_ok = True
        fix_lbl = T("fixative", size=24, color=BLUE, weight=BOLD).next_to(t1_open, DOWN, buff=0.28)
        ab1 = make_antibody(scale=0.95, has_gold=True).move_to(t1_pos + UP * 1.90)
        self.play(
            FadeIn(blue_tint),
            FadeIn(fix_lbl),
            Transform(t1_open, t1_masked),
            run_time=1.0,
        )
        # Keep cell outlines & target shapes crisp above the subtle blue tint
        self.remove(t1_open)
        self.add(t1_open)
        # Antibody drifts down Fab-arms-first, misses masked site, drifts away inside cell
        self.play(ab1.animate.move_to(t1_pos + UP * 0.78), run_time=0.75, rate_func=smooth)
        self.play(ab1.animate.move_to(t1_pos + UP * 1.55 + RIGHT * 0.55), run_time=0.85, rate_func=smooth)
        self.play(FadeOut(ab1), run_time=0.3)

        # Antibody made for mouse approaches Fab-arms-first and misses chick version (stays inside cell)
        self.at("mouse protein")
        ab2 = make_antibody(scale=0.90, has_gold=True).move_to(t2_pos + UP * 1.50)
        mouse_lbl = T("made for mouse", size=22, color=WHITE_AB).next_to(ab2, LEFT, buff=0.16)
        ab2_g = VGroup(ab2, mouse_lbl)
        self.play(FadeIn(ab2_g), FadeIn(t2_lbl), run_time=0.6)

        self.at("miss the chick")
        self.play(ab2_g.animate.move_to(t2_pos + UP * 0.85), run_time=0.75, rate_func=smooth)
        self.play(
            FadeOut(mouse_lbl, run_time=0.25),
            ab2.animate.move_to(t2_pos + UP * 1.60 + RIGHT * 0.25),
            run_time=0.85,
            rate_func=smooth,
        )
        self.play(FadeOut(ab2), run_time=0.3)

        # Clear close-up; show stained slide beside static clock labeled "one moment"
        self.at("a slice is a snapshot")
        self.play(
            FadeOut(cell), FadeOut(t1_open), FadeOut(t2_chick), FadeOut(t2_lbl),
            FadeOut(blue_tint), FadeOut(fix_lbl), FadeOut(headline),
            run_time=0.6,
        )
        snap_slide = make_glass_slide(width=4.6, height=0.32).move_to([-2.3, -1.65, 0])
        snap_box = RoundedRectangle(
            corner_radius=0.08, width=4.0, height=2.2,
            stroke_color=PALE, stroke_width=2.5, fill_color=PALE, fill_opacity=0.09,
        ).move_to([-2.3, -0.35, 0])
        snap_dots = VGroup(*[
            Dot([-3.2 + i * 0.9, -0.35 + (0.4 if i % 2 == 0 else -0.35), 0], radius=0.14, color=GOLD)
            for i in range(3)
        ])
        # Static clock face
        clk_c = np.array([2.6, -0.25, 0])
        clk_ring = Circle(radius=1.25, stroke_color=TEXT, stroke_width=4, fill_color=SLIDE_EDGE, fill_opacity=0.10).move_to(clk_c)
        clk_ticks = VGroup(*[
            Line(
                clk_c + 1.05 * np.array([np.cos(a), np.sin(a), 0]),
                clk_c + 1.22 * np.array([np.cos(a), np.sin(a), 0]),
                color=TEXT, stroke_width=3,
            )
            for a in np.linspace(0, TAU, 12, endpoint=False)
        ])
        hand_h = Line(clk_c, clk_c + np.array([0.45, 0.45, 0]), color=GOLD, stroke_width=5)
        hand_m = Line(clk_c, clk_c + np.array([0.0, 0.88, 0]), color=TEXT, stroke_width=3.5)
        clk_lbl = T("one moment", size=28, color=GOLD, weight=BOLD).next_to(clk_ring, DOWN, buff=0.25)
        clk = VGroup(clk_ring, clk_ticks, hand_h, hand_m, Dot(clk_c, radius=0.07, color=GOLD), clk_lbl)
        self.play(FadeIn(snap_slide), FadeIn(snap_box), FadeIn(snap_dots), FadeIn(clk), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S12 Graduate Enabled
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Small stained slide icon at left
        slide = make_glass_slide(width=3.6, height=0.26).move_to([-3.6, -1.55, 0])
        box = RoundedRectangle(
            corner_radius=0.08, width=3.2, height=2.1,
            stroke_color=PALE, stroke_width=2.5, fill_color=PALE, fill_opacity=0.09,
        ).move_to([-3.6, -0.35, 0])
        dots = VGroup(*[
            Dot([-4.4 + i * 0.8, -0.35 + (0.35 if i % 2 == 0 else -0.35), 0], radius=0.13, color=GOLD)
            for i in range(3)
        ])
        left_icon = VGroup(slide, box, dots)
        self.add(badge, tag, left_icon)

        right_c = np.array([2.2, -0.25, 0])

        # 1. Cell theory
        self.at("cell theory")
        ct_frame = RoundedRectangle(corner_radius=0.10, width=4.8, height=2.4, stroke_color=SLIDE_EDGE, stroke_width=3, fill_color=PALE, fill_opacity=0.08).move_to(right_c)
        plant_box = Rectangle(width=1.7, height=1.5, stroke_color=GREEN, stroke_width=3, fill_color=GREEN, fill_opacity=0.10).move_to(right_c + LEFT * 1.1)
        p_nuc = Dot(plant_box.get_center(), radius=0.18, color=PURPLE)
        anim_box = Circle(radius=0.72, stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.10).move_to(right_c + RIGHT * 1.1)
        a_nuc = Dot(anim_box.get_center(), radius=0.18, color=PURPLE)
        ct_lbl = T("cell theory", size=30, color=TEXT, weight=BOLD).next_to(ct_frame, DOWN, buff=0.25)
        ct_g = VGroup(ct_frame, plant_box, p_nuc, anim_box, a_nuc, ct_lbl)
        self.play(FadeIn(ct_g, shift=LEFT * 0.25), run_time=0.45)

        # 2. Neuron doctrine
        self.at("neuron doctrine")
        self.play(FadeOut(ct_g), run_time=0.25)
        nd_frame = RoundedRectangle(corner_radius=0.10, width=4.8, height=2.4, stroke_color=SLIDE_EDGE, stroke_width=3, fill_color=PALE, fill_opacity=0.12).move_to(right_c)
        soma = Circle(radius=0.28, stroke_color=GOLD, stroke_width=3, fill_color=GOLD, fill_opacity=0.85).move_to(right_c + LEFT * 0.45)
        branches = VGroup(
            Line(soma.get_center(), soma.get_center() + np.array([-1.0, 0.72, 0]), color=GOLD, stroke_width=4),
            Line(soma.get_center(), soma.get_center() + np.array([-1.1, 0.05, 0]), color=GOLD, stroke_width=4),
            Line(soma.get_center(), soma.get_center() + np.array([-0.85, -0.68, 0]), color=GOLD, stroke_width=4),
            Line(soma.get_center(), soma.get_center() + np.array([1.85, 0.12, 0]), color=GOLD, stroke_width=4.5),
            Line(soma.get_center() + np.array([1.85, 0.12, 0]), soma.get_center() + np.array([2.25, 0.48, 0]), color=GOLD, stroke_width=3),
            Line(soma.get_center() + np.array([1.85, 0.12, 0]), soma.get_center() + np.array([2.25, -0.24, 0]), color=GOLD, stroke_width=3),
        )
        for b in branches:
            b.set_cap_style(CapStyleType.ROUND)
        nd_lbl = T("neuron doctrine", size=30, color=TEXT, weight=BOLD).next_to(nd_frame, DOWN, buff=0.25)
        nd_g = VGroup(nd_frame, branches, soma, nd_lbl)
        self.play(FadeIn(nd_g, shift=LEFT * 0.25), run_time=0.45)

        # 3. Cell origins
        self.at("embryo cells")
        self.play(FadeOut(nd_g), run_time=0.25)
        co_frame = RoundedRectangle(corner_radius=0.10, width=4.8, height=2.4, stroke_color=SLIDE_EDGE, stroke_width=3, fill_color=PALE, fill_opacity=0.08).move_to(right_c)
        rng = np.random.default_rng(43)
        co_dots = VGroup()
        for r in range(3):
            for col in range(5):
                marked = (r == 1 and col in (1, 2, 3)) or (r == 0 and col == 2)
                c_col = TEAL if marked else PALE
                op = 0.92 if marked else 0.30
                d = Circle(
                    radius=0.18,
                    stroke_color=c_col,
                    stroke_width=2,
                    fill_color=c_col,
                    fill_opacity=op,
                ).move_to(right_c + np.array([-1.45 + col * 0.72, -0.58 + r * 0.58, 0]))
                co_dots.add(d)
        co_lbl = T("cell origins", size=30, color=TEXT, weight=BOLD).next_to(co_frame, DOWN, buff=0.25)
        co_g = VGroup(co_frame, co_dots, co_lbl)
        self.play(FadeIn(co_g, shift=LEFT * 0.25), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S13 Close
class S13Close(SpokenScene):
    def construct(self):
        # Start with the full HopLadder at left (expanding smoothly from the corner badge concept)
        corner = level_badge(3)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.65,
            y_bottom=-2.45,
            spacing=1.35,
            text_w=6.2,
            hex_h=0.62,
            level_size=22,
            title_size=22,
            note_size=22,
        )
        tag = scope_tag("schematic")

        # Frame right: thick PALE block transforms into thin slice -> PURPLE Nissl -> separate GOLD view
        rc = np.array([3.95, -0.15, 0])
        block_outer, layers = make_cell_block(center=rc, width=3.6, height=2.5, n_layers=4, seed=7)
        block_g = VGroup(block_outer, *layers)

        self.add(corner, tag, block_g)
        self.play(ReplacementTransform(corner, lad), run_time=0.55)

        # Single-word cues required by TASK.md:
        # rung 0 on "histology", rung 1 on "tissue", rung 2 on "and", rung 3 on "chosen"
        self.at("histology", lead=0.05)
        r0 = lad.fill(0, "Thin slices; stains make parts stand out")
        self.play(FadeIn(r0, shift=RIGHT * 0.15), run_time=0.45)

        # Thin slice with PURPLE Nissl view
        slide = make_glass_slide(width=4.0, height=0.28).move_to([rc[0], -1.65, 0])
        slice_box = RoundedRectangle(
            corner_radius=0.08, width=3.6, height=2.15,
            stroke_color=PALE, stroke_width=2.5, fill_color=PALE, fill_opacity=0.09,
        ).move_to([rc[0], -0.40, 0])
        nissl_spots = VGroup(*[
            Ellipse(width=0.62, height=0.44, stroke_color=PALE, stroke_width=1.6, fill_color=PURPLE, fill_opacity=op)
            .move_to([rc[0] + dx, -0.40 + dy, 0])
            for dx, dy, op in [(-1.05, 0.45, 0.80), (0.0, 0.50, 0.45), (1.0, 0.35, 0.78), (-0.58, -0.48, 0.72), (0.62, -0.45, 0.40)]
        ])
        nissl_tag = T("Nissl stain", size=24, color=PURPLE, weight=BOLD).next_to(slide, DOWN, buff=0.20)

        self.at("tissue", lead=0.05)
        r1 = lad.fill(1, "Fix, embed, slice, stain a target")
        self.play(
            FadeIn(r1, shift=RIGHT * 0.15),
            ReplacementTransform(block_g, VGroup(slide, slice_box, nissl_spots)),
            FadeIn(nissl_tag),
            run_time=0.6,
        )

        self.at("and", lead=0.05)
        r2 = lad.fill(2, "Light blurs below about 200 nm")
        self.play(FadeIn(r2, shift=RIGHT * 0.15), run_time=0.45)

        # Cross-fade to separate GOLD immunostained subset view (never combined on one slide)
        gold_spots = VGroup(*[
            VGroup(
                Ellipse(
                    width=0.62, height=0.44, stroke_color=PALE, stroke_width=1.6,
                    fill_color=GOLD if chosen else PALE,
                    fill_opacity=0.38 if chosen else 0.05,
                ),
                Dot(radius=0.10, color=TEAL) if chosen else VGroup(),
                make_antibody(scale=0.66, has_gold=True).shift(UP * 0.17) if chosen else VGroup(),
            ).move_to([rc[0] + dx, -0.40 + dy, 0])
            for dx, dy, chosen in [(-1.05, 0.45, True), (0.0, 0.50, False), (1.0, 0.35, True), (-0.58, -0.48, False), (0.62, -0.45, False)]
        ])
        immuno_tag = T("immunostaining", size=24, color=GOLD, weight=BOLD).next_to(slide, DOWN, buff=0.20)

        self.at("chosen", lead=0.05)
        r3 = lad.fill(3, "Controls check what color means")
        self.play(
            FadeIn(r3, shift=RIGHT * 0.15),
            FadeOut(nissl_spots),
            FadeIn(gold_spots),
            swap(nissl_tag, immuno_tag, run_time=0.55),
            run_time=0.75,
        )
        self.finish()


# ------------------------------------------------------------------ S14 End Card
class S14End(EndCard):
    LINE = "Histology slices tissue thin and stains chosen parts, so hidden cells stand out."
