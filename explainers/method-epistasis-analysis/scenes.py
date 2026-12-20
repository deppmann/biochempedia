# =============================================================================
# PLAN — Epistasis Analysis: Ordering Genes with Double Mutants
# =============================================================================
#
# COLOUR MAP (one colour per concept for the entire film):
#   AMBER      (#F2A93B)  — gene A (and gene A lost rim, tag, block)
#   TEAL       (#3FB8C0)  — gene B (and gene B lost rim, tag, block)
#   PURPLE     (#A77BDB)  — double-mutant dish rim and tag
#   LIGHT_GRAY (#B8C0CC)  — cells and the normal dish rim/tag
#   GREEN      (#5BC27A)  — every growth bar at any height ("new cells")
#   CORAL      (#F26B5B)  — inhibition (flat T-bars)
#   SLATE      (#6B7689)  — neutral speaker in the Grade 7 alarm analogy
#   TEXT       (#E8EAF0)  — neutral white-outlined blocks (?, earlier, later,
#                           mute switch), labels, rails/rungs
#   GOLD       (#D4A843)  — level badge active rung, level name, Hex bonds/feet
#   GREY       (#8B93A1)  — axis lines and bottom-right "schematic" scope tag
#
# CARRIED WORLD:
#   Top-down circular culture dish(es) of drifting LIGHT_GRAY cells linked to a
#   horizontal pathway track and GREEN "new cells" growth bars on a shared axis.
#   Every cell population position is seeded deterministically with
#   np.random.default_rng(seed) and driven by ValueTracker / real motion updaters
#   tied to the growth bar height.
#
# PER-SCENE CHANGE LOG (what moves/changes and what it is computed from):
#   s00_g7_hook       — Dish cells grow from starting count into two ghosted
#                       outcomes (tall GREEN bar vs flat 0 bar) driven by a
#                       growth tracker; two "?" blocks swap positions on track.
#   s01_title         — Standard TitleCard (no level badge).
#   s02_g7_analogy    — Alarm sound-wave arcs animate outward from speaker;
#                       mute switch presses T-bar to silence them; switch cracks
#                       and drops (rings), speaker cracks and drops (silent),
#                       both crack and drop (silent), arrow "switch -> speaker"
#                       and "later" highlight appear.
#   s03_hs_singles    — Hex hops Grade 7 -> High school. Three dishes start with
#                       equal cell counts (N0=6); stopwatch hand sweeps 0->1
#                       while cells multiply and GREEN bars grow to computed
#                       heights (normal=0.5, A=1.0, B=0.0); gene A/B blocks crack
#                       off on their cues and swap once with "?" on the track.
#   s04_hs_double     — AMBER and TEAL loss marks slide into a new PURPLE-rimmed
#                       double-mutant dish; neutral "earlier -> later -> growth"
#                       blocks crack; faint dashed line stops at broken "later".
#   s05_hs_uses       — Three labeled schematic objects pop in one per clause
#                       with active motion: dividing cells (cancer biologist),
#                       branching signal dot (developmental geneticist), growing
#                       nerve-fiber tip (neuroscientist).
#   s06_col_readout   — Hex hops High school -> College. Four dishes fill side by
#                       side on one shared axis (normal mid, A tall, B zero,
#                       double "Result?"); guide lines sweep from A and B bars
#                       to the double slot, then "matches neither" flashes once.
#   s07_col_predict   — Double-mutant dish packs with cells and its GREEN bar
#                       rises to match gene A's bar height (both 1.0); dashed
#                       match line links bar tops; "Which gene acts later?" cue.
#   s08_pause         — PredictPause holding the exact final frame of s07.
#   s09_col_reveal    — Dashed match line brightens, "later" + "epistatic" attach
#                       to gene A while B dims briefly ("masked"). Then pathway
#                       diagram enlarges: T-bar from B to A and A to growth.
#                       Bar height computed from brake state: normal=0.5,
#                       B lost=0.0, both lost=1.0 (with double-mutant inset).
#   s10_grad_controls — Hex hops College -> Graduate. Checkmarks appear on A, B,
#                       normal. Failure case briefly raises B's bar to 1.0
#                       ("Cannot infer order") then restores. Zoom to gene A
#                       slot: empty dashed "null mutant / zero activity" morphs
#                       into half-filled "partial" block while double bar drops
#                       to ambiguous 0.5 ("possible result").
#   s11_grad_limits   — Single chain splits into two parallel tracks (B top,
#                       A bottom) with double bar at 0.5 ("possible result"),
#                       re-merges into one chain with dashed "inferred gene
#                       order" arrow, then slides apart as a neutral "?" block
#                       fades into the gap.
#   s12_grad_enabled  — Two schematic objects animate in one per clause: cell
#                       outline breaking into tidy dots ("programmed cell death")
#                       and membrane pinching off moving cargo dots ("vesicle
#                       secretion").
#   s13_close         — Corner badge expands into full HopLadder at left (here=3)
#                       with gene A + double-mutant matching panels at right.
#                       Four rungs fill from bottom to top on the scripted cues.
#   s14_end           — Standard EndCard (exact take-home line, no level badge).
# =============================================================================

import numpy as np
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Palette
AMBER = "#F2A93B"      # gene A
TEAL = "#3FB8C0"       # gene B
PURPLE = "#A77BDB"     # double mutant
LIGHT_GRAY = "#B8C0CC" # normal dish & cells
GREEN = "#5BC27A"      # every growth bar
CORAL = "#F26B5B"      # inhibition (T-bars)
SLATE = "#6B7689"      # alarm speaker (neutral)
# TEXT, GOLD, GREY, BG imported from bp_parts / bp_style

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Level Badge
def level_badge(level_index=0):
    """Mini hop ladder in top-left safe box: x in [-6.3, -3.6], y in [1.7, 3.5]."""
    x_rail = -5.85
    half = 0.22
    y_bot = 1.92
    spacing = 0.40
    top = y_bot + 3 * spacing

    rails = VGroup(
        Line([x_rail - half, y_bot - 0.12, 0], [x_rail - half, top + 0.34, 0], color=TEXT, stroke_width=2.6),
        Line([x_rail + half, y_bot - 0.12, 0], [x_rail + half, top + 0.34, 0], color=TEXT, stroke_width=2.6),
    )
    rungs = VGroup(*[
        Line([x_rail - half, y_bot + i * spacing, 0], [x_rail + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=3.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line(
        [x_rail - half * 0.82, y_bot + level_index * spacing, 0],
        [x_rail + half * 0.82, y_bot + level_index * spacing, 0],
        color=GOLD, stroke_width=3.8,
    )
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.36)
    hx.layout_ok = True
    hx.move_to([x_rail, y_bot + level_index * spacing + hx.height / 2 + 0.03, 0])

    # Level name sits to the right, bold GOLD size 28 (fits cleanly inside x <= -3.6)
    # Wait: TASK.md asks for size 32; keep "High school" tight by starting rail at -6.02
    label = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    label.move_to([x_rail + half + 0.16, y_bot + 1.5 * spacing, 0], aligned_edge=LEFT)

    badge = VGroup(rails, rungs, gold_rung, hx, label)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold = gold_rung
    badge.hex = hx
    badge.label = label
    badge.x_rail = x_rail
    badge.half = half
    badge.y_bot = y_bot
    badge.spacing = spacing
    badge.level_index = level_index
    return badge


def badge_stand_pos(badge, idx):
    return np.array([
        badge.x_rail,
        badge.y_bot + idx * badge.spacing + badge.hex.height / 2 + 0.03,
        0.0,
    ])


def badge_hop(scene, badge, new_idx, run_time=0.6):
    """Hop Hex up one rung, move gold bar, swap level label, gentle 1.15x pulse once."""
    new_label = T(LEVEL_NAMES[new_idx], size=30, color=GOLD, weight=BOLD)
    new_label.move_to(badge.label.get_left(), aligned_edge=LEFT)
    old_label = badge.label
    badge.label = new_label
    badge.level_index = new_idx

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(badge_stand_pos(badge, new_idx)),
        badge.gold.animate.move_to([badge.x_rail, badge.y_bot + new_idx * badge.spacing, 0]),
        Succession(FadeOut(old_label, run_time=run_time * 0.4), FadeIn(new_label, run_time=run_time * 0.6)),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.submobjects = [badge.rails, badge.rungs, badge.gold, badge.hex, new_label]
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)


# ------------------------------------------------------------------ Dish & Cell Helpers
def _cell_coords(n_cells, max_r, seed=0):
    rng = np.random.default_rng(seed)
    pts = []
    # Rejection sampling with minimum spacing so cells look cleanly distributed
    min_d = max_r * 0.34 if n_cells <= 10 else max_r * 0.24
    for _ in range(n_cells):
        best = None
        for _try in range(40):
            ang = rng.uniform(0, 2 * np.pi)
            rad = max_r * np.sqrt(rng.uniform(0.02, 0.86))
            cand = np.array([rad * np.cos(ang), rad * np.sin(ang), 0.0])
            if all(np.linalg.norm(cand - p) >= min_d for p in pts):
                best = cand
                break
        if best is None:
            ang = rng.uniform(0, 2 * np.pi)
            rad = max_r * np.sqrt(rng.uniform(0.02, 0.85))
            best = np.array([rad * np.cos(ang), rad * np.sin(ang), 0.0])
        pts.append(best)
    return pts


def make_dish(center=(0, 0, 0), radius=0.72, rim_color=LIGHT_GRAY, n_start=6, n_extra=0,
              seed=1, cell_r=0.072, tracker=None, drift=True, rim_w=3.5, fill_opacity=0.06):
    """Circular culture dish with deterministic LIGHT_GRAY cells.
    If `tracker` (0..1) is passed, extra cells smoothly appear as tracker rises."""
    c = np.array([center[0], center[1], 0.0])
    rim = Circle(radius=radius, stroke_color=rim_color, stroke_width=rim_w,
                 fill_color=rim_color, fill_opacity=fill_opacity).move_to(c)
    rim.layout_ok = True

    total = n_start + n_extra
    pts = _cell_coords(total, radius - cell_r - 0.06, seed=seed)
    rng = np.random.default_rng(seed + 101)

    start_cells = VGroup()
    extra_cells = VGroup()
    for i, p in enumerate(pts):
        d = Dot(point=c + p, radius=cell_r, color=LIGHT_GRAY, fill_opacity=0.92)
        d.layout_ok = True
        d._base = p.copy()
        d._phase = float(rng.uniform(0, 2 * np.pi))
        d._speed = float(rng.uniform(1.1, 2.0))
        d._amp = float(rng.uniform(0.025, 0.048))
        if i < n_start:
            start_cells.add(d)
        else:
            d.set_opacity(0.0 if tracker is not None else 0.92)
            extra_cells.add(d)

    dish = VGroup(rim, start_cells, extra_cells)
    dish.rim = rim
    dish.start_cells = start_cells
    dish.extra_cells = extra_cells
    dish.center_pt = c

    if drift or tracker is not None:
        state = {"t": 0.0}

        def _upd(mob, dt):
            state["t"] += dt
            t = state["t"]
            ctr = mob.rim.get_center()
            if drift:
                for cell in mob.start_cells:
                    off = cell._amp * np.array([np.cos(cell._speed * t + cell._phase),
                                                  np.sin(cell._speed * t * 0.85 + cell._phase), 0.0])
                    cell.move_to(ctr + cell._base + off)
            if tracker is not None and len(mob.extra_cells) > 0:
                val = np.clip(tracker.get_value(), 0.0, 1.0)
                k = len(mob.extra_cells)
                for idx, cell in enumerate(mob.extra_cells):
                    thresh = (idx + 0.3) / max(k, 1)
                    op = np.clip((val - thresh + 0.12) / 0.12, 0.0, 0.92)
                    cell.set_opacity(op)
                    if drift and op > 0.02:
                        off = cell._amp * np.array([np.cos(cell._speed * t + cell._phase),
                                                      np.sin(cell._speed * t * 0.85 + cell._phase), 0.0])
                        cell.move_to(ctr + cell._base + off)
            elif drift:
                for cell in mob.extra_cells:
                    off = cell._amp * np.array([np.cos(cell._speed * t + cell._phase),
                                                  np.sin(cell._speed * t * 0.85 + cell._phase), 0.0])
                    cell.move_to(ctr + cell._base + off)

        dish.add_updater(_upd)

    return dish


def make_growth_bar(x, y_base, width=0.58, max_h=1.75, tracker=None, color=GREEN):
    """Vertical GREEN bar driven by a ValueTracker (0..1)."""
    bg_outline = Rectangle(width=width, height=max_h, stroke_color=GREY, stroke_width=1.4,
                           stroke_opacity=0.35, fill_opacity=0.0)
    bg_outline.move_to([x, y_base + max_h / 2, 0])
    bg_outline.layout_ok = True

    def _build():
        val = 0.0 if tracker is None else float(np.clip(tracker.get_value(), 0.0, 1.0))
        h = max(0.02, val * max_h)
        r = Rectangle(width=width, height=h, stroke_width=0.0,
                      fill_color=color, fill_opacity=0.95 if val > 0.01 else 0.0)
        r.move_to([x, y_base + h / 2, 0])
        r.layout_ok = True
        return r

    bar = always_redraw(_build) if tracker is not None else _build()
    g = VGroup(bg_outline, bar)
    g.bg = bg_outline
    g.bar = bar
    g.x = x
    g.y_base = y_base
    g.max_h = max_h
    return g


def make_panel_col(label_text, rim_color, x, tracker, dish_y=0.62, bar_base=-2.15,
                   dish_r=0.66, max_h=1.60, n_start=6, n_extra=18, seed=1,
                   label_color=None, label_size=24):
    """Integrated label (above) + dish + GREEN growth bar sharing one ValueTracker."""
    lbl_col = label_color or rim_color
    dish = make_dish(center=(x, dish_y, 0), radius=dish_r, rim_color=rim_color,
                     n_start=n_start, n_extra=n_extra, seed=seed, cell_r=0.068,
                     tracker=tracker, drift=True, rim_w=3.8)
    lbl = T(label_text, size=label_size, color=lbl_col, weight=BOLD)
    lbl.move_to([x, dish_y + dish_r + 0.30, 0])
    gbar = make_growth_bar(x, bar_base, width=0.58, max_h=max_h, tracker=tracker, color=GREEN)
    col = VGroup(dish, lbl, gbar)
    col.dish = dish
    col.label = lbl
    col.gbar = gbar
    col.tracker = tracker
    col.x = x
    return col


def make_block(text, color=TEXT, w=1.45, h=0.64, size=26, dashed=False, fill_opacity=0.16):
    """Pathway gene/question block."""
    if dashed:
        rect = DashedVMobject(
            RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=color, stroke_width=2.8),
            num_dashes=16, dashed_ratio=0.58,
        )
        bg = RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_width=0,
                              fill_color=color, fill_opacity=0.05)
        frame = VGroup(bg, rect)
    else:
        frame = RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=color,
                                 stroke_width=3.0, fill_color=color, fill_opacity=fill_opacity)
    lab = T(text, size=size, color=color, weight=BOLD)
    if lab.width > w - 0.2:
        lab.scale((w - 0.2) / lab.width)
    lab.move_to(frame.get_center())
    g = VGroup(frame, lab)
    g.frame = frame
    g.label = lab
    return g


def make_tbar(start, end, color=CORAL, stroke_w=5.0, dashed=False, cap_len=0.34):
    """Flat inhibition T-bar from start to end."""
    p0 = np.array([start[0], start[1], 0.0])
    p1 = np.array([end[0], end[1], 0.0])
    v = p1 - p0
    L = np.linalg.norm(v)
    if L < 1e-6:
        return VGroup()
    u = v / L
    perp = np.array([-u[1], u[0], 0.0])
    shaft = Line(p0, p1, color=color, stroke_width=stroke_w)
    if dashed:
        shaft = DashedLine(p0, p1, color=color, stroke_width=stroke_w, dash_length=0.16, dashed_ratio=0.58)
    cap = Line(p1 - perp * cap_len / 2, p1 + perp * cap_len / 2, color=color, stroke_width=stroke_w + 1.0)
    cap.set_cap_style(CapStyleType.ROUND)
    g = VGroup(shaft, cap)
    g.shaft = shaft
    g.cap = cap
    return g


def crack_mark(center, radius=0.42, color=CORAL):
    """Simple crisp X-crack overlay when a block/part is broken."""
    c = np.array([center[0], center[1], 0.0])
    l1 = Line(c + np.array([-radius * 0.65, -radius * 0.55, 0]),
              c + np.array([radius * 0.65, radius * 0.55, 0]), color=color, stroke_width=5.5)
    l2 = Line(c + np.array([-radius * 0.65, radius * 0.55, 0]),
              c + np.array([radius * 0.65, -radius * 0.55, 0]), color=color, stroke_width=5.5)
    l1.set_cap_style(CapStyleType.ROUND)
    l2.set_cap_style(CapStyleType.ROUND)
    g = VGroup(l1, l2)
    g.layout_ok = True
    return g


def make_stopwatch(center, radius=0.34, progress_tracker=None):
    """Shared stopwatch icon (no numbers) whose hand sweeps 0 -> 1."""
    c = np.array([center[0], center[1], 0.0])
    ring = Circle(radius=radius, stroke_color=TEXT, stroke_width=3.0, fill_color=BG, fill_opacity=0.8)
    ring.move_to(c)
    crown = Line(c + UP * radius, c + UP * (radius + 0.11), color=TEXT, stroke_width=4.0)
    knob = Line(c + UP * (radius + 0.11) + LEFT * 0.08,
                c + UP * (radius + 0.11) + RIGHT * 0.08, color=TEXT, stroke_width=3.5)

    def _hand():
        p = 0.0 if progress_tracker is None else float(np.clip(progress_tracker.get_value(), 0.0, 1.0))
        ang = np.pi / 2 - p * 2 * np.pi
        end = c + (radius - 0.08) * np.array([np.cos(ang), np.sin(ang), 0.0])
        h = Line(c, end, color=GOLD, stroke_width=3.4)
        h.set_cap_style(CapStyleType.ROUND)
        h.layout_ok = True
        return h

    hand = always_redraw(_hand) if progress_tracker is not None else _hand()
    pin = Dot(c, radius=0.04, color=GOLD)
    g = VGroup(ring, crown, knob, hand, pin)
    g.layout_ok = True
    return g


def checkmark(center, size=0.30, color=GREEN):
    c = np.array([center[0], center[1], 0.0])
    p1 = c + np.array([-size * 0.55, 0.0, 0.0])
    p2 = c + np.array([-size * 0.12, -size * 0.42, 0.0])
    p3 = c + np.array([size * 0.62, size * 0.48, 0.0])
    m = VMobject(color=color, stroke_width=5.5)
    m.set_points_as_corners([p1, p2, p3])
    m.set_cap_style(CapStyleType.ROUND)
    m.joint_type = LineJointType.ROUND
    m.layout_ok = True
    return m


# ------------------------------------------------------------------ Alarm Rig (s02)
def make_alarm_rig(center=(0.6, 0.0, 0)):
    cx, cy = center[0], center[1]
    # Alarm clock body (neutral WHITE/TEXT)
    clock_body = RoundedRectangle(corner_radius=0.22, width=1.65, height=1.25,
                                  stroke_color=TEXT, stroke_width=3.4, fill_color=TEXT, fill_opacity=0.08)
    clock_body.move_to([cx - 2.3, cy, 0])
    alarm_dot = Dot([cx - 2.3, cy + 0.28, 0], radius=0.11, color=GOLD)
    alarm_txt = T("alarm on", size=22, color=TEXT).move_to([cx - 2.3, cy - 0.16, 0])
    clock = VGroup(clock_body, alarm_dot, alarm_txt)

    # Round mute switch (WHITE/TEXT) — generously sized so text never crowds border
    sw_pos = np.array([cx + 0.1, cy, 0])
    sw_circ = Circle(radius=0.74, stroke_color=TEXT, stroke_width=3.4, fill_color=TEXT, fill_opacity=0.10).move_to(sw_pos)
    sw_lbl = T("mute\nswitch", size=24, color=TEXT, line_spacing=0.85).move_to(sw_pos)
    switch = VGroup(sw_circ, sw_lbl)

    # Speaker cone (SLATE)
    sp_pos = np.array([cx + 2.55, cy, 0])
    sp_box = RoundedRectangle(corner_radius=0.1, width=0.58, height=0.72,
                              stroke_color=SLATE, stroke_width=3.2, fill_color=SLATE, fill_opacity=0.45).move_to(sp_pos + LEFT * 0.26)
    sp_cone = Polygon(
        sp_pos + np.array([0.02, 0.36, 0]),
        sp_pos + np.array([0.62, 0.72, 0]),
        sp_pos + np.array([0.62, -0.72, 0]),
        sp_pos + np.array([0.02, -0.36, 0]),
        stroke_color=SLATE, stroke_width=3.2, fill_color=SLATE, fill_opacity=0.35,
    )
    sp_lbl = T("speaker", size=24, color=TEXT).move_to(sp_pos + DOWN * 1.12)
    speaker = VGroup(sp_box, sp_cone, sp_lbl)

    # Wire from clock to switch
    wire = Line(clock_body.get_right(), sw_circ.get_left(), color=TEXT, stroke_width=3.0)
    # Neutral flat T-bar from mute switch to speaker
    tbar = make_tbar(sw_circ.get_right(), sp_box.get_left() + LEFT * 0.08, color=TEXT, stroke_w=4.0, cap_len=0.36)

    # Sound-wave arcs (animated by phase ValueTracker)
    wave_origin = sp_pos + RIGHT * 0.78
    waves = VGroup()
    for i in range(3):
        arc = Arc(radius=0.32 + i * 0.28, start_angle=-0.55, angle=1.10,
                  stroke_color=TEXT, stroke_width=3.6, arc_center=wave_origin)
        arc.layout_ok = True
        waves.add(arc)

    rig = VGroup(clock, wire, switch, tbar, speaker, waves)
    rig.clock = clock
    rig.wire = wire
    rig.switch = switch
    rig.sw_pos = sw_pos
    rig.tbar = tbar
    rig.speaker = speaker
    rig.sp_pos = sp_pos
    rig.sp_box = sp_box
    rig.sp_cone = sp_cone
    rig.waves = waves
    rig.wave_origin = wave_origin
    return rig


# ------------------------------------------------------------------ Shared Predict World (s07 & s08)
def build_four_panel_world(vals=(0.5, 1.0, 0.0, 1.0), show_question=True, show_match=True):
    """Exact four-panel layout shared by s06, s07, s08_pause, s09."""
    xs = [-4.2, -1.4, 1.4, 4.2]
    axis_y = -2.05
    t_norm = ValueTracker(vals[0])
    t_a = ValueTracker(vals[1])
    t_b = ValueTracker(vals[2])
    t_d = ValueTracker(vals[3])

    col_norm = make_panel_col("normal", LIGHT_GRAY, xs[0], t_norm, dish_y=0.55, bar_base=axis_y,
                              dish_r=0.64, max_h=1.55, n_start=6, n_extra=10, seed=10, label_size=24)
    col_a = make_panel_col("gene A lost", AMBER, xs[1], t_a, dish_y=0.55, bar_base=axis_y,
                           dish_r=0.64, max_h=1.55, n_start=6, n_extra=20, seed=20, label_size=24)
    col_b = make_panel_col("gene B lost", TEAL, xs[2], t_b, dish_y=0.55, bar_base=axis_y,
                           dish_r=0.64, max_h=1.55, n_start=6, n_extra=18, seed=30, label_size=24)
    col_d = make_panel_col("double mutant", PURPLE, xs[3], t_d, dish_y=0.55, bar_base=axis_y,
                           dish_r=0.64, max_h=1.55, n_start=6, n_extra=20, seed=40, label_size=24)

    # Shared baseline axis
    axis = Line([xs[0] - 0.72, axis_y, 0], [xs[3] + 0.72, axis_y, 0], color=GREY, stroke_width=2.6)
    axis_lbl = T("new cells", size=24, color=TEXT).move_to([0.0, axis_y - 0.36, 0])

    match_line = DashedLine(
        [xs[1], axis_y + 1.55, 0], [xs[3], axis_y + 1.55, 0],
        color=AMBER, stroke_width=3.2, dash_length=0.18,
    )
    match_line.layout_ok = True

    grp = VGroup(axis, axis_lbl, col_norm, col_a, col_b, col_d)
    if show_match:
        grp.add(match_line)

    grp.cols = (col_norm, col_a, col_b, col_d)
    grp.trackers = (t_norm, t_a, t_b, t_d)
    grp.xs = xs
    grp.axis = axis
    grp.axis_y = axis_y
    grp.axis_lbl = axis_lbl
    grp.match_line = match_line
    return grp


# =============================================================================
# SCENES
# =============================================================================

class S00G7Hook(SpokenScene):
    def construct(self):
        # Carried world: large dish at top + pathway track + GREEN growth bar
        g_main = ValueTracker(0.5)
        main_dish = make_dish(center=(0.0, 1.35, 0), radius=1.22, rim_color=LIGHT_GRAY,
                              n_start=8, n_extra=14, seed=7, cell_r=0.095, tracker=g_main, drift=True, rim_w=4.2)

        # Pathway track below
        q1 = make_block("?", color=TEXT, w=1.45, h=0.72, size=34)
        q2 = make_block("?", color=TEXT, w=1.45, h=0.72, size=34)
        q1.move_to([-2.4, -1.55, 0])
        q2.move_to([0.0, -1.55, 0])
        arr1 = Arrow(q1.get_right() + RIGHT * 0.08, q2.get_left() + LEFT * 0.08, buff=0,
                     color=TEXT, stroke_width=3.6, max_tip_length_to_length_ratio=0.22)
        g_bar_lbl = T("growth", size=28, color=GREEN, weight=BOLD).move_to([3.3, -2.55, 0])
        g_bar = make_growth_bar(3.3, -2.20, width=0.72, max_h=1.55, tracker=g_main, color=GREEN)
        arr2 = Arrow(q2.get_right() + RIGHT * 0.08, [2.75, -1.55, 0], buff=0,
                     color=TEXT, stroke_width=3.6, max_tip_length_to_length_ratio=0.22)

        self.add(main_dish, q1, q2, arr1, arr2, g_bar, g_bar_lbl, scope_tag("schematic"))

        # Two ghosted side-by-side outcome dishes on "grow or stop"
        self.at("grow or stop")
        t_grow = ValueTracker(0.0)
        t_stop = ValueTracker(0.0)
        dish_grow = make_dish(center=(-3.8, 1.35, 0), radius=0.92, rim_color=LIGHT_GRAY,
                              n_start=6, n_extra=20, seed=11, cell_r=0.075, tracker=t_grow, drift=True, rim_w=3.2)
        dish_stop = make_dish(center=(3.8, 1.35, 0), radius=0.92, rim_color=LIGHT_GRAY,
                              n_start=6, n_extra=0, seed=11, cell_r=0.075, tracker=t_stop, drift=True, rim_w=3.2)
        lbl_grow = T("grow", size=28, color=GREEN, weight=BOLD).move_to([-3.8, 0.08, 0])
        lbl_stop = T("stop", size=28, color=TEXT, weight=BOLD).move_to([3.8, 0.08, 0])
        bar_grow = make_growth_bar(-5.25, 0.55, width=0.44, max_h=1.55, tracker=t_grow, color=GREEN)
        bar_stop = make_growth_bar(5.25, 0.55, width=0.44, max_h=1.55, tracker=t_stop, color=GREEN)

        self.play(
            FadeIn(dish_grow), FadeIn(dish_stop),
            FadeIn(lbl_grow), FadeIn(lbl_stop),
            FadeIn(bar_grow), FadeIn(bar_stop),
            run_time=0.45,
        )
        self.play(t_grow.animate.set_value(1.0), run_time=1.35, rate_func=smooth)

        # Swap the two "?" blocks on "which gene acts first"
        self.at("which gene acts first")
        p1, p2 = q1.get_center().copy(), q2.get_center().copy()
        q_mid = T("?", size=38, color=GOLD, weight=BOLD).move_to((p1 + p2) / 2 + UP * 0.62)
        self.play(
            q1.animate(path_arc=0.8).move_to(p2),
            q2.animate(path_arc=0.8).move_to(p1),
            FadeIn(q_mid, scale=1.2),
            run_time=1.0,
            rate_func=smooth,
        )
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Epistasis Analysis: Ordering Genes with Double Mutants"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        # Small carried dish tucked gently on the left (below badge)
        small_dish = make_dish(center=(-4.95, -0.55, 0), radius=0.72, rim_color=LIGHT_GRAY,
                               n_start=6, n_extra=6, seed=7, cell_r=0.068, drift=True, rim_w=3.0)
        rig = make_alarm_rig(center=(1.0, 0.15, 0))
        title_lbl = T("epistasis analysis", size=34, color=GOLD, weight=BOLD).move_to([1.0, 2.55, 0])

        # Sound-wave pulsing updater controlled by active flag
        wave_on = {"active": True, "t": 0.0}

        def _wave_upd(mob, dt):
            wave_on["t"] += dt
            if not wave_on["active"]:
                for arc in mob:
                    arc.set_stroke(opacity=0.0)
                return
            for i, arc in enumerate(mob):
                phase = (wave_on["t"] * 1.9 + i * 0.33) % 1.0
                arc.set_stroke(opacity=0.95 * (1.0 - phase) + 0.1)

        rig.waves.add_updater(_wave_upd)

        self.add(badge, small_dish, scope_tag("schematic"))
        self.play(FadeIn(rig.clock), FadeIn(rig.wire), FadeIn(rig.switch),
                  FadeIn(rig.tbar), FadeIn(rig.speaker), FadeIn(rig.waves), run_time=0.5)

        self.at("epistasis analysis")
        self.play(FadeIn(title_lbl, shift=DOWN * 0.12), run_time=0.45)

        # Intact mute switch presses T-bar onto speaker, waves stop
        self.at("a ringing alarm has a mute switch")
        wave_on["active"] = True
        self.wait(0.8)
        self.play(rig.tbar.animate.shift(RIGHT * 0.16), run_time=0.35)
        wave_on["active"] = False
        silent_tag = T("silent", size=26, color=TEXT, weight=BOLD).move_to(rig.wave_origin + RIGHT * 0.65)
        self.play(FadeIn(silent_tag), run_time=0.25)

        # Break the switch -> keeps ringing
        self.at("break the switch")
        self.play(FadeOut(silent_tag), run_time=0.2)
        sw_orig = rig.switch.get_center().copy()
        tb_orig = rig.tbar.get_center().copy()
        sw_crack = crack_mark(sw_orig, radius=0.52, color=CORAL)
        self.play(FadeIn(sw_crack), run_time=0.22)
        self.play(
            rig.switch.animate.shift(DOWN * 1.35).set_opacity(0.25),
            sw_crack.animate.shift(DOWN * 1.35).set_opacity(0.25),
            rig.tbar.animate.set_opacity(0.0),
            run_time=0.55,
        )
        wave_on["active"] = True
        ring_tag = T("rings", size=26, color=GOLD, weight=BOLD).move_to(rig.wave_origin + RIGHT * 1.15)
        self.play(FadeIn(ring_tag), run_time=0.25)

        # Quick reset before breaking speaker (single animate chain per submobject!)
        self.at("break the speaker")
        self.play(
            FadeOut(ring_tag), FadeOut(sw_crack),
            rig.switch[0].animate.move_to(rig.sw_pos).set_stroke(opacity=1.0).set_fill(opacity=0.10),
            rig.switch[1].animate.move_to(rig.sw_pos).set_opacity(1.0),
            rig.tbar.animate.move_to(tb_orig - RIGHT * 0.16).set_opacity(1.0),
            run_time=0.35,
        )
        sp_orig = rig.speaker.get_center().copy()
        sp_box_orig = rig.sp_box.get_center().copy()
        sp_cone_orig = rig.sp_cone.get_center().copy()
        sp_lbl_orig = rig.speaker[2].get_center().copy()
        sp_crack = crack_mark(sp_orig + UP * 0.15, radius=0.56, color=CORAL)
        wave_on["active"] = False
        self.play(FadeIn(sp_crack), run_time=0.22)
        self.play(
            rig.speaker.animate.shift(DOWN * 1.15).set_opacity(0.25),
            sp_crack.animate.shift(DOWN * 1.15).set_opacity(0.25),
            run_time=0.5,
        )
        silent_tag2 = T("silent", size=26, color=TEXT, weight=BOLD).move_to(rig.wave_origin + RIGHT * 0.65)
        self.play(FadeIn(silent_tag2), run_time=0.25)

        # Quick reset and break both (single animate chain per submobject!)
        self.at("break both")
        self.play(
            FadeOut(silent_tag2), FadeOut(sp_crack),
            rig.sp_box.animate.move_to(sp_box_orig).set_stroke(opacity=1.0).set_fill(opacity=0.45),
            rig.sp_cone.animate.move_to(sp_cone_orig).set_stroke(opacity=1.0).set_fill(opacity=0.35),
            rig.speaker[2].animate.move_to(sp_lbl_orig).set_opacity(1.0),
            run_time=0.35,
        )
        sw_crack2 = crack_mark(sw_orig, radius=0.52, color=CORAL)
        sp_crack2 = crack_mark(sp_orig + UP * 0.15, radius=0.56, color=CORAL)
        self.play(FadeIn(sw_crack2), FadeIn(sp_crack2), run_time=0.22)
        self.play(
            rig.switch.animate.shift(DOWN * 1.35).set_opacity(0.22),
            sw_crack2.animate.shift(DOWN * 1.35).set_opacity(0.22),
            rig.speaker.animate.shift(DOWN * 1.15).set_opacity(0.22),
            sp_crack2.animate.shift(DOWN * 1.15).set_opacity(0.22),
            rig.tbar.animate.set_opacity(0.0),
            run_time=0.55,
        )
        silent_tag3 = T("silent", size=26, color=TEXT, weight=BOLD).move_to(rig.wave_origin + RIGHT * 0.65)
        self.play(FadeIn(silent_tag3), run_time=0.25)

        # Speaker comes later
        self.at("because the speaker comes later")
        later_lbl = T("later", size=28, color=GOLD, weight=BOLD).move_to(sp_orig + UP * 0.28)
        order_arr = T("switch → speaker", size=28, color=TEXT, weight=BOLD).move_to([1.0, -2.55, 0])
        self.play(FadeIn(later_lbl, scale=1.15), FadeIn(order_arr, shift=UP * 0.12), run_time=0.45)
        self.finish()


class S03HsSingles(SpokenScene):
    def construct(self):
        # Start badge on Grade 7 so the hop to High school is seen
        badge = level_badge(0)
        self.add(badge, scope_tag("schematic"))

        # Top heading
        hdr = T("loss-of-function mutants", size=32, color=TEXT, weight=BOLD).move_to([1.2, 2.85, 0])

        # Three dish-and-bar columns sharing one axis
        xs = [-3.3, 0.2, 3.7]
        axis_y = -2.25
        t_norm = ValueTracker(0.0)
        t_a = ValueTracker(0.0)
        t_b = ValueTracker(0.0)

        col_norm = make_panel_col("normal", LIGHT_GRAY, xs[0], t_norm, dish_y=0.32, bar_base=axis_y,
                                  dish_r=0.66, max_h=1.45, n_start=6, n_extra=10, seed=10, label_size=24)
        col_a = make_panel_col("gene A lost", AMBER, xs[1], t_a, dish_y=0.32, bar_base=axis_y,
                               dish_r=0.66, max_h=1.45, n_start=6, n_extra=20, seed=20, label_size=24)
        col_b = make_panel_col("gene B lost", TEAL, xs[2], t_b, dish_y=0.32, bar_base=axis_y,
                               dish_r=0.66, max_h=1.45, n_start=6, n_extra=0, seed=30, label_size=24)

        axis = Line([xs[0] - 0.85, axis_y, 0], [xs[2] + 0.85, axis_y, 0], color=GREY, stroke_width=2.6)
        axis_lbl = T("new cells", size=24, color=TEXT).move_to([0.2, axis_y - 0.36, 0])

        # Track blocks above the dishes
        blk_a = make_block("gene A", color=AMBER, w=1.45, h=0.60, size=26).move_to([-0.8, 1.85, 0])
        blk_b = make_block("gene B", color=TEAL, w=1.45, h=0.60, size=26).move_to([1.6, 1.85, 0])
        q_mid = T("?", size=34, color=GOLD, weight=BOLD).move_to([0.4, 1.85, 0])

        self.add(hdr, col_norm, col_a, col_b, axis, axis_lbl, blk_a, blk_b)

        # Hop cue
        self.at("first make loss")
        badge_hop(self, badge, 1, run_time=0.6)

        # Count new cells with shared stopwatch
        self.at("count new cells")
        sw_t = ValueTracker(0.0)
        sw = make_stopwatch(center=(-5.25, 0.28, 0), radius=0.42, progress_tracker=sw_t)
        self.play(FadeIn(sw), run_time=0.25)
        self.play(
            sw_t.animate.set_value(1.0),
            t_norm.animate.set_value(0.50),
            run_time=1.8,
            rate_func=linear,
        )

        # Losing gene A causes overgrowth
        self.at("losing gene A causes overgrowth")
        ca = crack_mark(blk_a.get_center(), radius=0.40, color=CORAL)
        self.play(FadeIn(ca), run_time=0.2)
        self.play(
            blk_a.animate.set_opacity(0.32),
            ca.animate.set_opacity(0.35),
            t_a.animate.set_value(1.0),
            run_time=1.1,
            rate_func=smooth,
        )

        # Losing gene B stops growth
        self.at("losing gene B stops growth")
        cb = crack_mark(blk_b.get_center(), radius=0.40, color=CORAL)
        self.play(FadeIn(cb), run_time=0.2)
        self.play(
            blk_b.animate.set_opacity(0.32),
            cb.animate.set_opacity(0.35),
            run_time=0.5,
        )

        # Opposite results show each role, not order -> swap A and B with "?"
        self.at("opposite results show each role")
        self.play(
            FadeOut(ca), FadeOut(cb),
            blk_a.frame.animate.set_stroke(opacity=1.0).set_fill(opacity=0.16),
            blk_a.label.animate.set_opacity(1.0),
            blk_b.frame.animate.set_stroke(opacity=1.0).set_fill(opacity=0.16),
            blk_b.label.animate.set_opacity(1.0),
            FadeIn(q_mid),
            run_time=0.35,
        )
        pa, pb = blk_a.get_center().copy(), blk_b.get_center().copy()
        self.play(
            blk_a.animate(path_arc=0.75).move_to(pb),
            blk_b.animate(path_arc=0.75).move_to(pa),
            run_time=1.0,
            rate_func=smooth,
        )
        self.finish()


class S04HsDouble(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge, scope_tag("schematic"))

        # Single-loss tags carrying over from left
        tag_a = make_block("gene A lost", color=AMBER, w=1.9, h=0.60, size=24).move_to([-4.2, 0.45, 0])
        tag_b = make_block("gene B lost", color=TEAL, w=1.9, h=0.60, size=24).move_to([-4.2, -0.55, 0])
        self.add(tag_a, tag_b)

        # Double-mutant dish (PURPLE rim) + blank GREEN bar slot
        d_dish = make_dish(center=(0.6, 0.85, 0), radius=0.98, rim_color=PURPLE,
                           n_start=6, n_extra=0, seed=40, cell_r=0.075, drift=True, rim_w=4.4)
        d_lbl = T("double mutant", size=28, color=PURPLE, weight=BOLD).move_to([0.6, -0.45, 0])
        q_dish = T("?", size=42, color=GOLD, weight=BOLD).move_to([3.35, 0.82, 0])
        bar_bg = make_growth_bar(3.35, -0.05, width=0.68, max_h=1.75, tracker=ValueTracker(0.0), color=GREEN)
        bar_lbl = T("new cells", size=24, color=TEXT).move_to([3.35, -0.42, 0])

        # Linear pathway track beneath
        blk_e = make_block("earlier", color=TEXT, w=1.65, h=0.68, size=26).move_to([-2.3, -2.05, 0])
        blk_l = make_block("later", color=TEXT, w=1.65, h=0.68, size=26).move_to([0.6, -2.05, 0])
        arr_el = Arrow(blk_e.get_right() + RIGHT * 0.08, blk_l.get_left() + LEFT * 0.08, buff=0,
                       color=TEXT, stroke_width=3.6, max_tip_length_to_length_ratio=0.22)
        g_lbl = T("growth", size=28, color=GREEN, weight=BOLD).move_to([3.35, -2.05, 0])
        arr_lg = Arrow(blk_l.get_right() + RIGHT * 0.08, g_lbl.get_left() + LEFT * 0.14, buff=0,
                       color=TEXT, stroke_width=3.6, max_tip_length_to_length_ratio=0.22)
        track_lbl = T("linear pathway", size=26, color=TEXT, weight=BOLD).move_to([0.6, -2.92, 0])

        self.add(d_dish, d_lbl, bar_bg, bar_lbl)

        self.at("double mutant")
        dot_a = Dot(tag_a.get_right(), radius=0.14, color=AMBER)
        dot_b = Dot(tag_b.get_right(), radius=0.14, color=TEAL)
        self.add(dot_a, dot_b)
        self.play(
            dot_a.animate.move_to([0.22, 1.48, 0]),
            dot_b.animate.move_to([0.98, 1.48, 0]),
            FadeIn(q_dish),
            run_time=0.95,
            rate_func=smooth,
        )

        self.at("one chain")
        self.play(FadeIn(blk_e), FadeIn(blk_l), Create(arr_el), Create(arr_lg), FadeIn(g_lbl), run_time=0.65)

        self.at("linear pathway")
        self.play(FadeIn(track_lbl), run_time=0.4)

        self.at("the double usually matches")
        ce = crack_mark(blk_e.get_center(), radius=0.42, color=CORAL)
        cl = crack_mark(blk_l.get_center(), radius=0.42, color=CORAL)
        self.play(FadeIn(ce), FadeIn(cl), q_dish.animate.scale(1.18), run_time=0.5)

        self.at("an earlier change")
        dashed = DashedLine(blk_e.get_right() + RIGHT * 0.06, blk_l.get_left() + LEFT * 0.04,
                            color=GOLD, stroke_width=4.0, dash_length=0.14)
        hi_box = SurroundingRectangle(blk_l, color=GOLD, stroke_width=3.5, buff=0.08, corner_radius=0.14)
        hi_box.layout_ok = True
        self.play(FadeOut(arr_el), Create(dashed), Create(hi_box), run_time=0.7)
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        # Small neutral linear-pathway emblem on left (no gene order revealed yet)
        e1 = make_block("?", color=TEXT, w=0.75, h=0.46, size=24).move_to([-5.35, -0.35, 0])
        e2 = make_block("?", color=TEXT, w=0.75, h=0.46, size=24).move_to([-4.05, -0.35, 0])
        ea = Arrow(e1.get_right() + RIGHT * 0.05, e2.get_left() + LEFT * 0.05, buff=0,
                   color=TEXT, stroke_width=3.0, max_tip_length_to_length_ratio=0.28)
        emblem = VGroup(e1, e2, ea)
        self.add(badge, emblem, scope_tag("schematic"))

        # 1) Cancer biologist: small culture dish of multiplying cells
        self.at("cancer biologists")
        t_c = ValueTracker(0.0)
        d_cancer = make_dish(center=(-1.0, 0.2, 0), radius=0.82, rim_color=LIGHT_GRAY,
                             n_start=5, n_extra=12, seed=51, cell_r=0.072, tracker=t_c, drift=True)
        l_cancer = T("cancer biologist", size=26, color=TEXT, weight=BOLD).move_to([-1.0, -1.05, 0])
        self.play(FadeIn(d_cancer), FadeIn(l_cancer), run_time=0.35)
        self.play(t_c.animate.set_value(1.0), run_time=1.8, rate_func=linear)

        # 2) Developmental geneticist: branching signal arrow with traveling dot
        self.at("developmental geneticists")
        self.play(FadeOut(d_cancer), FadeOut(l_cancer), run_time=0.25)
        stem = Line([-2.2, 0.2, 0], [-0.4, 0.2, 0], color=TEXT, stroke_width=3.8)
        br_up = Arrow([-0.4, 0.2, 0], [1.4, 1.0, 0], buff=0, color=AMBER, stroke_width=3.8, max_tip_length_to_length_ratio=0.18)
        br_dn = Arrow([-0.4, 0.2, 0], [1.4, -0.6, 0], buff=0, color=TEAL, stroke_width=3.8, max_tip_length_to_length_ratio=0.18)
        sig_dot = Dot([-2.2, 0.2, 0], radius=0.12, color=GOLD)
        sig_dot.layout_ok = True
        l_dev = T("developmental geneticist", size=26, color=TEXT, weight=BOLD).move_to([-0.2, -1.25, 0])
        self.play(Create(stem), Create(br_up), Create(br_dn), FadeIn(sig_dot), FadeIn(l_dev), run_time=0.45)
        self.play(sig_dot.animate.move_to([-0.4, 0.2, 0]), run_time=0.65)
        self.play(sig_dot.animate.move_to([1.2, 0.9, 0]), run_time=0.65)

        # 3) Neuroscientist: single nerve-fiber line with branching growing tip
        self.at("neuroscientists")
        self.play(FadeOut(stem), FadeOut(br_up), FadeOut(br_dn), FadeOut(sig_dot), FadeOut(l_dev), run_time=0.25)
        axon = Line([-2.4, 0.2, 0], [0.4, 0.2, 0], color=TEAL, stroke_width=4.4)
        tip1 = Line([0.4, 0.2, 0], [1.5, 0.95, 0], color=TEAL, stroke_width=3.4)
        tip2 = Line([0.4, 0.2, 0], [1.6, 0.15, 0], color=TEAL, stroke_width=3.4)
        tip3 = Line([0.4, 0.2, 0], [1.45, -0.65, 0], color=TEAL, stroke_width=3.4)
        l_neuro = T("neuroscientist", size=26, color=TEXT, weight=BOLD).move_to([-0.4, -1.25, 0])
        self.play(Create(axon), FadeIn(l_neuro), run_time=0.6)
        self.play(Create(tip1), Create(tip2), Create(tip3), run_time=0.95)
        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        # Start badge on High school so hop to College is seen
        badge = level_badge(1)
        world = build_four_panel_world(vals=(0.0, 0.0, 0.0, 0.0), show_match=False)
        t_norm, t_a, t_b, t_d = world.trackers
        res_q = T("Result?", size=26, color=GOLD, weight=BOLD).move_to([world.xs[3], world.axis_y + 0.85, 0])

        self.add(badge, world, res_q, scope_tag("schematic"))

        # Hop cue
        self.at("grow four dishes")
        badge_hop(self, badge, 2, run_time=0.6)

        # Fill first three bars in sync as named
        self.play(t_norm.animate.set_value(0.50), run_time=1.0, rate_func=smooth)

        self.at("gene A lost")
        self.play(t_a.animate.set_value(1.0), run_time=0.85, rate_func=smooth)

        self.at("gene B lost")
        # B stays at 0.0; brief highlight pulse on rim
        self.play(world.cols[2].dish.rim.animate.set_stroke(width=6.0), rate_func=there_and_back, run_time=0.5)

        self.at("double mutant")
        self.play(res_q.animate.scale(1.18), rate_func=there_and_back, run_time=0.5)

        # Thin horizontal guides from A and B bars toward double panel
        self.at("matches one single loss")
        g_a = DashedLine([world.xs[1] + 0.3, world.axis_y + 1.55, 0],
                         [world.xs[3] - 0.3, world.axis_y + 1.55, 0],
                         color=AMBER, stroke_width=2.8, dash_length=0.16)
        g_a.layout_ok = True
        self.play(Create(g_a), run_time=0.55)
        self.play(FadeOut(g_a), run_time=0.35)

        g_b = DashedLine([world.xs[2] + 0.3, world.axis_y + 0.06, 0],
                         [world.xs[3] - 0.3, world.axis_y + 0.06, 0],
                         color=TEAL, stroke_width=2.8, dash_length=0.16)
        g_b.layout_ok = True
        self.play(Create(g_b), run_time=0.5)
        self.play(FadeOut(g_b), run_time=0.3)

        self.at("or neither")
        neither_tag = T("matches neither", size=24, color=TEXT, weight=BOLD).move_to([world.xs[3], world.axis_y + 1.35, 0])
        self.play(FadeIn(neither_tag), run_time=0.3)
        self.play(FadeOut(neither_tag), run_time=0.4)
        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        world = build_four_panel_world(vals=(0.5, 1.0, 0.0, 0.0), show_match=False)
        t_norm, t_a, t_b, t_d = world.trackers
        self.add(badge, world, scope_tag("schematic"))

        self.at("losing gene A causes overgrowth")
        self.play(world.cols[1].dish.rim.animate.set_stroke(width=6.2), rate_func=there_and_back, run_time=0.7)

        self.at("losing gene B stops growth")
        self.play(world.cols[2].dish.rim.animate.set_stroke(width=6.2), rate_func=there_and_back, run_time=0.7)

        self.at("the double mutant also overgrows")
        self.play(t_d.animate.set_value(1.0), run_time=1.35, rate_func=smooth)
        self.play(Create(world.match_line), run_time=0.55)

        self.at("which gene acts later")
        q = question_card("Which gene acts later?", y=-3.05, color=GOLD, size=32)
        self.play(FadeIn(q), run_time=0.4)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Which gene acts later?"
    CARD = {"y": -3.05, "color": GOLD, "size": 32}
    RING_AT = (5.9, -2.35, 0)
    SECONDS = 4.5

    def backdrop(self):
        badge = level_badge(2)
        world = build_four_panel_world(vals=(0.5, 1.0, 0.0, 1.0), show_match=True)
        return VGroup(badge, world, scope_tag("schematic"))


class S09ColReveal(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        world = build_four_panel_world(vals=(0.5, 1.0, 0.0, 1.0), show_match=True)
        q = question_card("Which gene acts later?", y=-3.05, color=GOLD, size=32)
        self.add(badge, world, q, scope_tag("schematic"))

        self.at("gene A acts later")
        later_tag = T("later", size=26, color=AMBER, weight=BOLD).move_to([world.xs[1], 1.98, 0])
        self.play(
            FadeOut(q),
            world.match_line.animate.set_stroke(width=5.2, color=GOLD),
            FadeIn(later_tag, shift=DOWN * 0.1),
            run_time=0.6,
        )

        self.at("gene A is epistatic")
        epi_tag = T("epistatic", size=24, color=GOLD, weight=BOLD).move_to([world.xs[1], 2.40, 0])
        masked_tag = T("masked", size=24, color=GREY).move_to([world.xs[2], 1.98, 0])
        col_b = world.cols[2]
        self.play(
            FadeIn(epi_tag),
            FadeIn(masked_tag),
            col_b.dish.rim.animate.set_stroke(opacity=0.35).set_fill(opacity=0.02),
            col_b.dish.start_cells.animate.set_opacity(0.35),
            col_b.label.animate.set_opacity(0.35),
            run_time=0.65,
        )

        # Clear panels and enlarge "Possible pathway (schematic)"
        self.at("in this chain")
        self.play(
            FadeOut(world), FadeOut(later_tag), FadeOut(epi_tag), FadeOut(masked_tag),
            run_time=0.45,
        )

        pw_title = T("Possible pathway (schematic)", size=30, color=TEXT, weight=BOLD).move_to([0.9, 2.35, 0])
        blk_b = make_block("gene B", color=TEAL, w=1.75, h=0.78, size=28).move_to([-3.2, 0.15, 0])
        blk_a = make_block("gene A", color=AMBER, w=1.75, h=0.78, size=28).move_to([0.0, 0.15, 0])
        g_lbl = T("growth", size=30, color=GREEN, weight=BOLD).move_to([3.0, 0.15, 0])
        t_ba = make_tbar(blk_b.get_right() + RIGHT * 0.08, blk_a.get_left() + LEFT * 0.12,
                         color=CORAL, stroke_w=5.5, dashed=True, cap_len=0.40)
        t_ag = make_tbar(blk_a.get_right() + RIGHT * 0.08, g_lbl.get_left() + LEFT * 0.20,
                         color=CORAL, stroke_w=5.5, dashed=True, cap_len=0.40)

        bar_t = ValueTracker(0.5)
        bar_g = make_growth_bar(4.65, -1.00, width=0.68, max_h=2.00, tracker=bar_t, color=GREEN)
        cond_lbl = T("normal: mid growth", size=26, color=LIGHT_GRAY, weight=BOLD).move_to([0.4, -1.65, 0])

        self.play(
            FadeIn(pw_title), FadeIn(blk_b), FadeIn(blk_a), FadeIn(g_lbl),
            Create(t_ba), Create(t_ag), FadeIn(bar_g), FadeIn(cond_lbl),
            run_time=0.7,
        )

        # Highlight brake action
        self.at("holds that")
        self.play(t_ba.animate.set_stroke(width=7.5), rate_func=there_and_back, run_time=0.55)

        # B lost briefly -> bar drops to 0; then both lost -> bar rises tall
        self.at("without gene A")
        cond_b = T("B lost: brake presses fully", size=26, color=TEAL, weight=BOLD).move_to([0.4, -1.65, 0])
        self.play(
            swap(cond_lbl, cond_b, run_time=0.35),
            blk_b.animate.set_opacity(0.18),
            t_ba.animate.set_opacity(0.12),
            bar_t.animate.set_value(0.0),
            run_time=0.7,
        )

        self.at("losing B")
        cond_both = T("both lost: no brake remains", size=26, color=PURPLE, weight=BOLD).move_to([0.4, -1.65, 0])
        inset_dish = make_dish(center=(4.65, 2.18, 0), radius=0.48, rim_color=PURPLE,
                               n_start=5, n_extra=14, seed=40, cell_r=0.050, tracker=bar_t, drift=True, rim_w=3.2)
        inset_lbl = T("double", size=22, color=PURPLE).move_to([4.65, 1.44, 0])
        self.play(
            swap(cond_b, cond_both, run_time=0.35),
            blk_a.animate.set_opacity(0.18),
            t_ag.animate.set_opacity(0.12),
            bar_t.animate.set_value(1.0),
            FadeIn(inset_dish), FadeIn(inset_lbl),
            run_time=0.85,
        )
        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        # Start badge on College so hop to Graduate is seen
        badge = level_badge(2)
        world = build_four_panel_world(vals=(0.5, 1.0, 0.0, 1.0), show_match=False)
        t_norm, t_a, t_b, t_d = world.trackers
        self.add(badge, world, scope_tag("schematic"))

        self.at("what could fool")
        badge_hop(self, badge, 3, run_time=0.6)

        # Checkmarks on normal, A, B
        self.at("normal cells should grow")
        ck_n = checkmark([world.xs[0], 2.02, 0], size=0.32, color=GREEN)
        self.play(FadeIn(ck_n), run_time=0.3)

        self.at("single losses should push")
        ck_a = checkmark([world.xs[1], 2.02, 0], size=0.32, color=GREEN)
        ck_b = checkmark([world.xs[2], 2.02, 0], size=0.32, color=GREEN)
        self.play(FadeIn(ck_a), FadeIn(ck_b), run_time=0.45)

        # Failure case: B bar also tall -> Cannot infer order
        self.at("cannot read order")
        fail_tag = T("Cannot infer order", size=28, color=CORAL, weight=BOLD).move_to([0.0, -2.92, 0])
        self.play(
            t_b.animate.set_value(1.0),
            FadeOut(ck_b),
            FadeIn(fail_tag),
            run_time=0.6,
        )
        self.wait(0.8)
        self.play(
            t_b.animate.set_value(0.0),
            FadeIn(ck_b),
            FadeOut(fail_tag),
            run_time=0.5,
        )

        # Zoom to gene A track slot: null mutant -> partial activity
        self.at("null mutant with no activity")
        self.play(FadeOut(world), FadeOut(ck_n), FadeOut(ck_a), FadeOut(ck_b), run_time=0.4)

        null_blk = make_block("gene A", color=AMBER, w=2.3, h=1.05, size=28, dashed=True).move_to([-2.0, 0.25, 0])
        null_blk.label.set_opacity(0.0)
        null_lbl = T("null mutant", size=28, color=AMBER, weight=BOLD).move_to([-2.0, 1.15, 0])
        zero_lbl = T("zero activity", size=24, color=TEXT).move_to([-2.0, -0.65, 0])

        d_bar_t = ValueTracker(1.0)
        d_bar = make_growth_bar(2.8, -1.05, width=0.80, max_h=2.3, tracker=d_bar_t, color=GREEN)
        d_lbl = T("double mutant", size=26, color=PURPLE, weight=BOLD).move_to([2.8, -1.45, 0])
        self.play(FadeIn(null_blk), FadeIn(null_lbl), FadeIn(zero_lbl), FadeIn(d_bar), FadeIn(d_lbl), run_time=0.55)

        self.at("leftover activity")
        half_fill = Rectangle(width=1.1, height=0.95, stroke_width=0, fill_color=AMBER, fill_opacity=0.65)
        half_fill.move_to(null_blk.get_center() + LEFT * 0.55)
        part_lbl = T("partial", size=26, color=AMBER, weight=BOLD).move_to([-2.0, 1.15, 0])
        poss_lbl = T("possible result", size=24, color=TEXT, weight=BOLD).move_to([2.8, 1.52, 0])
        faint_t = make_tbar([-0.75, 0.25, 0], [2.25, 0.25, 0], color=CORAL, stroke_w=3.2, dashed=True, cap_len=0.30)
        faint_t.set_opacity(0.55)
        self.play(
            FadeIn(half_fill),
            swap(null_lbl, part_lbl, run_time=0.35),
            FadeOut(zero_lbl),
            Create(faint_t),
            d_bar_t.animate.set_value(0.50),
            FadeIn(poss_lbl),
            run_time=0.95,
        )
        self.finish()


class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge, scope_tag("schematic"))

        # Single chain: B -> A -> growth
        blk_b = make_block("gene B", color=TEAL, w=1.7, h=0.72, size=28).move_to([-3.2, 0.35, 0])
        blk_a = make_block("gene A", color=AMBER, w=1.7, h=0.72, size=28).move_to([-0.2, 0.35, 0])
        g_lbl = T("growth", size=30, color=GREEN, weight=BOLD).move_to([2.7, 0.35, 0])
        arr_ba = Arrow(blk_b.get_right() + RIGHT * 0.08, blk_a.get_left() + LEFT * 0.08, buff=0,
                       color=TEXT, stroke_width=3.6, max_tip_length_to_length_ratio=0.22)
        arr_ag = Arrow(blk_a.get_right() + RIGHT * 0.08, g_lbl.get_left() + LEFT * 0.14, buff=0,
                       color=TEXT, stroke_width=3.6, max_tip_length_to_length_ratio=0.22)
        bar_t = ValueTracker(0.5)
        d_bar = make_growth_bar(4.65, -0.75, width=0.66, max_h=2.1, tracker=bar_t, color=GREEN)
        poss_lbl = T("possible result", size=24, color=TEXT).move_to([4.65, -1.15, 0])

        self.add(blk_b, blk_a, g_lbl, arr_ba, arr_ag, d_bar, poss_lbl)

        # Split into two parallel tracks
        self.at("separate paths")
        self.play(
            FadeOut(arr_ba), FadeOut(arr_ag),
            blk_b.animate.move_to([-1.6, 1.35, 0]),
            blk_a.animate.move_to([-1.6, -0.65, 0]),
            run_time=0.7,
        )
        p_b = Arrow(blk_b.get_right() + RIGHT * 0.08, g_lbl.get_left() + UP * 0.18 + LEFT * 0.12, buff=0,
                    color=TEAL, stroke_width=3.6, max_tip_length_to_length_ratio=0.18)
        p_a = Arrow(blk_a.get_right() + RIGHT * 0.08, g_lbl.get_left() + DOWN * 0.18 + LEFT * 0.12, buff=0,
                    color=AMBER, stroke_width=3.6, max_tip_length_to_length_ratio=0.18)
        self.play(Create(p_b), Create(p_a), run_time=0.5)

        # Re-merge into one chain with dashed inferred gene order arrow
        self.at("even a match")
        self.play(
            FadeOut(p_b), FadeOut(p_a), FadeOut(d_bar), FadeOut(poss_lbl),
            blk_b.animate.move_to([-3.2, 0.35, 0]),
            blk_a.animate.move_to([-0.2, 0.35, 0]),
            run_time=0.7,
        )
        arr_ba2 = Arrow(blk_b.get_right() + RIGHT * 0.08, blk_a.get_left() + LEFT * 0.08, buff=0,
                        color=TEXT, stroke_width=3.6, max_tip_length_to_length_ratio=0.22)
        arr_ag2 = Arrow(blk_a.get_right() + RIGHT * 0.08, g_lbl.get_left() + LEFT * 0.14, buff=0,
                        color=TEXT, stroke_width=3.6, max_tip_length_to_length_ratio=0.22)
        ord_dash = DashedLine([-3.8, -0.95, 0], [0.5, -0.95, 0], color=GOLD, stroke_width=3.4, dash_length=0.18)
        ord_lbl = T("inferred gene order", size=26, color=GOLD, weight=BOLD).move_to([-1.65, -1.42, 0])
        self.play(Create(arr_ba2), Create(arr_ag2), Create(ord_dash), FadeIn(ord_lbl), run_time=0.65)

        # Slide apart and insert neutral "?" hidden step block
        self.at("hidden steps")
        q_gap = make_block("?", color=TEXT, w=1.15, h=0.72, size=34).move_to([-1.7, 0.35, 0])
        self.play(
            FadeOut(arr_ba2),
            blk_b.animate.move_to([-4.2, 0.35, 0]),
            blk_a.animate.move_to([0.8, 0.35, 0]),
            g_lbl.animate.move_to([3.7, 0.35, 0]),
            arr_ag2.animate.shift(RIGHT * 1.0),
            FadeIn(q_gap, scale=1.1),
            run_time=0.85,
        )
        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        # Small ordered pathway emblem on left
        e1 = make_block("B", color=TEAL, w=0.72, h=0.46, size=24).move_to([-5.35, -0.35, 0])
        e2 = make_block("A", color=AMBER, w=0.72, h=0.46, size=24).move_to([-4.05, -0.35, 0])
        ea = Arrow(e1.get_right() + RIGHT * 0.05, e2.get_left() + LEFT * 0.05, buff=0,
                   color=TEXT, stroke_width=3.0, max_tip_length_to_length_ratio=0.28)
        self.add(badge, e1, e2, ea, scope_tag("schematic"))

        # 1) Programmed cell death: outline breaking into tidy dots
        self.at("programmed cell")
        cell = Circle(radius=0.88, stroke_color=LIGHT_GRAY, stroke_width=3.8, fill_color=LIGHT_GRAY, fill_opacity=0.08).move_to([-0.2, 0.25, 0])
        l_pcd = T("programmed cell death", size=28, color=TEXT, weight=BOLD).move_to([-0.2, -1.25, 0])
        self.play(FadeIn(cell), FadeIn(l_pcd), run_time=0.35)
        rng = np.random.default_rng(77)
        pieces = VGroup(*[
            Dot(cell.get_center() + np.array([0.45 * np.cos(k * np.pi / 4), 0.45 * np.sin(k * np.pi / 4), 0]),
                radius=0.14, color=LIGHT_GRAY, fill_opacity=0.9)
            for k in range(8)
        ])
        self.play(ReplacementTransform(cell, pieces), run_time=0.35)
        self.play(
            *[p.animate.shift(np.array([np.cos(k * np.pi / 4), np.sin(k * np.pi / 4), 0]) * float(rng.uniform(0.35, 0.65)))
              for k, p in enumerate(pieces)],
            run_time=0.70,
        )

        # 2) Vesicle secretion: membrane curve pinching off moving cargo dots
        self.at("vesicle secretion")
        self.play(*[FadeOut(p) for p in pieces], FadeOut(l_pcd), run_time=0.25)
        self.remove(pieces)
        mem = Arc(radius=2.2, start_angle=-0.45, angle=0.90, stroke_color=TEAL, stroke_width=4.2, arc_center=[-2.4, 0.2, 0])
        l_ves = T("vesicle secretion", size=28, color=TEXT, weight=BOLD).move_to([-0.1, -1.25, 0])
        v1 = Circle(radius=0.26, stroke_color=TEAL, stroke_width=3.0, fill_color=GOLD, fill_opacity=0.28).move_to([-0.15, 0.55, 0])
        v2 = Circle(radius=0.26, stroke_color=TEAL, stroke_width=3.0, fill_color=GOLD, fill_opacity=0.28).move_to([-0.15, -0.15, 0])
        self.play(Create(mem), FadeIn(v1), FadeIn(v2), FadeIn(l_ves), run_time=0.35)
        self.play(
            v1.animate.shift(RIGHT * 2.2 + UP * 0.25),
            v2.animate.shift(RIGHT * 2.6 + DOWN * 0.25),
            run_time=1.15,
            rate_func=smooth,
        )
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        # Full HopLadder at frame left, here=3 (Graduate)
        rungs = [dict(level=name) for name in LEVEL_NAMES]
        lad = HopLadder(rungs, here=3, x=-5.65, y_bottom=-2.85, spacing=1.52, text_w=6.25,
                        hex_h=0.72, level_size=24, title_size=23)
        self.add(lad, scope_tag("schematic"))

        # At frame right, only 'gene A lost' and 'double mutant' matching tall GREEN bars
        t_a = ValueTracker(1.0)
        t_d = ValueTracker(1.0)
        axis_y = -2.05
        col_a = make_panel_col("gene A lost", AMBER, 3.05, t_a, dish_y=0.55, bar_base=axis_y,
                               dish_r=0.60, max_h=1.55, n_start=6, n_extra=20, seed=20, label_size=23)
        col_d = make_panel_col("double mutant", PURPLE, 5.25, t_d, dish_y=0.55, bar_base=axis_y,
                               dish_r=0.60, max_h=1.55, n_start=6, n_extra=20, seed=40, label_size=23)
        axis = Line([2.35, axis_y, 0], [5.95, axis_y, 0], color=GREY, stroke_width=2.6)
        axis_lbl = T("new cells", size=22, color=TEXT).move_to([4.15, axis_y - 0.34, 0])
        match_line = DashedLine([3.05, axis_y + 1.55, 0], [5.25, axis_y + 1.55, 0],
                                color=GOLD, stroke_width=3.8, dash_length=0.16)
        match_line.layout_ok = True
        self.add(axis, axis_lbl, col_a, col_d, match_line)

        # Fill rungs bottom to top on the exact cues from TASK.md
        self.at("with")
        self.play(FadeIn(lad.fill(0, "Compare broken parts in a chain")), run_time=0.4)

        self.at("gene")
        self.play(FadeIn(lad.fill(1, "Opposite single losses can reveal order")), run_time=0.4)

        self.at("one")
        self.play(FadeIn(lad.fill(2, "Match the double to single losses")), run_time=0.4)

        self.at("the")
        self.play(FadeIn(lad.fill(3, "Check assumptions before inferring order")), run_time=0.4)
        self.finish()


class S14End(EndCard):
    LINE = "With opposite gene losses in one pathway,\nthe double mutant usually reveals the later gene."
