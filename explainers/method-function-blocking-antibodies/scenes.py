# ==============================================================================
# Function-Blocking Antibodies and Decoy Receptors
# Method ladder film: Grade 7 -> High school -> College -> Graduate
# ==============================================================================
#
# COLOUR MAP (one colour per concept, consistent across every scene)
#   TEAL      (#3FB8C0) : cells, cell membrane, receptor cups, growth pulse,
#                         "No antibody" bar
#   GOLD      (#D4A843) : target chemical signal, key, active ladder rung,
#                         "signal needed" window, highlight ring
#   PALE_GOLD (#F3E2A9) : backup / alternative signal (s11 shared job only)
#   CORAL     (#F07167) : function-blocking antibody (Y-shape, key/lock cover),
#                         Blocker A and Blocker B bars
#   PURPLE    (#A78BFA) : decoy receptor (floating outer cup, no membrane/tail)
#   BLUE      (#58C4DD) : isotype control antibody (flat-tipped Y-shape),
#                         "Isotype control" bar and 80-cell reference line
#   GREY      (#8B93A1) : background / unrelated signals & off-target protein
#   RED       (#FC6255) : dashed problem/warning outlines and gene-delete X
#   TEXT      (#E8EAF0) : primary labels, numbers, ladder rails and rungs
#   BG        (#0f1117) : dark slate background
#
# ONE WORLD CARRIED THROUGH THE FILM
#   A top-down schematic dish of dividing TEAL cells bathed in GOLD target
#   signals and GREY background signals, zooming in on one cell's edge/surface
#   with TEAL cup-shaped receptors facing left into the fluid, and measured
#   across matched wells feeding the 0-100 "new cells" bar chart.
#
# PER-SCENE MOTION PLAN (what changes on screen and what drives it)
#   s00_g7_hook       : Top-down dish; deterministic RNG drift of GOLD/GREY
#                       signals and timed cell divisions; GOLD target highlights
#                       with "?" chip on the question.
#   s01_title         : Standard TitleCard.
#   s02_g7_analogy    : Dish shrinks left; GOLD key approaches TEAL lock while
#                       CORAL cover snaps on key teeth / caps lock and keys
#                       bounce off; two matched dishes divide on a shared clock
#                       (no blocker: 4->16 cells, blocker: 4->6 cells).
#   s03_hs_antibody   : Hex hops Grade 7->High school; GOLD signals dock into 4
#                       TEAL receptor cups, pulse inward, and detach; CORAL
#                       Y-shapes bounce off membrane and catch free GOLD spheres,
#                       lowering computed filled-receptor count and pulse.
#   s04_hs_decoy      : Same 4 receptors; PURPLE decoy cups enter and capture
#                       GOLD with no inward pulse; then decoys clear and a CORAL
#                       Y-shape caps one TEAL receptor so GOLD bounces off.
#   s05_hs_uses       : Membrane shrinks left; three schematic icons pop in and
#                       animate one per clause (branching cells, blocked virus,
#                       vial with decoy trapping signal).
#   s06_col_readout   : Hex hops High school->College; 4 matched wells start at
#                       3 cells and grow on one shared clock; BLUE flat-tipped
#                       isotype antibody enters well 2 (GOLD passes it); wells
#                       shrink onto the 4 positions of the empty 0-100 chart.
#   s07_col_predict   : Blockers A & B point at GOLD signal; 4 bars rise with
#                       ValueTrackers (100, 80, 80, 20) synced to printed counts;
#                       predict question appears above the chart.
#   s08_pause         : PredictPause holding the exact 4 bars + question for 4.5 s
#                       with the live countdown ring.
#   s09_col_answer    : Dashed BLUE line draws across at 80; "matches control"
#                       tags Blocker A; inset shows Y-shape gripping GOLD back
#                       while front still docks; CORAL bracket spans 80->20 with
#                       "80 - 20 = 60" swapping to "60 / 80 = 75%".
#   s10_grad_controls : Hex hops College->Graduate; left panel reveals expected
#                       low bar vs dashed-RED full bar; right panel shows CORAL
#                       grabbing GRAY off-target protein, then resets to normal
#                       vs target-gene-deleted wells growing on a shared clock.
#   s11_grad_negative : Opening dish with CORAL blocker still grows high ("no
#                       effect"); three cause rows animate (low dose, late
#                       timing marker, shared-job dual cup + PALE_GOLD signal),
#                       then each row applies its test (more blockers, marker
#                       slides into window, second blocker caps second cup).
#   s12_grad_enabled  : Left blocker/decoy icons feed three schematic examples
#                       popping in per clause (nerve survival cluster, nerve
#                       regrowth with blocked stop sign, organized brain layers).
#   s13_close         : Mini badge grows into full 4-rung HopLadder (here=3)
#                       while cell-surface summary shows antibody/signal,
#                       antibody/receptor, and decoy/signal; rungs fill on cues
#                       and mini 80/20 bars flash at College.
#   s14_end           : Standard EndCard with exact endLine.
# ==============================================================================

from bp_parts import *
from bp_ladder import HopLadder

# Film-specific concept colours
CORAL = "#F07167"       # function-blocking antibody / cover
PURPLE = "#A78BFA"      # decoy receptor (outer cup, no membrane)
PALE_GOLD = "#F3E2A9"   # backup / alternative signal (s11 only)
SIGNAL = GOLD
CELL = TEAL
ISOTYPE = BLUE
OTHER = GREY
WARN = RED

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ==============================================================================
# LEVEL BADGE (identical size and position in every non-hook/title/pause/end scene)
# Mini ladder inside x -6.3..-3.6, y 1.7..3.5 with level name in GOLD bold 32.
# ==============================================================================
def level_badge(level_index=0):
    """Build the corner mini HopLadder + GOLD level label.
    x=-5.92, y_bottom=1.88, spacing=0.40 -> rungs at 1.88, 2.28, 2.68, 3.08.
    """
    x = -5.92
    half = 0.22
    y_bot = 1.88
    spacing = 0.39
    top = y_bot + 3 * spacing

    rails = VGroup(
        Line([x - half, y_bot - 0.08, 0], [x - half, top + 0.30, 0], color=TEXT, stroke_width=2.6),
        Line([x + half, y_bot - 0.08, 0], [x + half, top + 0.30, 0], color=TEXT, stroke_width=2.6),
    )
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0], color=TEXT, stroke_width=3.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold_rung = Line(
        [x - half * 0.85, y_bot + level_index * spacing, 0],
        [x + half * 0.85, y_bot + level_index * spacing, 0],
        color=GOLD, stroke_width=4.0,
    )
    gold_rung.layout_ok = True

    hx = hex_mascot(0.36)
    hx.layout_ok = True
    hx.move_to([x, y_bot + level_index * spacing + hx.height / 2 + 0.03, 0])

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.18, y_bot + 1.5 * spacing, 0], aligned_edge=LEFT)
    label.layout_ok = True

    g = VGroup(rails, rungs, gold_rung, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold_rung = gold_rung
    g.hex = hx
    g.label = label
    g.x = x
    g.half = half
    g.y_bot = y_bot
    g.spacing = spacing
    g.level_index = level_index
    return g


def badge_hop(scene, badge, new_index, run_time=0.6):
    """Hop Hex up one rung, move the GOLD rung, swap level name cleanly, pulse scale 1.22x once."""
    y_new = badge.y_bot + new_index * badge.spacing
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_index], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([badge.x + badge.half + 0.18, badge.y_bot + 1.5 * badge.spacing, 0], aligned_edge=LEFT)
    new_label.layout_ok = True
    target_hex = np.array([badge.x, y_new + badge.hex.height / 2 + 0.03, 0.0])

    badge.level_index = new_index
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold_rung.animate.move_to([badge.x, y_new, 0]),
        FadeOut(old_label),
        run_time=run_time * 0.55,
        rate_func=smooth,
    )
    scene.remove(old_label)
    badge.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    scene.play(
        FadeIn(new_label),
        run_time=run_time * 0.45,
        rate_func=smooth,
    )
    anchor = badge.get_left()
    scene.play(
        badge.animate.scale(1.22, about_point=anchor),
        run_time=0.14,
        rate_func=smooth,
    )
    scene.play(
        badge.animate.scale(1.0 / 1.22, about_point=anchor),
        run_time=0.16,
        rate_func=smooth,
    )


# ==============================================================================
# SHARED SCHEMATIC PARTS (no molecular structures)
# ==============================================================================
def make_cell(radius=0.28, color=CELL):
    """Simple schematic cell circle with soft inner fill and nucleus dot."""
    outer = Circle(radius=radius, stroke_color=color, stroke_width=3.0, fill_color=color, fill_opacity=0.38)
    nuc = Dot(radius=radius * 0.30, color=color).set_opacity(0.95)
    return VGroup(outer, nuc)


def make_dish(center=(0, -0.25, 0), radius=2.65, stroke_width=4.0):
    """Top-down circular culture dish rim + fluid tint."""
    rim = Circle(radius=radius, stroke_color=TEXT, stroke_width=stroke_width, fill_color=CELL, fill_opacity=0.14)
    rim.move_to(center)
    rim.layout_ok = True
    return rim


def make_antibody(color=CORAL, scale=1.0, flat_tips=False):
    """Schematic Y-shaped antibody. flat_tips=True gives the isotype control look."""
    stem = Line([0, -0.45, 0], [0, 0.05, 0], color=color, stroke_width=5.5 * scale)
    arm_l = Line([0, 0.05, 0], [-0.30, 0.38, 0], color=color, stroke_width=5.0 * scale)
    arm_r = Line([0, 0.05, 0], [0.30, 0.38, 0], color=color, stroke_width=5.0 * scale)
    if flat_tips:
        tip_l = Line([-0.39, 0.31, 0], [-0.21, 0.45, 0], color=color, stroke_width=5.0 * scale)
        tip_r = Line([0.21, 0.45, 0], [0.39, 0.31, 0], color=color, stroke_width=5.0 * scale)
    else:
        tip_l = Arc(radius=0.11, start_angle=PI * 0.15, angle=PI * 1.1, color=color, stroke_width=4.5 * scale).rotate(0.6).move_to([-0.35, 0.44, 0])
        tip_r = Arc(radius=0.11, start_angle=-PI * 0.25, angle=PI * 1.1, color=color, stroke_width=4.5 * scale).rotate(-0.6).move_to([0.35, 0.44, 0])
    g = VGroup(stem, arm_l, arm_r, tip_l, tip_r)
    for m in g.family_members_with_points():
        try:
            m.set_cap_style(CapStyleType.ROUND)
        except Exception:
            pass
    g.scale(scale)
    g.layout_ok = True
    return g


def make_receptor_cup(color=CELL, scale=1.0, facing=LEFT, with_tail=True):
    """Schematic cup-shaped receptor pocket (TEAL on membrane, PURPLE floating decoy)."""
    cup = Arc(radius=0.28, start_angle=PI / 2, angle=PI, stroke_color=color, stroke_width=5.5)
    g = VGroup(cup)
    if with_tail:
        tail = Line([0.28, 0, 0], [0.85, 0, 0], color=color, stroke_width=5.0)
        g.add(tail)
    else:
        # Rotate decoy cup so its opening faces left (matching membrane receptors)
        pass
    # Arc(start=PI/2, angle=PI) opens RIGHT (+x); rotate PI so it opens LEFT (-x)
    cup.rotate(PI, about_point=ORIGIN)
    if with_tail:
        g.submobjects[1].put_start_and_end_on([0.28, 0, 0], [0.88, 0, 0])
    g.scale(scale)
    if facing is RIGHT:
        g.rotate(PI, about_point=ORIGIN)
    g.layout_ok = True
    return g


def make_key(color=SIGNAL, scale=1.0):
    """Simple schematic key (ring + shaft + teeth), no molecular structure."""
    bow = Circle(radius=0.22, stroke_color=color, stroke_width=4.5, fill_color=color, fill_opacity=0.20)
    shaft = Line([0.22, 0, 0], [0.95, 0, 0], color=color, stroke_width=4.8)
    t1 = Line([0.62, 0, 0], [0.62, -0.22, 0], color=color, stroke_width=4.8)
    t2 = Line([0.84, 0, 0], [0.84, -0.20, 0], color=color, stroke_width=4.8)
    g = VGroup(bow, shaft, t1, t2).scale(scale)
    g.layout_ok = True
    return g


def make_lock_wall(center=(2.4, -0.2, 0), height=4.4, color=CELL):
    """Cell edge on right with a keyhole-like cutout/pocket."""
    cx, cy, _ = center
    slab = RoundedRectangle(corner_radius=0.25, width=2.2, height=height, stroke_color=color, stroke_width=3.5,
                            fill_color=color, fill_opacity=0.14).move_to([cx + 0.9, cy, 0])
    # Keyhole socket on left face
    socket_ring = Circle(radius=0.38, stroke_color=color, stroke_width=4.2, fill_color=BG, fill_opacity=1.0).move_to([cx - 0.16, cy, 0])
    slot = Rectangle(width=0.52, height=0.22, stroke_width=0, fill_color=BG, fill_opacity=1.0).move_to([cx + 0.18, cy, 0])
    slot_top = Line([cx + 0.05, cy + 0.11, 0], [cx + 0.44, cy + 0.11, 0], color=color, stroke_width=3.2)
    slot_bot = Line([cx + 0.05, cy - 0.11, 0], [cx + 0.44, cy - 0.11, 0], color=color, stroke_width=3.2)
    g = VGroup(slab, socket_ring, slot, slot_top, slot_bot)
    g.layout_ok = True
    return g


def make_membrane_stage(x_mem=2.55, y_range=(-2.55, 2.55), receptor_ys=(1.65, 0.55, -0.55, -1.65)):
    """Carried right-side cell membrane with 4 TEAL cup receptors facing left into fluid."""
    y0, y1 = y_range
    h = y1 - y0
    cy = (y0 + y1) / 2
    inside_w = 3.6
    interior = Rectangle(width=inside_w, height=h, stroke_width=0, fill_color=CELL, fill_opacity=0.20)
    interior.move_to([x_mem + inside_w / 2, cy, 0])
    wall = Line([x_mem, y0, 0], [x_mem, y1, 0], color=CELL, stroke_width=6.0)
    wall2 = Line([x_mem + 0.16, y0, 0], [x_mem + 0.16, y1, 0], color=CELL, stroke_width=2.5).set_opacity(0.6)
    receptors = VGroup()
    for ry in receptor_ys:
        rc = make_receptor_cup(CELL, scale=1.0, facing=LEFT, with_tail=True)
        rc.move_to([x_mem - 0.05, ry, 0])
        receptors.add(rc)
    g = VGroup(interior, wall, wall2, receptors)
    g.interior = interior
    g.wall = wall
    g.receptors = receptors
    g.x_mem = x_mem
    g.receptor_ys = receptor_ys
    g.layout_ok = True
    return g


def make_signal_sphere(color=SIGNAL, radius=0.16):
    d = Dot(radius=radius, color=color, stroke_color=TEXT, stroke_width=1.2)
    d.layout_ok = True
    return d


def make_clock(center, radius=0.38, progress_tracker=None, color=GOLD):
    """Simple clock dial whose hand sweeps with progress_tracker (0..1)."""
    c = np.array(center, dtype=float)
    face = Circle(radius=radius, stroke_color=TEXT, stroke_width=2.6, fill_color=BG, fill_opacity=0.9).move_to(c)
    ticks = VGroup(*[
        Line(c + (radius - 0.06) * np.array([np.cos(a), np.sin(a), 0]),
             c + radius * np.array([np.cos(a), np.sin(a), 0]),
             color=TEXT, stroke_width=1.8)
        for a in np.linspace(0, TAU, 12, endpoint=False)
    ])
    if progress_tracker is None:
        hand = Line(c, c + UP * (radius * 0.72), color=color, stroke_width=3.2)
    else:
        hand = always_redraw(lambda: Line(
            c,
            c + radius * 0.72 * np.array([
                np.sin(TAU * progress_tracker.get_value()),
                np.cos(TAU * progress_tracker.get_value()),
                0,
            ]),
            color=color, stroke_width=3.2,
        ))
    pin = Dot(c, radius=0.04, color=color)
    g = VGroup(face, ticks, hand, pin)
    g.layout_ok = True
    return g


def make_bar_chart_frame():
    """Shared geometry for s06, s07, s08, s09: 'new cells' y-axis 0..100."""
    P = Plot(
        box=(-3.7, 5.4, -2.1, 1.75),
        xr=(0, 4),
        yr=(0, 100),
        xticks=(),
        yticks=[(0, "0"), (20, "20"), (50, "50"), (80, "80"), (100, "100")],
        xlabel="",
        ylabel="new cells",
        color=TEXT,
        size=24,
        label_size=26,
        stroke=3.0,
    )
    # Move ylabel into open left margin (rotated 90°) — clear of 'College' badge and '100' bar number
    if P.ylabel is not None:
        P.ylabel.rotate(PI / 2).move_to([P.x0 - 1.05, (P.y0 + P.y1) / 2, 0])
    cats = [
        (0.5, "No antibody", TEAL, 100),
        (1.5, "Isotype control", BLUE, 80),
        (2.5, "Blocker A", CORAL, 80),
        (3.5, "Blocker B", CORAL, 20),
    ]
    x_labels = VGroup()
    for xval, text, col, _ in cats:
        lbl = T(text, size=24, color=TEXT)
        lbl.move_to([P.pt(xval, 0)[0], P.y0 - 0.38, 0])
        x_labels.add(lbl)
    return P, cats, x_labels


def build_bars_static(P, cats):
    """Static bars + numeric labels at exact counts (used in s08_pause and s09_col_answer)."""
    bars = VGroup()
    nums = VGroup()
    for xval, _, col, val in cats:
        p0 = P.pt(xval - 0.35, 0)
        p1 = P.pt(xval + 0.35, val)
        rect = Rectangle(
            width=p1[0] - p0[0],
            height=max(0.02, p1[1] - p0[1]),
            stroke_color=col, stroke_width=2.5,
            fill_color=col, fill_opacity=0.90,
        )
        rect.move_to([(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, 0])
        rect.layout_ok = True
        num = M(f"{val}", size=26, color=TEXT)
        num.move_to([rect.get_center()[0], rect.get_top()[1] + 0.29, 0])
        bars.add(rect)
        nums.add(num)
    return bars, nums


def make_pulse_arrow(start_pt, end_pt, color=CELL):
    a = Arrow(start_pt, end_pt, color=color, stroke_width=4.0, buff=0.05, max_tip_length_to_length_ratio=0.28)
    a.layout_ok = True
    return a


def attach_drift_updater(mob, center, radius, vx, vy):
    """Deterministic bouncing particle inside a circular dish."""
    c = np.array(center, dtype=float)
    state = {"vx": vx, "vy": vy}

    def step(m, dt):
        p = m.get_center()
        nx = p[0] + state["vx"] * dt
        ny = p[1] + state["vy"] * dt
        dx, dy = nx - c[0], ny - c[1]
        dist = np.hypot(dx, dy)
        lim = radius - 0.22
        if dist > lim and dist > 1e-6:
            ux, uy = dx / dist, dy / dist
            dot_v = state["vx"] * ux + state["vy"] * uy
            if dot_v > 0:
                state["vx"] -= 2 * dot_v * ux
                state["vy"] -= 2 * dot_v * uy
            nx = c[0] + ux * lim
            ny = c[1] + uy * lim
        m.move_to([nx, ny, 0])

    mob.add_updater(step)
    return mob


def attach_box_drift(mob, x0, x1, y0, y1, vx, vy):
    """Deterministic bouncing particle inside a rectangular fluid box."""
    state = {"vx": vx, "vy": vy}

    def step(m, dt):
        p = m.get_center()
        nx = p[0] + state["vx"] * dt
        ny = p[1] + state["vy"] * dt
        if nx < x0:
            nx = x0
            state["vx"] = abs(state["vx"])
        elif nx > x1:
            nx = x1
            state["vx"] = -abs(state["vx"])
        if ny < y0:
            ny = y0
            state["vy"] = abs(state["vy"])
        elif ny > y1:
            ny = y1
            state["vy"] = -abs(state["vy"])
        m.move_to([nx, ny, 0])

    mob.add_updater(step)
    return mob


# ==============================================================================
# S00: HOOK (Grade 7, no level badge per TASK.md)
# ==============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(7)
        dish_c = np.array([0.0, 0.05, 0.0])
        dish_r = 3.05

        dish = make_dish(dish_c, dish_r, stroke_width=4.0)
        tag = scope_tag("schematic")

        # Initial TEAL cells in the dish
        base_pos = [
            (-0.9, 0.45), (0.05, 0.15), (0.95, 0.55),
            (-0.45, -0.75), (0.60, -0.65), (0.0, 1.15),
        ]
        cells = VGroup()
        for px, py in base_pos:
            c = make_cell(0.32, CELL).move_to(dish_c + np.array([px, py, 0]))
            cells.add(c)

        # GOLD target signals & GREY background signals drifting in fluid
        gold_sigs = VGroup()
        for i in range(6):
            ang = rng.uniform(0, TAU)
            rad = rng.uniform(1.0, 2.55)
            d = make_signal_sphere(SIGNAL, 0.15).move_to(dish_c + rad * np.array([np.cos(ang), np.sin(ang), 0]))
            attach_drift_updater(d, dish_c, dish_r, rng.uniform(-0.55, 0.55), rng.uniform(-0.55, 0.55))
            gold_sigs.add(d)

        grey_sigs = VGroup()
        for i in range(18):
            ang = rng.uniform(0, TAU)
            rad = rng.uniform(0.4, 2.75)
            d = make_signal_sphere(OTHER, 0.09).move_to(dish_c + rad * np.array([np.cos(ang), np.sin(ang), 0]))
            attach_drift_updater(d, dish_c, dish_r, rng.uniform(-0.75, 0.75), rng.uniform(-0.75, 0.75))
            grey_sigs.add(d)

        self.play(FadeIn(dish), FadeIn(cells), FadeIn(tag), run_time=0.55)

        self.at("fluid")
        self.play(FadeIn(grey_sigs), FadeIn(gold_sigs), run_time=0.6)

        # Cell divisions happen while narration talks about growing in fluid
        new_cells = VGroup()
        div_offsets = [(-1.35, -0.05), (0.45, -0.10), (1.40, 0.10), (-0.95, -1.25)]
        for i, (dx, dy) in enumerate(div_offsets):
            parent = cells[i]
            daughter = make_cell(0.28, CELL).move_to(parent.get_center())
            target = dish_c + np.array([dx, dy, 0])
            new_cells.add(daughter)
            self.play(daughter.animate.move_to(target), run_time=0.65, rate_func=smooth)

        self.at("need one of them")
        # Highlight one GOLD sphere and show '?' chip beside it (cleanly inside dish rim)
        hero = gold_sigs[0]
        hero.clear_updaters()
        self.play(hero.animate.move_to(dish_c + np.array([0.85, 1.45, 0])).scale(1.55), run_time=0.45)
        ring = Circle(radius=0.38, stroke_color=SIGNAL, stroke_width=4.0).move_to(hero.get_center())
        q_chip = chip("?", color=SIGNAL, size=32, pad=0.16).next_to(ring, RIGHT, buff=0.16)
        self.play(Create(ring), FadeIn(q_chip, shift=LEFT * 0.1), run_time=0.4)

        self.finish()


# ==============================================================================
# S01: TITLE CARD (standard, no override)
# ==============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Function-Blocking Antibodies and Decoy Receptors"


# ==============================================================================
# S02: GRADE 7 ANALOGY (key & lock + two dishes with shared clock)
# ==============================================================================
class S02G7Analogy(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(12)
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Mini carried dish starts larger near center-left so opening isn't empty, then slides left
        mini_dish = make_dish((-1.2, -0.25, 0), radius=1.95, stroke_width=3.5)
        mini_cells = VGroup(*[
            make_cell(0.24, CELL).move_to([-1.2 + dx, -0.25 + dy, 0])
            for dx, dy in [(-0.62, 0.35), (0.50, 0.45), (0.0, -0.45), (-0.62, -0.68), (0.68, -0.60)]
        ])
        dish_lbl = T("dish of cells", size=26, color=CELL).next_to(mini_dish, DOWN, buff=0.24)
        self.play(FadeIn(mini_dish), FadeIn(mini_cells), FadeIn(dish_lbl), run_time=0.55)
        # Slide a couple of blocker icons into the dish as the narrator mentions them
        intro_abs = VGroup(
            make_antibody(CORAL, scale=0.62).move_to([2.4, 0.45, 0]),
            make_receptor_cup(PURPLE, scale=0.82, facing=LEFT, with_tail=False).move_to([2.4, -0.75, 0]),
        )
        intro_lbl1 = T("antibody", size=24, color=CORAL).next_to(intro_abs[0], RIGHT, buff=0.24)
        intro_lbl2 = T("decoy receptor", size=24, color=PURPLE).next_to(intro_abs[1], RIGHT, buff=0.24)
        self.play(FadeIn(intro_abs[0], shift=LEFT * 0.2), FadeIn(intro_lbl1), run_time=0.6)
        self.play(FadeIn(intro_abs[1], shift=LEFT * 0.2), FadeIn(intro_lbl2), run_time=0.6)

        # Beat 1: zoom in on lock + keys (keep dish_lbl unscaled so font stays >= 22 pt)
        self.at("picture the signal")
        mini_dish_only = VGroup(mini_dish, mini_cells)
        dish_lbl_small = T("dish of cells", size=24, color=CELL).move_to([-4.6, -1.95, 0])
        self.play(
            FadeOut(intro_abs), FadeOut(intro_lbl1), FadeOut(intro_lbl2), FadeOut(dish_lbl),
            mini_dish_only.animate.scale(0.68).move_to([-4.6, -0.35, 0]),
            FadeIn(dish_lbl_small),
            run_time=0.5,
        )
        dish_lbl = dish_lbl_small
        lock1 = make_lock_wall(center=(2.6, 0.3, 0), height=3.8, color=CELL)
        lock_lbl = T("lock (on cell)", size=26, color=CELL).next_to(lock1, UP, buff=0.22).shift(RIGHT * 0.3)

        gold_key = make_key(SIGNAL, scale=1.18).move_to([-1.25, 0.3, 0])
        key_lbl = T("signal key", size=26, color=SIGNAL).move_to([-1.25, 1.05, 0])

        # Place grey keys well clear of signal key label and blocker label
        grey_keys = VGroup()
        for gy, gx in [(1.85, -0.6), (1.85, 0.8), (-1.45, -1.6), (-1.55, -0.1), (-1.15, 0.9), (-0.85, 1.15)]:
            gk = make_key(OTHER, scale=0.52).move_to([gx, gy, 0])
            grey_keys.add(gk)

        self.play(FadeIn(lock1), FadeIn(lock_lbl), FadeIn(grey_keys), run_time=0.5)
        self.play(FadeIn(gold_key, shift=RIGHT * 0.3), FadeIn(key_lbl), run_time=0.45)

        # Beat 2: blocker covers the key
        self.at("covers the key")
        cover_key = RoundedRectangle(corner_radius=0.12, width=0.72, height=0.56, stroke_color=CORAL,
                                     stroke_width=3.5, fill_color=CORAL, fill_opacity=0.68)
        cover_key.move_to(gold_key.get_right() + LEFT * 0.25 + DOWN * 0.08)
        cover_key.layout_ok = True
        cov_lbl = T("blocker", size=26, color=CORAL).next_to(cover_key, DOWN, buff=0.22)
        self.play(FadeIn(cover_key, scale=1.3), FadeIn(cov_lbl), run_time=0.4)

        key_grp = VGroup(gold_key, cover_key)
        self.play(
            key_grp.animate.shift(RIGHT * 2.5),
            cov_lbl.animate.shift(RIGHT * 2.5),
            key_lbl.animate.shift(RIGHT * 2.5),
            grey_keys.animate.shift(RIGHT * 0.65),
            run_time=0.65, rate_func=smooth,
        )
        self.play(
            key_grp.animate.shift(LEFT * 1.4),
            cov_lbl.animate.shift(LEFT * 1.4),
            key_lbl.animate.shift(LEFT * 1.4),
            run_time=0.45, rate_func=smooth,
        )

        # Beat 3: or the lock
        self.at("or the lock")
        self.play(FadeOut(key_grp), FadeOut(cov_lbl), FadeOut(key_lbl), FadeOut(grey_keys), run_time=0.3)
        lock_cap = RoundedRectangle(corner_radius=0.16, width=0.62, height=1.05, stroke_color=CORAL,
                                    stroke_width=3.5, fill_color=CORAL, fill_opacity=0.72)
        lock_cap.move_to([2.15, 0.3, 0])
        lock_cap.layout_ok = True
        cap_lbl = T("blocker on lock", size=26, color=CORAL).next_to(lock_cap, LEFT, buff=0.25).shift(UP * 0.72)

        free_key = make_key(SIGNAL, scale=1.15).move_to([-1.2, 0.3, 0])
        self.play(FadeIn(lock_cap, scale=1.25), FadeIn(cap_lbl), FadeIn(free_key), run_time=0.35)
        self.play(free_key.animate.shift(RIGHT * 2.45), run_time=0.45, rate_func=smooth)
        self.play(free_key.animate.shift(LEFT * 1.15), run_time=0.4, rate_func=smooth)

        # Beat 4: two matched dishes with shared clock
        self.at("fewer new cells")
        self.play(
            FadeOut(mini_dish), FadeOut(mini_cells), FadeOut(dish_lbl),
            FadeOut(lock1), FadeOut(lock_lbl), FadeOut(lock_cap), FadeOut(cap_lbl), FadeOut(free_key),
            run_time=0.35,
        )

        d_left_c = np.array([-2.7, -0.55, 0.0])
        d_right_c = np.array([2.7, -0.55, 0.0])
        d_r = 1.95
        dish_l = make_dish(d_left_c, d_r)
        dish_r = make_dish(d_right_c, d_r)
        lbl_l = T("no blocker", size=28, color=CELL).move_to([-2.7, 1.80, 0])
        lbl_r = T("blocker", size=28, color=CORAL).move_to([2.7, 1.80, 0])

        t_clk = ValueTracker(0.0)
        clk = make_clock((0.0, 1.65, 0.0), radius=0.42, progress_tracker=t_clk, color=GOLD)
        clk_lbl = T("same time", size=24, color=GOLD).next_to(clk, DOWN, buff=0.14)

        start_pts = [(-0.45, 0.4), (0.45, 0.4), (-0.45, -0.4), (0.45, -0.4)]
        cells_l = VGroup(*[make_cell(0.24, CELL).move_to(d_left_c + np.array([dx, dy, 0])) for dx, dy in start_pts])
        cells_r = VGroup(*[make_cell(0.24, CELL).move_to(d_right_c + np.array([dx, dy, 0])) for dx, dy in start_pts])
        blocker_icons = VGroup(*[
            make_antibody(CORAL, scale=0.42).move_to(d_right_c + np.array([dx, dy, 0]))
            for dx, dy in [(-1.05, 0.75), (1.0, 0.65), (0.0, -1.1)]
        ])

        n_l = ValueTracker(4.0)
        n_r = ValueTracker(4.0)
        cnt_l = counter("{:.0f} cells", n_l, at=[-2.7, -2.92, 0], size=28, color=CELL)
        cnt_r = counter("{:.0f} cells", n_r, at=[2.7, -2.92, 0], size=28, color=CORAL)

        self.play(
            FadeIn(dish_l), FadeIn(dish_r), FadeIn(lbl_l), FadeIn(lbl_r),
            FadeIn(cells_l), FadeIn(cells_r), FadeIn(blocker_icons),
            FadeIn(clk), FadeIn(clk_lbl), FadeIn(cnt_l), FadeIn(cnt_r),
            run_time=0.45,
        )

        # Extra cells: left grows 4 -> 16 (12 added), right grows 4 -> 6 (2 added)
        extra_l_pts = [
            (-1.05, 0.35), (1.05, 0.35), (-1.05, -0.35), (1.05, -0.35),
            (0.0, 0.95), (0.0, -0.95), (-0.75, 1.0), (0.75, 1.0),
            (-0.75, -1.0), (0.75, -1.0), (0.0, 0.0), (1.25, 0.0),
        ]
        extra_r_pts = [(-0.95, 0.0), (0.95, 0.0)]
        extra_l = VGroup(*[make_cell(0.22, CELL).move_to(d_left_c + np.array([dx, dy, 0])) for dx, dy in extra_l_pts])
        extra_r = VGroup(*[make_cell(0.22, CELL).move_to(d_right_c + np.array([dx, dy, 0])) for dx, dy in extra_r_pts])

        self.play(
            t_clk.animate.set_value(1.0),
            n_l.animate.set_value(16.0),
            n_r.animate.set_value(6.0),
            LaggedStart(*[GrowFromCenter(c) for c in extra_l], lag_ratio=0.07),
            LaggedStart(*[GrowFromCenter(c) for c in extra_r], lag_ratio=0.45),
            run_time=3.6,
            rate_func=linear,
        )

        self.finish()


# ==============================================================================
# S03: HIGH SCHOOL — FUNCTION-BLOCKING ANTIBODY (cell membrane + free signal)
# ==============================================================================
class S03HsAntibody(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(23)
        badge = level_badge(0)  # starts at Grade 7, hops to High school
        tag = scope_tag("schematic")
        mem = make_membrane_stage(x_mem=2.55, y_range=(-2.55, 2.55), receptor_ys=(1.65, 0.55, -0.55, -1.65))
        cell_lbl = T("cell interior", size=26, color=CELL).move_to([4.55, 2.15, 0])
        fluid_lbl = T("fluid outside", size=26, color=TEXT).move_to([-0.8, -3.05, 0])
        rec_lbl = T("receptor", size=24, color=CELL).move_to([1.35, 2.35, 0])

        self.add(badge, tag, mem, cell_lbl, fluid_lbl)

        # Hop on first words: "a signal binds"
        self.at("a signal binds")
        badge_hop(self, badge, 1, run_time=0.55)

        self.play(FadeIn(rec_lbl), run_time=0.3)

        # Background GREY spheres drift past
        grey_sigs = VGroup()
        for _ in range(7):
            d = make_signal_sphere(OTHER, 0.09).move_to([rng.uniform(-2.6, 1.5), rng.uniform(-2.1, 1.5), 0])
            attach_box_drift(d, -2.9, 1.9, -2.3, 1.6, rng.uniform(-0.5, 0.5), rng.uniform(-0.45, 0.45))
            grey_sigs.add(d)
        self.add(grey_sigs)

        # 4 GOLD spheres dock into the 4 receptors
        dock_pts = [np.array([2.24, ry, 0]) for ry in mem.receptor_ys]
        sig_spheres = VGroup(*[
            make_signal_sphere(SIGNAL, 0.16).move_to([-1.6 + 0.35 * (i % 2), ry + 0.18, 0])
            for i, ry in enumerate(mem.receptor_ys)
        ])
        sig_lbl = T("signal", size=24, color=SIGNAL).next_to(sig_spheres[1], LEFT, buff=0.22)
        self.play(FadeIn(sig_spheres), FadeIn(sig_lbl), run_time=0.35)
        self.play(
            *[sig_spheres[i].animate.move_to(dock_pts[i]) for i in range(4)],
            FadeOut(sig_lbl),
            run_time=0.9, rate_func=smooth,
        )

        # Inward growth pulse arrows
        self.at("growth message inside")
        pulses = VGroup(*[
            make_pulse_arrow([3.55, ry, 0], [5.45, ry, 0], CELL)
            for ry in mem.receptor_ys
        ])
        pulse_lbl = T("growth message", size=26, color=CELL).move_to([4.55, -2.15, 0])
        self.play(
            LaggedStart(*[GrowArrow(a) for a in pulses], lag_ratio=0.12),
            FadeIn(pulse_lbl),
            run_time=0.85,
        )

        # Brief unbinding/rebinding so receptors visibly breathe
        self.play(sig_spheres[0].animate.move_to([-0.2, 1.25, 0]), pulses[0].animate.set_opacity(0.15), run_time=0.55)
        self.play(sig_spheres[0].animate.move_to(dock_pts[0]), pulses[0].animate.set_opacity(1.0), run_time=0.55)

        # Live filled-receptors counter (matches visual pulses)
        filled = ValueTracker(4.0)
        occ_lbl = counter("receptors filled: {:.0f}/4", filled, at=[-0.8, 2.95, 0], size=26, color=SIGNAL)

        # Beat 2: function-blocking antibody enters
        self.at("function")
        self.play(FadeIn(occ_lbl), run_time=0.25)
        ab_positions = [(-2.0, 0.85), (-1.35, -0.4), (-2.1, -1.45)]
        abs_grp = VGroup(*[make_antibody(CORAL, scale=0.84).move_to([x, y, 0]) for x, y in ab_positions])
        ab_lbl = T("function-blocking antibody", size=24, color=CORAL).move_to([-0.55, 1.95, 0])
        self.play(
            LaggedStart(*[FadeIn(a, shift=RIGHT * 0.4) for a in abs_grp], lag_ratio=0.15),
            FadeIn(ab_lbl),
            run_time=0.95,
        )

        # Beat 3: too big to enter cells -> bounce off membrane
        self.at("too big to enter")
        self.play(abs_grp[0].animate.move_to([1.95, 0.95, 0]), run_time=0.55, rate_func=smooth)
        self.play(abs_grp[0].animate.move_to([0.25, 0.95, 0]), run_time=0.45, rate_func=smooth)

        # Beat 4: catches free signal outside -> fewer receptors fill
        self.at("catches free signal")
        self.play(FadeOut(ab_lbl), run_time=0.2)
        # Receptors 0, 1, 2 let go one by one and are caught by the 3 CORAL antibodies
        targets_sig = [[-0.05, 1.28, 0], [-0.85, -0.02, 0], [-1.35, -1.08, 0]]
        for k, idx in enumerate((0, 1, 2)):
            self.play(
                sig_spheres[idx].animate.move_to(targets_sig[k]),
                abs_grp[k].animate.move_to([targets_sig[k][0] - 0.15, targets_sig[k][1] - 0.34, 0]),
                pulses[idx].animate.set_opacity(0.08),
                filled.animate.set_value(3 - k),
                run_time=0.68,
            )

        self.at("fewer receptors fill")
        # Emphasize the single remaining active receptor (#3) pulsing weakly
        weak_lbl = T("weaker message", size=26, color=CELL).move_to([4.55, -2.15, 0])
        self.play(swap(pulse_lbl, weak_lbl, run_time=0.55), run_time=0.55)
        self.play(
            pulses[3].animate.set_opacity(0.45),
            run_time=0.45,
            rate_func=there_and_back,
        )

        self.finish()


# ==============================================================================
# S04: HIGH SCHOOL — DECOY RECEPTOR + ANTIBODY CAPPING RECEPTOR
# ==============================================================================
class S04HsDecoy(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        mem = make_membrane_stage(x_mem=2.55, y_range=(-2.55, 2.55), receptor_ys=(1.65, 0.55, -0.55, -1.65))
        cell_lbl = T("cell interior", size=26, color=CELL).move_to([4.55, 2.15, 0])
        fluid_lbl = T("fluid outside", size=26, color=TEXT).move_to([-0.8, -3.05, 0])

        # Start from baseline (receptors filled, pulses bright)
        dock_pts = [np.array([2.24, ry, 0]) for ry in mem.receptor_ys]
        sig_spheres = VGroup(*[make_signal_sphere(SIGNAL, 0.16).move_to(p) for p in dock_pts])
        pulses = VGroup(*[make_pulse_arrow([3.55, ry, 0], [5.45, ry, 0], CELL) for ry in mem.receptor_ys])
        filled = ValueTracker(4.0)
        occ_lbl = counter("receptors filled: {:.0f}/4", filled, at=[-0.8, 2.95, 0], size=26, color=SIGNAL)

        self.add(badge, tag, mem, cell_lbl, fluid_lbl, sig_spheres, pulses, occ_lbl)

        # Beat 1: decoy receptor (outer part floating free)
        self.at("decoy receptor")
        decoy_pos = [(-1.2, 1.05), (-1.45, -0.25), (-1.05, -1.45)]
        decoys = VGroup(*[make_receptor_cup(PURPLE, scale=1.0, facing=LEFT, with_tail=False).move_to([x, y, 0]) for x, y in decoy_pos])
        dec_lbl = T("decoy receptor", size=26, color=PURPLE).move_to([-1.2, 1.80, 0])
        self.play(
            LaggedStart(*[FadeIn(d, shift=RIGHT * 0.35) for d in decoys], lag_ratio=0.15),
            FadeIn(dec_lbl),
            run_time=0.95,
        )

        # Beat 2: catches signal -> no message inside
        self.at("catches signal")
        for k, idx in enumerate((0, 1, 2)):
            target = np.array([decoy_pos[k][0] - 0.14, decoy_pos[k][1], 0])
            self.play(
                sig_spheres[idx].animate.move_to(target),
                pulses[idx].animate.set_opacity(0.08),
                filled.animate.set_value(3 - k),
                run_time=0.95,
            )

        self.at("no message inside")
        no_msg = T("no message inside", size=24, color=PURPLE).move_to([-1.2, -2.25, 0])
        no_x = Line([-0.55, 1.05, 0], [0.25, 1.05, 0], color=PURPLE, stroke_width=3.2).set_opacity(0.45)
        cross_1 = Line([-0.22, 0.85, 0], [0.02, 1.25, 0], color=WARN, stroke_width=3.5)
        cross_2 = Line([-0.22, 1.25, 0], [0.02, 0.85, 0], color=WARN, stroke_width=3.5)
        self.play(FadeIn(no_msg), Create(no_x), Create(cross_1), Create(cross_2), run_time=0.55)

        # Beat 3: decoys clear, baseline returns, then antibody caps one TEAL receptor
        self.at("also cover")
        self.play(
            FadeOut(decoys), FadeOut(dec_lbl), FadeOut(no_msg), FadeOut(no_x), FadeOut(cross_1), FadeOut(cross_2),
            *[sig_spheres[i].animate.move_to(dock_pts[i]) for i in range(3)],
            *[pulses[i].animate.set_opacity(1.0) for i in range(3)],
            filled.animate.set_value(4.0),
            run_time=0.75,
        )

        # Antibody clamps onto receptor #1 (y = 0.55)
        ab_cap = make_antibody(CORAL, scale=0.82).rotate(-PI / 2).move_to([-0.2, 0.55, 0])
        ab_cap_lbl = T("antibody caps receptor", size=24, color=CORAL).move_to([-0.9, 1.35, 0])
        # Push signal #1 away into fluid before capping
        self.play(
            sig_spheres[1].animate.move_to([-1.75, 0.55, 0]),
            pulses[1].animate.set_opacity(0.08),
            filled.animate.set_value(3.0),
            ab_cap.animate.move_to([1.92, 0.55, 0]),
            FadeIn(ab_cap_lbl),
            run_time=0.75,
        )

        # Signal tries to bind and bounces off
        self.at("cannot bind")
        self.play(sig_spheres[1].animate.move_to([1.15, 0.55, 0]), run_time=0.55, rate_func=smooth)
        self.play(sig_spheres[1].animate.move_to([-0.55, 0.55, 0]), run_time=0.55, rate_func=smooth)

        self.finish()


# ==============================================================================
# S05: HIGH SCHOOL — COMMON USES (3 quick labeled schematic icons)
# ==============================================================================
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Mini carried membrane on far left (narrow interior so it clears dish1)
        mini_mem = make_membrane_stage(x_mem=-5.4, y_range=(-1.6, 1.0), receptor_ys=(0.45, -0.35, -1.15))
        mini_mem.interior.stretch_to_fit_width(1.2)
        mini_mem.interior.move_to([-5.4 + 0.6, -0.3, 0])
        mini_mem.scale(0.68, about_point=[-5.4, -0.3, 0])
        self.play(FadeIn(mini_mem), run_time=0.35)

        # Icon 1: developmental biologist — branching cells + CORAL blocker
        dish1 = make_dish((-2.55, 0.0, 0), radius=1.05, stroke_width=2.8)
        b_cells = VGroup(
            make_cell(0.20, CELL).move_to([-2.85, -0.1, 0]),
            make_cell(0.18, CELL).move_to([-2.38, 0.30, 0]),
            make_cell(0.18, CELL).move_to([-2.35, -0.45, 0]),
            make_cell(0.15, CELL).move_to([-1.98, 0.52, 0]),
        )
        ab1 = make_antibody(CORAL, scale=0.48).move_to([-2.95, 0.60, 0])
        lbl1 = T("developmental\nbiologist", size=24, color=TEXT, line_spacing=0.9).move_to([-2.55, -1.65, 0])

        # Icon 2: virologist — spiked virus stopped by CORAL Y-shapes outside cell rim
        rim2 = Arc(radius=1.05, start_angle=-PI * 0.45, angle=PI * 0.9, stroke_color=CELL, stroke_width=5.0).move_to([1.25, 0.0, 0])
        virus_c = np.array([0.55, 0.0, 0.0])
        virus_body = Circle(radius=0.32, stroke_color=OTHER, stroke_width=3.0, fill_color=OTHER, fill_opacity=0.35).move_to(virus_c)
        spikes = VGroup(*[
            Line(virus_c + 0.32 * np.array([np.cos(a), np.sin(a), 0]),
                 virus_c + 0.48 * np.array([np.cos(a), np.sin(a), 0]),
                 color=OTHER, stroke_width=3.0)
            for a in np.linspace(0, TAU, 8, endpoint=False)
        ])
        virus = VGroup(spikes, virus_body)
        ab2a = make_antibody(CORAL, scale=0.46).rotate(-PI / 2).move_to([1.08, 0.34, 0])
        ab2b = make_antibody(CORAL, scale=0.46).rotate(-PI / 2).move_to([1.08, -0.34, 0])
        lbl2 = T("virologist", size=24, color=TEXT).move_to([0.95, -1.55, 0])

        # Icon 3: immunologist — vial with PURPLE decoy trapping glowing GOLD spheres
        vial_body = RoundedRectangle(corner_radius=0.22, width=1.45, height=1.85, stroke_color=TEXT, stroke_width=3.0,
                                     fill_color=PURPLE, fill_opacity=0.10).move_to([4.35, -0.1, 0])
        vial_neck = Rectangle(width=0.72, height=0.28, stroke_color=TEXT, stroke_width=3.0,
                              fill_color=BG, fill_opacity=0.9).move_to([4.35, 0.96, 0])
        decoy3 = make_receptor_cup(PURPLE, scale=0.92, facing=LEFT, with_tail=False).move_to([4.48, -0.18, 0])
        gold3 = make_signal_sphere(SIGNAL, 0.16).move_to([4.30, -0.18, 0])
        gold3b = make_signal_sphere(SIGNAL, 0.14).move_to([4.15, 0.35, 0])
        vial = VGroup(vial_body, vial_neck, decoy3, gold3, gold3b)
        lbl3 = T("immunologist", size=24, color=TEXT).move_to([4.35, -1.55, 0])

        self.at("developmental")
        self.play(FadeIn(dish1), FadeIn(b_cells), FadeIn(ab1), FadeIn(lbl1), run_time=0.55)
        self.play(ab1.animate.shift(RIGHT * 0.25), run_time=0.45, rate_func=there_and_back)

        self.at("virologists")
        self.play(FadeIn(rim2), FadeIn(virus), FadeIn(ab2a), FadeIn(ab2b), FadeIn(lbl2), run_time=0.55)
        self.play(virus.animate.shift(RIGHT * 0.25), run_time=0.45, rate_func=there_and_back)

        self.at("immunologists")
        self.play(FadeIn(vial), FadeIn(lbl3), run_time=0.55)
        self.play(gold3b.animate.move_to([4.32, 0.02, 0]), run_time=0.55)

        self.finish()


# ==============================================================================
# S06: COLLEGE — READOUT & ISOTYPE CONTROL (4 matched wells -> empty chart)
# ==============================================================================
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # starts High school, hops to College
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Hop on first words: "count new cells"
        self.at("count new cells")
        badge_hop(self, badge, 2, run_time=0.55)

        # 4 matched wells in a horizontal row
        well_xs = [-4.2, -1.4, 1.4, 4.2]
        well_titles = ["No antibody", "Isotype control", "Blocker A", "Blocker B"]
        well_colors = [CELL, ISOTYPE, CORAL, CORAL]
        wells = VGroup()
        w_labels = VGroup()
        start_cells = VGroup()
        for wx, title, col in zip(well_xs, well_titles, well_colors):
            w = make_dish((wx, -0.35, 0), radius=1.08, stroke_width=3.0)
            w.set_stroke(color=col, width=3.0)
            wells.add(w)
            lb = T(title, size=24, color=col).move_to([wx, -1.78, 0])
            w_labels.add(lb)
            cs = VGroup(*[
                make_cell(0.16, CELL).move_to([wx + dx, -0.35 + dy, 0])
                for dx, dy in [(-0.28, 0.18), (0.28, 0.18), (0.0, -0.24)]
            ])
            start_cells.add(cs)

        def_tag = T("new cells = cells added over that time", size=26, color=GOLD).move_to([0.9, 2.75, 0])
        t_clk = ValueTracker(0.0)
        clk = make_clock((0.0, 1.48, 0), radius=0.40, progress_tracker=t_clk, color=GOLD)
        clk_lbl = T("same time", size=22, color=GOLD).next_to(clk, RIGHT, buff=0.18)

        self.play(
            FadeIn(wells), FadeIn(w_labels), FadeIn(start_cells),
            FadeIn(def_tag), FadeIn(clk), FadeIn(clk_lbl),
            run_time=0.6,
        )

        # Cells divide inside all 4 wells on the shared clock (paced across full speech before isotype control)
        extra_groups = VGroup()
        for wx in well_xs:
            eg = VGroup(*[
                make_cell(0.15, CELL).move_to([wx + dx, -0.35 + dy, 0])
                for dx, dy in [(-0.58, -0.28), (0.58, -0.28), (0.0, 0.52)]
            ])
            extra_groups.add(eg)

        self.play(
            t_clk.animate.set_value(1.0),
            LaggedStart(*[GrowFromCenter(c) for eg in extra_groups for c in eg], lag_ratio=0.08),
            run_time=6.4,
            rate_func=linear,
        )

        # Isotype control enters well 2 (flat-tipped BLUE Y-shape)
        self.at("isotype control")
        iso = make_antibody(ISOTYPE, scale=0.72, flat_tips=True).move_to([well_xs[1], 0.95, 0])
        iso_lbl = T("flat tips: no target", size=22, color=ISOTYPE).move_to([well_xs[1], 1.75, 0])
        # Avoid colliding with clock at x=0
        iso_lbl.move_to([well_xs[1] - 0.65, 1.85, 0])
        gold_pass = make_signal_sphere(SIGNAL, 0.13).move_to([well_xs[1] - 0.85, -0.05, 0])
        self.play(iso.animate.move_to([well_xs[1], 0.08, 0]), FadeIn(iso_lbl), FadeIn(gold_pass), run_time=0.65)

        self.at("aimed at nothing")
        self.play(gold_pass.animate.move_to([well_xs[1] + 0.82, 0.35, 0]), run_time=1.0, rate_func=linear)

        # Shrink 4 wells onto the empty 0-100 chart at the end (two-step so axis never cuts a well and labels never duplicate)
        P, cats, x_labels = make_bar_chart_frame()
        self.play(
            FadeOut(def_tag), FadeOut(clk), FadeOut(clk_lbl), FadeOut(iso), FadeOut(iso_lbl), FadeOut(gold_pass),
            FadeOut(start_cells), FadeOut(extra_groups), FadeOut(w_labels),
            *[wells[i].animate.scale(0.18).move_to(P.pt(cats[i][0], 0) + UP * 0.12) for i in range(4)],
            run_time=0.55,
        )
        self.play(
            Create(P),
            FadeIn(x_labels),
            run_time=0.50,
        )

        self.finish()


# ==============================================================================
# S07: COLLEGE — PREDICT (bars rise to exact counts + question card)
# ==============================================================================
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        P, cats, x_labels = make_bar_chart_frame()
        self.add(badge, tag, P, x_labels)

        # Beat 1: two blockers target the same signal
        self.at("two blockers")
        sig = make_signal_sphere(SIGNAL, 0.22).move_to([0.9, 2.75, 0])
        ab_a = make_antibody(CORAL, scale=0.62).rotate(-PI / 3).move_to([-0.15, 2.50, 0])
        ab_b = make_antibody(CORAL, scale=0.62).rotate(PI / 3).move_to([1.95, 2.50, 0])
        la = T("A", size=26, color=CORAL, weight=BOLD).next_to(ab_a, LEFT, buff=0.14)
        lb = T("B", size=26, color=CORAL, weight=BOLD).next_to(ab_b, RIGHT, buff=0.14)
        self.play(FadeIn(sig), FadeIn(ab_a), FadeIn(ab_b), FadeIn(la), FadeIn(lb), run_time=0.55)
        self.play(ab_a.animate.shift(RIGHT * 0.25), ab_b.animate.shift(LEFT * 0.25), run_time=0.45, rate_func=there_and_back)

        # Helper for live growing bar + synced top number
        def add_growing_bar(idx, cue_word):
            xval, _, col, target_val = cats[idx]
            tr = ValueTracker(0.01)
            x0 = P.pt(xval - 0.35, 0)[0]
            x1 = P.pt(xval + 0.35, 0)[0]
            w = x1 - x0
            y0 = P.y0

            def mk_bar():
                v = max(0.01, tr.get_value())
                h = max(0.01, P.pt(xval, v)[1] - y0)
                r = Rectangle(width=w, height=h, stroke_color=col, stroke_width=2.5, fill_color=col, fill_opacity=0.90)
                r.move_to([(x0 + x1) / 2, y0 + h / 2, 0])
                r.layout_ok = True
                return r

            bar = always_redraw(mk_bar)
            num = always_redraw(lambda: M(f"{tr.get_value():.0f}", size=26, color=TEXT).move_to(
                [(x0 + x1) / 2, P.pt(xval, max(0.01, tr.get_value()))[1] + 0.25, 0]
            ))
            self.at(cue_word)
            self.add(bar, num)
            self.play(tr.animate.set_value(float(target_val)), run_time=0.85, rate_func=smooth)

        self.play(FadeOut(sig), FadeOut(ab_a), FadeOut(ab_b), FadeOut(la), FadeOut(lb), run_time=0.3)

        add_growing_bar(0, "no antibody")
        add_growing_bar(1, "isotype control")
        add_growing_bar(2, "blocker a")
        add_growing_bar(3, "blocker b")

        # Question card above the chart, clear of the level badge on left
        self.at("which blocker")
        q = fit_text("Which blocker cut growth more than the control?", max_w=8.8, size=30, color=GOLD, max_lines=2)
        q.move_to([1.25, 2.75, 0])
        self.play(FadeIn(q, shift=DOWN * 0.1), run_time=0.45)

        self.finish()


# ==============================================================================
# S08: SILENT PREDICT PAUSE (4.5 s, exact same bars & question, no badge)
# ==============================================================================
class S08Pause(NarratedScene):
    def construct(self):
        P, cats, x_labels = make_bar_chart_frame()
        bars, nums = build_bars_static(P, cats)
        tag = scope_tag("schematic")
        q = fit_text("Which blocker cut growth more than the control?", max_w=8.8, size=30, color=GOLD, max_lines=2)
        q.move_to([1.25, 2.75, 0])
        self.add(P, x_labels, bars, nums, tag, q)

        ring, run = countdown(4.5, center=(-5.5, -2.85, 0), radius=0.42, color=GOLD)
        self.add(ring)
        self.play(run)
        self.finish()


# ==============================================================================
# S09: COLLEGE — ANSWER (Blocker B, dashed 80 line, grip inset, 80-20=60, 75%)
# ==============================================================================
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        P, cats, x_labels = make_bar_chart_frame()
        bars, nums = build_bars_static(P, cats)
        self.add(badge, tag, P, x_labels, bars, nums)

        # Beat 1: Blocker B
        self.at("blocker b")
        b_outline = SurroundingRectangle(bars[3], color=GOLD, stroke_width=4.0, buff=0.05)
        b_outline.layout_ok = True
        ans = T("Blocker B", size=34, color=GOLD, weight=BOLD).move_to([1.25, 2.75, 0])
        self.play(Create(b_outline), FadeIn(ans), run_time=0.55)

        # Beat 2: dashed BLUE line at 80
        self.at("blocker a matches")
        ref_line = DashedLine(P.pt(1.1, 80), P.pt(3.95, 80), color=ISOTYPE, stroke_width=3.5, dash_length=0.14)
        ref_line.layout_ok = True
        match_lbl = T("matches control", size=24, color=ISOTYPE).move_to([P.pt(2.5, 80)[0], P.pt(2.5, 80)[1] + 0.65, 0])
        self.play(Create(ref_line), FadeIn(match_lbl), run_time=0.65)

        # Beat 3: inset — antibody grips signal without blocking binding (clear of matches control)
        self.at("grip a signal")
        inset_box = RoundedRectangle(corner_radius=0.16, width=3.35, height=1.60, stroke_color=CORAL, stroke_width=2.5,
                                     fill_color=BG, fill_opacity=0.96).move_to([4.15, 2.75, 0])
        inset_box.layout_ok = True
        ins_rec = make_receptor_cup(CELL, scale=0.76, facing=LEFT, with_tail=True).move_to([5.05, 2.78, 0])
        ins_sig = make_signal_sphere(SIGNAL, 0.15).move_to([4.78, 2.78, 0])
        ins_ab = make_antibody(CORAL, scale=0.60).rotate(-PI / 2).move_to([4.20, 2.78, 0])
        ins_lbl = T("grips back; still docks", size=22, color=CORAL).move_to([4.15, 2.22, 0])
        inset = VGroup(inset_box, ins_rec, ins_sig, ins_ab, ins_lbl)
        self.play(FadeOut(ans), FadeIn(inset), run_time=0.45)
        self.play(VGroup(ins_ab, ins_sig).animate.shift(RIGHT * 0.12), run_time=0.5, rate_func=there_and_back)
        self.wait(0.8)
        self.play(FadeOut(inset), run_time=0.35)

        # Beat 4: 80 - 20 = 60
        self.at("80")
        b_top = P.pt(3.5, 20)[1]
        y80 = P.pt(3.5, 80)[1]
        bx = P.pt(3.5, 0)[0]
        bracket = DoubleArrow([bx, b_top + 0.42, 0], [bx, y80 - 0.04, 0], color=CORAL, stroke_width=4.0, buff=0.0,
                              max_tip_length_to_length_ratio=0.18)
        bracket.layout_ok = True
        eq1 = M("80 − 20 = 60", size=32, color=CORAL).move_to([1.25, 2.75, 0])
        self.play(GrowFromCenter(bracket), Write(eq1), run_time=0.8)

        # Beat 5: 60 / 80 = 75% less growth vs. isotype control
        self.at("60", nth=1)
        eq2 = M("60 ÷ 80 = 75%", size=34, color=GOLD).move_to([1.25, 2.90, 0])
        sub2 = T("less growth vs. isotype control", size=24, color=TEXT).move_to([1.25, 2.38, 0])
        self.play(swap(eq1, eq2, run_time=0.65), FadeIn(sub2), run_time=0.65)

        self.finish()


# ==============================================================================
# S10: GRADUATE — POSITIVE CONTROL, OFF-TARGET, GENE DELETION
# ==============================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # starts College, hops to Graduate
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Hop on first words: "what could fool"
        self.at("what could fool")
        badge_hop(self, badge, 3, run_time=0.55)

        tp = TwoPanel(
            "positive control: needs signal",
            "off-target check",
            colors=(CELL, WARN),
            top=1.50, bottom=-2.55, gap=0.38, width=12.7, size=28,
        )
        self.play(FadeIn(tp), run_time=0.45)

        # Left panel: two separate outcome bars side by side
        self.at("cells known")
        lx_base = -4.55
        rx_base = -1.95
        y_base = -1.65
        base_line = Line([lx_base - 0.9, y_base, 0], [rx_base + 0.9, y_base, 0], color=TEXT, stroke_width=2.5)
        bar_exp = Rectangle(width=1.05, height=0.85, stroke_color=CELL, stroke_width=2.5, fill_color=CELL, fill_opacity=0.82)
        bar_exp.move_to([lx_base, y_base + 0.425, 0])
        lbl_exp = T("expected", size=24, color=CELL).move_to([lx_base, y_base - 0.36, 0])
        ab_exp = make_antibody(CORAL, scale=0.45).next_to(bar_exp, UP, buff=0.14)
        self.play(Create(base_line), GrowFromEdge(bar_exp, DOWN), FadeIn(lbl_exp), FadeIn(ab_exp), run_time=0.75)

        self.at("if not")
        bar_fail = Rectangle(width=1.05, height=2.25, stroke_width=0, fill_color=CELL, fill_opacity=0.65)
        bar_fail.move_to([rx_base, y_base + 1.125, 0])
        fail_dash = DashedVMobject(
            Rectangle(width=1.12, height=2.32, stroke_color=WARN, stroke_width=3.5, fill_opacity=0).move_to(bar_fail.get_center()),
            num_dashes=20,
        )
        fail_dash.layout_ok = True
        lbl_fail = T("not working", size=24, color=WARN).move_to([rx_base, y_base - 0.36, 0])
        self.play(GrowFromEdge(bar_fail, DOWN), Create(fail_dash), FadeIn(lbl_fail), run_time=0.75)

        # Right panel Beat 1: off-target grab
        self.at("catch related proteins")
        ab_r = make_antibody(CORAL, scale=0.85).move_to([3.15, -0.55, 0])
        gold_r = make_signal_sphere(SIGNAL, 0.22).move_to([2.35, 0.15, 0])
        gold_rlbl = T("signal", size=22, color=SIGNAL).next_to(gold_r, LEFT, buff=0.18)
        grey_r = make_signal_sphere(OTHER, 0.22).move_to([3.95, 0.15, 0])
        grey_rlbl = T("related", size=22, color=WARN).next_to(grey_r, RIGHT, buff=0.18)
        grey_ring = DashedVMobject(Circle(radius=0.35, stroke_color=WARN, stroke_width=3.2).move_to(grey_r.get_center()), num_dashes=12)
        grey_ring.layout_ok = True
        off_grp = VGroup(ab_r, gold_r, gold_rlbl, grey_r, grey_rlbl, grey_ring)
        self.play(FadeIn(ab_r), FadeIn(gold_r), FadeIn(gold_rlbl), run_time=0.45)
        self.play(FadeIn(grey_r), FadeIn(grey_rlbl), Create(grey_ring), run_time=0.55)

        # Right panel Beat 2: reset to normal vs gene-deleted wells (clear of panel heading)
        self.at("delete the target's gene")
        self.play(FadeOut(off_grp), run_time=0.35)
        w1_c = np.array([1.75, -0.78, 0])
        w2_c = np.array([4.55, -0.78, 0])
        w1 = make_dish(w1_c, 0.96, stroke_width=2.8)
        w2 = make_dish(w2_c, 0.96, stroke_width=2.8)
        w1_lbl = T("normal", size=24, color=CELL).move_to([1.75, 0.42, 0])
        gene_bar = Line([3.55, 0.42, 0], [4.05, 0.42, 0], color=SIGNAL, stroke_width=5.0)
        gx1 = Line([3.68, 0.29, 0], [3.92, 0.55, 0], color=WARN, stroke_width=3.5)
        gx2 = Line([3.68, 0.55, 0], [3.92, 0.29, 0], color=WARN, stroke_width=3.5)
        w2_lbl = T("gene deleted", size=24, color=WARN).move_to([4.18, 0.42, 0], aligned_edge=LEFT)

        c1_start = VGroup(*[make_cell(0.16, CELL).move_to(w1_c + np.array([dx, dy, 0])) for dx, dy in [(-0.25, 0.2), (0.25, 0.2), (0, -0.25)]])
        c2_start = VGroup(*[make_cell(0.16, CELL).move_to(w2_c + np.array([dx, dy, 0])) for dx, dy in [(-0.25, 0.2), (0.25, 0.2), (0, -0.25)]])
        c1_more = VGroup(*[make_cell(0.14, CELL).move_to(w1_c + np.array([dx, dy, 0])) for dx, dy in [(-0.55, -0.25), (0.55, -0.25), (0, 0.55), (-0.55, 0.45), (0.55, 0.45)]])
        c2_more = VGroup(*[make_cell(0.14, CELL).move_to(w2_c + np.array([dx, dy, 0])) for dx, dy in [(-0.55, -0.25)]])

        self.play(
            FadeIn(w1), FadeIn(w2), FadeIn(w1_lbl), FadeIn(gene_bar), FadeIn(gx1), FadeIn(gx2), FadeIn(w2_lbl),
            FadeIn(c1_start), FadeIn(c2_start),
            run_time=0.45,
        )
        self.play(
            LaggedStart(*[GrowFromCenter(c) for c in c1_more], lag_ratio=0.12),
            GrowFromCenter(c2_more[0]),
            run_time=1.35,
        )

        self.at("same drop")
        same_lbl = T("same drop as blocker", size=24, color=GOLD).move_to([3.15, -2.14, 0])
        self.play(FadeIn(same_lbl), run_time=0.4)

        self.finish()


# ==============================================================================
# S11: GRADUATE — NEGATIVE RESULT (dish + 3 cause rows + 3 tests)
# ==============================================================================
class S11GradNegative(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Left carried dish with blocker added yet growth still high
        dish_c = np.array([-4.05, -0.55, 0.0])
        dish = make_dish(dish_c, 1.85, stroke_width=3.5)
        cells = VGroup(*[
            make_cell(0.22, CELL).move_to(dish_c + np.array([dx, dy, 0]))
            for dx, dy in [
                (-0.6, 0.4), (0.0, 0.45), (0.6, 0.35), (-0.7, -0.25), (0.0, -0.15),
                (0.7, -0.25), (-0.35, -0.8), (0.35, -0.8), (0.0, 1.05),
            ]
        ])
        ab_dish = make_antibody(CORAL, scale=0.55).move_to(dish_c + np.array([-1.05, 0.95, 0]))
        no_eff = chip("no effect", color=WARN, size=26, pad=0.16).move_to([-4.05, -2.80, 0])
        self.play(FadeIn(dish), FadeIn(cells), FadeIn(ab_dish), run_time=0.5)
        self.at("no effect")
        self.play(FadeIn(no_eff, scale=1.1), run_time=0.45)

        # Three stacked cause rows on the right (x from -1.4 to 6.1)
        # Row 1: dose too low
        r1_box = RoundedRectangle(corner_radius=0.14, width=7.2, height=1.35, stroke_color=GREY, stroke_width=2.0,
                                  fill_color=BG, fill_opacity=0.85).move_to([2.4, 2.05, 0])
        r1_lbl = T("dose too low", size=26, color=GOLD).move_to([0.25, 2.05, 0])
        r1_sigs = VGroup(*[
            make_signal_sphere(SIGNAL, 0.12).move_to([2.1 + 0.52 * (i % 6), 2.30 - 0.50 * (i // 6), 0])
            for i in range(12)
        ])
        r1_ab = make_antibody(CORAL, scale=0.45).move_to([5.45, 2.05, 0])

        # Row 2: wrong timing (label below window, coral marker above — never touch)
        r2_box = RoundedRectangle(corner_radius=0.14, width=7.2, height=1.35, stroke_color=GREY, stroke_width=2.0,
                                  fill_color=BG, fill_opacity=0.92).move_to([2.4, 0.25, 0])
        r2_lbl = T("wrong timing", size=26, color=GOLD).move_to([0.25, 0.25, 0])
        t_bar = Line([1.85, 0.25, 0], [5.65, 0.25, 0], color=TEXT, stroke_width=3.5)
        win = Rectangle(width=1.45, height=0.44, stroke_color=SIGNAL, stroke_width=2.0, fill_color=SIGNAL, fill_opacity=0.30).move_to([3.05, 0.25, 0])
        win_lbl = T("signal needed", size=22, color=SIGNAL).move_to([3.05, -0.20, 0])
        marker = Triangle(color=CORAL, fill_color=CORAL, fill_opacity=0.95).rotate(PI).scale(0.18).move_to([5.15, 0.62, 0])

        # Row 3: shared job
        r3_box = RoundedRectangle(corner_radius=0.14, width=7.2, height=1.55, stroke_color=GREY, stroke_width=2.0,
                                  fill_color=BG, fill_opacity=0.85).move_to([2.4, -1.65, 0])
        r3_lbl = T("shared job", size=26, color=GOLD).move_to([0.25, -1.65, 0])
        cup1 = make_receptor_cup(CELL, scale=0.68, facing=LEFT, with_tail=True).move_to([3.15, -1.28, 0])
        cup2 = make_receptor_cup(CELL, scale=0.68, facing=LEFT, with_tail=True).move_to([3.15, -2.02, 0])
        ab_c1 = make_antibody(CORAL, scale=0.45).rotate(-PI / 2).move_to([2.72, -1.28, 0])
        sig_c2 = make_signal_sphere(SIGNAL, 0.13).move_to([2.75, -2.02, 0])
        p_c2 = make_pulse_arrow([3.85, -2.02, 0], [4.85, -2.02, 0], CELL)
        pale_sig = make_signal_sphere(PALE_GOLD, 0.14).move_to([5.35, -1.65, 0])
        pale_lbl = T("backup", size=22, color=PALE_GOLD).move_to([5.35, -2.12, 0])

        self.at("dose")
        self.play(FadeIn(r1_box), FadeIn(r1_lbl), FadeIn(r1_sigs), FadeIn(r1_ab), run_time=0.55)

        self.at("timing")
        self.play(FadeIn(r2_box), FadeIn(r2_lbl), Create(t_bar), FadeIn(win), FadeIn(win_lbl), FadeIn(marker), run_time=0.55)

        self.at("share the job")
        self.play(
            FadeIn(r3_box), FadeIn(r3_lbl), FadeIn(cup1), FadeIn(cup2),
            FadeIn(ab_c1), FadeIn(sig_c2), GrowArrow(p_c2), FadeIn(pale_sig), FadeIn(pale_lbl),
            run_time=0.65,
        )

        # Final sentence: show the test for each cause (no result claimed)
        self.at("higher doses")
        extra_abs = VGroup(*[
            make_antibody(CORAL, scale=0.42).move_to([px, py, 0])
            for px, py in [(2.35, 1.98), (3.35, 1.98), (4.35, 1.98)]
        ])
        self.play(FadeIn(extra_abs, scale=1.2), run_time=0.5)

        self.at("other times")
        self.play(marker.animate.move_to([3.05, 0.56, 0]), run_time=0.6, rate_func=smooth)

        self.at("paired blockers")
        ab_c2 = make_antibody(CORAL, scale=0.45).rotate(-PI / 2).move_to([2.72, -2.02, 0])
        self.play(FadeIn(ab_c2, shift=RIGHT * 0.25), FadeOut(sig_c2), p_c2.animate.set_opacity(0.15), run_time=0.55)

        self.finish()


# ==============================================================================
# S12: GRADUATE — WHAT THE METHOD ENABLED (3 quick labeled icons)
# ==============================================================================
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Left icons: CORAL antibody + PURPLE decoy
        ab_l = make_antibody(CORAL, scale=0.82).move_to([-4.95, 0.35, 0])
        dec_l = make_receptor_cup(PURPLE, scale=0.95, facing=LEFT, with_tail=False).move_to([-4.95, -0.75, 0])
        self.play(FadeIn(ab_l), FadeIn(dec_l), run_time=0.4)

        # 1. Nerve survival: cluster of TEAL nerve cells + CORAL antibody
        n1_c = np.array([-2.2, 0.0, 0])
        n1_cluster = VGroup(
            make_cell(0.24, CELL).move_to(n1_c + np.array([-0.28, 0.2, 0])),
            make_cell(0.24, CELL).move_to(n1_c + np.array([0.28, 0.15, 0])),
            make_cell(0.22, CELL).move_to(n1_c + np.array([0.0, -0.32, 0])),
            Line(n1_c + np.array([-0.28, 0.2, 0]), n1_c + np.array([-0.68, 0.55, 0]), color=CELL, stroke_width=2.5),
            Line(n1_c + np.array([0.28, 0.15, 0]), n1_c + np.array([0.70, 0.45, 0]), color=CELL, stroke_width=2.5),
        )
        ab1 = make_antibody(CORAL, scale=0.48).move_to([-1.55, -0.58, 0])
        lbl1 = T("nerve survival", size=24, color=TEXT).move_to([-2.2, -1.55, 0])
        arr1 = Arrow([-4.15, 0.0, 0], [-3.15, 0.0, 0], color=GREY, stroke_width=2.5, buff=0.05)

        # 2. Nerve regrowth: extending TEAL branch + CORAL antibody catching dark stop-sign octagon
        branch = Line([0.15, -0.25, 0], [1.45, 0.28, 0], color=CELL, stroke_width=4.5)
        soma2 = make_cell(0.22, CELL).move_to([0.15, -0.25, 0])
        stop = RegularPolygon(n=8, radius=0.30, stroke_color=OTHER, stroke_width=3.2, fill_color="#232834", fill_opacity=0.95).move_to([2.08, 0.58, 0])
        ab2 = make_antibody(CORAL, scale=0.62).rotate(-PI / 2).move_to([1.55, 0.58, 0])
        lbl2 = T("nerve regrowth", size=24, color=TEXT).move_to([1.15, -1.55, 0])

        # 3. Brain layers: neat stack of TEAL cell layers + CORAL antibody
        layers = VGroup(*[
            RoundedRectangle(corner_radius=0.08, width=1.85, height=0.28, stroke_color=CELL, stroke_width=2.5,
                             fill_color=CELL, fill_opacity=0.28 + 0.12 * i).move_to([4.55, -0.45 + 0.42 * i, 0])
            for i in range(4)
        ])
        ab3 = make_antibody(CORAL, scale=0.48).move_to([3.28, 0.35, 0])
        lbl3 = T("brain layers", size=24, color=TEXT).move_to([4.55, -1.55, 0])

        self.at("nerve survival")
        self.play(GrowArrow(arr1), FadeIn(n1_cluster), FadeIn(ab1), FadeIn(lbl1), run_time=0.55)

        # Note: words.json transcribes "brakes" as "breaks"
        self.at("find breaks")
        self.play(FadeIn(soma2), Create(branch), FadeIn(stop), FadeIn(ab2), FadeIn(lbl2), run_time=1.05)

        self.at("brain layers")
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.15) for r in layers], lag_ratio=0.14), FadeIn(ab3), FadeIn(lbl3), run_time=1.0)

        self.finish()


# ==============================================================================
# S13: CLOSE (badge expands to full HopLadder here=3, fills rungs on exact cues)
# ==============================================================================
class S13Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.90,
            y_bottom=-2.70,
            spacing=1.52,
            text_w=6.2,
            hex_h=0.76,
            level_size=24,
            title_size=23,
            note_size=22,
        )

        # Calm schematic cell surface on the right showing all 3 modes
        mem = make_membrane_stage(x_mem=4.75, y_range=(-2.25, 2.25), receptor_ys=(1.35, 0.0, -1.35))
        ab_free = make_antibody(CORAL, scale=0.66).move_to([2.70, 1.35, 0])
        sig_free = make_signal_sphere(SIGNAL, 0.15).move_to([2.70, 1.72, 0])
        ab_cap = make_antibody(CORAL, scale=0.66).rotate(-PI / 2).move_to([4.22, 0.0, 0])
        dec_free = make_receptor_cup(PURPLE, scale=0.82, facing=LEFT, with_tail=False).move_to([3.10, -1.35, 0])
        sig_dec = make_signal_sphere(SIGNAL, 0.15).move_to([2.93, -1.35, 0])
        summary_pic = VGroup(mem, ab_free, sig_free, ab_cap, dec_free, sig_dec)

        self.play(FadeOut(badge), FadeIn(summary_pic), run_time=0.25)
        self.play(FadeIn(lad), run_time=0.35)

        # Exact cues from TASK.md
        r0 = lad.fill(0, "Keep key and lock apart")
        self.at("antibodies")
        self.play(FadeIn(r0, shift=RIGHT * 0.15), run_time=0.45)

        r1 = lad.fill(1, "Antibodies and decoys block binding")
        self.at("decoy")
        self.play(FadeIn(r1, shift=RIGHT * 0.15), run_time=0.45)

        r2 = lad.fill(2, "Compare against an isotype control")
        mini_b1 = Rectangle(width=0.22, height=0.64, stroke_width=0, fill_color=ISOTYPE, fill_opacity=0.85).move_to([1.55, 0.65, 0])
        mini_b2 = Rectangle(width=0.22, height=0.16, stroke_width=0, fill_color=CORAL, fill_opacity=0.85).move_to([1.88, 0.41, 0])
        mini_l1 = M("80", size=22, color=ISOTYPE).next_to(mini_b1, UP, buff=0.06)
        mini_l2 = M("20", size=22, color=CORAL).next_to(mini_b2, UP, buff=0.06)
        mini_bars = VGroup(mini_b1, mini_b2, mini_l1, mini_l2)
        self.at("test")
        self.play(FadeIn(r2, shift=RIGHT * 0.15), FadeIn(mini_bars), run_time=0.45)

        r3 = lad.fill(3, "Check controls, timing, and backups")
        self.at("cells")
        self.play(FadeIn(r3, shift=RIGHT * 0.15), run_time=0.45)

        self.finish()


# ==============================================================================
# S14: END CARD (standard, exact endLine, no construct override)
# ==============================================================================
class S14End(EndCard):
    LINE = "Antibodies and decoy receptors test whether cells need a signal by blocking it outside."
