"""
Complementation Test, From Spare Parts to Controls
===================================================

COLOUR MAP (one colour per concept, kept across every scene):
- BLUE   (C_A)       : gene A / battery / gene A product
- GOLD   (C_B)       : gene B / bulb / gene B product  (also level badge active rung/label per bp_ladder)
- GREEN  (C_GOOD)    : working / growth / rescue / '+'
- RED    (C_BAD)     : broken / mutation '×' / failure / '−'
- GREY   (C_NEUTRAL) : neutral cells, petri dishes, chromosome backbones, group outlines, inactive steps
- TEXT   (C_TEXT)    : plain result text, headings, labels

ONE WORLD CARRIED THROUGH THE FILM:
Two schematic petri dishes ('mutant 1' and 'mutant 2') on 'basic nutrients' medium open the puzzle.
They become two dark flashlights (spare parts analogy), then a schematic diploid/fused cell carrying
two chromosome bars (with BLUE gene A and GOLD gene B blocks) feeding a two-step growth pathway
into a dish readout. At College level, pairs of mutant strains feed a triangular complementation
table (+ growth / − no growth). At Graduate level, the same carried cell tests the cis control and
two exceptions. At the close, the cell + dish return alongside the full HopLadder.

WHAT CHANGES ON SCREEN IN EACH SPOKEN SCENE (and what it is computed from):
- s00_g7_hook       : Two petri dishes hold cells that attempt to divide but stall; red '×' marks hit one gene block per dish, red 'no growth' settles below each, and a '?' chip lands between them.
- s02_g7_analogy    : Dishes morph into two dark flashlights (dead A-battery / dead B-bulb); intact parts slide into a center flashlight whose green beam lights up; then two dead batteries pool and fail with a red '×'.
- s03_hs_recessive  : Hex hops to High school. A two-step growth pathway (A -> B -> ring) breaks when gene A gets a red '×'; a normal chromosome glides in, its A-product token docks, flow completes to GREEN 'rescue'; then resets to mutant 2 (gene B broken) + normal -> GREEN 'rescue'.
- s04_hs_trans      : Two mutant cells merge into one cell with mutant 1 & 2 chromosomes in trans (A× B / A B×); B and A product tokens cross to their own steps and restore GREEN flow; resets to both A×, where B tokens dock but no A product appears and flow stalls RED.
- s05_hs_uses       : Carried cell shrinks left; three schematic objects appear and clear per clause: culture tubes + fused icon ('clinical geneticist'), dish tray ('microbiologist'), signal cell + DNA strand ('cell biologist').
- s06_col_table     : Hex hops to College. A 4×4 triangular table builds; pair insets test a rescuing pair (flies as GREEN '+') and a failing pair (flies as RED '−'); the failing pair gathers into a dashed 'complementation group'.
- s07_col_predict   : Triangular table computes pair outcomes from groups {1,3}, {2}, {4}: (1,3) fills RED '−', the other five fill GREEN '+'; question card slides in beside the table.
- s09_col_answer    : Table slides left; three outlined groups ('1, 3', '2', '4') build as matching table cells highlight; '1 + 1 + 1 = 3 groups' sums term by term and '≥ 3 genes (simple model)' lands.
- s10_grad_controls : Hex hops to Graduate. Carried cell shows cis control (A×B× / AB) -> expected GREEN growth, then dashed RED dominance/inconclusive alternative; then single-mutant dishes alone failing vs. dashed 'control failed' colonies.
- s11_grad_limits   : Two exceptions animate: (1) two differently broken A protein units join into a complex with a GREEN ring (both red marks stay separate); (2) two half-size A and B product piles meet at a 'jointly insufficient' step and stall RED; then three groups return briefly and frame splits 'shared function' vs. 'position (mapping)'.
- s12_grad_enabled  : Three schematic objects appear and clear per clause: gene bar with two A× marks grouped as 'functional gene', fixed DNA 'control site' vs. free 'protein', and an unordered cluster of 'pathway parts'.
- s13_close         : Corner badge expands into full HopLadder at left while each rung fills on its word cue; at right the carried cell shows trans A/B -> GREEN rescue, then resets to A/A -> RED 'no growth'.
"""
import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ concept colors
C_A = BLUE
C_B = GOLD
C_GOOD = GREEN
C_BAD = RED
C_NEUTRAL = GREY
C_TEXT = TEXT
C_CELL_FILL = "#212D3E"
C_DISH_FILL = "#253347"
C_LIGHT_GREY = "#C2CAD6"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Pool parts to restore function",
    "Combine recessive breaks in trans",
    "Group failures to estimate genes",
    "Controls test the inference",
]

# Fixed random seeds for reproducibility
def _rng(seed):
    return np.random.default_rng(seed)


# ------------------------------------------------------------------ level badge
def level_badge(level_index):
    """Consistent mini HopLadder badge in top-left box (x -6.3..-3.6, y 1.7..3.5).
    Four rungs, simplest (0) at bottom to Graduate (3) at top.
    Returns VGroup with .hex, .gold, .label, .rung_y(i), .stand(i), .ladder.
    """
    x = -6.02
    half = 0.20
    y0 = 1.98
    spacing = 0.40
    top_y = y0 + 3 * spacing
    rung_y = lambda i: y0 + i * spacing

    rails = VGroup(
        Line([x - half, y0 - 0.14, 0], [x - half, top_y + 0.18, 0], color=C_TEXT, stroke_width=3.2),
        Line([x + half, y0 - 0.14, 0], [x + half, top_y + 0.18, 0], color=C_TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x - half, rung_y(i), 0], [x + half, rung_y(i), 0], color=C_TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold = Line([x - half * 0.85, rung_y(level_index), 0], [x + half * 0.85, rung_y(level_index), 0],
                color=GOLD, stroke_width=4.5)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hx = hex_mascot(0.38)
    hx.move_to([x, rung_y(level_index) + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.20, (y0 + top_y) / 2, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.55:
        label.scale_to_fit_width(-3.55 - (x + half + 0.20))
        label.move_to([x + half + 0.20, (y0 + top_y) / 2, 0], aligned_edge=LEFT)

    badge = VGroup(rails, rungs, gold, hx, label)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold = gold
    badge.hex = hx
    badge.label = label
    badge.ladder = VGroup(rails, rungs, gold, hx)
    badge.level_index = level_index
    badge._x = x
    badge._y0 = y0
    badge._spacing = spacing
    badge._half = half
    return badge


def hop_badge(scene, badge, new_index, run_time=0.6):
    """Hex hops up one rung on the badge, gold slides up, level name swaps, slight pop."""
    y_new = badge._y0 + new_index * badge._spacing
    stand_new = np.array([badge._x, y_new + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[new_index], size=30, color=GOLD, weight=BOLD)
    new_label.move_to([badge._x + badge._half + 0.20, (badge._y0 + badge._y0 + 3 * badge._spacing) / 2, 0], aligned_edge=LEFT)
    if new_label.get_right()[0] > -3.55:
        new_label.scale_to_fit_width(-3.55 - (badge._x + badge._half + 0.20))
        new_label.move_to([badge._x + badge._half + 0.20, (badge._y0 + badge._y0 + 3 * badge._spacing) / 2, 0], aligned_edge=LEFT)
    old_label = badge.label
    badge.label = new_label
    badge.level_index = new_index
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(stand_new),
        badge.gold.animate.move_to([badge._x, y_new, 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.play(
        badge.hex.animate.shift(DOWN * 0.04),
        rate_func=there_and_back,
        run_time=0.16,
    )


# ------------------------------------------------------------------ shared drawing helpers
def red_x(size=0.28, stroke=5.0):
    """A crisp RED '×' mark for broken genes / parts."""
    g = VGroup(
        Line([-size / 2, -size / 2, 0], [size / 2, size / 2, 0], color=C_BAD, stroke_width=stroke),
        Line([-size / 2, size / 2, 0], [size / 2, -size / 2, 0], color=C_BAD, stroke_width=stroke),
    )
    for m in g:
        m.set_cap_style(CapStyleType.ROUND)
    return g


def gene_block(color, width=0.58, height=0.28, broken=False, label=None):
    """A gene block (A=BLUE, B=GOLD) with optional RED '×' mark."""
    rect = RoundedRectangle(corner_radius=0.06, width=width, height=height,
                            stroke_color=color, stroke_width=2.5,
                            fill_color=color, fill_opacity=0.35 if not broken else 0.12)
    g = VGroup(rect)
    if label:
        t = T(label, size=22, color=C_TEXT, weight=BOLD).move_to(rect)
        t.layout_ok = True
        g.add(t)
    if broken:
        x = red_x(min(width, height) * 0.95, stroke=4.5).move_to(rect)
        x.layout_ok = True
        g.add(x)
    g.rect = rect
    return g


def chromosome_bar(a_broken=False, b_broken=False, width=3.3, label=None):
    """A GRAY chromosome backbone carrying gene A (BLUE) and gene B (GOLD) blocks.
    The backbone always stays intact; breaks mark gene blocks only.
    """
    backbone = Line([-width / 2, 0, 0], [width / 2, 0, 0], color=C_NEUTRAL, stroke_width=8)
    backbone.set_cap_style(CapStyleType.ROUND)
    ga = gene_block(C_A, width=0.68, height=0.36, broken=a_broken, label="A").move_to([-0.75, 0, 0])
    gb = gene_block(C_B, width=0.68, height=0.36, broken=b_broken, label="B").move_to([0.75, 0, 0])
    g = VGroup(backbone, ga, gb)
    g.backbone = backbone
    g.gene_a = ga
    g.gene_b = gb
    if label:
        lab = T(label, size=22, color=C_TEXT).next_to(backbone, LEFT, buff=0.22)
        g.add(lab)
        g.label = lab
    return g


def petri_dish(center, radius=1.25, label=None, seed=7, growing=False, n_cells=9):
    """A schematic petri dish with cells on 'basic nutrients'."""
    c = np.array(center, dtype=float)
    outer = Circle(radius=radius, stroke_color=C_GOOD if growing else C_NEUTRAL,
                   stroke_width=4.0, fill_color=C_DISH_FILL, fill_opacity=0.95).move_to(c)
    rim = Circle(radius=radius * 0.92, stroke_color=C_GOOD if growing else C_NEUTRAL,
                 stroke_width=1.5, stroke_opacity=0.5, fill_opacity=0).move_to(c)
    rng = _rng(seed)
    cells = VGroup()
    for _ in range(n_cells):
        ang = rng.uniform(0, TAU)
        dist = rng.uniform(0.08, radius * 0.68)
        r = rng.uniform(0.11, 0.16) if growing else rng.uniform(0.08, 0.12)
        col = C_GOOD if growing else C_NEUTRAL
        d = Circle(radius=r, stroke_color=col, stroke_width=2.0,
                   fill_color=col, fill_opacity=0.65 if growing else 0.35)
        d.move_to(c + np.array([dist * np.cos(ang), dist * np.sin(ang), 0]))
        cells.add(d)
    g = VGroup(outer, rim, cells)
    g.outer = outer
    g.rim = rim
    g.cells = cells
    g.center = c
    g.radius = radius
    if label:
        lab = T(label, size=26, color=C_TEXT, weight=BOLD).next_to(outer, UP, buff=0.18)
        g.add(lab)
        g.label = lab
    return g


def schematic_cell_with_pathway(center=(-1.0, -0.35, 0), width=6.4, height=4.4):
    """The carried schematic cell containing the two-step growth pathway (A -> B -> ring)."""
    c = np.array(center, dtype=float)
    body = RoundedRectangle(corner_radius=1.1, width=width, height=height,
                            stroke_color=C_NEUTRAL, stroke_width=4.0,
                            fill_color=C_CELL_FILL, fill_opacity=0.95).move_to(c)
    # Pathway sits in lower half of cell
    py = c[1] - height * 0.27
    start_pt = np.array([c[0] - 2.35, py, 0])
    step_a_pos = np.array([c[0] - 1.05, py, 0])
    step_b_pos = np.array([c[0] + 0.55, py, 0])
    ring_pos = np.array([c[0] + 2.05, py, 0])

    step_a = RoundedRectangle(corner_radius=0.12, width=0.95, height=0.58,
                              stroke_color=C_A, stroke_width=3.0,
                              fill_color=C_A, fill_opacity=0.18).move_to(step_a_pos)
    step_a_lbl = T("A", size=24, color=C_TEXT, weight=BOLD).move_to(step_a_pos)
    step_a_lbl.layout_ok = True

    step_b = RoundedRectangle(corner_radius=0.12, width=0.95, height=0.58,
                              stroke_color=C_B, stroke_width=3.0,
                              fill_color=C_B, fill_opacity=0.18).move_to(step_b_pos)
    step_b_lbl = T("B", size=24, color=C_TEXT, weight=BOLD).move_to(step_b_pos)
    step_b_lbl.layout_ok = True

    arr0 = Arrow(start_pt, step_a.get_left() + LEFT * 0.06, buff=0, color=C_TEXT, stroke_width=3.5, max_tip_length_to_length_ratio=0.35)
    arr1 = Arrow(step_a.get_right() + RIGHT * 0.06, step_b.get_left() + LEFT * 0.06, buff=0, color=C_TEXT, stroke_width=3.5, max_tip_length_to_length_ratio=0.35)
    arr2 = Arrow(step_b.get_right() + RIGHT * 0.06, ring_pos + LEFT * 0.42, buff=0, color=C_TEXT, stroke_width=3.5, max_tip_length_to_length_ratio=0.35)

    growth_ring = Circle(radius=0.36, stroke_color=C_GOOD, stroke_width=6.0, fill_color=C_GOOD, fill_opacity=0.25).move_to(ring_pos)
    ring_lbl = T("grow", size=22, color=C_TEXT).next_to(growth_ring, DOWN, buff=0.12)

    g = VGroup(body, arr0, step_a, step_a_lbl, arr1, step_b, step_b_lbl, arr2, growth_ring, ring_lbl)
    g.body = body
    g.arr0, g.arr1, g.arr2 = arr0, arr1, arr2
    g.step_a, g.step_a_lbl = step_a, step_a_lbl
    g.step_b, g.step_b_lbl = step_b, step_b_lbl
    g.growth_ring, g.ring_lbl = growth_ring, ring_lbl
    g.center = c
    g.chrom_y1 = c[1] + height * 0.24
    g.chrom_y2 = c[1] + height * 0.02
    g.chrom_x = c[0] + 0.35
    return g


def dish_readout(center=(4.35, -0.35, 0), radius=1.18, seed=11):
    """Side dish readout linked to the carried schematic cell."""
    d = petri_dish(center, radius=radius, label="basic nutrients", seed=seed, growing=False, n_cells=10)
    status = T("no growth", size=26, color=C_BAD, weight=BOLD).next_to(d.outer, DOWN, buff=0.22)
    g = VGroup(d, status)
    g.dish = d
    g.status = status
    return g


def dish_transition(scene, dish_ro, state="bad", extra_anims=(), run_time=0.65):
    """Atomically transition dish_ro to 'good' / 'bad' / 'neutral' and update dish_ro.submobjects
    so a later FadeOut(dish_ro) ALWAYS removes the current status label (never leaves a ghost).
    """
    d = dish_ro.dish
    old_st = dish_ro.status
    if state == "good":
        new_st = T("growth", size=26, color=C_GOOD, weight=BOLD).next_to(d.outer, DOWN, buff=0.22)
        dish_anims = [
            d.outer.animate.set_stroke(C_GOOD),
            d.rim.animate.set_stroke(C_GOOD),
            d.cells.animate.set_color(C_GOOD).set_fill(C_GOOD, opacity=0.75),
            swap(old_st, new_st, run_time=min(0.45, run_time)),
        ]
    elif state == "bad":
        new_st = T("no growth", size=26, color=C_BAD, weight=BOLD).next_to(d.outer, DOWN, buff=0.22)
        dish_anims = [
            d.outer.animate.set_stroke(C_NEUTRAL),
            d.rim.animate.set_stroke(C_NEUTRAL),
            d.cells.animate.set_color(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.40),
            swap(old_st, new_st, run_time=min(0.45, run_time)),
        ]
    else:
        new_st = T("testing...", size=26, color=C_TEXT).next_to(d.outer, DOWN, buff=0.22)
        dish_anims = [
            d.outer.animate.set_stroke(C_NEUTRAL),
            d.rim.animate.set_stroke(C_NEUTRAL),
            d.cells.animate.set_color(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.40),
            swap(old_st, new_st, run_time=min(0.35, run_time)),
        ]
    scene.play(*dish_anims, *extra_anims, run_time=run_time)
    if old_st in dish_ro.submobjects:
        dish_ro.remove(old_st)
    dish_ro.add(new_st)
    dish_ro.status = new_st


# ------------------------------------------------------------------ realistic code-drawn agar plate
C_AGAR_FILL = "#1C2632"
C_AGAR_INNER = "#161E28"
C_GLASS = "#A9BAC9"
C_COLONY = "#F2EBDA"
C_COLONY_SH = "#0B1016"


def _make_colonies(center, radius, seed=7, count=30):
    """Generate 25-35 varied cream-white dome-shaped colonies with tiny edge shadows and specular highlights."""
    c = np.array(center, dtype=float)
    rng = _rng(seed)
    colonies = VGroup()
    placed = []
    max_r = radius * 0.77
    attempts = 0
    while len(placed) < count and attempts < count * 25:
        attempts += 1
        ang = rng.uniform(0, TAU)
        dist = radius * np.sqrt(rng.uniform(0.02, 0.76 * 0.76))
        px = c[0] + dist * np.cos(ang)
        py = c[1] + dist * np.sin(ang)
        cr = radius * rng.uniform(0.036, 0.072)
        if any(np.hypot(px - qx, py - qy) < (cr + qr) * 0.92 for qx, qy, qr in placed):
            continue
        if np.hypot(px - c[0], py - c[1]) + cr > max_r + radius * 0.04:
            continue
        placed.append((px, py, cr))
        sh = Circle(radius=cr * 1.04, stroke_width=0, fill_color=C_COLONY_SH, fill_opacity=0.55)
        sh.move_to([px + cr * 0.24, py - cr * 0.24, 0])
        dome = Circle(radius=cr, stroke_color="#D8CFB8", stroke_width=max(0.6, cr * 6.0),
                      fill_color=C_COLONY, fill_opacity=0.96)
        dome.move_to([px, py, 0])
        spec = Circle(radius=cr * 0.30, stroke_width=0, fill_color=WHITE, fill_opacity=0.72)
        spec.move_to([px - cr * 0.28, py + cr * 0.28, 0])
        for m in (sh, dome, spec):
            m.layout_ok = True
        colonies.add(VGroup(sh, dome, spec))
    return colonies


def _make_streak_residue(center, radius, seed=7):
    """Subtle pale zigzag streak residue visible on bare translucent agar (zero colonies)."""
    c = np.array(center, dtype=float)
    rng = _rng(seed + 500)
    pts = []
    for k in range(7):
        x = c[0] + radius * (-0.52 + 0.17 * k + rng.uniform(-0.04, 0.04))
        y = c[1] + radius * ((-0.32 if k % 2 == 0 else 0.32) + rng.uniform(-0.07, 0.07))
        pts.append([x, y, 0])
    s1 = VMobject(stroke_color="#CBD6E0", stroke_width=max(1.6, radius * 2.2), stroke_opacity=0.14)
    s1.set_points_smoothly(pts)
    s1.layout_ok = True
    pts2 = [[p[0] + radius * 0.06, p[1] - radius * 0.08, 0] for p in pts[1:6]]
    s2 = VMobject(stroke_color="#CBD6E0", stroke_width=max(1.2, radius * 1.4), stroke_opacity=0.10)
    s2.set_points_smoothly(pts2)
    s2.layout_ok = True
    return VGroup(s1, s2)


def agar_plate(center, radius=1.25, state="bare", seed=7, label=None, label_color=C_TEXT,
               label_size=26, rim_accent=None, dashed_rim=False, show_nutrients=False,
               n_colonies=30):
    """Code-drawn realistic circular petri plate over the plain dark ground.
    state: 'bare' (faint streak residue, zero colonies) or 'growth' (25-35 cream-white dome colonies).
    rim_accent: None | 'good' (thin GREEN) | 'bad' (thin RED).
    """
    c = np.array(center, dtype=float)
    # Soft outer shadow on dark ground
    drop = Circle(radius=radius * 1.03, stroke_width=0, fill_color="#070A0F", fill_opacity=0.55).move_to(c + np.array([0.04, -0.05, 0]))
    drop.layout_ok = True

    # Translucent agar base + subtle inner shadow ring
    agar = Circle(radius=radius * 0.90, stroke_width=0, fill_color=C_AGAR_FILL, fill_opacity=0.92).move_to(c)
    inner_sh = Circle(radius=radius * 0.88, stroke_color="#0B1016", stroke_width=max(4.0, radius * 6.0),
                      stroke_opacity=0.45, fill_opacity=0).move_to(c)
    inner_sh.layout_ok = True

    # Meniscus ring
    meniscus = Circle(radius=radius * 0.82, stroke_color=C_GLASS, stroke_width=max(1.0, radius * 1.2),
                      stroke_opacity=0.22, fill_opacity=0).move_to(c)
    meniscus.layout_ok = True

    # Double-ring translucent glass rim
    glass_outer = Circle(radius=radius, stroke_color=C_GLASS, stroke_width=max(2.6, radius * 2.6),
                         stroke_opacity=0.68, fill_opacity=0).move_to(c)
    glass_inner = Circle(radius=radius * 0.93, stroke_color=C_GLASS, stroke_width=max(1.2, radius * 1.2),
                         stroke_opacity=0.40, fill_opacity=0).move_to(c)
    spec_arc = Arc(radius=radius * 0.965, start_angle=1.78, angle=1.05, arc_center=c,
                   color=WHITE, stroke_width=max(2.0, radius * 2.2), stroke_opacity=0.58)
    spec_arc.set_cap_style(CapStyleType.ROUND)
    spec_arc.layout_ok = True
    spec_arc2 = Arc(radius=radius * 0.895, start_angle=1.92, angle=0.68, arc_center=c,
                    color=WHITE, stroke_width=max(1.1, radius * 1.1), stroke_opacity=0.26)
    spec_arc2.set_cap_style(CapStyleType.ROUND)
    spec_arc2.layout_ok = True

    # Faint streak residue & dome colonies
    streak = _make_streak_residue(c, radius, seed=seed)
    colonies = _make_colonies(c, radius, seed=seed, count=n_colonies)

    # Outer accent rim
    accent_color = C_GOOD if rim_accent == "good" else (C_BAD if rim_accent == "bad" else C_GLASS)
    accent_op = 0.95 if rim_accent in ("good", "bad") else 0.0
    if dashed_rim:
        accent_ring = DashedVMobject(
            Circle(radius=radius * 1.075, stroke_color=accent_color, stroke_width=3.6),
            num_dashes=max(14, int(radius * 14)),
        ).move_to(c)
        accent_ring.set_stroke(opacity=accent_op)
    else:
        accent_ring = Circle(radius=radius * 1.07, stroke_color=accent_color,
                             stroke_width=3.2, stroke_opacity=accent_op, fill_opacity=0).move_to(c)
    accent_ring.layout_ok = True

    g = VGroup(drop, agar, inner_sh, meniscus, streak)
    if state == "growth":
        g.add(colonies)
    g.add(glass_inner, glass_outer, spec_arc2, spec_arc, accent_ring)

    g.drop = drop
    g.agar = agar
    g.inner_sh = inner_sh
    g.meniscus = meniscus
    g.streak = streak
    g.colonies = colonies
    g.glass_outer = glass_outer
    g.glass_inner = glass_inner
    g.spec_arc = spec_arc
    g.accent_ring = accent_ring
    g.center = c
    g.radius = radius
    g.has_colonies = (state == "growth")

    if show_nutrients:
        nut_size = max(22, int(label_size - 4))
        nut_lbl = T("basic nutrients", size=nut_size, color=C_LIGHT_GREY).next_to(glass_outer, DOWN, buff=0.14)
        g.add(nut_lbl)
        g.nut_lbl = nut_lbl

    if label:
        lab = T(label, size=label_size, color=label_color, weight=BOLD).next_to(glass_outer, UP, buff=0.18)
        g.add(lab)
        g.label = lab
    return g


def plate_bloom_colonies(scene, plate, rim_color=C_GOOD, run_time=0.75, extra_anims=()):
    """Rapidly pop cream-white colonies across a bare plate and set thin outer rim accent."""
    if not plate.has_colonies:
        for col in plate.colonies:
            col.set_opacity(1)
        scene.play(
            LaggedStart(*[GrowFromCenter(col) for col in plate.colonies], lag_ratio=0.04),
            plate.accent_ring.animate.set_stroke(rim_color, opacity=0.95),
            *extra_anims,
            run_time=run_time,
        )
        plate.has_colonies = True
    else:
        scene.play(
            plate.accent_ring.animate.set_stroke(rim_color, opacity=0.95),
            *extra_anims,
            run_time=run_time,
        )


def plate_clear_to_bare(scene, plate, rim_color=None, run_time=0.45, extra_anims=()):
    """Clear colonies back to bare translucent agar (faint streak residue, zero colonies)."""
    anims = list(extra_anims)
    if plate.has_colonies:
        anims.append(FadeOut(plate.colonies, run_time=min(0.35, run_time)))
        plate.has_colonies = False
    if rim_color is None:
        anims.append(plate.accent_ring.animate.set_stroke(opacity=0.0))
    else:
        anims.append(plate.accent_ring.animate.set_stroke(rim_color, opacity=0.95))
    scene.play(*anims, run_time=run_time)


def mini_plate_icon(center, radius=0.30, growing=True, seed=7):
    """Small code-drawn agar plate icon for legends and summaries."""
    return agar_plate(
        center, radius=radius,
        state="growth" if growing else "bare",
        seed=seed,
        rim_accent="good" if growing else "bad",
        n_colonies=16 if growing else 0,
    )


def gene_callout_bubble(plate, side="left", broken_color=C_A, seed=1):
    """Crisp zoomed 'schematic' callout bubble at the lower rim of a plate showing one GRAY cell
    with a GRAY chromosome bar and a RED '×' on one gene block.
    """
    edge_pt = plate.center + np.array([0.0, -plate.radius * 0.35, 0])
    b_center = plate.center + np.array([0.0, -plate.radius * 0.40, 0])
    bubble = RoundedRectangle(
        corner_radius=0.22, width=2.15, height=0.98,
        stroke_color=C_LIGHT_GREY, stroke_width=2.4,
        fill_color=C_CELL_FILL, fill_opacity=0.96,
    ).move_to(b_center)
    cell_oval = RoundedRectangle(
        corner_radius=0.28, width=1.65, height=0.62,
        stroke_color=C_NEUTRAL, stroke_width=2.4,
        fill_color="#1A2430", fill_opacity=0.95,
    ).move_to(b_center)
    bar = Line(b_center + LEFT * 0.62, b_center + RIGHT * 0.62, color=C_NEUTRAL, stroke_width=5.0)
    bar.set_cap_style(CapStyleType.ROUND)
    blk = RoundedRectangle(
        corner_radius=0.05, width=0.46, height=0.26,
        stroke_color=broken_color, stroke_width=2.2,
        fill_color=broken_color, fill_opacity=0.20,
    ).move_to(b_center + (LEFT * 0.22 if broken_color == C_A else RIGHT * 0.22))
    rx = red_x(0.28, stroke=4.5).move_to(blk)
    rx.layout_ok = True
    sc_lbl = T("schematic", size=22, color=C_LIGHT_GREY).next_to(bubble, UP, buff=0.06)
    g = VGroup(bubble, cell_oval, bar, blk, rx, sc_lbl)
    g.rx = rx
    g.bubble = bubble
    return g


def flashlight(center, dead_battery=False, dead_bulb=False, scale=1.0, show_parts=True):
    """A schematic flashlight with a BLUE battery and GOLD bulb inside."""
    c = np.array(center, dtype=float)
    tube = RoundedRectangle(corner_radius=0.18, width=2.8 * scale, height=1.25 * scale,
                            stroke_color=C_NEUTRAL, stroke_width=3.5,
                            fill_color=C_CELL_FILL, fill_opacity=0.92).move_to(c)
    head = Polygon(
        tube.get_right() + UP * 0.55 * scale,
        tube.get_right() + RIGHT * 0.75 * scale + UP * 0.85 * scale,
        tube.get_right() + RIGHT * 0.75 * scale + DOWN * 0.85 * scale,
        tube.get_right() + DOWN * 0.55 * scale,
        stroke_color=C_NEUTRAL, stroke_width=3.5, fill_color=C_CELL_FILL, fill_opacity=0.92,
    )
    bat_body = RoundedRectangle(corner_radius=0.06, width=1.1 * scale, height=0.62 * scale,
                                stroke_color=C_A, stroke_width=3.0,
                                fill_color=C_A, fill_opacity=0.22 if dead_battery else 0.55)
    bat_cap = Rectangle(width=0.14 * scale, height=0.28 * scale,
                        stroke_color=C_A, stroke_width=2.0, fill_color=C_A, fill_opacity=0.6).next_to(bat_body, RIGHT, buff=0)
    battery = VGroup(bat_body, bat_cap).move_to(tube.get_center() + LEFT * 0.45 * scale)
    bat_x = None
    if dead_battery:
        bat_x = red_x(0.55 * scale, stroke=5.0).move_to(bat_body)
        bat_x.layout_ok = True
        battery.add(bat_x)

    bulb_circle = Circle(radius=0.34 * scale, stroke_color=C_B, stroke_width=3.2,
                         fill_color=C_B, fill_opacity=0.18 if dead_bulb else 0.65)
    bulb_base = Rectangle(width=0.26 * scale, height=0.22 * scale, stroke_color=C_B,
                          stroke_width=2.0, fill_color=C_B, fill_opacity=0.5).next_to(bulb_circle, LEFT, buff=0)
    bulb = VGroup(bulb_base, bulb_circle).move_to(tube.get_center() + RIGHT * 0.78 * scale)
    bulb_x = None
    if dead_bulb:
        bulb_x = red_x(0.52 * scale, stroke=5.0).move_to(bulb_circle)
        bulb_x.layout_ok = True
        bulb.add(bulb_x)

    g = VGroup(tube, head)
    if show_parts:
        g.add(battery, bulb)
    g.tube, g.head = tube, head
    g.battery, g.bulb = battery, bulb
    g.bat_body, g.bulb_circle = bat_body, bulb_circle
    g.bat_pos = tube.get_center() + LEFT * 0.45 * scale
    g.bulb_pos = tube.get_center() + RIGHT * 0.78 * scale
    g.beam_origin = head.get_right()
    return g


def light_beam(origin, length=2.2, half_h=1.15, color=C_GOOD):
    """A clean schematic light beam emerging from a flashlight head."""
    o = np.array(origin, dtype=float)
    return Polygon(
        o + UP * 0.45,
        o + RIGHT * length + UP * half_h,
        o + RIGHT * length + DOWN * half_h,
        o + DOWN * 0.45,
        stroke_color=color, stroke_width=2.5, fill_color=color, fill_opacity=0.32,
    )


def triangular_table(entries=None, origin=(-2.35, 1.55, 0), cell_s=0.92):
    """Upper-triangular 4×4 complementation table for strains 1..4 (distinct pairs only).
    entries: dict mapping (i, j) with 1 <= i < j <= 4 to '+' or '−'.
    Diagonal and lower half stay blank.
    """
    entries = entries or {}
    ox, oy, _ = origin
    g = VGroup()
    cells = {}
    symbols = {}
    headers_top = VGroup()
    headers_left = VGroup()

    for idx in range(1, 5):
        h_top = T(str(idx), size=28, color=C_TEXT, weight=BOLD).move_to([ox + (idx - 0.5) * cell_s, oy + 0.48, 0])
        h_left = T(str(idx), size=28, color=C_TEXT, weight=BOLD).move_to([ox - 0.50, oy - (idx - 0.5) * cell_s, 0])
        headers_top.add(h_top)
        headers_left.add(h_left)
        g.add(h_top, h_left)

    grid = VGroup()
    for i in range(1, 5):
        for j in range(i + 1, 5):
            cx = ox + (j - 0.5) * cell_s
            cy = oy - (i - 0.5) * cell_s
            box = Square(side_length=cell_s - 0.08, stroke_color=C_NEUTRAL, stroke_width=2.5,
                         fill_color=C_CELL_FILL, fill_opacity=0.9).move_to([cx, cy, 0])
            grid.add(box)
            cells[(i, j)] = box
            if (i, j) in entries:
                sym = entries[(i, j)]
                col = C_GOOD if sym == "+" else C_BAD
                t = T(sym, size=34, color=col, weight=BOLD).move_to(box)
                symbols[(i, j)] = t
                g.add(t)

    g.add(grid)
    # ensure symbols render on top of boxes
    for t in symbols.values():
        g.remove(t)
        g.add(t)

    # Diagonal blank markers subtly implied by empty space
    g.cells = cells
    g.symbols = symbols
    g.headers_top = headers_top
    g.headers_left = headers_left
    g.grid = grid
    return g


def table_legend(at=(2.75, 1.55, 0)):
    """Compact legend for '+ growth' and '− no growth'."""
    p = T("+  growth", size=26, color=C_GOOD, weight=BOLD)
    m = T("−  no growth", size=26, color=C_BAD, weight=BOLD)
    grp = VGroup(p, m).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    box = RoundedRectangle(corner_radius=0.12, width=grp.width + 0.45, height=grp.height + 0.34,
                           stroke_color=C_NEUTRAL, stroke_width=2.0, fill_color=C_CELL_FILL, fill_opacity=0.9)
    grp.move_to(box)
    return VGroup(box, grp).move_to(at)


def compute_table_from_groups(groups):
    """Compute complementation table entries for strains 1..4 from a list of gene groups (sets).
    Same group -> '−', different groups -> '+'.
    """
    group_of = {}
    for gi, grp in enumerate(groups):
        for s in grp:
            group_of[s] = gi
    out = {}
    for i in range(1, 5):
        for j in range(i + 1, 5):
            out[(i, j)] = "−" if group_of[i] == group_of[j] else "+"
    return out


def pathway_cell_v2(center=(-0.6, -0.2, 0), width=5.9, height=4.1):
    """Large outlined GRAY schematic cell with phone-readable 'step A', 'step B', 'growth' pathway."""
    c = np.array(center, dtype=float)
    body = RoundedRectangle(corner_radius=0.85, width=width, height=height,
                            stroke_color=C_NEUTRAL, stroke_width=4.0,
                            fill_color=C_CELL_FILL, fill_opacity=0.95).move_to(c)
    py = c[1] - height * 0.25
    start_pt = np.array([c[0] - width * 0.41, py, 0])
    step_a_pos = np.array([c[0] - width * 0.20, py, 0])
    step_b_pos = np.array([c[0] + width * 0.08, py, 0])
    ring_pos = np.array([c[0] + width * 0.34, py, 0])

    step_a = RoundedRectangle(corner_radius=0.14, width=1.18, height=0.68,
                              stroke_color=C_A, stroke_width=3.2,
                              fill_color=C_A, fill_opacity=0.22).move_to(step_a_pos)
    step_a_lbl = T("step A", size=24, color=C_TEXT, weight=BOLD).move_to(step_a_pos)
    step_a_lbl.layout_ok = True

    step_b = RoundedRectangle(corner_radius=0.14, width=1.18, height=0.68,
                              stroke_color=C_B, stroke_width=3.2,
                              fill_color=C_B, fill_opacity=0.22).move_to(step_b_pos)
    step_b_lbl = T("step B", size=24, color=C_TEXT, weight=BOLD).move_to(step_b_pos)
    step_b_lbl.layout_ok = True

    arr0 = Arrow(start_pt, step_a.get_left() + LEFT * 0.05, buff=0, color=C_NEUTRAL,
                 stroke_width=3.5, max_tip_length_to_length_ratio=0.4)
    arr1 = Arrow(step_a.get_right() + RIGHT * 0.05, step_b.get_left() + LEFT * 0.05, buff=0,
                 color=C_A, stroke_width=3.8, max_tip_length_to_length_ratio=0.38)
    arr2 = Arrow(step_b.get_right() + RIGHT * 0.05, ring_pos + LEFT * 0.42, buff=0,
                 color=C_GOOD, stroke_width=3.8, max_tip_length_to_length_ratio=0.38)

    growth_ring = Circle(radius=0.37, stroke_color=C_NEUTRAL, stroke_width=5.5,
                         fill_color=C_NEUTRAL, fill_opacity=0.14).move_to(ring_pos)
    ring_lbl = T("growth", size=22, color=C_TEXT).next_to(growth_ring, DOWN, buff=0.10)

    sc_lbl = T("schematic", size=22, color=C_LIGHT_GREY).next_to(body, DOWN, buff=0.10)
    sc_lbl.move_to([body.get_left()[0] + 0.9, body.get_bottom()[1] - 0.24, 0])

    g = VGroup(body, arr0, step_a, step_a_lbl, arr1, step_b, step_b_lbl, arr2, growth_ring, ring_lbl, sc_lbl)
    g.body = body
    g.arr0, g.arr1, g.arr2 = arr0, arr1, arr2
    g.step_a, g.step_a_lbl = step_a, step_a_lbl
    g.step_b, g.step_b_lbl = step_b, step_b_lbl
    g.growth_ring, g.ring_lbl = growth_ring, ring_lbl
    g.sc_lbl = sc_lbl
    g.center = c
    g.chrom_y1 = c[1] + height * 0.25
    g.chrom_y2 = c[1] + height * 0.03
    g.chrom_x = c[0] + 0.42
    return g


def chrom_bar_v2(a_broken=False, b_broken=False, width=3.2, label=None, a_offset=0.0, b_offset=0.0,
                 show_gene_labels=True):
    """Whole unbroken GRAY chromosome backbone carrying 'gene A' (BLUE) and 'gene B' (GOLD) blocks."""
    backbone = Line([-width / 2, 0, 0], [width / 2, 0, 0], color=C_NEUTRAL, stroke_width=7.5)
    backbone.set_cap_style(CapStyleType.ROUND)
    ga = gene_block(C_A, width=1.08 if show_gene_labels else 0.72, height=0.40,
                    broken=False, label="gene A" if show_gene_labels else "A").move_to([-0.78, 0, 0])
    gb = gene_block(C_B, width=1.08 if show_gene_labels else 0.72, height=0.40,
                    broken=False, label="gene B" if show_gene_labels else "B").move_to([0.78, 0, 0])
    g = VGroup(backbone, ga, gb)
    g.backbone = backbone
    g.gene_a = ga
    g.gene_b = gb
    g.x_a = None
    g.x_b = None
    if a_broken:
        ga.rect.set_fill(C_A, opacity=0.12)
        xa = red_x(0.34, stroke=5.0).move_to(ga.rect.get_center() + RIGHT * a_offset)
        xa.layout_ok = True
        g.add(xa)
        g.x_a = xa
    if b_broken:
        gb.rect.set_fill(C_B, opacity=0.12)
        xb = red_x(0.34, stroke=5.0).move_to(gb.rect.get_center() + RIGHT * b_offset)
        xb.layout_ok = True
        g.add(xb)
        g.x_b = xb
    if label:
        lab = T(label, size=22, color=C_TEXT, weight=BOLD).next_to(backbone, LEFT, buff=0.18)
        g.add(lab)
        g.label = lab
    return g


# ================================================================== SCENES
class S00G7Hook(SpokenScene):
    """Two bare realistic agar plates ('mutant 1', 'mutant 2') on 'basic nutrients' with LEVEL BADGE on Grade 7."""

    def construct(self):
        badge = level_badge(0)
        bg_label = T("basic nutrients", size=26, color=C_LIGHT_GREY).move_to([0, -2.95, 0])
        d1 = agar_plate([-3.25, -0.05, 0], radius=1.82, state="bare", seed=101,
                        label="mutant 1", label_size=30, rim_accent=None, n_colonies=0)
        d2 = agar_plate([3.25, -0.05, 0], radius=1.82, state="bare", seed=202,
                        label="mutant 2", label_size=30, rim_accent=None, n_colonies=0)

        self.play(FadeIn(badge), FadeIn(d1), FadeIn(d2), FadeIn(bg_label), run_time=0.80)

        self.at("broken gene")
        b1 = gene_callout_bubble(d1, side="left", broken_color=C_A, seed=1)
        b2 = gene_callout_bubble(d2, side="right", broken_color=C_B, seed=2)
        self.play(FadeIn(b1, shift=UP * 0.15), FadeIn(b2, shift=UP * 0.15), run_time=0.55)
        self.play(
            b1.rx.animate.scale(1.25),
            b2.rx.animate.scale(1.25),
            rate_func=there_and_back,
            run_time=0.50,
        )

        self.at("cannot grow")
        ng1 = T("no growth (bare plate)", size=26, color=C_BAD, weight=BOLD).next_to(d1.glass_outer, DOWN, buff=0.22)
        ng2 = T("no growth (bare plate)", size=26, color=C_BAD, weight=BOLD).next_to(d2.glass_outer, DOWN, buff=0.22)
        self.play(
            d1.accent_ring.animate.set_stroke(C_BAD, opacity=0.95),
            d2.accent_ring.animate.set_stroke(C_BAD, opacity=0.95),
            FadeIn(ng1, shift=UP * 0.1),
            FadeIn(ng2, shift=UP * 0.1),
            run_time=0.65,
        )

        self.at("a complementation test asks")
        title_bg = RoundedRectangle(corner_radius=0.18, width=4.3, height=0.68,
                                    stroke_color=C_TEXT, stroke_width=2.5,
                                    fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([0.35, 2.72, 0])
        title_t = T("complementation test", size=28, color=C_TEXT, weight=BOLD).move_to(title_bg)
        title_chip = VGroup(title_bg, title_t)
        self.play(FadeIn(title_chip, shift=DOWN * 0.12), run_time=0.65)

        self.at("same gene")
        q_box = RoundedRectangle(corner_radius=0.22, width=1.12, height=1.12,
                                 stroke_color=C_TEXT, stroke_width=3.8,
                                 fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([0, -0.05, 0])
        q_txt = T("?", size=54, color=C_TEXT, weight=BOLD).move_to(q_box)
        q_chip = VGroup(q_box, q_txt)
        q_sub = T("same gene,\nor different?", size=24, color=C_TEXT, weight=BOLD).next_to(q_chip, DOWN, buff=0.20)
        self.play(GrowFromCenter(q_chip), FadeIn(q_sub), run_time=0.55)
        self.play(q_chip.animate.scale(1.12), rate_func=there_and_back, run_time=0.55)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Complementation Test, From Spare Parts to Controls"


class S02G7Analogy(SpokenScene):
    """Continue directly from the two bare agar plates in s00; schematic cell pathway + colony/bare plate readout."""

    def construct(self):
        badge = level_badge(0)
        # Start from the two bare agar plates positioned as in s00
        p1_start = agar_plate([-3.25, -0.05, 0], radius=1.82, state="bare", seed=101,
                              label="mutant 1", label_size=30, rim_accent="bad", n_colonies=0)
        p2_start = agar_plate([3.25, -0.05, 0], radius=1.82, state="bare", seed=202,
                              label="mutant 2", label_size=30, rim_accent="bad", n_colonies=0)
        self.add(badge, p1_start, p2_start)

        # Target stacked plates on the left (~20% width)
        p1_small = agar_plate([-5.05, 0.35, 0], radius=0.68, state="bare", seed=101,
                              label="mutant 1", label_size=22, rim_accent="bad", n_colonies=0)
        p2_small = agar_plate([-5.05, -1.70, 0], radius=0.68, state="bare", seed=202,
                              label="mutant 2", label_size=22, rim_accent="bad", n_colonies=0)

        # Center (~48% width): large schematic cell with two-step pathway
        cell = pathway_cell_v2(center=(-0.45, -0.25, 0), width=5.95, height=4.15)
        # Right (~32% width): large realistic agar plate on 'basic nutrients'
        read_plate = agar_plate([4.45, -0.15, 0], radius=1.42, state="bare", seed=307,
                                show_nutrients=True, label_size=26, rim_accent=None, n_colonies=32)

        self.at("growth needs gene")
        self.play(
            ReplacementTransform(p1_start, p1_small),
            ReplacementTransform(p2_start, p2_small),
            FadeIn(cell),
            FadeIn(read_plate),
            run_time=0.80,
        )
        # Pulse step A (BLUE)
        self.play(
            cell.step_a.animate.set_fill(C_A, opacity=0.58),
            rate_func=there_and_back,
            run_time=0.65,
        )

        self.at("then gene")
        # Pulse step B (GOLD)
        self.play(
            cell.step_b.animate.set_fill(C_B, opacity=0.58),
            rate_func=there_and_back,
            run_time=0.65,
        )

        self.at("now put both")
        m1 = chrom_bar_v2(a_broken=True, b_broken=False, width=3.15, label="mutant 1").move_to(
            [cell.chrom_x + 0.02, cell.chrom_y1, 0]
        )
        m2 = chrom_bar_v2(a_broken=False, b_broken=True, width=3.15, label="mutant 2").move_to(
            [cell.chrom_x + 0.02, cell.chrom_y2, 0]
        )
        arc1 = CurvedArrow(p1_small.glass_outer.get_right() + RIGHT * 0.08,
                           m1.label.get_left() + LEFT * 0.14,
                           angle=-0.22, color=C_NEUTRAL, stroke_width=3.2)
        arc2 = CurvedArrow(p2_small.glass_outer.get_right() + RIGHT * 0.08,
                           m2.label.get_left() + LEFT * 0.14,
                           angle=0.22, color=C_NEUTRAL, stroke_width=3.2)
        self.play(Create(arc1), Create(arc2), FadeIn(m1, shift=RIGHT * 0.25), FadeIn(m2, shift=RIGHT * 0.25),
                  run_time=0.95)
        self.play(FadeOut(arc1), FadeOut(arc2), run_time=0.35)

        self.at("if each brings")
        # Intact BLUE gene A from mutant 2 feeds step A; intact GOLD gene B from mutant 1 feeds step B
        tok_a = Circle(radius=0.14, stroke_color=C_A, stroke_width=2.5, fill_color=C_A, fill_opacity=0.95).move_to(
            m2.gene_a.get_center()
        )
        tok_b = Circle(radius=0.14, stroke_color=C_B, stroke_width=2.5, fill_color=C_B, fill_opacity=0.95).move_to(
            m1.gene_b.get_center()
        )
        flow_dot = Dot(cell.arr0.get_start(), radius=0.12, color=C_GOOD)
        self.play(
            tok_a.animate.move_to(cell.step_a.get_center() + UP * 0.46),
            tok_b.animate.move_to(cell.step_b.get_center() + UP * 0.46),
            run_time=0.85,
        )
        self.play(
            cell.arr1.animate.set_color(C_GOOD),
            cell.arr2.animate.set_color(C_GOOD),
            cell.growth_ring.animate.set_stroke(C_GOOD).set_fill(C_GOOD, opacity=0.35),
            flow_dot.animate.move_to(cell.growth_ring.get_center()),
            run_time=0.75,
        )
        self.play(FadeOut(flow_dot), run_time=0.20)

        self.at("colonies grow")
        lbl_good = T("growth: different genes", size=24, color=C_GOOD, weight=BOLD).next_to(
            read_plate.glass_outer, UP, buff=0.22
        )
        plate_bloom_colonies(self, read_plate, rim_color=C_GOOD, run_time=0.85,
                             extra_anims=(FadeIn(lbl_good, shift=UP * 0.08),))

        self.at("if both broke")
        m2_same = chrom_bar_v2(a_broken=True, b_broken=False, width=3.15, label="mutant 2", a_offset=0.18).move_to(
            [cell.chrom_x + 0.02, cell.chrom_y2, 0]
        )
        stall_x = red_x(0.46, stroke=6.0).move_to(cell.arr1.get_center())
        stall_x.layout_ok = True
        plate_clear_to_bare(
            self, read_plate, rim_color=None, run_time=0.55,
            extra_anims=(
                FadeOut(tok_a), FadeOut(tok_b), FadeOut(lbl_good),
                swap(m2, m2_same, run_time=0.45),
                cell.step_a.animate.set_stroke(C_NEUTRAL).set_fill(C_A, opacity=0.08),
                cell.arr1.animate.set_color(C_NEUTRAL),
                cell.arr2.animate.set_color(C_NEUTRAL),
                cell.growth_ring.animate.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12),
                Create(stall_x),
            ),
        )

        self.at("the plate usually stays bare")
        lbl_bad = T("bare: same gene", size=26, color=C_BAD, weight=BOLD).next_to(
            read_plate.glass_outer, UP, buff=0.22
        )
        self.play(
            read_plate.accent_ring.animate.set_stroke(C_BAD, opacity=0.95),
            FadeIn(lbl_bad, shift=UP * 0.08),
            run_time=0.65,
        )
        self.finish()


class S04HsTrans(SpokenScene):
    """Hex hops to High school. Trans bracket defines opposite sets; complement vs fail; recessive check strip."""

    def construct(self):
        badge = level_badge(0)
        cell = pathway_cell_v2(center=(-1.55, -0.30, 0), width=6.75, height=4.25)
        cell.step_a.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12)
        cell.step_b.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12)
        cell.arr1.set_color(C_NEUTRAL)
        cell.arr2.set_color(C_NEUTRAL)
        read_plate = agar_plate([4.35, -0.25, 0], radius=1.42, state="bare", seed=409,
                                show_nutrients=True, label_size=26, rim_accent=None, n_colonies=32)
        self.add(badge, cell, read_plate)

        self.at("mate or fuse two mutants")
        hop_badge(self, badge, 1, run_time=0.60)
        mini1 = RoundedRectangle(corner_radius=0.32, width=1.22, height=0.68,
                                 stroke_color=C_NEUTRAL, stroke_width=3.0,
                                 fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([-5.60, 0.72, 0])
        mini1_t = T("m1", size=24, color=C_TEXT, weight=BOLD).move_to(mini1)
        mini2 = RoundedRectangle(corner_radius=0.32, width=1.22, height=0.68,
                                 stroke_color=C_NEUTRAL, stroke_width=3.0,
                                 fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([-5.60, -0.18, 0])
        mini2_t = T("m2", size=24, color=C_TEXT, weight=BOLD).move_to(mini2)
        self.play(FadeIn(mini1), FadeIn(mini1_t), FadeIn(mini2), FadeIn(mini2_t), run_time=0.45)

        m1 = chrom_bar_v2(a_broken=True, b_broken=False, width=3.25, label="mutant 1").move_to(
            [cell.chrom_x + 0.08, cell.chrom_y1, 0]
        )
        m2 = chrom_bar_v2(a_broken=False, b_broken=True, width=3.25, label="mutant 2").move_to(
            [cell.chrom_x + 0.08, cell.chrom_y2, 0]
        )
        self.play(
            FadeOut(mini1), FadeOut(mini1_t), FadeOut(mini2), FadeOut(mini2_t),
            FadeIn(m1, shift=RIGHT * 0.2), FadeIn(m2, shift=RIGHT * 0.2),
            run_time=0.65,
        )

        self.at("breaks on opposite")
        trans_line = Line(m1.x_a.get_center(), m2.x_b.get_center(), color=C_TEXT, stroke_width=3.5)
        trans_line.layout_ok = True
        self.play(Create(trans_line), run_time=0.65)

        self.at("that is trans")
        trans_bg = RoundedRectangle(corner_radius=0.14, width=1.65, height=0.66,
                                    stroke_color=C_TEXT, stroke_width=2.5,
                                    fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([0.45, 2.55, 0])
        trans_lbl = T("trans", size=28, color=C_TEXT, weight=BOLD).move_to(trans_bg)
        trans_sub = T("opposite sets", size=24, color=C_LIGHT_GREY).next_to(trans_bg, RIGHT, buff=0.22)
        trans_chip = VGroup(trans_bg, trans_lbl, trans_sub)
        self.play(FadeIn(trans_chip, shift=DOWN * 0.1), run_time=0.50)

        self.at("different genes usually complement")
        tok_a = Circle(radius=0.14, stroke_color=C_A, stroke_width=2.5, fill_color=C_A, fill_opacity=0.95).move_to(
            m2.gene_a.get_center()
        )
        tok_b = Circle(radius=0.14, stroke_color=C_B, stroke_width=2.5, fill_color=C_B, fill_opacity=0.95).move_to(
            m1.gene_b.get_center()
        )
        flow = Dot(cell.arr0.get_start(), radius=0.12, color=C_GOOD)
        self.play(
            tok_a.animate.move_to(cell.step_a.get_center() + UP * 0.46),
            tok_b.animate.move_to(cell.step_b.get_center() + UP * 0.46),
            run_time=0.80,
        )
        self.play(
            cell.step_a.animate.set_stroke(C_A).set_fill(C_A, opacity=0.28),
            cell.step_b.animate.set_stroke(C_B).set_fill(C_B, opacity=0.28),
            cell.arr1.animate.set_color(C_GOOD),
            cell.arr2.animate.set_color(C_GOOD),
            cell.growth_ring.animate.set_stroke(C_GOOD).set_fill(C_GOOD, opacity=0.32),
            flow.animate.move_to(cell.growth_ring.get_center()),
            run_time=0.65,
        )
        self.play(FadeOut(flow), run_time=0.15)

        self.at("grow colonies")
        verdict_ok = T("complement\n(colonies)", size=26, color=C_GOOD, weight=BOLD).next_to(
            read_plate.glass_outer, UP, buff=0.18
        )
        plate_bloom_colonies(self, read_plate, rim_color=C_GOOD, run_time=0.75,
                             extra_anims=(FadeIn(verdict_ok),))

        self.at("the same gene broken twice")
        m1_same = chrom_bar_v2(a_broken=True, b_broken=False, width=3.25, label="mutant 1", a_offset=-0.22).move_to(
            [cell.chrom_x + 0.08, cell.chrom_y1, 0]
        )
        m2_same = chrom_bar_v2(a_broken=True, b_broken=False, width=3.25, label="mutant 2", a_offset=0.22).move_to(
            [cell.chrom_x + 0.08, cell.chrom_y2, 0]
        )
        trans_line_same = Line(m1_same.x_a.get_center(), m2_same.x_a.get_center(), color=C_TEXT, stroke_width=3.5)
        trans_line_same.layout_ok = True
        tok_b2 = Circle(radius=0.14, stroke_color=C_B, stroke_width=2.5, fill_color=C_B, fill_opacity=0.95).move_to(
            m2_same.gene_b.get_center()
        )
        plate_clear_to_bare(
            self, read_plate, rim_color=None, run_time=0.55,
            extra_anims=(
                FadeOut(tok_a), FadeOut(tok_b), FadeOut(verdict_ok),
                swap(m1, m1_same, run_time=0.45),
                swap(m2, m2_same, run_time=0.45),
                swap(trans_line, trans_line_same, run_time=0.45),
                cell.step_a.animate.set_stroke(C_NEUTRAL).set_fill(C_A, opacity=0.08),
                cell.arr1.animate.set_color(C_NEUTRAL),
                cell.arr2.animate.set_color(C_NEUTRAL),
                cell.growth_ring.animate.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12),
            ),
        )
        self.play(tok_b2.animate.move_to(cell.step_b.get_center() + UP * 0.46), run_time=0.55)

        self.at("fails to complement")
        stall_x = red_x(0.34, stroke=5.2).move_to(cell.arr1.get_center())
        stall_x.layout_ok = True
        verdict_bad = T("fail to complement\n(bare plate)", size=25, color=C_BAD, weight=BOLD).next_to(
            read_plate.glass_outer, UP, buff=0.18
        )
        self.play(
            Create(stall_x),
            read_plate.accent_ring.animate.set_stroke(C_BAD, opacity=0.95),
            FadeIn(verdict_bad),
            run_time=0.65,
        )

        self.at("each mutation must be recessive")
        # Fade main view into a crisp centered recessive check strip
        strip_box = RoundedRectangle(corner_radius=0.35, width=7.2, height=2.55,
                                     stroke_color=C_NEUTRAL, stroke_width=3.5,
                                     fill_color=C_CELL_FILL, fill_opacity=0.96).move_to([-1.25, -0.35, 0])
        r_m1 = chrom_bar_v2(a_broken=True, b_broken=False, width=3.25, label="mutant 1").move_to([-0.85, 0.25, 0])
        r_norm = chrom_bar_v2(a_broken=False, b_broken=False, width=3.25, label="normal").move_to([-0.85, -0.82, 0])
        r_arr = Arrow(strip_box.get_right() + RIGHT * 0.12, [3.25, -0.35, 0], color=C_GOOD, stroke_width=4.5, buff=0)
        r_plate = agar_plate([4.35, -0.35, 0], radius=0.95, state="growth", seed=419,
                             rim_accent="good", n_colonies=24)
        r_lbl = T("recessive = rescued\nby 1 normal copy", size=24, color=C_GOOD, weight=BOLD).next_to(
            r_plate.glass_outer, DOWN, buff=0.22
        )
        self.play(
            FadeOut(cell), FadeOut(m1_same), FadeOut(m2_same), FadeOut(trans_line_same),
            FadeOut(trans_chip), FadeOut(tok_b2), FadeOut(stall_x), FadeOut(read_plate), FadeOut(verdict_bad),
            FadeIn(strip_box), FadeIn(r_m1), FadeIn(r_norm),
            run_time=0.65,
        )

        self.at("one normal copy rescues")
        self.play(Create(r_arr), FadeIn(r_plate), FadeIn(r_lbl), run_time=0.70)
        self.finish()


class S05HsUses(SpokenScene):
    """Calm, centered three-part horizontal layout: one clinical genetics example (no people, no crowded cards)."""

    def construct(self):
        badge = level_badge(1)
        title_bg = RoundedRectangle(corner_radius=0.18, width=5.65, height=0.82,
                                    stroke_color=C_TEXT, stroke_width=2.5,
                                    fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([0.45, 2.72, 0])
        title_t = T("example: clinical genetics", size=27, color=C_TEXT, weight=BOLD).move_to(title_bg)
        title_chip = VGroup(title_bg, title_t)
        sc_tag = T("schematic", size=22, color=C_LIGHT_GREY).move_to([0.45, -3.10, 0])

        # Left third: two cell-culture tubes ('patient 1', 'patient 2') holding a GRAY cell with RED 'x'
        def make_tube(label_txt, y_pos, broken_color):
            tube = RoundedRectangle(corner_radius=0.22, width=1.12, height=1.55,
                                    stroke_color=C_LIGHT_GREY, stroke_width=2.8,
                                    fill_color=C_CELL_FILL, fill_opacity=0.92).move_to([-4.25, y_pos, 0])
            c_in = RoundedRectangle(corner_radius=0.20, width=0.82, height=0.46,
                                    stroke_color=C_NEUTRAL, stroke_width=2.2,
                                    fill_color="#1A2430", fill_opacity=0.95).move_to(tube.get_center() + DOWN * 0.12)
            bar = Line(c_in.get_left() + RIGHT * 0.10, c_in.get_right() + LEFT * 0.10,
                       color=C_NEUTRAL, stroke_width=3.8)
            rx = red_x(0.24, stroke=4.0).move_to(bar.get_center() + (LEFT * 0.14 if broken_color == C_A else RIGHT * 0.14))
            rx.layout_ok = True
            lbl = T(label_txt, size=24, color=C_TEXT, weight=BOLD).next_to(tube, DOWN, buff=0.14)
            return VGroup(tube, c_in, bar, rx, lbl)

        pt1 = make_tube("patient 1", 0.72, C_A)
        pt2 = make_tube("patient 2", -1.45, C_B)
        self.add(badge, title_chip, sc_tag, pt1, pt2)

        self.at("clinical geneticists")
        self.play(
            pt1.animate.scale(1.06),
            pt2.animate.scale(1.06),
            rate_func=there_and_back,
            run_time=0.65,
        )

        # Center third: fused cell matching two-bar trans layout from s04
        self.at("fuse cells from two patients")
        f_box = RoundedRectangle(corner_radius=0.75, width=3.55, height=2.45,
                                 stroke_color=C_NEUTRAL, stroke_width=3.8,
                                 fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([-0.25, -0.35, 0])
        f_lbl = T("fused cell", size=26, color=C_TEXT, weight=BOLD).next_to(f_box, UP, buff=0.18)
        def gray_bar(y, xdx):
            bar = Line([-0.25 - 1.225, y, 0], [-0.25 + 1.225, y, 0], color=C_NEUTRAL, stroke_width=7)
            rx = red_x(0.26, stroke=4.5).move_to([-0.25 + xdx, y, 0])
            rx.layout_ok = True
            return VGroup(bar, rx)
        fb1 = gray_bar(0.10, -0.60)
        fb2 = gray_bar(-0.82, 0.60)
        which_lbl = T("which gene?", size=28, color=WHITE, weight=BOLD).next_to(f_box, DOWN, buff=0.18)
        a1 = Arrow(pt1[0].get_right() + RIGHT * 0.08, f_box.get_left() + UP * 0.45 + LEFT * 0.08,
                   color=C_LIGHT_GREY, stroke_width=3.2, buff=0)
        a2 = Arrow(pt2[0].get_right() + RIGHT * 0.08, f_box.get_left() + DOWN * 0.45 + LEFT * 0.08,
                   color=C_LIGHT_GREY, stroke_width=3.2, buff=0)
        fused_grp = VGroup(f_box, f_lbl, fb1, fb2)
        self.play(Create(a1), Create(a2), FadeIn(fused_grp, scale=0.92), run_time=0.80)

        # Right third: two stacked schematic fused-cell culture-dish readouts (no agar colonies)
        self.at("to check whether")
        self.play(FadeIn(which_lbl), run_time=0.4)
        d_good = Circle(radius=0.62, stroke_color=C_GOOD, stroke_width=4.0,
                        fill_color=C_GOOD, fill_opacity=0.22).move_to([3.95, 0.72, 0])
        dg_in = Circle(radius=0.22, stroke_color=C_GOOD, stroke_width=2.5,
                       fill_color=C_GOOD, fill_opacity=0.55).move_to(d_good)
        dg_lbl = T("function restored:\ndifferent genes", size=22, color=C_GOOD, weight=BOLD).next_to(
            d_good, DOWN, buff=0.14
        )
        g_good = VGroup(d_good, dg_in, dg_lbl)

        d_bad = Circle(radius=0.62, stroke_color=C_BAD, stroke_width=4.0,
                       fill_color=C_BAD, fill_opacity=0.16).move_to([3.95, -1.52, 0])
        db_x = red_x(0.45, stroke=5.0).move_to(d_bad)
        db_x.layout_ok = True
        db_lbl = T("still broken:\nsame gene", size=22, color=C_BAD, weight=BOLD).next_to(
            d_bad, DOWN, buff=0.14
        )
        g_bad = VGroup(d_bad, db_x, db_lbl)

        ar_ok = Arrow(f_box.get_right() + RIGHT * 0.08, d_good.get_left() + LEFT * 0.10,
                      color=C_GOOD, stroke_width=3.2, buff=0)
        ar_no = Arrow(f_box.get_right() + RIGHT * 0.08, d_bad.get_left() + LEFT * 0.10,
                      color=C_BAD, stroke_width=3.2, buff=0)
        self.play(Create(ar_ok), FadeIn(g_good), Create(ar_no), FadeIn(g_bad), run_time=0.80)
        self.play(g_good.animate.scale(1.06), g_bad.animate.scale(1.06), rate_func=there_and_back, run_time=0.55)
        self.finish()


class S06ColTable(SpokenScene):
    """Hex hops to College. Triangular table fills from realistic agar plate test insets; failing pair forms a group."""

    def construct(self):
        badge = level_badge(1)
        tbl = triangular_table(entries={}, origin=(-3.25, 0.90, 0), cell_s=0.92)
        sc_lbl = T("schematic", size=22, color=C_LIGHT_GREY).next_to(tbl, DOWN, buff=0.22)
        nut_lbl = T("basic nutrients", size=22, color=C_LIGHT_GREY).next_to(sc_lbl, DOWN, buff=0.10)

        # Top-right corner legend with miniature code-drawn agar plates
        leg_bg = RoundedRectangle(corner_radius=0.14, width=3.55, height=1.60,
                                  stroke_color=C_NEUTRAL, stroke_width=2.2,
                                  fill_color=C_CELL_FILL, fill_opacity=0.94).move_to([4.15, 2.30, 0])
        mp_ok = mini_plate_icon([2.95, 2.66, 0], radius=0.28, growing=True, seed=601)
        lt_ok = T("+  growth", size=24, color=C_GOOD, weight=BOLD).move_to([4.48, 2.66, 0])
        mp_no = mini_plate_icon([2.95, 1.94, 0], radius=0.28, growing=False, seed=602)
        lt_no = T("−  no growth", size=24, color=C_BAD, weight=BOLD).move_to([4.58, 1.94, 0])
        leg = VGroup(leg_bg, mp_ok, lt_ok, mp_no, lt_no)
        self.add(badge, tbl, sc_lbl, nut_lbl, leg)

        self.at("to sort many")
        hop_badge(self, badge, 2, run_time=0.60)

        # Right third inset area (strictly one inset at a time)
        inset_box = RoundedRectangle(corner_radius=0.18, width=3.65, height=1.22,
                                     stroke_color=C_NEUTRAL, stroke_width=2.8,
                                     fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([3.95, 0.18, 0])
        in_plate = agar_plate([3.95, -1.78, 0], radius=0.92, state="bare", seed=611,
                              rim_accent=None, n_colonies=26)

        self.at("test every pair")
        c1 = Circle(radius=0.30, stroke_color=C_A, stroke_width=3.0, fill_color=C_A, fill_opacity=0.32).move_to([3.05, 0.18, 0])
        c1_t = T("1", size=24, color=C_TEXT, weight=BOLD).move_to(c1)
        c2 = Circle(radius=0.30, stroke_color=C_B, stroke_width=3.0, fill_color=C_B, fill_opacity=0.32).move_to([4.85, 0.18, 0])
        c2_t = T("2", size=24, color=C_TEXT, weight=BOLD).move_to(c2)
        pair_lbl1 = T("pair 1 + 2", size=24, color=C_TEXT, weight=BOLD).next_to(inset_box, UP, buff=0.12)
        self.play(FadeIn(inset_box), FadeIn(in_plate), FadeIn(c1), FadeIn(c1_t), FadeIn(c2), FadeIn(c2_t),
                  FadeIn(pair_lbl1), run_time=0.55)
        self.play(
            VGroup(c1, c1_t).animate.move_to([3.58, 0.18, 0]),
            VGroup(c2, c2_t).animate.move_to([4.32, 0.18, 0]),
            tbl.cells[(1, 2)].animate.set_stroke(C_TEXT, width=3.5),
            run_time=0.75,
        )

        self.at("a plus means growth")
        st_ok = T("growth", size=24, color=C_GOOD, weight=BOLD).next_to(in_plate.glass_outer, DOWN, buff=0.16)
        plus_fly = T("+", size=36, color=C_GOOD, weight=BOLD).move_to(in_plate.center)
        plate_bloom_colonies(self, in_plate, rim_color=C_GOOD, run_time=0.65,
                             extra_anims=(FadeIn(st_ok),))
        self.play(
            FadeIn(plus_fly),
            plus_fly.animate.move_to(tbl.cells[(1, 2)].get_center()),
            tbl.cells[(1, 2)].animate.set_stroke(C_GOOD, width=3.5),
            run_time=0.70,
        )

        self.at("a minus means no growth")
        c3 = Circle(radius=0.30, stroke_color=C_A, stroke_width=3.0, fill_color=C_A, fill_opacity=0.32).move_to([3.05, 0.18, 0])
        c3_t = T("1", size=24, color=C_TEXT, weight=BOLD).move_to(c3)
        c4 = Circle(radius=0.30, stroke_color=C_A, stroke_width=3.0, fill_color=C_A, fill_opacity=0.32).move_to([4.85, 0.18, 0])
        c4_t = T("3", size=24, color=C_TEXT, weight=BOLD).move_to(c4)
        pair_lbl2 = T("pair 1 + 3", size=24, color=C_TEXT, weight=BOLD).next_to(inset_box, UP, buff=0.12)
        plate_clear_to_bare(
            self, in_plate, rim_color=C_BAD, run_time=0.50,
            extra_anims=(
                FadeOut(c1), FadeOut(c1_t), FadeOut(c2), FadeOut(c2_t), FadeOut(st_ok),
                swap(pair_lbl1, pair_lbl2, run_time=0.35),
                FadeIn(c3), FadeIn(c3_t), FadeIn(c4), FadeIn(c4_t),
                tbl.cells[(1, 3)].animate.set_stroke(C_TEXT, width=3.5),
            ),
        )
        st_bad = T("no growth", size=24, color=C_BAD, weight=BOLD).next_to(in_plate.glass_outer, DOWN, buff=0.16)
        minus_fly = T("−", size=36, color=C_BAD, weight=BOLD).move_to(in_plate.center)
        self.play(
            VGroup(c3, c3_t).animate.move_to([3.58, 0.18, 0]),
            VGroup(c4, c4_t).animate.move_to([4.32, 0.18, 0]),
            FadeIn(st_bad),
            run_time=0.55,
        )
        self.play(
            FadeIn(minus_fly),
            minus_fly.animate.move_to(tbl.cells[(1, 3)].get_center()),
            tbl.cells[(1, 3)].animate.set_stroke(C_BAD, width=4.0),
            run_time=0.70,
        )

        self.at("complementation group")
        # Highlight row/col 1 and 3 and show dashed outline around copied strain chips
        g_c1 = Circle(radius=0.36, stroke_color=C_A, stroke_width=3.2, fill_color=C_A, fill_opacity=0.32).move_to([3.30, -0.55, 0])
        g_c1_t = T("1", size=28, color=C_TEXT, weight=BOLD).move_to(g_c1)
        g_c3 = Circle(radius=0.36, stroke_color=C_A, stroke_width=3.2, fill_color=C_A, fill_opacity=0.32).move_to([4.60, -0.55, 0])
        g_c3_t = T("3", size=28, color=C_TEXT, weight=BOLD).move_to(g_c3)
        grp_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.35, width=2.85, height=1.32,
                             stroke_color=C_LIGHT_GREY, stroke_width=3.4),
            num_dashes=22,
        ).move_to([3.95, -0.55, 0])
        grp_lbl = T("complementation group", size=24, color=C_TEXT, weight=BOLD).next_to(grp_box, DOWN, buff=0.22)
        grp_sub = T("usually 1 gene", size=22, color=C_LIGHT_GREY).next_to(grp_lbl, DOWN, buff=0.10)
        self.play(
            FadeOut(inset_box), FadeOut(pair_lbl2), FadeOut(c3), FadeOut(c3_t), FadeOut(c4), FadeOut(c4_t),
            FadeOut(in_plate), FadeOut(st_bad),
            tbl.headers_left[0].animate.set_color(C_BAD),
            tbl.headers_top[2].animate.set_color(C_BAD),
            run_time=0.35,
        )
        self.play(
            FadeIn(g_c1), FadeIn(g_c1_t), FadeIn(g_c3), FadeIn(g_c3_t),
            Create(grp_box), FadeIn(grp_lbl), FadeIn(grp_sub),
            run_time=0.45,
        )
        self.finish()


PREDICT_ENTRIES = compute_table_from_groups([{1, 3}, {2}, {4}])


def _predict_backdrop():
    badge = level_badge(2)
    tag = T("schematic", size=24, color=C_LIGHT_GREY).move_to([4.15, -3.28, 0])
    tbl = triangular_table(entries=PREDICT_ENTRIES, origin=(-2.35, 1.85, 0), cell_s=0.94)
    leg = table_legend(at=(3.55, 1.35, 0))
    return VGroup(badge, tag, tbl, leg)


class S07ColPredict(SpokenScene):
    """Fill the computed table for {1,3}, {2}, {4} and pose the predict question."""

    def construct(self):
        badge = level_badge(2)
        tag = T("schematic", size=24, color=C_LIGHT_GREY).move_to([4.15, -3.28, 0])
        tbl = triangular_table(entries={}, origin=(-2.35, 1.85, 0), cell_s=0.94)
        leg = table_legend(at=(3.55, 1.35, 0))
        self.add(badge, tag, tbl, leg)

        self.at("four recessive strains")
        sub = T("each fails alone", size=26, color=C_TEXT).move_to([3.55, 0.05, 0])
        self.play(FadeIn(sub), run_time=0.6)

        self.at("only strains one and three")
        m_13 = T("−", size=36, color=C_BAD, weight=BOLD).move_to(tbl.cells[(1, 3)].get_center())
        self.play(
            FadeIn(m_13, scale=1.2),
            tbl.cells[(1, 3)].animate.set_stroke(C_BAD, width=4.0),
            run_time=0.55,
        )
        self.play(m_13.animate.scale(1.18), rate_func=there_and_back, run_time=0.4)

        self.at("every other pair grows")
        others = [(1, 2), (1, 4), (2, 3), (2, 4), (3, 4)]
        for k in others:
            ps = T("+", size=36, color=C_GOOD, weight=BOLD).move_to(tbl.cells[k].get_center())
            self.play(
                FadeIn(ps, scale=1.15),
                tbl.cells[k].animate.set_stroke(C_GOOD, width=3.5),
                run_time=0.28,
            )

        self.at("at least how many genes")
        q = question_card("At least how many genes? (simple model)", y=-2.85, size=30, max_w=9.8)
        self.play(FadeOut(sub), FadeIn(q.question, shift=UP * 0.12), run_time=0.65)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "At least how many genes? (simple model)"
    SECONDS = 4.5
    CARD = {"y": -2.85, "size": 30, "max_w": 9.8}

    def backdrop(self):
        return _predict_backdrop()


class S09ColAnswer(SpokenScene):
    """Table slides left; three groups build from the table and sum 1 + 1 + 1 = 3 groups."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        tbl = triangular_table(entries=PREDICT_ENTRIES, origin=(-2.35, 1.85, 0), cell_s=0.94)
        leg = table_legend(at=(3.55, 1.35, 0))
        self.add(badge, tag, tbl, leg)

        # Slide table left and down slightly so header '1' clears the College badge
        self.play(
            tbl.animate.shift(LEFT * 2.45 + DOWN * 0.45).scale(0.84),
            leg.animate.move_to([-4.35, -2.65, 0]).scale(0.86),
            run_time=0.75,
        )

        self.at("at least three")
        ans_head = T("≥ 3 genes (simple model)", size=30, color=C_TEXT, weight=BOLD).move_to([2.85, 2.35, 0])
        self.play(FadeIn(ans_head), run_time=0.55)

        def group_circle(label, pos, w=1.45):
            r = DashedVMobject(RoundedRectangle(corner_radius=0.35, width=w, height=1.15, stroke_color=C_LIGHT_GREY, stroke_width=3.5), num_dashes=16).move_to(pos)
            t = T(label, size=32, color=C_TEXT, weight=BOLD).move_to(r)
            return VGroup(r, t)

        self.at("strains one and three")
        g13 = group_circle("1, 3", [0.85, 0.55, 0], w=1.75)
        self.play(
            tbl.cells[(1, 3)].animate.set_stroke(C_BAD, width=4.5),
            FadeIn(g13, scale=0.85),
            run_time=0.65,
        )
        self.play(tbl.symbols[(1, 3)].animate.scale(1.25), rate_func=there_and_back, run_time=0.45)

        self.at("strains two and four")
        g2 = group_circle("2", [3.05, 0.55, 0], w=1.25)
        g4 = group_circle("4", [4.95, 0.55, 0], w=1.25)
        # Fade in groups 2 and 4 with normal smooth rate_func so they stay visible!
        self.play(FadeIn(g2, scale=0.85), FadeIn(g4, scale=0.85), run_time=0.65)
        self.play(
            *[tbl.symbols[k].animate.scale(1.25) for k in [(1, 2), (2, 3), (2, 4)]],
            rate_func=there_and_back,
            run_time=0.6,
        )
        self.play(
            *[tbl.symbols[k].animate.scale(1.25) for k in [(1, 4), (2, 4), (3, 4)]],
            rate_func=there_and_back,
            run_time=0.6,
        )

        self.at("one plus one plus one")
        sum1 = T("1", size=34, color=C_TEXT, weight=BOLD).move_to([0.85, -0.75, 0])
        p1 = T("+", size=32, color=C_TEXT).move_to([1.95, -0.75, 0])
        sum2 = T("1", size=34, color=C_TEXT, weight=BOLD).move_to([3.05, -0.75, 0])
        p2 = T("+", size=32, color=C_TEXT).move_to([4.0, -0.75, 0])
        sum3 = T("1", size=34, color=C_TEXT, weight=BOLD).move_to([4.95, -0.75, 0])
        eq = T("= 3 groups", size=34, color=C_GOOD, weight=BOLD).move_to([2.95, -1.65, 0])
        self.play(FadeIn(sum1), run_time=0.25)
        self.play(FadeIn(p1), FadeIn(sum2), run_time=0.35)
        self.play(FadeIn(p2), FadeIn(sum3), run_time=0.35)
        self.play(FadeIn(eq, shift=UP * 0.1), run_time=0.55)

        self.at("unbroken genes stay hidden")
        hidden = T("genes not hit: not counted", size=26, color=C_LIGHT_GREY).move_to([2.95, -2.55, 0])
        self.play(FadeIn(hidden), run_time=0.65)
        self.finish()


class S10GradControls(SpokenScene):
    """Hex hops to Graduate. ONE full-frame cis control populated from frame 1 + stacked expected/failed agar plates."""

    def construct(self):
        badge = level_badge(2)
        cell_body = RoundedRectangle(corner_radius=0.82, width=6.6, height=3.85,
                                     stroke_color=C_NEUTRAL, stroke_width=4.0,
                                     fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([-1.85, -0.35, 0])
        sc_lbl = T("schematic", size=22, color=C_LIGHT_GREY).move_to([-4.25, -2.58, 0])
        nut_lbl = T("basic nutrients", size=22, color=C_LIGHT_GREY).move_to([-0.25, -2.58, 0])
        top_bg = RoundedRectangle(corner_radius=0.16, width=2.6, height=0.58,
                                  stroke_color=C_TEXT, stroke_width=2.4,
                                  fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([-1.85, 2.75, 0])
        top_t = T("cis control", size=26, color=C_TEXT, weight=BOLD).move_to(top_bg)
        top_chip = VGroup(top_bg, top_t)

        upper = chrom_bar_v2(a_broken=True, b_broken=True, width=3.45, label="double").move_to([-1.15, 0.12, 0])
        lower = chrom_bar_v2(a_broken=False, b_broken=False, width=3.45, label="normal").move_to([-1.15, -1.25, 0])
        self.add(badge, cell_body, sc_lbl, nut_lbl, top_chip, upper, lower)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.60)

        self.at("add a cis control")
        # Bright WHITE bracket spanning both RED 'x' marks on upper bar
        xl = upper.x_a.get_center()[0]
        xr = upper.x_b.get_center()[0]
        by = upper.get_top()[1] + 0.18
        b_left = Line([xl, by - 0.14, 0], [xl, by, 0], color=C_TEXT, stroke_width=3.2)
        b_top = Line([xl, by, 0], [xr, by, 0], color=C_TEXT, stroke_width=3.2)
        b_right = Line([xr, by - 0.14, 0], [xr, by, 0], color=C_TEXT, stroke_width=3.2)
        cis_lbl = T("cis", size=26, color=C_TEXT, weight=BOLD).move_to([(xl + xr) / 2, by + 0.24, 0])
        cis_sub = T("both breaks on 1 bar", size=22, color=C_LIGHT_GREY).move_to([(xl + xr) / 2, by + 0.56, 0])
        cis_bracket = VGroup(b_left, b_top, b_right, cis_lbl, cis_sub)
        self.play(Create(b_left), Create(b_top), Create(b_right), FadeIn(cis_lbl), FadeIn(cis_sub), run_time=0.65)

        self.at("opposite a normal copy")
        self.play(lower.animate.scale(1.06), rate_func=there_and_back, run_time=0.60)

        self.at("that completes")
        ct_lbl = T("cis-trans test", size=28, color=C_TEXT, weight=BOLD).move_to([-1.85, 2.02, 0])
        self.play(FadeIn(ct_lbl, shift=UP * 0.08), run_time=0.55)

        # Right third: two stacked large code-drawn agar plates (visible for the whole second half)
        p_exp = agar_plate([4.15, 1.25, 0], radius=1.08, state="bare", seed=511, rim_accent=None, n_colonies=28)
        p_exp_lbl = T("expected: growth", size=24, color=C_GOOD, weight=BOLD).next_to(p_exp.glass_outer, DOWN, buff=0.14)

        p_fail = agar_plate([4.15, -1.55, 0], radius=1.08, state="bare", seed=512,
                            rim_accent=None, dashed_rim=True, n_colonies=0)
        p_fail_lbl = T("failed: dominant?", size=24, color=C_BAD, weight=BOLD).next_to(p_fail.glass_outer, DOWN, buff=0.14)
        p_fail_sub = T("trans inconclusive", size=22, color=C_TEXT).next_to(p_fail_lbl, DOWN, buff=0.06)

        self.at("expect colonies")
        self.play(FadeIn(p_exp), FadeIn(p_exp_lbl), run_time=0.35)
        plate_bloom_colonies(self, p_exp, rim_color=C_GOOD, run_time=0.75)

        self.at("a bare plate hints")
        self.play(
            FadeIn(p_fail),
            p_fail.accent_ring.animate.set_stroke(C_BAD, opacity=0.95),
            FadeIn(p_fail_lbl),
            FadeIn(p_fail_sub),
            run_time=0.70,
        )
        self.finish()


class S11GradLimits(SpokenScene):
    """Populated from frame 1: intragenic complementation protein subunits -> colonies, then split function vs mapping."""

    def construct(self):
        badge = level_badge(3)
        exc_bg = RoundedRectangle(corner_radius=0.14, width=2.05, height=0.52,
                                  stroke_color=GOLD, stroke_width=2.2,
                                  fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([-4.95, 1.32, 0])
        exc_t = T("exception", size=24, color=GOLD, weight=BOLD).move_to(exc_bg)
        exc_chip = VGroup(exc_bg, exc_t)
        sc_tag = T("schematic", size=22, color=C_LIGHT_GREY).move_to([-4.95, 0.78, 0])

        # Two stacked BLUE gene A bars near top left (mutant 1 left break; mutant 2 right break)
        g_bar1 = gene_block(C_A, width=2.15, height=0.42, broken=False, label="gene A").move_to([-1.65, 2.55, 0])
        gx1 = red_x(0.32, stroke=4.8).move_to(g_bar1.rect.get_center() + LEFT * 0.65)
        gx1.layout_ok = True
        gm1_lbl = T("m1", size=22, color=C_TEXT, weight=BOLD).next_to(g_bar1, LEFT, buff=0.14)

        g_bar2 = gene_block(C_A, width=2.15, height=0.42, broken=False, label="gene A").move_to([-1.65, 1.88, 0])
        gx2 = red_x(0.32, stroke=4.8).move_to(g_bar2.rect.get_center() + RIGHT * 0.65)
        gx2.layout_ok = True
        gm2_lbl = T("m2", size=22, color=C_TEXT, weight=BOLD).next_to(g_bar2, LEFT, buff=0.14)

        # Two large BLUE protein subunits with distinct RED defect marks
        sub1_rect = RoundedRectangle(corner_radius=0.22, width=1.65, height=1.35,
                                     stroke_color=C_A, stroke_width=3.6,
                                     fill_color=C_A, fill_opacity=0.30).move_to([-2.45, -0.35, 0])
        sub1_x = red_x(0.42, stroke=5.5).move_to(sub1_rect.get_left() + RIGHT * 0.38)
        sub1_x.layout_ok = True
        sub1_lbl = T("m1 unit", size=22, color=C_TEXT).next_to(sub1_rect, DOWN, buff=0.14)
        p1 = VGroup(sub1_rect, sub1_x, sub1_lbl)

        sub2_rect = RoundedRectangle(corner_radius=0.22, width=1.65, height=1.35,
                                     stroke_color=C_A, stroke_width=3.6,
                                     fill_color=C_A, fill_opacity=0.30).move_to([0.25, -0.35, 0])
        sub2_x = red_x(0.42, stroke=5.5).move_to(sub2_rect.get_right() + LEFT * 0.38)
        sub2_x.layout_ok = True
        sub2_lbl = T("m2 unit", size=22, color=C_TEXT).next_to(sub2_rect, DOWN, buff=0.14)
        p2 = VGroup(sub2_rect, sub2_x, sub2_lbl)

        r_plate = agar_plate([4.15, -0.25, 0], radius=1.35, state="bare", seed=711,
                             show_nutrients=True, rim_accent=None, n_colonies=30)

        self.add(badge, exc_chip, sc_tag, g_bar1, gx1, gm1_lbl, g_bar2, gx2, gm2_lbl, p1, p2, r_plate)

        self.at("differently broken proteins")
        self.play(
            sub1_x.animate.scale(1.22),
            sub2_x.animate.scale(1.22),
            rate_func=there_and_back,
            run_time=0.65,
        )

        self.at("can sometimes team up")
        # Both subunits dock side-by-side; BOTH red defect marks stay visibly separate and unrepaired
        work_ring = Circle(radius=1.95, stroke_color=C_GOOD, stroke_width=4.5, fill_opacity=0).move_to([-1.10, -0.35, 0])
        self.play(
            p1.animate.move_to([-1.92, -0.35, 0]),
            p2.animate.move_to([-0.28, -0.35, 0]),
            run_time=0.75,
        )
        self.play(Create(work_ring), run_time=0.55)

        self.at("so one gene looks")
        res_lbl = T("same gene, rescue!", size=26, color=C_GOOD, weight=BOLD).next_to(r_plate.glass_outer, UP, buff=0.18)
        res_sub = T("sometimes", size=22, color=C_TEXT).next_to(res_lbl, UP, buff=0.06)
        plate_bloom_colonies(self, r_plate, rim_color=C_GOOD, run_time=0.75,
                             extra_anims=(FadeIn(res_lbl), FadeIn(res_sub)))

        # Phase 2: smooth split transition with no blank frame
        self.at("complementation tests shared function")
        divider = Line([0.0, 2.45, 0], [0.0, -3.0, 0], color=C_NEUTRAL, stroke_width=2.5)
        left_h = T("shared function?", size=28, color=C_TEXT, weight=BOLD).move_to([-2.95, 1.35, 0])
        sp_ok = agar_plate([-4.35, -0.35, 0], radius=0.95, state="growth", seed=811,
                           rim_accent="good", n_colonies=24)
        sp_ok_lbl = T("no:\ndifferent genes", size=22, color=C_GOOD, weight=BOLD).next_to(sp_ok.glass_outer, DOWN, buff=0.18)
        sp_no = agar_plate([-1.55, -0.35, 0], radius=0.95, state="bare", seed=812,
                           rim_accent="bad", n_colonies=0)
        sp_no_lbl = T("yes:\nsame gene", size=22, color=C_BAD, weight=BOLD).next_to(sp_no.glass_outer, DOWN, buff=0.18)
        phase1_grp = VGroup(exc_chip, sc_tag, g_bar1, gx1, gm1_lbl, g_bar2, gx2, gm2_lbl,
                            p1, p2, work_ring, r_plate, r_plate.colonies, res_lbl, res_sub)
        self.play(FadeOut(phase1_grp), run_time=0.35)
        self.play(
            Create(divider),
            FadeIn(left_h),
            FadeIn(sp_ok), FadeIn(sp_ok_lbl),
            FadeIn(sp_no), FadeIn(sp_no_lbl),
            run_time=0.45,
        )

        self.at("not where genes sit")
        chrom = Line([0.75, -0.35, 0], [5.45, -0.35, 0], color=C_LIGHT_GREY, stroke_width=5.5)
        ticks = VGroup(*[
            Line([x, -0.58, 0], [x, -0.12, 0], color=C_LIGHT_GREY, stroke_width=3.2)
            for x in [1.35, 2.25, 3.15, 4.05, 4.95]
        ])
        not_tag = T("not tested", size=22, color=C_LIGHT_GREY).next_to(chrom, DOWN, buff=0.28)
        map_lbl = T("chromosome position\n(mapping)", size=26, color=C_LIGHT_GREY, weight=BOLD).next_to(
            chrom, UP, buff=0.45
        )
        self.play(Create(chrom), Create(ticks), FadeIn(map_lbl), FadeIn(not_tag), run_time=0.75)
        self.finish()


class S13Close(SpokenScene):
    """Return to realistic agar plates + trans/same cell, then expand corner badge into full HopLadder with mini plates."""

    def construct(self):
        badge = level_badge(3)
        lad = HopLadder(
            [{"level": lv} for lv in LEVEL_NAMES],
            here=3,
            x=-5.6,
            y_bottom=-2.85,
            spacing=1.55,
            text_w=5.35,
            hex_h=0.72,
            level_size=22,
            title_size=24,
        )
        # Right side schematic trans cell + realistic agar plate readout
        c_box = RoundedRectangle(corner_radius=0.65, width=4.65, height=2.25,
                                 stroke_color=C_NEUTRAL, stroke_width=3.8,
                                 fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([3.35, 1.60, 0])
        m1 = chrom_bar_v2(a_broken=True, b_broken=False, width=3.1, show_gene_labels=False).move_to([3.35, 2.04, 0])
        m2 = chrom_bar_v2(a_broken=False, b_broken=True, width=3.1, show_gene_labels=False).move_to([3.35, 1.15, 0])
        sc_lbl = T("schematic", size=22, color=C_LIGHT_GREY).next_to(c_box, UP, buff=0.10)

        p_res = agar_plate([3.35, -1.65, 0], radius=1.12, state="bare", seed=901,
                           show_nutrients=True, rim_accent=None, n_colonies=30)
        self.add(badge, c_box, m1, m2, sc_lbl, p_res)

        # Cue 1: "with" -> expand badge to full ladder and fill rung 0
        self.at("with")
        r0 = lad.fill(0, RUNG_TITLES[0])
        self.play(FadeOut(badge), run_time=0.22)
        self.play(FadeIn(lad), FadeIn(r0, shift=RIGHT * 0.12), run_time=0.43)

        # Cue 2: "mutants" -> fill rung 1
        self.at("mutants")
        r1 = lad.fill(1, RUNG_TITLES[1])
        self.play(FadeIn(r1, shift=RIGHT * 0.15), run_time=0.45)

        # Rescue state: trans A/B -> colony plate
        self.at("rescue")
        lbl_diff = T("different genes", size=26, color=C_GOOD, weight=BOLD).next_to(p_res.glass_outer, UP, buff=0.16)
        plate_bloom_colonies(self, p_res, rim_color=C_GOOD, run_time=0.60,
                             extra_anims=(FadeIn(lbl_diff),))

        # Cue 3: "means" -> fill rung 2
        self.at("means")
        r2 = lad.fill(2, RUNG_TITLES[2])
        self.play(FadeIn(r2, shift=RIGHT * 0.15), run_time=0.40)

        # Cue 4: "genes" -> fill rung 3
        self.at("genes")
        r3 = lad.fill(3, RUNG_TITLES[3])
        self.play(FadeIn(r3, shift=RIGHT * 0.15), run_time=0.40)

        # No rescue state: both breaks in gene A -> bare plate
        self.at("no rescue")
        m2_same = chrom_bar_v2(a_broken=True, b_broken=False, width=3.1, a_offset=0.16, show_gene_labels=False).move_to([3.35, 1.15, 0])
        lbl_same = T("same gene", size=26, color=C_BAD, weight=BOLD).next_to(p_res.glass_outer, UP, buff=0.16)
        plate_clear_to_bare(
            self, p_res, rim_color=C_BAD, run_time=0.55,
            extra_anims=(
                swap(m2, m2_same, run_time=0.40),
                swap(lbl_diff, lbl_same, run_time=0.40),
            ),
        )
        self.finish()


class S14End(EndCard):
    LINE = "With recessive mutants, rescue usually means different genes;\nno rescue usually means the same gene."
