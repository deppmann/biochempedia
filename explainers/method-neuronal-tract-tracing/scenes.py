# =============================================================================
# PLAN: "Neuronal Tract Tracing, From Delivery Traffic to Controls"
# =============================================================================
# COLOUR MAP (one colour per concept, distinct across the whole film):
#   UNLABELED (GREY)  #8B93A1  Unlabeled neurons, axons, vesicles, schematic structures
#   TISSUE_FILL       #161B26  Dark tissue slab background
#   TISSUE_STROKE     #4A556A  Subtle tissue border and region pod outlines
#   TRACER_GOLD (GOLD)#D4A843  Generic / two-way tracer, observed post-transport label, badge highlight
#   ANTERO (CYAN)     #58C4DD  Forward (anterograde) tracer and transport (cell body -> terminals)
#   RETRO (AMBER)     #F28C28  Backward (retrograde) tracer and transport (terminals -> cell body)
#   PROJ_GREEN (GREEN)#83C167  Inferred projection arrows ONLY (A->B, B->C); never used in controls
#   WARN_RED (RED)    #FC6255  Control failure / warning outline
#   VIRUS_MAG (MAG)   #E066FF  Modified rabies virus, starter cell, and direct 1-hop inputs
#   TEXT              #E8EAF0  All primary labels (full opacity, never grey)
#   CHECK_WHITE       #FFFFFF  White check marks on passing controls
#
# CARRIED WORLD:
#   A schematic cross-section of brain tissue (x: -5.9..5.9, y: -2.65..1.45)
#   with three region pods: Region A (left, x=-4.0), Region B (center, x=0.0),
#   Region C (right, x=4.0), connected by dense tangled axon bundles spanning
#   A-B and B-C. The top-left box (x: -6.3..-3.6, y: 1.7..3.5) is reserved for
#   the level badge; the top-right corner is kept empty for the Hex encode mark.
#
# SCENE-BY-SCENE MOTION (what changes on screen and what drives it):
#   s00_g7_hook       Gray vesicles travel along parametric curved axon paths across tangled bundles;
#                     GOLD '?' chip appears over the bundle when the question is asked.
#   s01_title         Standard TitleCard (LESSON="Methods Library").
#   s02_g7_analogy    GOLD tracer dots enter Region A cell bodies; bidirectional cargo packets run along
#                     a highlighted axon; tissue morphs into a 3-hub road grid with rolling tagged/untagged
#                     trucks, then morphs back to individually labeled neurons.
#   s03_hs_anterograde Badge hops Grade 7->High school. Signal pulse runs A->B along hero neuron. Pipette
#                     releases expanding CYAN pool in A; CYAN packets ride forward to brighten B terminals.
#   s04_hs_retrograde Faint gray return packets run B->A; pipette releases expanding AMBER pool in B;
#                     AMBER packets ride backward to brighten distant Region A cell bodies.
#   s05_hs_uses       Tissue shrinks to top-center; three schematic icons appear and animate in turn
#                     (brain pathway trace, growing culture-dish axon, regrowing cut nerve fibers).
#   s06_col_readout   Badge hops High school->College. GOLD two-way packets run both ways from B; motion
#                     freezes as a thin slice slides out into a stationary microscope section; two sequential
#                     zoom insets magnify round cell bodies ("inputs") then branching terminals ("outputs").
#   s07_col_predict   Pipette injects GOLD pool into B, then cuts to stationary post-transport microscope
#                     section; GOLD cell bodies appear in A and GOLD terminals appear in C; question card.
#   s08_pause         PredictPause holding the stationary post-transport section and question for 4.5 s.
#   s09_col_answer    Question clears; dashed AMBER backward arrow (B->A) and dashed CYAN forward arrow
#                     (B->C) draw, followed by two separate solid GREEN projection arrows with gap in B.
#   s10_grad_controls Badge hops College->Graduate. Four sequential checks swap cleanly (no GREEN used):
#                     (1) B spill, (2) no-tracer background haze, (3) known pathway, (4) uneven uptake.
#   s11_grad_synapses Bulk GOLD axons light up and fade; zoom into B starter cell (MAGENTA + spread protein);
#                     MAGENTA virus crosses one synapse backward into 2 direct A inputs and stops before upstream cell.
#   s12_grad_enabled  Three separate schematic icons animate in turn: birdsong circuits, cranial motor neuron
#                     origins, and alternating cortical eye stripes.
#   s13_close         Corner badge expands into full HopLadder at left (here=3); calm bulk-label result +
#                     separate GREEN projection arrows at right; four rung titles fill in on cues.
#   s14_end           Standard EndCard with the take-home line.
# =============================================================================

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# Film-specific palette constants
UNLABELED = "#9AA3B2"
UNLABELED_DIM = "#697385"
TISSUE_FILL = "#171D29"
TISSUE_STROKE = "#4A556A"
TRACER_GOLD = GOLD          # #D4A843
ANTERO = "#58C4DD"          # cyan / blue
RETRO = "#F28C28"           # amber / orange
PROJ_GREEN = "#83C167"      # green (ONLY for inferred projection arrows)
WARN_RED = "#FC6255"        # red warning outlines
VIRUS_MAG = "#E066FF"       # magenta rabies virus
CHECK_WHITE = "#FFFFFF"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]

# Shared tissue geometry constants (kept clear of top-left badge y>=1.7 and bottom band y<=-2.7)
TISSUE_CX = 0.0
TISSUE_CY = -0.60
TISSUE_W = 11.7
TISSUE_H = 4.05
REG_X = {"A": -4.05, "B": 0.0, "C": 4.05}
REG_Y = -0.60
REG_W = 2.75
REG_H = 3.15


def _eval_cubic(p0, p1, p2, p3, t):
    u = 1.0 - t
    return (u ** 3) * p0 + 3 * (u ** 2) * t * p1 + 3 * u * (t ** 2) * p2 + (t ** 3) * p3


def _make_bezier_path(p0, p1, p2, p3, n=28, color=UNLABELED_DIM, stroke_width=2.8, opacity=0.85):
    pts = [_eval_cubic(np.array(p0), np.array(p1), np.array(p2), np.array(p3), t) for t in np.linspace(0, 1, n)]
    c = VMobject(color=color, stroke_width=stroke_width, stroke_opacity=opacity)
    c.set_points_smoothly(pts)
    c._bez = (np.array(p0), np.array(p1), np.array(p2), np.array(p3))
    return c


def _make_branches(tip_pt, direction=1.0, color=UNLABELED, stroke_width=2.8, scale=1.0):
    """Fine branching axonal terminals fanning out from tip_pt."""
    tip = np.array(tip_pt, dtype=float)
    d = direction
    specs = [
        [(0.0, 0.0), (0.32 * d, 0.24), (0.58 * d, 0.42)],
        [(0.32 * d, 0.24), (0.55 * d, 0.14)],
        [(0.0, 0.0), (0.36 * d, 0.0), (0.64 * d, 0.06)],
        [(0.0, 0.0), (0.32 * d, -0.24), (0.56 * d, -0.40)],
        [(0.32 * d, -0.24), (0.54 * d, -0.14)],
    ]
    g = VGroup()
    for seg in specs:
        pts = [tip + scale * np.array([dx, dy, 0.0]) for dx, dy in seg]
        m = VMobject(color=color, stroke_width=stroke_width)
        m.set_points_smoothly(pts)
        g.add(m)
    for dx, dy in [(0.58 * d, 0.42), (0.55 * d, 0.14), (0.64 * d, 0.06), (0.56 * d, -0.40), (0.54 * d, -0.14)]:
        g.add(Dot(tip + scale * np.array([dx, dy, 0.0]), radius=0.058 * scale, color=color))
    return g


def _make_label_pill(text, size=24, color=TEXT, bg=TISSUE_FILL, pad=0.10, stroke_color=None, stroke_width=1.6):
    """Crisp text with dark backing pill so fibers behind it never cut through letters."""
    t = T(text, size=size, color=color)
    rect = RoundedRectangle(
        corner_radius=0.08,
        width=t.width + 2 * pad,
        height=t.height + 2 * pad,
        fill_color=bg,
        fill_opacity=0.96,
        stroke_color=stroke_color or bg,
        stroke_width=stroke_width if stroke_color else 0,
    )
    g = VGroup(rect, t.move_to(rect))
    g.label = t
    g.bg_rect = rect
    return g


def _make_pipette(tip_pt, angle=-0.55, length=1.65, color=ANTERO):
    """Simple schematic glass pipette pointing down toward tip_pt."""
    tip = np.array(tip_pt, dtype=float)
    d = np.array([-np.sin(angle), np.cos(angle), 0.0])
    n = np.array([d[1], -d[0], 0.0])
    p_tip = tip
    p_mid_l = tip + d * 0.65 + n * 0.075
    p_mid_r = tip + d * 0.65 - n * 0.075
    p_top_l = tip + d * length + n * 0.13
    p_top_r = tip + d * length - n * 0.13
    body = Polygon(p_tip, p_mid_l, p_top_l, p_top_r, p_mid_r,
                   stroke_color=TEXT, stroke_width=2.5, fill_color=color, fill_opacity=0.25)
    liquid = Polygon(p_tip, tip + d * 0.45 + n * 0.055, tip + d * 0.45 - n * 0.055,
                     stroke_width=0, fill_color=color, fill_opacity=0.9)
    g = VGroup(body, liquid)
    g.layout_ok = True
    return g


def _make_checkmark(center, size=0.45, color=CHECK_WHITE):
    c = np.array(center, dtype=float)
    pts = [c + np.array([-0.42, 0.02, 0]) * size,
           c + np.array([-0.10, -0.32, 0]) * size,
           c + np.array([0.46, 0.36, 0]) * size]
    m = VMobject(color=color, stroke_width=6.0)
    m.set_points_as_corners(pts)
    m.set_cap_style(CapStyleType.ROUND)
    m.joint_type = LineJointType.ROUND
    return m


# -----------------------------------------------------------------------------
# Level badge helper (exact spec: x -6.3..-3.6, y 1.7..3.5, ~1.6 units tall)
# -----------------------------------------------------------------------------
def level_badge(level_index):
    """Mini HopLadder badge at top-left with Hex on current rung and level name in GOLD size 32."""
    x = -6.02
    half = 0.20
    y0 = 1.88
    spacing = 0.36
    rung_ys = [y0 + i * spacing for i in range(4)]
    rail_bot = y0 - 0.14
    rail_top = rung_ys[3] + 0.42

    rails = VGroup(*[
        Line([x + s * half, rail_bot, 0], [x + s * half, rail_top, 0], color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, ry, 0], [x + half, ry, 0], color=TEXT, stroke_width=4.0)
        for ry in rung_ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line([x - half * 0.85, rung_ys[level_index], 0],
                     [x + half * 0.85, rung_ys[level_index], 0],
                     color=TRACER_GOLD, stroke_width=4.8)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hexm = hex_mascot(0.32)
    hexm.move_to([x, rung_ys[level_index] + hexm.height / 2 + 0.02, 0])
    hexm.layout_ok = True

    name = T(LEVEL_NAMES[level_index], size=32, color=TRACER_GOLD, weight=BOLD)
    name.move_to([x + half + 0.20, (rail_bot + rail_top) / 2, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_rung, hexm, name)
    g.rails = rails
    g.rungs = rungs
    g.gold_rung = gold_rung
    g.hex = hexm
    g.level_name = name
    g.rung_ys = rung_ys
    g.lx = x
    g.half = half
    g.name_anchor = np.array([x + half + 0.20, (rail_bot + rail_top) / 2, 0])
    g.level_index = level_index
    return g


def animate_badge_hop(scene, badge, new_index, run_time=0.6):
    """Hex hops up one rung in a short arc, gold moves up, and level name swaps."""
    target_y = badge.rung_ys[new_index]
    hex_target = np.array([badge.lx, target_y + badge.hex.height / 2 + 0.02, 0])
    new_name = T(LEVEL_NAMES[new_index], size=32, color=TRACER_GOLD, weight=BOLD)
    new_name.move_to(badge.name_anchor, aligned_edge=LEFT)
    old_name = badge.level_name
    scene.play(
        badge.hex.animate(path_arc=-1.1).move_to(hex_target),
        badge.gold_rung.animate.move_to([badge.lx, target_y, 0]),
        swap(old_name, new_name, run_time=run_time),
        run_time=run_time,
    )
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)
    badge.level_name = new_name
    badge.level_index = new_index


# -----------------------------------------------------------------------------
# Carried schematic brain tissue builder (Regions A, B, C + tangled bundles)
# -----------------------------------------------------------------------------
def build_tissue(seed=7, show_labels=True):
    rng = np.random.default_rng(seed)

    slab = RoundedRectangle(
        corner_radius=0.35, width=TISSUE_W, height=TISSUE_H,
        stroke_color=TISSUE_STROKE, stroke_width=3.2,
        fill_color=TISSUE_FILL, fill_opacity=0.98,
    ).move_to([TISSUE_CX, TISSUE_CY, 0])

    pods = VGroup()
    labels = VGroup()
    for name in ("A", "B", "C"):
        cx = REG_X[name]
        pod = RoundedRectangle(
            corner_radius=0.28, width=REG_W, height=REG_H,
            stroke_color=TISSUE_STROKE, stroke_width=2.4,
            fill_color="#1F2738", fill_opacity=0.92,
        ).move_to([cx, REG_Y, 0])
        pods.add(pod)
        if show_labels:
            lab = T(f"Region {name}", size=26, color=TEXT, weight=BOLD)
            lab.move_to([cx, REG_Y + REG_H / 2 - 0.30, 0])
            labels.add(lab)

    # Dense tangled bundles connecting A-B and B-C
    bundle_ab = VGroup()
    bundle_bc = VGroup()
    ab_paths = []
    bc_paths = []
    for k in range(15):
        ya = REG_Y - 1.12 + (k / 14.0) * 2.02 + rng.uniform(-0.07, 0.07)
        yb = REG_Y - 1.12 + ((k + rng.integers(-2, 3)) % 15) / 14.0 * 2.02
        y1 = ya + rng.uniform(-0.45, 0.45)
        y2 = yb + rng.uniform(-0.45, 0.45)
        p0 = (REG_X["A"] + 0.90, ya, 0.0)
        p1 = (-2.50 + rng.uniform(-0.15, 0.15), y1, 0.0)
        p2 = (-1.55 + rng.uniform(-0.15, 0.15), y2, 0.0)
        p3 = (REG_X["B"] - 0.90, yb, 0.0)
        c = _make_bezier_path(p0, p1, p2, p3, color=UNLABELED_DIM, stroke_width=rng.uniform(2.2, 3.2), opacity=0.80)
        c.layout_ok = True
        bundle_ab.add(c)
        ab_paths.append(c._bez)

    for k in range(15):
        yb = REG_Y - 1.12 + (k / 14.0) * 2.02 + rng.uniform(-0.07, 0.07)
        yc = REG_Y - 1.12 + ((k + rng.integers(-2, 3)) % 15) / 14.0 * 2.02
        y1 = yb + rng.uniform(-0.45, 0.45)
        y2 = yc + rng.uniform(-0.45, 0.45)
        p0 = (REG_X["B"] + 0.90, yb, 0.0)
        p1 = (1.55 + rng.uniform(-0.15, 0.15), y1, 0.0)
        p2 = (2.50 + rng.uniform(-0.15, 0.15), y2, 0.0)
        p3 = (REG_X["C"] - 0.90, yc, 0.0)
        c = _make_bezier_path(p0, p1, p2, p3, color=UNLABELED_DIM, stroke_width=rng.uniform(2.2, 3.2), opacity=0.80)
        c.layout_ok = True
        bundle_bc.add(c)
        bc_paths.append(c._bez)

    cell_coords = {
        "A": [(-4.58, 0.12), (-3.95, 0.25), (-3.45, -0.15), (-4.45, -0.65),
              (-3.72, -0.82), (-4.52, -1.42), (-3.85, -1.52), (-3.32, -1.16)],
        "B": [(-0.58, 0.20), (0.05, 0.28), (0.58, 0.00), (-0.48, -0.55),
              (0.15, -0.68), (0.62, -0.84), (-0.42, -1.38), (0.35, -1.48)],
        "C": [(3.42, 0.08), (4.05, 0.22), (4.60, -0.12), (3.52, -0.62),
              (4.25, -0.78), (4.65, -1.34), (3.88, -1.50), (3.35, -1.20)],
    }
    cells = {}
    all_cells = VGroup()
    for reg, coords in cell_coords.items():
        grp = VGroup()
        for cx, cy in coords:
            dot = Circle(radius=0.18, stroke_color=UNLABELED, stroke_width=2.4,
                         fill_color="#2C3548", fill_opacity=1.0).move_to([cx, cy, 0])
            grp.add(dot)
        cells[reg] = grp
        all_cells.add(grp)

    g = VGroup(slab, pods, bundle_ab, bundle_bc, all_cells, labels)
    g.slab = slab
    g.pods = pods
    g.bundle_ab = bundle_ab
    g.bundle_bc = bundle_bc
    g.ab_paths = ab_paths
    g.bc_paths = bc_paths
    g.cells = cells
    g.labels = labels
    return g


def _make_vesicles(paths, count=14, speed=0.25, color=UNLABELED, radius=0.06, seed=11, bidirectional=True):
    rng = np.random.default_rng(seed)
    dots = VGroup()
    for i in range(count):
        bez = paths[i % len(paths)]
        t0 = rng.uniform(0.0, 1.0)
        direction = 1.0 if (not bidirectional or i % 2 == 0) else -1.0
        spd = abs(speed) * rng.uniform(0.80, 1.25)
        d = Dot(radius=radius, color=color, fill_opacity=0.9)
        d._t = t0
        d._bez = bez
        d._dir = direction
        d._spd = spd
        d.move_to(_eval_cubic(*bez, t0))

        def step(mob, dt):
            mob._t = (mob._t + mob._dir * mob._spd * dt) % 1.0
            mob.move_to(_eval_cubic(*mob._bez, mob._t))

        d.add_updater(step)
        dots.add(d)
    return dots


def build_post_transport_section(show_a_bodies=True, show_c_terminals=True, show_b_patch=True,
                                 show_labels=True, label_text="schematic, after transport",
                                 scope_pos=None):
    """Stationary schematic microscope section used in s06 (end), s07, s08_pause, s09, and s13."""
    tissue = build_tissue(seed=7, show_labels=show_labels)
    for m in (*tissue.bundle_ab, *tissue.bundle_bc):
        m.set_stroke(color="#495366", opacity=0.52, width=2.2)

    b_patch = VGroup()
    if show_b_patch:
        glow = RoundedRectangle(corner_radius=0.32, width=2.05, height=2.12,
                                stroke_color=TRACER_GOLD, stroke_width=2.8,
                                fill_color=TRACER_GOLD, fill_opacity=0.38).move_to([REG_X["B"], -0.72, 0])
        core = Ellipse(width=1.32, height=1.42, stroke_width=0,
                       fill_color=TRACER_GOLD, fill_opacity=0.62).move_to([REG_X["B"], -0.72, 0])
        b_patch.add(glow, core)

    a_bodies = VGroup()
    if show_a_bodies:
        for idx in (1, 3, 4, 6):
            pos = tissue.cells["A"][idx].get_center()
            c = Circle(radius=0.21, stroke_color=TRACER_GOLD, stroke_width=2.8,
                       fill_color=TRACER_GOLD, fill_opacity=0.95).move_to(pos)
            a_bodies.add(c)

    c_terms = VGroup()
    if show_c_terminals:
        for ty in (-0.22, -0.82, -1.32):
            br = _make_branches([3.18, ty, 0], direction=1.0, color=TRACER_GOLD, stroke_width=3.4, scale=0.90)
            c_terms.add(br)

    tag = scope_tag(label_text, size=24, color=GREY)
    if scope_pos is not None:
        tag.move_to(scope_pos)
    g = VGroup(tissue, b_patch, a_bodies, c_terms, tag)
    g.tissue = tissue
    g.b_patch = b_patch
    g.a_bodies = a_bodies
    g.c_terms = c_terms
    g.scope = tag
    return g


# =============================================================================
# S00: Hook (no level badge per TASK.md)
# =============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        tissue = build_tissue(seed=7, show_labels=True)
        tissue.scale(1.06).move_to([0.0, 0.0, 0.0])
        tag = scope_tag("schematic", size=24, color=GREY)

        ves_ab = _make_vesicles(tissue.ab_paths, count=14, speed=0.26, color=UNLABELED, radius=0.056, seed=21)
        ves_bc = _make_vesicles(tissue.bc_paths, count=14, speed=0.26, color=UNLABELED, radius=0.056, seed=22)

        self.add(tissue, tag)
        self.add(ves_ab, ves_bc)

        self.at("countless nerve fibers")
        self.play(
            tissue.bundle_ab.animate.set_stroke(color=UNLABELED, opacity=0.96),
            tissue.bundle_bc.animate.set_stroke(color=UNLABELED, opacity=0.96),
            run_time=1.0,
        )

        self.at("how can scientists tell")
        q_bg = RoundedRectangle(corner_radius=0.18, width=0.92, height=0.92,
                                stroke_color=TRACER_GOLD, stroke_width=3.5,
                                fill_color=BG, fill_opacity=0.96).move_to([-1.8, 2.75, 0])
        q_txt = T("?", size=50, color=TRACER_GOLD, weight=BOLD).move_to(q_bg)
        q_chip = VGroup(q_bg, q_txt)
        q_label = T("Which regions connect?", size=32, color=TEXT, weight=BOLD).next_to(q_chip, RIGHT, buff=0.35)
        self.play(FadeIn(q_chip, scale=0.8), FadeIn(q_label, shift=LEFT * 0.15), run_time=0.65)
        self.play(q_chip.animate.scale(1.16), rate_func=there_and_back, run_time=0.55)
        self.finish()


# =============================================================================
# S01: Title Card
# =============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Neuronal Tract Tracing, From Delivery Traffic to Controls"


# =============================================================================
# S02: Grade 7 Analogy (tissue -> tracers -> bidirectional axons -> road grid -> tissue)
# =============================================================================
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tissue = build_tissue(seed=7, show_labels=True)
        tag = scope_tag("schematic", size=24, color=GREY)
        # Keep baseline gray vesicle traffic alive on the tissue until road morph
        bg_ves_ab = _make_vesicles(tissue.ab_paths[:8], count=8, speed=0.22, color=UNLABELED, radius=0.050, seed=5)
        bg_ves_bc = _make_vesicles(tissue.bc_paths[:8], count=8, speed=0.22, color=UNLABELED, radius=0.050, seed=6)
        self.add(badge, tissue, bg_ves_ab, bg_ves_bc, tag)

        title = T("neuronal tract tracing", size=34, color=TRACER_GOLD, weight=BOLD)
        title.move_to([0.2, 2.55, 0])

        self.at("neuronal")
        self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)

        # Tracer dots beside Region A cells move inside cells and turn them GOLD
        self.at("called tracers")
        chosen_idx = [1, 3, 6]
        tracer_dots = VGroup()
        targets = []
        for idx in chosen_idx:
            cpos = tissue.cells["A"][idx].get_center()
            start = cpos + np.array([-0.52, 0.18, 0.0])
            d = Dot(start, radius=0.10, color=TRACER_GOLD)
            tracer_dots.add(d)
            targets.append(cpos)
        # Cleanly BELOW the slab (y=-2.98), zero overlap with pod border!
        tracer_lbl = T("tracer", size=28, color=TRACER_GOLD, weight=BOLD).move_to([-4.05, -3.02, 0])
        self.play(FadeIn(tracer_dots), FadeIn(tracer_lbl), run_time=0.5)
        self.play(
            *[d.animate.move_to(pos) for d, pos in zip(tracer_dots, targets)],
            run_time=1.0,
        )
        self.play(
            *[tissue.cells["A"][idx].animate.set_fill(TRACER_GOLD, opacity=0.95).set_stroke(TRACER_GOLD)
              for idx in chosen_idx],
            FadeOut(tracer_dots),
            run_time=0.6,
        )

        # Highlight one axon with bidirectional cargo packets
        self.at("long fibers called axons")
        hero_bez = (np.array([-3.72, -0.82, 0.0]),
                    np.array([-2.25, -0.15, 0.0]),
                    np.array([-1.55, -1.08, 0.0]),
                    np.array([-0.48, -0.55, 0.0]))
        hero_axon = _make_bezier_path(*hero_bez, color=TEXT, stroke_width=5.4, opacity=1.0)
        hero_axon.layout_ok = True
        # Cleanly ABOVE the slab (y=1.75), completely clear of Region A/B labels
        axon_lbl = T("axon", size=28, color=TEXT, weight=BOLD).move_to([-2.02, 1.78, 0])
        cargo_fwd = _make_vesicles([hero_bez], count=3, speed=0.45, color=TRACER_GOLD, radius=0.08, seed=3, bidirectional=False)
        cargo_bwd = _make_vesicles([hero_bez], count=3, speed=0.45, color=TEXT, radius=0.08, seed=4, bidirectional=False)
        for d in cargo_bwd:
            d._dir = -1.0
        self.play(FadeOut(tracer_lbl), Create(hero_axon), FadeIn(axon_lbl), run_time=0.6)
        self.add(cargo_fwd, cargo_bwd)

        # Morph to schematic road grid with rolling trucks
        self.at("tagging trucks on unmarked roads")
        for d in (*bg_ves_ab, *bg_ves_bc, *cargo_fwd, *cargo_bwd):
            d.clear_updaters()
        self.play(
            FadeOut(bg_ves_ab), FadeOut(bg_ves_bc),
            FadeOut(cargo_fwd), FadeOut(cargo_bwd), FadeOut(axon_lbl),
            run_time=0.35,
        )

        road_group = VGroup()
        road_bg = RoundedRectangle(corner_radius=0.3, width=11.0, height=3.8,
                                   stroke_color=TISSUE_STROKE, stroke_width=3.0,
                                   fill_color="#141820", fill_opacity=0.98).move_to([0.0, -0.60, 0])
        road_group.add(road_bg)
        hubs = VGroup()
        hub_xs = [-4.05, 0.0, 4.05]
        for hx, hname in zip(hub_xs, ("Hub A", "Hub B", "Hub C")):
            circ = Circle(radius=0.88, stroke_color=UNLABELED, stroke_width=3.2,
                          fill_color="#21293A", fill_opacity=1.0).move_to([hx, -0.60, 0])
            lbl = T(hname, size=26, color=TEXT, weight=BOLD).move_to([hx, 0.62, 0])
            hubs.add(VGroup(circ, lbl))
        lane_ys = [-0.28, -0.92]
        lanes = VGroup()
        for ly in lane_ys:
            lanes.add(Line([-3.17, ly, 0], [-0.88, ly, 0], color=UNLABELED_DIM, stroke_width=7.5))
            lanes.add(Line([0.88, ly, 0], [3.17, ly, 0], color=UNLABELED_DIM, stroke_width=7.5))
        road_group.add(lanes, hubs)

        trucks = VGroup()
        truck_specs = [
            (-2.95, -0.28, 1.0, TRACER_GOLD),
            (-1.10, -0.92, -1.0, UNLABELED),
            (1.10, -0.28, 1.0, TRACER_GOLD),
            (2.95, -0.92, -1.0, UNLABELED),
        ]
        stops = VGroup()
        for x0, y0, dr, col in truck_specs:
            tr = RoundedRectangle(corner_radius=0.06, width=0.52, height=0.28,
                                  fill_color=col, fill_opacity=1.0, stroke_color=BG, stroke_width=1.8)
            tr.move_to([x0, y0, 0])
            tr._dr = dr
            trucks.add(tr)
            if col == TRACER_GOLD:
                sx = -0.58 if x0 < 0 else 3.47
                stops.add(Dot([sx, y0, 0], radius=0.11, color=TRACER_GOLD).set_opacity(0.0))

        self.play(
            FadeOut(tissue), FadeOut(hero_axon),
            FadeIn(road_group), FadeIn(trucks), FadeIn(stops),
            run_time=0.55,
        )
        self.play(
            *[tr.animate.shift(RIGHT * tr._dr * 1.9) for tr in trucks],
            *[st.animate.set_opacity(1.0) for st in stops],
            run_time=2.2,
            rate_func=smooth,
        )

        # Return to tissue with only individual tagged neurons glowing GOLD
        self.at("see where they go")
        self.play(
            FadeOut(road_group), FadeOut(trucks), FadeOut(stops),
            FadeIn(tissue),
            run_time=0.55,
        )
        self.play(
            *[tissue.cells["A"][idx].animate.scale(1.15) for idx in chosen_idx],
            rate_func=there_and_back, run_time=0.65,
        )
        self.finish()


# =============================================================================
# S03: High school — Anterograde (badge hops 0 -> 1)
# =============================================================================
class S03HsAnterograde(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tissue = build_tissue(seed=7, show_labels=True)
        tag = scope_tag("schematic", size=24, color=GREY)
        self.add(badge, tissue, tag)

        soma_pos = tissue.cells["A"][3].get_center()
        hero_bez = (
            soma_pos + np.array([0.18, 0.0, 0.0]),
            np.array([-2.35, -0.18, 0.0]),
            np.array([-1.55, -0.68, 0.0]),
            np.array([-0.88, -0.50, 0.0]),
        )
        hero_soma = Circle(radius=0.23, stroke_color=TEXT, stroke_width=3.2,
                           fill_color="#2C3548", fill_opacity=1.0).move_to(soma_pos)
        hero_axon = _make_bezier_path(*hero_bez, color=TEXT, stroke_width=4.4, opacity=1.0)
        hero_axon.layout_ok = True
        hero_terms = _make_branches([-0.88, -0.50, 0.0], direction=1.0, color=TEXT, stroke_width=3.4, scale=0.86)
        hero_terms.layout_ok = True

        self.at("which way does")
        animate_badge_hop(self, badge, 1, run_time=0.6)

        # Cleanly BELOW the slab (y=-3.02), zero straddle on pod borders
        self.at("cell body")
        cb_lbl = T("cell body", size=26, color=TEXT, weight=BOLD).move_to([-4.05, -3.02, 0])
        self.play(FadeIn(hero_soma), FadeIn(cb_lbl), run_time=0.55)

        self.at("axon")
        ax_lbl = T("axon", size=26, color=TEXT, weight=BOLD).move_to([-2.02, -3.02, 0])
        sig_dot = Dot(_eval_cubic(*hero_bez, 0.0), radius=0.10, color=TEXT)
        self.play(Create(hero_axon), FadeIn(ax_lbl), FadeIn(sig_dot), run_time=0.5)
        self.play(MoveAlongPath(sig_dot, hero_axon), run_time=1.0, rate_func=linear)
        self.play(FadeOut(sig_dot), run_time=0.2)

        self.at("called terminals")
        tm_lbl = T("terminals", size=26, color=TEXT, weight=BOLD).move_to([0.0, -3.02, 0])
        self.play(Create(hero_terms), FadeIn(tm_lbl), run_time=0.55)

        # Pipette lowers into Region A from upper-left (clear of 'Region A' label) and releases CYAN pool
        self.at("inject a forward")
        pip = _make_pipette(soma_pos + np.array([-0.20, 0.14, 0.0]), angle=0.65, length=1.40, color=ANTERO)
        pool = Ellipse(width=1.50, height=1.30, stroke_color=ANTERO, stroke_width=2.2,
                       fill_color=ANTERO, fill_opacity=0.0).move_to(soma_pos + np.array([0.05, -0.05, 0.0]))
        pool.layout_ok = True
        self.play(FadeIn(pip, shift=DOWN * 0.4), run_time=0.55)
        self.play(pool.animate.set_fill(ANTERO, opacity=0.34), run_time=0.65)

        # Uptake starts as narrator names anterograde tracer near cell bodies (packets keep frame alive)
        self.at("anterograde")
        self.play(hero_soma.animate.set_fill(ANTERO, opacity=0.90).set_stroke(ANTERO), run_time=0.45)
        cyan_pkts = _make_vesicles([hero_bez], count=5, speed=0.55, color=ANTERO, radius=0.088, seed=31, bidirectional=False)
        self.add(cyan_pkts)

        # Axon carries CYAN label, terminals brighten, THEN 'anterograde (forward)' label appears
        self.at("carry the label to their terminals")
        self.play(
            hero_axon.animate.set_stroke(color=ANTERO, width=5.2),
            hero_terms.animate.set_color(ANTERO),
            run_time=1.0,
        )
        term_glow = Circle(radius=0.58, stroke_width=0, fill_color=ANTERO, fill_opacity=0.38).move_to([-0.55, -0.50, 0])
        head_lbl = T("anterograde (forward)", size=32, color=ANTERO, weight=BOLD).move_to([0.2, 2.55, 0])
        self.play(FadeIn(term_glow), run_time=0.35)
        self.play(FadeIn(head_lbl, shift=DOWN * 0.1), run_time=0.4)
        self.finish()


# =============================================================================
# S04: High school — Retrograde
# =============================================================================
class S04HsRetrograde(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tissue = build_tissue(seed=7, show_labels=True)
        tag = scope_tag("schematic", size=24, color=GREY)
        self.add(badge, tissue, tag)

        soma_pos = tissue.cells["A"][3].get_center()
        hero_bez = (
            soma_pos + np.array([0.18, 0.0, 0.0]),
            np.array([-2.35, -0.18, 0.0]),
            np.array([-1.55, -0.68, 0.0]),
            np.array([-0.88, -0.50, 0.0]),
        )
        hero_soma = Circle(radius=0.23, stroke_color=TEXT, stroke_width=3.2,
                           fill_color="#2C3548", fill_opacity=1.0).move_to(soma_pos)
        hero_axon = _make_bezier_path(*hero_bez, color=TEXT, stroke_width=4.2, opacity=0.95)
        hero_axon.layout_ok = True
        hero_terms = _make_branches([-0.88, -0.50, 0.0], direction=1.0, color=TEXT, stroke_width=3.2, scale=0.86)
        hero_terms.layout_ok = True
        self.add(hero_soma, hero_axon, hero_terms)

        # Faint gray return packets right-to-left (label cleanly ABOVE tissue slab!)
        self.at("recycling worn supplies")
        ret_pkts = _make_vesicles([hero_bez], count=5, speed=0.42, color=UNLABELED, radius=0.078, seed=9, bidirectional=False)
        for d in ret_pkts:
            d._dir = -1.0
        self.add(ret_pkts)
        ret_lbl = T("return transport", size=26, color=TEXT, weight=BOLD).move_to([-2.02, 1.78, 0])
        self.play(FadeIn(ret_lbl), run_time=0.5)

        # Pipette lowers into Region B and releases AMBER retrograde tracer pool
        self.at("inject a backward")
        for d in ret_pkts:
            d.clear_updaters()
        self.play(FadeOut(ret_pkts), FadeOut(ret_lbl), run_time=0.35)
        pip = _make_pipette([0.30, -0.40, 0.0], angle=-0.68, length=1.45, color=RETRO)
        pool = Ellipse(width=1.60, height=1.38, stroke_color=RETRO, stroke_width=2.2,
                       fill_color=RETRO, fill_opacity=0.0).move_to([-0.25, -0.52, 0.0])
        pool.layout_ok = True
        self.play(FadeIn(pip, shift=DOWN * 0.4), run_time=0.55)
        self.play(pool.animate.set_fill(RETRO, opacity=0.36), run_time=0.75)

        # Keep pool/uptake visually active toward the terminals while narrator finishes "target region"
        self.at("target region")
        self.play(
            pool.animate.scale(1.12).set_fill(RETRO, opacity=0.44),
            hero_terms.animate.set_color(RETRO),
            run_time=0.95,
        )

        # Terminals absorb AMBER; continuous AMBER packets ride backward right away
        self.at("absorb the dye")
        amb_pkts = _make_vesicles([hero_bez], count=5, speed=0.55, color=RETRO, radius=0.088, seed=32, bidirectional=False)
        for d in amb_pkts:
            d._dir = -1.0
        self.add(amb_pkts)
        self.play(
            hero_axon.animate.set_stroke(color=RETRO, opacity=0.78, width=4.8),
            run_time=0.9,
        )

        # Cell body lights up bright AMBER, THEN 'retrograde (backward)' label appears
        self.at("hauls it to distant cell bodies")
        soma_glow = Circle(radius=0.48, stroke_width=0, fill_color=RETRO, fill_opacity=0.38).move_to(soma_pos)
        head_lbl = T("retrograde (backward)", size=32, color=RETRO, weight=BOLD).move_to([0.2, 2.55, 0])
        self.play(
            FadeIn(soma_glow),
            hero_soma.animate.set_fill(RETRO, opacity=0.95).set_stroke(RETRO),
            run_time=0.65,
        )
        self.play(FadeIn(head_lbl, shift=DOWN * 0.1), run_time=0.4)
        self.finish()


# =============================================================================
# S05: High school — Common uses (3 small labeled schematic objects, no people)
# =============================================================================
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tissue = build_tissue(seed=7, show_labels=False)
        tag = scope_tag("schematic", size=24, color=GREY)
        self.add(badge, tissue, tag)

        # Shrink carried tissue neatly toward upper-center right of badge
        self.play(
            tissue.animate.scale(0.32).move_to([0.2, 2.55, 0]),
            run_time=0.65,
        )

        # 1. Neuroanatomist: brain pathway outline with glowing line (build centered together!)
        brain_outline = VGroup(
            Arc(radius=0.72, start_angle=PI * 0.15, angle=PI * 0.9, color=UNLABELED, stroke_width=3.4).shift(LEFT * 0.25),
            Arc(radius=0.68, start_angle=-PI * 0.05, angle=PI * 0.85, color=UNLABELED, stroke_width=3.4).shift(RIGHT * 0.28 + DOWN * 0.02),
            Line([-0.85, -0.45, 0], [0.85, -0.45, 0], color=UNLABELED, stroke_width=3.4),
        )
        pathway = VMobject(color=TRACER_GOLD, stroke_width=4.8)
        pathway.set_points_smoothly([[-0.55, -0.25, 0], [-0.1, 0.22, 0], [0.45, 0.05, 0]])
        path_dots = VGroup(Dot([-0.55, -0.25, 0], radius=0.085, color=TRACER_GOLD),
                           Dot([0.45, 0.05, 0], radius=0.085, color=TRACER_GOLD))
        obj1 = VGroup(brain_outline, pathway, path_dots).move_to([-4.05, -0.35, 0])
        lbl1 = T("neuroanatomist", size=26, color=TEXT, weight=BOLD).move_to([-4.05, -1.72, 0])

        # 2. Developmental biologist: culture dish with growing branching axon
        dish = Circle(radius=0.92, stroke_color=UNLABELED, stroke_width=3.5, fill_color="#1D2535", fill_opacity=0.98)
        soma2 = Dot([-0.42, -0.25, 0], radius=0.14, color=ANTERO)
        axon2 = VMobject(color=ANTERO, stroke_width=4.2)
        axon2.set_points_smoothly([[-0.30, -0.22, 0], [0.05, 0.0, 0], [0.35, 0.18, 0]])
        br2 = _make_branches([0.35, 0.18, 0], direction=1.0, color=ANTERO, stroke_width=3.2, scale=0.58)
        obj2 = VGroup(dish, soma2, axon2, br2).move_to([0.0, -0.35, 0])
        lbl2 = T("developmental biologist", size=24, color=TEXT, weight=BOLD).move_to([0.0, -1.72, 0])

        # 3. Injury researcher: cut nerve bundle with fibers regrowing across a gap
        left_stump = RoundedRectangle(corner_radius=0.08, width=0.88, height=0.86,
                                      stroke_color=UNLABELED, stroke_width=3.0, fill_color="#252E40", fill_opacity=1.0).move_to([-0.75, 0, 0])
        right_stump = RoundedRectangle(corner_radius=0.08, width=0.88, height=0.86,
                                       stroke_color=UNLABELED, stroke_width=3.0, fill_color="#252E40", fill_opacity=1.0).move_to([0.75, 0, 0])
        regrow = VGroup()
        for dy in (-0.22, 0.0, 0.22):
            ln = VMobject(color=RETRO, stroke_width=4.0)
            ln.set_points_smoothly([[-0.35, dy, 0], [0.0, dy + (0.06 if dy == 0 else -dy * 0.15), 0], [0.38, dy, 0]])
            regrow.add(ln)
        obj3 = VGroup(left_stump, right_stump, regrow).move_to([4.05, -0.35, 0])
        lbl3 = T("injury researcher", size=26, color=TEXT, weight=BOLD).move_to([4.05, -1.72, 0])

        self.at("neuroanatomists")
        self.play(FadeIn(brain_outline), FadeIn(lbl1), run_time=0.45)
        self.play(Create(pathway), FadeIn(path_dots), run_time=0.75)

        self.at("developmental biologists")
        self.play(FadeIn(dish), FadeIn(soma2), FadeIn(lbl2), run_time=0.45)
        self.play(Create(axon2), Create(br2), run_time=0.85)

        self.at("injury researchers")
        self.play(FadeIn(left_stump), FadeIn(right_stump), FadeIn(lbl3), run_time=0.45)
        self.play(Create(regrow), run_time=0.85)

        self.finish()


# =============================================================================
# S06: College — Two-way tracer & microscope readout (badge hops 1 -> 2)
# =============================================================================
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tissue = build_tissue(seed=7, show_labels=True)
        tag = scope_tag("schematic", size=24, color=GREY)
        self.add(badge, tissue, tag)

        self.at("a two way")
        animate_badge_hop(self, badge, 2, run_time=0.6)

        head_lbl = T("two-way tracer", size=32, color=TRACER_GOLD, weight=BOLD).move_to([0.2, 2.55, 0])
        pool = Ellipse(width=1.50, height=1.38, stroke_color=TRACER_GOLD, stroke_width=2.2,
                       fill_color=TRACER_GOLD, fill_opacity=0.40).move_to([0.0, -0.65, 0])
        pool.layout_ok = True
        pkts_l = _make_vesicles(tissue.ab_paths[:7], count=7, speed=0.45, color=TRACER_GOLD, radius=0.075, seed=41, bidirectional=False)
        for d in pkts_l:
            d._dir = -1.0
        pkts_r = _make_vesicles(tissue.bc_paths[:7], count=7, speed=0.45, color=TRACER_GOLD, radius=0.075, seed=42, bidirectional=False)
        self.play(FadeIn(head_lbl), FadeIn(pool), run_time=0.45)
        self.add(pkts_l, pkts_r)

        # After transport: motion stops and thin slice becomes stationary microscope view
        self.at("after transport")
        for d in (*pkts_l, *pkts_r):
            d.clear_updaters()
        self.play(FadeOut(pkts_l), FadeOut(pkts_r), FadeOut(pool), FadeOut(head_lbl), run_time=0.45)

        sec = build_post_transport_section(show_a_bodies=True, show_c_terminals=True, show_b_patch=True,
                                           label_text="schematic, after transport")
        sec.shift(DOWN * 0.18).scale(0.95)
        self.play(FadeOut(tissue), FadeOut(tag), FadeIn(sec, shift=UP * 0.18), run_time=0.65)

        # Microscope framing & gentle zoom while narrator explains thin slices and imaging (labels stay stationary)
        self.at("thin slices")
        scope_frame = RoundedRectangle(
            corner_radius=0.42, width=11.95, height=4.22,
            stroke_color=TRACER_GOLD, stroke_width=2.6, stroke_opacity=0.75,
            fill_opacity=0.0,
        ).move_to([TISSUE_CX, TISSUE_CY, 0])
        self.play(Create(scope_frame), sec.animate.scale(1.0 / 0.95).shift(UP * 0.18), run_time=1.6)

        self.at("under a microscope")
        scope_ring = Circle(radius=1.55, stroke_color=TEXT, stroke_width=2.2, stroke_opacity=0.35,
                            fill_opacity=0.0).move_to([0.0, -0.60, 0])
        self.play(FadeIn(scope_ring), scope_ring.animate.scale(1.18), run_time=1.1)
        self.play(FadeOut(scope_ring), FadeOut(scope_frame), run_time=0.45)

        # Subtle focus rings on A cell bodies then C terminals as narrator contrasts them
        self.at("if only cell bodies")
        a_focus = Circle(radius=1.05, stroke_color=TRACER_GOLD, stroke_width=2.8, fill_opacity=0.0).move_to([-4.02, -0.78, 0])
        c_focus = Circle(radius=1.05, stroke_color=TRACER_GOLD, stroke_width=2.8, fill_opacity=0.0).move_to([3.92, -0.78, 0])
        self.play(FadeIn(a_focus, scale=0.88), run_time=0.55)
        self.play(ReplacementTransform(a_focus, c_focus), run_time=0.85)
        self.play(FadeOut(c_focus), run_time=0.35)

        # Inset 1: round GOLD cell bodies mark inputs
        self.at("labeled round bodies mark inputs")
        in_ring = Circle(radius=0.80, stroke_color=TRACER_GOLD, stroke_width=3.8,
                         fill_color=BG, fill_opacity=0.95).move_to([-2.0, 1.55, 0])
        in_bodies = VGroup(
            Circle(radius=0.18, fill_color=TRACER_GOLD, fill_opacity=0.95, stroke_color=TRACER_GOLD).move_to([-2.26, 1.70, 0]),
            Circle(radius=0.18, fill_color=TRACER_GOLD, fill_opacity=0.95, stroke_color=TRACER_GOLD).move_to([-1.74, 1.68, 0]),
            Circle(radius=0.18, fill_color=TRACER_GOLD, fill_opacity=0.95, stroke_color=TRACER_GOLD).move_to([-2.00, 1.24, 0]),
        )
        in_lbl = T("cell bodies: inputs", size=26, color=TRACER_GOLD, weight=BOLD).move_to([-2.0, 2.72, 0])
        in_group = VGroup(in_ring, in_bodies, in_lbl)
        self.play(FadeIn(in_group, scale=0.85), run_time=0.65)

        # Close inset 1, open inset 2: branching GOLD terminals mark outputs
        self.at("labeled branching tips mark outputs")
        out_ring = Circle(radius=0.80, stroke_color=TRACER_GOLD, stroke_width=3.8,
                          fill_color=BG, fill_opacity=0.95).move_to([2.0, 1.55, 0])
        out_br = _make_branches([1.54, 1.55, 0], direction=1.0, color=TRACER_GOLD, stroke_width=3.8, scale=1.05)
        out_lbl = T("terminals: outputs", size=26, color=TRACER_GOLD, weight=BOLD).move_to([2.0, 2.72, 0])
        out_group = VGroup(out_ring, out_br, out_lbl)
        self.play(FadeOut(in_group), FadeIn(out_group, scale=0.85), run_time=0.65)
        self.finish()


# =============================================================================
# S07: College — Predict question
# =============================================================================
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tissue = build_tissue(seed=7, show_labels=True)
        tag = scope_tag("schematic", size=24, color=GREY)
        self.add(badge, tissue, tag)

        # Brief injection into Region B
        self.at("inject a two way")
        pip = _make_pipette([0.30, -0.48, 0.0], angle=-0.68, length=1.45, color=TRACER_GOLD)
        pool = Ellipse(width=1.50, height=1.38, stroke_color=TRACER_GOLD, stroke_width=2.2,
                       fill_color=TRACER_GOLD, fill_opacity=0.40).move_to([0.0, -0.68, 0])
        pool.layout_ok = True
        self.play(FadeIn(pip, shift=DOWN * 0.35), run_time=0.55)
        self.play(FadeIn(pool, scale=0.6), run_time=0.75)

        # Cut cleanly to stationary post-transport section (remove bottom-right tag first so no ghost lingers)
        sec = build_post_transport_section(show_a_bodies=False, show_c_terminals=False, show_b_patch=True,
                                           label_text="schematic, after transport",
                                           scope_pos=[0.0, 2.85, 0])
        self.remove(tag)
        self.play(FadeOut(pip), FadeOut(pool), FadeOut(tissue), FadeIn(sec), run_time=0.55)

        # Reveal A cell bodies
        self.at("region a shows glowing cell bodies")
        a_bodies = VGroup()
        for idx in (1, 3, 4, 6):
            pos = sec.tissue.cells["A"][idx].get_center()
            a_bodies.add(Circle(radius=0.21, stroke_color=TRACER_GOLD, stroke_width=2.8,
                                fill_color=TRACER_GOLD, fill_opacity=0.95).move_to(pos))
        self.play(FadeIn(a_bodies, scale=0.85), run_time=0.65)

        # Reveal C terminals
        self.at("region c shows glowing terminals")
        c_terms = VGroup()
        for ty in (-0.22, -0.82, -1.32):
            c_terms.add(_make_branches([3.18, ty, 0], direction=1.0, color=TRACER_GOLD, stroke_width=3.4, scale=0.90))
        self.play(FadeIn(c_terms), run_time=0.65)

        # Question card at bottom
        self.at("which way do the axons point")
        q = question_card("Which way do the axons point?", y=-3.08, size=32, color=TRACER_GOLD)
        self.play(FadeIn(q.question, shift=UP * 0.1), run_time=0.55)
        self.finish()


# =============================================================================
# S08: Silent PredictPause (4.5 s, no level badge, no answer)
# =============================================================================
class S08Pause(PredictPause):
    QUESTION = "Which way do the axons point?"
    SECONDS = 4.5
    CARD = {"y": -3.08, "size": 32}

    def backdrop(self):
        return build_post_transport_section(show_a_bodies=True, show_c_terminals=True, show_b_patch=True,
                                            label_text="schematic, after transport",
                                            scope_pos=[0.0, 2.85, 0])


# =============================================================================
# S09: College — Answer (dashed AMBER B->A, dashed CYAN B->C, two separate GREEN arrows)
# =============================================================================
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        sec = build_post_transport_section(show_a_bodies=True, show_c_terminals=True, show_b_patch=True,
                                           label_text="schematic, after transport",
                                           scope_pos=[0.0, 2.85, 0])
        q = question_card("Which way do the axons point?", y=-3.08, size=32, color=TRACER_GOLD)
        self.add(badge, sec, q.question)

        # Two SEPARATE solid GREEN projection arrows with visible gap inside B (shown right on opening sentence!)
        proj_ab = Arrow([-3.45, -2.95, 0], [-0.58, -2.95, 0], buff=0, color=PROJ_GREEN, stroke_width=6.5,
                        max_tip_length_to_length_ratio=0.13)
        proj_bc = Arrow([0.58, -2.95, 0], [3.45, -2.95, 0], buff=0, color=PROJ_GREEN, stroke_width=6.5,
                        max_tip_length_to_length_ratio=0.13)
        proj_lbl = T("inferred axon direction (separate paths)", size=24, color=PROJ_GREEN, weight=BOLD)
        proj_lbl.move_to([0.0, -3.45, 0])

        self.at("axons run from a into b")
        self.play(FadeOut(q.question), GrowArrow(proj_ab), run_time=0.85)

        self.at("from b into c")
        self.play(GrowArrow(proj_bc), FadeIn(proj_lbl), run_time=0.85)

        # Gentle highlight ring on Region A cell bodies during explanation (keeps frame alive before arrow)
        self.at("labeled cell bodies in a")
        a_ring = Circle(radius=1.08, stroke_color=RETRO, stroke_width=2.8, fill_opacity=0.0).move_to([-4.02, -0.78, 0])
        self.play(FadeIn(a_ring, scale=0.88), run_time=0.55)

        # Dashed AMBER backward transport arrow from B to A (cleanly ABOVE tissue slab!)
        self.at("rode backward from b")
        back_line = DashedLine([-0.65, 1.72, 0], [-3.35, 1.72, 0], color=RETRO, stroke_width=4.4, dash_length=0.18)
        back_tip = Triangle(color=RETRO, fill_color=RETRO, fill_opacity=1.0).scale(0.15).rotate(PI / 2).move_to([-3.42, 1.72, 0])
        back_lbl = T("retrograde transport", size=24, color=RETRO, weight=BOLD).move_to([-2.0, 2.22, 0])
        self.play(Create(back_line), FadeIn(back_tip), FadeIn(back_lbl), FadeOut(a_ring), run_time=0.8)

        # Gentle highlight ring on Region C terminals during explanation (keeps frame alive before arrow)
        self.at("labeled terminals in c")
        c_ring = Circle(radius=1.08, stroke_color=ANTERO, stroke_width=2.8, fill_opacity=0.0).move_to([3.92, -0.78, 0])
        self.play(FadeIn(c_ring, scale=0.88), run_time=0.55)

        # Dashed CYAN forward transport arrow from B to C (cleanly ABOVE tissue slab!)
        self.at("rode forward from b")
        fwd_line = DashedLine([0.65, 1.72, 0], [3.35, 1.72, 0], color=ANTERO, stroke_width=4.4, dash_length=0.18)
        fwd_tip = Triangle(color=ANTERO, fill_color=ANTERO, fill_opacity=1.0).scale(0.15).rotate(-PI / 2).move_to([3.42, 1.72, 0])
        fwd_lbl = T("anterograde transport", size=24, color=ANTERO, weight=BOLD).move_to([2.0, 2.22, 0])
        self.play(Create(fwd_line), FadeIn(fwd_tip), FadeIn(fwd_lbl), FadeOut(c_ring), run_time=0.8)
        self.finish()


# =============================================================================
# S10: Graduate — Controls (badge hops 2 -> 3; NO GREEN anywhere in this scene)
# =============================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic", size=24, color=GREY)
        self.add(badge, tag)

        self.at("what could fool")
        animate_badge_hop(self, badge, 3, run_time=0.6)

        # --- Check 1: injection site ---
        frame_box = RoundedRectangle(corner_radius=0.25, width=9.8, height=4.1,
                                     stroke_color=TISSUE_STROKE, stroke_width=3.2,
                                     fill_color=TISSUE_FILL, fill_opacity=0.98).move_to([0.2, -0.48, 0])
        c1_title = T("1. injection site", size=30, color=TEXT, weight=BOLD).move_to([0.2, 2.55, 0])
        pod_b = RoundedRectangle(corner_radius=0.2, width=2.9, height=2.7,
                                 stroke_color=UNLABELED, stroke_width=2.8,
                                 fill_color="#1F2738", fill_opacity=1.0).move_to([-0.8, -0.48, 0])
        pod_b_lbl = T("Region B", size=24, color=TEXT, weight=BOLD).move_to([-0.8, 0.56, 0])
        pod_nb = RoundedRectangle(corner_radius=0.2, width=2.7, height=2.7,
                                  stroke_color=UNLABELED_DIM, stroke_width=2.4,
                                  fill_color="#1A202E", fill_opacity=1.0).move_to([2.45, -0.48, 0])
        pod_nb_lbl = T("neighbor", size=24, color=TEXT, weight=BOLD).move_to([2.45, 0.56, 0])
        nb_cells = VGroup(*[
            Circle(radius=0.17, stroke_color=UNLABELED, stroke_width=2.2, fill_color="#2C3548", fill_opacity=1.0)
            .move_to([px, py, 0])
            for px, py in [(1.92, -0.35), (2.75, -0.62), (2.22, -1.18)]
        ])
        gold_pool = Ellipse(width=1.65, height=1.45, stroke_width=0, fill_color=TRACER_GOLD, fill_opacity=0.58).move_to([-0.8, -0.68, 0])
        chk1 = _make_checkmark([-3.50, -0.48, 0], size=0.88, color=CHECK_WHITE)
        c1 = VGroup(frame_box, pod_b, pod_b_lbl, pod_nb, pod_nb_lbl, nb_cells, gold_pool, chk1)
        # Show the control box right away so the opening frame after the hop is never empty
        self.play(FadeIn(frame_box), FadeIn(pod_b), FadeIn(pod_b_lbl), FadeIn(pod_nb), FadeIn(pod_nb_lbl), FadeIn(nb_cells), run_time=0.45)

        self.at("tracer must stay inside b")
        self.play(FadeIn(c1_title), FadeIn(gold_pool), FadeIn(chk1), run_time=0.55)

        self.at("or it labels neighboring cells")
        self.remove(chk1)
        spill = Ellipse(width=2.7, height=1.6, stroke_color=WARN_RED, stroke_width=3.8,
                        fill_color=TRACER_GOLD, fill_opacity=0.40).move_to([0.98, -0.68, 0])
        self.play(
            FadeIn(spill),
            *[c.animate.set_fill(TRACER_GOLD, opacity=0.95).set_stroke(TRACER_GOLD) for c in nb_cells],
            frame_box.animate.set_stroke(WARN_RED, width=4.2),
            run_time=0.75,
        )

        # --- Check 2: no tracer ---
        self.at("comparable brain without tracer")
        frame_box2 = RoundedRectangle(corner_radius=0.25, width=9.8, height=4.1,
                                      stroke_color=UNLABELED_DIM, stroke_width=3.2,
                                      fill_color="#0D1119", fill_opacity=1.0).move_to([0.2, -0.48, 0])
        c2_title = T("2. no tracer", size=30, color=TEXT, weight=BOLD).move_to([0.2, 2.55, 0])
        c2_sub = T("no tracer, same imaging settings", size=26, color=TEXT, weight=BOLD).move_to([0.2, 0.88, 0])
        chk2 = _make_checkmark([-3.50, -0.48, 0], size=0.88, color=CHECK_WHITE)
        haze = Rectangle(width=8.6, height=2.3, stroke_width=0, fill_color=TRACER_GOLD, fill_opacity=0.0).move_to([0.2, -0.75, 0])
        c2 = VGroup(frame_box2, c2_sub, chk2, haze)
        self.play(
            swap(c1_title, c2_title, run_time=0.55),
            FadeOut(c1), FadeOut(spill),
            FadeIn(c2),
            run_time=0.55,
        )

        self.at("glow there is background")
        bg_lbl = T("background glow", size=26, color=WARN_RED, weight=BOLD).move_to([0.2, -1.68, 0])
        self.play(
            FadeOut(chk2),
            haze.animate.set_fill(TRACER_GOLD, opacity=0.34),
            frame_box2.animate.set_stroke(WARN_RED, width=4.2),
            FadeIn(bg_lbl),
            run_time=0.75,
        )

        # --- Check 3: known pathway ---
        self.at("known pathway should label")
        frame_box3 = RoundedRectangle(corner_radius=0.25, width=9.8, height=4.1,
                                      stroke_color=TISSUE_STROKE, stroke_width=3.2,
                                      fill_color=TISSUE_FILL, fill_opacity=0.98).move_to([0.2, -0.48, 0])
        c3_title = T("3. known pathway", size=30, color=TEXT, weight=BOLD).move_to([0.2, 2.55, 0])
        k_src = Circle(radius=0.48, stroke_color=TRACER_GOLD, stroke_width=3.4,
                       fill_color=TRACER_GOLD, fill_opacity=0.88).move_to([-1.8, -0.48, 0])
        k_dst = Circle(radius=0.48, stroke_color=TRACER_GOLD, stroke_width=3.4,
                       fill_color=TRACER_GOLD, fill_opacity=0.88).move_to([2.4, -0.48, 0])
        k_line = Line([-1.30, -0.48, 0], [1.90, -0.48, 0], color=TRACER_GOLD, stroke_width=6.5)
        chk3 = _make_checkmark([-3.50, -0.48, 0], size=0.88, color=CHECK_WHITE)
        c3 = VGroup(frame_box3, k_src, k_dst, k_line, chk3)
        self.play(
            swap(c2_title, c3_title, run_time=0.55),
            FadeOut(c2), FadeOut(bg_lbl),
            FadeIn(c3),
            run_time=0.55,
        )
        self.wait(0.8)
        self.play(
            FadeOut(chk3),
            k_src.animate.set_fill("#2C3548", opacity=1.0).set_stroke(UNLABELED_DIM),
            k_dst.animate.set_fill("#2C3548", opacity=1.0).set_stroke(UNLABELED_DIM),
            k_line.animate.set_stroke(UNLABELED_DIM, width=4.2),
            frame_box3.animate.set_stroke(WARN_RED, width=4.2),
            run_time=0.7,
        )

        # --- Check 4: uneven uptake ---
        self.at("uneven uptake")
        frame_box4 = RoundedRectangle(corner_radius=0.25, width=9.8, height=4.1,
                                      stroke_color=TISSUE_STROKE, stroke_width=3.2,
                                      fill_color=TISSUE_FILL, fill_opacity=0.98).move_to([0.2, -0.48, 0])
        c4_title = T("4. uneven uptake", size=30, color=TEXT, weight=BOLD).move_to([0.2, 2.55, 0])
        end_b = RoundedRectangle(corner_radius=0.22, width=2.45, height=2.65,
                                 stroke_color=UNLABELED, stroke_width=2.8,
                                 fill_color="#1F2738", fill_opacity=1.0).move_to([2.65, -0.48, 0])
        end_b_lbl = T("Region B", size=24, color=TEXT, weight=BOLD).move_to([2.65, 0.54, 0])
        ax_top = Line([-2.85, 0.05, 0], [1.62, 0.05, 0], color=TRACER_GOLD, stroke_width=6.5)
        ax_bot = Line([-2.85, -1.08, 0], [1.62, -1.08, 0], color=UNLABELED_DIM, stroke_width=5.2)
        lbl_top = T("labeled", size=24, color=TRACER_GOLD, weight=BOLD).move_to([-0.6, 0.48, 0])
        lbl_bot = T("unlabeled", size=24, color=TEXT, weight=BOLD).move_to([-0.6, -1.55, 0])
        q_miss = chip("?", color=TRACER_GOLD, size=26, pad=0.14).move_to([-3.40, -1.08, 0])
        c4 = VGroup(frame_box4, end_b, end_b_lbl, ax_top, ax_bot, lbl_top, lbl_bot)
        self.play(
            swap(c3_title, c4_title, run_time=0.55),
            FadeOut(c3),
            FadeIn(c4),
            run_time=0.55,
        )

        self.at("hide real connections")
        self.play(FadeIn(q_miss, scale=0.8), run_time=0.55)
        self.finish()


# =============================================================================
# S11: Graduate — Modified rabies virus (1-synapse retrograde jump)
# =============================================================================
class S11GradSynapses(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tissue = build_tissue(seed=7, show_labels=True)
        tag = scope_tag("schematic", size=24, color=GREY)
        self.add(badge, tissue, tag)

        self.at("crowds of axons")
        self.play(
            tissue.bundle_ab.animate.set_stroke(color=TRACER_GOLD, opacity=0.92, width=3.8),
            tissue.bundle_bc.animate.set_stroke(color=TRACER_GOLD, opacity=0.92, width=3.8),
            run_time=0.85,
        )

        self.at("not single contacts")
        self.play(FadeOut(tissue), run_time=0.6)

        circuit = VGroup()
        up_soma = Circle(radius=0.36, stroke_color=UNLABELED, stroke_width=3.0,
                         fill_color="#272F3F", fill_opacity=1.0).move_to([-4.65, 0.35, 0])
        up_lbl = T("upstream", size=22, color=TEXT).move_to([-4.65, 1.05, 0])
        up_axon = Line([-4.28, 0.35, 0], [-2.58, 0.35, 0], color=UNLABELED_DIM, stroke_width=4.4)

        in1_soma = Circle(radius=0.42, stroke_color=UNLABELED, stroke_width=3.4,
                          fill_color="#272F3F", fill_opacity=1.0).move_to([-2.15, 0.35, 0])
        in2_soma = Circle(radius=0.42, stroke_color=UNLABELED, stroke_width=3.4,
                          fill_color="#272F3F", fill_opacity=1.0).move_to([-2.15, -1.25, 0])
        in_lbl = T("Region A", size=26, color=TEXT, weight=BOLD).move_to([-2.15, 1.38, 0])

        st_soma = Circle(radius=0.55, stroke_color=UNLABELED, stroke_width=3.8,
                         fill_color="#272F3F", fill_opacity=1.0).move_to([2.45, -0.45, 0])
        st_lbl = T("starter cell", size=26, color=VIRUS_MAG, weight=BOLD).move_to([2.45, 1.38, 0])

        ax1 = Line([-1.71, 0.35, 0], [1.60, -0.18, 0], color=UNLABELED_DIM, stroke_width=4.8)
        ax2 = Line([-1.71, -1.25, 0], [1.60, -0.72, 0], color=UNLABELED_DIM, stroke_width=4.8)
        syn1 = Dot([1.70, -0.20, 0], radius=0.12, color=TEXT)
        syn2 = Dot([1.70, -0.70, 0], radius=0.12, color=TEXT)
        syn_lbl = T("synapse", size=24, color=TEXT, weight=BOLD).move_to([1.05, 0.72, 0])

        circuit.add(up_soma, up_lbl, up_axon, in1_soma, in2_soma, in_lbl, st_soma, st_lbl, ax1, ax2, syn1, syn2)
        self.play(FadeIn(circuit), run_time=0.6)

        self.at("modified rabies virus")
        v_head = T("modified rabies virus", size=30, color=VIRUS_MAG, weight=BOLD).move_to([0.2, 2.55, 0])
        self.play(
            FadeIn(v_head),
            st_soma.animate.set_fill(VIRUS_MAG, opacity=0.85).set_stroke(VIRUS_MAG),
            FadeIn(syn_lbl),
            run_time=0.65,
        )

        self.at("only chosen starter cells supply it")
        prot_badge = chip("spread protein", color=TRACER_GOLD, size=24, pad=0.14).move_to([2.45, -1.55, 0])
        self.play(FadeIn(prot_badge, scale=0.85), run_time=0.6)

        self.at("crosses one synapse backward")
        v1 = Dot([1.70, -0.20, 0], radius=0.13, color=VIRUS_MAG)
        v2 = Dot([1.70, -0.70, 0], radius=0.13, color=VIRUS_MAG)
        self.play(
            v1.animate.move_to([-1.71, 0.35, 0]),
            v2.animate.move_to([-1.71, -1.25, 0]),
            run_time=1.05,
        )
        self.play(
            FadeOut(v1), FadeOut(v2),
            in1_soma.animate.set_fill(VIRUS_MAG, opacity=0.85).set_stroke(VIRUS_MAG),
            in2_soma.animate.set_fill(VIRUS_MAG, opacity=0.85).set_stroke(VIRUS_MAG),
            ax1.animate.set_stroke(VIRUS_MAG, width=5.2),
            ax2.animate.set_stroke(VIRUS_MAG, width=5.2),
            run_time=0.55,
        )

        self.at("and stops")
        stop_bar = Line([-3.45, 0.12, 0], [-3.45, 0.58, 0], color=WARN_RED, stroke_width=5.0)
        stop_lbl = T("stops (no spread protein)", size=24, color=TEXT, weight=BOLD).move_to([-3.65, -2.30, 0])
        self.play(FadeIn(stop_bar), FadeIn(stop_lbl), run_time=0.55)
        self.finish()


# =============================================================================
# S12: Graduate — What the method enabled (3 small schematic objects)
# =============================================================================
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic", size=24, color=GREY)

        # Build all 3 objects upfront so subtle outlines are immediately visible (no blank opening frame!)
        s1 = Circle(radius=0.38, stroke_color=UNLABELED, stroke_width=3.0, fill_color="#1F2738", fill_opacity=1.0).move_to([-0.88, -0.35, 0])
        s2 = Circle(radius=0.38, stroke_color=UNLABELED, stroke_width=3.0, fill_color="#1F2738", fill_opacity=1.0).move_to([0.0, 0.38, 0])
        s3 = Circle(radius=0.38, stroke_color=UNLABELED, stroke_width=3.0, fill_color="#1F2738", fill_opacity=1.0).move_to([0.88, -0.35, 0])
        l12 = Line(s1.get_center(), s2.get_center(), color=TRACER_GOLD, stroke_width=4.8)
        l23 = Line(s2.get_center(), s3.get_center(), color=TRACER_GOLD, stroke_width=4.8)
        l13 = Line(s1.get_center(), s3.get_center(), color=TRACER_GOLD, stroke_width=3.8)
        bird_grp = VGroup(l12, l23, l13, s1, s2, s3).move_to([-4.15, -0.25, 0])
        bird_lbl = T("birdsong circuits", size=26, color=TEXT, weight=BOLD).move_to([-4.15, -1.72, 0])

        seg1 = RoundedRectangle(corner_radius=0.12, width=1.15, height=0.88,
                                stroke_color=UNLABELED, stroke_width=3.0, fill_color="#232A38", fill_opacity=1.0).move_to([-0.64, 0.0, 0])
        seg2 = RoundedRectangle(corner_radius=0.12, width=1.15, height=0.88,
                                stroke_color=UNLABELED, stroke_width=3.0, fill_color="#2D3648", fill_opacity=1.0).move_to([0.64, 0.0, 0])
        exit_fibers = VGroup(*[
            Arrow([0.88, dy, 0], [1.62, dy + (dy * 0.6), 0], buff=0, color=TRACER_GOLD, stroke_width=4.0,
                  max_tip_length_to_length_ratio=0.35)
            for dy in (-0.24, 0.0, 0.24)
        ])
        cran_grp = VGroup(seg1, seg2, exit_fibers).move_to([0.0, -0.25, 0])
        cran_lbl = T("cranial motor\nneuron origins", size=24, color=TEXT, weight=BOLD, line_spacing=0.9).move_to([0.0, -1.72, 0])

        stripes = VGroup()
        for i in range(6):
            col = TEXT if i % 2 == 0 else "#252B37"
            stripes.add(Rectangle(width=0.32, height=1.55, stroke_width=0, fill_color=col, fill_opacity=1.0))
        stripes.arrange(RIGHT, buff=0.0).move_to([4.15, -0.25, 0])
        st_border = SurroundingRectangle(stripes, color=UNLABELED, stroke_width=2.8, buff=0.0)
        st_lbl = T("cortical eye stripes", size=24, color=TEXT, weight=BOLD).move_to([4.15, -1.72, 0])

        self.add(badge, tag)
        # Immediately show the birdsong station circles as the sentence begins
        self.play(FadeIn(s1), FadeIn(s2), FadeIn(s3), run_time=0.55)

        self.at("birdsong circuits")
        self.play(Create(l12), Create(l23), Create(l13), FadeIn(bird_lbl), run_time=0.65)

        self.at("cranial motor")
        self.play(FadeIn(seg1), FadeIn(seg2), FadeIn(cran_lbl), run_time=0.45)
        self.play(Create(exit_fibers), run_time=0.6)

        self.at("cortical eye stripes")
        self.play(LaggedStart(*[FadeIn(r) for r in stripes], lag_ratio=0.1), FadeIn(st_border), FadeIn(st_lbl), run_time=0.7)
        self.finish()


# =============================================================================
# S13: Close — Full HopLadder + calm bulk-label result
# =============================================================================
class S13Close(SpokenScene):
    def construct(self):
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        # Slightly smaller vertical spacing so 2-line titles stay at crisp font_size=22 without shrinking!
        lad = HopLadder(rungs, here=3, x=-5.85, y_bottom=-2.85, spacing=1.38,
                        text_w=5.15, hex_h=0.58, level_size=22, title_size=22)

        # Calm schematic bulk-label result WITHOUT scaled-down labels
        res = build_post_transport_section(show_a_bodies=True, show_c_terminals=True, show_b_patch=True,
                                           show_labels=False, label_text="schematic")
        res.remove(res.scope)
        proj_ab = Arrow([-3.15, -2.05, 0], [-0.62, -2.05, 0], buff=0, color=PROJ_GREEN, stroke_width=6.0,
                        max_tip_length_to_length_ratio=0.14)
        proj_bc = Arrow([0.62, -2.05, 0], [3.15, -2.05, 0], buff=0, color=PROJ_GREEN, stroke_width=6.0,
                        max_tip_length_to_length_ratio=0.14)
        res.add(proj_ab, proj_bc)
        res.scale(0.54).move_to([3.45, -0.35, 0])

        # Fresh unscaled Region labels (size 22) placed cleanly above the scaled tissue pods
        reg_lbls = VGroup(
            T("Region A", size=22, color=TEXT, weight=BOLD).move_to([1.30, 1.05, 0]),
            T("Region B", size=22, color=TEXT, weight=BOLD).move_to([3.45, 1.05, 0]),
            T("Region C", size=22, color=TEXT, weight=BOLD).move_to([5.60, 1.05, 0]),
        )

        tag = scope_tag("schematic", size=24, color=GREY)
        self.add(lad, res, reg_lbls, tag)

        # Helper to add crisp unscaled 2-line rung titles at size=22 (never shrunk below 22!)
        def add_rung_title(i, line1, line2):
            t = T(f"{line1}\n{line2}", size=22, color=TEXT, weight=BOLD, line_spacing=0.88)
            y = lad.rung_y(i) + 0.14
            t.move_to([lad.text_x, y, 0], aligned_edge=DL)
            lad.texts[i] = VGroup(t)
            lad.levels[i].move_to([lad.text_x, t.get_top()[1] + 0.08, 0], aligned_edge=DL)
            return t

        self.at("track")
        self.play(FadeIn(add_rung_title(0, "Tagged cargo shows", "where fibers go")), run_time=0.4)

        self.at("maps")
        self.play(FadeIn(add_rung_title(1, "Forward and backward", "tracers map paths")), run_time=0.4)

        self.at("nerve")
        self.play(FadeIn(add_rung_title(2, "Label shapes reveal", "projection direction")), run_time=0.4)

        self.at("go")
        self.play(FadeIn(add_rung_title(3, "Check labels and", "map direct inputs")), run_time=0.4)

        self.finish()


# =============================================================================
# S14: End Card (exact line from script.json, no construct override)
# =============================================================================
class S14End(EndCard):
    LINE = "Tract tracing maps where nerve fibers go, and other tests reveal what they do."
