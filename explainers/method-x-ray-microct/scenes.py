# =============================================================================
# PLAN: X-ray Microtomography, From Shadows to Controls (method-x-ray-microct-ladder)
#
# COLOUR MAP (one colour per concept for the entire film):
#   SAGE   = #74A57F  plant stem outer wall & living plant tissue
#   WATER  = #3FB8C0  water, water-filled xylem conduits, underwater cut bar
#   AIR    = #1B1F27  (with crisp #EEF2F6 light rim) air-filled conduits, gas bubbles/embolisms,
#                     insect air tubes, leaf air spaces
#   XRAY   = #E5A93C  amber X-ray beam, flashlight cone, X-ray source
#   SYNCH  = #FFD166  bright gold-amber synchrotron beam (faster/brighter X-rays)
#   CUT    = #E85D4A  coral red cuts, cut-line flashes, cut-made bubbles & rings, gear crack
#   GOLD   = #D4A843  level badge current rung, level name, question card highlight
#   TEXT   = #EEF2F6  primary labels, numbers, detector/slice frames, "already there" rings
#   METAL  = #9AA6B2  muted slate used only on the three small example objects in s05_hs_uses
#
# WORLD PICTURE CARRIED ACROSS SCENES:
#   A schematic upright SAGE plant stem and its X-ray imaging stage (AMBER source at left,
#   rotating stem holder at center, detector / virtual-slice reconstruction window at right).
#   The 10-conduit cross-section layout is identical in s06, s07, s08, s09, and s10.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what computes it):
#   s00_g7_hook       Dashed vertical tube outlines draw down inside the intact stem; coral cut-line
#                     flashes across without cutting; '?' chip marks the puzzle.
#   s02_g7_analogy    Amber flashlight orbits a frosted jar; computed 2D horizontal projections of two
#                     hidden shapes shift and overlap on the far wall; jar becomes the imaging stage
#                     where a spinning stem produces fanning shadows that assemble into a 3D stack.
#   s03_hs_contrast   Parallel X-ray rays compute Beer-Lambert intensity I(y)=exp(-integral mu dx)
#                     through stem walls, 2 water tubes, and 1 air tube onto a live detector curve
#                     as the stem rotates through 90 degrees (separating the dip) and a full turn.
#   s04_hs_reconstruct Computed back-projection lines sweep across angles to resolve a virtual slice,
#                     slices stack into a 3D cutaway, a slow scan arc ticks, then synchrotron mode
#                     runs live rapid movie frames of an air tube squeezing and reopening.
#   s05_hs_uses       3D cutaway shrinks left as three small schematic objects pop in and animate
#                     one per clause: cracked gear, spiral fossil in rock, porous bone cube.
#   s06_col_readout   Badge hops to College; virtual slice opens to show 10 conduits (8 water, 2 air);
#                     water conduits brighten, air conduits ring, side-view flow halts at a bubble.
#   s07_col_predict   Intact stem with fixed scan plane feeds 'Before cut' (2 dark/10); underwater
#                     coral cut below the plane feeds 'After cut' (4 more conduits flip to air, 6/10).
#   s09_col_answer    Equation builds live ('6 - 2 = 4') while corresponding conduit rings highlight
#                     all 6 dark, the 2 original dark, and the 4 coral cut-made dark conduits.
#   s10_grad_controls Badge hops to Graduate; tension arrows stretch a water column that breaks into
#                     a bubble on underwater cut; rehydrated control tests staying empty vs brief
#                     fail-refill flash; low (2+1=3) vs high (2+5=7) tension slices compare side by side.
#   s11_grad_limits   Left card runs a stopwatch across 3 intact scans (2nd & 3rd show '?'); right
#                     card runs live synchrotron air-tube compression plus a moving pressure dial and
#                     gas trace readout.
#   s12_grad_enabled  Three small schematic objects animate one per clause: branching air tubes
#                     squeezing, drought-damaged stem cross-section, leaf cutaway with air spaces.
#   s13_close         Corner badge grows into the full HopLadder at left while the 3D sliced stem
#                     rotates slowly at right; all four rung titles fill on their spoken cues.
# =============================================================================

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# -----------------------------------------------------------------------------
# Concept colours
# -----------------------------------------------------------------------------
SAGE = "#74A57F"
WATER = TEAL        # "#3FB8C0"
AIR_FILL = "#1B1F27"
AIR_RIM = "#EEF2F6"
XRAY = "#E5A93C"
SYNCH = "#FFD166"
CUT = "#E85D4A"
METAL = "#9AA6B2"
STAGE_BG = "#191E28"

# -----------------------------------------------------------------------------
# Exact 10-conduit cross-section layout (normalized inside unit circle)
#   0, 1: always dark (top-left & bottom-right)
#   2..5: switched water -> air by standard underwater cut (s07/s08/s09)
#   6:    also switched in high-tension cut (s10: 2 old + 5 new = 7 dark)
#   7..9: remain water
# -----------------------------------------------------------------------------
_R_OUT = 0.56
_C = 0.56 * np.sqrt(0.5)
CONDUIT_POS = [
    (-_C, _C),     # 0: top-left (always dark)
    (_C, -_C),     # 1: bottom-right (always dark)
    (0.0, _R_OUT), # 2: cut-new #1 (also low-tension new)
    (_R_OUT, 0.0), # 3: cut-new #2
    (-_R_OUT, 0.0),# 4: cut-new #3
    (0.0, -_R_OUT),# 5: cut-new #4
    (_C, _C),      # 6: high-tension #5
    (-_C, -_C),    # 7: water
    (-0.21, 0.0),  # 8: water
    (0.21, 0.0),   # 9: water
]
OLD_DARK = {0, 1}
CUT_NEW = {2, 3, 4, 5}
AFTER_CUT_DARK = OLD_DARK | CUT_NEW
LOW_T_NEW = {2}
HIGH_T_NEW = {2, 3, 4, 5, 6}

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# -----------------------------------------------------------------------------
# Shared helpers
# -----------------------------------------------------------------------------
def level_badge(level_index):
    """Mini hop ladder badge inside x -6.3..-3.6, y 1.7..3.5 (top-left safe zone)."""
    g = VGroup()
    x = -5.92
    half = 0.24
    y_bot = 1.98
    step = 0.40
    top = y_bot + 3 * step + 0.14
    rails = VGroup(
        Line([x - half, y_bot - 0.12, 0], [x - half, top, 0], color=TEXT, stroke_width=3.2),
        Line([x + half, y_bot - 0.12, 0], [x + half, top, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x - half, y_bot + i * step, 0], [x + half, y_bot + i * step, 0],
             color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True
    gold = Line([x - half * 0.85, y_bot + level_index * step, 0],
                [x + half * 0.85, y_bot + level_index * step, 0],
                color=GOLD, stroke_width=4.8)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True
    hx = hex_mascot(0.42)
    hx.layout_ok = True
    hx.move_to([x, y_bot + level_index * step + hx.height / 2 + 0.03, 0])
    lbl = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    lbl.move_to([x + half + 0.18, y_bot + 1.5 * step, 0], aligned_edge=LEFT)
    g.add(rails, rungs, gold, hx, lbl)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = lbl
    g._x = x
    g._y_bot = y_bot
    g._step = step
    g._half = half
    return g


def hop_badge(scene, badge, to_index, run_time=0.6):
    """Hop Hex up one rung, move the gold line, swap the level label cleanly with no overlap."""
    old_lbl = badge.label
    new_y = badge._y_bot + to_index * badge._step
    new_hx_pos = np.array([badge._x, new_y + badge.hex.height / 2 + 0.03, 0])
    new_lbl = T(LEVEL_NAMES[to_index], size=32, color=GOLD, weight=BOLD)
    new_lbl.move_to([badge._x + badge._half + 0.18, badge._y_bot + 1.5 * badge._step, 0], aligned_edge=LEFT)
    badge.remove(old_lbl)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(new_hx_pos),
        badge.gold.animate.move_to([badge._x, new_y, 0]),
        FadeOut(old_lbl, run_time=run_time * 0.45),
        run_time=run_time * 0.55,
        rate_func=smooth,
    )
    badge.add(new_lbl)
    badge.label = new_lbl
    scene.play(FadeIn(new_lbl), run_time=run_time * 0.45, rate_func=smooth)
    scene.play(
        badge.animate.scale(1.08, about_point=badge.get_center()),
        rate_func=there_and_back,
        run_time=0.22,
    )


def make_stem_upright(height=4.2, width=1.45, color=SAGE, tubes=False):
    """Schematic upright plant stem cylinder."""
    body = RoundedRectangle(
        corner_radius=width * 0.22, width=width, height=height,
        stroke_color=color, stroke_width=3.5, fill_color=color, fill_opacity=0.28,
    )
    top_cap = Ellipse(width=width * 0.88, height=width * 0.20, stroke_color=color,
                      stroke_width=2.6, fill_color=color, fill_opacity=0.45)
    top_cap.move_to([0, height / 2 - width * 0.18, 0])
    bot_cap = Arc(
        radius=width * 0.44, start_angle=PI, angle=PI,
        stroke_color=color, stroke_width=2.6,
    ).stretch(0.20, 1).move_to([0, -height / 2 + width * 0.14, 0])
    g = VGroup(body, top_cap, bot_cap)
    g.body = body
    g.top_cap = top_cap
    if tubes:
        t_lines = VGroup()
        for dx in (-0.34, -0.10, 0.14, 0.36):
            ln = DashedLine(
                [dx * width, height / 2 - 0.22, 0],
                [dx * width, -height / 2 + 0.16, 0],
                color=AIR_RIM, stroke_width=2.2, dash_length=0.14,
            ).set_opacity(0.65)
            ln.layout_ok = True
            t_lines.add(ln)
        g.add(t_lines)
        g.tubes = t_lines
    return g


def make_conduit_slice(radius=1.35, dark_set=OLD_DARK, ring_map=None, show_rim=True):
    """Exact 10-conduit circular cross-section slice (SAGE ring, WATER & AIR circles)."""
    outer = Circle(radius=radius, stroke_color=SAGE, stroke_width=5.0,
                   fill_color=SAGE, fill_opacity=0.22)
    inner_wall = Circle(radius=radius * 0.84, stroke_color=SAGE, stroke_width=2.0,
                        fill_color=STAGE_BG, fill_opacity=0.88)
    conduits = VGroup()
    rings = VGroup()
    cr = radius * 0.125
    for idx, (nx, ny) in enumerate(CONDUIT_POS):
        is_dark = idx in dark_set
        pos = np.array([nx * radius * 0.98, ny * radius * 0.98, 0.0])
        c = Circle(
            radius=cr,
            fill_color=AIR_FILL if is_dark else WATER,
            fill_opacity=1.0,
            stroke_color=(AIR_RIM if show_rim else WATER) if is_dark else "#8BE5EB",
            stroke_width=2.8 if is_dark else 1.8,
        ).move_to(pos)
        conduits.add(c)
        if ring_map and idx in ring_map:
            r = Circle(radius=cr * 1.38, stroke_color=ring_map[idx],
                       stroke_width=4.0, fill_opacity=0).move_to(pos)
            rings.add(r)
    g = VGroup(outer, inner_wall, conduits, rings)
    g.outer = outer
    g.conduits = conduits
    g.rings = rings
    g.radius = radius
    return g


def make_xray_source(color=XRAY, label="X-ray source"):
    """Schematic X-ray tube box with nozzle at right."""
    box = RoundedRectangle(corner_radius=0.14, width=1.15, height=1.55,
                           stroke_color=color, stroke_width=3.0,
                           fill_color=STAGE_BG, fill_opacity=0.95)
    nozzle = Polygon(
        box.get_right() + UP * 0.34,
        box.get_right() + RIGHT * 0.28 + UP * 0.16,
        box.get_right() + RIGHT * 0.28 + DOWN * 0.16,
        box.get_right() + DOWN * 0.34,
        stroke_color=color, stroke_width=2.8, fill_color=color, fill_opacity=0.35,
    )
    emitter = Dot(nozzle.get_right() + LEFT * 0.06, radius=0.09, color=color)
    lbl = T(label, size=24, color=color).next_to(box, DOWN, buff=0.18)
    g = VGroup(box, nozzle, emitter, lbl)
    g.nozzle_tip = nozzle.get_right()
    g.box = box
    g.nozzle = nozzle
    g.emitter = emitter
    g.label = lbl
    return g


def make_3d_stem_stack(n_slices=6, radius=0.82, dy=0.34, y_shift=0.0, show_tubes=True):
    """Schematic stacked virtual slices forming a 3D cutaway cylinder."""
    slices = VGroup()
    for k in range(n_slices):
        y = y_shift + (k - (n_slices - 1) / 2) * dy
        el_outer = Ellipse(width=radius * 2.0, height=radius * 0.56,
                           stroke_color=SAGE, stroke_width=3.0,
                           fill_color=SAGE, fill_opacity=0.18 + 0.04 * (k / max(n_slices - 1, 1))).move_to([0, y, 0])
        dots = VGroup()
        for idx, (nx, ny) in enumerate([(-0.42, 0.25), (0.38, -0.22), (0.02, 0.45), (-0.28, -0.35), (0.25, 0.22)]):
            is_dark = idx in (0, 1)
            d = Ellipse(
                width=radius * 0.24, height=radius * 0.08,
                fill_color=AIR_FILL if is_dark else WATER, fill_opacity=0.95,
                stroke_color=AIR_RIM if is_dark else "#8BE5EB",
                stroke_width=1.8 if is_dark else 1.2,
            ).move_to([nx * radius, y + ny * radius * 0.26, 0])
            dots.add(d)
        slices.add(VGroup(el_outer, dots))
    g = VGroup(slices)
    if show_tubes:
        y_bot = y_shift - ((n_slices - 1) / 2) * dy
        y_top = y_shift + ((n_slices - 1) / 2) * dy
        rails = VGroup(
            Line([-radius, y_bot, 0], [-radius, y_top, 0], color=SAGE, stroke_width=2.6),
            Line([radius, y_bot, 0], [radius, y_top, 0], color=SAGE, stroke_width=2.6),
        )
        g.add(rails)
    g.slices = slices
    return g


# -----------------------------------------------------------------------------
# Scenes
# -----------------------------------------------------------------------------
class S00G7Hook(SpokenScene):
    def construct(self):
        stem = make_stem_upright(height=4.7, width=1.65, color=SAGE, tubes=False).move_to([0, -0.1, 0])
        tag = scope_tag("schematic")
        self.add(tag)
        self.play(FadeIn(stem, shift=UP * 0.15), run_time=0.6)

        # Tube outlines draw downward inside the stem
        tubes = VGroup()
        for dx in (-0.34, -0.10, 0.14, 0.36):
            ln = DashedLine(
                [dx * 1.65, -0.1 + 4.7 / 2 - 0.30, 0],
                [dx * 1.65, -0.1 - 4.7 / 2 + 0.22, 0],
                color=AIR_RIM, stroke_width=2.5, dash_length=0.18,
            ).set_opacity(0.75)
            ln.layout_ok = True
            tubes.add(ln)

        self.at("hides tiny tubes")
        self.play(LaggedStart(*[Create(t) for t in tubes], lag_ratio=0.18), run_time=2.0)

        self.at("slicing it open")
        cut_line = Line([-1.55, -0.1, 0], [1.55, -0.1, 0], color=CUT, stroke_width=6.0)
        cut_line.layout_ok = True
        self.play(Create(cut_line), run_time=0.6)
        self.play(cut_line.animate.set_stroke(opacity=0.2), run_time=0.7)
        self.play(FadeOut(cut_line), run_time=0.5)

        self.at("how can scientists")
        q_chip = chip("?", color=GOLD, size=56, pad=0.30, fill_opacity=0.22).move_to([2.15, 0.55, 0])
        self.play(FadeIn(q_chip, scale=0.75), run_time=0.55)
        self.play(q_chip.animate.scale(1.10), rate_func=there_and_back, run_time=1.0)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "X-ray Microtomography, From Shadows to Controls"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        stem = make_stem_upright(height=4.4, width=1.55, color=SAGE, tubes=True).move_to([0, -0.15, 0])
        self.add(badge, tag, stem)

        # Slide stem left and bring in frosted jar
        jar_center = np.array([0.4, -0.05, 0.0])
        jar_r = 1.40
        jar = Circle(radius=jar_r, stroke_color=AIR_RIM, stroke_width=3.5,
                     fill_color=TEXT, fill_opacity=0.14).move_to(jar_center)
        jar_lbl = T("frosted jar", size=24, color=TEXT).move_to([0.4, -3.05, 0])
        # Two hidden geometric objects inside jar (positions in local jar coords)
        obj1_pos = np.array([-0.42, 0.18])   # circle
        obj1_r = 0.24
        obj2_pos = np.array([0.38, -0.22])   # square/diamond
        obj2_r = 0.22
        hidden1 = Circle(radius=obj1_r, fill_color=STAGE_BG, fill_opacity=0.85,
                         stroke_color=TEXT, stroke_width=2.0).move_to(jar_center[:2].tolist() + [0] + np.array([obj1_pos[0], obj1_pos[1], 0]))
        hidden2 = Square(side_length=obj2_r * 1.7, fill_color=STAGE_BG, fill_opacity=0.85,
                         stroke_color=TEXT, stroke_width=2.0).move_to(jar_center + np.array([obj2_pos[0], obj2_pos[1], 0]))

        self.play(
            stem.animate.scale(0.55).move_to([-4.65, -0.75, 0]),
            FadeIn(jar, shift=LEFT * 0.4),
            FadeIn(hidden1), FadeIn(hidden2),
            FadeIn(jar_lbl),
            run_time=1.2,
        )

        self.at("micro ct")
        title = T("X-ray microtomography (microCT)", size=30, color=XRAY, weight=BOLD)
        title.move_to([1.3, 2.55, 0])
        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.55)

        self.at("picture a flashlight")
        theta = ValueTracker(0.0)
        orbit_r = 2.55

        def make_flashlight():
            ang = theta.get_value()
            d = np.array([np.cos(ang), np.sin(ang), 0.0])
            pos = jar_center + d * orbit_r
            perp = np.array([-d[1], d[0], 0.0])
            cone = Polygon(
                pos,
                jar_center - d * jar_r + perp * (jar_r * 0.85),
                jar_center - d * jar_r - perp * (jar_r * 0.85),
                fill_color=XRAY, fill_opacity=0.16, stroke_color=XRAY, stroke_width=1.8,
            )
            lamp = Dot(pos, radius=0.16, color=XRAY, stroke_color=AIR_RIM, stroke_width=2.0)
            # Far-side flat 2D silhouettes computed by projecting each hidden object onto perp axis
            s1_u = np.dot(np.array([obj1_pos[0], obj1_pos[1], 0.0]), perp)
            s2_u = np.dot(np.array([obj2_pos[0], obj2_pos[1], 0.0]), perp)
            wall_base = jar_center - d * (jar_r + 0.04)
            sil1 = Line(
                wall_base + perp * (s1_u - obj1_r),
                wall_base + perp * (s1_u + obj1_r),
                color=AIR_FILL, stroke_width=12.0,
            )
            sil2 = Line(
                wall_base + perp * (s2_u - obj2_r),
                wall_base + perp * (s2_u + obj2_r),
                color=AIR_FILL, stroke_width=12.0,
            )
            sil_rim = Line(
                wall_base - perp * (jar_r * 0.92),
                wall_base + perp * (jar_r * 0.92),
                color=XRAY, stroke_width=3.5,
            )
            sil1.layout_ok = sil2.layout_ok = sil_rim.layout_ok = True
            cone.layout_ok = lamp.layout_ok = True
            return VGroup(cone, sil_rim, sil1, sil2, lamp)

        fl = always_redraw(make_flashlight)
        self.add(fl)
        self.play(theta.animate.set_value(TAU), run_time=4.4, rate_func=linear)

        self.at("spins a sample")
        # Clear jar + flashlight, bring in carried imaging stage
        self.remove(fl)
        src = make_xray_source(XRAY, "X-ray source").move_to([-4.6, -0.35, 0])
        stage_stem = make_stem_upright(height=3.0, width=1.1, color=SAGE, tubes=True).move_to([-0.55, -0.25, 0])
        holder = RoundedRectangle(corner_radius=0.06, width=1.55, height=0.22,
                                  stroke_color=TEXT, stroke_width=2.5,
                                  fill_color=STAGE_BG, fill_opacity=1.0).move_to([-0.55, -1.9, 0])
        holder_lbl = T("rotating holder", size=24, color=TEXT).next_to(holder, DOWN, buff=0.14)
        recon_frame = RoundedRectangle(corner_radius=0.16, width=3.15, height=3.45,
                                       stroke_color=TEAL, stroke_width=2.8,
                                       fill_color=STAGE_BG, fill_opacity=0.92).move_to([3.75, -0.25, 0])
        recon_lbl = T("3D map", size=26, color=TEAL, weight=BOLD).next_to(recon_frame, UP, buff=0.16)

        self.play(
            FadeOut(jar), FadeOut(hidden1), FadeOut(hidden2), FadeOut(jar_lbl),
            FadeOut(stem), FadeOut(title),
            FadeIn(src), FadeIn(stage_stem), FadeIn(holder), FadeIn(holder_lbl),
            FadeIn(recon_frame), FadeIn(recon_lbl),
            run_time=1.0,
        )

        self.at("turning hundreds")
        spin = ValueTracker(0.0)
        self.remove(stage_stem)

        def make_spinning_stem():
            ang = spin.get_value()
            body = RoundedRectangle(
                corner_radius=1.1 * 0.22, width=1.1, height=3.0,
                stroke_color=SAGE, stroke_width=3.5, fill_color=SAGE, fill_opacity=0.28,
            ).move_to([-0.55, -0.25, 0])
            top_cap = Ellipse(width=1.1 * 0.88, height=1.1 * 0.20, stroke_color=SAGE,
                              stroke_width=2.6, fill_color=SAGE, fill_opacity=0.45)
            top_cap.move_to([-0.55, -0.25 + 1.5 - 1.1 * 0.18, 0])
            bot_cap = Arc(
                radius=1.1 * 0.44, start_angle=PI, angle=PI,
                stroke_color=SAGE, stroke_width=2.6,
            ).stretch(0.20, 1).move_to([-0.55, -0.25 - 1.5 + 1.1 * 0.14, 0])
            t_lines = VGroup()
            for phase_off in (0.0, PI / 2, PI, 3 * PI / 2):
                a = ang + phase_off
                dx = 0.38 * np.sin(a)
                depth = np.cos(a)  # +1 front, -1 back
                op = float(np.clip(0.22 + 0.65 * (0.5 + 0.5 * depth), 0.22, 0.90))
                sw = 1.6 + 1.4 * (0.5 + 0.5 * depth)
                ln = DashedLine(
                    [-0.55 + dx, -0.25 + 1.5 - 0.22, 0],
                    [-0.55 + dx, -0.25 - 1.5 + 0.16, 0],
                    color=AIR_RIM, stroke_width=sw, dash_length=0.14,
                ).set_opacity(op)
                ln.layout_ok = True
                t_lines.add(ln)
            return VGroup(body, t_lines, top_cap, bot_cap)

        def make_beam():
            ang = spin.get_value()
            apex = src.nozzle.get_right()
            # X-ray beam fan from left source nozzle through stem to 3D map window edge
            fan_in = Polygon(
                apex,
                [-0.55, 1.25, 0],
                [-0.55, -1.75, 0],
                fill_color=XRAY, fill_opacity=0.22, stroke_color=XRAY, stroke_width=1.8,
            )
            fan_out = Polygon(
                [-0.55, 1.25, 0],
                [2.12, 1.48, 0],
                [2.12, -1.98, 0],
                [-0.55, -1.75, 0],
                fill_color=XRAY, fill_opacity=0.11, stroke_color=XRAY, stroke_width=1.2,
            )
            fan_in.layout_ok = fan_out.layout_ok = True
            # Rotating indicator line on holder
            rx = 0.55 * np.cos(ang)
            marker = Dot([-0.55 + rx, -1.9, 0], radius=0.08, color=XRAY)
            marker.layout_ok = True
            # Angled shadow line fanning in right window
            shadows = VGroup()
            n_show = max(1, int((ang / TAU) * 8))
            for k in range(n_show):
                a = k * (PI / 8)
                p1 = np.array([3.75 - 1.0 * np.cos(a), -0.25 - 1.0 * np.sin(a), 0.0])
                p2 = np.array([3.75 + 1.0 * np.cos(a), -0.25 + 1.0 * np.sin(a), 0.0])
                ln = Line(p1, p2, color=XRAY, stroke_width=1.6).set_opacity(0.32)
                ln.layout_ok = True
                shadows.add(ln)
            return VGroup(fan_in, fan_out, marker, shadows)

        spinning_stem = always_redraw(make_spinning_stem)
        beam = always_redraw(make_beam)
        stack3d = make_3d_stem_stack(n_slices=5, radius=0.78, dy=0.36, y_shift=-0.25).move_to([3.75, -0.25, 0])
        self.add(beam, spinning_stem)
        self.play(spin.animate.set_value(TAU), FadeIn(stack3d, lag_ratio=0.15), run_time=2.2, rate_func=linear)
        self.finish()


class S03HsContrast(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        src = make_xray_source(XRAY, "X-ray source").move_to([-5.10, -0.35, 0])
        det_frame = RoundedRectangle(corner_radius=0.14, width=2.85, height=3.85,
                                     stroke_color=TEXT, stroke_width=2.8,
                                     fill_color=STAGE_BG, fill_opacity=0.92).move_to([4.15, -0.35, 0])
        det_lbl = T("detector", size=26, color=TEXT, weight=BOLD).next_to(det_frame, UP, buff=0.16)
        self.add(badge, tag, src, det_frame, det_lbl)

        # Hop badge on "why do x"
        self.at("why do x")
        hop_badge(self, badge, 1, run_time=0.6)

        # Top-down stem geometry (asymmetric to avoid face pareidolia):
        # 2 matching water tubes lined up front-to-back along the beam at y=-0.46 (overlap at angle=0)
        # 1 air tube positioned off-center in the upper-right quadrant
        stem_c = np.array([-0.65, -0.35, 0.0])
        stem_r = 1.45
        water1_local = np.array([-0.52, -0.46])
        water2_local = np.array([0.52, -0.46])
        air_local = np.array([0.32, 0.58])
        tube_r = 0.24
        angle = ValueTracker(0.0)
        ray_prog = ValueTracker(0.0)
        show_prof = ValueTracker(0.0)
        pulse_air = ValueTracker(0.0)
        pulse_water = ValueTracker(0.0)

        def rot2(v, a):
            c, s = np.cos(a), np.sin(a)
            return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])

        def chord_len(y, cy, r):
            dy = abs(y - cy)
            return 2.0 * np.sqrt(max(0.0, r * r - dy * dy))

        def intensity_at(y_rel, a):
            w1 = rot2(water1_local, a)
            w2 = rot2(water2_local, a)
            ar = rot2(air_local, a)
            L_outer = chord_len(y_rel, 0.0, stem_r)
            L_w1 = chord_len(y_rel, w1[1], tube_r)
            L_w2 = chord_len(y_rel, w2[1], tube_r)
            L_a = chord_len(y_rel, ar[1], tube_r)
            L_wall = max(0.0, L_outer - L_w1 - L_w2 - L_a)
            # Beer-Lambert attenuation (strong visual contrast: air > wall > water)
            tau = 0.34 * L_wall + 1.85 * (L_w1 + L_w2) + 0.02 * L_a
            return float(np.exp(-tau))

        def make_topdown():
            a = angle.get_value()
            rp = ray_prog.get_value()
            sp = show_prof.get_value()
            pa = pulse_air.get_value()
            pw = pulse_water.get_value()
            outer = Circle(radius=stem_r, stroke_color=SAGE, stroke_width=5.0,
                           fill_color=SAGE, fill_opacity=0.22).move_to(stem_c)
            inner = Circle(radius=stem_r * 0.88, stroke_color=SAGE, stroke_width=1.8,
                           fill_opacity=0).move_to(stem_c)
            w1p = rot2(water1_local, a)
            w2p = rot2(water2_local, a)
            arp = rot2(air_local, a)
            w1 = Circle(radius=tube_r * (1.0 + 0.14 * pw), fill_color=WATER, fill_opacity=1.0,
                        stroke_color="#8BE5EB", stroke_width=2.2 + 2.5 * pw).move_to(stem_c + [w1p[0], w1p[1], 0])
            w2 = Circle(radius=tube_r * (1.0 + 0.14 * pw), fill_color=WATER, fill_opacity=1.0,
                        stroke_color="#8BE5EB", stroke_width=2.2 + 2.5 * pw).move_to(stem_c + [w2p[0], w2p[1], 0])
            ar = Circle(radius=tube_r * (1.0 + 0.14 * pa), fill_color=AIR_FILL, fill_opacity=1.0,
                        stroke_color=AIR_RIM, stroke_width=3.2 + 2.5 * pa).move_to(stem_c + [arp[0], arp[1], 0])

            # Parallel rays with clear Beer-Lambert dimming after passing through the stem
            rays = VGroup()
            x_start = -3.95
            x_det = 2.75
            x_tip = x_start + rp * (x_det - x_start)
            ys = np.linspace(-1.35, 1.35, 13)
            for yr in ys:
                I = intensity_at(yr, a)
                y_world = stem_c[1] + yr
                dx = np.sqrt(max(0.0, stem_r * stem_r - yr * yr))
                x_enter = stem_c[0] - dx
                x_exit = stem_c[0] + dx
                if x_tip > x_start:
                    # Bright uniform incoming ray up to left edge of stem
                    l_in_end = min(x_tip, x_enter if dx > 0 else x_det)
                    l_in = Line([x_start, y_world, 0], [l_in_end, y_world, 0],
                                color=XRAY, stroke_width=3.2).set_opacity(0.90)
                    l_in.layout_ok = True
                    rays.add(l_in)
                if dx > 0 and x_tip > x_exit:
                    # Attenuated outgoing ray from right edge of stem to detector
                    op = float(np.clip(0.08 + 0.80 * I, 0.08, 0.88))
                    sw = float(np.clip(1.0 + 2.4 * I, 1.0, 3.2))
                    l_out = Line([x_exit, y_world, 0], [x_tip, y_world, 0],
                                 color=XRAY, stroke_width=sw).set_opacity(op)
                    l_out.layout_ok = True
                    rays.add(l_out)

            # Detector readout: horizontal intensity bars + baseline axis (reads as sensor, not a face profile)
            det_g = VGroup()
            x_left = 3.05
            max_w = 2.20
            ref_line = DashedLine([x_left + max_w, stem_c[1] - 1.50, 0],
                                  [x_left + max_w, stem_c[1] + 1.50, 0],
                                  color=GREY, stroke_width=1.6, dash_length=0.10)
            base_line = Line([x_left, stem_c[1] - 1.50, 0],
                             [x_left, stem_c[1] + 1.50, 0],
                             color=GREY, stroke_width=1.6)
            ref_line.layout_ok = base_line.layout_ok = True
            det_g.add(base_line, ref_line)
            if sp > 0.01:
                y_bars = np.linspace(-1.35, 1.35, 13)
                bar_h = 0.16
                for yr in y_bars:
                    I = intensity_at(yr, a)
                    w = max(0.06, (1.0 - (1.0 - I) * sp) * max_w)
                    bar = Rectangle(
                        width=w, height=bar_h,
                        fill_color=XRAY, fill_opacity=float(np.clip(0.20 + 0.72 * I, 0.20, 0.92)),
                        stroke_width=0,
                    ).move_to([x_left + w / 2.0, stem_c[1] + yr, 0.0])
                    bar.layout_ok = True
                    det_g.add(bar)
                # Subtle intensity envelope along bar tips
                curve_pts = []
                for yr in np.linspace(-1.45, 1.45, 61):
                    I = intensity_at(yr, a)
                    I_show = 1.0 - (1.0 - I) * sp
                    curve_pts.append([x_left + I_show * max_w, stem_c[1] + yr, 0.0])
                prof = VMobject(stroke_color=AIR_RIM, stroke_width=2.6, fill_opacity=0)
                prof.set_points_as_corners(curve_pts)
                prof.layout_ok = True
                det_g.add(prof)
            return VGroup(rays, outer, inner, w1, w2, ar, det_g)

        scene_dyn = always_redraw(make_topdown)
        self.add(scene_dyn)

        top_note = T("top-down view", size=24, color=TEXT).move_to([stem_c[0], 1.55, 0])
        self.play(FadeIn(top_note), run_time=0.4)

        # Sweep rays across immediately so scene is visually alive before "dense walls"
        self.play(ray_prog.animate.set_value(1.0), run_time=1.8, rate_func=smooth)

        self.at("dense walls and water")
        lbl_water = T("water blocks more", size=26, color=WATER, weight=BOLD).move_to([0.95, 2.25, 0])
        self.play(FadeIn(lbl_water), pulse_water.animate.set_value(1.0), run_time=0.55)
        self.play(pulse_water.animate.set_value(0.0), run_time=0.5)

        self.at("while air barely")
        lbl_air = T("air barely blocks", size=26, color=AIR_RIM, weight=BOLD).move_to([-0.65, -2.45, 0])
        self.play(FadeIn(lbl_air), pulse_air.animate.set_value(1.0), run_time=0.55)
        self.play(pulse_air.animate.set_value(0.0), run_time=0.5)

        self.at("one flat shadow")
        lbl_overlap = T("1 dip: front + back overlap", size=26, color=GOLD, weight=BOLD).move_to([4.0, -2.65, 0])
        self.play(show_prof.animate.set_value(1.0), FadeIn(lbl_overlap), run_time=0.75, rate_func=smooth)

        self.at("rotates the sample")
        lbl_sep = T("2 dips: tubes separate", size=26, color=GOLD, weight=BOLD).move_to([4.0, -2.65, 0])
        self.play(angle.animate.set_value(PI / 2), swap(lbl_overlap, lbl_sep, run_time=0.8),
                  run_time=1.4, rate_func=smooth)
        self.wait(0.45)
        self.play(angle.animate.set_value(TAU), run_time=1.4, rate_func=smooth)
        self.finish()


class S04HsReconstruct(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        src = make_xray_source(XRAY, "X-ray source").move_to([-4.95, -0.35, 0])
        stem = make_stem_upright(height=2.8, width=1.05, color=SAGE, tubes=True).move_to([-1.45, -0.25, 0])
        det_bar = RoundedRectangle(corner_radius=0.08, width=0.38, height=2.95,
                                   stroke_color=TEXT, stroke_width=2.4,
                                   fill_color=STAGE_BG, fill_opacity=0.95).move_to([0.10, -0.25, 0])
        det_lbl = T("detector", size=24, color=TEXT).next_to(det_bar, DOWN, buff=0.14)
        arrow = Arrow([0.38, -0.25, 0], [2.30, -0.25, 0], color=TEAL, stroke_width=4.0, buff=0)
        comp_lbl = T("to computer", size=22, color=TEAL).next_to(arrow, UP, buff=0.14)
        win = RoundedRectangle(corner_radius=0.16, width=3.65, height=3.85,
                               stroke_color=TEAL, stroke_width=2.8,
                               fill_color=STAGE_BG, fill_opacity=0.94).move_to([4.22, -0.25, 0])
        win_lbl = T("virtual slice", size=26, color=TEAL, weight=BOLD).next_to(win, UP, buff=0.16)
        beam = Polygon(
            src.nozzle.get_right(), [-0.09, 1.05, 0], [-0.09, -1.55, 0],
            fill_color=XRAY, fill_opacity=0.22, stroke_color=XRAY, stroke_width=1.8,
        )
        beam.layout_ok = True
        self.add(badge, tag, src, beam, stem, det_bar, det_lbl, arrow, comp_lbl, win, win_lbl)

        # Computed back-projection lines resolving into a circular virtual slice
        self.at("builds thin virtual slices")
        bp_progress = ValueTracker(0.0)
        slice_c = np.array([4.22, -0.25, 0.0])

        def make_bp():
            n = max(1, int(bp_progress.get_value() * 14))
            g = VGroup()
            for k in range(n):
                a = k * PI / 14
                d = np.array([np.cos(a), np.sin(a), 0.0])
                ln = Line(slice_c - d * 1.48, slice_c + d * 1.48, color=XRAY, stroke_width=1.5).set_opacity(0.32)
                ln.layout_ok = True
                g.add(ln)
            return g

        bp_lines = always_redraw(make_bp)
        self.add(bp_lines)
        vslice = make_conduit_slice(radius=1.22, dark_set=OLD_DARK).move_to(slice_c)
        self.play(bp_progress.animate.set_value(1.0), run_time=1.3, rate_func=linear)
        self.remove(bp_lines)
        self.play(FadeIn(vslice, scale=0.85), run_time=0.6)

        self.at("stacks them into")
        stack3d = make_3d_stem_stack(n_slices=6, radius=1.08, dy=0.38, y_shift=-0.25).move_to(slice_c)
        self.play(FadeOut(vslice), LaggedStart(*[FadeIn(s, shift=UP * 0.12) for s in stack3d.slices], lag_ratio=0.14),
                  run_time=1.3)

        self.at("standard scans are slow")
        arc_p = ValueTracker(0.05)
        slow_arc = always_redraw(lambda: Arc(
            radius=0.45, start_angle=PI / 2, angle=-PI * 1.15 * arc_p.get_value(),
            arc_center=[-1.45, -2.28, 0], stroke_color=TEXT, stroke_width=4.5,
        ))
        slow_lbl = T("slow scan", size=22, color=TEXT).move_to([-1.45, -3.05, 0])
        self.add(slow_arc)
        self.play(FadeIn(slow_lbl), arc_p.animate.set_value(1.0), run_time=1.8, rate_func=linear)

        self.at("usually takes a synchrotron")
        synch_beam = Polygon(
            src.nozzle.get_right(), [-0.09, 1.15, 0], [-0.09, -1.65, 0],
            fill_color=SYNCH, fill_opacity=0.40, stroke_color=SYNCH, stroke_width=3.2,
        )
        synch_beam.layout_ok = True
        new_src_lbl = T("synchrotron", size=26, color=SYNCH, weight=BOLD).next_to(src.box, DOWN, buff=0.18)
        self.play(
            FadeOut(slow_arc), FadeOut(slow_lbl),
            Transform(beam, synch_beam),
            src.box.animate.set_stroke(color=SYNCH),
            src.nozzle.animate.set_stroke(color=SYNCH).set_fill(color=SYNCH, opacity=0.55),
            src.emitter.animate.set_color(SYNCH),
            swap(src.label, new_src_lbl, run_time=0.6),
            run_time=0.9,
        )

        self.at("allow fast frames")
        # Rapid live movie frames of an insect air tube (DARK CHARCOAL with crisp white rim; NO sage or teal)
        movie_lbl = T("example: insect air tube (schematic)", size=22, color=SYNCH, weight=BOLD).move_to([3.95, win.get_top()[1] + 0.30, 0])
        self.play(FadeOut(stack3d), swap(win_lbl, movie_lbl, run_time=0.5), run_time=0.5)
        phase = ValueTracker(0.0)

        def make_air_tube_frame():
            p = phase.get_value()
            # Tube squeezes inward and reopens rapidly
            half_h = 0.22 + 0.34 * (0.5 + 0.5 * np.cos(p * TAU))
            tube = RoundedRectangle(
                corner_radius=min(half_h * 0.85, 0.28),
                width=2.75, height=half_h * 2.0,
                fill_color=AIR_FILL, fill_opacity=1.0,
                stroke_color=AIR_RIM, stroke_width=3.8,
            ).move_to(slice_c)
            # Small frame counter inside top corner of movie window
            fnum = int(p * 12) + 1
            ftag = M(f"frame {fnum:02d}", size=22, color=SYNCH).move_to(slice_c + UP * 1.42)
            return VGroup(tube, ftag)

        live_tube = always_redraw(make_air_tube_frame)
        self.add(live_tube)
        self.play(phase.animate.set_value(2.5), run_time=2.6, rate_func=linear)
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        # Carried 3D cutaway shrinks left
        stack3d = make_3d_stem_stack(n_slices=5, radius=0.68, dy=0.30, y_shift=-0.25).move_to([-4.65, -0.35, 0])
        self.add(badge, tag, stack3d)

        # 1. Materials engineer: metallic gear cutaway with CORAL RED hairline crack
        self.at("materials engineers")
        gear_c = np.array([-1.75, -0.15, 0.0])
        gear_outer = RegularPolygon(n=10, radius=1.02, stroke_color=METAL, stroke_width=4.0,
                                    fill_color=METAL, fill_opacity=0.22).move_to(gear_c)
        gear_hole = Circle(radius=0.35, stroke_color=METAL, stroke_width=3.0,
                           fill_color=BG, fill_opacity=1.0).move_to(gear_c)
        crack = VMobject(stroke_color=CUT, stroke_width=4.5)
        crack.set_points_as_corners([
            gear_c + [0.35, 0.08, 0],
            gear_c + [0.56, 0.22, 0],
            gear_c + [0.72, 0.14, 0],
            gear_c + [0.92, 0.30, 0],
        ])
        crack.layout_ok = True
        lbl1 = T("materials engineer", size=22, color=TEXT, weight=BOLD).move_to([gear_c[0], -1.85, 0])
        self.play(FadeIn(gear_outer), FadeIn(gear_hole), Create(crack), FadeIn(lbl1), run_time=0.8)

        # 2. Paleontologist: gray rock block revealing translucent spiral fossil shell
        self.at("paleontologists")
        rock_c = np.array([1.45, -0.15, 0.0])
        rock = RoundedRectangle(corner_radius=0.22, width=2.05, height=1.85,
                                stroke_color=METAL, stroke_width=3.0,
                                fill_color=METAL, fill_opacity=0.18).move_to(rock_c)
        t_vals = np.linspace(0.0, 3.2 * PI, 60)
        spiral_pts = [rock_c + np.array([0.065 * t * np.cos(t), 0.065 * t * np.sin(t), 0.0]) for t in t_vals]
        spiral = VMobject(stroke_color=GOLD, stroke_width=3.6, stroke_opacity=0.9)
        spiral.set_points_as_corners(spiral_pts)
        spiral.layout_ok = True
        lbl2 = T("paleontologist", size=22, color=TEXT, weight=BOLD).move_to([rock_c[0], -1.85, 0])
        self.play(FadeIn(rock), Create(spiral), FadeIn(lbl2), run_time=0.9)

        # 3. Medical researcher: porous trabecular bone lattice cube
        self.at("medical researchers")
        bone_c = np.array([4.65, -0.15, 0.0])
        cube = Square(side_length=1.78, stroke_color=AIR_RIM, stroke_width=3.2,
                      fill_color=STAGE_BG, fill_opacity=0.95).move_to(bone_c)
        pores = VGroup()
        rng = np.random.default_rng(7)
        for ix in (-0.52, 0.0, 0.52):
            for iy in (-0.52, 0.0, 0.52):
                pr = float(rng.uniform(0.14, 0.21))
                p = Circle(radius=pr, fill_color=AIR_FILL, fill_opacity=1.0,
                           stroke_color=AIR_RIM, stroke_width=2.0).move_to(bone_c + [ix, iy, 0])
                pores.add(p)
        lbl3 = T("medical researcher", size=22, color=TEXT, weight=BOLD).move_to([bone_c[0], -1.85, 0])
        self.play(FadeIn(cube), LaggedStart(*[FadeIn(p, scale=0.6) for p in pores], lag_ratio=0.06),
                  FadeIn(lbl3), run_time=0.9)
        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        stem = make_stem_upright(height=3.6, width=1.35, color=SAGE, tubes=True).move_to([-3.65, -0.45, 0])
        slice_obj = make_conduit_slice(radius=1.82, dark_set=OLD_DARK).move_to([1.65, -0.25, 0])
        pull_line_t = DashedLine([-2.95, -0.25, 0], [0.05, 1.35, 0], color=SAGE, stroke_width=2.0, dash_length=0.14)
        pull_line_b = DashedLine([-2.95, -0.25, 0], [0.05, -1.85, 0], color=SAGE, stroke_width=2.0, dash_length=0.14)
        pull_line_t.layout_ok = pull_line_b.layout_ok = True
        self.add(badge, tag, stem, pull_line_t, pull_line_b, slice_obj)

        self.at("back to our")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("slices flip the shadow")
        legend = T("bright = more X-rays blocked", size=26, color=TEXT, weight=BOLD).move_to([1.65, 2.25, 0])
        self.play(FadeIn(legend), run_time=0.55)

        self.at("water filled tubes")
        water_rings = VGroup(*[
            Circle(radius=slice_obj.radius * 0.165, stroke_color="#8BE5EB", stroke_width=4.0, fill_opacity=0)
            .move_to(slice_obj.conduits[i].get_center())
            for i in range(10) if i not in OLD_DARK
        ])
        xylem_lbl = T("xylem conduit", size=26, color=WATER, weight=BOLD).move_to([4.95, 1.05, 0])
        xylem_ptr = Arrow(xylem_lbl.get_left() + LEFT * 0.08,
                          slice_obj.conduits[6].get_center() + RIGHT * 0.25,
                          color=WATER, stroke_width=3.2, buff=0.05)
        self.play(LaggedStart(*[Create(r) for r in water_rings], lag_ratio=0.06),
                  FadeIn(xylem_lbl), GrowArrow(xylem_ptr), run_time=1.0)

        self.at("air filled conduits")
        air_rings = VGroup(*[
            Circle(radius=slice_obj.radius * 0.175, stroke_color=AIR_RIM, stroke_width=4.5, fill_opacity=0)
            .move_to(slice_obj.conduits[i].get_center())
            for i in OLD_DARK
        ])
        self.play(FadeOut(water_rings), Create(air_rings), run_time=0.7)

        self.at("marking an embolism")
        emb_lbl = T("embolism", size=26, color=AIR_RIM, weight=BOLD).move_to([-1.25, 1.55, 0])
        emb_ptr = Arrow(emb_lbl.get_right() + RIGHT * 0.08,
                        slice_obj.conduits[0].get_center() + LEFT * 0.28 + UP * 0.12,
                        color=AIR_RIM, stroke_width=3.2, buff=0.05)
        # Side-view inset showing upward water arrow halted by a dark gas bubble
        inset_box = RoundedRectangle(corner_radius=0.12, width=1.65, height=2.25,
                                     stroke_color=TEXT, stroke_width=2.2,
                                     fill_color=STAGE_BG, fill_opacity=0.95).move_to([5.15, -0.95, 0])
        inset_lbl = T("side view", size=22, color=TEXT).next_to(inset_box, UP, buff=0.10)
        tube_w = 0.62
        tube_rect = Rectangle(width=tube_w, height=1.75, stroke_color=SAGE, stroke_width=2.8,
                              fill_color=WATER, fill_opacity=0.45).move_to(inset_box.get_center())
        bubble = Ellipse(width=tube_w * 0.88, height=0.58, fill_color=AIR_FILL, fill_opacity=1.0,
                         stroke_color=AIR_RIM, stroke_width=2.8).move_to(inset_box.get_center() + UP * 0.22)
        flow_arrow = Arrow(inset_box.get_center() + DOWN * 0.78,
                           inset_box.get_center() + DOWN * 0.12,
                           color=WATER, stroke_width=4.0, buff=0)
        self.play(
            FadeIn(emb_lbl), GrowArrow(emb_ptr),
            FadeIn(inset_box), FadeIn(inset_lbl), FadeIn(tube_rect),
            FadeIn(bubble), GrowArrow(flow_arrow),
            run_time=1.0,
        )
        # Slight upward bump of flow arrow against bubble to show blockage
        self.play(flow_arrow.animate.shift(UP * 0.08), rate_func=there_and_back, run_time=0.55)
        self.finish()


def _s07_world(after=True):
    """Shared builder so s07_col_predict, s08_pause, and s09_col_answer match pixel for pixel."""
    stem = make_stem_upright(height=3.25, width=1.20, color=SAGE, tubes=False).move_to([-4.95, -0.58, 0])
    scan_plane = DashedLine([-5.85, 0.18, 0], [-4.05, 0.18, 0],
                            color=GOLD, stroke_width=3.2, dash_length=0.14)
    scan_plane.layout_ok = True
    scan_lbl = T("scan plane", size=22, color=GOLD).move_to([-4.95, 1.38, 0])

    water_bar = Rectangle(width=1.85, height=0.95, stroke_color=WATER, stroke_width=2.4,
                          fill_color=WATER, fill_opacity=0.28).move_to([-4.95, -1.65, 0])
    cut_line = Line([-5.78, -1.55, 0], [-4.12, -1.55, 0], color=CUT, stroke_width=5.2)
    cut_line.layout_ok = True

    before = make_conduit_slice(radius=1.35, dark_set=OLD_DARK).move_to([-1.25, 0.05, 0])
    b_head = T("Before cut", size=28, color=TEXT, weight=BOLD).next_to(before, UP, buff=0.20)
    b_cnt = M("2 dark / 10", size=26, color=TEXT).next_to(before, DOWN, buff=0.20)

    after_s = make_conduit_slice(radius=1.35, dark_set=AFTER_CUT_DARK).move_to([2.95, 0.05, 0])
    a_head = T("After cut", size=28, color=TEXT, weight=BOLD).next_to(after_s, UP, buff=0.20)
    a_cnt = M("6 dark / 10", size=26, color=TEXT).next_to(after_s, DOWN, buff=0.20)

    g = VGroup(stem, scan_plane, scan_lbl, before, b_head, b_cnt)
    if after:
        g.add(water_bar, cut_line, after_s, a_head, a_cnt)
    return g, (stem, scan_plane, scan_lbl, water_bar, cut_line, before, b_head, b_cnt, after_s, a_head, a_cnt)


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        _, parts = _s07_world(after=True)
        stem, scan_plane, scan_lbl, water_bar, cut_line, before, b_head, b_cnt, after_s, a_head, a_cnt = parts
        self.add(badge, tag, stem)

        self.at("scan one spot twice")
        self.play(Create(scan_plane), FadeIn(scan_lbl), run_time=0.7)

        self.at("suppose a slice")
        self.play(FadeIn(before), FadeIn(b_head), FadeIn(b_cnt), run_time=0.8)
        dark_pulse = VGroup(*[
            Circle(radius=before.radius * 0.17, stroke_color=AIR_RIM, stroke_width=4.0, fill_opacity=0)
            .move_to(before.conduits[i].get_center())
            for i in OLD_DARK
        ])
        self.play(Create(dark_pulse), run_time=0.45)
        self.play(FadeOut(dark_pulse), run_time=0.35)

        self.at("cut under water")
        self.play(FadeIn(water_bar), Create(cut_line), run_time=0.8)

        self.at("and six are dark")
        # Slide in matched copy starting as 'Before cut', then animate 4 conduits switching to air
        after_pre = make_conduit_slice(radius=1.35, dark_set=OLD_DARK).move_to([2.95, 0.05, 0])
        self.play(FadeIn(after_pre, shift=RIGHT * 0.3), FadeIn(a_head), run_time=0.6)
        self.play(
            *[Transform(after_pre.conduits[i], after_s.conduits[i]) for i in CUT_NEW],
            FadeIn(a_cnt),
            run_time=0.95,
        )

        self.at("how many embolisms")
        q = question_card("How many embolisms did the cut create?", y=-2.85, color=GOLD, size=30, max_w=10.0)
        self.play(FadeIn(q, shift=UP * 0.12), run_time=0.6)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "How many embolisms did the cut create?"
    CARD = {"y": -2.85, "color": GOLD, "size": 30, "max_w": 10.0}
    RING_AT = (5.65, -2.55, 0)
    SECONDS = 4.5

    def backdrop(self):
        world, _ = _s07_world(after=True)
        return VGroup(world, scope_tag("schematic"))


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        world, parts = _s07_world(after=True)
        stem, scan_plane, scan_lbl, water_bar, cut_line, before, b_head, b_cnt, after_s, a_head, a_cnt = parts
        self.add(badge, tag, world)

        self.at("four")
        ans_4 = M("4", size=54, color=CUT).move_to([0.85, -2.75, 0])
        self.play(FadeIn(ans_4, scale=0.8), run_time=0.45)

        self.at("six minus two")
        eq_6 = M("6", size=48, color=TEXT).move_to([-1.25, -2.75, 0])
        eq_m2 = M("− 2", size=48, color=AIR_RIM).move_to([-0.10, -2.75, 0])
        eq_eq4 = M("= 4", size=48, color=CUT).move_to([1.25, -2.75, 0])
        # Highlight all 6 dark in 'After cut'
        rings_6 = VGroup(*[
            Circle(radius=after_s.radius * 0.165, stroke_color=TEXT, stroke_width=3.6, fill_opacity=0)
            .move_to(after_s.conduits[i].get_center())
            for i in AFTER_CUT_DARK
        ])
        self.play(FadeOut(ans_4), FadeIn(eq_6), Create(rings_6), run_time=0.55)

        # Ring the 2 old dark circles across both slices in white
        rings_old_b = VGroup(*[
            Circle(radius=before.radius * 0.17, stroke_color=AIR_RIM, stroke_width=4.5, fill_opacity=0)
            .move_to(before.conduits[i].get_center())
            for i in OLD_DARK
        ])
        rings_old_a = VGroup(*[
            Circle(radius=after_s.radius * 0.17, stroke_color=AIR_RIM, stroke_width=4.5, fill_opacity=0)
            .move_to(after_s.conduits[i].get_center())
            for i in OLD_DARK
        ])
        self.play(FadeIn(eq_m2), Create(rings_old_b), Create(rings_old_a), run_time=0.7)

        # Ring the 4 newly dark circles in CORAL RED
        rings_new = VGroup(*[
            Circle(radius=after_s.radius * 0.18, stroke_color=CUT, stroke_width=5.0, fill_opacity=0)
            .move_to(after_s.conduits[i].get_center())
            for i in CUT_NEW
        ])
        self.play(FadeOut(rings_6), FadeIn(eq_eq4), Create(rings_new), run_time=0.7)

        self.at("emptied by the cut")
        lbl_cut = T("made by cut", size=26, color=CUT, weight=BOLD).move_to([3.75, -2.75, 0])
        self.play(FadeIn(lbl_cut), rings_new.animate.scale(1.06), rate_func=there_and_back, run_time=0.8)
        self.add(lbl_cut)

        self.at("already empty")
        lbl_old = T("already there", size=26, color=AIR_RIM, weight=BOLD).move_to([-3.35, -2.75, 0])
        self.play(FadeIn(lbl_old), rings_old_b.animate.scale(1.06), rings_old_a.animate.scale(1.06),
                  rate_func=there_and_back, run_time=0.8)
        self.add(lbl_old)
        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Part 1: tension pulls water column, underwater cut breaks it into a bubble
        tube_box = Rectangle(width=1.15, height=3.85, stroke_color=SAGE, stroke_width=4.0,
                             fill_color=WATER, fill_opacity=0.45).move_to([0.2, -0.15, 0])
        ten_up = VGroup(
            Arrow([0.2, 0.2, 0], [0.2, 1.55, 0], color=WATER, stroke_width=5.0, buff=0),
            Arrow([-0.25, -0.5, 0], [-0.25, 0.65, 0], color=WATER, stroke_width=4.0, buff=0),
        )
        ten_lbl = T("tension", size=28, color=WATER, weight=BOLD).next_to(tube_box, RIGHT, buff=0.35).shift(UP * 0.7)
        self.add(tube_box)

        # Hop badge on "what could fool"
        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("evaporation pulls")
        self.play(GrowArrow(ten_up[0]), GrowArrow(ten_up[1]), FadeIn(ten_lbl), run_time=0.9)

        self.at("even underwater cuts")
        wbar = Rectangle(width=3.2, height=0.95, stroke_color=WATER, stroke_width=2.4,
                         fill_color=WATER, fill_opacity=0.25).move_to([0.2, -1.65, 0])
        cut_ln = Line([-1.3, -1.6, 0], [1.7, -1.6, 0], color=CUT, stroke_width=5.5)
        cut_ln.layout_ok = True
        bubble = Ellipse(width=0.92, height=0.95, fill_color=AIR_FILL, fill_opacity=1.0,
                         stroke_color=AIR_RIM, stroke_width=3.5).move_to([0.2, 0.15, 0])
        self.play(FadeIn(wbar), Create(cut_ln), FadeIn(bubble, scale=0.3), run_time=1.0)

        # Part 2: Rehydrate control panel
        self.at("rehydrate the plant")
        p1_group = VGroup(tube_box, ten_up, ten_lbl, wbar, cut_ln, bubble)
        re_head = T("rehydrated (low tension)", size=28, color=TEXT, weight=BOLD).move_to([0.45, 2.35, 0])
        re_slice = make_conduit_slice(radius=1.55, dark_set=OLD_DARK).move_to([0.45, -0.05, 0])
        self.play(FadeOut(p1_group), FadeIn(re_head), FadeIn(re_slice), run_time=0.8)

        self.at("old bubbles should")
        exp_lbl = T("✓ expected: stay empty", size=26, color=AIR_RIM, weight=BOLD).move_to([0.45, -2.35, 0])
        fail_rings = VGroup(*[
            DashedVMobject(Circle(radius=re_slice.radius * 0.16, stroke_color=XRAY, stroke_width=3.6), num_dashes=10)
            .move_to(re_slice.conduits[i].get_center())
            for i in OLD_DARK
        ])
        fail_fill = VGroup(*[
            Circle(radius=re_slice.radius * 0.125, fill_color="#A8E6EC", fill_opacity=0.85, stroke_width=0)
            .move_to(re_slice.conduits[i].get_center())
            for i in OLD_DARK
        ])
        fail_lbl = T("fail: refilling", size=26, color=XRAY, weight=BOLD).move_to([3.95, -0.05, 0])
        self.play(FadeIn(exp_lbl), run_time=0.55)
        self.play(FadeIn(fail_rings), FadeIn(fail_fill), FadeIn(fail_lbl), run_time=0.65)
        self.play(FadeOut(fail_rings), FadeOut(fail_fill), FadeOut(fail_lbl), run_time=0.55)

        # Part 3: Low vs High tension cut slices side by side
        self.at("cut it low")
        tag_match = T("handling and timing matched", size=24, color=TEXT).move_to([0.65, 2.72, 0])
        low_ring_map = {i: CUT for i in LOW_T_NEW}
        high_ring_map = {i: CUT for i in HIGH_T_NEW}
        low_s = make_conduit_slice(radius=1.28, dark_set=OLD_DARK | LOW_T_NEW, ring_map=low_ring_map).move_to([-1.85, -0.22, 0])
        low_border = RoundedRectangle(corner_radius=0.16, width=3.25, height=3.42,
                                      stroke_color=AIR_RIM, stroke_width=2.2, fill_opacity=0).move_to([-1.85, -0.22, 0])
        low_head = T("low tension cut", size=26, color=TEXT, weight=BOLD).next_to(low_border, UP, buff=0.14)
        low_cnt = M("2 old + 1 new", size=24, color=CUT).next_to(low_border, DOWN, buff=0.14)

        high_s = make_conduit_slice(radius=1.28, dark_set=OLD_DARK | HIGH_T_NEW, ring_map=high_ring_map).move_to([3.15, -0.22, 0])
        high_border = RoundedRectangle(corner_radius=0.16, width=3.25, height=3.42,
                                       stroke_color=AIR_RIM, stroke_width=2.2, fill_opacity=0).move_to([3.15, -0.22, 0])
        high_head = T("high tension cut", size=26, color=TEXT, weight=BOLD).next_to(high_border, UP, buff=0.14)
        high_cnt = M("2 old + 5 new", size=24, color=CUT).next_to(high_border, DOWN, buff=0.14)

        self.play(FadeOut(re_head), FadeOut(re_slice), FadeOut(exp_lbl), run_time=0.4)
        self.play(
            FadeIn(tag_match),
            FadeIn(low_border), FadeIn(low_head), FadeIn(low_s), FadeIn(low_cnt),
            FadeIn(high_border), FadeIn(high_head), FadeIn(high_s), FadeIn(high_cnt),
            run_time=0.6,
        )

        self.at("implicate tension")
        imp_lbl = T("likely cause: tension", size=28, color=GOLD, weight=BOLD).move_to([0.65, -2.98, 0])
        self.play(FadeIn(imp_lbl, shift=UP * 0.1), run_time=0.6)
        self.finish()


class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Two compact schematic cards side by side (right card appears when named)
        left_frame = RoundedRectangle(corner_radius=0.18, width=5.65, height=4.15,
                                      stroke_color=SAGE, stroke_width=2.6,
                                      fill_color=STAGE_BG, fill_opacity=0.92).move_to([-2.95, -0.65, 0])
        left_head = T("repeated intact scans", size=26, color=SAGE, weight=BOLD).move_to([-2.95, 1.05, 0])

        right_frame = RoundedRectangle(corner_radius=0.18, width=5.65, height=4.15,
                                       stroke_color=SYNCH, stroke_width=2.6,
                                       fill_color=STAGE_BG, fill_opacity=0.95).move_to([3.25, -0.65, 0])
        right_head = T("insect air tube (synchrotron)", size=24, color=SYNCH, weight=BOLD).move_to([3.25, 1.05, 0])

        self.play(FadeIn(left_frame), FadeIn(left_head), run_time=0.6)

        # Left card: stopwatch + 3 snapshot circles in one clean row
        watch_c = np.array([-4.95, 0.35, 0.0])
        watch = Circle(radius=0.38, stroke_color=TEXT, stroke_width=2.6, fill_opacity=0).move_to(watch_c)
        wt = ValueTracker(0.0)
        hand = always_redraw(lambda: Line(
            watch_c,
            watch_c + 0.30 * np.array([np.cos(PI / 2 - wt.get_value()), np.sin(PI / 2 - wt.get_value()), 0]),
            color=GOLD, stroke_width=3.2,
        ))
        snap1 = make_conduit_slice(radius=0.62, dark_set=OLD_DARK).move_to([-4.45, -0.82, 0])
        snap2 = Circle(radius=0.62, stroke_color=GREY, stroke_width=2.8, fill_color=STAGE_BG, fill_opacity=1.0).move_to([-2.95, -0.82, 0])
        snap2_q = T("?", size=38, color=TEXT).move_to(snap2)
        snap3 = Circle(radius=0.62, stroke_color=GREY, stroke_width=2.8, fill_color=STAGE_BG, fill_opacity=1.0).move_to([-1.45, -0.82, 0])
        snap3_q = T("?", size=38, color=TEXT).move_to(snap3)
        self.add(watch, hand)
        self.play(FadeIn(snap1), wt.animate.set_value(TAU * 0.8), run_time=2.5, rate_func=linear)

        self.at("never proves uncut")
        q_note = T("later: same or refilled?", size=22, color=TEXT).move_to([-2.95, -2.10, 0])
        self.play(
            FadeIn(snap2), FadeIn(snap2_q),
            FadeIn(snap3), FadeIn(snap3_q),
            FadeIn(q_note),
            wt.animate.set_value(TAU * 2.0),
            run_time=3.2, rate_func=linear,
        )

        # Keep stopwatch ticking gently until synchrotron beat
        rest_t = max(0.2, self.t_of("even synchrotron movies") - 0.2 - self.elapsed())
        self.play(wt.animate.set_value(TAU * 2.8), run_time=rest_t, rate_func=linear)

        # Right card: synchrotron air tube movie + dotted airflow arrow + '?'
        self.at("even synchrotron movies")
        phase = ValueTracker(0.0)
        tube_c = np.array([2.25, -0.32, 0.0])

        # Synchrotron fan of parallel gold-amber rays down across the air tube (not a flat progress bar)
        beam_rays = VGroup()
        for rx in np.linspace(-1.05, 1.05, 7):
            rl = Line([tube_c[0] + rx, 0.62, 0], [tube_c[0] + rx, -0.88, 0],
                      color=SYNCH, stroke_width=2.2).set_opacity(0.32)
            rl.layout_ok = True
            beam_rays.add(rl)
        beam_emit = Polygon(
            [tube_c[0] - 1.25, 0.68, 0],
            [tube_c[0] + 1.25, 0.68, 0],
            [tube_c[0] + 1.15, 0.56, 0],
            [tube_c[0] - 1.15, 0.56, 0],
            fill_color=SYNCH, fill_opacity=0.65, stroke_color=SYNCH, stroke_width=1.4,
        )
        beam_emit.layout_ok = True
        beam_grp = VGroup(beam_rays, beam_emit)

        def make_tube():
            p = phase.get_value()
            hh = 0.22 + 0.24 * (0.5 + 0.5 * np.cos(p * TAU))
            return RoundedRectangle(
                corner_radius=min(hh * 0.85, 0.22), width=2.45, height=hh * 2.0,
                fill_color=AIR_FILL, fill_opacity=1.0,
                stroke_color=AIR_RIM, stroke_width=3.2,
            ).move_to(tube_c)

        rtube = always_redraw(make_tube)
        air_arrow = DashedLine(tube_c + LEFT * 0.95 + DOWN * 0.82,
                               tube_c + RIGHT * 0.95 + DOWN * 0.82,
                               color=AIR_RIM, stroke_width=3.0, dash_length=0.14)
        air_q = T("shape, not airflow ?", size=22, color=TEXT).move_to([2.25, -1.65, 0])
        self.add(rtube)
        self.play(
            left_frame.animate.set_stroke(opacity=0.35),
            left_head.animate.set_opacity(0.35),
            watch.animate.set_stroke(opacity=0.35).set_fill(opacity=0),
            snap1.animate.set_stroke(opacity=0.35),
            snap2.animate.set_stroke(opacity=0.35),
            snap2_q.animate.set_opacity(0.35),
            snap3.animate.set_stroke(opacity=0.35),
            snap3_q.animate.set_opacity(0.35),
            q_note.animate.set_opacity(0.35),
            FadeIn(right_frame), FadeIn(right_head),
            FadeIn(beam_grp), Create(air_arrow), FadeIn(air_q),
            phase.animate.set_value(1.5),
            run_time=2.2, rate_func=linear,
        )

        # Pressure dial (live, schematic, no undefined % values) + gas trace with labeled axes
        self.at("pressure or gas")
        dial_c = np.array([4.95, 0.08, 0.0])
        dial_r = 0.44
        dial_arc = Arc(radius=dial_r, start_angle=PI, angle=-PI,
                       arc_center=dial_c, stroke_color=TEAL, stroke_width=5.0)
        dial_hub = Dot(dial_c, radius=0.055, color=AIR_RIM)
        p_needle = always_redraw(lambda: Line(
            dial_c,
            dial_c + (dial_r - 0.08) * np.array([
                np.cos(PI - (0.5 - 0.5 * np.cos(phase.get_value() * TAU)) * PI * 0.85 - 0.075 * PI),
                np.sin(PI - (0.5 - 0.5 * np.cos(phase.get_value() * TAU)) * PI * 0.85 - 0.075 * PI),
                0.0,
            ]),
            color=AIR_RIM, stroke_width=3.2,
        ))
        p_lbl = T("pressure", size=22, color=TEAL).move_to([4.95, -0.32, 0])

        gas_plot = Plot(box=(4.25, 5.72, -1.98, -1.16), xr=(0, 1), yr=(0, 1),
                        color=GREY, stroke=2.0)
        gas_curve = always_redraw(lambda: gas_plot.curve(
            lambda x: 0.5 + 0.30 * np.sin((x - phase.get_value() * 0.5) * 10.0),
            color=GOLD, width=3.4,
        ))
        gas_lbl = T("gas", size=22, color=GOLD).move_to([4.98, -0.94, 0])
        t_lbl = T("time", size=22, color=TEXT).move_to([4.98, -2.28, 0])
        self.add(dial_arc, dial_hub, p_needle, p_lbl, gas_plot, gas_curve, gas_lbl, t_lbl)
        self.play(
            phase.animate.set_value(3.0),
            run_time=2.1, rate_func=linear,
        )
        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        # Dimmed miniature imaging stage at far left
        stage_mini = make_3d_stem_stack(n_slices=4, radius=0.58, dy=0.28, y_shift=-0.25).move_to([-4.95, -0.35, 0]).set_opacity(0.45)
        self.add(badge, tag, stage_mini)

        # 1. Branching insect air tubes squeezing
        self.at("air tubes squeezing")
        phase = ValueTracker(0.0)
        c1 = np.array([-1.75, 0.0, 0.0])

        def make_branching():
            p = phase.get_value()
            hh = 0.14 + 0.09 * (0.5 + 0.5 * np.cos(p * TAU))
            main_t = RoundedRectangle(corner_radius=hh * 0.8, width=1.85, height=hh * 2.0,
                                      fill_color=AIR_FILL, fill_opacity=1.0,
                                      stroke_color=AIR_RIM, stroke_width=3.0).move_to(c1)
            br1 = RoundedRectangle(corner_radius=0.09, width=0.95, height=hh * 1.4,
                                   fill_color=AIR_FILL, fill_opacity=1.0,
                                   stroke_color=AIR_RIM, stroke_width=2.6).rotate(0.55).move_to(c1 + [0.68, 0.42, 0])
            br2 = RoundedRectangle(corner_radius=0.09, width=0.95, height=hh * 1.4,
                                   fill_color=AIR_FILL, fill_opacity=1.0,
                                   stroke_color=AIR_RIM, stroke_width=2.6).rotate(-0.55).move_to(c1 + [0.68, -0.42, 0])
            return VGroup(main_t, br1, br2)

        branch = always_redraw(make_branching)
        lbl1 = T("insect air tubes", size=22, color=TEXT, weight=BOLD).move_to([c1[0], -1.65, 0])
        self.add(branch)
        self.play(FadeIn(lbl1), phase.animate.set_value(1.2), run_time=1.3, rate_func=linear)

        # 2. Drought damage cross-section beside dry-sun icon
        self.at("drought damage")
        c2 = np.array([1.45, 0.0, 0.0])
        d_slice = make_conduit_slice(radius=0.95, dark_set={0, 1, 2, 3, 4, 5, 6}).move_to(c2)
        sun = Circle(radius=0.26, fill_color=GOLD, fill_opacity=0.85, stroke_color=GOLD, stroke_width=2.0).move_to(c2 + [0.85, 0.85, 0])
        lbl2 = T("drought damage", size=22, color=TEXT, weight=BOLD).move_to([c2[0], -1.65, 0])
        self.play(FadeIn(d_slice), FadeIn(sun), FadeIn(lbl2), phase.animate.set_value(2.0), run_time=1.1, rate_func=linear)

        # 3. Inner leaf surface cutaway
        self.at("inner leaf surfaces")
        c3 = np.array([4.75, 0.0, 0.0])
        leaf = Ellipse(width=2.15, height=1.35, stroke_color=SAGE, stroke_width=4.0,
                       fill_color=SAGE, fill_opacity=0.35).move_to(c3)
        spaces = VGroup(*[
            Ellipse(width=0.42, height=0.26, fill_color=AIR_FILL, fill_opacity=1.0,
                    stroke_color=AIR_RIM, stroke_width=2.2).move_to(c3 + [dx, dy, 0])
            for dx, dy in [(-0.45, 0.14), (0.05, 0.22), (0.48, -0.05), (-0.15, -0.24), (0.28, -0.26)]
        ])
        lbl3 = T("inner leaf surface", size=22, color=TEXT, weight=BOLD).move_to([c3[0], -1.65, 0])
        self.play(FadeIn(leaf), LaggedStart(*[FadeIn(s, scale=0.6) for s in spaces], lag_ratio=0.08),
                  FadeIn(lbl3), phase.animate.set_value(2.8), run_time=1.1, rate_func=linear)
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        tag = scope_tag("schematic")
        badge = level_badge(3)
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.65, y_bottom=-2.45, spacing=1.22,
                        text_w=5.8, hex_h=0.65, level_size=24, title_size=24, note_size=22)
        stack3d = make_3d_stem_stack(n_slices=6, radius=1.18, dy=0.44, y_shift=-0.1).move_to([3.85, -0.1, 0])
        rot_t = ValueTracker(0.0)
        ring_ind = always_redraw(lambda: Dot(
            np.array([3.85 + 1.18 * np.cos(rot_t.get_value()),
                      -0.1 + 1.18 * 0.28 * np.sin(rot_t.get_value()), 0.0]),
            radius=0.09, color=XRAY,
        ))
        self.add(tag, badge, stack3d, ring_ind)
        self.play(FadeOut(badge, shift=DOWN * 0.12, scale=0.95), run_time=0.25)
        self.play(FadeIn(lad, shift=RIGHT * 0.10), run_time=0.40)

        self.at("x")
        self.play(FadeIn(lad.fill(0, "Map hidden insides from shadows")),
                  rot_t.animate.set_value(0.8), run_time=0.55)

        self.at("microtomography")
        self.play(FadeIn(lad.fill(1, "Angled shadows rebuild 3D slices")),
                  rot_t.animate.set_value(2.0), run_time=0.65)

        self.at("angled")
        self.play(FadeIn(lad.fill(2, "Compare intact scans before cutting")),
                  rot_t.animate.set_value(3.4), run_time=0.65)

        self.at("into")
        self.play(FadeIn(lad.fill(3, "Controls catch artifacts; know limits")),
                  rot_t.animate.set_value(TAU), run_time=1.2)
        self.finish()


class S14End(EndCard):
    LINE = "X-ray microtomography turns angled shadows into\n3D maps without cutting a specimen open."
