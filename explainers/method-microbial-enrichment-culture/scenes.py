# COLOUR MAP (one colour per concept for the entire film):
#   TEAL_CELL (#3FB8C0)      -> microbes with the chosen ability (teaching key, schematic)
#   AMBER_CELL (#E59A38)     -> other microbe kind (and neighbor cell in s12)
#   GRAY_CELL (#B8C0C8)      -> third microbe kind (and identical-looking cells in s11)
#   NUTRIENT (#A974E8)       -> chosen nutrient (only food)
#   UNCHECKED (WHITE)        -> unfilled white-outline cells (identity unchecked candidate)
#   PINK_CELL (#E87BB0)      -> slow-growing / neighbor-dependent microbe in s12
#   GOLD (#D4A843)           -> active HopLadder rung, level label, question card, countdown
#   TEXT (#F0F4F8)           -> rails, rungs, vessels, plot axes, labels
#
# VISUAL SPINE (carried across the whole film):
#   A magnified pond-water sample drop that transforms into a glass culture vessel,
#   is enriched through serial transfers, plated onto a painted agar dish to pick a colony,
#   split into matched comparison vessels over a shared schematic growth plot,
#   checked for purity and limits, and returned to at the close.
#
# SCENE MOTION PLAN (what changes on screen and what it is computed from):
#   s00_g7_hook       : Luminous drop with identical drifting oval cells (seeded); title reveals; TEAL cells outlined and drift gently right.
#   s01_title         : Standard TitleCard ("Methods Library" / "Microbial Enrichment and Isolation").
#   s02_g7_analogy    : Drop shifts beside a shady garden; seeded TEAL/AMBER seeds settle and TEAL seedlings outgrow AMBER, then dissolve back into drop.
#   s03_hs_conditions : Hex hops Grade 7->High school; drop becomes large centered vessel; PURPLE nutrient dots enter and are absorbed as TEAL multiplies.
#   s04_hs_enrichment : Cells divide (TEAL faster); stacked bar width recomputed from exact visible cell counts across two serial transfer vessels.
#   s05_hs_isolate    : Loop traces 3-zone streak pattern on painted agar plate; lone cells form colonies; picked colony transfers as WHITE outlines.
#   s07_col_comparison: Hex hops High school->College; two matched vessels (6 WHITE outlines each, no O2 label), tally inset 1..6, shared Plot with gridlines/markers begins.
#   s08_col_predict   : Shared schematic Plot traces computed logistic curves (filled vs hollow markers) synced to vessel counts; question appears.
#   s09_pause         : PredictPause holding both traces, vessels, and question for 4.5 s with countdown ring.
#   s10_col_answer    : Equal starting dots pulsed, PURPLE dots highlighted with 'only difference', bracket 'difference caused / by the nutrient', 'one kind?', 'how?'.
#   s11_grad_purity   : Hex hops College->Graduate; split left cells / right DNA sequence readout card ('if pure' match vs 'if mixed' mismatch + spread).
#   s12_grad_limits   : Original drop (with quiet PINK cells) beside empty vessel; stacked 'very slow growth' clock + 'needs neighbor' link + dashed return arc.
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
PINK_CELL = "#E87BB0"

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
    """Simple schematic microbe cell (circle)."""
    if unchecked:
        c = Circle(radius=radius, stroke_color=UNCHECKED, stroke_width=stroke_width,
                   fill_color=BG, fill_opacity=0.05)
    else:
        c = Circle(radius=radius, stroke_color=color, stroke_width=1.8,
                   fill_color=color, fill_opacity=0.92)
    return c


def make_oval_cell(color=TEAL_CELL, width=0.34, height=0.20, angle=0.0):
    """Identical simple oval schematic cell so color acts purely as a teaching key."""
    c = Ellipse(width=width, height=height, stroke_color=color, stroke_width=1.6,
                fill_color=color, fill_opacity=0.92)
    c.rotate(angle)
    return c


def load_agar_plate(target_height=5.15, center=(-0.15, -0.15, 0.0)):
    """Load media/plate_agar_plate.png, crop to the round petri dish, and apply a circular alpha mask."""
    from PIL import Image
    img_path = Path(__file__).resolve().parent / "media" / "plate_agar_plate.png"
    img = Image.open(img_path).convert("RGBA")
    arr = np.array(img)
    cx, cy, rad = 452.0, 464.5, 456.0
    pad = 12
    x0, x1 = max(0, int(cx - rad - pad)), min(arr.shape[1], int(cx + rad + pad))
    y0, y1 = max(0, int(cy - rad - pad)), min(arr.shape[0], int(cy + rad + pad))
    crop = arr[y0:y1, x0:x1].copy()
    yy, xx = np.ogrid[:crop.shape[0], :crop.shape[1]]
    dist = np.sqrt((xx - (cx - x0)) ** 2 + (yy - (cy - y0)) ** 2)
    alpha = np.clip((rad + 2.0 - dist) / 5.0, 0.0, 1.0)
    crop[:, :, 3] = (alpha * 255).astype(np.uint8)
    m = ImageMobject(crop)
    m.set_height(target_height)
    m.move_to(center)
    return m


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


def populate_drop_cells(center, scale=1.0, seed=7, teal_n=7, amber_n=7, gray_n=6, pink_n=0, radius=0.14, oval=False):
    """Place cells inside the bulbous lower portion of a drop."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    cells = VGroup()
    specs = [
        (TEAL_CELL, teal_n),
        (AMBER_CELL, amber_n),
        (GRAY_CELL, gray_n),
        (PINK_CELL, pink_n),
    ]
    for color, n in specs:
        for _ in range(n):
            rx = rng.uniform(-1.08, 1.08) * scale
            ry = rng.uniform(-1.45, 0.55) * scale
            while (rx / (1.22 * scale)) ** 2 + ((ry + 0.45 * scale) / (1.25 * scale)) ** 2 > 0.85:
                rx = rng.uniform(-1.08, 1.08) * scale
                ry = rng.uniform(-1.45, 0.55) * scale
            if oval:
                m = make_oval_cell(color=color, width=radius * 2.25 * scale, height=radius * 1.35 * scale,
                                   angle=rng.uniform(0, PI))
            else:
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
    """Shared two-vessel + Plot builder used identically across s07, s08, s09, s10.
    No oxygen indicators. Plot has faint gridlines, tick marks (no numeric scale),
    and filled/hollow plotted point markers.
    """
    v_left = make_vessel(width=2.3, height=2.5, center=(-2.35, 1.55, 0.0))
    v_right = make_vessel(width=2.3, height=2.5, center=(2.35, 1.55, 0.0))
    c_left = populate_vessel_cells(v_left, unchecked_n=left_cells, radius=0.10, seed=71)
    c_right = populate_vessel_cells(v_right, unchecked_n=right_cells, radius=0.10, seed=72)
    nut_left = add_nutrient_dots(v_left, n=12, radius=0.055, seed=73)

    lab_left = T("with nutrient", size=26, color=NUTRIENT, weight=BOLD).next_to(v_left, UP, buff=0.16)
    lab_right = T("without nutrient", size=26, color=TEXT, weight=BOLD).next_to(v_right, UP, buff=0.16)

    plot_box = (-4.5, 3.05, -2.35, -0.35)
    P = Plot(
        box=plot_box,
        xr=(0, 10),
        yr=(0, 10),
        xticks=(),
        yticks=(),
        xlabel="time",
        ylabel="cell count",
        color=TEXT,
        label_size=26,
    )
    # Faint gridlines and unnumbered tick marks
    grid = VGroup()
    tick_xs = [2, 4, 6, 8, 10]
    tick_ys = [2.5, 5.0, 7.5, 10.0]
    for xv in tick_xs:
        p0, p1 = P.pt(xv, 0), P.pt(xv, 10)
        grid.add(Line(p0, p1, color=GREY, stroke_width=1.0, stroke_opacity=0.22))
        grid.add(Line(p0, p0 + DOWN * 0.10, color=TEXT, stroke_width=2.4))
    for yv in tick_ys:
        p0, p1 = P.pt(0, yv), P.pt(10, yv)
        grid.add(Line(p0, p1, color=GREY, stroke_width=1.0, stroke_opacity=0.22))
        grid.add(Line(p0, p0 + LEFT * 0.10, color=TEXT, stroke_width=2.4))

    sample_ts = [0.0, 2.0, 4.0, 6.0, 8.0, 9.7]

    def make_markers(fn, max_t, filled=True, color=NUTRIENT):
        ms = VGroup()
        for xv in sample_ts:
            if xv <= max_t + 1e-6:
                p = P.pt(xv, fn(xv))
                if filled:
                    ms.add(Dot(p, radius=0.075, color=color, fill_opacity=1.0))
                else:
                    ms.add(Circle(radius=0.075, stroke_color=TEXT, stroke_width=2.4,
                                  fill_color=BG, fill_opacity=1.0).move_to(p))
        return ms

    solid_line = P.curve(curve_with_nutrient, x0=0, x1=max(0.05, t_val), color=NUTRIENT, width=6)
    dashed_src = P.curve(curve_without_nutrient, x0=0, x1=max(0.05, t_val), color=TEXT, width=4.5)
    dashed_line = DashedVMobject(dashed_src, num_dashes=max(4, int(2.6 * max(1, t_val))))
    solid_markers = make_markers(curve_with_nutrient, t_val, filled=True, color=NUTRIENT)
    dashed_markers = make_markers(curve_without_nutrient, t_val, filled=False, color=TEXT)

    end_l_lab = T("with nutrient", size=24, color=NUTRIENT, weight=BOLD)
    end_r_lab = T("without nutrient", size=24, color=TEXT, weight=BOLD)
    end_l_lab.move_to(P.pt(9.6, curve_with_nutrient(9.6)) + UP * 0.34, aligned_edge=RIGHT)
    end_r_lab.move_to(P.pt(9.6, curve_without_nutrient(9.6)) + UP * 0.30, aligned_edge=RIGHT)

    world = VGroup(v_left, v_right, c_left, c_right, nut_left)
    if with_labels:
        world.add(lab_left, lab_right)
    if show_plot:
        world.add(grid, P)
    world.v_left = v_left
    world.v_right = v_right
    world.c_left = c_left
    world.c_right = c_right
    world.nut_left = nut_left
    world.lab_left = lab_left
    world.lab_right = lab_right
    world.P = P
    world.grid = grid
    world.solid_line = solid_line
    world.dashed_line = dashed_line
    world.solid_markers = solid_markers
    world.dashed_markers = dashed_markers
    world.make_markers = make_markers
    world.sample_ts = sample_ts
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
        badge = level_badge(0)
        drop_c = np.array([0.0, -0.45, 0.0])
        # Luminous pond-water drop drawn in code (~70% of frame height)
        drop_glow = make_drop(height=5.75, center=drop_c, stroke_width=10.0, fill_opacity=0.07)
        drop_glow.set_stroke(TEAL_CELL, opacity=0.22)
        drop = make_drop(height=5.50, center=drop_c, stroke_width=4.5, fill_opacity=0.22)
        drop_sheen = Arc(radius=1.15, start_angle=PI * 0.62, angle=PI * 0.38,
                         arc_center=drop_c + np.array([0.08, -0.42, 0.0]),
                         stroke_color=WHITE, stroke_width=3.5, stroke_opacity=0.24)
        cells = populate_drop_cells(drop_c, scale=1.12, seed=7, teal_n=7, amber_n=7, gray_n=6, radius=0.14, oval=True)
        # Ensure clean non-overlapping spacing among cells so the teal color key reads clearly
        rng_sep = np.random.default_rng(702)
        min_dist = 0.44
        for _ in range(18):
            for i in range(len(cells)):
                pi = cells[i].get_center()
                for j in range(i + 1, len(cells)):
                    pj = cells[j].get_center()
                    diff = pi - pj
                    d = float(np.linalg.norm(diff[:2]))
                    if d < min_dist:
                        if d < 1e-4:
                            ang = rng_sep.uniform(0, TAU)
                            direction = np.array([np.cos(ang), np.sin(ang), 0.0])
                        else:
                            direction = np.array([diff[0] / d, diff[1] / d, 0.0])
                        push = (min_dist - d) * 0.52
                        pi = pi + direction * push
                        pj = pj - direction * push
                        # Keep inside the bulbous drop interior
                        for p_ref in (pi, pj):
                            rx = p_ref[0] - drop_c[0]
                            ry = p_ref[1] - (drop_c[1] - 0.45 * 1.12)
                            ell = (rx / 1.15) ** 2 + (ry / 1.18) ** 2
                            if ell > 0.88:
                                s_back = np.sqrt(0.88 / ell)
                                p_ref[0] = drop_c[0] + rx * s_back
                                p_ref[1] = (drop_c[1] - 0.45 * 1.12) + ry * s_back
                        cells[i].move_to(pi)
                        cells[j].move_to(pj)
        sc = scope_tag("schematic")
        self.add(badge, drop_glow, drop, drop_sheen, cells, sc)

        self.at("microbial enrichment")
        title = T("Microbial Enrichment and Isolation", size=34, color=TEXT, weight=BOLD)
        title.move_to((1.2, 2.95, 0.0))
        if title.get_left()[0] < -3.35:
            title.scale_to_fit_width(6.25 - (-3.35))
            title.move_to((1.35, 2.95, 0.0))
        self.play(FadeIn(title, shift=DOWN * 0.12), run_time=0.65)

        self.at("pull a useful microbe out")
        teal_cells = [m for m in cells if m._kind == TEAL_CELL]
        teal_cells.sort(key=lambda m: m.get_center()[0], reverse=True)
        selected = teal_cells[:4]
        for m in selected:
            m.clear_updaters()
            m.set_z_index(10)
        # Highlight only the selected TEAL ovals using their own crisp white border (zero lag, no wrong cells ringed)
        self.play(
            *[m.animate.set_stroke(WHITE, width=3.8) for m in selected],
            run_time=0.45,
        )
        # Gently nudge selected TEAL cells toward the right edge of the drop (staying inside)
        self.play(
            *[m.animate.move_to([
                min(drop_c[0] + 0.92, m.get_center()[0] + 0.48),
                m.get_center()[1] + 0.05,
                0.0,
            ]) for m in selected],
            run_time=1.4,
            rate_func=smooth,
        )
        # Re-attach gentle drift in the right half of the drop
        attach_drift(
            VGroup(*selected),
            (drop_c[0] + 0.15, drop_c[0] + 0.98, drop_c[1] - 1.15, drop_c[1] + 0.25),
            np.random.default_rng(701),
            speed=0.18,
        )
        self.play(
            *[m.animate.set_stroke(TEAL_CELL, width=1.6) for m in selected],
            run_time=0.6,
        )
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

        self.at("growth")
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

        self.at("plants outgrow")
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

        vessel = make_vessel(width=3.9, height=4.9, center=(0.0, -0.25, 0.0))
        vessel.liq.set_z_index(0)
        vessel.meniscus.set_z_index(1)
        cells.set_z_index(5)
        vessel.glass.set_z_index(8)
        vessel[3].set_z_index(8)
        for m in cells:
            m.clear_updaters()
        # Clean upright crossfade/draw from drop into vessel (avoids multi-part ReplacementTransform twisting & onion-skinning)
        self.play(
            FadeOut(drop, scale=1.04),
            FadeIn(vessel.liq),
            FadeIn(vessel.meniscus),
            Create(vessel.glass),
            FadeIn(vessel[3]),
            cells.animate.shift(DOWN * 0.05),
            run_time=0.95,
            rate_func=smooth,
        )
        attach_drift(cells, vessel.inner_bounds, np.random.default_rng(13), speed=0.20)

        self.at("only food is a chosen nutrient")
        nut_swatch = Dot(radius=0.10, color=NUTRIENT, fill_opacity=0.95)
        nut_txt = T("chosen nutrient\n(only food)", size=28, color=NUTRIENT, weight=BOLD, line_spacing=0.88)
        nut_lab = VGroup(nut_swatch, nut_txt).arrange(RIGHT, buff=0.16)
        nut_lab.move_to((4.15, 0.35, 0.0))
        tick_line = Line(vessel.get_right() + RIGHT * 0.10 + UP * 0.35,
                         nut_lab.get_left() + LEFT * 0.10,
                         color=NUTRIENT, stroke_width=2.8)
        nut_dots = add_nutrient_dots(vessel, n=16, radius=0.075, seed=31)
        nut_dots.set_z_index(4)
        start_dots = nut_dots.copy()
        start_dots.set_z_index(4)
        for d in start_dots:
            d.clear_updaters()
            d.shift(UP * 2.4)
        self.play(FadeIn(nut_lab), Create(tick_line), run_time=0.45)
        self.play(
            *[ReplacementTransform(sd, nd) for sd, nd in zip(start_dots, nut_dots)],
            run_time=1.1,
        )

        self.at("gain an edge")
        # TEAL cells absorb nearby purple nutrient dots and begin multiplying
        rng = np.random.default_rng(32)
        x0, x1, y0, y1 = vessel.inner_bounds
        teal_cells = [m for m in cells if m._kind == TEAL_CELL]
        consumed = VGroup(*list(nut_dots)[:4])
        for d in consumed:
            d.clear_updaters()
        new_teal = VGroup()
        for _ in range(3):
            nc = make_cell(TEAL_CELL, radius=0.135).move_to([rng.uniform(x0, x1), rng.uniform(y0, y1), 0])
            nc._kind = TEAL_CELL
            new_teal.add(nc)
        new_teal.set_z_index(5)
        self.play(
            *[d.animate.move_to(teal_cells[i % len(teal_cells)].get_center()).scale(0.2).set_opacity(0)
              for i, d in enumerate(consumed)],
            FadeIn(new_teal, scale=0.4),
            run_time=1.35,
        )
        self.remove(consumed)
        attach_drift(new_teal, vessel.inner_bounds, rng, speed=0.20)

        self.at("called a culture")
        cult_lab = T("culture", size=34, color=TEXT, weight=BOLD).next_to(vessel, DOWN, buff=0.22)
        self.play(FadeIn(cult_lab), run_time=0.5)
        self.finish()


class S04HsEnrichment(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc = scope_tag("schematic")

        # Carry S03's centered vessel (no oxygen gauge or yellow label)
        v_start = make_vessel(width=3.9, height=4.9, center=(0.0, -0.25, 0.0))
        c_start = populate_vessel_cells(v_start, teal_n=6, amber_n=4, gray_n=4, radius=0.13, seed=41)
        nut_start = add_nutrient_dots(v_start, n=12, radius=0.075, seed=31)
        nut_start_lab = VGroup(
            Dot(radius=0.10, color=NUTRIENT),
            T("chosen nutrient\n(only food)", size=28, color=NUTRIENT, weight=BOLD, line_spacing=0.88),
        ).arrange(RIGHT, buff=0.16).move_to((4.15, 0.35, 0.0))
        cult_start_lab = T("culture", size=34, color=TEXT, weight=BOLD).next_to(v_start, DOWN, buff=0.22)

        # Target serial-transfer layout: three vessels left to right
        v1 = make_vessel(width=2.7, height=3.1, center=(-3.85, 0.05, 0.0))
        v2 = make_vessel(width=2.7, height=3.1, center=(0.0, 0.05, 0.0))
        v3 = make_vessel(width=2.7, height=3.1, center=(3.85, 0.05, 0.0))
        c1_init = populate_vessel_cells(v1, teal_n=6, amber_n=4, gray_n=4, radius=0.105, seed=41)
        nut1 = add_nutrient_dots(v1, n=8, radius=0.055, seed=45)

        # Small nutrient tag on vessel 1
        nut_tag = make_nutrient_indicator((-3.85, -1.78, 0.0), "nutrient")

        bar_lab = T("share of culture", size=26, color=TEXT, weight=BOLD).move_to((-3.6, -2.68, 0.0))
        bar = make_stacked_bar(width=4.6, height=0.52, center=(0.55, -2.68, 0.0), teal_n=6, amber_n=4, gray_n=4)

        self.add(badge, sc, v_start, c_start, nut_start, nut_start_lab, cult_start_lab)

        for m in list(c_start) + list(nut_start):
            m.clear_updaters()
        # Clear outgoing s03 labels cleanly before shifting the vessel left and showing the stacked bar
        self.play(
            FadeOut(nut_start_lab),
            FadeOut(cult_start_lab),
            run_time=0.25,
        )
        self.play(
            ReplacementTransform(v_start, v1),
            ReplacementTransform(c_start, c1_init),
            ReplacementTransform(nut_start, nut1),
            FadeIn(nut_tag),
            FadeIn(bar_lab),
            FadeIn(bar),
            run_time=0.85,
        )
        attach_drift(c1_init, v1.inner_bounds, np.random.default_rng(41), speed=0.18)
        attach_drift(nut1, v1.inner_bounds, np.random.default_rng(45), speed=0.15)

        def make_sample_droplet(teal_n, amber_n, gray_n):
            outer = Circle(radius=0.28, fill_color="#1E4657", fill_opacity=0.88, stroke_color=TEXT, stroke_width=2.0)
            dots = VGroup()
            colors = [TEAL_CELL] * teal_n + [AMBER_CELL] * amber_n + [GRAY_CELL] * gray_n
            for i, col in enumerate(colors):
                ang = i * TAU / max(1, len(colors))
                r = 0.13 if len(colors) > 1 else 0.0
                dots.add(Dot(radius=0.055, color=col).move_to([np.cos(ang) * r, np.sin(ang) * r, 0]))
            return VGroup(outer, dots)

        self.at("multiply faster")
        # Vessel 1 grows: 6/4/4 -> 10/5/5 (bar exact)
        rng = np.random.default_rng(42)
        x0, x1, y0, y1 = v1.inner_bounds
        extra1 = VGroup()
        for col, n in ((TEAL_CELL, 4), (AMBER_CELL, 1), (GRAY_CELL, 1)):
            for _ in range(n):
                m = make_cell(col, radius=0.105).move_to([rng.uniform(x0, x1), rng.uniform(y0, y1), 0])
                extra1.add(m)
        bar2 = make_stacked_bar(width=4.6, height=0.52, center=(0.55, -2.68, 0.0), teal_n=10, amber_n=5, gray_n=5)
        self.play(FadeIn(extra1, scale=0.4), Transform(bar, bar2), run_time=1.4)
        attach_drift(extra1, v1.inner_bounds, rng, speed=0.18)

        self.at("moving a little")
        # Transfer hop 1: v1 -> v2 (seed 3/1/1, grows to 10/2/2)
        nut2 = add_nutrient_dots(v2, n=8, radius=0.055, seed=46)
        arrow1 = CurvedArrow(v1.get_top() + RIGHT * 0.25 + UP * 0.05,
                             v2.get_top() + LEFT * 0.25 + UP * 0.05,
                             angle=-0.75, color=TEXT, stroke_width=3.5)
        drop1 = make_sample_droplet(teal_n=3, amber_n=1, gray_n=1)
        drop1.move_to(v1.get_top() + RIGHT * 0.25 + UP * 0.05)
        c2_seed = populate_vessel_cells(v2, teal_n=3, amber_n=1, gray_n=1, radius=0.105, seed=43)
        c2_more = populate_vessel_cells(v2, teal_n=7, amber_n=1, gray_n=1, radius=0.105, seed=143)
        bar3_seed = make_stacked_bar(width=4.6, height=0.52, center=(0.55, -2.68, 0.0), teal_n=3, amber_n=1, gray_n=1)
        bar3 = make_stacked_bar(width=4.6, height=0.52, center=(0.55, -2.68, 0.0), teal_n=10, amber_n=2, gray_n=2)
        self.play(FadeIn(v2), FadeIn(nut2), Create(arrow1), MoveAlongPath(drop1, arrow1), run_time=0.95)
        self.play(FadeOut(drop1, scale=0.5), FadeIn(c2_seed, scale=0.6), Transform(bar, bar3_seed), run_time=0.35)
        self.play(LaggedStart(*[FadeIn(m, scale=0.35) for m in c2_more], lag_ratio=0.06), Transform(bar, bar3), run_time=0.8)

        self.at("again and again")
        # Transfer hop 2: v2 -> v3 (seed 4/1/1, grows to 14/1/1)
        nut3 = add_nutrient_dots(v3, n=8, radius=0.055, seed=47)
        arrow2 = CurvedArrow(v2.get_top() + RIGHT * 0.25 + UP * 0.05,
                             v3.get_top() + LEFT * 0.25 + UP * 0.05,
                             angle=-0.75, color=TEXT, stroke_width=3.5)
        drop2 = make_sample_droplet(teal_n=4, amber_n=1, gray_n=1)
        drop2.move_to(v2.get_top() + RIGHT * 0.25 + UP * 0.05)
        c3_seed = populate_vessel_cells(v3, teal_n=4, amber_n=1, gray_n=1, radius=0.105, seed=44)
        c3_more = populate_vessel_cells(v3, teal_n=10, amber_n=0, gray_n=0, radius=0.105, seed=144)
        bar4_seed = make_stacked_bar(width=4.6, height=0.52, center=(0.55, -2.68, 0.0), teal_n=4, amber_n=1, gray_n=1)
        bar4 = make_stacked_bar(width=4.6, height=0.52, center=(0.55, -2.68, 0.0), teal_n=14, amber_n=1, gray_n=1)
        self.play(FadeIn(v3), FadeIn(nut3), Create(arrow2), MoveAlongPath(drop2, arrow2), run_time=0.95)
        self.play(FadeOut(drop2, scale=0.5), FadeIn(c3_seed, scale=0.6), Transform(bar, bar4_seed), run_time=0.35)
        self.play(LaggedStart(*[FadeIn(m, scale=0.35) for m in c3_more], lag_ratio=0.05), Transform(bar, bar4), run_time=0.95)

        self.at("enrichment")
        enr_lab = T("enriched culture", size=28, color=TEAL_CELL, weight=BOLD).next_to(v3, DOWN, buff=0.18)
        self.play(FadeIn(enr_lab), v3.glass.animate.set_stroke(color=TEAL_CELL, width=4.5), run_time=0.6)
        self.finish()


class S05HsIsolate(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc = scope_tag("schematic")

        # Left third: enriched culture vessel carried from s04
        v_left = make_vessel(width=2.15, height=2.95, center=(-4.75, -0.35, 0.0))
        c_left = populate_vessel_cells(v_left, teal_n=12, amber_n=2, gray_n=2, radius=0.09, seed=51)
        v_left_lab = T("enriched", size=26, color=TEAL_CELL, weight=BOLD).next_to(v_left, DOWN, buff=0.18)

        # Center (~65% frame height): painted agar plate cropped circularly
        plate_c = np.array([-0.10, -0.15, 0.0])
        plate = load_agar_plate(target_height=5.20, center=plate_c)
        plate_lab = T("solid plate", size=26, color=TEXT, weight=BOLD).next_to(plate, DOWN, buff=0.16)

        # Right third: stays clear until the final sentence
        v_right = make_vessel(width=2.15, height=2.95, center=(4.70, -0.35, 0.0))
        v_right_lab = T("candidate culture", size=26, color=UNCHECKED, weight=BOLD).next_to(v_right, DOWN, buff=0.18)

        self.add(badge, sc, v_left, c_left, v_left_lab, plate, plate_lab)

        self.at("spread a tiny drop")
        # Thin schematic metal loop
        loop_handle = Line(ORIGIN, UP * 1.1, color="#E2E8F0", stroke_width=4.0)
        loop_tip = Circle(radius=0.12, stroke_color="#E2E8F0", stroke_width=3.0, fill_opacity=0).next_to(loop_handle, DOWN, buff=0)
        tool = VGroup(loop_handle, loop_tip)
        tool.move_to(v_left.get_top() + DOWN * 0.25)

        # Three-zone streak pattern in code over the plate surface
        # Zone 1: dense overlapping smear near top edge
        z1_pts = [
            plate_c + np.array([-1.05, 1.35, 0.0]),
            plate_c + np.array([-0.35, 1.65, 0.0]),
            plate_c + np.array([0.45, 1.55, 0.0]),
            plate_c + np.array([-0.75, 1.22, 0.0]),
            plate_c + np.array([0.65, 1.25, 0.0]),
            plate_c + np.array([1.05, 1.05, 0.0]),
        ]
        z1_path = VMobject(stroke_color=TEAL_CELL, stroke_width=8.0, stroke_opacity=0.35, fill_opacity=0)
        z1_path.set_points_smoothly(z1_pts)

        # Zone 2: fewer parallel lines across upper-middle
        z2_lines = VGroup(
            Line(plate_c + np.array([-1.25, 0.80, 0.0]), plate_c + np.array([1.15, 0.55, 0.0]),
                 color=TEAL_CELL, stroke_width=3.5, stroke_opacity=0.32),
            Line(plate_c + np.array([-1.35, 0.45, 0.0]), plate_c + np.array([1.05, 0.22, 0.0]),
                 color=TEAL_CELL, stroke_width=3.0, stroke_opacity=0.28),
            Line(plate_c + np.array([-1.10, 0.12, 0.0]), plate_c + np.array([0.90, -0.05, 0.0]),
                 color=TEAL_CELL, stroke_width=2.5, stroke_opacity=0.24),
        )

        # Zone 3: wide spaced zigzags across lower half (kept below 'colony' label band)
        z3_pts = [
            plate_c + np.array([-1.30, -0.82, 0.0]),
            plate_c + np.array([1.15, -0.95, 0.0]),
            plate_c + np.array([-1.15, -1.25, 0.0]),
            plate_c + np.array([0.95, -1.48, 0.0]),
            plate_c + np.array([-0.65, -1.68, 0.0]),
            plate_c + np.array([0.55, -1.82, 0.0]),
        ]
        z3_path = VMobject(stroke_color=TEAL_CELL, stroke_width=2.2, stroke_opacity=0.24, fill_opacity=0)
        z3_path.set_points_as_corners(z3_pts)
        z3_path.layout_ok = True

        # Dense overlapping cells in zone 1
        rng = np.random.default_rng(54)
        z1_cells = VGroup()
        for i in range(28):
            col = TEAL_CELL if i % 6 != 0 else (AMBER_CELL if i % 12 == 0 else GRAY_CELL)
            px = plate_c[0] + rng.uniform(-0.95, 0.95)
            py = plate_c[1] + rng.uniform(1.02, 1.62)
            z1_cells.add(make_cell(col, radius=0.068).move_to([px, py, 0.0]))

        # Medium-spaced cells in zone 2
        z2_cells = VGroup()
        for px, py, col in [
            (-0.95, 0.72, TEAL_CELL), (-0.30, 0.65, TEAL_CELL), (0.45, 0.58, TEAL_CELL),
            (-0.75, 0.36, TEAL_CELL), (0.05, 0.30, AMBER_CELL), (0.72, 0.25, TEAL_CELL),
            (-0.42, 0.05, GRAY_CELL), (0.38, -0.02, TEAL_CELL),
        ]:
            z2_cells.add(make_cell(col, radius=0.072).move_to(plate_c + np.array([px, py, 0.0])))

        # Isolated single cells in zone 3 (mostly TEAL, 1 AMBER, 1 GRAY)
        z3_spots = [
            (plate_c + np.array([-0.95, -0.96, 0.0]), TEAL_CELL, True),
            (plate_c + np.array([0.85, -0.96, 0.0]), TEAL_CELL, True),
            (plate_c + np.array([-0.05, -1.42, 0.0]), TEAL_CELL, True),
            (plate_c + np.array([0.82, -1.62, 0.0]), AMBER_CELL, False),
            (plate_c + np.array([-0.82, -1.68, 0.0]), GRAY_CELL, False),
        ]
        z3_cells = VGroup(*[make_cell(col, radius=0.078).move_to(pos) for pos, col, _ in z3_spots])

        self.play(FadeIn(tool), run_time=0.25)
        self.play(tool.animate.move_to(z1_pts[0] + UP * 0.55), run_time=0.5)
        self.play(
            Create(z1_path),
            FadeIn(z1_cells, lag_ratio=0.02),
            run_time=0.85,
        )
        self.play(
            Create(z2_lines),
            FadeIn(z2_cells, lag_ratio=0.05),
            tool.animate.move_to(z3_pts[0] + UP * 0.55),
            run_time=0.8,
        )
        self.play(
            Create(z3_path),
            FadeIn(z3_cells, lag_ratio=0.10),
            tool.animate.move_to(z3_pts[-1] + UP * 0.55),
            run_time=0.95,
        )
        self.play(FadeOut(tool), run_time=0.25)

        self.at("a lone cell")
        # Pulse one isolated TEAL cell in zone 3
        focus_cell = z3_cells[0]
        focus_ring = Circle(radius=0.26, stroke_color=WHITE, stroke_width=3.5, fill_opacity=0).move_to(focus_cell.get_center())
        self.play(FadeIn(focus_ring, scale=1.3), run_time=0.35)
        self.play(FadeOut(focus_ring, scale=0.8), run_time=0.35)

        self.at("multiplies in place")
        # Zone 1 stays a fused smear; compatible isolated cells in zone 3 grow into crisp round raised colonies
        def make_colony(pos, color, r=0.27):
            shadow = Circle(radius=r * 1.08, fill_color="#000000", fill_opacity=0.26, stroke_width=0).move_to(pos + DOWN * 0.03 + RIGHT * 0.02)
            body = Circle(radius=r, fill_color=color, fill_opacity=0.96, stroke_color=WHITE, stroke_width=1.4).move_to(pos)
            hi = Circle(radius=r * 0.34, fill_color=WHITE, fill_opacity=0.36, stroke_width=0).move_to(pos + UP * r * 0.28 + LEFT * r * 0.26)
            return VGroup(shadow, body, hi)

        colonies = VGroup()
        for pos, col, grows in z3_spots:
            if grows:
                colonies.add(make_colony(pos, col, r=0.26))
        smear = Ellipse(width=2.05, height=0.68, fill_color=TEAL_CELL, fill_opacity=0.55,
                        stroke_color=TEAL_CELL, stroke_width=1.5).move_to(plate_c + np.array([0.0, 1.32, 0.0]))
        self.play(
            FadeIn(smear),
            *[GrowFromCenter(col) for col in colonies],
            run_time=1.3,
        )

        # Label one separated TEAL spot 'colony' in large high-contrast white (clear of colony & streak lines)
        col_lab = T("colony", size=28, color=TEXT, weight=BOLD).move_to(z3_spots[0][0] + np.array([-0.05, 0.56, 0.0]))
        col_pill = RoundedRectangle(corner_radius=0.10, width=col_lab.width + 0.22, height=col_lab.height + 0.14,
                                    fill_color=BG, fill_opacity=0.72, stroke_width=0).move_to(col_lab)
        col_pill.layout_ok = True
        col_tick = Line(col_pill.get_bottom() + DOWN * 0.02,
                        z3_spots[0][0] + UP * 0.29,
                        color=TEXT, stroke_width=2.4)
        self.play(FadeIn(col_pill), FadeIn(col_lab), Create(col_tick), run_time=0.45)

        self.at("pick one colony")
        # Pick the right-side isolated TEAL colony; label 'candidate' below-right (clear of middle colony & upward arc)
        cand_pos = z3_spots[1][0]
        cand_ring = Circle(radius=0.36, stroke_color=GOLD, stroke_width=4.0, fill_opacity=0).move_to(cand_pos)
        cand_lab = T("candidate", size=24, color=GOLD, weight=BOLD).move_to(plate_c + np.array([1.15, -1.62, 0.0]))
        cand_pill = RoundedRectangle(corner_radius=0.10, width=cand_lab.width + 0.22, height=cand_lab.height + 0.14,
                                     fill_color=BG, fill_opacity=0.80, stroke_color=GOLD, stroke_width=1.4).move_to(cand_lab)
        cand_pill.layout_ok = True
        # Nudge AMBER cell slightly lower-left so it stays clear of 'candidate'
        z3_cells[3].move_to(plate_c + np.array([0.42, -1.96, 0.0]))
        self.play(FadeIn(cand_ring), FadeIn(cand_pill), FadeIn(cand_lab), FadeIn(v_right), run_time=0.6)

        # Animate the loop lifting cells from that single colony into the right vessel
        tool.move_to(cand_pos + UP * 0.62)
        pick_dot = Circle(radius=0.11, fill_color=TEAL_CELL, fill_opacity=0.95, stroke_color=WHITE, stroke_width=2).move_to(cand_pos)
        hop_arc = CurvedArrow(cand_pos, v_right.get_top() + DOWN * 0.12, angle=-0.55, color=GOLD, stroke_width=3.5)
        self.play(FadeIn(tool), run_time=0.25)
        self.play(
            Create(hop_arc),
            MoveAlongPath(pick_dot, hop_arc),
            tool.animate.move_to(v_right.get_top() + UP * 0.45),
            run_time=1.15,
        )
        # At transfer, switch to unfilled WHITE outlines (identity unchecked)
        unchecked_cells = populate_vessel_cells(v_right, unchecked_n=8, radius=0.105, seed=53)
        self.play(
            FadeOut(pick_dot),
            FadeOut(tool),
            FadeIn(unchecked_cells, scale=0.4),
            FadeIn(v_right_lab),
            run_time=0.95,
        )
        self.finish()


class S07ColComparison(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc = scope_tag("schematic")
        w = build_comparison_world(t_val=0.0, left_cells=6, right_cells=6, show_plot=True, with_labels=False)
        self.add(badge, sc, w.v_left, w.c_left, w.grid, w.P)

        self.at("does the chosen")
        badge.hop_to(self, 2, run_time=0.6)

        self.at("start two cultures")
        self.play(FadeIn(w.v_right), FadeIn(w.c_right), run_time=0.8)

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
        start_filled = Dot(w.P.pt(0, curve_with_nutrient(0)), radius=0.075, color=NUTRIENT)
        start_hollow = Circle(radius=0.075, stroke_color=TEXT, stroke_width=2.4,
                              fill_color=BG, fill_opacity=1.0).move_to(w.P.pt(0, curve_without_nutrient(0)))
        self.add(live_solid, live_dash, start_filled, start_hollow)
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
        live_sm = always_redraw(lambda: w.make_markers(curve_with_nutrient, t.get_value(), filled=True, color=NUTRIENT))
        live_dm = always_redraw(lambda: w.make_markers(curve_without_nutrient, t.get_value(), filled=False, color=TEXT))
        self.add(live_solid, live_dash, live_sm, live_dm)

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
        return VGroup(w, w.solid_line, w.dashed_line, w.solid_markers, w.dashed_markers,
                      w.end_l_lab, w.end_r_lab, scope_tag("schematic"))


class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        sc = scope_tag("schematic")
        w = build_comparison_world(t_val=9.7, left_cells=16, right_cells=8, show_plot=True, with_labels=True)
        self.add(badge, sc, w, w.solid_line, w.dashed_line, w.solid_markers, w.dashed_markers, w.end_l_lab, w.end_r_lab)

        self.at("the nutrient was the only difference")
        start_pt_a = Dot(w.P.pt(0, curve_with_nutrient(0)), radius=0.16, stroke_color=GOLD,
                         stroke_width=4, fill_color=GOLD, fill_opacity=0.25)
        start_pt_b = Circle(radius=0.22, stroke_color=GOLD, stroke_width=3.0, fill_opacity=0).move_to(w.P.pt(0, curve_without_nutrient(0)))
        nut_ring = SurroundingRectangle(w.v_left.liq, color=NUTRIENT, stroke_width=4.5, buff=0.06, corner_radius=0.14)
        od_lab = T("only\ndifference", size=24, color=GOLD, weight=BOLD, line_spacing=0.88).move_to((0.0, 1.45, 0.0))
        od_l = Line(od_lab.get_left() + LEFT * 0.10, w.v_left.get_right() + RIGHT * 0.10 + DOWN * 0.1,
                    color=GOLD, stroke_width=3.0)
        od_r = Line(od_lab.get_right() + RIGHT * 0.10, w.v_right.get_left() + LEFT * 0.10 + DOWN * 0.1,
                    color=GOLD, stroke_width=3.0)
        self.play(
            FadeIn(start_pt_a, scale=1.4),
            FadeIn(start_pt_b, scale=1.4),
            Create(nut_ring),
            FadeIn(od_lab), Create(od_l), Create(od_r),
            run_time=0.9,
        )

        self.at("adding it increased growth")
        # ONE bold vertical bracket on the right edge of the plot spanning from dashed end up to solid end
        p_d1 = w.P.pt(10.0, curve_without_nutrient(9.7)) + RIGHT * 0.22
        p_s1 = w.P.pt(10.0, curve_with_nutrient(9.7)) + RIGHT * 0.22
        br_bar = Line(p_d1, p_s1, color=NUTRIENT, stroke_width=7)
        br_caps = VGroup(
            Line(p_d1 + LEFT * 0.14, p_d1 + RIGHT * 0.14, color=NUTRIENT, stroke_width=5),
            Line(p_s1 + LEFT * 0.14, p_s1 + RIGHT * 0.14, color=NUTRIENT, stroke_width=5),
        )
        br_lab = T("difference caused\nby the nutrient", size=25, color=NUTRIENT, weight=BOLD, line_spacing=0.88)
        br_lab.next_to(br_bar, RIGHT, buff=0.22)
        self.play(
            FadeOut(nut_ring),
            Create(br_bar), Create(br_caps), FadeIn(br_lab),
            run_time=0.9,
        )
        pulse(br_bar, base=7.0, amp=2.8, speed=4.2)

        self.at("if just one kind")
        # Fade out 'only difference' before showing next callouts
        self.play(FadeOut(od_lab), FadeOut(od_l), FadeOut(od_r), run_time=0.35)
        mag_c = np.array([-5.30, 1.12, 0.0])
        mag = Circle(radius=0.48, stroke_color=GOLD, stroke_width=3.5, fill_color=BG, fill_opacity=0.94).move_to(mag_c)
        mag_cells = VGroup(
            make_cell(UNCHECKED, radius=0.12, unchecked=True).move_to(mag_c + np.array([-0.15, -0.07, 0])),
            make_cell(UNCHECKED, radius=0.12, unchecked=True).move_to(mag_c + np.array([0.15, 0.09, 0])),
        )
        one_kind_lab = T("one kind?", size=23, color=GOLD, weight=BOLD).next_to(mag, DOWN, buff=0.16)
        self.play(FadeIn(mag), FadeIn(mag_cells), FadeIn(one_kind_lab), run_time=0.65)

        self.at("cannot reveal how")
        # Subtle '?' tag over the PURPLE dots labeled 'how?'
        how_bg = RoundedRectangle(corner_radius=0.14, width=1.25, height=0.52,
                                  fill_color=BG, fill_opacity=0.92, stroke_color=NUTRIENT, stroke_width=2.5)
        how_bg.move_to(w.v_left.center_pt + UP * 0.72)
        how_lab = T("how?", size=24, color=NUTRIENT, weight=BOLD).move_to(how_bg)
        self.play(FadeIn(how_bg), FadeIn(how_lab), run_time=0.6)
        self.finish()


class S11GradPurity(SpokenScene):
    """REBUILT: Clean left/right split with EXACTLY 9 text labels total:
    'DNA sequences', 'cell 1', 'cell 2', 'looks identical',
    'if pure', 'match: one kind', 'if mixed', 'mismatch: separate again', 'schematic'.
    """
    def construct(self):
        badge = level_badge(2)
        sc = scope_tag("schematic")
        self.add(badge, sc)

        # Left third center (below badge)
        left_c = np.array([-4.35, -0.45, 0.0])
        teal_pair = make_cell(TEAL_CELL, radius=0.22).move_to(left_c + np.array([-0.22, 0.0, 0]))
        amber_pair = make_cell(AMBER_CELL, radius=0.22).move_to(left_c + np.array([0.22, 0.0, 0]))
        pair = VGroup(teal_pair, amber_pair)

        # Right two-thirds: dark sequence-comparison readout panel (>= 65% of frame height)
        card = RoundedRectangle(corner_radius=0.20, width=8.2, height=5.55,
                                stroke_color=TEXT, stroke_width=2.6,
                                fill_color="#161C24", fill_opacity=0.96).move_to((1.95, -0.15, 0.0))
        header = T("DNA sequences", size=32, color=TEXT, weight=BOLD).move_to((1.95, 2.08, 0.0))
        divider = Line((-1.80, 1.68, 0.0), (5.70, 1.68, 0.0), color=GREY, stroke_width=1.6, stroke_opacity=0.5)

        def make_track_row(y_center, tick_colors_1, tick_colors_2):
            x_start, x_end = -0.30, 5.20
            xs = np.linspace(x_start + 0.16, x_end - 0.16, 16)
            base1 = Line([x_start, y_center + 0.28, 0], [x_end, y_center + 0.28, 0], color=GREY, stroke_width=2.0, stroke_opacity=0.5)
            base2 = Line([x_start, y_center - 0.28, 0], [x_end, y_center - 0.28, 0], color=GREY, stroke_width=2.0, stroke_opacity=0.5)
            ticks1 = VGroup(*[
                Line([xv, y_center + 0.10, 0], [xv, y_center + 0.46, 0], color=c, stroke_width=4.5)
                for xv, c in zip(xs, tick_colors_1)
            ])
            ticks2 = VGroup(*[
                Line([xv, y_center - 0.46, 0], [xv, y_center - 0.10, 0], color=c, stroke_width=4.5)
                for xv, c in zip(xs, tick_colors_2)
            ])
            c1_lab = T("cell 1", size=24, color=TEXT).move_to((-1.15, y_center + 0.28, 0.0))
            c2_lab = T("cell 2", size=24, color=TEXT).move_to((-1.15, y_center - 0.28, 0.0))
            return VGroup(base1, base2, ticks1, ticks2, c1_lab, c2_lab), ticks1, ticks2

        self.at("one colony can")
        badge.hop_to(self, 3, run_time=0.6)
        self.play(FadeIn(pair, scale=0.6), run_time=0.45)

        # Divide together into one mixed colony patch
        rng = np.random.default_rng(111)
        patch = VGroup()
        for i in range(12):
            col = TEAL_CELL if i % 2 == 0 else AMBER_CELL
            ang = i * TAU / 12.0
            rad = rng.uniform(0.24, 0.72)
            patch.add(make_cell(col, radius=0.15).move_to(left_c + np.array([np.cos(ang) * rad, np.sin(ang) * rad, 0])))
        self.play(FadeIn(patch, scale=0.4), run_time=1.0)

        self.at("look identical")
        scope_ring = Circle(radius=1.05, stroke_color=TEXT, stroke_width=3.5,
                            fill_color="#161C24", fill_opacity=0.18).move_to(left_c)
        scope_ring.set_z_index(-1)
        gray_pair = VGroup(
            make_cell(GRAY_CELL, radius=0.26).move_to(left_c + LEFT * 0.42),
            make_cell(GRAY_CELL, radius=0.26).move_to(left_c + RIGHT * 0.42),
        )
        gray_pair.set_z_index(2)
        ident_lab = T("looks identical", size=26, color=TEXT, weight=BOLD).next_to(scope_ring, DOWN, buff=0.22)
        self.play(
            FadeOut(patch),
            FadeIn(scope_ring),
            ReplacementTransform(pair, gray_pair),
            FadeIn(ident_lab),
            run_time=0.8,
        )

        self.at("compare identifying sequences")
        pure_row, p_t1, p_t2 = make_track_row(0.55, [GREY] * 16, [GREY] * 16)
        mix_row, m_t1, m_t2 = make_track_row(-1.55, [GREY] * 16, [GREY] * 16)
        self.play(
            FadeIn(card), FadeIn(header), Create(divider),
            FadeIn(pure_row), FadeIn(mix_row),
            run_time=0.9,
        )

        self.at("when the sequences match")
        pure_lab = T("if pure", size=26, color=TEAL_CELL, weight=BOLD).move_to((0.25, 1.32, 0.0), aligned_edge=LEFT)
        scan = Line([-0.30, -0.02, 0], [-0.30, 1.12, 0], color=TEAL_CELL, stroke_width=4.0)
        self.play(FadeIn(pure_lab), FadeIn(scan), run_time=0.35)
        self.play(
            scan.animate.move_to([5.20, 0.55, 0]),
            *[t.animate.set_color(TEAL_CELL) for t in p_t1],
            *[t.animate.set_color(TEAL_CELL) for t in p_t2],
            run_time=1.35,
            rate_func=linear,
        )
        self.play(FadeOut(scan), run_time=0.2)
        match_badge = boxed_label("match: one kind", color=TEAL_CELL, size=24, pad=0.14)
        match_badge.move_to((4.25, 1.32, 0.0))
        self.play(FadeIn(match_badge, scale=0.88), run_time=0.45)

        self.at("where they differ")
        diff_idxs = {2, 5, 6, 9, 12, 14}
        mix_lab = T("if mixed", size=26, color=AMBER_CELL, weight=BOLD).move_to((0.25, -0.78, 0.0), aligned_edge=LEFT)
        scan2 = Line([-0.30, -2.12, 0], [-0.30, -0.98, 0], color=AMBER_CELL, stroke_width=4.0)
        self.play(FadeIn(mix_lab), FadeIn(scan2), run_time=0.35)
        self.play(
            scan2.animate.move_to([5.20, -1.55, 0]),
            *[t.animate.set_color(TEAL_CELL) for t in m_t1],
            *[t.animate.set_color(AMBER_CELL if i in diff_idxs else TEAL_CELL) for i, t in enumerate(m_t2)],
            run_time=1.35,
            rate_func=linear,
        )
        self.play(FadeOut(scan2), run_time=0.2)
        mismatch_badge = boxed_label("mismatch: separate again", color=AMBER_CELL, size=24, pad=0.14)
        mismatch_badge.move_to((3.85, -0.78, 0.0))
        self.play(FadeIn(mismatch_badge, scale=0.88), run_time=0.45)

        self.at("so separate it again")
        # Short spread line ending in two well-separated colony dots (TEAL and AMBER), no new text
        sp_origin = np.array([2.55, -2.28, 0.0])
        sp_line = Line(sp_origin + LEFT * 0.9, sp_origin + RIGHT * 0.9, color=TEXT, stroke_width=2.6)
        dot_t = make_cell(TEAL_CELL, radius=0.19).move_to(sp_origin + LEFT * 1.15)
        dot_a = make_cell(AMBER_CELL, radius=0.19).move_to(sp_origin + RIGHT * 1.15)
        self.play(Create(sp_line), FadeIn(dot_t, scale=0.4), FadeIn(dot_a, scale=0.4), run_time=0.7)
        self.finish()


class S12GradLimits(SpokenScene):
    """REBUILT: Original pond drop (with quiet PINK cells) on left third,
    empty-looking vessel on right labeled 'no visible growth',
    two vertically stacked icons in center third ('very slow growth' + 'needs neighbor'),
    and a dashed arc curving beneath both back to the drop with '?'.
    """
    def construct(self):
        badge = level_badge(3)
        sc = scope_tag("schematic")

        # Left third: original pond drop with quiet PINK cells at low abundance
        drop_c = np.array([-4.45, -0.35, 0.0])
        drop = make_drop(height=3.65, center=drop_c)
        d_cells = populate_drop_cells(drop_c, scale=0.72, seed=121,
                                      teal_n=5, amber_n=4, gray_n=4, pink_n=2, radius=0.12)

        # Right third: calm, empty-looking schematic vessel labeled 'no visible growth'
        v_empty = make_vessel(width=2.6, height=3.3, center=(4.45, -0.35, 0.0))
        empty_lab = T("no visible growth", size=26, color=GOLD, weight=BOLD).next_to(v_empty, UP, buff=0.22)

        self.add(badge, sc, drop, d_cells, v_empty, empty_lab)

        self.at("grow very slowly")
        # Upper center third: simple unnumbered clock icon above a PINK cell barely beginning to divide
        clk_c = np.array([0.0, 1.55, 0.0])
        clk_face = Circle(radius=0.52, stroke_color=TEXT, stroke_width=3.0, fill_color=BG, fill_opacity=0.9)
        clk_face.move_to(clk_c)
        clk_hand_hr = Line(clk_c, clk_c + np.array([0.0, 0.28, 0.0]), color=GOLD, stroke_width=3.8)
        clk_hand_min = Line(clk_c, clk_c + np.array([0.32, 0.08, 0.0]), color=TEXT, stroke_width=2.8)
        slow_cell_a = make_cell(PINK_CELL, radius=0.22).move_to((0.0, 0.58, 0.0))
        slow_cell_b = make_cell(PINK_CELL, radius=0.12).move_to((0.20, 0.58, 0.0))
        slow_lab = T("very slow growth", size=26, color=PINK_CELL, weight=BOLD).move_to((0.0, 0.02, 0.0))
        self.play(
            FadeIn(clk_face), FadeIn(clk_hand_hr), FadeIn(clk_hand_min),
            FadeIn(slow_cell_a), FadeIn(slow_lab),
            run_time=0.65,
        )
        # Slow hand rotation and barely budding division
        self.play(
            Rotate(clk_hand_min, angle=-PI * 0.45, about_point=clk_c),
            Rotate(clk_hand_hr, angle=-PI * 0.08, about_point=clk_c),
            FadeIn(slow_cell_b, scale=0.4),
            run_time=1.35,
            rate_func=linear,
        )

        self.at("depend on neighbors")
        # Lower center third: PINK cell linked by short dashed arrow to AMBER neighbor cell
        p_cell = make_cell(PINK_CELL, radius=0.24).move_to((-0.78, -1.05, 0.0))
        a_cell = make_cell(AMBER_CELL, radius=0.24).move_to((0.78, -1.05, 0.0))
        link = DashedLine(p_cell.get_right() + RIGHT * 0.08, a_cell.get_left() + LEFT * 0.08,
                          color=TEXT, stroke_width=2.8, dash_length=0.12)
        tip = Triangle(fill_color=TEXT, fill_opacity=1.0, stroke_width=0).scale(0.11).rotate(-PI / 2).move_to(p_cell.get_right() + RIGHT * 0.16)
        neigh_lab = T("needs neighbor", size=26, color=AMBER_CELL, weight=BOLD).move_to((0.0, -1.68, 0.0))
        self.play(
            FadeIn(p_cell), FadeIn(a_cell), Create(link), FadeIn(tip), FadeIn(neigh_lab),
            run_time=0.85,
        )

        self.at("though they lived in the drop")
        # Soft dashed arc curving cleanly beneath both stacked icons from empty vessel back to drop
        arc_pts = [
            v_empty.get_bottom() + DOWN * 0.12,
            np.array([2.0, -2.92, 0.0]),
            np.array([0.0, -3.05, 0.0]),
            np.array([-2.0, -2.92, 0.0]),
            drop.get_bottom() + DOWN * 0.12,
        ]
        arc_curve = VMobject(stroke_color=GOLD, stroke_width=3.0, stroke_opacity=0.80, fill_opacity=0)
        arc_curve.set_points_smoothly(arc_pts)
        dashed_arc = DashedVMobject(arc_curve, num_dashes=28)
        q_bg = Circle(radius=0.26, fill_color=BG, fill_opacity=0.95, stroke_color=GOLD, stroke_width=2.4).move_to((0.0, -3.05, 0.0))
        q_arc = T("?", size=28, color=GOLD, weight=BOLD).move_to(q_bg)
        self.play(Create(dashed_arc), FadeIn(q_bg), FadeIn(q_arc), run_time=1.0)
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
        g3 = lad.fill(3, "Check purity and limits")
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
