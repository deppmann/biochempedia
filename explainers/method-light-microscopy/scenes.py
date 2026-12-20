# ==============================================================================
# Light Microscopy, Contrast and Resolution  (method-light-microscopy-ladder)
# ==============================================================================
# COLOUR MAP (one colour per concept, used consistently across the whole film):
#   TEAL   (#3FB8C0) : cell features (outlines, internal structures, filaments, cilia)
#   YELLOW (#F2C94C) : ordinary transmitted light shining through the sample
#   BLUE   (#4F9CF9) : excitation light (excites fluorescent dyes)
#   GREEN  (#4ADE80) : emitted fluorescent light (longer wavelength than BLUE)
#   WHITE  (#E8ECF2) : glass slide, lenses, beamsplitter, filter outline, gap bars, measurements
#   VIOLET (#A78BFA) : shorter-wavelength light (diagram colour for s08 wavelength beat only)
#   GOLD   (#D4A843) : level ladder active rung and level name (and Hex's inner bonds/feet)
#   TEXT   (#E8ECF2) : labels, headings, neutral equations
#
# ONE WORLD (carried from scene to scene):
#   Left side (x -5.9 to -0.8, y -2.6 to 1.5): glass slide with schematic thin cells beneath
#     the microscope lens(es) and light cone.
#   Right side (x -0.3 to 6.1, y -2.5 to 2.5): rounded viewport showing what the microscope
#     sees (transmitted image, fluorescence image, Airy spots, or computed intensity profile).
#   Top-left corner (x -6.3 to -3.6, y 1.7 to 3.5): mini HopLadder level badge (spoken scenes
#     after s01_title, never on hook, title, pause, or end card).
#   Top-right corner stays empty for the Hex mark added at encode time.
#
# SCENE PLAN (what changes on screen, and what it is computed from):
#   s00_g7_hook         : Slide glides under objective lens; faint cell view appears; question arrives.
#   s01_title           : Standard TitleCard ("Methods Library" / film title).
#   s02_g7_magnify      : Magnifying glass sweeps over fine print (enlarges letters); dissolves to YELLOW
#                         rays bending through lens and TEAL cell outlines enlarging in view (fixed on slide).
#   s03_hs_lenses       : Hex hops 0->1. Rays converge through 40x objective to inverted intermediate image,
#                         then exit 10x eyepiece parallel; view enlarges (same blur); 40 x 10 = 400x computes.
#   s04_hs_contrast     : Stain enters slide; internal TEAL features darken in transmitted-light image
#                         (opacity/fill computed from stain progress) while YELLOW illumination stays steady.
#   s05_hs_fluorescence : Dye marks pop onto chosen cells; BLUE excitation beam reflects off beamsplitter
#                         down through lens; GREEN emission passes mirror & filter; view darkens around glow.
#   s06_hs_uses         : Three small schematic objects animate in one per clause (microbe slide, tissue
#                         slice, dividing cells) beside carried slide, then clear at sentence end.
#   s07_col_blur        : Hex hops 1->2. Single Airy pattern (computed J1) appears with first dark ring;
#                         second point approaches (fixed spot width, summed intensity) to Rayleigh gap;
#                         right panel switches to computed summed intensity profile plot with shallow dip.
#   s08_col_aperture    : Right profile scales up & back (mag only enlarges); GREEN wave swaps to shorter
#                         VIOLET wave narrowing computed Airy curves; lens cone widens (NA tracker) narrowing
#                         curves again.
#   s09_col_setup       : 520 nm shown; 0.61 x 520 nm / 1.4 = 227 nm builds; points set at 227 nm gap with
#                         computed Rayleigh intensity profile (shallow dip at midpoint).
#   s10_col_predict     : NA 1.4 result stays ("Before swap"); new NA 1 lens slides in, cone narrows while
#                         227 nm gap stays fixed; question appears. New image withheld.
#   s11_pause           : PredictPause holding NA 1 cone, 227 nm gap, Before swap view, question, 4.5s ring.
#   s12_col_answer      : NA tracker sweeps 1.4 -> 1.0; computed Airy curves broaden & merge into single peak;
#                         0.61 x 520 / 1 = 317.2 nm builds; 317.2 nm bar compared to 227 nm bar at same scale.
#   s13_grad_blur_check : Hex hops 2->3. Calibration bead slide replaces cells under same NA 1 settings;
#                         ideal Airy curve compared to broader lopsided observed curve (schematic).
#   s14_grad_background : Split view at same settings: labeled sample (bright GREEN) vs unlabeled control
#                         (starts dark, then diffuse GREEN background rises without adding discrete labels).
#   s15_grad_enabled    : Three small schematic animations pop in beside carried view: filament growing/
#                         shrinking, ciliary filaments sliding lengthwise, GREEN spot moving with WHITE center marker.
#   s16_close           : Mini badge grows into full HopLadder at left (here=3); 4 rung titles fill on cues;
#                         right view holds NA 1 cells with bright labeled features and merged 227 nm pair.
#   s17_end             : Standard EndCard with script endLine verbatim.
# ==============================================================================

from bp_parts import *
from bp_ladder import HopLadder

# Distinct concept colours
TEAL = "#3FB8C0"
YELLOW = "#F2C94C"
BLUE = "#4F9CF9"
GREEN = "#4ADE80"
WHITE = "#E8ECF2"
VIOLET = "#A78BFA"
GOLD = "#D4A843"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------------------
# Computed Airy pattern helper (pure numpy, zero scipy dependency)
# J_1(x) = (1/pi) * integral_0^pi cos(theta - x * sin(theta)) dtheta
# ------------------------------------------------------------------------------
_THETA = np.linspace(0.0, np.pi, 64)
_SIN_T = np.sin(_THETA)
RAYLEIGH_U = 3.8317059702  # first positive zero of J_1


def j1(x):
    """Accurate vectorized Bessel J_1(x) for real arrays/scalars."""
    arr = np.asarray(x, dtype=float)
    orig_shape = arr.shape
    flat = arr.ravel()[:, None]
    vals = np.trapezoid(np.cos(_THETA[None, :] - flat * _SIN_T[None, :]), _THETA, axis=1) / np.pi
    return vals.reshape(orig_shape) if orig_shape else float(vals[0])


def airy_1d(x_nm, center_nm, lam_nm, na):
    """Normalized 1D Airy intensity profile I(x) in [0, 1]."""
    d_ray = 0.61 * lam_nm / max(na, 0.1)
    u = RAYLEIGH_U * np.abs(x_nm - center_nm) / max(d_ray, 1e-6)
    out = np.ones_like(u, dtype=float)
    nz = u > 1e-5
    if np.any(nz):
        j = j1(u[nz])
        out[nz] = (2.0 * j / u[nz]) ** 2
    return out


def airy_disk_group(center, lam_nm, na, nm_to_unit=0.0046, color=GREEN, n_rings=3, max_opacity=0.95):
    """2D concentric Airy disk visualization (bright center + faint rings) scaled to Rayleigh radius."""
    r1 = (0.61 * lam_nm / max(na, 0.1)) * nm_to_unit
    g = VGroup()
    for frac, op in [(1.0, 0.18), (0.72, 0.36), (0.48, 0.66), (0.26, max_opacity)]:
        g.add(Circle(radius=r1 * frac, stroke_width=0, fill_color=color, fill_opacity=op).move_to(center))
    ring_specs = [(1.36, 0.28, 0.08), (2.15, 0.16, 0.05)][:n_rings - 1]
    for mult, op, sw_frac in ring_specs:
        r = r1 * mult
        g.add(Circle(radius=r, stroke_color=color, stroke_width=max(2.2, 26.0 * r1 * sw_frac),
                     stroke_opacity=op, fill_opacity=0).move_to(center))
    g.r1 = r1
    return g


# ------------------------------------------------------------------------------
# Level badge (mini HopLadder) - identical position & size in every scene
# Inside x in [-6.3, -3.6], y in [1.7, 3.5]
# ------------------------------------------------------------------------------
def level_badge(level_index, show_name=True):
    """Mini 4-rung HopLadder in top-left corner. Returns VGroup with .hex, .gold, .name_mob."""
    x = -5.92
    half = 0.22
    y_bot = 1.92
    sp = 0.42
    top = y_bot + 3 * sp
    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.12, 0], [x + s * half, top + 0.32, 0],
             color=TEXT, stroke_width=3.0) for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * sp, 0], [x + half, y_bot + i * sp, 0],
             color=TEXT, stroke_width=4.2) for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([x - half * 0.85, y_bot + level_index * sp, 0],
                [x + half * 0.85, y_bot + level_index * sp, 0],
                color=GOLD, stroke_width=4.8)
    hx = hex_mascot(0.38)
    hx.move_to([x, y_bot + level_index * sp + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True
    gold.layout_ok = True
    g = VGroup(rails, rungs, gold, hx)
    name = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    name.next_to([x + half + 0.16, y_bot + 1.5 * sp, 0], RIGHT, buff=0.04)
    name.layout_ok = True
    if show_name:
        g.add(name)
    g.hex = hx
    g.gold = gold
    g.name_mob = name
    g.bx = x
    g.y_bot = y_bot
    g.sp = sp
    g.half = half
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hop Hex up one rung on the mini badge, move gold, cleanly swap level name (zero overlap)."""
    target_y = badge.y_bot + new_level * badge.sp
    target_hex = np.array([badge.bx, target_y + badge.hex.height / 2 + 0.03, 0])
    old_name = badge.name_mob
    new_name = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_name.move_to(old_name, aligned_edge=LEFT)
    new_name.layout_ok = True
    # Explicitly remove old_name from badge group before fading so it can NEVER linger or overlap
    badge.remove(old_name)
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(target_hex),
        badge.gold.animate.move_to([badge.bx, target_y, 0]),
        FadeOut(old_name, run_time=run_time * 0.4),
        run_time=run_time * 0.65,
        rate_func=smooth,
    )
    scene.remove(old_name)
    scene.play(FadeIn(new_name, run_time=run_time * 0.35))
    badge.name_mob = new_name
    badge.add(new_name)
    scene.play(badge.animate.scale(1.12), rate_func=there_and_back, run_time=0.22)


# ------------------------------------------------------------------------------
# Carried world builders: slide, schematic cells, lens, viewport panel
# ------------------------------------------------------------------------------
VIEW_CENTER = np.array([2.9, -0.05, 0.0])
VIEW_W = 6.2
VIEW_H = 4.9
SLIDE_CENTER = np.array([-3.3, -0.95, 0.0])
SLIDE_W = 3.6


def make_lens(center, width=1.55, height=0.30, color=WHITE, fill_opacity=0.28):
    """Double-convex schematic lens shape."""
    c = np.array(center, dtype=float)
    top_arc = ArcBetweenPoints(c + LEFT * width / 2, c + RIGHT * width / 2, angle=-0.55)
    bot_arc = ArcBetweenPoints(c + RIGHT * width / 2, c + LEFT * width / 2, angle=-0.55)
    lens = VMobject(stroke_color=color, stroke_width=3.2, fill_color=color, fill_opacity=fill_opacity)
    lens.set_points(list(top_arc.points) + list(bot_arc.points))
    if lens.height > height * 1.4:
        lens.stretch_to_fit_height(height)
    lens.move_to(c)
    return lens


def make_cells_layer(center, scale=1.0, outline_op=0.52, inner_op=0.18, color=TEAL, labeled_idx=(1, 2)):
    """A thin layer of 3 schematic cells on a glass slide (TEAL outlines + internal ovals)."""
    c = np.array(center, dtype=float)
    specs = [
        (-0.92, 0.02, 0.88, 0.42),
        (0.0, 0.04, 0.96, 0.46),
        (0.95, 0.01, 0.84, 0.40),
    ]
    cells = VGroup()
    inners = VGroup()
    for i, (dx, dy, w, h) in enumerate(specs):
        body = Ellipse(width=w * scale, height=h * scale, stroke_color=color, stroke_width=3.0,
                       stroke_opacity=outline_op, fill_color=color, fill_opacity=inner_op * 0.55)
        body.move_to(c + np.array([dx * scale, dy * scale, 0]))
        nuc = Ellipse(width=w * 0.34 * scale, height=h * 0.48 * scale, stroke_color=color, stroke_width=2.2,
                      stroke_opacity=outline_op * 0.95, fill_color=color, fill_opacity=inner_op)
        nuc.move_to(body.get_center() + np.array([0.08 * scale * (1 if i % 2 == 0 else -1), 0.02 * scale, 0]))
        org = Dot(body.get_center() + np.array([-0.16 * scale * (1 if i % 2 == 0 else -1), -0.04 * scale, 0]),
                  radius=0.055 * scale, color=color, fill_opacity=min(1.0, inner_op * 1.5))
        cells.add(VGroup(body, nuc, org))
        inners.add(VGroup(nuc, org))
    g = VGroup(cells, inners)
    g.cells = cells
    g.inners = inners
    g.labeled = [cells[i][1] for i in labeled_idx]
    return g


def make_slide_assembly(slide_center=SLIDE_CENTER, outline_op=0.48, inner_op=0.16):
    """Glass slide + thin layer of schematic cells."""
    glass = Rectangle(width=SLIDE_W, height=0.22, stroke_color=WHITE, stroke_width=2.6,
                      fill_color=WHITE, fill_opacity=0.22).move_to(slide_center)
    cells = make_cells_layer(slide_center + UP * 0.24, scale=0.95, outline_op=outline_op, inner_op=inner_op)
    g = VGroup(glass, cells)
    g.glass = glass
    g.cells = cells
    return g


def make_viewport(center=VIEW_CENTER, w=VIEW_W, h=VIEW_H, bg_color="#1A222B", bg_opacity=0.95, border_color=WHITE):
    """Right-hand microscope image panel."""
    frame = RoundedRectangle(corner_radius=0.18, width=w, height=h, stroke_color=border_color,
                             stroke_width=3.0, fill_color=bg_color, fill_opacity=bg_opacity).move_to(center)
    frame.layout_ok = True
    return frame


def make_view_cells(center=VIEW_CENTER, scale=1.55, outline_op=0.40, inner_op=0.14, color=TEAL, labeled_idx=(1, 2)):
    """Top-down view of the same 3 schematic cells inside the right-hand viewport."""
    c = np.array(center, dtype=float)
    specs = [
        (-1.05, 0.25, 1.35, 0.85, 0.25),
        (0.15, -0.15, 1.48, 0.92, -0.18),
        (1.08, 0.42, 1.25, 0.78, 0.12),
    ]
    cells = VGroup()
    for i, (dx, dy, w, h, ang) in enumerate(specs):
        body = Ellipse(width=w * scale, height=h * scale, stroke_color=color, stroke_width=3.2,
                       stroke_opacity=outline_op, fill_color=color, fill_opacity=inner_op * 0.42).rotate(ang)
        body.move_to(c + np.array([dx * scale * 0.72, dy * scale * 0.72, 0]))
        nuc = Ellipse(width=w * 0.34 * scale, height=h * 0.42 * scale, stroke_color=color, stroke_width=2.4,
                      stroke_opacity=outline_op * 0.95, fill_color=color, fill_opacity=inner_op).rotate(ang * 0.6)
        nuc.move_to(body.get_center() + np.array([0.10 * scale * (1 if i % 2 == 0 else -1), 0.04 * scale, 0]))
        org1 = Dot(body.get_center() + np.array([-0.24 * scale * (1 if i % 2 == 0 else -1), -0.10 * scale, 0]),
                   radius=0.075 * scale, color=color, fill_opacity=min(1.0, inner_op * 1.4))
        org2 = Dot(body.get_center() + np.array([-0.14 * scale * (1 if i % 2 == 0 else -1), 0.15 * scale, 0]),
                   radius=0.055 * scale, color=color, fill_opacity=min(1.0, inner_op * 1.4))
        cells.add(VGroup(body, nuc, org1, org2))
    cells.labeled = [cells[i][1] for i in labeled_idx]
    return cells


def yellow_cone(x_center, y_bot, y_top, w_bot, w_top, color=YELLOW, opacity=0.22, n_rays=5):
    """Transmitted-light cone + rays travelling upward."""
    pts = [
        [x_center - w_bot / 2, y_bot, 0],
        [x_center + w_bot / 2, y_bot, 0],
        [x_center + w_top / 2, y_top, 0],
        [x_center - w_top / 2, y_top, 0],
    ]
    fill = Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=opacity)
    fill.layout_ok = True
    rays = VGroup()
    for f in np.linspace(-0.8, 0.8, n_rays):
        p0 = [x_center + f * w_bot / 2, y_bot, 0]
        p1 = [x_center + f * w_top / 2, y_top, 0]
        ln = Line(p0, p1, color=color, stroke_width=2.5, stroke_opacity=0.72)
        ln.layout_ok = True
        rays.add(ln)
    return VGroup(fill, rays)


def make_gap_bar(x0, x1, y, label_text, color=WHITE, label_dir=DOWN, size=24, buff=0.22):
    """Horizontal measurement bar with end ticks and well-spaced label."""
    ln = Line([x0, y, 0], [x1, y, 0], color=color, stroke_width=3.6)
    t0 = Line([x0, y - 0.11, 0], [x0, y + 0.11, 0], color=color, stroke_width=3.6)
    t1 = Line([x1, y - 0.11, 0], [x1, y + 0.11, 0], color=color, stroke_width=3.6)
    lab = M(label_text, size=size, color=color).next_to(ln, label_dir, buff=buff)
    g = VGroup(ln, t0, t1, lab)
    g.bar = VGroup(ln, t0, t1)
    g.label = lab
    return g


def make_na_lens_cone(na_val, slide_y=-0.65, lens_y=0.45, x_center=-3.3, color=GREEN, show_rays=True):
    """Collection cone + lower objective lens scaled to NA (schematic)."""
    half_w = 0.65 + 0.72 * ((na_val - 0.8) / 0.6)
    half_w = float(np.clip(half_w, 0.55, 1.45))
    cone = Polygon(
        [x_center, slide_y, 0],
        [x_center - half_w * 0.88, lens_y, 0],
        [x_center + half_w * 0.88, lens_y, 0],
        stroke_color=color, stroke_width=2.4, stroke_opacity=0.75,
        fill_color=color, fill_opacity=0.26,
    )
    cone.layout_ok = True
    lens = make_lens([x_center, lens_y, 0], width=max(1.3, half_w * 2.05), height=0.30, color=WHITE, fill_opacity=0.34)
    g = VGroup(cone, lens)
    if show_rays:
        r1 = Line([x_center, slide_y, 0], [x_center - half_w * 0.84, lens_y, 0], color=color, stroke_width=2.6, stroke_opacity=0.9)
        r2 = Line([x_center, slide_y, 0], [x_center + half_w * 0.84, lens_y, 0], color=color, stroke_width=2.6, stroke_opacity=0.9)
        r1.layout_ok = True
        r2.layout_ok = True
        g.add(r1, r2)
    g.lens = lens
    g.cone = cone
    return g


def make_profile_plot(box=(0.45, 5.75, -1.32, 1.80), xr=(-420, 420), yr=(0, 1.35), xlabel="position"):
    """Plot helper that ensures xlabel clears the '0' tick label AND stays inside the viewport border."""
    P = Plot(box=box, xr=xr, yr=yr, xticks=[(0, "0")], yticks=[(0, "0"), (1.0, "1")],
             xlabel=xlabel, ylabel="intensity")
    if P.xlabel is not None:
        P.xlabel.shift(DOWN * 0.20)
    return P


# ------------------------------------------------------------------------------
# S00: Hook (Grade 7, NO level badge per TASK.md)
# ------------------------------------------------------------------------------
class S00G7Hook(SpokenScene):
    def construct(self):
        vp = make_viewport(bg_color="#3A3522", bg_opacity=0.92)
        slide_lbl = T("glass slide", size=24, color=WHITE).move_to([SLIDE_CENTER[0], -2.92, 0])
        slide = make_slide_assembly(slide_center=SLIDE_CENTER + LEFT * 2.2, outline_op=0.45, inner_op=0.10)
        lens = make_lens([SLIDE_CENTER[0], 0.55, 0], width=1.65, height=0.32)
        y_beam = yellow_cone(SLIDE_CENTER[0], -2.55, 0.55, 1.45, 1.55, opacity=0.24)
        view_cells = make_view_cells(scale=1.38, outline_op=0.28, inner_op=0.07)
        view_title = T("microscope view", size=26, color=TEXT).move_to([VIEW_CENTER[0], 2.75, 0])
        tag = scope_tag("schematic")

        self.add(vp, view_title, view_cells, lens, y_beam, slide, tag)
        self.play(
            slide.animate.move_to(SLIDE_CENTER + UP * 0.14),
            FadeIn(slide_lbl),
            run_time=2.2,
            rate_func=smooth,
        )

        self.at("almost clear")
        self.play(
            view_cells.animate.set_opacity(0.50),
            y_beam[0].animate.set_fill(opacity=0.34),
            run_time=1.6,
            rate_func=there_and_back,
        )

        self.at("how does light")
        q = T("How does light reveal tiny details?", size=30, color=GOLD, weight=BOLD)
        q.move_to([VIEW_CENTER[0], -2.84, 0])
        self.play(FadeIn(q, shift=UP * 0.15), run_time=0.8)

        self.at("tiny details")
        self.play(
            lens.animate.shift(DOWN * 0.18),
            view_cells.animate.scale(1.08),
            run_time=1.4,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S01: Standard TitleCard (no level badge)
# ------------------------------------------------------------------------------
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Light Microscopy, Contrast and Resolution"


# ------------------------------------------------------------------------------
# S02: Magnifying glass analogy -> lens bends light -> magnification
# ------------------------------------------------------------------------------
class S02G7Magnify(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        vp = make_viewport(bg_color="#3A3522", bg_opacity=0.92)
        slide = make_slide_assembly(outline_op=0.46, inner_op=0.14)
        lens = make_lens([SLIDE_CENTER[0], 0.45, 0], width=1.65, height=0.32)
        y_beam = yellow_cone(SLIDE_CENTER[0], -2.5, 0.45, 1.45, 1.55, opacity=0.24)
        view_cells = make_view_cells(scale=1.18, outline_op=0.38, inner_op=0.10)
        tag = scope_tag("schematic")
        self.add(badge, vp, slide, lens, y_beam, view_cells, tag)

        # Magnifying glass over fine print overlay in the right view
        # Opaque lens fill cleanly masks underlying print so ZERO letters overlap!
        self.at("magnifying glass")
        paper = RoundedRectangle(corner_radius=0.12, width=5.6, height=4.1, stroke_color=WHITE,
                                 stroke_width=2.2, fill_color="#EAE6DC", fill_opacity=0.96).move_to(VIEW_CENTER)
        fine_rows = [
            "light shines through glass",
            "thin cells look almost clear",
            "lenses bend rays",
            "tiny features appear larger",
            "under a curved glass lens",
        ]
        # Build middle row word-by-word so the magnifying glass shows the real word underneath
        mid_words = ["lenses", "bend", "rays"]
        mid_row = VGroup(*[T(w, size=22, color="#2C3038") for w in mid_words]).arrange(RIGHT, buff=0.52)
        lines = VGroup(
            T(fine_rows[0], size=22, color="#2C3038"),
            T(fine_rows[1], size=22, color="#2C3038"),
            mid_row,
            T(fine_rows[3], size=22, color="#2C3038"),
            T(fine_rows[4], size=22, color="#2C3038"),
        ).arrange(DOWN, buff=0.34).move_to(VIEW_CENTER)
        for ln in lines:
            ln.layout_ok = True  # intentionally sits behind the opaque magnifying glass as it sweeps
        for w_mob in mid_row:
            w_mob.layout_ok = True

        mag_x = ValueTracker(mid_row[0].get_center()[0])
        mag_y = mid_row.get_center()[1]

        def make_mag_group():
            cx = mag_x.get_value()
            glass_ring = Circle(radius=0.86, stroke_color=WHITE, stroke_width=6,
                                fill_color="#F7F4EC", fill_opacity=1.0).move_to([cx, mag_y, 0])
            glass_ring.layout_ok = True
            glass_handle = Line(
                glass_ring.get_corner(DR) + UP * 0.22 + LEFT * 0.22,
                glass_ring.get_corner(DR) + DR * 0.62,
                color=GREY, stroke_width=10,
            )
            glass_handle.layout_ok = True
            # Magnify the actual word currently under the lens center
            nearest_idx = int(np.argmin([abs(w.get_center()[0] - cx) for w in mid_row]))
            mag_word = T(mid_words[nearest_idx], size=38, color="#15181E", weight=BOLD).move_to([cx, mag_y, 0])
            mag_word.layout_ok = True
            return VGroup(glass_handle, glass_ring, mag_word)

        mag_group = always_redraw(make_mag_group)

        self.play(FadeOut(view_cells), FadeIn(paper), FadeIn(lines), FadeIn(mag_group), run_time=0.6)
        self.play(
            mag_x.animate.set_value(mid_row[-1].get_center()[0]),
            run_time=2.6,
            rate_func=smooth,
        )

        # Dissolve back to slide & microscope lens; bend rays
        self.at("its lenses bend")
        bent_rays = VGroup(
            Line([SLIDE_CENTER[0] - 0.55, -1.0, 0], [SLIDE_CENTER[0] - 0.55, 0.45, 0], color=YELLOW, stroke_width=3.5),
            Line([SLIDE_CENTER[0] + 0.55, -1.0, 0], [SLIDE_CENTER[0] + 0.55, 0.45, 0], color=YELLOW, stroke_width=3.5),
            Line([SLIDE_CENTER[0] - 0.55, 0.45, 0], [SLIDE_CENTER[0] + 0.15, 1.55, 0], color=YELLOW, stroke_width=3.5),
            Line([SLIDE_CENTER[0] + 0.55, 0.45, 0], [SLIDE_CENTER[0] - 0.15, 1.55, 0], color=YELLOW, stroke_width=3.5),
        )
        for r in bent_rays:
            r.layout_ok = True
        self.play(
            FadeOut(paper), FadeOut(lines), FadeOut(mag_group),
            FadeIn(view_cells),
            Create(bent_rays),
            run_time=1.0,
        )

        self.at("make tiny things")
        # Only the VIEW enlarges; the physical cells on the slide stay exact same size
        self.play(view_cells.animate.scale(1.38), run_time=2.0, rate_func=smooth)

        self.at("magnification")
        mag_lbl = T("magnification", size=34, color=TEXT, weight=BOLD).move_to([VIEW_CENTER[0], -2.92, 0])
        self.play(FadeIn(mag_lbl, shift=UP * 0.12), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------------------
# S03: Compound microscope (40x x 10x = 400x)
# Hex hops Grade 7 -> High school on "the lens nearest"
# ------------------------------------------------------------------------------
class S03HsLenses(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        vp = make_viewport(bg_color="#3A3522", bg_opacity=0.92)
        slide = make_slide_assembly(slide_center=[-3.3, -1.75, 0], outline_op=0.52, inner_op=0.16)
        obj_lens = make_lens([-3.3, -0.55, 0], width=1.65, height=0.28)
        eye_lens = make_lens([-3.3, 1.55, 0], width=1.55, height=0.28)
        y_src = yellow_cone(-3.3, -2.6, -1.75, 1.35, 1.2, opacity=0.26, n_rays=3)
        view_cells = make_view_cells(scale=1.18, outline_op=0.45, inner_op=0.14)
        tag = scope_tag("schematic")

        self.add(badge, vp, y_src, slide, obj_lens, eye_lens, view_cells, tag)

        # Hop badge on first spoken words
        self.at("the lens nearest")
        hop_badge(self, badge, 1, run_time=0.6)

        # Rays from slide -> objective -> enlarged inverted intermediate image
        int_y = 0.65
        int_img = Arrow([-3.3 + 0.52, int_y, 0], [-3.3 - 0.52, int_y, 0], buff=0,
                        color=TEAL, stroke_width=4.2, max_tip_length_to_length_ratio=0.18)
        int_img.layout_ok = True
        int_lbl = T("inverted\nimage", size=22, color=TEAL, line_spacing=0.9).next_to(int_img, RIGHT, buff=0.22)
        rays_1 = VGroup(
            Line([-3.55, -1.55, 0], [-3.85, -0.55, 0], color=YELLOW, stroke_width=3.0),
            Line([-3.05, -1.55, 0], [-2.75, -0.55, 0], color=YELLOW, stroke_width=3.0),
            Line([-3.85, -0.55, 0], [-2.78, int_y, 0], color=YELLOW, stroke_width=3.0),
            Line([-2.75, -0.55, 0], [-3.82, int_y, 0], color=YELLOW, stroke_width=3.0),
        )
        for r in rays_1:
            r.layout_ok = True
        self.play(Create(rays_1), FadeIn(int_img), FadeIn(int_lbl), view_cells.animate.scale(1.22), run_time=2.0)

        # Upper lens -> roughly parallel rays leaving (relaxed viewing; no second real image plane)
        self.at("the lens you look")
        rays_2 = VGroup(
            Line([-3.82, int_y, 0], [-3.95, 1.55, 0], color=YELLOW, stroke_width=3.0),
            Line([-2.78, int_y, 0], [-2.65, 1.55, 0], color=YELLOW, stroke_width=3.0),
            Line([-3.95, 1.55, 0], [-3.85, 2.55, 0], color=YELLOW, stroke_width=3.0),
            Line([-2.65, 1.55, 0], [-2.55, 2.55, 0], color=YELLOW, stroke_width=3.0),
        )
        for r in rays_2:
            r.layout_ok = True
        self.play(Create(rays_2), view_cells.animate.scale(1.18), run_time=2.0)

        # Computed total magnification: 40 x 10 = 400x
        self.at("40")
        lbl_40 = M("40×", size=28, color=WHITE).next_to(obj_lens, LEFT, buff=0.22)
        eq_40 = M("40", size=34, color=WHITE)
        eq_10 = M("× 10", size=34, color=WHITE)
        eq_400 = M("= 400×", size=34, color=YELLOW)
        eq_row = VGroup(eq_40, eq_10, eq_400).arrange(RIGHT, buff=0.20).move_to([VIEW_CENTER[0], -2.92, 0])
        self.play(FadeIn(lbl_40), FadeIn(eq_40), run_time=0.4)

        self.at("10")
        lbl_10 = M("10×", size=28, color=WHITE).next_to(eye_lens, LEFT, buff=0.22)
        self.play(FadeIn(lbl_10), FadeIn(eq_10), run_time=0.4)

        self.at("400")
        self.play(FadeIn(eq_400), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------------------
# S04: Contrast (stain darkens selected internal features; illumination steady)
# ------------------------------------------------------------------------------
class S04HsContrast(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        vp = make_viewport(bg_color="#464026", bg_opacity=0.95)
        slide = make_slide_assembly(outline_op=0.48, inner_op=0.12)
        obj_lens = make_lens([SLIDE_CENTER[0], 0.45, 0], width=1.65, height=0.30)
        y_beam = yellow_cone(SLIDE_CENTER[0], -2.5, 0.45, 1.45, 1.55, opacity=0.26)
        view_cells = make_view_cells(scale=1.50, outline_op=0.30, inner_op=0.07)
        tag = scope_tag("schematic")
        self.add(badge, vp, y_beam, slide, obj_lens, view_cells, tag)

        self.at("contrast")
        c_lbl = T("contrast", size=34, color=TEXT, weight=BOLD).move_to([VIEW_CENTER[0], 2.75, 0])
        self.play(FadeIn(c_lbl, shift=DOWN * 0.12), run_time=0.6)

        self.at("transparent cells")
        faint_lbl = T("low contrast", size=28, color=TEAL).move_to([VIEW_CENTER[0], -2.92, 0])
        # Keep fill opacity low while fading stroke slightly (never call set_opacity(), which
        # raises the faint interior fill from ~0.03 to 0.32 and increases contrast!).
        self.play(
            FadeIn(faint_lbl),
            *[cell[0].animate.set_stroke(opacity=0.20).set_fill(opacity=0.02) for cell in view_cells],
            *[cell[1].animate.set_stroke(opacity=0.18).set_fill(opacity=0.04) for cell in view_cells],
            *[cell[2].animate.set_fill(opacity=0.06) for cell in view_cells],
            *[cell[3].animate.set_fill(opacity=0.06) for cell in view_cells],
            run_time=1.0,
        )

        self.at("a stain")
        drops = VGroup(*[
            Dot([SLIDE_CENTER[0] + dx, 0.08, 0], radius=0.09, color=TEAL, fill_opacity=0.92)
            for dx in (-0.55, 0.0, 0.55)
        ])
        self.play(
            LaggedStart(*[d.animate.move_to([d.get_center()[0], -0.70, 0]) for d in drops], lag_ratio=0.18),
            run_time=1.1,
        )
        self.play(FadeOut(drops), run_time=0.2)

        self.at("darkens")
        hi_lbl = T("higher contrast (stained)", size=28, color=TEAL).move_to([VIEW_CENTER[0], -2.92, 0])
        self.play(
            swap(faint_lbl, hi_lbl, run_time=0.6),
            *[cell[1].animate.set_fill(color="#0B2228", opacity=0.95).set_stroke(TEAL, width=3.8, opacity=1.0)
              for cell in view_cells],
            *[cell[2].animate.set_fill(color="#0B2228", opacity=0.95) for cell in view_cells],
            *[cell[0].animate.set_stroke(TEAL, width=3.8, opacity=0.95) for cell in view_cells],
            run_time=1.8,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S05: Fluorescence (BLUE excitation, mirror, GREEN emission, filter blocks BLUE)
# ------------------------------------------------------------------------------
class S05HsFluorescence(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        vp = make_viewport(bg_color="#101822", bg_opacity=0.96)
        slide = make_slide_assembly(outline_op=0.48, inner_op=0.12)
        obj_lens = make_lens([-3.3, -0.15, 0], width=1.65, height=0.30)
        view_cells = make_view_cells(scale=1.50, outline_op=0.40, inner_op=0.10, labeled_idx=(0, 1))
        tag = scope_tag("schematic")
        self.add(badge, vp, slide, obj_lens, view_cells, tag)

        self.at("some dyes stick")
        # Unexcited dye marks: dim outlined markers (do NOT glow GREEN until BLUE beam arrives!)
        dye_dots = VGroup(*[
            Dot(cell[1].get_center(), radius=0.11, color=TEAL, fill_opacity=0.45,
                stroke_color=WHITE, stroke_width=2.0)
            for cell in [view_cells[0], view_cells[1]]
        ])
        self.play(LaggedStart(*[FadeIn(d, scale=1.4) for d in dye_dots], lag_ratio=0.25), run_time=1.2)

        self.at("absorb one color")
        mirror = Line([-3.75, 0.40, 0], [-2.85, 1.30, 0], color=WHITE, stroke_width=4.8)
        mirror_lbl = T("mirror", size=22, color=WHITE).next_to(mirror, RIGHT, buff=0.18)
        blue_in = Arrow([-5.45, 0.85, 0], [-3.44, 0.85, 0], buff=0, color=BLUE, stroke_width=4.8,
                        max_tip_length_to_length_ratio=0.16)
        blue_down = Arrow([-3.44, 0.85, 0], [-3.44, -0.68, 0], buff=0, color=BLUE, stroke_width=4.8,
                          max_tip_length_to_length_ratio=0.16)
        for m in (blue_in, blue_down):
            m.layout_ok = True
        self.play(Create(mirror), FadeIn(mirror_lbl), Create(blue_in), run_time=0.8)
        self.play(Create(blue_down), run_time=0.7)

        self.at("glow in another")
        # Offset GREEN emission beam slightly right of BLUE excitation so BOTH remain visible
        green_up = Arrow([-3.16, -0.68, 0], [-3.16, 1.85, 0], buff=0, color=GREEN, stroke_width=4.4,
                         max_tip_length_to_length_ratio=0.14)
        green_up.layout_ok = True
        self.play(
            Create(green_up),
            view_cells[0][1].animate.set_fill(GREEN, opacity=0.95).set_stroke(GREEN, width=3.8, opacity=1.0),
            view_cells[1][1].animate.set_fill(GREEN, opacity=0.95).set_stroke(GREEN, width=3.8, opacity=1.0),
            view_cells[2].animate.set_opacity(0.22),
            FadeOut(dye_dots),
            run_time=1.2,
        )

        self.at("this is fluorescence")
        fl_lbl = T("fluorescence", size=34, color=GREEN, weight=BOLD).move_to([VIEW_CENTER[0], 2.75, 0])
        self.play(
            FadeIn(fl_lbl, shift=DOWN * 0.12),
            vp.animate.set_fill("#040608", opacity=0.98),
            run_time=0.8,
        )

        self.at("a filter blocks")
        filt = Rectangle(width=1.45, height=0.16, stroke_color=WHITE, stroke_width=2.6,
                         fill_color=GREEN, fill_opacity=0.40).move_to([-3.3, 1.55, 0])
        filt_lbl = T("filter", size=22, color=WHITE).next_to(filt, RIGHT, buff=0.20)
        leftover_blue = Line([-3.44, 0.85, 0], [-3.44, 1.48, 0], color=BLUE, stroke_width=3.5, stroke_opacity=0.85)
        stop_x = VGroup(
            Line([-3.55, 1.37, 0], [-3.33, 1.59, 0], color=BLUE, stroke_width=3.4),
            Line([-3.55, 1.59, 0], [-3.33, 1.37, 0], color=BLUE, stroke_width=3.4),
        )
        leftover_blue.layout_ok = True
        stop_x.layout_ok = True
        self.play(FadeIn(filt), FadeIn(filt_lbl), Create(leftover_blue), Create(stop_x), run_time=1.0)

        self.at("only labeled parts")
        only_lbl = T("only labeled parts glow", size=26, color=GREEN).move_to([VIEW_CENTER[0], -2.92, 0])
        self.play(
            FadeIn(only_lbl),
            view_cells[0][0].animate.set_stroke(opacity=0.18),
            view_cells[1][0].animate.set_stroke(opacity=0.18),
            view_cells[2].animate.set_opacity(0.08),
            run_time=0.9,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S06: Quick common uses (3 small objects pop in one per clause, no big cards)
# ------------------------------------------------------------------------------
class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        slide = make_slide_assembly(slide_center=[-3.9, -0.65, 0], outline_op=0.60, inner_op=0.20)
        obj_lens = make_lens([-3.9, 0.55, 0], width=1.6, height=0.28)
        y_beam = yellow_cone(-3.9, -2.0, 0.55, 1.35, 1.45, opacity=0.22, n_rays=3)
        self.add(badge, y_beam, slide, obj_lens)

        # 1. Microbiologist: slide with tiny microbe cells
        self.at("microbiologists")
        u1_slide = Rectangle(width=2.0, height=0.92, stroke_color=WHITE, stroke_width=2.4,
                             fill_color=WHITE, fill_opacity=0.14)
        u1_bugs = VGroup(*[
            RoundedRectangle(corner_radius=0.08, width=0.40, height=0.16,
                             stroke_color=TEAL, stroke_width=2.6, fill_color=TEAL, fill_opacity=0.50)
            .rotate(ang).move_to([dx, dy, 0])
            for dx, dy, ang in [(-0.48, 0.12, 0.3), (0.06, -0.16, -0.25), (0.52, 0.14, 0.5), (-0.12, 0.22, 0.0)]
        ])
        u1_pic = VGroup(u1_slide, u1_bugs).move_to([0.45, 1.45, 0])
        u1_lbl = T("microbiologist", size=28, color=TEXT).next_to(u1_pic, RIGHT, buff=0.38)
        u1 = VGroup(u1_pic, u1_lbl)
        self.play(FadeIn(u1, shift=RIGHT * 0.15), run_time=0.8)

        # 2. Pathologist: tissue slice on glass (tiled TEAL cells)
        self.at("pathologists")
        u2_slide = Rectangle(width=2.0, height=0.95, stroke_color=WHITE, stroke_width=2.4,
                             fill_color=WHITE, fill_opacity=0.14)
        u2_tiles = VGroup(*[
            RoundedRectangle(corner_radius=0.05, width=0.42, height=0.30, stroke_color=TEAL,
                             stroke_width=2.2, fill_color=TEAL, fill_opacity=0.36)
            for _ in range(8)
        ]).arrange_in_grid(2, 4, buff=0.05)
        u2_pic = VGroup(u2_slide, u2_tiles).move_to([0.45, -0.10, 0])
        u2_lbl = T("pathologist", size=28, color=TEXT).next_to(u2_pic, RIGHT, buff=0.38)
        u2 = VGroup(u2_pic, u2_lbl)
        self.play(FadeIn(u2, shift=RIGHT * 0.15), run_time=0.8)

        # 3. Cell biologist: dish with schematic dividing cells
        self.at("cell biologists")
        u3_dish = Circle(radius=0.60, stroke_color=WHITE, stroke_width=2.6, fill_color=WHITE, fill_opacity=0.12)
        c_left = Circle(radius=0.24, stroke_color=TEAL, stroke_width=2.8, fill_color=TEAL, fill_opacity=0.35).move_to([-0.15, 0, 0])
        c_right = Circle(radius=0.24, stroke_color=TEAL, stroke_width=2.8, fill_color=TEAL, fill_opacity=0.35).move_to([0.15, 0, 0])
        u3_pic = VGroup(u3_dish, c_left, c_right).move_to([0.45, -1.75, 0])
        u3_lbl = T("cell biologist", size=28, color=TEXT).next_to(u3_pic, RIGHT, buff=0.38)
        u3 = VGroup(u3_pic, u3_lbl)
        self.play(FadeIn(u3, shift=RIGHT * 0.15), run_time=0.55)
        self.play(c_left.animate.shift(LEFT * 0.12), c_right.animate.shift(RIGHT * 0.12), run_time=1.3, rate_func=smooth)

        # Immediately clear all three at sentence end while keeping carried slide visible
        self.play(FadeOut(u1), FadeOut(u2), FadeOut(u3), run_time=0.35)
        self.finish()


# ------------------------------------------------------------------------------
# S07: Two glowing points, Airy disks, Rayleigh criterion, intensity profile
# Hex hops High school -> College on "take two glowing"
# ------------------------------------------------------------------------------
class S07ColBlur(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        vp = make_viewport(bg_color="#090E15", bg_opacity=0.96)
        tag = scope_tag("schematic")
        slide_line = Rectangle(width=3.6, height=0.20, stroke_color=WHITE, stroke_width=2.6,
                               fill_color=WHITE, fill_opacity=0.22).move_to([-3.3, -1.25, 0])
        d_tracker = ValueTracker(460.0)
        src_scale = 0.0044

        def pt1_pos():
            return np.array([-3.3 - d_tracker.get_value() * src_scale / 2, -1.02, 0])

        def pt2_pos():
            return np.array([-3.3 + d_tracker.get_value() * src_scale / 2, -1.02, 0])

        p1 = Dot(pt1_pos(), radius=0.11, color=GREEN)
        p2 = Dot(pt2_pos(), radius=0.11, color=GREEN)
        src_lbl = T("source points", size=24, color=GREEN).move_to([-3.3, -1.78, 0])
        lam, na = 520.0, 1.4
        disk1 = airy_disk_group(VIEW_CENTER, lam, na, nm_to_unit=0.0048, color=GREEN, n_rings=3)
        self.add(badge, vp, slide_line, p1, src_lbl, tag)

        self.at("take two glowing")
        hop_badge(self, badge, 2, run_time=0.6)
        self.play(FadeIn(p2, scale=1.3), run_time=0.45)

        self.at("light spreads")
        self.play(FadeIn(disk1, scale=0.6), run_time=1.4)

        self.at("each point becomes")
        dark_ring = DashedVMobject(
            Circle(radius=disk1.r1, stroke_color=WHITE, stroke_width=2.6).move_to(VIEW_CENTER),
            num_dashes=28,
        )
        dr_lbl = T("first dark ring", size=24, color=WHITE).move_to([VIEW_CENTER[0], 2.08, 0])
        self.play(Create(dark_ring), FadeIn(dr_lbl), run_time=1.0)

        self.at("resolution")
        self.play(FadeOut(dr_lbl), run_time=0.2)
        disk_pair_scale = 0.0048
        d1_live = always_redraw(lambda: airy_disk_group(
            VIEW_CENTER + LEFT * d_tracker.get_value() * disk_pair_scale / 2, lam, na,
            nm_to_unit=disk_pair_scale, color=GREEN, n_rings=2, max_opacity=0.90,
        ))
        d2_live = always_redraw(lambda: airy_disk_group(
            VIEW_CENTER + RIGHT * d_tracker.get_value() * disk_pair_scale / 2, lam, na,
            nm_to_unit=disk_pair_scale, color=GREEN, n_rings=2, max_opacity=0.90,
        ))
        p1.add_updater(lambda m: m.move_to(pt1_pos()))
        p2.add_updater(lambda m: m.move_to(pt2_pos()))
        self.remove(disk1, dark_ring)
        self.add(d1_live, d2_live)

        # Smoothly approach to Rayleigh gap (227 nm)
        self.play(d_tracker.animate.set_value(227.0), run_time=3.4, rate_func=smooth)

        self.at("first dark ring")
        gap_bar = make_gap_bar(pt1_pos()[0], pt2_pos()[0], -0.58, "resolution", color=WHITE, label_dir=UP, size=24, buff=0.22)
        self.play(FadeIn(gap_bar), run_time=0.4)

        # Switch right-hand panel to computed intensity profile across the pair
        P = make_profile_plot()
        c_left = P.curve(lambda x: airy_1d(x, -113.5, lam, na), color=GREEN, width=2.8, opacity=0.48)
        c_right = P.curve(lambda x: airy_1d(x, +113.5, lam, na), color=GREEN, width=2.8, opacity=0.48)
        c_sum = P.curve(lambda x: airy_1d(x, -113.5, lam, na) + airy_1d(x, +113.5, lam, na), color=GREEN, width=6.0)
        dip_lbl = T("shallow dip", size=24, color=WHITE).move_to([VIEW_CENTER[0], 2.02, 0])
        dip_arr = Arrow([VIEW_CENTER[0], 1.78, 0], P.pt(0, 0.78), buff=0.05, color=WHITE, stroke_width=2.8,
                        max_tip_length_to_length_ratio=0.18)
        self.play(
            FadeOut(d1_live), FadeOut(d2_live),
            Create(P), Create(c_left), Create(c_right), Create(c_sum),
            FadeIn(dip_lbl), Create(dip_arr),
            run_time=1.3,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S08: Magnification vs wavelength vs collecting angle (NA)
# No numeric values on this beat!
# ------------------------------------------------------------------------------
class S08ColAperture(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        vp = make_viewport(bg_color="#090E15", bg_opacity=0.96)
        tag = scope_tag("schematic")
        lam_t = ValueTracker(520.0)
        na_t = ValueTracker(1.0)
        gap_nm = 317.2  # matches exact Rayleigh dip (~0.735) at NA 1.0, 520 nm across the cut from s07

        P = make_profile_plot(xr=(-500, 500), yr=(0, 1.45), xlabel="position")
        c_l = always_redraw(lambda: P.curve(
            lambda x: airy_1d(x, -gap_nm / 2, lam_t.get_value(), na_t.get_value()),
            color=VIOLET if lam_t.get_value() < 460 else GREEN, width=2.6, opacity=0.48,
        ))
        c_r = always_redraw(lambda: P.curve(
            lambda x: airy_1d(x, +gap_nm / 2, lam_t.get_value(), na_t.get_value()),
            color=VIOLET if lam_t.get_value() < 460 else GREEN, width=2.6, opacity=0.48,
        ))
        c_s = always_redraw(lambda: P.curve(
            lambda x: airy_1d(x, -gap_nm / 2, lam_t.get_value(), na_t.get_value())
            + airy_1d(x, +gap_nm / 2, lam_t.get_value(), na_t.get_value()),
            color=VIOLET if lam_t.get_value() < 460 else GREEN, width=6.0,
        ))

        slide_line = Rectangle(width=3.2, height=0.20, stroke_color=WHITE, stroke_width=2.6,
                               fill_color=WHITE, fill_opacity=0.22).move_to([-3.3, -1.35, 0])
        p1 = Dot([-3.62, -1.14, 0], radius=0.10, color=GREEN)
        p2 = Dot([-2.98, -1.14, 0], radius=0.10, color=GREEN)
        cone_grp = always_redraw(lambda: make_na_lens_cone(
            na_t.get_value(), slide_y=-1.14, lens_y=0.55, x_center=-3.3,
            color=VIOLET if lam_t.get_value() < 460 else GREEN,
        ))
        self.add(badge, vp, P, c_l, c_r, c_s, slide_line, p1, p2, cone_grp, tag)

        # Beat 1: More magnification only enlarges the profile (dip stays just as shallow!)
        self.at("more magnification")
        self.play(vp.animate.scale(1.04), P.animate.scale(1.10), run_time=1.3, rate_func=smooth)
        self.play(vp.animate.scale(1 / 1.04), P.animate.scale(1 / 1.10), run_time=1.2, rate_func=smooth)

        # Beat 2: Wavelength wave (GREEN -> shorter VIOLET -> restore GREEN)
        self.at("wavelength")
        wave_g = ParametricFunction(
            lambda t: np.array([-3.3 + 0.22 * np.sin(t * 2.5 * TAU), -0.95 + t * 1.25, 0]),
            t_range=[0, 1], color=GREEN, stroke_width=4.2,
        )
        wave_g.layout_ok = True
        w_marks = VGroup(
            Line([-3.0, -0.80, 0], [-2.58, -0.80, 0], color=WHITE, stroke_width=2.8),
            Line([-3.0, -0.30, 0], [-2.58, -0.30, 0], color=WHITE, stroke_width=2.8),
        )
        w_lbl = T("wavelength", size=24, color=WHITE).next_to(w_marks, RIGHT, buff=0.16)
        self.play(Create(wave_g), FadeIn(w_marks), FadeIn(w_lbl), run_time=1.1)

        self.at("shorter wavelengths")
        wave_v = ParametricFunction(
            lambda t: np.array([-3.3 + 0.22 * np.sin(t * 4.5 * TAU), -0.95 + t * 1.25, 0]),
            t_range=[0, 1], color=VIOLET, stroke_width=4.2,
        )
        wave_v.layout_ok = True
        self.play(
            ReplacementTransform(wave_g, wave_v),
            lam_t.animate.set_value(400.0),
            FadeOut(w_marks), FadeOut(w_lbl),
            run_time=1.9,
            rate_func=smooth,
        )
        self.play(FadeOut(wave_v), lam_t.animate.set_value(520.0), run_time=1.1)

        # Beat 3: Wider collecting angle narrows spots again
        self.at("a wider collecting angle")
        self.play(na_t.animate.set_value(1.4), run_time=2.6, rate_func=smooth)

        self.at("numerical aperture")
        na_lbl = T("numerical aperture (NA)", size=24, color=WHITE).move_to([-3.3, 1.15, 0])
        self.play(FadeIn(na_lbl, shift=UP * 0.1), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------------------
# S09: 520 nm, 0.61 * 520 / 1.4 ≈ 227 nm, Rayleigh gap & profile
# ------------------------------------------------------------------------------
class S09ColSetup(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        vp = make_viewport(bg_color="#090E15", bg_opacity=0.96)
        tag = scope_tag("schematic")
        slide_line = Rectangle(width=3.2, height=0.20, stroke_color=WHITE, stroke_width=2.6,
                               fill_color=WHITE, fill_opacity=0.22).move_to([-3.3, -1.35, 0])
        p1 = Dot([-3.65, -1.14, 0], radius=0.10, color=GREEN)
        p2 = Dot([-2.95, -1.14, 0], radius=0.10, color=GREEN)
        cone_grp = make_na_lens_cone(1.4, slide_y=-1.14, lens_y=0.55, x_center=-3.3, color=GREEN)

        # Start with the computed profile already visible so the right panel is NEVER empty!
        P = make_profile_plot(box=(0.45, 5.75, -1.32, 1.50), xr=(-420, 420), yr=(0, 1.35), xlabel="position (nm)")
        t_draw = ValueTracker(-420.0)
        c_l = P.curve(lambda x: airy_1d(x, -113.5, 520.0, 1.4), color=GREEN, width=2.6, opacity=0.45)
        c_r = P.curve(lambda x: airy_1d(x, +113.5, 520.0, 1.4), color=GREEN, width=2.6, opacity=0.45)
        c_s = P.live_curve(lambda x: airy_1d(x, -113.5, 520.0, 1.4) + airy_1d(x, +113.5, 520.0, 1.4),
                           t_draw, color=GREEN, width=6.0)
        self.add(badge, vp, slide_line, p1, p2, cone_grp, P, c_l, c_r, c_s, tag)

        # Sweep the curve in while 520 nm is spoken
        self.at("520")
        lam_lbl = M("520 nm", size=28, color=GREEN).next_to(cone_grp.cone, RIGHT, buff=0.18)
        self.play(FadeIn(lam_lbl), t_draw.animate.set_value(420.0), run_time=2.2, rate_func=smooth)

        self.at("billionths")
        nm_note = T("billionths of a meter", size=22, color=TEXT).next_to(lam_lbl, DOWN, buff=0.14)
        self.play(FadeIn(nm_note), run_time=0.6)

        # Build equation cleanly above the plot (never colliding with curves!)
        self.at("multiply wavelength")
        self.play(FadeOut(nm_note), run_time=0.25)
        eq1 = M("0.61 × 520 nm", size=30, color=TEXT).move_to([VIEW_CENTER[0], 2.75, 0])
        self.play(FadeIn(eq1, shift=UP * 0.1), run_time=0.6)

        self.at("then divide")
        eq2 = M("0.61 × 520 nm ÷ NA", size=30, color=TEXT).move_to([VIEW_CENTER[0], 2.75, 0])
        self.play(swap(eq1, eq2, run_time=0.6))

        self.at("at na")
        na_lbl = M("NA 1.4", size=28, color=WHITE).next_to(cone_grp.lens, UP, buff=0.18)
        self.play(FadeIn(na_lbl), run_time=0.5)

        self.at("227")
        eq3 = M("0.61 × 520 nm ÷ 1.4 ≈ 227 nm", size=28, color=GREEN).move_to([VIEW_CENTER[0], 2.75, 0])
        gap_bar = make_gap_bar(p1.get_center()[0], p2.get_center()[0], -1.82, "227 nm",
                               color=WHITE, label_dir=DOWN, size=26, buff=0.22)
        ideal_tag = T("ideal", size=24, color=WHITE).move_to([VIEW_CENTER[0] + 2.25, -2.92, 0])
        self.play(swap(eq2, eq3, run_time=0.6), FadeIn(gap_bar), FadeIn(ideal_tag))
        self.finish()


# ------------------------------------------------------------------------------
# Shared builder for S10, S11 (pause), S12 (answer)
# ------------------------------------------------------------------------------
def _build_s10_world(na_val=1.4, show_before_tag=True):
    badge = level_badge(2)
    vp = make_viewport(bg_color="#090E15", bg_opacity=0.96)
    tag = scope_tag("schematic")
    slide_line = Rectangle(width=3.2, height=0.20, stroke_color=WHITE, stroke_width=2.6,
                           fill_color=WHITE, fill_opacity=0.22).move_to([-3.3, -1.35, 0])
    p1 = Dot([-3.65, -1.14, 0], radius=0.10, color=GREEN)
    p2 = Dot([-2.95, -1.14, 0], radius=0.10, color=GREEN)
    gap_bar = make_gap_bar(p1.get_center()[0], p2.get_center()[0], -1.82, "227 nm",
                           color=WHITE, label_dir=DOWN, size=26, buff=0.22)
    cone_grp = make_na_lens_cone(na_val, slide_y=-1.14, lens_y=0.55, x_center=-3.3, color=GREEN)
    lam_lbl = M("520 nm", size=26, color=GREEN).move_to([-1.58, -0.35, 0])
    na_lbl = M(f"NA {na_val:g}", size=28, color=WHITE).next_to(cone_grp.lens, UP, buff=0.18)
    P = make_profile_plot(box=(0.45, 5.75, -1.32, 1.50), xr=(-420, 420), yr=(0, 1.35), xlabel="position (nm)")
    c_l = P.curve(lambda x: airy_1d(x, -113.5, 520.0, 1.4), color=GREEN, width=2.6, opacity=0.45)
    c_r = P.curve(lambda x: airy_1d(x, +113.5, 520.0, 1.4), color=GREEN, width=2.6, opacity=0.45)
    c_s = P.curve(lambda x: airy_1d(x, -113.5, 520.0, 1.4) + airy_1d(x, +113.5, 520.0, 1.4), color=GREEN, width=6.0)
    before = T("Before swap", size=24, color=GOLD).move_to([VIEW_CENTER[0] + 1.90, 2.02, 0]) if show_before_tag else VGroup()
    return dict(badge=badge, vp=vp, tag=tag, slide_line=slide_line, p1=p1, p2=p2, gap_bar=gap_bar,
                cone_grp=cone_grp, lam_lbl=lam_lbl, na_lbl=na_lbl, P=P, c_l=c_l, c_r=c_r, c_s=c_s, before=before)


# ------------------------------------------------------------------------------
# S10: Predict - switch to NA 1, keep 227 nm gap & 520 nm light
# ------------------------------------------------------------------------------
class S10ColPredict(SpokenScene):
    def construct(self):
        w = _build_s10_world(na_val=1.4, show_before_tag=True)
        self.add(w["badge"], w["vp"], w["slide_line"], w["p1"], w["p2"], w["gap_bar"],
                 w["cone_grp"], w["lam_lbl"], w["na_lbl"], w["P"], w["c_l"], w["c_r"], w["c_s"],
                 w["before"], w["tag"])

        self.at("switch to a lens")
        new_cone = make_na_lens_cone(1.0, slide_y=-1.14, lens_y=0.55, x_center=-3.3, color=GREEN)
        new_na_lbl = M("NA 1", size=28, color=WHITE).next_to(new_cone.lens, UP, buff=0.18)
        self.play(
            Transform(w["cone_grp"], new_cone),
            swap(w["na_lbl"], new_na_lbl, run_time=0.8),
            run_time=1.8,
            rate_func=smooth,
        )

        self.at("do they still")
        q = T("Still two spots by the test?", size=32, color=GOLD, weight=BOLD).move_to([VIEW_CENTER[0], 2.75, 0])
        self.play(FadeIn(q, shift=DOWN * 0.12), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------------------
# S11: Silent PredictPause (4.5 s)
# ------------------------------------------------------------------------------
class S11Pause(PredictPause):
    SECONDS = 4.5

    def construct(self):
        w = _build_s10_world(na_val=1.0, show_before_tag=True)
        q = T("Still two spots by the test?", size=32, color=GOLD, weight=BOLD).move_to([VIEW_CENTER[0], 2.75, 0])
        self.add(w["badge"], w["vp"], w["slide_line"], w["p1"], w["p2"], w["gap_bar"],
                 w["cone_grp"], w["lam_lbl"], w["na_lbl"], w["P"], w["c_l"], w["c_r"], w["c_s"],
                 w["before"], w["tag"], q)
        # Put countdown ring in empty bottom-left corner so ZERO overlap with viewport labels or scope_tag!
        ring, run = countdown(self.SECONDS, center=(-5.55, -2.92, 0), radius=0.44, color=GOLD)
        self.add(ring)
        self.play(run)
        self.finish()


# ------------------------------------------------------------------------------
# S12: Answer - NA 1 gives 317.2 nm > 227 nm, peaks merge
# ------------------------------------------------------------------------------
class S12ColAnswer(SpokenScene):
    def construct(self):
        w = _build_s10_world(na_val=1.0, show_before_tag=True)
        q = T("Still two spots by the test?", size=32, color=GOLD, weight=BOLD).move_to([VIEW_CENTER[0], 2.75, 0])
        na_t = ValueTracker(1.4)

        self.add(w["badge"], w["vp"], w["slide_line"], w["p1"], w["p2"], w["gap_bar"],
                 w["cone_grp"], w["lam_lbl"], w["na_lbl"], w["P"], w["tag"], q, w["before"])

        P = w["P"]
        c_l = always_redraw(lambda: P.curve(
            lambda x: airy_1d(x, -113.5, 520.0, na_t.get_value()), color=GREEN, width=2.6, opacity=0.45,
        ))
        c_r = always_redraw(lambda: P.curve(
            lambda x: airy_1d(x, +113.5, 520.0, na_t.get_value()), color=GREEN, width=2.6, opacity=0.45,
        ))
        c_s = always_redraw(lambda: P.curve(
            lambda x: airy_1d(x, -113.5, 520.0, na_t.get_value()) + airy_1d(x, +113.5, 520.0, na_t.get_value()),
            color=GREEN, width=6.0,
        ))
        self.add(c_l, c_r, c_s)

        self.at("the narrower cone")
        ideal_tag = T("ideal", size=24, color=WHITE).move_to([VIEW_CENTER[0] + 2.25, 2.02, 0])
        self.play(FadeOut(w["before"], run_time=0.3), FadeOut(q, run_time=0.3))
        self.play(
            FadeIn(ideal_tag),
            na_t.animate.set_value(1.0),
            run_time=2.6,
            rate_func=smooth,
        )

        self.at("dividing by")
        eq = M("0.61 × 520 nm ÷ 1 = 317.2 nm", size=30, color=GREEN).move_to([VIEW_CENTER[0], 2.75, 0])
        self.play(FadeIn(eq, shift=DOWN * 0.12), run_time=0.6)

        self.at("317")
        half_317 = 0.35 * (317.2 / 227.0)
        min_bar = make_gap_bar(-3.3 - half_317, -3.3 + half_317, -2.65, "317.2 nm min gap",
                               color=WHITE, label_dir=DOWN, size=24, buff=0.22)
        self.play(FadeIn(min_bar, shift=UP * 0.1), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------------------
# S13: Calibration bead check (ideal vs worse than predicted, schematic)
# Hex hops College -> Graduate on "real lenses can"
# ------------------------------------------------------------------------------
class S13GradBlurCheck(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        vp = make_viewport(bg_color="#090E15", bg_opacity=0.96)
        tag = scope_tag("schematic")
        slide_line = Rectangle(width=3.2, height=0.20, stroke_color=WHITE, stroke_width=2.6,
                               fill_color=WHITE, fill_opacity=0.22).move_to([-3.3, -1.35, 0])
        cone_grp = make_na_lens_cone(1.0, slide_y=-1.14, lens_y=0.55, x_center=-3.3, color=GREEN)
        bead = Dot([-3.3, -1.14, 0], radius=0.07, color=GREEN)
        bead_lbl = T("calibration bead", size=24, color=GREEN).move_to([-3.3, -1.80, 0])
        settings_lbl = M("NA 1 · 520 nm · same settings", size=22, color=WHITE).move_to([-3.3, 1.15, 0])

        P = make_profile_plot(box=(0.45, 5.75, -1.32, 1.50), xr=(-650, 650), yr=(0, 1.25), xlabel="position")
        c_ideal = P.curve(lambda x: airy_1d(x, 0.0, 520.0, 1.0), color=GREEN, width=4.8)
        ideal_lbl = T("ideal", size=24, color=GREEN).move_to([VIEW_CENTER[0] - 0.1, 2.02, 0])
        self.add(badge, vp, slide_line, cone_grp, P, tag)

        self.at("real lenses can")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("glowing bead")
        self.play(FadeIn(bead, scale=1.6), FadeIn(bead_lbl), FadeIn(settings_lbl), run_time=0.8)
        self.play(Create(c_ideal), FadeIn(ideal_lbl), run_time=1.8)

        self.at("its spot shows")
        obs_fn = lambda x: 0.72 * np.exp(-((x - 55.0) / 310.0) ** 2) + 0.14 * np.exp(-((x + 180.0) / 220.0) ** 2)
        c_obs = P.curve(obs_fn, color=WHITE, width=5.2)
        obs_lbl = T("worse than predicted (schematic)", size=22, color=WHITE).move_to([VIEW_CENTER[0], 2.75, 0])
        self.play(Create(c_obs), FadeIn(obs_lbl), run_time=2.0)

        self.at("a broader spot")
        w_arrow = DoubleArrow(P.pt(-340, 0.36), P.pt(400, 0.36), buff=0, color=GOLD, stroke_width=3.5,
                              max_tip_length_to_length_ratio=0.06)
        poor_lbl = T("broader spot = poorer resolution", size=24, color=GOLD).move_to([VIEW_CENTER[0] - 0.55, -3.02, 0])
        self.play(Create(w_arrow), FadeIn(poor_lbl), run_time=1.1)
        self.finish()


# ------------------------------------------------------------------------------
# S14: Unlabeled control slide vs labeled sample (background glow)
# ------------------------------------------------------------------------------
class S14GradBackground(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        tp = TwoPanel("labeled sample", "unlabeled control", colors=(GREEN, WHITE),
                      top=1.55, bottom=-2.45, gap=0.35, width=12.4, size=30)
        settings = M("same settings · same exposure", size=24, color=WHITE).move_to([1.3, 2.15, 0])

        lc = tp.area("left")[0]
        left_cells = make_view_cells(center=lc, scale=1.24, outline_op=0.28, inner_op=0.06, labeled_idx=(0, 1))
        for i in (0, 1):
            left_cells[i][1].set_fill(GREEN, opacity=0.95).set_stroke(GREEN, width=3.2, opacity=1.0)
        left_cells[2].set_opacity(0.22)

        rc = tp.area("right")[0]
        right_cells = make_view_cells(center=rc, scale=1.24, outline_op=0.20, inner_op=0.04)
        bg_glow = RoundedRectangle(corner_radius=0.14, width=tp.area("right")[1] + 0.1,
                                   height=tp.area("right")[2] + 0.1, stroke_width=0,
                                   fill_color=GREEN, fill_opacity=0.0).move_to(rc)
        self.add(badge, tp, settings, left_cells, bg_glow, right_cells, tag)

        self.at("should look dark")
        dark_lbl = T("expected: dark", size=24, color=TEXT).move_to([rc[0], -2.92, 0])
        self.play(FadeIn(dark_lbl), run_time=0.8)

        self.at("any glow is background")
        bg_lbl = T("background", size=28, color=GREEN, weight=BOLD).move_to([rc[0], -2.92, 0])
        self.play(
            bg_glow.animate.set_fill(GREEN, opacity=0.32),
            swap(dark_lbl, bg_lbl, run_time=0.6),
            run_time=2.2,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S15: What light microscopy enabled (3 small animated objects, no big cards)
# ------------------------------------------------------------------------------
class S15GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        vp = make_viewport(center=[-3.6, -0.45, 0], w=4.3, h=3.6, bg_color="#090E15", bg_opacity=0.96)
        v_cells = make_view_cells(center=[-3.6, -0.45, 0], scale=0.88, outline_op=0.34, inner_op=0.07, labeled_idx=(0, 1))
        for i in (0, 1):
            v_cells[i][1].set_fill(GREEN, opacity=0.92).set_stroke(GREEN, width=2.8, opacity=1.0)
        self.add(badge, vp, v_cells, tag)

        # 1. Filament dynamics: TEAL filament extending and retracting at its end
        self.at("filaments growing")
        f_len = ValueTracker(1.0)
        fil_x0, fil_y = -0.35, 1.35
        fil = always_redraw(lambda: Line([fil_x0, fil_y, 0], [fil_x0 + f_len.get_value(), fil_y, 0],
                                         color=TEAL, stroke_width=12).set_cap_style(CapStyleType.ROUND))
        fil_lbl = T("filament dynamics", size=26, color=TEXT).move_to([3.55, fil_y, 0])
        self.add(fil)
        self.play(FadeIn(fil_lbl), f_len.animate.set_value(2.15), run_time=1.0, rate_func=smooth)
        self.play(f_len.animate.set_value(0.95), run_time=1.0, rate_func=smooth)

        # 2. Ciliary filament sliding: opened TEAL bundle with rows sliding lengthwise
        self.at("filaments sliding")
        s_off = ValueTracker(0.0)
        cil_x, cil_y = 0.65, -0.15
        top_fil = always_redraw(lambda: Line([cil_x - 0.9 + s_off.get_value(), cil_y + 0.16, 0],
                                             [cil_x + 0.9 + s_off.get_value(), cil_y + 0.16, 0],
                                             color=TEAL, stroke_width=10).set_cap_style(CapStyleType.ROUND))
        bot_fil = always_redraw(lambda: Line([cil_x - 0.9 - s_off.get_value(), cil_y - 0.16, 0],
                                             [cil_x + 0.9 - s_off.get_value(), cil_y - 0.16, 0],
                                             color=TEAL, stroke_width=10).set_cap_style(CapStyleType.ROUND))
        cil_lbl = T("ciliary filament sliding", size=26, color=TEXT).move_to([3.85, cil_y, 0])
        self.add(top_fil, bot_fil)
        self.play(FadeIn(cil_lbl), s_off.animate.set_value(0.46), run_time=1.4, rate_func=smooth)

        # 3. Motor steps: broad GREEN spot moving along TEAL track + WHITE center marker
        self.at("motor steps")
        m_pos = ValueTracker(0.0)
        trk_y = -1.65
        track = Line([-0.35, trk_y, 0], [1.75, trk_y, 0], color=TEAL, stroke_width=6)
        spot = always_redraw(lambda: VGroup(
            Circle(radius=0.40, stroke_width=0, fill_color=GREEN, fill_opacity=0.25),
            Circle(radius=0.22, stroke_width=0, fill_color=GREEN, fill_opacity=0.72),
            Dot(radius=0.07, color=WHITE),
        ).move_to([-0.1 + m_pos.get_value(), trk_y, 0]))
        mot_lbl = T("motor steps", size=26, color=TEXT).move_to([3.55, trk_y, 0])
        self.add(track, spot)
        self.play(FadeIn(mot_lbl), m_pos.animate.set_value(1.55), run_time=2.0, rate_func=smooth)

        self.play(FadeOut(fil), FadeOut(fil_lbl), FadeOut(top_fil), FadeOut(bot_fil), FadeOut(cil_lbl),
                  FadeOut(track), FadeOut(spot), FadeOut(mot_lbl), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------------------
# S16: Close - badge grows into full HopLadder, 4 rung titles filled on cues
# ------------------------------------------------------------------------------
class S16Close(SpokenScene):
    def construct(self):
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
            spacing=1.32,
            text_w=5.1,
            hex_h=0.62,
            level_size=22,
            title_size=24,
        )
        vp = make_viewport(center=[3.25, -0.1, 0], w=5.2, h=4.5, bg_color="#090E15", bg_opacity=0.96)
        v_cells = make_view_cells(center=[3.25, -0.1, 0], scale=1.18, outline_op=0.40, inner_op=0.12, labeled_idx=(0, 1))
        for i in (0, 1):
            v_cells[i][1].set_fill(GREEN, opacity=0.95).set_stroke(GREEN, width=3.0, opacity=1.0)
        pair_spot = airy_disk_group([3.25 + 1.05, -0.85, 0], 520.0, 1.0, nm_to_unit=0.0022, color=GREEN, n_rings=2)
        pair_lbl = M("227 nm pair", size=22, color=WHITE).next_to(pair_spot, DOWN, buff=0.14)
        tag = scope_tag("schematic")

        badge_start = level_badge(3)
        self.add(badge_start, vp, v_cells, pair_spot, pair_lbl, tag)
        self.play(ReplacementTransform(badge_start, lad), run_time=0.55, rate_func=smooth)

        # Rung titles on the exact cues from TASK.md
        self.at("light")
        self.play(FadeIn(lad.fill(0, "Make tiny things look bigger")), run_time=0.5)

        self.at("makes")
        self.play(FadeIn(lad.fill(1, "Make features stand out")), run_time=0.5)

        self.at("bigger")
        self.play(FadeIn(lad.fill(2, "Tell nearby points apart")), run_time=0.5)

        self.at("easier")
        self.play(FadeIn(lad.fill(3, "Test the real blur")), run_time=0.5)

        self.finish()


# ------------------------------------------------------------------------------
# S17: Standard EndCard (exact endLine from script.json, no construct override)
# ------------------------------------------------------------------------------
class S17End(EndCard):
    LINE = "Light microscopy makes tiny things bigger and easier to see, but light limits the detail."
