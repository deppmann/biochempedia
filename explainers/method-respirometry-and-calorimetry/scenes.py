# ==============================================================================
# Respirometry — Ladder Film (method-respirometry-and-calorimetry-ladder)
#
# COLOUR MAP (one colour per concept, kept constant across the entire film):
#   TEAL        (#3FB8C0)  Oxygen / respirometry (O2 dots, inlet/outlet bars, drop, uptake readout)
#   ORANGE_C    (#FF6B35)  Heat / calorimetry (dashed outline in s11_grad_limits only)
#   CELLS_AMBER (#B08044)  Living cells fill inside the uncapped glass flask (distinct from GOLD & ORANGE_C)
#   GOLD        (#D4A843)  Level badge highlight & question mark
#   GREEN       (#83C167)  Pass / expected target outline / zero line / Chamber B highlight
#   RED         (#FC6255)  Error drift, shortfall/leak
#   AIR_GRAY    (#9AA3B2)  Neutral airflow arrows & chamber outlines
#   TEXT        (#E8EAF0)  Primary labels, ladder rails/rungs
#
# ONE WORLD CARRIED:
#   A transparent leak-tight flow-through chamber with left inlet port/pipe, right outlet port/pipe,
#   and an uncapped glass flask containing living cells (static amber fill). Neutral airflow arrows
#   move steadily left to right. Teal O2 dots ride the air in; some vanish into the flask mouth; fewer
#   leave through the outlet.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (computed from the lesson's model/values):
#   s00_g7_hook         Airflow arrows move continuously through the chamber; '?' appears over flask & pulses.
#   s02_g7_analogy      TEAL O2 dots ride airflow; faster energy use increases dots absorbed into flask while airflow stays steady.
#   s03_hs_respirometry Sensors on ports; O2 dots absorbed into flask; inlet/outlet bars rise; bracket snaps on 'oxygen drop'; uptake readout linked.
#   s05_hs_uses         Chamber shrinks to left icon; exercise physiologist & ecologist objects appear one per clause.
#   s06_col_readout     Real-looking noisy O2 trace (21% -> 16% -> 21%) synced to flask sliding in/out; faster air dashed curve; '=' flow badges.
#   s07_col_predict     Two side-by-side schematic chambers: A (21%->16%, 20 mL/min) and B (21%->20%, 400 mL/min), bars scaled to exact ratios.
#   s09_col_answer      Panel B highlights green; single equation steps through exact drops & rates, collapsing to 1 vs 4 mL O2/min bars (4x).
#   s10_grad_controls   Control 1 empty chamber; noisy uptake trace hugs '0' (green pass: 0) then red dashed error trace drifts above 0.
#   s10b_grad_steady    Control 2 alcohol burn; total O2 used bar fills expected (green pass) vs leaking seam shortfall (red).
#   s11_grad_limits     Single chamber with checks-passed O2 uptake; dashed orange heat-ripple outline names calorimetry (not measured).
#   s13_close           Corner badge grows into full HopLadder at left; calm chamber runs at right; all 4 rung lines fill on cues.
# ==============================================================================

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# Film-specific concept colours (clearly distinct on dark BG #0f1117)
ORANGE_C = "#FF6B35"     # heat / calorimetry
CELLS_AMBER = "#B08044"  # living cells fill (earthy, distinct from ORANGE_C and GOLD)
CELLS_WARM = "#D46E3A"   # warmed cells tint (s10b_grad_steady only)
AIR_GRAY = "#9AA3B2"     # neutral airflow arrows & chamber walls
PANEL_TINT = "#181d29"   # subtle chamber/panel glass backing

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------------------
# Level badge helper (same size and position in every spoken scene after title)
# Box: x in [-6.3, -3.6], y in [1.7, 3.5]
# ------------------------------------------------------------------------------
def level_badge(level_index):
    """Mini 4-rung HopLadder in top-left safe box with Hex on rung level_index."""
    x = -5.95
    y_bot = 1.92
    spacing = 0.36
    half = 0.24
    top_y = y_bot + 3 * spacing
    rails = VGroup(
        Line([x - half, y_bot - 0.14, 0], [x - half, top_y + 0.34, 0], color=TEXT, stroke_width=3.2),
        Line([x + half, y_bot - 0.14, 0], [x + half, top_y + 0.34, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=4.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line(
        [x - half * 0.85, y_bot + level_index * spacing, 0],
        [x + half * 0.85, y_bot + level_index * spacing, 0],
        color=GOLD, stroke_width=4.8,
    )
    gold.layout_ok = True
    hexm = hex_mascot(0.44)
    hexm.move_to([x, y_bot + level_index * spacing + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True
    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.22, (y_bot + top_y) / 2, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold, hexm, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hexm
    g.label = label
    g.x = x
    g.y_bot = y_bot
    g.spacing = spacing
    g.half = half
    return g


def hop_badge(scene, badge, to_level, run_time=0.6):
    """Hex hops up one rung in a short arc, gold moves up, label swaps cleanly (no overlap)."""
    target_y = badge.y_bot + to_level * badge.spacing
    hex_target = np.array([badge.x, target_y + badge.hex.height / 2 + 0.03, 0])
    new_lab = T(LEVEL_NAMES[to_level], size=32, color=GOLD, weight=BOLD)
    new_lab.move_to([badge.x + badge.half + 0.22, (badge.y_bot + badge.y_bot + 3 * badge.spacing) / 2, 0],
                    aligned_edge=LEFT)
    old_lab = badge.label
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(hex_target),
        badge.gold.animate.move_to([badge.x, target_y, 0]),
        FadeOut(old_lab, run_time=run_time * 0.4),
        run_time=run_time * 0.75,
        rate_func=smooth,
    )
    scene.remove(old_lab)
    badge.remove(old_lab)
    badge.add(new_lab)
    badge.label = new_lab
    scene.play(
        FadeIn(new_lab, run_time=run_time * 0.4),
        badge.animate.scale(1.10),
        rate_func=there_and_back,
        run_time=0.25,
    )
    new_lab.set_opacity(1.0)


# ------------------------------------------------------------------------------
# Shared chamber world builders
# ------------------------------------------------------------------------------
def make_flask(center, scale=1.0, fill_color=CELLS_AMBER, label_text="living\ncells", show_label=True):
    """Uncapped glass flask with static amber living-cells fill. Wider body so label fits inside."""
    c = np.array(center, dtype=float)
    w = 2.05 * scale
    h_body = 1.62 * scale
    neck_w = 0.68 * scale
    neck_h = 0.65 * scale
    bot_y = c[1] - h_body * 0.55
    shoulder_y = bot_y + h_body * 0.72
    neck_bot_y = bot_y + h_body
    top_y = neck_bot_y + neck_h

    pts = [
        [c[0] - neck_w / 2, top_y, 0],
        [c[0] - neck_w / 2, neck_bot_y, 0],
        [c[0] - w / 2, shoulder_y, 0],
        [c[0] - w / 2, bot_y + 0.16 * scale, 0],
        [c[0] - w / 2 + 0.16 * scale, bot_y, 0],
        [c[0] + w / 2 - 0.16 * scale, bot_y, 0],
        [c[0] + w / 2, bot_y + 0.16 * scale, 0],
        [c[0] + w / 2, shoulder_y, 0],
        [c[0] + neck_w / 2, neck_bot_y, 0],
        [c[0] + neck_w / 2, top_y, 0],
    ]
    glass = VMobject(stroke_color=TEXT, stroke_width=3.6 * max(0.75, scale), fill_color=TEAL, fill_opacity=0.08)
    glass.set_points_as_corners(pts)

    lip_l = Line([c[0] - neck_w / 2 - 0.09 * scale, top_y, 0], [c[0] - neck_w / 2 + 0.02 * scale, top_y, 0],
                 color=TEXT, stroke_width=3.4 * max(0.75, scale))
    lip_r = Line([c[0] + neck_w / 2 - 0.02 * scale, top_y, 0], [c[0] + neck_w / 2 + 0.09 * scale, top_y, 0],
                 color=TEXT, stroke_width=3.4 * max(0.75, scale))

    fill_h = h_body * 0.62
    fill_pts = [
        [c[0] - w / 2 + 0.07 * scale, bot_y + fill_h, 0],
        [c[0] - w / 2 + 0.07 * scale, bot_y + 0.16 * scale, 0],
        [c[0] - w / 2 + 0.18 * scale, bot_y + 0.06 * scale, 0],
        [c[0] + w / 2 - 0.18 * scale, bot_y + 0.06 * scale, 0],
        [c[0] + w / 2 - 0.07 * scale, bot_y + 0.16 * scale, 0],
        [c[0] + w / 2 - 0.07 * scale, bot_y + fill_h, 0],
    ]
    fill = Polygon(*fill_pts, stroke_color=fill_color, stroke_width=1.8, fill_color=fill_color, fill_opacity=0.88)

    g = VGroup(fill, glass, lip_l, lip_r)
    g.glass = glass
    g.fill = fill
    g.mouth = np.array([c[0], top_y, 0])
    g.fill_center = np.array([c[0], bot_y + fill_h * 0.50, 0])
    if show_label and label_text:
        lab = T(label_text, size=max(22, int(23 * min(scale, 1.05))), color=TEXT, weight=BOLD, line_spacing=0.85)
        lab.move_to(g.fill_center)
        lab.layout_ok = True  # intentionally sits inside the flask fill polygon
        g.add(lab)
        g.label = lab
    else:
        g.label = None
    return g


def make_chamber(center=(0.0, -0.25, 0), w=5.6, h=3.6, port_len=0.95, port_h=0.62,
                 with_flask=True, flask_label="living\ncells", flask_scale=1.05):
    """Transparent leak-tight chamber with left inlet port and right outlet port."""
    c = np.array(center, dtype=float)
    x0, x1 = c[0] - w / 2, c[0] + w / 2
    y0, y1 = c[1] - h / 2, c[1] + h / 2
    py = c[1] + h * 0.19
    pt, pb = py + port_h / 2, py - port_h / 2

    walls = VGroup(
        Line([x0, pt, 0], [x0, y1, 0]),
        Line([x0, y1, 0], [x1, y1, 0]),
        Line([x1, y1, 0], [x1, pt, 0]),
        Line([x1, pb, 0], [x1, y0, 0]),
        Line([x1, y0, 0], [x0, y0, 0]),
        Line([x0, y0, 0], [x0, pb, 0]),
    ).set_stroke(AIR_GRAY, 4.6)
    bg = Rectangle(width=w, height=h, stroke_width=0, fill_color=PANEL_TINT, fill_opacity=0.92).move_to(c)

    in_pipe = VGroup(
        Line([x0 - port_len, pt, 0], [x0, pt, 0]),
        Line([x0 - port_len, pb, 0], [x0, pb, 0]),
    ).set_stroke(AIR_GRAY, 4.6)
    out_pipe = VGroup(
        Line([x1, pt, 0], [x1 + port_len, pt, 0]),
        Line([x1, pb, 0], [x1 + port_len, pb, 0]),
    ).set_stroke(AIR_GRAY, 4.6)

    g = VGroup(bg, walls, in_pipe, out_pipe)
    g.bg = bg
    g.walls = walls
    g.in_pipe = in_pipe
    g.out_pipe = out_pipe
    g.in_x = x0 - port_len
    g.wall_x0 = x0
    g.wall_x1 = x1
    g.out_x = x1 + port_len
    g.y0 = y0
    g.y1 = y1
    g.port_y = py
    g.port_h = port_h
    g.center_pt = c

    if with_flask:
        flask = make_flask([c[0], y0 + 1.05 * flask_scale, 0], scale=flask_scale,
                           label_text=flask_label, show_label=bool(flask_label))
        g.add(flask)
        g.flask = flask
    else:
        g.flask = None
    return g


def make_airflow_stream(chamber, speed_tracker=None, width_tracker=None, count=6, color=AIR_GRAY):
    """Neutral gray airflow arrows moving steadily left-to-right through the chamber."""
    x_start = chamber.in_x - 0.15
    x_end = chamber.out_x + 0.15
    span = x_end - x_start
    py = chamber.port_y
    arrows = VGroup()
    base_speed = 1.4

    for i in range(count):
        arr = Arrow(LEFT * 0.30, RIGHT * 0.30, buff=0, color=color, stroke_width=3.8,
                    max_tip_length_to_length_ratio=0.36)
        arr.layout_ok = True
        phase = i / count
        arr._x = x_start + phase * span
        arr.move_to([arr._x, py, 0])

        def make_updater(start=x_start, end=x_end, y0=py):
            def upd(mob, dt):
                sp = base_speed * (speed_tracker.get_value() if speed_tracker is not None else 1.0)
                mob._x += sp * dt
                if mob._x > end:
                    mob._x -= (end - start)
                sw = 3.8 * (width_tracker.get_value() if width_tracker is not None else 1.0)
                mob.set_stroke(width=sw)
                mob.move_to([mob._x, y0, 0])
            return upd

        arr.add_updater(make_updater())
        arrows.add(arr)
    return arrows


def make_o2_dots(chamber, absorb_ratio=0.45, n_dots=14, speed_tracker=None, seed=7,
                 radius=0.095, color=TEAL):
    """Computed O2 dots riding airflow left->right; fixed fraction drop into flask mouth and vanish."""
    rng = np.random.default_rng(seed)
    x_start = chamber.in_x - 0.1
    x_end = chamber.out_x + 0.1
    span = x_end - x_start
    py = chamber.port_y
    mouth_x = chamber.flask.mouth[0] if chamber.flask is not None else chamber.center_pt[0]
    mouth_y = chamber.flask.mouth[1] if chamber.flask is not None else chamber.center_pt[1] - 0.4
    fill_y = chamber.flask.fill_center[1] if chamber.flask is not None else chamber.y0 + 0.5

    dots = VGroup()
    base_speed = 1.6
    for i in range(n_dots):
        d = Dot(radius=radius, color=color, fill_opacity=0.95)
        d.layout_ok = True
        d._phase = i / n_dots
        d._y_off = float(rng.uniform(-0.16, 0.16))
        d._absorbed = (rng.random() < absorb_ratio) if absorb_ratio > 0 else False
        if absorb_ratio > 0:
            if i % 3 == 0:
                d._absorbed = True
            elif i % 3 == 1:
                d._absorbed = False
        d._x = x_start + d._phase * span
        d.move_to([d._x, py + d._y_off, 0])

        def make_upd(dot_y_off=d._y_off, is_abs=d._absorbed, sx=x_start, ex=x_end,
                     mx=mouth_x, my=mouth_y, fy=fill_y, base_y=py):
            def upd(mob, dt):
                sp = base_speed * (speed_tracker.get_value() if speed_tracker is not None else 1.0)
                mob._x += sp * dt
                if mob._x > ex:
                    mob._x -= (ex - sx)
                if is_abs and mx - 0.35 <= mob._x <= mx + 0.35:
                    u = (mob._x - (mx - 0.35)) / 0.70
                    yy = (base_y + dot_y_off) * (1 - u) + fy * u
                    mob.move_to([mob._x, yy, 0])
                    mob.set_opacity(max(0.0, 1.0 - max(0.0, (u - 0.45) / 0.55)))
                elif is_abs and mob._x > mx + 0.35:
                    mob.move_to([mob._x, base_y + dot_y_off, 0])
                    mob.set_opacity(0.0)
                else:
                    mob.move_to([mob._x, base_y + dot_y_off, 0])
                    mob.set_opacity(0.95)
            return upd

        d.add_updater(make_upd())
        dots.add(d)
    return dots


def make_heat_ripples(chamber, speed_tracker=None, color=ORANGE_C, n_per_side=3):
    """Orange heat-ripple arrows leaving outward through chamber walls."""
    x0, x1 = chamber.wall_x0, chamber.wall_x1
    y0, y1 = chamber.y0, chamber.y1
    cy = chamber.center_pt[1]
    ripples = VGroup()

    specs = []
    for i in range(n_per_side):
        xx = x0 + (i + 0.5) * (x1 - x0) / n_per_side
        specs.append((np.array([xx, y1 - 0.05, 0]), UP, i / n_per_side))
    for i in range(n_per_side):
        xx = x0 + (i + 0.5) * (x1 - x0) / n_per_side
        specs.append((np.array([xx, y0 + 0.05, 0]), DOWN, (i + 0.33) / n_per_side))
    specs.append((np.array([x1 - 0.05, cy - 0.55, 0]), RIGHT, 0.2))
    specs.append((np.array([x0 + 0.05, cy - 0.55, 0]), LEFT, 0.6))

    for base_pt, direction, phase0 in specs:
        arr = Arrow(ORIGIN, direction * 0.46, buff=0, color=color, stroke_width=4.0,
                    max_tip_length_to_length_ratio=0.45)
        arr.layout_ok = True
        arr._t = phase0

        def make_upd(bp=base_pt, d=direction):
            def upd(mob, dt):
                sp = 0.85 * (speed_tracker.get_value() if speed_tracker is not None else 1.0)
                mob._t = (mob._t + dt * sp) % 1.0
                mob.move_to(bp + d * (0.14 + 0.48 * mob._t))
                mob.set_opacity(np.sin(mob._t * np.pi) * 0.95)
            return upd

        arr.add_updater(make_upd())
        ripples.add(arr)
    return ripples


def make_sensor_box(point, color=TEXT):
    """Small rectangular sensor mounted on an inlet/outlet port."""
    box = RoundedRectangle(corner_radius=0.06, width=0.56, height=0.46,
                           stroke_color=color, stroke_width=2.8, fill_color=BG, fill_opacity=0.95)
    box.move_to(point)
    led = Dot(point, radius=0.07, color=TEAL)
    led.layout_ok = True
    return VGroup(box, led)


def make_bar_meter(x, y_base, width, height_tracker, max_h=2.4, color=TEAL, label="", label_size=24):
    """Vertical bar anchored at y_base, height driven by height_tracker (0..1)."""
    track = Rectangle(width=width, height=max_h, stroke_color=GREY, stroke_width=2.2,
                      fill_opacity=0.10, fill_color=GREY)
    track.move_to([x, y_base + max_h / 2, 0])

    def build_bar():
        f = float(np.clip(height_tracker.get_value(), 0.01, 1.05))
        hh = max(0.03, f * max_h)
        r = Rectangle(width=width - 0.06, height=hh, stroke_width=0, fill_color=color, fill_opacity=0.95)
        r.move_to([x, y_base + hh / 2, 0])
        return r

    bar = always_redraw(build_bar)
    g = VGroup(track, bar)
    g.track = track
    g.bar = bar
    if label:
        lab = T(label, size=label_size, color=color, weight=BOLD)
        lab.move_to([x, y_base - 0.34, 0])
        g.add(lab)
        g.label = lab
    return g


def make_dynamic_o2_dots(chamber, absorb_tracker, n_dots=16, speed_tracker=None, seed=11,
                         radius=0.095, color=TEAL, mouth_pt=None, fill_pt=None):
    """O2 dots riding airflow left->right; fraction absorbed into flask follows absorb_tracker (0..0.85)."""
    rng = np.random.default_rng(seed)
    x_start = chamber.in_x - 0.1
    x_end = chamber.out_x + 0.1
    span = x_end - x_start
    py = chamber.port_y
    if mouth_pt is None:
        mouth_pt = chamber.flask.mouth if chamber.flask is not None else np.array([chamber.center_pt[0], chamber.center_pt[1] - 0.3, 0])
    if fill_pt is None:
        fill_pt = chamber.flask.fill_center if chamber.flask is not None else np.array([chamber.center_pt[0], chamber.y0 + 0.55, 0])
    mx, my = float(mouth_pt[0]), float(mouth_pt[1])
    fy = float(fill_pt[1])

    # Assign each dot a deterministic rank in [0, 1) so increasing absorb_tracker cleanly absorbs more
    # while never absorbing all dots (keep at least ~20% always passing through).
    ranks = (np.arange(n_dots) * 0.6180339887) % 1.0
    dots = VGroup()
    base_speed = 1.6
    for i in range(n_dots):
        d = Dot(radius=radius, color=color, fill_opacity=0.95)
        d.layout_ok = True
        d._y_off = float(rng.uniform(-0.15, 0.15))
        d._rank = float(ranks[i])
        d._x = x_start + (i / n_dots) * span
        d.move_to([d._x, py + d._y_off, 0])

        def make_upd(dot_y_off=d._y_off, rk=d._rank, sx=x_start, ex=x_end,
                     m_x=mx, f_y=fy, base_y=py):
            def upd(mob, dt):
                sp = base_speed * (speed_tracker.get_value() if speed_tracker is not None else 1.0)
                mob._x += sp * dt
                if mob._x > ex:
                    mob._x -= (ex - sx)
                frac = float(np.clip(absorb_tracker.get_value(), 0.0, 0.78))
                is_abs = rk < frac
                if is_abs and m_x - 0.38 <= mob._x <= m_x + 0.38:
                    u = (mob._x - (m_x - 0.38)) / 0.76
                    yy = (base_y + dot_y_off) * (1 - u) + f_y * u
                    mob.move_to([mob._x, yy, 0])
                    mob.set_opacity(max(0.0, 1.0 - max(0.0, (u - 0.45) / 0.55)))
                elif is_abs and mob._x > m_x + 0.38:
                    mob.move_to([mob._x, base_y + dot_y_off, 0])
                    mob.set_opacity(0.0)
                else:
                    mob.move_to([mob._x, base_y + dot_y_off, 0])
                    mob.set_opacity(0.95)
            return upd

        d.add_updater(make_upd())
        dots.add(d)
    return dots


def make_noisy_polyline(xs, ys, color=TEAL, stroke_width=4.0, dashed=False):
    """Build a crisp VMobject polyline from arrays of scene x, y coordinates."""
    pts = [np.array([float(x), float(y), 0.0]) for x, y in zip(xs, ys)]
    vm = VMobject(stroke_color=color, stroke_width=stroke_width)
    vm.set_points_as_corners(pts)
    vm.layout_ok = True
    if dashed:
        return DashedVMobject(vm, num_dashes=max(10, int(len(pts) / 4)), dashed_ratio=0.55)
    return vm


# ------------------------------------------------------------------------------
# S00: Grade 7 Hook (no level badge per TASK.md ladder override)
# ------------------------------------------------------------------------------
class S00G7Hook(SpokenScene):
    def construct(self):
        chamber = make_chamber(center=(0.0, -0.2, 0), w=7.0, h=4.5, port_len=1.35,
                               flask_label="living\ncells", flask_scale=1.25)
        airflow = make_airflow_stream(chamber, count=7, color=AIR_GRAY)
        tag = scope_tag("schematic")
        self.add(chamber, airflow, tag)

        self.at("you can't see it")
        q_chip = chip("?", GOLD, size=50, pad=0.28, fill_opacity=0.25)
        q_chip.move_to(chamber.flask.mouth + UP * 0.62)
        self.play(FadeIn(q_chip, scale=0.85), run_time=0.45)

        self.at("measure how fast")
        self.play(q_chip.animate.scale(1.22), rate_func=there_and_back, run_time=0.55)
        self.play(q_chip.animate.scale(1.15), rate_func=there_and_back, run_time=0.45)
        self.finish()


# ------------------------------------------------------------------------------
# S01: Title Card (standard)
# ------------------------------------------------------------------------------
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Respirometry"


# ------------------------------------------------------------------------------
# S02: Grade 7 — Respirometry introduction (chamber stays centred, no stove)
# ------------------------------------------------------------------------------
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        chamber = make_chamber(center=(0.0, -0.35, 0), w=6.8, h=4.3, port_len=1.25,
                               flask_label="living\ncells", flask_scale=1.18)
        speed_t = ValueTracker(1.0)
        absorb_t = ValueTracker(0.28)
        airflow = make_airflow_stream(chamber, speed_tracker=speed_t, count=7, color=AIR_GRAY)
        tag = scope_tag("schematic")

        q_chip = chip("?", GOLD, size=48, pad=0.25, fill_opacity=0.24)
        q_chip.move_to(chamber.flask.mouth + UP * 0.54)

        self.add(badge, chamber, airflow, q_chip, tag)

        # Transcript in audio/words.json spells "respiratory,"
        self.at("respiratory")
        o2_icon = Dot(radius=0.17, color=TEAL)
        o2_lbl = T("respirometry", size=34, color=TEAL, weight=BOLD)
        o2_tag = VGroup(o2_icon, o2_lbl).arrange(RIGHT, buff=0.18).move_to([0.45, 2.48, 0])
        self.play(
            FadeIn(o2_tag, shift=DOWN * 0.12),
            FadeOut(q_chip, scale=0.88),
            run_time=0.5,
        )

        self.at("air flows into")
        o2_dots = make_dynamic_o2_dots(chamber, absorb_t, n_dots=16, speed_tracker=speed_t, seed=11, color=TEAL)
        self.play(FadeIn(o2_dots), run_time=0.5)

        self.at("faster energy use")
        # More O2 dots dip into the flask mouth and vanish while airflow speed stays constant
        self.play(absorb_t.animate.set_value(0.62), run_time=1.4)
        self.finish()


# ------------------------------------------------------------------------------
# S03: High school — Respirometry (Hex hops Grade 7 -> High school on "air flows steadily")
# ------------------------------------------------------------------------------
class S03HsRespirometry(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # Start on Grade 7 so the hop is seen
        chamber = make_chamber(center=(-0.25, -1.00, 0), w=4.6, h=3.25, port_len=1.55, port_h=0.58,
                               flask_label="living\ncells", flask_scale=0.92)
        absorb_t = ValueTracker(0.0)
        airflow = make_airflow_stream(chamber, count=6, color=AIR_GRAY)
        o2_dots = make_dynamic_o2_dots(chamber, absorb_t, n_dots=16, seed=13, color=TEAL)
        tag = scope_tag("schematic")

        # Sensor boxes mounted on inlet & outlet ports (clear of top-left badge x <= -3.6)
        in_sx = chamber.wall_x0 - 0.72
        out_sx = chamber.wall_x1 + 0.72
        py = chamber.port_y
        s_in = make_sensor_box([in_sx, py, 0], color=AIR_GRAY)
        s_out = make_sensor_box([out_sx, py, 0], color=AIR_GRAY)
        s_in_lbl = T("inlet\nsensor", size=22, color=TEXT, line_spacing=0.88).move_to([in_sx, py - 0.80, 0])
        s_out_lbl = T("outlet\nsensor", size=22, color=TEXT, line_spacing=0.88).move_to([out_sx, py - 0.80, 0])

        # Steady neutral GRAY arrow labeled 'airflow' across the top of the chamber
        af_y = chamber.y1 + 0.36
        af_arrow = Arrow([chamber.wall_x0 + 0.35, af_y, 0], [chamber.wall_x1 - 0.35, af_y, 0],
                         buff=0, color=AIR_GRAY, stroke_width=4.5, max_tip_length_to_length_ratio=0.14)
        af_lbl = T("airflow", size=24, color=AIR_GRAY, weight=BOLD).next_to(af_arrow, UP, buff=0.10)

        self.add(badge, chamber, airflow, o2_dots, s_in, s_out, s_in_lbl, s_out_lbl, af_arrow, af_lbl, tag)

        # Exact hop cue from TASK.md
        self.at("air flows steadily")
        hop_badge(self, badge, 1, run_time=0.6)

        self.at("cells use oxygen")
        self.play(absorb_t.animate.set_value(0.50), run_time=0.9)

        # On 'less leaves than enters', tall inlet bar and shorter outlet bar rise above sensors (NO drop bracket yet)
        self.at("less leaves than enters")
        bar_base = py + 0.34
        in_bar_h = ValueTracker(0.03)
        out_bar_h = ValueTracker(0.03)
        in_bar = make_bar_meter(in_sx, bar_base, 0.72, in_bar_h, max_h=1.75, color=TEAL)
        out_bar = make_bar_meter(out_sx, bar_base, 0.72, out_bar_h, max_h=1.75, color=TEAL)
        self.add(in_bar, out_bar)
        self.play(
            in_bar_h.animate.set_value(0.95),
            out_bar_h.animate.set_value(0.52),
            run_time=0.95,
        )

        # On exact words 'That oxygen drop', crisp TEAL bracket snaps into place between the two bar tops
        self.at("that oxygen drop")
        y_top_in = bar_base + 0.95 * 1.75
        y_top_out = bar_base + 0.52 * 1.75
        guide = DashedLine([in_sx + 0.38, y_top_in, 0], [out_sx - 0.38, y_top_in, 0],
                           color=TEAL, stroke_width=2.6, dash_length=0.12)
        bx = out_sx + 0.58
        drop_brace = VGroup(
            Line([out_sx + 0.38, y_top_in, 0], [bx, y_top_in, 0], color=TEAL, stroke_width=3.8),
            Line([bx, y_top_in, 0], [bx, y_top_out, 0], color=TEAL, stroke_width=3.8),
            Line([bx, y_top_out, 0], [out_sx + 0.38, y_top_out, 0], color=TEAL, stroke_width=3.8),
        )
        drop_lbl = T("oxygen\ndrop", size=24, color=TEAL, weight=BOLD, line_spacing=0.88).next_to(drop_brace, RIGHT, buff=0.12)
        self.play(Create(guide), Create(drop_brace), FadeIn(drop_lbl), run_time=0.45)

        # On 'gives oxygen uptake', readout fades in at upper right linked from drop bracket and airflow arrow
        self.at("gives oxygen uptake")
        uptake_box = boxed_label("oxygen uptake\n(O₂ per minute)", TEAL, size=24, pad=0.18)
        uptake_box.move_to([1.85, 2.38, 0])
        link_af = Line(af_arrow.get_right() + UP * 0.08, uptake_box.get_bottom() + LEFT * 0.65,
                       color=AIR_GRAY, stroke_width=3.0)
        link_drop = Line([bx, y_top_in + 0.06, 0], uptake_box.get_right() + DOWN * 0.25,
                         color=TEAL, stroke_width=3.0)
        self.play(
            FadeIn(uptake_box, shift=DOWN * 0.12),
            Create(link_af),
            Create(link_drop),
            run_time=0.55,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S05: High school — Uses (2 labeled objects, no people, no big cards)
# ------------------------------------------------------------------------------
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        chamber = make_chamber(center=(-1.0, -0.45, 0), w=4.6, h=3.15, port_len=0.95, port_h=0.52,
                               flask_label="living\ncells", flask_scale=0.90)
        tag = scope_tag("schematic")
        self.add(badge, chamber, tag)

        # Compact icon target at left third
        target_chamber = make_chamber(center=(-4.25, -0.45, 0), w=2.45, h=1.80, port_len=0.55, port_h=0.36,
                                      flask_label="", flask_scale=0.50)
        if chamber.flask.label is not None:
            self.play(FadeOut(chamber.flask.label, run_time=0.22))
            chamber.flask.remove(chamber.flask.label)
        self.play(Transform(chamber, target_chamber), run_time=0.8)
        airflow = make_airflow_stream(target_chamber, count=4, color=AIR_GRAY)
        absorb_t = ValueTracker(0.45)
        o2_dots = make_dynamic_o2_dots(target_chamber, absorb_t, n_dots=10, seed=21, radius=0.075, color=TEAL)
        self.add(airflow, o2_dots)

        # Object 1 (centre third): gas-sampling tube beside stopwatch, 'exercise physiologist' + 'O₂ uptake' tag
        tube_body = RoundedRectangle(corner_radius=0.12, width=1.45, height=0.46,
                                     stroke_color=TEAL, stroke_width=3.8, fill_color=TEAL, fill_opacity=0.28)
        tube_cap_l = Rectangle(width=0.18, height=0.58, stroke_color=AIR_GRAY, stroke_width=2.5,
                               fill_color=AIR_GRAY, fill_opacity=0.85).next_to(tube_body, LEFT, buff=0)
        tube_cap_r = Rectangle(width=0.18, height=0.58, stroke_color=AIR_GRAY, stroke_width=2.5,
                               fill_color=AIR_GRAY, fill_opacity=0.85).next_to(tube_body, RIGHT, buff=0)
        tube = VGroup(tube_body, tube_cap_l, tube_cap_r)

        sw = Circle(radius=0.52, stroke_color=TEXT, stroke_width=3.8, fill_color=PANEL_TINT, fill_opacity=0.95)
        sw_btn = Rectangle(width=0.28, height=0.12, stroke_width=0, fill_color=TEXT).next_to(sw, UP, buff=0.02)
        sw_hand = Line(sw.get_center(), sw.get_center() + UP * 0.34 + RIGHT * 0.14, color=GOLD, stroke_width=3.8)
        stopwatch = VGroup(sw, sw_btn, sw_hand)

        icon1 = VGroup(tube, stopwatch).arrange(RIGHT, buff=0.28)
        o2_badge = chip("O₂ uptake", TEAL, size=24, pad=0.14, fill_opacity=0.22).next_to(icon1, UP, buff=0.22)
        lab1 = T("exercise\nphysiologist", size=28, color=TEXT, weight=BOLD, line_spacing=0.9).next_to(icon1, DOWN, buff=0.26)
        g1 = VGroup(icon1, o2_badge, lab1).move_to([0.05, -0.20, 0])

        # Object 2 (right third): portable flow-through chamber with small GRAY gas sensor & airflow arrow
        p_box = RoundedRectangle(corner_radius=0.08, width=2.05, height=1.22, stroke_color=AIR_GRAY, stroke_width=3.8,
                                 fill_color=PANEL_TINT, fill_opacity=0.95)
        p_arr = Arrow(p_box.get_left() + LEFT * 0.48, p_box.get_right() + RIGHT * 0.48,
                      buff=0, color=AIR_GRAY, stroke_width=4.0, max_tip_length_to_length_ratio=0.18)
        p_sens = RoundedRectangle(corner_radius=0.05, width=0.42, height=0.36,
                                  stroke_color=AIR_GRAY, stroke_width=2.8, fill_color=BG, fill_opacity=0.95)
        p_sens.move_to(p_box.get_right() + RIGHT * 0.16 + UP * 0.30)
        p_led = Dot(p_sens.get_center(), radius=0.06, color=TEAL)
        icon2 = VGroup(p_box, p_arr, p_sens, p_led)
        lab2 = T("ecologist", size=28, color=TEXT, weight=BOLD).next_to(icon2, DOWN, buff=0.26)
        g2 = VGroup(icon2, lab2).move_to([4.15, -0.35, 0])

        self.at("exercise physiologists")
        self.play(FadeIn(g1, scale=0.88), run_time=0.45)
        self.play(g1.animate.scale(1.07), rate_func=there_and_back, run_time=0.40)

        self.at("ecologists")
        self.play(FadeIn(g2, scale=0.88), run_time=0.45)
        self.play(g2.animate.scale(1.07), rate_func=there_and_back, run_time=0.40)

        self.finish()


# ------------------------------------------------------------------------------
# S06: College — Real-looking noisy O2 readout trace synced to flask in/out
# ------------------------------------------------------------------------------
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Start on High school so hop is seen
        chamber = make_chamber(center=(-4.05, -0.48, 0), w=2.95, h=2.35, port_len=0.72, port_h=0.46,
                               with_flask=False)
        speed_t = ValueTracker(1.0)
        width_t = ValueTracker(1.0)
        airflow = make_airflow_stream(chamber, speed_tracker=speed_t, width_tracker=width_t, count=5, color=AIR_GRAY)
        s_in = make_sensor_box([chamber.wall_x0 - 0.36, chamber.port_y, 0], color=AIR_GRAY)
        s_out = make_sensor_box([chamber.wall_x1 + 0.36, chamber.port_y, 0], color=AIR_GRAY)
        flask = make_flask([chamber.center_pt[0], chamber.y0 + 0.80, 0], scale=0.76, label_text="living\ncells")
        tag = scope_tag("schematic")

        # Real-looking instrument readout panel (centre and right two-thirds)
        px0, px1 = -0.70, 5.75
        py0, py1 = -2.05, 1.50
        panel = Rectangle(width=px1 - px0, height=py1 - py0, stroke_color=AIR_GRAY, stroke_width=2.6,
                          fill_color=PANEL_TINT, fill_opacity=0.95).move_to([(px0 + px1) / 2, (py0 + py1) / 2, 0])

        y_21 = 0.88
        y_16 = -1.02
        grid_lines = VGroup(*[
            Line([px0, yy, 0], [px1, yy, 0], color=GREY, stroke_width=1.4, stroke_opacity=0.35)
            for yy in np.linspace(py0 + 0.35, py1 - 0.35, 6)
        ])
        base_21 = DashedLine([px0, y_21, 0], [px1, y_21, 0], color=AIR_GRAY, stroke_width=2.0,
                             stroke_opacity=0.6, dash_length=0.12)

        y_axis = Line([px0, py0, 0], [px0, py1 + 0.08, 0], color=TEXT, stroke_width=3.0)
        x_axis = Arrow([px0, py0, 0], [px1 + 0.16, py0, 0], buff=0, color=TEXT, stroke_width=3.0,
                       max_tip_length_to_length_ratio=0.05)
        y_lbl = T("outlet O₂ (%)", size=24, color=TEXT, weight=BOLD).move_to([px0 + 0.85, py1 + 0.30, 0])
        x_lbl = T("time →", size=24, color=TEXT, weight=BOLD).move_to([px1 - 0.55, py0 - 0.34, 0])

        # Only two numeric tick marks on the entire plot: '21%' and '16%'
        t21 = Line([px0 - 0.10, y_21, 0], [px0 + 0.06, y_21, 0], color=TEXT, stroke_width=3.0)
        t21_lbl = T("21%", size=24, color=TEAL, weight=BOLD).next_to(t21, LEFT, buff=0.10)
        t16 = Line([px0 - 0.10, y_16, 0], [px0 + 0.06, y_16, 0], color=TEXT, stroke_width=3.0)
        t16_lbl = T("16%", size=24, color=TEAL, weight=BOLD).next_to(t16, LEFT, buff=0.10)

        plot_bg = VGroup(panel, grid_lines, base_21, y_axis, x_axis, y_lbl, x_lbl, t21, t21_lbl, t16, t16_lbl)

        # Computed realistic flush curve with subtle sensor jitter (~0.15%)
        rng = np.random.default_rng(17)
        noise_amp = 0.048  # visual jitter proportional to ~0.15% on the 5% = 1.90u span

        # Segment 1: empty chamber flat at 21%
        xs1 = np.linspace(px0 + 0.08, 1.05, 48)
        ys1 = y_21 + rng.normal(0.0, noise_amp, len(xs1))
        seg1 = make_noisy_polyline(xs1, ys1, color=TEAL, stroke_width=4.2)

        # Segment 2: cells added -> exponential flush down to 16% plateau
        xs2 = np.linspace(1.05, 3.30, 64)
        u2 = (xs2 - 1.05) / (3.30 - 1.05)
        ys2 = y_21 - (y_21 - y_16) * (1.0 - np.exp(-4.6 * u2)) + rng.normal(0.0, noise_amp, len(xs2))
        ys2[0] = ys1[-1]
        seg2 = make_noisy_polyline(xs2, ys2, color=TEAL, stroke_width=4.2)

        # Segment 3: cells removed -> exponential flush back up to 21%
        xs3 = np.linspace(3.30, px1 - 0.12, 64)
        u3 = (xs3 - 3.30) / (px1 - 0.12 - 3.30)
        ys3 = y_16 + (y_21 - y_16) * (1.0 - np.exp(-4.6 * u3)) + rng.normal(0.0, noise_amp, len(xs3))
        ys3[0] = ys2[-1]
        seg3 = make_noisy_polyline(xs3, ys3, color=TEAL, stroke_width=4.2)

        # Comparison curve for faster air (smaller drop, closer to 21%, no number)
        ys_fast = y_21 - 0.42 * (y_21 - y_16) * (1.0 - np.exp(-5.4 * u2)) + rng.normal(0.0, noise_amp * 0.75, len(xs2))
        seg_fast = make_noisy_polyline(xs2, ys_fast, color=TEAL, stroke_width=3.6, dashed=True)
        seg_fast.set_opacity(0.75)

        self.add(badge, chamber, airflow, s_in, s_out, plot_bg, tag)

        # Hop to College on first spoken words
        self.at("oxygen trace")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("empty chamber")
        self.play(Create(seg1), run_time=2.0, rate_func=linear)

        self.at("add cells")
        flask.move_to([chamber.center_pt[0], chamber.y0 + 0.80, 0])
        drop_x = 2.05
        drop_bracket = VGroup(
            Line([drop_x - 0.10, y_21, 0], [drop_x + 0.10, y_21, 0], color=TEAL, stroke_width=3.4),
            Line([drop_x, y_21, 0], [drop_x, y_16, 0], color=TEAL, stroke_width=3.4),
            Line([drop_x - 0.10, y_16, 0], [drop_x + 0.10, y_16, 0], color=TEAL, stroke_width=3.4),
        )
        drop_lbl = T("oxygen\ndrop", size=24, color=TEAL, weight=BOLD, line_spacing=0.86)
        drop_lbl.move_to([2.72, -0.34, 0])
        drop_bg = BackgroundRectangle(drop_lbl, color=PANEL_TINT, fill_opacity=0.95, buff=0.06)
        drop_tag = VGroup(drop_bg, drop_lbl)
        self.play(FadeIn(flask, shift=UP * 0.55), run_time=0.45)
        self.play(Create(seg2), run_time=1.8, rate_func=linear)
        self.play(Create(drop_bracket), FadeIn(drop_tag), run_time=0.4)

        self.at("remove them")
        self.play(
            FadeOut(flask, shift=DOWN * 0.55),
            Create(seg3),
            run_time=1.8,
            rate_func=linear,
        )

        self.at("drop times airflow")
        formula = M("uptake ≈ drop × airflow", 32, TEAL).move_to([2.45, 2.38, 0])
        self.play(FadeIn(formula, shift=DOWN * 0.10), run_time=0.55)

        self.at("faster air")
        # Fade out 'oxygen drop' bracket cleanly first
        self.play(FadeOut(drop_bracket), FadeOut(drop_tag), run_time=0.35)
        faster_lbl = T("faster air", size=26, color=TEAL, weight=BOLD).move_to([2.65, 0.55, 0])
        faster_bg = BackgroundRectangle(faster_lbl, color=PANEL_TINT, fill_opacity=0.95, buff=0.06)
        faster_tag = VGroup(faster_bg, faster_lbl)
        flask.move_to([chamber.center_pt[0], chamber.y0 + 0.80, 0])
        self.play(
            FadeIn(flask, shift=UP * 0.55),
            speed_t.animate.set_value(2.1),
            width_t.animate.set_value(1.8),
            Create(seg_fast),
            FadeIn(faster_tag),
            run_time=1.4,
        )

        self.at("equal flow")
        eq_in = T("=", size=34, color=TEXT, weight=BOLD).move_to([chamber.wall_x0 - 0.36, chamber.port_y + 0.60, 0])
        eq_out = T("=", size=34, color=TEXT, weight=BOLD).move_to([chamber.wall_x1 + 0.36, chamber.port_y + 0.60, 0])
        self.play(FadeIn(eq_in), FadeIn(eq_out), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------------------
# Helper: side-by-side comparison panels A & B (reused across s07, s08, s09)
# ------------------------------------------------------------------------------
def make_ab_panels(highlight_b=False, moving_air=False):
    badge = level_badge(2)
    formula = M("uptake ≈ drop × airflow", 28, GOLD).move_to([1.0, 2.45, 0])
    tag = scope_tag("schematic")

    tp = TwoPanel("Chamber A", "Chamber B", colors=(TEAL, GREEN if highlight_b else TEAL),
                  top=1.58, bottom=-2.30, gap=0.45, width=11.8, size=30)
    tp.left_frame.set_fill(PANEL_TINT, opacity=0.88)
    tp.right_frame.set_fill(PANEL_TINT, opacity=0.88)
    if highlight_b:
        tp.right_frame.set_stroke(GREEN, width=5)

    # Panel A: 21% in, 16% out (exact height 16/21 of inlet), 20 mL/min narrow arrow
    ax = tp.left_frame.get_center()[0]
    a_in = make_bar_meter(ax - 1.95, -1.25, 0.62, ValueTracker(1.0), max_h=1.75, color=TEAL, label="21%")
    a_out = make_bar_meter(ax - 0.95, -1.25, 0.62, ValueTracker(16 / 21), max_h=1.75, color=TEAL, label="16%")
    a_arr = Arrow([ax - 0.25, -0.20, 0], [ax + 1.05, -0.20, 0], buff=0, color=AIR_GRAY, stroke_width=3.5,
                  max_tip_length_to_length_ratio=0.35)
    a_flow = M("20 mL/min", 23, AIR_GRAY).next_to(a_arr, UP, buff=0.22)
    a_flask = make_flask([ax + 0.42, -1.15, 0], scale=0.42, label_text="", show_label=False)

    # Panel B: 21% in, 20% out (exact height 20/21 of inlet), 400 mL/min wide arrow
    bx = tp.right_frame.get_center()[0]
    b_in = make_bar_meter(bx - 1.95, -1.25, 0.62, ValueTracker(1.0), max_h=1.75, color=TEAL, label="21%")
    b_out = make_bar_meter(bx - 0.95, -1.25, 0.62, ValueTracker(20 / 21), max_h=1.75, color=TEAL, label="20%")
    b_arr = Arrow([bx - 0.25, -0.20, 0], [bx + 1.15, -0.20, 0], buff=0, color=AIR_GRAY, stroke_width=8.5,
                  max_tip_length_to_length_ratio=0.30)
    b_flow = M("400 mL/min", 23, AIR_GRAY).next_to(b_arr, UP, buff=0.22)
    b_flask = make_flask([bx + 0.42, -1.15, 0], scale=0.42, label_text="", show_label=False)

    panel_a = VGroup(a_in, a_out, a_arr, a_flow, a_flask)
    panel_b = VGroup(b_in, b_out, b_arr, b_flow, b_flask)

    if moving_air:
        # Visible streaming O2 dots showing slow (20 mL/min) vs fast (400 mL/min) airflow
        for idx in range(4):
            da = Dot(radius=0.095, color=TEAL, fill_opacity=0.95)
            da.layout_ok = True
            da._x = ax - 0.25 + (idx / 4) * 1.3
            da.move_to([da._x, -0.20, 0])
            def mk_ua(x0=ax - 0.25, x1=ax + 1.05):
                def u(m, dt):
                    m._x += 0.65 * dt
                    if m._x > x1:
                        m._x -= (x1 - x0)
                    m.move_to([m._x, -0.20, 0])
                return u
            da.add_updater(mk_ua())
            panel_a.add(da)

        for idx in range(6):
            db = Dot(radius=0.105, color=TEAL, fill_opacity=0.95)
            db.layout_ok = True
            db._x = bx - 0.25 + (idx / 6) * 1.4
            db.move_to([db._x, -0.20, 0])
            def mk_ub(x0=bx - 0.25, x1=bx + 1.15):
                def u(m, dt):
                    m._x += 2.6 * dt
                    if m._x > x1:
                        m._x -= (x1 - x0)
                    m.move_to([m._x, -0.20, 0])
                return u
            db.add_updater(mk_ub())
            panel_b.add(db)

    return VGroup(badge, formula, tp, panel_a, panel_b, tag), tp


# ------------------------------------------------------------------------------
# S07: College — Predict setup
# ------------------------------------------------------------------------------
class S07ColPredict(SpokenScene):
    def construct(self):
        world, tp = make_ab_panels(highlight_b=False, moving_air=True)
        badge, formula, _tp, panel_a, panel_b, tag = world
        a_in, a_out, a_arr, a_flow, a_flask = panel_a[:5]
        b_in, b_out, b_arr, b_flow, b_flask = panel_b[:5]

        self.add(badge, formula, tp, tag)

        self.at("air enters at")
        self.play(FadeIn(a_in), FadeIn(b_in), FadeIn(a_flask), FadeIn(b_flask), run_time=0.55)

        self.at("a's leaves at")
        self.play(FadeIn(a_out), GrowArrow(a_arr), FadeIn(a_flow), *[FadeIn(d) for d in panel_a[5:]], run_time=0.65)

        self.at("b's leaves at")
        self.play(FadeIn(b_out), GrowArrow(b_arr), FadeIn(b_flow), *[FadeIn(d) for d in panel_b[5:]], run_time=0.65)

        self.at("which sample")
        q = question_card("Which sample uses oxygen faster?", y=-2.95, size=30, color=GOLD)
        self.play(FadeIn(q, shift=UP * 0.12), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------------------
# S08: Silent Predict Pause (4.5 s)
# ------------------------------------------------------------------------------
class S08Pause(PredictPause):
    QUESTION = "Which sample uses oxygen faster?"
    SECONDS = 4.5
    CARD = {"y": -2.95, "size": 30}
    RING_AT = (4.3, -2.95, 0)  # well clear of "schematic" at bottom-right and question card

    def backdrop(self):
        world, _ = make_ab_panels(highlight_b=False, moving_air=False)
        return world


# ------------------------------------------------------------------------------
# S09: College — Answer (exact arithmetic + 1 vs 4 uptake bars + live airflow)
# ------------------------------------------------------------------------------
class S09ColAnswer(SpokenScene):
    def construct(self):
        world, tp = make_ab_panels(highlight_b=False, moving_air=True)
        badge, formula, _tp, panel_a, panel_b, tag = world
        ax = tp.left_frame.get_center()[0]
        bx = tp.right_frame.get_center()[0]
        self.add(world)

        self.at("chamber b")
        self.play(tp.right_frame.animate.set_stroke(GREEN, width=5.5),
                  tp.right_head.animate.set_color(GREEN), run_time=0.5)

        self.at("a drops")
        a_eq1 = M("21% − 16% = 5%", 26, TEAL).move_to([ax, -1.96, 0])
        self.play(FadeIn(a_eq1), run_time=0.5)

        self.at("5 percent of")
        a_eq2 = M("5% × 20 mL/min = 1 mL/min", 24, TEAL).move_to([ax, -1.96, 0])
        self.play(swap(a_eq1, a_eq2, run_time=0.55))

        a_up_h = ValueTracker(0.05)
        a_up_bar = make_bar_meter(ax + 1.80, -1.25, 0.56, a_up_h, max_h=1.52, color=TEAL)
        a_up_lbl = T("1 mL\nO₂/min", size=22, color=TEAL, weight=BOLD, line_spacing=0.84)
        a_up_lbl.move_to([ax + 1.80, -1.25 + 0.25 * 1.52 + 0.44, 0])
        a_up_lbl.layout_ok = True
        self.play(
            FadeOut(a_eq2),
            FadeIn(a_up_bar),
            a_up_h.animate.set_value(0.25),
            FadeIn(a_up_lbl),
            run_time=0.65,
        )

        self.at("b drops")
        b_eq1 = M("21% − 20% = 1%", 26, GREEN).move_to([bx, -1.96, 0])
        self.play(FadeIn(b_eq1), run_time=0.5)

        self.at("1 percent of")
        b_eq2 = M("1% × 400 mL/min = 4 mL/min", 24, GREEN).move_to([bx, -1.96, 0])
        self.play(swap(b_eq1, b_eq2, run_time=0.55))

        b_up_h = ValueTracker(0.05)
        b_up_bar = make_bar_meter(bx + 1.96, -1.25, 0.56, b_up_h, max_h=1.52, color=GREEN)
        b_up_lbl = T("4 mL\nO₂/min", size=22, color=GREEN, weight=BOLD, line_spacing=0.84)
        b_up_lbl.move_to([bx + 1.96, -1.25 + 1.0 * 1.52 + 0.44, 0])
        b_up_lbl.layout_ok = True
        self.play(
            FadeOut(b_eq2),
            FadeIn(b_up_bar),
            b_up_h.animate.set_value(1.0),
            FadeIn(b_up_lbl),
            run_time=0.75,
        )

        self.at("four times as much")
        four_x = chip("4×", GREEN, size=32, pad=0.22, fill_opacity=0.25)
        four_x.move_to([0.0, -2.92, 0])
        self.play(FadeIn(four_x, scale=0.88), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------------------
# S10: Graduate — Control 1: Empty chamber (Hex hops College -> Graduate)
# ------------------------------------------------------------------------------
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Start on College so hop is seen
        title = T("Control 1: Empty chamber", size=28, color=TEXT, weight=BOLD).move_to([0.45, 2.55, 0])

        chamber = make_chamber(center=(-3.85, -0.45, 0), w=3.1, h=2.45, port_len=0.72, port_h=0.46,
                               flask_label="living\ncells", flask_scale=0.74)
        airflow = make_airflow_stream(chamber, count=5, color=AIR_GRAY)
        s_in = make_sensor_box([chamber.wall_x0 - 0.36, chamber.port_y, 0], color=AIR_GRAY)
        s_out = make_sensor_box([chamber.wall_x1 + 0.36, chamber.port_y, 0], color=AIR_GRAY)
        empty_lbl = T("empty chamber", size=24, color=AIR_GRAY, weight=BOLD).move_to([chamber.center_pt[0], chamber.y0 - 0.42, 0])
        tag = scope_tag("schematic")

        # Right two-thirds: uptake readout trace with single horizontal '0' reference line
        px0, px1 = -0.60, 5.75
        py0, py1 = -2.05, 1.45
        panel = Rectangle(width=px1 - px0, height=py1 - py0, stroke_color=AIR_GRAY, stroke_width=2.6,
                          fill_color=PANEL_TINT, fill_opacity=0.95).move_to([(px0 + px1) / 2, (py0 + py1) / 2, 0])
        y_zero = -0.82
        grid_lines = VGroup(*[
            Line([px0, yy, 0], [px1, yy, 0], color=GREY, stroke_width=1.4, stroke_opacity=0.35)
            for yy in np.linspace(py0 + 0.35, py1 - 0.35, 6)
        ])
        zero_line = DashedLine([px0, y_zero, 0], [px1, y_zero, 0], color=TEXT, stroke_width=2.4,
                               stroke_opacity=0.75, dash_length=0.14)
        y_axis = Line([px0, py0, 0], [px0, py1 + 0.08, 0], color=TEXT, stroke_width=3.0)
        x_axis = Arrow([px0, py0, 0], [px1 + 0.16, py0, 0], buff=0, color=TEXT, stroke_width=3.0,
                       max_tip_length_to_length_ratio=0.05)
        y_lbl = T("oxygen uptake", size=24, color=TEXT, weight=BOLD).move_to([px0 + 1.05, py1 + 0.30, 0])
        x_lbl = T("time →", size=24, color=TEXT, weight=BOLD).move_to([px1 - 0.55, py0 - 0.34, 0])
        zero_tick = T("0", size=26, color=TEXT, weight=BOLD).move_to([px0 - 0.30, y_zero, 0])

        plot_bg = VGroup(panel, grid_lines, zero_line, y_axis, x_axis, y_lbl, x_lbl, zero_tick)

        rng = np.random.default_rng(29)
        xs = np.linspace(px0 + 0.08, px1 - 0.15, 96)
        ys_pass = y_zero + rng.normal(0.0, 0.04, len(xs))
        pass_trace = make_noisy_polyline(xs, ys_pass, color=GREEN, stroke_width=4.2)

        # Second RED dashed noisy trace branches off and climbs above '0'
        xs_err = np.linspace(px0 + 1.15, px1 - 0.15, 76)
        u_err = (xs_err - xs_err[0]) / (xs_err[-1] - xs_err[0])
        ys_err = y_zero + 1.55 * (u_err ** 1.15) + rng.normal(0.0, 0.045, len(xs_err))
        err_trace = make_noisy_polyline(xs_err, ys_err, color=RED, stroke_width=4.2, dashed=True)

        self.add(badge, title, chamber, airflow, s_in, s_out, plot_bg, tag)

        self.at("catch errors")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("empty chamber")
        self.play(chamber.flask.animate.shift(DOWN * 0.65).set_opacity(0.0), run_time=0.45)
        self.remove(chamber.flask)
        self.play(FadeIn(empty_lbl), run_time=0.30)

        self.at("uptake should sit")
        pass_tag = chip("pass: 0", GREEN, size=24, pad=0.12, fill_opacity=0.22).move_to([4.55, -1.42, 0])
        pass_tag_bg = BackgroundRectangle(pass_tag, color=PANEL_TINT, fill_opacity=0.95, buff=0.04)
        self.play(Create(pass_trace), FadeIn(VGroup(pass_tag_bg, pass_tag)), run_time=1.35, rate_func=linear)

        # Transcript spells "drift -off zero"
        self.at("drift")
        err_lbl = T("error", size=28, color=RED, weight=BOLD).move_to([4.95, 0.82, 0])
        self.play(Create(err_trace), FadeIn(err_lbl), run_time=1.15, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------------------
# S10b: Graduate — Control 2: Known-alcohol burn (total oxygen used)
# ------------------------------------------------------------------------------
class S10bGradSteady(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        title = T("Control 2: Known-alcohol burn", size=28, color=TEXT, weight=BOLD).move_to([0.45, 2.55, 0])

        chamber = make_chamber(center=(-3.85, -0.45, 0), w=3.1, h=2.45, port_len=0.72, port_h=0.46,
                               with_flask=False)
        airflow = make_airflow_stream(chamber, count=5, color=AIR_GRAY)
        s_in = make_sensor_box([chamber.wall_x0 - 0.36, chamber.port_y, 0], color=AIR_GRAY)
        s_out = make_sensor_box([chamber.wall_x1 + 0.36, chamber.port_y, 0], color=AIR_GRAY)
        tag = scope_tag("schematic")

        # Schematic alcohol lamp icon inside chamber
        lamp_body = RoundedRectangle(corner_radius=0.10, width=1.08, height=0.68,
                                     stroke_color=TEXT, stroke_width=3.2, fill_color=GOLD, fill_opacity=0.58)
        lamp_body.move_to([chamber.center_pt[0], chamber.y0 + 0.44, 0])
        lamp_wick = Line(lamp_body.get_top(), lamp_body.get_top() + UP * 0.14, color=TEXT, stroke_width=3.0)
        lamp_flame = Polygon([-0.18, 0, 0], [0.18, 0, 0], [0, 0.44, 0],
                             stroke_color=ORANGE_C, stroke_width=1.8, fill_color=ORANGE_C, fill_opacity=0.95)
        lamp_flame.next_to(lamp_wick, UP, buff=0.02)
        lamp_lbl = T("known alcohol", size=22, color=TEXT, weight=BOLD).move_to([chamber.center_pt[0], chamber.y0 - 0.42, 0])
        lamp = VGroup(lamp_body, lamp_wick, lamp_flame)

        # Right two-thirds: dark panel 'total oxygen used' with two vertical bar slots (NO rate trace, NO numeric ticks)
        px0, px1 = -0.60, 5.75
        py0, py1 = -2.05, 1.45
        panel = Rectangle(width=px1 - px0, height=py1 - py0, stroke_color=AIR_GRAY, stroke_width=2.6,
                          fill_color=PANEL_TINT, fill_opacity=0.95).move_to([(px0 + px1) / 2, (py0 + py1) / 2, 0])
        panel_lbl = T("total oxygen used", size=26, color=TEXT, weight=BOLD).move_to([(px0 + px1) / 2, py1 + 0.30, 0])

        bar_base = -1.35
        exp_h = 2.20
        slot_w = 1.25
        lx = 1.15
        rx = 4.05

        l_outline = DashedVMobject(
            Rectangle(width=slot_w, height=exp_h, stroke_color=GREEN, stroke_width=3.6).move_to([lx, bar_base + exp_h / 2, 0]),
            num_dashes=26, dashed_ratio=0.58,
        )
        r_outline = DashedVMobject(
            Rectangle(width=slot_w, height=exp_h, stroke_color=GREEN, stroke_width=3.6).move_to([rx, bar_base + exp_h / 2, 0]),
            num_dashes=26, dashed_ratio=0.58,
        )
        l_exp_lbl = T("expected", size=22, color=GREEN, weight=BOLD).move_to([lx, bar_base + exp_h + 0.24, 0])
        r_exp_lbl = T("expected", size=22, color=GREEN, weight=BOLD).move_to([rx, bar_base + exp_h + 0.24, 0])

        l_fill_h = ValueTracker(0.01)
        r_fill_h = ValueTracker(0.01)

        def mk_fill(cx, tracker, col):
            def build():
                f = float(np.clip(tracker.get_value(), 0.005, 1.0))
                hh = max(0.02, f * (exp_h - 0.06))
                rect = Rectangle(width=slot_w - 0.12, height=hh, stroke_width=0, fill_color=col, fill_opacity=0.92)
                rect.move_to([cx, bar_base + 0.03 + hh / 2, 0])
                return rect
            return always_redraw(build)

        l_bar = mk_fill(lx, l_fill_h, TEAL)
        r_bar = mk_fill(rx, r_fill_h, RED)

        self.add(badge, title, chamber, airflow, s_in, s_out, lamp, lamp_lbl,
                 panel, panel_lbl, l_outline, r_outline, l_exp_lbl, r_exp_lbl, tag)

        self.at("known total of oxygen")
        pass_tag = T("pass", size=26, color=GREEN, weight=BOLD).move_to([lx, bar_base - 0.36, 0])
        self.add(l_bar)
        self.play(l_fill_h.animate.set_value(1.0), run_time=1.0)
        self.play(FadeIn(pass_tag), run_time=0.35)

        self.at("falls short")
        # Visible gap in the lower-right chamber wall seam with GRAY arrows slipping out
        seam_gap = Rectangle(width=0.22, height=0.42, stroke_width=0, fill_color=BG, fill_opacity=1.0)
        seam_gap.move_to([chamber.wall_x1, chamber.y0 + 0.48, 0])
        leak_arr1 = Arrow([chamber.wall_x1 - 0.08, chamber.y0 + 0.56, 0],
                          [chamber.wall_x1 + 0.72, chamber.y0 + 0.38, 0],
                          buff=0, color=AIR_GRAY, stroke_width=3.6, max_tip_length_to_length_ratio=0.35)
        leak_arr2 = Arrow([chamber.wall_x1 - 0.08, chamber.y0 + 0.38, 0],
                          [chamber.wall_x1 + 0.68, chamber.y0 + 0.14, 0],
                          buff=0, color=AIR_GRAY, stroke_width=3.6, max_tip_length_to_length_ratio=0.35)
        leak_lbl = T("leak", size=24, color=RED, weight=BOLD).move_to([chamber.wall_x1 + 0.85, chamber.y0 - 0.18, 0])
        short_tag = T("shortfall: leak", size=26, color=RED, weight=BOLD).move_to([rx, bar_base - 0.36, 0])
        self.add(r_bar)
        self.play(
            FadeIn(seam_gap),
            GrowArrow(leak_arr1),
            GrowArrow(leak_arr2),
            FadeIn(leak_lbl),
            r_fill_h.animate.set_value(0.56),
            run_time=1.0,
        )
        self.play(FadeIn(short_tag), run_time=0.35)
        self.finish()


# ------------------------------------------------------------------------------
# S11: Graduate — Limits (one honest limit naming calorimetry in one line)
# ------------------------------------------------------------------------------
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        chamber = make_chamber(center=(0.0, -0.45, 0), w=5.6, h=3.6, port_len=1.25,
                               flask_label="living\ncells", flask_scale=1.05)
        airflow = make_airflow_stream(chamber, count=6, color=AIR_GRAY)
        absorb_t = ValueTracker(0.45)
        o2_dots = make_dynamic_o2_dots(chamber, absorb_t, n_dots=16, seed=31, color=TEAL)
        s_in = make_sensor_box([chamber.wall_x0 - 0.62, chamber.port_y, 0], color=AIR_GRAY)
        s_out = make_sensor_box([chamber.wall_x1 + 0.62, chamber.port_y, 0], color=AIR_GRAY)
        tag = scope_tag("schematic")

        # TEAL readout above chamber at right with GREEN 'checks passed' badge
        uptake_box = boxed_label("O₂ uptake", TEAL, size=26, pad=0.18).move_to([1.95, 2.28, 0])
        checks_badge = chip("✓ checks passed", GREEN, size=22, pad=0.12, fill_opacity=0.22)
        checks_badge.next_to(uptake_box, RIGHT, buff=0.22)

        self.add(badge, chamber, airflow, o2_dots, s_in, s_out, uptake_box, checks_badge, tag)

        # On 'measures only oxygen use': the limit belongs to this chamber
        self.at("measures only oxygen")
        only_lbl = T("this chamber: O₂ use only", size=28, color=TEAL, weight=BOLD)
        only_lbl.move_to([0.0, -2.92, 0])
        self.play(FadeIn(only_lbl, shift=UP * 0.12), Indicate(uptake_box, color=TEAL, scale_factor=1.06), run_time=0.7)

        # On 'It does not measure heat directly; that takes calorimetry'
        self.at("does not measure heat")
        self.play(FadeOut(only_lbl), run_time=0.25)
        heat_outline = DashedVMobject(
            RoundedRectangle(corner_radius=0.18, width=6.15, height=4.15, stroke_color=ORANGE_C, stroke_width=4.0)
            .move_to(chamber.center_pt),
            num_dashes=34, dashed_ratio=0.55,
        )
        heat_lbl = T("calorimetry: heat (not measured)", size=28, color=ORANGE_C, weight=BOLD)
        heat_lbl.move_to([0.0, -2.92, 0])
        self.play(Create(heat_outline), FadeIn(heat_lbl, shift=UP * 0.12), run_time=0.75)
        self.finish()


# ------------------------------------------------------------------------------
# S13: Close — Full HopLadder + calm chamber running at right (no heat arrows)
# ------------------------------------------------------------------------------
class S13Close(SpokenScene):
    def construct(self):
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.85, y_bottom=-2.45, spacing=1.35, text_w=6.2,
                        hex_h=0.66, level_size=24, title_size=23, note_size=22)

        chamber = make_chamber(center=(4.25, -0.35, 0), w=3.25, h=2.75, port_len=0.58,
                               flask_label="living\ncells", flask_scale=0.78)
        airflow = make_airflow_stream(chamber, count=5, color=AIR_GRAY)
        absorb_t = ValueTracker(0.45)
        o2_dots = make_dynamic_o2_dots(chamber, absorb_t, n_dots=12, seed=41, color=TEAL)
        tag = scope_tag("schematic")

        self.add(lad, chamber, airflow, o2_dots, tag)

        self.at("steady airflow")
        self.play(FadeIn(lad.fill(0, "Cells use oxygen")), run_time=0.45)

        self.at("oxygen drop")
        self.play(FadeIn(lad.fill(1, "Less leaves than enters")), run_time=0.45)

        self.at("times airflow")
        self.play(FadeIn(lad.fill(2, "Drop × airflow gives uptake")), run_time=0.45)

        self.at("cells use")
        self.play(FadeIn(lad.fill(3, "Controls catch errors and leaks")), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------------------
# S14: Standard End Card (no construct override)
# ------------------------------------------------------------------------------
class S14End(EndCard):
    LINE = "With steady airflow, oxygen drop times airflow tells you how fast cells use oxygen."
