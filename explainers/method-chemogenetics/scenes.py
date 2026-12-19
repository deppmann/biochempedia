# ==============================================================================
# FILM PLAN: "Chemogenetics, From Remote Switch to Controls"
#
# COLOUR MAP (one colour per concept for the entire film):
#   TEAL_CELL     = #3FB8C0 (TEAL)  — intended target nerve cells (outline, soma, axon, pulses)
#   GRAY_CELL     = #8B93A1 (GREY)  — other (non-target) nerve cells (outline, soma, axon, pulses)
#   RECEPTOR_BLUE = #4A8BFF         — engineered receptor (DREADD) icons and their gene (even in a GRAY cell)
#   DRUG_AMBER    = #F5A623         — designer drug dots
#   CRE_GREEN     = #83C167 (GREEN) — Cre enzyme and Cre gene
#   STOP_RED      = #FC6255 (RED)   — DNA STOP block ONLY
#   OUT_PURPLE    = #B580FF         — every measured output (pulse-count meter, output traces, withdrawal meter)
#   NAT_WHITE     = #F2F4F8         — natural signals (small white dots) and neutral dashed outlines
#   GOLD          = #D4A843         — level badge active rung & level name, TitleCard rule, PredictPause ring
#   TEXT          = #E8EAF0         — labels, ladder rails and rungs
#
# ONE WORLD CARRIED THROUGH THE FILM:
#   A schematic nerve-tissue cutaway (rounded container, 6 GRAY + 3 TEAL tangled nerve cells
#   with curved axons carrying computed electrical pulses from left to right).
#   Two distinct receptor silhouettes introduced in s04 and kept for the rest of the film:
#     - boost receptor: pointed-cup (V-notch) in RECEPTOR_BLUE
#     - quiet receptor: square-notch (U-notch) in RECEPTOR_BLUE
#
# WHAT CHANGES ON SCREEN (computed from model state / trackers, no decorative filler):
#   s00_g7_hook:              9 tangled cells fire baseline pulses (computed phase = rate*t);
#                             neutral white selection outlines + '?' wrap the 3 TEAL cells.
#   s01_title:                Standard TitleCard ("Methods Library" / film title).
#   s02_g7_analogy:           BLUE receptors snap onto TEAL cells; AMBER drug washes across
#                             tissue & docks; TEAL pulse rate accelerates (0.55->1.55) as clock arc sweeps.
#   s03_hs_targeting:         Hex hops to High school; zoom inset shows DNA strip with STOP_RED block
#                             in GRAY cell (off), then TEAL cell where CRE_GREEN enzyme docks, cuts out
#                             STOP block, rejoins DNA with 1 site marker, lighting BLUE receptor gene & receptors.
#   s04_hs_dreadd:            Zoom membrane: AMBER drug docks strongly, WHITE natural signals give faint brief
#                             ring; splits into 'boost' (pointed cup, fast pulses) and 'quiet' (square notch,
#                             slow pulses); AMBER unbinds and both rates relax back toward baseline.
#   s05_hs_uses:              DREADD icon moves left; 3 schematic objects pop in one per clause:
#                             brain-wave trace + dial, hunger gauge needle, looped network pulse.
#   s06_col_readout:          Hex hops to College; output pulse-count meter fills over equal time window
#                             (no-input ref, ordinary-input ref), then boost-without-input raises meter
#                             ('sufficiency?'), then resets & quiet-during-input shows '?' ('necessity?').
#   s07_col_predict:          Two matched panels ('Activate, no input' vs 'Quiet, normal input'); computed
#                             pulses drive both tall PURPLE meters against reference outlines; question card enters.
#   s08_pause:                PredictPause (4.5 s) holding s07 panels & question intact + countdown ring.
#   s09_col_answer:           Same two panels; 'Sufficient' lights left, 'Not required here' lights right;
#                             ordinary GRAY pulses keep driving right meter level with ordinary-input reference.
#   s10_grad_drug_control:    Hex hops to Graduate; two receptor-free panels get carrier droplets vs AMBER drug;
#                             computed PURPLE traces overlay ('match'), then dashed alternative peels away.
#   s11_grad_targeting_limits:Full tissue: CRE_GREEN fades while BLUE receptors stay; 'wrong cell' (GRAY+rec)
#                             and 'missed target' (TEAL+no rec) dashed outlines; inspection sweep line passes;
#                             firing-rate inset shows expected step vs dashed 'failed switch'.
#   s12_grad_enabled:         Tissue shifts left; 3 schematic objects pop in: spinal withdrawal meter,
#                             skin two-chamber preference marker, gut-to-brain preference marker.
#   s13_close:                Corner badge expands into full HopLadder at left; tissue at right activates
#                             with AMBER drug & rising PURPLE meter; 4 rung titles fill bottom-to-top on cues.
#   s14_end:                  Standard EndCard with script.json endLine verbatim.
# ==============================================================================

from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder, fit_width

# Film-specific concept colours (distinct hues on #0f1117)
TEAL_CELL = TEAL          # #3FB8C0
GRAY_CELL = "#8B93A1"
RECEPTOR_BLUE = "#4A8BFF" # royal blue, clearly distinct from TEAL
DRUG_AMBER = "#F5A623"
CRE_GREEN = GREEN         # #83C167
STOP_RED = RED            # #FC6255
OUT_PURPLE = "#B580FF"
NAT_WHITE = "#F2F4F8"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------------------
# LEVEL BADGE (identical size and position in every scene that shows it)
# Box: inside x in [-6.3, -3.6], y in [1.7, 3.5]
# ------------------------------------------------------------------------------
def level_badge(level_index):
    """Mini HopLadder with 4 rungs (simplest at bottom) + GOLD level name to its right.
    Box: inside x in [-6.35, -3.55], y in [1.75, 3.5].
    """
    x_c = -6.08
    half = 0.22
    y_bot = 2.02
    spacing = 0.38
    rung_y = lambda i: y_bot + i * spacing
    top = rung_y(3)

    rails = VGroup(
        Line([x_c - half, y_bot - 0.14, 0], [x_c - half, top + 0.16, 0], color=TEXT, stroke_width=3.2),
        Line([x_c + half, y_bot - 0.14, 0], [x_c + half, top + 0.16, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x_c - half, rung_y(i), 0], [x_c + half, rung_y(i), 0], color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line([x_c - half * 0.85, rung_y(level_index), 0],
                [x_c + half * 0.85, rung_y(level_index), 0],
                color=GOLD, stroke_width=5.0)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hx = hex_mascot(0.36)
    stand = lambda i: np.array([x_c, rung_y(i) + hx.height / 2 + 0.03, 0])
    hx.move_to(stand(level_index))
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    label.next_to([x_c + half + 0.18, (y_bot + top) / 2, 0], RIGHT, buff=0.04)

    badge = VGroup(rails, rungs, gold, hx, label)
    badge.x_c = x_c
    badge.half = half
    badge.rungs = rungs
    badge.gold = gold
    badge.hex = hx
    badge.label = label
    badge.rung_y = rung_y
    badge.stand = stand
    return badge


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung, gold sliding up, and level name swapping."""
    old_lab = badge.label
    new_lab = T(LEVEL_NAMES[new_level], size=30, color=GOLD, weight=BOLD)
    new_lab.move_to(old_lab.get_left(), aligned_edge=LEFT)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(badge.stand(new_level)),
        badge.gold.animate.move_to([badge.x_c, badge.rung_y(new_level), 0]),
        swap(old_lab, new_lab, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_lab
    scene.play(
        badge.hex.animate.shift(DOWN * 0.04),
        rate_func=there_and_back,
        run_time=0.14,
    )


# ------------------------------------------------------------------------------
# DISTINCT RECEPTOR SILHOUETTES (kept identical throughout the film)
# ------------------------------------------------------------------------------
def boost_receptor(scale=1.0, color=RECEPTOR_BLUE, stroke_w=3.2):
    """Pointed-cup (V-notch) engineered receptor icon."""
    pts = np.array([
        [-0.14, -0.10, 0],
        [-0.16,  0.14, 0],
        [-0.08,  0.14, 0],
        [ 0.00,  0.00, 0],
        [ 0.08,  0.14, 0],
        [ 0.16,  0.14, 0],
        [ 0.14, -0.10, 0],
    ]) * scale
    m = Polygon(*pts, stroke_color=color, stroke_width=stroke_w, fill_color=color, fill_opacity=0.28)
    m.dock_pt = lambda: m.get_center() + m.get_top() * 0 - m.get_center()  # placeholder
    return m


def quiet_receptor(scale=1.0, color=RECEPTOR_BLUE, stroke_w=3.2):
    """Square-notch (flat-bottom U-notch) engineered receptor icon."""
    pts = np.array([
        [-0.16, -0.10, 0],
        [-0.16,  0.14, 0],
        [-0.08,  0.14, 0],
        [-0.08,  0.00, 0],
        [ 0.08,  0.00, 0],
        [ 0.08,  0.14, 0],
        [ 0.16,  0.14, 0],
        [ 0.16, -0.10, 0],
    ]) * scale
    m = Polygon(*pts, stroke_color=color, stroke_width=stroke_w, fill_color=color, fill_opacity=0.28)
    return m


# ------------------------------------------------------------------------------
# SHARED SCHEMATIC NERVE TISSUE CUTAWAY
# ------------------------------------------------------------------------------
# Fixed deterministic layout of 9 cells inside a container of width 10.6, height 4.8.
# Coordinates are local to tissue center (0, 0).
# (is_teal, soma_x, soma_y, axon_end_y, ctrl1_y, ctrl2_y, soma_r)
_TISSUE_CELLS = [
    (False, -2.55,  1.72,  1.88,  1.45,  2.05, 0.25),  # 0 gray top
    (True,  -1.65,  1.06,  1.22,  1.32,  0.90, 0.28),  # 1 TEAL upper
    (False, -3.10,  0.48,  0.65,  0.22,  0.80, 0.24),  # 2 gray upper-mid
    (False, -0.80,  0.18,  0.25,  0.55, -0.12, 0.25),  # 3 gray center
    (True,  -2.20, -0.40, -0.22, -0.68, -0.05, 0.28),  # 4 TEAL mid
    (False, -3.35, -1.02, -0.86, -0.78, -1.25, 0.24),  # 5 gray lower-mid
    (True,  -1.25, -1.32, -1.16, -1.02, -1.58, 0.28),  # 6 TEAL lower
    (False, -2.65, -1.86, -1.70, -1.62, -2.02, 0.24),  # 7 gray bottom
    (False,  0.15,  1.46,  1.56,  1.15,  1.76, 0.23),  # 8 gray upper-right
]


def _make_axon(soma_x, soma_y, end_x, end_y, c1y, c2y, color, width=3.0):
    p0 = np.array([soma_x, soma_y, 0.0])
    p3 = np.array([end_x, end_y, 0.0])
    p1 = np.array([soma_x + (end_x - soma_x) * 0.34, c1y, 0.0])
    p2 = np.array([soma_x + (end_x - soma_x) * 0.68, c2y, 0.0])
    ax = CubicBezier(p0, p1, p2, p3, stroke_color=color, stroke_width=width)
    ax.layout_ok = True
    return ax


def _make_dendrites(soma_x, soma_y, soma_r, color, width=2.2):
    ds = VGroup()
    angles = [2.25, 2.85, 3.45, 4.05]
    for a in angles:
        d = Line(
            [soma_x + np.cos(a) * soma_r * 0.85, soma_y + np.sin(a) * soma_r * 0.85, 0],
            [soma_x + np.cos(a) * (soma_r + 0.34), soma_y + np.sin(a) * (soma_r + 0.34), 0],
            stroke_color=color,
            stroke_width=width,
        )
        d.set_cap_style(CapStyleType.ROUND)
        d.layout_ok = True
        ds.add(d)
    return ds


def build_tissue(width=10.6, height=4.8, center=np.array([0.0, -0.45, 0.0]),
                 teal_indices=(1, 4, 6), show_bg=True, pulse_radius=0.075,
                 stroke_w=3.2):
    """Build the shared schematic nerve-tissue cutaway.
    Returns a VGroup with attributes:
      .frame, .axons, .somas, .dendrites, .teal_cells, .gray_cells,
      .teal_somas, .gray_somas, .cell_groups, .teal_rate, .gray_rate,
      .pulse_layer, .start_pulses()
    """
    end_x = width / 2 - 0.35
    sx_scale = (width - 1.2) / 9.4
    sy_scale = (height - 0.6) / 4.2

    frame = RoundedRectangle(
        corner_radius=0.22,
        width=width,
        height=height,
        stroke_color=GRAY_CELL,
        stroke_width=2.6,
        fill_color="#141824",
        fill_opacity=0.92 if show_bg else 0.0,
    )
    frame.layout_ok = True

    axons = []
    somas = []
    dendrites = []
    cell_groups = []
    teal_cells = []
    gray_cells = []
    teal_somas = []
    gray_somas = []

    cells_layer = VGroup()
    for idx, (default_teal, sx, sy, ey, c1y, c2y, sr) in enumerate(_TISSUE_CELLS):
        is_teal = idx in teal_indices
        col = TEAL_CELL if is_teal else GRAY_CELL
        # Scale coordinates gently if container is compact
        sx_s = sx * sx_scale
        sy_s = sy * sy_scale
        ey_s = ey * sy_scale
        c1y_s = c1y * sy_scale
        c2y_s = c2y * sy_scale
        sr_s = sr * min(sx_scale, sy_scale) * (1.0 if sx_scale > 0.7 else 1.15)
        dend = _make_dendrites(sx_s, sy_s, sr_s, col, width=2.0 if sx_scale < 0.7 else 2.4)
        ax = _make_axon(sx_s, sy_s, end_x, ey_s, c1y_s, c2y_s, col,
                        width=(stroke_w if is_teal else max(1.8, stroke_w * 0.65)))
        soma = Ellipse(width=sr_s * 2.15, height=sr_s * 1.75,
                       stroke_color=col, stroke_width=(stroke_w if is_teal else max(2.0, stroke_w * 0.72)),
                       fill_color="#10141f", fill_opacity=1.0).move_to([sx_s, sy_s, 0])
        soma.layout_ok = True
        cg = VGroup(dend, ax, soma)
        cells_layer.add(cg)
        axons.append(ax)
        somas.append(soma)
        dendrites.append(dend)
        cell_groups.append(cg)
        if is_teal:
            teal_cells.append(cg)
            teal_somas.append(soma)
        else:
            gray_cells.append(cg)
            gray_somas.append(soma)

    pulse_layer = VGroup()
    g = VGroup(frame, cells_layer, pulse_layer)
    g.move_to(center)

    g.frame = frame
    g.cells_layer = cells_layer
    g.axons = axons
    g.somas = somas
    g.dendrites = dendrites
    g.cell_groups = cell_groups
    g.teal_cells = teal_cells
    g.gray_cells = gray_cells
    g.teal_somas = teal_somas
    g.gray_somas = gray_somas
    g.pulse_layer = pulse_layer
    g.teal_indices = set(teal_indices)
    g.teal_rate = ValueTracker(0.55)
    g.gray_rate = ValueTracker(0.55)
    g._pulse_r = pulse_radius

    def start_pulses(n_per_axon=3, seed=7):
        rng = np.random.default_rng(seed)
        state = {"phase": [float(rng.uniform(0, 1)) for _ in range(len(axons))]}
        dots = []
        for i in range(len(axons)):
            is_t = i in g.teal_indices
            col = TEAL_CELL if is_t else GRAY_CELL
            for k in range(n_per_axon):
                d = Dot(radius=g._pulse_r * (1.32 if is_t else 0.96), color=col)
                d.layout_ok = True
                pulse_layer.add(d)
                dots.append((i, k, is_t, d))

        def update_pulses(mob, dt):
            tr = g.teal_rate.get_value()
            gr = g.gray_rate.get_value()
            for i in range(len(axons)):
                r = tr if i in g.teal_indices else gr
                state["phase"][i] += dt * r
            for i, k, is_t, d in dots:
                r = tr if is_t else gr
                if r <= 0.02:
                    d.set_opacity(0.0)
                    continue
                t = (state["phase"][i] + k / n_per_axon) % 1.0
                pt = axons[i].point_from_proportion(t)
                d.move_to(pt)
                op = 1.0
                if t < 0.07:
                    op = t / 0.07
                elif t > 0.92:
                    op = (1.0 - t) / 0.08
                d.set_opacity((1.0 if is_t else 0.80) * op)

        pulse_layer.add_updater(update_pulses)
        update_pulses(pulse_layer, 0.0)
        return pulse_layer

    g.start_pulses = start_pulses
    return g


def attach_receptors(tissue, cell_indices, kind="boost", scale=0.85):
    """Attach receptor icons to the upper edge of the specified cell somas."""
    mk = boost_receptor if kind == "boost" else quiet_receptor
    recs = VGroup()
    for idx in cell_indices:
        soma = tissue.somas[idx]
        r = mk(scale=scale)
        r.move_to(soma.get_top() + UP * (0.04 * scale))
        r.layout_ok = True
        recs.add(r)
    return recs


# ------------------------------------------------------------------------------
# PULSE-COUNT METER (no numeric ticks, PURPLE fill driven by ValueTracker)
# ------------------------------------------------------------------------------
def build_meter(height=2.8, width=0.58, at=ORIGIN, no_in_ref=0.22, ord_in_ref=0.82,
                show_refs=False, title=None):
    """Build a PURPLE pulse-count meter driven by .val (ValueTracker 0..1)."""
    val = ValueTracker(0.0)
    bg = RoundedRectangle(corner_radius=0.08, width=width, height=height,
                          stroke_color=TEXT, stroke_width=2.5,
                          fill_color="#141824", fill_opacity=0.9).move_to(at)
    bg.layout_ok = True

    def mk_bar():
        v = float(np.clip(val.get_value(), 0.005, 1.0))
        bh = v * (height - 0.12)
        b = RoundedRectangle(corner_radius=0.05, width=width - 0.12, height=max(bh, 0.04),
                             stroke_width=0, fill_color=OUT_PURPLE, fill_opacity=0.92)
        b.move_to([bg.get_center()[0], bg.get_bottom()[1] + 0.06 + max(bh, 0.04) / 2, 0])
        b.layout_ok = True
        return b

    bar = always_redraw(mk_bar)

    y_low = bg.get_bottom()[1] + 0.06 + no_in_ref * (height - 0.12)
    y_hi = bg.get_bottom()[1] + 0.06 + ord_in_ref * (height - 0.12)
    ref_low = DashedLine([bg.get_left()[0] - 0.12, y_low, 0],
                         [bg.get_right()[0] + 0.12, y_low, 0],
                         color=GRAY_CELL, stroke_width=2.8, dash_length=0.10)
    ref_hi = DashedLine([bg.get_left()[0] - 0.12, y_hi, 0],
                        [bg.get_right()[0] + 0.12, y_hi, 0],
                        color=TEXT, stroke_width=2.8, dash_length=0.10)
    ref_low.layout_ok = True
    ref_hi.layout_ok = True

    g = VGroup(bg, bar)
    if show_refs:
        g.add(ref_low, ref_hi)
    if title:
        tl = T(title, size=22, color=OUT_PURPLE, weight=BOLD).next_to(bg, UP, buff=0.16)
        g.add(tl)

    g.bg = bg
    g.bar = bar
    g.val = val
    g.ref_low = ref_low
    g.ref_hi = ref_hi
    g.y_low = y_low
    g.y_hi = y_hi
    return g


# ------------------------------------------------------------------------------
# SCENE 0: s00_g7_hook (no level badge)
# ------------------------------------------------------------------------------
class S00G7Hook(SpokenScene):
    def construct(self):
        tissue = build_tissue(width=11.0, height=5.0, center=np.array([0.0, 0.0, 0.0]))
        tissue.start_pulses(n_per_axon=2, seed=11)
        tag = scope_tag("schematic")

        # Subtle title-free opening: tissue is already alive and pulsing at t=0
        self.add(tissue, tag)
        self.play(FadeIn(tissue.frame, run_time=0.3))

        self.at("just one kind")
        # Neutral white selection outline around the 3 TEAL cells + crisp '?' tag
        sels = VGroup()
        for soma in tissue.teal_somas:
            ring = Ellipse(
                width=soma.width + 0.24,
                height=soma.height + 0.24,
                stroke_color=NAT_WHITE,
                stroke_width=3.5,
                fill_opacity=0,
            ).move_to(soma.get_center())
            ring.layout_ok = True
            sels.add(ring)
        q_box = RoundedRectangle(corner_radius=0.14, width=0.68, height=0.68,
                                 stroke_color=NAT_WHITE, stroke_width=3.0,
                                 fill_color="#141824", fill_opacity=0.95)
        q_txt = T("?", size=34, color=NAT_WHITE, weight=BOLD).move_to(q_box)
        q_tag = VGroup(q_box, q_txt).move_to([tissue.teal_somas[1].get_right()[0] + 0.62,
                                                tissue.teal_somas[1].get_center()[1], 0])
        self.play(Create(sels), FadeIn(q_tag, shift=RIGHT * 0.1), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 1: s01_title (Standard TitleCard)
# ------------------------------------------------------------------------------
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Chemogenetics, From Remote Switch to Controls"


# ------------------------------------------------------------------------------
# SCENE 2: s02_g7_analogy (Grade 7)
# ------------------------------------------------------------------------------
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tissue = build_tissue(width=10.8, height=4.6, center=np.array([0.0, -0.55, 0.0]))
        tissue.start_pulses(n_per_axon=2, seed=11)
        tag = scope_tag("schematic")
        self.add(badge, tissue, tag)

        self.at("chemogenetics")
        head = T("chemogenetics", size=34, color=TEXT, weight=BOLD).move_to([0.2, 2.38, 0])
        self.play(FadeIn(head, shift=DOWN * 0.12), run_time=0.45)

        self.at("a special receiver")
        recs = attach_receptors(tissue, [1, 4, 6], kind="boost", scale=1.05)
        rec_t = T("receiver", size=24, color=RECEPTOR_BLUE, weight=BOLD)
        rec_pill = RoundedRectangle(corner_radius=0.08, width=rec_t.width + 0.22, height=rec_t.height + 0.14,
                                    stroke_color=RECEPTOR_BLUE, stroke_width=2.0, fill_color="#141824", fill_opacity=0.96)
        rec_lbl = VGroup(rec_pill, rec_t.move_to(rec_pill)).next_to(recs[0], UP, buff=0.14)
        self.play(
            LaggedStart(*[FadeIn(r, scale=1.3) for r in recs], lag_ratio=0.18),
            FadeIn(rec_lbl),
            run_time=0.7,
        )

        self.at("a drug")
        # AMBER drug dots wash smoothly across the WHOLE tissue; 3 dock on the BLUE receivers
        rng = np.random.default_rng(23)
        drug_dots = VGroup()
        wash_anims = []
        dock_targets = [recs[i].get_center() + UP * 0.08 for i in range(3)]
        for k in range(3):
            d = Dot(radius=0.095, color=DRUG_AMBER)
            d.move_to([tissue.frame.get_left()[0] + 0.35 + rng.uniform(-0.15, 0.35),
                       dock_targets[k][1] + rng.uniform(-0.35, 0.35), 0])
            d.layout_ok = True
            drug_dots.add(d)
            wash_anims.append(d.animate(run_time=float(rng.uniform(1.05, 1.40)), rate_func=smooth).move_to(dock_targets[k]))
        for k in range(11):
            r_dot = float(rng.uniform(0.06, 0.088))
            d = Dot(radius=r_dot, color=DRUG_AMBER).set_opacity(float(rng.uniform(0.68, 0.92)))
            x0 = tissue.frame.get_left()[0] + 0.25 + float(rng.uniform(0.0, 2.2))
            y0 = tissue.frame.get_bottom()[1] + 0.38 + float(rng.uniform(0.0, tissue.frame.height - 0.76))
            d.move_to([x0, y0, 0])
            d.layout_ok = True
            drug_dots.add(d)
            x1 = tissue.frame.get_right()[0] - float(rng.uniform(0.25, 1.4))
            y1 = np.clip(y0 + float(rng.uniform(-0.55, 0.55)),
                         tissue.frame.get_bottom()[1] + 0.32,
                         tissue.frame.get_top()[1] - 0.32)
            wash_anims.append(
                d.animate(run_time=float(rng.uniform(1.25, 2.05)), rate_func=linear).move_to([x1, y1, 0])
            )
        drug_t = T("drug", size=24, color=DRUG_AMBER, weight=BOLD)
        drug_pill = RoundedRectangle(corner_radius=0.08, width=drug_t.width + 0.22, height=drug_t.height + 0.14,
                                     stroke_color=DRUG_AMBER, stroke_width=2.0, fill_color="#141824", fill_opacity=0.96)
        drug_lbl = VGroup(drug_pill, drug_t.move_to(drug_pill))
        drug_lbl.next_to(dock_targets[1], RIGHT, buff=0.22).shift(UP * 0.14)
        self.add(drug_dots)
        self.play(FadeIn(drug_lbl), *wash_anims)
        # Keep only docked dots bright; wash dots clear off right edge
        wash_out = VGroup(*drug_dots[3:])
        self.play(FadeOut(wash_out), run_time=0.4)

        self.at("raise")
        # Show activating version only: TEAL pulse rate rises + small clock arc sweeps ('hours')
        clk_t = ValueTracker(0.01)
        clk_c = np.array([tissue.frame.get_right()[0] - 0.95, tissue.frame.get_top()[1] - 0.92, 0])
        clk_bg = Circle(radius=0.46, stroke_color=GRAY_CELL, stroke_width=4, fill_color="#0f1117", fill_opacity=0.92).move_to(clk_c)
        clk_arc = always_redraw(lambda: Arc(
            radius=0.46, start_angle=PI / 2, angle=-max(clk_t.get_value(), 0.01) * TAU * 0.85,
            arc_center=clk_c, stroke_color=GOLD, stroke_width=6
        ))
        clk_hand = always_redraw(lambda: Line(
            clk_c,
            clk_c + 0.34 * np.array([np.cos(PI / 2 - clk_t.get_value() * TAU * 0.85),
                                     np.sin(PI / 2 - clk_t.get_value() * TAU * 0.85), 0]),
            stroke_color=TEXT, stroke_width=3.5
        ))
        hrs_t = T("hours", size=22, color=GOLD, weight=BOLD)
        hrs_pill = RoundedRectangle(corner_radius=0.06, width=hrs_t.width + 0.18, height=hrs_t.height + 0.10,
                                    stroke_width=0, fill_color="#141824", fill_opacity=0.95)
        clk_lbl = VGroup(hrs_pill, hrs_t.move_to(hrs_pill)).next_to(clk_bg, DOWN, buff=0.10)
        clk_bg.layout_ok = True
        clk_arc.layout_ok = True
        clk_hand.layout_ok = True
        self.play(FadeIn(VGroup(clk_bg, clk_arc, clk_hand, clk_lbl)), run_time=0.35)
        self.play(
            tissue.teal_rate.animate.set_value(1.55),
            clk_t.animate.set_value(1.0),
            run_time=2.8,
            rate_func=linear,
        )
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 3: s03_hs_targeting (Grade 7 -> High school on "how do only")
# ------------------------------------------------------------------------------
def _build_dna_strip(center, receptor_lit=False, show_stop=True, one_site=False):
    """Schematic double-stranded DNA strip (no molecular structures).
    Strands are drawn as clean segments between boxes so no line straddles a label.
    """
    cx, cy = center[0], center[1]
    left_x, right_x = cx - 2.85, cx + 2.85
    dna_lbl = T("DNA", size=24, color=TEXT, weight=BOLD).next_to([left_x, cy, 0], LEFT, buff=0.16)

    def site_tri(x):
        return Polygon(
            [x - 0.14, cy - 0.24, 0],
            [x - 0.14, cy + 0.24, 0],
            [x + 0.14, cy, 0],
            stroke_color=TEXT, stroke_width=2.0, fill_color=TEXT, fill_opacity=0.92,
        )

    def seg(x0, x1):
        return VGroup(
            Line([x0, cy + 0.13, 0], [x1, cy + 0.13, 0], color=TEXT, stroke_width=3.0),
            Line([x0, cy - 0.13, 0], [x1, cy - 0.13, 0], color=TEXT, stroke_width=3.0),
        )

    rec_col = RECEPTOR_BLUE
    rec_op = 0.88 if receptor_lit else 0.16
    rec_txt = T("receptor gene", size=22, color=(TEXT if receptor_lit else GRAY_CELL), weight=BOLD)
    rec_box = RoundedRectangle(
        corner_radius=0.10, width=rec_txt.width + 0.44, height=0.62,
        stroke_color=rec_col, stroke_width=(3.2 if receptor_lit else 2.2),
        fill_color="#141824", fill_opacity=0.98,
    ).move_to([cx + 1.50, cy, 0])
    rec_gene = VGroup(rec_box, rec_txt.move_to(rec_box))

    stop_txt = T("STOP", size=24, color=TEXT, weight=BOLD)
    stop_box = RoundedRectangle(
        corner_radius=0.10, width=stop_txt.width + 0.56, height=0.62,
        stroke_color=STOP_RED, stroke_width=3.0,
        fill_color="#2a161b", fill_opacity=0.98,
    ).move_to([cx - 1.15, cy, 0])
    stop_grp = VGroup(stop_box, stop_txt.move_to(stop_box))

    g = VGroup(dna_lbl, rec_gene)
    g.dna_lbl, g.rec_box, g.rec_txt, g.rec_gene = dna_lbl, rec_box, rec_txt, rec_gene

    if show_stop:
        t1 = site_tri(stop_box.get_left()[0] - 0.30)
        t2 = site_tri(stop_box.get_right()[0] + 0.30)
        # Clean strand segments that stop at box edges
        s1 = seg(left_x, t1.get_left()[0])
        s2 = seg(t1.get_right()[0], stop_box.get_left()[0])
        s3 = seg(stop_box.get_right()[0], t2.get_left()[0])
        s4 = seg(t2.get_right()[0], rec_box.get_left()[0])
        s5 = seg(rec_box.get_right()[0], right_x)
        strands = VGroup(s1, s2, s3, s4, s5)
        for s in strands:
            s.layout_ok = True
        g.add(strands, t1, stop_grp, t2)
        g.strands, g.t1, g.stop_grp, g.t2 = strands, t1, stop_grp, t2
        g.left_x, g.right_x, g.cy = left_x, right_x, cy
    elif one_site:
        t1 = site_tri(cx - 0.55)
        strands = VGroup(seg(left_x, t1.get_left()[0]), seg(t1.get_right()[0], rec_box.get_left()[0]), seg(rec_box.get_right()[0], right_x))
        for s in strands:
            s.layout_ok = True
        g.add(strands, t1)
        g.strands, g.t1 = strands, t1
    return g


class S03HsTargeting(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tissue = build_tissue(width=10.6, height=4.5, center=np.array([0.0, -0.55, 0.0]))
        tissue.start_pulses(n_per_axon=2, seed=11)
        tag = scope_tag("schematic")
        self.add(badge, tissue, tag)

        self.at("how do only")
        hop_badge(self, badge, 1, run_time=0.6)

        # Slide compact tissue left and open zoom inset on right for GRAY cell
        compact_target = np.array([-4.35, -0.60, 0.0])
        inset_box = RoundedRectangle(
            corner_radius=0.20, width=7.2, height=4.35,
            stroke_color=GRAY_CELL, stroke_width=3.4,
            fill_color="#141824", fill_opacity=0.95,
        ).move_to([2.45, -0.35, 0])
        inset_box.layout_ok = True
        cell_head = T("other cell (gray)", size=28, color=GRAY_CELL, weight=BOLD)
        cell_head.move_to([inset_box.get_center()[0], inset_box.get_top()[1] - 0.42, 0])

        self.play(tissue.animate.scale(0.39).move_to(compact_target), run_time=0.55)
        self.play(FadeIn(inset_box), FadeIn(cell_head), run_time=0.35)

        self.at("all cells get")
        dna_gray = _build_dna_strip([inset_box.get_center()[0] + 0.30, inset_box.get_center()[1] - 0.48, 0],
                                    receptor_lit=False, show_stop=True)
        off_lbl = T("off", size=24, color=STOP_RED, weight=BOLD).next_to(dna_gray.rec_box, DOWN, buff=0.24)
        self.play(FadeIn(dna_gray), FadeIn(off_lbl), run_time=0.7)

        self.at("cre's gene")
        # Swap inset to TEAL chosen cell with same DNA strip + Cre gene tied to marker gene
        teal_head = T("chosen cell (teal)", size=28, color=TEAL_CELL, weight=BOLD)
        teal_head.move_to(cell_head.get_center())
        cre_marker_box = RoundedRectangle(
            corner_radius=0.08, width=2.2, height=0.50,
            stroke_color=TEAL_CELL, stroke_width=2.6,
            fill_color=TEAL_CELL, fill_opacity=0.22,
        ).move_to([inset_box.get_center()[0] - 1.75, inset_box.get_center()[1] + 1.18, 0])
        cre_marker_txt = T("on only here", size=22, color=TEAL_CELL, weight=BOLD).move_to(cre_marker_box)
        cre_gene_box = RoundedRectangle(
            corner_radius=0.08, width=1.65, height=0.52,
            stroke_color=CRE_GREEN, stroke_width=2.8,
            fill_color=CRE_GREEN, fill_opacity=0.35,
        ).next_to(cre_marker_box, RIGHT, buff=0.14)
        cre_gene_txt = T("Cre gene", size=22, color=TEXT, weight=BOLD).move_to(cre_gene_box)
        cre_gene_grp = VGroup(cre_marker_box, cre_marker_txt, cre_gene_box, cre_gene_txt)

        self.play(
            inset_box.animate.set_stroke(color=TEAL_CELL),
            swap(cell_head, teal_head, run_time=0.5),
            FadeIn(cre_gene_grp, shift=RIGHT * 0.15),
            run_time=0.7,
        )

        self.at("make cre")
        cre_w = (dna_gray.t2.get_right()[0] - dna_gray.t1.get_left()[0]) + 0.20
        cre_body = RoundedRectangle(corner_radius=0.14, width=cre_w, height=0.46,
                                    stroke_color=CRE_GREEN, stroke_width=3.2,
                                    fill_color="#172c1a", fill_opacity=0.96)
        cre_txt = T("Cre", size=24, color=CRE_GREEN, weight=BOLD).move_to(cre_body)
        # Small downward clamp tabs that visibly align with the two triangles
        dx1 = dna_gray.t1.get_center()[0] - dna_gray.stop_grp.get_center()[0]
        dx2 = dna_gray.t2.get_center()[0] - dna_gray.stop_grp.get_center()[0]
        tab_l = Line([dx1, -0.23, 0], [dx1, -0.40, 0], color=CRE_GREEN, stroke_width=4.0)
        tab_r = Line([dx2, -0.23, 0], [dx2, -0.40, 0], color=CRE_GREEN, stroke_width=4.0)
        tab_l.layout_ok = True
        tab_r.layout_ok = True
        cre_enz = VGroup(cre_body, cre_txt, tab_l, tab_r)
        cre_enz.move_to([dna_gray.stop_grp.get_center()[0], dna_gray.cy + 0.78, 0])
        self.play(FadeIn(cre_enz, shift=DOWN * 0.14), run_time=0.40)

        self.at("removes the block")
        # Dock Cre firmly onto BOTH triangles, then cut STOP + rejoin DNA + light gene & receptors
        dock_pt = np.array([dna_gray.stop_grp.get_center()[0], dna_gray.cy + 0.52, 0])
        self.play(
            cre_enz.animate.move_to(dock_pt),
            dna_gray.t1.animate.set_color(CRE_GREEN),
            dna_gray.t2.animate.set_color(CRE_GREEN),
            run_time=0.35,
        )
        cut_piece = VGroup(dna_gray.stop_grp, dna_gray.t2, dna_gray.strands[2])
        rejoined = VGroup(
            Line([dna_gray.left_x, dna_gray.cy + 0.13, 0], [dna_gray.rec_box.get_left()[0], dna_gray.cy + 0.13, 0], color=TEXT, stroke_width=3.2),
            Line([dna_gray.left_x, dna_gray.cy - 0.13, 0], [dna_gray.rec_box.get_left()[0], dna_gray.cy - 0.13, 0], color=TEXT, stroke_width=3.2),
        )
        for s in rejoined:
            s.layout_ok = True
        on_lbl = T("on", size=24, color=RECEPTOR_BLUE, weight=BOLD).next_to(dna_gray.rec_box, DOWN, buff=0.22)
        recs = attach_receptors(tissue, [1, 4, 6], kind="boost", scale=0.68)
        self.play(
            cut_piece.animate.shift(DOWN * 0.90).set_opacity(0.0),
            cre_enz.animate.shift(DOWN * 0.90).set_opacity(0.0),
            FadeOut(off_lbl),
            run_time=0.45,
        )
        self.play(
            FadeOut(dna_gray.strands[0]), FadeOut(dna_gray.strands[1]), FadeOut(dna_gray.strands[3]),
            FadeIn(rejoined),
            dna_gray.t1.animate.move_to([dna_gray.rec_box.get_left()[0] - 0.95, dna_gray.cy, 0]).set_color(TEXT),
            dna_gray.rec_box.animate.set_fill(color=RECEPTOR_BLUE, opacity=0.62).set_stroke(color=RECEPTOR_BLUE, width=4.0),
            dna_gray.rec_txt.animate.set_color(TEXT),
            FadeIn(on_lbl),
            FadeIn(recs, scale=1.35),
            run_time=0.50,
        )
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 4: s04_hs_dreadd (High school)
# ------------------------------------------------------------------------------
def _membrane_view(center, width=10.0, height=1.85, kind="boost", rate_val=0.55, label_text=None):
    """Zoomed TEAL cell membrane strip with a BLUE receptor and computed axon pulses."""
    cx, cy = center[0], center[1]
    mem = RoundedRectangle(
        corner_radius=0.14, width=width, height=0.22,
        stroke_color=TEAL_CELL, stroke_width=2.8,
        fill_color=TEAL_CELL, fill_opacity=0.25,
    ).move_to([cx, cy + 0.12, 0])
    mem.layout_ok = True

    rec = (boost_receptor if kind == "boost" else quiet_receptor)(scale=1.95)
    rec.move_to([cx - 1.35, cy + 0.42, 0])
    rec.layout_ok = True

    axon = Line([cx - width / 2 + 0.2, cy - 0.58, 0], [cx + width / 2 - 0.2, cy - 0.58, 0],
                color=TEAL_CELL, stroke_width=4.0)
    axon.layout_ok = True

    rate = ValueTracker(rate_val)
    max_dots = 10
    speed = 0.42  # axon-lengths per second (constant wave speed so density == rate!)
    # Seed initial pulses evenly at rate_val so frame 0 already shows true density
    init_period = 1.0 / max(rate_val, 0.08)
    init_pulses = []
    t_back = 0.0
    while t_back < 1.0 / speed and len(init_pulses) < max_dots:
        init_pulses.append(-t_back)
        t_back += init_period
    state = {"t": 0.0, "emit_acc": 0.0, "pulses": init_pulses}
    dots = VGroup(*[Dot(radius=0.095, color=TEAL_CELL) for _ in range(max_dots)])
    for d in dots:
        d.layout_ok = True

    def upd(mob, dt):
        r = max(rate.get_value(), 0.0)
        state["t"] += dt
        if r > 0.02:
            state["emit_acc"] += dt * r
            while state["emit_acc"] >= 1.0:
                state["emit_acc"] -= 1.0
                state["pulses"].append(state["t"])
        # Keep only pulses still on the axon
        max_age = 1.0 / speed
        state["pulses"] = [tp for tp in state["pulses"] if (state["t"] - tp) < max_age]
        active = state["pulses"][-max_dots:]
        for k, d in enumerate(dots):
            if k >= len(active):
                d.set_opacity(0.0)
                continue
            pos = (state["t"] - active[k]) * speed
            if pos < 0.0 or pos > 1.0:
                d.set_opacity(0.0)
                continue
            d.move_to(axon.point_from_proportion(pos))
            op = 1.0
            if pos < 0.07:
                op = pos / 0.07
            elif pos > 0.91:
                op = (1.0 - pos) / 0.09
            d.set_opacity(op)

    dots.add_updater(upd)
    upd(dots, 0.0)

    g = VGroup(mem, rec, axon, dots)
    if label_text:
        lbl = T(label_text, size=28, color=RECEPTOR_BLUE, weight=BOLD)
        lbl.next_to(rec, LEFT, buff=0.45)
        g.add(lbl)
    g.mem, g.rec, g.axon, g.dots, g.rate = mem, rec, axon, dots, rate
    return g


class S04HsDreadd(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        mv = _membrane_view(center=np.array([0.0, -0.35, 0.0]), width=10.2, kind="boost", rate_val=0.85)
        self.add(badge, tag, mv)

        self.at("dred")
        dr_lbl = T("DREADD", size=34, color=RECEPTOR_BLUE, weight=BOLD).move_to([0.4, 2.25, 0])
        self.play(FadeIn(dr_lbl, shift=DOWN * 0.1), run_time=0.45)

        # Natural signals drift in FIRST, one dipping to touch the receptor with only a faint response
        nat_lbl = T("natural signals", size=24, color=NAT_WHITE, weight=BOLD).move_to([2.6, 1.38, 0])
        nat_dots = VGroup(*[
            Dot(radius=0.078, color=NAT_WHITE).move_to([-2.9 + i * 0.72, 0.92 + (i % 2) * 0.24, 0])
            for i in range(4)
        ])
        for d in nat_dots:
            d.layout_ok = True
        self.play(FadeIn(nat_lbl), FadeIn(nat_dots), run_time=0.4)
        touch_pt = mv.rec.get_center() + UP * 0.12
        self.play(
            nat_dots[2].animate.move_to(touch_pt),
            nat_dots[0].animate.shift(RIGHT * 1.15),
            nat_dots[1].animate.shift(RIGHT * 1.15),
            nat_dots[3].animate.shift(RIGHT * 1.15),
            run_time=0.75,
            rate_func=linear,
        )
        faint_ring = Circle(radius=0.38, stroke_color=NAT_WHITE, stroke_width=2.0).set_opacity(0.38)
        faint_ring.move_to(mv.rec.get_center())
        faint_ring.layout_ok = True
        self.play(FadeIn(faint_ring), run_time=0.2)
        self.play(
            FadeOut(faint_ring),
            nat_dots[2].animate.shift(RIGHT * 1.2 + UP * 0.75),
            nat_dots[0].animate.shift(RIGHT * 1.2),
            nat_dots[1].animate.shift(RIGHT * 1.2),
            nat_dots[3].animate.shift(RIGHT * 1.2),
            run_time=0.75,
            rate_func=linear,
        )

        self.at("strongly to its drug")
        dd = Dot(radius=0.14, color=DRUG_AMBER).move_to(mv.rec.get_center() + UP * 1.45 + LEFT * 0.5)
        dd.layout_ok = True
        dd_lbl = T("designer drug", size=24, color=DRUG_AMBER, weight=BOLD).next_to(dd, RIGHT, buff=0.22)
        self.play(FadeIn(dd), FadeIn(dd_lbl), FadeOut(nat_lbl), FadeOut(nat_dots), run_time=0.35)
        self.play(
            dd.animate.move_to(mv.rec.get_center() + UP * 0.10),
            dd_lbl.animate.next_to(mv.rec, RIGHT, buff=0.45).shift(UP * 0.25),
            mv.rate.animate.set_value(2.45),
            run_time=0.7,
        )

        self.at("weakly to natural signals")
        # Brief reminder of a natural signal lightly passing without displacing the drug
        nat2 = Dot(radius=0.078, color=NAT_WHITE).move_to([mv.rec.get_center()[0] - 1.35, mv.rec.get_center()[1] + 0.95, 0])
        nat2.layout_ok = True
        nat2_lbl = T("natural signal", size=22, color=NAT_WHITE).next_to(nat2, UP, buff=0.14)
        self.play(FadeIn(nat2), FadeIn(nat2_lbl), run_time=0.25)
        self.play(
            nat2.animate.move_to(mv.rec.get_center() + UP * 0.42 + RIGHT * 0.35),
            run_time=0.55,
            rate_func=linear,
        )
        self.play(
            nat2.animate.shift(RIGHT * 1.35 + UP * 0.35).set_opacity(0.0),
            FadeOut(nat2_lbl),
            run_time=0.45,
        )

        self.at("one version")
        # Clear single view and show matched boost (top) & quiet (bottom) views
        top_v = _membrane_view(center=np.array([0.4, 0.72, 0.0]), width=9.4, kind="boost", rate_val=2.55, label_text="boost")
        top_drug = Dot(radius=0.13, color=DRUG_AMBER).move_to(top_v.rec.get_center() + UP * 0.08)
        top_drug.layout_ok = True
        self.play(
            FadeOut(mv), FadeOut(dd), FadeOut(dd_lbl),
            FadeIn(top_v), FadeIn(top_drug),
            run_time=0.65,
        )

        self.at("another quiets them")
        bot_v = _membrane_view(center=np.array([0.4, -1.62, 0.0]), width=9.4, kind="quiet", rate_val=0.24, label_text="quiet")
        bot_drug = Dot(radius=0.13, color=DRUG_AMBER).move_to(bot_v.rec.get_center() + UP * 0.08)
        bot_drug.layout_ok = True
        self.play(FadeIn(bot_v), FadeIn(bot_drug), run_time=0.6)

        self.at("fade as the drug clears")
        self.play(
            top_drug.animate.shift(UP * 0.75 + RIGHT * 0.9).set_opacity(0.0),
            bot_drug.animate.shift(UP * 0.75 + RIGHT * 0.9).set_opacity(0.0),
            top_v.rate.animate.set_value(0.85),
            bot_v.rate.animate.set_value(0.85),
            run_time=1.8,
        )
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 5: s05_hs_uses (High school)
# ------------------------------------------------------------------------------
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # DREADD icon with AMBER drug dot on center-left
        rec = boost_receptor(scale=2.7, color=RECEPTOR_BLUE, stroke_w=4.0).move_to([-3.8, -0.35, 0])
        drug = Dot(radius=0.18, color=DRUG_AMBER).move_to(rec.get_center() + UP * 0.14)
        rec_lbl = T("DREADD + drug", size=26, color=TEXT, weight=BOLD).next_to(rec, DOWN, buff=0.35)
        left_grp = VGroup(rec, drug, rec_lbl)
        self.add(badge, tag, left_grp)

        # Item 1: sleep researcher (schematic brain-wave trace + dial)
        self.at("sleep researchers")
        w_t = ValueTracker(0.0)
        wave = always_redraw(lambda: FunctionGraph(
            lambda x: 0.24 * np.sin(5.2 * (x + w_t.get_value())),
            x_range=[-1.15, 1.15],
            color=TEAL_CELL,
            stroke_width=3.5,
        ).move_to([0.35, 1.35, 0]))
        wave.layout_ok = True
        lbl1 = T("sleep researcher", size=28, color=TEXT, weight=BOLD).move_to([3.55, 1.35, 0])
        item1 = VGroup(wave, lbl1)
        self.add(item1)
        self.play(FadeIn(lbl1, shift=RIGHT * 0.15), w_t.animate.set_value(1.8), run_time=1.1, rate_func=linear)

        # Item 2: metabolism biologist (schematic hunger gauge)
        self.at("metabolism biologists")
        g_val = ValueTracker(0.2)
        g_center = np.array([0.35, -0.55, 0.0])
        g_arc = Arc(radius=0.52, start_angle=PI, angle=-PI, arc_center=g_center, stroke_color=GRAY_CELL, stroke_width=5)
        g_needle = always_redraw(lambda: Line(
            g_center,
            g_center + 0.44 * np.array([np.cos(PI - PI * g_val.get_value()),
                                        np.sin(PI - PI * g_val.get_value()), 0]),
            stroke_color=DRUG_AMBER, stroke_width=4.5
        ))
        g_arc.layout_ok = True
        g_needle.layout_ok = True
        lbl2 = T("metabolism biologist", size=28, color=TEXT, weight=BOLD).move_to([3.55, -0.35, 0])
        self.add(g_arc, g_needle)
        self.play(FadeIn(lbl2, shift=RIGHT * 0.15), g_val.animate.set_value(0.82), run_time=1.1)

        # Item 3: memory researcher (schematic looped network trace)
        self.at("memory researchers")
        nodes = VGroup(*[
            Dot(point=[0.35 + 0.48 * np.cos(a), -2.05 + 0.42 * np.sin(a), 0], radius=0.09, color=OUT_PURPLE)
            for a in [0, TAU / 3, 2 * TAU / 3]
        ])
        loop = Ellipse(width=0.96, height=0.84, stroke_color=OUT_PURPLE, stroke_width=2.8).move_to([0.35, -2.05, 0])
        loop.layout_ok = True
        m_ph = ValueTracker(0.0)
        m_dot = always_redraw(lambda: Dot(
            point=loop.point_from_proportion(m_ph.get_value() % 1.0),
            radius=0.10, color=TEXT
        ))
        m_dot.layout_ok = True
        lbl3 = T("memory researcher", size=28, color=TEXT, weight=BOLD).move_to([3.55, -2.05, 0])
        self.add(loop, nodes, m_dot)
        self.play(FadeIn(lbl3, shift=RIGHT * 0.15), m_ph.animate.set_value(1.5), run_time=1.3, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 6: s06_col_readout (High school -> College on "how do you")
# ------------------------------------------------------------------------------
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        tissue = build_tissue(width=7.1, height=4.1, center=np.array([-1.2, -0.55, 0.0]), pulse_radius=0.075)
        tissue.start_pulses(n_per_axon=3, seed=11)
        in_arrow = Arrow([-6.05, -0.55, 0], [tissue.frame.get_left()[0] - 0.06, -0.55, 0],
                         color=NAT_WHITE, stroke_width=5.0, buff=0)
        in_lbl = T("input", size=24, color=NAT_WHITE, weight=BOLD).next_to(in_arrow, UP, buff=0.14)
        meter = build_meter(height=3.4, width=0.68, at=[3.45, -0.55, 0], show_refs=False, title="output")
        self.add(badge, tag, tissue, in_arrow, in_lbl, meter)

        self.at("how do you")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("count pulses")
        # Equal time window bracket below meter
        win_bar = Line([2.80, -2.55, 0], [4.10, -2.55, 0], color=GOLD, stroke_width=4.0)
        win_lbl = T("equal time window", size=22, color=GOLD).next_to(win_bar, DOWN, buff=0.12)
        self.play(Create(win_bar), FadeIn(win_lbl), run_time=0.45)

        # First window: no input (low ref)
        self.play(
            in_arrow.animate.set_opacity(0.20),
            in_lbl.animate.set_opacity(0.25),
            tissue.gray_rate.animate.set_value(0.22),
            tissue.teal_rate.animate.set_value(0.22),
            meter.val.animate.set_value(0.22),
            run_time=1.0,
        )
        no_in_lbl = T("no input", size=22, color=GRAY_CELL).next_to(meter.ref_low, RIGHT, buff=0.14)
        self.play(Create(meter.ref_low), FadeIn(no_in_lbl), run_time=0.35)

        # Second window: ordinary input (high ref)
        self.play(
            meter.val.animate.set_value(0.0),
            in_arrow.animate.set_opacity(1.0),
            in_lbl.animate.set_opacity(1.0),
            tissue.gray_rate.animate.set_value(0.65),
            tissue.teal_rate.animate.set_value(0.65),
            run_time=0.45,
        )
        self.play(meter.val.animate.set_value(0.82), run_time=1.0)
        ord_lbl = T("ordinary input", size=22, color=TEXT).next_to(meter.ref_hi, RIGHT, buff=0.14)
        self.play(Create(meter.ref_hi), FadeIn(ord_lbl), run_time=0.35)

        self.at("activating chosen cells")
        # Reset meter, turn input off, dock AMBER drug on boost receptors, label 'sufficiency?'
        boost_recs = attach_receptors(tissue, [1, 4, 6], kind="boost", scale=0.82)
        b_drugs = VGroup(*[Dot(radius=0.08, color=DRUG_AMBER).move_to(r.get_center() + UP * 0.06) for r in boost_recs])
        for d in b_drugs:
            d.layout_ok = True
        suff_lbl = T("sufficiency?", size=30, color=TEAL_CELL, weight=BOLD).move_to([0.2, 2.15, 0])
        self.play(
            meter.val.animate.set_value(0.0),
            in_arrow.animate.set_opacity(0.18),
            in_lbl.animate.set_opacity(0.22),
            tissue.gray_rate.animate.set_value(0.18),
            FadeIn(boost_recs),
            FadeIn(b_drugs),
            FadeIn(suff_lbl),
            run_time=0.65,
        )
        self.play(
            tissue.teal_rate.animate.set_value(1.65),
            meter.val.animate.set_value(0.84),
            run_time=1.2,
        )

        self.at("quieting them")
        # Reset meter to neutral FIRST before showing necessity case!
        quiet_recs = attach_receptors(tissue, [1, 4, 6], kind="quiet", scale=0.82)
        q_drugs = VGroup(*[Dot(radius=0.08, color=DRUG_AMBER).move_to(r.get_center() + UP * 0.06) for r in quiet_recs])
        for d in q_drugs:
            d.layout_ok = True
        nec_lbl = T("necessity?", size=30, color=GOLD, weight=BOLD).move_to([0.2, 2.15, 0])
        q_mark = T("?", size=42, color=NAT_WHITE, weight=BOLD).move_to(meter.bg.get_center())
        self.play(
            meter.val.animate.set_value(0.0),
            in_arrow.animate.set_opacity(1.0),
            in_lbl.animate.set_opacity(1.0),
            tissue.gray_rate.animate.set_value(0.65),
            tissue.teal_rate.animate.set_value(0.0),
            FadeOut(boost_recs), FadeOut(b_drugs),
            FadeIn(quiet_recs), FadeIn(q_drugs),
            swap(suff_lbl, nec_lbl, run_time=0.5),
            FadeIn(q_mark),
            run_time=0.8,
        )
        self.finish()


# ------------------------------------------------------------------------------
# SHARED TWO-PANEL BUILDER FOR s07 / s08 / s09
# ------------------------------------------------------------------------------
def _build_predict_panels(left_meter_val=0.0, right_meter_val=0.0,
                          left_teal_rate=0.55, right_teal_rate=0.0):
    tp = TwoPanel(
        "Activate, no input",
        "Quiet, normal input",
        colors=(TEAL_CELL, GOLD),
        top=1.72,
        bottom=-2.05,
        gap=0.42,
        width=12.6,
        size=28,
    )
    lc, lw, lh = tp.area("left")
    rc, rw, rh = tp.area("right")

    lt = build_tissue(width=3.20, height=2.45, center=lc + LEFT * 0.78, pulse_radius=0.052, stroke_w=2.3)
    lrecs = attach_receptors(lt, [1, 4, 6], kind="boost", scale=0.58)
    ldrugs = VGroup(*[Dot(radius=0.058, color=DRUG_AMBER).move_to(r.get_center() + UP * 0.04) for r in lrecs])
    for d in ldrugs:
        d.layout_ok = True
    lm = build_meter(height=2.40, width=0.44, at=lc + RIGHT * 1.24, show_refs=True)
    lm.val.set_value(left_meter_val)
    lt.teal_rate.set_value(left_teal_rate)
    lt.gray_rate.set_value(0.16)
    lt.start_pulses(n_per_axon=2, seed=31)
    l_ref_hi = T("ordinary\ninput", size=22, color=TEXT).next_to(lm.ref_hi, RIGHT, buff=0.08)
    l_ref_lo = T("no input", size=22, color=GRAY_CELL).next_to(lm.ref_low, RIGHT, buff=0.08)

    rt = build_tissue(width=3.20, height=2.45, center=rc + LEFT * 0.56, pulse_radius=0.052, stroke_w=2.3)
    rrecs = attach_receptors(rt, [1, 4, 6], kind="quiet", scale=0.58)
    rdrugs = VGroup(*[Dot(radius=0.058, color=DRUG_AMBER).move_to(r.get_center() + UP * 0.04) for r in rrecs])
    for d in rdrugs:
        d.layout_ok = True
    rm = build_meter(height=2.40, width=0.44, at=rc + RIGHT * 1.40, show_refs=True)
    rm.val.set_value(right_meter_val)
    rt.teal_rate.set_value(right_teal_rate)
    rt.gray_rate.set_value(0.68)
    rt.start_pulses(n_per_axon=2, seed=37)
    r_ref_hi = T("ordinary\ninput", size=22, color=TEXT).next_to(rm.ref_hi, RIGHT, buff=0.08)
    r_ref_lo = T("no input", size=22, color=GRAY_CELL).next_to(rm.ref_low, RIGHT, buff=0.08)

    # Small input arrow strictly INSIDE the right panel pointing into rt
    r_in = Arrow(rt.frame.get_left() + LEFT * 0.50, rt.frame.get_left() + LEFT * 0.04,
                 color=NAT_WHITE, stroke_width=3.5, buff=0)
    r_in_lbl = T("in", size=22, color=NAT_WHITE).next_to(r_in, UP, buff=0.08)

    g = VGroup(tp, lt, lrecs, ldrugs, lm, l_ref_hi, l_ref_lo, rt, rrecs, rdrugs, rm, r_ref_hi, r_ref_lo, r_in, r_in_lbl)
    g.tp, g.lt, g.lm, g.rt, g.rm, g.r_in = tp, lt, lm, rt, rm, r_in
    return g


# ------------------------------------------------------------------------------
# SCENE 7: s07_col_predict (College)
# ------------------------------------------------------------------------------
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        p = _build_predict_panels(left_meter_val=0.0, right_meter_val=0.0,
                                  left_teal_rate=0.55, right_teal_rate=0.0)
        self.add(badge, tag, p)

        self.at("activating the chosen")
        self.play(
            p.lt.teal_rate.animate.set_value(1.65),
            p.lm.val.animate.set_value(0.84),
            run_time=1.35,
        )

        self.at("quieting them")
        self.play(
            p.rm.val.animate.set_value(0.82),
            run_time=1.35,
        )

        self.at("are they")
        q = question_card("Strong output: sufficient, necessary, or both?",
                          y=-2.88, color=GOLD, size=29, max_w=10.2)
        self.play(FadeIn(q, shift=UP * 0.14), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 8: s08_pause (PredictPause, 4.5 s, no level badge)
# ------------------------------------------------------------------------------
class S08Pause(PredictPause):
    QUESTION = "Strong output: sufficient, necessary, or both?"
    SECONDS = 4.5
    CARD = {"y": -2.88, "size": 29, "max_w": 10.2}

    def backdrop(self):
        badge = level_badge(2)
        p = _build_predict_panels(left_meter_val=0.84, right_meter_val=0.82,
                                  left_teal_rate=1.65, right_teal_rate=0.0)
        return VGroup(badge, p, scope_tag("schematic"))

    def construct(self):
        self.add(self.backdrop())
        card = question_card(self.QUESTION, self.OPTIONS, chips_at=self.CHIPS_AT, **self.CARD)
        self.add(card)
        # Subtle pulse on the question mark instead of a large countdown disc
        for _ in range(3):
            self.play(card.animate.set_opacity(0.72), run_time=0.75, rate_func=there_and_back)
            self.play(card.animate.scale(1.02), run_time=0.75, rate_func=there_and_back)
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 9: s09_col_answer (College)
# ------------------------------------------------------------------------------
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        p = _build_predict_panels(left_meter_val=0.84, right_meter_val=0.82,
                                  left_teal_rate=1.65, right_teal_rate=0.0)
        self.add(badge, tag, p)

        self.at("sufficient")
        suff_tag = boxed_label("Sufficient", color=TEAL_CELL, size=28, pad=0.18).move_to([-2.05, 2.28, 0])
        self.play(FadeIn(suff_tag, scale=1.08), run_time=0.45)

        self.at("not necessary")
        not_nec_tag = boxed_label("Not required here", color=GOLD, size=28, pad=0.18).move_to([3.3, 2.28, 0])
        self.play(FadeIn(not_nec_tag, scale=1.08), run_time=0.45)

        self.at("activating them")
        self.play(p.lm.bg.animate.set_stroke(color=TEAL_CELL, width=3.5), run_time=0.5)

        self.at("output stayed strong")
        # Highlight right meter level with ordinary input reference outline
        eq_line = DashedLine(
            p.rm.ref_hi.get_left() + LEFT * 0.2,
            p.rm.ref_hi.get_right() + RIGHT * 0.2,
            color=GOLD, stroke_width=4.0, dash_length=0.12,
        )
        eq_line.layout_ok = True
        self.play(Create(eq_line), p.rm.bg.animate.set_stroke(color=GOLD, width=3.5), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 10: s10_grad_drug_control (College -> Graduate on "what could fool")
# ------------------------------------------------------------------------------
class S10GradDrugControl(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        # Two matched panels WITHOUT any BLUE receptors
        tp = TwoPanel(
            "carrier only (no DREADDs)",
            "drug (no DREADDs)",
            colors=(NAT_WHITE, DRUG_AMBER),
            top=1.82,
            bottom=-0.12,
            gap=0.5,
            width=12.4,
            size=26,
        )
        lc, lw, lh = tp.area("left")
        rc, rw, rh = tp.area("right")
        lt = build_tissue(width=4.85, height=1.28, center=lc, pulse_radius=0.050, stroke_w=2.2)
        rt = build_tissue(width=4.85, height=1.28, center=rc, pulse_radius=0.050, stroke_w=2.2)
        lt.start_pulses(n_per_axon=3, seed=41)
        rt.start_pulses(n_per_axon=3, seed=43)

        plot = Plot(
            box=(-4.8, 4.8, -3.08, -1.24),
            xr=(0, 10),
            yr=(0, 1.0),
            xticks=[],
            yticks=[],
            xlabel="time",
            ylabel="output",
            color=GRAY_CELL,
            size=22,
            label_size=24,
        )
        self.add(badge, tag, tp, lt, rt, plot)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("give tissue")
        # Clear liquid droplets (hollow bright rings) wash across left; AMBER drug dots wash across right
        rng = np.random.default_rng(71)
        drops = VGroup(*[
            Circle(radius=float(rng.uniform(0.068, 0.095)), stroke_color=NAT_WHITE, stroke_width=2.6,
                   fill_color=NAT_WHITE, fill_opacity=0.18).move_to([
                       lc[0] - 1.9 + float(rng.uniform(0.0, 1.6)),
                       lc[1] + float(rng.uniform(-0.42, 0.42)),
                       0,
                   ])
            for _ in range(9)
        ])
        adots = VGroup(*[
            Dot(radius=float(rng.uniform(0.068, 0.095)), color=DRUG_AMBER).move_to([
                rc[0] - 1.9 + float(rng.uniform(0.0, 1.6)),
                rc[1] + float(rng.uniform(-0.42, 0.42)),
                0,
            ])
            for _ in range(9)
        ])
        for d in (*drops, *adots):
            d.layout_ok = True
        self.play(FadeIn(drops), FadeIn(adots), run_time=0.35)
        self.play(
            *[d.animate(run_time=float(rng.uniform(0.9, 1.35)), rate_func=linear).shift(
                RIGHT * float(rng.uniform(1.6, 2.5)) + DOWN * float(rng.uniform(-0.18, 0.18))
            ) for d in drops],
            *[d.animate(run_time=float(rng.uniform(0.9, 1.35)), rate_func=linear).shift(
                RIGHT * float(rng.uniform(1.6, 2.5)) + DOWN * float(rng.uniform(-0.18, 0.18))
            ) for d in adots],
        )

        self.at("output should match")
        # Computed matching output traces over time (BOTH in PURPLE so color key stays intact)
        base_fn = lambda t: 0.42 + 0.14 * np.sin(0.95 * t) + 0.05 * np.sin(2.1 * t)
        alt_fn = lambda t: base_fn(t) + (0.0 if t < 4.5 else 0.34 * (1 - np.exp(-(t - 4.5) * 0.9)))
        t_tr = ValueTracker(0.05)
        c_carrier = plot.live_curve(base_fn, t_tr, color=OUT_PURPLE, width=5.6)
        c_drug = plot.live_curve(base_fn, t_tr, color="#D8BCFF", width=2.4)
        c_carrier.layout_ok = True
        c_drug.layout_ok = True
        match_lbl = T("match", size=28, color=OUT_PURPLE, weight=BOLD).move_to([plot.pt(8.6, 0.72)])
        self.add(c_carrier, c_drug)
        self.play(t_tr.animate.set_value(10.0), run_time=1.7, rate_func=linear)
        self.play(FadeIn(match_lbl), run_time=0.35)

        self.at("if it differs")
        # Dashed alternative trace peels away upward
        pts = [plot.pt(x, alt_fn(x)) for x in np.linspace(4.5, 10.0, 60)]
        alt_curve = VMobject(stroke_color=OUT_PURPLE, stroke_width=4.0, fill_opacity=0)
        alt_curve.set_points_as_corners(pts)
        alt_dashed = DashedVMobject(alt_curve, num_dashes=16)
        alt_dashed.layout_ok = True
        diff_lbl = T("Drug effect without DREADDs", size=24, color=OUT_PURPLE, weight=BOLD)
        diff_lbl.move_to([2.4, -0.78, 0])
        self.play(FadeOut(match_lbl), run_time=0.22)
        self.play(
            Create(alt_dashed),
            FadeIn(diff_lbl),
            run_time=1.0,
        )
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 11: s11_grad_targeting_limits (Graduate)
# ------------------------------------------------------------------------------
class S11GradTargetingLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        tissue = build_tissue(width=10.4, height=4.4, center=np.array([-0.15, -0.55, 0.0]))
        tissue.start_pulses(n_per_axon=2, seed=51)
        # Normal TEAL cells (1, 4) have receptors; cell 6 is missed target (NO receptor);
        # GRAY cell 3 wrongly carries a receptor!
        recs_ok = attach_receptors(tissue, [1, 4], kind="boost", scale=0.92)
        rec_wrong = attach_receptors(tissue, [3], kind="boost", scale=0.92)
        # Cre icon on TEAL cell 1 (will fade while receptor stays)
        cre_dot = VGroup(
            Circle(radius=0.14, stroke_color=CRE_GREEN, stroke_width=2.5, fill_color=CRE_GREEN, fill_opacity=0.65),
        ).move_to(tissue.somas[1].get_center() + LEFT * 0.42 + DOWN * 0.14)
        cre_dot.layout_ok = True
        self.add(badge, tag, tissue, recs_ok, rec_wrong, cre_dot)

        self.at("for good")
        cg_lbl = T("Cre gone, receptors stay", size=24, color=CRE_GREEN, weight=BOLD).move_to([0.9, 2.28, 0])
        self.play(FadeOut(cre_dot), FadeIn(cg_lbl), run_time=0.8)

        self.at("wrong cells")
        w_ring = DashedVMobject(
            Ellipse(width=tissue.somas[3].width + 0.36, height=tissue.somas[3].height + 0.46,
                    stroke_color=NAT_WHITE, stroke_width=3.2).move_to(tissue.somas[3].get_center()),
            num_dashes=16,
        )
        w_ring.layout_ok = True
        w_lbl = T("wrong cell", size=24, color=NAT_WHITE, weight=BOLD).next_to(w_ring, RIGHT, buff=0.16)
        self.play(Create(w_ring), FadeIn(w_lbl), run_time=0.65)

        self.at("some targets")
        m_ring = DashedVMobject(
            Ellipse(width=tissue.somas[6].width + 0.36, height=tissue.somas[6].height + 0.46,
                    stroke_color=NAT_WHITE, stroke_width=3.2).move_to(tissue.somas[6].get_center()),
            num_dashes=16,
        )
        m_ring.layout_ok = True
        m_lbl = T("missed target", size=24, color=NAT_WHITE, weight=BOLD).next_to(m_ring, RIGHT, buff=0.16)
        self.play(Create(m_ring), FadeIn(m_lbl), run_time=0.65)

        self.at("check where receptors sit")
        sweep = Line(
            [tissue.frame.get_left()[0], tissue.frame.get_top()[1], 0],
            [tissue.frame.get_left()[0], tissue.frame.get_bottom()[1], 0],
            color=GOLD, stroke_width=4.5,
        )
        sweep.layout_ok = True
        self.play(FadeIn(sweep), run_time=0.15)
        self.play(sweep.animate.shift(RIGHT * tissue.frame.width), run_time=1.2, rate_func=linear)
        self.play(FadeOut(sweep), run_time=0.15)

        self.at("changes target firing")
        # Compact inset on right clear of 'wrong cell' and 'missed target'
        ins = RoundedRectangle(corner_radius=0.14, width=3.85, height=2.35,
                               stroke_color=TEAL_CELL, stroke_width=2.6,
                               fill_color="#0f1117", fill_opacity=0.96).move_to([4.05, -1.15, 0])
        ins.layout_ok = True
        ip = Plot(
            box=(2.62, 5.55, -1.86, -0.58),
            xr=(0, 10), yr=(0, 1.0),
            xticks=[], yticks=[],
            xlabel="drug", ylabel="rate",
            color=GRAY_CELL, size=22, label_size=22,
        )
        exp_fn = lambda t: 0.30 if t < 4.2 else 0.30 + 0.56 * (1 - np.exp(-(t - 4.2) * 1.1))
        fail_fn = lambda t: 0.30
        t_i = ValueTracker(0.05)
        c_exp = ip.live_curve(exp_fn, t_i, color=TEAL_CELL, width=4.2)
        c_exp.layout_ok = True
        c_fail_pts = [ip.pt(x, fail_fn(x)) for x in np.linspace(0, 10, 40)]
        c_fail = DashedVMobject(VMobject(stroke_color=NAT_WHITE, stroke_width=3.0).set_points_as_corners(c_fail_pts), num_dashes=14)
        c_fail.layout_ok = True
        f_lbl = T("failed switch", size=22, color=NAT_WHITE).move_to([4.42, -1.68, 0])
        self.play(FadeIn(ins), FadeIn(ip), Create(c_fail), FadeIn(f_lbl), run_time=0.45)
        self.add(c_exp)
        self.play(t_i.animate.set_value(10.0), run_time=1.35, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 12: s12_grad_enabled (Graduate)
# ------------------------------------------------------------------------------
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        tissue = build_tissue(width=4.2, height=2.95, center=np.array([-3.75, -0.55, 0.0]), pulse_radius=0.05, stroke_w=2.0)
        tissue.start_pulses(n_per_axon=2, seed=57)
        recs = attach_receptors(tissue, [1, 4, 6], kind="boost", scale=0.6)
        self.add(badge, tag, tissue, recs)

        # 1: spinal defensive responses
        self.at("spinal defensive")
        m1_v = ValueTracker(0.1)
        s_in = Arrow([-0.65, 1.35, 0], [0.05, 1.35, 0], color=TEAL_CELL, stroke_width=4.0, buff=0)
        s_node = Circle(radius=0.18, stroke_color=RECEPTOR_BLUE, stroke_width=3.0, fill_opacity=0.2, fill_color=RECEPTOR_BLUE).move_to([0.25, 1.35, 0])
        s_bar_bg = RoundedRectangle(corner_radius=0.05, width=0.28, height=0.85, stroke_color=TEXT, stroke_width=2.0).move_to([0.85, 1.35, 0])
        s_bar = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.04, width=0.18, height=max(0.06, 0.75 * m1_v.get_value()),
            stroke_width=0, fill_color=OUT_PURPLE, fill_opacity=0.92
        ).move_to([0.85, s_bar_bg.get_bottom()[1] + 0.05 + max(0.06, 0.75 * m1_v.get_value()) / 2, 0]))
        s_bar.layout_ok = True
        l1 = T("spinal defensive responses", size=26, color=TEXT, weight=BOLD).move_to([3.55, 1.35, 0])
        self.add(s_in, s_node, s_bar_bg, s_bar)
        self.play(FadeIn(l1, shift=RIGHT * 0.15), m1_v.animate.set_value(0.9), run_time=0.9)

        # 2: skin neurons, reward-like
        self.at("skin neurons")
        ch_l = Rectangle(width=0.58, height=0.62, stroke_color=GRAY_CELL, stroke_width=2.5).move_to([-0.15, -0.35, 0])
        ch_r = Rectangle(width=0.58, height=0.62, stroke_color=TEAL_CELL, stroke_width=2.8, fill_color=TEAL_CELL, fill_opacity=0.18).move_to([0.48, -0.35, 0])
        ch_dot = Dot(radius=0.09, color=DRUG_AMBER).move_to(ch_l.get_center())
        ch_dot.layout_ok = True
        l2 = T("skin neurons, reward-like", size=26, color=TEXT, weight=BOLD).move_to([3.55, -0.35, 0])
        self.play(FadeIn(ch_l), FadeIn(ch_r), FadeIn(ch_dot), FadeIn(l2, shift=RIGHT * 0.15), run_time=0.45)
        self.play(ch_dot.animate.move_to(ch_r.get_center()), run_time=0.65)

        # 3: gut-to-brain sugar preference
        self.at("gut")
        g_node = Circle(radius=0.18, stroke_color=DRUG_AMBER, stroke_width=2.8).move_to([-0.25, -2.05, 0])
        b_node = Circle(radius=0.22, stroke_color=OUT_PURPLE, stroke_width=3.0).move_to([0.75, -1.85, 0])
        gb_line = Line(g_node.get_right(), b_node.get_left(), color=TEAL_CELL, stroke_width=3.5)
        gb_dot = Dot(radius=0.075, color=TEAL_CELL).move_to(gb_line.get_start())
        gb_dot.layout_ok = True
        l3 = T("gut-to-brain sugar preference", size=26, color=TEXT, weight=BOLD).move_to([3.75, -2.05, 0])
        self.play(FadeIn(g_node), FadeIn(b_node), Create(gb_line), FadeIn(l3, shift=RIGHT * 0.15), run_time=0.45)
        self.play(gb_dot.animate.move_to(gb_line.get_end()), run_time=0.75)
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 13: s13_close (badge expands into full HopLadder at left, here=3)
# ------------------------------------------------------------------------------
class S13Close(SpokenScene):
    def construct(self):
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.7,
            y_bottom=-2.75,
            spacing=1.55,
            text_w=5.95,
            hex_h=0.68,
            level_size=22,
            title_size=22,
        )
        tissue = build_tissue(width=4.05, height=3.15, center=np.array([3.55, -0.35, 0.0]), pulse_radius=0.055, stroke_w=2.2)
        recs = attach_receptors(tissue, [1, 4, 6], kind="boost", scale=0.65)
        drugs = VGroup(*[Dot(radius=0.065, color=DRUG_AMBER).move_to(r.get_center() + UP * 0.04) for r in recs])
        for d in drugs:
            d.layout_ok = True
        meter = build_meter(height=2.85, width=0.52, at=[6.08, -0.35, 0], show_refs=False, title="output")
        tissue.teal_rate.set_value(0.55)
        tissue.start_pulses(n_per_axon=2, seed=61)
        tag = scope_tag("schematic")
        self.add(lad, tissue, recs, drugs, meter, tag)

        # Single-word cues from TASK.md, strictly in order
        self.at("chemogenetics")
        r0 = lad.fill(0, "Drug switch for one cell type")
        self.play(
            FadeIn(r0, shift=RIGHT * 0.12),
            tissue.teal_rate.animate.set_value(1.55),
            meter.val.animate.set_value(0.84),
            run_time=0.55,
        )

        self.at("drug")
        r1 = lad.fill(1, "Cre enables receptor production")
        self.play(FadeIn(r1, shift=RIGHT * 0.12), run_time=0.30)

        self.at("activated")
        r2 = lad.fill(2, "Drive for sufficiency, quiet for necessity")
        self.play(FadeIn(r2, shift=RIGHT * 0.12), run_time=0.45)

        self.at("to")
        r3 = lad.fill(3, "Control the drug, verify target cells")
        hl = lad.outline(3, color=GOLD)
        self.play(FadeIn(r3, shift=RIGHT * 0.12), Create(hl), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 14: s14_end (Standard EndCard, verbatim endLine)
# ------------------------------------------------------------------------------
class S14End(EndCard):
    LINE = "Chemogenetics uses drug-activated receptors to test what chosen cells do."
