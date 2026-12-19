"""
Cell Adhesion, Migration, and Mechanics Assays (STEMhop Ladder Film)

COLOUR MAP (one colour per concept for the entire film):
- TEAL (#3FB8C0)      : living cells
- SUB_COL (#94A3B8)   : substrate, gel grid, tissue strips, internal cables (pale slate gray)
- AMBER (#F59E0B)     : adhesion links, focal adhesion pads, cell-cell contact glow
- BEAD_COL (#FFFFFF)  : gel beads and dashed bead-displacement arrows
- DYE_COL (#B07CFF)   : membrane dye (violet, cell outer rim only)
- TRACK_COL (#5EC8FF) : dashed position-history lines (sky blue)
- FORCE_COL (#FF6B6B) : solid estimated traction force/stress arrows (coral; College readout onward)
- MINT (#3DD6A0)      : check marks only
- LEVEL_COL (#D4A843) : GOLD, level badge current rung and level name text (house colour)
- DISH_FILL (#16202C) : dark-slate dish interior

WORLD:
One dark-slate dish divided into three wells/lanes (stick / pull / travel) that carries across
scenes: zooming into the clumping lane, panning to the travel lane, panning to the beaded-gel
crawling lane, shrinking aside for uses/enabled icons, and returning as the single cycling station
beside the full HopLadder at the close.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
- s00_g7_hook      : Frozen snapshot border clears; three wells animate in sequence — 3 cells drift
                     together with AMBER contact glow, 1 cell flattens and bends elastic grid inward
                     (Gaussian pad pull), 1 cell glides leaving dashed SKY position-history path.
- s02_g7_analogy   : Three-well dish widens into 3-lane test track; left lane runs seeded clumping
                     sim with live counter of cells in clumps; center lane bends beaded elastic grid;
                     right lane cell crosses start line with live stopwatch and growing SKY trail.
- s03_hs_stick     : Seeded reaggregation sim splits a cluster and drifts cells back into clumps
                     with live clump counter; zoom ring builds 4-block AMBER-to-GRAY anchor chain;
                     matched untreated vs link-blocked wells run the same sim (lower attraction).
- s04_hs_travel    : VIOLET dye drop transfers rim colour onto left-side TEAL cells; cells crawl
                     along computed trajectories carrying only VIOLET rims; frame ticks and dashed
                     SKY position-history trails grow behind them.
- s05_hs_pull      : Single crawling cell driven by continuous cycle tracker t: leading edge extends,
                     front AMBER pads grow, internal GRAY cable shortens, rear pads fade/release,
                     beaded gel grid deforms via Gaussian traction field with dashed WHITE shifts.
- s06_hs_uses      : Dish shifts left; three small labeled schematic objects pop in per clause
                     (filter dish with crossing cells, tissue slice with SKY tracks, mesh scaffold
                     with AMBER-anchored cells) and clear in turn.
- s07_col_readout  : Beaded-gel cell lifts off so grid relaxes; hollow vs filled WHITE beads show
                     computed shifts; solid CORAL traction arrows appear under pad locations; then
                     cell returns with stopwatch, dashed SKY trail, and speed formula.
- s08_col_predict  : Beaded-gel cell stays active while front and rear AMBER pads widen and brighten
                     under tighter grip; high-contrast question card enters on right.
- s09_pause        : PredictPause (4.5 s): beaded-gel cell front edge gently ripples and beads drift
                     slightly with elastic grid; both AMBER pads stay visible; question card holds.
- s10_col_answer   : Tight-grip cell's rear AMBER pads linger while front reaches, causing visible
                     tail lag; matched normal-grip vs tight-grip cells race for the same stopwatch
                     interval with computed shorter dashed SKY trail for tight grip.
- s11_grad_rescue  : Three side-by-side wells (untreated, link blocked, rescue) run seeded clumping
                     sims; blocked cells dim with 'damage?' chip; AMBER linker drops into rescue
                     chains and cells re-clump with MINT check; small 'cause unclear' outcome panel.
- s12_grad_limits  : Three sequential limit views over matching schematic pictures: clump zoom ring
                     with '?' ('force per contact?'), beaded gel with CORAL arrows ('estimate from
                     model'), and VIOLET-rimmed cells on SKY track with '?' ('what they become?').
- s13_grad_graft   : Cells lift out of one GRAY tissue strip and transplant into another; three
                     strips run in turn (dashed in solid, solid in dashed, solid in solid with SKY
                     track and MINT check), then stall outcomes show cell role vs tissue role.
- s14_grad_enabled : Dish dims softly left; three small schematic objects pop in per clause (4-block
                     AMBER anchoring chain, curved GRAY tissue arc with sideways SKY tracks, cell on
                     beaded gel with rearward sliding GRAY cable and CORAL arrows).
- s15_close        : Corner badge morphs into full HopLadder at frame left (here=3); four rungs fill
                     on cues; right dish cycles through stick, pull, travel, and MINT check control.
"""

from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ film palette
CELL_COL = TEAL            # #3FB8C0 living cells
SUB_COL = "#94A3B8"        # pale slate gray substrate / gel / tissue / cables
GRID_COL = "#64748B"       # slightly softer dish/grid stroke
DISH_FILL = "#1E2D3D"      # dark-slate dish interior (clear contrast vs BG)
DISH_STROKE = "#7A8CA0"    # dish border
AMBER = "#F59E0B"          # adhesion links, pads, contact glow
BEAD_COL = WHITE           # gel beads and dashed displacement arrows
DYE_COL = "#B07CFF"        # violet membrane dye ONLY
TRACK_COL = "#5EC8FF"      # dashed sky-blue position-history line
FORCE_COL = "#FF6B6B"      # coral solid arrows for estimated force/stress ONLY
MINT = "#3DD6A0"           # check marks ONLY

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ level badge
def level_badge(level_idx):
    """Mini HopLadder badge inside x: -6.3..-3.6, y: 1.7..3.5.

    Returns a VGroup with attributes:
      .rung_y(i), .stand(i), .hex, .gold, .label, .ladder, .level_idx
    and method .hop_to(scene, new_idx, run_time=0.6).
    """
    x = -5.92
    half = 0.19
    y_bot = 2.02
    spacing = 0.36
    top_y = y_bot + 3 * spacing

    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, top_y + 0.30, 0],
             color=TEXT, stroke_width=3)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=4)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line([x - half * 0.85, y_bot + level_idx * spacing, 0],
                [x + half * 0.85, y_bot + level_idx * spacing, 0],
                color=GOLD, stroke_width=5)
    gold.layout_ok = True

    hx = hex_mascot(0.34)
    hx.move_to([x, y_bot + level_idx * spacing + hx.height / 2 + 0.02, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_idx], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.22, (y_bot + top_y) / 2, 0], aligned_edge=LEFT)

    ladder = VGroup(rails, rungs, gold, hx)
    g = VGroup(ladder, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = label
    g.ladder = ladder
    g.x = x
    g.y_bot = y_bot
    g.spacing = spacing
    g.level_idx = level_idx

    def _rung_y(i):
        return y_bot + i * spacing

    def _stand(i):
        return np.array([x, _rung_y(i) + hx.height / 2 + 0.02, 0.0])

    g.rung_y = _rung_y
    g.stand = _stand

    def _hop_to(scene, new_idx, run_time=0.6):
        up = new_idx > g.level_idx
        g.level_idx = new_idx
        new_lab = T(LEVEL_NAMES[new_idx], size=32, color=GOLD, weight=BOLD)
        new_lab.move_to([x + half + 0.22, (y_bot + top_y) / 2, 0], aligned_edge=LEFT)
        scene.play(
            hx.animate(path_arc=(-1.0 if up else 1.0)).move_to(_stand(new_idx)),
            gold.animate.move_to([x, _rung_y(new_idx), 0]),
            swap(g.label, new_lab, run_time=run_time),
            run_time=run_time,
        )
        g.remove(g.label)
        g.label = new_lab
        g.add(new_lab)
        # Single brief settle scale on the badge
        scene.play(g.animate.scale(1.18, about_point=g.get_left()), rate_func=there_and_back, run_time=0.28)

    g.hop_to = _hop_to
    return g


# ------------------------------------------------------------------ shared drawing primitives
def make_dish(center=(0, -0.3, 0), w=11.6, h=4.3, n_wells=3, stroke=DISH_STROKE, fill=DISH_FILL, sw=3.5):
    """Dark-slate rectangular dish divided into n_wells adjacent compartments."""
    c = np.array(center, dtype=float)
    outer = RoundedRectangle(corner_radius=0.24, width=w, height=h,
                             stroke_color=stroke, stroke_width=sw,
                             fill_color=fill, fill_opacity=0.95).move_to(c)
    g = VGroup(outer)
    dividers = VGroup()
    if n_wells > 1:
        for i in range(1, n_wells):
            x = c[0] - w / 2 + i * w / n_wells
            d = Line([x, c[1] - h / 2 + 0.14, 0], [x, c[1] + h / 2 - 0.14, 0],
                     color=stroke, stroke_width=2.5)
            dividers.add(d)
    g.add(dividers)
    g.outer = outer
    g.dividers = dividers
    g.well_w = w / n_wells
    g.well_h = h
    g.well_centers = [np.array([c[0] - w / 2 + (i + 0.5) * w / n_wells, c[1], 0.0]) for i in range(n_wells)]
    return g


def make_cell(center=(0, 0, 0), rx=0.34, ry=None, color=CELL_COL, dye=False, dashed=False,
              fill_opacity=0.88, stroke_width=2.5, angle=0.0):
    """Simple schematic living cell (ellipse, optional violet dye rim, optional dashed mutant outline)."""
    ry = rx * 0.86 if ry is None else ry
    c = np.array(center, dtype=float)
    stroke_col = DYE_COL if dye else color
    sw = 5.0 if dye else stroke_width
    body = Ellipse(width=2 * rx, height=2 * ry,
                   fill_color=color, fill_opacity=fill_opacity,
                   stroke_color=stroke_col, stroke_width=sw)
    if dashed:
        body = DashedVMobject(
            Ellipse(width=2 * rx, height=2 * ry, stroke_color=stroke_col, stroke_width=sw),
            num_dashes=14, dashed_ratio=0.58
        )
        fill_inner = Ellipse(width=2 * rx * 0.94, height=2 * ry * 0.94,
                             fill_color=color, fill_opacity=fill_opacity, stroke_width=0)
        g = VGroup(fill_inner, body)
        g.move_to(c)
        if angle:
            g.rotate(angle)
        g.body = fill_inner
        g.outline = body
        return g
    body.move_to(c)
    if angle:
        body.rotate(angle)
    return body


def make_flat_cell_points(cx, cy, half_l=1.35, height=0.68, ext=0.0, lag=0.0, ripple=0.0):
    """Return smooth closed curve control points for a flattened crawling cell side profile."""
    left_x = cx - half_l - lag
    right_x = cx + half_l + ext
    base_y = cy
    pts = [
        [left_x, base_y + 0.04, 0],
        [left_x + 0.12, base_y + height * 0.30, 0],
        [cx - 0.55 - 0.35 * lag, base_y + height * 0.72, 0],
        [cx - 0.05, base_y + height * 1.00, 0],
        [cx + 0.45 + 0.25 * ext, base_y + height * 0.78, 0],
        [right_x - 0.35, base_y + height * (0.28 + 0.05 * ripple), 0],
        [right_x, base_y + 0.06 + 0.04 * ripple, 0],
        [right_x - 0.06, base_y, 0],
        [left_x + 0.06, base_y, 0],
    ]
    return [np.array(p, dtype=float) for p in pts]


def make_crawling_cell_body(cx, cy, half_l=1.35, height=0.68, ext=0.0, lag=0.0, ripple=0.0,
                            color=CELL_COL, fill_opacity=0.88, stroke_width=3.0):
    """Smooth closed crawling cell body sitting flush on surface y = cy."""
    pts = make_flat_cell_points(cx, cy, half_l, height, ext, lag, ripple)
    poly = VMobject(fill_color=color, fill_opacity=fill_opacity,
                    stroke_color=color, stroke_width=stroke_width)
    poly.set_points_smoothly(pts + [pts[0]])
    return poly


def make_check(center=(0, 0, 0), size=0.45, color=MINT, stroke_width=6):
    """Crisp MINT check mark."""
    c = np.array(center, dtype=float)
    p1 = c + np.array([-0.42, 0.0, 0]) * size
    p2 = c + np.array([-0.12, -0.32, 0]) * size
    p3 = c + np.array([0.45, 0.36, 0]) * size
    m = VMobject(stroke_color=color, stroke_width=stroke_width, fill_opacity=0)
    m.set_points_as_corners([p1, p2, p3])
    m.set_cap_style(CapStyleType.ROUND)
    m.joint_type = LineJointType.ROUND
    return m


def make_stopwatch(center=(0, 0, 0), radius=0.38, angle_tracker=None, color=TEXT):
    """Simple schematic stopwatch icon; optionally driven by a ValueTracker (in radians, clockwise)."""
    c = np.array(center, dtype=float)
    ring = Circle(radius=radius, stroke_color=color, stroke_width=3, fill_color=DISH_FILL, fill_opacity=0.9).move_to(c)
    crown = Line(c + UP * radius, c + UP * (radius + 0.14), stroke_color=color, stroke_width=3.5)
    cap = Line(c + UP * (radius + 0.14) + LEFT * 0.12, c + UP * (radius + 0.14) + RIGHT * 0.12,
               stroke_color=color, stroke_width=3.5)
    ticks = VGroup(*[
        Line(c + (radius * 0.78) * np.array([np.sin(a), np.cos(a), 0]),
             c + (radius * 0.94) * np.array([np.sin(a), np.cos(a), 0]),
             stroke_color=color, stroke_width=2)
        for a in np.linspace(0, TAU, 8, endpoint=False)
    ])
    if angle_tracker is None:
        hand = Line(c, c + UP * (radius * 0.65), stroke_color=TRACK_COL, stroke_width=3.5)
    else:
        hand = always_redraw(lambda: Line(
            c,
            c + (radius * 0.66) * np.array([np.sin(angle_tracker.get_value()), np.cos(angle_tracker.get_value()), 0]),
            stroke_color=TRACK_COL, stroke_width=3.5,
        ))
    pin = Dot(c, radius=0.045, color=color)
    g = VGroup(crown, cap, ring, ticks, hand, pin)
    return g


def elastic_disp(x, y, pads, strength=0.22, sigma=0.72):
    """Computed Gaussian elastic displacement toward center between focal adhesion pads.

    pads: list of (px, py, dir_x, weight) where dir_x is +1 (pulled right) or -1 (pulled left).
    """
    dx, dy = 0.0, 0.0
    for px, py, dir_x, w in pads:
        if w <= 0:
            continue
        r2 = (x - px) ** 2 + (y - py) ** 2
        g = np.exp(-r2 / (2.0 * sigma * sigma))
        dx += dir_x * w * strength * g
        # Subtle upward/inward surface dip right under active pad
        dy += -0.18 * w * strength * g * np.exp(-abs(y - py) / 0.5)
    return dx, dy


def build_gel_group(x0, x1, y0, y1, nx=9, ny=4, pads=(), strength=0.24, sigma=0.72,
                    show_beads=True, bead_seed=7, bead_n=14, bead_r=0.06, line_sw=2.0):
    """Build deformed elastic gel grid and optional WHITE embedded beads.

    Returns (VGroup(lines, beads), bead_rest_pts, bead_cur_pts).
    """
    xs = np.linspace(x0, x1, nx)
    ys = np.linspace(y0, y1, ny)
    lines = VGroup()

    # Horizontal grid lines
    for y in ys:
        sample_x = np.linspace(x0, x1, 25)
        pts = []
        for x in sample_x:
            dx, dy = elastic_disp(x, y, pads, strength, sigma)
            pts.append([x + dx, y + dy, 0.0])
        m = VMobject(stroke_color=GRID_COL, stroke_width=line_sw, fill_opacity=0)
        m.set_points_as_corners(pts)
        lines.add(m)

    # Vertical grid lines
    for x in xs:
        sample_y = np.linspace(y0, y1, 13)
        pts = []
        for y in sample_y:
            dx, dy = elastic_disp(x, y, pads, strength, sigma)
            pts.append([x + dx, y + dy, 0.0])
        m = VMobject(stroke_color=GRID_COL, stroke_width=line_sw, fill_opacity=0)
        m.set_points_as_corners(pts)
        lines.add(m)

    beads = VGroup()
    rest_pts, cur_pts = [], []
    if show_beads:
        rng = np.random.default_rng(bead_seed)
        bx = rng.uniform(x0 + 0.25, x1 - 0.25, size=bead_n)
        by = rng.uniform(y0 + 0.16, y1 - 0.14, size=bead_n)
        for x, y in zip(bx, by):
            dx, dy = elastic_disp(x, y, pads, strength, sigma)
            rest_pts.append(np.array([x, y, 0.0]))
            cur_pts.append(np.array([x + dx, y + dy, 0.0]))
            beads.add(Dot([x + dx, y + dy, 0.0], radius=bead_r, color=BEAD_COL))

    g = VGroup(lines, beads)
    g.lines = lines
    g.beads = beads
    return g, rest_pts, cur_pts


def make_anchor_chain(center=(0, 0, 0), scale=1.0, blocked=False, labels=False):
    """Four-block geometric anchoring chain (NO molecular structures):
    neighbor AMBER receptor -> focal AMBER receptor -> unlabeled linker block -> GRAY cable line.
    """
    c = np.array(center, dtype=float)
    bh = 0.34 * scale
    bw = 0.62 * scale
    gap = 0.10 * scale
    linker_op = 0.18 if blocked else 0.92
    linker_fill = 0.06 if blocked else 0.65

    b1 = RoundedRectangle(corner_radius=0.06 * scale, width=bw, height=bh,
                          stroke_color=AMBER, stroke_width=2.5,
                          fill_color=AMBER, fill_opacity=0.72)
    b2 = RoundedRectangle(corner_radius=0.06 * scale, width=bw, height=bh,
                          stroke_color=AMBER, stroke_width=2.5,
                          fill_color=AMBER, fill_opacity=0.72)
    b3 = RoundedRectangle(corner_radius=0.06 * scale, width=bw * 0.85, height=bh,
                          stroke_color=AMBER, stroke_width=2.5, stroke_opacity=linker_op,
                          fill_color=AMBER, fill_opacity=linker_fill)
    cable = Line(ORIGIN, RIGHT * 1.15 * scale, stroke_color=SUB_COL, stroke_width=6 * scale)
    cable.set_cap_style(CapStyleType.ROUND)

    # Position chain horizontally left-to-right
    b1.move_to(c + LEFT * (1.25 * scale))
    b2.next_to(b1, RIGHT, buff=gap * 0.5)
    b3.next_to(b2, RIGHT, buff=gap)
    cable.next_to(b3, RIGHT, buff=gap * 0.8)

    g = VGroup(b1, b2, b3, cable)
    g.b_neighbor = b1
    g.b_receptor = b2
    g.b_linker = b3
    g.cable = cable

    if labels:
        l_rec = T("receptor", size=24, color=AMBER).next_to(b2, UP, buff=0.44)
        l_cab = T("cable", size=24, color=TEXT).next_to(cable, UP, buff=0.44)
        g.add(l_rec, l_cab)
        g.l_rec = l_rec
        g.l_cab = l_cab
    return g


def compute_clump_traj(n_cells=12, n_steps=40, seed=11, half_w=1.35, half_h=1.25,
                       attract=0.075, clump_dist=0.58):
    """Deterministic seeded simulation of cell reaggregation inside a rectangular well.

    Returns (positions[step, cell, 2], in_clump_count[step]).
    """
    rng = np.random.default_rng(seed)
    # Start dispersed on a jittered grid so cells never overlap at t=0
    cols = int(np.ceil(np.sqrt(n_cells * half_w / half_h)))
    rows = int(np.ceil(n_cells / cols))
    xs = np.linspace(-half_w * 0.78, half_w * 0.78, cols)
    ys = np.linspace(-half_h * 0.72, half_h * 0.72, rows)
    pts = []
    for y in ys:
        for x in xs:
            if len(pts) < n_cells:
                pts.append([x + rng.uniform(-0.12, 0.12), y + rng.uniform(-0.10, 0.10)])
    pos = np.array(pts, dtype=float)

    # Assign 3 local cluster centers when attract > 0, or weak/scattered drift when blocked
    centers = rng.uniform([-half_w * 0.55, -half_h * 0.48], [half_w * 0.55, half_h * 0.48], size=(3, 2))
    assign = np.arange(n_cells) % 3
    if attract < 0.03:
        # Link blocked: only a couple pairs happen to touch
        assign = np.arange(n_cells) % n_cells

    hist = np.zeros((n_steps, n_cells, 2))
    counts = np.zeros(n_steps, dtype=int)
    min_sep = 0.42
    for s in range(n_steps):
        hist[s] = pos.copy()
        # Count cells that have at least one neighbor within clump_dist
        in_c = 0
        for i in range(n_cells):
            d = np.linalg.norm(pos - pos[i], axis=1)
            d[i] = 999.0
            if np.min(d) < clump_dist:
                in_c += 1
        counts[s] = in_c

        # Step simulation: attraction toward assigned cluster center + gentle random walk + soft repulsion
        new_pos = pos.copy()
        for i in range(n_cells):
            if attract >= 0.03:
                target = centers[assign[i]]
                new_pos[i] += (target - pos[i]) * attract
            else:
                # Weak blocked attraction: only first 3 cells lightly attract
                if i < 3:
                    target = centers[0]
                    new_pos[i] += (target - pos[i]) * attract
            new_pos[i] += rng.normal(0, 0.018, size=2)

        # Pairwise separation so circles touch cleanly without overlapping
        for i in range(n_cells):
            for j in range(i + 1, n_cells):
                vec = new_pos[j] - new_pos[i]
                dist = np.linalg.norm(vec)
                if 1e-6 < dist < min_sep:
                    push = (min_sep - dist) * 0.48 * (vec / dist)
                    new_pos[i] -= push
                    new_pos[j] += push

        new_pos[:, 0] = np.clip(new_pos[:, 0], -half_w * 0.85, half_w * 0.85)
        new_pos[:, 1] = np.clip(new_pos[:, 1], -half_h * 0.80, half_h * 0.80)
        pos = new_pos
    return hist, counts


def interp_pos(hist, frac):
    f = float(np.clip(frac, 0.0, 1.0)) * (len(hist) - 1)
    i0 = int(np.floor(f))
    i1 = min(i0 + 1, len(hist) - 1)
    alpha = f - i0
    return hist[i0] * (1.0 - alpha) + hist[i1] * alpha


def interp_count(counts, frac):
    f = float(np.clip(frac, 0.0, 1.0)) * (len(counts) - 1)
    return int(counts[int(round(f))])


def build_clump_well_updater(center, hist, counts, tracker, cell_r=0.20, amber_glow=True):
    """Return always_redraw VGroup of TEAL cells that move along hist with AMBER rims when touching."""
    c = np.array(center, dtype=float)

    def _mk():
        pts = interp_pos(hist, tracker.get_value())
        g = VGroup()
        # First draw amber contact rings for close pairs
        if amber_glow:
            for i in range(len(pts)):
                for j in range(i + 1, len(pts)):
                    if np.linalg.norm(pts[j] - pts[i]) < 0.56:
                        mid = (pts[i] + pts[j]) / 2
                        glow = Dot(c + [mid[0], mid[1], 0], radius=cell_r * 0.58,
                                   color=AMBER, fill_opacity=0.65, stroke_width=0)
                        g.add(glow)
        for p in pts:
            d = Dot(c + [p[0], p[1], 0], radius=cell_r,
                    color=CELL_COL, fill_opacity=0.92, stroke_color=CELL_COL, stroke_width=2)
            g.add(d)
        return g

    return always_redraw(_mk)


def dashed_path(pts, color=TRACK_COL, width=3.5, dash_length=0.14):
    """Dashed polyline through 3D points."""
    if len(pts) < 2:
        return VMobject()
    m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
    m.set_points_as_corners(pts)
    return DashedVMobject(m, num_dashes=max(4, int(len(pts) * 0.85)), dashed_ratio=0.55)


def live_dashed_track(path_fn, tracker, color=TRACK_COL, width=3.5, n_max=36):
    """Dashed SKY line drawn from t=0 up to tracker value (0..1)."""
    def _mk():
        t = float(np.clip(tracker.get_value(), 0.0, 1.0))
        if t < 0.03:
            return VMobject()
        n = max(2, int(n_max * t))
        ts = np.linspace(0.0, t, n)
        pts = [path_fn(u) for u in ts]
        m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
        m.set_points_as_corners(pts)
        num_d = max(2, int(14 * t))
        return DashedVMobject(m, num_dashes=num_d, dashed_ratio=0.55)
    return always_redraw(_mk)


# ------------------------------------------------------------------ scenes
class S00G7Hook(SpokenScene):
    """Hook scene (no level badge per TASK.md override). Frozen snapshot -> wells come alive."""

    def construct(self):
        dish = make_dish(center=(0, -0.25, 0), w=11.8, h=4.6, n_wells=3)
        wc = dish.well_centers

        # Snapshot thin border frame around the whole dish
        snap_border = SurroundingRectangle(dish, color=TEXT, stroke_width=3.5, buff=0.16, corner_radius=0.28)
        snap_border.layout_ok = True

        # Well 0: 3 TEAL cells (will drift together & touch with AMBER contact glow)
        t_stick = ValueTracker(0.0)
        p0_start = [np.array([-0.85, 0.45, 0]), np.array([0.85, 0.35, 0]), np.array([0.0, -0.82, 0])]
        p0_end = [np.array([-0.26, 0.14, 0]), np.array([0.26, 0.14, 0]), np.array([0.0, -0.28, 0])]

        def _stick_well():
            u = float(np.clip(t_stick.get_value(), 0.0, 1.0))
            g = VGroup()
            # subtle pale gray grid behind well
            for gx in np.linspace(-1.55, 1.55, 5):
                g.add(Line(wc[0] + [gx, -1.75, 0], wc[0] + [gx, 1.45, 0], stroke_color=GRID_COL, stroke_width=1.3, stroke_opacity=0.5))
            for gy in np.linspace(-1.75, 1.45, 5):
                g.add(Line(wc[0] + [-1.55, gy, 0], wc[0] + [1.55, gy, 0], stroke_color=GRID_COL, stroke_width=1.3, stroke_opacity=0.5))
            cur = [p0_start[i] * (1 - u) + p0_end[i] * u for i in range(3)]
            if u > 0.65:
                op = min(1.0, (u - 0.65) / 0.35) * 0.78
                g.add(Dot(wc[0] + [0, 0, 0], radius=0.52, color=AMBER, fill_opacity=op, stroke_width=0))
            for p in cur:
                g.add(make_cell(wc[0] + p, rx=0.30, color=CELL_COL))
            return g

        stick_live = always_redraw(_stick_well)

        # Well 1: 1 TEAL cell flattens and bends pale GRAY grid inward (NO force arrows)
        t_pull = ValueTracker(0.0)

        def _pull_well():
            u = float(np.clip(t_pull.get_value(), 0.0, 1.0))
            pads = [
                (wc[1][0] - 0.75, wc[1][1] - 0.15, +1.0, u),
                (wc[1][0] + 0.75, wc[1][1] - 0.15, -1.0, u),
            ]
            gel, _, _ = build_gel_group(wc[1][0] - 1.55, wc[1][0] + 1.55,
                                        wc[1][1] - 1.65, wc[1][1] - 0.15,
                                        nx=7, ny=4, pads=pads, strength=0.36, sigma=0.62,
                                        show_beads=False, line_sw=1.9)
            body = make_crawling_cell_body(wc[1][0], wc[1][1] - 0.14,
                                           half_l=0.65 + 0.42 * u, height=0.88 - 0.32 * u,
                                           ext=0.08 * u, lag=0.0, color=CELL_COL)
            return VGroup(gel, body)

        pull_live = always_redraw(_pull_well)

        # Well 2: 1 TEAL cell glides across leaving thin dashed SKY line
        t_travel = ValueTracker(0.0)

        def _travel_path(u):
            return wc[2] + np.array([-1.2 + 2.4 * u, -0.35 + 0.75 * np.sin(u * PI * 1.15) - 0.25 * u, 0.0])

        def _travel_well():
            u = float(np.clip(t_travel.get_value(), 0.0, 1.0))
            g = VGroup()
            for gx in np.linspace(-1.55, 1.55, 5):
                g.add(Line(wc[2] + [gx, -1.75, 0], wc[2] + [gx, 1.45, 0], stroke_color=GRID_COL, stroke_width=1.3, stroke_opacity=0.5))
            for gy in np.linspace(-1.75, 1.45, 5):
                g.add(Line(wc[2] + [-1.55, gy, 0], wc[2] + [1.55, gy, 0], stroke_color=GRID_COL, stroke_width=1.3, stroke_opacity=0.5))
            if u > 0.04:
                ts = np.linspace(0.0, u, max(2, int(22 * u)))
                pts = [_travel_path(v) for v in ts]
                m = VMobject(stroke_color=TRACK_COL, stroke_width=3.5, fill_opacity=0)
                m.set_points_as_corners(pts)
                g.add(DashedVMobject(m, num_dashes=max(2, int(10 * u)), dashed_ratio=0.55))
            g.add(make_cell(_travel_path(u), rx=0.30, color=CELL_COL))
            return g

        travel_live = always_redraw(_travel_well)

        # Labels (appear only as each well comes alive)
        lbl_stick = T("stick", size=34, color=AMBER, weight=BOLD).move_to([wc[0][0], dish.outer.get_top()[1] - 0.42, 0])
        lbl_pull = T("pull", size=34, color=TEXT, weight=BOLD).move_to([wc[1][0], dish.outer.get_top()[1] - 0.42, 0])
        lbl_travel = T("travel", size=34, color=TRACK_COL, weight=BOLD).move_to([wc[2][0], dish.outer.get_top()[1] - 0.42, 0])

        tag = scope_tag("schematic")
        q_title = T("Where do cells sit — or what are they doing?", size=32, color=TEXT).move_to([0, 2.85, 0])

        self.add(dish, stick_live, pull_live, travel_live, snap_border, tag)
        self.at("snapshot")
        self.play(FadeIn(q_title, shift=UP * 0.1), run_time=0.7)

        self.at("how can scientists")
        self.play(FadeOut(snap_border), FadeOut(q_title), run_time=0.5)

        self.at("stick")
        self.play(FadeIn(lbl_stick), t_stick.animate.set_value(1.0), run_time=0.85, rate_func=smooth)

        self.at("pull")
        self.play(FadeIn(lbl_pull), t_pull.animate.set_value(1.0), run_time=0.75, rate_func=smooth)

        self.at("travel")
        self.play(FadeIn(lbl_travel), t_travel.animate.set_value(1.0), run_time=0.95, rate_func=smooth)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Cell Adhesion, Migration, and Mechanics Assays"


class S02G7Analogy(SpokenScene):
    """Grade 7: Three-well dish widens into 3-lane 'test track'."""

    def construct(self):
        badge = level_badge(0)
        title = T("a test track for living cells", size=34, color=TEXT, weight=BOLD).move_to([1.2, 2.75, 0])
        tag = scope_tag("schematic")

        # Three-lane track dish
        dish = make_dish(center=(0, -0.35, 0), w=12.0, h=4.4, n_wells=3)
        wc = dish.well_centers

        # Plain start line in each lane
        starts = VGroup(*[
            DashedLine([wc[i][0] - 1.55, wc[i][1] - 0.85, 0],
                       [wc[i][0] + 1.55, wc[i][1] - 0.85, 0],
                       color=TEXT, stroke_width=2.5, dash_length=0.12)
            for i in range(3)
        ])

        # Lane 0: clumping sim + live counter
        t_clump = ValueTracker(0.0)
        hist, counts = compute_clump_traj(n_cells=9, n_steps=35, seed=7, half_w=1.25, half_h=1.05,
                                          attract=0.085, clump_dist=0.58)
        clump_live = build_clump_well_updater(wc[0] + UP * 0.12, hist, counts, t_clump, cell_r=0.19)
        clump_count = always_redraw(lambda: M(
            f"clumped: {interp_count(counts, t_clump.get_value())}/9", 24, AMBER
        ).move_to([wc[0][0], dish.outer.get_bottom()[1] + 0.36, 0]))

        # Lane 1: beaded soft gray grid bending inward under cell
        t_pull = ValueTracker(0.0)

        def _pull_lane():
            u = float(np.clip(t_pull.get_value(), 0.0, 1.0))
            pads = [
                (wc[1][0] - 0.72, wc[1][1] - 0.10, +1.0, u),
                (wc[1][0] + 0.72, wc[1][1] - 0.10, -1.0, u),
            ]
            gel, _, _ = build_gel_group(wc[1][0] - 1.55, wc[1][0] + 1.55,
                                        wc[1][1] - 1.55, wc[1][1] - 0.10,
                                        nx=7, ny=4, pads=pads, strength=0.38, sigma=0.62,
                                        show_beads=True, bead_seed=19, bead_n=10, bead_r=0.055, line_sw=1.8)
            body = make_crawling_cell_body(wc[1][0], wc[1][1] - 0.09,
                                           half_l=0.95, height=0.68, ext=0.10 * u, color=CELL_COL)
            return VGroup(gel, body)

        pull_live = always_redraw(_pull_lane)

        # Lane 2: cell crosses start line with dashed SKY trail + stopwatch
        t_trav = ValueTracker(0.0)
        sw_ang = ValueTracker(0.0)

        def _trav_path(u):
            return wc[2] + np.array([-0.15 + 0.32 * np.sin(u * PI * 1.3), -1.25 + 2.30 * u, 0.0])

        def _trav_lane():
            u = float(np.clip(t_trav.get_value(), 0.0, 1.0))
            g = VGroup()
            if u > 0.03:
                ts = np.linspace(0.0, u, max(2, int(20 * u)))
                pts = [_trav_path(v) for v in ts]
                m = VMobject(stroke_color=TRACK_COL, stroke_width=3.5, fill_opacity=0)
                m.set_points_as_corners(pts)
                g.add(DashedVMobject(m, num_dashes=max(2, int(9 * u)), dashed_ratio=0.55))
            g.add(make_cell(_trav_path(u), rx=0.28, color=CELL_COL))
            return g

        trav_live = always_redraw(_trav_lane)
        sw = make_stopwatch(center=[wc[2][0] + 1.18, wc[2][1] + 0.85, 0], radius=0.36, angle_tracker=sw_ang)

        lbl_0 = T("clump", size=30, color=AMBER, weight=BOLD).move_to([wc[0][0], dish.outer.get_top()[1] - 0.38, 0])
        lbl_1 = T("pull", size=30, color=TEXT, weight=BOLD).move_to([wc[1][0], dish.outer.get_top()[1] - 0.38, 0])
        lbl_2 = T("travel", size=30, color=TRACK_COL, weight=BOLD).move_to([wc[2][0], dish.outer.get_top()[1] - 0.38, 0])

        self.add(badge, dish, clump_live, pull_live, trav_live, tag)

        self.at("test track")
        self.play(FadeIn(title, shift=UP * 0.1), FadeIn(starts), FadeIn(sw), run_time=0.8)

        self.at("clump")
        self.play(FadeIn(lbl_0), FadeIn(clump_count), t_clump.animate.set_value(1.0), run_time=1.35, rate_func=smooth)

        self.at("pull")
        self.play(FadeIn(lbl_1), t_pull.animate.set_value(1.0), run_time=1.0, rate_func=smooth)

        self.at("travel")
        self.play(FadeIn(lbl_2), t_trav.animate.set_value(1.0), sw_ang.animate.set_value(PI * 1.4),
                  run_time=1.25, rate_func=smooth)
        self.finish()


class S03HsStick(SpokenScene):
    """High school: hex hops on 'to test sticking'. Reaggregation -> 4-block anchor chain -> untreated vs blocked."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")

        # Main reaggregation well
        dish = make_dish(center=(-0.8, -0.35, 0), w=6.8, h=4.3, n_wells=1)
        well_c = dish.well_centers[0]
        title = T("reaggregation", size=32, color=AMBER, weight=BOLD).move_to([1.2, 2.75, 0])

        t_agg = ValueTracker(0.0)
        hist, counts = compute_clump_traj(n_cells=12, n_steps=45, seed=23, half_w=2.55, half_h=1.45,
                                          attract=0.078, clump_dist=0.58)
        sim_live = build_clump_well_updater(well_c, hist, counts, t_agg, cell_r=0.22)
        cnt_lbl = always_redraw(lambda: M(
            f"in clumps:\n{interp_count(counts, t_agg.get_value()):2d} / 12", 28, AMBER
        ).move_to([4.35, 0.25, 0]))

        self.add(badge, dish, sim_live, tag)

        # Exact hop cue from TASK.md
        self.at("to test sticking")
        badge.hop_to(self, 1, run_time=0.6)

        self.at("separate cells")
        self.play(FadeIn(cnt_lbl), t_agg.animate.set_value(0.0), run_time=0.6)

        self.at("clump again")
        self.play(FadeIn(title), t_agg.animate.set_value(0.95), run_time=1.8, rate_func=smooth)

        self.at("re-aggregation")
        self.play(t_agg.animate.set_value(1.0), run_time=0.45)

        # Zoom ring magnifying one cell-cell contact into geometric 4-block AMBER chain
        zoom_ring = Circle(radius=0.55, stroke_color=AMBER, stroke_width=3.5).move_to(well_c + RIGHT * 0.4)
        chain_panel = RoundedRectangle(corner_radius=0.18, width=7.0, height=3.6,
                                       stroke_color=AMBER, stroke_width=2.5,
                                       fill_color=DISH_FILL, fill_opacity=1.0).move_to([2.0, -0.35, 0])

        def _make_contact_chain(center, scale=1.0, labels=False):
            c = np.array(center, dtype=float)
            bh = 0.34 * scale
            bw = 0.56 * scale
            gap = 0.10 * scale
            mk_blk = lambda w=bw: RoundedRectangle(
                corner_radius=0.06 * scale, width=w, height=bh,
                stroke_color=AMBER, stroke_width=2.5,
                fill_color=AMBER, fill_opacity=0.78
            )
            b1 = mk_blk(bw)         # neighbor receptor (outside membrane)
            b2 = mk_blk(bw)         # focal cell receptor (spans membrane)
            b3 = mk_blk(bw * 0.88)  # linker block 1 (inside cell)
            b4 = mk_blk(bw * 0.88)  # linker block 2 (inside cell)
            cable = Line(ORIGIN, RIGHT * 1.15 * scale, stroke_color=SUB_COL, stroke_width=6 * scale)
            cable.set_cap_style(CapStyleType.ROUND)
            b1.move_to(c + LEFT * (1.85 * scale))
            b2.next_to(b1, RIGHT, buff=gap)
            b3.next_to(b2, RIGHT, buff=gap)
            b4.next_to(b3, RIGHT, buff=gap)
            cable.next_to(b4, RIGHT, buff=gap * 0.9)
            g = VGroup(b1, b2, b3, b4, cable)
            g.b_neighbor = b1
            g.b_receptor = b2
            g.b_linker1 = b3
            g.b_linker2 = b4
            g.cable = cable
            if labels:
                l_rec = T("receptor", size=24, color=AMBER).next_to(b2, UP, buff=0.44)
                l_cab = T("cable", size=24, color=TEXT).next_to(cable, UP, buff=0.44)
                g.add(l_rec, l_cab)
                g.l_rec = l_rec
                g.l_cab = l_cab
            return g

        main_chain = _make_contact_chain(center=[1.95, -0.15, 0], scale=1.08, labels=True)
        mem_x = main_chain.b_receptor.get_center()[0]
        # Faint neighboring chains sharing load, aligned to the same membrane x
        nb_up = _make_contact_chain(center=[1.95, -0.88, 0], scale=0.78, labels=False).set_opacity(0.32)
        nb_up.shift(RIGHT * (mem_x - nb_up.b_receptor.get_center()[0]))
        nb_dn = _make_contact_chain(center=[1.95, -1.42, 0], scale=0.78, labels=False).set_opacity(0.32)
        nb_dn.shift(RIGHT * (mem_x - nb_dn.b_receptor.get_center()[0]))
        # Vertical membrane line centered directly through the focal-cell receptor block
        # and stopping below the 'receptor' label so no line crosses the text
        mem_line = Line([mem_x, -1.78, 0], [mem_x, main_chain.b_receptor.get_top()[1] + 0.28, 0],
                        stroke_color=CELL_COL, stroke_width=4.5, stroke_opacity=0.85)
        mem_line.layout_ok = True
        chain_panel.set_z_index(5)
        mem_line.set_z_index(6)
        nb_up.set_z_index(7)
        nb_dn.set_z_index(7)
        main_chain.set_z_index(8)
        chain_grp = VGroup(chain_panel, mem_line, nb_up, nb_dn, main_chain)
        chain_grp.set_z_index(5)

        self.at("surface receptors")
        self.play(FadeOut(cnt_lbl), run_time=0.2)
        self.play(Create(zoom_ring), FadeIn(chain_grp), run_time=0.75)

        self.at("inner cables")
        self.play(Indicate(main_chain.cable, color=TEXT, scale_factor=1.08), run_time=0.7)

        # Close zoom ring and show two matched wells: untreated vs link blocked
        tp_dish = make_dish(center=(0.0, -0.45, 0), w=11.4, h=4.1, n_wells=2)
        wc2 = tp_dish.well_centers
        t_pair = ValueTracker(0.0)
        h_ok, c_ok = compute_clump_traj(n_cells=12, n_steps=40, seed=31, half_w=2.0, half_h=1.2,
                                        attract=0.088, clump_dist=0.58)
        h_bl, c_bl = compute_clump_traj(n_cells=12, n_steps=40, seed=31, half_w=2.0, half_h=1.2,
                                        attract=0.015, clump_dist=0.58)
        live_ok = build_clump_well_updater(wc2[0] + DOWN * 0.1, h_ok, c_ok, t_pair, cell_r=0.20)
        live_bl = build_clump_well_updater(wc2[1] + DOWN * 0.1, h_bl, c_bl, t_pair, cell_r=0.20)

        lab_ok = T("untreated", size=30, color=TEXT, weight=BOLD).move_to([wc2[0][0], tp_dish.outer.get_top()[1] - 0.36, 0])
        lab_bl = T("link blocked", size=30, color=AMBER, weight=BOLD).move_to([wc2[1][0], tp_dish.outer.get_top()[1] - 0.36, 0])
        cnt_ok = always_redraw(lambda: M(f"{interp_count(c_ok, t_pair.get_value()):2d}/12 clumped", 26, TEXT).move_to(
            [wc2[0][0], tp_dish.outer.get_bottom()[1] + 0.32, 0]))
        cnt_bl = always_redraw(lambda: M(f"{interp_count(c_bl, t_pair.get_value()):2d}/12 clumped", 26, AMBER).move_to(
            [wc2[1][0], tp_dish.outer.get_bottom()[1] + 0.32, 0]))

        self.at("blocking a link")
        self.play(FadeOut(chain_grp), FadeOut(zoom_ring), FadeOut(dish), FadeOut(sim_live), FadeOut(title), run_time=0.25)
        self.play(FadeIn(tp_dish), FadeIn(lab_ok), FadeIn(lab_bl), FadeIn(live_ok), FadeIn(live_bl),
                  FadeIn(cnt_ok), FadeIn(cnt_bl), run_time=0.45)
        self.play(t_pair.animate.set_value(1.0), run_time=1.8, rate_func=smooth)
        self.finish()


class S04HsTravel(SpokenScene):
    """High school: membrane dye dissolves into rims; moving cells carry color; time ticks + SKY paths."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        dish = make_dish(center=(0.0, -0.45, 0), w=11.6, h=4.1, n_wells=1)
        title = T("membrane dye", size=32, color=DYE_COL, weight=BOLD).move_to([1.2, 2.75, 0])

        # Frame ticks along the top edge of the dish
        ticks_grp = VGroup()
        for i in range(6):
            tx = -4.8 + i * 1.92
            tk = Line([tx, dish.outer.get_top()[1], 0], [tx, dish.outer.get_top()[1] + 0.22, 0],
                      stroke_color=TRACK_COL, stroke_width=3)
            tl = M(f"t{i}", 22, TRACK_COL).next_to(tk, UP, buff=0.08)
            ticks_grp.add(VGroup(tk, tl))

        # 3 moving cells starting on the left
        t_move = ValueTracker(0.0)
        dyed = ValueTracker(0.0)

        def cell_path(idx, u):
            y0 = -1.45 + idx * 1.05
            amp = [0.22, -0.28, 0.16][idx]
            dx = [8.4, 7.6, 8.9][idx]
            return np.array([-4.4 + dx * u, y0 + amp * np.sin(u * PI * 1.4), 0.0])

        show_paths = ValueTracker(0.0)

        def _cells_and_paths():
            u = float(np.clip(t_move.get_value(), 0.0, 1.0))
            sp = float(np.clip(show_paths.get_value(), 0.0, 1.0))
            d_on = dyed.get_value() > 0.5
            g = VGroup()
            if sp > 0.05 and u > 0.03:
                for idx in range(3):
                    ts = np.linspace(0.0, u, max(2, int(24 * u)))
                    pts = [cell_path(idx, v) for v in ts]
                    m = VMobject(stroke_color=TRACK_COL, stroke_width=3.5, fill_opacity=0)
                    m.set_points_as_corners(pts)
                    g.add(DashedVMobject(m, num_dashes=max(2, int(14 * u)), dashed_ratio=0.55))
            for idx in range(3):
                g.add(make_cell(cell_path(idx, u), rx=0.33, color=CELL_COL, dye=d_on))
            return g

        live_cells = always_redraw(_cells_and_paths)
        dye_drop = Dot([-4.4, 0.85, 0], radius=0.22, color=DYE_COL)
        dye_ring = Circle(radius=1.1, stroke_color=DYE_COL, stroke_width=3, fill_color=DYE_COL, fill_opacity=0.14).move_to([-4.4, -0.4, 0])
        lbl_hist = T("position history", size=26, color=TRACK_COL).move_to([0.0, dish.outer.get_bottom()[1] + 0.36, 0])

        self.add(badge, dish, live_cells, tag)

        self.at("a dye dissolves")
        self.play(FadeIn(title), FadeIn(dye_drop, shift=DOWN * 0.2), run_time=0.4)
        self.play(dye_drop.animate.move_to([-4.4, -0.4, 0]), run_time=0.45)
        self.play(FadeIn(dye_ring), run_time=0.3)
        dyed.set_value(1.0)
        self.play(FadeOut(dye_drop), FadeOut(dye_ring), run_time=0.45)

        self.at("moving cells")
        self.play(t_move.animate.set_value(0.55), run_time=1.8, rate_func=linear)

        self.at("filming them over time")
        show_paths.set_value(1.0)
        self.play(FadeIn(ticks_grp, lag_ratio=0.12), FadeIn(lbl_hist),
                  t_move.animate.set_value(1.0), run_time=1.85, rate_func=linear)
        self.finish()


def make_crawling_rig(t_tracker, base_y=-0.95, x0=-5.2, x1=5.2, bead_seed=7,
                      grip_tight=False, force_arrows=False, show_shifts=True, show_rear_pad=True):
    """Single computed crawling cell on a beaded soft gray gel driven by ValueTracker t in [0, 1].

    Computes overlapping cycle: front extends right, front AMBER pad grows, internal GRAY cable
    shortens, rear AMBER pad fades/releases (or lingers if grip_tight), elastic gel & WHITE beads
    deform via Gaussian traction pull.
    """
    gel_y0, gel_y1 = base_y - 1.55, base_y

    def _mk():
        t = float(np.clip(t_tracker.get_value(), 0.0, 1.0))
        if grip_tight:
            # Front visibly pushes way forward while rear stays pinned near its start spot
            ext = 1.45 * t
            lag = 0.90 * t
            cx = -0.65 + 0.95 * t
            front_w = 1.0
            rear_w = 1.0
            gel_strength = 0.56
            gel_sigma = 1.02
            cab_l = cx - 1.35 - lag + 0.45
            cab_r = cx + 1.35 + ext - 0.50
        else:
            # Clear overlapping crawling cycle:
            #   0.00-0.45: leading edge pushes far forward, front pad anchors
            #   0.45-0.85: internal cable visibly shortens and pulls body forward
            #   0.70-1.00: rear pad fades/releases so tail catches up
            ext = 1.15 * np.sin(min(t / 0.55, 1.0) * PI * 0.5) - 0.40 * max(0.0, (t - 0.55) / 0.45)
            lag = 0.55 * np.sin(min(t / 0.50, 1.0) * PI * 0.5) * (1.0 - max(0.0, (t - 0.60) / 0.40))
            cx = -1.75 + 2.75 * (t ** 1.15)
            front_w = min(1.0, max(0.30, t * 2.2))
            rear_w = max(0.12, 1.0 - max(0.0, (t - 0.58) / 0.42))
            gel_strength = 0.62 if show_shifts else 0.48
            gel_sigma = 1.05
            # Explicit cable contraction: visibly shortens from ~2.1 to ~1.1 during contraction
            cab_half = 1.08 * (1.0 - 0.48 * max(0.0, min(1.0, (t - 0.35) / 0.55)))
            cab_l = cx + 0.15 * ext - cab_half
            cab_r = cx + 0.15 * ext + cab_half

        front_x = cx + 1.35 + ext
        rear_x = cx - 1.35 - lag

        pads = [
            (front_x - 0.35, gel_y1, -1.0, front_w),
            (rear_x + 0.35, gel_y1, +1.0, rear_w),
        ]
        gel, rest_pts, cur_pts = build_gel_group(
            x0, x1, gel_y0, gel_y1, nx=13, ny=4, pads=pads,
            strength=gel_strength, sigma=gel_sigma, show_beads=True, bead_seed=bead_seed,
            bead_n=18, bead_r=0.068, line_sw=2.0
        )

        # Clear dashed WHITE displacement arrows from each bead's starting spot to its shifted spot
        shifts = VGroup()
        if show_shifts and t > 0.08:
            for r, p in zip(rest_pts, cur_pts):
                disp = p - r
                dist = np.linalg.norm(disp)
                if dist > 0.14:
                    u = disp / dist
                    start_ring = Circle(radius=0.058, stroke_color=BEAD_COL, stroke_width=2.0,
                                        stroke_opacity=0.85, fill_opacity=0).move_to(r)
                    # Draw dashed shaft from starting circle to just short of shifted bead center
                    shaft_end = p - u * 0.11
                    if np.linalg.norm(shaft_end - r) > 0.06:
                        shaft = DashedLine(r, shaft_end, stroke_color=BEAD_COL, stroke_width=2.8, dash_length=0.065)
                        shifts.add(shaft)
                    tip = Triangle(fill_color=BEAD_COL, fill_opacity=1.0, stroke_width=0).scale(0.06)
                    tip.rotate(np.arctan2(u[1], u[0]) - PI / 2)
                    tip.move_to(p - u * 0.09)
                    shifts.add(start_ring, tip)

        # Cell body
        body = make_crawling_cell_body(cx, base_y + 0.02, half_l=1.35, height=1.22,
                                       ext=ext, lag=lag, color=CELL_COL)

        # Internal GRAY contractile cable shortening visibly as t increases
        cable = Line([cab_l, base_y + 0.42, 0], [cab_r, base_y + 0.42, 0],
                     stroke_color=SUB_COL, stroke_width=9)
        cable.set_cap_style(CapStyleType.ROUND)
        # Small vertical end-caps so contraction shortening reads clearly
        cap_l = Line([cab_l, base_y + 0.30, 0], [cab_l, base_y + 0.54, 0],
                     stroke_color=SUB_COL, stroke_width=4.5)
        cap_r = Line([cab_r, base_y + 0.30, 0], [cab_r, base_y + 0.54, 0],
                     stroke_color=SUB_COL, stroke_width=4.5)
        cable_grp = VGroup(cable, cap_l, cap_r)

        # AMBER focal adhesion pads
        pw_f = 0.62 * (1.28 if grip_tight else 1.0)
        pw_r = 0.62 * (1.28 if grip_tight else 1.0)
        ph = 0.19 if grip_tight else 0.15
        pad_f = RoundedRectangle(corner_radius=0.06, width=pw_f, height=ph,
                                 fill_color=AMBER, fill_opacity=0.35 + 0.65 * front_w,
                                 stroke_color=AMBER, stroke_width=2.5).move_to([front_x - 0.35, base_y + 0.02, 0])
        pad_g = VGroup(pad_f)
        if show_rear_pad:
            pad_r = RoundedRectangle(corner_radius=0.06, width=pw_r, height=ph,
                                     fill_color=AMBER, fill_opacity=0.18 + 0.82 * rear_w,
                                     stroke_color=AMBER, stroke_width=2.5,
                                     stroke_opacity=0.22 + 0.78 * rear_w).move_to([rear_x + 0.35, base_y + 0.02, 0])
            pad_g.add(pad_r)

        # Optional CORAL estimated traction stress arrows (College onward ONLY)
        f_arrs = VGroup()
        if force_arrows:
            a1 = Arrow([front_x - 0.35, base_y - 0.22, 0], [front_x - 0.35 - 0.72 * front_w, base_y - 0.22, 0],
                       buff=0, color=FORCE_COL, stroke_width=6, max_tip_length_to_length_ratio=0.32)
            a2 = Arrow([rear_x + 0.35, base_y - 0.22, 0], [rear_x + 0.35 + 0.72 * rear_w, base_y - 0.22, 0],
                       buff=0, color=FORCE_COL, stroke_width=6, max_tip_length_to_length_ratio=0.32)
            f_arrs.add(a1, a2)

        return VGroup(gel, shifts, body, cable_grp, pad_g, f_arrs)

    return always_redraw(_mk)


class S05HsPull(SpokenScene):
    """High school: overlapping crawling cycle on beaded soft gray gel. NO force arrows yet."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        t_cycle = ValueTracker(0.0)

        rig = make_crawling_rig(t_cycle, base_y=-0.65, x0=-5.4, x1=5.4, bead_seed=7,
                                grip_tight=False, force_arrows=False, show_shifts=False)
        lbl_fa = T("focal adhesions", size=30, color=AMBER, weight=BOLD).move_to([1.65, 1.85, 0])
        lbl_cab = T("contraction", size=28, color=TEXT).move_to([-0.3, 1.15, 0])
        lbl_gel = T("soft gel + white beads", size=28, color=TEXT).move_to([0.0, -2.75, 0])

        self.add(badge, rig, tag)

        self.at("pushes its front")
        self.play(t_cycle.animate.set_value(0.38), run_time=1.8, rate_func=smooth)

        self.at("focal adhesions")
        self.play(FadeIn(lbl_fa), t_cycle.animate.set_value(0.54), run_time=1.3, rate_func=smooth)

        self.at("contraction pulls")
        self.play(FadeIn(lbl_cab), t_cycle.animate.set_value(0.84), run_time=1.8, rate_func=smooth)

        self.at("rear pads let go")
        self.play(t_cycle.animate.set_value(1.0), run_time=1.2, rate_func=smooth)

        # Show clear dashed WHITE displacement arrows running from each bead's starting spot to its shifted spot
        rig_shifts = make_crawling_rig(t_cycle, base_y=-0.65, x0=-5.4, x1=5.4, bead_seed=7,
                                       grip_tight=False, force_arrows=False, show_shifts=True)
        self.at("pulling deforms a soft gel")
        self.play(FadeOut(lbl_cab), FadeIn(lbl_gel), run_time=0.35)
        self.remove(rig)
        self.add(rig_shifts)
        self.play(t_cycle.animate.set_value(0.76), run_time=1.2, rate_func=smooth)
        self.play(t_cycle.animate.set_value(1.0), run_time=1.4, rate_func=smooth)
        self.finish()


class S06HsUses(SpokenScene):
    """High school: dish shrinks left; three small labeled objects pop in one per clause (no people)."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Carried dish shrinks gently to frame left
        dish = make_dish(center=(-3.2, -0.35, 0), w=5.1, h=3.4, n_wells=3)
        wc = dish.well_centers
        mini_cells = VGroup(
            make_cell(wc[0] + [-0.22, 0.1, 0], rx=0.18),
            make_cell(wc[0] + [0.22, -0.1, 0], rx=0.18),
            make_cell(wc[1] + [0, 0.1, 0], rx=0.22),
            make_cell(wc[2] + [0, -0.25, 0], rx=0.18),
        )
        mini_track = DashedLine(wc[2] + [0, -0.85, 0], wc[2] + [0, -0.25, 0],
                                color=TRACK_COL, stroke_width=2.5, dash_length=0.08)
        mini_glow = Dot(wc[0], radius=0.22, color=AMBER, fill_opacity=0.6, stroke_width=0)
        carried = VGroup(dish, mini_glow, mini_cells, mini_track)

        # 1. Cancer biologist: porous filter dish with TEAL cells crossing it
        filt_box = RoundedRectangle(corner_radius=0.12, width=3.8, height=2.2,
                                    stroke_color=SUB_COL, stroke_width=3,
                                    fill_color=DISH_FILL, fill_opacity=0.95).move_to([2.8, 0.1, 0])
        pores = VGroup(*[
            Line([1.1 + i * 0.72, 0.1, 0], [1.46 + i * 0.72, 0.1, 0], stroke_color=TEXT, stroke_width=4)
            for i in range(5)
        ])
        c_top = VGroup(make_cell([2.0, 0.65, 0], rx=0.22), make_cell([3.3, 0.62, 0], rx=0.22))
        c_cross = make_cell([2.65, 0.1, 0], rx=0.22)
        c_bot = make_cell([2.65, -0.58, 0], rx=0.22)
        l_cancer = T("cancer biologist", size=30, color=TEXT, weight=BOLD).next_to(filt_box, DOWN, buff=0.35)
        obj_cancer = VGroup(filt_box, pores, c_top, c_cross, c_bot, l_cancer)

        # 2. Developmental biologist: rectangular GRAY tissue slice with TEAL cells & dashed SKY tracks
        slice_rect = Rectangle(width=3.8, height=2.1, stroke_color=SUB_COL, stroke_width=3,
                               fill_color=SUB_COL, fill_opacity=0.18).move_to([2.8, 0.1, 0])
        tr1 = DashedLine([1.4, -0.45, 0], [3.6, 0.55, 0], color=TRACK_COL, stroke_width=3, dash_length=0.1)
        tr2 = DashedLine([1.8, 0.65, 0], [4.1, -0.35, 0], color=TRACK_COL, stroke_width=3, dash_length=0.1)
        sc1 = make_cell([3.6, 0.55, 0], rx=0.22)
        sc2 = make_cell([4.1, -0.35, 0], rx=0.22)
        l_dev = T("developmental biologist", size=28, color=TEXT, weight=BOLD).next_to(slice_rect, DOWN, buff=0.35)
        obj_dev = VGroup(slice_rect, tr1, tr2, sc1, sc2, l_dev)

        # 3. Tissue engineer: porous mesh grid holding AMBER-anchored TEAL cells
        mesh = VGroup()
        for mx in np.linspace(1.2, 4.4, 6):
            mesh.add(Line([mx, -0.95, 0], [mx, 1.15, 0], stroke_color=SUB_COL, stroke_width=3))
        for my in np.linspace(-0.95, 1.15, 4):
            mesh.add(Line([1.2, my, 0], [4.4, my, 0], stroke_color=SUB_COL, stroke_width=3))
        anchors = VGroup(
            Dot([2.0, 0.45, 0], radius=0.10, color=AMBER),
            Dot([3.4, -0.25, 0], radius=0.10, color=AMBER),
            Dot([2.8, -0.25, 0], radius=0.10, color=AMBER),
        )
        mc = VGroup(
            make_cell([2.0, 0.62, 0], rx=0.22),
            make_cell([3.4, -0.08, 0], rx=0.22),
            make_cell([2.8, -0.08, 0], rx=0.22),
        )
        l_eng = T("tissue engineer", size=30, color=TEXT, weight=BOLD).next_to(mesh, DOWN, buff=0.35)
        obj_eng = VGroup(mesh, anchors, mc, l_eng)

        self.add(badge, carried, tag)

        self.at("cancer biologists")
        self.play(FadeIn(obj_cancer, scale=0.92), c_cross.animate.shift(DOWN * 0.48), run_time=0.95)

        self.at("developmental biologists")
        self.play(FadeOut(obj_cancer), run_time=0.2)
        self.play(FadeIn(obj_dev, scale=0.92), run_time=0.5)

        self.at("tissue engineers")
        self.play(FadeOut(obj_dev), run_time=0.2)
        self.play(FadeIn(obj_eng, scale=0.92), run_time=0.5)

        self.wait(1.0)
        self.play(FadeOut(obj_eng), run_time=0.45)
        self.finish()


class S07ColReadout(SpokenScene):
    """College: hex hops on 'to read the'. Gel relaxation -> shifts + stiffness -> traction stress -> speed."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Frame-left beaded gel rig
        x0, x1, y0, y1 = -5.6, 0.9, -2.05, -0.35
        pads = [(-3.45, y1, +1.0, 1.0), (-1.25, y1, -1.0, 1.0)]
        gel_def, rest_pts, cur_pts = build_gel_group(x0, x1, y0, y1, nx=9, ny=4, pads=pads,
                                                     strength=0.42, sigma=0.72, show_beads=True,
                                                     bead_seed=42, bead_n=14, bead_r=0.068)
        gel_rel, _, _ = build_gel_group(x0, x1, y0, y1, nx=9, ny=4, pads=(),
                                        strength=0.0, show_beads=False)
        cell = make_crawling_cell_body(-2.35, y1 + 0.02, half_l=1.35, height=1.18, color=CELL_COL)
        pad_l = RoundedRectangle(corner_radius=0.05, width=0.58, height=0.14,
                                 fill_color=AMBER, fill_opacity=0.95, stroke_color=AMBER, stroke_width=2).move_to([-3.45, y1 + 0.02, 0])
        pad_r = RoundedRectangle(corner_radius=0.05, width=0.58, height=0.14,
                                 fill_color=AMBER, fill_opacity=0.95, stroke_color=AMBER, stroke_width=2).move_to([-1.25, y1 + 0.02, 0])
        pads_g = VGroup(pad_l, pad_r)

        self.add(badge, gel_def, cell, pads_g, tag)

        # Exact hop cue from TASK.md
        self.at("to read the")
        badge.hop_to(self, 2, run_time=0.6)

        # After removing cell: grid relaxes, hollow WHITE circles mark relaxed spots, dashed WHITE arrows join shifts
        hollows = VGroup(*[Circle(radius=0.072, stroke_color=BEAD_COL, stroke_width=2.2, fill_opacity=0).move_to(r) for r in rest_pts])
        filled = VGroup(*[Dot(p, radius=0.065, color=BEAD_COL) for p in cur_pts])
        shifts = VGroup()
        for r, p in zip(rest_pts, cur_pts):
            if np.linalg.norm(p - r) > 0.07:
                shifts.add(DashedLine(r, p, stroke_color=BEAD_COL, stroke_width=2.6, dash_length=0.07))

        self.at("after removing it")
        self.play(FadeOut(cell), FadeOut(pads_g), Transform(gel_def.lines, gel_rel.lines),
                  FadeIn(hollows), FadeIn(shifts), run_time=1.0)
        self.add(filled)

        # Model panel + solid CORAL traction stress arrows on local patches under where pads were
        panel = RoundedRectangle(corner_radius=0.16, width=4.8, height=2.2,
                                 stroke_color=FORCE_COL, stroke_width=2.5,
                                 fill_color=DISH_FILL, fill_opacity=0.95).move_to([3.85, 0.25, 0])
        p_t1 = T("shifts + gel stiffness → model", size=24, color=TEXT).move_to([3.85, 0.72, 0])
        p_t2 = T("traction stress = force / area", size=25, color=FORCE_COL, weight=BOLD).move_to([3.85, -0.18, 0])
        panel_grp = VGroup(panel, p_t1, p_t2)

        f_arr_l = Arrow([-3.45, y1 + 0.30, 0], [-2.55, y1 + 0.30, 0], buff=0,
                        color=FORCE_COL, stroke_width=6, max_tip_length_to_length_ratio=0.30)
        f_arr_r = Arrow([-1.25, y1 + 0.30, 0], [-2.15, y1 + 0.30, 0], buff=0,
                        color=FORCE_COL, stroke_width=6, max_tip_length_to_length_ratio=0.30)
        f_grp = VGroup(f_arr_l, f_arr_r)

        self.at("a model using gel stiffness")
        self.play(FadeIn(panel_grp), run_time=0.65)

        self.at("traction stress")
        self.play(FadeIn(f_grp), run_time=0.6)

        # Clear traction panel and show speed readout (keep consistent side-view crawling cell on gel)
        t_spd = ValueTracker(0.0)
        sw_ang = ValueTracker(0.0)
        spd_sw = make_stopwatch(center=[3.95, 0.55, 0], radius=0.48, angle_tracker=sw_ang)
        spd_eq = T("speed =\ndistance / elapsed time", size=28, color=TRACK_COL, weight=BOLD, line_spacing=0.95).move_to([3.95, -0.95, 0])
        spd_x0 = -4.0
        spd_dx = 3.4
        spd_start = Circle(radius=0.06, stroke_color=TRACK_COL, stroke_width=2.5, fill_opacity=0).move_to([spd_x0, y1 + 0.36, 0])
        spd_line = always_redraw(lambda: (
            DashedLine([spd_x0, y1 + 0.36, 0], [spd_x0 + spd_dx * max(0.05, t_spd.get_value()), y1 + 0.36, 0],
                       color=TRACK_COL, stroke_width=4, dash_length=0.14)
        ))
        spd_cell = always_redraw(lambda: VGroup(
            make_crawling_cell_body(spd_x0 + spd_dx * t_spd.get_value(), y1 + 0.02,
                                    half_l=1.15, height=1.02, ext=0.18, color=CELL_COL),
            RoundedRectangle(corner_radius=0.05, width=0.52, height=0.13,
                             fill_color=AMBER, fill_opacity=0.92, stroke_color=AMBER, stroke_width=2)
                .move_to([spd_x0 + spd_dx * t_spd.get_value() + 0.80, y1 + 0.02, 0]),
        ))

        self.at("distance moved")
        self.play(FadeOut(panel_grp), FadeOut(f_grp), FadeOut(hollows), FadeOut(filled), FadeOut(shifts), run_time=0.25)
        self.play(FadeIn(spd_sw), FadeIn(spd_eq), FadeIn(spd_start), FadeIn(spd_line), FadeIn(spd_cell), run_time=0.4)
        self.play(t_spd.animate.set_value(1.0), sw_ang.animate.set_value(PI * 1.6), run_time=2.0, rate_func=linear)
        self.finish()


def make_predict_cell_group(ripple_t=None):
    """Shared beaded-gel crawling cell used identically in S08ColPredict and S09Pause."""
    x0, x1, y0, y1 = -5.7, 0.1, -1.95, -0.35
    pads = [(-4.15, y1, +1.0, 1.0), (-1.45, y1, -1.0, 1.0)]
    if ripple_t is None:
        gel, _, _ = build_gel_group(x0, x1, y0, y1, nx=8, ny=4, pads=pads,
                                    strength=0.38, sigma=0.72, show_beads=True,
                                    bead_seed=55, bead_n=12, bead_r=0.065)
        body = make_crawling_cell_body(-2.8, y1 + 0.02, half_l=1.35, height=1.18, ripple=0.0, color=CELL_COL)
        p_l = RoundedRectangle(corner_radius=0.06, width=0.80, height=0.20,
                               fill_color=AMBER, fill_opacity=0.98, stroke_color=AMBER, stroke_width=3).move_to([-4.15, y1 + 0.02, 0])
        p_r = RoundedRectangle(corner_radius=0.06, width=0.80, height=0.20,
                               fill_color=AMBER, fill_opacity=0.98, stroke_color=AMBER, stroke_width=3).move_to([-1.45, y1 + 0.02, 0])
        return VGroup(gel, body, p_l, p_r)

    def _mk():
        rp = np.sin(ripple_t.get_value() * 2.4)
        s = 0.38 + 0.04 * rp
        gel, _, _ = build_gel_group(x0, x1, y0, y1, nx=8, ny=4, pads=pads,
                                    strength=s, sigma=0.72, show_beads=True,
                                    bead_seed=55, bead_n=12, bead_r=0.065)
        body = make_crawling_cell_body(-2.8, y1 + 0.02, half_l=1.35, height=1.18, ripple=rp, color=CELL_COL)
        p_l = RoundedRectangle(corner_radius=0.06, width=0.80, height=0.20,
                               fill_color=AMBER, fill_opacity=0.98, stroke_color=AMBER, stroke_width=3).move_to([-4.15, y1 + 0.02, 0])
        p_r = RoundedRectangle(corner_radius=0.06, width=0.80, height=0.20,
                               fill_color=AMBER, fill_opacity=0.98, stroke_color=AMBER, stroke_width=3).move_to([-1.45, y1 + 0.02, 0])
        return VGroup(gel, body, p_l, p_r)

    return always_redraw(_mk)


PREDICT_Q = "Tighter grip: faster crawling, or slower?"
PREDICT_CARD = {"left": 0.55, "y": 0.35, "size": 34, "max_w": 5.5}


class S08ColPredict(SpokenScene):
    """College: pads widen and brighten; question card appears on right."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        t_rip = ValueTracker(0.0)
        cell_grp = make_predict_cell_group(t_rip)
        q = question_card(PREDICT_Q, **PREDICT_CARD)
        card_box = SurroundingRectangle(q.question, color=GOLD, stroke_width=3, buff=0.28, corner_radius=0.16)
        lbl_grip = T("tighter grip pads", size=28, color=AMBER, weight=BOLD).move_to([-2.8, 1.35, 0])

        self.add(badge, cell_grp, tag)

        self.at("focal adhesions grip")
        self.play(FadeIn(lbl_grip), t_rip.animate.set_value(2.5), run_time=2.2, rate_func=linear)

        self.at("will it crawl faster")
        self.play(Create(card_box), FadeIn(q.question), t_rip.animate.set_value(4.5), run_time=1.8, rate_func=linear)
        self.finish()


class S09Pause(PredictPause):
    """4.5 s silent PredictPause: gentle front-edge ripple + slight bead drift. No answer shown."""
    QUESTION = PREDICT_Q
    OPTIONS = ()
    CARD = PREDICT_CARD
    SECONDS = 4.5
    RING_AT = (5.7, -2.25, 0)

    def backdrop(self):
        t_rip = ValueTracker(0.0)
        t_rip.add_updater(lambda m, dt: m.increment_value(dt))
        self.add(t_rip)
        lbl_grip = T("tighter grip pads", size=28, color=AMBER, weight=BOLD).move_to([-2.8, 1.35, 0])
        q = question_card(PREDICT_Q, **PREDICT_CARD)
        card_box = SurroundingRectangle(q.question, color=GOLD, stroke_width=3, buff=0.28, corner_radius=0.16)
        return VGroup(level_badge(2), make_predict_cell_group(t_rip), lbl_grip, card_box, scope_tag("schematic"))


class S10ColAnswer(SpokenScene):
    """College: rear pads linger causing tail lag, then side-by-side race: normal grip vs tight grip."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        # Part 1: Tight-grip cell showing tail lag
        t_lag = ValueTracker(0.0)
        lag_rig = make_crawling_rig(t_lag, base_y=-0.65, x0=-5.4, x1=5.4, bead_seed=55,
                                    grip_tight=True, force_arrows=False, show_shifts=False)
        lbl_rear = T("rear pad resists release → tail lags", size=30, color=AMBER, weight=BOLD).move_to([0.9, 2.05, 0])

        self.add(badge, lag_rig, tag)

        self.at("the front needs grip")
        self.play(t_lag.animate.set_value(0.38), run_time=1.4, rate_func=smooth)

        self.at("the rear must let go")
        self.play(FadeIn(lbl_rear), t_lag.animate.set_value(0.68), run_time=1.8, rate_func=smooth)

        self.at("tight grip resists")
        self.play(t_lag.animate.set_value(1.0), run_time=2.1, rate_func=smooth)

        # Part 2: Side-by-side matched cells for the same stopwatch interval
        t_race = ValueTracker(0.0)
        sw_ang = ValueTracker(0.0)
        sw = make_stopwatch(center=[4.9, 2.15, 0], radius=0.40, angle_tracker=sw_ang)
        sw.layout_ok = True

        lane_n_y = 0.25
        lane_t_y = -1.45
        start_x = -4.3
        dist_n = 7.4
        dist_t = 3.8

        lab_n = T("normal grip", size=30, color=CELL_COL, weight=BOLD).move_to([-4.3, lane_n_y + 0.72, 0], aligned_edge=LEFT)
        lab_t = T("tight grip", size=30, color=AMBER, weight=BOLD).move_to([-4.3, lane_t_y + 0.72, 0], aligned_edge=LEFT)
        start_line = DashedLine([start_x, lane_t_y - 0.65, 0], [start_x, lane_n_y + 0.55, 0],
                                color=TEXT, stroke_width=2.5, dash_length=0.12)

        def _race():
            u = float(np.clip(t_race.get_value(), 0.0, 1.0))
            xn = start_x + dist_n * u
            xt = start_x + dist_t * u
            g = VGroup()
            if u > 0.03:
                g.add(DashedLine([start_x, lane_n_y, 0], [xn, lane_n_y, 0], color=TRACK_COL, stroke_width=4.5, dash_length=0.16))
                g.add(DashedLine([start_x, lane_t_y, 0], [xt, lane_t_y, 0], color=TRACK_COL, stroke_width=4.5, dash_length=0.16))
            g.add(make_cell([xn, lane_n_y, 0], rx=0.34, color=CELL_COL))
            g.add(make_cell([xt, lane_t_y, 0], rx=0.34, color=CELL_COL))
            # Tight cell shows thicker amber pad underside
            g.add(RoundedRectangle(corner_radius=0.04, width=0.58, height=0.12,
                                   fill_color=AMBER, fill_opacity=0.95, stroke_width=0).move_to([xt, lane_t_y - 0.30, 0]))
            return g

        race_live = always_redraw(_race)
        eq_tag = T("speed = distance / time  (illustrative, schematic)", size=26, color=TEXT).move_to([-0.5, -2.75, 0])

        self.at("less distance in the same time")
        self.play(FadeOut(lag_rig), FadeOut(lbl_rear), run_time=0.25)
        self.play(FadeIn(start_line), FadeIn(lab_n), FadeIn(lab_t), FadeIn(race_live),
                  FadeIn(sw), FadeIn(eq_tag), run_time=0.4)
        self.play(t_race.animate.set_value(1.0), sw_ang.animate.set_value(PI * 1.6), run_time=2.2, rate_func=linear)
        self.finish()


class S11GradRescue(SpokenScene):
    """Graduate: hex hops on 'what could fool'. 3 side-by-side wells + damage? + rescue control + unclear outcome."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        dish = make_dish(center=(0.0, -0.35, 0), w=12.0, h=4.2, n_wells=3)
        wc = dish.well_centers
        l0 = T("untreated", size=28, color=TEXT, weight=BOLD).move_to([wc[0][0], dish.outer.get_top()[1] - 0.36, 0])
        l1 = T("link blocked", size=28, color=AMBER, weight=BOLD).move_to([wc[1][0], dish.outer.get_top()[1] - 0.36, 0])
        l2 = T("rescue", size=28, color=MINT, weight=BOLD).move_to([wc[2][0], dish.outer.get_top()[1] - 0.36, 0])

        t_w = ValueTracker(1.0)
        h_ok, c_ok = compute_clump_traj(n_cells=9, n_steps=35, seed=71, half_w=1.3, half_h=1.1, attract=0.088)
        h_bl, c_bl = compute_clump_traj(n_cells=9, n_steps=35, seed=71, half_w=1.3, half_h=1.1, attract=0.015)
        w0 = build_clump_well_updater(wc[0] + DOWN * 0.1, h_ok, c_ok, t_w, cell_r=0.19)
        w1 = build_clump_well_updater(wc[1] + DOWN * 0.1, h_bl, c_bl, t_w, cell_r=0.19)

        self.add(badge, dish, l0, l1, l2, w0, w1, tag)

        # Exact hop cue from TASK.md
        self.at("what could fool")
        badge.hop_to(self, 3, run_time=0.6)

        dmg_chip = boxed_label("damage?", color=FORCE_COL, size=26, pad=0.16).move_to([wc[1][0], dish.outer.get_bottom()[1] + 0.42, 0])
        self.at("harming cells")
        self.play(FadeIn(dmg_chip), run_time=0.55)

        # Rescue control: AMBER linker drops into rescue well & cells clump
        t_res = ValueTracker(0.0)
        h_res, c_res = compute_clump_traj(n_cells=9, n_steps=35, seed=73, half_w=1.3, half_h=1.1, attract=0.088)
        w2 = build_clump_well_updater(wc[2] + DOWN * 0.1, h_res, c_res, t_res, cell_r=0.19)
        drop_block = RoundedRectangle(corner_radius=0.05, width=0.52, height=0.28,
                                      fill_color=AMBER, fill_opacity=0.95, stroke_color=AMBER, stroke_width=2.5).move_to([wc[2][0], wc[2][1] + 1.0, 0])

        self.at("restores the link")
        self.play(FadeIn(drop_block), run_time=0.25)
        self.play(drop_block.animate.move_to(wc[2] + DOWN * 0.1), run_time=0.55)
        self.play(FadeOut(drop_block), FadeIn(w2), run_time=0.25)

        chk = make_check([wc[2][0] - 1.52, dish.outer.get_bottom()[1] + 0.42, 0], size=0.38)
        sup_txt = T("supports link role", size=24, color=MINT, weight=BOLD).move_to([wc[2][0] - 1.18, dish.outer.get_bottom()[1] + 0.42, 0], aligned_edge=LEFT)

        self.at("if clumping returns")
        self.play(t_res.animate.set_value(1.0), run_time=1.4, rate_func=smooth)
        self.play(Create(chk), FadeIn(sup_txt), run_time=0.55)

        # If not: small separate outcome panel
        unc_box = RoundedRectangle(corner_radius=0.14, width=4.6, height=1.15,
                                   stroke_color=GREY, stroke_width=2.5,
                                   fill_color=DISH_FILL, fill_opacity=0.98).move_to([3.35, 2.7, 0])
        unc_dots = VGroup(
            make_cell([1.62, 2.7, 0], rx=0.14),
            make_cell([2.10, 2.88, 0], rx=0.14),
            make_cell([2.02, 2.48, 0], rx=0.14),
        )
        unc_txt = T("cause unclear", size=26, color=TEXT, weight=BOLD).move_to([2.62, 2.7, 0], aligned_edge=LEFT)
        unc_grp = VGroup(unc_box, unc_dots, unc_txt)

        self.at("if not")
        self.play(FadeIn(unc_grp), run_time=0.65)
        self.finish()


class S12GradLimits(SpokenScene):
    """Graduate: three sequential limit chips over matching schematic pictures."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # 1. Clump with zoom ring + '?' -> force per contact?
        c_pos = [np.array([-0.5, 0.25, 0]), np.array([0.5, 0.25, 0]), np.array([0.0, -0.55, 0])]
        clump = VGroup(*[make_cell(p, rx=0.48, color=CELL_COL) for p in c_pos])
        glow = Dot([0, 0.25, 0], radius=0.35, color=AMBER, fill_opacity=0.75, stroke_width=0)
        zring = Circle(radius=0.62, stroke_color=AMBER, stroke_width=4).move_to([0, 0.25, 0])
        q1 = T("?", size=56, color=GOLD, weight=BOLD).next_to(zring, UP, buff=0.18)
        l1 = boxed_label("force per contact?", color=AMBER, size=30).move_to([0, -2.15, 0])
        g1 = VGroup(glow, clump, zring, q1, l1)

        # 2. Beaded gel with hollow + filled WHITE beads and CORAL arrows -> estimate from model
        pads = [(-1.35, -0.3, +1.0, 1.0), (1.35, -0.3, -1.0, 1.0)]
        gel, r_pts, c_pts = build_gel_group(-3.6, 3.6, -1.8, -0.3, nx=9, ny=4, pads=pads,
                                            strength=0.40, sigma=0.75, show_beads=True, bead_seed=88, bead_n=14)
        hollows = VGroup(*[Circle(radius=0.07, stroke_color=BEAD_COL, stroke_width=2.2).move_to(r) for r in r_pts])
        fa1 = Arrow([-1.35, 0.05, 0], [-0.45, 0.05, 0], buff=0, color=FORCE_COL, stroke_width=6)
        fa2 = Arrow([1.35, 0.05, 0], [0.45, 0.05, 0], buff=0, color=FORCE_COL, stroke_width=6)
        l2 = boxed_label("estimate from model", color=FORCE_COL, size=30).move_to([0, -2.55, 0])
        g2 = VGroup(gel, hollows, fa1, fa2, l2)

        # 3. Violet-rimmed cells finishing dashed SKY track + '?' -> what they become?
        tr = DashedLine([-3.5, 0.0, 0], [2.2, 0.0, 0], color=TRACK_COL, stroke_width=4, dash_length=0.16)
        vcells = VGroup(make_cell([2.2, 0.45, 0], rx=0.36, dye=True), make_cell([2.6, -0.45, 0], rx=0.36, dye=True))
        q3 = T("?", size=56, color=GOLD, weight=BOLD).move_to([3.55, 0.0, 0])
        l3 = boxed_label("what they become?", color=DYE_COL, size=30).move_to([0, -2.15, 0])
        g3 = VGroup(tr, vcells, q3, l3)

        self.add(badge, g1, tag)

        self.at("clumping doesn't measure")
        self.play(Indicate(zring, color=GOLD, scale_factor=1.10), run_time=0.9)

        self.at("gel forces are model estimates")
        self.play(FadeOut(g1), run_time=0.2)
        self.play(FadeIn(g2), run_time=0.35)
        self.play(Indicate(fa1, color=FORCE_COL), Indicate(fa2, color=FORCE_COL), run_time=0.7)

        # Note: words.json transcribes "Dye" as "Die", so cue on "shows travel"
        self.at("shows travel")
        self.play(FadeOut(g2), run_time=0.2)
        self.play(FadeIn(g3), run_time=0.35)
        self.play(Indicate(q3, color=GOLD, scale_factor=1.15), run_time=0.7)
        self.finish()


def make_graft_strip(y, cell_dashed=False, tissue_dashed=False, label="", move_t=None):
    """One schematic tissue strip with transplanted cells."""
    w, h = 5.4, 1.15
    cx = -1.25
    if tissue_dashed:
        fill_r = Rectangle(width=w, height=h, fill_color=SUB_COL, fill_opacity=0.16, stroke_width=0).move_to([cx, y, 0])
        outline = DashedVMobject(Rectangle(width=w, height=h, stroke_color=SUB_COL, stroke_width=3),
                                 num_dashes=26, dashed_ratio=0.58).move_to([cx, y, 0])
        strip = VGroup(fill_r, outline)
    else:
        strip = Rectangle(width=w, height=h, fill_color=SUB_COL, fill_opacity=0.16,
                          stroke_color=SUB_COL, stroke_width=3).move_to([cx, y, 0])

    if move_t is None:
        cells = VGroup(
            make_cell([cx - 1.9, y, 0], rx=0.26, dashed=cell_dashed),
            make_cell([cx - 1.25, y + 0.14, 0], rx=0.24, dashed=cell_dashed),
        )
        g = VGroup(strip, cells)
    else:
        def _mv():
            u = float(np.clip(move_t.get_value(), 0.0, 1.0))
            dx = 2.65 * u
            gg = VGroup()
            if u > 0.05:
                gg.add(DashedLine([cx - 1.9, y, 0], [cx - 1.9 + dx, y, 0],
                                  color=TRACK_COL, stroke_width=3.5, dash_length=0.12))
            gg.add(make_cell([cx - 1.9 + dx, y, 0], rx=0.26, dashed=cell_dashed))
            gg.add(make_cell([cx - 1.25 + dx, y + 0.14, 0], rx=0.24, dashed=cell_dashed))
            return gg
        g = VGroup(strip, always_redraw(_mv))

    if label:
        lab = T(label, size=24, color=TEXT).move_to([3.3, y, 0], aligned_edge=LEFT)
        g.add(lab)
    return g


class S13GradGraft(SpokenScene):
    """Graduate: grafts lift cells between GRAY strips, then 3 strips compare cell vs tissue role."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Key legend (solid = normal, dashed = gene disabled)
        leg_s = T("solid = normal   |   dashed = gene disabled", size=24, color=TEXT).move_to([1.3, 2.75, 0])

        # Opening transplant animation
        src_strip = Rectangle(width=4.4, height=1.2, fill_color=SUB_COL, fill_opacity=0.18,
                              stroke_color=SUB_COL, stroke_width=3).move_to([-2.7, 0.3, 0])
        dst_strip = Rectangle(width=4.4, height=1.2, fill_color=SUB_COL, fill_opacity=0.18,
                              stroke_color=SUB_COL, stroke_width=3).move_to([2.7, 0.3, 0])
        graft_cells = VGroup(make_cell([-2.7, 0.35, 0], rx=0.26, dashed=True),
                             make_cell([-2.1, 0.18, 0], rx=0.24, dashed=True))
        graft_lbl = T("graft = transplant", size=28, color=GOLD, weight=BOLD).move_to([0.0, -1.05, 0])
        intro = VGroup(src_strip, dst_strip, graft_cells, graft_lbl)

        self.add(badge, leg_s, src_strip, dst_strip, graft_cells, tag)

        # Note: transcript says "graphs" for "grafts"; cue on "ask where it acts"
        self.at("ask where it acts")
        self.play(FadeIn(graft_lbl), graft_cells.animate(path_arc=-0.9).move_to([1.8, 0.3, 0]), run_time=1.25)

        # Three strips appear in turn
        t_check = ValueTracker(0.0)
        strip1 = make_graft_strip(1.05, cell_dashed=True, tissue_dashed=False, label="")
        strip2 = make_graft_strip(-0.45, cell_dashed=False, tissue_dashed=True, label="")
        strip3 = make_graft_strip(-1.95, cell_dashed=False, tissue_dashed=False, label="", move_t=t_check)
        chk3 = make_check([1.95, -1.95, 0], size=0.40)
        lbl3 = T("check: grafting works", size=24, color=MINT, weight=BOLD).move_to([2.35, -1.95, 0], aligned_edge=LEFT)

        self.at("move mutant cells")
        self.play(FadeOut(intro), FadeIn(strip1), run_time=0.6)

        self.at("normal cells into mutant")
        self.play(FadeIn(strip2), run_time=0.6)

        self.at("normal into normal")
        self.play(FadeIn(strip3), run_time=0.45)
        self.play(t_check.animate.set_value(1.0), Create(chk3), FadeIn(lbl3), run_time=1.35)

        # Possible outcomes
        out1 = T("suggests cell role", size=26, color=AMBER, weight=BOLD).move_to([1.95, 1.05, 0], aligned_edge=LEFT)
        out2 = T("suggests tissue role", size=26, color=TRACK_COL, weight=BOLD).move_to([1.95, -0.45, 0], aligned_edge=LEFT)

        self.at("if mutant cells stall")
        self.play(FadeIn(out1), run_time=0.55)

        self.at("if normal cells stall")
        self.play(FadeIn(out2), run_time=0.55)
        self.finish()


class S14GradEnabled(SpokenScene):
    """Graduate: dish dims softly left; three small schematic objects pop in one per clause."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        dish = make_dish(center=(-3.2, -0.35, 0), w=5.1, h=3.4, n_wells=3).set_opacity(0.45)
        wc = dish.well_centers
        mini_cells = VGroup(
            make_cell(wc[0] + [-0.2, 0.1, 0], rx=0.17, fill_opacity=0.45),
            make_cell(wc[1], rx=0.20, fill_opacity=0.45),
            make_cell(wc[2] + [0, -0.2, 0], rx=0.17, fill_opacity=0.45),
        )
        carried = VGroup(dish, mini_cells)

        # 1. Geometric 4-block AMBER chain
        ch = make_anchor_chain(center=[2.6, 0.2, 0], scale=1.15, blocked=False, labels=False)
        l_ch = T("anchoring chains", size=30, color=AMBER, weight=BOLD).next_to(ch, DOWN, buff=0.55)
        obj1 = VGroup(ch, l_ch)

        # 2. Curved GRAY tissue arc with sideways dashed SKY track curving inside the arc
        arc_center = np.array([2.6, -1.65, 0.0])
        arc_r = 2.15
        arc_a0 = PI * 0.24
        arc_da = PI * 0.52
        arc_bg = Arc(radius=arc_r, start_angle=arc_a0, angle=arc_da, arc_center=arc_center,
                     stroke_color=SUB_COL, stroke_width=34)
        tr_s = DashedVMobject(
            Arc(radius=arc_r, start_angle=arc_a0 + 0.07, angle=arc_da - 0.14, arc_center=arc_center,
                stroke_color=TRACK_COL, stroke_width=4.5),
            num_dashes=10, dashed_ratio=0.58
        )
        end_ang = arc_a0 + 0.07
        sc = make_cell(arc_center + arc_r * np.array([np.cos(end_ang), np.sin(end_ang), 0.0]), rx=0.22)
        l_arc = T("sideways neuron migration", size=28, color=TRACK_COL, weight=BOLD).move_to([2.6, -0.85, 0])
        obj2 = VGroup(arc_bg, tr_s, sc, l_arc)

        # 3. TEAL cell on beaded gel with GRAY cable sliding rearward & CORAL arrows
        t_cab = ValueTracker(0.0)
        gel, _, _ = build_gel_group(0.6, 4.6, -1.15, -0.25, nx=6, ny=3,
                                    pads=[(1.8, -0.25, +1.0, 0.9), (3.4, -0.25, -1.0, 0.9)],
                                    strength=0.28, sigma=0.65, show_beads=True, bead_seed=91, bead_n=8)
        body = make_crawling_cell_body(2.6, -0.23, half_l=1.05, height=0.88, color=CELL_COL)
        fa1 = Arrow([1.7, -0.45, 0], [2.35, -0.45, 0], buff=0, color=FORCE_COL, stroke_width=5)
        fa2 = Arrow([3.5, -0.45, 0], [2.85, -0.45, 0], buff=0, color=FORCE_COL, stroke_width=5)
        cab = always_redraw(lambda: Line(
            [2.05 - 0.35 * t_cab.get_value(), 0.15, 0],
            [3.25 - 0.35 * t_cab.get_value(), 0.15, 0],
            stroke_color=SUB_COL, stroke_width=7
        ))
        l_f = T("forces and internal motion", size=28, color=FORCE_COL, weight=BOLD).move_to([2.6, -1.75, 0])
        obj3 = VGroup(gel, body, cab, fa1, fa2, l_f)

        self.add(badge, carried, tag)

        self.at("anchoring chains")
        self.play(FadeIn(obj1, scale=0.92), run_time=0.6)

        self.at("sideways neuron migration")
        self.play(FadeOut(obj1), run_time=0.2)
        self.play(FadeIn(obj2, scale=0.92), run_time=0.35)

        self.at("cell forces to internal motion")
        self.play(FadeOut(obj2), run_time=0.2)
        self.play(FadeIn(obj3, scale=0.92), run_time=0.35)
        self.play(t_cab.animate.set_value(1.0), run_time=1.3, rate_func=linear)
        self.finish()


class S15Close(SpokenScene):
    """Close scene: corner badge grows into full HopLadder at frame left (here=3); dish cycles right."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Full HopLadder at frame left (compact spacing so all 4 rungs fit cleanly)
        rungs = [
            {"level": "Grade 7"},
            {"level": "High school"},
            {"level": "College"},
            {"level": "Graduate"},
        ]
        lad = HopLadder(rungs, here=3, x=-5.65, y_bottom=-2.45, spacing=1.35, text_w=6.7,
                        hex_h=0.72, level_size=22, title_size=24)

        # Single schematic dish at frame right cycling through focus stations
        dish = make_dish(center=(4.25, -0.35, 0), w=3.8, h=3.6, n_wells=1)
        dc = dish.well_centers[0]

        st_stick = VGroup(
            Dot(dc, radius=0.46, color=AMBER, fill_opacity=0.72, stroke_width=0),
            make_cell(dc + [-0.34, 0.16, 0], rx=0.30),
            make_cell(dc + [0.34, 0.16, 0], rx=0.30),
            make_cell(dc + [0.0, -0.36, 0], rx=0.30),
            T("stick", size=30, color=AMBER, weight=BOLD).move_to([dc[0], dish.outer.get_top()[1] - 0.42, 0]),
        )
        gel, _, _ = build_gel_group(dc[0] - 1.55, dc[0] + 1.55, dc[1] - 1.25, dc[1] - 0.15,
                                    nx=6, ny=3, pads=[(dc[0] - 0.65, dc[1] - 0.15, +1.0, 1.0),
                                                      (dc[0] + 0.65, dc[1] - 0.15, -1.0, 1.0)],
                                    strength=0.35, sigma=0.62, show_beads=True, bead_seed=12, bead_n=8)
        st_pull = VGroup(
            gel,
            make_crawling_cell_body(dc[0], dc[1] - 0.14, half_l=0.90, height=0.72, color=CELL_COL),
            T("pull", size=30, color=TEXT, weight=BOLD).move_to([dc[0], dish.outer.get_top()[1] - 0.42, 0]),
        )
        st_travel = VGroup(
            DashedLine([dc[0] - 1.15, dc[1] - 0.3, 0], [dc[0] + 0.90, dc[1] + 0.25, 0],
                       color=TRACK_COL, stroke_width=4, dash_length=0.14),
            make_cell([dc[0] + 0.90, dc[1] + 0.25, 0], rx=0.30),
            T("travel", size=30, color=TRACK_COL, weight=BOLD).move_to([dc[0], dish.outer.get_top()[1] - 0.42, 0]),
        )
        st_ctrl = VGroup(
            make_check(dc + UP * 0.1, size=0.85, stroke_width=8),
            T("controls", size=30, color=MINT, weight=BOLD).move_to([dc[0], dish.outer.get_top()[1] - 0.42, 0]),
        )

        self.add(badge, dish, tag)

        # Exact cues from TASK.md:
        # rung 0 on "scientists", rung 1 on "living", rung 2 on "stick", rung 3 on "and"
        self.at("scientists")
        r0 = lad.fill(0, "A test track for living cells")
        self.play(ReplacementTransform(badge, lad), FadeIn(r0), run_time=0.65)

        self.at("living")
        r1 = lad.fill(1, "Clumps, beaded gels, and membrane dye")
        self.play(FadeIn(r1), run_time=0.45)

        self.at("stick")
        r2 = lad.fill(2, "Tighter grip can slow crawling")
        self.play(FadeIn(r2), FadeIn(st_stick), run_time=0.45)

        self.at("pull")
        self.play(FadeOut(st_stick), run_time=0.18)
        self.play(FadeIn(st_pull), run_time=0.25)

        self.at("and")
        r3 = lad.fill(3, "Controls help test the cause")
        self.play(FadeIn(r3), run_time=0.35)

        self.at("travel")
        self.play(FadeOut(st_pull), run_time=0.18)
        self.play(FadeIn(st_travel), run_time=0.25)

        self.at("controls")
        self.play(FadeOut(st_travel), run_time=0.18)
        self.play(FadeIn(st_ctrl), run_time=0.30)
        self.finish()


class S16End(EndCard):
    LINE = "Scientists watch living cells stick, pull, and travel, then use controls to test why."
