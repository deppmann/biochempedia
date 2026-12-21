"""Common Garden and Reciprocal Transplants (ladder film: Grade 7 -> High school -> College -> Graduate)

COLOUR MAP (one colour per concept for the entire film):
- VALLEY   = #F0A830 (AMBER)  : valley-origin plants, seeds, seedlings, recipe A cakes/batter
- MOUNTAIN = #3FB8C0 (TEAL)   : mountain-origin plants, seeds, seedlings, recipe B cakes/batter
- SITE_FX  = #B48BE8 (PURPLE) : growing-site effect brackets (change of one group across sites)
- SHARED   = #57B872 (GREEN)  : shared common garden plot / shared oven (matched surroundings)
- SLOPE    = #53695C (gray-green): schematic mountain slope terrain
- NEUTRAL  = #C8D0D8 (light gray): brackets, origin gap, dashed usual-growth outlines, ovens, trays
- GOLD     = #D4A843 (bp_style GOLD): ladder badge current rung and level name only
- TEXT     = bp_style TEXT    : primary labels and text

ONE WORLD CARRIED ACROSS THE FILM:
A schematic valley-to-mountain slope (valley floor on the left, ridge on the right) with AMBER
valley-origin plants and TEAL mountain-origin plants of the same leaf shape. It slides left for the
oven analogy and the reaction-norm plot, returns full width for the common garden, reciprocal
transplant, controls, maternal effects, natural-site factors, and closes beside the full HopLadder.

PER-SCENE MOTION PLAN (what changes on screen and what drives it):
- s00_g7_hook          : Valley AMBER plants grow tall and mountain TEAL plants grow short along
                         their stems from seedlings; gray height brackets draw beside each group
                         with the 'genes' ? 'surroundings' question.
- s01_title            : Standard TitleCard (LESSON = 'Methods Library').
- s02_g7_analogy       : Slope slides left; two ovens show original AMBER tall cake and TEAL flat
                         cake; fresh AMBER and TEAL batter pours into pans that slide into one
                         GREEN shared oven and rise (AMBER taller, bracket marks 'recipe' gap);
                         fresh swapped pans slide into right and left ovens and rise in each.
- s03_hs_common_garden : Badge hops Grade 7 -> High school; slope returns with central GREEN plot;
                         AMBER and TEAL seeds drift in, matching sun/rain appear; seedlings grow
                         tall AMBER vs short TEAL ('Gap persists'); clear wipe resets to seeds;
                         second outcome grows both groups to equal height ('Same height here').
- s04_hs_reciprocal    : Central plot becomes two site plots (valley & ridge); two trays of equal
                         seedlings deal alternately (fixed-seed random split) to both sites with
                         arrows; home-site seedlings lift & settle ('Home controls'); seed-pod
                         clusters grow above all four groups with 'home?' tags beside home groups.
- s05_hs_uses          : Slope dims; three small labeled objects pop in one per spoken clause:
                         grain stalks ('breeder'), seedling tray + thermometer ('forester'),
                         staked plot marker + seed packet ('restoration ecologist').
- s06_col_readout      : Badge hops High school -> College; slope compacts left; schematic plot
                         draws AMBER and TEAL lines across Valley & Mountain sites; gray 'origin'
                         bracket spans lines at Valley; PURPLE 'site' bracket spans AMBER's
                         Valley-to-Mountain drop projected onto the vertical scale.
- s07_col_predict      : Same plot gains linear cm scale (0–50 cm); AMBER dots at (Valley, 40) &
                         (Mountain, 20) and TEAL dots at (Valley, 30) & (Mountain, 10) plot with
                         their numbers as spoken; question card appears for predict pause.
- s08_pause            : PredictPause holding the exact plot, four labeled points, and question.
- s09_col_answer       : Question clears; gray origin bracket computes 40 - 30 = 10 cm at Valley,
                         shifts to Mountain for 20 - 10 = 10 cm, clears; PURPLE site bracket
                         projects AMBER 40 - 20 = 20 cm, then TEAL 30 - 10 = 20 cm; tag notes
                         'Site difference: 2× larger'.
- s10_grad_controls    : Badge hops College -> Graduate; slope returns with dashed usual-height
                         outlines beside home controls ('Usual growth here'); separate outcome
                         panel grows both home and transplanted groups below the dashed outlines
                         ('Poor growth here') with 'handling?' and 'bad year?' tags.
- s11_grad_limits      : GREEN shared garden shows AMBER and TEAL seeds with internal stored-food
                         reserves (AMBER larger, 'maternal effects'); Gen 1 plants grow and shed
                         equal-reserve Gen 2 seeds; Gen 2 grows to 'Gap persists' outcome, then
                         wipes to equal-height 'Gap fades' outcome.
- s11b_grad_sites      : Two-site slope shows warm/cold thermometer, large/small raindrop, and
                         dark/pale soil square at valley vs ridge; all three at each site shift
                         together inside a bracket labeled 'Several factors change together' and '?'.
- s12_grad_enabled     : Slope dims left; three small labeled objects pop in one per clause:
                         range map with dashed boundary ('Range limits'), branching stream with
                         generation tick bar ('Evolution across generations'), two nest bowls
                         with swapped tagged-egg arrows ('Cross-fostering').
- s13_close            : Corner badge grows into full HopLadder at left (here=Graduate); each rung
                         fills on its spoken cue beside the valley-and-mountain slope at right.
- s14_end              : Standard EndCard with script.json endLine.
"""
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Colour map
VALLEY = "#F0A830"         # AMBER: valley origin / recipe A
MOUNTAIN = TEAL            # TEAL:  mountain origin / recipe B
SITE_FX = "#B48BE8"        # PURPLE: site effect bracket
SHARED = "#57B872"         # GREEN: shared common garden / shared oven
SLOPE_FILL = "#4A5F52"     # neutral gray-green terrain fill
SLOPE_EDGE = "#869E90"     # neutral gray-green slope ridge line
NEUTRAL = "#C8D0D8"        # neutral light gray (brackets, ovens, outlines, trays)
NEUTRAL_DIM = "#6F7882"    # muted neutral for dimmed/background original cakes
SUN_COL = "#E8C964"        # neutral warm sun icon
RAIN_COL = "#7FB7E6"       # neutral raindrop icon
SOIL_DARK = "#5C4738"      # dark valley soil square
SOIL_PALE = "#B8A593"      # pale mountain soil square
THERM_WARM = "#E57A54"     # warm thermometer mercury
THERM_COLD = "#7EB9E8"     # cold thermometer mercury

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Level badge
def level_badge(level_index):
    """Mini HopLadder in the top-left corner inside x -6.3..-3.6, y 1.7..3.5.
    Returns a VGroup with attributes: .ladder, .gold, .hex, .label, .rungs, .stand(i), .rung_y(i).
    """
    x_c = -5.92
    half = 0.22
    y_bot = 1.98
    spacing = 0.38
    top_y = y_bot + 3 * spacing  # 3.12

    def rung_y(i):
        return y_bot + i * spacing

    rails = VGroup(
        Line([x_c - half, y_bot - 0.16, 0], [x_c - half, top_y + 0.28, 0], color=TEXT, stroke_width=3),
        Line([x_c + half, y_bot - 0.16, 0], [x_c + half, top_y + 0.28, 0], color=TEXT, stroke_width=3),
    )
    rungs = VGroup(*[
        Line([x_c - half, rung_y(i), 0], [x_c + half, rung_y(i), 0], color=TEXT, stroke_width=4)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line([x_c - half * 0.85, rung_y(level_index), 0],
                     [x_c + half * 0.85, rung_y(level_index), 0],
                     color=GOLD, stroke_width=4.5)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.40)
    hx.layout_ok = True

    def stand(i):
        return np.array([x_c, rung_y(i) + hx.height / 2 + 0.03, 0.0])

    hx.move_to(stand(level_index))

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x_c + half + 0.22, (y_bot + top_y) / 2, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.1:
        label.scale_to_fit_width(-3.1 - (x_c + half + 0.22))
        label.move_to([x_c + half + 0.22, (y_bot + top_y) / 2, 0], aligned_edge=LEFT)

    badge = VGroup(rails, rungs, gold_rung, hx, label)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold = gold_rung
    badge.hex = hx
    badge.label = label
    badge.x_c = x_c
    badge.rung_y = rung_y
    badge.stand = stand
    return badge


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung, moving the gold rung and swapping the level name."""
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([old_label.get_left()[0], old_label.get_center()[1], 0], aligned_edge=LEFT)
    if new_label.get_right()[0] > -3.1:
        new_label.scale_to_fit_width(-3.1 - old_label.get_left()[0])
        new_label.move_to([old_label.get_left()[0], old_label.get_center()[1], 0], aligned_edge=LEFT)

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(badge.stand(new_level)),
        badge.gold.animate.move_to([badge.x_c, badge.rung_y(new_level), 0]),
        FadeOut(old_label),
        run_time=run_time * 0.65,
        rate_func=smooth,
    )
    badge.remove(old_label)
    scene.remove(old_label)
    badge.add(new_label)
    scene.play(FadeIn(new_label), run_time=run_time * 0.35)
    scene.play(
        badge.animate.scale(1.12),
        run_time=0.14,
        rate_func=there_and_back,
    )
    badge.label = new_label


# ------------------------------------------------------------------ World & schematic parts
def make_plant(height=1.6, color=VALLEY, base=(0, 0, 0), leaf_scale=1.0, seed_pods=False):
    """Simple geometric schematic plant (stem + paired teardrop leaves, same leaf shape for both origins)."""
    b = np.array(base, dtype=float)
    stem_w = max(3.0, min(6.0, 2.8 + height * 1.4))
    stem = Line(b, b + UP * height, color=color, stroke_width=stem_w)
    stem.set_cap_style(CapStyleType.ROUND)

    leaves = VGroup()
    n_pairs = 2 if height >= 0.85 else 1
    for i in range(n_pairs):
        frac = 0.42 + i * 0.30 if n_pairs == 2 else 0.56
        y = b + UP * (height * frac)
        lw = 0.34 * leaf_scale * (1.0 - 0.14 * i)
        lh = 0.15 * leaf_scale * (1.0 - 0.12 * i)
        for side in (-1, 1):
            leaf = Ellipse(width=lw, height=lh, color=color, stroke_width=2.0,
                           fill_color=color, fill_opacity=0.82)
            leaf.rotate(side * 0.52)
            leaf.move_to(y + RIGHT * (side * lw * 0.56) + UP * 0.04)
            leaves.add(leaf)

    top_leaf = Ellipse(width=0.16 * leaf_scale, height=0.28 * leaf_scale, color=color,
                       stroke_width=1.8, fill_color=color, fill_opacity=0.92)
    top_leaf.move_to(b + UP * (height + 0.09 * leaf_scale))

    g = VGroup(stem, leaves, top_leaf)
    if seed_pods:
        pods = VGroup(*[
            Dot(b + UP * (height + 0.18 * leaf_scale) + RIGHT * dx + UP * dy,
                radius=0.055, color=color, stroke_color=TEXT, stroke_width=1.2)
            for dx, dy in [(-0.14, 0.04), (0.0, 0.14), (0.14, 0.04)]
        ])
        g.add(pods)
        g.pods = pods
    g.base = b
    g.stem_height = height
    return g


def make_seed(color=VALLEY, radius=0.11, reserve=None):
    """Schematic oval seed. If reserve is given (0..1), draw an internal stored-food mark."""
    coat = Ellipse(width=radius * 2.1, height=radius * 1.45, color=color, stroke_width=2.5,
                   fill_color=color, fill_opacity=0.28)
    g = VGroup(coat)
    if reserve is not None:
        inner = Ellipse(width=radius * 1.45 * reserve, height=radius * 0.92 * reserve,
                        color=GOLD if reserve > 0.6 else TEXT, stroke_width=0,
                        fill_color=GOLD if reserve > 0.6 else NEUTRAL, fill_opacity=0.92)
        inner.move_to(coat.get_center())
        g.add(inner)
        g.reserve_dot = inner
    return g


def slope_profile_y(x):
    """Smooth valley (left) to ridge (right) profile in full-frame coordinates."""
    t = np.clip((x + 1.8) / 4.2, 0.0, 1.0)
    s = t * t * (3.0 - 2.0 * t)
    return -2.05 + 2.05 * s  # valley y = -2.05, ridge y = 0.00


def make_slope(x_left=-6.4, x_right=6.4, bottom_y=-3.05):
    """Full-width schematic mountain slope polygon with top ridge line."""
    xs = np.linspace(x_left, x_right, 80)
    top_pts = [np.array([x, slope_profile_y(x), 0.0]) for x in xs]
    poly_pts = top_pts + [np.array([x_right, bottom_y, 0.0]), np.array([x_left, bottom_y, 0.0])]
    poly = Polygon(*poly_pts, color=SLOPE_EDGE, stroke_width=0,
                   fill_color=SLOPE_FILL, fill_opacity=0.72)
    edge = VMobject(stroke_color=SLOPE_EDGE, stroke_width=4, fill_opacity=0)
    edge.set_points_smoothly(top_pts)
    g = VGroup(poly, edge)
    g.valley_y = slope_profile_y(-4.2)
    g.ridge_y = slope_profile_y(4.2)
    return g


def dim_slope(slope, fill_alpha=0.22, edge_alpha=0.35):
    """Dim a slope VGroup without causing Manim to fill the open ridge line VMobject."""
    poly, edge = slope[0], slope[1]
    poly.set_fill(opacity=fill_alpha)
    edge.set_stroke(opacity=edge_alpha)
    edge.set_fill(opacity=0)
    return slope


def make_compact_slope(pos=(-4.55, -0.55, 0), scale=0.33):
    """Small reference slope on the left with tiny valley AMBER and mountain TEAL plants."""
    sl = make_slope()
    vp = VGroup(*[make_plant(1.6, VALLEY, base=(x, slope_profile_y(x), 0), leaf_scale=0.9)
                  for x in (-4.8, -4.0, -3.2)])
    mp = VGroup(*[make_plant(0.62, MOUNTAIN, base=(x, slope_profile_y(x), 0), leaf_scale=0.82)
                  for x in (3.2, 4.0, 4.8)])
    grp = VGroup(sl, vp, mp)
    grp.scale(scale).move_to(pos)
    grp.slope = sl
    grp.plants = VGroup(vp, mp)
    return grp


def v_bracket(x, y0, y1, color=NEUTRAL, side=RIGHT, tick=0.14, width=3.5):
    """Crisp vertical measurement bracket between y0 and y1 at x."""
    d = 1.0 if side is RIGHT else -1.0
    p0, p1 = np.array([x, y0, 0.0]), np.array([x, y1, 0.0])
    spine = Line(p0, p1, color=color, stroke_width=width)
    t0 = Line(p0, p0 - RIGHT * d * tick, color=color, stroke_width=width)
    t1 = Line(p1, p1 - RIGHT * d * tick, color=color, stroke_width=width)
    return VGroup(spine, t0, t1)


def h_bracket(x0, x1, y, color=NEUTRAL, tick=0.12, width=3.2):
    """Crisp horizontal measurement bracket between x0 and x1 at y."""
    p0, p1 = np.array([x0, y, 0.0]), np.array([x1, y, 0.0])
    spine = Line(p0, p1, color=color, stroke_width=width)
    t0 = Line(p0, p0 + UP * tick, color=color, stroke_width=width)
    t1 = Line(p1, p1 + UP * tick, color=color, stroke_width=width)
    return VGroup(spine, t0, t1)


def make_oven(width=2.15, height=1.75, color=NEUTRAL, label=None, heat_icon=False):
    """Simple schematic oven box with window cavity and optional matching-heat waves."""
    outer = RoundedRectangle(corner_radius=0.12, width=width, height=height,
                             stroke_color=color, stroke_width=3.5, fill_color=BG, fill_opacity=0.88)
    inner = RoundedRectangle(corner_radius=0.06, width=width - 0.34, height=height - 0.56,
                             stroke_color=color, stroke_width=2.0, fill_color=color, fill_opacity=0.10)
    inner.move_to(outer.get_center() + DOWN * 0.14)
    # 3 small control knobs along top bar
    knobs = VGroup(*[
        Dot(outer.get_top() + DOWN * 0.19 + RIGHT * dx, radius=0.055, color=color)
        for dx in (-0.55, 0.0, 0.55)
    ])
    g = VGroup(outer, inner, knobs)
    g.outer = outer
    g.inner = inner
    if heat_icon:
        waves = VGroup(*[
            ArcBetweenPoints(
                inner.get_bottom() + UP * 0.09 + RIGHT * (dx - 0.06),
                inner.get_bottom() + UP * 0.25 + RIGHT * (dx + 0.06),
                angle=1.4, color=GOLD, stroke_width=2.8
            )
            for dx in (-0.36, 0.0, 0.36)
        ])
        g.add(waves)
        g.heat = waves
    if label:
        lb = T(label, size=24, color=color).next_to(outer, DOWN, buff=0.14)
        g.add(lb)
        g.label = lb
    return g


def make_cake(width=0.68, height=0.65, color=VALLEY, bottom_pos=ORIGIN):
    """Schematic baked cake sitting inside a small pan."""
    pan = RoundedRectangle(corner_radius=0.03, width=width + 0.10, height=0.10,
                           stroke_color=NEUTRAL, stroke_width=2.0, fill_color=NEUTRAL, fill_opacity=0.6)
    pan.move_to(np.array(bottom_pos) + UP * 0.05)
    body = RoundedRectangle(corner_radius=0.08, width=width, height=height,
                            stroke_color=color, stroke_width=2.2, fill_color=color, fill_opacity=0.88)
    body.move_to(pan.get_top() + UP * (height / 2 - 0.02))
    g = VGroup(body, pan)
    g.body = body
    g.pan = pan
    return g


def make_sun(radius=0.22, color=SUN_COL):
    core = Circle(radius=radius, color=color, stroke_width=0, fill_color=color, fill_opacity=0.95)
    rays = VGroup(*[
        Line(core.get_center() + np.array([np.cos(a), np.sin(a), 0]) * (radius * 1.25),
             core.get_center() + np.array([np.cos(a), np.sin(a), 0]) * (radius * 1.75),
             color=color, stroke_width=3.2)
        for a in np.linspace(0, TAU, 8, endpoint=False)
    ])
    return VGroup(core, rays)


def make_raindrop(height=0.45, color=RAIN_COL):
    """Simple geometric teardrop."""
    w = height * 0.62
    pts = [
        np.array([0, height * 0.55, 0]),
        np.array([w * 0.55, -height * 0.08, 0]),
        np.array([0, -height * 0.45, 0]),
        np.array([-w * 0.55, -height * 0.08, 0]),
    ]
    drop = Polygon(*pts, color=color, stroke_width=2.0, fill_color=color, fill_opacity=0.88)
    drop.round_corners(radius=height * 0.14)
    return drop


def make_thermometer(height=0.95, level=0.8, color=THERM_WARM):
    tube = RoundedRectangle(corner_radius=0.07, width=0.14, height=height * 0.72,
                            stroke_color=NEUTRAL, stroke_width=2.4, fill_color=BG, fill_opacity=0.9)
    bulb = Circle(radius=0.15, color=color, stroke_width=2.4, stroke_color=NEUTRAL, fill_color=color, fill_opacity=0.95)
    bulb.next_to(tube, DOWN, buff=-0.05)
    fill_h = max(0.08, (height * 0.62) * level)
    mercury = Rectangle(width=0.07, height=fill_h, stroke_width=0, fill_color=color, fill_opacity=0.95)
    mercury.move_to(tube.get_bottom() + UP * (0.04 + fill_h / 2))
    return VGroup(tube, mercury, bulb)


def make_plot_frame(with_ticks=False):
    """Shared reaction-norm Plot builder for s06, s07, s08, s09."""
    yticks = [(0, "0"), (10, "10"), (20, "20"), (30, "30"), (40, "40"), (50, "50")] if with_ticks else ()
    ylabel = "Average height (cm)" if with_ticks else "Average height"
    P = Plot(
        box=(-0.4, 5.7, -1.6, 2.35),
        xr=(0.0, 3.0),
        yr=(0.0, 50.0),
        xticks=[(0.85, "Valley"), (2.15, "Mountain")],
        yticks=yticks,
        xlabel="Growing site",
        ylabel=ylabel,
        color=NEUTRAL,
        size=24,
        label_size=26,
        stroke=3.2,
    )
    return P


def build_data_lines(P):
    """Exact lines & points for the lesson's 40/20/30/10 cm example."""
    v_val = P.pt(0.85, 40)
    v_mtn = P.pt(2.15, 20)
    m_val = P.pt(0.85, 30)
    m_mtn = P.pt(2.15, 10)

    line_v = Line(v_val, v_mtn, color=VALLEY, stroke_width=5.5)
    line_m = Line(m_val, m_mtn, color=MOUNTAIN, stroke_width=5.5)
    dots_v = VGroup(
        Dot(v_val, radius=0.11, color=VALLEY, stroke_color=TEXT, stroke_width=2),
        Dot(v_mtn, radius=0.11, color=VALLEY, stroke_color=TEXT, stroke_width=2),
    )
    dots_m = VGroup(
        Dot(m_val, radius=0.11, color=MOUNTAIN, stroke_color=TEXT, stroke_width=2),
        Dot(m_mtn, radius=0.11, color=MOUNTAIN, stroke_color=TEXT, stroke_width=2),
    )
    lbl_v = T("Valley origin", size=24, color=VALLEY, weight=BOLD).next_to(v_mtn, RIGHT, buff=0.22)
    lbl_m = T("Mountain origin", size=24, color=MOUNTAIN, weight=BOLD).next_to(m_mtn, RIGHT, buff=0.22)
    return dict(
        v_val=v_val, v_mtn=v_mtn, m_val=m_val, m_mtn=m_mtn,
        line_v=line_v, line_m=line_m, dots_v=dots_v, dots_m=dots_m,
        lbl_v=lbl_v, lbl_m=lbl_m,
    )


# ------------------------------------------------------------------ Scenes
class S00G7Hook(SpokenScene):
    """Hook: tall AMBER valley plants vs short TEAL mountain plants; no level badge."""

    def construct(self):
        slope = make_slope()
        v_xs = [-5.0, -4.0, -3.0]
        m_xs = [3.0, 4.0, 5.0]

        v_final = VGroup(*[make_plant(2.05, VALLEY, base=(x, slope_profile_y(x), 0), leaf_scale=1.12)
                           for x in v_xs])
        m_final = VGroup(*[make_plant(0.72, MOUNTAIN, base=(x, slope_profile_y(x), 0), leaf_scale=0.95)
                           for x in m_xs])
        v_start = VGroup(*[make_plant(0.26, VALLEY, base=(x, slope_profile_y(x), 0), leaf_scale=0.45)
                           for x in v_xs])
        m_start = VGroup(*[make_plant(0.26, MOUNTAIN, base=(x, slope_profile_y(x), 0), leaf_scale=0.45)
                           for x in m_xs])

        v_lbl = T("Valley origin", size=28, color=VALLEY, weight=BOLD).move_to([-4.0, -2.55, 0])
        m_lbl = T("Mountain origin", size=28, color=MOUNTAIN, weight=BOLD).move_to([4.0, -0.58, 0])
        tag = scope_tag("schematic")

        self.play(FadeIn(slope), FadeIn(v_start), FadeIn(m_start), FadeIn(tag), run_time=0.45)

        self.at("valley plants grow", lead=0.2)
        self.play(
            Transform(v_start, v_final),
            FadeIn(v_lbl, shift=UP * 0.1),
            run_time=1.35,
        )

        self.at("mountain plants", lead=0.15)
        self.play(
            Transform(m_start, m_final),
            FadeIn(m_lbl, shift=UP * 0.1),
            run_time=1.25,
        )

        # Height brackets + question
        bv = v_bracket(-5.55, slope_profile_y(-5.0), slope_profile_y(-5.0) + 2.05, color=NEUTRAL, side=RIGHT)
        bm = v_bracket(5.55, slope_profile_y(5.0), slope_profile_y(5.0) + 0.72, color=NEUTRAL, side=LEFT)

        q_genes = T("Genes", size=38, color=TEXT, weight=BOLD)
        q_mark = chip("?", color=GOLD, size=34, pad=0.18, fill_opacity=0.22)
        q_surr = T("surroundings", size=38, color=TEXT, weight=BOLD)
        q_row = VGroup(q_genes, q_mark, q_surr).arrange(RIGHT, buff=0.35).move_to([0.0, 2.35, 0])

        self.at("genes or surroundings", lead=0.15)
        self.play(Create(bv), Create(bm), FadeIn(q_genes), FadeIn(q_surr), FadeIn(q_mark), run_time=0.85)

        self.at("how can scientists tell", lead=0.1)
        self.play(q_mark.animate.scale(1.18), run_time=0.35, rate_func=there_and_back)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Common Garden and Reciprocal Transplants"


class S02G7Analogy(SpokenScene):
    """Oven & cake analogy: fresh batter in shared oven, then fresh batter swapped between ovens."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")

        # Start with the slope full-width briefly, then slide left
        slope_full = make_slope()
        vp_full = VGroup(*[make_plant(1.9, VALLEY, base=(x, slope_profile_y(x), 0), leaf_scale=1.0)
                           for x in (-4.8, -4.0, -3.2)])
        mp_full = VGroup(*[make_plant(0.68, MOUNTAIN, base=(x, slope_profile_y(x), 0), leaf_scale=0.9)
                           for x in (3.2, 4.0, 4.8)])
        world = VGroup(slope_full, vp_full, mp_full)

        self.add(badge, tag, world)

        compact = make_compact_slope(pos=(-4.85, -0.55, 0), scale=0.28)
        self.at("common garden", lead=0.15)
        self.play(Transform(world, compact), run_time=1.0)

        # Two original ovens at center-right
        ov_l = make_oven(width=2.3, height=1.7, color=NEUTRAL, label="Oven 1")
        ov_l.move_to([-0.8, 1.55, 0])
        ov_r = make_oven(width=2.3, height=1.7, color=NEUTRAL, label="Oven 2")
        ov_r.move_to([3.3, 1.55, 0])

        cake_l_orig = make_cake(width=0.9, height=0.82, color=VALLEY,
                                bottom_pos=ov_l.inner.get_bottom() + UP * 0.04)
        cake_r_orig = make_cake(width=0.9, height=0.28, color=MOUNTAIN,
                                bottom_pos=ov_r.inner.get_bottom() + UP * 0.04)
        rec_a = T("Recipe A", size=24, color=VALLEY, weight=BOLD).next_to(ov_l, UP, buff=0.12)
        rec_b = T("Recipe B", size=24, color=MOUNTAIN, weight=BOLD).next_to(ov_r, UP, buff=0.12)

        self.at("picture two cakes", lead=0.15)
        self.play(FadeIn(ov_l), FadeIn(ov_r), FadeIn(rec_a), FadeIn(rec_b), run_time=0.65)
        self.at("one tall", lead=0.12)
        self.play(FadeIn(cake_l_orig, shift=UP * 0.08), run_time=0.45)
        self.at("one flat", lead=0.12)
        self.play(FadeIn(cake_r_orig, shift=UP * 0.08), run_time=0.45)

        # Dim originals and bake fresh batter of both in ONE shared GREEN oven
        ov_shared = make_oven(width=3.2, height=1.9, color=SHARED, label="Shared oven", heat_icon=True)
        ov_shared.move_to([1.25, -1.65, 0])

        bat_a_start = make_cake(width=0.72, height=0.16, color=VALLEY,
                                bottom_pos=ov_shared.inner.get_bottom() + LEFT * 0.65 + UP * 0.14)
        bat_b_start = make_cake(width=0.72, height=0.16, color=MOUNTAIN,
                                bottom_pos=ov_shared.inner.get_bottom() + RIGHT * 0.65 + UP * 0.14)
        bat_a_risen = make_cake(width=0.72, height=0.80, color=VALLEY,
                                bottom_pos=ov_shared.inner.get_bottom() + LEFT * 0.65 + UP * 0.14)
        bat_b_risen = make_cake(width=0.72, height=0.38, color=MOUNTAIN,
                                bottom_pos=ov_shared.inner.get_bottom() + RIGHT * 0.65 + UP * 0.14)

        self.at("bake fresh batter", lead=0.15)
        self.play(
            cake_l_orig.animate.set_opacity(0.35),
            cake_r_orig.animate.set_opacity(0.35),
            FadeIn(ov_shared),
            run_time=0.75,
        )
        self.at("in one oven", lead=0.15)
        self.play(FadeIn(bat_a_start, shift=DOWN * 0.2), FadeIn(bat_b_start, shift=DOWN * 0.2), run_time=0.55)
        self.play(Transform(bat_a_start, bat_a_risen), Transform(bat_b_start, bat_b_risen), run_time=1.15)

        gap_br = v_bracket(
            ov_shared.inner.get_right()[0] - 0.18,
            bat_b_risen.body.get_top()[1],
            bat_a_risen.body.get_top()[1],
            color=NEUTRAL, side=RIGHT, tick=0.12
        )
        gap_lbl = T("recipe", size=26, color=TEXT, weight=BOLD).next_to(ov_shared.outer, RIGHT, buff=0.28)
        gap_lbl.set_y(gap_br.get_center()[1])
        self.at("a gap that remains", lead=0.15)
        self.play(Create(gap_br), FadeIn(gap_lbl), run_time=0.65)

        # Swapping ovens: fresh batter of A in Oven 2, fresh batter of B in Oven 1
        swap_a_start = make_cake(width=0.55, height=0.14, color=VALLEY,
                                 bottom_pos=ov_r.inner.get_bottom() + RIGHT * 0.42 + UP * 0.04)
        swap_b_start = make_cake(width=0.55, height=0.14, color=MOUNTAIN,
                                 bottom_pos=ov_l.inner.get_bottom() + LEFT * 0.42 + UP * 0.04)
        swap_a_risen = make_cake(width=0.55, height=0.50, color=VALLEY,
                                 bottom_pos=ov_r.inner.get_bottom() + RIGHT * 0.42 + UP * 0.04)
        swap_b_risen = make_cake(width=0.55, height=0.46, color=MOUNTAIN,
                                 bottom_pos=ov_l.inner.get_bottom() + LEFT * 0.42 + UP * 0.04)

        lbl_y = ov_l.outer.get_top()[1] + 0.28
        lbl_swap_b = T("new B", size=22, color=MOUNTAIN, weight=BOLD).move_to([ov_l.get_x() - 0.56, lbl_y, 0])
        lbl_orig_a = T("orig A", size=22, color=VALLEY).set_opacity(0.45).move_to([ov_l.get_x() + 0.56, lbl_y, 0])
        lbl_orig_b = T("orig B", size=22, color=MOUNTAIN).set_opacity(0.45).move_to([ov_r.get_x() - 0.56, lbl_y, 0])
        lbl_swap_a = T("new A", size=22, color=VALLEY, weight=BOLD).move_to([ov_r.get_x() + 0.56, lbl_y, 0])

        self.at("swapping ovens", lead=0.15)
        self.play(FadeOut(rec_a), FadeOut(rec_b), run_time=0.18)
        self.play(
            FadeIn(lbl_swap_b),
            FadeIn(lbl_orig_a),
            FadeIn(lbl_orig_b),
            FadeIn(lbl_swap_a),
            cake_l_orig.animate.shift(RIGHT * 0.42),
            cake_r_orig.animate.shift(LEFT * 0.42),
            FadeIn(swap_a_start, shift=UP * 0.25),
            FadeIn(swap_b_start, shift=UP * 0.25),
            run_time=0.80,
        )
        self.at("each recipe in both", lead=0.15)
        self.play(
            Transform(swap_a_start, swap_a_risen),
            Transform(swap_b_start, swap_b_risen),
            run_time=1.05,
        )
        self.finish()


class S03HsCommonGarden(SpokenScene):
    """Badge hops to High school. Shared GREEN plot tests two outcomes (persists vs alike)."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        slope = make_slope()
        self.add(badge, tag, slope)

        self.at("in a common", lead=0.1)
        hop_badge(self, badge, 1, run_time=0.6)

        # Central GREEN plot sits flat on the middle-upper slope clearing (opaque fill hides ridge line)
        plot_bg = RoundedRectangle(corner_radius=0.12, width=5.6, height=0.72,
                                   stroke_width=0, fill_color=BG, fill_opacity=0.92).move_to([0.0, -1.65, 0])
        plot_box = RoundedRectangle(corner_radius=0.12, width=5.6, height=0.72,
                                    stroke_color=SHARED, stroke_width=3.5,
                                    fill_color=SHARED, fill_opacity=0.30).move_to([0.0, -1.65, 0])
        plot_grp = VGroup(plot_bg, plot_box)
        plot_lbl = T("common garden", size=26, color=SHARED, weight=BOLD).next_to(plot_box, DOWN, buff=0.14)

        v_seeds_src = VGroup(*[make_seed(VALLEY, radius=0.11) for _ in range(3)]).arrange(RIGHT, buff=0.18).move_to([-4.6, -1.5, 0])
        m_seeds_src = VGroup(*[make_seed(MOUNTAIN, radius=0.11) for _ in range(3)]).arrange(RIGHT, buff=0.18).move_to([4.6, 0.45, 0])

        v_plot_xs = [-1.8, -1.1, -0.4]
        m_plot_xs = [0.4, 1.1, 1.8]
        v_seeds_in = VGroup(*[make_seed(VALLEY, radius=0.10).move_to([x, -1.32, 0]) for x in v_plot_xs])
        m_seeds_in = VGroup(*[make_seed(MOUNTAIN, radius=0.10).move_to([x, -1.32, 0]) for x in m_plot_xs])

        self.at("valley and mountain seeds", lead=0.15)
        self.play(FadeIn(plot_grp), FadeIn(plot_lbl), FadeIn(v_seeds_src), FadeIn(m_seeds_src), run_time=0.65)
        self.at("share one plot", lead=0.15)
        self.play(
            Transform(v_seeds_src, v_seeds_in),
            Transform(m_seeds_src, m_seeds_in),
            run_time=0.85,
        )

        # Matching sun & rain icons above the shared plot
        sun = make_sun(radius=0.24).move_to([-0.9, 1.65, 0])
        rain = make_raindrop(height=0.46).move_to([0.9, 1.65, 0])
        match_lbl = T("same soil & weather", size=24, color=TEXT).move_to([0.0, 2.25, 0])
        self.at("soil and weather match", lead=0.15)
        self.play(FadeIn(sun, shift=DOWN * 0.12), FadeIn(rain, shift=DOWN * 0.12), FadeIn(match_lbl), run_time=0.65)

        # Outcome 1: height gap persists
        v_tall = VGroup(*[make_plant(2.0, VALLEY, base=(x, -1.29, 0), leaf_scale=1.0) for x in v_plot_xs])
        m_short = VGroup(*[make_plant(0.85, MOUNTAIN, base=(x, -1.29, 0), leaf_scale=0.9) for x in m_plot_xs])
        out1_lbl = T("Gap persists: suggests inherited differences", size=26, color=TEXT, weight=BOLD).move_to([1.05, 2.85, 0])

        self.at("height gap persists", lead=0.15)
        self.play(FadeOut(v_seeds_src), FadeOut(m_seeds_src), FadeOut(match_lbl), run_time=0.22)
        self.play(
            *[GrowFromPoint(p, p.base) for p in v_tall],
            *[GrowFromPoint(p, p.base) for p in m_short],
            run_time=1.05,
        )
        self.at("inherited differences", lead=0.15)
        self.play(FadeIn(out1_lbl, shift=DOWN * 0.08), run_time=0.55)

        # Clear wipe back to seeds for outcome 2 (never shrink grown plants)
        self.at("if they grow alike", lead=0.25)
        wipe_lbl = T("other possible outcome", size=24, color=GOLD, weight=BOLD).move_to([0.0, 2.95, 0])
        v_seeds_2 = VGroup(*[make_seed(VALLEY, radius=0.10).move_to([x, -1.32, 0]) for x in v_plot_xs])
        m_seeds_2 = VGroup(*[make_seed(MOUNTAIN, radius=0.10).move_to([x, -1.32, 0]) for x in m_plot_xs])
        self.play(
            FadeOut(v_tall), FadeOut(m_short),
            swap(out1_lbl, wipe_lbl, run_time=0.45),
            FadeIn(v_seeds_2), FadeIn(m_seeds_2),
            run_time=0.55,
        )

        # Outcome 2: both groups grow to the same height
        v_same = VGroup(*[make_plant(1.55, VALLEY, base=(x, -1.29, 0), leaf_scale=0.96) for x in v_plot_xs])
        m_same = VGroup(*[make_plant(1.55, MOUNTAIN, base=(x, -1.29, 0), leaf_scale=0.96) for x in m_plot_xs])
        out2_lbl = T("Same height here", size=28, color=TEXT, weight=BOLD).move_to([0.0, 2.95, 0])

        self.play(FadeOut(v_seeds_2), FadeOut(m_seeds_2), run_time=0.15)
        self.play(
            *[GrowFromPoint(p, p.base) for p in v_same],
            *[GrowFromPoint(p, p.base) for p in m_same],
            swap(wipe_lbl, out2_lbl, run_time=0.65),
            run_time=1.0,
        )
        self.finish()


class S04HsReciprocal(SpokenScene):
    """Reciprocal transplant: random split of equal seedlings, home controls, seed-pod clusters."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        slope = make_slope()
        self.add(badge, tag, slope)

        v_plot = RoundedRectangle(corner_radius=0.1, width=3.5, height=0.42,
                                  stroke_color=NEUTRAL, stroke_width=2.5,
                                  fill_color=NEUTRAL, fill_opacity=0.18).move_to([-4.2, -2.05, 0])
        m_plot = RoundedRectangle(corner_radius=0.1, width=3.5, height=0.42,
                                  stroke_color=NEUTRAL, stroke_width=2.5,
                                  fill_color=NEUTRAL, fill_opacity=0.18).move_to([4.2, 0.0, 0])
        v_site_lbl = T("Valley site", size=24, color=NEUTRAL).next_to(v_plot, DOWN, buff=0.14)
        m_site_lbl = T("Mountain site", size=24, color=NEUTRAL).next_to(m_plot, DOWN, buff=0.14)

        self.play(FadeIn(v_plot), FadeIn(m_plot), FadeIn(v_site_lbl), FadeIn(m_site_lbl), run_time=0.65)

        # Two trays of equal-size seedlings
        rng = np.random.default_rng(7)
        v_tray_box = RoundedRectangle(corner_radius=0.1, width=2.4, height=0.85,
                                      stroke_color=VALLEY, stroke_width=2.5, fill_color=BG, fill_opacity=0.9).move_to([-1.6, 2.05, 0])
        m_tray_box = RoundedRectangle(corner_radius=0.1, width=2.4, height=0.85,
                                      stroke_color=MOUNTAIN, stroke_width=2.5, fill_color=BG, fill_opacity=0.9).move_to([1.6, 2.05, 0])

        v_sdl = VGroup(*[make_plant(0.42, VALLEY, base=(v_tray_box.get_center()[0] + dx, 1.80, 0), leaf_scale=0.62)
                         for dx in (-0.84, -0.28, 0.28, 0.84)])
        m_sdl = VGroup(*[make_plant(0.42, MOUNTAIN, base=(m_tray_box.get_center()[0] + dx, 1.80, 0), leaf_scale=0.62)
                         for dx in (-0.84, -0.28, 0.28, 0.84)])

        self.at("reciprocal transplant", lead=0.15)
        self.play(FadeIn(v_tray_box), FadeIn(m_tray_box), FadeIn(v_sdl), FadeIn(m_sdl), run_time=0.65)

        # Randomly split indices (fixed integer seed)
        v_order = list(rng.permutation(4))
        m_order = list(rng.permutation(4))
        v_home_idx, v_away_idx = v_order[:2], v_order[2:]
        m_home_idx, m_away_idx = m_order[:2], m_order[2:]

        # Target bases on the two site plots
        vv_xs = [-5.45, -4.85]
        vm_xs = [-3.65, -3.05]
        mv_xs = [3.05, 3.65]
        mm_xs = [4.85, 5.45]

        anims = []
        v_home_group, v_away_group = VGroup(), VGroup()
        m_home_group, m_away_group = VGroup(), VGroup()
        for k, idx in enumerate(v_home_idx):
            dest = np.array([vv_xs[k], -1.84, 0])
            anims.append(v_sdl[idx].animate.move_to(dest + UP * 0.24))
            v_home_group.add(v_sdl[idx])
        for k, idx in enumerate(v_away_idx):
            dest = np.array([mv_xs[k], 0.21, 0])
            anims.append(v_sdl[idx].animate.move_to(dest + UP * 0.24))
            v_away_group.add(v_sdl[idx])
        for k, idx in enumerate(m_away_idx):
            dest = np.array([vm_xs[k], -1.84, 0])
            anims.append(m_sdl[idx].animate.move_to(dest + UP * 0.24))
            m_away_group.add(m_sdl[idx])
        for k, idx in enumerate(m_home_idx):
            dest = np.array([mm_xs[k], 0.21, 0])
            anims.append(m_sdl[idx].animate.move_to(dest + UP * 0.24))
            m_home_group.add(m_sdl[idx])

        arr_up = CurvedArrow([-2.4, -0.8, 0], [2.4, 0.75, 0], angle=-0.25, color=VALLEY, stroke_width=3.5, tip_length=0.22)
        arr_dn = CurvedArrow([2.4, 0.25, 0], [-2.4, -1.25, 0], angle=-0.25, color=MOUNTAIN, stroke_width=3.5, tip_length=0.22)

        self.at("randomly splits", lead=0.15)
        self.play(Create(arr_up), Create(arr_dn), run_time=0.55)
        self.play(*anims, run_time=1.35)
        self.at("between both sites", lead=0.1)
        self.play(FadeOut(arr_up), FadeOut(arr_dn), FadeOut(v_tray_box), FadeOut(m_tray_box), run_time=0.45)

        # Home controls lift slightly and settle
        hc_lbl_v = T("Home control", size=24, color=VALLEY, weight=BOLD).move_to([-5.15, -0.55, 0])
        hc_lbl_m = T("Home control", size=24, color=MOUNTAIN, weight=BOLD).move_to([5.15, 1.55, 0])

        self.at("locals replanted at home", lead=0.15)
        self.play(
            v_home_group.animate.shift(UP * 0.35),
            m_home_group.animate.shift(UP * 0.35),
            FadeIn(hc_lbl_v), FadeIn(hc_lbl_m),
            run_time=0.55,
        )
        self.play(
            v_home_group.animate.shift(DOWN * 0.35),
            m_home_group.animate.shift(DOWN * 0.35),
            run_time=0.55,
        )

        # Seed-pod clusters pop above each group + 'home?' tags beside home groups
        pod_groups = VGroup()
        for grp, col in [(v_home_group, VALLEY), (v_away_group, VALLEY), (m_away_group, MOUNTAIN), (m_home_group, MOUNTAIN)]:
            for pl in grp:
                cx = pl.get_center()[0]
                ty = pl.get_top()[1] + 0.14
                pods = VGroup(*[
                    Dot([cx + dx, ty + dy, 0], radius=0.055, color=col, stroke_color=TEXT, stroke_width=1.2)
                    for dx, dy in [(-0.10, 0.0), (0.0, 0.10), (0.10, 0.0)]
                ])
                pod_groups.add(pods)

        home_q_v = chip("home?", color=GOLD, size=24, pad=0.14).move_to([-5.15, -0.05, 0])
        home_q_m = chip("home?", color=GOLD, size=24, pad=0.14).move_to([5.15, 2.05, 0])

        self.at("survival and seeds", lead=0.15)
        self.play(FadeIn(pod_groups, shift=UP * 0.08), run_time=0.65)
        self.at("best at home", lead=0.15)
        self.play(FadeIn(home_q_v), FadeIn(home_q_m), run_time=0.45)
        self.finish()


class S05HsUses(SpokenScene):
    """Three small labeled objects: breeder, forester, restoration ecologist (no people)."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        slope = dim_slope(make_slope(), fill_alpha=0.24, edge_alpha=0.35)
        self.add(badge, tag, slope)

        # 1. Breeder: row of grain stalks
        stalks = VGroup()
        for i, h in enumerate([1.15, 1.45, 0.95, 1.3]):
            st = Line([i * 0.34, 0, 0], [i * 0.34, h, 0], color=VALLEY, stroke_width=4)
            head = Ellipse(width=0.14, height=0.38, color=GOLD, fill_color=GOLD, fill_opacity=0.85, stroke_width=1.5).move_to([i * 0.34, h + 0.12, 0])
            stalks.add(VGroup(st, head))
        stalks.move_to([-3.8, 1.45, 0])
        lbl_b = T("breeder", size=30, color=TEXT, weight=BOLD).next_to(stalks, DOWN, buff=0.28)
        g_breeder = VGroup(stalks, lbl_b)

        # 2. Forester: seedling tray + thermometer
        tray = RoundedRectangle(corner_radius=0.08, width=1.6, height=0.45,
                                stroke_color=NEUTRAL, stroke_width=2.5, fill_color=SHARED, fill_opacity=0.25)
        tr_plants = VGroup(*[make_plant(0.45, MOUNTAIN, base=(tray.get_center()[0] + dx, tray.get_top()[1], 0), leaf_scale=0.58)
                             for dx in (-0.48, 0.0, 0.48)])
        therm = make_thermometer(height=1.05, level=0.72, color=THERM_WARM).next_to(tray, RIGHT, buff=0.28).align_to(tray, DOWN)
        forester_pic = VGroup(tray, tr_plants, therm).move_to([0.0, 1.45, 0])
        lbl_f = T("forester", size=30, color=TEXT, weight=BOLD).next_to(forester_pic, DOWN, buff=0.28)
        g_forester = VGroup(forester_pic, lbl_f)

        # 3. Restoration ecologist: staked plot marker + seed packet
        stake_post = Line([0, 0, 0], [0, 1.15, 0], color=NEUTRAL, stroke_width=4.5)
        stake_flag = Polygon([0, 1.15, 0], [0.55, 0.98, 0], [0, 0.80, 0], color=SHARED, fill_color=SHARED, fill_opacity=0.85, stroke_width=2)
        packet = RoundedRectangle(corner_radius=0.06, width=0.68, height=0.92,
                                  stroke_color=VALLEY, stroke_width=2.5, fill_color=VALLEY, fill_opacity=0.22).move_to([0.92, 0.52, 0])
        pkt_seed = make_seed(VALLEY, radius=0.12).move_to(packet.get_center())
        eco_pic = VGroup(stake_post, stake_flag, packet, pkt_seed).move_to([3.8, 1.45, 0])
        lbl_e = T("restoration ecologist", size=28, color=TEXT, weight=BOLD).next_to(eco_pic, DOWN, buff=0.28)
        g_eco = VGroup(eco_pic, lbl_e)

        self.at("breeders", lead=0.15)
        self.play(FadeIn(g_breeder, shift=UP * 0.12), run_time=0.55)

        self.at("foresters", lead=0.15)
        self.play(FadeIn(g_forester, shift=UP * 0.12), run_time=0.55)

        self.at("restoration ecologists", lead=0.15)
        self.play(FadeIn(g_eco, shift=UP * 0.12), run_time=0.55)

        self.wait(max(0.2, self.t_of("sites") - self.elapsed() + 0.35))
        self.play(FadeOut(g_breeder), FadeOut(g_forester), FadeOut(g_eco), run_time=0.45)
        self.finish()


class S06ColReadout(SpokenScene):
    """Badge hops to College. Reaction-norm plot without numbers: origin gap vs site change."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        compact = make_compact_slope(pos=(-4.55, -0.55, 0), scale=0.33)
        self.add(badge, tag, compact)

        self.at("plot average height", lead=0.1)
        hop_badge(self, badge, 2, run_time=0.6)

        P = make_plot_frame(with_ticks=False)
        d = build_data_lines(P)

        self.play(Create(P), run_time=0.75)
        self.at("one line per group", lead=0.15)
        self.play(
            Create(d["line_v"]), FadeIn(d["dots_v"]), FadeIn(d["lbl_v"]),
            Create(d["line_m"]), FadeIn(d["dots_m"]), FadeIn(d["lbl_m"]),
            run_time=1.0,
        )

        # Origin gap bracket at Valley position
        br_orig = v_bracket(d["v_val"][0] - 0.25, d["m_val"][1], d["v_val"][1], color=NEUTRAL, side=LEFT, tick=0.14)
        lbl_orig = T("origin", size=26, color=NEUTRAL, weight=BOLD).next_to(br_orig, LEFT, buff=0.18)

        self.at("gap between lines at one site", lead=0.15)
        self.play(Create(br_orig), FadeIn(lbl_orig), run_time=0.75)

        # Site effect bracket projecting AMBER's Valley and Mountain heights to vertical scale
        proj_top = DashedLine(d["v_val"], [P.x0, d["v_val"][1], 0], color=SITE_FX, stroke_width=2.5, dash_length=0.12)
        proj_bot = DashedLine(d["v_mtn"], [P.x0, d["v_mtn"][1], 0], color=SITE_FX, stroke_width=2.5, dash_length=0.12)
        br_site = v_bracket(P.x0 - 0.16, d["v_mtn"][1], d["v_val"][1], color=SITE_FX, side=LEFT, tick=0.14, width=4.0)
        lbl_site = T("site", size=26, color=SITE_FX, weight=BOLD).next_to(br_site, LEFT, buff=0.18)

        self.at("change between sites", lead=0.15)
        self.play(Create(proj_top), Create(proj_bot), Create(br_site), FadeIn(lbl_site), run_time=0.95)
        self.finish()


class S07ColPredict(SpokenScene):
    """Add cm scale and plot exact 40, 20, 30, 10 cm points, then ask the predict question."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        compact = make_compact_slope(pos=(-4.55, -0.55, 0), scale=0.33)
        P = make_plot_frame(with_ticks=True)
        d = build_data_lines(P)

        self.add(badge, tag, compact, P)

        # Pop each value & dot as spoken (clear padding from dots and lines)
        n40 = M("40", size=26, color=VALLEY).next_to(d["v_val"], UL, buff=0.20)
        n20 = M("20", size=26, color=VALLEY).next_to(d["v_mtn"], UR, buff=0.22).shift(LEFT * 0.14 + UP * 0.08)
        n30 = M("30", size=26, color=MOUNTAIN).next_to(d["m_val"], DL, buff=0.20)
        n10 = M("10", size=26, color=MOUNTAIN).next_to(d["m_mtn"], DOWN, buff=0.22)

        self.at("40", lead=0.15)
        self.play(FadeIn(d["dots_v"][0]), FadeIn(n40), run_time=0.45)

        self.at("20", lead=0.15)
        self.play(FadeIn(d["dots_v"][1]), FadeIn(n20), Create(d["line_v"]), FadeIn(d["lbl_v"]), run_time=0.65)

        self.at("30", lead=0.15)
        self.play(FadeIn(d["dots_m"][0]), FadeIn(n30), run_time=0.45)

        self.at("10", lead=0.15)
        self.play(FadeIn(d["dots_m"][1]), FadeIn(n10), Create(d["line_m"]), FadeIn(d["lbl_m"]), run_time=0.65)

        q = question_card("Larger difference: origin or site?", y=-3.05, size=32, max_w=9.8)
        self.at("which changes height more", lead=0.15)
        self.play(FadeIn(q.question, shift=UP * 0.1), run_time=0.55)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Larger difference: origin or site?"
    CARD = {"y": -3.05, "size": 32, "max_w": 9.2}
    RING_AT = (5.95, -2.95, 0)
    SECONDS = 4.5

    def backdrop(self):
        compact = make_compact_slope(pos=(-4.55, -0.55, 0), scale=0.33)
        P = make_plot_frame(with_ticks=True)
        d = build_data_lines(P)
        n40 = M("40", size=26, color=VALLEY).next_to(d["v_val"], UL, buff=0.20)
        n20 = M("20", size=26, color=VALLEY).next_to(d["v_mtn"], UR, buff=0.22).shift(LEFT * 0.14 + UP * 0.08)
        n30 = M("30", size=26, color=MOUNTAIN).next_to(d["m_val"], DL, buff=0.20)
        n10 = M("10", size=26, color=MOUNTAIN).next_to(d["m_mtn"], DOWN, buff=0.22)
        tag = scope_tag("schematic").move_to([4.45, -3.38, 0])
        return VGroup(compact, P, d["line_v"], d["line_m"], d["dots_v"], d["dots_m"],
                      d["lbl_v"], d["lbl_m"], n40, n20, n30, n10, tag)


class S09ColAnswer(SpokenScene):
    """Step through exact origin (10 cm) and site (20 cm) calculations, one at a time."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        compact = make_compact_slope(pos=(-4.55, -0.55, 0), scale=0.33)
        P = make_plot_frame(with_ticks=True)
        d = build_data_lines(P)
        n40 = M("40", size=26, color=VALLEY).next_to(d["v_val"], UL, buff=0.20)
        n20 = M("20", size=26, color=VALLEY).next_to(d["v_mtn"], UR, buff=0.22).shift(LEFT * 0.14 + UP * 0.08)
        n30 = M("30", size=26, color=MOUNTAIN).next_to(d["m_val"], DL, buff=0.20)
        n10 = M("10", size=26, color=MOUNTAIN).next_to(d["m_mtn"], DOWN, buff=0.22)

        self.add(badge, tag, compact, P, d["line_v"], d["line_m"], d["dots_v"], d["dots_m"],
                 d["lbl_v"], d["lbl_m"], n40, n20, n30, n10)

        ans_site = T("Growing site", size=34, color=SITE_FX, weight=BOLD).move_to([2.65, -2.95, 0])
        self.at("growing", lead=0.1)
        self.play(FadeIn(ans_site, shift=UP * 0.08), run_time=0.45)

        # Origin: 40 - 30 = 10 cm (Valley) with translucent span band
        span_o1 = Rectangle(width=0.24, height=abs(d["v_val"][1] - d["m_val"][1]),
                            stroke_width=0, fill_color=NEUTRAL, fill_opacity=0.20).move_to(
            [d["v_val"][0] - 0.16, (d["v_val"][1] + d["m_val"][1]) / 2, 0])
        br_o1 = v_bracket(d["v_val"][0] - 0.28, d["m_val"][1], d["v_val"][1], color=NEUTRAL, side=LEFT, tick=0.12, width=3.8)
        eq_o1 = M("Origin: 40 − 30 = 10 cm", size=28, color=NEUTRAL).move_to([2.65, -2.95, 0])
        self.at("40", lead=0.15, nth=0)
        self.play(FadeIn(span_o1), Create(br_o1), swap(ans_site, eq_o1, run_time=0.45), run_time=0.55)

        # Origin: 20 - 10 = 10 cm (Mountain)
        span_o2 = Rectangle(width=0.24, height=abs(d["v_mtn"][1] - d["m_mtn"][1]),
                            stroke_width=0, fill_color=NEUTRAL, fill_opacity=0.20).move_to(
            [d["v_mtn"][0] - 0.16, (d["v_mtn"][1] + d["m_mtn"][1]) / 2, 0])
        br_o2 = v_bracket(d["v_mtn"][0] - 0.28, d["m_mtn"][1], d["v_mtn"][1], color=NEUTRAL, side=LEFT, tick=0.12, width=3.8)
        eq_o2 = M("Origin: 20 − 10 = 10 cm", size=28, color=NEUTRAL).move_to([2.65, -2.95, 0])
        self.at("20", lead=0.15, nth=0)
        self.play(Transform(span_o1, span_o2), Transform(br_o1, br_o2), swap(eq_o1, eq_o2, run_time=0.45), run_time=0.65)

        # Clear origin bracket before site bracket
        self.at("moving", lead=0.15)
        self.play(FadeOut(span_o1), FadeOut(br_o1), FadeOut(eq_o2), run_time=0.35)

        # Site: AMBER 40 - 20 = 20 cm
        p_t1 = DashedLine(d["v_val"], [P.x0, d["v_val"][1], 0], color=SITE_FX, stroke_width=2.5, dash_length=0.12)
        p_b1 = DashedLine(d["v_mtn"], [P.x0, d["v_mtn"][1], 0], color=SITE_FX, stroke_width=2.5, dash_length=0.12)
        span_s1 = Rectangle(width=0.36, height=abs(d["v_val"][1] - d["v_mtn"][1]),
                            stroke_width=0, fill_color=SITE_FX, fill_opacity=0.22).move_to(
            [P.x0 - 0.44, (d["v_val"][1] + d["v_mtn"][1]) / 2, 0])
        br_s1 = v_bracket(P.x0 - 0.62, d["v_mtn"][1], d["v_val"][1], color=SITE_FX, side=LEFT, tick=0.12, width=4.0)
        eq_s1 = M("Site: 40 − 20 = 20 cm", size=28, color=SITE_FX).move_to([2.65, -2.95, 0])
        self.at("40", lead=0.15, nth=1)
        self.play(Create(p_t1), Create(p_b1), FadeIn(span_s1), Create(br_s1), FadeIn(eq_s1), run_time=0.65)

        # Site: TEAL 30 - 10 = 20 cm
        p_t2 = DashedLine(d["m_val"], [P.x0, d["m_val"][1], 0], color=SITE_FX, stroke_width=2.5, dash_length=0.12)
        p_b2 = DashedLine(d["m_mtn"], [P.x0, d["m_mtn"][1], 0], color=SITE_FX, stroke_width=2.5, dash_length=0.12)
        span_s2 = Rectangle(width=0.36, height=abs(d["m_val"][1] - d["m_mtn"][1]),
                            stroke_width=0, fill_color=SITE_FX, fill_opacity=0.22).move_to(
            [P.x0 - 0.44, (d["m_val"][1] + d["m_mtn"][1]) / 2, 0])
        br_s2 = v_bracket(P.x0 - 0.62, d["m_mtn"][1], d["m_val"][1], color=SITE_FX, side=LEFT, tick=0.12, width=4.0)
        eq_s2 = M("Site: 30 − 10 = 20 cm", size=28, color=SITE_FX).move_to([2.65, -2.95, 0])
        self.at("30", lead=0.15, nth=0)
        self.play(
            Transform(p_t1, p_t2), Transform(p_b1, p_b2), Transform(span_s1, span_s2), Transform(br_s1, br_s2),
            swap(eq_s1, eq_s2, run_time=0.45),
            run_time=0.65,
        )

        # Twice as much tag (cleanly in open upper-right quadrant of plot)
        twice_tag = chip("Site difference: 2× larger", color=SITE_FX, size=24, pad=0.16, fill_opacity=0.22)
        twice_tag.move_to([4.15, 1.72, 0])
        self.at("twice as much", lead=0.15)
        self.play(FadeIn(twice_tag, shift=DOWN * 0.08), run_time=0.45)
        self.finish()


class S10GradControls(SpokenScene):
    """Badge hops to Graduate. Home controls vs dashed usual-height outlines; poor growth outcome."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        slope = make_slope()
        self.add(badge, tag, slope)

        self.at("what could fool", lead=0.1)
        hop_badge(self, badge, 3, run_time=0.6)

        # Usual home controls standing beside dashed usual-height outlines
        vh_base = np.array([-4.9, slope_profile_y(-4.9), 0])
        mh_base = np.array([4.9, slope_profile_y(4.9), 0])
        v_home = make_plant(1.95, VALLEY, base=vh_base, leaf_scale=1.05)
        m_home = make_plant(0.85, MOUNTAIN, base=mh_base, leaf_scale=0.92)

        dash_v = DashedVMobject(
            RoundedRectangle(corner_radius=0.1, width=0.95, height=2.12, stroke_color=NEUTRAL, stroke_width=2.5),
            num_dashes=18,
        ).move_to(vh_base + UP * 1.06)
        dash_m = DashedVMobject(
            RoundedRectangle(corner_radius=0.1, width=0.85, height=1.02, stroke_color=NEUTRAL, stroke_width=2.5),
            num_dashes=12,
        ).move_to(mh_base + UP * 0.51)
        usual_lbl_v = T("Usual growth here", size=24, color=NEUTRAL).next_to(dash_v, UP, buff=0.14)
        usual_lbl_m = T("Usual growth here", size=24, color=NEUTRAL).next_to(dash_m, UP, buff=0.14)

        self.at("replanted locals", lead=0.15)
        self.play(FadeIn(v_home), FadeIn(m_home), run_time=0.55)
        self.at("as usual for their site", lead=0.15)
        self.play(Create(dash_v), Create(dash_m), FadeIn(usual_lbl_v), FadeIn(usual_lbl_m), run_time=0.75)

        # Separate outcome panel: both home & transplanted groups grow poorly
        panel = RoundedRectangle(corner_radius=0.16, width=5.6, height=3.1,
                                 stroke_color=NEUTRAL, stroke_width=2.5, fill_color=BG, fill_opacity=0.94)
        panel.move_to([0.0, 0.55, 0])
        p_head = T("Poor growth here", size=28, color=TEXT, weight=BOLD).move_to([0.0, 1.72, 0])

        # Mini dashed usual outlines inside panel + shorter plants
        px_xs = [-1.85, -0.85, 0.85, 1.85]
        p_base_y = -0.52
        p_plants = VGroup(
            make_plant(0.62, VALLEY, base=(px_xs[0], p_base_y, 0), leaf_scale=0.68),    # valley home
            make_plant(0.45, MOUNTAIN, base=(px_xs[1], p_base_y, 0), leaf_scale=0.62),  # mountain away
            make_plant(0.45, VALLEY, base=(px_xs[2], p_base_y, 0), leaf_scale=0.62),    # valley away
            make_plant(0.38, MOUNTAIN, base=(px_xs[3], p_base_y, 0), leaf_scale=0.58),  # mountain home
        )
        p_dashes = VGroup(
            DashedVMobject(RoundedRectangle(corner_radius=0.06, width=0.62, height=1.50, stroke_color=NEUTRAL, stroke_width=2.0), num_dashes=14).move_to([px_xs[0], p_base_y + 0.75, 0]),
            DashedVMobject(RoundedRectangle(corner_radius=0.06, width=0.58, height=0.85, stroke_color=NEUTRAL, stroke_width=2.0), num_dashes=10).move_to([px_xs[3], p_base_y + 0.425, 0]),
        )
        p_sub_l = T("home", size=22, color=VALLEY).move_to([px_xs[0], -0.76, 0])
        p_sub_r = T("home", size=22, color=MOUNTAIN).move_to([px_xs[3], -0.76, 0])

        self.at("if they also grow poorly", lead=0.15)
        self.play(
            FadeOut(usual_lbl_v), FadeOut(usual_lbl_m),
            FadeIn(panel), FadeIn(p_head), FadeIn(p_dashes), FadeIn(p_sub_l), FadeIn(p_sub_r),
            run_time=0.55,
        )
        self.play(*[GrowFromPoint(pl, pl.base) for pl in p_plants], run_time=0.75)

        t_hand = chip("handling?", color=NEUTRAL, size=26, pad=0.16, fill_opacity=0.28).move_to([-1.45, -2.52, 0])
        t_year = chip("bad year?", color=NEUTRAL, size=26, pad=0.16, fill_opacity=0.28).move_to([1.45, -2.52, 0])
        self.at("handling", lead=0.15)
        self.play(FadeIn(t_hand, shift=UP * 0.08), run_time=0.4)
        self.at("bad year", lead=0.15)
        self.play(FadeIn(t_year, shift=UP * 0.08), run_time=0.4)
        self.finish()


class S11GradLimits(SpokenScene):
    """Maternal effects: stored-food reserves inside seeds, then Generation 2 in shared GREEN garden."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        garden = RoundedRectangle(corner_radius=0.12, width=8.6, height=0.72,
                                  stroke_color=SHARED, stroke_width=3.5,
                                  fill_color=SHARED, fill_opacity=0.28).move_to([0.0, -2.15, 0])
        g_lbl = T("shared garden", size=26, color=SHARED, weight=BOLD).next_to(garden, DOWN, buff=0.14)
        self.add(badge, tag, garden, g_lbl)

        # Gen 1 seeds with unequal internal stored-food reserve (AMBER larger)
        v_s1 = VGroup(*[make_seed(VALLEY, radius=0.22, reserve=0.88) for _ in range(2)]).arrange(RIGHT, buff=0.35).move_to([-2.0, -0.5, 0])
        m_s1 = VGroup(*[make_seed(MOUNTAIN, radius=0.22, reserve=0.40) for _ in range(2)]).arrange(RIGHT, buff=0.35).move_to([2.0, -0.5, 0])
        mat_lbl = T("maternal effects: stored food", size=28, color=GOLD, weight=BOLD).move_to([0.0, 0.85, 0])
        g1_lbl = T("Generation 1", size=26, color=NEUTRAL).move_to([0.0, 2.35, 0])

        self.at("seeds also carry", lead=0.15)
        self.play(FadeIn(v_s1), FadeIn(m_s1), FadeIn(g1_lbl), run_time=0.65)
        self.at("stored food", lead=0.15)
        self.play(FadeIn(mat_lbl, shift=DOWN * 0.08), run_time=0.55)

        # Grow Gen 1 (labeled Generation 1) until plants set seed, then sow equal-reserve Gen 2 seeds
        v_xs = [-2.2, -1.3]
        m_xs = [1.3, 2.2]
        v_g1 = VGroup(*[make_plant(1.55, VALLEY, base=(x, -1.79, 0), leaf_scale=0.92, seed_pods=True) for x in v_xs])
        m_g1 = VGroup(*[make_plant(1.05, MOUNTAIN, base=(x, -1.79, 0), leaf_scale=0.85, seed_pods=True) for x in m_xs])

        g2_lbl = T("Generation 2", size=28, color=TEXT, weight=BOLD).move_to([0.0, 2.35, 0])
        v_s2 = VGroup(*[make_seed(VALLEY, radius=0.20, reserve=0.62) for _ in range(2)]).arrange(RIGHT, buff=0.35).move_to([-1.75, -1.35, 0])
        m_s2 = VGroup(*[make_seed(MOUNTAIN, radius=0.20, reserve=0.62) for _ in range(2)]).arrange(RIGHT, buff=0.35).move_to([1.75, -1.35, 0])
        eq_lbl = T("equal reserves", size=24, color=TEXT).move_to([0.0, -0.25, 0])

        # Step 1: Grow Gen 1 plants (still labeled Generation 1) and set seed pods
        self.at("so grow", lead=0.1)
        self.play(
            FadeOut(v_s1), FadeOut(m_s1), FadeOut(mat_lbl),
            *[GrowFromPoint(p, p.base) for p in v_g1],
            *[GrowFromPoint(p, p.base) for p in m_g1],
            run_time=0.70,
        )

        # Step 2: New equal-reserve seeds from Gen 1 are sown as Generation 2
        self.at("second generation", lead=0.15)
        self.play(
            FadeOut(v_g1), FadeOut(m_g1),
            FadeIn(v_s2, shift=DOWN * 0.28),
            FadeIn(m_s2, shift=DOWN * 0.28),
            FadeIn(eq_lbl),
            swap(g1_lbl, g2_lbl, run_time=0.45),
            run_time=0.75,
        )

        # Outcome 1: Gap persists
        v_pers = VGroup(*[make_plant(2.0, VALLEY, base=(x, -1.79, 0), leaf_scale=1.0) for x in v_xs])
        m_pers = VGroup(*[make_plant(0.95, MOUNTAIN, base=(x, -1.79, 0), leaf_scale=0.9) for x in m_xs])
        lbl_pers = T("Gap persists", size=30, color=TEXT, weight=BOLD).move_to([0.0, 1.35, 0])

        self.at("gap that persists", lead=0.15)
        self.play(FadeOut(v_s2), FadeOut(m_s2), FadeOut(eq_lbl), run_time=0.18)
        self.play(
            *[GrowFromPoint(p, p.base) for p in v_pers],
            *[GrowFromPoint(p, p.base) for p in m_pers],
            FadeIn(lbl_pers),
            run_time=0.9,
        )

        # Wipe back to equal Gen 2 seeds for Outcome 2: Gap fades (matching s03_hs_common_garden)
        v_fade = VGroup(*[make_plant(1.5, VALLEY, base=(x, -1.79, 0), leaf_scale=0.95) for x in v_xs])
        m_fade = VGroup(*[make_plant(1.5, MOUNTAIN, base=(x, -1.79, 0), leaf_scale=0.95) for x in m_xs])
        wipe_lbl = T("other possible outcome", size=24, color=GOLD, weight=BOLD).move_to([0.0, 1.35, 0])
        lbl_fade = T("Gap fades", size=30, color=TEXT, weight=BOLD).move_to([0.0, 1.35, 0])
        v_s2_alt = VGroup(*[make_seed(VALLEY, radius=0.20, reserve=0.62) for _ in range(2)]).arrange(RIGHT, buff=0.35).move_to([-1.75, -1.35, 0])
        m_s2_alt = VGroup(*[make_seed(MOUNTAIN, radius=0.20, reserve=0.62) for _ in range(2)]).arrange(RIGHT, buff=0.35).move_to([1.75, -1.35, 0])

        self.at("one that fades", lead=0.2)
        self.play(
            FadeOut(v_pers), FadeOut(m_pers),
            swap(lbl_pers, wipe_lbl, run_time=0.4),
            FadeIn(v_s2_alt), FadeIn(m_s2_alt),
            run_time=0.55,
        )
        self.wait(0.25)
        self.play(FadeOut(v_s2_alt), FadeOut(m_s2_alt), run_time=0.15)
        self.play(
            *[GrowFromPoint(p, p.base) for p in v_fade],
            *[GrowFromPoint(p, p.base) for p in m_fade],
            swap(wipe_lbl, lbl_fade, run_time=0.45),
            run_time=0.85,
        )
        self.finish()


class S11bGradSites(SpokenScene):
    """Natural sites differ in temperature, rain, and soil all at once."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        slope = make_slope()
        self.add(badge, tag, slope)

        # Valley icons: warm therm, large raindrop, dark soil square
        v_therm = make_thermometer(height=1.05, level=0.88, color=THERM_WARM)
        v_rain = make_raindrop(height=0.72, color=RAIN_COL)
        v_soil = Square(side_length=0.56, stroke_color=NEUTRAL, stroke_width=2.2, fill_color=SOIL_DARK, fill_opacity=1.0)
        v_row = VGroup(v_therm, v_rain, v_soil).arrange(RIGHT, buff=0.55).move_to([-4.0, -0.55, 0])
        v_title = T("Valley", size=26, color=VALLEY, weight=BOLD).next_to(v_row, DOWN, buff=0.28)

        # Ridge icons: cold therm, small raindrop, pale soil square
        m_therm = make_thermometer(height=1.05, level=0.24, color=THERM_COLD)
        m_rain = make_raindrop(height=0.38, color=RAIN_COL)
        m_soil = Square(side_length=0.56, stroke_color=NEUTRAL, stroke_width=2.2, fill_color=SOIL_PALE, fill_opacity=1.0)
        m_row = VGroup(m_therm, m_rain, m_soil).arrange(RIGHT, buff=0.55).move_to([4.0, 1.35, 0])
        m_title = T("Mountain", size=26, color=MOUNTAIN, weight=BOLD).next_to(m_row, DOWN, buff=0.28)

        self.play(FadeIn(v_title), FadeIn(m_title), run_time=0.4)

        self.at("temperature", lead=0.15)
        self.play(FadeIn(v_therm, shift=UP * 0.1), FadeIn(m_therm, shift=UP * 0.1), run_time=0.45)

        self.at("rain", lead=0.15)
        self.play(FadeIn(v_rain, shift=UP * 0.1), FadeIn(m_rain, shift=UP * 0.1), run_time=0.4)

        self.at("soil", lead=0.15)
        self.play(FadeIn(v_soil, shift=UP * 0.1), FadeIn(m_soil, shift=UP * 0.1), run_time=0.4)

        # Bracket each set together
        vb = h_bracket(v_row.get_left()[0], v_row.get_right()[0], v_row.get_top()[1] + 0.18, color=NEUTRAL)
        mb = h_bracket(m_row.get_left()[0], m_row.get_right()[0], m_row.get_top()[1] + 0.18, color=NEUTRAL)
        tog_lbl = T("Several factors change together", size=30, color=TEXT, weight=BOLD).move_to([0.0, 2.72, 0])

        self.at("at once", lead=0.12)
        self.play(
            v_row.animate.shift(UP * 0.08),
            m_row.animate.shift(UP * 0.08),
            Create(vb), Create(mb), FadeIn(tog_lbl),
            run_time=0.55,
        )

        q_chip = chip("?", color=GOLD, size=34, pad=0.18).move_to([0.0, 1.55, 0])
        self.at("single out one cause", lead=0.15)
        self.play(FadeIn(q_chip), run_time=0.35)
        self.play(q_chip.animate.scale(1.16), run_time=0.35, rate_func=there_and_back)
        self.finish()


class S12GradEnabled(SpokenScene):
    """Three small labeled objects: range limits, evolution across generations, cross-fostering."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        compact = make_compact_slope(pos=(-4.85, -0.55, 0), scale=0.28)
        dim_slope(compact.slope, fill_alpha=0.35, edge_alpha=0.45)
        compact.plants.set_opacity(0.65)
        self.add(badge, tag, compact)

        # 1. Range limits map with dashed boundary
        map_box = RoundedRectangle(corner_radius=0.12, width=2.2, height=1.55,
                                   stroke_color=NEUTRAL, stroke_width=2.5, fill_color=SLOPE_FILL, fill_opacity=0.35)
        range_blob = Ellipse(width=1.45, height=0.82, color=SHARED, stroke_width=0, fill_color=SHARED, fill_opacity=0.45).move_to(map_box.get_center() + LEFT * 0.12)
        boundary = DashedLine(map_box.get_top() + RIGHT * 0.35 + DOWN * 0.15,
                              map_box.get_bottom() + RIGHT * 0.35 + UP * 0.15,
                              color=GOLD, stroke_width=3.2, dash_length=0.12)
        lbl_1 = T("Range limits", size=26, color=TEXT, weight=BOLD).next_to(map_box, DOWN, buff=0.28)
        g1 = VGroup(map_box, range_blob, boundary, lbl_1).move_to([-1.25, 0.0, 0])

        # 2. Branching stream icon + earlier->later tick bar
        st_main = Line([0, -0.4, 0], [0, 0.25, 0], color=MOUNTAIN, stroke_width=4.5)
        st_l = Line([0, 0.25, 0], [-0.55, 0.85, 0], color=VALLEY, stroke_width=4)
        st_r = Line([0, 0.25, 0], [0.55, 0.85, 0], color=MOUNTAIN, stroke_width=4)
        t_bar = Arrow([-0.75, -0.68, 0], [0.75, -0.68, 0], color=NEUTRAL, stroke_width=2.8, tip_length=0.16, buff=0)
        lbl_2 = T("Evolution across\ngenerations", size=24, color=TEXT, weight=BOLD, line_spacing=0.95).move_to([0, -1.35, 0])
        g2 = VGroup(st_main, st_l, st_r, t_bar, lbl_2).move_to([1.65, -0.15, 0])

        # 3. Cross-fostering: two empty nest bowls with swapped egg arrows
        n_l = Arc(radius=0.45, start_angle=PI, angle=PI, color=NEUTRAL, stroke_width=4).move_to([-0.8, 0.0, 0])
        n_r = Arc(radius=0.45, start_angle=PI, angle=PI, color=NEUTRAL, stroke_width=4).move_to([0.8, 0.0, 0])
        e_l = Ellipse(width=0.22, height=0.30, color=VALLEY, fill_color=VALLEY, fill_opacity=0.9, stroke_width=1.5).move_to(n_l.get_center() + UP * 0.14)
        e_r = Ellipse(width=0.22, height=0.30, color=MOUNTAIN, fill_color=MOUNTAIN, fill_opacity=0.9, stroke_width=1.5).move_to(n_r.get_center() + UP * 0.14)
        a_lr = CurvedArrow(e_l.get_top() + UP * 0.06, e_r.get_top() + UP * 0.06, angle=-0.55, color=VALLEY, stroke_width=3, tip_length=0.16)
        a_rl = CurvedArrow(e_r.get_bottom() + DOWN * 0.32, e_l.get_bottom() + DOWN * 0.32, angle=-0.55, color=MOUNTAIN, stroke_width=3, tip_length=0.16)
        lbl_3 = T("Cross-fostering", size=26, color=TEXT, weight=BOLD).move_to([0.0, -1.15, 0])
        g3 = VGroup(n_l, n_r, e_l, e_r, a_lr, a_rl, lbl_3).move_to([4.55, -0.05, 0])

        self.at("ranges", lead=0.15)
        self.play(FadeIn(g1, shift=UP * 0.12), run_time=0.55)

        self.at("evolution", lead=0.15)
        self.play(FadeIn(g2, shift=UP * 0.12), run_time=0.55)

        self.at("untangle", lead=0.15)
        self.play(FadeIn(g3, shift=UP * 0.12), run_time=0.50)

        self.wait(max(0.2, self.narration_s - self.elapsed() - 0.40))
        self.play(FadeOut(g1), FadeOut(g2), FadeOut(g3), run_time=0.35)
        self.finish()


class S13Close(SpokenScene):
    """Corner badge grows into the full HopLadder (here=Graduate) beside the slope."""

    def construct(self):
        badge = level_badge(3)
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
            text_w=5.6,
            hex_h=0.72,
            level_size=24,
            title_size=28,
            note_size=22,
        )

        # Compact slope carried at right
        slope_r = make_slope()
        vp = VGroup(*[make_plant(1.9, VALLEY, base=(x, slope_profile_y(x), 0), leaf_scale=1.05)
                      for x in (-4.8, -4.0, -3.2)])
        mp = VGroup(*[make_plant(0.72, MOUNTAIN, base=(x, slope_profile_y(x), 0), leaf_scale=0.92)
                      for x in (3.2, 4.0, 4.8)])
        world_r = VGroup(slope_r, vp, mp).scale(0.36).move_to([4.05, -0.55, 0])

        self.add(badge, world_r)
        self.play(ReplacementTransform(badge, lad), run_time=0.55)

        self.at("grow", lead=0.05)
        self.play(FadeIn(lad.fill(0, "Share or swap ovens"), shift=RIGHT * 0.12), run_time=0.45)

        self.at("together", lead=0.1)
        self.play(FadeIn(lad.fill(1, "Share plots or swap sites"), shift=RIGHT * 0.12), run_time=0.45)

        self.at("their", lead=0.1)
        self.play(FadeIn(lad.fill(2, "Compare origin and site effects"), shift=RIGHT * 0.12), run_time=0.45)

        self.at("and", lead=0.1)
        self.play(FadeIn(lad.fill(3, "Check controls and maternal effects"), shift=RIGHT * 0.12), run_time=0.5)
        self.finish()


class S14End(EndCard):
    LINE = "Grow groups together or swap their homes,\nand you can begin telling genes from surroundings."
