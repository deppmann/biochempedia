# COLOUR MAP (consistent across the entire film):
#   TEAL   (#3FB8C0) = living tissue (muscle strip) and its force recording
#   ORANGE (#FF8C3B) = the tested chemical only
#   GRAY   (#8A96A3) = other signals from the body (nerves, blood-borne signals)
#   BLUE   (#4DA6FF) = bath fluid (body-like salt solution / carrier fluid)
#   WHITE  (#FFFFFF) = hollow oxygen bubbles, dissolved-oxygen dots, neutral 'addition' event mark
#   YELLOW (#F4D35E) = small squares for nutrients
#   PURPLE (#B388FF) = control recording (fluid alone)
#   GREEN  (#4CD98A) = known working signal (health check)
#   GOLD   (#D4A843) = ladder current rung, level label, question card
#   TEXT             = primary readable labels, vessel outlines, ladder rails/rungs
#
# ONE WORLD CARRIED:
#   A schematic glass organ bath containing a suspended TEAL muscle strip in BLUE fluid,
#   with rising WHITE hollow oxygen bubbles, drifting WHITE dissolved-oxygen dots, drifting
#   YELLOW nutrient squares, a steady-temperature thermometer, a fixed lower anchor, and an
#   upper force sensor wired to a schematic force-vs-time Plot (with a matched PURPLE-keyed
#   control bath when comparing).
#
# SCENE-BY-SCENE MOTION (what changes & what computes it):
#   s00_hook:          GRAY streams & one ORANGE stream flow along curved paths into the TEAL strip; ORANGE pulses on question.
#   s01_title:         Standard TitleCard.
#   s02_g7_isolate:    GRAY streams slide away; strip morphs to spinning bicycle wheel with rim arrow; returns in BLUE bath with poised ORANGE dropper.
#   s03_hs_bath:       Hex hops Grade 7->High school; bubbles rise, dissolved O2 & YELLOW nutrient squares drift; thermometer settles to steady mark.
#   s04_hs_force:      Fixed anchor & force sensor attach with live needle/bar; steady tension arrows; ORANGE dots drop in and diffuse.
#   s05_hs_uses:       Bath shrinks slightly left; medicine vial, live beating heart trace, and squeezing intestine ring animate in turn on right.
#   s06_col_readout:   Hex hops High school->College; live TEAL trace draws example rise synced to sensor & arrows; clears; splits into 2 matched baths + coincident traces.
#   s07_col_predict:   Equal BLUE fluid enters both baths, ORANGE dots in test bath only; addition mark; both traces, arrows & sensors rise identically by computed curve.
#   s08_pause:         PredictPause holds exact two baths, equal-rise plot, key, and question card with countdown ring.
#   s09_col_compare:   Question clears; PURPLE then TEAL traces pulse; matched vertical rise brackets align at baseline & plateau; BLUE fluid pulses.
#   s10_grad_check:    Hex hops College->Graduate; GREEN known signal enters both baths & both traces rise; replaces with 'possible failed check' flat trace.
#   s11_grad_limits:   Disconnected blood vessel & GRAY nerve ending appear outside bath; then tissue, species, temperature, concentration pulse in turn.
#   s12_grad_unlocked: Plot retires briefly; vessel wall ring relaxes, kidney tubule transports salt between pipettes, nerve ending releases dots to muscle.
#   s13_close:         Plot retires as corner badge expands into full HopLadder (here=3); each rung's title reveals on cue beside two bubbling baths.
#   s14_end:           Standard EndCard.

from bp_parts import *
from bp_ladder import HopLadder

# Override / standardize palette constants for crisp separation on dark ground
CHEM_ORANGE = "#FF8C3B"
OTHER_GRAY = "#8A96A3"
BATH_BLUE = "#4DA6FF"
NUTRIENT_YELLOW = "#F4D35E"
CTRL_PURPLE = "#B388FF"
CHECK_GREEN = "#4CD98A"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ shared helpers
def _force_curve(t, t0=2.5, amp=0.52, k=1.4, base=0.22):
    """Smooth S-curve force rise starting continuously at (t0, base) with zero step discontinuity."""
    if t <= t0:
        return base
    dur = 3.2 / max(k, 0.2)
    u = np.clip((t - t0) / dur, 0.0, 1.0)
    # Smoothstep / raised-cosine blend from 0 to 1
    return base + amp * 0.5 * (1.0 - np.cos(PI * u))


def _dashed_curve(plot_obj, fn, color=CTRL_PURPLE, width=5.5, dash_len=0.14, gap=0.12, n=180, x0=None, x1=None):
    """Create a static dashed/dotted curve along fn(x) clipped to plot bounds."""
    x0 = plot_obj.xr[0] if x0 is None else x0
    x1 = plot_obj.xr[1] if x1 is None else x1
    base = plot_obj.curve(fn, x0=x0, x1=x1, color=color, width=width, n=n)
    if len(base.points) < 2:
        return base
    return DashedVMobject(base, num_dashes=max(6, int((x1 - x0) * 3.2)), dashed_ratio=0.45)


def _live_dashed_curve(plot_obj, fn, tracker, color=CTRL_PURPLE, width=5.5, x0=None):
    """Live dotted curve drawn from x0 to tracker value, distinct over solid TEAL line."""
    x0 = plot_obj.xr[0] if x0 is None else x0

    def mk():
        x1 = tracker.get_value()
        if x1 - x0 < 0.08:
            return VMobject()
        pts = plot_obj._pts(fn, x0, x1, max(3, int(140 * (x1 - x0) / (plot_obj.xr[1] - plot_obj.xr[0])) + 2))
        if len(pts) < 2:
            return VMobject()
        m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
        m.set_points_as_corners(pts)
        num = max(2, int((x1 - x0) * 3.0))
        d = DashedVMobject(m, num_dashes=num, dashed_ratio=0.45)
        d.set_stroke(color=color, width=width)
        return d

    return always_redraw(mk)


def level_badge(level_index=0):
    """Mini hop ladder badge inside x [-6.3, -3.6], y [1.7, 3.5].
    Four rungs (0=Grade 7 bottom ... 3=Graduate top), current rung GOLD, Hex on it,
    level name to the right in GOLD bold size 32.
    """
    x_c = -5.85
    y0 = 1.92
    sp = 0.42
    half = 0.22
    rails = VGroup(*[
        Line([x_c + s * half, y0 - 0.14, 0], [x_c + s * half, y0 + 3 * sp + 0.36, 0],
             color=TEXT, stroke_width=3.0)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x_c - half, y0 + i * sp, 0], [x_c + half, y0 + i * sp, 0],
             color=TEXT, stroke_width=3.5)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([x_c - half * 0.85, y0 + level_index * sp, 0],
                [x_c + half * 0.85, y0 + level_index * sp, 0],
                color=GOLD, stroke_width=4.5)
    hx = hex_mascot(0.38)
    hx.move_to([x_c, y0 + level_index * sp + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True
    gold.layout_ok = True

    name_txt = T(LEVEL_NAMES[level_index], size=28, color=GOLD, weight=BOLD)
    name_txt.next_to(rails, RIGHT, buff=0.18)
    name_txt.set_y(y0 + 1.5 * sp + 0.05)

    g = VGroup(rails, rungs, gold, hx, name_txt)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = name_txt
    g.x_c = x_c
    g.y0 = y0
    g.sp = sp
    g.level_index = level_index
    return g


def hop_badge(scene, badge, target_index, run_time=0.6):
    """Animate Hex hopping up one rung on the corner badge with a gold bar move and label swap."""
    y_new = badge.y0 + target_index * badge.sp
    hex_target = np.array([badge.x_c, y_new + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[target_index], size=28, color=GOLD, weight=BOLD)
    new_label.next_to(badge.rails, RIGHT, buff=0.18)
    new_label.set_y(badge.y0 + 1.5 * badge.sp + 0.05)

    scene.play(
        badge.hex.animate(path_arc=-0.95).move_to(hex_target),
        badge.gold.animate.move_to([badge.x_c, y_new, 0]),
        swap(badge.label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_label
    badge.level_index = target_index
    badge.add(new_label)


def make_muscle_strip(center=ORIGIN, width=1.15, height=3.1, color=TEAL, seed=1):
    """Schematic strip of living muscle tissue with subtle internal fibers (no molecular shapes)."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    body = RoundedRectangle(
        corner_radius=width * 0.42, width=width, height=height,
        stroke_color=color, stroke_width=3.5, fill_color=color, fill_opacity=0.28,
    ).move_to(c)
    fibers = VGroup()
    for i in range(-2, 3):
        fx = c[0] + i * (width * 0.16)
        ys = np.linspace(c[1] - height * 0.40, c[1] + height * 0.40, 14)
        amp = width * 0.04
        phase = float(rng.uniform(0, TAU))
        pts = [np.array([fx + amp * np.sin(2.5 * y + phase), y, 0.0]) for y in ys]
        ln = VMobject(stroke_color=color, stroke_width=1.8, stroke_opacity=0.65)
        ln.set_points_as_corners(pts)
        fibers.add(ln)
    g = VGroup(body, fibers)
    g.body = body
    g.fibers = fibers
    return g


def make_thermometer(pos, height=2.2, color=TEXT, fill_frac=0.62):
    """Schematic thermometer with an unnumbered steady-temperature mark."""
    p = np.array(pos, dtype=float)
    tube_w = 0.22
    tube_h = height - 0.35
    tube = RoundedRectangle(
        corner_radius=tube_w / 2, width=tube_w, height=tube_h,
        stroke_color=color, stroke_width=2.5, fill_color=BG, fill_opacity=0.9,
    ).move_to(p + UP * 0.18)
    bulb = Circle(radius=0.22, stroke_color=color, stroke_width=2.5,
                  fill_color=TEAL, fill_opacity=0.85).move_to(tube.get_bottom() + DOWN * 0.05)
    fill_h = tube_h * fill_frac
    mercury = Rectangle(
        width=tube_w * 0.48, height=fill_h, stroke_width=0, fill_color=TEAL, fill_opacity=0.95,
    ).move_to([p[0], tube.get_bottom()[1] + fill_h / 2, 0])
    mark_y = tube.get_bottom()[1] + tube_h * fill_frac
    mark = Line([p[0] - 0.20, mark_y, 0], [p[0] + 0.20, mark_y, 0], color=GOLD, stroke_width=3.5)
    g = VGroup(tube, mercury, bulb, mark)
    g.tube = tube
    g.mercury = mercury
    g.bulb = bulb
    g.mark = mark
    return g


def make_dropper(tip_pos, color=CHEM_ORANGE, scale=1.0):
    """Schematic glass dropper poised above the bath fluid."""
    tp = np.array(tip_pos, dtype=float)
    tip = Polygon(
        tp, tp + np.array([-0.10, 0.28, 0]) * scale, tp + np.array([0.10, 0.28, 0]) * scale,
        stroke_color=TEXT, stroke_width=2.2, fill_color=color, fill_opacity=0.45,
    )
    barrel = Rectangle(
        width=0.20 * scale, height=0.58 * scale,
        stroke_color=TEXT, stroke_width=2.2, fill_color=color, fill_opacity=0.55,
    ).next_to(tip, UP, buff=0)
    bulb = RoundedRectangle(
        corner_radius=0.14 * scale, width=0.28 * scale, height=0.34 * scale,
        stroke_color=color, stroke_width=2.2, fill_color=color, fill_opacity=0.85,
    ).next_to(barrel, UP, buff=-0.02)
    return VGroup(tip, barrel, bulb)


def make_organ_bath(center=ORIGIN, width=3.4, height=4.2, strip_scale=1.0,
                    with_mount=False, with_thermo=True, force_tracker=None,
                    seed=7, border_color=TEXT, label_text=None):
    """Build the carried schematic glass organ bath with live oxygen bubbles, dissolved O2,
    nutrient squares, optional fixed mount + force sensor, and optional thermometer.
    Returns a VGroup with references to sub-parts and an .add_bath_motion(scene) helper.
    """
    c = np.array(center, dtype=float)
    rng = np.random.default_rng(seed)

    # Glass vessel (open top)
    hw, hh = width / 2, height / 2
    glass = VMobject(stroke_color=border_color, stroke_width=3.5, fill_opacity=0)
    glass.set_points_as_corners([
        c + np.array([-hw, hh, 0]),
        c + np.array([-hw, -hh, 0]),
        c + np.array([hw, -hh, 0]),
        c + np.array([hw, hh, 0]),
    ])
    fluid_h = height * 0.84
    fluid = Rectangle(
        width=width - 0.08, height=fluid_h,
        stroke_width=0, fill_color=BATH_BLUE, fill_opacity=0.22,
    ).move_to(c + DOWN * (hh - fluid_h / 2 - 0.03))
    fluid_top_y = fluid.get_top()[1]
    fluid_bot_y = fluid.get_bottom()[1]
    surface = Line(
        [c[0] - hw + 0.04, fluid_top_y, 0],
        [c[0] + hw - 0.04, fluid_top_y, 0],
        color=BATH_BLUE, stroke_width=2.8, stroke_opacity=0.85,
    )

    # Gas inlet tube on bottom-left inside vessel
    inlet_x = c[0] - hw * 0.62
    inlet = VMobject(stroke_color=TEXT, stroke_width=2.5)
    inlet.set_points_as_corners([
        np.array([inlet_x - 0.25, fluid_top_y + 0.45, 0]),
        np.array([inlet_x, fluid_top_y + 0.45, 0]),
        np.array([inlet_x, fluid_bot_y + 0.25, 0]),
    ])

    # Suspended muscle strip
    strip_h = fluid_h * 0.66 * strip_scale
    strip_w = min(width * 0.30, 0.92) * strip_scale
    strip_center = np.array([c[0] + width * 0.04, (fluid_top_y + fluid_bot_y) / 2 - 0.05, 0])
    strip = make_muscle_strip(center=strip_center, width=strip_w, height=strip_h, color=TEAL, seed=seed)

    # Hollow oxygen bubbles rising from gas inlet
    bubbles = VGroup()
    bubble_data = []
    for _ in range(9):
        r = float(rng.uniform(0.06, 0.11)) * (0.85 if width < 2.5 else 1.0)
        b = Circle(radius=r, stroke_color=WHITE, stroke_width=1.8, fill_opacity=0)
        bx = inlet_x + float(rng.uniform(-0.16, 0.20))
        by = float(rng.uniform(fluid_bot_y + 0.32, fluid_top_y - 0.12))
        b.move_to([bx, by, 0])
        bubbles.add(b)
        bubble_data.append((bx, float(rng.uniform(0.55, 1.05)), float(rng.uniform(0, TAU))))

    # Dissolved oxygen dots
    o2_dots = VGroup()
    o2_data = []
    for _ in range(10):
        d = Dot(radius=0.032, color=WHITE, fill_opacity=0.72)
        dx = float(rng.uniform(c[0] - hw + 0.2, c[0] + hw - 0.2))
        dy = float(rng.uniform(fluid_bot_y + 0.2, fluid_top_y - 0.18))
        d.move_to([dx, dy, 0])
        o2_dots.add(d)
        o2_data.append((float(rng.uniform(-0.14, 0.14)), float(rng.uniform(0.10, 0.26))))

    # Nutrient yellow squares
    nutrients = VGroup()
    nut_data = []
    sq_side = 0.09 if width >= 2.5 else 0.075
    for _ in range(8):
        sq = Square(side_length=sq_side, stroke_width=0, fill_color=NUTRIENT_YELLOW, fill_opacity=0.88)
        sx = float(rng.uniform(c[0] - hw + 0.22, c[0] + hw - 0.22))
        sy = float(rng.uniform(fluid_bot_y + 0.22, fluid_top_y - 0.2))
        sq.move_to([sx, sy, 0])
        nutrients.add(sq)
        nut_data.append((float(rng.uniform(-0.16, 0.16)), float(rng.uniform(-0.06, 0.16))))

    g = VGroup(fluid, surface, inlet, bubbles, o2_dots, nutrients, strip, glass)
    g.fluid = fluid
    g.surface = surface
    g.inlet = inlet
    g.bubbles = bubbles
    g.o2_dots = o2_dots
    g.nutrients = nutrients
    g.strip = strip
    g.glass = glass
    g.fluid_top_y = fluid_top_y
    g.fluid_bot_y = fluid_bot_y
    g.inlet_x = inlet_x
    g.bounds = (c[0] - hw + 0.18, c[0] + hw - 0.18, fluid_bot_y + 0.18, fluid_top_y - 0.15)
    g.bubble_data = bubble_data
    g.o2_data = o2_data
    g.nut_data = nut_data
    g.center_pt = c

    # Optional fixed anchor & force sensor
    g.mount = None
    g.sensor = None
    g.arrows = None
    if with_mount:
        bot_anchor_y = fluid_bot_y + 0.12
        anchor_base = Line(
            [strip_center[0] - 0.28, bot_anchor_y, 0],
            [strip_center[0] + 0.28, bot_anchor_y, 0],
            color=TEXT, stroke_width=3.5,
        )
        anchor_stem = Line(
            [strip_center[0], bot_anchor_y, 0],
            strip.body.get_bottom(),
            color=TEXT, stroke_width=3.0,
        )
        sensor_w = min(1.55, width * 0.58)
        sensor_h = 0.48
        sensor_y = c[1] + hh + 0.52
        sensor_box = RoundedRectangle(
            corner_radius=0.09, width=sensor_w, height=sensor_h,
            stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.95,
        ).move_to([strip_center[0], sensor_y, 0])
        upper_stem = Line(
            strip.body.get_top(),
            sensor_box.get_bottom(),
            color=TEXT, stroke_width=3.0,
        )
        # Live force indicator bar inside sensor box
        bar_max_w = sensor_w - 0.26
        bar_bg = Rectangle(
            width=bar_max_w, height=0.14, stroke_color=GREY, stroke_width=1.2,
            fill_color=GREY, fill_opacity=0.25,
        ).move_to(sensor_box.get_center())
        bar_color = TEAL if border_color == TEXT else border_color
        if force_tracker is None:
            bar_fill = Rectangle(
                width=bar_max_w * 0.28, height=0.14, stroke_width=0,
                fill_color=bar_color, fill_opacity=0.95,
            ).align_to(bar_bg, LEFT).set_y(bar_bg.get_y())
            arrows = _tension_arrows(strip.body, scale=0.28, color=bar_color)
        else:
            def mk_bar(ft=force_tracker, bg=bar_bg, mw=bar_max_w, bc=bar_color):
                frac = float(np.clip(ft.get_value(), 0.08, 0.96))
                r = Rectangle(width=mw * frac, height=0.14, stroke_width=0, fill_color=bc, fill_opacity=0.95)
                r.align_to(bg, LEFT)
                r.set_y(bg.get_y())
                return r

            bar_fill = always_redraw(mk_bar)

            def mk_arrows(ft=force_tracker, sb=strip.body, bc=bar_color):
                frac = float(np.clip(ft.get_value(), 0.15, 1.0))
                return _tension_arrows(sb, scale=frac, color=bc)

            arrows = always_redraw(mk_arrows)

        g.mount = VGroup(anchor_base, anchor_stem, upper_stem)
        g.sensor = VGroup(sensor_box, bar_bg, bar_fill)
        g.arrows = arrows
        g.add(g.mount, g.sensor, g.arrows)

    # Optional thermometer
    g.thermo = None
    if with_thermo:
        thermo = make_thermometer(c + np.array([hw + 0.42, -0.1, 0]), height=min(2.3, height * 0.60))
        g.thermo = thermo
        g.add(thermo)

    # Optional label below vessel
    g.name_label = None
    if label_text:
        lt = T(label_text, size=24, color=border_color if border_color != TEXT else TEXT)
        lt.next_to(glass, DOWN, buff=0.18)
        g.name_label = lt
        g.add(lt)

    return g


def _tension_arrows(strip_body, scale=0.35, color=TEAL):
    """Paired inward-pulling arrows on the fixed-length muscle strip showing tension magnitude."""
    length = 0.22 + 0.34 * scale
    sw = 2.6 + 2.4 * scale
    cx = strip_body.get_center()[0]
    top_y = strip_body.get_top()[1] - 0.10
    bot_y = strip_body.get_bottom()[1] + 0.10
    a_top = Arrow(
        [cx, top_y, 0], [cx, top_y - length, 0],
        buff=0, color=color, stroke_width=sw, max_tip_length_to_length_ratio=0.45,
    )
    a_bot = Arrow(
        [cx, bot_y, 0], [cx, bot_y + length, 0],
        buff=0, color=color, stroke_width=sw, max_tip_length_to_length_ratio=0.45,
    )
    return VGroup(a_top, a_bot)


def attach_bath_updaters(bath):
    """Animate real rising O2 bubbles, drifting dissolved O2 dots, and drifting nutrient squares.
    Recomputes bounds from the bath's current fluid/inlet geometry so scaled or moved baths stay exact.
    """
    clock = [0.0]

    def _cur_bounds():
        fl = bath.fluid
        return (fl.get_left()[0] + 0.14, fl.get_right()[0] - 0.14,
                fl.get_bottom()[1] + 0.14, fl.get_top()[1] - 0.14)

    def _cur_inlet_x():
        return bath.inlet.get_right()[0]

    def update_bubbles(mob, dt):
        clock[0] += dt
        t = clock[0]
        _, _, y0, y1 = _cur_bounds()
        ix = _cur_inlet_x()
        for i, b in enumerate(mob):
            _, spd, ph = bath.bubble_data[i]
            ny = b.get_y() + spd * dt
            if ny > y1 + 0.04:
                ny = y0 + 0.06
            ox = ((i % 3) - 1) * 0.08
            nx = ix + ox + 0.05 * np.sin(3.2 * t + ph)
            b.move_to([nx, ny, 0])

    def update_o2(mob, dt):
        x0, x1, y0, y1 = _cur_bounds()
        for i, d in enumerate(mob):
            vx, vy = bath.o2_data[i]
            nx = d.get_x() + vx * dt
            ny = d.get_y() + vy * dt
            if ny > y1:
                ny = y0
            if nx < x0:
                nx = x1
            elif nx > x1:
                nx = x0
            d.move_to([nx, ny, 0])

    def update_nut(mob, dt):
        x0, x1, y0, y1 = _cur_bounds()
        for i, sq in enumerate(mob):
            vx, vy = bath.nut_data[i]
            nx = sq.get_x() + vx * dt
            ny = sq.get_y() + vy * dt
            if nx < x0:
                nx = x1
            elif nx > x1:
                nx = x0
            if ny < y0:
                ny = y1
            elif ny > y1:
                ny = y0
            sq.move_to([nx, ny, 0])

    bath.bubbles.add_updater(update_bubbles)
    bath.o2_dots.add_updater(update_o2)
    bath.nutrients.add_updater(update_nut)


def make_comparison_plot(box=(0.45, 6.25, -1.55, 1.95), ylabel="force", xlabel="time"):
    """Schematic plot with no numbered ticks, matching script.json."""
    return Plot(
        box=box, xr=(0, 10), yr=(0, 1.05),
        xticks=(), yticks=(), xlabel=xlabel, ylabel=ylabel,
        color=TEXT, label_size=26, stroke=3.0,
    )


def make_trace_key(pos):
    """Compact key distinguishing TEAL solid ('chemical + fluid') and PURPLE dotted ('fluid alone (control)')."""
    l1 = Line(ORIGIN, RIGHT * 0.65, color=TEAL, stroke_width=5.5)
    t1 = T("chemical + fluid", size=22, color=TEAL)
    r1 = VGroup(l1, t1).arrange(RIGHT, buff=0.18)

    l2 = DashedLine(ORIGIN, RIGHT * 0.65, color=CTRL_PURPLE, stroke_width=5.5, dash_length=0.11)
    t2 = T("fluid alone (control)", size=22, color=CTRL_PURPLE)
    r2 = VGroup(l2, t2).arrange(RIGHT, buff=0.18)

    g = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(pos)
    return g


def make_drop_stream(start_pt, target_y, color=CHEM_ORANGE, n=7, seed=11, spread_x=0.45):
    """A small animated group of falling/diffusing dots representing added fluid or chemical."""
    rng = np.random.default_rng(seed)
    dots = VGroup()
    targets = []
    for i in range(n):
        d = Dot(radius=0.068, color=color, fill_opacity=0.92)
        d.move_to(start_pt + UP * (i * 0.08))
        dots.add(d)
        tx = start_pt[0] + float(rng.uniform(-spread_x, spread_x))
        ty = target_y + float(rng.uniform(-0.85, 0.85))
        targets.append(np.array([tx, ty, 0.0]))
    return dots, targets


def _two_baths_group(force_t, force_c, center_x=-3.25, y=-0.38, show_ctrl_label=True):
    """Reusable matched pair of organ baths on the left side of the frame."""
    b_test = make_organ_bath(
        center=[center_x - 1.55, y, 0], width=2.12, height=3.05, strip_scale=0.80,
        with_mount=True, with_thermo=True, force_tracker=force_t, seed=7,
        border_color=TEXT, label_text="test bath",
    )
    b_ctrl = make_organ_bath(
        center=[center_x + 1.45, y, 0], width=2.12, height=3.05, strip_scale=0.80,
        with_mount=True, with_thermo=True, force_tracker=force_c, seed=19,
        border_color=CTRL_PURPLE, label_text="control" if show_ctrl_label else None,
    )
    return b_test, b_ctrl


# ------------------------------------------------------------------ scenes
class S00Hook(SpokenScene):
    """A piece of living tissue receives many signals inside the body.
    How can scientists find out what just one does?"""

    def construct(self):
        # Pale blue fluid backdrop filling central frame height
        bg_fluid = RoundedRectangle(
            corner_radius=0.4, width=6.6, height=5.8,
            stroke_color=BATH_BLUE, stroke_width=2.0, stroke_opacity=0.35,
            fill_color=BATH_BLUE, fill_opacity=0.10,
        ).move_to(ORIGIN)
        strip = make_muscle_strip(center=ORIGIN, width=1.6, height=4.0, color=TEAL, seed=3)
        tag = scope_tag("schematic")
        self.add(bg_fluid, strip, tag)

        # Build signal stream paths (5 GRAY streams + 1 ORANGE stream)
        rng = np.random.default_rng(42)
        gray_angles = [0.22 * PI, 0.45 * PI, 0.78 * PI, 1.15 * PI, 1.68 * PI]
        gray_paths = []
        gray_dots = VGroup()
        dot_state = []

        for ang in gray_angles:
            start = np.array([5.4 * np.cos(ang), 2.85 * np.sin(ang), 0.0])
            end = np.array([0.88 * np.cos(ang), 1.45 * np.sin(ang), 0.0])
            gray_paths.append((start, end))
            for k in range(3):
                d = Dot(radius=0.09, color=OTHER_GRAY, fill_opacity=0.9)
                t0 = k / 3.0
                d.move_to(start * (1 - t0) + end * t0)
                gray_dots.add(d)
                dot_state.append([start, end, t0, float(rng.uniform(0.32, 0.44))])

        # Single ORANGE stream from right
        o_start = np.array([4.95, -0.35, 0.0])
        o_end = np.array([0.92, -0.25, 0.0])
        orange_source = Dot(radius=0.22, color=CHEM_ORANGE, fill_opacity=0.95).move_to(o_start)
        orange_dots = VGroup()
        orange_state = []
        for k in range(4):
            d = Dot(radius=0.105, color=CHEM_ORANGE, fill_opacity=0.95)
            t0 = k / 4.0
            d.move_to(o_start * (1 - t0) + o_end * t0)
            orange_dots.add(d)
            orange_state.append([o_start, o_end, t0, 0.46])

        def flow_gray(mob, dt):
            for i, d in enumerate(mob):
                s, e, ph, spd = dot_state[i]
                ph = (ph + spd * dt) % 1.0
                dot_state[i][2] = ph
                d.move_to(s * (1 - ph) + e * ph)

        def flow_orange(mob, dt):
            for i, d in enumerate(mob):
                s, e, ph, spd = orange_state[i]
                ph = (ph + spd * dt) % 1.0
                orange_state[i][2] = ph
                d.move_to(s * (1 - ph) + e * ph)

        self.at("living tissue")
        tissue_lab = T("living tissue", size=28, color=TEAL, weight=BOLD).next_to(strip, DOWN, buff=0.22)
        self.play(FadeIn(tissue_lab), run_time=0.4)

        self.at("many signals")
        gray_dots.add_updater(flow_gray)
        orange_dots.add_updater(flow_orange)
        sig_lab = T("many signals", size=28, color=OTHER_GRAY).move_to([-5.0, 1.95, 0])
        self.play(FadeIn(gray_dots), FadeIn(orange_dots), FadeIn(orange_source), FadeIn(sig_lab), run_time=0.6)

        self.at("what just one")
        q_ring = Circle(radius=0.28, stroke_color=CHEM_ORANGE, stroke_width=4.0).move_to(orange_source)
        one_lab = T("just one signal?", size=28, color=CHEM_ORANGE, weight=BOLD).move_to([5.0, 0.55, 0])
        self.play(
            orange_source.animate.scale(1.35),
            GrowFromCenter(q_ring),
            FadeIn(one_lab),
            run_time=0.55,
        )
        self.play(
            q_ring.animate.scale(1.8).set_opacity(0.15),
            orange_source.animate.scale(1 / 1.35),
            run_time=0.75,
        )
        self.play(
            q_ring.animate.scale(1 / 1.8).set_opacity(0.95),
            orange_source.animate.scale(1.25),
            run_time=0.6,
        )
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Isolated Organ and Muscle Preparations"


class S02G7Isolate(SpokenScene):
    """They use isolated organ and muscle preparations. Think of spinning a bicycle wheel
    in a stand to test it on its own. Scientists keep a living part outside the body so
    they can choose what to change around it."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        strip = make_muscle_strip(center=ORIGIN, width=1.45, height=3.5, color=TEAL, seed=3)

        # Carry GRAY streams + ORANGE stream briefly from hook
        gray_angles = [0.25 * PI, 0.55 * PI, 0.85 * PI, 1.25 * PI, 1.72 * PI]
        gray_streams = VGroup(*[
            VGroup(*[
                Dot(radius=0.085, color=OTHER_GRAY).move_to(
                    np.array([r * np.cos(a), r * 0.55 * np.sin(a), 0])
                )
                for r in (1.7, 2.7, 3.8)
            ])
            for a in gray_angles
        ])
        self.add(badge, strip, gray_streams, tag)

        # Fiber shimmer updater so tissue visibly stays alive
        t_alive = [0.0]

        def shimmer(mob, dt):
            t_alive[0] += dt
            mob.set_stroke(opacity=0.28 + 0.52 * np.sin(5.0 * t_alive[0]))

        strip.fibers.add_updater(shimmer)

        self.at("isolated organ")
        slide_anims = [
            s.animate.shift(np.array([4.5 * np.cos(a), 3.0 * np.sin(a), 0])).set_opacity(0)
            for s, a in zip(gray_streams, gray_angles)
        ]
        self.play(*slide_anims, run_time=1.2)
        self.remove(gray_streams)

        iso_lab = T("isolated living tissue", size=28, color=TEAL, weight=BOLD).next_to(strip, DOWN, buff=0.25)
        self.play(FadeIn(iso_lab), run_time=0.45)

        self.at("bicycle wheel")
        # Schematic bicycle wheel held in a stand
        wheel_c = np.array([0, 0.25, 0])
        rim = Circle(radius=1.55, stroke_color=TEXT, stroke_width=8.0).move_to(wheel_c)
        hub = Dot(radius=0.14, color=GOLD).move_to(wheel_c)
        spokes = VGroup(*[
            Line(wheel_c, wheel_c + 1.52 * np.array([np.cos(k * PI / 4), np.sin(k * PI / 4), 0]),
                 color=TEXT if k == 0 else GREY, stroke_width=4.0 if k == 0 else 2.5)
            for k in range(8)
        ])
        rim_marker = Dot(radius=0.14, color=GOLD).move_to(
            wheel_c + 1.55 * np.array([np.cos(PI / 3), np.sin(PI / 3), 0])
        )
        stand = VGroup(
            Line(wheel_c + LEFT * 0.12, wheel_c + np.array([-0.85, -2.05, 0]), color=TEXT, stroke_width=5.0),
            Line(wheel_c + RIGHT * 0.12, wheel_c + np.array([0.85, -2.05, 0]), color=TEXT, stroke_width=5.0),
            Line(wheel_c + np.array([-1.2, -2.05, 0]), wheel_c + np.array([1.2, -2.05, 0]), color=TEXT, stroke_width=5.0),
        )
        push_arrow = Arrow(
            wheel_c + np.array([-0.45, 2.05, 0]),
            wheel_c + np.array([0.85, 2.05, 0]),
            buff=0, color=CHEM_ORANGE, stroke_width=6.0,
        )
        wheel_grp = VGroup(spokes, rim, hub, rim_marker)
        wheel_lab = T("test one part on its own", size=28, color=TEXT).move_to([0, -2.55, 0])

        strip.fibers.remove_updater(shimmer)
        self.play(FadeOut(strip), FadeOut(iso_lab), FadeIn(stand), FadeIn(wheel_grp), FadeIn(push_arrow), FadeIn(wheel_lab), run_time=0.7)

        spin_dur = max(0.8, self.t_of("living part") - 0.2 - self.elapsed())
        # ~90 deg/s (~30 deg per frame at 3 fps) so spokes & GOLD rim marker visibly spin without aliasing
        self.play(Rotate(wheel_grp, angle=-2.1 * PI, about_point=wheel_c), run_time=spin_dur, rate_func=linear)

        self.at("living part")
        bath = make_organ_bath(center=[0, -0.2, 0], width=3.4, height=4.1, strip_scale=1.0,
                               with_mount=False, with_thermo=False, seed=7)
        self.play(FadeOut(stand), FadeOut(wheel_grp), FadeOut(push_arrow), FadeOut(wheel_lab), FadeIn(bath), run_time=0.75)
        attach_bath_updaters(bath)

        self.at("choose what to change")
        dropper = make_dropper([0.12, bath.fluid_top_y + 0.55, 0], color=CHEM_ORANGE, scale=1.05)
        drop_lab = T("one chosen change", size=26, color=CHEM_ORANGE).next_to(dropper, RIGHT, buff=0.25)
        self.play(FadeIn(dropper, shift=DOWN * 0.25), FadeIn(drop_lab), run_time=0.6)
        self.finish()


class S03HsBath(SpokenScene):
    """Take a strip of muscle. Place it in an organ bath, a container of body-like salt
    solution with oxygen and nutrients to keep cells alive. Hold the temperature steady
    because warming or cooling can change how a tissue works."""

    def construct(self):
        badge = level_badge(0)  # starts at Grade 7, hops to High school on "take a strip"
        bath = make_organ_bath(center=[0, -0.2, 0], width=3.6, height=4.2, strip_scale=1.0,
                               with_mount=False, with_thermo=False, seed=7)
        tag = scope_tag("schematic")
        self.add(badge, bath, tag)
        attach_bath_updaters(bath)

        self.at("take a strip")
        hop_badge(self, badge, 1, run_time=0.6)

        self.at("organ bath")
        bath_lab = T("organ bath", size=30, color=TEXT, weight=BOLD).next_to(bath.glass, DOWN, buff=0.22)
        salt_lab = T("salt solution", size=26, color=BATH_BLUE).next_to(bath.glass, LEFT, buff=0.35).shift(DOWN * 0.4)
        self.play(FadeIn(bath_lab), FadeIn(salt_lab), run_time=0.55)

        self.at("oxygen")
        oxy_lab = T("oxygen", size=28, color=WHITE, weight=BOLD).next_to(bath.glass, LEFT, buff=0.35).shift(UP * 0.7)
        oxy_arr = Arrow(oxy_lab.get_right() + RIGHT * 0.08, [bath.inlet_x - 0.05, 0.5, 0],
                        buff=0, color=WHITE, stroke_width=3.5)
        self.play(FadeOut(salt_lab), FadeIn(oxy_lab), GrowArrow(oxy_arr), run_time=0.5)

        self.at("nutrients")
        nut_lab = T("nutrients", size=28, color=NUTRIENT_YELLOW, weight=BOLD).next_to(bath.glass, RIGHT, buff=0.35).shift(UP * 0.25)
        nut_arr = Arrow(nut_lab.get_left() + LEFT * 0.08, [bath.center_pt[0] + 0.9, 0.05, 0],
                        buff=0, color=NUTRIENT_YELLOW, stroke_width=3.5)
        self.play(FadeOut(oxy_lab), FadeOut(oxy_arr), FadeIn(nut_lab), GrowArrow(nut_arr), run_time=0.5)

        self.at("temperature steady")
        thermo = make_thermometer([2.55, -0.25, 0], height=2.6, fill_frac=0.64)
        temp_lab = T("steady temperature", size=26, color=GOLD, weight=BOLD).next_to(thermo, RIGHT, buff=0.28)
        self.play(FadeOut(nut_lab), FadeOut(nut_arr), FadeIn(thermo), FadeIn(temp_lab), run_time=0.65)
        # Brief subtle warm-cool settle to the gold mark
        self.play(thermo.mercury.animate.stretch_to_fit_height(1.75, about_edge=DOWN), run_time=0.55)
        self.play(thermo.mercury.animate.stretch_to_fit_height(1.44, about_edge=DOWN), run_time=0.55)
        self.finish()


class S04HsForce(SpokenScene):
    """Attach the muscle at both ends to hold it at a set length. Connect one end to a
    force sensor to measure how hard it pulls. Add a chemical to the bath so you can
    choose what reaches the muscle."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        ft = ValueTracker(0.28)
        bath = make_organ_bath(center=[-0.2, -0.35, 0], width=3.6, height=4.1, strip_scale=0.98,
                               with_mount=False, with_thermo=True, force_tracker=ft, seed=7)
        self.add(badge, bath, tag)
        attach_bath_updaters(bath)

        # Build mount pieces separately so they animate in on cue
        strip_c = bath.strip.body.get_center()
        bot_y = bath.fluid_bot_y + 0.12
        anchor_base = Line([strip_c[0] - 0.34, bot_y, 0], [strip_c[0] + 0.34, bot_y, 0], color=TEXT, stroke_width=4.0)
        anchor_stem = Line([strip_c[0], bot_y, 0], bath.strip.body.get_bottom(), color=TEXT, stroke_width=3.5)
        arrows = _tension_arrows(bath.strip.body, scale=0.28, color=TEAL)

        self.at("both ends")
        self.play(Create(anchor_base), Create(anchor_stem), run_time=0.55)
        fixed_lab = T("fixed length", size=26, color=TEXT).next_to(bath.glass, LEFT, buff=0.35).shift(DOWN * 0.65)
        self.play(FadeIn(arrows), FadeIn(fixed_lab), run_time=0.45)

        self.at("force sensor")
        sensor_box = RoundedRectangle(
            corner_radius=0.10, width=1.85, height=0.54,
            stroke_color=TEXT, stroke_width=2.8, fill_color=BG, fill_opacity=0.95,
        ).move_to([strip_c[0], bath.glass.get_top()[1] + 0.62, 0])
        upper_stem = Line(bath.strip.body.get_top(), sensor_box.get_bottom(), color=TEXT, stroke_width=3.5)
        bar_bg = Rectangle(width=1.45, height=0.16, stroke_color=GREY, stroke_width=1.5, fill_color=GREY, fill_opacity=0.25).move_to(sensor_box)
        bar_fill = Rectangle(width=1.45 * 0.28, height=0.16, stroke_width=0, fill_color=TEAL, fill_opacity=0.95).align_to(bar_bg, LEFT).set_y(bar_bg.get_y())
        sensor_lab = T("force sensor", size=28, color=TEAL, weight=BOLD).next_to(sensor_box, RIGHT, buff=0.25)
        self.play(Create(upper_stem), FadeIn(sensor_box), FadeIn(bar_bg), FadeIn(bar_fill), FadeIn(sensor_lab), run_time=0.65)

        self.at("add a chemical")
        drop_x = bath.center_pt[0] - 0.85
        dropper = make_dropper([drop_x, bath.fluid_top_y + 0.62, 0], color=CHEM_ORANGE, scale=0.92)
        dots, targets = make_drop_stream(np.array([drop_x, bath.fluid_top_y + 0.45, 0]),
                                         target_y=bath.strip.body.get_center()[1], color=CHEM_ORANGE, n=9, seed=11, spread_x=0.95)
        chem_lab = T("test chemical", size=26, color=CHEM_ORANGE, weight=BOLD).next_to(dropper, LEFT, buff=0.22)
        self.play(FadeIn(dropper, shift=DOWN * 0.2), FadeIn(chem_lab), run_time=0.5)
        self.play(
            *[d.animate.move_to(t) for d, t in zip(dots, targets)],
            run_time=1.4,
            rate_func=smooth,
        )
        # No change in tension arrows or sensor reading (schematic setup only)
        self.finish()


class S05HsUses(SpokenScene):
    """Drug developers test medicines, heart researchers study how hearts beat,
    and gut researchers study how intestines squeeze."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        bath = make_organ_bath(center=[0, -0.25, 0], width=3.4, height=4.0, strip_scale=0.95,
                               with_mount=True, with_thermo=True, seed=7)
        self.add(badge, bath, tag)
        attach_bath_updaters(bath)

        # Shift & shrink bath slightly to make room on right
        self.play(bath.animate.scale(0.82).move_to([-3.25, -0.35, 0]), run_time=0.5)

        self.at("drug developers")
        # Schematic medicine vial
        vial_body = RoundedRectangle(corner_radius=0.14, width=0.95, height=1.35, stroke_color=TEXT, stroke_width=3.0, fill_color=CHEM_ORANGE, fill_opacity=0.25)
        vial_cap = Rectangle(width=0.58, height=0.28, stroke_color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.85).next_to(vial_body, UP, buff=0)
        vial_lbl_line = Line(LEFT * 0.3, RIGHT * 0.3, color=CHEM_ORANGE, stroke_width=4.0).move_to(vial_body.get_center())
        vial = VGroup(vial_body, vial_cap, vial_lbl_line).move_to([1.05, 0.35, 0])
        vial_txt = T("drug developer", size=24, color=CHEM_ORANGE).next_to(vial, DOWN, buff=0.22)
        self.play(FadeIn(vial, shift=UP * 0.2), FadeIn(vial_txt), run_time=0.45)

        self.at("heart researchers")
        # Schematic beating heart trace
        hr_box = RoundedRectangle(corner_radius=0.14, width=2.3, height=1.35, stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.9).move_to([3.75, 0.35, 0])
        beat_pts = [
            [-0.95, 0.0, 0], [-0.6, 0.0, 0], [-0.45, 0.16, 0], [-0.32, 0.0, 0],
            [-0.18, -0.18, 0], [-0.04, 0.48, 0], [0.10, -0.22, 0], [0.24, 0.0, 0],
            [0.48, 0.18, 0], [0.68, 0.0, 0], [0.95, 0.0, 0],
        ]
        beat_line = VMobject(stroke_color=TEAL, stroke_width=4.0)
        beat_line.set_points_as_corners([hr_box.get_center() + np.array(p) for p in beat_pts])
        heart_txt = T("heart researcher", size=24, color=TEAL).next_to(hr_box, DOWN, buff=0.22)
        self.play(FadeIn(hr_box), Create(beat_line), FadeIn(heart_txt), run_time=0.55)

        self.at("gut researchers")
        # Schematic intestine tube with traveling squeeze ring
        gut_c = np.array([2.4, -1.65, 0])
        gut_tube = RoundedRectangle(corner_radius=0.28, width=3.4, height=0.62, stroke_color=TEXT, stroke_width=2.8, fill_color=TEAL, fill_opacity=0.22).move_to(gut_c)
        sq_x = ValueTracker(-1.15)
        squeeze_ring = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.12, width=0.52, height=0.40,
            stroke_color=GOLD, stroke_width=3.5, fill_color=GOLD, fill_opacity=0.35,
        ).move_to(gut_c + RIGHT * sq_x.get_value()))
        gut_txt = T("gut researcher", size=24, color=GOLD).next_to(gut_tube, DOWN, buff=0.20)
        self.play(FadeIn(gut_tube), FadeIn(squeeze_ring), FadeIn(gut_txt), run_time=0.4)
        self.play(sq_x.animate.set_value(1.15), run_time=1.35, rate_func=linear)

        # Objects retire as bath returns to center/full size
        self.play(
            FadeOut(VGroup(vial, vial_txt, hr_box, beat_line, heart_txt, gut_tube, squeeze_ring, gut_txt)),
            bath.animate.scale(1 / 0.82).move_to([0, -0.25, 0]),
            run_time=0.6,
        )
        self.finish()


class S06ColReadout(SpokenScene):
    """We plot the force from the sensor over time. A stronger pull would make the line rise.
    Use matching muscle strips in identical baths so we can compare them. The control gets no test chemical."""

    def construct(self):
        badge = level_badge(1)  # starts High school, hops to College on "we plot the"
        tag = scope_tag("schematic")
        ft = ValueTracker(0.22)
        bath = make_organ_bath(center=[-3.25, -0.2, 0], width=2.85, height=3.85, strip_scale=0.92,
                               with_mount=True, with_thermo=True, force_tracker=ft, seed=7)
        self.add(badge, bath, tag)
        attach_bath_updaters(bath)

        self.at("we plot the")
        hop_badge(self, badge, 2, run_time=0.6)

        P = make_comparison_plot(box=(0.45, 6.25, -1.6, 1.95))
        t_ex = ValueTracker(0.0)
        ex_curve = P.live_curve(lambda x: _force_curve(x, t0=2.5, amp=0.55, k=1.4, base=0.22), t_ex, color=TEAL, width=6.0)
        ex_dot = P.dot(lambda: t_ex.get_value(), lambda: _force_curve(t_ex.get_value(), t0=2.5, amp=0.55, k=1.4, base=0.22), color=WHITE, ring=TEAL, radius=0.10)
        self.play(Create(P), run_time=0.55)
        self.add(ex_curve, ex_dot)
        self.play(t_ex.animate.set_value(2.4), run_time=0.9, rate_func=linear)

        self.at("stronger pull")
        ex_lab = T("example force change", size=24, color=TEAL).move_to([3.35, 2.30, 0])
        self.play(FadeIn(ex_lab), run_time=0.35)
        # Synchronize tracker rise with sensor bar and tension arrows
        def sync_ft(mob):
            ft.set_value(_force_curve(t_ex.get_value(), t0=2.5, amp=0.55, k=1.4, base=0.22))
        ex_curve.add_updater(sync_ft)
        self.play(t_ex.animate.set_value(8.5), run_time=1.8, rate_func=linear)
        ex_curve.remove_updater(sync_ft)

        self.at("matching muscle")
        # Clear example completely and split into two identical baths
        self.play(FadeOut(ex_curve), FadeOut(ex_dot), FadeOut(ex_lab), FadeOut(bath), run_time=0.4)
        ft_pair = ValueTracker(0.22)
        fc_pair = ValueTracker(0.22)
        b_test, b_ctrl = _two_baths_group(ft_pair, fc_pair, show_ctrl_label=False)
        self.play(FadeIn(b_test), FadeIn(b_ctrl), run_time=0.65)
        attach_bath_updaters(b_test)
        attach_bath_updaters(b_ctrl)

        t_cmp = ValueTracker(0.0)
        c_solid = P.live_curve(lambda x: 0.22, t_cmp, color=TEAL, width=6.0)
        c_ctrl = _live_dashed_curve(P, lambda x: 0.22, t_cmp, color=CTRL_PURPLE, width=5.5)
        self.add(c_solid, c_ctrl)
        self.play(t_cmp.animate.set_value(4.5), run_time=1.2, rate_func=linear)

        self.at("the control")
        ctrl_lab = T("control", size=24, color=CTRL_PURPLE, weight=BOLD).next_to(b_ctrl.glass, DOWN, buff=0.18)
        no_chem_lab = T("no test chemical", size=22, color=CTRL_PURPLE).next_to(ctrl_lab, DOWN, buff=0.08)
        self.play(FadeIn(ctrl_lab), FadeIn(no_chem_lab), run_time=0.45)
        self.finish()


class S07ColPredict(SpokenScene):
    """Add the chemical mixed in fluid to one bath, and the same fluid alone to the control.
    Suppose both muscles begin to pull harder, by the same amount. Can we credit the increase to the chemical?"""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        ft = ValueTracker(0.22)
        fc = ValueTracker(0.22)
        b_test, b_ctrl = _two_baths_group(ft, fc, show_ctrl_label=True)
        P = make_comparison_plot(box=(0.45, 6.25, -1.65, 1.50))
        key = make_trace_key([3.35, 2.55, 0])
        self.add(badge, b_test, b_ctrl, P, key, tag)
        attach_bath_updaters(b_test)
        attach_bath_updaters(b_ctrl)

        t_val = ValueTracker(0.0)
        fn = lambda x: _force_curve(x, t0=3.0, amp=0.52, k=1.5, base=0.22)
        c_teal = P.live_curve(fn, t_val, color=TEAL, width=6.5)
        c_purp = _live_dashed_curve(P, fn, t_val, color=CTRL_PURPLE, width=5.5)
        self.add(c_teal, c_purp)
        self.play(t_val.animate.set_value(2.95), run_time=0.65, rate_func=linear)

        self.at("chemical mixed")
        # Equal BLUE carrier fluid enters BOTH; ORANGE dots enter test bath ONLY
        d_blue_t, tgt_bt = make_drop_stream(
            np.array([b_test.center_pt[0] - 0.35, b_test.fluid_top_y + 0.55, 0]),
            b_test.strip.body.get_center()[1], color=BATH_BLUE, n=5, seed=21, spread_x=0.55,
        )
        d_org_t, tgt_ot = make_drop_stream(
            np.array([b_test.center_pt[0] + 0.25, b_test.fluid_top_y + 0.55, 0]),
            b_test.strip.body.get_center()[1], color=CHEM_ORANGE, n=6, seed=22, spread_x=0.55,
        )
        add_mark = P.vline(3.0, label="addition", color=WHITE, size=22, dashed=True)
        self.play(
            Create(add_mark),
            *[d.animate.move_to(p) for d, p in zip(d_blue_t, tgt_bt)],
            *[d.animate.move_to(p) for d, p in zip(d_org_t, tgt_ot)],
            run_time=1.0,
        )

        self.at("same fluid alone")
        d_blue_c, tgt_bc = make_drop_stream(
            np.array([b_ctrl.center_pt[0], b_ctrl.fluid_top_y + 0.55, 0]),
            b_ctrl.strip.body.get_center()[1], color=BATH_BLUE, n=5, seed=23, spread_x=0.55,
        )
        self.play(*[d.animate.move_to(p) for d, p in zip(d_blue_c, tgt_bc)], run_time=0.9)

        self.at("both muscles begin")
        def sync_both(mob):
            v = fn(t_val.get_value())
            ft.set_value(v)
            fc.set_value(v)
        c_teal.add_updater(sync_both)
        self.play(t_val.animate.set_value(9.5), run_time=2.3, rate_func=linear)
        c_teal.remove_updater(sync_both)

        self.at("can we credit")
        q = question_card("Can we credit the chemical?", y=-3.05, size=30, max_w=9.8)
        self.play(FadeIn(q), run_time=0.5)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Can we credit the chemical?"
    CARD = {"y": -3.05, "size": 30, "max_w": 9.8}
    RING_AT = (6.0, -2.95, 0)
    SECONDS = 4.5

    def backdrop(self):
        ft = ValueTracker(0.74)
        fc = ValueTracker(0.74)
        b_test, b_ctrl = _two_baths_group(ft, fc, show_ctrl_label=True)
        P = make_comparison_plot(box=(0.45, 6.25, -1.65, 1.50))
        fn = lambda x: _force_curve(x, t0=3.0, amp=0.52, k=1.5, base=0.22)
        c_teal = P.curve(fn, color=TEAL, width=6.5)
        c_purp = _dashed_curve(P, fn, color=CTRL_PURPLE, width=5.5)
        add_mark = P.vline(3.0, label="addition", color=WHITE, size=22, dashed=True)
        key = make_trace_key([3.35, 2.55, 0])
        sc = scope_tag("schematic").move_to([4.55, -3.18, 0])
        return VGroup(b_test, b_ctrl, P, add_mark, c_teal, c_purp, key, sc)


class S09ColCompare(SpokenScene):
    """The control pulled harder without the test chemical. The rises were equal,
    so this test found no extra pull with the chemical. Something both muscles experienced
    may explain the rise."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        ft = ValueTracker(0.74)
        fc = ValueTracker(0.74)
        b_test, b_ctrl = _two_baths_group(ft, fc, show_ctrl_label=True)
        P = make_comparison_plot(box=(0.45, 6.25, -1.65, 1.50))
        fn = lambda x: _force_curve(x, t0=3.0, amp=0.52, k=1.5, base=0.22)
        c_teal = P.curve(fn, color=TEAL, width=6.5)
        c_purp = _dashed_curve(P, fn, color=CTRL_PURPLE, width=5.5)
        add_mark = P.vline(3.0, label="addition", color=WHITE, size=22, dashed=True)
        key = make_trace_key([3.35, 2.55, 0])
        self.add(badge, b_test, b_ctrl, P, add_mark, c_teal, c_purp, key, tag)
        attach_bath_updaters(b_test)
        attach_bath_updaters(b_ctrl)

        self.at("the control pulled")
        # Pulse PURPLE trace and control sensor, then TEAL trace
        self.play(
            c_purp.animate.set_stroke(width=10.5),
            b_ctrl.sensor[0].animate.set_stroke(color=CTRL_PURPLE, width=5.0),
            run_time=0.55,
        )
        self.play(
            c_purp.animate.set_stroke(width=5.5),
            b_ctrl.sensor[0].animate.set_stroke(color=TEXT, width=2.5),
            run_time=0.45,
        )
        self.play(c_teal.animate.set_stroke(width=10.5), run_time=0.45)
        self.play(c_teal.animate.set_stroke(width=6.5), run_time=0.4)

        self.at("rises were equal")
        y_lo = P.pt(7.2, 0.22)[1]
        y_hi = P.pt(7.2, 0.74)[1]
        bx1 = P.pt(6.6, 0.22)[0]
        bx2 = P.pt(7.4, 0.22)[0]
        brk_teal = BraceBetweenPoints([bx1, y_lo, 0], [bx1, y_hi, 0], direction=LEFT, color=TEAL)
        brk_purp = BraceBetweenPoints([bx2, y_lo, 0], [bx2, y_hi, 0], direction=RIGHT, color=CTRL_PURPLE)
        eq_lab = T("equal rises", size=28, color=GOLD, weight=BOLD).move_to([(bx1 + bx2) / 2, y_hi + 0.42, 0])
        self.play(GrowFromCenter(brk_teal), GrowFromCenter(brk_purp), FadeIn(eq_lab), run_time=0.7)

        self.at("something both muscles")
        # Pulse BLUE fluid in both baths
        self.play(
            b_test.fluid.animate.set_fill(opacity=0.52),
            b_ctrl.fluid.animate.set_fill(opacity=0.52),
            run_time=0.55,
        )
        self.play(
            b_test.fluid.animate.set_fill(opacity=0.22),
            b_ctrl.fluid.animate.set_fill(opacity=0.22),
            run_time=0.55,
        )
        shared_lab = T("shared change in both baths?", size=26, color=BATH_BLUE).move_to([3.35, -2.55, 0])
        self.play(FadeIn(shared_lab), run_time=0.45)
        self.finish()


class S10GradCheck(SpokenScene):
    """Before trusting that result, check both muscles with a signal known to make them pull.
    Both force lines should rise, confirming they still respond. A flat line could mean the
    tissue or equipment has failed."""

    def construct(self):
        badge = level_badge(2)  # starts College, hops to Graduate on "before trusting that"
        tag = scope_tag("schematic")
        ft = ValueTracker(0.22)
        fc = ValueTracker(0.22)
        b_test, b_ctrl = _two_baths_group(ft, fc, show_ctrl_label=True)
        P = make_comparison_plot(box=(0.45, 6.25, -1.65, 1.50))
        panel_title = T("health check: both respond", size=26, color=CHECK_GREEN, weight=BOLD).move_to([3.45, 2.55, 0])
        self.add(badge, b_test, b_ctrl, P, panel_title, tag)
        attach_bath_updaters(b_test)
        attach_bath_updaters(b_ctrl)

        t_val = ValueTracker(0.0)
        fn = lambda x: _force_curve(x, t0=3.2, amp=0.56, k=1.6, base=0.22)
        c_teal = P.live_curve(fn, t_val, color=TEAL, width=6.5)
        c_purp = _live_dashed_curve(P, fn, t_val, color=CTRL_PURPLE, width=5.5)
        self.add(c_teal, c_purp)

        self.at("before trusting that")
        hop_badge(self, badge, 3, run_time=0.6)
        self.play(t_val.animate.set_value(3.15), run_time=0.7, rate_func=linear)

        self.at("signal known")
        gt_dots, gt_tgts = make_drop_stream(
            np.array([b_test.center_pt[0], b_test.fluid_top_y + 0.55, 0]),
            b_test.strip.body.get_center()[1], color=CHECK_GREEN, n=6, seed=31, spread_x=0.55,
        )
        gc_dots, gc_tgts = make_drop_stream(
            np.array([b_ctrl.center_pt[0], b_ctrl.fluid_top_y + 0.55, 0]),
            b_ctrl.strip.body.get_center()[1], color=CHECK_GREEN, n=6, seed=32, spread_x=0.55,
        )
        g_lab = T("known working signal", size=24, color=CHECK_GREEN, weight=BOLD).move_to([-3.25, -2.85, 0])
        g_mark = P.vline(3.2, label="check signal", color=CHECK_GREEN, size=22, dashed=True)
        self.play(
            FadeIn(g_lab),
            Create(g_mark),
            *[d.animate.move_to(p) for d, p in zip(gt_dots, gt_tgts)],
            *[d.animate.move_to(p) for d, p in zip(gc_dots, gc_tgts)],
            run_time=1.0,
        )

        self.at("both force lines")
        def sync_both(mob):
            v = fn(t_val.get_value())
            ft.set_value(v)
            fc.set_value(v)
        c_teal.add_updater(sync_both)
        self.play(t_val.animate.set_value(9.5), run_time=2.0, rate_func=linear)
        c_teal.remove_updater(sync_both)

        self.at("flat line could mean")
        # Clear successful state completely (plot, dots, label, control bath) and reset test bath to baseline
        for sub in (b_ctrl.bubbles, b_ctrl.o2_dots, b_ctrl.nutrients, b_ctrl.arrows, b_ctrl.sensor[2]):
            sub.clear_updaters()
        self.play(
            FadeOut(c_teal), FadeOut(c_purp), FadeOut(g_mark), FadeOut(P),
            FadeOut(gt_dots), FadeOut(gc_dots), FadeOut(g_lab),
            FadeOut(panel_title), FadeOut(b_ctrl),
            ft.animate.set_value(0.22),
            fc.animate.set_value(0.22),
            run_time=0.32,
        )

        # Replace with a separately labeled 'possible failed check' panel; GREEN dots enter one bath
        fail_title = T("possible failed check", size=26, color=RED, weight=BOLD).move_to([3.45, 2.55, 0])
        P_fail = make_comparison_plot(box=(0.45, 6.25, -1.65, 1.50))
        f_mark = P_fail.vline(3.2, label="check signal", color=CHECK_GREEN, size=22, dashed=True)
        t_fail = ValueTracker(0.0)
        flat_line = P_fail.live_curve(lambda x: 0.22, t_fail, color=TEAL, width=6.5)
        gf_dots, gf_tgts = make_drop_stream(
            np.array([b_test.center_pt[0], b_test.fluid_top_y + 0.55, 0]),
            b_test.strip.body.get_center()[1], color=CHECK_GREEN, n=6, seed=33, spread_x=0.55,
        )
        self.play(FadeIn(fail_title), FadeIn(P_fail), Create(f_mark), run_time=0.3)
        self.add(flat_line)
        self.play(t_fail.animate.set_value(3.15), run_time=0.45, rate_func=linear)
        self.play(
            *[d.animate.move_to(p) for d, p in zip(gf_dots, gf_tgts)],
            t_fail.animate.set_value(9.5),
            run_time=1.45,
            rate_func=linear,
        )
        self.finish()


class S11GradLimits(SpokenScene):
    """A working muscle in a bath still lacks its usual blood flow and incoming signals
    from the body. Its result holds for that tissue, species, temperature and concentration.
    To know what happens inside the body, scientists need further evidence."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        fn = lambda x: _force_curve(x, t0=3.2, amp=0.56, k=1.6, base=0.22)
        ft = ValueTracker(fn(9.5))  # matches the high plateau shown on the single TEAL plot
        bath = make_organ_bath(center=[-2.6, -0.25, 0], width=3.1, height=3.85, strip_scale=0.92,
                               with_mount=True, with_thermo=True, force_tracker=ft, seed=7)
        dropper = make_dropper([bath.center_pt[0] - 0.72, bath.fluid_top_y + 0.55, 0], color=CHEM_ORANGE, scale=0.88)

        # Single TEAL trace matching the single bath and ORANGE test-chemical dropper
        P = make_comparison_plot(box=(0.65, 6.2, -1.65, 1.50))
        c_teal = P.curve(fn, color=TEAL, width=6.0)
        ev_mark = P.vline(3.2, label="addition", color=WHITE, size=22, dashed=True)
        self.add(badge, bath, dropper, P, ev_mark, c_teal, tag)
        attach_bath_updaters(bath)

        self.at("blood flow")
        # Schematic disconnected short blood vessel outside the glass (left)
        bv_y = -0.35
        vessel = RoundedRectangle(corner_radius=0.14, width=1.65, height=0.38, stroke_color=RED, stroke_width=3.0, fill_color=RED, fill_opacity=0.20).move_to([-5.35, bv_y, 0])
        bv_dots = VGroup(*[Dot(radius=0.055, color=RED).move_to([-5.95 + k * 0.4, bv_y, 0]) for k in range(3)])
        bv_lab = T("blood flow\n(absent)", size=22, color=RED, line_spacing=0.8).next_to(vessel, DOWN, buff=0.16)
        self.play(FadeIn(vessel), FadeIn(bv_dots), FadeIn(bv_lab), run_time=0.55)

        def flow_bv(mob, dt):
            for d in mob:
                nx = d.get_x() + 0.7 * dt
                if nx > vessel.get_right()[0] - 0.12:
                    nx = vessel.get_left()[0] + 0.12
                d.set_x(nx)
        bv_dots.add_updater(flow_bv)

        self.at("incoming signals")
        # Schematic disconnected nerve ending with moving GRAY dots
        nv_y = 0.95
        nerve = Line([-6.1, nv_y, 0], [-4.55, nv_y, 0], color=OTHER_GRAY, stroke_width=5.0)
        nv_tip = Circle(radius=0.14, stroke_color=OTHER_GRAY, stroke_width=2.5, fill_color=OTHER_GRAY, fill_opacity=0.3).move_to([-4.55, nv_y, 0])
        nv_dots = VGroup(*[Dot(radius=0.055, color=OTHER_GRAY).move_to([-5.95 + k * 0.45, nv_y, 0]) for k in range(3)])
        nv_lab = T("body signals\n(absent)", size=22, color=OTHER_GRAY, line_spacing=0.8).next_to(nerve, DOWN, buff=0.28)
        self.play(FadeIn(nerve), FadeIn(nv_tip), FadeIn(nv_dots), FadeIn(nv_lab), run_time=0.55)

        def flow_nv(mob, dt):
            for d in mob:
                nx = d.get_x() + 0.75 * dt
                if nx > -4.65:
                    nx = -6.0
                d.set_x(nx)
        nv_dots.add_updater(flow_nv)

        self.at("tissue")
        bv_dots.clear_updaters()
        nv_dots.clear_updaters()
        self.play(FadeOut(VGroup(vessel, bv_dots, bv_lab, nerve, nv_tip, nv_dots, nv_lab)), run_time=0.4)
        self.play(bath.strip.body.animate.set_stroke(width=7.0), run_time=0.28)
        t_chip = chip("tissue", color=TEAL, size=22, pad=0.16).move_to([-5.48, 0.95, 0])
        self.play(bath.strip.body.animate.set_stroke(width=3.5), FadeIn(t_chip), run_time=0.28)

        self.at("species")
        sp_chip = chip("species", color=TEXT, size=22, pad=0.16).move_to([-5.48, 0.08, 0])
        self.play(FadeIn(sp_chip), run_time=0.38)

        self.at("temperature")
        tmp_chip = chip("temperature", color=GOLD, size=22, pad=0.16).move_to([-5.48, -0.79, 0])
        self.play(bath.thermo.mark.animate.set_stroke(width=7.0), FadeIn(tmp_chip), run_time=0.32)
        self.play(bath.thermo.mark.animate.set_stroke(width=3.5), run_time=0.28)

        self.at("concentration")
        con_chip = chip("concentration", color=CHEM_ORANGE, size=22, pad=0.16).move_to([-5.48, -1.66, 0])
        self.play(dropper.animate.scale(1.2), FadeIn(con_chip), run_time=0.32)
        self.play(dropper.animate.scale(1 / 1.2), run_time=0.28)

        self.at("inside the body")
        cond_lab = T("under these conditions", size=26, color=GOLD, weight=BOLD).move_to([3.42, 2.52, 0])
        self.play(FadeIn(cond_lab), run_time=0.5)
        self.finish()


class S12GradUnlocked(SpokenScene):
    """Isolated preparations helped uncover nitric oxide signaling, salt transport in kidneys,
    and chemical transmission from nerves."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        bath = make_organ_bath(center=[-2.6, -0.25, 0], width=3.1, height=3.85, strip_scale=0.92,
                               with_mount=True, with_thermo=True, seed=7)
        self.add(badge, bath, tag)
        attach_bath_updaters(bath)

        side_c = np.array([3.1, -0.05, 0])

        self.at("nitric oxide")
        # Schematic vessel wall ring that relaxes outward
        ring = Circle(radius=1.05, stroke_color=RED, stroke_width=14.0, fill_opacity=0).move_to(side_c)
        inner_glow = Circle(radius=0.82, stroke_color=TEAL, stroke_width=3.0, fill_opacity=0).move_to(side_c)
        no_lab = T("nitric oxide signaling", size=28, color=TEXT, weight=BOLD).next_to(ring, DOWN, buff=0.55)
        self.play(FadeIn(ring), FadeIn(inner_glow), FadeIn(no_lab), run_time=0.45)
        self.play(ring.animate.scale(1.22), inner_glow.animate.scale(1.22), run_time=0.95)

        self.at("salt transport")
        # Kidney tubule held between two glass pipettes
        tubule = RoundedRectangle(corner_radius=0.22, width=2.4, height=0.85, stroke_color=TEAL, stroke_width=3.5, fill_color=BATH_BLUE, fill_opacity=0.20).move_to(side_c)
        pip_l = Polygon(
            side_c + LEFT * 2.1 + UP * 0.22, side_c + LEFT * 2.1 + DOWN * 0.22,
            side_c + LEFT * 1.15 + DOWN * 0.14, side_c + LEFT * 1.15 + UP * 0.14,
            stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.6,
        )
        pip_r = Polygon(
            side_c + RIGHT * 2.1 + UP * 0.22, side_c + RIGHT * 2.1 + DOWN * 0.22,
            side_c + RIGHT * 1.15 + DOWN * 0.14, side_c + RIGHT * 1.15 + UP * 0.14,
            stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.6,
        )
        salt_arr = Arrow(side_c + DOWN * 0.15, side_c + UP * 0.85, buff=0, color=NUTRIENT_YELLOW, stroke_width=5.0)
        salt_lab = T("salt transport", size=28, color=NUTRIENT_YELLOW, weight=BOLD).next_to(tubule, DOWN, buff=0.55)
        self.play(FadeOut(VGroup(ring, inner_glow, no_lab)), FadeIn(VGroup(tubule, pip_l, pip_r, salt_lab)), GrowArrow(salt_arr), run_time=0.5)

        self.at("chemical transmission")
        # Nerve ending releasing dots toward a schematic muscle strip
        nerve_end = RoundedRectangle(corner_radius=0.26, width=0.95, height=0.62, stroke_color=OTHER_GRAY, stroke_width=3.0, fill_color=OTHER_GRAY, fill_opacity=0.35).move_to(side_c + UP * 0.95)
        axon = Line(side_c + UP * 1.26, side_c + UP * 1.95, color=OTHER_GRAY, stroke_width=4.5)
        m_strip = RoundedRectangle(corner_radius=0.14, width=2.3, height=0.58, stroke_color=TEAL, stroke_width=3.5, fill_color=TEAL, fill_opacity=0.28).move_to(side_c + DOWN * 0.72)
        tx_dots = VGroup(*[Dot(radius=0.075, color=CHEM_ORANGE).move_to(nerve_end.get_bottom() + RIGHT * (k * 0.22 - 0.22)) for k in range(3)])
        tx_lab = T("chemical transmission", size=28, color=CHEM_ORANGE, weight=BOLD).next_to(m_strip, DOWN, buff=0.45)
        self.play(FadeOut(VGroup(tubule, pip_l, pip_r, salt_arr, salt_lab)), FadeIn(VGroup(axon, nerve_end, m_strip, tx_dots, tx_lab)), run_time=0.45)
        self.play(*[d.animate.shift(DOWN * 1.05) for d in tx_dots], run_time=0.85)
        self.finish()


class S13Close(SpokenScene):
    """Keep tissue alive outside the body, and you can test one signal at a time."""

    def construct(self):
        tag = scope_tag("schematic")
        ft = ValueTracker(0.74)
        fc = ValueTracker(0.74)
        b_test, b_ctrl = _two_baths_group(ft, fc, center_x=3.15, y=-0.15, show_ctrl_label=True)
        org_dots, org_tgts = make_drop_stream(
            np.array([b_test.center_pt[0], b_test.fluid_top_y + 0.5, 0]),
            b_test.strip.body.get_center()[1], color=CHEM_ORANGE, n=5, seed=41, spread_x=0.5,
        )
        for d, p in zip(org_dots, org_tgts):
            d.move_to(p)

        rungs_empty = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs_empty, here=3, x=-5.65, y_bottom=-2.45, spacing=1.35,
                        text_w=4.9, hex_h=0.68, level_size=22, title_size=26, note_size=22)

        self.add(b_test, b_ctrl, org_dots, lad, tag)
        attach_bath_updaters(b_test)
        attach_bath_updaters(b_ctrl)

        self.at("keep")
        self.play(FadeIn(lad.fill(0, "Test one living part")), run_time=0.45)

        self.at("alive")
        self.play(FadeIn(lad.fill(1, "Set the test conditions")), run_time=0.45)

        self.at("body")
        self.play(FadeIn(lad.fill(2, "Compare changes in force")), run_time=0.45)

        self.at("you")
        self.play(FadeIn(lad.fill(3, "Check health and limits")), run_time=0.5)
        self.finish()


class S14End(EndCard):
    LINE = "Keep tissue alive outside the body, and you can test one signal at a time."
