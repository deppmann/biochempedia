# =============================================================================
# Genetic Mosaic Analysis — method-genetic-mosaics-ladder
#
# COLOUR MAP (one colour per concept, kept identical in every scene):
#   TEAL    (#3FB8C0) — working gene (gene-status dot & working-gene labels)
#   MAGENTA (#E04F9E) — disabled gene (gene-status dot, mutant boxes & quilt patch)
#   GOLD    (#D4A843) — permanent color mark (marked cell fill, "Color on", badge rung/name)
#   TEXT              — cell outlines, structural strokes, neutral labels, clone contour
#   GREY              — subtle helper elements (panel frames, "schematic" tag, inactive rails)
#
# ONE PICTURE OF THE WORLD:
#   A 37-cell contiguous schematic epithelial sheet (hexagonal ring-radius-3 mesh,
#   shared-vertex shape-matching relaxation) carried across the film. Cells enlarge
#   genuinely via vertex displacement (never zoom standing in for growth). Status dots
#   ride at each cell's true centroid; GOLD fill marks inherited clones.
#   Level badge: mini HopLadder inside x -6.3..-3.6, y 1.7..3.5 on every spoken scene
#   after the title card and predict pause (never on s00_hook, s01_title, s08_pause, s14_end).
#   Note: TASK.md explicitly overrides s00_hook's visual note regarding the badge.
#
# SCENE PLAN (what changes on screen & what it is computed from):
#   s00_hook          — Uniform 37-cell hex sheet: TEAL dots flip to MAGENTA across the
#                       sheet, every cell enlarges uniformly via shared-vertex scaling,
#                       then center cell & 6 immediate neighbors highlight sequentially.
#   s01_title         — Standard TitleCard (LESSON="Methods Library", TITLE=script title).
#   s02_g7_mosaic     — Sheet vertices morph into stitched quilt squares; central 7 squares
#                       flip TEAL->MAGENTA; morph back to hex sheet with MAGENTA dots in
#                       patch and TEAL outside; shared patch boundary traced.
#   s03_hs_change     — Hex hops Grade 7->High school. Zoom onto one cell: "Gene working"/
#                       "Color off" flip together to "Gene disabled"/"Color on". Zoom out
#                       as 4 well-separated scattered cells acquire MAGENTA dots + GOLD fill.
#   s04_hs_clone      — Single central marked cell divides through generations (1->3->7
#                       contiguous patch) while neighbors expand; every daughter inherits
#                       MAGENTA dot + full GOLD fill; crisp white clone contour traces edge.
#   s05_hs_uses       — Carried sheet compresses left; 3 schematic icons appear in spoken
#                       order (growing sheet, branching nerve cell, expanding cluster).
#   s06_col_readout   — Hex hops High school->College. Side-by-side "Unchanged sheet" and
#                       "Mosaic" at identical scale; matching border crops enlarge equally
#                       and one cell outline on each side is traced.
#   s07_col_predict   — Both sheets advance together: patch + touching ring-2 neighbors
#                       enlarge via shared-vertex relaxation while distant & unchanged cells
#                       stay small. Outline large TEAL neighbor vs small unchanged cell + Q.
#   s08_pause         — PredictPause (4.5 s): holds s07 end state + question card + ring.
#   s09_col_answer    — Question removed; trace large TEAL neighbor & small unchanged cell;
#                       label "Non-cell-autonomous". Cut right panel to separate
#                       "Alternative outcome (schematic)" (only GOLD patch large, ring-2 small).
#   s10_grad_spacing  — Hex hops College->Graduate. Rewind sheet; 2 touching cells marked
#                       and divide into two adjacent distinct groups (temp outlines removed so
#                       they read as one patch: "Clones look like one"). Reset sparse + close pair.
#   s11_grad_controls — Gene check on patch border (MAGENTA vs TEAL dots revealed); No-trigger
#                       sheet with stray GOLD mark ("Gene status unknown"); Mark-only sheet
#                       matched with unchanged sheet, then hypothetical enlargement failure.
#   s12_grad_unlocked — Sheet compresses left; 3 schematic icons appear per clause (cell
#                       roles, tissue alignment, nerve cell with retracting branch tip).
#   s13_close         — Non-cell-autonomous outcome beside full HopLadder(here=3) expanded
#                       from corner badge; 4 script rung titles revealed on spoken cues.
#   s14_end           — Standard EndCard with exact script endLine, no construct override.
# =============================================================================

import numpy as np
from bp_parts import *
from bp_ladder import HopLadder

MAGENTA = "#E04F9E"
LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Change part of a tissue",
    "Mark the changed cells",
    "Compare cells across the border",
    "Check the patch and mark",
]

# ---------------------------------------------------------------------------
# Shared-vertex 37-cell hexagonal epithelial sheet (ring radius 3: 1+6+12+18)
# ---------------------------------------------------------------------------
def _build_hex_mesh(rings=3, radius=0.52):
    """Build axial-coordinate pointy-top hex mesh with deduplicated shared vertices."""
    coords = []
    for q in range(-rings, rings + 1):
        for r in range(-rings, rings + 1):
            s = -q - r
            if max(abs(q), abs(r), abs(s)) <= rings:
                coords.append((q, r))
    # Sort deterministically by ring then angle so indices are stable
    def _sort_key(qr):
        q, r = qr
        ring = max(abs(q), abs(r), abs(-q - r))
        cx = radius * np.sqrt(3.0) * (q + r / 2.0)
        cy = radius * 1.5 * r
        return (ring, np.arctan2(cy, cx))
    coords.sort(key=_sort_key)

    verts = []
    vmap = {}
    cells = []
    angles = [np.pi / 2 + k * np.pi / 3 for k in range(6)]
    for q, r in coords:
        cx = radius * np.sqrt(3.0) * (q + r / 2.0)
        cy = radius * 1.5 * r
        cidx = []
        for a in angles:
            vx, vy = cx + radius * np.cos(a), cy + radius * np.sin(a)
            key = (round(vx, 4), round(vy, 4))
            if key not in vmap:
                vmap[key] = len(verts)
                verts.append([vx, vy])
            cidx.append(vmap[key])
        cells.append(cidx)
    return coords, np.array(verts, dtype=float), cells


HEX_COORDS, HEX_BASE_VERTS, HEX_CELLS = _build_hex_mesh(rings=3, radius=0.46)
N_CELLS = len(HEX_CELLS)
HEX_RINGS = [max(abs(q), abs(r), abs(-q - r)) for q, r in HEX_COORDS]
PATCH_INDICES = {i for i, rg in enumerate(HEX_RINGS) if rg <= 1}       # 7 central cells
NEIGHBOR_INDICES = {i for i, rg in enumerate(HEX_RINGS) if rg == 2}    # 12 touching neighbors
DISTANT_INDICES = {i for i, rg in enumerate(HEX_RINGS) if rg == 3}     # 18 outer cells
# 4 well-separated scattered cells for s03 / s10 sparse marking
SCATTERED_INDICES = {0, 10, 16, 28}


def _relax_mesh(base_verts, cells, scales, iters=65):
    """Shape-matching (local-global) relaxation so enlarged cells stay 100% contiguous."""
    base_centroids = np.array([base_verts[c].mean(axis=0) for c in cells])
    verts = base_verts.copy()
    # Initial radial expansion proportional to mean scale to help convergence
    mean_s = float(np.mean(scales))
    verts *= mean_s
    for _ in range(iters):
        acc = np.zeros_like(verts)
        cnt = np.zeros((len(verts), 1), dtype=float)
        for i, c in enumerate(cells):
            cur_c = verts[c].mean(axis=0)
            target = cur_c + scales[i] * (base_verts[c] - base_centroids[i])
            for k, vid in enumerate(c):
                acc[vid] += target[k]
                cnt[vid] += 1.0
        verts = acc / np.maximum(cnt, 1.0)
        # Keep sheet centered on origin
        verts -= verts.mean(axis=0)
    return verts


def _state_verts(mode="normal"):
    """Precompute shared vertex arrays for each biological state."""
    scales = np.ones(N_CELLS, dtype=float)
    iters = 65
    if mode == "all_large":
        scales[:] = 1.28
    elif mode == "non_auto":
        for i in range(N_CELLS):
            if i in PATCH_INDICES:
                scales[i] = 1.62
            elif i in NEIGHBOR_INDICES:
                scales[i] = 1.44
            else:
                scales[i] = 0.80
        iters = 140
    elif mode == "auto":
        for i in range(N_CELLS):
            if i in PATCH_INDICES:
                scales[i] = 1.75
            elif i in NEIGHBOR_INDICES:
                scales[i] = 0.86
            else:
                scales[i] = 0.90
        iters = 160
    elif mode == "clone_grew":
        for i in range(N_CELLS):
            if i in PATCH_INDICES:
                scales[i] = 1.15
            else:
                scales[i] = 0.98
    return _relax_mesh(HEX_BASE_VERTS, HEX_CELLS, scales, iters=iters)


VERTS_NORMAL = _state_verts("normal")
VERTS_ALL_LARGE = _state_verts("all_large")
VERTS_NON_AUTO = _state_verts("non_auto")
VERTS_AUTO = _state_verts("auto")
VERTS_CLONE = _state_verts("clone_grew")


def _boundary_edges(cells, subset):
    """Return list of (v_a, v_b) undirected outer boundary edges for a subset of cell indices."""
    edge_count = {}
    for i in subset:
        c = cells[i]
        for k in range(len(c)):
            a, b = c[k], c[(k + 1) % len(c)]
            key = (min(a, b), max(a, b))
            edge_count[key] = edge_count.get(key, 0) + 1
    return [e for e, cnt in edge_count.items() if cnt == 1]


def _order_boundary_loop(edges):
    """Order undirected boundary edges into a closed vertex index loop."""
    if not edges:
        return []
    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    start = edges[0][0]
    loop = [start]
    prev, cur = None, start
    while True:
        nxts = [n for n in adj[cur] if n != prev]
        if not nxts:
            break
        nxt = nxts[0]
        if nxt == start:
            break
        loop.append(nxt)
        prev, cur = cur, nxt
    return loop


def _cell_poly(verts, cell_idx, center=(0, 0), scale=1.0, stroke_color=TEXT, stroke_width=2.0,
               fill_color=BG, fill_opacity=1.0):
    pts = [np.array([center[0] + scale * verts[vid][0], center[1] + scale * verts[vid][1], 0.0])
           for vid in HEX_CELLS[cell_idx]]
    return Polygon(*pts, stroke_color=stroke_color, stroke_width=stroke_width,
                   fill_color=fill_color, fill_opacity=fill_opacity)


def _cell_center(verts, cell_idx, center=(0, 0), scale=1.0):
    xy = verts[HEX_CELLS[cell_idx]].mean(axis=0)
    return np.array([center[0] + scale * xy[0], center[1] + scale * xy[1], 0.0])


CELL_FILL_UNMARKED = "#17343A"   # subtle dark-teal cytoplasm so sheet reads as physical tissue
CELL_FILL_MARKED = GOLD         # permanent GOLD color mark

def build_sheet(verts=VERTS_NORMAL, center=(0, 0), scale=1.0,
                dot_colors=None, fill_colors=None, fill_opacities=None,
                show_dots=None, stroke_width=2.6, dot_radius=None):
    """Build a static VGroup cell sheet with .polys, .dots, and .dot_group attributes."""
    if dot_radius is None:
        dot_radius = 0.115 * scale
    polys = VGroup()
    dots = VGroup()
    for i in range(N_CELLS):
        fc = fill_colors.get(i, CELL_FILL_UNMARKED) if isinstance(fill_colors, dict) else CELL_FILL_UNMARKED
        fo = fill_opacities.get(i, 1.0) if isinstance(fill_opacities, dict) else (0.80 if fc == GOLD else 0.92)
        p = _cell_poly(verts, i, center=center, scale=scale, stroke_color=TEXT,
                       stroke_width=stroke_width, fill_color=fc, fill_opacity=fo)
        polys.add(p)
        dc = dot_colors.get(i, TEAL) if isinstance(dot_colors, dict) else TEAL
        vis = True if show_dots is None else (i in show_dots)
        d = Dot(_cell_center(verts, i, center=center, scale=scale),
                radius=dot_radius, color=dc)
        if not vis:
            d.set_opacity(0.0)
        dots.add(d)
    sheet = VGroup(polys, dots)
    sheet.polys = polys
    sheet.dots = dots
    return sheet


def build_live_sheet(verts_a, verts_b, tracker, center=(0, 0), scale=1.0,
                     dot_colors=None, fill_colors=None, fill_opacities=None,
                     stroke_width=2.6, dot_radius=None, hide_dots=None):
    """Build an always_redraw cell sheet whose shared vertices interpolate from verts_a to verts_b."""
    if dot_radius is None:
        dot_radius = 0.115 * scale
    hide_dots = hide_dots or set()

    def _mk():
        t = float(np.clip(tracker.get_value(), 0.0, 1.0))
        v = (1.0 - t) * verts_a + t * verts_b
        polys = VGroup()
        dots = VGroup()
        for i in range(N_CELLS):
            fc = fill_colors.get(i, CELL_FILL_UNMARKED) if isinstance(fill_colors, dict) else CELL_FILL_UNMARKED
            fo = fill_opacities.get(i, 1.0) if isinstance(fill_opacities, dict) else (0.80 if fc == GOLD else 0.92)
            p = _cell_poly(v, i, center=center, scale=scale, stroke_color=TEXT,
                           stroke_width=stroke_width, fill_color=fc, fill_opacity=fo)
            polys.add(p)
            if i not in hide_dots:
                dc = dot_colors.get(i, TEAL) if isinstance(dot_colors, dict) else TEAL
                d = Dot(_cell_center(v, i, center=center, scale=scale), radius=dot_radius, color=dc)
                dots.add(d)
        return VGroup(polys, dots)

    return always_redraw(_mk)


def boundary_loop_mob(verts, subset, center=(0, 0), scale=1.0, color=TEXT, stroke_width=4.5):
    """Closed polygon tracing the outer boundary of `subset` of cells."""
    edges = _boundary_edges(HEX_CELLS, subset)
    loop = _order_boundary_loop(edges)
    pts = [np.array([center[0] + scale * verts[vid][0], center[1] + scale * verts[vid][1], 0.0])
           for vid in loop]
    m = Polygon(*pts, stroke_color=color, stroke_width=stroke_width, fill_opacity=0)
    m.layout_ok = True
    return m


# ---------------------------------------------------------------------------
# Level Badge (identical position & size in every eligible scene)
# ---------------------------------------------------------------------------
def level_badge(level_index):
    """Mini HopLadder in top-left safe box (x -6.3..-3.6, y 1.7..3.5).
    Four rungs: 0=Grade 7 (bottom), 1=High school, 2=College, 3=Graduate (top).
    """
    x_rail = -6.02
    half = 0.16
    y_bot = 1.98
    spacing = 0.40
    top_y = y_bot + 3 * spacing
    rails = VGroup(
        Line([x_rail - half, y_bot - 0.14, 0], [x_rail - half, top_y + 0.28, 0], color=TEXT, stroke_width=3.2),
        Line([x_rail + half, y_bot - 0.14, 0], [x_rail + half, top_y + 0.28, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x_rail - half, y_bot + i * spacing, 0], [x_rail + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=3.8)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    ry = y_bot + level_index * spacing
    gold = Line([x_rail - half * 0.85, ry, 0], [x_rail + half * 0.85, ry, 0],
                color=GOLD, stroke_width=4.5)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True
    hx = hex_mascot(0.32)
    hx.move_to([x_rail, ry + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True
    label = T(LEVEL_NAMES[level_index], size=28, color=GOLD, weight=BOLD)
    label.move_to([x_rail + half + 0.18, y_bot + 1.5 * spacing, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = label
    g.x_rail = x_rail
    g.y_bot = y_bot
    g.spacing = spacing
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung on the mini badge, gold moving, label swapping."""
    old_level = badge.level_index
    badge.level_index = new_level
    ry = badge.y_bot + new_level * badge.spacing
    new_lab = T(LEVEL_NAMES[new_level], size=28, color=GOLD, weight=BOLD)
    new_lab.move_to(badge.label.get_left(), aligned_edge=LEFT)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to([badge.x_rail, ry + badge.hex.height / 2 + 0.03, 0]),
        badge.gold.animate.move_to([badge.x_rail, ry, 0]),
        swap(badge.label, new_lab, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_lab
    badge.submobjects[4] = new_lab
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)


# ---------------------------------------------------------------------------
# Small schematic icon helpers (s05_hs_uses, s12_grad_unlocked) — no people
# ---------------------------------------------------------------------------
def _mini_neuron(center, color_mark=GOLD, retract_branch=False):
    """Simple schematic neuron (soma + branching strokes, no molecular detail)."""
    c = np.array([center[0], center[1], 0.0])
    soma = Circle(radius=0.22, stroke_color=TEXT, stroke_width=2.5, fill_color=color_mark, fill_opacity=0.65).move_to(c)
    dot = Dot(c, radius=0.055, color=MAGENTA)
    axon = Line(c + RIGHT * 0.22, c + RIGHT * 0.95, stroke_color=TEXT, stroke_width=2.8)
    b1 = Line(c + RIGHT * 0.95, c + RIGHT * 1.45 + UP * 0.38, stroke_color=color_mark, stroke_width=2.8)
    b2 = Line(c + RIGHT * 0.95, c + RIGHT * 1.42 + DOWN * 0.32, stroke_color=color_mark, stroke_width=2.8)
    d1 = Line(c + LEFT * 0.20, c + LEFT * 0.62 + UP * 0.32, stroke_color=TEXT, stroke_width=2.4)
    d2 = Line(c + LEFT * 0.20, c + LEFT * 0.62 + DOWN * 0.28, stroke_color=TEXT, stroke_width=2.4)
    d3 = Line(c + UP * 0.22, c + UP * 0.56 + LEFT * 0.14, stroke_color=TEXT, stroke_width=2.2)
    g = VGroup(axon, b1, b2, d1, d2, d3, soma, dot)
    g.retract_branch = b1
    return g


def _mini_cluster(center, spread=0.0):
    """Schematic expanding marked cell cluster (Cancer researcher icon)."""
    c = np.array([center[0], center[1], 0.0])
    rng = np.random.default_rng(7)
    offsets = [
        np.array([0.0, 0.0, 0.0]),
        np.array([0.34, 0.10, 0.0]),
        np.array([-0.32, 0.16, 0.0]),
        np.array([0.12, -0.34, 0.0]),
        np.array([-0.18, -0.26, 0.0]),
        np.array([0.48, -0.20, 0.0]),
    ]
    g = VGroup()
    for k, off in enumerate(offsets):
        r = 0.19 if k < 3 else 0.16
        pos = c + off * (1.0 + spread) + np.array([rng.uniform(-0.02, 0.02), rng.uniform(-0.02, 0.02), 0.0])
        cell = Circle(radius=r, stroke_color=TEXT, stroke_width=2.0, fill_color=GOLD, fill_opacity=0.72).move_to(pos)
        dot = Dot(pos, radius=0.045, color=MAGENTA)
        g.add(VGroup(cell, dot))
    return g


def _mini_sheet_icon(center):
    """Tiny 7-cell growing sheet icon (Developmental biologist)."""
    c = np.array([center[0], center[1], 0.0])
    g = VGroup()
    for i in range(7):
        fc = GOLD if i in (0, 1) else BG
        fo = 0.72 if i in (0, 1) else 1.0
        dc = MAGENTA if i in (0, 1) else TEAL
        p = _cell_poly(VERTS_NORMAL, i, center=c, scale=0.42, stroke_color=TEXT, stroke_width=2.0,
                       fill_color=fc, fill_opacity=fo)
        d = Dot(_cell_center(VERTS_NORMAL, i, center=c, scale=0.42), radius=0.045, color=dc)
        g.add(VGroup(p, d))
    return g


# ---------------------------------------------------------------------------
# Scenes
# ---------------------------------------------------------------------------
class S00Hook(SpokenScene):
    def construct(self):
        # Uniform schematic cell sheet filling ~65% of frame height (no badge per TASK.md)
        tag = scope_tag("schematic")
        t_grow = ValueTracker(0.0)
        base_scale = 0.88
        center = (0.0, 0.0)

        sheet = build_sheet(VERTS_NORMAL, center=center, scale=base_scale,
                            dot_colors={i: TEAL for i in range(N_CELLS)}, stroke_width=2.2)
        self.add(tag)
        self.play(FadeIn(sheet), run_time=0.6)

        # On "stops working": TEAL dots flip to MAGENTA across the entire sheet
        self.at("stops working")
        self.play(
            LaggedStart(*[sheet.dots[i].animate.set_color(MAGENTA) for i in range(N_CELLS)],
                        lag_ratio=0.025, run_time=0.8),
        )

        # On "every cell": every cell outline enlarges uniformly at fixed scale (no zoom)
        self.at("every cell")
        live = build_live_sheet(VERTS_NORMAL, VERTS_ALL_LARGE, t_grow, center=center, scale=base_scale,
                                dot_colors={i: MAGENTA for i in range(N_CELLS)}, stroke_width=2.2)
        self.remove(sheet)
        self.add(live)
        self.play(t_grow.animate.set_value(1.0), run_time=1.3, rate_func=smooth)

        # Freeze final enlarged sheet so we can cleanly highlight cells
        final_sheet = build_sheet(VERTS_ALL_LARGE, center=center, scale=base_scale,
                                  dot_colors={i: MAGENTA for i in range(N_CELLS)}, stroke_width=2.2)
        self.remove(live)
        self.add(final_sheet)

        # On "which cells": highlight center cell, then immediate neighbors, with '?' above border
        self.at("which cells")
        hl_center = _cell_poly(VERTS_ALL_LARGE, 0, center=center, scale=base_scale,
                               stroke_color=GOLD, stroke_width=5.0, fill_opacity=0)
        hl_center.layout_ok = True
        self.play(Create(hl_center), run_time=0.35)
        qmark = T("?", size=48, color=GOLD, weight=BOLD).move_to(
            _cell_center(VERTS_ALL_LARGE, 0, center=center, scale=base_scale) + UP * 0.88
        )
        qmark.layout_ok = True
        self.play(FadeIn(qmark, shift=UP * 0.1), run_time=0.3)
        ring1 = [i for i in range(N_CELLS) if HEX_RINGS[i] == 1]
        for idx in ring1[:4]:
            hl = _cell_poly(VERTS_ALL_LARGE, idx, center=center, scale=base_scale,
                            stroke_color=TEXT, stroke_width=4.0, fill_opacity=0)
            hl.layout_ok = True
            self.play(Transform(hl_center, hl), run_time=0.22)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Genetic Mosaic Analysis"


class S02G7Mosaic(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        center = (0.3, -0.1)
        sc = 0.90

        sheet = build_sheet(VERTS_NORMAL, center=center, scale=sc,
                            dot_colors={i: TEAL for i in range(N_CELLS)}, stroke_width=2.2)
        self.play(FadeIn(badge), FadeIn(tag), FadeIn(sheet), run_time=0.7)

        # Build flat stitched quilt of 5x5 teal squares (patch = center 3x3)
        quilt = VGroup()
        sq_size = 0.88
        patch_q = {(1, 1), (1, 2), (2, 1), (2, 2), (2, 3), (3, 2), (1, 3)}
        q_polys = []
        q_patch_indices = []
        for r in range(5):
            for c in range(5):
                x = center[0] + (c - 2) * sq_size
                y = center[1] + (2 - r) * sq_size
                sq = Square(side_length=sq_size, stroke_color=TEXT, stroke_width=2.0,
                            fill_color=TEAL, fill_opacity=0.68).move_to([x, y, 0])
                stitch = DashedVMobject(
                    Square(side_length=sq_size * 0.86, stroke_color=BG, stroke_width=1.4, fill_opacity=0).move_to([x, y, 0]),
                    num_dashes=16
                )
                quilt.add(VGroup(sq, stitch))
                if (r, c) in patch_q:
                    q_patch_indices.append(len(q_polys))
                q_polys.append(sq)

        # On "different fabric": transform sheet into quilt
        self.at("different fabric")
        self.play(FadeOut(sheet, run_time=0.45), FadeIn(quilt, run_time=0.55))

        # On "one patch": replace central patch squares with MAGENTA fabric
        self.at("one patch")
        self.play(*[q_polys[k].animate.set_fill(MAGENTA, opacity=0.78) for k in q_patch_indices], run_time=0.7)

        # On "change a gene": transform quilt back into packed cell sheet with MAGENTA patch dots
        self.at("change a gene")
        dot_map = {i: (MAGENTA if i in PATCH_INDICES else TEAL) for i in range(N_CELLS)}
        sheet2 = build_sheet(VERTS_NORMAL, center=center, scale=sc, dot_colors=dot_map, stroke_width=2.2)
        self.play(FadeOut(quilt, run_time=0.45), FadeIn(sheet2, run_time=0.55))

        lab_changed = T("Gene changed", size=28, color=MAGENTA, weight=BOLD).move_to([4.75, 0.7, 0])
        lab_working = T("Gene working", size=28, color=TEAL, weight=BOLD).move_to([4.75, -0.7, 0])
        arr_c = Arrow(lab_changed.get_left() + LEFT * 0.16, [center[0] + sc * 0.95, center[1] + 0.35, 0],
                      color=MAGENTA, stroke_width=2.8, buff=0.04, max_tip_length_to_length_ratio=0.14)
        arr_w = Arrow(lab_working.get_left() + LEFT * 0.16, [center[0] + sc * 2.1, center[1] - 0.55, 0],
                      color=TEAL, stroke_width=2.8, buff=0.04, max_tip_length_to_length_ratio=0.14)
        self.play(FadeIn(lab_changed), GrowArrow(arr_c), run_time=0.5)
        self.play(FadeIn(lab_working), GrowArrow(arr_w), run_time=0.5)

        # On "comparison": trace the shared border around the patch
        self.at("comparison")
        border = boundary_loop_mob(VERTS_NORMAL, PATCH_INDICES, center=center, scale=sc,
                                   color=GOLD, stroke_width=5.5)
        self.play(Create(border), run_time=1.2)
        self.finish()


class S03HsChange(SpokenScene):
    def construct(self):
        # Start badge at Grade 7, hop to High school on "scientists can arrange"
        badge = level_badge(0)
        tag = scope_tag("schematic")
        center = (0.3, -0.1)
        sc = 0.90

        sheet = build_sheet(VERTS_NORMAL, center=center, scale=sc,
                            dot_colors={i: TEAL for i in range(N_CELLS)}, stroke_width=2.2)
        self.add(badge, tag, sheet)

        self.at("scientists can arrange")
        hop_badge(self, badge, 1, run_time=0.6)

        # Zoom focus onto one central cell with two plain status boxes
        big_cell = Polygon(
            *[np.array([center[0] + 2.6 * HEX_BASE_VERTS[vid][0], center[1] + 2.6 * HEX_BASE_VERTS[vid][1], 0.0])
              for vid in HEX_CELLS[0]],
            stroke_color=TEXT, stroke_width=3.8, fill_color=BG, fill_opacity=0.95
        ).move_to([-0.8, -0.1, 0])
        big_dot = Dot(big_cell.get_center(), radius=0.22, color=TEAL)

        box_gene = boxed_label("Gene working", color=TEAL, size=28, box=(3.1, 0.78)).move_to([3.0, 0.55, 0])
        box_color = boxed_label("Color off", color=TEXT, size=28, box=(3.1, 0.78), fill_opacity=0.06).move_to([3.0, -0.55, 0])

        self.play(
            sheet.animate.set_opacity(0.18),
            FadeIn(big_cell), FadeIn(big_dot),
            FadeIn(box_gene), FadeIn(box_color),
            run_time=0.7,
        )

        # On "disables a gene": flip gene status box & dot to MAGENTA
        self.at("disables a gene")
        box_gene_off = boxed_label("Gene disabled", color=MAGENTA, size=28, box=(3.1, 0.78)).move_to([3.0, 0.55, 0])
        self.play(swap(box_gene, box_gene_off, run_time=0.5), big_dot.animate.set_color(MAGENTA), run_time=0.5)

        # On "switches on": flip color box to GOLD & fill cell GOLD
        self.at("switches on")
        box_color_on = boxed_label("Color on", color=GOLD, size=28, box=(3.1, 0.78), fill_opacity=0.24).move_to([3.0, -0.55, 0])
        self.play(swap(box_color, box_color_on, run_time=0.5), big_cell.animate.set_fill(GOLD, opacity=0.72), run_time=0.5)

        # On "scattered cells": return to full sheet, mark 4 well-separated cells
        self.at("scattered cells")
        self.play(
            FadeOut(big_cell), FadeOut(big_dot), FadeOut(box_gene_off), FadeOut(box_color_on),
            sheet.animate.set_opacity(1.0),
            run_time=0.6,
        )
        anims = []
        for idx in sorted(SCATTERED_INDICES):
            anims.append(sheet.polys[idx].animate.set_fill(GOLD, opacity=0.72))
            anims.append(sheet.dots[idx].animate.set_color(MAGENTA))
        self.play(LaggedStart(*anims, lag_ratio=0.14, run_time=1.3))

        # On "mutant cells": label one changed cell clearly
        self.at("mutant cells")
        target_idx = 10
        target_pt = _cell_center(VERTS_NORMAL, target_idx, center=center, scale=sc)
        lab = T("Mutant cell", size=28, color=MAGENTA, weight=BOLD).move_to([4.55, 1.5, 0])
        arr = Arrow(lab.get_left() + LEFT * 0.1, target_pt + RIGHT * 0.18, color=MAGENTA,
                    stroke_width=2.8, buff=0.05, max_tip_length_to_length_ratio=0.16)
        self.play(FadeIn(lab), GrowArrow(arr), run_time=0.55)
        self.finish()


class S04HsClone(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        center = (0.3, -0.1)
        sc = 0.90

        # Start with single central marked cell
        sheet = build_sheet(VERTS_NORMAL, center=center, scale=sc,
                            dot_colors={i: (MAGENTA if i == 0 else TEAL) for i in range(N_CELLS)},
                            fill_colors={0: GOLD}, stroke_width=2.2)
        self.add(badge, tag, sheet)

        # On "divides": center cell divides into 3 adjacent cells (inherits MAGENTA + full GOLD)
        self.at("divides")
        gen1 = [1, 2]
        self.play(
            *[sheet.polys[i].animate.set_fill(GOLD, opacity=0.80) for i in gen1],
            *[sheet.dots[i].animate.set_color(MAGENTA) for i in gen1],
            run_time=1.0,
        )

        # On "descendants inherit": expands to full 7-cell contiguous clone while sheet relaxes
        self.at("descendants")
        gen2 = [3, 4, 5, 6]
        t_grow = ValueTracker(0.0)
        self.play(
            LaggedStart(
                *[AnimationGroup(sheet.polys[i].animate.set_fill(GOLD, opacity=0.80),
                                 sheet.dots[i].animate.set_color(MAGENTA)) for i in gen2],
                lag_ratio=0.22,
                run_time=1.8,
            )
        )
        live = build_live_sheet(
            VERTS_NORMAL, VERTS_CLONE, t_grow, center=center, scale=sc,
            dot_colors={i: (MAGENTA if i in PATCH_INDICES else TEAL) for i in range(N_CELLS)},
            fill_colors={i: GOLD for i in PATCH_INDICES}, stroke_width=2.6
        )
        self.remove(sheet, *sheet.polys, *sheet.dots)
        self.add(live)
        self.play(t_grow.animate.set_value(1.0), run_time=1.8, rate_func=smooth)

        settled = build_sheet(
            VERTS_CLONE, center=center, scale=sc,
            dot_colors={i: (MAGENTA if i in PATCH_INDICES else TEAL) for i in range(N_CELLS)},
            fill_colors={i: GOLD for i in PATCH_INDICES}, stroke_width=2.6
        )
        self.remove(live)
        self.add(settled)

        # On "clone": crisp white outer border + "Clone" label pointing to its rightmost outer edge
        self.at("clone")
        border = boundary_loop_mob(VERTS_CLONE, PATCH_INDICES, center=center, scale=sc,
                                   color=TEXT, stroke_width=6.0)
        border.set_z_index(10)
        lab_clone = T("Clone", size=32, color=GOLD, weight=BOLD).move_to([4.65, 0.85, 0])

        def _rightmost_border_pt(b):
            verts = b.get_vertices()
            return max(verts, key=lambda p: (p[0], -abs(p[1] - lab_clone.get_y())))

        edge_pt = _rightmost_border_pt(border)
        arr = Arrow(lab_clone.get_left() + LEFT * 0.14, edge_pt + RIGHT * 0.06,
                    color=TEXT, stroke_width=3.0, buff=0.04, max_tip_length_to_length_ratio=0.14)
        self.play(Create(border), run_time=1.4)
        self.play(FadeIn(lab_clone), GrowArrow(arr), run_time=0.65)

        # On "locate": ease back to reveal the clone clearly inside its wider surroundings
        # Keep the arrow attached to the rightmost outer border edge throughout the zoom-out
        self.at("locate")
        self.remove(settled, border, arr)
        target_grp = VGroup(settled, border)
        self.add(target_grp)
        border.set_z_index(10)
        end_border = border.copy().scale(0.84, about_point=target_grp.get_center())
        end_edge_pt = _rightmost_border_pt(end_border)
        arr2 = Arrow(lab_clone.get_left() + LEFT * 0.14, end_edge_pt + RIGHT * 0.06,
                     color=TEXT, stroke_width=3.0, buff=0.04, max_tip_length_to_length_ratio=0.14)
        arr.set_z_index(20)
        arr2.set_z_index(20)
        self.add(arr)
        self.play(
            target_grp.animate.scale(0.84),
            Transform(arr, arr2),
            run_time=1.6,
            rate_func=smooth,
        )
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        center_full = (0.3, -0.1)
        center_left = (-3.15, -0.35)
        sc_full = 0.76
        sc_left = 0.56

        sheet = build_sheet(
            VERTS_CLONE, center=center_full, scale=sc_full,
            dot_colors={i: (MAGENTA if i in PATCH_INDICES else TEAL) for i in range(N_CELLS)},
            fill_colors={i: GOLD for i in PATCH_INDICES}, stroke_width=2.0
        )
        self.add(badge, tag, sheet)

        # Compress carried sheet to left side as icons appear on right
        self.play(
            sheet.animate.scale(sc_left / sc_full).move_to([center_left[0], center_left[1], 0]),
            run_time=0.7,
            rate_func=smooth,
        )

        # 1. Developmental biologist
        ic1 = _mini_sheet_icon([0.85, 1.55])
        lb1 = T("Developmental biologist", size=26, color=TEXT).move_to([2.45, 1.55, 0], aligned_edge=LEFT)
        self.play(FadeIn(ic1), FadeIn(lb1), run_time=0.55)

        # 2. Neuroscientist
        self.at("neuroscientists")
        ic2 = _mini_neuron([0.70, 0.0])
        lb2 = T("Neuroscientist", size=26, color=TEXT).move_to([2.45, 0.0, 0], aligned_edge=LEFT)
        self.play(FadeIn(ic2), FadeIn(lb2), run_time=0.55)

        # 3. Cancer researcher
        self.at("cancer researchers")
        ic3 = _mini_cluster([0.85, -1.55], spread=0.0)
        lb3 = T("Cancer researcher", size=26, color=TEXT).move_to([2.45, -1.55, 0], aligned_edge=LEFT)
        self.play(FadeIn(ic3), FadeIn(lb3), run_time=0.55)
        # Show slight spread of the marked cluster
        ic3_spread = _mini_cluster([0.85, -1.55], spread=0.28)
        self.play(Transform(ic3, ic3_spread), run_time=0.9)

        # Fade objects out briefly at end while sheet prepares to expand
        self.play(FadeOut(ic1), FadeOut(lb1), FadeOut(ic2), FadeOut(lb2), FadeOut(ic3), FadeOut(lb3),
                  run_time=0.5)
        self.finish()


# ---------------------------------------------------------------------------
# Shared geometry helper for side-by-side College comparison (s06..s09, s13)
# ---------------------------------------------------------------------------
CMP_LEFT_X = -3.10
CMP_RIGHT_X = 3.10
CMP_Y = -0.55
CMP_SCALE = 0.72


def _make_comparison_pair(right_verts=VERTS_NORMAL, right_scale=CMP_SCALE,
                          left_label="Unchanged sheet", right_label="Mosaic"):
    left_sheet = build_sheet(
        VERTS_NORMAL, center=(CMP_LEFT_X, CMP_Y), scale=right_scale,
        dot_colors={i: TEAL for i in range(N_CELLS)}, stroke_width=2.4
    )
    right_sheet = build_sheet(
        right_verts, center=(CMP_RIGHT_X, CMP_Y), scale=right_scale,
        dot_colors={i: (MAGENTA if i in PATCH_INDICES else TEAL) for i in range(N_CELLS)},
        fill_colors={i: GOLD for i in PATCH_INDICES}, stroke_width=2.4
    )
    lh = T(left_label, size=28, color=TEAL, weight=BOLD).move_to([CMP_LEFT_X, 1.98, 0])
    rh = T(right_label, size=28, color=GOLD, weight=BOLD).move_to([CMP_RIGHT_X, 1.98, 0])
    return left_sheet, right_sheet, lh, rh


class S06ColReadout(SpokenScene):
    def construct(self):
        # Start badge at High school, hop to College on "to read the"
        badge = level_badge(1)
        tag = scope_tag("schematic")
        left_s, right_s, lh, rh = _make_comparison_pair(VERTS_NORMAL)

        self.add(badge, tag, right_s)
        self.at("to read the")
        hop_badge(self, badge, 2, run_time=0.6)

        # Slide unchanged sheet into the left half at identical scale
        self.play(FadeIn(left_s, shift=RIGHT * 0.4), FadeIn(lh), FadeIn(rh), run_time=0.7)

        # On "patch's edge": highlight matching border crops on BOTH sheets and enlarge equally
        self.at("patch's edge")
        crop_cells = [0, 1, 6, 7, 8, 9]
        crop_sc = 1.15
        c_left_orig = np.mean([VERTS_NORMAL[HEX_CELLS[i]].mean(axis=0) for i in crop_cells], axis=0)
        box_center_l = np.array([CMP_LEFT_X + CMP_SCALE * c_left_orig[0],
                                 CMP_Y + CMP_SCALE * c_left_orig[1], 0.0])
        box_center_r = np.array([CMP_RIGHT_X + CMP_SCALE * c_left_orig[0],
                                 CMP_Y + CMP_SCALE * c_left_orig[1], 0.0])

        crop_box_l = Square(side_length=1.75, stroke_color=TEXT, stroke_width=3.2, fill_opacity=0).move_to(box_center_l)
        crop_box_r = Square(side_length=1.75, stroke_color=TEXT, stroke_width=3.2, fill_opacity=0).move_to(box_center_r)
        self.play(Create(crop_box_l), Create(crop_box_r), run_time=0.55)

        def _make_crop(center_pt, marked=False):
            g = VGroup()
            for i in crop_cells:
                fc = GOLD if (marked and i in PATCH_INDICES) else CELL_FILL_UNMARKED
                fo = 0.80 if (marked and i in PATCH_INDICES) else 0.94
                dc = MAGENTA if (marked and i in PATCH_INDICES) else TEAL
                pts = [np.array([center_pt[0] + crop_sc * (VERTS_NORMAL[vid][0] - c_left_orig[0]),
                                 center_pt[1] + crop_sc * (VERTS_NORMAL[vid][1] - c_left_orig[1]), 0.0])
                       for vid in HEX_CELLS[i]]
                p = Polygon(*pts, stroke_color=TEXT, stroke_width=2.6, fill_color=fc, fill_opacity=fo)
                d = Dot(p.get_center(), radius=0.11, color=dc)
                g.add(VGroup(p, d))
            return g

        enlarged_l = _make_crop((CMP_LEFT_X, CMP_Y - 0.1), marked=False)
        enlarged_r = _make_crop((CMP_RIGHT_X, CMP_Y - 0.1), marked=True)
        frame_l = SurroundingRectangle(enlarged_l, buff=0.14, color=TEXT, stroke_width=3.0, corner_radius=0.08)
        frame_r = SurroundingRectangle(enlarged_r, buff=0.14, color=TEXT, stroke_width=3.0, corner_radius=0.08)
        frame_l.layout_ok = True
        frame_r.layout_ok = True

        self.play(
            left_s.animate.set_opacity(0.18),
            right_s.animate.set_opacity(0.18),
            FadeOut(crop_box_l), FadeOut(crop_box_r),
            run_time=0.35,
        )
        self.play(
            FadeIn(frame_l, scale=0.85), FadeIn(enlarged_l, scale=0.85),
            FadeIn(frame_r, scale=0.85), FadeIn(enlarged_r, scale=0.85),
            run_time=0.65,
        )

        # Trace matching cell outlines on BOTH sides of the border:
        # inner cell (crop_cells[1] = cell 1) and touching neighbor (crop_cells[4] = cell 8)
        hl_l_in = enlarged_l[1][0].copy().set_stroke(TEXT, width=5.5).set_fill(opacity=0)
        hl_l_nb = enlarged_l[4][0].copy().set_stroke(TEAL, width=5.5).set_fill(opacity=0)
        hl_r_in = enlarged_r[1][0].copy().set_stroke(GOLD, width=5.5).set_fill(opacity=0)
        hl_r_nb = enlarged_r[4][0].copy().set_stroke(TEAL, width=5.5).set_fill(opacity=0)
        for m in (hl_l_in, hl_l_nb, hl_r_in, hl_r_nb):
            m.layout_ok = True
        self.play(Create(hl_l_in), Create(hl_r_in), Create(hl_l_nb), Create(hl_r_nb), run_time=0.8)
        self.finish()


# Shared indices for the outlined cells in s07 / s08 / s09
OUTLINE_NEIGHBOR = 8   # ring-2 unmarked TEAL cell touching the patch
OUTLINE_UNCHANGED = 8  # matching cell in the unchanged sheet


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        t_grow = ValueTracker(0.0)

        left_s = build_sheet(VERTS_NORMAL, center=(CMP_LEFT_X, CMP_Y), scale=CMP_SCALE,
                             dot_colors={i: TEAL for i in range(N_CELLS)}, stroke_width=2.4)
        live_r = build_live_sheet(
            VERTS_NORMAL, VERTS_NON_AUTO, t_grow, center=(CMP_RIGHT_X, CMP_Y), scale=CMP_SCALE,
            dot_colors={i: (MAGENTA if i in PATCH_INDICES else TEAL) for i in range(N_CELLS)},
            fill_colors={i: GOLD for i in PATCH_INDICES}, stroke_width=2.4
        )
        lh = T("Unchanged sheet", size=28, color=TEAL, weight=BOLD).move_to([CMP_LEFT_X, 1.98, 0])
        rh = T("Mosaic", size=28, color=GOLD, weight=BOLD).move_to([CMP_RIGHT_X, 1.98, 0])
        self.add(badge, tag, left_s, live_r, lh, rh)

        # On "inside" / "along with": enlarge patch + touching ring-2 neighbors together
        self.at("inside")
        self.play(t_grow.animate.set_value(0.55), run_time=1.4, rate_func=smooth)
        self.at("along with")
        self.play(t_grow.animate.set_value(1.0), run_time=1.4, rate_func=smooth)

        # Outline one large unmarked boundary cell & one smaller unchanged cell
        settled_r = build_sheet(
            VERTS_NON_AUTO, center=(CMP_RIGHT_X, CMP_Y), scale=CMP_SCALE,
            dot_colors={i: (MAGENTA if i in PATCH_INDICES else TEAL) for i in range(N_CELLS)},
            fill_colors={i: GOLD for i in PATCH_INDICES}, stroke_width=2.4
        )
        self.remove(live_r)
        self.add(settled_r)

        hl_nb = _cell_poly(VERTS_NON_AUTO, OUTLINE_NEIGHBOR, center=(CMP_RIGHT_X, CMP_Y),
                           scale=CMP_SCALE, stroke_color=TEXT, stroke_width=5.5, fill_opacity=0)
        hl_un = _cell_poly(VERTS_NORMAL, OUTLINE_UNCHANGED, center=(CMP_LEFT_X, CMP_Y),
                           scale=CMP_SCALE, stroke_color=TEXT, stroke_width=5.5, fill_opacity=0)
        hl_nb.layout_ok = True
        hl_un.layout_ok = True
        nb_pt = _cell_center(VERTS_NON_AUTO, OUTLINE_NEIGHBOR, center=(CMP_RIGHT_X, CMP_Y), scale=CMP_SCALE)
        lab_gw = T("Gene working", size=24, color=TEAL, weight=BOLD).move_to([0.0, -2.05, 0])
        arr_gw = Arrow(lab_gw.get_right() + RIGHT * 0.08, nb_pt + DL * 0.16,
                       color=TEAL, stroke_width=2.8, buff=0.05, max_tip_length_to_length_ratio=0.14)
        self.play(Create(hl_nb), Create(hl_un), FadeIn(lab_gw), GrowArrow(arr_gw), run_time=0.65)

        # Bring in the question card
        self.at("do those neighbors")
        q = question_card("Must neighbors lose the gene?", y=BOTTOM_Y + 0.08, color=GOLD, size=30, max_w=9.8)
        self.play(FadeIn(q.question), run_time=0.5)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Must neighbors lose the gene?"
    SECONDS = 4.5
    CARD = {"y": BOTTOM_Y + 0.08, "size": 30, "max_w": 9.8}

    def backdrop(self):
        left_s, right_s, lh, rh = _make_comparison_pair(VERTS_NON_AUTO)
        hl_nb = _cell_poly(VERTS_NON_AUTO, OUTLINE_NEIGHBOR, center=(CMP_RIGHT_X, CMP_Y),
                           scale=CMP_SCALE, stroke_color=TEXT, stroke_width=5.5, fill_opacity=0)
        hl_un = _cell_poly(VERTS_NORMAL, OUTLINE_UNCHANGED, center=(CMP_LEFT_X, CMP_Y),
                           scale=CMP_SCALE, stroke_color=TEXT, stroke_width=5.5, fill_opacity=0)
        nb_pt = _cell_center(VERTS_NON_AUTO, OUTLINE_NEIGHBOR, center=(CMP_RIGHT_X, CMP_Y), scale=CMP_SCALE)
        lab_gw = T("Gene working", size=24, color=TEAL, weight=BOLD).move_to([0.0, -2.05, 0])
        arr_gw = Arrow(lab_gw.get_right() + RIGHT * 0.08, nb_pt + DL * 0.16,
                       color=TEAL, stroke_width=2.8, buff=0.05, max_tip_length_to_length_ratio=0.14)
        tag = T("schematic", size=24, color=GREY).move_to([4.35, -3.32, 0])
        return VGroup(tag, left_s, right_s, lh, rh, hl_nb, hl_un, lab_gw, arr_gw)


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        left_s, right_s, lh, rh = _make_comparison_pair(VERTS_NON_AUTO)
        hl_nb = _cell_poly(VERTS_NON_AUTO, OUTLINE_NEIGHBOR, center=(CMP_RIGHT_X, CMP_Y),
                           scale=CMP_SCALE, stroke_color=TEXT, stroke_width=5.5, fill_opacity=0)
        hl_un = _cell_poly(VERTS_NORMAL, OUTLINE_UNCHANGED, center=(CMP_LEFT_X, CMP_Y),
                           scale=CMP_SCALE, stroke_color=TEXT, stroke_width=5.5, fill_opacity=0)
        hl_nb.layout_ok = True
        hl_un.layout_ok = True
        nb_pt = _cell_center(VERTS_NON_AUTO, OUTLINE_NEIGHBOR, center=(CMP_RIGHT_X, CMP_Y), scale=CMP_SCALE)
        lab_gw = T("Gene working", size=24, color=TEAL, weight=BOLD).move_to([0.0, -2.05, 0])
        arr_gw = Arrow(lab_gw.get_right() + RIGHT * 0.08, nb_pt + DL * 0.16,
                       color=TEAL, stroke_width=2.8, buff=0.05, max_tip_length_to_length_ratio=0.14)
        self.add(badge, tag, left_s, right_s, lh, rh, hl_nb, hl_un, lab_gw, arr_gw)

        # Trace large neighbor's dot & outline, then smaller unchanged cell
        self.at("still have")
        dot_ring = Circle(radius=0.18, stroke_color=TEAL, stroke_width=4.2, fill_opacity=0).move_to(nb_pt)
        self.play(Create(dot_ring), run_time=0.8)
        self.play(hl_nb.animate.set_stroke(GOLD, width=6.8), run_time=0.9)
        self.play(hl_un.animate.set_stroke(TEAL, width=6.8), run_time=0.9)

        # On "non-cell-autonomous": label outcome clearly (no signal arrow!)
        self.at("losing the gene")
        patch_ring = boundary_loop_mob(VERTS_NON_AUTO, PATCH_INDICES, center=(CMP_RIGHT_X, CMP_Y),
                                       scale=CMP_SCALE, color=MAGENTA, stroke_width=4.6)
        self.play(Create(patch_ring), run_time=1.3)
        self.at("non")
        lab_nca = T("Non-cell-autonomous", size=28, color=GOLD, weight=BOLD).move_to([CMP_RIGHT_X - 0.15, -3.05, 0])
        self.play(FadeIn(lab_nca), run_time=0.65)

        # On "if only": CUT (no morph) right panel to separate "Alternative outcome (schematic)"
        self.at("if only")
        alt_right = build_sheet(
            VERTS_AUTO, center=(CMP_RIGHT_X, CMP_Y), scale=CMP_SCALE,
            dot_colors={i: (MAGENTA if i in PATCH_INDICES else TEAL) for i in range(N_CELLS)},
            fill_colors={i: GOLD for i in PATCH_INDICES}, stroke_width=2.4
        )
        alt_rh = T("Alternative outcome", size=28, color=GOLD, weight=BOLD).move_to([CMP_RIGHT_X, 1.98, 0])
        self.remove(right_s, rh, hl_nb, dot_ring, patch_ring, lab_gw, arr_gw, lab_nca)
        self.add(alt_right, alt_rh)

        # Trace one small TEAL neighbor matching the unchanged cell
        alt_nb = _cell_poly(VERTS_AUTO, OUTLINE_NEIGHBOR, center=(CMP_RIGHT_X, CMP_Y),
                            scale=CMP_SCALE, stroke_color=TEAL, stroke_width=5.5, fill_opacity=0)
        alt_nb.layout_ok = True
        self.play(Create(alt_nb), run_time=0.8)

        self.at("cell")
        lab_ca = T("Cell-autonomous", size=28, color=GOLD, weight=BOLD).move_to([CMP_RIGHT_X - 0.15, -3.05, 0])
        self.play(FadeIn(lab_ca), run_time=0.65)

        # On "acting inside": trace a large mutant cell outline and its MAGENTA dot
        self.at("acting inside")
        alt_mut = _cell_poly(VERTS_AUTO, 1, center=(CMP_RIGHT_X, CMP_Y),
                             scale=CMP_SCALE, stroke_color=MAGENTA, stroke_width=6.0, fill_opacity=0)
        alt_mut.layout_ok = True
        alt_mut_pt = _cell_center(VERTS_AUTO, 1, center=(CMP_RIGHT_X, CMP_Y), scale=CMP_SCALE)
        alt_dot_ring = Circle(radius=0.18, stroke_color=MAGENTA, stroke_width=4.2, fill_opacity=0).move_to(alt_mut_pt)
        self.play(Create(alt_mut), Create(alt_dot_ring), run_time=1.0)
        self.finish()


class S10GradSpacing(SpokenScene):
    def construct(self):
        # Start badge at College, hop to Graduate on "what could fool"
        badge = level_badge(2)
        tag = scope_tag("schematic")
        center = (0.3, -0.15)
        sc = 0.88

        sheet = build_sheet(VERTS_NORMAL, center=center, scale=sc,
                            dot_colors={i: TEAL for i in range(N_CELLS)}, stroke_width=2.2)
        self.add(badge, tag, sheet)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # Two touching founder cells (cell 0 and cell 1) get marked together
        self.at("two neighboring")
        f1, f2 = 0, 1
        self.play(
            sheet.polys[f1].animate.set_fill(GOLD, opacity=0.72),
            sheet.dots[f1].animate.set_color(MAGENTA),
            sheet.polys[f2].animate.set_fill(GOLD, opacity=0.72),
            sheet.dots[f2].animate.set_color(MAGENTA),
            run_time=0.65,
        )

        # Divide both into two adjacent distinct groups (temp outlines differentiate them)
        self.at("descendants")
        grp1 = {0, 4, 5, 6}
        grp2 = {1, 2, 3}
        self.play(
            *[sheet.polys[i].animate.set_fill(GOLD, opacity=0.72) for i in (grp1 | grp2)],
            *[sheet.dots[i].animate.set_color(MAGENTA) for i in (grp1 | grp2)],
            run_time=0.75,
        )
        out1 = boundary_loop_mob(VERTS_NORMAL, grp1, center=center, scale=sc, color=TEXT, stroke_width=4.0)
        out2 = boundary_loop_mob(VERTS_NORMAL, grp2, center=center, scale=sc, color=TEAL, stroke_width=4.0)
        self.play(Create(out1), Create(out2), run_time=0.55)

        # Remove temp outlines so the two groups look like one continuous patch
        self.at("look like one")
        lab_one = T("Clones look like one", size=26, color=GOLD, weight=BOLD).move_to([4.95, 0.25, 0])
        self.play(FadeOut(out1), FadeOut(out2), FadeIn(lab_one), run_time=0.6)

        # On "sparsely": reset to sparse isolated single marked cells
        self.at("sparsely")
        sparse_s = build_sheet(
            VERTS_NORMAL, center=center, scale=sc,
            dot_colors={i: (MAGENTA if i in SCATTERED_INDICES else TEAL) for i in range(N_CELLS)},
            fill_colors={i: GOLD for i in SCATTERED_INDICES}, stroke_width=2.2
        )
        self.play(FadeOut(lab_one), FadeOut(sheet), FadeIn(sparse_s), run_time=0.7)

        # On "close pairs": highlight one close pair (e.g. cells 0 and 10) and label
        self.at("close pairs")
        p_a = _cell_poly(VERTS_NORMAL, 0, center=center, scale=sc, stroke_color=TEXT, stroke_width=4.5, fill_opacity=0)
        p_b = _cell_poly(VERTS_NORMAL, 10, center=center, scale=sc, stroke_color=TEXT, stroke_width=4.5, fill_opacity=0)
        p_a.layout_ok = True
        p_b.layout_ok = True
        line_pair = Line(
            _cell_center(VERTS_NORMAL, 0, center=center, scale=sc),
            _cell_center(VERTS_NORMAL, 10, center=center, scale=sc),
            stroke_color=TEXT, stroke_width=3.2
        )
        lab_check = T("Check early spacing", size=28, color=TEAL, weight=BOLD).move_to([4.45, 0.9, 0])
        self.play(Create(p_a), Create(p_b), Create(line_pair), FadeIn(lab_check), run_time=0.7)
        self.finish()


class S11GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        center = (0.3, -0.15)
        sc = 0.85

        # 1. Gene check: patch with hidden dots, then reveal MAGENTA vs TEAL independently
        sheet = build_sheet(
            VERTS_NORMAL, center=center, scale=sc,
            dot_colors={i: (MAGENTA if i in PATCH_INDICES else TEAL) for i in range(N_CELLS)},
            fill_colors={i: GOLD for i in PATCH_INDICES},
            show_dots=set(), stroke_width=2.2
        )
        lab_1 = T("Gene check", size=30, color=GOLD, weight=BOLD).move_to([0.3, 2.75, 0])
        self.add(badge, tag, sheet, lab_1)

        self.at("marked cells")
        self.play(*[sheet.dots[i].animate.set_opacity(1.0) for i in PATCH_INDICES], run_time=0.55)
        self.at("neighbors")
        self.play(*[sheet.dots[i].animate.set_opacity(1.0) for i in (NEIGHBOR_INDICES | DISTANT_INDICES)], run_time=0.6)

        # 2. No trigger: all TEAL, no GOLD fill; stray GOLD mark appears with hidden dot
        self.at("without the trigger")
        no_trig = build_sheet(VERTS_NORMAL, center=center, scale=sc,
                              dot_colors={i: TEAL for i in range(N_CELLS)}, stroke_width=2.2)
        lab_2 = T("No trigger", size=30, color=TEAL, weight=BOLD).move_to([0.3, 2.75, 0])
        self.play(FadeOut(sheet), swap(lab_1, lab_2, run_time=0.5), FadeIn(no_trig), run_time=0.6)

        self.at("stray marks")
        stray_idx = 12
        stray_pt = _cell_center(VERTS_NORMAL, stray_idx, center=center, scale=sc)
        lab_stray = T("Unwanted mark", size=26, color=GOLD, weight=BOLD).move_to([4.6, 0.75, 0])
        lab_unk = T("Gene status unknown", size=24, color=TEXT).move_to([4.6, 0.1, 0])
        arr_s = Arrow(lab_stray.get_left() + LEFT * 0.1, stray_pt + RIGHT * 0.16,
                      color=GOLD, stroke_width=2.8, buff=0.05, max_tip_length_to_length_ratio=0.14)
        self.play(
            no_trig.polys[stray_idx].animate.set_fill(GOLD, opacity=0.72),
            no_trig.dots[stray_idx].animate.set_opacity(0.0),
            FadeIn(lab_stray), FadeIn(lab_unk), GrowArrow(arr_s),
            run_time=0.65,
        )

        # 3. Mark only, gene working: side-by-side matched with unchanged sheet
        self.at("mark cells without")
        self.play(FadeOut(no_trig), FadeOut(lab_stray), FadeOut(lab_unk), FadeOut(arr_s), run_time=0.4)
        lab_3 = T("Mark only, gene working", size=28, color=GOLD, weight=BOLD).move_to([0.3, 2.75, 0])
        un_s = build_sheet(VERTS_NORMAL, center=(CMP_LEFT_X, CMP_Y), scale=CMP_SCALE,
                           dot_colors={i: TEAL for i in range(N_CELLS)}, stroke_width=2.0)
        mo_s = build_sheet(VERTS_NORMAL, center=(CMP_RIGHT_X, CMP_Y), scale=CMP_SCALE,
                           dot_colors={i: TEAL for i in range(N_CELLS)},
                           fill_colors={i: GOLD for i in PATCH_INDICES}, stroke_width=2.0)
        self.play(swap(lab_2, lab_3, run_time=0.45), FadeIn(un_s), FadeIn(mo_s), run_time=0.55)

        # On "if not": hypothetical enlargement failure on a marked working-gene cell
        self.at("if not")
        t_fail = ValueTracker(0.0)
        live_fail = build_live_sheet(
            VERTS_NORMAL, VERTS_AUTO, t_fail, center=(CMP_RIGHT_X, CMP_Y), scale=CMP_SCALE,
            dot_colors={i: TEAL for i in range(N_CELLS)},
            fill_colors={i: GOLD for i in PATCH_INDICES}, stroke_width=2.0
        )
        self.remove(mo_s)
        self.add(live_fail)
        lab_warn = T("Marking affects growth?", size=26, color=GOLD, weight=BOLD).move_to([CMP_RIGHT_X - 0.65, -2.95, 0])
        self.play(t_fail.animate.set_value(1.0), FadeIn(lab_warn), run_time=0.9, rate_func=smooth)
        self.finish()


class S12GradUnlocked(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        center_full = (0.3, -0.15)
        center_left = (-3.15, -0.35)
        sc_full = 0.78
        sc_left = 0.56

        sheet = build_sheet(
            VERTS_NON_AUTO, center=center_full, scale=sc_full,
            dot_colors={i: (MAGENTA if i in PATCH_INDICES else TEAL) for i in range(N_CELLS)},
            fill_colors={i: GOLD for i in PATCH_INDICES}, stroke_width=2.0
        )
        self.add(badge, tag, sheet)
        self.play(
            sheet.animate.scale(sc_left / sc_full).move_to([center_left[0], center_left[1], 0]),
            run_time=0.65,
            rate_func=smooth,
        )

        # 1. Cell roles (two differently shaped cells)
        self.at("roles")
        c_tall = RoundedRectangle(corner_radius=0.14, width=0.44, height=0.96, stroke_color=TEXT,
                                  stroke_width=2.4, fill_color=GOLD, fill_opacity=0.80).move_to([0.95, 1.55, 0])
        c_flat = RoundedRectangle(corner_radius=0.14, width=0.96, height=0.40, stroke_color=TEXT,
                                  stroke_width=2.4, fill_color=TEAL, fill_opacity=0.72).move_to([1.85, 1.55, 0])
        ic1 = VGroup(c_tall, Dot(c_tall.get_center(), radius=0.055, color=MAGENTA),
                     c_flat, Dot(c_flat.get_center(), radius=0.055, color=TEAL))
        lb1 = T("Cell roles", size=26, color=TEXT).move_to([2.70, 1.55, 0], aligned_edge=LEFT)
        self.play(FadeIn(ic1), FadeIn(lb1), run_time=0.45)

        # 2. Tissue alignment (row of cells with aligned short directional strokes)
        self.at("align")
        ic2 = VGroup()
        for k in range(4):
            sq = Square(side_length=0.46, stroke_color=TEXT, stroke_width=2.0,
                        fill_color=(GOLD if k == 1 else CELL_FILL_UNMARKED), fill_opacity=(0.80 if k == 1 else 0.92)).move_to([0.65 + k * 0.48, 0.0, 0])
            st = Line(sq.get_center() + LEFT * 0.14, sq.get_center() + RIGHT * 0.14, stroke_color=TEAL, stroke_width=3.5)
            ic2.add(VGroup(sq, st))
        lb2 = T("Tissue alignment", size=26, color=TEXT).move_to([2.70, 0.0, 0], aligned_edge=LEFT)
        self.play(FadeIn(ic2), FadeIn(lb2), run_time=0.45)

        # 3. Nerve cell remodeling (retract one branch tip on "branches")
        self.at("nerve cells")
        ic3 = _mini_neuron([1.00, -1.55])
        lb3 = T("Nerve cell remodeling", size=26, color=TEXT).move_to([2.70, -1.55, 0], aligned_edge=LEFT)
        self.play(FadeIn(ic3), FadeIn(lb3), run_time=0.45)

        self.at("branches")
        b_start = ic3.retract_branch.get_start()
        b_short = b_start + (ic3.retract_branch.get_end() - b_start) * 0.35
        self.play(ic3.retract_branch.animate.put_start_and_end_on(b_start, b_short), run_time=0.65)
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        # Return to College prediction outcome on the right, expand badge to HopLadder on left
        tag = scope_tag("schematic")
        rc = (3.45, -0.25)
        rsc = 0.72
        sheet = build_sheet(
            VERTS_NON_AUTO, center=rc, scale=rsc,
            dot_colors={i: (MAGENTA if i in PATCH_INDICES else TEAL) for i in range(N_CELLS)},
            fill_colors={i: GOLD for i in PATCH_INDICES}, stroke_width=2.0
        )
        badge = level_badge(3)
        lad = HopLadder(
            [{"level": name} for name in LEVEL_NAMES],
            here=3, x=-5.65, y_bottom=-2.45, spacing=1.45, text_w=5.0,
            hex_h=0.62, level_size=22, title_size=24, note_size=22
        )
        self.add(tag, sheet, badge)
        self.play(ReplacementTransform(badge, lad), run_time=0.7)

        # Rung cues per TASK.md (single words, first occurrence)
        self.at("genetic")
        self.play(FadeIn(lad.fill(0, RUNG_TITLES[0])), run_time=0.45)
        self.at("show")
        self.play(FadeIn(lad.fill(1, RUNG_TITLES[1])), run_time=0.45)
        self.at("need")
        self.play(FadeIn(lad.fill(2, RUNG_TITLES[2])), run_time=0.45)
        self.at("gene")
        self.play(FadeIn(lad.fill(3, RUNG_TITLES[3])), run_time=0.45)

        # On "comparing": outline one mutant cell and its touching neighbor
        self.at("comparing")
        hl_m = _cell_poly(VERTS_NON_AUTO, 1, center=rc, scale=rsc, stroke_color=MAGENTA, stroke_width=5.0, fill_opacity=0)
        hl_n = _cell_poly(VERTS_NON_AUTO, OUTLINE_NEIGHBOR, center=rc, scale=rsc, stroke_color=TEAL, stroke_width=5.0, fill_opacity=0)
        hl_m.layout_ok = True
        hl_n.layout_ok = True
        self.play(Create(hl_m), Create(hl_n), run_time=0.6)
        self.finish()


class S14End(EndCard):
    LINE = "Genetic mosaics show which cells need a gene\nby comparing mutant patches with normal neighbors."
