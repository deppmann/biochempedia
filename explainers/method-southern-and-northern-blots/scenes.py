# ==============================================================================
# Southern and Northern Blots, From Smear to Controls — Animation Plan
# ==============================================================================
#
# COLOUR MAP (one colour per concept, clearly distinct across the whole film):
#   BG         = "#0f1117"   dark background
#   TEXT       = "#E8EAF0"   primary labels, ladder rails/rungs, protein blob
#   GREY       = "#8B93A1"   non-matching DNA/RNA strands, unlit smear, gel frame
#   TEAL       = "#2CC5B8"   the target DNA/RNA sequence to find
#   ORANGE     = "#F58231"   glowing probe, sticker, hybridized lit band
#   SIZE_BLUE  = "#4F86F7"   size markers, length brackets, alignment arrows
#   PURPLE     = "#B07AE6"   loading control bands (steady housekeeping RNA)
#   GOLD       = "#D4A843"   level badge current rung/name, ladder, question, timer
#   GREEN      = "#83C167"   linear detector zone where brightness tracks amount
#   RED        = "#FC6255"   maxed-out ceiling, failed control, warning ring
#
# ONE WORLD CARRIED ACROSS SCENES:
#   A vertical schematic gel/membrane with two separate lanes ('Southern: DNA'
#   and 'northern: RNA') runs from the Grade 7 sorted smear, through cutting,
#   gel electrophoresis, unzipping and blotting to a membrane, probing and
#   washing, to readout against size markers, the Dish A vs Dish B predict
#   question, loading-control reprobing, positive control and detector limits,
#   and finally clears back to a single glowing band beside the full HopLadder.
#
# SCENE-BY-SCENE CHANGE (what moves, and what computes it):
#   s00_g7_hook      Zoom from cell dish into magnified extract; seeded RNA/DNA
#                    strands populate and crowd until one TEAL target stands out.
#   s01_title        Standard TitleCard.
#   s02_g7_analogy   Seeded horizontal strips physically sort by length into one
#                    column; an ORANGE sticker sweeps down and locks on the TEAL strip.
#   s03_hs_gel       Hex hops to High school; enzyme snips DNA strand at set sites;
#                    electricity drives computed mobility y(t) ~ t / L^0.55 down gel.
#   s04_hs_transfer  DNA double strands unzip into single strands; gel tilts flat;
#                    membrane descends; liquid arrows copy smear positions upward.
#   s05_hs_probe     ORANGE probes drift across membrane; zoom inset pairs A-T/U
#                    and G-C; rinse sweeps only unbound probes offscreen, leaving 1 band.
#   s06_hs_uses      Glowing membrane feeds three compact labeled icons popping in
#                    clause by clause (geneticist, crop scientist, cell biologist).
#   s07_col_readout  Hex hops to College; SIZE_BLUE markers appear with alignment
#                    line; ValueTracker drives strand stack and band glow together.
#   s08_col_predict  Dish A (higher, brightness 10) and Dish B (lower, brightness 30)
#                    light up against size markers; predict question appears.
#   s09_pause        Silent PredictPause holding Dish A/B, markers, and question.
#   s10_col_answer   Dish B highlights; marker arrow tracks shorter moves farther;
#                    30 / 10 = 3x more RNA builds on screen.
#   s11_grad_loading Hex hops to Graduate; reprobe strip lights PURPLE controls;
#                    ValueTracker ramps Dish B control 10 -> 30 as ratios turn 1 and 1.
#   s12_grad_limits  Beat 1: known target fails dark & blank dims untrusted.
#                    Beat 2: computed saturating plot y = tanh(x / 3.2) grows live.
#   s13_grad_enabled Membrane feeds three compact labeled icons (tumor-suppressor,
#                    oxygen sensing O2, western blot protein + Y-shaped antibody).
#   s14_close        Corner badge grows into full HopLadder filling rungs on cues;
#                    crowded GREY smear beside it clears to one crisp ORANGE-lit band.
#   s15_end          Standard EndCard.
# ==============================================================================

from bp_parts import *
from bp_ladder import HopLadder
import numpy as np

# Concept colours (explicit, clearly separated hues)
TEAL = "#2CC5B8"
ORANGE = "#F58231"
SIZE_BLUE = "#4F86F7"
PURPLE = "#B07AE6"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ shared helpers
def _build_mini_ladder(level_index, x=-5.92, y_bot=1.82, spacing=0.40, half=0.22):
    """Build the compact corner hop ladder (4 rungs, simplest at bottom)."""
    top = y_bot + 3 * spacing
    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, top + 0.34, 0],
             color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True
    ry = y_bot + level_index * spacing
    gold = Line([x - half * 0.85, ry, 0], [x + half * 0.85, ry, 0], color=GOLD, stroke_width=4.5)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True
    hx = hex_mascot(0.42)
    hx.move_to([x, ry + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True
    return rails, rungs, gold, hx


def level_badge(level_index):
    """Standard top-left level badge inside x -6.3..-3.6, y 1.7..3.5.
    Name in GOLD bold size 32 immediately to the right of the mini ladder.
    """
    x, y_bot, spacing, half = -5.92, 1.82, 0.40, 0.22
    rails, rungs, gold, hx = _build_mini_ladder(level_index, x=x, y_bot=y_bot, spacing=spacing, half=half)
    name = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    name.move_to([x + half + 0.18, y_bot + 1.5 * spacing, 0], aligned_edge=LEFT)
    # Keep strictly inside -3.6 right edge if "High school" is slightly wide
    if name.get_right()[0] > -3.55:
        name.scale((-3.55 - name.get_left()[0]) / name.width)
    g = VGroup(rails, rungs, gold, hx, name)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.name = name
    g.level_index = level_index
    g.rung_pos = lambda i: np.array([x, y_bot + i * spacing, 0.0])
    return g


def hop_badge(scene, badge, new_index):
    """Hex hops up one rung on the badge, gold moves up, name swaps cleanly with zero overlap."""
    target_ry = badge.rung_pos(new_index)
    target_hx = np.array([target_ry[0], target_ry[1] + badge.hex.height / 2 + 0.03, 0.0])
    new_name = T(LEVEL_NAMES[new_index], size=32, color=GOLD, weight=BOLD)
    new_name.move_to(badge.name.get_left(), aligned_edge=LEFT)
    if new_name.get_right()[0] > -3.55:
        new_name.scale((-3.55 - new_name.get_left()[0]) / new_name.width)

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hx),
        badge.gold.animate.move_to(target_ry),
        FadeOut(badge.name, run_time=0.22),
        run_time=0.45,
        rate_func=smooth,
    )
    badge.remove(badge.name)
    scene.remove(badge.name)
    badge.add(new_name)
    scene.play(FadeIn(new_name), run_time=0.24)
    badge.name = new_name
    badge.level_index = new_index
    scene.play(badge.animate.scale(1.10), rate_func=there_and_back, run_time=0.20)


def make_cell_dish(center, radius=0.95):
    """Simple schematic petri dish containing ovals (cells)."""
    outer = Circle(radius=radius, color=GREY, stroke_width=3.5, fill_color=BG, fill_opacity=0.85).move_to(center)
    inner = Circle(radius=radius * 0.87, color=GREY, stroke_width=1.5, stroke_opacity=0.55).move_to(center)
    rng = np.random.default_rng(3)
    cells = VGroup()
    for _ in range(11):
        ang = rng.uniform(0, TAU)
        dist = rng.uniform(0, radius * 0.62)
        c = Ellipse(width=rng.uniform(0.24, 0.36), height=rng.uniform(0.16, 0.25),
                    color=TEXT, stroke_width=1.6, fill_color=TEAL, fill_opacity=0.18)
        c.rotate(rng.uniform(0, PI))
        c.move_to(np.array(center) + np.array([dist * np.cos(ang), dist * np.sin(ang), 0.0]))
        cells.add(c)
    return VGroup(outer, inner, cells)


def make_band_glow(center, width, height, intensity=1.0, core_color=ORANGE, teal_core=True):
    """A crisp blot band whose glow brightness scales with `intensity` (0..1+) without changing size."""
    op_outer = float(np.clip(0.28 * intensity, 0.0, 0.45))
    op_mid = float(np.clip(0.55 * intensity, 0.0, 0.78))
    op_core = float(np.clip(0.95 * intensity, 0.0, 1.0))
    outer = RoundedRectangle(corner_radius=height * 0.45, width=width * 1.12, height=height * 1.48,
                             stroke_width=0, fill_color=core_color, fill_opacity=op_outer).move_to(center)
    mid = RoundedRectangle(corner_radius=height * 0.35, width=width * 1.04, height=height * 1.16,
                           stroke_width=0, fill_color=core_color, fill_opacity=op_mid).move_to(center)
    core = RoundedRectangle(corner_radius=height * 0.25, width=width, height=height,
                            stroke_color=core_color, stroke_width=1.5 if intensity > 0.1 else 0,
                            fill_color=core_color, fill_opacity=op_core).move_to(center)
    g = VGroup(outer, mid, core)
    if teal_core and intensity > 0.08:
        tc = Line(np.array(center) + LEFT * (width * 0.38), np.array(center) + RIGHT * (width * 0.38),
                  color=TEAL, stroke_width=2.5, stroke_opacity=min(1.0, 0.75 * intensity))
        g.add(tc)
    return g


def make_smear_bars(lane_x, y_top, y_bot, width, seed=17, n=36, color=GREY, base_opacity=0.62):
    """Computed horizontal bar smear: longest at top, shortest at bottom."""
    rng = np.random.default_rng(seed)
    bars = VGroup()
    ys = np.linspace(y_top, y_bot, n)
    for i, y in enumerate(ys):
        frac = i / max(1, n - 1)
        jitter_y = rng.uniform(-0.025, 0.025)
        w = width * (0.86 - 0.50 * frac + rng.uniform(-0.04, 0.04))
        w = float(np.clip(w, width * 0.24, width * 0.90))
        op = float(np.clip(base_opacity * rng.uniform(0.65, 1.0), 0.22, 0.85))
        bar = RoundedRectangle(corner_radius=0.025, width=w, height=rng.uniform(0.055, 0.095),
                               stroke_width=0, fill_color=color, fill_opacity=op)
        bar.move_to([lane_x + rng.uniform(-0.02, 0.02), y + jitter_y, 0.0])
        bar.layout_ok = True
        bars.add(bar)
    return bars


def make_gel_shell(cx=0.85, y_top=2.25, y_bot=-2.55, w=5.8, label_size=24, compact_labels=False):
    """Two-lane schematic gel/membrane frame ('Southern: DNA' left, 'northern: RNA' right)."""
    h = y_top - y_bot
    cy = (y_top + y_bot) / 2
    slab = RoundedRectangle(corner_radius=0.14, width=w, height=h,
                            stroke_color=GREY, stroke_width=3.2, fill_color="#171b26", fill_opacity=0.94)
    slab.move_to([cx, cy, 0])
    left_x = cx - w * 0.25
    right_x = cx + w * 0.25
    divider = DashedLine([cx, y_top - 0.15, 0], [cx, y_bot + 0.15, 0],
                         color=GREY, stroke_width=1.8, stroke_opacity=0.45, dash_length=0.14)
    divider.layout_ok = True
    well_l = Rectangle(width=w * 0.32, height=0.22, stroke_color=TEXT, stroke_width=2.0,
                       fill_color=BG, fill_opacity=1.0).move_to([left_x, y_top - 0.34, 0])
    well_r = Rectangle(width=w * 0.32, height=0.22, stroke_color=TEXT, stroke_width=2.0,
                       fill_color=BG, fill_opacity=1.0).move_to([right_x, y_top - 0.34, 0])
    if compact_labels:
        lbl_l = T("Southern:\nDNA", size=22, color=TEXT, weight=BOLD, line_spacing=0.80).next_to([left_x, y_top, 0], UP, buff=0.14)
        lbl_r = T("northern:\nRNA", size=22, color=TEXT, weight=BOLD, line_spacing=0.80).next_to([right_x, y_top, 0], UP, buff=0.14)
    else:
        lbl_l = T("Southern: DNA", size=label_size, color=TEXT, weight=BOLD).next_to([left_x, y_top, 0], UP, buff=0.18)
        lbl_r = T("northern: RNA", size=label_size, color=TEXT, weight=BOLD).next_to([right_x, y_top, 0], UP, buff=0.18)
    g = VGroup(slab, divider, well_l, well_r, lbl_l, lbl_r)
    g.slab, g.divider, g.well_l, g.well_r = slab, divider, well_l, well_r
    g.lbl_l, g.lbl_r = lbl_l, lbl_r
    g.left_x, g.right_x, g.y_top, g.y_bot, g.cx, g.w, g.h = left_x, right_x, y_top, y_bot, cx, w, h
    return g


def make_marker_lane(x, y_top, y_bot, label_top="long", label_bot="short", title="size\nmarkers"):
    """BLUE size marker ladder lane placed to the left of a sample membrane."""
    # Log-spaced ladder positions (more crowded near bottom is realistic, clear spacing here)
    fracs = [0.10, 0.24, 0.39, 0.56, 0.72, 0.87]
    rungs = VGroup()
    ys = []
    for f in fracs:
        y = y_top - f * (y_top - y_bot)
        ys.append(y)
        r = Line([x - 0.42, y, 0], [x + 0.42, y, 0], color=SIZE_BLUE, stroke_width=5.0)
        r.set_cap_style(CapStyleType.ROUND)
        rungs.add(r)
    rail_box = RoundedRectangle(corner_radius=0.1, width=1.18, height=(y_top - y_bot) + 0.2,
                                stroke_color=SIZE_BLUE, stroke_width=2.0, stroke_opacity=0.65,
                                fill_color="#121826", fill_opacity=0.85).move_to([x, (y_top + y_bot) / 2, 0])
    t_title = T(title, size=24, color=SIZE_BLUE, weight=BOLD, line_spacing=0.82).next_to(rail_box, UP, buff=0.15)
    t_long = T(label_top, size=22, color=SIZE_BLUE).next_to(rail_box.get_left(), LEFT, buff=0.16).set_y(ys[0])
    t_short = T(label_bot, size=22, color=SIZE_BLUE).next_to(rail_box.get_left(), LEFT, buff=0.16).set_y(ys[-1])
    g = VGroup(rail_box, rungs, t_title, t_long, t_short)
    g.rail_box, g.rungs, g.ys = rail_box, rungs, ys
    g.t_title, g.t_long, g.t_short = t_title, t_long, t_short
    return g


def make_dish_membrane(cx=1.25, y_top=2.05, y_bot=-1.90, lane_w=2.15, gap=0.45,
                       brightness_a=10, brightness_b=30, show_reprobe=False, ctrl_b_val=10):
    """Shared Dish A / Dish B northern blot membrane used in S08, S09, S10, and S11."""
    mem_w = 2 * lane_w + gap + 0.70
    mem_h = y_top - y_bot
    cy = (y_top + y_bot) / 2
    mem = RoundedRectangle(corner_radius=0.14, width=mem_w, height=mem_h,
                           stroke_color=GREY, stroke_width=3.2, fill_color="#171b26", fill_opacity=0.94)
    mem.move_to([cx, cy, 0])
    x_a = cx - (lane_w + gap) / 2
    x_b = cx + (lane_w + gap) / 2
    div = DashedLine([cx, y_top - 0.12, 0], [cx, y_bot + 0.12, 0],
                     color=GREY, stroke_width=1.6, stroke_opacity=0.45, dash_length=0.14)
    div.layout_ok = True
    lbl_a = T("Dish A", size=28, color=TEXT, weight=BOLD).next_to([x_a, y_top, 0], UP, buff=0.18)
    lbl_b = T("Dish B", size=28, color=TEXT, weight=BOLD).next_to([x_b, y_top, 0], UP, buff=0.18)

    markers = make_marker_lane(mem.get_left()[0] - 0.96, y_top - 0.25, y_bot + 0.25)

    y_a = y_top - 0.25 - 0.30 * (y_top - y_bot - 0.50)   # higher (longer RNA)
    y_b = y_top - 0.25 - 0.72 * (y_top - y_bot - 0.50)   # lower (shorter RNA)

    band_w = lane_w * 0.72
    band_h = 0.28
    # Faint background smear lines inside each lane so it reads as a real blot membrane
    smear_a = make_smear_bars(x_a, y_top - 0.32, y_bot + 0.32, band_w, seed=41, n=20, color=GREY, base_opacity=0.22)
    smear_b = make_smear_bars(x_b, y_top - 0.32, y_bot + 0.32, band_w, seed=42, n=20, color=GREY, base_opacity=0.22)

    band_a = make_band_glow([x_a, y_a, 0], band_w, band_h, intensity=0.42)
    band_b = make_band_glow([x_b, y_b, 0], band_w, band_h, intensity=1.10)

    g = VGroup(mem, div, smear_a, smear_b, markers, lbl_a, lbl_b, band_a, band_b)
    g.mem, g.div, g.markers = mem, div, markers
    g.smear_a, g.smear_b = smear_a, smear_b
    g.lbl_a, g.lbl_b = lbl_a, lbl_b
    g.band_a, g.band_b = band_a, band_b
    g.x_a, g.x_b, g.y_a, g.y_b = x_a, x_b, y_a, y_b
    g.band_w, g.band_h = band_w, band_h
    g.y_top, g.y_bot, g.cx = y_top, y_bot, cx
    return g


# ------------------------------------------------------------------ S00 HOOK
class S00G7Hook(SpokenScene):
    def construct(self):
        # Cell dish on the left connected by zoom lines to a large magnified extract circle
        dish_c = np.array([-3.7, -0.1, 0.0])
        zoom_c = np.array([1.75, -0.05, 0.0])
        zoom_r = 2.65

        dish = make_cell_dish(dish_c, radius=1.25)
        dish_lbl = T("cell dish", size=28, color=TEXT).next_to(dish, DOWN, buff=0.26)

        lens_dot = Circle(radius=0.34, color=GOLD, stroke_width=3.0).move_to(dish_c + np.array([0.42, 0.25, 0]))
        zoom_ring = Circle(radius=zoom_r, color=GREY, stroke_width=3.5, fill_color="#141822", fill_opacity=0.95).move_to(zoom_c)
        zline_t = Line(lens_dot.get_top() + RIGHT * 0.1, zoom_ring.get_top() + LEFT * 0.55,
                       color=GOLD, stroke_width=2.0, stroke_opacity=0.65)
        zline_b = Line(lens_dot.get_bottom() + RIGHT * 0.1, zoom_ring.get_bottom() + LEFT * 0.55,
                       color=GOLD, stroke_width=2.0, stroke_opacity=0.65)
        extract_lbl = T("mixed extract", size=28, color=TEXT).next_to(zoom_ring, DOWN, buff=0.22)

        # Seeded long uncut GREY DNA strands & many shorter GREY RNA strands
        rng = np.random.default_rng(7)
        dna_strands = VGroup()
        for k in range(5):
            y0 = zoom_c[1] + rng.uniform(-1.55, 1.55)
            xs = np.linspace(zoom_c[0] - 2.0, zoom_c[0] + 2.0, 14)
            phase = rng.uniform(0, TAU)
            pts = []
            for x in xs:
                y = y0 + 0.36 * np.sin((x - zoom_c[0]) * 1.35 + phase) + rng.uniform(-0.08, 0.08)
                # Keep inside circle
                dx, dy = x - zoom_c[0], y - zoom_c[1]
                r = np.hypot(dx, dy)
                if r > zoom_r - 0.30:
                    s = (zoom_r - 0.30) / r
                    x, y = zoom_c[0] + dx * s, zoom_c[1] + dy * s
                pts.append([x, y, 0.0])
            line = VMobject(stroke_color=GREY, stroke_width=5.0, stroke_opacity=0.72)
            line.set_points_smoothly(pts)
            line.layout_ok = True
            dna_strands.add(line)

        rna_strands = VGroup()
        for _ in range(58):
            ang = rng.uniform(0, TAU)
            rad = zoom_r * 0.80 * np.sqrt(rng.uniform(0, 1))
            cx_s = zoom_c[0] + rad * np.cos(ang)
            cy_s = zoom_c[1] + rad * np.sin(ang)
            theta = rng.uniform(0, PI)
            L = rng.uniform(0.32, 0.72)
            p1 = [cx_s - 0.5 * L * np.cos(theta), cy_s - 0.5 * L * np.sin(theta), 0.0]
            p2 = [cx_s + 0.5 * L * np.cos(theta), cy_s + 0.5 * L * np.sin(theta), 0.0]
            s = Line(p1, p2, color=GREY, stroke_width=3.2, stroke_opacity=rng.uniform(0.38, 0.78))
            s.layout_ok = True
            rna_strands.add(s)

        # Hidden TEAL target strand buried inside the tangle
        t_pos = zoom_c + np.array([-0.15, -0.35, 0.0])
        target_strand = Line(t_pos + LEFT * 0.52 + DOWN * 0.14, t_pos + RIGHT * 0.52 + UP * 0.14,
                             color=TEAL, stroke_width=4.0, stroke_opacity=0.35)
        target_strand.set_cap_style(CapStyleType.ROUND)
        target_strand.layout_ok = True

        # Animate opening
        self.play(FadeIn(dish), FadeIn(dish_lbl), run_time=0.7)
        self.play(Create(lens_dot), Create(zline_t), Create(zline_b), Create(zoom_ring), FadeIn(extract_lbl), run_time=0.9)

        self.at("holds thousands")
        self.play(Create(dna_strands, lag_ratio=0.12), run_time=1.2)
        self.play(FadeIn(rna_strands, lag_ratio=0.025), FadeIn(target_strand), run_time=1.8)

        # Subtle sorting jitter inside extract while narrator finishes first sentence
        self.at("mixed together")
        self.play(
            *[s.animate.shift(np.array([rng.uniform(-0.14, 0.14), rng.uniform(-0.14, 0.14), 0.0])) for s in rna_strands[:24]],
            run_time=1.1,
            rate_func=smooth,
        )

        self.at("find just one")
        q_chip = chip("?", color=GOLD, size=34, pad=0.18, fill_opacity=0.25).next_to(target_strand, UR, buff=0.16)
        glow = Line(target_strand.get_start(), target_strand.get_end(), color=TEAL, stroke_width=10.0, stroke_opacity=0.35)
        glow.layout_ok = True
        self.play(
            target_strand.animate.set_stroke(opacity=1.0, width=6.5),
            FadeIn(glow),
            FadeIn(q_chip, scale=0.8),
            run_time=0.7,
        )
        self.finish()


# ------------------------------------------------------------------ S01 TITLE
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Southern and Northern Blots, From Smear to Controls"


# ------------------------------------------------------------------ S02 ANALOGY
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge)

        # Start with cell dish carried on left & scattered horizontal paper strips at center
        dish = make_cell_dish([-4.6, -0.45, 0], radius=0.92)
        self.add(dish)

        rng = np.random.default_rng(11)
        n_strips = 24
        lengths = np.sort(rng.uniform(0.65, 3.05, n_strips))[::-1]  # longest first
        target_idx = 14  # middle-lower target strip

        col_x = 0.65
        y_top, y_bot = 2.55, -2.55
        sorted_ys = np.linspace(y_top, y_bot, n_strips)

        strips = VGroup()
        sorted_pos = []
        for i, L in enumerate(lengths):
            is_target = (i == target_idx)
            col = TEAL if is_target else GREY
            op = 0.85 if is_target else rng.uniform(0.55, 0.82)
            bar = RoundedRectangle(corner_radius=0.04, width=L, height=0.13,
                                   stroke_width=0, fill_color=col, fill_opacity=op)
            bar.move_to([col_x + rng.uniform(-1.3, 1.3), rng.uniform(-1.9, 1.9), 0.0])
            bar.layout_ok = True
            strips.add(bar)
            sorted_pos.append(np.array([col_x, sorted_ys[i], 0.0]))

        target_bar = strips[target_idx]
        target_final = sorted_pos[target_idx]

        self.play(FadeIn(strips, lag_ratio=0.03), run_time=0.9)

        # Southern blot: DNA and northern blot: RNA labels
        self.at("southern blots")
        lbl_south = chip("Southern blot: DNA", color=TEXT, size=26, pad=0.16, fill_opacity=0.14).move_to([-4.65, -2.05, 0])
        self.play(FadeIn(lbl_south, shift=UP * 0.12), run_time=0.55)

        self.at("northern blots")
        lbl_north = chip("northern blot: RNA", color=TEXT, size=26, pad=0.16, fill_opacity=0.14).next_to(lbl_south, DOWN, buff=0.22)
        self.play(FadeIn(lbl_north, shift=UP * 0.12), run_time=0.55)

        # Dish shrinks slightly left as paper strips spread, then sort by length
        self.at("paper strips")
        self.play(dish.animate.scale(0.82).move_to([-4.75, -0.35, 0]), run_time=0.8)

        self.at("sorted by length")
        self.play(
            *[bar.animate.move_to(pos) for bar, pos in zip(strips, sorted_pos)],
            run_time=1.8,
            rate_func=smooth,
        )

        # Glowing ORANGE sticker sweeps down the column
        self.at("glowing sticker")
        sticker = RoundedRectangle(corner_radius=0.07, width=0.52, height=0.24,
                                   stroke_color=ORANGE, stroke_width=3.0, fill_color=ORANGE, fill_opacity=0.88)
        sticker_y = ValueTracker(y_top + 0.35)
        sticker.add_updater(lambda m: m.move_to([col_x + 2.05, sticker_y.get_value(), 0.0]))
        scan_line = DashedLine([col_x - 1.65, y_top + 0.35, 0], [col_x + 1.80, y_top + 0.35, 0],
                               color=ORANGE, stroke_width=2.5, dash_length=0.14)
        scan_line.layout_ok = True
        scan_line.add_updater(lambda m: m.put_start_and_end_on(
            [col_x - 1.65, sticker_y.get_value(), 0.0],
            [col_x + 1.80, sticker_y.get_value(), 0.0],
        ))
        self.play(FadeIn(sticker), FadeIn(scan_line), run_time=0.35)
        self.play(sticker_y.animate.set_value(target_final[1]), run_time=1.7, rate_func=smooth)

        # Sticker locks onto the TEAL target strip and lights it up
        self.at("one phrase")
        sticker.clear_updaters()
        scan_line.clear_updaters()
        lit_band = make_band_glow(target_final, target_bar.width, 0.20, intensity=1.05, core_color=ORANGE, teal_core=True)
        self.play(
            FadeOut(scan_line, run_time=0.25),
            sticker.animate.move_to(target_final + RIGHT * (target_bar.width / 2 + 0.36)),
            FadeIn(lit_band),
            run_time=0.65,
        )

        # Horizontal BLUE bracket for 'size', ORANGE tag for 'identity'
        self.at("size")
        half_w = target_bar.width / 2
        b_y = target_final[1] - 0.28
        size_bracket = VGroup(
            Line([col_x - half_w, b_y, 0], [col_x + half_w, b_y, 0], color=SIZE_BLUE, stroke_width=3.5),
            Line([col_x - half_w, b_y, 0], [col_x - half_w, b_y + 0.14, 0], color=SIZE_BLUE, stroke_width=3.5),
            Line([col_x + half_w, b_y, 0], [col_x + half_w, b_y + 0.14, 0], color=SIZE_BLUE, stroke_width=3.5),
        )
        size_lbl = T("size", size=28, color=SIZE_BLUE, weight=BOLD).next_to(size_bracket, DOWN, buff=0.14)
        size_bg = BackgroundRectangle(size_lbl, color=BG, fill_opacity=0.95, buff=0.07)
        size_bg.layout_ok = True
        self.play(Create(size_bracket), FadeIn(size_bg), FadeIn(size_lbl), run_time=0.55)

        self.at("identity")
        id_lbl = T("identity", size=28, color=ORANGE, weight=BOLD).next_to(sticker, RIGHT, buff=0.22)
        self.play(FadeIn(id_lbl, shift=LEFT * 0.12), run_time=0.50)

        self.finish()


# ------------------------------------------------------------------ S03 GEL
class S03HsGel(SpokenScene):
    def construct(self):
        # Start on Grade 7 and hop to High school on "first an enzyme"
        badge = level_badge(0)
        self.add(badge)

        gel = make_gel_shell(cx=0.85, y_top=2.05, y_bot=-2.55, w=5.8)
        minus_lbl = T("−", size=38, color=TEXT, weight=BOLD).next_to(gel.slab, LEFT, buff=0.28).set_y(gel.y_top - 0.35)
        plus_lbl = T("+", size=38, color=TEXT, weight=BOLD).next_to(gel.slab, LEFT, buff=0.28).set_y(gel.y_bot + 0.35)

        # Subtle porous mesh lines inside the gel
        mesh = VGroup()
        for my in np.linspace(gel.y_top - 0.65, gel.y_bot + 0.30, 9):
            ml = DashedLine([gel.cx - gel.w / 2 + 0.18, my, 0], [gel.cx + gel.w / 2 - 0.18, my, 0],
                            color=GREY, stroke_width=1.0, stroke_opacity=0.18, dash_length=0.16)
            ml.layout_ok = True
            mesh.add(ml)

        self.add(gel, minus_lbl, plus_lbl, mesh)

        self.at("first an enzyme")
        hop_badge(self, badge, 1)

        # Long uncut DNA strand above left well
        dna_y = gel.y_top + 0.85
        dna_full = Line([gel.left_x - 0.95, dna_y, 0], [gel.left_x + 0.95, dna_y, 0],
                        color=GREY, stroke_width=7.0)
        cut_xs = [gel.left_x - 0.42, gel.left_x + 0.08, gel.left_x + 0.56]
        cut_ticks = VGroup(*[
            Line([x, dna_y - 0.14, 0], [x, dna_y + 0.14, 0], color=GOLD, stroke_width=2.5)
            for x in cut_xs
        ])
        self.play(Create(dna_full), FadeIn(cut_ticks), run_time=0.7)

        # Scissor icons snip DNA into pieces at set sequences
        def mini_scissors(pos):
            b1 = Line(pos + UL * 0.16, pos + DR * 0.12, color=GOLD, stroke_width=2.8)
            b2 = Line(pos + UR * 0.16, pos + DL * 0.12, color=GOLD, stroke_width=2.8)
            h1 = Circle(radius=0.055, color=GOLD, stroke_width=2.2).move_to(pos + UL * 0.21)
            h2 = Circle(radius=0.055, color=GOLD, stroke_width=2.2).move_to(pos + UR * 0.21)
            return VGroup(b1, b2, h1, h2)

        self.at("cuts DNA")
        scis = VGroup(*[mini_scissors(np.array([x, dna_y + 0.30, 0.0])) for x in cut_xs])
        self.play(FadeIn(scis, shift=DOWN * 0.12), run_time=0.45)
        self.play(*[s.animate.shift(DOWN * 0.24) for s in scis], run_time=0.35)

        # Replace uncut DNA with 4 clearly separated cut pieces
        seg_edges = [gel.left_x - 0.95, *cut_xs, gel.left_x + 0.95]
        dna_pieces = VGroup(*[
            Line([seg_edges[i] + 0.06, dna_y, 0], [seg_edges[i + 1] - 0.06, dna_y, 0],
                 color=GREY, stroke_width=7.0)
            for i in range(4)
        ])
        self.remove(dna_full, cut_ticks)
        self.add(dna_pieces)
        # Pull fragments apart with visible gaps before dropping into the well
        self.play(
            FadeOut(scis),
            dna_pieces[0].animate.move_to([gel.left_x - 0.92, dna_y - 0.10, 0]),
            dna_pieces[1].animate.move_to([gel.left_x - 0.26, dna_y + 0.06, 0]),
            dna_pieces[2].animate.move_to([gel.left_x + 0.38, dna_y - 0.10, 0]),
            dna_pieces[3].animate.move_to([gel.left_x + 0.96, dna_y + 0.06, 0]),
            run_time=0.85,
        )

        # Show 'same-size piece' focus and lower the 4 separated fragments into the left well
        self.at("so a gene")
        target_frag = dna_pieces[1]
        frag_br = SurroundingRectangle(target_frag, color=SIZE_BLUE, stroke_width=2.5, buff=0.09, corner_radius=0.06)
        frag_lbl = T("same-size piece", size=22, color=SIZE_BLUE, weight=BOLD).next_to(frag_br, UP, buff=0.10)
        self.play(Create(frag_br), FadeIn(frag_lbl), run_time=0.6)
        self.play(
            target_frag.animate.set_color(SIZE_BLUE),
            run_time=0.5,
        )
        self.at("lands on")
        # Stagger inside/at well entrance as 4 distinct pieces with clear gaps
        well_targets = [
            [gel.left_x - 0.62, gel.y_top - 0.29, 0],
            [gel.left_x - 0.08, gel.y_top - 0.39, 0],
            [gel.left_x + 0.38, gel.y_top - 0.29, 0],
            [gel.left_x + 0.72, gel.y_top - 0.39, 0],
        ]
        self.play(
            FadeOut(frag_br), FadeOut(frag_lbl),
            *[dna_pieces[i].animate.scale(0.68).move_to(well_targets[i]).set_color(GREY) for i in range(4)],
            run_time=1.35,
            rate_func=smooth,
        )

        # RNA needs no cutting: shorter strands enter right well directly
        self.at("RNA needs")
        rng = np.random.default_rng(21)
        rna_enter = VGroup(*[
            Line([gel.right_x - w / 2, gel.y_top + 0.72 + rng.uniform(-0.12, 0.12), 0],
                 [gel.right_x + w / 2, gel.y_top + 0.72 + rng.uniform(-0.12, 0.12), 0],
                 color=GREY, stroke_width=5.0)
            for w in [0.45, 0.75, 0.58, 0.35, 0.85]
        ])
        self.play(FadeIn(rna_enter, shift=DOWN * 0.15), run_time=0.55)
        self.play(*[r.animate.move_to([gel.right_x + rng.uniform(-0.22, 0.22), gel.y_top - 0.34, 0]) for r in rna_enter],
                  run_time=0.75)

        # Computed electrophoresis: shorter strands migrate faster so every bar lands on S04's exact smear
        self.at("electricity pulls")
        self.remove(dna_pieces, rna_enter)

        t_run = ValueTracker(0.0)
        y_start = gel.y_top - 0.48
        final_dna = make_smear_bars(gel.left_x, gel.y_top - 0.65, gel.y_bot + 0.35, 1.75, seed=17, n=28)
        final_rna = make_smear_bars(gel.right_x, gel.y_top - 0.65, gel.y_bot + 0.35, 1.65, seed=18, n=28)

        def make_migrating_to(final_bars, lane_x):
            grp = VGroup()
            for bar in final_bars:
                fx, fy, _ = bar.get_center()
                b = bar.copy()
                b.move_to([lane_x + (fx - lane_x), y_start, 0.0])
                b.layout_ok = True
                def updater(m, fx=fx, fy=fy):
                    y = y_start + t_run.get_value() * (fy - y_start)
                    m.move_to([fx, y, 0.0])
                updater(b)
                b.add_updater(updater)
                grp.add(b)
            return grp

        dna_mig = make_migrating_to(final_dna, gel.left_x)
        rna_mig = make_migrating_to(final_rna, gel.right_x)
        self.add(dna_mig, rna_mig)

        self.play(t_run.animate.set_value(1.0), run_time=7.8, rate_func=linear)
        for m in (*dna_mig, *rna_mig):
            m.clear_updaters()

        # Bracket tagging smears 'size only'
        self.at("size without identity")
        bx = gel.slab.get_right()[0] + 0.25
        br = VGroup(
            Line([bx, gel.y_top - 0.55, 0], [bx, gel.y_bot + 0.35, 0], color=SIZE_BLUE, stroke_width=3.5),
            Line([bx - 0.16, gel.y_top - 0.55, 0], [bx, gel.y_top - 0.55, 0], color=SIZE_BLUE, stroke_width=3.5),
            Line([bx - 0.16, gel.y_bot + 0.35, 0], [bx, gel.y_bot + 0.35, 0], color=SIZE_BLUE, stroke_width=3.5),
        )
        size_only = T("size only", size=28, color=SIZE_BLUE, weight=BOLD).next_to(br, RIGHT, buff=0.18)
        self.play(Create(br), FadeIn(size_only, shift=LEFT * 0.1), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ S04 TRANSFER
class S04HsTransfer(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        gel = make_gel_shell(cx=0.85, y_top=2.05, y_bot=-2.55, w=5.8)
        smear_dna = make_smear_bars(gel.left_x, gel.y_top - 0.65, gel.y_bot + 0.35, 1.75, seed=17, n=28)
        smear_rna = make_smear_bars(gel.right_x, gel.y_top - 0.65, gel.y_bot + 0.35, 1.65, seed=18, n=28)
        self.add(gel, smear_dna, smear_rna)

        # Beat 1: DNA paired double lines unzip into single strands
        self.at("unzipped")
        unzip_pairs = VGroup()
        for idx in [3, 9, 15, 21]:
            bar = smear_dna[idx]
            w = bar.width
            c = bar.get_center()
            top_l = Line(c + LEFT * w / 2, c + RIGHT * w / 2, color=TEXT, stroke_width=3.0)
            bot_l = Line(c + LEFT * w / 2, c + RIGHT * w / 2, color=TEXT, stroke_width=3.0)
            top_l.layout_ok = True
            bot_l.layout_ok = True
            unzip_pairs.add(VGroup(top_l, bot_l))
        self.play(FadeIn(unzip_pairs), run_time=0.35)
        self.play(
            *[a for p in unzip_pairs for a in (p[0].animate.shift(UP * 0.085), p[1].animate.shift(DOWN * 0.085))],
            run_time=1.0,
        )
        # Keep DNA single-strand note crisp and concise
        ss_dna = T("unzipped single strands", size=24, color=TEXT).next_to(gel.slab, DOWN, buff=0.22)
        self.play(FadeIn(ss_dna), run_time=0.45)

        self.at("already single")
        rna_tick = T("single-stranded", size=24, color=TEAL).next_to(gel.slab, RIGHT, buff=0.24).set_y(0.0)
        self.play(FadeIn(rna_tick, shift=LEFT * 0.1), run_time=0.45)

        # Beat 2: Gel transitions cleanly into flat side view (no mismatched morphing)
        self.at("exact pattern")
        self.play(
            FadeOut(unzip_pairs), FadeOut(ss_dna), FadeOut(rna_tick),
            FadeOut(gel.lbl_l), FadeOut(gel.lbl_r),
            run_time=0.35,
        )

        gel_flat = RoundedRectangle(corner_radius=0.08, width=6.4, height=1.15,
                                    stroke_color=GREY, stroke_width=3.0, fill_color="#171b26", fill_opacity=0.95)
        gel_flat.move_to([0.55, -1.55, 0.0])
        gel_flat_lbl = T("gel (long → short)", size=24, color=GREY).next_to(gel_flat, DOWN, buff=0.22)

        # Varied-height side-view marks representing long (left) to short (right) strands
        n_ticks = 9
        tick_heights = np.linspace(0.56, 0.16, n_ticks)
        top_y = gel_flat.get_top()[1] - 0.14
        def make_varied_ticks(x_start, x_end, color=GREY):
            xs = np.linspace(x_start, x_end, n_ticks)
            return VGroup(*[
                Line([x, top_y, 0], [x, top_y - h, 0], color=color, stroke_width=4.2)
                for x, h in zip(xs, tick_heights)
            ])

        flat_ticks_l = make_varied_ticks(-2.25, 0.15, color=GREY)
        flat_ticks_r = make_varied_ticks(0.95, 3.35, color=GREY)
        flat_div = DashedLine([0.55, gel_flat.get_top()[1] - 0.10, 0], [0.55, gel_flat.get_bottom()[1] + 0.10, 0],
                              color=GREY, stroke_width=1.6, stroke_opacity=0.45, dash_length=0.10)
        flat_div.layout_ok = True
        flat_lbl_l = T("Southern: DNA", size=22, color=TEXT).move_to([-1.05, gel_flat.get_bottom()[1] + 0.22, 0])
        flat_lbl_r = T("northern: RNA", size=22, color=TEXT).move_to([2.15, gel_flat.get_bottom()[1] + 0.22, 0])

        front_body = VGroup(gel.slab, gel.divider, gel.well_l, gel.well_r, smear_dna, smear_rna)
        flat_body = VGroup(gel_flat, flat_div, flat_ticks_l, flat_ticks_r, flat_lbl_l, flat_lbl_r)

        self.play(FadeOut(front_body, scale=[1.0, 0.22, 1.0]), run_time=0.40)
        self.play(
            FadeIn(flat_body, scale=[1.0, 0.45, 1.0]),
            FadeIn(gel_flat_lbl),
            run_time=0.45,
        )

        # Membrane descends directly onto the gel face
        self.at("sturdy membrane")
        membrane = RoundedRectangle(corner_radius=0.06, width=6.4, height=0.72,
                                    stroke_color=TEXT, stroke_width=3.0, fill_color="#232a3a", fill_opacity=0.95)
        membrane.move_to([0.55, 0.85, 0.0])
        mem_lbl = T("membrane", size=28, color=TEXT, weight=BOLD).next_to(membrane, RIGHT, buff=0.25)
        self.play(FadeIn(membrane, shift=DOWN * 0.25), FadeIn(mem_lbl), run_time=0.55)
        target_mem_y = gel_flat.get_top()[1] + 0.46
        self.play(
            membrane.animate.move_to([0.55, target_mem_y, 0.0]),
            mem_lbl.animate.move_to([membrane.get_right()[0] + 1.15, target_mem_y, 0.0]),
            run_time=0.75,
        )

        # Short vertical liquid-flow arrows copy the varied long→short pattern upward onto membrane
        arrows = VGroup(*[
            Arrow([x, gel_flat.get_top()[1] - 0.10, 0], [x, gel_flat.get_top()[1] + 0.30, 0],
                  buff=0.02, color=SIZE_BLUE, stroke_width=3.0, max_tip_length_to_length_ratio=0.35)
            for x in list(np.linspace(-2.05, -0.05, 5)) + list(np.linspace(1.15, 3.15, 5))
        ])
        copied_l = make_varied_ticks(-2.25, 0.15, color=TEXT)
        copied_r = make_varied_ticks(0.95, 3.35, color=TEXT)
        self.play(FadeIn(arrows, shift=UP * 0.12), run_time=0.40)
        self.play(
            copied_l.animate.shift(UP * 0.82),
            copied_r.animate.shift(UP * 0.82),
            run_time=0.70,
        )

        # Membrane transitions cleanly back front-on holding the two lanes' exact smears
        self.at("wash can reach")
        front_mem = make_gel_shell(cx=0.85, y_top=2.05, y_bot=-2.55, w=5.8)
        front_mem.slab.set_stroke(TEXT, 3.0)
        front_dna = make_smear_bars(front_mem.left_x, front_mem.y_top - 0.65, front_mem.y_bot + 0.35, 1.75, seed=17, n=28)
        front_rna = make_smear_bars(front_mem.right_x, front_mem.y_top - 0.65, front_mem.y_bot + 0.35, 1.65, seed=18, n=28)

        side_all = VGroup(gel_flat, flat_div, flat_ticks_l, flat_ticks_r, membrane, copied_l, copied_r)
        self.play(
            FadeOut(arrows),
            FadeOut(gel_flat_lbl),
            FadeOut(mem_lbl),
            FadeOut(flat_lbl_l),
            FadeOut(flat_lbl_r),
            run_time=0.25,
        )
        self.play(FadeOut(side_all, scale=[1.0, 0.25, 1.0]), run_time=0.35)
        self.play(
            FadeIn(VGroup(front_mem.slab, front_mem.divider, front_mem.well_l, front_mem.well_r, front_dna, front_rna),
                   scale=[1.0, 0.45, 1.0]),
            run_time=0.40,
        )
        self.play(FadeIn(front_mem.lbl_l), FadeIn(front_mem.lbl_r), run_time=0.30)
        self.finish()


# ------------------------------------------------------------------ S05 PROBE
class S05HsProbe(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        mem = make_gel_shell(cx=-0.35, y_top=2.05, y_bot=-2.55, w=5.4, label_size=22)
        mem.slab.set_stroke(TEXT, 3.0)
        smear_dna = make_smear_bars(mem.left_x, mem.y_top - 0.65, mem.y_bot + 0.35, 1.65, seed=17, n=26)
        smear_rna = make_smear_bars(mem.right_x, mem.y_top - 0.65, mem.y_bot + 0.35, 1.55, seed=18, n=26)
        self.add(mem, smear_dna, smear_rna)

        # Target band positions in the two separate lanes
        y_target_dna = -0.35
        y_target_rna = -0.75
        target_dna = Line([mem.left_x - 0.62, y_target_dna, 0], [mem.left_x + 0.62, y_target_dna, 0],
                          color=TEAL, stroke_width=4.5, stroke_opacity=0.45)
        target_rna = Line([mem.right_x - 0.58, y_target_rna, 0], [mem.right_x + 0.58, y_target_rna, 0],
                          color=TEAL, stroke_width=4.5, stroke_opacity=0.45)
        target_dna.layout_ok = True
        target_rna.layout_ok = True
        self.add(target_dna, target_rna)

        # Glowing ORANGE probe bars wash across the membrane
        self.at("a probe")
        rng = np.random.default_rng(29)
        stray_probes = VGroup()
        for i in range(14):
            pb = RoundedRectangle(corner_radius=0.04, width=rng.uniform(0.55, 0.85), height=0.11,
                                  stroke_width=0, fill_color=ORANGE, fill_opacity=0.82)
            pb.move_to([mem.slab.get_left()[0] - 0.55 + rng.uniform(-0.8, 1.6),
                        rng.uniform(mem.y_bot + 0.55, mem.y_top - 0.65), 0.0])
            pb.layout_ok = True
            stray_probes.add(pb)
        probe_lbl = chip("probe (tagged)", color=ORANGE, size=24, pad=0.14).move_to([4.15, 2.05, 0])
        self.play(FadeIn(stray_probes, lag_ratio=0.05), FadeIn(probe_lbl), run_time=0.85)

        self.at("washes across")
        self.play(*[p.animate.shift(RIGHT * rng.uniform(2.0, 3.8)) for p in stray_probes], run_time=1.8, rate_func=smooth)

        # Base-pairing zoom inset on the right
        self.at("base pairing")
        inset = RoundedRectangle(corner_radius=0.16, width=3.65, height=2.55,
                                 stroke_color=TEAL, stroke_width=2.5, fill_color="#121722", fill_opacity=0.96)
        inset.move_to([4.55, -0.35, 0])
        inset_lbl = T("base pairing", size=24, color=TEXT, weight=BOLD).next_to(inset.get_top(), DOWN, buff=0.18)
        self.play(FadeIn(inset), FadeIn(inset_lbl), run_time=0.45)

        def pair_tile(x_pos, top_ch, bot_ch, top_col=ORANGE, bot_col=TEAL):
            t_top = M(top_ch, size=32, color=top_col, weight=BOLD).move_to([x_pos, inset.get_center()[1] + 0.30, 0])
            t_bot = M(bot_ch, size=32, color=bot_col, weight=BOLD).move_to([x_pos, inset.get_center()[1] - 0.58, 0])
            link = DashedLine(t_top.get_bottom() + DOWN * 0.06, t_bot.get_top() + UP * 0.06,
                              color=TEXT, stroke_width=2.5, dash_length=0.08)
            link.layout_ok = True
            return VGroup(t_top, link, t_bot)

        self.at("A with T or U")
        p1 = pair_tile(inset.get_center()[0] - 0.85, "A", "T/U")
        self.play(FadeIn(p1), run_time=0.55)

        self.at("and G with C")
        p2 = pair_tile(inset.get_center()[0] + 0.85, "G", "C")
        self.play(FadeIn(p2), run_time=0.55)

        # ORANGE probe locks onto each lane's TEAL target
        self.at("sticks only")
        band_dna = make_band_glow([mem.left_x, y_target_dna, 0], 1.28, 0.24, intensity=1.05)
        band_rna = make_band_glow([mem.right_x, y_target_rna, 0], 1.24, 0.24, intensity=1.05)
        self.play(
            FadeIn(band_dna),
            FadeIn(band_rna),
            target_dna.animate.set_stroke(opacity=1.0),
            target_rna.animate.set_stroke(opacity=1.0),
            run_time=0.8,
        )

        # Washing sweeps only unbound ORANGE probes offscreen
        self.at("washing clears")
        rinse = Rectangle(width=1.4, height=mem.h + 0.2, stroke_width=0,
                          fill_color=SIZE_BLUE, fill_opacity=0.18).move_to([mem.slab.get_left()[0] - 0.5, mem.slab.get_center()[1], 0])
        rinse.layout_ok = True
        self.play(FadeIn(rinse, run_time=0.2))
        self.play(
            rinse.animate.move_to([mem.slab.get_right()[0] + 0.8, mem.slab.get_center()[1], 0]),
            *[p.animate.shift(RIGHT * 4.5).set_opacity(0.0) for p in stray_probes],
            smear_dna.animate.set_opacity(0.32),
            smear_rna.animate.set_opacity(0.32),
            run_time=1.35,
            rate_func=smooth,
        )
        self.play(FadeOut(rinse), run_time=0.25)

        self.at("hybridization")
        hyb_lbl = T("hybridization", size=30, color=ORANGE, weight=BOLD).next_to(mem.slab, DOWN, buff=0.24)
        self.play(FadeIn(hyb_lbl, shift=UP * 0.12), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S06 USES
class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # Compact glowing membrane on the left feeding 3 small labeled icons
        mem = make_gel_shell(cx=-4.0, y_top=0.65, y_bot=-2.50, w=3.35, compact_labels=True)
        mem.slab.set_stroke(TEXT, 2.5)
        s_dna = make_smear_bars(mem.left_x, mem.y_top - 0.55, mem.y_bot + 0.30, 0.96, seed=17, n=14, base_opacity=0.28)
        s_rna = make_smear_bars(mem.right_x, mem.y_top - 0.55, mem.y_bot + 0.30, 0.90, seed=18, n=14, base_opacity=0.28)
        b_dna = make_band_glow([mem.left_x, -0.65, 0], 0.88, 0.20, intensity=1.0)
        b_rna = make_band_glow([mem.right_x, -1.05, 0], 0.84, 0.20, intensity=1.0)
        self.add(mem, s_dna, s_rna, b_dna, b_rna)

        # Helper connector origin
        origin_pt = mem.slab.get_right()

        # Clause 1: geneticist (2-lane blot: normal 2 bands, sample 1 band + dashed missing)
        self.at("geneticists")
        g_y = 1.65
        mini_box = RoundedRectangle(corner_radius=0.08, width=2.76, height=1.25, stroke_color=GREY, stroke_width=2.2,
                                    fill_color="#171b26", fill_opacity=0.92).move_to([1.05, g_y, 0])
        lx_m, rx_m = 0.33, 1.77
        n_b1 = Line([lx_m - 0.28, g_y + 0.26, 0], [lx_m + 0.28, g_y + 0.26, 0], color=ORANGE, stroke_width=5.5)
        n_b2 = Line([lx_m - 0.28, g_y - 0.22, 0], [lx_m + 0.28, g_y - 0.22, 0], color=ORANGE, stroke_width=5.5)
        s_b1 = Line([rx_m - 0.28, g_y + 0.26, 0], [rx_m + 0.28, g_y + 0.26, 0], color=ORANGE, stroke_width=5.5)
        s_miss = DashedLine([rx_m - 0.28, g_y - 0.22, 0], [rx_m + 0.28, g_y - 0.22, 0], color=RED, stroke_width=3.0, dash_length=0.08)
        lbl_norm = T("normal", size=22, color=GREY).next_to([lx_m, mini_box.get_top()[1], 0], UP, buff=0.10)
        lbl_samp = T("sample", size=22, color=GREY).next_to([rx_m, mini_box.get_top()[1], 0], UP, buff=0.10)
        gen_tag = T("geneticist", size=28, color=TEXT, weight=BOLD).next_to(mini_box, RIGHT, buff=0.38)
        conn1 = Arrow(origin_pt + UP * 0.85, mini_box.get_left(), buff=0.14, color=GREY, stroke_width=2.5, max_tip_length_to_length_ratio=0.12)
        self.play(Create(conn1), FadeIn(VGroup(mini_box, n_b1, n_b2, s_b1, s_miss, lbl_norm, lbl_samp, gen_tag), shift=RIGHT * 0.15), run_time=0.8)

        # Clause 2: crop scientist (leaf beside linear DNA with inserted segment + 1 lit band)
        self.at("crop scientists")
        c_y = -0.35
        leaf = VGroup(
            Ellipse(width=0.68, height=1.05, color=GREEN, stroke_width=2.5, fill_color=GREEN, fill_opacity=0.22).rotate(-0.45),
            Line([-0.15, -0.32, 0], [0.16, 0.34, 0], color=GREEN, stroke_width=2.2),
        ).move_to([0.35, c_y, 0])
        lin_dna = Line([0.85, c_y + 0.18, 0], [1.85, c_y + 0.18, 0], color=GREY, stroke_width=5.0)
        ins_seg = Line([1.18, c_y + 0.18, 0], [1.54, c_y + 0.18, 0], color=TEAL, stroke_width=7.0)
        ins_band = Line([1.05, c_y - 0.28, 0], [1.65, c_y - 0.28, 0], color=ORANGE, stroke_width=6.0)
        crop_tag = T("crop scientist", size=28, color=TEXT, weight=BOLD).next_to(lin_dna, RIGHT, buff=0.42).set_y(c_y)
        conn2 = Arrow(origin_pt + DOWN * 0.0, leaf.get_left(), buff=0.16, color=GREY, stroke_width=2.5, max_tip_length_to_length_ratio=0.12)
        self.play(Create(conn2), FadeIn(VGroup(leaf, lin_dna, ins_seg, ins_band, crop_tag), shift=RIGHT * 0.15), run_time=0.8)

        # Clause 3: cell biologist (cell dish beside RNA strand + 1 lit band)
        self.at("cell biologists")
        b_y = -2.25
        mini_dish = make_cell_dish([0.35, b_y, 0], radius=0.48)
        rna_s = Line([0.95, b_y + 0.18, 0], [1.75, b_y + 0.18, 0], color=TEAL, stroke_width=5.0)
        rna_band = Line([1.05, b_y - 0.26, 0], [1.65, b_y - 0.26, 0], color=ORANGE, stroke_width=6.0)
        cell_tag = T("cell biologist", size=28, color=TEXT, weight=BOLD).next_to(rna_s, RIGHT, buff=0.48).set_y(b_y)
        conn3 = Arrow(origin_pt + DOWN * 0.95, mini_dish.get_left(), buff=0.16, color=GREY, stroke_width=2.5, max_tip_length_to_length_ratio=0.12)
        self.play(Create(conn3), FadeIn(VGroup(mini_dish, rna_s, rna_band, cell_tag), shift=RIGHT * 0.15), run_time=0.8)

        self.finish()


# ------------------------------------------------------------------ S07 READOUT
class S07ColReadout(SpokenScene):
    def construct(self):
        # Start at High school, hop to College on "a band's position"
        badge = level_badge(1)
        self.add(badge)

        tag = scope_tag("schematic")
        self.add(tag)

        # Single northern blot RNA lane carried from before
        lane_x = 0.75
        y_top, y_bot = 2.05, -2.05
        lane = RoundedRectangle(corner_radius=0.14, width=2.25, height=y_top - y_bot,
                                stroke_color=GREY, stroke_width=3.0, fill_color="#171b26", fill_opacity=0.92)
        lane.move_to([lane_x, (y_top + y_bot) / 2, 0])
        lane_lbl = T("northern blot: RNA", size=26, color=TEXT, weight=BOLD).next_to(lane, UP, buff=0.18)
        smear = make_smear_bars(lane_x, y_top - 0.35, y_bot + 0.35, 1.55, seed=31, n=22, color=GREY, base_opacity=0.25)

        band_y = y_top - 0.25 - 0.56 * (y_top - y_bot - 0.50)
        n_strands = ValueTracker(1.0)
        band = always_redraw(lambda: make_band_glow(
            [lane_x, band_y, 0], 1.50, 0.28, intensity=0.28 + 0.16 * n_strands.get_value(),
            core_color=ORANGE, teal_core=True
        ))
        self.add(lane, lane_lbl, smear, band)

        self.at("a band's position")
        hop_badge(self, badge, 2)

        # BLUE size markers appear to the left of the sample lane
        self.at("size markers")
        markers = make_marker_lane(lane.get_left()[0] - 1.32, y_top - 0.25, y_bot + 0.25)
        self.play(FadeIn(markers, shift=RIGHT * 0.2), run_time=0.8)

        # Horizontal BLUE alignment line from glowing band to matching marker rung
        self.at("gives length")
        match_rung = markers.rungs[3]
        align_line = DashedLine(
            [lane_x - 0.78, band_y, 0],
            [match_rung.get_right()[0] + 0.04, band_y, 0],
            color=SIZE_BLUE, stroke_width=3.5, dash_length=0.10,
        )
        align_lbl = T("length", size=26, color=SIZE_BLUE, weight=BOLD).next_to(markers.rail_box, LEFT, buff=0.22).set_y(band_y)
        self.play(
            Create(align_line),
            match_rung.animate.set_stroke(width=8.5),
            FadeIn(align_lbl),
            run_time=0.75,
        )

        # Stack of TEAL matching strand icons grows beside the band as brightness rises in step
        self.at("rises with how many matching strands")
        stack_x = lane.get_right()[0] + 1.35
        stack_lbl = T("more matching\nstrands", size=24, color=TEAL, weight=BOLD, line_spacing=0.85).move_to([stack_x, band_y + 1.25, 0])

        def build_stack():
            k = int(round(n_strands.get_value()))
            grp = VGroup()
            for i in range(k):
                bar = RoundedRectangle(corner_radius=0.04, width=1.45, height=0.15,
                                       stroke_color=TEAL, stroke_width=1.5, fill_color=TEAL, fill_opacity=0.82)
                bar.move_to([stack_x, band_y - 0.55 + i * 0.26, 0])
                grp.add(bar)
            return grp

        stack = always_redraw(build_stack)
        self.play(FadeIn(stack_lbl), FadeIn(stack), run_time=0.4)
        self.play(n_strands.animate.set_value(6.0), run_time=3.2, rate_func=smooth)

        self.at("DNA copies")
        amt_lbl = T("more copies /\nhigher amount", size=24, color=ORANGE, weight=BOLD, line_spacing=0.85).move_to([stack_x, band_y - 1.28, 0])
        self.play(FadeIn(amt_lbl, shift=UP * 0.1), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S08 PREDICT
class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge, scope_tag("schematic"))

        dm = make_dish_membrane(cx=1.25, y_top=2.05, y_bot=-1.90)
        # Hide the bands initially so they light on their cues
        self.add(dm.mem, dm.div, dm.smear_a, dm.smear_b, dm.markers, dm.lbl_a, dm.lbl_b)

        # Light Dish A
        self.at("dish A's band")
        lbl_a_val = T("brightness: 10", size=24, color=ORANGE, weight=BOLD).next_to(dm.band_a, UP, buff=0.18)
        self.play(FadeIn(dm.band_a), FadeIn(lbl_a_val), run_time=0.75)

        # Light Dish B (lower, 3x brighter)
        self.at("dish B's")
        lbl_b_val = T("brightness: 30", size=24, color=ORANGE, weight=BOLD).next_to(dm.band_b, UP, buff=0.18)
        self.play(FadeIn(dm.band_b), FadeIn(lbl_b_val), run_time=0.75)

        # Predict question in bottom band
        self.at("which dish holds")
        q = question_card("Which dish holds shorter RNA, and how many times more?", y=-3.05, size=28, max_w=10.5)
        self.play(FadeIn(q.question, shift=UP * 0.1), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ S09 PAUSE
class S09Pause(PredictPause):
    QUESTION = "Which dish holds shorter RNA, and how many times more?"
    SECONDS = 4.5
    CARD = {"y": -3.05, "size": 28, "max_w": 10.5}
    RING_AT = (6.0, -3.05, 0)

    def backdrop(self):
        badge = level_badge(2)
        tag = scope_tag("schematic").move_to([5.45, -1.65, 0])
        dm = make_dish_membrane(cx=1.25, y_top=2.05, y_bot=-1.90)
        lbl_a_val = T("brightness: 10", size=24, color=ORANGE, weight=BOLD).next_to(dm.band_a, UP, buff=0.18)
        lbl_b_val = T("brightness: 30", size=24, color=ORANGE, weight=BOLD).next_to(dm.band_b, UP, buff=0.18)
        return VGroup(badge, tag, dm.mem, dm.div, dm.smear_a, dm.smear_b, dm.markers, dm.lbl_a, dm.lbl_b,
                      dm.band_a, dm.band_b, lbl_a_val, lbl_b_val)


# ------------------------------------------------------------------ S10 ANSWER
class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        dm = make_dish_membrane(cx=0.75, y_top=2.05, y_bot=-1.90)
        lbl_a_val = T("brightness: 10", size=24, color=ORANGE, weight=BOLD).next_to(dm.band_a, UP, buff=0.18)
        lbl_b_val = T("brightness: 30", size=24, color=ORANGE, weight=BOLD).next_to(dm.band_b, UP, buff=0.18)
        self.add(badge, tag, dm.mem, dm.div, dm.smear_a, dm.smear_b, dm.markers, dm.lbl_a, dm.lbl_b,
                 dm.band_a, dm.band_b, lbl_a_val, lbl_b_val)

        # Dish B lower band highlights
        self.at("dish B")
        hi_ring = SurroundingRectangle(dm.band_b[2], color=GOLD, stroke_width=4.0, buff=0.12, corner_radius=0.12)
        self.play(Create(hi_ring), run_time=0.5)
        self.play(hi_ring.animate.scale(1.08), rate_func=there_and_back, run_time=0.35)

        # Downward BLUE arrow along marker lane showing 'shorter moves farther'
        self.at("shorter strands")
        arrow_x = dm.markers.rail_box.get_left()[0] - 1.18
        down_arr = Arrow([arrow_x, dm.y_top - 0.35, 0], [arrow_x, dm.y_bot + 0.35, 0],
                         color=SIZE_BLUE, stroke_width=5.0, buff=0.05)
        shorter_lbl = T("shorter moves\nfarther", size=24, color=SIZE_BLUE, weight=BOLD, line_spacing=0.85).next_to(
            dm.markers.rail_box, DOWN, buff=0.22
        )
        self.play(GrowArrow(down_arr), FadeIn(shorter_lbl), run_time=0.95)

        # Horizontal alignment line linking Dish B's lower band to the shorter marker zone
        self.at("lower band")
        align_b = DashedLine([dm.band_b[2].get_left()[0] - 0.08, dm.y_b, 0],
                             [dm.markers.rail_box.get_right()[0] + 0.04, dm.y_b, 0],
                             color=SIZE_BLUE, stroke_width=3.2, dash_length=0.10)
        tracker_dot = Dot([arrow_x, dm.y_top - 0.45, 0], radius=0.11, color=GOLD)
        self.play(
            Create(align_b),
            tracker_dot.animate.move_to([arrow_x, dm.y_b, 0]),
            run_time=1.35,
            rate_func=smooth,
        )

        # Equal loading note lands as spoken before the division builds
        eq_x = 5.12
        self.at("equal loading")
        eq_note = T("(equal loading)", size=24, color=TEXT).move_to([eq_x, 0.95, 0])
        self.play(FadeIn(eq_note, shift=UP * 0.10), run_time=0.55)

        # Arithmetic on the right builds as spoken
        self.at("30 divided")
        eq1 = M("30 ÷ 10", size=30, color=TEXT).next_to(eq_note, DOWN, buff=0.30)
        self.play(FadeIn(eq1, shift=UP * 0.12), run_time=0.55)

        self.at("three times more")
        eq2 = M("= 3× more RNA", size=26, color=GOLD).next_to(eq1, DOWN, buff=0.28)
        self.play(FadeIn(eq2, shift=UP * 0.12), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ S11 LOADING CONTROL
class S11GradLoading(SpokenScene):
    def construct(self):
        # Start on College, hop to Graduate on "what could fool"
        badge = level_badge(2)
        tag = scope_tag("schematic")
        dm = make_dish_membrane(cx=-0.20, y_top=2.25, y_bot=-2.45, lane_w=1.80, gap=0.45)
        # Keep target bands in upper portion so reprobe strip fits cleanly below divider
        y_a = 1.45
        y_b = 0.55
        band_a = make_band_glow([dm.x_a, y_a, 0], dm.band_w, 0.26, intensity=0.42)
        band_b = make_band_glow([dm.x_b, y_b, 0], dm.band_w, 0.26, intensity=1.10)
        lbl_a = T("target: 10", size=24, color=ORANGE, weight=BOLD).next_to(band_a, UP, buff=0.12)
        lbl_b = T("target: 30", size=24, color=ORANGE, weight=BOLD).next_to(band_b, UP, buff=0.12)
        jump_chip = chip("3× more", color=GOLD, size=24, pad=0.12).move_to([3.95, 2.00, 0])

        self.add(badge, tag, dm.mem, dm.div, dm.lbl_a, dm.lbl_b, band_a, band_b, lbl_a, lbl_b, jump_chip)

        self.at("what could fool")
        hop_badge(self, badge, 3)

        # Divider separates upper target scale from lower reprobe loading-control strip
        self.at("probe again")
        div_y = -0.35
        reprobe_div = DashedLine([dm.mem.get_left()[0] + 0.1, div_y, 0],
                                 [dm.mem.get_right()[0] - 0.1, div_y, 0],
                                 color=PURPLE, stroke_width=2.8, dash_length=0.14)
        reprobe_lbl = T("reprobe: loading control", size=22, color=PURPLE, weight=BOLD).next_to(
            reprobe_div, DOWN, buff=0.10
        )
        self.play(Create(reprobe_div), FadeIn(reprobe_lbl), run_time=0.75)

        # PURPLE loading control bands light equally first (10 and 10)
        self.at("loading control")
        ctrl_y = -1.55
        ctrl_b_val = ValueTracker(10.0)
        ctrl_a = make_band_glow([dm.x_a, ctrl_y, 0], dm.band_w, 0.26, intensity=0.45, core_color=PURPLE, teal_core=False)
        ctrl_b = always_redraw(lambda: make_band_glow(
            [dm.x_b, ctrl_y, 0], dm.band_w, 0.26,
            intensity=0.45 + 0.65 * (ctrl_b_val.get_value() - 10.0) / 20.0,
            core_color=PURPLE, teal_core=False,
        ))
        clbl_a = T("control: 10", size=24, color=PURPLE, weight=BOLD).next_to(ctrl_a, DOWN, buff=0.14)
        clbl_b = always_redraw(lambda: T(
            f"control: {ctrl_b_val.get_value():.0f}", size=24, color=PURPLE, weight=BOLD
        ).next_to([dm.x_b, ctrl_y - 0.18, 0], DOWN, buff=0.14))
        self.play(FadeIn(ctrl_a), FadeIn(ctrl_b), FadeIn(clbl_a), FadeIn(clbl_b), run_time=0.8)

        # Now Dish B's control ramps 10 -> 30 with a RED dashed warning ring
        self.at("if dish B's control")
        self.play(ctrl_b_val.animate.set_value(30.0), run_time=2.2, rate_func=smooth)
        warn_ring = DashedVMobject(
            RoundedRectangle(corner_radius=0.14, width=dm.band_w + 0.30, height=0.62,
                             stroke_color=RED, stroke_width=3.2).move_to([dm.x_b, ctrl_y, 0]),
            num_dashes=18,
        )
        self.play(Create(warn_ring), run_time=0.55)

        # Readout box headed 'target ÷ control'
        self.at("both target to control")
        rbox = RoundedRectangle(corner_radius=0.14, width=3.55, height=1.85,
                                stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.92)
        rbox.move_to([4.15, -0.35, 0])
        rtitle = T("target ÷ control", size=24, color=GOLD, weight=BOLD).next_to(rbox.get_top(), DOWN, buff=0.18)
        eq_a = M("A: 10 ÷ 10 = 1", size=26, color=TEXT).next_to(rtitle, DOWN, buff=0.26)
        eq_b = M("B: 30 ÷ 30 = 1", size=26, color=TEXT).next_to(eq_a, DOWN, buff=0.20)
        self.play(FadeIn(rbox), FadeIn(rtitle), FadeIn(eq_a), FadeIn(eq_b), run_time=0.95)

        # The 3x jump vanishes
        self.at("the jump vanishes")
        self.play(FadeOut(jump_chip, scale=0.85), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S12 LIMITS
class S12GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        # ---- Beat 1: Positive control & blank sample ----
        lane_w, lane_h = 2.05, 3.6
        lx, rx, cy = -1.25, 1.55, -0.15
        known_lane = RoundedRectangle(corner_radius=0.14, width=lane_w, height=lane_h,
                                      stroke_color=GREY, stroke_width=3.0, fill_color="#171b26", fill_opacity=0.92).move_to([lx, cy, 0])
        blank_lane = RoundedRectangle(corner_radius=0.14, width=lane_w, height=lane_h,
                                      stroke_color=GREY, stroke_width=3.0, fill_color="#171b26", fill_opacity=0.92).move_to([rx, cy, 0])
        known_lbl = T("known target", size=26, color=TEXT, weight=BOLD).next_to(known_lane, UP, buff=0.18)
        blank_lbl = T("blank sample", size=26, color=TEXT, weight=BOLD).next_to(blank_lane, UP, buff=0.18)

        pos_band = make_band_glow([lx, cy, 0], 1.45, 0.28, intensity=1.05)
        exp_lbl = T("expected", size=24, color=ORANGE, weight=BOLD).next_to(known_lane, DOWN, buff=0.20)
        self.add(known_lane, blank_lane, known_lbl, blank_lbl, pos_band, exp_lbl)
        self.play(pos_band.animate.scale(1.06), rate_func=there_and_back, run_time=0.55)

        self.at("if it stays dark")
        fail_outline = DashedVMobject(
            RoundedRectangle(corner_radius=0.08, width=1.55, height=0.40,
                             stroke_color=RED, stroke_width=3.2).move_to([lx, cy, 0]),
            num_dashes=16,
        )
        self.play(FadeOut(pos_band), FadeOut(exp_lbl), Create(fail_outline), run_time=0.75)

        self.at("blank sample")
        untrusted = T("untrusted", size=26, color=RED, weight=BOLD).next_to(blank_lane, DOWN, buff=0.20)
        self.play(blank_lane.animate.set_fill(opacity=0.45), blank_lbl.animate.set_opacity(0.65), FadeIn(untrusted), run_time=0.75)

        # ---- Beat 2: Computed saturating detector plot ----
        self.at("even then")
        beat1 = VGroup(known_lane, blank_lane, known_lbl, blank_lbl, fail_outline, untrusted)
        self.play(FadeOut(beat1, shift=LEFT * 0.8), run_time=0.55)

        tag = scope_tag("schematic")
        P = Plot(box=(-2.9, 5.2, -2.15, 2.35), xr=(0, 10), yr=(0, 1.18),
                 xticks=[0, 2, 4, 6, 8, 10], yticks=[(0, "0"), (0.5, "0.5"), (1.0, "1.0")],
                 xlabel="amount", ylabel="brightness", color=TEXT, size=22, label_size=26)

        # GREEN linear zone shading (x = 0..3.0, capped strictly at y = 1.0 ceiling)
        gz_p0 = P.pt(0, 0)
        gz_p1 = P.pt(3.0, 1.0)
        green_zone = Rectangle(width=gz_p1[0] - gz_p0[0], height=gz_p1[1] - gz_p0[1],
                               stroke_width=0, fill_color=GREEN, fill_opacity=0.14)
        green_zone.move_to([(gz_p0[0] + gz_p1[0]) / 2, (gz_p0[1] + gz_p1[1]) / 2, 0])
        green_zone.layout_ok = True
        green_lbl = T("tracks amount", size=22, color=GREEN, weight=BOLD).move_to(P.pt(1.5, 0.88))

        # RED ceiling line ('maxed out')
        ceil_line = P.hline(1.0, label="maxed out", color=RED, size=24, dashed=True)
        ceil_line[1].shift(UP * 0.14)

        # Piecewise-smooth C1 saturation curve: straight linear [0,3], smooth knee (3,7), flat plateau [7,10] at 1.0
        def resp_fn(x):
            if x <= 3.0:
                return 0.2 * x
            if x >= 7.0:
                return 1.0
            u = (x - 3.0) / 4.0
            return float(1.0 - 0.4 * (1.0 - u) ** 2)

        tx = ValueTracker(0.05)
        live = P.live_curve(resp_fn, tx, color=ORANGE, width=6)

        self.play(Create(P), FadeIn(tag), FadeIn(green_zone), FadeIn(green_lbl), Create(ceil_line), run_time=0.75)
        self.add(live)
        self.play(tx.animate.set_value(9.9), run_time=2.8, rate_func=linear)

        # Two dots in GREEN straight zone (clearly different brightness)
        self.at("tracks amount")
        d1 = Dot(P.pt(1.0, resp_fn(1.0)), radius=0.11, color=GREEN, stroke_color=TEXT, stroke_width=2.0)
        d2 = Dot(P.pt(2.5, resp_fn(2.5)), radius=0.11, color=GREEN, stroke_color=TEXT, stroke_width=2.0)
        self.play(FadeIn(d1), FadeIn(d2), run_time=0.45)

        # Two dots sitting squarely on the flat RED 1.0 ceiling plateau (identical brightness)
        self.at("signal flattens")
        d3 = Dot(P.pt(7.4, resp_fn(7.4)), radius=0.11, color=RED, stroke_color=TEXT, stroke_width=2.0)
        d4 = Dot(P.pt(9.3, resp_fn(9.3)), radius=0.11, color=RED, stroke_color=TEXT, stroke_width=2.0)
        self.play(FadeIn(d3), FadeIn(d4), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S13 ENABLED
class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        # Glowing membrane at left
        mem = make_gel_shell(cx=-4.0, y_top=0.65, y_bot=-2.50, w=3.35, compact_labels=True)
        mem.slab.set_stroke(TEXT, 2.5)
        s_dna = make_smear_bars(mem.left_x, mem.y_top - 0.55, mem.y_bot + 0.30, 0.96, seed=17, n=14, base_opacity=0.28)
        s_rna = make_smear_bars(mem.right_x, mem.y_top - 0.55, mem.y_bot + 0.30, 0.90, seed=18, n=14, base_opacity=0.28)
        b_dna = make_band_glow([mem.left_x, -0.65, 0], 0.88, 0.20, intensity=1.0)
        b_rna = make_band_glow([mem.right_x, -1.05, 0], 0.84, 0.20, intensity=1.0)
        self.add(mem, s_dna, s_rna, b_dna, b_rna)

        origin_pt = mem.slab.get_right()

        # Clause 1: tumor-suppressor genes (normal 2 bands, tumor 1 band + missing dashed)
        self.at("tumor suppressor")
        y1 = 1.65
        t_box = RoundedRectangle(corner_radius=0.08, width=2.20, height=1.25, stroke_color=GREY, stroke_width=2.2,
                                 fill_color="#171b26", fill_opacity=0.92).move_to([0.90, y1, 0])
        lx_t, rx_t = 0.38, 1.42
        tn1 = Line([lx_t - 0.26, y1 + 0.26, 0], [lx_t + 0.26, y1 + 0.26, 0], color=ORANGE, stroke_width=5.5)
        tn2 = Line([lx_t - 0.26, y1 - 0.22, 0], [lx_t + 0.26, y1 - 0.22, 0], color=ORANGE, stroke_width=5.5)
        tt1 = Line([rx_t - 0.26, y1 + 0.26, 0], [rx_t + 0.26, y1 + 0.26, 0], color=ORANGE, stroke_width=5.5)
        ttm = DashedLine([rx_t - 0.26, y1 - 0.22, 0], [rx_t + 0.26, y1 - 0.22, 0], color=RED, stroke_width=3.0, dash_length=0.08)
        ln = T("normal", size=22, color=GREY).next_to([lx_t, t_box.get_top()[1], 0], UP, buff=0.10)
        lt = T("tumor", size=22, color=GREY).next_to([rx_t, t_box.get_top()[1], 0], UP, buff=0.10)
        tag1 = T("tumor-suppressor\ngenes", size=26, color=TEXT, weight=BOLD, line_spacing=0.85).next_to(t_box, RIGHT, buff=0.36)
        c1 = Arrow(origin_pt + UP * 0.85, t_box.get_left(), buff=0.14, color=GREY, stroke_width=2.5, max_tip_length_to_length_ratio=0.12)
        self.play(Create(c1), FadeIn(VGroup(t_box, tn1, tn2, tt1, ttm, ln, lt, tag1), shift=RIGHT * 0.15), run_time=0.8)

        # Clause 2: oxygen sensing (glowing RNA band + O2 tag, clear spacing & bottom padding)
        self.at("oxygen")
        y2 = -0.35
        o_band = make_band_glow([0.28, y2, 0], 1.15, 0.24, intensity=1.0)
        o2_txt = T("O₂", size=26, color=SIZE_BLUE, weight=BOLD)
        o2_pill = RoundedRectangle(
            corner_radius=0.18,
            width=o2_txt.width + 0.36,
            height=o2_txt.height + 0.30,
            stroke_color=SIZE_BLUE,
            stroke_width=2.4,
            fill_color=SIZE_BLUE,
            fill_opacity=0.16,
        )
        o2_txt.move_to(o2_pill.get_center() + UP * 0.02)
        o2_tag = VGroup(o2_pill, o2_txt).next_to(o_band, RIGHT, buff=0.30)
        tag2 = T("oxygen sensing", size=26, color=TEXT, weight=BOLD).next_to(o2_tag, RIGHT, buff=0.34)
        c2 = Arrow(origin_pt, o_band.get_left() + LEFT * 0.08, buff=0.14, color=GREY, stroke_width=2.5, max_tip_length_to_length_ratio=0.12)
        self.play(Create(c2), FadeIn(VGroup(o_band, o2_tag, tag2), shift=RIGHT * 0.15), run_time=0.75)

        # Clause 3: western blots (pale WHITE protein blob bound by Y-shaped antibody on membrane bar)
        self.at("western blots")
        y3 = -2.25
        m_bar = Line([-0.05, y3 - 0.34, 0], [1.45, y3 - 0.34, 0], color=GREY, stroke_width=4.0)
        prot = Ellipse(width=0.68, height=0.44, color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.88).move_to([0.70, y3 - 0.05, 0])
        # Y-shaped antibody resting on top of the protein blob
        ab = VGroup(
            Line([0.70, y3 + 0.17, 0], [0.70, y3 + 0.42, 0], color=GOLD, stroke_width=3.5),
            Line([0.70, y3 + 0.42, 0], [0.46, y3 + 0.68, 0], color=GOLD, stroke_width=3.5),
            Line([0.70, y3 + 0.42, 0], [0.94, y3 + 0.68, 0], color=GOLD, stroke_width=3.5),
        )
        tag3 = T("western blots", size=26, color=TEXT, weight=BOLD).next_to(m_bar, RIGHT, buff=0.36).set_y(y3)
        c3 = Arrow(origin_pt + DOWN * 0.95, m_bar.get_left() + UP * 0.15, buff=0.14, color=GREY, stroke_width=2.5, max_tip_length_to_length_ratio=0.12)
        self.play(Create(c3), FadeIn(VGroup(m_bar, prot, ab, tag3), shift=RIGHT * 0.15), run_time=0.8)

        self.finish()


# ------------------------------------------------------------------ S14 CLOSE
class S14Close(SpokenScene):
    def construct(self):
        # Start with corner badge at Graduate and crowded GREY smear on the right
        badge = level_badge(3)
        smear = make_smear_bars(4.05, 2.25, -2.25, 2.35, seed=17, n=32, color=GREY, base_opacity=0.68)
        self.add(badge, smear)

        # Full HopLadder at frame left (here = 3 = Graduate)
        lad = HopLadder(
            [{"level": "Grade 7"}, {"level": "High school"}, {"level": "College"}, {"level": "Graduate"}],
            here=3, x=-5.65, y_bottom=-2.25, spacing=1.28, text_w=6.85, hex_h=0.62,
            level_size=22, title_size=24, note_size=22,
        )

        # Grow corner badge into full HopLadder as first rung fills
        self.at("southern")
        r0 = lad.fill(0, "Sort by length, light one match")
        self.play(ReplacementTransform(badge, lad), FadeIn(r0, shift=RIGHT * 0.15), run_time=0.75)

        self.at("northern")
        r1 = lad.fill(1, "Gel, membrane, and matching probe")
        self.play(FadeIn(r1, shift=RIGHT * 0.15), run_time=0.6)

        self.at("sort")
        r2 = lad.fill(2, "Position gives size; brightness gives amount")
        self.play(FadeIn(r2, shift=RIGHT * 0.15), run_time=0.6)

        self.at("by")
        r3 = lad.fill(3, "Controls tell if brightness is real")
        lit_band = make_band_glow([4.05, -0.35, 0], 2.05, 0.34, intensity=1.15, core_color=ORANGE, teal_core=True)
        self.play(
            FadeIn(r3, shift=RIGHT * 0.15),
            smear.animate.set_opacity(0.18),
            FadeIn(lit_band),
            run_time=0.95,
        )
        self.finish()


# ------------------------------------------------------------------ S15 END
class S15End(EndCard):
    LINE = "Southern and northern blots sort strands by size, then light up one matching sequence."
