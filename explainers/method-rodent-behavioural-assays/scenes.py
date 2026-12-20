# COLOUR MAP (one colour per concept for the entire film):
#   GRAY  (#9BA5B8)  chambers, apparatus, road track, speaker body, geometric subject/car markers
#   TEAL  (#2EC4B6)  controlled cue (sound waves, stop lamp, 'During tone' column shading)
#   AMBER (#F59E0B)  shock (floor-bar flash, shock marker in training strips)
#   BLUE  (#4F86F7)  measured behavior (freezing duration bars, freezing % bars, observer bars)
#   WHITE (#E8EAF0)  arithmetic brackets, answer outline, primary text
#   GREEN (#83C167)  expected control outcome, control checkmark
#   RED   (#FC6255)  flagged control concern (training/scoring check, jumpiness warning)
#   GOLD  (#D4A843)  level badge / HopLadder current rung and Hex mascot accents
#
# ONE WORLD CARRIED:
#   A dark-slate schematic test chamber (GRAY walls, speaker icon on left wall, moving/freezing
#   geometric GRAY puck 'subject') carried from hook through analogy, setup, conditioning, uses,
#   freezing-percent readout/predict/answer plots, graduate controls/limits/enabled, and close.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
#   s00_g7_hook          GRAY puck walks a seeded spline path in the chamber; 3 '?' tags merge to 1 '?'.
#   s02_g7_analogy       Car decelerates under constant braking on 'stop' with live stopwatch + BLUE bar;
#                        morphs to chamber where cue rings pause the puck and 3 computed trial bars grow.
#   s03_hs_setup         Outside noise waves oscillate then damp down; cue plays, puck freezes, 2 observer
#                        bars grow live while puck is still (observer 2 lagged behind observer 1).
#   s04_hs_conditioning  AMBER shock jolts puck; 3 paired tone+shock timeline cells fill; shock clears
#                        for test; puck alternates moving/still while BLUE freezing bar integrates time.
#   s05_hs_uses          Chamber shrinks left; 3 schematic job objects (no people) pop in per clause.
#   s06_col_readout      Frozen-strip share grows into bar height on 0-100 plot; baseline/during bars
#                        rise with WHITE difference bracket; brief high-baseline ceiling demo (82%).
#   s07_col_predict      Two-panel 0-100 plot animates exact computed bars: A 10%->60%, B 60%->70%.
#   s09_col_answer       WHITE outline on A; B dashed 60% baseline crosses into During; exact brackets
#                        and arithmetic equations grow for 60-10=50 and 70-60=10.
#   s10_grad_controls    Paired bar rises (15->65), drops flat (15->15, RED), restores; unpaired control
#                        appears with separated strip, rises less (15->28), jumps to 65 (RED), restores.
#   s11_grad_limit       Paired plot grows on left; divider draws, thought bubble clears, movement tag
#                        appears; open-arena puck traces seeded wandering path and dims movement tag.
#   s12_grad_enabled     Chamber shrinks left and feeds 3 schematic research objects popping in per clause.
#   s13_close            Corner level badge expands to full HopLadder (here=3); 4 rung summaries fade
#                        in on word cues beside the chamber with BLUE freezing bar and GREEN check.

import numpy as np
from bp_parts import *
from bp_ladder import HopLadder

# Override concept colours so BLUE (measured behavior) and TEAL (cue) are unmistakably distinct.
BLUE = "#4F86F7"
TEAL = "#2EC4B6"
AMBER = "#F59E0B"
GRAY = "#9BA5B8"
SLATE_FILL = "#242B3A"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
BADGE_X = -5.78
BADGE_Y_BOT = 1.92
BADGE_STEP = 0.41
BADGE_HALF = 0.24
BADGE_HEX_H = 0.46
BADGE_LABEL_X = -5.26


# ------------------------------------------------------------------ shared helpers
def _badge_rung_y(i):
    return BADGE_Y_BOT + i * BADGE_STEP


def _badge_stand(i, hex_h=BADGE_HEX_H):
    return np.array([BADGE_X, _badge_rung_y(i) + hex_h / 2 + 0.03, 0.0])


def level_badge(level_index):
    """Mini hop ladder inside x -6.3..-3.6, y 1.7..3.5 with level name in GOLD bold size 30."""
    top = _badge_rung_y(3)
    rails = VGroup(
        Line([BADGE_X - BADGE_HALF, BADGE_Y_BOT - 0.12, 0], [BADGE_X - BADGE_HALF, top + 0.46, 0], color=TEXT, stroke_width=3.2),
        Line([BADGE_X + BADGE_HALF, BADGE_Y_BOT - 0.12, 0], [BADGE_X + BADGE_HALF, top + 0.46, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([BADGE_X - BADGE_HALF, _badge_rung_y(i), 0], [BADGE_X + BADGE_HALF, _badge_rung_y(i), 0], color=TEXT, stroke_width=4)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([BADGE_X - BADGE_HALF * 0.85, _badge_rung_y(level_index), 0],
                [BADGE_X + BADGE_HALF * 0.85, _badge_rung_y(level_index), 0], color=GOLD, stroke_width=5)
    gold.layout_ok = True
    hx = hex_mascot(BADGE_HEX_H).move_to(_badge_stand(level_index))
    hx.layout_ok = True
    label = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    label.move_to([BADGE_LABEL_X, (_badge_rung_y(0) + _badge_rung_y(3)) / 2 + 0.08, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold, hx, label)
    g.rails, g.rungs, g.gold, g.hex, g.label = rails, rungs, gold, hx, label
    return g


def badge_hop(scene, badge, new_level):
    """Hex hops up one rung in ~0.6 s, gold moves up, label swaps, slight pop once."""
    new_label = T(LEVEL_NAMES[new_level], size=30, color=GOLD, weight=BOLD)
    new_label.move_to(badge.label.get_left(), aligned_edge=LEFT)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(_badge_stand(new_level)),
        badge.gold.animate.move_to([BADGE_X, _badge_rung_y(new_level), 0]),
        swap(badge.label, new_label, run_time=0.55),
        run_time=0.6,
        rate_func=smooth,
    )
    badge.label = new_label
    scene.play(badge.hex.animate.scale(1.2), run_time=0.12, rate_func=smooth)
    scene.play(badge.hex.animate.scale(1 / 1.2), run_time=0.12, rate_func=smooth)


def build_chamber(center=(0.0, -0.15, 0.0), w=7.2, h=4.3, show_speaker=False, show_floor_bars=False):
    """Schematic dark-slate test chamber: lifted slate fill, thick GRAY walls, floor, optional speaker & shock bars."""
    c = np.array(center, dtype=float)
    walls = RoundedRectangle(
        corner_radius=0.18, width=w, height=h,
        stroke_color=GRAY, stroke_width=5.5,
        fill_color=SLATE_FILL, fill_opacity=0.95,
    ).move_to(c)
    floor_y = walls.get_bottom()[1] + 0.40
    floor_line = Line(
        [walls.get_left()[0] + 0.22, floor_y, 0],
        [walls.get_right()[0] - 0.22, floor_y, 0],
        color=GRAY, stroke_width=3.5,
    )
    g = VGroup(walls, floor_line)
    g.walls = walls
    g.floor_line = floor_line
    g.floor_y = floor_y
    if show_floor_bars:
        xs = np.linspace(walls.get_left()[0] + 0.48, walls.get_right()[0] - 0.48, 9)
        bars = VGroup(*[Line([x, floor_y - 0.16, 0], [x, floor_y + 0.10, 0], color=GRAY, stroke_width=5.5) for x in xs])
        g.add(bars)
        g.floor_bars = bars
    if show_speaker:
        sp = build_speaker(scale=1.05).move_to([walls.get_left()[0] + 0.52, walls.get_top()[1] - 0.68, 0])
        g.add(sp)
        g.speaker = sp
    return g


def build_speaker(scale=1.0, color=GRAY):
    """Simple geometric speaker icon (rectangle + trapezoid cone)."""
    box = Rectangle(width=0.22, height=0.34, color=color, stroke_width=3.2, fill_color=color, fill_opacity=0.45)
    cone = Polygon(
        box.get_corner(UR),
        box.get_corner(UR) + np.array([0.28, 0.22, 0]),
        box.get_corner(DR) + np.array([0.28, -0.22, 0]),
        box.get_corner(DR),
        color=color, stroke_width=3.2, fill_color=color, fill_opacity=0.32,
    )
    g = VGroup(box, cone).scale(scale)
    g.mouth = cone.get_right()
    return g


def speaker_mouth(speaker):
    """Live right-edge point of a speaker icon (safe after move_to/shift/scale)."""
    return speaker.get_right() + RIGHT * 0.06


def sound_waves(origin, color=TEAL, n=3, max_r=0.78, angle_span=1.0):
    """Crisp concentric TEAL sound-wave arcs radiating right from origin."""
    o = np.array(origin, dtype=float)
    arcs = VGroup()
    for i in range(n):
        r = 0.24 + i * (max_r - 0.24) / max(1, n - 1)
        a = Arc(radius=r, start_angle=-angle_span / 2, angle=angle_span, arc_center=o, color=color, stroke_width=5)
        a.layout_ok = True
        arcs.add(a)
    return arcs


def build_puck(radius=0.38, tag="subject", color=GRAY, tag_size=24):
    """Simple geometric puck marker with clean label below."""
    circ = Circle(radius=radius, stroke_color=TEXT, stroke_width=4, fill_color=color, fill_opacity=0.55)
    inner = Circle(radius=radius * 0.44, stroke_color=TEXT, stroke_width=2.2, fill_color=TEXT, fill_opacity=0.28).move_to(circ)
    g = VGroup(circ, inner)
    if tag:
        lab = T(tag, size=tag_size, color=TEXT).next_to(circ, DOWN, buff=0.14)
        lab.layout_ok = True
        g.add(lab)
        g.label = lab
    g.body = VGroup(circ, inner)
    return g


def seeded_path(center, rx, ry, n=8, seed=7):
    """Deterministic smooth wandering waypoints inside an ellipse."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    pts = []
    for _ in range(n):
        ang = rng.uniform(0, TAU)
        rad = rng.uniform(0.28, 0.90)
        pts.append(c + np.array([rx * rad * np.cos(ang), ry * rad * np.sin(ang), 0.0]))
    return pts


def pct_axes(x0, x1, y0, y1, title="", teal_during=True, label_before="Before", label_during="During",
             title_buff=0.72, ylabel_shift=0.0):
    """Schematic 0-100 Freezing % bar-plot frame with TEAL-shaded During column."""
    axes = VGroup(
        Line([x0, y0, 0], [x1, y0, 0], color=TEXT, stroke_width=3.8),
        Line([x0, y0, 0], [x0, y1, 0], color=TEXT, stroke_width=3.8),
    )
    t0 = Line([x0 - 0.12, y0, 0], [x0, y0, 0], color=TEXT, stroke_width=3.2)
    t100 = Line([x0 - 0.12, y1, 0], [x0, y1, 0], color=TEXT, stroke_width=3.2)
    l0 = M("0", size=22, color=TEXT).next_to(t0, LEFT, buff=0.10)
    l100 = M("100", size=22, color=TEXT).next_to(t100, LEFT, buff=0.10)
    yl = T("Freezing %", size=23, color=TEXT).next_to([x0, y1, 0], UP, buff=0.16)
    yl.align_to([x0 - 0.05 + ylabel_shift, 0, 0], LEFT)
    w = x1 - x0
    col_w = w * 0.44
    cx_b = x0 + w * 0.27
    cx_d = x0 + w * 0.73
    g = VGroup(axes, t0, t100, l0, l100, yl)
    if teal_during:
        shade = Rectangle(
            width=col_w, height=y1 - y0,
            fill_color=TEAL, fill_opacity=0.22, stroke_width=0,
        ).move_to([cx_d, (y0 + y1) / 2, 0])
        shade.set_z_index(-2)
        g.add(shade)
        g.shade = shade
    lb = T(label_before, size=24, color=TEXT).move_to([cx_b, y0 - 0.34, 0])
    ld = T(label_during, size=24, color=TEAL if teal_during else TEXT).move_to([cx_d, y0 - 0.34, 0])
    g.add(lb, ld)
    if title:
        ttl = T(title, size=28, color=TEXT, weight=BOLD).move_to([(x0 + x1) / 2, y1 + title_buff, 0])
        g.add(ttl)
        g.title = ttl
    g.x0, g.x1, g.y0, g.y1 = x0, x1, y0, y1
    g.cx_b, g.cx_d, g.bar_w = cx_b, cx_d, col_w * 0.68
    g.val_y = lambda p: y0 + (p / 100.0) * (y1 - y0)
    g.label_before, g.label_during, g.ylabel = lb, ld, yl
    return g


def live_bar(ax, cx, tracker, color=BLUE):
    """Vertical bar grounded at ax.y0 whose top tracks tracker (0..100)."""
    def mk():
        v = float(np.clip(tracker.get_value(), 0.2, 100.0))
        h = (v / 100.0) * (ax.y1 - ax.y0)
        return Rectangle(
            width=ax.bar_w, height=h,
            fill_color=color, fill_opacity=0.92,
            stroke_color=color, stroke_width=2,
        ).move_to([cx, ax.y0 + h / 2, 0])
    return always_redraw(mk)


def live_bar_label(ax, cx, tracker, color=TEXT, size=24):
    """Numeric percent label riding cleanly above a live bar's top."""
    return always_redraw(lambda: M(f"{tracker.get_value():.0f}%", size=size, color=color).move_to(
        [cx, ax.val_y(float(np.clip(tracker.get_value(), 0.2, 100.0))) + 0.26, 0]
    ))


def v_bracket(x, y_low, y_high, color=WHITE, tick=0.14):
    """Crisp vertical bracket spanning [y_low, y_high] at x."""
    g = VGroup(
        Line([x, y_low, 0], [x, y_high, 0], color=color, stroke_width=4.5),
        Line([x - tick, y_low, 0], [x + tick * 0.3, y_low, 0], color=color, stroke_width=4.5),
        Line([x - tick, y_high, 0], [x + tick * 0.3, y_high, 0], color=color, stroke_width=4.5),
    )
    g.layout_ok = True
    return g


def training_strip(center, width=3.5, paired=True):
    """Small schematic training strip showing 3 tone (TEAL) and shock (AMBER) events."""
    c = np.array(center, dtype=float)
    line = Line(c + LEFT * width / 2, c + RIGHT * width / 2, color=GRAY, stroke_width=3.5)
    marks = VGroup()
    if paired:
        xs = np.linspace(c[0] - width * 0.34, c[0] + width * 0.34, 3)
        for x in xs:
            tone = Rectangle(width=0.42, height=0.20, fill_color=TEAL, fill_opacity=0.95, stroke_width=0).move_to([x, c[1] + 0.16, 0])
            shock = Rectangle(width=0.18, height=0.20, fill_color=AMBER, fill_opacity=0.95, stroke_width=0).move_to([x + 0.12, c[1] - 0.16, 0])
            marks.add(tone, shock)
    else:
        xs = np.linspace(c[0] - width * 0.4, c[0] + width * 0.4, 6)
        for i, x in enumerate(xs):
            if i % 2 == 0:
                marks.add(Rectangle(width=0.38, height=0.20, fill_color=TEAL, fill_opacity=0.95, stroke_width=0).move_to([x, c[1] + 0.16, 0]))
            else:
                marks.add(Rectangle(width=0.18, height=0.20, fill_color=AMBER, fill_opacity=0.95, stroke_width=0).move_to([x, c[1] - 0.16, 0]))
    return VGroup(line, marks)


def build_two_panel_predict():
    """Shared Subject A (10% -> 60%) and Subject B (60% -> 70%) panels for s07, s08, s09."""
    ax_a = pct_axes(-5.05, -1.05, -1.55, 1.05, title="Subject A", label_before="Before", label_during="During",
                    title_buff=0.72, ylabel_shift=0.05)
    ax_b = pct_axes(1.05, 5.05, -1.55, 1.05, title="Subject B", label_before="Before", label_during="During",
                    title_buff=0.72, ylabel_shift=0.05)
    return ax_a, ax_b


def static_bar(ax, cx, pct, color=BLUE):
    h = (pct / 100.0) * (ax.y1 - ax.y0)
    return Rectangle(
        width=ax.bar_w, height=h,
        fill_color=color, fill_opacity=0.92,
        stroke_color=color, stroke_width=2,
    ).move_to([cx, ax.y0 + h / 2, 0])


# ------------------------------------------------------------------ scenes
class S00G7Hook(SpokenScene):
    def construct(self):
        chamber = build_chamber(center=(0.0, -0.35, 0.0), w=8.6, h=4.6)
        stag = scope_tag("schematic")
        pts = seeded_path((0.0, -0.35, 0.0), 3.1, 1.35, n=6, seed=11)
        trail = DashedVMobject(VMobject(stroke_color=GRAY, stroke_width=3).set_points_smoothly(pts), num_dashes=30)
        puck = build_puck(radius=0.42, tag="subject", color=GRAY, tag_size=26)
        spline = VMobject().set_points_smoothly(pts)
        t_pos = ValueTracker(0.0)
        puck_live = always_redraw(lambda: puck.copy().move_to(spline.point_from_proportion(t_pos.get_value() % 1.0)))
        self.add(chamber, trail, puck_live, stag)

        q1 = chip("senses?", color=TEXT, size=30, fill_opacity=0.18).move_to([-2.9, 2.55, 0])
        q2 = chip("prefers?", color=TEXT, size=30, fill_opacity=0.18).move_to([0.0, 2.55, 0])
        q3 = chip("remembers?", color=TEXT, size=30, fill_opacity=0.18).move_to([2.9, 2.55, 0])

        self.play(t_pos.animate.set_value(0.18), run_time=max(0.3, self.t_of("senses") - self.elapsed() - 0.15), rate_func=linear)
        self.at("senses")
        self.play(FadeIn(q1, shift=DOWN * 0.12), t_pos.animate.set_value(0.32), run_time=0.65)
        self.at("prefers")
        self.play(FadeIn(q2, shift=DOWN * 0.12), t_pos.animate.set_value(0.50), run_time=0.65)
        self.at("remembers")
        self.play(FadeIn(q3, shift=DOWN * 0.12), t_pos.animate.set_value(0.68), run_time=0.65)
        self.play(t_pos.animate.set_value(0.84), run_time=max(0.3, self.t_of("study these hidden") - self.elapsed() - 0.15), rate_func=linear)

        self.at("study these hidden")
        q_merged = chip("?", color=TEXT, size=36, pad=0.22, fill_opacity=0.28)
        target_pt = spline.point_from_proportion(0.95) + RIGHT * 0.95 + UP * 0.45
        q_merged.move_to([np.clip(target_pt[0], -3.2, 3.2), np.clip(target_pt[1], -1.6, 1.25), 0])
        self.play(
            FadeOut(q1), FadeOut(q2), FadeOut(q3),
            FadeIn(q_merged, scale=0.6),
            t_pos.animate.set_value(0.95),
            run_time=0.75,
            rate_func=smooth,
        )
        self.play(t_pos.animate.set_value(1.0), run_time=max(0.3, self.narration_s - self.elapsed()), rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Animal Behavioral Assays, From Test Track to Controls"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        # Large schematic test track
        road_y = -0.35
        road = Rectangle(width=11.0, height=0.22, fill_color=GRAY, fill_opacity=0.55, stroke_color=GRAY, stroke_width=2).move_to([0.0, road_y - 0.11, 0])
        dashes = DashedLine([-5.2, road_y - 0.11, 0], [5.2, road_y - 0.11, 0], color=TEXT, stroke_width=2.5, dash_length=0.32)
        car_x = ValueTracker(-4.2)
        car_body = RoundedRectangle(corner_radius=0.14, width=1.9, height=0.92, color=TEXT, stroke_width=4, fill_color=GRAY, fill_opacity=0.55)
        w1 = Circle(radius=0.20, color=TEXT, stroke_width=3, fill_color=BG, fill_opacity=1.0).move_to(car_body.get_bottom() + LEFT * 0.52)
        w2 = Circle(radius=0.20, color=TEXT, stroke_width=3, fill_color=BG, fill_opacity=1.0).move_to(car_body.get_bottom() + RIGHT * 0.52)
        car_lab = T("car", size=28, color=TEXT, weight=BOLD).move_to(car_body)
        car = VGroup(car_body, w1, w2, car_lab).move_to([car_x.get_value(), road_y + 0.56, 0])
        car_live = always_redraw(lambda: car.copy().move_to([car_x.get_value(), road_y + 0.56, 0]))

        # Stop lamp + schematic stopwatch (no numbers) + BLUE bar
        lamp_pole = Line([4.45, road_y, 0], [4.45, road_y + 1.75, 0], color=GRAY, stroke_width=5)
        lamp = Circle(radius=0.34, color=GRAY, stroke_width=4.5, fill_color=SLATE_FILL, fill_opacity=0.95).move_to([4.45, road_y + 2.08, 0])
        sw_center = np.array([2.2, 2.35, 0])
        sw_ring = Circle(radius=0.52, color=GRAY, stroke_width=4.5, fill_color=SLATE_FILL, fill_opacity=0.9).move_to(sw_center)
        sw_top = Line(sw_center + UP * 0.52, sw_center + UP * 0.72, color=GRAY, stroke_width=6)
        sw_t = ValueTracker(0.0)
        sw_hand = always_redraw(lambda: Line(
            sw_center,
            sw_center + 0.40 * np.array([np.sin(sw_t.get_value() * TAU * 0.55), np.cos(sw_t.get_value() * TAU * 0.55), 0]),
            color=TEXT, stroke_width=4.5,
        ))
        bar_bg = Rectangle(width=4.2, height=0.44, color=GRAY, stroke_width=3, fill_color=SLATE_FILL, fill_opacity=0.8).move_to([0.0, -1.75, 0])
        bar_fill = always_redraw(lambda: Rectangle(
            width=max(0.04, 4.14 * np.clip(sw_t.get_value(), 0.0, 1.0)),
            height=0.36, fill_color=BLUE, fill_opacity=0.92, stroke_width=0,
        ).align_to(bar_bg.get_left() + RIGHT * 0.03, LEFT).set_y(bar_bg.get_y()))
        track_grp = VGroup(road, dashes, lamp_pole, lamp, sw_ring, sw_top, bar_bg)

        self.play(FadeIn(track_grp), FadeIn(car_live), FadeIn(sw_hand), FadeIn(bar_fill), run_time=0.6)
        self.play(car_x.animate.set_value(-0.4), run_time=max(0.5, self.t_of("signal a stop") - self.elapsed() - 0.18), rate_func=linear)

        self.at("signal a stop")
        lamp_on = lamp.copy().set_fill(TEAL, opacity=0.95).set_stroke(TEAL, width=5.5)
        self.play(
            Transform(lamp, lamp_on),
            car_x.animate.set_value(2.75),
            sw_t.animate.set_value(0.82),
            run_time=max(0.6, self.t_of("time it") - self.elapsed() + 0.25),
            rate_func=rush_from,
        )

        self.at("likewise")
        chamber = build_chamber(center=(0.6, 0.35, 0.0), w=7.2, h=3.6, show_speaker=True)
        puck_x = ValueTracker(0.15)
        puck = build_puck(radius=0.38, tag="mouse or rat", color=GRAY, tag_size=24)
        puck_live = always_redraw(lambda: puck.copy().move_to([puck_x.get_value(), 0.15, 0]))
        # Freeze live track elements into static copies so everything crossfades cleanly with no morph glitch
        car_static = car.copy().move_to([car_x.get_value(), road_y + 0.56, 0])
        sw_hand_static = Line(
            sw_center,
            sw_center + 0.40 * np.array([np.sin(sw_t.get_value() * TAU * 0.55), np.cos(sw_t.get_value() * TAU * 0.55), 0]),
            color=TEXT, stroke_width=4.5,
        )
        bar_fill_static = Rectangle(
            width=max(0.04, 4.14 * np.clip(sw_t.get_value(), 0.0, 1.0)),
            height=0.36, fill_color=BLUE, fill_opacity=0.92, stroke_width=0,
        ).align_to(bar_bg.get_left() + RIGHT * 0.03, LEFT).set_y(bar_bg.get_y())
        self.remove(car_live, sw_hand, bar_fill)
        old_track = VGroup(track_grp, car_static, sw_hand_static, bar_fill_static)
        self.add(old_track)
        self.play(FadeOut(old_track), FadeIn(chamber), FadeIn(puck_live), run_time=0.65, rate_func=smooth)
        self.play(puck_x.animate.set_value(0.95), run_time=max(0.3, self.t_of("controlled cue") - self.elapsed() - 0.15), rate_func=linear)

        # Cue + puck still + BLUE duration bar labeled 'measured action'
        bar_t = ValueTracker(0.0)
        act_bg = Rectangle(width=4.6, height=0.42, color=GRAY, stroke_width=2.8, fill_color=SLATE_FILL, fill_opacity=0.8).move_to([1.25, -2.35, 0])
        act_lab = T("measured action", size=24, color=TEXT).next_to(act_bg, LEFT, buff=0.26)
        act_fill = always_redraw(lambda: Rectangle(
            width=max(0.04, 4.54 * np.clip(bar_t.get_value(), 0.0, 1.0)),
            height=0.34, fill_color=BLUE, fill_opacity=0.92, stroke_width=0,
        ).align_to(act_bg.get_left() + RIGHT * 0.03, LEFT).set_y(act_bg.get_y()))

        self.at("controlled cue")
        cue_ring = Circle(radius=0.42, color=TEAL, stroke_width=5).move_to(chamber.speaker.get_center())
        cue_ring.layout_ok = True
        self.add(cue_ring)
        self.play(
            cue_ring.animate.scale(2.6).set_opacity(0.0),
            puck_x.animate.set_value(1.45),
            run_time=0.7,
        )
        self.remove(cue_ring)

        self.at("measure one clear")
        self.add(act_bg, act_lab, act_fill)
        self.play(bar_t.animate.set_value(0.72), run_time=0.95, rate_func=linear)

        self.at("each trial")
        self.remove(act_bg, act_lab, act_fill)
        trial_lengths = [0.72, 0.85, 0.78]
        max_tw = 3.2
        row = VGroup()
        for idx, frac in enumerate(trial_lengths):
            b = Rectangle(
                width=max_tw * frac, height=0.30,
                fill_color=BLUE, fill_opacity=0.92, stroke_color=BLUE, stroke_width=1.5,
            )
            lbl = T(f"trial {idx + 1}", size=22, color=TEXT)
            item = VGroup(lbl, b)
            b.next_to(lbl, RIGHT, buff=0.22)
            row.add(item)
        row.arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to([0.6, -2.42, 0])
        self.play(FadeIn(row[0]), run_time=0.25)
        for idx in (1, 2):
            waves = sound_waves(speaker_mouth(chamber.speaker), color=TEAL, n=2, max_r=0.58)
            self.play(FadeIn(waves), GrowFromEdge(row[idx], LEFT), run_time=0.38)
            self.play(FadeOut(waves), run_time=0.18)
        self.finish()


class S03HsSetup(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = scope_tag("schematic")
        chamber = build_chamber(center=(0.6, 0.20, 0.0), w=6.8, h=3.8, show_speaker=True)
        puck_x = ValueTracker(0.25)
        puck = build_puck(radius=0.36, tag="subject", color=GRAY, tag_size=24)
        puck_live = always_redraw(lambda: puck.copy().move_to([puck_x.get_value(), -0.05, 0]))

        # Outside wavy disturbance lines (oscillating gently until damped)
        noise_phase = ValueTracker(0.0)
        noise_op = ValueTracker(0.92)
        def mk_noise():
            ph = noise_phase.get_value()
            op = noise_op.get_value()
            g = VGroup()
            for side, base_x in ((-1, chamber.walls.get_left()[0] - 0.50), (1, chamber.walls.get_right()[0] + 0.50)):
                for i in range(2):
                    w = FunctionGraph(
                        lambda t, p=ph + i * 1.4: 0.12 * np.sin(5.2 * t + p),
                        x_range=[-1.1, 1.1], color=GRAY, stroke_width=4, stroke_opacity=op,
                    ).rotate(PI / 2).move_to([base_x + side * i * 0.32, 0.20, 0])
                    g.add(w)
            return g
        noise_live = always_redraw(mk_noise)
        self.add(badge, stag, chamber, puck_live, noise_live)

        self.at("high school level")
        badge_hop(self, badge, 1)

        self.play(
            noise_phase.animate.set_value(TAU * 0.9),
            puck_x.animate.set_value(0.85),
            run_time=max(0.4, self.t_of("keep the chamber") - self.elapsed() - 0.15),
            rate_func=linear,
        )

        self.at("keep the chamber")
        self.play(chamber.walls.animate.set_stroke(TEXT, width=7), noise_phase.animate.set_value(TAU * 1.4), run_time=0.45)
        self.play(chamber.walls.animate.set_stroke(GRAY, width=5.5), noise_phase.animate.set_value(TAU * 1.9), run_time=0.45)

        self.at("outside noise")
        self.play(
            noise_op.animate.set_value(0.22),
            noise_phase.animate.set_value(TAU * 2.5),
            puck_x.animate.set_value(0.45),
            run_time=0.9,
        )
        self.play(
            noise_phase.animate.set_value(TAU * 3.0),
            puck_x.animate.set_value(1.05),
            run_time=max(0.3, self.t_of("one controlled cue") - self.elapsed() - 0.15),
            rate_func=linear,
        )

        self.at("one controlled cue")
        waves = sound_waves(speaker_mouth(chamber.speaker), color=TEAL, n=3, max_r=0.72)
        self.play(FadeIn(waves), puck_x.animate.set_value(1.75), run_time=0.9, rate_func=rush_from)

        self.at("define one clear")
        defn = boxed_label("Action = still, except breathing", color=TEXT, size=24, fill_opacity=0.18)
        defn.move_to([0.6, 2.62, 0])
        self.play(FadeIn(defn, shift=DOWN * 0.1), run_time=0.55)

        self.at("observers score it")
        obs1_t = ValueTracker(0.0)
        obs2_t = ValueTracker(0.0)
        b1_bg = Rectangle(width=4.2, height=0.36, color=GRAY, stroke_width=2.5, fill_color=SLATE_FILL, fill_opacity=0.8).move_to([1.25, -2.35, 0])
        b2_bg = Rectangle(width=4.2, height=0.36, color=GRAY, stroke_width=2.5, fill_color=SLATE_FILL, fill_opacity=0.8).move_to([1.25, -2.92, 0])
        l1 = T("observer 1", size=24, color=TEXT).next_to(b1_bg, LEFT, buff=0.22)
        l2 = T("observer 2", size=24, color=TEXT).next_to(b2_bg, LEFT, buff=0.22)
        f1 = always_redraw(lambda: Rectangle(
            width=max(0.04, 4.14 * np.clip(obs1_t.get_value(), 0.0, 1.0)),
            height=0.28, fill_color=BLUE, fill_opacity=0.92, stroke_width=0,
        ).align_to(b1_bg.get_left() + RIGHT * 0.03, LEFT).set_y(b1_bg.get_y()))
        f2 = always_redraw(lambda: Rectangle(
            width=max(0.04, 4.14 * np.clip(obs2_t.get_value(), 0.0, 1.0)),
            height=0.28, fill_color=BLUE, fill_opacity=0.92, stroke_width=0,
        ).align_to(b2_bg.get_left() + RIGHT * 0.03, LEFT).set_y(b2_bg.get_y()))
        self.add(b1_bg, b2_bg, l1, l2, f1, f2)
        self.play(
            obs1_t.animate.set_value(0.84),
            obs2_t.animate.set_value(0.80),
            run_time=max(0.6, self.t_of("consistently") - self.elapsed() + 0.45),
            rate_func=linear,
        )
        self.finish()


class S04HsConditioning(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        chamber = build_chamber(center=(0.6, 0.45, 0.0), w=6.8, h=3.6, show_speaker=True, show_floor_bars=True)
        puck_x = ValueTracker(0.0)
        puck_y = ValueTracker(-0.20)
        puck = build_puck(radius=0.36, tag="subject", color=GRAY, tag_size=24)
        puck_live = always_redraw(lambda: puck.copy().move_to([puck_x.get_value(), puck_y.get_value(), 0]))
        self.add(badge, stag, chamber, puck_live)

        self.play(puck_x.animate.set_value(0.85), run_time=max(0.4, self.t_of("brief foot shock") - self.elapsed() - 0.15), rate_func=linear)

        self.at("brief foot shock")
        # Placed cleanly BELOW the chamber bottom wall so no line runs through the text
        shock_lbl = T("shock", size=24, color=AMBER, weight=BOLD).next_to(chamber.walls, DOWN, buff=0.16)
        self.play(
            chamber.floor_bars.animate.set_color(AMBER),
            FadeIn(shock_lbl),
            puck_y.animate.set_value(0.28),
            run_time=0.28,
        )
        self.play(puck_y.animate.set_value(-0.20), run_time=0.25)

        self.at("unlearned reaction")
        unlearned = boxed_label("Unlearned reaction", color=TEXT, size=24, fill_opacity=0.18).move_to([0.6, 2.72, 0])
        self.play(FadeIn(unlearned), chamber.floor_bars.animate.set_color(GRAY), FadeOut(shock_lbl), run_time=0.45)

        self.at("pairing it repeatedly")
        self.play(FadeOut(unlearned), run_time=0.25)
        tl_line = Line([-3.0, -2.25, 0], [4.2, -2.25, 0], color=GRAY, stroke_width=4)
        tl_lbl = T("Pair", size=26, color=TEXT, weight=BOLD).next_to(tl_line, LEFT, buff=0.3)
        self.play(FadeIn(tl_line), FadeIn(tl_lbl), run_time=0.35)
        trial_xs = [-1.6, 0.6, 2.8]
        pair_marks = VGroup()
        for tx in trial_xs:
            waves = sound_waves(speaker_mouth(chamber.speaker), color=TEAL, n=2, max_r=0.72)
            tone_m = Rectangle(width=0.95, height=0.28, fill_color=TEAL, fill_opacity=0.95, stroke_width=0).move_to([tx, -2.00, 0])
            shock_m = Rectangle(width=0.40, height=0.28, fill_color=AMBER, fill_opacity=0.95, stroke_width=0).move_to([tx + 0.27, -2.50, 0])
            pair_marks.add(tone_m, shock_m)
            self.play(
                FadeIn(waves),
                chamber.floor_bars.animate.set_color(AMBER),
                FadeIn(tone_m),
                FadeIn(shock_m),
                run_time=0.45,
            )
            self.play(FadeOut(waves), chamber.floor_bars.animate.set_color(GRAY), run_time=0.30)
        legend_pair = VGroup(
            VGroup(Square(side_length=0.22, fill_color=TEAL, fill_opacity=0.95, stroke_width=0), T("tone", size=22, color=TEAL)).arrange(RIGHT, buff=0.1),
            VGroup(Square(side_length=0.22, fill_color=AMBER, fill_opacity=0.95, stroke_width=0), T("shock", size=22, color=AMBER)).arrange(RIGHT, buff=0.1),
        ).arrange(RIGHT, buff=0.45).move_to([0.6, -3.08, 0])
        self.play(FadeIn(legend_pair), puck_x.animate.set_value(0.25), run_time=0.45)

        self.at("the tone plays alone")
        test_lbl = T("Test: tone alone", size=26, color=TEAL, weight=BOLD).move_to([0.6, -1.92, 0])
        test_waves = sound_waves(speaker_mouth(chamber.speaker), color=TEAL, n=3, max_r=0.80)
        self.play(
            FadeOut(pair_marks),
            FadeOut(legend_pair),
            FadeOut(tl_line),
            FadeOut(tl_lbl),
            FadeIn(test_lbl),
            FadeIn(test_waves),
            puck_x.animate.set_value(1.15),
            run_time=0.75,
        )
        # Keep the tone cue visibly pulsing as the narrator explains shock cannot trigger response
        self.play(test_waves.animate.scale(1.12), run_time=0.75, rate_func=there_and_back)
        self.play(puck_x.animate.set_value(1.65), run_time=max(0.3, self.t_of("time freezing") - self.elapsed() - 0.15), rate_func=linear)

        self.at("time freezing")
        fr_t = ValueTracker(0.0)
        fr_bg = Rectangle(width=4.8, height=0.40, color=GRAY, stroke_width=2.8, fill_color=SLATE_FILL, fill_opacity=0.8).move_to([1.2, -2.65, 0])
        fr_lab = T("freezing", size=26, color=BLUE, weight=BOLD).next_to(fr_bg, LEFT, buff=0.26)
        fr_fill = always_redraw(lambda: Rectangle(
            width=max(0.04, 4.74 * np.clip(fr_t.get_value(), 0.0, 1.0)),
            height=0.32, fill_color=BLUE, fill_opacity=0.92, stroke_width=0,
        ).align_to(fr_bg.get_left() + RIGHT * 0.03, LEFT).set_y(fr_bg.get_y()))
        self.add(fr_bg, fr_lab, fr_fill)
        # Freeze while bar grows, then glide puck smoothly while bar pauses completely, then freeze again
        self.play(fr_t.animate.set_value(0.38), run_time=1.20, rate_func=linear)
        self.play(puck_x.animate.set_value(2.35), run_time=1.00, rate_func=linear)
        self.play(fr_t.animate.set_value(0.80), run_time=1.30, rate_func=linear)
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        mini_chamber = build_chamber(center=(0.6, 0.35, 0.0), w=6.8, h=3.6, show_speaker=True)
        self.add(badge, stag, mini_chamber)
        target_chamber = build_chamber(center=(-4.85, -0.35, 0.0), w=2.0, h=1.65, show_speaker=True)
        self.play(Transform(mini_chamber, target_chamber), run_time=0.7)

        # 1. Pharmacologist: vial + filament probe
        vial_body = RoundedRectangle(corner_radius=0.10, width=0.76, height=1.22, color=TEXT, stroke_width=3.5, fill_color=SLATE_FILL, fill_opacity=0.95)
        vial_cap = Rectangle(width=0.58, height=0.26, color=TEXT, stroke_width=3.2, fill_color=GRAY, fill_opacity=0.65).next_to(vial_body, UP, buff=0.0)
        probe_handle = Rectangle(width=0.18, height=1.26, color=TEXT, stroke_width=3, fill_color=GRAY, fill_opacity=0.55).next_to(vial_body, RIGHT, buff=0.40)
        probe_tip = Line(probe_handle.get_top(), probe_handle.get_top() + UR * 0.68, color=TEXT, stroke_width=3)
        obj1_ico = VGroup(vial_body, vial_cap, probe_handle, probe_tip)
        obj1_lbl = T("pharmacologist", size=26, color=TEXT).next_to(obj1_ico, DOWN, buff=0.34)
        obj1 = VGroup(obj1_ico, obj1_lbl).move_to([-1.65, -0.3, 0])

        # 2. Sensory biologist: two-spout bottle rack
        b1 = RoundedRectangle(corner_radius=0.10, width=0.64, height=1.18, color=TEXT, stroke_width=3.5, fill_color=SLATE_FILL, fill_opacity=0.95)
        b2 = b1.copy().next_to(b1, RIGHT, buff=0.34)
        s1 = Line(b1.get_bottom(), b1.get_bottom() + DOWN * 0.36 + RIGHT * 0.16, color=TEAL, stroke_width=4.5)
        s2 = Line(b2.get_bottom(), b2.get_bottom() + DOWN * 0.36 + LEFT * 0.16, color=BLUE, stroke_width=4.5)
        rack = Line(b1.get_left() + LEFT * 0.22 + DOWN * 0.12, b2.get_right() + RIGHT * 0.22 + DOWN * 0.12, color=GRAY, stroke_width=5)
        obj2_ico = VGroup(b1, b2, s1, s2, rack)
        obj2_lbl = T("sensory biologist", size=26, color=TEXT).next_to(obj2_ico, DOWN, buff=0.38)
        obj2 = VGroup(obj2_ico, obj2_lbl).move_to([1.65, -0.3, 0])

        # 3. Neuroscientist: branching circuit icon + tiny speaker with TEAL waves
        n0 = Dot([0, 0, 0], radius=0.18, color=TEXT)
        n1 = Dot([0.96, 0.56, 0], radius=0.18, color=TEAL)
        n2 = Dot([0.96, -0.56, 0], radius=0.18, color=BLUE)
        edges = VGroup(Line(n0.get_center(), n1.get_center(), color=GRAY, stroke_width=4.5),
                       Line(n0.get_center(), n2.get_center(), color=GRAY, stroke_width=4.5))
        sp = build_speaker(scale=0.72, color=GRAY).next_to(n0, LEFT, buff=0.46)
        wv = sound_waves(speaker_mouth(sp), color=TEAL, n=2, max_r=0.38)
        obj3_ico = VGroup(edges, n0, n1, n2, sp, wv)
        obj3_lbl = T("neuroscientist", size=26, color=TEXT).next_to(obj3_ico, DOWN, buff=0.42)
        obj3 = VGroup(obj3_ico, obj3_lbl).move_to([4.85, -0.3, 0])

        arr1 = Arrow(mini_chamber.get_right() + RIGHT * 0.12, obj1.get_left() + LEFT * 0.16, color=GRAY, stroke_width=3.5, buff=0)
        self.at("pharmacologists")
        self.play(FadeIn(arr1), FadeIn(obj1, scale=0.88), run_time=0.55)
        self.play(obj1.animate.scale(1.08), run_time=0.14)
        self.play(obj1.animate.scale(1 / 1.08), run_time=0.14)

        self.at("sensory biologists")
        self.play(FadeIn(obj2, scale=0.88), run_time=0.55)
        self.play(obj2.animate.scale(1.08), run_time=0.14)
        self.play(obj2.animate.scale(1 / 1.08), run_time=0.14)

        self.at("neuroscientists")
        self.play(FadeIn(obj3, scale=0.88), run_time=0.55)
        self.play(obj3.animate.scale(1.08), run_time=0.14)
        self.play(obj3.animate.scale(1 / 1.08), run_time=0.14)
        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        mini_chamber = build_chamber(center=(-4.85, -0.35, 0.0), w=2.0, h=1.65, show_speaker=True)
        # Shifted left so the bracket and 'rise = during − before' stay cleanly inside frame
        ax = pct_axes(-2.5, 2.7, -1.85, 1.75, title="", label_before="Before tone", label_during="During tone")
        b_tr = ValueTracker(0.2)
        d_tr = ValueTracker(0.2)
        b_bar = live_bar(ax, ax.cx_b, b_tr, color=BLUE)
        d_bar = live_bar(ax, ax.cx_d, d_tr, color=BLUE)
        self.add(badge, stag, mini_chamber, ax, b_bar, d_bar)

        self.at("college level how")
        badge_hop(self, badge, 2)

        self.at("percent freezing")
        strip_bg = Rectangle(width=4.0, height=0.46, color=GRAY, stroke_width=2.8, fill_color=SLATE_FILL, fill_opacity=0.85).move_to([0.2, 2.95, 0])
        frozen_segs = VGroup(
            Rectangle(width=0.80, height=0.40, fill_color=BLUE, fill_opacity=0.92, stroke_width=0).move_to([-1.1, 2.95, 0]),
            Rectangle(width=1.00, height=0.40, fill_color=BLUE, fill_opacity=0.92, stroke_width=0).move_to([0.35, 2.95, 0]),
            Rectangle(width=0.80, height=0.40, fill_color=BLUE, fill_opacity=0.92, stroke_width=0).move_to([1.60, 2.95, 0]),
        )
        strip_lbl = T("share of time frozen", size=24, color=TEXT).next_to(strip_bg, RIGHT, buff=0.24)
        self.play(FadeIn(strip_bg), FadeIn(frozen_segs), FadeIn(strip_lbl), run_time=0.65)

        self.at("before the tone")
        base_lbl = T("Baseline", size=24, color=TEXT).move_to([ax.cx_b, ax.val_y(20) + 0.30, 0])
        self.play(b_tr.animate.set_value(20.0), FadeIn(base_lbl), FadeOut(mini_chamber), run_time=0.85)

        self.at("during it")
        self.play(
            d_tr.animate.set_value(65.0),
            FadeOut(strip_bg),
            FadeOut(frozen_segs),
            FadeOut(strip_lbl),
            run_time=0.85,
        )

        self.at("tone minus baseline")
        brk = v_bracket(ax.x1 + 0.25, ax.val_y(20), ax.val_y(65), color=WHITE)
        rise_lbl = T("rise = during − before", size=24, color=WHITE).next_to(brk, RIGHT, buff=0.18)
        self.play(Create(brk), FadeIn(rise_lbl), run_time=0.7)

        self.at("high baseline")
        hi_brk = v_bracket(ax.x1 + 0.25, ax.val_y(82), ax.val_y(100), color=WHITE)
        hi_lbl = T("little room", size=24, color=WHITE).next_to(hi_brk, RIGHT, buff=0.18)
        hi_dash = DashedLine(
            [ax.cx_b + ax.bar_w / 2, ax.val_y(82), 0],
            [ax.x1 + 0.25, ax.val_y(82), 0],
            color=WHITE, stroke_width=3.0, dash_length=0.14,
        )
        hi_dash.layout_ok = True
        ceil_dash = DashedLine(
            [ax.x0, ax.val_y(100), 0],
            [ax.x1 + 0.25, ax.val_y(100), 0],
            color=GRAY, stroke_width=2.2, dash_length=0.14,
        )
        ceil_dash.layout_ok = True
        self.play(
            FadeOut(brk),
            FadeOut(rise_lbl),
            FadeOut(base_lbl),
            b_tr.animate.set_value(82.0),
            d_tr.animate.set_value(0.2),
            run_time=0.60,
        )
        self.play(Create(hi_dash), Create(ceil_dash), Create(hi_brk), FadeIn(hi_lbl), run_time=0.45)
        self.wait(0.60)
        # Clear the high-baseline bracket and label BEFORE restoring the bars
        self.play(FadeOut(hi_brk), FadeOut(hi_lbl), FadeOut(hi_dash), FadeOut(ceil_dash), run_time=0.25)
        self.play(
            b_tr.animate.set_value(20.0),
            d_tr.animate.set_value(65.0),
            run_time=0.50,
        )
        base_lbl_back = T("Baseline", size=24, color=TEXT).move_to([ax.cx_b, ax.val_y(20) + 0.30, 0])
        self.play(FadeIn(base_lbl_back), FadeIn(brk), FadeIn(rise_lbl), run_time=0.35)
        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        ex_tag = T("made-up example", size=22, color=GREY).next_to(stag, LEFT, buff=0.45)
        ax_a, ax_b = build_two_panel_predict()
        self.add(badge, stag, ex_tag, ax_a, ax_b)

        a_b, a_d = ValueTracker(0.2), ValueTracker(0.2)
        b_b, b_d = ValueTracker(0.2), ValueTracker(0.2)
        self.add(
            live_bar(ax_a, ax_a.cx_b, a_b),
            live_bar(ax_a, ax_a.cx_d, a_d),
            live_bar(ax_b, ax_b.cx_b, b_b),
            live_bar(ax_b, ax_b.cx_d, b_d),
        )

        self.at("a freezes")
        la_b = live_bar_label(ax_a, ax_a.cx_b, a_b)
        self.add(la_b)
        self.play(a_b.animate.set_value(10.0), run_time=0.75)

        self.at("60 % during")
        la_d = live_bar_label(ax_a, ax_a.cx_d, a_d)
        self.add(la_d)
        self.play(a_d.animate.set_value(60.0), run_time=0.8)

        self.at("b goes from")
        lb_b = live_bar_label(ax_b, ax_b.cx_b, b_b)
        self.add(lb_b)
        self.play(b_b.animate.set_value(60.0), run_time=0.75)

        self.at("70")
        lb_d = live_bar_label(ax_b, ax_b.cx_d, b_d)
        self.add(lb_d)
        self.play(b_d.animate.set_value(70.0), run_time=0.75)

        self.at("which has the bigger rise")
        q = question_card("Which has the bigger rise?", y=-2.78, color=GOLD, size=32)
        self.play(FadeIn(q, shift=UP * 0.1), run_time=0.45)
        self.finish()


class S08Pause(NarratedScene):
    """Exact static 4.5 s hold of Subject A/B panels + question card with quiet bottom progress bar."""
    def construct(self):
        ax_a, ax_b = build_two_panel_predict()
        stag = scope_tag("schematic")
        ex_tag = T("made-up example", size=22, color=GREY).next_to(stag, LEFT, buff=0.45)
        bars = VGroup(
            static_bar(ax_a, ax_a.cx_b, 10),
            static_bar(ax_a, ax_a.cx_d, 60),
            static_bar(ax_b, ax_b.cx_b, 60),
            static_bar(ax_b, ax_b.cx_d, 70),
        )
        nums = VGroup(
            M("10%", size=24, color=TEXT).move_to([ax_a.cx_b, ax_a.val_y(10) + 0.26, 0]),
            M("60%", size=24, color=TEXT).move_to([ax_a.cx_d, ax_a.val_y(60) + 0.26, 0]),
            M("60%", size=24, color=TEXT).move_to([ax_b.cx_b, ax_b.val_y(60) + 0.26, 0]),
            M("70%", size=24, color=TEXT).move_to([ax_b.cx_d, ax_b.val_y(70) + 0.26, 0]),
        )
        q = question_card("Which has the bigger rise?", y=-2.78, color=GOLD, size=32)
        self.add(stag, ex_tag, ax_a, ax_b, bars, nums, q)

        pb_track = Rectangle(width=12.6, height=0.08, fill_color=GRAY, fill_opacity=0.25, stroke_width=0).move_to([0, -3.62, 0])
        prog = ValueTracker(0.0)
        pb_fill = always_redraw(lambda: Rectangle(
            width=max(0.02, 12.6 * np.clip(prog.get_value(), 0.0, 1.0)),
            height=0.08, fill_color=GOLD, fill_opacity=0.85, stroke_width=0,
        ).align_to(pb_track.get_left(), LEFT).set_y(pb_track.get_y()))
        self.add(pb_track, pb_fill)
        self.play(prog.animate.set_value(1.0), run_time=4.5, rate_func=linear)
        self.finish()


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        ex_tag = T("made-up example", size=22, color=GREY).next_to(stag, LEFT, buff=0.45)
        ax_a, ax_b = build_two_panel_predict()
        bar_ab = static_bar(ax_a, ax_a.cx_b, 10)
        bar_ad = static_bar(ax_a, ax_a.cx_d, 60)
        bar_bb = static_bar(ax_b, ax_b.cx_b, 60)
        bar_bd = static_bar(ax_b, ax_b.cx_d, 70)
        nums = VGroup(
            M("10%", size=24, color=TEXT).move_to([ax_a.cx_b, ax_a.val_y(10) + 0.26, 0]),
            M("60%", size=24, color=TEXT).move_to([ax_a.cx_d, ax_a.val_y(60) + 0.26, 0]),
            M("60%", size=24, color=TEXT).move_to([ax_b.cx_b, ax_b.val_y(60) + 0.26, 0]),
            M("70%", size=24, color=TEXT).move_to([ax_b.cx_d, ax_b.val_y(70) + 0.26, 0]),
        )
        self.add(badge, stag, ex_tag, ax_a, ax_b, bar_ab, bar_ad, bar_bb, bar_bd, nums)

        self.at("subject a")
        # Clear 'Freezing %' (top 1.52) and 'Before'/'During' (bot -2.05); nudge 'Subject A' title up slightly so it sits cleanly above the outline
        outline = RoundedRectangle(corner_radius=0.18, width=5.60, height=3.84, color=WHITE, stroke_width=4.5).move_to([-3.28, -0.24, 0])
        outline.layout_ok = True
        self.play(ax_a.title.animate.shift(UP * 0.22), Create(outline), run_time=0.5)

        self.at("already there before")
        dash = DashedLine([ax_b.cx_b, ax_b.val_y(60), 0], [ax_b.x1, ax_b.val_y(60), 0], color=WHITE, stroke_width=3.5, dash_length=0.14)
        self.play(bar_bb.animate.set_stroke(WHITE, width=4), Create(dash), run_time=0.65)

        self.at("for a")
        brk_a = v_bracket(ax_a.x1 + 0.22, ax_a.val_y(10), ax_a.val_y(60), color=WHITE)
        eq_a = M("60 − 10 = ", size=26, color=WHITE)
        ans_a = M("50", size=26, color=WHITE, weight=BOLD)
        top_a = VGroup(eq_a, ans_a).arrange(RIGHT, buff=0.06)
        unit_a = T("percentage points", size=22, color=WHITE)
        VGroup(top_a, unit_a).arrange(DOWN, buff=0.08).move_to([-3.05, -2.65, 0])
        self.play(Create(brk_a), FadeIn(eq_a), run_time=0.55)
        self.at("is 50")
        self.play(FadeIn(ans_a), FadeIn(unit_a), run_time=0.4)

        self.at("for b")
        brk_b = v_bracket(ax_b.x1 + 0.22, ax_b.val_y(60), ax_b.val_y(70), color=WHITE)
        eq_b = M("70 − 60 = ", size=26, color=WHITE)
        ans_b = M("10", size=26, color=WHITE, weight=BOLD)
        top_b = VGroup(eq_b, ans_b).arrange(RIGHT, buff=0.06)
        unit_b = T("percentage points", size=22, color=WHITE)
        VGroup(top_b, unit_b).arrange(DOWN, buff=0.08).move_to([3.05, -2.65, 0])
        self.play(Create(brk_b), FadeIn(eq_b), run_time=0.55)
        self.at("is only")
        self.play(FadeIn(ans_b), FadeIn(unit_b), run_time=0.4)
        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        ax_p = pct_axes(-5.1, -1.1, -1.75, 0.70, title="Paired", label_before="Before", label_during="During",
                        title_buff=0.72, ylabel_shift=0.05)
        strip_p = training_strip([-3.1, 1.95, 0], width=3.4, paired=True)
        p_b, p_d = ValueTracker(15.0), ValueTracker(15.0)
        bar_pb = live_bar(ax_p, ax_p.cx_b, p_b)
        bar_pd = live_bar(ax_p, ax_p.cx_d, p_d)
        self.add(badge, stag, ax_p, strip_p, bar_pb, bar_pd)

        self.at("graduate level what")
        badge_hop(self, badge, 3)

        tag_p_exp = boxed_label("expected", color=GREEN, size=24, fill_opacity=0.18).move_to([-3.1, -2.72, 0])
        tag_p_bad = boxed_label("check training or scoring", color=RED, size=24, fill_opacity=0.18).move_to([-3.1, -2.72, 0])

        self.at("paired subjects")
        self.play(p_d.animate.set_value(65.0), FadeIn(tag_p_exp), run_time=0.75)

        self.at("a flat result")
        self.play(
            p_d.animate.set_value(15.0),
            swap(tag_p_exp, tag_p_bad, run_time=0.5),
            run_time=0.65,
        )
        self.wait(0.85)
        tag_p_exp2 = boxed_label("expected", color=GREEN, size=24, fill_opacity=0.18).move_to([-3.1, -2.72, 0])
        self.play(
            p_d.animate.set_value(65.0),
            swap(tag_p_bad, tag_p_exp2, run_time=0.45),
            run_time=0.55,
        )

        ax_u = pct_axes(1.3, 5.3, -1.75, 0.70, title="Unpaired control", label_before="Before", label_during="During",
                        title_buff=0.72, ylabel_shift=0.05)
        strip_u = training_strip([3.3, 1.95, 0], width=3.4, paired=False)
        u_b, u_d = ValueTracker(15.0), ValueTracker(15.0)
        bar_ub = live_bar(ax_u, ax_u.cx_b, u_b)
        bar_ud = live_bar(ax_u, ax_u.cx_d, u_d)

        self.at("an unpaired control")
        self.play(FadeIn(ax_u), FadeIn(strip_u), run_time=0.6)
        self.add(bar_ub, bar_ud)

        self.at("it should rise less")
        tag_u_exp = boxed_label("expected", color=GREEN, size=24, fill_opacity=0.18).move_to([3.3, -2.72, 0])
        self.play(
            FadeOut(strip_p),
            FadeOut(strip_u),
            u_d.animate.set_value(28.0),
            FadeIn(tag_u_exp),
            run_time=0.65,
        )

        self.at("a similar rise")
        tag_u_bad = boxed_label("jumpiness? link unclear", color=RED, size=24, fill_opacity=0.18).move_to([3.3, -2.72, 0])
        self.play(
            u_d.animate.set_value(65.0),
            swap(tag_u_exp, tag_u_bad, run_time=0.5),
            run_time=0.65,
        )
        self.at("not a learned link")
        tag_u_exp2 = boxed_label("expected", color=GREEN, size=24, fill_opacity=0.18).move_to([3.3, -2.72, 0])
        self.play(
            u_d.animate.set_value(28.0),
            swap(tag_u_bad, tag_u_exp2, run_time=0.45),
            run_time=0.55,
        )
        self.finish()


class S11GradLimit(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        ax = pct_axes(-5.1, -0.8, -1.85, 0.90, title="Paired", label_before="Before", label_during="During",
                      title_buff=0.72, ylabel_shift=0.05)
        p_b, p_d = ValueTracker(0.2), ValueTracker(0.2)
        bar_pb = live_bar(ax, ax.cx_b, p_b)
        bar_pd = live_bar(ax, ax.cx_d, p_d)
        self.add(badge, stag, ax, bar_pb, bar_pd)

        # Animate paired bars growing while the narrator introduces the idea (no dead freeze!)
        self.play(p_b.animate.set_value(15.0), p_d.animate.set_value(65.0), run_time=1.8, rate_func=smooth)
        self.wait(max(0.2, self.t_of("not what it consciously") - self.elapsed() - 0.15))

        self.at("not what it consciously")
        div = Line([0.15, 2.35, 0], [0.15, -2.25, 0], color=GRAY, stroke_width=3.5)
        cloud_main = RoundedRectangle(corner_radius=0.58, width=2.8, height=1.28, color=GRAY, stroke_width=3.5,
                                      fill_color=SLATE_FILL, fill_opacity=0.75).move_to([3.15, 0.50, 0])
        cloud_d1 = Circle(radius=0.18, color=GRAY, stroke_width=3, fill_color=SLATE_FILL, fill_opacity=0.75).move_to([2.35, -0.35, 0])
        cloud_d2 = Circle(radius=0.10, color=GRAY, stroke_width=2.5, fill_color=SLATE_FILL, fill_opacity=0.75).move_to([2.05, -0.68, 0])
        cloud = VGroup(cloud_main, cloud_d1, cloud_d2)
        cloud_lbl = T("Conscious feeling: unknown", size=24, color=TEXT).move_to([3.15, -1.20, 0])
        self.play(Create(div), FadeIn(cloud), FadeIn(cloud_lbl), run_time=0.8)

        self.at("trouble moving")
        move_tag = boxed_label("Movement difficulty?", color=AMBER, size=24, fill_opacity=0.18).move_to([2.75, 2.22, 0])
        self.play(FadeOut(cloud), FadeOut(cloud_lbl), FadeIn(move_tag), run_time=0.55)

        self.at("separate activity test")
        arena = RoundedRectangle(corner_radius=0.14, width=4.1, height=2.25, color=GRAY, stroke_width=4.5,
                                 fill_color=SLATE_FILL, fill_opacity=0.95).move_to([3.15, -0.30, 0])
        arena_lbl = T("Activity test (schematic)", size=22, color=TEXT).next_to(arena, UP, buff=0.14)
        if_lbl = T("If movement is normal", size=24, color=GREEN).next_to(arena, DOWN, buff=0.20)
        pts = seeded_path((3.15, -0.30, 0.0), 1.45, 0.72, n=8, seed=7)
        path_mob = VMobject(stroke_color=GRAY, stroke_width=2.8).set_points_smoothly(pts)
        puck = build_puck(radius=0.24, tag="", color=GRAY)
        t_pos = ValueTracker(0.0)
        puck_live = always_redraw(lambda: puck.copy().move_to(path_mob.point_from_proportion(t_pos.get_value())))
        self.play(FadeIn(arena), FadeIn(arena_lbl), FadeIn(if_lbl), Create(path_mob), run_time=0.6)
        self.add(puck_live)
        self.play(t_pos.animate.set_value(0.92), run_time=max(0.8, self.t_of("less likely") - self.elapsed() + 0.15), rate_func=linear)

        self.at("less likely")
        less_lbl = T("less likely", size=24, color=GREEN, weight=BOLD).next_to(move_tag, RIGHT, buff=0.18)
        self.play(move_tag.animate.set_opacity(0.45), FadeIn(less_lbl), t_pos.animate.set_value(1.0), run_time=0.55)
        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        chamber = build_chamber(center=(0.6, 0.35, 0.0), w=6.8, h=3.6, show_speaker=True)
        self.add(badge, stag, chamber)
        target_chamber = build_chamber(center=(-4.85, -0.35, 0.0), w=2.0, h=1.65, show_speaker=True)
        self.play(Transform(chamber, target_chamber), run_time=0.7)

        # 1. Threat circuits: branching route map
        r0 = Dot([0, 0, 0], radius=0.18, color=TEXT)
        r1 = Dot([1.15, 0.62, 0], radius=0.18, color=AMBER)
        r2 = Dot([1.15, -0.62, 0], radius=0.18, color=BLUE)
        l_br = VGroup(Line(r0.get_center(), r1.get_center(), color=GRAY, stroke_width=5),
                      Line(r0.get_center(), r2.get_center(), color=GRAY, stroke_width=5))
        c1_lbl = T("threat circuits", size=26, color=TEXT).next_to(VGroup(r0, r1, r2), DOWN, buff=0.36)
        c1 = VGroup(l_br, r0, r1, r2, c1_lbl).move_to([-1.6, -0.35, 0])

        # 2. Memory systems: two distinct pathway blocks
        m1 = RoundedRectangle(corner_radius=0.12, width=1.45, height=0.60, color=BLUE, stroke_width=3.5, fill_color=BLUE, fill_opacity=0.28)
        m2 = RoundedRectangle(corner_radius=0.12, width=1.45, height=0.60, color=TEAL, stroke_width=3.5, fill_color=TEAL, fill_opacity=0.28).next_to(m1, DOWN, buff=0.32)
        c2_ico = VGroup(m1, m2)
        c2_lbl = T("memory systems", size=26, color=TEXT).next_to(c2_ico, DOWN, buff=0.32)
        c2 = VGroup(c2_ico, c2_lbl).move_to([1.65, -0.35, 0])

        # 3. Optogenetics: light beam targeting single schematic neuron node
        node = Circle(radius=0.30, color=TEXT, stroke_width=4, fill_color=GRAY, fill_opacity=0.4)
        beam = Polygon(
            node.get_top() + UP * 1.1 + LEFT * 0.36,
            node.get_top() + UP * 1.1 + RIGHT * 0.36,
            node.get_top() + RIGHT * 0.10,
            node.get_top() + LEFT * 0.10,
            color=TEAL, stroke_width=2.5, fill_color=TEAL, fill_opacity=0.55,
        )
        c3_ico = VGroup(beam, node)
        c3_lbl = T("optogenetics", size=26, color=TEXT).next_to(c3_ico, DOWN, buff=0.32)
        c3 = VGroup(c3_ico, c3_lbl).move_to([4.8, -0.35, 0])

        arr = Arrow(chamber.get_right() + RIGHT * 0.14, c1.get_left() + LEFT * 0.16, color=GRAY, stroke_width=3.5, buff=0)
        self.at("threat circuits")
        self.play(FadeIn(arr), FadeIn(c1, scale=0.88), run_time=0.55)
        self.at("memory systems")
        self.play(FadeIn(c2, scale=0.88), run_time=0.55)
        self.at("optogenetics")
        self.play(FadeIn(c3, scale=0.88), run_time=0.55)
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.75,
            y_bottom=-2.75,
            spacing=1.35,
            text_w=7.2,
            hex_h=0.72,
            level_size=22,
            title_size=24,
        )
        chamber = build_chamber(center=(4.45, 0.25, 0.0), w=3.2, h=2.5, show_speaker=True)
        bar = Rectangle(width=2.1, height=0.38, fill_color=BLUE, fill_opacity=0.92, stroke_width=0).move_to([4.45, -1.62, 0])
        bar_lbl = T("freezing", size=24, color=BLUE, weight=BOLD).next_to(bar, DOWN, buff=0.14)
        chk = VGroup(
            Line([0, 0.12, 0], [0.18, -0.09, 0], color=GREEN, stroke_width=5.5),
            Line([0.18, -0.09, 0], [0.50, 0.32, 0], color=GREEN, stroke_width=5.5),
        )
        chk_lbl = T("control", size=26, color=GREEN, weight=BOLD)
        chk_grp = VGroup(chk, chk_lbl).arrange(RIGHT, buff=0.14).move_to([4.45, 2.0, 0])

        self.add(badge)
        self.play(ReplacementTransform(badge, lad), FadeIn(chamber), FadeIn(bar), FadeIn(bar_lbl), FadeIn(chk_grp), run_time=0.7)

        r0 = lad.fill(0, "Measure actions under controlled conditions")
        r1 = lad.fill(1, "Pair cues, then test cue alone")
        r2 = lad.fill(2, "Subtract baseline to measure the rise")
        r3 = lad.fill(3, "Use controls; actions are not feelings")

        self.at("behavioral")
        self.play(FadeIn(r0, shift=RIGHT * 0.12), run_time=0.45)
        self.at("let")
        self.play(FadeIn(r1, shift=RIGHT * 0.12), run_time=0.45)
        self.at("what")
        self.play(FadeIn(r2, shift=RIGHT * 0.12), run_time=0.45)
        self.at("animal")
        self.play(FadeIn(r3, shift=RIGHT * 0.12), run_time=0.45)
        self.finish()


class S14End(EndCard):
    LINE = "Behavioral assays let scientists infer\nwhat an animal senses or remembers from what it does."
