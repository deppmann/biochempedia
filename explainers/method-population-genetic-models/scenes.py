# =============================================================================
# COLOUR MAP (one colour per concept for the whole film; no coral/green)
#   AMBER          = "#F58220"   allele A (warm orange-amber, distinct from GOLD)
#   TEAL           = "#3FB8C0"   allele a (from bp_style)
#   WHITE          = "#FFFFFF"   frequency summaries (dashed = predicted, solid = measured)
#   OFFSPRING_GRAY = "#9AA5B1"   offspring counts & neutral arrows
#   GOLD           = "#D4A843"   ONLY for level badge active rung, Hex, and level name
#   TEXT           = bp_style.TEXT  general labels and axes
#   NO CORAL/RED OR GREEN ANYWHERE.
#
# ONE WORLD CARRIED ACROSS THE FILM
#   A schematic population of AMBER (A) and TEAL (a) beads paired with a
#   frequency plot (y from 0 / none to 1 / all). The allele bar, Hardy-Weinberg
#   square, Wright-Fisher replicates, and opening rising AMBER trace carry from
#   scene to scene in matching colours and positions.
#
# PER-SCENE CHANGE & COMPUTATION
#   s00_g7_hook        Seeded pool of 40 beads updates across 12 generations as
#                      AMBER rises; computed AMBER trace climbs vertical track;
#                      '?' chip pops on "or was it luck".
#   s01_title          Standard TitleCard (silent).
#   s02_g7_jar         60-bead 50/50 jar; wide scoop (30 beads, seeded draw) and
#                      two tiny scoops (6 beads each, seeded draws) fill jars;
#                      share bars computed from the exact beads drawn.
#   s03_hs_alleles     Hex hops 0->1; jar opens into allele bar (p=0.6, q=0.4);
#                      labels 'allele', 'p', 'q', 'allele frequency', 'p+q=1',
#                      and assumptions tag appear on cue.
#   s04_hs_square      Allele bar copies to top/left edges of HW square; four
#                      area-proportional tiles fill (p², q², pq, qp -> 2pq).
#   s05_hs_recount     'aa' dims; white algebra builds step by step; AMBER area
#                      (AA + halves of Aa, aA) slides into one width-p strip
#                      matching the reappearing allele bar above.
#   s06_hs_drift       Square shrinks to 6 diploid pairs (6A, 6a); random gamete
#                      flashes drop down; unequal parents form next generation;
#                      computed Wright-Fisher TEAL trace drops to 'none'.
#   s07_hs_uses        Central A/a bar feeds 3 object icons popping in one per
#                      clause (pedigree card, map pin, seed packet), then clears.
#   s08_col_replicates Hex hops 1->2; 6 identical pools become 6 computed WF
#                      AMBER traces; dashed 'chance prediction' (0.5) & live
#                      solid 'measured average'; brief selection inset.
#   s09_col_predict    4 computed WF-bridge paths from 0.5 land at 0.8, 0.2,
#                      0.6, 0.4 on cue; question card appears.
#   s10_pause          PredictPause holding s09's exact plot, dots, and question.
#   s11_col_answer     Arithmetic builds (sum=2, 2/4=0.5); solid white dot at
#                      0.5; dashed neutral null line; computed ±1 SD binomial
#                      drift envelope widens; 'not proof' tag appears.
#   s12_grad_controls  Hex hops 2->3; corner rising trace stays; Beat 1: GRAY
#                      surviving-offspring bars diverge then level; Beat 2:
#                      resident + dashed 'migrants' pools mix, bar shifts.
#   s13_grad_ne        Corner trace stays; left 10-pair head-count pool with
#                      skewed GRAY arrows & wide WF traces; right smaller ideal
#                      4-pair pool with equal arrows & matching WF spread.
#   s14_grad_hw        Corner trace stays; small HW square; dashed predicted vs
#                      solid measured bars shift uniquely for each of 3 causes.
#   s15_grad_enabled   Corner trace stays; dashed neutral-null icon feeds 3
#                      object icons (genetic rescue, stem-cell renewal, genome
#                      scans for selection), then clears.
#   s16_close          Corner badge grows into full HopLadder (here=3) beside
#                      opening rising AMBER trace; rungs fill on cue.
#   s17_end            Standard EndCard with script.json endLine word for word.
# =============================================================================
from bp_parts import *
from bp_ladder import HopLadder

# -----------------------------------------------------------------------------
# Palette & shared constants
# -----------------------------------------------------------------------------
AMBER = "#F58220"          # allele A (distinct from GOLD #D4A843)
OFFSPRING_GRAY = "#9AA5B1" # neutral gray for offspring counts & arrows
BADGE_LEVELS = ["Grade 7", "High school", "College", "Graduate"]
P_HW = 0.60                # schematic allele A frequency for HW square (p != q)
Q_HW = 1.0 - P_HW


# -----------------------------------------------------------------------------
# Deterministic population-genetic computations
# -----------------------------------------------------------------------------
def hook_trace():
    """Computed 13-point (gen 0..12) rising AMBER frequency path (fixed seed)."""
    rng = np.random.default_rng(7)
    n2 = 30
    for _ in range(50):
        k = 8  # start ~0.27
        vals = [k / n2]
        for _ in range(12):
            # Mild upward bias illustrating an allele growing common (drift or selection?)
            p_eff = min(0.98, vals[-1] * 1.24 / (vals[-1] * 1.24 + (1.0 - vals[-1])))
            k = int(rng.binomial(n2, p_eff))
            vals.append(k / n2)
        if vals[-1] >= 0.78 and vals[6] > vals[0] + 0.12:
            return np.array(vals, dtype=float)
    return np.linspace(0.27, 0.83, 13)


def wf_traces(n_rep=6, n_gens=20, two_n=24, p0=0.5, sel=0.0, seed=7):
    """Exact Wright-Fisher binomial simulation. Returns shape (n_rep, n_gens + 1)."""
    rng = np.random.default_rng(seed)
    out = np.zeros((n_rep, n_gens + 1), dtype=float)
    out[:, 0] = p0
    for g in range(1, n_gens + 1):
        p = out[:, g - 1]
        if sel != 0.0:
            w_p = p * (1.0 + sel)
            p = np.clip(w_p / (w_p + (1.0 - p)), 0.0, 1.0)
        out[:, g] = rng.binomial(two_n, p) / two_n
    return out


def wf_vanish_trace(n_gens=12, two_n=12, p0=0.5):
    """Find a deterministic Wright-Fisher path where TEAL frequency hits 0 ('none')."""
    for seed in range(1, 200):
        tr = wf_traces(n_rep=1, n_gens=n_gens, two_n=two_n, p0=p0, seed=seed)[0]
        if tr[-1] == 0.0 and tr[1] > 0.0 and tr[n_gens // 2] > 0.0 and tr[n_gens - 2] > 0.0:
            return tr
    return np.linspace(p0, 0.0, n_gens + 1)


def bridge_path(start, end, n_gens=12, seed=42, spread=0.08):
    """Seeded random walk constrained to start at `start` and end at `end` in [0, 1]."""
    rng = np.random.default_rng(seed)
    steps = rng.normal(0.0, spread, size=n_gens)
    walk = np.concatenate([[0.0], np.cumsum(steps)])
    t = np.linspace(0.0, 1.0, n_gens + 1)
    path = start + t * (end - start) + (walk - t * walk[-1])
    path = np.clip(path, 0.04, 0.96)
    path[0] = start
    path[-1] = end
    return path


def predict_paths():
    """The four illustrative AMBER paths for s09, s10, s11."""
    specs = [(0.8, 101), (0.2, 202), (0.6, 303), (0.4, 404)]
    return [(end, bridge_path(0.5, end, n_gens=12, seed=sd, spread=0.065)) for end, sd in specs]


def wf_sd_band(p0=0.5, two_n=16, n_gens=12):
    """Computed theoretical Wright-Fisher ±1 SD envelope around p0."""
    ts = np.arange(n_gens + 1, dtype=float)
    var = p0 * (1.0 - p0) * (1.0 - (1.0 - 1.0 / two_n) ** ts)
    return np.sqrt(var)


# -----------------------------------------------------------------------------
# Level badge helper (TASK.md: inside x -6.3..-3.6, y 1.7..3.5, GOLD name 32pt)
# -----------------------------------------------------------------------------
def level_badge(level_index):
    """Mini hop ladder at top-left: 4 rungs, current rung in GOLD, Hex standing on it."""
    x_mid = -6.02
    half = 0.20
    y_bot = 1.98
    spacing = 0.30
    y_top = y_bot + 3 * spacing
    rung_y = lambda i: y_bot + i * spacing

    rails = VGroup(
        Line([x_mid - half, y_bot - 0.16, 0], [x_mid - half, y_top + 0.42, 0], color=TEXT, stroke_width=3.2),
        Line([x_mid + half, y_bot - 0.16, 0], [x_mid + half, y_top + 0.42, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x_mid - half, rung_y(i), 0], [x_mid + half, rung_y(i), 0], color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold_bar = Line([x_mid - half * 0.85, rung_y(level_index), 0],
                    [x_mid + half * 0.85, rung_y(level_index), 0],
                    color=GOLD, stroke_width=5.0)
    gold_bar.layout_ok = True

    hx = hex_mascot(0.36)
    hx.move_to([x_mid, rung_y(level_index) + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(BADGE_LEVELS[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x_mid + half + 0.18, (y_bot + y_top) / 2 + 0.05, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_bar, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_bar
    g.hex = hx
    g.label = label
    g.rung_y = rung_y
    g.x_mid = x_mid
    g.half = half
    return g


def hop_badge(scene, badge, to_index, run_time=0.6):
    """Hop Hex up one rung, move the gold bar, swap the level name, subtle pulse."""
    target_y = badge.rung_y(to_index)
    target_hex = np.array([badge.x_mid, target_y + badge.hex.height / 2 + 0.03, 0.0])
    new_lab = T(BADGE_LEVELS[to_index], size=32, color=GOLD, weight=BOLD)
    new_lab.move_to(badge.label.get_left(), aligned_edge=LEFT)

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to([badge.x_mid, target_y, 0]),
        swap(badge.label, new_lab, run_time=run_time),
        run_time=run_time,
    )
    badge.label = new_lab
    badge.submobjects[4] = new_lab
    scene.play(
        badge.animate.scale(1.12, about_point=badge.get_left()),
        rate_func=there_and_back,
        run_time=0.22,
    )


# -----------------------------------------------------------------------------
# Shared visual builders
# -----------------------------------------------------------------------------
def bead_grid(n_amber, n_total, cols=8, radius=0.14, buff=0.08, seed=7, center=ORIGIN):
    """Return a VGroup of shuffled AMBER and TEAL beads (fixed seed)."""
    rng = np.random.default_rng(seed)
    colors = [AMBER] * n_amber + [TEAL] * (n_total - n_amber)
    rng.shuffle(colors)
    beads = VGroup(*[
        Dot(radius=radius, color=c, stroke_color=BG, stroke_width=1.2)
        for c in colors
    ])
    rows = int(np.ceil(n_total / cols))
    beads.arrange_in_grid(rows=rows, cols=cols, buff=buff).move_to(center)
    return beads


def jar_outline(width, height, center=ORIGIN):
    """Simple open-topped glass jar outline with rim."""
    cx, cy = center[0], center[1]
    hw, hh = width / 2.0, height / 2.0
    body = VMobject(stroke_color=TEXT, stroke_width=3.2, fill_color=BG, fill_opacity=0.25)
    body.set_points_as_corners([
        [cx - hw, cy + hh, 0],
        [cx - hw, cy - hh + 0.18, 0],
        [cx - hw + 0.16, cy - hh, 0],
        [cx + hw - 0.16, cy - hh, 0],
        [cx + hw, cy - hh + 0.18, 0],
        [cx + hw, cy + hh, 0],
    ])
    rim = Line([cx - hw - 0.1, cy + hh, 0], [cx + hw + 0.1, cy + hh, 0], color=TEXT, stroke_width=4.0)
    return VGroup(body, rim)


def share_bar(frac_amber, width=2.4, height=0.34, center=ORIGIN, show_mid=True):
    """Horizontal share bar whose AMBER segment width exactly equals frac_amber * width."""
    bg = Rectangle(width=width, height=height, stroke_color=TEXT, stroke_width=2.0, fill_opacity=0.0).move_to(center)
    w_a = max(0.02, width * frac_amber)
    w_t = max(0.02, width * (1.0 - frac_amber))
    seg_a = Rectangle(width=w_a, height=height, stroke_width=0, fill_color=AMBER, fill_opacity=0.95)
    seg_t = Rectangle(width=w_t, height=height, stroke_width=0, fill_color=TEAL, fill_opacity=0.95)
    seg_a.move_to([bg.get_left()[0] + w_a / 2, center[1], 0])
    seg_t.move_to([bg.get_right()[0] - w_t / 2, center[1], 0])
    g = VGroup(seg_a, seg_t, bg)
    if show_mid:
        mid = DashedLine([center[0], center[1] - height * 0.72, 0],
                         [center[0], center[1] + height * 0.72, 0],
                         color=WHITE, stroke_width=2.5, dash_length=0.08)
        g.add(mid)
    return g


def hw_square(side=3.6, center=ORIGIN, p=P_HW):
    """Build the area-proportional Hardy-Weinberg square with striped Aa/aA tiles."""
    q = 1.0 - p
    cx, cy = center[0], center[1]
    x0, y0 = cx - side / 2, cy - side / 2
    wp, wq = side * p, side * q

    # AA (top-left): p x p
    aa_big = Rectangle(width=wp, height=wp, fill_color=AMBER, fill_opacity=0.88,
                       stroke_color=TEXT, stroke_width=2.5)
    aa_big.move_to([x0 + wp / 2, y0 + wq + wp / 2, 0])

    # aa (bottom-right): q x q
    aa_sml = Rectangle(width=wq, height=wq, fill_color=TEAL, fill_opacity=0.88,
                       stroke_color=TEXT, stroke_width=2.5)
    aa_sml.move_to([x0 + wp + wq / 2, y0 + wq / 2, 0])

    def striped_tile(w, h, pos):
        """Alternating AMBER and TEAL diagonal/vertical stripes inside a tile."""
        n_stripes = 6
        sw = w / n_stripes
        strips = VGroup()
        for i in range(n_stripes):
            c = AMBER if i % 2 == 0 else TEAL
            r = Rectangle(width=sw, height=h, stroke_width=0, fill_color=c, fill_opacity=0.86)
            r.move_to([pos[0] - w / 2 + (i + 0.5) * sw, pos[1], 0])
            strips.add(r)
        border = Rectangle(width=w, height=h, stroke_color=TEXT, stroke_width=2.5, fill_opacity=0.0).move_to(pos)
        return VGroup(strips, border)

    # Aa (top-right): width q, height p
    het_tr = striped_tile(wq, wp, [x0 + wp + wq / 2, y0 + wq + wp / 2, 0])
    # aA (bottom-left): width p, height q
    het_bl = striped_tile(wp, wq, [x0 + wp / 2, y0 + wq / 2, 0])

    # Top bar (sperm) and Left bar (eggs)
    bar_t = 0.38 if side >= 3.0 else 0.34
    gap = 0.14
    top_a = Rectangle(width=wp, height=bar_t, fill_color=AMBER, fill_opacity=0.95, stroke_color=TEXT, stroke_width=2)
    top_a.move_to([x0 + wp / 2, y0 + side + gap + bar_t / 2, 0])
    top_q = Rectangle(width=wq, height=bar_t, fill_color=TEAL, fill_opacity=0.95, stroke_color=TEXT, stroke_width=2)
    top_q.move_to([x0 + wp + wq / 2, y0 + side + gap + bar_t / 2, 0])

    left_a = Rectangle(width=bar_t, height=wp, fill_color=AMBER, fill_opacity=0.95, stroke_color=TEXT, stroke_width=2)
    left_a.move_to([x0 - gap - bar_t / 2, y0 + wq + wp / 2, 0])
    left_q = Rectangle(width=bar_t, height=wq, fill_color=TEAL, fill_opacity=0.95, stroke_color=TEXT, stroke_width=2)
    left_q.move_to([x0 - gap - bar_t / 2, y0 + wq / 2, 0])

    lbl_sz = 24 if side >= 3.0 else 22
    top_labels = VGroup(
        T("A", lbl_sz, BG, weight=BOLD).move_to(top_a),
        T("a", lbl_sz, BG, weight=BOLD).move_to(top_q),
    )
    left_labels = VGroup(
        T("A", lbl_sz, BG, weight=BOLD).move_to(left_a),
        T("a", lbl_sz, BG, weight=BOLD).move_to(left_q),
    )

    g = VGroup()
    g.aa_big = aa_big
    g.aa_sml = aa_sml
    g.het_tr = het_tr
    g.het_bl = het_bl
    g.top_bar = VGroup(top_a, top_q, top_labels)
    g.left_bar = VGroup(left_a, left_q, left_labels)
    g.top_a, g.top_q = top_a, top_q
    g.left_a, g.left_q = left_a, left_q
    g.x0, g.y0, g.side, g.wp, g.wq = x0, y0, side, wp, wq
    return g


def grad_corner_trace():
    """Small copy of the opening rising AMBER trace under the Graduate badge."""
    vals = hook_trace()
    box = RoundedRectangle(corner_radius=0.1, width=2.05, height=1.08,
                           stroke_color=OFFSPRING_GRAY, stroke_width=1.8,
                           fill_color=BG, fill_opacity=0.85)
    box.move_to([-5.25, 0.90, 0])
    xs = np.linspace(box.get_left()[0] + 0.16, box.get_right()[0] - 0.16, len(vals))
    ys = box.get_bottom()[1] + 0.15 + vals * (box.height - 0.30)
    line = VMobject(stroke_color=AMBER, stroke_width=3.2)
    line.set_points_as_corners([[x, y, 0] for x, y in zip(xs, ys)])
    dot = Dot([xs[-1], ys[-1], 0], radius=0.06, color=AMBER)
    tag = T("drift or selection?", size=22, color=TEXT).next_to(box, DOWN, buff=0.09)
    tag.move_to([box.get_center()[0], tag.get_center()[1], 0])
    g = VGroup(box, line, dot, tag)
    return g


def allele_bar(p=P_HW, width=8.4, height=0.72, center=ORIGIN):
    """Full-width horizontal bar split into AMBER (A) and TEAL (a) segments."""
    w_a = width * p
    w_t = width * (1.0 - p)
    seg_a = Rectangle(width=w_a, height=height, stroke_width=0, fill_color=AMBER, fill_opacity=0.92)
    seg_t = Rectangle(width=w_t, height=height, stroke_width=0, fill_color=TEAL, fill_opacity=0.92)
    frame = Rectangle(width=width, height=height, stroke_color=TEXT, stroke_width=2.8, fill_opacity=0.0).move_to(center)
    seg_a.move_to([frame.get_left()[0] + w_a / 2, center[1], 0])
    seg_t.move_to([frame.get_right()[0] - w_t / 2, center[1], 0])
    g = VGroup(seg_a, seg_t, frame)
    g.seg_a, g.seg_t, g.frame = seg_a, seg_t, frame
    return g


def diploid_pair(c1, c2, radius=0.14, gap=0.05):
    """Two touching beads representing a diploid genotype pair."""
    d1 = Dot(radius=radius, color=c1, stroke_color=BG, stroke_width=1.2)
    d2 = Dot(radius=radius, color=c2, stroke_color=BG, stroke_width=1.2)
    g = VGroup(d1, d2).arrange(RIGHT, buff=gap)
    return g


def predict_plot_group():
    """Exact shared Plot + 4 computed bridge paths for s09, s10, s11."""
    P = Plot(box=(-3.7, 1.85, -2.0, 1.55), xr=(0, 12), yr=(0, 1),
             xticks=[0, 4, 8, 12],
             yticks=[(0, "0"), (0.5, "0.5"), (1, "1")],
             xlabel="generation", ylabel="frequency of A")
    paths = predict_paths()
    curves = VGroup()
    dots = VGroup()
    labels = VGroup()
    for end, vals in paths:
        pts = [P.pt(g, v) for g, v in enumerate(vals)]
        c = VMobject(stroke_color=AMBER, stroke_width=4.8)
        c.set_points_as_corners(pts)
        curves.add(c)
        d = Dot(P.pt(12, end), radius=0.11, color=AMBER, stroke_color=TEXT, stroke_width=1.8)
        dots.add(d)
        lb = M(f"{end:.1f}", size=26, color=TEXT).next_to(d, RIGHT, buff=0.18)
        labels.add(lb)
    return P, paths, curves, dots, labels


# =============================================================================
# S00: Hook (Grade 7, NO level badge per TASK.md)
# =============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        vals = hook_trace()
        n_beads = 40
        rng = np.random.default_rng(19)

        # Left: bead pool inside a circular boundary
        pool_center = np.array([-3.0, 0.25, 0.0])
        pool_frame = RoundedRectangle(corner_radius=0.32, width=4.6, height=4.6,
                                      stroke_color=TEXT, stroke_width=3.0,
                                      fill_color=BG, fill_opacity=0.25).move_to(pool_center)
        n_start = int(round(vals[0] * n_beads))
        beads = bead_grid(n_start, n_beads, cols=8, radius=0.20, buff=0.14, seed=7, center=pool_center)
        pool_tag = T("population (A and a)", size=28, color=TEXT).next_to(pool_frame, UP, buff=0.22)

        # Right: vertical frequency track / plot
        P = Plot(box=(0.4, 5.4, -2.0, 2.4), xr=(0, 12), yr=(0, 1),
                 xticks=[0, 4, 8, 12],
                 yticks=[(0, "none"), (1, "all")],
                 xlabel="generation", ylabel="AMBER share")
        tag_sch = scope_tag("schematic")

        gen = ValueTracker(0.0)
        # Live rising curve computed from vals
        def mk_curve():
            g_now = gen.get_value()
            idx_max = int(np.floor(g_now))
            pts = [P.pt(i, vals[i]) for i in range(idx_max + 1)]
            if idx_max < len(vals) - 1:
                frac = g_now - idx_max
                v_interp = vals[idx_max] + frac * (vals[idx_max + 1] - vals[idx_max])
                pts.append(P.pt(g_now, v_interp))
            m = VMobject(stroke_color=AMBER, stroke_width=6.0)
            if len(pts) >= 2:
                m.set_points_as_corners(pts)
            return m

        def mk_dot():
            g_now = gen.get_value()
            idx_lo = min(int(np.floor(g_now)), len(vals) - 1)
            idx_hi = min(idx_lo + 1, len(vals) - 1)
            frac = g_now - idx_lo
            v_now = vals[idx_lo] + frac * (vals[idx_hi] - vals[idx_lo])
            return Dot(P.pt(g_now, v_now), radius=0.13, color=AMBER, stroke_color=TEXT, stroke_width=2.0)

        # Precompute bead colour state for each generation
        state_order = rng.permutation(n_beads)
        gen_colors = []
        for g in range(len(vals)):
            n_a = int(round(vals[g] * n_beads))
            c_arr = [TEAL] * n_beads
            for j in range(n_a):
                c_arr[state_order[j]] = AMBER
            gen_colors.append(c_arr)

        def sync_beads(mob):
            gi = int(np.clip(round(gen.get_value()), 0, len(vals) - 1))
            cols = gen_colors[gi]
            for b, c in zip(mob, cols):
                b.set_fill(c, opacity=1.0)

        beads.add_updater(sync_beads)
        live = always_redraw(mk_curve)
        dot = always_redraw(mk_dot)

        self.add(pool_frame, beads, pool_tag, P, tag_sch, live, dot)

        # Animate AMBER growing common across generations
        self.play(gen.animate.set_value(12.0), run_time=3.9, rate_func=linear)

        # Question chip on "or was it luck"
        self.at("or was it luck", lead=0.25)
        q_chip = boxed_label("?  Advantage or luck?", color=WHITE, size=28, fill_opacity=0.22)
        q_chip.move_to([3.0, -0.75, 0])
        self.play(FadeIn(q_chip, scale=0.9), run_time=0.55)
        self.finish()


# =============================================================================
# S01: Title Card (silent)
# =============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Hardy-Weinberg and Genetic Drift"


# =============================================================================
# S02: Grade 7 — Scooping beads from a half-amber jar
# =============================================================================
class S02G7Jar(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag_sch = scope_tag("schematic")

        # Main central jar: 60 beads, exact 30 AMBER / 30 TEAL
        center_pos = np.array([0.0, 0.35, 0.0])
        big_jar = jar_outline(3.3, 3.0, center=center_pos)
        jar_beads = bead_grid(30, 60, cols=10, radius=0.125, buff=0.075, seed=3,
                              center=center_pos + DOWN * 0.32)
        jar_tag = T("half amber", size=28, color=TEXT).next_to(big_jar, DOWN, buff=0.22)

        # Left jar: big scoop (30 beads, seeded draw -> close to 50%)
        left_pos = np.array([-4.1, -0.55, 0.0])
        left_jar = jar_outline(2.6, 2.2, center=left_pos)
        rng_big = np.random.default_rng(14)
        big_draw = rng_big.choice([1] * 30 + [0] * 30, size=30, replace=False)
        n_a_big = int(big_draw.sum())  # 16/30 = 0.533 (just off halfway!)
        left_beads = bead_grid(n_a_big, 30, cols=6, radius=0.125, buff=0.07, seed=14,
                               center=left_pos + DOWN * 0.25)
        left_bar = share_bar(n_a_big / 30.0, width=2.4, height=0.34,
                             center=left_pos + DOWN * 1.55, show_mid=True)
        left_lab = T("big scoop", size=28, color=TEXT).next_to(left_bar, DOWN, buff=0.18)

        # Right jars: two tiny scoops (6 beads each, leaning opposite ways)
        r1_pos = np.array([3.3, -0.85, 0.0])
        r2_pos = np.array([5.3, -0.85, 0.0])
        r1_jar = jar_outline(1.5, 1.5, center=r1_pos)
        r2_jar = jar_outline(1.5, 1.5, center=r2_pos)
        # Seeded hypergeometric draws from 30A/30T that demonstrate leaning either way
        r1_beads = bead_grid(5, 6, cols=3, radius=0.14, buff=0.08, seed=21,
                             center=r1_pos + DOWN * 0.18)
        r2_beads = bead_grid(1, 6, cols=3, radius=0.14, buff=0.08, seed=22,
                             center=r2_pos + DOWN * 0.18)
        r1_bar = share_bar(5.0 / 6.0, width=1.55, height=0.30,
                           center=r1_pos + DOWN * 1.25, show_mid=True)
        r2_bar = share_bar(1.0 / 6.0, width=1.55, height=0.30,
                           center=r2_pos + DOWN * 1.25, show_mid=True)
        tiny_lab = T("tiny scoops", size=28, color=TEXT).move_to([4.3, 0.22, 0])

        self.add(badge, tag_sch)
        self.play(Create(big_jar), FadeIn(jar_beads), run_time=1.0)
        self.play(FadeIn(jar_tag), run_time=0.5)

        # Gentle stirring motion while narrator introduces the model
        stir_phase = ValueTracker(0.0)
        base_centers = [b.get_center().copy() for b in jar_beads]
        def stir(mob):
            t = stir_phase.get_value()
            for idx, (b, bc) in enumerate(zip(mob, base_centers)):
                b.move_to(bc + np.array([
                    0.04 * np.sin(t * 2.2 + idx * 0.7),
                    0.04 * np.cos(t * 1.8 + idx * 0.5),
                    0.0,
                ]))
        jar_beads.add_updater(stir)
        self.play(stir_phase.animate.set_value(2.6 * PI), run_time=self.t_of("a big scoop") - self.elapsed() - 0.2, rate_func=linear)
        jar_beads.remove_updater(stir)

        # Big scoop fills left jar
        self.at("a big scoop", lead=0.2)
        scoop_arc_l = ArcBetweenPoints(center_pos + UP * 1.6, left_pos + UP * 1.2, angle=0.5, color=WHITE, stroke_width=3.5)
        self.play(Create(left_jar), FadeIn(left_lab), Create(scoop_arc_l), run_time=0.55)
        self.play(TransformFromCopy(VGroup(*jar_beads[:30]), left_beads), run_time=0.95)
        self.play(FadeOut(scoop_arc_l), GrowFromEdge(left_bar, LEFT), run_time=0.5)

        # First tiny scoop (leans AMBER)
        self.at("a tiny scoop", lead=0.2)
        scoop_arc_r1 = ArcBetweenPoints(center_pos + UP * 1.6, r1_pos + UP * 0.9, angle=-0.45, color=WHITE, stroke_width=3.5)
        self.play(Create(r1_jar), FadeIn(tiny_lab), Create(scoop_arc_r1), run_time=0.45)
        self.play(TransformFromCopy(VGroup(*jar_beads[30:36]), r1_beads), run_time=0.65)
        self.play(FadeOut(scoop_arc_r1), GrowFromEdge(r1_bar, LEFT), run_time=0.4)

        # Second tiny scoop (leans TEAL) on "either way"
        self.at("either way", lead=0.2)
        self.play(Create(r2_jar), TransformFromCopy(VGroup(*jar_beads[36:42]), r2_beads), run_time=0.55)
        self.play(GrowFromEdge(r2_bar, LEFT), run_time=0.35)
        self.finish()


# =============================================================================
# S03: High school — Alleles p and q (HOP 0 -> 1)
# =============================================================================
class S03HsAlleles(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # Start on Grade 7 so hop is visible!
        tag_sch = scope_tag("schematic")

        # Initial jar-like bead row that opens into the allele bar
        bar = allele_bar(p=P_HW, width=9.2, height=1.25, center=np.array([0.0, 0.25, 0.0]))
        beads_pre = bead_grid(12, 20, cols=10, radius=0.18, buff=0.12, seed=5, center=np.array([0.0, 0.25, 0.0]))

        self.add(badge, tag_sch, beads_pre)

        # Hop from Grade 7 to High school on "gene versions are"
        self.at("gene versions are", lead=0.1)
        hop_badge(self, badge, 1, run_time=0.6)

        # Transform beads into full-width split bar labeled 'allele'
        allele_tag = T("allele", size=30, color=TEXT).next_to(bar.frame, UP, buff=0.26)
        self.play(ReplacementTransform(beads_pre, bar), FadeIn(allele_tag), run_time=0.8)

        # Labels A and a
        self.at("big a", lead=0.15)
        lab_A = T("A", size=40, color=BG, weight=BOLD).move_to(bar.seg_a)
        self.play(FadeIn(lab_A, scale=0.8), run_time=0.35)

        self.at("little a", lead=0.15)
        lab_a = T("a", size=40, color=BG, weight=BOLD).move_to(bar.seg_t)
        self.play(FadeIn(lab_a, scale=0.8), run_time=0.35)

        # Segment labels p and q
        self.at("p and q", lead=0.2)
        p_brace = Line([bar.seg_a.get_left()[0], -0.45, 0], [bar.seg_a.get_right()[0], -0.45, 0],
                       color=AMBER, stroke_width=4.0)
        q_brace = Line([bar.seg_t.get_left()[0], -0.45, 0], [bar.seg_t.get_right()[0], -0.45, 0],
                       color=TEAL, stroke_width=4.0)
        p_lab = M("p", size=34, color=AMBER).next_to(p_brace, DOWN, buff=0.14)
        q_lab = M("q", size=34, color=TEAL).next_to(q_brace, DOWN, buff=0.14)
        self.play(Create(p_brace), FadeIn(p_lab), Create(q_brace), FadeIn(q_lab), run_time=0.7)

        # Allele frequency tag & p + q = 1
        self.at("allele frequencies", lead=0.2)
        freq_tag = T("allele frequency", size=30, color=WHITE)
        freq_tag.move_to(allele_tag.get_center())
        eq_pq = M("p + q = 1", size=32, color=WHITE).move_to([0.0, -1.55, 0])
        self.play(swap(allele_tag, freq_tag, run_time=0.6), FadeIn(eq_pq), run_time=0.7)

        # Assumptions tag
        self.at("assume", lead=0.2)
        assump = boxed_label("large population · random mating · no selection, mutation, migration",
                             color=WHITE, size=24, fill_opacity=0.10, pad=0.24)
        assump.move_to([0.0, -2.55, 0])
        self.play(FadeIn(assump, shift=UP * 0.15), run_time=0.65)
        self.finish()


# =============================================================================
# S04: High school — Hardy-Weinberg square
# =============================================================================
class S04HsSquare(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag_sch = scope_tag("schematic")

        sq_center = np.array([0.2, -0.35, 0.0])
        sq = hw_square(side=4.1, center=sq_center, p=P_HW)
        title_sq = T("Hardy-Weinberg", size=32, color=WHITE, weight=BOLD).move_to([0.2, 2.95, 0])
        sperm_lab = T("sperm", size=26, color=TEXT).next_to(sq.top_bar, UP, buff=0.16)
        eggs_lab = T("eggs", size=26, color=TEXT).next_to(sq.left_bar, LEFT, buff=0.18)

        # Empty outline grid first
        grid_outline = Rectangle(width=sq.side, height=sq.side, stroke_color=TEXT, stroke_width=2.5).move_to(sq_center)
        v_div = Line([sq.x0 + sq.wp, sq.y0, 0], [sq.x0 + sq.wp, sq.y0 + sq.side, 0], color=TEXT, stroke_width=2.0)
        h_div = Line([sq.x0, sq.y0 + sq.wq, 0], [sq.x0 + sq.side, sq.y0 + sq.wq, 0], color=TEXT, stroke_width=2.0)

        self.add(badge, tag_sch)
        self.play(
            FadeIn(title_sq),
            FadeIn(sq.top_bar), FadeIn(sperm_lab),
            FadeIn(sq.left_bar), FadeIn(eggs_lab),
            Create(grid_outline), Create(v_div), Create(h_div),
            run_time=1.0,
        )

        # Genotype label on "genotype"
        self.at("genotype", lead=0.2)
        geno_lab = T("genotype", size=28, color=TEXT).next_to(sq.top_bar, RIGHT, buff=0.55)
        self.play(FadeIn(geno_lab), run_time=0.4)

        # AA = p²
        self.at("p squared", lead=0.25)
        aa_lab = M("AA = p²", size=30, color=BG).move_to(sq.aa_big)
        self.play(FadeIn(sq.aa_big), FadeIn(aa_lab), run_time=0.7)

        # aa = q²
        self.at("q squared", lead=0.25)
        aa_s_lab = M("aa = q²", size=26, color=BG).move_to(sq.aa_sml)
        self.play(FadeIn(sq.aa_sml), FadeIn(aa_s_lab), run_time=0.7)

        # Aa = pq and aA = qp
        self.at("forms two ways", lead=0.25)
        het_tr_lab = boxed_label("Aa = pq", color=TEXT, size=24, fill_opacity=0.82, pad=0.14, stroke=1.5)
        het_tr_lab.box.set_fill(BG, opacity=0.84).set_stroke(TEXT, width=1.5)
        het_tr_lab.move_to(sq.het_tr)

        het_bl_lab = boxed_label("aA = qp", color=TEXT, size=24, fill_opacity=0.82, pad=0.14, stroke=1.5)
        het_bl_lab.box.set_fill(BG, opacity=0.84).set_stroke(TEXT, width=1.5)
        het_bl_lab.move_to(sq.het_bl)

        self.play(FadeIn(sq.het_tr), FadeIn(het_tr_lab), FadeIn(sq.het_bl), FadeIn(het_bl_lab), run_time=0.75)

        # Merge to 2pq (elbow routes cleanly outside aa = q²)
        self.at("2pq", lead=0.2)
        two_pq = boxed_label("Aa + aA = 2pq", color=WHITE, size=28, fill_opacity=0.14, pad=0.18)
        two_pq.move_to([4.6, -0.35, 0])
        line_tr = Line(sq.het_tr.get_right(), two_pq.get_top() + LEFT * 0.35, color=WHITE, stroke_width=2.5)
        b_y = sq.y0 - 0.32
        elbow = VMobject(stroke_color=WHITE, stroke_width=2.5)
        elbow.set_points_as_corners([
            [sq.het_bl.get_center()[0], sq.y0, 0],
            [sq.het_bl.get_center()[0], b_y, 0],
            [4.6, b_y, 0],
            [4.6, two_pq.get_bottom()[1], 0],
        ])
        self.play(Create(line_tr), Create(elbow), FadeIn(two_pq), run_time=0.6)
        self.finish()


# =============================================================================
# S05: High school — Recount A
# =============================================================================
class S05HsRecount(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag_sch = scope_tag("schematic")

        # Carry HW square cleanly right of badge to make room for white algebra on right
        sq_center = np.array([-1.05, -0.35, 0.0])
        sq = hw_square(side=3.6, center=sq_center, p=P_HW)
        aa_lab = M("AA = p²", size=28, color=BG).move_to(sq.aa_big)
        aa_s_lab = M("aa = q²", size=24, color=BG).move_to(sq.aa_sml)

        het_tr_lab = boxed_label("Aa = pq", color=TEXT, size=22, fill_opacity=0.80, pad=0.10, stroke=1.2)
        het_tr_lab.box.set_fill(BG, opacity=0.84)
        het_tr_lab.move_to(sq.het_tr)
        het_bl_lab = boxed_label("aA = qp", color=TEXT, size=22, fill_opacity=0.80, pad=0.10, stroke=1.2)
        het_bl_lab.box.set_fill(BG, opacity=0.84)
        het_bl_lab.move_to(sq.het_bl)

        sq_all = VGroup(sq.aa_big, sq.aa_sml, sq.het_tr, sq.het_bl, sq.top_bar, sq.left_bar,
                        aa_lab, aa_s_lab, het_tr_lab, het_bl_lab)
        self.add(badge, tag_sch, sq_all)

        # Recount big A: dim aa
        self.at("recount big a", lead=0.15)
        self.play(sq.aa_sml.animate.set_fill(opacity=0.18), aa_s_lab.animate.set_opacity(0.25), run_time=0.55)

        # White algebra builds beside the square
        ax = 1.65
        self.at("p squared plus", lead=0.2)
        eq1 = M("p² + ½ × 2pq", size=30, color=WHITE).move_to([ax, 0.75, 0], aligned_edge=LEFT)
        self.play(FadeIn(eq1, shift=RIGHT * 0.12), run_time=0.55)

        # Slide gathered AMBER strip of width p cleanly BELOW the square
        strip_y = -2.68
        strip_x0 = sq.x0
        amber_strip = Rectangle(width=sq.wp, height=0.52, fill_color=AMBER, fill_opacity=0.95,
                                stroke_color=TEXT, stroke_width=2.2)
        amber_strip.move_to([strip_x0 + sq.wp / 2, strip_y, 0])

        # Copy AMBER parts (AA + halves of Aa, aA) sliding down into strip
        copy_aa = sq.aa_big.copy()
        half_tr = Rectangle(width=sq.wq / 2, height=sq.wp, fill_color=AMBER, fill_opacity=0.9, stroke_width=0).move_to(sq.het_tr)
        half_bl = Rectangle(width=sq.wp / 2, height=sq.wq, fill_color=AMBER, fill_opacity=0.9, stroke_width=0).move_to(sq.het_bl)

        self.at("gives p", lead=0.2)
        eq2 = M("= p² + pq = p(p + q)", size=26, color=WHITE).move_to([ax, 0.05, 0], aligned_edge=LEFT)
        self.play(
            FadeIn(eq2, shift=RIGHT * 0.12),
            Transform(VGroup(copy_aa, half_tr, half_bl), amber_strip),
            run_time=0.85,
        )
        strip_lab = M("p", size=28, color=BG, weight=BOLD).move_to(amber_strip)
        self.play(FadeIn(strip_lab), run_time=0.3)

        self.at("since p plus", lead=0.2)
        eq3 = M("p + q = 1, so = p", size=28, color=WHITE).move_to([ax, -0.65, 0], aligned_edge=LEFT)
        self.play(FadeIn(eq3, shift=RIGHT * 0.12), run_time=0.55)

        # Original allele bar reappears above, cleanly right of the badge
        self.at("without changing their frequency", lead=0.2)
        top_ref = allele_bar(p=P_HW, width=sq.side, height=0.45,
                             center=[sq_center[0], 2.48, 0])
        ref_lab = T("same p", size=26, color=AMBER).next_to(top_ref.seg_a, UP, buff=0.10)
        # Vertical dashed alignment guide from strip right edge to top bar p/q split
        guide = DashedLine(
            [sq.x0 + sq.wp, strip_y + 0.26, 0],
            [sq.x0 + sq.wp, 2.48 - 0.22, 0],
            color=WHITE, stroke_width=2.2, dash_length=0.10,
        )
        self.play(FadeIn(top_ref), FadeIn(ref_lab), Create(guide), run_time=0.7)
        self.finish()


# =============================================================================
# S06: High school — Genetic drift (diploid pairs -> gametes -> next gen + TEAL track)
# =============================================================================
class S06HsDrift(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag_sch = scope_tag("schematic")

        title = T("genetic drift", size=32, color=WHITE, weight=BOLD).move_to([-1.2, 2.85, 0])

        def make_capsule(c1, c2, radius=0.15, gap=0.05):
            d1 = Dot(radius=radius, color=c1, stroke_color=BG, stroke_width=1.0)
            d2 = Dot(radius=radius, color=c2, stroke_color=BG, stroke_width=1.0)
            dots = VGroup(d1, d2).arrange(RIGHT, buff=gap)
            cap = RoundedRectangle(
                corner_radius=radius + 0.08,
                width=dots.width + 0.16,
                height=2 * radius + 0.16,
                stroke_color=OFFSPRING_GRAY,
                stroke_width=1.8,
                fill_color=BG,
                fill_opacity=0.65,
            )
            dots.move_to(cap.get_center())
            return VGroup(cap, dots)

        # 6 parent diploid pairs: AA, Aa, Aa, Aa, aa, aa (6 AMBER, 6 TEAL = 0.5)
        parent_genos = [(AMBER, AMBER), (AMBER, TEAL), (AMBER, TEAL),
                        (AMBER, TEAL), (TEAL, TEAL), (TEAL, TEAL)]
        pxs = np.linspace(-4.2, 0.7, 6)
        parents = VGroup(*[
            make_capsule(c1, c2).move_to([x, 1.45, 0])
            for x, (c1, c2) in zip(pxs, parent_genos)
        ])
        p_lab = T("parents", size=22, color=TEXT).move_to([-5.45, 1.45, 0])

        # Right: vertical frequency track for TEAL allele
        tr_vals = wf_vanish_trace(n_gens=12, two_n=12, p0=0.5)
        P = Plot(box=(2.3, 6.0, -1.9, 2.2), xr=(0, 12), yr=(0, 1),
                 xticks=[0, 6, 12], yticks=[(0, "none"), (1, "all")],
                 xlabel="generation", ylabel="TEAL share")
        gen = ValueTracker(0.0)
        def mk_curve():
            g = gen.get_value()
            imax = int(np.floor(g))
            pts = [P.pt(i, tr_vals[i]) for i in range(imax + 1)]
            if imax < len(tr_vals) - 1:
                pts.append(P.pt(g, tr_vals[imax] + (g - imax) * (tr_vals[imax + 1] - tr_vals[imax])))
            m = VMobject(stroke_color=TEAL, stroke_width=5.5)
            if len(pts) >= 2:
                m.set_points_as_corners(pts)
            return m
        def mk_dot():
            g = gen.get_value()
            il = min(int(np.floor(g)), len(tr_vals) - 1)
            ih = min(il + 1, len(tr_vals) - 1)
            v = tr_vals[il] + (g - il) * (tr_vals[ih] - tr_vals[il])
            return Dot(P.pt(g, v), radius=0.12, color=TEAL, stroke_color=TEXT, stroke_width=1.8)

        live_tr = always_redraw(mk_curve)
        dot_tr = always_redraw(mk_dot)

        self.add(badge, tag_sch)
        self.play(FadeIn(title), FadeIn(parents), FadeIn(p_lab), Create(P), run_time=0.8)
        self.add(live_tr, dot_tr)
        # Hold plot at gen 0 until gametes form gen 1
        self.wait(max(0.2, self.t_of("which copy") - self.elapsed() - 0.2))

        # Beat: which copy enters each egg or sperm
        self.at("which copy", lead=0.2)
        rng = np.random.default_rng(31)

        # Deterministic selection of 12 gametes (6 eggs + 6 sperm) from parents
        # matching tr_vals[1] exactly, with unequal parent contributions (some 0, some several).
        target_teal_g1 = int(round(tr_vals[1] * 12))
        picks = [int(rng.integers(0, 2)) for _ in range(6)]
        # Ensure we can hit target_teal_g1 cleanly with unequal counts summing to 12
        best = None
        for _ in range(500):
            cand_picks = [int(rng.integers(0, 2)) for _ in range(6)]
            cand_counts = [0, 0, 0, 0, 0, 0]
            # Guarantee at least one parent leaves 0 and at least one leaves >= 3
            zero_p = int(rng.integers(0, 6))
            active = [i for i in range(6) if i != zero_p]
            for _g in range(12):
                cand_counts[int(rng.choice(active))] += 1
            if max(cand_counts) < 3:
                continue
            n_t = sum(
                cand_counts[pi] for pi in range(6)
                if parent_genos[pi][cand_picks[pi]] == TEAL
            )
            if n_t == target_teal_g1:
                best = (cand_picks, cand_counts)
                break
        if best is not None:
            picks, counts = best
        else:
            # Fallback: exact allele counts from any parent slot
            counts = [3, 0, 2, 1, 3, 3]
            picks = [0, 0, 0, 1, 0, 0]

        flashed_dots = [parents[pi][1][picks[pi]] for pi in range(6) if counts[pi] > 0]
        self.play(*[d.animate.scale(1.4) for d in flashed_dots], rate_func=there_and_back, run_time=0.65)

        # Build 12 gamete dots (matching parent dot styling so no outline/color shift occurs)
        gamete_sources = []
        for pi in range(6):
            c = parent_genos[pi][picks[pi]]
            for _ in range(counts[pi]):
                gamete_sources.append((pi, c))
        rng.shuffle(gamete_sources)

        # Split into 6 eggs (left) and 6 sperm (right), paired so no parent supplies both copies of a child
        eggs_src = gamete_sources[:6]
        sperm_src = gamete_sources[6:]
        for _ in range(200):
            if all(eggs_src[k][0] != sperm_src[k][0] for k in range(6)):
                break
            rng.shuffle(sperm_src)

        egg_xs = np.linspace(-4.2, -2.0, 6)
        sperm_xs = np.linspace(-0.9, 1.0, 6)
        egg_dots = VGroup(*[
            Dot(radius=0.15, color=c, stroke_color=BG, stroke_width=1.0).move_to(parents[pi][1][picks[pi]].get_center())
            for pi, c in eggs_src
        ])
        sperm_dots = VGroup(*[
            Dot(radius=0.15, color=c, stroke_color=BG, stroke_width=1.0).move_to(parents[pi][1][picks[pi]].get_center())
            for pi, c in sperm_src
        ])

        # Drop gametes down into unequal parent-to-gamete paths
        self.at("how many offspring", lead=0.2)
        g_arrows = VGroup()
        drop_anims = []
        for idx, (gm, (pi, _)) in enumerate(zip(egg_dots, eggs_src)):
            target = np.array([egg_xs[idx], -0.10, 0.0])
            drop_anims.append(gm.animate.move_to(target))
            g_arrows.add(Line(parents[pi][0].get_bottom(), target + UP * 0.16, color=OFFSPRING_GRAY, stroke_width=1.8))
        for idx, (gm, (pi, _)) in enumerate(zip(sperm_dots, sperm_src)):
            target = np.array([sperm_xs[idx], -0.10, 0.0])
            drop_anims.append(gm.animate.move_to(target))
            g_arrows.add(Line(parents[pi][0].get_bottom(), target + UP * 0.16, color=OFFSPRING_GRAY, stroke_width=1.8))

        eggs_lab = T("eggs", size=22, color=TEXT).move_to([-3.1, -0.52, 0])
        sperm_lab = T("sperm", size=22, color=TEXT).move_to([0.05, -0.52, 0])
        self.add(egg_dots, sperm_dots)
        self.play(*drop_anims, Create(g_arrows), FadeIn(eggs_lab), FadeIn(sperm_lab), run_time=0.95)

        # Pair each egg bead with one sperm bead from a different parent into 6 diploid capsules
        next_caps = VGroup()
        join_anims = []
        next_dots = VGroup()
        for ni in range(6):
            ce = eggs_src[ni][1]
            cs = sperm_src[ni][1]
            cap_grp = make_capsule(ce, cs).move_to([pxs[ni], -1.65, 0])
            next_caps.add(cap_grp[0])
            join_anims.append(egg_dots[ni].animate.move_to(cap_grp[1][0].get_center()))
            join_anims.append(sperm_dots[ni].animate.move_to(cap_grp[1][1].get_center()))
            next_dots.add(VGroup(egg_dots[ni], sperm_dots[ni]))

        n_lab = T("next gen", size=22, color=TEXT).move_to([-5.45, -1.65, 0])
        self.play(
            *join_anims,
            FadeIn(next_caps),
            FadeIn(n_lab),
            FadeOut(g_arrows),
            FadeOut(eggs_lab),
            FadeOut(sperm_lab),
            gen.animate.set_value(1.0),
            run_time=1.0,
        )

        # TEAL trace wanders down; update bottom row to match graph so there is zero contradiction
        def row_for_teal(n_teal, seed):
            r = np.random.default_rng(seed)
            alleles = [TEAL] * n_teal + [AMBER] * (12 - n_teal)
            r.shuffle(alleles)
            grp = VGroup()
            for ni in range(6):
                grp.add(make_capsule(alleles[2 * ni], alleles[2 * ni + 1]).move_to([pxs[ni], -1.65, 0]))
            return grp

        mid_gen = 6
        mid_teal = int(round(tr_vals[mid_gen] * 12))
        mid_row = row_for_teal(mid_teal, seed=55)
        mid_lab = T("later gen", size=22, color=TEXT).move_to([-5.45, -1.65, 0])
        final_row = row_for_teal(0, seed=56)  # 0 TEAL, 12 AMBER — exact match to 'none'
        final_lab = T("final gen", size=22, color=TEXT).move_to([-5.45, -1.65, 0])
        start_lab = T("start", size=22, color=OFFSPRING_GRAY).move_to([-5.45, 1.45, 0])

        self.at("drift needs", lead=0.2)
        t_to_vanish = max(1.2, self.t_of("vanish") - self.elapsed() - 0.15)
        self.play(
            gen.animate.set_value(float(mid_gen)),
            parents.animate.set_opacity(0.35),
            swap(p_lab, start_lab, run_time=0.35),
            FadeOut(VGroup(next_caps, next_dots)),
            FadeIn(mid_row),
            swap(n_lab, mid_lab, run_time=0.35),
            run_time=t_to_vanish * 0.55,
            rate_func=linear,
        )
        p_lab = start_lab
        n_lab = mid_lab
        self.play(gen.animate.set_value(10.5), run_time=t_to_vanish * 0.45, rate_func=linear)

        self.at("vanish", lead=0.2)
        vanish_lab = T("vanished", size=24, color=TEAL).move_to(P.pt(4.0, 0.22))
        self.play(
            gen.animate.set_value(12.0),
            FadeOut(mid_row),
            FadeIn(final_row),
            swap(n_lab, final_lab, run_time=0.35),
            run_time=0.7,
            rate_func=linear,
        )
        n_lab = final_lab
        self.play(FadeIn(vanish_lab), run_time=0.4)
        self.finish()


# =============================================================================
# S07: High school — Common uses (3 quick object icons)
# =============================================================================
class S07HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag_sch = scope_tag("schematic")

        # Central A/a frequency bar
        bar = allele_bar(p=P_HW, width=5.6, height=0.62, center=np.array([0.0, 1.35, 0.0]))
        a_lab = T("A", 30, BG, weight=BOLD).move_to(bar.seg_a)
        q_lab = T("a", 30, BG, weight=BOLD).move_to(bar.seg_t)
        bar_grp = VGroup(bar, a_lab, q_lab)

        self.add(badge, tag_sch, bar_grp)

        # Icon 1: pedigree diagram card ('genetic counselor')
        ped_pos = np.array([-4.1, -1.25, 0.0])
        ped_card = RoundedRectangle(corner_radius=0.16, width=2.8, height=2.2,
                                    stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.8).move_to(ped_pos)
        sq_p = Square(side_length=0.38, stroke_color=TEXT, stroke_width=2.2).move_to(ped_pos + [-0.55, 0.45, 0])
        ci_p = Circle(radius=0.19, stroke_color=TEAL, stroke_width=2.5, fill_color=TEAL, fill_opacity=0.45).move_to(ped_pos + [0.55, 0.45, 0])
        l_top = Line(sq_p.get_right(), ci_p.get_left(), color=TEXT, stroke_width=2)
        l_mid = Line(ped_pos + [0, 0.45, 0], ped_pos + [0, -0.05, 0], color=TEXT, stroke_width=2)
        l_bar = Line(ped_pos + [-0.65, -0.05, 0], ped_pos + [0.65, -0.05, 0], color=TEXT, stroke_width=2)
        c1 = Circle(radius=0.18, stroke_color=AMBER, stroke_width=2.5, fill_color=AMBER, fill_opacity=0.8).move_to(ped_pos + [-0.65, -0.45, 0])
        c2 = Square(side_length=0.36, stroke_color=TEXT, stroke_width=2.2).move_to(ped_pos + [0.0, -0.45, 0])
        c3 = Circle(radius=0.18, stroke_color=TEXT, stroke_width=2.2).move_to(ped_pos + [0.65, -0.45, 0])
        ped_drop = VGroup(
            Line(ped_pos + [-0.65, -0.05, 0], c1.get_top(), color=TEXT, stroke_width=2),
            Line(ped_pos + [0.0, -0.05, 0], c2.get_top(), color=TEXT, stroke_width=2),
            Line(ped_pos + [0.65, -0.05, 0], c3.get_top(), color=TEXT, stroke_width=2),
        )
        ped_lab = T("genetic counselor", size=24, color=TEXT).next_to(ped_card, DOWN, buff=0.18)
        ped_grp = VGroup(ped_card, sq_p, ci_p, l_top, l_mid, l_bar, ped_drop, c1, c2, c3, ped_lab)
        arr1 = Arrow(bar.get_bottom() + LEFT * 1.4, ped_card.get_top() + UP * 0.08, buff=0.05, color=OFFSPRING_GRAY, stroke_width=3)

        # Icon 2: habitat map pin ('wildlife biologist')
        pin_pos = np.array([0.0, -1.25, 0.0])
        pin_card = RoundedRectangle(corner_radius=0.16, width=2.8, height=2.2,
                                    stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.8).move_to(pin_pos)
        pin_circ = Circle(radius=0.42, stroke_color=TEAL, stroke_width=3.2, fill_color=TEAL, fill_opacity=0.28).move_to(pin_pos + UP * 0.28)
        pin_dot = Dot(pin_pos + UP * 0.28, radius=0.12, color=AMBER)
        pin_tip = Polygon(pin_pos + [-0.30, 0.0, 0], pin_pos + [0.30, 0.0, 0], pin_pos + [0.0, -0.68, 0],
                          stroke_color=TEAL, stroke_width=2.8, fill_color=TEAL, fill_opacity=0.28)
        pin_lab = T("wildlife biologist", size=24, color=TEXT).next_to(pin_card, DOWN, buff=0.18)
        pin_grp = VGroup(pin_card, pin_tip, pin_circ, pin_dot, pin_lab)
        arr2 = Arrow(bar.get_bottom(), pin_card.get_top() + UP * 0.08, buff=0.05, color=OFFSPRING_GRAY, stroke_width=3)

        # Icon 3: seed packet with tiny A/a bar ('crop breeder')
        seed_pos = np.array([4.1, -1.25, 0.0])
        seed_card = RoundedRectangle(corner_radius=0.16, width=2.8, height=2.2,
                                     stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.8).move_to(seed_pos)
        pkt = Rectangle(width=1.15, height=1.35, stroke_color=TEXT, stroke_width=2.6, fill_color=BG, fill_opacity=0.9).move_to(seed_pos + UP * 0.05)
        pkt_flap = Polygon(pkt.get_corner(UL), pkt.get_corner(UR), pkt.get_top() + DOWN * 0.30,
                           stroke_color=TEXT, stroke_width=2.0)
        mini_bar = share_bar(P_HW, width=0.85, height=0.22, center=seed_pos + DOWN * 0.22, show_mid=False)
        seed_lab = T("crop breeder", size=24, color=TEXT).next_to(seed_card, DOWN, buff=0.18)
        seed_grp = VGroup(seed_card, pkt, pkt_flap, mini_bar, seed_lab)
        arr3 = Arrow(bar.get_bottom() + RIGHT * 1.4, seed_card.get_top() + UP * 0.08, buff=0.05, color=OFFSPRING_GRAY, stroke_width=3)

        # Pop in one per spoken clause
        self.at("genetic counselors", lead=0.2)
        self.play(GrowArrow(arr1), FadeIn(ped_grp, scale=0.9), run_time=0.65)

        self.at("wildlife biologists", lead=0.2)
        self.play(GrowArrow(arr2), FadeIn(pin_grp, scale=0.9), run_time=0.65)

        self.at("crop breeders", lead=0.2)
        self.play(GrowArrow(arr3), FadeIn(seed_grp, scale=0.9), run_time=0.65)

        self.wait(max(0.2, self.narration_s - self.elapsed() - 0.55))
        self.play(FadeOut(VGroup(arr1, ped_grp, arr2, pin_grp, arr3, seed_grp)), run_time=0.45)
        self.finish()


# =============================================================================
# S08: College — Replicates (HOP 1 -> 2)
# =============================================================================
class S08ColReplicates(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Start at High school so hop shows!
        tag_sch = scope_tag("schematic")

        # 6 identical starting bead pools
        pools = VGroup(*[
            VGroup(
                Circle(radius=0.38, stroke_color=TEXT, stroke_width=2.4, fill_color=BG, fill_opacity=0.8),
                bead_grid(4, 8, cols=4, radius=0.075, buff=0.04, seed=10 + i),
            )
            for i in range(6)
        ]).arrange(RIGHT, buff=0.45).move_to([0.0, 0.25, 0.0])

        self.add(badge, tag_sch, pools)

        # Hop High school -> College on "start several identical"
        self.at("start several identical", lead=0.1)
        hop_badge(self, badge, 2, run_time=0.6)

        # Large replicate plot (cleanly right of College badge)
        P = Plot(box=(-3.7, 2.5, -2.0, 1.55), xr=(0, 20), yr=(0, 1),
                 xticks=[0, 5, 10, 15, 20],
                 yticks=[(0, "0"), (0.5, "0.5"), (1, "1")],
                 xlabel="generation", ylabel="frequency of A")

        traces = wf_traces(n_rep=6, n_gens=20, two_n=24, p0=0.5, sel=0.0, seed=42)
        mean_tr = traces.mean(axis=0)
        gen = ValueTracker(0.0)

        def mk_rep(idx):
            def fn():
                g = gen.get_value()
                im = int(np.floor(g))
                pts = [P.pt(i, traces[idx, i]) for i in range(im + 1)]
                if im < 20:
                    pts.append(P.pt(g, traces[idx, im] + (g - im) * (traces[idx, im + 1] - traces[idx, im])))
                m = VMobject(stroke_color=AMBER, stroke_width=3.2, stroke_opacity=0.85)
                if len(pts) >= 2:
                    m.set_points_as_corners(pts)
                return m
            return always_redraw(fn)

        def mk_mean():
            g = gen.get_value()
            im = int(np.floor(g))
            pts = [P.pt(i, mean_tr[i]) for i in range(im + 1)]
            if im < 20:
                pts.append(P.pt(g, mean_tr[im] + (g - im) * (mean_tr[im + 1] - mean_tr[im])))
            m = VMobject(stroke_color=WHITE, stroke_width=4.0)
            if len(pts) >= 2:
                m.set_points_as_corners(pts)
            return m

        rep_lines = VGroup(*[mk_rep(i) for i in range(6)])
        start_pt = P.pt(0, 0.5)

        self.at("plot each", lead=0.2)
        self.play(
            Create(P),
            *[p.animate.scale(0.32).move_to(start_pt) for p in pools],
            run_time=0.95,
        )
        self.play(FadeOut(pools), run_time=0.25)
        self.add(rep_lines)

        # Drift spreads them apart
        self.at("drift spreads", lead=0.2)
        self.play(gen.animate.set_value(20.0), run_time=3.2, rate_func=linear)

        # Expected average dashed + measured average solid
        self.at("expected average", lead=0.2)
        chance_line = P.hline(0.5, color=WHITE, dashed=True)
        chance_lab = T("chance prediction", size=22, color=WHITE).next_to(P.pt(20, 0.5), RIGHT, buff=0.16)
        mean_line = always_redraw(mk_mean)
        mean_lab = T("measured average", size=22, color=WHITE).next_to(P.pt(20, mean_tr[-1]), RIGHT, buff=0.16)
        self.play(Create(chance_line[0]), FadeIn(chance_lab), run_time=0.6)
        self.add(mean_line)
        self.play(FadeIn(mean_lab), run_time=0.5)

        # Brief selection inset (fade labels out completely BEFORE inset enters so nothing overlaps)
        self.at("consistent selection", lead=0.2)
        inset_box = RoundedRectangle(corner_radius=0.16, width=3.2, height=2.35,
                                     stroke_color=WHITE, stroke_width=2.4, fill_color=BG, fill_opacity=0.96)
        inset_box.move_to([4.65, 0.15, 0])
        Pi = Plot(box=(3.45, 5.95, -0.65, 0.90), xr=(0, 14), yr=(0, 1),
                  xticks=[], yticks=[(0, "0"), (1, "1")], stroke=2.0)
        sel_tr = wf_traces(n_rep=5, n_gens=14, two_n=28, p0=0.45, sel=0.22, seed=9)
        sel_mean = sel_tr.mean(axis=0)
        sel_curves = VGroup()
        for r in range(5):
            c = VMobject(stroke_color=AMBER, stroke_width=2.6, stroke_opacity=0.8)
            c.set_points_as_corners([Pi.pt(g, sel_tr[r, g]) for g in range(15)])
            sel_curves.add(c)
        sm_c = VMobject(stroke_color=WHITE, stroke_width=3.8)
        sm_c.set_points_as_corners([Pi.pt(g, sel_mean[g]) for g in range(15)])
        sel_tag = T("selection favors A", size=22, color=AMBER).next_to(inset_box, UP, buff=0.12)
        inset = VGroup(inset_box, Pi, sel_tag)
        self.play(FadeOut(VGroup(chance_lab, mean_lab)), run_time=0.25)
        self.play(FadeIn(inset), run_time=0.35)
        self.play(Create(sel_curves), Create(sm_c), run_time=1.25)
        self.play(FadeOut(VGroup(inset, sel_curves, sm_c)), run_time=0.25)
        self.play(FadeIn(VGroup(chance_lab, mean_lab)), run_time=0.3)
        self.finish()


# =============================================================================
# S09: College — Predict question
# =============================================================================
class S09ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag_sch = scope_tag("schematic")
        P, paths, curves, dots, labels = predict_plot_group()

        self.add(badge, tag_sch, P)

        # Start dot at 0.5
        s_dot = Dot(P.pt(0, 0.5), radius=0.12, color=AMBER, stroke_color=TEXT, stroke_width=2.0)
        self.play(FadeIn(s_dot), run_time=0.4)

        # Reveal the four paths & endpoint dots as spoken
        cues = [("0", 1), ("0", 2), ("0", 3), ("and 0", 0)]
        for i, (ph, nth) in enumerate(cues):
            self.at(ph, lead=0.15, nth=nth)
            self.play(Create(curves[i]), FadeIn(dots[i]), FadeIn(labels[i]), run_time=0.75)

        # Question card
        self.at("does that fit chance", lead=0.2)
        qc = question_card("Does that fit chance?", y=-3.05, color=GOLD, size=32)
        self.play(FadeIn(qc.question), run_time=0.5)
        self.finish()


# =============================================================================
# S10: Predict Pause (silent 4.5s)
# =============================================================================
class S10Pause(PredictPause):
    QUESTION = "Does that fit chance?"
    CARD = {"y": -3.05, "size": 32}
    RING_AT = (5.65, -2.05, 0)
    SECONDS = 4.5

    def backdrop(self):
        tag_sch = scope_tag("schematic")
        P, _, curves, dots, labels = predict_plot_group()
        return VGroup(tag_sch, P, curves, dots, labels)


# =============================================================================
# S11: College — Answer (arithmetic, neutral null, widening ±1 SD band)
# =============================================================================
class S11ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag_sch = scope_tag("schematic")
        P, paths, curves, dots, labels = predict_plot_group()

        self.add(badge, tag_sch, P, curves, dots, labels)

        # White arithmetic cleanly right of endpoint labels (x ~ 2.6)
        ax = 3.25
        self.at("values total two", lead=0.2)
        eq1 = M("0.8+0.2+0.6+0.4 = 2", size=22, color=WHITE).move_to([ax, 1.05, 0], aligned_edge=LEFT)
        eq1.move_to([min(eq1.get_left()[0], 6.45 - eq1.width), 1.05, 0], aligned_edge=LEFT)
        self.play(FadeIn(eq1, shift=RIGHT * 0.1), run_time=0.7)

        self.at("divided by four", lead=0.2)
        eq2 = M("2 ÷ 4 = 0.5", size=28, color=WHITE).move_to([eq1.get_left()[0], 0.25, 0], aligned_edge=LEFT)
        mean_dot = Dot(P.pt(12, 0.5), radius=0.14, color=WHITE, stroke_color=BG, stroke_width=2.0)
        mean_lab = T("measured average", size=22, color=WHITE).move_to([eq1.get_left()[0], -0.48, 0], aligned_edge=LEFT)
        self.play(FadeIn(eq2, shift=RIGHT * 0.1), FadeIn(mean_dot, scale=1.3), FadeIn(mean_lab), run_time=0.9)

        # Neutral null dashed line (arithmetic clears; label placed cleanly right)
        self.at("neutral null", lead=0.2)
        null_line = P.hline(0.5, color=WHITE, dashed=True)
        null_lab = T("neutral null", size=24, color=WHITE).move_to([eq1.get_left()[0], 0.35, 0], aligned_edge=LEFT)
        self.play(FadeOut(VGroup(eq1, eq2)), Create(null_line[0]), FadeIn(null_lab), run_time=0.8)

        # Widening spread envelope (±1 SD computed binomial drift)
        self.at("widening spread", lead=0.2)
        sds = wf_sd_band(p0=0.5, two_n=16, n_gens=12)
        upper_pts = [P.pt(g, min(0.98, 0.5 + 1.2 * sds[g])) for g in range(13)]
        lower_pts = [P.pt(g, max(0.02, 0.5 - 1.2 * sds[g])) for g in range(13)]
        env_up = VMobject(stroke_color=WHITE, stroke_width=2.2, stroke_opacity=0.55).set_points_as_corners(upper_pts)
        env_dn = VMobject(stroke_color=WHITE, stroke_width=2.2, stroke_opacity=0.55).set_points_as_corners(lower_pts)
        band_fill = Polygon(*upper_pts, *reversed(lower_pts), fill_color=WHITE, fill_opacity=0.10, stroke_width=0)
        self.play(FadeIn(band_fill), Create(env_up), Create(env_dn), run_time=1.4)

        # 'not proof' tag
        self.at("cannot rule out", lead=0.2)
        np_tag = boxed_label("not proof", color=WHITE, size=26, fill_opacity=0.16, pad=0.16)
        np_tag.move_to([4.5, -1.35, 0])
        self.play(FadeIn(np_tag, scale=0.9), run_time=0.5)
        self.finish()


# =============================================================================
# S12: Graduate — Controls: offspring counts & ancestry/migrants (HOP 2 -> 3)
# =============================================================================
class S12GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Start on College so hop shows!
        tag_sch = scope_tag("schematic")
        corner = grad_corner_trace()

        self.add(badge, tag_sch)

        # Hop College -> Graduate on "one rising allele"
        self.at("one rising allele", lead=0.1)
        hop_badge(self, badge, 3, run_time=0.6)
        self.play(FadeIn(corner), run_time=0.45)

        # Beat 1: surviving offspring bars for AA, Aa, aa
        bx = [0.2, 2.2, 4.2]
        y_base = -1.6
        pairs = VGroup(
            diploid_pair(AMBER, AMBER, radius=0.15).move_to([bx[0], y_base - 0.45, 0]),
            diploid_pair(AMBER, TEAL, radius=0.15).move_to([bx[1], y_base - 0.45, 0]),
            diploid_pair(TEAL, TEAL, radius=0.15).move_to([bx[2], y_base - 0.45, 0]),
        )
        g_labs = VGroup(
            M("AA", 26, AMBER).move_to([bx[0], y_base - 0.90, 0]),
            M("Aa", 26, TEXT).move_to([bx[1], y_base - 0.90, 0]),
            M("aa", 26, TEAL).move_to([bx[2], y_base - 0.90, 0]),
        )
        baseline = Line([-0.6, y_base, 0], [5.0, y_base, 0], color=TEXT, stroke_width=2.5)
        y_title = T("surviving offspring", size=28, color=OFFSPRING_GRAY).move_to([2.2, 1.95, 0])

        h_t = [ValueTracker(1.5), ValueTracker(1.5), ValueTracker(1.5)]
        def mk_bar(i):
            return always_redraw(lambda: Rectangle(
                width=1.05, height=max(0.08, h_t[i].get_value()),
                fill_color=OFFSPRING_GRAY, fill_opacity=0.88,
                stroke_color=TEXT, stroke_width=2.0,
            ).move_to([bx[i], y_base + max(0.08, h_t[i].get_value()) / 2, 0]))

        bars = VGroup(*[mk_bar(i) for i in range(3)])
        beat1 = VGroup(baseline, pairs, g_labs, y_title, bars)

        self.at("surviving offspring", lead=0.25)
        self.play(FadeIn(beat1), run_time=0.6)

        self.at("clear difference", lead=0.2)
        tag_sel = boxed_label("supports selection", color=AMBER, size=26, fill_opacity=0.16, pad=0.16)
        tag_sel.move_to([2.2, 1.25, 0])
        self.play(
            h_t[0].animate.set_value(2.65),
            h_t[1].animate.set_value(1.55),
            h_t[2].animate.set_value(0.60),
            FadeIn(tag_sel),
            run_time=0.75,
        )

        self.at("none weakens it", lead=0.2)
        tag_wk = boxed_label("weaker evidence", color=WHITE, size=26, fill_opacity=0.14, pad=0.16)
        tag_wk.move_to([2.2, 1.25, 0])
        self.play(
            h_t[0].animate.set_value(1.55),
            h_t[1].animate.set_value(1.55),
            h_t[2].animate.set_value(1.55),
            swap(tag_sel, tag_wk, run_time=0.55),
            run_time=0.75,
        )

        # Beat 2: Ancestry checks reveal immigrant copies
        self.at("ancestry checks", lead=0.2)
        self.play(FadeOut(VGroup(beat1, tag_wk)), run_time=0.4)

        res_box = RoundedRectangle(corner_radius=0.2, width=3.8, height=2.25,
                                   stroke_color=TEXT, stroke_width=2.6, fill_color=BG, fill_opacity=0.7).move_to([0.05, 0.35, 0])
        res_beads = bead_grid(5, 20, cols=5, radius=0.125, buff=0.10, seed=71, center=res_box.get_center())
        res_lab = T("resident", size=24, color=TEXT).next_to(res_box, UP, buff=0.16)

        mig_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.2, width=2.2, height=1.8, stroke_color=WHITE, stroke_width=2.6),
            num_dashes=22,
        ).move_to([4.6, 0.35, 0])
        mig_beads = bead_grid(10, 12, cols=4, radius=0.125, buff=0.10, seed=72, center=mig_box.get_center())
        mig_lab = T("migrants", size=24, color=WHITE).next_to(mig_box, UP, buff=0.16)

        # Share bar below resident pool moving from 5/20 = 0.25 to (5+10)/(20+12) = 15/32 = 0.469
        mix_f = ValueTracker(0.25)
        mix_bar_frame = Rectangle(width=4.6, height=0.40, stroke_color=TEXT, stroke_width=2.2).move_to([2.1, -1.75, 0])
        mix_a = always_redraw(lambda: Rectangle(
            width=max(0.05, 4.6 * mix_f.get_value()), height=0.40,
            fill_color=AMBER, fill_opacity=0.95, stroke_width=0,
        ).move_to([mix_bar_frame.get_left()[0] + 4.6 * mix_f.get_value() / 2, -1.75, 0]))
        mix_t = always_redraw(lambda: Rectangle(
            width=max(0.05, 4.6 * (1.0 - mix_f.get_value())), height=0.40,
            fill_color=TEAL, fill_opacity=0.95, stroke_width=0,
        ).move_to([mix_bar_frame.get_right()[0] - 4.6 * (1.0 - mix_f.get_value()) / 2, -1.75, 0]))
        mix_lab = T("mixed pool share", size=24, color=TEXT).next_to(mix_bar_frame, DOWN, buff=0.14)

        self.play(
            Create(res_box), FadeIn(res_beads), FadeIn(res_lab),
            Create(mig_box), FadeIn(mig_beads), FadeIn(mig_lab),
            FadeIn(mix_a), FadeIn(mix_t), Create(mix_bar_frame), FadeIn(mix_lab),
            run_time=0.65,
        )

        self.at("immigrant copies", lead=0.2)
        arr = Arrow(mig_box.get_left() + LEFT * 0.1, res_box.get_right() + RIGHT * 0.1, color=AMBER, stroke_width=4.0)
        # Non-overlapping 8x4 combined pool inside res_box: resident in cols 0..4, migrants in cols 5..7
        step = 2 * 0.125 + 0.10
        gx0 = res_box.get_center()[0] - 3.5 * step
        gy0 = res_box.get_center()[1] + 1.5 * step
        res_targets = [
            np.array([gx0 + c * step, gy0 - r * step, 0.0])
            for r in range(4) for c in range(5)
        ]
        mig_targets = [
            np.array([gx0 + (5 + c) * step, gy0 - r * step, 0.0])
            for r in range(4) for c in range(3)
        ]
        self.play(
            GrowArrow(arr),
            *[b.animate.move_to(p) for b, p in zip(res_beads, res_targets)],
            *[b.animate.move_to(p) for b, p in zip(mig_beads, mig_targets)],
            mix_f.animate.set_value(15.0 / 32.0),
            run_time=1.0,
        )
        self.finish()


# =============================================================================
# S13: Graduate — Effective population size (Ne)
# =============================================================================
class S13GradNe(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag_sch = scope_tag("schematic")
        corner = grad_corner_trace()

        self.add(badge, tag_sch, corner)

        # Left side: head count (10 pairs, only 2 leave most offspring)
        lx = np.linspace(-3.3, 1.3, 10)
        adults = VGroup(*[
            diploid_pair(AMBER if i % 2 == 0 else TEAL, TEAL if i % 3 == 0 else AMBER, radius=0.11, gap=0.04)
            .move_to([lx[i], 1.55, 0])
            for i in range(10)
        ])
        hc_lab = T("head count", size=26, color=TEXT).move_to([-1.0, 2.25, 0])

        # Skewed offspring arrows: thick from indices 2 and 7, thin/none from rest
        skew_arrows = VGroup()
        for i in range(10):
            start = adults[i].get_bottom() + DOWN * 0.04
            if i in (2, 7):
                skew_arrows.add(Arrow(start, start + DOWN * 0.85, buff=0, color=OFFSPRING_GRAY, stroke_width=8.0, max_tip_length_to_length_ratio=0.35))
            elif i in (0, 5):
                skew_arrows.add(Arrow(start, start + DOWN * 0.65, buff=0, color=OFFSPRING_GRAY, stroke_width=2.0, max_tip_length_to_length_ratio=0.30))

        # Left wide-fanning AMBER traces (small Ne = 4 pairs -> two_n = 8)
        Pl = Plot(box=(-3.4, 1.3, -2.0, 0.25), xr=(0, 14), yr=(0, 1),
                  xticks=[], yticks=[(0, "0"), (1, "1")], stroke=2.2)
        tr_wide = wf_traces(n_rep=6, n_gens=14, two_n=8, p0=0.5, seed=55)
        gen_l = ValueTracker(0.0)
        def mk_l(r):
            return always_redraw(lambda: VMobject(stroke_color=AMBER, stroke_width=2.8, stroke_opacity=0.85)
                                 .set_points_as_corners([Pl.pt(i, tr_wide[r, i]) for i in range(max(2, int(gen_l.get_value()) + 1))]))
        left_curves = VGroup(*[mk_l(r) for r in range(6)])
        obs_tag = T("observed spread", size=24, color=AMBER).next_to(Pl, DOWN, buff=0.14)

        self.play(FadeIn(adults), FadeIn(hc_lab), Create(Pl), run_time=0.7)
        self.add(left_curves)
        self.play(gen_l.animate.set_value(14.0), run_time=2.5, rate_func=linear)

        self.at("few parents", lead=0.2)
        self.play(Create(skew_arrows), FadeIn(obs_tag), run_time=0.75)

        # Right side: smaller WHITE-outlined ideal pool (4 pairs contributing evenly)
        self.at("effective population size", lead=0.2)
        ideal_box = RoundedRectangle(corner_radius=0.18, width=3.5, height=1.1,
                                     stroke_color=WHITE, stroke_width=2.6, fill_color=BG, fill_opacity=0.6)
        ideal_box.move_to([4.15, 1.55, 0])
        ix = np.linspace(3.05, 5.25, 4)
        ideal_pairs = VGroup(*[
            diploid_pair(AMBER if i % 2 == 0 else TEAL, TEAL if i % 2 == 0 else AMBER, radius=0.11, gap=0.04)
            .move_to([ix[i], 1.55, 0])
            for i in range(4)
        ])
        ideal_arrows = VGroup(*[
            Arrow(ideal_pairs[i].get_bottom() + DOWN * 0.14, ideal_pairs[i].get_bottom() + DOWN * 0.85,
                  buff=0, color=OFFSPRING_GRAY, stroke_width=3.8, max_tip_length_to_length_ratio=0.35)
            for i in range(4)
        ])
        Pr = Plot(box=(2.4, 5.9, -2.0, 0.25), xr=(0, 14), yr=(0, 1),
                  xticks=[], yticks=[], stroke=2.2)
        tr_ideal = wf_traces(n_rep=6, n_gens=14, two_n=8, p0=0.5, seed=88)
        gen_r = ValueTracker(0.0)
        def mk_r(r):
            return always_redraw(lambda: VMobject(stroke_color=AMBER, stroke_width=2.8, stroke_opacity=0.85)
                                 .set_points_as_corners([Pr.pt(i, tr_ideal[r, i]) for i in range(max(2, int(gen_r.get_value()) + 1))]))
        right_curves = VGroup(*[mk_r(r) for r in range(6)])
        ne_tag = T("effective population size", size=24, color=WHITE).move_to([4.15, 2.38, 0])
        eq_spread = T("same spread", size=24, color=AMBER).next_to(Pr, DOWN, buff=0.14)

        self.play(Create(ideal_box), FadeIn(ideal_pairs), FadeIn(ne_tag), Create(ideal_arrows), Create(Pr), run_time=0.85)
        self.add(right_curves)
        self.play(gen_r.animate.set_value(14.0), FadeIn(eq_spread), run_time=2.0, rate_func=linear)
        self.finish()


# =============================================================================
# S14: Graduate — Hardy-Weinberg mismatch causes
# =============================================================================
class S14GradHw(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag_sch = scope_tag("schematic")
        corner = grad_corner_trace()

        # Small HW square at center-left
        sq = hw_square(side=2.3, center=np.array([-1.95, -0.35, 0.0]), p=P_HW)
        sq_grp = VGroup(sq.aa_big, sq.aa_sml, sq.het_tr, sq.het_bl, sq.top_bar, sq.left_bar)
        sq_lab = T("Hardy-Weinberg", size=24, color=WHITE).next_to(sq.top_bar, UP, buff=0.16)

        # Bar chart: dashed WHITE predicted (0.36, 0.48, 0.16) vs solid WHITE measured
        pred = [0.36, 0.48, 0.16]
        bxs = [1.4, 3.2, 5.0]
        y_base = -1.75
        scale_h = 5.4  # max height ~2.7 units
        baseline = Line([0.55, y_base, 0], [5.85, y_base, 0], color=TEXT, stroke_width=2.5)
        g_labs = VGroup(
            M("AA", 26, AMBER).move_to([bxs[0], y_base - 0.35, 0]),
            M("Aa", 26, TEXT).move_to([bxs[1], y_base - 0.35, 0]),
            M("aa", 26, TEAL).move_to([bxs[2], y_base - 0.35, 0]),
        )

        # Dashed predicted outlines
        pred_boxes = VGroup(*[
            DashedVMobject(
                Rectangle(width=1.05, height=pred[i] * scale_h, stroke_color=WHITE, stroke_width=2.8)
                .move_to([bxs[i], y_base + pred[i] * scale_h / 2, 0]),
                num_dashes=18,
            )
            for i in range(3)
        ])

        # Solid measured bars driven by trackers
        m_t = [ValueTracker(0.46), ValueTracker(0.28), ValueTracker(0.26)]
        def mk_mbar(i):
            return always_redraw(lambda: Rectangle(
                width=0.72, height=max(0.08, m_t[i].get_value() * scale_h),
                fill_color=WHITE, fill_opacity=0.88, stroke_width=0,
            ).move_to([bxs[i], y_base + max(0.08, m_t[i].get_value() * scale_h) / 2, 0]))
        meas_bars = VGroup(*[mk_mbar(i) for i in range(3)])

        leg_pred = T("dashed = predicted", size=22, color=WHITE).move_to([3.2, 2.55, 0])
        leg_meas = T("solid = measured", size=22, color=WHITE).move_to([3.2, 2.15, 0])

        self.add(badge, tag_sch, corner)
        self.play(FadeIn(sq_grp), FadeIn(sq_lab), Create(baseline), FadeIn(g_labs),
                  Create(pred_boxes), FadeIn(meas_bars), FadeIn(leg_pred), FadeIn(leg_meas), run_time=0.8)

        mm_tag = boxed_label("mismatch", color=WHITE, size=26, fill_opacity=0.14, pad=0.14).move_to([3.2, 1.45, 0])
        self.at("mismatch", lead=0.2)
        self.play(FadeIn(mm_tag), run_time=0.4)

        # Cause 1: mating among relatives (heterozygote deficit)
        self.at("mating among relatives", lead=0.2)
        c1 = boxed_label("mating among relatives", color=WHITE, size=24, fill_opacity=0.14, pad=0.14).move_to([3.2, 1.45, 0])
        self.play(swap(mm_tag, c1, run_time=0.5),
                  m_t[0].animate.set_value(0.46), m_t[1].animate.set_value(0.28), m_t[2].animate.set_value(0.26),
                  run_time=0.7)

        # Cause 2: mixed samples (Wahlund-like stronger homozygote excess)
        self.at("mixed samples", lead=0.2)
        c2 = boxed_label("mixed samples", color=WHITE, size=24, fill_opacity=0.14, pad=0.14).move_to([3.2, 1.45, 0])
        self.play(swap(c1, c2, run_time=0.5),
                  m_t[0].animate.set_value(0.50), m_t[1].animate.set_value(0.20), m_t[2].animate.set_value(0.30),
                  run_time=0.7)

        # Cause 3: genotyping errors (asymmetric shift)
        self.at("genotyping errors", lead=0.2)
        c3 = boxed_label("genotyping errors", color=WHITE, size=24, fill_opacity=0.14, pad=0.14).move_to([3.2, 1.45, 0])
        self.play(swap(c2, c3, run_time=0.5),
                  m_t[0].animate.set_value(0.54), m_t[1].animate.set_value(0.34), m_t[2].animate.set_value(0.12),
                  run_time=0.7)
        self.finish()


# =============================================================================
# S15: Graduate — What the method enabled (3 quick object icons)
# =============================================================================
class S15GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag_sch = scope_tag("schematic")
        corner = grad_corner_trace()

        # Dashed neutral-null icon at left-center
        null_box = RoundedRectangle(corner_radius=0.14, width=1.8, height=1.2,
                                    stroke_color=WHITE, stroke_width=2.2, fill_color=BG, fill_opacity=0.8)
        null_box.move_to([-2.4, -0.35, 0])
        null_dash = DashedLine(null_box.get_left() + RIGHT * 0.2, null_box.get_right() + LEFT * 0.2,
                               color=WHITE, stroke_width=3.5, dash_length=0.14)
        null_lab = T("neutral null", size=22, color=WHITE).next_to(null_box, DOWN, buff=0.14)
        null_icon = VGroup(null_box, null_dash, null_lab)

        self.add(badge, tag_sch, corner, null_icon)

        # 1. Genetic rescue: mixed-bead flow arrow into a bead cluster
        p1 = np.array([2.85, 1.65, 0.0])
        c1_card = RoundedRectangle(corner_radius=0.14, width=4.9, height=1.45,
                                   stroke_color=TEXT, stroke_width=2.2, fill_color=BG, fill_opacity=0.8).move_to(p1)
        rescue_cluster = bead_grid(5, 10, cols=5, radius=0.095, buff=0.055, seed=91, center=p1 + LEFT * 1.15)
        rescue_arr = Arrow(p1 + LEFT * 2.25, p1 + LEFT * 1.72, buff=0, color=AMBER, stroke_width=4.0)
        rescue_lab = T("genetic rescue", size=26, color=TEXT).move_to(p1 + RIGHT * 1.05)
        g1 = VGroup(c1_card, rescue_arr, rescue_cluster, rescue_lab)
        l1 = Arrow(null_box.get_right() + UP * 0.2, c1_card.get_left(), buff=0.1, color=OFFSPRING_GRAY, stroke_width=3.0)

        # 2. Stem-cell renewal: small ring of cell dots with neutral-gray clone patches
        p2 = np.array([2.8, -0.35, 0.0])
        c2_card = RoundedRectangle(corner_radius=0.14, width=4.6, height=1.45,
                                   stroke_color=TEXT, stroke_width=2.2, fill_color=BG, fill_opacity=0.8).move_to(p2)
        ring_center = p2 + LEFT * 1.35
        ring_dots = VGroup(*[
            Dot(ring_center + 0.42 * np.array([np.cos(a), np.sin(a), 0]),
                radius=0.10, color=(OFFSPRING_GRAY if i in (0, 1, 2, 7) else TEXT),
                stroke_color=BG, stroke_width=1.0)
            for i, a in enumerate(np.linspace(0, TAU, 8, endpoint=False))
        ])
        stem_lab = T("stem-cell renewal", size=26, color=TEXT).move_to(p2 + RIGHT * 0.72)
        g2 = VGroup(c2_card, ring_dots, stem_lab)
        l2 = Arrow(null_box.get_right(), c2_card.get_left(), buff=0.1, color=OFFSPRING_GRAY, stroke_width=3.0)

        # 3. Genome scans for selection: schematic chromosome strip with candidate region bracket
        p3 = np.array([3.20, -2.35, 0.0])
        c3_card = RoundedRectangle(corner_radius=0.14, width=5.6, height=1.55,
                                   stroke_color=TEXT, stroke_width=2.2, fill_color=BG, fill_opacity=0.8).move_to(p3)
        chrom = RoundedRectangle(corner_radius=0.12, width=1.60, height=0.26,
                                 stroke_color=TEXT, stroke_width=2.0, fill_color=OFFSPRING_GRAY, fill_opacity=0.35).move_to(p3 + [-1.45, 0.25, 0])
        cand = Rectangle(width=0.42, height=0.26, fill_color=AMBER, fill_opacity=0.95, stroke_width=0).move_to(p3 + [-1.35, 0.25, 0])
        cand_tag = T("candidate region", size=22, color=AMBER).next_to(chrom, DOWN, buff=0.14)
        scan_lab = VGroup(
            T("genome scans", size=24, color=TEXT),
            T("for selection", size=24, color=TEXT),
        ).arrange(DOWN, buff=0.06).move_to(p3 + RIGHT * 1.45)
        g3 = VGroup(c3_card, chrom, cand, cand_tag, scan_lab)
        l3 = Arrow(null_box.get_right() + DOWN * 0.2, c3_card.get_left(), buff=0.1, color=OFFSPRING_GRAY, stroke_width=3.0)

        self.at("genetic rescue", lead=0.2)
        self.play(GrowArrow(l1), FadeIn(g1, shift=RIGHT * 0.15), run_time=0.6)

        self.at("stem cell renewal", lead=0.2)
        self.play(GrowArrow(l2), FadeIn(g2, shift=RIGHT * 0.15), run_time=0.6)

        self.at("genome scans", lead=0.2)
        self.play(GrowArrow(l3), FadeIn(g3, shift=RIGHT * 0.15), run_time=0.6)

        self.wait(max(0.2, self.narration_s - self.elapsed() - 0.5))
        self.play(FadeOut(VGroup(l1, g1, l2, g2, l3, g3)), run_time=0.4)
        self.finish()


# =============================================================================
# S16: Close — Corner badge grows into full HopLadder beside opening trace
# =============================================================================
class S16Close(SpokenScene):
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
            x=-5.90,
            y_bottom=-2.45,
            spacing=1.28,
            text_w=6.8,
            hex_h=0.62,
            level_size=22,
            title_size=23,
        )

        # Opening rising AMBER trace returns on the right
        vals = hook_trace()
        P = Plot(box=(2.4, 6.2, -1.6, 1.5), xr=(0, 12), yr=(0, 1),
                 xticks=[0, 6, 12], yticks=[(0, "none"), (1, "all")],
                 xlabel="generation", ylabel="AMBER share")
        c = VMobject(stroke_color=AMBER, stroke_width=5.0)
        c.set_points_as_corners([P.pt(i, vals[i]) for i in range(len(vals))])
        dot = Dot(P.pt(12, vals[-1]), radius=0.11, color=AMBER, stroke_color=TEXT, stroke_width=1.8)
        tag_sch = scope_tag("schematic")

        self.add(badge, tag_sch)
        self.play(ReplacementTransform(badge, lad), FadeIn(P), Create(c), FadeIn(dot), run_time=0.65)

        # Rung fills on exact TASK.md cues (single-word cues: first occurrence)
        self.at("knowing", lead=0.1)
        r0 = lad.fill(0, "Small scoops vary by chance")
        self.play(FadeIn(r0, shift=RIGHT * 0.1), run_time=0.45)

        self.at("chance", lead=0.1)
        r1 = lad.fill(1, "Predict genotypes; small populations drift")
        self.play(FadeIn(r1, shift=RIGHT * 0.1), run_time=0.45)

        self.at("do", lead=0.1)
        r2 = lad.fill(2, "Compare replicates with chance's prediction")
        self.play(FadeIn(r2, shift=RIGHT * 0.1), run_time=0.45)

        self.at("you", lead=0.1)
        r3 = lad.fill(3, "Test competing explanations")
        self.play(FadeIn(r3, shift=RIGHT * 0.1), run_time=0.45)
        self.finish()


# =============================================================================
# S17: End Card (silent, word-for-word endLine from script.json)
# =============================================================================
class S17End(EndCard):
    LINE = "Knowing what chance alone would do lets you test whether something more is at work."
