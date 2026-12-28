"""Experimental Evolution, From Replays to Controls — STEMhop Methods Ladder Film.

COLOUR MAP (one colour per concept, kept across all 17 scenes):
  ANC_COL   = TEAL    (#3FB8C0)  saved starting (ancestral) lineage (flask outlines, vials, labels, plot traces)
  LOW_COL   = #F58231 (orange)   low-food lineage (flask outlines, labels, plot traces)
  USU_COL   = #A78BFA (purple)   usual-food lineage (flask outlines, labels, plot traces)
  FOOD_COL  = GOLD    (#D4A843)  food / nutrient dots (and active ladder rung / level name)
  CELL_FILL = #243040 (slate)    neutral cell body fill (identical for ALL lineages & food levels)
  DOT_COL   = #F8FAFC (white)    internal inherited dot patterns (variants differ by dots ONLY, never color)

WORLD CARRIED FROM SCENE TO SCENE:
  A schematic lab bench with Erlenmeyer flasks of neutral broth, cells carrying inherited internal
  dot patterns (0=1 dot, 1=2 dots, 2=3-dot triangle, 3=4-dot square), GOLD nutrient dots, and a
  shared generation track beneath. Corner HopLadder level badge sits in x [-6.3, -3.6], y [1.7, 3.5]
  on every spoken scene after the title card and outside the predict pause.

WHAT CHANGES IN EACH SPOKEN SCENE (computed / simulated):
  s00_g7_hook       : Seeded cells divide (4->16) along an advancing generation track; variant dot
                      patterns arise and shift share; comparison flask + "?" enter on the question.
  s02_g7_replay     : Two TEAL flasks advance with independent seeded dot patterns; 3x3 puzzle board
                      saves, shuffles, restores; dissolves into frozen vials moving to freezer shelf;
                      earliest vial thaws to a fresh flask and divides again.
  s03_hs_replicates : Hex hops Grade 7 -> High school; starting flask splits identical cell counts
                      into 3 separate flasks; 3 parallel tracks advance as cells divide independently.
  s04_hs_conditions : ORANGE ("less food", 4 GOLD dots) vs PURPLE ("usual food", 14 GOLD dots) with
                      stacked replicate icons; stacks collapse; random subsets transfer to fresh broth.
  s05_hs_selection  : Close-up ORANGE flask; seeded divisions create patterns 1-3; pattern 2 reproduces
                      faster in low food so its share rises across transfers while others persist.
  s06_hs_uses       : Bench collapses to flask icon; 3 schematic icons appear one by one (culture dish,
                      viral sample vial, flower), each cleared before the next.
  s07_col_compare   : Hex hops High school -> College; thawed TEAL ancestor & ORANGE descendant move
                      into matched-broth assay flasks (10 GOLD dots each); "earlier conditions" tags fade
                      across divisions while a small PURPLE icon waits off to the side.
  s08_col_readout   : Paired test flasks divide in sparse broth beside a live logistic Plot (no numeric
                      ticks); both curves rise from equal N0; exact crossings marked on "same cell count".
  s09_col_predict   : Enlarged Plot cycles through 2 additional computed replicate pairs (ORANGE crosses
                      first each time), then restores the representative pair under the question.
  s11_col_answer    : Representative Plot gains equal vertical brackets (net rise) and shorter ORANGE
                      horizontal duration bracket; brief matched-broth strip appears beneath.
  s12_grad_control  : Hex hops College -> Graduate; PURPLE control trace enters; full hypothetical curves
                      draw for "greater improvement" then clear and redraw for "equal improvement".
  s13_grad_drift    : 3 independent Wright-Fisher replicate draws (no advantage) drift pattern shares
                      in opposite directions; then Plot shows 3 ORANGE replicate curves crossing before
                      PURPLE control one by one.
  s14_grad_enabled  : 3 schematic icons appear one by one (saved vial, dated frozen vials, host+virus
                      dish), each cleared before the next.
  s15_close         : Corner badge expands into full HopLadder (here=3); 4 rungs fill on their cues;
                      compact bench icon replays TEAL starting vial into two separated flasks.
"""
from bp_parts import *
from bp_ladder import HopLadder, fit_width, wrap

# ------------------------------------------------------------------ Film colour map
ANC_COL = TEAL
LOW_COL = "#F58231"
USU_COL = "#A78BFA"
FOOD_COL = GOLD
CELL_FILL = "#243040"
CELL_STROKE = "#E2E8F0"
DOT_COL = "#F8FAFC"
BROTH_FILL = "#162130"
BENCH_COL = "#475569"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Save the starting population",
    "Change conditions across replicates",
    "Compare growth with ancestors",
    "Test selection against chance",
]

# ------------------------------------------------------------------ Computed logistic growth helpers
K_CAP = 100.0
N0_START = 12.0
N_TARGET = 62.0

def logistic(t, r, n0=N0_START, k=K_CAP):
    return k / (1.0 + (k / n0 - 1.0) * np.exp(-r * t))

def t_cross(r, target=N_TARGET, n0=N0_START, k=K_CAP):
    return np.log((k / n0 - 1.0) / (k / target - 1.0)) / r

# Shared rates for schematic curves (computed, unlabelled axes)
R_ANC = 0.25
R_LOW = 0.42
R_LOW_REP1 = 0.46
R_LOW_REP2 = 0.37
R_USU_NEAR_ANC = 0.27
R_USU_EQUAL = 0.41
T_MAX = 14.0

PLOT_BOX = (-1.1, 5.9, -2.15, 1.95)
BIG_PLOT_BOX = (-3.2, 5.5, -2.25, 1.85)


# ------------------------------------------------------------------ Level badge (TASK.md spec)
def level_badge(level_index):
    """Mini HopLadder in x [-6.3, -3.6], y [1.7, 3.5]. Level name to the right in GOLD bold size 32."""
    x = -5.92
    half = 0.16
    y_bot = 1.92
    sp = 0.36
    ys = [y_bot + i * sp for i in range(4)]
    rails = VGroup(
        Line([x - half, y_bot - 0.14, 0], [x - half, ys[3] + 0.34, 0], color=TEXT, stroke_width=3),
        Line([x + half, y_bot - 0.14, 0], [x + half, ys[3] + 0.34, 0], color=TEXT, stroke_width=3),
    )
    rungs = VGroup(*[
        Line([x - half, y, 0], [x + half, y, 0], color=TEXT, stroke_width=3.5)
        for y in ys
    ])
    gold_bar = Line([x - half * 0.9, ys[level_index], 0], [x + half * 0.9, ys[level_index], 0],
                    color=GOLD, stroke_width=5)
    hx = hex_mascot(0.32)
    hx.move_to([x, ys[level_index] + hx.height / 2 + 0.03, 0])
    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.22, 2.50, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.55:
        label.scale_to_fit_width(-3.55 - label.get_left()[0])

    for m in (rails, rungs, gold_bar, hx):
        m.layout_ok = True

    g = VGroup(rails, rungs, gold_bar, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold_bar = gold_bar
    g.hex = hx
    g.label = label
    g.ys = ys
    g.bx = x
    g.half = half
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hex arcs up one rung, gold bar slides, level name fades out then new fades in (zero overlap)."""
    target_y = badge.ys[new_level]
    new_lab = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_lab.move_to([badge.bx + badge.half + 0.22, 2.50, 0], aligned_edge=LEFT)
    if new_lab.get_right()[0] > -3.55:
        new_lab.scale_to_fit_width(-3.55 - new_lab.get_left()[0])
    center = badge.get_center().copy()
    old_lab = badge.label
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to([badge.bx, target_y + badge.hex.height / 2 + 0.03, 0]),
        badge.gold_bar.animate.move_to([badge.bx, target_y, 0]),
        FadeOut(old_lab),
        run_time=run_time * 0.55,
        rate_func=smooth,
    )
    scene.remove(old_lab)
    badge.remove(old_lab)
    scene.play(FadeIn(new_lab), run_time=run_time * 0.45)
    badge.add(new_lab)
    badge.label = new_lab
    scene.play(
        badge.animate.scale(1.10, about_point=center),
        rate_func=there_and_back,
        run_time=0.20,
    )


# ------------------------------------------------------------------ Cells & dot patterns
def make_cell(pattern=0, radius=0.17):
    """Neutral cell body with internal dot pattern ONLY (never recolored)."""
    body = Circle(
        radius=radius,
        fill_color=CELL_FILL,
        fill_opacity=1.0,
        stroke_color=CELL_STROKE,
        stroke_width=2.2,
    )
    dr = max(0.032, radius * 0.22)
    off = radius * 0.42
    if pattern == 0:
        pts = [(0, 0)]
    elif pattern == 1:
        pts = [(-off * 0.85, 0), (off * 0.85, 0)]
    elif pattern == 2:
        pts = [(0, off * 0.9), (-off * 0.82, -off * 0.58), (off * 0.82, -off * 0.58)]
    else:
        pts = [(-off * 0.72, off * 0.72), (off * 0.72, off * 0.72),
               (-off * 0.72, -off * 0.72), (off * 0.72, -off * 0.72)]
    dots = VGroup(*[Dot([x, y, 0], radius=dr, color=DOT_COL) for x, y in pts])
    g = VGroup(body, dots)
    g.pattern = pattern
    g.body = body
    g.dots = dots
    for m in g.family_members_with_points():
        m.layout_ok = True
    return g


def _sample_positions(n, box, seed=0, min_dist=0.38):
    """Deterministic positions inside box=(xmin, xmax, ymin, ymax) avoiding overlap."""
    rng = np.random.default_rng(seed)
    x0, x1, y0, y1 = box
    pts = []
    for _ in range(n * 40):
        if len(pts) >= n:
            break
        p = np.array([rng.uniform(x0, x1), rng.uniform(y0, y1), 0.0])
        if all(np.linalg.norm(p - q) >= min_dist for q in pts):
            pts.append(p)
    while len(pts) < n:
        idx = len(pts)
        cols = max(2, int(np.ceil(np.sqrt(n * (x1 - x0) / max(y1 - y0, 0.1)))))
        rows = max(1, int(np.ceil(n / cols)))
        c, r = idx % cols, idx // cols
        px = x0 + (c + 0.5) * (x1 - x0) / cols
        py = y0 + (r + 0.5) * (y1 - y0) / rows
        pts.append(np.array([px, py, 0.0]))
    return pts


def populate_flask(flask, patterns, seed=1, radius=0.16):
    """Create neutral cell mobjects with given dot patterns inside a flask's broth box."""
    box = flask.cell_box
    pts = _sample_positions(len(patterns), box, seed=seed, min_dist=radius * 2.25)
    cells = VGroup()
    for pat, p in zip(patterns, pts):
        c = make_cell(pat, radius=radius).move_to(p)
        cells.add(c)
    return cells


# ------------------------------------------------------------------ Schematic Flask & Vial
def make_flask(w=3.2, h=4.1, color=ANC_COL, n_food=8, seed=10, broth_frac=0.60, at=ORIGIN):
    """Erlenmeyer flask with crisp lineage-colored outline, dark neutral broth, and GOLD nutrient dots."""
    hw = w / 2.0
    nw = w * 0.21
    y_bot = -h / 2.0
    y_top = h / 2.0
    y_shoulder = y_bot + h * 0.68
    y_broth = y_bot + h * 0.68 * broth_frac

    pts = [
        np.array([-nw, y_top, 0]),
        np.array([-nw, y_shoulder, 0]),
        np.array([-hw, y_bot + 0.28, 0]),
        np.array([-hw + 0.28, y_bot, 0]),
        np.array([hw - 0.28, y_bot, 0]),
        np.array([hw, y_bot + 0.28, 0]),
        np.array([nw, y_shoulder, 0]),
        np.array([nw, y_top, 0]),
    ]
    outline = VMobject(stroke_color=color, stroke_width=4.8, fill_color=BROTH_FILL, fill_opacity=0.88)
    outline.set_points_as_corners(pts)
    lip = Line([-nw - 0.12, y_top, 0], [nw + 0.12, y_top, 0], color=color, stroke_width=5.5)

    # Broth trapezoid polygon inside outline
    frac = (y_broth - (y_bot + 0.28)) / max(y_shoulder - (y_bot + 0.28), 1e-4)
    frac = float(np.clip(frac, 0.0, 1.0))
    bw_top = hw * (1 - frac) + nw * frac - 0.07
    broth = Polygon(
        np.array([-bw_top, y_broth, 0]),
        np.array([-hw + 0.07, y_bot + 0.28, 0]),
        np.array([-hw + 0.30, y_bot + 0.07, 0]),
        np.array([hw - 0.30, y_bot + 0.07, 0]),
        np.array([hw - 0.07, y_bot + 0.28, 0]),
        np.array([bw_top, y_broth, 0]),
        fill_color="#1B2A3E",
        fill_opacity=0.95,
        stroke_color=color,
        stroke_width=1.8,
        stroke_opacity=0.65,
    )

    cell_box_local = (
        -(bw_top - 0.26),
        (bw_top - 0.26),
        y_bot + 0.36,
        y_broth - 0.26,
    )
    food_pts = _sample_positions(n_food, (
        -(bw_top - 0.18), (bw_top - 0.18), y_bot + 0.24, y_broth - 0.14
    ), seed=seed + 100, min_dist=0.28) if n_food > 0 else []
    food = VGroup(*[Dot(p, radius=0.058, color=FOOD_COL) for p in food_pts])
    for m in food:
        m.layout_ok = True

    g = VGroup(outline, broth, food, lip)
    g.move_to(at)
    shift = g.get_center() - ORIGIN
    # Recompute cell_box in world coords after move_to
    b0 = broth.get_center()
    bx_half = max(0.35, bw_top - 0.28)
    by_min = g.get_bottom()[1] + 0.34
    by_max = broth.get_top()[1] - 0.26
    g.cell_box = (b0[0] - bx_half, b0[0] + bx_half, by_min, by_max)
    g.outline = outline
    g.broth = broth
    g.food = food
    g.lip = lip
    g.lineage_color = color
    for m in (outline, broth, lip):
        m.layout_ok = True
    return g


def make_stacked_flasks(w=2.4, h=3.0, color=LOW_COL, at=ORIGIN):
    """Compact stack of 2 outline flasks tucked behind a representative flask to show other replicates."""
    backs = VGroup()
    for dx, dy in [(0.34, 0.24), (0.17, 0.12)]:
        f = make_flask(w=w, h=h, color=color, n_food=0, broth_frac=0.55, at=np.array(at) + np.array([dx, dy, 0]))
        f.broth.set_opacity(0.25)
        f.outline.set_stroke(opacity=0.65, width=3.2)
        f.lip.set_stroke(opacity=0.65, width=3.5)
        backs.add(f)
    return backs


def make_vial(w=0.62, h=1.22, color=ANC_COL, patterns=(0, 0, 0), label=None, at=ORIGIN):
    """Small frozen sample vial with cap and non-dividing cells inside."""
    body = RoundedRectangle(
        corner_radius=0.10, width=w, height=h * 0.80,
        stroke_color=color, stroke_width=3.2,
        fill_color=BROTH_FILL, fill_opacity=0.95,
    )
    cap = RoundedRectangle(
        corner_radius=0.05, width=w * 1.12, height=h * 0.22,
        stroke_color=color, stroke_width=2.8,
        fill_color=color, fill_opacity=0.35,
    ).next_to(body, UP, buff=0.0)
    cells = VGroup()
    n = len(patterns)
    for i, pat in enumerate(patterns):
        dy = -0.22 + i * (0.44 / max(n - 1, 1)) if n > 1 else 0
        dx = 0.08 * (1 if i % 2 else -1) if n > 1 else 0
        cells.add(make_cell(pat, radius=0.085).move_to(body.get_center() + np.array([dx, dy, 0])))
    g = VGroup(body, cap, cells)
    if label:
        lab = T(label, size=22, color=TEXT).next_to(body, DOWN, buff=0.10)
        g.add(lab)
        g.label = lab
    g.move_to(at)
    g.body = body
    g.cap = cap
    g.cells = cells
    for m in (body, cap):
        m.layout_ok = True
    return g


def make_bench(y=-2.35, x0=-6.1, x1=6.1):
    """Schematic lab bench horizontal bar."""
    ln = Line([x0, y, 0], [x1, y, 0], color=BENCH_COL, stroke_width=6)
    ln.layout_ok = True
    return ln


def make_gen_track(x0=-4.6, x1=4.6, y=-2.85, tracker=None, n_ticks=6, label="generations"):
    """Horizontal generation scrubber track with sliding GOLD marker."""
    line = Line([x0, y, 0], [x1, y, 0], color=TEXT, stroke_width=3.5)
    ticks = VGroup(*[
        Line([x0 + i * (x1 - x0) / (n_ticks - 1), y - 0.10, 0],
             [x0 + i * (x1 - x0) / (n_ticks - 1), y + 0.10, 0],
             color=TEXT, stroke_width=2.8)
        for i in range(n_ticks)
    ])
    lab = T(label, size=24, color=TEXT).next_to(line, DOWN, buff=0.18)
    g = VGroup(line, ticks, lab)
    if tracker is not None:
        dot = always_redraw(lambda: Triangle(
            fill_color=GOLD, fill_opacity=1.0, stroke_color=TEXT, stroke_width=1.8
        ).scale(0.14).rotate(PI).move_to(
            [x0 + float(np.clip(tracker.get_value(), 0, 1)) * (x1 - x0), y + 0.16, 0]
        ))
        g.add(dot)
        g.marker = dot
    g.x0, g.x1, g.y = x0, x1, y
    return g


def _divide_step(scene, cells, flask, new_patterns, seed=1, radius=0.16, run_time=0.85):
    """Animate cells inside a flask dividing into `new_patterns` at fresh seeded positions."""
    pts = _sample_positions(len(new_patterns), flask.cell_box, seed=seed, min_dist=radius * 2.15)
    new_cells = VGroup(*[make_cell(p, radius=radius).move_to(pt) for p, pt in zip(new_patterns, pts)])
    # Match each new cell to a parent position for visual split motion
    anims = []
    old_list = list(cells)
    for i, nc in enumerate(new_cells):
        parent = old_list[i % len(old_list)]
        nc_start = nc.copy().move_to(parent.get_center()).scale(0.75)
        anims.append(TransformFromCopy(nc_start, nc))
    scene.play(
        *[FadeOut(c, run_time=run_time * 0.35) for c in cells],
        *anims,
        run_time=run_time,
    )
    scene.remove(*cells)
    return new_cells


def _divide_lineage(scene, cells, flask, mults, seed=1, radius=0.16, run_time=0.85):
    """Each cell becomes mults[i] daughters that keep the parent's dot pattern exactly."""
    pats, parents = [], []
    for i, c in enumerate(cells):
        for _ in range(mults[i]):
            pats.append(c.pattern)
            parents.append(c)
    pts = _sample_positions(len(pats), flask.cell_box, seed=seed, min_dist=radius * 2.15)
    new_cells = VGroup(*[make_cell(p, radius=radius).move_to(pt) for p, pt in zip(pats, pts)])
    anims = []
    for nc, par in zip(new_cells, parents):
        nc_start = nc.copy().move_to(par.get_center()).scale(0.75)
        anims.append(TransformFromCopy(nc_start, nc))
    scene.play(*[FadeOut(c, run_time=run_time * 0.35) for c in cells], *anims, run_time=run_time)
    scene.remove(*cells)
    return new_cells


def _schematic_tag():
    t = T("schematic", size=24, color=TEXT)
    return t.move_to([FRAME_X - 0.2 - t.width / 2, -FRAME_Y + 0.3 + t.height / 2, 0])


def make_growth_plot(box=PLOT_BOX):
    """Standard schematic growth plot: no numerical ticks, x='time', y='cell count'."""
    P = Plot(
        box=box,
        xr=(0, T_MAX),
        yr=(0, K_CAP),
        xticks=(),
        yticks=(),
        xlabel="time",
        ylabel="cell count",
        color=TEXT,
        size=24,
        label_size=26,
        stroke=3.5,
    )
    a, b = P.pt(0, N_TARGET), P.pt(T_MAX, N_TARGET)
    ln = DashedLine(a, b, color=TEXT, stroke_width=3, dash_length=0.14)
    lbl = T("same cell count", size=24, color=TEXT).move_to(P.pt(0.28, N_TARGET) + UP * 0.24, aligned_edge=LEFT)
    target = VGroup(ln, lbl)
    return P, target


# ------------------------------------------------------------------ S00 Hook
class S00G7Hook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        bench = make_bench(y=-1.95)
        tag = _schematic_tag()

        # Left half: large TEAL-outlined starting flask with dividing neutral cells
        f_start = make_flask(w=3.0, h=3.3, color=ANC_COL, n_food=8, seed=1, at=[-3.35, -0.25, 0])
        cells = populate_flask(f_start, [0, 0, 0, 0], seed=2, radius=0.17)
        prog = ValueTracker(0.05)
        track = make_gen_track(-4.95, -1.75, -2.55, tracker=prog, n_ticks=5, label="generations")
        title = T("Experimental evolution", size=38, color=GOLD, weight=BOLD).move_to([0.95, 2.72, 0])

        self.add(badge, bench, f_start, cells, track, tag)

        # On 'Experimental evolution', fade in large phone-readable title label
        self.at("experimental evolution")
        self.play(FadeIn(title, shift=DOWN * 0.12), run_time=0.55)
        # Cells divide along the generation track; one occasionally passes a new dot pattern
        cells = _divide_step(self, cells, f_start, [0, 0, 0, 0, 1, 0, 0], seed=3, radius=0.155, run_time=0.9)
        self.play(prog.animate.set_value(0.45), run_time=0.75, rate_func=linear)
        cells = _divide_step(self, cells, f_start, [0, 0, 1, 1, 0, 2, 0, 1, 0, 0], seed=4, radius=0.145, run_time=0.9)
        self.play(prog.animate.set_value(0.90), run_time=0.75, rate_func=linear)

        # On 'a condition you set', clean split arrow to right half revealing two comparison flasks
        self.at("a condition you set")
        f_low = make_flask(w=2.3, h=3.0, color=LOW_COL, n_food=4, seed=21, at=[1.40, -0.40, 0])
        f_usu = make_flask(w=2.3, h=3.0, color=USU_COL, n_food=13, seed=22, at=[4.55, -0.40, 0])
        c_low = populate_flask(f_low, [0, 0, 1, 0, 2, 0], seed=23, radius=0.13)
        c_usu = populate_flask(f_usu, [0, 0, 1, 0, 2, 0], seed=24, radius=0.13)
        l_low = T("low food", size=26, color=LOW_COL, weight=BOLD).next_to(f_low, UP, buff=0.14)
        l_usu = T("usual food", size=26, color=USU_COL, weight=BOLD).next_to(f_usu, UP, buff=0.14)

        split_trunk = Line([-1.82, -0.25, 0], [-0.95, -0.25, 0], color=TEXT, stroke_width=4)
        split_up = Arrow([-0.95, -0.25, 0], [0.18, 0.25, 0], color=LOW_COL, stroke_width=4, buff=0.04, max_tip_length_to_length_ratio=0.22)
        split_dn = Arrow([-0.95, -0.25, 0], [0.18, -0.75, 0], color=USU_COL, stroke_width=4, buff=0.04, max_tip_length_to_length_ratio=0.22)
        split_arr = VGroup(split_trunk, split_up, split_dn)

        self.play(
            Create(split_arr),
            FadeIn(f_low, shift=RIGHT * 0.2), FadeIn(c_low), FadeIn(l_low),
            FadeIn(f_usu, shift=RIGHT * 0.2), FadeIn(c_usu), FadeIn(l_usu),
            run_time=0.95,
        )

        # On 'or just chance and lab life?', bold '?' between them and 'condition or chance?' below
        self.at("or just chance and lab life")
        qmark = T("?", size=64, color=GOLD, weight=BOLD).move_to([2.97, -0.35, 0])
        qlabel = T("condition or chance?", size=30, color=GOLD, weight=BOLD).move_to([2.97, -2.55, 0])
        self.play(FadeIn(qmark, scale=0.75), FadeIn(qlabel, shift=UP * 0.12), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S01 Title
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Experimental Evolution, From Replays to Controls"


# ------------------------------------------------------------------ S02 Replay
class S02G7Replay(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        bench = make_bench(y=-1.42)
        tag = _schematic_tag()

        # Left third: TEAL-outlined starting flask sitting above the generation track
        f_start = make_flask(w=2.45, h=2.95, color=ANC_COL, n_food=7, seed=10, at=[-4.15, 0.08, 0])
        c_start = populate_flask(f_start, [0, 0, 0, 0, 0, 0], seed=12, radius=0.145)
        prog = ValueTracker(0.05)
        track = make_gen_track(-4.15, 4.15, -1.85, tracker=prog, n_ticks=6, label="")

        # Freezer shelf beneath the track (clean & uncrowded, no save-game analogy)
        shelf = RoundedRectangle(
            corner_radius=0.10, width=7.5, height=1.06,
            stroke_color=ANC_COL, stroke_width=3, fill_color="#0F2230", fill_opacity=0.90,
        ).move_to([0.45, -2.82, 0])
        # Simple frost icon (3 crossed lines) + label
        frost = VGroup(*[
            Line(
                [-0.22 * np.cos(a), -0.22 * np.sin(a), 0],
                [0.22 * np.cos(a), 0.22 * np.sin(a), 0],
                color=ANC_COL, stroke_width=3,
            )
            for a in (0, PI / 3, 2 * PI / 3)
        ]).move_to([-4.68, -2.62, 0])
        shelf_lbl = T("frozen\nancestors", size=22, color=ANC_COL, weight=BOLD, line_spacing=0.85).move_to([-4.68, -3.14, 0])
        shelf_lbl.move_to([-4.68, -3.08, 0])
        frost.move_to([-4.68, -2.44, 0])

        # Faint empty vial outlines further right on the shelf suggesting later saved points are possible
        ghost_vials = VGroup()
        for gx in (-0.45, 1.30, 3.05):
            gb = RoundedRectangle(
                corner_radius=0.08, width=0.52, height=0.72,
                stroke_color=ANC_COL, stroke_width=2, stroke_opacity=0.28, fill_opacity=0.0,
            ).move_to([gx, -2.86, 0])
            gc = RoundedRectangle(
                corner_radius=0.04, width=0.58, height=0.16,
                stroke_color=ANC_COL, stroke_width=1.8, stroke_opacity=0.28, fill_opacity=0.0,
            ).next_to(gb, UP, buff=0.0)
            ghost_vials.add(VGroup(gb, gc))

        self.add(badge, bench, f_start, c_start, track, shelf, frost, shelf_lbl, ghost_vials, tag)

        # Beat 1: freeze samples of starting cells right away (cells motionless inside frozen vial)
        self.at("freeze samples of the starting cells right away")
        v1 = make_vial(w=0.54, h=0.88, color=ANC_COL, patterns=(0, 0, 0), at=f_start.get_center() + DOWN * 0.25)
        self.play(FadeIn(v1, scale=0.75), run_time=0.45)
        self.play(v1.animate.move_to([-2.25, -2.82, 0]), run_time=0.95, rate_func=smooth)

        # Advance generation track rightward to a later descendant flask (shifted dot patterns)
        f_desc = make_flask(w=2.45, h=2.95, color=ANC_COL, n_food=7, seed=18, at=[4.25, 0.08, 0])
        c_desc = populate_flask(f_desc, [0, 1, 2, 1, 2, 0, 2, 1], seed=19, radius=0.135)
        l_desc = T("descendants", size=24, color=TEXT, weight=BOLD).next_to(f_desc, UP, buff=0.12)
        self.play(
            prog.animate.set_value(0.95),
            FadeIn(f_desc, shift=RIGHT * 0.25),
            FadeIn(c_desc),
            FadeIn(l_desc),
            run_time=1.35,
            rate_func=smooth,
        )

        # Beat 2: thaw those ancestors into a fresh TEAL-outlined flask beside the descendant flask
        self.at("thaw those ancestors")
        f_anc = make_flask(w=2.45, h=2.95, color=ANC_COL, n_food=7, seed=20, at=[0.85, 0.08, 0])
        l_anc = T("ancestors", size=24, color=ANC_COL, weight=BOLD).next_to(f_anc, UP, buff=0.12)
        thawed = v1.copy()
        self.play(
            FadeIn(f_anc), FadeIn(l_anc),
            thawed.animate.move_to(f_anc.get_center() + DOWN * 0.25),
            run_time=0.85,
            rate_func=smooth,
        )
        c_anc = populate_flask(f_anc, [0, 0, 0, 0], seed=21, radius=0.145)
        self.play(ReplacementTransform(thawed, c_anc), run_time=0.4)

        # Beat 3: compare them directly with their descendants (living dividing cells in both)
        self.at("compare them directly with their descendants")
        br_l = Line([-0.25, 1.98, 0], [-0.25, 2.15, 0], color=GOLD, stroke_width=3.5)
        br_r = Line([5.35, 1.98, 0], [5.35, 2.15, 0], color=GOLD, stroke_width=3.5)
        br_h = Line([-0.25, 2.15, 0], [5.35, 2.15, 0], color=GOLD, stroke_width=3.5)
        br_lbl = T("ancestors vs. descendants", size=28, color=GOLD, weight=BOLD).move_to([2.55, 2.52, 0])
        self.play(Create(br_l), Create(br_r), Create(br_h), FadeIn(br_lbl), run_time=0.55)

        c_anc = _divide_step(self, c_anc, f_anc, [0, 0, 0, 0, 0, 0], seed=22, radius=0.14, run_time=0.75)
        c_desc = _divide_step(self, c_desc, f_desc, [0, 1, 2, 1, 2, 2, 0, 1, 2, 1], seed=23, radius=0.13, run_time=0.75)
        self.finish()


# ------------------------------------------------------------------ S03 Replicates
class S03HsReplicates(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        bench = make_bench(y=-1.75)
        start_f = make_flask(w=2.8, h=3.5, color=ANC_COL, n_food=8, seed=30, at=[0, 0.25, 0])
        start_c = populate_flask(start_f, [0, 0, 0, 0, 0, 0], seed=31, radius=0.15)
        tag = _schematic_tag()
        self.add(badge, bench, start_f, start_c, tag)

        # Exact TASK.md cue: hop Grade 7 -> High school on "start several separate"
        self.at("start several separate")
        hop_badge(self, badge, 1, run_time=0.6)

        # Split identical starting cell counts into 3 separate matching flasks
        xs = [-4.0, 0.0, 4.0]
        reps = VGroup(*[make_flask(w=2.55, h=2.85, color=ANC_COL, n_food=8, seed=32 + i, at=[x, -0.32, 0]) for i, x in enumerate(xs)])
        rep_cells = [populate_flask(reps[i], [0, 0, 0, 0], seed=40 + i, radius=0.145) for i in range(3)]
        y_bar = 1.50
        self.play(
            start_f.animate.scale(0.45).move_to([0.0, 2.66, 0]),
            start_c.animate.scale(0.45).move_to([0.0, 2.39, 0]),
            run_time=0.65,
        )
        stem = Line([0.0, 1.85, 0], [0.0, y_bar, 0], color=ANC_COL, stroke_width=3.5)
        bar = Line([xs[0], y_bar, 0], [xs[2], y_bar, 0], color=ANC_COL, stroke_width=3.5)
        drops = VGroup(*[
            Arrow([x, y_bar + 0.02, 0], [x, 1.12, 0], color=ANC_COL, stroke_width=3.5, buff=0.02, max_tip_length_to_length_ratio=0.35)
            for x in xs
        ])
        arrows = VGroup(stem, bar, drops)
        self.play(
            *[FadeIn(r) for r in reps],
            Create(stem),
            Create(bar),
            *[Create(d) for d in drops],
            run_time=0.75,
        )
        # Route cell copies down the manifold and straight into each flask neck
        travel_anims = []
        travel_copies = []
        for i, x in enumerate(xs):
            path = VMobject()
            path.set_points_as_corners([
                np.array([0.0, 1.86, 0]),
                np.array([0.0, y_bar, 0]),
                np.array([x, y_bar, 0]),
                np.array([x, 1.10, 0]),
                np.array([x, -0.55, 0]),
            ])
            cp = make_cell(0, radius=0.13).move_to([0.0, 1.86, 0])
            travel_copies.append(cp)
            travel_anims.append(MoveAlongPath(cp, path, rate_func=smooth))
        self.add(*travel_copies)
        self.play(*travel_anims, run_time=0.75)
        self.play(
            *[FadeOut(cp) for cp in travel_copies],
            *[FadeIn(rc) for rc in rep_cells],
            run_time=0.35,
        )
        self.remove(*travel_copies)

        self.at("replicate populations")
        rep_lbl = T("replicate populations", size=30, color=TEXT, weight=BOLD).move_to([0.0, -3.22, 0])
        self.play(FadeOut(arrows), FadeOut(start_f), FadeOut(start_c), FadeIn(rep_lbl), run_time=0.5)

        # Parallel generation tracks beneath each flask
        progs = [ValueTracker(0.05) for _ in range(3)]
        tracks = VGroup(*[
            make_gen_track(x - 1.25, x + 1.25, -2.25, tracker=progs[i], n_ticks=4, label="")
            for i, x in enumerate(xs)
        ])
        self.play(FadeIn(tracks), run_time=0.4)

        self.at("separate groups")
        # Independent divisions (no arrows between replicates)
        rep_cells[0] = _divide_step(self, rep_cells[0], reps[0], [0, 0, 1, 1, 0, 0, 1, 0], seed=50, radius=0.13, run_time=0.8)
        rep_cells[1] = _divide_step(self, rep_cells[1], reps[1], [0, 0, 0, 2, 0, 2, 0, 0], seed=51, radius=0.13, run_time=0.8)
        rep_cells[2] = _divide_step(self, rep_cells[2], reps[2], [0, 0, 0, 0, 3, 0, 0, 0], seed=52, radius=0.13, run_time=0.8)
        self.play(*[p.animate.set_value(0.55) for p in progs], run_time=0.65, rate_func=linear)

        self.at("evolution repeats")
        rep_cells[0] = _divide_step(self, rep_cells[0], reps[0], [1, 1, 0, 1, 1, 0, 1, 0, 1, 0], seed=53, radius=0.12, run_time=0.8)
        rep_cells[1] = _divide_step(self, rep_cells[1], reps[1], [0, 2, 2, 0, 2, 0, 2, 0, 2, 0], seed=54, radius=0.12, run_time=0.8)
        rep_cells[2] = _divide_step(self, rep_cells[2], reps[2], [0, 0, 3, 0, 3, 0, 0, 3, 0, 0], seed=55, radius=0.12, run_time=0.8)
        self.play(*[p.animate.set_value(0.95) for p in progs], run_time=0.65, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ S04 Conditions & Transfer
class S04HsConditions(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        bench = make_bench(y=-1.95)
        f_low = make_flask(w=2.9, h=3.6, color=LOW_COL, n_food=4, seed=60, at=[-2.5, -0.05, 0])
        f_usu = make_flask(w=2.9, h=3.6, color=USU_COL, n_food=14, seed=61, at=[2.5, -0.05, 0])
        s_low = make_stacked_flasks(w=2.6, h=3.2, color=LOW_COL, at=[-2.5, -0.05, 0])
        s_usu = make_stacked_flasks(w=2.6, h=3.2, color=USU_COL, at=[2.5, -0.05, 0])
        c_low = populate_flask(f_low, [0, 0, 0, 0, 0, 0], seed=62, radius=0.15)
        c_usu = populate_flask(f_usu, [0, 0, 0, 0, 0, 0], seed=63, radius=0.15)
        lbl_low = T("less food", size=30, color=LOW_COL, weight=BOLD).next_to(f_low, UP, buff=0.16)
        lbl_usu = T("usual food", size=30, color=USU_COL, weight=BOLD).next_to(f_usu, UP, buff=0.16)
        prog = ValueTracker(0.1)
        track = make_gen_track(-4.2, 4.2, -2.55, tracker=prog, n_ticks=6, label="shared generation")
        tag = _schematic_tag()

        self.add(badge, bench, s_low, s_usu, f_low, f_usu, c_low, c_usu, lbl_low, lbl_usu, track, tag)

        # Beat 1: grow with less food vs usual amount
        self.at("less food")
        c_low = _divide_step(self, c_low, f_low, [0, 0, 0, 0, 0, 0, 0, 0], seed=64, radius=0.14, run_time=0.8)
        c_usu = _divide_step(self, c_usu, f_usu, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], seed=65, radius=0.14, run_time=0.8)
        self.play(prog.animate.set_value(0.45), run_time=0.8, rate_func=linear)

        # Beat 2: changing only the food
        self.at("changing only")
        food_note = T("food dots = nutrient amount", size=24, color=FOOD_COL).move_to([0.0, 2.75, 0])
        self.play(
            FadeIn(food_note),
            *[Indicate(d, color=FOOD_COL, scale_factor=1.5) for d in f_low.food],
            *[Indicate(d, color=FOOD_COL, scale_factor=1.5) for d in f_usu.food],
            run_time=1.0,
        )
        self.play(prog.animate.set_value(0.65), run_time=0.7, rate_func=linear)

        # Collapse replicate stacks before transfer
        self.at("transfer")
        self.play(FadeOut(s_low), FadeOut(s_usu), FadeOut(food_note), run_time=0.4)
        # Both pairs go LEFT-TO-RIGHT (old on left, fresh on right) matching the shared generation track
        f_low_new = make_flask(w=2.05, h=2.75, color=LOW_COL, n_food=4, seed=70, at=[-1.75, -0.52, 0])
        f_usu_new = make_flask(w=2.05, h=2.75, color=USU_COL, n_food=14, seed=71, at=[4.35, -0.52, 0])
        self.play(
            VGroup(f_low, c_low).animate.scale(0.76).move_to([-4.35, -0.52, 0]),
            lbl_low.animate.move_to([-2.75, 2.02, 0]),
            VGroup(f_usu, c_usu).animate.scale(0.76).move_to([1.75, -0.52, 0]),
            lbl_usu.animate.move_to([3.05, 2.02, 0]),
            FadeIn(f_low_new, shift=RIGHT * 0.15),
            FadeIn(f_usu_new, shift=RIGHT * 0.15),
            run_time=0.75,
        )
        # Arched transfer arrows over the flask necks (left-to-right for both lineages)
        low_neck_old = np.array([-4.35, 0.92, 0])
        low_neck_new = np.array([-1.75, 0.92, 0])
        low_arch_pts = [
            np.array([-4.35, 0.92, 0]),
            np.array([-4.35, 1.48, 0]),
            np.array([-1.75, 1.48, 0]),
            np.array([-1.75, 0.92, 0]),
        ]
        usu_neck_old = np.array([1.75, 0.92, 0])
        usu_neck_new = np.array([4.35, 0.92, 0])
        usu_arch_pts = [
            np.array([1.75, 0.92, 0]),
            np.array([1.75, 1.48, 0]),
            np.array([4.35, 1.48, 0]),
            np.array([4.35, 0.92, 0]),
        ]
        low_pipe = VMobject(stroke_color=LOW_COL, stroke_width=4.0)
        low_pipe.set_points_as_corners(low_arch_pts[:-1])
        low_tip = Arrow(low_arch_pts[-2], low_neck_new, color=LOW_COL, stroke_width=4.0, buff=0.02, max_tip_length_to_length_ratio=0.32)
        usu_pipe = VMobject(stroke_color=USU_COL, stroke_width=4.0)
        usu_pipe.set_points_as_corners(usu_arch_pts[:-1])
        usu_tip = Arrow(usu_arch_pts[-2], usu_neck_new, color=USU_COL, stroke_width=4.0, buff=0.02, max_tip_length_to_length_ratio=0.32)
        low_xfer = VGroup(low_pipe, low_tip)
        usu_xfer = VGroup(usu_pipe, usu_tip)
        low_xfer.layout_ok = True
        usu_xfer.layout_ok = True

        self.play(Create(low_pipe), Create(low_tip), run_time=0.35)
        # Random small sample transferred UP through old neck, OVER arch, DOWN into fresh broth
        rng = np.random.default_rng(7)
        idx_l = rng.choice(len(c_low), size=3, replace=False)
        idx_u = rng.choice(len(c_usu), size=3, replace=False)
        pts_l = _sample_positions(3, f_low_new.cell_box, seed=72, min_dist=0.32)
        pts_u = _sample_positions(3, f_usu_new.cell_box, seed=73, min_dist=0.32)
        copies_l = VGroup(*[c_low[int(i)].copy() for i in idx_l])
        copies_u = VGroup(*[c_usu[int(i)].copy() for i in idx_u])
        anims_l = []
        for cp, p_end in zip(copies_l, pts_l):
            pth = VMobject()
            pth.set_points_as_corners([cp.get_center(), low_neck_old, low_arch_pts[1], low_arch_pts[2], low_neck_new, p_end])
            anims_l.append(MoveAlongPath(cp, pth, rate_func=smooth))
        self.add(*copies_l)
        self.play(*anims_l, run_time=0.9)

        self.play(Create(usu_pipe), Create(usu_tip), run_time=0.35)
        anims_u = []
        for cp, p_end in zip(copies_u, pts_u):
            pth = VMobject()
            pth.set_points_as_corners([cp.get_center(), usu_neck_old, usu_arch_pts[1], usu_arch_pts[2], usu_neck_new, p_end])
            anims_u.append(MoveAlongPath(cp, pth, rate_func=smooth))
        self.add(*copies_u)
        self.play(*anims_u, run_time=0.9)

        # Fade transfer tubes once samples arrive, then let transferred cells divide in fresh broth
        self.play(FadeOut(low_xfer), FadeOut(usu_xfer), run_time=0.25)
        copies_l = _divide_step(self, copies_l, f_low_new, [0, 0, 0, 0, 0, 0], seed=74, radius=0.115, run_time=0.75)
        copies_u = _divide_step(self, copies_u, f_usu_new, [0, 0, 0, 0, 0, 0, 0], seed=75, radius=0.115, run_time=0.75)
        self.play(prog.animate.set_value(0.95), run_time=0.55, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ S05 Natural Selection
class S05HsSelection(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        bench = make_bench(y=-2.15)
        flask = make_flask(w=4.3, h=4.5, color=LOW_COL, n_food=5, seed=80, at=[-0.25, 0.12, 0])
        cells = populate_flask(flask, [0, 2, 0, 1, 0], seed=81, radius=0.19)
        prog = ValueTracker(0.05)
        track = make_gen_track(-3.8, 3.2, -2.68, tracker=prog, n_ticks=5, label="transfer")
        hdr = T("possible outcome", size=28, color=LOW_COL, weight=BOLD).move_to([0.2, 2.82, 0])
        tag = _schematic_tag()

        self.add(badge, bench, flask, cells, track, hdr, tag)

        # On 'a random inherited trait', dividing cells randomly carry a distinct dot pattern (neutral fill)
        self.at("a random inherited trait")
        self.play(*[cells[i].animate.scale(1.3) for i in (1, 3)], rate_func=there_and_back, run_time=0.5)
        cells = _divide_lineage(self, cells, flask, [1 + 1] * 5, seed=82, radius=0.18, run_time=0.95)
        self.play(prog.animate.set_value(0.28), run_time=0.45, rate_func=linear)

        # On 'helps cells reproduce in low food', pattern-2 variant divides more across a transfer step
        self.at("helps cells reproduce in low food")
        cells = _divide_lineage(self, cells, flask, [2 if c.pattern == 2 else (2 if i == 0 else 1) for i, c in enumerate(cells)], seed=84, radius=0.165, run_time=1.0)
        self.play(prog.animate.set_value(0.62), run_time=0.75, rate_func=linear)

        # On 'natural selection lets it spread', variant spreads and single clean label appears
        self.at("natural selection lets it spread")
        cells = _divide_lineage(self, cells, flask, [2 if c.pattern == 2 else 1 for c in cells], seed=85, radius=0.14, run_time=0.85)
        ns_lbl = T("natural selection", size=30, color=GOLD, weight=BOLD).move_to([4.15, 0.25, 0])
        ns_box = SurroundingRectangle(ns_lbl, color=GOLD, stroke_width=2.5, buff=0.16, corner_radius=0.12)
        self.play(
            prog.animate.set_value(0.95),
            FadeIn(ns_box), FadeIn(ns_lbl),
            run_time=0.6,
        )
        # Ease back slightly toward comparison bench at end of line to set up s07_col_compare
        self.play(
            VGroup(flask, cells).animate.scale(0.86).shift(LEFT * 0.45),
            run_time=0.55,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------ S07 Compare (Common garden)
class S07ColCompare(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        bench = make_bench(y=-2.08)
        # Compact usual-food icon off to the side until Graduate (populated with living cells)
        usu_icon = make_flask(w=1.15, h=1.55, color=USU_COL, n_food=5, seed=100, at=[5.35, 0.45, 0])
        c_usu_icon = populate_flask(usu_icon, [0, 1, 0], seed=1001, radius=0.085)
        usu_lbl = T("usual food", size=22, color=USU_COL).next_to(usu_icon, DOWN, buff=0.10)
        tag = _schematic_tag()

        # Starting source vial (TEAL) and source flask (ORANGE, populated with living cells)
        v_anc = make_vial(w=0.65, h=1.15, color=ANC_COL, patterns=(0, 0, 0), label="ancestor", at=[-4.9, -1.25, 0])
        f_src = make_flask(w=1.35, h=1.65, color=LOW_COL, n_food=4, seed=101, at=[-4.9, 0.45, 0])
        c_src = populate_flask(f_src, [2, 2, 0, 2], seed=1011, radius=0.09)

        self.add(badge, bench, v_anc, f_src, c_src, usu_icon, c_usu_icon, usu_lbl, tag)

        # Exact TASK.md cue: hop High school -> College on "to measure change"
        self.at("to measure change")
        hop_badge(self, badge, 2, run_time=0.6)

        # Assay flasks with MATCHED broth (same GOLD dot density = 10 each)
        a_anc = make_flask(w=2.7, h=2.95, color=ANC_COL, n_food=10, seed=102, at=[-1.8, -0.15, 0])
        a_low = make_flask(w=2.7, h=2.95, color=LOW_COL, n_food=10, seed=103, at=[2.1, -0.15, 0])
        la_anc = T("revived ancestors", size=25, color=ANC_COL).move_to([-1.8, 2.38, 0])
        la_low = T("low-food descendants", size=25, color=LOW_COL).move_to([2.1, 2.38, 0])
        prog = ValueTracker(0.05)
        track = make_gen_track(-3.3, 3.6, -2.62, tracker=prog, n_ticks=5, label="identical broth")

        self.at("revive the frozen")
        c_anc = populate_flask(a_anc, [0, 0, 0, 0], seed=104, radius=0.145)
        c_low = populate_flask(a_low, [2, 2, 0, 2], seed=105, radius=0.145)
        self.play(FadeIn(a_anc), FadeIn(la_anc), FadeIn(track), run_time=0.45)

        # Transfer cue: TEAL arrow from ancestor vial into the neck of the revived-ancestors flask
        # Stays below la_anc (y=2.38) and right of badge (x=-3.6)
        anc_neck = np.array([-1.8, 1.38, 0])
        anc_pipe = VMobject(stroke_color=ANC_COL, stroke_width=3.6)
        anc_pipe.set_points_as_corners([
            np.array([-4.45, -1.05, 0]),
            np.array([-3.55, -1.05, 0]),
            np.array([-3.55, 1.88, 0]),
            np.array([-1.8, 1.88, 0]),
        ])
        anc_tip = Arrow(np.array([-1.8, 1.88, 0]), anc_neck, color=ANC_COL, stroke_width=3.6, buff=0.02, max_tip_length_to_length_ratio=0.36)
        anc_xfer = VGroup(anc_pipe, anc_tip)
        anc_xfer.layout_ok = True
        self.play(Create(anc_pipe), Create(anc_tip), run_time=0.35)

        anc_copies = VGroup(*[v_anc.cells[i % len(v_anc.cells)].copy() for i in range(len(c_anc))])
        anc_anims = []
        for cp, target_c in zip(anc_copies, c_anc):
            pth = VMobject()
            pth.set_points_as_corners([
                cp.get_center(),
                np.array([-4.45, -1.05, 0]),
                np.array([-3.55, -1.05, 0]),
                np.array([-3.55, 1.88, 0]),
                np.array([-1.8, 1.88, 0]),
                anc_neck,
                target_c.get_center(),
            ])
            anc_anims.append(MoveAlongPath(cp, pth, rate_func=smooth))
        self.add(*anc_copies)
        self.play(*anc_anims, run_time=0.8)
        self.play(ReplacementTransform(anc_copies, c_anc), FadeOut(anc_xfer), run_time=0.25)

        self.at("collect descendants")
        self.play(FadeIn(a_low), FadeIn(la_low), run_time=0.45)

        # Transfer cue: ORANGE arched arrow from orange source flask neck over into low-food assay flask neck
        # Passes cleanly at y=1.68 — below College badge, la_anc, la_low, and above a_anc top lip (y=1.32)
        src_neck = np.array([-4.9, 1.32, 0])
        low_neck = np.array([2.1, 1.38, 0])
        low_pipe = VMobject(stroke_color=LOW_COL, stroke_width=3.6)
        low_pipe.set_points_as_corners([
            src_neck,
            np.array([-4.9, 1.72, 0]),
            np.array([2.1, 1.72, 0]),
        ])
        low_tip = Arrow(np.array([2.1, 1.72, 0]), low_neck, color=LOW_COL, stroke_width=3.6, buff=0.02, max_tip_length_to_length_ratio=0.38)
        low_xfer = VGroup(low_pipe, low_tip)
        low_xfer.layout_ok = True
        self.play(Create(low_pipe), Create(low_tip), run_time=0.35)

        low_copies = VGroup(*[c_src[i % len(c_src)].copy() for i in range(len(c_low))])
        low_anims = []
        for cp, target_c in zip(low_copies, c_low):
            pth = VMobject()
            pth.set_points_as_corners([
                cp.get_center(),
                src_neck,
                np.array([-4.9, 1.72, 0]),
                np.array([2.1, 1.72, 0]),
                low_neck,
                target_c.get_center(),
            ])
            low_anims.append(MoveAlongPath(cp, pth, rate_func=smooth))
        self.add(*low_copies)
        self.play(*low_anims, run_time=0.85)
        self.play(ReplacementTransform(low_copies, c_low), FadeOut(low_xfer), run_time=0.25)

        # "earlier conditions" tags sit on dark pills BELOW the flasks (high contrast, clear of cells)
        self.at("let both grow")
        ec_a = T("earlier conditions", size=22, color=TEXT).move_to([-1.8, -1.68, 0])
        ec_l = T("earlier conditions", size=22, color=TEXT).move_to([2.1, -1.68, 0])
        ec_box_a = SurroundingRectangle(ec_a, color=GOLD, stroke_width=2, buff=0.08, corner_radius=0.08, fill_color=BG, fill_opacity=0.98)
        ec_box_l = SurroundingRectangle(ec_l, color=GOLD, stroke_width=2, buff=0.08, corner_radius=0.08, fill_color=BG, fill_opacity=0.98)
        self.play(FadeIn(ec_box_a), FadeIn(ec_a), FadeIn(ec_box_l), FadeIn(ec_l), run_time=0.45)

        c_anc = _divide_lineage(self, c_anc, a_anc, [2] * 4, seed=106, radius=0.14, run_time=0.8)
        c_low = _divide_lineage(self, c_low, a_low, [2] * 4, seed=107, radius=0.14, run_time=0.8)
        self.play(prog.animate.set_value(0.55), run_time=0.7, rate_func=linear)

        self.at("temporary effects")
        c_anc = _divide_lineage(self, c_anc, a_anc, [2, 2, 1, 1, 1, 1, 1, 1], seed=108, radius=0.13, run_time=0.8)
        c_low = _divide_lineage(self, c_low, a_low, [2, 1, 1, 1, 1, 2, 1, 1], seed=109, radius=0.13, run_time=0.8)
        self.play(
            prog.animate.set_value(0.95),
            VGroup(ec_box_a, ec_a, ec_box_l, ec_l).animate.set_opacity(0.0),
            run_time=1.3,
            rate_func=linear,
        )
        self.remove(ec_box_a, ec_a, ec_box_l, ec_l)
        self.finish()


# ------------------------------------------------------------------ S08 Readout (Live Growth Plot)
class S08ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = _schematic_tag()
        # Representative pair of test flasks on the left (clear below badge bottom y=1.78)
        f_anc = make_flask(w=2.10, h=2.08, color=ANC_COL, n_food=4, seed=110, broth_frac=0.72, at=[-4.45, -2.02, 0])
        f_low = make_flask(w=2.10, h=2.08, color=LOW_COL, n_food=4, seed=111, broth_frac=0.72, at=[-4.45, 0.22, 0])
        # Keep the 4 gold food dots near the upper corners/edges so cells sit cleanly below/between them
        for fk in (f_anc, f_low):
            cx, cy = fk.broth.get_center()[0], fk.broth.get_top()[1] - 0.14
            for dot, dx in zip(fk.food, [-0.52, -0.18, 0.18, 0.52]):
                dot.move_to([cx + dx, cy, 0])
            fk.cell_box = (
                cx - 0.72,
                cx + 0.72,
                fk.get_bottom()[1] + 0.22,
                fk.broth.get_top()[1] - 0.34,
            )

        def _grid_cells(flask, pats, radius=0.095):
            x0, x1, y0, y1 = flask.cell_box
            n = len(pats)
            cols = min(n, 4)
            rows = int(np.ceil(n / cols))
            grp = VGroup()
            for i, p in enumerate(pats):
                c = i % cols
                r = i // cols
                px = x0 + (c + 0.5) * (x1 - x0) / cols
                py = y1 - (r + 0.5) * (y1 - y0) / rows
                grp.add(make_cell(p, radius=radius).move_to([px, py, 0]))
            return grp

        c_anc = _grid_cells(f_anc, [0, 0, 0, 0], radius=0.095)
        c_low = _grid_cells(f_low, [2, 2, 0, 2], radius=0.095)
        l_anc = T("Revived ancestors", size=22, color=ANC_COL).next_to(f_anc, DOWN, buff=0.10)
        l_low = T("Low-food descendants", size=22, color=LOW_COL).next_to(f_low, UP, buff=0.10)

        P, target = make_growth_plot(PLOT_BOX)
        t = ValueTracker(0.0)
        curve_low = P.live_curve(lambda x: logistic(x, R_LOW), t, color=LOW_COL, width=6)
        curve_anc = P.live_curve(lambda x: logistic(x, R_ANC), t, color=ANC_COL, width=6)
        dot_low = P.dot(lambda: t.get_value(), lambda: logistic(t.get_value(), R_LOW), color=LOW_COL, ring=TEXT, radius=0.11)
        dot_anc = P.dot(lambda: t.get_value(), lambda: logistic(t.get_value(), R_ANC), color=ANC_COL, ring=TEXT, radius=0.11)

        self.add(badge, f_anc, f_low, c_anc, c_low, l_anc, l_low, P, target, tag)

        # Beat 1: equal numbers of cells in low-food broth (scale pulse only — preserves dark fill & dots)
        self.at("equal numbers")
        self.play(
            *[c.animate.scale(1.22) for c in c_anc],
            *[c.animate.scale(1.22) for c in c_low],
            rate_func=there_and_back,
            run_time=0.95,
        )

        # Start curves rising right away (no long freeze waiting for "measure how long")
        self.add(curve_low, curve_anc, dot_low, dot_anc)
        tl = t_cross(R_LOW)
        ta = t_cross(R_ANC)
        self.play(t.animate.set_value(tl * 0.48), run_time=2.5, rate_func=linear)
        c_low_next = _grid_cells(f_low, [2, 2, 2, 0, 2, 2], radius=0.092)
        self.play(FadeOut(c_low, run_time=0.25), FadeIn(c_low_next, run_time=0.35))
        c_low = c_low_next

        # Beat 2: live curves continue to crossings
        self.at("measure how long")
        self.play(t.animate.set_value(tl), run_time=2.2, rate_func=linear)
        mark_l = Dot(P.pt(tl, N_TARGET), radius=0.13, color=LOW_COL, stroke_color=TEXT, stroke_width=3)
        vline_l = DashedLine(P.pt(tl, 0), P.pt(tl, N_TARGET), color=LOW_COL, stroke_width=2.5, dash_length=0.12)
        self.add(mark_l, vline_l)
        c_low_next = _grid_cells(f_low, [2, 2, 2, 0, 2, 2, 2, 0], radius=0.09)
        self.play(FadeOut(c_low, run_time=0.25), FadeIn(c_low_next, run_time=0.35))
        c_low = c_low_next

        # Run up to TEAL crossing
        self.play(t.animate.set_value(ta), run_time=2.1, rate_func=linear)
        mark_a = Dot(P.pt(ta, N_TARGET), radius=0.13, color=ANC_COL, stroke_color=TEXT, stroke_width=3)
        vline_a = DashedLine(P.pt(ta, 0), P.pt(ta, N_TARGET), color=ANC_COL, stroke_width=2.5, dash_length=0.12)
        self.add(mark_a, vline_a)
        c_anc_next = _grid_cells(f_anc, [0] * 8, radius=0.09)
        self.play(FadeOut(c_anc, run_time=0.25), FadeIn(c_anc_next, run_time=0.35))
        c_anc = c_anc_next

        # Continue traces a little past crossings
        self.at("average population")
        self.play(t.animate.set_value(min(T_MAX, ta + 2.8)), run_time=1.3, rate_func=linear)

        # Direct curve labels clear of lines and dashed drops
        lbl_curve_low = T("Low-food descendants", size=24, color=LOW_COL, weight=BOLD).move_to(P.pt(0.4, 93), aligned_edge=LEFT)
        lbl_curve_anc = T("Revived\nancestors", size=24, color=ANC_COL, weight=BOLD, line_spacing=0.85).move_to(P.pt(13.8, 20), aligned_edge=RIGHT)
        self.play(FadeIn(lbl_curve_low), FadeIn(lbl_curve_anc), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S09 Predict
class S09ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = _schematic_tag()
        # Put "same cell count" ABOVE the dashed line at the left end (well clear of all replicate curves)
        P, target = make_growth_plot(BIG_PLOT_BOX)
        target[1].move_to(P.pt(0.22, N_TARGET) + UP * 0.24, aligned_edge=LEFT)
        tl = t_cross(R_LOW)
        ta = t_cross(R_ANC)
        curve_low = P.curve(lambda x: logistic(x, R_LOW), 0, min(T_MAX, ta + 2.8), color=LOW_COL, width=6)
        curve_anc = P.curve(lambda x: logistic(x, R_ANC), 0, min(T_MAX, ta + 2.8), color=ANC_COL, width=6)
        lbl_l = T("Low-food descendants", size=26, color=LOW_COL, weight=BOLD).move_to(P.pt(3.7, 98))
        lbl_a = T("Revived ancestors", size=26, color=ANC_COL, weight=BOLD).move_to(P.pt(10.8, 34))
        mark_l = Dot(P.pt(tl, N_TARGET), radius=0.13, color=LOW_COL, stroke_color=TEXT, stroke_width=3)
        mark_a = Dot(P.pt(ta, N_TARGET), radius=0.13, color=ANC_COL, stroke_color=TEXT, stroke_width=3)

        self.add(badge, P, target, curve_low, curve_anc, lbl_l, lbl_a, mark_l, mark_a, tag)

        # Cycle replicate pair 2, then replicate pair 3 (both ORANGE and TEAL curves visibly shift),
        # then restore representative pair
        self.at("keep reaching")
        for r_l, r_a, tag_txt in [(0.50, 0.22, "replicate 2"), (0.33, 0.28, "replicate 3")]:
            tr_l = t_cross(r_l)
            tr_a = t_cross(r_a)
            t_end = min(T_MAX, tr_a + 2.4)
            c_rep_l = P.curve(lambda x, rr=r_l: logistic(x, rr), 0, t_end, color=LOW_COL, width=6)
            c_rep_a = P.curve(lambda x, rr=r_a: logistic(x, rr), 0, t_end, color=ANC_COL, width=6)
            m_rep_l = Dot(P.pt(tr_l, N_TARGET), radius=0.13, color=LOW_COL, stroke_color=TEXT, stroke_width=3)
            m_rep_a = Dot(P.pt(tr_a, N_TARGET), radius=0.13, color=ANC_COL, stroke_color=TEXT, stroke_width=3)
            rt = T(tag_txt, size=26, color=GOLD, weight=BOLD).move_to([1.2, 2.25, 0])
            self.play(
                Transform(curve_low, c_rep_l),
                Transform(curve_anc, c_rep_a),
                mark_l.animate.move_to(m_rep_l.get_center()),
                mark_a.animate.move_to(m_rep_a.get_center()),
                FadeIn(rt),
                run_time=0.55,
            )
            self.wait(0.75)
            self.play(FadeOut(rt), run_time=0.2)

        # Restore representative pair
        c_main_l = P.curve(lambda x: logistic(x, R_LOW), 0, min(T_MAX, ta + 2.8), color=LOW_COL, width=6)
        c_main_a = P.curve(lambda x: logistic(x, R_ANC), 0, min(T_MAX, ta + 2.8), color=ANC_COL, width=6)
        self.play(
            Transform(curve_low, c_main_l),
            Transform(curve_anc, c_main_a),
            mark_l.animate.move_to(P.pt(tl, N_TARGET)),
            mark_a.animate.move_to(P.pt(ta, N_TARGET)),
            run_time=0.5,
        )

        # Question appears above plot
        self.at("what does this suggest")
        q = T("Better growth with little food?", size=34, color=GOLD, weight=BOLD).move_to([1.2, 2.75, 0])
        self.play(FadeIn(q, shift=DOWN * 0.12), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S10 Pause
class S10Pause(PredictPause):
    QUESTION = "Better growth with little food?"
    CARD = {"y": 2.75, "size": 34, "left": None, "max_w": 8.0}
    RING_AT = (5.95, -2.05, 0)
    SECONDS = 4.5

    def backdrop(self):
        # Put "same cell count" BELOW the dashed line so shorter-time bracket above has wide clearance
        P, target = make_growth_plot(BIG_PLOT_BOX)
        target[1].move_to(P.pt(0.28, N_TARGET) + DOWN * 0.24, aligned_edge=LEFT)
        tl = t_cross(R_LOW)
        ta = t_cross(R_ANC)
        curve_low = P.curve(lambda x: logistic(x, R_LOW), 0, min(T_MAX, ta + 2.8), color=LOW_COL, width=6)
        curve_anc = P.curve(lambda x: logistic(x, R_ANC), 0, min(T_MAX, ta + 2.8), color=ANC_COL, width=6)
        lbl_l = T("Low-food descendants", size=26, color=LOW_COL, weight=BOLD).move_to(P.pt(3.8, 95))
        lbl_a = T("Revived ancestors", size=26, color=ANC_COL, weight=BOLD).move_to(P.pt(10.8, 34))
        mark_l = Dot(P.pt(tl, N_TARGET), radius=0.13, color=LOW_COL, stroke_color=TEXT, stroke_width=3)
        mark_a = Dot(P.pt(ta, N_TARGET), radius=0.13, color=ANC_COL, stroke_color=TEXT, stroke_width=3)
        return VGroup(P, target, curve_low, curve_anc, lbl_l, lbl_a, mark_l, mark_a, _schematic_tag())


# ------------------------------------------------------------------ S11 Answer
class S11ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = _schematic_tag()
        # Put "same cell count" BELOW the dashed line so shorter-time bracket above has wide clearance
        P, target = make_growth_plot(BIG_PLOT_BOX)
        target[1].move_to(P.pt(0.28, N_TARGET) + DOWN * 0.24, aligned_edge=LEFT)
        tl = t_cross(R_LOW)
        ta = t_cross(R_ANC)
        curve_low = P.curve(lambda x: logistic(x, R_LOW), 0, min(T_MAX, ta + 2.8), color=LOW_COL, width=6)
        curve_anc = P.curve(lambda x: logistic(x, R_ANC), 0, min(T_MAX, ta + 2.8), color=ANC_COL, width=6)
        lbl_l = T("Low-food descendants", size=26, color=LOW_COL, weight=BOLD).move_to(P.pt(3.8, 95))
        lbl_a = T("Revived ancestors", size=26, color=ANC_COL, weight=BOLD).move_to(P.pt(10.8, 34))
        mark_l = Dot(P.pt(tl, N_TARGET), radius=0.13, color=LOW_COL, stroke_color=TEXT, stroke_width=3)
        mark_a = Dot(P.pt(ta, N_TARGET), radius=0.13, color=ANC_COL, stroke_color=TEXT, stroke_width=3)

        self.add(badge, P, target, curve_low, curve_anc, lbl_l, lbl_a, mark_l, mark_a, tag)

        # Beat 1: equal vertical net increase bracket
        self.at("same amount")
        vbar = Line(P.pt(0.0, N0_START), P.pt(0.0, N_TARGET), color=GOLD, stroke_width=6)
        v_top = Line(P.pt(0.0, N_TARGET) + LEFT * 0.14, P.pt(0.0, N_TARGET) + RIGHT * 0.14, color=GOLD, stroke_width=5)
        v_bot = Line(P.pt(0.0, N0_START) + LEFT * 0.14, P.pt(0.0, N0_START) + RIGHT * 0.14, color=GOLD, stroke_width=5)
        v_lbl = T("same increase", size=24, color=GOLD, weight=BOLD).next_to(vbar, LEFT, buff=0.16)
        self.play(Create(vbar), Create(v_top), Create(v_bot), FadeIn(v_lbl), run_time=0.8)

        # Beat 2: shorter horizontal duration bracket for ORANGE
        self.at("less time")
        hl_bar = Line(P.pt(0, N_TARGET + 4), P.pt(tl, N_TARGET + 4), color=LOW_COL, stroke_width=5)
        ha_bar = Line(P.pt(0, 12), P.pt(ta, 12), color=ANC_COL, stroke_width=5)
        hl_lbl = T("shorter time", size=24, color=LOW_COL, weight=BOLD).next_to(hl_bar, UP, buff=0.10)
        ha_lbl = T("longer time", size=24, color=ANC_COL, weight=BOLD).next_to(ha_bar, DOWN, buff=0.10)
        self.play(Create(hl_bar), FadeIn(hl_lbl), run_time=0.65)
        self.play(Create(ha_bar), FadeIn(ha_lbl), run_time=0.65)

        # Beat 3: brief matched-broth strip underneath
        self.at("shared conditions")
        strip = RoundedRectangle(corner_radius=0.12, width=7.2, height=0.85,
                                 stroke_color=TEXT, stroke_width=2.5, fill_color="#1B2A3E", fill_opacity=0.95).move_to([1.0, -3.22, 0])
        c_row = VGroup(
            make_cell(0, 0.15), make_cell(0, 0.15),
            make_cell(2, 0.15), make_cell(2, 0.15),
        ).arrange(RIGHT, buff=0.35).move_to(strip.get_left() + RIGHT * 1.4)
        s_lbl = T("matched broth before assay", size=24, color=TEXT).next_to(c_row, RIGHT, buff=0.35)
        self.play(FadeIn(strip), FadeIn(c_row), FadeIn(s_lbl), run_time=0.6)

        self.at("inherited change")
        inf = T("inherited change?", size=32, color=GOLD, weight=BOLD).move_to([1.5, 2.75, 0])
        self.play(FadeIn(inf, scale=0.9), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S12 Control (Usual-food)
class S12GradControl(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = _schematic_tag()
        ctrl_box = (-3.8, 5.4, -2.25, 1.55)
        P, target = make_growth_plot(ctrl_box)
        target[1].move_to(P.pt(0.25, N_TARGET) + DOWN * 0.25, aligned_edge=LEFT)

        tl = t_cross(R_LOW)
        ta = t_cross(R_ANC)
        tu = t_cross(R_USU_NEAR_ANC)
        t_end = min(T_MAX, ta + 2.5)

        curve_anc = P.curve(lambda x: logistic(x, R_ANC), 0, t_end, color=ANC_COL, width=5.8)
        curve_low = P.curve(lambda x: logistic(x, R_LOW), 0, min(T_MAX, tl + 3.2), color=LOW_COL, width=6.0)
        lbl_a = T("Revived ancestors", size=24, color=ANC_COL, weight=BOLD).move_to(P.pt(13.85, 16), aligned_edge=RIGHT)
        lbl_l = T("Low-food descendants", size=24, color=LOW_COL, weight=BOLD).move_to(P.pt(0.35, 95), aligned_edge=LEFT)

        self.add(badge, P, target, curve_anc, curve_low, lbl_a, lbl_l, tag)

        # Exact TASK.md cue: hop College -> Graduate on "test the usual"
        self.at("test the usual")
        hop_badge(self, badge, 3, run_time=0.6)

        # On 'as a control for lab life', draw smooth PURPLE curve from shared start past target
        self.at("as a control for lab life")
        t_prog = ValueTracker(0.0)
        c_usu_live = P.live_curve(lambda x: logistic(x, R_USU_NEAR_ANC), t_prog, color=USU_COL, width=5.8)
        self.add(c_usu_live)
        self.play(t_prog.animate.set_value(min(T_MAX, tu + 2.5)), run_time=1.8, rate_func=linear)
        c_usu_fixed = P.curve(lambda x: logistic(x, R_USU_NEAR_ANC), 0, min(T_MAX, tu + 2.5), color=USU_COL, width=5.8)
        self.remove(c_usu_live)
        lbl_u = T("Usual-food (control)", size=24, color=USU_COL, weight=BOLD).move_to(P.pt(13.85, 92), aligned_edge=RIGHT)
        self.add(c_usu_fixed)
        self.play(FadeIn(lbl_u), run_time=0.4)

        # On 'Here they cross near the ancestors', place crisp crossing markers on dashed target
        self.at("here they cross near the ancestors")
        mark_a = Dot(P.pt(ta, N_TARGET), radius=0.13, color=ANC_COL, stroke_color=TEXT, stroke_width=2.5)
        mark_u = Dot(P.pt(tu, N_TARGET), radius=0.13, color=USU_COL, stroke_color=TEXT, stroke_width=2.5)
        self.play(FadeIn(mark_u, scale=0.6), FadeIn(mark_a, scale=0.6), run_time=0.5)

        # On 'while low food crosses sooner', place crisp ORANGE crossing marker
        self.at("while low food crosses sooner")
        mark_l = Dot(P.pt(tl, N_TARGET), radius=0.13, color=LOW_COL, stroke_color=TEXT, stroke_width=2.8)
        self.play(FadeIn(mark_l, scale=0.6), run_time=0.45)

        # On 'pointing to food', horizontal time-gap bracket between ORANGE and PURPLE crossings
        self.at("pointing to food")
        yb = 30.0
        br_h = Line(P.pt(tl, yb), P.pt(tu, yb), color=GOLD, stroke_width=4.5)
        br_l = DashedLine(P.pt(tl, N_TARGET), P.pt(tl, yb), color=GOLD, stroke_width=2.8, dash_length=0.10)
        br_r = DashedLine(P.pt(tu, N_TARGET), P.pt(tu, yb), color=GOLD, stroke_width=2.8, dash_length=0.10)
        br_lbl = T("food effect?", size=24, color=GOLD, weight=BOLD).next_to(br_h, DOWN, buff=0.14)
        gap_grp = VGroup(br_h, br_l, br_r, br_lbl)
        self.play(Create(br_l), Create(br_r), Create(br_h), FadeIn(br_lbl), run_time=0.6)

        # On 'If both kinds', fade solid PURPLE to faint trace and draw dashed PURPLE crossing early
        self.at("if both kinds")
        teq = t_cross(R_LOW)
        c_usu_alt_solid = P.curve(lambda x: logistic(x, R_LOW), 0, min(T_MAX, teq + 3.0), color=USU_COL, width=5.5)
        c_usu_alt_dash = DashedVMobject(c_usu_alt_solid, num_dashes=18, dashed_ratio=0.55)
        mark_u_alt = Dot(P.pt(teq, N_TARGET), radius=0.12, color=USU_COL, stroke_color=TEXT, stroke_width=2.5)
        alt_lbl = T("if instead: lab life", size=30, color=USU_COL, weight=BOLD).move_to([1.2, 2.55, 0])
        self.play(
            c_usu_fixed.animate.set_stroke(opacity=0.22),
            mark_u.animate.set_opacity(0.22),
            FadeOut(gap_grp),
            run_time=0.45,
        )
        self.play(
            Create(c_usu_alt_dash),
            FadeIn(alt_lbl, shift=DOWN * 0.1),
            run_time=1.35,
            rate_func=linear,
        )
        self.play(FadeIn(mark_u_alt, scale=0.6), run_time=0.35)
        self.finish()


# ------------------------------------------------------------------ S13 Drift vs Agreement
class S13GradDrift(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = _schematic_tag()
        ctrl_box = (-3.8, 5.4, -2.25, 1.55)
        P, target = make_growth_plot(ctrl_box)
        target[1].move_to(P.pt(0.25, N_TARGET) + DOWN * 0.25, aligned_edge=LEFT)

        ta = t_cross(R_ANC)
        tu = t_cross(R_USU_NEAR_ANC)
        curve_anc = P.curve(lambda x: logistic(x, R_ANC), 0, min(T_MAX, ta + 2.5), color=ANC_COL, width=5.5)
        curve_usu = P.curve(lambda x: logistic(x, R_USU_NEAR_ANC), 0, min(T_MAX, tu + 2.5), color=USU_COL, width=5.5)
        mark_a = Dot(P.pt(ta, N_TARGET), radius=0.11, color=ANC_COL, stroke_color=TEXT, stroke_width=2.2)
        mark_u = Dot(P.pt(tu, N_TARGET), radius=0.11, color=USU_COL, stroke_color=TEXT, stroke_width=2.2)
        lbl_a = T("Revived ancestors", size=22, color=ANC_COL, weight=BOLD).move_to(P.pt(13.85, 16), aligned_edge=RIGHT)
        lbl_u = T("Usual-food (control)", size=22, color=USU_COL, weight=BOLD).move_to(P.pt(13.85, 92), aligned_edge=RIGHT)

        self.add(badge, P, target, curve_anc, curve_usu, mark_a, mark_u, lbl_a, lbl_u, tag)

        # Sentence 1: single-flask dashed ORANGE curve crossing early, then swapped for late
        self.at("chance")
        r_early = 0.48
        t_early = t_cross(r_early)
        d1_solid = P.curve(lambda x: logistic(x, r_early), 0, min(T_MAX, t_early + 2.8), color=LOW_COL, width=5.5)
        d1_dash = DashedVMobject(d1_solid, num_dashes=18, dashed_ratio=0.55)
        d1_mark = Dot(P.pt(t_early, N_TARGET), radius=0.12, color=LOW_COL, stroke_color=TEXT, stroke_width=2.5)
        drift_lbl = T("1 flask: drift?", size=28, color=LOW_COL, weight=BOLD).move_to([1.1, 2.55, 0])
        self.play(Create(d1_dash), FadeIn(drift_lbl), run_time=1.35, rate_func=linear)
        self.play(FadeIn(d1_mark, scale=0.6), run_time=0.35)

        self.at("push one flask either way")
        r_late = 0.19
        t_late = t_cross(r_late)
        d2_solid = P.curve(lambda x: logistic(x, r_late), 0, T_MAX, color=LOW_COL, width=5.5)
        d2_dash = DashedVMobject(d2_solid, num_dashes=18, dashed_ratio=0.55)
        d2_mark = Dot(P.pt(t_late, N_TARGET), radius=0.12, color=LOW_COL, stroke_color=TEXT, stroke_width=2.5)
        self.play(FadeOut(d1_dash), FadeOut(d1_mark), run_time=0.35)
        self.play(Create(d2_dash), run_time=1.35, rate_func=linear)
        self.play(FadeIn(d2_mark, scale=0.6), run_time=0.3)

        # Sentence 2: clear dashed curve, draw 3 solid smooth ORANGE replicate curves all earlier than PURPLE & TEAL
        self.at("when separate replicates")
        self.play(FadeOut(d2_dash), FadeOut(d2_mark), FadeOut(drift_lbl), run_time=0.3)
        rep_rates = [R_LOW_REP1, R_LOW, R_LOW_REP2]
        rep_curves = []
        rep_marks = []
        for rr in rep_rates:
            tr = t_cross(rr)
            cv = P.curve(lambda x, r=rr: logistic(x, r), 0, min(T_MAX, tr + 2.6), color=LOW_COL, width=5.5)
            mk = Dot(P.pt(tr, N_TARGET), radius=0.12, color=LOW_COL, stroke_color=TEXT, stroke_width=2.5)
            rep_curves.append(cv)
            rep_marks.append(mk)
        self.play(
            *[Create(cv) for cv in rep_curves],
            run_time=0.95,
            rate_func=linear,
        )
        self.add(*rep_marks)

        # On 'all agree', pulse the 3 solid ORANGE curves softly together and show 'replicates agree -> selection'
        self.at("all agree")
        ag_left = T("replicates agree", size=30, color=GOLD, weight=BOLD)
        ag_arr = Arrow(ORIGIN, RIGHT * 0.75, color=GOLD, stroke_width=4.5, buff=0.0, max_tip_length_to_length_ratio=0.35)
        ag_right = T("selection", size=30, color=LOW_COL, weight=BOLD)
        ag_grp = VGroup(ag_left, ag_arr, ag_right).arrange(RIGHT, buff=0.22).move_to([1.15, 2.55, 0])
        self.play(FadeIn(ag_grp), run_time=0.35)
        self.play(
            *[c.animate.set_stroke(width=8.5) for c in rep_curves],
            *[m.animate.scale(1.35) for m in rep_marks],
            rate_func=there_and_back,
            run_time=0.70,
        )
        self.finish()


# ------------------------------------------------------------------ S14 Enabled
class S14GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = _schematic_tag()
        self.add(badge, tag)

        # Left half: ONE flask (white & TEAL line art only — no ORANGE or PURPLE) with quick division ticks
        f_left = make_flask(w=2.9, h=3.25, color=ANC_COL, n_food=0, seed=170, at=[-3.05, 0.08, 0])
        cells = populate_flask(f_left, [0, 0, 0, 0], seed=171, radius=0.155)
        prog = ValueTracker(0.05)
        tick_bar = make_gen_track(-4.65, -1.45, -1.86, tracker=prog, n_ticks=7, label="")
        # Replace gold marker with TEAL/white triangle so palette stays strictly white & TEAL
        tick_bar.remove(tick_bar.marker)
        teal_dot = always_redraw(lambda: Triangle(
            fill_color=ANC_COL, fill_opacity=1.0, stroke_color=TEXT, stroke_width=1.8
        ).scale(0.14).rotate(PI).move_to(
            [-4.65 + float(np.clip(prog.get_value(), 0, 1)) * 3.2, -1.70, 0]
        ))
        tick_bar.add(teal_dot)
        l_left = T("breeds quickly", size=28, color=TEXT, weight=BOLD).move_to([-3.05, -2.35, 0])
        self.add(f_left, cells, tick_bar, l_left)

        # Keep flask dividing smoothly through 'breed quickly'
        self.at("breed quickly")
        cells = _divide_step(self, cells, f_left, [0, 0, 0, 0, 0, 0, 0, 0], seed=172, radius=0.14, run_time=0.75)
        self.play(prog.animate.set_value(0.55), run_time=0.65, rate_func=linear)
        cells = _divide_step(self, cells, f_left, [0, 0, 1, 0, 0, 0, 1, 0, 0, 0], seed=173, radius=0.13, run_time=0.75)
        self.play(prog.animate.set_value(0.95), run_time=0.65, rate_func=linear)

        # On 'not every cause in nature', right half: pond & landscape icon + drawn != sign
        # 'one lab cause' sits directly underneath the LAB FLASK (left); 'every cause in nature' under the landscape (right)
        self.at("not every cause in nature")
        # Not-equal sign between flask and pond/landscape
        neq_top = Line([-0.55, 0.21, 0], [0.45, 0.21, 0], color=TEXT, stroke_width=6)
        neq_bot = Line([-0.55, -0.15, 0], [0.45, -0.15, 0], color=TEXT, stroke_width=6)
        neq_sl = Line([-0.38, -0.49, 0], [0.28, 0.55, 0], color=ANC_COL, stroke_width=6)
        neq = VGroup(neq_top, neq_bot, neq_sl)

        # Pond & landscape icon (white & TEAL line art only, no people, hands, or animals)
        frame_box = RoundedRectangle(
            corner_radius=0.18, width=3.9, height=3.25,
            stroke_color=TEXT, stroke_width=3, fill_color=BG, fill_opacity=0.0,
        ).move_to([3.15, 0.08, 0])
        hill1 = VMobject(stroke_color=TEXT, stroke_width=3.5)
        hill1.set_points_smoothly([
            np.array([1.45, -0.02, 0]),
            np.array([2.25, 0.98, 0]),
            np.array([3.15, 0.48, 0]),
            np.array([4.05, 1.18, 0]),
            np.array([4.85, -0.02, 0]),
        ])
        pond = Ellipse(width=2.65, height=0.95, stroke_color=ANC_COL, stroke_width=3.8, fill_color="#0F2230", fill_opacity=0.85).move_to([3.15, -0.72, 0])
        wave1 = Line([2.45, -0.65, 0], [3.05, -0.65, 0], color=ANC_COL, stroke_width=2.8)
        wave2 = Line([3.10, -0.85, 0], [3.75, -0.85, 0], color=TEXT, stroke_width=2.5)
        horizon = Line([1.45, -0.02, 0], [4.85, -0.02, 0], color=TEXT, stroke_width=2.5)
        landscape = VGroup(frame_box, horizon, hill1, pond, wave1, wave2)
        l_one_cause = T("one lab cause", size=32, color=ANC_COL, weight=BOLD).move_to([-3.05, -2.96, 0])
        l_right = T("every cause in nature", size=28, color=TEXT, weight=BOLD).move_to([3.15, -2.35, 0])
        for m in landscape.family_members_with_points():
            m.layout_ok = True

        self.play(
            Create(neq),
            FadeIn(landscape, shift=RIGHT * 0.2),
            FadeIn(l_one_cause, shift=UP * 0.08),
            FadeIn(l_right, shift=UP * 0.08),
            run_time=0.85,
        )
        self.finish()


# ------------------------------------------------------------------ S15 Close
class S15Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = _schematic_tag()

        # Full HopLadder at frame left, compact spacing so all 4 rungs fit cleanly
        lad = HopLadder(
            [{"level": lv} for lv in LEVEL_NAMES],
            here=3,
            x=-5.6,
            y_bottom=-2.65,
            spacing=1.32,
            text_w=5.9,
            hex_h=0.68,
            level_size=22,
            title_size=26,
            note_size=22,
        )

        # Compact schematic comparison icon on the right
        v_anc = make_vial(w=0.68, h=1.25, color=ANC_COL, patterns=(0, 0, 0), at=[4.3, 1.35, 0])
        f_l = make_flask(w=1.55, h=1.95, color=LOW_COL, n_food=3, seed=180, at=[3.25, -0.75, 0])
        f_u = make_flask(w=1.55, h=1.95, color=USU_COL, n_food=7, seed=181, at=[5.35, -0.75, 0])
        prog = ValueTracker(0.1)
        track = make_gen_track(2.4, 6.2, -2.2, tracker=prog, n_ticks=4, label="generations")
        self.add(badge, v_anc, f_l, f_u, track, tag)

        # Exact TASK.md single-word cues in chronological order (per audio/words.json):
        # "experimental" (0.00) -> rung 0
        # "evolution"    (0.84) -> rung 2
        # "lets"         (1.68) -> rung 1
        # "again"        (4.18) -> rung 3
        self.at("experimental")
        self.play(ReplacementTransform(badge, lad), run_time=0.55)
        self.play(FadeIn(lad.fill(0, RUNG_TITLES[0])), run_time=0.35)

        self.at("evolution")
        self.play(FadeIn(lad.fill(2, RUNG_TITLES[2])), run_time=0.35)

        self.at("lets")
        self.play(FadeIn(lad.fill(1, RUNG_TITLES[1])), prog.animate.set_value(0.5), run_time=0.55)

        self.at("again")
        self.play(FadeIn(lad.fill(3, RUNG_TITLES[3])), run_time=0.35)
        # Replay starting vial into the two separated flasks
        c1 = v_anc.cells.copy()
        c2 = v_anc.cells.copy()
        self.play(
            c1.animate.move_to(f_l.get_center() + DOWN * 0.25),
            c2.animate.move_to(f_u.get_center() + DOWN * 0.25),
            prog.animate.set_value(0.95),
            run_time=1.0,
        )
        self.finish()


# ------------------------------------------------------------------ S16 End Card
class S16End(EndCard):
    LINE = "Experimental evolution lets scientists watch evolution\nhappen again and again, and test what drives it."
