# COLOUR MAP (one concept = one colour, kept constant across the whole film)
#   TISSUE_COL  = "#5E7FA3"  (SLATE-BLUE) tissue block, slices, cell bodies, cortical strips
#   CELL_COL    = "#3FB8C0"  (TEAL)       cells and nuclei, ALL count bars and totals
#   SAMPLE_COL  = "#83C167"  (GREEN)      sampling frames, patches, pipette, checks, brackets
#   TAG_COL     = "#F2A93B"  (AMBER)      fluorescent tag glow only (halos, glowing target tube)
#   WARN_COL    = "#E85D4F"  (CORAL-RED)  warnings and exclusions only
#   NEUTRAL_COL = "#8B93A1"  (GRAY)       neutral objects (loaf, tubes, reference curve, dark tubes)
#   GOLD        = "#D4A843"               level badge active rung & level name, predict question/ring
#   TEXT        = "#E8EAF0"               primary readable labels, equations, axes
#
# ONE WORLD CARRIED THROUGH THE FILM:
#   A translucent SLATE-BLUE 3D tissue block holding FIXED uneven TEAL cells (dense in one
#   corner, sparse elsewhere) that is rotated, sliced, dissolved into a clear tube, sampled
#   in a gridded chamber, compared across two volumes, tested with controls, and followed
#   across developmental stages.
#
# WHAT CHANGES IN EVERY SPOKEN SCENE (and what it is computed from):
#   s00_g7_hook         3D tissue block rotates via ValueTracker angle; fixed seeded cells project
#                       in 3D->2D; GREEN sampling frame glides from dense corner to sparse region.
#   s02_g7_analogy      Block clears to a GRAY bread loaf with 500 seeded TEAL raisins (50 inside
#                       10 evenly spaced patches covering 1/10 area, dense clump on left); live
#                       counter tallies raisins inside patches from 0 to 50 and builds 50 x 10 ~ 500.
#   s03_hs_stereology   Hex hops Grade 7->High school. Block separates into 5 depth-sliced slabs
#                       keeping each cell at its true depth; GREEN random-start frames appear;
#                       boundary nucleus spanning 2 slices counts once (+1, not +2); count / 1/10.
#   s04_hs_fractionator Clock spins; block drops into tube; tissue dissolves leaving nuclei free;
#                       swirling advection spreads nuclei uniformly; pipette draws 3 drops (9,10,11);
#                       about half gain AMBER tag halos counted in a separate tally.
#   s05_hs_uses         Tube shifts left with floating nuclei; 3 schematic lab objects pop in
#                       (slide, specimen vial, gridded counting slide) one per spoken clause.
#   s06_col_readout     Hex hops High school->College. Drop fills 3D gridded chamber; nuclei flash
#                       and tally in a live counter; density = nuclei / volume; tube liquid bracket
#                       builds total nuclei = density x volume; 1 nucleus = 1 cell inset.
#   s07_col_predict     Two equal-width tubes (B liquid level 5x A, A density 2x B, computed);
#                       data lines appear as spoken; predict question card appears below.
#   s09_col_answer      Tube B outlines GREEN; data lines turn into products; tubes collapse into
#                       TEAL total bars with exact 4:10 height ratio; GREEN bracket spans B.
#   s10_grad_controls   Hex hops College->Graduate. Mixing drops go from (9,10,11) to jagged (3,18,9)
#                       with CORAL-RED warning; wash leaks nuclei shrinking TEAL bar; target/non-target
#                       tubes swap AMBER glow state with CORAL-RED warning outlines.
#   s11_grad_time       3 stage blocks transition into a stage-vs-cells Plot; dashed histories run
#                       back from 1 low endpoint; pyknotic & missed-death insets animate; stage
#                       survivor points plus division/death markers appear.
#   s12_grad_enabled    3 schematic icons pop in sequentially (brain tube, cortical strips,
#                       declining developmental curve).
#   s13_close           Corner badge expands into full HopLadder at left filling all 4 rungs on
#                       the exact words; rotating hook block with even GREEN frames holds at right.

from bp_parts import *
from bp_ladder import HopLadder
import numpy as np

TISSUE_COL = "#5E7FA3"
CELL_COL = TEAL
SAMPLE_COL = GREEN
TAG_COL = "#F2A93B"
WARN_COL = "#E85D4F"
NEUTRAL_COL = GREY

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ deterministic hook tissue data
def make_hook_cells(seed=7):
    """Fixed 3D cell coordinates in [-1, 1]^3: dense in front-top-right corner, sparse elsewhere."""
    rng = np.random.default_rng(seed)
    dense = rng.normal(loc=[0.52, 0.45, 0.42], scale=0.22, size=(38, 3))
    sparse = rng.uniform(low=-0.88, high=0.88, size=(27, 3))
    pts = np.vstack([dense, sparse])
    return np.clip(pts, -0.88, 0.88)


HOOK_CELLS = make_hook_cells(7)


def project_3d(pts, angle_y, tilt_x=0.38, scale=1.65, center=ORIGIN):
    """Simple orthographic+slight-perspective 3D projection to 2D scene coords."""
    cy, sy = np.cos(angle_y), np.sin(angle_y)
    cx, sx = np.cos(tilt_x), np.sin(tilt_x)
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    R = Rx @ Ry
    p = pts @ R.T
    persp = 1.0 / (1.0 - 0.12 * p[:, 2])
    out = np.zeros((len(pts), 3))
    out[:, 0] = center[0] + p[:, 0] * scale * persp
    out[:, 1] = center[1] + p[:, 1] * scale * persp
    return out, p[:, 2]


def build_tissue_block(angle_tracker, center=np.array([0.0, 0.0, 0.0]), scale=1.75,
                       cells=HOOK_CELLS, cell_r=0.075, tissue_opacity=0.28):
    """Live 3D rotating translucent SLATE-BLUE tissue block with fixed TEAL cells."""
    corners = np.array([
        [-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1],
        [-1, -1,  1], [1, -1,  1], [1, 1,  1], [-1, 1,  1],
    ], dtype=float)
    edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7),
    ]
    faces = [
        (0, 1, 2, 3), (4, 5, 6, 7),
        (0, 1, 5, 4), (2, 3, 7, 6),
        (0, 3, 7, 4), (1, 2, 6, 5),
    ]

    def _draw():
        ang = angle_tracker.get_value()
        c2, cz = project_3d(corners, ang, scale=scale, center=center)
        p2, pz = project_3d(cells, ang, scale=scale, center=center)
        g = VGroup()
        # Sort faces back-to-front
        face_order = sorted(range(len(faces)), key=lambda i: np.mean([cz[k] for k in faces[i]]))
        for fi in face_order:
            idx = faces[fi]
            poly = Polygon(*[c2[k] for k in idx],
                           fill_color=TISSUE_COL, fill_opacity=tissue_opacity,
                           stroke_color=TISSUE_COL, stroke_width=1.8, stroke_opacity=0.55)
            g.add(poly)
        # Cells sorted back-to-front
        cell_order = np.argsort(pz)
        for ci in cell_order:
            depth_f = np.clip((pz[ci] + 1.5) / 3.0, 0.35, 1.0)
            r = cell_r * (0.8 + 0.32 * depth_f)
            d = Circle(radius=r, color=CELL_COL, fill_color=CELL_COL,
                       fill_opacity=0.55 + 0.4 * depth_f, stroke_width=0.6,
                       stroke_color=TEXT, stroke_opacity=0.25 * depth_f).move_to(p2[ci])
            g.add(d)
        # Crisp outer edges
        for a, b in edges:
            line = Line(c2[a], c2[b], color=TISSUE_COL, stroke_width=2.6, stroke_opacity=0.9)
            g.add(line)
        return g

    return always_redraw(_draw)


# ------------------------------------------------------------------ corner level badge
def level_badge(level_index):
    """Mini HopLadder badge fixed in top-left safe zone: x in [-6.3, -3.6], y in [1.7, 3.5]."""
    x = -6.0
    half = 0.22
    y_bot = 1.92
    sp = 0.42
    n = 4
    top = y_bot + (n - 1) * sp
    rails = VGroup(
        Line([x - half, y_bot - 0.14, 0], [x - half, top + 0.22, 0], color=TEXT, stroke_width=3.0),
        Line([x + half, y_bot - 0.14, 0], [x + half, top + 0.22, 0], color=TEXT, stroke_width=3.0),
    )
    rungs = VGroup(*[
        Line([x - half, y_bot + i * sp, 0], [x + half, y_bot + i * sp, 0], color=TEXT, stroke_width=4.0)
        for i in range(n)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold_bar = Line([x - half * 0.85, y_bot + level_index * sp, 0],
                    [x + half * 0.85, y_bot + level_index * sp, 0],
                    color=GOLD, stroke_width=5.0)
    gold_bar.layout_ok = True
    hx = hex_mascot(0.36)
    hx.layout_ok = True
    hx.move_to([x, y_bot + level_index * sp + hx.height / 2 + 0.03, 0])
    # Level name to the right in GOLD, bold, size 32 (capped softly if wider than box)
    lab = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    max_lab_w = 1.85
    if lab.width > max_lab_w:
        lab = T(LEVEL_NAMES[level_index], size=max(24, 32 * max_lab_w / lab.width), color=GOLD, weight=BOLD)
    lab.move_to([x + half + 0.18, y_bot + level_index * sp + 0.02, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold_bar, hx, lab)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_bar
    g.hex = hx
    g.label = lab
    g.rung_y = lambda i: y_bot + i * sp
    g.stand = lambda i: np.array([x, y_bot + i * sp + hx.height / 2 + 0.03, 0])
    g.x = x
    g.half = half
    return g


def hop_badge(scene, badge, new_index, run_time=0.6):
    """Animate Hex hopping up one rung, gold moving, level name swapping, gentle pulse."""
    new_lab = T(LEVEL_NAMES[new_index], size=32, color=GOLD, weight=BOLD)
    max_lab_w = 1.85
    if new_lab.width > max_lab_w:
        new_lab = T(LEVEL_NAMES[new_index], size=max(24, 32 * max_lab_w / new_lab.width), color=GOLD, weight=BOLD)
    new_lab.move_to([badge.x + badge.half + 0.18, badge.rung_y(new_index) + 0.02, 0], aligned_edge=LEFT)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(badge.stand(new_index)),
        badge.gold.animate.move_to([badge.x, badge.rung_y(new_index), 0]),
        swap(badge.label, new_lab, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_lab
    badge.submobjects[4] = new_lab
    scene.play(
        badge.hex.animate.shift(DOWN * 0.04),
        rate_func=there_and_back,
        run_time=0.16,
    )


# ------------------------------------------------------------------ tube helper (shared across scenes)
def make_tube(width=1.8, height=4.0, liquid_frac=0.65, center=ORIGIN, tube_col=NEUTRAL_COL,
              liquid_col=TISSUE_COL, liquid_op=0.28, stroke_w=3.6):
    """Clear cylindrical tube with bottom cap, liquid fill, and top rim."""
    c = np.array(center, dtype=float)
    w, h = width, height
    bot_y = c[1] - h / 2
    top_y = c[1] + h / 2
    liq_h = max(0.08, h * liquid_frac)
    liq = Rectangle(width=w - 0.08, height=liq_h,
                    fill_color=liquid_col, fill_opacity=liquid_op, stroke_width=0)
    liq.move_to([c[0], bot_y + liq_h / 2 + 0.04, 0])
    meniscus = Line([c[0] - w / 2 + 0.04, bot_y + liq_h + 0.04, 0],
                    [c[0] + w / 2 - 0.04, bot_y + liq_h + 0.04, 0],
                    color=CELL_COL, stroke_width=2.0, stroke_opacity=0.65)
    body = RoundedRectangle(corner_radius=0.18, width=w, height=h,
                            stroke_color=tube_col, stroke_width=stroke_w, fill_opacity=0.0)
    body.move_to(c)
    rim = Line([c[0] - w / 2 - 0.12, top_y, 0], [c[0] + w / 2 + 0.12, top_y, 0],
               color=tube_col, stroke_width=stroke_w + 1.2)
    g = VGroup(liq, meniscus, body, rim)
    g.liq = liq
    g.meniscus = meniscus
    g.body = body
    g.rim = rim
    g.inner_rect = (c[0] - w / 2 + 0.16, c[0] + w / 2 - 0.16,
                    bot_y + 0.16, bot_y + liq_h - 0.08)
    return g


def tube_dots(tube, n, seed=11, r=0.075, color=CELL_COL, opacity=0.9):
    """Deterministic uniformly scattered dots inside tube liquid."""
    rng = np.random.default_rng(seed)
    x0, x1, y0, y1 = tube.inner_rect
    xs = rng.uniform(x0, x1, size=n)
    ys = rng.uniform(y0, y1, size=n)
    return VGroup(*[
        Dot([x, y, 0], radius=r, color=color, fill_opacity=opacity)
        for x, y in zip(xs, ys)
    ])


# ================================================================== S00 HOOK
class S00G7Hook(SpokenScene):
    def construct(self):
        ang = ValueTracker(0.42)
        block = build_tissue_block(ang, center=np.array([-0.3, 0.0, 0.0]), scale=1.82)
        tag = scope_tag("schematic")
        self.add(block, tag)

        # Continuous slow rotation throughout the hook
        def spin(m, dt):
            ang.increment_value(0.24 * dt)
        spinner = VMobject()
        spinner.add_updater(spin)
        self.add(spinner)

        self.at("packed unevenly")
        # Small GREEN sampling frame glides once over the dense corner, then sparse region
        sframe = RoundedRectangle(corner_radius=0.08, width=1.15, height=1.15,
                                  stroke_color=SAMPLE_COL, stroke_width=4.5, fill_color=SAMPLE_COL, fill_opacity=0.10)
        sframe.move_to([0.9, 1.15, 0])
        self.play(FadeIn(sframe), run_time=0.45)

        self.at("how can scientists")
        self.play(sframe.animate.move_to([-1.2, -0.9, 0]), run_time=1.35, rate_func=smooth)

        self.at("without being fooled")
        qchip = chip("?", color=SAMPLE_COL, size=48, pad=0.32, fill_opacity=0.18)
        qchip.move_to([3.8, 0.25, 0])
        self.play(FadeIn(qchip, shift=LEFT * 0.2), run_time=0.45)

        self.finish()


# ================================================================== S01 TITLE
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Counting Cells in Tissue:\nStereology and the Isotropic Fractionator"


# ================================================================== S02 GRADE 7 ANALOGY
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        ang = ValueTracker(0.95)
        block = build_tissue_block(ang, center=np.array([-1.6, -0.15, 0.0]), scale=1.62)
        tag = scope_tag("schematic")
        self.add(badge, block, tag)

        def spin(m, dt):
            ang.increment_value(0.22 * dt)
        spinner = VMobject()
        spinner.add_updater(spin)
        self.add(spinner)

        self.at("stereology")
        lab_st = chip("stereology", color=TISSUE_COL, size=30, pad=0.22)
        lab_st.move_to([3.2, 0.75, 0])
        self.play(FadeIn(lab_st, shift=LEFT * 0.15), run_time=0.45)

        self.at("isotropic fractionator")
        lab_if = chip("isotropic fractionator", color=CELL_COL, size=30, pad=0.22)
        lab_if.move_to([3.2, -0.75, 0])
        self.play(FadeIn(lab_if, shift=LEFT * 0.15), run_time=0.45)

        self.at("think of raisins")
        spinner.clear_updaters()
        self.play(FadeOut(VGroup(block, lab_st, lab_if)), run_time=0.45)

        # Build GRAY bread loaf with exact 500 raisins: 50 inside 10 patches covering 1/10 area
        loaf_w, loaf_h = 8.4, 3.9
        loaf_c = np.array([-0.25, -0.25, 0.0])
        loaf = RoundedRectangle(corner_radius=1.1, width=loaf_w, height=loaf_h,
                                stroke_color=NEUTRAL_COL, stroke_width=4.0,
                                fill_color=NEUTRAL_COL, fill_opacity=0.24).move_to(loaf_c)

        # 10 evenly spaced patches (5 cols x 2 rows) from a random start offset
        rng = np.random.default_rng(42)
        pw, ph = 0.85, 0.80
        x_starts = loaf_c[0] - 3.05 + np.arange(5) * 1.52 + rng.uniform(-0.08, 0.08)
        y_starts = loaf_c[1] - 0.85 + np.arange(2) * 1.65 + rng.uniform(-0.08, 0.08)
        patch_centers = [(xs, ys) for ys in y_starts for xs in x_starts]
        # Exact counts inside the 10 patches sum to 50 (unevenly clumped toward left!)
        patch_counts = [11, 7, 4, 3, 2, 9, 6, 3, 3, 2]  # sum = 50
        in_pts = []
        for (px, py), cnt in zip(patch_centers, patch_counts):
            for _ in range(cnt):
                in_pts.append([px + rng.uniform(-pw / 2 + 0.08, pw / 2 - 0.08),
                               py + rng.uniform(-ph / 2 + 0.08, ph / 2 - 0.08), 0.0])
        in_dots = VGroup(*[Dot(p, radius=0.06, color=CELL_COL, fill_opacity=0.95) for p in in_pts])

        # Dense clump on the left for "one spot misleads" + scattered outside raisins (total 450 outside)
        clump_center = np.array([loaf_c[0] - 2.45, loaf_c[1] + 0.1, 0.0])
        out_pts = []
        for _ in range(110):
            dx, dy = rng.normal(0, 0.42, size=2)
            out_pts.append([clump_center[0] + dx, clump_center[1] + dy, 0.0])
        for _ in range(340):
            x = loaf_c[0] + rng.uniform(-loaf_w / 2 + 0.5, loaf_w / 2 - 0.5)
            y = loaf_c[1] + rng.uniform(-loaf_h / 2 + 0.4, loaf_h / 2 - 0.4)
            if ((x - loaf_c[0]) / (loaf_w / 2 - 0.25)) ** 2 + ((y - loaf_c[1]) / (loaf_h / 2 - 0.2)) ** 2 <= 1.15:
                out_pts.append([x, y, 0.0])
        out_dots = VGroup(*[Dot(p, radius=0.048, color=CELL_COL, fill_opacity=0.58) for p in out_pts])
        loaf_label = T("bread loaf (schematic)", size=26, color=NEUTRAL_COL).move_to([2.7, loaf_c[1] + loaf_h / 2 + 0.34, 0])
        self.play(FadeIn(loaf), FadeIn(out_dots), FadeIn(in_dots), FadeIn(loaf_label), run_time=0.8)

        self.at("one spot misleads")
        bad_ring = Circle(radius=0.85, color=WARN_COL, stroke_width=5.2,
                          fill_color=WARN_COL, fill_opacity=0.14).move_to(clump_center)
        bad_lab = T("one clump misleads", size=28, color=WARN_COL, weight=BOLD).move_to([-1.4, loaf_c[1] + loaf_h / 2 + 0.34, 0])
        bad_arrow = Line(bad_lab.get_bottom() + DOWN * 0.05, bad_ring.get_top() + UP * 0.06, color=WARN_COL, stroke_width=3.0)
        self.play(Create(bad_ring), Create(bad_arrow), FadeIn(bad_lab), run_time=0.55)

        self.at("spots spread through")
        patches = VGroup(*[
            Rectangle(width=pw, height=ph, stroke_color=SAMPLE_COL, stroke_width=3.8,
                      fill_color=SAMPLE_COL, fill_opacity=0.16).move_to([px, py, 0])
            for px, py in patch_centers
        ])
        self.play(FadeOut(VGroup(bad_ring, bad_arrow, bad_lab)), run_time=0.3)
        self.play(LaggedStart(*[Create(p) for p in patches], lag_ratio=0.06), run_time=1.0)
        frac_lab = T("1/10\nof loaf", size=26, color=SAMPLE_COL, weight=BOLD).next_to(loaf, RIGHT, buff=0.22)
        self.play(FadeIn(frac_lab), run_time=0.35)

        self.at("fifty raisins")
        cnt = ValueTracker(0)
        cnt_lbl = always_redraw(lambda: M(f"count = {int(round(cnt.get_value()))}", 32, CELL_COL)
                                .move_to([-2.5, -2.95, 0]))
        self.add(cnt_lbl)
        self.play(cnt.animate.set_value(50), in_dots.animate.set_color(SAMPLE_COL), run_time=1.1, rate_func=linear)

        self.at("times ten")
        eq = M("50 × 10 ≈ 500", 36, TEXT).move_to([1.9, -2.95, 0])
        est_sub = T("estimated total", size=24, color=SAMPLE_COL).next_to(eq, UP, buff=0.14)
        self.play(Write(eq), FadeIn(est_sub), run_time=0.75)

        self.finish()


# ================================================================== S03 HIGH SCHOOL STEREOLOGY
class S03HsStereology(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        ang = ValueTracker(0.55)
        block = build_tissue_block(ang, center=np.array([-0.15, 0.0, 0.0]), scale=1.65)
        tag = scope_tag("schematic")
        self.add(badge, block, tag)

        # Cue from TASK.md: hop from Grade 7 to High school on "stereology keeps the"
        self.at("stereology keeps the")
        hop_badge(self, badge, 1, run_time=0.6)

        st_lab = T("stereology", size=30, color=TISSUE_COL, weight=BOLD).move_to([3.3, 2.35, 0])
        self.play(FadeIn(st_lab), run_time=0.35)

        self.at("cut thin slices")
        # Build 5 thin depth-sorted SLATE-BLUE slices, each keeping HOOK_CELLS in its x-bin
        slice_x = np.linspace(-3.3, 3.0, 5)
        sw, sh = 1.15, 3.15
        bins = np.linspace(-1.0, 1.0, 6)
        slices = VGroup()
        for i in range(5):
            sl = RoundedRectangle(corner_radius=0.08, width=sw, height=sh,
                                  stroke_color=TISSUE_COL, stroke_width=2.8,
                                  fill_color=TISSUE_COL, fill_opacity=0.18).move_to([slice_x[i], -0.1, 0])
            mask = (HOOK_CELLS[:, 0] >= bins[i]) & (HOOK_CELLS[:, 0] < bins[i + 1])
            dots = VGroup()
            for pt in HOOK_CELLS[mask]:
                dx = pt[2] * 0.42
                dy = pt[1] * 1.32
                dots.add(Dot([slice_x[i] + dx, -0.1 + dy, 0], radius=0.055, color=CELL_COL, fill_opacity=0.9))
            g = VGroup(sl, dots)
            slices.add(g)
        self.play(ReplacementTransform(block, slices), run_time=1.0)

        self.at("evenly spaced spots")
        # Random start marker on slice 0, then evenly spaced GREEN frames on slices 0, 2, 4
        start_y = -0.1 + 0.55
        frames = VGroup()
        for idx, fy in [(0, start_y), (2, -0.1), (4, -0.1 - 0.55)]:
            f = Rectangle(width=0.72, height=0.72, stroke_color=SAMPLE_COL, stroke_width=4.0,
                          fill_color=SAMPLE_COL, fill_opacity=0.12).move_to([slice_x[idx], fy, 0])
            frames.add(f)
        self.play(Create(frames[0]), run_time=0.4)
        self.play(LaggedStart(Create(frames[1]), Create(frames[2]), lag_ratio=0.35), run_time=0.8)

        self.at("count each nucleus")
        # Slide stack left & fade slightly; show enlarged adjacent slice pair at right
        stack_grp = VGroup(slices, frames)
        self.play(stack_grp.animate.scale(0.58).move_to([-3.6, -0.25, 0]), run_time=0.7)

        pair_c = np.array([2.2, 0.0, 0.0])
        p1 = RoundedRectangle(corner_radius=0.12, width=2.1, height=3.1,
                              stroke_color=TISSUE_COL, stroke_width=3.2,
                              fill_color=TISSUE_COL, fill_opacity=0.20).move_to(pair_c + LEFT * 1.35)
        p2 = RoundedRectangle(corner_radius=0.12, width=2.1, height=3.1,
                              stroke_color=TISSUE_COL, stroke_width=3.2,
                              fill_color=TISSUE_COL, fill_opacity=0.20).move_to(pair_c + RIGHT * 1.35)
        p1_lab = T("slice 1", size=24, color=NEUTRAL_COL).next_to(p1, UP, buff=0.15)
        p2_lab = T("slice 2", size=24, color=NEUTRAL_COL).next_to(p2, UP, buff=0.15)
        # Same nucleus appears at the boundary of both slices
        nuc1 = Circle(radius=0.28, color=CELL_COL, fill_color=CELL_COL, fill_opacity=0.9, stroke_width=2).move_to(p1.get_center() + RIGHT * 0.48)
        nuc2 = Circle(radius=0.28, color=CELL_COL, fill_color=CELL_COL, fill_opacity=0.9, stroke_width=2).move_to(p2.get_center() + LEFT * 0.48)
        self.play(FadeIn(VGroup(p1, p2, p1_lab, p2_lab, nuc1, nuc2)), run_time=0.55)

        chk = T("✓ count +1", size=28, color=SAMPLE_COL, weight=BOLD).next_to(p1, DOWN, buff=0.22)
        cnt_box = M("tally: 1", 32, CELL_COL).move_to([2.2, -2.55, 0])
        self.play(FadeIn(chk), FadeIn(cnt_box), nuc1.animate.set_stroke(SAMPLE_COL, 5), run_time=0.45)

        self.at("first appears")
        skip = T("✗ already counted", size=26, color=WARN_COL, weight=BOLD).next_to(p2, DOWN, buff=0.22)
        self.play(FadeIn(skip), nuc2.animate.set_stroke(WARN_COL, 5), run_time=0.45)

        self.at("divide by the fraction")
        self.play(FadeOut(VGroup(p1, p2, p1_lab, p2_lab, nuc1, nuc2, chk, skip, cnt_box)),
                  stack_grp.animate.scale(1 / 0.58).move_to([-0.15, 0.1, 0]), run_time=0.7)
        frac_tag = chip("1/10 of volume", color=SAMPLE_COL, size=26, pad=0.16).move_to([0.0, 2.35, 0])
        eq = M("count ÷ 1/10 = total", 36, TEXT).move_to([0.0, -2.75, 0])
        self.play(FadeIn(frac_tag), Write(eq), run_time=0.65)

        self.finish()


# ================================================================== S04 HIGH SCHOOL FRACTIONATOR
class S04HsFractionator(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        # Quick carryover slice stack shrinking while clock spins
        mini_slices = VGroup(*[
            RoundedRectangle(corner_radius=0.06, width=0.55, height=1.8,
                             stroke_color=TISSUE_COL, stroke_width=2.2,
                             fill_color=TISSUE_COL, fill_opacity=0.22).move_to([-2.4 + i * 0.72, 0.1, 0])
            for i in range(5)
        ])
        self.add(badge, mini_slices, tag)

        # Clock icon spinning fast
        clock_c = np.array([2.8, 0.1, 0.0])
        clk = Circle(radius=1.05, color=NEUTRAL_COL, stroke_width=4.5,
                     fill_color=NEUTRAL_COL, fill_opacity=0.12).move_to(clock_c)
        ticks = VGroup(*[
            Line(clock_c + 0.80 * np.array([np.cos(a), np.sin(a), 0]),
                 clock_c + 0.96 * np.array([np.cos(a), np.sin(a), 0]),
                 color=TEXT, stroke_width=3.0)
            for a in np.linspace(0, TAU, 12, endpoint=False)
        ])
        minute_hand = Line(clock_c, clock_c + UP * 0.78, color=WARN_COL, stroke_width=5.0)
        hour_hand = Line(clock_c, clock_c + np.array([0.34, 0.34, 0.0]), color=TEXT, stroke_width=5.5)
        pivot = Dot(clock_c, radius=0.075, color=TEXT)
        slow_lab = T("slicing is slow", size=28, color=WARN_COL, weight=BOLD).next_to(clk, DOWN, buff=0.28)
        self.play(FadeIn(VGroup(clk, ticks, hour_hand, minute_hand, pivot, slow_lab)), run_time=0.25)
        self.play(mini_slices.animate.scale(0.55).move_to([-3.6, 0.1, 0]),
                  Rotate(minute_hand, angle=-TAU * 2.5, about_point=clock_c),
                  Rotate(hour_hand, angle=-TAU * 2.5 / 12, about_point=clock_c),
                  run_time=1.2, rate_func=linear)

        self.at("isotropic fractionator")
        tube = make_tube(width=2.3, height=3.9, liquid_frac=0.68, center=np.array([-1.6, -0.35, 0.0]))
        tube_lab = T("isotropic\nfractionator", size=28, color=CELL_COL, weight=BOLD).move_to([-1.6, 2.42, 0.0])
        small_block = RoundedRectangle(corner_radius=0.1, width=0.95, height=0.85,
                                       stroke_color=TISSUE_COL, stroke_width=2.5,
                                       fill_color=TISSUE_COL, fill_opacity=0.55).move_to([-1.6, 1.05, 0])
        self.play(FadeOut(VGroup(mini_slices, clk, ticks, hour_hand, minute_hand, pivot, slow_lab)),
                  FadeIn(tube), FadeIn(tube_lab), FadeIn(small_block), run_time=0.55)
        self.play(small_block.animate.move_to([-1.6, -0.9, 0]), run_time=0.55, rate_func=rush_into)

        self.at("detergent dissolves")
        # Zoom panel showing cells with nuclei; tissue & bodies dissolve leaving nuclei free
        rng = np.random.default_rng(19)
        x0, x1, y0, y1 = tube.inner_rect
        n_nuc = 30
        nuc_pts = np.column_stack([rng.uniform(x0 + 0.1, x1 - 0.1, n_nuc),
                                   rng.uniform(y0 + 0.1, y0 + 1.15, n_nuc),
                                   np.zeros(n_nuc)])
        bodies = VGroup(*[Circle(radius=0.14, color=TISSUE_COL, fill_color=TISSUE_COL, fill_opacity=0.45,
                                 stroke_width=1.5).move_to(p) for p in nuc_pts])
        nuclei = VGroup(*[Dot(p, radius=0.068, color=CELL_COL, fill_opacity=0.95) for p in nuc_pts])
        det_lab = T("detergent dissolves tissue", size=26, color=TISSUE_COL).move_to([2.8, 1.5, 0])
        self.play(ReplacementTransform(small_block, bodies), FadeIn(nuclei), FadeIn(det_lab), run_time=0.6)
        self.play(FadeOut(bodies), run_time=0.9)

        self.at("stirring makes the mix")
        # Swirl smoothly and spread nuclei randomly across the FULL liquid volume
        target_pts = np.column_stack([rng.uniform(x0 + 0.08, x1 - 0.08, n_nuc),
                                      rng.uniform(y0 + 0.08, y1 - 0.06, n_nuc),
                                      np.zeros(n_nuc)])
        mix_lab = T("isotropic (uniform mix)", size=26, color=CELL_COL).move_to([2.8, 1.5, 0])
        self.play(swap(det_lab, mix_lab, run_time=0.5),
                  *[nuclei[i].animate(path_arc=1.2 if i % 2 == 0 else -1.2).move_to(target_pts[i])
                    for i in range(n_nuc)],
                  run_time=1.8, rate_func=smooth)

        self.at("drops represent")
        # GREEN pipette takes 3 equal-volume drops: counts 9, 10, 11
        pip = VGroup(
            Line([-1.6, 1.85, 0], [-1.6, 0.65, 0], color=SAMPLE_COL, stroke_width=6),
            Polygon([-1.72, 0.65, 0], [-1.48, 0.65, 0], [-1.6, 0.25, 0],
                    color=SAMPLE_COL, fill_color=SAMPLE_COL, fill_opacity=0.9)
        )
        drops = VGroup()
        drop_counts = [9, 10, 11]
        for j, dc in enumerate(drop_counts):
            cx = 1.65 + j * 1.7
            circ = Circle(radius=0.58, stroke_color=SAMPLE_COL, stroke_width=3.2,
                          fill_color=TISSUE_COL, fill_opacity=0.14).move_to([cx, -0.35, 0])
            drng = np.random.default_rng(100 + j)
            ddots = VGroup()
            for _ in range(dc):
                ang = drng.uniform(0, TAU)
                rad = drng.uniform(0.05, 0.40)
                ddots.add(Dot([cx + rad * np.cos(ang), -0.35 + rad * np.sin(ang), 0],
                              radius=0.055, color=CELL_COL))
            dlbl = M(str(dc), 30, CELL_COL).next_to(circ, DOWN, buff=0.16)
            drops.add(VGroup(circ, ddots, dlbl))
        self.play(FadeIn(pip, shift=DOWN * 0.25), run_time=0.45)
        self.play(LaggedStart(*[FadeIn(d, shift=RIGHT * 0.2) for d in drops], lag_ratio=0.25), run_time=1.0)

        self.at("glowing tags")
        # About half gain AMBER halos and a separate AMBER tally
        tagged_idx = [i for i in range(n_nuc) if i % 2 == 0]  # 15 tagged out of 30
        halos = VGroup(*[
            Circle(radius=0.125, color=TAG_COL, stroke_width=2.8, fill_color=TAG_COL, fill_opacity=0.22)
            .move_to(nuclei[i].get_center())
            for i in tagged_idx
        ])
        tag_tally = M(f"tagged = {len(tagged_idx)}", 28, TAG_COL).move_to([3.35, -2.05, 0])
        tot_tally = M(f"all nuclei = {n_nuc}", 28, CELL_COL).move_to([3.35, -2.55, 0])
        self.play(FadeOut(pip), FadeIn(halos), FadeIn(tag_tally), FadeIn(tot_tally), run_time=0.8)

        self.finish()


# ================================================================== S05 HIGH SCHOOL USES
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        tube = make_tube(width=1.65, height=3.6, liquid_frac=0.68, center=np.array([-4.5, -0.35, 0.0]))
        dots = tube_dots(tube, 22, seed=25, r=0.06)
        self.add(badge, tube, dots, tag)

        # Gentle clamped drift inside tube for life
        _x0, _x1, _y0, _y1 = tube.inner_rect
        _base_s5 = [d.get_center().copy() for d in dots]
        _t_s5 = [0.0]
        def gently_drift(m, dt):
            _t_s5[0] += dt
            for i, d in enumerate(m):
                bx, by, _ = _base_s5[i]
                ny = float(np.clip(by + 0.05 * np.sin(1.6 * _t_s5[0] + i * 0.9), _y0, _y1))
                d.move_to([bx, ny, 0])
        dots.add_updater(gently_drift)

        self.at("pathologists")
        # Stained glass microscope slide
        slide = VGroup(
            RoundedRectangle(corner_radius=0.08, width=2.3, height=1.05,
                             stroke_color=NEUTRAL_COL, stroke_width=3.0,
                             fill_color=TEXT, fill_opacity=0.08),
            Circle(radius=0.32, color=TISSUE_COL, fill_color=TISSUE_COL, fill_opacity=0.45, stroke_width=2),
            Dot(radius=0.07, color=CELL_COL),
            Dot(LEFT * 0.14 + UP * 0.1, radius=0.06, color=CELL_COL),
        ).move_to([-1.2, 0.0, 0])
        lab1 = T("pathologist", size=28, color=TEXT, weight=BOLD).next_to(slide, DOWN, buff=0.25)
        self.play(FadeIn(slide, shift=UP * 0.15), FadeIn(lab1), run_time=0.45)

        self.at("toxicologists")
        # Specimen vial holding small SLATE-BLUE tissue cube
        vial = VGroup(
            RoundedRectangle(corner_radius=0.14, width=1.1, height=1.65,
                             stroke_color=NEUTRAL_COL, stroke_width=3.0, fill_opacity=0.05),
            Rectangle(width=1.22, height=0.28, color=NEUTRAL_COL, fill_color=NEUTRAL_COL, fill_opacity=0.55)
            .shift(UP * 0.85),
            Rectangle(width=0.55, height=0.48, color=TISSUE_COL, fill_color=TISSUE_COL, fill_opacity=0.65)
            .shift(DOWN * 0.42),
        ).move_to([1.65, 0.0, 0])
        lab2 = T("toxicologist", size=28, color=TEXT, weight=BOLD).next_to(vial, DOWN, buff=0.25)
        self.play(FadeIn(vial, shift=UP * 0.15), FadeIn(lab2), run_time=0.45)

        self.at("neuroscientists")
        # GREEN gridded counting slide
        grid_lines = VGroup(
            *[Line([-0.75 + i * 0.375, -0.55, 0], [-0.75 + i * 0.375, 0.55, 0], color=SAMPLE_COL, stroke_width=2.0) for i in range(5)],
            *[Line([-0.75, -0.55 + j * 0.366, 0], [0.75, -0.55 + j * 0.366, 0], color=SAMPLE_COL, stroke_width=2.0) for j in range(4)],
        )
        cslide = VGroup(
            RoundedRectangle(corner_radius=0.08, width=2.2, height=1.45,
                             stroke_color=SAMPLE_COL, stroke_width=3.0, fill_color=SAMPLE_COL, fill_opacity=0.08),
            grid_lines,
        ).move_to([4.5, 0.0, 0])
        lab3 = T("neuroscientist", size=28, color=TEXT, weight=BOLD).next_to(cslide, DOWN, buff=0.25)
        self.play(FadeIn(cslide, shift=UP * 0.15), FadeIn(lab3), run_time=0.45)

        self.finish()


# ================================================================== S06 COLLEGE READOUT
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # 3D perspective GREEN-gridded counting chamber with visible depth
        c = np.array([-1.25, -0.1, 0.0])
        w, h, d_x, d_y = 4.0, 2.25, 0.85, 0.62
        front = Polygon(c + [-w/2, -h/2, 0], c + [w/2, -h/2, 0],
                        c + [w/2, h/2, 0], c + [-w/2, h/2, 0],
                        stroke_color=SAMPLE_COL, stroke_width=3.8, fill_color=SAMPLE_COL, fill_opacity=0.14)
        back = front.copy().shift(RIGHT * d_x + UP * d_y).set_stroke(opacity=0.5).set_fill(opacity=0.06)
        edges = VGroup(*[
            Line(front.get_vertices()[i], back.get_vertices()[i], color=SAMPLE_COL, stroke_width=2.6)
            for i in range(4)
        ])
        grid = VGroup(
            *[Line(c + [-w/2 + i * w/4, -h/2, 0], c + [-w/2 + i * w/4, h/2, 0], color=SAMPLE_COL, stroke_width=2.0, stroke_opacity=0.7) for i in range(1, 4)],
            *[Line(c + [-w/2, -h/2 + j * h/2, 0], c + [w/2, -h/2 + j * h/2, 0], color=SAMPLE_COL, stroke_width=2.0, stroke_opacity=0.7) for j in range(1, 2)],
        )
        rng = np.random.default_rng(31)
        n_ch = 12
        ch_dots = VGroup(*[
            Dot([c[0] + rng.uniform(-w/2 + 0.35, w/2 - 0.35),
                 c[1] + rng.uniform(-h/2 + 0.3, h/2 - 0.3), 0],
                radius=0.105, color=CELL_COL, fill_opacity=0.95)
            for _ in range(n_ch)
        ])
        vol_lab = T("known volume", size=28, color=SAMPLE_COL, weight=BOLD).next_to(back, UP, buff=0.18)
        chamber = VGroup(back, edges, front, grid, ch_dots, vol_lab)
        self.add(chamber)

        # Hop High school -> College on "count nuclei in"
        self.at("count nuclei in")
        hop_badge(self, badge, 2, run_time=0.6)

        tally = ValueTracker(0)
        tally_txt = always_redraw(lambda: M(f"nuclei = {int(round(tally.get_value()))}", 30, CELL_COL)
                                  .move_to([3.95, 0.15, 0]))
        self.add(tally_txt)
        self.play(
            tally.animate.set_value(n_ch),
            LaggedStart(*[d.animate.set_color(SAMPLE_COL) for d in ch_dots], lag_ratio=0.06),
            run_time=1.3, rate_func=linear,
        )
        self.play(ch_dots.animate.set_color(CELL_COL), run_time=0.35)

        self.at("divide for density")
        eq1 = M("density = nuclei ÷ volume", 34, TEXT).move_to([0.0, -2.55, 0])
        self.play(Write(eq1), run_time=0.7)

        self.at("multiply density")
        self.play(FadeOut(VGroup(chamber, tally_txt, eq1)), run_time=0.45)
        tube = make_tube(width=2.15, height=3.9, liquid_frac=0.72, center=np.array([-3.0, 0.05, 0.0]))
        dots = tube_dots(tube, 32, seed=33, r=0.075)
        br = BraceBetweenPoints(tube.liq.get_corner(DR) + RIGHT * 0.15,
                                tube.liq.get_corner(UR) + RIGHT * 0.15,
                                direction=RIGHT, color=SAMPLE_COL)
        liq_lab = T("total liquid\nvolume", size=26, color=SAMPLE_COL, weight=BOLD).next_to(br, RIGHT, buff=0.18)
        eq2 = M("total nuclei = density × volume", 34, TEXT).move_to([0.0, -2.65, 0])
        self.play(FadeIn(VGroup(tube, dots, br, liq_lab)), Write(eq2), run_time=0.8)
        t_s6 = [0.0]
        def _drift_s6(m, dt):
            t_s6[0] += dt
            for i, d in enumerate(m):
                d.shift(UP * 0.018 * np.sin(1.9 * t_s6[0] + i * 0.7))
        dots.add_updater(_drift_s6)

        self.at("most cells have one")
        inset_c = np.array([4.0, 0.35, 0.0])
        cell_ring = Circle(radius=0.72, stroke_color=CELL_COL, stroke_width=3.8,
                           fill_color=CELL_COL, fill_opacity=0.18).move_to(inset_c)
        nuc_in = Circle(radius=0.24, stroke_color=CELL_COL, stroke_width=2.0,
                        fill_color=CELL_COL, fill_opacity=0.95).move_to(inset_c)
        eq_cell = T("1 nucleus = 1 cell", size=26, color=CELL_COL, weight=BOLD).next_to(cell_ring, DOWN, buff=0.24)
        self.play(FadeIn(VGroup(cell_ring, nuc_in, eq_cell)), run_time=0.6)

        self.finish()


# ================================================================== S07 & S08 & S09 PREDICT / PAUSE / ANSWER
def build_ab_tubes():
    """Exact geometry shared across S07, S08, S09: equal width, B liquid 5x A, A density 2x B."""
    # Tube height 4.2, A liquid frac = 0.16 (~0.67 units), B liquid frac = 0.80 (~3.36 units -> exact 5x!)
    tube_a = make_tube(width=2.0, height=4.2, liquid_frac=0.16, center=np.array([-2.6, 0.15, 0.0]))
    tube_b = make_tube(width=2.0, height=4.2, liquid_frac=0.80, center=np.array([2.6, 0.15, 0.0]))
    # Exact density ratio 2:1 -> A has 12 nuclei in 0.67, B has 30 nuclei in 3.36 (12/0.67 = 17.9, 30/3.36 = 8.93 -> exact 2:1!)
    dots_a = tube_dots(tube_a, 12, seed=71, r=0.068)
    dots_b = tube_dots(tube_b, 30, seed=72, r=0.068)
    lab_a = T("A", 38, TEXT, weight=BOLD).next_to(tube_a, UP, buff=0.18)
    lab_b = T("B", 38, TEXT, weight=BOLD).next_to(tube_b, UP, buff=0.18)
    data_a = VGroup(M("2 million/mL", 24, CELL_COL), M("2 mL", 24, NEUTRAL_COL)).arrange(DOWN, buff=0.08).next_to(tube_a, LEFT, buff=0.25)
    data_b = VGroup(M("1 million/mL", 24, CELL_COL), M("10 mL", 24, NEUTRAL_COL)).arrange(DOWN, buff=0.08).next_to(tube_b, RIGHT, buff=0.25)
    return VGroup(tube_a, tube_b, dots_a, dots_b, lab_a, lab_b, data_a, data_b), (tube_a, tube_b, dots_a, dots_b, data_a, data_b)


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        scene_grp, (ta, tb, da, db, data_a, data_b) = build_ab_tubes()
        self.add(badge, tag, ta.body, ta.rim, tb.body, tb.rim, lab_a := scene_grp[4], lab_b := scene_grp[5])

        self.at("sample a")
        self.play(GrowFromEdge(ta.liq, DOWN), FadeIn(ta.meniscus), FadeIn(da), FadeIn(data_a), run_time=1.0)
        _ax0, _ax1, _ay0, _ay1 = ta.inner_rect
        _base_a = [d.get_center().copy() for d in da]
        t_a = [0.0]
        def _drift_a(m, dt):
            t_a[0] += dt
            for i, d in enumerate(m):
                bx, by, _ = _base_a[i]
                ny = float(np.clip(by + 0.035 * np.sin(2.4 * t_a[0] + i * 0.8), _ay0, _ay1))
                d.move_to([bx, ny, 0])
        da.add_updater(_drift_a)

        self.at("sample b")
        self.play(GrowFromEdge(tb.liq, DOWN), FadeIn(tb.meniscus), FadeIn(db), FadeIn(data_b), run_time=1.4)
        _bx0, _bx1, _by0, _by1 = tb.inner_rect
        _base_b = [d.get_center().copy() for d in db]
        t_b = [0.0]
        def _drift_b(m, dt):
            t_b[0] += dt
            for i, d in enumerate(m):
                bx, by, _ = _base_b[i]
                ny = float(np.clip(by + 0.045 * np.sin(2.1 * t_b[0] + i * 0.6), _by0, _by1))
                d.move_to([bx, ny, 0])
        db.add_updater(_drift_b)

        self.at("which tissue had more")
        q = question_card("Which tissue had more cells?")
        self.play(FadeIn(q), run_time=0.5)

        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Which tissue had more cells?"
    SECONDS = 4.5
    RING_AT = (5.95, -2.25, 0)

    def backdrop(self):
        scene_grp, (ta, tb, da, db, data_a, data_b) = build_ab_tubes()
        # Faint twinkle so the frame is never dead while holding the question
        t = [0.0]
        def twinkle(m, dt):
            t[0] += dt
            for i, d in enumerate(m):
                d.set_opacity(0.62 + 0.35 * np.sin(2.4 * t[0] + i * 0.7))
        da.add_updater(twinkle)
        db.add_updater(twinkle)
        return VGroup(scene_grp, scope_tag("schematic"))


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        scene_grp, (ta, tb, da, db, data_a, data_b) = build_ab_tubes()
        self.add(badge, tag, scene_grp)

        self.at("sample b")
        win_ring = SurroundingRectangle(tb, color=SAMPLE_COL, stroke_width=5.0, buff=0.10, corner_radius=0.16)
        self.play(Create(win_ring), run_time=0.45)

        self.at("sample a holds")
        eq_a = M("2 million × 2\n= 4 million", 26, CELL_COL).move_to([-2.6, -2.65, 0])
        self.play(FadeOut(data_a), Write(eq_a), run_time=0.6)

        self.at("or four million")
        # Exact bar ratio 4:10 -> heights 1.28 and 3.20
        bar_a = Rectangle(width=1.45, height=1.28, fill_color=CELL_COL, fill_opacity=0.88,
                          stroke_color=CELL_COL, stroke_width=2.5).move_to([-2.6, -1.85 + 0.64, 0])
        bar_a_num = M("4M", 30, TEXT).next_to(bar_a, UP, buff=0.14)
        self.play(ReplacementTransform(VGroup(ta, da), bar_a), FadeIn(bar_a_num), run_time=0.65)

        self.at("sample b holds")
        eq_b = M("1 million × 10\n= 10 million", 26, CELL_COL).move_to([2.6, -2.65, 0])
        self.play(FadeOut(data_b), Write(eq_b), run_time=0.6)

        self.at("or ten million")
        bar_b = Rectangle(width=1.45, height=3.20, fill_color=CELL_COL, fill_opacity=0.88,
                          stroke_color=CELL_COL, stroke_width=2.5).move_to([2.6, -1.85 + 1.60, 0])
        bar_b_num = M("10M", 30, TEXT).next_to(bar_b, UP, buff=0.14)
        self.play(ReplacementTransform(VGroup(tb, db), bar_b), FadeOut(win_ring), FadeIn(bar_b_num), run_time=0.65)

        self.at("more than twice")
        br = BraceBetweenPoints(bar_b.get_corner(DR) + RIGHT * 0.2,
                                bar_b.get_corner(UR) + RIGHT * 0.2,
                                direction=RIGHT, color=SAMPLE_COL)
        br_lab = T("2.5× A", size=28, color=SAMPLE_COL, weight=BOLD).next_to(br, RIGHT, buff=0.18)
        self.play(GrowFromCenter(br), FadeIn(br_lab), run_time=0.55)

        self.finish()


# ================================================================== S10 GRADUATE CONTROLS
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        tube = make_tube(width=1.9, height=3.6, liquid_frac=0.68, center=np.array([-2.8, -0.15, 0.0]))
        dots = tube_dots(tube, 26, seed=101, r=0.068)
        self.add(badge, tag, tube, dots)

        # Hop College -> Graduate on "what could fool"
        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # 1. MIXING
        self.at("equal volume drops")
        bars_grp = VGroup()
        bar_base_y = -1.6
        for i, h in enumerate([1.44, 1.60, 1.76]):
            b = Rectangle(width=0.85, height=h, fill_color=CELL_COL, fill_opacity=0.88,
                          stroke_color=CELL_COL, stroke_width=2.0).move_to([1.4 + i * 1.35, bar_base_y + h / 2, 0])
            bars_grp.add(b)
        mix_title = T("1. mixing check", size=28, color=TEXT, weight=BOLD).move_to([2.75, 1.9, 0])
        self.play(FadeIn(mix_title), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars_grp], lag_ratio=0.15), run_time=0.75)

        self.at("big differences")
        # Morph to jagged bars with CORAL-RED warning outline
        bad_heights = [0.48, 2.75, 1.35]
        bad_bars = VGroup(*[
            Rectangle(width=0.85, height=h, fill_color=CELL_COL, fill_opacity=0.88,
                      stroke_color=WARN_COL, stroke_width=4.0).move_to([1.4 + i * 1.35, bar_base_y + h / 2, 0])
            for i, h in enumerate(bad_heights)
        ])
        warn_mix = T("uneven mixing!", size=26, color=WARN_COL, weight=BOLD).move_to([2.75, -2.2, 0])
        self.play(ReplacementTransform(bars_grp, bad_bars), FadeIn(warn_mix), run_time=0.65)

        # 2. LOSS
        self.at("losing nuclei")
        self.play(FadeOut(VGroup(mix_title, bad_bars, warn_mix)), run_time=0.35)
        loss_title = T("2. loss check", size=28, color=TEXT, weight=BOLD).move_to([2.75, 1.9, 0])
        tot_bar = Rectangle(width=1.4, height=2.6, fill_color=CELL_COL, fill_opacity=0.88,
                            stroke_color=CELL_COL, stroke_width=2.5).move_to([2.75, bar_base_y + 1.3, 0])
        self.play(FadeIn(loss_title), GrowFromEdge(tot_bar, DOWN), run_time=0.45)
        # Several nuclei slip out of the tube while total bar shrinks
        leaking = VGroup(*[dots[i] for i in range(6)])
        self.play(
            leaking.animate.shift(RIGHT * 1.3 + DOWN * 1.4).set_opacity(0.0),
            tot_bar.animate.stretch_to_fit_height(1.55).move_to([2.75, bar_base_y + 0.775, 0]),
            run_time=1.0,
        )
        low_lab = T("too low", size=28, color=WARN_COL, weight=BOLD).next_to(tot_bar, UP, buff=0.18)
        self.play(FadeIn(low_lab), run_time=0.35)

        # 3. TAG CONTROLS
        self.at("known target nuclei")
        self.play(FadeOut(VGroup(tube, dots, loss_title, tot_bar, low_lab)), run_time=0.4)
        tag_title = T("3. tag controls", size=28, color=TEXT, weight=BOLD).move_to([0.3, 2.25, 0])
        t_tgt = make_tube(width=1.8, height=3.2, liquid_frac=0.68, center=np.array([-1.9, -0.1, 0.0]),
                          liquid_col=TAG_COL, liquid_op=0.58)
        t_non = make_tube(width=1.8, height=3.2, liquid_frac=0.68, center=np.array([2.5, -0.1, 0.0]),
                          liquid_col=NEUTRAL_COL, liquid_op=0.22)
        l_tgt = T("known target", size=26, color=TEXT, weight=BOLD).next_to(t_tgt, DOWN, buff=0.22)
        l_non = T("known non-target", size=26, color=TEXT, weight=BOLD).next_to(t_non, DOWN, buff=0.22)
        self.play(FadeIn(VGroup(tag_title, t_tgt, t_non, l_tgt, l_non)), run_time=0.55)

        self.at("dark target")
        # Both flip wrong & get CORAL-RED warning outlines
        w_tgt = SurroundingRectangle(t_tgt, color=WARN_COL, stroke_width=4.5, buff=0.10, corner_radius=0.14)
        self.play(t_tgt.liq.animate.set_fill(NEUTRAL_COL, opacity=0.16), Create(w_tgt), run_time=0.45)

        self.at("glowing non")
        w_non = SurroundingRectangle(t_non, color=WARN_COL, stroke_width=4.5, buff=0.10, corner_radius=0.14)
        self.play(t_non.liq.animate.set_fill(TAG_COL, opacity=0.58), Create(w_non), run_time=0.45)

        self.at("tag miscounts")
        mis = T("tag miscounts", size=30, color=WARN_COL, weight=BOLD).move_to([0.3, -2.65, 0])
        self.play(FadeIn(mis), run_time=0.4)

        self.finish()


# ================================================================== S11 GRADUATE TIME
class S11GradTime(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Start with 3 SLATE-BLUE tissue blocks tagged stage 1, 2, 3
        blocks = VGroup()
        for i in range(3):
            cx = -3.4 + i * 3.4
            sq = RoundedRectangle(corner_radius=0.14, width=1.8, height=1.8,
                                  stroke_color=TISSUE_COL, stroke_width=3.2,
                                  fill_color=TISSUE_COL, fill_opacity=0.26).move_to([cx, 0.1, 0])
            lbl = T(f"stage {i + 1}", size=26, color=TEXT, weight=BOLD).next_to(sq, DOWN, buff=0.2)
            blocks.add(VGroup(sq, lbl))
        self.add(blocks)

        self.at("one snapshot")
        P = Plot(box=(-4.8, 0.7, -1.9, 1.45), xr=(0.5, 3.5), yr=(0, 100),
                 xticks=[(1, "1"), (2, "2"), (3, "3")], yticks=[(0, "0"), (50, "50"), (100, "100")],
                 xlabel="stage", ylabel="cells", color=NEUTRAL_COL, size=24, label_size=26)
        end_dot = Dot(P.pt(3.0, 35), radius=0.15, color=CELL_COL)
        end_halo = Circle(radius=0.22, color=CELL_COL, stroke_width=3.5, stroke_opacity=0.8).move_to(P.pt(3.0, 35))
        self.play(ReplacementTransform(blocks, P), FadeIn(end_dot), FadeIn(end_halo), run_time=0.75)
        pulse_t = [0.0]
        def pulse_end(m, dt):
            pulse_t[0] += dt
            f = 0.5 + 0.5 * np.sin(3.2 * pulse_t[0])
            m.set_stroke(opacity=0.25 + 0.7 * f, width=2.0 + 3.5 * f)
        end_halo.add_updater(pulse_end)

        self.at("did fewer cells form")
        low_pts = [P.pt(1.0, 22), P.pt(2.0, 28), P.pt(3.0, 35)]
        low_line = DashedVMobject(VMobject().set_points_as_corners(low_pts).set_stroke(CELL_COL, 3.8), num_dashes=16)
        low_lab = T("fewer formed", size=24, color=CELL_COL).move_to(P.pt(1.55, 11))
        self.play(Create(low_line), FadeIn(low_lab), run_time=1.35)

        self.at("form and die")
        hi_pts = [P.pt(1.0, 50), P.pt(1.85, 86), P.pt(3.0, 35)]
        hi_line = DashedVMobject(VMobject().set_points_smoothly(hi_pts).set_stroke(NEUTRAL_COL, 3.8), num_dashes=18)
        hi_lab = T("formed, then died", size=24, color=NEUTRAL_COL).move_to(P.pt(2.1, 93))
        self.play(Create(hi_line), FadeIn(hi_lab), run_time=1.6)

        self.at("picnotic nuclei")
        # Inset panel on right showing condensing nucleus
        panel = RoundedRectangle(corner_radius=0.14, width=4.6, height=3.8,
                                 stroke_color=NEUTRAL_COL, stroke_width=2.5,
                                 fill_color=NEUTRAL_COL, fill_opacity=0.06).move_to([3.9, 0.0, 0])
        c1 = Circle(radius=0.45, stroke_color=CELL_COL, stroke_width=2.5, fill_opacity=0.08).move_to([2.65, 0.8, 0])
        n1 = Circle(radius=0.26, color=CELL_COL, fill_color=CELL_COL, fill_opacity=0.85).move_to(c1)
        pyk_lab = T("pyknotic", size=24, color=CELL_COL, weight=BOLD).next_to(c1, RIGHT, buff=0.25)
        self.play(FadeIn(panel), FadeIn(VGroup(c1, n1, pyk_lab)), run_time=0.7)
        self.play(n1.animate.scale(0.32).set_fill("#1C5B60", opacity=1.0), run_time=2.6)

        self.at("quick or non")
        c2 = Circle(radius=0.38, stroke_color=WARN_COL, stroke_width=3.2).move_to([2.65, -0.4, 0])
        l2 = T("quick (missed)", size=22, color=WARN_COL).next_to(c2, RIGHT, buff=0.22)
        c3 = Circle(radius=0.38, stroke_color=WARN_COL, stroke_width=3.2).move_to([2.65, -1.35, 0])
        n3 = Circle(radius=0.18, color=CELL_COL, fill_color=CELL_COL, fill_opacity=0.9).move_to(c3)
        l3 = T("unchanged (missed)", size=22, color=WARN_COL).next_to(c3, RIGHT, buff=0.22)
        self.play(FadeIn(VGroup(c2, l2)), run_time=0.8)
        self.play(FadeIn(VGroup(c3, n3, l3)), run_time=1.0)

        self.at("count different animals")
        # Survivor points + division (+) and death (x) markers clear of the curve
        s_pts = VGroup(
            Dot(P.pt(1.0, 50), radius=0.13, color=CELL_COL),
            Dot(P.pt(2.0, 82), radius=0.13, color=CELL_COL),
            Dot(P.pt(3.0, 35), radius=0.13, color=CELL_COL),
            T("+", size=28, color=SAMPLE_COL, weight=BOLD).move_to(P.pt(1.18, 74)),
            T("×", size=28, color=WARN_COL, weight=BOLD).move_to(P.pt(2.72, 74)),
        )
        self.play(LaggedStart(*[FadeIn(m) for m in s_pts], lag_ratio=0.15), run_time=0.9)

        self.finish()


# ================================================================== S12 GRADUATE ENABLED
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        tb = make_tube(width=1.55, height=2.7, liquid_frac=0.72, center=np.array([-4.0, -0.1, 0.0]))
        td = tube_dots(tb, 18, seed=121, r=0.06)
        self.add(badge, tag, tb, td)

        self.at("human brain cell totals")
        lbl1 = T("brain cell totals", size=26, color=TEXT, weight=BOLD).next_to(tb, DOWN, buff=0.28)
        self.play(FadeIn(lbl1, shift=UP * 0.15), run_time=0.5)

        self.at("cortex scaling")
        strip1 = RoundedRectangle(corner_radius=0.1, width=0.85, height=2.1,
                                  stroke_color=TISSUE_COL, stroke_width=2.8,
                                  fill_color=TISSUE_COL, fill_opacity=0.35).move_to([-0.55, -0.1, 0])
        strip2 = RoundedRectangle(corner_radius=0.1, width=1.45, height=2.1,
                                  stroke_color=TISSUE_COL, stroke_width=2.8,
                                  fill_color=TISSUE_COL, fill_opacity=0.35).move_to([0.9, -0.1, 0])
        lbl2 = T("cortex scaling", size=26, color=TEXT, weight=BOLD).move_to([0.2, -1.75, 0])
        self.play(FadeIn(VGroup(strip1, strip2, lbl2), shift=UP * 0.15), run_time=0.5)

        self.at("developmental neuron death")
        P = Plot(box=(2.7, 5.7, -1.25, 1.0), xr=(0, 3), yr=(0, 100),
                 xticks=(), yticks=(), color=NEUTRAL_COL, stroke=3)
        c = P.curve(lambda x: 92 * np.exp(-0.55 * x), color=CELL_COL, width=4.5)
        lbl3 = T("developmental death", size=26, color=TEXT, weight=BOLD).next_to(P, DOWN, buff=0.28)
        self.play(FadeIn(VGroup(P, c, lbl3), shift=UP * 0.15), run_time=0.5)

        self.finish()


# ================================================================== S13 CLOSE
class S13Close(SpokenScene):
    def construct(self):
        # Full HopLadder at frame left (here = Graduate = 3)
        lad = HopLadder([
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ], here=3, x=-5.65, y_bottom=-2.85, spacing=1.55, text_w=5.2, hex_h=0.68,
           level_size=22, title_size=24)

        ang = ValueTracker(0.5)
        block = build_tissue_block(ang, center=np.array([3.6, -0.1, 0.0]), scale=1.42)
        frames = VGroup(*[
            Rectangle(width=0.65, height=0.65, stroke_color=SAMPLE_COL, stroke_width=3.2,
                      fill_color=SAMPLE_COL, fill_opacity=0.10).move_to(p)
            for p in [[2.8, 0.7, 0], [4.3, 0.7, 0], [2.8, -0.8, 0], [4.3, -0.8, 0]]
        ])
        tag = scope_tag("schematic")
        self.add(lad, block, frames, tag)

        def spin(m, dt):
            ang.increment_value(0.24 * dt)
        spinner = VMobject()
        spinner.add_updater(spin)
        self.add(spinner)

        # Cues exactly as specified in TASK.md
        self.at("count")
        self.play(FadeIn(lad.fill(0, "Sample fairly and scale up")), run_time=0.35)

        self.at("fair")
        self.play(FadeIn(lad.fill(1, "Slice evenly or dissolve to mix")), run_time=0.35)

        self.at("scale")
        self.play(FadeIn(lad.fill(2, "Multiply density by liquid volume")), run_time=0.35)

        self.at("up")
        self.play(FadeIn(lad.fill(3, "Check controls and compare stages")), run_time=0.35)

        self.finish()


# ================================================================== S14 END CARD
class S14End(EndCard):
    LINE = "Count a fair sample, scale it up, and check what could fool you."
