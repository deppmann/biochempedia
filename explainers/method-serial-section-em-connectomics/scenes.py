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
    "Scan, shave, and outline every cell",
    "Count synapses, not strength or sign",
    "Check errors, record activity, test need",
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
        cube_center = np.array([-3.0, -0.35, 0.0])
        cube = build_tissue_cube(cube_center, scale=1.78, yaw=0.45, pitch=0.28, fill_op=0.08)
        self.add(badge, tag, cube)

        self.at("serial section em")
        title_lbl = T("serial-section EM", size=32, color=TEXT, weight=BOLD).move_to([0.2, 2.7, 0])
        self.play(FadeIn(title_lbl, shift=DOWN * 0.1), run_time=0.5)

        self.at("slicing a loaf")
        # Sweep parallel cut planes down the cube
        cuts = VGroup()
        for y_off in np.linspace(1.35, -1.35, 7):
            p1 = cube_center + np.array([-1.65, y_off, 0])
            p2 = cube_center + np.array([1.65, y_off, 0])
            ln = DashedLine(p1, p2, color=GOLD, stroke_width=2.5, dash_length=0.14)
            ln.layout_ok = True
            cuts.add(ln)
        self.play(LaggedStart(*[Create(c) for c in cuts], lag_ratio=0.12), run_time=1.3)

        self.at("on one slice")
        # Slide one thin slice out to the right showing exact oval cross-sections at y = 0.0
        one_slice = make_em_slice_card(0.0, cube_center, w=2.3, h=1.85, show_color=True, skew=0.16)
        self.play(one_slice.animate.move_to([2.4, -0.35, 0]), run_time=1.1)
        flat_lbl = T("flat spot on 1 slice", size=26, color=TEXT).next_to(one_slice, UP, buff=0.25)
        self.play(FadeIn(flat_lbl, shift=UP * 0.1), run_time=0.45)

        self.at("stacking thousands")
        self.play(FadeOut(flat_lbl), FadeOut(one_slice), run_time=0.35)
        # Stream consecutive slices into an aligned stack at right + counter ticking up
        stack_center = np.array([2.7, -0.35, 0])
        ys = np.linspace(-0.85, 0.85, 9)
        slices = VGroup()
        for i, yv in enumerate(ys):
            dest = stack_center + UP * ((i - 4) * 0.24) + RIGHT * ((i - 4) * 0.04)
            s = make_em_slice_card(yv, cube_center, w=2.1, h=1.4, show_color=True, skew=0.14)
            s.dest = dest
            slices.add(s)

        n_tr = ValueTracker(1)
        slice_cnt = counter("{:,.0f} slices", n_tr, at=[2.7, 2.15, 0], size=28, color=TEAL)
        self.add(slice_cnt)
        self.play(
            LaggedStart(*[s.animate.move_to(s.dest) for s in slices], lag_ratio=0.12),
            n_tr.animate.set_value(2000),
            run_time=2.3,
            rate_func=linear,
        )
        # Replace exact number with honest qualitative label
        many_lbl = T("thousands of slices", size=28, color=TEAL, weight=BOLD).move_to([2.7, 2.15, 0])
        self.play(swap(slice_cnt, many_lbl, run_time=0.4))

        self.at("rebuilds the full")
        rebuilt = build_tissue_cube(stack_center, scale=1.65, yaw=0.45, pitch=0.28, fill_op=0.04, show_bg=False)
        self.play(FadeOut(slices, run_time=0.5), Create(rebuilt.branch_c), Create(rebuilt.branch_b),
                  Create(rebuilt.branch_a), Create(rebuilt.branch_af), FadeIn(rebuilt.edges), run_time=1.3)
        self.finish()


class S03HsSlicing(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # start on Grade 7 so hop is visible!
        tag = scope_tag("schematic")
        cube_center = np.array([-3.3, -0.45, 0.0])
        cube = build_tissue_cube(cube_center, scale=1.65, yaw=0.42, pitch=0.28, fill_op=0.09)
        self.add(badge, tag, cube)

        self.at("why electrons fine")
        animate_badge_hop(self, badge, 1, run_time=0.6)

        # Zoom inset at right showing light wave blurring two closely spaced dark lines vs electron wave
        inset_bg = RoundedRectangle(corner_radius=0.16, width=6.2, height=4.0,
                                    stroke_color=TISSUE_GRAY, stroke_width=2.5,
                                    fill_color=DARK_EM, fill_opacity=0.96).move_to([2.6, 0.1, 0])
        # Two closely spaced dark vertical lines (no 'membrane' label!)
        line_l = Line([2.25, 1.55, 0], [2.25, -0.95, 0], color=TEXT, stroke_width=6)
        line_r = Line([2.95, 1.55, 0], [2.95, -0.95, 0], color=TEXT, stroke_width=6)
        line_l.layout_ok = True
        line_r.layout_ok = True

        # Computed broad light wave
        phase = ValueTracker(0.0)
        xs = np.linspace(-0.2, 5.4, 160)
        def _mk_wave(amp, wl, y_off, col, sw=4):
            def _fn():
                ph = phase.get_value()
                pts = [[inset_bg.get_left()[0] + 0.4 + x, y_off + amp * np.sin(TAU * x / wl - ph), 0] for x in xs]
                vm = VMobject(stroke_color=col, stroke_width=sw)
                vm.set_points_as_corners(pts)
                vm.layout_ok = True
                return vm
            return always_redraw(_fn)

        light_wave = _mk_wave(0.38, 2.7, 0.85, AMBER, sw=5)
        light_lbl = T("light wave: blurs pair", size=26, color=AMBER).move_to([2.6, -1.4, 0])
        self.play(FadeIn(inset_bg), FadeIn(line_l), FadeIn(line_r), FadeIn(light_lbl), run_time=0.45)
        self.add(light_wave)

        # Blurred single smear replacing the two crisp lines so they visibly blur and merge
        blur_band = VGroup(*[
            Rectangle(width=w, height=2.55, stroke_width=0, fill_color=TEXT, fill_opacity=op).move_to([2.6, 0.3, 0])
            for w, op in [
                (1.85, 0.05), (1.55, 0.07), (1.28, 0.09), (1.02, 0.11),
                (0.78, 0.12), (0.56, 0.11), (0.38, 0.09),
            ]
        ])
        for b in blur_band:
            b.layout_ok = True
        self.at("light blurs them")
        self.play(
            line_l.animate.set_stroke(opacity=0.08).shift(RIGHT * 0.22),
            line_r.animate.set_stroke(opacity=0.08).shift(LEFT * 0.22),
            FadeIn(blur_band),
            phase.animate.set_value(TAU * 0.9),
            run_time=1.0,
            rate_func=linear,
        )

        self.at("far shorter electron")
        elec_wave = _mk_wave(0.24, 0.48, -0.15, TEAL, sw=4)
        elec_lbl = T("shorter wavelength", size=26, color=TEAL).move_to([2.6, -1.4, 0])
        self.play(
            FadeOut(blur_band),
            FadeOut(light_wave),
            line_l.animate.set_stroke(opacity=1.0).shift(LEFT * 0.22),
            line_r.animate.set_stroke(opacity=1.0).shift(RIGHT * 0.22),
            swap(light_lbl, elec_lbl, run_time=0.45),
            run_time=0.5,
        )
        self.add(elec_wave)
        self.play(phase.animate.set_value(TAU * 2.2), run_time=1.3, rate_func=linear)

        self.at("serial block face")
        self.play(FadeOut(inset_bg), FadeOut(line_l), FadeOut(line_r), FadeOut(elec_wave), FadeOut(elec_lbl), run_time=0.4)
        sbf_lbl = T("serial block-face", size=30, color=TEXT, weight=BOLD).move_to([0.2, 2.75, 0])
        self.play(FadeIn(sbf_lbl), run_time=0.35)

        # Replace cube with flat-topped schematic block fixed on stage
        block_x = -2.8
        block_base_y = -2.2
        block_w = 2.9
        block_h = 2.35
        block_box = Rectangle(width=block_w, height=block_h, stroke_color=TISSUE_GRAY, stroke_width=3,
                              fill_color="#2D3748", fill_opacity=0.88)
        block_box.move_to([block_x, block_base_y + block_h / 2, 0])
        stage = Line([block_x - 1.9, block_base_y, 0], [block_x + 1.9, block_base_y, 0], color=TEXT, stroke_width=5)
        self.play(ReplacementTransform(cube, block_box), Create(stage), run_time=0.6)

        beam_src = Polygon([block_x - 0.35, 2.05, 0], [block_x + 0.35, 2.05, 0], [block_x, 1.55, 0],
                           stroke_color=TEAL, stroke_width=2.5, fill_color=TEAL, fill_opacity=0.3)
        self.play(FadeIn(beam_src), run_time=0.3)

        stack_x = 3.0
        stack_imgs = VGroup()
        slice_ys = [-0.6, 0.0, 0.6]

        def _scan_and_shave(i, scan_rt=0.8, shave_rt=0.75):
            top_y = block_box.get_top()[1]
            # Electron beam scans across top face
            beam = Line([block_x, 1.55, 0], [block_x - block_w / 2 + 0.1, top_y, 0], color=TEAL, stroke_width=3.5)
            beam.layout_ok = True
            self.add(beam)
            self.play(beam.animate.put_start_and_end_on([block_x, 1.55, 0], [block_x + block_w / 2 - 0.1, top_y, 0]),
                      run_time=scan_rt, rate_func=linear)
            self.remove(beam)
            # Digital image appears in stack at right in register
            img = make_em_slice_card(slice_ys[i], [stack_x, -1.05 + i * 0.68, 0], w=2.2, h=1.25, skew=0.14)
            stack_imgs.add(img)
            self.play(FadeIn(img, shift=LEFT * 0.25), run_time=0.35)
            # Blade shaves thin layer off the top
            if i == 0:
                self.at("blade shaves off")
            layer_h = 0.28
            shaved = Rectangle(width=block_w, height=layer_h, stroke_color=GOLD, stroke_width=1.8,
                               fill_color=TISSUE_GRAY, fill_opacity=0.75)
            shaved.move_to([block_x, top_y - layer_h / 2, 0])
            shaved.layout_ok = True
            blade = Polygon([block_x - 2.3, top_y - layer_h + 0.08, 0],
                            [block_x - 1.55, top_y - layer_h - 0.06, 0],
                            [block_x - 1.55, top_y - layer_h + 0.08, 0],
                            stroke_color=TEXT, stroke_width=2, fill_color=TEXT, fill_opacity=0.9)
            blade.layout_ok = True
            new_h = block_box.height - layer_h
            self.add(shaved, blade)
            self.play(
                blade.animate.shift(RIGHT * 3.8),
                shaved.animate.shift(RIGHT * 2.55 + UP * 0.24).rotate(-0.18).set_opacity(0.0),
                block_box.animate.stretch_to_fit_height(new_h).move_to([block_x, block_base_y + new_h / 2, 0]),
                run_time=shave_rt,
            )
            self.remove(shaved, blade)

        self.at("electrons scan")
        _scan_and_shave(0, scan_rt=0.9, shave_rt=0.85)
        self.at("block stays put")
        _scan_and_shave(1, scan_rt=0.65, shave_rt=0.6)
        _scan_and_shave(2, scan_rt=0.65, shave_rt=0.6)
        reg_lbl = T("images in register", size=26, color=TEAL).move_to([stack_x, 1.55, 0])
        self.play(FadeIn(reg_lbl), run_time=0.4)
        self.finish()


class S04HsConnectome(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Left aligned slice stack matching s03 + faint 3D volume space on right
        stack_x = -3.8
        ys = [-0.75, -0.35, 0.0, 0.35, 0.75]
        slices = VGroup()
        for i, yv in enumerate(ys):
            s = make_em_slice_card(yv, [stack_x, -0.95 + i * 0.56, 0], w=2.2, h=1.25, skew=0.14)
            slices.add(s)
        vol_box = DashedVMobject(
            Rectangle(width=6.9, height=4.1, stroke_color=TISSUE_GRAY, stroke_width=1.8).move_to([1.45, -0.2, 0]),
            num_dashes=36,
        )
        vol_box.layout_ok = True
        self.add(vol_box)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.1) for s in slices], lag_ratio=0.1), run_time=0.8)

        self.at("hand tracing is slow")
        hand_lbl = T("hand tracing", size=26, color=TEAL).move_to([stack_x, -2.35, 0])
        self.play(FadeIn(hand_lbl), run_time=0.3)
        # Trace TEAL contour slowly around slice 0 then slice 1
        c0 = slices[0].shapes[-1].copy().set_stroke(TEAL, 4.5).set_fill(opacity=0)
        c1 = slices[1].shapes[-1].copy().set_stroke(TEAL, 4.5).set_fill(opacity=0)
        self.play(Create(c0), run_time=0.9, rate_func=linear)
        self.play(Create(c1), run_time=0.9, rate_func=linear)

        self.at("segmentation")
        seg_lbl = T("segmentation", size=30, color=TEXT, weight=BOLD).move_to([stack_x, -2.35, 0])
        color_slices = VGroup(*[
            make_em_slice_card(yv, [stack_x, -0.95 + i * 0.56, 0], w=2.2, h=1.25, show_color=True, skew=0.14)
            for i, yv in enumerate(ys)
        ])
        self.play(
            swap(hand_lbl, seg_lbl, run_time=0.4),
            FadeOut(c0), FadeOut(c1),
            LaggedStart(*[ReplacementTransform(slices[i], color_slices[i]) for i in range(len(ys))], lag_ratio=0.06),
            run_time=1.3,
        )

        self.at("stacking matching outlines")
        trees = build_reconstructed_trees(x0=-2.0, x1=4.8, y_center=-0.2, y_scale=1.9, show_contacts=True)
        # Extrude branches smoothly from stack axis to right
        self.play(
            Create(trees.bg, run_time=1.4),
            Create(trees.c, run_time=1.8),
            Create(trees.b, run_time=1.8),
            Create(trees.a, run_time=1.8),
            Create(trees.af, run_time=1.8),
        )
        label_x = vol_box.get_right()[0] + 0.34
        lab_a = T("A", size=30, color=TEAL, weight=BOLD).move_to([label_x, trees.a.get_end()[1], 0])
        lab_b = T("B", size=30, color=AMBER, weight=BOLD).move_to([label_x, trees.b.get_end()[1], 0])
        lab_c = T("C", size=30, color=PURPLE, weight=BOLD).move_to([label_x, trees.c.get_end()[1], 0])
        self.play(FadeIn(lab_a), FadeIn(lab_b), FadeIn(lab_c), run_time=0.45)

        self.at("adding their connections")
        contact_lbl = T("contacts", size=26, color=TEXT).move_to([1.3, -2.55, 0])
        self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in trees.contacts], lag_ratio=0.18),
                  FadeIn(contact_lbl), run_time=0.9)

        self.at("connectome")
        conn_lbl = T("connectome", size=34, color=TEXT, weight=BOLD).move_to([1.4, 2.75, 0])
        self.play(FadeIn(conn_lbl, shift=DOWN * 0.1), run_time=0.5)
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        stack = build_mini_slice_stack([-4.3, -0.35, 0], n=5, w=1.55, h=1.2, dy=0.26)
        self.add(badge, tag, stack)

        # Three compact labeled objects (NO people, NO big cards, NO GOLD)
        xs = [-0.8, 2.1, 4.9]
        arrs = [
            Arrow([-3.25, -0.35, 0], [xs[0] - 1.0, -0.35, 0], color=TISSUE_GRAY, stroke_width=2.5, buff=0.1),
        ]

        # 1. neuroscientist: compact circuit of TEAL and AMBER branches
        n_a = VMobject(stroke_color=TEAL, stroke_width=6).set_points_smoothly(
            [[xs[0] - 0.8, -0.5, 0], [xs[0], 0.25, 0], [xs[0] + 0.8, -0.1, 0]])
        n_b = VMobject(stroke_color=AMBER, stroke_width=6).set_points_smoothly(
            [[xs[0] - 0.65, 0.55, 0], [xs[0] + 0.05, -0.35, 0], [xs[0] + 0.75, 0.5, 0]])
        n_dots = VGroup(*[Dot([xs[0] - 0.25 + 0.25 * i, 0.05, 0], radius=0.07, color=TEXT) for i in range(3)])
        obj1 = VGroup(n_a, n_b, n_dots)
        lbl1 = T("neuroscientist", size=24, color=TEAL).move_to([xs[0], -1.45, 0])

        # 2. cell biologist: cutaway dividing cell with pale GRAY/WHITE vesicles (never GOLD)
        cell_l = Circle(radius=0.58, stroke_color=TEXT, stroke_width=2.5, fill_color=DARK_EM, fill_opacity=0.85).move_to([xs[1] - 0.42, 0.0, 0])
        cell_r = Circle(radius=0.58, stroke_color=TEXT, stroke_width=2.5, fill_color=DARK_EM, fill_opacity=0.85).move_to([xs[1] + 0.42, 0.0, 0])
        ves_line = VGroup(*[Dot([xs[1], -0.32 + 0.16 * i, 0], radius=0.055, color=TEXT, fill_opacity=0.85) for i in range(5)])
        obj2 = VGroup(cell_l, cell_r, ves_line)
        lbl2 = T("cell biologist", size=24, color=TEXT).move_to([xs[1], -1.45, 0])

        # 3. developmental biologist: 3D cluster of embryo cells in neutral pale GRAY/BLUE (never TEAL/AMBER)
        emb = VGroup()
        offsets = [(-0.36, 0.24), (0.32, 0.26), (-0.42, -0.32), (0.28, -0.30), (0.0, 0.02)]
        for dx, dy in offsets:
            c = Circle(radius=0.38, stroke_color=MEMB_LINE, stroke_width=2,
                       fill_color=NEUTRAL_BLU, fill_opacity=0.45).move_to([xs[2] + dx, dy, 0])
            emb.add(c)
        lbl3 = T("developmental biologist", size=22, color=NEUTRAL_BLU).move_to([xs[2], -1.45, 0])

        self.at("neuroscientists")
        self.play(GrowArrow(arrs[0]), FadeIn(obj1, scale=0.85), FadeIn(lbl1), run_time=0.7)

        self.at("cell biologists")
        self.play(FadeIn(obj2, scale=0.85), FadeIn(lbl2), run_time=0.7)

        self.at("developmental biologists")
        self.play(FadeIn(emb, scale=0.85), FadeIn(lbl3), run_time=0.7)

        # Hold briefly then clear all three cleanly at the end of the scene (per visual note)
        rest = self.narration_s - self.elapsed() - 0.6
        if rest > 0.2:
            self.wait(rest)
        self.play(FadeOut(VGroup(arrs[0], obj1, lbl1, obj2, lbl2, emb, lbl3)), run_time=0.45)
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
        self.play(ReplacementTransform(trees, zbox), FadeIn(poly_a), FadeIn(poly_b), FadeIn(la), FadeIn(lb),
                  FadeIn(upper_ring), run_time=0.8)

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
        q_lbl = T("4× drive?", size=36, color=GOLD, weight=BOLD).move_to([0.45, 2.05, 0])
        self.play(FadeIn(q_lbl), run_time=0.4)

        self.at("20 divided by 5")
        eq_lbl = M("20 ÷ 5 = 4", size=34, color=TEXT).move_to([3.85, 2.05, 0])
        # Visual computed ratio bars (20 vs 5) beneath equation
        bar_ab = Rectangle(width=3.2, height=0.24, stroke_color=AMBER, stroke_width=2, fill_color=AMBER, fill_opacity=0.65)
        bar_ab.move_to([3.85, 1.38, 0])
        bar_ac = Rectangle(width=0.8, height=0.24, stroke_color=PURPLE, stroke_width=2, fill_color=PURPLE, fill_opacity=0.65)
        bar_ac.move_to([bar_ab.get_left()[0] + 0.4, 1.00, 0])
        self.play(FadeIn(eq_lbl, shift=RIGHT * 0.15), GrowFromEdge(bar_ab, LEFT), GrowFromEdge(bar_ac, LEFT), run_time=0.85)

        self.at("anatomy cannot prove")
        np_box = RoundedRectangle(corner_radius=0.12, width=2.2, height=0.62,
                                  stroke_color=TISSUE_GRAY, stroke_width=2.5,
                                  fill_color=DARK_EM, fill_opacity=0.92).move_to([0.45, 1.15, 0])
        np_txt = T("not proven", size=24, color=TISSUE_GRAY, weight=BOLD).move_to(np_box)
        self.play(q_lbl.animate.set_opacity(0.45), FadeIn(np_box), FadeIn(np_txt), run_time=0.55)

        self.at("synapse count")
        sc_chip = boxed_label("synapse count", color=GOLD, size=28, fill_opacity=0.2).move_to([2.15, 0.15, 0])
        self.play(FadeIn(sc_chip), run_time=0.45)

        self.at("strength")
        g1_box = RoundedRectangle(corner_radius=0.14, width=3.1, height=1.25,
                                  stroke_color=TISSUE_GRAY, stroke_width=2,
                                  fill_color=DARK_EM, fill_opacity=0.65).move_to([0.3, -1.25, 0])
        g1_lbl = T("strength ?", size=28, color=TISSUE_GRAY).move_to(g1_box)
        self.play(FadeIn(g1_box), FadeIn(g1_lbl), run_time=0.45)

        self.at("excites or inhibits")
        g2_box = RoundedRectangle(corner_radius=0.14, width=4.0, height=1.25,
                                  stroke_color=TISSUE_GRAY, stroke_width=2,
                                  fill_color=DARK_EM, fill_opacity=0.65).move_to([4.1, -1.25, 0])
        g2_lbl = T("sign: excite / inhibit ?", size=26, color=TISSUE_GRAY).move_to(g2_box)
        self.play(FadeIn(g2_box), FadeIn(g2_lbl), run_time=0.5)

        self.at("treating count")
        assump = T("assumption", size=30, color=GOLD, weight=BOLD).move_to([2.2, -2.45, 0])
        uline = Line(assump.get_corner(DL) + DOWN * 0.08, assump.get_corner(DR) + DOWN * 0.08, color=GOLD, stroke_width=4)
        self.play(FadeIn(assump), Create(uline), run_time=0.55)
        self.finish()


class S10GradErrors(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # start on College for hop
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Horizontal stack of 7 vertical schematic slices showing TEAL A (top) and AMBER B (bottom)
        xs = np.linspace(-4.2, 4.2, 7)
        slices = VGroup()
        for x in xs:
            plate = Rectangle(width=0.95, height=3.6, stroke_color=TISSUE_GRAY, stroke_width=2,
                              fill_color=DARK_EM, fill_opacity=0.88).move_to([x, -0.35, 0])
            plate.layout_ok = True
            slices.add(plate)
        a_segs = VGroup(*[
            RoundedRectangle(corner_radius=0.16, width=0.82, height=0.62,
                             stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.38).move_to([x, 0.55, 0])
            for x in xs
        ])
        b_segs = VGroup(*[
            RoundedRectangle(corner_radius=0.16, width=0.82, height=0.62,
                             stroke_color=AMBER, stroke_width=3, fill_color=AMBER, fill_opacity=0.38).move_to([x, -1.05, 0])
            for x in xs
        ])
        la = T("A", size=30, color=TEAL, weight=BOLD).next_to(a_segs[0], LEFT, buff=0.3)
        lb = T("B", size=30, color=AMBER, weight=BOLD).next_to(b_segs[0], LEFT, buff=0.3)
        self.add(slices, a_segs, b_segs, la, lb)

        self.at("what else can")
        animate_badge_hop(self, badge, 3, run_time=0.6)

        self.at("split one branch")
        # Upper left: middle-left slice (index 1) blurs and TEAL snaps into two pieces with RED break icon
        blur_rect = Rectangle(width=0.98, height=1.15, stroke_color=RED_ERR, stroke_width=2.5,
                              fill_color=TISSUE_GRAY, fill_opacity=0.55).move_to([xs[1], 0.55, 0])
        blur_rect.layout_ok = True
        split_x = VGroup(
            Line([xs[1] - 0.18, 0.37, 0], [xs[1] + 0.18, 0.73, 0], color=RED_ERR, stroke_width=5),
            Line([xs[1] - 0.18, 0.73, 0], [xs[1] + 0.18, 0.37, 0], color=RED_ERR, stroke_width=5),
        )
        split_x.layout_ok = True
        split_lbl = T("split error", size=26, color=RED_ERR, weight=BOLD).move_to([xs[1], 1.85, 0])
        self.play(FadeOut(a_segs[1]), FadeIn(blur_rect), Create(split_x), FadeIn(split_lbl), run_time=0.65)

        self.at("merge two neighbors")
        # Lower right: slice 5 TEAL spills down across membrane into AMBER
        spill = RoundedRectangle(corner_radius=0.18, width=0.86, height=2.25,
                                 stroke_color=RED_ERR, stroke_width=4,
                                 fill_color=TEAL, fill_opacity=0.45).move_to([xs[5], -0.25, 0])
        spill.layout_ok = True
        merge_lbl = T("merge error", size=26, color=RED_ERR, weight=BOLD).move_to([xs[5], -2.6, 0])
        self.play(ReplacementTransform(VGroup(a_segs[5], b_segs[5]), spill), FadeIn(merge_lbl), run_time=0.65)

        self.at("checking outlines")
        check_bar = Line([xs[0] - 0.65, 1.55, 0], [xs[0] - 0.65, -2.25, 0], color=TEXT, stroke_width=5)
        check_bar.layout_ok = True
        check_lbl = T("manual check", size=26, color=TEXT, weight=BOLD).move_to([0.0, 2.55, 0])
        self.add(check_bar)
        self.play(FadeIn(check_lbl), check_bar.animate.shift(RIGHT * 9.7), run_time=1.4, rate_func=linear)
        self.remove(check_bar)

        self.at("real branches stay")
        # Crisp WHITE outlines on continuous segments (0, 2, 3, 4, 6)
        cont_outlines = VGroup(*[
            RoundedRectangle(corner_radius=0.18, width=0.86, height=0.66, stroke_color=TEXT, stroke_width=3.5, fill_opacity=0)
            .move_to(a_segs[i])
            for i in (0, 2, 3, 4, 6)
        ])
        self.play(LaggedStart(*[Create(o) for o in cont_outlines], lag_ratio=0.1), run_time=0.9)

        # NOTE: words.json transcribes "breaks" as "brakes"
        self.at("brakes or jumps")
        dashed_bridge = DashedLine([xs[0] + 0.42, 0.55, 0], [xs[2] - 0.42, 0.55, 0], color=TEXT, stroke_width=3, dash_length=0.14)
        dashed_bridge.layout_ok = True
        flag1 = boxed_label("flag for review", color=RED_ERR, size=22, pad=0.12).move_to([xs[1], -2.6, 0])
        flag2 = boxed_label("flag for review", color=RED_ERR, size=22, pad=0.12).move_to([xs[5], 1.85, 0])
        self.play(Create(dashed_bridge), FadeIn(flag1), FadeIn(flag2), run_time=0.65)
        self.finish()


def _make_waveform(origin, width=2.4, height=0.8, amp=0.35, color=GREEN_ACT, dashed=False, phase=0.0):
    xs = np.linspace(0, width, 70)
    ys = amp * (np.exp(-((xs - width * 0.30) / 0.16) ** 2) + 0.75 * np.exp(-((xs - width * 0.68) / 0.18) ** 2))
    pts = [origin + np.array([x, y, 0]) for x, y in zip(xs, ys)]
    vm = VMobject(stroke_color=color, stroke_width=3.5 if not dashed else 2.5)
    vm.set_points_as_corners(pts)
    if dashed:
        vm = DashedVMobject(vm, num_dashes=18)
    vm.layout_ok = True
    return vm


class S11GradFunction(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Clean A -> B schematic circuit
        a_line = Line([-4.6, 0.8, 0], [0.8, 0.8, 0], color=TEAL, stroke_width=10)
        b_line = Line([-4.6, -0.8, 0], [0.8, -0.8, 0], color=AMBER, stroke_width=10)
        la = T("A", size=30, color=TEAL, weight=BOLD).next_to(a_line, LEFT, buff=0.22)
        lb = T("B", size=30, color=AMBER, weight=BOLD).next_to(b_line, LEFT, buff=0.22)
        syns = VGroup(*[Dot([x, 0.0, 0], radius=0.11, color=GOLD) for x in (-2.5, -1.6, -0.7)])
        for s in syns:
            s.layout_ok = True
        conns = VGroup(*[Line([x, 0.72, 0], [x, -0.72, 0], color=GOLD, stroke_width=2.5) for x in (-2.5, -1.6, -0.7)])
        circuit = VGroup(conns, a_line, b_line, syns, la, lb)
        self.add(circuit)

        self.at("dead snapshot")
        no_act = T("no activity ?", size=28, color=TISSUE_GRAY).move_to([3.3, 0.0, 0])
        self.play(circuit.animate.set_opacity(0.45), FadeIn(no_act), run_time=0.55)

        self.at("measuring live activity")
        self.play(FadeOut(no_act), circuit.animate.set_opacity(1.0), run_time=0.35)
        rec_lbl = T("record activity first", size=26, color=GREEN_ACT, weight=BOLD).move_to([0.0, 2.35, 0])
        wf_a = _make_waveform(np.array([1.3, 0.48, 0]), width=2.4, amp=0.55, color=GREEN_ACT)
        wf_b = _make_waveform(np.array([1.3, -1.12, 0]), width=2.4, amp=0.52, color=GREEN_ACT)
        pulse_a = Dot([-4.6, 0.8, 0], radius=0.16, color=GREEN_ACT)
        pulse_b = Dot([-4.6, -0.8, 0], radius=0.16, color=GREEN_ACT)
        pulse_a.layout_ok = True
        pulse_b.layout_ok = True
        self.play(FadeIn(rec_lbl), run_time=0.3)
        self.add(pulse_a, pulse_b)
        self.play(
            pulse_a.animate.move_to([0.8, 0.8, 0]),
            pulse_b.animate.move_to([0.8, -0.8, 0]),
            Create(wf_a), Create(wf_b),
            run_time=1.8,
            rate_func=linear,
        )
        self.remove(pulse_a, pulse_b)

        self.at("reconstructing that same")
        same_lbl = T("same tissue", size=26, color=TEAL, weight=BOLD).move_to([0.0, 2.35, 0])
        slice_bars = VGroup(*[
            Line([x, 1.35, 0], [x, -1.35, 0], color=TISSUE_GRAY, stroke_width=2.5, stroke_opacity=0.65)
            for x in np.linspace(-4.1, 0.4, 7)
        ])
        scan_line = Line([-4.4, 1.4, 0], [-4.4, -1.4, 0], color=TEAL, stroke_width=4)
        scan_line.layout_ok = True
        self.add(scan_line)
        self.play(swap(rec_lbl, same_lbl, run_time=0.4),
                  LaggedStart(*[Create(sb) for sb in slice_bars], lag_ratio=0.14),
                  scan_line.animate.shift(RIGHT * 5.0),
                  run_time=2.8,
                  rate_func=linear)
        self.remove(scan_line)

        self.at("testing whether a path")
        live_lbl = T("separate live test", size=28, color=TEXT, weight=BOLD).move_to([0.0, 2.35, 0])
        self.play(FadeOut(slice_bars), swap(same_lbl, live_lbl, run_time=0.4), run_time=0.5)

        self.at("blocking it")
        # Dark SLATE bar with crisp white text (never RED!) — opaque plate hiding connectors behind
        blk_bar = RoundedRectangle(corner_radius=0.12, width=3.1, height=0.68,
                                   stroke_color=TEXT, stroke_width=2.5,
                                   fill_color=SLATE_BLK, fill_opacity=1.0).move_to([-1.6, 0.0, 0])
        blk_bar.set_z_index(10)
        blk_txt = T("block path", size=26, color=TEXT, weight=BOLD).move_to(blk_bar)
        blk_txt.set_z_index(11)
        self.play(FadeIn(blk_bar), FadeIn(blk_txt), syns.animate.set_opacity(0.0), conns.animate.set_opacity(0.18), run_time=0.6)

        self.at("see if that response")
        wf_orig = _make_waveform(np.array([1.3, -1.12, 0]), width=2.4, amp=0.52, color=TISSUE_GRAY, dashed=True)
        wf_drop = _make_waveform(np.array([1.3, -1.12, 0]), width=2.4, amp=0.20, color=GREEN_ACT)
        drop_lbl = T("if needed: drops", size=24, color=GREEN_ACT).move_to([4.85, -1.1, 0])
        unblk_lbl = T("no effect (unblocked)", size=22, color=TISSUE_GRAY).move_to([4.85, -0.5, 0])
        self.play(
            ReplacementTransform(wf_b, wf_drop),
            FadeIn(wf_orig),
            FadeIn(drop_lbl),
            FadeIn(unblk_lbl),
            run_time=0.9,
        )
        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        stack = build_mini_slice_stack([-4.3, -0.35, 0], n=5, w=1.55, h=1.2, dy=0.26)
        self.add(badge, tag, stack)

        xs = [-0.9, 2.0, 4.9]
        arr = Arrow([-3.25, -0.35, 0], [xs[0] - 1.0, -0.35, 0], color=TISSUE_GRAY, stroke_width=2.5, buff=0.1)

        # 1. whole-brain wiring maps: compact node-and-edge cube
        nodes = VGroup(*[
            Dot([xs[0] + dx, dy, 0], radius=0.11, color=TEAL if i % 2 == 0 else AMBER)
            for i, (dx, dy) in enumerate([(-0.68, 0.56), (0.58, 0.66), (-0.58, -0.56), (0.68, -0.45), (0.0, 0.06)])
        ])
        edges = VGroup(*[
            Line(nodes[a].get_center(), nodes[b].get_center(), color=TISSUE_GRAY, stroke_width=2.5)
            for a, b in [(0, 1), (0, 2), (0, 4), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
        ])
        obj1 = VGroup(edges, nodes)
        lbl1 = T("whole-brain\nwiring maps", size=24, color=TEAL).move_to([xs[0], -1.6, 0])

        # 2. cell-type catalogs: three distinct branching neuron silhouettes
        n1 = VGroup(Line([xs[1] - 0.72, -0.68, 0], [xs[1] - 0.72, 0.58, 0], color=TEAL, stroke_width=5),
                    Line([xs[1] - 0.72, 0.12, 0], [xs[1] - 1.0, 0.50, 0], color=TEAL, stroke_width=3.5),
                    Line([xs[1] - 0.72, 0.12, 0], [xs[1] - 0.44, 0.50, 0], color=TEAL, stroke_width=3.5))
        n2 = VGroup(Line([xs[1], -0.68, 0], [xs[1], 0.42, 0], color=AMBER, stroke_width=5),
                    Circle(radius=0.22, stroke_color=AMBER, stroke_width=3.5).move_to([xs[1], 0.52, 0]))
        n3 = VGroup(Line([xs[1] + 0.72, -0.68, 0], [xs[1] + 0.72, 0.48, 0], color=PURPLE, stroke_width=5),
                    Line([xs[1] + 0.72, 0.30, 0], [xs[1] + 0.44, 0.64, 0], color=PURPLE, stroke_width=3.5),
                    Line([xs[1] + 0.72, 0.30, 0], [xs[1] + 1.0, 0.64, 0], color=PURPLE, stroke_width=3.5),
                    Line([xs[1] + 0.72, -0.06, 0], [xs[1] + 0.44, 0.14, 0], color=PURPLE, stroke_width=3.5),
                    Line([xs[1] + 0.72, -0.06, 0], [xs[1] + 1.0, 0.14, 0], color=PURPLE, stroke_width=3.5))
        obj2 = VGroup(n1, n2, n3)
        lbl2 = T("cell-type\ncatalogs", size=24, color=TEXT).move_to([xs[1], -1.6, 0])

        # 3. nanoscale cell maps: cutaway cell with internal membranes/vesicles in pale GRAY/BLUE (never GOLD)
        outer = Circle(radius=0.82, stroke_color=MEMB_LINE, stroke_width=3, fill_color=DARK_EM, fill_opacity=0.88).move_to([xs[2], 0.0, 0])
        inner = VGroup(
            Arc(radius=0.44, start_angle=0.2, angle=2.4, color=NEUTRAL_BLU, stroke_width=3.5).move_to([xs[2] - 0.06, 0.10, 0]),
            Arc(radius=0.28, start_angle=-2.5, angle=2.2, color=NEUTRAL_BLU, stroke_width=3.5).move_to([xs[2] + 0.10, -0.12, 0]),
            Dot([xs[2] + 0.32, 0.34, 0], radius=0.075, color=TEXT),
            Dot([xs[2] - 0.34, -0.30, 0], radius=0.065, color=TEXT),
            Dot([xs[2] + 0.14, 0.42, 0], radius=0.065, color=NEUTRAL_BLU),
        )
        obj3 = VGroup(outer, inner)
        lbl3 = T("nanoscale\ncell maps", size=24, color=NEUTRAL_BLU).move_to([xs[2], -1.6, 0])

        self.at("whole brain")
        self.play(GrowArrow(arr), Create(edges), LaggedStart(*[FadeIn(n, scale=0.5) for n in nodes], lag_ratio=0.1), FadeIn(lbl1), run_time=1.0)
        self.at("cell type")
        self.play(Create(n1), Create(n2), Create(n3), FadeIn(lbl2), run_time=1.1)
        self.at("nanoscale")
        self.play(Create(outer), Create(inner), FadeIn(lbl3), run_time=1.1)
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
        self.play(ReplacementTransform(badge, lad), run_time=0.6)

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
