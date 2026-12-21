# COLOUR MAP (one colour per concept for the whole film)
#   TISSUE_FILL / TISSUE_EDGE : SLATE-BLUE (#2B4257 / #567B9C) — intact living tissue block
#   VISIBLE                   : CYAN (#3FB8C0) — ordinary visible light (shorter wave, scatters)
#   IR                        : CRIMSON (#E05263) — infrared laser beam & photons (longer wave)
#   FLUOR                     : GREEN (#4ADE80) — fluorescent dye, fluorescence glow, signal traces
#   CELL_A                    : GOLD (#D4A843) — Cell A tag/trace (higher baseline), rung highlight, Hex
#   CELL_B                    : PURPLE (#B07CFF) — Cell B tag/trace (lower baseline)
#   BG_LIGHT                  : GRAY (#94A3B8) — background light / unwanted haze / background floor
#   TEXT                      : near-white — subject labels, formulas, titles
#   GREY                      : muted neutral — axis lines, ticks, scope tags
#
# ONE WORLD CARRIED ACROSS SCENES:
#   A schematic cross-section of a thick SLATE-BLUE block of intact living tissue containing
#   anchored layered cells. It transforms into magnifying/objective focusing (s02), splits for
#   visible-vs-infrared comparison (s03), fills with streaming crimson photons (s04), shrinks
#   left to feed application icons (s05), sits beside live ΔF/F0 traces for Cells A & B (s06–s09),
#   becomes control panels (s10), wide-field noisy scans & electrical probe (s11), enabled map
#   icons (s12), and sweeps cleanly beside the full HopLadder (s13).
#
# SCENE-BY-SCENE MOTION (what changes & what it is computed from):
#   s00_g7_hook       : CYAN light rays propagate into tissue and scatter by a seeded random walk
#                       in the upper layer, building a hazy cloud while hiding the deep cell.
#   s01_title         : Standard TitleCard (LESSON="Methods Library", TITLE from script.json).
#   s02_g7_focus      : Parallel rays focus through a magnifying glass, morph into an objective lens
#                       with a single CRIMSON hyperbolic beam waist w(z), then sweep across deep cells
#                       lighting a 2D pixel map wherever the focal waist passes over a cell mask.
#   s03_hs_infrared   : Zoom ring enlarges one deep cell with dye dots & absorb/emit arrows; tissue
#                       splits into left CYAN short-wave sin(kx) ray scattering sideways vs right
#                       CRIMSON long-wave sin(kx/2) ray penetrating deep; energy bars scale to E ∝ 1/λ.
#   s04_hs_paired     : CRIMSON photons stream along the hyperbolic cone density n(z) ∝ 1/w(z)²;
#                       inset energy meter nudges to 0.5 and decays on a lone hit, then jumps to 1.0
#                       and bursts GREEN on two simultaneous hits; only the waist gets paired hits.
#   s05_hs_uses       : Deep scanned plane shrinks left; three small schematic patches pop in per clause
#                       with moving GREEN elements (branching neuron pulse, crawling immune cells,
#                       expanding tumor cluster).
#   s06_col_readout   : Live Cell A (GOLD) and Cell B (PURPLE) brightness trace draws in time; a GRAY
#                       background floor drops out and shifts F & F0 down together; formula builds;
#                       laser-power slider scales F & F0 proportionally while computed ΔF/F0 holds constant.
#   s07_col_predict   : Computed Cell A (20→30) and Cell B (8→16) traces draw live over time as the
#                       two tissue cells brighten proportionally; question card appears.
#   s08_pause         : PredictPause holding cells, both traces, formula, and question for 4.5 s.
#   s09_col_answer    : Computed arithmetic builds (10/20=0.5, 8/8=1, 2× larger); y-axis smoothly
#                       interpolates from raw background-removed brightness to ΔF/F0 so B towers 2× over A.
#   s10_grad_controls : Unlabeled tissue panel develops rising GRAY background haze; sharp-pattern
#                       panel blurs via Gaussian convolution of band intensities; extra-dye inset shows
#                       GREEN dye dots latching onto pale signal dots while response curve flattens/stretches.
#   s11_grad_limits   : Fixed-clock scan box expands so dwell time falls and Poisson shot noise (seeded)
#                       grows on the GREEN trace until the bump disappears; coarse frame ticks smear a
#                       fast spike; pipette records crisp direct spike ticks above the slower glow curve.
#   s12_grad_enabled  : Deep plane shifts left; three small schematic icons pop in per clause (color-banded
#                       brain layout grid, clustered retinal scatter, GREEN activity dots onto B&W wiring).
#   s13_close         : Mini corner badge morphs into the full HopLadder at left (here=3), filling rungs
#                       on cues while the CRIMSON cone cleanly sweeps deep cells at right.
#   s14_end           : Standard EndCard with verbatim endLine from script.json.

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film colour map
TISSUE_FILL = "#2B4257"
TISSUE_EDGE = "#567B9C"
CELL_DARK = "#1E3040"
VISIBLE = "#3FB8C0"       # cyan
IR = "#E05263"            # crimson
FLUOR = "#4ADE80"         # green
CELL_A = GOLD             # gold (#D4A843)
CELL_B = "#B07CFF"        # purple
BG_LIGHT = "#94A3B8"      # gray

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Shared helpers
def level_badge(level_index, x=-5.88, y_bottom=1.96, spacing=0.36):
    """Mini HopLadder in the top-left safe box (x -6.3..-3.6, y 1.7..3.5).
    Returns a VGroup with attributes: .hex, .gold, .label, .rung_y(i), .stand(i), .label_pos."""
    half = 0.21
    top = y_bottom + 3 * spacing
    rails = VGroup(
        Line([x - half, y_bottom - 0.10, 0], [x - half, top + 0.22, 0], color=TEXT, stroke_width=2.8),
        Line([x + half, y_bottom - 0.10, 0], [x + half, top + 0.22, 0], color=TEXT, stroke_width=2.8),
    )
    rungs = VGroup(*[
        Line([x - half, y_bottom + i * spacing, 0], [x + half, y_bottom + i * spacing, 0],
             color=TEXT, stroke_width=3.6)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    def rung_y(i):
        return y_bottom + i * spacing

    gold = Line([x - half * 0.85, rung_y(level_index), 0], [x + half * 0.85, rung_y(level_index), 0],
                color=GOLD, stroke_width=4.0)
    gold.layout_ok = True
    hexm = hex_mascot(0.36)
    hexm.layout_ok = True

    def stand(i):
        return np.array([x, rung_y(i) + hexm.height / 2 + 0.03, 0.0])

    hexm.move_to(stand(level_index))
    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label_pos = np.array([x + half + 0.24, (y_bottom + top) / 2, 0.0])
    label.move_to(label_pos, aligned_edge=LEFT)
    label.layout_ok = True

    badge = VGroup(rails, rungs, gold, hexm, label)
    badge.rails, badge.rungs, badge.gold, badge.hex, badge.label = rails, rungs, gold, hexm, label
    badge.rung_y = rung_y
    badge.stand = stand
    badge.label_left = label_pos
    badge.level_index = level_index
    badge.layout_ok = True
    return badge


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hex hops up one rung on the badge, gold moves up, level name swaps, quick 1.18x pulse once."""
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to(badge.label_left, aligned_edge=LEFT)
    new_label.layout_ok = True

    ladder_part = VGroup(badge.rails, badge.rungs, badge.gold, badge.hex)
    scene.play(
        badge.hex.animate(path_arc=-0.95).move_to(badge.stand(new_level)),
        badge.gold.animate.move_to([badge.gold.get_center()[0], badge.rung_y(new_level), 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = new_level
    scene.play(ladder_part.animate.scale(1.15), rate_func=there_and_back, run_time=0.22)


def make_tissue_block(center=(0.0, -0.45, 0.0), w=9.2, h=4.8, show_cells=True, deep_highlight=False,
                      seed=7):
    """Build the carried SLATE-BLUE cross-section of living tissue with anchored layered cells."""
    cx, cy, _ = center
    rect = RoundedRectangle(
        corner_radius=0.18, width=w, height=h,
        fill_color=TISSUE_FILL, fill_opacity=0.88,
        stroke_color=TISSUE_EDGE, stroke_width=3.2
    ).move_to([cx, cy, 0.0])
    top_y = cy + h / 2
    bot_y = cy - h / 2
    # subtle tissue layer lines (depth cues)
    layers = VGroup()
    for frac in (0.28, 0.56, 0.80):
        ly = top_y - frac * h
        ln = Line([cx - w / 2 + 0.08, ly, 0], [cx + w / 2 - 0.08, ly, 0],
                  color=TISSUE_EDGE, stroke_width=1.4, stroke_opacity=0.35)
        ln.layout_ok = True
        layers.add(ln)
    cells = VGroup()
    deep_cell = None
    if show_cells:
        rng = np.random.default_rng(seed)
        row_fracs = [0.16, 0.38, 0.59, 0.78]
        for r_idx, rf in enumerate(row_fracs):
            ry = top_y - rf * h
            ncols = 5 if r_idx < 3 else 4
            for c_idx in range(ncols):
                fx = (c_idx + 0.5) / ncols
                rx = cx - w / 2 + 0.45 + fx * (w - 0.9) + rng.uniform(-0.18, 0.18)
                ry_j = ry + rng.uniform(-0.10, 0.10)
                cw = rng.uniform(0.68, 0.92) * (w / 9.2)
                ch = rng.uniform(0.38, 0.52) * (h / 4.8)
                is_deep_target = (r_idx == 3 and c_idx == ncols // 2)
                cell = Ellipse(
                    width=cw, height=ch,
                    fill_color=CELL_DARK, fill_opacity=0.72,
                    stroke_color=TISSUE_EDGE, stroke_width=1.8 if not (is_deep_target and deep_highlight) else 3.0
                ).move_to([rx, ry_j, 0.0])
                cell.layout_ok = True
                cells.add(cell)
                if is_deep_target:
                    deep_cell = cell
    g = VGroup(rect, layers, cells)
    g.rect, g.layers, g.cells, g.deep_cell = rect, layers, cells, deep_cell
    g.top_y, g.bot_y, g.cx, g.cy, g.w, g.h = top_y, bot_y, cx, cy, w, h
    return g


def hyperbolic_cone_polygon(x_focus, y_focus, y_top, y_bot, w0=0.10, z_r=0.58, color=IR, opacity=0.26, n=28):
    """Single laser cone polygon with physical Gaussian-beam hyperbolic waist w(z) = w0 * sqrt(1 + ((z-z0)/z_r)^2)."""
    zs_down = np.linspace(y_top, y_bot, n)
    zs_up = zs_down[::-1]
    left_pts = [[x_focus - w0 * np.sqrt(1.0 + ((z - y_focus) / z_r) ** 2), z, 0.0] for z in zs_down]
    right_pts = [[x_focus + w0 * np.sqrt(1.0 + ((z - y_focus) / z_r) ** 2), z, 0.0] for z in zs_up]
    poly = Polygon(*(left_pts + right_pts), fill_color=color, fill_opacity=opacity, stroke_color=color,
                   stroke_width=1.8, stroke_opacity=0.75)
    poly.layout_ok = True
    return poly


def beam_half_width(z, z_focus, w0=0.10, z_r=0.58):
    return w0 * np.sqrt(1.0 + ((z - z_focus) / z_r) ** 2)


def make_objective_lens(center, width=2.4, height=0.55):
    """Clean schematic microscope objective lens trapezoid + curved lower glass element."""
    cx, cy, _ = center
    body = Polygon(
        [cx - width * 0.56, cy + height * 0.85, 0],
        [cx + width * 0.56, cy + height * 0.85, 0],
        [cx + width * 0.36, cy - height * 0.25, 0],
        [cx - width * 0.36, cy - height * 0.25, 0],
        fill_color="#3B4D61", fill_opacity=0.95, stroke_color=TEXT, stroke_width=2.6
    )
    glass = ArcBetweenPoints(
        [cx - width * 0.32, cy - height * 0.25, 0],
        [cx + width * 0.32, cy - height * 0.25, 0],
        angle=0.55, stroke_color=TEXT, stroke_width=2.8, fill_color=VISIBLE, fill_opacity=0.22
    )
    return VGroup(body, glass)


# ------------------------------------------------------------------ S00: Hook
class S00G7Hook(SpokenScene):
    def construct(self):
        tissue = make_tissue_block(center=(0.0, -0.45, 0.0), w=9.4, h=4.8, show_cells=True, deep_highlight=True, seed=11)
        deep = tissue.deep_cell
        deep.set_stroke(FLUOR, 2.4, opacity=0.65)
        deep_label = T("deep cell", size=26, color=TEXT).next_to(deep, DOWN, buff=0.14)
        surface_label = T("living tissue", size=28, color=TEXT).next_to(tissue.rect, UP, buff=0.16).shift(LEFT * 3.0)
        tag = scope_tag("schematic")

        # Seeded scattering random-walk trajectories for ordinary CYAN light entering from above
        rng = np.random.default_rng(17)
        n_rays = 24
        ray_paths = []
        for i in range(n_rays):
            x0 = rng.uniform(-0.85, 0.85)
            pts = [np.array([x0, tissue.top_y + 1.05, 0.0]), np.array([x0, tissue.top_y - 0.15, 0.0])]
            x, y = x0, tissue.top_y - 0.15
            dx, dy = rng.uniform(-0.22, 0.22), -rng.uniform(0.32, 0.48)
            for _ in range(7):
                ang = np.arctan2(dy, dx) + rng.normal(0.0, 0.82)
                step = rng.uniform(0.42, 0.65)
                x = np.clip(x + step * np.cos(ang), -tissue.w / 2 + 0.35, tissue.w / 2 - 0.35)
                y = np.clip(y + step * np.sin(ang), tissue.cy + 0.15, tissue.top_y - 0.12)
                dx, dy = np.cos(ang), np.sin(ang)
                pts.append(np.array([x, y, 0.0]))
            ray_paths.append(pts)

        # Progress tracker drives both the scattering rays and the upper-layer haze cloud
        prog = ValueTracker(0.0)

        def build_rays():
            p = prog.get_value()
            g = VGroup()
            if p <= 0.01:
                return g
            # incoming collimated cyan beam above tissue
            in_frac = min(1.0, p / 0.22)
            beam_bot = (tissue.top_y + 1.05) - in_frac * 1.05
            beam = Rectangle(width=1.8, height=max(0.04, (tissue.top_y + 1.05) - beam_bot),
                             fill_color=VISIBLE, fill_opacity=0.28, stroke_width=0)
            beam.move_to([0.0, (tissue.top_y + 1.05 + beam_bot) / 2, 0.0])
            beam.layout_ok = True
            g.add(beam)
            # scattered random-walk rays inside upper tissue
            sp = np.clip((p - 0.18) / 0.82, 0.0, 1.0)
            if sp > 0.01:
                haze_w = 1.9 + 6.3 * sp
                haze_h = 0.4 + 1.85 * sp
                haze = Ellipse(width=haze_w, height=haze_h, fill_color=VISIBLE,
                               fill_opacity=0.28 * sp, stroke_width=0).move_to([0.0, tissue.top_y - 0.88 * sp - 0.28, 0.0])
                haze.layout_ok = True
                g.add(haze)
                for pts in ray_paths:
                    segs = len(pts) - 1
                    exact = sp * segs
                    k = int(exact)
                    frac = exact - k
                    sub = pts[:k + 1]
                    if k < segs:
                        sub.append(pts[k] + (pts[k + 1] - pts[k]) * frac)
                    if len(sub) >= 2:
                        m = VMobject(stroke_color=VISIBLE, stroke_width=2.6, stroke_opacity=0.72, fill_opacity=0)
                        m.set_points_as_corners(sub)
                        m.layout_ok = True
                        g.add(m)
            return g

        rays_live = always_redraw(build_rays)
        light_lab = T("ordinary light", size=28, color=VISIBLE).move_to([2.6, tissue.top_y + 0.55, 0.0])

        self.play(FadeIn(tissue), FadeIn(surface_label), FadeIn(deep_label), FadeIn(tag), run_time=0.7)
        self.add(rays_live)
        self.play(prog.animate.set_value(0.26), run_time=2.3, rate_func=linear)
        self.at("scattering ordinary light")
        self.play(FadeIn(light_lab), prog.animate.set_value(0.75), run_time=2.5, rate_func=linear)
        self.at("How can scientists watch")
        self.play(prog.animate.set_value(1.0), run_time=1.0, rate_func=linear)
        q_chip = chip("?", color=GOLD, size=38, pad=0.18, fill_opacity=0.25).next_to(deep, RIGHT, buff=0.52)
        self.at("single cells deep inside")
        self.play(FadeIn(q_chip, scale=0.8), run_time=0.55)
        self.play(q_chip.animate.scale(1.12), rate_func=there_and_back, run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S01: Title
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Two-Photon Microscopy, From Deep Focus to Controls"


# ------------------------------------------------------------------ S02: Grade 7 Focus
class S02G7Focus(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        heading = T("two-photon microscopy", size=34, color=TEXT, weight=BOLD).move_to([0.9, 3.05, 0.0])
        self.add(badge, tag)

        # Build carried tissue block and objective lens (introduced during magnifying-glass morph)
        tissue = make_tissue_block(center=(0.6, -0.85, 0.0), w=8.8, h=4.1, show_cells=True, seed=21)
        deep_cells = sorted([c for c in tissue.cells if c.get_center()[1] < tissue.cy - 0.75],
                            key=lambda c: c.get_center()[0])
        y_focus = float(np.mean([c.get_center()[1] for c in deep_cells]))
        lens_x = 0.6
        y_lens_bot = tissue.top_y + 0.65

        # Magnifying glass schematic focusing parallel pale rays to one pinpoint
        mg_lens = Ellipse(width=2.8, height=0.52, fill_color=VISIBLE, fill_opacity=0.18,
                          stroke_color=TEXT, stroke_width=3.2).move_to([0.6, 1.35, 0.0])
        mg_handle = Line(mg_lens.get_right() + LEFT * 0.1, mg_lens.get_right() + RIGHT * 1.15 + DOWN * 0.45,
                         color=GOLD, stroke_width=6.0)
        mg_plane = Line([-2.8, -1.35, 0.0], [4.0, -1.35, 0.0], color=GREY, stroke_width=2.6)
        mg_rays = VGroup()
        for rx in np.linspace(-0.65, 1.85, 7):
            mg_rays.add(Line([rx, 2.45, 0.0], [rx, 1.35, 0.0], color=TEXT, stroke_width=2.0, stroke_opacity=0.6))
            mg_rays.add(Line([rx, 1.35, 0.0], [0.6, -1.35, 0.0], color=TEXT, stroke_width=2.0, stroke_opacity=0.6))
            mg_rays.add(Line([0.6, -1.35, 0.0], [0.6 + (0.6 - rx) * 0.42, -2.55, 0.0],
                             color=TEXT, stroke_width=1.6, stroke_opacity=0.28))
        pinpoint_mg = Dot([0.6, -1.35, 0.0], radius=0.11, color=GOLD)
        pinpoint_lab = T("one pinpoint", size=26, color=GOLD).next_to(pinpoint_mg, RIGHT, buff=0.45).shift(UP * 0.25)
        mg_group = VGroup(mg_rays, mg_lens, mg_handle, mg_plane, pinpoint_mg)

        self.at("two-photon microscopy")
        self.play(FadeIn(heading, shift=DOWN * 0.12), FadeIn(tissue, shift=UP * 0.15), run_time=0.8)

        self.at("Like a magnifying glass")
        self.play(FadeOut(tissue), FadeIn(mg_group), FadeIn(pinpoint_lab), run_time=1.0)
        self.play(pinpoint_mg.animate.scale(1.4), rate_func=there_and_back, run_time=0.6)

        # Morph magnifying glass into objective lens over the SLATE-BLUE tissue block
        obj_lens = make_objective_lens([lens_x, y_lens_bot + 0.30, 0.0], width=2.4, height=0.52)
        obj_lens.set_z_index(10)
        focus_x = ValueTracker(lens_x)

        def build_cone():
            fx = focus_x.get_value()
            y_top = y_lens_bot
            y_bot = tissue.bot_y + 0.12
            w0, z_r = 0.09, 0.50
            zs_down = np.linspace(y_top, y_bot, 28)
            zs_up = zs_down[::-1]
            slope = (fx - lens_x) / (y_focus - y_top)
            left_pts = [
                [lens_x + slope * (z - y_top) - w0 * np.sqrt(1.0 + ((z - y_focus) / z_r) ** 2), z, 0.0]
                for z in zs_down
            ]
            right_pts = [
                [lens_x + slope * (z - y_top) + w0 * np.sqrt(1.0 + ((z - y_focus) / z_r) ** 2), z, 0.0]
                for z in zs_up
            ]
            poly = Polygon(*(left_pts + right_pts), fill_color=IR, fill_opacity=0.28,
                           stroke_color=IR, stroke_width=1.8, stroke_opacity=0.75)
            poly.layout_ok = True
            return poly

        def build_spot():
            fx = focus_x.get_value()
            halo = Circle(radius=0.34, fill_color=FLUOR, fill_opacity=0.30, stroke_width=0).move_to([fx, y_focus, 0.0])
            core = Dot([fx, y_focus, 0.0], radius=0.10, color=FLUOR)
            halo.layout_ok = True
            core.layout_ok = True
            return VGroup(halo, core)

        cone_live = always_redraw(build_cone)
        spot_live = always_redraw(build_spot)

        self.at("a lens focuses laser light")
        self.play(
            FadeOut(pinpoint_lab), FadeOut(mg_plane), FadeOut(mg_handle), FadeOut(mg_rays), FadeOut(pinpoint_mg),
            ReplacementTransform(mg_lens, obj_lens),
            FadeIn(tissue),
            run_time=1.0,
        )
        self.add(cone_live)
        self.at("deep inside")
        self.add(spot_live)
        focus_lab = T("glow only at focus", size=26, color=FLUOR).move_to([3.3, y_focus, 0.0])
        self.play(FadeIn(focus_lab), run_time=0.5)

        self.at("Above and below")
        dim_lab = T("too spread out: dark", size=26, color=TEXT).move_to([3.2, tissue.top_y - 0.55, 0.0])
        self.play(FadeIn(dim_lab), run_time=0.6)
        self.wait(1.2)
        self.play(FadeOut(dim_lab), FadeOut(focus_lab), run_time=0.4)

        # Sweeping scan across deep cells illuminating each actual cell shape in glowing GREEN
        sweep_lab = T("sweeping spot-by-spot", size=26, color=FLUOR).move_to([0.6, tissue.bot_y - 0.36, 0.0])
        scan_active = ValueTracker(0.0)

        def build_revealed():
            if scan_active.get_value() < 0.5:
                return VGroup()
            fx = focus_x.get_value()
            g = VGroup()
            for c in deep_cells:
                cx, cy = c.get_center()[0], c.get_center()[1]
                half_w = c.width / 2
                prog = np.clip((fx - (cx - half_w * 0.8)) / (c.width * 0.9), 0.0, 1.0)
                if prog > 0.02:
                    lit = Ellipse(
                        width=c.width, height=c.height,
                        fill_color=FLUOR, fill_opacity=0.72 * prog,
                        stroke_color=FLUOR, stroke_width=2.8
                    ).move_to([cx, cy, 0.0])
                    lit.set_stroke(opacity=0.95 * prog)
                    lit.layout_ok = True
                    g.add(lit)
            return g

        revealed_live = always_redraw(build_revealed)
        self.at("sweeping that glowing pinpoint")
        self.play(FadeIn(sweep_lab), focus_x.animate.set_value(-3.1), run_time=0.45)
        scan_active.set_value(1.0)
        self.add(revealed_live)
        self.play(focus_x.animate.set_value(4.2), run_time=2.9, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ S03: High school Infrared
class S03HsInfrared(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # starts on Grade 7 so Hex hops up
        tag = scope_tag("schematic")
        tissue = make_tissue_block(center=(-0.95, -0.55, 0.0), w=6.9, h=4.5, show_cells=True, deep_highlight=True, seed=21)
        deep = tissue.deep_cell
        self.add(badge, tag, tissue)

        self.at("Scientists label cells")
        hop_badge(self, badge, 1, run_time=0.6)

        # Zoom ring highlighting one labeled deep cell containing added GREEN dye dots (well clear of tissue)
        zoom_ring = Circle(radius=0.52, stroke_color=FLUOR, stroke_width=3.2, fill_opacity=0).move_to(deep)
        zoom_circle = Circle(radius=1.22, fill_color=CELL_DARK, fill_opacity=0.95,
                             stroke_color=FLUOR, stroke_width=3.5).move_to([4.55, -0.35, 0.0])
        zoom_line = Line(zoom_ring.get_right(), zoom_circle.get_left(), color=FLUOR, stroke_width=2.2)
        rng = np.random.default_rng(31)
        dye_dots = VGroup(*[
            Dot(zoom_circle.get_center() + np.array([rng.uniform(-0.68, 0.68), rng.uniform(-0.68, 0.68), 0.0]),
                radius=0.09, color=FLUOR)
            for _ in range(9)
        ])
        dye_lab = T("fluorescent dye", size=28, color=FLUOR).next_to(zoom_circle, UP, buff=0.22)

        self.at("fluorescent dye")
        self.play(Create(zoom_ring), Create(zoom_line), FadeIn(zoom_circle), FadeIn(dye_dots), FadeIn(dye_lab),
                  run_time=0.9)

        # Absorption & emission arrows on one dye dot (clear labels)
        target_dot = dye_dots[0].get_center()
        in_arrow = Arrow(target_dot + LEFT * 0.90 + UP * 0.42, target_dot + LEFT * 0.12 + UP * 0.06,
                         color=TEXT, buff=0, stroke_width=4.0, max_tip_length_to_length_ratio=0.25)
        out_arrow = Arrow(target_dot + RIGHT * 0.12 + UP * 0.06, target_dot + RIGHT * 0.90 + UP * 0.48,
                          color=FLUOR, buff=0, stroke_width=4.0, max_tip_length_to_length_ratio=0.25)
        abs_lab = T("absorbs", size=24, color=TEXT).move_to(zoom_circle.get_bottom() + LEFT * 0.95 + DOWN * 0.36)
        emit_lab = T("glows back", size=24, color=FLUOR).move_to(zoom_circle.get_bottom() + RIGHT * 0.80 + DOWN * 0.36)

        self.at("absorbs light")
        self.play(GrowArrow(in_arrow), FadeIn(abs_lab), run_time=0.55)
        self.at("glows back")
        self.play(GrowArrow(out_arrow), FadeIn(emit_lab), run_time=0.50)
        self.play(dye_dots[0].animate.scale(1.5), rate_func=there_and_back, run_time=0.55)
        self.wait(0.35)

        # Side-by-side tissue split: CYAN visible light vs CRIMSON infrared (wide center gap for energy bars)
        self.play(
            FadeOut(zoom_ring), FadeOut(zoom_line), FadeOut(zoom_circle), FadeOut(dye_dots),
            FadeOut(dye_lab), FadeOut(in_arrow), FadeOut(out_arrow), FadeOut(abs_lab), FadeOut(emit_lab),
            FadeOut(tissue), run_time=0.5
        )

        left_tissue = make_tissue_block(center=(-3.25, -0.85, 0.0), w=4.1, h=3.6, show_cells=True,
                                        deep_highlight=True, seed=32)
        right_tissue = make_tissue_block(center=(3.25, -0.85, 0.0), w=4.1, h=3.6, show_cells=True,
                                         deep_highlight=True, seed=32)
        left_head = T("visible light", size=28, color=VISIBLE, weight=BOLD).move_to([-3.25, 1.55, 0.0])
        right_head = T("infrared", size=28, color=IR, weight=BOLD).move_to([3.25, 1.55, 0.0])

        self.play(FadeIn(left_tissue), FadeIn(right_tissue), FadeIn(left_head), FadeIn(right_head), run_time=0.6)

        # Animated wavy rays: CYAN shorter wavelength scatters; CRIMSON longer wavelength reaches deep
        wave_p = ValueTracker(0.0)
        rng2 = np.random.default_rng(41)
        scatter_dirs = [rng2.uniform(-1.35, 1.35) for _ in range(8)]

        def build_left_wave():
            p = wave_p.get_value()
            g = VGroup()
            if p <= 0.01:
                return g
            depth = min(1.0, p / 0.55) * 1.45
            y_top_w = left_tissue.top_y + 0.16
            ys = np.linspace(y_top_w, y_top_w - depth, 60)
            xs = -3.25 + 0.20 * np.sin(10.0 * (y_top_w - ys))
            w = VMobject(stroke_color=VISIBLE, stroke_width=3.6, fill_opacity=0)
            w.set_points_as_corners([[x, y, 0.0] for x, y in zip(xs, ys)])
            w.layout_ok = True
            g.add(w)
            sp = np.clip((p - 0.35) / 0.65, 0.0, 1.0)
            if sp > 0.01:
                haze = Ellipse(width=0.9 + 2.4 * sp, height=0.45 + 1.05 * sp, fill_color=VISIBLE,
                               fill_opacity=0.30 * sp, stroke_width=0).move_to([-3.25, left_tissue.top_y - 0.72, 0.0])
                haze.layout_ok = True
                g.add(haze)
                for ang in scatter_dirs:
                    start = np.array([-3.25, left_tissue.top_y - 0.66, 0.0])
                    end = start + np.array([np.sin(ang) * 1.45 * sp, -np.abs(np.cos(ang)) * 0.80 * sp, 0.0])
                    ln = Line(start, end, stroke_color=VISIBLE, stroke_width=2.4, stroke_opacity=0.65 * (1.0 - 0.4 * sp))
                    ln.layout_ok = True
                    g.add(ln)
            return g

        ir_p = ValueTracker(0.0)

        def build_right_wave():
            p = ir_p.get_value()
            g = VGroup()
            if p <= 0.01:
                return g
            y_start = right_tissue.top_y + 0.16
            y_end = right_tissue.deep_cell.get_center()[1]
            y_cur = y_start - p * (y_start - y_end)
            ys = np.linspace(y_start, y_cur, 70)
            xs = 3.25 + 0.22 * np.sin(5.0 * (y_start - ys))  # half spatial frequency = longer wavelength
            w = VMobject(stroke_color=IR, stroke_width=3.8, fill_opacity=0)
            w.set_points_as_corners([[x, y, 0.0] for x, y in zip(xs, ys)])
            w.layout_ok = True
            g.add(w)
            return g

        self.at("Ordinary visible light")
        self.add(always_redraw(build_left_wave))
        self.play(wave_p.animate.set_value(0.65), run_time=1.8, rate_func=linear)
        haze_lab = T("scatters → haze", size=24, color=VISIBLE).move_to([-3.25, left_tissue.bot_y - 0.36, 0.0])
        self.at("creating haze")
        self.play(wave_p.animate.set_value(1.0), FadeIn(haze_lab), run_time=1.0, rate_func=linear)

        self.at("Infrared")
        self.add(always_redraw(build_right_wave))
        self.play(ir_p.animate.set_value(1.0), run_time=2.2, rate_func=linear)
        deep_lab = T("reaches deeper", size=24, color=IR).move_to([3.25, right_tissue.bot_y - 0.36, 0.0])
        self.at("reach deeper")
        self.play(FadeIn(deep_lab), run_time=0.45)

        # Energy per photon bars centered cleanly inside the gap (-1.20 to +1.20)
        bar_base_y = -1.95
        vis_bar = Rectangle(width=0.46, height=1.50, fill_color=VISIBLE, fill_opacity=0.88,
                            stroke_color=TEXT, stroke_width=1.6).move_to([-0.30, bar_base_y + 0.75, 0.0])
        ir_bar = Rectangle(width=0.46, height=0.75, fill_color=IR, fill_opacity=0.88,
                           stroke_color=TEXT, stroke_width=1.6).move_to([0.30, bar_base_y + 0.375, 0.0])
        e_base = Line([-0.68, bar_base_y, 0.0], [0.68, bar_base_y, 0.0], color=TEXT, stroke_width=2.5)
        e_lab = T("energy\nper photon", size=22, color=TEXT, line_spacing=0.85).move_to([0.0, 0.08, 0.0])

        self.at("carry less energy")
        self.play(FadeIn(e_base), GrowFromEdge(vis_bar, DOWN), GrowFromEdge(ir_bar, DOWN), FadeIn(e_lab),
                  run_time=0.9)
        self.finish()


# ------------------------------------------------------------------ S04: High school Paired Photons
class S04HsPaired(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        tissue = make_tissue_block(center=(-1.1, -0.55, 0.0), w=6.8, h=4.5, show_cells=True, deep_highlight=True, seed=21)
        fx = -1.1
        y_focus = tissue.cy - 0.55
        y_lens_bot = tissue.top_y + 0.55
        obj = make_objective_lens([fx, y_lens_bot + 0.28, 0.0], width=2.1, height=0.46)
        cone = hyperbolic_cone_polygon(fx, y_focus, y_lens_bot, tissue.bot_y + 0.12, w0=0.14, z_r=0.52,
                                       color=IR, opacity=0.22)
        self.add(badge, tag, tissue, obj, cone)

        # Streaming CRIMSON photon dots following physical hyperbolic cone width w(z)
        rng = np.random.default_rng(51)
        n_photons = 34
        p_u = rng.uniform(-0.92, 0.92, n_photons)
        p_phase = rng.uniform(0.0, 1.0, n_photons)
        clk = ValueTracker(0.0)
        y_hi, y_lo = y_lens_bot - 0.05, tissue.bot_y + 0.18

        def build_photons():
            t = clk.get_value()
            g = VGroup()
            for u, ph in zip(p_u, p_phase):
                s = (ph + t * 0.42) % 1.0
                z = y_hi - s * (y_hi - y_lo)
                hw = beam_half_width(z, y_focus, w0=0.14, z_r=0.52)
                x = fx + u * hw * 0.88
                d = Dot([x, z, 0.0], radius=0.055, color=IR)
                d.layout_ok = True
                g.add(d)
            return g

        photon_stream = always_redraw(build_photons)
        photon_lab = T("photon", size=26, color=IR).move_to([fx + 1.85, tissue.top_y - 0.45, 0.0])
        self.add(photon_stream)

        # Clean energy-bar inset at right showing a single GREEN dye dot + energy meter
        inset = RoundedRectangle(corner_radius=0.16, width=4.35, height=4.4, fill_color=CELL_DARK,
                                 fill_opacity=0.92, stroke_color=TISSUE_EDGE, stroke_width=2.6).move_to([4.52, -0.45, 0.0])
        dye_dot = Circle(radius=0.26, fill_color=FLUOR, fill_opacity=0.45, stroke_color=FLUOR,
                         stroke_width=3.0).move_to([3.35, -0.75, 0.0])
        dye_lbl = T("dye dot", size=24, color=FLUOR).move_to([3.35, -1.85, 0.0])

        meter_h = 2.6
        meter_x = 5.95
        meter_bot = -1.75
        meter_bg = Rectangle(width=0.56, height=meter_h, fill_color=BG, fill_opacity=0.8,
                             stroke_color=TEXT, stroke_width=2.2).move_to([meter_x, meter_bot + meter_h / 2, 0.0])
        half_tick = DashedLine([meter_x - 0.36, meter_bot + meter_h / 2, 0.0],
                               [meter_x + 0.36, meter_bot + meter_h / 2, 0.0], color=GOLD, stroke_width=2.2)
        half_lbl = T("half\nenergy", size=22, color=GOLD, line_spacing=0.82).next_to(half_tick, LEFT, buff=0.16)
        need_lbl = T("needed", size=22, color=FLUOR).next_to(meter_bg, UP, buff=0.12)
        energy = ValueTracker(0.0)

        def build_fill():
            val = np.clip(energy.get_value(), 0.0, 1.0)
            if val < 0.01:
                return VGroup()
            h = val * meter_h
            col = FLUOR if val >= 0.95 else IR
            r = Rectangle(width=0.50, height=h, fill_color=col, fill_opacity=0.92, stroke_width=0)
            r.move_to([meter_x, meter_bot + h / 2, 0.0])
            r.layout_ok = True
            return r

        meter_fill = always_redraw(build_fill)
        self.add(inset, dye_dot, dye_lbl, meter_bg, meter_fill, half_tick, need_lbl)

        self.at("each infrared photon")
        self.play(FadeIn(photon_lab), clk.animate.set_value(1.2), run_time=2.4, rate_func=linear)

        # Lone hit: nudges meter halfway, then immediately drops back to 0 (no glow)
        lone_p = Dot([inset.get_left()[0] + 0.25, -0.75, 0.0], radius=0.09, color=IR)
        self.at("carries about half")
        self.play(FadeIn(half_lbl), lone_p.animate.move_to(dye_dot.get_center()), clk.animate.set_value(1.7),
                  run_time=0.8, rate_func=linear)
        self.remove(lone_p)
        self.play(energy.animate.set_value(0.5), clk.animate.set_value(2.0), run_time=0.35, rate_func=linear)
        self.play(energy.animate.set_value(0.0), clk.animate.set_value(2.5), run_time=0.6, rate_func=linear)

        # Wait while continuing photon stream smoothly
        self.at("A dye molecule glows")
        self.play(clk.animate.set_value(3.5), run_time=1.8, rate_func=linear)

        # Simultaneous TWO-photon hit on the exact same dye dot
        p_a = Dot(dye_dot.get_center() + LEFT * 0.85 + UP * 0.55, radius=0.09, color=IR)
        p_b = Dot(dye_dot.get_center() + LEFT * 0.85 + DOWN * 0.55, radius=0.09, color=IR)
        self.at("absorbs two photons")
        self.play(p_a.animate.move_to(dye_dot.get_center()), p_b.animate.move_to(dye_dot.get_center()),
                  clk.animate.set_value(4.0), run_time=0.7, rate_func=linear)
        self.remove(p_a, p_b)
        burst = Circle(radius=0.54, fill_color=FLUOR, fill_opacity=0.45, stroke_color=FLUOR,
                       stroke_width=3.5).move_to(dye_dot.get_center())
        burst.layout_ok = True
        glow_lab = T("fluorescence!", size=26, color=FLUOR, weight=BOLD).move_to([3.95, 0.85, 0.0])
        self.play(energy.animate.set_value(1.0), FadeIn(burst, scale=0.4), FadeIn(glow_lab),
                  dye_dot.animate.set_fill(opacity=1.0), clk.animate.set_value(4.5), run_time=0.6)
        self.play(clk.animate.set_value(5.4), run_time=1.5, rate_func=linear)

        # Show focus glow vs dark tissue above and below
        focus_glow = Circle(radius=0.30, fill_color=FLUOR, fill_opacity=0.55, stroke_width=0).move_to([fx, y_focus, 0.0])
        focus_core = Dot([fx, y_focus, 0.0], radius=0.09, color=FLUOR)
        crowd_lab = T("crowded only\nat focus", size=24, color=FLUOR, line_spacing=0.85).move_to([fx + 1.85, y_focus, 0.0])
        self.at("Photons crowd")
        self.play(FadeIn(focus_glow), FadeIn(focus_core), FadeIn(crowd_lab), clk.animate.set_value(6.3),
                  run_time=1.2, rate_func=linear)
        self.at("above and below stays dark")
        dark_lab = T("stays dark", size=24, color=TEXT).move_to([fx + 1.85, tissue.bot_y + 0.45, 0.0])
        self.play(FadeIn(dark_lab), clk.animate.set_value(7.4), run_time=1.8, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ S05: High school Uses
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Deep GREEN scanned cell plane shrinks to center-left
        plane = RoundedRectangle(corner_radius=0.18, width=3.4, height=2.6, fill_color=TISSUE_FILL,
                                 fill_opacity=0.9, stroke_color=FLUOR, stroke_width=3.0).move_to([-4.2, -0.35, 0.0])
        plane_dots = VGroup(*[
            Ellipse(width=0.52, height=0.28, fill_color=FLUOR, fill_opacity=0.72, stroke_width=0)
            .move_to([-4.2 + dx, -0.35 + dy, 0.0])
            for dx, dy in [(-0.8, 0.55), (0.6, 0.45), (-0.15, -0.05), (-0.75, -0.65), (0.75, -0.58)]
        ])
        plane_lab = T("deep cells", size=26, color=FLUOR).next_to(plane, DOWN, buff=0.18)
        self.play(FadeIn(plane), FadeIn(plane_dots), FadeIn(plane_lab), run_time=0.6)

        # Three small labeled objects popping in one per spoken clause (cells/tissue patches only)
        # 1. Neuroscientist
        c1 = np.array([-0.55, 0.85, 0.0])
        p1 = RoundedRectangle(corner_radius=0.14, width=1.9, height=1.45, fill_color=TISSUE_FILL,
                              fill_opacity=0.88, stroke_color=TISSUE_EDGE, stroke_width=2.4).move_to(c1)
        soma = Dot(c1 + LEFT * 0.25 + DOWN * 0.1, radius=0.16, color=FLUOR)
        br = VGroup(
            Line(soma.get_center(), c1 + RIGHT * 0.55 + UP * 0.35, color=FLUOR, stroke_width=3.2),
            Line(soma.get_center(), c1 + RIGHT * 0.45 + DOWN * 0.25, color=FLUOR, stroke_width=2.8),
            Line(soma.get_center(), c1 + LEFT * 0.72 + UP * 0.42, color=FLUOR, stroke_width=2.8),
        )
        n1 = T("neuroscientist", size=26, color=TEXT).next_to(p1, RIGHT, buff=0.35)
        l1 = Line(plane.get_right(), p1.get_left(), color=TISSUE_EDGE, stroke_width=2.2)

        self.at("neuroscientists")
        self.play(Create(l1), FadeIn(p1), FadeIn(br), FadeIn(soma), FadeIn(n1), run_time=0.75)
        self.play(soma.animate.scale(1.35), rate_func=there_and_back, run_time=0.55)

        # 2. Immunologist
        c2 = np.array([-0.55, -0.75, 0.0])
        p2 = RoundedRectangle(corner_radius=0.14, width=1.9, height=1.45, fill_color=TISSUE_FILL,
                              fill_opacity=0.88, stroke_color=TISSUE_EDGE, stroke_width=2.4).move_to(c2)
        vessel = Line(c2 + LEFT * 0.85, c2 + RIGHT * 0.85, color=IR, stroke_width=10.0, stroke_opacity=0.55)
        imm_cells = VGroup(*[Dot(c2 + LEFT * 0.55 + RIGHT * i * 0.45 + UP * (0.2 if i % 2 == 0 else -0.2),
                                 radius=0.11, color=FLUOR) for i in range(3)])
        n2 = T("immunologist", size=26, color=TEXT).next_to(p2, RIGHT, buff=0.35)
        l2 = Line(plane.get_right(), p2.get_left(), color=TISSUE_EDGE, stroke_width=2.2)

        self.at("immunologists")
        self.play(Create(l2), FadeIn(p2), FadeIn(vessel), FadeIn(imm_cells), FadeIn(n2), run_time=0.75)
        self.play(imm_cells.animate.shift(RIGHT * 0.28), run_time=0.85, rate_func=linear)

        # 3. Cancer biologist
        c3 = np.array([-0.55, -2.35, 0.0])
        p3 = RoundedRectangle(corner_radius=0.14, width=1.9, height=1.45, fill_color=TISSUE_FILL,
                              fill_opacity=0.88, stroke_color=TISSUE_EDGE, stroke_width=2.4).move_to(c3)
        tumor = VGroup(*[
            Dot(c3 + np.array([dx, dy, 0.0]), radius=0.16, color=FLUOR)
            for dx, dy in [(-0.22, 0.08), (0.18, 0.14), (0.02, -0.18), (0.34, -0.12)]
        ])
        n3 = T("cancer biologist", size=26, color=TEXT).next_to(p3, RIGHT, buff=0.35)
        l3 = Line(plane.get_right(), p3.get_left(), color=TISSUE_EDGE, stroke_width=2.2)

        self.at("cancer biologists")
        self.play(Create(l3), FadeIn(p3), FadeIn(tumor), FadeIn(n3), run_time=0.75)
        self.play(tumor.animate.scale(1.22), run_time=0.9, rate_func=smooth)
        self.finish()


# ------------------------------------------------------------------ S06: College Readout
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # starts on High school so Hex hops up
        tag = scope_tag("schematic")
        tissue = make_tissue_block(center=(-4.0, -0.65, 0.0), w=4.3, h=3.8, show_cells=False, seed=61)
        # Two deep cells side by side: Cell A (GOLD, more dye dots, brighter) and Cell B (PURPLE, fewer dye dots)
        cell_a = Ellipse(width=1.45, height=0.85, fill_color=FLUOR, fill_opacity=0.55,
                         stroke_color=CELL_A, stroke_width=3.6).move_to([-4.95, -1.35, 0.0])
        cell_b = Ellipse(width=1.45, height=0.85, fill_color=FLUOR, fill_opacity=0.22,
                         stroke_color=CELL_B, stroke_width=3.6).move_to([-3.05, -1.35, 0.0])
        rng = np.random.default_rng(62)
        dots_a = VGroup(*[Dot(cell_a.get_center() + [rng.uniform(-0.45, 0.45), rng.uniform(-0.22, 0.22), 0],
                              radius=0.06, color=FLUOR) for _ in range(10)])
        dots_b = VGroup(*[Dot(cell_b.get_center() + [rng.uniform(-0.42, 0.42), rng.uniform(-0.20, 0.20), 0],
                              radius=0.06, color=FLUOR) for _ in range(4)])
        lab_a = T("Cell A", size=24, color=CELL_A, weight=BOLD).next_to(cell_a, UP, buff=0.14)
        lab_b = T("Cell B", size=24, color=CELL_B, weight=BOLD).next_to(cell_b, UP, buff=0.14)

        self.add(badge, tag, tissue, cell_a, cell_b, dots_a, dots_b, lab_a, lab_b)

        # Live schematic brightness plot at right
        P = Plot(box=(-0.45, 5.75, -1.75, 1.55), xr=(0, 10), yr=(0, 58),
                 xticks=[0, 5, 10], yticks=[(0, "0")],
                 xlabel="time", ylabel="brightness (schematic)")
        self.add(P)

        bg_shift = ValueTracker(10.0)     # background floor subtracted down to 0
        pwr_scale = ValueTracker(1.0)    # laser power / dye amount proportional scale
        t_tr = ValueTracker(0.0)

        def base_curve(x):
            return 16.0 + 20.0 * np.exp(-((x - 5.6) / 1.35) ** 2)

        def y_val(x):
            return bg_shift.get_value() + pwr_scale.get_value() * base_curve(x)

        live = always_redraw(lambda: P.curve(y_val, x0=0.0, x1=max(0.08, t_tr.get_value()), color=FLUOR, width=5.5))
        f0_line = always_redraw(lambda: DashedLine(
            P.pt(0, bg_shift.get_value() + pwr_scale.get_value() * 16.0),
            P.pt(10, bg_shift.get_value() + pwr_scale.get_value() * 16.0),
            color=CELL_A, stroke_width=2.8, dash_length=0.15
        ))
        bg_bar = always_redraw(lambda: Rectangle(
            width=6.2, height=max(0.01, (bg_shift.get_value() / 58.0) * 3.3),
            fill_color=BG_LIGHT, fill_opacity=0.35, stroke_width=0
        ).move_to([(P.x0 + P.x1) / 2, P.y0 + ((bg_shift.get_value() / 58.0) * 3.3) / 2, 0.0]))
        bg_bar_lab = T("background light", size=22, color=BG_LIGHT).move_to([2.65, P.y0 + 0.30, 0.0])
        self.add(bg_bar, live, bg_bar_lab)

        self.at("A sensing dye")
        hop_badge(self, badge, 2, run_time=0.6)
        self.play(t_tr.animate.set_value(7.8), cell_a.animate.set_fill(opacity=0.92), run_time=2.5, rate_func=linear)

        self.at("extra dye")
        self.play(cell_a.animate.set_stroke(width=5.0), t_tr.animate.set_value(9.6), run_time=1.8, rate_func=linear)

        # Remove background light: gray floor collapses to 0 and curve + F0 shift down together
        self.at("removing background light")
        self.add(f0_line)
        self.play(bg_shift.animate.set_value(0.0), FadeOut(bg_bar_lab), run_time=1.2, rate_func=smooth)

        # Marker F riding the curve and formula building piece by piece
        f_dot = P.dot(lambda: t_tr.get_value(), lambda: y_val(t_tr.get_value()), color=FLUOR, ring=TEXT, radius=0.11)
        f_tag = always_redraw(lambda: T("F", size=26, color=FLUOR, weight=BOLD).next_to(
            P.pt(t_tr.get_value(), y_val(t_tr.get_value())), UP, buff=0.22))
        f0_tag = always_redraw(lambda: T("F0", size=26, color=CELL_A, weight=BOLD).next_to(
            P.pt(0.75, bg_shift.get_value() + pwr_scale.get_value() * 16.0), UP, buff=0.14))

        form_a = M("(F − F0)", size=26, color=TEXT).move_to([0.05, 2.75, 0.0])
        form_b = M("/ F0", size=26, color=CELL_A).next_to(form_a, RIGHT, buff=0.10)
        form_c = M("= ΔF/F0", size=26, color=FLUOR).next_to(form_b, RIGHT, buff=0.10)

        self.at("brightness now")
        self.add(f_dot, f_tag)
        self.play(t_tr.animate.set_value(5.6), run_time=1.1, rate_func=smooth)
        self.at("F minus baseline")
        self.play(FadeIn(f0_tag), FadeIn(form_a), run_time=0.8)
        self.at("divided by")
        self.play(FadeIn(form_b), t_tr.animate.set_value(6.2), run_time=0.75)
        self.at("delta F")
        self.play(FadeIn(form_c), t_tr.animate.set_value(5.6), run_time=0.75)

        # Laser-power slider moves up: scales F and F0 proportionally while ΔF/F0 stays steady
        slider_track = Line([-4.95, -3.05, 0.0], [-2.75, -3.05, 0.0], color=GREY, stroke_width=4.0)
        slider_knob = always_redraw(lambda: Dot(
            [-4.95 + (pwr_scale.get_value() - 1.0) / 0.45 * 2.2, -3.05, 0.0],
            radius=0.12, color=IR, stroke_color=TEXT, stroke_width=2.0
        ))
        slider_lab = T("laser power", size=22, color=IR).next_to(slider_track, UP, buff=0.16)
        ratio_readout = Readout(
            [("ΔF/F0", lambda: round(
                (y_val(5.6) - (bg_shift.get_value() + pwr_scale.get_value() * 16.0))
                / max(0.1, pwr_scale.get_value() * 16.0), 6), "{:.2f}", FLUOR)],
            at=[5.15, 2.75, 0.0], size=24, pad=0.16, widest=[1.25]
        )
        self.at("cancels differences")
        self.play(FadeIn(slider_track), FadeIn(slider_knob), FadeIn(slider_lab), FadeIn(ratio_readout), run_time=0.5)
        self.play(pwr_scale.animate.set_value(1.42), run_time=2.0, rate_func=smooth)
        self.finish()


# ------------------------------------------------------------------ Helper for S07/S08/S09 shared plot
def build_ab_world(show_curves=True, t_val=10.0, y_mode=0.0):
    """Shared Cell A (20->30, ΔF/F0=0.5) vs Cell B (8->16, ΔF/F0=1.0) plot + tissue inset."""
    tissue = make_tissue_block(center=(-4.4, -0.35, 0.0), w=3.6, h=3.4, show_cells=False, seed=71)
    cell_a = Ellipse(width=1.25, height=0.72, fill_color=FLUOR, fill_opacity=0.65,
                     stroke_color=CELL_A, stroke_width=3.6).move_to([-4.4, 0.45, 0.0])
    cell_b = Ellipse(width=1.25, height=0.72, fill_color=FLUOR, fill_opacity=0.25,
                     stroke_color=CELL_B, stroke_width=3.6).move_to([-4.4, -1.05, 0.0])
    lab_a = T("Cell A", size=24, color=CELL_A, weight=BOLD).next_to(cell_a, UP, buff=0.10)
    lab_b = T("Cell B", size=24, color=CELL_B, weight=BOLD).next_to(cell_b, DOWN, buff=0.10)
    formula = M("(F − F0) / F0", size=30, color=TEXT).move_to([1.95, 2.75, 0.0])

    P = Plot(box=(-1.15, 5.15, -1.75, 1.85), xr=(0, 10), yr=(0, 34),
             xticks=[0, 5, 10], yticks=[(0, "0"), (8, "8"), (16, "16"), (20, "20"), (30, "30")],
             xlabel="time", ylabel="brightness, background removed")

    def step_a(x):
        return 20.0 + 10.0 / (1.0 + np.exp(-2.8 * (x - 4.5)))

    def step_b(x):
        return 8.0 + 8.0 / (1.0 + np.exp(-2.8 * (x - 4.5)))

    grp = VGroup(tissue, cell_a, cell_b, lab_a, lab_b, formula, P)
    grp.cell_a, grp.cell_b, grp.P, grp.formula = cell_a, cell_b, P, formula
    grp.step_a, grp.step_b = step_a, step_b
    if show_curves:
        ca = P.curve(step_a, x0=0, x1=t_val, color=CELL_A, width=5.5)
        cb = P.curve(step_b, x0=0, x1=t_val, color=CELL_B, width=5.5)
        la = T("A: 20 → 30", size=24, color=CELL_A, weight=BOLD).move_to([P.x1 - 1.0, P.pt(10, 30)[1] + 0.28, 0.0])
        lb = T("B: 8 → 16", size=24, color=CELL_B, weight=BOLD).move_to([P.x1 - 1.0, P.pt(10, 16)[1] + 0.28, 0.0])
        grp.add(ca, cb, la, lb)
        grp.ca, grp.cb, grp.la, grp.lb = ca, cb, la, lb
    return grp


# ------------------------------------------------------------------ S07: College Predict
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        w = build_ab_world(show_curves=False)
        P = w.P
        t_a = ValueTracker(0.0)
        t_b = ValueTracker(0.0)

        live_a = P.live_curve(w.step_a, t_a, color=CELL_A, width=5.5)
        live_b = P.live_curve(w.step_b, t_b, color=CELL_B, width=5.5)
        la = T("A: 20 → 30", size=24, color=CELL_A, weight=BOLD).move_to([P.x1 - 1.0, P.pt(10, 30)[1] + 0.28, 0.0])
        lb = T("B: 8 → 16", size=24, color=CELL_B, weight=BOLD).move_to([P.x1 - 1.0, P.pt(10, 16)[1] + 0.28, 0.0])

        self.add(badge, tag, w, live_a, live_b)
        self.at("Cell A rises")
        self.play(t_a.animate.set_value(10.0), w.cell_a.animate.set_fill(opacity=0.98), FadeIn(la), run_time=2.2,
                  rate_func=linear)
        self.at("while dimmer cell B")
        self.play(t_b.animate.set_value(10.0), w.cell_b.animate.set_fill(opacity=0.58), FadeIn(lb), run_time=2.2,
                  rate_func=linear)
        self.at("Which cell")
        q = question_card("Which cell had the larger relative glow change?", color=GOLD, size=29, max_w=10.5)
        self.play(FadeIn(q.question), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S08: Silent Predict Pause
class S08Pause(PredictPause):
    QUESTION = "Which cell had the larger relative glow change?"
    SECONDS = 4.5
    CARD = {"color": GOLD, "size": 29, "max_w": 10.5}
    RING_AT = (5.85, -2.35, 0)

    def backdrop(self):
        return VGroup(level_badge(2), scope_tag("schematic"), build_ab_world(show_curves=True, t_val=10.0))


# ------------------------------------------------------------------ S09: College Answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        w = build_ab_world(show_curves=True, t_val=10.0)
        P = w.P
        self.add(badge, tag, w)

        self.at("Cell B")
        self.play(w.cb.animate.set_stroke(width=10.0), rate_func=there_and_back, run_time=0.75)

        # Arithmetic placed in clear open regions (A above flat baseline on left; B below flat plateau on right)
        arith_a1 = M("30 − 20 = 10", size=24, color=CELL_A).move_to([-0.98, 1.48, 0.0], aligned_edge=LEFT)
        arith_a2 = M("10 / 20 = 0.5", size=24, color=CELL_A).next_to(arith_a1, DOWN, buff=0.12, aligned_edge=LEFT)
        arith_b1 = M("16 − 8 = 8", size=24, color=CELL_B).move_to([3.05, -0.40, 0.0], aligned_edge=LEFT)
        arith_b2 = M("8 / 8 = 1", size=24, color=CELL_B).next_to(arith_b1, DOWN, buff=0.10, aligned_edge=LEFT)
        twice_tag = chip("2× larger", color=CELL_B, size=22, pad=0.10).next_to(arith_b2, DOWN, buff=0.10,
                                                                                aligned_edge=LEFT)
        gain_a = DoubleArrow(P.pt(4.5, 20), P.pt(4.5, 30), color=CELL_A, buff=0, stroke_width=3.5,
                             max_tip_length_to_length_ratio=0.18)
        gain_b = DoubleArrow(P.pt(4.5, 8), P.pt(4.5, 16), color=CELL_B, buff=0, stroke_width=3.5,
                             max_tip_length_to_length_ratio=0.18)

        self.at("Cell A gains")
        self.play(GrowFromCenter(gain_a), FadeIn(arith_a1), run_time=0.6)
        self.at("giving 0")
        self.play(FadeIn(arith_a2), w.ca.animate.set_stroke(width=8.0), run_time=0.6)

        self.at("Cell B gains")
        self.play(GrowFromCenter(gain_b), FadeIn(arith_b1), w.ca.animate.set_stroke(width=5.5), run_time=0.6)
        self.at("giving 1")
        self.play(FadeIn(arith_b2), w.cb.animate.set_stroke(width=8.0), run_time=0.6)
        self.at("twice as large")
        self.play(FadeIn(twice_tag), run_time=0.5)

        # Cleanly swap y-axis to ΔF/F0 (no text morphing or label smearing) so Cell B peaks at 1.0 (2× Cell A at 0.5)
        self.at("Dividing by baseline")
        P2 = Plot(box=(-1.15, 5.15, -1.75, 1.85), xr=(0, 10), yr=(0, 1.2),
                  xticks=[0, 5, 10], yticks=[(0, "0"), (0.5, "0.5"), (1.0, "1.0")],
                  xlabel="time", ylabel="ΔF/F0")
        P_new_a = P2.curve(lambda x: 0.5 / (1.0 + np.exp(-2.8 * (x - 4.5))), color=CELL_A, width=5.5)
        P_new_b = P2.curve(lambda x: 1.0 / (1.0 + np.exp(-2.8 * (x - 4.5))), color=CELL_B, width=5.5)
        la2 = T("A = 0.5", size=24, color=CELL_A, weight=BOLD).move_to([P2.x1 - 0.85, P2.pt(10, 0.5)[1] + 0.28, 0.0])
        lb2 = T("B = 1.0", size=24, color=CELL_B, weight=BOLD).move_to([P2.x1 - 0.85, P2.pt(10, 1.0)[1] + 0.28, 0.0])

        self.play(
            FadeOut(gain_a), FadeOut(gain_b),
            FadeOut(arith_a1), FadeOut(arith_a2), FadeOut(arith_b1), FadeOut(arith_b2), FadeOut(twice_tag),
            FadeOut(w.la), FadeOut(w.lb),
            FadeOut(P.ticks), FadeOut(P.tick_labels), FadeOut(P.ylabel),
            run_time=0.40,
        )
        self.play(
            FadeIn(P2.ticks), FadeIn(P2.tick_labels), FadeIn(P2.ylabel),
            ReplacementTransform(w.ca, P_new_a),
            ReplacementTransform(w.cb, P_new_b),
            run_time=0.95, rate_func=smooth
        )
        self.play(FadeIn(la2), FadeIn(lb2), run_time=0.35)
        self.at("on one scale")
        self.play(P_new_b.animate.set_stroke(width=8.5), rate_func=there_and_back, run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ S10: Graduate Controls
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # starts on College so Hex hops up
        tag = scope_tag("schematic")
        self.add(badge, tag)

        tp = TwoPanel("unlabeled control", "sharp-pattern control", colors=(BG_LIGHT, FLUOR),
                      top=1.55, bottom=-2.35, gap=0.5, width=11.6, size=28)
        lc, lw, lh = tp.area("left")
        lt = make_tissue_block(center=lc + UP * 0.15, w=lw - 0.5, h=lh - 1.1, show_cells=True, seed=101)
        l_cone = hyperbolic_cone_polygon(lc[0], lc[1] - 0.1, lt.top_y + 0.35, lt.bot_y + 0.1, w0=0.09, z_r=0.45,
                                         color=IR, opacity=0.28)
        l_exp = T("expected: dark", size=24, color=TEXT).move_to([lc[0], tp.left_frame.get_bottom()[1] + 0.36, 0.0])

        self.at("What could fool")
        hop_badge(self, badge, 3, run_time=0.6)
        self.play(FadeIn(tp), FadeIn(lt), FadeIn(l_cone), FadeIn(l_exp), run_time=0.65)
        haze_lvl = ValueTracker(0.0)
        l_haze = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.16, width=lt.w, height=lt.h, fill_color=BG_LIGHT,
            fill_opacity=haze_lvl.get_value() * 0.65, stroke_width=0
        ).move_to(lt.rect.get_center()))

        self.at("Unlabeled tissue")
        self.add(l_haze)
        self.play(l_cone.animate.set_opacity(0.40), rate_func=there_and_back, run_time=0.9)

        l_fail = T("failure: background", size=24, color=IR, weight=BOLD).move_to(l_exp.get_center())
        self.at("Any glow there")
        self.play(haze_lvl.animate.set_value(0.95), swap(l_exp, l_fail, run_time=0.6), run_time=1.35)

        # Right panel: sharp banded GREEN pattern that blurs via Gaussian convolution of band intensities
        rc, rw, rh = tp.area("right")
        sigma = ValueTracker(0.0)
        n_strips = 48
        strip_w = (rw - 1.2) / n_strips
        xs_rel = np.linspace(-(rw - 1.2) / 2, (rw - 1.2) / 2, n_strips)
        band_centers = [-1.15, 0.0, 1.15]
        band_hw = 0.28

        def build_bands():
            s = sigma.get_value()
            g = VGroup()
            for xr in xs_rel:
                if s < 0.02:
                    val = 1.0 if any(abs(xr - bc) <= band_hw for bc in band_centers) else 0.0
                else:
                    # analytic Gaussian-convolved square-wave intensity using erf
                    from math import erf, sqrt
                    val = sum(
                        0.5 * (erf((xr - (bc - band_hw)) / (s * sqrt(2))) - erf((xr - (bc + band_hw)) / (s * sqrt(2))))
                        for bc in band_centers
                    )
                if val > 0.02:
                    st = Rectangle(width=strip_w * 1.06, height=1.85, fill_color=FLUOR,
                                   fill_opacity=np.clip(val * 0.92, 0.0, 0.95), stroke_width=0)
                    st.move_to([rc[0] + xr, rc[1] + 0.15, 0.0])
                    st.layout_ok = True
                    g.add(st)
            return g

        bands_live = always_redraw(build_bands)
        r_exp = T("expected: sharp", size=24, color=TEXT).move_to([rc[0], tp.right_frame.get_bottom()[1] + 0.36, 0.0])
        self.at("sharp borders")
        self.add(bands_live)
        self.play(FadeIn(r_exp), run_time=0.6)

        r_fail = T("failure: blurred focus", size=24, color=IR, weight=BOLD).move_to(r_exp.get_center())
        self.at("Blur warns")
        self.play(sigma.animate.set_value(0.32), swap(r_exp, r_fail, run_time=0.6), run_time=1.35)
        self.wait(0.35)

        cell_in = Circle(radius=1.45, fill_color=CELL_DARK, fill_opacity=0.92,
                         stroke_color=FLUOR, stroke_width=3.2).move_to([-2.9, -0.45, 0.0])
        cell_lbl = T("extra sensing dye", size=26, color=FLUOR).next_to(cell_in, UP, buff=0.18)
        rng = np.random.default_rng(105)
        dye_pts = [cell_in.get_center() + np.array([rng.uniform(-0.85, 0.85), rng.uniform(-0.85, 0.85), 0.0])
                   for _ in range(10)]
        dye_g = VGroup(*[Dot(p, radius=0.10, color=FLUOR) for p in dye_pts])
        sig_g = VGroup(*[Dot(p + np.array([0.42, 0.25, 0.0]) * (1 if i % 2 == 0 else -1),
                             radius=0.065, color=TEXT) for i, p in enumerate(dye_pts[:6])])

        P = Plot(box=(0.45, 5.75, -1.75, 1.35), xr=(0, 10), yr=(0, 1.2),
                 xticks=[0, 5, 10], yticks=[(0, "0"), (1, "1")],
                 xlabel="time", ylabel="response (schematic)")
        norm_c = DashedVMobject(P.curve(lambda x: 0.95 * np.exp(-((x - 3.2) / 0.85) ** 2), color=TEXT, width=3.2),
                                num_dashes=26)
        flat_c = P.curve(lambda x: 0.48 * np.exp(-((x - 4.6) / 2.2) ** 2), color=FLUOR, width=5.2)
        norm_lab = T("normal", size=22, color=TEXT).move_to([P.pt(3.2, 1.06)])
        flat_lab = T("altered", size=22, color=FLUOR).move_to([P.pt(6.2, 0.56)])

        self.at("Extra sensing dye")
        self.play(
            FadeOut(tp), FadeOut(lt), FadeOut(l_cone), FadeOut(l_haze), FadeOut(l_fail),
            FadeOut(bands_live), FadeOut(r_fail),
            FadeIn(cell_in), FadeIn(cell_lbl), FadeIn(dye_g), FadeIn(sig_g), FadeIn(P), FadeIn(norm_c),
            FadeIn(norm_lab), run_time=0.75
        )

        self.at("binds what it measures")
        anims = [sig_g[i].animate.move_to(dye_g[i].get_center() + RIGHT * 0.12) for i in range(len(sig_g))]
        self.play(*anims, run_time=1.0)
        self.at("alter responses")
        self.play(Create(flat_c), FadeIn(flat_lab), run_time=1.0)
        self.finish()


# ------------------------------------------------------------------ S11: Graduate Limits
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        tissue = make_tissue_block(center=(-3.85, -0.55, 0.0), w=4.4, h=3.8, show_cells=True, seed=111)
        self.add(badge, tag, tissue)

        # Scan box expands while clock icon stays fixed
        box_w = ValueTracker(1.25)
        scan_box = always_redraw(lambda: Rectangle(
            width=box_w.get_value(), height=box_w.get_value() * 0.78,
            stroke_color=IR, stroke_width=3.2, fill_color=IR, fill_opacity=0.10
        ).move_to(tissue.rect.get_center()))
        clock_c = Circle(radius=0.26, stroke_color=TEXT, stroke_width=2.6, fill_color=CELL_DARK,
                         fill_opacity=0.9).move_to([-2.15, 1.72, 0.0])
        clock_h = Line(clock_c.get_center(), clock_c.get_center() + UP * 0.17, color=GOLD, stroke_width=2.6)
        clock_m = Line(clock_c.get_center(), clock_c.get_center() + RIGHT * 0.14, color=GOLD, stroke_width=2.2)
        clock_lab = T("same time", size=22, color=TEXT).next_to(clock_c, LEFT, buff=0.14)
        self.add(scan_box, clock_c, clock_h, clock_m, clock_lab)

        # GREEN trace with small bump; noise grows with box area (fewer photons per cell)
        P = Plot(box=(-0.55, 5.75, -1.65, 1.45), xr=(0, 10), yr=(0, 1.2),
                 xticks=[0, 5, 10], yticks=[(0, "0")],
                 xlabel="time", ylabel="glow trace (schematic)")
        noise_amp = ValueTracker(0.015)
        rng = np.random.default_rng(112)
        xs = np.linspace(0.0, 10.0, 110)
        unit_noise = rng.normal(0.0, 1.0, len(xs))

        def build_noisy():
            amp = noise_amp.get_value()
            pts = []
            for x, z in zip(xs, unit_noise):
                sig = 0.45 + 0.28 * np.exp(-((x - 5.2) / 0.85) ** 2) + amp * z
                pts.append(P.pt(x, np.clip(sig, 0.02, 1.18)))
            m = VMobject(stroke_color=FLUOR, stroke_width=3.8, fill_opacity=0)
            m.set_points_as_corners(pts)
            m.layout_ok = True
            return m

        noisy_trace = always_redraw(build_noisy)
        self.add(P, noisy_trace)

        self.at("A flat trace")
        flat_tag = chip("flat ≠ quiet", color=GOLD, size=26, pad=0.14).move_to([2.6, 2.55, 0.0])
        self.play(FadeIn(flat_tag), run_time=0.6)

        self.at("wider fields")
        self.play(box_w.animate.set_value(3.8), noise_amp.animate.set_value(0.24), run_time=2.4, rate_func=linear)
        self.at("random flicker")
        self.play(noise_amp.animate.set_value(0.32), run_time=1.0, rate_func=linear)

        # Clear noisy trace; show slow scan frame ticks blurring fast timing + electrical probe
        self.at("Slow scans")
        self.play(FadeOut(noisy_trace), FadeOut(flat_tag), FadeOut(scan_box),
                  FadeOut(clock_c), FadeOut(clock_h), FadeOut(clock_m), FadeOut(clock_lab), run_time=0.45)

        fast_curve = P.curve(lambda x: 0.22 + 0.82 * np.exp(-((x - 3.6) / 0.28) ** 2), color=TEXT, width=2.8, opacity=0.7)
        smeared_curve = P.curve(lambda x: 0.22 + 0.46 * np.exp(-((x - 4.4) / 1.15) ** 2), color=FLUOR, width=5.2)
        frame_ticks = VGroup(*[
            Line(P.pt(tx, 0.0), P.pt(tx, 0.14), color=IR, stroke_width=3.0) for tx in np.linspace(0.5, 9.5, 7)
        ])
        slow_lab = T("slow frames smear peak", size=24, color=FLUOR).move_to([3.4, 2.45, 0.0])
        self.play(Create(fast_curve), FadeIn(frame_ticks), Create(smeared_curve), FadeIn(slow_lab), run_time=1.2)

        # Thin schematic glass pipette pressed against outside of one cell (not piercing) + direct spike ticks
        self.at("glow is indirect")
        target_cell = tissue.cells[5]
        pipette = Polygon(
            target_cell.get_right() + RIGHT * 0.04 + UP * 0.03,
            target_cell.get_right() + RIGHT * 0.04 + DOWN * 0.03,
            target_cell.get_right() + RIGHT * 1.45 + UP * 0.35,
            target_cell.get_right() + RIGHT * 1.45 + UP * 0.58,
            fill_color=TEXT, fill_opacity=0.22, stroke_color=TEXT, stroke_width=2.4
        )
        probe_lab = T("electrical probe", size=22, color=TEXT).next_to(tissue.rect, DOWN, buff=0.22)
        spike_ticks = VGroup(*[
            Line(P.pt(sx, 0.96), P.pt(sx, 1.16), color=GOLD, stroke_width=4.0)
            for sx in (3.42, 3.58, 3.74)
        ])
        spike_lab = T("direct spike ticks", size=22, color=GOLD).next_to(spike_ticks, RIGHT, buff=0.16)

        self.at("electrical recordings")
        self.play(FadeIn(pipette), FadeIn(probe_lab), FadeIn(spike_ticks), FadeIn(spike_lab), run_time=0.85)
        self.finish()


# ------------------------------------------------------------------ S12: Graduate Enabled
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        plane = RoundedRectangle(corner_radius=0.18, width=3.4, height=2.6, fill_color=TISSUE_FILL,
                                 fill_opacity=0.9, stroke_color=FLUOR, stroke_width=3.0).move_to([-4.2, -0.35, 0.0])
        plane_dots = VGroup(*[
            Ellipse(width=0.52, height=0.28, fill_color=FLUOR, fill_opacity=0.72, stroke_width=0)
            .move_to([-4.2 + dx, -0.35 + dy, 0.0])
            for dx, dy in [(-0.8, 0.55), (0.6, 0.45), (-0.15, -0.05), (-0.75, -0.65), (0.75, -0.58)]
        ])
        plane_lab = T("deep cells", size=26, color=FLUOR).next_to(plane, DOWN, buff=0.18)
        self.play(FadeIn(plane), FadeIn(plane_dots), FadeIn(plane_lab), run_time=0.6)

        # 1. Brain-cell layouts: tiny grid of sharp color-banded cell dots
        c1 = np.array([-0.55, 0.90, 0.0])
        p1 = RoundedRectangle(corner_radius=0.14, width=1.85, height=1.35, fill_color=BG,
                              fill_opacity=0.9, stroke_color=TISSUE_EDGE, stroke_width=2.4).move_to(c1)
        band_cols = [VISIBLE, IR, FLUOR, GOLD]
        grid1 = VGroup(*[
            Dot(c1 + np.array([(col - 1.5) * 0.36, (row - 1.0) * 0.34, 0.0]),
                radius=0.09, color=band_cols[col])
            for row in range(3) for col in range(4)
        ])
        n1 = T("brain-cell layouts", size=26, color=TEXT).next_to(p1, RIGHT, buff=0.35)
        l1 = Line(plane.get_right(), p1.get_left(), color=TISSUE_EDGE, stroke_width=2.2)

        self.at("mapping")
        self.play(Create(l1), FadeIn(p1), FadeIn(grid1), FadeIn(n1), run_time=0.75)

        # 2. Retinal cell types: tiny scatter of color-grouped cell dots
        c2 = np.array([-0.55, -0.70, 0.0])
        p2 = RoundedRectangle(corner_radius=0.14, width=1.85, height=1.35, fill_color=BG,
                              fill_opacity=0.9, stroke_color=TISSUE_EDGE, stroke_width=2.4).move_to(c2)
        rng = np.random.default_rng(121)
        clusters = [(-0.48, 0.25, FLUOR), (0.45, 0.22, CELL_A), (0.0, -0.28, CELL_B)]
        sc2 = VGroup(*[
            Dot(c2 + np.array([cx + rng.uniform(-0.18, 0.18), cy + rng.uniform(-0.15, 0.15), 0.0]),
                radius=0.075, color=col)
            for cx, cy, col in clusters for _ in range(4)
        ])
        n2 = T("retinal cell types", size=26, color=TEXT).next_to(p2, RIGHT, buff=0.35)
        l2 = Line(plane.get_right(), p2.get_left(), color=TISSUE_EDGE, stroke_width=2.2)

        self.at("classifying")
        self.play(Create(l2), FadeIn(p2), FadeIn(sc2), FadeIn(n2), run_time=0.75)

        # 3. Activity + wiring maps: glowing GREEN cell dots snapping onto crisp B&W branch lines
        c3 = np.array([-0.55, -2.30, 0.0])
        p3 = RoundedRectangle(corner_radius=0.14, width=1.85, height=1.35, fill_color=BG,
                              fill_opacity=0.9, stroke_color=TISSUE_EDGE, stroke_width=2.4).move_to(c3)
        wiring = VGroup(
            Line(c3 + LEFT * 0.65 + DOWN * 0.35, c3 + RIGHT * 0.55 + UP * 0.38, color=TEXT, stroke_width=2.2),
            Line(c3 + LEFT * 0.15 + DOWN * 0.02, c3 + RIGHT * 0.65 + DOWN * 0.30, color=TEXT, stroke_width=2.0),
            Line(c3 + LEFT * 0.55 + UP * 0.38, c3 + RIGHT * 0.05 + UP * 0.05, color=TEXT, stroke_width=2.0),
        )
        act_dots = VGroup(
            Dot(c3 + LEFT * 0.15 + DOWN * 0.02, radius=0.11, color=FLUOR),
            Dot(c3 + RIGHT * 0.42 + UP * 0.28, radius=0.10, color=FLUOR),
            Dot(c3 + LEFT * 0.42 + UP * 0.28, radius=0.10, color=FLUOR),
        )
        n3 = T("activity + wiring maps", size=26, color=TEXT).next_to(p3, RIGHT, buff=0.35)
        l3 = Line(plane.get_right(), p3.get_left(), color=TISSUE_EDGE, stroke_width=2.2)

        self.at("pairing")
        self.play(Create(l3), FadeIn(p3), FadeIn(wiring), FadeIn(act_dots, scale=0.4), FadeIn(n3), run_time=0.8)
        self.play(act_dots.animate.scale(1.25), rate_func=there_and_back, run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S13: Close
class S13Close(SpokenScene):
    def construct(self):
        # Corner badge grows into the full HopLadder at frame left (here=3)
        mini = level_badge(3)
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.95, y_bottom=-2.65, spacing=1.50, text_w=6.25,
                        hex_h=0.72, level_size=22, title_size=22)

        # Tissue block at right with single CRIMSON cone sweeping cleanly through deep cells
        tissue = make_tissue_block(center=(4.15, -0.35, 0.0), w=4.1, h=4.3, show_cells=True, seed=21)
        y_focus = tissue.cy - 0.55
        y_lens_bot = tissue.top_y + 0.55
        obj = make_objective_lens([4.15, y_lens_bot + 0.28, 0.0], width=1.8, height=0.42)
        fx = ValueTracker(2.6)
        cone = always_redraw(lambda: hyperbolic_cone_polygon(
            fx.get_value(), y_focus, y_lens_bot, tissue.bot_y + 0.12, w0=0.09, z_r=0.46, color=IR, opacity=0.28
        ))
        spot = always_redraw(lambda: VGroup(
            Circle(radius=0.28, fill_color=FLUOR, fill_opacity=0.38, stroke_width=0).move_to([fx.get_value(), y_focus, 0.0]),
            Dot([fx.get_value(), y_focus, 0.0], radius=0.09, color=FLUOR),
        ))
        tag = scope_tag("schematic")

        self.add(mini, tissue, obj, cone, spot, tag)

        # Fill rung titles on single-word cues from TASK.md
        self.at("2")
        self.play(ReplacementTransform(mini, lad), FadeIn(lad.fill(0, "Light only one deep pinpoint")),
                  fx.animate.set_value(2.6), run_time=0.75)

        self.at("microscopy")
        self.play(FadeIn(lad.fill(1, "Two infrared photons light one spot")),
                  fx.animate.set_value(3.6), run_time=0.75)

        self.at("cells")
        self.play(FadeIn(lad.fill(2, "Divide glow change by resting baseline")),
                  fx.animate.set_value(4.5), run_time=0.65)

        self.at("in")
        self.play(FadeIn(lad.fill(3, "Check background, blur, noise and timing")),
                  fx.animate.set_value(5.3), run_time=0.75)

        self.play(fx.animate.set_value(2.8), run_time=2.2, rate_func=smooth)
        self.finish()


# ------------------------------------------------------------------ S14: End Card
class S14End(EndCard):
    LINE = "Two-photon microscopy watches living cells\ndeep in tissue by making only one pinpoint glow."
