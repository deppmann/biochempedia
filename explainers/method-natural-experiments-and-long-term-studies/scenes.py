"""
Natural Experiments and Long-Term Field Studies — STEMhop ladder film (15 scenes)

COLOUR MAP (one colour per concept for the whole film)
  TEAL    (#3FB8C0)  = Valley A (affected / burned site)
  PURPLE  (#A78BFA)  = Valley B (unburned comparison site)
  GREEN   (#83C167)  = Living plants / plant cover
  ORANGE  (#F2994A)  = Fire and its estimated effect
  BLUE    (#58C4DD)  = Shared weather (reserved; kept distinct from TEAL and PURPLE)
  RED     (#FC6255)  = Warning, unresolved rival, confounder / investigate marker
  GOLD    (#D4A843)  = Level ladder badge highlight & predict question / countdown
  TEXT    (#E8EAF0)  = Labels, arrows, sampling frames, text
  GREY    (#8B93A1)  = Neutral stream, camera, year ticks, axes, schematic tag
  CHARRED (#4A4E57)  = Burned plant cover (dark charred gray)

ONE WORLD CARRIED
  A schematic cross-section of a wild valley (TEAL hillside = Valley A) beside a
  matching valley (PURPLE hillside = Valley B), with GREEN living plant cover patches
  on the valley floor. Over the film it becomes a time-lapse sequence, a paired
  natural experiment, a long-term sampling timeline, a top-down plant-cover grid,
  a before/after plant-cover plot (0–100%), a confounder/multi-pair check, and
  finally returns beside the full HopLadder at close.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from)
  s00_g7_hook      Year tracker advances 0..8; GREEN plant-cover patches shrink/spread
                   from a fixed-seed cover series while a lab-flask outline dissolves.
  s02_g7_timelapse Camera locks on; 8 yearly snapshot frames stack with computed GREEN
                   cover fractions (year 3 = odd sparse 20%); odd frame pulls out, then
                   slides back as frames flip through in chronological order.
  s03_hs_natural   Hex hops Grade 7->High school; Valley A shifts left and Valley B
                   slides in; ORANGE fire wave sweeps A's floor turning GREEN to charred
                   GRAY while B's cover keeps shifting from a live tracker; dashed TEAL
                   ghost links B to A's unburned state.
  s04_hs_longterm  Timeline cursor advances tick by tick across Before/After fire;
                   identical sampling squares drop onto both valleys every year; before-
                   fire squares vanish and return with a RED 'started alike?' warning.
  s05_hs_uses      Paired-valley timeline shrinks left; 3 icons animate in sequence
                   (sprout growing beside charred log, rising weather-station line,
                   falling clipboard tally line), each retiring before the next.
  s06_col_readout  Hex hops High school->College; top-down cover grids update from live
                   ValueTrackers (covered ground area = %); grids transition to the
                   computed plant-cover plot as both traces grow near 80% before fire.
  s07_col_predict  Post-fire traces draw smoothly from ValueTrackers: A 80%->50%,
                   B 80%->70%, with dots and percentage labels pinned to the same coords.
  s09_col_answer   Step-by-step arithmetic swaps beside the plot while corresponding
                   dots pulse: 80−50=30, 80−70=10, 30−10=20 with an ORANGE bracket
                   spanning 70% down to 50%.
  s10_grad_controls Hex hops College->Graduate; pre-fire traces run parallel (check),
                   then morph to diverge (RED '!'), clear to contrasting soil layers
                   feeding arrows to 'fire risk' and 'plant cover', then clear to 3
                   mini valley-pair plots (pair 3 gets RED '?' 'investigate').
  s11_grad_limits  ORANGE bracket (70%->50%) sits on the plot; soil layers appear
                   ('measured'); bracket smoothly shrinks to a smaller illustrative
                   'Adjusted estimate' ('schematic'); RED '?' 'Unmeasured factors' joins.
  s12_grad_enabled Paired-valley timeline left; 3 icons animate in sequence (diverging
                   trait lines, bare->grass->shrub succession patch, local poleward
                   map-grid shift arrows), no ORANGE anywhere.
  s13_close        Corner level badge expands into the full HopLadder (here=3) beside
                   the carried Valley A / Valley B comparison; rungs fill in bottom->top
                   on single-word cues.
"""

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ film palette
PURPLE = "#A78BFA"
ORANGE = "#F2994A"
CHARRED = "#4A4E57"
SOIL_A = "#6E5849"
SOIL_B = "#8A7A68"
STREAM_COLOR = GREY

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ level badge
def level_badge(level_index):
    """Mini hop ladder inside x -6.3..-3.6, y 1.7..3.5.

    Returns a VGroup with attributes:
      .ladder_x, .rungs_y, .hex, .gold, .label, .level_index
    """
    x = -5.88
    half = 0.22
    y0 = 1.86
    spacing = 0.38
    rungs_y = [y0 + i * spacing for i in range(4)]

    rails = VGroup(
        Line([x - half, y0 - 0.14, 0], [x - half, rungs_y[-1] + 0.38, 0], color=TEXT, stroke_width=3.2),
        Line([x + half, y0 - 0.14, 0], [x + half, rungs_y[-1] + 0.38, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x - half, ry, 0], [x + half, ry, 0], color=TEXT, stroke_width=4.0)
        for ry in rungs_y
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold = Line([x - half * 0.8, rungs_y[level_index], 0],
                [x + half * 0.8, rungs_y[level_index], 0],
                color=GOLD, stroke_width=4.5)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hx = hex_mascot(0.36)
    hx.move_to([x, rungs_y[level_index] + hx.height / 2 + 0.02, 0])
    hx.layout_ok = True

    lbl = T(LEVEL_NAMES[level_index], size=28, color=GOLD, weight=BOLD)
    # Keep level name comfortably inside x <= -3.6
    if lbl.width > 1.82:
        lbl.scale(1.82 / lbl.width)
    lbl.move_to([x + half + 0.18, y0 + 1.5 * spacing + 0.06, 0], aligned_edge=LEFT)
    lbl.layout_ok = True

    g = VGroup(rails, rungs, gold, hx, lbl)
    g.ladder_x = x
    g.rungs_y = rungs_y
    g.hex = hx
    g.gold = gold
    g.label = lbl
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung, gold sliding up, label swapping, subtle 1.3x pop."""
    old_lbl = badge.label
    new_lbl = T(LEVEL_NAMES[new_level], size=28, color=GOLD, weight=BOLD)
    if new_lbl.width > 1.82:
        new_lbl.scale(1.82 / new_lbl.width)
    new_lbl.move_to(old_lbl.get_left(), aligned_edge=LEFT)
    new_lbl.layout_ok = True

    target_y = badge.rungs_y[new_level]
    target_hex = np.array([badge.ladder_x, target_y + badge.hex.height / 2 + 0.02, 0])

    badge.level_index = new_level
    badge.label = new_lbl

    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(target_hex),
        badge.gold.animate.move_to([badge.ladder_x, target_y, 0]),
        swap(old_lbl, new_lbl, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.play(
        badge.hex.animate.shift(DOWN * 0.04),
        run_time=0.14,
        rate_func=there_and_back,
    )


# ------------------------------------------------------------------ world builders
def _make_patch_defs(seed=7, n=18):
    """Deterministic grid of living-plant patch positions and radii in normalized coords ([-1, 1] x [0, 1])."""
    rng = np.random.default_rng(seed)
    xs = np.linspace(-0.82, 0.82, 6)
    ys = np.linspace(0.18, 0.78, 3)
    defs = []
    for y in ys:
        for x in xs:
            dx = rng.uniform(-0.07, 0.07)
            dy = rng.uniform(-0.07, 0.07)
            base_r = rng.uniform(0.08, 0.13)
            phase = rng.uniform(0, TAU)
            defs.append((float(x + dx), float(y + dy), float(base_r), float(phase)))
    return defs


PATCH_DEFS_A = _make_patch_defs(seed=7)
PATCH_DEFS_B = _make_patch_defs(seed=19)


def build_valley(outline_color=TEAL, width=4.6, height=2.5, center=ORIGIN, seed=7,
                 cover_frac=0.75, burned_frac=0.0, show_stream=True, patch_defs=None):
    """Build a schematic wild valley cross-section.

    Returns VGroup with attributes:
      .ridge, .floor, .stream, .patches, .outline_color, .width, .height, .center_pt
    """
    cx, cy = center[0], center[1]
    hw = width / 2
    hh = height / 2

    # Valley silhouette: steep hills on left & right dipping to a broad floor
    xs = np.linspace(-hw, hw, 48)
    nx = xs / hw  # -1..1
    # Smooth bowl shape with gentle ridges on both shoulders
    ys_ridge = cy - hh * 0.42 + hh * 1.15 * np.clip(np.abs(nx) - 0.18, 0, 1) ** 1.35 * 1.45
    ys_ridge += hh * 0.08 * np.sin(nx * 5.2 + (0.4 if seed == 7 else 1.8))

    pts = [[cx + x, y, 0] for x, y in zip(xs, ys_ridge)]
    ridge = VMobject(stroke_color=outline_color, stroke_width=4.5, fill_opacity=0)
    ridge.set_points_as_corners(pts)

    # Subtle filled valley floor zone
    floor_poly = Polygon(
        [cx - hw * 0.72, cy - hh * 0.42, 0],
        [cx + hw * 0.72, cy - hh * 0.42, 0],
        [cx + hw * 0.96, cy - hh * 0.95, 0],
        [cx - hw * 0.96, cy - hh * 0.95, 0],
        stroke_color=outline_color, stroke_width=0, fill_color=BG, fill_opacity=0.3
    )
    floor_line = Line(
        [cx - hw * 0.95, cy - hh * 0.95, 0],
        [cx + hw * 0.95, cy - hh * 0.95, 0],
        stroke_color=outline_color, stroke_width=2.5, stroke_opacity=0.6
    )

    stream = VGroup()
    if show_stream:
        s_pts = []
        for t in np.linspace(0, 1, 20):
            sx = cx + hw * (0.14 * np.sin(t * PI * 2.2) - 0.05)
            sy = cy - hh * 0.34 - t * hh * 0.60
            s_pts.append([sx, sy, 0])
        s_line = VMobject(stroke_color=STREAM_COLOR, stroke_width=4.5, stroke_opacity=0.85)
        s_line.set_points_as_corners(s_pts)
        stream.add(s_line)

    defs = patch_defs if patch_defs is not None else _make_patch_defs(seed=seed)
    patches = VGroup()
    n_burn = int(round(burned_frac * len(defs)))
    for i, (px, py, br, ph) in enumerate(defs):
        # Skip stream centerline slightly so patches sit cleanly beside stream
        if show_stream and abs(px) < 0.14:
            px = 0.24 if px >= 0 else -0.24
        wx = cx + px * hw * 0.78
        wy = cy - hh * 0.88 + py * hh * 0.56
        scale_r = max(0.28, np.sqrt(max(cover_frac, 0.05)))
        rx = br * width * 0.50 * scale_r
        ry = br * height * 0.34 * scale_r
        is_charred = (i < n_burn)
        col = CHARRED if is_charred else GREEN
        op = 0.75 if is_charred else 0.85
        el = Ellipse(width=max(0.06, rx * 2), height=max(0.04, ry * 2),
                     stroke_color=col, stroke_width=1.5, fill_color=col, fill_opacity=op)
        el.move_to([wx, wy, 0])
        el.layout_ok = True
        patches.add(el)

    g = VGroup(floor_poly, floor_line, stream, patches, ridge)
    g.ridge = ridge
    g.floor = floor_line
    g.stream = stream
    g.patches = patches
    g.outline_color = outline_color
    g.valley_w = width
    g.valley_h = height
    g.center_pt = np.array(center, dtype=float)
    return g


def build_soil_layer(center, width=4.6, height=0.55, color=SOIL_A, stripe_color=GREY, hatch_count=7):
    """Simple contrasting soil layer bar underneath a valley."""
    rect = Rectangle(width=width, height=height, stroke_color=stripe_color, stroke_width=2.0,
                     fill_color=color, fill_opacity=0.65).move_to(center)
    dashes = VGroup()
    xs = np.linspace(-width * 0.42, width * 0.42, hatch_count)
    for x in xs:
        y_off = 0.1 if int(round((x + 10) * 10)) % 2 == 0 else -0.1
        ln = Line(
            [center[0] + x - 0.14, center[1] + y_off, 0],
            [center[0] + x + 0.14, center[1] + y_off, 0],
            stroke_color=TEXT, stroke_width=1.6, stroke_opacity=0.35
        )
        ln.layout_ok = True
        dashes.add(ln)
    g = VGroup(rect, dashes)
    g.layout_ok = True
    return g


def build_mini_camera(pos):
    """GRAY camera on a tripod facing right."""
    tripod = VGroup(
        Line(pos + DOWN * 0.08, pos + DOWN * 0.72 + LEFT * 0.30, color=GREY, stroke_width=3.5),
        Line(pos + DOWN * 0.08, pos + DOWN * 0.72 + RIGHT * 0.30, color=GREY, stroke_width=3.5),
        Line(pos + DOWN * 0.08, pos + DOWN * 0.76, color=GREY, stroke_width=3.0),
    )
    body = RoundedRectangle(corner_radius=0.06, width=0.58, height=0.38,
                            stroke_color=TEXT, stroke_width=2.5, fill_color=GREY, fill_opacity=0.35).move_to(pos)
    lens = Polygon(
        body.get_right() + UP * 0.08,
        body.get_right() + RIGHT * 0.24 + UP * 0.16,
        body.get_right() + RIGHT * 0.24 + DOWN * 0.16,
        body.get_right() + DOWN * 0.08,
        stroke_color=TEXT, stroke_width=2.5, fill_color=GREY, fill_opacity=0.5
    )
    g = VGroup(tripod, body, lens)
    g.layout_ok = True
    return g


def build_snapshot_frame(cover_frac, year_label=None, width=1.65, height=1.18, outline=TEAL):
    """A single schematic time-lapse frame showing valley floor with GREEN cover area proportional to cover_frac."""
    border = RoundedRectangle(corner_radius=0.07, width=width, height=height,
                              stroke_color=TEXT, stroke_width=2.2, fill_color=BG, fill_opacity=0.96)
    hw, hh = width * 0.44, height * 0.34
    ridge_pts = [
        border.get_center() + [-hw, hh * 0.85, 0],
        border.get_center() + [-hw * 0.45, -hh * 0.15, 0],
        border.get_center() + [hw * 0.45, -hh * 0.15, 0],
        border.get_center() + [hw, hh * 0.85, 0],
    ]
    ridge = VMobject(stroke_color=outline, stroke_width=2.4)
    ridge.set_points_as_corners(ridge_pts)
    stream = Line(
        border.get_center() + [0, -hh * 0.18, 0],
        border.get_center() + [0, -hh * 0.92, 0],
        stroke_color=GREY, stroke_width=2.2
    )
    # Show living plant cover as GREEN floor patches proportional to cover_frac
    rng = np.random.default_rng(7)
    patches = VGroup()
    for i in range(6):
        side = -1 if i % 2 == 0 else 1
        row = i // 2
        px = side * (0.20 + 0.13 * (row % 2) + rng.uniform(-0.03, 0.03)) * width
        py = (-0.30 + 0.10 * row) * height
        r_scale = np.sqrt(max(cover_frac, 0.06))
        el = Ellipse(width=0.22 * r_scale * width, height=0.11 * r_scale * height,
                     stroke_width=0, fill_color=GREEN, fill_opacity=0.88)
        el.move_to(border.get_center() + [px, py, 0])
        el.layout_ok = True
        patches.add(el)

    g = VGroup(border, ridge, stream, patches)
    g.border = border
    g.ridge = ridge
    g.stream = stream
    g.patches = patches
    g.year_lbl = None
    if year_label:
        yl = T(year_label, size=22, color=GREY).next_to(border, DOWN, buff=0.08)
        g.add(yl)
        g.year_lbl = yl
    return g


def set_snapshot_opacity(sn, alpha, is_restore=False):
    """Adjust snapshot frame opacity WITHOUT filling the ridge VMobject with white."""
    anims = [
        sn.border.animate.set_stroke(opacity=alpha).set_fill(opacity=0.96 * alpha),
        sn.ridge.animate.set_stroke(opacity=alpha).set_fill(opacity=0.0),
        sn.stream.animate.set_stroke(opacity=alpha),
        sn.patches.animate.set_fill(opacity=0.88 * alpha),
    ]
    if sn.year_lbl is not None:
        anims.append(sn.year_lbl.animate.set_opacity(alpha))
    return anims


# ------------------------------------------------------------------ shared plot builder
def build_cover_plot(box=(-3.6, 4.35, -1.78, 1.68), x_fire=3.0, show_legend=True, show_fire_line=True):
    """Computed plant-cover (%) Plot, x = year (0..6), y = plant cover (%) (0..100)."""
    P = Plot(
        box=box,
        xr=(0, 6),
        yr=(0, 100),
        xticks=[0, 1, 2, 3, 4, 5, 6],
        yticks=[(0, "0"), (50, "50"), (70, "70"), (80, "80"), (100, "100")],
        xlabel="year",
        ylabel="plant cover (%)",
        color=GREY,
        size=22,
        label_size=24,
        stroke=3,
    )
    fire_line = VGroup()
    if show_fire_line:
        a, b = P.pt(x_fire, 0), P.pt(x_fire, 100)
        ln = DashedLine(a, b, color=ORANGE, stroke_width=3.5, dash_length=0.14)
        fl = T("fire in Valley A", size=22, color=ORANGE, weight=BOLD).next_to(b, UP, buff=0.10)
        fire_line.add(ln, fl)

    legend = VGroup()
    if show_legend:
        la = VGroup(Line(LEFT * 0.22, RIGHT * 0.22, color=TEAL, stroke_width=5),
                    T("Valley A", size=22, color=TEAL)).arrange(RIGHT, buff=0.12)
        lb = VGroup(Line(LEFT * 0.22, RIGHT * 0.22, color=PURPLE, stroke_width=5),
                    T("Valley B", size=22, color=PURPLE)).arrange(RIGHT, buff=0.12)
        legend.add(la, lb).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        legend.move_to([box[1] + 0.30, box[3] - 0.50, 0], aligned_edge=LEFT)

    return P, fire_line, legend


# Pre-fire series hovering near 80%, matching trends up to x=3 (fire)
def fn_pre_a(x):
    return 80.0 + 3.0 * np.sin(x * 1.45) - 0.4 * x


def fn_pre_b(x):
    return 80.0 + 2.6 * np.sin(x * 1.45) - 0.4 * x


# Post-fire linear drop segments (exact endpoints from script.json: 80->50, 80->70)
def fn_a_full(x):
    if x <= 3.0:
        return 80.0 + (fn_pre_a(x) - fn_pre_a(3.0)) * (1.0 - x / 3.0) if x < 3.0 else 80.0
    return 80.0 - 30.0 * np.clip((x - 3.0) / 2.5, 0.0, 1.0)


def fn_b_full(x):
    if x <= 3.0:
        return 80.0 + (fn_pre_b(x) - fn_pre_b(3.0)) * (1.0 - x / 3.0) if x < 3.0 else 80.0
    return 80.0 - 10.0 * np.clip((x - 3.0) / 2.5, 0.0, 1.0)


# Pre-fire series passing cleanly through exactly 80 at x=3, slightly separated so BOTH colors show
def pre_a_exact(x):
    return 80.0 + 2.8 * np.sin((x - 3.0) * 1.55) + 1.8 * (1.0 - x / 3.0)


def pre_b_exact(x):
    return 80.0 + 2.8 * np.sin((x - 3.0) * 1.55) - 1.8 * (1.0 - x / 3.0)


def post_a_exact(x):
    return 80.0 - 30.0 * np.clip((x - 3.0) / 2.5, 0.0, 1.0)


def post_b_exact(x):
    return 80.0 - 10.0 * np.clip((x - 3.0) / 2.5, 0.0, 1.0)


def full_a_exact(x):
    return pre_a_exact(x) if x <= 3.0 else post_a_exact(x)


def full_b_exact(x):
    return pre_b_exact(x) if x <= 3.0 else post_b_exact(x)


def diverging_pre_a(x):
    # Peels noticeably downward before the fire line at x=3
    return 80.0 - 18.0 * (1.0 - x / 3.0) + 2.5 * np.sin((x - 3.0) * 1.55)


def build_topdown_patch(color=TEAL, frac_tracker=None, size=2.3, center=ORIGIN, seed=7, label=""):
    """Top-down square patch showing plant cover as GREEN covered ground area."""
    border = Rectangle(width=size, height=size, stroke_color=color, stroke_width=4.0,
                       fill_color=BG, fill_opacity=0.85).move_to(center)
    n = 10
    cell = (size - 0.16) / n
    rng = np.random.default_rng(seed)
    order = rng.permutation(n * n)

    tiles = VGroup()
    tile_list = []
    start_x = center[0] - (size - 0.16) / 2 + cell / 2
    start_y = center[1] - (size - 0.16) / 2 + cell / 2
    for idx in range(n * n):
        r, c = divmod(idx, n)
        sq = Square(side_length=cell * 0.88, stroke_width=0, fill_color=GREEN, fill_opacity=0.88)
        sq.move_to([start_x + c * cell, start_y + r * cell, 0])
        sq.layout_ok = True
        tiles.add(sq)
        tile_list.append(sq)

    def _update_tiles(mob):
        f = float(np.clip(frac_tracker.get_value(), 0.0, 1.0)) if frac_tracker is not None else 0.8
        lit = int(round(f * n * n))
        for rank, idx in enumerate(order):
            tile_list[idx].set_fill(opacity=0.90 if rank < lit else 0.06,
                                    color=GREEN if rank < lit else GREY)

    _update_tiles(tiles)
    if frac_tracker is not None:
        tiles.add_updater(_update_tiles)

    g = VGroup(border, tiles)
    if label:
        lab = T(label, size=26, color=color, weight=BOLD).next_to(border, UP, buff=0.16)
        g.add(lab)
    g.border = border
    return g


def build_pair_timeline(center, scale=1.0):
    """Compact schematic paired-valley comparison beside two stacked timelines (used in s05, s12, s13).

    Top row: Valley A (TEAL) with its own timeline row.
    Bottom row: Valley B (PURPLE) with its own timeline row.
    A single shared orange dashed 'fire' line crosses BOTH timelines vertically, with
    'before' and 'after' placed strictly beneath the timelines so Left/Right never
    aligns Valley A under 'before' or Valley B under 'after'.
    """
    vw, vh = 1.65 * scale, 0.90 * scale
    vx = center[0] - 1.38 * scale
    ya = center[1] + 0.88 * scale
    yb = center[1] - 0.86 * scale

    va = build_valley(TEAL, width=vw, height=vh,
                      center=np.array([vx, ya, 0]),
                      seed=7, cover_frac=0.45, burned_frac=0.45,
                      show_stream=True, patch_defs=PATCH_DEFS_A)
    vb = build_valley(PURPLE, width=vw, height=vh,
                      center=np.array([vx, yb, 0]),
                      seed=19, cover_frac=0.72, burned_frac=0.0,
                      show_stream=True, patch_defs=PATCH_DEFS_B)
    la = T("Valley A", size=22, color=TEAL, weight=BOLD).next_to(va, UP, buff=0.08)
    lb = T("Valley B", size=22, color=PURPLE, weight=BOLD).next_to(vb, UP, buff=0.08)

    # Stacked horizontal timelines to the right of the valley icons
    tl_x0 = center[0] - 0.25 * scale
    tl_x1 = center[0] + 2.05 * scale
    tl_xm = (tl_x0 + tl_x1) / 2.0
    tl_ya = ya - 0.16 * scale
    tl_yb = yb - 0.16 * scale

    ax_a = Line([tl_x0, tl_ya, 0], [tl_x1, tl_ya, 0], color=TEAL, stroke_width=2.8)
    ax_b = Line([tl_x0, tl_yb, 0], [tl_x1, tl_yb, 0], color=PURPLE, stroke_width=2.8)
    fire_line = DashedLine(
        [tl_xm, tl_ya + 0.34 * scale, 0],
        [tl_xm, tl_yb - 0.26 * scale, 0],
        color=ORANGE, stroke_width=3.2, dash_length=0.11,
    )
    fire_lbl = T("fire", size=22, color=ORANGE, weight=BOLD).next_to(fire_line, UP, buff=0.06)

    lbl_b = T("before", size=22, color=GREY).move_to([(tl_x0 + tl_xm) / 2.0, tl_yb - 0.42 * scale, 0])
    lbl_a = T("after", size=22, color=GREY).move_to([(tl_xm + tl_x1) / 2.0, tl_yb - 0.42 * scale, 0])

    # Matching sample dots along both timelines (teal on A, purple on B)
    sample_xs = np.linspace(tl_x0 + 0.22 * scale, tl_x1 - 0.22 * scale, 4)
    dots_a = VGroup(*[Dot([sx, tl_ya, 0], radius=0.055 * scale, color=TEAL) for sx in sample_xs])
    dots_b = VGroup(*[Dot([sx, tl_yb, 0], radius=0.055 * scale, color=PURPLE) for sx in sample_xs])

    return VGroup(va, vb, la, lb, ax_a, ax_b, dots_a, dots_b, fire_line, fire_lbl, lbl_b, lbl_a)


def build_effect_bracket(P, x_pos, y_hi, y_lo, label_text="Estimated fire loss", color=ORANGE):
    """Vertical bracket between (x_pos, y_hi) and (x_pos, y_lo) on Plot P."""
    p_hi = P.pt(x_pos, y_hi)
    p_lo = P.pt(x_pos, y_lo)
    cap_w = 0.18
    stem = Line(p_hi, p_lo, color=color, stroke_width=5)
    top_cap = Line(p_hi + LEFT * cap_w, p_hi + RIGHT * cap_w, color=color, stroke_width=4)
    bot_cap = Line(p_lo + LEFT * cap_w, p_lo + RIGHT * cap_w, color=color, stroke_width=4)
    mid = (p_hi + p_lo) / 2
    lab = T(label_text, size=24, color=color, weight=BOLD).next_to(mid, RIGHT, buff=0.22)
    g = VGroup(stem, top_cap, bot_cap, lab)
    g.stem, g.label = stem, lab
    return g


# ------------------------------------------------------------------ scenes
class S00G7Hook(SpokenScene):
    def construct(self):
        # Wild valley cross-section filling most of the frame
        year_t = ValueTracker(0.0)
        cover_series = lambda t: 0.72 - 0.18 * np.sin(t * 0.65) - 0.03 * t

        valley = build_valley(TEAL, width=9.6, height=4.5, center=np.array([0, 0.25, 0]),
                              seed=7, cover_frac=cover_series(0.0), patch_defs=PATCH_DEFS_A)
        # Update patch sizes continuously from year_t
        base_widths = [el.width for el in valley.patches]
        base_heights = [el.height for el in valley.patches]
        def update_patches(mob):
            f = cover_series(year_t.get_value()) / cover_series(0.0)
            s = np.sqrt(np.clip(f, 0.25, 1.35))
            for i, el in enumerate(mob):
                ph = PATCH_DEFS_A[i][3]
                local_s = s * (1.0 + 0.10 * np.sin(year_t.get_value() * 1.1 + ph))
                c = el.get_center()
                el.stretch_to_fit_width(max(0.08, base_widths[i] * local_s))
                el.stretch_to_fit_height(max(0.06, base_heights[i] * local_s))
                el.move_to(c)
        valley.patches.add_updater(update_patches)

        # Neutral GRAY year ticks along bottom
        t_line = Line([-4.8, -2.55, 0], [4.8, -2.55, 0], color=GREY, stroke_width=3)
        ticks = VGroup(*[
            Line([-4.8 + i * 1.2, -2.68, 0], [-4.8 + i * 1.2, -2.42, 0], color=GREY, stroke_width=2.5)
            for i in range(9)
        ])
        cursor = always_redraw(lambda: Dot(
            [-4.8 + (year_t.get_value() / 8.0) * 9.6, -2.55, 0],
            radius=0.11, color=TEXT, stroke_color=GREY, stroke_width=2
        ))
        yr_lbl = counter("year {:.0f}", year_t, at=[0, -3.05, 0], size=26, color=GREY)

        # Erlenmeyer lab-flask outline that tries to enclose the valley and dissolves away
        # Always fill_opacity=0 so Manim never fills a chord-closed arc into a D-shape
        flask_body = VMobject(stroke_color=GREY, stroke_width=4.5, fill_opacity=0.0)
        flask_body.set_points_smoothly([
            [-0.78, 2.95, 0],
            [-0.78, 2.10, 0],
            [-1.12, 1.55, 0],
            [-3.45, -1.60, 0],
            [-3.20, -2.18, 0],
            [0.0, -2.22, 0],
            [3.20, -2.18, 0],
            [3.45, -1.60, 0],
            [1.12, 1.55, 0],
            [0.78, 2.10, 0],
            [0.78, 2.95, 0],
        ])
        flask_lip = RoundedRectangle(
            corner_radius=0.08, width=2.05, height=0.22,
            stroke_color=GREY, stroke_width=4.5, fill_opacity=0.0
        ).move_to([0.0, 3.00, 0])
        flask_ticks = VGroup(
            Line([1.55, -0.30, 0], [2.05, -0.30, 0], stroke_color=GREY, stroke_width=3.2),
            Line([2.05, -0.95, 0], [2.58, -0.95, 0], stroke_color=GREY, stroke_width=3.2),
            Line([2.52, -1.60, 0], [3.08, -1.60, 0], stroke_color=GREY, stroke_width=3.2),
        )
        flask = VGroup(flask_body, flask_lip, flask_ticks)
        flask.set_stroke(opacity=0.0)
        flask.set_fill(opacity=0.0)
        flask.layout_ok = True

        q_chip = chip("?", color=TEXT, size=48, pad=0.28, fill_opacity=0.22).move_to([0, 1.55, 0])

        self.add(valley, t_line, ticks, cursor, yr_lbl)
        self.add(scope_tag("schematic"))

        # Start year progression immediately so the frame is alive from t=0
        self.play(year_t.animate.set_value(2.6), run_time=2.4, rate_func=linear)

        self.at("far outside any lab")
        self.play(flask.animate.set_stroke(opacity=0.82), year_t.animate.set_value(4.5), run_time=1.0, rate_func=linear)
        self.play(flask.animate.scale(1.12).set_stroke(opacity=0.0), year_t.animate.set_value(6.2), run_time=1.2, rate_func=linear)

        self.at("what caused the shift")
        self.play(FadeIn(q_chip, scale=0.8), year_t.animate.set_value(8.0), run_time=0.9, rate_func=linear)

        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Natural Experiments and Long-Term Field Studies"


class S02G7Timelapse(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge, scope_tag("schematic"))

        year_t = ValueTracker(0.0)
        valley = build_valley(TEAL, width=6.6, height=3.1, center=np.array([0.85, 0.35, 0]),
                              seed=7, cover_frac=0.72, patch_defs=PATCH_DEFS_A)
        cam = build_mini_camera(np.array([-3.25, 0.25, 0]))
        self.add(valley)

        self.at("natural experiments")
        self.play(FadeIn(cam, shift=RIGHT * 0.25), run_time=0.7)

        # Sight lines from camera toward valley edge
        sight = VGroup(
            DashedLine(cam.get_right(), valley.get_left() + UP * 0.9, color=GREY, stroke_width=2, dash_length=0.14),
            DashedLine(cam.get_right(), valley.get_left() + DOWN * 0.8, color=GREY, stroke_width=2, dash_length=0.14),
        )
        sight.layout_ok = True
        self.play(Create(sight), run_time=0.6)

        # 8 schematic yearly snapshot frames; year 4 (index 3) is the unusually sparse odd year
        # Width 1.28 + buff 0.12 fits inside 11.1 units with NO scaling so 'yr 1..8' stay >= 22 pt
        covers = [0.76, 0.72, 0.68, 0.19, 0.62, 0.56, 0.51, 0.46]
        snaps = VGroup(*[
            build_snapshot_frame(c, year_label=f"yr {i+1}", width=1.28, height=0.96, outline=TEAL)
            for i, c in enumerate(covers)
        ])
        snaps.arrange(RIGHT, buff=0.12).move_to([0.0, -2.05, 0])

        self.at("time-lapse pictures")
        for i, sn in enumerate(snaps):
            self.play(FadeIn(sn, shift=DOWN * 0.18), run_time=0.28)
            if i == 3:
                year_t.set_value(i + 1)

        self.at("one picture can mislead")
        odd = snaps[3]
        odd_home = odd.get_center().copy()
        odd_tag = T("odd year", size=28, color=GOLD, weight=BOLD).move_to([0.85, 1.98, 0])

        dim_others = []
        for j, sn in enumerate(snaps):
            if j != 3:
                dim_others.extend(set_snapshot_opacity(sn, 0.25))
        self.play(
            *dim_others,
            FadeOut(valley), FadeOut(cam), FadeOut(sight),
            odd.animate.scale(2.0).move_to([0.85, 0.22, 0]),
            run_time=0.9
        )
        self.play(FadeIn(odd_tag, shift=UP * 0.12), run_time=0.45)

        self.at("returning year after year")
        restore_others = []
        for j, sn in enumerate(snaps):
            if j != 3:
                restore_others.extend(set_snapshot_opacity(sn, 1.0, is_restore=True))
        self.play(
            FadeOut(odd_tag),
            odd.animate.scale(1 / 2.0).move_to(odd_home),
            *restore_others,
            run_time=0.8
        )

        # Flip through frames in chronological order, updating a highlight frame & year readout
        hl = SurroundingRectangle(snaps[0].border, color=GOLD, stroke_width=4, buff=0.05)
        hl.layout_ok = True
        flip_lbl = T("same spot, year after year", size=26, color=TEXT).move_to([0.85, 1.55, 0])
        self.play(FadeIn(hl), FadeIn(flip_lbl), run_time=0.35)
        for i in range(1, len(snaps)):
            self.play(hl.animate.move_to(snaps[i].border.get_center()), run_time=0.34, rate_func=smooth)

        self.finish()


class S03HsNatural(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        va = build_valley(TEAL, width=5.6, height=2.9, center=np.array([0.5, -0.35, 0]),
                          seed=7, cover_frac=0.76, patch_defs=PATCH_DEFS_A)
        self.add(badge, va, scope_tag("schematic"))

        # Hop immediately on "how do you"
        self.at("how do you")
        hop_badge(self, badge, 1, run_time=0.6)

        # Shift Valley A left, bring Valley B in at right
        vb = build_valley(PURPLE, width=5.0, height=2.6, center=np.array([3.35, -0.45, 0]),
                          seed=19, cover_frac=0.76, patch_defs=PATCH_DEFS_B)
        la = T("Valley A", size=28, color=TEAL, weight=BOLD).move_to([-2.95, 1.15, 0])
        lb = T("Valley B", size=28, color=PURPLE, weight=BOLD).move_to([3.35, 1.15, 0])

        self.play(
            va.animate.scale(0.89).move_to([-2.95, -0.45, 0]),
            FadeIn(vb, shift=LEFT * 0.6),
            FadeIn(la), FadeIn(lb),
            run_time=1.0
        )

        # Keep Valley B's plant cover visibly adjusting (not frozen)
        b_drift = ValueTracker(0.0)
        b_base_w = [el.width for el in vb.patches]
        b_base_h = [el.height for el in vb.patches]
        def drift_b(mob):
            t = b_drift.get_value()
            for i, el in enumerate(mob):
                ph = PATCH_DEFS_B[i][3]
                s = 1.0 + 0.09 * np.sin(t * 2.2 + ph)
                c = el.get_center()
                el.stretch_to_fit_width(max(0.06, b_base_w[i] * s))
                el.stretch_to_fit_height(max(0.04, b_base_h[i] * s))
                el.move_to(c)
        vb.patches.add_updater(drift_b)

        self.at("nature supplies the event")
        nat_lbl = T("natural experiment", size=30, color=TEXT, weight=BOLD).move_to([0.2, 2.25, 0])
        self.play(FadeIn(nat_lbl, shift=UP * 0.12), b_drift.animate.set_value(1.2), run_time=0.8)

        self.at("fire burns valley a")
        # Stylized ORANGE wildfire glow & layered flame front sweeping across Valley A's floor only
        def build_flame_front(center):
            glow_outer = Ellipse(width=2.1, height=1.35, stroke_width=0, fill_color=ORANGE, fill_opacity=0.18).move_to(center + UP * 0.10)
            glow_mid = Ellipse(width=1.45, height=1.05, stroke_width=0, fill_color=ORANGE, fill_opacity=0.30).move_to(center + UP * 0.05)
            flame_specs = [
                (-0.42, 0.34, 0.72, 0.62),
                (-0.18, 0.42, 1.05, 0.76),
                (0.06, 0.44, 1.24, 0.84),
                (0.28, 0.36, 0.92, 0.70),
                (0.46, 0.28, 0.60, 0.56),
            ]
            flames = VGroup()
            for dx, w, h, op in flame_specs:
                bx = center[0] + dx
                by = center[1] - 0.38
                tongue = VMobject(stroke_width=0, fill_color=ORANGE, fill_opacity=op)
                tongue.set_points_smoothly([
                    [bx - w * 0.5, by, 0],
                    [bx - w * 0.55, by + h * 0.35, 0],
                    [bx - w * 0.18, by + h * 0.72, 0],
                    [bx + 0.04, by + h, 0],
                    [bx + w * 0.26, by + h * 0.62, 0],
                    [bx + w * 0.50, by + h * 0.26, 0],
                    [bx + w * 0.42, by, 0],
                ])
                flames.add(tongue)
            inner_core = Ellipse(width=0.72, height=0.46, stroke_width=0, fill_color=GOLD, fill_opacity=0.58).move_to(center + DOWN * 0.16)
            g = VGroup(glow_outer, glow_mid, flames, inner_core)
            g.layout_ok = True
            return g

        fire_x = ValueTracker(-5.05)
        fire_y = -0.88
        fire_wave = always_redraw(lambda: build_flame_front(
            np.array([fire_x.get_value(), fire_y + 0.04 * np.sin(fire_x.get_value() * 8.0), 0])
        ))
        unburned_lbl = T("Unburned comparison site", size=24, color=PURPLE).move_to([3.35, -2.25, 0])

        n_burn = int(round(0.48 * len(va.patches)))
        burn_indices = list(range(n_burn))
        def char_behind_wave(mob):
            wx = fire_x.get_value()
            for i in burn_indices:
                el = mob[i]
                px = el.get_center()[0]
                if px <= wx + 0.15:
                    t_c = float(np.clip((wx + 0.15 - px) / 0.55, 0.0, 1.0))
                    col = interpolate_color(ManimColor(GREEN), ManimColor(CHARRED), t_c)
                    el.set_fill(col, opacity=0.82).set_stroke(col, width=1.5)
        va.patches.add_updater(char_behind_wave)

        self.play(FadeIn(fire_wave), run_time=0.25)
        self.play(
            fire_x.animate.set_value(-0.65),
            b_drift.animate.set_value(2.8),
            run_time=1.45,
            rate_func=linear,
        )
        va.patches.remove_updater(char_behind_wave)
        for i in burn_indices:
            va.patches[i].set_fill(CHARRED, opacity=0.78).set_stroke(CHARRED)
        self.play(FadeOut(fire_wave), FadeIn(unburned_lbl, shift=UP * 0.1), run_time=0.45)

        self.at("would have changed without fire")
        # Dashed TEAL ghost of Valley A's unburned cover beside Valley B's cover, linked by clear horizontal arrow
        ghost_lbl = T("A without\nfire", size=22, color=TEAL).move_to([0.05, -0.78, 0])
        ghost = DashedVMobject(
            RoundedRectangle(corner_radius=0.14, width=ghost_lbl.width + 0.44, height=ghost_lbl.height + 0.34,
                             color=TEAL, stroke_width=3),
            num_dashes=18
        ).move_to(ghost_lbl.get_center())
        link_arr = Arrow(
            np.array([1.72, -0.78, 0]),
            ghost.get_right() + RIGHT * 0.08,
            color=TEXT, stroke_width=3.5, buff=0.04, max_tip_length_to_length_ratio=0.22
        )
        self.play(Create(ghost), FadeIn(ghost_lbl), GrowArrow(link_arr),
                  b_drift.animate.set_value(4.5), run_time=1.0)

        self.finish()


class S04HsLongterm(SpokenScene):
    def construct(self):
        badge = level_badge(1)

        # Two stacked horizontal rows so Left/Right = Time (Before fire | fire | After fire)
        # and Top/Bottom = Site (Valley A = TEAL, Valley B = PURPLE).
        # No valley ever sits over 'before' or 'after', and each row carries only its own color.
        row_a_y = 0.50
        row_b_y = -1.35
        vx = -3.95

        va = build_valley(TEAL, width=2.85, height=1.35, center=np.array([vx, row_a_y + 0.06, 0]),
                          seed=7, cover_frac=0.72, burned_frac=0.45, patch_defs=PATCH_DEFS_A)
        vb = build_valley(PURPLE, width=2.85, height=1.35, center=np.array([vx, row_b_y + 0.06, 0]),
                          seed=19, cover_frac=0.72, burned_frac=0.0, patch_defs=PATCH_DEFS_B)
        la = T("Valley A (burned)", size=22, color=TEAL, weight=BOLD).next_to(va, UP, buff=0.10)
        lb = T("Valley B (unburned)", size=22, color=PURPLE, weight=BOLD).next_to(vb, UP, buff=0.10)

        # Shared horizontal time span to the RIGHT of both valleys
        tl_x0 = -1.85
        tl_x1 = 5.35
        tl_fire_x = 1.75
        tick_xs = [-1.15, -0.05, 1.05, 2.45, 3.55, 4.65]

        ax_a = Line([tl_x0, row_a_y - 0.18, 0], [tl_x1, row_a_y - 0.18, 0], color=TEAL, stroke_width=3.2)
        ax_b = Line([tl_x0, row_b_y - 0.18, 0], [tl_x1, row_b_y - 0.18, 0], color=PURPLE, stroke_width=3.2)
        ticks_a = VGroup(*[
            Line([tx, row_a_y - 0.30, 0], [tx, row_a_y - 0.06, 0], color=TEAL, stroke_width=2.6)
            for tx in tick_xs
        ])
        ticks_b = VGroup(*[
            Line([tx, row_b_y - 0.30, 0], [tx, row_b_y - 0.06, 0], color=PURPLE, stroke_width=2.6)
            for tx in tick_xs
        ])

        fire_line = DashedLine(
            [tl_fire_x, row_a_y + 0.85, 0],
            [tl_fire_x, row_b_y - 0.45, 0],
            color=ORANGE, stroke_width=4.0, dash_length=0.14,
        )
        fire_lbl = T("fire", size=24, color=ORANGE, weight=BOLD).next_to(fire_line, UP, buff=0.10)

        lbl_before = T("Before fire", size=26, color=TEXT).move_to([(tl_x0 + tl_fire_x) / 2.0, row_b_y - 0.82, 0])
        lbl_after = T("After fire", size=26, color=TEXT).move_to([(tl_fire_x + tl_x1) / 2.0, row_b_y - 0.82, 0])

        self.add(badge, va, vb, la, lb, ax_a, ax_b, ticks_a, ticks_b,
                 fire_line, fire_lbl, lbl_before, lbl_after, scope_tag("schematic"))

        self.at("long-term study")
        lt_lbl = T("long-term study", size=30, color=TEXT, weight=BOLD).move_to([0.45, 2.55, 0])
        self.play(FadeIn(lt_lbl, shift=UP * 0.12), run_time=0.6)

        # Sampling squares: ONLY TEAL on Valley A's row, ONLY PURPLE on Valley B's row
        before_frames_a = VGroup()
        before_frames_b = VGroup()
        after_frames_a = VGroup()
        after_frames_b = VGroup()
        pair_guides = VGroup()

        self.at("measure both valleys")
        # Live white quadrat drops onto both valleys and stamps the matching colored frame on each row
        quad_a = Square(side_length=0.46, stroke_color=TEXT, stroke_width=3.2, fill_opacity=0).move_to(va.get_center() + UP * 0.42)
        quad_b = Square(side_length=0.46, stroke_color=TEXT, stroke_width=3.2, fill_opacity=0).move_to(vb.get_center() + UP * 0.42)
        quad_a.layout_ok = True
        quad_b.layout_ok = True
        cursor_line = DashedLine(
            [tick_xs[0], row_a_y + 0.52, 0],
            [tick_xs[0], row_b_y - 0.32, 0],
            color=TEXT, stroke_width=2.0, stroke_opacity=0.45, dash_length=0.10,
        )
        cursor_line.layout_ok = True
        self.add(quad_a, quad_b, cursor_line)

        for i, tx in enumerate(tick_xs):
            mark_a = Square(side_length=0.36, stroke_color=TEAL, stroke_width=3.0,
                            fill_color=TEAL, fill_opacity=0.28).move_to([tx, row_a_y + 0.22, 0])
            mark_b = Square(side_length=0.36, stroke_color=PURPLE, stroke_width=3.0,
                            fill_color=PURPLE, fill_opacity=0.28).move_to([tx, row_b_y + 0.22, 0])
            if tx < tl_fire_x:
                before_frames_a.add(mark_a)
                before_frames_b.add(mark_b)
            else:
                after_frames_a.add(mark_a)
                after_frames_b.add(mark_b)

            guide = DashedLine(
                mark_a.get_bottom() + DOWN * 0.26,
                mark_b.get_top() + UP * 0.08,
                color=GREY, stroke_width=2.0, stroke_opacity=0.55, dash_length=0.10,
            )
            guide.layout_ok = True
            pair_guides.add(guide)

            off_x = (i - 2.5) * 0.24
            self.play(
                quad_a.animate.move_to(va.get_center() + np.array([off_x, -0.18, 0])),
                quad_b.animate.move_to(vb.get_center() + np.array([off_x, -0.18, 0])),
                cursor_line.animate.move_to([tx, (row_a_y + row_b_y) / 2.0 + 0.10, 0]),
                FadeIn(mark_a, scale=0.72),
                FadeIn(mark_b, scale=0.72),
                run_time=0.58,
            )
        self.play(FadeOut(quad_a), FadeOut(quad_b), FadeOut(cursor_line), run_time=0.35)

        # Show year-by-year pairing guides as narrator says "so the records compare fairly"
        self.at("records compare fairly")
        self.play(
            LaggedStart(*[Create(g) for g in pair_guides], lag_ratio=0.12),
            run_time=1.3,
        )

        # Highlight the before-fire records as narrator says "Records that began before the fire matter"
        self.at("records that began")
        before_hl = RoundedRectangle(
            corner_radius=0.14, width=3.15, height=2.95,
            stroke_color=GOLD, stroke_width=3.5, fill_color=GOLD, fill_opacity=0.06
        ).move_to([(tick_xs[0] + tick_xs[2]) / 2.0, (row_a_y + row_b_y) / 2.0 + 0.10, 0])
        before_hl.layout_ok = True
        self.play(
            FadeIn(before_hl),
            before_frames_a.animate.set_fill(opacity=0.52),
            before_frames_b.animate.set_fill(opacity=0.52),
            run_time=0.85,
        )
        self.play(
            before_frames_a.animate.set_fill(opacity=0.28),
            before_frames_b.animate.set_fill(opacity=0.28),
            run_time=0.65,
        )

        self.at("comparing only afterward")
        started_q = VGroup(
            chip("?", color=RED, size=32, pad=0.14, fill_opacity=0.20),
            T("started alike?", size=24, color=RED, weight=BOLD),
        ).arrange(RIGHT, buff=0.16).move_to([(tick_xs[0] + tick_xs[2]) / 2.0, (row_a_y + row_b_y) / 2.0 + 0.12, 0])
        self.play(
            FadeOut(before_hl),
            before_frames_a.animate.set_stroke(opacity=0.14).set_fill(opacity=0.04),
            before_frames_b.animate.set_stroke(opacity=0.14).set_fill(opacity=0.04),
            pair_guides[:3].animate.set_stroke(opacity=0.06),
            FadeIn(started_q, scale=0.85),
            run_time=0.75,
        )

        self.at("started alike")
        self.play(
            before_frames_a.animate.set_stroke(opacity=1.0).set_fill(opacity=0.28),
            before_frames_b.animate.set_stroke(opacity=1.0).set_fill(opacity=0.28),
            pair_guides[:3].animate.set_stroke(opacity=0.55),
            FadeOut(started_q),
            run_time=0.7,
        )

        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        pair = build_pair_timeline(np.array([-3.3, -0.25, 0]), scale=0.95)
        self.add(badge, pair, scope_tag("schematic"))

        # Divider arrow pointing from paired valleys to the active example object on the right
        slot_c = np.array([2.6, 0.0, 0])

        # 1. Forest ecologist: square field-plot frame with growing GREEN sprout beside charred GRAY log
        plot_frame = Square(side_length=2.1, stroke_color=TEXT, stroke_width=3.5).move_to(slot_c)
        log = RoundedRectangle(corner_radius=0.08, width=1.15, height=0.26, stroke_color=CHARRED,
                               fill_color=CHARRED, fill_opacity=0.92).rotate(0.22).move_to(slot_c + LEFT * 0.12 + DOWN * 0.48)
        sprout_stem = Line(slot_c + RIGHT * 0.35 + DOWN * 0.62, slot_c + RIGHT * 0.35 + UP * 0.32,
                           color=GREEN, stroke_width=6)
        leaf_l = Ellipse(width=0.52, height=0.24, stroke_width=0, fill_color=GREEN, fill_opacity=0.92).rotate(0.55).move_to(slot_c + RIGHT * 0.12 + UP * 0.20)
        leaf_r = Ellipse(width=0.52, height=0.24, stroke_width=0, fill_color=GREEN, fill_opacity=0.92).rotate(-0.55).move_to(slot_c + RIGHT * 0.58 + UP * 0.36)
        lbl1 = T("forest ecologist", size=28, color=TEXT, weight=BOLD).next_to(plot_frame, DOWN, buff=0.25)
        icon1 = VGroup(plot_frame, log, sprout_stem, leaf_l, leaf_r, lbl1)

        # 2. Climate scientist: neutral weather-station mast + simple rising TEXT-white line
        mast = Line(slot_c + LEFT * 1.15 + DOWN * 0.85, slot_c + LEFT * 1.15 + UP * 0.75, color=GREY, stroke_width=5)
        cross = Line(slot_c + LEFT * 1.55 + UP * 0.45, slot_c + LEFT * 0.75 + UP * 0.45, color=GREY, stroke_width=4)
        cup_l = Dot(slot_c + LEFT * 1.55 + UP * 0.45, radius=0.09, color=TEXT)
        cup_r = Dot(slot_c + LEFT * 0.75 + UP * 0.45, radius=0.09, color=TEXT)
        base = Line(slot_c + LEFT * 1.45 + DOWN * 0.85, slot_c + LEFT * 0.85 + DOWN * 0.85, color=GREY, stroke_width=4)
        w_ax = VGroup(
            Line(slot_c + LEFT * 0.15 + DOWN * 0.65, slot_c + RIGHT * 1.55 + DOWN * 0.65, color=GREY, stroke_width=3),
            Line(slot_c + LEFT * 0.15 + DOWN * 0.65, slot_c + LEFT * 0.15 + UP * 0.65, color=GREY, stroke_width=3),
        )
        w_line = VMobject(stroke_color=TEXT, stroke_width=4.5)
        w_line.set_points_as_corners([
            slot_c + LEFT * 0.05 + DOWN * 0.48,
            slot_c + RIGHT * 0.35 + DOWN * 0.30,
            slot_c + RIGHT * 0.72 + UP * 0.02,
            slot_c + RIGHT * 1.12 + UP * 0.18,
            slot_c + RIGHT * 1.48 + UP * 0.52,
        ])
        w_tag = T("schematic", size=22, color=GREY).next_to(w_ax, UP, buff=0.10)
        lbl2 = T("climate scientist", size=28, color=TEXT, weight=BOLD).move_to(lbl1.get_center())
        icon2 = VGroup(mast, cross, cup_l, cup_r, base, w_ax, w_line, w_tag, lbl2)

        # 3. Conservation biologist: field clipboard with falling TEXT-white tally line
        board = RoundedRectangle(corner_radius=0.10, width=1.9, height=2.2,
                                 stroke_color=GREY, stroke_width=3.5, fill_color=BG, fill_opacity=0.95).move_to(slot_c)
        clip_top = RoundedRectangle(corner_radius=0.06, width=0.78, height=0.26,
                                    stroke_color=TEXT, stroke_width=2.5, fill_color=GREY, fill_opacity=0.8).move_to(board.get_top())
        c_ax = VGroup(
            Line(slot_c + LEFT * 0.68 + DOWN * 0.58, slot_c + RIGHT * 0.68 + DOWN * 0.58, color=GREY, stroke_width=2.8),
            Line(slot_c + LEFT * 0.68 + DOWN * 0.58, slot_c + LEFT * 0.68 + UP * 0.55, color=GREY, stroke_width=2.8),
        )
        c_line = VMobject(stroke_color=TEXT, stroke_width=4.5)
        c_line.set_points_as_corners([
            slot_c + LEFT * 0.58 + UP * 0.42,
            slot_c + LEFT * 0.22 + UP * 0.22,
            slot_c + RIGHT * 0.12 + DOWN * 0.04,
            slot_c + RIGHT * 0.56 + DOWN * 0.38,
        ])
        c_tag = T("schematic", size=22, color=GREY).next_to(c_ax, UP, buff=0.08)
        lbl3 = T("conservation biologist", size=28, color=TEXT, weight=BOLD).move_to(lbl1.get_center())
        icon3 = VGroup(board, clip_top, c_ax, c_line, c_tag, lbl3)

        self.at("forest ecologists")
        self.play(FadeIn(plot_frame), FadeIn(log), FadeIn(lbl1), run_time=0.45)
        self.play(Create(sprout_stem), GrowFromCenter(leaf_l), GrowFromCenter(leaf_r), run_time=0.65)

        self.at("climate scientists")
        self.play(FadeOut(icon1), FadeIn(mast), FadeIn(cross), FadeIn(cup_l), FadeIn(cup_r),
                  FadeIn(base), Create(w_ax), FadeIn(w_tag), FadeIn(lbl2), run_time=0.55)
        self.play(Create(w_line), run_time=0.8)

        self.at("conservation biologists")
        self.play(FadeOut(icon2), FadeIn(board), FadeIn(clip_top), Create(c_ax),
                  FadeIn(c_tag), FadeIn(lbl3), run_time=0.55)
        self.play(Create(c_line), run_time=0.8)

        # Retire the third icon cleanly right at the end of narration
        self.wait(max(0.1, self.narration_s - self.elapsed() - 0.5))
        self.play(FadeOut(icon3), run_time=0.35)
        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge, scope_tag("schematic"))

        frac_a = ValueTracker(0.76)
        frac_b = ValueTracker(0.76)

        patch_a = build_topdown_patch(TEAL, frac_tracker=frac_a, size=2.4,
                                      center=np.array([-2.3, -0.05, 0]), seed=7, label="Valley A")
        patch_b = build_topdown_patch(PURPLE, frac_tracker=frac_b, size=2.4,
                                      center=np.array([2.3, -0.05, 0]), seed=19, label="Valley B")
        ro_a = counter("{:.0f}%", ValueTracker(76), at=[-2.3, -1.75, 0], size=34, color=TEAL)
        # Rebind live readouts directly to frac_a and frac_b trackers
        ro_a = always_redraw(lambda: M(f"{frac_a.get_value()*100:.0f}%", size=34, color=TEAL).move_to([-2.3, -1.75, 0]))
        ro_b = always_redraw(lambda: M(f"{frac_b.get_value()*100:.0f}%", size=34, color=PURPLE).move_to([2.3, -1.75, 0]))

        self.at("how big was")
        hop_badge(self, badge, 2, run_time=0.6)

        self.play(FadeIn(patch_a), FadeIn(patch_b), FadeIn(ro_a), FadeIn(ro_b), run_time=0.7)

        self.at("plant cover")
        pc_title = T("plant cover = % of ground covered", size=28, color=TEXT).move_to([0.3, 2.05, 0])
        self.play(FadeIn(pc_title), run_time=0.5)
        self.play(frac_a.animate.set_value(0.84), frac_b.animate.set_value(0.84), run_time=2.0, rate_func=smooth)
        self.play(frac_a.animate.set_value(0.79), frac_b.animate.set_value(0.80), run_time=1.7, rate_func=smooth)

        # Transition from top-down patches to the schematic plant-cover plot
        P, fire_line, legend = build_cover_plot()
        x_t = ValueTracker(0.0)
        live_a = P.live_curve(pre_a_exact, x_t, color=TEAL, width=6, x0=0.0)
        live_b = P.live_curve(pre_b_exact, x_t, color=PURPLE, width=6, x0=0.0)
        dot_a = P.dot(lambda: x_t.get_value(), lambda: pre_a_exact(x_t.get_value()), color=TEAL, ring=TEXT, radius=0.10)
        dot_b = P.dot(lambda: x_t.get_value(), lambda: pre_b_exact(x_t.get_value()), color=PURPLE, ring=TEXT, radius=0.10)

        self.play(FadeOut(pc_title), run_time=0.25)
        self.play(
            FadeOut(patch_a), FadeOut(patch_b), FadeOut(ro_a), FadeOut(ro_b),
            Create(P), FadeIn(fire_line), FadeIn(legend),
            run_time=0.85
        )
        self.add(live_a, live_b, dot_a, dot_b)
        self.play(x_t.animate.set_value(3.0), run_time=3.2, rate_func=linear)

        self.at("if both would change")
        assump = T("Same change without fire?", size=24, color=TEXT).move_to([0.45, 2.58, 0])
        self.play(FadeIn(assump, shift=UP * 0.1), run_time=0.6)
        self.wait(1.0)
        self.play(assump.animate.set_color(GOLD), run_time=0.8)
        self.play(assump.animate.set_color(TEXT), run_time=0.8)

        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        P, fire_line, legend = build_cover_plot()
        pre_a = P.curve(pre_a_exact, x0=0.0, x1=3.0, color=TEAL, width=6)
        pre_b = P.curve(pre_b_exact, x0=0.0, x1=3.0, color=PURPLE, width=6)
        assump = T("Same change without fire?", size=24, color=TEXT).move_to([0.75, 2.55, 0])

        self.add(badge, P, fire_line, legend, pre_a, pre_b, assump, scope_tag("schematic"))

        # Valley A: 80% -> 50%
        self.at("valley a drops")
        xa = ValueTracker(3.0)
        seg_a = P.live_curve(post_a_exact, xa, color=TEAL, width=6, x0=3.0)
        da_start = Dot(P.pt(3.0, 80), radius=0.11, color=TEAL, stroke_color=TEXT, stroke_width=2.5)
        la_80 = M("80%", size=24, color=TEAL).next_to(da_start, UL, buff=0.16)
        da_live = P.dot(lambda: xa.get_value(), lambda: post_a_exact(xa.get_value()), color=TEAL, ring=TEXT, radius=0.11)
        self.add(da_start, la_80, seg_a, da_live)
        self.play(xa.animate.set_value(5.5), run_time=3.4, rate_func=smooth)
        la_50 = M("50%", size=24, color=TEAL).next_to(P.pt(5.5, 50), RIGHT, buff=0.26)
        self.play(FadeIn(la_50), run_time=0.4)

        # Valley B: 80% -> 70%
        self.at("unburned valley b")
        xb = ValueTracker(3.0)
        seg_b = P.live_curve(post_b_exact, xb, color=PURPLE, width=6, x0=3.0)
        db_start = Dot(P.pt(3.0, 80), radius=0.09, color=PURPLE, stroke_color=TEXT, stroke_width=2)
        db_live = P.dot(lambda: xb.get_value(), lambda: post_b_exact(xb.get_value()), color=PURPLE, ring=TEXT, radius=0.11)
        self.add(db_start, seg_b, db_live)
        self.play(xb.animate.set_value(5.5), run_time=2.8, rate_func=smooth)
        lb_70 = M("70%", size=24, color=PURPLE).next_to(P.pt(5.5, 70), RIGHT, buff=0.26)
        self.play(FadeIn(lb_70), run_time=0.4)

        # Question card at bottom
        self.at("how much extra loss")
        q = question_card("How much extra loss?", y=-3.16, color=GOLD, size=30)
        self.play(FadeIn(q.question, shift=UP * 0.12), run_time=0.55)

        self.finish()


class S08Pause(PredictPause):
    QUESTION = "How much extra loss?"
    SECONDS = 4.5
    CARD = {"y": -3.16, "color": GOLD, "size": 30}

    def backdrop(self):
        P, fire_line, legend = build_cover_plot()
        pre_a = P.curve(pre_a_exact, x0=0.0, x1=3.0, color=TEAL, width=6)
        pre_b = P.curve(pre_b_exact, x0=0.0, x1=3.0, color=PURPLE, width=6)
        post_a = P.curve(post_a_exact, x0=3.0, x1=5.5, color=TEAL, width=6)
        post_b = P.curve(post_b_exact, x0=3.0, x1=5.5, color=PURPLE, width=6)
        assump = T("Same change without fire?", size=24, color=TEXT).move_to([0.45, 2.58, 0])

        d80 = Dot(P.pt(3.0, 80), radius=0.11, color=TEAL, stroke_color=TEXT, stroke_width=2.5)
        l80 = M("80%", size=24, color=TEAL).next_to(d80, UL, buff=0.16)
        d50 = Dot(P.pt(5.5, 50), radius=0.11, color=TEAL, stroke_color=TEXT, stroke_width=2.5)
        l50 = M("50%", size=24, color=TEAL).next_to(d50, RIGHT, buff=0.26)
        d70 = Dot(P.pt(5.5, 70), radius=0.11, color=PURPLE, stroke_color=TEXT, stroke_width=2.5)
        l70 = M("70%", size=24, color=PURPLE).next_to(d70, RIGHT, buff=0.26)
        # Place schematic tag clearly left of the countdown ring at (6.0, -3.0)
        stag = T("schematic", size=22, color=GREY).move_to([5.45, -1.60, 0])
        return VGroup(P, fire_line, legend, pre_a, pre_b, post_a, post_b, assump,
                      d80, l80, d50, l50, d70, l70, stag)


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        P, fire_line, legend = build_cover_plot()
        pre_a = P.curve(pre_a_exact, x0=0.0, x1=3.0, color=TEAL, width=6)
        pre_b = P.curve(pre_b_exact, x0=0.0, x1=3.0, color=PURPLE, width=6)
        post_a = P.curve(post_a_exact, x0=3.0, x1=5.5, color=TEAL, width=6)
        post_b = P.curve(post_b_exact, x0=3.0, x1=5.5, color=PURPLE, width=6)
        assump = T("Same change without fire?", size=24, color=TEXT).move_to([0.45, 2.58, 0])

        d80 = Dot(P.pt(3.0, 80), radius=0.11, color=TEAL, stroke_color=TEXT, stroke_width=2.5)
        l80 = M("80%", size=24, color=TEAL).next_to(d80, UL, buff=0.16)
        d50 = Dot(P.pt(5.5, 50), radius=0.11, color=TEAL, stroke_color=TEXT, stroke_width=2.5)
        l50 = M("50%", size=24, color=TEAL).next_to(d50, RIGHT, buff=0.26)
        d70 = Dot(P.pt(5.5, 70), radius=0.11, color=PURPLE, stroke_color=TEXT, stroke_width=2.5)
        l70 = M("70%", size=24, color=PURPLE).next_to(d70, RIGHT, buff=0.26)

        self.add(badge, P, fire_line, legend, pre_a, pre_b, post_a, post_b, assump,
                 d80, l80, d50, l50, d70, l70, scope_tag("schematic"))

        eq_pos = np.array([0.45, -3.16, 0])

        self.at("80 minus 50")
        eq1 = M("80 − 50 = 30", size=34, color=TEAL).move_to(eq_pos)
        span_a = Line(P.pt(4.65, 80), P.pt(4.65, 50), color=TEAL, stroke_width=4.5)
        h80_a = DashedLine(P.pt(3.0, 80), P.pt(4.65, 80), color=TEAL, stroke_width=2.5, dash_length=0.12)
        h50_a = DashedLine(P.pt(4.65, 50), P.pt(5.5, 50), color=TEAL, stroke_width=2.5, dash_length=0.12)
        self.play(
            FadeIn(eq1, shift=UP * 0.1),
            Create(h80_a), Create(span_a), Create(h50_a),
            d80.animate.scale(1.4), d50.animate.scale(1.4),
            run_time=1.1
        )
        self.play(d80.animate.scale(1 / 1.4), d50.animate.scale(1 / 1.4), run_time=0.8)

        self.at("80 minus 70")
        eq2 = M("80 − 70 = 10", size=34, color=PURPLE).move_to(eq_pos)
        d80_b = Dot(P.pt(3.0, 80), radius=0.11, color=PURPLE, stroke_color=TEXT, stroke_width=2.5)
        span_b = Line(P.pt(5.05, 80), P.pt(5.05, 70), color=PURPLE, stroke_width=4.5)
        h70_b = DashedLine(P.pt(5.05, 70), P.pt(5.5, 70), color=PURPLE, stroke_width=2.5, dash_length=0.12)
        self.play(
            swap(eq1, eq2, run_time=0.7),
            FadeOut(span_a), FadeOut(h50_a),
            FadeIn(d80_b), Create(span_b), Create(h70_b),
            d70.animate.scale(1.4),
            run_time=1.0
        )
        self.play(d70.animate.scale(1 / 1.4), FadeOut(d80_b), run_time=0.8)

        self.at("30 minus 10")
        eq3 = M("30 − 10 = 20", size=34, color=ORANGE).move_to(eq_pos)
        br_stem = Line(P.pt(5.05, 70), P.pt(5.05, 50), color=ORANGE, stroke_width=5.5)
        br_top = Line(P.pt(5.05, 70) + LEFT * 0.15, P.pt(5.05, 70) + RIGHT * 0.15, color=ORANGE, stroke_width=4)
        br_bot = Line(P.pt(5.05, 50) + LEFT * 0.15, P.pt(5.05, 50) + RIGHT * 0.15, color=ORANGE, stroke_width=4)
        br_lbl = T("Estimated\nfire loss", size=24, color=ORANGE, weight=BOLD).move_to([5.1, -0.05, 0], aligned_edge=LEFT)
        self.play(
            swap(eq2, eq3, run_time=0.6),
            FadeOut(span_b), FadeOut(h80_a), FadeOut(h70_b),
            Create(br_stem), Create(br_top), Create(br_bot),
            FadeIn(br_lbl, shift=RIGHT * 0.1),
            run_time=1.0
        )

        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        P, fire_line, legend = build_cover_plot()
        pre_a = P.curve(pre_a_exact, x0=0.0, x1=3.0, color=TEAL, width=6)
        pre_b = P.curve(pre_b_exact, x0=0.0, x1=3.0, color=PURPLE, width=6)
        post_a = P.curve(post_a_exact, x0=3.0, x1=5.5, color=TEAL, width=6)
        post_b = P.curve(post_b_exact, x0=3.0, x1=5.5, color=PURPLE, width=6)
        plot_group = VGroup(P, fire_line, legend, pre_a, pre_b, post_a, post_b)

        self.add(badge, plot_group, scope_tag("schematic"))

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("matching trends")
        match_lbl = T("✓ matching pre-fire trends", size=26, color=TEXT, weight=BOLD).move_to([0.75, 2.55, 0])
        self.play(FadeIn(match_lbl), pre_a.animate.set_stroke(width=8), pre_b.animate.set_stroke(width=8), run_time=0.55)
        self.play(pre_a.animate.set_stroke(width=6), pre_b.animate.set_stroke(width=6), run_time=0.35)

        self.at("diverging trends")
        div_a = P.curve(diverging_pre_a, x0=0.0, x1=3.0, color=TEAL, width=6)
        div_lbl = T("! diverging pre-fire trends", size=26, color=RED, weight=BOLD).move_to([0.45, 2.58, 0])
        warn_mark = chip("!", color=RED, size=30, pad=0.14, fill_opacity=0.22).move_to(P.pt(0.85, 50))
        self.play(
            swap(match_lbl, div_lbl, run_time=0.5),
            Transform(pre_a, div_a),
            FadeIn(warn_mark, scale=0.8),
            run_time=0.75
        )

        # Confounder diagram: contrasting soil layers -> fire risk & plant cover
        self.at("a confounder")
        va_s = build_valley(TEAL, width=3.8, height=1.55, center=np.array([-2.6, 0.95, 0]),
                            seed=7, cover_frac=0.65, show_stream=False, patch_defs=PATCH_DEFS_A)
        vb_s = build_valley(PURPLE, width=3.8, height=1.55, center=np.array([2.6, 0.95, 0]),
                            seed=19, cover_frac=0.75, show_stream=False, patch_defs=PATCH_DEFS_B)
        soil_a = build_soil_layer(np.array([-2.6, -0.15, 0]), width=3.8, height=0.52, color=SOIL_A)
        soil_b = build_soil_layer(np.array([2.6, -0.15, 0]), width=3.8, height=0.52, color=SOIL_B)
        conf_lbl = T("soil: possible confounder", size=28, color=RED, weight=BOLD).move_to([0, -1.05, 0])
        box_fire = boxed_label("fire risk", color=TEXT, size=26).move_to([-2.4, -2.35, 0])
        box_cover = boxed_label("plant cover", color=TEXT, size=26).move_to([2.4, -2.35, 0])
        arr_f = Arrow(conf_lbl.get_bottom() + LEFT * 0.6, box_fire.get_top(), color=TEXT, stroke_width=3.5, buff=0.14)
        arr_c = Arrow(conf_lbl.get_bottom() + RIGHT * 0.6, box_cover.get_top(), color=TEXT, stroke_width=3.5, buff=0.14)
        conf_panel = VGroup(va_s, vb_s, soil_a, soil_b, conf_lbl, box_fire, box_cover, arr_f, arr_c)

        self.play(
            FadeOut(plot_group), FadeOut(div_lbl), FadeOut(warn_mark),
            FadeIn(va_s), FadeIn(vb_s), FadeIn(soil_a), FadeIn(soil_b),
            run_time=0.65
        )
        self.play(FadeIn(conf_lbl), run_time=0.4)
        self.play(GrowArrow(arr_f), FadeIn(box_fire), GrowArrow(arr_c), FadeIn(box_cover), run_time=0.7)

        # Clear confounder panel and show 3 schematic valley pairs one after another
        self.at("if fire causes loss")
        self.play(FadeOut(conf_panel), run_time=0.45)

        pairs_title = T("across many valley pairs (schematic)", size=28, color=TEXT, weight=BOLD).move_to([0.4, 2.25, 0])
        self.play(FadeIn(pairs_title), run_time=0.35)

        def make_mini_pair(cx, a_drop, b_drop, label, flag=False):
            mp = Plot(
                box=(cx - 1.55, cx + 1.55, -1.65, 1.05),
                xr=(0, 4), yr=(0, 100),
                xticks=(), yticks=(), xlabel="", ylabel="", color=GREY, stroke=2.5
            )
            fl = DashedLine(mp.pt(2.0, 0), mp.pt(2.0, 100), color=ORANGE, stroke_width=3, dash_length=0.12)
            fa = lambda x: 80.0 if x <= 2 else 80.0 - a_drop * (x - 2) / 2.0
            fb = lambda x: 80.0 if x <= 2 else 80.0 - b_drop * (x - 2) / 2.0
            ca = mp.curve(fa, color=TEAL, width=5)
            cb = mp.curve(fb, color=PURPLE, width=5)
            ttl = T(label, size=24, color=TEXT, weight=BOLD).next_to(mp.axes, UP, buff=0.18)
            g = VGroup(mp, fl, cb, ca, ttl)
            if flag:
                qm = chip("?", color=RED, size=26, pad=0.12, fill_opacity=0.22).move_to(mp.pt(3.1, 42))
                inv = T("investigate", size=22, color=RED, weight=BOLD).next_to(mp.axes, DOWN, buff=0.16)
                g.add(qm, inv)
            return g

        self.at("burned sites")
        p1 = make_mini_pair(-3.8, 34, 10, "Pair 1")
        p2 = make_mini_pair(0.0, 22, 8, "Pair 2")
        p3 = make_mini_pair(3.8, 12, 10, "Pair 3", flag=True)

        self.play(FadeIn(p1, shift=UP * 0.15), run_time=0.45)
        self.play(FadeIn(p2, shift=UP * 0.15), run_time=0.45)
        self.play(FadeIn(p3, shift=UP * 0.15), run_time=0.55)

        self.finish()


class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        P, fire_line, legend = build_cover_plot(box=(-3.45, 4.35, -1.55, 1.55))
        pre_a = P.curve(pre_a_exact, x0=0.0, x1=3.0, color=TEAL, width=6)
        pre_b = P.curve(pre_b_exact, x0=0.0, x1=3.0, color=PURPLE, width=6)
        post_a = P.curve(post_a_exact, x0=3.0, x1=5.5, color=TEAL, width=6)
        post_b = P.curve(post_b_exact, x0=3.0, x1=5.5, color=PURPLE, width=6)

        br_stem = Line(P.pt(5.05, 70), P.pt(5.05, 50), color=ORANGE, stroke_width=5.5)
        br_top = Line(P.pt(5.05, 70) + LEFT * 0.16, P.pt(5.05, 70) + RIGHT * 0.16, color=ORANGE, stroke_width=4)
        br_bot = Line(P.pt(5.05, 50) + LEFT * 0.16, P.pt(5.05, 50) + RIGHT * 0.16, color=ORANGE, stroke_width=4)
        # Position bracket label completely clear to the right of x=5.5 endpoint
        br_lbl = T("Estimated\nfire loss", size=24, color=ORANGE, weight=BOLD).move_to(
            [P.pt(5.5, 60)[0] + 0.35, P.pt(5.5, 60)[1] - 0.15, 0], aligned_edge=LEFT
        )

        self.add(badge, P, fire_line, legend, pre_a, pre_b, post_a, post_b,
                 br_stem, br_top, br_bot, br_lbl, scope_tag("schematic"))

        # Soil layers appear below the plot, labeled 'measured'
        self.at("measure other possible")
        soil_a = build_soil_layer(np.array([-1.6, -2.65, 0]), width=2.8, height=0.45, color=SOIL_A)
        soil_b = build_soil_layer(np.array([1.8, -2.65, 0]), width=2.8, height=0.45, color=SOIL_B)
        soil_lbl = T("measured (soil)", size=24, color=TEXT).move_to([0.1, -3.22, 0])
        self.play(FadeIn(soil_a), FadeIn(soil_b), FadeIn(soil_lbl), run_time=0.9)

        # Morph bracket to a smaller illustrative 'Adjusted estimate' (no number shown)
        self.at("adjust the estimate")
        new_stem = Line(P.pt(5.05, 70), P.pt(5.05, 59), color=ORANGE, stroke_width=5.5)
        new_bot = Line(P.pt(5.05, 59) + LEFT * 0.16, P.pt(5.05, 59) + RIGHT * 0.16, color=ORANGE, stroke_width=4)
        new_lbl = T("Adjusted\nestimate\n(schematic)", size=22, color=ORANGE, weight=BOLD).move_to(
            [P.pt(5.5, 60)[0] + 0.35, P.pt(5.5, 60)[1] - 0.15, 0], aligned_edge=LEFT
        )
        self.play(
            Transform(br_stem, new_stem),
            Transform(br_bot, new_bot),
            swap(br_lbl, new_lbl, run_time=0.8),
            run_time=2.2
        )

        # Highlight soil layer as explaining part of the gap
        self.at("if the gap shrinks")
        soil_hl = SurroundingRectangle(VGroup(soil_a, soil_b), color=GOLD, stroke_width=3, buff=0.08)
        soil_hl.layout_ok = True
        self.play(Create(soil_hl), run_time=1.0)
        self.play(FadeOut(soil_hl), run_time=1.0)

        # Unmeasured factors RED question marker beside the bracket
        self.at("unmeasured factors")
        unm = VGroup(
            chip("?", color=RED, size=28, pad=0.14, fill_opacity=0.22),
            T("Unmeasured\nfactors", size=24, color=RED, weight=BOLD),
        ).arrange(RIGHT, buff=0.16).move_to([4.75, -2.65, 0])
        self.play(FadeIn(unm, shift=UP * 0.12), run_time=0.6)

        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        pair = build_pair_timeline(np.array([-3.3, -0.25, 0]), scale=0.95)
        self.add(badge, pair, scope_tag("schematic"))

        slot_c = np.array([2.6, 0.0, 0])

        # 1. Evolution in the wild: two-line diverging trait-size chart in TEXT white
        ev_ax = VGroup(
            Line(slot_c + LEFT * 1.45 + DOWN * 0.75, slot_c + RIGHT * 1.45 + DOWN * 0.75, color=GREY, stroke_width=3),
            Line(slot_c + LEFT * 1.45 + DOWN * 0.75, slot_c + LEFT * 1.45 + UP * 0.85, color=GREY, stroke_width=3),
        )
        ev_hi = VMobject(stroke_color=TEXT, stroke_width=4.5)
        ev_hi.set_points_as_corners([
            slot_c + LEFT * 1.35 + DOWN * 0.02,
            slot_c + LEFT * 0.45 + UP * 0.16,
            slot_c + RIGHT * 0.45 + UP * 0.46,
            slot_c + RIGHT * 1.32 + UP * 0.72,
        ])
        ev_lo = VMobject(stroke_color=TEXT, stroke_width=4.5)
        ev_lo.set_points_as_corners([
            slot_c + LEFT * 1.35 + DOWN * 0.04,
            slot_c + LEFT * 0.45 + DOWN * 0.18,
            slot_c + RIGHT * 0.45 + DOWN * 0.42,
            slot_c + RIGHT * 1.32 + DOWN * 0.62,
        ])
        ev_tag = T("schematic", size=22, color=GREY).next_to(ev_ax, UP, buff=0.10)
        ev_lbl = T("evolution in the wild", size=28, color=TEXT, weight=BOLD).move_to([slot_c[0], -1.45, 0])
        icon1 = VGroup(ev_ax, ev_hi, ev_lo, ev_tag, ev_lbl)

        # 2. Ecological succession: bare ground -> grasses -> shrubs (NO forest, NO orange)
        patch_box = RoundedRectangle(corner_radius=0.10, width=3.2, height=1.65,
                                     stroke_color=TEXT, stroke_width=3, fill_color=SOIL_A, fill_opacity=0.35).move_to(slot_c)
        grass_blades = VGroup(*[
            Line(slot_c + np.array([gx, -0.58, 0]), slot_c + np.array([gx + 0.04, -0.15, 0]),
                 color=GREEN, stroke_width=3.5)
            for gx in np.linspace(-1.25, 1.25, 14)
        ])
        shrubs = VGroup(*[
            Ellipse(width=0.68, height=0.48, stroke_width=0, fill_color=GREEN, fill_opacity=0.88).move_to(slot_c + np.array([sx, -0.28, 0]))
            for sx in (-0.85, 0.0, 0.85)
        ])
        suc_lbl = T("ecological succession", size=28, color=TEXT, weight=BOLD).move_to([slot_c[0], -1.35, 0])
        suc_note = T("one possible path", size=22, color=GREY).next_to(suc_lbl, DOWN, buff=0.10)
        icon2 = VGroup(patch_box, grass_blades, shrubs, suc_lbl, suc_note)

        # 3. Climate-change shifts: schematic map grid with a few local poleward shift arrows in TEXT white
        grid = VGroup()
        for gx in np.linspace(-1.5, 1.5, 5):
            grid.add(Line(slot_c + [gx, -0.9, 0], slot_c + [gx, 0.9, 0], color=GREY, stroke_width=1.8, stroke_opacity=0.55))
        for gy in np.linspace(-0.9, 0.9, 5):
            grid.add(Line(slot_c + [-1.5, gy, 0], slot_c + [1.5, gy, 0], color=GREY, stroke_width=1.8, stroke_opacity=0.55))
        shift_arrows = VGroup(
            Arrow(slot_c + [-0.95, -0.35, 0], slot_c + [-0.72, 0.35, 0], color=TEXT, stroke_width=4, buff=0.02),
            Arrow(slot_c + [0.15, -0.45, 0], slot_c + [0.30, 0.25, 0], color=TEXT, stroke_width=4, buff=0.02),
            Arrow(slot_c + [1.05, -0.15, 0], slot_c + [1.18, 0.55, 0], color=TEXT, stroke_width=4, buff=0.02),
        )
        clim_lbl = T("climate-change shifts", size=28, color=TEXT, weight=BOLD).move_to([slot_c[0], -1.45, 0])
        icon3 = VGroup(grid, shift_arrows, clim_lbl)

        self.at("evolution in the wild")
        self.play(Create(ev_ax), FadeIn(ev_tag), FadeIn(ev_lbl), run_time=0.45)
        self.play(Create(ev_hi), Create(ev_lo), run_time=0.75)

        self.at("ecological succession")
        self.play(FadeOut(icon1), FadeIn(patch_box), FadeIn(suc_lbl), FadeIn(suc_note), run_time=0.45)
        self.play(FadeIn(grass_blades, shift=UP * 0.12), run_time=0.55)
        self.play(FadeIn(shrubs, scale=0.8), run_time=0.55)

        self.at("climate change shifts")
        self.play(FadeOut(icon2), Create(grid), FadeIn(clim_lbl), run_time=0.45)
        self.play(LaggedStart(*[GrowArrow(a) for a in shift_arrows], lag_ratio=0.2), run_time=0.65)

        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        # Start from the corner badge and grow into the full HopLadder at frame left
        badge = level_badge(3)
        pair = build_pair_timeline(np.array([4.15, -0.15, 0]), scale=0.84)
        self.add(badge, pair, scope_tag("schematic"))

        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(
            rungs, here=3,
            x=-5.65, y_bottom=-2.45, spacing=1.35, text_w=6.5,
            hex_h=0.68, level_size=22, title_size=24, note_size=22
        )

        self.at("comparing")
        self.play(ReplacementTransform(badge, lad), run_time=0.65)
        r0 = lad.fill(0, "Track one place over years")
        self.play(FadeIn(r0, shift=RIGHT * 0.15), run_time=0.45)

        self.at("over")
        r1 = lad.fill(1, "Compare affected and unaffected sites")
        self.play(FadeIn(r1, shift=RIGHT * 0.15), run_time=0.45)

        self.at("years")
        r2 = lad.fill(2, "Subtract the comparison site's change")
        self.play(FadeIn(r2, shift=RIGHT * 0.15), run_time=0.45)

        self.at("scientists")
        r3 = lad.fill(3, "Test rival causes and assumptions")
        self.play(FadeIn(r3, shift=RIGHT * 0.15), run_time=0.45)

        self.finish()


class S14End(EndCard):
    LINE = "Comparing places over many years lets scientists test what caused a change in nature."
