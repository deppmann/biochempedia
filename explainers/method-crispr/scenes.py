# =============================================================================
# CRISPR-Cas9 Gene Knockout — method-crispr-ladder
#
# COLOUR MAP (one colour per concept, kept across the whole film):
#   BG       #0f1117  Dark background
#   TEXT     #E8EAF0  Primary labels, cell boundaries, ladder rails/rungs
#   SUGAR    #4B9EFF  Blue — sugar dots and cumulative sugar-uptake bars
#   DNA      #2CC9B8  Teal — chosen gene, duplex DNA, coding DNA, target strip
#   PROTEIN  #83C167  Green — target protein symbol and target blot band
#   CAS9     #D4A843  Gold — Cas9 protein, scissors analogy, active ladder rung
#   GUIDE    #F59E42  Orange — guide RNA ribbon (both guide 1 and guide 2)
#   PAM      #B37CF5  Purple — adjacent DNA docking pattern (non-target 3' side)
#   SHIFT    #E85CA9  Magenta — shifted / changed triplet reading boxes
#   CAUTION  #FC6255  Red — caution badge, unintended edit, failed control
#   REF_BAND #8B93A1  Grey — housekeeping sample-check blot band (shape only)
#
# ONE WORLD CARRIED:
#   A schematic culture dish with living cells taking up blue sugar dots,
#   zooming into a single cell's teal gene, through editing, sequencing of two
#   copies, protein testing, and back out to a matched dish uptake comparison.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
#   s00_g7_hook      : Sugar dots move across cell membranes (seeded paths); zoom
#                      into one cell and connect its teal gene to sugar via "?".
#   s02_g7_scissors  : Gold scissors snip a paper strip ("analogy"), morphs to a
#                      two-strand DNA break, ends rejoin with 1-bp loss, green
#                      protein fades out only inside the "Possible knockout" branch.
#   s03_hs_guide     : Hex hops G7->HS; orange guide pairs with single-strand
#                      target reference, reference clears, Cas9 holds guide and
#                      delivers across dish cell boundary along delivery arrow.
#   s04_hs_cut_repair: Cas9 docks at purple pattern, strands open, guide pairs
#                      antiparallel, cut ticks mark both strands ~3 bp upstream,
#                      Cas9 exits, broken ends separate then rejoin to 1-bp loss.
#   s05_hs_careers   : Repaired gene shrinks left; 3 object cards (plate, seed
#                      packet, tube rack) with teal edited strips pop in & clear.
#   s06_col_copies   : Hex hops HS->Col; 2 founder cells each with 2 notched teal
#                      duplexes divide into daughter cells inheriting both copies,
#                      then transform into Group A / Group B sequence row headers.
#   s07_col_frame    : Coding DNA copy slides to "read in 3s" bracket; C tile
#                      lifts from GAC, downstream tiles slide left and regroup
#                      with magenta changed boxes; green protein shows "function?".
#   s08_col_predict  : Reference row stays top; Group A (-3, -1) and B (-1, -1)
#                      rows align below with dashes; missing positions pulse on cue.
#   s10_col_answer   : B outlined; 3-1=2 drives regrouping of B1 & B2 (magenta);
#                      3-3=0 drives closing A1 gap (teal aligned) and A2 (magenta).
#   s11_grad_protein : Hex hops Col->Grad; schematic gel builds Unedited green
#                      band, empty B spot with "?", equal grey sample-check bands;
#                      slides left beside separate failed-control examples.
#   s12_grad_function: Matched wells accumulate blue sugar into computed bars
#                      (B < Unedited); unintended-edit strip & 2nd guide checks;
#                      matching drop vs conditional "cause uncertain" comparison.
#   s13_grad_unlocked: Three object cards (knockout screens grid, embryo-vial
#                      rack, drug-vial target check) appear on clauses & clear.
#   s14_close        : Corner badge expands into full HopLadder at left while
#                      dish uptake bars finish updating at right; 4 rungs fill.
# =============================================================================

from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder
import numpy as np

# Concept palette
SUGAR = "#4B9EFF"
DNA = "#2CC9B8"
PROTEIN = "#83C167"
CAS9 = "#D4A843"
GUIDE = "#F59E42"
PAM = "#B37CF5"
SHIFT = "#E85CA9"
CAUTION = "#FC6255"
REF_BAND = "#8B93A1"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ shared helpers
def schematic_tag(text="schematic", size=22):
    """High-contrast bottom-right scope tag (never grey)."""
    t = T(text, size=size, color=TEXT)
    return t.move_to([6.55 - t.width / 2, -3.45 + t.height / 2, 0])


def keep_clear_box():
    """Level badge occupies x -6.3..-3.6, y 1.7..3.5; top-right reserved for Hex mark."""
    return None


def level_badge(level_index=0):
    """Mini hop ladder inside x -6.3..-3.6, y 1.7..3.5 with level name in GOLD bold 32."""
    x = -5.78
    y_bot = 1.98
    spacing = 0.42
    half = 0.24
    top = y_bot + 3 * spacing
    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, top + 0.20, 0],
             color=TEXT, stroke_width=3)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=4)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([x - half * 0.85, y_bot + level_index * spacing, 0],
                [x + half * 0.85, y_bot + level_index * spacing, 0],
                color=CAS9, stroke_width=5)
    gold.set_cap_style(CapStyleType.ROUND)
    hx = hex_mascot(0.46)
    hx.move_to([x, y_bot + level_index * spacing + hx.height / 2 + 0.03, 0])
    gold.layout_ok = True
    hx.layout_ok = True
    name = T(LEVEL_NAMES[level_index], size=32, color=CAS9, weight=BOLD)
    name.move_to([x + half + 0.22, y_bot + 1.5 * spacing, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold, hx, name)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.name = name
    g.x = x
    g.y_bot = y_bot
    g.spacing = spacing
    g.half = half
    return g


def hop_badge(scene, badge, from_idx, to_idx, run_time=0.6):
    """Animate Hex hopping up one rung, moving the gold rung, swapping the label."""
    y_to = badge.y_bot + to_idx * badge.spacing
    new_name = T(LEVEL_NAMES[to_idx], size=32, color=CAS9, weight=BOLD)
    new_name.move_to([badge.x + badge.half + 0.22,
                      badge.y_bot + 1.5 * badge.spacing, 0], aligned_edge=LEFT)
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(
            [badge.x, y_to + badge.hex.height / 2 + 0.03, 0]
        ),
        badge.gold.animate.move_to([badge.x, y_to, 0]),
        FadeOut(badge.name, run_time=run_time * 0.4),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.play(
        badge.hex.animate.shift(DOWN * 0.04),
        rate_func=there_and_back,
        run_time=0.18,
    )
    scene.play(FadeIn(new_name), run_time=0.20)
    badge.name = new_name


def make_dish(center=ORIGIN, radius=2.3, cell_r=0.46, n_cells=4, seed=7):
    """Schematic circular culture dish with simple cell circles and a subtle teal gene inside each."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    rim = Circle(radius=radius, color=TEXT, stroke_width=4,
                 fill_color="#161b26", fill_opacity=0.95).move_to(c)
    inner_rim = Circle(radius=radius * 0.94, color=TEXT, stroke_width=1.5).move_to(c)
    inner_rim.set_opacity(0.35)
    angles = np.linspace(0.35, 0.35 + TAU, n_cells, endpoint=False)
    cells = VGroup()
    genes = VGroup()
    for a in angles:
        dist = radius * 0.47
        cp = c + dist * np.array([np.cos(a), np.sin(a), 0])
        cell = Circle(radius=cell_r, color=TEXT, stroke_width=3,
                      fill_color="#1f2838", fill_opacity=0.9).move_to(cp)
        gene = Line(cp + LEFT * (cell_r * 0.38), cp + RIGHT * (cell_r * 0.38),
                    color=DNA, stroke_width=6)
        gene.set_cap_style(CapStyleType.ROUND)
        cells.add(cell)
        genes.add(gene)
    g = VGroup(rim, inner_rim, cells, genes)
    g.rim = rim
    g.cells = cells
    g.genes = genes
    g.center_pt = c
    g.radius = radius
    g.cell_r = cell_r
    g.rng = rng
    return g


def make_sugar_stream(dish, n_dots=16, speed=0.85, seed=11, entering_rate=1.0):
    """Create blue sugar dots that move continuously from the dish liquid into cells."""
    rng = np.random.default_rng(seed)
    dots = VGroup()
    cell_centers = [np.array(cell.get_center(), dtype=float) for cell in dish.cells]
    meta = []
    for i in range(n_dots):
        d = Dot(radius=0.095, color=SUGAR)
        ci = i % len(cell_centers)
        ang = rng.uniform(0, TAU)
        start = dish.center_pt + (dish.radius * rng.uniform(0.70, 0.87)) * np.array(
            [np.cos(ang), np.sin(ang), 0]
        )
        t0 = rng.uniform(0.0, 1.0)
        d.move_to(start)
        dots.add(d)
        meta.append([ci, start, t0, rng.uniform(0.65, 1.15) * speed * entering_rate])

    def update_dots(mob, dt):
        for idx, d in enumerate(mob):
            ci, start, t, spd = meta[idx]
            t += dt * spd * 0.55
            if t >= 1.0:
                t -= 1.0
                ang = rng.uniform(0, TAU)
                start = dish.center_pt + (dish.radius * rng.uniform(0.68, 0.87)) * np.array(
                    [np.cos(ang), np.sin(ang), 0]
                )
                meta[idx][1] = start
            meta[idx][2] = t
            target = cell_centers[ci]
            d.move_to((1.0 - t) * start + t * target)
            if t > 0.82:
                d.set_opacity(max(0.0, (1.0 - t) / 0.18))
            else:
                d.set_opacity(1.0)

    dots.add_updater(update_dots)
    dots.layout_ok = True
    return dots


def make_duplex(center=ORIGIN, length=6.0, gap=0.38, color=DNA, stroke=7, notch=None,
                continuation=True):
    """Schematic double-stranded DNA rail (no molecular structure)."""
    c = np.array(center, dtype=float)
    half = length / 2.0
    top_l = c + np.array([-half, gap / 2, 0])
    top_r = c + np.array([half, gap / 2, 0])
    bot_l = c + np.array([-half, -gap / 2, 0])
    bot_r = c + np.array([half, -gap / 2, 0])
    top_line = Line(top_l, top_r, color=color, stroke_width=stroke)
    bot_line = Line(bot_l, bot_r, color=color, stroke_width=stroke)
    rungs = VGroup()
    n_rungs = max(5, int(length * 2.2))
    xs = np.linspace(-half + 0.25, half - 0.25, n_rungs)
    for x in xs:
        if notch is not None and abs(x) < notch:
            continue
        rungs.add(Line(c + [x, -gap / 2, 0], c + [x, gap / 2, 0],
                       color=color, stroke_width=2.5).set_opacity(0.65))
    g = VGroup(rungs, top_line, bot_line)
    if continuation:
        l_dots = M("...", size=28, color=color).next_to(c + LEFT * half, LEFT, buff=0.14)
        r_dots = M("...", size=28, color=color).next_to(c + RIGHT * half, RIGHT, buff=0.14)
        g.add(l_dots, r_dots)
    g.top_line = top_line
    g.bot_line = bot_line
    g.rungs = rungs
    g.center_pt = c
    g.length = length
    g.gap = gap
    return g


def make_protein_symbol(center=ORIGIN, scale=1.0, color=PROTEIN, altered=False):
    """Simple schematic folded-blob protein symbol (not a molecular structure)."""
    c = np.array(center, dtype=float)
    if not altered:
        blob = RoundedRectangle(corner_radius=0.35 * scale,
                                width=1.15 * scale, height=0.82 * scale,
                                color=color, stroke_width=4,
                                fill_color=color, fill_opacity=0.22).move_to(c)
        inner = Circle(radius=0.16 * scale, color=color, stroke_width=3,
                       fill_color=color, fill_opacity=0.45).move_to(c)
        g = VGroup(blob, inner)
    else:
        pts = [
            c + scale * np.array([-0.62, 0.20, 0]),
            c + scale * np.array([-0.10, 0.44, 0]),
            c + scale * np.array([0.55, 0.12, 0]),
            c + scale * np.array([0.28, -0.35, 0]),
            c + scale * np.array([-0.42, -0.28, 0]),
        ]
        blob = Polygon(*pts, color=color, stroke_width=4,
                       fill_color=color, fill_opacity=0.14)
        slash = Line(c + scale * np.array([-0.45, -0.32, 0]),
                     c + scale * np.array([0.45, 0.32, 0]),
                     color=CAUTION, stroke_width=4)
        g = VGroup(blob, slash)
    return g


def make_cas9_block(center=ORIGIN, width=2.4, height=1.25):
    """GOLD Cas9 protein block with a subtle notch holding the guide."""
    c = np.array(center, dtype=float)
    body = RoundedRectangle(corner_radius=0.38, width=width, height=height,
                            color=CAS9, stroke_width=4,
                            fill_color=CAS9, fill_opacity=0.20).move_to(c)
    lab = T("Cas9", size=28, color=CAS9, weight=BOLD).move_to(c + UP * 0.28)
    g = VGroup(body, lab)
    g.body = body
    g.lab = lab
    return g


def make_guide_ribbon(center=ORIGIN, width=2.2, color=GUIDE, ticks_up=False, ticks_down=False):
    """Solid ORANGE guide RNA ribbon with optional pairing ticks."""
    c = np.array(center, dtype=float)
    bar = RoundedRectangle(corner_radius=0.06, width=width, height=0.14,
                           color=color, stroke_width=2,
                           fill_color=color, fill_opacity=0.95).move_to(c)
    g = VGroup(bar)
    if ticks_up or ticks_down:
        direction = 1 if ticks_up else -1
        ticks = VGroup()
        for x in np.linspace(-width * 0.42, width * 0.42, 8):
            ticks.add(Line(c + [x, direction * 0.07, 0],
                           c + [x, direction * 0.26, 0],
                           color=color, stroke_width=2.5))
        g.add(ticks)
        g.ticks = ticks
    g.bar = bar
    return g


def make_scissors(center=ORIGIN, scale=1.0, angle_open=0.35):
    """Simple schematic GOLD pair of scissors (analogy icon)."""
    c = np.array(center, dtype=float)
    b1 = Line(c + scale * LEFT * 0.2, c + scale * RIGHT * 1.15,
              color=CAS9, stroke_width=7).rotate(angle_open, about_point=c)
    b2 = Line(c + scale * LEFT * 0.2, c + scale * RIGHT * 1.15,
              color=CAS9, stroke_width=7).rotate(-angle_open, about_point=c)
    h1 = Circle(radius=0.22 * scale, color=CAS9, stroke_width=5).move_to(
        c + scale * np.array([-0.45, 0.30, 0])
    )
    h2 = Circle(radius=0.22 * scale, color=CAS9, stroke_width=5).move_to(
        c + scale * np.array([-0.45, -0.30, 0])
    )
    pivot = Dot(c, radius=0.07 * scale, color=TEXT)
    g = VGroup(b1, b2, h1, h2, pivot)
    g.b1 = b1
    g.b2 = b2
    g.pivot = pivot
    return g


def make_codon_row(codons, center=ORIGIN, tile_w=0.60, tile_h=0.66, gap=0.05,
                   box_gap=0.18, colors=None, open_last=False, tile_color=DNA):
    """Large single-strand Coding DNA row with letter tiles grouped into triplet boxes."""
    colors = colors or [tile_color] * len(codons)
    groups = VGroup()
    x = 0.0
    for gi, codon in enumerate(codons):
        box_col = colors[gi]
        tiles = VGroup()
        for li, ch in enumerate(codon):
            rect = RoundedRectangle(corner_radius=0.06, width=tile_w, height=tile_h,
                                    color=DNA, stroke_width=2.5,
                                    fill_color=DNA, fill_opacity=0.14)
            txt = M(ch, size=32, color=TEXT)
            t = VGroup(rect, txt.move_to(rect))
            t.move_to([x + tile_w / 2, 0, 0])
            tiles.add(t)
            x += tile_w + gap
        x -= gap
        bw = tiles.width + 0.14
        bh = tile_h + 0.18
        bc = tiles.get_center()
        if open_last and gi == len(codons) - 1:
            p_tl = bc + np.array([-bw / 2, bh / 2, 0])
            p_bl = bc + np.array([-bw / 2, -bh / 2, 0])
            p_tr = bc + np.array([bw / 2 + 0.18, bh / 2, 0])
            p_br = bc + np.array([bw / 2 + 0.18, -bh / 2, 0])
            box = VGroup(
                Line(p_tr, p_tl, color=box_col, stroke_width=3.5),
                Line(p_tl, p_bl, color=box_col, stroke_width=3.5),
                Line(p_bl, p_br, color=box_col, stroke_width=3.5),
            )
            dots = M("...", size=26, color=box_col).move_to(bc + RIGHT * (bw / 2 + 0.36))
            box.add(dots)
        else:
            box = RoundedRectangle(corner_radius=0.09, width=bw, height=bh,
                                   color=box_col, stroke_width=3.5, fill_opacity=0.0)
            box.move_to(bc)
        grp = VGroup(box, tiles)
        grp.box = box
        grp.tiles = tiles
        groups.add(grp)
        x += box_gap
    groups.move_to(center)
    return groups


# =============================================================================
# S00: HOOK (DNA manual with gene paragraphs, magnifier stops on one gene + "?")
# =============================================================================
def make_manual_paragraph(label="gene", width=2.20, height=1.85, color=DNA, seed=7,
                          glow=False):
    """One schematic 'gene' paragraph inside the DNA manual: rows of small letter blocks."""
    rng = np.random.default_rng(seed)
    border_w = 5.5 if glow else 3.0
    fill_op = 0.22 if glow else 0.08
    box = RoundedRectangle(
        corner_radius=0.14, width=width, height=height,
        color=color, stroke_width=border_w,
        fill_color=color, fill_opacity=fill_op,
    )
    rows = VGroup()
    n_rows = 4
    y_vals = np.linspace(0.50, -0.35, n_rows)
    for r, y in enumerate(y_vals):
        x = -width / 2 + 0.22
        x_end = width / 2 - 0.22 - (0.38 if r == n_rows - 1 else 0.0)
        while x + 0.20 <= x_end:
            bw = float(rng.uniform(0.18, 0.34))
            if x + bw > x_end:
                bw = x_end - x
            if bw < 0.12:
                break
            blk = Rectangle(
                width=bw, height=0.14,
                color=color, stroke_width=0,
                fill_color=color, fill_opacity=0.82 if glow else 0.58,
            ).move_to([x + bw / 2, y, 0])
            rows.add(blk)
            x += bw + 0.08
    lbl = T(label, size=22, color=color, weight=BOLD).move_to([0, -height / 2 + 0.24, 0])
    g = VGroup(box, rows, lbl)
    g.box = box
    g.rows = rows
    g.lbl = lbl
    return g


def make_magnifier(center=ORIGIN, radius=0.62, color=CAS9):
    """Simple schematic magnifying glass in GOLD."""
    c = np.array(center, dtype=float)
    lens = Circle(radius=radius, color=color, stroke_width=5,
                  fill_color=color, fill_opacity=0.10).move_to(c)
    rim_hi = Arc(radius=radius * 0.78, start_angle=PI * 0.62, angle=PI * 0.36,
                 color=TEXT, stroke_width=2.5).move_to(c)
    rim_hi.set_opacity(0.65)
    handle_start = c + radius * np.array([np.cos(-PI / 4), np.sin(-PI / 4), 0])
    handle_end = handle_start + 0.68 * np.array([np.cos(-PI / 4), np.sin(-PI / 4), 0])
    handle = Line(handle_start, handle_end, color=color, stroke_width=8)
    handle.set_cap_style(CapStyleType.ROUND)
    g = VGroup(handle, lens, rim_hi)
    g.layout_ok = True
    return g


class S00G7Hook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = schematic_tag("schematic")

        # Schematic cell boundary filling most of the frame (clear of badge box)
        cell_center = np.array([0.35, -0.35, 0])
        cell_w, cell_h = 10.9, 4.15
        cell = RoundedRectangle(
            corner_radius=1.05, width=cell_w, height=cell_h,
            color=TEXT, stroke_width=4,
            fill_color="#161b26", fill_opacity=0.96,
        ).move_to(cell_center)
        cell_lab = T("cell", size=28, color=TEXT, weight=BOLD).move_to(
            [cell_center[0] - cell_w / 2 + 1.05, cell_center[1] + cell_h / 2 - 0.42, 0]
        )

        # Horizontal DNA manual ribbon running through the cell
        strip_y = -0.35
        strip_bg = Rectangle(
            width=cell_w - 0.60, height=2.35,
            color=DNA, stroke_width=2.0,
            fill_color="#112028", fill_opacity=0.92,
        ).move_to([cell_center[0], strip_y, 0])
        manual_lab = T("DNA manual", size=26, color=DNA, weight=BOLD).move_to(
            [cell_center[0] + 0.45, cell_center[1] + cell_h / 2 - 0.42, 0]
        )

        # Long sequence of schematic gene paragraphs that scroll inside the manual window
        n_paras = 10
        step_x = 2.68
        scroll_tr = ValueTracker(0.0)
        x_min_vis = cell_center[0] - (cell_w - 0.70) / 2
        x_max_vis = cell_center[0] + (cell_w - 0.70) / 2

        paras = VGroup()
        for i in range(n_paras):
            p = make_manual_paragraph(label="gene", width=2.22, height=1.88,
                                      color=DNA, seed=101 + i)
            p.base_x = cell_center[0] + (i - 1) * step_x
            paras.add(p)

        def update_scroll(mob):
            shift = scroll_tr.get_value()
            for p in mob:
                px = p.base_x - shift
                p.move_to([px, strip_y, 0])
                # Smoothly fade at left/right cell window edges
                dist_l = px - x_min_vis
                dist_r = x_max_vis - px
                edge_d = min(dist_l, dist_r)
                if edge_d <= 0.15:
                    op = 0.0
                elif edge_d < 1.15:
                    op = (edge_d - 0.15) / 1.0
                else:
                    op = 1.0
                p.box.set_stroke(opacity=op)
                p.box.set_fill(opacity=0.10 * op)
                p.rows.set_fill(opacity=0.72 * op)
                p.lbl.set_opacity(op)

        paras.add_updater(update_scroll)
        update_scroll(paras)
        paras.layout_ok = True

        self.add(badge, tag, cell, strip_bg, paras, cell_lab, manual_lab)

        # Scroll so many gene paragraphs pass by on "thousands of genes"
        self.at("thousands of genes")
        target_idx = 6  # stops with paragraphs 5, 6, 7 cleanly centered inside the cell
        target_shift = (target_idx - 1) * step_x
        self.play(
            scroll_tr.animate.set_value(target_shift),
            run_time=3.5,
            rate_func=smooth,
        )

        # Magnifier enters and sweeps across the visible genes
        self.at("how can scientists")
        mag = make_magnifier(center=[-2.35, strip_y, 0], radius=0.68, color=CAS9)
        self.play(FadeIn(mag, scale=0.75), run_time=0.45)
        self.play(mag.animate.move_to([2.45, strip_y, 0]), run_time=1.35, rate_func=smooth)

        # Stop on one central TEAL gene paragraph; glow + question mark beside it
        self.at("just one")
        chosen_p = paras[target_idx]
        glow_box = RoundedRectangle(
            corner_radius=0.16, width=2.34, height=2.00,
            color=DNA, stroke_width=6,
            fill_color=DNA, fill_opacity=0.20,
        ).move_to([cell_center[0], strip_y, 0])
        q_mark = T("?", size=56, color=CAS9, weight=BOLD).move_to(
            [cell_center[0] + 1.52, strip_y + 0.92, 0]
        )
        self.play(
            mag.animate.move_to([cell_center[0], strip_y, 0]),
            FadeIn(glow_box),
            chosen_p.rows.animate.set_opacity(0.95),
            FadeIn(q_mark, scale=0.6),
            run_time=0.55,
        )
        self.finish()


# =============================================================================
# S01: TITLE CARD (standard, 2.0 s)
# =============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "CRISPR-Cas9 Gene Knockout"


# =============================================================================
# S02: GRADE 7 — SEARCH-AND-CUT ANALOGY & KNOCKOUT
# =============================================================================
class S02G7Scissors(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = schematic_tag("schematic")

        # Analogy search box (top center, clear of Grade 7 badge and top-right Hex mark)
        search_box = RoundedRectangle(
            corner_radius=0.14, width=3.55, height=0.84,
            color=CAS9, stroke_width=4,
            fill_color="#1d222e", fill_opacity=0.96,
        ).move_to([0.35, 2.25, 0])
        mini_mag = make_magnifier(center=[-0.98, 2.25, 0], radius=0.19, color=CAS9)
        analogy_lab = T("analogy", size=26, color=CAS9, weight=BOLD).next_to(
            search_box, LEFT, buff=0.28
        )

        # DNA 'manual' row of 3-letter groups (same scale visual world)
        # Only ONE group matches "GAC" ("GACT")
        groups_orig = ["ATG", "CTT", "GACT", "TTA", "CCG", "GGA"]
        match_idx = 2
        tile_w = 1.48
        tile_h = 0.92
        gap_x = 0.18
        total_w = len(groups_orig) * tile_w + (len(groups_orig) - 1) * gap_x
        x_start = 0.25 - total_w / 2 + tile_w / 2
        strip_y = 0.35

        manual_tiles = VGroup()
        for i, txt in enumerate(groups_orig):
            cx = x_start + i * (tile_w + gap_x)
            bg = RoundedRectangle(
                corner_radius=0.10, width=tile_w, height=tile_h,
                color=DNA, stroke_width=3.5,
                fill_color="#13252c", fill_opacity=0.94,
            ).move_to([cx, strip_y, 0])
            tx = M(txt, size=30, color=DNA, weight=BOLD).move_to([cx, strip_y, 0])
            grp = VGroup(bg, tx)
            grp.bg = bg
            grp.tx = tx
            manual_tiles.add(grp)
        manual_lab = T("DNA manual", size=26, color=DNA, weight=BOLD).move_to(
            [-3.45, 1.22, 0]
        )

        # GREEN target-protein symbol shown beside the gene before the cut
        prot = make_protein_symbol(center=[-2.55, -1.85, 0], scale=0.95, color=PROTEIN)
        prot_lab = T("target protein", size=28, color=PROTEIN, weight=BOLD).next_to(
            prot, RIGHT, buff=0.28
        )
        prot_group = VGroup(prot, prot_lab)

        self.add(badge, tag, search_box, mini_mag, analogy_lab,
                 manual_tiles, manual_lab, prot_group)

        # Type the short run of letters into the GOLD search box on "search tool"
        self.at("search tool")
        query_letters = VGroup()
        q_str = "GACT"
        qx0 = -0.35
        for i, ch in enumerate(q_str):
            m = M(ch, size=32, color=CAS9, weight=BOLD).move_to([qx0 + i * 0.42, 2.25, 0])
            query_letters.add(m)
            self.play(FadeIn(m, shift=DOWN * 0.10), run_time=0.16)

        # Gold scissors appear attached to the search tool
        self.at("scissors")
        scissors = make_scissors(center=[2.95, 2.25, 0], scale=0.62, angle_open=0.34).rotate(-PI / 2)
        attach_line = Line(search_box.get_right(), scissors.get_left() + RIGHT * 0.12,
                           color=CAS9, stroke_width=3.5)
        self.play(Create(attach_line), FadeIn(scissors, scale=0.7), run_time=0.45)

        # Highlight the ONE exact matching passage in GOLD
        self.at("finds one exact passage")
        match_tile = manual_tiles[match_idx]
        match_hl = RoundedRectangle(
            corner_radius=0.12, width=tile_w + 0.12, height=tile_h + 0.12,
            color=CAS9, stroke_width=5.5,
            fill_color=CAS9, fill_opacity=0.18,
        ).move_to(match_tile.get_center())
        # Brief scan bar then lock onto match_tile
        scan = RoundedRectangle(
            corner_radius=0.12, width=tile_w + 0.12, height=tile_h + 0.12,
            color=CAS9, stroke_width=3.5, fill_opacity=0.0,
        ).move_to(manual_tiles[0].get_center())
        self.play(FadeIn(scan), run_time=0.18)
        self.play(scan.animate.move_to(match_tile.get_center()), run_time=0.75, rate_func=smooth)
        self.play(
            FadeOut(scan),
            FadeIn(match_hl),
            match_tile.bg.animate.set_stroke(CAS9, width=5),
            match_tile.tx.animate.set_color(CAS9),
            run_time=0.40,
        )

        # Scissors move down and snip at that spot on "cuts it"
        self.at("cuts it")
        cut_x = match_tile.get_center()[0]
        self.play(
            FadeOut(attach_line),
            FadeOut(manual_lab),
            scissors.animate.move_to([cut_x, strip_y + 1.18, 0]),
            run_time=0.40,
        )
        scissors_closed = make_scissors(
            center=[cut_x, strip_y + 1.18, 0], scale=0.62, angle_open=0.04
        ).rotate(-PI / 2)
        self.play(Transform(scissors, scissors_closed), run_time=0.22)

        # Scissors and analogy search box vanish; picture becomes a double-stranded
        # TEAL DNA strip broken through BOTH strands at that spot, labeled 'chosen gene'
        cut_l = make_duplex(center=[-2.45, strip_y, 0], length=3.8, gap=0.44,
                            color=DNA, stroke=7.5, continuation=False)
        cut_r = make_duplex(center=[2.95, strip_y, 0], length=3.8, gap=0.44,
                            color=DNA, stroke=7.5, continuation=False)
        chosen_lab = T("chosen gene", size=28, color=DNA, weight=BOLD).move_to([0.25, 1.38, 0])
        self.play(
            FadeOut(scissors), FadeOut(search_box), FadeOut(mini_mag),
            FadeOut(query_letters), FadeOut(analogy_lab),
            FadeOut(manual_tiles), FadeOut(match_hl),
            FadeIn(cut_l), FadeIn(cut_r), FadeIn(chosen_lab),
            run_time=0.48,
        )
        self.play(
            cut_l.animate.shift(LEFT * 0.22),
            cut_r.animate.shift(RIGHT * 0.22),
            run_time=0.45,
        )

        # On "patches the cut", ends rejoin with one base pair missing, both strands complementary
        self.at("patches the cut")
        self.play(
            cut_l.animate.shift(RIGHT * 0.52),
            cut_r.animate.shift(LEFT * 0.52),
            run_time=0.50,
        )
        rejoined = make_duplex(center=[0.25, strip_y, 0], length=8.1, gap=0.44,
                               color=DNA, stroke=7.5, notch=0.34, continuation=True)
        # Small complementary base-pair notch indicator
        join_mark = DashedLine([0.25, strip_y - 0.36, 0], [0.25, strip_y + 0.36, 0],
                               color=CAS9, stroke_width=2.5, dash_length=0.09)
        self.play(
            FadeOut(cut_l), FadeOut(cut_r),
            FadeIn(rejoined), FadeIn(join_mark),
            run_time=0.30,
        )

        # On "garbles", show shifted letter groups after the join turning GRAY
        self.at("garbles")
        shifted_groups = VGroup()
        shifted_labels = ["GAT", "TAC", "CGG"]
        sx0 = 1.05
        for i, txt in enumerate(shifted_labels):
            bx = RoundedRectangle(
                corner_radius=0.08, width=1.08, height=0.58,
                color=REF_BAND, stroke_width=2.8,
                fill_color=REF_BAND, fill_opacity=0.22,
            ).move_to([sx0 + i * 1.24, -0.52, 0])
            tx = M(txt, size=24, color=REF_BAND, weight=BOLD).move_to(bx.get_center())
            shifted_groups.add(VGroup(bx, tx))
        garbled_lab = T("instructions garbled", size=26, color=REF_BAND, weight=BOLD).move_to(
            [2.28, -1.18, 0]
        )
        self.play(
            LaggedStart(*[FadeIn(g, shift=LEFT * 0.25) for g in shifted_groups], lag_ratio=0.12),
            FadeIn(garbled_lab),
            run_time=0.70,
        )

        # On "switching a gene off", fade GREEN protein to an empty outline
        self.at("switching a gene off")
        prot_outline = make_protein_symbol(
            center=[-2.55, -1.85, 0], scale=0.95, color=TEXT
        )
        prot_outline.set_fill(opacity=0.0)
        prot_outline.set_stroke(TEXT, width=2.8, opacity=0.65)
        self.play(
            FadeOut(prot_lab),
            Transform(prot, prot_outline),
            run_time=0.65,
        )

        # On "is a knockout", show label 'knockout'
        self.at("is a knockout")
        ko_lab = T("knockout", size=32, color=CAS9, weight=BOLD).next_to(
            prot, RIGHT, buff=0.30
        )
        self.play(FadeIn(ko_lab, scale=0.85), run_time=0.45)
        self.finish()


# =============================================================================
# S03: HIGH SCHOOL — GUIDE RNA & CAS9
# =============================================================================
class S03HsGuide(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # Start at Grade 7 so hop to High school is visible
        tag = schematic_tag("schematic")
        dish = make_dish(center=[-4.8, -1.0, 0], radius=1.25, cell_r=0.26, n_cells=4, seed=7)
        dish_lab = T("cells", size=24, color=TEXT).next_to(dish, DOWN, buff=0.14)
        self.add(badge, tag, dish, dish_lab)

        # Single-strand TEAL target reference strip (never double-stranded!)
        ref_strand = Line([-1.8, 1.0, 0], [4.6, 1.0, 0], color=DNA, stroke_width=8)
        ref_strand.set_cap_style(CapStyleType.ROUND)
        ref_lab = T("Target sequence (1 strand)", size=28, color=DNA, weight=BOLD).move_to([1.4, 1.65, 0])
        self.add(ref_strand, ref_lab)

        self.at("researchers choose a")
        hop_badge(self, badge, 0, 1, run_time=0.6)

        self.at("guide rna")
        guide = make_guide_ribbon(center=[1.4, 0.25, 0], width=3.2, color=GUIDE)
        guide_lab = T("guide RNA", size=28, color=GUIDE, weight=BOLD).next_to(guide, DOWN, buff=0.26)
        self.play(FadeIn(guide, shift=UP * 0.3), FadeIn(guide_lab), run_time=0.6)

        self.at("pair with")
        ticks = VGroup(*[
            Line([x, 0.34, 0], [x, 0.94, 0], color=GUIDE, stroke_width=3)
            for x in np.linspace(-0.05, 2.85, 10)
        ])
        pair_lab = T("matching letters pair", size=28, color=GUIDE).move_to([1.4, -0.78, 0])
        self.play(Create(ticks), FadeIn(pair_lab), run_time=0.7)

        self.at("they introduce")
        # Clear reference strip and ticks BEFORE Cas9 picks up the guide
        cas9 = make_cas9_block(center=[1.4, 1.25, 0], width=3.5, height=1.35)
        self.play(FadeOut(ref_strand), FadeOut(ref_lab), FadeOut(ticks), FadeOut(pair_lab), run_time=0.4)
        self.play(
            FadeIn(cas9, shift=DOWN * 0.25),
            guide.animate.move_to([1.4, 0.56, 0]),
            guide_lab.animate.move_to([1.4, 0.05, 0]),
            run_time=0.7,
        )
        complex_unit = VGroup(cas9, guide)
        complex_lab = T("Cas9 + guide RNA", size=28, color=CAS9, weight=BOLD).move_to([1.4, -0.15, 0])
        self.play(swap(guide_lab, complex_lab, run_time=0.45))

        self.at("into the cells")
        # Delivery arrow across dish cell boundary (unlabelled mini icon so no tiny text)
        deliv_arrow = Arrow([-1.55, 0.25, 0], dish.cells[0].get_center() + RIGHT * 0.22,
                            color=CAS9, stroke_width=4.5, buff=0.08)
        deliv_lab = T("delivery", size=26, color=CAS9, weight=BOLD).move_to([-2.95, 0.72, 0])
        mini_unit = VGroup(
            RoundedRectangle(corner_radius=0.12, width=0.56, height=0.26,
                             color=CAS9, stroke_width=2.5, fill_color=CAS9, fill_opacity=0.35),
            RoundedRectangle(corner_radius=0.04, width=0.46, height=0.07,
                             color=GUIDE, stroke_width=1, fill_color=GUIDE, fill_opacity=0.95).shift(DOWN * 0.14),
        ).move_to([-1.65, 0.25, 0])
        self.play(Create(deliv_arrow), FadeIn(deliv_lab), FadeIn(mini_unit), run_time=0.45)
        self.play(mini_unit.animate.move_to(dish.cells[0].get_center()), run_time=0.9)

        # Back to main drawing inside cell showing the target DNA visible
        target_dna = make_duplex(center=[1.4, -1.65, 0], length=6.4, gap=0.42, color=DNA,
                                 stroke=8, continuation=True)
        target_lab = T("target gene in cell", size=26, color=DNA).next_to(target_dna, DOWN, buff=0.22)
        self.play(FadeIn(target_dna), FadeIn(target_lab), FadeOut(complex_lab), run_time=0.5)
        self.play(complex_unit.animate.move_to([1.4, -0.55, 0]), run_time=0.9)
        self.finish()


# =============================================================================
# S04: HIGH SCHOOL — DOCKING, CUT & REPAIR
# =============================================================================
class S04HsCutRepair(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = schematic_tag("schematic")
        dna = make_duplex(center=[0.9, -0.35, 0], length=7.6, gap=0.46, color=DNA,
                          stroke=7, continuation=True)
        # PURPLE docking pattern adjacent to matching stretch on non-target (top) strand at 3' side
        pam_tag = RoundedRectangle(corner_radius=0.08, width=0.92, height=0.38,
                                   color=PAM, stroke_width=3,
                                   fill_color=PAM, fill_opacity=0.45).move_to([3.28, -0.10, 0])
        pam_lab = T("docking pattern", size=26, color=PAM, weight=BOLD).move_to([3.58, -1.45, 0])

        # Cas9 block with label ABOVE the block (clear of DNA and cut tick)
        cas9_body = RoundedRectangle(corner_radius=0.38, width=3.15, height=1.55,
                                     color=CAS9, stroke_width=4,
                                     fill_color=CAS9, fill_opacity=0.20).move_to([0.85, 1.85, 0])
        cas9_lab = T("Cas9", size=28, color=CAS9, weight=BOLD).next_to(cas9_body, UP, buff=0.18)
        cas9 = VGroup(cas9_body, cas9_lab)
        guide = make_guide_ribbon(center=[0.85, 1.24, 0], width=2.45, color=GUIDE)
        unit = VGroup(cas9, guide)
        self.add(badge, tag, dna, unit)

        self.play(FadeIn(pam_tag), FadeIn(pam_lab), run_time=0.55)

        self.at("to dock")
        # Cas9 docks at purple pattern (visible gap between block edge and PAM tag)
        # Local bubble opens; ONE orange guide pairs antiparallel to bottom strand inside the block
        bubble_top = VGroup(
            Line([-2.9, -0.12, 0], [-1.0, -0.12, 0], color=DNA, stroke_width=7),
            Line([-1.0, -0.12, 0], [-0.4, 0.28, 0], color=DNA, stroke_width=7),
            Line([-0.4, 0.28, 0], [2.15, 0.28, 0], color=DNA, stroke_width=7),
            Line([2.15, 0.28, 0], [2.65, -0.12, 0], color=DNA, stroke_width=7),
            Line([2.65, -0.12, 0], [4.7, -0.12, 0], color=DNA, stroke_width=7),
        )
        bubble_bot = VGroup(
            Line([-2.9, -0.58, 0], [-1.0, -0.58, 0], color=DNA, stroke_width=7),
            Line([-1.0, -0.58, 0], [-0.4, -0.98, 0], color=DNA, stroke_width=7),
            Line([-0.4, -0.98, 0], [2.15, -0.98, 0], color=DNA, stroke_width=7),
            Line([2.15, -0.98, 0], [2.65, -0.58, 0], color=DNA, stroke_width=7),
            Line([2.65, -0.58, 0], [4.7, -0.58, 0], color=DNA, stroke_width=7),
        )
        guide_ticks = VGroup(*[
            Line([x, -0.72, 0], [x, -0.96, 0], color=GUIDE, stroke_width=2.5)
            for x in np.linspace(-0.20, 1.90, 8)
        ])
        self.play(
            FadeOut(dna),
            FadeIn(bubble_top), FadeIn(bubble_bot),
            unit.animate.shift(DOWN * 2.20),
            run_time=0.85,
        )
        # Move the SAME single orange guide down inside the bubble to pair with bottom strand
        self.play(
            guide.animate.move_to([0.85, -0.64, 0]),
            Create(guide_ticks),
            run_time=0.55,
        )

        self.at("where to cut")
        # Mark two cut ticks ~3 bp upstream of PAM on both DNA strands (clear of Cas9 label above!)
        cut_x = 1.48
        cut_top = Line([cut_x, 0.12, 0], [cut_x, 0.44, 0], color=CAS9, stroke_width=5)
        cut_bot = Line([cut_x, -1.24, 0], [cut_x, -0.90, 0], color=CAS9, stroke_width=5)
        cut_lab = T("cut site", size=26, color=CAS9, weight=BOLD).move_to([1.48, -1.62, 0])
        self.play(Create(cut_top), Create(cut_bot), FadeIn(cut_lab), run_time=0.60)
        self.play(guide.animate.scale(1.06), rate_func=there_and_back, run_time=0.65)

        self.at("cuts both strands")
        # Intact Cas9-guide unit leaves; two broken DNA ends drift slightly apart
        left_end = make_duplex(center=[-1.15, -0.35, 0], length=3.45, gap=0.46, color=DNA,
                               stroke=7, continuation=False)
        right_end = make_duplex(center=[3.15, -0.35, 0], length=2.95, gap=0.46, color=DNA,
                                stroke=7, continuation=False)
        l_dots = M("...", size=28, color=DNA).next_to(left_end, LEFT, buff=0.14)
        r_dots = M("...", size=28, color=DNA).next_to(right_end, RIGHT, buff=0.14)
        self.play(
            unit.animate.shift(UP * 3.8 + LEFT * 0.8).set_opacity(0),
            FadeOut(guide_ticks), FadeOut(cut_top), FadeOut(cut_bot),
            FadeOut(cut_lab), FadeOut(pam_lab),
            FadeOut(bubble_top), FadeOut(bubble_bot),
            FadeIn(left_end), FadeIn(right_end), FadeIn(l_dots), FadeIn(r_dots),
            pam_tag.animate.move_to([3.18, -0.10, 0]),
            run_time=0.80,
        )
        self.play(
            left_end.animate.shift(LEFT * 0.35),
            l_dots.animate.shift(LEFT * 0.35),
            right_end.animate.shift(RIGHT * 0.35),
            r_dots.animate.shift(RIGHT * 0.35),
            pam_tag.animate.shift(RIGHT * 0.35),
            run_time=0.55,
        )

        self.at("rejoins the ends")
        # Move broken ends back together; ONLY as they meet, cross-fade to repaired strip
        self.play(
            left_end.animate.shift(RIGHT * 0.85),
            l_dots.animate.shift(RIGHT * 0.85),
            right_end.animate.shift(LEFT * 0.85),
            r_dots.animate.shift(LEFT * 0.85),
            pam_tag.animate.shift(LEFT * 0.85),
            run_time=0.80,
        )
        repaired = make_duplex(center=[0.9, -0.35, 0], length=6.6, gap=0.46, color=DNA,
                               stroke=7, notch=0.34, continuation=True)
        self.play(
            FadeOut(left_end), FadeOut(right_end), FadeOut(l_dots), FadeOut(r_dots),
            FadeIn(repaired),
            pam_tag.animate.move_to([2.65, -0.10, 0]),
            run_time=0.35,
        )

        self.at("losing letters")
        rep_lab = T("one possible repair: 1 letter lost", size=28, color=DNA, weight=BOLD)
        rep_lab.move_to([0.9, -1.45, 0])
        self.play(FadeIn(rep_lab), run_time=0.45)
        self.finish()


# =============================================================================
# S05: HIGH SCHOOL — CAREERS (quick single labelled icons, no cards/frames)
# =============================================================================
class S05HsCareers(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = schematic_tag("schematic")
        repaired = make_duplex(center=[0.9, -0.35, 0], length=6.6, gap=0.46, color=DNA,
                               stroke=7, notch=0.34, continuation=False)
        self.add(badge, tag, repaired)

        # Icon 1: culture plate (~1.3 units tall)
        plate = VGroup(
            Circle(radius=0.65, color=TEXT, stroke_width=4, fill_color="#232c3d", fill_opacity=1),
            Dot([-0.20, 0.16, 0], radius=0.10, color=SUGAR),
            Dot([0.24, -0.12, 0], radius=0.12, color=SUGAR),
            Dot([-0.08, -0.26, 0], radius=0.08, color=DNA),
        ).move_to([0.0, 0.05, 0])
        lab1 = T("cancer biologist", size=28, color=CAS9, weight=BOLD).next_to(plate, DOWN, buff=0.35)
        icon1 = VGroup(plate, lab1)

        # Icon 2: seed packet (~1.3 units tall)
        packet = VGroup(
            RoundedRectangle(corner_radius=0.09, width=1.02, height=1.30,
                             color=PROTEIN, stroke_width=4, fill_color="#1d2c22", fill_opacity=1),
            Line([-0.34, 0.22, 0], [0.34, 0.22, 0], color=PROTEIN, stroke_width=3.5),
            Dot([0, -0.14, 0], radius=0.14, color=CAS9),
        ).move_to([0.0, 0.05, 0])
        lab2 = T("plant geneticist", size=28, color=CAS9, weight=BOLD).next_to(packet, DOWN, buff=0.35)
        icon2 = VGroup(packet, lab2)

        # Icon 3: rack of immune-cell tubes (~1.3 units tall)
        tubes = VGroup(
            RoundedRectangle(corner_radius=0.05, width=1.50, height=0.22,
                             color=TEXT, stroke_width=3, fill_color="#2d3545", fill_opacity=1).shift(DOWN * 0.48),
            *[RoundedRectangle(corner_radius=0.09, width=0.28, height=1.06,
                               color=SUGAR, stroke_width=3, fill_color=SUGAR, fill_opacity=0.25).move_to([dx, 0.10, 0])
              for dx in (-0.44, 0.0, 0.44)],
        ).move_to([0.0, 0.05, 0])
        lab3 = T("immunologist", size=28, color=CAS9, weight=BOLD).next_to(tubes, DOWN, buff=0.35)
        icon3 = VGroup(tubes, lab3)

        self.at("cancer biologists")
        self.play(FadeOut(repaired), FadeIn(icon1, scale=0.72), run_time=0.45)

        self.at("plant geneticists")
        self.play(FadeOut(icon1, scale=0.45), FadeIn(icon2, scale=0.72), run_time=0.45)

        self.at("immunologists")
        self.play(FadeOut(icon2, scale=0.45), FadeIn(icon3, scale=0.72), run_time=0.45)

        self.at("defenses")
        dish = make_dish(center=[0.3, -0.35, 0], radius=2.15, cell_r=0.44, n_cells=4, seed=7)
        self.play(FadeOut(icon3, scale=0.45), FadeIn(dish, scale=0.85), run_time=0.55)
        self.finish()


# =============================================================================
# S06: COLLEGE — TWO GENE COPIES & CLONAL GROUPS
# =============================================================================
class S06ColCopies(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Start at High school for hop to College
        tag = schematic_tag("schematic")
        self.add(badge, tag)

        def make_notched_duplex(center, length, gap, color=DNA, stroke=5, notch=0.2):
            """Double-stranded DNA strip with a REAL visible gap (broken top/bottom strands)."""
            c = np.array(center, dtype=float)
            half = length / 2.0
            nh = max(0.06, notch)
            l_top = Line(c + [-half, gap / 2, 0], c + [-nh, gap / 2, 0], color=color, stroke_width=stroke)
            r_top = Line(c + [nh, gap / 2, 0], c + [half, gap / 2, 0], color=color, stroke_width=stroke)
            l_bot = Line(c + [-half, -gap / 2, 0], c + [-nh, -gap / 2, 0], color=color, stroke_width=stroke)
            r_bot = Line(c + [nh, -gap / 2, 0], c + [half, -gap / 2, 0], color=color, stroke_width=stroke)
            rungs = VGroup()
            n_rungs = max(6, int(length * 2.4))
            for x in np.linspace(-half + 0.16, half - 0.16, n_rungs):
                if abs(x) < nh + 0.04:
                    continue
                rungs.add(Line(c + [x, -gap / 2, 0], c + [x, gap / 2, 0],
                               color=color, stroke_width=max(1.8, stroke * 0.45)).set_opacity(0.65))
            # Unfilled dashed gap indicator (distinct from purple filled PAM docking tag in s04)
            gap_top = DashedLine(c + [-nh, gap / 2, 0], c + [nh, gap / 2, 0],
                                 color=TEXT, stroke_width=2.2, dash_length=0.06)
            gap_bot = DashedLine(c + [-nh, -gap / 2, 0], c + [nh, -gap / 2, 0],
                                 color=TEXT, stroke_width=2.2, dash_length=0.06)
            gap_box = VGroup(gap_top, gap_bot)
            g = VGroup(rungs, gap_box, l_top, r_top, l_bot, r_bot)
            g.gap_box = gap_box
            g.half = half
            g.center_pt = c
            return g

        def founder_cell(center, r, notches):
            c = np.array(center, dtype=float)
            ring = Circle(radius=r, color=TEXT, stroke_width=3.5,
                          fill_color="#1d2636", fill_opacity=0.95).move_to(c)
            d1 = make_notched_duplex(c + UP * (r * 0.30), r * 1.25, r * 0.20,
                                     color=DNA, stroke=4, notch=notches[0])
            d2 = make_notched_duplex(c + DOWN * (r * 0.30), r * 1.25, r * 0.20,
                                     color=DNA, stroke=4, notch=notches[1])
            return VGroup(ring, d1, d2)

        well_a = RoundedRectangle(corner_radius=0.22, width=5.2, height=4.05,
                                  color=TEXT, stroke_width=3,
                                  fill_color="#141925", fill_opacity=0.92).move_to([-2.9, -0.60, 0])
        well_b = RoundedRectangle(corner_radius=0.22, width=5.2, height=4.05,
                                  color=TEXT, stroke_width=3,
                                  fill_color="#141925", fill_opacity=0.92).move_to([2.9, -0.60, 0])
        head_a = T("Group A", size=30, color=CAS9, weight=BOLD).move_to([-2.9, 1.72, 0])
        head_b = T("Group B", size=30, color=CAS9, weight=BOLD).move_to([2.9, 1.72, 0])

        # Group A: copy 1 = 3-letter gap (wide), copy 2 = 1-letter gap (narrow)
        # Group B: copy 1 = 1-letter gap (narrow), copy 2 = 1-letter gap (narrow)
        fa = founder_cell([-2.9, -0.60, 0], 0.90, (0.24, 0.09))
        fb = founder_cell([2.9, -0.60, 0], 0.90, (0.09, 0.09))
        self.add(well_a, well_b, head_a, head_b, fa, fb)

        self.at("grow groups from")
        hop_badge(self, badge, 1, 2, run_time=0.6)

        self.at("single edited cells")
        # Each founder divides into 2 then 4 daughter cells inheriting both duplexes
        da_2 = VGroup(
            founder_cell([-4.05, -0.60, 0], 0.72, (0.20, 0.08)),
            founder_cell([-1.75, -0.60, 0], 0.72, (0.20, 0.08)),
        )
        db_2 = VGroup(
            founder_cell([1.75, -0.60, 0], 0.72, (0.08, 0.08)),
            founder_cell([4.05, -0.60, 0], 0.72, (0.08, 0.08)),
        )
        self.play(FadeOut(fa), FadeOut(fb), FadeIn(da_2), FadeIn(db_2), run_time=0.9)

        da_4 = VGroup(
            founder_cell([-4.05, 0.30, 0], 0.62, (0.17, 0.07)),
            founder_cell([-1.75, 0.30, 0], 0.62, (0.17, 0.07)),
            founder_cell([-4.05, -1.42, 0], 0.62, (0.17, 0.07)),
            founder_cell([-1.75, -1.42, 0], 0.62, (0.17, 0.07)),
        )
        db_4 = VGroup(
            founder_cell([1.75, 0.30, 0], 0.62, (0.07, 0.07)),
            founder_cell([4.05, 0.30, 0], 0.62, (0.07, 0.07)),
            founder_cell([1.75, -1.42, 0], 0.62, (0.07, 0.07)),
            founder_cell([4.05, -1.42, 0], 0.62, (0.07, 0.07)),
        )
        self.play(FadeOut(da_2), FadeOut(db_2), FadeIn(da_4), FadeIn(db_4), run_time=0.9)

        self.at("two gene copies")
        copies_tag = T("2 gene copies per cell", size=28, color=DNA, weight=BOLD).move_to([0.0, -3.05, 0])
        hl_box = SurroundingRectangle(da_4[0], color=CAS9, stroke_width=4, buff=0.06, corner_radius=0.12)
        self.play(FadeIn(copies_tag), Create(hl_box), run_time=0.45)
        # Pulse the two duplexes inside the highlighted cell in turn
        self.play(da_4[0][1].animate.scale(1.22), rate_func=there_and_back, run_time=0.65)
        self.play(da_4[0][2].animate.scale(1.22), rate_func=there_and_back, run_time=0.65)

        self.at("sequence both")
        # Enlarged strips keep their real notches (A: 3-letter vs 1-letter; B: 1-letter in each)
        seq_a = VGroup(
            make_notched_duplex([-2.9, 0.0, 0], 3.8, 0.30, color=DNA, stroke=5, notch=0.58),
            make_notched_duplex([-2.9, -1.35, 0], 3.8, 0.30, color=DNA, stroke=5, notch=0.20),
        )
        seq_a_lab = VGroup(
            T("copy 1 (3-letter gap)", size=22, color=TEXT).next_to(seq_a[0], UP, buff=0.12),
            T("copy 2 (1-letter gap)", size=22, color=TEXT).next_to(seq_a[1], UP, buff=0.12),
        )
        seq_b = VGroup(
            make_notched_duplex([2.9, 0.0, 0], 3.8, 0.30, color=DNA, stroke=5, notch=0.20),
            make_notched_duplex([2.9, -1.35, 0], 3.8, 0.30, color=DNA, stroke=5, notch=0.20),
        )
        seq_b_lab = VGroup(
            T("copy 1 (1-letter gap)", size=22, color=TEXT).next_to(seq_b[0], UP, buff=0.12),
            T("copy 2 (1-letter gap)", size=22, color=TEXT).next_to(seq_b[1], UP, buff=0.12),
        )
        self.play(
            FadeOut(da_4), FadeOut(db_4), FadeOut(hl_box),
            FadeIn(seq_a), FadeIn(seq_a_lab),
            FadeIn(seq_b), FadeIn(seq_b_lab),
            run_time=0.65,
        )

        # Reading cursor sweeps along copy 1, then copy 2, in each group; notches flash as cursor hits
        cur_a1 = Line([-4.8, -0.35, 0], [-4.8, 0.35, 0], color=CAS9, stroke_width=5)
        cur_b1 = Line([1.0, -0.35, 0], [1.0, 0.35, 0], color=CAS9, stroke_width=5)
        cur_a2 = Line([-4.8, -1.70, 0], [-4.8, -1.00, 0], color=CAS9, stroke_width=5)
        cur_b2 = Line([1.0, -1.70, 0], [1.0, -1.00, 0], color=CAS9, stroke_width=5)

        self.play(FadeIn(cur_a1), FadeIn(cur_b1), run_time=0.15)
        self.play(cur_a1.animate.move_to([-2.9, 0.0, 0]), cur_b1.animate.move_to([2.9, 0.0, 0]),
                  run_time=0.65, rate_func=linear)
        self.play(
            seq_a[0].gap_box.animate.set_stroke(CAS9, 4.5),
            seq_b[0].gap_box.animate.set_stroke(CAS9, 4.5),
            rate_func=there_and_back, run_time=0.35,
        )
        self.play(cur_a1.animate.move_to([-1.0, 0.0, 0]), cur_b1.animate.move_to([4.8, 0.0, 0]),
                  run_time=0.65, rate_func=linear)
        self.play(FadeOut(cur_a1), FadeOut(cur_b1), FadeIn(cur_a2), FadeIn(cur_b2), run_time=0.15)
        self.play(cur_a2.animate.move_to([-2.9, -1.35, 0]), cur_b2.animate.move_to([2.9, -1.35, 0]),
                  run_time=0.65, rate_func=linear)
        self.play(
            seq_a[1].gap_box.animate.set_stroke(CAS9, 4.5),
            seq_b[1].gap_box.animate.set_stroke(CAS9, 4.5),
            rate_func=there_and_back, run_time=0.35,
        )
        self.play(cur_a2.animate.move_to([-1.0, -1.35, 0]), cur_b2.animate.move_to([4.8, -1.35, 0]),
                  run_time=0.65, rate_func=linear)
        self.play(FadeOut(cur_a2), FadeOut(cur_b2), run_time=0.20)
        self.finish()


# =============================================================================
# S07: COLLEGE — READING FRAME & FRAMESHIFT (tile slide, no slash/X)
# =============================================================================
class S07ColFrame(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = schematic_tag("schematic")
        row_lab = T("Coding DNA (1 strand)", size=28, color=DNA, weight=BOLD).move_to([1.2, 1.95, 0])
        orig = make_codon_row(["ATG", "GAC", "TTA", "CCG"], center=[0.8, 0.85, 0],
                              tile_w=0.64, tile_h=0.68)
        orig_dots = M("...", size=28, color=DNA).next_to(orig, RIGHT, buff=0.18)
        self.add(badge, tag, row_lab, orig, orig_dots)

        self.at("copied instructions")
        copy_bar = RoundedRectangle(corner_radius=0.08, width=4.6, height=0.34,
                                    color=DNA, stroke_width=2.5,
                                    fill_color=DNA, fill_opacity=0.25).move_to([0.8, 0.85, 0])
        br_lab = T("read in 3s", size=26, color=CAS9, weight=BOLD).move_to([3.85, -0.68, 0])
        br_line = Line([2.75, -0.32, 0], [4.95, -0.32, 0], color=CAS9, stroke_width=3.5)
        self.play(
            copy_bar.animate.move_to([3.85, -0.04, 0]).scale(0.48),
            FadeIn(br_line), FadeIn(br_lab),
            run_time=0.9,
        )
        self.play(FadeOut(copy_bar), FadeOut(br_line), FadeOut(br_lab), run_time=0.55)

        self.at("losing one letter")
        # Build working row aligned directly below reference row
        work = make_codon_row(["ATG", "GAC", "TTA", "CCG"], center=[0.8, -0.55, 0],
                              tile_w=0.64, tile_h=0.68)
        work_dots = M("...", size=28, color=DNA).next_to(work, RIGHT, buff=0.18)
        self.play(FadeIn(work), FadeIn(work_dots), run_time=0.45)

        # Lift C tile out of GAC
        c_tile = work[1].tiles[2]  # 'C' in GAC
        c_hl = SurroundingRectangle(c_tile, color=CAUTION, stroke_width=4, buff=0.04)
        self.play(Create(c_hl), run_time=0.25)
        self.play(
            c_tile.animate.shift(UP * 0.72 + RIGHT * 0.20).set_opacity(0),
            FadeOut(c_hl),
            run_time=0.50,
        )

        self.at("shifts later groups")
        # Slide the ACTUAL surviving tiles left to close the gap (NO cross-fade text!)
        tile_w, tile_h, gap, box_gap = 0.64, 0.68, 0.05, 0.18
        old_boxes = VGroup(*[grp.box for grp in work])
        surviving_tiles = [
            t for gi, grp in enumerate(work)
            for ti, t in enumerate(grp.tiles)
            if not (gi == 1 and ti == 2)
        ]
        # Anchor new layout to exact left edge of ATG tile so ATG stays fixed
        x0 = work[0].tiles[0].get_left()[0]
        y_row = work[0].tiles[0].get_center()[1]
        new_codons = ["ATG", "GAT", "TAC", "CG"]
        new_colors = [DNA, SHIFT, SHIFT, SHIFT]
        anims = [FadeOut(old_boxes), FadeOut(work_dots)]
        new_boxes = VGroup()
        x = x0
        idx = 0
        for gi, codon in enumerate(new_codons):
            group_centers = []
            for ch in codon:
                target_cx = x + tile_w / 2
                anims.append(surviving_tiles[idx].animate.move_to([target_cx, y_row, 0]))
                group_centers.append(target_cx)
                idx += 1
                x += tile_w + gap
            x -= gap
            cx = (group_centers[0] + group_centers[-1]) / 2
            bw = (group_centers[-1] - group_centers[0]) + tile_w + 0.14
            bh = tile_h + 0.18
            col = new_colors[gi]
            if gi == len(new_codons) - 1:
                p_tl = np.array([cx - bw / 2, y_row + bh / 2, 0])
                p_bl = np.array([cx - bw / 2, y_row - bh / 2, 0])
                p_tr = np.array([cx + bw / 2 + 0.18, y_row + bh / 2, 0])
                p_br = np.array([cx + bw / 2 + 0.18, y_row - bh / 2, 0])
                bx = VGroup(
                    Line(p_tr, p_tl, color=col, stroke_width=3.5),
                    Line(p_tl, p_bl, color=col, stroke_width=3.5),
                    Line(p_bl, p_br, color=col, stroke_width=3.5),
                    M("...", size=26, color=col).move_to([cx + bw / 2 + 0.36, y_row, 0]),
                )
            else:
                bx = RoundedRectangle(corner_radius=0.09, width=bw, height=bh,
                                      color=col, stroke_width=3.5, fill_opacity=0.0).move_to([cx, y_row, 0])
            new_boxes.add(bx)
            x += box_gap

        self.play(*anims, run_time=0.70)
        shift_lab = T("changed groups (frameshift)", size=26, color=SHIFT, weight=BOLD)
        shift_lab.move_to([0.8, -1.45, 0])
        self.play(FadeIn(new_boxes), FadeIn(shift_lab), run_time=0.45)

        self.at("frame shift")
        prot = make_protein_symbol(center=[1.0, -2.55, 0], scale=0.88, color=PROTEIN)
        prot_q = T("function?", size=28, color=PROTEIN, weight=BOLD).next_to(prot, RIGHT, buff=0.28)
        self.play(FadeIn(prot), FadeIn(prot_q), run_time=0.5)

        self.at("often disrupts")
        # Bend green protein into an altered shape — NO red slash and NO X!
        c = np.array([1.0, -2.55, 0])
        pts = [
            c + 0.88 * np.array([-0.62, 0.20, 0]),
            c + 0.88 * np.array([-0.10, 0.44, 0]),
            c + 0.88 * np.array([0.55, 0.12, 0]),
            c + 0.88 * np.array([0.28, -0.35, 0]),
            c + 0.88 * np.array([-0.42, -0.28, 0]),
        ]
        bent_prot = Polygon(*pts, color=PROTEIN, stroke_width=4,
                            fill_color=PROTEIN, fill_opacity=0.16)
        self.play(Transform(prot, bent_prot), run_time=0.65)
        self.finish()


# =============================================================================
# S08 & S09: COLLEGE — PREDICT QUESTION & SILENT PAUSE
# =============================================================================
def build_predict_panels():
    """Shared builder for s08_col_predict, s09_pause, and s10_col_answer."""
    ref_lab = T("Reference:", size=24, color=TEXT).move_to([-3.65, 1.50, 0])
    ref_row = make_codon_row(["ATG", "GAC", "TTA", "CCG"], center=[0.85, 1.50, 0],
                             tile_w=0.46, tile_h=0.50, gap=0.04, box_gap=0.14)

    # Panel A
    pa = RoundedRectangle(corner_radius=0.18, width=6.18, height=3.20,
                          color=TEXT, stroke_width=2.5,
                          fill_color="#141925", fill_opacity=0.92).move_to([-3.30, -0.78, 0])
    pa_head = T("Group A", size=28, color=TEXT, weight=BOLD).move_to([-3.30, 0.44, 0])
    a1 = make_codon_row(["ATG", "---", "TTA", "CCG"], center=[-3.78, -0.35, 0],
                        tile_w=0.35, tile_h=0.44, gap=0.03, box_gap=0.10)
    a2 = make_codon_row(["ATG", "GA-", "TTA", "CCG"], center=[-3.78, -1.35, 0],
                        tile_w=0.35, tile_h=0.44, gap=0.03, box_gap=0.10)
    a1_tag = M("−3", size=24, color=TEXT).move_to([-0.55, -0.35, 0])
    a2_tag = M("−1", size=24, color=TEXT).move_to([-0.55, -1.35, 0])

    # Panel B
    pb = RoundedRectangle(corner_radius=0.18, width=6.18, height=3.20,
                          color=TEXT, stroke_width=2.5,
                          fill_color="#141925", fill_opacity=0.92).move_to([3.30, -0.78, 0])
    pb_head = T("Group B", size=28, color=TEXT, weight=BOLD).move_to([3.30, 0.44, 0])
    b1 = make_codon_row(["ATG", "GA-", "TTA", "CCG"], center=[2.82, -0.35, 0],
                        tile_w=0.35, tile_h=0.44, gap=0.03, box_gap=0.10)
    b2 = make_codon_row(["ATG", "G-C", "TTA", "CCG"], center=[2.82, -1.35, 0],
                        tile_w=0.35, tile_h=0.44, gap=0.03, box_gap=0.10)
    b1_tag = M("−1", size=24, color=TEXT).move_to([6.05, -0.35, 0])
    b2_tag = M("−1", size=24, color=TEXT).move_to([6.05, -1.35, 0])

    key = T("dash = missing letter", size=24, color=TEXT).move_to([-3.95, -2.98, 0])
    grp = VGroup(ref_lab, ref_row, pa, pa_head, a1, a2, a1_tag, a2_tag,
                 pb, pb_head, b1, b2, b1_tag, b2_tag, key)
    grp.pa, grp.pb = pa, pb
    grp.a1, grp.a2, grp.b1, grp.b2 = a1, a2, b1, b2
    grp.a1_tag, grp.a2_tag, grp.b1_tag, grp.b2_tag = a1_tag, a2_tag, b1_tag, b2_tag
    grp.ref_row = ref_row
    return grp


class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = schematic_tag("schematic")
        panels = build_predict_panels()
        self.add(badge, tag, panels)

        self.at("group a lost")
        self.play(panels.pa.animate.set_stroke(CAS9, 4), run_time=0.35)
        self.play(panels.a1[1].box.animate.set_stroke(CAS9, 5), rate_func=there_and_back, run_time=0.6)
        self.at("one in the other")
        self.play(panels.a2[1].tiles[2].animate.scale(1.2), rate_func=there_and_back, run_time=0.55)
        self.play(panels.pa.animate.set_stroke(TEXT, 2.5), run_time=0.25)

        self.at("group b lost")
        self.play(panels.pb.animate.set_stroke(CAS9, 4), run_time=0.35)
        self.play(
            panels.b1[1].tiles[2].animate.scale(1.2),
            panels.b2[1].tiles[1].animate.scale(1.2),
            rate_func=there_and_back,
            run_time=0.7,
        )
        self.play(panels.pb.animate.set_stroke(TEXT, 2.5), run_time=0.25)

        self.at("which has both")
        q = T("Which has both copies frameshifted?", size=32, color=CAS9, weight=BOLD)
        q.move_to([1.25, 2.72, 0])
        self.play(FadeIn(q, shift=DOWN * 0.12), run_time=0.45)
        self.finish()


class S09Pause(PredictPause):
    QUESTION = "Which has both copies frameshifted?"
    OPTIONS = ()
    CARD = {"y": 2.72, "size": 32, "color": CAS9, "left": -1.85, "max_w": 9.0}
    RING_AT = (5.8, -2.95, 0)
    SECONDS = 4.5

    def backdrop(self):
        return VGroup(level_badge(2), build_predict_panels())


# =============================================================================
# S10: COLLEGE — ANSWER & ARITHMETIC (tile slide, left-aligned, spaced equations)
# =============================================================================
class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = schematic_tag("schematic")
        panels = build_predict_panels()
        q = T("Which has both copies frameshifted?", size=32, color=CAS9, weight=BOLD)
        q.move_to([1.25, 2.72, 0])
        self.add(badge, tag, panels, q)

        def slide_regroup(old_row, new_codons, new_colors, open_last=False):
            """Slide surviving tiles left anchored to ATG's left edge; redraw boxes."""
            tile_w, tile_h, gap, box_gap = 0.35, 0.44, 0.03, 0.10
            old_boxes = VGroup(*[grp.box for grp in old_row])
            dash_tiles = VGroup()
            surviving = []
            for grp in old_row:
                for t in grp.tiles:
                    if t[1].text == "-":
                        dash_tiles.add(t)
                    else:
                        surviving.append(t)
            x0 = old_row[0].tiles[0].get_left()[0]
            y_row = old_row[0].tiles[0].get_center()[1]
            anims = [FadeOut(old_boxes), FadeOut(dash_tiles)]
            new_boxes = VGroup()
            x = x0
            idx = 0
            for gi, codon in enumerate(new_codons):
                centers = []
                for _ch in codon:
                    tcx = x + tile_w / 2
                    anims.append(surviving[idx].animate.move_to([tcx, y_row, 0]))
                    centers.append(tcx)
                    idx += 1
                    x += tile_w + gap
                x -= gap
                cx = (centers[0] + centers[-1]) / 2
                bw = (centers[-1] - centers[0]) + tile_w + 0.10
                bh = tile_h + 0.14
                col = new_colors[gi]
                if open_last and gi == len(new_codons) - 1:
                    p_tl = np.array([cx - bw / 2, y_row + bh / 2, 0])
                    p_bl = np.array([cx - bw / 2, y_row - bh / 2, 0])
                    p_tr = np.array([cx + bw / 2 + 0.12, y_row + bh / 2, 0])
                    p_br = np.array([cx + bw / 2 + 0.12, y_row - bh / 2, 0])
                    bx = VGroup(
                        Line(p_tr, p_tl, color=col, stroke_width=3.0),
                        Line(p_tl, p_bl, color=col, stroke_width=3.0),
                        Line(p_bl, p_br, color=col, stroke_width=3.0),
                        M("...", size=22, color=col).move_to([cx + bw / 2 + 0.28, y_row, 0]),
                    )
                else:
                    bx = RoundedRectangle(corner_radius=0.07, width=bw, height=bh,
                                          color=col, stroke_width=3.0, fill_opacity=0.0).move_to([cx, y_row, 0])
                new_boxes.add(bx)
                x += box_gap
            self.play(*anims, run_time=0.55)
            self.play(FadeIn(new_boxes), run_time=0.30)

        self.at("group b")
        self.play(panels.pb.animate.set_stroke(CAS9, 5), run_time=0.45)

        self.at("3 minus 1")
        e1_3 = M("3", size=32, color=CAS9)
        e1_m = M("−", size=32, color=CAS9)
        e1_1 = M("1", size=32, color=CAS9)
        e1_eq = M("=", size=32, color=CAS9)
        e1_2 = M("2", size=32, color=CAS9)
        eq1 = VGroup(e1_3, e1_m, e1_1, e1_eq, e1_2).arrange(RIGHT, buff=0.14).move_to([-0.25, -2.95, 0])
        self.play(FadeIn(e1_3), run_time=0.18)
        self.play(FadeIn(e1_m), FadeIn(e1_1), run_time=0.28)
        self.play(FadeIn(e1_eq), run_time=0.18)

        self.at("leaves 2")
        self.play(FadeIn(e1_2), run_time=0.30)

        self.at("letter from the next")
        slide_regroup(panels.b1, ["ATG", "GAT", "TAC", "CG"], [DNA, SHIFT, SHIFT, SHIFT], open_last=True)
        slide_regroup(panels.b2, ["ATG", "GCT", "TAC", "CG"], [DNA, SHIFT, SHIFT, SHIFT], open_last=True)

        self.at("3 minus 3")
        e2_3 = M("3", size=32, color=DNA)
        e2_m = M("−", size=32, color=DNA)
        e2_3b = M("3", size=32, color=DNA)
        e2_eq = M("=", size=32, color=DNA)
        e2_0 = M("0", size=32, color=DNA)
        eq2 = VGroup(e2_3, e2_m, e2_3b, e2_eq, e2_0).arrange(RIGHT, buff=0.14).move_to([-0.25, -2.95, 0])
        self.play(FadeOut(eq1), FadeIn(e2_3), run_time=0.20)
        self.play(FadeIn(e2_m), FadeIn(e2_3b), run_time=0.26)
        self.play(FadeIn(e2_eq), run_time=0.18)

        self.at("leaves 0")
        self.play(FadeIn(e2_0), run_time=0.30)

        self.at("keeping later")
        slide_regroup(panels.a1, ["ATG", "TTA", "CCG"], [DNA, DNA, DNA], open_last=False)
        slide_regroup(panels.a2, ["ATG", "GAT", "TAC", "CG"], [DNA, SHIFT, SHIFT, SHIFT], open_last=True)

        self.at("candidate")
        cand = T("knockout candidate (function?)", size=26, color=CAS9, weight=BOLD)
        cand.move_to([3.25, -2.02, 0])
        self.play(
            FadeOut(eq2),
            FadeIn(cand),
            panels.pb.animate.set_stroke(CAS9, 6),
            run_time=0.55,
        )
        self.finish()


# =============================================================================
# S11: GRADUATE — PROTEIN TEST & CONTROLS
# =============================================================================
class S11GradProtein(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Start at College for hop to Graduate
        tag = schematic_tag("schematic")

        # Main schematic protein gel/blot box
        gel_box = RoundedRectangle(corner_radius=0.16, width=5.4, height=3.8,
                                   color=TEXT, stroke_width=3,
                                   fill_color="#141925", fill_opacity=0.95).move_to([0.9, -0.55, 0])
        lane_u_x = -0.35
        lane_b_x = 2.15
        head_u = T("Unedited", size=28, color=TEXT, weight=BOLD).move_to([lane_u_x, 0.90, 0])
        head_b = T("Group B", size=28, color=TEXT, weight=BOLD).move_to([lane_b_x, 0.90, 0])
        lane_div = DashedLine([0.9, 1.15, 0], [0.9, -1.85, 0], color=REF_BAND, stroke_width=1.5)
        self.add(badge, tag, gel_box, head_u, head_b, lane_div)

        self.at("a frameshift can")
        hop_badge(self, badge, 2, 3, run_time=0.6)

        # Bent green protein from s07 beside a Group B mini cell
        b_cell = Circle(radius=0.45, color=TEXT, stroke_width=3,
                        fill_color="#1d2636", fill_opacity=0.95).move_to([4.75, 0.05, 0])
        b_cell_lab = T("Group B", size=22, color=TEXT).next_to(b_cell, UP, buff=0.12)
        c_p = np.array([4.75, -0.95, 0])
        pts = [
            c_p + 0.72 * np.array([-0.62, 0.20, 0]),
            c_p + 0.72 * np.array([-0.10, 0.44, 0]),
            c_p + 0.72 * np.array([0.55, 0.12, 0]),
            c_p + 0.72 * np.array([0.28, -0.35, 0]),
            c_p + 0.72 * np.array([-0.42, -0.28, 0]),
        ]
        bent_prot = Polygon(*pts, color=PROTEIN, stroke_width=3.5,
                            fill_color=PROTEIN, fill_opacity=0.18)
        bent_lab = T("working?", size=22, color=PROTEIN).next_to(bent_prot, DOWN, buff=0.12)
        b_side = VGroup(b_cell, b_cell_lab, bent_prot, bent_lab)
        self.play(FadeIn(b_side, scale=0.85), run_time=0.55)

        self.at("test for it")
        # Sample drops move from Unedited and Group B wells into the two lanes
        well_u = Dot([lane_u_x, 2.05, 0], radius=0.12, color=SUGAR)
        well_b = Dot([lane_b_x, 2.05, 0], radius=0.12, color=SUGAR)
        target_lab = T("target protein band", size=26, color=PROTEIN, weight=BOLD).move_to([0.9, 1.72, 0])
        self.play(FadeOut(b_side), FadeIn(well_u), FadeIn(well_b), run_time=0.30)
        self.play(
            well_u.animate.move_to([lane_u_x, 0.40, 0]).set_opacity(0.0),
            well_b.animate.move_to([lane_b_x, 0.40, 0]).set_opacity(0.0),
            run_time=0.70,
        )
        self.play(FadeIn(target_lab), run_time=0.35)

        self.at("a band means")
        band_u_t = RoundedRectangle(corner_radius=0.05, width=1.45, height=0.28,
                                    color=PROTEIN, stroke_width=2,
                                    fill_color=PROTEIN, fill_opacity=0.95).move_to([lane_u_x, -0.05, 0])
        band_def = T("band = protein detected", size=24, color=PROTEIN).move_to([0.9, -2.85, 0])
        self.play(GrowFromCenter(band_u_t), FadeIn(band_def), run_time=0.60)

        self.at("show its band")
        self.play(band_u_t.animate.scale(1.20), rate_func=there_and_back, run_time=0.55)

        self.at("b shows none")
        trace = DashedLine([lane_u_x + 0.78, -0.05, 0], [lane_b_x - 0.76, -0.05, 0],
                           color=PROTEIN, stroke_width=2.5, dash_length=0.12)
        empty_outline = DashedVMobject(
            RoundedRectangle(corner_radius=0.05, width=1.45, height=0.28,
                             color=PROTEIN, stroke_width=2.5).move_to([lane_b_x, -0.05, 0]),
            num_dashes=14,
        )
        no_band_lab = T("no band", size=27, color=TEXT).move_to([lane_b_x, -0.58, 0])
        self.play(Create(trace), Create(empty_outline), FadeIn(no_band_lab), run_time=0.60)

        self.at("all cells make")
        band_u_r = RoundedRectangle(corner_radius=0.05, width=1.45, height=0.26,
                                    color=REF_BAND, stroke_width=2,
                                    fill_color=REF_BAND, fill_opacity=0.90).move_to([lane_u_x, -1.45, 0])
        band_b_r = RoundedRectangle(corner_radius=0.05, width=1.45, height=0.26,
                                    color=REF_BAND, stroke_width=2,
                                    fill_color=REF_BAND, fill_opacity=0.90).move_to([lane_b_x, -1.45, 0])
        sample_lab = T("sample check", size=27, color=TEXT).move_to([0.9, -2.02, 0])
        self.play(GrowFromCenter(band_u_r), GrowFromCenter(band_b_r), FadeIn(sample_lab), run_time=0.60)

        self.at("matched samples")
        eq_pill = RoundedRectangle(corner_radius=0.08, width=0.52, height=0.42,
                                   color="#141925", stroke_width=0,
                                   fill_color="#141925", fill_opacity=1.0).move_to([0.9, -1.45, 0])
        eq_txt = M("=", size=34, color=CAS9, weight=BOLD).move_to([0.9, -1.45, 0])
        eq_txt.layout_ok = True
        eq_mark = VGroup(eq_pill, eq_txt)
        self.play(FadeIn(eq_mark, scale=0.7), run_time=0.40)

        valid_test = VGroup(gel_box, head_u, head_b, lane_div, target_lab,
                            band_u_t, trace, empty_outline, no_band_lab,
                            band_u_r, band_b_r, eq_mark, sample_lab)

        self.at("if either")
        # FIRST finish sliding valid_test completely left (NO overlap, NO red mark in left panel)
        self.play(
            FadeOut(band_def),
            valid_test.animate.scale(0.84).move_to([-3.25, -0.55, 0]),
            run_time=0.40,
        )

        # THEN enter the separate "failed control" panel on the right with a wide gap
        fc_box = RoundedRectangle(corner_radius=0.16, width=5.1, height=3.8,
                                  color=CAUTION, stroke_width=3,
                                  fill_color="#1c1519", fill_opacity=0.95).move_to([3.25, -0.55, 0])
        fc_head = T("failed control", size=28, color=CAUTION, weight=BOLD).move_to([3.25, 1.72, 0])
        fc_u_lbl = T("Unedited", size=24, color=TEXT).move_to([2.05, 0.90, 0])
        fc_b_lbl = T("Group B", size=24, color=TEXT).move_to([4.45, 0.90, 0])
        fc_u_r = RoundedRectangle(corner_radius=0.05, width=1.35, height=0.24,
                                  color=REF_BAND, stroke_width=2,
                                  fill_color=REF_BAND, fill_opacity=0.90).move_to([2.05, -1.45, 0])
        fc_b_r = RoundedRectangle(corner_radius=0.05, width=1.35, height=0.24,
                                  color=REF_BAND, stroke_width=2,
                                  fill_color=REF_BAND, fill_opacity=0.90).move_to([4.45, -1.45, 0])
        fc_miss_u = DashedVMobject(
            RoundedRectangle(corner_radius=0.05, width=1.35, height=0.26,
                             color=CAUTION, stroke_width=2.5).move_to([2.05, -0.05, 0]),
            num_dashes=14,
        )
        fc_ex1 = T("example 1: missing green", size=22, color=CAUTION).move_to([3.25, -2.02, 0])
        proves = T("proves nothing", size=28, color=CAUTION, weight=BOLD).move_to([3.25, -2.85, 0])
        self.play(
            FadeIn(fc_box), FadeIn(fc_head), FadeIn(fc_u_lbl), FadeIn(fc_b_lbl),
            FadeIn(fc_u_r), FadeIn(fc_b_r), Create(fc_miss_u),
            FadeIn(fc_ex1), FadeIn(proves),
            run_time=0.35,
        )
        # Hold example 1 + "proves nothing" so both are clearly readable
        self.wait(1.15)

        # Example 2: B missing its gray sample-check band (keep "proves nothing" visible)
        fc_u_t = RoundedRectangle(corner_radius=0.05, width=1.35, height=0.26,
                                  color=PROTEIN, stroke_width=2,
                                  fill_color=PROTEIN, fill_opacity=0.95).move_to([2.05, -0.05, 0])
        fc_miss_b = DashedVMobject(
            RoundedRectangle(corner_radius=0.05, width=1.35, height=0.24,
                             color=CAUTION, stroke_width=2.5).move_to([4.45, -1.45, 0]),
            num_dashes=14,
        )
        fc_ex2 = T("example 2: missing gray", size=22, color=CAUTION).move_to([3.25, -2.02, 0])
        self.play(
            FadeOut(fc_miss_u), FadeIn(fc_u_t),
            FadeOut(fc_b_r), Create(fc_miss_b),
            swap(fc_ex1, fc_ex2, run_time=0.30),
            run_time=0.35,
        )

        self.at("proves nothing")
        self.play(proves.animate.scale(1.14), rate_func=there_and_back, run_time=0.40)
        self.wait(0.30)

        fc_panel = VGroup(fc_box, fc_head, fc_u_lbl, fc_b_lbl, fc_u_r, fc_u_t,
                          fc_miss_b, fc_ex2, proves)
        self.play(FadeOut(fc_panel), run_time=0.25)
        self.play(
            valid_test.animate.scale(1.0 / 0.84).move_to([0.9, -0.55, 0]),
            run_time=0.35,
        )
        self.finish()


# =============================================================================
# S12: GRADUATE — CELL GROWTH TEST & SECOND GUIDE
# =============================================================================
def _cell_slots(center, radius, max_cells=16, cell_r=0.14):
    """Deterministic non-overlapping cell positions inside a well (golden-angle spiral)."""
    c = np.array(center, dtype=float)
    slots = []
    # First 4 cells neatly placed symmetrically around center
    for k in range(4):
        ang = PI / 4 + k * (PI / 2)
        slots.append(c + (radius * 0.36) * np.array([np.cos(ang), np.sin(ang), 0]))
    # Remaining 12 cells evenly spaced on an outer ring
    for k in range(max_cells - 4):
        ang = 0.25 + k * (TAU / (max_cells - 4))
        r = radius * (0.72 if k % 2 == 0 else 0.78)
        slots.append(c + r * np.array([np.cos(ang), np.sin(ang), 0]))
    return slots


def make_growth_well(center, radius, label, period, timer_tr, color=TEXT, seed=7,
                     cell_r=0.14, max_cells=16):
    """Schematic circular well whose cells divide on a shared timer (computed: 4 * 2^(t/period))."""
    c = np.array(center, dtype=float)
    rim = Circle(radius=radius, color=TEXT, stroke_width=3.5,
                 fill_color="#161b26", fill_opacity=0.95).move_to(c)
    inner = Circle(radius=radius * 0.93, color=TEXT, stroke_width=1.2).move_to(c)
    inner.set_opacity(0.32)
    lab = T(label, size=24, color=color, weight=BOLD).move_to([c[0], c[1] + radius + 0.32, 0])

    slots = _cell_slots(c, radius * 0.88, max_cells=max_cells, cell_r=cell_r)
    cells = VGroup()
    for pos in slots:
        cell = Circle(radius=cell_r, color=TEXT, stroke_width=2.0,
                      fill_color="#1f2c3e", fill_opacity=0.95).move_to(pos)
        gene = Line(pos + LEFT * (cell_r * 0.44), pos + RIGHT * (cell_r * 0.44),
                    color=DNA, stroke_width=3.2)
        gene.set_cap_style(CapStyleType.ROUND)
        cg = VGroup(cell, gene)
        cg.set_opacity(0.0)
        cells.add(cg)

    def update_cells(mob):
        t = max(0.0, timer_tr.get_value())
        n = min(max_cells, int(4 * (2.0 ** (t / period))))
        for i, cg in enumerate(mob):
            if i < n:
                cg.set_opacity(1.0)
            else:
                cg.set_opacity(0.0)

    cells.add_updater(update_cells)
    update_cells(cells)
    cells.layout_ok = True

    g = VGroup(rim, inner, cells, lab)
    g.cells = cells
    g.rim = rim
    g.lab = lab
    g.period = period
    return g


def make_shared_timer(center, timer_tr, t_max=2.0, label_side="left"):
    """Compact dial clock driven by timer_tr."""
    c = np.array(center, dtype=float)
    r = 0.36
    face = Circle(radius=r, color=CAS9, stroke_width=3.2,
                  fill_color="#1a2030", fill_opacity=0.96).move_to(c)
    ticks = VGroup(*[
        Line(c + (r * 0.78) * np.array([np.cos(a), np.sin(a), 0]),
             c + (r * 0.96) * np.array([np.cos(a), np.sin(a), 0]),
             color=CAS9, stroke_width=2)
        for a in np.linspace(0, TAU, 8, endpoint=False)
    ])
    hand = always_redraw(lambda: Line(
        c,
        c + (r * 0.70) * np.array([
            np.cos(PI / 2 - TAU * (timer_tr.get_value() / t_max)),
            np.sin(PI / 2 - TAU * (timer_tr.get_value() / t_max)),
            0,
        ]),
        color=CAS9, stroke_width=3.2,
    ))
    side = RIGHT if label_side == "right" else LEFT
    lbl = T("shared timer", size=22, color=CAS9, weight=BOLD).next_to(face, side, buff=0.18)
    g = VGroup(face, ticks, hand, lbl)
    return g


class S12GradFunction(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = schematic_tag("schematic")

        # Shared timer: t from 0.0 to 2.0
        # Unedited doubles every 1.0 unit -> 4, 8, 16
        # Group B / Guide 2 double every 1.6 units -> 4, ..., 9
        t_max = 2.0
        max_cells = 16
        bar_base_y = -1.05
        bar_max_h = 1.92
        bar_w = 0.68

        timer_tr = ValueTracker(0.0)
        well_u = make_growth_well([-3.35, 0.25, 0], 1.38, "Unedited", 1.0, timer_tr,
                                  color=TEXT, cell_r=0.16, max_cells=max_cells)
        well_b = make_growth_well([0.25, 0.25, 0], 1.38, "Group B", 1.6, timer_tr,
                                  color=DNA, cell_r=0.16, max_cells=max_cells)
        clock = make_shared_timer([-1.45, 2.52, 0], timer_tr, t_max=t_max, label_side="right")

        # Two growing count bars labeled 'cells (schematic)'
        bars_title = T("cells (schematic)", size=22, color=TEXT, weight=BOLD).move_to([4.15, 1.55, 0])
        base_line = Line([3.05, bar_base_y, 0], [5.25, bar_base_y, 0], color=TEXT, stroke_width=2.5)
        bx_u, bx_b = 3.58, 4.72

        def _count(period):
            return min(max_cells, int(4 * (2.0 ** (max(0.0, timer_tr.get_value()) / period))))

        def _bar_rect(x, count, color):
            h = max(0.06, bar_max_h * (count / max_cells))
            return Rectangle(
                width=bar_w, height=h,
                color=color, stroke_width=1.5,
                fill_color=color, fill_opacity=0.86,
            ).move_to([x, bar_base_y + h / 2, 0])

        bar_u = always_redraw(lambda: _bar_rect(bx_u, _count(1.0), TEXT))
        bar_b = always_redraw(lambda: _bar_rect(bx_b, _count(1.6), DNA))
        num_u = always_redraw(lambda: M(str(_count(1.0)), size=24, color=TEXT, weight=BOLD).move_to(
            [bx_u, bar_base_y + bar_max_h * (_count(1.0) / max_cells) + 0.26, 0]
        ))
        num_b = always_redraw(lambda: M(str(_count(1.6)), size=24, color=DNA, weight=BOLD).move_to(
            [bx_b, bar_base_y + bar_max_h * (_count(1.6) / max_cells) + 0.26, 0]
        ))
        lbl_u = T("U", size=24, color=TEXT, weight=BOLD).move_to([bx_u, bar_base_y - 0.30, 0])
        lbl_b = T("B", size=24, color=DNA, weight=BOLD).move_to([bx_b, bar_base_y - 0.30, 0])
        bars_grp = VGroup(bars_title, base_line, bar_u, bar_b, num_u, num_b, lbl_u, lbl_b)

        self.add(badge, tag, well_u, well_b, clock, bars_grp)

        # On 'multiplies', run shared timer so Unedited -> 16, Group B -> 9
        self.at("multiplies")
        self.play(
            timer_tr.animate.set_value(t_max),
            run_time=3.1,
            rate_func=linear,
        )

        # Clear updaters before fading wells out
        well_u.cells.clear_updaters()
        well_b.cells.clear_updaters()

        # On 'unintended edits', replace wells briefly with neutral DNA strip:
        # TEAL target edit + distant second change marked with RED caution badge
        self.at("unintended edits")
        self.play(FadeOut(well_u), FadeOut(well_b), FadeOut(clock), FadeOut(bars_grp), run_time=0.40)

        left_seg = make_duplex(center=[-2.85, -0.15, 0], length=4.2, gap=0.38, color=DNA,
                               stroke=6, notch=0.28, continuation=False)
        tgt_notch = RoundedRectangle(corner_radius=0.05, width=0.58, height=0.52,
                                     color=DNA, stroke_width=2.5,
                                     fill_color=BG, fill_opacity=0.95).move_to([-2.85, -0.15, 0])
        tgt_lab = T("target edit", size=24, color=DNA, weight=BOLD).move_to([-2.85, 0.72, 0])
        mid_break = M("…", size=44, color=DNA).move_to([-0.25, -0.15, 0])
        right_seg = make_duplex(center=[2.35, -0.15, 0], length=4.2, gap=0.38, color=DNA,
                                stroke=6, continuation=False)
        badge_1 = VGroup(
            Line([2.65, 0.04, 0], [2.65, 0.34, 0], color=CAUTION, stroke_width=3.5),
            Circle(radius=0.28, color=CAUTION, stroke_width=3.5,
                   fill_color=CAUTION, fill_opacity=0.22).move_to([2.65, 0.62, 0]),
            T("!", size=26, color=CAUTION, weight=BOLD).move_to([2.65, 0.62, 0]),
        )
        off_lab = T("unintended edit", size=24, color=CAUTION, weight=BOLD).move_to([2.65, 1.25, 0])
        self.play(
            FadeIn(left_seg), FadeIn(tgt_notch), FadeIn(tgt_lab),
            FadeIn(mid_break), FadeIn(right_seg),
            FadeIn(badge_1), FadeIn(off_lab),
            run_time=0.55,
        )

        # On 'second guide', show a different ORANGE guide on a fresh, uncut TEAL strip (no red badge)
        self.at("second guide")
        fresh_strip = make_duplex(center=[0.0, -0.15, 0], length=8.8, gap=0.38, color=DNA,
                                  stroke=6, continuation=True)
        guide2 = make_guide_ribbon(center=[-1.05, -0.62, 0], width=2.2, color=GUIDE, ticks_up=True)
        g2_lab = T("Guide 2 (new site)", size=26, color=GUIDE, weight=BOLD).move_to([-1.05, -1.42, 0])
        self.play(
            FadeOut(left_seg), FadeOut(tgt_notch), FadeOut(tgt_lab),
            FadeOut(mid_break), FadeOut(right_seg),
            FadeOut(badge_1), FadeOut(off_lab),
            FadeIn(fresh_strip), FadeIn(guide2), FadeIn(g2_lab),
            run_time=0.55,
        )

        # On 'matching slowdown', show 3 wells (Unedited=16, Group B=9, Guide 2 starts at 4 -> 9)
        # and solid count bars where Guide 2 ends level with B!
        self.at("matching slowdown")
        self.play(FadeOut(fresh_strip), FadeOut(guide2), FadeOut(g2_lab), run_time=0.35)

        t_fixed = ValueTracker(t_max)  # Unedited & Group B stay settled at 16 & 9
        t_g2 = ValueTracker(0.0)       # Guide 2 starts from 4 cells and grows on shared timer

        w_u2 = make_growth_well([-4.35, 0.35, 0], 1.08, "Unedited", 1.0, t_fixed,
                                color=TEXT, cell_r=0.125, max_cells=max_cells)
        w_b2 = make_growth_well([-1.75, 0.35, 0], 1.08, "Group B", 1.6, t_fixed,
                                color=DNA, cell_r=0.125, max_cells=max_cells)
        w_g2 = make_growth_well([0.85, 0.35, 0], 1.08, "Guide 2", 1.6, t_g2,
                                color=GUIDE, cell_r=0.125, max_cells=max_cells)
        clock2 = make_shared_timer([0.85, 2.52, 0], t_g2, t_max=t_max, label_side="left")

        b3_title = T("cells (schematic)", size=22, color=TEXT, weight=BOLD).move_to([4.15, 1.55, 0])
        b3_base = Line([2.62, bar_base_y, 0], [5.68, bar_base_y, 0], color=TEXT, stroke_width=2.5)
        x3_u, x3_b, x3_g = 3.12, 4.15, 5.18
        bw3 = 0.62

        def _bar3(x, count, color):
            h = max(0.06, bar_max_h * (count / max_cells))
            return Rectangle(
                width=bw3, height=h,
                color=color, stroke_width=1.5,
                fill_color=color, fill_opacity=0.86,
            ).move_to([x, bar_base_y + h / 2, 0])

        bu3 = _bar3(x3_u, 16, TEXT)
        bb3 = _bar3(x3_b, 9, DNA)
        bg3 = always_redraw(lambda: _bar3(
            x3_g, min(max_cells, int(4 * (2.0 ** (max(0.0, t_g2.get_value()) / 1.6)))), GUIDE
        ))
        nu3 = M("16", size=22, color=TEXT, weight=BOLD).move_to([x3_u, bar_base_y + bar_max_h + 0.24, 0])
        nb3 = M("9", size=22, color=DNA, weight=BOLD).move_to([x3_b, bar_base_y + bar_max_h * (9 / 16) + 0.24, 0])
        ng3 = always_redraw(lambda: M(
            str(min(max_cells, int(4 * (2.0 ** (max(0.0, t_g2.get_value()) / 1.6))))),
            size=22, color=GUIDE, weight=BOLD,
        ).move_to([
            x3_g,
            bar_base_y + bar_max_h * (min(max_cells, int(4 * (2.0 ** (max(0.0, t_g2.get_value()) / 1.6)))) / 16) + 0.24,
            0,
        ]))
        lu3 = T("U", size=22, color=TEXT, weight=BOLD).move_to([x3_u, bar_base_y - 0.28, 0])
        lb3 = T("B", size=22, color=DNA, weight=BOLD).move_to([x3_b, bar_base_y - 0.28, 0])
        lg3 = T("G2", size=22, color=GUIDE, weight=BOLD).move_to([x3_g, bar_base_y - 0.28, 0])

        level_line = DashedLine(
            [x3_b - 0.35, bar_base_y + bar_max_h * (9 / 16), 0],
            [x3_g + 0.35, bar_base_y + bar_max_h * (9 / 16), 0],
            color=CAS9, stroke_width=2.2, dash_length=0.09,
        )
        same_lab = T("same gene, same effect", size=24, color=CAS9, weight=BOLD).move_to(
            [-1.75, -1.42, 0]
        )

        self.play(
            FadeIn(w_u2), FadeIn(w_b2), FadeIn(w_g2), FadeIn(clock2),
            FadeIn(b3_title), FadeIn(b3_base),
            FadeIn(bu3), FadeIn(bb3), FadeIn(bg3),
            FadeIn(nu3), FadeIn(nb3), FadeIn(ng3),
            FadeIn(lu3), FadeIn(lb3), FadeIn(lg3),
            run_time=0.45,
        )
        self.play(t_g2.animate.set_value(t_max), run_time=2.5, rate_func=linear)
        self.play(Create(level_line), FadeIn(same_lab), run_time=0.50)

        # On 'no slowdown leaves doubt', add a small SEPARATE dashed inset showing
        # the alternative outcome: dashed 'if Guide 2 grew normally' bar level with Unedited
        self.at("no slowdown leaves doubt")
        inset_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.14, width=5.35, height=1.54,
                             color=CAUTION, stroke_width=2.5).move_to([3.32, -2.36, 0]),
            num_dashes=36,
        )
        alt_base = Line([0.92, -2.90, 0], [2.26, -2.90, 0], color=TEXT, stroke_width=1.8)
        alt_u = Rectangle(width=0.40, height=0.88, color=TEXT, stroke_width=1.2,
                          fill_color=TEXT, fill_opacity=0.72).move_to([1.26, -2.90 + 0.44, 0])
        alt_g2 = DashedVMobject(
            Rectangle(width=0.40, height=0.88, color=GUIDE, stroke_width=2.4).move_to([1.92, -2.90 + 0.44, 0]),
            num_dashes=16,
        )
        alt_lbl = T("if Guide 2\ngrew normally", size=22, color=TEXT).move_to([3.95, -2.14, 0])
        alt_tag = T("cause uncertain", size=22, color=CAUTION, weight=BOLD).move_to([3.95, -2.76, 0])
        self.play(
            FadeIn(inset_box), FadeIn(alt_base), FadeIn(alt_u),
            Create(alt_g2), FadeIn(alt_lbl), FadeIn(alt_tag),
            run_time=0.60,
        )
        self.finish()


# =============================================================================
# S13: GRADUATE — WHAT CRISPR UNLOCKS (quick single labelled icons, no cards)
# =============================================================================
class S13GradUnlocked(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = schematic_tag("schematic")

        # Carry s12 dish comparison from frame 1 and shrink into lower-left corner
        dish_u = make_dish(center=[-2.4, -0.15, 0], radius=1.25, cell_r=0.25, n_cells=3, seed=5)
        dish_b = make_dish(center=[1.0, -0.15, 0], radius=1.25, cell_r=0.25, n_cells=3, seed=9)
        dish_pair = VGroup(dish_u, dish_b)
        self.add(badge, tag, dish_pair)

        # Shrink dish comparison into lower-left corner so the frame is never empty
        self.play(dish_pair.animate.scale(0.36).move_to([-4.65, -2.15, 0]), run_time=0.65)

        # Icon 1: grid of small wells, each with a different teal DNA mark
        grid_wells = VGroup()
        rng_g = np.random.default_rng(19)
        for i in range(9):
            w = Circle(radius=0.26, color=TEXT, stroke_width=2.5, fill_color="#1d2838", fill_opacity=1)
            dx = rng_g.uniform(-0.10, 0.10)
            dy = rng_g.uniform(-0.08, 0.08)
            mark = Line([-0.12 + dx, dy, 0], [0.12 + dx, dy, 0], color=DNA, stroke_width=4)
            if i % 3 == 1:
                mark.set_color(SHIFT)
            elif i % 3 == 2:
                mark.rotate(0.45)
            grid_wells.add(VGroup(w, mark))
        grid_wells.arrange_in_grid(rows=3, cols=3, buff=0.16).move_to([0.65, 0.10, 0])
        lab1 = T("knockout screens", size=28, color=CAS9, weight=BOLD).next_to(grid_wells, DOWN, buff=0.35)
        icon1 = VGroup(grid_wells, lab1)

        # Icon 2: rack of embryo-culture vials + edited DNA strip (NO animal drawn!)
        vials = VGroup(
            RoundedRectangle(corner_radius=0.05, width=1.65, height=0.22,
                             color=TEXT, stroke_width=2.8, fill_color="#2d3545", fill_opacity=1).shift(DOWN * 0.44),
            *[RoundedRectangle(corner_radius=0.09, width=0.30, height=1.02,
                               color=DNA, stroke_width=2.8, fill_color=DNA, fill_opacity=0.25).move_to([dx, 0.14, 0])
              for dx in (-0.48, 0.0, 0.48)],
            make_duplex(center=[0.0, -0.82, 0], length=1.85, gap=0.22, color=DNA,
                        stroke=4, notch=0.24, continuation=False),
        ).move_to([0.65, 0.10, 0])
        lab2 = T("mutant animals", size=28, color=CAS9, weight=BOLD).next_to(vials, DOWN, buff=0.35)
        icon2 = VGroup(vials, lab2)

        # Icon 3: drug vial beside a well whose target gene is crossed out
        drug = VGroup(
            RoundedRectangle(corner_radius=0.09, width=0.68, height=1.12,
                             color=SUGAR, stroke_width=3.5, fill_color=SUGAR, fill_opacity=0.28).move_to([-0.68, 0, 0]),
            Circle(radius=0.58, color=TEXT, stroke_width=3.5, fill_color="#1f2838", fill_opacity=1).move_to([0.58, 0, 0]),
            Line([0.24, 0, 0], [0.92, 0, 0], color=DNA, stroke_width=5.5),
            Line([0.30, -0.28, 0], [0.86, 0.28, 0], color=CAUTION, stroke_width=4.5),
        ).move_to([0.65, 0.10, 0])
        lab3 = T("drug target checks", size=28, color=CAS9, weight=BOLD).next_to(drug, DOWN, buff=0.35)
        icon3 = VGroup(drug, lab3)

        self.at("genome")
        self.play(FadeIn(icon1, scale=0.72), run_time=0.45)

        self.at("mutant animals")
        self.play(FadeOut(icon1, scale=0.45), FadeIn(icon2, scale=0.72), run_time=0.45)

        self.at("drugs need")
        self.play(FadeOut(icon2, scale=0.45), FadeIn(icon3, scale=0.72), run_time=0.45)

        self.at("targets")
        # Last icon leaves and dish grows back for s14
        self.play(
            FadeOut(icon3, scale=0.45),
            dish_pair.animate.scale(1.0 / 0.36).move_to([0.35, -0.15, 0]),
            run_time=0.55,
        )
        self.finish()


# =============================================================================
# S14: CLOSE — EXPAND BADGE TO FULL HOPLADDER & FILL RUNGS ON EXACT CUES
# =============================================================================
class S14Close(SpokenScene):
    def construct(self):
        tag = schematic_tag("schematic")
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
            spacing=1.35,
            text_w=4.6,
            hex_h=0.62,
            level_size=22,
            title_size=24,
        )
        # Right-side cell-count bars from the s12 function test:
        # Unedited tall (16), Group B shorter (9), Guide 2 shorter (9, level with B)
        base_y = -2.05
        max_h = 3.05
        bw = 0.88
        xs = [1.85, 3.45, 5.05]
        specs = [
            ("Unedited", 16, TEXT),
            ("Group B", 9, DNA),
            ("Guide 2", 9, GUIDE),
        ]
        bars_title = T("cells (schematic)", size=24, color=TEXT, weight=BOLD).move_to(
            [3.45, base_y + max_h + 0.65, 0]
        )
        base_line = Line([1.12, base_y, 0], [5.78, base_y, 0], color=TEXT, stroke_width=2.5)
        bars_grp = VGroup(bars_title, base_line)
        for x, (name, cnt, col) in zip(xs, specs):
            h = max_h * (cnt / 16.0)
            bar = Rectangle(width=bw, height=h, color=col, stroke_width=1.8,
                            fill_color=col, fill_opacity=0.86).move_to([x, base_y + h / 2, 0])
            num = M(str(cnt), size=26, color=col, weight=BOLD).move_to([x, base_y + h + 0.28, 0])
            lbl = T(name, size=22, color=col, weight=BOLD).move_to([x, base_y - 0.34, 0])
            bars_grp.add(bar, num, lbl)
        level_line = DashedLine(
            [xs[1] - 0.48, base_y + max_h * (9 / 16), 0],
            [xs[2] + 0.48, base_y + max_h * (9 / 16), 0],
            color=CAS9, stroke_width=2.2, dash_length=0.10,
        )
        bars_grp.add(level_line)

        self.add(tag, lad, bars_grp)

        # EXACT cues from TASK.md
        self.at("crispr")
        self.play(FadeIn(lad.fill(0, "Cut a chosen gene")), run_time=0.75)

        self.at("changes")
        self.play(FadeIn(lad.fill(1, "Guide RNA aims the cut")), run_time=0.75)

        self.at("so")
        self.play(FadeIn(lad.fill(2, "Read both repaired copies")), run_time=0.65)

        self.at("can")
        self.play(FadeIn(lad.fill(3, "Test protein and gene function")), run_time=0.65)
        self.finish()


# =============================================================================
# S15: END CARD (standard, exact endLine from script.json)
# =============================================================================
class S15End(EndCard):
    LINE = "CRISPR-Cas9 changes DNA so experiments can reveal what a gene does."
