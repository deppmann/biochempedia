"""Laboratory Microcosms — STEMhop ladder explainer film (15 scenes).

COLOUR MAP (one colour per concept, kept identical across every scene):
    BLUE  (#58C4DD) = liquid (pond water, culture liquid, fresh liquid, liquid-only group outline/heading)
    TEAL  (#3FB8C0) = microbial cells and cell counts / change bars
    AMBER (#E89B3C) = food dots and the extra-food group outline/heading
    TEXT  (#E8EAF0) = white, the usual-food control group outline/heading & high-contrast labels
    RED   (#FC6255) = ONLY for a failed check (liquid-only differing from usual-food control)
    GOLD  (#D4A843) = HopLadder active rung, level name, TitleCard rule, countdown ring
    GREY  (#8B93A1) = neutral structural lines (bench, microscope frame, gridlines)

ONE WORLD CARRIED THROUGH THE FILM:
    A schematic pond-edge scene introduces a pond-water microcosm jar on a plain dark ground.
    Equal portions from a mixed source jar fill replicate microcosm jars holding drifting TEAL
    microbial cells in translucent BLUE water with AMBER food dots.
    Measured 0.5 mL samples produce vertical 'start' and 'later' counts and subtraction into a
    vertical bar-with-points dot plot ('cells gained per 0.5 mL', ticks at 0, 50, 100, 150) used
    verbatim across predict, pause, answer, and Graduate controls before comparing lab vs real pond.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
    s00_g7_hook       : Over dimmed plate_pond.png, large glass jar + small pond silhouette; heading
                        'Laboratory microcosm', dashed pond-to-jar arrow, AMBER food dots & question.
    s02_g7_model      : Plain dark ground; carried left source jar -> two separate jars -> cells divide
                        once -> stir bar swirls source -> equal BLUE portions transfer to both jars.
    s03_hs_comparison : Hex hops Grade 7 -> High school; two dispensers pour equal BLUE volumes (one carrying
                        extra AMBER food dots); matched lamp brightness, thermometer bars, and water meniscus
                        align one overlay at a time.
    s04_hs_replicates : Two alike jars show slightly different cell counts -> rewind to left source jar
                        filling two rows of 5 independent jars ('extra food' top, 'control' bottom), bracketed
                        as 'replicates'.
    s06_col_counts    : Hex hops High school -> College; zoom onto one jar, stir, pipette 0.5 mL BLUE drop
                        into counting chamber, brief schematic microscope, magnified chamber counts living TEAL
                        cells into live vertical bar; ends on 2-column 'start' chart (5 bars + dots per group).
    s07_col_change    : Carried 'start' chart -> unnumbered time arrow -> 'later' chart -> one-jar vertical
                        subtraction ('later - start' = 'change') -> 10-jar vertical bar-with-points dot plot.
    s08_col_predict   : Centered vertical bar-with-points dot plot (0, 50, 100, 150; control mean 51, extra
                        mean 54); dots pulse, band near 50 highlights, question 'Did extra food help?' appears.
    s10_col_answer    : Shifts s08 plot left ('No difference', overlap band) -> right matching 'Clear difference'
                        plot (extra 106-136) sharing y-scale, label & subtitle -> 'no overlap' double-arrow.
    s11_grad_hidden   : Hex hops College -> Graduate; carries 'Clear difference' plot -> equal-volume dose
                        close-ups ('usual liquid' vs 'fresh liquid' + AMBER food) -> chemistry '?' indicator
                        and dotted arrow toward 'growth ?'.
    s12_grad_control  : Source jar divides into 3 rows of 5 jars (usual control, liquid only, extra food) ->
                        3-column dot plot (0, 50, 100, 150); liquid-only animates up to 88-111 with brief RED
                        'failed check: liquid effect' mark -> bracket unites liquid only & extra food.
    s13_grad_scope    : Dimmed plate_pond.png behind real pond (right 2/3) with shifting sun bands, BLUE
                        currents, AMBER dots; compact lab bench (left 1/3) with TEAL trace ending in dashed '?'.
    s15_close         : Original jar and matched extra-food vs liquid-only rows sit on the right while the
                        corner ladder grows into the full HopLadder on the left, filling all four rungs in order.
"""

import numpy as np
from bp_parts import *       # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film palette
WATER = BLUE       # #58C4DD — liquid, pond water, fresh liquid, liquid-only outline/heading
CELL = TEAL        # #3FB8C0 — microbial cells, cell counts, change bars
CELL_EDGE = "#B2F5F8"
AMBER = "#E89B3C"  # food dots & extra-food group outline/heading
USUAL = TEXT       # #E8EAF0 — usual-food control group outline/heading
FAIL = RED         # #FC6255 — ONLY for a failed check
LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]

# ------------------------------------------------------------------ Consistent schematic data
START_CTRL = [18, 22, 16, 20, 19]
START_EXTRA = [19, 17, 21, 18, 20]
LATER_CTRL = [60, 69, 67, 75, 79]
LATER_EXTRA = [64, 67, 74, 76, 83]

# Real-looking vertical dot-plot values (y-axis 0..150, ticks at 0, 50, 100, 150)
DOT_CTRL = [42, 47, 51, 55, 60]              # mean 51.0
DOT_EXTRA_NO = [45, 50, 53, 58, 63]          # mean 53.8
DOT_EXTRA_CLR = [106, 114, 121, 128, 136]    # mean 121.0

DOT_LIQ_NO_EFF = [44, 49, 52, 57, 61]        # mean 52.6
DOT_LIQ_MATTER = [88, 94, 99, 105, 111]      # mean 99.4

DOT_JITTER = [-0.26, -0.11, 0.03, 0.16, 0.27]

BENCH_Y = -2.35


def pond_plate(opacity=0.32, scrim_opacity=0.58):
    """Dimmed painted pond-edge plate with a clean dark scrim behind foreground graphics."""
    img = ImageMobject("media/plate_pond.png")
    img.set(width=14.4)
    img.move_to([0, 0, 0])
    img.set_opacity(opacity)
    scrim = Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=scrim_opacity)
    scrim.move_to([0, 0, 0])
    scrim.layout_ok = True
    return Group(img, scrim)


def build_dot_plot(
    columns,
    x0=-2.6,
    y0=-1.65,
    width=5.4,
    height=3.65,
    y_max=150.0,
    show_ticks=True,
    show_y_title=True,
    show_subtitle=True,
    bar_w=0.95,
    dot_r=0.11,
    tick_size=22,
    label_size=26,
    y_title_text="cells gained per 0.5 mL",
    subtitle_text="schematic example",
    title_text=None,
    title_color=TEXT,
    title_size=28,
):
    """Build a vertical bar-with-points dot plot.
    columns: list of dicts with keys: label, values, color, outline_only (optional), fill_color (optional).
    """
    y_scale = height / y_max
    g = VGroup()

    def y_of(v):
        return y0 + v * y_scale

    # Gridlines and ticks
    grid = VGroup()
    ticks = VGroup()
    if show_ticks:
        for val in (0, 50, 100, 150):
            yy = y_of(val)
            if val > 0:
                gl = Line([x0, yy, 0], [x0 + width, yy, 0],
                          color=GREY, stroke_width=1.6, stroke_opacity=0.38)
                gl.layout_ok = True
                grid.add(gl)
            tk = T(str(val), size=tick_size, color=TEXT)
            tk.move_to([x0 - 0.16 - tk.width / 2, yy, 0])
            ticks.add(tk)

    # Axes (bold baseline at 0)
    ax_y = Line([x0, y0, 0], [x0, y0 + height + 0.08, 0], color=TEXT, stroke_width=3.0)
    ax_x = Line([x0, y0, 0], [x0 + width, y0, 0], color=TEXT, stroke_width=3.6)
    ax_y.layout_ok = True
    ax_x.layout_ok = True
    g.add(grid, ax_y, ax_x, ticks)

    if show_y_title:
        yt = T(y_title_text, size=24, color=TEXT, weight=BOLD)
        yt.rotate(PI / 2)
        yt.move_to([x0 - 0.92, y0 + height / 2, 0])
        g.add(yt)
        g.y_title = yt
    else:
        g.y_title = None

    if show_subtitle:
        st = T(subtitle_text, size=22, color=TEXT)
        st.move_to([x0 + width / 2, y0 + height + 0.34, 0])
        g.add(st)
        g.subtitle = st
    else:
        g.subtitle = None

    if title_text:
        tt = T(title_text, size=title_size, color=title_color, weight=BOLD)
        tt.move_to([x0 + width / 2, y0 + height + (0.76 if show_subtitle else 0.42), 0])
        g.add(tt)
        g.title = tt
    else:
        g.title = None

    n_cols = len(columns)
    col_xs = [x0 + width * (i + 0.5) / n_cols for i in range(n_cols)]
    bars = VGroup()
    mean_lines = VGroup()
    dot_groups = VGroup()
    col_labels = VGroup()

    for i, (cx, spec) in enumerate(zip(col_xs, columns)):
        vals = spec["values"]
        col = spec["color"]
        outline_only = spec.get("outline_only", False)
        mean_v = float(np.mean(vals))
        bh = max(0.04, mean_v * y_scale)

        bar = Rectangle(
            width=bar_w, height=bh,
            stroke_color=col if outline_only else col,
            stroke_width=2.2 if outline_only else 0,
            stroke_opacity=0.65 if outline_only else 0,
            fill_color=col,
            fill_opacity=0.10 if outline_only else 0.22,
        )
        bar.move_to([cx, y0 + bh / 2, 0])
        bar.layout_ok = True
        bars.add(bar)

        ml = Line([cx - bar_w * 0.54, y_of(mean_v), 0],
                  [cx + bar_w * 0.54, y_of(mean_v), 0],
                  color=col, stroke_width=4.0)
        ml.layout_ok = True
        mean_lines.add(ml)

        dg = VGroup()
        j_scale = bar_w / 0.95
        for j, v in enumerate(vals):
            dx = DOT_JITTER[j % len(DOT_JITTER)] * j_scale
            if outline_only:
                d = Dot([cx + dx, y_of(v), 0], radius=dot_r,
                        color=BG, fill_opacity=1.0,
                        stroke_color=col, stroke_width=3.2)
            else:
                d = Dot([cx + dx, y_of(v), 0], radius=dot_r,
                        color=col, fill_opacity=0.96,
                        stroke_color=BG, stroke_width=1.4)
            d.layout_ok = True
            dg.add(d)
        dot_groups.add(dg)

        lbl = T(spec["label"], size=label_size, color=col, weight=BOLD)
        lbl.move_to([cx, y0 - 0.38, 0])
        col_labels.add(lbl)

    g.add(bars, mean_lines, dot_groups, col_labels)
    g.grid = grid
    g.ticks = ticks
    g.ax_y = ax_y
    g.ax_x = ax_x
    g.bars = bars
    g.mean_lines = mean_lines
    g.dot_groups = dot_groups
    g.col_labels = col_labels
    g.col_xs = col_xs
    g.x0 = x0
    g.y0 = y0
    g.plot_w = width
    g.plot_h = height
    g.y_scale = y_scale
    g.y_of = y_of
    return g


# ------------------------------------------------------------------ Shared helpers
def corner_schematic():
    """Full-contrast 'schematic' tag tucked cleanly in the bottom-right corner."""
    t = T("schematic", size=24, color=TEXT)
    t.move_to([6.35 - t.width / 2, -3.55 + t.height / 2, 0])
    t.layout_ok = True
    return t


def level_badge(level_index=0):
    """Mini hop ladder in top-left safe box (x -6.3..-3.6, y 1.7..3.5).
    Four rungs (simplest at bottom): Grade 7, High school, College, Graduate.
    Current rung laid in GOLD with Hex standing on it, level name to the right in GOLD bold.
    """
    rx = -6.0
    half = 0.20
    y_bot = 1.88
    step = 0.42
    ry = lambda i: y_bot + i * step
    rails = VGroup(*[
        Line([rx + s * half, y_bot - 0.12, 0], [rx + s * half, ry(3) + 0.22, 0], color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([rx - half, ry(i), 0], [rx + half, ry(i), 0], color=TEXT, stroke_width=3.6)
        for i in range(4)
    ])
    gold_rung = Line([rx - half * 0.85, ry(level_index), 0], [rx + half * 0.85, ry(level_index), 0],
                     color=GOLD, stroke_width=4.6)
    hx = hex_mascot(height=0.36)
    hx.move_to([rx, ry(level_index) + hx.height / 2 + 0.03, 0])
    name = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    # Fit inside x -5.65..-3.55 without shrinking below 26
    if name.width > 2.1:
        name.scale(2.1 / name.width)
    name.move_to([-5.62, 2.55, 0], aligned_edge=LEFT)
    for m in (gold_rung, hx, rails, rungs):
        m.layout_ok = True
    badge = VGroup(rails, rungs, gold_rung, hx, name)
    badge.rails, badge.rungs, badge.gold_rung, badge.hex, badge.name = rails, rungs, gold_rung, hx, name
    badge.ry = ry
    badge.rx = rx
    badge.level_index = level_index
    return badge


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hop Hex up one rung, move the gold bar, swap the level name, and briefly scale once."""
    old_name = badge.name
    new_name = T(LEVEL_NAMES[new_level], size=30, color=GOLD, weight=BOLD)
    if new_name.width > 2.1:
        new_name.scale(2.1 / new_name.width)
    new_name.move_to([-5.62, 2.55, 0], aligned_edge=LEFT)
    target_hex = np.array([badge.rx, badge.ry(new_level) + badge.hex.height / 2 + 0.03, 0])
    target_gold = np.array([badge.rx, badge.ry(new_level), 0])
    badge.level_index = new_level
    badge.name = new_name
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold_rung.animate.move_to(target_gold),
        swap(old_name, new_name, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(old_name)
    badge.add(new_name)
    scene.play(badge.animate.scale(1.18), rate_func=there_and_back, run_time=0.22)


def make_cell(shape_id, radius=0.08, color=CELL, edge=CELL_EDGE):
    """Simple schematic microbial cell shape (no molecules, no animals)."""
    s = shape_id % 3
    if s == 0:
        m = Circle(radius=radius, color=edge, stroke_width=1.6, fill_color=color, fill_opacity=0.92)
    elif s == 1:
        m = Ellipse(width=radius * 2.5, height=radius * 1.25, color=edge, stroke_width=1.6,
                    fill_color=color, fill_opacity=0.92)
    else:
        m = RoundedRectangle(corner_radius=radius * 0.65, width=radius * 2.3, height=radius * 1.15,
                             color=edge, stroke_width=1.6, fill_color=color, fill_opacity=0.92)
    m.layout_ok = True
    return m


def make_food_dot(radius=0.042):
    d = Dot(radius=radius, color=AMBER, fill_opacity=0.95)
    d.layout_ok = True
    return d


def attach_drift(group, bounds, seed=1, speed=0.26, pad=0.0):
    """Give a VGroup of cells/dots smooth bounded drifting motion.
    If `bounds` is a jar (has .water), reads its LIVE inner bounds every frame so cells
    always stay inside the water even after jar.move_to(...) or scaling.
    """
    rng = np.random.default_rng(seed)
    is_jar = hasattr(bounds, "water")
    static_bounds = None if is_jar else bounds
    items = []
    for mob in group:
        ang = rng.uniform(0, TAU)
        spd = rng.uniform(0.65, 1.25) * speed
        items.append([mob, np.cos(ang) * spd, np.sin(ang) * spd])

    def _u(mob_container, dt):
        dt = min(dt, 0.08)
        if is_jar:
            w = bounds.water
            p = pad if pad > 0 else getattr(bounds, "cell_pad", 0.12)
            x0 = w.get_left()[0] + p
            x1 = w.get_right()[0] - p
            y0 = w.get_bottom()[1] + p
            y1 = w.get_top()[1] - p
        else:
            x0, x1, y0, y1 = static_bounds
        if x1 <= x0 or y1 <= y0:
            return
        for it in items:
            m, vx, vy = it
            pos = m.get_center()
            nx = pos[0] + vx * dt
            ny = pos[1] + vy * dt
            if nx < x0:
                nx = x0
                it[1] = abs(vx)
            elif nx > x1:
                nx = x1
                it[1] = -abs(vx)
            if ny < y0:
                ny = y0
                it[2] = abs(vy)
            elif ny > y1:
                ny = y1
                it[2] = -abs(vy)
            m.move_to([nx, ny, 0])

    group.clear_updaters()
    group.add_updater(_u)
    return group


def make_jar(width=1.45, height=1.85, outline_color=USUAL, fill_level=0.76, n_cells=8, n_food=4,
             seed=7, cell_radius=0.068, food_radius=0.036, stroke_width=3.2):
    """Schematic glass microcosm jar filled with translucent BLUE water, TEAL cells, and AMBER food."""
    rng = np.random.default_rng(seed)
    body = RoundedRectangle(corner_radius=0.14, width=width, height=height,
                            stroke_color=outline_color, stroke_width=stroke_width,
                            fill_color=BG, fill_opacity=0.25)
    rim = RoundedRectangle(corner_radius=0.05, width=width * 0.78, height=0.16,
                           stroke_color=outline_color, stroke_width=stroke_width * 0.9,
                           fill_color=BG, fill_opacity=0.6)
    rim.next_to(body, UP, buff=-0.02)

    pad = 0.08
    wh = max(0.2, (height - 0.14) * fill_level)
    water = RoundedRectangle(corner_radius=0.08, width=width - 2 * pad, height=wh,
                             stroke_width=0, fill_color=WATER, fill_opacity=0.20)
    water.move_to([body.get_center()[0], body.get_bottom()[1] + pad + wh / 2, 0])
    meniscus = Line(
        [water.get_left()[0], water.get_top()[1], 0],
        [water.get_right()[0], water.get_top()[1], 0],
        color=WATER, stroke_width=3.0,
    )
    meniscus.layout_ok = True
    water.layout_ok = True

    ix0 = water.get_left()[0] + cell_radius * 2.0
    ix1 = water.get_right()[0] - cell_radius * 2.0
    iy0 = water.get_bottom()[1] + cell_radius * 2.0
    iy1 = water.get_top()[1] - cell_radius * 2.0

    cells = VGroup()
    for i in range(n_cells):
        c = make_cell(i, radius=cell_radius)
        c.move_to([rng.uniform(ix0, ix1), rng.uniform(iy0, iy1), 0])
        c.rotate(rng.uniform(-0.8, 0.8))
        cells.add(c)

    foods = VGroup()
    for _ in range(n_food):
        f = make_food_dot(radius=food_radius)
        f.move_to([rng.uniform(ix0, ix1), rng.uniform(iy0, iy1), 0])
        foods.add(f)

    jar = VGroup(water, meniscus, foods, cells, body, rim)
    jar.body, jar.rim, jar.water, jar.meniscus = body, rim, water, meniscus
    jar.cells, jar.foods = cells, foods
    jar.cell_pad = cell_radius * 2.0
    jar.inner_bounds = (ix0, ix1, iy0, iy1)
    return jar


def make_bar_row(values, y_top, x0, max_w, max_val, bar_h=0.26, gap=0.14, color=CELL, outline_only=False):
    """Horizontal bars on a common zero baseline x0, proportional to values."""
    bars = VGroup()
    for i, v in enumerate(values):
        w = max(0.08, (v / max_val) * max_w)
        r = Rectangle(
            width=w, height=bar_h,
            stroke_color=color, stroke_width=2.8 if outline_only else 1.5,
            fill_color=color, fill_opacity=0.0 if outline_only else 0.90,
        )
        r.move_to([x0 + w / 2, y_top - i * (bar_h + gap), 0])
        bars.add(r)
    return bars


# ------------------------------------------------------------------ Scenes
class S00G7Hook(SpokenScene):
    """Over dimmed plate_pond.png: large center jar + small left pond silhouette, dashed link, food & question."""

    def construct(self):
        # Dimmed painted pond-edge plate with dark scrim
        bg_plate = pond_plate(opacity=0.34, scrim_opacity=0.56)

        # Small schematic pond silhouette in the left third
        pond_shape = Ellipse(width=2.25, height=1.18, stroke_color=WATER, stroke_width=2.8,
                             fill_color=WATER, fill_opacity=0.22).move_to([-4.25, -0.35, 0])
        pond_bank = Arc(radius=1.35, start_angle=PI * 1.05, angle=PI * 0.9,
                        color=GREY, stroke_width=2.5).move_to([-4.25, -0.78, 0])
        pond_shape.layout_ok = True
        pond_bank.layout_ok = True
        pond_lab = T("pond", size=28, color=WATER, weight=BOLD).next_to(pond_bank, DOWN, buff=0.18)
        pond_group = VGroup(pond_bank, pond_shape, pond_lab)

        # Large schematic glass jar of pond water filling the center third
        jar = make_jar(width=2.75, height=3.25, outline_color=USUAL, fill_level=0.78,
                       n_cells=11, n_food=0, seed=19, cell_radius=0.092, food_radius=0.05)
        jar.move_to([0.0, -0.32, 0])
        attach_drift(jar.cells, jar, seed=21, speed=0.26)

        badge = level_badge(0)
        stag = corner_schematic()

        # Open immediately on plate, jar, pond silhouette, badge, and schematic corner tag
        self.add(bg_plate, pond_group, jar, stag)
        self.play(FadeIn(badge, shift=UP * 0.12), run_time=0.5)

        self.at("laboratory microcosm")
        heading = T("Laboratory microcosm", size=38, color=TEXT, weight=BOLD)
        heading.move_to([0.0, 2.02, 0])
        self.play(FadeIn(heading, shift=UP * 0.12), run_time=0.6)

        self.at("standing in for a pond")
        link = DashedVMobject(
            Arrow([-2.98, -0.30, 0], [-1.52, -0.30, 0], color=WATER, stroke_width=3.2,
                  max_tip_length_to_length_ratio=0.14, buff=0),
            num_dashes=9,
        )
        link_tip = Triangle(color=WATER, fill_color=WATER, fill_opacity=1.0).scale(0.11).rotate(-PI / 2)
        link_tip.move_to([-1.56, -0.30, 0])
        link.layout_ok = True
        link_tip.layout_ok = True
        self.play(Create(link), FadeIn(link_tip), run_time=0.65)

        self.at("does extra food")
        # Small AMBER food dots drift near the jar (cell count stays unchanged!)
        rng = np.random.default_rng(27)
        food_near = VGroup(*[
            make_food_dot(0.068).move_to([rng.uniform(1.85, 3.65), rng.uniform(-1.15, 0.85), 0])
            for _ in range(9)
        ])
        attach_drift(food_near, (1.75, 3.85, -1.25, 0.95), seed=28, speed=0.22)
        q_txt = T("Does extra food make more organisms?", size=34, color=AMBER, weight=BOLD)
        if q_txt.width > 11.4:
            q_txt.scale(11.4 / q_txt.width)
        q_txt.move_to([0.0, -2.72, 0])
        self.play(FadeIn(food_near, shift=LEFT * 0.2), FadeIn(q_txt, shift=UP * 0.12), run_time=0.7)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Laboratory Microcosms"


class S02G7Model(SpokenScene):
    """Plain dark ground: source pond-water jar -> two separate jars -> cells divide -> stir & divide."""

    def construct(self):
        badge = level_badge(0)
        stag = corner_schematic()
        bench = Line([-6.2, BENCH_Y, 0], [6.2, BENCH_Y, 0], color=GREY, stroke_width=3.5)

        # Carried pond-water jar in the left third as the source
        src_jar = make_jar(width=2.05, height=2.60, outline_color=USUAL, fill_level=0.78,
                           n_cells=12, n_food=5, seed=31, cell_radius=0.082, food_radius=0.044)
        src_jar.move_to([-4.25, BENCH_Y + src_jar.height / 2, 0])
        attach_drift(src_jar.cells, src_jar, seed=32, speed=0.25)
        attach_drift(src_jar.foods, src_jar, seed=33, speed=0.16, pad=0.08)
        src_lab = T("pond water", size=28, color=WATER, weight=BOLD).next_to(src_jar, DOWN, buff=0.22)

        self.add(badge, bench, src_jar, src_lab, stag)

        # Two large separate schematic jars in the center and right thirds
        self.at("each jar holds")
        jar_l = make_jar(width=2.25, height=2.65, outline_color=USUAL, fill_level=0.74,
                         n_cells=6, n_food=4, seed=41, cell_radius=0.086, food_radius=0.044)
        jar_r = make_jar(width=2.25, height=2.65, outline_color=USUAL, fill_level=0.74,
                         n_cells=6, n_food=4, seed=42, cell_radius=0.086, food_radius=0.044)
        jar_l.move_to([0.25, BENCH_Y + jar_l.height / 2, 0])
        jar_r.move_to([3.95, BENCH_Y + jar_r.height / 2, 0])
        jar_lab = T("separate jars", size=32, color=USUAL, weight=BOLD).move_to([2.10, 1.35, 0])
        self.play(
            FadeIn(jar_l, scale=0.92), FadeIn(jar_r, scale=0.92), FadeIn(jar_lab),
            run_time=0.85,
        )
        attach_drift(jar_l.cells, jar_l, seed=43, speed=0.24)
        attach_drift(jar_r.cells, jar_r, seed=44, speed=0.24)

        self.at("manage separately")
        br_l = SurroundingRectangle(jar_l.body, color=USUAL, stroke_width=2.8, buff=0.14, corner_radius=0.16)
        br_r = SurroundingRectangle(jar_r.body, color=USUAL, stroke_width=2.8, buff=0.14, corner_radius=0.16)
        br_l.layout_ok = True
        br_r.layout_ok = True
        self.play(Create(br_l), Create(br_r), run_time=0.6)
        self.play(FadeOut(br_l), FadeOut(br_r), run_time=0.45)

        self.at("multiply fast")
        div_lab = T("cells divide", size=32, color=CELL, weight=BOLD).move_to(jar_lab.get_center())
        self.play(swap(jar_lab, div_lab, run_time=0.45))
        new_daughters = []
        for j in (jar_l, jar_r):
            j.cells.clear_updaters()
            for idx in range(3):
                parent = j.cells[idx]
                daughter = make_cell(idx, radius=0.086)
                daughter.move_to(parent.get_center())
                j.cells.add(daughter)
                offset = RIGHT * 0.24 + UP * (0.14 if idx % 2 else -0.14)
                new_daughters.append((daughter, parent.get_center() + offset))
        self.play(*[d.animate.move_to(pos) for d, pos in new_daughters], run_time=1.0)
        attach_drift(jar_l.cells, jar_l, seed=53, speed=0.26)
        attach_drift(jar_r.cells, jar_r, seed=54, speed=0.26)

        self.at("mix the pond water")
        stir_lab = T("mix & divide", size=32, color=WATER, weight=BOLD).move_to([2.10, 2.35, 0])
        stir_bar = RoundedRectangle(corner_radius=0.05, width=0.76, height=0.13,
                                    stroke_width=0, fill_color=TEXT, fill_opacity=0.92)
        stir_bar.move_to(src_jar.water.get_bottom() + UP * 0.24)
        swirl = Arc(radius=0.48, start_angle=0, angle=PI * 1.6, color=WATER, stroke_width=4.2)
        swirl.move_to(src_jar.water.get_center())
        swirl.layout_ok = True
        self.play(swap(div_lab, stir_lab, run_time=0.4), FadeIn(stir_bar), Create(swirl), run_time=0.65)
        self.play(
            Rotate(swirl, angle=TAU, about_point=src_jar.water.get_center()),
            Rotate(stir_bar, angle=PI, about_point=stir_bar.get_center()),
            run_time=1.1,
        )

        self.at("divide it among jars")
        self.play(FadeOut(swirl), FadeOut(stir_bar), run_time=0.3)
        s_top = src_jar.rim.get_top() + UP * 0.08
        l_top = jar_l.rim.get_top() + UP * 0.06
        r_top = jar_r.rim.get_top() + UP * 0.06
        arc1 = CubicBezier(
            s_top,
            s_top + UP * 1.15 + RIGHT * 0.4,
            l_top + UP * 1.15 + LEFT * 0.4,
            l_top,
            color=WATER, stroke_width=4.0,
        )
        arc2 = CubicBezier(
            s_top,
            s_top + UP * 1.75 + RIGHT * 1.0,
            r_top + UP * 1.75 + LEFT * 1.0,
            r_top,
            color=WATER, stroke_width=4.0,
        )
        arc1_d = DashedVMobject(arc1, num_dashes=16)
        arc2_d = DashedVMobject(arc2, num_dashes=24)
        arc1_d.layout_ok = True
        arc2_d.layout_ok = True

        def make_portion(shapes=(0, 1)):
            drop = Circle(radius=0.20, color=WATER, stroke_width=2.4, fill_color=WATER, fill_opacity=0.45)
            c_a = make_cell(shapes[0], radius=0.048).move_to(drop.get_center() + LEFT * 0.06 + UP * 0.04)
            c_b = make_cell(shapes[1], radius=0.048).move_to(drop.get_center() + RIGHT * 0.06 + DOWN * 0.04)
            g = VGroup(drop, c_a, c_b)
            g.layout_ok = True
            return g

        portion1 = make_portion((0, 1)).move_to(s_top)
        portion2 = make_portion((0, 2)).move_to(s_top)
        self.play(Create(arc1_d), Create(arc2_d), FadeIn(portion1), FadeIn(portion2), run_time=0.45)
        self.play(
            MoveAlongPath(portion1, arc1),
            MoveAlongPath(portion2, arc2),
            run_time=1.0,
        )
        self.play(
            portion1.animate.move_to(jar_l.water.get_center()).scale(0.6),
            portion2.animate.move_to(jar_r.water.get_center()).scale(0.6),
            run_time=0.35,
        )
        self.play(FadeOut(arc1_d), FadeOut(arc2_d), FadeOut(portion1), FadeOut(portion2), run_time=0.3)

        self.at("similar communities")
        sim_lab = T("similar start", size=32, color=CELL, weight=BOLD).move_to(stir_lab.get_center())
        self.play(swap(stir_lab, sim_lab, run_time=0.45))
        self.finish()


class S03HsComparison(SpokenScene):
    """Hex hops to High school; equal BLUE doses (one with extra AMBER food); matched overlays one at a time."""

    def construct(self):
        badge = level_badge(0)
        stag = corner_schematic()
        bench = Line([-6.2, BENCH_Y, 0], [6.2, BENCH_Y, 0], color=GREY, stroke_width=3.5)

        jar_ctrl = make_jar(width=2.3, height=2.65, outline_color=USUAL, fill_level=0.62,
                            n_cells=9, n_food=4, seed=61, cell_radius=0.085, food_radius=0.048)
        jar_food = make_jar(width=2.3, height=2.65, outline_color=USUAL, fill_level=0.62,
                            n_cells=9, n_food=4, seed=62, cell_radius=0.085, food_radius=0.048)
        jar_ctrl.move_to([-2.4, BENCH_Y + jar_ctrl.height / 2, 0])
        jar_food.move_to([2.4, BENCH_Y + jar_food.height / 2, 0])
        attach_drift(jar_ctrl.cells, jar_ctrl, seed=63, speed=0.24)
        attach_drift(jar_food.cells, jar_food, seed=64, speed=0.24)

        self.add(badge, bench, jar_ctrl, jar_food, stag)

        # Hop on first spoken words
        self.at("give some jars")
        hop_badge(self, badge, 1, run_time=0.6)

        # Equal-volume dispensers above both jars
        disp_l = RoundedRectangle(corner_radius=0.08, width=0.55, height=0.85,
                                  stroke_color=WATER, stroke_width=3, fill_color=WATER, fill_opacity=0.25)
        disp_r = RoundedRectangle(corner_radius=0.08, width=0.55, height=0.85,
                                  stroke_color=WATER, stroke_width=3, fill_color=WATER, fill_opacity=0.25)
        disp_l.next_to(jar_ctrl, UP, buff=0.55)
        disp_r.next_to(jar_food, UP, buff=0.55)

        self.at("extra food")
        extra_dots_drop = VGroup(*[make_food_dot(0.052).move_to(disp_r.get_center() + np.array([dx, dy, 0]))
                                   for dx, dy in ((-0.12, 0.14), (0.10, 0.05), (-0.06, -0.14), (0.12, -0.18), (0.0, 0.22))])
        stream_l = Line(disp_l.get_bottom(), jar_ctrl.water.get_top() + UP * 0.2, color=WATER, stroke_width=6)
        stream_r = Line(disp_r.get_bottom(), jar_food.water.get_top() + UP * 0.2, color=WATER, stroke_width=6)
        extra_lab = T("extra food", size=30, color=AMBER, weight=BOLD).next_to(jar_food, DOWN, buff=0.25)
        self.play(
            FadeIn(disp_l), FadeIn(disp_r), FadeIn(extra_dots_drop),
            jar_food.body.animate.set_stroke(AMBER, 4.2),
            jar_food.rim.animate.set_stroke(AMBER, 3.8),
            FadeIn(extra_lab),
            run_time=0.65,
        )
        # Pour equal BLUE volumes into both jars
        rng = np.random.default_rng(65)
        w = jar_food.water
        new_food_in_jar = VGroup(*[
            make_food_dot(0.052).move_to([rng.uniform(w.get_left()[0] + 0.14, w.get_right()[0] - 0.14),
                                          rng.uniform(w.get_bottom()[1] + 0.14, w.get_top()[1] - 0.14), 0])
            for _ in range(10)
        ])
        self.play(Create(stream_l), Create(stream_r), extra_dots_drop.animate.move_to(jar_food.water.get_center()), run_time=0.9)
        self.play(
            FadeOut(extra_dots_drop), FadeIn(new_food_in_jar),
            jar_ctrl.water.animate.stretch_to_fit_height(jar_ctrl.height * 0.72, about_edge=DOWN),
            jar_ctrl.meniscus.animate.shift(UP * 0.26),
            jar_food.water.animate.stretch_to_fit_height(jar_food.height * 0.72, about_edge=DOWN),
            jar_food.meniscus.animate.shift(UP * 0.26),
            run_time=0.8,
        )
        jar_food.foods.add(*new_food_in_jar)
        self.play(FadeOut(stream_l), FadeOut(stream_r), FadeOut(disp_l), FadeOut(disp_r), run_time=0.35)

        self.at("control group")
        ctrl_lab = T("control", size=30, color=USUAL, weight=BOLD).next_to(jar_ctrl, DOWN, buff=0.25)
        self.play(FadeIn(ctrl_lab, shift=UP * 0.1), run_time=0.45)

        # Matched condition overlays: ONE at a time, removing each before the next
        self.at("match light")
        def make_lamp(cx):
            bulb = Circle(radius=0.28, color=GOLD, stroke_width=3, fill_color=GOLD, fill_opacity=0.85).move_to([cx, 1.35, 0])
            rays = VGroup(*[
                Line(bulb.get_bottom() + LEFT * 0.2 + RIGHT * i * 0.2,
                     bulb.get_bottom() + LEFT * 0.35 + RIGHT * i * 0.35 + DOWN * 0.48,
                     color=GOLD, stroke_width=3.2)
                for i in range(3)
            ])
            return VGroup(bulb, rays)
        lamps = VGroup(make_lamp(-2.4), make_lamp(2.4))
        light_lab = T("matched light", size=28, color=GOLD, weight=BOLD).move_to([0, 2.05, 0])
        self.play(FadeIn(lamps), FadeIn(light_lab), run_time=0.55)

        self.at("temperature")
        def make_therm(cx):
            tube = RoundedRectangle(corner_radius=0.07, width=0.18, height=0.82,
                                    stroke_color=TEXT, stroke_width=2.5, fill_opacity=0.1).move_to([cx, 1.25, 0])
            col = Rectangle(width=0.09, height=0.46, stroke_width=0, fill_color=AMBER, fill_opacity=0.95)
            col.move_to([cx, tube.get_bottom()[1] + 0.27, 0])
            bulb = Circle(radius=0.14, color=AMBER, stroke_width=0, fill_color=AMBER, fill_opacity=1.0).move_to([cx, tube.get_bottom()[1] - 0.02, 0])
            return VGroup(tube, col, bulb)
        therms = VGroup(make_therm(-2.4), make_therm(2.4))
        temp_lab = T("matched temperature", size=28, color=USUAL, weight=BOLD).move_to([0, 2.05, 0])
        self.play(FadeOut(lamps), swap(light_lab, temp_lab, run_time=0.35), FadeIn(therms), run_time=0.5)

        self.at("water volume")
        wl_line = DashedLine([-3.75, jar_ctrl.meniscus.get_y(), 0], [3.75, jar_food.meniscus.get_y(), 0],
                             color=WATER, stroke_width=3.8, dash_length=0.18)
        wl_line.layout_ok = True
        vol_lab = T("matched water volume", size=28, color=WATER, weight=BOLD).move_to([0, 2.05, 0])
        self.play(FadeOut(therms), swap(temp_lab, vol_lab, run_time=0.35), Create(wl_line), run_time=0.55)

        self.at("only")
        self.play(FadeOut(wl_line), FadeOut(vol_lab), run_time=0.4)
        self.finish()


class S04HsReplicates(SpokenScene):
    """Two alike jars differ by chance -> rewind to left source jar -> two rows of 5 replicates (no random tags)."""

    def construct(self):
        badge = level_badge(1)
        stag = corner_schematic()
        bench = Line([-6.2, BENCH_Y, 0], [6.2, BENCH_Y, 0], color=GREY, stroke_width=3.5)

        j1 = make_jar(width=2.15, height=2.55, outline_color=USUAL, fill_level=0.74,
                      n_cells=7, n_food=4, seed=71, cell_radius=0.085, food_radius=0.044)
        j2 = make_jar(width=2.15, height=2.55, outline_color=USUAL, fill_level=0.74,
                      n_cells=12, n_food=4, seed=72, cell_radius=0.085, food_radius=0.044)
        j1.move_to([-2.0, BENCH_Y + j1.height / 2, 0])
        j2.move_to([2.0, BENCH_Y + j2.height / 2, 0])
        attach_drift(j1.cells, j1, seed=73, speed=0.24)
        attach_drift(j2.cells, j2, seed=74, speed=0.24)

        self.add(badge, bench, j1, j2, stag)

        self.at("grow differently by chance")
        chance_lab = T("same treatment, different growth", size=28, color=CELL, weight=BOLD).move_to([0.35, 1.35, 0])
        self.play(FadeIn(chance_lab, shift=UP * 0.12), run_time=0.55)

        self.at("make several")
        # Rewind to mixed pond-water source jar in left third and fill 2 rows of 5 independent jars (10 total)
        src = make_jar(width=1.42, height=1.88, outline_color=USUAL, fill_level=0.80,
                       n_cells=12, n_food=5, seed=75, cell_radius=0.062, food_radius=0.032)
        src.move_to([-5.15, -0.60, 0])
        attach_drift(src.cells, src, seed=76, speed=0.26)
        src_lab = T("pond water", size=24, color=WATER, weight=BOLD).next_to(src, DOWN, buff=0.2)

        top_row = VGroup()
        bot_row = VGroup()
        for c in range(5):
            cx = -1.45 + c * 1.48
            jt = make_jar(width=1.04, height=1.28, outline_color=AMBER, fill_level=0.72,
                          n_cells=5 + (c % 2), n_food=4, seed=80 + c,
                          cell_radius=0.050, food_radius=0.028, stroke_width=2.7)
            jt.move_to([cx, 0.32, 0])
            jb = make_jar(width=1.04, height=1.28, outline_color=USUAL, fill_level=0.72,
                          n_cells=5 + ((c + 1) % 2), n_food=2, seed=85 + c,
                          cell_radius=0.050, food_radius=0.028, stroke_width=2.7)
            jb.move_to([cx, -1.55, 0])
            attach_drift(jt.cells, jt, seed=90 + c, speed=0.22)
            attach_drift(jb.cells, jb, seed=95 + c, speed=0.22)
            top_row.add(jt)
            bot_row.add(jb)

        extra_head = T("extra food", size=24, color=AMBER, weight=BOLD).move_to([-3.22, 0.32, 0])
        ctrl_head = T("control", size=26, color=USUAL, weight=BOLD).move_to([-3.22, -1.55, 0])

        self.play(
            FadeOut(j1), FadeOut(j2), FadeOut(chance_lab), FadeOut(bench),
            FadeIn(src, shift=RIGHT * 0.2), FadeIn(src_lab),
            run_time=0.55,
        )
        # Pour equal BLUE portions from source into the 10 independent jars
        pour_dots = VGroup(*[
            Dot(src.rim.get_top() + UP * 0.08, radius=0.08, color=WATER) for _ in range(10)
        ])
        for p in pour_dots:
            p.layout_ok = True
        self.add(pour_dots)
        all_jars = [*top_row, *bot_row]
        self.play(
            LaggedStart(*[
                AnimationGroup(
                    pour_dots[i].animate.move_to(all_jars[i].water.get_center()),
                    FadeIn(all_jars[i], scale=0.86),
                )
                for i in range(10)
            ], lag_ratio=0.07),
            FadeIn(extra_head), FadeIn(ctrl_head),
            run_time=1.45,
        )
        self.play(FadeOut(pour_dots), run_time=0.25)

        self.at("replicates")
        # Bracket the 2x5 array with full-contrast label 'replicates'
        array_group = VGroup(top_row, bot_row)
        brk = Brace(array_group, UP, buff=0.18, color=USUAL)
        brk.layout_ok = True
        rep_lab = T("replicates", size=32, color=USUAL, weight=BOLD).next_to(brk, UP, buff=0.14)
        self.play(Create(brk), FadeIn(rep_lab, shift=UP * 0.1), run_time=0.55)
        self.finish()


class S06ColCounts(SpokenScene):
    """Hex hops to College; zoom on one jar, stir, pipette 0.5 mL to chamber, microscope -> count -> 'start' chart."""

    def construct(self):
        badge = level_badge(1)
        stag = corner_schematic()

        # Carried 2x5 rows of jars from High school
        jars = VGroup()
        for r, col in enumerate((AMBER, USUAL)):
            for c in range(5):
                j = make_jar(width=1.05, height=1.24, outline_color=col, fill_level=0.72,
                             n_cells=6, n_food=4 if r == 0 else 2, seed=120 + r * 5 + c,
                             cell_radius=0.05, food_radius=0.028, stroke_width=2.6)
                j.move_to([-1.65 + c * 1.48, 0.32 - r * 1.85, 0])
                attach_drift(j.cells, j, seed=130 + r * 5 + c, speed=0.22)
                jars.add(j)

        extra_head = T("extra food", size=26, color=AMBER, weight=BOLD).move_to([-3.25, 0.32, 0])
        ctrl_head = T("control", size=26, color=USUAL, weight=BOLD).move_to([-3.25, -1.53, 0])
        self.add(badge, extra_head, ctrl_head, jars, stag)

        self.at("to measure growth")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("mix")
        # Zoom onto one jar in the center and stir it gently
        zoom_jar = make_jar(width=2.35, height=2.85, outline_color=AMBER, fill_level=0.74,
                            n_cells=10, n_food=6, seed=140, cell_radius=0.084, food_radius=0.044)
        zoom_jar.move_to([0.0, -0.45, 0])
        attach_drift(zoom_jar.cells, zoom_jar, seed=141, speed=0.28)
        swirl = Arc(radius=0.52, start_angle=0, angle=PI * 1.6, color=WATER, stroke_width=4.2).move_to(zoom_jar.water.get_center())
        swirl.layout_ok = True
        self.play(
            FadeOut(jars), FadeOut(extra_head), FadeOut(ctrl_head),
            FadeIn(zoom_jar, scale=0.82), Create(swirl),
            run_time=0.65,
        )
        self.play(Rotate(swirl, angle=TAU, about_point=zoom_jar.water.get_center()), run_time=0.8)
        self.play(FadeOut(swirl), run_time=0.2)

        self.at("half a milliliter")
        # Pipette draws one measured BLUE portion labeled '0.5 mL' into a shallow rectangular counting chamber
        pip_body = Polygon([-0.16, 2.25, 0], [0.16, 2.25, 0], [0.08, 0.55, 0], [-0.08, 0.55, 0],
                           stroke_color=TEXT, stroke_width=2.8, fill_color=WATER, fill_opacity=0.35)
        sample_drop = Dot([0.0, 0.45, 0], radius=0.12, color=WATER)
        sample_drop.layout_ok = True
        vol_lab = T("0.5 mL", size=26, color=WATER, weight=BOLD).next_to(pip_body, RIGHT, buff=0.2)
        chamber = Rectangle(width=2.6, height=0.85, stroke_color=TEXT, stroke_width=3.0,
                            fill_color=WATER, fill_opacity=0.22).move_to([2.95, -0.55, 0])
        chamber_lab = T("counting chamber", size=24, color=WATER, weight=BOLD).next_to(chamber, UP, buff=0.18)
        # Schematic microscope briefly beside the chamber
        scope_arm = VGroup(
            Line([4.65, -1.2, 0], [5.65, -1.2, 0], color=GREY, stroke_width=5),
            Line([5.35, -1.2, 0], [5.35, 0.6, 0], color=GREY, stroke_width=5),
            Line([5.35, 0.6, 0], [4.75, 0.6, 0], color=GREY, stroke_width=5),
            Rectangle(width=0.32, height=0.82, stroke_color=TEXT, stroke_width=2.5,
                      fill_color=GREY, fill_opacity=0.3).move_to([4.75, 0.3, 0]),
            Line([4.45, -0.45, 0], [5.15, -0.45, 0], color=TEXT, stroke_width=3.5),
        )
        scope_lab = T("microscope", size=24, color=TEXT).next_to(scope_arm, DOWN, buff=0.16)
        self.play(
            FadeIn(pip_body), FadeIn(sample_drop), FadeIn(vol_lab),
            FadeIn(chamber), FadeIn(chamber_lab),
            FadeIn(scope_arm), FadeIn(scope_lab),
            run_time=0.6,
        )
        self.play(sample_drop.animate.move_to(chamber.get_center()), run_time=0.55)

        self.at("count living cells")
        # Replace with magnified chamber filling left and center thirds + live vertical bar on right third
        mag_ch = Rectangle(width=6.6, height=3.8, stroke_color=TEXT, stroke_width=3.5,
                           fill_color=WATER, fill_opacity=0.16).move_to([-1.65, -0.45, 0])
        mag_ch.layout_ok = True
        mag_lab = T("magnified 0.5 mL sample", size=26, color=WATER, weight=BOLD).next_to(mag_ch, UP, buff=0.18)

        n_count = 6
        ch_cells = VGroup()
        rng = np.random.default_rng(146)
        cell_pts = [
            [-3.95, 0.65, 0], [-2.55, -0.15, 0], [-0.95, 0.72, 0],
            [-3.45, -1.25, 0], [-1.55, -1.35, 0], [0.25, -0.35, 0],
        ]
        for i, p in enumerate(cell_pts):
            c = make_cell(i, radius=0.18)
            c.move_to(p)
            ch_cells.add(c)
        ch_food = VGroup(*[
            make_food_dot(0.08).move_to(p)
            for p in ([-2.95, 0.85, 0], [-0.25, 0.55, 0], [-2.35, -1.10, 0], [0.65, -1.25, 0])
        ])

        count_val = ValueTracker(0.0)
        bar_x = 3.85
        bar_base_y = -2.05
        bar_unit = 0.54
        bar_ax_x = Line([2.95, bar_base_y, 0], [4.75, bar_base_y, 0], color=TEXT, stroke_width=3.2)
        bar_ax_y = Line([2.95, bar_base_y, 0], [2.95, bar_base_y + n_count * bar_unit + 0.35, 0], color=TEXT, stroke_width=3.2)
        bar_ax_x.layout_ok = True
        bar_ax_y.layout_ok = True
        live_bar = always_redraw(lambda: Rectangle(
            width=1.05, height=max(0.04, count_val.get_value() * bar_unit),
            stroke_width=0, fill_color=CELL, fill_opacity=0.90,
        ).move_to([bar_x, bar_base_y + count_val.get_value() * bar_unit / 2, 0]))
        bar_lab = T("cells per 0.5 mL", size=24, color=CELL, weight=BOLD).move_to([3.85, -2.62, 0])

        self.play(
            FadeOut(zoom_jar), FadeOut(pip_body), FadeOut(sample_drop), FadeOut(vol_lab),
            FadeOut(chamber), FadeOut(chamber_lab), FadeOut(scope_arm), FadeOut(scope_lab),
            run_time=0.35,
        )
        self.add(live_bar)
        self.play(
            FadeIn(mag_ch), FadeIn(mag_lab), FadeIn(ch_cells), FadeIn(ch_food),
            FadeIn(bar_ax_x), FadeIn(bar_ax_y), FadeIn(bar_lab),
            run_time=0.45,
        )
        rings = VGroup()
        for i in range(n_count):
            ring = Circle(radius=0.30, color=CELL_EDGE, stroke_width=3.6).move_to(ch_cells[i].get_center())
            ring.layout_ok = True
            rings.add(ring)
            self.play(Create(ring), count_val.animate.set_value(i + 1), run_time=0.32)

        self.at("more cells per sample")
        # Transition close-up to one vertical chart labeled 'start' with 2 columns (control left, extra right), 5 short bars + dot each
        self.play(
            FadeOut(mag_ch), FadeOut(mag_lab), FadeOut(ch_cells), FadeOut(ch_food),
            FadeOut(bar_ax_x), FadeOut(bar_ax_y), FadeOut(live_bar), FadeOut(bar_lab), FadeOut(rings),
            run_time=0.35,
        )
        start_chart = self._build_start_chart()
        self.play(FadeIn(start_chart, shift=UP * 0.12), run_time=0.8)
        self.finish()

    @staticmethod
    def _build_start_chart():
        return _make_two_col_vertical_bars(START_CTRL, START_EXTRA, title="start")


def _make_two_col_vertical_bars(ctrl_vals, extra_vals, title="start", y_max=90.0):
    """Vertical chart with two columns (white 'control' left, AMBER 'extra food' right),
    five short vertical bars topped by one circular dot per jar. No numeric ticks.
    """
    x0, y0, width, height = -2.4, -1.85, 5.2, 3.65
    y_scale = height / y_max
    ax_y = Line([x0, y0, 0], [x0, y0 + height + 0.12, 0], color=TEXT, stroke_width=3.0)
    ax_x = Line([x0, y0, 0], [x0 + width, y0, 0], color=TEXT, stroke_width=3.6)
    ax_y.layout_ok = True
    ax_x.layout_ok = True

    yt = T("cells per 0.5 mL", size=24, color=TEXT, weight=BOLD).rotate(PI / 2)
    yt.move_to([x0 - 0.55, y0 + height / 2, 0])
    tt = T(title, size=32, color=TEXT, weight=BOLD).move_to([x0 + width / 2, y0 + height + 0.42, 0])

    c_xs = [x0 + width * 0.27 + (i - 2) * 0.34 for i in range(5)]
    e_xs = [x0 + width * 0.73 + (i - 2) * 0.34 for i in range(5)]

    ctrl_bars, ctrl_dots = VGroup(), VGroup()
    extra_bars, extra_dots = VGroup(), VGroup()
    for i in range(5):
        hc = max(0.08, ctrl_vals[i] * y_scale)
        bc = Rectangle(width=0.22, height=hc, stroke_width=0, fill_color=USUAL, fill_opacity=0.45)
        bc.move_to([c_xs[i], y0 + hc / 2, 0])
        bc.layout_ok = True
        dc = Dot([c_xs[i], y0 + hc, 0], radius=0.095, color=USUAL, fill_opacity=0.98)
        dc.layout_ok = True
        ctrl_bars.add(bc)
        ctrl_dots.add(dc)

        he = max(0.08, extra_vals[i] * y_scale)
        be = Rectangle(width=0.22, height=he, stroke_width=0, fill_color=AMBER, fill_opacity=0.45)
        be.move_to([e_xs[i], y0 + he / 2, 0])
        be.layout_ok = True
        de = Dot([e_xs[i], y0 + he, 0], radius=0.095, color=AMBER, fill_opacity=0.98)
        de.layout_ok = True
        extra_bars.add(be)
        extra_dots.add(de)

    lc = T("control", size=26, color=USUAL, weight=BOLD).move_to([x0 + width * 0.27, y0 - 0.38, 0])
    le = T("extra food", size=26, color=AMBER, weight=BOLD).move_to([x0 + width * 0.73, y0 - 0.38, 0])

    g = VGroup(ax_y, ax_x, yt, tt, ctrl_bars, extra_bars, ctrl_dots, extra_dots, lc, le)
    g.ctrl_bars, g.ctrl_dots = ctrl_bars, ctrl_dots
    g.extra_bars, g.extra_dots = extra_bars, extra_dots
    g.title_mob = tt
    g.y_title = yt
    g.y0 = y0
    g.x0 = x0
    g.plot_w = width
    g.plot_h = height
    g.y_scale = y_scale
    return g


class S07ColChange(SpokenScene):
    """Carry 'start' counts -> time arrow -> 'later' counts -> vertical subtract demo -> 10-jar dot plot."""

    def construct(self):
        badge = level_badge(2)
        stag = corner_schematic()

        start_chart = _make_two_col_vertical_bars(START_CTRL, START_EXTRA, title="start")
        self.add(badge, start_chart, stag)

        self.at("count again")
        t_arrow = Arrow([-1.9, 2.75, 0], [2.1, 2.75, 0], color=GOLD, stroke_width=4, buff=0)
        t_lab = T("time", size=24, color=GOLD, weight=BOLD).next_to(t_arrow, RIGHT, buff=0.16)
        later_chart = _make_two_col_vertical_bars(LATER_CTRL, LATER_EXTRA, title="later")
        self.play(GrowArrow(t_arrow), FadeIn(t_lab), run_time=0.7)
        self.play(
            ReplacementTransform(start_chart, later_chart),
            run_time=1.05,
        )

        self.at("subtract")
        # One-jar vertical subtraction demo in the center
        self.play(FadeOut(later_chart), FadeOut(t_arrow), FadeOut(t_lab), run_time=0.35)
        base_y = -1.65
        ys = 3.4 / 90.0
        s_val = START_EXTRA[1]      # 17
        l_val = LATER_EXTRA[1]      # 67
        c_val = l_val - s_val       # 50
        hs = s_val * ys
        hc = c_val * ys

        demo_ax = Line([-2.2, base_y, 0], [2.2, base_y, 0], color=TEXT, stroke_width=3.6)
        demo_ax.layout_ok = True
        b_start = Rectangle(width=1.05, height=hs, stroke_width=0, fill_color=CELL, fill_opacity=0.62)
        b_start.move_to([-0.95, base_y + hs / 2, 0])
        b_l_low = Rectangle(width=1.05, height=hs, stroke_width=0, fill_color=CELL, fill_opacity=0.62)
        b_l_low.move_to([0.95, base_y + hs / 2, 0])
        b_l_top = Rectangle(width=1.05, height=hc, stroke_width=0, fill_color=CELL, fill_opacity=0.96)
        b_l_top.move_to([0.95, base_y + hs + hc / 2, 0])
        for m in (b_start, b_l_low, b_l_top):
            m.layout_ok = True

        lab_s = T("start", size=26, color=TEXT, weight=BOLD).next_to(b_start, DOWN, buff=0.22)
        lab_l = T("later", size=26, color=TEXT, weight=BOLD).next_to(b_l_low, DOWN, buff=0.22)
        eq_lab = T("later − start", size=30, color=GOLD, weight=BOLD).move_to([0.0, 2.05, 0])

        self.play(
            FadeIn(demo_ax), FadeIn(b_start), FadeIn(b_l_low), FadeIn(b_l_top),
            FadeIn(lab_s), FadeIn(lab_l), FadeIn(eq_lab),
            run_time=0.55,
        )
        # Common starting height fades; remaining upper segment slides down to zero baseline
        chg_lab = T("change", size=28, color=CELL, weight=BOLD).move_to([0.0, base_y - 0.42, 0])
        self.play(
            FadeOut(b_start), FadeOut(lab_s), FadeOut(b_l_low), FadeOut(lab_l),
            b_l_top.animate.move_to([0.0, base_y + hc / 2, 0]),
            FadeIn(chg_lab),
            run_time=0.95,
        )

        self.at("compare the groups")
        # Convert remaining height into one dot and reveal all 10 jars' change values as vertical bar-with-points dot plot
        dp = build_dot_plot(
            [
                {"label": "control", "values": DOT_CTRL, "color": USUAL},
                {"label": "extra food", "values": DOT_EXTRA_NO, "color": AMBER},
            ],
            x0=-2.6, y0=-1.65, width=5.4, height=3.65,
            show_ticks=False, show_y_title=True, show_subtitle=False,
        )
        demo_dot = Dot([0.0, base_y + hc, 0], radius=0.12, color=CELL, fill_opacity=1.0)
        demo_dot.layout_ok = True
        self.play(ReplacementTransform(b_l_top, demo_dot), FadeOut(demo_ax), FadeOut(chg_lab), FadeOut(eq_lab), run_time=0.35)
        self.play(FadeOut(demo_dot), FadeIn(dp, shift=UP * 0.1), run_time=0.75)
        self.finish()


def _predict_world(with_badge=True):
    """Shared vertical bar-with-points dot plot for s08_col_predict and s09_pause verbatim."""
    g = VGroup()
    if with_badge:
        g.add(level_badge(2))
    g.add(corner_schematic())

    dp = build_dot_plot(
        [
            {"label": "control", "values": DOT_CTRL, "color": USUAL},
            {"label": "extra food", "values": DOT_EXTRA_NO, "color": AMBER},
        ],
        x0=-2.6, y0=-1.65, width=5.4, height=3.65,
        show_ticks=True, show_y_title=True, show_subtitle=True,
        y_title_text="cells gained per 0.5 mL", subtitle_text="schematic example",
    )
    g.add(dp)
    g.dp = dp
    return g


class S08ColPredict(SpokenScene):
    """Centered vertical bar-with-points dot plot (0, 50, 100, 150) + question 'Did extra food help?'."""

    def construct(self):
        world = _predict_world(with_badge=True)
        dp = world.dp
        self.add(world)

        self.at("each dot is one jar")
        # Gentle pulse on the 10 replicate dots
        all_dots = VGroup(*dp.dot_groups[0], *dp.dot_groups[1])
        self.play(
            LaggedStart(*[d.animate.scale(1.42) for d in all_dots], lag_ratio=0.05),
            run_time=0.65,
        )
        self.play(
            LaggedStart(*[d.animate.scale(1 / 1.42) for d in all_dots], lag_ratio=0.05),
            run_time=0.65,
        )

        self.at("both groups cluster")
        # Soft horizontal band around 50
        band = Rectangle(
            width=dp.plot_w, height=34 * dp.y_scale,
            stroke_width=0, fill_color=GOLD, fill_opacity=0.14,
        ).move_to([dp.x0 + dp.plot_w / 2, dp.y_of(52.5), 0])
        band.layout_ok = True
        self.play(FadeIn(band), run_time=0.55)
        self.play(FadeOut(band), run_time=0.55)

        self.at("did extra food help")
        q = question_card("Did extra food help?", y=-3.05, color=GOLD, size=34)
        self.play(FadeIn(q.question, shift=UP * 0.12), run_time=0.55)
        self.finish()


class S09Pause(PredictPause):
    QUESTION = "Did extra food help?"
    SECONDS = 4.5
    CARD = {"y": -3.05, "size": 34}
    RING_AT = (3.95, -2.95, 0)

    def backdrop(self):
        return _predict_world(with_badge=False)


class S10ColAnswer(SpokenScene):
    """Side-by-side 'No difference' (left) and 'Clear difference' (right) sharing y-scale, label, subtitle."""

    def construct(self):
        world = _predict_world(with_badge=True)
        q = question_card("Did extra food help?", y=-3.05, color=GOLD, size=34)
        self.add(world, q.question)

        # Target side-by-side geometry sharing exact y-scale (0..150)
        y0, height = -2.10, 3.65
        left_dp = build_dot_plot(
            [
                {"label": "control", "values": DOT_CTRL, "color": USUAL},
                {"label": "extra food", "values": DOT_EXTRA_NO, "color": AMBER},
            ],
            x0=-4.55, y0=y0, width=4.05, height=height,
            bar_w=0.78, dot_r=0.095, label_size=24, tick_size=22,
            show_ticks=True, show_y_title=True, show_subtitle=False,
            title_text="No clear difference", title_color=TEXT, title_size=28,
        )
        right_dp = build_dot_plot(
            [
                {"label": "control", "values": DOT_CTRL, "color": USUAL},
                {"label": "extra food", "values": DOT_EXTRA_CLR, "color": AMBER},
            ],
            x0=1.25, y0=y0, width=4.05, height=height,
            bar_w=0.78, dot_r=0.095, label_size=24, tick_size=22,
            show_ticks=True, show_y_title=False, show_subtitle=False,
            title_text="Clear difference", title_color=GOLD, title_size=28,
        )
        shared_sub = T("schematic example", size=22, color=TEXT).move_to([0.38, y0 + height + 0.86, 0])

        self.at("both groups rose")
        self.play(
            FadeOut(q.question),
            ReplacementTransform(world.dp, left_dp),
            FadeIn(shared_sub),
            run_time=0.85,
        )
        # Soft translucent band across overlapping range (~42 to 63)
        ov_band = Rectangle(
            width=left_dp.plot_w, height=(63 - 42) * left_dp.y_scale,
            stroke_width=0, fill_color=GOLD, fill_opacity=0.22,
        ).move_to([left_dp.x0 + left_dp.plot_w / 2, left_dp.y_of(52.5), 0])
        ov_band.layout_ok = True
        self.play(FadeIn(ov_band), run_time=0.55)

        self.at("in a clear result")
        self.play(FadeIn(right_dp, shift=LEFT * 0.15), run_time=0.9)

        self.at("little or no overlap")
        # Clean vertical double-arrow in open gap between top control dot (60) and bottom extra-food dot (106)
        gx = right_dp.x0 + right_dp.plot_w / 2
        gap_arr = DoubleArrow(
            [gx, right_dp.y_of(61), 0], [gx, right_dp.y_of(105), 0],
            color=GOLD, stroke_width=3.6, buff=0.03,
            max_tip_length_to_length_ratio=0.18,
        )
        gap_arr.layout_ok = True
        gap_lab = T("no overlap", size=24, color=GOLD, weight=BOLD).move_to([gx - 0.92, right_dp.y_of(83), 0])
        self.play(Create(gap_arr), FadeIn(gap_lab), run_time=0.65)
        self.finish()


class S11GradHidden(SpokenScene):
    """Hex hops to Graduate; carry 'Clear difference' dot plot -> equal-volume doses -> chemistry '?' indicator."""

    def construct(self):
        badge = level_badge(2)
        stag = corner_schematic()

        # Begin on the 'Clear difference' dot plot carried from College
        dp = build_dot_plot(
            [
                {"label": "control", "values": DOT_CTRL, "color": USUAL},
                {"label": "extra food", "values": DOT_EXTRA_CLR, "color": AMBER},
            ],
            x0=-2.6, y0=-1.65, width=5.4, height=3.65,
            show_ticks=True, show_y_title=True, show_subtitle=True,
            y_title_text="cells gained per 0.5 mL", subtitle_text="schematic example",
            title_text="Clear difference", title_color=GOLD, title_size=28,
        )
        self.add(badge, dp, stag)

        self.at("even a difference")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("dissolved in fresh")
        bench = Line([-6.2, BENCH_Y, 0], [6.2, BENCH_Y, 0], color=GREY, stroke_width=3.5)
        j_ctrl = make_jar(width=2.15, height=2.45, outline_color=USUAL, fill_level=0.72,
                          n_cells=8, n_food=4, seed=161, cell_radius=0.08, food_radius=0.042)
        j_food = make_jar(width=2.15, height=2.45, outline_color=AMBER, fill_level=0.72,
                          n_cells=8, n_food=12, seed=162, cell_radius=0.08, food_radius=0.042)
        j_ctrl.move_to([-2.75, BENCH_Y + j_ctrl.height / 2, 0])
        j_food.move_to([1.45, BENCH_Y + j_food.height / 2, 0])
        attach_drift(j_ctrl.cells, j_ctrl, seed=163, speed=0.24)
        attach_drift(j_food.cells, j_food, seed=164, speed=0.24)

        disp_l = RoundedRectangle(corner_radius=0.08, width=0.58, height=0.88,
                                  stroke_color=WATER, stroke_width=3, fill_color=WATER, fill_opacity=0.28).next_to(j_ctrl, UP, buff=0.55)
        disp_r = RoundedRectangle(corner_radius=0.08, width=0.58, height=0.88,
                                  stroke_color=WATER, stroke_width=3, fill_color=WATER, fill_opacity=0.28).next_to(j_food, UP, buff=0.55)
        disp_r_food = VGroup(*[
            make_food_dot(0.048).move_to(disp_r.get_center() + np.array([dx, dy, 0]))
            for dx, dy in ((-0.12, 0.16), (0.11, 0.06), (-0.06, -0.12), (0.12, -0.18), (0.0, 0.24))
        ])
        ctrl_jar_lab = T("control", size=28, color=USUAL, weight=BOLD).next_to(j_ctrl, DOWN, buff=0.24)
        food_jar_lab = T("extra food", size=28, color=AMBER, weight=BOLD).next_to(j_food, DOWN, buff=0.24)
        l_lab = T("usual liquid", size=26, color=USUAL, weight=BOLD).next_to(disp_l, UP, buff=0.16)
        r_lab = T("fresh liquid", size=26, color=WATER, weight=BOLD).next_to(disp_r, UP, buff=0.16)
        stream_l = Line(disp_l.get_bottom(), j_ctrl.water.get_top() + UP * 0.2, color=WATER, stroke_width=6)
        stream_r = Line(disp_r.get_bottom(), j_food.water.get_top() + UP * 0.2, color=WATER, stroke_width=6)
        stream_l.layout_ok = True
        stream_r.layout_ok = True
        self.play(FadeOut(dp), run_time=0.32)
        self.play(
            FadeIn(bench), FadeIn(j_ctrl), FadeIn(j_food),
            FadeIn(ctrl_jar_lab), FadeIn(food_jar_lab),
            FadeIn(disp_l), FadeIn(disp_r), FadeIn(disp_r_food),
            FadeIn(l_lab), FadeIn(r_lab),
            run_time=0.55,
        )
        self.play(
            Create(stream_l), Create(stream_r),
            disp_r_food.animate.move_to(j_food.water.get_center()),
            run_time=0.75,
        )
        self.play(FadeOut(stream_l), FadeOut(stream_r), FadeOut(disp_r_food), run_time=0.32)

        self.at("chemistry")
        chem_bar = RoundedRectangle(corner_radius=0.10, width=0.36, height=1.75,
                                    stroke_color=WATER, stroke_width=2.8, fill_opacity=0.12).move_to([3.50, -0.85, 0])
        chem_bar.layout_ok = True
        chem_level = ValueTracker(0.48)
        chem_fill = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.06, width=0.24, height=max(0.15, 1.55 * chem_level.get_value()),
            stroke_width=0, fill_color=WATER, fill_opacity=0.85,
        ).move_to([3.50, chem_bar.get_bottom()[1] + 0.1 + 1.55 * chem_level.get_value() / 2, 0]))
        chem_q = T("?", size=40, color=GOLD, weight=BOLD).next_to(chem_bar, UP, buff=0.14)
        chem_lab = T("chemistry\nmay change", size=24, color=WATER, weight=BOLD).next_to(chem_bar, RIGHT, buff=0.22)
        self.play(FadeIn(chem_bar), FadeIn(chem_fill), FadeIn(chem_q), FadeIn(chem_lab), run_time=0.52)
        self.play(chem_level.animate.set_value(0.82), run_time=0.55)
        self.play(chem_level.animate.set_value(0.32), run_time=0.50)

        self.at("affecting growth")
        dot_arr = DashedLine([3.70, -1.65, 0], [4.95, -2.15, 0], color=GOLD, stroke_width=3.5, dash_length=0.12)
        dot_arr.layout_ok = True
        gr_lab = T("growth ?", size=26, color=CELL, weight=BOLD).move_to([5.10, -2.72, 0])
        self.play(Create(dot_arr), FadeIn(gr_lab), run_time=0.58)
        self.finish()


class S12GradControl(SpokenScene):
    """Source jar divides into 3 groups of 5 jars (no random tags) -> 3-column vertical dot plot matching College."""

    def construct(self):
        badge = level_badge(3)
        stag = corner_schematic()

        # Mixed pond-water source jar in the left third
        src = make_jar(width=1.45, height=1.85, outline_color=USUAL, fill_level=0.80,
                       n_cells=11, n_food=4, seed=169, cell_radius=0.058, food_radius=0.030)
        src.move_to([-4.95, -0.55, 0])
        attach_drift(src.cells, src, seed=170, speed=0.24)
        src_lab = T("pond water", size=22, color=WATER, weight=BOLD).next_to(src, DOWN, buff=0.18)

        # Three rows of 5 independent jars each (15 total)
        row_specs = [
            ("usual control", USUAL, 1.48, 3, 171),
            ("liquid only", WATER, -0.45, 3, 181),
            ("extra food", AMBER, -2.38, 8, 191),
        ]
        groups = VGroup()
        heads = VGroup()
        for label_txt, col, ry, nf, sd in row_specs:
            h = T(label_txt, size=24, color=col, weight=BOLD).move_to([-2.72, ry, 0])
            heads.add(h)
            row = VGroup()
            for c in range(5):
                j = make_jar(width=0.90, height=1.08, outline_color=col, fill_level=0.72,
                             n_cells=5, n_food=nf, seed=sd + c, cell_radius=0.042, food_radius=0.024, stroke_width=2.5)
                j.move_to([-0.92 + c * 1.42, ry, 0])
                attach_drift(j.cells, j, seed=sd + 20 + c, speed=0.20)
                row.add(j)
            groups.add(row)

        self.add(badge, src, src_lab, heads[0], heads[2], groups[0], groups[2], stag)

        self.at("give another group")
        # Introduce 'liquid only' row with equal BLUE portions from source
        self.play(
            FadeIn(heads[1], shift=RIGHT * 0.15),
            LaggedStart(*[FadeIn(j, scale=0.84) for j in groups[1]], lag_ratio=0.08),
            run_time=1.0,
        )

        self.at("without extra food")
        hl_liq = SurroundingRectangle(groups[1], color=WATER, stroke_width=3.2, buff=0.10, corner_radius=0.1)
        hl_liq.layout_ok = True
        self.play(Create(hl_liq), run_time=0.55)
        self.play(FadeOut(hl_liq), run_time=0.35)

        self.at("no effect")
        # Replace jars with single large 3-column vertical bar-with-points dot plot (0, 50, 100, 150)
        dp3 = build_dot_plot(
            [
                {"label": "usual control", "values": DOT_CTRL, "color": USUAL},
                {"label": "liquid only", "values": DOT_LIQ_NO_EFF, "color": WATER, "outline_only": True},
                {"label": "extra food", "values": DOT_EXTRA_CLR, "color": AMBER},
            ],
            x0=-3.35, y0=-1.65, width=7.55, height=3.65,
            bar_w=1.05, dot_r=0.11, label_size=24, tick_size=22,
            show_ticks=True, show_y_title=True, show_subtitle=True,
            y_title_text="cells gained per 0.5 mL", subtitle_text="schematic example",
        )
        self.play(
            FadeOut(src), FadeOut(src_lab), FadeOut(groups), FadeOut(heads),
            run_time=0.35,
        )
        self.play(FadeIn(dp3, shift=UP * 0.1), run_time=0.8)

        self.at("consistently differ")
        # Keep usual control & extra food fixed; animate ONLY liquid-only dots, bar & mean line upward to 88..111
        liq_cx = dp3.col_xs[1]
        mean_new = float(np.mean(DOT_LIQ_MATTER))
        bh_new = mean_new * dp3.y_scale
        new_bar = Rectangle(
            width=1.05, height=bh_new,
            stroke_color=WATER, stroke_width=2.2, stroke_opacity=0.65,
            fill_color=WATER, fill_opacity=0.10,
        ).move_to([liq_cx, dp3.y0 + bh_new / 2, 0])
        new_bar.layout_ok = True
        new_ml = Line(
            [liq_cx - 1.05 * 0.54, dp3.y_of(mean_new), 0],
            [liq_cx + 1.05 * 0.54, dp3.y_of(mean_new), 0],
            color=WATER, stroke_width=4.0,
        )
        new_ml.layout_ok = True

        dot_anims = []
        for j, v_new in enumerate(DOT_LIQ_MATTER):
            d = dp3.dot_groups[1][j]
            dot_anims.append(d.animate.move_to([d.get_center()[0], dp3.y_of(v_new), 0]))

        self.play(
            ReplacementTransform(dp3.bars[1], new_bar),
            ReplacementTransform(dp3.mean_lines[1], new_ml),
            *dot_anims,
            run_time=1.05,
        )
        # Brief RED failed-check highlight in the open gap between usual control (60) and liquid only (88)
        gap_x = (dp3.col_xs[0] + dp3.col_xs[1]) / 2
        y_lo = dp3.y_of(60)
        y_hi = dp3.y_of(88)
        cap_lo = Line([gap_x - 0.32, y_lo, 0], [gap_x + 0.32, y_lo, 0], color=FAIL, stroke_width=2.6)
        cap_hi = Line([gap_x - 0.32, y_hi, 0], [gap_x + 0.32, y_hi, 0], color=FAIL, stroke_width=2.6)
        gap_arrow = DoubleArrow(
            [gap_x, y_lo + 0.02, 0], [gap_x, y_hi - 0.02, 0],
            color=FAIL, stroke_width=3.4, buff=0, tip_length=0.18,
            max_tip_length_to_length_ratio=0.35,
        )
        for m in (cap_lo, cap_hi, gap_arrow):
            m.layout_ok = True
        fail_lab = T("failed check:\nliquid effect", size=22, color=FAIL, weight=BOLD, line_spacing=1.05)
        fail_lab.move_to([dp3.col_xs[0] + 0.45, dp3.y_of(124), 0])
        fail_bg = RoundedRectangle(
            corner_radius=0.08, width=fail_lab.width + 0.28, height=fail_lab.height + 0.18,
            stroke_color=FAIL, stroke_width=2.2, fill_color=BG, fill_opacity=0.88,
        ).move_to(fail_lab.get_center())
        fail_bg.layout_ok = True
        fail_link = Line(
            [gap_x, fail_bg.get_bottom()[1], 0], [gap_x, y_hi + 0.04, 0],
            color=FAIL, stroke_width=2.0, stroke_opacity=0.75,
        )
        fail_link.layout_ok = True
        fail_group = VGroup(cap_lo, cap_hi, gap_arrow, fail_link, fail_bg, fail_lab)
        self.play(FadeIn(fail_group), run_time=0.45)

        self.at("judge food")
        # Clear RED highlight and draw crisp bracket uniting 'liquid only' and 'extra food' columns
        pair_group = VGroup(dp3.col_labels[1], dp3.col_labels[2])
        brk = Brace(pair_group, DOWN, buff=0.14, color=GOLD)
        brk.layout_ok = True
        brk_lab = T("compare these two", size=26, color=GOLD, weight=BOLD).next_to(brk, DOWN, buff=0.12)
        self.play(
            FadeOut(fail_group),
            Create(brk), FadeIn(brk_lab, shift=UP * 0.08),
            run_time=0.65,
        )
        self.finish()


class S13GradScope(SpokenScene):
    """Dimmed plate_pond.png behind real pond (right 2/3); compact lab bench (left 1/3); TEAL trace ends in '?'."""

    def construct(self):
        # Dimmed painted pond-edge plate across the scene with a darker scrim
        bg_plate = pond_plate(opacity=0.38, scrim_opacity=0.52)
        badge = level_badge(3)
        stag = corner_schematic()

        # Left third: compact schematic lab bench with steady jars under aligned lamp and thermometer icons
        bench = Line([-6.1, -2.00, 0], [-1.75, -2.00, 0], color=GREY, stroke_width=4)
        j_l = make_jar(width=1.22, height=1.36, outline_color=USUAL, fill_level=0.74,
                       n_cells=7, n_food=3, seed=204, cell_radius=0.052, food_radius=0.026, stroke_width=2.8)
        j_e = make_jar(width=1.22, height=1.36, outline_color=AMBER, fill_level=0.74,
                       n_cells=10, n_food=7, seed=205, cell_radius=0.052, food_radius=0.026, stroke_width=2.8)
        j_l.move_to([-4.95, -2.00 + j_l.height / 2, 0])
        j_e.move_to([-2.95, -2.00 + j_e.height / 2, 0])
        attach_drift(j_l.cells, j_l, seed=206, speed=0.20)
        attach_drift(j_e.cells, j_e, seed=207, speed=0.20)

        j_l_lab = T("control", size=22, color=USUAL, weight=BOLD).move_to([-4.95, -2.30, 0])
        j_e_lab = T("extra food", size=22, color=AMBER, weight=BOLD).move_to([-2.95, -2.30, 0])

        # Aligned lamp and thermometer icons positioned clearly above the jar lids
        lamp_icon = VGroup(
            Circle(radius=0.16, color=GOLD, stroke_width=2.2, fill_color=GOLD, fill_opacity=0.88).move_to([-4.95, 0.24, 0]),
            Line([-5.08, 0.02, 0], [-5.16, -0.12, 0], color=GOLD, stroke_width=2.2),
            Line([-4.95, 0.00, 0], [-4.95, -0.14, 0], color=GOLD, stroke_width=2.2),
            Line([-4.82, 0.02, 0], [-4.74, -0.12, 0], color=GOLD, stroke_width=2.2),
        )
        therm_icon = VGroup(
            RoundedRectangle(corner_radius=0.05, width=0.14, height=0.42,
                             stroke_color=TEXT, stroke_width=2.0, fill_opacity=0.12).move_to([-2.95, 0.18, 0]),
            Rectangle(width=0.07, height=0.22, stroke_width=0, fill_color=AMBER, fill_opacity=0.95).move_to([-2.95, 0.09, 0]),
            Circle(radius=0.08, color=AMBER, stroke_width=0, fill_color=AMBER, fill_opacity=1.0).move_to([-2.95, -0.04, 0]),
        )
        lab_lab = T("lab", size=30, color=USUAL, weight=BOLD).move_to([-3.95, -2.82, 0])

        # Vertical divider separating lab (left 1/3) and real pond (right 2/3)
        div_line = DashedLine([-1.55, -2.85, 0], [-1.55, 2.25, 0], color=GREY, stroke_width=2.4, dash_length=0.16)
        div_line.layout_ok = True

        # Crisp TEAL cell-count line trace over the lab bench ending sharply at the bench edge
        tr_ax_y = Line([-5.85, 0.78, 0], [-5.85, 1.62, 0], color=TEXT, stroke_width=2.6)
        tr_ax_x = Line([-5.85, 0.78, 0], [-1.75, 0.78, 0], color=TEXT, stroke_width=2.6)
        tr_ax_y.layout_ok = True
        tr_ax_x.layout_ok = True
        t_val = ValueTracker(0.0)
        trace = always_redraw(lambda: VMobject(stroke_color=CELL, stroke_width=4.8).set_points_as_corners([
            [-5.75 + t * 3.92, 0.90 + 0.58 * t, 0] for t in np.linspace(0, max(0.02, t_val.get_value()), 16)
        ]))

        # Right two-thirds: real pond overlays over plate_pond.png
        pond_frame = Rectangle(width=7.55, height=4.45, stroke_color=WATER, stroke_width=2.2,
                               stroke_opacity=0.65, fill_opacity=0).move_to([2.42, -0.42, 0])
        pond_frame.layout_ok = True
        pond_lab = T("real pond", size=30, color=WATER, weight=BOLD).move_to([2.42, 2.15, 0])

        # Gentle horizontal BLUE water-current wave lines and drifting AMBER food dots
        rng = np.random.default_rng(201)
        sun_phase = ValueTracker(0.0)

        def _make_current_wave(x_start, x_end, y_mid, amp, freq, phase_shift, opacity):
            xs = np.linspace(x_start, x_end, 28)
            pts = [[x, y_mid + amp * np.sin(freq * (x - x_start) + phase_shift), 0] for x in xs]
            m = VMobject(stroke_color=WATER, stroke_width=2.6, stroke_opacity=opacity)
            m.set_points_smoothly(pts)
            m.layout_ok = True
            return m

        currents = always_redraw(lambda: VGroup(
            _make_current_wave(-0.95, 2.15, -0.95, 0.09, 2.4, sun_phase.get_value() * 1.6, 0.50),
            _make_current_wave(1.45, 5.20, -1.55, 0.08, 2.1, sun_phase.get_value() * 1.3 + 1.4, 0.45),
            _make_current_wave(2.05, 5.65, -0.15, 0.07, 2.3, sun_phase.get_value() * 1.8 + 2.8, 0.42),
        ))

        p_food = VGroup(*[
            make_food_dot(0.06).move_to([rng.uniform(-0.9, 5.7), rng.uniform(-2.15, 1.25), 0])
            for _ in range(14)
        ])
        attach_drift(p_food, (-1.0, 5.8, -2.2, 1.35), seed=202, speed=0.28)

        # Soft layered shifting sunlight glows filtering down from the pond surface (no hard diagonal bars)
        def _soft_sun_fan(cx, top_w, bot_w, slant, phase):
            shimmer = 0.72 + 0.28 * np.sin(phase)
            layers = VGroup()
            for scale, op in ((1.0, 0.018), (0.68, 0.024), (0.40, 0.028)):
                tw = top_w * scale
                bw = bot_w * scale
                poly = Polygon(
                    [max(-1.30, cx - tw / 2), 1.76, 0],
                    [min(6.14, cx + tw / 2), 1.76, 0],
                    [min(6.14, cx + slant + bw / 2), -1.85, 0],
                    [max(-1.30, cx + slant - bw / 2), -1.85, 0],
                    stroke_width=0, fill_color=GOLD, fill_opacity=op * shimmer,
                )
                poly.layout_ok = True
                layers.add(poly)
            return layers

        sun_bands = always_redraw(lambda: VGroup(
            _soft_sun_fan(0.75 + 0.30 * np.sin(sun_phase.get_value()), 1.4, 2.6, -0.35, sun_phase.get_value()),
            _soft_sun_fan(3.55 + 0.35 * np.sin(sun_phase.get_value() + 1.8), 1.6, 3.0, -0.45, sun_phase.get_value() * 1.2 + 1.1),
        ))

        self.add(bg_plate, badge, div_line, bench, j_l, j_e, j_l_lab, j_e_lab,
                 lamp_icon, therm_icon, lab_lab,
                 tr_ax_y, tr_ax_x, trace, pond_frame, sun_bands, currents, p_food, pond_lab, stag)

        self.at("a clear result")
        self.play(t_val.animate.set_value(1.0), run_time=1.35)

        self.at("real ponds")
        self.play(sun_phase.animate.set_value(TAU * 0.65), run_time=2.2, rate_func=linear)

        self.at("outside the lab")
        # Dashed line extending from the lab trace toward the pond ending in a large bold '?'
        ext = DashedLine([-1.78, 1.48, 0], [0.25, 1.48, 0], color=GOLD, stroke_width=4.2, dash_length=0.16)
        ext.layout_ok = True
        q = T("?", size=58, color=GOLD, weight=BOLD).move_to([0.78, 1.48, 0])
        self.play(Create(ext), FadeIn(q, scale=0.82), run_time=0.65)
        # Hold the lab-vs-pond comparison steadily so the limit breathes
        self.finish()


class S15Close(SpokenScene):
    """Corner ladder grows into full HopLadder on the left; matched jars on the right; fill 4 rungs on cues."""

    def construct(self):
        badge = level_badge(3)
        stag = corner_schematic()

        # Matched comparison jars on the right half
        r_ext = VGroup(*[
            make_jar(width=0.98, height=1.18, outline_color=AMBER, fill_level=0.74,
                     n_cells=8, n_food=8, seed=220 + i, cell_radius=0.044, food_radius=0.025, stroke_width=2.8)
            for i in range(3)
        ]).arrange(RIGHT, buff=0.22).move_to([3.85, 0.65, 0])
        r_liq = VGroup(*[
            make_jar(width=0.98, height=1.18, outline_color=WATER, fill_level=0.74,
                     n_cells=5, n_food=3, seed=230 + i, cell_radius=0.044, food_radius=0.025, stroke_width=2.8)
            for i in range(3)
        ]).arrange(RIGHT, buff=0.22).move_to([3.85, -1.35, 0])
        for idx, j in enumerate((*r_ext, *r_liq)):
            attach_drift(j.cells, j, seed=240 + idx, speed=0.22)

        h_ext = T("extra food", size=28, color=AMBER, weight=BOLD).next_to(r_ext, UP, buff=0.18)
        h_liq = T("liquid only", size=28, color=WATER, weight=BOLD).next_to(r_liq, UP, buff=0.18)
        self.add(badge, r_ext, r_liq, h_ext, h_liq, stag)

        # Full HopLadder on the left half
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3, x=-5.65, y_bottom=-2.45, spacing=1.35, text_w=5.8, hex_h=0.68,
            level_size=22, title_size=24, note_size=22,
        )

        # Swap cleanly from corner badge to full ladder without smearing morphing text labels
        self.at("by")
        f0 = lad.fill(0, "Small communities in jars")
        self.play(FadeOut(badge), run_time=0.20)
        self.play(FadeIn(lad, scale=0.94), FadeIn(f0), run_time=0.45)

        self.at("small")
        f1 = lad.fill(1, "Change conditions and replicate")
        self.play(FadeIn(f1, shift=RIGHT * 0.15), run_time=0.5)

        self.at("under")
        f2 = lad.fill(2, "Compare changes in cell counts")
        self.play(FadeIn(f2, shift=RIGHT * 0.15), run_time=0.5)

        self.at("conditions")
        f3 = lad.fill(3, "Control for hidden differences")
        self.play(FadeIn(f3, shift=RIGHT * 0.15), run_time=0.5)
        self.finish()


class S16End(EndCard):
    LINE = "By comparing small communities under matched conditions,\nmicrocosms help show what makes them change."
