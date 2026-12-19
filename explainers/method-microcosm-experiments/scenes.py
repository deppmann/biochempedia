"""Laboratory Microcosms — STEMhop ladder explainer film (17 scenes).

COLOUR MAP (one colour per concept, kept identical across every scene):
    BLUE  (#58C4DD) = liquid (pond water, culture liquid, fresh liquid, liquid-only group outline/heading)
    TEAL  (#3FB8C0) = microbial cells and cell counts / change bars
    AMBER (#E89B3C) = food dots and the extra-food group outline/heading
    TEXT  (#E8EAF0) = white, the usual-food control group outline/heading & high-contrast labels
    RED   (#FC6255) = ONLY for a failed check (liquid-only differing from usual-food control)
    GOLD  (#D4A843) = HopLadder active rung, level name, TitleCard rule, countdown ring
    GREY  (#8B93A1) = neutral structural lines (bench, microscope frame, predator-prey traces)

ONE WORLD CARRIED THROUGH THE FILM:
    A schematic pond cross-section feeds a source pond-water jar on a dark lab bench.
    From that source jar, equal portions are divided into replicate microcosm jars holding
    drifting TEAL microbial cells in translucent BLUE water with AMBER food dots.
    The jars become common-scale horizontal change bars for the College prediction/answer,
    zoom back to the two equal-volume dose dispensers and a three-group bench for Graduate,
    then zoom back out beside the original pond before closing with the full HopLadder.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
    s00_g7_hook       : Pond water cross-section fills a sample jar; camera zooms into suspended TEAL cells;
                        sunlight rays & AMBER food dot counts vary via ValueTracker while cell count stays fixed.
    s02_g7_model      : Two schematic garden plots appear and one is watered; crossfade into two separate jars;
                        TEAL cells actually divide once (binary fission); stir bar swirls source jar and transfers
                        equal portions with fixed-seed mixed shapes into both jars.
    s03_hs_comparison : Hex hops Grade 7 -> High school; two dispensers pour equal BLUE volumes (one carrying
                        extra AMBER food dots); matched lamp brightness, thermometer bars, and water meniscus
                        align one overlay at a time.
    s04_hs_replicates : Two identically treated jars grow to slightly different fixed-seed cell counts; rewinds
                        to source jar filling 8 independent jars; shuffled AMBER/white tags drawn from fixed-seed
                        permutation attach and sort jars into 'extra food' and 'control' rows.
    s05_hs_uses       : On the carried bench, three small schematic objects pop in one per clause: competing
                        cell shapes in a tube, shifting inherited marker proportions across generations, and a
                        disturbance-recovery trace.
    s06_col_counts    : Hex hops High school -> College; zoom onto one jar, stir bar swirls cells, pipette
                        transfers measured BLUE drop into rectangular counting chamber; schematic microscope
                        swaps to magnified chamber where each living TEAL cell is ringed once while a live
                        'cells per sample' bar grows unit by unit (AMBER dots ignored); expands to all start bars.
    s07_col_change    : Carried start bars; unnumbered time arrow advances while cells divide; later bars grow
                        on same scale; one-jar subtraction slides common start length out so remaining 'change'
                        length drops to zero; expands to all 8 individual change bars computed as later - start.
    s08_col_predict   : Carried common-scale change bars with overlapping gains and drifting TEAL cells in
                        companion mini-jars; question 'Did extra food help?' frames beneath.
    s10_col_answer    : Extra-food then control bars highlight in sequence; both groups align on a common
                        baseline to reveal overlap; question swaps to 'No clear evidence'; final sentence
                        replaces plot with outlined hypothetical 'If food helped' plot.
    s11_grad_hidden   : Hex hops College -> Graduate; outlined 'If food helped' plot swaps to close-up of
                        'usual liquid' and 'fresh liquid' dispensers pouring equal BLUE volumes; qualitative
                        chemistry indicator shifts with '?' and dotted arrow toward cell-count change.
    s12_grad_control  : Source jar fills 12 independent jars sorted into 3 groups (usual-food control,
                        liquid only, extra food); transforms to common-scale 3-row change plot; 'no effect'
                        aligns both controls, 'consistently differ' transforms to shifted liquid-only bars with
                        brief RED failed-match mark; final sentence brackets extra food vs liquid only.
    s13_grad_scope    : Bench zooms out beside the living pond cross-section; pond lighting & AMBER food drift;
                        TEAL cell-count trace runs over the jars and ends at bench edge with dotted '?' extension.
    s14_grad_enabled  : Three brief schematic objects pop in one per phrase: competitive exclusion tube (one
                        species rises as other falls), orange-array spatial barriers with finite neutral
                        predator-prey cycle traces, and evolving algal marker vessel with short cycle trace.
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

# ------------------------------------------------------------------ Consistent schematic data (never shown as numbers)
START_EXTRA = [4, 5, 4, 5]
START_CTRL = [5, 4, 5, 4]
LATER_EXTRA = [10, 12, 9, 11]
LATER_CTRL = [11, 9, 12, 10]
CHANGE_EXTRA = [l - s for l, s in zip(LATER_EXTRA, START_EXTRA)]   # [6, 7, 5, 6]
CHANGE_CTRL = [l - s for l, s in zip(LATER_CTRL, START_CTRL)]      # [6, 5, 7, 6]

HYP_EXTRA = [10, 11, 9, 10]
HYP_CTRL = [5, 4, 6, 5]

CTRL_NO_EFF = [5, 6, 4, 5]
LIQ_NO_EFF = [5, 5, 6, 4]
EXT_NO_EFF = [10, 11, 9, 10]

CTRL_LIQ_MAT = [4, 3, 5, 4]
LIQ_LIQ_MAT = [7, 8, 7, 8]
EXT_LIQ_MAT = [11, 10, 12, 11]

BENCH_Y = -2.35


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
    """Opening hook: schematic pond cross-section, sample jar fills, zoom to cells, sun & food vary."""

    def construct(self):
        # Pond cross-section filling most of the frame
        sky = Rectangle(width=12.6, height=1.8, stroke_width=0, fill_color="#1A2636", fill_opacity=0.55)
        sky.move_to([0, 2.5, 0])
        water_bg = Rectangle(width=12.6, height=4.4, stroke_color=WATER, stroke_width=2.5,
                             fill_color=WATER, fill_opacity=0.18)
        water_bg.move_to([0, -0.6, 0])
        surface = Line([-6.3, 1.6, 0], [6.3, 1.6, 0], color=WATER, stroke_width=4.0)
        bed = Rectangle(width=12.6, height=0.55, stroke_width=0, fill_color="#2A2622", fill_opacity=0.85)
        bed.move_to([0, -3.05, 0])
        for m in (sky, water_bg, surface, bed):
            m.layout_ok = True

        # Pond cells and food
        rng = np.random.default_rng(11)
        pond_cells = VGroup()
        for i in range(28):
            c = make_cell(i, radius=rng.uniform(0.08, 0.13))
            c.move_to([rng.uniform(-5.6, 5.6), rng.uniform(-2.4, 1.25), 0])
            c.rotate(rng.uniform(-1.0, 1.0))
            pond_cells.add(c)
        attach_drift(pond_cells, (-5.7, 5.7, -2.5, 1.3), seed=12, speed=0.32)

        pond_food = VGroup()
        for _ in range(18):
            f = make_food_dot(radius=0.055)
            f.move_to([rng.uniform(-5.6, 5.6), rng.uniform(-2.4, 1.25), 0])
            pond_food.add(f)
        attach_drift(pond_food, (-5.7, 5.7, -2.5, 1.3), seed=13, speed=0.22)

        # Sun rays whose brightness varies during the question (kept clear of Grade 7 badge box x -6.3..-3.6)
        sun_val = ValueTracker(0.55)
        sun_disk = Circle(radius=0.42, color=GOLD, stroke_width=0, fill_color=GOLD, fill_opacity=0.85)
        sun_disk.move_to([-1.45, 2.75, 0])
        rays = always_redraw(lambda: VGroup(*[
            Line(
                sun_disk.get_center() + np.array([np.cos(a) * 0.52, np.sin(a) * 0.52, 0]),
                sun_disk.get_center() + np.array([np.cos(a) * (0.85 + 0.95 * sun_val.get_value()),
                                                  np.sin(a) * (0.85 + 0.95 * sun_val.get_value()), 0]),
                color=GOLD, stroke_width=3.5, stroke_opacity=0.35 + 0.65 * sun_val.get_value(),
            )
            for a in np.linspace(-2.15, -0.45, 5)
        ]))
        sun_disk.layout_ok = True

        # Sample jar on the right that fills with pond water
        jar = make_jar(width=2.1, height=2.55, outline_color=USUAL, fill_level=0.76,
                       n_cells=10, n_food=5, seed=19, cell_radius=0.085, food_radius=0.048)
        jar.move_to([3.4, -0.45, 0])
        attach_drift(jar.cells, jar, seed=21, speed=0.28)
        attach_drift(jar.foods, jar, seed=22, speed=0.18, pad=0.08)

        badge = level_badge(0)
        stag = corner_schematic()
        self.add(sky, water_bg, surface, bed, pond_food, pond_cells, sun_disk, rays, stag)
        self.play(FadeIn(badge, shift=UP * 0.15), FadeIn(jar, shift=DOWN * 0.25), run_time=0.9)

        self.at("tiny organisms")
        # Emphasize the cells suspended inside the jar with a subtle zoom frame
        zoom_box = RoundedRectangle(corner_radius=0.18, width=2.4, height=2.4,
                                    stroke_color=CELL, stroke_width=3.5, fill_opacity=0)
        zoom_box.move_to(jar.water.get_center())
        zoom_box.layout_ok = True
        lab_org = T("tiny organisms", size=30, color=CELL, weight=BOLD)
        lab_org.next_to(jar, LEFT, buff=0.45).shift(UP * 0.5)
        self.play(Create(zoom_box), FadeIn(lab_org, shift=RIGHT * 0.15), run_time=0.6)

        self.at("how can")
        qmark = T("?", size=96, color=GOLD, weight=BOLD)
        qmark.next_to(jar, RIGHT, buff=0.35).shift(UP * 0.4)
        self.play(FadeOut(lab_org), FadeOut(zoom_box), FadeIn(qmark, scale=0.8), run_time=0.55)

        self.at("which conditions")
        # Vary sunlight and amber food visibility (cell count stays fixed!)
        lab_light = T("light?", size=30, color=GOLD, weight=BOLD).move_to([0.25, 2.55, 0])
        lab_food = T("food?", size=30, color=AMBER, weight=BOLD).move_to([-2.0, 0.85, 0])
        self.play(
            sun_val.animate.set_value(1.0),
            FadeIn(lab_light),
            run_time=0.75,
        )
        self.play(
            sun_val.animate.set_value(0.25),
            pond_food.animate.set_opacity(0.30),
            FadeIn(lab_food),
            run_time=0.85,
        )
        self.play(
            sun_val.animate.set_value(0.85),
            pond_food.animate.set_opacity(1.0),
            run_time=0.85,
        )
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Laboratory Microcosms"


class S02G7Model(SpokenScene):
    """Test gardens analogy -> two separate jars -> cells divide once -> stir & divide pond water."""

    def construct(self):
        badge = level_badge(0)
        stag = corner_schematic()

        # Carried source pond-water jar on the left
        src_jar = make_jar(width=2.0, height=2.55, outline_color=USUAL, fill_level=0.78,
                           n_cells=12, n_food=5, seed=31, cell_radius=0.08, food_radius=0.045)
        src_jar.move_to([-4.35, -0.55, 0])
        attach_drift(src_jar.cells, src_jar, seed=32, speed=0.25)
        attach_drift(src_jar.foods, src_jar, seed=33, speed=0.16, pad=0.08)
        bench = Line([-6.2, BENCH_Y, 0], [6.2, BENCH_Y, 0], color=GREY, stroke_width=3.5)
        src_lab = T("pond water", size=28, color=WATER, weight=BOLD).next_to(src_jar, DOWN, buff=0.25)
        src_jar.move_to([-4.35, BENCH_Y + src_jar.height / 2, 0])
        src_lab.next_to(src_jar, DOWN, buff=0.22)

        self.add(badge, bench, src_jar, src_lab, stag)

        # Two small schematic garden plots with seedlings
        def make_plot(cx, cy):
            soil = RoundedRectangle(corner_radius=0.12, width=2.3, height=1.7,
                                    stroke_color=TEXT, stroke_width=2.5, fill_color="#3A2D22", fill_opacity=0.85)
            soil.move_to([cx, cy, 0])
            plants = VGroup()
            for row in (-0.42, 0.0, 0.42):
                for col in (-0.65, 0.0, 0.65):
                    stem = Line([cx + col, cy + row - 0.12, 0], [cx + col, cy + row + 0.08, 0],
                                color=GREEN, stroke_width=3)
                    leaf = Dot([cx + col, cy + row + 0.12, 0], radius=0.08, color=GREEN)
                    plants.add(VGroup(stem, leaf))
            return VGroup(soil, plants)

        self.at("test gardens")
        plot_l = make_plot(0.45, -0.55)
        plot_r = make_plot(3.85, -0.55)
        garden_lab = T("test gardens", size=30, color=GREEN, weight=BOLD).move_to([2.15, 1.0, 0])
        self.play(FadeIn(plot_l, shift=UP * 0.15), FadeIn(plot_r, shift=UP * 0.15), FadeIn(garden_lab), run_time=0.8)

        # BLUE water stream waters just one plot
        stream = DashedLine([0.45, 0.85, 0], [0.45, 0.25, 0], color=WATER, stroke_width=5, dash_length=0.14)
        droplet = Dot([0.45, 0.85, 0], radius=0.09, color=WATER)
        self.play(Create(stream), droplet.animate.move_to([0.45, 0.15, 0]), run_time=0.9)
        self.play(FadeOut(stream), FadeOut(droplet), run_time=0.35)

        self.at("each holds a")
        # Crossfade plots into two large separate microcosm jars
        jar_l = make_jar(width=2.15, height=2.55, outline_color=USUAL, fill_level=0.76,
                         n_cells=6, n_food=4, seed=41, cell_radius=0.085, food_radius=0.045)
        jar_r = make_jar(width=2.15, height=2.55, outline_color=USUAL, fill_level=0.76,
                         n_cells=6, n_food=4, seed=42, cell_radius=0.085, food_radius=0.045)
        jar_l.move_to([0.45, BENCH_Y + jar_l.height / 2, 0])
        jar_r.move_to([3.85, BENCH_Y + jar_r.height / 2, 0])
        jar_lab = T("separate jars", size=30, color=USUAL, weight=BOLD).move_to([2.15, 1.15, 0])
        self.play(
            FadeOut(plot_l), FadeOut(plot_r), FadeOut(garden_lab),
            FadeIn(jar_l, scale=0.95), FadeIn(jar_r, scale=0.95), FadeIn(jar_lab),
            run_time=0.9,
        )
        attach_drift(jar_l.cells, jar_l, seed=43, speed=0.24)
        attach_drift(jar_r.cells, jar_r, seed=44, speed=0.24)

        self.at("manage separately")
        br_l = SurroundingRectangle(jar_l.body, color=USUAL, stroke_width=2.8, buff=0.14, corner_radius=0.16)
        br_r = SurroundingRectangle(jar_r.body, color=USUAL, stroke_width=2.8, buff=0.14, corner_radius=0.16)
        br_l.layout_ok = True
        br_r.layout_ok = True
        self.play(Create(br_l), Create(br_r), run_time=0.65)
        self.play(FadeOut(br_l), FadeOut(br_r), run_time=0.45)

        self.at("multiply fast")
        # Each jar: a few TEAL cells actually divide into daughter cells
        div_lab = T("cells divide", size=30, color=CELL, weight=BOLD)
        self.play(swap(jar_lab, div_lab.move_to(jar_lab.get_center()), run_time=0.45))
        new_daughters = []
        for j, sd in ((jar_l, 51), (jar_r, 52)):
            for idx in range(3):
                parent = j.cells[idx]
                daughter = make_cell(idx, radius=0.085)
                daughter.move_to(parent.get_center())
                j.cells.add(daughter)
                new_daughters.append((daughter, parent.get_center() + RIGHT * 0.22 + UP * (0.12 if idx % 2 else -0.12)))
        self.play(*[d.animate.move_to(pos) for d, pos in new_daughters], run_time=1.0)
        attach_drift(jar_l.cells, jar_l, seed=53, speed=0.26)
        attach_drift(jar_r.cells, jar_r, seed=54, speed=0.26)

        self.at("mix the pond")
        # Stir bar swirls the source jar
        stir_lab = T("mix & divide", size=30, color=WATER, weight=BOLD).move_to([2.15, 2.35, 0])
        stir_bar = RoundedRectangle(corner_radius=0.05, width=0.72, height=0.12,
                                    stroke_width=0, fill_color=TEXT, fill_opacity=0.9)
        stir_bar.move_to(src_jar.water.get_bottom() + UP * 0.22)
        swirl = Arc(radius=0.45, start_angle=0, angle=PI * 1.6, color=WATER, stroke_width=4)
        swirl.move_to(src_jar.water.get_center())
        swirl.layout_ok = True
        self.play(swap(div_lab, stir_lab, run_time=0.4), FadeIn(stir_bar), Create(swirl), run_time=0.7)
        self.play(
            Rotate(swirl, angle=TAU, about_point=src_jar.water.get_center()),
            Rotate(stir_bar, angle=PI, about_point=stir_bar.get_center()),
            run_time=1.1,
        )

        self.at("divide it")
        # Arching pour paths transfer equal portions from the mixed source jar into both jars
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

        def make_portion():
            drop = Circle(radius=0.18, color=WATER, stroke_width=2.2, fill_color=WATER, fill_opacity=0.45)
            c_a = make_cell(0, radius=0.045).move_to(drop.get_center() + LEFT * 0.055 + UP * 0.04)
            c_b = make_cell(1, radius=0.045).move_to(drop.get_center() + RIGHT * 0.055 + DOWN * 0.04)
            g = VGroup(drop, c_a, c_b)
            g.layout_ok = True
            return g

        portion1 = make_portion().move_to(s_top)
        portion2 = make_portion().move_to(s_top)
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
        sim_lab = T("similar start", size=30, color=CELL, weight=BOLD).move_to(stir_lab.get_center())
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
    """Two alike jars differ by chance -> rewind to source -> fill 8 replicates -> random group assignment."""

    def construct(self):
        badge = level_badge(1)
        stag = corner_schematic()
        bench = Line([-6.2, BENCH_Y, 0], [6.2, BENCH_Y, 0], color=GREY, stroke_width=3.5)

        j1 = make_jar(width=2.1, height=2.5, outline_color=USUAL, fill_level=0.74,
                      n_cells=7, n_food=4, seed=71, cell_radius=0.085, food_radius=0.044)
        j2 = make_jar(width=2.1, height=2.5, outline_color=USUAL, fill_level=0.74,
                      n_cells=12, n_food=4, seed=72, cell_radius=0.085, food_radius=0.044)
        j1.move_to([-2.1, BENCH_Y + j1.height / 2, 0])
        j2.move_to([2.1, BENCH_Y + j2.height / 2, 0])
        attach_drift(j1.cells, j1, seed=73, speed=0.24)
        attach_drift(j2.cells, j2, seed=74, speed=0.24)

        self.add(badge, bench, j1, j2, stag)

        self.at("grow differently")
        chance_lab = T("same treatment, different growth", size=28, color=CELL, weight=BOLD).move_to([0.4, 1.35, 0])
        self.play(FadeIn(chance_lab, shift=UP * 0.12), run_time=0.55)

        self.at("make several")
        # Clear pair and show source jar filling 8 independent jars
        src = make_jar(width=1.7, height=2.05, outline_color=USUAL, fill_level=0.80,
                       n_cells=12, n_food=5, seed=75, cell_radius=0.068, food_radius=0.036)
        src.move_to([-4.65, -0.35, 0])
        attach_drift(src.cells, src, seed=76, speed=0.26)
        rep_jars = VGroup()
        for i in range(8):
            rj = make_jar(width=1.08, height=1.28, outline_color=USUAL, fill_level=0.72,
                          n_cells=5 + (i % 2), n_food=2, seed=80 + i, cell_radius=0.052, food_radius=0.028, stroke_width=2.6)
            col = i % 4
            row = i // 4
            rj.move_to([-1.5 + col * 1.88, 0.25 - row * 1.85, 0])
            attach_drift(rj.cells, rj, seed=90 + i, speed=0.22)
            rep_jars.add(rj)
        self.play(
            FadeOut(j1), FadeOut(j2), FadeOut(chance_lab), FadeOut(bench),
            FadeIn(src, shift=RIGHT * 0.2),
            LaggedStart(*[FadeIn(rj, scale=0.85) for rj in rep_jars], lag_ratio=0.09),
            run_time=1.3,
        )

        self.at("replicates")
        rep_lab = T("replicates", size=32, color=USUAL, weight=BOLD).move_to([1.3, 1.95, 0])
        self.play(FadeIn(rep_lab, shift=UP * 0.12), run_time=0.45)

        self.at("at random")
        # Fixed-seed random assignment of 4 extra-food and 4 control tags
        rng = np.random.default_rng(7)
        assignments = np.array(["extra"] * 4 + ["control"] * 4)
        rng.shuffle(assignments)

        tags = VGroup()
        for idx, (rj, kind) in enumerate(zip(rep_jars, assignments)):
            col = AMBER if kind == "extra" else USUAL
            txt = "extra" if kind == "extra" else "control"
            tg = boxed_label(txt, color=col, size=22, pad=0.14, stroke=2.0, fill_opacity=0.22)
            tg.next_to(rj, UP if idx < 4 else DOWN, buff=0.12)
            tags.add(tg)

        self.play(LaggedStart(*[FadeIn(tg, scale=0.75) for tg in tags], lag_ratio=0.07), run_time=0.85)
        self.play(FadeOut(src), FadeOut(tags), run_time=0.35)

        # Sort jars into their assigned top ('extra food') and bottom ('control') rows
        # Pause cell updaters during the move, then resume inside the new live jar bounds.
        extra_idx = [i for i, k in enumerate(assignments) if k == "extra"]
        ctrl_idx = [i for i, k in enumerate(assignments) if k == "control"]
        move_anims = []
        for slot, idx in enumerate(extra_idx):
            rep_jars[idx].cells.clear_updaters()
            move_anims.append(rep_jars[idx].animate.move_to(np.array([-1.5 + slot * 1.88, 0.25, 0])))
        for slot, idx in enumerate(ctrl_idx):
            rep_jars[idx].cells.clear_updaters()
            move_anims.append(rep_jars[idx].animate.move_to(np.array([-1.5 + slot * 1.88, -1.60, 0])))

        self.play(*move_anims, run_time=1.0)
        for idx in extra_idx:
            attach_drift(rep_jars[idx].cells, rep_jars[idx], seed=90 + idx, speed=0.22)
        for idx in ctrl_idx:
            attach_drift(rep_jars[idx].cells, rep_jars[idx], seed=90 + idx, speed=0.22)

        color_anims = []
        for idx in extra_idx:
            color_anims.append(rep_jars[idx].body.animate.set_stroke(AMBER, 3.0))
            color_anims.append(rep_jars[idx].rim.animate.set_stroke(AMBER, 2.8))
        for idx in ctrl_idx:
            color_anims.append(rep_jars[idx].body.animate.set_stroke(USUAL, 2.8))
            color_anims.append(rep_jars[idx].rim.animate.set_stroke(USUAL, 2.6))

        extra_head = T("extra food", size=30, color=AMBER, weight=BOLD).move_to([-3.85, 0.25, 0])
        ctrl_head = T("control", size=30, color=USUAL, weight=BOLD).move_to([-3.85, -1.60, 0])
        self.play(*color_anims, FadeIn(extra_head), FadeIn(ctrl_head), run_time=0.45)
        self.finish()


class S05HsUses(SpokenScene):
    """Carried jars on bench; three brief schematic objects pop in one per clause (no people)."""

    def construct(self):
        badge = level_badge(1)
        stag = corner_schematic()

        # Carried two-row jar array kept large on the left/centre
        jars = VGroup()
        for r, col in enumerate((AMBER, USUAL)):
            for c in range(4):
                j = make_jar(width=1.05, height=1.22, outline_color=col, fill_level=0.72,
                             n_cells=6, n_food=4 if r == 0 else 2, seed=100 + r * 4 + c,
                             cell_radius=0.05, food_radius=0.028, stroke_width=2.6)
                j.move_to([-2.75 + c * 1.45, 0.35 - r * 1.75, 0])
                attach_drift(j.cells, j, seed=110 + r * 4 + c, speed=0.22)
                jars.add(j)

        extra_head = T("extra food", size=28, color=AMBER, weight=BOLD).move_to([-4.85, 0.35, 0])
        ctrl_head = T("control", size=28, color=USUAL, weight=BOLD).move_to([-4.85, -1.40, 0])
        self.add(badge, extra_head, ctrl_head, jars, stag)

        cx, cy = 4.25, -0.35

        # 1. Ecologists: sample tube with two distinct cell shapes
        self.at("ecologists")
        tube1 = RoundedRectangle(corner_radius=0.25, width=1.15, height=2.25,
                                 stroke_color=TEXT, stroke_width=3, fill_color=WATER, fill_opacity=0.18).move_to([cx, cy, 0])
        s1a = VGroup(*[Circle(radius=0.11, color=CELL_EDGE, stroke_width=1.5, fill_color=CELL, fill_opacity=0.92).move_to([cx - 0.22, cy - 0.5 + i * 0.42, 0]) for i in range(3)])
        s1b = VGroup(*[Square(side_length=0.20, color=TEXT, stroke_width=1.5, fill_color=AMBER, fill_opacity=0.92).move_to([cx + 0.22, cy - 0.4 + i * 0.42, 0]) for i in range(2)])
        lab1 = T("ecologist", size=28, color=TEXT, weight=BOLD).next_to(tube1, DOWN, buff=0.25)
        obj1 = VGroup(tube1, s1a, s1b, lab1)
        self.play(FadeIn(obj1, scale=0.88), run_time=0.45)

        # 2. Evolutionary biologists: two inherited markers shifting across generations
        self.at("evolutionary biologists")
        tube2 = RoundedRectangle(corner_radius=0.25, width=1.15, height=2.25,
                                 stroke_color=TEXT, stroke_width=3, fill_color=WATER, fill_opacity=0.18).move_to([cx, cy, 0])
        dots_gen1 = VGroup(
            Dot([cx - 0.2, cy - 0.72, 0], radius=0.09, color=CELL),
            Dot([cx + 0.0, cy - 0.72, 0], radius=0.09, color=AMBER),
            Dot([cx + 0.2, cy - 0.72, 0], radius=0.09, color=CELL),
        )
        dots_gen2 = VGroup(
            Dot([cx - 0.2, cy - 0.05, 0], radius=0.09, color=AMBER),
            Dot([cx + 0.0, cy - 0.05, 0], radius=0.09, color=AMBER),
            Dot([cx + 0.2, cy - 0.05, 0], radius=0.09, color=CELL),
        )
        dots_gen3 = VGroup(
            Dot([cx - 0.2, cy + 0.62, 0], radius=0.09, color=AMBER),
            Dot([cx + 0.0, cy + 0.62, 0], radius=0.09, color=AMBER),
            Dot([cx + 0.2, cy + 0.62, 0], radius=0.09, color=AMBER),
        )
        lab2 = T("evolutionary\nbiologist", size=26, color=TEXT, weight=BOLD).next_to(tube2, DOWN, buff=0.22)
        obj2 = VGroup(tube2, dots_gen1, dots_gen2, dots_gen3, lab2)
        self.play(FadeOut(obj1), run_time=0.22)
        self.play(FadeIn(obj2, scale=0.92), run_time=0.28)

        # 3. Environmental scientists: vial beside a trace falling at disturbance and recovering
        self.at("environmental scientists")
        vial = RoundedRectangle(corner_radius=0.12, width=0.58, height=1.25,
                                stroke_color=TEXT, stroke_width=2.8, fill_color=WATER, fill_opacity=0.22).move_to([cx - 0.85, cy, 0])
        pts = [
            [cx - 0.3, cy + 0.45, 0],
            [cx + 0.15, cy + 0.45, 0],
            [cx + 0.35, cy - 0.55, 0],
            [cx + 0.75, cy - 0.20, 0],
            [cx + 1.15, cy + 0.25, 0],
            [cx + 1.45, cy + 0.40, 0],
        ]
        trace = VMobject(stroke_color=CELL, stroke_width=4.5).set_points_as_corners(pts)
        dmark = DashedLine([cx + 0.15, cy - 0.75, 0], [cx + 0.15, cy + 0.75, 0], color=AMBER, stroke_width=2.8, dash_length=0.1)
        lab3 = T("environmental\nscientist", size=26, color=TEXT, weight=BOLD).move_to([cx + 0.25, cy - 1.35, 0])
        obj3 = VGroup(vial, dmark, trace, lab3)
        self.play(FadeOut(obj2), run_time=0.22)
        self.play(FadeIn(obj3, scale=0.92), run_time=0.28)

        self.at("after disturbance")
        self.play(FadeOut(obj3), run_time=0.55)
        self.finish()


class S06ColCounts(SpokenScene):
    """Hex hops to College; zoom on one jar, stir, pipette to chamber, microscope count builds live bar."""

    def construct(self):
        badge = level_badge(1)
        stag = corner_schematic()

        jars = VGroup()
        for r, col in enumerate((AMBER, USUAL)):
            for c in range(4):
                j = make_jar(width=1.05, height=1.22, outline_color=col, fill_level=0.72,
                             n_cells=6, n_food=4 if r == 0 else 2, seed=120 + r * 4 + c,
                             cell_radius=0.05, food_radius=0.028, stroke_width=2.6)
                j.move_to([-2.2 + c * 1.65, 0.35 - r * 1.85, 0])
                attach_drift(j.cells, j, seed=130 + r * 4 + c, speed=0.22)
                jars.add(j)

        extra_head = T("extra food", size=28, color=AMBER, weight=BOLD).move_to([-4.15, 0.35, 0])
        ctrl_head = T("control", size=28, color=USUAL, weight=BOLD).move_to([-4.15, -1.50, 0])
        self.add(badge, extra_head, ctrl_head, jars, stag)

        self.at("to measure growth")
        hop_badge(self, badge, 2, run_time=0.6)

        # Zoom onto one jar
        self.at("mix each jar")
        zoom_jar = make_jar(width=2.2, height=2.65, outline_color=AMBER, fill_level=0.74,
                            n_cells=10, n_food=6, seed=140, cell_radius=0.082, food_radius=0.044)
        zoom_jar.move_to([-3.2, -0.45, 0])
        attach_drift(zoom_jar.cells, zoom_jar, seed=141, speed=0.28)
        swirl = Arc(radius=0.5, start_angle=0, angle=PI * 1.6, color=WATER, stroke_width=4).move_to(zoom_jar.water.get_center())
        swirl.layout_ok = True
        self.play(
            FadeOut(jars), FadeOut(extra_head), FadeOut(ctrl_head),
            FadeIn(zoom_jar, scale=0.85), Create(swirl),
            run_time=0.7,
        )
        self.play(Rotate(swirl, angle=TAU, about_point=zoom_jar.water.get_center()), run_time=0.8)
        self.play(FadeOut(swirl), run_time=0.25)

        self.at("equal volume")
        # Pipette removes measured BLUE drop into shallow rectangular chamber
        pip_body = Polygon([-3.35, 2.0, 0], [-3.05, 2.0, 0], [-3.12, 0.35, 0], [-3.28, 0.35, 0],
                           stroke_color=TEXT, stroke_width=2.8, fill_color=WATER, fill_opacity=0.28)
        sample_drop = Dot([-3.2, 0.30, 0], radius=0.11, color=WATER)
        chamber = Rectangle(width=3.6, height=2.2, stroke_color=TEXT, stroke_width=3.2,
                            fill_color=WATER, fill_opacity=0.18).move_to([1.3, -0.25, 0])
        chamber_lab = T("counting chamber", size=26, color=WATER, weight=BOLD).next_to(chamber, UP, buff=0.2)

        # Magnified chamber holds exactly START_EXTRA[0] = 4 living TEAL cells + 3 AMBER food dots
        ch_cells = VGroup(*[
            make_cell(i, radius=0.13).move_to([0.2 + i * 0.72, -0.25 + (0.42 if i % 2 else -0.36), 0])
            for i in range(START_EXTRA[0])
        ])
        ch_food = VGroup(*[
            make_food_dot(0.065).move_to(p)
            for p in ([0.85, 0.42, 0], [1.95, -0.78, 0], [2.65, 0.15, 0])
        ])

        self.play(FadeIn(pip_body), FadeIn(sample_drop), FadeIn(chamber), FadeIn(chamber_lab), run_time=0.65)
        self.play(sample_drop.animate.move_to(chamber.get_center()), run_time=0.7)
        self.play(FadeOut(sample_drop), FadeOut(pip_body), FadeIn(ch_cells), FadeIn(ch_food), run_time=0.5)

        self.at("count the living")
        # Schematic microscope icon briefly beside chamber
        scope_arm = VGroup(
            Line([4.25, -1.3, 0], [5.25, -1.3, 0], color=GREY, stroke_width=5),
            Line([4.95, -1.3, 0], [4.95, 0.55, 0], color=GREY, stroke_width=5),
            Line([4.95, 0.55, 0], [4.35, 0.55, 0], color=GREY, stroke_width=5),
            Rectangle(width=0.32, height=0.85, stroke_color=TEXT, stroke_width=2.5, fill_color=GREY, fill_opacity=0.3).move_to([4.35, 0.25, 0]),
            Line([4.05, -0.5, 0], [4.75, -0.5, 0], color=TEXT, stroke_width=3.5),
        )
        scope_lab = T("microscope", size=24, color=TEXT).next_to(scope_arm, DOWN, buff=0.18)
        self.play(FadeIn(scope_arm), FadeIn(scope_lab), run_time=0.45)

        # Live bar rising by one unit per living TEAL cell (AMBER dots ignored)
        count_val = ValueTracker(0.0)
        bar_base_x = -0.5
        bar_y = -2.25
        bar_unit = 0.72
        live_bar = always_redraw(lambda: Rectangle(
            width=max(0.04, count_val.get_value() * bar_unit), height=0.40,
            stroke_width=0, fill_color=CELL, fill_opacity=0.92,
        ).move_to([bar_base_x + count_val.get_value() * bar_unit / 2, bar_y, 0]))
        bar_axis = Line([bar_base_x, bar_y - 0.30, 0], [bar_base_x, bar_y + 0.30, 0], color=TEXT, stroke_width=3.2)
        bar_lab = T("cells per sample", size=26, color=CELL, weight=BOLD).move_to([1.2, -2.85, 0])
        self.add(live_bar)
        self.play(FadeIn(bar_axis), FadeIn(bar_lab), run_time=0.3)

        rings = VGroup()
        for i in range(START_EXTRA[0]):
            ring = Circle(radius=0.22, color=GOLD, stroke_width=3.5).move_to(ch_cells[i].get_center())
            ring.layout_ok = True
            rings.add(ring)
            self.play(Create(ring), count_val.animate.set_value(i + 1), run_time=0.45)

        self.at("more cells")
        # Replace close-up with grouped start-count bars for all 8 jars
        self.play(
            FadeOut(zoom_jar), FadeOut(chamber), FadeOut(chamber_lab),
            FadeOut(ch_cells), FadeOut(ch_food), FadeOut(scope_arm), FadeOut(scope_lab),
            FadeOut(live_bar), FadeOut(bar_axis), FadeOut(bar_lab), FadeOut(rings),
            run_time=0.5,
        )
        max_v = 13.0
        x0, max_w = -1.7, 6.2
        ax_y = Line([x0, -2.3, 0], [x0, 1.5, 0], color=TEXT, stroke_width=3.2)
        ax_x = Line([x0, -2.3, 0], [x0 + max_w, -2.3, 0], color=TEXT, stroke_width=3.2)
        s_extra = make_bar_row(START_EXTRA, 1.15, x0, max_w, max_v, bar_h=0.26, gap=0.14, color=CELL)
        s_ctrl = make_bar_row(START_CTRL, -0.75, x0, max_w, max_v, bar_h=0.26, gap=0.14, color=CELL)
        eh = T("extra food", size=28, color=AMBER, weight=BOLD).move_to([-3.35, 0.55, 0])
        ch = T("control", size=28, color=USUAL, weight=BOLD).move_to([-3.35, -1.35, 0])
        t_start = T("start", size=30, color=TEXT, weight=BOLD).move_to([1.4, 2.0, 0])
        xl = T("cells per sample", size=26, color=TEXT).move_to([1.4, -2.75, 0])
        self.play(
            Create(ax_y), Create(ax_x),
            LaggedStart(*[GrowFromEdge(b, LEFT) for b in s_extra], lag_ratio=0.08),
            LaggedStart(*[GrowFromEdge(b, LEFT) for b in s_ctrl], lag_ratio=0.08),
            FadeIn(eh), FadeIn(ch), FadeIn(t_start), FadeIn(xl),
            run_time=1.0,
        )
        self.finish()


class S07ColChange(SpokenScene):
    """Carry start bars -> advance time -> later bars -> subtract demo -> 8 individual change bars."""

    def construct(self):
        badge = level_badge(2)
        stag = corner_schematic()

        max_v = 13.0
        x0, max_w = -1.7, 6.2
        ax_y = Line([x0, -2.3, 0], [x0, 1.5, 0], color=TEXT, stroke_width=3.2)
        ax_x = Line([x0, -2.3, 0], [x0 + max_w, -2.3, 0], color=TEXT, stroke_width=3.2)
        s_extra = make_bar_row(START_EXTRA, 1.15, x0, max_w, max_v, bar_h=0.26, gap=0.14, color=CELL)
        s_ctrl = make_bar_row(START_CTRL, -0.75, x0, max_w, max_v, bar_h=0.26, gap=0.14, color=CELL)
        eh = T("extra food", size=28, color=AMBER, weight=BOLD).move_to([-3.35, 0.55, 0])
        ch = T("control", size=28, color=USUAL, weight=BOLD).move_to([-3.35, -1.35, 0])
        t_start = T("start", size=30, color=TEXT, weight=BOLD).move_to([1.4, 2.0, 0])
        xl = T("cells per sample", size=26, color=TEXT).move_to([1.4, -2.75, 0])
        self.add(badge, ax_y, ax_x, s_extra, s_ctrl, eh, ch, t_start, xl, stag)

        self.at("count again")
        # Unnumbered time arrow advances above the plot
        t_arrow = Arrow([-1.5, 2.55, 0], [3.5, 2.55, 0], color=GOLD, stroke_width=4, buff=0)
        t_lab = T("time", size=26, color=GOLD, weight=BOLD).next_to(t_arrow, RIGHT, buff=0.18)
        l_extra = make_bar_row(LATER_EXTRA, 1.15, x0, max_w, max_v, bar_h=0.26, gap=0.14, color=CELL)
        l_ctrl = make_bar_row(LATER_CTRL, -0.75, x0, max_w, max_v, bar_h=0.26, gap=0.14, color=CELL)
        t_later = T("later", size=30, color=TEXT, weight=BOLD).move_to([1.4, 2.0, 0])
        self.play(GrowArrow(t_arrow), FadeIn(t_lab), run_time=0.8)
        self.play(
            swap(t_start, t_later, run_time=0.45),
            ReplacementTransform(s_extra, l_extra),
            ReplacementTransform(s_ctrl, l_ctrl),
            run_time=1.0,
        )

        self.at("subtract")
        # Demonstrate subtraction on one jar (index 0: start=4, later=10, change=6)
        self.play(FadeOut(l_extra), FadeOut(l_ctrl), FadeOut(eh), FadeOut(ch), FadeOut(t_later),
                  FadeOut(t_arrow), FadeOut(t_lab), FadeOut(xl), run_time=0.4)
        demo_s_w = (START_EXTRA[0] / max_v) * max_w
        demo_l_w = (LATER_EXTRA[0] / max_v) * max_w
        demo_c_w = (CHANGE_EXTRA[0] / max_v) * max_w
        demo_start = Rectangle(width=demo_s_w, height=0.46, stroke_width=0, fill_color=CELL, fill_opacity=0.65)
        demo_start.move_to([x0 + demo_s_w / 2, 0.35, 0])
        demo_later_common = Rectangle(width=demo_s_w, height=0.46, stroke_width=0, fill_color=CELL, fill_opacity=0.65)
        demo_later_common.move_to([x0 + demo_s_w / 2, -0.55, 0])
        demo_later_rem = Rectangle(width=demo_c_w, height=0.46, stroke_width=0, fill_color=CELL, fill_opacity=0.95)
        demo_later_rem.move_to([x0 + demo_s_w + demo_c_w / 2, -0.55, 0])

        lab_ds = T("start", size=28, color=TEXT).next_to(demo_start, LEFT, buff=0.35)
        lab_dl = T("later", size=28, color=TEXT).next_to(demo_later_common, LEFT, buff=0.35)
        eq_lab = T("later count − start count", size=28, color=GOLD, weight=BOLD).move_to([1.3, 1.55, 0])
        self.play(FadeIn(demo_start), FadeIn(demo_later_common), FadeIn(demo_later_rem),
                  FadeIn(lab_ds), FadeIn(lab_dl), FadeIn(eq_lab), run_time=0.6)

        self.at("to find the change")
        chg_lab = T("change", size=28, color=CELL, weight=BOLD).next_to(demo_later_common, LEFT, buff=0.35)
        self.play(
            FadeOut(demo_start), FadeOut(lab_ds), FadeOut(demo_later_common),
            demo_later_rem.animate.move_to([x0 + demo_c_w / 2, -0.55, 0]),
            swap(lab_dl, chg_lab, run_time=0.45),
            run_time=0.95,
        )

        self.at("then compare")
        # Replace close-up with all 8 individual change bars on one common scale
        chg_max = 10.0
        c_extra = make_bar_row(CHANGE_EXTRA, 1.15, x0, max_w, chg_max, bar_h=0.28, gap=0.14, color=CELL)
        c_ctrl = make_bar_row(CHANGE_CTRL, -0.75, x0, max_w, chg_max, bar_h=0.28, gap=0.14, color=CELL)
        eh2 = T("extra food", size=28, color=AMBER, weight=BOLD).move_to([-3.35, 0.52, 0])
        ch2 = T("control", size=28, color=USUAL, weight=BOLD).move_to([-3.35, -1.38, 0])
        xl2 = T("change per sample", size=28, color=TEXT, weight=BOLD).move_to([1.4, -2.75, 0])
        self.play(
            FadeOut(demo_later_rem), FadeOut(chg_lab), FadeOut(eq_lab),
            LaggedStart(*[GrowFromEdge(b, LEFT) for b in c_extra], lag_ratio=0.08),
            LaggedStart(*[GrowFromEdge(b, LEFT) for b in c_ctrl], lag_ratio=0.08),
            FadeIn(eh2), FadeIn(ch2), FadeIn(xl2),
            run_time=0.95,
        )
        self.finish()


def _predict_world(with_badge=True):
    """Shared builder for s08_col_predict and s09_pause so the pause frame matches exactly."""
    g = VGroup()
    if with_badge:
        g.add(level_badge(2))
    g.add(corner_schematic())

    x0, max_w, chg_max = -1.7, 6.2, 10.0
    ax_y = Line([x0, -2.15, 0], [x0, 1.55, 0], color=TEXT, stroke_width=3.2)
    ax_x = Line([x0, -2.15, 0], [x0 + max_w, -2.15, 0], color=TEXT, stroke_width=3.2)
    c_extra = make_bar_row(CHANGE_EXTRA, 1.15, x0, max_w, chg_max, bar_h=0.28, gap=0.14, color=CELL)
    c_ctrl = make_bar_row(CHANGE_CTRL, -0.70, x0, max_w, chg_max, bar_h=0.28, gap=0.14, color=CELL)
    eh = T("extra food", size=28, color=AMBER, weight=BOLD).move_to([-3.35, 0.52, 0])
    ch = T("control", size=28, color=USUAL, weight=BOLD).move_to([-3.35, -1.33, 0])
    xl = T("change per sample", size=24, color=TEXT).move_to([1.4, -2.55, 0])

    # Small companion jars on the right so TEAL cells stay alive
    j_e = make_jar(width=1.08, height=1.22, outline_color=AMBER, fill_level=0.72,
                   n_cells=8, n_food=5, seed=151, cell_radius=0.052, food_radius=0.028, stroke_width=2.6)
    j_c = make_jar(width=1.08, height=1.22, outline_color=USUAL, fill_level=0.72,
                   n_cells=8, n_food=2, seed=152, cell_radius=0.052, food_radius=0.028, stroke_width=2.6)
    j_e.move_to([5.25, 0.52, 0])
    j_c.move_to([5.25, -1.33, 0])
    attach_drift(j_e.cells, j_e, seed=153, speed=0.26)
    attach_drift(j_c.cells, j_c, seed=154, speed=0.26)

    g.add(ax_y, ax_x, c_extra, c_ctrl, eh, ch, xl, j_e, j_c)
    g.c_extra, g.c_ctrl, g.ax_y, g.ax_x, g.eh, g.ch, g.xl, g.j_e, g.j_c = (
        c_extra, c_ctrl, ax_y, ax_x, eh, ch, xl, j_e, j_c
    )
    return g


class S08ColPredict(SpokenScene):
    """Hold overlapping common-scale change bars and pose 'Did extra food help?'."""

    def construct(self):
        world = _predict_world(with_badge=True)
        self.add(world)

        self.at("similar gains")
        # Gentle highlight line spanning the overlapping ends (no answer yet)
        ov_line = DashedLine([world.c_extra[0].get_right()[0], 1.35, 0],
                             [world.c_ctrl[0].get_right()[0], -1.95, 0],
                             color=GOLD, stroke_width=3.0, dash_length=0.14)
        ov_line.layout_ok = True
        self.play(Create(ov_line), run_time=0.7)
        self.play(FadeOut(ov_line), run_time=0.5)

        self.at("do these counts")
        q = question_card("Did extra food help?", y=-3.22, color=GOLD, size=32)
        self.play(FadeIn(q.question, shift=UP * 0.12), run_time=0.6)
        self.finish()


class S09Pause(PredictPause):
    QUESTION = "Did extra food help?"
    SECONDS = 4.5
    CARD = {"y": -3.22, "size": 32}
    RING_AT = (3.85, -3.12, 0)

    def backdrop(self):
        return _predict_world(with_badge=False)


class S10ColAnswer(SpokenScene):
    """Highlight each group, align to show overlap, show 'No clear evidence', then outlined 'If food helped'."""

    def construct(self):
        world = _predict_world(with_badge=True)
        q = question_card("Did extra food help?", y=-3.22, color=GOLD, size=32)
        self.add(world, q.question)

        x0, max_w, chg_max = -1.7, 6.2, 10.0

        self.at("extra food")
        hl_e = SurroundingRectangle(world.c_extra, color=AMBER, stroke_width=3.5, buff=0.10, corner_radius=0.08)
        hl_e.layout_ok = True
        self.play(Create(hl_e), run_time=0.5)

        self.at("the control")
        hl_c = SurroundingRectangle(world.c_ctrl, color=USUAL, stroke_width=3.5, buff=0.10, corner_radius=0.08)
        hl_c.layout_ok = True
        self.play(FadeOut(hl_e), Create(hl_c), run_time=0.5)

        self.at("both groups")
        # Interleave control bars lightly next to extra-food bars to show overlap directly
        ov_band = Rectangle(
            width=(2.0 / chg_max) * max_w, height=3.45,
            stroke_color=GOLD, stroke_width=2.5, fill_color=GOLD, fill_opacity=0.12,
        ).move_to([x0 + (6.0 / chg_max) * max_w, -0.35, 0])
        ov_band.layout_ok = True
        self.play(FadeOut(hl_c), FadeIn(ov_band), run_time=0.6)

        self.at("no clear evidence")
        ans = T("No clear evidence", size=34, color=GOLD, weight=BOLD).move_to([-0.5, -3.22, 0])
        self.play(swap(q.question, ans, run_time=0.5))

        self.at("consistently larger")
        # Clear 'No clear evidence', overlap band, and jars BEFORE showing hypothetical 'If food helped'
        self.play(
            FadeOut(ov_band), FadeOut(ans),
            FadeOut(world.j_e), FadeOut(world.j_c),
            run_time=0.32,
        )
        h_extra = make_bar_row(HYP_EXTRA, 1.15, x0, max_w, 12.0, bar_h=0.28, gap=0.14, color=AMBER, outline_only=True)
        h_ctrl = make_bar_row(HYP_CTRL, -0.70, x0, max_w, 12.0, bar_h=0.28, gap=0.14, color=USUAL, outline_only=True)
        h_title = T("If food helped", size=32, color=GOLD, weight=BOLD).move_to([1.4, 2.0, 0])
        self.play(
            ReplacementTransform(world.c_extra, h_extra),
            ReplacementTransform(world.c_ctrl, h_ctrl),
            FadeIn(h_title),
            run_time=0.72,
        )
        self.finish()


class S11GradHidden(SpokenScene):
    """Hex hops to Graduate; outlined 'If food helped' -> equal-volume liquid dispensers -> chemistry '?'."""

    def construct(self):
        badge = level_badge(2)
        stag = corner_schematic()

        x0, max_w = -1.7, 6.2
        ax_y = Line([x0, -2.15, 0], [x0, 1.55, 0], color=TEXT, stroke_width=3.2)
        ax_x = Line([x0, -2.15, 0], [x0 + max_w, -2.15, 0], color=TEXT, stroke_width=3.2)
        h_extra = make_bar_row(HYP_EXTRA, 1.15, x0, max_w, 12.0, bar_h=0.28, gap=0.14, color=AMBER, outline_only=True)
        h_ctrl = make_bar_row(HYP_CTRL, -0.70, x0, max_w, 12.0, bar_h=0.28, gap=0.14, color=USUAL, outline_only=True)
        eh = T("extra food", size=28, color=AMBER, weight=BOLD).move_to([-3.35, 0.52, 0])
        ch = T("control", size=28, color=USUAL, weight=BOLD).move_to([-3.35, -1.33, 0])
        h_title = T("If food helped", size=32, color=GOLD, weight=BOLD).move_to([1.4, 2.0, 0])
        self.add(badge, ax_y, ax_x, h_extra, h_ctrl, eh, ch, h_title, stag)

        self.at("even a difference")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("dissolved in fresh")
        bench = Line([-6.2, BENCH_Y, 0], [6.2, BENCH_Y, 0], color=GREY, stroke_width=3.5)
        j_ctrl = make_jar(width=2.15, height=2.45, outline_color=USUAL, fill_level=0.72,
                          n_cells=8, n_food=4, seed=161, cell_radius=0.08, food_radius=0.042)
        j_food = make_jar(width=2.15, height=2.45, outline_color=AMBER, fill_level=0.72,
                          n_cells=8, n_food=12, seed=162, cell_radius=0.08, food_radius=0.042)
        j_ctrl.move_to([-2.75, BENCH_Y + j_ctrl.height / 2, 0])
        j_food.move_to([1.55, BENCH_Y + j_food.height / 2, 0])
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
        ctrl_jar_lab = T("control", size=28, color=USUAL, weight=BOLD).next_to(j_ctrl, DOWN, buff=0.25)
        food_jar_lab = T("extra food", size=28, color=AMBER, weight=BOLD).next_to(j_food, DOWN, buff=0.25)
        l_lab = T("usual liquid", size=26, color=USUAL, weight=BOLD).next_to(disp_l, UP, buff=0.16)
        r_lab = T("fresh liquid", size=26, color=WATER, weight=BOLD).next_to(disp_r, UP, buff=0.16)
        stream_l = Line(disp_l.get_bottom(), j_ctrl.water.get_top() + UP * 0.2, color=WATER, stroke_width=6)
        stream_r = Line(disp_r.get_bottom(), j_food.water.get_top() + UP * 0.2, color=WATER, stroke_width=6)
        self.play(
            FadeOut(ax_y), FadeOut(ax_x), FadeOut(h_extra), FadeOut(h_ctrl),
            FadeOut(eh), FadeOut(ch), FadeOut(h_title),
            run_time=0.35,
        )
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
        self.play(FadeOut(stream_l), FadeOut(stream_r), FadeOut(disp_r_food), run_time=0.35)

        self.at("chemistry")
        # Qualitative chemistry indicator beside extra-food jar with '?'
        chem_bar = RoundedRectangle(corner_radius=0.10, width=0.36, height=1.75,
                                    stroke_color=WATER, stroke_width=2.8, fill_opacity=0.12).move_to([3.55, -0.85, 0])
        chem_level = ValueTracker(0.48)
        chem_fill = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.06, width=0.24, height=max(0.15, 1.55 * chem_level.get_value()),
            stroke_width=0, fill_color=WATER, fill_opacity=0.85,
        ).move_to([3.55, chem_bar.get_bottom()[1] + 0.1 + 1.55 * chem_level.get_value() / 2, 0]))
        chem_q = T("?", size=40, color=GOLD, weight=BOLD).next_to(chem_bar, UP, buff=0.14)
        chem_lab = T("chemistry\nmay change", size=24, color=WATER, weight=BOLD).next_to(chem_bar, RIGHT, buff=0.22)
        self.play(FadeIn(chem_bar), FadeIn(chem_fill), FadeIn(chem_q), FadeIn(chem_lab), run_time=0.55)
        self.play(chem_level.animate.set_value(0.82), run_time=0.6)
        self.play(chem_level.animate.set_value(0.32), run_time=0.55)

        self.at("affecting growth")
        # Dotted arrow with '?' toward cell-count change
        dot_arr = DashedLine([3.73, -1.65, 0], [4.95, -2.15, 0], color=GOLD, stroke_width=3.5, dash_length=0.12)
        gr_lab = T("growth ?", size=26, color=CELL, weight=BOLD).move_to([5.15, -2.72, 0])
        self.play(Create(dot_arr), FadeIn(gr_lab), run_time=0.6)
        self.finish()


class S12GradControl(SpokenScene):
    """3-group experimental design (usual control, liquid only, extra food) -> 3-row change plot & comparison."""

    def construct(self):
        badge = level_badge(3)
        stag = corner_schematic()

        # Three rows of 4 jars each
        row_specs = [
            ("usual-food control", USUAL, 1.35, 3, 170),
            ("liquid only", WATER, -0.45, 3, 180),
            ("extra food", AMBER, -2.25, 8, 190),
        ]
        groups = VGroup()
        heads = VGroup()
        for label_txt, col, ry, nf, sd in row_specs:
            h = T(label_txt, size=26, color=col, weight=BOLD).move_to([-4.05, ry, 0])
            heads.add(h)
            row = VGroup()
            for c in range(4):
                j = make_jar(width=0.95, height=1.12, outline_color=col, fill_level=0.72,
                             n_cells=6, n_food=nf, seed=sd + c, cell_radius=0.044, food_radius=0.024, stroke_width=2.6)
                j.move_to([-1.25 + c * 1.55, ry, 0])
                attach_drift(j.cells, j, seed=sd + 20 + c, speed=0.22)
                row.add(j)
            groups.add(row)

        # Start with usual control & extra food, introduce liquid-only on first sentence
        self.add(badge, heads[0], heads[2], groups[0], groups[2], stag)

        self.at("give another group")
        self.play(FadeIn(heads[1], shift=RIGHT * 0.2),
                  LaggedStart(*[FadeIn(j, scale=0.85) for j in groups[1]], lag_ratio=0.1),
                  run_time=1.0)

        self.at("without extra food")
        hl_liq = SurroundingRectangle(groups[1], color=WATER, stroke_width=3.2, buff=0.12, corner_radius=0.1)
        hl_liq.layout_ok = True
        self.play(Create(hl_liq), run_time=0.55)
        self.play(FadeOut(hl_liq), run_time=0.35)

        self.at("no effect")
        # Transform jars into 3-row common-scale change plot
        x0, max_w, max_v = -1.6, 6.2, 13.0
        ax_y = Line([x0, -2.85, 0], [x0, 1.95, 0], color=TEXT, stroke_width=3.2)
        ax_x = Line([x0, -2.85, 0], [x0 + max_w, -2.85, 0], color=TEXT, stroke_width=3.2)
        xl = T("change per sample", size=24, color=TEXT).move_to([1.5, -3.38, 0])

        b_ctrl_1 = make_bar_row(CTRL_NO_EFF, 1.72, x0, max_w, max_v, bar_h=0.21, gap=0.10, color=CELL)
        b_liq_1 = make_bar_row(LIQ_NO_EFF, -0.05, x0, max_w, max_v, bar_h=0.21, gap=0.10, color=CELL)
        b_ext_1 = make_bar_row(EXT_NO_EFF, -1.82, x0, max_w, max_v, bar_h=0.21, gap=0.10, color=CELL)
        st_lab = T("no liquid effect", size=28, color=WATER, weight=BOLD).move_to([1.5, 2.35, 0])

        self.play(
            FadeOut(groups),
            Create(ax_y), Create(ax_x), FadeIn(xl), FadeIn(st_lab),
            LaggedStart(*[GrowFromEdge(b, LEFT) for b in b_ctrl_1], lag_ratio=0.06),
            LaggedStart(*[GrowFromEdge(b, LEFT) for b in b_liq_1], lag_ratio=0.06),
            LaggedStart(*[GrowFromEdge(b, LEFT) for b in b_ext_1], lag_ratio=0.06),
            run_time=1.0,
        )

        self.at("consistently differ")
        # Transform to second possible outcome where liquid-only > usual control; mark failed match in RED
        b_ctrl_2 = make_bar_row(CTRL_LIQ_MAT, 1.72, x0, max_w, max_v, bar_h=0.21, gap=0.10, color=CELL)
        b_liq_2 = make_bar_row(LIQ_LIQ_MAT, -0.05, x0, max_w, max_v, bar_h=0.21, gap=0.10, color=CELL)
        b_ext_2 = make_bar_row(EXT_LIQ_MAT, -1.82, x0, max_w, max_v, bar_h=0.21, gap=0.10, color=CELL)
        st_lab2 = T("liquid matters", size=28, color=FAIL, weight=BOLD).move_to([1.5, 2.35, 0])
        fail_box = SurroundingRectangle(VGroup(b_ctrl_2, b_liq_2), color=FAIL, stroke_width=3.5, buff=0.12, corner_radius=0.1)
        fail_box.layout_ok = True
        self.play(
            ReplacementTransform(b_ctrl_1, b_ctrl_2),
            ReplacementTransform(b_liq_1, b_liq_2),
            ReplacementTransform(b_ext_1, b_ext_2),
            swap(st_lab, st_lab2, run_time=0.45),
            run_time=0.95,
        )
        self.play(Create(fail_box), run_time=0.5)

        self.at("judge food")
        # Remove RED mark and bracket extra-food vs liquid-only rows
        br_comp = SurroundingRectangle(VGroup(heads[1], heads[2], b_liq_2, b_ext_2),
                                       color=GOLD, stroke_width=3.5, buff=0.08, corner_radius=0.12)
        br_comp.layout_ok = True
        st_lab3 = T("compare extra food vs liquid only", size=26, color=GOLD, weight=BOLD).move_to([1.5, 2.35, 0])
        self.play(
            FadeOut(fail_box),
            swap(st_lab2, st_lab3, run_time=0.45),
            Create(br_comp),
            run_time=0.75,
        )
        self.finish()


class S13GradScope(SpokenScene):
    """Zoom out from lab bench beside the real pond; trace ends at bench edge with dotted '?' extension."""

    def construct(self):
        badge = level_badge(3)
        stag = corner_schematic()

        # Pond cross-section on the right half (top surface at y = 1.0, clear of '?' extension)
        pond_box = Rectangle(width=5.4, height=3.7, stroke_color=WATER, stroke_width=2.8,
                             fill_color=WATER, fill_opacity=0.18).move_to([3.5, -0.85, 0])
        pond_bed = Rectangle(width=5.4, height=0.48, stroke_width=0, fill_color="#2A2622", fill_opacity=0.9).move_to([3.5, -2.94, 0])
        rng = np.random.default_rng(201)
        p_food = VGroup(*[make_food_dot(0.05).move_to([rng.uniform(1.05, 5.95), rng.uniform(-2.45, 0.72), 0]) for _ in range(14)])
        p_cells = VGroup(*[make_cell(i, radius=0.08).move_to([rng.uniform(1.05, 5.95), rng.uniform(-2.45, 0.72), 0]) for i in range(14)])
        attach_drift(p_food, (1.05, 5.95, -2.45, 0.72), seed=202, speed=0.28)
        attach_drift(p_cells, (1.05, 5.95, -2.45, 0.72), seed=203, speed=0.35)
        pond_lab = T("real pond (varies)", size=28, color=WATER, weight=BOLD).move_to([3.5, 2.15, 0])

        # Lab bench on the left half
        bench = Line([-6.1, -2.15, 0], [-0.45, -2.15, 0], color=GREY, stroke_width=4)
        j_l = make_jar(width=1.4, height=1.75, outline_color=WATER, fill_level=0.74,
                       n_cells=7, n_food=3, seed=204, cell_radius=0.06, food_radius=0.032)
        j_e = make_jar(width=1.4, height=1.75, outline_color=AMBER, fill_level=0.74,
                       n_cells=11, n_food=8, seed=205, cell_radius=0.06, food_radius=0.032)
        j_l.move_to([-4.6, -2.15 + j_l.height / 2, 0])
        j_e.move_to([-2.05, -2.15 + j_e.height / 2, 0])
        attach_drift(j_l.cells, j_l, seed=206, speed=0.22)
        attach_drift(j_e.cells, j_e, seed=207, speed=0.22)
        lab_lab = T("lab conditions", size=28, color=USUAL, weight=BOLD).move_to([-3.3, -2.68, 0])

        # Minimal labelled axes framing the TEAL cell-count trace above the jars
        tr_ax_y = Line([-5.15, 0.45, 0], [-5.15, 1.55, 0], color=TEXT, stroke_width=2.8)
        tr_ax_x = Line([-5.15, 0.45, 0], [-0.75, 0.45, 0], color=TEXT, stroke_width=2.8)
        tr_ylab = T("cell count", size=22, color=CELL, weight=BOLD).move_to([-2.35, 1.62, 0])
        tr_xlab = T("time", size=22, color=TEXT).move_to([-1.10, 0.16, 0])
        t_val = ValueTracker(0.0)
        trace = always_redraw(lambda: VMobject(stroke_color=CELL, stroke_width=5).set_points_as_corners([
            [-5.05 + t * 4.25, 0.62 + 0.68 * t, 0] for t in np.linspace(0, max(0.02, t_val.get_value()), 16)
        ]))
        self.add(badge, bench, j_l, j_e, lab_lab, tr_ax_y, tr_ax_x, tr_ylab, tr_xlab, trace, stag)

        self.at("under these lab")
        self.play(t_val.animate.set_value(1.0), run_time=1.35)

        self.at("real ponds vary")
        # Vary pond light as the pond comes in
        pond_light = ValueTracker(0.35)
        sun_glow = always_redraw(lambda: Rectangle(
            width=5.4, height=0.75, stroke_width=0, fill_color=GOLD,
            fill_opacity=0.08 + 0.22 * pond_light.get_value(),
        ).move_to([3.5, 0.60, 0]))
        sun_glow.layout_ok = True
        self.play(FadeIn(pond_box), FadeIn(pond_bed), FadeIn(sun_glow),
                  FadeIn(p_food), FadeIn(p_cells), FadeIn(pond_lab), run_time=0.9)
        self.play(pond_light.animate.set_value(1.0), run_time=0.9)
        self.play(pond_light.animate.set_value(0.25), run_time=0.8)

        self.at("outside the lab")
        # Dotted extension with '?' sitting cleanly above the pond surface line (y = 1.0)
        ext = DashedLine([-0.80, 1.30, 0], [0.75, 1.30, 0], color=GOLD, stroke_width=4, dash_length=0.16)
        q = T("?", size=50, color=GOLD, weight=BOLD).move_to([1.22, 1.38, 0])
        self.play(Create(ext), FadeIn(q, scale=0.8), run_time=0.7)
        self.finish()


class S14GradEnabled(SpokenScene):
    """Three brief schematic objects pop in one per phrase (competitive exclusion, predator-prey, evolution)."""

    def construct(self):
        badge = level_badge(3)
        stag = corner_schematic()

        # Carried bench jars on the left
        j_l = make_jar(width=1.45, height=1.8, outline_color=WATER, fill_level=0.74,
                       n_cells=7, n_food=3, seed=211, cell_radius=0.06, food_radius=0.032)
        j_e = make_jar(width=1.45, height=1.8, outline_color=AMBER, fill_level=0.74,
                       n_cells=10, n_food=8, seed=212, cell_radius=0.06, food_radius=0.032)
        bench = Line([-5.8, -1.9, 0], [-1.2, -1.9, 0], color=GREY, stroke_width=3.5)
        j_l.move_to([-4.55, -1.9 + j_l.height / 2, 0])
        j_e.move_to([-2.45, -1.9 + j_e.height / 2, 0])
        attach_drift(j_l.cells, j_l, seed=213, speed=0.22)
        attach_drift(j_e.cells, j_e, seed=214, speed=0.22)
        self.add(badge, bench, j_l, j_e, stag)

        # 1. Competitive exclusion: one cell type persists as the other declines
        self.at("competitive exclusion")
        t1 = ValueTracker(0.0)
        box1 = RoundedRectangle(corner_radius=0.16, width=4.8, height=2.9,
                                stroke_color=TEXT, stroke_width=2.6, fill_color=BG, fill_opacity=0.6).move_to([2.6, -0.35, 0])
        c_win = always_redraw(lambda: VMobject(stroke_color=CELL, stroke_width=4.5).set_points_as_corners([
            [0.6 + 3.8 * u, -1.25 + 1.85 / (1 + np.exp(-8 * (u - 0.35))), 0]
            for u in np.linspace(0, max(0.02, t1.get_value()), 24)
        ]))
        c_lose = always_redraw(lambda: VMobject(stroke_color=AMBER, stroke_width=4.5).set_points_as_corners([
            [0.6 + 3.8 * u, -1.25 + 1.45 * np.exp(-5.0 * u), 0]
            for u in np.linspace(0, max(0.02, t1.get_value()), 24)
        ]))
        l1 = T("competitive exclusion", size=28, color=TEXT, weight=BOLD).next_to(box1, UP, buff=0.2)
        self.play(FadeIn(box1), FadeIn(l1), run_time=0.35)
        self.add(c_win, c_lose)
        self.play(t1.animate.set_value(1.0), run_time=1.3)

        # 2. Spatial effects on predator-prey cycles (oranges + barriers + finite neutral solid/dashed traces)
        self.at("spatial effects")
        self.play(FadeOut(box1), FadeOut(l1), FadeOut(c_win), FadeOut(c_lose), run_time=0.3)

        def make_orange(pos):
            body = Circle(radius=0.22, color="#F5B041", stroke_width=2.0, fill_color="#E67E22", fill_opacity=0.92).move_to(pos)
            leaf = Ellipse(width=0.14, height=0.07, color=GREEN, stroke_width=0, fill_color=GREEN, fill_opacity=0.95)
            leaf.move_to(body.get_top() + RIGHT * 0.05 + DOWN * 0.01).rotate(0.45)
            stem = Line(body.get_top() + DOWN * 0.02, body.get_top() + UP * 0.06, color="#6E4726", stroke_width=2.4)
            return VGroup(body, stem, leaf)

        oranges = VGroup(*[
            make_orange([0.45 + (i % 3) * 0.68, 0.25 - (i // 3) * 0.66, 0])
            for i in range(6)
        ])
        barriers = VGroup(
            Line([0.79, -0.68, 0], [0.79, 0.42, 0], color=TEXT, stroke_width=4.0),
            Line([1.47, -0.68, 0], [1.47, 0.42, 0], color=TEXT, stroke_width=4.0),
            Line([0.22, -0.08, 0], [1.98, -0.08, 0], color=TEXT, stroke_width=2.5, stroke_opacity=0.75),
        )
        o_lab = T("oranges +\nbarriers", size=22, color=TEXT).move_to([1.13, -1.12, 0])

        ax_p_y = Line([2.45, -0.82, 0], [2.45, 0.72, 0], color=TEXT, stroke_width=2.6)
        ax_p_x = Line([2.45, -0.82, 0], [5.40, -0.82, 0], color=TEXT, stroke_width=2.6)
        py_lab = T("count", size=22, color=TEXT).move_to([2.85, 0.92, 0])
        px_lab = T("time", size=22, color=TEXT).move_to([5.45, -1.10, 0])

        t2 = ValueTracker(0.0)
        prey_c = always_redraw(lambda: VMobject(stroke_color=TEXT, stroke_width=3.8).set_points_as_corners([
            [2.52 + 2.78 * u, -0.05 + 0.54 * np.sin(u * TAU * 1.4), 0]
            for u in np.linspace(0, max(0.02, t2.get_value()), 32)
        ]))
        pred_c = always_redraw(lambda: DashedVMobject(
            VMobject(stroke_color=GREY, stroke_width=3.8).set_points_as_corners([
                [2.52 + 2.78 * u, -0.05 + 0.48 * np.sin(u * TAU * 1.4 - 1.1), 0]
                for u in np.linspace(0, max(0.02, t2.get_value()), 32)
            ]), num_dashes=16
        ))
        l2 = T("space and predator-prey cycles", size=26, color=TEXT, weight=BOLD).move_to([2.95, 1.45, 0])
        sw_prey = Line([2.45, -1.48, 0], [2.95, -1.48, 0], color=TEXT, stroke_width=3.8)
        lb_prey = T("prey", size=22, color=TEXT).next_to(sw_prey, RIGHT, buff=0.14)
        sw_pred = DashedLine([3.85, -1.48, 0], [4.35, -1.48, 0], color=GREY, stroke_width=3.8, dash_length=0.11)
        lb_pred = T("predator", size=22, color=TEXT).next_to(sw_pred, RIGHT, buff=0.14)
        lp = VGroup(sw_prey, lb_prey, sw_pred, lb_pred)
        pp_axes = VGroup(ax_p_y, ax_p_x, py_lab, px_lab)

        self.play(FadeIn(oranges), FadeIn(barriers), FadeIn(o_lab), FadeIn(pp_axes), FadeIn(l2), FadeIn(lp), run_time=0.4)
        self.add(prey_c, pred_c)
        self.play(t2.animate.set_value(1.0), run_time=1.45)

        # 3. Evolution-driven population cycles
        self.at("population cycles")
        self.play(FadeOut(oranges), FadeOut(barriers), FadeOut(o_lab), FadeOut(pp_axes), FadeOut(l2), FadeOut(lp), FadeOut(prey_c), FadeOut(pred_c), run_time=0.3)
        vessel = RoundedRectangle(corner_radius=0.18, width=1.25, height=1.8,
                                  stroke_color=TEXT, stroke_width=2.8, fill_color=WATER, fill_opacity=0.2).move_to([1.2, -0.35, 0])
        dots_v = VGroup(
            Dot([1.0, -0.8, 0], radius=0.09, color=CELL),
            Dot([1.4, -0.5, 0], radius=0.09, color=AMBER),
            Dot([1.15, -0.05, 0], radius=0.09, color=AMBER),
            Dot([1.35, 0.25, 0], radius=0.09, color=CELL),
        )
        t3 = ValueTracker(0.0)
        evo_c = always_redraw(lambda: VMobject(stroke_color=CELL, stroke_width=4.2).set_points_as_corners([
            [2.3 + 2.8 * u, -0.35 + 0.65 * np.cos(u * TAU * 1.5), 0]
            for u in np.linspace(0, max(0.02, t3.get_value()), 32)
        ]))
        l3 = T("evolution and population cycles", size=26, color=TEXT, weight=BOLD).move_to([3.0, 1.35, 0])
        self.play(FadeIn(vessel), FadeIn(dots_v), FadeIn(l3), run_time=0.35)
        self.add(evo_c)
        self.play(t3.animate.set_value(1.0), run_time=1.25)
        self.play(FadeOut(vessel), FadeOut(dots_v), FadeOut(evo_c), FadeOut(l3), run_time=0.45)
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
