"""
Patch Clamp, From Single Channels to Controls  (method-patch-clamp-ladder)

COLOUR MAP (one colour per concept, kept across every scene):
    MEMBRANE  = "#5F7DA0"  (SLATE-BLUE)  cell membrane bilayer and cell outline
    CHANNEL   = TEAL       (#3FB8C0)     ion channel pores and gates
    CURRENT   = GOLD       (#D4A843)     charged particles (ions), current traces, step-height braces
    PIPETTE   = "#D8E8F2"  (ICE-WHITE)   glass pipette, electrodes, glass dish, stethoscope bell
    AMP       = "#E88B3A"  (ORANGE)      measuring box / amplifier
    SEAL      = "#6EC96E"  (GREEN)       gigaseal ring and seal-resistance readout
    LEAK      = "#FC6255"  (RED)         leak current arrows around rim
    OPEN_TIME = "#A678E2"  (PURPLE)      open-time shading and open-probability ruler bars
    TEXT      = "#E8EAF0"                primary labels, neutral vial/compound tags
    GREY      = "#8B93A1"                axes, dashed zero line, "schematic" tag

CARRIED WORLD:
    A SLATE-BLUE cell membrane studded with TEAL ion channel pores that open and shut on
    deterministic schedules, passing GOLD ion dots only while open. An ICE-WHITE glass pipette
    lowers onto one pore, forms a GREEN gigaseal against the membrane, connects to an ORANGE
    amplifier (plus bath reference electrode), and records a computed GOLD current trace below.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
    s00_g7_hook       Seven TEAL pores open/shut on seeded schedules; GOLD ions cross only open
                      pores and sum into a live combined GOLD current trace below.
    s02_g7_analogy    Stethoscope bell morphs into an ICE-WHITE glass pipette sealed over one
                      TEAL pore; wired ORANGE box draws the one-channel GOLD trace synced to it
                      while outside pores keep opening/shutting.
    s03_hs_seal       Pipette tip lowers; RED rim-leak arrows shrink as membrane domes and a GREEN
                      gigaseal forms; computed seal resistance climbs past >1 GOhm and SNR rises.
    s04_hs_clamp      Amplifier locks voltage (dial fixed), current meter runs; single channel
                      steps draw, then stronger suction ruptures only the inner patch (gigaseal
                      stays intact) to show the summed whole-cell GOLD trace.
    s05_hs_uses       Pipette+trace shift left while three small schematic objects pop in one per
                      clause (neuron, vial+plugged pore, heart-muscle cell) with live GOLD traces.
    s06_col_readout   Large idealized downward step trace computed from one TEAL pore; vertical
                      step-height brace, live ion-count ticker, brief 2-channel stacked inset,
                      and PURPLE open-time shading with Po formula.
    s07_col_predict   Two stacked computed traces on 1,000 ms axes: before (40+60+50+50 = 200 ms)
                      and after compound (80+120+100+110+90 = 500 ms), both 2 pA, plus question card.
    s09_col_answer    Matching 2 pA braces highlight; copies of PURPLE open intervals lift off and
                      pack end-to-end on a 1,000 ms ruler, building 200/1000 = 0.2 then 500/1000 = 0.5.
    s10_grad_controls High-resistance GREEN readout falls -> RED leak thickens & GOLD trace grows
                      noisy with baseline drift; washout slides vial away as Po drops 0.5 -> 0.2,
                      then alternative trace stays near 0.5 with neutral uncertainty tags.
    s11_grad_limits   A raw trace with two brief closures feeds a real moving-average filter that
                      erases the brief closures; apparent open time shades PURPLE, then pulls back
                      to the single cell in its glass dish.
    s12_grad_enabled  Pipette at left; three small schematic objects pop in one per clause (hair
                      bundle+pore, glucose vial+cell granules, synapse gap with dots crossing).
    s13_close         Corner badge expands into the full HopLadder at left; four rung titles fill
                      on cue while cell at right switches intact single-channel -> whole-cell trace.
"""

from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ colour map
MEMBRANE = "#5F7DA0"   # SLATE-BLUE
CHANNEL = TEAL         # #3FB8C0
CURRENT = GOLD         # #D4A843
PIPETTE = "#D8E8F2"    # ICE-WHITE
AMP = "#E88B3A"        # ORANGE
SEAL = "#6EC96E"       # GREEN
LEAK = "#FC6255"       # RED
OPEN_TIME = "#A678E2"  # PURPLE

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]

# Exact intervals (start_ms, end_ms) for s07 / s08 / s09
BEFORE_INTERVALS = [(90, 130), (260, 320), (520, 570), (770, 820)]            # 40+60+50+50 = 200 ms
AFTER_INTERVALS = [(50, 130), (220, 340), (430, 530), (610, 720), (810, 900)]  # 80+120+100+110+90 = 500 ms


# ------------------------------------------------------------------ deterministic channel model
def generate_events(seed, t_end, p_open=0.35, mean_open=0.65, min_dur=0.22):
    """Fixed-seed alternating closed/open intervals [(t0, t1), ...] over [0, t_end]."""
    rng = np.random.default_rng(seed)
    mean_closed = mean_open * (1.0 - p_open) / max(p_open, 1e-3)
    events = []
    t = float(rng.uniform(0.05, 0.4))
    is_open = bool(rng.random() < p_open)
    while t < t_end:
        mean = mean_open if is_open else mean_closed
        dur = max(min_dur, float(rng.exponential(mean)))
        t_next = min(t_end, t + dur)
        if is_open and t_next - t > 0.08:
            events.append((t, t_next))
        t = t_next
        is_open = not is_open
    return events


def is_open_at(events, t):
    for a, b in events:
        if a <= t <= b:
            return True
    return False


def open_frac_at(events, t, ramp=0.045):
    """Smooth 0..1 opening state for visual gate motion (fast snap)."""
    best = 0.0
    for a, b in events:
        if a - ramp <= t <= b + ramp:
            if a <= t <= b:
                return 1.0
            if t < a:
                best = max(best, (t - (a - ramp)) / ramp)
            else:
                best = max(best, ((b + ramp) - t) / ramp)
    return float(np.clip(best, 0.0, 1.0))


def step_current(events_list, t):
    """Summed number of open channels at time t (0..N)."""
    return sum(1.0 for evs in events_list if is_open_at(evs, t))


def advance_to(scene, tracker, target_time, extra_anims=None):
    """Advance scene clock AND tracker together so scenes never overrun narration_s."""
    now = scene.elapsed()
    dur = max(0.0, target_time - now)
    if dur < 0.05:
        if extra_anims:
            scene.play(*extra_anims, run_time=0.25)
            tracker.set_value(scene.elapsed())
        return
    anims = [tracker.animate(rate_func=linear).set_value(target_time)]
    if extra_anims:
        anims.extend(extra_anims)
    scene.play(*anims, run_time=dur, rate_func=linear)


def interval_trace_points(plot, intervals_ms, amp_pa=2.0, y_zero=0.0):
    """Exact square downward steps on a Plot with x in ms and y in pA (0 at top, -amp_pa open)."""
    pts = [plot.pt(0, y_zero)]
    for a, b in intervals_ms:
        pts.append(plot.pt(a, y_zero))
        pts.append(plot.pt(a, y_zero - amp_pa))
        pts.append(plot.pt(b, y_zero - amp_pa))
        pts.append(plot.pt(b, y_zero))
    pts.append(plot.pt(plot.xr[1], y_zero))
    m = VMobject(stroke_color=CURRENT, stroke_width=5, fill_opacity=0)
    m.set_points_as_corners(pts)
    return m


# ------------------------------------------------------------------ level badge (shared helper)
def level_badge(level_index):
    """Mini hop ladder inside x -6.3..-3.6, y 1.7..3.5 with level name in GOLD bold size 32."""
    x = -6.02
    half = 0.19
    y_bot = 1.92
    spacing = 0.42
    top = y_bot + 3 * spacing
    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.12, 0], [x + s * half, top + 0.28, 0],
             color=TEXT, stroke_width=3.5) for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=4) for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([x - half * 0.85, y_bot + level_index * spacing, 0],
                [x + half * 0.85, y_bot + level_index * spacing, 0],
                color=GOLD, stroke_width=5)
    gold.set_cap_style(CapStyleType.ROUND)
    hx = hex_mascot(0.36)
    hx.move_to([x, y_bot + level_index * spacing + hx.height / 2 + 0.03, 0])
    gold.layout_ok = True
    hx.layout_ok = True
    ladder = VGroup(rails, rungs, gold, hx)
    name = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    if name.width > 2.05:
        name.scale(2.05 / name.width)
    name.move_to([-5.68, y_bot + 1.5 * spacing, 0], aligned_edge=LEFT)
    g = VGroup(ladder, name)
    g.ladder = ladder
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.name = name
    g.x = x
    g.y_bot = y_bot
    g.spacing = spacing
    g.level_index = level_index
    return g


def hop_badge(scene, badge, to_level, run_time=0.55):
    """Hex hops up one rung in a short arc, gold slides up, level name swaps cleanly."""
    target_y = badge.y_bot + to_level * badge.spacing
    new_name = T(LEVEL_NAMES[to_level], size=32, color=GOLD, weight=BOLD)
    if new_name.width > 2.05:
        new_name.scale(2.05 / new_name.width)
    new_name.move_to([-5.68, badge.y_bot + 1.5 * badge.spacing, 0], aligned_edge=LEFT)
    hex_target = [badge.x, target_y + badge.hex.height / 2 + 0.03, 0]
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(hex_target),
        badge.gold.animate.move_to([badge.x, target_y, 0]),
        FadeOut(badge.name, run_time=run_time * 0.45),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.play(
        FadeIn(new_name),
        run_time=0.22,
        rate_func=smooth,
    )
    scene.play(
        badge.hex.animate.shift(DOWN * 0.045),
        rate_func=there_and_back,
        run_time=0.16,
    )
    badge.name = new_name
    badge.level_index = to_level


# ------------------------------------------------------------------ shared schematic builders
def make_bilayer_segment(x0, x1, y, thickness=0.44):
    """Flat SLATE-BLUE membrane bilayer bar segment."""
    rect = Rectangle(width=max(0.02, x1 - x0), height=thickness,
                     fill_color=MEMBRANE, fill_opacity=0.88,
                     stroke_color=MEMBRANE, stroke_width=2)
    rect.move_to([(x0 + x1) / 2, y, 0])
    top = Line([x0, y + thickness / 2, 0], [x1, y + thickness / 2, 0],
               color="#8FB0D4", stroke_width=3)
    bot = Line([x0, y - thickness / 2, 0], [x1, y - thickness / 2, 0],
               color="#8FB0D4", stroke_width=3)
    return VGroup(rect, top, bot)


def make_membrane_with_pores(x0, x1, y, pore_xs, pore_w=0.42, thickness=0.44):
    """SLATE-BLUE membrane strip split cleanly at each pore_x."""
    xs = sorted(pore_xs)
    g = VGroup()
    cur = x0
    for px in xs:
        left_edge = px - pore_w / 2
        if left_edge > cur + 0.03:
            g.add(make_bilayer_segment(cur, left_edge, y, thickness))
        cur = px + pore_w / 2
    if x1 > cur + 0.03:
        g.add(make_bilayer_segment(cur, x1, y, thickness))
    return g


def make_pore_mob(px, py, open_f=0.0, pore_w=0.42, pore_h=0.62):
    """Two TEAL gate halves that slide apart when open_f goes 0 -> 1."""
    gap = 0.02 + 0.16 * open_f
    half_w = max(0.06, (pore_w - gap) / 2)
    l_bar = RoundedRectangle(corner_radius=0.04, width=half_w, height=pore_h,
                             fill_color=CHANNEL, fill_opacity=0.94,
                             stroke_color="#7FE0E6", stroke_width=1.8)
    r_bar = l_bar.copy()
    l_bar.move_to([px - gap / 2 - half_w / 2, py, 0])
    r_bar.move_to([px + gap / 2 + half_w / 2, py, 0])
    return VGroup(l_bar, r_bar)


def make_live_pores(pore_xs, py, events_list, t_tracker, pore_w=0.42, pore_h=0.62):
    """Always-redraw group of TEAL pores driven by their deterministic event schedules."""
    def mk():
        t = t_tracker.get_value()
        g = VGroup()
        for px, evs in zip(pore_xs, events_list):
            g.add(make_pore_mob(px, py, open_frac_at(evs, t), pore_w, pore_h))
        return g
    return always_redraw(mk)


def make_live_ions(pore_xs, py, events_list, t_tracker, direction=-1, travel=1.35,
                   n_per_pore=3, radius=0.075, speed=1.45):
    """GOLD charged particles crossing ONLY through pores that are open at time t."""
    def mk():
        t = t_tracker.get_value()
        g = VGroup()
        for idx, (px, evs) in enumerate(zip(pore_xs, events_list)):
            of = open_frac_at(evs, t)
            if of < 0.45:
                continue
            for k in range(n_per_pore):
                phase = (t * speed + k / n_per_pore + idx * 0.23) % 1.0
                y = py - direction * (travel * 0.55) + direction * phase * travel
                dx = 0.04 * np.sin(phase * TAU + idx + k)
                op = float(np.sin(phase * PI)) * of
                if op > 0.15:
                    d = Dot([px + dx, y, 0], radius=radius, color=CURRENT)
                    d.set_opacity(min(1.0, op * 1.2))
                    g.add(d)
        return g
    return always_redraw(mk)


def make_pipette(tip_x, tip_y, tip_w=0.92, top_w=2.05, height=2.9, stroke_w=5.5):
    """Hollow tapered ICE-WHITE glass pipette whose open rim sits at (tip_x, tip_y)."""
    l_pts = [
        [tip_x - tip_w / 2, tip_y, 0],
        [tip_x - tip_w / 2 - 0.12, tip_y + 0.75, 0],
        [tip_x - top_w / 2, tip_y + height, 0],
    ]
    r_pts = [
        [tip_x + tip_w / 2, tip_y, 0],
        [tip_x + tip_w / 2 + 0.12, tip_y + 0.75, 0],
        [tip_x + top_w / 2, tip_y + height, 0],
    ]
    left_wall = VMobject(stroke_color=PIPETTE, stroke_width=stroke_w, fill_opacity=0)
    left_wall.set_points_as_corners(l_pts)
    right_wall = VMobject(stroke_color=PIPETTE, stroke_width=stroke_w, fill_opacity=0)
    right_wall.set_points_as_corners(r_pts)
    fill_poly = Polygon(
        *l_pts, *reversed(r_pts),
        fill_color=PIPETTE, fill_opacity=0.14, stroke_opacity=0
    )
    return VGroup(fill_poly, left_wall, right_wall)


def make_amplifier_box(center, w=2.45, h=1.32, label="amplifier"):
    box = RoundedRectangle(corner_radius=0.16, width=w, height=h,
                           fill_color=AMP, fill_opacity=0.28,
                           stroke_color=AMP, stroke_width=4).move_to(center)
    txt = T(label, size=26, color=AMP, weight=BOLD).move_to(box)
    g = VGroup(box, txt)
    g.box = box
    g.label = txt
    return g


def make_vial(center, label=None, color=TEXT, scale=1.0):
    """Small neutral medicine/compound vial outline (no molecules drawn)."""
    body = RoundedRectangle(corner_radius=0.08, width=0.52, height=0.72,
                            stroke_color=color, stroke_width=3,
                            fill_color=color, fill_opacity=0.16).move_to(center)
    neck = Rectangle(width=0.26, height=0.18, stroke_color=color, stroke_width=2.6,
                     fill_color=color, fill_opacity=0.22).next_to(body, UP, buff=0)
    cap = Rectangle(width=0.34, height=0.1, stroke_color=color, stroke_width=2.2,
                    fill_color=color, fill_opacity=0.52).next_to(neck, UP, buff=0)
    liquid = Rectangle(width=0.42, height=0.34, stroke_opacity=0,
                       fill_color=color, fill_opacity=0.3)
    liquid.move_to([body.get_x(), body.get_bottom()[1] + 0.06 + 0.17, 0])
    g = VGroup(liquid, body, neck, cap).scale(scale)
    if label:
        lab = T(label, size=24, color=color).next_to(g, DOWN, buff=0.14)
        g.add(lab)
        g.label = lab
    return g


def make_scope(text="schematic", at=None):
    t = scope_tag(text, size=22, color=GREY)
    if at is not None:
        t.move_to(at)
    return t


def make_s07_shared_traces(show_vial=True, show_totals=True):
    """Exact shared builder for s07_col_predict, s08_pause, s09_col_answer."""
    p_top = Plot(
        box=(-4.1, 5.2, 0.35, 1.85),
        xr=(0, 1000), yr=(-2.6, 0.5),
        xticks=[], yticks=[],
        color=GREY, stroke=2.8
    )
    p_bot = Plot(
        box=(-4.1, 5.2, -1.75, -0.25),
        xr=(0, 1000), yr=(-2.6, 0.5),
        xticks=[0, 200, 400, 600, 800, 1000], yticks=[],
        xlabel="time (ms)",
        color=GREY, stroke=2.8, size=22, label_size=24
    )
    z_top = DashedLine(p_top.pt(0, 0), p_top.pt(1000, 0), color=GREY, stroke_width=2.2, dash_length=0.12)
    z_bot = DashedLine(p_bot.pt(0, 0), p_bot.pt(1000, 0), color=GREY, stroke_width=2.2, dash_length=0.12)
    z_top_lbl = M("0", 22, GREY).next_to(p_top.pt(0, 0), LEFT, buff=0.14)
    z_bot_lbl = M("0", 22, GREY).next_to(p_bot.pt(0, 0), LEFT, buff=0.14)

    lbl_before = T("before", 28, TEXT, weight=BOLD).move_to([-5.35, 1.35, 0])
    lbl_after = T("after\ncompound", 26, TEXT, weight=BOLD, line_spacing=0.85).move_to([-5.35, -0.62, 0])

    sh_top = VGroup(*[
        Polygon(
            p_top.pt(a, 0), p_top.pt(b, 0), p_top.pt(b, -2.0), p_top.pt(a, -2.0),
            fill_color=OPEN_TIME, fill_opacity=0.45, stroke_opacity=0
        ) for a, b in BEFORE_INTERVALS
    ])
    sh_bot = VGroup(*[
        Polygon(
            p_bot.pt(a, 0), p_bot.pt(b, 0), p_bot.pt(b, -2.0), p_bot.pt(a, -2.0),
            fill_color=OPEN_TIME, fill_opacity=0.45, stroke_opacity=0
        ) for a, b in AFTER_INTERVALS
    ])

    tr_top = interval_trace_points(p_top, BEFORE_INTERVALS, 2.0, 0.0)
    tr_bot = interval_trace_points(p_bot, AFTER_INTERVALS, 2.0, 0.0)

    b_top = Line(p_top.pt(965, 0), p_top.pt(965, -2.0), color=CURRENT, stroke_width=4.5)
    b_top_caps = VGroup(
        Line(p_top.pt(950, 0), p_top.pt(980, 0), color=CURRENT, stroke_width=3.8),
        Line(p_top.pt(950, -2.0), p_top.pt(980, -2.0), color=CURRENT, stroke_width=3.8),
    )
    b_top_lbl = M("2 pA", 24, CURRENT).next_to(b_top, RIGHT, buff=0.14)

    b_bot = Line(p_bot.pt(965, 0), p_bot.pt(965, -2.0), color=CURRENT, stroke_width=4.5)
    b_bot_caps = VGroup(
        Line(p_bot.pt(950, 0), p_bot.pt(980, 0), color=CURRENT, stroke_width=3.8),
        Line(p_bot.pt(950, -2.0), p_bot.pt(980, -2.0), color=CURRENT, stroke_width=3.8),
    )
    b_bot_lbl = M("2 pA", 24, CURRENT).next_to(b_bot, RIGHT, buff=0.14)

    tot_top = M("200 ms open / 1,000 ms", 24, OPEN_TIME).move_to([2.9, 2.05, 0])
    tot_bot = M("500 ms open / 1,000 ms", 24, OPEN_TIME).move_to([2.9, -0.05, 0])

    vial = make_vial([-5.35, -1.62, 0], color=TEXT, scale=0.64)

    all_g = VGroup(
        p_top, p_bot, z_top, z_bot, z_top_lbl, z_bot_lbl,
        lbl_before, lbl_after,
        sh_top, sh_bot, tr_top, tr_bot,
        b_top, b_top_caps, b_top_lbl,
        b_bot, b_bot_caps, b_bot_lbl,
    )
    if show_totals:
        all_g.add(tot_top, tot_bot)
    if show_vial:
        all_g.add(vial)

    return dict(
        group=all_g,
        p_top=p_top, p_bot=p_bot,
        z_top=z_top, z_bot=z_bot, z_top_lbl=z_top_lbl, z_bot_lbl=z_bot_lbl,
        lbl_before=lbl_before, lbl_after=lbl_after,
        sh_top=sh_top, sh_bot=sh_bot, tr_top=tr_top, tr_bot=tr_bot,
        brace_top=VGroup(b_top, b_top_caps, b_top_lbl),
        brace_bot=VGroup(b_bot, b_bot_caps, b_bot_lbl),
        tot_top=tot_top, tot_bot=tot_bot,
        vial=vial,
    )


# ------------------------------------------------------------------ S00: Hook
class S00G7Hook(SpokenScene):
    def construct(self):
        pore_xs = [-4.5, -3.0, -1.5, 0.0, 1.5, 3.0, 4.5]
        mem_y = 0.6
        evs = [generate_events(100 + i, 13.0, p_open=0.38, mean_open=0.72) for i in range(len(pore_xs))]
        t = ValueTracker(0.0)

        dish = VGroup(
            Line([-6.1, -0.46, 0], [6.1, -0.46, 0], color=PIPETTE, stroke_width=3.5, stroke_opacity=0.45),
            Line([-6.1, -0.46, 0], [-6.1, 2.0, 0], color=PIPETTE, stroke_width=3.5, stroke_opacity=0.45),
            Line([6.1, -0.46, 0], [6.1, 2.0, 0], color=PIPETTE, stroke_width=3.5, stroke_opacity=0.45),
        )
        strip = make_membrane_with_pores(-5.9, 5.9, mem_y, pore_xs, pore_w=0.44, thickness=0.48)
        pores = make_live_pores(pore_xs, mem_y, evs, t, pore_w=0.44, pore_h=0.68)
        ions = make_live_ions(pore_xs, mem_y, evs, t, direction=-1, travel=1.8, n_per_pore=3, radius=0.08, speed=1.35)

        mem_lbl = T("cell membrane", 28, MEMBRANE, weight=BOLD).move_to([-4.2, 1.68, 0])
        ch_lbl = T("ion channels", 28, CHANNEL, weight=BOLD).move_to([-0.85, 1.68, 0])
        ion_lbl = T("charged particles", 26, CURRENT, weight=BOLD).move_to([3.9, 1.68, 0])
        tag = make_scope("schematic")

        plot = Plot(
            box=(-5.5, 5.5, -3.05, -0.95),
            xr=(0, 12.2), yr=(-0.2, 6.2),
            xticks=[], yticks=[],
            color=GREY, stroke=2.8
        )
        tr_lbl = T("combined current", 26, CURRENT, weight=BOLD).move_to([-3.65, -0.78, 0])

        def trace_mk():
            t_now = t.get_value()
            if t_now < 0.05:
                return VMobject()
            xs = np.linspace(0, t_now, max(4, int(t_now * 28)))
            pts = [plot.pt(x, step_current(evs, x)) for x in xs]
            m = VMobject(stroke_color=CURRENT, stroke_width=5, fill_opacity=0)
            m.set_points_as_corners(pts)
            return m

        live_tr = always_redraw(trace_mk)

        focus_ring = Circle(radius=0.55, color=GOLD, stroke_width=5).move_to([0.0, mem_y, 0])
        q_chip = chip("?", GOLD, size=34, pad=0.14).move_to([1.05, 1.32, 0])

        self.add(dish, strip, pores, ions, tag)
        self.play(FadeIn(mem_lbl), run_time=0.35)
        advance_to(self, t, self.t_of("ion channels") - 0.15)
        self.play(FadeIn(ch_lbl), run_time=0.3)

        advance_to(self, t, self.t_of("charged particles") - 0.15)
        self.play(FadeIn(ion_lbl), run_time=0.3)

        advance_to(self, t, self.t_of("electric current") - 0.15)
        self.play(Create(plot), FadeIn(tr_lbl), run_time=0.4)
        self.add(live_tr)

        advance_to(self, t, self.t_of("measure just one") - 0.15)
        self.play(Create(focus_ring), FadeIn(q_chip), run_time=0.4)

        advance_to(self, t, self.narration_s + 0.35)
        self.finish()


# ------------------------------------------------------------------ S01: Title
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Patch Clamp, From Single Channels to Controls"


# ------------------------------------------------------------------ S02: Grade 7 Analogy
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = make_scope("schematic")

        pore_xs = [-4.2, -2.1, 0.0, 2.1, 4.2]
        mem_y = -0.3
        evs = [
            generate_events(201, 17.5, 0.35, 0.8),
            generate_events(202, 17.5, 0.35, 0.8),
            [(0.5, 2.2), (3.4, 5.1), (6.5, 8.8), (10.2, 12.6), (13.4, 16.5)],
            generate_events(204, 17.5, 0.35, 0.8),
            generate_events(205, 17.5, 0.35, 0.8),
        ]
        t = ValueTracker(0.0)

        strip = make_membrane_with_pores(-5.9, 5.9, mem_y, pore_xs, pore_w=0.46, thickness=0.48)
        pores = make_live_pores(pore_xs, mem_y, evs, t, pore_w=0.46, pore_h=0.68)

        def ions_mk():
            tn = t.get_value()
            g = VGroup()
            for idx, (px, ev) in enumerate(zip(pore_xs, evs)):
                if not is_open_at(ev, tn):
                    continue
                for k in range(3):
                    phase = (tn * 1.4 + k / 3 + idx * 0.23) % 1.0
                    y = mem_y + 1.45 * 0.55 - phase * 1.45
                    dx = 0.04 * np.sin(phase * TAU + idx + k)
                    op = float(np.sin(phase * PI))
                    if op > 0.15:
                        d = Dot([px + dx, y, 0], radius=0.08, color=CURRENT)
                        d.set_opacity(min(1.0, op * 1.2))
                        g.add(d)
            return g

        ions = always_redraw(ions_mk)

        bell = VGroup(
            Arc(radius=0.62, start_angle=0, angle=PI, color=PIPETTE, stroke_width=6.5).move_to([0.0, mem_y + 0.45, 0]),
            Line([-0.62, mem_y + 0.45, 0], [0.62, mem_y + 0.45, 0], color=PIPETTE, stroke_width=6.5),
            Line([0.0, mem_y + 1.07, 0], [0.0, mem_y + 2.25, 0], color=PIPETTE, stroke_width=6.5),
        )
        pip = make_pipette(0.0, mem_y + 0.24, tip_w=1.1, top_w=1.95, height=2.65)
        lbl_pc = T("patch clamp", 30, PIPETTE, weight=BOLD).move_to([-2.45, 1.85, 0])

        el_in = Line([0.0, mem_y + 2.45, 0], [0.0, mem_y + 1.1, 0], color=PIPETTE, stroke_width=3.8)
        wire_in = VMobject(stroke_color=PIPETTE, stroke_width=3.2, fill_opacity=0)
        wire_in.set_points_as_corners([[0.0, mem_y + 2.45, 0], [0.0, 2.55, 0], [3.55, 2.55, 0], [3.55, 1.9, 0]])
        amp = make_amplifier_box([3.55, 1.25, 0], w=2.3, h=1.22, label="meter")
        wire_ref = VMobject(stroke_color=PIPETTE, stroke_width=3.2, fill_opacity=0)
        wire_ref.set_points_as_corners([[4.7, 1.25, 0], [5.45, 1.25, 0], [5.45, mem_y + 0.85, 0]])
        # Clear of wire_ref: right below wire tip
        ref_lbl = T("ref.", 22, PIPETTE).move_to([5.85, mem_y + 0.65, 0])

        plot = Plot(box=(-5.2, 5.2, -3.1, -1.5), xr=(0, 16.5), yr=(-0.25, 1.35),
                    xticks=[], yticks=[], color=GREY, stroke=2.8)
        tr_lbl = T("one-channel current", 26, CURRENT, weight=BOLD).move_to([-3.25, -1.25, 0])
        readout_amp = M("a few trillionths of an amp", 26, CURRENT).move_to([2.65, -1.25, 0])

        def trace_mk():
            tn = t.get_value()
            if tn < 0.05:
                return VMobject()
            xs = list(np.linspace(0, tn, max(8, int(tn * 40))))
            if xs[-1] != tn:
                xs.append(tn)
            pts = [plot.pt(x, 1.0 if is_open_at(evs[2], x) else 0.0) for x in xs]
            m = VMobject(stroke_color=CURRENT, stroke_width=5, fill_opacity=0)
            m.set_points_as_corners(pts)
            return m

        live_tr = always_redraw(trace_mk)

        self.add(badge, strip, pores, ions, tag)
        advance_to(self, t, self.t_of("patch clamp") - 0.15)
        self.play(FadeIn(lbl_pc), run_time=0.35)

        advance_to(self, t, self.t_of("microscopic stethoscope") - 0.15)
        self.play(Create(bell), run_time=0.5)

        advance_to(self, t, self.t_of("glass tube") - 0.15)
        self.play(ReplacementTransform(bell, pip), run_time=0.6)

        advance_to(self, t, self.t_of("records just its current") - 0.15)
        self.play(Create(el_in), Create(wire_in), FadeIn(amp), Create(wire_ref), FadeIn(ref_lbl),
                  Create(plot), FadeIn(tr_lbl), run_time=0.65)
        self.add(live_tr)

        advance_to(self, t, self.t_of("few trillionths") - 0.15)
        self.play(FadeIn(readout_amp), run_time=0.35)

        advance_to(self, t, self.narration_s + 0.35)
        self.finish()


# ------------------------------------------------------------------ S03: High school Gigaseal
class S03HsSeal(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = make_scope("schematic")

        mem_y = -0.35
        pore_xs = [-3.6, 0.0, 3.6]
        evs = [
            generate_events(301, 18.0, 0.35, 0.8),
            [(1.2, 3.2), (5.0, 6.8), (8.2, 10.4), (11.8, 14.0), (14.6, 17.2)],
            generate_events(303, 18.0, 0.35, 0.8),
        ]
        t = ValueTracker(0.0)
        seal_p = ValueTracker(0.0)

        strip = make_membrane_with_pores(-5.9, 5.9, mem_y, pore_xs, pore_w=0.48, thickness=0.5)
        pores = make_live_pores(pore_xs, mem_y, evs, t, pore_w=0.48, pore_h=0.72)
        ions = make_live_ions(pore_xs, mem_y, evs, t, direction=-1, travel=1.45, n_per_pore=3, radius=0.08, speed=1.45)

        pip = make_pipette(0.0, mem_y + 0.78, tip_w=1.55, top_w=2.4, height=2.65, stroke_w=6)

        br_l = Line([-0.77, mem_y + 0.62, 0], [-0.77, mem_y + 0.46, 0], color=PIPETTE, stroke_width=3.2)
        br_r = Line([0.77, mem_y + 0.62, 0], [0.77, mem_y + 0.46, 0], color=PIPETTE, stroke_width=3.2)
        br_bar = Line([-0.77, mem_y + 0.54, 0], [0.77, mem_y + 0.54, 0], color=PIPETTE, stroke_width=3.2)
        br_lbl = T("1 µm", 28, PIPETTE, weight=BOLD).next_to(br_bar, RIGHT, buff=0.25)
        bracket = VGroup(br_l, br_r, br_bar, br_lbl)

        suc_arrows = VGroup(
            Arrow([-0.38, 0.72, 0], [-0.38, 1.62, 0], buff=0, color=PIPETTE, stroke_width=4.5, max_tip_length_to_length_ratio=0.35),
            Arrow([0.38, 0.72, 0], [0.38, 1.62, 0], buff=0, color=PIPETTE, stroke_width=4.5, max_tip_length_to_length_ratio=0.35),
        )

        seal_l = Line([-0.84, mem_y + 0.25, 0], [-0.66, mem_y + 0.25, 0], color=SEAL, stroke_width=10)
        seal_r = Line([0.66, mem_y + 0.25, 0], [0.84, mem_y + 0.25, 0], color=SEAL, stroke_width=10)
        seal_ring = VGroup(seal_l, seal_r)
        seal_lbl = T("gigaseal", 28, SEAL, weight=BOLD).move_to([-2.2, 0.55, 0])

        dome = ArcBetweenPoints([-0.74, mem_y + 0.25, 0], [0.74, mem_y + 0.25, 0], angle=-0.45,
                                color=MEMBRANE, stroke_width=6)

        leak_l = DashedLine([-0.55, mem_y + 0.34, 0], [-1.75, mem_y + 0.34, 0], color=LEAK, stroke_width=7, dash_length=0.14)
        leak_r = DashedLine([0.55, mem_y + 0.34, 0], [1.75, mem_y + 0.34, 0], color=LEAK, stroke_width=7, dash_length=0.14)
        leak_l_tip = Arrow([-1.55, mem_y + 0.34, 0], [-1.95, mem_y + 0.34, 0], buff=0, color=LEAK, stroke_width=7, max_tip_length_to_length_ratio=0.55)
        leak_r_tip = Arrow([1.55, mem_y + 0.34, 0], [1.95, mem_y + 0.34, 0], buff=0, color=LEAK, stroke_width=7, max_tip_length_to_length_ratio=0.55)
        leak_grp = VGroup(leak_l, leak_r, leak_l_tip, leak_r_tip)
        # Placed well above the SLATE-BLUE membrane bar
        leak_lbl = T("leak", 24, LEAK, weight=BOLD).move_to([2.35, mem_y + 0.72, 0])

        # Readout cleanly to the right of the pipette top wall (x > 1.25)
        res_val = ValueTracker(0.05)

        def res_box_mk():
            v = res_val.get_value()
            is_giga = v >= 1.0
            col = SEAL if is_giga else TEXT
            txt_s = "seal R > 1 GΩ" if is_giga else f"seal R = {v:.2f} GΩ"
            lbl = M(txt_s, 26, col)
            box = RoundedRectangle(corner_radius=0.14, width=4.05, height=0.86,
                                   stroke_color=col, stroke_width=2.8,
                                   fill_color=BG, fill_opacity=0.92).move_to([3.85, 1.85, 0])
            lbl.move_to(box)
            return VGroup(box, lbl)

        res_box = always_redraw(res_box_mk)
        gt1_lbl = T("> 1 billion ohms", 24, SEAL, weight=BOLD).move_to([3.85, 1.15, 0])

        plot = Plot(box=(-5.3, 5.3, -3.15, -1.55), xr=(0, 17.4), yr=(-0.85, 1.75),
                    xticks=[], yticks=[], color=GREY, stroke=2.8)
        rng_n = np.random.default_rng(309)
        noise_table = rng_n.normal(0.0, 1.0, size=600)

        def trace_mk():
            tn = t.get_value()
            if tn < 0.05:
                return VMobject()
            n_pts = max(6, int(tn * 32))
            xs = np.linspace(0, tn, n_pts)
            sp = seal_p.get_value()
            amp_n = 0.55 * (1.0 - 0.88 * sp)
            pts = []
            for i, x in enumerate(xs):
                sig = 1.0 if is_open_at(evs[1], x) else 0.0
                ns = noise_table[i % len(noise_table)] * amp_n
                pts.append(plot.pt(x, float(np.clip(sig + ns, -0.8, 1.7))))
            m = VMobject(stroke_color=CURRENT, stroke_width=4.5, fill_opacity=0)
            m.set_points_as_corners(pts)
            return m

        live_tr = always_redraw(trace_mk)
        tr_lbl = T("current trace", 24, CURRENT, weight=BOLD).move_to([-4.0, -1.3, 0])

        self.add(badge, strip, pores, ions, pip, plot, tr_lbl, tag)
        self.add(live_tr)

        hop_badge(self, badge, 1, run_time=0.55)
        t.set_value(self.elapsed())

        advance_to(self, t, self.t_of("one micrometer") - 0.15)
        self.play(FadeIn(bracket), run_time=0.4)

        advance_to(self, t, self.t_of("touches the membrane") - 0.15)
        self.play(pip.animate.shift(DOWN * 0.53), FadeOut(bracket), FadeIn(leak_grp), FadeIn(leak_lbl), run_time=0.55)

        advance_to(self, t, self.t_of("gentle suction") - 0.15)
        self.play(FadeIn(suc_arrows), Create(dome), run_time=0.45)

        advance_to(self, t, self.t_of("gigaseal") - 0.15)
        self.add(res_box)

        advance_to(self, t, self.t_of("billion ohms") + 0.15,
                   extra_anims=[res_val.animate.set_value(1.05), seal_p.animate.set_value(0.95)])
        self.play(FadeIn(seal_ring), FadeIn(seal_lbl), FadeIn(gt1_lbl), FadeOut(suc_arrows), run_time=0.35)

        advance_to(self, t, self.t_of("little current then leaks") - 0.15)
        faint_leak = DashedLine([-0.78, mem_y + 0.3, 0], [-1.38, mem_y + 0.3, 0],
                                color=LEAK, stroke_width=2.5, dash_length=0.1, stroke_opacity=0.45)
        self.play(FadeOut(leak_grp), FadeOut(leak_lbl), FadeIn(faint_leak), run_time=0.45)

        advance_to(self, t, self.narration_s + 0.35)
        self.finish()


# ------------------------------------------------------------------ S04: High school Voltage Clamp
class S04HsClamp(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = make_scope("schematic")

        mem_y = -0.35
        pore_xs = [-4.2, -2.1, 0.0, 2.1, 4.2]
        evs = [generate_events(400 + i, 22.0, 0.36, 0.85) for i in range(5)]
        evs[2] = [(1.5, 3.6), (5.2, 7.6), (8.4, 10.6), (12.0, 14.2), (15.5, 18.2), (19.0, 21.0)]
        t = ValueTracker(0.0)

        strip = make_membrane_with_pores(-5.9, 5.9, mem_y, pore_xs, pore_w=0.46, thickness=0.48)
        pores = make_live_pores(pore_xs, mem_y, evs, t, pore_w=0.46, pore_h=0.68)

        def ions_mk():
            tn = t.get_value()
            g = VGroup()
            for idx, (px, ev) in enumerate(zip(pore_xs, evs)):
                if not is_open_at(ev, tn):
                    continue
                for k in range(3):
                    phase = (tn * 1.4 + k / 3 + idx * 0.23) % 1.0
                    y = mem_y + 1.45 * 0.55 - phase * 1.45
                    dx = 0.04 * np.sin(phase * TAU + idx + k)
                    op = float(np.sin(phase * PI))
                    if op > 0.15:
                        d = Dot([px + dx, y, 0], radius=0.08, color=CURRENT)
                        d.set_opacity(min(1.0, op * 1.2))
                        g.add(d)
            return g

        ions = always_redraw(ions_mk)

        pip = make_pipette(0.0, mem_y + 0.24, tip_w=1.28, top_w=2.12, height=2.55, stroke_w=5.5)
        seal_l = Line([-0.72, mem_y + 0.24, 0], [-0.56, mem_y + 0.24, 0], color=SEAL, stroke_width=9)
        seal_r = Line([0.56, mem_y + 0.24, 0], [0.72, mem_y + 0.24, 0], color=SEAL, stroke_width=9)
        seal_ring = VGroup(seal_l, seal_r)

        amp = make_amplifier_box([3.4, 1.35, 0], w=2.45, h=1.32, label="amplifier")
        wire_in = VMobject(stroke_color=PIPETTE, stroke_width=3.2, fill_opacity=0)
        wire_in.set_points_as_corners([[0.0, mem_y + 1.0, 0], [0.0, 2.55, 0], [3.4, 2.55, 0], [3.4, 2.02, 0]])
        wire_ref = VMobject(stroke_color=PIPETTE, stroke_width=3.2, fill_opacity=0)
        wire_ref.set_points_as_corners([[4.63, 1.35, 0], [5.48, 1.35, 0], [5.48, mem_y + 0.85, 0]])

        v_chip = chip("pipette voltage: fixed", AMP, size=22, pad=0.14).move_to([3.4, 0.35, 0])
        vc_lbl = T("voltage clamp", 28, AMP, weight=BOLD).move_to([-2.75, 1.55, 0])

        plot = Plot(box=(-5.3, 5.3, -3.1, -1.5), xr=(0, 21.6), yr=(-0.25, 5.2),
                    xticks=[], yticks=[], color=GREY, stroke=2.8)
        tr_lbl = T("1 channel", 26, CURRENT, weight=BOLD).move_to([-4.15, -1.25, 0])
        tr_lbl_wc = T("whole-cell current", 26, CURRENT, weight=BOLD).move_to([-3.45, -1.25, 0])

        t_rupture = self.t_of("break the patch") - 0.15

        def trace_mk():
            tn = t.get_value()
            if tn < 0.05:
                return VMobject()
            xs = np.linspace(0, tn, max(4, int(tn * 24)))
            pts = []
            for x in xs:
                val = step_current(evs, x) if x > t_rupture else (1.0 if is_open_at(evs[2], x) else 0.0)
                pts.append(plot.pt(x, val))
            m = VMobject(stroke_color=CURRENT, stroke_width=4.6, fill_opacity=0)
            m.set_points_as_corners(pts)
            return m

        live_tr = always_redraw(trace_mk)

        or_tag = chip("or", TEXT, size=24, pad=0.12).move_to([-1.35, 0.85, 0])
        strong_suc = VGroup(
            Arrow([-0.34, 0.45, 0], [-0.34, 1.75, 0], buff=0, color=PIPETTE, stroke_width=6, max_tip_length_to_length_ratio=0.3),
            Arrow([0.34, 0.45, 0], [0.34, 1.75, 0], buff=0, color=PIPETTE, stroke_width=6, max_tip_length_to_length_ratio=0.3),
        )
        rupture_bg = Rectangle(width=0.92, height=0.68, fill_color=BG, fill_opacity=1.0, stroke_opacity=0).move_to([0.0, mem_y, 0])
        rupture_shards = VGroup(
            Line([-0.46, mem_y, 0], [-0.26, mem_y + 0.16, 0], color=MEMBRANE, stroke_width=4),
            Line([0.46, mem_y, 0], [0.26, mem_y + 0.16, 0], color=MEMBRANE, stroke_width=4),
        )

        self.add(badge, strip, pores, ions, pip, seal_ring, wire_in, amp, wire_ref, plot, tr_lbl, tag)
        self.add(live_tr)

        advance_to(self, t, self.t_of("holds the pipette voltage") - 0.15)
        self.play(FadeIn(v_chip), run_time=0.4)

        advance_to(self, t, self.t_of("voltage clamp") - 0.15)
        self.play(FadeIn(vc_lbl), run_time=0.35)

        advance_to(self, t, self.t_of("stronger suction") - 0.15)
        self.play(FadeIn(or_tag), FadeIn(strong_suc), run_time=0.4)

        advance_to(self, t, t_rupture)
        self.play(FadeIn(rupture_bg), FadeIn(rupture_shards), FadeOut(strong_suc),
                  swap(tr_lbl, tr_lbl_wc, run_time=0.45), run_time=0.45)

        advance_to(self, t, self.narration_s + 0.35)
        self.finish()


# ------------------------------------------------------------------ S05: High school Uses
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = make_scope("schematic")

        t = ValueTracker(0.0)
        evs_main = [(0.5, 2.3), (3.4, 5.2), (6.1, 8.0), (8.7, 10.2)]
        pip = make_pipette(-4.5, -0.35, tip_w=1.0, top_w=1.65, height=1.8, stroke_w=5)
        mem = make_membrane_with_pores(-5.75, -3.25, -0.58, [-4.5], pore_w=0.38, thickness=0.4)
        pore = make_live_pores([-4.5], -0.58, [evs_main], t, pore_w=0.38, pore_h=0.56)
        seal_l = Line([-5.06, -0.38, 0], [-4.9, -0.38, 0], color=SEAL, stroke_width=8)
        seal_r = Line([-4.1, -0.38, 0], [-3.94, -0.38, 0], color=SEAL, stroke_width=8)
        plot = Plot(box=(-5.85, -3.15, -2.55, -1.35), xr=(0, 10.6), yr=(-0.2, 1.35),
                    xticks=[], yticks=[], color=GREY, stroke=2.5)

        def trace_mk():
            tn = t.get_value()
            if tn < 0.05:
                return VMobject()
            xs = np.linspace(0, tn, max(4, int(tn * 22)))
            pts = [plot.pt(x, 1.0 if is_open_at(evs_main, x) else 0.0) for x in xs]
            m = VMobject(stroke_color=CURRENT, stroke_width=4.2, fill_opacity=0)
            m.set_points_as_corners(pts)
            return m

        live_tr = always_redraw(trace_mk)

        neuron = VGroup(
            Circle(radius=0.42, color=MEMBRANE, stroke_width=4, fill_color=MEMBRANE, fill_opacity=0.25),
            Line([-0.42, 0.14, 0], [-0.88, 0.46, 0], color=MEMBRANE, stroke_width=3.5),
            Line([-0.36, -0.24, 0], [-0.78, -0.54, 0], color=MEMBRANE, stroke_width=3.5),
            Line([0.42, 0, 0], [1.22, 0, 0], color=MEMBRANE, stroke_width=4),
            Line([1.22, 0, 0], [1.55, 0.3, 0], color=MEMBRANE, stroke_width=3),
            Line([1.22, 0, 0], [1.55, -0.3, 0], color=MEMBRANE, stroke_width=3),
        ).move_to([0.2, 1.7, 0])
        n_tr = VMobject(stroke_color=CURRENT, stroke_width=3.8, fill_opacity=0)
        n_tr.set_points_as_corners([[1.9, 1.52, 0], [2.25, 1.52, 0], [2.25, 1.92, 0], [2.68, 1.92, 0], [2.68, 1.52, 0], [3.12, 1.52, 0]])
        n_lbl = T("neuroscientist", 28, TEXT, weight=BOLD).move_to([3.35, 1.7, 0], aligned_edge=LEFT)
        g_neuro = VGroup(neuron, n_tr, n_lbl)

        vial = make_vial([-0.05, -0.1, 0], color=TEXT, scale=0.8)
        plugged = make_pore_mob(1.5, -0.1, open_f=0.35, pore_w=0.48, pore_h=0.64)
        plug = Circle(radius=0.11, color=TEXT, fill_color=TEXT, fill_opacity=0.95).move_to([1.5, -0.1, 0])
        d_lbl = T("drug researcher", 28, TEXT, weight=BOLD).move_to([3.35, -0.1, 0], aligned_edge=LEFT)
        g_drug = VGroup(vial, plugged, plug, d_lbl)

        heart_cell = RoundedRectangle(corner_radius=0.14, width=1.6, height=0.62,
                                      stroke_color=MEMBRANE, stroke_width=4,
                                      fill_color=MEMBRANE, fill_opacity=0.25).move_to([0.25, -1.9, 0])
        stripes = VGroup(*[Line([0.25 + dx, -2.18, 0], [0.25 + dx, -1.62, 0], color=MEMBRANE, stroke_width=2.2)
                           for dx in (-0.44, -0.16, 0.12, 0.4)])
        c_tr = VMobject(stroke_color=CURRENT, stroke_width=3.8, fill_opacity=0)
        c_tr.set_points_as_corners([[1.9, -2.08, 0], [2.22, -2.08, 0], [2.22, -1.68, 0], [2.75, -1.68, 0], [2.75, -2.08, 0], [3.12, -2.08, 0]])
        c_lbl = T("cardiac physiologist", 28, TEXT, weight=BOLD).move_to([3.35, -1.9, 0], aligned_edge=LEFT)
        if c_lbl.get_right()[0] > 6.35:
            c_lbl.scale((6.35 - 3.35) / c_lbl.width)
            c_lbl.move_to([3.35, -1.9, 0], aligned_edge=LEFT)
        g_card = VGroup(heart_cell, stripes, c_tr, c_lbl)

        self.add(badge, mem, pip, seal_l, seal_r, pore, plot, live_tr, tag)

        advance_to(self, t, self.t_of("neuroscientists") - 0.15)
        self.play(FadeIn(g_neuro, shift=RIGHT * 0.18), run_time=0.4)

        advance_to(self, t, self.t_of("drug researchers") - 0.15)
        self.play(FadeIn(g_drug, shift=RIGHT * 0.18), run_time=0.4)

        advance_to(self, t, self.t_of("cardiac physiologists") - 0.15)
        self.play(FadeIn(g_card, shift=RIGHT * 0.18), run_time=0.4)

        advance_to(self, t, self.narration_s + 0.35)
        self.finish()


# ------------------------------------------------------------------ S06: College Readout
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = make_scope("schematic")

        t = ValueTracker(0.0)
        evs = [(3.2, 5.8), (7.6, 11.2), (14.8, 17.8)]
        mem = make_membrane_with_pores(-6.0, -3.9, 0.35, [-4.95], pore_w=0.42, thickness=0.38)
        pip = make_pipette(-4.95, 0.56, tip_w=0.86, top_w=1.42, height=1.1, stroke_w=4.5)
        pore = make_live_pores([-4.95], 0.35, [evs], t, pore_w=0.42, pore_h=0.56)
        ions = make_live_ions([-4.95], 0.35, [evs], t, direction=-1, travel=1.0, n_per_pore=3, radius=0.065, speed=1.6)
        seal_l = Line([-5.42, 0.55, 0], [-5.26, 0.55, 0], color=SEAL, stroke_width=7)
        seal_r = Line([-4.64, 0.55, 0], [-4.48, 0.55, 0], color=SEAL, stroke_width=7)

        plot = Plot(
            box=(-2.85, 5.55, -2.15, 1.35),
            xr=(0, 20.6), yr=(-2.6, 0.6),
            xticks=[], yticks=[],
            xlabel="time", ylabel="current",
            color=GREY, stroke=3, label_size=26
        )
        ideal_lbl = T("idealized", 24, TEXT, weight=BOLD).move_to([4.6, 1.72, 0])
        zero_ln = DashedLine(plot.pt(0, 0), plot.pt(20.6, 0), color=GREY, stroke_width=2.5, dash_length=0.14)
        zero_lbl = M("0", 24, GREY).next_to(plot.pt(0, 0), LEFT, buff=0.16)
        # Unit label placed cleanly beside ylabel at top of y-axis (no overlap with membrane!)
        unit_lbl = M("(pA)", 24, CURRENT).next_to(plot.ylabel, RIGHT, buff=0.16)
        dir_lbl = T("open steps\ndown", 22, CURRENT, line_spacing=0.9).move_to([-4.75, -1.05, 0])

        shade = VGroup(*[
            Polygon(
                plot.pt(a, 0), plot.pt(b, 0), plot.pt(b, -2.0), plot.pt(a, -2.0),
                fill_color=OPEN_TIME, fill_opacity=0.42, stroke_opacity=0
            ) for a, b in evs
        ])
        open_lbl = T("open time", 24, OPEN_TIME, weight=BOLD).move_to([0.5, -2.88, 0])
        po_lbl = T("open probability = fraction of time open", 26, OPEN_TIME, weight=BOLD).move_to([1.2, -3.22, 0])

        def trace_mk():
            tn = t.get_value()
            if tn < 0.05:
                return VMobject()
            xs = np.linspace(0, tn, max(6, int(tn * 24)))
            pts = [plot.pt(x, -2.0 if is_open_at(evs, x) else 0.0) for x in xs]
            m = VMobject(stroke_color=CURRENT, stroke_width=5.5, fill_opacity=0)
            m.set_points_as_corners(pts)
            return m

        live_tr = always_redraw(trace_mk)

        brace_ln = Line(plot.pt(4.5, 0), plot.pt(4.5, -2.0), color=CURRENT, stroke_width=4.5)
        brace_caps = VGroup(
            Line(plot.pt(4.1, 0), plot.pt(4.9, 0), color=CURRENT, stroke_width=3.8),
            Line(plot.pt(4.1, -2.0), plot.pt(4.9, -2.0), color=CURRENT, stroke_width=3.8),
        )
        brace_lbl = T("step height", 26, CURRENT, weight=BOLD).move_to(plot.pt(4.5, -2.32))

        def dot_count_at(tn):
            total = 0.0
            for a, b in evs:
                if tn > a:
                    total += min(tn, b) - a
            return total * 4.0

        cnt_lbl = always_redraw(lambda: M(
            f"schematic dots: {dot_count_at(t.get_value()):.0f}", 22, CURRENT
        ).move_to([plot.pt(14.0, -2.3)[0], plot.pt(14.0, -2.3)[1], 0]))

        inset_box = RoundedRectangle(corner_radius=0.14, width=3.2, height=1.52,
                                     stroke_color=GREY, stroke_width=2.8,
                                     fill_color=BG, fill_opacity=0.95).move_to([1.25, 2.55, 0])
        inset_ttl = T("if 2 channels", 22, TEXT, weight=BOLD).move_to([1.25, 3.05, 0])
        inset_tr = VMobject(stroke_color=CURRENT, stroke_width=4.2, fill_opacity=0)
        inset_tr.set_points_as_corners([
            [-0.1, 2.68, 0], [0.3, 2.68, 0], [0.3, 2.28, 0], [0.75, 2.28, 0],
            [0.75, 1.92, 0], [1.6, 1.92, 0], [1.6, 2.28, 0], [2.1, 2.28, 0],
            [2.1, 2.68, 0], [2.6, 2.68, 0],
        ])
        inset = VGroup(inset_box, inset_ttl, inset_tr)

        self.add(badge, mem, pip, seal_l, seal_r, pore, ions, plot, ideal_lbl, dir_lbl, zero_ln, zero_lbl, tag)
        self.add(live_tr)

        hop_badge(self, badge, 2, run_time=0.55)
        t.set_value(self.elapsed())

        advance_to(self, t, self.t_of("fixed step") - 0.15)
        self.play(Create(brace_ln), Create(brace_caps), FadeIn(brace_lbl), run_time=0.45)

        advance_to(self, t, self.t_of("trillionths of an amp") - 0.15)
        self.play(FadeIn(unit_lbl), run_time=0.35)

        advance_to(self, t, self.t_of("ions crossing") - 0.15)
        self.add(cnt_lbl)
        advance_to(self, t, t.get_value() + 1.8)

        advance_to(self, t, self.t_of("steps would mean") - 0.15)
        self.play(FadeIn(inset), run_time=0.35)

        advance_to(self, t, self.t_of("fraction of time open") - 0.15)
        self.play(FadeOut(inset), FadeOut(cnt_lbl), FadeIn(shade), FadeIn(open_lbl), run_time=0.45)

        advance_to(self, t, self.t_of("open probability") - 0.15)
        self.play(swap(open_lbl, po_lbl, run_time=0.45))

        advance_to(self, t, self.narration_s + 0.35)
        self.finish()


# ------------------------------------------------------------------ S07: College Predict
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = make_scope("schematic")
        d = make_s07_shared_traces(show_vial=True, show_totals=True)

        self.add(badge, tag, d["p_top"], d["p_bot"], d["z_top"], d["z_bot"],
                 d["z_top_lbl"], d["z_bot_lbl"], d["lbl_before"])

        t_200 = self.t_of("200 milliseconds")
        self.play(Create(d["tr_top"]), run_time=max(1.2, t_200 - 0.2), rate_func=linear)
        self.play(FadeIn(d["sh_top"]), FadeIn(d["brace_top"]), FadeIn(d["tot_top"]), run_time=0.45)

        self.at("after")
        self.play(FadeIn(d["lbl_after"]), FadeIn(d["vial"]), run_time=0.4)

        t_500 = self.t_of("500 milliseconds")
        self.play(Create(d["tr_bot"]), run_time=max(1.4, t_500 - self.elapsed()), rate_func=linear)
        self.play(FadeIn(d["sh_bot"]), FadeIn(d["brace_bot"]), FadeIn(d["tot_bot"]), run_time=0.45)

        self.at("did it change")
        q = question_card("Flow through the open channel, or share of time open?", y=-3.05, size=28, max_w=10.6)
        self.play(FadeIn(q), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S08: Predict Pause
class S08Pause(PredictPause):
    QUESTION = "Flow through the open channel, or share of time open?"
    CARD = {"y": -3.05, "size": 28, "max_w": 10.6}
    RING_AT = (6.05, -2.55, 0)
    SECONDS = 4.5

    def backdrop(self):
        d = make_s07_shared_traces(show_vial=True, show_totals=True)
        return VGroup(level_badge(2), make_scope("schematic"), d["group"])


# ------------------------------------------------------------------ S09: College Answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = make_scope("schematic")
        d = make_s07_shared_traces(show_vial=True, show_totals=True)
        q = question_card("Flow through the open channel, or share of time open?", y=-3.05, size=28, max_w=10.6)

        self.add(badge, tag, d["group"], q)
        self.at("share of time open")
        self.play(FadeOut(q), run_time=0.35)

        self.at("equal")
        eq_lbl = T("2 pA = 2 pA  (open-channel current unchanged)", 25, CURRENT, weight=BOLD).move_to([0.2, 2.55, 0])
        self.play(
            d["brace_top"].animate.scale(1.18),
            d["brace_bot"].animate.scale(1.18),
            FadeIn(eq_lbl),
            run_time=0.45,
        )
        self.play(
            d["brace_top"].animate.scale(1 / 1.18),
            d["brace_bot"].animate.scale(1 / 1.18),
            run_time=0.35,
        )

        r_x0, r_x1, r_y = -4.1, 5.2, -3.05
        ruler = Line([r_x0, r_y, 0], [r_x1, r_y, 0], color=GREY, stroke_width=3.5)
        r_ticks = VGroup(
            Line([r_x0, r_y - 0.1, 0], [r_x0, r_y + 0.1, 0], color=GREY, stroke_width=3),
            Line([r_x1, r_y - 0.1, 0], [r_x1, r_y + 0.1, 0], color=GREY, stroke_width=3),
            M("0 ms", 22, GREY).move_to([r_x0, r_y - 0.28, 0]),
            M("1,000 ms", 22, GREY).move_to([4.92, r_y - 0.28, 0], aligned_edge=RIGHT),
        )
        r_w = r_x1 - r_x0

        def pack_bars(intervals, src_rects):
            copies = VGroup()
            x_cur = r_x0
            anims = []
            for (a, b), src in zip(intervals, src_rects):
                w = (b - a) / 1000.0 * r_w
                cp = src.copy()
                cp.set_z_index(-2)
                cp.set_stroke(color=TEXT, width=1.2)
                p0 = src.get_center()
                p_end = np.array([x_cur + w / 2, r_y + 0.16, 0.0])
                w0, h0 = src.width, src.height
                h_end = 0.30
                x_cur += w
                margin_x = 6.08

                def make_updater(start_pt, end_pt, sw, sh, ew, eh, mx):
                    wp1 = np.array([mx, start_pt[1], 0.0])
                    wp2 = np.array([mx, end_pt[1], 0.0])
                    def upd(mob, alpha):
                        if alpha < 0.33:
                            u = alpha / 0.33
                            pos = (1 - u) * start_pt + u * wp1
                        elif alpha < 0.66:
                            u = (alpha - 0.33) / 0.33
                            pos = (1 - u) * wp1 + u * wp2
                        else:
                            u = (alpha - 0.66) / 0.34
                            pos = (1 - u) * wp2 + u * end_pt
                        cur_w = (1 - alpha) * sw + alpha * ew
                        cur_h = (1 - alpha) * sh + alpha * eh
                        mob.stretch_to_fit_width(max(0.02, cur_w))
                        mob.stretch_to_fit_height(max(0.02, cur_h))
                        mob.move_to(pos)
                        mob.set_fill(color=OPEN_TIME, opacity=0.45 + 0.43 * alpha)
                    return upd

                copies.add(cp)
                anims.append(UpdateFromAlphaFunc(cp, make_updater(p0, p_end, w0, h0, w, h_end, margin_x)))
            return copies, anims

        self.at("200 over")
        self.play(Create(ruler), FadeIn(r_ticks), run_time=0.3)
        c_top, a_top = pack_bars(BEFORE_INTERVALS, d["sh_top"])
        self.add(c_top)
        eq1 = M("200 / 1,000 = 0.2", 22, OPEN_TIME).move_to([1.42, -2.52, 0], aligned_edge=LEFT)
        est1 = T("est. open prob.", 22, TEXT).next_to(eq1, RIGHT, buff=0.14)
        self.play(*a_top, run_time=1.05, rate_func=smooth)
        self.play(FadeIn(eq1), FadeIn(est1), run_time=0.35)

        self.at("500 over")
        c_bot, a_bot = pack_bars(AFTER_INTERVALS, d["sh_bot"])
        self.add(c_bot)
        eq2 = M("500 / 1,000 = 0.5", 22, OPEN_TIME).move_to([1.42, -2.52, 0], aligned_edge=LEFT)
        self.play(FadeOut(c_top), FadeOut(eq1), *a_bot, run_time=1.05, rate_func=smooth)
        self.play(FadeIn(eq2), run_time=0.35)
        self.finish()


# ------------------------------------------------------------------ S10: Graduate Controls
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = make_scope("schematic")

        t = ValueTracker(0.0)
        leak_lvl = ValueTracker(0.0)
        po_target = ValueTracker(0.5)

        mem_y = 0.05
        pore_xs = [-2.6, 0.0, 2.6]
        evs_recovery = [(0.5, 1.5), (2.2, 3.2), (4.0, 5.1), (5.9, 6.9), (7.5, 8.1), (9.2, 9.65), (11.2, 11.7)]
        evs_persist = [(0.5, 1.5), (2.2, 3.2), (4.0, 5.1), (5.9, 6.9), (7.5, 8.1),
                       (8.6, 9.7), (10.5, 11.5), (12.4, 13.4), (14.1, 15.1), (15.8, 16.9)]
        alt_mode = ValueTracker(0.0)
        evs = [
            generate_events(1001, 18.5, 0.3, 0.7),
            evs_recovery,
            generate_events(1003, 18.5, 0.3, 0.7),
        ]
        strip = make_membrane_with_pores(-4.4, 4.4, mem_y, pore_xs, pore_w=0.44, thickness=0.44)
        pores = always_redraw(lambda: VGroup(*[
            make_pore_mob(
                px, mem_y,
                open_frac_at(evs_persist if (i == 1 and alt_mode.get_value() > 0.5) else ev, t.get_value()),
                0.44, 0.64
            ) for i, (px, ev) in enumerate(zip(pore_xs, evs))
        ]))
        pip = make_pipette(0.0, mem_y + 0.22, tip_w=1.1, top_w=1.8, height=1.85, stroke_w=5.5)
        seal_l = Line([-0.62, mem_y + 0.22, 0], [-0.48, mem_y + 0.22, 0], color=SEAL, stroke_width=8)
        seal_r = Line([0.48, mem_y + 0.22, 0], [0.62, mem_y + 0.22, 0], color=SEAL, stroke_width=8)
        seal_ring = VGroup(seal_l, seal_r)

        leak_arrows = VGroup(
            Arrow([-0.45, mem_y + 0.3, 0], [-1.55, mem_y + 0.3, 0], buff=0, color=LEAK, stroke_width=7, max_tip_length_to_length_ratio=0.35),
            Arrow([0.45, mem_y + 0.3, 0], [1.55, mem_y + 0.3, 0], buff=0, color=LEAK, stroke_width=7, max_tip_length_to_length_ratio=0.35),
        )
        leak_arrows.set_opacity(0.0)

        # Readout cleanly to the right of the pipette wall
        res_val = ValueTracker(1.25)
        res_box = Readout(
            [("seal R", lambda: res_val.get_value(), "{:.2f} GΩ", SEAL)],
            at=[3.85, 1.85, 0], widest=[1.25], size=26, color=SEAL
        )

        # Vial kept clear of pipette left wall
        vial = make_vial([-3.2, 1.35, 0], label="compound", color=TEXT, scale=0.68)
        vial.set_opacity(0.0)

        plot = Plot(box=(-5.3, 5.3, -2.7, -1.0), xr=(0, 18.0), yr=(-2.6, 0.8),
                    xticks=[], yticks=[], color=GREY, stroke=2.8)
        zero_ln = DashedLine(plot.pt(0, 0), plot.pt(18.0, 0), color=GREY, stroke_width=2.2, dash_length=0.12)
        rng_n = np.random.default_rng(1010)
        noise_arr = rng_n.normal(0.0, 1.0, size=600)

        def trace_mk():
            tn = t.get_value()
            if tn < 0.05:
                return VMobject()
            xs = np.linspace(0, tn, max(6, int(tn * 30)))
            lk = leak_lvl.get_value()
            cur_evs = evs_persist if alt_mode.get_value() > 0.5 else evs_recovery
            pts = []
            for i, x in enumerate(xs):
                sig = -1.75 if is_open_at(cur_evs, x) else 0.0
                drift = -0.32 * lk * np.sin(x * 1.1)
                ns = noise_arr[i % len(noise_arr)] * (0.04 + 0.42 * lk)
                pts.append(plot.pt(x, float(np.clip(sig + drift + ns, -2.5, 0.7))))
            m = VMobject(stroke_color=CURRENT, stroke_width=4.5, fill_opacity=0)
            m.set_points_as_corners(pts)
            return m

        live_tr = always_redraw(trace_mk)

        po_lbl = counter("open prob. ~ {:.1f}", po_target, at=[-3.3, -0.68, 0], size=24, color=OPEN_TIME)
        recov_lbl = T("expected recovery", 24, OPEN_TIME, weight=BOLD).move_to([2.95, -0.68, 0])
        uncert_lbl = T("cause uncertain", 26, TEXT, weight=BOLD).move_to([2.95, -0.68, 0])
        # Chips placed cleanly left of bottom-right schematic tag
        tag_linger = chip("compound lingers?", TEXT, size=22, pad=0.12).move_to([0.95, -3.15, 0])
        tag_changed = chip("cell changed?", TEXT, size=22, pad=0.12).move_to([3.65, -3.15, 0])

        self.add(badge, strip, pores, pip, seal_ring, leak_arrows, res_box, plot, zero_ln, tag)
        self.add(live_tr)

        hop_badge(self, badge, 3, run_time=0.55)
        t.set_value(self.elapsed())

        advance_to(self, t, self.t_of("if it falls") - 0.15)
        advance_to(self, t, t.get_value() + 2.0, extra_anims=[
            res_val.animate.set_value(0.22),
            leak_lvl.animate.set_value(1.0),
            leak_arrows.animate.set_opacity(1.0),
        ])

        advance_to(self, t, self.t_of("washing out") - 0.15)
        self.add(vial, po_lbl)
        self.play(
            vial.animate.set_opacity(1.0),
            leak_lvl.animate.set_value(0.05),
            leak_arrows.animate.set_opacity(0.0),
            res_val.animate.set_value(1.25),
            run_time=0.45,
        )
        t.set_value(self.elapsed())
        advance_to(self, t, self.t_of("if not") - 0.6, extra_anims=[
            vial.animate.shift(LEFT * 1.4).set_opacity(0.22),
            po_target.animate.set_value(0.2),
            FadeIn(recov_lbl),
        ])

        advance_to(self, t, self.t_of("if not") - 0.15)
        alt_mode.set_value(1.0)
        po_target.set_value(0.5)
        self.play(swap(recov_lbl, uncert_lbl, run_time=0.45))
        t.set_value(self.elapsed())

        advance_to(self, t, self.t_of("linger") - 0.15)
        self.play(FadeIn(tag_linger), run_time=0.35)

        advance_to(self, t, self.t_of("cell changed") - 0.15)
        self.play(FadeIn(tag_changed), run_time=0.35)

        advance_to(self, t, self.narration_s + 0.35)
        self.finish()


# ------------------------------------------------------------------ S11: Graduate Limits
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = make_scope("schematic")

        xs = np.linspace(0, 10, 400)
        raw = np.zeros_like(xs)
        open_mask = (xs >= 1.5) & (xs <= 8.5)
        raw[open_mask] = -2.0
        c1 = (xs >= 3.85) & (xs <= 4.10)
        c2 = (xs >= 6.15) & (xs <= 6.38)
        raw[c1] = 0.0
        raw[c2] = 0.0

        win = 38
        kernel = np.ones(win) / win
        filt = np.convolve(raw, kernel, mode="same")

        p_raw = Plot(box=(-4.9, 4.9, 0.35, 1.85), xr=(0, 10), yr=(-2.4, 0.4), xticks=[], yticks=[], color=GREY, stroke=2.8)
        p_filt = Plot(box=(-4.9, 4.9, -2.1, -0.6), xr=(0, 10), yr=(-2.4, 0.4), xticks=[], yticks=[], color=GREY, stroke=2.8)
        z_raw = DashedLine(p_raw.pt(0, 0), p_raw.pt(10, 0), color=GREY, stroke_width=2.2, dash_length=0.12)
        z_filt = DashedLine(p_filt.pt(0, 0), p_filt.pt(10, 0), color=GREY, stroke_width=2.2, dash_length=0.12)

        lbl_raw = T("raw trace", 26, CURRENT, weight=BOLD).move_to([3.75, 2.08, 0])
        lbl_filt = T("filtered trace", 26, CURRENT, weight=BOLD).move_to([3.45, -0.35, 0])

        raw_m = VMobject(stroke_color=CURRENT, stroke_width=4.5, fill_opacity=0)
        raw_m.set_points_as_corners([p_raw.pt(x, y) for x, y in zip(xs, raw)])
        filt_m = VMobject(stroke_color=CURRENT, stroke_width=5, fill_opacity=0)
        filt_m.set_points_as_corners([p_filt.pt(x, y) for x, y in zip(xs, filt)])

        bc1 = Arrow(p_raw.pt(3.97, 0.55), p_raw.pt(3.97, 0.05), buff=0, color=CHANNEL, stroke_width=3.8, max_tip_length_to_length_ratio=0.4)
        bc2 = Arrow(p_raw.pt(6.26, 0.55), p_raw.pt(6.26, 0.05), buff=0, color=CHANNEL, stroke_width=3.8, max_tip_length_to_length_ratio=0.4)
        bc_lbl = T("brief closures", 26, CHANNEL, weight=BOLD).move_to([0.2, 2.38, 0])

        app_shade = Polygon(
            p_filt.pt(1.5, 0), p_filt.pt(8.5, 0), p_filt.pt(8.5, -2.0), p_filt.pt(1.5, -2.0),
            fill_color=OPEN_TIME, fill_opacity=0.4, stroke_opacity=0
        )
        app_lbl = T("apparent open time: too long", 25, OPEN_TIME, weight=BOLD).move_to([0.0, -2.48, 0])

        ftag1 = chip("same filter", TEXT, size=22, pad=0.1).move_to([-2.4, -3.12, 0])
        ftag2 = chip("same filter", TEXT, size=22, pad=0.1).move_to([0.8, -3.12, 0])

        cell_body = Circle(radius=1.15, color=MEMBRANE, stroke_width=5.5, fill_color=MEMBRANE, fill_opacity=0.25).move_to([0, -0.35, 0])
        dish = VGroup(
            Line([-2.5, -1.65, 0], [2.5, -1.65, 0], color=PIPETTE, stroke_width=4.5),
            Line([-2.5, -1.65, 0], [-2.5, 0.2, 0], color=PIPETTE, stroke_width=4.5),
            Line([2.5, -1.65, 0], [2.5, 0.2, 0], color=PIPETTE, stroke_width=4.5),
        )
        pip_sm = make_pipette(0, 0.82, tip_w=0.48, top_w=1.0, height=1.85, stroke_w=5)
        cond_lbl = T("this cell, these conditions", 30, TEXT, weight=BOLD).move_to([0, -2.35, 0])
        pullback = VGroup(dish, cell_body, pip_sm, cond_lbl)

        self.add(badge, p_raw, z_raw, lbl_raw, tag)
        self.play(Create(raw_m), run_time=1.4, rate_func=linear)

        self.at("brief closures")
        self.play(FadeIn(bc1), FadeIn(bc2), FadeIn(bc_lbl), run_time=0.45)

        self.at("making openings look")
        self.play(Create(p_filt), FadeIn(z_filt), FadeIn(lbl_filt), run_time=0.45)
        self.play(Create(filt_m), run_time=1.3, rate_func=linear)
        self.play(FadeIn(app_shade), FadeIn(app_lbl), run_time=0.45)

        self.at("filtered the same way")
        self.play(FadeIn(ftag1), FadeIn(ftag2), run_time=0.4)

        self.at("this cell")
        main_grp = VGroup(p_raw, z_raw, lbl_raw, raw_m, bc1, bc2, bc_lbl,
                          p_filt, z_filt, lbl_filt, filt_m, app_shade, app_lbl, ftag1, ftag2)
        self.play(Succession(FadeOut(main_grp, run_time=0.3), FadeIn(pullback, run_time=0.35)))
        self.finish()


# ------------------------------------------------------------------ S12: Graduate Enabled
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = make_scope("schematic")

        t = ValueTracker(0.0)
        evs = [(0.5, 2.2), (3.1, 4.8), (5.7, 7.6), (8.2, 9.8)]
        pip = make_pipette(-4.5, -0.35, tip_w=0.9, top_w=1.55, height=1.8, stroke_w=5)
        mem = make_membrane_with_pores(-5.75, -3.25, -0.58, [-4.5], pore_w=0.38, thickness=0.4)
        pore = make_live_pores([-4.5], -0.58, [evs], t, pore_w=0.38, pore_h=0.56)
        seal_l = Line([-5.02, -0.38, 0], [-4.86, -0.38, 0], color=SEAL, stroke_width=8)
        seal_r = Line([-4.14, -0.38, 0], [-3.98, -0.38, 0], color=SEAL, stroke_width=8)
        self.add(badge, mem, pip, seal_l, seal_r, pore, tag)

        hb = VGroup(
            Line([-0.7, 1.35, 0], [-0.55, 1.9, 0], color=PIPETTE, stroke_width=4.5),
            Line([-0.42, 1.35, 0], [-0.22, 2.08, 0], color=PIPETTE, stroke_width=4.5),
            Line([-0.14, 1.35, 0], [0.1, 2.25, 0], color=PIPETTE, stroke_width=4.5),
            make_pore_mob(0.68, 1.65, open_f=0.8, pore_w=0.42, pore_h=0.56),
        )
        hb_tr = VMobject(stroke_color=CURRENT, stroke_width=4, fill_opacity=0)
        hb_tr.set_points_as_corners([[1.25, 1.48, 0], [1.55, 1.48, 0], [1.55, 1.92, 0], [2.05, 1.92, 0], [2.05, 1.48, 0], [2.35, 1.48, 0]])
        hb_lbl = T("touch & hearing channels", 28, TEXT, weight=BOLD).move_to([2.65, 1.68, 0], aligned_edge=LEFT)
        if hb_lbl.get_right()[0] > 6.35:
            hb_lbl.scale((6.35 - 2.65) / hb_lbl.width).move_to([2.65, 1.68, 0], aligned_edge=LEFT)
        g1 = VGroup(hb, hb_tr, hb_lbl)

        gl_vial = make_vial([-0.35, -0.1, 0], label="glucose", color=TEXT, scale=0.72)
        cell_i = Circle(radius=0.56, color=MEMBRANE, stroke_width=4, fill_color=MEMBRANE, fill_opacity=0.25).move_to([1.15, -0.05, 0])
        grans = VGroup(*[Dot([1.15 + dx, -0.05 + dy, 0], radius=0.08, color="#C8D0DC")
                         for dx, dy in [(-0.22, 0.14), (0.16, 0.22), (0.05, -0.18), (-0.18, -0.16), (0.26, -0.05)]])
        gran_lbl = T("insulin granules", 22, "#C8D0DC").next_to(cell_i, DOWN, buff=0.14)
        gl_lbl = T("glucose & insulin", 28, TEXT, weight=BOLD).move_to([2.65, -0.05, 0], aligned_edge=LEFT)
        g2 = VGroup(gl_vial, cell_i, grans, gran_lbl, gl_lbl)

        m_pre = make_bilayer_segment(-0.85, 0.2, -1.8, thickness=0.28)
        m_post = make_membrane_with_pores(0.85, 2.0, -1.8, [1.42], pore_w=0.38, thickness=0.28)
        pore_s = make_pore_mob(1.42, -1.8, open_f=0.9, pore_w=0.38, pore_h=0.46)
        tx_dots = VGroup(*[Dot([0.52, -1.8 + dy, 0], radius=0.06, color=PIPETTE) for dy in (-0.16, 0.0, 0.16)])
        gold_s = VGroup(*[Dot([1.42, -1.8 + dy, 0], radius=0.06, color=CURRENT) for dy in (-0.36, 0.02, 0.36)])
        syn_lbl = T("synaptic currents", 28, TEXT, weight=BOLD).move_to([2.65, -1.8, 0], aligned_edge=LEFT)
        g3 = VGroup(m_pre, m_post, pore_s, tx_dots, gold_s, syn_lbl)

        advance_to(self, t, self.t_of("touch and hearing") - 0.15)
        self.play(FadeIn(g1, shift=RIGHT * 0.18), run_time=0.4)

        advance_to(self, t, self.t_of("glucose") - 0.15)
        self.play(FadeIn(g2, shift=RIGHT * 0.18), run_time=0.4)

        advance_to(self, t, self.t_of("synaptic currents") - 0.15)
        self.play(FadeIn(g3, shift=RIGHT * 0.18), run_time=0.4)

        advance_to(self, t, self.narration_s + 0.35)
        self.finish()


# ------------------------------------------------------------------ S13: Close
class S13Close(SpokenScene):
    def construct(self):
        tag = make_scope("schematic")
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.75,
            y_bottom=-2.45,
            spacing=1.35,
            text_w=6.2,
            hex_h=0.68,
            level_size=22,
            title_size=24,
            note_size=22,
        )

        mem_y = 0.0
        pore_xs = [2.65, 3.95, 5.25]
        strip = make_membrane_with_pores(1.9, 6.0, mem_y, pore_xs, pore_w=0.38, thickness=0.38)
        pores = VGroup(*[make_pore_mob(px, mem_y, open_f=0.8 if i == 1 else 0.25, pore_w=0.38, pore_h=0.54)
                         for i, px in enumerate(pore_xs)])
        pip = make_pipette(3.95, mem_y + 0.2, tip_w=0.95, top_w=1.55, height=1.75, stroke_w=5)
        seal_l = Line([3.42, mem_y + 0.19, 0], [3.58, mem_y + 0.19, 0], color=SEAL, stroke_width=8)
        seal_r = Line([4.32, mem_y + 0.19, 0], [4.48, mem_y + 0.19, 0], color=SEAL, stroke_width=8)
        plot = Plot(box=(2.05, 5.9, -2.35, -0.95), xr=(0, 6), yr=(-0.2, 2.8),
                    xticks=[], yticks=[], color=GREY, stroke=2.8)
        tr_1 = VMobject(stroke_color=CURRENT, stroke_width=4.5, fill_opacity=0)
        tr_1.set_points_as_corners([
            plot.pt(0, 0), plot.pt(1.1, 0), plot.pt(1.1, 1.0), plot.pt(2.5, 1.0),
            plot.pt(2.5, 0), plot.pt(3.8, 0), plot.pt(3.8, 1.0), plot.pt(5.2, 1.0),
            plot.pt(5.2, 0), plot.pt(6.0, 0),
        ])
        tr_many = VMobject(stroke_color=CURRENT, stroke_width=4.5, fill_opacity=0)
        tr_many.set_points_as_corners([
            plot.pt(0, 0), plot.pt(0.7, 0), plot.pt(0.7, 1.0), plot.pt(1.5, 1.0),
            plot.pt(1.5, 2.0), plot.pt(2.8, 2.0), plot.pt(2.8, 1.0), plot.pt(3.6, 1.0),
            plot.pt(3.6, 2.4), plot.pt(4.7, 2.4), plot.pt(4.7, 1.4), plot.pt(6.0, 1.4),
        ])
        rupt = Rectangle(width=0.72, height=0.48, fill_color=BG, fill_opacity=1.0, stroke_opacity=0).move_to([3.95, mem_y, 0])

        self.add(lad, strip, pores, pip, seal_l, seal_r, plot, tr_1, tag)

        self.at("patch")
        self.play(FadeIn(lad.fill(0, "Isolate one tiny membrane patch")), run_time=0.4)

        self.at("seals")
        self.play(FadeIn(lad.fill(1, "Gigaseal and clamp the voltage")), run_time=0.4)

        self.at("cell")
        self.play(FadeIn(lad.fill(2, "Read step height and open probability")), run_time=0.4)

        self.at("to")
        self.play(FadeIn(lad.fill(3, "Check recording conditions and limits")), run_time=0.4)

        self.at("or many")
        self.play(FadeIn(rupt), Transform(tr_1, tr_many), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S14: End Card
class S14End(EndCard):
    LINE = "Patch clamp seals onto a cell membrane\nto measure currents from one channel or many."
