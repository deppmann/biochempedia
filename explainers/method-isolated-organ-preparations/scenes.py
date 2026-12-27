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
#   s02_g7_isolate:    GRAY streams slide off-screen left/right while TEAL strip pulses faintly; glass BLUE bath encloses strip; poised ORANGE dropper fades in.
#   s03_hs_bath:       Hex hops Grade 7->High school; bubbles rise, dissolved O2 & YELLOW nutrient squares drift; thermometer settles to steady mark.
#   s04_hs_force:      Fixed anchor & force sensor attach with live needle/bar; steady tension arrows; ORANGE dots drop in and diffuse.
#   s06_col_readout:   Hex hops High school->College; realistic noisy 0-1-2 force trace sweeps baseline->addition->rise=1 synced to sensor & arrows; clears to 2 light matched baths + coincident noisy baselines.
#   s07_col_predict:   Equal BLUE carrier fluid enters both bubbling baths (ORANGE dots in test bath only); both realistic noisy traces rise together from 1 to 2; question appears.
#   s08_pause:         PredictPause (3.0 s) holds exact final frame of s07_col_predict with thin bottom countdown progress bar.
#   s09_col_compare:   'No.' badge immediately; PURPLE then TEAL traces pulse; side-by-side 'equal rises = 1' brackets; synchronized BLUE fluid wave in both baths labeled 'shared cause: added fluid?'.
#   s10_grad_check:    Hex hops College->Graduate; axis break '//' on 0-1-2 plot; GREEN signal enters both baths & both noisy traces rise ('still responding'); replaces with 'possible failed check' flat line on 1 bath.
#   s11_grad_limits:   Plot retires; centered bubbling bath with disconnected blood vessel (left) and GRAY nerve ending (right) outside clear dashed gaps; both gently dim.
#   s12_grad_unlocked: Two compact baths hold rabbit aortic rings (intact cyan rim vs removed); realistic noisy unnumbered force plot drops below baseline for intact only, radial rim arrows & 'NO' label.
#   s13_close:         Two bubbling matched baths on right (ORANGE dots in one) as full HopLadder expands on left; lower rungs reveal on keep/alive, upper on test/signal.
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


CYAN_LINING = "#4DF3FF"
PALE_RED = "#E87A7A"


def _realistic_force_fn(seed=101, base=1.0, peak=2.0, t_add=3.0, lag=0.45, rise_dur=1.55,
                        drift=0.055, mode="rise", n=360, jitter_amp=0.028, ylim=(0.05, 2.36)):
    """Deterministic realistic force trace with jitter, spontaneous twitches, drift, lag, and slight shoulder."""
    rng = np.random.default_rng(seed)
    xs = np.linspace(0.0, 10.0, n)
    ys = np.zeros_like(xs)

    if mode == "rise":
        for i, x in enumerate(xs):
            if x <= t_add:
                u = x / max(t_add, 0.1)
                ys[i] = base - drift * (1.0 - u)
            elif x <= t_add + lag:
                ys[i] = base
            elif x <= t_add + lag + rise_dur:
                u = (x - (t_add + lag)) / rise_dur
                # Raised cosine + slight shoulder around u=0.55
                smooth_u = 0.5 * (1.0 - np.cos(PI * u))
                shoulder = -0.055 * np.exp(-((u - 0.55) / 0.14) ** 2)
                ys[i] = base + (peak - base) * np.clip(smooth_u + shoulder, 0.0, 1.08)
            else:
                ys[i] = peak + 0.03 * np.sin(2.1 * (x - (t_add + lag + rise_dur)))
    elif mode == "flat":
        ys[:] = base - 0.02 + 0.02 * np.sin(0.9 * xs) + 0.015 * np.sin(2.3 * xs)
    elif mode == "relax":
        for i, x in enumerate(xs):
            if x <= t_add:
                ys[i] = base - 0.015 * (1.0 - x / max(t_add, 0.1))
            elif x <= t_add + lag:
                ys[i] = base
            elif x <= t_add + lag + rise_dur:
                u = (x - (t_add + lag)) / rise_dur
                smooth_u = 0.5 * (1.0 - np.cos(PI * u))
                shoulder = 0.035 * np.exp(-((u - 0.45) / 0.16) ** 2)
                ys[i] = base + (peak - base) * np.clip(smooth_u + shoulder, 0.0, 1.05)
            else:
                ys[i] = peak + 0.012 * np.sin(1.7 * (x - (t_add + lag + rise_dur)))

    # Add fine high-frequency jitter
    ys += rng.normal(0.0, jitter_amp, size=n)

    # Add small spontaneous upward twitches (sharp rise, slower decay)
    twitch_times = rng.uniform(0.35, 9.6, size=8)
    twitch_amps = rng.uniform(0.05, 0.095, size=8) * (0.45 if mode == "relax" else 1.0)
    for tc, amp in zip(twitch_times, twitch_amps):
        dt = xs - tc
        mask = dt >= 0
        ys[mask] += amp * (dt[mask] / 0.10) * np.exp(1.0 - dt[mask] / 0.10) * (dt[mask] < 0.7)

    # Pin baseline exactly right before addition for clean visual alignment
    if mode in ("rise", "relax"):
        idx_add = int(np.argmin(np.abs(xs - t_add)))
        ys[idx_add] = base
    ys = np.clip(ys, ylim[0], ylim[1])

    def fn(x):
        return float(np.interp(x, xs, ys))

    return fn


def make_relative_plot(box=(0.45, 6.20, -1.75, 1.55), ylabel="force (relative)", xlabel="time",
                       yticks=((0, "0"), (1, "1"), (2, "2")), xr=(0, 10), yr=(0, 2.4),
                       grid=True, axis_break=False):
    """Bold phone-readable schematic plot with headroom above 2 up to 2.4."""
    P = Plot(
        box=box, xr=xr, yr=yr,
        xticks=(), yticks=yticks, xlabel=xlabel, ylabel=ylabel,
        color=TEXT, size=24, label_size=24, stroke=3.5,
    )
    # Wrap 'force (relative)' cleanly over the y-axis so it stays clear of 'addition'/'health check' and the key
    if P.ylabel is not None:
        P.remove(P.ylabel)
        yl_txt = "force\n(relative)" if ylabel == "force (relative)" else ylabel
        P.ylabel = T(yl_txt, 22, TEXT, line_spacing=0.82).next_to([P.x0, P.y1, 0], UP, buff=0.14)
        P.ylabel.align_to([P.x0 - 0.55, 0, 0], LEFT)
        P.add(P.ylabel)
    # Push y-tick labels slightly left for extra breathing room from live dot at x=0
    for tl in P.tick_labels:
        tl.shift(LEFT * 0.08)
    # Add unnumbered x tick marks
    x_ticks = VGroup(*[
        Line(P.pt(v, yr[0]), P.pt(v, yr[0]) + DOWN * 0.10, color=TEXT, stroke_width=2.8)
        for v in (1.5, 3.0, 4.5, 6.0, 7.5, 9.0)
    ])
    P.add(x_ticks)
    if grid:
        grid_vals = [v for v, _ in yticks if v > yr[0]] if yticks else [0.25, 0.5, 0.75]
        grid_lines = VGroup(*[
            Line(P.pt(xr[0], gv), P.pt(xr[1], gv), color=GREY, stroke_width=1.4, stroke_opacity=0.28)
            for gv in grid_vals
        ])
        grid_lines.layout_ok = True
        P.add_to_back(grid_lines)
    if axis_break:
        bx = P.pt(0.65, yr[0])[0]
        by = P.pt(0.65, yr[0])[1]
        bg_mask = Rectangle(width=0.24, height=0.22, stroke_width=0, fill_color=BG, fill_opacity=1.0).move_to([bx, by, 0])
        s1 = Line([bx - 0.10, by - 0.16, 0], [bx + 0.02, by + 0.16, 0], color=TEXT, stroke_width=3.2)
        s2 = Line([bx + 0.02, by - 0.16, 0], [bx + 0.14, by + 0.16, 0], color=TEXT, stroke_width=3.2)
        brk = VGroup(bg_mask, s1, s2)
        brk.layout_ok = True
        P.add(brk)
    return P


def make_mini_light_bath(center=ORIGIN, width=2.05, height=3.0, strip_scale=0.80,
                         force_tracker=None, seed=7, border_color=TEXT, label_text=None):
    """Lightweight matched miniature BLUE bath (no nutrient squares or oxygen bubbles)."""
    b = make_organ_bath(
        center=center, width=width, height=height, strip_scale=strip_scale,
        with_mount=True, with_thermo=True, force_tracker=force_tracker,
        seed=seed, border_color=border_color, label_text=label_text,
    )
    b.bubbles.set_opacity(0)
    b.o2_dots.set_opacity(0)
    b.nutrients.set_opacity(0)
    b.inlet.set_stroke(opacity=0.35)
    return b


def make_ring_bath(center=ORIGIN, width=2.55, height=2.25, intact=True, border_color=TEXT,
                   label_text=None, seed=7):
    """Compact bubbling BLUE bath holding a schematic cross-section of a rabbit aortic ring."""
    c = np.array(center, dtype=float)
    hw, hh = width / 2, height / 2
    rng = np.random.default_rng(seed)

    glass = VMobject(stroke_color=border_color, stroke_width=3.2, fill_opacity=0)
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
        color=BATH_BLUE, stroke_width=2.5, stroke_opacity=0.85,
    )
    inlet_x = c[0] - hw * 0.72
    inlet = VMobject(stroke_color=TEXT, stroke_width=2.0)
    inlet.set_points_as_corners([
        np.array([inlet_x - 0.16, fluid_top_y + 0.22, 0]),
        np.array([inlet_x, fluid_top_y + 0.22, 0]),
        np.array([inlet_x, fluid_bot_y + 0.18, 0]),
    ])

    bubbles = VGroup()
    bubble_data = []
    for _ in range(5):
        r = float(rng.uniform(0.045, 0.075))
        b = Circle(radius=r, stroke_color=WHITE, stroke_width=1.6, fill_opacity=0)
        bx = inlet_x + float(rng.uniform(-0.10, 0.12))
        by = float(rng.uniform(fluid_bot_y + 0.25, fluid_top_y - 0.10))
        b.move_to([bx, by, 0])
        bubbles.add(b)
        bubble_data.append((bx, float(rng.uniform(0.45, 0.85)), float(rng.uniform(0, TAU))))

    # Aortic ring cross-section
    ring_c = np.array([c[0] + 0.10, (fluid_top_y + fluid_bot_y) / 2 - 0.02, 0])
    outer_r = 0.62
    inner_r = 0.36
    wall = Annulus(inner_radius=inner_r, outer_radius=outer_r,
                   fill_color=TEAL, fill_opacity=0.55, stroke_color=TEAL, stroke_width=2.5).move_to(ring_c)
    rim = None
    if intact:
        rim = Circle(radius=inner_r + 0.015, stroke_color=CYAN_LINING, stroke_width=5.5, fill_opacity=0).move_to(ring_c)
    else:
        rim = DashedVMobject(
            Circle(radius=inner_r + 0.015, stroke_color=GREY, stroke_width=2.2, fill_opacity=0).move_to(ring_c),
            num_dashes=10, dashed_ratio=0.35,
        )

    g = VGroup(fluid, surface, inlet, bubbles, wall, rim, glass)
    g.fluid = fluid
    g.surface = surface
    g.inlet = inlet
    g.bubbles = bubbles
    g.bubble_data = bubble_data
    g.wall = wall
    g.rim = rim
    g.ring_c = ring_c
    g.inner_r = inner_r
    g.outer_r = outer_r
    g.glass = glass
    g.fluid_top_y = fluid_top_y
    g.fluid_bot_y = fluid_bot_y
    g.center_pt = c

    if label_text:
        lt = T(label_text, size=22, color=CYAN_LINING if intact else CTRL_PURPLE, weight=BOLD)
        lt.next_to(glass, DOWN, buff=0.12)
        g.name_label = lt
        g.add(lt)

    def _upd_ring_bubbles(mob, dt):
        y0 = fluid.get_bottom()[1] + 0.14
        y1 = fluid.get_top()[1] - 0.12
        for i, b in enumerate(mob):
            bx0, spd, ph = bubble_data[i]
            ny = b.get_y() + spd * dt
            if ny > y1 + 0.04:
                ny = y0 + 0.04
            b.move_to([inlet.get_right()[0] + 0.03 * np.sin(3.5 * ny + ph), ny, 0])

    bubbles.add_updater(_upd_ring_bubbles)
    return g


def make_compare_key_above(pos=(4.75, 2.22, 0)):
    """Phone-readable key above plot for 'chemical + fluid' and 'fluid alone (control)'."""
    l1 = Line(ORIGIN, RIGHT * 0.45, color=TEAL, stroke_width=5.5)
    t1 = T("chemical + fluid", size=22, color=TEAL, weight=BOLD)
    r1 = VGroup(l1, t1).arrange(RIGHT, buff=0.12)

    l2 = DashedLine(ORIGIN, RIGHT * 0.45, color=CTRL_PURPLE, stroke_width=5.5, dash_length=0.10)
    t2 = T("fluid alone (control)", size=22, color=CTRL_PURPLE, weight=BOLD)
    r2 = VGroup(l2, t2).arrange(RIGHT, buff=0.12)

    g = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.07).move_to(pos)
    return g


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
    """They use isolated organ and muscle preparations. Scientists keep a living part
    outside the body so they can choose what to change around it."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        strip = make_muscle_strip(center=[0, -0.45, 0], width=1.45, height=2.5, color=TEAL, seed=3)

        # Carry GRAY signal streams from outside (nerves & blood-borne signals)
        gray_left = VGroup(*[
            Dot(radius=0.09, color=OTHER_GRAY, fill_opacity=0.9).move_to(np.array([-r, y, 0]))
            for r in (1.55, 2.55, 3.65)
            for y in (-0.85, 0.55)
        ])
        gray_right = VGroup(*[
            Dot(radius=0.09, color=OTHER_GRAY, fill_opacity=0.9).move_to(np.array([r, y, 0]))
            for r in (1.55, 2.55, 3.65)
            for y in (-0.85, 0.55)
        ])
        self.add(badge, strip, gray_left, gray_right, tag)

        # Faint inner pulse showing the living tissue stays alive
        t_alive = [0.0]

        def inner_pulse(mob, dt):
            t_alive[0] += dt
            mob.set_stroke(opacity=0.40 + 0.35 * np.sin(4.2 * t_alive[0]))

        strip.fibers.add_updater(inner_pulse)

        self.at("isolated organ")
        iso_lab = T("isolated living tissue", size=28, color=TEAL, weight=BOLD).next_to(strip, DOWN, buff=0.35)
        self.play(
            gray_left.animate.shift(LEFT * 5.2).set_opacity(0),
            gray_right.animate.shift(RIGHT * 5.2).set_opacity(0),
            FadeIn(iso_lab),
            run_time=1.35,
            rate_func=smooth,
        )
        self.remove(gray_left, gray_right)

        self.at("outside the body")
        # Clear glass vessel of BLUE fluid smoothly encloses the TEAL strip in the same central position
        hw, hh = 1.75, 2.05
        vc = np.array([0, -0.15, 0])
        glass = VMobject(stroke_color=TEXT, stroke_width=3.6, fill_opacity=0)
        glass.set_points_as_corners([
            vc + np.array([-hw, hh, 0]),
            vc + np.array([-hw, -hh, 0]),
            vc + np.array([hw, -hh, 0]),
            vc + np.array([hw, hh, 0]),
        ])
        fluid_h = 3.45
        fluid = Rectangle(
            width=hw * 2 - 0.08, height=fluid_h,
            stroke_width=0, fill_color=BATH_BLUE, fill_opacity=0.22,
        ).move_to(vc + DOWN * (hh - fluid_h / 2 - 0.03))
        fluid_top_y = fluid.get_top()[1]
        surface = Line(
            [vc[0] - hw + 0.04, fluid_top_y, 0],
            [vc[0] + hw - 0.04, fluid_top_y, 0],
            color=BATH_BLUE, stroke_width=2.8, stroke_opacity=0.85,
        )
        vessel_lab = T("isolated tissue & bath", size=26, color=TEXT, weight=BOLD).next_to(glass, DOWN, buff=0.22)
        # Strip is fully submerged; only a thin thread from its upper end crosses the surface
        thread = Line(strip.body.get_top(), [0, vc[1] + hh + 0.4, 0], color=TEXT, stroke_width=2.5)
        self.play(
            FadeOut(iso_lab),
            FadeIn(fluid), FadeIn(surface), Create(glass), Create(thread),
            FadeIn(vessel_lab),
            run_time=0.9,
        )

        self.at("choose what to change")
        dropper = make_dropper([0.85, fluid_top_y + 0.48, 0], color=CHEM_ORANGE, scale=1.0)
        drop_lab = T("one chosen change", size=26, color=CHEM_ORANGE, weight=BOLD).next_to(dropper, RIGHT, buff=0.26)
        self.play(FadeIn(dropper, shift=DOWN * 0.2), FadeIn(drop_lab), run_time=0.65)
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


class S06ColReadout(SpokenScene):
    """Here is a made-up force recording. At rest the line jitters near one: the baseline.
    A chemical goes in, and the line climbs to about two, a rise of one unit.
    Now run two matched baths; the control gets no chemical."""

    def construct(self):
        badge = level_badge(1)  # starts High school, hops to College
        tag = scope_tag("schematic example")
        ft = ValueTracker(0.32)
        bath = make_organ_bath(center=[-3.65, -0.35, 0], width=2.75, height=3.65, strip_scale=0.88,
                               with_mount=True, with_thermo=True, force_tracker=ft, seed=7)
        P = make_relative_plot(box=(0.45, 6.20, -1.75, 1.65))
        self.add(badge, bath, tag)
        attach_bath_updaters(bath)

        hop_badge(self, badge, 2, run_time=0.55)
        self.play(Create(P), run_time=0.55)

        ex_fn = _realistic_force_fn(seed=101, base=1.0, peak=2.0, t_add=3.0, lag=0.45, rise_dur=1.55, drift=0.055)
        t_ex = ValueTracker(0.0)
        ex_curve = P.live_curve(ex_fn, t_ex, color=TEAL, width=5.5)
        ex_dot = P.dot(lambda: t_ex.get_value(), lambda: ex_fn(t_ex.get_value()), color=WHITE, ring=TEAL, radius=0.09)
        self.add(ex_curve, ex_dot)

        self.at("jitters near one")
        base_line = DashedLine(P.pt(0, 1.0), P.pt(3.15, 1.0), color=GREY, stroke_width=2.6, dash_length=0.12)
        base_lab = T("baseline", size=22, color=GREY).next_to(P.pt(0.25, 1.0), DOWN, buff=0.30).align_to(P.pt(0.25, 1.0), LEFT)
        self.play(
            t_ex.animate.set_value(3.0),
            Create(base_line),
            FadeIn(base_lab),
            run_time=1.8,
            rate_func=linear,
        )

        self.at("goes in")
        add_mark = P.vline(3.0, label="addition", color=WHITE, size=22, dashed=True)
        add_mark[1].shift(UP * 0.24)
        # Small dropper tick at top of event mark
        drop_tick = Polygon(
            P.pt(3.0, 2.38),
            P.pt(3.0, 2.38) + np.array([-0.08, 0.16, 0]),
            P.pt(3.0, 2.38) + np.array([0.08, 0.16, 0]),
            stroke_color=CHEM_ORANGE, stroke_width=2.0, fill_color=CHEM_ORANGE, fill_opacity=0.9,
        )
        self.play(Create(add_mark), FadeIn(drop_tick), run_time=0.35)

        def sync_ft(mob):
            v = ex_fn(t_ex.get_value())
            ft.set_value(float(np.clip(0.12 + 0.34 * v, 0.12, 0.94)))

        ex_curve.add_updater(sync_ft)
        self.play(t_ex.animate.set_value(9.4), run_time=2.1, rate_func=linear)
        ex_curve.remove_updater(sync_ft)

        peak_line = DashedLine(P.pt(5.2, 2.0), P.pt(9.6, 2.0), color=GREY, stroke_width=2.6, dash_length=0.12)
        peak_lab = T("peak", size=22, color=GREY).next_to(P.pt(9.5, 2.0), UP, buff=0.28).align_to(P.pt(9.5, 2.0), RIGHT)
        self.play(Create(peak_line), FadeIn(peak_lab), run_time=0.35)

        self.at("a rise of one")
        base_ext = DashedLine(P.pt(3.15, 1.0), P.pt(9.6, 1.0), color=GREY, stroke_width=2.4, dash_length=0.12)
        bx = P.pt(7.8, 1.0)[0]
        y1 = P.pt(7.8, 1.0)[1]
        y2 = P.pt(7.8, 2.0)[1]
        rise_arr = DoubleArrow([bx, y1, 0], [bx, y2, 0], buff=0, color=GOLD, stroke_width=4.5, max_tip_length_to_length_ratio=0.18)
        rise_lab = T("rise = 1", size=24, color=GOLD, weight=BOLD).next_to(rise_arr, RIGHT, buff=0.14)
        self.play(Create(base_ext), GrowFromCenter(rise_arr), FadeIn(rise_lab), run_time=0.55)

        self.at("now run two")
        # Clear example trace & replace left bath with two light matched mini baths (no bubbles/nutrients)
        for sub in (bath.bubbles, bath.o2_dots, bath.nutrients, bath.arrows, bath.sensor[2]):
            sub.clear_updaters()
        self.play(
            FadeOut(VGroup(ex_curve, ex_dot, base_line, base_ext, base_lab, add_mark, drop_tick, peak_line, peak_lab, rise_arr, rise_lab)),
            FadeOut(bath),
            run_time=0.45,
        )

        ft_p = ValueTracker(0.35)
        fc_p = ValueTracker(0.35)
        b_test = make_mini_light_bath(center=[-4.80, -0.38, 0], width=2.05, height=3.0, strip_scale=0.80,
                                      force_tracker=ft_p, seed=7, border_color=TEXT, label_text="test bath")
        b_ctrl = make_mini_light_bath(center=[-1.80, -0.38, 0], width=2.05, height=3.0, strip_scale=0.80,
                                      force_tracker=fc_p, seed=19, border_color=CTRL_PURPLE, label_text="control")
        self.play(FadeIn(b_test), FadeIn(b_ctrl), run_time=0.55)

        base_fn_t = _realistic_force_fn(seed=201, base=1.0, peak=1.0, t_add=10.0, mode="flat", jitter_amp=0.024)
        base_fn_c = _realistic_force_fn(seed=201, base=1.0, peak=1.0, t_add=10.0, mode="flat", jitter_amp=0.024)
        t_cmp = ValueTracker(0.0)
        c_teal = P.live_curve(base_fn_t, t_cmp, color=TEAL, width=5.5)
        c_purp = _live_dashed_curve(P, base_fn_c, t_cmp, color=CTRL_PURPLE, width=4.8)
        self.add(c_teal, c_purp)
        self.play(t_cmp.animate.set_value(3.0), run_time=1.35, rate_func=linear)
        self.finish()


class S07ColPredict(SpokenScene):
    """Add the chemical mixed in fluid to one bath, and the same fluid alone to the control.
    Suppose both muscles begin to pull harder, by the same amount. Can we credit the increase to the chemical?"""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic example")
        ft = ValueTracker(0.35)
        fc = ValueTracker(0.35)
        b_test, b_ctrl = _two_baths_group(ft, fc, center_x=-3.25, y=-0.38, show_ctrl_label=True)
        P = make_relative_plot(box=(0.45, 6.20, -1.75, 1.55))
        key = make_compare_key_above(pos=(4.75, 2.22, 0))
        self.add(badge, b_test, b_ctrl, P, key, tag)
        attach_bath_updaters(b_test)
        attach_bath_updaters(b_ctrl)

        fn = _realistic_force_fn(seed=303, base=1.0, peak=2.0, t_add=3.0, lag=0.45, rise_dur=1.55, drift=0.05)
        t_val = ValueTracker(0.0)
        c_teal = P.live_curve(fn, t_val, color=TEAL, width=6.2)
        c_purp = _live_dashed_curve(P, fn, t_val, color=CTRL_PURPLE, width=4.8)
        self.add(c_teal, c_purp)
        self.play(t_val.animate.set_value(2.98), run_time=0.6, rate_func=linear)

        self.at("mixed in fluid")
        # Angled droppers poised above the right side of each bath (clear of sensor boxes & rods)
        def _bath_dropper(bath, color):
            tip = np.array([bath.center_pt[0] + 0.60, bath.fluid_top_y + 0.28, 0.0])
            dr = make_dropper(tip, color=color, scale=0.46)
            dr.rotate(-0.58, about_point=tip)
            return dr, tip

        drop_t, tip_t = _bath_dropper(b_test, CHEM_ORANGE)
        drop_c, tip_c = _bath_dropper(b_ctrl, BATH_BLUE)

        # Equal BLUE carrier fluid drops emerge from dropper tips; ORANGE dots in test bath ONLY
        d_blue_t, tgt_bt = make_drop_stream(
            tip_t, b_test.strip.body.get_center()[1], color=BATH_BLUE, n=5, seed=21, spread_x=0.45,
        )
        d_org_t, tgt_ot = make_drop_stream(
            tip_t, b_test.strip.body.get_center()[1], color=CHEM_ORANGE, n=6, seed=22, spread_x=0.45,
        )
        d_blue_c, tgt_bc = make_drop_stream(
            tip_c, b_ctrl.strip.body.get_center()[1], color=BATH_BLUE, n=5, seed=23, spread_x=0.45,
        )
        # Keep every dot below its dropper tip so none spawn inside/above the dropper
        for grp, tip in ((d_blue_t, tip_t), (d_org_t, tip_t), (d_blue_c, tip_c)):
            for i, d in enumerate(grp):
                d.move_to(tip + DOWN * (0.04 + i * 0.025))
        # Shift targets slightly left into the bath interior so drops diffuse past the strip
        tgt_bt = [np.array([p[0] - 0.35, p[1], 0.0]) for p in tgt_bt]
        tgt_ot = [np.array([p[0] - 0.35, p[1], 0.0]) for p in tgt_ot]
        tgt_bc = [np.array([p[0] - 0.35, p[1], 0.0]) for p in tgt_bc]

        add_mark = P.vline(3.0, label="addition", color=WHITE, size=22, dashed=True)
        self.play(FadeIn(drop_t, shift=DOWN * 0.12), FadeIn(drop_c, shift=DOWN * 0.12), run_time=0.3)
        self.play(
            Create(add_mark),
            *[d.animate.move_to(p) for d, p in zip(d_blue_t, tgt_bt)],
            *[d.animate.move_to(p) for d, p in zip(d_org_t, tgt_ot)],
            *[d.animate.move_to(p) for d, p in zip(d_blue_c, tgt_bc)],
            run_time=1.35,
        )
        self.play(FadeOut(drop_t, shift=UP * 0.12), FadeOut(drop_c, shift=UP * 0.12), run_time=0.3)

        self.at("both muscles begin")
        def sync_both(mob):
            v = float(np.clip(0.12 + 0.34 * fn(t_val.get_value()), 0.12, 0.94))
            ft.set_value(v)
            fc.set_value(v)

        c_teal.add_updater(sync_both)
        self.play(t_val.animate.set_value(9.5), run_time=2.3, rate_func=linear)
        c_teal.remove_updater(sync_both)

        self.at("can we credit")
        q = T("Can we credit the chemical?", size=30, color=GOLD, weight=BOLD).move_to([3.32, 2.92, 0])
        self.play(FadeIn(q), run_time=0.5)
        self.finish()


class S08Pause(SpokenScene):
    """Silent 3.0 s predict pause holding the exact final frame of s07_col_predict with a bottom progress bar."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic example")
        ft = ValueTracker(0.80)
        fc = ValueTracker(0.80)
        b_test, b_ctrl = _two_baths_group(ft, fc, center_x=-3.25, y=-0.38, show_ctrl_label=True)
        d_org_t, tgt_ot = make_drop_stream(
            np.array([b_test.center_pt[0] + 0.25, b_test.fluid_top_y + 0.55, 0]),
            b_test.strip.body.get_center()[1], color=CHEM_ORANGE, n=6, seed=22, spread_x=0.52,
        )
        for d, p in zip(d_org_t, tgt_ot):
            d.move_to(p)

        P = make_relative_plot(box=(0.45, 6.20, -1.75, 1.55))
        fn = _realistic_force_fn(seed=303, base=1.0, peak=2.0, t_add=3.0, lag=0.45, rise_dur=1.55, drift=0.05)
        c_teal = P.curve(fn, x0=0, x1=9.5, color=TEAL, width=6.2)
        c_purp = _dashed_curve(P, fn, x0=0, x1=9.5, color=CTRL_PURPLE, width=4.8)
        add_mark = P.vline(3.0, label="addition", color=WHITE, size=22, dashed=True)
        key = make_compare_key_above(pos=(4.75, 2.22, 0))
        q = T("Can we credit the chemical?", size=30, color=GOLD, weight=BOLD).move_to([3.32, 2.92, 0])

        # Quiet thin horizontal countdown progress bar along the bottom edge
        bar_bg = Rectangle(width=12.4, height=0.09, stroke_width=0, fill_color=GREY, fill_opacity=0.30).move_to([0, -3.72, 0])
        pr = ValueTracker(1.0)
        bar_fill = always_redraw(lambda: Rectangle(
            width=max(0.01, 12.4 * pr.get_value()), height=0.09, stroke_width=0, fill_color=GOLD, fill_opacity=0.85,
        ).align_to(bar_bg, LEFT).set_y(bar_bg.get_y()))

        self.add(badge, b_test, b_ctrl, d_org_t, P, add_mark, c_teal, c_purp, key, q, tag, bar_bg, bar_fill)
        attach_bath_updaters(b_test)
        attach_bath_updaters(b_ctrl)
        self.play(pr.animate(run_time=3.0, rate_func=linear).set_value(0.0))
        self.finish()


class S09ColCompare(SpokenScene):
    """No. The control climbed from one to two without any chemical, equal rises of one unit.
    So this test found no extra pull. A shared cause, like the added fluid itself, could explain both."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic example")
        ft = ValueTracker(0.80)
        fc = ValueTracker(0.80)
        b_test, b_ctrl = _two_baths_group(ft, fc, center_x=-3.25, y=-0.38, show_ctrl_label=True)
        P = make_relative_plot(box=(0.45, 6.20, -1.75, 1.55))
        fn = _realistic_force_fn(seed=303, base=1.0, peak=2.0, t_add=3.0, lag=0.45, rise_dur=1.55, drift=0.05)
        c_teal = P.curve(fn, x0=0, x1=9.5, color=TEAL, width=6.2)
        c_purp = _dashed_curve(P, fn, x0=0, x1=9.5, color=CTRL_PURPLE, width=4.8)
        add_mark = P.vline(3.0, label="addition", color=WHITE, size=22, dashed=True)
        key = make_compare_key_above(pos=(4.75, 2.22, 0))
        self.add(badge, b_test, b_ctrl, P, add_mark, c_teal, c_purp, key, tag)
        attach_bath_updaters(b_test)
        attach_bath_updaters(b_ctrl)

        # On the very first word ("No." — transcribed as "Now," in words.json), show crisp 'No.' badge
        no_badge = boxed_label("No.", color=GOLD, size=34, pad=0.18).move_to([3.32, 2.92, 0])
        self.play(FadeIn(no_badge, scale=0.9), run_time=0.3)

        self.at("the control climbed")
        base_line = DashedLine(P.pt(0, 1.0), P.pt(9.6, 1.0), color=GREY, stroke_width=2.4, dash_length=0.12)
        peak_line = DashedLine(P.pt(0, 2.0), P.pt(9.6, 2.0), color=GREY, stroke_width=2.4, dash_length=0.12)
        b_lbl = T("baseline", size=22, color=GREY).next_to(P.pt(0.25, 1.0), DOWN, buff=0.30).align_to(P.pt(0.25, 1.0), LEFT)
        p_lbl = T("plateau", size=22, color=GREY).next_to(P.pt(0.25, 2.0), UP, buff=0.22).align_to(P.pt(0.25, 2.0), LEFT)
        self.play(
            Create(base_line), Create(peak_line), FadeIn(b_lbl), FadeIn(p_lbl),
            c_purp.animate.set_stroke(width=9.5),
            b_ctrl.sensor[0].animate.set_stroke(color=CTRL_PURPLE, width=5.0),
            run_time=0.6,
        )
        self.play(
            c_purp.animate.set_stroke(width=4.8),
            b_ctrl.sensor[0].animate.set_stroke(color=TEXT, width=2.5),
            run_time=0.45,
        )

        self.at("equal rises")
        y_lo = P.pt(7.2, 1.0)[1]
        y_hi = P.pt(7.2, 2.0)[1]
        bx1 = P.pt(7.0, 1.0)[0]
        bx2 = P.pt(8.0, 1.0)[0]
        arr_teal = DoubleArrow([bx1, y_lo, 0], [bx1, y_hi, 0], buff=0, color=TEAL, stroke_width=4.8, max_tip_length_to_length_ratio=0.18)
        arr_purp = DoubleArrow([bx2, y_lo, 0], [bx2, y_hi, 0], buff=0, color=CTRL_PURPLE, stroke_width=4.8, max_tip_length_to_length_ratio=0.18)
        eq_lab = T("equal rises = 1", size=24, color=GOLD, weight=BOLD).move_to([(bx1 + bx2) / 2, y_hi + 0.56, 0])
        self.play(c_teal.animate.set_stroke(width=9.5), run_time=0.35)
        self.play(c_teal.animate.set_stroke(width=6.2), GrowFromCenter(arr_teal), GrowFromCenter(arr_purp), FadeIn(eq_lab), run_time=0.6)

        self.at("no extra pull")
        # Hold both matching brackets steady together

        self.at("a shared cause")
        shared_lab = T("shared cause: added fluid?", size=22, color=BATH_BLUE, weight=BOLD).move_to([-3.10, 2.15, 0])
        # Synchronized pulsing BLUE fluid wave entering both baths
        w_test = Rectangle(width=b_test.fluid.width, height=0.28, stroke_width=0, fill_color=BATH_BLUE, fill_opacity=0.65).move_to([b_test.fluid.get_center()[0], b_test.fluid_top_y - 0.14, 0])
        w_ctrl = Rectangle(width=b_ctrl.fluid.width, height=0.28, stroke_width=0, fill_color=BATH_BLUE, fill_opacity=0.65).move_to([b_ctrl.fluid.get_center()[0], b_ctrl.fluid_top_y - 0.14, 0])
        self.play(FadeIn(shared_lab), FadeIn(w_test), FadeIn(w_ctrl), run_time=0.35)
        self.play(
            w_test.animate.move_to([b_test.fluid.get_center()[0], b_test.fluid_bot_y + 0.25, 0]).set_opacity(0.08),
            w_ctrl.animate.move_to([b_ctrl.fluid.get_center()[0], b_ctrl.fluid_bot_y + 0.25, 0]).set_opacity(0.08),
            b_test.fluid.animate.set_fill(opacity=0.45),
            b_ctrl.fluid.animate.set_fill(opacity=0.45),
            run_time=1.05,
        )
        self.play(
            b_test.fluid.animate.set_fill(opacity=0.22),
            b_ctrl.fluid.animate.set_fill(opacity=0.22),
            run_time=0.45,
        )
        self.finish()


class S10GradCheck(SpokenScene):
    """Before trusting that result, check both muscles with a signal known to make them pull.
    Both force lines should rise, confirming they still respond. A flat line could mean the
    tissue or equipment has failed."""

    def construct(self):
        badge = level_badge(2)  # starts College, hops to Graduate
        tag = scope_tag("schematic example")
        ft = ValueTracker(0.35)
        fc = ValueTracker(0.35)
        b_test, b_ctrl = _two_baths_group(ft, fc, center_x=-3.25, y=-0.38, show_ctrl_label=True)
        P = make_relative_plot(box=(0.45, 6.20, -1.75, 1.55), axis_break=True)
        panel_title = T("health check", size=28, color=CHECK_GREEN, weight=BOLD).move_to([3.32, 2.55, 0])
        self.add(badge, b_test, b_ctrl, P, panel_title, tag)
        attach_bath_updaters(b_test)
        attach_bath_updaters(b_ctrl)

        fn = _realistic_force_fn(seed=404, base=1.0, peak=2.0, t_add=3.2, lag=0.42, rise_dur=1.45, drift=0.04)
        t_val = ValueTracker(0.0)
        c_teal = P.live_curve(fn, t_val, color=TEAL, width=6.2)
        c_purp = _live_dashed_curve(P, fn, t_val, color=CTRL_PURPLE, width=4.8)
        self.add(c_teal, c_purp)

        self.at("before trusting that")
        hop_badge(self, badge, 3, run_time=0.6)
        self.play(t_val.animate.set_value(3.15), run_time=0.7, rate_func=linear)

        def _bath_dropper(bath, color=CHECK_GREEN):
            tip = np.array([bath.center_pt[0] + 0.60, bath.fluid_top_y + 0.28, 0.0])
            dr = make_dropper(tip, color=color, scale=0.46)
            dr.rotate(-0.58, about_point=tip)
            return dr, tip

        def _dim_bath_anims(bath, factor=0.25):
            """Dim a bath cleanly without filling hollow shapes (glass, inlet, bubbles)
            and stopping always_redraw updaters on its sensor bar and tension arrows."""
            if bath.arrows is not None:
                bath.arrows.clear_updaters()
            if bath.sensor is not None and len(bath.sensor) >= 3:
                bath.sensor[2].clear_updaters()
            anims = []
            for m in bath.get_family():
                if not isinstance(m, VMobject) or not m.has_points():
                    continue
                so = m.get_stroke_opacity()
                fo = m.get_fill_opacity()
                if so > 0 and fo > 0:
                    anims.append(m.animate.set_stroke(opacity=so * factor).set_fill(opacity=fo * factor))
                elif so > 0:
                    anims.append(m.animate.set_stroke(opacity=so * factor))
                elif fo > 0:
                    anims.append(m.animate.set_fill(opacity=fo * factor))
            return anims

        self.at("signal known")
        drop_t, tip_t = _bath_dropper(b_test, CHECK_GREEN)
        drop_c, tip_c = _bath_dropper(b_ctrl, CHECK_GREEN)
        gt_dots, gt_tgts = make_drop_stream(
            tip_t, b_test.strip.body.get_center()[1], color=CHECK_GREEN, n=6, seed=31, spread_x=0.45,
        )
        gc_dots, gc_tgts = make_drop_stream(
            tip_c, b_ctrl.strip.body.get_center()[1], color=CHECK_GREEN, n=6, seed=32, spread_x=0.45,
        )
        for grp, tip in ((gt_dots, tip_t), (gc_dots, tip_c)):
            for i, d in enumerate(grp):
                d.move_to(tip + DOWN * (0.04 + i * 0.025))
        gt_tgts = [np.array([p[0] - 0.35, p[1], 0.0]) for p in gt_tgts]
        gc_tgts = [np.array([p[0] - 0.35, p[1], 0.0]) for p in gc_tgts]

        g_lab = T("known working signal", size=24, color=CHECK_GREEN, weight=BOLD).move_to([-3.25, -2.75, 0])
        g_mark = P.vline(3.2, label="health check", color=CHECK_GREEN, size=22, dashed=True)
        self.play(FadeIn(drop_t, shift=DOWN * 0.12), FadeIn(drop_c, shift=DOWN * 0.12), FadeIn(g_lab), run_time=0.25)
        self.play(
            Create(g_mark),
            *[d.animate.move_to(p) for d, p in zip(gt_dots, gt_tgts)],
            *[d.animate.move_to(p) for d, p in zip(gc_dots, gc_tgts)],
            run_time=1.0,
        )

        self.at("both force lines")
        def sync_both(mob):
            v = float(np.clip(0.12 + 0.34 * fn(t_val.get_value()), 0.12, 0.94))
            ft.set_value(v)
            fc.set_value(v)

        c_teal.add_updater(sync_both)
        resp_lab = T("still responding", size=24, color=CHECK_GREEN, weight=BOLD).move_to([4.55, 1.48, 0])
        self.play(
            FadeOut(drop_t, shift=UP * 0.12),
            FadeOut(drop_c, shift=UP * 0.12),
            t_val.animate.set_value(9.5),
            FadeIn(resp_lab),
            run_time=2.0,
            rate_func=linear,
        )
        c_teal.remove_updater(sync_both)

        self.at("flat line could mean")
        # Dim the control bath cleanly (preserving hollow shapes); replace plot with 'possible failed check'
        dim_anims = _dim_bath_anims(b_ctrl, factor=0.25)
        self.play(
            FadeOut(VGroup(c_teal, c_purp, g_mark, P, gt_dots, gc_dots, g_lab, panel_title, resp_lab)),
            *dim_anims,
            ft.animate.set_value(0.35),
            run_time=0.35,
        )
        fail_title = T("possible failed check", size=28, color=RED, weight=BOLD).move_to([3.32, 2.55, 0])
        P_fail = make_relative_plot(box=(0.45, 6.20, -1.75, 1.55))
        f_mark = P_fail.vline(3.2, label="health check", color=CHECK_GREEN, size=22, dashed=True)
        flat_fn = _realistic_force_fn(seed=405, base=1.0, peak=1.0, t_add=10.0, mode="flat", jitter_amp=0.022)
        t_fail = ValueTracker(0.0)
        flat_line = P_fail.live_curve(flat_fn, t_fail, color=TEAL, width=6.0)
        fail_lab = T("flat line: failed check", size=24, color=RED, weight=BOLD).move_to([4.35, 0.25, 0])
        drop_f, tip_f = _bath_dropper(b_test, CHECK_GREEN)
        gf_dots, gf_tgts = make_drop_stream(
            tip_f, b_test.strip.body.get_center()[1], color=CHECK_GREEN, n=6, seed=33, spread_x=0.45,
        )
        for i, d in enumerate(gf_dots):
            d.move_to(tip_f + DOWN * (0.04 + i * 0.025))
        gf_tgts = [np.array([p[0] - 0.35, p[1], 0.0]) for p in gf_tgts]

        self.play(FadeIn(fail_title), FadeIn(P_fail), Create(f_mark), FadeIn(drop_f, shift=DOWN * 0.12), run_time=0.3)
        self.add(flat_line)
        self.play(t_fail.animate.set_value(3.15), run_time=0.45, rate_func=linear)
        self.play(
            *[d.animate.move_to(p) for d, p in zip(gf_dots, gf_tgts)],
            t_fail.animate.set_value(9.5),
            FadeIn(fail_lab),
            run_time=1.45,
            rate_func=linear,
        )
        self.play(FadeOut(drop_f, shift=UP * 0.12), run_time=0.25)
        self.finish()


class S11GradLimits(SpokenScene):
    """Even a healthy muscle in a bath lacks its usual blood flow and signals from the body.
    To know what happens inside, scientists need further evidence."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        ft = ValueTracker(0.32)
        bath = make_organ_bath(center=[0.0, -0.30, 0], width=3.45, height=4.15, strip_scale=0.96,
                               with_mount=True, with_thermo=True, force_tracker=ft, seed=7)
        self.add(badge, bath, tag)
        attach_bath_updaters(bath)

        self.at("lacks its usual")
        # Left third: schematic blood vessel carrying pale-red/BLUE fluid OUTSIDE glass wall, dashed gap
        bv_y = -0.30
        gap_l = DashedLine([-2.22, -1.85, 0], [-2.22, 1.30, 0], color=GREY, stroke_width=2.8, dash_length=0.14)
        vessel = RoundedRectangle(corner_radius=0.18, width=2.45, height=0.52,
                                  stroke_color=PALE_RED, stroke_width=3.2, fill_color=PALE_RED, fill_opacity=0.22).move_to([-4.25, bv_y, 0])
        bv_dots = VGroup(*[
            Dot(radius=0.07, color=PALE_RED if k % 2 == 0 else BATH_BLUE).move_to([-5.2 + k * 0.42, bv_y, 0])
            for k in range(5)
        ])
        bv_lab = T("no blood flow", size=26, color=PALE_RED, weight=BOLD).next_to(vessel, DOWN, buff=0.24)
        left_grp = VGroup(gap_l, vessel, bv_dots, bv_lab)
        self.play(FadeIn(left_grp), run_time=0.65)

        def flow_bv(mob, dt):
            for d in mob:
                nx = d.get_x() + 0.72 * dt
                if nx > vessel.get_right()[0] - 0.16:
                    nx = vessel.get_left()[0] + 0.16
                d.set_x(nx)

        bv_dots.add_updater(flow_bv)

        self.at("and signals from")
        # Right third: schematic nerve ending with traveling GRAY dots OUTSIDE glass wall, dashed gap
        nv_y = -0.30
        gap_r = DashedLine([2.62, -1.85, 0], [2.62, 1.30, 0], color=GREY, stroke_width=2.8, dash_length=0.14)
        nerve = Line([5.85, nv_y, 0], [3.35, nv_y, 0], color=OTHER_GRAY, stroke_width=6.0)
        nv_tip = Circle(radius=0.20, stroke_color=OTHER_GRAY, stroke_width=3.0, fill_color=OTHER_GRAY, fill_opacity=0.35).move_to([3.35, nv_y, 0])
        nv_dots = VGroup(*[Dot(radius=0.07, color=OTHER_GRAY).move_to([5.6 - k * 0.55, nv_y, 0]) for k in range(4)])
        nv_lab = T("no body signals", size=26, color=OTHER_GRAY, weight=BOLD).move_to([4.55, -0.92, 0])
        right_grp = VGroup(gap_r, nerve, nv_tip, nv_dots, nv_lab)
        self.play(FadeIn(right_grp), run_time=0.65)

        def flow_nv(mob, dt):
            for d in mob:
                nx = d.get_x() - 0.75 * dt
                if nx < 3.45:
                    nx = 5.75
                d.set_x(nx)

        nv_dots.add_updater(flow_nv)

        self.at("to know what")
        # Gently dim vessel and nerve ending while holding both clean labels steady
        self.play(
            vessel.animate.set_stroke(opacity=0.45).set_fill(opacity=0.10),
            bv_dots.animate.set_opacity(0.45),
            nerve.animate.set_stroke(opacity=0.45),
            nv_tip.animate.set_stroke(opacity=0.45).set_fill(opacity=0.15),
            nv_dots.animate.set_opacity(0.45),
            run_time=0.85,
        )
        self.finish()


class S12GradUnlocked(SpokenScene):
    """In an organ bath, a chemical relaxed a ring of rabbit artery only if its inner lining was there.
    So the lining sends the muscle a signal. Later work showed it was nitric oxide."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Two compact matched bubbling BLUE organ baths holding schematic rabbit aortic rings
        b_intact = make_ring_bath(center=[-3.65, 0.55, 0], width=2.6, height=2.05, intact=True,
                                  border_color=TEXT, label_text="lining intact", seed=7)
        b_rem = make_ring_bath(center=[-3.65, -2.02, 0], width=2.6, height=2.05, intact=False,
                               border_color=CTRL_PURPLE, label_text="lining removed", seed=19)
        ring_title = T("rabbit aortic ring", size=24, color=TEXT, weight=BOLD).move_to([-3.65, 1.92, 0])

        # Unnumbered realistic noisy force recording plot
        P = make_relative_plot(box=(0.45, 6.20, -1.75, 1.55), ylabel="force", xlabel="time",
                               yticks=(), xr=(0, 10), yr=(0, 1.05), grid=True)
        fn_intact = _realistic_force_fn(seed=501, base=0.78, peak=0.26, t_add=3.0, lag=0.45,
                                        rise_dur=1.6, mode="relax", jitter_amp=0.015, ylim=(0.08, 0.98))
        fn_rem = _realistic_force_fn(seed=502, base=0.78, peak=0.78, t_add=10.0,
                                     mode="flat", jitter_amp=0.014, ylim=(0.08, 0.98))

        base_line = DashedLine(P.pt(0, 0.78), P.pt(9.8, 0.78), color=GREY, stroke_width=2.4, dash_length=0.12)
        base_lab = T("precontracted with\nnorepinephrine", size=22, color=GREY, line_spacing=0.88).next_to(P.pt(9.65, 0.78), UP, buff=0.70).align_to(P.pt(9.65, 0.78), RIGHT)

        # Mount each aortic ring on two hooks for isometric tension:
        #   - left hook fixed to the bath floor via a rigid anchor post
        #   - right hook connected by a horizontal rod to a force transducer outside the bath
        def _mount_ring_hooks(bath, ft, bar_color, label_transducer=True):
            rc = bath.ring_c
            ir = bath.inner_r
            fl_bot = bath.fluid_bot_y
            gl_right = bath.glass.get_right()[0]

            # Left (fixed) hook: cradles left inner edge of the ring, anchored to bath floor
            lx_in = rc[0] - ir + 0.015
            lx_post = rc[0] - 0.80
            hook_l = Arc(radius=0.075, start_angle=PI / 2, angle=PI,
                         stroke_color=TEXT, stroke_width=3.2).move_arc_center_to([lx_in + 0.025, rc[1], 0])
            arm_l = Line([lx_post, rc[1], 0], [lx_in - 0.05, rc[1], 0],
                         color=TEXT, stroke_width=3.2)
            post_l = Line([lx_post, fl_bot + 0.06, 0], [lx_post, rc[1], 0],
                          color=TEXT, stroke_width=3.4)
            base_l = Line([lx_post - 0.16, fl_bot + 0.06, 0], [lx_post + 0.16, fl_bot + 0.06, 0],
                          color=TEXT, stroke_width=4.0)
            fixed_side = VGroup(base_l, post_l, arm_l, hook_l)
            fixed_side.layout_ok = True

            # Right (transducer) hook: cradles right inner edge, rod exits to force transducer box
            rx_in = rc[0] + ir - 0.015
            td_w, td_h = 0.96, 0.44
            td_cx = gl_right + 0.86
            hook_r = Arc(radius=0.075, start_angle=-PI / 2, angle=PI,
                         stroke_color=TEXT, stroke_width=3.2).move_arc_center_to([rx_in - 0.025, rc[1], 0])
            rod_r = Line([rx_in + 0.05, rc[1], 0], [td_cx - td_w / 2, rc[1], 0],
                         color=TEXT, stroke_width=3.0)
            td_box = RoundedRectangle(
                corner_radius=0.08, width=td_w, height=td_h,
                stroke_color=TEXT, stroke_width=2.4, fill_color=BG, fill_opacity=0.95,
            ).move_to([td_cx, rc[1], 0])
            bar_mw = td_w - 0.22
            bar_bg = Rectangle(
                width=bar_mw, height=0.14, stroke_color=GREY, stroke_width=1.2,
                fill_color=GREY, fill_opacity=0.25,
            ).move_to(td_box.get_center())

            def _mk_bar(tr=ft, bg=bar_bg, mw=bar_mw, bc=bar_color):
                frac = float(np.clip(tr.get_value(), 0.08, 0.96))
                r = Rectangle(width=mw * frac, height=0.14, stroke_width=0, fill_color=bc, fill_opacity=0.95)
                r.align_to(bg, LEFT)
                r.set_y(bg.get_y())
                return r

            bar_fill = always_redraw(_mk_bar)
            right_side = VGroup(rod_r, hook_r, td_box, bar_bg, bar_fill)
            right_side.layout_ok = True

            mount = VGroup(fixed_side, right_side)
            if label_transducer:
                td_lab = T("force\ntransducer", size=22, color=TEXT, line_spacing=0.85)
                td_lab.next_to(td_box, UP, buff=0.12)
                mount.add(td_lab)
            return mount

        ft_intact = ValueTracker(0.78)
        ft_rem = ValueTracker(0.78)
        mount_intact = _mount_ring_hooks(b_intact, ft_intact, TEAL, label_transducer=True)
        mount_rem = _mount_ring_hooks(b_rem, ft_rem, CTRL_PURPLE, label_transducer=False)

        self.add(badge, b_intact, b_rem, mount_intact, mount_rem, ring_title, P, base_line, base_lab, tag)

        t_val = ValueTracker(0.0)
        c_teal = P.live_curve(fn_intact, t_val, color=TEAL, width=5.8)
        c_purp = _live_dashed_curve(P, fn_rem, t_val, color=CTRL_PURPLE, width=4.8)
        self.add(c_teal, c_purp)
        self.play(t_val.animate.set_value(2.95), run_time=0.85, rate_func=linear)

        self.at("a chemical")
        d1, tg1 = make_drop_stream(np.array([b_intact.center_pt[0], b_intact.fluid_top_y + 0.35, 0]),
                                   b_intact.ring_c[1], color=CHEM_ORANGE, n=4, seed=51, spread_x=0.55)
        tg1 = [np.array([p[0], float(np.clip(p[1], b_intact.fluid_bot_y + 0.24, b_intact.fluid_top_y - 0.20)), 0.0]) for p in tg1]
        d2, tg2 = make_drop_stream(np.array([b_rem.center_pt[0], b_rem.fluid_top_y + 0.35, 0]),
                                   b_rem.ring_c[1], color=CHEM_ORANGE, n=4, seed=52, spread_x=0.55)
        tg2 = [np.array([p[0], float(np.clip(p[1], b_rem.fluid_bot_y + 0.24, b_rem.fluid_top_y - 0.20)), 0.0]) for p in tg2]
        add_mark = P.vline(3.0, label="addition", color=WHITE, size=22, dashed=True)
        self.play(
            Create(add_mark),
            *[d.animate.move_to(p) for d, p in zip(d1, tg1)],
            *[d.animate.move_to(p) for d, p in zip(d2, tg2)],
            run_time=0.65,
        )

        self.at("relaxed a ring")

        def _sync_transducers(mob):
            tx = t_val.get_value()
            ft_intact.set_value(float(np.clip(fn_intact(tx), 0.12, 0.94)))
            ft_rem.set_value(float(np.clip(fn_rem(tx), 0.12, 0.94)))

        c_teal.add_updater(_sync_transducers)
        self.play(t_val.animate.set_value(9.4), run_time=2.4, rate_func=linear)
        c_teal.remove_updater(_sync_transducers)
        bx = P.pt(7.8, 0.26)[0]
        y_hi = P.pt(7.8, 0.78)[1]
        y_lo = P.pt(7.8, 0.26)[1]
        rel_arr = Arrow([bx, y_hi, 0], [bx, y_lo, 0], buff=0, color=TEAL, stroke_width=4.5, max_tip_length_to_length_ratio=0.18)
        rel_lab = T("relaxation", size=24, color=TEAL, weight=BOLD).next_to(rel_arr, RIGHT, buff=0.14)
        self.play(GrowArrow(rel_arr), FadeIn(rel_lab), run_time=0.5)

        self.at("sends the muscle")
        # Pulse bright-cyan intact rim and show short bold arrows pointing radially outward into TEAL ring wall
        rad_arrows = VGroup(*[
            Arrow(
                b_intact.ring_c + (b_intact.inner_r + 0.02) * np.array([np.cos(a), np.sin(a), 0]),
                b_intact.ring_c + (b_intact.outer_r - 0.02) * np.array([np.cos(a), np.sin(a), 0]),
                buff=0, color=CYAN_LINING, stroke_width=3.6, max_tip_length_to_length_ratio=0.45,
            )
            for a in (PI / 4, 3 * PI / 4, 5 * PI / 4, 7 * PI / 4)
        ])
        self.play(
            b_intact.rim.animate.set_stroke(width=9.5),
            *[GrowArrow(ar) for ar in rad_arrows],
            run_time=0.55,
        )
        self.play(b_intact.rim.animate.set_stroke(width=5.5), run_time=0.45)

        self.at("nitric oxide")
        no_lab = T("NO", size=32, color=CYAN_LINING, weight=BOLD).next_to(P.pt(6.2, 0.24), DOWN, buff=0.22)
        self.play(FadeIn(no_lab, scale=1.1), run_time=0.45)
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

        self.at("test")
        self.play(FadeIn(lad.fill(2, "Compare changes in force")), run_time=0.45)

        self.at("signal")
        self.play(FadeIn(lad.fill(3, "Check health and limits")), run_time=0.45)
        self.finish()


class S14End(EndCard):
    LINE = "Keep tissue alive outside the body, and you can test one signal at a time."
