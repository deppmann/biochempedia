"""
COLOUR MAP (one colour per concept throughout the film):
  TEAL   (#3FB8C0) = target protein
  GRAY   (#8B93A1) = other proteins / structural dish walls / neutral guides
  ORANGE (#FF862F) = inhibitor (drug or custom plug)
  WHITE  (#E8EAF0) = rinse or carrier liquid / stimulus arrow
  GOLD   (#D4A843) = triggered response (and ladder current-rung marker)
  BLUE   (#5B8DEF) = resting baseline (distinct cobalt blue vs cyan-teal target)
  GREEN  (#83C167) = known target activity (positive control)
  RED    (#FC6255) = dashed only, for an unexpected control outcome

ONE WORLD CARRIED FROM SCENE TO SCENE:
  A schematic cross-section of a culture dish of living cells containing cycling geometric
  proteins (one TEAL target with a matching binding notch, GRAY neighbors), plus its live
  response / baseline traces and normalized 0%-100% bar chart.

PER-SCENE MOTION (what changes on screen and what drives it):
  s00_g7_hook      : Stimulus pulse triggers dish response pulse; zooms into one cell with cycling proteins driven by rate updaters; '?' chip appears.
  s01_title        : Standard TitleCard.
  s02_g7_plug      : ORANGE plug drifts along a curve into the TEAL notch; TEAL angular velocity decelerates to 0 while GRAY proteins keep cycling; '?' response pulse appears.
  s03_hs_inhibitor : Badge hops to High school; seeded inhibitor shapes bind mostly TEAL and briefly touch GRAY; dose slider tracker varies concentration down then up.
  s04_hs_deliver   : Drug drops into dish slowing TEAL proteins; stopwatch hand sweeps; fresh WHITE liquid washes in, drug dilutes and detaches, TEAL resumes cycling.
  s05_hs_uses      : ORANGE inhibitor feeds three clause-synced icons: dimming tissue slice, pathway dish with grayed arrow, well plate and vial.
  s06_col_readout  : Badge hops to College; live scrolling baseline+response trace builds; normalized GOLD/BLUE bars rise to 100%; ghost outlines lower both and restore.
  s07_col_predict  : Bar trackers drop Inhibitor A to (10%, 98%) with dashed washout arrow and Inhibitor B to (15%, 15%); question appears.
  s08_pause        : PredictPause holds exact S07 chart + question with 4.5 s countdown ring.
  s09_col_answer   : Sequential subtraction callouts replace each other beside A GOLD, A BLUE, and B bars; washout arrow extends; controls chip appears.
  s10_grad_controls: Badge hops to Graduate; four sequential controls animate in the dish + response bar (carrier, off-target, unrelated plug, resistant target + red failure flicker).
  s11_grad_negative: Flat 100% 'no change' bar with 3 chips; GREEN positive-control dial needle sweeps 100%->15% (with brief red unverified flicker); 'drug failed' dims; 'enough alone?' appears.
  s12_grad_enabled : ORANGE inhibitor feeds three clause-synced schematic vignettes with computed curves: ion channel currents, synaptic plasticity, programmed cell death.
  s13_close        : Full HopLadder at left fills four rungs on speech cues beside summary dish, A bars, and checked GREEN control gauge.
  s14_end          : Standard EndCard with exact endLine.
"""
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# Override BLUE to a clear cobalt blue so it is unmistakably distinct from TEAL (#3FB8C0).
BLUE = "#5B8DEF"
INHIB = "#FF862F"      # ORANGE = inhibitor
OTHER = "#8B93A1"      # GRAY = other proteins
CARRIER = "#E8EAF0"    # pale WHITE = rinse / carrier / stimulus
LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ level badge
def level_badge(level_index):
    """Mini hop ladder in top-left box x in [-6.3, -3.6], y in [1.7, 3.5].
    Four rungs bottom-to-top: Grade 7, High school, College, Graduate.
    """
    x = -6.02
    y0 = 2.02
    sp = 0.40
    half = 0.21
    top = y0 + 3 * sp
    rails = VGroup(*[
        Line([x + s * half, y0 - 0.16, 0], [x + s * half, top + 0.28, 0], color=TEXT, stroke_width=3)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y0 + i * sp, 0], [x + half, y0 + i * sp, 0], color=TEXT, stroke_width=4)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    ry = y0 + level_index * sp
    gold_rung = Line([x - half * 0.9, ry, 0], [x + half * 0.9, ry, 0], color=GOLD, stroke_width=5)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True
    hexm = hex_mascot(0.42)
    hexm.move_to([x, ry + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True
    label = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    fit(label, max_w=2.05)
    label.move_to([x + half + 0.18, y0 + 1.5 * sp, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold_rung, hexm, label)
    g.rails, g.rungs, g.gold_rung, g.hex, g.label = rails, rungs, gold_rung, hexm, label
    g.x, g.y0, g.sp, g.half, g.idx = x, y0, sp, half, level_index
    return g


def hop_badge(scene, badge, new_idx, run_time=0.6):
    """Animate Hex hopping up one rung, gold moving up, label swapping, subtle pop once."""
    ny = badge.y0 + new_idx * badge.sp
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_idx], size=30, color=GOLD, weight=BOLD)
    fit(new_label, max_w=2.05)
    new_label.move_to([badge.x + badge.half + 0.18, badge.y0 + 1.5 * badge.sp, 0], aligned_edge=LEFT)
    target_hex = np.array([badge.x, ny + badge.hex.height / 2 + 0.03, 0])
    badge.idx = new_idx
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold_rung.animate.move_to([badge.x, ny, 0]),
        FadeOut(old_label, run_time=run_time * 0.4),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(old_label)
    scene.remove(old_label)
    scene.play(
        badge.animate.scale(1.12),
        run_time=0.16,
        rate_func=there_and_back,
    )
    badge.add(new_label)
    badge.label = new_label
    scene.play(FadeIn(new_label, run_time=0.22))


# ------------------------------------------------------------------ shared schematic builders
def make_dish(center=ORIGIN, w=5.6, h=2.5, fluid_color=CARRIER, fluid_opacity=0.10):
    """Schematic cross-section of a culture dish (rounded U-shape)."""
    c = np.array(center, dtype=float)
    hw, hh = w / 2, h / 2
    fluid = RoundedRectangle(
        corner_radius=0.18, width=w - 0.16, height=h * 0.68,
        stroke_width=0, fill_color=fluid_color, fill_opacity=fluid_opacity,
    ).move_to(c + DOWN * (hh * 0.24))
    wall = VMobject(stroke_color=OTHER, stroke_width=5, fill_opacity=0)
    pts = [
        c + LEFT * hw + UP * (hh * 0.85),
        c + LEFT * hw + DOWN * (hh * 0.82),
        c + LEFT * (hw - 0.22) + DOWN * hh,
        c + RIGHT * (hw - 0.22) + DOWN * hh,
        c + RIGHT * hw + DOWN * (hh * 0.82),
        c + RIGHT * hw + UP * (hh * 0.85),
    ]
    wall.set_points_as_corners(pts)
    rim = Line(c + LEFT * (hw + 0.14) + UP * (hh * 0.85), c + LEFT * (hw - 0.02) + UP * (hh * 0.85), color=OTHER, stroke_width=5)
    rim_r = Line(c + RIGHT * (hw - 0.02) + UP * (hh * 0.85), c + RIGHT * (hw + 0.14) + UP * (hh * 0.85), color=OTHER, stroke_width=5)
    g = VGroup(fluid, wall, rim, rim_r)
    g.fluid, g.wall = fluid, wall
    return g


def make_target_protein(center=ORIGIN, r=0.58, resistant=False):
    """TEAL geometric target protein with a clean binding notch (no molecular structure)."""
    if not resistant:
        # Disc with a trapezoid notch on the right side (angle ~ 0)
        angles = np.linspace(0.42, TAU - 0.42, 34)
        pts = [np.array([r * np.cos(a), r * np.sin(a), 0]) for a in angles]
        pts.append(np.array([r * 0.46, -r * 0.22, 0]))
        pts.append(np.array([r * 0.46, r * 0.22, 0]))
    else:
        # Reshaped site: outward angled bump blocks plug docking
        angles = np.linspace(0.42, TAU - 0.42, 34)
        pts = [np.array([r * np.cos(a), r * np.sin(a), 0]) for a in angles]
        pts.append(np.array([r * 0.96, -r * 0.14, 0]))
        pts.append(np.array([r * 1.12, 0.0, 0]))
        pts.append(np.array([r * 0.96, r * 0.14, 0]))
    body = Polygon(*pts, color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.22)
    core = Dot(ORIGIN, radius=r * 0.18, color=TEAL)
    g = VGroup(body, core).move_to(center)
    g.body = body
    return g


def make_other_protein(center=ORIGIN, r=0.46, kind=0):
    """GRAY geometric protein shapes distinct from the notched TEAL target."""
    if kind % 3 == 0:
        body = RoundedRectangle(corner_radius=0.14, width=r * 1.9, height=r * 1.5, color=OTHER, stroke_width=3.5, fill_color=OTHER, fill_opacity=0.20)
    elif kind % 3 == 1:
        body = RegularPolygon(n=5, radius=r, color=OTHER, stroke_width=3.5, fill_color=OTHER, fill_opacity=0.20)
    else:
        body = Ellipse(width=r * 2.0, height=r * 1.4, color=OTHER, stroke_width=3.5, fill_color=OTHER, fill_opacity=0.20)
    dot = Dot(ORIGIN, radius=r * 0.15, color=OTHER)
    return VGroup(body, dot).move_to(center)


def make_plug(center=ORIGIN, scale=1.0, variant=0):
    """ORANGE inhibitor shape: variant 0 = trapezoid plug, variant 1 = diamond/unrelated plug."""
    if variant == 0:
        pts = [
            np.array([-0.26, -0.17, 0]),
            np.array([0.16, -0.26, 0]),
            np.array([0.16, 0.26, 0]),
            np.array([-0.26, 0.17, 0]),
        ]
        m = Polygon(*pts, color=INHIB, stroke_width=3.5, fill_color=INHIB, fill_opacity=0.88)
    else:
        pts = [
            np.array([-0.28, 0.0, 0]),
            np.array([0.05, -0.28, 0]),
            np.array([0.24, -0.12, 0]),
            np.array([0.24, 0.12, 0]),
            np.array([0.05, 0.28, 0]),
        ]
        m = Polygon(*pts, color=INHIB, stroke_width=3.5, fill_color=INHIB, fill_opacity=0.88)
    return m.scale(scale).move_to(center)


def make_inhib_dot(center=ORIGIN, r=0.14):
    """Small ORANGE inhibitor capsule/pill icon for bulk scenes."""
    return RoundedRectangle(corner_radius=r * 0.6, width=r * 2.2, height=r * 1.3, color=INHIB, stroke_width=2.5, fill_color=INHIB, fill_opacity=0.85).move_to(center)


def make_stopwatch(center=ORIGIN, r=0.72):
    """Plain stopwatch with no numbers and a sweep hand."""
    c = np.array(center, dtype=float)
    face = Circle(radius=r, color=TEXT, stroke_width=4, fill_color=BG, fill_opacity=0.9).move_to(c)
    crown = RoundedRectangle(corner_radius=0.05, width=0.34, height=0.18, color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=0.6).next_to(face, UP, buff=0.04)
    ticks = VGroup(*[
        Line(c + (r - 0.14) * np.array([np.cos(a), np.sin(a), 0]), c + (r - 0.03) * np.array([np.cos(a), np.sin(a), 0]), color=OTHER, stroke_width=2.5)
        for a in np.linspace(0, TAU, 12, endpoint=False)
    ])
    hand = Line(c, c + UP * (r * 0.72), color=GOLD, stroke_width=4.5)
    pin = Dot(c, radius=0.06, color=TEXT)
    g = VGroup(crown, face, ticks, hand, pin)
    g.hand, g.c = hand, c
    return g


def attach_cycle(mob, rate_tracker, amp=0.22, freq=2.6, phase=0.0):
    """Continuous deterministic cycling rotation driven by rate_tracker (0 = stopped, 1 = active)."""
    state = {"t": phase}

    def upd(m, dt):
        r = rate_tracker.get_value()
        if abs(r) > 1e-4:
            d = r * amp * freq * np.cos(state["t"] * freq) * dt
            state["t"] += r * dt
            m.rotate(d)

    mob.add_updater(upd)
    return mob


def make_bar_chart(x0=0.8, x1=5.7, y0=-2.05, y1=1.65, ref_label="before drug", ref_buff=0.52):
    """0% to 100% percentage bar chart axes with dashed 'before drug' line at 100%."""
    y_axis = Line([x0, y0, 0], [x0, y1 + 0.25, 0], color=OTHER, stroke_width=3)
    x_axis = Line([x0, y0, 0], [x1, y0, 0], color=OTHER, stroke_width=3)
    y_ticks = VGroup()
    for val, txt in [(0, "0%"), (50, "50%"), (100, "100%")]:
        yy = y0 + (val / 100.0) * (y1 - y0)
        y_ticks.add(Line([x0 - 0.1, yy, 0], [x0, yy, 0], color=OTHER, stroke_width=3))
        y_ticks.add(T(txt, size=22, color=TEXT).next_to([x0 - 0.14, yy, 0], LEFT, buff=0.08))
    y100 = y1
    ref = DashedLine([x0, y100, 0], [x1, y100, 0], color=TEXT, stroke_width=2.5, dash_length=0.14)
    g = VGroup(y_axis, x_axis, y_ticks, ref)
    if ref_label:
        ref_lab = T(ref_label, size=22, color=TEXT).next_to([x1, y100, 0], UP, buff=ref_buff).align_to([x1, 0, 0], RIGHT)
        g.add(ref_lab)
        g.ref_lab = ref_lab
    g.x0, g.x1, g.y0, g.y1 = x0, x1, y0, y1
    return g


def live_bar(x_center, width, y0, y1, tracker, color, fmt="{:.0f}%", num_size=24):
    """Bar whose height and top percentage label are driven by a single ValueTracker (0..100)."""
    def _bar():
        v = float(np.clip(tracker.get_value(), 0.0, 100.0))
        h = max(0.03, (v / 100.0) * (y1 - y0))
        return Rectangle(width=width, height=h, stroke_color=color, stroke_width=2.5, fill_color=color, fill_opacity=0.82).move_to([x_center, y0 + h / 2, 0])

    def _lbl():
        v = float(np.clip(tracker.get_value(), 0.0, 100.0))
        h = max(0.03, (v / 100.0) * (y1 - y0))
        return M(fmt.format(v), size=num_size, color=color).move_to([x_center, y0 + h + 0.24, 0])

    return always_redraw(_bar), always_redraw(_lbl)


# ------------------------------------------------------------------ predict backdrop helper
def build_predict_state(a_resp=10.0, a_base=98.0, b_resp=15.0, b_base=15.0, wash_from=10.0):
    """Static/tracker builder for S07/S08/S09 so the pause matches the spoken scene exactly."""
    badge = level_badge(2)
    tag = chip("made-up test", GOLD, size=24, pad=0.14).move_to([-1.2, 3.05, 0])
    leg_r = VGroup(Square(side_length=0.22, color=GOLD, fill_color=GOLD, fill_opacity=0.85, stroke_width=1), T("response", size=22, color=GOLD)).arrange(RIGHT, buff=0.10)
    leg_b = VGroup(Square(side_length=0.22, color=BLUE, fill_color=BLUE, fill_opacity=0.85, stroke_width=1), T("baseline", size=22, color=BLUE)).arrange(RIGHT, buff=0.10)
    legend = VGroup(leg_r, leg_b).arrange(RIGHT, buff=0.32).move_to([2.25, 3.05, 0])

    chart = make_bar_chart(x0=-4.2, x1=4.8, y0=-1.65, y1=1.35, ref_buff=0.48)
    t_ar, t_ab = ValueTracker(a_resp), ValueTracker(a_base)
    t_br, t_bb = ValueTracker(b_resp), ValueTracker(b_base)

    bar_ar, lbl_ar = live_bar(-2.65, 0.90, chart.y0, chart.y1, t_ar, GOLD)
    bar_ab, lbl_ab = live_bar(-1.55, 0.90, chart.y0, chart.y1, t_ab, BLUE)
    bar_br, lbl_br = live_bar(1.85, 0.90, chart.y0, chart.y1, t_br, GOLD)
    bar_bb, lbl_bb = live_bar(2.95, 0.90, chart.y0, chart.y1, t_bb, BLUE)

    icon_a = make_inhib_dot(r=0.12)
    name_a = T("Inhibitor A", size=26, color=TEXT)
    tag_a = VGroup(icon_a, name_a).arrange(RIGHT, buff=0.14).move_to([-2.10, -2.18, 0])

    icon_b = make_inhib_dot(r=0.12)
    name_b = T("Inhibitor B", size=26, color=TEXT)
    tag_b = VGroup(icon_b, name_b).arrange(RIGHT, buff=0.14).move_to([2.40, -2.18, 0])

    # Neutral dashed washout arrow from A's GOLD bar (10%) toward 100%
    h_ar = max(0.03, (wash_from / 100.0) * (chart.y1 - chart.y0))
    wash_arrow = DashedLine([-2.65, chart.y0 + h_ar + 0.44, 0], [-2.65, chart.y1 - 0.14, 0], color=TEXT, stroke_width=3, dash_length=0.12)
    wash_tip = Triangle(color=TEXT, fill_color=TEXT, fill_opacity=1, stroke_width=0).scale(0.11).move_to([-2.65, chart.y1 - 0.08, 0])
    wash_lbl = T("washout", size=22, color=TEXT).next_to(wash_arrow, LEFT, buff=0.12)
    wash_grp = VGroup(wash_arrow, wash_tip, wash_lbl)

    stag = scope_tag("schematic")
    grp = VGroup(badge, tag, legend, chart, bar_ar, lbl_ar, bar_ab, lbl_ab, bar_br, lbl_br, bar_bb, lbl_bb, tag_a, tag_b, wash_grp, stag)
    return grp, dict(
        badge=badge, tag=tag, chart=chart,
        t_ar=t_ar, t_ab=t_ab, t_br=t_br, t_bb=t_bb,
        bars=VGroup(bar_ar, bar_ab, bar_br, bar_bb),
        lbls=VGroup(lbl_ar, lbl_ab, lbl_br, lbl_bb),
        wash_grp=wash_grp, tag_a=tag_a, tag_b=tag_b, legend=legend, stag=stag,
    )


# ================================================================== SCENES
class S00G7Hook(SpokenScene):
    def construct(self):
        dish = make_dish(center=[0, -1.05, 0], w=6.8, h=3.0, fluid_color=CARRIER, fluid_opacity=0.11)
        # Small resting living cells on bottom of dish
        cells = VGroup()
        for cx, cy, cr in [(-2.0, -1.88, 0.34), (-0.95, -1.85, 0.38), (0.05, -1.82, 0.42), (1.15, -1.86, 0.36), (2.1, -1.90, 0.32)]:
            cells.add(Ellipse(width=cr * 2.2, height=cr * 1.4, color=TEXT, stroke_width=2.5, fill_color=TEAL, fill_opacity=0.10).move_to([cx, cy, 0]))
        dish_lbl = T("living cells", size=28, color=TEXT).next_to(dish, DOWN, buff=0.22)
        stag = scope_tag("schematic")
        self.add(dish, cells, dish_lbl, stag)

        # Gentle living cell breathing-scale while narrating dish
        t_dish = ValueTracker(0.0)
        self.play(t_dish.animate.set_value(1.0), run_time=1.0)

        self.at("something around it changes")
        stim_arrow = Arrow([0, 2.5, 0], [0, 0.52, 0], color=CARRIER, stroke_width=8, max_tip_length_to_length_ratio=0.22)
        stim_lbl = T("stimulus", size=28, color=CARRIER).next_to(stim_arrow, RIGHT, buff=0.18)
        self.play(GrowArrow(stim_arrow), FadeIn(stim_lbl), run_time=0.65)

        # Gold response pulse expanding from dish
        pulse_arc = Arc(radius=1.2, start_angle=0.18 * PI, angle=0.64 * PI, arc_center=[0, -1.5, 0], color=GOLD, stroke_width=7)
        resp_lbl = T("response", size=32, color=GOLD, weight=BOLD).move_to([2.9, 1.35, 0])
        self.play(
            Create(pulse_arc),
            pulse_arc.animate.scale(2.35).set_stroke(opacity=0.25),
            FadeIn(resp_lbl, shift=UP * 0.12),
            run_time=1.25,
        )
        self.play(FadeOut(stim_arrow), FadeOut(stim_lbl), FadeOut(pulse_arc), FadeOut(resp_lbl), run_time=0.35)

        # Zoom smoothly into one schematic cell filled with cycling proteins (1 TEAL, 3 GRAY)
        self.at("How can scientists")
        cell_ring = RoundedRectangle(corner_radius=1.55, width=8.6, height=4.6, color=TEXT, stroke_width=4, fill_color=BG, fill_opacity=0.95).move_to([0, -0.1, 0])
        rate = ValueTracker(1.0)
        p_teal = attach_cycle(make_target_protein([-1.6, 0.35, 0], r=0.82), rate, amp=0.28, freq=2.4, phase=0.0)
        p_g1 = attach_cycle(make_other_protein([1.65, 0.65, 0], r=0.62, kind=0), rate, amp=0.24, freq=2.1, phase=1.1)
        p_g2 = attach_cycle(make_other_protein([1.2, -1.05, 0], r=0.58, kind=1), rate, amp=0.26, freq=2.8, phase=2.3)
        p_g3 = attach_cycle(make_other_protein([-1.9, -1.15, 0], r=0.55, kind=2), rate, amp=0.22, freq=2.2, phase=3.5)
        lbl_teal = T("target", size=26, color=TEAL).next_to(p_teal, UP, buff=0.14)
        lbl_other = T("other proteins", size=26, color=OTHER).next_to(p_g1, UP, buff=0.14)
        cell_grp = VGroup(cell_ring, p_teal, p_g1, p_g2, p_g3, lbl_teal, lbl_other)

        self.play(
            FadeOut(dish), FadeOut(cells), FadeOut(dish_lbl),
            FadeIn(cell_ring, scale=0.45),
            FadeIn(p_teal, scale=0.45), FadeIn(p_g1, scale=0.45), FadeIn(p_g2, scale=0.45), FadeIn(p_g3, scale=0.45),
            FadeIn(lbl_teal), FadeIn(lbl_other),
            run_time=1.0,
        )

        self.at("which proteins that response needs")
        qchip = chip("?", GOLD, size=48, pad=0.26, fill_opacity=0.22).move_to([0.0, 0.05, 0])
        self.play(FadeIn(qchip, scale=0.6), run_time=0.5)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Pharmacological Blockade, From Custom Plug to Controls"


class S02G7Plug(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = scope_tag("schematic")

        cell_ring = RoundedRectangle(corner_radius=1.55, width=7.2, height=4.4, color=TEXT, stroke_width=4, fill_color=BG, fill_opacity=0.95).move_to([-0.25, -0.35, 0])
        rate_teal = ValueTracker(1.0)
        rate_gray = ValueTracker(1.0)
        # Put TEAL target with its right-hand notch wide open facing the right side of the cell
        p_teal = attach_cycle(make_target_protein([0.20, 0.38, 0], r=0.84), rate_teal, amp=0.24, freq=2.6, phase=0.2)
        p_g1 = attach_cycle(make_other_protein([-2.15, 0.72, 0], r=0.58, kind=0), rate_gray, amp=0.25, freq=2.4, phase=1.0)
        p_g2 = attach_cycle(make_other_protein([-2.05, -1.20, 0], r=0.54, kind=1), rate_gray, amp=0.25, freq=2.7, phase=2.0)
        p_g3 = attach_cycle(make_other_protein([0.25, -1.75, 0], r=0.48, kind=2), rate_gray, amp=0.22, freq=2.2, phase=3.1)
        self.add(badge, stag, cell_ring, p_teal, p_g1, p_g2, p_g3)

        self.at("pharmacological blockade")
        head = T("pharmacological blockade", size=34, color=TEXT, weight=BOLD).move_to([0.9, 2.75, 0])
        self.play(FadeIn(head, shift=DOWN * 0.12), run_time=0.6)

        self.at("custom plug")
        # Enter cleanly from the RIGHT directly into the open right-hand notch (never crossing the cell wall or protein body)
        plug = make_plug([2.15, 0.38, 0], scale=1.42, variant=0)
        plug_lbl = always_redraw(lambda: T("custom plug", size=26, color=INHIB, weight=BOLD).next_to(plug, DOWN, buff=0.58))
        self.play(FadeIn(plug, shift=LEFT * 0.2), FadeIn(plug_lbl), run_time=0.55)
        self.play(
            plug.animate.move_to(p_teal.get_center() + RIGHT * 0.62),
            run_time=1.35,
            rate_func=smooth,
        )
        # Convert to static label at the exact docked position (no jump, no vanish)
        docked_lbl = T("custom plug", size=26, color=INHIB, weight=BOLD).next_to(plug, DOWN, buff=0.58)
        plug_lbl.clear_updaters()
        self.remove(plug_lbl)
        self.add(docked_lbl)

        self.at("stops that protein working")
        self.play(rate_teal.animate.set_value(0.0), run_time=0.8)
        stopped_lbl = T("stopped", size=26, color=INHIB, weight=BOLD).next_to(p_teal, UP, buff=0.12)
        self.play(FadeIn(stopped_lbl), run_time=0.35)

        self.at("whether the response changes")
        mini_dish = make_dish([4.95, -1.05, 0], w=2.2, h=1.05, fluid_color=CARRIER, fluid_opacity=0.12)
        resp_arc = Arc(radius=0.85, start_angle=0.18 * PI, angle=0.64 * PI, arc_center=[4.95, -0.75, 0], color=GOLD, stroke_width=6)
        resp_lbl = T("response", size=28, color=GOLD, weight=BOLD).move_to([4.95, 0.52, 0])
        resp_q = chip("?", GOLD, size=38, pad=0.18).move_to([4.95, 1.38, 0])
        self.play(FadeIn(mini_dish), Create(resp_arc), FadeIn(resp_lbl), FadeIn(resp_q), run_time=0.9)
        self.finish()


class S03HsInhibitor(SpokenScene):
    def construct(self):
        badge = level_badge(0)   # starts at Grade 7, hops to High school on "a selective inhibitor"
        stag = scope_tag("schematic")

        # Enlarged proteins: TEAL target on left, 2 GRAY neighbors on right
        rate_teal = ValueTracker(1.0)
        rate_g1 = ValueTracker(1.0)
        rate_g2 = ValueTracker(1.0)
        p_teal = attach_cycle(make_target_protein([-2.35, -0.1, 0], r=1.05), rate_teal, amp=0.32, freq=3.2, phase=0.0)
        p_g1 = attach_cycle(make_other_protein([1.65, 0.72, 0], r=0.72, kind=0), rate_g1, amp=0.30, freq=2.8, phase=1.3)
        p_g2 = attach_cycle(make_other_protein([2.45, -1.15, 0], r=0.68, kind=1), rate_g2, amp=0.30, freq=3.0, phase=2.4)
        lbl_t = T("target protein", size=28, color=TEAL, weight=BOLD).next_to(p_teal, DOWN, buff=0.22)
        lbl_o = T("other proteins", size=26, color=OTHER).next_to(p_g1, UP, buff=0.18)
        self.add(badge, stag, p_teal, p_g1, p_g2, lbl_t, lbl_o)

        self.at("a selective inhibitor")
        hop_badge(self, badge, 1, run_time=0.6)

        rng = np.random.default_rng(7)
        inh_lbl = T("selective inhibitor", size=28, color=INHIB, weight=BOLD).move_to([0.9, 2.75, 0])
        self.play(FadeIn(inh_lbl), run_time=0.4)

        # Single continuous inhibitor pool driven by dose tracker (smooth opacity + drift + site binding)
        dose = ValueTracker(0.0)
        # (start_pos, bound_pos, threshold, is_site_bound)
        dot_specs = [
            # Always bound to TEAL target even at lowest dose
            (np.array([-1.65, 1.35, 0]), np.array([-1.58, -0.10, 0]), 0.04, True),    # TEAL notch
            (np.array([-3.75, 1.15, 0]), np.array([-3.18, 0.32, 0]), 0.12, True),    # TEAL upper-left edge
            (np.array([-1.55, 1.55, 0]), np.array([-1.85, 0.85, 0]), 0.20, True),    # TEAL top edge
            # Free / mid-dose pool
            (np.array([-2.95, 1.65, 0]), np.array([-2.85, 1.25, 0]), 0.34, False),
            (np.array([-0.25, 0.95, 0]), np.array([-0.25, 0.35, 0]), 0.42, False),
            (np.array([0.45, -1.65, 0]), np.array([0.55, -0.95, 0]), 0.48, False),
            # High-dose off-target binding directly ON gray protein sites
            (np.array([0.65, 1.35, 0]),  np.array([1.22, 0.68, 0]),  0.56, True),    # G1 left site
            (np.array([2.55, 1.55, 0]),  np.array([2.10, 0.82, 0]),  0.64, True),    # G1 right site
            (np.array([1.25, -1.75, 0]), np.array([1.95, -1.12, 0]), 0.70, True),    # G2 left site
            (np.array([3.55, -0.55, 0]), np.array([2.92, -1.05, 0]), 0.76, True),    # G2 right site
            (np.array([1.65, -0.15, 0]), np.array([1.65, 0.24, 0]),  0.82, True),    # G1 bottom site
            (np.array([2.75, -1.85, 0]), np.array([2.45, -1.60, 0]), 0.88, True),    # G2 bottom site
        ]
        phases = rng.uniform(0, TAU, size=len(dot_specs))
        inh_dots = VGroup()
        for (start_p, bind_p, th, is_bound), ph in zip(dot_specs, phases):
            d = make_inhib_dot(start_p, r=0.14)
            d.set_opacity(0.0)
            d._t = 0.0

            def _make_upd(sp, bp, th_v, bound_flag, ph_v):
                def _u(m, dt):
                    m._t += dt
                    dv = dose.get_value()
                    # Smooth fade-and-slide transition over a 0.14 dose band (no instant popping)
                    frac = float(np.clip((dv - th_v) / 0.14, 0.0, 1.0))
                    m.set_opacity(0.92 * frac)
                    pos = sp * (1.0 - frac) + bp * frac
                    drift_amp = 0.03 if (bound_flag and frac > 0.85) else 0.12
                    m.move_to(pos + np.array([
                        drift_amp * np.sin(m._t * 2.0 + ph_v),
                        drift_amp * np.cos(m._t * 1.6 + ph_v),
                        0.0,
                    ]))
                return _u

            d.add_updater(_make_upd(start_p, bind_p, th, is_bound, ph))
            inh_dots.add(d)
        self.add(inh_dots)

        # Bring dose up to mid so selective binding settles onto TEAL and its activity slows
        self.play(dose.animate.set_value(0.52), rate_teal.animate.set_value(0.22), run_time=1.35)

        # Occasional brief visit to a GRAY protein site: lands and leaves
        touch_dot = make_inhib_dot([0.1, 1.25, 0], r=0.14)
        touch_dot.set_opacity(0.0)
        self.add(touch_dot)
        self.play(
            touch_dot.animate.move_to(p_g1.get_center() + LEFT * 0.42).set_opacity(0.92),
            run_time=0.75,
        )
        self.play(rate_g1.animate.set_value(0.45), run_time=0.35)
        self.play(
            touch_dot.animate.move_to([0.0, 1.65, 0]).set_opacity(0.0),
            rate_g1.animate.set_value(1.0),
            run_time=0.75,
        )
        self.remove(touch_dot)

        # Dose slider along bottom
        sx0, sx1, sy = -3.4, 3.4, -2.75
        track = Line([sx0, sy, 0], [sx1, sy, 0], color=OTHER, stroke_width=6)
        sl_low = T("low", size=22, color=TEXT).next_to([sx0, sy, 0], LEFT, buff=0.16)
        sl_high = T("high", size=22, color=TEXT).next_to([sx1, sy, 0], RIGHT, buff=0.16)
        sl_lbl = T("dose (schematic)", size=24, color=INHIB).next_to(track, DOWN, buff=0.28)
        thumb = always_redraw(lambda: Dot([sx0 + dose.get_value() * (sx1 - sx0), sy, 0], radius=0.18, color=INHIB, stroke_color=TEXT, stroke_width=2.5))
        self.play(Create(track), FadeIn(sl_low), FadeIn(sl_high), FadeIn(sl_lbl), FadeIn(thumb), run_time=0.5)

        self.at("lowest dose that works")
        self.play(dose.animate.set_value(0.24), rate_teal.animate.set_value(0.18), run_time=1.3)

        self.at("higher doses")
        self.play(dose.animate.set_value(0.98), rate_g1.animate.set_value(0.24), rate_g2.animate.set_value(0.24), run_time=1.6)
        self.finish()


class S04HsDeliver(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")

        dish = make_dish(center=[-1.15, -0.55, 0], w=6.8, h=3.1, fluid_color=CARRIER, fluid_opacity=0.10)
        rate_t = ValueTracker(1.0)
        targets = VGroup(
            attach_cycle(make_target_protein([-3.1, -1.05, 0], r=0.58), rate_t, amp=0.25, freq=2.6, phase=0.0),
            attach_cycle(make_target_protein([-1.15, -1.05, 0], r=0.58), rate_t, amp=0.25, freq=2.4, phase=1.4),
            attach_cycle(make_target_protein([0.8, -1.05, 0], r=0.58), rate_t, amp=0.25, freq=2.8, phase=2.6),
        )
        t_lbl = T("target proteins", size=26, color=TEAL).next_to(dish, DOWN, buff=0.20)
        self.add(badge, stag, dish, targets, t_lbl)

        self.at("where the target is")
        drop_lbl = T("add inhibitor", size=28, color=INHIB, weight=BOLD).move_to([-1.15, 2.25, 0])
        bound_drugs = VGroup(*[make_inhib_dot(t.get_center() + UP * 1.95, r=0.14) for t in targets])
        free_drugs = VGroup(*[
            make_inhib_dot([x, 1.35 + y, 0], r=0.12)
            for x, y in [(-3.6, 0.2), (-2.2, 0.35), (-0.3, 0.15), (0.35, 0.45), (1.45, 0.1)]
        ])
        self.play(FadeIn(drop_lbl), FadeIn(bound_drugs), FadeIn(free_drugs), run_time=0.5)
        self.play(
            *[d.animate.move_to(t.get_center() + RIGHT * 0.42) for d, t in zip(bound_drugs, targets)],
            *[d.animate.shift(DOWN * 1.85) for d in free_drugs],
            dish.fluid.animate.set_fill(INHIB, opacity=0.12),
            rate_t.animate.set_value(0.05),
            run_time=1.8,
        )

        self.at("within minutes")
        sw = make_stopwatch([4.5, -0.3, 0], r=0.82)
        self.play(FadeIn(sw), run_time=0.45)
        self.play(Rotate(sw.hand, angle=-TAU * 0.85, about_point=sw.c), run_time=2.3, rate_func=linear)

        self.at("wash out")
        wash_lbl = T("washout", size=32, color=CARRIER, weight=BOLD).move_to([-1.15, 2.25, 0])
        rinse_arrow = Arrow([-4.9, 1.2, 0], [-3.7, 0.2, 0], color=CARRIER, stroke_width=7, max_tip_length_to_length_ratio=0.25)
        self.play(swap(drop_lbl, wash_lbl, run_time=0.6), GrowArrow(rinse_arrow), run_time=0.6)
        # Fresh pale WHITE liquid replaces fluid and dilutes free drug upward INSIDE the dish walls
        free_drifts = [
            np.array([0.25, 0.55, 0]),
            np.array([0.15, 0.65, 0]),
            np.array([0.20, 0.50, 0]),
            np.array([0.10, 0.60, 0]),
            np.array([-0.15, 0.58, 0]),
        ]
        self.play(
            dish.fluid.animate.set_fill(CARRIER, opacity=0.20),
            LaggedStart(
                *[d.animate.shift(vec).set_opacity(0.0) for d, vec in zip(free_drugs, free_drifts)],
                lag_ratio=0.15,
            ),
            run_time=1.5,
        )
        # Bound drug detaches organically, staggered one by one, and TEAL proteins resume cycling
        detach_vecs = [
            np.array([0.22, 0.95, 0]),
            np.array([-0.18, 1.05, 0]),
            np.array([0.12, 0.88, 0]),
        ]
        self.play(
            LaggedStart(
                *[d.animate.shift(vec).set_opacity(0.0) for d, vec in zip(bound_drugs, detach_vecs)],
                lag_ratio=0.35,
            ),
            rate_t.animate.set_value(1.0),
            run_time=2.0,
        )
        self.play(FadeOut(rinse_arrow), Rotate(sw.hand, angle=-TAU * 0.35, about_point=sw.c), run_time=0.9, rate_func=linear)
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        inhib_icon = make_plug([-4.55, -0.35, 0], scale=1.45, variant=0)
        inhib_lbl = T("inhibitor", size=26, color=INHIB, weight=BOLD).next_to(inhib_icon, DOWN, buff=0.20)
        self.add(badge, inhib_icon, inhib_lbl)

        # Row 1: neuroscientist (tissue slice with one region dimming)
        self.at("neuroscientists")
        slice_outer = RoundedRectangle(corner_radius=0.35, width=1.65, height=1.05, color=TEXT, stroke_width=3, fill_color=TEAL, fill_opacity=0.14).move_to([0.35, 1.85, 0])
        region_dim = Ellipse(width=0.62, height=0.48, color=GOLD, stroke_width=2.5, fill_color=GOLD, fill_opacity=0.65).move_to([0.55, 1.85, 0])
        l1 = T("neuroscientist", size=28, color=TEXT).move_to([3.35, 1.85, 0], aligned_edge=LEFT)
        a1 = Arrow([-3.75, -0.05, 0], [-0.65, 1.85, 0], color=INHIB, stroke_width=4, buff=0.1)
        self.play(GrowArrow(a1), FadeIn(slice_outer), FadeIn(region_dim), FadeIn(l1), run_time=0.6)
        self.play(region_dim.animate.set_fill(OTHER, opacity=0.20).set_stroke(OTHER), run_time=0.8)

        # Row 2: cell biologist (culture dish with branching pathway arrows, one grayed)
        self.at("cell biologists")
        d2 = make_dish([0.35, -0.25, 0], w=1.85, h=0.95, fluid_color=CARRIER, fluid_opacity=0.10)
        p_a = Arrow([-0.25, -0.28, 0], [0.22, -0.28, 0], color=TEAL, stroke_width=4, buff=0.04, max_tip_length_to_length_ratio=0.35)
        p_b = Arrow([0.26, -0.22, 0], [0.85, 0.02, 0], color=TEAL, stroke_width=4, buff=0.04, max_tip_length_to_length_ratio=0.35)
        p_c = Arrow([0.26, -0.34, 0], [0.85, -0.56, 0], color=TEAL, stroke_width=4, buff=0.04, max_tip_length_to_length_ratio=0.35)
        l2 = T("cell biologist", size=28, color=TEXT).move_to([3.35, -0.25, 0], aligned_edge=LEFT)
        a2 = Arrow([-3.75, -0.35, 0], [-0.72, -0.25, 0], color=INHIB, stroke_width=4, buff=0.1)
        self.play(GrowArrow(a2), FadeIn(d2), FadeIn(p_a), FadeIn(p_b), FadeIn(p_c), FadeIn(l2), run_time=0.6)
        self.play(p_c.animate.set_color(OTHER).set_opacity(0.45), run_time=0.7)

        # Row 3: pharmacologist (multi-well plate beside sample vial)
        self.at("pharmacologists")
        plate = RoundedRectangle(corner_radius=0.10, width=1.15, height=0.82, color=TEXT, stroke_width=3, fill_color=BG, fill_opacity=0.9).move_to([0.05, -2.15, 0])
        wells = VGroup(*[
            Dot([-0.28 + i * 0.33, -2.0 + j * (-0.3), 0], radius=0.09, color=(INHIB if (i + j) % 2 == 0 else OTHER))
            for i in range(3) for j in range(2)
        ])
        vial = RoundedRectangle(corner_radius=0.08, width=0.36, height=0.78, color=TEXT, stroke_width=3, fill_color=INHIB, fill_opacity=0.45).move_to([0.95, -2.15, 0])
        l3 = T("pharmacologist", size=28, color=TEXT).move_to([3.35, -2.15, 0], aligned_edge=LEFT)
        a3 = Arrow([-3.75, -0.65, 0], [-0.72, -2.15, 0], color=INHIB, stroke_width=4, buff=0.1)
        self.play(GrowArrow(a3), FadeIn(plate), FadeIn(wells), FadeIn(vial), FadeIn(l3), run_time=0.7)
        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)   # starts High school, hops to College
        stag = scope_tag("schematic")

        # Left side: dish + live trace
        dish = make_dish([-3.45, 0.92, 0], w=3.2, h=1.28, fluid_color=CARRIER, fluid_opacity=0.10)
        p_t = make_target_protein([-3.45, 0.72, 0], r=0.38)
        self.add(badge, stag, dish, p_t)

        self.at("On our dish")
        hop_badge(self, badge, 2, run_time=0.6)

        # Trace axes below dish
        tx0, tx1, ty0, ty1 = -5.2, -1.5, -2.05, -0.58
        t_axis = VGroup(Line([tx0, ty0, 0], [tx1, ty0, 0], color=OTHER, stroke_width=2.5),
                        Line([tx0, ty0, 0], [tx0, ty1, 0], color=OTHER, stroke_width=2.5))
        base_line = Line([tx0, ty0 + 0.35, 0], [tx1, ty0 + 0.35, 0], color=BLUE, stroke_width=5)
        base_lbl = T("baseline", size=24, color=BLUE, weight=BOLD).move_to([(tx0 + tx1) / 2, ty0 - 0.32, 0])
        self.play(Create(t_axis), Create(base_line), FadeIn(base_lbl), run_time=1.0)

        self.at("triggered response")
        stim_x = -4.05
        stim_tick = Line([stim_x, ty0, 0], [stim_x, ty1 + 0.08, 0], color=CARRIER, stroke_width=3.5)
        stim_lbl = T("stimulus", size=22, color=CARRIER).move_to([stim_x - 0.10, ty1 + 0.25, 0], aligned_edge=RIGHT)

        def resp_fn(x):
            if x < stim_x:
                return ty0 + 0.35
            dx = x - stim_x
            return ty0 + 0.35 + 1.05 * np.exp(-((dx - 0.55) / 0.42) ** 2)

        xs = np.linspace(stim_x, tx1, 70)
        resp_curve = VMobject(stroke_color=GOLD, stroke_width=5, fill_opacity=0)
        resp_curve.set_points_as_corners([[x, resp_fn(x), 0] for x in xs])
        resp_lbl = T("triggered response", size=24, color=GOLD, weight=BOLD).move_to([stim_x + 0.72, -0.32, 0], aligned_edge=LEFT)
        self.play(Create(stim_tick), FadeIn(stim_lbl), Create(resp_curve), FadeIn(resp_lbl), run_time=1.3)

        self.at("Set each reading")
        chart = make_bar_chart(x0=0.85, x1=5.7, y0=-2.05, y1=1.45, ref_buff=0.50)
        t_resp = ValueTracker(0.0)
        t_base = ValueTracker(0.0)
        bar_r, lbl_r = live_bar(2.35, 1.15, chart.y0, chart.y1, t_resp, GOLD)
        bar_b, lbl_b = live_bar(4.25, 1.15, chart.y0, chart.y1, t_base, BLUE)
        name_r = T("response", size=24, color=GOLD).move_to([2.35, chart.y0 - 0.36, 0])
        name_b = T("baseline", size=24, color=BLUE).move_to([4.25, chart.y0 - 0.36, 0])
        self.play(Create(chart), FadeIn(name_r), FadeIn(name_b), run_time=0.6)
        self.add(bar_r, lbl_r, bar_b, lbl_b)

        # Arrows linking each trace to its own bar (clear of 'triggered response')
        link_r = Arrow([-2.4, -1.05, 0], [1.7, -0.75, 0], color=GOLD, stroke_width=3.5, buff=0.1)
        link_b = Arrow([-1.4, ty0 + 0.35, 0], [3.6, -1.7, 0], color=BLUE, stroke_width=3.5, buff=0.1)
        self.play(
            GrowArrow(link_r), GrowArrow(link_b),
            t_resp.animate.set_value(100.0),
            t_base.animate.set_value(100.0),
            run_time=1.9,
        )
        self.play(FadeOut(link_r), FadeOut(link_b), run_time=0.35)

        self.at("tend to lower both")
        ghost_r = DashedVMobject(Rectangle(width=1.15, height=(chart.y1 - chart.y0) * 0.35, color=TEXT, stroke_width=3).move_to([2.35, chart.y0 + (chart.y1 - chart.y0) * 0.175, 0]), num_dashes=18)
        ghost_b = DashedVMobject(Rectangle(width=1.15, height=(chart.y1 - chart.y0) * 0.35, color=TEXT, stroke_width=3).move_to([4.25, chart.y0 + (chart.y1 - chart.y0) * 0.175, 0]), num_dashes=18)
        self.play(t_resp.animate.set_value(35.0), t_base.animate.set_value(35.0), FadeIn(ghost_r), FadeIn(ghost_b), run_time=1.1)
        self.play(t_resp.animate.set_value(100.0), t_base.animate.set_value(100.0), FadeOut(ghost_r), FadeOut(ghost_b), run_time=1.0)
        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        grp, parts = build_predict_state(100.0, 100.0, 100.0, 100.0, wash_from=10.0)
        parts["wash_grp"].set_opacity(0.0)
        self.add(grp)

        self.at("inhibitor A drops")
        self.play(parts["t_ar"].animate.set_value(10.0), run_time=2.0)

        self.at("baseline holds")
        self.play(parts["t_ab"].animate.set_value(98.0), run_time=1.4)

        self.at("Washout restores")
        self.play(parts["wash_grp"].animate.set_opacity(1.0), run_time=1.2)

        self.at("Inhibitor B drops")
        self.play(parts["t_br"].animate.set_value(15.0), parts["t_bb"].animate.set_value(15.0), run_time=2.0)

        self.at("Which better supports")
        q = question_card("Which better supports a selective effect?", y=-3.08, size=30, max_w=10.6)
        self.play(FadeIn(q.question, shift=UP * 0.1), run_time=0.8)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Which better supports a selective effect?"
    SECONDS = 4.5
    CARD = {"y": -3.08, "size": 30, "max_w": 10.6}
    RING_AT = (6.0, -2.15, 0)

    def backdrop(self):
        grp, _ = build_predict_state(10.0, 98.0, 15.0, 15.0, wash_from=10.0)
        return grp


class S09ColAnswer(SpokenScene):
    def construct(self):
        grp, parts = build_predict_state(10.0, 98.0, 15.0, 15.0, wash_from=10.0)
        # Move 'before drug' cleanly below the right end of the 100% dashed line, away from B's brace and text
        parts["chart"].ref_lab.next_to([parts["chart"].x1, parts["chart"].y1, 0], DOWN, buff=0.14).align_to([parts["chart"].x1, 0, 0], RIGHT)
        self.add(grp)

        self.at("100 minus 10")
        c1 = M("100% − 10% = 90% drop", size=25, color=GOLD).move_to([-1.55, 2.22, 0])
        b1 = DashedLine([-3.25, parts["chart"].y0 + 0.1 * (parts["chart"].y1 - parts["chart"].y0), 0],
                        [-3.25, parts["chart"].y1, 0], color=GOLD, stroke_width=3, dash_length=0.1)
        self.play(Write(c1), Create(b1), run_time=1.8)

        self.at("100 minus 98")
        c2 = M("100% − 98% = 2%", size=25, color=BLUE).move_to([-1.55, 2.22, 0])
        self.play(FadeOut(c1), FadeOut(b1), run_time=0.35)
        self.play(Write(c2), run_time=1.2)

        self.at("B's 100 minus 15")
        y_b_top = parts["chart"].y0 + 0.15 * (parts["chart"].y1 - parts["chart"].y0) + 0.42
        drop_bl = DashedLine([1.85, y_b_top, 0], [1.85, parts["chart"].y1, 0], color=GOLD, stroke_width=2.5, dash_length=0.10)
        drop_br = DashedLine([2.95, y_b_top, 0], [2.95, parts["chart"].y1, 0], color=BLUE, stroke_width=2.5, dash_length=0.10)
        br = BraceBetweenPoints([1.40, 1.50, 0], [3.40, 1.50, 0], direction=UP, color=TEXT)
        c3 = M("100% − 15% = 85% (both)", size=24, color=TEXT).move_to([2.40, 2.38, 0])
        self.play(FadeOut(c2), run_time=0.35)
        self.play(Create(drop_bl), Create(drop_br), run_time=1.2)
        self.play(GrowFromCenter(br), Write(c3), run_time=1.4)

        self.at("broader effect")
        broad = T("broader effect", size=26, color=TEXT, weight=BOLD).move_to([2.40, -2.85, 0])
        self.play(FadeIn(broad, shift=UP * 0.10), run_time=0.6)

        self.at("reversibility")
        self.play(FadeOut(drop_bl), FadeOut(drop_br), FadeOut(br), FadeOut(c3), FadeOut(broad), run_time=0.45)
        wash_arrow, wash_tip, wash_lbl = parts["wash_grp"]
        # Clearly pulse A's dashed washout arrow twice in GOLD
        self.play(
            wash_arrow.animate.set_color(GOLD).set_stroke(width=5.5),
            wash_tip.animate.set_color(GOLD).scale(1.35),
            wash_lbl.animate.set_color(GOLD),
            run_time=0.40,
            rate_func=there_and_back,
        )
        self.play(
            wash_arrow.animate.set_color(GOLD).set_stroke(width=5.5),
            wash_tip.animate.set_color(GOLD).scale(1.35),
            wash_lbl.animate.set_color(GOLD),
            run_time=0.45,
            rate_func=there_and_back,
        )

        self.at("needs controls")
        nxt = chip("target? controls next", GOLD, size=28, pad=0.18).move_to([0.0, -3.05, 0])
        self.play(FadeIn(nxt, shift=UP * 0.12), run_time=0.6)
        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)   # starts College, hops to Graduate
        stag = scope_tag("schematic")

        dish = make_dish([-2.25, -0.55, 0], w=5.0, h=2.55, fluid_color=CARRIER, fluid_opacity=0.10)
        chart = make_bar_chart(x0=2.2, x1=5.75, y0=-1.8, y1=1.3)
        t_resp = ValueTracker(100.0)
        bar_r, lbl_r = live_bar(3.45, 0.90, chart.y0, chart.y1, t_resp, GOLD)
        bar_name = T("response", size=24, color=GOLD).move_to([3.45, chart.y0 - 0.36, 0])
        self.add(badge, stag, dish, chart, bar_r, lbl_r, bar_name)

        self.at("What could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # (1) Carrier only
        self.at("carrier liquid")
        h1 = T("1. carrier only", size=30, color=TEXT, weight=BOLD).move_to([0.5, 2.75, 0])
        rate1 = ValueTracker(1.0)
        p1 = attach_cycle(make_target_protein([-2.1, -0.75, 0], r=0.62), rate1, amp=0.25, freq=2.6)
        white_drop = Circle(radius=0.18, color=CARRIER, fill_color=CARRIER, fill_opacity=0.75, stroke_width=0).move_to([-2.1, 1.25, 0])
        self.play(FadeIn(h1), FadeIn(p1), FadeIn(white_drop), run_time=0.45)
        self.play(white_drop.animate.move_to([-2.1, -0.05, 0]).set_opacity(0.0), dish.fluid.animate.set_fill(CARRIER, opacity=0.22), run_time=0.95)
        # Brief dashed RED failure flicker
        fail_bar = DashedVMobject(Rectangle(width=0.90, height=(chart.y1 - chart.y0) * 0.25, color=RED, stroke_width=3.5).move_to([3.45, chart.y0 + (chart.y1 - chart.y0) * 0.125, 0]), num_dashes=16)
        self.play(FadeIn(fail_bar), run_time=0.35)
        self.play(FadeOut(fail_bar), run_time=0.45)

        # (2) Off-target effects
        self.at("Drugs can also hit")
        h2 = T("2. off-target effects", size=30, color=TEXT, weight=BOLD).move_to([0.5, 2.75, 0])
        p_g = make_other_protein([-0.75, -0.75, 0], r=0.50, kind=0)
        d_on_t = make_inhib_dot([-2.1 + 0.45, -0.75, 0], r=0.14)
        d_on_g = make_inhib_dot([-0.75, -0.25, 0], r=0.14)
        self.play(swap(h1, h2, run_time=0.5), p1.animate.shift(LEFT * 1.1), FadeIn(p_g), dish.fluid.animate.set_fill(CARRIER, opacity=0.10), run_time=0.5)
        d_on_t.move_to(p1.get_center() + RIGHT * 0.44)
        self.play(FadeIn(d_on_t), FadeIn(d_on_g), t_resp.animate.set_value(20.0), rate1.animate.set_value(0.1), run_time=0.9)

        # (3) Unrelated inhibitor
        self.at("unrelated inhibitor")
        h3 = T("3. unrelated inhibitor", size=30, color=TEXT, weight=BOLD).move_to([0.5, 2.75, 0])
        self.play(swap(h2, h3, run_time=0.5), FadeOut(p_g), FadeOut(d_on_g), FadeOut(d_on_t), p1.animate.move_to([-2.1, -0.75, 0]), t_resp.animate.set_value(100.0), rate1.animate.set_value(1.0), run_time=0.5)
        alt_plug = make_plug([-3.85, -0.75, 0], scale=1.05, variant=1)
        self.play(FadeIn(alt_plug), run_time=0.35)
        self.play(alt_plug.animate.move_to(p1.get_center() + RIGHT * 0.46), t_resp.animate.set_value(20.0), rate1.animate.set_value(0.1), run_time=1.0)

        # (4) Drug-resistant target
        self.at("drug-resistant target")
        h4 = T("4. drug-resistant target", size=30, color=TEXT, weight=BOLD).move_to([0.5, 2.75, 0])
        rate4 = ValueTracker(1.0)
        p_res = attach_cycle(make_target_protein([-2.1, -0.75, 0], r=0.62, resistant=True), rate4, amp=0.25, freq=2.7)
        res_drug = make_inhib_dot([-1.05, -0.20, 0], r=0.14)
        self.play(
            swap(h3, h4, run_time=0.5),
            FadeOut(p1), FadeOut(alt_plug),
            FadeIn(p_res), FadeIn(res_drug),
            t_resp.animate.set_value(100.0),
            run_time=0.7,
        )

        self.at("If it falls")
        fail_bar2 = DashedVMobject(Rectangle(width=0.85, height=(chart.y1 - chart.y0) * 0.25, color=RED, stroke_width=3.5).move_to([5.08, chart.y0 + (chart.y1 - chart.y0) * 0.125, 0]), num_dashes=16)
        fail_lbl = T("other\neffect?", size=22, color=RED, weight=BOLD, line_spacing=0.9).next_to(fail_bar2, UP, buff=0.16)
        self.play(FadeIn(fail_bar2), FadeIn(fail_lbl), run_time=0.55)
        self.finish()


class S11GradNegative(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")

        dish = make_dish([-3.55, -0.55, 0], w=3.85, h=2.2, fluid_color=CARRIER, fluid_opacity=0.10)
        p_t = make_target_protein([-3.55, -0.75, 0], r=0.54)
        plug = make_plug([-3.55 + 0.40, -0.75, 0], scale=0.88, variant=0)

        chart = make_bar_chart(x0=0.05, x1=2.25, y0=-1.75, y1=1.25, ref_buff=0.50)
        t_resp = ValueTracker(100.0)
        bar_r, lbl_r = live_bar(1.15, 1.0, chart.y0, chart.y1, t_resp, GOLD)
        no_chg = T("no change", size=26, color=GOLD, weight=BOLD).move_to([1.15, chart.y0 - 0.36, 0])
        self.add(badge, stag, dish, p_t, plug, chart, bar_r, lbl_r, no_chg)

        c_not = chip("not needed", TEXT, size=26, pad=0.16).move_to([4.5, 0.85, 0])
        c_fail = chip("drug failed", TEXT, size=26, pad=0.16).move_to([4.5, -0.15, 0])
        c_comp = chip("compensation", TEXT, size=26, pad=0.16).move_to([4.5, -1.15, 0])
        chips = VGroup(c_not, c_fail, c_comp)

        self.at("The drug may have failed")
        self.play(FadeIn(chips, shift=LEFT * 0.15), run_time=0.8)

        self.at("positive control")
        # Clear chips cleanly BEFORE bringing in the green gauge (no overlap during crossfade)
        self.play(FadeOut(chips), run_time=0.35)
        d_val = ValueTracker(1.0)
        c_pt = np.array([4.55, -0.15, 0])
        rad = 1.18
        # Keep the full semicircular track clearly GREEN even when the reading drops to 15%
        track = Arc(radius=rad, start_angle=PI, angle=-PI, arc_center=c_pt, stroke_color=GREEN, stroke_width=10, stroke_opacity=0.42)
        val_arc = always_redraw(lambda: Arc(
            radius=rad, start_angle=PI, angle=-PI * float(np.clip(d_val.get_value(), 0.001, 1.0)),
            arc_center=c_pt, stroke_color=GREEN, stroke_width=11,
        ))
        needle = always_redraw(lambda: Line(
            c_pt,
            c_pt + 0.82 * rad * np.array([
                np.cos(PI - PI * float(np.clip(d_val.get_value(), 0.001, 1.0))),
                np.sin(PI - PI * float(np.clip(d_val.get_value(), 0.001, 1.0))),
                0.0,
            ]),
            color=TEXT, stroke_width=5.5,
        ))
        hub = Dot(c_pt, radius=0.07, color=GREEN)
        num = always_redraw(lambda: M(f"{d_val.get_value() * 100:.0f}%", size=34, color=TEXT).move_to(c_pt + DOWN * 0.45))
        d_lbl = T("known target activity", size=26, color=GREEN).move_to(c_pt + DOWN * 1.05)
        pos_dial = VGroup(track, val_arc, needle, hub, num, d_lbl)

        self.play(FadeIn(pos_dial), run_time=0.45)
        self.play(d_val.animate.set_value(0.15), run_time=1.35)

        self.at("If not")
        # Show an unmistakable dashed RED unchanged high needle (at 100% / right) — no red cap arc
        red_needle = DashedLine(c_pt, c_pt + RIGHT * (0.86 * rad), color=RED, stroke_width=5, dash_length=0.10)
        red_tip = Circle(radius=0.08, color=RED, stroke_width=3.5, fill_opacity=0.0).move_to(c_pt + RIGHT * (0.90 * rad))
        unver_lbl = T("block unverified", size=24, color=RED, weight=BOLD).move_to([4.55, -1.85, 0])
        self.play(FadeIn(red_needle), FadeIn(red_tip), FadeIn(unver_lbl), run_time=0.45)
        self.wait(0.75)
        self.play(FadeOut(red_needle), FadeOut(red_tip), FadeOut(unver_lbl), run_time=0.40)

        # Remove gauge cleanly BEFORE chips return with only 'drug failed' dimmed
        self.play(FadeOut(pos_dial), run_time=0.35)
        c_fail.set_opacity(0.32)
        self.play(FadeIn(chips), run_time=0.45)

        self.at("not what is enough")
        enough = chip("enough alone?", GOLD, size=30, pad=0.20).move_to([4.55, -2.35, 0])
        self.play(FadeIn(enough, shift=UP * 0.12), run_time=0.6)
        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        inhib_icon = make_plug([-4.55, -0.35, 0], scale=1.45, variant=0)
        inhib_lbl = T("inhibitor", size=26, color=INHIB, weight=BOLD).next_to(inhib_icon, DOWN, buff=0.20)
        self.add(badge, stag, inhib_icon, inhib_lbl)

        # Clause 1: ion channel currents (computed exponential traces)
        self.at("ion channel currents")
        a1 = Arrow([-3.75, -0.05, 0], [-0.95, 1.85, 0], color=INHIB, stroke_width=4, buff=0.1)
        ch_box = VGroup(
            Rectangle(width=0.18, height=0.58, color=TEAL, fill_color=TEAL, fill_opacity=0.6, stroke_width=1.5).move_to([-0.55, 1.85, 0]),
            Rectangle(width=0.18, height=0.58, color=OTHER, fill_color=OTHER, fill_opacity=0.6, stroke_width=1.5).move_to([-0.22, 1.85, 0]),
        )
        xs = np.linspace(0, 1.4, 40)
        cur1 = VMobject(stroke_color=TEAL, stroke_width=3.5).set_points_as_corners([[0.2 + x, 2.25 - 0.55 * np.exp(-x * 3.8), 0] for x in xs])
        cur2 = VMobject(stroke_color=GOLD, stroke_width=3.5).set_points_as_corners([[0.2 + x, 1.45 + 0.32 * (1 - np.exp(-x * 1.8)), 0] for x in xs])
        l1 = T("ion channel currents", size=26, color=TEXT).move_to([2.05, 1.85, 0], aligned_edge=LEFT)
        self.play(GrowArrow(a1), FadeIn(ch_box), Create(cur1), Create(cur2), FadeIn(l1), run_time=0.9)

        # Clause 2: synaptic plasticity (schematic synapse + rising response trace)
        self.at("synaptic plasticity")
        a2 = Arrow([-3.75, -0.35, 0], [-0.95, -0.20, 0], color=INHIB, stroke_width=4, buff=0.1)
        syn = VGroup(
            Arc(radius=0.34, start_angle=-PI / 2, angle=PI, arc_center=[-0.65, -0.20, 0], color=TEXT, stroke_width=3.5),
            Arc(radius=0.34, start_angle=PI / 2, angle=PI, arc_center=[-0.05, -0.20, 0], color=TEXT, stroke_width=3.5),
        )
        plast = VMobject(stroke_color=GOLD, stroke_width=3.5).set_points_as_corners([
            [0.2, -0.38, 0], [0.55, -0.38, 0], [0.68, -0.05, 0], [0.85, -0.20, 0], [1.45, -0.20, 0]
        ])
        l2 = T("synaptic plasticity", size=26, color=TEXT).move_to([2.05, -0.20, 0], aligned_edge=LEFT)
        self.play(GrowArrow(a2), FadeIn(syn), Create(plast), FadeIn(l2), run_time=0.9)

        # Clause 3: programmed cell death (two cells side by side)
        self.at("programmed cell death")
        a3 = Arrow([-3.75, -0.65, 0], [-0.95, -2.05, 0], color=INHIB, stroke_width=4, buff=0.1)
        c_surv = Circle(radius=0.38, color=TEAL, stroke_width=3.5, fill_color=TEAL, fill_opacity=0.22).move_to([-0.25, -2.05, 0])
        c_inh = make_inhib_dot([0.08, -1.78, 0], r=0.10)
        c_die = DashedVMobject(Circle(radius=0.32, color=OTHER, stroke_width=3).move_to([0.95, -2.05, 0]), num_dashes=14)
        l3 = T("programmed cell death", size=26, color=TEXT).move_to([2.05, -2.05, 0], aligned_edge=LEFT)
        self.play(GrowArrow(a3), FadeIn(c_surv), FadeIn(c_inh), FadeIn(c_die), FadeIn(l3), run_time=0.9)
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.65, y_bottom=-2.45, spacing=1.35, text_w=5.5, hex_h=0.68, level_size=22, title_size=24)
        self.add(lad)

        # Beside ladder: schematic dish with ORANGE plug on TEAL target, mini bars, GREEN check gauge
        dish = make_dish([3.85, 0.85, 0], w=3.2, h=1.45, fluid_color=CARRIER, fluid_opacity=0.10)
        pt = make_target_protein([3.85, 0.65, 0], r=0.45)
        plug = make_plug([3.85 + 0.36, 0.65, 0], scale=0.72, variant=0)

        chart = make_bar_chart(x0=2.3, x1=4.35, y0=-1.85, y1=-0.55, ref_buff=0.22)
        b_r = Rectangle(width=0.48, height=0.13, color=GOLD, fill_color=GOLD, fill_opacity=0.85, stroke_width=2).move_to([2.95, -1.785, 0])
        b_b = Rectangle(width=0.48, height=1.24, color=BLUE, fill_color=BLUE, fill_opacity=0.85, stroke_width=2).move_to([3.70, -1.23, 0])

        d_val = ValueTracker(0.15)
        mini_d = dial(d_val, center=[5.35, -1.35, 0], radius=0.58, label="", color=GREEN, size=22)
        chk = T("✓", size=34, color=GREEN, weight=BOLD).move_to([5.35, -0.38, 0])
        stag = scope_tag("schematic")
        self.add(dish, pt, plug, chart, b_r, b_b, mini_d, chk, stag)

        self.at("Blocking")
        self.play(FadeIn(lad.fill(0, "A chemical plugs a protein")), run_time=0.45)

        self.at("protein")
        self.play(FadeIn(lad.fill(1, "Inhibitors favor particular targets")), run_time=0.45)

        self.at("drug")
        self.play(FadeIn(lad.fill(2, "Compare response with baseline")), run_time=0.45)

        self.at("by")
        self.play(FadeIn(lad.fill(3, "Check drug action and targeting")), run_time=0.45)
        self.finish()


class S14End(EndCard):
    LINE = "Blocking a protein with a drug, backed by controls, tests whether a response needs it."
