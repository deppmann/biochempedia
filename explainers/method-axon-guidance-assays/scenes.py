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
        self.add(sc_tag)
        self.play(FadeIn(badge, shift=RIGHT * 0.15), run_time=0.5)

        # Part 1: test track with single AMBER signpost and deflecting TEAL pointer
        track_y = -0.35
        lane = RoundedRectangle(corner_radius=0.18, width=10.2, height=1.55,
                                stroke_color=SLATE, stroke_width=3.2,
                                fill_color="#121822", fill_opacity=0.90).move_to([0.0, track_y, 0])
        dash = DashedLine([-4.8, track_y, 0], [4.8, track_y, 0], color=SLATE, stroke_width=2.0)
        dash.layout_ok = True
        track_lbl = T("test track", size=28, color=SLATE).next_to(lane, DOWN, buff=0.28)
        post_box = RoundedRectangle(corner_radius=0.08, width=1.28, height=0.50,
                                    stroke_color=SIGNAL, stroke_width=2.6,
                                    fill_color=SIGNAL, fill_opacity=0.22).move_to([0.2, track_y + 1.72, 0])
        post_stem = Line([0.2, track_y + 0.78, 0], post_box.get_bottom(), color=SIGNAL, stroke_width=4.0)
        post = VGroup(post_stem, post_box)
        post.layout_ok = True
        sign_lbl = T("signal", size=24, color=SIGNAL).move_to(post_box)
        post_grp = VGroup(post, sign_lbl)

        ptr_t = ValueTracker(0.0)

        def draw_pointer():
            u = ptr_t.get_value()
            x = -4.3 + 8.6 * u
            # Deflects upward smoothly after passing x = 0.2
            turn = max(0.0, u - 0.48)
            y = track_y + 1.85 * (turn ** 1.7)
            ang = np.arctan2(1.85 * 1.7 * (turn ** 0.7) if turn > 0.001 else 0.0, 8.6)
            tri = Triangle(color=NERVE, fill_color=NERVE, fill_opacity=0.92).scale(0.24)
            tri.rotate(-np.pi / 2 + ang)
            tri.move_to([x, y, 0])
            tri.layout_ok = True
            return tri

        pointer = always_redraw(draw_pointer)
        title_chip = T("axon guidance assays", size=34, color=TEXT, weight=BOLD).move_to([0.65, 2.55, 0])

        self.add(lane, dash, track_lbl, post_grp, pointer)
        self.play(FadeIn(title_chip, shift=DOWN * 0.12), ptr_t.animate.set_value(0.95), run_time=4.1, rate_func=linear)
        self.play(FadeOut(title_chip), run_time=0.45)

        # Part 2: morph track back into the carried dish with axon & growth cone
        self.at("each nerve fiber")
        dish = make_dish(DISH_C, DISH_R, stroke_color=SLATE)
        tc = DISH_C + TISSUE_OFFSET
        sc = DISH_C + SOURCE_OFFSET
        tissue = make_tissue(tc, radius=0.46, seed=1)
        cloud = make_source_cloud(sc, radius=0.72, seed=2)

        ax_len = ValueTracker(1.25)
        ax_bend = ValueTracker(0.0)
        ph_t = ValueTracker(0.0)

        def draw_hero_axon():
            start = tc + RIGHT * 0.36
            return build_axon(start, ax_len.get_value(), 0.0, bend=ax_bend.get_value(),
                              spread=1.05, phase=ph_t.get_value(),
                              color=NERVE, width=5.0, cone_scale=1.35)

        hero_axon = always_redraw(draw_hero_axon)
        axon_lbl = T("axon", size=28, color=NERVE).move_to(tc + np.array([0.85, -0.58, 0]))
        cone_lbl = T("growth cone", size=28, color=NERVE).move_to(tc + np.array([1.75, 0.85, 0]))
        mol_lbl = T("mystery\nmolecule", size=24, color=SIGNAL, line_spacing=0.88).next_to(cloud, DOWN, buff=0.22).shift(LEFT * 0.38)

        self.play(
            ReplacementTransform(lane, dish),
            FadeOut(dash), FadeOut(track_lbl), FadeOut(post_grp), FadeOut(pointer),
            FadeIn(tissue), FadeIn(cloud), FadeIn(mol_lbl),
            run_time=1.0,
        )
        self.add(hero_axon)
        self.play(FadeIn(axon_lbl), ph_t.animate.set_value(2.4), run_time=1.8, rate_func=linear)

        self.at("growth cone")
        self.play(FadeIn(cone_lbl), ax_len.animate.set_value(1.58), ph_t.animate.set_value(4.8),
                  run_time=2.2, rate_func=linear)

        # Keep cone probing during pause before "attracts"
        dt1 = max(0.2, self.t_of("attracts") - self.elapsed() - 0.2)
        self.play(ph_t.animate.set_value(4.8 + dt1 * 1.6), run_time=dt1, rate_func=linear)

        # Part 3: two separate possible trials, axon reset between them; AMBER stays AMBER
        self.at("attracts")
        lbl_toward = T("toward", size=30, color=ATTRACT, weight=BOLD).move_to(DISH_C + np.array([0.45, 1.55, 0]))
        self.play(
            FadeOut(cone_lbl),
            ax_bend.animate.set_value(0.22),
            ax_len.animate.set_value(1.92),
            FadeIn(lbl_toward),
            ph_t.animate.set_value(8.5),
            run_time=0.9,
        )
        dt2 = max(0.2, self.t_of("repels") - self.elapsed() - 0.2)
        self.play(ph_t.animate.set_value(8.5 + dt2 * 1.5), run_time=dt2, rate_func=linear)

        # Reset then trial 2: repels
        self.at("repels")
        lbl_away = T("away", size=30, color=REPEL, weight=BOLD).move_to(DISH_C + np.array([-0.55, -1.65, 0]))
        self.play(
            FadeOut(lbl_toward),
            ax_bend.animate.set_value(0.0),
            ax_len.animate.set_value(1.25),
            run_time=0.35,
        )
        self.play(
            ax_bend.animate.set_value(-0.92),
            ax_len.animate.set_value(1.70),
            FadeIn(lbl_away),
            ph_t.animate.set_value(12.2),
            run_time=1.1,
        )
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

        ax_bend = ValueTracker(0.0)
        ax_len = ValueTracker(0.75)

        def draw_gel_axons():
            b = ax_bend.get_value()
            L = ax_len.get_value()
            ph = ph_t.get_value()
            grp = VGroup()
            for i, a in enumerate([-0.38, -0.14, 0.14, 0.38]):
                start = tc + 0.34 * np.array([np.cos(a), np.sin(a), 0])
                grp.add(build_axon(start, L, a, bend=b, spread=0.95, phase=ph + i * 0.7,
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
            ax_bend.animate.set_value(0.28),
            FadeIn(lbl_tw),
            ph_t.animate.set_value(6.5),
            run_time=1.2,
        )
        lbl_aw = T("away", size=28, color=REPEL, weight=BOLD).move_to(DISH_C + np.array([0.05, -1.38, 0]))
        self.play(
            FadeOut(lbl_tw),
            ax_bend.animate.set_value(-0.92),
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
        dish = make_dish(DISH_C, DISH_R, stroke_color=SLATE)
        self.add(badge, sc_tag, dish)

        # Part 1: stripe assay — alternating plain SLATE and fixed AMBER-dotted lanes
        lane_w = 0.62
        lanes = VGroup()
        amber_dots = VGroup()
        rng = np.random.default_rng(14)
        for k in range(-3, 4):
            xc = DISH_C[0] + k * lane_w
            dx = abs(xc - DISH_C[0])
            if dx >= DISH_R - 0.15:
                continue
            h = 2.0 * np.sqrt(max(0.0, (DISH_R - 0.08) ** 2 - (dx + lane_w * 0.45) ** 2))
            is_amber = (k % 2 == 0)
            col = SIGNAL if is_amber else SLATE
            op = 0.17 if is_amber else 0.10
            rect = Rectangle(width=lane_w, height=h, stroke_color=SLATE,
                             stroke_width=1.4, fill_color=col, fill_opacity=op).move_to([xc, DISH_C[1], 0])
            lanes.add(rect)
            if is_amber:
                for _ in range(18):
                    px = xc + rng.uniform(-lane_w * 0.36, lane_w * 0.36)
                    py = DISH_C[1] + rng.uniform(-h * 0.44, h * 0.44)
                    amber_dots.add(Dot([px, py, 0], radius=0.036, color=SIGNAL).set_opacity(0.85))
        lanes.layout_ok = True
        amber_dots.layout_ok = True

        lbl_stripe = T("stripe assay", size=28, color=TEXT, weight=BOLD).move_to(DISH_C + UP * (DISH_R + 0.32))
        border_x = DISH_C[0] - lane_w * 0.5
        border_ln = Line([border_x, DISH_C[1] - 2.35, 0], [border_x, DISH_C[1] + 2.35, 0],
                         color=TEXT, stroke_width=2.5)
        border_ln.layout_ok = True
        lbl_border = T("border", size=24, color=TEXT).move_to([border_x - 2.55, DISH_C[1] + 1.78, 0])

        self.play(FadeIn(lanes), FadeIn(amber_dots), FadeIn(lbl_stripe), run_time=1.0)
        self.at("meets borders")
        self.play(Create(border_ln), FadeIn(lbl_border), run_time=0.6)

        # Axons stay strictly inside plain SLATE lanes (k = -1, +1) — approach an AMBER border,
        # briefly retract spikes at contact, then turn back along the plain SLATE lane.
        def stripe_axon(xc_slate, y_start, progress, side=1):
            # side = +1: approaches right border (+0.31); side = -1: approaches left border (-0.31)
            pts = []
            s_vals = np.linspace(0.0, max(0.02, progress), 22)
            for s in s_vals:
                y = y_start + 3.4 * s
                if s < 0.34:
                    # Angle toward the amber lane border
                    x_off = side * (-0.14 + 0.42 * (s / 0.34))
                elif s < 0.46:
                    # Meet the border edge and curve sharply back into the plain SLATE lane
                    u = (s - 0.34) / 0.12
                    x_off = side * (0.28 - 0.24 * u)
                else:
                    # Continue straight up inside the plain SLATE lane
                    u = min(1.0, (s - 0.46) / 0.18)
                    x_off = side * (0.04 - 0.12 * u)
                pts.append(np.array([xc_slate + x_off, y, 0.0]))
            path = VMobject(color=NERVE, stroke_width=4.0, fill_opacity=0.0)
            path.set_points_as_corners(pts)
            path.make_smooth()
            path.layout_ok = True
            # Compute actual tangent angle from the end of the path
            delta = pts[-1] - pts[-2]
            end_ang = float(np.arctan2(delta[1], delta[0])) if np.linalg.norm(delta) > 1e-6 else np.pi / 2
            # Retract spikes briefly right when the tip meets the AMBER border (~s = 0.30..0.46)
            if 0.26 <= progress <= 0.50:
                retract = np.sin(np.pi * (progress - 0.26) / 0.24)
                sp = 0.92 - 0.68 * retract
            else:
                sp = 0.92
            cone = growth_cone_mob(pts[-1], end_ang, spread=sp, phase=progress * 9.0,
                                   color=NERVE, scale=0.72)
            return VGroup(path, cone)

        prog = ValueTracker(0.10)

        def draw_stripe_axons():
            p = prog.get_value()
            g = VGroup(
                stripe_axon(DISH_C[0] - lane_w, DISH_C[1] - 1.75, p, side=1),
                stripe_axon(DISH_C[0] + lane_w, DISH_C[1] - 1.65, min(1.0, p * 0.96), side=1),
            )
            g.layout_ok = True
            return g

        s_axons = always_redraw(draw_stripe_axons)
        lbl_avoids = T("avoids", size=28, color=REPEL, weight=BOLD).move_to([DISH_C[0] + 3.45, DISH_C[1] - 0.48, 0])
        avoid_target = np.array([DISH_C[0] + lane_w + 0.29, DISH_C[1] - 1.65 + 3.4 * 0.34, 0.0])
        avoid_arrow = Arrow(
            lbl_avoids.get_left() + LEFT * 0.08,
            avoid_target + RIGHT * 0.06,
            buff=0.0,
            color=REPEL,
            stroke_width=2.6,
            max_tip_length_to_length_ratio=0.12,
        )
        avoid_arrow.layout_ok = True
        self.add(s_axons)
        self.play(prog.animate.set_value(0.95), FadeIn(lbl_avoids), FadeIn(avoid_arrow), run_time=3.1, rate_func=linear)

        # Part 2: collapse assay — plain floor, 6 spread cones, uniform AMBER bath, stopwatch, tally
        self.at("collapse assay")
        lbl_collapse = T("collapse assay", size=28, color=TEXT, weight=BOLD).move_to(DISH_C + UP * (DISH_R + 0.32))
        self.play(
            FadeOut(lanes), FadeOut(amber_dots), FadeOut(s_axons),
            FadeOut(border_ln), FadeOut(lbl_border), FadeOut(lbl_avoids), FadeOut(avoid_arrow),
            swap(lbl_stripe, lbl_collapse, run_time=0.7),
            run_time=0.75,
        )

        # 6 cones arranged cleanly around dish interior
        cone_specs = [
            (DISH_C + np.array([-1.55, -1.25, 0]), 0.85, np.pi * 0.32, True),
            (DISH_C + np.array([-0.55, -1.60, 0]), 0.92, np.pi * 0.44, True),
            (DISH_C + np.array([0.55, -1.55, 0]), 0.88, np.pi * 0.56, False),
            (DISH_C + np.array([1.45, -1.10, 0]), 0.84, np.pi * 0.70, True),
            (DISH_C + np.array([-1.55, 0.35, 0]), 0.95, 0.08, False),
            (DISH_C + np.array([1.45, 0.40, 0]), 0.92, np.pi - 0.12, True),
        ]
        spreads = [ValueTracker(1.0) for _ in cone_specs]
        ph_t = ValueTracker(0.0)

        def draw_collapse_cones():
            ph = ph_t.get_value()
            g = VGroup()
            for i, ((start, L, ang, _), tr) in enumerate(zip(cone_specs, spreads)):
                g.add(build_axon(start, L, ang, bend=0.0, spread=tr.get_value(),
                                 phase=ph + i * 0.9, color=NERVE, width=3.8, cone_scale=1.15))
            g.layout_ok = True
            return g

        c_cones = always_redraw(draw_collapse_cones)
        self.add(c_cones)

        # Uniform AMBER bath dots (no gradient)
        bath_dots = VGroup()
        rng_b = np.random.default_rng(33)
        for _ in range(48):
            rr = DISH_R * 0.92 * np.sqrt(rng_b.uniform(0, 1))
            aa = rng_b.uniform(0, TAU)
            bath_dots.add(Dot(DISH_C + np.array([rr * np.cos(aa), rr * np.sin(aa), 0]),
                              radius=0.042, color=SIGNAL).set_opacity(0.68))
        bath_dots.layout_ok = True
        lbl_bath = T("suspected repellent", size=24, color=SIGNAL).move_to(DISH_C + np.array([0.0, -3.02, 0]))

        self.at("bathing growth cones")
        self.play(FadeIn(bath_dots), FadeIn(lbl_bath), ph_t.animate.set_value(2.0), run_time=1.2)

        # Stopwatch + tally beside dish (well clear of dish rim at x=3.00)
        watch_t = ValueTracker(0.0)
        watch = always_redraw(lambda: make_stopwatch(np.array([4.78, 1.05, 0]), radius=0.45, angle_val=watch_t.get_value()))
        fold_idx = [i for i, spec in enumerate(cone_specs) if spec[3]]  # 4 of 6
        tally_n = ValueTracker(0.0)
        tally_txt = always_redraw(
            lambda: M(f"folded: {int(round(tally_n.get_value()))} of 6", size=26, color=SLATE)
            .move_to([4.78, -0.15, 0])
        )
        tally_txt.layout_ok = True

        self.at("counting fans")
        self.add(watch, tally_txt)
        for step, ci in enumerate(fold_idx, start=1):
            self.play(
                spreads[ci].animate.set_value(0.08),
                tally_n.animate.set_value(step),
                watch_t.animate.set_value(step * 0.85),
                ph_t.animate.set_value(2.0 + step * 1.1),
                run_time=0.72,
            )
        self.play(watch_t.animate.set_value(4.1), ph_t.animate.set_value(7.2), run_time=0.9, rate_func=linear)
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
        sc_tag = scope_tag("schematic", size=24, color=SLATE)
        c = np.array([-1.05, -0.15, 0.0])
        r_dish = 2.55
        dish = make_dish(c, radius=r_dish, stroke_color=SLATE)
        tc = c + LEFT * 0.30
        sc = c + RIGHT * 1.98
        tissue = make_tissue(tc, radius=0.34, seed=1)
        source = make_source_piece(sc, radius=0.30, color=SIGNAL)
        self.add(badge, sc_tag, dish, tissue, source)

        # Cue from TASK.md: Hex hops HS -> College on "how do you"
        self.at("how do you")
        badge_hop(self, badge, 2, run_time=0.6)

        near_tr = ValueTracker(0.90)
        far_tr = ValueTracker(0.90)
        grow_tr = ValueTracker(0.25)
        ph_t = ValueTracker(0.0)
        hi_mode = [None]  # None, "near", "far"

        base_angles = np.linspace(0, TAU, 26, endpoint=False)
        rng = np.random.default_rng(10)
        noise = rng.uniform(-0.07, 0.07, 26)
        ang_mod = (base_angles + np.pi) % TAU - np.pi
        near_mask = np.abs(ang_mod) < np.deg2rad(48)
        far_mask = np.abs(ang_mod) > np.deg2rad(132)
        w = 0.5 * (1.0 + np.cos(base_angles))

        def draw_radial():
            nL = near_tr.get_value()
            fL = far_tr.get_value()
            g_s = grow_tr.get_value()
            ph = ph_t.get_value()
            lens = (fL + (nL - fL) * w) * (1.0 + noise) * g_s
            hm = near_mask if hi_mode[0] == "near" else (far_mask if hi_mode[0] == "far" else None)
            hi_col = SIGNAL if hi_mode[0] == "near" else TEXT
            return make_radial_group(tc, 0.28, base_angles, np.maximum(0.06, lens),
                                     phase=ph, color=NERVE, width=2.6, cone_scale=0.36,
                                     highlight_mask=hm, hi_color=hi_col)

        rad_axons = always_redraw(draw_radial)
        self.add(rad_axons)

        self.at("axons grow outward")
        self.play(grow_tr.animate.set_value(1.0), ph_t.animate.set_value(2.5), run_time=2.4)

        # Sector brackets dynamically track near_tr and far_tr; labels cleanly below dish rim
        self.at("divide average")
        br_near_op = ValueTracker(0.0)
        br_far_op = ValueTracker(0.0)

        def draw_br_near():
            L = max(0.10, near_tr.get_value() * grow_tr.get_value())
            op = br_near_op.get_value()
            br = make_bracket(tc + RIGHT * 0.28, tc + RIGHT * (0.28 + L),
                              DOWN * 1.48, "average near", color=SIGNAL, size=22)
            br[3].move_to([tc[0] + 1.15, c[1] - r_dish - 0.34, 0])
            br.set_opacity(op)
            br.layout_ok = True
            return br

        def draw_br_far():
            L = max(0.10, far_tr.get_value() * grow_tr.get_value())
            op = br_far_op.get_value()
            br = make_bracket(tc + LEFT * (0.28 + L), tc + LEFT * 0.28,
                              DOWN * 1.48, "average far", color=TEXT, size=22)
            br[3].move_to([tc[0] - 1.15, c[1] - r_dish - 0.34, 0])
            br.set_opacity(op)
            br.layout_ok = True
            return br

        br_near = always_redraw(draw_br_near)
        br_far = always_redraw(draw_br_far)
        formula = T("ratio = near ÷ far", size=30, color=TEXT, weight=BOLD).move_to([4.05, 1.35, 0])

        self.add(br_near, br_far)
        hi_mode[0] = "near"
        self.play(br_near_op.animate.set_value(1.0), FadeIn(formula), ph_t.animate.set_value(4.5), run_time=1.4)
        hi_mode[0] = "far"
        self.play(br_far_op.animate.set_value(1.0), ph_t.animate.set_value(6.5), run_time=1.4)
        hi_mode[0] = None

        # Live ratio readout tied directly to near_tr / far_tr
        def ratio_text():
            r = near_tr.get_value() / max(far_tr.get_value(), 1e-6)
            return M(f"ratio = {r:.2f}", size=30, color=TEXT).move_to([4.05, 0.35, 0])

        ratio_ro = always_redraw(ratio_text)
        self.add(ratio_ro)

        # Three computed patterns (all stay clear of the amber source and dish rim)
        self.at("ratio near one")
        tag_eq = T("≈1  no preference", size=28, color=SLATE, weight=BOLD).move_to([4.05, -0.45, 0])
        self.play(near_tr.animate.set_value(0.90), far_tr.animate.set_value(0.90), FadeIn(tag_eq), run_time=1.0)

        self.at("above one")
        tag_att = T(">1  possible attraction", size=28, color=ATTRACT, weight=BOLD).move_to([4.05, -0.45, 0])
        self.play(
            near_tr.animate.set_value(1.16),
            far_tr.animate.set_value(0.58),
            swap(tag_eq, tag_att, run_time=0.65),
            ph_t.animate.set_value(8.5),
            run_time=1.2,
        )

        self.at("below one")
        tag_rep = T("<1  possible repulsion", size=28, color=REPEL, weight=BOLD).move_to([4.05, -0.45, 0])
        self.play(
            near_tr.animate.set_value(0.42),
            far_tr.animate.set_value(1.26),
            swap(tag_att, tag_rep, run_time=0.65),
            ph_t.animate.set_value(10.5),
            run_time=1.2,
        )
        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        sc_tag = scope_tag("schematic", size=24, color=SLATE)
        g_a, g_b, ex_tag = build_split_dishes()
        self.add(badge, sc_tag, ex_tag)

        # Reveal Dish A first, then Dish B, keeping subtle probing motion alive
        self.play(FadeIn(g_a, shift=LEFT * 0.12), run_time=0.9)
        self.at("dish b")
        self.play(FadeIn(g_b, shift=RIGHT * 0.12), run_time=0.9)

        # Faint sway to keep scene alive while narrator finishes asking
        self.at("which dish")
        q = question_card("Which dish points to repulsion?", y=-3.05, color=GOLD, size=30)
        self.play(FadeIn(q, shift=UP * 0.12), run_time=0.7)
        self.play(g_a.axons.animate.rotate(0.015, about_point=g_a.tc),
                  g_b.axons.animate.rotate(-0.015, about_point=g_b.tc),
                  rate_func=there_and_back, run_time=1.6)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Which dish points to repulsion?"
    CARD = {"y": -3.05, "color": GOLD, "size": 30}
    RING_AT = (5.9, -2.95, 0)
    SECONDS = 4.5

    def backdrop(self):
        g_a, g_b, ex_tag = build_split_dishes()
        return VGroup(g_a, g_b, ex_tag)


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        sc_tag = scope_tag("schematic", size=24, color=SLATE)
        g_a, g_b, ex_tag = build_split_dishes()
        self.add(badge, sc_tag, ex_tag, g_a, g_b)

        # Dish A arithmetic builds term by term and stays on screen
        self.at("dish a")
        a_eq = M("100 ÷ 400 = 0.25", size=28, color=TEXT).move_to([g_a.center[0], -2.55, 0])
        a_cmp = T("< 1   possible repulsion", size=26, color=REPEL, weight=BOLD).move_to([g_a.center[0], -3.08, 0])
        self.play(FadeIn(a_eq, shift=UP * 0.10),
                  g_a.axons.animate(rate_func=there_and_back).rotate(0.015, about_point=g_a.tc),
                  run_time=1.4)
        self.play(g_a.axons.animate.rotate(-0.015, about_point=g_a.tc),
                  g_b.axons.animate.rotate(0.012, about_point=g_b.tc),
                  rate_func=there_and_back, run_time=2.0)
        self.at("well below")
        self.play(FadeIn(a_cmp, shift=UP * 0.10),
                  g_a.axons.animate(rate_func=there_and_back).rotate(0.012, about_point=g_a.tc),
                  run_time=1.2)

        # Dish B arithmetic + '=' linking equal brackets (both dishes stay visible)
        self.at("in dish b")
        b_eq = M("100 ÷ 100 = 1", size=28, color=TEXT).move_to([g_b.center[0], -2.55, 0])
        b_cmp = T("no preference", size=26, color=SLATE, weight=BOLD).move_to([g_b.center[0], -3.08, 0])
        eq_mark = M("=", size=26, color=SLATE).move_to([g_b.center[0] + 0.02, g_b.center[1] - 1.12, 0])
        self.play(FadeIn(b_eq, shift=UP * 0.10), FadeIn(eq_mark),
                  g_b.axons.animate(rate_func=there_and_back).rotate(-0.015, about_point=g_b.tc),
                  run_time=1.4)
        self.play(g_b.axons.animate.rotate(0.012, about_point=g_b.tc),
                  rate_func=there_and_back, run_time=1.6)
        self.at("neither side")
        self.play(FadeIn(b_cmp, shift=UP * 0.10),
                  g_a.axons.animate(rate_func=there_and_back).rotate(0.01, about_point=g_a.tc),
                  g_b.axons.animate(rate_func=there_and_back).rotate(-0.01, about_point=g_b.tc),
                  run_time=1.0)
        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        sc_tag = scope_tag("schematic", size=24, color=SLATE)
        self.add(badge, sc_tag)

        r_dish = 1.85
        c_left = np.array([-3.10, -0.35, 0.0])
        c_right = np.array([3.10, -0.35, 0.0])

        # Dish A (left) starts centered-left and slides fully left
        dish_a = make_dish(c_left, radius=r_dish, stroke_color=SLATE, stroke_width=3.6)
        tc_a = c_left + np.array([0.40, 0, 0])
        sc_a = c_left + np.array([r_dish - 0.50, 0, 0])
        tis_a = make_tissue(tc_a, radius=0.28, seed=41)
        src_a = make_source_piece(sc_a, radius=0.26, color=SIGNAL)
        ang_a, len_a, _, _ = compute_radial_lengths(22, 0.34, 1.32, seed=42, noise=0.06)
        ax_a = make_radial_group(tc_a, 0.24, ang_a, len_a, color=NERVE, width=2.4, cone_scale=0.30)
        hd_a = T("Dish A", size=28, color=TEXT, weight=BOLD).move_to(c_left + UP * (r_dish + 0.30))
        grp_a = VGroup(dish_a, ax_a, tis_a, src_a, hd_a)
        self.add(grp_a)

        # Cue from TASK.md: Hex hops College -> Graduate on "what could fool"
        self.at("what could fool")
        badge_hop(self, badge, 3, run_time=0.6)

        # Matched comparison dish (right) with no test signal
        dish_c = make_dish(c_right, radius=r_dish, stroke_color=SLATE, stroke_width=3.6)
        tc_c = c_right + np.array([-0.15, 0, 0])
        sc_c = c_right + np.array([r_dish - 0.50, 0, 0])
        tis_c = make_tissue(tc_c, radius=0.28, seed=61)
        src_c = make_source_piece(sc_c, radius=0.26, color=SLATE, empty=True)
        hd_c = T("no test signal", size=28, color=SLATE, weight=BOLD).move_to(c_right + UP * (r_dish + 0.30))

        self.at("lacks only")
        self.play(FadeIn(dish_c), FadeIn(tis_c), FadeIn(src_c), FadeIn(hd_c), run_time=0.9)

        # Control dish grows even axons
        ang_c, len_even, _, _ = compute_radial_lengths(22, 0.85, 0.85, seed=62, noise=0.05)
        ax_even = make_radial_group(tc_c, 0.24, ang_c, len_even, color=NERVE, width=2.4, cone_scale=0.30)
        lbl_exp = T("expected: even", size=26, color=SLATE).move_to(c_right + DOWN * (r_dish + 0.34))

        self.at("even and healthy")
        self.play(FadeIn(ax_even, scale=0.7), FadeIn(lbl_exp), run_time=1.0)

        # Two failure states shown one at a time, each cleared before next.
        # Only swap the rim so dish_c[0] (background circle) stays strictly behind the interior.
        self.at("if not")
        fail_rim = DashedVMobject(
            Circle(radius=r_dish, color=SLATE, stroke_width=3.6).move_to(c_right),
            num_dashes=44, dashed_ratio=0.55,
        )
        fail_rim.layout_ok = True
        _, len_uneven, _, _ = compute_radial_lengths(22, 1.32, 0.32, seed=63, noise=0.14)
        ax_uneven = make_radial_group(tc_c, 0.24, ang_c, len_uneven, color=NERVE, width=2.4, cone_scale=0.30)
        lbl_un = T("uneven", size=26, color=SLATE).move_to(c_right + DOWN * (r_dish + 0.34))

        self.play(FadeOut(dish_c[1]), FadeIn(fail_rim), ReplacementTransform(ax_even, ax_uneven),
                  swap(lbl_exp, lbl_un, run_time=0.45), run_time=0.55)
        self.play(ax_uneven.animate.rotate(0.015, about_point=tc_c), rate_func=there_and_back, run_time=0.55)

        _, len_stunt, _, _ = compute_radial_lengths(22, 0.24, 0.24, seed=64, noise=0.08)
        ax_stunt = make_radial_group(tc_c, 0.24, ang_c, len_stunt, color=NERVE, width=2.4, cone_scale=0.25)
        lbl_st = T("stunted", size=26, color=SLATE).move_to(c_right + DOWN * (r_dish + 0.34))
        self.play(ReplacementTransform(ax_uneven, ax_stunt), swap(lbl_un, lbl_st, run_time=0.45), run_time=0.55)
        self.play(ax_stunt.animate.rotate(-0.015, about_point=tc_c), rate_func=there_and_back, run_time=0.55)

        # Return to expected even growth (solid rim only; background stays at back)
        solid_rim2 = Circle(radius=r_dish, color=SLATE, stroke_width=3.6).move_to(c_right)
        solid_rim2.layout_ok = True
        ax_even2 = make_radial_group(tc_c, 0.24, ang_c, len_even, color=NERVE, width=2.4, cone_scale=0.30)
        lbl_exp2 = T("expected: even", size=26, color=SLATE).move_to(c_right + DOWN * (r_dish + 0.34))
        self.play(FadeOut(fail_rim), FadeIn(solid_rim2), ReplacementTransform(ax_stunt, ax_even2),
                  swap(lbl_st, lbl_exp2, run_time=0.4), run_time=0.55)

        # Zoomed view into Dish A's short near-side axons: clear both dishes behind it cleanly
        self.at("short near")
        ctrl_grp = VGroup(dish_c[0], solid_rim2, ax_even2, tis_c, src_c, hd_c, lbl_exp2)
        zoom_box = RoundedRectangle(corner_radius=0.22, width=7.6, height=3.45,
                                    stroke_color=SLATE, stroke_width=3.0,
                                    fill_color="#121822", fill_opacity=0.96).move_to([0.2, -0.35, 0])
        zoom_hdr = T("Dish A — short near-side axons", size=26, color=SLATE, weight=BOLD).move_to([0.2, 1.72, 0])
        slow_ax = build_axon(np.array([-2.6, 0.35, 0]), 1.65, 0.0, bend=0.0, spread=0.7,
                             color=NERVE, width=4.6, cone_scale=1.15)
        lbl_slow = T("slow growth?", size=28, color=SLATE).move_to([1.45, 0.35, 0])

        # Dying beaded axon (faded + discrete beads)
        dying_line = Line([-2.6, -1.05, 0], [-0.95, -1.05, 0], color=NERVE, stroke_width=3.0).set_opacity(0.45)
        beads = VGroup(*[
            Dot([-2.4 + i * 0.32, -1.05, 0], radius=0.07, color=NERVE).set_opacity(0.45)
            for i in range(5)
        ])
        dying_ax = VGroup(dying_line, beads)
        dying_ax.layout_ok = True
        lbl_dying = T("dying?", size=28, color=SLATE).move_to([1.45, -1.05, 0])

        self.play(FadeOut(grp_a), FadeOut(ctrl_grp), run_time=0.35)
        self.play(FadeIn(zoom_box), FadeIn(zoom_hdr), FadeIn(slow_ax), FadeIn(dying_ax), run_time=0.45)
        self.at("slowed growth")
        self.play(FadeIn(lbl_slow), run_time=0.45)
        self.at("dying cells")
        self.play(FadeIn(lbl_dying), run_time=0.45)

        # Pull back to both dishes at full opacity: ticking clock + readouts
        self.at("measure both")
        self.play(FadeOut(zoom_box), FadeOut(zoom_hdr), FadeOut(slow_ax), FadeOut(dying_ax),
                  FadeOut(lbl_slow), FadeOut(lbl_dying), run_time=0.35)
        clk_t = ValueTracker(0.0)
        clk = always_redraw(lambda: make_stopwatch(np.array([0.0, 2.30, 0]), radius=0.38, angle_val=clk_t.get_value()))
        ro_a = T("growth rate\nalive", size=24, color=SLATE).move_to(c_left + DOWN * (r_dish + 0.50))
        ro_c = T("growth rate\nalive", size=24, color=SLATE).move_to(c_right + DOWN * (r_dish + 0.50))
        ctrl_grp_back = VGroup(dish_c[0], solid_rim2, ax_even2, tis_c, src_c, hd_c)
        self.add(clk)
        self.play(
            FadeIn(grp_a), FadeIn(ctrl_grp_back),
            FadeIn(ro_a), FadeIn(ro_c),
            run_time=0.45,
        )
        self.play(
            clk_t.animate.set_value(2.6),
            ax_even2.animate.scale(1.06, about_point=tc_c),
            run_time=1.3,
        )
        self.finish()


class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        sc_tag = scope_tag("schematic", size=24, color=SLATE)
        dish = make_dish(DISH_C, DISH_R, stroke_color=SLATE)
        self.add(badge, sc_tag, dish)

        # Part 1: Turning assay — micropipette on right releases soft one-sided AMBER cloud
        lbl_turn = T("turning assay", size=28, color=TEXT, weight=BOLD).move_to(DISH_C + UP * (DISH_R + 0.32))
        pip_tip = DISH_C + np.array([1.22, 0.25, 0])
        pipette = Polygon(
            pip_tip,
            pip_tip + np.array([1.15, 0.55, 0]),
            pip_tip + np.array([1.05, 0.72, 0]),
            stroke_color=TEXT, stroke_width=2.6, fill_color=SLATE, fill_opacity=0.22,
        )
        pipette.layout_ok = True
        self.add(lbl_turn, pipette)

        diff_r = ValueTracker(0.08)
        t_bend = ValueTracker(0.0)
        ph_t = ValueTracker(0.0)
        rng = np.random.default_rng(77)
        d_specs = [(rng.uniform(0.65 * np.pi, 1.35 * np.pi), rng.uniform(0.18, 1.0)) for _ in range(34)]

        def draw_pip_cloud():
            rr = diff_r.get_value()
            g = VGroup()
            for a, f in d_specs:
                d = rr * f
                p = pip_tip + d * np.array([np.cos(a), np.sin(a), 0])
                if np.linalg.norm(p - DISH_C) < DISH_R - 0.15:
                    g.add(Dot(p, radius=0.045, color=SIGNAL).set_opacity(float(np.clip(0.9 - 0.4 * f, 0.25, 0.9))))
            g.layout_ok = True
            return g

        def draw_turn_cone():
            start = DISH_C + np.array([0.0, -1.75, 0])
            return build_axon(start, 2.05, np.pi / 2, bend=t_bend.get_value(),
                              spread=1.08, phase=ph_t.get_value(),
                              color=NERVE, width=5.2, cone_scale=1.5)

        pip_cloud = always_redraw(draw_pip_cloud)
        turn_cone = always_redraw(draw_turn_cone)
        self.add(pip_cloud, turn_cone)

        lbl_tw = T("turns away", size=28, color=REPEL, weight=BOLD).move_to(DISH_C + np.array([-3.75, 0.72, 0]))
        self.play(diff_r.animate.set_value(1.55), ph_t.animate.set_value(2.5), run_time=2.4, rate_func=linear)
        self.play(t_bend.animate.set_value(0.68), FadeIn(lbl_tw), ph_t.animate.set_value(5.0), run_time=2.6)

        # Part 2: Collapse dish washout -> fans reopen -> damage? -> reversible harm?
        self.at("after collapse")
        self.play(
            FadeOut(lbl_turn), FadeOut(pipette), FadeOut(pip_cloud),
            FadeOut(turn_cone), FadeOut(lbl_tw),
            run_time=0.45,
        )
        self.remove(pip_cloud, turn_cone)

        # 5 well-spaced cones so reopened fans never collide or overlap
        cone_specs = [
            (DISH_C + np.array([-1.45, -1.05, 0]), 0.80, np.pi * 0.45),
            (DISH_C + np.array([0.0, -1.75, 0]), 0.80, np.pi * 0.50),
            (DISH_C + np.array([1.45, -1.05, 0]), 0.80, np.pi * 0.55),
            (DISH_C + np.array([-0.62, 0.52, 0]), 0.78, np.pi * 0.78),
            (DISH_C + np.array([0.62, 0.52, 0]), 0.78, np.pi * 0.22),
        ]
        sp_val = ValueTracker(0.08)
        bath_op = ValueTracker(0.75)

        def draw_batch_cones():
            ph = ph_t.get_value()
            g = VGroup()
            for i, (st, L, a) in enumerate(cone_specs):
                g.add(build_axon(st, L, a, bend=0.0, spread=sp_val.get_value(),
                                 phase=ph + i * 0.9, color=NERVE, width=4.0, cone_scale=1.10))
            g.layout_ok = True
            return g

        rng_b = np.random.default_rng(88)
        bath_coords = [
            DISH_C + (DISH_R * 0.88 * np.sqrt(rng_b.uniform(0, 1))) *
            np.array([np.cos(a), np.sin(a), 0])
            for a in rng_b.uniform(0, TAU, 40)
        ]
        wash_shift = ValueTracker(0.0)

        def draw_bath():
            sh = wash_shift.get_value()
            op = bath_op.get_value()
            g = VGroup()
            for p in bath_coords:
                np_p = p + RIGHT * sh
                if np.linalg.norm(np_p - DISH_C) < DISH_R - 0.12 and op > 0.02:
                    g.add(Dot(np_p, radius=0.044, color=SIGNAL).set_opacity(op))
            g.layout_ok = True
            return g

        batch_cones = always_redraw(draw_batch_cones)
        bath_grp = always_redraw(draw_bath)
        self.add(bath_grp, batch_cones)

        self.at("washing out")
        self.play(wash_shift.animate.set_value(3.8), bath_op.animate.set_value(0.0), run_time=1.3, rate_func=linear)
        self.remove(bath_grp)

        lbl_reopen = T("reopens", size=28, color=SLATE, weight=BOLD).move_to(DISH_C + UP * (DISH_R + 0.32))
        self.at("reopen fans")
        self.play(sp_val.animate.set_value(1.05), FadeIn(lbl_reopen), ph_t.animate.set_value(7.2), run_time=1.3)

        self.at("staying folded")
        lbl_dmg = T("damage?", size=28, color=SLATE, weight=BOLD).move_to(DISH_C + UP * (DISH_R + 0.32))
        self.play(sp_val.animate.set_value(0.08), swap(lbl_reopen, lbl_dmg, run_time=0.6), run_time=1.1)

        dt_l = max(0.2, self.t_of("recovery still") - self.elapsed() - 0.15)
        self.play(ph_t.animate.set_value(7.2 + dt_l * 1.4), run_time=dt_l, rate_func=linear)

        self.at("recovery still")
        lbl_rev = T("reversible harm?", size=28, color=SLATE, weight=BOLD).move_to(DISH_C + UP * (DISH_R + 0.32))
        self.play(
            sp_val.animate.set_value(1.05),
            swap(lbl_dmg, lbl_rev, run_time=0.6),
            ph_t.animate.set_value(11.8),
            run_time=1.6,
        )
        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        sc_tag = scope_tag("schematic", size=24, color=SLATE)
        dish_c = np.array([-3.75, -0.45, 0.0])
        dish = make_dish(dish_c, radius=1.85, stroke_color=SLATE, stroke_width=3.2)
        tc = dish_c + np.array([-0.82, 0, 0])
        sc = dish_c + np.array([0.85, 0, 0])
        tissue = make_tissue(tc, radius=0.32, seed=1)
        cloud = make_source_cloud(sc, radius=0.46, seed=2)

        ph_t = ValueTracker(0.0)

        def draw_mini():
            ph = ph_t.get_value()
            g = VGroup()
            for i, a in enumerate([-0.35, 0.0, 0.35]):
                st = tc + 0.24 * np.array([np.cos(a), np.sin(a), 0])
                g.add(build_axon(st, 0.85, a, bend=0.1 * np.sin(ph + i),
                                 spread=0.9, phase=ph + i, color=NERVE, width=2.8, cone_scale=0.55))
            g.layout_ok = True
            return g

        mini_ax = always_redraw(draw_mini)
        self.add(badge, sc_tag, dish, tissue, cloud, mini_ax)

        cx = 2.05
        # 1. Netrins (exact transcript word in words.json is "neutrons")
        band = RoundedRectangle(corner_radius=0.10, width=0.55, height=2.2,
                                stroke_color=SIGNAL, stroke_width=2.2,
                                fill_color=SIGNAL, fill_opacity=0.25).move_to([cx + 1.45, -0.25, 0])
        net_ax = build_axon(np.array([cx - 1.35, -0.25, 0]), 2.25, 0.0, bend=0.05,
                            spread=1.0, color=NERVE, width=4.4, cone_scale=1.1)
        net_lbl = T("netrins", size=30, color=TEXT, weight=BOLD).move_to([cx, 1.45, 0])
        net_dir = T("toward", size=26, color=ATTRACT, weight=BOLD).move_to([cx, -1.75, 0])
        g_net = VGroup(band, net_ax, net_lbl, net_dir)

        # 2. Semaphorins (exact transcript word in words.json is "semiforin")
        patch = Circle(radius=0.55, stroke_color=SIGNAL, stroke_width=2.2,
                       fill_color=SIGNAL, fill_opacity=0.28).move_to([cx + 0.85, -0.15, 0])
        sem_ax = build_axon(np.array([cx - 1.35, -0.35, 0]), 2.05, 0.15, bend=-0.95,
                            spread=0.95, color=NERVE, width=4.4, cone_scale=1.1)
        sem_lbl = T("semaphorins", size=30, color=TEXT, weight=BOLD).move_to([cx, 1.45, 0])
        sem_dir = T("away", size=26, color=REPEL, weight=BOLD).move_to([cx, -1.75, 0])
        g_sem = VGroup(patch, sem_ax, sem_lbl, sem_dir)

        # 3. Ephrins — ordered fibers along target strip with soft AMBER gradient
        strip = VGroup(*[
            Rectangle(width=0.38, height=2.2, stroke_width=0,
                      fill_color=SIGNAL, fill_opacity=0.08 + 0.065 * i)
            .move_to([cx - 0.55 + i * 0.38, -0.25, 0])
            for i in range(6)
        ])
        strip_border = Rectangle(width=2.28, height=2.2, stroke_color=SLATE, stroke_width=2.2, fill_opacity=0).move_to([cx + 0.40, -0.25, 0])
        fibers = VGroup(*[
            build_axon(np.array([cx - 1.85, -1.00 + i * 0.38, 0]), 1.35 + i * 0.34, 0.0,
                       bend=0.0, spread=0.72, color=NERVE, width=3.2, cone_scale=0.60)
            for i in range(5)
        ])
        eph_lbl = T("ephrins", size=30, color=TEXT, weight=BOLD).move_to([cx, 1.45, 0])
        g_eph = VGroup(strip, strip_border, fibers, eph_lbl)

        self.at("neutrons")
        self.play(FadeIn(g_net), ph_t.animate.set_value(2.0), run_time=0.7)

        self.at("semiforin")
        self.play(FadeOut(g_net, run_time=0.22))
        self.play(FadeIn(g_sem), ph_t.animate.set_value(4.0), run_time=0.6)

        self.at("ephrins")
        self.play(FadeOut(g_sem, run_time=0.22))
        self.play(FadeIn(g_eph), ph_t.animate.set_value(6.5), run_time=0.8)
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

        # Dish A at frame right with gently probing growth cone
        c_r = np.array([3.95, -0.15, 0.0])
        r_d = 1.92
        dish = make_dish(c_r, radius=r_d, stroke_color=SLATE, stroke_width=3.6)
        tc = c_r + np.array([0.38, 0, 0])
        sc = c_r + np.array([r_d - 0.50, 0, 0])
        tissue = make_tissue(tc, radius=0.28, seed=41)
        source = make_source_piece(sc, radius=0.26, color=SIGNAL)
        ang, lens, _, _ = compute_radial_lengths(22, 0.34, 1.32, seed=42, noise=0.06)
        axons = make_radial_group(tc, 0.24, ang, lens, color=NERVE, width=2.4, cone_scale=0.30)
        lbl_rep = T("possible repulsion", size=24, color=REPEL, weight=BOLD).move_to(c_r + DOWN * (r_d + 0.32))
        sc_tag = scope_tag("schematic", size=24, color=SLATE)
        dish_grp = VGroup(dish, axons, tissue, source, lbl_rep)

        self.play(ReplacementTransform(badge, lad), FadeIn(dish_grp), FadeIn(sc_tag), run_time=0.65)

        # Exact single-word cues from TASK.md
        r0 = lad.fill(0, RUNG_TITLES[0])
        r1 = lad.fill(1, RUNG_TITLES[1])
        r2 = lad.fill(2, RUNG_TITLES[2])
        r3 = lad.fill(3, RUNG_TITLES[3])

        self.at("axon")
        self.play(FadeIn(r0, shift=RIGHT * 0.12), run_time=0.55)
        self.at("assays")
        self.play(FadeIn(r1, shift=RIGHT * 0.12), run_time=0.55)
        self.at("growing")
        self.play(FadeIn(r2, shift=RIGHT * 0.12), run_time=0.55)
        self.at("tips")
        self.play(FadeIn(r3, shift=RIGHT * 0.12), run_time=0.55)
        self.finish()


class S14End(EndCard):
    LINE = "Axon guidance assays watch growing nerve tips to see which signals steer them."
