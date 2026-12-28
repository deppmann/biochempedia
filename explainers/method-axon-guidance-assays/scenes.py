# ==============================================================================
# COLOUR MAP (held constant across the entire film; one colour per concept)
#   NERVE   = TEAL (#3FB8C0)    : nerve cells, tissue explants, axons, growth cones
#   SIGNAL  = AMBER (#E5A032)   : test signal (always amber; never recolored by outcome)
#   ATTRACT = GREEN (#4FD17A)   : observed or possible attractive response (bend / label)
#   REPEL   = CORAL (#E06356)   : observed or possible repulsive response (bend / label)
#   SLATE   = #92A3B4           : dish, gel mesh, neutral lanes, comparison dish,
#                                 control / failure / damage / uncertainty labels
#   GOLD    = #D4A843           : hop ladder highlight, level name, predict question
#   TEXT    = #ECEFF4           : primary labels
#
# ONE WORLD CARRIED:
#   A top-down circular SLATE culture dish (filling ~70% of frame height) with a
#   fixed TEAL nerve-cell tissue cluster on the left and an AMBER signal source on
#   the right. The same dish is zoomed, laid with gel or stripes, split into
#   Dish A / Dish B, paired with a matched control dish, and brought back in the close.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
#   s00_g7_hook       : Short axons grow outward and growth-cone filopodia probe
#                       continuously using sinusoidal time-driven angles; '?' pops.
#   s02_g7_analogy    : Pointer travels along test track and deflects at AMBER sign;
#                       track morphs into dish + axon; cone bends toward (trial 1)
#                       then resets and bends away (trial 2), computed via arc curves.
#   s03_hs_gel        : Hex hops G7->HS; zoomed cone bends toward denser upper dots;
#                       pull back to collagen gel mesh where AMBER dots diffuse
#                       radially (r = D*t); axons bend toward then away after arrival.
#   s04_hs_surface    : Alternating SLATE / fixed-AMBER lanes; growing tips turn
#                       along SLATE lanes at borders (never enter AMBER); clear to
#                       6 cones bathed evenly in AMBER; stopwatch ticks; 4 of 6 fans
#                       fold smoothly into blunt tips, live tally 0->4 of 6.
#   s05_hs_uses       : Dish shrinks left (axons still probing); 3 small labeled
#                       schematic objects animate sequentially (wiring diagram,
#                       dripping column, cut-fiber gap).
#   s06_col_readout   : Hex hops HS->College; radial axons grow outward; sector
#                       brackets highlight sample near/far axons; outgrowth morphs
#                       through near/far ratios ~1, >1, <1 computed from actual means.
#   s07_col_predict   : Dish splits into Dish A (near 100, far 400 µm) and Dish B
#                       (100, 100 µm) drawn to exact 1:4 scale; tips sway gently;
#                       question card appears.
#   s09_col_answer    : Dish A and B build arithmetic term by term (100/400 = 0.25,
#                       100/100 = 1) matching the drawn proportional lengths.
#   s10_grad_controls : Hex hops College->Graduate; Dish A slides left beside a
#                       matched no-signal control dish; control grows even, cycles
#                       through uneven & stunted failure states, returns even; zoom
#                       to slow vs dying near-side axons; pull back with ticking
#                       clock and lengthening living axons.
#   s11_grad_limits   : Micropipette releases one-sided diffusing AMBER cloud; cone
#                       bends away; collapse dish washes AMBER dots out and fans
#                       reopen; reset shows folded damage state; return to reopened
#                       fans with 'reversible harm?'.
#   s12_grad_enabled  : Dish shrinks left; 3 small schematic objects animate on
#                       each clause (netrins toward, semaphorins away, ephrins
#                       ordered gradient map).
#   s13_close         : Corner badge grows into full HopLadder (Graduate); Dish A
#                       returns right with probing cone; 4 rung lines fill on cues.
# ==============================================================================
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# Concept palette
NERVE = TEAL          # #3FB8C0
SIGNAL = "#E5A032"    # AMBER
ATTRACT = "#4FD17A"   # GREEN
REPEL = "#E06356"     # CORAL
SLATE = "#92A3B4"     # neutral dish / gel / controls / uncertainty

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Test one signal at a time",
    "Match the dish to the signal",
    "Compare near and far axon growth",
    "Check steering, growth, and survival",
]

# Dish default geometry (fills ~70% of frame height 8.0 -> diameter 5.5)
DISH_C = np.array([0.35, -0.20, 0.0])
DISH_R = 2.65
TISSUE_OFFSET = np.array([-1.25, 0.0, 0.0])
SOURCE_OFFSET = np.array([1.35, 0.0, 0.0])


# ------------------------------------------------------------------ level badge
def level_badge(level_idx):
    """Fixed top-left corner mini HopLadder + GOLD level name.
    Fits inside x: -6.3..-3.6 (text slightly past -3.6 for 'High school'), y: 1.7..3.5.
    """
    x = -5.88
    half = 0.22
    y_bot = 1.98
    dy = 0.40
    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, y_bot + 3 * dy + 0.16, 0],
             color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * dy, 0], [x + half, y_bot + i * dy, 0],
             color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True
    gold_rung = Line(
        [x - half * 0.85, y_bot + level_idx * dy, 0],
        [x + half * 0.85, y_bot + level_idx * dy, 0],
        color=GOLD, stroke_width=4.5,
    )
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True
    hexm = hex_mascot(0.46)
    hexm.move_to([x, y_bot + level_idx * dy + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True
    name = T(LEVEL_NAMES[level_idx], size=32, color=GOLD, weight=BOLD)
    name.move_to([x + half + 0.26, y_bot + 1.5 * dy, 0], aligned_edge=LEFT)
    name.layout_ok = True
    g = VGroup(rails, rungs, gold_rung, hexm, name)
    g.x, g.half, g.y_bot, g.dy = x, half, y_bot, dy
    g.gold_rung = gold_rung
    g.hexm = hexm
    g.name = name
    g.level_idx = level_idx
    return g


def badge_hop(scene, badge, new_idx, run_time=0.6):
    """Hex arcs up one rung, gold bar slides up, level name swaps, single 1.25x pop."""
    old_idx = badge.level_idx
    badge.level_idx = new_idx
    new_y = badge.y_bot + new_idx * badge.dy
    new_stand = np.array([badge.x, new_y + badge.hexm.height / 2 + 0.03, 0])
    new_name = T(LEVEL_NAMES[new_idx], size=32, color=GOLD, weight=BOLD)
    new_name.move_to([badge.x + badge.half + 0.26, badge.y_bot + 1.5 * badge.dy, 0], aligned_edge=LEFT)
    new_name.layout_ok = True
    old_name = badge.name
    badge.name = new_name
    badge.submobjects[4] = new_name
    arc = -1.15 if new_idx > old_idx else 1.15
    scene.play(
        badge.hexm.animate(path_arc=arc).move_to(new_stand),
        badge.gold_rung.animate.move_to([badge.x, new_y, 0]),
        swap(old_name, new_name, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.play(
        badge.hexm.animate.scale(1.25),
        rate_func=there_and_back,
        run_time=0.22,
    )


# ------------------------------------------------------------------ world helpers
def make_dish(center=DISH_C, radius=DISH_R, stroke_color=SLATE, dashed=False, stroke_width=4.0):
    bg = Circle(radius=radius, color=stroke_color, stroke_width=0,
                fill_color="#121822", fill_opacity=0.92).move_to(center)
    rim = Circle(radius=radius, color=stroke_color, stroke_width=stroke_width).move_to(center)
    if dashed:
        rim = DashedVMobject(rim, num_dashes=44, dashed_ratio=0.55)
    rim.layout_ok = True
    bg.layout_ok = True
    return VGroup(bg, rim)


def make_tissue(center, radius=0.42, seed=1, color=NERVE, opacity=1.0):
    """Organic cluster of nerve cell bodies."""
    rng = np.random.default_rng(seed)
    g = VGroup()
    core = Circle(radius=radius * 0.72, stroke_width=0, fill_color=color, fill_opacity=0.55 * opacity).move_to(center)
    g.add(core)
    for i in range(14):
        ang = rng.uniform(0, TAU)
        rr = rng.uniform(0.10, radius * 0.78)
        cr = rng.uniform(radius * 0.16, radius * 0.28)
        c = Circle(radius=cr, stroke_color=color, stroke_width=1.4,
                   fill_color=color, fill_opacity=0.78 * opacity).move_to(
            center + np.array([rr * np.cos(ang), rr * np.sin(ang), 0])
        )
        g.add(c)
    g.layout_ok = True
    return g


def make_source_cloud(center, radius=0.75, seed=2, color=SIGNAL):
    """Soft AMBER cloud representing a mystery / diffusible molecule."""
    rng = np.random.default_rng(seed)
    g = VGroup()
    for r_frac, op in [(1.15, 0.08), (0.85, 0.14), (0.58, 0.22), (0.34, 0.34)]:
        g.add(Circle(radius=radius * r_frac, stroke_width=0, fill_color=color, fill_opacity=op).move_to(center))
    for _ in range(18):
        ang = rng.uniform(0, TAU)
        rr = rng.uniform(0, radius * 0.85)
        dot = Dot(center + np.array([rr * np.cos(ang), rr * np.sin(ang), 0]),
                  radius=rng.uniform(0.032, 0.055), color=color)
        dot.set_opacity(rng.uniform(0.55, 0.92))
        g.add(dot)
    g.layout_ok = True
    return g


def make_source_piece(center, radius=0.38, color=SIGNAL, empty=False):
    """Solid tissue/agar source piece (AMBER with dots, or empty SLATE control)."""
    g = VGroup()
    fill_op = 0.14 if empty else 0.32
    shape = RegularPolygon(n=7, radius=radius, color=color, stroke_width=2.8,
                           fill_color=color, fill_opacity=fill_op).move_to(center)
    shape.rotate(0.28)
    g.add(shape)
    if not empty:
        rng = np.random.default_rng(17)
        for _ in range(10):
            ang = rng.uniform(0, TAU)
            rr = rng.uniform(0.0, radius * 0.62)
            g.add(Dot(center + np.array([rr * np.cos(ang), rr * np.sin(ang), 0]),
                      radius=0.04, color=color))
    g.layout_ok = True
    return g


def make_gel_mesh(center, radius, seed=3):
    """Subtle SLATE fibrous collagen mesh clipped inside the dish."""
    rng = np.random.default_rng(seed)
    g = VGroup()
    for _ in range(28):
        ang = rng.uniform(0, np.pi)
        offset = rng.uniform(-radius * 0.88, radius * 0.88)
        d = np.array([np.cos(ang), np.sin(ang), 0])
        n = np.array([-np.sin(ang), np.cos(ang), 0])
        half_len = np.sqrt(max(0.0, radius * radius - offset * offset)) * 0.97
        if half_len < 0.3:
            continue
        p0 = center + n * offset - d * half_len
        p1 = center + n * offset + d * half_len
        ln = Line(p0, p1, color=SLATE, stroke_width=1.1).set_opacity(0.22)
        g.add(ln)
    g.layout_ok = True
    return g


def axon_points(start, length, angle0, bend=0.0, n_pts=20):
    """Compute smooth parametric axon path points ending at exact tangent angle."""
    s = np.linspace(0.0, 1.0, n_pts)
    # Linear curvature profile: tangent rotates smoothly from angle0 to angle0 + bend
    theta = angle0 + bend * (s ** 1.35)
    ds = (length / max(n_pts - 1, 1))
    pts = [np.array([start[0], start[1], 0.0])]
    for i in range(1, n_pts):
        ang = 0.5 * (theta[i - 1] + theta[i])
        pts.append(pts[-1] + ds * np.array([np.cos(ang), np.sin(ang), 0.0]))
    return pts, theta[-1]


def growth_cone_mob(tip, angle, spread=1.0, phase=0.0, color=NERVE, scale=1.0, opacity=1.0):
    """Flat waving fan of thin spikes (filopodia) when spread=1, folded blunt tip when spread~0.08."""
    fwd = np.array([np.cos(angle), np.sin(angle), 0.0])
    left = np.array([-np.sin(angle), np.cos(angle), 0.0])
    g = VGroup()
    sp = float(np.clip(spread, 0.06, 1.25))
    if sp > 0.2:
        fan_w = 0.14 * scale * sp
        fan_l = 0.18 * scale * (0.65 + 0.35 * sp)
        palm = Polygon(
            tip - fwd * 0.02 * scale,
            tip + fwd * fan_l * 0.65 + left * fan_w,
            tip + fwd * fan_l,
            tip + fwd * fan_l * 0.65 - left * fan_w,
            stroke_color=color, stroke_width=1.6,
            fill_color=color, fill_opacity=0.82 * opacity,
        )
        g.add(palm)
        # 5 probing filopodia spikes
        for k, base_a in enumerate((-0.95, -0.45, 0.0, 0.45, 0.95)):
            wiggle = 0.16 * np.sin(phase * 3.1 + k * 1.45) * sp
            ray_a = angle + base_a * sp * 0.85 + wiggle
            ray_len = scale * (0.20 + 0.11 * sp + 0.05 * np.sin(phase * 2.4 + k * 2.1) * sp)
            p0 = tip + fwd * 0.08 * scale * sp + left * (base_a * 0.09 * scale * sp)
            p1 = p0 + ray_len * np.array([np.cos(ray_a), np.sin(ray_a), 0.0])
            ln = Line(p0, p1, color=color, stroke_width=max(1.5, 2.2 * scale)).set_opacity(opacity)
            ln.set_cap_style(CapStyleType.ROUND)
            g.add(ln)
    else:
        # Collapsed blunt tip
        bulb = Ellipse(width=0.18 * scale, height=0.09 * scale,
                       stroke_color=color, stroke_width=1.5,
                       fill_color=color, fill_opacity=0.85 * opacity)
        bulb.rotate(angle)
        bulb.move_to(tip + fwd * 0.05 * scale)
        g.add(bulb)
    g.layout_ok = True
    return g


def build_axon(start, length, angle0, bend=0.0, spread=1.0, phase=0.0,
               color=NERVE, width=3.4, cone_scale=0.85, opacity=1.0):
    """Continuous TEAL axon curve + growth cone mounted at exact curve endpoint."""
    pts, end_ang = axon_points(start, max(0.05, length), angle0, bend)
    path = VMobject(color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0.0)
    path.set_points_as_corners(pts)
    path.make_smooth()
    path.set_cap_style(CapStyleType.ROUND)
    path.layout_ok = True
    cone = growth_cone_mob(pts[-1], end_ang, spread=spread, phase=phase,
                           color=color, scale=cone_scale, opacity=opacity)
    return VGroup(path, cone)


def compute_radial_lengths(n_axons, near_mean, far_mean, seed=10, noise=0.11):
    """Generate angles and lengths whose near-sector and far-sector sample means
    match near_mean and far_mean closely and deterministically."""
    rng = np.random.default_rng(seed)
    angles = np.linspace(0, TAU, n_axons, endpoint=False) + rng.uniform(-0.04, 0.04, n_axons)
    w = 0.5 * (1.0 + np.cos(angles))  # 1 at angle=0 (near/right), 0 at angle=pi (far/left)
    base = far_mean + (near_mean - far_mean) * w
    raw = base * (1.0 + rng.uniform(-noise, noise, n_axons))
    # Exact sector mean calibration: near = |angle| < 50 deg, far = |angle - pi| < 50 deg
    ang_mod = (angles + np.pi) % TAU - np.pi
    near_mask = np.abs(ang_mod) < np.deg2rad(50)
    far_mask = np.abs(ang_mod) > np.deg2rad(130)
    if np.any(near_mask) and np.mean(raw[near_mask]) > 0:
        raw[near_mask] *= near_mean / np.mean(raw[near_mask])
    if np.any(far_mask) and np.mean(raw[far_mask]) > 0:
        raw[far_mask] *= far_mean / np.mean(raw[far_mask])
    return angles, np.maximum(raw, 0.06), near_mask, far_mask


def make_radial_group(center, r_inner, angles, lengths, phase=0.0, color=NERVE,
                      width=2.6, cone_scale=0.38, highlight_mask=None, hi_color=GOLD):
    g = VGroup()
    for i, (a, L) in enumerate(zip(angles, lengths)):
        start = center + r_inner * np.array([np.cos(a), np.sin(a), 0.0])
        is_hi = highlight_mask is not None and highlight_mask[i]
        col = hi_color if is_hi else color
        w = width * 1.45 if is_hi else width
        g.add(build_axon(start, L, a, bend=0.0, spread=0.85, phase=phase + i * 0.4,
                         color=col, width=w, cone_scale=cone_scale))
    g.layout_ok = True
    return g


def make_stopwatch(center, radius=0.40, angle_val=0.0, color=SLATE):
    """Plain schematic stopwatch with NO numbers."""
    ring = Circle(radius=radius, color=color, stroke_width=3.0).move_to(center)
    btn = Line(center + UP * radius, center + UP * (radius + 0.12), color=color, stroke_width=4.0)
    cap = Line(center + UP * (radius + 0.12) + LEFT * 0.10,
               center + UP * (radius + 0.12) + RIGHT * 0.10, color=color, stroke_width=3.5)
    ticks = VGroup(*[
        Line(center + (radius * 0.80) * np.array([np.cos(a), np.sin(a), 0]),
             center + (radius * 0.94) * np.array([np.cos(a), np.sin(a), 0]),
             color=color, stroke_width=2.0)
        for a in np.linspace(0, TAU, 12, endpoint=False)
    ])
    hand_ang = np.pi / 2 - angle_val
    hand = Line(center, center + (radius * 0.68) * np.array([np.cos(hand_ang), np.sin(hand_ang), 0]),
                color=GOLD, stroke_width=3.2)
    hand.set_cap_style(CapStyleType.ROUND)
    hub = Dot(center, radius=0.04, color=TEXT)
    g = VGroup(ring, btn, cap, ticks, hand, hub)
    g.layout_ok = True
    return g


def make_bracket(p_start, p_end, offset_vec, label_text, color=SLATE, size=24):
    """Clean dimension bracket with label outside the dish."""
    a = p_start + offset_vec
    b = p_end + offset_vec
    main = Line(a, b, color=color, stroke_width=2.6)
    tick_dir = offset_vec / max(np.linalg.norm(offset_vec), 1e-6) * 0.11
    t1 = Line(a - tick_dir, a + tick_dir, color=color, stroke_width=2.6)
    t2 = Line(b - tick_dir, b + tick_dir, color=color, stroke_width=2.6)
    lab = T(label_text, size=size, color=color)
    mid = 0.5 * (a + b)
    if abs(offset_vec[1]) >= abs(offset_vec[0]):
        lab.move_to(mid + (UP if offset_vec[1] > 0 else DOWN) * 0.28)
    else:
        lab.next_to(mid, RIGHT if offset_vec[0] > 0 else LEFT, buff=0.14)
    g = VGroup(main, t1, t2, lab)
    g.layout_ok = True
    return g


def build_split_dishes():
    """Shared exact builder for S07ColPredict, S08Pause, and S09ColAnswer.
    Scale: 100 µm = 0.30 scene units, 400 µm = 1.20 scene units (exact 1:4 ratio).
    """
    unit_100 = 0.30
    r_dish = 1.88
    c_a = np.array([-3.10, -0.25, 0.0])
    c_b = np.array([3.10, -0.25, 0.0])
    t_off_a = np.array([0.42, 0.12, 0.0])   # shifted right so far 400 µm fits inside dish
    t_off_b = np.array([-0.15, 0.12, 0.0])
    r_in = 0.22

    def one_dish(center, t_off, near_len, far_len, title, seed, near_lbl, far_lbl):
        dish = make_dish(center, radius=r_dish, stroke_color=SLATE, stroke_width=3.6)
        mesh = make_gel_mesh(center, r_dish * 0.96, seed=seed)
        tc = center + t_off
        sc = center + np.array([r_dish - 0.46, 0.12, 0.0])
        tissue = make_tissue(tc, radius=0.25, seed=seed + 1)
        source = make_source_piece(sc, radius=0.25, color=SIGNAL)
        angles, lens, _, _ = compute_radial_lengths(22, near_len, far_len, seed=seed + 2, noise=0.05)
        axons = make_radial_group(tc, r_in, angles, lens, color=NERVE, width=2.3, cone_scale=0.28)
        head = T(title, size=28, color=TEXT, weight=BOLD).move_to(center + UP * (r_dish + 0.28))
        # Brackets placed cleanly below axons
        b_near = make_bracket(
            tc + RIGHT * r_in, tc + RIGHT * (r_in + near_len),
            DOWN * 0.72, near_lbl, color=TEXT, size=22
        )
        b_far = make_bracket(
            tc + LEFT * (r_in + far_len), tc + LEFT * r_in,
            DOWN * 0.72, far_lbl, color=TEXT, size=22
        )
        # Keep labels cleanly separated inside the lower half of the dish
        b_far[3].move_to([center[0] - 0.86, center[1] - 1.12, 0])
        b_near[3].move_to([center[0] + 0.82, center[1] - 1.12, 0])
        grp = VGroup(dish, mesh, axons, tissue, source, head, b_near, b_far)
        grp.dish, grp.axons, grp.tissue, grp.tc, grp.r_in = dish, axons, tissue, tc, r_in
        grp.angles, grp.lens, grp.b_near, grp.b_far, grp.head = angles, lens, b_near, b_far, head
        grp.center, grp.r_dish = center, r_dish
        return grp

    g_a = one_dish(c_a, t_off_a, unit_100 * 1.0, unit_100 * 4.0, "Dish A", 40,
                   "near\n100 µm", "far\n400 µm")
    g_b = one_dish(c_b, t_off_b, unit_100 * 1.0, unit_100 * 1.0, "Dish B", 50,
                   "near\n100 µm", "far\n100 µm")
    g_a.b_far[3].move_to([c_a[0] - 0.56, c_a[1] - 1.18, 0])
    g_a.b_near[3].move_to([c_a[0] + 0.72, c_a[1] - 1.18, 0])
    g_b.b_far[3].move_to([c_b[0] - 0.68, c_b[1] - 1.18, 0])
    g_b.b_near[3].move_to([c_b[0] + 0.68, c_b[1] - 1.18, 0])

    # Persistent schematic example tag centered above both dishes
    ex_tag = T("schematic example", size=24, color=SLATE).move_to([0.0, 2.95, 0])
    return g_a, g_b, ex_tag


# ------------------------------------------------------------------ repair helpers
_PLATE_CACHE = {}


def _load_circular_plate_rgba(rel_path="media/plate_explant_dish.png"):
    """Load and cache circularly cropped RGBA numpy array of the dish photo."""
    if rel_path in _PLATE_CACHE:
        return _PLATE_CACHE[rel_path]
    from pathlib import Path
    from PIL import Image
    p = Path(__file__).resolve().parent / rel_path
    im = Image.open(p).convert("RGBA")
    arr = np.array(im)
    # Dish bounds measured from plate_explant_dish.png: center (460, 457.5), outer rim r ~ 454 px
    cx, cy, r_out = 460, 458, 454
    x0, x1 = max(0, cx - r_out), min(arr.shape[1], cx + r_out)
    y0, y1 = max(0, cy - r_out), min(arr.shape[0], cy + r_out)
    crop = arr[y0:y1, x0:x1].copy()
    yy, xx = np.ogrid[:crop.shape[0], :crop.shape[1]]
    dist = np.sqrt((xx - (cx - x0)) ** 2 + (yy - (cy - y0)) ** 2)
    alpha = np.clip((r_out - dist) / 4.5, 0.0, 1.0)
    crop[..., 3] = (alpha * 255).astype(np.uint8)
    _PLATE_CACHE[rel_path] = crop
    return crop


def make_plate_dish(center, radius, rim_color=SLATE, rim_width=3.2, dashed=False):
    """Circular crop of plate_explant_dish.png with a thin neutral SLATE rim."""
    rgba = _load_circular_plate_rgba()
    img = ImageMobject(rgba)
    img.set_height(2.0 * radius)
    img.move_to(center)
    img.layout_ok = True
    rim = Circle(radius=radius, color=rim_color, stroke_width=rim_width).move_to(center)
    if dashed:
        rim = DashedVMobject(rim, num_dashes=48, dashed_ratio=0.55)
    rim.layout_ok = True
    grp = Group(img, rim)
    grp.img = img
    grp.rim = rim
    grp.center = np.array(center, dtype=float)
    grp.radius = float(radius)
    return grp


def pill_label(text, color=TEXT, stroke_color=SLATE, size=40, weight=BOLD,
               dashed=False, pad_x=0.20, pad_y=0.10, fill_color="#0D1219",
               fill_opacity=0.92, stroke_width=2.6, corner_radius=0.16):
    """High-contrast dark pill backing with crisp solid or dashed outline."""
    lab = T(text, size=size, color=color, weight=weight)
    w = lab.width + 2 * pad_x
    h = lab.height + 2 * pad_y
    box = RoundedRectangle(
        corner_radius=min(corner_radius, h * 0.45),
        width=w, height=h,
        stroke_color=stroke_color, stroke_width=stroke_width,
        fill_color=fill_color, fill_opacity=fill_opacity,
    )
    if dashed:
        fill_box = RoundedRectangle(
            corner_radius=min(corner_radius, h * 0.45),
            width=w, height=h, stroke_width=0,
            fill_color=fill_color, fill_opacity=fill_opacity,
        )
        edge = DashedVMobject(
            RoundedRectangle(
                corner_radius=min(corner_radius, h * 0.45),
                width=w, height=h, stroke_color=stroke_color,
                stroke_width=stroke_width, fill_opacity=0.0,
            ),
            num_dashes=max(16, int((w + h) * 8)), dashed_ratio=0.58,
        )
        fill_box.layout_ok = True
        edge.layout_ok = True
        g = VGroup(fill_box, edge, lab.move_to(fill_box))
        g.box = edge
        g.fill_box = fill_box
    else:
        box.layout_ok = True
        g = VGroup(box, lab.move_to(box))
        g.box = box
    g.label = lab
    g.layout_ok = True
    return g


def make_darkfield_explant(center, radius=0.22, seed=101):
    """Irregular softly glowing TEAL explant core matching dark-field microscopy."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    g = VGroup()
    # Soft outer glow layers
    for rf, op in [(1.85, 0.06), (1.42, 0.12), (1.12, 0.22)]:
        g.add(Circle(radius=radius * rf, stroke_width=0,
                     fill_color=NERVE, fill_opacity=op).move_to(c))
    # Irregular organic body from overlapping lobes
    for i in range(16):
        ang = rng.uniform(0, TAU)
        rr = rng.uniform(0.0, radius * 0.56)
        lr = rng.uniform(radius * 0.30, radius * 0.52)
        lobe = Circle(radius=lr, stroke_width=0,
                      fill_color="#2B9DA6" if i % 2 == 0 else NERVE,
                      fill_opacity=rng.uniform(0.42, 0.78)).move_to(
            c + np.array([rr * np.cos(ang), rr * np.sin(ang), 0.0])
        )
        g.add(lobe)
    # Bright inner cellular texture specks
    for _ in range(22):
        ang = rng.uniform(0, TAU)
        rr = rng.uniform(0.0, radius * 0.72)
        g.add(Dot(c + np.array([rr * np.cos(ang), rr * np.sin(ang), 0.0]),
                  radius=rng.uniform(0.015, 0.032), color="#C9F2F4").set_opacity(rng.uniform(0.35, 0.85)))
    g.layout_ok = True
    return g


def make_darkfield_source(center, radius=0.22, seed=202, empty=False):
    """Soft translucent AMBER source cluster diffusing subtle haze, or blank SLATE control."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    g = VGroup()
    if empty:
        for rf, op in [(1.18, 0.12), (0.95, 0.22)]:
            g.add(Circle(radius=radius * rf, stroke_color=SLATE, stroke_width=1.8 if rf < 1.0 else 0,
                         fill_color=SLATE, fill_opacity=op).move_to(c))
        for _ in range(8):
            ang = rng.uniform(0, TAU)
            rr = rng.uniform(0.0, radius * 0.62)
            g.add(Circle(radius=rng.uniform(radius * 0.26, radius * 0.42),
                         stroke_width=0, fill_color=SLATE,
                         fill_opacity=rng.uniform(0.20, 0.36)).move_to(
                c + np.array([rr * np.cos(ang), rr * np.sin(ang), 0.0])
            ))
    else:
        # Subtle diffusing AMBER haze
        for rf, op in [(2.65, 0.035), (1.95, 0.065), (1.42, 0.12), (1.05, 0.22)]:
            g.add(Circle(radius=radius * rf, stroke_width=0,
                         fill_color=SIGNAL, fill_opacity=op).move_to(c))
        # Irregular translucent source cluster
        for _ in range(12):
            ang = rng.uniform(0, TAU)
            rr = rng.uniform(0.0, radius * 0.54)
            g.add(Circle(radius=rng.uniform(radius * 0.28, radius * 0.46),
                         stroke_width=0, fill_color=SIGNAL,
                         fill_opacity=rng.uniform(0.32, 0.58)).move_to(
                c + np.array([rr * np.cos(ang), rr * np.sin(ang), 0.0])
            ))
        for _ in range(14):
            ang = rng.uniform(0, TAU)
            rr = rng.uniform(0.0, radius * 0.85)
            g.add(Dot(c + np.array([rr * np.cos(ang), rr * np.sin(ang), 0.0]),
                      radius=rng.uniform(0.018, 0.034), color="#F9CE7E").set_opacity(rng.uniform(0.45, 0.82)))
    g.layout_ok = True
    return g


def make_darkfield_axon_specs(n_axons=128, seed=303, noise=0.14):
    """Deterministic organic axon descriptors for smooth morphing and exact scaling."""
    rng = np.random.default_rng(seed)
    angles = np.linspace(0, TAU, n_axons, endpoint=False) + rng.uniform(-0.025, 0.025, n_axons)
    curv = rng.uniform(-0.26, 0.26, n_axons)
    wiggle_phase = rng.uniform(0, TAU, n_axons)
    len_fac = 1.0 + rng.uniform(-noise, noise, n_axons)
    bright = rng.uniform(0.38, 0.90, n_axons)
    widths = rng.uniform(0.95, 1.85, n_axons)
    # 0 = pure TEAL, 1 = bright TEAL-white phase-contrast
    tint = rng.uniform(0.15, 0.85, n_axons)
    return {
        "angles": angles,
        "curv": curv,
        "phase": wiggle_phase,
        "len_fac": len_fac,
        "bright": bright,
        "widths": widths,
        "tint": tint,
    }


def _mix_hex(c1, c2, t):
    """Blend two hex colors by t in [0, 1]."""
    def h2r(h):
        h = h.lstrip("#")
        return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=float)
    r = np.clip(h2r(c1) * (1.0 - t) + h2r(c2) * t, 0, 255).astype(int)
    return f"#{r[0]:02X}{r[1]:02X}{r[2]:02X}"


def build_darkfield_halo(center, r_inner, near_len, far_len, specs,
                         phase=0.0, grow=1.0, max_r=None,
                         highlight_mode=None, hi_pulse=0.0,
                         exact_scale=False):
    """Render dozens to hundreds of organic curved tapering TEAL-white axons."""
    c = np.array(center, dtype=float)
    angles = specs["angles"]
    curv = specs["curv"]
    wph = specs["phase"]
    len_fac = specs["len_fac"]
    bright = specs["bright"]
    widths = specs["widths"]
    tint = specs["tint"]

    # Smooth cosine interpolation between far (left, pi) and near (right, 0)
    w = 0.5 * (1.0 + np.cos(angles))
    if exact_scale:
        # Sharper transition near left/right axes so measured sectors read strictly 1:4
        w = np.clip(0.5 + 0.65 * np.cos(angles), 0.0, 1.0)
    raw = (far_len + (near_len - far_len) * w) * len_fac

    # Exact sector mean calibration for near (|ang| < 42 deg) and far (|ang - pi| < 42 deg)
    ang_mod = (angles + np.pi) % TAU - np.pi
    near_mask = np.abs(ang_mod) < np.deg2rad(42)
    far_mask = np.abs(ang_mod) > np.deg2rad(138)
    if np.any(near_mask) and np.mean(raw[near_mask]) > 1e-6:
        raw[near_mask] *= near_len / np.mean(raw[near_mask])
    if np.any(far_mask) and np.mean(raw[far_mask]) > 1e-6:
        raw[far_mask] *= far_len / np.mean(raw[far_mask])

    g = VGroup()
    for i in range(len(angles)):
        a = angles[i]
        L = max(0.03, raw[i] * grow)
        if max_r is not None:
            L = min(L, max(0.04, max_r - r_inner))
        start = c + (r_inner * 0.88) * np.array([np.cos(a), np.sin(a), 0.0])
        sway = 0.055 * np.sin(phase * 1.4 + wph[i])
        bend = curv[i] + sway
        pts, end_ang = axon_points(start, L, a + 0.03 * sway, bend=bend, n_pts=7)

        is_hi = False
        if highlight_mode == "near" and near_mask[i] and (i % 4 == 0):
            is_hi = True
        elif highlight_mode == "far" and far_mask[i] and (i % 4 == 0):
            is_hi = True

        col = _mix_hex(NERVE, "#D8F6F8", tint[i])
        op = bright[i]
        sw = widths[i]
        if is_hi:
            col = SIGNAL if highlight_mode == "near" else "#FFFFFF"
            op = min(1.0, 0.72 + 0.28 * hi_pulse)
            sw = widths[i] * (1.45 + 0.35 * hi_pulse)

        path = VMobject(color=col, stroke_width=sw, stroke_opacity=op, fill_opacity=0.0)
        path.set_points_as_corners(pts)
        path.make_smooth()
        path.set_cap_style(CapStyleType.ROUND)
        g.add(path)
        # Faint bright probing growth cone tip dot (tiny, organic)
        if i % 2 == 0 or is_hi:
            tip_r = 0.017 if not is_hi else 0.028
            g.add(Dot(pts[-1], radius=tip_r,
                      color="#EAFBFF" if not is_hi else col).set_opacity(min(1.0, op * 0.95)))
    g.layout_ok = True
    return g


def build_stunted_halo(center, r_inner, n_stubs=34, seed=404, phase=0.0):
    """Tiny sparse stunted ring of very short TEAL-white stubs barely leaving explant."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    g = VGroup()
    angles = np.linspace(0, TAU, n_stubs, endpoint=False) + rng.uniform(-0.08, 0.08, n_stubs)
    for i, a in enumerate(angles):
        if rng.uniform(0, 1) < 0.22:
            continue
        L = rng.uniform(0.06, 0.17)
        start = c + (r_inner * 0.90) * np.array([np.cos(a), np.sin(a), 0.0])
        end = start + L * np.array([np.cos(a), np.sin(a), 0.0])
        col = _mix_hex(NERVE, "#C6EEF0", rng.uniform(0.1, 0.6))
        ln = Line(start, end, color=col, stroke_width=rng.uniform(1.0, 1.8)).set_opacity(rng.uniform(0.45, 0.80))
        ln.set_cap_style(CapStyleType.ROUND)
        g.add(ln)
    g.layout_ok = True
    return g


def make_arc_bracket(center, radius, ang_start, ang_end, color=SLATE, stroke_width=3.0):
    """Clean stroke-only curved arc bracket with radial end ticks outside a circular halo."""
    c = np.array(center, dtype=float)
    arc = Arc(radius=radius, start_angle=ang_start, angle=ang_end - ang_start,
              arc_center=c, color=color, stroke_width=stroke_width, fill_opacity=0.0)
    t_len = 0.12
    ticks = VGroup()
    for a in (ang_start, ang_end):
        d = np.array([np.cos(a), np.sin(a), 0.0])
        ticks.add(Line(c + (radius - t_len) * d, c + (radius + t_len) * d,
                       color=color, stroke_width=stroke_width))
    g = VGroup(arc, ticks)
    g.layout_ok = True
    return g


def set_stroke_group_opacity(group, opacity):
    """Set stroke opacity on all members without filling open arcs."""
    for m in group.family_members_with_points():
        m.set_stroke(opacity=opacity)
    return group


def make_ex_tag(level_idx=2):
    """Quiet top-left 'schematic example' pill tucked cleanly above the level name, right of ladder rail."""
    ex = pill_label("schematic example", color=SLATE, stroke_color=SLATE,
                    size=20, weight=NORMAL, pad_x=0.10, pad_y=0.04, stroke_width=1.4)
    # Ladder right rail is at x=-5.66; level name sits at y~2.58 (height ~0.35 -> top ~2.80)
    ex.move_to([-5.38, 3.28, 0.0], aligned_edge=LEFT)
    return ex


def build_plate_split_dishes(center_y=-0.18, r_dish=1.74, include_labels=True, include_question=False):
    """Shared exact 1:4 scale Dish A & Dish B builder for S07, S08, and S09."""
    c_a = np.array([-3.50, center_y, 0.0])
    c_b = np.array([3.50, center_y, 0.0])
    r_inner = 0.20
    unit_100 = 0.280  # exact 1:4 scale -> 100 um = 0.280, 400 um = 1.120 (< well inner r 1.42)
    src_off = RIGHT * 1.16

    def one(center, near_u, far_u, heading, seed):
        dish = make_plate_dish(center, r_dish, rim_color=SLATE, rim_width=3.2)
        explant = make_darkfield_explant(center, radius=r_inner, seed=seed)
        source = make_darkfield_source(center + src_off, radius=0.20, seed=seed + 10)
        specs = make_darkfield_axon_specs(n_axons=112, seed=seed + 20, noise=0.10)
        axons = build_darkfield_halo(center, r_inner, near_u * unit_100, far_u * unit_100,
                                     specs, phase=0.0, grow=1.0,
                                     max_r=r_dish * 0.81, exact_scale=True)
        head = pill_label(heading, color=TEXT, stroke_color=SLATE, size=38,
                          pad_x=0.16, pad_y=0.06, fill_opacity=0.0, stroke_width=0.0)
        head.move_to(center + UP * (r_dish + 0.30))

        # Vertical bracket ticks dropping from measured halo edges down to measurement pills below rim
        x_far = center[0] - (r_inner + far_u * unit_100)
        x_near = center[0] + (r_inner + near_u * unit_100)
        y_edge = center[1] - 0.14
        y_pill_top = center[1] - r_dish - 0.14
        tick_far = DashedLine([x_far, y_edge, 0], [x_far, y_pill_top, 0],
                              color=SLATE, stroke_width=2.0, dash_length=0.08)
        tick_near = DashedLine([x_near, y_edge, 0], [x_near, y_pill_top, 0],
                               color=SLATE, stroke_width=2.0, dash_length=0.08)
        tick_far.set_opacity(0.75)
        tick_near.set_opacity(0.75)
        tick_far.layout_ok = True
        tick_near.layout_ok = True

        pill_y = center[1] - r_dish - 0.38
        far_txt = f"far {int(far_u * 100)} µm"
        near_txt = f"near {int(near_u * 100)} µm"
        p_far = pill_label(far_txt, color=TEXT, stroke_color=SLATE, size=28,
                           pad_x=0.12, pad_y=0.06)
        p_near = pill_label(near_txt, color=TEXT, stroke_color=SLATE, size=28,
                            pad_x=0.12, pad_y=0.06)
        # Keep the pair cleanly separated beneath the dish with zero overlap
        p_far.move_to([center[0] - 1.38, pill_y, 0])
        p_near.move_to([center[0] + 1.40, pill_y, 0])

        grp = Group(dish, source, axons, explant, head)
        if include_labels:
            grp.add(tick_far, tick_near, p_far, p_near)
        grp.dish = dish
        grp.axons = axons
        grp.explant = explant
        grp.source = source
        grp.head = head
        grp.specs = specs
        grp.center = center
        grp.r_dish = r_dish
        grp.r_inner = r_inner
        grp.near_len = near_u * unit_100
        grp.far_len = far_u * unit_100
        grp.x_far = x_far
        grp.x_near = x_near
        grp.p_far = p_far
        grp.p_near = p_near
        grp.tick_far = tick_far
        grp.tick_near = tick_near
        grp.pill_y = pill_y
        return grp

    g_a = one(c_a, 1.0, 4.0, "Dish A", 500)
    g_b = one(c_b, 1.0, 1.0, "Dish B", 600)
    ex_tag = make_ex_tag(2)
    q_card = None
    if include_question:
        q_card = pill_label("Which dish points to repulsion?", color=GOLD,
                            stroke_color=GOLD, size=34, weight=BOLD,
                            pad_x=0.22, pad_y=0.09, fill_color="#12161E")
        q_card.move_to([1.95, 3.16, 0])
    return g_a, g_b, ex_tag, q_card


# ==============================================================================
# SCENES
# ==============================================================================
class S00G7Hook(SpokenScene):
    """Hook: no level badge (per ladder override rule). Dish fills ~70% of height."""

    def construct(self):
        c = np.array([0.0, -0.05, 0.0])
        dish = make_dish(c, radius=2.70, stroke_color=SLATE)
        tc = c + TISSUE_OFFSET
        sc = c + SOURCE_OFFSET
        tissue = make_tissue(tc, radius=0.48, seed=1)
        cloud = make_source_cloud(sc, radius=0.78, seed=2)

        tag_nerve = T("nerve cells", size=26, color=NERVE).next_to(tissue, DOWN, buff=0.38)
        tag_mol = T("mystery\nmolecule", size=26, color=SIGNAL, line_spacing=0.9).next_to(cloud, DOWN, buff=0.26).shift(LEFT * 0.36)
        sc_tag = scope_tag("schematic", size=24, color=SLATE)

        t_phase = ValueTracker(0.0)
        grow = ValueTracker(0.28)
        base_angles = [-0.55, -0.25, 0.0, 0.25, 0.55]
        base_lens = [0.85, 1.05, 1.15, 1.02, 0.88]

        def draw_sprouts():
            ph = t_phase.get_value()
            g_val = grow.get_value()
            grp = VGroup()
            for i, (a, L) in enumerate(zip(base_angles, base_lens)):
                start = tc + 0.36 * np.array([np.cos(a), np.sin(a), 0])
                sway = 0.09 * np.sin(ph * 1.9 + i * 1.2)
                grp.add(build_axon(start, L * g_val, a + sway * 0.5, bend=sway,
                                   spread=1.0, phase=ph + i * 0.8,
                                   color=NERVE, width=3.2, cone_scale=0.78))
            grp.layout_ok = True
            return grp

        sprouts = always_redraw(draw_sprouts)

        # Start with the full dish already visible so frame 1 is rich
        self.add(dish, sc_tag, sprouts, tissue, cloud)
        self.play(
            FadeIn(tag_nerve, shift=UP * 0.12),
            FadeIn(tag_mol, shift=UP * 0.12),
            grow.animate.set_value(1.0),
            t_phase.animate.set_value(2.6),
            run_time=2.8,
            rate_func=linear,
        )

        self.at("toward it or away")
        q_chip = chip("?", SLATE, size=34, pad=0.20, fill_opacity=0.20)
        q_chip.move_to(c + np.array([0.12, 0.05, 0]))
        self.play(
            FadeIn(q_chip, scale=0.8),
            t_phase.animate.set_value(5.6),
            run_time=2.0,
            rate_func=linear,
        )
        # Keep tips probing until narration ends
        rem = max(0.2, self.t_of("away") - self.elapsed() + 0.9)
        self.play(t_phase.animate.set_value(5.6 + rem * 1.4), run_time=rem, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Axon Guidance Assays"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        sc_tag = scope_tag("schematic", size=24, color=SLATE)
        c = np.array([0.0, -0.05, 0.0])
        r_dish = 2.70
        dish = make_dish(c, r_dish, stroke_color=SLATE)
        tc = c + TISSUE_OFFSET
        sc = c + SOURCE_OFFSET
        tissue = make_tissue(tc, radius=0.48, seed=1)
        cloud = make_source_cloud(sc, radius=0.78, seed=2)

        # Top-center title and fixed 'mystery molecule' above AMBER cloud in far right third
        title_pill = pill_label("axon guidance assays", color=TEXT, stroke_color=SLATE,
                                size=38, weight=BOLD, pad_x=0.26, pad_y=0.10)
        title_pill.move_to([0.55, 3.12, 0])
        mol_pill = pill_label("mystery molecule", color=SIGNAL, stroke_color=SIGNAL,
                              size=32, weight=BOLD, pad_x=0.18, pad_y=0.08)
        mol_pill.move_to([3.75, 1.38, 0])

        self.add(dish, sc_tag, badge, tissue, cloud, mol_pill)
        self.play(FadeIn(title_pill, shift=DOWN * 0.10), run_time=0.7)

        # Keep gentle probing on short stub fibers while sentence 1 finishes
        ph_t = ValueTracker(0.0)
        ax_len = ValueTracker(1.25)
        ax_bend = ValueTracker(0.0)
        ax_ang = ValueTracker(0.0)
        cone_sc = ValueTracker(0.95)
        ax_w = ValueTracker(4.0)

        def draw_hero_axon():
            start = tc + RIGHT * 0.36
            return build_axon(start, ax_len.get_value(), ax_ang.get_value(), bend=ax_bend.get_value(),
                              spread=1.08, phase=ph_t.get_value(),
                              color=NERVE, width=ax_w.get_value(), cone_scale=cone_sc.get_value())

        hero_axon = always_redraw(draw_hero_axon)
        self.add(hero_axon)

        dt0 = max(0.2, self.t_of("each nerve fiber") - self.elapsed() - 0.15)
        self.play(ph_t.animate.set_value(2.6), run_time=dt0, rate_func=linear)

        # Beat 2: gently emphasize single continuous TEAL fiber + 'axon' + 'growth cone'
        self.at("each nerve fiber")
        axon_pill = pill_label("axon", color=NERVE, stroke_color=NERVE,
                               size=34, weight=BOLD, pad_x=0.18, pad_y=0.07)
        axon_pill.move_to([tc[0] + 0.72, tc[1] + 0.85, 0])
        cone_pill = pill_label("growth cone", color=NERVE, stroke_color=NERVE,
                               size=34, weight=BOLD, pad_x=0.18, pad_y=0.07)
        cone_pill.move_to([c[0] + 0.10, c[1] - 0.92, 0])
        self.play(
            ax_len.animate.set_value(1.52),
            cone_sc.animate.set_value(1.38),
            ax_w.animate.set_value(5.4),
            FadeIn(axon_pill, shift=UP * 0.08),
            ph_t.animate.set_value(5.2),
            run_time=1.8,
        )

        self.at("growth cone")
        self.play(
            FadeIn(cone_pill, shift=UP * 0.08),
            ph_t.animate.set_value(8.0),
            run_time=1.8,
            rate_func=linear,
        )

        dt1 = max(0.2, self.t_of("watching which way") - self.elapsed() - 0.10)
        self.play(ph_t.animate.set_value(8.0 + dt1 * 1.5), run_time=dt1, rate_func=linear)

        # Trial 1: clear axon/growth-cone pills first, then bend upward-right toward AMBER cloud;
        # place GREEN 'toward' directly above the bending tip, clear of 'mystery molecule'
        self.at("watching which way")
        lbl_toward = pill_label("toward", color=ATTRACT, stroke_color=ATTRACT,
                                size=34, weight=BOLD, pad_x=0.18, pad_y=0.07)
        lbl_toward.move_to([c[0] + 0.25, c[1] + 1.50, 0])
        # Both trials start with the fiber heading 45 degrees below the line to the cloud centre
        self.play(
            FadeOut(axon_pill),
            FadeOut(cone_pill),
            ax_ang.animate.set_value(-np.pi / 4),
            ax_len.animate.set_value(1.30),
            cone_sc.animate.set_value(1.10),
            FadeIn(lbl_toward, shift=UP * 0.08),
            ph_t.animate.set_value(9.5),
            run_time=0.45,
        )
        # tip curves up until it points at the cloud centre, stopping short of the cloud
        self.play(
            ax_bend.animate.set_value(1.13),
            ph_t.animate.set_value(10.5),
            run_time=0.80,
        )

        # Hold Trial 1 clearly through 'reveals whether the molecule attracts'
        dt2 = max(0.2, self.t_of("repels") - self.elapsed() - 0.45)
        self.play(ph_t.animate.set_value(10.5 + dt2 * 1.5), run_time=dt2, rate_func=linear)

        # Clean reset just before 'repels'
        self.play(
            FadeOut(lbl_toward),
            ax_bend.animate.set_value(0.0),
            ax_len.animate.set_value(1.22),
            run_time=0.30,
        )

        # Trial 2: from the same down-right start, tip curves further down, away from cloud; CORAL 'away' far left of 'mystery molecule'
        self.at("repels")
        lbl_away = pill_label("away", color=REPEL, stroke_color=REPEL,
                              size=34, weight=BOLD, pad_x=0.18, pad_y=0.07)
        lbl_away.move_to([c[0] - 1.55, c[1] - 1.58, 0])
        self.play(
            ax_bend.animate.set_value(-1.0),
            ax_len.animate.set_value(1.50),
            FadeIn(lbl_away, shift=DOWN * 0.08),
            ph_t.animate.set_value(14.5),
            run_time=0.80,
        )
        rem_t = max(0.2, self.t_of("these axons") - self.elapsed() + 0.65)
        self.play(ph_t.animate.set_value(14.5 + rem_t * 1.5), run_time=rem_t, rate_func=linear)
        self.finish()


class S03HsGel(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        sc_tag = scope_tag("schematic", size=24, color=SLATE)
        self.add(badge, sc_tag)

        # Part 1: zoomed growth cone sensing denser AMBER dots on upper rim
        zc = np.array([0.35, -0.25, 0.0])
        zoom_dish = make_dish(zc, radius=2.65, stroke_color=SLATE)
        self.add(zoom_dish)

        rng = np.random.default_rng(7)
        upper_dots = VGroup()
        lower_dots = VGroup()
        for _ in range(26):
            x = rng.uniform(-1.1, 1.9)
            y = rng.uniform(0.35, 1.85)
            upper_dots.add(Dot(zc + np.array([x, y, 0]), radius=0.055, color=SIGNAL).set_opacity(0.88))
        for _ in range(5):
            x = rng.uniform(-1.1, 1.9)
            y = rng.uniform(-1.85, -0.45)
            lower_dots.add(Dot(zc + np.array([x, y, 0]), radius=0.055, color=SIGNAL).set_opacity(0.55))
        upper_dots.layout_ok = True
        lower_dots.layout_ok = True

        z_bend = ValueTracker(0.0)
        z_len = ValueTracker(1.85)
        ph_t = ValueTracker(0.0)

        def draw_zoom_cone():
            start = zc + LEFT * 2.15
            return build_axon(start, z_len.get_value(), 0.0, bend=z_bend.get_value(),
                              spread=1.1, phase=ph_t.get_value(),
                              color=NERVE, width=6.5, cone_scale=1.95)

        zoom_axon = always_redraw(draw_zoom_cone)
        self.add(upper_dots, lower_dots, zoom_axon)

        # Cue from TASK.md: Hex hops Grade 7 -> High school on "a growth cone"
        self.at("a growth cone")
        badge_hop(self, badge, 1, run_time=0.6)

        lbl_attr = T("possible attraction", size=28, color=ATTRACT, weight=BOLD).move_to(zc + np.array([0.0, 2.98, 0]))
        self.play(
            z_bend.animate.set_value(0.65),
            z_len.animate.set_value(2.45),
            ph_t.animate.set_value(2.8),
            FadeIn(lbl_attr),
            run_time=2.6,
        )
        # Keep the growth cone actively probing while 'possible attraction' holds
        dt_z = max(0.2, self.t_of("released signal") - self.elapsed() - 0.15)
        self.play(
            z_bend.animate.set_value(0.74),
            z_len.animate.set_value(2.58),
            ph_t.animate.set_value(2.8 + dt_z * 2.1),
            run_time=dt_z,
            rate_func=linear,
        )

        # Part 2: reset & pull back to collagen gel dish with two non-touching tissue pieces
        self.at("released signal")
        dish = make_dish(DISH_C, DISH_R, stroke_color=SLATE)
        mesh = make_gel_mesh(DISH_C, DISH_R * 0.96, seed=3)
        tc = DISH_C + TISSUE_OFFSET
        sc = DISH_C + SOURCE_OFFSET
        tissue = make_tissue(tc, radius=0.44, seed=1)
        source = make_source_piece(sc, radius=0.38, color=SIGNAL)

        lbl_tissue = T("tissue", size=26, color=NERVE).next_to(tissue, DOWN, buff=0.38)
        lbl_gel = T("collagen gel", size=26, color=SLATE).move_to(DISH_C + UP * (DISH_R + 0.30))
        lbl_rel = T("released\nsignal", size=26, color=SIGNAL, line_spacing=0.9).move_to([DISH_C[0] + DISH_R + 1.15, DISH_C[1], 0])

        diff_r = ValueTracker(0.10)
        rng_d = np.random.default_rng(21)
        diff_specs = [
            (rng_d.uniform(0, TAU), rng_d.uniform(0.25, 1.0)) for _ in range(44)
        ]

        def draw_diffusing():
            rr = diff_r.get_value()
            g = VGroup()
            for ang, frac in diff_specs:
                d = rr * frac
                p = sc + np.array([d * np.cos(ang), d * np.sin(ang), 0])
                if np.linalg.norm(p - DISH_C) < DISH_R - 0.14:
                    op = float(np.clip(0.95 - 0.30 * frac, 0.35, 0.95))
                    g.add(Dot(p, radius=0.044, color=SIGNAL).set_opacity(op))
            g.layout_ok = True
            return g

        ax_bend = ValueTracker(0.0)   # +1 = every tip turns toward the source, -1 = away
        ax_len = ValueTracker(0.75)

        # Per-tip turn, relative to that tip's own position: B_i is the bend that points the
        # tip more directly at the source centre (upper tips bend down, lower tips bend up).
        gel_angles = [-0.38, -0.14, 0.14, 0.38]
        gel_bends = []
        for a in gel_angles:
            st0 = tc + 0.34 * np.array([np.cos(a), np.sin(a), 0])
            tip0, _ = axon_points(st0, 1.28, a, 0.0)
            phi = np.arctan2(sc[1] - tip0[-1][1], sc[0] - tip0[-1][0])
            d = phi - a
            gel_bends.append(float(np.sign(d) * np.clip(abs(d) * 0.9, 0.30, 0.70)))

        def draw_gel_axons():
            b = ax_bend.get_value()
            L = ax_len.get_value()
            ph = ph_t.get_value()
            grp = VGroup()
            for i, a in enumerate(gel_angles):
                start = tc + 0.34 * np.array([np.cos(a), np.sin(a), 0])
                grp.add(build_axon(start, L, a, bend=b * gel_bends[i], spread=0.95, phase=ph + i * 0.7,
                                   color=NERVE, width=3.2, cone_scale=0.68))
            grp.layout_ok = True
            return grp

        diff_dots = always_redraw(draw_diffusing)
        gel_axons = always_redraw(draw_gel_axons)

        self.play(
            FadeOut(zoom_dish), FadeOut(upper_dots), FadeOut(lower_dots),
            FadeOut(zoom_axon), FadeOut(lbl_attr),
            FadeIn(dish), FadeIn(mesh), FadeIn(tissue), FadeIn(source),
            FadeIn(lbl_tissue), FadeIn(lbl_rel),
            run_time=0.8,
        )
        self.add(diff_dots, gel_axons)

        self.at("collagen gel")
        self.play(FadeIn(lbl_gel), diff_r.animate.set_value(2.2), ph_t.animate.set_value(5.0), run_time=2.2, rate_func=linear)

        # Signal reaches axons -> trial 1 bends toward (GREEN), then reset, trial 2 away (CORAL)
        self.at("steering")
        lbl_tw = T("toward", size=28, color=ATTRACT, weight=BOLD).move_to(DISH_C + np.array([0.05, 1.38, 0]))
        self.play(
            diff_r.animate.set_value(3.0),
            ax_len.animate.set_value(1.28),
            ax_bend.animate.set_value(1.0),
            FadeIn(lbl_tw),
            ph_t.animate.set_value(6.5),
            run_time=1.2,
        )
        lbl_aw = T("away", size=28, color=REPEL, weight=BOLD).move_to(DISH_C + np.array([0.05, -1.38, 0]))
        self.play(
            FadeOut(lbl_tw),
            ax_bend.animate.set_value(-1.0),
            ax_len.animate.set_value(1.18),
            FadeIn(lbl_aw),
            ph_t.animate.set_value(8.0),
            run_time=1.1,
        )
        self.finish()


class S04HsSurface(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc_tag = scope_tag("schematic", size=24, color=SLATE)
        self.add(badge, sc_tag)

        # Dominant collagen-gel explant dish in upper two-thirds center (~55% frame height = 4.4 units)
        gc = np.array([0.30, 1.15, 0.0])
        gr = 2.15
        gel_dish = make_dish(gc, gr, stroke_color=SLATE, stroke_width=3.6)
        mesh = make_gel_mesh(gc, gr * 0.96, seed=3)
        tc = gc + np.array([-1.02, 0.0, 0.0])
        sc = gc + np.array([1.08, 0.0, 0.0])
        tissue = make_tissue(tc, radius=0.36, seed=1)
        source = make_source_piece(sc, radius=0.32, color=SIGNAL)

        # Diffusing AMBER dots crossing the gap
        rng_d = np.random.default_rng(21)
        diff_specs = [(rng_d.uniform(0, TAU), rng_d.uniform(0.22, 1.0)) for _ in range(38)]
        diff_r = ValueTracker(1.15)
        ph_t = ValueTracker(0.0)
        ring_p = ValueTracker(0.0)

        def draw_diff():
            rr = diff_r.get_value()
            g = VGroup()
            for ang, frac in diff_specs:
                d = rr * frac
                p = sc + np.array([d * np.cos(ang), d * np.sin(ang), 0.0])
                if np.linalg.norm(p - gc) < gr - 0.14:
                    g.add(Dot(p, radius=0.036, color=SIGNAL).set_opacity(float(np.clip(0.92 - 0.32 * frac, 0.32, 0.92))))
            g.layout_ok = True
            return g

        def draw_gel_axons():
            ph = ph_t.get_value()
            g = VGroup()
            for i, a in enumerate([-0.36, -0.12, 0.12, 0.36]):
                st = tc + 0.28 * np.array([np.cos(a), np.sin(a), 0.0])
                g.add(build_axon(st, 0.88, a, bend=0.14 * np.sin(ph * 0.9 + i * 0.6),
                                 spread=0.92, phase=ph + i * 0.7,
                                 color=NERVE, width=2.8, cone_scale=0.58))
            g.layout_ok = True
            return g

        def draw_hi_ring():
            u = 0.5 * (1.0 - np.cos(ring_p.get_value() * TAU))
            r_cur = gr + 0.08 + 0.10 * u
            op = 0.18 + 0.42 * u
            c_ring = Circle(radius=r_cur, color=SLATE, stroke_width=2.6).move_to(gc)
            c_ring.set_opacity(op)
            c_ring.layout_ok = True
            return c_ring

        hi_ring = always_redraw(draw_hi_ring)
        diff_dots = always_redraw(draw_diff)
        gel_axons = always_redraw(draw_gel_axons)
        lbl_gel = pill_label("gel dish", color=SLATE, stroke_color=SLATE,
                             size=30, weight=BOLD, pad_x=0.16, pad_y=0.06, stroke_width=1.8)
        lbl_gel.move_to([gc[0], gc[1] + gr + 0.34, 0.0])

        self.add(hi_ring, gel_dish, mesh, diff_dots, gel_axons, tissue, source, lbl_gel)

        # Gentle highlight pulse on the gel dish
        self.at("stay with")
        self.play(
            ring_p.animate.set_value(1.0),
            diff_r.animate.set_value(1.95),
            ph_t.animate.set_value(3.0),
            run_time=2.8,
            rate_func=linear,
        )

        # Compact secondary card: stripe assays (lower-left)
        card_w, card_h = 3.55, 1.52
        st_c = np.array([-2.38, -2.08, 0.0])
        st_box = RoundedRectangle(corner_radius=0.16, width=card_w, height=card_h,
                                  stroke_color=SLATE, stroke_width=2.6,
                                  fill_color="#121822", fill_opacity=0.92).move_to(st_c)
        st_box.layout_ok = True
        bars = VGroup()
        st_dots = VGroup()
        rng_s = np.random.default_rng(14)
        n_bars = 7
        bw = (card_w - 0.34) / n_bars
        for k in range(n_bars):
            bx = st_c[0] - (card_w - 0.34) / 2 + (k + 0.5) * bw
            is_amb = (k % 2 == 1)
            rect = Rectangle(width=bw - 0.03, height=card_h - 0.28,
                             stroke_color=SLATE, stroke_width=1.1,
                             fill_color=SIGNAL if is_amb else SLATE,
                             fill_opacity=0.22 if is_amb else 0.12).move_to([bx, st_c[1], 0.0])
            bars.add(rect)
            if is_amb:
                for _ in range(11):
                    px = bx + rng_s.uniform(-bw * 0.30, bw * 0.30)
                    py = st_c[1] + rng_s.uniform(-(card_h - 0.45) * 0.45, (card_h - 0.45) * 0.45)
                    st_dots.add(Dot([px, py, 0.0], radius=0.032, color=SIGNAL).set_opacity(0.85))
        bars.layout_ok = True
        st_dots.layout_ok = True
        lbl_stripe = pill_label("stripe: surface", color=TEXT, stroke_color=SLATE,
                                size=32, weight=BOLD, pad_x=0.18, pad_y=0.07)
        lbl_stripe.move_to([st_c[0], st_c[1] - card_h / 2 - 0.36, 0.0])
        card_stripe = VGroup(st_box, bars, st_dots, lbl_stripe)

        self.at("stripe assays")
        self.play(
            FadeIn(card_stripe, shift=UP * 0.12),
            ring_p.animate.set_value(2.0),
            ph_t.animate.set_value(5.6),
            run_time=1.8,
        )

        # Compact secondary card: collapse assays (lower-right) — one spread fan beside one folded tip
        co_c = np.array([2.38, -2.08, 0.0])
        co_box = RoundedRectangle(corner_radius=0.16, width=card_w, height=card_h,
                                  stroke_color=SLATE, stroke_width=2.6,
                                  fill_color="#121822", fill_opacity=0.92).move_to(co_c)
        co_box.layout_ok = True
        co_dots = VGroup()
        rng_c = np.random.default_rng(33)
        for _ in range(28):
            px = co_c[0] + rng_c.uniform(-card_w * 0.44, card_w * 0.44)
            py = co_c[1] + rng_c.uniform(-card_h * 0.40, card_h * 0.40)
            co_dots.add(Dot([px, py, 0.0], radius=0.030, color=SIGNAL).set_opacity(0.42))
        co_dots.layout_ok = True

        fold_sp = ValueTracker(1.0)

        def draw_pair():
            left_tip = build_axon(co_c + np.array([-0.82, -0.58, 0.0]), 0.62, np.pi / 2,
                                  spread=1.02, phase=ph_t.get_value(), color=NERVE, width=3.4, cone_scale=0.95)
            right_tip = build_axon(co_c + np.array([0.82, -0.58, 0.0]), 0.62, np.pi / 2,
                                   spread=fold_sp.get_value(), phase=ph_t.get_value() + 1.0,
                                   color=NERVE, width=3.4, cone_scale=0.95)
            g = VGroup(left_tip, right_tip)
            g.layout_ok = True
            return g

        pair_cones = always_redraw(draw_pair)
        lbl_collapse = pill_label("collapse: cue all around", color=TEXT, stroke_color=SLATE,
                                  size=27, weight=BOLD, pad_x=0.14, pad_y=0.07)
        lbl_collapse.move_to([co_c[0], co_c[1] - card_h / 2 - 0.36, 0.0])

        self.at("collapse assays")
        self.play(
            FadeIn(co_box), FadeIn(co_dots), FadeIn(lbl_collapse),
            ph_t.animate.set_value(7.8),
            run_time=1.0,
        )
        self.add(pair_cones)
        self.at("watch them fold")
        self.play(
            fold_sp.animate.set_value(0.08),
            ring_p.animate.set_value(3.0),
            ph_t.animate.set_value(9.8),
            run_time=1.2,
        )
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc_tag = scope_tag("schematic", size=24, color=SLATE)
        self.add(badge, sc_tag)

        # Carried dish shrinks gently to the left with probing axons
        ph_t = ValueTracker(0.0)
        dish_c = np.array([-3.75, -0.45, 0.0])
        dish = make_dish(dish_c, radius=1.85, stroke_color=SLATE, stroke_width=3.2)
        tc = dish_c + np.array([-0.82, 0, 0])
        sc = dish_c + np.array([0.85, 0, 0])
        tissue = make_tissue(tc, radius=0.32, seed=1)
        cloud = make_source_cloud(sc, radius=0.46, seed=2)

        def draw_mini_axons():
            ph = ph_t.get_value()
            g = VGroup()
            for i, a in enumerate([-0.35, 0.0, 0.35]):
                start = tc + 0.24 * np.array([np.cos(a), np.sin(a), 0])
                g.add(build_axon(start, 0.85, a, bend=0.10 * np.sin(ph + i),
                                 spread=0.9, phase=ph + i, color=NERVE, width=2.8, cone_scale=0.55))
            g.layout_ok = True
            return g

        mini_axons = always_redraw(draw_mini_axons)
        self.add(dish, tissue, cloud, mini_axons)

        # Three small labeled schematic objects (NO people, NO big cards)
        # 1. Developmental biologist — branching wiring diagram with AMBER cue dot
        c1 = np.array([1.75, 1.80, 0])
        ic1 = VGroup(
            Line(c1 + LEFT * 0.9, c1 + LEFT * 0.2, color=NERVE, stroke_width=3.2),
            Line(c1 + LEFT * 0.2, c1 + RIGHT * 0.6 + UP * 0.35, color=NERVE, stroke_width=3.0),
            Line(c1 + LEFT * 0.2, c1 + RIGHT * 0.6 + DOWN * 0.32, color=NERVE, stroke_width=3.0),
            Dot(c1 + RIGHT * 0.68 + UP * 0.38, radius=0.10, color=SIGNAL),
        )
        ic1.layout_ok = True
        lb1 = T("developmental biologist", size=26, color=TEXT).next_to(ic1, RIGHT, buff=0.32)
        g1 = VGroup(ic1, lb1)

        # 2. Biochemist — chromatography column dripping amber into collection tubes
        c2 = np.array([1.75, 0.05, 0])
        col_body = Rectangle(width=0.36, height=0.88, stroke_color=SLATE, stroke_width=2.6,
                             fill_color=SIGNAL, fill_opacity=0.22).move_to(c2 + UP * 0.28)
        drop = Dot(c2 + DOWN * 0.28, radius=0.055, color=SIGNAL)
        tubes = VGroup(*[
            RoundedRectangle(corner_radius=0.06, width=0.20, height=0.36,
                             stroke_color=SLATE, stroke_width=2.0,
                             fill_color=SIGNAL, fill_opacity=0.30 if j == 1 else 0.05)
            .move_to(c2 + DOWN * 0.62 + RIGHT * (j - 1) * 0.30)
            for j in range(3)
        ])
        ic2 = VGroup(col_body, drop, tubes)
        ic2.layout_ok = True
        lb2 = T("biochemist", size=26, color=TEXT).move_to([lb1.get_left()[0], c2[1], 0], aligned_edge=LEFT)
        g2 = VGroup(ic2, lb2)

        # 3. Regeneration researcher — cut fiber probing near gap, no completed bridge
        c3 = np.array([1.75, -1.75, 0])
        cut_l = Line(c3 + LEFT * 0.95, c3 + LEFT * 0.22, color=NERVE, stroke_width=3.6)
        gap_dot = DashedLine(c3 + LEFT * 0.14, c3 + RIGHT * 0.14, color=SLATE, stroke_width=1.8)
        cut_r = Line(c3 + RIGHT * 0.22, c3 + RIGHT * 0.95, color=SLATE, stroke_width=3.2)
        tip = growth_cone_mob(c3 + LEFT * 0.22, 0.0, spread=0.95, phase=0.5, color=NERVE, scale=0.68)
        ic3 = VGroup(cut_l, gap_dot, cut_r, tip)
        ic3.layout_ok = True
        lb3 = T("regeneration researcher", size=26, color=TEXT).move_to([lb1.get_left()[0], c3[1], 0], aligned_edge=LEFT)
        g3 = VGroup(ic3, lb3)

        # Shift icons so labels stay well inside frame right edge
        for g in (g1, g2, g3):
            g.shift(LEFT * 0.55)
        lb2.align_to(lb1, LEFT)
        lb3.align_to(lb1, LEFT)

        self.at("developmental biologists")
        self.play(FadeIn(g1, shift=UP * 0.12), ph_t.animate.set_value(2.0), run_time=1.0)
        self.play(g1[0].animate.scale(1.12), rate_func=there_and_back, run_time=0.45)

        self.at("biochemists")
        self.play(FadeIn(g2, shift=UP * 0.12), ph_t.animate.set_value(4.5), run_time=1.0)
        self.play(g2[0].animate.scale(1.12), rate_func=there_and_back, run_time=0.45)

        self.at("regeneration researchers")
        self.play(FadeIn(g3, shift=UP * 0.12), ph_t.animate.set_value(7.2), run_time=1.0)
        self.play(g3[0].animate.scale(1.12), rate_func=there_and_back, run_time=0.45)
        self.play(ph_t.animate.set_value(9.5), run_time=1.4, rate_func=linear)
        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        ex_tag = make_ex_tag(2)

        c = np.array([-1.35, -0.05, 0.0])
        r_dish = 2.68
        dish = make_plate_dish(c, r_dish, rim_color=SLATE, rim_width=3.2)
        r_inner = 0.25
        src_c = c + RIGHT * 1.90
        explant = make_darkfield_explant(c, radius=r_inner, seed=101)
        source = make_darkfield_source(src_c, radius=0.22, seed=202)
        specs = make_darkfield_axon_specs(n_axons=136, seed=303, noise=0.14)

        self.add(dish, source, explant, badge, ex_tag)

        # Cue from TASK.md: Hex hops HS -> College on "how do you"
        self.at("how do you")
        badge_hop(self, badge, 2, run_time=0.6)

        near_tr = ValueTracker(0.78)
        far_tr = ValueTracker(0.78)
        grow_tr = ValueTracker(0.28)
        ph_t = ValueTracker(0.0)
        hi_pulse = ValueTracker(0.0)
        hi_mode = [None]

        def draw_halo():
            return build_darkfield_halo(
                c, r_inner, near_tr.get_value(), far_tr.get_value(),
                specs, phase=ph_t.get_value(), grow=grow_tr.get_value(),
                max_r=r_dish * 0.56, highlight_mode=hi_mode[0],
                hi_pulse=hi_pulse.get_value(),
            )

        halo = always_redraw(draw_halo)
        self.add(halo)

        self.at("axons grow outward")
        self.play(grow_tr.animate.set_value(1.0), ph_t.animate.set_value(2.6), run_time=2.5)

        # Facing arc brackets directly outside the halo: 'near' on right, 'far' on left
        self.at("divide average")
        br_near_op = ValueTracker(0.0)
        br_far_op = ValueTracker(0.0)

        def draw_near_arc():
            rr = r_inner + max(0.18, near_tr.get_value() * grow_tr.get_value()) + 0.12
            rr = min(rr, 1.48)
            arc = make_arc_bracket(c, rr, -0.58, 0.58, color=SIGNAL, stroke_width=3.2)
            return set_stroke_group_opacity(arc, br_near_op.get_value())

        def draw_far_arc():
            rr = r_inner + max(0.18, far_tr.get_value() * grow_tr.get_value()) + 0.12
            rr = min(rr, 1.72)
            arc = make_arc_bracket(c, rr, np.pi - 0.58, np.pi + 0.58, color=TEXT, stroke_width=3.2)
            return set_stroke_group_opacity(arc, br_far_op.get_value())

        near_arc = always_redraw(draw_near_arc)
        far_arc = always_redraw(draw_far_arc)
        lbl_near = pill_label("near", color=SIGNAL, stroke_color=SIGNAL,
                              size=36, weight=BOLD, pad_x=0.16, pad_y=0.07)
        lbl_near.move_to([c[0] + 1.40, c[1] + 1.46, 0])
        lbl_far = pill_label("far", color=TEXT, stroke_color=SLATE,
                             size=36, weight=BOLD, pad_x=0.16, pad_y=0.07)
        lbl_far.move_to([c[0] - 1.48, c[1] + 1.46, 0])

        formula = pill_label("ratio = near / far", color=TEXT, stroke_color=SLATE,
                             size=40, weight=BOLD, pad_x=0.22, pad_y=0.10,
                             fill_opacity=0.0, stroke_width=0.0)
        formula.move_to([4.05, 0.85, 0])

        self.add(near_arc, far_arc)
        hi_mode[0] = "near"
        self.play(
            br_near_op.animate.set_value(1.0),
            FadeIn(lbl_near),
            FadeIn(formula, shift=UP * 0.08),
            hi_pulse.animate.set_value(1.0),
            ph_t.animate.set_value(4.8),
            run_time=1.35,
        )
        hi_mode[0] = "far"
        hi_pulse.set_value(0.0)
        self.play(
            br_far_op.animate.set_value(1.0),
            FadeIn(lbl_far),
            hi_pulse.animate.set_value(1.0),
            ph_t.animate.set_value(7.0),
            run_time=1.35,
        )
        hi_mode[0] = None

        # Three morphing readout states with matching bold pills (no unvoiced numbers)
        pill_eq = pill_label("≈ 1  no preference", color=SLATE, stroke_color=SLATE,
                             size=34, weight=BOLD, pad_x=0.20, pad_y=0.10)
        pill_eq.move_to([4.05, -0.35, 0])
        pill_att = pill_label("> 1  attraction", color=ATTRACT, stroke_color=ATTRACT,
                              size=34, weight=BOLD, pad_x=0.20, pad_y=0.10)
        pill_att.move_to([4.05, -0.35, 0])
        pill_rep = pill_label("< 1  repulsion", color=REPEL, stroke_color=REPEL,
                              size=34, weight=BOLD, pad_x=0.20, pad_y=0.10)
        pill_rep.move_to([4.05, -0.35, 0])

        self.at("ratio near one")
        self.play(
            near_tr.animate.set_value(0.78),
            far_tr.animate.set_value(0.78),
            FadeIn(pill_eq, shift=UP * 0.08),
            ph_t.animate.set_value(8.5),
            run_time=1.0,
        )

        self.at("above one")
        self.play(
            near_tr.animate.set_value(1.04),
            far_tr.animate.set_value(0.48),
            swap(pill_eq, pill_att, run_time=0.6),
            ph_t.animate.set_value(10.5),
            run_time=1.2,
        )

        self.at("below one")
        self.play(
            near_tr.animate.set_value(0.36),
            far_tr.animate.set_value(1.18),
            swap(pill_att, pill_rep, run_time=0.6),
            ph_t.animate.set_value(12.8),
            run_time=1.2,
        )
        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        g_a, g_b, ex_tag, q_card = build_plate_split_dishes(include_labels=True, include_question=True)
        self.add(badge, ex_tag)

        self.play(FadeIn(g_a, shift=LEFT * 0.10), run_time=0.85)
        self.at("dish b")
        self.play(FadeIn(g_b, shift=RIGHT * 0.10), run_time=0.85)

        self.at("which dish")
        self.play(FadeIn(q_card, shift=DOWN * 0.10), run_time=0.65)
        self.play(
            g_a.axons.animate.rotate(0.012, about_point=g_a.center),
            g_b.axons.animate.rotate(-0.012, about_point=g_b.center),
            rate_func=there_and_back, run_time=1.5,
        )
        self.finish()


class S08Pause(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        g_a, g_b, ex_tag, q_card = build_plate_split_dishes(include_labels=True, include_question=True)
        self.add(badge, ex_tag, g_a, g_b, q_card)

        # Quiet SLATE progress bar filling smoothly along the bottom edge
        bar_w = 11.4
        bar_y = -3.66
        track = RoundedRectangle(corner_radius=0.05, width=bar_w, height=0.10,
                                 stroke_color=SLATE, stroke_width=1.4,
                                 fill_color="#121822", fill_opacity=0.85).move_to([0.0, bar_y, 0.0])
        track.layout_ok = True
        prog = ValueTracker(0.01)

        def draw_fill():
            w = max(0.05, bar_w * prog.get_value())
            r = RoundedRectangle(corner_radius=0.05, width=w, height=0.10,
                                 stroke_width=0, fill_color=SLATE, fill_opacity=0.92)
            r.move_to([track.get_left()[0] + w / 2.0, bar_y, 0.0])
            r.layout_ok = True
            return r

        fill = always_redraw(draw_fill)
        self.add(track, fill)
        dur = self.duration if getattr(self, "duration", 0) > 0 else 4.5
        self.play(prog.animate.set_value(1.0), run_time=max(0.5, dur - 0.05), rate_func=linear)
        self.finish()


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        g_a, g_b, ex_tag, q_card = build_plate_split_dishes(include_labels=True, include_question=True)
        self.add(badge, ex_tag, g_a, g_b, q_card)

        # Clear question card smoothly on Dish A
        self.at("dish a")
        a_eq = T("100 ÷ 400 = 0.25", size=40, color=TEXT, weight=BOLD).move_to([g_a.center[0], -2.92, 0.0])
        a_verdict = pill_label("< 1  possible repulsion", color=REPEL, stroke_color=REPEL,
                               size=31, weight=BOLD, pad_x=0.16, pad_y=0.06)
        a_verdict.move_to([g_a.center[0], -3.48, 0.0])

        self.play(
            FadeOut(q_card),
            FadeIn(a_eq, shift=UP * 0.08),
            g_a.axons.animate(rate_func=there_and_back).rotate(0.012, about_point=g_a.center),
            run_time=1.35,
        )
        self.play(
            g_a.axons.animate.rotate(-0.012, about_point=g_a.center),
            g_b.axons.animate.rotate(0.010, about_point=g_b.center),
            rate_func=there_and_back, run_time=1.8,
        )
        self.at("well below")
        self.play(
            FadeIn(a_verdict, shift=UP * 0.08),
            g_a.axons.animate(rate_func=there_and_back).rotate(0.010, about_point=g_a.center),
            run_time=1.1,
        )

        # Dish B arithmetic + clean SLATE '=' arc linking equal bracket ticks
        self.at("in dish b")
        b_eq = T("100 ÷ 100 = 1", size=40, color=TEXT, weight=BOLD).move_to([g_b.center[0], -2.92, 0.0])
        b_verdict = pill_label("no preference", color=SLATE, stroke_color=SLATE,
                               size=31, weight=BOLD, pad_x=0.16, pad_y=0.06)
        b_verdict.move_to([g_b.center[0], -3.48, 0.0])
        eq_arc = ArcBetweenPoints(
            np.array([g_b.x_far, g_b.center[1] - 0.16, 0.0]),
            np.array([g_b.x_near, g_b.center[1] - 0.16, 0.0]),
            angle=1.15, color=SLATE, stroke_width=2.6,
        )
        eq_arc.layout_ok = True
        eq_sym = pill_label("=", color=SLATE, stroke_color=SLATE, size=30,
                            weight=BOLD, pad_x=0.10, pad_y=0.03, stroke_width=1.8)
        eq_sym.move_to([g_b.center[0], g_b.center[1] - 0.62, 0.0])

        self.play(
            FadeIn(b_eq, shift=UP * 0.08),
            Create(eq_arc), FadeIn(eq_sym),
            g_b.axons.animate(rate_func=there_and_back).rotate(-0.012, about_point=g_b.center),
            run_time=1.35,
        )
        self.play(
            g_b.axons.animate.rotate(0.010, about_point=g_b.center),
            rate_func=there_and_back, run_time=1.5,
        )
        self.at("neither side")
        self.play(
            FadeIn(b_verdict, shift=UP * 0.08),
            g_a.axons.animate(rate_func=there_and_back).rotate(0.008, about_point=g_a.center),
            g_b.axons.animate(rate_func=there_and_back).rotate(-0.008, about_point=g_b.center),
            run_time=1.0,
        )
        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        ex_tag = make_ex_tag(3)
        self.add(badge, ex_tag)

        # Cue from TASK.md: Hex hops College -> Graduate on "what could fool"
        self.at("what could fool")
        badge_hop(self, badge, 3, run_time=0.6)

        r_dish = 1.68
        c_l = np.array([-3.45, -0.62, 0.0])
        c_r = np.array([3.45, -0.62, 0.0])
        r_inner = 0.20
        src_off = RIGHT * 1.12

        # Left dish: control: healthy (solid SLATE rim, blank SLATE source, ZERO amber dots)
        dish_l = make_plate_dish(c_l, r_dish, rim_color=SLATE, rim_width=3.2)
        exp_l = make_darkfield_explant(c_l, radius=r_inner, seed=701)
        src_l = make_darkfield_source(c_l + src_off, radius=0.20, seed=702, empty=True)
        hd_l = T("control: healthy", size=38, color=SLATE, weight=BOLD).move_to([c_l[0] + 0.10, c_l[1] + r_dish + 0.72, 0.0])
        ns_l = pill_label("no test signal", color=SLATE, stroke_color=SLATE,
                          size=30, weight=BOLD, pad_x=0.14, pad_y=0.05, stroke_width=2.0)
        ns_l.move_to([c_l[0] + 0.10, c_l[1] + r_dish + 0.24, 0.0])
        ptr_l = Line(ns_l.get_bottom() + RIGHT * 0.35, c_l + src_off + UP * 0.24,
                     color=SLATE, stroke_width=2.0)
        ptr_l.layout_ok = True

        self.at("matched control")
        self.play(FadeIn(dish_l), FadeIn(src_l), FadeIn(exp_l), FadeIn(hd_l), FadeIn(ns_l), Create(ptr_l), run_time=0.95)

        # Even healthy growth + matching ticks + 'ratio ≈ 1 (expected)'
        specs_l = make_darkfield_axon_specs(n_axons=120, seed=703, noise=0.10)
        even_len = 0.72
        ax_l = build_darkfield_halo(c_l, r_inner, even_len, even_len, specs_l,
                                    phase=0.0, grow=1.0, max_r=r_dish * 0.80, exact_scale=True)
        x_fl = c_l[0] - (r_inner + even_len)
        x_nl = c_l[0] + (r_inner + even_len)
        tk_fl = DashedLine([x_fl, c_l[1] - 0.12, 0], [x_fl, c_l[1] - r_dish - 0.14, 0], color=SLATE, stroke_width=2.0)
        tk_nl = DashedLine([x_nl, c_l[1] - 0.12, 0], [x_nl, c_l[1] - r_dish - 0.14, 0], color=SLATE, stroke_width=2.0)
        tk_fl.layout_ok = True
        tk_nl.layout_ok = True
        pill_rat = pill_label("ratio ≈ 1 (expected)", color=SLATE, stroke_color=SLATE,
                              size=34, weight=BOLD, pad_x=0.18, pad_y=0.08)
        pill_rat.move_to([c_l[0], c_l[1] - r_dish - 0.50, 0.0])

        self.at("healthy growth")
        self.play(FadeIn(ax_l, scale=0.72), Create(tk_fl), Create(tk_nl), FadeIn(pill_rat, shift=UP * 0.08), run_time=1.05)

        # Right dish: control: failed run (dashed SLATE rim, tiny stunted stubs, NO ratio number)
        dish_r = make_plate_dish(c_r, r_dish, rim_color=SLATE, rim_width=3.2, dashed=True)
        exp_r = make_darkfield_explant(c_r, radius=r_inner, seed=711)
        src_r = make_darkfield_source(c_r + src_off, radius=0.20, seed=712, empty=True)
        stubs_r = build_stunted_halo(c_r, r_inner, n_stubs=32, seed=713)
        hd_r = T("control: failed run", size=38, color=SLATE, weight=BOLD).move_to([c_r[0], c_r[1] + r_dish + 0.72, 0.0])
        ns_r = pill_label("no test signal", color=SLATE, stroke_color=SLATE,
                          size=30, weight=BOLD, pad_x=0.14, pad_y=0.05, stroke_width=2.0)
        ns_r.move_to([c_r[0], c_r[1] + r_dish + 0.24, 0.0])
        ptr_r = Line(ns_r.get_bottom() + RIGHT * 0.35, c_r + src_off + UP * 0.24,
                     color=SLATE, stroke_width=2.0)
        ptr_r.layout_ok = True

        pill_stunt = pill_label("stunted", color=SLATE, stroke_color=SLATE,
                                size=29, weight=BOLD, dashed=True, pad_x=0.14, pad_y=0.06)
        pill_stunt.move_to([c_r[0] - 1.38, c_r[1] - r_dish - 0.50, 0.0])
        pill_fail = pill_label("setup failed", color=SLATE, stroke_color=SLATE,
                               size=29, weight=BOLD, dashed=True, pad_x=0.14, pad_y=0.06)
        pill_fail.move_to([c_r[0] + 1.32, c_r[1] - r_dish - 0.50, 0.0])

        self.at("stunted")
        self.play(
            FadeIn(dish_r), FadeIn(src_r), FadeIn(exp_r), FadeIn(stubs_r),
            FadeIn(hd_r), FadeIn(ns_r), Create(ptr_r),
            FadeIn(pill_stunt, shift=UP * 0.08), FadeIn(pill_fail, shift=UP * 0.08),
            run_time=1.05,
        )

        # Gently pulse dashed SLATE outline beneath 'setup failed'
        self.at("do not trust")
        self.play(pill_fail.box.animate.set_stroke(width=5.2), rate_func=there_and_back, run_time=0.8)
        self.play(pill_fail.box.animate.set_stroke(width=5.2), rate_func=there_and_back, run_time=0.8)
        self.finish()


class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        ex_tag = make_ex_tag(3)

        # Left half: Dish A plate crop (~535px diameter at 1080p -> r=1.98)
        c_a = np.array([-3.35, -0.45, 0.0])
        r_dish = 1.92
        r_inner = 0.22
        unit_100 = 0.305
        dish_a = make_plate_dish(c_a, r_dish, rim_color=SLATE, rim_width=3.2)
        exp_a = make_darkfield_explant(c_a, radius=r_inner, seed=801)
        src_a = make_darkfield_source(c_a + RIGHT * 1.28, radius=0.22, seed=802)
        specs_a = make_darkfield_axon_specs(n_axons=124, seed=803, noise=0.10)
        ax_a = build_darkfield_halo(c_a, r_inner, unit_100 * 1.0, unit_100 * 4.0,
                                    specs_a, phase=0.0, grow=1.0,
                                    max_r=r_dish * 0.81, exact_scale=True)
        hd_a = T("Dish A", size=40, color=TEXT, weight=BOLD).move_to([c_a[0] + 0.15, c_a[1] + r_dish + 0.30, 0.0])
        pill_r = pill_label("ratio = 0.25", color=SLATE, stroke_color=SLATE,
                            size=38, weight=BOLD, pad_x=0.20, pad_y=0.08)
        pill_r.move_to([c_a[0], c_a[1] - r_dish - 0.48, 0.0])

        self.add(badge, ex_tag, dish_a, src_a, ax_a, exp_a, hd_a, pill_r)

        # Crisp SLATE bracket highlighting Dish A's short near side
        br_near = make_arc_bracket(c_a, r_inner + unit_100 + 0.16, -0.58, 0.58, color=SLATE, stroke_width=3.0)

        # Two circular zoomed callout lenses stacked vertically on the right half (~220px diameter -> r=0.82)
        lens_r = 0.82
        l_top_c = np.array([1.25, 1.32, 0.0])
        l_bot_c = np.array([1.25, -1.25, 0.0])

        def make_lens(center):
            bg = Circle(radius=lens_r, stroke_width=0, fill_color="#0F151E", fill_opacity=0.96).move_to(center)
            rim = DashedVMobject(Circle(radius=lens_r, color=SLATE, stroke_width=2.8).move_to(center),
                                 num_dashes=32, dashed_ratio=0.55)
            bg.layout_ok = True
            rim.layout_ok = True
            return VGroup(bg, rim)

        lens_top = make_lens(l_top_c)
        lens_bot = make_lens(l_bot_c)
        lead_top = Line(c_a + RIGHT * 0.72 + UP * 0.28, l_top_c + LEFT * (lens_r + 0.04),
                        color=SLATE, stroke_width=2.2)
        lead_bot = Line(c_a + RIGHT * 0.72 + DOWN * 0.28, l_bot_c + LEFT * (lens_r + 0.04),
                        color=SLATE, stroke_width=2.2)
        lead_top.layout_ok = True
        lead_bot.layout_ok = True

        # Top lens: single intact healthy straight non-bending TEAL axon tip advancing slowly
        adv_tr = ValueTracker(0.0)
        ph_t = ValueTracker(0.0)

        def draw_slow_tip():
            adv = adv_tr.get_value()
            st = l_top_c + LEFT * 0.58
            return build_axon(st, 0.76 + 0.24 * adv, 0.0, bend=0.0, spread=0.95,
                              phase=ph_t.get_value(), color=NERVE, width=4.6, cone_scale=1.15)

        slow_tip = always_redraw(draw_slow_tip)
        lbl_slow = pill_label("slow growth?", color=SLATE, stroke_color=SLATE,
                              size=34, weight=BOLD, dashed=True, pad_x=0.16, pad_y=0.07)
        lbl_slow.move_to([3.95, 1.82, 0.0])

        # Bottom lens: single faded beaded fragmented TEAL axon tip breaking into dots
        frag_shaft = DashedLine(l_bot_c + LEFT * 0.58, l_bot_c + LEFT * 0.02,
                                color=NERVE, stroke_width=3.6, dash_length=0.10).set_opacity(0.46)
        frag_dots = VGroup(*[
            Dot(l_bot_c + np.array([dx, dy, 0.0]), radius=rr, color=NERVE).set_opacity(op)
            for dx, dy, rr, op in [
                (0.08, 0.04, 0.070, 0.50), (0.24, -0.05, 0.062, 0.44),
                (0.38, 0.09, 0.052, 0.36), (0.48, -0.10, 0.044, 0.30),
                (0.54, 0.02, 0.036, 0.26), (0.28, 0.16, 0.038, 0.28),
            ]
        ])
        frag_grp = VGroup(frag_shaft, frag_dots)
        frag_grp.layout_ok = True
        lbl_dying = pill_label("dying cells?", color=SLATE, stroke_color=SLATE,
                               size=34, weight=BOLD, dashed=True, pad_x=0.16, pad_y=0.07)
        lbl_dying.move_to([3.95, -0.75, 0.0])

        self.at("slow growth")
        self.play(
            Create(br_near), Create(lead_top), FadeIn(lens_top),
            FadeIn(lbl_slow, shift=LEFT * 0.08),
            run_time=0.85,
        )
        self.add(slow_tip)

        self.at("dying cells")
        self.play(
            Create(lead_bot), FadeIn(lens_bot), FadeIn(frag_grp),
            FadeIn(lbl_dying, shift=LEFT * 0.08),
            run_time=0.85,
        )

        # Beat 3: checks — ticking SLATE clock + progress tick; intact vs dashed cell-body ring
        self.at("measure growth rate")
        clk_t = ValueTracker(0.0)
        clk = always_redraw(lambda: make_stopwatch(np.array([2.52, 0.85, 0.0]), radius=0.28, angle_val=clk_t.get_value()))
        chk_growth = pill_label("check: growth rate", color=SLATE, stroke_color=SLATE,
                                size=27, weight=BOLD, pad_x=0.12, pad_y=0.06, stroke_width=2.0)
        chk_growth.move_to([4.66, 0.85, 0.0])
        self.add(clk)
        self.play(
            FadeIn(chk_growth, shift=UP * 0.06),
            adv_tr.animate.set_value(1.0),
            clk_t.animate.set_value(2.4),
            ph_t.animate.set_value(3.2),
            run_time=1.35,
        )

        self.at("stay alive")
        ring_intact = Circle(radius=0.20, color=NERVE, stroke_width=3.2,
                             fill_color=NERVE, fill_opacity=0.20).move_to([2.42, -1.72, 0.0])
        ring_frag = DashedVMobject(Circle(radius=0.20, color=SLATE, stroke_width=2.8).move_to([2.96, -1.72, 0.0]),
                                   num_dashes=10, dashed_ratio=0.45)
        ring_intact.layout_ok = True
        ring_frag.layout_ok = True
        chk_alive = pill_label("check: alive?", color=SLATE, stroke_color=SLATE,
                               size=27, weight=BOLD, pad_x=0.12, pad_y=0.06, stroke_width=2.0)
        chk_alive.move_to([4.72, -1.72, 0.0])
        self.play(
            FadeIn(ring_intact), FadeIn(ring_frag), FadeIn(chk_alive, shift=UP * 0.06),
            clk_t.animate.set_value(3.6),
            ph_t.animate.set_value(5.0),
            run_time=1.1,
        )
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        lad = HopLadder(
            [{"level": lv} for lv in LEVEL_NAMES],
            here=3,
            x=-5.95,
            y_bottom=-2.15,
            spacing=1.22,
            text_w=6.2,
            hex_h=0.72,
            level_size=22,
            title_size=23,
            note_size=22,
        )

        # Dish A at frame right matching College/Graduate realistic dark-field plate (exact 1:4 scale)
        c_r = np.array([3.85, 0.05, 0.0])
        r_d = 1.92
        r_inner = 0.22
        unit_100 = 0.305
        dish = make_plate_dish(c_r, r_d, rim_color=SLATE, rim_width=3.2)
        explant = make_darkfield_explant(c_r, radius=r_inner, seed=801)
        source = make_darkfield_source(c_r + RIGHT * 1.28, radius=0.22, seed=802)
        specs = make_darkfield_axon_specs(n_axons=124, seed=803, noise=0.10)
        axons = build_darkfield_halo(c_r, r_inner, unit_100 * 1.0, unit_100 * 4.0,
                                     specs, phase=0.0, grow=1.0,
                                     max_r=r_d * 0.81, exact_scale=True)
        lbl_rep = pill_label("possible repulsion", color=REPEL, stroke_color=REPEL,
                             size=28, weight=BOLD, pad_x=0.16, pad_y=0.07)
        lbl_rep.move_to(c_r + DOWN * (r_d + 0.42))
        sc_tag = scope_tag("schematic", size=24, color=SLATE)
        dish_grp = Group(dish, source, axons, explant, lbl_rep)

        self.play(ReplacementTransform(badge, lad), FadeIn(dish_grp), FadeIn(sc_tag), run_time=0.65)

        # Exact single-word cues from TASK.md
        r0 = lad.fill(0, RUNG_TITLES[0])
        r1 = lad.fill(1, RUNG_TITLES[1])
        r2 = lad.fill(2, RUNG_TITLES[2])
        r3 = lad.fill(3, RUNG_TITLES[3])

        self.at("axon")
        self.play(
            FadeIn(r0, shift=RIGHT * 0.12),
            axons.animate(rate_func=there_and_back).rotate(0.010, about_point=c_r),
            run_time=0.55,
        )
        self.at("assays")
        self.play(
            FadeIn(r1, shift=RIGHT * 0.12),
            axons.animate(rate_func=there_and_back).rotate(-0.010, about_point=c_r),
            run_time=0.55,
        )
        self.at("growing")
        self.play(
            FadeIn(r2, shift=RIGHT * 0.12),
            axons.animate(rate_func=there_and_back).rotate(0.010, about_point=c_r),
            run_time=0.55,
        )
        self.at("tips")
        self.play(
            FadeIn(r3, shift=RIGHT * 0.12),
            axons.animate(rate_func=there_and_back).rotate(-0.010, about_point=c_r),
            run_time=0.55,
        )
        self.finish()


class S14End(EndCard):
    LINE = "Axon guidance assays watch growing nerve tips to see which signals steer them."
