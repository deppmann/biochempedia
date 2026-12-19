"""
Compartmented Culture — Ladder film (16 scenes, ~183 s)

COLOUR MAP (one colour per concept, used consistently in every scene)
- TEAL        (#3FB8C0): nerve cells (cell bodies, axons, axon tips, branches)
- AMBER       (#F5A623): chemical / treatment / NGF (dots in liquid, vial)
- LIQUID_FILL (#2E5E82): culture liquid interior (pale blue on dark ground)
- LIQUID_EDGE (#67A8D4): liquid rim / wave surface
- VIOLET      (#A78BFA): leak-test dye (fluid barrier check only)
- WALL        (#7B8794): dish rim, divider wall, seal, lunchbox walls, target tissue block
- SURVIVE     (#4ADE80): green survival check marks
- RED         (#EF4444): warnings only ("Leak", "Control failed")
- GOLD        (#D4A843): level ladder current rung and level name
- TEXT        (#F0F2F5): primary labels, ladder rails/rungs, "Inferred signal" dashed arrow

WORLD
One schematic overhead round culture dish (divided by a vertical sealed wall into left
cell-body chamber and right axon chamber), paired with its side cutaway along the dish
floor showing narrow grooves beneath the seal. Reused and transformed from scene to scene.

SCENE-BY-SCENE MOTION (what changes and what it is computed from)
- s00_hook:        Seeded 2D Brownian random walk of amber dots across an undivided dish;
                   both ends receive dots; question-mark leaders appear on the question.
- s01_title:       Standard TitleCard (LESSON="Methods Library", TITLE="Compartmented Culture").
- s02_g7_divide:   Dish morphs to divided lunchbox with sloshing sinusoidal liquid waves and
                   trapped amber diffusion dots on one side, then back to divided round dish
                   with fluid exchanged on the right side only.
- s03_hs_seal:     Hex hops to High school; cell fades; cutaway zooms onto sealed wall and
                   narrow floor grooves; liquid waves oscillate; intact cell bodies appear
                   wider than the grooves on the left.
- s04_hs_axons:    Thin teal axons grow along parametric curves from left cell bodies under
                   the seal through floor grooves into right chamber; right fluid exchanges
                   with drifting amber dots while left stays clear.
- s05_hs_uses:     Main dish stays large; single illustration slot cycles: growing axon with
                   unnumbered length gauge -> vial releasing diffusing amber dots -> cut axon.
- s06_col_measure: Hex hops to College; amber dots relabeled NGF; target-tissue inset releases
                   diffusing amber NGF dots near axon tip; dish returns with green checks on
                   living cell bodies.
- s07_col_compare: Dish duplicates into matched side-by-side pair; only right chamber of dish 1
                   exchanges to diffusing amber NGF dots; dish 2 stays NGF-free.
- s08_col_predict: Holds both dishes with amber NGF drifting only around dish 1 axon tips;
                   highlights both NGF-free cell-body chambers; premise and question appear.
- s09_pause:       PredictPause holding both dishes, premise and question, with gentle amber
                   drift in dish 1 axon chamber only, and 4.5 s countdown ring.
- s10_col_answer:  Living survivors checked in dish 1 (mostly checked), dead cells faded in
                   dish 2; labels swap to "Many survive" / "Cells die"; white dashed arrow
                   "Inferred signal" draws from axon tips to cell bodies on last sentence.
- s11_grad_leak:   Hex hops to Graduate; cutaway zooms to seal; violet dye diffuses within
                   right chamber only (expected), then gap opens under wall and violet dye
                   actually diffuses through the gap into left chamber with red "Leak" warning.
- s12_grad_control:Sealed control dish receives amber NGF directly in left cell-body chamber;
                   cells get green checks ("Survive"), then fail state fades cells with red
                   "Control failed"; returns to axon-treated dish with dashed arrow + "?".
- s13_grad_enabled:Dish stays; single slot cycles: axon pruning (branch retracts), synapse
                   assembly (distant NGF triggers contacts on receiving branches), synapse
                   loss (active input brightens, inactive neighbor contact disappears).
- s14_close:       Corner badge expands into full HopLadder at left while dish shifts right
                   with continuous spanning nerve cell and drifting amber dots on one side;
                   each rung fills on its word cue.
- s15_end:         Standard EndCard with script.json endLine (no construct override).
"""
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ concept palette
TEAL_CELL = "#3FB8C0"     # nerve cells
AMBER = "#F5A623"         # chemical / treatment / NGF
LIQUID_FILL = "#2E5E82"   # culture liquid interior
LIQUID_EDGE = "#67A8D4"   # liquid rim / meniscus wave
VIOLET = "#A78BFA"        # leak-test dye
WALL = "#7B8794"          # dish rim, divider wall, seal, target tissue
WALL_DARK = "#3B4450"     # wall fill
SURVIVE = "#4ADE80"       # green survival check
WARN_RED = "#EF4444"      # warnings only ("Leak", "Control failed")
LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ level badge
def level_badge(level_index=0):
    """Mini hop ladder inside x [-6.3, -3.6], y [1.7, 3.5] with level name in GOLD size 32."""
    x_c = -5.92
    half = 0.22
    ys = [1.92, 2.34, 2.76, 3.18]
    rails = VGroup(
        Line([x_c - half, 1.80, 0], [x_c - half, 3.40, 0], color=TEXT, stroke_width=3.2),
        Line([x_c + half, 1.80, 0], [x_c + half, 3.40, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x_c - half, y, 0], [x_c + half, y, 0], color=TEXT, stroke_width=4.0)
        for y in ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold_rung = Line([x_c - half * 0.82, ys[level_index], 0],
                     [x_c + half * 0.82, ys[level_index], 0],
                     color=GOLD, stroke_width=5.0)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.36)
    hx.move_to([x_c, ys[level_index] + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    lab = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    lab.move_to([x_c + half + 0.20, 2.55, 0], aligned_edge=LEFT)
    if lab.get_right()[0] > -3.6:
        lab.scale((-3.6 - lab.get_left()[0]) / lab.width)

    g = VGroup(rails, rungs, gold_rung, hx, lab)
    g.rails, g.rungs, g.gold, g.hex, g.label = rails, rungs, gold_rung, hx, lab
    g.ys, g.x_c, g.half, g.level_index = ys, x_c, half, level_index
    return g


def hop_badge(scene, badge, new_idx, run_time=0.6):
    """Animate Hex hopping up one rung on the corner badge and swap its GOLD level name cleanly."""
    y_new = badge.ys[new_idx]
    old_lab = badge.label
    new_lab = T(LEVEL_NAMES[new_idx], size=32, color=GOLD, weight=BOLD)
    new_lab.move_to([badge.x_c + badge.half + 0.20, 2.55, 0], aligned_edge=LEFT)
    if new_lab.get_right()[0] > -3.6:
        new_lab.scale((-3.6 - new_lab.get_left()[0]) / new_lab.width)
    target_hex = np.array([badge.x_c, y_new + badge.hex.height / 2 + 0.03, 0])
    target_gold = np.array([badge.x_c, y_new, 0])
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to(target_gold),
        FadeOut(old_lab, run_time=run_time * 0.4),
        run_time=run_time * 0.6,
        rate_func=smooth,
    )
    badge.remove(old_lab)
    scene.remove(old_lab)
    badge.add(new_lab)
    badge.label = new_lab
    badge.level_index = new_idx
    scene.play(FadeIn(new_lab, run_time=run_time * 0.4), run_time=run_time * 0.4)
    scene.play(badge.animate.scale(1.10), rate_func=there_and_back, run_time=0.20)


# ------------------------------------------------------------------ physics / diffusion helpers
def make_brownian_dots(
    n,
    color=AMBER,
    radius=0.065,
    seed=7,
    bounds_fn=None,
    init_points=None,
    speed=0.45,
    opacity=0.95,
):
    """Create a VGroup of dots that perform a seeded 2D Brownian random walk inside bounds_fn.

    bounds_fn(p) -> (inside: bool, clamped_p: np.ndarray)
    """
    rng = np.random.default_rng(seed)
    dots = VGroup()
    pts = []
    for i in range(n):
        p = np.array([init_points[i][0], init_points[i][1], 0.0]) if init_points is not None else np.zeros(3)
        d = Dot(point=p, radius=radius, color=color, fill_opacity=opacity)
        d.layout_ok = True
        dots.add(d)
        pts.append(p)
    dots._rng = rng
    dots._speed = speed
    dots._bounds_fn = bounds_fn

    def _step(mob, dt):
        if dt <= 0:
            return
        step_sd = mob._speed * np.sqrt(min(dt, 0.05))
        for d in mob:
            dp = mob._rng.normal(0.0, step_sd, size=2)
            cand = d.get_center() + np.array([dp[0], dp[1], 0.0])
            if mob._bounds_fn is not None:
                _, clamped = mob._bounds_fn(cand)
                cand = clamped
            d.move_to(cand)

    dots.add_updater(_step)
    return dots


def disk_bounds(center, r):
    c = np.array([center[0], center[1], 0.0])
    def _fn(p):
        v = p - c
        dist = np.linalg.norm(v[:2])
        if dist <= r:
            return True, p
        return False, c + v * (r / max(dist, 1e-6)) * 0.96
    return _fn


def half_disk_bounds(center, r, side="right", wall_half=0.14):
    """Clamp dots to left or right semicircle of a divided circular dish."""
    c = np.array([center[0], center[1], 0.0])
    def _fn(p):
        x, y = p[0] - c[0], p[1] - c[1]
        if side == "right":
            x_min = wall_half + 0.08
            if x < x_min:
                x = x_min + 0.03
        else:
            x_max = -(wall_half + 0.08)
            if x > x_max:
                x = x_max - 0.03
        dist = np.hypot(x, y)
        if dist > r:
            scale = (r / max(dist, 1e-6)) * 0.96
            x *= scale
            y *= scale
        return False, np.array([c[0] + x, c[1] + y, 0.0])
    return _fn


def rect_bounds(x0, x1, y0, y1):
    def _fn(p):
        x = float(np.clip(p[0], x0, x1))
        y = float(np.clip(p[1], y0, y1))
        return (x == p[0] and y == p[1]), np.array([x, y, 0.0])
    return _fn


def sample_half_disk(n, center, r, side="right", wall_half=0.14, seed=11):
    rng = np.random.default_rng(seed)
    c = np.array(center)
    pts = []
    while len(pts) < n:
        x = rng.uniform(-r, r)
        y = rng.uniform(-r, r)
        if np.hypot(x, y) <= r:
            if side == "right" and x >= wall_half + 0.12:
                pts.append([c[0] + x, c[1] + y])
            elif side == "left" and x <= -(wall_half + 0.12):
                pts.append([c[0] + x, c[1] + y])
    return pts


def sample_disk(n, center, r, seed=7):
    rng = np.random.default_rng(seed)
    pts = []
    for _ in range(n):
        ang = rng.uniform(0, 2 * np.pi)
        rad = r * np.sqrt(rng.uniform(0.05, 0.92))
        pts.append([center[0] + rad * np.cos(ang), center[1] + rad * np.sin(ang)])
    return pts


def sample_rect(n, x0, x1, y0, y1, seed=13):
    rng = np.random.default_rng(seed)
    xs = rng.uniform(x0, x1, size=n)
    ys = rng.uniform(y0, y1, size=n)
    return list(zip(xs, ys))


def leak_cutaway_bounds(x_min, x_max, y_min, y_max, wall_x, wall_half, gap_top):
    """Dots can roam freely in the right chamber, and pass to the left only below gap_top."""
    def _fn(p):
        x = float(np.clip(p[0], x_min, x_max))
        y = float(np.clip(p[1], y_min, y_max))
        wl, wr = wall_x - wall_half, wall_x + wall_half
        # Inside wall x-band above the gap: push back to nearest side
        if wl < x < wr and y > gap_top:
            if p[0] >= wall_x:
                x = wr + 0.05
            else:
                x = wl - 0.05
        return False, np.array([x, y, 0.0])
    return _fn


# ------------------------------------------------------------------ biological & apparatus builders
def survival_check(pos, size=0.22, color=SURVIVE):
    """Simple crisp green check mark."""
    p = np.array([pos[0], pos[1], 0.0])
    a = p + np.array([-0.45 * size, 0.02 * size, 0.0])
    b = p + np.array([-0.10 * size, -0.35 * size, 0.0])
    c = p + np.array([0.48 * size, 0.38 * size, 0.0])
    ck = VMobject(color=color, stroke_width=4.5)
    ck.set_points_as_corners([a, b, c])
    ck.set_cap_style(CapStyleType.ROUND)
    ck.joint_type = LineJointType.ROUND
    ck.layout_ok = True
    return ck


def make_neuron_spanning(center, radius=2.3, y_off=0.0, body_r=0.34):
    """Single schematic teal neuron with cell body on the left and long axon spanning to the right."""
    c = np.array([center[0], center[1], 0.0])
    bx = c[0] - radius * 0.48
    by = c[1] + y_off
    body = Circle(radius=body_r, color=TEAL_CELL, stroke_width=4.0,
                  fill_color=TEAL_CELL, fill_opacity=0.88).move_to([bx, by, 0])
    # Short receiving dendrites on the left side of the cell body
    d1 = Line([bx - body_r * 0.85, by + body_r * 0.35, 0],
              [bx - body_r * 1.55, by + body_r * 0.82, 0], color=TEAL_CELL, stroke_width=3.2)
    d2 = Line([bx - body_r * 0.85, by - body_r * 0.35, 0],
              [bx - body_r * 1.55, by - body_r * 0.78, 0], color=TEAL_CELL, stroke_width=3.2)
    d3 = Line([bx - body_r * 0.98, by, 0],
              [bx - body_r * 1.65, by + 0.02, 0], color=TEAL_CELL, stroke_width=3.0)
    # Long axon reaching across to right side
    end_x = c[0] + radius * 0.62
    axon = CubicBezier(
        [bx + body_r * 0.92, by, 0],
        [c[0] - radius * 0.10, by + 0.18, 0],
        [c[0] + radius * 0.25, by - 0.18, 0],
        [end_x, by + 0.04, 0],
        color=TEAL_CELL, stroke_width=4.5,
    )
    # Small terminal fork at axon tip
    t1 = Line([end_x, by + 0.04, 0], [end_x + 0.32, by + 0.30, 0], color=TEAL_CELL, stroke_width=3.4)
    t2 = Line([end_x, by + 0.04, 0], [end_x + 0.35, by - 0.20, 0], color=TEAL_CELL, stroke_width=3.4)
    tip = Dot([end_x + 0.04, by + 0.04, 0], radius=0.06, color=TEAL_CELL)
    g = VGroup(d1, d2, d3, body, axon, t1, t2, tip)
    for m in g:
        m.layout_ok = True
    g.body = body
    g.axon = axon
    g.tips = VGroup(t1, t2, tip)
    return g


def make_cell_colony(center, radius=2.3, y_offsets=(-1.0, -0.35, 0.35, 1.0), body_r=0.22):
    """Row of schematic teal nerve cells in the left chamber, with axons extending right."""
    cells = VGroup()
    bodies = VGroup()
    axons = VGroup()
    c = np.array([center[0], center[1], 0.0])
    scale_x = radius / 2.3
    for idx, yo in enumerate(y_offsets):
        bx = c[0] - radius * 0.50 + (0.08 * scale_x if idx % 2 else -0.06 * scale_x)
        by = c[1] + yo * (radius / 2.3)
        body = Circle(radius=body_r, color=TEAL_CELL, stroke_width=3.5,
                      fill_color=TEAL_CELL, fill_opacity=0.88).move_to([bx, by, 0])
        dend = VGroup(
            Line([bx - body_r * 0.8, by + body_r * 0.3, 0], [bx - body_r * 1.4, by + body_r * 0.6, 0], color=TEAL_CELL, stroke_width=2.6),
            Line([bx - body_r * 0.8, by - body_r * 0.3, 0], [bx - body_r * 1.4, by - body_r * 0.6, 0], color=TEAL_CELL, stroke_width=2.6),
        )
        ex = c[0] + radius * 0.60 - 0.08 * scale_x * (idx % 2)
        ey = c[1] + yo * 0.82 * (radius / 2.3)
        axon = CubicBezier(
            [bx + body_r * 0.9, by, 0],
            [c[0] - radius * 0.12, by * 0.8 + ey * 0.2, 0],
            [c[0] + radius * 0.20, ey + 0.06 * (1 if idx % 2 else -1), 0],
            [ex, ey, 0],
            color=TEAL_CELL, stroke_width=3.6,
        )
        t1 = Line([ex, ey, 0], [ex + 0.20 * scale_x, ey + 0.16 * scale_x, 0], color=TEAL_CELL, stroke_width=2.8)
        t2 = Line([ex, ey, 0], [ex + 0.22 * scale_x, ey - 0.14 * scale_x, 0], color=TEAL_CELL, stroke_width=2.8)
        cell = VGroup(dend, body, axon, t1, t2)
        cell.body = body
        cell.axon_group = VGroup(axon, t1, t2)
        cell.tip_pos = np.array([ex + 0.10 * scale_x, ey, 0.0])
        for m in cell.family_members_with_points():
            m.layout_ok = True
        cells.add(cell)
        bodies.add(body)
        axons.add(cell.axon_group)
    cells.bodies = bodies
    cells.axons = axons
    return cells


def make_dish(center=(0.0, -0.15, 0.0), radius=2.35, divided=True, wall_half=0.12):
    """Overhead schematic culture dish with pale blue liquid and optional central sealed wall."""
    c = np.array([center[0], center[1], 0.0])
    liquid = Circle(radius=radius - 0.05, color=LIQUID_EDGE, stroke_width=0,
                    fill_color=LIQUID_FILL, fill_opacity=0.62).move_to(c)
    rim = Circle(radius=radius, color=WALL, stroke_width=6.0, fill_opacity=0.0).move_to(c)
    liquid.layout_ok = True
    rim.layout_ok = True
    g = VGroup(liquid, rim)
    g.liquid = liquid
    g.rim = rim
    if divided:
        wh = wall_half
        h = 2 * np.sqrt(max(radius**2 - wh**2, 0.01))
        wall = Rectangle(width=2 * wh, height=h - 0.04,
                         color=WALL, stroke_width=2.5,
                         fill_color=WALL_DARK, fill_opacity=1.0).move_to(c)
        wall.layout_ok = True
        g.add(wall)
        g.wall = wall
    return g


def wave_liquid_rect(x0, x1, y_bottom, y_top, amp=0.06, freq=2.6, speed=2.4, color=LIQUID_FILL, edge_color=LIQUID_EDGE, phase=0.0):
    """A rectangular liquid pool whose top meniscus is a live sinusoidal wave."""
    t_holder = [phase]

    def _build():
        xs = np.linspace(x0, x1, 28)
        ys = y_top + amp * np.sin(freq * (xs - x0) - speed * t_holder[0])
        pts = [[x0, y_bottom, 0]] + [[float(x), float(y), 0] for x, y in zip(xs, ys)] + [[x1, y_bottom, 0]]
        poly = Polygon(*pts, stroke_color=edge_color, stroke_width=2.5, fill_color=color, fill_opacity=0.60)
        poly.layout_ok = True
        return poly

    mob = _build()
    def _upd(m, dt):
        t_holder[0] += dt
        m.become(_build())
    mob.add_updater(_upd)
    return mob


def make_cutaway_base(center=(0.0, -0.35, 0.0), width=9.6, floor_y_rel=-1.45, wall_h=2.55, wall_w=0.9, gap_h=0.0):
    """Side cutaway of the dish floor, left/right outer walls, and central sealed divider wall."""
    c = np.array([center[0], center[1], 0.0])
    fy = c[1] + floor_y_rel
    lx, rx = c[0] - width / 2, c[0] + width / 2
    floor = Line([lx, fy, 0], [rx, fy, 0], color=WALL, stroke_width=7.0)
    left_w = Line([lx, fy, 0], [lx, fy + wall_h + 0.3, 0], color=WALL, stroke_width=7.0)
    right_w = Line([rx, fy, 0], [rx, fy + wall_h + 0.3, 0], color=WALL, stroke_width=7.0)
    wall = Rectangle(width=wall_w, height=wall_h - gap_h,
                     color=WALL, stroke_width=3.0,
                     fill_color=WALL_DARK, fill_opacity=1.0)
    wall.move_to([c[0], fy + gap_h + (wall_h - gap_h) / 2, 0])
    for m in (floor, left_w, right_w, wall):
        m.layout_ok = True
    # Narrow grooves drawn along the dish floor beneath the seal
    grooves = VGroup()
    for dy in (0.04, 0.14):
        ln = Line([c[0] - wall_w * 0.56, fy + dy, 0],
                  [c[0] + wall_w * 0.56, fy + dy, 0],
                  color=LIQUID_EDGE, stroke_width=2.0)
        ln.layout_ok = True
        grooves.add(ln)
    g = VGroup(floor, left_w, right_w, wall, grooves)
    g.floor_y = fy
    g.lx, g.rx = lx, rx
    g.wall = wall
    g.grooves = grooves
    g.wall_x = c[0]
    g.wall_w = wall_w
    g.wall_h = wall_h
    return g


# ------------------------------------------------------------------ shared scene builders
def build_paired_dishes():
    """Shared layout for s07_col_compare, s08_col_predict, s09_pause, s10_col_answer."""
    left_c = np.array([-3.0, -0.35, 0.0])
    right_c = np.array([3.0, -0.35, 0.0])
    r = 1.95
    d_left = make_dish(left_c, radius=r, divided=True, wall_half=0.10)
    d_right = make_dish(right_c, radius=r, divided=True, wall_half=0.10)
    c_left = make_cell_colony(left_c, radius=r, y_offsets=(-0.85, -0.28, 0.28, 0.85), body_r=0.19)
    c_right = make_cell_colony(right_c, radius=r, y_offsets=(-0.85, -0.28, 0.28, 0.85), body_r=0.19)
    ngf_pts = sample_half_disk(22, left_c, r - 0.18, side="right", wall_half=0.12, seed=42)
    ngf_dots = make_brownian_dots(
        len(ngf_pts), color=AMBER, radius=0.055, seed=43,
        bounds_fn=half_disk_bounds(left_c, r - 0.18, side="right", wall_half=0.12),
        init_points=ngf_pts, speed=0.38,
    )
    return d_left, d_right, c_left, c_right, ngf_dots, left_c, right_c, r


# ================================================================== SCENES
class S00Hook(SpokenScene):
    def construct(self):
        center = (0.0, -0.15, 0.0)
        r = 2.55
        dish = make_dish(center, radius=r, divided=False)
        neuron = make_neuron_spanning(center, radius=r, body_r=0.38)
        pts = sample_disk(26, center, r - 0.25, seed=7)
        dots = make_brownian_dots(
            len(pts), color=AMBER, radius=0.068, seed=8,
            bounds_fn=disk_bounds(center, r - 0.22),
            init_points=pts, speed=0.58,
        )
        tag = scope_tag("schematic")
        self.play(FadeIn(dish), FadeIn(neuron), run_time=0.7)
        self.add(dots, tag)

        # Cue: "stretch across"
        self.at("stretch across")
        self.play(neuron.axon.animate.set_stroke(width=6.0), rate_func=there_and_back, run_time=0.9)

        # Cue: "chemical reaches"
        self.at("chemical reaches")
        q_left_pt = neuron.body.get_top() + UP * 0.14
        q_right_pt = neuron.tips.get_top() + UP * 0.14
        l1_end = np.array([center[0] - r - 0.35, center[1] + r * 0.72, 0.0])
        l2_end = np.array([center[0] + r + 0.35, center[1] + r * 0.72, 0.0])
        l1 = Line(q_left_pt, l1_end, color=GOLD, stroke_width=3.5)
        l2 = Line(q_right_pt, l2_end, color=GOLD, stroke_width=3.5)
        q1 = T("?", size=48, color=GOLD, weight=BOLD).next_to(l1_end, UL, buff=0.14)
        q2 = T("?", size=48, color=GOLD, weight=BOLD).next_to(l2_end, UR, buff=0.14)
        self.play(Create(l1), FadeIn(q1), Create(l2), FadeIn(q2), run_time=0.7)

        # Cue: "just one part"
        self.at("just one part")
        lbl = T("One part only?", size=32, color=GOLD, weight=BOLD).move_to([0.0, 3.0, 0])
        self.play(FadeIn(lbl), run_time=0.6)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Compartmented Culture"


class S02G7Divide(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge, scope_tag("schematic"))

        center = np.array([0.0, -0.35, 0.0])
        r = 2.35
        lb_w, lb_h = 6.2, 3.6
        wh = 0.12

        dish = make_dish(center, radius=r, divided=True, wall_half=wh)
        neuron = make_neuron_spanning(center, radius=r, body_r=0.34)
        self.play(FadeIn(dish), FadeIn(neuron), run_time=0.7)

        # Cue: "divided lunchbox" — smooth superellipse morph (no diagonal twist, liquid stays inside rim)
        self.at("divided lunchbox")
        morph = ValueTracker(0.0)
        wave_t = [0.0]

        def _dims(m):
            rx = r + (lb_w / 2 - r) * m
            ry = r + (lb_h / 2 - r) * m
            p = 2.0 + 10.0 * m
            return rx, ry, p

        def _half_h_at_x(x_rel, rx, ry, p):
            val = max(0.0, 1.0 - min(1.0, abs(x_rel) / rx) ** p)
            return ry * (val ** (1.0 / p))

        def _make_rim(m):
            rx, ry, p = _dims(m)
            thetas = np.linspace(0, 2 * np.pi, 97, endpoint=True)
            pts = []
            for th in thetas:
                ct, st = np.cos(th), np.sin(th)
                x = center[0] + rx * np.sign(ct) * (abs(ct) ** (2.0 / p))
                y = center[1] + ry * np.sign(st) * (abs(st) ** (2.0 / p))
                pts.append([x, y, 0.0])
            rim = VMobject(color=WALL, stroke_width=6.0, fill_opacity=0.0)
            rim.set_points_as_corners(pts)
            rim.layout_ok = True
            return rim

        def _make_wall(m):
            rx, ry, p = _dims(m)
            half_h = _half_h_at_x(wh, rx, ry, p) - 0.02
            w = Rectangle(width=2 * wh, height=max(0.2, 2 * half_h),
                          color=WALL, stroke_width=2.5, fill_color=WALL_DARK, fill_opacity=1.0)
            w.move_to(center)
            w.layout_ok = True
            return w

        def _make_side_liquid(m, side="left", phase=0.0):
            rx, ry, p = _dims(m)
            pad = 0.04
            rx_in, ry_in = rx - pad, ry - pad
            x_inner = wh + 0.01
            x_outer = rx_in - 0.01
            # Full-circle liquid when m=0, sloshing lunchbox pool (top at +0.55) when m=1
            water_top_rel = ry_in * (1.0 - m) + 0.55 * m
            amp = 0.09 * m
            xs = np.linspace(x_inner, x_outer, 28)
            sign = -1.0 if side == "left" else 1.0
            top_pts = []
            bot_pts = []
            for xr in xs:
                hh = _half_h_at_x(xr, rx_in, ry_in, p)
                wy = water_top_rel + amp * np.sin(2.6 * (xr - x_inner) - 2.4 * wave_t[0] + phase)
                yt = min(hh, wy)
                yb = -hh
                if side == "left":
                    top_pts.append([center[0] + sign * xr, center[1] + yt, 0.0])
                    bot_pts.append([center[0] + sign * xr, center[1] + yb, 0.0])
                else:
                    top_pts.append([center[0] + sign * xr, center[1] + yt, 0.0])
                    bot_pts.append([center[0] + sign * xr, center[1] + yb, 0.0])
            # Walk top left->right, then bottom right->left so polygon never self-intersects
            if side == "left":
                pts = list(reversed(top_pts)) + bot_pts
            else:
                pts = top_pts + list(reversed(bot_pts))
            poly = Polygon(*pts, stroke_color=LIQUID_EDGE, stroke_width=2.5 * m,
                           fill_color=LIQUID_FILL, fill_opacity=0.61)
            poly.layout_ok = True
            return poly

        morph_liq_l = _make_side_liquid(0.0, "left", phase=0.0)
        morph_liq_r = _make_side_liquid(0.0, "right", phase=1.4)
        morph_wall = _make_wall(0.0)
        morph_rim = _make_rim(0.0)

        def _upd_liq_l(mob, dt):
            wave_t[0] += dt
            mob.become(_make_side_liquid(morph.get_value(), "left", phase=0.0))

        def _upd_liq_r(mob, dt):
            mob.become(_make_side_liquid(morph.get_value(), "right", phase=1.4))

        def _upd_wall(mob, dt):
            mob.become(_make_wall(morph.get_value()))

        def _upd_rim(mob, dt):
            mob.become(_make_rim(morph.get_value()))

        morph_liq_l.add_updater(_upd_liq_l)
        morph_liq_r.add_updater(_upd_liq_r)
        morph_wall.add_updater(_upd_wall)
        morph_rim.add_updater(_upd_rim)

        morph_liq_l.set_z_index(0)
        morph_liq_r.set_z_index(0)
        morph_wall.set_z_index(1)
        morph_rim.set_z_index(2)

        # Fade neuron out quickly, swap dish to morph container, then morph smoothly
        self.play(FadeOut(neuron), run_time=0.25)
        self.remove(dish)
        self.add(morph_liq_l, morph_liq_r, morph_wall, morph_rim)

        lb_pts = sample_rect(18, center[0] + 0.30, center[0] + lb_w/2 - 0.25,
                             center[1] - lb_h/2 + 0.25, center[1] + 0.35, seed=21)
        lb_dots = make_brownian_dots(
            len(lb_pts), color=AMBER, radius=0.068, seed=22,
            bounds_fn=rect_bounds(center[0] + 0.24, center[0] + lb_w/2 - 0.18,
                                  center[1] - lb_h/2 + 0.18, center[1] + 0.42),
            init_points=lb_pts, speed=0.55,
        )
        lb_dots.set_z_index(3)
        lb_lbl = T("Separate liquids", size=30, color=TEXT, weight=BOLD).move_to([0.0, 2.55, 0])
        self.play(morph.animate.set_value(1.0), run_time=0.85, rate_func=smooth)
        self.play(FadeIn(lb_dots), FadeIn(lb_lbl), run_time=0.45)

        # Cue: "one nerve cell" — morph back cleanly to round dish, then show spanning neuron
        self.at("one nerve cell")
        self.play(FadeOut(lb_dots), FadeOut(lb_lbl), run_time=0.25)
        self.play(morph.animate.set_value(0.0), run_time=0.85, rate_func=smooth)
        morph_liq_l.clear_updaters()
        morph_liq_r.clear_updaters()
        morph_wall.clear_updaters()
        morph_rim.clear_updaters()
        dish2 = make_dish(center, radius=r, divided=True, wall_half=wh)
        dish2.liquid.set_z_index(0)
        dish2.wall.set_z_index(1)
        dish2.rim.set_z_index(2)
        self.remove(morph_liq_l, morph_liq_r, morph_wall, morph_rim)
        self.add(dish2)
        neuron2 = make_neuron_spanning(center, radius=r, body_r=0.34)
        neuron2.set_z_index(2)
        self.play(FadeIn(neuron2), run_time=0.55)

        # Cue: "change the liquid" — exchange right liquid with amber dots
        self.at("change the liquid")
        pts_r = sample_half_disk(22, center, r - 0.20, side="right", wall_half=0.14, seed=25)
        dots_r = make_brownian_dots(
            len(pts_r), color=AMBER, radius=0.068, seed=26,
            bounds_fn=half_disk_bounds(center, r - 0.20, side="right", wall_half=0.14),
            init_points=pts_r, speed=0.52,
        )
        dots_r.set_z_index(3)
        lbl_one = T("Right side changed", size=30, color=AMBER, weight=BOLD).move_to([2.35, 2.35, 0])
        self.play(FadeIn(dots_r), FadeIn(lbl_one), run_time=0.8)
        self.finish()


class S03HsSeal(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # Start on Grade 7 so Hex hops up!
        self.add(badge, scope_tag("schematic"))

        center = np.array([0.0, -0.35, 0.0])
        r = 2.35
        dish = make_dish(center, radius=r, divided=True, wall_half=0.12)
        neuron = make_neuron_spanning(center, radius=r, body_r=0.34)
        self.add(dish, neuron)

        # Cue: "a wall seals" — Hex hops to High school, neuron fades, zoom to cutaway
        self.at("a wall seals")
        hop_badge(self, badge, 1, run_time=0.55)
        cut = make_cutaway_base(center=(0.0, -0.35, 0.0), width=9.6, floor_y_rel=-1.55, wall_h=2.55, wall_w=0.95)
        liq_l = wave_liquid_rect(cut.lx + 0.06, cut.wall_x - cut.wall_w/2 - 0.02,
                                 cut.floor_y + 0.04, cut.floor_y + 1.85, amp=0.10, speed=2.9, phase=0.0)
        liq_r = wave_liquid_rect(cut.wall_x + cut.wall_w/2 + 0.02, cut.rx - 0.06,
                                 cut.floor_y + 0.04, cut.floor_y + 1.85, amp=0.10, speed=2.9, phase=1.7)
        self.play(
            FadeOut(neuron),
            FadeOut(dish),
            FadeIn(cut), FadeIn(liq_l), FadeIn(liq_r),
            run_time=0.85,
        )

        # Cue: "called chambers"
        self.at("called chambers")
        ch_l = T("Chamber", size=30, color=TEXT, weight=BOLD).move_to([cut.lx + 2.1, cut.floor_y + 2.35, 0])
        ch_r = T("Chamber", size=30, color=TEXT, weight=BOLD).move_to([cut.rx - 2.1, cut.floor_y + 2.35, 0])
        self.play(FadeIn(ch_l), FadeIn(ch_r), run_time=0.6)

        # Cue: "grow nerve cells" — cell bodies appear in left chamber (clearly wider than floor grooves)
        self.at("grow nerve cells")
        cb1 = Circle(radius=0.36, color=TEAL_CELL, stroke_width=3.5, fill_color=TEAL_CELL, fill_opacity=0.92).move_to([cut.wall_x - 2.6, cut.floor_y + 0.42, 0])
        cb2 = Circle(radius=0.34, color=TEAL_CELL, stroke_width=3.5, fill_color=TEAL_CELL, fill_opacity=0.92).move_to([cut.wall_x - 1.5, cut.floor_y + 0.40, 0])
        cb1.layout_ok = True
        cb2.layout_ok = True
        self.play(FadeIn(cb1), FadeIn(cb2), run_time=0.7)

        # Cue: "narrow grooves" — emphasize distinct parallel grooves under wall (never amber/gold)
        self.at("narrow grooves")
        groove_band = VGroup()
        for dy in (0.06, 0.16, 0.26):
            ch = Rectangle(
                width=cut.wall_w + 0.08,
                height=0.045,
                stroke_color=LIQUID_EDGE,
                stroke_width=1.4,
                fill_color=LIQUID_FILL,
                fill_opacity=0.85,
            ).move_to([cut.wall_x, cut.floor_y + dy, 0])
            ch.layout_ok = True
            groove_band.add(ch)
        gr_lbl = T("Narrow grooves", size=28, color=LIQUID_EDGE, weight=BOLD).move_to([cut.wall_x, cut.floor_y - 0.55, 0])
        gr_arr = Arrow(gr_lbl.get_top() + UP * 0.04, [cut.wall_x, cut.floor_y + 0.02, 0],
                       color=LIQUID_EDGE, stroke_width=3.2, buff=0.02, max_tip_length_to_length_ratio=0.3)
        self.play(
            FadeOut(cut.grooves, run_time=0.25),
            FadeIn(groove_band),
            FadeIn(gr_lbl), Create(gr_arr),
            run_time=0.7,
        )

        # Cue: "cell bodies" — label cell bodies clearly wider than grooves
        self.at("cell bodies")
        cb_lbl = T("Cell bodies", size=30, color=TEAL_CELL, weight=BOLD).next_to(cb1, UP, buff=0.32)
        self.play(FadeIn(cb_lbl), run_time=0.6)
        self.finish()


class S04HsAxons(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge, scope_tag("schematic"))

        cut = make_cutaway_base(center=(0.0, -0.35, 0.0), width=9.6, floor_y_rel=-1.55, wall_h=2.55, wall_w=0.95)
        liq_l = wave_liquid_rect(cut.lx + 0.06, cut.wall_x - cut.wall_w/2 - 0.02,
                                 cut.floor_y + 0.04, cut.floor_y + 1.85, amp=0.10, speed=2.9, phase=0.2)
        liq_r = wave_liquid_rect(cut.wall_x + cut.wall_w/2 + 0.02, cut.rx - 0.06,
                                 cut.floor_y + 0.04, cut.floor_y + 1.85, amp=0.10, speed=2.9, phase=1.9)
        cb1 = Circle(radius=0.35, color=TEAL_CELL, stroke_width=3.5, fill_color=TEAL_CELL, fill_opacity=0.92).move_to([cut.wall_x - 2.4, cut.floor_y + 0.42, 0])
        cb2 = Circle(radius=0.33, color=TEAL_CELL, stroke_width=3.5, fill_color=TEAL_CELL, fill_opacity=0.92).move_to([cut.wall_x - 1.35, cut.floor_y + 0.40, 0])
        cb1.layout_ok = True
        cb2.layout_ok = True
        self.add(cut, liq_l, liq_r, cb1, cb2)

        # Axon paths along the dish floor beneath the seal into the right chamber
        ax1 = CubicBezier(
            [cb1.get_right()[0] - 0.04, cut.floor_y + 0.14, 0],
            [cut.wall_x - 0.9, cut.floor_y + 0.12, 0],
            [cut.wall_x + 0.9, cut.floor_y + 0.12, 0],
            [cut.wall_x + 3.25, cut.floor_y + 0.45, 0],
            color=TEAL_CELL, stroke_width=4.5,
        )
        ax2 = CubicBezier(
            [cb2.get_right()[0] - 0.04, cut.floor_y + 0.08, 0],
            [cut.wall_x - 0.6, cut.floor_y + 0.06, 0],
            [cut.wall_x + 0.6, cut.floor_y + 0.06, 0],
            [cut.wall_x + 2.75, cut.floor_y + 0.18, 0],
            color=TEAL_CELL, stroke_width=4.0,
        )
        ax1.layout_ok = True
        ax2.layout_ok = True

        # Cue: "called axons" — grow axons along the floor beneath the seal
        self.at("called axons")
        ax_lbl = T("Axons", size=30, color=TEAL_CELL, weight=BOLD).move_to([cut.wall_x + 2.35, cut.floor_y + 2.35, 0])
        self.play(Create(ax1), Create(ax2), FadeIn(ax_lbl), run_time=1.8)

        # Cue: "grow beneath" — label seal above the grooves
        self.at("grow beneath")
        seal_lbl = T("Sealed wall", size=28, color=TEXT, weight=BOLD).move_to([cut.wall_x, cut.floor_y + 2.85, 0])
        self.play(FadeIn(seal_lbl), run_time=0.6)

        # Cue: "change the liquid" — amber dots diffuse in right chamber only
        self.at("change the liquid")
        pts_r = sample_rect(22, cut.wall_x + cut.wall_w/2 + 0.25, cut.rx - 0.25,
                            cut.floor_y + 0.25, cut.floor_y + 1.65, seed=31)
        dots_r = make_brownian_dots(
            len(pts_r), color=AMBER, radius=0.065, seed=32,
            bounds_fn=rect_bounds(cut.wall_x + cut.wall_w/2 + 0.15, cut.rx - 0.18,
                                  cut.floor_y + 0.18, cut.floor_y + 1.72),
            init_points=pts_r, speed=0.52,
        )
        self.play(FadeIn(dots_r), run_time=0.7)
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge, scope_tag("schematic"))

        # Main dish carried on the left, slightly shifted to make room for one slot on the right
        center = np.array([-2.2, -0.35, 0.0])
        r = 2.10
        dish = make_dish(center, radius=r, divided=True, wall_half=0.11)
        cells = make_cell_colony(center, radius=r, y_offsets=(-0.80, -0.25, 0.30, 0.85), body_r=0.20)
        pts_r = sample_half_disk(18, center, r - 0.18, side="right", wall_half=0.13, seed=35)
        dots_r = make_brownian_dots(
            len(pts_r), color=AMBER, radius=0.058, seed=36,
            bounds_fn=half_disk_bounds(center, r - 0.18, side="right", wall_half=0.13),
            init_points=pts_r, speed=0.40,
        )
        self.add(dish, cells, dots_r)

        slot_c = np.array([3.55, -0.25, 0.0])

        # Slot 1: Cell biologist — growing teal axon beside unnumbered length gauge
        self.at("cell biologists")
        ruler = Line([slot_c[0] - 1.5, slot_c[1] - 0.45, 0], [slot_c[0] + 1.5, slot_c[1] - 0.45, 0], color=WALL, stroke_width=3.5)
        ticks = VGroup(*[Line([slot_c[0] - 1.5 + i * 0.6, slot_c[1] - 0.45, 0],
                              [slot_c[0] - 1.5 + i * 0.6, slot_c[1] - 0.65, 0], color=WALL, stroke_width=3.0) for i in range(6)])
        ax_grow = Line([slot_c[0] - 1.4, slot_c[1] + 0.05, 0], [slot_c[0] + 0.2, slot_c[1] + 0.05, 0], color=TEAL_CELL, stroke_width=6.0)
        cb_s1 = Circle(radius=0.22, color=TEAL_CELL, fill_color=TEAL_CELL, fill_opacity=0.92).move_to([slot_c[0] - 1.5, slot_c[1] + 0.05, 0])
        lbl1 = T("Cell biologist", size=30, color=TEXT, weight=BOLD).move_to([slot_c[0], slot_c[1] - 1.25, 0])
        s1_group = VGroup(ruler, ticks, cb_s1, ax_grow, lbl1)
        self.play(FadeIn(s1_group), run_time=0.4)
        self.play(ax_grow.animate.put_start_and_end_on([slot_c[0] - 1.4, slot_c[1] + 0.05, 0],
                                                       [slot_c[0] + 1.35, slot_c[1] + 0.05, 0]), run_time=1.3)

        # Slot 2: Pharmacologist — vial next to chamber with diffusing amber dots
        self.at("pharmacologists")
        vial_body = RoundedRectangle(corner_radius=0.10, width=0.80, height=1.25, color=WALL, stroke_width=3.5,
                                     fill_color=AMBER, fill_opacity=0.35).move_to([slot_c[0] - 0.85, slot_c[1] + 0.05, 0])
        vial_cap = Rectangle(width=0.52, height=0.22, color=WALL, fill_color=WALL, fill_opacity=1.0).next_to(vial_body, UP, buff=0.02)
        ch_box = RoundedRectangle(corner_radius=0.10, width=1.45, height=1.25, color=LIQUID_EDGE, stroke_width=3.0,
                                  fill_color=LIQUID_FILL, fill_opacity=0.55).move_to([slot_c[0] + 0.80, slot_c[1] + 0.05, 0])
        v_pts = sample_rect(12, slot_c[0] + 0.25, slot_c[0] + 1.35, slot_c[1] - 0.40, slot_c[1] + 0.50, seed=39)
        v_dots = make_brownian_dots(len(v_pts), color=AMBER, radius=0.058, seed=40,
                                    bounds_fn=rect_bounds(slot_c[0] + 0.20, slot_c[0] + 1.40,
                                                          slot_c[1] - 0.46, slot_c[1] + 0.56),
                                    init_points=v_pts, speed=0.45)
        lbl2 = T("Pharmacologist", size=30, color=TEXT, weight=BOLD).move_to([slot_c[0], slot_c[1] - 1.25, 0])
        s2_group = VGroup(vial_body, vial_cap, ch_box, lbl2)
        self.play(FadeOut(s1_group), run_time=0.22)
        self.play(FadeIn(s2_group), FadeIn(v_dots), run_time=0.35)

        # Slot 3: Injury researcher — dish with a cut teal axon
        self.at("injury researchers")
        mini_dish = Circle(radius=1.05, color=WALL, stroke_width=4.0, fill_color=LIQUID_FILL, fill_opacity=0.55).move_to([slot_c[0], slot_c[1] + 0.10, 0])
        cb_s3 = Circle(radius=0.19, color=TEAL_CELL, fill_color=TEAL_CELL, fill_opacity=0.92).move_to([slot_c[0] - 0.65, slot_c[1] + 0.10, 0])
        seg_l = Line([slot_c[0] - 0.48, slot_c[1] + 0.10, 0], [slot_c[0] - 0.02, slot_c[1] + 0.10, 0], color=TEAL_CELL, stroke_width=5.0)
        seg_r = Line([slot_c[0] + 0.18, slot_c[1] + 0.10, 0], [slot_c[0] + 0.72, slot_c[1] + 0.10, 0], color=TEAL_CELL, stroke_width=5.0)
        lbl3 = T("Injury researcher", size=30, color=TEXT, weight=BOLD).move_to([slot_c[0], slot_c[1] - 1.25, 0])
        s3_group = VGroup(mini_dish, cb_s3, seg_l, seg_r, lbl3)
        self.play(FadeOut(s2_group), FadeOut(v_dots), run_time=0.22)
        self.play(FadeIn(s3_group), run_time=0.35)
        self.play(seg_r.animate.shift(RIGHT * 0.16 + UP * 0.08), run_time=0.7)
        self.finish()


class S06ColMeasure(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Start on High school so Hex hops up!
        self.add(badge, scope_tag("schematic"))

        center = np.array([0.0, -0.35, 0.0])
        r = 2.25
        dish = make_dish(center, radius=r, divided=True, wall_half=0.11)
        cells = make_cell_colony(center, radius=r, y_offsets=(-0.90, -0.30, 0.30, 0.90), body_r=0.22)
        pts_r = sample_half_disk(22, center, r - 0.18, side="right", wall_half=0.13, seed=45)
        dots_r = make_brownian_dots(
            len(pts_r), color=AMBER, radius=0.062, seed=46,
            bounds_fn=half_disk_bounds(center, r - 0.18, side="right", wall_half=0.13),
            init_points=pts_r, speed=0.44,
        )
        self.add(dish, cells, dots_r)

        # Cue: "some developing nerve" — Hex hops to College
        self.at("some developing nerve")
        hop_badge(self, badge, 2, run_time=0.55)

        # Cue: "nerve growth factor" — relabel amber dots as NGF
        self.at("nerve growth factor")
        ngf_lbl = T("NGF", size=34, color=AMBER, weight=BOLD).move_to([center[0] + 1.25, center[1] + 2.45, 0])
        self.play(FadeIn(ngf_lbl), run_time=0.6)

        # Cue: "in the body" — small inset: target tissue releasing amber NGF near axon tip
        self.at("in the body")
        inset_bg = RoundedRectangle(corner_radius=0.16, width=4.95, height=2.55,
                                    color=WALL, stroke_width=3.0, fill_color=BG, fill_opacity=0.96).move_to([3.70, 1.50, 0])
        tissue = RoundedRectangle(corner_radius=0.10, width=1.15, height=1.20,
                                  color=WALL, stroke_width=3.0, fill_color=WALL_DARK, fill_opacity=1.0).move_to([4.85, 1.28, 0])
        t_lbl = T("Target tissue", size=24, color=TEXT, weight=BOLD).next_to(tissue, UP, buff=0.16)
        t_lbl.scale(min(1.0, 2.0 / t_lbl.width))
        t_lbl.shift(LEFT * 0.16)
        in_ax = Line([1.55, 1.28, 0], [4.15, 1.28, 0], color=TEAL_CELL, stroke_width=5.0)
        in_pts = sample_rect(10, 3.65, 4.25, 0.72, 1.82, seed=49)
        in_dots = make_brownian_dots(len(in_pts), color=AMBER, radius=0.055, seed=50,
                                     bounds_fn=rect_bounds(3.35, 4.22, 0.55, 1.95),
                                     init_points=in_pts, speed=0.42)
        inset_group = VGroup(inset_bg, tissue, t_lbl, in_ax)
        self.play(FadeOut(ngf_lbl), run_time=0.22)
        self.play(FadeIn(inset_group), FadeIn(in_dots), run_time=0.45)

        # Cue: "measure survival" — clear inset, mark representative living cell bodies with green checks
        self.at("measure survival")
        self.play(FadeOut(inset_group), FadeOut(in_dots), run_time=0.25)
        self.play(FadeIn(ngf_lbl), run_time=0.35)

        self.at("which cell bodies")
        checks = VGroup(*[survival_check(b.get_center() + np.array([0.28, 0.25, 0.0]), size=0.26) for b in cells.bodies])
        alive_lbl = T("Living cell bodies", size=30, color=SURVIVE, weight=BOLD).move_to([center[0] - 2.35, center[1] - 2.75, 0])
        self.play(LaggedStart(*[Create(ck) for ck in checks], lag_ratio=0.22), FadeIn(alive_lbl), run_time=1.3)
        self.finish()


class S07ColCompare(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge, scope_tag("schematic"))

        d_left, d_right, c_left, c_right, ngf_dots, left_c, right_c, r = build_paired_dishes()
        self.play(FadeIn(d_left), FadeIn(c_left), run_time=0.5)

        # Cue: "matching dishes" — duplicate side-by-side
        self.at("matching dishes")
        self.play(FadeIn(d_right), FadeIn(c_right), run_time=0.8)

        # Cue: "axon tips" — amber NGF added ONLY to right chamber of first dish
        self.at("axon tips")
        lbl_l = T("NGF at axon tips", size=30, color=AMBER, weight=BOLD).move_to([left_c[0], left_c[1] - r - 0.55, 0])
        self.play(FadeIn(ngf_dots), FadeIn(lbl_l), run_time=0.8)

        # Cue: "give none" — label second dish
        self.at("give none")
        lbl_r = T("No NGF", size=30, color=TEXT, weight=BOLD).move_to([right_c[0], right_c[1] - r - 0.55, 0])
        self.play(FadeIn(lbl_r), run_time=0.7)

        # Cue: "everything else"
        self.at("everything else")
        self.play(d_left.rim.animate.set_stroke(color=TEXT, width=7.0),
                  d_right.rim.animate.set_stroke(color=TEXT, width=7.0),
                  rate_func=there_and_back, run_time=0.9)
        self.finish()


class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge, scope_tag("schematic"))

        d_left, d_right, c_left, c_right, ngf_dots, left_c, right_c, r = build_paired_dishes()
        lbl_l = T("NGF at axon tips", size=30, color=AMBER, weight=BOLD).move_to([left_c[0], left_c[1] - r - 0.55, 0])
        lbl_r = T("No NGF", size=30, color=TEXT, weight=BOLD).move_to([right_c[0], right_c[1] - r - 0.55, 0])
        self.add(d_left, d_right, c_left, c_right, ngf_dots, lbl_l, lbl_r)

        # Cue: "neither dish" — briefly emphasize both cell body chambers (left halves)
        self.at("neither dish")
        hl_l = Arc(radius=r + 0.08, start_angle=PI/2, angle=PI, color=LIQUID_EDGE, stroke_width=6.0).move_arc_center_to(left_c)
        hl_r = Arc(radius=r + 0.08, start_angle=PI/2, angle=PI, color=LIQUID_EDGE, stroke_width=6.0).move_arc_center_to(right_c)
        hl_l.layout_ok = True
        hl_r.layout_ok = True
        self.play(Create(hl_l), Create(hl_r), run_time=0.8)

        # Cue: "if the axon" — premise above dishes
        self.at("if the axon")
        prem = T("If axon-treated cells survive...", size=30, color=TEXT, weight=BOLD).move_to([-0.5, 2.65, 0])
        self.play(FadeIn(prem), run_time=0.7)

        # Cue: "what must have" — question in gold
        self.at("what must have")
        quest = T("What reached the cell bodies?", size=32, color=GOLD, weight=BOLD).move_to([-0.5, 2.05, 0])
        self.play(FadeIn(quest), run_time=0.7)
        self.finish()


class S09Pause(PredictPause):
    QUESTION = "What reached the cell bodies?"
    SECONDS = 4.5
    CARD = {"y": 2.05, "size": 32}

    def backdrop(self):
        d_left, d_right, c_left, c_right, ngf_dots, left_c, right_c, r = build_paired_dishes()
        lbl_l = T("NGF at axon tips", size=30, color=AMBER, weight=BOLD).move_to([left_c[0], left_c[1] - r - 0.55, 0])
        lbl_r = T("No NGF", size=30, color=TEXT, weight=BOLD).move_to([right_c[0], right_c[1] - r - 0.55, 0])
        prem = T("If axon-treated cells survive...", size=30, color=TEXT, weight=BOLD).move_to([-0.5, 2.65, 0])
        tag = T("schematic", 24, GREY).move_to([-5.6, -3.32, 0])
        return VGroup(d_left, d_right, c_left, c_right, ngf_dots, lbl_l, lbl_r, prem, tag)


class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge, scope_tag("schematic"))

        d_left, d_right, c_left, c_right, ngf_dots, left_c, right_c, r = build_paired_dishes()
        lbl_l = T("NGF at axon tips", size=30, color=AMBER, weight=BOLD).move_to([left_c[0], left_c[1] - r - 0.55, 0])
        lbl_r = T("No NGF", size=30, color=TEXT, weight=BOLD).move_to([right_c[0], right_c[1] - r - 0.55, 0])
        self.add(d_left, d_right, c_left, c_right, ngf_dots, lbl_l, lbl_r)

        # Cue: "a signal from"
        self.at("a signal from")
        top_lbl = T("A signal from axon tips", size=32, color=GOLD, weight=BOLD).move_to([0.9, 2.40, 0])
        self.play(FadeIn(top_lbl), run_time=0.6)

        # Cue: "many cells do" — mostly (3 of 4) checked in dish 1; label swaps to "Many survive"
        self.at("many cells do")
        checks = VGroup(*[survival_check(c_left.bodies[i].get_center() + RIGHT * 0.34, size=0.22) for i in (0, 1, 3)])
        dead_one = c_left[2]
        new_lbl_l = T("Many survive", size=30, color=SURVIVE, weight=BOLD).move_to(lbl_l.get_center())
        self.play(
            LaggedStart(*[Create(ck) for ck in checks], lag_ratio=0.18),
            dead_one.animate.set_opacity(0.28),
            swap(lbl_l, new_lbl_l, run_time=0.6),
            run_time=1.0,
        )

        # Cue: "with no" — cells fade in dish 2; label swaps to "Cells die"
        self.at("with no")
        new_lbl_r = T("Cells die", size=30, color=TEXT, weight=BOLD).move_to(lbl_r.get_center())
        self.play(
            c_right.animate.set_opacity(0.22),
            swap(lbl_r, new_lbl_r, run_time=0.6),
            run_time=0.9,
        )

        # Cue: "if the liquid" — white dashed arrow "Inferred signal" along a LIVING cell's axon (index 1)
        self.at("if the liquid")
        living_axon = c_left[1].axon_group[0]
        pts_along = [living_axon.point_from_proportion(t) + DOWN * 0.13 for t in np.linspace(0.95, 0.10, 20)]
        dashed_path = VMobject()
        dashed_path.set_points_smoothly(pts_along)
        dashed_arr = DashedVMobject(dashed_path, num_dashes=9, dashed_ratio=0.55, color=TEXT)
        dashed_arr.set_stroke(color=TEXT, width=4.0)
        tip_pos = pts_along[-1]
        tip_dir = pts_along[-1] - pts_along[-2]
        tip_angle = np.arctan2(tip_dir[1], tip_dir[0])
        dashed_tip = Triangle(color=TEXT, fill_color=TEXT, fill_opacity=1.0).scale(0.11)
        dashed_tip.rotate(tip_angle - PI / 2).move_to(tip_pos)
        dashed_arr.layout_ok = True
        dashed_tip.layout_ok = True
        sig_lbl = T("Inferred signal", size=28, color=TEXT, weight=BOLD).move_to([left_c[0] + 0.55, 2.15, 0])
        self.play(FadeOut(top_lbl, run_time=0.25), run_time=0.25)
        self.play(Create(dashed_arr), FadeIn(dashed_tip), FadeIn(sig_lbl), run_time=0.9)
        self.finish()


class S11GradLeak(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Start on College so Hex hops up!
        self.add(badge, scope_tag("schematic"))

        cut = make_cutaway_base(center=(0.0, -0.35, 0.0), width=9.6, floor_y_rel=-1.55, wall_h=2.55, wall_w=0.95)
        liq_l = wave_liquid_rect(cut.lx + 0.06, cut.wall_x - cut.wall_w/2 - 0.02,
                                 cut.floor_y + 0.04, cut.floor_y + 1.85, amp=0.10, speed=2.9, phase=0.0)
        liq_r = wave_liquid_rect(cut.wall_x + cut.wall_w/2 + 0.02, cut.rx - 0.06,
                                 cut.floor_y + 0.04, cut.floor_y + 1.85, amp=0.10, speed=2.9, phase=1.5)
        self.add(cut, liq_l, liq_r)

        # Cue: "but could the" — Hex hops to Graduate
        self.at("but could the")
        hop_badge(self, badge, 3, run_time=0.55)

        # Cue: "detectable dye" — violet dye enters right chamber and spreads inside right only
        self.at("detectable dye")
        pts_v = sample_rect(26, cut.wall_x + cut.wall_w/2 + 0.35, cut.rx - 0.45,
                            cut.floor_y + 0.45, cut.floor_y + 1.55, seed=61)
        dye_dots = make_brownian_dots(
            len(pts_v), color=VIOLET, radius=0.070, seed=62,
            bounds_fn=rect_bounds(cut.wall_x + cut.wall_w/2 + 0.14, cut.rx - 0.18,
                                  cut.floor_y + 0.18, cut.floor_y + 1.72),
            init_points=pts_v, speed=0.65,
        )
        dye_lbl = T("Leak-test dye", size=30, color=VIOLET, weight=BOLD).move_to([cut.rx - 2.1, cut.floor_y + 2.45, 0])
        self.play(FadeIn(dye_dots), FadeIn(dye_lbl), run_time=0.7)

        # Cue: "should stay" — confirm barrier intact
        self.at("should stay")
        ok_lbl = T("Stays in right chamber", size=28, color=TEXT, weight=BOLD).move_to([0.9, 2.35, 0])
        self.play(FadeIn(ok_lbl), run_time=0.6)

        # Cue: "dye across" — clear old label first, then open fluid-filled gap and let violet dye cross!
        self.at("dye across")
        gap_h = 0.52
        self.play(FadeOut(ok_lbl), FadeOut(cut.grooves), run_time=0.28)
        gap_liq = Rectangle(
            width=cut.wall_w + 0.08,
            height=gap_h + 0.01,
            stroke_width=0,
            fill_color=LIQUID_FILL,
            fill_opacity=0.60,
        ).move_to([cut.wall_x, cut.floor_y + 0.04 + (gap_h - 0.04) / 2, 0])
        gap_liq.layout_ok = True
        gap_liq.set_z_index(0)
        liq_l.set_z_index(0)
        liq_r.set_z_index(0)

        broken_wall = Rectangle(width=cut.wall_w, height=cut.wall_h - gap_h,
                                color=WALL, stroke_width=3.0, fill_color=WALL_DARK, fill_opacity=1.0)
        broken_wall.move_to([cut.wall_x, cut.floor_y + gap_h + (cut.wall_h - gap_h) / 2, 0])
        broken_wall.layout_ok = True
        broken_wall.set_z_index(2)

        # Switch bounds so violet dots genuinely cross through the bottom gap into left chamber
        dye_dots.set_z_index(1)
        dye_dots._bounds_fn = leak_cutaway_bounds(
            cut.lx + 0.20, cut.rx - 0.20,
            cut.floor_y + 0.16, cut.floor_y + 1.72,
            cut.wall_x, cut.wall_w / 2, cut.floor_y + gap_h - 0.06,
        )
        # Also nudge a subset of dots through the gap quickly with real drift into left side
        leak_pts = sample_rect(12, cut.wall_x - 2.4, cut.wall_x + 0.1,
                               cut.floor_y + 0.18, cut.floor_y + 0.55, seed=65)
        leak_extra = make_brownian_dots(
            len(leak_pts), color=VIOLET, radius=0.070, seed=66,
            bounds_fn=rect_bounds(cut.lx + 0.25, cut.wall_x - cut.wall_w/2 - 0.10,
                                  cut.floor_y + 0.18, cut.floor_y + 1.65),
            init_points=leak_pts, speed=0.85,
        )
        leak_extra.set_z_index(1)
        warn = T("Leak", size=38, color=WARN_RED, weight=BOLD).move_to([cut.wall_x, cut.floor_y - 0.55, 0])
        self.add(gap_liq)
        self.play(
            ReplacementTransform(cut.wall, broken_wall),
            FadeIn(leak_extra),
            FadeIn(warn),
            run_time=0.8,
        )
        self.finish()


class S12GradControl(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge, scope_tag("schematic"))

        center = np.array([0.0, -0.35, 0.0])
        r = 2.25
        dish = make_dish(center, radius=r, divided=True, wall_half=0.11)
        cells = make_cell_colony(center, radius=r, y_offsets=(-0.88, -0.29, 0.29, 0.88), body_r=0.21)
        self.add(dish, cells)

        # Cue: "give ngf directly" — amber NGF in LEFT (cell-body) chamber
        self.at("give ngf directly")
        pts_l = sample_half_disk(22, center, r - 0.18, side="left", wall_half=0.13, seed=71)
        ngf_left = make_brownian_dots(
            len(pts_l), color=AMBER, radius=0.060, seed=72,
            bounds_fn=half_disk_bounds(center, r - 0.18, side="left", wall_half=0.13),
            init_points=pts_l, speed=0.45,
        )
        lbl_ctrl = T("Direct NGF control", size=30, color=AMBER, weight=BOLD).move_to([center[0], center[1] - r - 0.55, 0])
        self.play(FadeIn(ngf_left), FadeIn(lbl_ctrl), run_time=0.8)

        # Cue: "those cells should" — green survival checks appear
        self.at("those cells should")
        checks = VGroup(*[survival_check(b.get_center() + np.array([0.26, 0.24, 0.0]), size=0.23) for b in cells.bodies])
        surv_lbl = T("Survive", size=32, color=SURVIVE, weight=BOLD).move_to([center[0] + 4.25, center[1] - 0.05, 0])
        self.play(LaggedStart(*[Create(ck) for ck in checks], lag_ratio=0.15), FadeIn(surv_lbl), run_time=0.9)

        # Cue: "control fails" — failure state: fade cells, red "Control failed"
        self.at("control fails")
        fail_lbl = T("Control failed", size=34, color=WARN_RED, weight=BOLD).move_to([center[0] + 4.35, center[1] - 0.05, 0])
        self.play(
            FadeOut(checks),
            cells.animate.set_opacity(0.24),
            swap(surv_lbl, fail_lbl, run_time=0.6),
            run_time=0.9,
        )

        # Cue: "survival alone" — restore axon-treated dish with white dashed arrow + "?"
        self.at("survival alone")
        pts_r = sample_half_disk(22, center, r - 0.18, side="right", wall_half=0.13, seed=75)
        ngf_right = make_brownian_dots(
            len(pts_r), color=AMBER, radius=0.060, seed=76,
            bounds_fn=half_disk_bounds(center, r - 0.18, side="right", wall_half=0.13),
            init_points=pts_r, speed=0.45,
        )
        new_lbl = T("NGF at axon tips", size=30, color=AMBER, weight=BOLD).move_to(lbl_ctrl.get_center())
        arr_start = np.array([center[0] + r * 0.55, center[1] + 0.08, 0.0])
        arr_end = np.array([center[0] - r * 0.42, center[1] + 0.08, 0.0])
        dashed_arr = DashedLine(arr_start, arr_end, color=TEXT, stroke_width=4.0, dash_length=0.14)
        dashed_tip = Triangle(color=TEXT, fill_color=TEXT, fill_opacity=1.0).scale(0.13).rotate(PI / 2).move_to(arr_end)
        dashed_arr.layout_ok = True
        dashed_tip.layout_ok = True
        sig_lbl = T("Inferred signal", size=28, color=TEXT, weight=BOLD).next_to(dish, UP, buff=0.18)
        q_mark = T("?", size=38, color=GOLD, weight=BOLD).next_to(sig_lbl, RIGHT, buff=0.18)
        self.play(
            FadeOut(ngf_left), FadeOut(fail_lbl),
            cells.animate.set_opacity(1.0),
            FadeIn(ngf_right),
            swap(lbl_ctrl, new_lbl, run_time=0.6),
            Create(dashed_arr), FadeIn(dashed_tip), FadeIn(q_mark), FadeIn(sig_lbl),
            run_time=1.0,
        )
        self.finish()


class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge, scope_tag("schematic"))

        center = np.array([-2.2, -0.35, 0.0])
        r = 2.05
        dish = make_dish(center, radius=r, divided=True, wall_half=0.11)
        cells = make_cell_colony(center, radius=r, y_offsets=(-0.78, -0.25, 0.28, 0.80), body_r=0.20)
        pts_r = sample_half_disk(18, center, r - 0.18, side="right", wall_half=0.13, seed=81)
        dots_r = make_brownian_dots(
            len(pts_r), color=AMBER, radius=0.056, seed=82,
            bounds_fn=half_disk_bounds(center, r - 0.18, side="right", wall_half=0.13),
            init_points=pts_r, speed=0.40,
        )
        self.add(dish, cells, dots_r)

        slot_c = np.array([3.45, -0.25, 0.0])

        # Slot 1: Axon pruning — one teal branch retracts while rest stays intact
        self.at("axon pruning")
        trunk = Line([slot_c[0] - 1.35, slot_c[1] + 0.05, 0], [slot_c[0] + 1.25, slot_c[1] + 0.05, 0], color=TEAL_CELL, stroke_width=5.0)
        b_keep = Line([slot_c[0] - 0.15, slot_c[1] + 0.05, 0], [slot_c[0] + 0.85, slot_c[1] + 0.72, 0], color=TEAL_CELL, stroke_width=4.5)
        b_prune = Line([slot_c[0] - 0.15, slot_c[1] + 0.05, 0], [slot_c[0] + 0.85, slot_c[1] - 0.62, 0], color=TEAL_CELL, stroke_width=4.5)
        cb_p = Circle(radius=0.20, color=TEAL_CELL, fill_color=TEAL_CELL, fill_opacity=0.92).move_to([slot_c[0] - 1.45, slot_c[1] + 0.05, 0])
        lbl1 = T("Axon pruning", size=30, color=TEXT, weight=BOLD).move_to([slot_c[0], slot_c[1] - 1.25, 0])
        s1 = VGroup(trunk, b_keep, b_prune, cb_p, lbl1)
        self.play(FadeIn(s1), run_time=0.4)
        self.play(b_prune.animate.put_start_and_end_on([slot_c[0] - 0.15, slot_c[1] + 0.05, 0],
                                                       [slot_c[0] - 0.05, slot_c[1] - 0.02, 0]),
                  run_time=1.0)

        # Slot 2: Synapse assembly — distant NGF outside axon tips, contacts appear on receiving branches
        self.at("synapse assembly")
        cb_s2 = Circle(radius=0.20, color=TEAL_CELL, fill_color=TEAL_CELL, fill_opacity=0.92).move_to([slot_c[0] - 0.55, slot_c[1] + 0.10, 0])
        dend_u = Line([slot_c[0] - 0.72, slot_c[1] + 0.22, 0], [slot_c[0] - 1.45, slot_c[1] + 0.62, 0], color=TEAL_CELL, stroke_width=3.8)
        dend_d = Line([slot_c[0] - 0.72, slot_c[1] - 0.02, 0], [slot_c[0] - 1.45, slot_c[1] - 0.42, 0], color=TEAL_CELL, stroke_width=3.8)
        ax_s2 = Line([slot_c[0] - 0.35, slot_c[1] + 0.10, 0], [slot_c[0] + 1.05, slot_c[1] + 0.10, 0], color=TEAL_CELL, stroke_width=4.2)
        c_pts = sample_rect(8, slot_c[0] + 0.85, slot_c[0] + 1.55, slot_c[1] - 0.35, slot_c[1] + 0.55, seed=85)
        c_dots = make_brownian_dots(len(c_pts), color=AMBER, radius=0.055, seed=86,
                                    bounds_fn=rect_bounds(slot_c[0] + 0.78, slot_c[0] + 1.62, slot_c[1] - 0.42, slot_c[1] + 0.62),
                                    init_points=c_pts, speed=0.40)
        syn1 = Dot([slot_c[0] - 1.25, slot_c[1] + 0.50, 0], radius=0.09, color=TEXT)
        syn2 = Dot([slot_c[0] - 1.25, slot_c[1] - 0.30, 0], radius=0.09, color=TEXT)
        lbl2 = T("Synapse assembly", size=30, color=TEXT, weight=BOLD).move_to([slot_c[0], slot_c[1] - 1.25, 0])
        s2 = VGroup(cb_s2, dend_u, dend_d, ax_s2, lbl2)
        self.play(FadeOut(s1), run_time=0.22)
        self.play(FadeIn(s2), FadeIn(c_dots), run_time=0.35)
        self.play(FadeIn(syn1), FadeIn(syn2), run_time=0.6)

        # Slot 3: Synapse loss — two nerve endings on one muscle cell; active brightens, inactive contact disappears
        self.at("synapse loss")
        muscle = RoundedRectangle(corner_radius=0.14, width=2.8, height=0.65,
                                  color=WALL, stroke_width=3.0, fill_color=WALL_DARK, fill_opacity=0.95).move_to([slot_c[0], slot_c[1] - 0.35, 0])
        a_l = Line([slot_c[0] - 0.65, slot_c[1] + 0.78, 0], [slot_c[0] - 0.65, slot_c[1] + 0.02, 0], color=TEAL_CELL, stroke_width=4.2)
        a_r = Line([slot_c[0] + 0.65, slot_c[1] + 0.78, 0], [slot_c[0] + 0.65, slot_c[1] + 0.02, 0], color=TEAL_CELL, stroke_width=4.2)
        ct_l = Dot([slot_c[0] - 0.65, slot_c[1] - 0.02, 0], radius=0.11, color=TEAL_CELL)
        ct_r = Dot([slot_c[0] + 0.65, slot_c[1] - 0.02, 0], radius=0.11, color=TEAL_CELL)
        act_lbl = T("Active input", size=24, color=GOLD, weight=BOLD).next_to(a_l, UP, buff=0.12)
        lbl3 = T("Synapse loss", size=30, color=TEXT, weight=BOLD).move_to([slot_c[0], slot_c[1] - 1.25, 0])
        s3 = VGroup(muscle, a_l, a_r, ct_l, ct_r, lbl3)
        self.play(FadeOut(s2), FadeOut(c_dots), FadeOut(syn1), FadeOut(syn2), run_time=0.22)
        self.play(FadeIn(s3), run_time=0.35)
        self.play(a_l.animate.set_stroke(color=GOLD, width=6.5), ct_l.animate.set_color(GOLD), FadeIn(act_lbl), run_time=0.45)
        self.play(FadeOut(ct_r), run_time=0.55)
        self.finish()


class S14Close(SpokenScene):
    def construct(self):
        self.add(scope_tag("schematic"))

        # Full closing HopLadder on the left
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.6, y_bottom=-2.45, spacing=1.42, text_w=5.2, hex_h=0.72,
                        level_size=22, title_size=26, note_size=22)

        center = np.array([3.1, -0.25, 0.0])
        r = 2.15
        dish = make_dish(center, radius=r, divided=True, wall_half=0.11)
        neuron = make_neuron_spanning(center, radius=r, body_r=0.31)
        pts_r = sample_half_disk(22, center, r - 0.18, side="right", wall_half=0.13, seed=91)
        dots_r = make_brownian_dots(
            len(pts_r), color=AMBER, radius=0.062, seed=92,
            bounds_fn=half_disk_bounds(center, r - 0.18, side="right", wall_half=0.13),
            init_points=pts_r, speed=0.45,
        )
        self.add(lad, dish, neuron, dots_r)

        # Cues specified in TASK.md (single-word cues, first occurrence in scene)
        self.at("compartmented")
        self.play(FadeIn(lad.fill(0, "Separate the liquids")), run_time=0.5)

        self.at("lets")
        self.play(FadeIn(lad.fill(1, "Keep the cell connected")), run_time=0.5)

        self.at("one")
        self.play(FadeIn(lad.fill(2, "Measure distant effects")), run_time=0.45)

        self.at("of")
        self.play(FadeIn(lad.fill(3, "Check isolation and cell survival")), run_time=0.55)
        self.finish()


class S15End(EndCard):
    LINE = "Compartmented culture lets scientists treat\none part of a nerve cell and see what happens."
