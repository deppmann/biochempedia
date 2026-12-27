"""Serial-Section Electron Microscopy and Connectomics (ladder film, 15 scenes).

COLOUR MAP (one colour per concept for the whole film; never reused):
  BG          dark background (from bp_style)
  TEXT        #F1F5F9  primary ink, labels, ladder rails/rungs, contact rings, manual check outlines
  TISSUE_GRAY #8C96A5  schematic brain tissue cube, pale background branches, neutral EM slices
  TEAL        #3FB8C0  neuron A / primary highlighted branch
  AMBER       #E68A3E  neuron B / second highlighted branch (distinct from GOLD)
  PURPLE      #A678E2  neuron C / third highlighted branch
  GOLD        #D4A843  ONLY: (a) level badge/HopLadder current rung & label, (b) vesicles & chemical synapses (s06+)
  GREEN       #4ADE80  ONLY: live neural activity pulses & waveforms (s11 only; never s10)
  RED         #F87171  ONLY: error flags (split/merge/flag for review) in s10 (never s09 X, never s11 blocker)
  SLATE       #475569  blocking bar ('block path') in s11
  NEUTRAL_BLU #7CA4C7  neutral non-neuron structures in s05 embryo cluster & s12 nanoscale cell map (never TEAL/AMBER)
  DARK_EM     #1A2129  grayscale EM slice background

WORLD Picture (carried across scenes):
  A 3D schematic cube of brain tissue at center-left packed with pale GRAY branches around three
  distinct mathematically defined 3D nerve branches: A (TEAL), B (AMBER), and C (PURPLE).
  Cross-sections on every slice are computed analytically by intersecting the exact 3D branch curves
  with the slice plane z = z_s.

WHAT CHANGES (spoken scenes):
  s00_g7_hook       Schematic 3D tissue cube slowly rotates in perspective so tangled TEAL/AMBER/PURPLE
                    branches shift in depth; '?' chip arrives on the question.
  s02_g7_analogy    Parallel cut planes sweep down the cube; one thin slice slides out showing computed
                    oval cross-sections; consecutive slices stream into an aligned stack while counter
                    ticks up to 'thousands of slices' and 3D branches fuse back from the stack.
  s03_hs_slicing    Hex hops G7->HS. Computed sine-wave zoom contrasts broad light wave blurring two
                    lines vs tight electron wave resolving them. Beam scans top face producing grayscale
                    digital slice at right; blade shaves top layer away; cycle repeats 3x in register.
  s04_hs_connectome Aligned EM slice stack at left. Single TEAL contour traces slice 1 then slice 2;
                    automated segmentation fills all profiles in parallel across stack; 2D profiles
                    extrude smoothly into 3D trees A/B/C among gray neighbors; dashed contact rings appear.
  s05_hs_uses       Small slice stack feeds three compact labeled objects popping in per clause:
                    neuroscientist circuit, dividing cell (gray/white vesicles), embryo cluster (gray/blue).
  s06_col_readout   Hex hops HS->Col. Zoom into A-B grayscale slice: bare contact stays dashed white,
                    GOLD vesicle cluster at thickened patch becomes chemical synapse; A-C inset briefly.
                    Slice marker scrolls through stack, grouping multi-slice synapses so tally ticks once each.
  s07_col_predict   Pull back to 3D A/B/C branches: 20 GOLD synapse dots populate A->B and 5 along A->C
                    with tally rows filling to 20 and 5; question card asks '20 vs 5 synapses: 4x stronger drive?'.
  s09_col_answer    3D branches shrink to upper-left reference inset; comparison panel builds 20 / 5 = 4,
                    dims '4x drive?' with GRAY 'not proven' tag, reveals dimmed 'strength ?' and
                    'sign: excite / inhibit ?' gauges under GOLD 'synapse count', underlines 'assumption'.
  s10_grad_errors   Hex hops Col->Grad. Side-by-side TEAL/AMBER slice stack develops a RED split error
                    (upper left) and RED merge error (lower right). White manual-check sweep outlines
                    continuous segments, bridges split with dashed uncertain line, flags both errors RED.
  s11_grad_function Tissue block rewinds intact: GREEN activity pulses flash along A and B locking
                    schematic waveform badges; same block slices & rebuilds carrying waveforms over;
                    separate live test copy uses SLATE 'block path' bar, dropping AMBER waveform (not to 0).
  s12_grad_enabled  Small slice stack feeds three compact labeled objects per clause: whole-brain
                    network cube, 3 distinct neuron silhouettes (cell-type catalogs), nanoscale cell cutaway.
  s13_close         Corner badge expands into full HopLadder at left while 3D tissue block rotates at right;
                    each rung fills on its spoken cue.
"""

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ film palette
TISSUE_GRAY = "#8C96A5"
DARK_EM = "#1B222C"
AMBER = "#E68A3E"
PURPLE = "#A678E2"
GREEN_ACT = "#4ADE80"
RED_ERR = "#F87171"
SLATE_BLK = "#475569"
NEUTRAL_BLU = "#7CA4C7"
MEMB_DARK = "#0F141B"
MEMB_LINE = "#CBD5E1"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Stack slices to rebuild 3D branches",
    "Image with electrons and outline cells",
    "Count synapses, not their strength",
    "Check errors; know the limit",
]

# Badge box: x -6.3..-3.6, y 1.7..3.5 (per TASK.md)
BADGE_X = -6.08
BADGE_Y0 = 2.02
BADGE_SPACING = 0.36
BADGE_HALF = 0.16


def _badge_rung_y(idx):
    return BADGE_Y0 + idx * BADGE_SPACING


def level_badge(level_index, label_text=None):
    """Mini HopLadder badge at top-left, identical size and place in every scene."""
    if label_text is None:
        label_text = LEVEL_NAMES[level_index]
    top_y = _badge_rung_y(3) + 0.24
    bot_y = _badge_rung_y(0) - 0.16
    rails = VGroup(
        Line([BADGE_X - BADGE_HALF, bot_y, 0], [BADGE_X - BADGE_HALF, top_y, 0], color=TEXT, stroke_width=2.5),
        Line([BADGE_X + BADGE_HALF, bot_y, 0], [BADGE_X + BADGE_HALF, top_y, 0], color=TEXT, stroke_width=2.5),
    )
    rungs = VGroup(*[
        Line([BADGE_X - BADGE_HALF, _badge_rung_y(i), 0], [BADGE_X + BADGE_HALF, _badge_rung_y(i), 0],
             color=TEXT, stroke_width=3)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True
    gold_rung = Line(
        [BADGE_X - BADGE_HALF * 0.85, _badge_rung_y(level_index), 0],
        [BADGE_X + BADGE_HALF * 0.85, _badge_rung_y(level_index), 0],
        color=GOLD, stroke_width=4.5,
    )
    gold_rung.layout_ok = True
    hx = hex_mascot(0.36)
    hx.move_to([BADGE_X, _badge_rung_y(level_index) + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True
    lbl = T(label_text, size=32, color=GOLD, weight=BOLD)
    lbl.move_to([BADGE_X + BADGE_HALF + 0.20, _badge_rung_y(level_index) + 0.04, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold_rung, hx, lbl)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_rung
    g.hex = hx
    g.label = lbl
    return g


def animate_badge_hop(scene, badge, new_level, run_time=0.6):
    """Hex hops up one rung on the badge with gold moving up and label cleanly replaced."""
    old_lbl = badge.label
    new_y = _badge_rung_y(new_level)
    new_hx_pos = np.array([BADGE_X, new_y + badge.hex.height / 2 + 0.03, 0])
    new_lbl = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_lbl.move_to([BADGE_X + BADGE_HALF + 0.20, new_y + 0.04, 0], aligned_edge=LEFT)
    badge.remove(old_lbl)
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(new_hx_pos),
        badge.gold.animate.move_to([BADGE_X, new_y, 0]),
        FadeOut(old_lbl, run_time=run_time * 0.45),
        run_time=run_time * 0.75,
    )
    scene.remove(old_lbl)
    scene.play(FadeIn(new_lbl, run_time=0.22))
    badge.add(new_lbl)
    badge.label = new_lbl
    scene.play(
        badge.animate.scale(1.12),
        rate_func=there_and_back,
        run_time=0.22,
    )


# ------------------------------------------------------------------ 3D schematic tissue cube model
# All branches are defined parametrically in local cube coordinates u, v, w in [-1, 1].
# Projection: rotate around Y by yaw, tilt around X by pitch, orthographic projection.
def _rot_proj(pts, center, scale, yaw=0.45, pitch=0.32):
    """Project (N, 3) points in local coords [-1,1]^3 to 2D scene coordinates."""
    cy, sy = np.cos(yaw), np.sin(yaw)
    cp, sp = np.cos(pitch), np.sin(pitch)
    # Rotate around Y then X
    x = pts[:, 0] * cy + pts[:, 2] * sy
    z1 = -pts[:, 0] * sy + pts[:, 2] * cy
    y = pts[:, 1] * cp - z1 * sp
    z = pts[:, 1] * sp + z1 * cp
    # Slight perspective
    persp = 1.0 / (1.0 - 0.14 * z)
    out = np.zeros((len(pts), 3))
    out[:, 0] = center[0] + scale * x * persp
    out[:, 1] = center[1] + scale * y * persp
    out[:, 2] = 0.0
    return out, z


def _branch_A(t):
    """Primary TEAL branch (with a fork near t=0.55) in [-1,1]^3, parameterized by w (vertical/depth)."""
    u = -0.35 + 0.55 * np.sin(t * PI * 1.15 - 0.4) + 0.12 * t
    v = -0.25 + 0.45 * np.cos(t * PI * 1.3)
    w = -0.92 + 1.84 * t
    return np.stack([u, w, v], axis=1)


def _branch_A_fork(t):
    """Forked side branch off A (starts near t=0.48 of main A)."""
    base = _branch_A(np.array([0.48]))[0]
    u = base[0] + 0.52 * t + 0.08 * np.sin(t * PI)
    w = base[1] + 0.38 * t
    v = base[2] + 0.28 * np.sin(t * PI * 0.8)
    return np.stack([u, w, v], axis=1)


def _branch_B(t):
    """AMBER branch curving close to A near middle."""
    u = 0.36 - 0.48 * np.sin(t * PI * 1.05 + 0.25)
    v = 0.22 - 0.38 * np.sin(t * PI * 1.4 - 0.3)
    w = -0.92 + 1.84 * t
    return np.stack([u, w, v], axis=1)


def _branch_C(t):
    """PURPLE branch winding across the back-left side."""
    u = -0.58 + 0.42 * np.cos(t * PI * 1.2 + 0.5)
    v = 0.45 - 0.72 * t + 0.18 * np.sin(t * PI * 2.0)
    w = -0.90 + 1.80 * t
    return np.stack([u, w, v], axis=1)


def _bg_branches(seed=7, count=14):
    """Deterministic pale GRAY background branches inside [-0.92, 0.92]^3."""
    rng = np.random.default_rng(seed)
    ts = np.linspace(0, 1, 24)
    paths = []
    for _ in range(count):
        u0, v0 = rng.uniform(-0.82, 0.82, 2)
        au, av = rng.uniform(0.15, 0.42, 2)
        pu, pv = rng.uniform(0, TAU, 2)
        fu, fv = rng.uniform(0.6, 1.4, 2)
        w0 = rng.uniform(-0.92, -0.45)
        w1 = rng.uniform(0.45, 0.92)
        u = np.clip(u0 + au * np.sin(ts * PI * fu + pu), -0.9, 0.9)
        v = np.clip(v0 + av * np.cos(ts * PI * fv + pv), -0.9, 0.9)
        w = w0 + (w1 - w0) * ts
        paths.append(np.stack([u, w, v], axis=1))
    return paths


CUBE_VERTS = np.array([
    [-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1],
    [-1, -1, 1],  [1, -1, 1],  [1, 1, 1],  [-1, 1, 1],
], dtype=float)

CUBE_EDGES = [
    (0, 1), (1, 2), (2, 3), (3, 0),
    (4, 5), (5, 6), (6, 7), (7, 4),
    (0, 4), (1, 5), (2, 6), (3, 7),
]

CUBE_FACES = [
    (0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4),
    (2, 3, 7, 6), (1, 2, 6, 5), (0, 3, 7, 4),
]

TS_MAIN = np.linspace(0, 1, 44)
TS_FORK = np.linspace(0, 1, 24)
BG_PATHS = _bg_branches(seed=7, count=14)
PATH_A = _branch_A(TS_MAIN)
PATH_AF = _branch_A_fork(TS_FORK)
PATH_B = _branch_B(TS_MAIN)
PATH_C = _branch_C(TS_MAIN)


def build_tissue_cube(center, scale=2.05, yaw=0.45, pitch=0.30, fill_op=0.07,
                      show_bg=True, highlight_op=1.0, stroke_scale=1.0):
    """Build a schematic 3D brain tissue cube with tangled gray + TEAL/AMBER/PURPLE branches."""
    cv, cz = _rot_proj(CUBE_VERTS, center, scale, yaw, pitch)
    faces = VGroup()
    for fi in sorted(CUBE_FACES, key=lambda f: np.mean(cz[list(f)])):
        poly = Polygon(*[cv[i] for i in fi], stroke_width=0, fill_color=TISSUE_GRAY, fill_opacity=fill_op)
        faces.add(poly)
    edges = VGroup()
    for a, b in CUBE_EDGES:
        em = 0.5 * (cz[a] + cz[b])
        op = 0.35 + 0.5 * np.clip((em + 1.0) / 2.0, 0, 1)
        ln = Line(cv[a], cv[b], color=TISSUE_GRAY, stroke_width=2.0 * stroke_scale, stroke_opacity=op)
        edges.add(ln)
    bg_g = VGroup()
    if show_bg:
        for p in BG_PATHS:
            pp, _ = _rot_proj(p, center, scale, yaw, pitch)
            vm = VMobject(stroke_color=TISSUE_GRAY, stroke_width=2.2 * stroke_scale, stroke_opacity=0.32, fill_opacity=0)
            vm.set_points_smoothly(pp)
            bg_g.add(vm)

    def _mk_branch(path, col, w):
        pp, _ = _rot_proj(path, center, scale, yaw, pitch)
        vm = VMobject(stroke_color=col, stroke_width=w * stroke_scale, stroke_opacity=highlight_op, fill_opacity=0)
        vm.set_points_smoothly(pp)
        return vm

    b_c = _mk_branch(PATH_C, PURPLE, 8.5)
    b_b = _mk_branch(PATH_B, AMBER, 9.0)
    b_a = _mk_branch(PATH_A, TEAL, 10.5)
    b_af = _mk_branch(PATH_AF, TEAL, 8.0)

    g = VGroup(faces, bg_g, b_c, b_b, b_a, b_af, edges)
    g.faces, g.edges, g.bg = faces, edges, bg_g
    g.branch_a, g.branch_af, g.branch_b, g.branch_c = b_a, b_af, b_b, b_c
    return g


def _cross_sections_at_y(y_val):
    """Return exact (u, v) intersection points of A, A_fork, B, C, and bg branches at local y = y_val."""
    def _interp(path, yv):
        ys = path[:, 1]
        if yv < ys.min() or yv > ys.max():
            return None
        idx = int(np.searchsorted(ys, yv))
        if idx == 0:
            return path[0, [0, 2]]
        if idx >= len(ys):
            return path[-1, [0, 2]]
        y0, y1 = ys[idx - 1], ys[idx]
        f = 0.0 if abs(y1 - y0) < 1e-9 else (yv - y0) / (y1 - y0)
        p = path[idx - 1] * (1 - f) + path[idx] * f
        return np.array([p[0], p[2]])

    out = {"A": [], "B": [], "C": [], "bg": []}
    pa = _interp(PATH_A, y_val)
    if pa is not None:
        out["A"].append(pa)
    paf = _interp(PATH_AF, y_val)
    if paf is not None:
        out["A"].append(paf)
    pb = _interp(PATH_B, y_val)
    if pb is not None:
        out["B"].append(pb)
    pc = _interp(PATH_C, y_val)
    if pc is not None:
        out["C"].append(pc)
    for bp in BG_PATHS:
        q = _interp(bp, y_val)
        if q is not None:
            out["bg"].append(q)
    return out


def make_em_slice_card(y_val, center, w=2.2, h=1.8, show_color=False, color_alpha=1.0,
                       skew=0.18, outline_only=False, highlight_a=False):
    """Build one schematic grayscale EM slice card showing exact branch intersections at local y_val."""
    c = np.array(center, dtype=float)
    # Slight parallelogram perspective for stacked feel
    corners = [
        c + np.array([-w / 2 + skew, h / 2, 0]),
        c + np.array([w / 2 + skew, h / 2, 0]),
        c + np.array([w / 2 - skew, -h / 2, 0]),
        c + np.array([-w / 2 - skew, -h / 2, 0]),
    ]
    plate = Polygon(*corners, stroke_color=TISSUE_GRAY, stroke_width=2.0,
                    fill_color=DARK_EM, fill_opacity=0.92)
    plate.layout_ok = True

    def _to_plate(uv):
        # uv in [-1, 1] x [-1, 1] -> skewed plate coords
        fx, fy = uv[0] * 0.45, uv[1] * 0.42
        return c + np.array([fx * w + fy * (2 * skew), fy * h, 0])

    cs = _cross_sections_at_y(y_val)
    shapes = VGroup()
    for q in cs["bg"]:
        e = Ellipse(width=0.16, height=0.12, stroke_color=MEMB_LINE, stroke_width=1.4,
                    fill_color=TISSUE_GRAY if show_color else "#4A5568",
                    fill_opacity=0.35 * color_alpha if show_color else 0.45)
        e.move_to(_to_plate(q))
        e.layout_ok = True
        shapes.add(e)

    for key, col, rx, ry in [("C", PURPLE, 0.24, 0.17), ("B", AMBER, 0.26, 0.19), ("A", TEAL, 0.28, 0.20)]:
        for q in cs[key]:
            if show_color:
                fill_c = col
                fill_op = 0.0 if outline_only else 0.55 * color_alpha
                str_c = col
                str_w = 2.6
            elif highlight_a and key == "A":
                fill_c = "#5C6878"
                fill_op = 0.55
                str_c = TEAL
                str_w = 3.2
            else:
                fill_c = "#5C6878"
                fill_op = 0.58
                str_c = MEMB_LINE
                str_w = 2.0
            e = Ellipse(width=rx * w / 2.2, height=ry * h / 1.8, stroke_color=str_c,
                        stroke_width=str_w, fill_color=fill_c, fill_opacity=fill_op)
            e.move_to(_to_plate(q))
            e.layout_ok = True
            shapes.add(e)

    g = VGroup(plate, shapes)
    g.plate = plate
    g.shapes = shapes
    return g


def build_mini_slice_stack(center, n=5, w=1.45, h=1.15, dy=0.22):
    """Compact schematic stack of grayscale EM slices for s05 and s12."""
    g = VGroup()
    ys = np.linspace(-0.75, 0.75, n)
    for i, yv in enumerate(ys):
        c = np.array(center) + UP * ((i - (n - 1) / 2) * dy) + RIGHT * ((i - (n - 1) / 2) * 0.06)
        s = make_em_slice_card(yv, c, w=w, h=h, skew=0.14)
        g.add(s)
    return g


def build_reconstructed_trees(x0=-1.6, x1=4.2, y_center=-0.25, y_scale=2.05, show_contacts=False):
    """3D branching trees A (TEAL), B (AMBER), C (PURPLE) extruded horizontally from stack axis."""
    def _map_pts(path):
        # map local y in [-1, 1] -> x0..x1, local u -> y, subtle v offset
        xs = x0 + (path[:, 1] + 1.0) / 2.0 * (x1 - x0)
        ys = y_center + (path[:, 0] * 0.85 + path[:, 2] * 0.25) * y_scale
        return np.stack([xs, ys, np.zeros_like(xs)], axis=1)

    bg_g = VGroup()
    for bp in BG_PATHS[:8]:
        vm = VMobject(stroke_color=TISSUE_GRAY, stroke_width=2.5, stroke_opacity=0.25, fill_opacity=0)
        vm.set_points_smoothly(_map_pts(bp))
        vm.layout_ok = True
        bg_g.add(vm)

    t_c = VMobject(stroke_color=PURPLE, stroke_width=8.5, fill_opacity=0)
    t_c.set_points_smoothly(_map_pts(PATH_C))
    t_b = VMobject(stroke_color=AMBER, stroke_width=9.5, fill_opacity=0)
    t_b.set_points_smoothly(_map_pts(PATH_B))
    t_a = VMobject(stroke_color=TEAL, stroke_width=10.5, fill_opacity=0)
    t_a.set_points_smoothly(_map_pts(PATH_A))
    t_af = VMobject(stroke_color=TEAL, stroke_width=8.0, fill_opacity=0)
    t_af.set_points_smoothly(_map_pts(PATH_AF))

    contacts = VGroup()
    if show_contacts:
        for t_idx in (16, 26, 33):
            pa = _map_pts(PATH_A)[t_idx]
            pb = _map_pts(PATH_B)[t_idx]
            mid = 0.5 * (pa + pb)
            ring = DashedVMobject(Circle(radius=0.26, color=TEXT, stroke_width=2.5).move_to(mid), num_dashes=10)
            q = T("?", size=22, color=TEXT, weight=BOLD).move_to(mid)
            q.layout_ok = True
            ring.layout_ok = True
            contacts.add(VGroup(ring, q))

    g = VGroup(bg_g, t_c, t_b, t_a, t_af, contacts)
    g.bg, g.a, g.af, g.b, g.c, g.contacts = bg_g, t_a, t_af, t_b, t_c, contacts
    return g


# ------------------------------------------------------------------ shared helpers for s07/s08
def build_abc_synapse_view(y_shift=-0.2):
    """Build the clean A->B (20) and A->C (5) schematic neuron branches for s07 and s08."""
    # Distinct clean curves meeting along A->B and A->C so all 20 and 5 gold dots read clearly
    a_pts = [np.array([-5.8, -0.3 + y_shift, 0]), np.array([-3.0, -0.15 + y_shift, 0]),
             np.array([-0.5, -0.05 + y_shift, 0]), np.array([1.2, -0.1 + y_shift, 0])]
    b_pts = [np.array([-5.1, 1.05 + y_shift, 0]), np.array([-2.6, 0.8 + y_shift, 0]),
             np.array([-0.4, 0.65 + y_shift, 0]), np.array([1.3, 0.55 + y_shift, 0])]
    c_pts = [np.array([-4.5, -1.55 + y_shift, 0]), np.array([-2.3, -1.25 + y_shift, 0]),
             np.array([-0.5, -1.05 + y_shift, 0]), np.array([1.0, -1.0 + y_shift, 0])]

    la = VMobject(stroke_color=TEAL, stroke_width=10).set_points_smoothly(a_pts)
    lb = VMobject(stroke_color=AMBER, stroke_width=9).set_points_smoothly(b_pts)
    lc = VMobject(stroke_color=PURPLE, stroke_width=8).set_points_smoothly(c_pts)

    lab_a = T("A", size=32, color=TEAL, weight=BOLD).next_to(la.get_left(), LEFT, buff=0.22)
    lab_b = T("B", size=32, color=AMBER, weight=BOLD).next_to(lb.get_left(), LEFT, buff=0.22)
    lab_c = T("C", size=32, color=PURPLE, weight=BOLD).next_to(lc.get_left(), LEFT, buff=0.22)

    # 20 GOLD synapses spaced distinctly between A and B (two staggered rows of 10 along contact zone)
    dots_ab = VGroup()
    for i in range(20):
        u = 0.08 + 0.84 * (i / 19.0)
        pa = la.point_from_proportion(u)
        pb = lb.point_from_proportion(u)
        frac = 0.36 if i % 2 == 0 else 0.64
        p = pa * (1 - frac) + pb * frac
        d = Dot(p, radius=0.095, color=GOLD, stroke_color=TEXT, stroke_width=1.0)
        d.layout_ok = True
        dots_ab.add(d)

    # 5 GOLD synapses spaced distinctly between A and C
    dots_ac = VGroup()
    for i in range(5):
        u = 0.16 + 0.68 * (i / 4.0)
        pa = la.point_from_proportion(u)
        pc = lc.point_from_proportion(u)
        p = 0.5 * (pa + pc)
        d = Dot(p, radius=0.105, color=GOLD, stroke_color=TEXT, stroke_width=1.0)
        d.layout_ok = True
        dots_ac.add(d)

    g = VGroup(lc, lb, la, lab_a, lab_b, lab_c)
    g.la, g.lb, g.lc = la, lb, lc
    g.dots_ab, g.dots_ac = dots_ab, dots_ac
    return g


def build_tally_panel(ab_text="—", ac_text="—", center=(4.2, -0.35, 0)):
    box = RoundedRectangle(corner_radius=0.16, width=4.0, height=2.5,
                           stroke_color=TISSUE_GRAY, stroke_width=2.5,
                           fill_color=DARK_EM, fill_opacity=0.92).move_to(center)
    ttl = T("synapse tally", size=28, color=GOLD, weight=BOLD).move_to([box.get_center()[0], box.get_top()[1] - 0.42, 0])
    rule = Line([box.get_left()[0] + 0.25, ttl.get_bottom()[1] - 0.14, 0],
                [box.get_right()[0] - 0.25, ttl.get_bottom()[1] - 0.14, 0], color=TISSUE_GRAY, stroke_width=1.8)
    r_ab = M(f"A → B: {ab_text}", size=30, color=AMBER).move_to([box.get_left()[0] + 0.45, box.get_center()[1] - 0.12, 0], aligned_edge=LEFT)
    r_ac = M(f"A → C: {ac_text}", size=30, color=PURPLE).move_to([box.get_left()[0] + 0.45, box.get_center()[1] - 0.78, 0], aligned_edge=LEFT)
    g = VGroup(box, ttl, rule, r_ab, r_ac)
    g.box, g.r_ab, g.r_ac = box, r_ab, r_ac
    return g


# ------------------------------------------------------------------ procedural schematic EM micrograph generator
def _hex_to_rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32)


def _em_cell_field(res=384, seed=42, z_shift=0.0, n_sites=46):
    """Build organic domain-warped neuropil cell IDs, membrane distance d2-d1, and sites.

    Returns dict with id_map (H,W int), gap (H,W float), sites (n,2 in [0,1]),
    yy/xx grids, and cell_shades (n,). Deterministic for fixed integer seed.
    """
    from scipy.ndimage import gaussian_filter

    rng = np.random.default_rng(seed)
    # Jittered grid sites so cells pack wall-to-wall with realistic sizes
    gx = int(np.ceil(np.sqrt(n_sites)))
    gy = int(np.ceil(n_sites / gx))
    pts = []
    for r in range(gy):
        for c in range(gx):
            if len(pts) >= n_sites:
                break
            sx = (c + 0.18 + 0.64 * rng.random()) / gx
            sy = (r + 0.18 + 0.64 * rng.random()) / gy
            pts.append([sx, sy])
    sites = np.array(pts, dtype=np.float32)

    # Smooth slice-to-slice drift along z_shift
    drift_ang = rng.uniform(0, TAU, size=n_sites)
    drift_amp = rng.uniform(0.015, 0.045, size=n_sites)
    sites = sites + z_shift * np.stack([np.cos(drift_ang) * drift_amp, np.sin(drift_ang) * drift_amp], axis=1)
    sites = np.clip(sites, 0.04, 0.96)

    yy, xx = np.mgrid[0:res, 0:res].astype(np.float32) / float(res)
    # Smooth organic warp field (low-frequency filtered noise + subtle sin)
    wx = gaussian_filter(rng.standard_normal((res // 4, res // 4)).astype(np.float32), sigma=2.6)
    wy = gaussian_filter(rng.standard_normal((res // 4, res // 4)).astype(np.float32), sigma=2.6)
    wx = np.kron(wx, np.ones((4, 4), dtype=np.float32))[:res, :res]
    wy = np.kron(wy, np.ones((4, 4), dtype=np.float32))[:res, :res]
    wx = wx / (np.std(wx) + 1e-6) * 0.022
    wy = wy / (np.std(wy) + 1e-6) * 0.022
    xx_w = xx + wx + 0.012 * np.sin(TAU * yy * 2.1 + z_shift * 3.0)
    yy_w = yy + wy + 0.012 * np.cos(TAU * xx * 2.3 - z_shift * 2.5)

    # Compute nearest and second-nearest distances in chunks to stay fast & light on RAM
    d1 = np.full((res, res), 1e9, dtype=np.float32)
    d2 = np.full((res, res), 1e9, dtype=np.float32)
    id_map = np.zeros((res, res), dtype=np.int32)
    for i, (sx, sy) in enumerate(sites):
        dist = np.sqrt((xx_w - sx) ** 2 + (yy_w - sy) ** 2)
        m1 = dist < d1
        d2 = np.where(m1, d1, np.minimum(d2, dist))
        d1 = np.where(m1, dist, d1)
        id_map = np.where(m1, i, id_map)

    gap = d2 - d1
    cell_shades = rng.uniform(96.0, 146.0, size=n_sites).astype(np.float32)
    return {
        "res": res,
        "id_map": id_map,
        "gap": gap,
        "sites": sites,
        "xx": xx,
        "yy": yy,
        "xx_w": xx_w,
        "yy_w": yy_w,
        "cell_shades": cell_shades,
        "rng_seed": seed + 101,
    }


def _find_cell_near(field, u, v, exclude=()):
    """Find site index closest to normalized image coords (u, v) = (x, y) in [0, 1]."""
    sites = field["sites"]
    best_i, best_d = 0, 1e9
    for i, (sx, sy) in enumerate(sites):
        if i in exclude:
            continue
        d = (sx - u) ** 2 + (sy - v) ** 2
        if d < best_d:
            best_d = d
            best_i = i
    return best_i


def _render_em_rgba(field, tint_map=None, blur_sigma=0.0, damage_band=None,
                    merge_pair=None, mito_cells=None, vesicle_cells=None,
                    white_outline_cells=(), outline_alpha=0.92, grain_amp=9.0,
                    darken_for_seg=0.0, tint_neighbor_slate=False):
    """Render a realistic schematic grayscale brain EM micrograph as RGBA uint8.

    tint_map: {cell_idx: (hex_color, fill_alpha)} — fills strictly inside dark plasma membrane.
    damage_band: dict(y0, y1, tilt=0.0, alpha=0.82, blur=5.0) for pale blurred artifact band.
    merge_pair: (src_idx, dst_idx, hex_color, fill_alpha) — spills src fill across membrane into dst.
    white_outline_cells: iterable of cell_idx to receive a crisp white verified inner outline.
    """
    from scipy.ndimage import gaussian_filter

    res = field["res"]
    id_map = field["id_map"]
    gap = field["gap"]
    xx, yy = field["xx"], field["yy"]
    rng = np.random.default_rng(field["rng_seed"])

    # Base mottled cytoplasm
    base = field["cell_shades"][id_map].copy()
    mottle_coarse = gaussian_filter(rng.standard_normal((res, res)).astype(np.float32), sigma=6.5)
    mottle_coarse = mottle_coarse / (np.std(mottle_coarse) + 1e-6) * 11.0
    mottle_fine = gaussian_filter(rng.standard_normal((res, res)).astype(np.float32), sigma=1.4)
    mottle_fine = mottle_fine / (np.std(mottle_fine) + 1e-6) * 7.5
    grain = rng.standard_normal((res, res)).astype(np.float32) * grain_amp
    gray = np.clip(base + mottle_coarse + mottle_fine + grain, 18.0, 232.0)

    # Crisp dark plasma membrane borders separated by thin pale clefts
    cleft_w = 0.0036
    memb_w = 0.0085
    cleft_mask = gap < cleft_w
    memb_mask = (gap >= cleft_w) & (gap < cleft_w + memb_w)

    # Faint darker oval mitochondria with subtle inner ridge lines (cristae)
    if mito_cells is None:
        mito_cells = [i for i in range(0, len(field["sites"]), 7)][:6]
    for ci in mito_cells:
        sx, sy = field["sites"][ci]
        mask_c = id_map == ci
        # Offset slightly inside the cell
        ox = float(rng.uniform(-0.02, 0.02))
        oy = float(rng.uniform(-0.02, 0.02))
        ang = float(rng.uniform(0, PI))
        rx = float(rng.uniform(0.024, 0.036))
        ry = float(rng.uniform(0.013, 0.020))
        dx = xx - (sx + ox)
        dy = yy - (sy + oy)
        xr = dx * np.cos(ang) + dy * np.sin(ang)
        yr = -dx * np.sin(ang) + dy * np.cos(ang)
        ell = (xr / rx) ** 2 + (yr / ry) ** 2
        m_in = mask_c & (ell < 1.0)
        m_rim = mask_c & (ell >= 0.78) & (ell < 1.12)
        cristae = m_in & (np.abs(np.sin(xr * 210.0)) < 0.22)
        gray[m_in] = np.clip(gray[m_in] * 0.66 - 8.0, 20.0, 220.0)
        gray[cristae] = np.clip(gray[cristae] * 0.68, 16.0, 200.0)
        gray[m_rim] = np.clip(gray[m_rim] * 0.42, 14.0, 180.0)

    # 2-3 small terminals holding tight clusters of tiny dark/pale-gray circular vesicle dots (NO GOLD)
    if vesicle_cells is None:
        vesicle_cells = [i for i in range(3, len(field["sites"]), 13)][:3]
    for ci in vesicle_cells:
        sx, sy = field["sites"][ci]
        mask_c = id_map == ci
        for _ in range(11):
            vx = sx + float(rng.uniform(-0.032, 0.032))
            vy = sy + float(rng.uniform(-0.032, 0.032))
            d2 = (xx - vx) ** 2 + (yy - vy) ** 2
            vr = 0.0068
            v_ring = mask_c & (d2 <= vr ** 2) & (d2 >= (vr * 0.56) ** 2)
            v_core = mask_c & (d2 < (vr * 0.56) ** 2)
            gray[v_ring] = 36.0
            gray[v_core] = 178.0

    # Apply membranes and thin pale clefts cleanly over organelles
    gray[memb_mask] = 28.0 + grain[memb_mask] * 0.35
    gray[cleft_mask] = 172.0 + grain[cleft_mask] * 0.25
    gray = np.clip(gray, 10.0, 240.0)

    # Optional subtle darkening when showing segmentation overlay so colors pop cleanly
    if darken_for_seg > 0.0:
        gray = gray * (1.0 - darken_for_seg)

    rgb = np.stack([gray, gray, gray], axis=-1)

    # Subtle muted slate/gray tint for surrounding neighbor profiles (for segmentation overlay)
    if tint_neighbor_slate:
        slate_rgb = _hex_to_rgb("#4B5B70")
        inside_any = gap >= (cleft_w + memb_w)
        tracked = set((tint_map or {}).keys())
        for ci in range(len(field["sites"])):
            if ci in tracked:
                continue
            m = (id_map == ci) & inside_any
            rgb[m] = rgb[m] * 0.72 + slate_rgb * 0.28

    # Colored segmentation fills strictly inside dark membrane borders + crisp matching inner border
    if tint_map:
        inside_mask = gap >= (cleft_w + memb_w)
        inner_border = (gap >= (cleft_w + memb_w)) & (gap < (cleft_w + memb_w + 0.009))
        for ci, (hex_col, alpha) in tint_map.items():
            c_rgb = _hex_to_rgb(hex_col)
            m = (id_map == ci) & inside_mask
            mb = (id_map == ci) & inner_border
            rgb[m] = rgb[m] * (1.0 - alpha) + c_rgb * alpha
            rgb[mb] = rgb[mb] * (1.0 - outline_alpha) + c_rgb * outline_alpha

    # Optional merge spill across intact dark plasma membrane border (s10 slice 3)
    if merge_pair is not None:
        src_ci, dst_ci, hex_col, alpha = merge_pair
        c_rgb = _hex_to_rgb(hex_col)
        sx, sy = field["sites"][src_ci]
        dx, dy = field["sites"][dst_ci]
        # Spill mask covers dst cell plus the narrow bridge directly between src and dst
        dist_src = np.sqrt((xx - sx) ** 2 + (yy - sy) ** 2)
        dist_dst = np.sqrt((xx - dx) ** 2 + (yy - dy) ** 2)
        mx, my = 0.5 * (sx + dx), 0.5 * (sy + dy)
        bridge = np.sqrt((xx - mx) ** 2 + (yy - my) ** 2) < 0.055
        m_dst = (id_map == dst_ci) & (gap >= cleft_w)
        m_spill = m_dst | (bridge & (dist_src + dist_dst < np.sqrt((sx - dx) ** 2 + (sy - dy) ** 2) * 1.45))
        rgb[m_spill] = rgb[m_spill] * (1.0 - alpha * 0.92) + c_rgb * (alpha * 0.92)
        # Re-imprint faint dark intact membrane line under spill so viewer sees it crossed a real membrane!
        m_cross = bridge & memb_mask
        rgb[m_cross] = rgb[m_cross] * 0.55 + np.array([22.0, 22.0, 22.0]) * 0.45

    # Optional crisp WHITE verified inner outline for continuous control branch (s10 PURPLE)
    if white_outline_cells:
        w_rgb = np.array([248.0, 250.0, 252.0], dtype=np.float32)
        inner_w = (gap >= (cleft_w + memb_w * 0.85)) & (gap < (cleft_w + memb_w + 0.012))
        for ci in white_outline_cells:
            mb = (id_map == ci) & inner_w
            rgb[mb] = w_rgb

    # Optional narrow pale blurred damage band (s10 slice 2)
    if damage_band is not None:
        y0 = damage_band.get("y0", 0.16)
        y1 = damage_band.get("y1", 0.34)
        tilt = damage_band.get("tilt", 0.06)
        band_a = damage_band.get("alpha", 0.78)
        b_sigma = damage_band.get("blur", 5.5)
        y_center = yy + tilt * (xx - 0.5)
        band_soft = np.clip((y_center - y0) / 0.025, 0.0, 1.0) * np.clip((y1 - y_center) / 0.025, 0.0, 1.0)
        blurred = np.stack([gaussian_filter(rgb[:, :, ch], sigma=b_sigma) for ch in range(3)], axis=-1)
        pale = np.full_like(rgb, 212.0)
        band_mix = (blurred * 0.55 + pale * 0.45)
        band_soft_3 = band_soft[:, :, None] * band_a
        rgb = rgb * (1.0 - band_soft_3) + band_mix * band_soft_3

    # Optional strong optical blur (s03 light-wave comparison)
    if blur_sigma > 0.0:
        rgb = np.stack([gaussian_filter(rgb[:, :, ch], sigma=blur_sigma) for ch in range(3)], axis=-1)

    rgb = np.clip(rgb, 0.0, 255.0).astype(np.uint8)
    alpha_ch = np.full((res, res, 1), 255, dtype=np.uint8)
    return np.concatenate([rgb, alpha_ch], axis=-1)


def _em_image_mobject(rgba, height, center=(0, 0, 0), border_color=TISSUE_GRAY, border_width=2.5,
                      corner_radius=0.0):
    """Wrap an RGBA uint8 EM array in an ImageMobject with optional crisp border frame."""
    img = ImageMobject(rgba)
    img.height = height
    img.move_to(center)
    img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
    img.layout_ok = True
    frame = (
        RoundedRectangle(corner_radius=corner_radius, width=img.width + 0.02, height=img.height + 0.02,
                         stroke_color=border_color, stroke_width=border_width, fill_opacity=0)
        if corner_radius > 0
        else Rectangle(width=img.width + 0.02, height=img.height + 0.02,
                       stroke_color=border_color, stroke_width=border_width, fill_opacity=0)
    ).move_to(center)
    frame.layout_ok = True
    g = Group(img, frame)
    g.img = img
    g.frame = frame
    return g


# ================================================================== SCENES
class S00G7Hook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        yaw = ValueTracker(0.35)
        cube_center = np.array([0.0, -0.15, 0.0])

        cube = always_redraw(lambda: build_tissue_cube(
            cube_center, scale=2.15, yaw=yaw.get_value(), pitch=0.30, fill_op=0.07
        ))
        self.add(cube, tag)
        self.play(FadeIn(badge), yaw.animate.set_value(0.55), run_time=0.6, rate_func=linear)
        # Rotate cube slowly throughout the hook so tangled branches shift in real 3D depth
        t_q = self.t_of("how can scientists") - 0.2
        rem_pre = t_q - self.elapsed()
        if rem_pre > 0.1:
            self.play(yaw.animate.set_value(1.15), run_time=rem_pre, rate_func=linear)
        q_chip = RoundedRectangle(corner_radius=0.18, width=1.25, height=1.25,
                                  stroke_color=GOLD, stroke_width=4, fill_color=DARK_EM, fill_opacity=0.95)
        q_mark = T("?", size=56, color=GOLD, weight=BOLD).move_to(q_chip)
        q_g = VGroup(q_chip, q_mark).move_to([4.15, 0.25, 0])
        self.play(
            FadeIn(q_g, shift=LEFT * 0.25),
            yaw.animate.set_value(1.40),
            run_time=0.8,
            rate_func=linear,
        )
        self.play(yaw.animate.set_value(1.90), run_time=max(0.4, self.narration_s - self.elapsed() - 0.1), rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Serial-Section Electron Microscopy and Connectomics"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        cube_center = np.array([-3.85, -0.35, 0.0])
        cube = build_tissue_cube(cube_center, scale=1.62, yaw=0.45, pitch=0.28, fill_op=0.08)
        self.add(badge, tag, cube)

        self.at("serial section em")
        title_lbl = T("serial-section EM", size=32, color=TEXT, weight=BOLD).move_to([-0.85, 2.82, 0])
        self.play(FadeIn(title_lbl, shift=DOWN * 0.1), run_time=0.5)

        self.at("slicing a loaf")
        # Parallel pale WHITE cut lines sweeping cleanly down the block like slices of bread (NO GOLD)
        cuts = VGroup()
        for y_off in np.linspace(1.22, -1.22, 8):
            p1 = cube_center + np.array([-1.52, y_off, 0])
            p2 = cube_center + np.array([1.52, y_off, 0])
            ln = DashedLine(p1, p2, color=TEXT, stroke_width=2.4, dash_length=0.14)
            ln.layout_ok = True
            cuts.add(ln)
        self.play(LaggedStart(*[Create(c) for c in cuts], lag_ratio=0.10), run_time=1.35)

        self.at("on one slice")
        # Highlight one cut plane (middle) on the block and project rightward to LARGE upright square EM slice
        hl_y = cuts[3].get_center()[1]
        hl_plane = Line(
            [cube_center[0] - 1.56, hl_y, 0],
            [cube_center[0] + 1.56, hl_y, 0],
            color=TEAL, stroke_width=5.5,
        )
        hl_plane.layout_ok = True

        # Generate real-looking schematic brain EM micrograph (NO GOLD)
        field0 = _em_cell_field(res=384, seed=21, z_shift=0.0, n_sites=44)
        idx_a = _find_cell_near(field0, 0.50, 0.48)
        idx_b = _find_cell_near(field0, 0.68, 0.36, exclude=(idx_a,))
        idx_c = _find_cell_near(field0, 0.34, 0.62, exclude=(idx_a, idx_b))
        tints0 = {
            idx_a: (TEAL, 0.54),
            idx_b: (AMBER, 0.54),
            idx_c: (PURPLE, 0.54),
        }
        rgba0 = _render_em_rgba(field0, tint_map=tints0)
        slice_pos = np.array([2.45, -0.05, 0.0])
        hero_em = _em_image_mobject(rgba0, height=4.65, center=slice_pos, border_color=TEXT, border_width=2.8)
        em_lbl = T("schematic EM slice", size=26, color=TEXT).move_to([slice_pos[0], slice_pos[1] - 2.68, 0])
        pointer = Line(
            [cube_center[0] + 1.58, hl_y, 0],
            [hero_em.get_left()[0] - 0.08, slice_pos[1], 0],
            color=TEAL, stroke_width=3.0,
        )
        pointer.layout_ok = True

        self.play(Create(hl_plane), Create(pointer), FadeIn(hero_em, scale=0.88), run_time=1.15)
        self.play(FadeIn(em_lbl, shift=UP * 0.08), run_time=0.4)

        self.at("stacking thousands")
        # Slide hero micrograph slightly inward and stream 14 consecutive grayscale EM slices into an aligned stack
        stack_lbl = T("thousands of slices", size=28, color=TEAL, weight=BOLD).move_to([2.65, 2.08, 0])
        n_frames = 14
        stack_imgs = Group()
        for k in range(n_frames):
            z_k = (k - n_frames / 2.0) * 0.045
            fk = _em_cell_field(res=192, seed=21, z_shift=z_k, n_sites=36)
            ia = _find_cell_near(fk, 0.50, 0.48)
            ib = _find_cell_near(fk, 0.68, 0.36, exclude=(ia,))
            ic = _find_cell_near(fk, 0.34, 0.62, exclude=(ia, ib))
            rk = _render_em_rgba(fk, tint_map={ia: (TEAL, 0.42), ib: (AMBER, 0.42), ic: (PURPLE, 0.42)}, grain_amp=7.0)
            dest = np.array([1.72 + k * 0.145, -0.78 + k * 0.080, 0.0])
            sm = _em_image_mobject(rk, height=2.45, center=dest, border_color=TISSUE_GRAY, border_width=1.6)
            stack_imgs.add(sm)

        self.play(
            FadeOut(pointer),
            FadeOut(em_lbl),
            FadeOut(hero_em, run_time=0.45),
            FadeIn(stack_lbl),
            LaggedStart(*[FadeIn(s, shift=LEFT * 0.25) for s in stack_imgs], lag_ratio=0.075),
            run_time=2.2,
        )

        self.at("rebuilds the full")
        rebuilt = build_tissue_cube(np.array([2.65, -0.20, 0.0]), scale=1.62, yaw=0.45, pitch=0.28, fill_op=0.05, show_bg=False)
        self.play(
            FadeOut(stack_imgs, run_time=0.55),
            Create(rebuilt.branch_c),
            Create(rebuilt.branch_b),
            Create(rebuilt.branch_a),
            Create(rebuilt.branch_af),
            FadeIn(rebuilt.edges),
            run_time=1.45,
        )
        self.finish()


class S03HsSlicing(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # start on Grade 7 so hop is visible
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Shared high-res packed EM patch for both comparison windows (NO GOLD, NO 'membrane' label)
        field = _em_cell_field(res=384, seed=33, z_shift=0.0, n_sites=52)
        rgba_sharp = _render_em_rgba(field, blur_sigma=0.0, grain_amp=8.5)
        rgba_blur = _render_em_rgba(field, blur_sigma=7.2, grain_amp=4.0)

        left_c = np.array([-2.35, -0.35, 0.0])
        right_c = np.array([2.65, -0.35, 0.0])
        win_h = 3.45

        left_em = _em_image_mobject(rgba_sharp, height=win_h, center=left_c, border_color=TISSUE_GRAY, border_width=2.8)
        right_em = _em_image_mobject(rgba_sharp, height=win_h, center=right_c, border_color=TISSUE_GRAY, border_width=2.8)
        left_blur_em = _em_image_mobject(rgba_blur, height=win_h, center=left_c, border_color=AMBER, border_width=3.2)

        self.add(left_em, right_em)
        self.at("why electrons")
        animate_badge_hop(self, badge, 1, run_time=0.6)

        # Broad long sine wave above LEFT window; label centered cleanly below window (clear of 'High school' badge)
        xs = np.linspace(-1.60, 1.60, 140)
        phase = ValueTracker(0.0)

        def _make_wave(cx, cy, amp, wl, col, sw=4.5):
            def _fn():
                ph = phase.get_value()
                pts = [[cx + x, cy + amp * np.sin(TAU * x / wl - ph), 0] for x in xs]
                vm = VMobject(stroke_color=col, stroke_width=sw)
                vm.set_points_as_corners(pts)
                vm.layout_ok = True
                return vm
            return always_redraw(_fn)

        light_lbl = T("light", size=30, color=AMBER, weight=BOLD).move_to([left_c[0], -2.52, 0])
        light_wave = _make_wave(left_c[0], 1.78, 0.22, 2.35, AMBER, sw=5.0)

        self.at("fine branches")
        self.play(FadeIn(light_lbl), run_time=0.35)
        self.add(light_wave)
        self.play(phase.animate.set_value(TAU * 0.7), run_time=1.4, rate_func=linear)

        self.at("so light blurs")
        self.play(
            FadeOut(left_em, run_time=0.45),
            FadeIn(left_blur_em, run_time=0.55),
            phase.animate.set_value(TAU * 1.4),
            run_time=1.1,
            rate_func=linear,
        )

        # Tight short-wavelength electron wave above RIGHT window; label centered cleanly below window
        elec_lbl = T("electrons", size=30, color=TEAL, weight=BOLD).move_to([right_c[0], -2.52, 0])
        elec_wave = _make_wave(right_c[0], 1.78, 0.20, 0.38, TEAL, sw=3.6)

        self.at("shorter electron waves")
        self.play(
            FadeIn(elec_lbl),
            right_em.frame.animate.set_stroke(TEAL, width=3.2),
            run_time=0.4,
        )
        self.add(elec_wave)
        self.play(phase.animate.set_value(TAU * 2.5), run_time=1.7, rate_func=linear)

        # Transition cleanly into left-to-right serial-section EM imaging flow
        self.at("each thin slice")
        self.play(
            FadeOut(left_blur_em), FadeOut(right_em),
            FadeOut(light_wave), FadeOut(elec_wave),
            FadeOut(light_lbl), FadeOut(elec_lbl),
            run_time=0.45,
        )

        # Left third: 3 thin separated schematic slice plates upright in sequence
        plate_xs = [-4.55, -2.85, -1.15]
        plates = VGroup()
        plate_lbls = VGroup()
        for i, px in enumerate(plate_xs):
            p = Rectangle(width=1.22, height=2.25, stroke_color=TISSUE_GRAY, stroke_width=2.5,
                          fill_color="#25303E", fill_opacity=0.88).move_to([px, -0.35, 0])
            p.layout_ok = True
            lbl = T(f"slice {i + 1}", size=24, color=TEXT).move_to([px, -1.85, 0])
            plates.add(p)
            plate_lbls.add(lbl)

        stack_lbl = T("image stack", size=28, color=TEAL, weight=BOLD).move_to([3.55, 2.48, 0])
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.12) for p in plates], lag_ratio=0.14),
                  LaggedStart(*[FadeIn(l) for l in plate_lbls], lag_ratio=0.14),
                  FadeIn(stack_lbl), run_time=0.75)

        # Sweep vertical pale-CYAN/WHITE electron scan line across each slice face in turn;
        # grayscale EM card slides rightward into one neat vertically registered column
        stack_cards = Group()
        for i, px in enumerate(plate_xs):
            fk = _em_cell_field(res=192, seed=33, z_shift=(i - 1) * 0.08, n_sites=34)
            rk = _render_em_rgba(fk, grain_amp=7.5)
            scan = Line([px - 0.56, 0.85, 0], [px - 0.56, -1.55, 0], color="#CFFAFE", stroke_width=4.5)
            scan.layout_ok = True
            self.add(scan)
            self.play(scan.animate.move_to([px + 0.56, -0.35, 0]), run_time=0.58, rate_func=linear)
            self.remove(scan)

            card_dest = np.array([3.55, -1.48 + i * 1.12, 0.0])
            card = _em_image_mobject(rk, height=1.42, center=[px, -0.35, 0],
                                     border_color=TEAL if i == 2 else TEXT, border_width=2.2)
            self.add(card)
            self.play(card.animate.move_to(card_dest), run_time=0.58)
            stack_cards.add(card)

        self.finish()


class S04HsConnectome(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Build shared realistic EM field (NO GOLD anywhere in s04!)
        field0 = _em_cell_field(res=384, seed=44, z_shift=0.0, n_sites=46)
        idx_a = _find_cell_near(field0, 0.50, 0.44)
        idx_b = _find_cell_near(field0, 0.68, 0.60, exclude=(idx_a,))
        idx_c = _find_cell_near(field0, 0.30, 0.62, exclude=(idx_a, idx_b))
        tints = {
            idx_a: (TEAL, 0.60),
            idx_b: (AMBER, 0.60),
            idx_c: (PURPLE, 0.60),
        }
        rgba_raw = _render_em_rgba(field0, tint_map=None, grain_amp=8.0)
        rgba_seg = _render_em_rgba(field0, tint_map=tints, darken_for_seg=0.18, tint_neighbor_slate=True, grain_amp=6.5)

        hero_c = np.array([-1.05, -0.15, 0.0])
        hero_h = 4.6

        # Two fainter aligned slice edges peeking cleanly behind the hero slice
        peek2 = _em_image_mobject(_render_em_rgba(_em_cell_field(res=192, seed=44, z_shift=0.14, n_sites=36)),
                                  height=hero_h, center=hero_c + np.array([0.44, 0.32, 0]),
                                  border_color=TISSUE_GRAY, border_width=1.8)
        peek1 = _em_image_mobject(_render_em_rgba(_em_cell_field(res=192, seed=44, z_shift=0.07, n_sites=36)),
                                  height=hero_h, center=hero_c + np.array([0.22, 0.16, 0]),
                                  border_color=TISSUE_GRAY, border_width=2.0)
        peek2.set_opacity(0.45)
        peek1.set_opacity(0.68)

        raw_hero = _em_image_mobject(rgba_raw, height=hero_h, center=hero_c, border_color=TEXT, border_width=2.8)
        peek2.set_z_index(-2)
        peek1.set_z_index(-1)
        raw_hero.set_z_index(0)

        raw_lbl = T("raw EM slice", size=28, color=TEXT, weight=BOLD).move_to([hero_c[0], hero_c[1] - 2.68, 0])
        self.play(FadeIn(peek2), FadeIn(peek1), FadeIn(raw_hero), FadeIn(raw_lbl), run_time=0.8)

        # Horizontal scan bar sweeps top-to-bottom across hero slice converting raw -> segmented in place
        self.at("segmentation software")
        seg_lbl = T("segmentation", size=28, color=TEAL, weight=BOLD).move_to(raw_lbl)
        seg_hero = _em_image_mobject(rgba_seg, height=hero_h, center=hero_c, border_color=TEAL, border_width=2.8)
        seg_hero.set_z_index(1)

        # Also prepare peeking segmented slices (strictly behind seg_hero so geometry & stack order stay identical)
        def _mk_peek_seg(zs, off):
            fk = _em_cell_field(res=192, seed=44, z_shift=zs, n_sites=36)
            ia = _find_cell_near(fk, 0.50, 0.44)
            ib = _find_cell_near(fk, 0.68, 0.60, exclude=(ia,))
            ic = _find_cell_near(fk, 0.30, 0.62, exclude=(ia, ib))
            rk = _render_em_rgba(fk, tint_map={ia: (TEAL, 0.52), ib: (AMBER, 0.52), ic: (PURPLE, 0.52)},
                                 darken_for_seg=0.18, tint_neighbor_slate=True, grain_amp=5.0)
            m = _em_image_mobject(rk, height=hero_h, center=hero_c + off, border_color=TEAL, border_width=1.8)
            return m

        peek1_seg = _mk_peek_seg(0.07, np.array([0.22, 0.16, 0])).set_opacity(0.75).set_z_index(-0.5)
        peek2_seg = _mk_peek_seg(0.14, np.array([0.44, 0.32, 0])).set_opacity(0.55).set_z_index(-1.5)

        scan_bar = Line(
            [hero_c[0] - hero_h * 0.5, hero_c[1] + hero_h * 0.5, 0],
            [hero_c[0] + hero_h * 0.5, hero_c[1] + hero_h * 0.5, 0],
            color="#FFFFFF", stroke_width=5.5,
        )
        scan_bar.set_z_index(10)
        scan_bar.layout_ok = True
        self.add(scan_bar)
        self.play(
            swap(raw_lbl, seg_lbl, run_time=0.4),
            scan_bar.animate.move_to([hero_c[0], hero_c[1] - hero_h * 0.5, 0]),
            FadeOut(raw_hero, run_time=1.35),
            FadeIn(seg_hero, run_time=1.35),
            FadeOut(peek1, run_time=1.35),
            FadeIn(peek1_seg, run_time=1.35),
            FadeOut(peek2, run_time=1.35),
            FadeIn(peek2_seg, run_time=1.35),
            run_time=1.65,
            rate_func=linear,
        )
        self.remove(scan_bar)

        # Contract segmented slice into aligned stack at left; extrude matching 2D contours into 3D trees at right
        self.at("stacking matching outlines")
        stack_x = -4.15
        ys = [-0.75, -0.35, 0.0, 0.35, 0.75]
        color_slices = VGroup(*[
            make_em_slice_card(yv, [stack_x, -0.95 + i * 0.56, 0], w=2.15, h=1.22, show_color=True, skew=0.14)
            for i, yv in enumerate(ys)
        ])
        self.play(
            FadeOut(peek2_seg, run_time=0.45),
            FadeOut(peek1_seg, run_time=0.45),
            FadeOut(seg_hero, run_time=0.5),
            FadeIn(color_slices, shift=LEFT * 0.3, run_time=0.7),
            seg_lbl.animate.move_to([stack_x, -2.35, 0]),
            run_time=0.85,
        )

        trees = build_reconstructed_trees(x0=-2.25, x1=4.85, y_center=-0.25, y_scale=1.9, show_contacts=True)
        self.play(
            Create(trees.bg, run_time=1.4),
            Create(trees.c, run_time=1.8),
            Create(trees.b, run_time=1.8),
            Create(trees.a, run_time=1.8),
            Create(trees.af, run_time=1.8),
        )
        label_x = 5.25
        lab_a = T("A", size=30, color=TEAL, weight=BOLD).move_to([label_x, trees.a.get_end()[1], 0])
        lab_b = T("B", size=30, color=AMBER, weight=BOLD).move_to([label_x, trees.b.get_end()[1], 0])
        lab_c = T("C", size=30, color=PURPLE, weight=BOLD).move_to([label_x, trees.c.get_end()[1], 0])
        self.play(FadeIn(lab_a), FadeIn(lab_b), FadeIn(lab_c), run_time=0.45)

        self.at("mapping where they")
        contact_lbl = T("contacts", size=26, color=TEXT).move_to([1.3, -2.55, 0])
        self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in trees.contacts], lag_ratio=0.18),
                  FadeIn(contact_lbl), run_time=0.85)

        self.at("connectome")
        conn_lbl = T("connectome", size=34, color=TEXT, weight=BOLD).move_to([1.4, 2.85, 0])
        sub_lbl = T("wiring diagram", size=24, color=TISSUE_GRAY).move_to([1.4, 2.35, 0])
        self.play(FadeIn(conn_lbl, shift=DOWN * 0.1), FadeIn(sub_lbl, shift=DOWN * 0.08), run_time=0.55)
        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # start on High school for hop
        tag = scope_tag("schematic")
        trees = build_reconstructed_trees(x0=-5.4, x1=0.6, y_center=-0.25, y_scale=1.65, show_contacts=True)
        self.add(badge, tag, trees)

        self.at("how do you")
        animate_badge_hop(self, badge, 2, run_time=0.6)

        self.at("packed branches")
        # Zoom into a grayscale slice view of TEAL A pressing against AMBER B in two places
        zbox = RoundedRectangle(corner_radius=0.16, width=6.6, height=4.5,
                                stroke_color=TISSUE_GRAY, stroke_width=2.5,
                                fill_color=DARK_EM, fill_opacity=0.96).move_to([-1.2, -0.25, 0])
        # TEAL A region on left, AMBER B region on right, touching at upper spot & flat apposed lower synapse
        a_pts = [
            [-4.1, 1.75, 0], [-1.75, 1.75, 0], [-1.25, 1.05, 0], [-1.65, -0.25, 0],
            [-1.27, -0.82, 0], [-1.27, -1.58, 0], [-1.75, -2.25, 0], [-4.1, -2.25, 0],
        ]
        b_pts = [
            [1.7, 1.75, 0], [-0.7, 1.75, 0], [-1.18, 1.05, 0], [-0.75, -0.25, 0],
            [-1.13, -0.82, 0], [-1.13, -1.58, 0], [-0.7, -2.25, 0], [1.7, -2.25, 0],
        ]
        poly_a = Polygon(*a_pts, stroke_color=TEAL, stroke_width=3.5, fill_color=TEAL, fill_opacity=0.22)
        poly_b = Polygon(*b_pts, stroke_color=AMBER, stroke_width=3.5, fill_color=AMBER, fill_opacity=0.22)
        la = T("A", size=30, color=TEAL, weight=BOLD).move_to([-3.25, -0.25, 0])
        lb = T("B", size=30, color=AMBER, weight=BOLD).move_to([0.85, -0.25, 0])

        upper_ring = DashedVMobject(Circle(radius=0.42, color=TEXT, stroke_width=3).move_to([-1.22, 1.05, 0]), num_dashes=12)
        upper_ring.layout_ok = True
        self.play(
            FadeOut(trees, run_time=0.45),
            FadeIn(zbox, scale=0.94, run_time=0.55),
            FadeIn(poly_a, run_time=0.55),
            FadeIn(poly_b, run_time=0.55),
            FadeIn(la, run_time=0.5),
            FadeIn(lb, run_time=0.5),
            FadeIn(upper_ring, run_time=0.55),
            run_time=0.8,
        )

        self.at("contact alone")
        contact_lbl = T("contact", size=26, color=TEXT).move_to([-2.9, 1.1, 0])
        self.play(FadeIn(contact_lbl), run_time=0.4)

        self.at("tiny signal vesicles")
        # Cluster of GOLD dots inside TEAL at lower contact spot
        rng = np.random.default_rng(11)
        ves = VGroup()
        for _ in range(9):
            vx = rng.uniform(-1.90, -1.46)
            vy = rng.uniform(-1.46, -0.94)
            d = Dot([vx, vy, 0], radius=0.072, color=GOLD)
            d.layout_ok = True
            ves.add(d)
        ves_lbl = T("vesicles", size=26, color=GOLD).move_to([-3.0, -1.2, 0])
        self.play(LaggedStart(*[FadeIn(d, scale=0.4) for d in ves], lag_ratio=0.08), FadeIn(ves_lbl), run_time=0.9)

        self.at("thickened membrane")
        thick_pre = Rectangle(width=0.10, height=0.68, stroke_color="#0A0E14", stroke_width=2,
                              fill_color="#11161F", fill_opacity=1.0).move_to([-1.32, -1.20, 0])
        thick_post = Rectangle(width=0.10, height=0.68, stroke_color="#0A0E14", stroke_width=2,
                               fill_color="#11161F", fill_opacity=1.0).move_to([-1.08, -1.20, 0])
        thick_pre.layout_ok = True
        thick_post.layout_ok = True
        self.play(FadeIn(thick_pre), FadeIn(thick_post), run_time=0.6)

        self.at("chemical synapse")
        syn_ring = RoundedRectangle(corner_radius=0.35, width=1.28, height=1.04,
                                    color=GOLD, stroke_width=4).move_to([-1.50, -1.20, 0])
        syn_ring.layout_ok = True
        syn_lbl = T("chemical synapse", size=26, color=GOLD, weight=BOLD).move_to([-1.22, -2.92, 0])
        self.play(Create(syn_ring), FadeIn(syn_lbl), run_time=0.6)

        # Build tally table at right
        tally = build_tally_panel("—", "—", center=(4.35, -0.55, 0))
        self.at("tallying synapses")
        self.play(FadeIn(tally), run_time=0.45)

        # Mini stack strip above tally showing multi-slice bracket ticking tally by +1 once per synapse
        mini_bars = VGroup(*[
            Rectangle(width=0.22, height=0.82, stroke_color=TISSUE_GRAY, stroke_width=1.5,
                      fill_color=GOLD if i in (2, 3, 4) else DARK_EM, fill_opacity=0.8)
            for i in range(7)
        ]).arrange(RIGHT, buff=0.08).move_to([4.35, 2.35, 0])
        marker_x = ValueTracker(mini_bars[0].get_center()[0])
        marker = always_redraw(lambda: Line(
            [marker_x.get_value(), mini_bars.get_top()[1] + 0.14, 0],
            [marker_x.get_value(), mini_bars.get_bottom()[1] - 0.14, 0],
            color=TEAL, stroke_width=4,
        ))
        grp_br = BraceBetweenPoints(mini_bars[2].get_corner(DL) + DOWN * 0.05, mini_bars[4].get_corner(DR) + DOWN * 0.05, color=GOLD)
        grp_lbl = T("1 synapse", size=22, color=GOLD).next_to(grp_br, DOWN, buff=0.06)
        self.play(FadeIn(mini_bars), run_time=0.35)
        self.add(marker)
        self.play(marker_x.animate.set_value(mini_bars[-1].get_center()[0]), run_time=1.8, rate_func=linear)
        self.play(FadeIn(grp_br), FadeIn(grp_lbl), run_time=0.4)
        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        abc = build_abc_synapse_view(y_shift=-0.25)
        tally = build_tally_panel("—", "—", center=(4.2, -0.35, 0))
        self.add(badge, tag, abc, tally)

        self.at("20 chemical synapses")
        new_ab = M("A → B: 20", size=30, color=AMBER).move_to(tally.r_ab, aligned_edge=LEFT)
        self.play(
            LaggedStart(*[FadeIn(d, scale=0.4) for d in abc.dots_ab], lag_ratio=0.05),
            ReplacementTransform(tally.r_ab, new_ab),
            run_time=1.6,
        )
        tally.r_ab = new_ab

        self.at("5 onto neuron")
        new_ac = M("A → C: 5", size=30, color=PURPLE).move_to(tally.r_ac, aligned_edge=LEFT)
        self.play(
            LaggedStart(*[FadeIn(d, scale=0.4) for d in abc.dots_ac], lag_ratio=0.09),
            ReplacementTransform(tally.r_ac, new_ac),
            run_time=1.0,
        )
        tally.r_ac = new_ac

        self.at("does a drive")
        q_box = RoundedRectangle(corner_radius=0.16, width=7.9, height=1.05,
                                 stroke_color=GOLD, stroke_width=3.5,
                                 fill_color=DARK_EM, fill_opacity=0.96).move_to([1.2, 2.35, 0])
        q_txt = T("20 vs 5 synapses: 4× stronger drive?", size=30, color=GOLD, weight=BOLD).move_to(q_box)
        self.play(FadeIn(q_box), FadeIn(q_txt), run_time=0.5)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = ""
    OPTIONS = ()
    RING_AT = (5.9, -2.35, 0)
    SECONDS = 4.5

    def backdrop(self):
        abc = build_abc_synapse_view(y_shift=-0.25)
        tally = build_tally_panel("20", "5", center=(4.2, -0.35, 0))
        q_box = RoundedRectangle(corner_radius=0.16, width=7.9, height=1.05,
                                 stroke_color=GOLD, stroke_width=3.5,
                                 fill_color=DARK_EM, fill_opacity=0.96).move_to([1.2, 2.35, 0])
        q_txt = T("20 vs 5 synapses: 4× stronger drive?", size=30, color=GOLD, weight=BOLD).move_to(q_box)
        return VGroup(scope_tag("schematic"), abc, abc.dots_ab, abc.dots_ac, tally, q_box, q_txt)

    def construct(self):
        self.add(self.backdrop())
        ring, run = countdown(self.SECONDS, center=self.RING_AT)
        self.add(ring)
        self.play(run)
        self.finish()


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        # Compact reference inset of A/B/C branches at upper left (labels added AFTER scaling so >= 22 pt)
        abc_small = build_abc_synapse_view(y_shift=0.0)
        lines_only = VGroup(abc_small.lc, abc_small.lb, abc_small.la, abc_small.dots_ab, abc_small.dots_ac)
        lines_only.scale(0.42).move_to([-4.0, 0.2, 0])
        lines_only.set_opacity(0.68)
        small_la = T("A", size=22, color=TEAL, weight=BOLD).next_to(abc_small.la.get_left(), LEFT, buff=0.14)
        small_lb = T("B", size=22, color=AMBER, weight=BOLD).next_to(abc_small.lb.get_left(), LEFT, buff=0.14)
        small_lc = T("C", size=22, color=PURPLE, weight=BOLD).next_to(abc_small.lc.get_left(), LEFT, buff=0.14)
        inset_content = VGroup(lines_only, small_la, small_lb, small_lc)
        inset_frame = SurroundingRectangle(inset_content, color=TISSUE_GRAY, stroke_width=2, buff=0.2, corner_radius=0.12)
        self.add(badge, tag, inset_frame, inset_content)

        self.at("not necessarily")
        q_lbl = T("4× drive?", size=38, color=GOLD, weight=BOLD).move_to([0.55, 2.05, 0])
        self.play(FadeIn(q_lbl), run_time=0.4)

        self.at("20 divided by 5")
        eq_lbl = M("20 ÷ 5 = 4", size=36, color=TEXT).move_to([4.0, 2.05, 0])
        bar_ab = Rectangle(width=3.2, height=0.24, stroke_color=AMBER, stroke_width=2, fill_color=AMBER, fill_opacity=0.65)
        bar_ab.move_to([4.0, 1.38, 0])
        bar_ac = Rectangle(width=0.8, height=0.24, stroke_color=PURPLE, stroke_width=2, fill_color=PURPLE, fill_opacity=0.65)
        bar_ac.move_to([bar_ab.get_left()[0] + 0.4, 1.00, 0])
        self.play(FadeIn(eq_lbl, shift=RIGHT * 0.15), GrowFromEdge(bar_ab, LEFT), GrowFromEdge(bar_ac, LEFT), run_time=0.85)

        self.at("anatomy cannot prove")
        np_box = RoundedRectangle(corner_radius=0.28, width=2.3, height=0.62,
                                  stroke_color=TISSUE_GRAY, stroke_width=2.5,
                                  fill_color=DARK_EM, fill_opacity=0.92).move_to([0.55, 1.15, 0])
        np_txt = T("not proven", size=24, color=TISSUE_GRAY, weight=BOLD).move_to(np_box)
        self.play(q_lbl.animate.set_opacity(0.45), FadeIn(np_box), FadeIn(np_txt), run_time=0.55)

        self.at("synapse count")
        sc_chip = boxed_label("synapse count", color=GOLD, size=30, fill_opacity=0.2).move_to([2.25, 0.05, 0])
        # Single horizontal dimmed schematic gauge directly beneath (strength ? only; NO sign/excite/inhibit)
        gauge_bar = RoundedRectangle(corner_radius=0.14, width=4.8, height=0.78,
                                     stroke_color=TISSUE_GRAY, stroke_width=2.4,
                                     fill_color=DARK_EM, fill_opacity=0.65).move_to([2.25, -1.05, 0])
        gauge_q = T("?", size=34, color=TISSUE_GRAY, weight=BOLD).move_to(gauge_bar)
        gauge_lbl = T("strength ?", size=28, color=TISSUE_GRAY).move_to([2.25, -1.78, 0])
        self.play(FadeIn(sc_chip), run_time=0.45)

        self.at("strength")
        self.play(FadeIn(gauge_bar), FadeIn(gauge_q), FadeIn(gauge_lbl), run_time=0.55)

        self.at("treating count")
        assump = T("assumption", size=32, color=GOLD, weight=BOLD).move_to([2.25, -2.55, 0])
        uline = Line(assump.get_corner(DL) + DOWN * 0.08, assump.get_corner(DR) + DOWN * 0.08, color=GOLD, stroke_width=4)
        self.play(FadeIn(assump), Create(uline), run_time=0.6)
        self.finish()


class S10GradErrors(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # start on College for hop
        self.add(badge)

        # Horizontal filmstrip of 3 square consecutive real-looking schematic grayscale EM slices
        # (~42% of frame height = 3.35), NO GOLD, NO GREEN, at most 6 labels ALL OUTSIDE slices
        xs = [-4.05, 0.0, 4.05]
        slice_y = -0.30
        slice_h = 3.35

        # Track 3 distinct branches with NO duplicate colors across exact same coordinates:
        #   outer PURPLE (intact control, left side)
        #   upper TEAL (splits in slice 2, wrong BLUE/SLATE ID in slice 3)
        #   lower AMBER next to pale GRAY neighbor (merges in slice 3)
        fields = [_em_cell_field(res=256, seed=71, z_shift=k * 0.015, n_sites=34) for k in range(3)]
        f0 = fields[0]
        idx_purple = _find_cell_near(f0, 0.22, 0.45)
        idx_teal = _find_cell_near(f0, 0.56, 0.25, exclude=(idx_purple,))
        idx_amber = _find_cell_near(f0, 0.52, 0.72, exclude=(idx_purple, idx_teal))
        # Find nearest neighbor to amber for merge error
        sites = f0["sites"]
        ax, ay = sites[idx_amber]
        best_n, best_d = None, 1e9
        for i, (sx, sy) in enumerate(sites):
            if i in (idx_purple, idx_teal, idx_amber):
                continue
            d = (sx - ax) ** 2 + (sy - ay) ** 2
            if d < best_d:
                best_d = d
                best_n = i
        idx_nbr = best_n

        base_tints = {
            idx_purple: (PURPLE, 0.58),
            idx_teal: (TEAL, 0.60),
            idx_amber: (AMBER, 0.60),
        }
        wrong_id_color = "#64748B"  # muted BLUE/SLATE wrong ID for split branch on slice 3

        s1_obj = _em_image_mobject(_render_em_rgba(fields[0], tint_map=base_tints, grain_amp=7.5),
                                   height=slice_h, center=[xs[0], slice_y, 0], border_color=TISSUE_GRAY, border_width=2.4)
        s2_clean = _em_image_mobject(_render_em_rgba(fields[1], tint_map=base_tints, grain_amp=7.5),
                                     height=slice_h, center=[xs[1], slice_y, 0], border_color=TISSUE_GRAY, border_width=2.4)
        s3_clean = _em_image_mobject(_render_em_rgba(fields[2], tint_map=base_tints, grain_amp=7.5),
                                     height=slice_h, center=[xs[2], slice_y, 0], border_color=TISSUE_GRAY, border_width=2.4)

        lbl1 = T("slice 1", size=26, color=TEXT, weight=BOLD).move_to([xs[0], slice_y + slice_h / 2 + 0.34, 0])
        lbl2 = T("slice 2", size=26, color=TEXT, weight=BOLD).move_to([xs[1], slice_y + slice_h / 2 + 0.34, 0])
        lbl3 = T("slice 3", size=26, color=TEXT, weight=BOLD).move_to([xs[2], slice_y + slice_h / 2 + 0.34, 0])
        # Label #4: 'schematic' centered beneath the strip (no duplicate scope_tag!)
        schem_lbl = T("schematic", size=24, color=TISSUE_GRAY).move_to([0.0, -2.92, 0])

        self.add(s1_obj, s2_clean, s3_clean, lbl1, lbl2, lbl3, schem_lbl)

        self.at("what else can")
        animate_badge_hop(self, badge, 3, run_time=0.6)

        # Helper to map normalized (u,v) in [0,1] (v=0 top) onto slice square coords
        def _to_scene(slice_idx, u, v):
            return np.array([
                xs[slice_idx] + (u - 0.5) * slice_h,
                slice_y + (0.5 - v) * slice_h,
                0.0,
            ])

        self.at("split one branch")
        # Slice 2: narrow pale blurred damage band slices across upper TEAL profile; TEAL drops out
        # Slice 3: upper TEAL profile gets wrong muted BLUE/SLATE ID
        tints_s2_split = {idx_purple: (PURPLE, 0.58), idx_amber: (AMBER, 0.60)}
        rgba_s2_split = _render_em_rgba(
            fields[1], tint_map=tints_s2_split,
            damage_band={"y0": 0.16, "y1": 0.34, "tilt": 0.04, "alpha": 0.80, "blur": 5.5},
            grain_amp=7.5,
        )
        s2_split = _em_image_mobject(rgba_s2_split, height=slice_h, center=[xs[1], slice_y, 0],
                                     border_color=RED_ERR, border_width=2.6)

        tints_s3_split = {
            idx_purple: (PURPLE, 0.58),
            idx_teal: (wrong_id_color, 0.62),
            idx_amber: (AMBER, 0.60),
        }
        s3_split = _em_image_mobject(_render_em_rgba(fields[2], tint_map=tints_s3_split, grain_amp=7.5),
                                     height=slice_h, center=[xs[2], slice_y, 0], border_color=TISSUE_GRAY, border_width=2.4)

        tx, ty = fields[1]["sites"][idx_teal]
        split_pos = _to_scene(1, tx, ty)
        split_x = VGroup(
            Line(split_pos + np.array([-0.19, -0.19, 0]), split_pos + np.array([0.19, 0.19, 0]), color=RED_ERR, stroke_width=5.5),
            Line(split_pos + np.array([-0.19, 0.19, 0]), split_pos + np.array([0.19, -0.19, 0]), color=RED_ERR, stroke_width=5.5),
        )
        split_x.layout_ok = True
        # Label #5: 'split error' outside slice 2
        split_lbl = T("split error", size=26, color=RED_ERR, weight=BOLD).move_to([xs[1], -2.35, 0])

        self.play(
            FadeOut(s2_clean, run_time=0.4), FadeIn(s2_split, run_time=0.45),
            FadeOut(s3_clean, run_time=0.4), FadeIn(s3_split, run_time=0.45),
            Create(split_x),
            FadeIn(split_lbl),
            run_time=0.75,
        )

        self.at("merge two neighbors")
        # Lower half on slice 3: automated AMBER spills across intact dark membrane into pale GRAY neighbor
        rgba_s3_merge = _render_em_rgba(
            fields[2], tint_map=tints_s3_split,
            merge_pair=(idx_amber, idx_nbr, AMBER, 0.68),
            grain_amp=7.5,
        )
        s3_merge = _em_image_mobject(rgba_s3_merge, height=slice_h, center=[xs[2], slice_y, 0],
                                     border_color=RED_ERR, border_width=2.6)
        nx, ny = fields[2]["sites"][idx_nbr]
        cross_pos = 0.5 * (_to_scene(2, ax, ay) + _to_scene(2, nx, ny))
        merge_ring = Circle(radius=0.38, color=RED_ERR, stroke_width=4.5).move_to(cross_pos)
        merge_ring.layout_ok = True
        # Label #6: 'merge error' outside slice 3
        merge_lbl = T("merge error", size=26, color=RED_ERR, weight=BOLD).move_to([xs[2], -2.35, 0])

        self.play(
            FadeOut(s3_split, run_time=0.35), FadeIn(s3_merge, run_time=0.45),
            Create(merge_ring),
            FadeIn(merge_lbl),
            run_time=0.7,
        )

        self.at("checking outlines")
        # Crisp bright WHITE vertical inspection line sweeps across slice 1, slice 2, slice 3 (NO text label!)
        scan_line = Line([xs[0] - slice_h / 2 - 0.15, slice_y + slice_h / 2 + 0.12, 0],
                         [xs[0] - slice_h / 2 - 0.15, slice_y - slice_h / 2 - 0.12, 0],
                         color="#FFFFFF", stroke_width=5.0)
        scan_line.layout_ok = True
        self.add(scan_line)
        self.play(scan_line.animate.move_to([xs[2] + slice_h / 2 + 0.15, slice_y, 0]), run_time=1.45, rate_func=linear)
        self.remove(scan_line)

        self.at("real branches stay")
        # Intact outer PURPLE profile glows softly with continuous sharp WHITE verified outline across slices 1-3
        s1_ver = _em_image_mobject(_render_em_rgba(fields[0], tint_map=base_tints, white_outline_cells=(idx_purple,), grain_amp=7.5),
                                   height=slice_h, center=[xs[0], slice_y, 0], border_color=TISSUE_GRAY, border_width=2.4)
        s2_ver = _em_image_mobject(_render_em_rgba(fields[1], tint_map=tints_s2_split,
                                                   damage_band={"y0": 0.16, "y1": 0.34, "tilt": 0.04, "alpha": 0.80, "blur": 5.5},
                                                   white_outline_cells=(idx_purple,), grain_amp=7.5),
                                   height=slice_h, center=[xs[1], slice_y, 0], border_color=RED_ERR, border_width=2.6)
        s3_ver = _em_image_mobject(_render_em_rgba(fields[2], tint_map=tints_s3_split,
                                                   merge_pair=(idx_amber, idx_nbr, AMBER, 0.68),
                                                   white_outline_cells=(idx_purple,), grain_amp=7.5),
                                   height=slice_h, center=[xs[2], slice_y, 0], border_color=RED_ERR, border_width=2.6)
        self.play(
            FadeOut(s1_obj, run_time=0.35), FadeIn(s1_ver, run_time=0.45),
            FadeOut(s2_split, run_time=0.35), FadeIn(s2_ver, run_time=0.45),
            FadeOut(s3_merge, run_time=0.35), FadeIn(s3_ver, run_time=0.45),
            run_time=0.6,
        )

        # NOTE: words.json transcribes "breaks" as "brakes"
        self.at("brakes or jumps")
        # Thin dashed uncertain WHITE line bridging broken TEAL gap across slice 2 damage band (damage stays!)
        p_s1_t = _to_scene(0, fields[0]["sites"][idx_teal][0], fields[0]["sites"][idx_teal][1])
        p_s3_t = _to_scene(2, fields[2]["sites"][idx_teal][0], fields[2]["sites"][idx_teal][1])
        bridge = DashedLine(p_s1_t, p_s3_t, color="#FFFFFF", stroke_width=3.2, dash_length=0.16)
        bridge.layout_ok = True

        # Compact crisp RED flag icons outside each error (NO 'flag for review' text boxes!)
        def _flag_icon(pos):
            pole = Line(pos + np.array([-0.14, -0.22, 0]), pos + np.array([-0.14, 0.24, 0]), color=RED_ERR, stroke_width=3.5)
            tri = Polygon(pos + np.array([-0.14, 0.24, 0]), pos + np.array([0.20, 0.10, 0]),
                          pos + np.array([-0.14, -0.02, 0]), stroke_color=RED_ERR, stroke_width=2,
                          fill_color=RED_ERR, fill_opacity=0.9)
            g = VGroup(pole, tri)
            g.layout_ok = True
            return g

        flag_split = _flag_icon(np.array([xs[1] - 1.25, -2.35, 0]))
        flag_merge = _flag_icon(np.array([xs[2] - 1.48, -2.35, 0]))
        self.play(
            Create(bridge),
            FadeIn(flag_split, scale=0.7),
            FadeIn(flag_merge, scale=0.7),
            run_time=0.55,
        )
        self.play(
            split_x.animate.scale(1.22),
            merge_ring.animate.scale(1.16),
            rate_func=there_and_back,
            run_time=0.65,
        )
        self.finish()


class S11GradFunction(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Completed translucent GRAY schematic tissue cube centered (~55% of frame height)
        # with TEAL (A), AMBER (B), PURPLE (C) branches and quiet GOLD synapse dots along A->B & A->C
        cube_center = np.array([0.0, 0.35, 0.0])
        cube_scale = 1.78
        yaw = ValueTracker(0.42)

        def _make_cube_with_synapses(y_val, hl_op=1.0, fill_op=0.07):
            c = build_tissue_cube(cube_center, scale=cube_scale, yaw=y_val, pitch=0.30,
                                  fill_op=fill_op, highlight_op=hl_op)
            syns = VGroup()
            # Place GOLD synapse dots strictly at apparent branch contacts (touching both branches in 2D)
            for t_a, t_b in ((0.22, 0.22), (0.25, 0.24), (0.48, 0.56), (0.52, 0.59)):
                pa = _branch_A(np.array([t_a]))[0]
                pb = _branch_B(np.array([t_b]))[0]
                p2a, _ = _rot_proj(np.array([pa]), cube_center, cube_scale, y_val, 0.30)
                p2b, _ = _rot_proj(np.array([pb]), cube_center, cube_scale, y_val, 0.30)
                mid = 0.5 * (p2a[0] + p2b[0])
                d = Dot(mid, radius=0.075, color=GOLD, stroke_color=TEXT, stroke_width=0.6,
                        fill_opacity=hl_op, stroke_opacity=hl_op)
                d.layout_ok = True
                syns.add(d)
            for t_a, t_c in ((0.15, 0.24),):
                pa = _branch_A(np.array([t_a]))[0]
                pc = _branch_C(np.array([t_c]))[0]
                p2a, _ = _rot_proj(np.array([pa]), cube_center, cube_scale, y_val, 0.30)
                p2c, _ = _rot_proj(np.array([pc]), cube_center, cube_scale, y_val, 0.30)
                mid = 0.5 * (p2a[0] + p2c[0])
                d = Dot(mid, radius=0.075, color=GOLD, stroke_color=TEXT, stroke_width=0.6,
                        fill_opacity=hl_op, stroke_opacity=hl_op)
                d.layout_ok = True
                syns.add(d)
            return VGroup(c, syns)

        live_cube = always_redraw(lambda: _make_cube_with_synapses(yaw.get_value(), hl_op=1.0, fill_op=0.07))
        self.add(live_cube)

        # Gentle slow rotation that slows smoothly to a complete still freeze on 'dead snapshot'
        t_dead = self.t_of("dead snapshot")
        self.play(yaw.animate.set_value(0.68), run_time=max(0.4, t_dead - 0.1), rate_func=smooth)

        # Replace with static frozen cube + thin muted SLATE rectangular photo frame + subtle desaturation
        # (Use a fresh cube with hl_op=0.68 so open curves keep fill_opacity=0 — no white fill artifacts!)
        live_snap = _make_cube_with_synapses(0.68, hl_op=1.0, fill_op=0.07)
        frozen = _make_cube_with_synapses(0.68, hl_op=0.68, fill_op=0.05)
        self.remove(live_cube)
        self.add(live_snap)
        slate_frame = Rectangle(width=5.65, height=4.85, stroke_color=SLATE_BLK, stroke_width=3.2,
                                fill_color=SLATE_BLK, fill_opacity=0.06).move_to(cube_center)
        slate_frame.layout_ok = True
        self.play(
            ReplacementTransform(live_snap, frozen),
            Create(slate_frame),
            run_time=0.65,
        )

        # Crisp high-contrast phone-readable SLATE pill label centered below the cube
        self.at("it maps wiring")
        pill_box = RoundedRectangle(corner_radius=0.28, width=5.65, height=0.72,
                                    stroke_color=TEXT, stroke_width=2.0,
                                    fill_color=SLATE_BLK, fill_opacity=0.96).move_to([0.0, -2.90, 0])
        pill_txt = T("wiring only — no live activity", size=28, color=TEXT, weight=BOLD).move_to(pill_box)
        self.play(FadeIn(pill_box, shift=UP * 0.1), FadeIn(pill_txt, shift=UP * 0.1), run_time=0.55)
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        tag = scope_tag("schematic")
        badge = level_badge(3)
        lad = HopLadder(
            [{"level": lv} for lv in LEVEL_NAMES],
            here=3, x=-5.6, y_bottom=-2.65, spacing=1.35, text_w=6.6, hex_h=0.68,
            level_size=22, title_size=22,
        )
        yaw = ValueTracker(0.42)
        cube_center = np.array([4.15, -0.25, 0.0])
        cube = always_redraw(lambda: build_tissue_cube(
            cube_center, scale=1.78, yaw=yaw.get_value(), pitch=0.30, fill_op=0.08
        ))
        self.add(badge, tag, cube)
        self.play(FadeOut(badge, run_time=0.32), FadeIn(lad, run_time=0.45), run_time=0.6)

        self.at("serial")
        self.play(FadeIn(lad.fill(0, RUNG_TITLES[0]), shift=RIGHT * 0.12), yaw.animate.set_value(0.75), run_time=0.55)

        self.at("em")
        self.play(FadeIn(lad.fill(1, RUNG_TITLES[1]), shift=RIGHT * 0.12), yaw.animate.set_value(1.05), run_time=0.55)

        self.at("thin")
        self.play(FadeIn(lad.fill(2, RUNG_TITLES[2]), shift=RIGHT * 0.12), yaw.animate.set_value(1.35), run_time=0.55)

        self.at("to")
        self.play(FadeIn(lad.fill(3, RUNG_TITLES[3]), shift=RIGHT * 0.12), yaw.animate.set_value(1.75), run_time=0.65)

        rest = self.narration_s - self.elapsed() - 0.1
        if rest > 0.2:
            self.play(yaw.animate.set_value(2.2), run_time=rest, rate_func=linear)
        self.finish()


class S14End(EndCard):
    LINE = "Serial-section EM stacks thin slices to rebuild tangled cells and map their wiring."
