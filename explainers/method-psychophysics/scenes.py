# ==============================================================================
# COLOUR MAP (one colour per concept for the entire film)
#   TEAL   (#3FB8C0) : test lamp, flashes, stimulus tracks, flash + noise curve
#   GOLD   (#D4A843) : AMBER — yes answers, correct ticks, threshold & S-curve,
#                      d′ & gap bracket, question banner, current ladder rung
#   CORAL  (#E86A5A) : bias / false alarms (yes to blanks), criterion cutoff,
#                      possible lapses (missed easy flash)
#   GRAY   (#8B93A1) : noise alone, blank/dark lamp, no marks, wrong marks, SD
#   TEXT   (#E8EAF0) : labels, axes, ladder rails/rungs, eye-chart bars
#   SLATE  (#222B3B) : carried Psychophysics Bench surface (edge #3B4B64)
#
# CARRIED WORLD
#   A dark-slate Psychophysics Bench (schematic) filling >60% of frame height,
#   carrying the circular TEAL test lamp, trial records, and computed plots.
#   No people, eyes, faces, hands, or molecular structures anywhere.
#
# SCENE-BY-SCENE: WHAT CHANGES AND WHAT IT IS COMPUTED FROM
#   s00_hook           : 5 discrete flashes step down geometrically (1.0 -> 0.07) on
#                        the TEAL lamp; '?' badge appears on the question.
#   s01_title          : Standard TitleCard (no badge).
#   s02_g7_analogy     : Carried lamp gives way to 4-row geometric eye chart,
#                        which swaps to 3 stepped TEAL stimulus tracks; lamp
#                        returns firing 3 strengths x 5 seeded trials (rng 7)
#                        filling live AMBER yes tallies.
#   s03_hs_bias        : Hex hops Grade 7 -> High school; lamp alternates faint
#                        flash & blank trials while Bold (CORAL false alarms) &
#                        Cautious (GRAY holds back) records build in sync.
#   s04_hs_forced_choice: Two sequential windows (First, Second) play 6 seeded
#                        random trials (rng 11) with AMBER choice selector &
#                        running accuracy readout against 50% guessing line.
#   s05_hs_threshold   : Computed 2AFC psychometric S-curve (50% -> 100%, threshold
#                        at 75%) draws via ValueTracker; threshold crosshair drops;
#                        seeded trial outcomes stack at one fixed faint brightness.
#   s06_hs_uses        : Three schematic objects swap one per clause (Audiologist,
#                        Optometrist, Food scientist), each animating on its clause.
#   s07_col_curves     : Hex hops High school -> College; seeded N(0,1) GRAY dots
#                        and N(2,1) TEAL dots (rng 19) drop and stack into computed
#                        unit-area normal density bell curves on one shared axis.
#   s08_col_dprime     : Mean lines, AMBER 'average gap' bracket, GRAY 1-SD arrow,
#                        and formula build; CORAL cutoff slides across overlap
#                        while curves and d′ stay fixed.
#   s09_col_predict    : Two stacked schematic panels (A: mu=6, sd=3; B: mu=8, sd=8)
#                        drawn from unit-area normal PDFs on shared x and y scales;
#                        question banner appears at top clear of badge & Hex mark.
#   s10_pause          : PredictPause holding s09 panels and banner with countdown.
#   s11_col_answer     : Banner clears, Panel A frames in AMBER, d′=2 and d′=1 build,
#                        true computed min(p0,p1) overlap areas hatch in both panels.
#   s12_grad_controls  : Hex hops College -> Graduate; three control panels reveal
#                        sequentially: Blank trials (CORAL false alarms), Easy trials
#                        (CORAL lapse), Masked scoring (face-down key flips & checks).
#   s13_grad_limits    : Equal-width SD arrows on Flash A pair morph into threshold
#                        graph labeled 'dark screen'; multi-node circuit with '?'
#                        labeled 'Cells needed' appears beside it.
#   s14_grad_enabled   : Three crisp objects swap per clause: Rod sensitivity tally,
#                        Cochlear implants array, Combining senses traces -> bar.
#   s15_close          : Corner badge grows into full 4-rung HopLadder beside Flash A
#                        curves (d′=2); each rung fills on its spoken cue.
#   s16_end            : Standard EndCard with exact take-home line.
# ==============================================================================

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

CORAL = "#E86A5A"
SLATE = "#222B3B"
SLATE_EDGE = "#3E4E68"
SLATE_LIGHT = "#2B364A"
AMBER = GOLD
GRAY = GREY

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ math helpers
def norm_pdf(x, mu, sd):
    return (1.0 / (sd * np.sqrt(2.0 * np.pi))) * np.exp(-0.5 * ((x - mu) / sd) ** 2)


def psycho_2afc_pct(b):
    """Smooth 2AFC psychometric function in PERCENT (50% chance to 100%), exactly 75% at b=4.5."""
    return 50.0 + 50.0 / (1.0 + np.exp(-1.15 * (b - 4.5)))


def curve_fill(plot_obj, fn, color, opacity=0.18, n=120):
    """Shaded area under a curve down to y=yr[0], computed from fn."""
    xs = np.linspace(plot_obj.xr[0], plot_obj.xr[1], n)
    pts = [plot_obj.pt(xs[0], plot_obj.yr[0])]
    for x in xs:
        y = float(np.clip(fn(x), plot_obj.yr[0], plot_obj.yr[1]))
        pts.append(plot_obj.pt(x, y))
    pts.append(plot_obj.pt(xs[-1], plot_obj.yr[0]))
    poly = Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=opacity)
    poly.layout_ok = True
    return poly


def bench_frame(width=12.4, height=4.95, center=(0.0, -0.82, 0)):
    """Carried dark-slate Psychophysics Bench (schematic)."""
    rect = RoundedRectangle(
        corner_radius=0.22,
        width=width,
        height=height,
        stroke_color=SLATE_EDGE,
        stroke_width=3,
        fill_color=SLATE,
        fill_opacity=0.96,
    ).move_to(center)
    rect.layout_ok = True
    rect.set_z_index(-5)
    return rect


def test_lamp(center=(-3.8, -0.8, 0), radius=0.95):
    """Circular test lamp on the bench: outer bezel, dark interior, TEAL glow disc."""
    bezel = Circle(radius=radius + 0.12, stroke_color=TEXT, stroke_width=3.5, fill_color="#141B27", fill_opacity=1.0).move_to(center)
    well = Circle(radius=radius, stroke_color=SLATE_EDGE, stroke_width=2, fill_color="#171F2E", fill_opacity=1.0).move_to(center)
    glow = Circle(radius=radius * 0.94, stroke_width=0, fill_color=TEAL, fill_opacity=0.0).move_to(center)
    bezel.layout_ok = True
    well.layout_ok = True
    glow.layout_ok = True
    g = VGroup(bezel, well, glow)
    g.glow = glow
    g.well = well
    g.bezel = bezel
    return g


def tick_mark(kind="yes", size=0.22):
    """Compact geometric mark: AMBER check for yes/correct, GRAY bar/x for no/wrong, CORAL ring for false alarm/lapse."""
    if kind == "yes":
        m = VMobject(stroke_color=AMBER, stroke_width=4.5)
        m.set_points_as_corners([
            np.array([-0.55 * size, 0.0, 0]),
            np.array([-0.15 * size, -0.45 * size, 0]),
            np.array([0.6 * size, 0.5 * size, 0]),
        ])
        return m
    if kind == "no":
        return Line(LEFT * 0.45 * size, RIGHT * 0.45 * size, color=GRAY, stroke_width=4.5)
    if kind == "wrong":
        a = Line(UL * 0.42 * size, DR * 0.42 * size, color=GRAY, stroke_width=4)
        b = Line(UR * 0.42 * size, DL * 0.42 * size, color=GRAY, stroke_width=4)
        return VGroup(a, b)
    if kind == "false_alarm":
        ring = Circle(radius=0.72 * size, stroke_color=CORAL, stroke_width=3.5, fill_color=CORAL, fill_opacity=0.20)
        chk = tick_mark("yes", size=size * 0.72)
        return VGroup(ring, chk)
    if kind == "lapse":
        ring = Circle(radius=0.72 * size, stroke_color=CORAL, stroke_width=3.5, fill_color=CORAL, fill_opacity=0.20)
        bar = Line(LEFT * 0.36 * size, RIGHT * 0.36 * size, color=CORAL, stroke_width=3.8)
        return VGroup(ring, bar)
    return Dot(radius=size * 0.3, color=TEXT)


def level_badge(level_index):
    """Mini hop ladder in top-left safe zone: x in [-6.3, -3.6], y in [1.9, 3.5].
    Four rungs, simplest at bottom; current rung in GOLD; Hex standing on it.
    Level name in GOLD, bold, size 30."""
    x = -5.92
    y_bottom = 2.08
    spacing = 0.34
    half = 0.21
    top = y_bottom + 3 * spacing
    rails = VGroup(
        Line([x - half, y_bottom - 0.12, 0], [x - half, top + 0.28, 0], color=TEXT, stroke_width=3),
        Line([x + half, y_bottom - 0.12, 0], [x + half, top + 0.28, 0], color=TEXT, stroke_width=3),
    )
    rungs = VGroup(*[
        Line([x - half, y_bottom + i * spacing, 0], [x + half, y_bottom + i * spacing, 0], color=TEXT, stroke_width=4)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True
    gold_rung = Line([x - half * 0.85, y_bottom + level_index * spacing, 0],
                     [x + half * 0.85, y_bottom + level_index * spacing, 0],
                     color=GOLD, stroke_width=5)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True
    hx = hex_mascot(0.36)
    hx.move_to([x, y_bottom + level_index * spacing + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True
    label = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.20, (y_bottom + top) / 2, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold_rung, hx, label)
    g.gold_rung = gold_rung
    g.hex = hx
    g.label = label
    g.rung_x = x
    g.half = half
    g.y_bottom = y_bottom
    g.spacing = spacing
    g.level_index = level_index
    g.set_z_index(10)
    return g


def hop_badge(scene, badge, new_level, run_time=0.58):
    """Animate Hex hopping up one rung on the mini ladder badge, swapping the label."""
    y_new = badge.y_bottom + new_level * badge.spacing
    new_pos = np.array([badge.rung_x, y_new + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[new_level], size=30, color=GOLD, weight=BOLD)
    new_label.move_to([badge.rung_x + badge.half + 0.20, badge.y_bottom + 1.5 * badge.spacing, 0], aligned_edge=LEFT)
    new_label.set_z_index(10)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(new_pos),
        badge.gold_rung.animate.move_to([badge.rung_x, y_new, 0]),
        swap(badge.label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)
    badge.label = new_label
    badge.level_index = new_level


def overlap_polygon(plot_obj, mu0, sd0, mu1, sd1, n=120, color=TEXT, opacity=0.28):
    """Compute true intersection region min(N(mu0,sd0), N(mu1,sd1)) with neutral diagonal hatching."""
    xs = np.linspace(plot_obj.xr[0], plot_obj.xr[1], n)
    y0 = norm_pdf(xs, mu0, sd0)
    y1 = norm_pdf(xs, mu1, sd1)
    ym = np.minimum(y0, y1)
    pts = [plot_obj.pt(xs[0], 0.0)]
    for x, y in zip(xs, ym):
        pts.append(plot_obj.pt(x, y))
    pts.append(plot_obj.pt(xs[-1], 0.0))
    fill = Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=opacity)
    fill.layout_ok = True

    hatch = VGroup()
    step = (plot_obj.xr[1] - plot_obj.xr[0]) / 28.0
    for x in np.arange(plot_obj.xr[0] + step * 0.5, plot_obj.xr[1], step):
        yh = float(min(norm_pdf(x, mu0, sd0), norm_pdf(x, mu1, sd1)))
        if yh > plot_obj.yr[1] * 0.025:
            p_bot = plot_obj.pt(x, 0.0)
            p_top = plot_obj.pt(x, yh)
            ln = Line(p_bot, p_top, color=color, stroke_width=2.2, stroke_opacity=0.55)
            ln.layout_ok = True
            hatch.add(ln)
    return VGroup(fill, hatch)


def make_ab_panels():
    """Shared builder for s09_col_predict, s10_pause, and s11_col_answer.
    Positioned strictly below y=1.82 so nothing ever touches the level badge."""
    xr = (-14.0, 26.0)
    yr = (0.0, 0.155)

    # Panel A (top): dark screen, shift 6, spread 3 (d' = 2)
    panel_a_bg = RoundedRectangle(corner_radius=0.16, width=11.8, height=2.12, stroke_color=SLATE_EDGE,
                                  stroke_width=2.5, fill_color=SLATE, fill_opacity=0.96).move_to([0.0, 0.66, 0])
    panel_a_bg.layout_ok = True
    panel_a_bg.set_z_index(-5)

    box_a = (-2.6, 5.2, -0.18, 1.38)
    pa = Plot(box=box_a, xr=xr, yr=yr, xticks=(), yticks=(), color=TEXT, stroke=2.5)
    f_a0 = curve_fill(pa, lambda x: norm_pdf(x, 0, 3), GRAY, opacity=0.16)
    f_a1 = curve_fill(pa, lambda x: norm_pdf(x, 6, 3), TEAL, opacity=0.16)
    c_a0 = pa.curve(lambda x: norm_pdf(x, 0, 3), color=GRAY, width=4.5, n=180)
    c_a1 = pa.curve(lambda x: norm_pdf(x, 6, 3), color=TEAL, width=4.5, n=180)
    ma0 = DashedLine(pa.pt(0, 0), pa.pt(0, norm_pdf(0, 0, 3)), color=GRAY, stroke_width=2.5, dash_length=0.08)
    ma1 = DashedLine(pa.pt(6, 0), pa.pt(6, norm_pdf(6, 6, 3)), color=TEAL, stroke_width=2.5, dash_length=0.08)
    shift_a = DoubleArrow(pa.pt(0, 0.145), pa.pt(6, 0.145), buff=0, color=AMBER, stroke_width=3.5, tip_length=0.13)
    shift_a_lab = T("shift 6", 24, AMBER, weight=BOLD).next_to(shift_a, UP, buff=0.05)
    # Place SD arrow to the RIGHT? No, left inside empty space of plot with label clearly above left tail
    sd_a = Arrow(pa.pt(0, norm_pdf(0, 0, 3) * 0.60), pa.pt(-3, norm_pdf(0, 0, 3) * 0.60),
                 buff=0, color=GRAY, stroke_width=3.5, tip_length=0.12)
    sd_a_lab = T("spread 3", 24, GRAY, weight=BOLD).move_to(pa.pt(-8.4, 0.095))

    sq_a = RoundedRectangle(corner_radius=0.08, width=0.84, height=0.84, stroke_color=TEXT, stroke_width=2.5,
                            fill_color="#0D1118", fill_opacity=1.0).move_to([-4.25, 0.72, 0])
    tag_a = T("A", 34, TEXT, weight=BOLD).next_to(sq_a, LEFT, buff=0.28)
    sub_a = T("dark", 24, GRAY).next_to(sq_a, DOWN, buff=0.1)

    # Panel B (bottom): speckled glare, shift 8, spread 8 (d' = 1)
    panel_b_bg = RoundedRectangle(corner_radius=0.16, width=11.8, height=2.12, stroke_color=SLATE_EDGE,
                                  stroke_width=2.5, fill_color=SLATE, fill_opacity=0.96).move_to([0.0, -1.72, 0])
    panel_b_bg.layout_ok = True
    panel_b_bg.set_z_index(-5)

    box_b = (-2.6, 5.2, -2.56, -1.00)
    pb = Plot(box=box_b, xr=xr, yr=yr, xticks=(), yticks=(), color=TEXT, stroke=2.5)
    f_b0 = curve_fill(pb, lambda x: norm_pdf(x, 0, 8), GRAY, opacity=0.16)
    f_b1 = curve_fill(pb, lambda x: norm_pdf(x, 8, 8), TEAL, opacity=0.16)
    c_b0 = pb.curve(lambda x: norm_pdf(x, 0, 8), color=GRAY, width=4.5, n=180)
    c_b1 = pb.curve(lambda x: norm_pdf(x, 8, 8), color=TEAL, width=4.5, n=180)
    mb0 = DashedLine(pb.pt(0, 0), pb.pt(0, norm_pdf(0, 0, 8)), color=GRAY, stroke_width=2.5, dash_length=0.08)
    mb1 = DashedLine(pb.pt(8, 0), pb.pt(8, norm_pdf(8, 8, 8)), color=TEAL, stroke_width=2.5, dash_length=0.08)
    shift_b = DoubleArrow(pb.pt(0, 0.082), pb.pt(8, 0.082), buff=0, color=AMBER, stroke_width=3.5, tip_length=0.13)
    shift_b_lab = T("shift 8", 24, AMBER, weight=BOLD).next_to(shift_b, UP, buff=0.06)
    # Place SD arrow from 0 to -8 at y=0.060 and put 'spread 8' cleanly ABOVE the tail at y=0.115
    sd_b = Arrow(pb.pt(0, 0.055), pb.pt(-8, 0.055), buff=0, color=GRAY, stroke_width=3.5, tip_length=0.12)
    sd_b_lab = T("spread 8", 24, GRAY, weight=BOLD).move_to(pb.pt(-6.2, 0.115))

    sq_b = RoundedRectangle(corner_radius=0.08, width=0.84, height=0.84, stroke_color=TEXT, stroke_width=2.5,
                            fill_color="#2A3242", fill_opacity=1.0).move_to([-4.25, -1.66, 0])
    rng = np.random.default_rng(42)
    specks = VGroup(*[
        Dot(point=sq_b.get_center() + np.array([rng.uniform(-0.32, 0.32), rng.uniform(-0.32, 0.32), 0]),
            radius=rng.uniform(0.025, 0.045), color=TEXT, fill_opacity=rng.uniform(0.4, 0.9))
        for _ in range(18)
    ])
    for d in specks:
        d.layout_ok = True
    tag_b = T("B", 34, TEXT, weight=BOLD).next_to(sq_b, LEFT, buff=0.28)
    sub_b = T("glare", 24, GRAY).next_to(sq_b, DOWN, buff=0.1)

    xlabel = T("Internal response (arbitrary units)", 26, TEXT).move_to([0.9, -3.18, 0])
    stag = T("Schematic", 24, GRAY).move_to([5.45, -3.18, 0])

    grp = VGroup(
        panel_a_bg, panel_b_bg,
        pa, f_a0, f_a1, c_a0, c_a1, ma0, ma1, shift_a, shift_a_lab, sd_a, sd_a_lab, sq_a, tag_a, sub_a,
        pb, f_b0, f_b1, c_b0, c_b1, mb0, mb1, shift_b, shift_b_lab, sd_b, sd_b_lab, sq_b, specks, tag_b, sub_b,
        xlabel, stag,
    )
    grp.pa, grp.pb = pa, pb
    grp.panel_a_bg, grp.panel_b_bg = panel_a_bg, panel_b_bg
    grp.sd_a, grp.sd_a_lab = sd_a, sd_a_lab
    grp.sd_b, grp.sd_b_lab = sd_b, sd_b_lab
    grp.shift_a, grp.shift_a_lab = shift_a, shift_a_lab
    grp.shift_b, grp.shift_b_lab = shift_b, shift_b_lab
    grp.c_a0, grp.c_a1, grp.c_b0, grp.c_b1 = c_a0, c_a1, c_b0, c_b1
    grp.f_a0, grp.f_a1, grp.f_b0, grp.f_b1 = f_a0, f_a1, f_b0, f_b1
    grp.ma0, grp.ma1, grp.mb0, grp.mb1 = ma0, ma1, mb0, mb1
    grp.a_meta = VGroup(sq_a, tag_a, sub_a)
    grp.b_meta = VGroup(sq_b, specks, tag_b, sub_b)
    grp.xlabel = xlabel
    grp.stag = stag
    return grp


# ==============================================================================
# SCENES
# ==============================================================================
class S00Hook(SpokenScene):
    def construct(self):
        bench = bench_frame(width=12.4, height=5.8, center=(0.0, 0.0, 0))
        lamp = test_lamp(center=(-2.8, 0.0, 0), radius=1.55)
        lamp_label = T("test lamp", 28, GRAY).next_to(lamp, DOWN, buff=0.35)
        bench_tag = scope_tag("schematic")

        # Indicator strip showing the 5 discrete flash intensities stepping down
        levels = [1.0, 0.60, 0.34, 0.16, 0.06]
        bars = VGroup()
        for i, lv in enumerate(levels):
            bar = RoundedRectangle(corner_radius=0.06, width=0.52, height=max(0.24, lv * 2.1),
                                   stroke_color=TEAL, stroke_width=2.5, fill_color=TEAL, fill_opacity=0.14 + 0.8 * lv)
            bar.move_to([1.2 + i * 0.72, -1.05 + bar.height / 2, 0])
            bars.add(bar)

        self.add(bench, lamp, lamp_label, bench_tag)

        # Flash 1..5 across "Each flash is dimmer than the last, until you are unsure it appeared."
        t_end_s1 = self.t_of("appeared")
        step_t = max(0.55, (t_end_s1 - 0.1) / len(levels))
        for i, lv in enumerate(levels):
            self.play(lamp.glow.animate.set_fill(TEAL, opacity=lv), run_time=step_t * 0.38)
            self.play(
                lamp.glow.animate.set_fill(TEAL, opacity=0.0),
                FadeIn(bars[i], shift=UP * 0.15),
                run_time=step_t * 0.62,
            )

        self.at("how can scientists")
        q_ring = Circle(radius=1.18, stroke_color=AMBER, stroke_width=5, fill_color=AMBER, fill_opacity=0.18).move_to([2.9, 0.2, 0])
        q_ring.layout_ok = True
        q_mark = T("?", 86, AMBER, weight=BOLD).move_to(q_ring)
        q_sub = T("detected?", 28, AMBER).next_to(q_ring, DOWN, buff=0.35)
        q_badge = VGroup(q_ring, q_mark)
        self.play(FadeOut(bars, run_time=0.25))
        self.play(GrowFromCenter(q_badge), FadeIn(q_sub, shift=UP * 0.1), run_time=0.55)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Psychophysics and Signal Detection"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        bench = bench_frame()
        stag = scope_tag("schematic")
        lamp_init = test_lamp(center=(-3.8, -0.82, 0), radius=1.05)
        lamp_init_lbl = T("test lamp", 26, GRAY).next_to(lamp_init, DOWN, buff=0.24)
        self.add(badge, bench, stag, lamp_init, lamp_init_lbl)

        # "They use psychophysics and signal detection."
        self.at("psychophysics")
        l_psy = T("psychophysics", 34, TEAL, weight=BOLD).move_to([-1.15, 2.28, 0])
        self.play(FadeIn(l_psy, shift=UP * 0.12), lamp_init.glow.animate.set_fill(TEAL, opacity=0.65), run_time=0.45)

        self.at("signal detection")
        l_sd = T("signal detection", 34, AMBER, weight=BOLD).move_to([2.85, 2.28, 0])
        self.play(
            FadeIn(l_sd, shift=UP * 0.12),
            lamp_init.glow.animate.set_fill(TEAL, opacity=0.0),
            run_time=0.55,
        )

        # Eye chart of 4 rows of shrinking geometric bars
        self.at("eye chart")
        chart_bg = RoundedRectangle(corner_radius=0.14, width=5.2, height=3.85, stroke_color=TEXT, stroke_width=3,
                                    fill_color=SLATE_LIGHT, fill_opacity=0.95).move_to([0.0, -0.78, 0])
        rows = VGroup()
        bar_specs = [(3, 0.72, 0.42), (4, 0.50, 0.30), (5, 0.34, 0.22), (6, 0.22, 0.15)]
        for r_i, (cnt, bw, bh) in enumerate(bar_specs):
            row = VGroup(*[
                Rectangle(width=bw, height=bh, stroke_width=0, fill_color=TEXT, fill_opacity=0.92)
                for _ in range(cnt)
            ]).arrange(RIGHT, buff=0.22)
            row.move_to([0.0, 0.44 - r_i * 0.80, 0])
            rows.add(row)
        eye_chart = VGroup(chart_bg, rows)
        self.play(FadeOut(VGroup(lamp_init, lamp_init_lbl), run_time=0.3), FadeIn(chart_bg), run_time=0.35)
        for row in rows:
            self.play(FadeIn(row, shift=DOWN * 0.08), run_time=0.24)

        # Three stepped TEAL stimulus tracks: light, sound, vibration
        self.at("light")
        t_light = VGroup(
            T("light", 28, TEAL, weight=BOLD),
            VGroup(*[
                Rectangle(width=0.62, height=0.88, stroke_color=TEAL, stroke_width=2, fill_color=TEAL, fill_opacity=op)
                for op in [0.95, 0.62, 0.34, 0.14]
            ]).arrange(RIGHT, buff=0.28),
        ).arrange(RIGHT, buff=0.65)

        xs = np.linspace(0, 3.3, 140)
        amp = np.exp(-0.72 * xs) * 0.46
        wave = VMobject(stroke_color=TEAL, stroke_width=4.5)
        wave.set_points_as_corners([np.array([x, y, 0]) for x, y in zip(xs, amp * np.sin(10.0 * xs))])
        t_sound = VGroup(T("sound", 28, TEAL, weight=BOLD), wave).arrange(RIGHT, buff=0.5)

        t_touch = VGroup(
            T("touch", 28, TEAL, weight=BOLD),
            VGroup(*[
                VGroup(*[Line(UP * h, DOWN * h, color=TEAL, stroke_width=4.5) for _ in range(3)]).arrange(RIGHT, buff=0.09)
                for h in [0.46, 0.32, 0.19, 0.10]
            ]).arrange(RIGHT, buff=0.46),
        ).arrange(RIGHT, buff=0.52)

        tracks = VGroup(t_light, t_sound, t_touch).arrange(DOWN, buff=0.58, aligned_edge=LEFT).move_to([0.0, -0.78, 0])
        self.play(FadeOut(eye_chart, run_time=0.25), FadeIn(t_light, shift=RIGHT * 0.15), run_time=0.45)
        self.at("sound")
        self.play(FadeIn(t_sound, shift=RIGHT * 0.15), run_time=0.4)
        self.at("touch")
        self.play(FadeIn(t_touch, shift=RIGHT * 0.15), run_time=0.4)

        # Clear tracks, return TEAL lamp + 3 strength rows + repeated trials + AMBER yes tally
        self.at("each strength is repeated")
        lamp = test_lamp(center=(-4.25, -0.82, 0), radius=0.90)
        self.play(FadeOut(tracks, run_time=0.25), FadeIn(lamp, run_time=0.3))

        row_names = ["Strong", "Medium", "Faint"]
        lamp_ops = [0.95, 0.48, 0.18]
        outcomes = [
            [1, 1, 1, 1, 1],
            [1, 0, 1, 1, 0],
            [0, 0, 1, 0, 0],
        ]
        y_rows = [0.48, -0.82, -2.12]
        row_labels = VGroup()
        tally_bgs = VGroup()
        tally_fills = VGroup()
        tally_head = T("Yes answers", 26, AMBER, weight=BOLD).move_to([4.15, 1.24, 0])

        for nm, y_r in zip(row_names, y_rows):
            row_labels.add(T(nm, 28, TEXT).move_to([-2.65, y_r, 0], aligned_edge=LEFT))
            tb = RoundedRectangle(corner_radius=0.08, width=2.45, height=0.44, stroke_color=SLATE_EDGE,
                                  stroke_width=2.5, fill_color="#141923", fill_opacity=1.0).move_to([4.15, y_r, 0])
            tally_bgs.add(tb)
            tf = RoundedRectangle(corner_radius=0.06, width=0.04, height=0.36, stroke_width=0,
                                  fill_color=AMBER, fill_opacity=0.92)
            tf.move_to([tb.get_left()[0] + 0.05, y_r, 0], aligned_edge=LEFT)
            tally_fills.add(tf)

        self.play(FadeIn(row_labels), FadeIn(tally_head), FadeIn(tally_bgs), run_time=0.3)
        self.add(tally_fills)

        marks = VGroup()
        for r_i in range(3):
            yes_count = 0
            for t_i in range(5):
                val = outcomes[r_i][t_i]
                mk = tick_mark("yes" if val else "no", size=0.28).move_to([-0.45 + t_i * 0.62, y_rows[r_i], 0])
                marks.add(mk)
                anims = [lamp.glow.animate.set_fill(TEAL, opacity=lamp_ops[r_i]), FadeIn(mk, scale=1.2)]
                if val:
                    yes_count += 1
                    new_w = max(0.08, (yes_count / 5.0) * 2.34)
                    new_tf = RoundedRectangle(corner_radius=0.06, width=new_w, height=0.36, stroke_width=0,
                                              fill_color=AMBER, fill_opacity=0.92)
                    new_tf.move_to([tally_bgs[r_i].get_left()[0] + 0.05, y_rows[r_i], 0], aligned_edge=LEFT)
                    anims.append(Transform(tally_fills[r_i], new_tf))
                self.play(*anims, run_time=0.19)
                self.play(lamp.glow.animate.set_fill(TEAL, opacity=0.0), run_time=0.07)

        self.at("one lucky reply")
        self.play(Indicate(marks, color=AMBER, scale_factor=1.05), run_time=0.7)
        self.finish()


class S03HsBias(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        bench = bench_frame()
        lamp = test_lamp(center=(-4.85, -0.35, 0), radius=0.78)
        lamp_state = T("ready", 24, GRAY).next_to(lamp, DOWN, buff=0.32)
        stag = scope_tag("schematic")
        self.add(badge, bench, lamp, lamp_state, stag)

        # Cue from TASK.md: Hex hops Grade 7 -> High school on "just asking did"
        self.at("just asking did")
        hop_badge(self, badge, 1, run_time=0.55)

        q_tag = T("“Did you see it?”", 34, TEXT, weight=BOLD).move_to([1.3, 2.28, 0])
        self.play(FadeIn(q_tag, shift=UP * 0.12), run_time=0.45)

        # Trial header strip: 6 alternating faint flash / blank trials
        trial_types = ["F", "B", "F", "B", "F", "B"]
        xs = [-0.85 + i * 1.14 for i in range(6)]
        t_head = VGroup(*[
            T("flash" if tt == "F" else "blank", 24, TEAL if tt == "F" else GRAY).move_to([xs[i], 0.90, 0])
            for i, tt in enumerate(trial_types)
        ])
        cursor = RoundedRectangle(corner_radius=0.1, width=1.10, height=3.26, stroke_color=TEXT, stroke_width=2.5,
                                  fill_color=TEXT, fill_opacity=0.06).move_to([xs[0], -0.30, 0])
        cursor.layout_ok = True

        # Place labels clearly to the right of lamp (lamp right edge is -3.95)
        bold_lbl = T("Bold", 28, CORAL, weight=BOLD).move_to([-1.65, -0.25, 0], aligned_edge=RIGHT)
        caut_lbl = T("Cautious", 28, GRAY, weight=BOLD).move_to([-1.65, -1.55, 0], aligned_edge=RIGHT)
        row_line = Line([-1.45, -0.90, 0], [5.45, -0.90, 0], color=SLATE_EDGE, stroke_width=2)

        self.play(FadeIn(t_head), FadeIn(bold_lbl), FadeIn(caut_lbl), Create(row_line), run_time=0.5)

        bold_resp = ["yes", "false_alarm", "yes", "false_alarm", "yes", "false_alarm"]
        caut_resp = ["no", "no", "yes", "no", "no", "no"]

        self.at("bold observers")
        self.add(cursor)
        for i, tt in enumerate(trial_types):
            op = 0.28 if tt == "F" else 0.0
            new_st = T("faint flash" if tt == "F" else "blank", 24, TEAL if tt == "F" else GRAY).next_to(lamp, DOWN, buff=0.32)
            b_mk = tick_mark(bold_resp[i], size=0.32).move_to([xs[i], -0.25, 0])
            c_mk = tick_mark(caut_resp[i], size=0.32).move_to([xs[i], -1.55, 0])
            self.play(
                cursor.animate.move_to([xs[i], -0.30, 0]),
                lamp.glow.animate.set_fill(TEAL, opacity=op),
                swap(lamp_state, new_st, run_time=0.22),
                FadeIn(b_mk, scale=1.2),
                FadeIn(c_mk, scale=1.2),
                run_time=0.45,
            )
            lamp_state = new_st
            self.play(lamp.glow.animate.set_fill(TEAL, opacity=0.0), run_time=0.1)

        note_same = T("Same stimuli, different counts", 28, AMBER, weight=BOLD).move_to([1.3, -2.62, 0])
        self.play(FadeIn(note_same, shift=UP * 0.1), run_time=0.45)
        self.finish()


class S04HsForcedChoice(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        bench = bench_frame()
        stag = scope_tag("schematic")
        fc_tag = T("forced choice", 34, AMBER, weight=BOLD).move_to([1.1, 2.28, 0])

        # Two time windows: First & Second (show immediately so bench is never empty)
        w1_box = RoundedRectangle(corner_radius=0.16, width=2.45, height=2.25, stroke_color=TEXT, stroke_width=3,
                                  fill_color="#141923", fill_opacity=1.0).move_to([-3.85, 0.05, 0])
        w2_box = RoundedRectangle(corner_radius=0.16, width=2.45, height=2.25, stroke_color=TEXT, stroke_width=3,
                                  fill_color="#141923", fill_opacity=1.0).move_to([-0.85, 0.05, 0])
        w1_glow = RoundedRectangle(corner_radius=0.14, width=2.25, height=2.05, stroke_width=0,
                                   fill_color=TEAL, fill_opacity=0.0).move_to(w1_box)
        w2_glow = RoundedRectangle(corner_radius=0.14, width=2.25, height=2.05, stroke_width=0,
                                   fill_color=TEAL, fill_opacity=0.0).move_to(w2_box)
        w1_box.layout_ok = w2_box.layout_ok = w1_glow.layout_ok = w2_glow.layout_ok = True
        w1_lbl = T("First", 28, TEXT, weight=BOLD).next_to(w1_box, DOWN, buff=0.22)
        w2_lbl = T("Second", 28, TEXT, weight=BOLD).next_to(w2_box, DOWN, buff=0.22)

        selector = RoundedRectangle(corner_radius=0.18, width=2.65, height=2.45, stroke_color=AMBER, stroke_width=5,
                                    fill_opacity=0.0).move_to(w1_box)
        selector.layout_ok = True

        acc_plot = Plot(
            box=(1.6, 5.5, -1.75, 0.90),
            xr=(0, 6), yr=(0, 100),
            xticks=[1, 3, 6],
            yticks=[(0, "0%"), (50, "50%"), (100, "100%")],
            xlabel="trial",
            ylabel="accuracy",
            color=TEXT,
            size=22,
            label_size=24,
        )
        guess_line = acc_plot.hline(50, "50% by guessing", color=AMBER, size=22, dashed=True)

        self.add(badge, bench, stag, w1_box, w2_box, w1_glow, w2_glow, w1_lbl, w2_lbl, acc_plot)
        self.play(FadeIn(fc_tag, shift=UP * 0.12), run_time=0.45)

        rng = np.random.default_rng(11)
        actuals = rng.integers(0, 2, size=6)
        guesses = rng.integers(0, 2, size=6)
        strip_lbl = T("outcomes:", 24, GRAY).move_to([-4.6, -2.38, 0], aligned_edge=LEFT)
        self.add(strip_lbl)

        acc_pts = []
        acc_line = None
        acc_dot = None
        hits = 0

        self.at("two windows")
        for i in range(6):
            act = int(actuals[i])
            ch = int(guesses[i])
            right = (act == ch)
            hits += int(right)
            pct = 100.0 * hits / (i + 1)

            self.play(w1_glow.animate.set_fill(TEAL, opacity=0.55 if act == 0 else 0.04), run_time=0.32)
            self.play(w1_glow.animate.set_fill(TEAL, opacity=0.0), run_time=0.1)
            self.play(w2_glow.animate.set_fill(TEAL, opacity=0.55 if act == 1 else 0.04), run_time=0.32)
            self.play(w2_glow.animate.set_fill(TEAL, opacity=0.0), run_time=0.1)

            target = w1_box if ch == 0 else w2_box
            selector.move_to(target)
            mk = tick_mark("yes" if right else "wrong", size=0.26).move_to([-2.75 + i * 0.56, -2.38, 0])
            pt_new = acc_plot.pt(i + 1, pct)
            acc_pts.append(pt_new)
            anims = [FadeIn(selector), FadeIn(mk, scale=1.2)]
            if len(acc_pts) >= 2:
                new_ln = VMobject(stroke_color=TEAL, stroke_width=4.5)
                new_ln.set_points_as_corners(acc_pts)
                if acc_line is None:
                    acc_line = new_ln
                    anims.append(Create(acc_line))
                else:
                    anims.append(Transform(acc_line, new_ln))
            new_dot = Dot(pt_new, radius=0.095, color=AMBER)
            if acc_dot is None:
                acc_dot = new_dot
                anims.append(FadeIn(acc_dot))
            else:
                anims.append(acc_dot.animate.move_to(pt_new))
            self.play(*anims, run_time=0.35)
            self.play(FadeOut(selector), run_time=0.12)

        self.at("pure guessing")
        self.play(Create(guess_line), run_time=0.75)
        self.finish()


class S05HsThreshold(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        bench = bench_frame(width=12.4, height=5.0, center=(0.0, -0.82, 0))
        stag = scope_tag("schematic")
        self.add(badge, bench, stag)

        P = Plot(
            box=(-4.55, 4.20, -2.10, 1.15),
            xr=(0, 9), yr=(50, 100),
            xticks=(),
            yticks=[(50, "50%"), (75, "75%"), (100, "100%")],
            xlabel="brightness  (low → high)",
            ylabel="percent correct",
            color=TEXT,
            size=24,
            label_size=26,
        )
        title = T("2AFC psychometric curve", 30, TEXT, weight=BOLD).move_to([0.9, 2.28, 0])
        self.play(Create(P), FadeIn(title), run_time=0.55)

        b_track = ValueTracker(0.05)
        live = P.live_curve(psycho_2afc_pct, b_track, color=AMBER, width=6)
        dot = P.dot(lambda: b_track.get_value(), lambda: psycho_2afc_pct(b_track.get_value()), color=AMBER, ring=TEXT, radius=0.12)
        self.add(live, dot)
        # Draw smoothly across the first sentence ("Brighter flashes raise accuracy toward 100%.")
        self.play(b_track.animate.set_value(9.0), run_time=5.0, rate_func=smooth)

        # Threshold at 75% (b = 4.5 exactly)
        self.at("a threshold")
        p75 = P.pt(4.5, 75.0)
        h75 = DashedLine(P.pt(0, 75.0), p75, color=AMBER, stroke_width=3.5, dash_length=0.12)
        v75 = DashedLine(p75, P.pt(4.5, 50.0), color=AMBER, stroke_width=3.5, dash_length=0.12)
        hit = Dot(p75, radius=0.12, color=AMBER, stroke_color=TEXT, stroke_width=2.5)
        th_lbl = T("Threshold", 26, AMBER, weight=BOLD).move_to(P.pt(5.85, 54.0))
        shade = curve_fill(P, psycho_2afc_pct, AMBER, opacity=0.14)
        self.play(FadeIn(shade), Create(h75), run_time=2.0)
        self.play(FadeIn(hit), Create(v75), FadeIn(th_lbl, shift=UP * 0.08), run_time=2.2)

        # Clear right-side bracket showing 75% halfway between 50% and 100%, linked to the 75% Threshold marker
        self.at("halfway")
        br_x = 4.42
        br_bot = BraceBetweenPoints(np.array([br_x, P.pt(9.0, 50.0)[1], 0]), np.array([br_x, P.pt(9.0, 75.0)[1], 0]), direction=RIGHT, color=TEXT, buff=0.05)
        br_top = BraceBetweenPoints(np.array([br_x, P.pt(9.0, 75.0)[1], 0]), np.array([br_x, P.pt(9.0, 100.0)[1], 0]), direction=RIGHT, color=TEXT, buff=0.05)
        link75 = DashedLine(p75, np.array([br_x, p75[1], 0]), color=AMBER, stroke_width=2.5, dash_length=0.10, stroke_opacity=0.80)
        mid_tick = Dot(np.array([br_x + 0.02, p75[1], 0]), radius=0.07, color=AMBER)
        mid_lab = VGroup(
            T("75%", 24, AMBER, weight=BOLD),
            T("halfway", 22, TEXT),
        ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(np.array([br_x + 0.34, p75[1], 0]), RIGHT, buff=0.16)
        self.play(Create(link75), FadeIn(mid_tick), run_time=0.9)
        self.play(Create(br_bot), Create(br_top), run_time=1.4)
        self.play(FadeIn(mid_lab, shift=RIGHT * 0.08), run_time=0.9)
        self.play(Indicate(VGroup(h75, hit, mid_lab), color=AMBER, scale_factor=1.06), run_time=1.2)

        # Internal noise: fixed faint brightness x = 3.0, clean column ABOVE the 75% line so nothing collides
        self.at("internal noise")
        fixed_x = 3.0
        fx_pt = P.pt(fixed_x, 50.0)
        fc_pt = P.pt(fixed_x, psycho_2afc_pct(fixed_x))
        col_bottom = P.pt(fixed_x, 78.0)[1]
        col_top = P.pt(fixed_x, 100.0)[1]
        col_mid_y = 0.5 * (col_bottom + col_top)
        col_card = RoundedRectangle(
            corner_radius=0.10,
            width=0.62,
            height=(col_top - col_bottom) + 0.14,
            stroke_color=GRAY,
            stroke_width=2.0,
            fill_color=SLATE_LIGHT,
            fill_opacity=0.95,
        ).move_to([fx_pt[0], col_mid_y, 0])
        col_card.layout_ok = True
        stem_line = DashedLine(np.array([fx_pt[0], fx_pt[1], 0]), np.array([fx_pt[0], col_card.get_bottom()[1], 0]), color=GRAY, stroke_width=2.5, dash_length=0.08)
        fx_dot = Dot(fc_pt, radius=0.09, color=TEAL, stroke_color=TEXT, stroke_width=2.0)
        noise_lbl = T("internal noise", 22, TEXT, weight=BOLD).next_to(col_card, LEFT, buff=0.18).shift(UP * 0.36)

        # Legend for marks placed cleanly to the left of the column, well clear of the y-axis
        leg_ok = VGroup(tick_mark("yes", size=0.19), T("right", 22, AMBER)).arrange(RIGHT, buff=0.10)
        leg_no = VGroup(tick_mark("wrong", size=0.19), T("wrong", 22, GRAY)).arrange(RIGHT, buff=0.10)
        leg = VGroup(leg_ok, leg_no).arrange(DOWN, buff=0.12, aligned_edge=LEFT).next_to(col_card, LEFT, buff=0.18).shift(DOWN * 0.22)

        self.play(Create(stem_line), FadeIn(fx_dot), FadeIn(col_card), FadeIn(noise_lbl), FadeIn(leg), run_time=0.7)

        outcomes_faint = [1, 0, 1, 0, 0, 1]
        ys_marks = np.linspace(col_bottom + 0.08, col_top - 0.08, len(outcomes_faint))
        for i, ok in enumerate(outcomes_faint):
            mk = tick_mark("yes" if ok else "wrong", size=0.19).move_to([fx_pt[0], ys_marks[i], 0])
            self.play(FadeIn(mk, shift=DOWN * 0.06), run_time=0.45)

        self.finish()


class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        bench = bench_frame()
        stag = scope_tag("schematic")
        self.add(badge, bench, stag)

        # 1. Audiologist: headphones + rising TEAL tone bar (start promptly)
        arc = Arc(radius=0.92, start_angle=0.1, angle=PI - 0.2, color=TEXT, stroke_width=9)
        cup_l = RoundedRectangle(corner_radius=0.14, width=0.40, height=0.82, stroke_color=TEXT, stroke_width=3,
                                 fill_color=SLATE_LIGHT, fill_opacity=1.0).move_to([-0.96, -0.05, 0])
        cup_r = RoundedRectangle(corner_radius=0.14, width=0.40, height=0.82, stroke_color=TEXT, stroke_width=3,
                                 fill_color=SLATE_LIGHT, fill_opacity=1.0).move_to([0.96, -0.05, 0])
        tone_bg = RoundedRectangle(corner_radius=0.06, width=0.46, height=1.55, stroke_color=SLATE_EDGE,
                                   stroke_width=2.5, fill_color="#141923", fill_opacity=1.0).move_to([2.1, -0.05, 0])
        tone_fill = RoundedRectangle(corner_radius=0.05, width=0.38, height=0.22, stroke_width=0,
                                     fill_color=TEAL, fill_opacity=0.95).move_to([2.1, -0.72, 0], aligned_edge=DOWN)
        lbl_a = T("Audiologist", 36, TEAL, weight=BOLD).move_to([0.0, -2.05, 0])
        obj_a = VGroup(arc, cup_l, cup_r, tone_bg, tone_fill).move_to([0.0, -0.15, 0])
        self.play(FadeIn(obj_a, scale=0.92), FadeIn(lbl_a, shift=UP * 0.1), run_time=0.55)
        self.play(tone_fill.animate.stretch_to_fit_height(1.32, about_edge=DOWN), run_time=1.35)

        # 2. Optometrist: circular trial lens + shrinking striped target
        self.at("optometrists")
        lens = Circle(radius=0.96, stroke_color=TEXT, stroke_width=7, fill_color=TEAL, fill_opacity=0.16).move_to([-1.25, 0.05, 0])
        handle = Line(lens.get_bottom(), lens.get_bottom() + DOWN * 0.48, color=TEXT, stroke_width=7)
        stripes = VGroup(*[
            VGroup(*[
                Rectangle(width=w, height=0.42, stroke_width=0, fill_color=TEXT if j % 2 == 0 else SLATE, fill_opacity=0.95)
                for j in range(4)
            ]).arrange(RIGHT, buff=0)
            for w in [0.38, 0.25, 0.15]
        ]).arrange(DOWN, buff=0.22).move_to([1.35, -0.05, 0])
        lbl_o = T("Optometrist", 36, TEAL, weight=BOLD).move_to([0.0, -2.05, 0])
        obj_o = VGroup(lens, handle, stripes)
        self.play(FadeOut(obj_a, run_time=0.25), swap(lbl_a, lbl_o, run_time=0.4), FadeIn(obj_o, scale=0.92), run_time=0.45)
        self.play(Indicate(stripes, color=TEAL, scale_factor=1.08), run_time=1.0)

        # 3. Food scientist: small sample cup + color change
        self.at("food scientists")
        cup = Polygon([-0.82, 0.72, 0], [0.82, 0.72, 0], [0.56, -0.88, 0], [-0.56, -0.88, 0],
                      stroke_color=TEXT, stroke_width=5, fill_color=SLATE_LIGHT, fill_opacity=0.92).move_to([0.0, -0.08, 0])
        liquid = Polygon([-0.68, 0.06, 0], [0.68, 0.06, 0], [0.50, -0.80, 0], [-0.50, -0.80, 0],
                         stroke_width=0, fill_color=TEAL, fill_opacity=0.62).move_to([0.0, -0.38, 0])
        lbl_f = T("Food scientist", 36, TEAL, weight=BOLD).move_to([0.0, -2.05, 0])
        obj_f = VGroup(cup, liquid)
        self.play(FadeOut(obj_o, run_time=0.25), swap(lbl_o, lbl_f, run_time=0.4), FadeIn(obj_f, scale=0.92), run_time=0.45)
        self.play(liquid.animate.set_fill(AMBER, opacity=0.72), run_time=1.0)
        self.finish()


class S07ColCurves(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        bench = bench_frame()
        stag = scope_tag("schematic")
        P = Plot(
            box=(-5.1, 5.1, -2.35, 1.32),
            xr=(-4.0, 6.0), yr=(0.0, 0.48),
            xticks=(), yticks=(),
            xlabel="Internal response",
            color=TEXT, stroke=3,
        )
        self.add(badge, bench, stag, P)

        # Cue from TASK.md: Hex hops High school -> College on "signal detection treats"
        self.at("signal detection treats")
        hop_badge(self, badge, 2, run_time=0.55)

        rng = np.random.default_rng(19)
        noise_samples = np.clip(rng.normal(0.0, 1.0, 46), -3.2, 3.2)
        flash_samples = np.clip(rng.normal(2.0, 1.0, 46), -1.2, 5.2)

        def build_dots(samples, color):
            bins = {}
            dots = VGroup()
            bw = 0.36
            for v in samples:
                b = int(np.floor(v / bw))
                cnt = bins.get(b, 0)
                bins[b] = cnt + 1
                cx = (b + 0.5) * bw
                cy = 0.018 + cnt * 0.036
                d = Dot(P.pt(cx, min(cy, 0.44)), radius=0.075, color=color, fill_opacity=0.92)
                d.layout_ok = True
                dots.add(d)
            return dots

        n_dots = build_dots(noise_samples, GRAY)
        f_dots = build_dots(flash_samples, TEAL)
        f_noise = curve_fill(P, lambda x: norm_pdf(x, 0.0, 1.0), GRAY, opacity=0.18)
        f_flash = curve_fill(P, lambda x: norm_pdf(x, 2.0, 1.0), TEAL, opacity=0.18)
        c_noise = P.curve(lambda x: norm_pdf(x, 0.0, 1.0), color=GRAY, width=5.5, n=180)
        c_flash = P.curve(lambda x: norm_pdf(x, 2.0, 1.0), color=TEAL, width=5.5, n=180)
        l_noise = T("noise alone", 28, GRAY, weight=BOLD).move_to(P.pt(-1.95, 0.42))
        l_flash = T("flash + noise", 28, TEAL, weight=BOLD).move_to(P.pt(3.95, 0.42))

        self.at("each trial")
        self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.35) for d in n_dots], lag_ratio=0.06), run_time=3.8)
        self.play(FadeIn(f_noise), Create(c_noise), FadeIn(l_noise, shift=UP * 0.08), run_time=0.85)

        self.at("a flash shifts")
        self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.35) for d in f_dots], lag_ratio=0.04), run_time=1.45)
        self.play(FadeIn(f_flash), Create(c_flash), FadeIn(l_flash, shift=UP * 0.08), run_time=0.6)
        self.finish()


class S08ColDprime(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        bench = bench_frame()
        stag = scope_tag("schematic")
        P = Plot(
            box=(-5.1, 5.1, -2.18, 1.18),
            xr=(-4.0, 6.0), yr=(0.0, 0.48),
            xticks=(), yticks=(),
            color=TEXT, stroke=3,
        )
        xlab = T("Internal response", 26, TEXT).move_to([0.0, -2.92, 0])
        f_noise = curve_fill(P, lambda x: norm_pdf(x, 0.0, 1.0), GRAY, opacity=0.18)
        f_flash = curve_fill(P, lambda x: norm_pdf(x, 2.0, 1.0), TEAL, opacity=0.18)
        c_noise = P.curve(lambda x: norm_pdf(x, 0.0, 1.0), color=GRAY, width=5.5, n=180)
        c_flash = P.curve(lambda x: norm_pdf(x, 2.0, 1.0), color=TEAL, width=5.5, n=180)
        l_noise = T("noise alone", 26, GRAY, weight=BOLD).move_to(P.pt(-2.25, 0.39))
        l_flash = T("flash + noise", 26, TEAL, weight=BOLD).move_to(P.pt(4.25, 0.39))
        self.add(badge, bench, stag, P, xlab, f_noise, f_flash, c_noise, c_flash, l_noise, l_flash)

        # Mean lines & AMBER 'average gap' bracket
        self.at("gap between")
        m0 = DashedLine(P.pt(0.0, 0.0), P.pt(0.0, norm_pdf(0.0, 0.0, 1.0)), color=GRAY, stroke_width=3, dash_length=0.1)
        m1 = DashedLine(P.pt(2.0, 0.0), P.pt(2.0, norm_pdf(2.0, 2.0, 1.0)), color=TEAL, stroke_width=3, dash_length=0.1)
        gap_arr = DoubleArrow(P.pt(0.0, 0.43), P.pt(2.0, 0.43), buff=0, color=AMBER, stroke_width=4, tip_length=0.16)
        gap_lbl = T("average gap", 26, AMBER, weight=BOLD).next_to(gap_arr, UP, buff=0.1)
        self.play(Create(m0), Create(m1), GrowFromCenter(gap_arr), FadeIn(gap_lbl, shift=UP * 0.06), run_time=0.95)

        # GRAY 1-SD horizontal arrow from noise mean to exactly +1 SD; label cleanly below arrow inside peak
        self.at("standard deviation")
        sd_y = norm_pdf(1.0, 0.0, 1.0)
        sd_arr = Arrow(P.pt(0.0, sd_y), P.pt(1.0, sd_y), buff=0, color=GRAY, stroke_width=4.5, tip_length=0.15)
        sd_lbl = T("SD", 26, GRAY, weight=BOLD).move_to(P.pt(0.5, sd_y + 0.055))
        self.play(GrowArrow(sd_arr), FadeIn(sd_lbl), run_time=0.95)

        # Formula above the curves
        formula = T("d′ = average gap ÷ SD", 34, AMBER, weight=BOLD).move_to([1.2, 2.28, 0])
        self.play(FadeIn(formula, shift=UP * 0.1), run_time=0.85)

        # CORAL cutoff sliding left and right across the overlap; label sits BELOW x-axis clear of curves
        self.at("apart from readiness")
        cut_x = ValueTracker(1.0)
        cut_line = always_redraw(lambda: DashedLine(
            P.pt(cut_x.get_value(), 0.0),
            P.pt(cut_x.get_value(), 0.36),
            color=CORAL, stroke_width=4.5, dash_length=0.12,
        ))
        cut_lbl = always_redraw(lambda: T("cutoff", 24, CORAL, weight=BOLD).move_to(
            P.pt(cut_x.get_value(), 0.0) + DOWN * 0.28
        ))
        cut_line.layout_ok = True
        self.play(FadeIn(cut_line), FadeIn(cut_lbl), run_time=0.25)
        self.play(cut_x.animate.set_value(0.15), run_time=0.85, rate_func=smooth)
        self.play(cut_x.animate.set_value(2.1), run_time=1.0, rate_func=smooth)
        self.play(cut_x.animate.set_value(1.0), run_time=0.65, rate_func=smooth)
        self.finish()


class S09ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        ab = make_ab_panels()
        self.add(badge, ab.panel_a_bg, ab.panel_b_bg, ab.pa, ab.pb, ab.a_meta, ab.b_meta, ab.xlabel, ab.stag)

        # Panel A builds across its spoken sentence
        self.at("flash a")
        self.play(Create(ab.c_a0), Create(ab.c_a1), FadeIn(ab.f_a0), FadeIn(ab.f_a1), run_time=1.5)
        self.play(FadeIn(ab.ma0), FadeIn(ab.ma1), GrowFromCenter(ab.shift_a), FadeIn(ab.shift_a_lab), run_time=1.0)
        self.play(GrowArrow(ab.sd_a), FadeIn(ab.sd_a_lab), run_time=0.9)

        # Panel B builds across its spoken sentence
        self.at("against glare")
        self.play(Create(ab.c_b0), Create(ab.c_b1), FadeIn(ab.f_b0), FadeIn(ab.f_b1), run_time=1.5)
        self.play(FadeIn(ab.mb0), FadeIn(ab.mb1), GrowFromCenter(ab.shift_b), FadeIn(ab.shift_b_lab), run_time=1.0)
        self.play(GrowArrow(ab.sd_b), FadeIn(ab.sd_b_lab), run_time=0.9)

        # Question banner at top, clear of left badge and right Hex corner
        self.at("which flash is easier")
        q_box = RoundedRectangle(corner_radius=0.14, width=6.6, height=0.68, stroke_color=AMBER, stroke_width=3,
                                 fill_color=AMBER, fill_opacity=0.16).move_to([0.95, 2.95, 0])
        q_txt = T("Which flash is easier to detect?", 30, AMBER, weight=BOLD).move_to(q_box)
        self.play(FadeIn(VGroup(q_box, q_txt), shift=DOWN * 0.1), run_time=0.6)
        self.finish()


class S10Pause(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        ab = make_ab_panels()
        q_box = RoundedRectangle(corner_radius=0.14, width=6.6, height=0.68, stroke_color=AMBER, stroke_width=3,
                                 fill_color=AMBER, fill_opacity=0.16).move_to([0.95, 2.95, 0])
        q_txt = T("Which flash is easier to detect?", 30, AMBER, weight=BOLD).move_to(q_box)
        ring, run = countdown(self.narration_s, center=(5.75, 2.95, 0), radius=0.34, color=AMBER)
        self.add(badge, ab, q_box, q_txt, ring)
        self.play(run)
        self.finish()


class S11ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        ab = make_ab_panels()
        q_box = RoundedRectangle(corner_radius=0.14, width=6.6, height=0.68, stroke_color=AMBER, stroke_width=3,
                                 fill_color=AMBER, fill_opacity=0.16).move_to([0.95, 2.95, 0])
        q_txt = T("Which flash is easier to detect?", 30, AMBER, weight=BOLD).move_to(q_box)
        q_banner = VGroup(q_box, q_txt)
        self.add(badge, ab, q_banner)

        # Clear banner & highlight Panel A in AMBER
        self.at("flash a")
        frame_a = RoundedRectangle(corner_radius=0.18, width=11.9, height=2.22, stroke_color=AMBER, stroke_width=4.5,
                                   fill_opacity=0.0).move_to(ab.panel_a_bg)
        frame_a.layout_ok = True
        self.play(FadeOut(q_banner), Create(frame_a), run_time=1.2)

        self.at("its shift")
        self.play(Indicate(VGroup(ab.shift_a, ab.shift_a_lab), color=AMBER, scale_factor=1.12), run_time=0.85)
        self.at("its noise is quieter")
        self.play(Indicate(VGroup(ab.sd_a, ab.sd_a_lab), color=AMBER, scale_factor=1.15), run_time=0.95)
        self.play(Indicate(VGroup(ab.sd_b, ab.sd_b_lab), color=GRAY, scale_factor=1.15), run_time=0.95)

        self.at("6 divided by 3")
        dp_a = T("d′ = 6 ÷ 3 = 2", 30, AMBER, weight=BOLD).move_to([3.95, 1.15, 0])
        self.play(Write(dp_a), run_time=1.5)

        self.at("8 divided by 8")
        dp_b = T("d′ = 8 ÷ 8 = 1", 30, AMBER, weight=BOLD).move_to([3.95, -1.25, 0])
        self.play(Write(dp_b), run_time=1.5)

        # True computed overlap polygons with neutral light hatching
        self.at("curves overlap")
        ov_a = overlap_polygon(ab.pa, 0, 3, 6, 3, color=TEXT, opacity=0.30)
        ov_b = overlap_polygon(ab.pb, 0, 8, 8, 8, color=TEXT, opacity=0.30)
        self.play(FadeIn(ov_a[0]), FadeIn(ov_b[0]), Create(ov_a[1]), Create(ov_b[1]), run_time=2.2)
        self.finish()


class S12GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        bench = bench_frame()
        lamp = test_lamp(center=(-4.55, -0.55, 0), radius=0.84)
        stag = scope_tag("schematic")
        self.add(badge, bench, lamp, stag)

        # Cue from TASK.md: Hex hops College -> Graduate on "in yes or"
        self.at("in yes or")
        hop_badge(self, badge, 3, run_time=0.55)

        def ctrl_card(title, y_center):
            bg = RoundedRectangle(corner_radius=0.14, width=8.2, height=1.32, stroke_color=SLATE_EDGE,
                                  stroke_width=2.5, fill_color=SLATE_LIGHT, fill_opacity=0.96).move_to([1.3, y_center, 0])
            bg.layout_ok = True
            tl = T(title, 26, TEXT, weight=BOLD).move_to([-2.45, y_center, 0], aligned_edge=LEFT)
            return VGroup(bg, tl)

        # Panel 1: Blank trials
        c1 = ctrl_card("Blank trials", 0.72)
        p1_marks = VGroup(*[
            tick_mark(k, size=0.24).move_to([0.35 + i * 0.56, 0.72, 0])
            for i, k in enumerate(["no", "no", "false_alarm", "no", "no"])
        ])
        fa_lbl = T("False alarm", 22, CORAL, weight=BOLD).move_to([4.0, 0.96, 0])
        bias_tag = T("bias?", 24, CORAL, weight=BOLD).move_to([4.0, 0.48, 0])
        self.at("blank trials")
        self.play(FadeIn(c1, shift=RIGHT * 0.12), run_time=0.4)
        for mk in p1_marks:
            self.play(FadeIn(mk, scale=1.15), run_time=0.22)
        self.play(FadeIn(fa_lbl), run_time=0.3)

        self.at("many suggest")
        extra_fa = VGroup(
            tick_mark("false_alarm", size=0.24).move_to([0.35 + 1 * 0.56, 0.72, 0]),
            tick_mark("false_alarm", size=0.24).move_to([0.35 + 3 * 0.56, 0.72, 0]),
        )
        self.play(
            ReplacementTransform(p1_marks[1], extra_fa[0]),
            ReplacementTransform(p1_marks[3], extra_fa[1]),
            FadeIn(bias_tag, scale=1.1),
            run_time=0.65,
        )

        # Panel 2: Easy trials
        c2 = ctrl_card("Easy trials", -0.82)
        p2_marks = VGroup(*[
            tick_mark(k, size=0.24).move_to([0.35 + i * 0.56, -0.82, 0])
            for i, k in enumerate(["yes", "yes", "lapse", "yes", "yes"])
        ])
        lapse_lbl = T("Possible lapse", 22, CORAL, weight=BOLD).move_to([4.0, -0.82, 0])
        self.at("missed easy")
        self.play(FadeIn(c2, shift=RIGHT * 0.12), lamp.glow.animate.set_fill(TEAL, opacity=0.92), run_time=0.4)
        for mk in p2_marks:
            self.play(FadeIn(mk, scale=1.15), run_time=0.22)
        self.play(FadeIn(lapse_lbl), lamp.glow.animate.set_fill(TEAL, opacity=0.0), run_time=0.35)

        # Panel 3: Masked scoring
        c3 = ctrl_card("Masked scoring", -2.36)
        clip_board = RoundedRectangle(corner_radius=0.08, width=0.92, height=0.86, stroke_color=TEXT, stroke_width=2.5,
                                      fill_color="#141923", fill_opacity=1.0).move_to([0.95, -2.36, 0])
        clip_lines = VGroup(*[
            Line([-0.28, y, 0], [0.28, y, 0], color=AMBER, stroke_width=3) for y in [0.18, 0.0, -0.18]
        ]).move_to(clip_board)
        key_card = RoundedRectangle(corner_radius=0.08, width=1.15, height=0.82, stroke_color=GRAY, stroke_width=2.5,
                                    fill_color="#2A3242", fill_opacity=1.0).move_to([2.85, -2.36, 0])
        key_back = T("key ?", 22, GRAY, weight=BOLD).move_to(key_card)
        key_front = T("key", 24, TEAL, weight=BOLD).move_to(key_card)
        lock_lbl = T("blind", 24, TEAL, weight=BOLD).move_to([4.35, -2.36, 0])
        self.at("hiding the flash")
        self.play(FadeIn(c3, shift=RIGHT * 0.12), FadeIn(clip_board), FadeIn(clip_lines),
                  FadeIn(key_card), FadeIn(key_back), FadeIn(lock_lbl), run_time=0.65)

        self.at("reduces grading bias")
        self.play(
            key_card.animate.set_stroke(TEAL),
            swap(key_back, key_front, run_time=0.55),
            run_time=0.65,
        )
        self.finish()


class S13GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        bench = bench_frame()
        stag = scope_tag("schematic")
        self.add(badge, bench, stag)

        P = Plot(
            box=(-3.8, 3.8, -2.1, 1.15),
            xr=(-10, 16), yr=(0.0, 0.16),
            xticks=(), yticks=(),
            color=TEXT, stroke=2.5,
        )
        f0 = curve_fill(P, lambda x: norm_pdf(x, 0, 3), GRAY, opacity=0.18)
        f1 = curve_fill(P, lambda x: norm_pdf(x, 6, 3), TEAL, opacity=0.18)
        c0 = P.curve(lambda x: norm_pdf(x, 0, 3), color=GRAY, width=4.5, n=160)
        c1 = P.curve(lambda x: norm_pdf(x, 6, 3), color=TEAL, width=4.5, n=160)
        pair_grp = VGroup(P, f0, f1, c0, c1)
        self.play(FadeIn(pair_grp), run_time=0.5)

        self.at("equally wide")
        sd0 = Arrow(P.pt(0, 0.08), P.pt(-3, 0.08), buff=0, color=GRAY, stroke_width=4, tip_length=0.14)
        sd1 = Arrow(P.pt(6, 0.08), P.pt(9, 0.08), buff=0, color=GRAY, stroke_width=4, tip_length=0.14)
        sd0_l = T("SD", 24, GRAY, weight=BOLD).move_to(P.pt(-4.8, 0.095))
        sd1_l = T("SD", 24, GRAY, weight=BOLD).move_to(P.pt(10.8, 0.095))
        eq_lbl = T("equal spread assumed", 28, GRAY, weight=BOLD).move_to([0.0, 1.85, 0])
        self.play(GrowArrow(sd0), GrowArrow(sd1), FadeIn(sd0_l), FadeIn(sd1_l), FadeIn(eq_lbl), run_time=0.95)

        # Transform into threshold graph at left + 'dark screen' test lamp badge inside bench border
        self.at("flash threshold")
        TP = Plot(
            box=(-4.8, 0.55, -2.05, 0.68),
            xr=(0, 9), yr=(50, 100),
            xticks=(), yticks=[(50, "50%"), (75, "75%"), (100, "100%")],
            xlabel="brightness", ylabel="% correct",
            color=TEXT, size=22, label_size=24, stroke=2.5,
        )
        t_shade = curve_fill(TP, psycho_2afc_pct, AMBER, opacity=0.14)
        t_b = ValueTracker(0.05)
        t_live = TP.live_curve(psycho_2afc_pct, t_b, color=AMBER, width=5)
        t_dot = TP.dot(lambda: t_b.get_value(), lambda: psycho_2afc_pct(t_b.get_value()), color=AMBER, ring=TEXT, radius=0.10)
        t_h = DashedLine(TP.pt(0, 75), TP.pt(4.5, 75), color=AMBER, stroke_width=3, dash_length=0.1)
        t_v = DashedLine(TP.pt(4.5, 75), TP.pt(4.5, 50), color=AMBER, stroke_width=3, dash_length=0.1)
        t_lbl = T("Threshold", 24, AMBER, weight=BOLD).move_to(TP.pt(6.3, 55.0))
        ds_sq = RoundedRectangle(corner_radius=0.07, width=0.42, height=0.42, stroke_color=TEXT, stroke_width=2,
                                 fill_color="#0D1118", fill_opacity=1.0).move_to([-1.85, 1.24, 0])
        ds_lbl = T("dark screen", 24, TEXT).next_to(ds_sq, RIGHT, buff=0.14)
        self.play(
            FadeOut(VGroup(pair_grp, sd0, sd1, sd0_l, sd1_l, eq_lbl), run_time=0.4),
            Create(TP, run_time=0.5),
        )
        self.add(t_live, t_dot)
        self.play(t_b.animate.set_value(9.0), run_time=1.4, rate_func=smooth)
        self.play(FadeIn(t_shade), Create(t_h), Create(t_v), FadeIn(t_lbl, shift=UP * 0.06), run_time=0.8)
        self.play(FadeIn(ds_sq), FadeIn(ds_lbl, shift=RIGHT * 0.06), run_time=0.6)
        self.play(Indicate(VGroup(ds_sq, ds_lbl), color=TEXT, scale_factor=1.05), run_time=0.7)

        # Multi-node circuit diagram with '?' — edges stop strictly at circle rims!
        self.at("detection alone")
        r_node = 0.34
        n_pos = [np.array(p) for p in [[2.15, 0.30, 0], [2.15, -1.15, 0], [3.65, -0.42, 0], [5.05, 0.15, 0], [5.05, -1.00, 0]]]
        nodes = VGroup(*[
            Circle(radius=r_node, stroke_color=GRAY, stroke_width=3, fill_color=SLATE_LIGHT, fill_opacity=1.0).move_to(p)
            for p in n_pos
        ])

        def rim_edge(a, b):
            d = (b - a) / np.linalg.norm(b - a)
            return Line(a + d * r_node, b - d * r_node, color=GRAY, stroke_width=3)

        edges = VGroup(
            rim_edge(n_pos[0], n_pos[2]),
            rim_edge(n_pos[1], n_pos[2]),
            rim_edge(n_pos[2], n_pos[3]),
            rim_edge(n_pos[2], n_pos[4]),
        )
        self.play(Create(edges), FadeIn(nodes), run_time=1.0)

        self.at("which cells")
        q_node = T("?", 28, TEXT, weight=BOLD).move_to(n_pos[2])
        c_lbl = T("Cells needed", 26, TEXT, weight=BOLD).move_to([3.65, -2.05, 0])
        self.play(FadeIn(q_node, scale=1.15), FadeIn(c_lbl, shift=UP * 0.08), run_time=0.6)
        self.finish()


class S14GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        bench = bench_frame()
        stag = scope_tag("schematic")
        self.add(badge, bench, stag)

        # 1. Rod sensitivity inferred (dim TEAL flash + small yes/no tally)
        dim_lamp = test_lamp(center=(-1.5, -0.25, 0), radius=0.88)
        tally = VGroup(*[
            tick_mark(k, size=0.30).move_to([0.55 + i * 0.58, -0.25, 0])
            for i, k in enumerate(["yes", "no", "yes", "yes", "no"])
        ])
        lbl1 = T("Rod sensitivity inferred", 34, TEAL, weight=BOLD).move_to([0.0, -1.95, 0])
        g1 = VGroup(dim_lamp, tally)
        self.play(FadeIn(g1), FadeIn(lbl1, shift=UP * 0.1), run_time=0.55)
        self.play(dim_lamp.glow.animate.set_fill(TEAL, opacity=0.28), run_time=0.85)
        self.play(dim_lamp.glow.animate.set_fill(TEAL, opacity=0.06), run_time=0.65)

        # 2. Cochlear implants (electrode-array object)
        self.at("cochlear implants")
        carrier = Arc(radius=1.05, start_angle=-0.5, angle=PI * 1.15, color=TEXT, stroke_width=9).move_to([0.0, -0.2, 0])
        contacts = VGroup(*[
            Dot(carrier.point_from_proportion(p), radius=0.12, color=TEAL)
            for p in np.linspace(0.1, 0.9, 6)
        ])
        lead = Line(carrier.get_start(), carrier.get_start() + RIGHT * 1.15, color=TEXT, stroke_width=5)
        lbl2 = T("Cochlear implants", 34, TEAL, weight=BOLD).move_to([0.0, -1.95, 0])
        g2 = VGroup(carrier, contacts, lead)
        self.play(FadeOut(g1, run_time=0.25), swap(lbl1, lbl2, run_time=0.4), FadeIn(g2), run_time=0.45)
        self.play(LaggedStart(*[Indicate(c, color=AMBER, scale_factor=1.35) for c in contacts], lag_ratio=0.14), run_time=1.0)

        # 3. Combining senses (light pulse + vibration wave -> AMBER bar)
        self.at("senses combine")
        l_pulse = Line([-2.8, 0.30, 0], [-0.4, 0.30, 0], color=TEAL, stroke_width=7)
        xs = np.linspace(-2.8, -0.4, 50)
        w_line = VMobject(stroke_color=TEAL, stroke_width=5)
        w_line.set_points_as_corners([np.array([x, -0.60 + 0.24 * np.sin(10 * x), 0]) for x in xs])
        a1 = Arrow([-0.35, 0.30, 0], [0.85, -0.15, 0], buff=0.05, color=TEXT, stroke_width=4, tip_length=0.16)
        a2 = Arrow([-0.35, -0.60, 0], [0.85, -0.15, 0], buff=0.05, color=TEXT, stroke_width=4, tip_length=0.16)
        res_bar = RoundedRectangle(corner_radius=0.1, width=2.15, height=0.72, stroke_color=AMBER, stroke_width=3.5,
                                   fill_color=AMBER, fill_opacity=0.18).move_to([2.1, -0.15, 0])
        res_lbl = T("combined", 26, TEXT, weight=BOLD).move_to(res_bar)
        lbl3 = T("Combining senses", 34, AMBER, weight=BOLD).move_to([0.0, -1.95, 0])
        g3 = VGroup(l_pulse, w_line, a1, a2, res_bar, res_lbl)
        self.play(FadeOut(g2, run_time=0.25), swap(lbl2, lbl3, run_time=0.4), FadeIn(g3), run_time=0.55)
        self.play(res_bar.animate.set_stroke(AMBER, width=5.5), run_time=0.7)
        self.finish()


class S15Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        bench = bench_frame()
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.65,
            y_bottom=-2.45,
            spacing=1.32,
            text_w=5.1,
            hex_h=0.68,
            level_size=24,
            title_size=24,
            note_size=22,
        )
        b_right = RoundedRectangle(corner_radius=0.18, width=5.4, height=4.4, stroke_color=SLATE_EDGE,
                                   stroke_width=3, fill_color=SLATE, fill_opacity=0.96).move_to([3.6, -0.45, 0])
        b_right.layout_ok = True
        b_right.set_z_index(-5)
        P = Plot(
            box=(1.25, 5.95, -1.95, 0.72),
            xr=(-10, 16), yr=(0.0, 0.16),
            xticks=(), yticks=(),
            xlabel="Internal response",
            color=TEXT, stroke=2.5, label_size=24,
        )
        f0 = curve_fill(P, lambda x: norm_pdf(x, 0, 3), GRAY, opacity=0.20)
        f1 = curve_fill(P, lambda x: norm_pdf(x, 6, 3), TEAL, opacity=0.20)
        c0 = P.curve(lambda x: norm_pdf(x, 0, 3), color=GRAY, width=4.5, n=160)
        c1 = P.curve(lambda x: norm_pdf(x, 6, 3), color=TEAL, width=4.5, n=160)
        dp_lbl = T("d′ = 2", 34, AMBER, weight=BOLD).move_to([3.6, 1.25, 0])
        stag = scope_tag("schematic")

        # Carry the bench from s14_grad_enabled so there is never an empty/black transition frame
        self.add(badge, bench, stag)
        self.play(
            ReplacementTransform(badge, lad),
            ReplacementTransform(bench, b_right),
            FadeIn(P),
            FadeIn(f0),
            FadeIn(f1),
            FadeIn(c0),
            FadeIn(c1),
            FadeIn(dp_lbl),
            run_time=0.65,
        )

        self.at("psychophysics")
        r0 = lad.fill(0, "Repeated tests measure detection")
        self.play(FadeIn(r0, shift=RIGHT * 0.12), run_time=0.45)

        self.at("what")
        r1 = lad.fill(1, "Forced choice sets chance at 50%")
        self.play(FadeIn(r1, shift=RIGHT * 0.12), run_time=0.45)

        self.at("detects")
        r2 = lad.fill(2, "d′ compares signal shift to noise")
        self.play(FadeIn(r2, shift=RIGHT * 0.12), run_time=0.45)

        self.at("repeated")
        r3 = lad.fill(3, "Controls test bias and lapses")
        self.play(FadeIn(r3, shift=RIGHT * 0.12), run_time=0.5)
        self.finish()


class S16End(EndCard):
    LINE = "Psychophysics measures what a mind detects\nwith repeated tests that account for noise and bias."
