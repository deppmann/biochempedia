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


# ================================================================== SCENES
class S00G7Hook(SpokenScene):
    """Two petri dishes with broken genes failing to grow on basic nutrients. No level badge."""

    def construct(self):
        bg_label = T("basic nutrients", size=28, color=C_TEXT).move_to([0, 3.05, 0])
        tag = scope_tag("schematic")
        d1 = petri_dish([-3.1, 0.05, 0], radius=1.95, label="mutant 1", seed=101, growing=False, n_cells=10)
        d2 = petri_dish([3.1, 0.05, 0], radius=1.95, label="mutant 2", seed=202, growing=False, n_cells=10)

        # Pick one highlighted cell in each dish to show its gene block
        cell1 = d1.cells[0]
        cell2 = d2.cells[0]
        g1 = gene_block(C_A, width=0.52, height=0.26, broken=False).move_to(d1.center + UP * 0.15 + RIGHT * 0.15)
        g2 = gene_block(C_B, width=0.52, height=0.26, broken=False).move_to(d2.center + UP * 0.15 + LEFT * 0.15)

        self.add(tag)
        self.play(FadeIn(bg_label), FadeIn(d1), FadeIn(d2), run_time=0.85)

        # Cells drift slightly inside the dishes while searching for growth
        rng = _rng(303)
        shifts1 = [np.array([rng.uniform(-0.18, 0.18), rng.uniform(-0.18, 0.18), 0]) for _ in d1.cells]
        shifts2 = [np.array([rng.uniform(-0.18, 0.18), rng.uniform(-0.18, 0.18), 0]) for _ in d2.cells]
        self.play(
            *[c.animate.shift(s) for c, s in zip(d1.cells, shifts1)],
            *[c.animate.shift(s) for c, s in zip(d2.cells, shifts2)],
            run_time=1.2,
            rate_func=there_and_back,
        )

        self.at("a broken gene")
        x1 = red_x(0.32, stroke=5.0).move_to(g1)
        x2 = red_x(0.32, stroke=5.0).move_to(g2)
        x1.layout_ok = True
        x2.layout_ok = True
        self.play(FadeIn(g1), FadeIn(g2), run_time=0.35)
        self.play(Create(x1), Create(x2), run_time=0.45)

        self.at("cannot grow")
        ng1 = T("no growth", size=30, color=C_BAD, weight=BOLD).next_to(d1.outer, DOWN, buff=0.28)
        ng2 = T("no growth", size=30, color=C_BAD, weight=BOLD).next_to(d2.outer, DOWN, buff=0.28)
        self.play(
            d1.outer.animate.set_stroke(C_BAD),
            d2.outer.animate.set_stroke(C_BAD),
            FadeIn(ng1, shift=UP * 0.1),
            FadeIn(ng2, shift=UP * 0.1),
            run_time=0.75,
        )

        self.at("did the same gene")
        q_box = RoundedRectangle(corner_radius=0.22, width=1.15, height=1.15,
                                 stroke_color=GOLD, stroke_width=4.0,
                                 fill_color=GOLD, fill_opacity=0.18).move_to([0, 0.05, 0])
        q_txt = T("?", size=56, color=GOLD, weight=BOLD).move_to(q_box)
        q_chip = VGroup(q_box, q_txt)
        q_sub = T("same gene\nor different?", size=24, color=C_TEXT).next_to(q_chip, DOWN, buff=0.22)
        self.play(GrowFromCenter(q_chip), FadeIn(q_sub), run_time=0.65)
        self.play(q_chip.animate.scale(1.12), rate_func=there_and_back, run_time=0.55)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Complementation Test, From Spare Parts to Controls"


class S02G7Analogy(SpokenScene):
    """Flashlight spare-parts analogy: different breaks light up; two dead batteries stay dark."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Start from the two dishes so they visibly transform into flashlights
        d1 = petri_dish([-3.1, 0.05, 0], radius=1.75, label="mutant 1", seed=101, growing=False, n_cells=8)
        d2 = petri_dish([3.1, 0.05, 0], radius=1.75, label="mutant 2", seed=202, growing=False, n_cells=8)
        self.add(d1, d2)

        self.at("complementation test")
        heading = T("complementation test (cis-trans test)", size=30, color=C_TEXT, weight=BOLD).move_to([1.15, 2.75, 0])
        self.play(FadeIn(heading, shift=DOWN * 0.12), run_time=0.7)

        self.at("picture two dark flashlights")
        f_left = flashlight([-3.2, -0.15, 0], dead_battery=False, dead_bulb=False, scale=0.95)
        f_right = flashlight([2.6, -0.15, 0], dead_battery=False, dead_bulb=False, scale=0.95)
        self.play(
            ReplacementTransform(d1, f_left),
            ReplacementTransform(d2, f_right),
            run_time=1.0,
        )

        self.at("dead battery")
        bat_x_l = red_x(0.55, stroke=5.5).move_to(f_left.bat_body)
        bat_x_l.layout_ok = True
        lbl_l = T("dead battery", size=26, color=C_BAD, weight=BOLD).next_to(f_left.tube, DOWN, buff=0.35)
        self.play(
            f_left.bat_body.animate.set_fill(C_A, opacity=0.12),
            Create(bat_x_l),
            FadeIn(lbl_l),
            run_time=0.65,
        )

        self.at("dead bulb")
        bulb_x_r = red_x(0.52, stroke=5.5).move_to(f_right.bulb_circle)
        bulb_x_r.layout_ok = True
        lbl_r = T("dead bulb", size=26, color=C_BAD, weight=BOLD).next_to(f_right.tube, DOWN, buff=0.35)
        self.play(
            f_right.bulb_circle.animate.set_fill(C_B, opacity=0.10),
            Create(bulb_x_r),
            FadeIn(lbl_r),
            run_time=0.65,
        )

        self.at("pool their good parts")
        center_f = flashlight([-1.35, -0.15, 0], dead_battery=False, dead_bulb=False, scale=1.05, show_parts=False)
        # Build fresh target parts in center_f's frame so battery and bulb land exactly inside the tube/head
        pooled_f = flashlight([-1.35, -0.15, 0], dead_battery=False, dead_bulb=False, scale=1.05, show_parts=True)
        good_bat = pooled_f.battery
        good_bulb = pooled_f.bulb
        good_bat_start = f_right.battery.get_center().copy()
        good_bulb_start = f_left.bulb.get_center().copy()
        good_bat_end = good_bat.get_center().copy()
        good_bulb_end = good_bulb.get_center().copy()
        good_bat.move_to(good_bat_start)
        good_bulb.move_to(good_bulb_start)
        self.add(good_bat, good_bulb)
        self.play(
            FadeOut(f_left.tube), FadeOut(f_left.head), FadeOut(f_left.battery), FadeOut(f_left.bulb), FadeOut(bat_x_l), FadeOut(lbl_l),
            FadeOut(f_right.tube), FadeOut(f_right.head), FadeOut(f_right.battery), FadeOut(f_right.bulb), FadeOut(bulb_x_r), FadeOut(lbl_r),
            FadeIn(center_f),
            run_time=0.40,
        )
        bat_path = VMobject()
        bat_path.set_points_smoothly([
            good_bat_start,
            np.array([1.2, 1.35, 0]),
            np.array([-1.2, 1.35, 0]),
            good_bat_end,
        ])
        bulb_path = VMobject()
        bulb_path.set_points_smoothly([
            good_bulb_start,
            np.array([-2.1, -1.45, 0]),
            np.array([-0.9, -1.45, 0]),
            good_bulb_end,
        ])
        self.play(
            MoveAlongPath(good_bat, bat_path, rate_func=smooth),
            MoveAlongPath(good_bulb, bulb_path, rate_func=smooth),
            run_time=0.90,
        )

        self.at("you get light")
        beam = light_beam(center_f.beam_origin, length=2.9, half_h=1.25, color=C_GOOD)
        light_lbl = T("light!", size=32, color=C_GOOD, weight=BOLD).next_to(center_f.tube, DOWN, buff=0.45)
        self.play(FadeIn(beam, scale=0.8), FadeIn(light_lbl), run_time=0.65)
        self.play(beam.animate.set_fill(opacity=0.45), rate_func=there_and_back, run_time=0.55)

        self.at("two dead batteries")
        f_l2 = flashlight([-3.2, -0.15, 0], dead_battery=True, dead_bulb=False, scale=0.95)
        f_r2 = flashlight([2.6, -0.15, 0], dead_battery=True, dead_bulb=False, scale=0.95)
        cap2 = T("two dead batteries", size=28, color=C_BAD, weight=BOLD).move_to([0, -2.15, 0])
        self.play(
            FadeOut(center_f), FadeOut(good_bat), FadeOut(good_bulb), FadeOut(beam), FadeOut(light_lbl),
            run_time=0.35,
        )
        self.play(
            FadeIn(f_l2), FadeIn(f_r2), FadeIn(cap2),
            run_time=0.45,
        )

        self.at("stay dark")
        center_f2 = flashlight([-1.0, -0.15, 0], dead_battery=True, dead_bulb=False, scale=1.05)
        no_light_x = red_x(1.05, stroke=7.0).move_to(center_f2.beam_origin + RIGHT * 1.15)
        dark_lbl = T("stays dark: same part broke", size=28, color=C_BAD, weight=BOLD).move_to([0, -2.15, 0])
        self.play(
            FadeOut(f_l2), FadeOut(f_r2),
            run_time=0.35,
        )
        self.play(
            FadeIn(center_f2),
            Create(no_light_x),
            swap(cap2, dark_lbl, run_time=0.5),
            run_time=0.60,
        )
        self.finish()


class S03HsRecessive(SpokenScene):
    """Hex hops to High school. Show two-step growth pathway, breaking A, rescue by normal chromosome, and mutant 2."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        cell = schematic_cell_with_pathway(center=(-1.05, -0.25, 0), width=6.7, height=4.4)
        dish = dish_readout(center=(4.45, -0.25, 0), radius=1.22, seed=31)
        m1 = chromosome_bar(a_broken=False, b_broken=False, width=3.1, label="mutant 1").move_to([cell.chrom_x - 0.15, cell.chrom_y1, 0])
        self.add(badge, tag, cell, dish, m1)

        # Start dish green before the break lands
        dish.dish.outer.set_stroke(C_GOOD)
        dish.dish.rim.set_stroke(C_GOOD)
        dish.dish.cells.set_color(C_GOOD).set_fill(C_GOOD, opacity=0.72)
        dish.status.become(T("growth", size=26, color=C_GOOD, weight=BOLD).next_to(dish.dish.outer, DOWN, buff=0.22))

        self.at("growth needs several")
        hop_badge(self, badge, 1, run_time=0.6)

        # Flow token runs through A -> B -> ring
        flow_dot = Dot(cell.arr0.get_start(), radius=0.14, color=C_GOOD)
        self.play(flow_dot.animate.move_to(cell.growth_ring.get_center()), run_time=1.0, rate_func=linear)
        self.play(FadeOut(flow_dot), run_time=0.2)

        self.at("breaking anyone")
        x_a = red_x(0.36, stroke=5.0).move_to(m1.gene_a.rect)
        x_a.layout_ok = True
        dish_transition(
            self, dish, "bad",
            extra_anims=(
                Create(x_a),
                m1.gene_a.rect.animate.set_fill(C_A, opacity=0.10),
                cell.step_a.animate.set_fill(C_NEUTRAL, opacity=0.18).set_stroke(C_NEUTRAL),
                cell.arr1.animate.set_color(C_NEUTRAL),
                cell.arr2.animate.set_color(C_NEUTRAL),
                cell.growth_ring.animate.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12),
            ),
            run_time=0.85,
        )

        self.at("combine each mutant")
        norm = chromosome_bar(a_broken=False, b_broken=False, width=3.1, label="normal").move_to([cell.chrom_x - 0.15, cell.chrom_y2 - 0.7, 0])
        self.play(norm.animate.move_to([cell.chrom_x - 0.15, cell.chrom_y2, 0]), run_time=0.95)

        self.at("growth returning")
        tok_a = Circle(radius=0.13, stroke_color=C_A, stroke_width=2.5, fill_color=C_A, fill_opacity=0.95).move_to(norm.gene_a.get_center())
        self.play(tok_a.animate.move_to(cell.step_a.get_center() + UP * 0.44), run_time=0.65)
        dish_transition(
            self, dish, "good",
            extra_anims=(
                cell.step_a.animate.set_fill(C_A, opacity=0.35).set_stroke(C_A),
                cell.arr1.animate.set_color(C_TEXT),
                cell.arr2.animate.set_color(C_TEXT),
                cell.growth_ring.animate.set_stroke(C_GOOD).set_fill(C_GOOD, opacity=0.30),
            ),
            run_time=0.75,
        )

        self.at("called rescue")
        rescue_lbl = T("rescue", size=30, color=C_GOOD, weight=BOLD).move_to([4.45, 1.85, 0])
        self.play(FadeIn(rescue_lbl, shift=UP * 0.1), run_time=0.5)

        self.at("the mutation is recessive")
        rec1 = T("recessive", size=24, color=C_GOOD, weight=BOLD).next_to(m1.label, DOWN, buff=0.06)
        self.play(FadeIn(rec1), run_time=0.5)

        self.at("that matters")
        # Quick reset to mutant 2 (gene B broken) beside normal
        m2 = chromosome_bar(a_broken=False, b_broken=True, width=3.1, label="mutant 2").move_to([cell.chrom_x - 0.15, cell.chrom_y1, 0])
        rec2 = T("recessive", size=24, color=C_GOOD, weight=BOLD).next_to(m2.label, DOWN, buff=0.06)
        tok_b = Circle(radius=0.13, stroke_color=C_B, stroke_width=2.5, fill_color=C_B, fill_opacity=0.95).move_to(norm.gene_b.get_center())
        dish_transition(
            self, dish, "neutral",
            extra_anims=(
                FadeOut(tok_a), FadeOut(x_a), FadeOut(rec1),
                swap(m1, m2, run_time=0.45),
            ),
            run_time=0.55,
        )
        dish_transition(
            self, dish, "good",
            extra_anims=(
                tok_b.animate.move_to(cell.step_b.get_center() + UP * 0.44),
                FadeIn(rec2),
            ),
            run_time=0.85,
        )
        self.finish()


class S04HsTrans(SpokenScene):
    """Mate or fuse two recessive mutants in trans: A×B / AB× complements; A×B / A×B fails."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        cell = schematic_cell_with_pathway(center=(-1.05, -0.25, 0), width=6.7, height=4.4)
        cell.step_a.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12)
        cell.step_b.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12)
        cell.arr1.set_color(C_NEUTRAL)
        cell.arr2.set_color(C_NEUTRAL)
        cell.growth_ring.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12)
        dish = dish_readout(center=(4.45, -0.25, 0), radius=1.22, seed=41)
        self.add(badge, tag, cell, dish)

        self.at("mate or fuse")
        mini1 = RoundedRectangle(corner_radius=0.35, width=1.6, height=0.85, stroke_color=C_NEUTRAL, stroke_width=3.0, fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([-5.3, 0.35, 0])
        mini1_t = T("mutant 1", size=22, color=C_TEXT).move_to(mini1)
        mini2 = RoundedRectangle(corner_radius=0.35, width=1.6, height=0.85, stroke_color=C_NEUTRAL, stroke_width=3.0, fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([-5.3, -0.75, 0])
        mini2_t = T("mutant 2", size=22, color=C_TEXT).move_to(mini2)
        self.play(FadeIn(mini1), FadeIn(mini1_t), FadeIn(mini2), FadeIn(mini2_t), run_time=0.55)
        self.play(
            FadeOut(mini1_t), FadeOut(mini2_t),
            mini1.animate.move_to([cell.chrom_x - 0.15, cell.chrom_y1, 0]).scale(0.5),
            mini2.animate.move_to([cell.chrom_x - 0.15, cell.chrom_y2, 0]).scale(0.5),
            run_time=0.85,
        )

        self.at("putting their brakes")
        m1 = chromosome_bar(a_broken=True, b_broken=False, width=3.1, label="mutant 1").move_to([cell.chrom_x - 0.15, cell.chrom_y1, 0])
        m2 = chromosome_bar(a_broken=False, b_broken=True, width=3.1, label="mutant 2").move_to([cell.chrom_x - 0.15, cell.chrom_y2, 0])
        self.play(FadeOut(mini1), FadeOut(mini2), FadeIn(m1), FadeIn(m2), run_time=0.65)

        self.at("trans")
        trans_lbl = T("trans", size=28, color=C_TEXT, weight=BOLD).move_to([cell.chrom_x - 0.15, (cell.chrom_y1 + cell.chrom_y2) / 2, 0])
        self.play(FadeIn(trans_lbl), run_time=0.45)

        self.at("different genes usually complement")
        # Clear 'no growth' to 'testing...' before showing complement on 'so cells grow'
        dish_transition(self, dish, "neutral", run_time=0.45)

        self.at("each set supplies")
        tok_a = Circle(radius=0.13, stroke_color=C_A, stroke_width=2.5, fill_color=C_A, fill_opacity=0.95).move_to(m2.gene_a.get_center())
        tok_b = Circle(radius=0.13, stroke_color=C_B, stroke_width=2.5, fill_color=C_B, fill_opacity=0.95).move_to(m1.gene_b.get_center())
        self.play(
            tok_a.animate.move_to(cell.step_a.get_center() + UP * 0.44),
            tok_b.animate.move_to(cell.step_b.get_center() + UP * 0.44),
            run_time=1.05,
        )

        self.at("so cells grow")
        verdict = T("complement", size=30, color=C_GOOD, weight=BOLD).move_to([4.45, 1.85, 0])
        flow = Dot(cell.arr0.get_start(), radius=0.13, color=C_GOOD)
        dish_transition(
            self, dish, "good",
            extra_anims=(
                cell.step_a.animate.set_fill(C_A, opacity=0.35).set_stroke(C_A),
                cell.step_b.animate.set_fill(C_B, opacity=0.35).set_stroke(C_B),
                cell.arr1.animate.set_color(C_TEXT),
                cell.arr2.animate.set_color(C_TEXT),
                cell.growth_ring.animate.set_stroke(C_GOOD).set_fill(C_GOOD, opacity=0.30),
                flow.animate.move_to(cell.growth_ring.get_center()),
                FadeIn(verdict),
            ),
            run_time=0.95,
        )
        self.play(FadeOut(flow), run_time=0.2)

        self.at("one gene broken twice")
        m2_same = chromosome_bar(a_broken=True, b_broken=False, width=3.1, label="mutant 2").move_to([cell.chrom_x - 0.15, cell.chrom_y2, 0])
        tok_b2 = Circle(radius=0.13, stroke_color=C_B, stroke_width=2.5, fill_color=C_B, fill_opacity=0.95).move_to(m2_same.gene_b.get_center())
        dish_transition(
            self, dish, "neutral",
            extra_anims=(
                FadeOut(tok_a), FadeOut(verdict), FadeOut(trans_lbl),
                swap(m2, m2_same, run_time=0.5),
                cell.step_a.animate.set_fill(C_NEUTRAL, opacity=0.18).set_stroke(C_NEUTRAL),
                cell.arr1.animate.set_color(C_NEUTRAL),
                cell.arr2.animate.set_color(C_NEUTRAL),
                cell.growth_ring.animate.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12),
            ),
            run_time=0.75,
        )
        self.play(tok_b2.animate.move_to(cell.step_b.get_center() + UP * 0.44), run_time=0.65)
        stalled = Dot(cell.arr0.get_start(), radius=0.13, color=C_NEUTRAL)
        self.play(stalled.animate.move_to(cell.step_a.get_left() + LEFT * 0.18), run_time=0.6)

        self.at("so growth fails")
        stall_x = red_x(0.45, stroke=5.5).move_to(cell.step_a.get_center())
        stall_x.layout_ok = True
        fail_lbl = T("fail to complement", size=28, color=C_BAD, weight=BOLD).move_to([4.45, 1.85, 0])
        dish_transition(
            self, dish, "bad",
            extra_anims=(
                FadeOut(stalled),
                Create(stall_x),
                FadeIn(fail_lbl),
            ),
            run_time=0.75,
        )
        self.finish()


class S05HsUses(SpokenScene):
    """Carried cell shrinks left; three schematic objects appear and clear per clause."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        cell = schematic_cell_with_pathway(center=(-1.05, -0.25, 0), width=6.7, height=4.4)
        self.add(badge, tag, cell)
        self.play(
            FadeOut(cell.ring_lbl),
            cell.animate.scale(0.55).move_to([-4.25, -0.45, 0]),
            run_time=0.75,
        )

        # Clause 1: clinical geneticists
        self.at("clinical geneticists")
        t1 = VGroup(
            RoundedRectangle(corner_radius=0.12, width=0.58, height=1.7, stroke_color=C_A, stroke_width=3.0, fill_color=C_A, fill_opacity=0.22),
            T("patient 1", size=24, color=C_TEXT),
        ).arrange(DOWN, buff=0.16)
        t2 = VGroup(
            RoundedRectangle(corner_radius=0.12, width=0.58, height=1.7, stroke_color=C_B, stroke_width=3.0, fill_color=C_B, fill_opacity=0.22),
            T("patient 2", size=24, color=C_TEXT),
        ).arrange(DOWN, buff=0.16)
        fused = Circle(radius=0.58, stroke_color=C_GOOD, stroke_width=3.5, fill_color=C_GOOD, fill_opacity=0.18)
        fused_lbl = T("fused", size=22, color=C_TEXT).move_to(fused)
        arr_f = Arrow(LEFT * 0.35, RIGHT * 0.35, color=C_TEXT, stroke_width=3.0, buff=0)
        obj1_row = VGroup(t1, t2, arr_f, VGroup(fused, fused_lbl)).arrange(RIGHT, buff=0.35).move_to([1.65, 0.05, 0])
        lbl1 = T("clinical geneticist", size=30, color=GOLD, weight=BOLD).next_to(obj1_row, DOWN, buff=0.38)
        g1 = VGroup(obj1_row, lbl1)
        self.play(FadeIn(g1, shift=UP * 0.15), run_time=0.55)
        self.play(g1.animate.scale(1.06), rate_func=there_and_back, run_time=0.45)

        # Clause 2: microbiologists
        self.at("microbiologists")
        dishes = VGroup(*[
            Circle(radius=0.48, stroke_color=C_GOOD if i % 3 == 0 else C_NEUTRAL, stroke_width=3.0,
                   fill_color=C_GOOD if i % 3 == 0 else C_DISH_FILL, fill_opacity=0.35 if i % 3 == 0 else 0.9)
            for i in range(6)
        ]).arrange_in_grid(2, 3, buff=0.24)
        tray = SurroundingRectangle(dishes, color=C_NEUTRAL, stroke_width=2.5, buff=0.25, corner_radius=0.14)
        obj2 = VGroup(tray, dishes).move_to([1.65, 0.05, 0])
        lbl2 = T("microbiologist", size=30, color=GOLD, weight=BOLD).next_to(obj2, DOWN, buff=0.38)
        g2 = VGroup(obj2, lbl2)
        self.play(swap(g1, g2, run_time=0.55))
        self.play(g2.animate.scale(1.06), rate_func=there_and_back, run_time=0.45)

        # Clause 3: cell biologists
        self.at("cell biologists")
        c_box = RoundedRectangle(corner_radius=0.75, width=3.8, height=2.2, stroke_color=C_NEUTRAL, stroke_width=3.5, fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([1.75, 0.1, 0])
        sig = Arrow(c_box.get_left() + LEFT * 0.95, c_box.get_left() + LEFT * 0.05, color=C_B, stroke_width=5.0, buff=0)
        sig_l = T("signal", size=22, color=C_B).next_to(sig, UP, buff=0.12)
        relay = Arrow(c_box.get_left() + RIGHT * 0.35, c_box.get_center() + RIGHT * 0.3, color=C_TEXT, stroke_width=3.5, buff=0)
        resp = RoundedRectangle(corner_radius=0.1, width=0.95, height=0.55, stroke_color=C_NEUTRAL, stroke_width=3.0, fill_color=C_NEUTRAL, fill_opacity=0.2).move_to(c_box.get_right() + LEFT * 0.85)
        dna = Line(c_box.get_center() + UP * 1.45 + LEFT * 0.35, c_box.get_center() + UP * 1.45 + RIGHT * 0.35, color=C_A, stroke_width=6.0)
        dna_l = T("DNA", size=22, color=C_A).next_to(dna, RIGHT, buff=0.12)
        lbl3 = T("cell biologist", size=30, color=GOLD, weight=BOLD).next_to(c_box, DOWN, buff=0.38)
        g3 = VGroup(c_box, sig, sig_l, relay, resp, dna, dna_l, lbl3)
        self.play(swap(g2, g3, run_time=0.55))
        self.play(
            dna.animate.move_to(c_box.get_center() + UP * 0.55),
            dna_l.animate.move_to(c_box.get_center() + UP * 0.55 + RIGHT * 0.85),
            resp.animate.set_stroke(C_GOOD).set_fill(C_GOOD, opacity=0.45),
            run_time=0.8,
        )
        self.finish()


class S06ColTable(SpokenScene):
    """Hex hops to College. Triangular table fills from pair test insets; failing pair forms a group."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        tbl = triangular_table(entries={}, origin=(-1.35, 1.85, 0), cell_s=0.94)
        leg = table_legend(at=(4.55, 1.35, 0))
        self.add(badge, tag, tbl, leg)

        self.at("to sort many")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("test every pair")
        # Inset showing pair (1, 2) entering one shared cell
        inset_box = RoundedRectangle(corner_radius=0.16, width=3.5, height=1.85, stroke_color=C_NEUTRAL, stroke_width=3.0, fill_color=C_CELL_FILL, fill_opacity=0.95).move_to([-4.25, -1.25, 0])
        c1 = Circle(radius=0.33, stroke_color=C_A, stroke_width=3.0, fill_color=C_A, fill_opacity=0.30).move_to(inset_box.get_center() + LEFT * 0.95)
        c1_t = T("1", size=26, color=C_TEXT, weight=BOLD).move_to(c1)
        c2 = Circle(radius=0.33, stroke_color=C_B, stroke_width=3.0, fill_color=C_B, fill_opacity=0.30).move_to(inset_box.get_center() + RIGHT * 0.95)
        c2_t = T("2", size=26, color=C_TEXT, weight=BOLD).move_to(c2)
        in_lbl = T("pair 1 + 2", size=24, color=C_TEXT).next_to(inset_box, UP, buff=0.14)
        inset = VGroup(inset_box, c1, c1_t, c2, c2_t, in_lbl)
        self.play(FadeIn(inset), run_time=0.55)
        self.play(
            VGroup(c1, c1_t).animate.move_to(inset_box.get_center() + LEFT * 0.48),
            VGroup(c2, c2_t).animate.move_to(inset_box.get_center() + RIGHT * 0.48),
            tbl.cells[(1, 2)].animate.set_stroke(C_TEXT, width=3.5),
            run_time=0.85,
        )

        self.at("a plus means growth")
        fused_ok = Circle(radius=0.48, stroke_color=C_GOOD, stroke_width=3.5, fill_color=C_GOOD, fill_opacity=0.25).move_to(inset_box.get_center())
        plus_fly = T("+", size=36, color=C_GOOD, weight=BOLD).move_to(inset_box.get_center())
        self.play(
            FadeOut(c1), FadeOut(c1_t), FadeOut(c2), FadeOut(c2_t),
            inset_box.animate.set_stroke(C_GOOD),
            FadeIn(fused_ok),
            FadeIn(plus_fly),
            run_time=0.45,
        )
        self.play(
            FadeOut(fused_ok),
            plus_fly.animate.move_to(tbl.cells[(1, 2)].get_center()),
            tbl.cells[(1, 2)].animate.set_stroke(C_GOOD, width=3.5),
            run_time=0.8,
        )

        self.at("a minus means no growth")
        c3 = Circle(radius=0.33, stroke_color=C_A, stroke_width=3.0, fill_color=C_A, fill_opacity=0.30).move_to(inset_box.get_center() + LEFT * 0.95)
        c3_t = T("1", size=26, color=C_TEXT, weight=BOLD).move_to(c3)
        c4 = Circle(radius=0.33, stroke_color=C_A, stroke_width=3.0, fill_color=C_A, fill_opacity=0.30).move_to(inset_box.get_center() + RIGHT * 0.95)
        c4_t = T("3", size=26, color=C_TEXT, weight=BOLD).move_to(c4)
        in_lbl2 = T("pair 1 + 3", size=24, color=C_TEXT).next_to(inset_box, UP, buff=0.14)
        self.play(
            inset_box.animate.set_stroke(C_NEUTRAL),
            swap(in_lbl, in_lbl2, run_time=0.35),
            FadeIn(c3), FadeIn(c3_t), FadeIn(c4), FadeIn(c4_t),
            tbl.cells[(1, 3)].animate.set_stroke(C_TEXT, width=3.5),
            run_time=0.55,
        )
        self.play(
            VGroup(c3, c3_t).animate.move_to(inset_box.get_center() + LEFT * 0.48),
            VGroup(c4, c4_t).animate.move_to(inset_box.get_center() + RIGHT * 0.48),
            run_time=0.65,
        )
        fused_bad = Circle(radius=0.48, stroke_color=C_BAD, stroke_width=3.5, fill_color=C_BAD, fill_opacity=0.22).move_to(inset_box.get_center())
        minus_fly = T("−", size=36, color=C_BAD, weight=BOLD).move_to(inset_box.get_center())
        self.play(
            FadeOut(c3), FadeOut(c3_t), FadeOut(c4), FadeOut(c4_t),
            inset_box.animate.set_stroke(C_BAD),
            FadeIn(fused_bad),
            FadeIn(minus_fly),
            run_time=0.4,
        )
        self.play(
            FadeOut(fused_bad),
            minus_fly.animate.move_to(tbl.cells[(1, 3)].get_center()),
            run_time=0.75,
        )

        self.at("complementation group")
        g_c3 = Circle(radius=0.33, stroke_color=C_A, stroke_width=3.0, fill_color=C_A, fill_opacity=0.30).move_to([-4.73, -1.25, 0])
        g_c3_t = T("1", size=26, color=C_TEXT, weight=BOLD).move_to(g_c3)
        g_c4 = Circle(radius=0.33, stroke_color=C_A, stroke_width=3.0, fill_color=C_A, fill_opacity=0.30).move_to([-3.77, -1.25, 0])
        g_c4_t = T("3", size=26, color=C_TEXT, weight=BOLD).move_to(g_c4)
        grp_circ = DashedVMobject(RoundedRectangle(corner_radius=0.35, width=2.3, height=1.25, stroke_color=C_LIGHT_GREY, stroke_width=3.5), num_dashes=20).move_to([-4.25, -1.25, 0])
        grp_lbl = T("complementation group", size=24, color=C_TEXT, weight=BOLD).next_to(grp_circ, DOWN, buff=0.18)
        self.play(
            FadeOut(inset_box), FadeOut(in_lbl2),
            FadeIn(g_c3), FadeIn(g_c3_t), FadeIn(g_c4), FadeIn(g_c4_t),
            tbl.cells[(1, 3)].animate.set_stroke(C_BAD, width=4.0),
            Create(grp_circ),
            FadeIn(grp_lbl),
            run_time=0.75,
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
    """Hex hops to Graduate. Cis control (expected growth vs. dominant failure) and single-mutant controls."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        cell = schematic_cell_with_pathway(center=(-1.05, -0.25, 0), width=6.7, height=4.4)
        cell.step_a.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12)
        cell.step_b.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12)
        cell.arr1.set_color(C_NEUTRAL)
        cell.arr2.set_color(C_NEUTRAL)
        cell.growth_ring.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12)
        dish = dish_readout(center=(4.45, 0.05, 0), radius=1.12, seed=51)
        self.add(badge, tag, cell, dish)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("the cis control")
        upper = chromosome_bar(a_broken=True, b_broken=True, width=3.1, label="double").move_to([cell.chrom_x - 0.15, cell.chrom_y1, 0])
        lower = chromosome_bar(a_broken=False, b_broken=False, width=3.1, label="normal").move_to([cell.chrom_x - 0.15, cell.chrom_y2, 0])
        cis_lbl = T("cis", size=28, color=C_TEXT, weight=BOLD).move_to([cell.chrom_x - 0.15, (cell.chrom_y1 + cell.chrom_y2) / 2, 0])
        self.play(FadeIn(upper), FadeIn(lower), FadeIn(cis_lbl), run_time=0.75)

        self.at("it should grow")
        exp_lbl = T("expected: growth", size=26, color=C_GOOD, weight=BOLD).move_to([4.45, 2.15, 0])
        dish_transition(
            self, dish, "good",
            extra_anims=(
                cell.step_a.animate.set_fill(C_A, opacity=0.35).set_stroke(C_A),
                cell.step_b.animate.set_fill(C_B, opacity=0.35).set_stroke(C_B),
                cell.arr1.animate.set_color(C_TEXT),
                cell.arr2.animate.set_color(C_TEXT),
                cell.growth_ring.animate.set_stroke(C_GOOD).set_fill(C_GOOD, opacity=0.30),
                FadeIn(exp_lbl),
            ),
            run_time=0.75,
        )

        self.at("failure hints at a dominant")
        alt_box = DashedVMobject(RoundedRectangle(corner_radius=0.22, width=3.45, height=3.85, stroke_color=C_BAD, stroke_width=3.0), num_dashes=22).move_to([4.45, 0.0, 0])
        dom_lbl = T("possible dominance\ntrans inconclusive", size=24, color=C_BAD, weight=BOLD).move_to([4.45, -2.55, 0])
        dish_transition(
            self, dish, "bad",
            extra_anims=(
                cell.step_a.animate.set_fill(C_NEUTRAL, opacity=0.12).set_stroke(C_NEUTRAL),
                cell.step_b.animate.set_fill(C_NEUTRAL, opacity=0.12).set_stroke(C_NEUTRAL),
                cell.arr1.animate.set_color(C_NEUTRAL),
                cell.arr2.animate.set_color(C_NEUTRAL),
                cell.growth_ring.animate.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12),
                FadeIn(alt_box),
                swap(exp_lbl, dom_lbl, run_time=0.5),
            ),
            run_time=0.85,
        )

        self.at("each mutant alone")
        d1 = petri_dish([-2.3, -0.1, 0], radius=1.42, label="mutant 1", seed=61, growing=False, n_cells=8)
        d2 = petri_dish([2.3, -0.1, 0], radius=1.42, label="mutant 2", seed=62, growing=False, n_cells=8)
        d1.label.next_to(d1.outer, UP, buff=0.38)
        d2.label.next_to(d2.outer, UP, buff=0.38)
        e1 = T("expected: no growth", size=24, color=C_TEXT).next_to(d1.outer, DOWN, buff=0.42)
        e2 = T("expected: no growth", size=24, color=C_TEXT).next_to(d2.outer, DOWN, buff=0.42)
        self.play(
            FadeOut(cell), FadeOut(dish), FadeOut(upper), FadeOut(lower), FadeOut(cis_lbl),
            FadeOut(alt_box), FadeOut(dom_lbl),
            FadeIn(d1), FadeIn(d2), FadeIn(e1), FadeIn(e2),
            run_time=0.75,
        )

        self.at("or growth is not rescue")
        fail_ring = DashedVMobject(Circle(radius=1.64, stroke_color=C_BAD, stroke_width=3.5), num_dashes=20).move_to(d2.center)
        fail_t = T("control failed", size=28, color=C_BAD, weight=BOLD).next_to(d2.outer, DOWN, buff=0.42)
        self.play(
            Create(fail_ring),
            d2.cells.animate.set_color(C_GOOD).set_fill(C_GOOD, opacity=0.75),
            d2.outer.animate.set_stroke(C_BAD),
            swap(e2, fail_t, run_time=0.45),
            run_time=0.8,
        )
        self.finish()


class S11GradLimits(SpokenScene):
    """Two exceptions (intragenic complementation; non-allelic non-complementation) + split function vs. position."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        exc_tag = T("exception", size=26, color=GOLD, weight=BOLD).move_to([1.85, 2.85, 0])
        self.add(badge, tag)

        self.at("two exceptions remain")
        self.play(FadeIn(exc_tag), run_time=0.5)

        # Exception 1: differently broken proteins from one gene team up
        self.at("differently broken proteins")
        p_left_rect = RoundedRectangle(corner_radius=0.2, width=1.45, height=1.25, stroke_color=C_A, stroke_width=3.5, fill_color=C_A, fill_opacity=0.28).move_to([-2.4, 0.05, 0])
        xl = red_x(0.36, stroke=5.0).move_to(p_left_rect.get_left() + RIGHT * 0.35)
        xl.layout_ok = True
        p1 = VGroup(p_left_rect, xl)

        p_right_rect = RoundedRectangle(corner_radius=0.2, width=1.45, height=1.25, stroke_color=C_A, stroke_width=3.5, fill_color=C_A, fill_opacity=0.28).move_to([0.2, 0.05, 0])
        xr = red_x(0.36, stroke=5.0).move_to(p_right_rect.get_right() + LEFT * 0.35)
        xr.layout_ok = True
        p2 = VGroup(p_right_rect, xr)

        lbl_e1 = T("two broken units, same gene A", size=28, color=C_TEXT).move_to([-1.1, -2.25, 0])
        dish1 = dish_readout(center=(4.2, -0.15, 0), radius=1.15, seed=71)
        self.play(FadeIn(p1), FadeIn(p2), FadeIn(lbl_e1), FadeIn(dish1), run_time=0.75)

        self.at("team up and work")
        ring_ok = Circle(radius=1.72, stroke_color=C_GOOD, stroke_width=4.5, fill_opacity=0).move_to([-1.1, 0.05, 0])
        lbl_e1_ok = T("same gene, rescue", size=28, color=C_GOOD, weight=BOLD).move_to([-1.1, -2.25, 0])
        self.play(
            p1.animate.move_to([-1.85, 0.05, 0]),
            p2.animate.move_to([-0.35, 0.05, 0]),
            run_time=0.75,
        )
        dish_transition(
            self, dish1, "good",
            extra_anims=(
                Create(ring_ok),
                swap(lbl_e1, lbl_e1_ok, run_time=0.45),
            ),
            run_time=0.75,
        )

        # Exception 2: two partner genes at half dose jointly insufficient
        self.at("two partner genes")
        pile_a = RoundedRectangle(corner_radius=0.1, width=1.2, height=0.65, stroke_color=C_A, stroke_width=3.0, fill_color=C_A, fill_opacity=0.45).move_to([-2.4, 0.05, 0])
        pile_a_l = T("half A", size=24, color=C_TEXT).next_to(pile_a, UP, buff=0.14)
        pile_b = RoundedRectangle(corner_radius=0.1, width=1.2, height=0.65, stroke_color=C_B, stroke_width=3.0, fill_color=C_B, fill_opacity=0.45).move_to([0.2, 0.05, 0])
        pile_b_l = T("half B", size=24, color=C_TEXT).next_to(pile_b, UP, buff=0.14)
        step_box = RoundedRectangle(corner_radius=0.14, width=3.2, height=0.7, stroke_color=C_NEUTRAL, stroke_width=3.0, fill_color=C_CELL_FILL, fill_opacity=0.9).move_to([-1.1, -1.25, 0])
        step_l = T("jointly insufficient", size=24, color=C_BAD, weight=BOLD).move_to(step_box)
        dish_transition(
            self, dish1, "neutral",
            extra_anims=(
                FadeOut(p1), FadeOut(p2), FadeOut(ring_ok), FadeOut(lbl_e1_ok),
            ),
            run_time=0.35,
        )
        self.play(
            FadeIn(pile_a), FadeIn(pile_a_l), FadeIn(pile_b), FadeIn(pile_b_l),
            FadeIn(step_box), FadeIn(step_l),
            run_time=0.45,
        )
        self.play(
            VGroup(pile_a, pile_a_l).animate.shift(DOWN * 0.3),
            VGroup(pile_b, pile_b_l).animate.shift(DOWN * 0.3),
            run_time=0.6,
        )

        self.at("fall short")
        lbl_e2_bad = T("different genes, failure", size=28, color=C_BAD, weight=BOLD).move_to([-1.1, -2.25, 0])
        dish_transition(
            self, dish1, "bad",
            extra_anims=(FadeIn(lbl_e2_bad),),
            run_time=0.65,
        )

        self.at("shift the gene count")
        g13 = VGroup(DashedVMobject(RoundedRectangle(corner_radius=0.35, width=1.6, height=1.0, stroke_color=C_NEUTRAL, stroke_width=3.0), num_dashes=14), T("1, 3", size=28, color=C_TEXT, weight=BOLD)).move_to([-2.4, 0.0, 0])
        g2 = VGroup(DashedVMobject(RoundedRectangle(corner_radius=0.35, width=1.15, height=1.0, stroke_color=C_NEUTRAL, stroke_width=3.0), num_dashes=12), T("2", size=28, color=C_TEXT, weight=BOLD)).move_to([-0.2, 0.0, 0])
        g4 = VGroup(DashedVMobject(RoundedRectangle(corner_radius=0.35, width=1.15, height=1.0, stroke_color=C_NEUTRAL, stroke_width=3.0), num_dashes=12), T("4", size=28, color=C_TEXT, weight=BOLD)).move_to([1.6, 0.0, 0])
        shift_lbl = T("exceptions can alter count", size=28, color=GOLD, weight=BOLD).move_to([-0.3, -1.45, 0])
        self.play(
            FadeOut(pile_a), FadeOut(pile_a_l), FadeOut(pile_b), FadeOut(pile_b_l),
            FadeOut(step_box), FadeOut(step_l), FadeOut(lbl_e2_bad), FadeOut(dish1),
            run_time=0.35,
        )
        self.play(
            FadeIn(g13), FadeIn(g2), FadeIn(g4), FadeIn(shift_lbl),
            run_time=0.45,
        )

        self.at("shared function")
        left_d = petri_dish([-3.1, -0.25, 0], radius=1.45, label="shared function", seed=81, growing=True, n_cells=9)
        left_d.label.set_color(C_GOOD)
        self.play(
            FadeOut(g13), FadeOut(g2), FadeOut(g4), FadeOut(shift_lbl), FadeOut(exc_tag),
            FadeIn(left_d),
            run_time=0.65,
        )

        self.at("not where genes sit")
        chrom = Line([0.75, -0.25, 0], [5.35, -0.25, 0], color=C_LIGHT_GREY, stroke_width=6.0)
        ticks = VGroup(*[Line([x, -0.45, 0], [x, -0.05, 0], color=C_LIGHT_GREY, stroke_width=3.5) for x in [1.4, 2.5, 3.6, 4.7]])
        map_lbl = T("position (mapping)", size=28, color=C_LIGHT_GREY, weight=BOLD).next_to(chrom, UP, buff=0.55)
        self.play(Create(chrom), Create(ticks), FadeIn(map_lbl), run_time=0.75)
        self.finish()


class S12GradEnabled(SpokenScene):
    """Three quick schematic objects popping in one per clause."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # 1. functional gene
        self.at("define the functional gene")
        gbar = RoundedRectangle(corner_radius=0.14, width=4.6, height=0.85, stroke_color=C_A, stroke_width=3.5, fill_color=C_A, fill_opacity=0.28).move_to([0, 0.15, 0])
        xa = red_x(0.45, stroke=5.5).move_to([-1.05, 0.15, 0])
        xb = red_x(0.45, stroke=5.5).move_to([1.05, 0.15, 0])
        xa.layout_ok = True
        xb.layout_ok = True
        outline = DashedVMobject(RoundedRectangle(corner_radius=0.24, width=5.2, height=1.45, stroke_color=C_NEUTRAL, stroke_width=3.5), num_dashes=26).move_to([0, 0.15, 0])
        lbl1 = T("functional gene", size=32, color=C_TEXT, weight=BOLD).next_to(outline, DOWN, buff=0.35)
        g1 = VGroup(gbar, xa, xb, outline, lbl1)
        self.play(FadeIn(g1, scale=0.9), run_time=0.65)
        self.play(g1.animate.scale(1.06), rate_func=there_and_back, run_time=0.45)

        # 2. DNA control site vs protein
        self.at("tell DNA control sites")
        dna_bar = Line([-3.4, 0.15, 0], [-0.4, 0.15, 0], color=C_NEUTRAL, stroke_width=8.0)
        site = RoundedRectangle(corner_radius=0.06, width=0.85, height=0.45, stroke_color=C_B, stroke_width=3.0, fill_color=C_B, fill_opacity=0.5).move_to([-1.9, 0.15, 0])
        site_l = T("control site", size=24, color=C_B, weight=BOLD).next_to(site, UP, buff=0.22)
        prot = Circle(radius=0.55, stroke_color=C_A, stroke_width=3.5, fill_color=C_A, fill_opacity=0.45).move_to([2.45, 0.15, 0])
        prot_l = T("protein", size=24, color=C_A, weight=BOLD).next_to(prot, UP, buff=0.22)
        lbl2 = T("DNA site vs. protein", size=32, color=C_TEXT, weight=BOLD).move_to([0, -1.45, 0])
        g2 = VGroup(dna_bar, site, site_l, prot, prot_l, lbl2)
        self.play(swap(g1, g2, run_time=0.6))
        self.play(prot.animate.shift(RIGHT * 0.25), rate_func=there_and_back, run_time=0.55)

        # 3. pathway parts
        self.at("find pathway parts")
        rng = _rng(91)
        cols = [C_A, C_B, C_GOOD, C_A, C_B, C_NEUTRAL]
        parts = VGroup()
        positions = [(-1.8, 0.55), (-0.1, 0.85), (1.5, 0.45), (-1.2, -0.55), (0.6, -0.45), (2.0, -0.5)]
        for col, (px, py) in zip(cols, positions):
            sq = RoundedRectangle(corner_radius=0.14, width=0.88, height=0.62, stroke_color=col, stroke_width=3.0, fill_color=col, fill_opacity=0.35).move_to([px, py, 0])
            parts.add(sq)
        lbl3 = T("pathway parts", size=32, color=C_TEXT, weight=BOLD).move_to([0, -1.55, 0])
        g3 = VGroup(parts, lbl3)
        self.play(swap(g2, g3, run_time=0.6))
        self.play(parts.animate.scale(1.06), rate_func=there_and_back, run_time=0.45)
        self.finish()


class S13Close(SpokenScene):
    """Corner badge expands into full HopLadder at left; rungs fill on cues; carried cell summarizes trans vs. same gene."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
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
        # Right side compact carried cell + dish readout (clear gap between cell and dish label)
        cell = schematic_cell_with_pathway(center=(3.25, 1.15, 0), width=4.8, height=2.75)
        cell.remove(cell.ring_lbl)
        py = cell.center[1] - 2.75 * 0.25
        cell.arr0.put_start_and_end_on([cell.center[0] - 2.05, py, 0], [cell.center[0] - 1.35, py, 0])
        cell.step_a.move_to([cell.center[0] - 0.85, py, 0])
        cell.step_a_lbl.move_to(cell.step_a)
        cell.arr1.put_start_and_end_on([cell.center[0] - 0.35, py, 0], [cell.center[0] + 0.12, py, 0])
        cell.step_b.move_to([cell.center[0] + 0.62, py, 0])
        cell.step_b_lbl.move_to(cell.step_b)
        cell.arr2.put_start_and_end_on([cell.center[0] + 1.12, py, 0], [cell.center[0] + 1.48, py, 0])
        cell.growth_ring.move_to([cell.center[0] + 1.84, py, 0])
        cell.step_a.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12)
        cell.step_b.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12)
        cell.arr1.set_color(C_NEUTRAL)
        cell.arr2.set_color(C_NEUTRAL)
        cell.growth_ring.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12)
        dish = dish_readout(center=(3.25, -2.05, 0), radius=0.82, seed=99)
        m1 = chromosome_bar(a_broken=True, b_broken=False, width=2.6).move_to([cell.center[0], cell.chrom_y1, 0])
        m2 = chromosome_bar(a_broken=False, b_broken=True, width=2.6).move_to([cell.center[0], cell.chrom_y2, 0])
        self.add(badge, tag, cell, dish, m1, m2)

        # Cue 1: "with" -> expand badge to full ladder and fill rung 0
        self.at("with")
        r0 = lad.fill(0, RUNG_TITLES[0])
        self.play(
            ReplacementTransform(badge, lad),
            FadeIn(r0, shift=RIGHT * 0.15),
            run_time=0.75,
        )

        # Cue 2: "mutants" -> fill rung 1
        self.at("mutants")
        r1 = lad.fill(1, RUNG_TITLES[1])
        self.play(FadeIn(r1, shift=RIGHT * 0.15), run_time=0.55)

        # Rescue state: trans A/B -> GREEN
        dish_transition(
            self, dish, "good",
            extra_anims=(
                cell.step_a.animate.set_fill(C_A, opacity=0.35).set_stroke(C_A),
                cell.step_b.animate.set_fill(C_B, opacity=0.35).set_stroke(C_B),
                cell.arr1.animate.set_color(C_TEXT),
                cell.arr2.animate.set_color(C_TEXT),
                cell.growth_ring.animate.set_stroke(C_GOOD).set_fill(C_GOOD, opacity=0.35),
            ),
            run_time=0.65,
        )

        # Cue 3: "means" -> fill rung 2
        self.at("means")
        r2 = lad.fill(2, RUNG_TITLES[2])
        self.play(FadeIn(r2, shift=RIGHT * 0.15), run_time=0.55)

        # Cue 4: "genes" -> fill rung 3
        self.at("genes")
        r3 = lad.fill(3, RUNG_TITLES[3])
        self.play(FadeIn(r3, shift=RIGHT * 0.15), run_time=0.55)

        # No rescue state: both breaks in A -> RED (keep backbone visible throughout)
        m2_same_a = gene_block(C_A, width=0.68, height=0.36, broken=True, label="A").move_to(m2.gene_a)
        m2_same_b = gene_block(C_B, width=0.68, height=0.36, broken=False, label="B").move_to(m2.gene_b)
        dish_transition(
            self, dish, "bad",
            extra_anims=(
                ReplacementTransform(m2.gene_a, m2_same_a),
                ReplacementTransform(m2.gene_b, m2_same_b),
                cell.step_a.animate.set_fill(C_NEUTRAL, opacity=0.12).set_stroke(C_NEUTRAL),
                cell.step_b.animate.set_fill(C_NEUTRAL, opacity=0.12).set_stroke(C_NEUTRAL),
                cell.arr1.animate.set_color(C_NEUTRAL),
                cell.arr2.animate.set_color(C_NEUTRAL),
                cell.growth_ring.animate.set_stroke(C_NEUTRAL).set_fill(C_NEUTRAL, opacity=0.12),
            ),
            run_time=0.85,
        )
        self.finish()


class S14End(EndCard):
    LINE = "With recessive mutants, rescue usually means different genes;\nno rescue usually means the same gene."
