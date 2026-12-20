# ==============================================================================
# FILM: Eddy Covariance, From Gusts to Models  (method-eddy-covariance-ladder)
# ==============================================================================
#
# COLOUR MAP (one colour per concept, used consistently across every scene):
#   WIND_BLUE    = #4F7EFF  vertical wind, swirling gusts, eddies, wind sensor
#   CO2_CYAN     = #3BE8D8  carbon dioxide dots, gas sensor, CO2 trace, truck boxes
#   GPP_GREEN    = #82D957  GPP / photosynthesis / carbon uptake arrows & terms
#   RECO_AMBER   = #F2A541  Reco / ecosystem respiration / carbon release arrows & terms
#   NEE_PURPLE   = #B583F5  NEE / net ecosystem exchange gauge, needle, equation
#   CAUTION_RED  = #FC6255  calm-air CO2 pooling layer & caution chip
#   WATER_WHITE  = #E8EAF0  water droplets in crop scientist icon
#   METHANE_GREY = #A9B2C0  methane bubbles in wetland ecologist icon
#   TOWER_GREY   = #8B93A1  lattice flux tower structure
#   CANOPY_MID   = #1E3A2A  dark muted forest canopy fill
#   CANOPY_EDGE  = #2E5740  forest canopy outline
#   SOIL_DARK    = #241D18  ground / soil layer under canopy
#   SKY_NIGHT    = #090D16  darkened night sky tint
#   GOLD         = #D4A843  level badge current rung & label, "?" prompt (from bp_style)
#   TEXT         = #E8EAF0  primary high-contrast labels & text (from bp_style)
#
# ONE WORLD CARRIED ACROSS SCENES:
#   A schematic dark-slate cross-section of sky over a muted forest canopy
#   (treetop level around y = -0.55) with a grey lattice flux tower on the right.
#   Paired swirling wind/eddy arrows and CO2 particles move continuously through
#   a computed vortex field above the treetops (no decorative/ambient filler).
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
#   s00_g7_hook       Glass jar lowers onto one tree, proves too small, dissolves; CO2 dots move in computed vortex field; "?" appears.
#   s02_g7_analogy    Tower rises; warehouse inset rolls a truck with 10 -> 6 cyan boxes; counter computes 10 - 6 = +4 kept; sensors emit rapid unnumbered ticks.
#   s03_hs_sensors    Hex hops Grade 7->High school; zoomed tower top; blue eddy curls flow; vertical wind component isolated at treetop dashed line; air parcel with CO2 passes both sensors.
#   s04_hs_covariance Two live synced traces w(t) and c(t) scroll from computed anti-correlated eddies; departures bracketed and multiplied; sweep shows covariance; balanced up/down gusts carry sparse/dense CO2 yielding downward flux arrow.
#   s05_hs_uses       Tower slides left; 3 schematic icons appear with rising water droplets, methane bubbles, and forest carbon gauge needle moving.
#   s06_col_readout   Hex hops High school->College; CO2 dots gather under sensors for storage change; NEE gauge slides in; hollow GPP and Reco arrows enter canopy; sign labels highlight.
#   s07_col_predict   GPP arrow fills to 1,200 (height 2.0); Reco fills to computed 900/1200 * 2.0 = 1.5; gauge hides needle behind "?".
#   s09_col_answer    NEE tracker settles from 0 to computed 900 - 1,200 = -300; equation transforms term-by-term; bracket marks exact 0.5-unit (300) difference.
#   s10_grad_partition Hex hops College->Graduate; night falls with moon, GPP vanishes, positive night NEE matches Reco; day returns with dashed modeled Reco & GPP arrows.
#   s11_grad_limits   Night mixing lifts CO2 (full flux readout); calm night flattens swirls and pools CO2 under red layer (flux readout falls while Reco stays fixed); daylight shifts 3 dashed GPP outlines while NEE=-300 stays fixed; sign convention flips -300 <-> +300.
#   s12_grad_enabled  Tower slides left; connected tower pin arc, orbiting satellite scanning grid, and schematic globe grid appear per clause.
#   s13_close         Corner badge expands into full HopLadder (here=3); four rung titles fill on word cues beside live moving forest, tower, -300 NEE gauge, and dashed GPP arrow.
# ==============================================================================

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ concept colours
WIND_BLUE = "#4F7EFF"
CO2_CYAN = "#3BE8D8"
GPP_GREEN = "#82D957"
RECO_AMBER = "#F2A541"
NEE_PURPLE = "#B583F5"
CAUTION_RED = "#FC6255"
WATER_WHITE = "#E8EAF0"
METHANE_GREY = "#A9B2C0"
TOWER_GREY = "#8B93A1"
CANOPY_MID = "#1E3A2A"
CANOPY_DARK = "#15291E"
CANOPY_EDGE = "#2F5A41"
SOIL_DARK = "#241D18"
SKY_NIGHT = "#080C15"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ shared helpers
def _safe_set_cap(m):
    for sub in m.family_members_with_points():
        try:
            sub.set_cap_style(CapStyleType.ROUND)
            sub.joint_type = LineJointType.ROUND
        except Exception:
            pass
    return m


def level_badge(level_idx=0):
    """Mini HopLadder in top-left corner inside x: -6.3..-3.6, y: 1.7..3.5.
    Bottom rung = Grade 7 (0), top rung = Graduate (3). Returns group with
    attributes .hex, .gold, .label, .rung_ys, .ladder_x, .level_idx.
    """
    x = -5.92
    half = 0.22
    y_bot = 1.98
    spacing = 0.34
    rung_ys = [y_bot + i * spacing for i in range(4)]
    top_y = rung_ys[-1]

    rails = VGroup(
        Line([x - half, y_bot - 0.14, 0], [x - half, top_y + 0.26, 0], color=TEXT, stroke_width=2.6),
        Line([x + half, y_bot - 0.14, 0], [x + half, top_y + 0.26, 0], color=TEXT, stroke_width=2.6),
    )
    rungs = VGroup(*[
        Line([x - half, ry, 0], [x + half, ry, 0], color=TEXT, stroke_width=3.2)
        for ry in rung_ys
    ])
    _safe_set_cap(rails)
    _safe_set_cap(rungs)

    gold = Line([x - half * 0.85, rung_ys[level_idx], 0],
                [x + half * 0.85, rung_ys[level_idx], 0],
                color=GOLD, stroke_width=4.0)
    gold.layout_ok = True
    _safe_set_cap(gold)

    hx = hex_mascot(0.36)
    hx.move_to([x, rung_ys[level_idx] + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_idx], size=28, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.22, (y_bot + top_y) / 2, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = label
    g.rung_ys = rung_ys
    g.ladder_x = x
    g.level_idx = level_idx
    g.set_z_index(30)
    return g


def hop_badge(scene, badge, target_idx, run_time=0.6):
    """Animate Hex hopping up one rung on the corner badge and swapping the level name."""
    target_y = badge.rung_ys[target_idx]
    stand_pos = np.array([badge.ladder_x, target_y + badge.hex.height / 2 + 0.03, 0.0])
    new_label = T(LEVEL_NAMES[target_idx], size=28, color=GOLD, weight=BOLD)
    new_label.move_to([badge.ladder_x + 0.22 + 0.22, (badge.rung_ys[0] + badge.rung_ys[-1]) / 2, 0],
                      aligned_edge=LEFT)
    new_label.set_z_index(30)

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(stand_pos),
        badge.gold.animate.move_to([badge.ladder_x, target_y, 0]),
        FadeOut(badge.label, run_time=run_time * 0.4),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.play(
        badge.hex.animate.shift(DOWN * 0.04),
        run_time=0.18,
        rate_func=there_and_back,
    )
    scene.play(FadeIn(new_label), run_time=0.20)
    badge.remove(badge.label)
    badge.add(new_label)
    badge.label = new_label
    badge.level_idx = target_idx


def build_forest(x_min=-7.2, x_max=7.2, soil_y=-2.85, treetop_y=-0.75, seed=7):
    """Muted dark-slate forest canopy & soil cross-section. Zero people/animals."""
    rng = np.random.default_rng(seed)
    soil = Rectangle(width=x_max - x_min, height=1.2,
                     fill_color=SOIL_DARK, fill_opacity=1.0,
                     stroke_color="#3A2F28", stroke_width=1.5)
    soil.move_to([(x_min + x_max) / 2, soil_y - 0.6, 0])
    soil.layout_ok = True

    trunks = VGroup()
    crowns_back = VGroup()
    crowns_front = VGroup()

    xs_back = np.linspace(x_min + 0.35, x_max - 0.35, 19)
    for xb in xs_back:
        h = rng.uniform(1.45, 2.05)
        w = rng.uniform(0.95, 1.38)
        crown = Ellipse(width=w, height=h * 0.72,
                        fill_color=CANOPY_DARK, fill_opacity=0.95,
                        stroke_color="#1E3828", stroke_width=1.5)
        crown.move_to([xb + rng.uniform(-0.12, 0.12), soil_y + h * 0.70, 0])
        crown.layout_ok = True
        crowns_back.add(crown)

    xs_front = np.linspace(x_min + 0.55, x_max - 0.55, 14)
    for xf in xs_front:
        tx = xf + rng.uniform(-0.15, 0.15)
        th = rng.uniform(1.35, 1.92)
        tw = rng.uniform(0.11, 0.17)
        trunk = Rectangle(width=tw, height=th * 0.58,
                          fill_color="#382B22", fill_opacity=1.0, stroke_width=0)
        trunk.move_to([tx, soil_y + th * 0.29, 0])
        trunk.layout_ok = True
        trunks.add(trunk)

        cw = rng.uniform(0.92, 1.30)
        ch = min(treetop_y - (soil_y + th * 0.28), rng.uniform(0.95, 1.32))
        # Conifer-like rounded crown (simple triangle/ellipse combo for clean forest look)
        crown = Polygon(
            [tx, soil_y + th + rng.uniform(0.05, 0.20), 0],
            [tx + cw * 0.52, soil_y + th * 0.38, 0],
            [tx - cw * 0.52, soil_y + th * 0.38, 0],
            fill_color=CANOPY_MID, fill_opacity=0.96,
            stroke_color=CANOPY_EDGE, stroke_width=1.8,
        ).round_corners(0.14)
        crown.layout_ok = True
        crowns_front.add(crown)

    g = VGroup(crowns_back, trunks, crowns_front, soil)
    g.set_z_index(-5)
    g.treetop_y = treetop_y
    g.soil_y = soil_y
    g.crowns_back = crowns_back
    g.crowns_front = crowns_front
    g.trunks = trunks
    g.soil = soil
    return g


def build_tower(x=2.3, base_y=-2.85, top_y=0.95, base_w=0.68, top_w=0.34):
    """Grey lattice flux tower with top boom, wind sensor, and gas sensor."""
    n_bays = 7
    ys = np.linspace(base_y, top_y, n_bays + 1)
    hws = np.linspace(base_w / 2, top_w / 2, n_bays + 1)

    frame = VGroup()
    left_leg = Line([x - hws[0], ys[0], 0], [x - hws[-1], ys[-1], 0], color=TOWER_GREY, stroke_width=3.2)
    right_leg = Line([x + hws[0], ys[0], 0], [x + hws[-1], ys[-1], 0], color=TOWER_GREY, stroke_width=3.2)
    frame.add(left_leg, right_leg)
    for i in range(n_bays):
        frame.add(Line([x - hws[i + 1], ys[i + 1], 0], [x + hws[i + 1], ys[i + 1], 0],
                       color=TOWER_GREY, stroke_width=2.0))
        frame.add(Line([x - hws[i], ys[i], 0], [x + hws[i + 1], ys[i + 1], 0],
                       color=TOWER_GREY, stroke_width=1.4))
        frame.add(Line([x + hws[i], ys[i], 0], [x - hws[i + 1], ys[i + 1], 0],
                       color=TOWER_GREY, stroke_width=1.4))

    boom = Line([x - 0.72, top_y + 0.04, 0], [x + 0.72, top_y + 0.04, 0],
                color=TOWER_GREY, stroke_width=3.4)
    # Wind sensor (sonic anemometer fork) on left of boom
    wx = x - 0.44
    wind_sensor = VGroup(
        Line([wx, top_y + 0.04, 0], [wx, top_y + 0.34, 0], color=WIND_BLUE, stroke_width=3.0),
        Arc(radius=0.14, start_angle=-PI / 2, angle=PI, arc_center=[wx, top_y + 0.46, 0],
            color=WIND_BLUE, stroke_width=2.8),
        Arc(radius=0.14, start_angle=PI / 2, angle=PI, arc_center=[wx, top_y + 0.46, 0],
            color=WIND_BLUE, stroke_width=2.8),
    )
    # Gas sensor (open-path tube) on right of boom
    gx = x + 0.44
    gas_sensor = RoundedRectangle(corner_radius=0.06, width=0.22, height=0.42,
                                  stroke_color=CO2_CYAN, stroke_width=2.8,
                                  fill_color=CO2_CYAN, fill_opacity=0.22).move_to([gx, top_y + 0.30, 0])

    # Small concrete base pad
    pad = Rectangle(width=base_w + 0.34, height=0.14,
                    fill_color="#484E5A", fill_opacity=1.0, stroke_width=0).move_to([x, base_y + 0.07, 0])
    pad.layout_ok = True

    g = VGroup(pad, frame, boom, wind_sensor, gas_sensor)
    g.boom = boom
    g.wind_sensor = wind_sensor
    g.gas_sensor = gas_sensor
    g.sensor_y = top_y + 0.32
    g.top_y = top_y
    g.tower_x = x
    for sub in g.family_members_with_points():
        sub.layout_ok = True
    g.set_z_index(2)
    return g


def build_eddy_dots(n=26, x_range=(-6.0, 5.8), y_range=(-0.6, 1.8), seed=11,
                    calm=None, pool_y=-1.45, color=CO2_CYAN, radius=0.055):
    """CO2 dots driven by a computed 2D swirling eddy field.
    If `calm` is a ValueTracker (0 = swirling mixing, 1 = calm night pooling),
    vertical speed damps down and dots settle toward `pool_y`.
    """
    rng = np.random.default_rng(seed)
    dots = VGroup()
    params = []
    for i in range(n):
        cx = rng.uniform(x_range[0] + 0.4, x_range[1] - 0.4)
        cy = rng.uniform(y_range[0] + 0.25, y_range[1] - 0.25)
        rx = rng.uniform(0.32, 0.72)
        ry = rng.uniform(0.28, 0.60)
        omega = rng.uniform(0.9, 1.65) * (1 if i % 2 == 0 else -1)
        phase = rng.uniform(0, TAU)
        d = Dot(radius=radius, color=color, fill_opacity=0.92)
        d.move_to([cx + rx * np.cos(phase), cy + ry * np.sin(phase), 0])
        d.layout_ok = True
        dots.add(d)
        params.append([cx, cy, rx, ry, omega, phase, rng.uniform(pool_y - 0.35, pool_y + 0.20)])

    clock = {"t": 0.0}

    def update_dots(mob, dt):
        clock["t"] += dt
        t = clock["t"]
        c_val = calm.get_value() if calm is not None else 0.0
        for d, p in zip(mob, params):
            cx, cy, rx, ry, omega, phase, py = p
            sx = cx + rx * np.cos(omega * t + phase) * (1.0 - 0.55 * c_val)
            sy_mix = cy + ry * np.sin(omega * t + phase)
            sy_calm = py + 0.04 * np.sin(0.6 * t + phase)
            sy = (1.0 - c_val) * sy_mix + c_val * sy_calm
            d.move_to([sx, sy, 0])

    dots.add_updater(update_dots)
    dots.set_z_index(1)
    return dots


def build_eddy_swirls(centers, radii=(0.55, 0.48), color=WIND_BLUE, stroke_width=3.2):
    """Curved BLUE swirling eddy arrows that actually rotate with their airflow."""
    swirls = VGroup()
    for i, c in enumerate(centers):
        c3 = np.array([c[0], c[1], 0.0], dtype=float)
        r = radii[i % len(radii)]
        direction = 1 if i % 2 == 0 else -1
        arc = Arc(radius=r, start_angle=0.3, angle=direction * PI * 1.45,
                  arc_center=c3, color=color, stroke_width=stroke_width)
        tip_ang = 0.3 + direction * PI * 1.45
        tip_pos = c3 + r * np.array([np.cos(tip_ang), np.sin(tip_ang), 0.0])
        tangent = np.array([-direction * np.sin(tip_ang), direction * np.cos(tip_ang), 0.0])
        head = Triangle(fill_color=color, fill_opacity=1.0, stroke_width=0).scale(0.085)
        head.rotate(np.arctan2(tangent[1], tangent[0]) - PI / 2)
        head.move_to(tip_pos)
        s = VGroup(arc, head)
        s.layout_ok = True
        swirls.add(s)

    c3s = [np.array([c[0], c[1], 0.0], dtype=float) for c in centers]

    def spin_all(mob, dt):
        for i, s in enumerate(mob):
            direction = 1 if i % 2 == 0 else -1
            s.rotate(direction * 0.95 * dt, about_point=c3s[i])

    swirls.add_updater(spin_all)
    swirls.set_z_index(0)
    return swirls


def build_nee_gauge(x=4.95, y_bottom=-2.15, y_top=1.75, title="NEE",
                    top_label="release (+)", bot_label="uptake (−)",
                    show_needle=True, value=0.0, max_abs=600.0):
    """Vertical PURPLE NEE gauge with zero at center.
    Returns VGroup with .bar, .needle, .top_lab, .bot_lab, .title_lab, .y_zero, .pt(v).
    """
    y_zero = (y_bottom + y_top) / 2
    half_h = (y_top - y_bottom) / 2
    bar_w = 0.52

    frame = RoundedRectangle(corner_radius=0.08, width=bar_w, height=y_top - y_bottom,
                             stroke_color=NEE_PURPLE, stroke_width=2.8,
                             fill_color="#181524", fill_opacity=0.92).move_to([x, y_zero, 0])
    if show_needle:
        zero_line = Line([x - bar_w / 2 - 0.14, y_zero, 0], [x + bar_w / 2 + 0.14, y_zero, 0],
                         color=TEXT, stroke_width=2.4)
    else:
        zero_line = VGroup(
            Line([x - bar_w / 2 - 0.14, y_zero, 0], [x - bar_w / 2, y_zero, 0], color=TEXT, stroke_width=2.4),
            Line([x + bar_w / 2, y_zero, 0], [x + bar_w / 2 + 0.14, y_zero, 0], color=TEXT, stroke_width=2.4),
        )
    zero_txt = M("0", size=24, color=TEXT).next_to([x - bar_w / 2 - 0.14, y_zero, 0], LEFT, buff=0.10)

    # Minor ticks
    ticks = VGroup()
    for frac in (-0.5, 0.5):
        yt = y_zero + frac * half_h
        ticks.add(Line([x - bar_w / 2, yt, 0], [x - bar_w / 2 - 0.09, yt, 0],
                       color=NEE_PURPLE, stroke_width=2.0))

    title_lab = T(title, size=30, color=NEE_PURPLE, weight=BOLD).move_to([x, y_top + 0.36, 0])
    top_lab = T(top_label, size=22, color=RECO_AMBER)
    bot_lab = T(bot_label, size=22, color=GPP_GREEN)
    top_lab.next_to(frame, RIGHT, buff=0.14).shift(UP * (half_h * 0.62))
    bot_lab.next_to(frame, RIGHT, buff=0.14).shift(DOWN * (half_h * 0.62))

    # Clamp right labels cleanly inside safe frame without collapsing y
    for lab in (top_lab, bot_lab):
        if lab.get_right()[0] > 6.65:
            ly = lab.get_y()
            lab.move_to([x - bar_w / 2 - 0.18, ly, 0], aligned_edge=RIGHT)

    def pt_y(v):
        return y_zero + np.clip(v / max_abs, -0.96, 0.96) * half_h

    g = VGroup(frame, ticks, zero_line, zero_txt, title_lab, top_lab, bot_lab)
    g.frame = frame
    g.zero_line = zero_line
    g.zero_txt = zero_txt
    g.title_lab = title_lab
    g.top_lab = top_lab
    g.bot_lab = bot_lab
    g.y_zero = y_zero
    g.y_top = y_top
    g.y_bottom = y_bottom
    g.half_h = half_h
    g.bar_w = bar_w
    g.x = x
    g.pt_y = pt_y
    g.max_abs = max_abs

    if show_needle:
        yv = pt_y(value)
        bar_h = max(0.04, abs(yv - y_zero))
        fill = Rectangle(width=bar_w - 0.12, height=bar_h,
                         fill_color=NEE_PURPLE, fill_opacity=0.80, stroke_width=0)
        fill.move_to([x, (y_zero + yv) / 2, 0])
        needle = Triangle(fill_color=TEXT, fill_opacity=1.0, stroke_width=0).scale(0.11)
        needle.rotate(-PI / 2).move_to([x - bar_w / 2 - 0.10, yv, 0])
        g.add(fill, needle)
        g.fill_bar = fill
        g.needle = needle
    else:
        g.fill_bar = None
        g.needle = None
    return g


def build_tracked_nee_bar(gauge, tracker):
    """Live NEE fill bar and needle driven by a single ValueTracker."""
    def mk_bar():
        v = tracker.get_value()
        yv = gauge.pt_y(v)
        bar_h = max(0.04, abs(yv - gauge.y_zero))
        r = Rectangle(width=gauge.bar_w - 0.12, height=bar_h,
                      fill_color=NEE_PURPLE, fill_opacity=0.85, stroke_width=0)
        r.move_to([gauge.x, (gauge.y_zero + yv) / 2, 0])
        r.layout_ok = True
        return r

    def mk_needle():
        v = tracker.get_value()
        yv = gauge.pt_y(v)
        tri = Triangle(fill_color=TEXT, fill_opacity=1.0, stroke_width=0).scale(0.11)
        tri.rotate(-PI / 2).move_to([gauge.x - gauge.bar_w / 2 - 0.12, yv, 0])
        tri.layout_ok = True
        return tri

    return always_redraw(mk_bar), always_redraw(mk_needle)


def build_flux_arrow(x, y_start, y_end, color, width=0.38, filled=True, dashed=False, opacity=1.0):
    """Vertical wide block arrow (downward if y_end < y_start, upward if y_end > y_start)."""
    dy = y_end - y_start
    sign = 1 if dy >= 0 else -1
    length = abs(dy)
    head_len = min(0.38, length * 0.40)
    shaft_len = max(0.05, length - head_len)
    hw = width / 2
    hhw = width * 0.88

    y_neck = y_start + sign * shaft_len
    pts = [
        [x - hw, y_start, 0],
        [x + hw, y_start, 0],
        [x + hw, y_neck, 0],
        [x + hhw, y_neck, 0],
        [x, y_end, 0],
        [x - hhw, y_neck, 0],
        [x - hw, y_neck, 0],
    ]
    poly = Polygon(*pts,
                   stroke_color=color,
                   stroke_width=3.2,
                   fill_color=color,
                   fill_opacity=(0.86 if filled else 0.0) * opacity,
                   stroke_opacity=opacity)
    if dashed:
        poly = DashedVMobject(poly, num_dashes=max(12, int(length * 10)), dashed_ratio=0.58)
    poly.layout_ok = True
    return poly


def build_s07_world(with_badge=True, with_question=True):
    """Reusable forest, tower, GPP(1200), Reco(900), and NEE gauge with '?' for s07/s08."""
    forest = build_forest()
    tower = build_tower(x=2.3, base_y=-2.85, top_y=0.95)
    gpp_arrow = build_flux_arrow(x=-2.2, y_start=0.55, y_end=-1.45, color=GPP_GREEN, filled=True)
    reco_arrow = build_flux_arrow(x=0.1, y_start=-1.45, y_end=0.05, color=RECO_AMBER, filled=True)
    gpp_val = M("1,200\ng C m⁻² yr⁻¹", size=22, color=GPP_GREEN, line_spacing=0.85).move_to([-2.2, 1.05, 0])
    gpp_name = T("GPP", size=28, color=GPP_GREEN, weight=BOLD).next_to(gpp_arrow, LEFT, buff=0.16)
    reco_val = M("900\ng C m⁻² yr⁻¹", size=22, color=RECO_AMBER, line_spacing=0.85).move_to([0.1, 0.56, 0])
    reco_name = T("Reco", size=28, color=RECO_AMBER, weight=BOLD).next_to(reco_arrow, RIGHT, buff=0.16)
    # Keep reco_name clear of tower
    if reco_name.get_right()[0] > 1.85:
        reco_name.next_to(reco_arrow, DOWN, buff=0.14)

    gauge = build_nee_gauge(x=4.35, y_bottom=-2.15, y_top=1.75, show_needle=False)
    q_mark = T("?", size=56, color=GOLD, weight=BOLD).move_to([gauge.x, gauge.y_zero, 0])
    tag = T("schematic · suppose", size=24, color=GREY).move_to([3.65, -3.28, 0])

    g = VGroup(forest, tower, gpp_arrow, reco_arrow, gpp_val, gpp_name, reco_val, reco_name, gauge, q_mark, tag)
    if with_badge:
        g.add(level_badge(2))
    if with_question:
        q_txt = T("What is NEE?", size=34, color=GOLD, weight=BOLD).move_to([-1.0, 2.05, 0])
        g.add(q_txt)
        g.q_txt = q_txt
    g.forest = forest
    g.tower = tower
    g.gpp_arrow = gpp_arrow
    g.reco_arrow = reco_arrow
    g.gpp_val = gpp_val
    g.reco_val = reco_val
    g.gpp_name = gpp_name
    g.reco_name = reco_name
    g.gauge = gauge
    g.q_mark = q_mark
    g.tag = tag
    return g


# ==============================================================================
# SCENES
# ==============================================================================

class S00G7Hook(SpokenScene):
    """Hook: glass jar too small for a forest; CO2 dots drift above canopy; '?' chip."""
    def construct(self):
        forest = build_forest()
        dots = build_eddy_dots(n=26, x_range=(-6.0, 5.8), y_range=(-0.55, 1.85), seed=7)
        swirls = build_eddy_swirls([(-3.5, 0.7), (0.0, 0.85), (3.4, 0.65)], radii=(0.55, 0.62, 0.50))
        self.add(forest, swirls, dots)

        # Glass jar lowered over one single tree
        jar_x = -0.35
        jar_body = RoundedRectangle(corner_radius=0.22, width=1.45, height=1.75,
                                    stroke_color=TEXT, stroke_width=3.2,
                                    fill_color=TEXT, fill_opacity=0.10)
        jar_lid = RoundedRectangle(corner_radius=0.06, width=1.08, height=0.22,
                                   stroke_color=TEXT, stroke_width=2.6,
                                   fill_color=TOWER_GREY, fill_opacity=0.45)
        jar_lid.next_to(jar_body, UP, buff=0.0)
        jar = VGroup(jar_body, jar_lid).move_to([jar_x, 2.2, 0])
        jar.layout_ok = True

        self.play(jar.animate.move_to([jar_x, -1.05, 0]), run_time=0.9, rate_func=smooth)

        self.at("cannot seal", lead=0.1)
        self.play(FadeOut(jar, shift=UP * 0.35), run_time=0.7)

        self.at("how can scientists", lead=0.15)
        q_chip = chip("?", color=GOLD, size=56, pad=0.28, fill_opacity=0.20).move_to([0.0, 1.95, 0])
        self.play(FadeIn(q_chip, scale=0.8), run_time=0.55)

        self.at("more carbon dioxide", lead=0.15)
        up_a = Arrow([1.35, 1.50, 0], [1.35, 2.40, 0], color=CO2_CYAN, stroke_width=5, buff=0)
        dn_a = Arrow([-1.35, 2.40, 0], [-1.35, 1.50, 0], color=CO2_CYAN, stroke_width=5, buff=0)
        in_lab = T("in?", size=28, color=CO2_CYAN).next_to(dn_a, LEFT, buff=0.16)
        out_lab = T("out?", size=28, color=CO2_CYAN).next_to(up_a, RIGHT, buff=0.16)
        self.play(GrowArrow(dn_a), GrowArrow(up_a), FadeIn(in_lab), FadeIn(out_lab), run_time=0.6)

        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Eddy Covariance, From Gusts to Models"


class S02G7Analogy(SpokenScene):
    """Warehouse truck analogy (10 in - 6 out = +4 kept) + fast unnumbered sensor ticks."""
    def construct(self):
        badge = level_badge(0)
        forest = build_forest()
        tower = build_tower(x=2.8, base_y=-2.85, top_y=0.95)
        dots = build_eddy_dots(n=24, x_range=(-5.8, 5.6), y_range=(-0.55, 1.75), seed=12)
        swirls = build_eddy_swirls([(-3.2, 0.7), (-0.4, 0.8), (2.8, 1.15)], radii=(0.55, 0.60, 0.50))
        self.add(forest, swirls, dots, badge)

        self.at("eddy covariance", lead=0.15)
        ec_lab = T("eddy covariance", size=34, color=TEXT, weight=BOLD).move_to([0.3, 2.55, 0])
        self.play(FadeIn(ec_lab, shift=DOWN * 0.1), GrowFromEdge(tower, DOWN), run_time=0.9)

        self.at("delivery trucks", lead=0.15)
        # Dim forest/tower and show ONE large schematic warehouse inset
        dim_cover = Rectangle(width=14.6, height=8.4, fill_color=BG, fill_opacity=0.76, stroke_width=0)
        dim_cover.set_z_index(8)
        dim_cover.layout_ok = True

        inset_box = RoundedRectangle(corner_radius=0.22, width=10.6, height=4.2,
                                     stroke_color=CO2_CYAN, stroke_width=3.0,
                                     fill_color="#141A24", fill_opacity=0.98).move_to([0.0, -0.55, 0])
        inset_box.set_z_index(9)
        inset_box.layout_ok = True

        # Warehouse bay inside inset
        bay = Rectangle(width=3.2, height=2.15, stroke_color=TEXT, stroke_width=3.0,
                        fill_color="#1E2633", fill_opacity=1.0).move_to([0.0, -0.58, 0])
        bay.set_z_index(10)
        bay_roof = Polygon([-1.8, 0.50, 0], [0.0, 1.08, 0], [1.8, 0.50, 0],
                           stroke_color=TEXT, stroke_width=3.0, fill_color="#263042", fill_opacity=1.0)
        bay_roof.set_z_index(10)
        road = Line([-5.0, -1.66, 0], [5.0, -1.66, 0], color=TOWER_GREY, stroke_width=3.0).set_z_index(10)
        bay_lab = T("warehouse", size=26, color=TEXT).move_to([0.0, -2.18, 0]).set_z_index(11)

        kept_tracker = ValueTracker(0)
        kept_readout = always_redraw(
            lambda: M(f"{int(round(kept_tracker.get_value())):+d} kept", size=34, color=CO2_CYAN)
            .move_to([0.0, -0.58, 0]).set_z_index(12)
        )
        inset_group = VGroup(dim_cover, inset_box, road, bay, bay_roof, bay_lab, kept_readout)
        self.play(FadeIn(inset_group), FadeOut(ec_lab), run_time=0.65)

        def make_truck(n_boxes, x_center):
            cab = Rectangle(width=0.55, height=0.65, stroke_color=TEXT, stroke_width=2.2,
                            fill_color="#3E495C", fill_opacity=1.0)
            bed = Rectangle(width=1.45, height=0.95, stroke_color=TEXT, stroke_width=2.2,
                            fill_color="#2B3444", fill_opacity=1.0)
            bed.move_to([x_center - 0.25, -1.25, 0])
            cab.next_to(bed, RIGHT, buff=0.04, aligned_edge=DOWN)
            w1 = Circle(radius=0.14, fill_color="#12161E", stroke_color=TEXT, stroke_width=2.0).move_to(bed.get_bottom() + LEFT * 0.42 + DOWN * 0.02)
            w2 = Circle(radius=0.14, fill_color="#12161E", stroke_color=TEXT, stroke_width=2.0).move_to(cab.get_bottom() + DOWN * 0.02)
            boxes = VGroup()
            for bi in range(n_boxes):
                row = bi // 5
                col = bi % 5
                bx = Square(side_length=0.19, fill_color=CO2_CYAN, fill_opacity=0.92,
                            stroke_color=BG, stroke_width=1.2)
                bx.move_to(bed.get_corner(DL) + RIGHT * (0.20 + col * 0.25) + UP * (0.22 + row * 0.28))
                boxes.add(bx)
            t = VGroup(bed, cab, w1, w2, boxes)
            t.set_z_index(12)
            for s in t.family_members_with_points():
                s.layout_ok = True
            return t

        self.at("arrive with 10", lead=0.2)
        truck_in = make_truck(10, -4.6)
        in_lab = M("10 in", size=30, color=CO2_CYAN).move_to([-3.3, 0.05, 0]).set_z_index(12)
        self.add(truck_in)
        self.play(truck_in.animate.move_to([-2.95, -1.15, 0]), FadeIn(in_lab), run_time=0.95)

        self.at("leave with 6", lead=0.2)
        truck_out = make_truck(6, 0.2)
        out_lab = M("6 out", size=30, color=CO2_CYAN).move_to([3.3, 0.05, 0]).set_z_index(12)
        self.play(FadeOut(truck_in, run_time=0.25), FadeIn(truck_out, run_time=0.2))
        self.play(truck_out.animate.move_to([3.2, -1.15, 0]), FadeIn(out_lab), run_time=0.95)

        self.at("kept 4", lead=0.15)
        self.play(kept_tracker.animate.set_value(10 - 6), run_time=0.55)

        self.at("gusts change fast", lead=0.15)
        self.play(FadeOut(VGroup(inset_group, truck_out, in_lab, out_lab)), run_time=0.55)

        self.at("many readings", lead=0.15)
        # Rapid unnumbered tick marks around the tower's top sensors
        tick_origin = np.array([tower.tower_x, tower.sensor_y, 0.0])
        tick_t = ValueTracker(0.0)
        angles = np.linspace(PI * 0.15, PI * 0.85, 7)

        def mk_ticks():
            phase = tick_t.get_value()
            vg = VGroup()
            for idx, ang in enumerate(angles):
                pulse_r = 0.72 + 0.18 * ((phase * 5.0 + idx * 0.25) % 1.0)
                p1 = tick_origin + pulse_r * np.array([np.cos(ang), np.sin(ang), 0])
                p2 = tick_origin + (pulse_r + 0.18) * np.array([np.cos(ang), np.sin(ang), 0])
                ln = Line(p1, p2, color=WIND_BLUE if idx % 2 == 0 else CO2_CYAN, stroke_width=3.2)
                ln.layout_ok = True
                vg.add(ln)
            return vg

        ticks = always_redraw(mk_ticks)
        self.add(ticks)
        self.play(tick_t.animate.set_value(1.8), run_time=1.8, rate_func=linear)
        self.finish()


class S03HsSensors(SpokenScene):
    """Zoomed tower-top view: Hex hops Grade 7->High school; eddies; vertical wind & gas sensor."""
    def construct(self):
        badge = level_badge(0)  # Start on Grade 7 so the hop to High school is seen
        # Zoomed canopy tops along the bottom
        forest_zoom = build_forest(soil_y=-4.0, treetop_y=-1.45, seed=21)
        # Zoomed tower rising at center
        tower = build_tower(x=0.0, base_y=-3.8, top_y=1.05, base_w=1.55, top_w=0.88)
        boom = Line([-2.3, 1.05, 0], [2.3, 1.05, 0], color=TOWER_GREY, stroke_width=5.0)
        boom.layout_ok = True

        wind_s = VGroup(
            Line([-1.35, 1.05, 0], [-1.35, 1.65, 0], color=WIND_BLUE, stroke_width=4.5),
            Arc(radius=0.34, start_angle=-PI / 2, angle=PI, arc_center=[-1.35, 1.98, 0],
                color=WIND_BLUE, stroke_width=4.2),
            Arc(radius=0.34, start_angle=PI / 2, angle=PI, arc_center=[-1.35, 1.98, 0],
                color=WIND_BLUE, stroke_width=4.2),
        )
        gas_s = RoundedRectangle(corner_radius=0.10, width=0.58, height=1.02,
                                 stroke_color=CO2_CYAN, stroke_width=4.0,
                                 fill_color=CO2_CYAN, fill_opacity=0.22).move_to([1.35, 1.65, 0])
        for s in (*wind_s.family_members_with_points(), gas_s):
            s.layout_ok = True

        swirls = build_eddy_swirls([(-3.8, -0.2), (-1.9, -0.5), (2.2, -0.4), (4.2, -0.1)],
                                   radii=(0.75, 0.68, 0.72, 0.64), stroke_width=4.2)
        self.add(forest_zoom, tower.submobjects[0], tower.submobjects[1], boom, wind_s, gas_s, swirls, badge)

        self.at("air above trees", lead=0.15)
        hop_badge(self, badge, 1, run_time=0.6)

        self.at("eddies", lead=0.15)
        eddies_lab = T("eddies", size=32, color=WIND_BLUE, weight=BOLD).move_to([-4.1, 0.85, 0])
        self.play(FadeIn(eddies_lab), run_time=0.45)

        self.at("vertical wind", lead=0.15)
        treetop_line = DashedLine([-6.4, -1.35, 0], [6.4, -1.35, 0],
                                  color=TEXT, stroke_width=2.6, dash_length=0.20)
        treetop_line.layout_ok = True
        treetop_lab = T("treetop level", size=24, color=TEXT).move_to([-4.8, -1.65, 0])
        vw_up = Arrow([-2.25, 1.45, 0], [-2.25, 2.55, 0], color=WIND_BLUE, stroke_width=6, buff=0)
        vw_dn = Arrow([-2.25, 1.45, 0], [-2.25, 0.35, 0], color=WIND_BLUE, stroke_width=6, buff=0)
        vw_lab = T("vertical wind", size=28, color=WIND_BLUE, weight=BOLD).move_to([-1.85, 2.88, 0])
        self.play(Create(treetop_line), FadeIn(treetop_lab),
                  GrowArrow(vw_up), GrowArrow(vw_dn), FadeIn(vw_lab),
                  wind_s.animate.scale(1.12), run_time=0.75)

        # Highlight vertical component of one gust crossing the treetop line
        gust_v = Arrow([3.2, -2.05, 0], [3.2, -0.45, 0], color=WIND_BLUE, stroke_width=7, buff=0)
        gust_h = Arrow([3.2, -2.05, 0], [4.5, -2.05, 0], color=WIND_BLUE, stroke_width=3.5, buff=0).set_opacity(0.65)
        self.play(GrowArrow(gust_v), GrowArrow(gust_h), run_time=0.6)

        self.at("beside it", lead=0.15)
        gas_lab = T("gas sensor", size=28, color=CO2_CYAN, weight=BOLD).move_to([2.65, 2.55, 0])
        self.play(gas_s.animate.set_fill(opacity=0.55).scale(1.12), FadeIn(gas_lab), run_time=0.6)

        self.at("carbon dioxide", lead=0.15)
        # Highlighted air parcel carrying CO2 dots passing through BOTH sensors together
        parcel_t = ValueTracker(-3.6)
        rng = np.random.default_rng(31)
        rel_offsets = [np.array([rng.uniform(-0.32, 0.32), rng.uniform(-0.22, 0.22), 0]) for _ in range(7)]

        def mk_parcel():
            px = parcel_t.get_value()
            py = 1.75 + 0.14 * np.sin(px * 1.4)
            ring = Ellipse(width=1.08, height=0.78, stroke_color=CO2_CYAN, stroke_width=2.8,
                           fill_color=CO2_CYAN, fill_opacity=0.14).move_to([px, py, 0])
            ring.layout_ok = True
            p_dots = VGroup(*[
                Dot([px + off[0], py + off[1], 0], radius=0.06, color=CO2_CYAN)
                for off in rel_offsets
            ])
            for d in p_dots:
                d.layout_ok = True
            return VGroup(ring, p_dots)

        parcel = always_redraw(mk_parcel)
        co2_lab = T("carbon dioxide", size=28, color=CO2_CYAN, weight=BOLD).move_to([4.40, 1.55, 0])
        self.add(parcel)
        self.play(parcel_t.animate.set_value(1.85), FadeIn(co2_lab), run_time=2.3, rate_func=linear)
        self.finish()


class S04HsCovariance(SpokenScene):
    """Synced live traces of w(t) and c(t), departures multiplied, then balanced gusts -> downward flux."""
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # Two synced live traces computed from anti-correlated eddies (downward flux)
        def w_fn(t):
            return 0.85 * np.sin(1.4 * t) + 0.42 * np.sin(2.9 * t + 0.6)

        def c_fn(t):
            # Rising gusts carry LESS CO2 than sinking gusts -> negative covariance
            return -0.78 * np.sin(1.4 * t) - 0.35 * np.sin(2.9 * t + 0.6) + 0.12 * np.cos(4.1 * t)

        pw = Plot(box=(-4.8, 5.2, -0.05, 1.35), xr=(0, 10), yr=(-1.6, 1.6),
                  xlabel="", ylabel="", color=WIND_BLUE, stroke=2.6)
        pc = Plot(box=(-4.8, 5.2, -2.55, -1.15), xr=(0, 10), yr=(-1.6, 1.6),
                  xlabel="time", ylabel="", color=CO2_CYAN, stroke=2.6)
        w_mean = DashedLine(pw.pt(0, 0), pw.pt(10, 0), color=WIND_BLUE, stroke_width=2.0, dash_length=0.14)
        c_mean = DashedLine(pc.pt(0, 0), pc.pt(10, 0), color=CO2_CYAN, stroke_width=2.0, dash_length=0.14)
        w_lab = T("vertical wind", size=26, color=WIND_BLUE, weight=BOLD).move_to([-4.6, 1.62, 0], aligned_edge=LEFT)
        c_lab = T("CO₂", size=26, color=CO2_CYAN, weight=BOLD).move_to([-4.6, -0.88, 0], aligned_edge=LEFT)
        for m in (w_mean, c_mean):
            m.layout_ok = True

        t_cur = ValueTracker(0.5)
        w_curve = pw.live_curve(w_fn, t_cur, color=WIND_BLUE, width=4.5)
        c_curve = pc.live_curve(c_fn, t_cur, color=CO2_CYAN, width=4.5)
        w_dot = pw.dot(lambda: t_cur.get_value(), lambda: w_fn(t_cur.get_value()), color=WIND_BLUE, ring=TEXT, radius=0.09)
        c_dot = pc.dot(lambda: t_cur.get_value(), lambda: c_fn(t_cur.get_value()), color=CO2_CYAN, ring=TEXT, radius=0.09)

        traces_group = VGroup(pw, pc, w_mean, c_mean, w_lab, c_lab, w_curve, c_curve, w_dot, c_dot)
        self.add(pw, pc, w_mean, c_mean, w_lab, c_lab, w_curve, c_curve, w_dot, c_dot)
        self.play(t_cur.animate.set_value(5.6), run_time=1.35, rate_func=linear)

        self.at("compared with its average", lead=0.15)
        ts = 5.4
        bw = Line(pw.pt(ts, 0), pw.pt(ts, w_fn(ts)), color=GOLD, stroke_width=6.0)
        bc = Line(pc.pt(ts, 0), pc.pt(ts, c_fn(ts)), color=GOLD, stroke_width=6.0)
        bw_lab = T("departure", size=24, color=GOLD).move_to([pw.pt(ts, 0)[0], 1.62, 0])
        bc_lab = T("departure", size=24, color=GOLD).move_to([pc.pt(ts, 0)[0], -0.88, 0])
        self.play(Create(bw), Create(bc), FadeIn(bw_lab), FadeIn(bc_lab), run_time=0.65)

        self.at("multiplying", lead=0.15)
        times_chip = chip("×", color=GOLD, size=34, pad=0.14, fill_opacity=0.25).move_to([pw.pt(ts, 0)[0], -0.45, 0])
        self.play(FadeIn(times_chip, scale=0.7), run_time=0.45)

        self.at("then averaging", lead=0.15)
        sweep = Rectangle(width=1.4, height=4.0, fill_color=NEE_PURPLE, fill_opacity=0.18,
                          stroke_color=NEE_PURPLE, stroke_width=2.0).move_to([-4.1, -0.58, 0])
        sweep.layout_ok = True
        cov_lab = T("covariance = gas flux", size=34, color=TEXT, weight=BOLD).move_to([1.2, 2.55, 0])
        self.add(sweep)
        self.play(
            t_cur.animate.set_value(9.6),
            sweep.animate.move_to([4.4, -0.58, 0]),
            FadeIn(cov_lab),
            run_time=2.4,
            rate_func=linear,
        )

        # Part 2: Balanced up/down gusts carrying sparse vs dense CO2
        self.at("up and down airflow", lead=0.15)
        forest = build_forest(soil_y=-3.2, treetop_y=-1.25, seed=44)
        up_arrow = Arrow([-2.4, -0.95, 0], [-2.4, 1.55, 0], color=WIND_BLUE, stroke_width=10, buff=0)
        dn_arrow = Arrow([2.4, 1.55, 0], [2.4, -0.95, 0], color=WIND_BLUE, stroke_width=10, buff=0)
        up_lab = T("rising gust", size=28, color=WIND_BLUE, weight=BOLD).move_to([-2.4, 2.0, 0])
        dn_lab = T("sinking gust", size=28, color=WIND_BLUE, weight=BOLD).move_to([2.4, 2.0, 0])
        self.play(
            FadeOut(VGroup(traces_group, bw, bc, bw_lab, bc_lab, times_chip, sweep, cov_lab)),
            FadeIn(forest), GrowArrow(up_arrow), GrowArrow(dn_arrow),
            FadeIn(up_lab), FadeIn(dn_lab),
            run_time=0.75,
        )

        self.at("rising gusts carry less", lead=0.15)
        rng = np.random.default_rng(45)
        sparse_dots = VGroup(*[
            Dot([-2.4 + rng.uniform(-0.55, 0.55), rng.uniform(-0.65, 1.3), 0],
                radius=0.075, color=CO2_CYAN)
            for _ in range(4)
        ])
        dense_dots = VGroup(*[
            Dot([2.4 + rng.uniform(-0.68, 0.68), rng.uniform(-0.75, 1.35), 0],
                radius=0.075, color=CO2_CYAN)
            for _ in range(18)
        ])
        for d in (*sparse_dots, *dense_dots):
            d.layout_ok = True
        self.play(FadeIn(sparse_dots), FadeIn(dense_dots), run_time=0.7)

        self.at("net flow is downward", lead=0.15)
        net_arrow = build_flux_arrow(x=0.0, y_start=1.35, y_end=-0.95, color=CO2_CYAN, width=0.45, filled=True)
        net_lab = T("downward flux", size=32, color=CO2_CYAN, weight=BOLD).move_to([0.0, -1.55, 0])
        self.play(FadeIn(net_arrow, shift=DOWN * 0.25), FadeIn(net_lab), run_time=0.65)
        self.finish()


class S05HsUses(SpokenScene):
    """Quick uses: tower slides left; crop scientist, wetland ecologist, forest manager icons."""
    def construct(self):
        badge = level_badge(1)
        forest = build_forest(soil_y=-3.0, treetop_y=-1.25, seed=55)
        tower = build_tower(x=2.3, base_y=-2.85, top_y=0.95)
        self.add(forest, tower, badge)

        # Slide tower left
        tower_lab = T("flux tower", size=28, color=TOWER_GREY, weight=BOLD).move_to([-4.2, 1.68, 0])
        self.play(tower.animate.move_to([-4.2, -0.78, 0]), FadeIn(tower_lab), run_time=0.65)

        # 1. Crop scientist: tiny crop row + rising WHITE water droplets
        self.at("crop scientists", lead=0.15)
        crop_x, crop_y = -1.45, -0.55
        crop_row = VGroup(*[
            Line([crop_x - 0.55 + i * 0.28, crop_y - 0.45, 0],
                 [crop_x - 0.55 + i * 0.28, crop_y + 0.12, 0],
                 color=GPP_GREEN, stroke_width=5.5)
            for i in range(5)
        ])
        crop_base = Line([crop_x - 0.72, crop_y - 0.45, 0], [crop_x + 0.72, crop_y - 0.45, 0],
                         color="#6E5540", stroke_width=5.0)
        drops = VGroup(*[
            Dot([crop_x - 0.35 + i * 0.35, crop_y + 0.35 + (i % 2) * 0.25, 0],
                radius=0.075, color=WATER_WHITE)
            for i in range(3)
        ])
        crop_lab = T("crop scientist", size=24, color=TEXT, weight=BOLD).move_to([crop_x, crop_y - 0.92, 0])
        water_lab = T("water use", size=24, color=WATER_WHITE).move_to([crop_x, crop_y + 1.28, 0])
        crop_g = VGroup(crop_base, crop_row, drops, crop_lab, water_lab)
        self.play(FadeIn(crop_g), drops.animate.shift(UP * 0.26), run_time=0.7)

        # 2. Wetland ecologist: marsh reed clump + grey-outlined methane bubbles
        self.at("wetland ecologists", lead=0.15)
        wet_x, wet_y = 1.85, -0.55
        reeds = VGroup(*[
            Line([wet_x + dx, wet_y - 0.45, 0], [wet_x + dx * 1.45, wet_y + 0.22, 0],
                 color=GPP_GREEN, stroke_width=4.0)
            for dx in (-0.32, -0.10, 0.10, 0.32)
        ])
        water_line = Line([wet_x - 0.72, wet_y - 0.45, 0], [wet_x + 0.72, wet_y - 0.45, 0],
                          color=WIND_BLUE, stroke_width=5.0)
        bubbles = VGroup(*[
            Circle(radius=0.10 + (i % 2) * 0.03, stroke_color=METHANE_GREY, stroke_width=2.8,
                   fill_opacity=0.0).move_to([wet_x - 0.28 + i * 0.28, wet_y + 0.42 + (i % 2) * 0.22, 0])
            for i in range(3)
        ])
        wet_lab = T("wetland ecologist", size=24, color=TEXT, weight=BOLD).move_to([wet_x, wet_y - 0.92, 0])
        ch4_lab = T("methane", size=24, color=METHANE_GREY).move_to([wet_x, wet_y + 1.28, 0])
        wet_g = VGroup(water_line, reeds, bubbles, wet_lab, ch4_lab)
        self.play(FadeIn(wet_g), bubbles.animate.shift(UP * 0.22), run_time=0.7)

        # 3. Forest manager: tiny pine tree beside a small gauge
        self.at("forest managers", lead=0.15)
        for_x, for_y = 5.05, -0.55
        trunk = Rectangle(width=0.14, height=0.35, fill_color="#6E5540", fill_opacity=1.0, stroke_width=0).move_to([for_x - 0.35, for_y - 0.28, 0])
        pine = Polygon([for_x - 0.35, for_y + 0.45, 0], [for_x - 0.72, for_y - 0.14, 0], [for_x + 0.02, for_y - 0.14, 0],
                       fill_color=CANOPY_MID, fill_opacity=1.0, stroke_color=GPP_GREEN, stroke_width=2.2)
        mini_g = RoundedRectangle(corner_radius=0.05, width=0.28, height=0.92,
                                  stroke_color=NEE_PURPLE, stroke_width=2.4,
                                  fill_color="#181524", fill_opacity=0.9).move_to([for_x + 0.38, for_y + 0.02, 0])
        mini_fill = Rectangle(width=0.18, height=0.30, fill_color=NEE_PURPLE, fill_opacity=0.9, stroke_width=0).move_to([for_x + 0.38, for_y - 0.13, 0])
        for_lab = T("forest manager", size=24, color=TEXT, weight=BOLD).move_to([for_x, for_y - 0.92, 0])
        carb_lab = T("carbon exchange", size=24, color=NEE_PURPLE).move_to([for_x, for_y + 1.28, 0])
        for_g = VGroup(trunk, pine, mini_g, mini_fill, for_lab, carb_lab)
        self.play(FadeIn(for_g), run_time=0.7)

        self.wait(0.8)
        self.play(FadeOut(VGroup(crop_g, wet_g, for_g)), run_time=0.55)
        self.finish()


class S06ColReadout(SpokenScene):
    """Hex hops High school->College; storage change; NEE gauge; hollow GPP & Reco arrows; signs."""
    def construct(self):
        badge = level_badge(1)
        forest = build_forest(soil_y=-2.85, treetop_y=-0.75, seed=66)
        tower = build_tower(x=2.3, base_y=-2.85, top_y=0.95)
        dots = build_eddy_dots(n=22, x_range=(-5.6, 2.0), y_range=(-0.55, 1.55), seed=67, radius=0.070)
        swirls = build_eddy_swirls([(-3.2, 0.5), (0.0, 0.65)], radii=(0.62, 0.66), stroke_width=4.0)
        self.add(forest, swirls, dots, tower, badge)

        self.at("averaged and corrected", lead=0.15)
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("stored below", lead=0.15)
        rng = np.random.default_rng(68)
        stored_dots = VGroup(*[
            Dot([rng.uniform(-3.6, 1.2), rng.uniform(-2.15, -0.85), 0], radius=0.075, color=CO2_CYAN)
            for _ in range(14)
        ])
        for d in stored_dots:
            d.layout_ok = True
        store_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.12, width=5.4, height=1.55, stroke_color=CO2_CYAN, stroke_width=2.4),
            num_dashes=32
        ).move_to([-1.2, -1.5, 0])
        store_box.layout_ok = True
        store_txt = T("storage change", size=28, color=CO2_CYAN, weight=BOLD).move_to([-1.2, -2.55, 0])
        store_bg = RoundedRectangle(corner_radius=0.08, width=store_txt.width + 0.28, height=store_txt.height + 0.16,
                                    fill_color=BG, fill_opacity=0.88, stroke_width=0).move_to(store_txt.get_center())
        store_bg.layout_ok = True
        store_lab = VGroup(store_bg, store_txt)
        self.play(FadeIn(stored_dots), Create(store_box), FadeIn(store_lab), run_time=0.75)

        self.at("net ecosystem exchange", lead=0.15)
        self.play(FadeOut(VGroup(stored_dots, store_box, store_lab)), run_time=0.45)
        gauge = build_nee_gauge(x=4.35, y_bottom=-2.15, y_top=1.75, show_needle=False)
        self.play(FadeIn(gauge, shift=LEFT * 0.4), run_time=0.75)

        self.at("gross primary production", lead=0.15)
        gpp_hollow = build_flux_arrow(x=-2.2, y_start=0.55, y_end=-1.35, color=GPP_GREEN, filled=False)
        gpp_lab = T("GPP", size=32, color=GPP_GREEN, weight=BOLD).move_to([-2.2, 0.95, 0])
        self.play(Create(gpp_hollow), FadeIn(gpp_lab), run_time=0.7)

        self.at("ecosystem respiration", lead=0.15)
        reco_hollow = build_flux_arrow(x=0.1, y_start=-1.35, y_end=0.35, color=RECO_AMBER, filled=False)
        reco_lab = T("Reco", size=32, color=RECO_AMBER, weight=BOLD).move_to([0.1, 0.78, 0])
        self.play(Create(reco_hollow), FadeIn(reco_lab), run_time=0.7)

        self.at("release counts positive", lead=0.15)
        self.play(
            gauge.top_lab.animate.scale(1.18),
            gauge.bot_lab.animate.scale(1.18),
            run_time=0.45,
        )
        self.play(
            gauge.top_lab.animate.scale(1 / 1.18),
            gauge.bot_lab.animate.scale(1 / 1.18),
            run_time=0.45,
        )
        self.finish()


class S07ColPredict(SpokenScene):
    """Predict setup: GPP=1,200 (len 2.0), Reco=900 (len 1.5 = 0.75*GPP), NEE gauge shows '?'."""
    def construct(self):
        badge = level_badge(2)
        forest = build_forest()
        tower = build_tower(x=2.3, base_y=-2.85, top_y=0.95)
        gauge = build_nee_gauge(x=4.35, y_bottom=-2.15, y_top=1.75, show_needle=False)
        q_mark = T("?", size=56, color=GOLD, weight=BOLD).move_to([gauge.x, gauge.y_zero, 0])
        tag = T("schematic · suppose", size=24, color=GREY).move_to([3.65, -3.28, 0])
        self.add(forest, tower, gauge, q_mark, tag, badge)

        self.at("fixes", lead=0.15)
        gpp_arrow = build_flux_arrow(x=-2.2, y_start=0.55, y_end=-1.45, color=GPP_GREEN, filled=True)
        gpp_val = M("1,200\ng C m⁻² yr⁻¹", size=22, color=GPP_GREEN, line_spacing=0.85).move_to([-2.2, 1.05, 0])
        gpp_name = T("GPP", size=28, color=GPP_GREEN, weight=BOLD).next_to(gpp_arrow, LEFT, buff=0.16)
        self.play(GrowFromEdge(gpp_arrow, UP), FadeIn(gpp_val), FadeIn(gpp_name), run_time=0.8)

        self.at("respires", lead=0.15)
        # Exact computed ratio: 900 / 1200 = 0.75 -> 0.75 * 2.0 = 1.50 units
        reco_len = (900.0 / 1200.0) * 2.0
        reco_arrow = build_flux_arrow(x=0.1, y_start=-1.45, y_end=-1.45 + reco_len, color=RECO_AMBER, filled=True)
        reco_val = M("900\ng C m⁻² yr⁻¹", size=22, color=RECO_AMBER, line_spacing=0.85).move_to([0.1, 0.56, 0])
        reco_name = T("Reco", size=28, color=RECO_AMBER, weight=BOLD).next_to(reco_arrow, RIGHT, buff=0.16)
        if reco_name.get_right()[0] > 1.85:
            reco_name.next_to(reco_arrow, DOWN, buff=0.14)
        self.play(GrowFromEdge(reco_arrow, DOWN), FadeIn(reco_val), FadeIn(reco_name), run_time=0.8)

        self.at("what nee", lead=0.15)
        q_txt = T("What is NEE?", size=34, color=GOLD, weight=BOLD).move_to([-1.0, 2.05, 0])
        self.play(FadeIn(q_txt), run_time=0.55)
        self.finish()


class S08Pause(PredictPause):
    """Hold s07 picture still for 4.5 seconds with no answer shown."""
    QUESTION = ""
    OPTIONS = ()
    RING_AT = (6.05, -2.95, 0)
    SECONDS = 4.5

    def backdrop(self):
        return build_s07_world(with_badge=False, with_question=True)

    def construct(self):
        self.add(self.backdrop())
        ring, run = countdown(self.SECONDS, center=self.RING_AT)
        self.add(ring)
        self.play(run)
        self.finish()


class S09ColAnswer(SpokenScene):
    """Answer: NEE tracker settles to -300; equation transforms; bracket marks 300 net sink."""
    def construct(self):
        world = build_s07_world(with_badge=True, with_question=True)
        self.add(world)
        gauge = world.gauge

        nee_val = ValueTracker(0.0)
        bar, needle = build_tracked_nee_bar(gauge, nee_val)
        nee_readout = always_redraw(
            lambda: M(f"{int(round(nee_val.get_value())):+d}", size=30, color=NEE_PURPLE)
            .move_to([gauge.x, gauge.y_bottom - 0.42, 0])
        )

        self.at("minus 300", lead=0.15)
        self.play(FadeOut(world.q_txt), FadeOut(world.q_mark), run_time=0.35)
        self.add(bar, needle, nee_readout)
        self.play(nee_val.animate.set_value(900 - 1200), run_time=0.95, rate_func=smooth)

        self.at("nee equals", lead=0.15)
        eq_nee = M("NEE", size=40, color=NEE_PURPLE)
        eq_e1 = M("=", size=40, color=TEXT)
        eq_reco = M("Reco", size=40, color=RECO_AMBER)
        eq_m1 = M("−", size=40, color=TEXT)
        eq_gpp = M("GPP", size=40, color=GPP_GREEN)
        eq_sym = VGroup(eq_nee, eq_e1, eq_reco, eq_m1, eq_gpp).arrange(RIGHT, buff=0.22).move_to([-0.8, 2.35, 0])
        self.play(Write(eq_sym), run_time=0.9)

        self.at("900 minus 1200", lead=0.15)
        n_900 = M("900", size=40, color=RECO_AMBER)
        n_m1 = M("−", size=40, color=TEXT)
        n_1200 = M("1,200", size=40, color=GPP_GREEN)
        n_eq = M("=", size=40, color=TEXT)
        n_res = M("−300", size=40, color=NEE_PURPLE)
        eq_num = VGroup(n_900, n_m1, n_1200, n_eq, n_res).arrange(RIGHT, buff=0.20).move_to([-0.8, 2.35, 0])
        units_lab = M("g C m⁻² yr⁻¹", size=24, color=TEXT).next_to(eq_num, DOWN, buff=0.14)
        gpp_num = M("1,200", size=26, color=GPP_GREEN).move_to([-2.2, 0.90, 0])
        reco_num = M("900", size=26, color=RECO_AMBER).move_to([0.1, 0.40, 0])
        self.play(
            ReplacementTransform(eq_sym, eq_num),
            FadeIn(units_lab),
            FadeOut(world.gpp_val),
            FadeOut(world.reco_val),
            FadeIn(gpp_num),
            FadeIn(reco_num),
            run_time=0.95,
        )

        self.at("uptake beat release", lead=0.15)
        self.play(FadeOut(eq_num), FadeOut(units_lab), run_time=0.45)
        # Bracket marking exact extra 0.5-unit length of GPP (2.0) over Reco (1.5)
        br_top = 0.55
        br_bot = 0.05
        bracket = BraceBetweenPoints([-1.58, br_bot, 0], [-1.58, br_top, 0], direction=RIGHT, color=NEE_PURPLE)
        bracket.layout_ok = True
        sink_lab = T("net carbon sink: 300", size=30, color=NEE_PURPLE, weight=BOLD).move_to([-0.8, 2.15, 0])
        self.play(Create(bracket), FadeIn(sink_lab), run_time=0.7)
        self.finish()


class S10GradPartition(SpokenScene):
    """Hex hops College->Graduate; night shows Reco only; day shows dashed modeled GPP/Reco."""
    def construct(self):
        badge = level_badge(2)
        sky_night = Rectangle(width=14.6, height=8.4, fill_color=SKY_NIGHT, fill_opacity=0.0, stroke_width=0)
        sky_night.set_z_index(-12)
        sky_night.layout_ok = True

        forest = build_forest()
        tower = build_tower(x=2.3, base_y=-2.85, top_y=0.95)
        gauge = build_nee_gauge(x=4.35, y_bottom=-2.15, y_top=1.75, title="annual NEE", show_needle=False)
        nee_val = ValueTracker(-300.0)
        bar, needle = build_tracked_nee_bar(gauge, nee_val)
        nee_num = M("−300", size=30, color=NEE_PURPLE).move_to([gauge.x, gauge.y_bottom - 0.42, 0])

        gpp_solid = build_flux_arrow(x=-2.2, y_start=0.55, y_end=-1.45, color=GPP_GREEN, filled=True)
        reco_solid = build_flux_arrow(x=0.1, y_start=-1.45, y_end=0.05, color=RECO_AMBER, filled=True)

        swirls = build_eddy_swirls([(-3.2, 0.7), (0.0, 0.8)], radii=(0.55, 0.60))
        dots = build_eddy_dots(n=20, x_range=(-5.2, 2.0), y_range=(-0.55, 1.55), seed=101)
        self.add(sky_night, forest, swirls, dots, tower, gauge, bar, needle, nee_num, gpp_solid, reco_solid, badge)

        self.at("what could fool", lead=0.15)
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("only net exchange", lead=0.15)
        gpp_h = build_flux_arrow(x=-2.2, y_start=0.55, y_end=-1.45, color=GPP_GREEN, filled=False)
        reco_h = build_flux_arrow(x=0.1, y_start=-1.45, y_end=0.05, color=RECO_AMBER, filled=False)
        qg = T("?", size=42, color=GPP_GREEN, weight=BOLD).move_to(gpp_h.get_center())
        qr = T("?", size=42, color=RECO_AMBER, weight=BOLD).move_to(reco_h.get_center())
        self.play(
            Transform(gpp_solid, gpp_h),
            Transform(reco_solid, reco_h),
            FadeIn(qg), FadeIn(qr),
            FadeOut(nee_num),
            run_time=0.75,
        )

        self.at("at night", lead=0.15)
        # Crescent moon icon (clear of badge & top-right Hex mark)
        m1 = Circle(radius=0.34, fill_color=GOLD, fill_opacity=0.95, stroke_width=0).move_to([1.0, 2.45, 0])
        m2 = Circle(radius=0.28, fill_color=SKY_NIGHT, fill_opacity=1.0, stroke_width=0).move_to([1.14, 2.52, 0])
        moon = VGroup(m1, m2)
        moon.layout_ok = True
        night_title = T("night NEE", size=30, color=NEE_PURPLE, weight=BOLD).move_to(gauge.title_lab.get_center())
        reco_night = build_flux_arrow(x=0.1, y_start=-1.45, y_end=0.05, color=RECO_AMBER, filled=True)
        reco_lab = T("Reco", size=28, color=RECO_AMBER, weight=BOLD).move_to([0.1, 0.45, 0])

        self.play(
            sky_night.animate.set_fill(opacity=0.72),
            FadeIn(moon),
            FadeOut(gpp_solid), FadeOut(qg), FadeOut(qr),
            Transform(reco_solid, reco_night),
            FadeIn(reco_lab),
            swap(gauge.title_lab, night_title, run_time=0.5),
            nee_val.animate.set_value(320.0),  # unnumbered positive reading matching Reco
            run_time=0.95,
        )
        gauge.title_lab = night_title

        self.at("partitioning model", lead=0.15)
        day_title = T("day NEE", size=30, color=NEE_PURPLE, weight=BOLD).move_to(gauge.title_lab.get_center())
        reco_dashed = build_flux_arrow(x=0.1, y_start=-1.45, y_end=0.05, color=RECO_AMBER, filled=False, dashed=True)
        mod_lab = T("modeled", size=24, color=RECO_AMBER).next_to(reco_dashed, RIGHT, buff=0.12)
        if mod_lab.get_right()[0] > 1.85:
            mod_lab.move_to([0.1, -1.78, 0])

        gpp_dashed = build_flux_arrow(x=-2.2, y_start=0.55, y_end=-1.45, color=GPP_GREEN, filled=False, dashed=True)
        eq_part = T("GPP = modeled Reco + net uptake", size=28, color=GPP_GREEN, weight=BOLD).move_to([-0.55, 2.05, 0])
        tag = scope_tag("partitioning model · schematic")

        self.play(
            sky_night.animate.set_fill(opacity=0.0),
            FadeOut(moon),
            swap(gauge.title_lab, day_title, run_time=0.5),
            nee_val.animate.set_value(-260.0),  # unnumbered negative daytime reading
            FadeOut(reco_solid), FadeIn(reco_dashed), FadeIn(mod_lab),
            Create(gpp_dashed),
            FadeIn(eq_part), FadeIn(tag),
            run_time=1.1,
        )
        self.finish()


class S11GradLimits(SpokenScene):
    """Three checks: calm-night CO2 pooling, model spread on GPP, and sign convention flip."""
    def construct(self):
        badge = level_badge(3)
        sky_night = Rectangle(width=14.6, height=8.4, fill_color=SKY_NIGHT, fill_opacity=0.72, stroke_width=0)
        sky_night.set_z_index(-12)
        sky_night.layout_ok = True
        forest = build_forest()
        tower = build_tower(x=2.3, base_y=-2.85, top_y=0.95)
        m1 = Circle(radius=0.34, fill_color=GOLD, fill_opacity=0.95, stroke_width=0).move_to([1.0, 2.45, 0])
        m2 = Circle(radius=0.28, fill_color=SKY_NIGHT, fill_opacity=1.0, stroke_width=0).move_to([1.14, 2.52, 0])
        moon = VGroup(m1, m2)
        moon.layout_ok = True

        calm = ValueTracker(0.0)
        dots = build_eddy_dots(n=24, x_range=(-5.2, 2.0), y_range=(-0.55, 1.55), seed=111, calm=calm, pool_y=-1.45)
        swirls = build_eddy_swirls([(-3.2, 0.7), (0.0, 0.8)], radii=(0.55, 0.60))

        # Solid AMBER Reco arrow stays the SAME SIZE throughout Check 1
        reco_arrow = build_flux_arrow(x=-0.5, y_start=-1.45, y_end=0.05, color=RECO_AMBER, filled=True)
        reco_lab = T("Reco", size=26, color=RECO_AMBER, weight=BOLD).move_to([-0.5, 0.40, 0])

        # Separate neutral grey "tower flux" bar readout on the right
        flux_t = ValueTracker(1.0)
        tf_box = RoundedRectangle(corner_radius=0.08, width=0.52, height=2.6,
                                  stroke_color=TOWER_GREY, stroke_width=2.6,
                                  fill_color="#1A1E28", fill_opacity=0.9).move_to([4.65, -0.35, 0])
        tf_fill = always_redraw(lambda: Rectangle(
            width=0.38, height=max(0.06, 2.38 * flux_t.get_value()),
            fill_color=TOWER_GREY, fill_opacity=0.88, stroke_width=0
        ).move_to([4.65, -1.54 + 1.19 * flux_t.get_value(), 0]))
        tf_lab = T("tower flux", size=26, color=TOWER_GREY, weight=BOLD).next_to(tf_box, UP, buff=0.18)

        self.add(sky_night, forest, moon, swirls, dots, tower, reco_arrow, reco_lab, tf_box, tf_fill, tf_lab, badge)

        self.at("calm nights", lead=0.15)
        swirls.clear_updaters()
        flat_wind = VGroup(
            DashedLine([-4.4, 0.55, 0], [-1.8, 0.55, 0], color=WIND_BLUE, stroke_width=2.8, dash_length=0.22),
            DashedLine([-1.0, 0.72, 0], [1.4, 0.72, 0], color=WIND_BLUE, stroke_width=2.8, dash_length=0.22),
        )
        for fw in flat_wind:
            fw.layout_ok = True
        red_layer = RoundedRectangle(corner_radius=0.12, width=7.4, height=1.15,
                                     stroke_color=CAUTION_RED, stroke_width=3.0,
                                     fill_color=CAUTION_RED, fill_opacity=0.14).move_to([-1.6, -1.48, 0])
        red_layer.layout_ok = True
        calm_lab = T("calm air hides release", size=28, color=CAUTION_RED, weight=BOLD).move_to([-1.6, 1.55, 0])
        self.play(
            calm.animate.set_value(0.95),
            FadeOut(swirls),
            FadeIn(flat_wind),
            flux_t.animate.set_value(0.24),
            FadeIn(red_layer),
            FadeIn(calm_lab),
            run_time=1.35,
        )

        # Check 2: Different models shift GPP outlines while NEE stays fixed at -300
        self.at("different models", lead=0.15)
        self.play(
            sky_night.animate.set_fill(opacity=0.0),
            FadeOut(VGroup(moon, red_layer, calm_lab, tf_box, tf_fill, tf_lab, flat_wind, dots)),
            run_time=0.55,
        )
        gauge = build_nee_gauge(x=4.35, y_bottom=-2.15, y_top=1.75, show_needle=False)
        nee_t = ValueTracker(-300.0)
        bar, needle = build_tracked_nee_bar(gauge, nee_t)
        nee_txt = always_redraw(
            lambda: M(f"{int(round(nee_t.get_value())):+d}", size=30, color=NEE_PURPLE)
            .move_to([gauge.x, gauge.y_bottom - 0.42, 0])
        )
        gpp_mid = build_flux_arrow(x=-2.2, y_start=0.55, y_end=-1.45, color=GPP_GREEN, filled=False, dashed=True)
        gpp_low = build_flux_arrow(x=-2.2, y_start=0.55, y_end=-1.18, color=GPP_GREEN, filled=False, dashed=True, opacity=0.45)
        gpp_hi = build_flux_arrow(x=-2.2, y_start=0.55, y_end=-1.72, color=GPP_GREEN, filled=False, dashed=True, opacity=0.45)
        gpp_lab = T("GPP", size=28, color=GPP_GREEN, weight=BOLD).move_to([-2.2, 0.92, 0])

        self.play(FadeIn(gauge), FadeIn(bar), FadeIn(needle), FadeIn(nee_txt),
                  FadeIn(gpp_mid), FadeIn(gpp_lab), run_time=0.55)
        self.play(FadeIn(gpp_low), run_time=0.35)
        self.play(FadeIn(gpp_hi), run_time=0.35)

        self.at("not independent proof", lead=0.15)
        caution = chip("not independent proof", color=CAUTION_RED, size=26, pad=0.18).move_to([-0.8, 2.05, 0])
        self.play(FadeIn(caution), run_time=0.45)

        # Check 3: Opposite sign convention (-300 -> +300 -> -300)
        self.at("opposite sign", lead=0.15)
        top_swap = T("uptake (+)", size=24, color=GPP_GREEN).move_to(gauge.top_lab.get_center())
        bot_swap = T("release (−)", size=24, color=RECO_AMBER).move_to(gauge.bot_lab.get_center())
        conv_lab = T("uptake positive", size=28, color=NEE_PURPLE, weight=BOLD).move_to([-0.8, 2.05, 0])
        self.play(
            swap(caution, conv_lab, run_time=0.45),
            swap(gauge.top_lab, top_swap, run_time=0.45),
            swap(gauge.bot_lab, bot_swap, run_time=0.45),
            nee_t.animate.set_value(300.0),
            run_time=0.95,
        )
        gauge.top_lab = top_swap
        gauge.bot_lab = bot_swap

        # Return to original release-positive convention (-300)
        self.wait(0.85)
        top_orig = T("release (+)", size=24, color=RECO_AMBER).move_to(gauge.top_lab.get_center())
        bot_orig = T("uptake (−)", size=24, color=GPP_GREEN).move_to(gauge.bot_lab.get_center())
        self.play(
            FadeOut(conv_lab),
            swap(gauge.top_lab, top_orig, run_time=0.4),
            swap(gauge.bot_lab, bot_orig, run_time=0.4),
            nee_t.animate.set_value(-300.0),
            run_time=0.75,
        )
        self.finish()


class S12GradEnabled(SpokenScene):
    """Tower slides left; continental flux networks, satellite carbon maps, global climate models."""
    def construct(self):
        badge = level_badge(3)
        forest = build_forest(soil_y=-3.0, treetop_y=-1.25, seed=122)
        tower = build_tower(x=2.3, base_y=-2.85, top_y=0.95)
        self.add(forest, tower, badge)

        tower_lab = T("flux tower", size=28, color=TOWER_GREY, weight=BOLD).move_to([-4.2, 1.68, 0])
        self.play(tower.animate.move_to([-4.2, -0.78, 0]), FadeIn(tower_lab), run_time=0.6)

        # 1. Continental flux networks (arc of connected tower pins)
        self.at("continental flux", lead=0.15)
        nx, ny = -1.25, -0.45
        arc = Arc(radius=0.82, start_angle=PI * 0.12, angle=PI * 0.76,
                  arc_center=[nx, ny - 0.55, 0], color=TOWER_GREY, stroke_width=2.6)
        pins = VGroup()
        for ang in np.linspace(PI * 0.22, PI * 0.78, 5):
            pt = np.array([nx, ny - 0.55, 0]) + 0.82 * np.array([np.cos(ang), np.sin(ang), 0])
            pins.add(Line(pt, pt + UP * 0.24, color=CO2_CYAN, stroke_width=3.2))
            pins.add(Dot(pt + UP * 0.24, radius=0.06, color=CO2_CYAN))
        n_lab = T("continental\nflux networks", size=24, color=TEXT, line_spacing=0.85).move_to([nx, ny - 1.05, 0])
        net_g = VGroup(arc, pins, n_lab)
        self.play(FadeIn(net_g), run_time=0.65)

        # 2. Satellite carbon maps (small satellite scanning colored land grid)
        self.at("satellite carbon", lead=0.15)
        sx, sy = 1.95, -0.45
        grid = VGroup()
        colors_g = [CANOPY_MID, GPP_GREEN, CO2_CYAN, "#2B4F38"]
        for r in range(3):
            for c in range(3):
                sq = Square(side_length=0.28, fill_color=colors_g[(r * 3 + c) % len(colors_g)],
                            fill_opacity=0.85, stroke_color=BG, stroke_width=1.4)
                sq.move_to([sx - 0.29 + c * 0.29, sy - 0.45 + r * 0.29, 0])
                grid.add(sq)
        sat_body = Rectangle(width=0.34, height=0.20, fill_color=TEXT, fill_opacity=0.95, stroke_width=0).move_to([sx, sy + 0.78, 0])
        sat_w1 = Rectangle(width=0.28, height=0.14, fill_color=WIND_BLUE, fill_opacity=0.9, stroke_width=0).next_to(sat_body, LEFT, buff=0.05)
        sat_w2 = Rectangle(width=0.28, height=0.14, fill_color=WIND_BLUE, fill_opacity=0.9, stroke_width=0).next_to(sat_body, RIGHT, buff=0.05)
        scan = Polygon([sx, sy + 0.66, 0], [sx - 0.44, sy - 0.02, 0], [sx + 0.44, sy - 0.02, 0],
                       fill_color=CO2_CYAN, fill_opacity=0.18, stroke_color=CO2_CYAN, stroke_width=1.5)
        scan.layout_ok = True
        s_lab = T("satellite\ncarbon maps", size=24, color=TEXT, line_spacing=0.85).move_to([sx, sy - 1.05, 0])
        sat_g = VGroup(grid, scan, sat_body, sat_w1, sat_w2, s_lab)
        self.play(FadeIn(sat_g), run_time=0.65)

        # 3. Global climate models (small monitor showing schematic grid over globe)
        self.at("global climate", lead=0.15)
        gx, gy = 5.05, -0.45
        mon = RoundedRectangle(corner_radius=0.10, width=1.45, height=1.18,
                               stroke_color=TEXT, stroke_width=2.6, fill_color="#161D28", fill_opacity=1.0).move_to([gx, gy + 0.02, 0])
        globe = Circle(radius=0.40, stroke_color=TOWER_GREY, stroke_width=2.2,
                       fill_color="#233044", fill_opacity=0.95).move_to(mon.get_center())
        g_lines = VGroup(
            Line(globe.get_left(), globe.get_right(), color=TOWER_GREY, stroke_width=1.5),
            Line(globe.get_bottom(), globe.get_top(), color=TOWER_GREY, stroke_width=1.5),
            Ellipse(width=0.44, height=0.80, stroke_color=TOWER_GREY, stroke_width=1.5).move_to(globe.get_center()),
            Line(globe.get_left() + UP * 0.20 + RIGHT * 0.06, globe.get_right() + UP * 0.20 + LEFT * 0.06, color=TOWER_GREY, stroke_width=1.2),
            Line(globe.get_left() + DOWN * 0.20 + RIGHT * 0.06, globe.get_right() + DOWN * 0.20 + LEFT * 0.06, color=TOWER_GREY, stroke_width=1.2),
        )
        stand = Line([gx, mon.get_bottom()[1], 0], [gx, mon.get_bottom()[1] - 0.16, 0], color=TEXT, stroke_width=3.5)
        g_lab = T("global climate\nmodels", size=24, color=TEXT, line_spacing=0.85).move_to([gx, gy - 1.05, 0])
        glob_g = VGroup(mon, globe, g_lines, stand, g_lab)
        self.play(FadeIn(glob_g), run_time=0.65)

        self.wait(0.75)
        self.play(FadeOut(VGroup(net_g, sat_g, glob_g)), run_time=0.5)
        self.finish()


class S13Close(SpokenScene):
    """Corner badge expands to full HopLadder (here=3); 4 rungs fill on cues beside live forest."""
    def construct(self):
        # Right half: restored forest + tower + moving eddies + NEE -300 + dashed GPP
        forest = build_forest(x_min=-0.05, x_max=7.2, soil_y=-2.85, treetop_y=-0.95, seed=133)
        # Soft horizontal fade on left edge of forest/soil so it blends smoothly into BG
        fade_edge = VGroup()
        n_strips = 24
        x0, x1 = -0.10, 1.25
        sw = (x1 - x0) / n_strips
        for i in range(n_strips):
            t = i / (n_strips - 1)
            alpha = float((1.0 - t) ** 1.4)
            strip = Rectangle(
                width=sw + 0.015, height=4.15,
                fill_color=BG, fill_opacity=alpha, stroke_width=0,
            ).move_to([x0 + (i + 0.5) * sw, -2.02, 0])
            strip.layout_ok = True
            fade_edge.add(strip)
        fade_edge.set_z_index(-3)

        tower = build_tower(x=2.70, base_y=-2.85, top_y=0.75, base_w=0.62, top_w=0.30)
        swirls = build_eddy_swirls([(1.85, 1.38), (3.45, 1.38)], radii=(0.40, 0.38))
        dots = build_eddy_dots(n=14, x_range=(1.45, 3.85), y_range=(-0.55, 1.65), seed=134)
        gauge = build_nee_gauge(x=4.45, y_bottom=-2.15, y_top=1.55, show_needle=True, value=-300.0)
        nee_num = M("−300", size=28, color=NEE_PURPLE).move_to([gauge.x, gauge.y_bottom - 0.42, 0])
        gpp_d = build_flux_arrow(x=1.45, y_start=0.20, y_end=-1.45, color=GPP_GREEN, filled=False, dashed=True)
        gpp_lab = T("GPP", size=24, color=GPP_GREEN, weight=BOLD).next_to(gpp_d, UP, buff=0.14)
        pulse(gpp_d, base=3.0, amp=1.0, speed=3.2)

        # Full HopLadder on the left
        lad = HopLadder(
            [
                {"level": "Grade 7"},
                {"level": "High school"},
                {"level": "College"},
                {"level": "Graduate"},
            ],
            here=3,
            x=-5.75,
            y_bottom=-2.45,
            spacing=1.40,
            text_w=5.35,
            hex_h=0.58,
            level_size=22,
            title_size=24,
        )

        self.add(forest, fade_edge, swirls, dots, tower, gauge, nee_num, gpp_d, gpp_lab, lad)

        self.at("eddy", lead=0.15)
        self.play(FadeIn(lad.fill(0, "Track gas riding swirling gusts")), run_time=0.45)

        self.at("pairs", lead=0.15)
        self.play(FadeIn(lad.fill(1, "Pair vertical wind with gas")), run_time=0.45)

        self.at("gas", lead=0.15)
        self.play(FadeIn(lad.fill(2, "Release positive, uptake negative")), run_time=0.45)

        self.at("measure", lead=0.15)
        self.play(FadeIn(lad.fill(3, "Check wind, sign, and model")), run_time=0.45)

        self.finish()


class S14End(EndCard):
    LINE = "Eddy covariance pairs wind with gas to measure net exchange;\nphotosynthesis still needs a model."
