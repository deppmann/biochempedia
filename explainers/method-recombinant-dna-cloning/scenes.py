"""
Gene Cloning (method-recombinant-dna-cloning-ladder)

COLOUR MAP (one colour per concept, strictly distinct across the whole film):
    WANTED   = #2ED8B6   (TEAL)   — the wanted gene / target sequence
    SAMPLE   = #8B93A1   (GRAY)   — other sample DNA and flanking DNA
    BACT_CHR = #E8EAF0   (WHITE)  — bacterial chromosome (and main text)
    PLASMID  = #4F86F7   (BLUE)   — plasmid vector DNA ring (clearly distinct from TEAL)
    ENZYME   = #F59E0B   (ORANGE) — restriction cutting enzyme
    LIGASE   = #A78BFA   (VIOLET) — DNA ligase sealing enzyme
    PROBE    = #D4A843   (GOLD)   — DNA probe & level highlight
    FAIL_RED = #FC6255   (RED)    — failed control run outline only
    TEXT     = #E8EAF0            — primary text / labels
    DISH_RIM = #5B6678            — schematic dish and filter outlines
    FILM_BG  = #DDE2EA            — light X-ray film panel (dark exposed spots = #141820)

WORLD CARRIED THROUGH THE FILM:
    A schematic sample of DNA (long paired ribbon, mostly GRAY with one short TEAL gene)
    is cloned using BLUE plasmid rings, ORANGE restriction enzymes, and VIOLET ligase,
    grown into separated bacterial colonies on a circular dish (same fixed colony positions
    from s05 onward), replicated onto a filter with an asymmetric notch registration mark,
    probed with GOLD tagged strands, exposed onto light X-ray film, verified by sequence
    comparison across both joins, and resolved back into verified TEAL DNA copies.

PER-SCENE CHANGE PLAN (what moves, and what drives it):
    s00_g7_hook      : Schematic dish of cells zooms into one cell; folded DNA unfolds as a
                       paired ribbon with one TEAL stretch, then pulls back among many stretches;
                       question mark pulses next to TEAL gene on the question.
    s01_title        : Standard TitleCard (LESSON='Methods Library', TITLE='Gene Cloning').
    s02_g7_analogy   : Mixed DNA pieces turn into separate colored sheets, stack into uniform
                       piles (schematic analogy), then turn into dividing bacterial capsules in
                       separate groups; question mark hovers on 'finding the group you want'.
    s03_hs_vector    : Level badge hops 0->1. Zoom into one bacterial cell; BLUE double-stranded
                       plasmid ring (white origin dot + survival stripe) appears beside WHITE
                       chromosome, replicates from the origin dot, and copies separate; then a
                       ring with an attached DNA piece copies as a whole; pans to open scene.
    s04_hs_join      : ORANGE restriction enzymes dock at marked recognition sites on sample DNA
                       and BLUE rings, making staggered double-strand cuts with matching overhangs.
                       Zoom in: TEAL-bearing fragment (with short GRAY flanks) pairs with open ring;
                       VIOLET ligase seals all four breaks -> continuous 'recombinant DNA' circle.
                       Pull back: GRAY fragments join other rings; one empty ring reseals.
    s05_hs_grow      : Isolated bacteria take up mixed rings or none. Antibiotic dish: label
                       'resistance gene'. Cells without rings dim and halt; ring-bearing cells
                       (including empty ring) divide into separated visible groups; zoom inset
                       shows rings copying and passing to both daughter cells.
    s06_hs_uses      : Dish stays small at center; three small schematic objects pop in on each
                       clause (medicine vial, DNA strip + assay dish, seed packet + DNA fragment)
                       with job-title labels, then recede.
    s07_col_library  : Level badge hops 1->2. Enlarge original dish ('library'). Transfer colonies
                       in matching positions onto a filter with asymmetric notch mark; lift filter
                       beside dish. Zoom on filter only: cells burst, DNA fixes in place, strands
                       separate into single strands.
    s08_col_readout  : Label two neighboring groups A and B on both dish and filter. Close-up:
                       GOLD single-strand probes with radioactive star tags sweep filter; one binds
                       at B, unbound probes wash away. Light X-ray film lowers over filter and
                       darkens only at B's position. Set filter aside; keep dish & film aligned.
    s09_col_predict  : Hold dish and exposed film unchanged side by side; A and B outlined
                       identically and neutrally; question card appears in bottom band.
    s10_pause        : PredictPause (4.5 s) holding dish, film, and question card unchanged.
    s11_col_answer   : Both A and B pulse on 'both survived'; dark spot on film pulses and sends
                       alignment guide to B on original dish. Living cells from B transfer to a
                       fresh dish and divide; zoom inset shows BLUE rings with dashed 'possible
                       match' insert (not TEAL yet) copying into daughters.
    s12_grad_matches : Level badge hops 2->3. Two fresh filters with sample spots + 'known match'
                       + 'unrelated DNA' (GRAY). Close-up shows full match vs imperfect related
                       match. Strict wash removes weak match (blank film); gentler wash keeps it
                       (dark film). Film shows expected known match mark, then separate red-outlined
                       'failed run' film with blank known match.
    s13_grad_confirm : Same run: 'unrelated DNA' leaves blank; separate red-outlined unwanted dark
                       mark example. Return to B's ring with dashed insert; reading indicator scans
                       both joins and fragment, building abstract base marks vs 'known sequence'.
                       When all agree, insert fills TEAL + GRAY flanks; brief alternate 'sequence
                       differs' panel shown separately.
    s14_grad_enabled : Recovered BLUE ring stays centered as three small schematic objects pop in
                       on clauses ('gene families', 'protein sequences', 'reporters'), then recede.
    s15_close        : Opening dish and DNA mixture resolve into BLUE ring with verified TEAL
                       fragment, dividing into bacterial copies. Corner badge expands into full
                       HopLadder (here=3), filling rungs 0..3 on the cued words.
    s16_end          : Standard EndCard with endLine word for word.
"""

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder, fit_width

# ------------------------------------------------------------------ COLOUR MAP
WANTED = "#2ED8B6"      # TEAL — wanted gene (distinct from cobalt plasmid blue)
SAMPLE = "#8B93A1"      # GRAY — other sample DNA / flanking DNA
BACT_CHR = TEXT         # WHITE — bacterial chromosome
PLASMID = "#4F86F7"     # BLUE — plasmid vector DNA ring
ENZYME = "#F59E0B"      # ORANGE — restriction cutting enzyme
LIGASE = "#A78BFA"      # VIOLET — ligase sealing enzyme
PROBE = GOLD            # GOLD — DNA probe
FAIL_RED = RED          # RED — failed control run outline
DISH_RIM = "#5B6678"    # dish / filter rim
FILM_BG = "#DDE2EA"     # light X-ray film panel
FILM_DARK = "#141820"   # exposed dark mark on film
BACT_FILL = "#1F2633"   # subtle dark capsule interior

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]

# Fixed schematic colony layout inside a unit dish of radius 1.0 (dish-local coords)
# Each entry: (dx, dy, kind) where kind in {"teal", "gray", "empty"}
COLONY_LAYOUT = [
    (-0.46, 0.44, "gray"),
    (0.06, 0.56, "gray"),
    (0.50, 0.24, "empty"),
    (-0.56, -0.06, "gray"),
    (-0.10, 0.08, "gray"),   # Group A
    (0.32, -0.18, "teal"),   # Group B (wanted gene)
    (-0.34, -0.50, "gray"),
    (0.16, -0.58, "gray"),
]
IDX_A = 4
IDX_B = 5


# ------------------------------------------------------------------ LEVEL BADGE
def level_badge(level_index):
    """Mini HopLadder in the top-left box (x: -6.3..-3.6, y: 1.7..3.5).
    Four rungs, simplest (0) at bottom. Gold rung + Hex standing on it.
    Level name sits immediately to the right in GOLD, bold, size 32.
    """
    x_lad = -6.0
    half = 0.22
    y_bot = 1.92
    spacing = 0.38
    top_y = y_bot + 3 * spacing

    rails = VGroup(
        Line([x_lad - half, y_bot - 0.14, 0], [x_lad - half, top_y + 0.36, 0], color=TEXT, stroke_width=3),
        Line([x_lad + half, y_bot - 0.14, 0], [x_lad + half, top_y + 0.36, 0], color=TEXT, stroke_width=3),
    )
    rungs = VGroup(*[
        Line([x_lad - half, y_bot + i * spacing, 0], [x_lad + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=3.5)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line([x_lad - half * 0.85, y_bot + level_index * spacing, 0],
                     [x_lad + half * 0.85, y_bot + level_index * spacing, 0],
                     color=GOLD, stroke_width=5)
    hx = hex_mascot(0.42)
    hx.move_to([x_lad, y_bot + level_index * spacing + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True
    gold_rung.layout_ok = True

    lbl = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    lbl.move_to([x_lad + half + 0.20, y_bot + 1.5 * spacing + 0.05, 0], aligned_edge=LEFT)
    if lbl.get_right()[0] > -3.52:
        lbl.scale((-3.52 - lbl.get_left()[0]) / lbl.width)
        lbl.move_to([x_lad + half + 0.20, y_bot + 1.5 * spacing + 0.05, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_rung, hx, lbl)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_rung
    g.hex = hx
    g.label = lbl
    g.rung_y = lambda i: y_bot + i * spacing
    g.stand = lambda i: np.array([x_lad, y_bot + i * spacing + hx.height / 2 + 0.03, 0])
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung on the badge, gold moving, label swapping, subtle pop."""
    new_y = badge.rung_y(new_level)
    new_lbl = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_lbl.move_to(badge.label.get_left(), aligned_edge=LEFT)
    if new_lbl.get_right()[0] > -3.52:
        new_lbl.scale((-3.52 - new_lbl.get_left()[0]) / new_lbl.width)
        new_lbl.move_to(badge.label.get_left(), aligned_edge=LEFT)

    old_lbl = badge.label
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(badge.stand(new_level)),
        badge.gold.animate.move_to([badge.gold.get_center()[0], new_y, 0]),
        swap(old_lbl, new_lbl, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_lbl
    badge.level_index = new_level
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)


# ------------------------------------------------------------------ SHARED HELPERS
def make_double_ribbon(x0, x1, y, gap=0.14, color=SAMPLE, wanted_span=None, stroke_w=4.5):
    """Two parallel horizontal paths representing double-stranded DNA.
    If wanted_span=(wx0, wx1) is given, that segment is colored WANTED.
    """
    g = VGroup()
    if wanted_span is None:
        for s in (-1, 1):
            g.add(Line([x0, y + s * gap / 2, 0], [x1, y + s * gap / 2, 0], color=color, stroke_width=stroke_w))
    else:
        wx0, wx1 = wanted_span
        for s in (-1, 1):
            yy = y + s * gap / 2
            if wx0 > x0:
                g.add(Line([x0, yy, 0], [wx0, yy, 0], color=color, stroke_width=stroke_w))
            g.add(Line([wx0, yy, 0], [wx1, yy, 0], color=WANTED, stroke_width=stroke_w + 0.8))
            if wx1 < x1:
                g.add(Line([wx1, yy, 0], [x1, yy, 0], color=color, stroke_width=stroke_w))
    # schematic base rungs
    n = max(4, int((x1 - x0) / 0.22))
    for i in range(1, n):
        xx = x0 + (x1 - x0) * i / n
        c = WANTED if (wanted_span and wanted_span[0] <= xx <= wanted_span[1]) else color
        rung = Line([xx, y - gap / 2, 0], [xx, y + gap / 2, 0], color=c, stroke_width=1.8).set_opacity(0.6)
        rung.layout_ok = True
        g.add(rung)
    return g


def make_bacterium(center=ORIGIN, width=1.6, height=0.72, stroke=TEXT, fill=BACT_FILL, stroke_w=3):
    """Simple capsule-shaped bacterial cell outline."""
    cap = RoundedRectangle(corner_radius=height / 2, width=width, height=height,
                           stroke_color=stroke, stroke_width=stroke_w, fill_color=fill, fill_opacity=0.85)
    cap.move_to(center)
    return cap


def make_chromosome(center=ORIGIN, rx=0.65, ry=0.45, color=BACT_CHR, stroke_w=2.8, seed=7):
    """Folded WHITE bacterial chromosome (closed wavy loop)."""
    rng = np.random.default_rng(seed)
    n = 18
    angles = np.linspace(0, 2 * np.pi, n, endpoint=False)
    radii = 1.0 + 0.24 * np.sin(3 * angles) + rng.uniform(-0.14, 0.14, n)
    pts = [center + np.array([rx * r * np.cos(a), ry * r * np.sin(a), 0]) for a, r in zip(angles, radii)]
    loop = VMobject(stroke_color=color, stroke_width=stroke_w)
    loop.set_points_smoothly(pts + [pts[0]])
    return loop


def make_plasmid_ring(center=ORIGIN, radius=0.9, gap_angle=0.0, insert_color=None, insert_dashed=False,
                      insert_span=0.58, show_ori=True, show_res=True, res_label=False, stroke_w=4.0,
                      ori_angle=np.pi / 2, res_angle=-np.pi / 2):
    """Double-stranded BLUE plasmid ring with:
      - white dot at copying start site (ori_angle = top by default, same on every enlarged ring)
      - short survival/resistance gene stripe elsewhere (res_angle = bottom by default)
      - optional open gap at angle 0 (right side) or inserted DNA segment at angle 0
    """
    dr = 0.085
    g = VGroup()
    r_in, r_out = radius - dr / 2, radius + dr / 2

    if insert_color is None:
        if gap_angle <= 1e-4:
            outer = Circle(radius=r_out, color=PLASMID, stroke_width=stroke_w).move_to(center)
            inner = Circle(radius=r_in, color=PLASMID, stroke_width=stroke_w).move_to(center)
            g.add(outer, inner)
        else:
            start = gap_angle / 2
            arc_len = 2 * np.pi - gap_angle
            outer = Arc(radius=r_out, start_angle=start, angle=arc_len, color=PLASMID, stroke_width=stroke_w).move_arc_center_to(center)
            inner = Arc(radius=r_in, start_angle=start, angle=arc_len, color=PLASMID, stroke_width=stroke_w).move_arc_center_to(center)
            g.add(outer, inner)
    else:
        start = insert_span / 2
        arc_len = 2 * np.pi - insert_span
        outer = Arc(radius=r_out, start_angle=start, angle=arc_len, color=PLASMID, stroke_width=stroke_w).move_arc_center_to(center)
        inner = Arc(radius=r_in, start_angle=start, angle=arc_len, color=PLASMID, stroke_width=stroke_w).move_arc_center_to(center)
        g.add(outer, inner)
        # inserted double-strand arc
        if insert_dashed:
            ins_out = DashedVMobject(
                Arc(radius=r_out, start_angle=-insert_span / 2, angle=insert_span, color=insert_color, stroke_width=stroke_w + 0.6).move_arc_center_to(center),
                num_dashes=7, dashed_ratio=0.55,
            )
            ins_in = DashedVMobject(
                Arc(radius=r_in, start_angle=-insert_span / 2, angle=insert_span, color=insert_color, stroke_width=stroke_w + 0.6).move_arc_center_to(center),
                num_dashes=7, dashed_ratio=0.55,
            )
        else:
            ins_out = Arc(radius=r_out, start_angle=-insert_span / 2, angle=insert_span, color=insert_color, stroke_width=stroke_w + 0.8).move_arc_center_to(center)
            ins_in = Arc(radius=r_in, start_angle=-insert_span / 2, angle=insert_span, color=insert_color, stroke_width=stroke_w + 0.8).move_arc_center_to(center)
        g.add(ins_out, ins_in)

    # white origin dot (same position on every enlarged ring)
    ori_pos = center + np.array([radius * np.cos(ori_angle), radius * np.sin(ori_angle), 0])
    ori = Dot(ori_pos, radius=max(0.065, radius * 0.085), color=TEXT, z_index=4)
    if show_ori:
        g.add(ori)

    # resistance gene stripe (bright white-gold short stripe clearly distinct on blue ring)
    res_span = 0.42
    res_arc = Arc(radius=r_out + 0.015, start_angle=res_angle - res_span / 2, angle=res_span,
                  color=TEXT, stroke_width=stroke_w + 3.0).move_arc_center_to(center)
    res_arc.set_cap_style(CapStyleType.ROUND)
    res_in = Arc(radius=r_in - 0.015, start_angle=res_angle - res_span / 2, angle=res_span,
                 color=PLASMID, stroke_width=stroke_w).move_arc_center_to(center)
    if show_res:
        g.add(res_arc)

    g.ori = ori
    g.res = res_arc
    g.radius = radius
    g.center_pt = np.array(center, dtype=float)
    return g


def make_dish(center=ORIGIN, radius=1.9, label=None, label_pos="below", rim_color=DISH_RIM, fill_color="#171C26"):
    """Schematic circular culture dish with optional rim label."""
    outer = Circle(radius=radius, stroke_color=rim_color, stroke_width=4, fill_color=fill_color, fill_opacity=0.92).move_to(center)
    inner = Circle(radius=radius * 0.94, stroke_color=rim_color, stroke_width=1.5, fill_opacity=0.0).set_stroke(opacity=0.45).move_to(center)
    inner.layout_ok = True
    g = VGroup(outer, inner)
    if label:
        t = T(label, size=28, color=TEXT)
        if label_pos == "below":
            t.next_to(outer, DOWN, buff=0.18)
        else:
            t.next_to(outer, UP, buff=0.18)
        g.add(t)
        g.label = t
    g.outer = outer
    g.radius = radius
    g.center_pt = np.array(center, dtype=float)
    return g


def make_filter(center=ORIGIN, radius=1.9, notch=True, fill_color="#232A38", rim_color="#8C97AB"):
    """Circular transfer filter with an asymmetric registration notch mark at upper-left."""
    disc = Circle(radius=radius, stroke_color=rim_color, stroke_width=3.5, fill_color=fill_color, fill_opacity=0.95).move_to(center)
    g = VGroup(disc)
    if notch:
        ang = 2.35  # asymmetric upper-left position
        p = center + np.array([radius * 0.98 * np.cos(ang), radius * 0.98 * np.sin(ang), 0])
        mark = Triangle(color=GOLD, fill_color=GOLD, fill_opacity=0.9, stroke_width=1.5).scale(0.14)
        mark.rotate(ang + np.pi / 2).move_to(p)
        g.add(mark)
        g.mark = mark
    g.disc = disc
    g.radius = radius
    g.center_pt = np.array(center, dtype=float)
    return g


def make_colonies(dish_center, dish_radius, color_map=None, show_labels=False, active_indices=None, neutral=False):
    """Build the 8 schematic colony circles in COLONY_LAYOUT positions."""
    if active_indices is None:
        active_indices = list(range(len(COLONY_LAYOUT)))
    cols = VGroup()
    for i, (dx, dy, kind) in enumerate(COLONY_LAYOUT):
        pos = np.array(dish_center) + np.array([dx * dish_radius, dy * dish_radius, 0])
        if neutral:
            c = "#C8D0DC"
        elif color_map and kind in color_map:
            c = color_map[kind]
        else:
            c = "#C8D0DC"
        r = dish_radius * (0.11 if i in (IDX_A, IDX_B) else 0.095)
        dot = Circle(radius=r, stroke_color=TEXT, stroke_width=2.0, fill_color=c, fill_opacity=0.82).move_to(pos)
        if i not in active_indices:
            dot.set_opacity(0.0)
        cols.add(dot)
    return cols


def make_probe(center=ORIGIN, length=1.25, color=PROBE, with_tag=True, horizontal=True):
    """GOLD single-stranded DNA probe with a small outlined radioactive star tag at one end."""
    if horizontal:
        strand = Line(center + LEFT * length / 2, center + RIGHT * length / 2, color=color, stroke_width=4.5)
        teeth = VGroup(*[
            Line(center + RIGHT * x, center + RIGHT * x + DOWN * 0.14, color=color, stroke_width=2.4)
            for x in np.linspace(-length * 0.42, length * 0.42, 7)
        ])
        tag_pos = center + RIGHT * (length / 2 + 0.16)
    else:
        strand = Line(center + DOWN * length / 2, center + UP * length / 2, color=color, stroke_width=4.5)
        teeth = VGroup(*[
            Line(center + UP * y, center + UP * y + RIGHT * 0.14, color=color, stroke_width=2.4)
            for y in np.linspace(-length * 0.42, length * 0.42, 7)
        ])
        tag_pos = center + UP * (length / 2 + 0.16)
    g = VGroup(strand, teeth)
    if with_tag:
        tag = RegularPolygon(n=6, radius=0.14, stroke_color=color, stroke_width=2.5, fill_color=BG, fill_opacity=1.0).move_to(tag_pos)
        star_dot = Dot(tag_pos, radius=0.055, color=color)
        g.add(tag, star_dot)
        g.tag = VGroup(tag, star_dot)
    return g


def make_enzyme_shape(color=ENZYME, width=0.52, height=0.40):
    """Simple notched schematic enzyme shape (not a molecular structure)."""
    p = RoundedRectangle(corner_radius=0.14, width=width, height=height,
                         stroke_color=color, stroke_width=2.5, fill_color=color, fill_opacity=0.28)
    return p


def make_film_panel(center=ORIGIN, radius=1.9, show_spot_at=None, notch=True):
    """Light X-ray film panel aligned to a circular filter, with optional dark exposed spot."""
    sq = RoundedRectangle(corner_radius=0.22, width=radius * 2.1, height=radius * 2.1,
                          stroke_color="#9AA5B8", stroke_width=3.5, fill_color=FILM_BG, fill_opacity=0.96).move_to(center)
    g = VGroup(sq)
    if notch:
        ang = 2.35
        p = center + np.array([radius * 0.98 * np.cos(ang), radius * 0.98 * np.sin(ang), 0])
        mark = Triangle(color=GOLD, fill_color=GOLD, fill_opacity=0.9, stroke_width=1.5).scale(0.14)
        mark.rotate(ang + np.pi / 2).move_to(p)
        g.add(mark)
        g.mark = mark
    if show_spot_at is not None:
        spots = show_spot_at if isinstance(show_spot_at, (list, tuple)) else [show_spot_at]
        for (dx, dy) in spots:
            sp = Circle(radius=radius * 0.13, stroke_color=FILM_DARK, stroke_width=1.5,
                        fill_color=FILM_DARK, fill_opacity=0.92).move_to(
                center + np.array([dx * radius, dy * radius, 0])
            )
            g.add(sp)
    g.panel = sq
    g.radius = radius
    g.center_pt = np.array(center, dtype=float)
    return g


def make_reg_dish_and_film(dish_c=LEFT * 3.1 + UP * 0.15, film_c=RIGHT * 3.1 + UP * 0.15, radius=1.72,
                           highlight_ab=True, show_spot_b=True):
    """Shared builder for s09_col_predict, s10_pause, and s11_col_answer so they match pixel-for-pixel."""
    dish = make_dish(dish_c, radius=radius, label="original dish")
    cols = make_colonies(dish_c, radius, neutral=True)
    # asymmetric registration mark on dish too for visual matching
    ang = 2.35
    d_mark = Triangle(color=GOLD, fill_color=GOLD, fill_opacity=0.9, stroke_width=1.5).scale(0.14)
    d_mark.rotate(ang + np.pi / 2).move_to(dish_c + np.array([radius * 0.98 * np.cos(ang), radius * 0.98 * np.sin(ang), 0]))

    film = make_film_panel(film_c, radius=radius,
                           show_spot_at=[COLONY_LAYOUT[IDX_B][:2]] if show_spot_b else None, notch=True)
    film_lbl = T("X-ray film", size=28, color=TEXT).next_to(film.panel, DOWN, buff=0.18)

    grp = VGroup(dish, d_mark, cols, film, film_lbl)
    if highlight_ab:
        # Neutral, identical outlines on both dish and film
        for i, nm in ((IDX_A, "A"), (IDX_B, "B")):
            dx, dy, _ = COLONY_LAYOUT[i]
            d_pos = dish_c + np.array([dx * radius, dy * radius, 0])
            f_pos = film_c + np.array([dx * radius, dy * radius, 0])
            dr = Circle(radius=radius * 0.17, stroke_color=TEXT, stroke_width=2.8).move_to(d_pos)
            fr = Circle(radius=radius * 0.17, stroke_color=TEXT, stroke_width=2.8).move_to(f_pos)
            d_txt = T(nm, size=24, color=TEXT, weight=BOLD).next_to(dr, UP if nm == "A" else RIGHT, buff=0.12)
            f_txt = T(nm, size=24, color=FILM_DARK, weight=BOLD).next_to(fr, UP if nm == "A" else RIGHT, buff=0.12)
            grp.add(dr, d_txt, fr, f_txt)
    grp.dish = dish
    grp.cols = cols
    grp.film = film
    grp.film_lbl = film_lbl
    return grp


# ================================================================== SCENES
class S00G7Hook(SpokenScene):
    def construct(self):
        # Dish of schematic cells fills the frame
        rng = np.random.default_rng(7)
        dish = make_dish(ORIGIN + UP * 0.15, radius=3.05, rim_color=DISH_RIM)
        cells = VGroup()
        positions = [
            (-1.5, 1.3), (-0.3, 1.75), (1.1, 1.45), (1.85, 0.35),
            (-1.9, -0.05), (0.0, 0.15), (1.25, -0.85), (-1.1, -1.35),
            (0.25, -1.75), (-0.95, 0.7), (0.85, 0.55), (-0.3, -0.8),
        ]
        for i, (cx, cy) in enumerate(positions):
            c = make_bacterium(center=[cx, cy + 0.15, 0], width=0.92, height=0.44, stroke=SAMPLE if i != 5 else BACT_CHR)
            dna = make_chromosome(center=[cx, cy + 0.15, 0], rx=0.28, ry=0.14, color=SAMPLE if i != 5 else BACT_CHR, stroke_w=2.0, seed=10 + i)
            cells.add(VGroup(c, dna))
        tag = scope_tag("schematic")
        self.add(dish, cells, tag)

        # Zoom into center cell and unfold its DNA
        self.at("contains thousands")
        target_cell = cells[5]
        other_cells = VGroup(*[cells[i] for i in range(len(cells)) if i != 5])
        big_cell = make_bacterium(center=ORIGIN + UP * 0.15, width=9.6, height=4.0, stroke=BACT_CHR, stroke_w=3.5)
        unfolded = make_double_ribbon(-4.2, 4.2, 0.15, gap=0.22, color=SAMPLE, wanted_span=(-0.45, 0.55), stroke_w=5.0)
        gene_lbl = T("wanted gene", size=30, color=WANTED, weight=BOLD).next_to([-0.0, 0.45, 0], UP, buff=0.45)

        self.play(
            FadeOut(dish, run_time=0.5),
            FadeOut(other_cells, run_time=0.5),
            ReplacementTransform(target_cell[0], big_cell),
            ReplacementTransform(target_cell[1], unfolded),
            run_time=1.3,
        )
        self.play(FadeIn(gene_lbl, shift=DOWN * 0.12), run_time=0.45)

        # Pull back to show this little stretch among many other stretches
        self.at("separate one gene")
        ribbons = VGroup()
        for r_idx, yy in enumerate([1.85, 1.0, 0.15, -0.7, -1.55]):
            ws = (-0.55, 0.45) if r_idx == 2 else None
            ribbons.add(make_double_ribbon(-4.9, 4.9, yy, gap=0.14, color=SAMPLE, wanted_span=ws, stroke_w=3.6))
        self.play(
            FadeOut(big_cell, run_time=0.45),
            ReplacementTransform(unfolded, ribbons[2]),
            gene_lbl.animate.scale(0.84).move_to([-0.05, 0.56, 0]),
            *[FadeIn(ribbons[i], shift=DOWN * 0.08 * (i - 2)) for i in (0, 1, 3, 4)],
            run_time=1.1,
        )

        # Question mark pulses beside the TEAL gene on the question
        self.at("make copies")
        q_mark = T("?", size=56, color=GOLD, weight=BOLD).move_to([0.95, 0.15, 0])
        q_mark.layout_ok = True
        self.play(FadeIn(q_mark, scale=0.6), run_time=0.35)
        self.play(q_mark.animate.scale(1.22), rate_func=there_and_back, run_time=0.55)
        self.play(q_mark.animate.scale(1.18), rate_func=there_and_back, run_time=0.55)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Gene Cloning"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic analogy")
        self.add(badge, tag)

        # Mixed DNA pieces first
        colors = [WANTED, SAMPLE, "#A5B0C2", "#6C7687"]
        mixed = VGroup()
        positions = [(-2.2, 0.5), (-0.8, -0.35), (0.65, 0.55), (2.05, -0.25),
                     (-1.4, -0.95), (0.15, 0.95), (1.35, -0.85), (0.05, -0.1)]
        for i, (px, py) in enumerate(positions):
            c = WANTED if i in (0, 4) else SAMPLE
            bar = make_double_ribbon(px - 0.55, px + 0.55, py, gap=0.11, color=c, stroke_w=3.2)
            mixed.add(bar)
        self.add(mixed)

        # Turn into separate sheets of paper, then stacks of copies (no mixed stacks)
        self.at("separate stacks")
        stack_xs = [-4.2, -1.4, 1.4, 4.2]
        stack_colors = [WANTED, SAMPLE, SAMPLE, SAMPLE]
        sheets = VGroup()
        for sx, col in zip(stack_xs, stack_colors):
            st = VGroup()
            for k in range(4):
                rect = RoundedRectangle(corner_radius=0.06, width=1.65, height=1.1,
                                        stroke_color=col, stroke_width=2.6, fill_color=BACT_FILL, fill_opacity=0.95)
                lines = VGroup(*[
                    Line(rect.get_left() + RIGHT * 0.22 + UP * dy,
                         rect.get_right() + LEFT * 0.22 + UP * dy,
                         color=col, stroke_width=2.2)
                    for dy in (0.22, 0.0, -0.22)
                ])
                sh = VGroup(rect, lines).move_to([sx + k * 0.06, -0.15 + k * 0.14, 0])
                st.add(sh)
            sheets.add(st)

        # Animate mixed pile turning into the 4 first sheets, then duplicating into stacks
        first_sheets = VGroup(*[s[0] for s in sheets])
        self.play(ReplacementTransform(mixed, first_sheets), run_time=1.0)
        for k in range(1, 4):
            self.play(*[FadeIn(sheets[i][k], shift=UP * 0.12) for i in range(4)], run_time=0.4)

        # Transform stacks into separate groups of bacterial cells
        self.at("bacteria do the copying")
        groups = VGroup()
        for gi, (sx, col) in enumerate(zip(stack_xs, stack_colors)):
            grp = VGroup()
            offsets = [(0, 0)]
            for dx, dy in offsets:
                cell = make_bacterium([sx + dx, -0.2 + dy, 0], width=1.55, height=0.68, stroke=TEXT)
                dna = Circle(radius=0.17, color=col, stroke_width=3.5).move_to([sx + dx, -0.2 + dy, 0])
                grp.add(VGroup(cell, dna))
            groups.add(grp)
        self.play(ReplacementTransform(sheets, groups), run_time=1.0)

        # Cells divide equally into groups of 4 carrying copies of one DNA piece
        self.at("each group can carry")
        target_offsets = [(-0.48, 0.55), (0.48, 0.55), (-0.48, -0.55), (0.48, -0.55)]
        expanded = VGroup()
        for gi, (sx, col) in enumerate(zip(stack_xs, stack_colors)):
            grp = VGroup()
            for dx, dy in target_offsets:
                cell = make_bacterium([sx + dx, -0.2 + dy, 0], width=1.18, height=0.52, stroke=TEXT)
                dna = Circle(radius=0.13, color=col, stroke_width=3.2).move_to([sx + dx, -0.2 + dy, 0])
                grp.add(VGroup(cell, dna))
            expanded.add(grp)
        # First double: 1 -> 2 per group
        mid = VGroup()
        for gi, (sx, col) in enumerate(zip(stack_xs, stack_colors)):
            grp = VGroup()
            for dx, dy in [(0, 0.45), (0, -0.45)]:
                cell = make_bacterium([sx + dx, -0.2 + dy, 0], width=1.32, height=0.58, stroke=TEXT)
                dna = Circle(radius=0.15, color=col, stroke_width=3.2).move_to([sx + dx, -0.2 + dy, 0])
                grp.add(VGroup(cell, dna))
            mid.add(grp)
        self.play(ReplacementTransform(groups, mid), run_time=0.85)
        self.play(ReplacementTransform(mid, expanded), run_time=0.95)

        # Small question mark hovers over the row of groups (no selection highlight)
        self.at("finding the group")
        q_lbl = T("?", size=58, color=GOLD, weight=BOLD).move_to([0.0, 1.35, 0])
        self.play(FadeIn(q_lbl, shift=DOWN * 0.15), run_time=0.4)
        self.play(q_lbl.animate.shift(UP * 0.15), rate_func=there_and_back, run_time=0.7)
        self.finish()


class S03HsVector(SpokenScene):
    def construct(self):
        # Start on Grade 7 and hop to High school on "a plasmid vector"
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Zoomed bacterial cell with folded WHITE chromosome
        cell = make_bacterium([0.0, -0.25, 0], width=9.8, height=4.65, stroke=BACT_CHR, stroke_w=3.5)
        chrom = make_chromosome([-2.15, -0.05, 0], rx=1.65, ry=1.18, color=BACT_CHR, stroke_w=3.2, seed=11)
        chrom_lbl = T("bacterial chromosome", size=24, color=BACT_CHR).next_to(chrom, DOWN, buff=0.18)
        self.add(cell, chrom)

        self.at("a plasmid vector")
        ring = make_plasmid_ring([2.15, -0.1, 0], radius=1.18, show_ori=True, show_res=True, stroke_w=4.5)
        vec_lbl = T("plasmid vector", size=28, color=PLASMID, weight=BOLD).next_to(ring, UP, buff=0.18)
        hop_badge(self, badge, 1, run_time=0.6)
        self.play(Create(ring), FadeIn(vec_lbl, shift=DOWN * 0.1), FadeIn(chrom_lbl), run_time=0.85)

        # Pulse white origin dot on "lets bacteria copy it" and replicate into two rings
        self.at("lets bacteria copy")
        ori_halo = Circle(radius=0.24, stroke_color=TEXT, stroke_width=3.5).move_to(ring.ori.get_center())
        ori_halo.layout_ok = True
        self.play(Create(ori_halo), ring.ori.animate.scale(1.45), run_time=0.35)
        self.play(FadeOut(ori_halo), ring.ori.animate.scale(1 / 1.45), run_time=0.35)

        ring_copy = make_plasmid_ring([2.15, -0.1, 0], radius=1.18, show_ori=True, show_res=True, stroke_w=4.5)
        self.play(
            ring.animate.shift(LEFT * 0.95).scale(0.8),
            ring_copy.animate.shift(RIGHT * 1.15).scale(0.8),
            vec_lbl.animate.move_to([2.25, 1.38, 0]),
            run_time=1.0,
        )

        # Attach another DNA piece and copy that too
        self.at("attach another")
        self.play(FadeOut(ring_copy), FadeOut(vec_lbl), run_time=0.3)
        ring_ins = make_plasmid_ring([2.0, -0.1, 0], radius=1.12, insert_color=WANTED, show_ori=True, show_res=True, stroke_w=4.5)
        self.play(ReplacementTransform(ring, ring_ins), run_time=0.7)

        ring_ins_copy = make_plasmid_ring([2.0, -0.1, 0], radius=1.12, insert_color=WANTED, show_ori=True, show_res=True, stroke_w=4.5)
        self.play(
            ring_ins.animate.move_to([0.95, -0.1, 0]).scale(0.82),
            ring_ins_copy.animate.move_to([3.2, -0.1, 0]).scale(0.82),
            run_time=0.95,
        )

        # Pan out to empty ring and sample DNA side by side, ready for s04
        self.at("copy that too")
        empty_ring = make_plasmid_ring([-3.0, -0.35, 0], radius=1.15, show_ori=True, show_res=True, stroke_w=4.5)
        sample_dna = make_double_ribbon(-0.7, 5.6, -0.35, gap=0.18, color=SAMPLE, wanted_span=(1.7, 3.2), stroke_w=4.2)
        self.play(
            FadeOut(cell), FadeOut(chrom), FadeOut(chrom_lbl),
            FadeOut(ring_ins), FadeOut(ring_ins_copy),
            FadeIn(empty_ring, shift=RIGHT * 0.2),
            FadeIn(sample_dna, shift=LEFT * 0.2),
            run_time=0.9,
        )
        self.finish()


class S04HsJoin(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Hold empty BLUE rings and long sample DNA side by side
        ring_main = make_plasmid_ring([-3.65, -0.15, 0], radius=1.12, show_ori=True, show_res=True, stroke_w=4.5)
        ring_bg1 = make_plasmid_ring([-5.35, -1.75, 0], radius=0.45, show_ori=True, show_res=True, stroke_w=2.8)
        ring_bg2 = make_plasmid_ring([-2.15, -1.95, 0], radius=0.45, show_ori=True, show_res=True, stroke_w=2.8)

        # Long sample DNA with TEAL gene inside flanking GRAY stretches
        sample_y = -0.15
        sample_dna = make_double_ribbon(-0.6, 5.8, sample_y, gap=0.18, color=SAMPLE, wanted_span=(2.0, 3.35), stroke_w=4.2)
        # Mark recognition sites at x = 1.25 and x = 4.10 (with short GRAY flanks around TEAL)
        cut_xs = [1.25, 4.10]
        rec_marks = VGroup(*[
            Line([cx, sample_y - 0.26, 0], [cx, sample_y + 0.26, 0], color=ENZYME, stroke_width=3.5)
            for cx in cut_xs
        ])
        rec_marks.layout_ok = True
        self.add(ring_main, ring_bg1, ring_bg2, sample_dna, rec_marks)

        # ORANGE restriction enzymes dock and make staggered cuts
        self.at("restriction enzymes")
        enz_l = make_enzyme_shape(ENZYME, 0.56, 0.44).move_to([1.25, sample_y + 0.72, 0])
        enz_r = make_enzyme_shape(ENZYME, 0.56, 0.44).move_to([4.10, sample_y + 0.72, 0])
        enz_v = make_enzyme_shape(ENZYME, 0.56, 0.44).move_to([-2.55, sample_y + 0.72, 0])
        enz_lbl = T("restriction enzyme", size=26, color=ENZYME, weight=BOLD).move_to([2.68, 1.5, 0])
        self.play(FadeIn(enz_l), FadeIn(enz_r), FadeIn(enz_v), FadeIn(enz_lbl), run_time=0.55)
        self.play(
            enz_l.animate.move_to([1.25, sample_y + 0.12, 0]),
            enz_r.animate.move_to([4.10, sample_y + 0.12, 0]),
            enz_v.animate.move_to([-2.55, sample_y, 0]),
            run_time=0.75,
        )

        # Separate into staggered-end fragments & open ring
        self.at("matching ends")
        # Staggered fragment containing TEAL + short GRAY flanks
        gap = 0.22
        def staggered_frag(x0, x1, y, color=SAMPLE, wanted_span=None, oh=0.28, sw=4.6):
            g = VGroup()
            top_x0, top_x1 = x0, x1 + oh
            bot_x0, bot_x1 = x0 + oh, x1
            if wanted_span is None:
                g.add(Line([top_x0, y + gap / 2, 0], [top_x1, y + gap / 2, 0], color=color, stroke_width=sw))
                g.add(Line([bot_x0, y - gap / 2, 0], [bot_x1, y - gap / 2, 0], color=color, stroke_width=sw))
            else:
                wx0, wx1 = wanted_span
                g.add(Line([top_x0, y + gap / 2, 0], [wx0, y + gap / 2, 0], color=color, stroke_width=sw))
                g.add(Line([wx0, y + gap / 2, 0], [wx1, y + gap / 2, 0], color=WANTED, stroke_width=sw + 0.8))
                g.add(Line([wx1, y + gap / 2, 0], [top_x1, y + gap / 2, 0], color=color, stroke_width=sw))
                g.add(Line([bot_x0, y - gap / 2, 0], [wx0, y - gap / 2, 0], color=color, stroke_width=sw))
                g.add(Line([wx0, y - gap / 2, 0], [wx1, y - gap / 2, 0], color=WANTED, stroke_width=sw + 0.8))
                g.add(Line([wx1, y - gap / 2, 0], [bot_x1, y - gap / 2, 0], color=color, stroke_width=sw))
            # little complementary overhang ticks
            for xx in (x0 + 0.14, x1 + 0.14):
                g.add(Line([xx, y + gap / 2, 0], [xx, y + gap / 2 - 0.08, 0], color=ENZYME, stroke_width=2.5))
            return g

        # Zoom in on open plasmid vector and TEAL fragment pairing
        open_c = np.array([-0.15, -0.35, 0.0])
        open_r = 1.55
        gap_ang = 1.24
        dr_ring = 0.085
        r_in_z = open_r - dr_ring / 2
        r_out_z = open_r + dr_ring / 2

        def make_flanked_ring(center, radius, ori_radius=0.072, stroke_w=5.5,
                              insert_span=1.24, flank_span=0.28):
            dr = 0.085
            r_in, r_out = radius - dr / 2, radius + dr / 2
            start = insert_span / 2
            arc_len = 2 * np.pi - insert_span
            g = VGroup()
            g.add(Arc(radius=r_out, start_angle=start, angle=arc_len, color=PLASMID, stroke_width=stroke_w).move_arc_center_to(center))
            g.add(Arc(radius=r_in, start_angle=start, angle=arc_len, color=PLASMID, stroke_width=stroke_w).move_arc_center_to(center))
            # Short GRAY flanks on both sides of the central TEAL gene
            gene_span = insert_span - 2 * flank_span
            for r_cur, sw_g in ((r_out, stroke_w), (r_in, stroke_w)):
                g.add(Arc(radius=r_cur, start_angle=gene_span / 2, angle=flank_span, color=SAMPLE, stroke_width=sw_g).move_arc_center_to(center))
                g.add(Arc(radius=r_cur, start_angle=-gene_span / 2, angle=gene_span, color=WANTED, stroke_width=sw_g + 0.8).move_arc_center_to(center))
                g.add(Arc(radius=r_cur, start_angle=-insert_span / 2, angle=flank_span, color=SAMPLE, stroke_width=sw_g).move_arc_center_to(center))
            ori_pos = np.array(center) + np.array([radius * np.cos(np.pi / 2), radius * np.sin(np.pi / 2), 0])
            ori = Dot(ori_pos, radius=ori_radius, color=TEXT, z_index=4)
            res_span = 0.42
            res_arc = Arc(radius=r_out + 0.015, start_angle=-np.pi / 2 - res_span / 2, angle=res_span,
                          color=TEXT, stroke_width=stroke_w + 3.0).move_arc_center_to(center)
            res_arc.set_cap_style(CapStyleType.ROUND)
            g.add(ori, res_arc)
            g.ori = ori
            g.res = res_arc
            g.radius = radius
            g.center_pt = np.array(center, dtype=float)
            return g

        open_ring = make_plasmid_ring(open_c, radius=open_r, gap_angle=gap_ang, show_ori=True, show_res=True, stroke_w=5.5)
        # Keep white origin dot modest during zoom (instead of scaling up with radius)
        open_ring.ori.scale(0.072 / max(0.065, open_r * 0.085))
        # complementary overhang tips on open ring (orange staggered extensions)
        oh_ang = 0.16
        oh_top = Arc(radius=r_out_z, start_angle=-gap_ang / 2, angle=oh_ang, color=ENZYME, stroke_width=4.6).move_arc_center_to(open_c)
        oh_bot = Arc(radius=r_in_z, start_angle=gap_ang / 2 - oh_ang, angle=oh_ang, color=ENZYME, stroke_width=4.6).move_arc_center_to(open_c)
        open_grp = VGroup(open_ring, oh_top, oh_bot)

        # Curved fragment arc with short GRAY flanks, TEAL gene in center, matching orange staggered overhangs
        flank_span = 0.28
        gene_span = gap_ang - 2 * flank_span
        def make_curved_frag(center, radius, offset_x=0.0, stroke_w=5.6):
            r_in, r_out = radius - dr_ring / 2, radius + dr_ring / 2
            c = np.array(center) + np.array([offset_x, 0.0, 0.0])
            fg = VGroup()
            # outer strand: spans [-gap/2, +gap/2 - oh_ang] so it pairs with oh_top/oh_bot
            fg.add(Arc(radius=r_out, start_angle=gene_span / 2, angle=flank_span, color=SAMPLE, stroke_width=stroke_w).move_arc_center_to(c))
            fg.add(Arc(radius=r_out, start_angle=-gene_span / 2, angle=gene_span, color=WANTED, stroke_width=stroke_w + 0.8).move_arc_center_to(c))
            fg.add(Arc(radius=r_out, start_angle=-gap_ang / 2, angle=flank_span, color=SAMPLE, stroke_width=stroke_w).move_arc_center_to(c))
            # inner strand
            fg.add(Arc(radius=r_in, start_angle=gene_span / 2, angle=flank_span, color=SAMPLE, stroke_width=stroke_w).move_arc_center_to(c))
            fg.add(Arc(radius=r_in, start_angle=-gene_span / 2, angle=gene_span, color=WANTED, stroke_width=stroke_w + 0.8).move_arc_center_to(c))
            fg.add(Arc(radius=r_in, start_angle=-gap_ang / 2, angle=flank_span, color=SAMPLE, stroke_width=stroke_w).move_arc_center_to(c))
            # orange matching overhang ticks at both staggered ends
            fg.add(Arc(radius=r_out, start_angle=gap_ang / 2 - oh_ang, angle=oh_ang, color=ENZYME, stroke_width=4.6).move_arc_center_to(c))
            fg.add(Arc(radius=r_in, start_angle=-gap_ang / 2, angle=oh_ang, color=ENZYME, stroke_width=4.6).move_arc_center_to(c))
            return fg

        frag_straight = staggered_frag(2.05, 4.95, -0.35, color=SAMPLE, wanted_span=(2.80, 4.20), oh=0.30, sw=5.4)
        frag_curved_out = make_curved_frag(open_c, open_r, offset_x=1.18, stroke_w=5.5)
        frag_curved_in = make_curved_frag(open_c, open_r, offset_x=0.0, stroke_w=5.5)

        self.play(
            FadeOut(enz_l), FadeOut(enz_r), FadeOut(enz_v), FadeOut(enz_lbl),
            FadeOut(rec_marks), FadeOut(ring_bg1), FadeOut(ring_bg2),
            ReplacementTransform(ring_main, open_grp),
            ReplacementTransform(sample_dna, frag_straight),
            run_time=1.0,
        )

        # Fragment curves and slides smoothly into the open vector's complementary ends
        self.play(ReplacementTransform(frag_straight, frag_curved_out), run_time=0.6)
        self.play(Transform(frag_curved_out, frag_curved_in), run_time=0.8)

        # Exact coordinates of the two actual joins on the circle
        join_top = open_c + np.array([open_r * np.cos(gap_ang / 2), open_r * np.sin(gap_ang / 2), 0])
        join_bot = open_c + np.array([open_r * np.cos(-gap_ang / 2), open_r * np.sin(-gap_ang / 2), 0])

        # VIOLET ligase seals both joins -> recombinant DNA (keeping GRAY flanks)
        self.at("ligase")
        lig1 = make_enzyme_shape(LIGASE, 0.50, 0.36).move_to(join_top + np.array([0.42, 0.36, 0]))
        lig2 = make_enzyme_shape(LIGASE, 0.50, 0.36).move_to(join_bot + np.array([0.42, -0.36, 0]))
        lig_lbl = T("ligase", size=28, color=LIGASE, weight=BOLD).move_to([3.05, -0.35, 0])
        lig_l1 = Line(lig_lbl.get_top() + UP * 0.04, lig1.get_right() + LEFT * 0.05, color=LIGASE, stroke_width=2.0)
        lig_l2 = Line(lig_lbl.get_bottom() + DOWN * 0.04, lig2.get_right() + LEFT * 0.05, color=LIGASE, stroke_width=2.0)
        lig_l1.layout_ok = True
        lig_l2.layout_ok = True
        self.play(FadeIn(lig1), FadeIn(lig2), FadeIn(lig_lbl), Create(lig_l1), Create(lig_l2), run_time=0.45)

        self.at("seals the joins")
        joined_ring = make_flanked_ring(open_c, open_r, ori_radius=0.072, stroke_w=5.5, insert_span=gap_ang, flank_span=flank_span)
        self.play(
            FadeOut(lig_l1), FadeOut(lig_l2),
            lig1.animate.move_to(join_top),
            lig2.animate.move_to(join_bot),
            run_time=0.65,
        )
        self.play(
            FadeOut(lig1), FadeOut(lig2), FadeOut(lig_lbl),
            ReplacementTransform(VGroup(open_grp, frag_curved_out), joined_ring),
            run_time=0.85,
        )

        self.at("recombinant dna")
        rec_lbl = T("recombinant DNA", size=32, color=WANTED, weight=BOLD).move_to([0.0, 1.75, 0])
        self.play(FadeIn(rec_lbl, shift=DOWN * 0.12), run_time=0.5)

        # Pull back to mixture of rings (TEAL insert with GRAY flanks, GRAY inserts, and one empty resealed ring)
        self.wait(0.35)
        r_teal = make_flanked_ring([-3.5, -0.35, 0], 0.88, ori_radius=0.062, stroke_w=4.0, insert_span=0.92, flank_span=0.22)
        r_gray1 = make_plasmid_ring([-0.8, 0.35, 0], radius=0.82, insert_color=SAMPLE, show_ori=True, show_res=True, stroke_w=3.8)
        r_gray2 = make_plasmid_ring([1.85, -0.55, 0], radius=0.82, insert_color=SAMPLE, show_ori=True, show_res=True, stroke_w=3.8)
        r_empty = make_plasmid_ring([4.35, 0.25, 0], radius=0.82, insert_color=None, show_ori=True, show_res=True, stroke_w=3.8)
        empty_lbl = T("empty ring", size=24, color=PLASMID).next_to(r_empty, DOWN, buff=0.18)
        self.play(
            ReplacementTransform(joined_ring, r_teal),
            FadeIn(r_gray1, scale=0.6),
            FadeIn(r_gray2, scale=0.6),
            FadeIn(r_empty, scale=0.6),
            FadeIn(empty_lbl),
            run_time=0.95,
        )
        self.finish()


class S05HsGrow(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Isolated bacterial cells taking up rings (or none)
        cell_specs = [
            (-4.2, 0.15, "gray"),
            (-2.1, -0.45, "none"),
            (-0.1, 0.25, "teal"),
            (1.9, -0.35, "empty"),
            (4.0, 0.25, "none"),
        ]
        cells = VGroup()
        rings = VGroup()
        for cx, cy, kind in cell_specs:
            c = make_bacterium([cx, cy, 0], width=1.65, height=0.76, stroke=TEXT)
            cells.add(c)
            if kind == "none":
                rings.add(VGroup())
            else:
                ins = WANTED if kind == "teal" else (SAMPLE if kind == "gray" else None)
                r = make_plasmid_ring([cx, cy + 1.05, 0], radius=0.28, insert_color=ins, show_ori=False, show_res=True, stroke_w=2.8)
                rings.add(r)
        self.add(cells, rings)

        # Rings enter the cells
        self.at("take up")
        self.play(*[
            rings[i].animate.move_to(cells[i].get_center())
            for i in range(len(cell_specs)) if len(rings[i]) > 0
        ], run_time=1.0)

        # Antibiotic dish appears; label resistance gene
        self.at("antibiotics")
        dish = make_dish(LEFT * 1.15 + DOWN * 0.25, radius=2.55, label="antibiotic")
        col_dots = VGroup()
        target_positions = []
        for i, (dx, dy, kind) in enumerate(COLONY_LAYOUT):
            pos = dish.center_pt + np.array([dx * dish.radius, dy * dish.radius, 0])
            target_positions.append(pos)
            # Keep dish colonies neutral so colony B's identity is not spoiled before screening
            dot = Circle(radius=0.11, stroke_color=TEXT, stroke_width=2.0, fill_color="#C8D0DC", fill_opacity=0.88).move_to(pos)
            col_dots.add(dot)
        # two non-transformed cells on the dish
        dead_pos = [dish.center_pt + np.array([-0.15, -0.35, 0]), dish.center_pt + np.array([0.48, 0.52, 0])]
        dead_cells = VGroup(*[make_bacterium(p, width=0.38, height=0.19, stroke=SAMPLE, stroke_w=1.8) for p in dead_pos])

        # Zoom ring inset on right showing resistance gene with a clear leader arrow
        inset_ring = make_plasmid_ring([3.85, 0.72, 0], radius=1.08, insert_color=WANTED, show_ori=True, show_res=True, stroke_w=4.4)
        res_lbl = T("resistance gene", size=26, color=TEXT, weight=BOLD).next_to(inset_ring.res, DOWN, buff=0.72)
        res_arrow = Arrow(res_lbl.get_top() + UP * 0.04, inset_ring.res.get_bottom() + DOWN * 0.05,
                          color=TEXT, stroke_width=3.0, buff=0.04, tip_length=0.2)

        self.play(
            FadeOut(cells), FadeOut(rings),
            FadeIn(dish), FadeIn(dead_cells),
            *[FadeIn(d, scale=0.6) for d in col_dots],
            FadeIn(inset_ring), FadeIn(res_lbl), GrowArrow(res_arrow),
            run_time=1.0,
        )

        # Cells without plasmid dim and stop dividing (never removed)
        self.at("stop cells without")
        ab_wave = Circle(radius=0.35, stroke_color=ENZYME, stroke_width=3.5, fill_opacity=0.0).move_to(dish.center_pt)
        ab_wave.layout_ok = True
        self.play(
            FadeIn(ab_wave),
            ab_wave.animate.scale(dish.radius * 0.92 / 0.35).set_stroke(opacity=0.0),
            dead_cells.animate.set_opacity(0.26).scale(0.88),
            run_time=1.25,
        )
        self.remove(ab_wave)

        # Highlight the resistance gene white stripe as the narrator names it
        self.at("resistance gene")
        self.play(
            inset_ring.res.animate.set_stroke(width=11.0, color=GOLD),
            run_time=0.45,
        )
        self.play(
            inset_ring.res.animate.set_stroke(width=7.4, color=TEXT),
            run_time=0.45,
        )

        # Surviving cells divide into separated visible groups; inset shows copying into daughters
        self.at("divides into a visible")
        self.play(*[
            col_dots[i].animate.scale(2.15)
            for i in range(len(COLONY_LAYOUT))
        ], run_time=1.35)

        # Zoom inset copies ring into two daughter cells
        self.at("copying its dna")
        self.play(FadeOut(res_arrow), FadeOut(res_lbl), run_time=0.25)
        d_left = make_bacterium([3.0, 0.15, 0], width=1.65, height=1.25, stroke=TEXT, stroke_w=2.8)
        d_right = make_bacterium([4.9, 0.15, 0], width=1.65, height=1.25, stroke=TEXT, stroke_w=2.8)
        r_d1 = make_plasmid_ring([3.0, 0.15, 0], radius=0.42, insert_color=WANTED, show_ori=True, show_res=True, stroke_w=3.2)
        r_d2 = make_plasmid_ring([4.9, 0.15, 0], radius=0.42, insert_color=WANTED, show_ori=True, show_res=True, stroke_w=3.2)
        self.play(
            FadeIn(d_left), FadeIn(d_right),
            ReplacementTransform(inset_ring, r_d1),
            FadeIn(r_d2, shift=RIGHT * 0.25),
            run_time=1.0,
        )
        self.finish()


class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        dish = make_dish(ORIGIN + DOWN * 0.1, radius=1.28, rim_color=DISH_RIM)
        cols = make_colonies(dish.center_pt, dish.radius, color_map={"teal": WANTED, "gray": SAMPLE, "empty": PLASMID})
        self.add(badge, tag, dish, cols)

        # 1. Biotech scientist — medicine vial
        self.at("biotech scientists")
        vial_body = RoundedRectangle(corner_radius=0.14, width=0.72, height=1.05, stroke_color=TEXT, stroke_width=3, fill_color=WANTED, fill_opacity=0.28)
        vial_neck = Rectangle(width=0.36, height=0.22, stroke_color=TEXT, stroke_width=2.5, fill_color=BACT_FILL, fill_opacity=1.0).next_to(vial_body, UP, buff=0)
        vial_cap = RoundedRectangle(corner_radius=0.05, width=0.46, height=0.16, stroke_color=GOLD, stroke_width=2.5, fill_color=GOLD, fill_opacity=0.65).next_to(vial_neck, UP, buff=0)
        vial = VGroup(vial_body, vial_neck, vial_cap).move_to([-4.15, -0.1, 0])
        lbl1 = T("biotech scientist", size=24, color=TEXT).next_to(vial, DOWN, buff=0.22)
        self.play(FadeIn(vial, scale=0.6), FadeIn(lbl1), run_time=0.65)

        # 2. Geneticist — DNA strip beside assay dish
        self.at("geneticists")
        assay = Circle(radius=0.45, stroke_color=TEXT, stroke_width=2.8, fill_color=BACT_FILL, fill_opacity=0.9).move_to([3.55, -0.15, 0])
        assay_dot = Dot([3.55, -0.15, 0], radius=0.13, color=WANTED)
        strip = make_double_ribbon(4.15, 4.95, -0.15, gap=0.12, color=PLASMID, wanted_span=(4.38, 4.72), stroke_w=3.0)
        gen = VGroup(assay, assay_dot, strip)
        lbl2 = T("geneticist", size=24, color=TEXT).next_to(gen, DOWN, buff=0.22)
        self.play(FadeIn(gen, scale=0.6), FadeIn(lbl2), run_time=0.65)

        # 3. Plant scientist — seed packet with DNA fragment
        self.at("plant scientists")
        pkt = RoundedRectangle(corner_radius=0.1, width=0.95, height=1.1, stroke_color=TEXT, stroke_width=2.8, fill_color="#23302A", fill_opacity=0.95).move_to([0.0, 2.0, 0])
        seed_dot = Ellipse(width=0.22, height=0.32, stroke_color=WANTED, stroke_width=2.2, fill_color=WANTED, fill_opacity=0.65).move_to(pkt.get_center() + LEFT * 0.16)
        dna_frag = Line(pkt.get_center() + RIGHT * 0.14 + DOWN * 0.2, pkt.get_center() + RIGHT * 0.14 + UP * 0.2, color=GOLD, stroke_width=3.2)
        plant = VGroup(pkt, seed_dot, dna_frag)
        lbl3 = T("plant scientist", size=24, color=TEXT).next_to(plant, RIGHT, buff=0.22)
        self.play(FadeIn(plant, scale=0.6), FadeIn(lbl3), run_time=0.65)

        self.wait(0.7)
        self.play(FadeOut(vial), FadeOut(lbl1), FadeOut(gen), FadeOut(lbl2), FadeOut(plant), FadeOut(lbl3), run_time=0.65)
        self.finish()


class S07ColLibrary(SpokenScene):
    def construct(self):
        # Hop from High school (1) to College (2) on "these cloned pieces"
        badge = level_badge(1)
        tag = scope_tag("schematic")
        dish = make_dish(ORIGIN + DOWN * 0.25, radius=2.15, label="library")
        cols = make_colonies(dish.center_pt, dish.radius, neutral=True)
        ang = 2.35
        d_mark = Triangle(color=GOLD, fill_color=GOLD, fill_opacity=0.9, stroke_width=1.5).scale(0.15)
        d_mark.rotate(ang + np.pi / 2).move_to(dish.center_pt + np.array([dish.radius * 0.98 * np.cos(ang), dish.radius * 0.98 * np.sin(ang), 0]))
        self.add(badge, tag, dish, d_mark, cols)

        self.at("these cloned pieces")
        hop_badge(self, badge, 2, run_time=0.6)

        # Transfer colonies onto filter in exact same relative positions
        self.at("copy the groups")
        dish_left_c = LEFT * 3.1 + DOWN * 0.35
        filt_right_c = RIGHT * 3.1 + DOWN * 0.35
        r_side = 1.85

        dish_l = make_dish(dish_left_c, radius=r_side, label="original dish (library)")
        d_mark_l = Triangle(color=GOLD, fill_color=GOLD, fill_opacity=0.9, stroke_width=1.5).scale(0.14)
        d_mark_l.rotate(ang + np.pi / 2).move_to(dish_left_c + np.array([r_side * 0.98 * np.cos(ang), r_side * 0.98 * np.sin(ang), 0]))
        cols_l = make_colonies(dish_left_c, r_side, neutral=True)

        filt = make_filter(filt_right_c, radius=r_side, notch=True)
        filt_lbl = T("filter copy", size=28, color=TEXT).next_to(filt.disc, DOWN, buff=0.22)
        filt_cols = make_colonies(filt_right_c, r_side, neutral=True)
        self.play(
            ReplacementTransform(dish, dish_l),
            ReplacementTransform(d_mark, d_mark_l),
            ReplacementTransform(cols, cols_l),
            FadeIn(filt, shift=UP * 0.25),
            FadeIn(filt_lbl),
            FadeIn(filt_cols, shift=UP * 0.25),
            run_time=1.35,
        )

        # Keep originals alive (gentle pulse on dish rim label)
        self.at("keeping the originals")
        self.play(dish_l.outer.animate.set_stroke(color=WANTED, width=5), rate_func=there_and_back, run_time=0.9)

        # Zoom on filter only: cells break open, DNA releases and fixes in place
        self.at("break open the copied")
        cell_zoom = make_bacterium(filt_right_c + UP * 0.15, width=3.1, height=1.35, stroke=TEXT, stroke_w=3.2)
        dna_pair = make_double_ribbon(filt_right_c[0] - 1.15, filt_right_c[0] + 1.15, filt_right_c[1] + 0.15,
                                      gap=0.22, color=WANTED, stroke_w=4.4)
        self.play(FadeOut(filt_cols), FadeIn(cell_zoom), FadeIn(dna_pair), run_time=0.75)
        self.play(
            cell_zoom.animate.scale(1.18).set_stroke(opacity=0.25).set_fill(opacity=0.05),
            run_time=0.85,
        )

        # Fix DNA spot and separate strands for pairing
        self.at("fix each dna spot")
        top_s = Line([filt_right_c[0] - 1.25, filt_right_c[1] + 0.55, 0], [filt_right_c[0] + 1.25, filt_right_c[1] + 0.55, 0],
                     color=WANTED, stroke_width=4.8)
        bot_s = Line([filt_right_c[0] - 1.25, filt_right_c[1] - 0.25, 0], [filt_right_c[0] + 1.25, filt_right_c[1] - 0.25, 0],
                     color=WANTED, stroke_width=4.8)
        self.at("separate strands")
        self.play(FadeOut(cell_zoom), ReplacementTransform(dna_pair, VGroup(top_s, bot_s)), run_time=0.9)

        # Pull back to filter with registration mark visible
        filt_spots = make_colonies(filt_right_c, r_side, neutral=True)
        self.play(FadeOut(top_s), FadeOut(bot_s), FadeIn(filt_spots), run_time=0.65)
        self.finish()


class S08ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        dish_c = LEFT * 3.1 + DOWN * 0.35
        filt_c = RIGHT * 3.1 + DOWN * 0.35
        r_side = 1.85
        ang = 2.35

        dish = make_dish(dish_c, radius=r_side, label="original dish")
        d_mark = Triangle(color=GOLD, fill_color=GOLD, fill_opacity=0.9, stroke_width=1.5).scale(0.14)
        d_mark.rotate(ang + np.pi / 2).move_to(dish_c + np.array([r_side * 0.98 * np.cos(ang), r_side * 0.98 * np.sin(ang), 0]))
        d_cols = make_colonies(dish_c, r_side, neutral=True)

        filt = make_filter(filt_c, radius=r_side, notch=True)
        filt_lbl = T("filter", size=28, color=TEXT).next_to(filt.disc, DOWN, buff=0.22)
        f_cols = make_colonies(filt_c, r_side, neutral=True)

        # Label A and B before any probe appears
        dish_ab_marks = VGroup()
        filt_ab_marks = VGroup()
        for i, nm in ((IDX_A, "A"), (IDX_B, "B")):
            dx, dy, _ = COLONY_LAYOUT[i]
            dp = dish_c + np.array([dx * r_side, dy * r_side, 0])
            fp = filt_c + np.array([dx * r_side, dy * r_side, 0])
            dr = Circle(radius=r_side * 0.17, stroke_color=TEXT, stroke_width=2.6).move_to(dp)
            fr = Circle(radius=r_side * 0.17, stroke_color=TEXT, stroke_width=2.6).move_to(fp)
            dt = T(nm, size=24, color=TEXT, weight=BOLD).next_to(dr, UP if nm == "A" else RIGHT, buff=0.10)
            ft = T(nm, size=24, color=TEXT, weight=BOLD).next_to(fr, UP if nm == "A" else RIGHT, buff=0.10)
            dish_ab_marks.add(dr, dt)
            filt_ab_marks.add(fr, ft)

        self.add(badge, tag, dish, d_mark, d_cols, filt, filt_lbl, f_cols, dish_ab_marks, filt_ab_marks)

        # Close-up of labeled probe pairing with immobilized single strand at B's position
        self.at("a probe is")
        b_pos = filt_c + np.array([COLONY_LAYOUT[IDX_B][0] * r_side, COLONY_LAYOUT[IDX_B][1] * r_side, 0])
        b_strand_c = np.array([b_pos[0] - 0.08, b_pos[1], 0])
        b_strand = Line(b_strand_c + LEFT * 0.72, b_strand_c + RIGHT * 0.72,
                        color=WANTED, stroke_width=5.2)
        b_lbl = T("strand at B", size=22, color=WANTED).next_to(b_strand, DOWN, buff=0.16)
        probe_main = make_probe(b_strand_c + UP * 0.56, length=1.22, color=PROBE, with_tag=True)
        # Keep free probes well away from the upper-left registration triangle and the A marker
        probe_free1 = make_probe(filt_c + np.array([0.42, 0.96, 0]), length=0.82, color=PROBE, with_tag=True)
        probe_free2 = make_probe(filt_c + np.array([0.28, -1.16, 0]), length=0.82, color=PROBE, with_tag=True)
        p_lbl = T("labeled probe + tag", size=24, color=PROBE, weight=BOLD).move_to(filt_c + UP * 2.28)
        self.play(
            FadeOut(f_cols), FadeOut(filt_ab_marks), FadeIn(b_strand), FadeIn(b_lbl),
            FadeIn(probe_main), FadeIn(probe_free1), FadeIn(probe_free2), FadeIn(p_lbl),
            run_time=0.85,
        )
        # probes drift gently across the right side of the filter (never touching notch or A)
        self.play(
            probe_free1.animate.shift(RIGHT * 0.22 + UP * 0.05),
            probe_free2.animate.shift(RIGHT * 0.20 + DOWN * 0.04),
            probe_main.animate.shift(DOWN * 0.22),
            run_time=2.4,
            rate_func=linear,
        )

        self.at("pairs with the wanted")
        self.play(probe_main.animate.move_to(b_strand_c + UP * 0.19), run_time=1.0)
        self.play(
            probe_free1.animate.shift(LEFT * 0.16 + UP * 0.04),
            probe_free2.animate.shift(LEFT * 0.16 + DOWN * 0.04),
            run_time=1.2,
            rate_func=linear,
        )

        # Wash away unbound probes
        self.at("wash away")
        self.play(
            probe_free1.animate.shift(RIGHT * 2.8).set_opacity(0),
            probe_free2.animate.shift(RIGHT * 2.8).set_opacity(0),
            run_time=1.35,
        )

        # Lay X-ray film over filter and darken ONLY at B's position
        self.at("x -ray film")
        self.play(FadeOut(b_strand), FadeOut(b_lbl), FadeOut(probe_main), FadeOut(p_lbl), FadeOut(filt_lbl), run_time=0.35)
        film = make_film_panel(filt_c, radius=r_side, show_spot_at=None, notch=True)
        film_lbl = T("X-ray film", size=28, color=TEXT).next_to(film.panel, DOWN, buff=0.18)
        self.play(FadeIn(film, shift=DOWN * 0.25), FadeIn(film_lbl), run_time=0.75)

        spot_b = Circle(radius=r_side * 0.13, stroke_color=FILM_DARK, stroke_width=1.5,
                        fill_color=FILM_DARK, fill_opacity=0.94).move_to(
            filt_c + np.array([COLONY_LAYOUT[IDX_B][0] * r_side, COLONY_LAYOUT[IDX_B][1] * r_side, 0])
        )
        # Re-add A and B labels on top of film (matching s09_col_predict)
        f_ab_dark = VGroup()
        for i, nm in ((IDX_A, "A"), (IDX_B, "B")):
            dx, dy, _ = COLONY_LAYOUT[i]
            fp = filt_c + np.array([dx * r_side, dy * r_side, 0])
            fr = Circle(radius=r_side * 0.17, stroke_color=TEXT, stroke_width=2.6).move_to(fp)
            ft = T(nm, size=24, color=FILM_DARK, weight=BOLD).next_to(fr, UP if nm == "A" else RIGHT, buff=0.12)
            f_ab_dark.add(fr, ft)
        self.play(FadeIn(spot_b, scale=0.4), FadeIn(f_ab_dark), run_time=1.3)
        self.play(spot_b.animate.set_fill(opacity=0.98), run_time=1.2)
        self.finish()


class S09ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        world = make_reg_dish_and_film()
        q = question_card("Groups A and B both grew, but only B leaves a dark spot. Which group would you keep?",
                          max_w=10.6, size=28)
        self.add(badge, world)
        self.at("which group")
        self.play(FadeIn(q.question, shift=UP * 0.12), run_time=0.55)
        self.finish()


class S10Pause(PredictPause):
    QUESTION = "Groups A and B both grew, but only B leaves a dark spot. Which group would you keep?"
    CARD = {"max_w": 10.6, "size": 28}
    SECONDS = 4.5

    def backdrop(self):
        return make_reg_dish_and_film()


class S11ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        world = make_reg_dish_and_film()
        dish_c, film_c, r_side = world.dish.center_pt, world.film.center_pt, world.dish.radius
        pos_a_d = dish_c + np.array([COLONY_LAYOUT[IDX_A][0] * r_side, COLONY_LAYOUT[IDX_A][1] * r_side, 0])
        pos_b_d = dish_c + np.array([COLONY_LAYOUT[IDX_B][0] * r_side, COLONY_LAYOUT[IDX_B][1] * r_side, 0])
        pos_b_f = film_c + np.array([COLONY_LAYOUT[IDX_B][0] * r_side, COLONY_LAYOUT[IDX_B][1] * r_side, 0])
        self.add(badge, tag, world)

        ans = T("Group B", size=34, color=GOLD, weight=BOLD).move_to([0.0, 2.35, 0])
        self.play(FadeIn(ans, scale=0.8), run_time=0.45)

        # Pulse both A and B together on "both survived"
        self.at("both survived")
        pa = Circle(radius=r_side * 0.21, stroke_color=TEXT, stroke_width=4.0).move_to(pos_a_d)
        pb = Circle(radius=r_side * 0.21, stroke_color=TEXT, stroke_width=4.0).move_to(pos_b_d)
        pa.layout_ok = True
        pb.layout_ok = True
        self.play(Create(pa), Create(pb), run_time=0.45)
        self.play(FadeOut(pa), FadeOut(pb), run_time=0.35)

        # Pulse dark spot on film and draw thin alignment guide to B on original dish
        self.at("bound the probe")
        pbf = Circle(radius=r_side * 0.21, stroke_color=GOLD, stroke_width=4.5).move_to(pos_b_f)
        pbf.layout_ok = True
        guide = DashedLine(pos_b_f + LEFT * 0.28, pos_b_d + RIGHT * 0.28, color=GOLD, stroke_width=3.2)
        guide.layout_ok = True
        self.play(Create(pbf), Create(guide), run_time=0.85)

        # Recover living bacteria from B into fresh dish and zoom into dashed 'possible match' ring
        self.at("grow living bacteria")
        fresh_dish = make_dish(LEFT * 2.5 + DOWN * 0.25, radius=1.75, label="fresh dish")
        sample_dot = Circle(radius=0.14, stroke_color=TEXT, stroke_width=2.0, fill_color="#C8D0DC", fill_opacity=0.9).move_to(pos_b_d)
        self.remove(world, pbf, guide)
        self.play(
            FadeIn(fresh_dish), FadeIn(sample_dot),
            sample_dot.animate.move_to(fresh_dish.center_pt),
            run_time=0.95,
        )
        # divide into living colonies
        new_cols = VGroup(*[
            Circle(radius=0.18, stroke_color=TEXT, stroke_width=2.0, fill_color="#C8D0DC", fill_opacity=0.85)
            .move_to(fresh_dish.center_pt + np.array([dx, dy, 0]))
            for dx, dy in [(-0.5, 0.45), (0.45, 0.35), (-0.4, -0.45), (0.42, -0.38)]
        ])
        self.play(ReplacementTransform(sample_dot, new_cols), run_time=0.9)

        # Enlarged view: BLUE ring with dashed unfilled insert labeled 'possible match'
        self.at("recover the possible match")
        pm_ring = make_plasmid_ring([2.95, -0.15, 0], radius=1.25, insert_color=SAMPLE, insert_dashed=True,
                                    show_ori=True, show_res=True, stroke_w=4.6)
        pm_lbl = T("possible match", size=28, color=GOLD, weight=BOLD).next_to(pm_ring, UP, buff=0.25)
        self.play(Create(pm_ring), FadeIn(pm_lbl), run_time=0.95)
        self.finish()


class S12GradMatches(SpokenScene):
    def construct(self):
        # Hop from College (2) to Graduate (3) on "differences in related"
        badge = level_badge(2)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Two fresh schematic filter/film runs side by side with a wide center gap for 'failed run'
        r = 1.24
        l_c = LEFT * 2.85 + UP * 0.42
        r_c = RIGHT * 3.15 + UP * 0.42

        f_strict = make_filter(l_c, radius=r, notch=True, fill_color=FILM_BG, rim_color="#9AA5B8")
        lbl_strict = T("strict wash", size=28, color=TEXT, weight=BOLD).next_to(f_strict.disc, UP, buff=0.2)
        f_gentle = make_filter(r_c, radius=r, notch=True, fill_color=FILM_BG, rim_color="#9AA5B8")
        lbl_gentle = T("gentler wash", size=28, color=TEXT, weight=BOLD).next_to(f_gentle.disc, UP, buff=0.2)

        # Spots on light-gray film: known match (top-left), unrelated DNA (bottom-left, blank outline), related gene (right)
        def add_control_spots(center):
            km = Circle(radius=0.15, stroke_color=FILM_DARK, stroke_width=2.2, fill_color=WANTED, fill_opacity=0.35).move_to(center + np.array([-0.45, 0.40, 0]))
            un = Circle(radius=0.15, stroke_color=FILM_DARK, stroke_width=1.8, fill_opacity=0.0).move_to(center + np.array([-0.45, -0.44, 0]))
            rel = Circle(radius=0.15, stroke_color=FILM_DARK, stroke_width=2.2, fill_color=SAMPLE, fill_opacity=0.35).move_to(center + np.array([0.50, 0.0, 0]))
            return VGroup(km, un, rel)

        s_spots = add_control_spots(l_c)
        g_spots = add_control_spots(r_c)
        # Place control labels cleanly outside left edge of left filter with short tick lines
        km_lbl = T("known match", size=22, color=WANTED).next_to(f_strict.disc, LEFT, buff=0.22).shift(UP * 0.40)
        un_lbl = T("unrelated DNA", size=22, color=SAMPLE).next_to(f_strict.disc, LEFT, buff=0.22).shift(DOWN * 0.44)
        if km_lbl.get_left()[0] < -6.30:
            km_lbl.shift(RIGHT * (-6.30 - km_lbl.get_left()[0]))
        if un_lbl.get_left()[0] < -6.30:
            un_lbl.shift(RIGHT * (-6.30 - un_lbl.get_left()[0]))
        km_line = Line(km_lbl.get_right() + RIGHT * 0.04, s_spots[0].get_left() + LEFT * 0.04, color=WANTED, stroke_width=2.0)
        un_line = Line(un_lbl.get_right() + RIGHT * 0.04, s_spots[1].get_left() + LEFT * 0.04, color=SAMPLE, stroke_width=2.0)
        km_line.layout_ok = True
        un_line.layout_ok = True

        self.add(f_strict, lbl_strict, s_spots, f_gentle, lbl_gentle, g_spots, km_lbl, un_lbl, km_line, un_line)

        self.at("differences in related")
        hop_badge(self, badge, 3, run_time=0.6)

        # Close-up strip below showing GOLD probe over full match vs imperfect related match
        y_strip = -2.25
        full_dna = Line([-5.2, y_strip - 0.16, 0], [-1.3, y_strip - 0.16, 0], color=WANTED, stroke_width=4.5)
        full_prb = make_probe([-3.25, y_strip + 0.16, 0], length=3.2, color=PROBE, with_tag=False)
        full_txt = T("full match", size=22, color=WANTED).next_to(full_dna, DOWN, buff=0.1)

        rel_dna = Line([1.3, y_strip - 0.16, 0], [5.2, y_strip - 0.16, 0], color=SAMPLE, stroke_width=4.5)
        rel_prb = make_probe([3.25, y_strip + 0.16, 0], length=3.2, color=PROBE, with_tag=False)
        # mismatch ticks
        mm = VGroup(*[Line([xx, y_strip - 0.08, 0], [xx, y_strip + 0.12, 0], color=FAIL_RED, stroke_width=3.2) for xx in (2.55, 3.35, 4.05)])
        rel_txt = T("imperfect match", size=22, color=SAMPLE).next_to(rel_dna, DOWN, buff=0.1)
        wash_tag = T("", size=22, color=PLASMID)
        self.play(FadeIn(full_dna), FadeIn(full_prb), FadeIn(full_txt),
                  FadeIn(rel_dna), FadeIn(rel_prb), FadeIn(mm), FadeIn(rel_txt), run_time=0.95)

        # Strict wash: wash sweeps BOTH strict filter and imperfect-match closeup, knocking off the weak probe
        self.at("strict washes")
        wash_s = Line(l_c + np.array([-1.05, 0.85, 0]), l_c + np.array([-1.05, -0.85, 0]), color=PLASMID, stroke_width=3.5).set_opacity(0.65)
        wash_s_bot = Line([1.3, y_strip + 0.42, 0], [1.3, y_strip - 0.28, 0], color=PLASMID, stroke_width=3.5).set_opacity(0.65)
        wash_s.layout_ok = True
        wash_s_bot.layout_ok = True
        strict_tag = T("strict wash knocks off", size=22, color=PLASMID, weight=BOLD).move_to([3.25, y_strip + 0.88, 0])
        self.play(
            FadeIn(wash_s), wash_s.animate.shift(RIGHT * 2.1),
            FadeIn(wash_s_bot), wash_s_bot.animate.shift(RIGHT * 3.9),
            FadeIn(strict_tag),
            rel_prb.animate.shift(UP * 0.45).set_opacity(0.22),
            run_time=1.35,
        )
        strict_blank = Circle(radius=0.16, stroke_color=FILM_DARK, stroke_width=2.0, fill_opacity=0).move_to(s_spots[2].get_center())
        self.play(FadeOut(wash_s), FadeOut(wash_s_bot), s_spots[2].animate.set_fill(opacity=0.0), FadeIn(strict_blank), run_time=0.65)

        # Gentler wash: imperfect match stays paired and darkens spot on right film
        self.at("gentler washes")
        wash_g = Line(r_c + np.array([-1.05, 0.85, 0]), r_c + np.array([-1.05, -0.85, 0]), color=PLASMID, stroke_width=2.5).set_opacity(0.5)
        wash_g.layout_ok = True
        gentle_tag = T("gentler wash keeps it", size=22, color=GOLD, weight=BOLD).move_to([3.25, y_strip + 0.88, 0])
        self.play(
            FadeIn(wash_g), wash_g.animate.shift(RIGHT * 2.1),
            ReplacementTransform(strict_tag, gentle_tag),
            rel_prb.animate.shift(DOWN * 0.45).set_opacity(1.0),
            run_time=1.35,
        )
        gentle_dark = Circle(radius=0.17, stroke_color=FILM_DARK, stroke_width=2.0, fill_color=FILM_DARK, fill_opacity=0.95).move_to(g_spots[2].get_center())
        gentle_km = Circle(radius=0.17, stroke_color=FILM_DARK, stroke_width=2.0, fill_color=FILM_DARK, fill_opacity=0.95).move_to(g_spots[0].get_center())
        self.play(FadeOut(wash_g), FadeIn(gentle_dark), FadeIn(gentle_km), run_time=0.8)

        # Known match control & separately labeled 'failed run' film outlined in red (cleanly centered in gap)
        self.at("known matching")
        km_dark_l = Circle(radius=0.17, stroke_color=FILM_DARK, stroke_width=2.0, fill_color=FILM_DARK, fill_opacity=0.95).move_to(s_spots[0].get_center())
        self.play(FadeIn(km_dark_l), run_time=0.55)

        self.at("a blank means")
        fail_box = RoundedRectangle(corner_radius=0.14, width=2.62, height=1.12,
                                    stroke_color=FAIL_RED, stroke_width=4.2, fill_color=FILM_BG, fill_opacity=0.98).move_to([0.15, 0.42, 0])
        fail_blank = Circle(radius=0.17, stroke_color=FILM_DARK, stroke_width=2.2, fill_opacity=0).move_to([-0.63, 0.42, 0])
        fail_lbl = T("failed run", size=24, color=FILM_DARK, weight=BOLD).move_to([0.43, 0.42, 0])
        self.play(FadeIn(fail_box), FadeIn(fail_blank), FadeIn(fail_lbl), run_time=0.8)
        self.finish()


class S13GradConfirm(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Part 1: unrelated DNA control spot & unwanted signal failure example
        f_ok = make_film_panel(LEFT * 3.1 + UP * 0.2, radius=1.55, show_spot_at=[(-0.36, 0.3)], notch=True)
        lbl_ok = T("expected (blank)", size=24, color=TEXT).next_to(f_ok.panel, DOWN, buff=0.18)
        un_ok = Circle(radius=0.18, stroke_color=FILM_DARK, stroke_width=2.0, fill_opacity=0).move_to(f_ok.center_pt + np.array([-0.55, -0.45, 0]))
        un_lbl = T("unrelated DNA", size=22, color=FILM_DARK).next_to(un_ok, DOWN, buff=0.12).shift(RIGHT * 0.48)

        f_bad = make_film_panel(RIGHT * 3.1 + UP * 0.2, radius=1.55, show_spot_at=[(-0.36, 0.3), (-0.36, -0.32)], notch=True)
        f_bad.panel.set_stroke(color=FAIL_RED, width=4.2)
        lbl_bad = T("unwanted signal", size=24, color=FAIL_RED, weight=BOLD).next_to(f_bad.panel, DOWN, buff=0.18)
        self.add(f_ok, lbl_ok, un_ok, un_lbl)

        self.at("a dark spot warns")
        self.play(FadeIn(f_bad, scale=0.85), FadeIn(lbl_bad), run_time=0.8)

        # Part 2: return to candidate ring from B and scan sequence across both joins
        self.at("read the clone's full")
        self.play(FadeOut(f_ok), FadeOut(lbl_ok), FadeOut(un_ok), FadeOut(un_lbl), FadeOut(f_bad), FadeOut(lbl_bad), run_time=0.45)

        # Enlarged linear view of fragment + both plasmid joins
        y_seq = 0.65
        left_p = Line([-5.2, y_seq, 0], [-3.4, y_seq, 0], color=PLASMID, stroke_width=7)
        right_p = Line([3.4, y_seq, 0], [5.2, y_seq, 0], color=PLASMID, stroke_width=7)
        ins_dash = DashedLine([-3.4, y_seq, 0], [3.4, y_seq, 0], color=SAMPLE, stroke_width=6.5)
        j1 = Line([-3.4, y_seq - 0.32, 0], [-3.4, y_seq + 0.32, 0], color=LIGASE, stroke_width=4.0)
        j2 = Line([3.4, y_seq - 0.32, 0], [3.4, y_seq + 0.32, 0], color=LIGASE, stroke_width=4.0)
        j1_lbl = T("join", size=22, color=LIGASE).next_to(j1, UP, buff=0.12)
        j2_lbl = T("join", size=22, color=LIGASE).next_to(j2, UP, buff=0.12)

        self.play(Create(left_p), Create(right_p), Create(ins_dash), FadeIn(j1), FadeIn(j2), FadeIn(j1_lbl), FadeIn(j2_lbl), run_time=0.85)

        # Reading indicator moves across both joins and fragment, building abstract base marks
        self.at("compare it with known")
        xs = np.linspace(-3.9, 3.9, 14)
        read_marks = VGroup()
        ref_marks = VGroup()
        rng = np.random.default_rng(19)
        heights = rng.choice([0.16, 0.28, 0.38, 0.48], size=len(xs))
        for xx, h in zip(xs, heights):
            col = PLASMID if abs(xx) > 3.4 else (WANTED if abs(xx) < 2.1 else SAMPLE)
            rm = Line([xx, -0.35 - h / 2, 0], [xx, -0.35 + h / 2, 0], color=col, stroke_width=4.5)
            rf = Line([xx, -1.25 - h / 2, 0], [xx, -1.25 + h / 2, 0], color=col, stroke_width=4.5)
            read_marks.add(rm)
            ref_marks.add(rf)
        ref_lbl = T("known sequence", size=24, color=TEXT).move_to([0.0, -1.85, 0])
        cursor = Line([-4.1, y_seq - 0.38, 0], [-4.1, y_seq + 0.38, 0], color=GOLD, stroke_width=4.5)
        self.play(FadeIn(ref_marks), FadeIn(ref_lbl), FadeIn(cursor), run_time=0.45)
        self.play(
            cursor.animate.move_to([4.1, y_seq, 0]),
            LaggedStart(*[FadeIn(m) for m in read_marks], lag_ratio=0.08),
            run_time=1.3,
        )

        # All marks & both joins agree -> fill in TEAL gene + short GRAY flanks
        self.at("to confirm")
        fl_l = Line([-3.4, y_seq, 0], [-2.1, y_seq, 0], color=SAMPLE, stroke_width=7)
        gene_fill = Line([-2.1, y_seq, 0], [2.1, y_seq, 0], color=WANTED, stroke_width=8.5)
        fl_r = Line([2.1, y_seq, 0], [3.4, y_seq, 0], color=SAMPLE, stroke_width=7)
        self.play(FadeOut(cursor), ReplacementTransform(ins_dash, VGroup(fl_l, gene_fill, fl_r)), run_time=0.7)

        # Brief separate alternate outcome panel showing an explicit mismatch inside its own box
        alt_box = RoundedRectangle(corner_radius=0.12, width=4.65, height=1.10,
                                   stroke_color=FAIL_RED, stroke_width=2.8, fill_color=BACT_FILL, fill_opacity=0.96).move_to([3.65, -2.42, 0])
        alt_lbl = T("alternate: sequence differs", size=22, color=FAIL_RED, weight=BOLD).move_to([3.65, -2.09, 0])
        alt_xs = np.linspace(1.95, 5.35, 9)
        alt_bars = VGroup()
        for k, xx in enumerate(alt_xs):
            diff = (k in (3, 6))
            h1 = 0.16 if k % 2 == 0 else 0.12
            h2 = 0.22 if diff else h1
            c_top = FAIL_RED if diff else WANTED
            c_bot = SAMPLE if diff else WANTED
            alt_bars.add(Line([xx, -2.44 - h1 / 2, 0], [xx, -2.44 + h1 / 2, 0], color=c_top, stroke_width=3.8))
            alt_bars.add(Line([xx, -2.76 - h2 / 2, 0], [xx, -2.76 + h2 / 2, 0], color=c_bot, stroke_width=3.8))
            if diff:
                cx_m, cy_m, d = xx, -2.60, 0.06
                alt_bars.add(
                    Line([cx_m - d, cy_m - d, 0], [cx_m + d, cy_m + d, 0], color=FAIL_RED, stroke_width=2.8),
                    Line([cx_m - d, cy_m + d, 0], [cx_m + d, cy_m - d, 0], color=FAIL_RED, stroke_width=2.8),
                )
        self.play(FadeIn(alt_box), FadeIn(alt_lbl), FadeIn(alt_bars), run_time=0.55)
        self.finish()


class S14GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        ring = make_plasmid_ring(ORIGIN + DOWN * 0.1, radius=1.22, insert_color=WANTED, show_ori=True, show_res=True, stroke_w=4.6)
        self.add(badge, tag, ring)

        # 1. gene families
        self.at("gene family")
        fams = VGroup(*[
            Line([-4.95, 0.45 - i * 0.38, 0], [-3.25, 0.45 - i * 0.38, 0],
                 color=WANTED if i == 0 else SAMPLE, stroke_width=5.0)
            for i in range(3)
        ])
        lbl1 = T("gene families", size=24, color=TEXT).next_to(fams, DOWN, buff=0.25)
        self.play(FadeIn(fams, scale=0.65), FadeIn(lbl1), run_time=0.65)

        # 2. protein sequences
        self.at("protein sequences")
        strip = Line([3.15, 0.25, 0], [5.15, 0.25, 0], color=WANTED, stroke_width=4.8)
        beads = VGroup(*[
            Dot([3.35 + i * 0.38, -0.25, 0], radius=0.14, color=c)
            for i, c in enumerate([GOLD, PLASMID, WANTED, LIGASE, ENZYME])
        ])
        prot = VGroup(strip, beads)
        lbl2 = T("protein sequences", size=24, color=TEXT).next_to(prot, DOWN, buff=0.25)
        self.play(FadeIn(prot, scale=0.65), FadeIn(lbl2), run_time=0.65)

        # 3. reporters
        self.at("reporters")
        rep_cell = make_bacterium([0.0, 2.0, 0], width=1.6, height=0.72, stroke=WANTED, stroke_w=3.5)
        glow = Circle(radius=0.28, stroke_color=WANTED, stroke_width=2.0, fill_color=WANTED, fill_opacity=0.65).move_to(rep_cell.get_center())
        rep = VGroup(rep_cell, glow)
        lbl3 = T("reporters", size=24, color=TEXT).next_to(rep, RIGHT, buff=0.22)
        self.play(FadeIn(rep, scale=0.65), FadeIn(lbl3), run_time=0.65)

        self.wait(0.55)
        self.play(FadeOut(fams), FadeOut(lbl1), FadeOut(prot), FadeOut(lbl2), FadeOut(rep), FadeOut(lbl3), run_time=0.55)
        self.finish()


class S15Close(SpokenScene):
    def construct(self):
        # Expand corner badge into full HopLadder at frame left (here=3)
        badge = level_badge(3)
        tag = scope_tag("schematic")
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.55,
            y_bottom=-2.4,
            spacing=1.35,
            text_w=4.4,
            hex_h=0.62,
            level_size=22,
            title_size=24,
        )
        # Verified TEAL fragment in BLUE plasmid ring resolving into bacterial copies
        ring = make_plasmid_ring([2.9, 0.75, 0], radius=1.18, insert_color=WANTED, show_ori=True, show_res=True, stroke_w=4.6)
        copies = VGroup(*[
            VGroup(
                make_bacterium([1.5 + i * 1.45, -1.65, 0], width=1.22, height=0.56, stroke=TEXT),
                Circle(radius=0.14, color=WANTED, stroke_width=3.2).move_to([1.5 + i * 1.45, -1.65, 0]),
            )
            for i in range(3)
        ])

        self.add(badge, tag, ring)
        self.play(ReplacementTransform(badge, lad), run_time=0.75)

        # Rung cues from TASK.md:
        # rung 0 'Grade 7' title "Separate and copy DNA" on "gene"
        # rung 1 'High school' title "Join DNA, grow bacteria" on "isolates"
        # rung 2 'College' title "Find the matching DNA" on "piece"
        # rung 3 'Graduate' title "Check the exact sequence" on "dna"
        self.at("gene")
        r0 = lad.fill(0, "Separate and copy DNA")
        self.play(FadeIn(r0, shift=RIGHT * 0.12), FadeIn(copies[0], scale=0.6), run_time=0.4)

        self.at("isolates")
        r1 = lad.fill(1, "Join DNA, grow bacteria")
        self.play(FadeIn(r1, shift=RIGHT * 0.12), FadeIn(copies[1], scale=0.6), run_time=0.4)

        self.at("piece")
        r2 = lad.fill(2, "Find the matching DNA")
        self.play(FadeIn(r2, shift=RIGHT * 0.12), run_time=0.35)

        self.at("dna")
        r3 = lad.fill(3, "Check the exact sequence")
        self.play(FadeIn(r3, shift=RIGHT * 0.12), FadeIn(copies[2], scale=0.6), run_time=0.45)

        self.finish()


class S16End(EndCard):
    LINE = "Gene cloning isolates a piece of DNA and makes copies to study."
