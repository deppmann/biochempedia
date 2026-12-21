# ==============================================================================
# Respirometry and Calorimetry — Ladder Film (method-respirometry-and-calorimetry-ladder)
#
# COLOUR MAP (one colour per concept, kept constant across the entire film):
#   TEAL        (#3FB8C0)  Oxygen / respirometry (O2 dots, inlet/outlet bars, drop, uptake readout)
#   ORANGE_C    (#FF6B35)  Heat / calorimetry (heat-ripple arrows, heat-loss gauge)
#   CELLS_AMBER (#B08044)  Living cells fill inside the uncapped glass flask (distinct from GOLD & ORANGE_C)
#   GOLD        (#D4A843)  Level badge highlight & tagged fuel / tagged product
#   GREEN       (#83C167)  Steady temperature, expected target line, zero mark, Chamber B highlight
#   RED         (#FC6255)  Error offset, shortfall/leak, warming temperature rise
#   AIR_GRAY    (#9AA3B2)  Neutral airflow arrows & chamber outlines
#   TEXT        (#E8EAF0)  Primary labels, ladder rails/rungs
#
# ONE WORLD CARRIED:
#   A transparent leak-tight flow-through chamber with left inlet port/pipe, right outlet port/pipe,
#   and an uncapped glass flask containing living cells (static amber fill). Neutral airflow arrows
#   move steadily left to right. Teal O2 dots ride the air in; some vanish into the flask mouth; fewer
#   leave through the outlet. Orange heat-ripple arrows cross the chamber walls into a heat-loss gauge.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (computed from the lesson's model/values):
#   s00_g7_hook         Airflow arrows move continuously through the chamber; '?' appears over flask & pulses.
#   s02_g7_analogy      Chamber morphs to stove-in-a-box; flame grows, O2 outflow drops, heat ripples speed up; morphs back.
#   s03_hs_respirometry O2 dots flow in, fraction absorbed into flask, fewer exit; inlet/outlet bars rise + drop bracket + uptake readout.
#   s04_hs_calorimetry  Orange heat-ripple arrows cross walls + outlet air into rising heat-loss gauge; flat green thermometer; dashed estimate link.
#   s04b_hs_indirect    TEAL uptake links to metabolic rate via dashed arrow labeled '× energy per liter O2'; fuel A/B chips toggle beside arrow.
#   s05_hs_uses         Chamber shrinks to left icon; 3 labeled lab objects (no people) pop in per clause with gentle pulse on each.
#   s06_col_readout     Formula builds; airflow speed tracker rises, arrow widths grow, outlet bar rises toward inlet while uptake stays constant.
#   s07_col_predict     Two side-by-side schematic chambers: A (21%→16%, 20 mL/min) and B (21%→20%, 400 mL/min), bars scaled to exact ratios.
#   s09_col_answer      Panel B highlights green; equations step through exact drops and rates; uptake bars grow to 1 and 4 mL O2/min (4x ratio); airflow moves at slow vs fast speed.
#   s10_grad_controls   Flask slides out -> zero readouts -> RED error offset; alcohol lamp enters -> expected green line -> shortfall & leak seam.
#   s10b_grad_steady    Flask returns; flat TEAL gas & GREEN temp traces; cells warm -> RED dashed temp trace rises, amber tint warms, heat-loss gauge lags.
#   s11_grad_limits     Zoomed flask: two gray internal route patterns alternate while both readouts stay fixed; GOLD-tagged fuel dot enters & exits in product dot.
#   s12_grad_enabled    Compact chamber at left; citric acid cycle loop and oxygen-electrode + ATP badge appear one per clause.
#   s13_close           Corner badge grows into full HopLadder at left; chamber runs calmly at right; all 4 rung lines fill on cues.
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
    TITLE = "Respirometry and Calorimetry"


# ------------------------------------------------------------------------------
# S02: Grade 7 Analogy (stove in a box -> cells give the same two clues)
# ------------------------------------------------------------------------------
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        chamber = make_chamber(center=(0.0, -0.35, 0), w=6.1, h=3.8, port_len=1.2,
                               flask_label="living\ncells", flask_scale=1.08)
        speed_t = ValueTracker(1.0)
        heat_sp = ValueTracker(0.75)
        airflow = make_airflow_stream(chamber, speed_tracker=speed_t, count=6, color=AIR_GRAY)
        tag = scope_tag("schematic")

        q_chip = chip("?", GOLD, size=44, pad=0.22, fill_opacity=0.22)
        q_chip.move_to(chamber.flask.mouth + UP * 0.54)

        self.add(badge, chamber, airflow, q_chip, tag)

        self.at("respiratory")
        o2_icon = Dot(radius=0.15, color=TEAL)
        o2_lbl = T("respirometry", size=30, color=TEAL, weight=BOLD)
        o2_tag = VGroup(o2_icon, o2_lbl).arrange(RIGHT, buff=0.16).move_to([-0.8, 2.55, 0])
        self.play(FadeIn(o2_tag, shift=RIGHT * 0.15), run_time=0.45)

        self.at("calorimetry")
        ht_icon = Arrow(DOWN * 0.18, UP * 0.18, buff=0, color=ORANGE_C, stroke_width=4.2,
                        max_tip_length_to_length_ratio=0.5)
        ht_lbl = T("calorimetry", size=30, color=ORANGE_C, weight=BOLD)
        ht_tag = VGroup(ht_icon, ht_lbl).arrange(RIGHT, buff=0.16).move_to([2.9, 2.55, 0])
        self.play(FadeIn(ht_tag, shift=LEFT * 0.15), run_time=0.45)

        self.at("stove in a box")
        stove_body = RoundedRectangle(corner_radius=0.12, width=2.1, height=1.35,
                                      stroke_color=TEXT, stroke_width=3.5,
                                      fill_color=GREY, fill_opacity=0.45).move_to([0.0, chamber.y0 + 0.78, 0])
        stove_lbl = T("stove", size=26, color=TEXT, weight=BOLD).move_to(stove_body)
        flame = Polygon(
            [-0.32, 0, 0], [0.32, 0, 0], [0.0, 0.64, 0],
            stroke_color=ORANGE_C, stroke_width=2, fill_color=ORANGE_C, fill_opacity=0.95
        ).next_to(stove_body, UP, buff=0.04)
        stove_group = VGroup(stove_body, stove_lbl, flame)

        o2_dots = make_o2_dots(chamber, absorb_ratio=0.4, n_dots=12, color=TEAL)
        heat_ripples = make_heat_ripples(chamber, speed_tracker=heat_sp, color=ORANGE_C, n_per_side=3)

        self.play(
            FadeOut(q_chip, run_time=0.25),
            FadeOut(chamber.flask, scale=0.92, run_time=0.35),
            FadeIn(o2_dots, run_time=0.4),
            FadeIn(heat_ripples, run_time=0.4),
            run_time=0.4,
        )
        self.play(FadeIn(stove_group, scale=0.92), run_time=0.35)

        self.at("burning faster")
        self.play(
            stove_group[2].animate.scale(1.65, about_edge=DOWN),
            heat_sp.animate.set_value(1.9),
            run_time=0.9,
        )

        self.at("cells give")
        new_flask = make_flask([0.0, chamber.y0 + 1.05 * 1.08, 0], scale=1.08, label_text="living\ncells")
        self.play(
            FadeOut(stove_group, scale=0.92, run_time=0.35),
            heat_sp.animate.set_value(1.0),
            run_time=0.35,
        )
        self.play(FadeIn(new_flask, scale=0.92), run_time=0.4)
        chamber.flask = new_flask
        self.finish()


# ------------------------------------------------------------------------------
# S03: High school — Respirometry (Hex hops Grade 7 -> High school on "air flows steadily")
# ------------------------------------------------------------------------------
class S03HsRespirometry(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # Start on Grade 7 so the hop is seen
        chamber = make_chamber(center=(-1.05, -0.35, 0), w=5.2, h=3.6, port_len=1.05,
                               flask_label="living\ncells", flask_scale=1.0)
        airflow = make_airflow_stream(chamber, count=6, color=AIR_GRAY)
        o2_dots = make_o2_dots(chamber, absorb_ratio=0.45, n_dots=14, color=TEAL)
        tag = scope_tag("schematic")

        s_in = make_sensor_box([chamber.wall_x0 - 0.52, chamber.port_y, 0])
        s_out = make_sensor_box([chamber.wall_x1 + 0.52, chamber.port_y, 0])
        af_lbl = T("airflow", size=24, color=AIR_GRAY, weight=BOLD).move_to(
            [chamber.wall_x0 - 0.72, chamber.port_y + 0.62, 0])

        self.add(badge, chamber, airflow, o2_dots, tag)

        # Exact hop cue from TASK.md
        self.at("air flows steadily")
        hop_badge(self, badge, 1, run_time=0.6)

        self.at("all gas passes")
        self.play(FadeIn(s_in), FadeIn(s_out), FadeIn(af_lbl), run_time=0.55)

        self.at("cells use oxygen")
        in_bar_h = ValueTracker(0.05)
        out_bar_h = ValueTracker(0.05)
        in_bar = make_bar_meter(3.45, -1.65, 0.78, in_bar_h, max_h=2.7, color=TEAL, label="in")
        out_bar = make_bar_meter(4.55, -1.65, 0.78, out_bar_h, max_h=2.7, color=TEAL, label="out")
        self.play(FadeIn(in_bar), FadeIn(out_bar), run_time=0.45)

        self.at("less leaves than enters")
        self.play(
            in_bar_h.animate.set_value(0.92),
            out_bar_h.animate.set_value(0.62),
            run_time=1.0,
        )
        y_top_in = -1.65 + 0.92 * 2.7
        y_top_out = -1.65 + 0.62 * 2.7
        drop_brace = VGroup(
            Line([5.02, y_top_in, 0], [5.22, y_top_in, 0], color=TEAL, stroke_width=3.5),
            Line([5.22, y_top_in, 0], [5.22, y_top_out, 0], color=TEAL, stroke_width=3.5),
            Line([5.22, y_top_out, 0], [5.02, y_top_out, 0], color=TEAL, stroke_width=3.5),
        )
        drop_lbl = T("oxygen\ndrop", size=24, color=TEAL, weight=BOLD).next_to(drop_brace, RIGHT, buff=0.14)
        self.play(Create(drop_brace), FadeIn(drop_lbl), run_time=0.55)

        self.at("oxygen uptake")
        uptake_box = boxed_label("oxygen uptake (per minute)", TEAL, size=24, pad=0.20)
        uptake_box.move_to([2.45, -2.88, 0])
        self.play(FadeIn(uptake_box, shift=UP * 0.15), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------------------
# S04: High school — Calorimetry
# ------------------------------------------------------------------------------
class S04HsCalorimetry(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        chamber = make_chamber(center=(-0.85, -0.35, 0), w=5.2, h=3.6, port_len=1.05,
                               flask_label="living\ncells", flask_scale=1.0)
        airflow = make_airflow_stream(chamber, count=6, color=AIR_GRAY)
        tag = scope_tag("schematic")

        heat_h = ValueTracker(0.10)
        heat_ripples = make_heat_ripples(chamber, color=ORANGE_C, n_per_side=3)
        heat_gauge = make_bar_meter(4.15, -1.65, 0.90, heat_h, max_h=2.85, color=ORANGE_C, label="heat loss")

        air_heat = Arrow(
            [chamber.wall_x1 + 0.1, chamber.port_y - 0.52, 0],
            [chamber.wall_x1 + 1.05, chamber.port_y - 0.52, 0],
            buff=0, color=ORANGE_C, stroke_width=4.0, max_tip_length_to_length_ratio=0.38
        )

        self.add(badge, chamber, airflow, tag)

        self.at("calorimetry measures heat")
        self.play(
            FadeIn(heat_ripples),
            FadeIn(air_heat),
            FadeIn(heat_gauge),
            heat_h.animate.set_value(0.76),
            run_time=1.0,
        )

        self.at("metabolic rate")
        meta_lbl = chip("metabolic rate", TEXT, size=26, pad=0.18, fill_opacity=0.16)
        meta_lbl.move_to([chamber.center_pt[0], chamber.y1 + 0.95, 0])
        self.play(FadeIn(meta_lbl, shift=DOWN * 0.12), run_time=0.5)

        self.at("steady temperature")
        # Place thermometer cleanly INSIDE chamber right of flask so label touches no wall
        tx = chamber.center_pt[0] + 1.72
        therm_stem = Line([tx, -1.45, 0], [tx, -0.45, 0], color=TEXT, stroke_width=4.2)
        therm_bulb = Dot([tx, -1.54, 0], radius=0.16, color=GREEN)
        therm_mark = Line([tx - 0.22, -0.82, 0], [tx + 0.22, -0.82, 0], color=GREEN, stroke_width=5)
        therm_lbl = T("steady T", size=22, color=GREEN, weight=BOLD).next_to(therm_mark, UP, buff=0.45)
        therm_lbl.layout_ok = True
        therm = VGroup(therm_stem, therm_bulb, therm_mark, therm_lbl)
        self.play(FadeIn(therm), run_time=0.5)

        self.at("heat lost equals")
        est_arrow = DashedLine(
            heat_gauge.track.get_top() + UP * 0.10,
            meta_lbl.get_right() + RIGHT * 0.12,
            color=ORANGE_C, stroke_width=3.8, dash_length=0.14
        )
        est_tag = T("≈ estimate", size=24, color=ORANGE_C, weight=BOLD).move_to([2.65, 2.18, 0])
        self.play(Create(est_arrow), FadeIn(est_tag), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------------------
# S04b: High school — Indirect calorimetry
# ------------------------------------------------------------------------------
class S04bHsIndirect(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        chamber = make_chamber(center=(-2.35, -0.35, 0), w=4.4, h=3.3, port_len=0.85,
                               flask_label="living\ncells", flask_scale=0.92)
        airflow = make_airflow_stream(chamber, count=5, color=AIR_GRAY)
        o2_dots = make_o2_dots(chamber, absorb_ratio=0.45, n_dots=12, color=TEAL)
        tag = scope_tag("schematic")

        meta_lbl = chip("metabolic rate", TEXT, size=26, pad=0.18, fill_opacity=0.16)
        meta_lbl.move_to([3.55, 1.35, 0])

        heat_h = ValueTracker(0.68)
        heat_gauge = make_bar_meter(5.65, -1.65, 0.62, heat_h, max_h=2.1, color=ORANGE_C, label="heat")
        heat_gauge.set_opacity(0.32)

        uptake_box = boxed_label("oxygen uptake", TEAL, size=26, pad=0.22)
        uptake_box.move_to([3.55, -1.65, 0])

        self.add(badge, chamber, airflow, o2_dots, meta_lbl, heat_gauge, tag)

        self.at("indirect calorimetry")
        self.play(FadeIn(uptake_box, scale=0.95), run_time=0.5)
        ind_tag = T("indirect calorimetry", size=24, color=TEAL, weight=BOLD).move_to([3.55, 2.25, 0])
        self.play(FadeIn(ind_tag), run_time=0.4)

        self.at("converts oxygen uptake")
        arr = DashedLine(
            uptake_box.get_top() + UP * 0.10,
            meta_lbl.get_bottom() + DOWN * 0.22,
            color=TEAL, stroke_width=4.2, dash_length=0.14
        )
        tip = Triangle(fill_color=TEAL, fill_opacity=1, stroke_width=0).scale(0.14).move_to(meta_lbl.get_bottom() + DOWN * 0.15)
        factor_lbl = T("× energy / L O₂\n≈ estimate", size=22, color=TEAL, weight=BOLD).next_to(arr, LEFT, buff=0.22)
        self.play(Create(arr), FadeIn(tip), FadeIn(factor_lbl), run_time=0.6)

        self.at("each fuel")
        fuel_a = chip("fuel A", GOLD, size=24, pad=0.14)
        fuel_b = chip("fuel B", GREEN, size=24, pad=0.14)
        fuel_a.next_to(arr, RIGHT, buff=0.20).shift(UP * 0.36)
        fuel_b.next_to(arr, RIGHT, buff=0.20).shift(DOWN * 0.36)
        self.play(FadeIn(fuel_a), run_time=0.45)
        self.play(FadeIn(fuel_b), run_time=0.45)
        self.play(fuel_a.animate.scale(1.12), rate_func=there_and_back, run_time=0.35)
        self.play(fuel_b.animate.scale(1.12), rate_func=there_and_back, run_time=0.35)
        self.finish()


# ------------------------------------------------------------------------------
# S05: High school — Uses (3 labeled objects, no people, no big cards)
# ------------------------------------------------------------------------------
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        chamber = make_chamber(center=(-4.3, -0.4, 0), w=2.3, h=1.65, port_len=0.55, port_h=0.34,
                               flask_label="", flask_scale=0.48)
        airflow = make_airflow_stream(chamber, count=3, color=AIR_GRAY)
        tag = scope_tag("schematic")
        self.add(badge, chamber, airflow, tag)

        tube = RoundedRectangle(corner_radius=0.1, width=1.15, height=0.40, stroke_color=TEAL, stroke_width=3.5,
                                fill_color=TEAL, fill_opacity=0.28)
        sw = Circle(radius=0.42, stroke_color=TEXT, stroke_width=3.5, fill_color=PANEL_TINT, fill_opacity=0.95)
        sw_hand = Line(sw.get_center(), sw.get_center() + UP * 0.26, color=GOLD, stroke_width=3.5)
        icon1 = VGroup(tube, VGroup(sw, sw_hand)).arrange(RIGHT, buff=0.22)
        lab1 = T("exercise\nphysiologist", size=24, color=TEXT, weight=BOLD).next_to(icon1, DOWN, buff=0.24)
        g1 = VGroup(icon1, lab1).move_to([-0.85, -0.25, 0])

        meter_box = RoundedRectangle(corner_radius=0.12, width=1.6, height=1.12, stroke_color=TEAL, stroke_width=3.5,
                                     fill_color=TEAL, fill_opacity=0.24)
        meter_txt = M("O₂", 30, TEAL).move_to(meter_box)
        icon2 = VGroup(meter_box, meter_txt)
        lab2 = T("dietitian", size=24, color=TEXT, weight=BOLD).next_to(icon2, DOWN, buff=0.24)
        g2 = VGroup(icon2, lab2).move_to([2.05, -0.25, 0])

        p_box = Rectangle(width=1.6, height=1.08, stroke_color=AIR_GRAY, stroke_width=3.5,
                          fill_color=PANEL_TINT, fill_opacity=0.95)
        p_arr = Arrow(p_box.get_left() + LEFT * 0.35, p_box.get_right() + RIGHT * 0.35,
                      buff=0, color=AIR_GRAY, stroke_width=3.5, max_tip_length_to_length_ratio=0.22)
        p_sens = Dot(p_box.get_right() + RIGHT * 0.12, radius=0.10, color=TEAL)
        icon3 = VGroup(p_box, p_arr, p_sens)
        lab3 = T("ecologist", size=24, color=TEXT, weight=BOLD).next_to(icon3, DOWN, buff=0.24)
        g3 = VGroup(icon3, lab3).move_to([4.85, -0.25, 0])

        self.at("exercise physiologists")
        self.play(FadeIn(g1, scale=0.85), run_time=0.45)
        self.play(g1.animate.scale(1.08), rate_func=there_and_back, run_time=0.35)

        self.at("dieticians")
        self.play(FadeIn(g2, scale=0.85), run_time=0.45)
        self.play(g2.animate.scale(1.08), rate_func=there_and_back, run_time=0.35)

        self.at("ecologists")
        self.play(FadeIn(g3, scale=0.85), run_time=0.45)
        self.play(g3.animate.scale(1.08), rate_func=there_and_back, run_time=0.35)
        self.finish()


# ------------------------------------------------------------------------------
# S06: College — Readout formula (Hex hops High school -> College on "air enters at")
# ------------------------------------------------------------------------------
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Start on High school so hop is seen
        chamber = make_chamber(center=(-2.65, -0.35, 0), w=4.5, h=3.2, port_len=0.88,
                               flask_label="living\ncells", flask_scale=0.92)
        speed_t = ValueTracker(1.0)
        width_t = ValueTracker(1.0)
        airflow = make_airflow_stream(chamber, speed_tracker=speed_t, width_tracker=width_t, count=6, color=AIR_GRAY)
        o2_dots = make_o2_dots(chamber, absorb_ratio=0.38, n_dots=12, speed_tracker=speed_t, color=TEAL)
        tag = scope_tag("schematic")

        in_h = ValueTracker(0.92)
        out_h = ValueTracker(0.55)
        in_bar = make_bar_meter(2.05, -1.65, 0.72, in_h, max_h=2.3, color=TEAL, label="21% O₂")
        out_bar = make_bar_meter(3.35, -1.65, 0.72, out_h, max_h=2.3, color=TEAL, label="out")

        self.add(badge, chamber, airflow, o2_dots, in_bar, out_bar, tag)

        # Exact hop cue from TASK.md
        self.at("air enters at")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("leaves lower")
        eq1 = M("oxygen drop = in − out", 26, TEAL).move_to([3.25, 1.85, 0])

        self.at("subtracting")
        self.play(FadeIn(eq1, shift=UP * 0.12), run_time=0.5)

        self.at("multiply by airflow")
        eq2 = M("uptake ≈ drop × airflow", 26, TEXT).move_to([3.25, 1.25, 0])
        self.play(FadeIn(eq2, shift=UP * 0.12), run_time=0.5)

        self.at("faster air")
        fixed_note = T("same uptake", size=24, color=GOLD, weight=BOLD).move_to([2.7, -2.58, 0])
        self.play(
            speed_t.animate.set_value(2.4),
            width_t.animate.set_value(1.9),
            out_h.animate.set_value(0.83),
            FadeIn(fixed_note),
            run_time=1.3,
        )

        self.at("equal dry airflow")
        eq_in = T("=", size=34, color=TEXT, weight=BOLD).move_to([chamber.wall_x0 - 0.45, chamber.port_y + 0.56, 0])
        eq_out = T("=", size=34, color=TEXT, weight=BOLD).move_to([chamber.wall_x1 + 0.45, chamber.port_y + 0.56, 0])
        dry_lbl = T("equal dry airflow in = out", size=24, color=AIR_GRAY).move_to([2.7, -3.05, 0])
        self.play(FadeIn(eq_in), FadeIn(eq_out), FadeIn(dry_lbl), run_time=0.55)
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
        a_eq1 = M("21% − 16% = 5 pp", 26, TEAL).move_to([ax, -1.98, 0])
        self.play(FadeIn(a_eq1), run_time=0.5)

        self.at("five percent of")
        a_eq2 = M("5% × 20 = 1 mL/min", 26, TEAL).move_to([ax, -1.98, 0])
        self.play(swap(a_eq1, a_eq2, run_time=0.55))

        a_up_h = ValueTracker(0.05)
        a_up_bar = make_bar_meter(ax + 2.05, -1.25, 0.56, a_up_h, max_h=1.75, color=TEAL)
        a_up_lbl = M("1", 26, TEXT).move_to([ax + 2.05, -1.25 + 0.25 * 1.75 + 0.26, 0])
        self.play(FadeIn(a_up_bar), a_up_h.animate.set_value(0.25), FadeIn(a_up_lbl), run_time=0.6)

        self.at("b drops")
        b_eq1 = M("21% − 20% = 1 pp", 26, GREEN).move_to([bx, -1.98, 0])
        self.play(FadeIn(b_eq1), run_time=0.5)

        self.at("one percent of")
        b_eq2 = M("1% × 400 = 4 mL/min", 26, GREEN).move_to([bx, -1.98, 0])
        self.play(swap(b_eq1, b_eq2, run_time=0.55))

        b_up_h = ValueTracker(0.05)
        b_up_bar = make_bar_meter(bx + 2.05, -1.25, 0.56, b_up_h, max_h=1.75, color=GREEN)
        b_up_lbl = M("4", 26, TEXT).move_to([bx + 2.05, -1.25 + 1.0 * 1.75 + 0.26, 0])
        self.play(FadeIn(b_up_bar), b_up_h.animate.set_value(1.0), FadeIn(b_up_lbl), run_time=0.7)

        self.at("four times as much")
        four_x = chip("B = 4× A (4 vs 1 mL O₂/min)", GREEN, size=28, pad=0.2, fill_opacity=0.22)
        four_x.move_to([0.0, -2.95, 0])
        self.play(FadeIn(four_x, scale=0.9), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------------------
# S10: Graduate — Controls (Hex hops College -> Graduate on "what could fool")
# ------------------------------------------------------------------------------
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Start on College so hop is seen
        chamber = make_chamber(center=(-1.45, -0.35, 0), w=4.8, h=3.3, port_len=0.95,
                               flask_label="living\ncells", flask_scale=0.95)
        airflow = make_airflow_stream(chamber, count=6, color=AIR_GRAY)
        tag = scope_tag("schematic")

        o2_h = ValueTracker(0.02)
        ht_h = ValueTracker(0.02)
        o2_bar = make_bar_meter(3.05, -1.65, 0.72, o2_h, max_h=2.5, color=TEAL, label="O₂ uptake", label_size=22)
        ht_bar = make_bar_meter(5.05, -1.65, 0.72, ht_h, max_h=2.5, color=ORANGE_C, label="heat loss", label_size=22)
        zero_lbl = M("0", 28, GREEN).move_to([4.05, -1.65, 0])

        self.add(badge, chamber, airflow, o2_bar, ht_bar, zero_lbl, tag)

        # Exact hop cue from TASK.md
        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("empty chamber")
        self.play(chamber.flask.animate.shift(DOWN * 0.9).set_opacity(0), run_time=0.65)
        self.remove(chamber.flask)

        self.at("any reading there")
        err_bar = Rectangle(width=0.66, height=0.65, stroke_width=0, fill_color=RED, fill_opacity=0.95)
        err_bar.move_to([3.05, -1.65 + 0.325, 0])
        # Put label cleanly ABOVE the bar track so no line cuts through it
        err_lbl = T("error", size=26, color=RED, weight=BOLD).next_to(o2_bar.track, UP, buff=0.18)
        self.play(FadeIn(err_bar), FadeIn(err_lbl), run_time=0.55)

        self.at("burning a known")
        lamp_body = RoundedRectangle(corner_radius=0.1, width=1.15, height=0.75,
                                     stroke_color=TEXT, stroke_width=3.2, fill_color=GOLD, fill_opacity=0.55)
        lamp_body.move_to([chamber.center_pt[0], chamber.y0 + 0.48, 0])
        lamp_flame = Polygon([-0.20, 0, 0], [0.20, 0, 0], [0, 0.46, 0],
                             stroke_color=ORANGE_C, stroke_width=2, fill_color=ORANGE_C, fill_opacity=0.95)
        lamp_flame.next_to(lamp_body, UP, buff=0.05)
        lamp_lbl = T("known\nalcohol", size=24, color=TEXT, weight=BOLD).next_to(lamp_body, RIGHT, buff=0.22)
        lamp = VGroup(lamp_body, lamp_flame, lamp_lbl)
        self.play(FadeOut(err_bar), FadeOut(err_lbl), FadeIn(lamp), run_time=0.55)

        self.at("expected oxygen")
        exp_y = -1.65 + 0.78 * 2.5
        exp_line = DashedLine([2.45, exp_y, 0], [3.65, exp_y, 0], color=GREEN, stroke_width=4.2, dash_length=0.12)
        exp_lbl = T("expected", size=24, color=GREEN, weight=BOLD).next_to(o2_bar.track, UP, buff=0.18)
        self.play(Create(exp_line), FadeIn(exp_lbl), o2_h.animate.set_value(0.78), run_time=0.75)

        self.at("a shortfall flags")
        short_bar = Rectangle(width=0.66, height=0.52 * 2.5, stroke_width=0, fill_color=RED, fill_opacity=0.95)
        short_bar.move_to([3.05, -1.65 + 0.26 * 2.5, 0])
        leak_arr = Arrow([chamber.center_pt[0] + 0.9, chamber.y1 - 0.08, 0],
                         [chamber.center_pt[0] + 1.45, chamber.y1 + 0.75, 0],
                         buff=0, color=RED, stroke_width=4.2, max_tip_length_to_length_ratio=0.38)
        leak_lbl = T("leak", size=26, color=RED, weight=BOLD).next_to(leak_arr, RIGHT, buff=0.12)
        self.play(
            o2_h.animate.set_value(0.02),
            FadeIn(short_bar),
            GrowArrow(leak_arr),
            FadeIn(leak_lbl),
            run_time=0.65,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S10b: Graduate — Steady state
# ------------------------------------------------------------------------------
class S10bGradSteady(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        chamber = make_chamber(center=(-2.6, -0.35, 0), w=4.3, h=3.2, port_len=0.85,
                               flask_label="living\ncells", flask_scale=0.90)
        airflow = make_airflow_stream(chamber, count=5, color=AIR_GRAY)
        heat_ripples = make_heat_ripples(chamber, color=ORANGE_C, n_per_side=2)
        tag = scope_tag("schematic")

        p_gas = Plot(box=(0.8, 3.3, 0.35, 1.85), xr=(0, 10), yr=(0, 1),
                     xticks=(), yticks=(), xlabel="time", ylabel="gas (O₂)", color=GREY, size=22, label_size=24)
        p_tmp = Plot(box=(3.85, 6.2, 0.35, 1.85), xr=(0, 10), yr=(0, 1),
                     xticks=(), yticks=(), xlabel="time", ylabel="temp (T)", color=GREY, size=22, label_size=24)

        t_tr = ValueTracker(0.1)
        gas_curve = p_gas.live_curve(lambda x: 0.55, t_tr, color=TEAL, width=5.5)
        tmp_flat = p_tmp.live_curve(lambda x: 0.42, t_tr, color=GREEN, width=5.5)

        heat_h = ValueTracker(0.75)
        heat_gauge = make_bar_meter(3.05, -2.25, 0.80, heat_h, max_h=1.70, color=ORANGE_C, label="heat loss")
        ref_y = -2.25 + 0.80 * 1.70
        ref_line = DashedLine([2.35, ref_y, 0], [3.75, ref_y, 0], color=AIR_GRAY, stroke_width=3.8, dash_length=0.12)
        ref_lbl = T("heat made\n(schematic)", size=22, color=AIR_GRAY, line_spacing=0.85).next_to(ref_line, RIGHT, buff=0.18)

        self.add(badge, chamber, airflow, heat_ripples, p_gas, p_tmp, gas_curve, tmp_flat, tag)

        self.at("steady state")
        ss_lbl = T("steady state", size=26, color=GREEN, weight=BOLD).move_to([3.5, 2.55, 0])
        self.play(t_tr.animate.set_value(5.5), FadeIn(ss_lbl), run_time=1.8, rate_func=linear)

        self.at("while cells warm")
        tmp_warm = p_tmp.curve(lambda x: 0.42 + 0.46 * (x - 5.5) / 4.5, x0=5.5, x1=10.0,
                               color=RED, width=5.5)
        tmp_warm_d = DashedVMobject(tmp_warm, num_dashes=10)
        not_ss_lbl = T("not steady state", size=26, color=RED, weight=BOLD).move_to([3.5, 2.55, 0])
        self.play(
            swap(ss_lbl, not_ss_lbl, run_time=0.45),
            Create(tmp_warm_d),
            chamber.flask.fill.animate.set_fill(CELLS_WARM, opacity=0.90),
            t_tr.animate.set_value(10.0),
            run_time=1.2,
        )

        self.at("heat loss reads low")
        self.play(
            FadeIn(heat_gauge),
            Create(ref_line),
            FadeIn(ref_lbl),
            heat_h.animate.set_value(0.46),
            run_time=0.85,
        )
        self.finish()


# ------------------------------------------------------------------------------
# S11: Graduate — Limits (whole-sample sum, tagged fuel -> tagged product)
# ------------------------------------------------------------------------------
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        flask = make_flask([-1.45, -0.35, 0], scale=1.75, label_text="", show_label=False)
        tag = scope_tag("schematic")

        o2_h = ValueTracker(0.70)
        ht_h = ValueTracker(0.70)
        o2_bar = make_bar_meter(3.15, -1.65, 0.78, o2_h, max_h=2.5, color=TEAL, label="O₂ uptake", label_size=22)
        ht_bar = make_bar_meter(5.05, -1.65, 0.78, ht_h, max_h=2.5, color=ORANGE_C, label="heat loss", label_size=22)

        # Two alternative simple GRAY route patterns inside the flask (bold for clear readability)
        route_a = VGroup(
            Arrow([-2.55, -0.6, 0], [-1.45, 0.05, 0], buff=0, color=TEXT, stroke_width=7.0),
            Arrow([-1.45, 0.05, 0], [-0.35, -0.6, 0], buff=0, color=TEXT, stroke_width=7.0),
        )
        route_b = VGroup(
            Arrow([-2.55, -0.6, 0], [-1.45, -1.25, 0], buff=0, color=AIR_GRAY, stroke_width=7.0),
            Arrow([-1.45, -1.25, 0], [-0.35, -0.6, 0], buff=0, color=AIR_GRAY, stroke_width=7.0),
        )

        # Live dot moving along upper route while readouts remain unchanged
        runner = Dot([-2.55, -0.6, 0], radius=0.11, color=GOLD)
        runner.layout_ok = True
        runner._t = 0.0
        def run_upd(mob, dt):
            mob._t = (mob._t + dt * 0.85) % 2.0
            if mob._t < 1.0:
                u = mob._t
                x = -2.55 + u * 2.2
                y = -0.6 + 0.65 * np.sin(u * np.pi)
            else:
                u = mob._t - 1.0
                x = -2.55 + u * 2.2
                y = -0.6 - 0.65 * np.sin(u * np.pi)
            mob.move_to([x, y, 0])
        runner.add_updater(run_upd)

        self.add(badge, flask, o2_bar, ht_bar, route_a, runner, tag)

        # Gentle continuous alternation right from start so student sees two routes giving same totals
        self.play(swap(route_a, route_b, run_time=0.65))
        self.play(swap(route_b, route_a, run_time=0.65))

        self.at("different reactions")
        self.play(swap(route_a, route_b, run_time=0.65))
        self.play(swap(route_b, route_a, run_time=0.65))

        self.at("same totals")
        same_lbl = chip("same totals", TEXT, size=26, pad=0.18, fill_opacity=0.16)
        same_lbl.move_to([4.1, 1.50, 0])
        self.play(FadeIn(same_lbl), swap(route_a, route_b, run_time=0.65))
        self.play(swap(route_b, route_a, run_time=0.65))

        self.at("tag fuel molecules")
        runner.clear_updaters()
        self.play(FadeOut(runner), run_time=0.25)
        fuel_dot = Dot([-4.55, -0.5, 0], radius=0.18, color=GOLD)
        fuel_lbl = T("tagged fuel", size=24, color=GOLD, weight=BOLD).next_to(fuel_dot, UP, buff=0.20)
        self.play(FadeIn(fuel_dot), FadeIn(fuel_lbl), run_time=0.45)
        self.play(fuel_dot.animate.move_to([-1.45, -0.55, 0]), FadeOut(fuel_lbl), run_time=1.0)

        self.at("find the tags")
        prod_dot = Dot([-1.45, -0.55, 0], radius=0.17, color=GOLD)
        prod_lbl = T("tagged\nproduct", size=24, color=GOLD, weight=BOLD, line_spacing=0.85).move_to([1.50, 0.12, 0])
        self.remove(fuel_dot)
        self.add(prod_dot)
        self.play(prod_dot.animate.move_to([1.50, -0.60, 0]), FadeIn(prod_lbl), run_time=0.85)
        self.finish()


# ------------------------------------------------------------------------------
# S12: Graduate — Enabled (citric acid cycle loop + O2 electrode & ATP badge)
# ------------------------------------------------------------------------------
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        chamber = make_chamber(center=(-4.25, -0.4, 0), w=2.3, h=1.65, port_len=0.55, port_h=0.34,
                               flask_label="", flask_scale=0.48)
        airflow = make_airflow_stream(chamber, count=3, color=AIR_GRAY)
        tag = scope_tag("schematic")
        self.add(badge, chamber, airflow, tag)

        # Object 1: larger circular reaction loop so label fits comfortably inside
        cyc_ring = Circle(radius=1.18, stroke_color=TEAL, stroke_width=4.5, fill_color=TEAL, fill_opacity=0.08)
        cyc_arr = Arrow(
            cyc_ring.point_at_angle(0.25), cyc_ring.point_at_angle(0.68),
            buff=0, color=TEAL, stroke_width=4.5, max_tip_length_to_length_ratio=0.55
        )
        cyc_lbl = T("citric acid\ncycle", size=26, color=TEXT, weight=BOLD, line_spacing=0.9).move_to(cyc_ring)
        cyc_lbl.layout_ok = True
        g1 = VGroup(cyc_ring, cyc_arr, cyc_lbl).move_to([-0.2, -0.35, 0])

        # Object 2: oxygen-electrode probe beside ATP badge
        probe = Rectangle(width=0.36, height=1.45, stroke_color=AIR_GRAY, stroke_width=3.5,
                          fill_color=TEAL, fill_opacity=0.35)
        probe_tip = Triangle(fill_color=TEAL, fill_opacity=0.95, stroke_width=0).scale(0.18).rotate(PI).next_to(probe, DOWN, buff=0)
        atp_badge = chip("ATP", GOLD, size=36, pad=0.26, fill_opacity=0.24)
        icon2 = VGroup(VGroup(probe, probe_tip), atp_badge).arrange(RIGHT, buff=0.35)
        lbl2 = T("ATP production", size=26, color=TEXT, weight=BOLD).next_to(icon2, DOWN, buff=0.24)
        g2 = VGroup(icon2, lbl2).move_to([3.65, -0.35, 0])

        self.at("citric acid cycle")
        self.play(FadeIn(g1, scale=0.88), run_time=0.55)

        self.at("mitochondria tie")
        self.play(FadeIn(g2, scale=0.88), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------------------
# S13: Close — Full HopLadder + calm chamber running at right
# Exact rung fill cues from TASK.md
# ------------------------------------------------------------------------------
class S13Close(SpokenScene):
    def construct(self):
        # Full HopLadder at frame left, current rung = Graduate (3), wide text_w so nothing shrinks < 22pt
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.85, y_bottom=-2.45, spacing=1.35, text_w=6.2,
                        hex_h=0.66, level_size=24, title_size=23, note_size=22)

        # Calm chamber running at frame right, clear of ladder text
        chamber = make_chamber(center=(4.25, -0.35, 0), w=3.25, h=2.75, port_len=0.58,
                               flask_label="living\ncells", flask_scale=0.78)
        airflow = make_airflow_stream(chamber, count=5, color=AIR_GRAY)
        o2_dots = make_o2_dots(chamber, absorb_ratio=0.4, n_dots=10, color=TEAL)
        heat_ripples = make_heat_ripples(chamber, color=ORANGE_C, n_per_side=2)
        tag = scope_tag("schematic")

        self.add(lad, chamber, airflow, o2_dots, heat_ripples, tag)

        # Exact single-word cues from TASK.md
        self.at("at")
        self.play(FadeIn(lad.fill(0, "Oxygen used, heat released")), run_time=0.4)

        self.at("state")
        self.play(FadeIn(lad.fill(1, "Oxygen and heat estimate rate")), run_time=0.4)

        self.at("used")
        self.play(FadeIn(lad.fill(2, "Oxygen drop × airflow gives uptake")), run_time=0.4)

        self.at("heat")
        self.play(FadeIn(lad.fill(3, "Controls catch errors; tags trace reactions")), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------------------
# S14: Standard End Card (no construct override)
# ------------------------------------------------------------------------------
class S14End(EndCard):
    LINE = "At steady state, oxygen used and heat lost estimate how fast cells use energy."
