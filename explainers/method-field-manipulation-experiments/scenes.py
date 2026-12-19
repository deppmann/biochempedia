"""Field Manipulation Experiments — STEMhop Ladder Film (16 scenes, ~185 s)

COLOUR MAP (one colour per concept, used throughout the film):
  TREAT = "#F28C28"   # ORANGE: treatment plot, changed condition, fewer larger showers
  CTRL  = "#B47CFF"   # PURPLE: control plot, usual schedule, open plot (dashed)
  WATER = "#3CC4F0"   # CYAN:   water, rainfall, irrigation drops, soil moisture
  PLANT = "#52C96E"   # GREEN:  plant material, grass blades, new growth, dry-weight bars
  EQUIP = "#A8B0BA"   # GRAY:   equipment (roofs, gutters, tubing, mesh fence, sensors, dimmed 3rd plot)
  SOIL  = "#C89B6E"   # TAN:    soil, meadow ground, buffer strips
  GOLD  = "#D4A843"   # GOLD:   current ladder rung & level label, question, countdown ring (bp_style)
  TEXT  = "#ECEFF4"   # TEXT:   primary labels, ladder rails/rungs, brackets (bp_style)
  TEAL  = "#3FB8C0"   # TEAL:   "Deeper"/"Simpler" labels on full HopLadder (bp_style)

ONE PICTURE OF THE WORLD:
  A schematic meadow of TAN soil and GREEN grass patches (thick vs sparse). From High school onward,
  the meadow is divided into paired equal-area plots with TAN buffer strips, transparent GRAY rain-out
  roofs, irrigation tubing, and a dimmed GRAY third plot beside each pair that stays unroofed until
  Graduate level reveals it as the open-to-rain plot.

WHAT CHANGES IN EACH SPOKEN SCENE (computed / process-driven):
  s00_hook          Grass patches sway obliquely; focus bracket tracks thick vs sparse patches and poses "?".
  s02_g7_test       Recipe bowls swap one token for ORANGE, become cookies with taste bracket; meadow pair
                    then receives CYAN water, has GREEN stems lifted out, and gets fenced off (each reversed).
  s03_hs_plots      Hex hops to High school; cloud+clock shows rain timing; meadow tilts overhead into paired
                    plots (+ dimmed 3rd plot); GRAY roofs lower, CYAN rain drains down gutters, tubing appears.
  s04_hs_assign     Seeded coin flips above 4 pairs assign ORANGE/PURPLE positions; soil-texture dots show
                    hidden differences across both groups; pairs pulse in turn for replication.
  s05_hs_control    Two synchronized watering strips (2 wide ORANGE pulses vs 6 narrow PURPLE pulses, equal
                    area) drive tubing drops and rising volume gauges to the exact same final total.
  s06_hs_uses       Meadow shrinks slightly as three schematic job objects (fertilizer bag, mesh barrier,
                    seed tray) pop in one per clause and fade.
  s07_col_measure   Hex hops to College; pair brackets appear; clock advances as GREEN new growth rises above
                    the start line; clipping, CYAN drying, balance-scale weighing, and paired dry-weight bars.
  s08_col_predict   Three schematic pair-groups of paired bars under equal-area schedule keys; brackets draw
                    one by one; question card appears (held into the silent pause).
  s10_col_answer    Two shorter-ORANGE brackets highlight; equal-water keys highlight; 5 more schematic pairs
                    appear with a sweeping tracker dot; meadow + rain-timing cloud return among faint "?".
  s11_grad_roofs    Hex hops to Graduate; moving shadow & rising warm-air strokes appear under roof; setup
                    rewinds to reveal the open-to-rain PURPLE dashed plot; similar vs different bar outcomes swap.
  s12_grad_moisture Soil cross-section + sensors drive computed wide-swinging ORANGE vs gentle PURPLE soil
                    moisture traces; swaps to coincident "similar" alternative; year tabs flip with one spike
                    year; meadow boundary outlines at the end.
  s13_grad_enabled  Meadow sits at left as three static schematic ecological objects pop in one per clause.
  s14_close         Corner badge expands into the full HopLadder at left; four rung titles fill on cue while
                    the meadow contracts to the right and shows a single paired ORANGE/PURPLE bar comparison.
"""
import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film colour map
TREAT = "#F28C28"   # ORANGE: treatment
CTRL  = "#B47CFF"   # PURPLE: control / open plot (dashed)
WATER = "#3CC4F0"   # CYAN:   water / rain / moisture
PLANT = "#52C96E"   # GREEN:  plant material / grass / bars
EQUIP = "#A8B0BA"   # GRAY:   equipment / roofs / fences / sensors / dimmed 3rd plot
SOIL  = "#C89B6E"   # TAN:    soil / meadow / buffer strips

LEVELS = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Level badge (shared helper)
def level_badge(level_idx):
    """Mini HopLadder in the top-left corner (x -6.3..-3.6, y 1.7..3.5).
    Four rungs (Grade 7 at bottom .. Graduate at top), TEXT rails/rungs, GOLD current rung,
    Hex standing on it, and the level name to the right in GOLD, bold, size 32.
    """
    n = 4
    lx = -5.92
    half = 0.28
    y0 = 1.92
    spacing = 0.42
    ry = lambda i: y0 + i * spacing

    rails = VGroup(*[
        Line([lx + s * half, y0 - 0.14, 0], [lx + s * half, ry(n - 1) + 0.34, 0],
             color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([lx - half, ry(i), 0], [lx + half, ry(i), 0],
             color=TEXT, stroke_width=4.0)
        for i in range(n)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line([lx - half * 0.85, ry(level_idx), 0],
                [lx + half * 0.85, ry(level_idx), 0],
                color=GOLD, stroke_width=4.8)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hexm = hex_mascot(0.38)
    hexm.move_to([lx, ry(level_idx) + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True

    label = T(LEVELS[level_idx], size=32, color=GOLD, weight=BOLD)
    label.move_to([lx + half + 0.18, ry(level_idx) + 0.02, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.55:
        label.scale_to_fit_width(-3.55 - (lx + half + 0.18))
    label.layout_ok = True

    g = VGroup(rails, rungs, gold, hexm, label)
    g.lx, g.half, g.y0, g.spacing = lx, half, y0, spacing
    g.gold, g.hex, g.label = gold, hexm, label
    g.level_idx = level_idx
    g.ry = ry
    return g


def hop_badge(scene, badge, new_idx, run_time=0.6):
    """Hop Hex up one rung on the mini badge, move the gold line, swap the level name."""
    ry = badge.ry
    new_label = T(LEVELS[new_idx], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([badge.lx + badge.half + 0.18, ry(new_idx) + 0.02, 0], aligned_edge=LEFT)
    if new_label.get_right()[0] > -3.55:
        new_label.scale_to_fit_width(-3.55 - (badge.lx + badge.half + 0.18))
    new_label.layout_ok = True

    target_hex = np.array([badge.lx, ry(new_idx) + badge.hex.height / 2 + 0.03, 0])
    target_gold = np.array([badge.lx, ry(new_idx), 0])
    old_label = badge.label

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to(target_gold),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_label
    badge.level_idx = new_idx
    badge.submobjects = [m for m in badge.submobjects if m is not old_label] + [new_label]
    scene.play(badge.animate.scale(1.18), run_time=0.14, rate_func=there_and_back)


# ------------------------------------------------------------------ Meadow builders
def make_grass_patch(center, w=2.2, h=0.8, density=18, blade_h=0.65, seed=1, color=PLANT):
    """A cluster of grass blades anchored along an elliptical TAN soil base patch."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    blades = VGroup()
    for _ in range(density):
        bx = c[0] + rng.uniform(-w * 0.45, w * 0.45)
        by = c[1] + rng.uniform(-h * 0.35, h * 0.35)
        bh = blade_h * rng.uniform(0.7, 1.25)
        lean = rng.uniform(-0.12, 0.12)
        b = Line([bx, by, 0], [bx + lean, by + bh, 0], color=color, stroke_width=3.6)
        b.set_cap_style(CapStyleType.ROUND)
        blades.add(b)
    return blades


def make_oblique_meadow(center=(0, -0.55, 0), width=11.6, height=3.8, seed=11):
    """Schematic meadow viewed obliquely: TAN soil slab + thick and sparse GREEN grass patches."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    # Oblique trapezoid soil slab
    top_w = width * 0.84
    pts = [
        c + [-top_w / 2, height / 2, 0],
        c + [top_w / 2, height / 2, 0],
        c + [width / 2, -height / 2, 0],
        c + [-width / 2, -height / 2, 0],
    ]
    slab = Polygon(*pts, stroke_color=SOIL, stroke_width=3, fill_color=SOIL, fill_opacity=0.32)
    slab.layout_ok = True

    # Soil depth rim
    rim_h = 0.38
    rim = Polygon(
        pts[3], pts[2],
        pts[2] + DOWN * rim_h, pts[3] + DOWN * rim_h,
        stroke_color=SOIL, stroke_width=2.5, fill_color=SOIL, fill_opacity=0.52,
    )
    rim.layout_ok = True

    # Soil texture dots
    dots = VGroup()
    for _ in range(36):
        fy = rng.uniform(-0.42, 0.42)
        cur_w = width * (0.92 - 0.08 * (fy + 0.5))
        dx = rng.uniform(-cur_w * 0.45, cur_w * 0.45)
        dy = fy * height
        d = Dot(c + [dx, dy, 0], radius=rng.uniform(0.03, 0.055), color=SOIL).set_opacity(0.6)
        d.layout_ok = True
        dots.add(d)

    # Thick patches (left-center & right-back) and sparse patches (right-front & center-back)
    thick1 = make_grass_patch(c + [-3.1, -0.35, 0], w=2.5, h=1.2, density=30, blade_h=0.88, seed=seed + 1)
    thick2 = make_grass_patch(c + [2.6, 0.72, 0], w=2.2, h=0.95, density=26, blade_h=0.78, seed=seed + 2)
    sparse1 = make_grass_patch(c + [2.8, -0.75, 0], w=2.3, h=1.0, density=8, blade_h=0.36, seed=seed + 3)
    sparse2 = make_grass_patch(c + [-0.5, 0.65, 0], w=2.0, h=0.85, density=7, blade_h=0.32, seed=seed + 4)

    g = VGroup(rim, slab, dots, thick2, sparse2, thick1, sparse1)
    g.slab, g.rim, g.dots = slab, rim, dots
    g.thick = VGroup(thick1, thick2)
    g.sparse = VGroup(sparse1, sparse2)
    g.thick1, g.sparse1 = thick1, sparse1
    return g


def sway_grass(blades_group, t_tracker, amp=0.09, freq=2.4):
    """Apply gentle horizontal wind sway to grass blade tips driven by a ValueTracker."""
    base_data = []
    for patch in blades_group:
        for b in patch:
            s = b.get_start().copy()
            e = b.get_end().copy()
            base_data.append((b, s, e, (s[0] * 0.7 + s[1] * 0.4)))

    def _upd(mob):
        t = t_tracker.get_value()
        for b, s, e, ph in base_data:
            dx = amp * np.sin(freq * t + ph)
            b.put_start_and_end_on(s, e + RIGHT * dx)

    blades_group.add_updater(_upd)
    return _upd


def make_soil_dots(rect, n=12, seed=10, color=SOIL, opacity=0.55):
    rng = np.random.default_rng(seed)
    c = rect.get_center()
    w, h = rect.width, rect.height
    g = VGroup()
    for _ in range(n):
        d = Dot(c + [rng.uniform(-w * 0.4, w * 0.4), rng.uniform(-h * 0.38, h * 0.38), 0],
                radius=rng.uniform(0.025, 0.045), color=color).set_opacity(opacity)
        d.layout_ok = True
        g.add(d)
    return g


def make_overhead_pair(center, pw=1.25, ph=1.25, gap=0.22, assign=None, show_third=True,
                       soil_seed=20, third_open=False, soil_shift=(0.0, 0.0)):
    """A pair of equal-area overhead plots with a bracket + dimmed GRAY 3rd plot beside them.
    assign: None (neutral), 0 (left=ORANGE, right=PURPLE), or 1 (left=PURPLE, right=ORANGE).
    """
    c = np.array(center, dtype=float)
    c0 = TEXT if assign is None else (TREAT if assign == 0 else CTRL)
    c1 = TEXT if assign is None else (CTRL if assign == 0 else TREAT)

    p0 = Rectangle(width=pw, height=ph, stroke_color=c0, stroke_width=3.5,
                   fill_color=SOIL, fill_opacity=0.26).move_to(c + LEFT * (pw / 2 + gap / 2))
    p1 = Rectangle(width=pw, height=ph, stroke_color=c1, stroke_width=3.5,
                   fill_color=SOIL, fill_opacity=0.26).move_to(c + RIGHT * (pw / 2 + gap / 2))
    d0 = make_soil_dots(p0, n=10, seed=soil_seed, opacity=0.5 + soil_shift[0])
    d1 = make_soil_dots(p1, n=10, seed=soil_seed + 1, opacity=0.5 + soil_shift[1])
    g0 = make_grass_patch(p0.get_center() + DOWN * 0.1, w=pw * 0.72, h=ph * 0.55,
                          density=10, blade_h=0.26, seed=soil_seed + 2)
    g1 = make_grass_patch(p1.get_center() + DOWN * 0.1, w=pw * 0.72, h=ph * 0.55,
                          density=10, blade_h=0.26, seed=soil_seed + 3)

    # Short bracket connecting the pair
    by = c[1] - ph / 2 - 0.16
    brk = VGroup(
        Line([p0.get_center()[0], by + 0.08, 0], [p0.get_center()[0], by, 0], color=TEXT, stroke_width=2.5),
        Line([p0.get_center()[0], by, 0], [p1.get_center()[0], by, 0], color=TEXT, stroke_width=2.5),
        Line([p1.get_center()[0], by, 0], [p1.get_center()[0], by + 0.08, 0], color=TEXT, stroke_width=2.5),
    )

    group = VGroup(p0, p1, d0, d1, g0, g1, brk)
    group.p0, group.p1 = p0, p1
    group.d0, group.d1 = d0, d1
    group.g0, group.g1 = g0, g1
    group.brk = brk
    group.assign = assign

    if show_third:
        tx = p1.get_center()[0] + pw + gap + 0.06
        if third_open:
            p2 = DashedVMobject(
                Rectangle(width=pw, height=ph, stroke_color=CTRL, stroke_width=3.2).move_to([tx, c[1], 0]),
                num_dashes=20,
            )
            p2_fill = Rectangle(width=pw, height=ph, stroke_width=0, fill_color=SOIL,
                                fill_opacity=0.24).move_to([tx, c[1], 0])
            g2 = make_grass_patch([tx, c[1] - 0.1, 0], w=pw * 0.72, h=ph * 0.55,
                                  density=10, blade_h=0.26, seed=soil_seed + 4)
            group.p2 = VGroup(p2_fill, p2)
            group.g2 = g2
            group.add(p2_fill, p2, g2)
        else:
            p2 = Rectangle(width=pw, height=ph, stroke_color=EQUIP, stroke_width=1.8,
                           fill_color=SOIL, fill_opacity=0.10).move_to([tx, c[1], 0]).set_stroke(opacity=0.45)
            p2.layout_ok = True
            group.p2 = p2
            group.add(p2)
    else:
        group.p2 = None

    return group


def make_field_4pairs(assigns=(0, 1, 1, 0), third_open=False, soil_shifts=None, center=(0.0, -0.55, 0)):
    """4 paired groups arranged in a 2x2 grid over a TAN meadow background."""
    c = np.array(center, dtype=float)
    shifts = soil_shifts or [(0.0, 0.0)] * 4
    bg = RoundedRectangle(corner_radius=0.22, width=11.6, height=4.55,
                          stroke_color=SOIL, stroke_width=2.5, fill_color=SOIL, fill_opacity=0.16).move_to(c)
    bg.layout_ok = True
    offsets = [(-2.95, 1.05), (2.75, 1.05), (-2.95, -1.05), (2.75, -1.05)]
    pairs = VGroup()
    for i, (ox, oy) in enumerate(offsets):
        pr = make_overhead_pair(
            c + [ox, oy, 0], pw=1.22, ph=1.22, gap=0.24,
            assign=assigns[i], show_third=True, soil_seed=40 + i * 10,
            third_open=third_open, soil_shift=shifts[i],
        )
        pairs.add(pr)
    g = VGroup(bg, pairs)
    g.bg = bg
    g.pairs = pairs
    return g


def make_roofed_plot(center, w=2.5, h=1.45, outline_color=TEXT, seed=10,
                     grass_h=0.58, show_roof=True, show_tubing=True):
    """Side-view schematic plot with TAN soil, GREEN grass, optional GRAY sloped roof + gutter,
    and optional irrigation tubing underneath."""
    c = np.array(center, dtype=float)
    soil = Rectangle(width=w, height=0.55, stroke_color=SOIL, stroke_width=2.5,
                     fill_color=SOIL, fill_opacity=0.42).move_to(c + DOWN * 0.55)
    outline = Rectangle(width=w + 0.12, height=h + 0.58, stroke_color=outline_color,
                        stroke_width=3.2, fill_opacity=0).move_to(c + UP * 0.06)
    outline.layout_ok = True
    ground_y = soil.get_top()[1]
    grass = make_grass_patch([c[0], ground_y + 0.04, 0], w=w * 0.85, h=0.06,
                             density=18, blade_h=grass_h, seed=seed)
    g = VGroup(soil, grass, outline)
    g.soil, g.grass, g.outline = soil, grass, outline
    g.ground_y = ground_y

    if show_roof:
        roof_y = ground_y + h + 0.05
        # Sloped transparent GRAY roof with legs and side gutter
        p_tl = [c[0] - w * 0.58, roof_y + 0.28, 0]
        p_tr = [c[0] + w * 0.58, roof_y - 0.12, 0]
        roof_bar = Line(p_tl, p_tr, color=EQUIP, stroke_width=5.5)
        roof_fill = Polygon(
            p_tl, p_tr,
            [p_tr[0], p_tr[1] - 0.1, 0], [p_tl[0], p_tl[1] - 0.1, 0],
            stroke_width=0, fill_color=EQUIP, fill_opacity=0.22,
        )
        leg_l = Line([c[0] - w * 0.52, ground_y, 0], [c[0] - w * 0.52, roof_y + 0.22, 0],
                     color=EQUIP, stroke_width=3)
        leg_r = Line([c[0] + w * 0.52, ground_y, 0], [c[0] + w * 0.52, roof_y - 0.10, 0],
                     color=EQUIP, stroke_width=3)
        gutter = VGroup(
            Line([p_tr[0], p_tr[1] - 0.02, 0], [p_tr[0] + 0.26, p_tr[1] - 0.02, 0], color=EQUIP, stroke_width=3),
            Line([p_tr[0] + 0.26, p_tr[1] - 0.02, 0], [p_tr[0] + 0.26, ground_y - 0.06, 0], color=EQUIP, stroke_width=3),
        )
        roof = VGroup(leg_l, leg_r, roof_fill, roof_bar, gutter)
        g.roof = roof
        g.roof_bar = roof_bar
        g.gutter_x = p_tr[0] + 0.26
        g.gutter_top_y = p_tr[1] - 0.02
        g.add(roof)
    else:
        g.roof = None

    if show_tubing:
        ty = ground_y + 0.92
        tube = VGroup(
            Line([c[0] - w * 0.45, ty, 0], [c[0] + w * 0.45, ty, 0], color=EQUIP, stroke_width=4),
            *[Dot([c[0] + dx, ty - 0.05, 0], radius=0.04, color=EQUIP)
              for dx in np.linspace(-w * 0.32, w * 0.32, 4)],
        )
        g.tube = tube
        g.tube_y = ty
        g.add(tube)
    else:
        g.tube = None

    return g


def make_cloud_clock(center=(0, 2.2, 0)):
    """Small CYAN cloud icon with a clock face inside."""
    c = np.array(center, dtype=float)
    puffs = VGroup(
        Circle(radius=0.34, color=WATER, stroke_width=2.5, fill_color=WATER, fill_opacity=0.22).move_to(c + LEFT * 0.32),
        Circle(radius=0.42, color=WATER, stroke_width=2.5, fill_color=WATER, fill_opacity=0.22).move_to(c + UP * 0.12),
        Circle(radius=0.32, color=WATER, stroke_width=2.5, fill_color=WATER, fill_opacity=0.22).move_to(c + RIGHT * 0.34),
        Rectangle(width=0.72, height=0.36, stroke_width=0, fill_color=WATER, fill_opacity=0.22).move_to(c + DOWN * 0.14),
    )
    clock = VGroup(
        Circle(radius=0.22, color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.9).move_to(c + UP * 0.02),
        Line(c + UP * 0.02, c + UP * 0.16, color=TEXT, stroke_width=2.5),
        Line(c + UP * 0.02, c + UP * 0.02 + RIGHT * 0.11, color=TEXT, stroke_width=2.5),
    )
    return VGroup(puffs, clock)


def make_paired_bars(x_center, y_base, h_treat, h_ctrl, bw=0.58, gap=0.14, max_h=2.5):
    """One pair of GREEN dry-weight bars: ORANGE outline (treatment) and PURPLE outline (control)."""
    bt = Rectangle(width=bw, height=max(0.08, h_treat * max_h),
                   stroke_color=TREAT, stroke_width=4.0, fill_color=PLANT, fill_opacity=0.78)
    bt.move_to([x_center - bw / 2 - gap / 2, y_base + bt.height / 2, 0])
    bc = Rectangle(width=bw, height=max(0.08, h_ctrl * max_h),
                   stroke_color=CTRL, stroke_width=4.0, fill_color=PLANT, fill_opacity=0.78)
    bc.move_to([x_center + bw / 2 + gap / 2, y_base + bc.height / 2, 0])
    g = VGroup(bt, bc)
    g.treat, g.ctrl = bt, bc
    return g


def make_bracket(left_pt, right_pt, color=TEXT, depth=0.18, up=True):
    s = 1 if up else -1
    y = max(left_pt[1], right_pt[1]) + s * depth if up else min(left_pt[1], right_pt[1]) + s * depth
    return VGroup(
        Line([left_pt[0], y - s * 0.1, 0], [left_pt[0], y, 0], color=color, stroke_width=3),
        Line([left_pt[0], y, 0], [right_pt[0], y, 0], color=color, stroke_width=3),
        Line([right_pt[0], y, 0], [right_pt[0], y - s * 0.1, 0], color=color, stroke_width=3),
    )


def pulse_positions(kind):
    """Return list of (start, width) intervals in [0, 1] with exact total area = 1.0."""
    if kind == "treat":
        # 2 wide pulses, total width = 0.56 (height 1/0.56) -> area = 1.0
        return [(0.16, 0.24), (0.60, 0.24)]
    # 6 narrow pulses, total width = 0.48 -> area = 1.0
    return [(0.05 + i * 0.155, 0.08) for i in range(6)]


def make_schedule_strip(center, width=3.8, height=0.68, kind="treat", outline_color=TREAT):
    """Static strip showing CYAN water pulses with equal total area."""
    c = np.array(center, dtype=float)
    frame = Rectangle(width=width, height=height, stroke_color=outline_color,
                      stroke_width=2.5, fill_color=BG, fill_opacity=0.8)
    frame.move_to(c)
    pulses = VGroup()
    intervals = pulse_positions(kind)
    total_w = sum(w for _, w in intervals)
    bar_h = height * (0.48 / total_w) * 0.78  # exact equal area: total_w * bar_h is constant!
    for s, w in intervals:
        r = Rectangle(width=w * width, height=bar_h, stroke_width=0,
                      fill_color=WATER, fill_opacity=0.88)
        r.move_to([c[0] - width / 2 + (s + w / 2) * width, c[1] - height / 2 + bar_h / 2 + 0.04, 0])
        pulses.add(r)
    g = VGroup(frame, pulses)
    g.frame, g.pulses = frame, pulses
    return g


def build_predict_display(y_base=-1.65):
    """Shared builder for s08_col_predict, s09_col_pause, and s10_col_answer."""
    heading = T("Dry weight of new growth", size=34, color=TEXT, weight=BOLD).move_to([0.2, 2.55, 0])

    # Two schedule keys at top
    key_t_strip = make_schedule_strip([-3.25, 1.55, 0], width=1.8, height=0.42, kind="treat", outline_color=TREAT)
    key_t_lbl = T("fewer, larger showers", size=24, color=TREAT).next_to(key_t_strip, UP, buff=0.10)
    key_c_strip = make_schedule_strip([3.25, 1.55, 0], width=1.8, height=0.42, kind="ctrl", outline_color=CTRL)
    key_c_lbl = T("usual, smaller showers", size=24, color=CTRL).next_to(key_c_strip, UP, buff=0.10)
    same_lbl = T("same total water", size=24, color=WATER, weight=BOLD).move_to([0.0, 1.55, 0])

    baseline = Line([-5.2, y_base, 0], [5.2, y_base, 0], color=TEXT, stroke_width=3)

    # 3 pair groups: 2 with ORANGE shorter, 1 about equal
    heights = [(0.52, 0.88), (0.48, 0.82), (0.76, 0.74)]
    xs = [-3.1, 0.0, 3.1]
    groups = VGroup()
    brackets = VGroup()
    for x, (ht, hc) in zip(xs, heights):
        grp = make_paired_bars(x, y_base, ht, hc, bw=0.68, gap=0.16, max_h=2.45)
        brk = make_bracket(
            [grp.treat.get_center()[0], max(grp.treat.get_top()[1], grp.ctrl.get_top()[1]) + 0.08, 0],
            [grp.ctrl.get_center()[0], max(grp.treat.get_top()[1], grp.ctrl.get_top()[1]) + 0.08, 0],
            color=TEXT, depth=0.16, up=True,
        )
        groups.add(grp)
        brackets.add(brk)

    pair_labels = VGroup(*[
        T(f"Pair {i + 1}", size=24, color=TEXT).move_to([x, y_base - 0.34, 0])
        for i, x in enumerate(xs)
    ])

    tag = scope_tag("schematic")
    g = VGroup(heading, key_t_strip, key_t_lbl, key_c_strip, key_c_lbl, same_lbl,
               baseline, groups, brackets, pair_labels, tag)
    g.heading = heading
    g.key_t = VGroup(key_t_strip, key_t_lbl)
    g.key_c = VGroup(key_c_strip, key_c_lbl)
    g.same_lbl = same_lbl
    g.baseline = baseline
    g.groups = groups
    g.brackets = brackets
    g.pair_labels = pair_labels
    g.tag = tag
    g.heights = heights
    g.xs = xs
    g.y_base = y_base
    return g


# ================================================================== SCENES

class S00Hook(SpokenScene):
    """Hook: oblique schematic meadow, thick vs sparse patches, gentle grass sway, comparison bracket."""

    def construct(self):
        meadow = make_oblique_meadow(center=(0, -0.35, 0), width=11.8, height=4.1, seed=11)
        tag = scope_tag("schematic")
        t_sway = ValueTracker(0.0)
        sway_grass(meadow.thick, t_sway, amp=0.10, freq=2.6)
        sway_grass(meadow.sparse, t_sway, amp=0.06, freq=2.6)

        self.add(meadow, tag)
        self.play(t_sway.animate.set_value(1.2), run_time=0.9, rate_func=linear)

        # Track thick patch
        hl_thick = SurroundingRectangle(meadow.thick1, color=PLANT, stroke_width=3.5, buff=0.15, corner_radius=0.15)
        lbl_thick = T("thick patch", size=28, color=PLANT, weight=BOLD).next_to(hl_thick, UP, buff=0.16)
        self.at("thrive")
        self.play(Create(hl_thick), FadeIn(lbl_thick), t_sway.animate.set_value(3.2), run_time=1.3)

        # Track sparse patch
        hl_sparse = SurroundingRectangle(meadow.sparse1, color=SOIL, stroke_width=3.5, buff=0.15, corner_radius=0.15)
        lbl_sparse = T("sparse patch", size=28, color=SOIL, weight=BOLD).next_to(hl_sparse, LEFT, buff=0.28)
        self.at("struggle")
        self.play(Create(hl_sparse), FadeIn(lbl_sparse), t_sway.animate.set_value(5.0), run_time=1.5)

        # Comparison bracket + question
        brk = make_bracket(
            meadow.thick1.get_bottom() + DOWN * 0.14,
            meadow.sparse1.get_bottom() + DOWN * 0.14,
            color=GOLD, depth=0.28, up=False,
        )
        q_lbl = T("what causes the difference?", size=30, color=GOLD, weight=BOLD).next_to(brk, DOWN, buff=0.18)
        self.at("how can we find out")
        self.play(Create(brk), FadeIn(q_lbl), t_sway.animate.set_value(8.0), run_time=1.6)

        self.play(t_sway.animate.set_value(9.5), run_time=1.0, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Field Manipulation Experiments"


class S02G7Test(SpokenScene):
    """Grade 7: recipe-test inset (matching bowls -> ORANGE swap -> cookies + bracket),
    then adjacent meadow pair: add WATER, lift GREEN stems out, GRAY fence blocks 'plant eaters'."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        meadow = make_oblique_meadow(center=(0, -0.75, 0), width=11.4, height=3.5, seed=11)
        self.add(meadow, badge, tag)

        # Recipe test inset
        self.at("testing a recipe")
        panel = RoundedRectangle(corner_radius=0.2, width=8.6, height=3.3,
                                 stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.94).move_to([0.3, -0.15, 0])
        bowl_l = VGroup(
            Arc(radius=0.82, start_angle=PI, angle=PI, color=EQUIP, stroke_width=5, arc_center=[-1.8, -0.05, 0]),
            Line([-2.62, -0.05, 0], [-0.98, -0.05, 0], color=EQUIP, stroke_width=3.5),
        )
        bowl_r = VGroup(
            Arc(radius=0.82, start_angle=PI, angle=PI, color=EQUIP, stroke_width=5, arc_center=[2.4, -0.05, 0]),
            Line([1.58, -0.05, 0], [3.22, -0.05, 0], color=EQUIP, stroke_width=3.5),
        )
        toks_l = VGroup(
            Circle(radius=0.16, color=TEXT, fill_color=TEXT, fill_opacity=0.85).move_to([-2.12, -0.35, 0]),
            Square(side_length=0.28, color=TEXT, fill_color=TEXT, fill_opacity=0.85).move_to([-1.8, -0.35, 0]),
            Triangle(color=TEXT, fill_color=TEXT, fill_opacity=0.85).scale(0.18).move_to([-1.48, -0.35, 0]),
        )
        toks_r = VGroup(
            Circle(radius=0.16, color=TEXT, fill_color=TEXT, fill_opacity=0.85).move_to([2.08, -0.35, 0]),
            Square(side_length=0.28, color=TEXT, fill_color=TEXT, fill_opacity=0.85).move_to([2.4, -0.35, 0]),
            Triangle(color=TEXT, fill_color=TEXT, fill_opacity=0.85).scale(0.18).move_to([2.72, -0.35, 0]),
        )
        lbl_match = T("matching batches", size=28, color=TEXT).move_to([0.3, 1.02, 0])
        inset = VGroup(panel, bowl_l, bowl_r, toks_l, toks_r, lbl_match)
        self.play(FadeIn(inset, shift=UP * 0.25), run_time=0.8)

        # Change one ingredient -> ORANGE token
        self.at("change one ingredient")
        new_tok = Triangle(color=TREAT, fill_color=TREAT, fill_opacity=0.95).scale(0.18).move_to(toks_r[2].get_center())
        lbl_one = T("change one ingredient", size=28, color=TREAT, weight=BOLD).move_to([0.3, 1.02, 0])
        self.play(
            Transform(toks_r[2], new_tok),
            swap(lbl_match, lbl_one, run_time=0.5),
            run_time=0.8,
        )

        # Transform bowls into two finished cookie batches + taste comparison bracket
        self.at("compare the taste")
        cookies_l = VGroup(*[
            Circle(radius=0.28, color=SOIL, fill_color=SOIL, fill_opacity=0.88).move_to([-2.2 + i * 0.42, -0.05 + (i % 2) * 0.16, 0])
            for i in range(3)
        ])
        cookies_r = VGroup(*[
            Circle(radius=0.28, color=TREAT, fill_color=TREAT, fill_opacity=0.88).move_to([2.0 + i * 0.42, -0.05 + (i % 2) * 0.16, 0])
            for i in range(3)
        ])
        brk = make_bracket([-1.8, -0.78, 0], [2.4, -0.78, 0], color=GOLD, depth=0.22, up=False)
        lbl_taste = T("taste comparison", size=28, color=GOLD, weight=BOLD).next_to(brk, DOWN, buff=0.14)
        lbl_batch = T("finished batches", size=28, color=TEXT, weight=BOLD).move_to([0.3, 1.02, 0])
        self.play(
            ReplacementTransform(VGroup(bowl_l, toks_l), cookies_l),
            ReplacementTransform(VGroup(bowl_r, toks_r), cookies_r),
            swap(lbl_one, lbl_batch, run_time=0.45),
            Create(brk),
            FadeIn(lbl_taste),
            run_time=0.9,
        )

        # Clean sequential transition into two adjacent marked meadow plots (no smear/overlap)
        self.at("out in nature")
        plot_l = make_roofed_plot([-2.1, -0.55, 0], w=3.2, h=1.5, outline_color=TREAT, seed=101,
                                  grass_h=0.65, show_roof=False, show_tubing=False)
        plot_r = make_roofed_plot([2.2, -0.55, 0], w=3.2, h=1.5, outline_color=TEXT, seed=102,
                                  grass_h=0.65, show_roof=False, show_tubing=False)
        lbl_unch = T("unchanged patch", size=26, color=TEXT).next_to(plot_r.outline, UP, buff=0.16)
        self.play(
            FadeOut(VGroup(panel, cookies_l, cookies_r, brk, lbl_taste, lbl_batch, meadow)),
            run_time=0.45,
        )
        self.play(
            FadeIn(plot_l), FadeIn(plot_r), FadeIn(lbl_unch),
            run_time=0.45,
        )

        # Adding CYAN water
        self.at("adding")
        lbl_act = T("add water", size=28, color=WATER, weight=BOLD).next_to(plot_l.outline, UP, buff=0.38)
        drops = VGroup(*[
            Dot([-2.9 + i * 0.42, 0.56 - (i % 2) * 0.16, 0], radius=0.075, color=WATER)
            for i in range(5)
        ])
        self.play(FadeIn(lbl_act), FadeIn(drops), run_time=0.35)
        self.play(drops.animate.shift(DOWN * 0.95), run_time=0.55)

        # Removing GREEN stems: clearly lift blades up out of the plot and fade them out
        self.at("removing")
        lbl_rm = T("remove stems", size=28, color=PLANT, weight=BOLD).next_to(plot_l.outline, UP, buff=0.38)
        lifted = VGroup(*[plot_l.grass[i] for i in (1, 3, 6, 8, 11, 13, 16)])
        self.play(FadeOut(drops), swap(lbl_act, lbl_rm, run_time=0.3), run_time=0.35)
        self.play(lifted.animate.shift(UP * 1.05).set_opacity(0.0), run_time=0.55)

        # Keeping something out: restore removed stems, then GRAY mesh fence + 'plant eaters' tag stops outside
        self.at("keeping something out")
        lbl_ex = T("keep something out", size=28, color=EQUIP, weight=BOLD).next_to(plot_l.outline, UP, buff=0.38)
        fence = VGroup(
            Rectangle(width=3.25, height=1.25, stroke_color=EQUIP, stroke_width=3.5, fill_opacity=0).move_to([-2.1, -0.2, 0]),
            *[Line([-3.7 + i * 0.4, -0.82, 0], [-3.7 + i * 0.4, 0.42, 0], color=EQUIP, stroke_width=1.8) for i in range(1, 8)],
        )
        eater_tag = boxed_label("plant eaters", color=EQUIP, size=24, pad=0.14).move_to([-5.65, -0.2, 0])
        self.play(lifted.animate.shift(DOWN * 1.05).set_opacity(1.0), swap(lbl_rm, lbl_ex, run_time=0.3), run_time=0.35)
        self.play(Create(fence), eater_tag.animate.move_to([-5.08, -0.2, 0]), run_time=0.65)
        self.wait(0.2)
        self.play(FadeOut(fence), FadeOut(eater_tag), FadeOut(lbl_ex), run_time=0.45)
        self.finish()


class S03HsPlots(SpokenScene):
    """High school: hop badge 0->1, rain timing cloud+clock, overhead paired plots (+ dimmed 3rd plot),
    zoom to representative pair, GRAY rain-out roofs lower, rain drains down gutters, tubing appears."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        meadow = make_oblique_meadow(center=(0, -0.55, 0), width=11.4, height=3.8, seed=11)
        self.add(meadow, badge, tag)

        # Hop to High school on "maybe rain timing"
        self.at("maybe rain timing")
        cloud = make_cloud_clock(center=(1.6, 2.25, 0))
        cloud_lbl = T("rain timing?", size=28, color=WATER, weight=BOLD).next_to(cloud, RIGHT, buff=0.22)
        hop_badge(self, badge, 1, run_time=0.6)
        self.play(FadeIn(cloud, shift=DOWN * 0.2), FadeIn(cloud_lbl), run_time=0.6)

        # Tilt overhead -> 4 paired plots (+ dimmed GRAY 3rd plot per group), sequential to prevent ghosting/collisions
        self.at("mark out small plots")
        field = make_field_4pairs(assigns=(None, None, None, None), third_open=False, center=(0.0, -0.55, 0))
        lbl_pair = T("nearby pairs · similar soil · buffer strips", size=26, color=TEXT).move_to([0.3, 2.1, 0])
        self.play(
            FadeOut(VGroup(cloud, cloud_lbl, meadow)),
            run_time=0.4,
        )
        self.play(FadeIn(field.bg), FadeIn(lbl_pair), run_time=0.45)
        for pr in field.pairs:
            self.play(FadeIn(pr), run_time=0.55)
        self.play(
            *[Indicate(pr.brk, color=GOLD, scale_factor=1.12) for pr in field.pairs],
            run_time=1.0,
        )
        self.play(
            *[Indicate(pr.p0, color=SOIL, scale_factor=1.03) for pr in field.pairs],
            *[Indicate(pr.p1, color=SOIL, scale_factor=1.03) for pr in field.pairs],
            run_time=1.1,
        )

        # Zoom to representative pair with transparent sloped GRAY rain-out roofs (sequential transition)
        self.at("roof each plot")
        p_left = make_roofed_plot([-2.3, -0.75, 0], w=2.7, h=1.55, outline_color=TEXT, seed=21,
                                  grass_h=0.58, show_roof=True, show_tubing=False)
        p_right = make_roofed_plot([1.4, -0.75, 0], w=2.7, h=1.55, outline_color=TEXT, seed=22,
                                   grass_h=0.58, show_roof=True, show_tubing=False)
        third = Rectangle(width=1.45, height=1.85, stroke_color=EQUIP, stroke_width=1.8,
                          fill_color=SOIL, fill_opacity=0.12).move_to([4.6, -0.72, 0]).set_stroke(opacity=0.45)
        third.layout_ok = True
        p_left.roof.shift(UP * 1.1)
        p_right.roof.shift(UP * 1.1)
        lbl_roof = T("rain-out roofs (block rain)", size=26, color=EQUIP, weight=BOLD).move_to([-0.45, 2.42, 0])
        self.play(FadeOut(VGroup(field, lbl_pair)), run_time=0.35)
        self.play(
            FadeIn(VGroup(p_left.soil, p_left.grass, p_left.outline)),
            FadeIn(VGroup(p_right.soil, p_right.grass, p_right.outline)),
            FadeIn(third),
            FadeIn(lbl_roof),
            run_time=0.45,
        )
        self.play(
            p_left.roof.animate.shift(DOWN * 1.1),
            p_right.roof.animate.shift(DOWN * 1.1),
            run_time=0.8,
        )

        # Rain drops hit sloped roofs and drain down gutters into buffer strip
        self.at("block rain")
        drops_l = VGroup(*[Dot([-3.1 + i * 0.52, 1.82, 0], radius=0.065, color=WATER) for i in range(4)])
        drops_r = VGroup(*[Dot([0.6 + i * 0.52, 1.82, 0], radius=0.065, color=WATER) for i in range(4)])
        self.play(FadeIn(drops_l), FadeIn(drops_r), run_time=0.2)
        self.play(
            drops_l.animate.move_to([p_left.gutter_x, p_left.gutter_top_y, 0]),
            drops_r.animate.move_to([p_right.gutter_x, p_right.gutter_top_y, 0]),
            run_time=0.65,
        )
        self.play(
            drops_l.animate.shift(DOWN * 1.35),
            drops_r.animate.shift(DOWN * 1.35),
            run_time=0.5,
        )
        self.play(FadeOut(drops_l), FadeOut(drops_r), run_time=0.2)

        # Add identical irrigation tubing (no water flowing yet)
        self.at("supply water ourselves")
        t_left = make_roofed_plot([-2.3, -0.75, 0], w=2.7, h=1.55, show_roof=False, show_tubing=True).tube
        t_right = make_roofed_plot([1.4, -0.75, 0], w=2.7, h=1.55, show_roof=False, show_tubing=True).tube
        lbl_tube = T("identical irrigation tubing", size=26, color=EQUIP, weight=BOLD).move_to([-0.45, 2.05, 0])
        self.play(FadeIn(t_left), FadeIn(t_right), swap(lbl_roof, lbl_tube, run_time=0.4), run_time=0.7)
        self.finish()


class S04HsAssign(SpokenScene):
    """High school: coin flip in each pair assigns ORANGE/PURPLE; random assignment prevents picking
    healthiest patches; hidden soil differences appear across both; replication highlights all pairs."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        rng = np.random.default_rng(7)
        # Mixed chosen positions: (left=ORANGE, right=ORANGE, right=ORANGE, left=ORANGE)
        assigns = [0, 1, 1, 0]
        field = make_field_4pairs(assigns=(None, None, None, None), third_open=False, center=(0.0, -0.55, 0))
        # Keep translucent GRAY rain-out roofs visible over every paired plot (never over the dimmed 3rd plot)
        for pr in field.pairs:
            for plot_rect in (pr.p0, pr.p1):
                roof_ov = VGroup(
                    Rectangle(width=plot_rect.width + 0.06, height=plot_rect.height + 0.06,
                              stroke_color=EQUIP, stroke_width=1.6, fill_color=EQUIP, fill_opacity=0.16)
                    .move_to(plot_rect.get_center()),
                    Line(plot_rect.get_corner(UL) + UP * 0.03,
                         plot_rect.get_corner(UR) + UP * 0.03,
                         color=EQUIP, stroke_width=3.2),
                )
                roof_ov.layout_ok = True
                pr.add(roof_ov)
        # Make a slight starting grass-health difference visible in pair 0 so the coin flip ignores it
        field.pairs[0].g0.scale(1.18, about_point=field.pairs[0].p0.get_center())
        field.pairs[0].g1.scale(0.84, about_point=field.pairs[0].p1.get_center())
        self.add(field, badge, tag)

        # Flip coin above each pair in turn
        self.at("flip a coin")
        for i, pr in enumerate(field.pairs):
            coin_c = pr.p0.get_center() * 0.5 + pr.p1.get_center() * 0.5 + UP * 0.1
            coin = Circle(radius=0.34, color=GOLD, stroke_width=4.5, fill_color=GOLD, fill_opacity=0.32).move_to(coin_c)
            divider = Line(coin_c + UP * 0.24, coin_c + DOWN * 0.24, color=TEXT, stroke_width=2.5)
            cg = VGroup(coin, divider)
            self.play(FadeIn(cg), run_time=0.22)
            self.play(cg.animate.stretch_to_fit_width(0.08), run_time=0.28)
            pick = assigns[i]
            self.play(cg.animate.stretch_to_fit_width(0.68), run_time=0.28)
            c0 = TREAT if pick == 0 else CTRL
            c1 = CTRL if pick == 0 else TREAT
            self.play(
                pr.p0.animate.set_stroke(color=c0, width=4.2),
                pr.p1.animate.set_stroke(color=c1, width=4.2),
                FadeOut(cg),
                run_time=0.36,
            )

        # Label "random assignment"
        self.at("random assignment")
        lbl_ra = T("random assignment", size=30, color=GOLD, weight=BOLD).move_to([0.45, 2.2, 0])
        self.play(FadeIn(lbl_ra), run_time=0.5)
        self.play(
            *[Indicate(pr.brk, color=GOLD, scale_factor=1.10) for pr in field.pairs],
            run_time=1.3,
        )

        # Focus briefly on pair 0 (slightly different starting grass patches) while dimming the rest of the field
        self.at("healthiest patches")
        lbl_no_pick = T("coin chooses, not grass health", size=26, color=TEXT).move_to([0.45, 2.2, 0])
        pair0 = field.pairs[0]
        others = VGroup(field.bg, field.pairs[1], field.pairs[2], field.pairs[3])
        pair0_orig = pair0.get_center().copy()
        self.play(
            swap(lbl_ra, lbl_no_pick, run_time=0.4),
            FadeOut(others),
            pair0.animate.scale(1.42).move_to([0.0, -0.35, 0]),
            run_time=1.05,
        )
        # Highlight both grass heights so the viewer sees the coin ignored the taller patch
        self.play(
            Indicate(pair0.g0, color=PLANT, scale_factor=1.18),
            Indicate(pair0.g1, color=PLANT, scale_factor=1.12),
            run_time=1.0,
        )
        # Return pair 0 to the full 4-pair field before hidden soil differences
        self.play(
            pair0.animate.scale(1.0 / 1.42).move_to(pair0_orig),
            FadeIn(others),
            run_time=0.95,
        )

        # Hidden soil differences visibly distributed across both ORANGE and PURPLE plots
        self.at("hidden soil differences")
        lbl_soil = T("hidden soil differences", size=26, color=SOIL, weight=BOLD).move_to([0.45, 2.2, 0])
        soil_hl = []
        soil_ops = [
            (0.14, 0.34), (0.36, 0.16), (0.28, 0.14), (0.16, 0.38),
        ]
        for i, pr in enumerate(field.pairs):
            op0, op1 = soil_ops[i]
            soil_hl.append(pr.p0.animate.set_fill(SOIL, opacity=op0))
            soil_hl.append(pr.p1.animate.set_fill(SOIL, opacity=op1))
            for d_grp, base_op in ((pr.d0, op0), (pr.d1, op1)):
                for dot in d_grp:
                    soil_hl.append(dot.animate.set_opacity(min(0.98, base_op + 0.48 + rng.uniform(0.0, 0.16))).scale(1.55))
        self.play(swap(lbl_no_pick, lbl_soil, run_time=0.4), *soil_hl, run_time=1.6)

        # Replication: highlight every pair outline in turn
        self.at("replication")
        lbl_rep = T("replication (many pairs)", size=30, color=GOLD, weight=BOLD).move_to([0.3, 2.2, 0])
        self.play(swap(lbl_soil, lbl_rep, run_time=0.4), run_time=0.4)
        for pr in field.pairs:
            box = SurroundingRectangle(VGroup(pr.p0, pr.p1), color=GOLD, stroke_width=3.5, buff=0.10, corner_radius=0.1)
            self.play(Create(box), run_time=0.28)
            self.play(FadeOut(box), run_time=0.18)

        self.finish()


class S05HsControl(SpokenScene):
    """High school: synchronized equal-area watering strips drive tubing drops & rising volume bars
    to the exact same final water volume; label 'treatment' (ORANGE) and 'control' (PURPLE)."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        p_t = make_roofed_plot([-2.8, 0.35, 0], w=2.9, h=1.35, outline_color=TREAT, seed=31,
                               grass_h=0.52, show_roof=True, show_tubing=True)
        p_c = make_roofed_plot([2.8, 0.35, 0], w=2.9, h=1.35, outline_color=CTRL, seed=32,
                               grass_h=0.52, show_roof=True, show_tubing=True)

        # Two equal-area schedule strips beneath plots
        s_t = make_schedule_strip([-2.8, -1.65, 0], width=3.4, height=0.62, kind="treat", outline_color=TREAT)
        s_c = make_schedule_strip([2.8, -1.65, 0], width=3.4, height=0.62, kind="ctrl", outline_color=CTRL)

        # Time tracker t in [0, 1]
        t_val = ValueTracker(0.0)

        def integrated_frac(kind, t):
            ints = pulse_positions(kind)
            total = sum(w for _, w in ints)
            got = sum(max(0.0, min(t, s + w) - s) for s, w in ints)
            return got / total

        def make_gauge(center_x, kind, color):
            y0 = -2.95
            gw, gh = 2.2, 0.34
            bg = Rectangle(width=gw, height=gh, stroke_color=color, stroke_width=2.5,
                           fill_color=BG, fill_opacity=0.8).move_to([center_x, y0, 0])

            def _fill():
                f = max(0.005, integrated_frac(kind, t_val.get_value()))
                r = Rectangle(width=gw * f, height=gh - 0.06, stroke_width=0,
                              fill_color=WATER, fill_opacity=0.88)
                r.move_to([bg.get_left()[0] + r.width / 2, y0, 0])
                return r

            return VGroup(bg, always_redraw(_fill))

        g_t = make_gauge(-2.8, "treat", TREAT)
        g_c = make_gauge(2.8, "ctrl", CTRL)

        # Cursor lines sweeping across strips
        cur_t = always_redraw(lambda: Line(
            [s_t.frame.get_left()[0] + t_val.get_value() * s_t.frame.width, s_t.frame.get_bottom()[1], 0],
            [s_t.frame.get_left()[0] + t_val.get_value() * s_t.frame.width, s_t.frame.get_top()[1], 0],
            color=TEXT, stroke_width=3,
        ))
        cur_c = always_redraw(lambda: Line(
            [s_c.frame.get_left()[0] + t_val.get_value() * s_c.frame.width, s_c.frame.get_bottom()[1], 0],
            [s_c.frame.get_left()[0] + t_val.get_value() * s_c.frame.width, s_c.frame.get_top()[1], 0],
            color=TEXT, stroke_width=3,
        ))

        def in_pulse(kind, t):
            return any(s <= t <= s + w for s, w in pulse_positions(kind))

        def make_drops(plot_obj, kind):
            def _mk():
                t = t_val.get_value()
                active = in_pulse(kind, t)
                phase = (t * 14.0) % 1.0
                # Always return 4 positioned dots (opacity 0 when inactive) so Manim never
                # renders an empty VGroup artifact at (0, 0, 0).
                return VGroup(*[
                    Dot([plot_obj.outline.get_center()[0] + dx,
                         plot_obj.tube_y - 0.12 - phase * 0.72, 0],
                        radius=0.068 if kind == "treat" else 0.05, color=WATER)
                    .set_opacity(1.0 if active else 0.0)
                    for dx in np.linspace(-0.85, 0.85, 4)
                ])
            return always_redraw(_mk)

        d_t = make_drops(p_t, "treat")
        d_c = make_drops(p_c, "ctrl")

        self.add(p_t, p_c, s_t, s_c, g_t, g_c, cur_t, cur_c, d_t, d_c, badge, tag)

        # Sweep watering steadily across the full scene so drops, cursors, and gauges stay active
        self.at("same total water")
        lbl_same = T("same total water", size=26, color=WATER, weight=BOLD).move_to([0.0, -2.38, 0])
        self.play(t_val.animate.set_value(0.28), FadeIn(lbl_same), run_time=1.35, rate_func=linear)

        self.at("only rainfall timing differs")
        lbl_diff = T("only rainfall timing differs", size=28, color=GOLD, weight=BOLD).move_to([0.3, 2.42, 0])
        self.play(
            FadeIn(lbl_diff),
            t_val.animate.set_value(0.56),
            run_time=2.4, rate_func=linear,
        )
        self.play(
            Indicate(s_t.pulses, color=TREAT, scale_factor=1.08),
            Indicate(s_c.pulses, color=CTRL, scale_factor=1.08),
            run_time=0.95,
        )

        self.at("treatment")
        lbl_tr = T("treatment", size=30, color=TREAT, weight=BOLD).move_to([-2.8, 2.08, 0])
        self.play(FadeOut(lbl_diff), run_time=0.25)
        self.play(
            FadeIn(lbl_tr),
            t_val.animate.set_value(0.80),
            run_time=2.3, rate_func=linear,
        )

        self.at("control")
        lbl_ct = T("control", size=30, color=CTRL, weight=BOLD).move_to([2.8, 2.08, 0])
        self.play(
            FadeIn(lbl_ct),
            t_val.animate.set_value(1.0),
            run_time=2.4, rate_func=linear,
        )
        self.finish()


class S06HsUses(SpokenScene):
    """High school: shrink meadow pair slightly, pop in 3 small schematic job objects one per clause."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        p_t = make_roofed_plot([-2.1, -0.45, 0], w=2.2, h=1.25, outline_color=TREAT, seed=31, grass_h=0.48)
        p_c = make_roofed_plot([1.4, -0.45, 0], w=2.2, h=1.25, outline_color=CTRL, seed=32, grass_h=0.48)
        pair = VGroup(p_t, p_c)
        self.add(pair, badge, tag)

        self.play(pair.animate.scale(0.68).move_to([-2.6, -0.55, 0]), run_time=0.55)

        # 1. Crop scientist — fertilizer bag
        self.at("crop scientists")
        bag = VGroup(
            RoundedRectangle(corner_radius=0.14, width=1.6, height=1.8, stroke_color=TEXT,
                             stroke_width=3, fill_color=SOIL, fill_opacity=0.32),
            T("fertilizers", size=22, color=TEXT),
        )
        lbl1 = T("crop scientist", size=28, color=GOLD, weight=BOLD).next_to(bag, DOWN, buff=0.22)
        obj1 = VGroup(bag, lbl1).move_to([3.3, -0.25, 0])
        self.play(FadeIn(obj1, shift=UP * 0.2), run_time=0.5)

        # 2. Wildlife ecologist — mesh barrier
        self.at("wildlife ecologists")
        mesh = VGroup(
            Rectangle(width=1.8, height=1.4, stroke_color=EQUIP, stroke_width=3, fill_opacity=0),
            *[Line([-0.6 + i * 0.4, -0.7, 0], [-0.6 + i * 0.4, 0.7, 0], color=EQUIP, stroke_width=1.8) for i in range(4)],
            *[Line([-0.9, -0.35 + i * 0.35, 0], [0.9, -0.35 + i * 0.35, 0], color=EQUIP, stroke_width=1.8) for i in range(3)],
        )
        tag2 = boxed_label("predator effects", color=TEXT, size=22, pad=0.12).next_to(mesh, UP, buff=0.16)
        lbl2 = T("wildlife ecologist", size=28, color=GOLD, weight=BOLD).next_to(mesh, DOWN, buff=0.22)
        obj2 = VGroup(mesh, tag2, lbl2).move_to([3.3, -0.25, 0])
        self.play(swap(obj1, obj2, run_time=0.55), run_time=0.55)

        # 3. Restoration ecologist — seed tray
        self.at("restoration ecologists")
        tray = VGroup(
            Rectangle(width=2.1, height=1.1, stroke_color=SOIL, stroke_width=3, fill_color=SOIL, fill_opacity=0.28),
            *[Dot([-0.65 + (i % 3) * 0.65, 0.24 - (i // 3) * 0.48, 0], radius=0.12, color=PLANT) for i in range(6)],
        )
        lbl3 = T("restoration ecologist", size=28, color=GOLD, weight=BOLD).next_to(tray, DOWN, buff=0.22)
        obj3 = VGroup(tray, lbl3).move_to([3.3, -0.25, 0])
        self.play(swap(obj2, obj3, run_time=0.55), run_time=0.55)

        self.wait(0.8)
        self.play(FadeOut(obj3), pair.animate.scale(1 / 0.68).move_to([0.0, -0.45, 0]), run_time=0.6)
        self.finish()


class S07ColMeasure(SpokenScene):
    """College: hop badge 1->2, pair brackets across 4 pairs, zoom to one pair, growing clock & new growth
    above dashed start line, clip new growth, dry (CYAN moisture leaves), balance-scale weigh, transform to bars."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        field = make_field_4pairs(assigns=(0, 1, 1, 0), third_open=False, center=(0.0, -0.55, 0))
        self.add(field, badge, tag)

        # Hop to College on "each pair gives"
        self.at("each pair gives")
        hop_badge(self, badge, 2, run_time=0.6)
        for pr in field.pairs:
            hl = SurroundingRectangle(VGroup(pr.p0, pr.p1), color=GOLD, stroke_width=3.2, buff=0.08, corner_radius=0.08)
            self.play(Create(hl), run_time=0.22)
            self.play(FadeOut(hl), run_time=0.14)

        # Zoom to one pair with growth clock and start-height line
        self.at("after equal growing time")
        p_t = make_roofed_plot([-2.8, -0.25, 0], w=2.8, h=1.88, outline_color=TREAT, seed=51,
                               grass_h=0.45, show_roof=False, show_tubing=False)
        p_c = make_roofed_plot([2.8, -0.25, 0], w=2.8, h=1.88, outline_color=CTRL, seed=52,
                               grass_h=0.45, show_roof=False, show_tubing=False)
        start_y = p_t.ground_y + 0.56
        dash_l = DashedLine([p_t.outline.get_left()[0], start_y, 0], [p_t.outline.get_right()[0], start_y, 0],
                            color=GOLD, stroke_width=2.5)
        dash_r = DashedLine([p_c.outline.get_left()[0], start_y, 0], [p_c.outline.get_right()[0], start_y, 0],
                            color=GOLD, stroke_width=2.5)
        clk_c = np.array([0.0, 1.95, 0])
        clk_ring = Circle(radius=0.42, color=TEXT, stroke_width=3).move_to(clk_c)
        clk_hand = Line(clk_c, clk_c + UP * 0.32, color=GOLD, stroke_width=3.5)
        clk_lbl = T("start of growth period", size=24, color=GOLD).next_to(clk_ring, UP, buff=0.14)

        self.play(FadeOut(field), run_time=0.25)
        self.play(
            FadeIn(p_t), FadeIn(p_c), Create(dash_l), Create(dash_r),
            FadeIn(VGroup(clk_ring, clk_hand, clk_lbl)),
            run_time=0.45,
        )

        # New GREEN growth rises above start line
        new_t = make_grass_patch([-2.8, start_y, 0], w=2.0, h=0.05, density=14, blade_h=0.52, seed=61)
        new_c = make_grass_patch([2.8, start_y, 0], w=2.0, h=0.05, density=14, blade_h=0.92, seed=62)
        self.play(
            Rotate(clk_hand, angle=-TAU * 0.75, about_point=clk_c),
            GrowFromEdge(new_t, DOWN),
            GrowFromEdge(new_c, DOWN),
            run_time=0.95,
        )

        # Clip new growth from equal-area squares into matching trays spaced clearly below the soil slabs
        self.at("clip just the new growth")
        sq_t = Square(side_length=1.06, stroke_color=GOLD, stroke_width=3.5, fill_opacity=0.0).move_to([-2.8, start_y + 0.50, 0])
        sq_c = Square(side_length=1.06, stroke_color=GOLD, stroke_width=3.5, fill_opacity=0.0).move_to([2.8, start_y + 0.50, 0])
        eq_lbl = T("equal area", size=24, color=GOLD, weight=BOLD).move_to([0.0, start_y + 0.50, 0])
        tray_t = VGroup(
            Line([-3.75, -2.18, 0], [-3.75, -2.48, 0], color=TREAT, stroke_width=3.5),
            Line([-3.75, -2.48, 0], [-1.85, -2.48, 0], color=TREAT, stroke_width=3.5),
            Line([-1.85, -2.48, 0], [-1.85, -2.18, 0], color=TREAT, stroke_width=3.5),
        )
        tray_c = VGroup(
            Line([1.85, -2.18, 0], [1.85, -2.48, 0], color=CTRL, stroke_width=3.5),
            Line([1.85, -2.48, 0], [3.75, -2.48, 0], color=CTRL, stroke_width=3.5),
            Line([3.75, -2.48, 0], [3.75, -2.18, 0], color=CTRL, stroke_width=3.5),
        )
        self.play(
            FadeOut(VGroup(clk_ring, clk_hand, clk_lbl)),
            Create(sq_t), Create(sq_c), FadeIn(eq_lbl),
            FadeIn(tray_t), FadeIn(tray_c),
            run_time=0.55,
        )
        self.play(
            new_t.animate.scale(0.55).move_to([-2.8, -2.26, 0]),
            new_c.animate.scale(0.55).move_to([2.8, -2.26, 0]),
            run_time=0.85,
        )

        # Dry (clearly visible CYAN moisture leaving), weigh on balance scale, then transition cleanly to bars
        self.at("dry and weigh")
        moist = VGroup(
            *[Dot([-3.2 + i * 0.4, -1.92, 0], radius=0.075, color=WATER) for i in range(3)],
            *[Dot([2.4 + i * 0.4, -1.92, 0], radius=0.075, color=WATER) for i in range(3)],
        )
        dry_lbl = T("dry off water", size=24, color=WATER, weight=BOLD).move_to([0.0, -2.05, 0])
        self.play(FadeIn(moist), FadeIn(dry_lbl), run_time=0.25)
        self.play(moist.animate.shift(UP * 0.95).set_opacity(0.0), run_time=0.55)

        # Clear plots/squares and show a simple balance scale with the dried bundles tilting toward control
        fulcrum = Polygon([-0.32, -1.95, 0], [0.32, -1.95, 0], [0.0, -1.35, 0],
                          stroke_color=EQUIP, stroke_width=3, fill_color=EQUIP, fill_opacity=0.35)
        beam = Line([-2.2, -1.35, 0], [2.2, -1.35, 0], color=EQUIP, stroke_width=5)
        pan_l = Line([-2.7, -1.35, 0], [-1.7, -1.35, 0], color=TREAT, stroke_width=4)
        pan_r = Line([1.7, -1.35, 0], [2.7, -1.35, 0], color=CTRL, stroke_width=4)
        scale_grp = VGroup(fulcrum, beam, pan_l, pan_r)
        weigh_lbl = T("weigh dry growth", size=26, color=GOLD, weight=BOLD).move_to([0.0, 0.35, 0])

        self.play(
            FadeOut(VGroup(p_t, p_c, dash_l, dash_r, sq_t, sq_c, eq_lbl, tray_t, tray_c, dry_lbl, moist)),
            FadeIn(scale_grp), FadeIn(weigh_lbl),
            new_t.animate.move_to([-2.2, -1.14, 0]),
            new_c.animate.move_to([2.2, -1.14, 0]),
            run_time=0.55,
        )
        # Tilt beam down slightly toward the heavier control side
        tilt_ang = -0.16
        self.play(
            Rotate(beam, angle=tilt_ang, about_point=[0.0, -1.35, 0]),
            pan_l.animate.shift(UP * 0.34),
            new_t.animate.shift(UP * 0.34),
            pan_r.animate.shift(DOWN * 0.34),
            new_c.animate.shift(DOWN * 0.34),
            run_time=0.55,
        )

        # Clean sequential transition to dry-weight paired bars (no overlapping fade)
        self.play(FadeOut(VGroup(scale_grp, weigh_lbl, new_t, new_c)), run_time=0.35)
        heading = T("Dry weight of new growth", size=32, color=TEXT, weight=BOLD).move_to([0.3, 2.15, 0])
        y_base = -1.75
        baseline = Line([-3.8, y_base, 0], [3.8, y_base, 0], color=TEXT, stroke_width=3)
        bars = make_paired_bars(0.0, y_base, 0.52, 0.86, bw=1.1, gap=0.62, max_h=2.7)
        lbl_t = T("treatment", size=26, color=TREAT, weight=BOLD).next_to(bars.treat, DOWN, buff=0.18)
        lbl_c = T("control", size=26, color=CTRL, weight=BOLD).next_to(bars.ctrl, DOWN, buff=0.18)
        self.play(
            FadeIn(heading), Create(baseline),
            GrowFromEdge(bars.treat, DOWN),
            GrowFromEdge(bars.ctrl, DOWN),
            FadeIn(lbl_t), FadeIn(lbl_c),
            run_time=0.7,
        )
        self.finish()


class S08ColPredict(SpokenScene):
    """College: exact 3-group paired bar display + schedule keys + question card (held into pause)."""

    def construct(self):
        badge = level_badge(2)
        disp = build_predict_display(y_base=-1.65)
        self.add(badge, disp.heading, disp.key_t, disp.key_c, disp.same_lbl,
                 disp.baseline, disp.pair_labels, disp.tag)

        # Grow the three paired bar groups from the zero baseline as narration opens
        self.play(
            *[GrowFromEdge(grp, DOWN) for grp in disp.groups],
            run_time=1.8,
        )

        # Draw each pair's comparison bracket as narration proceeds
        self.at("gain less")
        for brk in disp.brackets:
            self.play(Create(brk), run_time=0.85)

        self.at("what does that suggest")
        q = question_card("What does this suggest?", y=-2.95, color=GOLD, size=32)
        self.play(FadeIn(q), run_time=0.7)
        self.finish()


class S09ColPause(PredictPause):
    QUESTION = "What does this suggest?"
    CARD = {"y": -2.95, "size": 32}
    RING_AT = (5.95, -2.42, 0)
    SECONDS = 4.5

    def backdrop(self):
        disp = build_predict_display(y_base=-1.65)
        return disp


class S10ColAnswer(SpokenScene):
    """College: highlight the two shorter-ORANGE brackets, pulse 'same total water', add more schematic
    pairs with a sweeping dot, then shrink and bring back the meadow + 'rain timing?' among faint '?'."""

    def construct(self):
        badge = level_badge(2)
        disp = build_predict_display(y_base=-1.65)
        self.add(badge, disp)

        self.at("grew less")
        self.play(
            disp.brackets[0].animate.set_color(GOLD),
            disp.brackets[1].animate.set_color(GOLD),
            Indicate(disp.groups[0].treat, color=TREAT, scale_factor=1.06),
            Indicate(disp.groups[1].treat, color=TREAT, scale_factor=1.06),
            run_time=1.0,
        )

        self.at("total water was equal")
        self.play(
            Indicate(disp.same_lbl, color=WATER, scale_factor=1.18),
            Indicate(disp.key_t[0], color=TREAT, scale_factor=1.08),
            Indicate(disp.key_c[0], color=CTRL, scale_factor=1.08),
            run_time=1.0,
        )

        # Add 5 more schematic pairs along the row (total 8 pairs: 6 shorter ORANGE, 2 equal)
        self.at("the more pairs agree")
        y_base = -1.65
        all_heights = [(0.52, 0.88), (0.48, 0.82), (0.76, 0.74),
                       (0.46, 0.85), (0.50, 0.80), (0.44, 0.86),
                       (0.72, 0.75), (0.49, 0.84)]
        xs8 = np.linspace(-5.25, 5.25, 8)
        new_groups = VGroup()
        new_brackets = VGroup()
        for x, (ht, hc) in zip(xs8, all_heights):
            g8 = make_paired_bars(x, y_base, ht, hc, bw=0.40, gap=0.10, max_h=2.3)
            b8 = make_bracket(
                [g8.treat.get_center()[0], max(g8.treat.get_top()[1], g8.ctrl.get_top()[1]) + 0.08, 0],
                [g8.ctrl.get_center()[0], max(g8.treat.get_top()[1], g8.ctrl.get_top()[1]) + 0.08, 0],
                color=GOLD if ht < hc - 0.05 else TEXT, depth=0.14, up=True,
            )
            new_groups.add(g8)
            new_brackets.add(b8)

        self.play(
            FadeOut(disp.pair_labels),
            ReplacementTransform(disp.groups, new_groups),
            ReplacementTransform(disp.brackets, new_brackets),
            run_time=0.9,
        )

        dot = Dot(new_brackets[0].get_top() + UP * 0.14, radius=0.10, color=GOLD)
        self.play(FadeIn(dot), run_time=0.2)
        self.play(
            dot.animate.move_to(new_brackets[-1].get_top() + UP * 0.14),
            run_time=1.4, rate_func=linear,
        )
        self.play(FadeOut(dot), run_time=0.2)

        # Return meadow + 'rain timing?' cloud among faint unlabeled '?'
        # Scale the full-size meadow proportionally so all grass clumps stay anchored to the TAN soil slab.
        self.at("each experiment like this")
        meadow = make_oblique_meadow(center=(0, -0.55, 0), width=11.6, height=3.8, seed=11)
        meadow.scale(7.4 / 11.6).move_to([-1.6, -1.05, 0])
        cloud = make_cloud_clock(center=(3.6, 0.2, 0))
        cloud_lbl = T("rain timing?", size=28, color=WATER, weight=BOLD).next_to(cloud, DOWN, buff=0.18)
        qs = VGroup(
            T("?", size=38, color=EQUIP).set_opacity(0.42).move_to([2.4, -1.25, 0]),
            T("?", size=38, color=EQUIP).set_opacity(0.42).move_to([4.1, -1.55, 0]),
            T("?", size=38, color=EQUIP).set_opacity(0.42).move_to([5.2, -0.55, 0]),
        )
        self.play(
            FadeOut(VGroup(disp.heading, disp.key_t, disp.key_c, disp.same_lbl,
                           disp.baseline, new_groups, new_brackets)),
            run_time=0.35,
        )
        self.play(
            FadeIn(meadow), FadeIn(cloud), FadeIn(cloud_lbl), FadeIn(qs),
            run_time=0.55,
        )
        self.finish()


class S11GradRoofs(SpokenScene):
    """Graduate: hop badge 2->3, shadow & warm-air strokes under GRAY roof ('possible'), rewind to reveal
    open-to-rain PURPLE dashed plot, isolate open vs sheltered control, swap similar vs different bars."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        p_t = make_roofed_plot([-2.3, -0.55, 0], w=2.9, h=1.45, outline_color=TREAT, seed=71)
        p_c = make_roofed_plot([2.3, -0.55, 0], w=2.9, h=1.45, outline_color=CTRL, seed=72)
        self.add(p_t, p_c, badge, tag)

        # Hop to Graduate on "roofs might shade"
        self.at("roofs might shade")
        hop_badge(self, badge, 3, run_time=0.6)

        # Moving shadow band & rising wavy warm-air strokes under BOTH roofs ('possible')
        def make_warm_waves(cx, base_y):
            waves = VGroup()
            for dx in (-0.65, 0.0, 0.65):
                pts = [
                    [cx + dx + 0.07 * np.sin(k * 1.4), base_y + k * 0.14, 0]
                    for k in range(6)
                ]
                w_line = VMobject(color=TREAT, stroke_width=2.8)
                w_line.set_points_smoothly(pts)
                tip = Polygon(
                    pts[-1] + np.array([0, 0.11, 0]),
                    pts[-1] + np.array([-0.06, -0.01, 0]),
                    pts[-1] + np.array([0.06, -0.01, 0]),
                    stroke_width=0, fill_color=TREAT, fill_opacity=0.95,
                )
                waves.add(VGroup(w_line, tip))
            return waves

        shadow_t = Rectangle(width=2.1, height=0.68, stroke_width=0,
                             fill_color=BLACK, fill_opacity=0.42).move_to([-2.45, -0.78, 0])
        shadow_c = Rectangle(width=2.1, height=0.68, stroke_width=0,
                             fill_color=BLACK, fill_opacity=0.42).move_to([2.15, -0.78, 0])
        warm_t = make_warm_waves(-2.3, -0.82)
        warm_c = make_warm_waves(2.3, -0.82)
        lbl_poss = T("shade or warming? (possible)", size=26, color=GOLD, weight=BOLD).move_to([0.3, 2.0, 0])
        self.play(
            FadeIn(shadow_t), FadeIn(shadow_c),
            FadeIn(warm_t), FadeIn(warm_c),
            FadeIn(lbl_poss),
            run_time=0.55,
        )
        self.play(
            shadow_t.animate.shift(RIGHT * 0.34),
            shadow_c.animate.shift(RIGHT * 0.34),
            warm_t.animate.shift(UP * 0.52),
            warm_c.animate.shift(UP * 0.52),
            run_time=1.1,
        )

        # Rewind to 4 three-plot groups with RANDOMIZED open-plot positions (not all rightmost column)
        self.at("from the start")
        lbl_open = T("open plot (natural rain)", size=26, color=CTRL, weight=BOLD).move_to([0.3, 2.05, 0])
        self.play(
            FadeOut(VGroup(p_t, p_c, shadow_t, shadow_c, warm_t, warm_c, lbl_poss)),
            run_time=0.35,
        )
        bg = RoundedRectangle(corner_radius=0.22, width=11.6, height=4.55,
                              stroke_color=SOIL, stroke_width=2.5, fill_color=SOIL, fill_opacity=0.16).move_to([0.0, -0.65, 0])
        bg.layout_ok = True
        offsets = [(-2.95, 1.05), (2.75, 1.05), (-2.95, -1.05), (2.75, -1.05)]
        open_slots = [2, 0, 1, 2]  # mixed columns: right, left, middle, right
        assigns_roof = [(0, 1), (1, 0), (1, 0), (0, 1)]
        pw, ph, gap = 1.22, 1.22, 0.24
        groups_all = VGroup()
        open_rects = []
        roofed_rects = []
        for gi, (ox, oy) in enumerate(offsets):
            gc = np.array([ox, -0.65 + oy, 0])
            slot_rects = []
            slot_grass = []
            for si in range(3):
                sx = gc[0] + (si - 1) * (pw + gap)
                rc = Rectangle(width=pw, height=ph, stroke_color=EQUIP, stroke_width=2.0,
                               fill_color=SOIL, fill_opacity=0.18).move_to([sx, gc[1], 0])
                rc.layout_ok = True
                gr = make_grass_patch([sx, gc[1] - 0.1, 0], w=pw * 0.72, h=ph * 0.55,
                                      density=9, blade_h=0.25, seed=110 + gi * 7 + si)
                slot_rects.append(rc)
                slot_grass.append(gr)
            groups_all.add(VGroup(*slot_rects, *slot_grass))
            open_rects.append((slot_rects[open_slots[gi]], slot_grass[open_slots[gi]]))
            rem = [slot_rects[k] for k in range(3) if k != open_slots[gi]]
            roofed_rects.append((rem[0], rem[1], assigns_roof[gi]))

        self.play(FadeIn(bg), FadeIn(groups_all), FadeIn(lbl_open), run_time=0.45)

        # Quick rewind/draw: pick open plot randomly in each group (dashed PURPLE outline), then assign roofed pair
        open_dashes = VGroup()
        draw_anims = []
        for rc, _ in open_rects:
            dash_rc = DashedVMobject(
                Rectangle(width=pw, height=ph, stroke_color=CTRL, stroke_width=3.6).move_to(rc.get_center()),
                num_dashes=20,
            )
            open_dashes.add(dash_rc)
            draw_anims.append(rc.animate.set_stroke(opacity=0.0).set_fill(SOIL, opacity=0.28))
        self.play(*draw_anims, Create(open_dashes), run_time=0.75)

        assign_anims = []
        for r0, r1, (a0, a1) in roofed_rects:
            assign_anims.append(r0.animate.set_stroke(color=TREAT if a0 == 0 else CTRL, width=3.5))
            assign_anims.append(r1.animate.set_stroke(color=TREAT if a1 == 0 else CTRL, width=3.5))
        self.play(*assign_anims, run_time=0.65)

        # Natural CYAN rain falling continuously on all four randomized open plots
        t_rain1 = ValueTracker(0.0)
        def _field_rain():
            ph_val = (t_rain1.get_value() * 3.0) % 1.0
            drops = []
            for rc, _ in open_rects:
                for dx in (-0.30, 0.0, 0.30):
                    drops.append(Dot(
                        [rc.get_center()[0] + dx, rc.get_top()[1] + 0.18 - ph_val * 1.15, 0],
                        radius=0.055, color=WATER,
                    ).set_opacity(0.92 * (1.0 - 0.3 * ph_val)))
            return VGroup(*drops)
        rain_field = always_redraw(_field_rain)
        self.add(rain_field)
        self.play(t_rain1.animate.set_value(1.0), run_time=2.2, rate_func=linear)

        # Isolate one open plot beside one sheltered control (clean sequential transition)
        self.at("compare those")
        open_plot = make_roofed_plot([-3.0, -0.75, 0], w=2.5, h=1.4, outline_color=CTRL,
                                     seed=73, show_roof=False, show_tubing=False)
        open_dash_box = DashedVMobject(
            Rectangle(width=open_plot.outline.width, height=open_plot.outline.height,
                      stroke_color=CTRL, stroke_width=3.6).move_to(open_plot.outline.get_center()),
            num_dashes=28,
        )
        open_plot.outline.set_stroke(opacity=0.0)
        open_plot.add(open_dash_box)
        open_lbl = T("open plot", size=26, color=CTRL, weight=BOLD).move_to([-3.0, 1.05, 0])
        ctrl_plot = make_roofed_plot([0.3, -0.75, 0], w=2.5, h=1.4, outline_color=CTRL,
                                     seed=74, show_roof=True, show_tubing=True)
        ctrl_lbl = T("sheltered control", size=26, color=CTRL, weight=BOLD).move_to([0.3, 1.05, 0])

        self.play(FadeOut(VGroup(bg, groups_all, open_dashes, rain_field, lbl_open)), run_time=0.35)
        self.play(
            FadeIn(open_plot), FadeIn(open_lbl),
            FadeIn(ctrl_plot), FadeIn(ctrl_lbl),
            run_time=0.45,
        )

        # Natural CYAN rain falls on open plot while tubing waters sheltered control
        t_rain2 = ValueTracker(0.0)
        def _iso_rain():
            ph_val = (t_rain2.get_value() * 4.5) % 1.0
            drops = []
            for dx in np.linspace(-0.85, 0.85, 4):
                drops.append(Dot(
                    [-3.0 + dx, 0.72 - ph_val * 1.45, 0],
                    radius=0.06, color=WATER,
                ))
                drops.append(Dot(
                    [0.3 + dx, ctrl_plot.tube_y - 0.12 - ph_val * 0.72, 0],
                    radius=0.048, color=WATER,
                ))
            return VGroup(*drops)
        rain_iso = always_redraw(_iso_rain)
        self.add(rain_iso)
        self.play(t_rain2.animate.set_value(0.32), run_time=1.8, rate_func=linear)

        # Two separate schematic bar outcomes on the right with clear labels & dashed/solid outlines
        y_base = -1.65
        base = Line([2.6, y_base, 0], [5.8, y_base, 0], color=TEXT, stroke_width=3)
        bar_lbl_open = T("open", size=22, color=CTRL, weight=BOLD).move_to([3.55, y_base - 0.28, 0])
        bar_lbl_shel = T("sheltered", size=22, color=CTRL, weight=BOLD).move_to([4.85, y_base - 0.28, 0])

        sim_open_fill = Rectangle(width=0.72, height=1.55, stroke_width=0,
                                  fill_color=PLANT, fill_opacity=0.78).move_to([3.55, y_base + 0.775, 0])
        sim_open_dash = DashedVMobject(
            Rectangle(width=0.72, height=1.55, stroke_color=CTRL, stroke_width=3.5).move_to([3.55, y_base + 0.775, 0]),
            num_dashes=16,
        )
        sim_bars = VGroup(
            VGroup(sim_open_fill, sim_open_dash),
            Rectangle(width=0.72, height=1.50, stroke_color=CTRL, stroke_width=3.5,
                      fill_color=PLANT, fill_opacity=0.78).move_to([4.85, y_base + 0.75, 0]),
        )
        sim_lbl = T("reassuring", size=26, color=PLANT, weight=BOLD).move_to([4.2, 0.55, 0])

        self.at("similar growth")
        self.play(
            Create(base), FadeIn(sim_bars), FadeIn(sim_lbl),
            FadeIn(bar_lbl_open), FadeIn(bar_lbl_shel),
            t_rain2.animate.set_value(0.66),
            run_time=1.9, rate_func=linear,
        )

        diff_open_fill = Rectangle(width=0.72, height=1.78, stroke_width=0,
                                   fill_color=PLANT, fill_opacity=0.78).move_to([3.55, y_base + 0.89, 0])
        diff_open_dash = DashedVMobject(
            Rectangle(width=0.72, height=1.78, stroke_color=CTRL, stroke_width=3.5).move_to([3.55, y_base + 0.89, 0]),
            num_dashes=18,
        )
        diff_bars = VGroup(
            VGroup(diff_open_fill, diff_open_dash),
            Rectangle(width=0.72, height=0.95, stroke_color=CTRL, stroke_width=3.5,
                      fill_color=PLANT, fill_opacity=0.78).move_to([4.85, y_base + 0.475, 0]),
        )
        diff_lbl = T("possible shelter effect", size=24, color=GOLD, weight=BOLD).move_to([4.2, 0.55, 0])

        self.at("a difference suggests")
        self.play(
            ReplacementTransform(sim_bars, diff_bars),
            swap(sim_lbl, diff_lbl, run_time=0.4),
            t_rain2.animate.set_value(1.0),
            run_time=2.2, rate_func=linear,
        )
        self.finish()


class S12GradMoisture(SpokenScene):
    """Graduate: soil cross-section + sensors, computed wide-swinging ORANGE vs gentle PURPLE moisture
    traces; swap to coincident 'similar' alternative; year tabs flip with one spike year; meadow boundary."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        p_t = make_roofed_plot([-4.0, -0.35, 0], w=2.2, h=1.25, outline_color=TREAT, seed=81)
        p_c = make_roofed_plot([-1.2, -0.35, 0], w=2.2, h=1.25, outline_color=CTRL, seed=82)
        self.add(p_t, p_c, badge, tag)

        # Computed soil-moisture graph: wide swinging ORANGE vs gentle PURPLE
        def moist_treat(x):
            # Two large showers with exponential drying troughs
            v = 0.20 + 0.65 * np.exp(-3.2 * ((x - 0.15) % 0.5)) * (x >= 0.15)
            return float(np.clip(v, 0.1, 0.92))

        def moist_ctrl(x):
            # Six small frequent showers keeping soil moisture near the middle
            v = 0.45 + 0.10 * np.sin(2 * PI * 6 * x)
            return float(np.clip(v, 0.1, 0.92))

        P = Plot(box=(1.1, 6.2, -1.6, 1.35), xr=(0, 1), yr=(0, 1),
                 xticks=[], yticks=[], xlabel="Time", ylabel="Water in soil", color=TEXT, label_size=24)
        g_title = T("Possible moisture patterns", size=26, color=GOLD, weight=BOLD).move_to([3.65, 2.0, 0])
        t_cur = ValueTracker(0.0)
        c_t = P.live_curve(moist_treat, t_cur, color=TREAT, width=5)
        c_c = P.live_curve(moist_ctrl, t_cur, color=CTRL, width=5)

        self.at("might cut growth")
        self.play(Create(P), FadeIn(g_title), run_time=0.5)
        self.add(c_t, c_c)
        self.play(t_cur.animate.set_value(1.0), run_time=3.2, rate_func=linear)

        # Add GRAY soil-water sensors in both plots and link BOTH to the moisture graph
        self.at("measure moisture")
        sens_t = Rectangle(width=0.18, height=0.38, stroke_color=EQUIP, stroke_width=2.5,
                           fill_color=EQUIP, fill_opacity=0.85).move_to(p_t.soil.get_center())
        sens_c = Rectangle(width=0.18, height=0.38, stroke_color=EQUIP, stroke_width=2.5,
                           fill_color=EQUIP, fill_opacity=0.85).move_to(p_c.soil.get_center())
        link_c = DashedLine(sens_c.get_right(), P.pt(0, 0.45), color=CTRL, stroke_width=2.6)
        route_y = p_t.soil.get_bottom()[1] - 0.34
        link_t_pts = [
            sens_t.get_bottom(),
            [sens_t.get_center()[0], route_y, 0],
            [0.35, route_y, 0],
            P.pt(0, 0.20),
        ]
        link_t_raw = VMobject(color=TREAT, stroke_width=2.6)
        link_t_raw.set_points_as_corners(link_t_pts)
        link_t = DashedVMobject(link_t_raw, num_dashes=28)
        link = VGroup(link_t, link_c)
        self.play(FadeIn(sens_t), FadeIn(sens_c), Create(link_t), Create(link_c), run_time=0.75)

        # Replace with coincident "Similar moisture patterns" + 'weaker explanation'
        self.at("similar patterns")
        alt_title = T("Similar moisture patterns", size=26, color=TEXT, weight=BOLD).move_to([3.65, 2.0, 0])
        alt_tag = boxed_label("weaker explanation", color=EQUIP, size=22, pad=0.12).move_to([3.65, -2.55, 0])
        c_t_alt = P.curve(lambda x: 0.50 + 0.08 * np.sin(2 * PI * 4 * x), color=TREAT, width=5)
        c_c_alt = P.curve(lambda x: 0.48 + 0.08 * np.sin(2 * PI * 4 * x + 0.25), color=CTRL, width=5)
        self.play(
            swap(g_title, alt_title, run_time=0.4),
            FadeOut(c_t), FadeOut(c_c),
            Create(c_t_alt), Create(c_c_alt),
            FadeIn(alt_tag),
            run_time=0.8,
        )

        # Track several years: year tabs + one year spikes noticeably higher
        self.at("several years")
        year_lbls = VGroup(*[
            boxed_label(f"Yr {i + 1}", color=TEXT, size=22, pad=0.16) for i in range(5)
        ]).arrange(RIGHT, buff=0.22).move_to([0.0, -2.55, 0])
        yr_base = -1.65
        yr_line = Line([-3.4, yr_base, 0], [3.4, yr_base, 0], color=TEXT, stroke_width=2.5)
        yr_data = [(0.52, 0.72), (0.48, 0.68), (0.95, 1.0), (0.50, 0.70), (0.46, 0.66)]
        yr_bars = VGroup(*[
            make_paired_bars(year_lbls[i].get_center()[0], yr_base, ht, hc, bw=0.32, gap=0.06, max_h=2.1)
            for i, (ht, hc) in enumerate(yr_data)
        ])
        self.play(
            FadeOut(VGroup(P, alt_title, c_t_alt, c_c_alt, alt_tag, p_t, p_c, sens_t, sens_c, link)),
            FadeIn(year_lbls), Create(yr_line), FadeIn(yr_bars),
            run_time=0.7,
        )
        for i in range(5):
            col = GOLD if i == 2 else WATER
            self.play(year_lbls[i].box.animate.set_stroke(color=col, width=4), run_time=0.28)

        # Final sentence: clean sequential transition to meadow boundary outline (no ghosting)
        self.at("this meadow first")
        meadow = make_oblique_meadow(center=(0, -0.55, 0), width=10.2, height=3.4, seed=11)
        boundary = SurroundingRectangle(meadow, color=GOLD, stroke_width=3.5, buff=0.14, corner_radius=0.16)
        b_lbl = T("this meadow first", size=28, color=GOLD, weight=BOLD).next_to(boundary, UP, buff=0.16)
        self.play(FadeOut(VGroup(year_lbls, yr_line, yr_bars)), run_time=0.35)
        self.play(FadeIn(meadow), Create(boundary), FadeIn(b_lbl), run_time=0.55)
        self.finish()


class S13GradEnabled(SpokenScene):
    """Graduate: meadow at left; three small static schematic objects pop in one per clause and fade."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        # Scale the full-size meadow proportionally so all grass clumps stay anchored inside the TAN soil slab.
        meadow = make_oblique_meadow(center=(0, -0.55, 0), width=11.6, height=3.8, seed=11)
        meadow.scale(6.4 / 11.6).move_to([-2.7, -0.55, 0])
        self.add(meadow, badge, tag)

        # 1. Keystone predators: rocky-shore tile + removed-predator tag
        self.at("keystone predators")
        tile = Rectangle(width=3.15, height=1.85, stroke_color=EQUIP, stroke_width=3,
                         fill_color=SOIL, fill_opacity=0.28)
        t_tag = boxed_label("predator removed", color=TREAT, size=22, pad=0.14).move_to(tile)
        lbl1 = T("keystone predators", size=26, color=GOLD, weight=BOLD).next_to(tile, DOWN, buff=0.2)
        obj1 = VGroup(tile, t_tag, lbl1).move_to([3.4, -0.35, 0])
        self.play(FadeIn(obj1, shift=UP * 0.2), run_time=0.55)

        # 2. Competition limits ranges: two bands on a rock face with boundary line
        self.at("competition limiting")
        band_top = Rectangle(width=2.4, height=0.75, stroke_color=EQUIP, stroke_width=2,
                             fill_color=CTRL, fill_opacity=0.45)
        band_bot = Rectangle(width=2.4, height=0.75, stroke_color=EQUIP, stroke_width=2,
                             fill_color=PLANT, fill_opacity=0.45).next_to(band_top, DOWN, buff=0.0)
        b_line = Line(band_top.get_corner(DL), band_top.get_corner(DR), color=GOLD, stroke_width=4)
        lbl2 = T("competition limits ranges", size=24, color=GOLD, weight=BOLD).next_to(band_bot, DOWN, buff=0.2)
        obj2 = VGroup(band_top, band_bot, b_line, lbl2).move_to([3.4, -0.35, 0])
        self.play(swap(obj1, obj2, run_time=0.55), run_time=0.55)

        # 3. Fear in food chains: static mesh enclosure + 'predator risk' tag beside small plant patch
        self.at("fear")
        enc = VGroup(
            Rectangle(width=1.4, height=1.2, stroke_color=EQUIP, stroke_width=3, fill_opacity=0),
            *[Line([-0.35 + i * 0.35, -0.6, 0], [-0.35 + i * 0.35, 0.6, 0], color=EQUIP, stroke_width=1.6) for i in range(3)],
        )
        r_tag = boxed_label("predator risk", color=TREAT, size=22, pad=0.14).next_to(enc, UP, buff=0.16)
        patch = make_grass_patch([1.45, -0.45, 0], w=0.9, h=0.2, density=9, blade_h=0.45, seed=91)
        lbl3 = T("fear in food chains", size=26, color=GOLD, weight=BOLD).move_to([0.4, -1.05, 0])
        obj3 = VGroup(enc, r_tag, patch, lbl3).move_to([3.4, -0.35, 0])
        self.play(swap(obj2, obj3, run_time=0.55), run_time=0.55)

        self.wait(0.9)
        self.play(FadeOut(obj3), run_time=0.45)
        self.finish()


class S14Close(SpokenScene):
    """Close: corner badge expands into full HopLadder at left (here=3); 4 rung titles fill on exact
    cues while the meadow contracts to the right and shows a single paired ORANGE/PURPLE comparison."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        field = make_field_4pairs(assigns=(0, 1, 1, 0), third_open=True, center=(0.0, -0.55, 0))
        self.add(badge, field, tag)

        lad = HopLadder(
            [dict(level=lv) for lv in LEVELS],
            here=3, x=-5.65, y_bottom=-2.15, spacing=1.22, text_w=4.9,
            hex_h=0.72, level_size=22, title_size=24, note_size=22,
        )

        # Cue 1: "field" -> rung 0 (move field right and clear corner badge BEFORE showing HopLadder so nothing overlaps)
        self.at("field")
        f0 = lad.fill(0, "Change one thing outdoors")
        self.play(
            FadeOut(badge),
            field.animate.scale(0.56).move_to([3.55, 0.35, 0]),
            run_time=0.45,
        )
        self.play(FadeIn(lad), FadeIn(f0), run_time=0.45)

        # Cue 2: "experiments" -> rung 1
        self.at("experiments")
        f1 = lad.fill(1, "Assign plots by chance")
        self.play(FadeIn(f1), run_time=0.5)

        # Cue 3: "a" -> rung 2
        self.at("a")
        f2 = lad.fill(2, "Compare repeated results")
        self.play(FadeIn(f2), run_time=0.5)

        # Cue 4: "by" -> rung 3
        self.at("by")
        f3 = lad.fill(3, "Check what actually changed")
        self.play(FadeIn(f3), run_time=0.5)

        # On "beside a control": single paired ORANGE / PURPLE schematic bar comparison
        self.at("beside a control")
        yb = -2.45
        bl = Line([1.8, yb, 0], [5.3, yb, 0], color=TEXT, stroke_width=3)
        bars = make_paired_bars(3.55, yb, 0.50, 0.85, bw=0.78, gap=0.22, max_h=1.45)
        self.play(Create(bl), FadeIn(bars), run_time=0.65)
        self.finish()


class S15End(EndCard):
    LINE = "Field manipulation experiments test a cause\nby changing one thing outdoors beside a control."
