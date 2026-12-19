# COLOUR MAP (one colour per concept for the entire film):
#   TEAL_CELL (#3FB8C0)      -> microbes with the chosen ability (teaching key, schematic)
#   AMBER_CELL (#E59A38)     -> other microbe kind (and partner cell in s12/s13)
#   GRAY_CELL (#B8C0C8)      -> third microbe kind (and stray contaminant in s11)
#   NUTRIENT (#A974E8)       -> chosen nutrient (only food)
#   OXYGEN (#F2D14B)         -> oxygen level / dial
#   UNCHECKED (WHITE)        -> unfilled white-outline cells (identity unchecked candidate)
#   WASTE (#4A90E2)          -> metabolic waste squares in s12
#   AMMONIA_ARCHAEA (#5CD07A)-> ammonia-oxidizing archaea cell in s13
#   ASGARD_ARCHAEA (#E87BB0) -> Asgard archaeon cell in s13
#   GOLD (#D4A843)           -> active HopLadder rung, level label, question card, countdown
#   TEXT (#F0F4F8)           -> rails, rungs, vessels, plot axes, labels
#
# VISUAL SPINE (carried across the whole film):
#   A magnified pond-water sample drop that transforms into a glass culture vessel,
#   is enriched through serial transfers, plated onto a solid surface to pick a colony,
#   split into matched comparison vessels over a shared schematic growth plot,
#   checked for purity/sterility and limits, and returned to at the close.
#
# SCENE MOTION PLAN (what changes on screen and what it is computed from):
#   s00_g7_hook       : Drifting cells in a large pond-water drop (seeded motion); teal cells outlined on cue.
#   s01_title         : Standard TitleCard ("Methods Library" / "Microbial Enrichment and Isolation").
#   s02_g7_analogy    : Drop shifts beside a shady garden; seeded TEAL/AMBER seeds settle and TEAL seedlings outgrow AMBER.
#   s03_hs_conditions : Hex hops Grade 7->High school; drop becomes vessel; PURPLE nutrient dots enter and are consumed; YELLOW oxygen dial turns.
#   s04_hs_enrichment : Cells divide (TEAL faster); stacked bar width recomputed from exact visible cell counts across two serial transfer vessels.
#   s05_hs_isolate    : Transfer loop spreads cells far apart on solid surface; compatible cells divide into colonies; candidate patch moves to fresh vessel as WHITE outlines.
#   s06_hs_uses       : Live culture vessel held at center while starter jar, wastewater tank, and clinical dish pop in per clause then clear.
#   s07_col_comparison: Hex hops High school->College; two matched vessels (6 WHITE outlines each), tally inset counts cells 1..6, shared Plot begins advancing.
#   s08_col_predict   : Shared schematic Plot traces computed logistic curves (solid rises, dashed barely rises) synced to vessel cell counts; question appears.
#   s09_pause         : PredictPause holding both traces, vessels, and question for 4.5 s with countdown ring.
#   s10_col_answer    : Equal starting points pulsed, PURPLE nutrient dots highlighted, rise brackets drawn, magnified WHITE-outline cells with '?', faint '?' over nutrient.
#   s11_grad_purity   : Hex hops College->Graduate; mixed TEAL+AMBER pair divides into one patch, turns identical gray, DNA strips match kind A/B; cleared to two no-sample controls (count 0) and hypothetical contamination (count rises).
#   s12_grad_limits   : Unnumbered calendar flips while TEAL divides slowly; TEAL releases BLUE waste removed by AMBER partner before dividing; failed vessel beside low-abundance drop with '?'.
#   s13_grad_enabled  : Live vessel beside GREEN ammonia-oxidizing archaea tube and PINK branching Asgard archaea + AMBER partner + relationship fork; both clear together.
#   s14_close         : Drop -> enriched vessel -> isolated WHITE-outline candidate vessel while corner badge grows into full HopLadder filling 4 rungs on cues.
#   s15_end           : Standard EndCard with exact take-home line.

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film palette
TEAL_CELL = TEAL            # #3FB8C0
AMBER_CELL = "#E59A38"
GRAY_CELL = "#B8C0C8"
NUTRIENT = "#A974E8"
OXYGEN = "#F2D14B"
UNCHECKED = WHITE
WASTE = "#4A90E2"
AMMONIA_ARCHAEA = "#5CD07A"
ASGARD_ARCHAEA = "#E87BB0"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Level badge
def level_badge(level_index=0):
    """Consistent mini HopLadder badge in top-left box x:-6.3..-3.6, y:1.7..3.5.
    Returns VGroup with .rails, .rungs, .gold, .hex, .label, .rung_y(i), .stand(i), .hop_to(scene, new_i).
    """
    x = -6.02
    half = 0.19
    y_bottom = 1.95
    spacing = 0.36
    rung_ys = [y_bottom + i * spacing for i in range(4)]
    top = rung_ys[-1] + 0.36

    rails = VGroup(
        Line([x - half, y_bottom - 0.14, 0], [x - half, top, 0], color=TEXT, stroke_width=3.2),
        Line([x + half, y_bottom - 0.14, 0], [x + half, top, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x - half, ry, 0], [x + half, ry, 0], color=TEXT, stroke_width=4.0)
        for ry in rung_ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold = Line([x - half * 0.85, rung_ys[level_index], 0],
                [x + half * 0.85, rung_ys[level_index], 0],
                color=GOLD, stroke_width=4.5)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hx = hex_mascot(0.36)
    hx.layout_ok = True
    hx.move_to([x, rung_ys[level_index] + hx.height / 2 + 0.03, 0])

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.22, (y_bottom + top) / 2 - 0.06, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.55:
        label.scale_to_fit_width(-3.55 - label.get_left()[0])

    g = VGroup(rails, rungs, gold, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = label
    g.rung_ys = rung_ys
    g.badge_x = x
    g.level_index = level_index

    def stand(i):
        return np.array([x, rung_ys[i] + hx.height / 2 + 0.03, 0.0])

    def hop_to(scene, new_i, run_time=0.6):
        if new_i == g.level_index:
            return
        up = new_i > g.level_index
        new_lab = T(LEVEL_NAMES[new_i], size=32, color=GOLD, weight=BOLD)
        new_lab.move_to([x + half + 0.22, (y_bottom + top) / 2 - 0.06, 0], aligned_edge=LEFT)
        if new_lab.get_right()[0] > -3.55:
            new_lab.scale_to_fit_width(-3.55 - new_lab.get_left()[0])
        g.level_index = new_i
        scene.play(
            hx.animate(path_arc=(-0.9 if up else 0.9)).move_to(stand(new_i)),
            gold.animate.move_to([x, rung_ys[new_i], 0]),
            swap(g.label, new_lab, run_time=run_time),
            run_time=run_time,
            rate_func=smooth,
        )
        g.label = new_lab
        scene.play(hx.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)

    g.stand = stand
    g.hop_to = hop_to
    return g


# ------------------------------------------------------------------ Shared shapes
def make_drop(height=5.2, center=(0.0, -0.15, 0.0), stroke_width=4.5, fill_opacity=0.18):
    """Smooth fuller teardrop outline (pond water sample)."""
    t = np.linspace(0, 2 * np.pi, 140)
    # Fuller classic droplet: wider rounded belly at bottom, tapered top
    xs = 0.85 * np.sin(t) * (0.58 - 0.30 * np.cos(t))
    ys = np.cos(t)
    pts = np.column_stack([xs, ys, np.zeros_like(t)])
    pts *= height / (pts[:, 1].max() - pts[:, 1].min())
    pts -= np.array([0.0, (pts[:, 1].max() + pts[:, 1].min()) / 2.0, 0.0])
    pts += np.array(center, dtype=float)
    d = VMobject(stroke_color=TEAL_CELL, stroke_width=stroke_width,
                 fill_color=TEAL_CELL, fill_opacity=fill_opacity)
    d.set_points_smoothly(pts)
    return d


def make_cell(color=TEAL_CELL, radius=0.13, unchecked=False, stroke_width=3.0):
    """Simple schematic microbe cell (oval/circle)."""
    if unchecked:
        c = Circle(radius=radius, stroke_color=UNCHECKED, stroke_width=stroke_width,
                   fill_color=BG, fill_opacity=0.05)
    else:
        c = Circle(radius=radius, stroke_color=color, stroke_width=1.8,
                   fill_color=color, fill_opacity=0.92)
    return c


def make_vessel(width=2.6, height=3.2, center=(0.0, -0.25, 0.0), fill_ratio=0.72, stroke_width=3.5):
    """Schematic glass culture vessel (beaker/flask) with liquid fill."""
    c = np.array(center, dtype=float)
    w2 = width / 2.0
    h2 = height / 2.0
    neck_w = w2 * 0.62
    pts = [
        c + np.array([-neck_w, h2, 0]),
        c + np.array([-neck_w, h2 * 0.42, 0]),
        c + np.array([-w2, -h2 * 0.12, 0]),
        c + np.array([-w2, -h2 + 0.28, 0]),
        c + np.array([-w2 + 0.25, -h2, 0]),
        c + np.array([w2 - 0.25, -h2, 0]),
        c + np.array([w2, -h2 + 0.28, 0]),
        c + np.array([w2, -h2 * 0.12, 0]),
        c + np.array([neck_w, h2 * 0.42, 0]),
        c + np.array([neck_w, h2, 0]),
    ]
    glass = VMobject(stroke_color=TEXT, stroke_width=stroke_width, fill_opacity=0)
    glass.set_points_as_corners(pts)
    glass.set_cap_style(CapStyleType.ROUND)
    glass.joint_type = LineJointType.ROUND

    # Lip at top
    lip = Line(
        c + np.array([-neck_w - 0.12, h2, 0]),
        c + np.array([neck_w + 0.12, h2, 0]),
        color=TEXT, stroke_width=stroke_width,
    )
    lip.set_cap_style(CapStyleType.ROUND)

    # Liquid fill clipped neatly inside lower body
    liq_top = c[1] - h2 + height * fill_ratio * 0.76
    liq_h = liq_top - (c[1] - h2 + 0.05)
    liq = RoundedRectangle(
        corner_radius=0.18,
        width=width - 0.16,
        height=max(liq_h, 0.2),
        stroke_width=0,
        fill_color="#1E4657",
        fill_opacity=0.78,
    )
    liq.move_to([c[0], c[1] - h2 + 0.05 + liq_h / 2.0, 0])
    meniscus = Line(
        [c[0] - w2 + 0.12, liq_top, 0],
        [c[0] + w2 - 0.12, liq_top, 0],
        color=TEAL_CELL, stroke_width=2.0, stroke_opacity=0.55,
    )
    v = VGroup(liq, meniscus, glass, lip)
    v.glass = glass
    v.liq = liq
    v.meniscus = meniscus
    v.center_pt = c
    v.inner_bounds = (
        c[0] - w2 + 0.30,
        c[0] + w2 - 0.30,
        c[1] - h2 + 0.30,
        liq_top - 0.24,
    )
    return v


def attach_drift(cells, bounds, rng, speed=0.22):
    """Deterministic gentle drift inside rectangular bounds (xmin, xmax, ymin, ymax)."""
    xmin, xmax, ymin, ymax = bounds
    for m in cells:
        ang = rng.uniform(0, TAU)
        spd = speed * rng.uniform(0.65, 1.35)
        m._vel = np.array([np.cos(ang) * spd, np.sin(ang) * spd, 0.0])

        def updater(mob, dt, x0=xmin, x1=xmax, y0=ymin, y1=ymax):
            p = mob.get_center() + mob._vel * dt
            if p[0] < x0 or p[0] > x1:
                mob._vel[0] *= -1
                p[0] = float(np.clip(p[0], x0, x1))
            if p[1] < y0 or p[1] > y1:
                mob._vel[1] *= -1
                p[1] = float(np.clip(p[1], y0, y1))
            mob.move_to(p)

        m.add_updater(updater)


def populate_drop_cells(center, scale=1.0, seed=7, teal_n=7, amber_n=7, gray_n=6, radius=0.14):
    """Place cells inside the bulbous lower portion of a drop."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    cells = VGroup()
    specs = (
        [(TEAL_CELL, teal_n), (AMBER_CELL, amber_n), (GRAY_CELL, gray_n)]
    )
    for color, n in specs:
        for _ in range(n):
            rx = rng.uniform(-1.08, 1.08) * scale
            ry = rng.uniform(-1.45, 0.55) * scale
            # Keep roughly inside ellipse
            while (rx / (1.22 * scale)) ** 2 + ((ry + 0.45 * scale) / (1.25 * scale)) ** 2 > 0.85:
                rx = rng.uniform(-1.08, 1.08) * scale
                ry = rng.uniform(-1.45, 0.55) * scale
            m = make_cell(color=color, radius=radius * scale)
            m.move_to(c + np.array([rx, ry, 0.0]))
            m._kind = color
            cells.add(m)
    bounds = (c[0] - 0.85 * scale, c[0] + 0.85 * scale, c[1] - 1.25 * scale, c[1] + 0.22 * scale)
    attach_drift(cells, bounds, rng, speed=0.22 * scale)
    return cells


def populate_vessel_cells(vessel, teal_n=0, amber_n=0, gray_n=0, unchecked_n=0, radius=0.11, seed=11):
    """Place cells evenly (deterministic jitter) inside a vessel's liquid bounds."""
    rng = np.random.default_rng(seed)
    x0, x1, y0, y1 = vessel.inner_bounds
    cells = VGroup()
    kinds = (
        [(TEAL_CELL, False, teal_n)]
        + [(AMBER_CELL, False, amber_n)]
        + [(GRAY_CELL, False, gray_n)]
        + [(UNCHECKED, True, unchecked_n)]
    )
    for col, unch, n in kinds:
        for _ in range(n):
            p = np.array([rng.uniform(x0, x1), rng.uniform(y0, y1), 0.0])
            m = make_cell(color=col, radius=radius, unchecked=unch)
            m.move_to(p)
            m._kind = "unchecked" if unch else col
            cells.add(m)
    attach_drift(cells, vessel.inner_bounds, rng, speed=0.18)
    return cells


def add_nutrient_dots(vessel, n=12, radius=0.055, seed=21):
    rng = np.random.default_rng(seed)
    x0, x1, y0, y1 = vessel.inner_bounds
    dots = VGroup()
    for _ in range(n):
        d = Dot(radius=radius, color=NUTRIENT, fill_opacity=0.95)
        d.move_to([rng.uniform(x0, x1), rng.uniform(y0, y1), 0.0])
        dots.add(d)
    attach_drift(dots, vessel.inner_bounds, rng, speed=0.16)
    return dots


def make_oxy_indicator(pos, label="oxygen"):
    d = Dot(radius=0.10, color=OXYGEN)
    t = T(label, size=24, color=OXYGEN)
    g = VGroup(d, t).arrange(RIGHT, buff=0.10).move_to(pos)
    return g


def make_nutrient_indicator(pos, label="nutrient"):
    d = Dot(radius=0.10, color=NUTRIENT)
    t = T(label, size=24, color=NUTRIENT)
    g = VGroup(d, t).arrange(RIGHT, buff=0.10).move_to(pos)
    return g


# Logistic curves for the shared College comparison plot (s07 - s10)
def curve_with_nutrient(t):
    # Starts at 1.0, rises strongly to ~8.6
    return 9.2 / (1.0 + 8.2 * np.exp(-0.55 * t))


def curve_without_nutrient(t):
    # Starts at exact same 1.0, barely rises to ~1.6
    return 1.0 + 0.65 * (1.0 - np.exp(-0.28 * t))


def build_comparison_world(t_val=0.0, left_cells=6, right_cells=6, show_plot=True, with_labels=True):
    """Shared two-vessel + Plot builder used identically across s07, s08, s09, s10."""
    v_left = make_vessel(width=2.3, height=2.5, center=(-2.35, 1.55, 0.0))
    v_right = make_vessel(width=2.3, height=2.5, center=(2.35, 1.55, 0.0))
    c_left = populate_vessel_cells(v_left, unchecked_n=left_cells, radius=0.10, seed=71)
    c_right = populate_vessel_cells(v_right, unchecked_n=right_cells, radius=0.10, seed=72)
    nut_left = add_nutrient_dots(v_left, n=12, radius=0.055, seed=73)

    lab_left = T("with nutrient", size=26, color=NUTRIENT, weight=BOLD).next_to(v_left, UP, buff=0.16)
    lab_right = T("without nutrient", size=26, color=TEXT, weight=BOLD).next_to(v_right, UP, buff=0.16)

    ox_left = make_oxy_indicator(v_left.get_left() + LEFT * 0.95 + UP * 0.15, "O₂")
    ox_right = make_oxy_indicator(v_right.get_right() + RIGHT * 0.95 + UP * 0.15, "O₂")

    P = Plot(
        box=(-4.2, 4.2, -2.25, -0.35),
        xr=(0, 10),
        yr=(0, 10),
        xticks=(),
        yticks=(),
        xlabel="time",
        ylabel="cell count",
        color=TEXT,
        label_size=26,
    )
    solid_line = P.curve(curve_with_nutrient, x0=0, x1=max(0.05, t_val), color=NUTRIENT, width=6)
    dashed_src = P.curve(curve_without_nutrient, x0=0, x1=max(0.05, t_val), color=TEXT, width=4.5)
    dashed_line = DashedVMobject(dashed_src, num_dashes=max(4, int(2.6 * max(1, t_val))))

    end_l_lab = T("with nutrient", size=24, color=NUTRIENT, weight=BOLD)
    end_r_lab = T("without nutrient", size=24, color=TEXT, weight=BOLD)
    end_l_lab.move_to(P.pt(9.7, curve_with_nutrient(9.7)) + UP * 0.34, aligned_edge=RIGHT)
    end_r_lab.move_to(P.pt(9.7, curve_without_nutrient(9.7)) + UP * 0.34, aligned_edge=RIGHT)

    world = VGroup(v_left, v_right, c_left, c_right, nut_left, ox_left, ox_right)
    if with_labels:
        world.add(lab_left, lab_right)
    if show_plot:
        world.add(P)
    world.v_left = v_left
    world.v_right = v_right
    world.c_left = c_left
    world.c_right = c_right
    world.nut_left = nut_left
    world.lab_left = lab_left
    world.lab_right = lab_right
    world.ox_left = ox_left
    world.ox_right = ox_right
    world.P = P
    world.solid_line = solid_line
    world.dashed_line = dashed_line
    world.end_l_lab = end_l_lab
    world.end_r_lab = end_r_lab
    return world


def make_stacked_bar(width=4.2, height=0.58, center=(0.0, -2.55, 0.0), teal_n=1, amber_n=1, gray_n=1):
    """Exact-proportion stacked horizontal bar with NO numeric scale."""
    total = max(1, teal_n + amber_n + gray_n)
    c = np.array(center, dtype=float)
    x_cur = c[0] - width / 2.0
    segs = VGroup()
    for col, n in ((TEAL_CELL, teal_n), (AMBER_CELL, amber_n), (GRAY_CELL, gray_n)):
        w = width * (n / total)
        if w > 1e-4:
            r = Rectangle(width=w, height=height, fill_color=col, fill_opacity=0.95,
                          stroke_color=BG, stroke_width=1.5)
            r.move_to([x_cur + w / 2.0, c[1], 0.0])
            segs.add(r)
            x_cur += w
    border = Rectangle(width=width, height=height, stroke_color=TEXT, stroke_width=2.5, fill_opacity=0)
    border.move_to(c)
    g = VGroup(segs, border)
    return g


# ================================================================== SCENES
class S00G7Hook(SpokenScene):
    def construct(self):
        drop = make_drop(height=5.4, center=(0.0, -0.1, 0.0))
        cells = populate_drop_cells((0.0, -0.1, 0.0), scale=1.10, seed=7, teal_n=7, amber_n=7, gray_n=6, radius=0.15)
        lab = T("pond water drop", size=32, color=TEXT, weight=BOLD).next_to(drop, UP, buff=0.24)
        sc = scope_tag("schematic")
        self.add(drop, cells, sc)
        self.play(FadeIn(lab), run_time=0.6)

        self.at("many kinds")
        # Gentle emphasis ripple on the drop outline as the narration highlights diversity
        self.play(drop.animate.set_stroke(width=5.5), run_time=0.5)
        self.play(drop.animate.set_stroke(width=4.0), run_time=0.5)

        self.at("an ability they want")
        rings = VGroup(*[
            always_redraw(lambda m=m: Circle(
                radius=0.24, stroke_color=WHITE, stroke_width=3.0, fill_opacity=0
            ).move_to(m.get_center()))
            for m in cells if m._kind == TEAL_CELL
        ])
        self.play(FadeIn(rings), run_time=0.4)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Microbial Enrichment and Isolation"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        drop = make_drop(height=4.8, center=(0.0, -0.2, 0.0))
        cells = populate_drop_cells((0.0, -0.2, 0.0), scale=1.0, seed=7, teal_n=7, amber_n=7, gray_n=6, radius=0.14)
        drop_group = VGroup(drop, cells)
        sc = scope_tag("schematic")
        self.add(badge, drop_group, sc)

        self.at("easier to separate")
        self.play(drop.animate.set_stroke(width=5.2), run_time=0.45)
        self.play(drop.animate.set_stroke(width=4.0), run_time=0.45)

        self.at("planting mixed seeds")
        # Clear updaters during move, then re-attach inside shifted drop
        for m in cells:
            m.clear_updaters()
        target_drop_c = np.array([-3.3, -0.45, 0.0])

        # Build shady garden inset on the right
        garden_x, garden_y = 2.65, -0.45
        garden_w, garden_h = 5.4, 3.6
        soil = Rectangle(width=garden_w, height=0.85, fill_color="#4E3B2B", fill_opacity=0.95,
                         stroke_color=TEXT, stroke_width=2.0).move_to([garden_x, garden_y - 1.35, 0])
        frame = RoundedRectangle(corner_radius=0.16, width=garden_w, height=garden_h,
                                 stroke_color=TEXT, stroke_width=2.5, fill_opacity=0).move_to([garden_x, garden_y, 0])
        shade = Rectangle(width=garden_w - 0.12, height=0.28, fill_color="#3E4954", fill_opacity=0.95,
                          stroke_color=GREY, stroke_width=2.0).move_to([garden_x, garden_y + 1.52, 0])
        shade_lab = T("shade", size=28, color=TEXT, weight=BOLD).next_to(frame, UP, buff=0.18)
        garden_box = VGroup(frame, soil, shade, shade_lab)

        rng = np.random.default_rng(19)
        seed_xs = np.linspace(garden_x - 2.1, garden_x + 2.1, 10)
        seed_kinds = [TEAL_CELL, AMBER_CELL, TEAL_CELL, TEAL_CELL, AMBER_CELL,
                      TEAL_CELL, AMBER_CELL, TEAL_CELL, AMBER_CELL, TEAL_CELL]
        seeds = VGroup()
        for sx, col in zip(seed_xs, seed_kinds):
            s = Dot(radius=0.10, color=col).move_to([sx + rng.uniform(-0.08, 0.08), garden_y + 0.65, 0])
            s._kind = col
            seeds.add(s)

        self.play(
            drop_group.animate.scale(0.80).move_to(target_drop_c),
            FadeIn(garden_box),
            run_time=0.9,
        )
        attach_drift(
            cells,
            (target_drop_c[0] - 0.72, target_drop_c[0] + 0.72, target_drop_c[1] - 1.05, target_drop_c[1] + 0.25),
            np.random.default_rng(7),
            speed=0.18,
        )
        self.play(FadeIn(seeds), run_time=0.4)
        self.play(*[s.animate.move_to([s.get_center()[0], soil.get_top()[1] + 0.06, 0]) for s in seeds],
                  run_time=0.85, rate_func=smooth)

        self.at("shade")
        # TEAL shade-loving seedlings grow lush with paired pointed leaves; AMBER stay small sprouts
        def make_leaf(pos, angle, length, width, color):
            leaf = VMobject(fill_color=color, fill_opacity=0.95, stroke_color=BG, stroke_width=0.8)
            p0 = np.array([0.0, 0.0, 0.0])
            p1 = np.array([length * 0.45, width, 0.0])
            p2 = np.array([length, 0.0, 0.0])
            p3 = np.array([length * 0.45, -width, 0.0])
            leaf.set_points_smoothly([p0, p1, p2, p3, p0])
            leaf.rotate(angle, about_point=ORIGIN)
            leaf.shift(pos)
            return leaf

        plants = VGroup()
        soil_top = soil.get_top()[1]
        for idx, s in enumerate(seeds):
            bx = s.get_center()[0]
            by = soil_top
            col = s._kind
            lean = rng.uniform(-0.12, 0.12)
            if col == TEAL_CELL:
                h = rng.uniform(1.75, 2.25)
                stem = VMobject(stroke_color=col, stroke_width=5.0, fill_opacity=0)
                stem.set_points_smoothly([
                    [bx, by, 0],
                    [bx + lean * 0.55, by + h * 0.48, 0],
                    [bx + lean, by + h, 0],
                ])
                stem.set_cap_style(CapStyleType.ROUND)
                plant = VGroup(stem)
                for frac, llen, lwid in ((0.38, 0.36, 0.11), (0.68, 0.40, 0.12), (0.94, 0.32, 0.10)):
                    sx = bx + lean * frac
                    sy = by + h * frac
                    plant.add(make_leaf(np.array([sx, sy, 0]), PI - 0.52, llen, lwid, col))
                    plant.add(make_leaf(np.array([sx, sy, 0]), 0.52, llen, lwid, col))
            else:
                h = rng.uniform(0.36, 0.56)
                stem = VMobject(stroke_color=col, stroke_width=3.8, fill_opacity=0)
                stem.set_points_smoothly([
                    [bx, by, 0],
                    [bx + lean * 0.4, by + h * 0.5, 0],
                    [bx + lean, by + h, 0],
                ])
                stem.set_cap_style(CapStyleType.ROUND)
                top_pt = np.array([bx + lean, by + h, 0])
                plant = VGroup(
                    stem,
                    make_leaf(top_pt, PI - 0.65, 0.22, 0.08, col),
                    make_leaf(top_pt, 0.65, 0.22, 0.08, col),
                )
            plants.add(plant)
        self.play(
            *[FadeOut(s, scale=0.4) for s in seeds],
            *[GrowFromPoint(p, np.array([s.get_center()[0], soil_top, 0])) for p, s in zip(plants, seeds)],
            run_time=2.0,
            rate_func=smooth,
        )

        self.at("conditions favor")
        # Dissolve garden back into enlarged drop at center
        for m in cells:
            m.clear_updaters()
        self.play(
            FadeOut(garden_box),
            FadeOut(seeds),
            FadeOut(plants),
            drop_group.animate.scale(1.0 / 0.80).move_to((0.0, -0.2, 0.0)),
            run_time=1.2,
        )
        attach_drift(cells, (-0.9, 0.9, -1.35, 0.3), np.random.default_rng(7), speed=0.22)
        self.finish()


class S03HsConditions(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        drop = make_drop(height=4.8, center=(0.0, -0.2, 0.0))
        cells = populate_drop_cells((0.0, -0.2, 0.0), scale=1.0, seed=7, teal_n=4, amber_n=4, gray_n=4, radius=0.14)
        sc = scope_tag("schematic")
        self.add(badge, drop, cells, sc)

        self.at("grow the drop")
        badge.hop_to(self, 1, run_time=0.6)

        vessel = make_vessel(width=3.6, height=4.2, center=(-0.6, -0.35, 0.0))
        for m in cells:
            m.clear_updaters()
        self.play(
            ReplacementTransform(drop, vessel),
            cells.animate.shift(LEFT * 0.6 + DOWN * 0.18),
            run_time=1.0,
        )
        attach_drift(cells, vessel.inner_bounds, np.random.default_rng(13), speed=0.20)

        self.at("chosen nutrient")
        nut_lab = T("chosen nutrient (only food)", size=28, color=NUTRIENT, weight=BOLD).next_to(vessel, UP, buff=0.25)
        nut_dots = add_nutrient_dots(vessel, n=16, radius=0.075, seed=31)
        start_dots = nut_dots.copy()
        for d in start_dots:
            d.clear_updaters()
            d.shift(UP * 2.2)
        self.play(FadeIn(nut_lab), run_time=0.4)
        self.play(
            *[ReplacementTransform(sd, nd) for sd, nd in zip(start_dots, nut_dots)],
            run_time=1.1,
        )

        self.at("gain an edge")
        # TEAL cells multiply as purple nutrient dots are consumed
        new_teal = VGroup()
        rng = np.random.default_rng(32)
        x0, x1, y0, y1 = vessel.inner_bounds
        for _ in range(2):
            nc = make_cell(TEAL_CELL, radius=0.13).move_to([rng.uniform(x0, x1), rng.uniform(y0, y1), 0])
            nc._kind = TEAL_CELL
            new_teal.add(nc)
        consumed = VGroup(*list(nut_dots)[:4])
        self.play(FadeOut(consumed, scale=0.3), FadeIn(new_teal, scale=0.4), run_time=1.3)
        attach_drift(new_teal, vessel.inner_bounds, rng, speed=0.20)

        self.at("called a culture")
        cult_lab = T("culture", size=32, color=TEXT, weight=BOLD).next_to(vessel, DOWN, buff=0.24)
        self.play(FadeIn(cult_lab), run_time=0.5)

        self.at("oxygen level")
        o2_val = ValueTracker(0.18)
        o2_c = np.array([3.95, 0.05, 0.0])
        track = Arc(radius=1.25, start_angle=PI, angle=-PI, arc_center=o2_c, stroke_color=GREY, stroke_width=10)
        val_arc = always_redraw(lambda: Arc(
            radius=1.25, start_angle=PI, angle=-PI * float(np.clip(o2_val.get_value(), 0.01, 1.0)),
            arc_center=o2_c, stroke_color=OXYGEN, stroke_width=10
        ))
        needle = always_redraw(lambda: Line(
            o2_c,
            o2_c + 1.02 * np.array([np.cos(PI - PI * o2_val.get_value()), np.sin(PI - PI * o2_val.get_value()), 0]),
            color=TEXT, stroke_width=5
        ))
        o2_title = T("oxygen", size=30, color=OXYGEN, weight=BOLD).move_to(o2_c + DOWN * 0.55)
        dial_group = VGroup(track, val_arc, needle, o2_title)
        self.play(FadeIn(dial_group), run_time=0.5)
        more_teal = VGroup()
        for _ in range(2):
            nc = make_cell(TEAL_CELL, radius=0.13).move_to([rng.uniform(x0, x1), rng.uniform(y0, y1), 0])
            nc._kind = TEAL_CELL
            more_teal.add(nc)
        self.play(
            o2_val.animate.set_value(0.68),
            FadeIn(more_teal, scale=0.4),
            run_time=2.2,
        )
        attach_drift(more_teal, vessel.inner_bounds, rng, speed=0.20)
        self.finish()


class S04HsEnrichment(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc = scope_tag("schematic")

        # Carry the ending state of S03HsConditions so there is no jump cut
        v_start = make_vessel(width=3.6, height=4.2, center=(-0.6, -0.35, 0.0))
        c_start = populate_vessel_cells(v_start, teal_n=8, amber_n=4, gray_n=4, radius=0.13, seed=41)
        nut_start = add_nutrient_dots(v_start, n=12, radius=0.075, seed=31)
        nut_start_lab = T("chosen nutrient (only food)", size=28, color=NUTRIENT, weight=BOLD).next_to(v_start, UP, buff=0.25)
        cult_start_lab = T("culture", size=32, color=TEXT, weight=BOLD).next_to(v_start, DOWN, buff=0.24)
        o2_c = np.array([3.95, 0.05, 0.0])
        dial_start = VGroup(
            Arc(radius=1.25, start_angle=PI, angle=-PI, arc_center=o2_c, stroke_color=GREY, stroke_width=10),
            Arc(radius=1.25, start_angle=PI, angle=-PI * 0.68, arc_center=o2_c, stroke_color=OXYGEN, stroke_width=10),
            Line(o2_c, o2_c + 1.02 * np.array([np.cos(PI - PI * 0.68), np.sin(PI - PI * 0.68), 0]), color=TEXT, stroke_width=5),
            T("oxygen", size=30, color=OXYGEN, weight=BOLD).move_to(o2_c + DOWN * 0.55),
        )

        # Target serial-transfer layout: three vessels left to right
        v1 = make_vessel(width=2.7, height=3.1, center=(-3.85, -0.05, 0.0))
        v2 = make_vessel(width=2.7, height=3.1, center=(0.0, -0.05, 0.0))
        v3 = make_vessel(width=2.7, height=3.1, center=(3.85, -0.05, 0.0))
        c1_init = populate_vessel_cells(v1, teal_n=8, amber_n=4, gray_n=4, radius=0.105, seed=41)
        nut1 = add_nutrient_dots(v1, n=8, radius=0.055, seed=45)

        # Condition legend anchored directly beneath vessel 1 (never floating in empty space)
        nut_tag = make_nutrient_indicator((0, 0, 0), "nutrient")
        ox_tag = make_oxy_indicator((0, 0, 0), "O₂")
        cond_tag = VGroup(nut_tag, ox_tag).arrange(RIGHT, buff=0.28).move_to((-3.85, -1.92, 0.0))

        bar_lab = T("share of culture", size=26, color=TEXT, weight=BOLD).move_to((-3.6, -2.68, 0.0))
        bar = make_stacked_bar(width=4.4, height=0.52, center=(0.6, -2.68, 0.0), teal_n=8, amber_n=4, gray_n=4)

        self.add(badge, sc, v_start, c_start, nut_start, nut_start_lab, cult_start_lab, dial_start)

        # Smooth transition from S03's single large culture + dial into v1 + anchored legend + bar
        for m in list(c_start) + list(nut_start):
            m.clear_updaters()
        self.play(
            ReplacementTransform(v_start, v1),
            ReplacementTransform(c_start, c1_init),
            ReplacementTransform(nut_start, nut1),
            FadeOut(nut_start_lab),
            FadeOut(cult_start_lab),
            ReplacementTransform(dial_start, ox_tag),
            FadeIn(nut_tag),
            FadeIn(bar_lab),
            FadeIn(bar),
            run_time=1.0,
        )
        attach_drift(c1_init, v1.inner_bounds, np.random.default_rng(41), speed=0.18)
        attach_drift(nut1, v1.inner_bounds, np.random.default_rng(45), speed=0.15)

        def make_sample_droplet(teal_n, amber_n, gray_n):
            """Small translucent sample droplet showing the mixed cells being transferred."""
            outer = Circle(radius=0.28, fill_color="#1E4657", fill_opacity=0.88, stroke_color=TEXT, stroke_width=2.0)
            dots = VGroup()
            colors = [TEAL_CELL] * teal_n + [AMBER_CELL] * amber_n + [GRAY_CELL] * gray_n
            for i, col in enumerate(colors):
                ang = i * TAU / max(1, len(colors))
                r = 0.13 if len(colors) > 1 else 0.0
                dots.add(Dot(radius=0.055, color=col).move_to([np.cos(ang) * r, np.sin(ang) * r, 0]))
            return VGroup(outer, dots)

        self.at("multiply faster")
        # Vessel 1 grows: TEAL +4, AMBER +1, GRAY +1 -> 12 teal, 5 amber, 5 gray
        rng = np.random.default_rng(42)
        x0, x1, y0, y1 = v1.inner_bounds
        extra1 = VGroup()
        for col, n in ((TEAL_CELL, 4), (AMBER_CELL, 1), (GRAY_CELL, 1)):
            for _ in range(n):
                m = make_cell(col, radius=0.105).move_to([rng.uniform(x0, x1), rng.uniform(y0, y1), 0])
                extra1.add(m)
        bar2 = make_stacked_bar(width=4.4, height=0.52, center=(0.6, -2.68, 0.0), teal_n=12, amber_n=5, gray_n=5)
        self.play(FadeIn(extra1, scale=0.4), Transform(bar, bar2), run_time=1.4)
        attach_drift(extra1, v1.inner_bounds, rng, speed=0.18)

        self.at("moving a little")
        # Transfer hop 1: v1 -> v2 with mixed sample droplet (3 teal, 1 amber, 1 gray)
        nut2 = add_nutrient_dots(v2, n=8, radius=0.055, seed=46)
        arrow1 = CurvedArrow(v1.get_top() + RIGHT * 0.25 + UP * 0.05,
                             v2.get_top() + LEFT * 0.25 + UP * 0.05,
                             angle=-0.75, color=TEXT, stroke_width=3.5)
        drop1 = make_sample_droplet(teal_n=3, amber_n=1, gray_n=1)
        drop1.move_to(v1.get_top() + RIGHT * 0.25 + UP * 0.05)
        c2_seed = populate_vessel_cells(v2, teal_n=3, amber_n=1, gray_n=1, radius=0.105, seed=43)
        c2_more = populate_vessel_cells(v2, teal_n=9, amber_n=2, gray_n=2, radius=0.105, seed=143)
        bar3 = make_stacked_bar(width=4.4, height=0.52, center=(0.6, -2.68, 0.0), teal_n=12, amber_n=3, gray_n=3)
        self.play(FadeIn(v2), FadeIn(nut2), Create(arrow1), MoveAlongPath(drop1, arrow1), run_time=0.95)
        self.play(FadeOut(drop1, scale=0.5), FadeIn(c2_seed, scale=0.6), run_time=0.35)
        self.play(LaggedStart(*[FadeIn(m, scale=0.35) for m in c2_more], lag_ratio=0.06), Transform(bar, bar3), run_time=0.8)

        self.at("again and again")
        # Transfer hop 2: v2 -> v3 with mixed sample droplet (4 teal, 1 amber, 1 gray)
        nut3 = add_nutrient_dots(v3, n=8, radius=0.055, seed=47)
        arrow2 = CurvedArrow(v2.get_top() + RIGHT * 0.25 + UP * 0.05,
                             v3.get_top() + LEFT * 0.25 + UP * 0.05,
                             angle=-0.75, color=TEXT, stroke_width=3.5)
        drop2 = make_sample_droplet(teal_n=4, amber_n=1, gray_n=1)
        drop2.move_to(v2.get_top() + RIGHT * 0.25 + UP * 0.05)
        c3_seed = populate_vessel_cells(v3, teal_n=4, amber_n=1, gray_n=1, radius=0.105, seed=44)
        c3_more = populate_vessel_cells(v3, teal_n=12, amber_n=1, gray_n=1, radius=0.105, seed=144)
        bar4 = make_stacked_bar(width=4.4, height=0.52, center=(0.6, -2.68, 0.0), teal_n=16, amber_n=2, gray_n=2)
        self.play(FadeIn(v3), FadeIn(nut3), Create(arrow2), MoveAlongPath(drop2, arrow2), run_time=0.95)
        self.play(FadeOut(drop2, scale=0.5), FadeIn(c3_seed, scale=0.6), run_time=0.35)
        self.play(LaggedStart(*[FadeIn(m, scale=0.35) for m in c3_more], lag_ratio=0.05), Transform(bar, bar4), run_time=0.95)

        self.at("enrichment")
        enr_lab = T("enriched culture", size=28, color=TEAL_CELL, weight=BOLD).next_to(v3, DOWN, buff=0.18)
        self.play(FadeIn(enr_lab), v3.glass.animate.set_stroke(color=TEAL_CELL, width=4.5), run_time=0.6)
        self.finish()


class S05HsIsolate(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc = scope_tag("schematic")

        # Enriched vessel at left
        v_left = make_vessel(width=2.3, height=2.9, center=(-4.55, -0.35, 0.0))
        c_left = populate_vessel_cells(v_left, teal_n=10, amber_n=2, gray_n=2, radius=0.095, seed=51)
        v_left_lab = T("enriched", size=26, color=TEAL_CELL, weight=BOLD).next_to(v_left, DOWN, buff=0.18)

        # Solid growth surface (agar dish) at center
        plate_c = np.array([-0.15, -0.35, 0.0])
        plate = Ellipse(width=4.8, height=3.4, stroke_color=TEXT, stroke_width=3.5,
                        fill_color="#2A2630", fill_opacity=0.90).move_to(plate_c)
        plate_lab = T("solid surface", size=26, color=TEXT).next_to(plate, DOWN, buff=0.18)

        # Fresh liquid vessel at right
        v_right = make_vessel(width=2.3, height=2.9, center=(4.55, -0.35, 0.0))
        v_right_lab = T("fresh liquid", size=26, color=TEXT).next_to(v_right, DOWN, buff=0.18)

        self.add(badge, sc, v_left, c_left, v_left_lab, plate, plate_lab)

        self.at("spread cells")
        # Positions far apart, comfortably inside the ellipse
        spots = [
            (plate_c + np.array([-1.05, 0.35, 0.0]), TEAL_CELL, True),
            (plate_c + np.array([0.85, 0.35, 0.0]), TEAL_CELL, True),
            (plate_c + np.array([-0.15, -0.78, 0.0]), TEAL_CELL, True),
            (plate_c + np.array([1.25, -0.45, 0.0]), AMBER_CELL, False),
            (plate_c + np.array([-1.25, -0.58, 0.0]), GRAY_CELL, False),
        ]
        # Schematic transfer loop
        loop_handle = Line(ORIGIN, UP * 0.9, color=TEXT, stroke_width=3.5)
        loop_tip = Circle(radius=0.12, stroke_color=TEXT, stroke_width=2.8, fill_opacity=0).next_to(loop_handle, DOWN, buff=0)
        tool = VGroup(loop_handle, loop_tip).move_to(v_left.get_top() + UP * 0.45)

        singles = VGroup(*[
            make_cell(col, radius=0.095).move_to(pos)
            for pos, col, _ in spots
        ])
        self.play(FadeIn(tool), run_time=0.3)
        self.play(tool.animate.move_to(plate_c + UP * 0.7), run_time=0.9)
        self.play(FadeIn(singles, scale=0.4), run_time=0.8)
        self.play(FadeOut(tool), run_time=0.3)

        self.at("multiply in place")
        rng = np.random.default_rng(52)
        colonies = VGroup()
        for idx, (pos, col, grows) in enumerate(spots):
            if not grows:
                continue
            cluster = VGroup()
            for j in range(10):
                ang = j * TAU / 10.0 + rng.uniform(-0.15, 0.15)
                rad = rng.uniform(0.14, 0.34)
                d = make_cell(col, radius=0.085).move_to(pos + np.array([np.cos(ang) * rad, np.sin(ang) * rad, 0]))
                cluster.add(d)
            colonies.add(cluster)
        self.play(FadeIn(colonies, scale=0.4), run_time=1.8)

        self.at("called colonies")
        col_lab = T("colony", size=26, color=TEAL_CELL, weight=BOLD).move_to(plate_c + np.array([-1.05, 0.96, 0.0]))
        self.play(FadeIn(col_lab), run_time=0.5)

        self.at("transfer cells")
        cand_pos = spots[1][0]
        cand_ring = Circle(radius=0.48, stroke_color=GOLD, stroke_width=4, fill_opacity=0).move_to(cand_pos)
        cand_lab = T("candidate", size=26, color=GOLD, weight=BOLD).move_to(plate_c + np.array([0.85, 1.04, 0.0]))
        self.play(FadeIn(cand_ring), FadeIn(cand_lab), FadeIn(v_right), FadeIn(v_right_lab), run_time=0.6)

        pick_dot = Circle(radius=0.14, fill_color=TEAL_CELL, fill_opacity=0.9, stroke_color=WHITE, stroke_width=2).move_to(cand_pos)
        hop_arc = CurvedArrow(cand_pos, v_right.get_top() + DOWN * 0.15, angle=-0.55, color=GOLD, stroke_width=3.5)
        self.play(Create(hop_arc), MoveAlongPath(pick_dot, hop_arc), run_time=1.2)

        self.at("fresh suitable liquid")
        unchecked_cells = populate_vessel_cells(v_right, unchecked_n=8, radius=0.105, seed=53)
        cand_cult_lab = T("candidate culture", size=26, color=UNCHECKED, weight=BOLD).next_to(v_right, DOWN, buff=0.18)
        self.play(
            FadeOut(pick_dot),
            FadeIn(unchecked_cells, scale=0.4),
            swap(v_right_lab, cand_cult_lab, run_time=0.6),
            run_time=1.0,
        )
        self.finish()


class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc = scope_tag("schematic")

        v_mid = make_vessel(width=2.8, height=3.3, center=(0.0, 0.0, 0.0))
        cells = populate_vessel_cells(v_mid, unchecked_n=10, radius=0.105, seed=61)
        cand_lab = T("candidate culture", size=26, color=UNCHECKED, weight=BOLD).next_to(v_mid, DOWN, buff=0.18)
        self.add(badge, sc, v_mid, cells, cand_lab)

        # Three small schematic objects (no people, no bodies, no faces)
        # 1. Starter-culture jar
        jar_body = RoundedRectangle(corner_radius=0.14, width=1.1, height=1.25, stroke_color=TEXT,
                                    stroke_width=2.8, fill_color=TEAL_CELL, fill_opacity=0.22)
        jar_lid = Rectangle(width=1.2, height=0.24, fill_color=GOLD, fill_opacity=0.85,
                            stroke_color=TEXT, stroke_width=2).next_to(jar_body, UP, buff=0.0)
        jar_lab = T("food microbiologist", size=24, color=TEXT, weight=BOLD)
        jar = VGroup(VGroup(jar_body, jar_lid), jar_lab).arrange(DOWN, buff=0.14).move_to((-4.3, -0.35, 0.0))

        # 2. Wastewater treatment tank
        tank_body = Rectangle(width=1.55, height=1.05, stroke_color=TEXT, stroke_width=2.8,
                              fill_color=WASTE, fill_opacity=0.28)
        pipe_in = Line(tank_body.get_left() + LEFT * 0.35 + UP * 0.25, tank_body.get_left() + UP * 0.25,
                       color=TEXT, stroke_width=3)
        pipe_out = Line(tank_body.get_right() + DOWN * 0.25, tank_body.get_right() + RIGHT * 0.35 + DOWN * 0.25,
                        color=TEXT, stroke_width=3)
        tank_lab = T("wastewater engineer", size=24, color=TEXT, weight=BOLD)
        tank = VGroup(VGroup(tank_body, pipe_in, pipe_out), tank_lab).arrange(DOWN, buff=0.14).move_to((4.3, 0.85, 0.0))

        # 3. Clinical culture dish
        dish = Circle(radius=0.62, stroke_color=TEXT, stroke_width=2.8, fill_color="#3A252C", fill_opacity=0.55)
        dots = VGroup(*[Dot(dish.get_center() + np.array([dx, dy, 0]), radius=0.075, color=AMBER_CELL)
                        for dx, dy in ((-0.22, 0.16), (0.20, -0.10), (-0.06, -0.25))])
        dish_lab = T("clinical microbiologist", size=24, color=TEXT, weight=BOLD)
        clinical = VGroup(VGroup(dish, dots), dish_lab).arrange(DOWN, buff=0.14).move_to((4.3, -1.65, 0.0))

        self.at("food microbiologists")
        self.play(FadeIn(jar, scale=0.85), run_time=0.55)

        self.at("wastewater engineers")
        self.play(FadeIn(tank, scale=0.85), run_time=0.55)

        self.at("clinical microbiologists")
        self.play(FadeIn(clinical, scale=0.85), run_time=0.55)

        self.wait(1.9)
        self.play(FadeOut(jar), FadeOut(tank), FadeOut(clinical), run_time=0.5)
        self.finish()


class S07ColComparison(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc = scope_tag("schematic")
        w = build_comparison_world(t_val=0.0, left_cells=6, right_cells=6, show_plot=True, with_labels=False)
        self.add(badge, sc, w.v_left, w.c_left, w.P)

        self.at("does the chosen")
        badge.hop_to(self, 2, run_time=0.6)

        self.at("start two cultures")
        self.play(FadeIn(w.v_right), FadeIn(w.c_right), run_time=0.8)

        self.at("match their conditions")
        self.play(FadeIn(w.ox_left), FadeIn(w.ox_right), run_time=0.7)

        self.at("adding the chosen nutrient")
        self.play(FadeIn(w.nut_left), FadeIn(w.lab_left), FadeIn(w.lab_right), run_time=0.9)

        self.at("count cells")
        # Small tally inset beside left vessel counting 1..6, clear of 'cell count'
        tally_n = ValueTracker(1.0)
        tally_box = RoundedRectangle(corner_radius=0.12, width=1.9, height=0.80,
                                     stroke_color=TEAL_CELL, stroke_width=2.5, fill_color=BG, fill_opacity=0.92)
        tally_box.move_to((-5.35, 0.72, 0.0))
        tally_num = always_redraw(lambda: M(f"count: {int(tally_n.get_value())}", 24, TEXT).move_to(tally_box))
        self.play(FadeIn(tally_box), FadeIn(tally_num), run_time=0.45)
        self.play(tally_n.animate.set_value(6.9), run_time=0.95, rate_func=linear)
        self.play(FadeOut(tally_box), FadeOut(tally_num), run_time=0.35)

        t = ValueTracker(0.05)
        live_solid = w.P.live_curve(curve_with_nutrient, t, color=NUTRIENT, width=6)
        live_dash = always_redraw(lambda: DashedVMobject(
            w.P.curve(curve_without_nutrient, x0=0, x1=max(0.06, t.get_value()), color=TEXT, width=4.5),
            num_dashes=max(4, int(2.6 * max(1.0, t.get_value())))
        ))
        self.add(live_solid, live_dash)
        self.play(t.animate.set_value(1.8), run_time=0.75, rate_func=linear)
        self.finish()


class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        sc = scope_tag("schematic")
        w = build_comparison_world(t_val=1.8, left_cells=6, right_cells=6, show_plot=True, with_labels=True)
        self.add(badge, sc, w)

        t = ValueTracker(1.8)
        live_solid = w.P.live_curve(curve_with_nutrient, t, color=NUTRIENT, width=6)
        live_dash = always_redraw(lambda: DashedVMobject(
            w.P.curve(curve_without_nutrient, x0=0, x1=max(0.06, t.get_value()), color=TEXT, width=4.5),
            num_dashes=max(4, int(2.6 * max(1.0, t.get_value())))
        ))
        self.add(live_solid, live_dash)

        self.at("multiply with the nutrient")
        rng = np.random.default_rng(81)
        x0, x1, y0, y1 = w.v_left.inner_bounds
        extra_left = VGroup(*[
            make_cell(UNCHECKED, radius=0.10, unchecked=True).move_to([rng.uniform(x0, x1), rng.uniform(y0, y1), 0])
            for _ in range(10)
        ])
        rx0, rx1, ry0, ry1 = w.v_right.inner_bounds
        extra_right = VGroup(*[
            make_cell(UNCHECKED, radius=0.10, unchecked=True).move_to([rng.uniform(rx0, rx1), rng.uniform(ry0, ry1), 0])
            for _ in range(2)
        ])
        self.play(
            t.animate.set_value(9.7),
            FadeIn(extra_left, scale=0.4),
            FadeIn(extra_right, scale=0.4),
            run_time=2.8,
            rate_func=linear,
        )
        attach_drift(extra_left, w.v_left.inner_bounds, rng, speed=0.18)
        attach_drift(extra_right, w.v_right.inner_bounds, rng, speed=0.16)
        self.play(FadeIn(w.end_l_lab), FadeIn(w.end_r_lab), run_time=0.5)

        self.at("what can we conclude")
        q = question_card("What can we conclude about the nutrient?", y=-3.25, size=30, max_w=10.0)
        self.play(FadeIn(q.question), run_time=0.55)
        self.finish()


class S09Pause(PredictPause):
    QUESTION = "What can we conclude about the nutrient?"
    SECONDS = 4.5
    RING_AT = (5.9, -2.35, 0)
    CARD = {"y": -3.25, "size": 30, "max_w": 10.0}

    def backdrop(self):
        w = build_comparison_world(t_val=9.7, left_cells=16, right_cells=8, show_plot=True, with_labels=True)
        return VGroup(w, w.solid_line, w.dashed_line, w.end_l_lab, w.end_r_lab, scope_tag("schematic"))


class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        sc = scope_tag("schematic")
        w = build_comparison_world(t_val=9.7, left_cells=16, right_cells=8, show_plot=True, with_labels=True)
        self.add(badge, sc, w, w.solid_line, w.dashed_line, w.end_l_lab, w.end_r_lab)

        self.at("only difference")
        start_pt = Dot(w.P.pt(0, curve_with_nutrient(0)), radius=0.16, stroke_color=GOLD,
                       stroke_width=4, fill_color=GOLD, fill_opacity=0.25)
        nut_ring = SurroundingRectangle(w.v_left.liq, color=NUTRIENT, stroke_width=4.5, buff=0.06, corner_radius=0.14)
        self.play(FadeIn(start_pt, scale=1.4), Create(nut_ring), run_time=0.9)

        self.at("increased growth")
        # Vertical start-to-end brackets on right edge of plot
        p_s0 = w.P.pt(9.85, curve_with_nutrient(0))
        p_s1 = w.P.pt(9.85, curve_with_nutrient(9.7))
        br_solid = Line(p_s0, p_s1, color=NUTRIENT, stroke_width=7)
        br_solid_caps = VGroup(
            Line(p_s0 + LEFT * 0.14, p_s0 + RIGHT * 0.14, color=NUTRIENT, stroke_width=5),
            Line(p_s1 + LEFT * 0.14, p_s1 + RIGHT * 0.14, color=NUTRIENT, stroke_width=5),
        )
        p_d0 = w.P.pt(10.15, curve_without_nutrient(0))
        p_d1 = w.P.pt(10.15, curve_without_nutrient(9.7))
        br_dash = Line(p_d0, p_d1, color=TEXT, stroke_width=5)
        self.play(FadeOut(nut_ring), Create(br_solid), Create(br_solid_caps), Create(br_dash), run_time=0.9)
        pulse(br_solid, base=7.0, amp=2.8, speed=4.5)

        self.at("if just one kind")
        mag_c = np.array([-5.35, 1.05, 0.0])
        mag = Circle(radius=0.68, stroke_color=GOLD, stroke_width=3.5, fill_color=BG, fill_opacity=0.94).move_to(mag_c)
        mag_cells = VGroup(
            make_cell(UNCHECKED, radius=0.14, unchecked=True).move_to(mag_c + np.array([-0.19, -0.09, 0])),
            make_cell(UNCHECKED, radius=0.14, unchecked=True).move_to(mag_c + np.array([0.18, 0.12, 0])),
        )
        q_cell = T("?", size=30, color=GOLD, weight=BOLD).move_to(mag_c + np.array([0.26, -0.32, 0]))
        self.play(FadeIn(mag), FadeIn(mag_cells), FadeIn(q_cell), run_time=0.65)

        self.at("cannot reveal how")
        # Place '?' cleanly in empty upper glass neck space above liquid meniscus
        q_nut = T("?", size=34, color=NUTRIENT, weight=BOLD).move_to(w.v_left.center_pt + UP * 0.72)
        q_bg = Circle(radius=0.28, fill_color=BG, fill_opacity=0.90, stroke_color=NUTRIENT, stroke_width=2.5).move_to(q_nut)
        self.play(FadeIn(q_bg), FadeIn(q_nut), run_time=0.6)
        self.finish()


class S11GradPurity(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        sc = scope_tag("schematic")

        # Part A: possible mixed colony inset
        inset_c = np.array([0.0, -0.2, 0.0])
        inset_box = RoundedRectangle(corner_radius=0.18, width=8.6, height=4.4,
                                     stroke_color=TEXT, stroke_width=2.8, fill_opacity=0.06, fill_color=TEXT).move_to(inset_c)
        inset_head = T("possible mixed colony", size=30, color=GOLD, weight=BOLD).next_to(inset_box, UP, buff=0.18)

        teal_pair = make_cell(TEAL_CELL, radius=0.22).move_to(inset_c + np.array([-0.22, 0.0, 0]))
        amber_pair = make_cell(AMBER_CELL, radius=0.22).move_to(inset_c + np.array([0.22, 0.0, 0]))
        pair = VGroup(teal_pair, amber_pair)

        self.add(badge, sc, inset_box, inset_head, pair)

        self.at("a colony can")
        badge.hop_to(self, 3, run_time=0.6)

        # Divide together into one mixed patch
        rng = np.random.default_rng(111)
        patch = VGroup()
        for i in range(14):
            col = TEAL_CELL if i % 2 == 0 else AMBER_CELL
            ang = i * TAU / 14.0
            rad = rng.uniform(0.25, 0.85)
            patch.add(make_cell(col, radius=0.18).move_to(inset_c + np.array([np.cos(ang) * rad, np.sin(ang) * rad, 0])))
        self.play(FadeIn(patch, scale=0.4), run_time=1.3)

        self.at("looks cannot")
        gray_pair = VGroup(
            make_cell(GRAY_CELL, radius=0.26).move_to(inset_c + LEFT * 0.55),
            make_cell(GRAY_CELL, radius=0.26).move_to(inset_c + RIGHT * 0.55),
        )
        self.play(FadeOut(patch), ReplacementTransform(pair, gray_pair), run_time=0.8)

        self.at("compare dna")
        seq1 = M("ATGCTAGCTA", size=30, color=TEAL_CELL).move_to(inset_c + np.array([-1.65, 0.65, 0]))
        tag1 = chip("kind A", color=TEAL_CELL, size=26).next_to(seq1, RIGHT, buff=0.55)
        seq2 = M("CGATAGCGTT", size=30, color=AMBER_CELL).move_to(inset_c + np.array([-1.65, -0.55, 0]))
        tag2 = chip("kind B", color=AMBER_CELL, size=26).next_to(seq2, RIGHT, buff=0.55)
        arr1 = Arrow(seq1.get_right() + RIGHT * 0.08, tag1.get_left() + LEFT * 0.08, buff=0, color=TEAL_CELL, stroke_width=3.5)
        arr2 = Arrow(seq2.get_right() + RIGHT * 0.08, tag2.get_left() + LEFT * 0.08, buff=0, color=AMBER_CELL, stroke_width=3.5)
        self.play(
            gray_pair.animate.shift(LEFT * 3.1),
            FadeIn(seq1), FadeIn(arr1), FadeIn(tag1),
            FadeIn(seq2), FadeIn(arr2), FadeIn(tag2),
            run_time=1.0,
        )

        self.at("for each recipe")
        # Clear inset completely, show two no-sample control vessels
        part_a = VGroup(inset_box, inset_head, gray_pair, seq1, arr1, tag1, seq2, arr2, tag2)
        v_ctrl_l = make_vessel(width=2.6, height=3.1, center=(-2.65, -0.35, 0.0))
        v_ctrl_r = make_vessel(width=2.6, height=3.1, center=(2.65, -0.35, 0.0))
        nut_ctrl = add_nutrient_dots(v_ctrl_l, n=12, radius=0.06, seed=112)
        lab_cl = T("with nutrient", size=26, color=NUTRIENT, weight=BOLD).next_to(v_ctrl_l, UP, buff=0.18)
        lab_cr = T("without nutrient", size=26, color=TEXT, weight=BOLD).next_to(v_ctrl_r, UP, buff=0.18)
        ns_l = T("no sample", size=24, color=GOLD, weight=BOLD).next_to(v_ctrl_l, DOWN, buff=0.16)
        ns_r = T("no sample", size=24, color=GOLD, weight=BOLD).next_to(v_ctrl_r, DOWN, buff=0.16)
        self.play(
            FadeOut(part_a),
            FadeIn(v_ctrl_l), FadeIn(v_ctrl_r), FadeIn(nut_ctrl),
            FadeIn(lab_cl), FadeIn(lab_cr), FadeIn(ns_l), FadeIn(ns_r),
            run_time=0.9,
        )

        self.at("neither should")
        cnt_l = M("count: 0", size=26, color=TEXT).next_to(ns_l, DOWN, buff=0.18)
        cnt_r_val = ValueTracker(0.0)
        cnt_r = always_redraw(lambda: M(f"count: {int(cnt_r_val.get_value())}", size=26,
                                        color=RED if cnt_r_val.get_value() >= 1 else TEXT).next_to(ns_r, DOWN, buff=0.18))
        self.play(FadeIn(cnt_l), FadeIn(cnt_r), run_time=0.5)

        self.at("growth warns")
        stray = populate_vessel_cells(v_ctrl_r, gray_n=8, radius=0.105, seed=113)
        warn_lab = T("hypothetical: contamination", size=26, color=RED, weight=BOLD).move_to((2.65, 2.25, 0.0))
        self.play(
            FadeIn(warn_lab),
            FadeIn(stray, scale=0.4),
            cnt_r_val.animate.set_value(8.0),
            run_time=1.3,
        )
        self.finish()


class S12GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        sc = scope_tag("schematic")

        # Beat 1: return to original drop beside slow-growing culture vessel
        drop = make_drop(height=3.6, center=(-3.85, -0.35, 0.0))
        d_cells = populate_drop_cells((-3.85, -0.35, 0.0), scale=0.72, seed=121, teal_n=5, amber_n=4, gray_n=4, radius=0.12)
        v_slow = make_vessel(width=2.8, height=3.4, center=(0.45, -0.35, 0.0))
        slow_cells = populate_vessel_cells(v_slow, teal_n=2, radius=0.12, seed=122)

        # Unnumbered calendar icon on right
        cal_body = RoundedRectangle(corner_radius=0.14, width=1.9, height=2.0, stroke_color=TEXT,
                                    stroke_width=3, fill_color=BG, fill_opacity=0.95).move_to((4.35, -0.35, 0.0))
        cal_top = Rectangle(width=1.9, height=0.45, fill_color=GOLD, fill_opacity=0.9,
                            stroke_color=TEXT, stroke_width=2).align_to(cal_body, UP).set_x(4.35)
        cal_lab = T("weeks", size=26, color=TEXT, weight=BOLD).next_to(cal_body, DOWN, buff=0.16)
        cal_page = Rectangle(width=1.55, height=1.1, fill_color="#2A323D", fill_opacity=0.9,
                             stroke_color=GREY, stroke_width=1.8).move_to((4.35, -0.58, 0.0))
        cal = VGroup(cal_body, cal_top, cal_page, cal_lab)

        self.add(badge, sc, drop, d_cells, v_slow, slow_cells, cal)

        self.at("grow so slowly")
        # Flip unnumbered calendar pages steadily while TEAL divides very slowly (just +1 cell)
        rng = np.random.default_rng(123)
        x0, x1, y0, y1 = v_slow.inner_bounds
        extra_slow = VGroup()
        for step in range(3):
            flip = cal_page.copy().set_stroke(color=GOLD)
            self.play(flip.animate.shift(DOWN * 0.6 + RIGHT * 0.3).set_opacity(0), run_time=0.65)
            self.remove(flip)
            if step == 1:
                nc = make_cell(TEAL_CELL, radius=0.12).move_to([rng.uniform(x0, x1), rng.uniform(y0, y1), 0])
                self.play(FadeIn(nc, scale=0.5), run_time=0.4)
                attach_drift(VGroup(nc), v_slow.inner_bounds, rng, speed=0.14)
                extra_slow.add(nc)

        self.at("need neighbors")
        # Beat 2: clear all updaters and remove both slow_cells and extra_slow cleanly
        for m in list(slow_cells) + list(extra_slow):
            m.clear_updaters()
        self.play(FadeOut(cal), FadeOut(v_slow), FadeOut(slow_cells), FadeOut(extra_slow), run_time=0.5)
        self.remove(slow_cells, extra_slow)
        teal_m = make_cell(TEAL_CELL, radius=0.38).move_to((0.15, -0.25, 0.0))
        amber_m = make_cell(AMBER_CELL, radius=0.38).move_to((3.65, -0.25, 0.0))
        t_lab = T("neighbor needed", size=24, color=TEAL_CELL, weight=BOLD).next_to(teal_m, DOWN, buff=0.28)
        a_lab = T("partner", size=24, color=AMBER_CELL, weight=BOLD).next_to(amber_m, DOWN, buff=0.28)
        waste_sqs = VGroup(*[
            Square(side_length=0.22, fill_color=WASTE, fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.5)
            .move_to(teal_m.get_right() + RIGHT * (0.42 + i * 0.34) + UP * ((i % 2) * 0.25 - 0.12))
            for i in range(4)
        ])
        w_lab = T("waste", size=24, color=WASTE, weight=BOLD).next_to(waste_sqs, UP, buff=0.18)
        self.play(FadeIn(teal_m), FadeIn(amber_m), FadeIn(t_lab), FadeIn(a_lab), FadeIn(waste_sqs), FadeIn(w_lab), run_time=0.7)

        self.at("remove waste")
        self.play(*[sq.animate.move_to(amber_m.get_center()).scale(0.15).set_opacity(0) for sq in waste_sqs],
                  run_time=1.0)
        teal_div = make_cell(TEAL_CELL, radius=0.36).move_to(teal_m.get_center() + UP * 0.92)
        self.play(FadeOut(w_lab), FadeIn(teal_div, scale=0.4), run_time=0.65)

        self.at("when growth fails")
        # Beat 3: separate hypothetical vessel labeled 'no detectable growth' beside drop with '?'
        self.play(FadeOut(teal_m), FadeOut(teal_div), FadeOut(amber_m), FadeOut(t_lab), FadeOut(a_lab), run_time=0.45)
        v_fail = make_vessel(width=2.8, height=3.4, center=(2.85, -0.35, 0.0))
        fail_lab = T("no detectable growth", size=26, color=GOLD, weight=BOLD).next_to(v_fail, UP, buff=0.2)
        q_between = T("?", size=64, color=GOLD, weight=BOLD).move_to((-0.55, -0.35, 0.0))
        self.play(FadeIn(v_fail), FadeIn(fail_lab), FadeIn(q_between), run_time=0.8)
        self.finish()


class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        sc = scope_tag("schematic")

        # Carried culture vessel on left
        v_main = make_vessel(width=2.5, height=3.1, center=(-4.25, -0.35, 0.0))
        cells = populate_vessel_cells(v_main, teal_n=8, amber_n=3, gray_n=2, radius=0.10, seed=131)
        self.add(badge, sc, v_main, cells)

        # Object 1: Ammonia-oxidizing archaea tube (GREEN cell)
        tube = RoundedRectangle(corner_radius=0.32, width=1.1, height=2.2, stroke_color=TEXT,
                                stroke_width=3, fill_color="#1D3E4C", fill_opacity=0.65)
        g_cell = make_cell(AMMONIA_ARCHAEA, radius=0.24).move_to(tube.get_center() + DOWN * 0.2)
        obj1_lab = T("ammonia-oxidizing\narchaea", size=24, color=AMMONIA_ARCHAEA, weight=BOLD)
        obj1 = VGroup(VGroup(tube, g_cell), obj1_lab).arrange(DOWN, buff=0.18).move_to((-0.1, -0.35, 0.0))

        # Object 2: Asgard archaeon (PINK with branching protrusions) + AMBER partner + tiny fork tree (no arrow!)
        as_frame = RoundedRectangle(corner_radius=0.16, width=3.1, height=2.2, stroke_color=TEXT,
                                    stroke_width=2.6, fill_color="#1D3E4C", fill_opacity=0.45)
        p_c = as_frame.get_center() + LEFT * 0.55 + DOWN * 0.1
        p_core = make_cell(ASGARD_ARCHAEA, radius=0.24).move_to(p_c)
        arms = VGroup(*[
            Line(p_c, p_c + np.array([np.cos(a) * 0.52, np.sin(a) * 0.52, 0]),
                 color=ASGARD_ARCHAEA, stroke_width=4)
            for a in (0.4, 1.5, 2.7, 3.9, 5.1)
        ])
        partner = make_cell(AMBER_CELL, radius=0.20).move_to(as_frame.get_center() + RIGHT * 0.62 + DOWN * 0.1)
        # Tiny relationship fork (lines only, NO arrow)
        tree_base = as_frame.get_top() + DOWN * 0.35 + RIGHT * 0.95
        fork = VGroup(
            Line(tree_base + LEFT * 0.35 + DOWN * 0.16, tree_base, color=TEXT, stroke_width=2.5),
            Line(tree_base, tree_base + RIGHT * 0.28 + UP * 0.16, color=ASGARD_ARCHAEA, stroke_width=2.5),
            Line(tree_base, tree_base + RIGHT * 0.28 + DOWN * 0.16, color=TEXT, stroke_width=2.5),
        )
        obj2_lab = T("Asgard archaea", size=24, color=ASGARD_ARCHAEA, weight=BOLD)
        obj2 = VGroup(VGroup(as_frame, arms, p_core, partner, fork), obj2_lab).arrange(DOWN, buff=0.18).move_to((4.15, -0.35, 0.0))

        self.at("oxidize ammonia")
        self.play(FadeIn(obj1, scale=0.88), run_time=0.65)

        self.at("asgard")
        self.play(FadeIn(obj2, scale=0.88), run_time=0.65)

        self.wait(1.6)
        self.play(FadeOut(obj1), FadeOut(obj2), run_time=0.6)
        self.finish()


class S14Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        sc = scope_tag("schematic")

        # Full HopLadder at frame left
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.8, y_bottom=-2.45, spacing=1.35, text_w=6.9,
                        hex_h=0.65, level_size=22, title_size=22)

        # Compact story sequence at right: drop -> enriched vessel -> separated colony -> transfer to candidate vessel
        top_c = np.array([3.85, 1.15, 0.0])
        drop = make_drop(height=2.1, center=top_c)
        d_cells = populate_drop_cells(top_c, scale=0.42, seed=141, teal_n=4, amber_n=4, gray_n=3, radius=0.12)

        v_enr = make_vessel(width=1.95, height=2.15, center=top_c)
        e_cells = populate_vessel_cells(v_enr, teal_n=9, amber_n=2, gray_n=1, radius=0.09, seed=142)

        # Separated-colony plate (bottom-left of right zone)
        plate_c = np.array([2.55, -1.35, 0.0])
        plate = Ellipse(width=2.25, height=1.40, stroke_color=TEXT, stroke_width=2.6,
                        fill_color="#2A2630", fill_opacity=0.90).move_to(plate_c)
        rng = np.random.default_rng(144)
        col_spots = [
            (plate_c + np.array([-0.55, 0.22, 0.0]), TEAL_CELL, True),
            (plate_c + np.array([0.45, 0.20, 0.0]), TEAL_CELL, True),
            (plate_c + np.array([-0.10, -0.32, 0.0]), TEAL_CELL, True),
            (plate_c + np.array([0.62, -0.25, 0.0]), AMBER_CELL, False),
            (plate_c + np.array([-0.68, -0.28, 0.0]), GRAY_CELL, False),
        ]
        plate_items = VGroup()
        for pos, col, grows in col_spots:
            plate_items.add(make_cell(col, radius=0.065).move_to(pos))
            if grows:
                for j in range(5):
                    ang = j * TAU / 5.0 + rng.uniform(-0.2, 0.2)
                    plate_items.add(make_cell(col, radius=0.055).move_to(pos + np.array([np.cos(ang) * 0.13, np.sin(ang) * 0.13, 0])))
        cand_spot = col_spots[1][0]
        pick_ring = Circle(radius=0.23, stroke_color=GOLD, stroke_width=3.0, fill_opacity=0).move_to(cand_spot)

        # Candidate vessel (bottom-right of right zone, pure white-outline cells)
        v_cand = make_vessel(width=1.85, height=2.0, center=(5.05, -1.25, 0.0))
        u_cells = populate_vessel_cells(v_cand, unchecked_n=8, radius=0.09, seed=143)
        u_lab = T("candidate culture", size=22, color=UNCHECKED, weight=BOLD).next_to(v_cand, DOWN, buff=0.14)

        self.add(badge, sc, drop, d_cells)

        self.at("enrichment")
        g0 = lad.fill(0, "Growth favors certain microbes")
        self.play(ReplacementTransform(badge, lad), FadeIn(g0), run_time=0.6)

        self.at("the")
        g1 = lad.fill(1, "Enrich, then separate")
        for m in d_cells:
            m.clear_updaters()
        # Clean cross-fade/scale (no self-intersecting bowtie morph)
        self.play(
            FadeIn(g1),
            FadeOut(drop, scale=0.85),
            FadeOut(d_cells, scale=0.85),
            FadeIn(v_enr, scale=0.92),
            FadeIn(e_cells, scale=0.92),
            run_time=0.55,
        )

        self.at("of")
        g2 = lad.fill(2, "Compare growth under matched conditions")
        arr_to_plate = Arrow(v_enr.get_bottom() + LEFT * 0.35 + DOWN * 0.04,
                             plate.get_top() + UP * 0.05, buff=0.04, color=TEXT, stroke_width=2.8, max_tip_length_to_length_ratio=0.22)
        self.play(
            FadeIn(g2),
            Create(arr_to_plate),
            FadeIn(plate, scale=0.9),
            FadeIn(plate_items, scale=0.7),
            run_time=0.55,
        )

        self.at("microbes")
        g3 = lad.fill(3, "Check purity, sterility and limits")
        pick_arc = CurvedArrow(cand_spot, v_cand.get_top() + DOWN * 0.08, angle=-0.55, color=GOLD, stroke_width=3.0)
        pick_dot = Circle(radius=0.10, fill_color=TEAL_CELL, fill_opacity=0.95, stroke_color=WHITE, stroke_width=1.8).move_to(cand_spot)
        self.play(
            FadeIn(g3),
            FadeIn(pick_ring),
            FadeIn(v_cand, scale=0.92),
            Create(pick_arc),
            MoveAlongPath(pick_dot, pick_arc),
            run_time=0.75,
        )

        self.at("isolate")
        self.play(
            FadeOut(pick_dot, scale=0.4),
            FadeIn(u_cells, scale=0.4),
            run_time=0.55,
        )
        self.play(FadeIn(u_lab), run_time=0.4)
        self.finish()


class S15End(EndCard):
    LINE = "Enrichment favors the growth of selected microbes,\nmaking them easier to isolate and study."
