"""
Positional Cloning, From Trait to Gene (method-positional-cloning-ladder)

COLOUR MAP (one colour per concept for the entire film):
- TEAL   (#3FB8C0): the trait (filled pedigree symbols) and the TEAL stripe on DNA inherited
                    from the affected parent's trait-bearing chromosome copy
- GREY   (GREY):    every chromosome itself, unaffected pedigree outlines, excluded region brackets
- ORANGE (#FF862F): DNA markers and their LOD results (Marker A solid, Marker B hatched)
- PURPLE (#9A72AC): a swap (recombination crossover) or a child whose marker mismatches the trait
- GREEN  (GREEN):   the LOD 3 threshold line
- RED    (RED):     a result that challenges or weakens the case
- GOLD   (#D4A843): a candidate DNA change (always labelled 'candidate'), and level badge highlight

ONE WORLD CARRIED ACROSS SCENES:
A schematic 3-generation pedigree linked to a horizontal GREY chromosome bar with a TEAL
trait-bearing stripe. We zoom into that chromosome to watch markers, swaps, exclusion brackets,
the 4-gene narrowed interval, LOD scores for Markers A and B, prior-odds false hits, and proof checks.

SCENE-BY-SCENE: WHAT CHANGES (AND WHAT IT IS COMPUTED FROM):
- s00_g7_hook:       Pedigree symbols fill TEAL generation by generation; dense gene ticks appear on
                     4 chromosome bars; a '?' chip scans continuously along the bars with a ValueTracker.
- s01_title:         Standard TitleCard (silent 2.0 s).
- s02_g7_address:    Pedigree slides to upper-left; a street-map grid zooms in 3 steps (town -> street
                     -> 4 unmarked houses under '?'); the block morphs onto a dashed bracket on the
                     chromosome bar holding 4 gene boxes as a TEAL stripe runs down the pedigree.
- s03_hs_linkage:    Hex hops Grade 7 -> High school. 5 ORANGE ticks mark two homologs; each replicates
                     into sister chromatids; non-sister chromatids cross with a PURPLE spark and swap
                     distal segments; the recombinant chromatid descends to an affected child.
- s04_hs_narrow:     Two affected relatives' swapped chromosomes place left and right dashed exclusion
                     brackets onto a separate search map; the remaining narrow interval opens to 4 gene
                     boxes; a GOLD candidate mutation tick appears in gene 2.
- s05_hs_uses:       Narrowed interval holds left while 3 small icons replace each other in turn:
                     pedigree ('medical geneticist'), wheat + bar ('plant breeder'), tree + bar
                     ('evolutionary biologist'), then clear.
- s06_col_lod:       Hex hops High school -> College. Formula builds step by step into
                     LOD = log₁₀(linked likelihood / unlinked likelihood), then slides up as a vertical
                     LOD score scale appears with GREEN dashed line at 3 = 1,000 : 1.
- s07_col_predict:   Parent's two copies show solid A and hatched B markers; coin 1/2 chip appears;
                     replaced by two rows of 10 child slots filling left to right (A: 10 match,
                     B: 9 match + 1 PURPLE mismatch); question card enters.
- s08_pause:         PredictPause (4.5 s silent) holding rows, GREEN 3 line and question card.
- s09_col_answer:    Arithmetic computes (1/2)¹⁰ -> 1 ÷ (1/2)¹⁰ = 2¹⁰ = 1,024 -> log₁₀(1,024) = 3.01.
                     Marker A bar rises via ValueTracker to 3.01 with matching live readout; Marker B
                     mismatch pulses and hatched bar rises to computed 1.60 (0.9⁹×0.1 ÷ 0.5¹⁰) with no numeral.
- s10_grad_falsehit: Hex hops College -> Graduate. Scattered markers on 6 bars show 50 : 1 against and
                     1,000 ÷ 50 = 20 : 1 for linkage. Replaced by a computed LOD Plot: hook family peak
                     above 3; independent family repeats peak ('supports linkage'), then flattens
                     ('case weakens' in RED).
- s11_grad_proof:    Exact s04 narrowed interval stays anchored on top. Underneath in turn: (1) 3 small
                     pedigrees point to different GOLD ticks in gene 2; (2) unaffected relative with
                     GOLD change flashes RED ('model challenged'); (3) normal vs changed protein bar
                     drops to 0.35 ('supports candidate') then rises to 1.0 ('uncertain').
- s12_grad_enabled:  Candidate gene leads into 3 quick icons replacing each other: chromosome repeat
                     block ('Huntington disease gene'), receptor ('immune sensor TLR4'), channel
                     ('pain sodium channel'), then clear.
- s13_close:         Corner badge grows into full HopLadder at left (here=3); each rung's title fills
                     on its cue while the pedigree and narrowed 4-gene interval with GOLD candidate
                     sit at right.
- s14_end:           Standard EndCard (silent 3.5 s).
"""
from bp_parts import *
from bp_ladder import HopLadder

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ shared helpers
def _hatched_rect(width, height, color=ORANGE, fill_opacity=0.22, stroke_width=2.5, spacing=0.14):
    """A rectangle filled with diagonal hatch lines (Marker B)."""
    rect = Rectangle(
        width=width, height=height,
        stroke_color=color, stroke_width=stroke_width,
        fill_color=color, fill_opacity=fill_opacity,
    )
    hatch = VGroup()
    x0, x1 = -width / 2, width / 2
    y0, y1 = -height / 2, height / 2
    diag = np.arange(-height - width, width + height, spacing)
    for d in diag:
        pts = []
        # line: x - y = d
        y_l = x0 - d
        if y0 <= y_l <= y1:
            pts.append(np.array([x0, y_l, 0.0]))
        y_r = x1 - d
        if y0 <= y_r <= y1:
            pts.append(np.array([x1, y_r, 0.0]))
        x_b = y0 + d
        if x0 < x_b < x1:
            pts.append(np.array([x_b, y0, 0.0]))
        x_t = y1 + d
        if x0 < x_t < x1:
            pts.append(np.array([x_t, y1, 0.0]))
        if len(pts) >= 2:
            ln = Line(pts[0], pts[1], stroke_color=color, stroke_width=1.6, stroke_opacity=0.9)
            hatch.add(ln)
    g = VGroup(rect, hatch)
    g.rect = rect
    g.hatch = hatch
    return g


def level_badge(level_index=0):
    """Standard corner level badge inside x -6.3..-3.6, y 1.7..3.5.
    Mini HopLadder (TEXT rails/rungs, GOLD current rung, Hex standing on it) + GOLD bold 32 pt level name.
    """
    n = 4
    lx = -5.85
    half = 0.24
    y_bot = 1.88
    step = 0.34  # rungs at 1.88, 2.22, 2.56, 2.90; Hex stands up to ~3.45

    rails = VGroup(*[
        Line([lx + s * half, y_bot - 0.12, 0], [lx + s * half, y_bot + 3 * step + 0.50, 0],
             color=TEXT, stroke_width=3.0)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([lx - half, y_bot + i * step, 0], [lx + half, y_bot + i * step, 0],
             color=TEXT, stroke_width=4.0)
        for i in range(n)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line([lx - half * 0.85, y_bot + level_index * step, 0],
                     [lx + half * 0.85, y_bot + level_index * step, 0],
                     color=GOLD, stroke_width=4.5)
    gold_rung.layout_ok = True

    hexm = hex_mascot(height=0.46)
    hexm.layout_ok = True
    hexm.move_to([lx, y_bot + level_index * step + hexm.height / 2 + 0.04, 0])
    hexm.set_z_index(3)
    gold_rung.set_z_index(2)

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    # Keep badge compact inside x -6.3..-3.6
    if label.width > 1.85:
        label.scale(1.85 / label.width)
    label.move_to([lx + half + 0.16, y_bot + 1.5 * step + 0.05, 0], aligned_edge=LEFT)

    badge = VGroup(rails, rungs, gold_rung, hexm, label)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold = gold_rung
    badge.hex = hexm
    badge.label = label
    badge.level_index = level_index
    badge.lx = lx
    badge.y_bot = y_bot
    badge.step = step
    badge.half = half
    return badge


def hop_badge(scene, badge, new_index, run_time=0.6):
    """Animate Hex hopping up one rung, gold rung moving, level name swapping, subtle scale pulse."""
    target_y = badge.y_bot + new_index * badge.step
    stand_pos = np.array([badge.lx, target_y + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[new_index], size=32, color=GOLD, weight=BOLD)
    if new_label.width > 1.85:
        new_label.scale(1.85 / new_label.width)
    new_label.move_to([badge.lx + badge.half + 0.16, badge.y_bot + 1.5 * badge.step + 0.05, 0],
                      aligned_edge=LEFT)
    old_label = badge.label

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(stand_pos),
        badge.gold.animate.move_to([badge.lx, target_y, 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.submobjects[4] = new_label
    badge.label = new_label
    badge.level_index = new_index
    scene.play(badge.animate.scale(1.12), rate_func=there_and_back, run_time=0.22)


def build_pedigree(scale=1.0):
    """Schematic 3-generation pedigree (squares=males, circles=females, no people/faces).
    Returns VGroup with .gen1, .gen2, .gen3, .affected_syms, .unaffected_syms, .lines.
    """
    r = 0.24
    # Positions in local coords
    g1_l = np.array([-1.0, 1.35, 0])
    g1_r = np.array([1.0, 1.35, 0])

    g2_xs = [-1.8, -0.6, 0.6, 1.8]
    g2_y = 0.0
    g3_xs = [-2.25, -1.35, -0.1, 0.6, 1.35, 2.25]
    g3_y = -1.35

    def sym(kind, pos, affected=False):
        if kind == "sq":
            m = Square(side_length=r * 1.9, stroke_color=GREY, stroke_width=3,
                       fill_color=BG, fill_opacity=1.0)
        else:
            m = Circle(radius=r, stroke_color=GREY, stroke_width=3,
                       fill_color=BG, fill_opacity=1.0)
        m.move_to(pos)
        m.is_affected = affected
        return m

    # Gen I: affected square + unaffected circle
    p1 = sym("sq", g1_l, True)
    p2 = sym("ci", g1_r, False)
    gen1 = VGroup(p1, p2)

    # Gen II: 4 children (c0 affected ci, c1 unaffected sq, c2 affected sq, c3 unaffected ci)
    c0 = sym("ci", [g2_xs[0], g2_y, 0], True)
    c1 = sym("sq", [g2_xs[1], g2_y, 0], False)
    c2 = sym("sq", [g2_xs[2], g2_y, 0], True)
    c3 = sym("ci", [g2_xs[3], g2_y, 0], False)
    gen2 = VGroup(c0, c1, c2, c3)

    # Gen III: 2 from c0 (1 affected, 1 unaff), 4 from c2 (2 affected, 2 unaff)
    gc0 = sym("sq", [g3_xs[0], g3_y, 0], True)
    gc1 = sym("ci", [g3_xs[1], g3_y, 0], False)
    gc2 = sym("ci", [g3_xs[2], g3_y, 0], False)
    gc3 = sym("sq", [g3_xs[3], g3_y, 0], True)
    gc4 = sym("ci", [g3_xs[4], g3_y, 0], True)
    gc5 = sym("sq", [g3_xs[5], g3_y, 0], False)
    gen3 = VGroup(gc0, gc1, gc2, gc3, gc4, gc5)

    lines = VGroup()
    # Gen I marriage + drop to Gen II bar
    lines.add(Line(p1.get_right(), p2.get_left(), color=GREY, stroke_width=2.5))
    mid1 = np.array([0, g1_l[1], 0])
    g2_bar_y = 0.68
    lines.add(Line(mid1, [0, g2_bar_y, 0], color=GREY, stroke_width=2.5))
    lines.add(Line([g2_xs[0], g2_bar_y, 0], [g2_xs[3], g2_bar_y, 0], color=GREY, stroke_width=2.5))
    for c in gen2:
        lines.add(Line([c.get_center()[0], g2_bar_y, 0], c.get_top(), color=GREY, stroke_width=2.5))

    # Drop from c0 to gc0, gc1
    g3_bar_y = -0.68
    lines.add(Line(c0.get_bottom(), [g2_xs[0], g3_bar_y, 0], color=GREY, stroke_width=2.5))
    lines.add(Line([g3_xs[0], g3_bar_y, 0], [g3_xs[1], g3_bar_y, 0], color=GREY, stroke_width=2.5))
    for g in (gc0, gc1):
        lines.add(Line([g.get_center()[0], g3_bar_y, 0], g.get_top(), color=GREY, stroke_width=2.5))

    # Drop from c2 to gc2..gc5
    lines.add(Line(c2.get_bottom(), [g2_xs[2], g3_bar_y, 0], color=GREY, stroke_width=2.5))
    lines.add(Line([g3_xs[2], g3_bar_y, 0], [g3_xs[5], g3_bar_y, 0], color=GREY, stroke_width=2.5))
    for g in (gc2, gc3, gc4, gc5):
        lines.add(Line([g.get_center()[0], g3_bar_y, 0], g.get_top(), color=GREY, stroke_width=2.5))

    ped = VGroup(lines, gen1, gen2, gen3)
    ped.lines = lines
    ped.gen1 = gen1
    ped.gen2 = gen2
    ped.gen3 = gen3
    ped.affected_gens = [
        VGroup(p1),
        VGroup(c0, c2),
        VGroup(gc0, gc3, gc4),
    ]
    ped.unaffected_syms = VGroup(p2, c1, c3, gc1, gc2, gc5)
    ped.scale(scale)
    return ped


def fill_pedigree_affected(ped):
    """Fill affected symbols TEAL instantly (used when carrying the pedigree into later scenes)."""
    for grp in ped.affected_gens:
        for s in grp:
            s.set_fill(TEAL, opacity=0.92).set_stroke(TEAL, width=3)
    return ped


def build_gene_boxes(center=ORIGIN, box_w=1.05, box_h=0.58, gap=0.45, candidate_idx=1, show_candidate=True):
    """The 4-gene narrowed interval shared across s04, s05, s11, s13."""
    n = 4
    total_w = n * box_w + (n - 1) * gap
    backbone = Line(
        np.array([-total_w / 2 - 0.35, 0, 0]),
        np.array([total_w / 2 + 0.35, 0, 0]),
        color=GREY, stroke_width=5,
    )
    boxes = VGroup()
    for i in range(n):
        b = RoundedRectangle(
            corner_radius=0.08, width=box_w, height=box_h,
            stroke_color=GREY, stroke_width=3,
            fill_color=GREY, fill_opacity=0.22,
        )
        b.move_to([-total_w / 2 + box_w / 2 + i * (box_w + gap), 0, 0])
        boxes.add(b)

    grp = VGroup(backbone, boxes)
    grp.backbone = backbone
    grp.boxes = boxes
    grp.tick = None
    if show_candidate:
        bx = boxes[candidate_idx].get_center()[0]
        tick = Line([bx, -box_h / 2 - 0.08, 0], [bx, box_h / 2 + 0.08, 0], color=GOLD, stroke_width=6)
        grp.add(tick)
        grp.tick = tick
    grp.move_to(center)
    return grp


def dashed_bracket(x_left, x_right, y, height=0.28, color=GREY, side=1):
    """A dashed exclusion bracket (side=+1 bends up, -1 bends down)."""
    dy = side * height
    a = DashedLine([x_left, y, 0], [x_left, y + dy, 0], color=color, stroke_width=3, dash_length=0.08)
    b = DashedLine([x_left, y + dy, 0], [x_right, y + dy, 0], color=color, stroke_width=3, dash_length=0.12)
    c = DashedLine([x_right, y + dy, 0], [x_right, y, 0], color=color, stroke_width=3, dash_length=0.08)
    return VGroup(a, b, c)


def mini_pedigree_icon(color=TEAL, scale=0.35):
    """Small schematic pedigree icon (no people/faces)."""
    sq = Square(side_length=0.45, color=color, stroke_width=3, fill_color=color, fill_opacity=0.85).move_to([-0.42, 0.36, 0])
    ci = Circle(radius=0.23, color=GREY, stroke_width=3, fill_color=BG, fill_opacity=1.0).move_to([0.42, 0.36, 0])
    c1 = Circle(radius=0.23, color=color, stroke_width=3, fill_color=color, fill_opacity=0.85).move_to([-0.36, -0.36, 0])
    c2 = Square(side_length=0.45, color=GREY, stroke_width=3, fill_color=BG, fill_opacity=1.0).move_to([0.36, -0.36, 0])
    ln = VGroup(
        Line(sq.get_right(), ci.get_left(), color=GREY, stroke_width=2.5),
        Line([0, 0.36, 0], [0, 0.0, 0], color=GREY, stroke_width=2.5),
        Line([-0.36, 0.0, 0], [0.36, 0.0, 0], color=GREY, stroke_width=2.5),
        Line([-0.36, 0.0, 0], c1.get_top(), color=GREY, stroke_width=2.5),
        Line([0.36, 0.0, 0], c2.get_top(), color=GREY, stroke_width=2.5),
    )
    return VGroup(ln, sq, ci, c1, c2).scale(scale)


def lod_score_scale(x=3.5, y0=-2.0, y1=2.0, y_max=3.8):
    """Vertical LOD score scale with GREEN dashed line at 3 = 1,000 : 1 and NO other numerals."""
    def y_of(val):
        return y0 + (val / y_max) * (y1 - y0)

    axis = Line([x, y0, 0], [x, y1, 0], color=TEXT, stroke_width=3.5)
    base = Line([x - 0.15, y0, 0], [x + 2.3, y0, 0], color=GREY, stroke_width=2.5)
    y_title = T("LOD", size=28, color=TEXT, weight=BOLD).next_to([x, y1, 0], UP, buff=0.16)

    y3 = y_of(3.0)
    thresh = DashedLine([x - 0.08, y3, 0], [x + 2.3, y3, 0], color=GREEN, stroke_width=3.5, dash_length=0.12)
    t_lab = T("3 = 1,000 : 1", size=26, color=GREEN, weight=BOLD).next_to(thresh, UP, buff=0.10).align_to(thresh, RIGHT)

    g = VGroup(axis, base, y_title, thresh, t_lab)
    g.y_of = y_of
    g.axis_x = x
    g.y0 = y0
    g.y1 = y1
    g.thresh = thresh
    g.t_lab = t_lab
    return g


def build_child_rows(x_left=-5.8, y_a=0.35, y_b=-0.95, slot_w=0.52, slot_h=0.56, gap=0.14):
    """Two rows of 10 child slots for Marker A (solid ORANGE) and Marker B (hatched ORANGE + 1 PURPLE)."""
    lab_a = T("Marker A", size=28, color=ORANGE, weight=BOLD).move_to([x_left, y_a, 0], aligned_edge=LEFT)
    lab_b = T("Marker B", size=28, color=ORANGE, weight=BOLD).move_to([x_left, y_b, 0], aligned_edge=LEFT)
    start_x = x_left + 2.25

    slots_a, slots_b = VGroup(), VGroup()
    ticks_a, ticks_b = VGroup(), VGroup()
    mismatch_idx = 6

    for i in range(10):
        cx = start_x + i * (slot_w + gap)
        sa = RoundedRectangle(corner_radius=0.06, width=slot_w, height=slot_h,
                              stroke_color=GREY, stroke_width=2.2, fill_color=BG, fill_opacity=0.6).move_to([cx, y_a, 0])
        sb = RoundedRectangle(corner_radius=0.06, width=slot_w, height=slot_h,
                              stroke_color=GREY, stroke_width=2.2, fill_color=BG, fill_opacity=0.6).move_to([cx, y_b, 0])
        slots_a.add(sa)
        slots_b.add(sb)

        # Match tick for A (solid ORANGE)
        ta = Rectangle(width=slot_w * 0.72, height=slot_h * 0.72,
                       stroke_color=ORANGE, stroke_width=2.0, fill_color=ORANGE, fill_opacity=0.9).move_to(sa)
        ticks_a.add(ta)

        # Match tick for B (hatched ORANGE) except mismatch_idx (PURPLE X)
        if i == mismatch_idx:
            tb_box = Rectangle(width=slot_w * 0.72, height=slot_h * 0.72,
                               stroke_color=PURPLE, stroke_width=3.0, fill_color=PURPLE, fill_opacity=0.35).move_to(sb)
            x1 = Line(tb_box.get_corner(DL) + UR * 0.05, tb_box.get_corner(UR) + DL * 0.05, color=PURPLE, stroke_width=3.5)
            x2 = Line(tb_box.get_corner(UL) + DR * 0.05, tb_box.get_corner(DR) + UL * 0.05, color=PURPLE, stroke_width=3.5)
            tb = VGroup(tb_box, x1, x2)
        else:
            tb = _hatched_rect(slot_w * 0.72, slot_h * 0.72, color=ORANGE, fill_opacity=0.22,
                               stroke_width=2.0, spacing=0.11).move_to(sb)
        ticks_b.add(tb)

    grp = VGroup(lab_a, lab_b, slots_a, slots_b)
    grp.lab_a = lab_a
    grp.lab_b = lab_b
    grp.slots_a = slots_a
    grp.slots_b = slots_b
    grp.ticks_a = ticks_a
    grp.ticks_b = ticks_b
    grp.mismatch_idx = mismatch_idx
    return grp


# ------------------------------------------------------------------ scenes
class S00G7Hook(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(7)
        ped = build_pedigree(scale=1.08).move_to([-3.35, -0.1, 0])

        # Right half: 4 long horizontal GRAY chromosome bars crowded with dense tiny gene ticks
        chrom_bars = VGroup()
        gene_ticks = VGroup()
        ys = [1.45, 0.35, -0.75, -1.85]
        for y in ys:
            bar = RoundedRectangle(corner_radius=0.14, width=5.6, height=0.38,
                                   stroke_color=GREY, stroke_width=3.2, fill_color=GREY, fill_opacity=0.28)
            bar.move_to([3.1, y, 0])
            chrom_bars.add(bar)
            xs = np.sort(rng.uniform(-2.60, 2.60, 28))
            for gx in xs:
                tk = Line([3.1 + gx, y - 0.15, 0], [3.1 + gx, y + 0.15, 0],
                          color=TEXT, stroke_width=1.7, stroke_opacity=0.75)
                gene_ticks.add(tk)

        self.play(FadeIn(ped, shift=UP * 0.1), FadeIn(chrom_bars, shift=LEFT * 0.15), run_time=0.8)

        # Fill affected symbols TEAL generation by generation on "a feature passed down"
        self.at("a feature passed down")
        trait_lab = T("trait", size=32, color=TEAL, weight=BOLD).next_to(ped, UP, buff=0.28)
        self.play(FadeIn(trait_lab), run_time=0.4)
        for grp in ped.affected_gens:
            self.play(
                *[s.animate.set_fill(TEAL, opacity=0.92).set_stroke(TEAL, width=3) for s in grp],
                run_time=0.55,
            )

        # Dense gene ticks reveal across the chromosome bars
        self.at("dna holds thousands")
        genes_lab = T("thousands of genes", size=30, color=TEXT).next_to(chrom_bars, UP, buff=0.58)
        self.play(
            LaggedStart(*[FadeIn(t) for t in gene_ticks], lag_ratio=0.015),
            FadeIn(genes_lab),
            run_time=1.8,
        )

        # '?' chip scans cleanly ABOVE each bar (never overlapping bar outlines or ticks)
        self.at("which one causes")
        scan_t = ValueTracker(0.0)
        q_chip = chip("?", color=GOLD, size=32, pad=0.14, fill_opacity=0.28)
        ptr = Triangle(color=GOLD, fill_color=GOLD, fill_opacity=0.9).scale(0.10).rotate(PI)
        scanner = VGroup(q_chip, ptr)
        ptr.next_to(q_chip, DOWN, buff=0.02)

        def scan_pos(m):
            v = scan_t.get_value()
            idx = min(3, int(v * 4))
            local = (v * 4) - idx
            if idx % 2 == 1:
                local = 1.0 - local
            x = 0.65 + local * 4.9
            m.move_to([x, ys[idx] + 0.56, 0])

        scanner.add_updater(scan_pos)
        self.add(scanner)
        self.play(scan_t.animate.set_value(0.88), run_time=1.65, rate_func=smooth)
        scanner.remove_updater(scan_pos)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Positional Cloning, From Trait to Gene"


class S02G7Address(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge)

        # Pedigree carried from s00 + chromosome bar below
        ped = fill_pedigree_affected(build_pedigree(scale=0.68)).move_to([-4.2, -0.15, 0])
        chrom = RoundedRectangle(corner_radius=0.16, width=10.6, height=0.46,
                                 stroke_color=GREY, stroke_width=3, fill_color=GREY, fill_opacity=0.22)
        chrom.move_to([0.0, -2.25, 0])
        rng = np.random.default_rng(11)
        ticks = VGroup(*[
            Line([x, -2.42, 0], [x, -2.08, 0], color=TEXT, stroke_width=1.4, stroke_opacity=0.6)
            for x in np.sort(rng.uniform(-5.05, 5.05, 44))
        ])
        self.add(ped, chrom, ticks)

        # Label 'family linkage & positional cloning'
        self.at("family linkage")
        title_lab = T("family linkage & positional cloning", size=30, color=TEXT, weight=BOLD)
        title_lab.move_to([1.2, 2.55, 0])
        self.play(FadeIn(title_lab, shift=DOWN * 0.1), run_time=0.65)

        # Schematic street-map grid of GRAY blocks (no people)
        self.at("locating an unmarked")
        map_center = np.array([2.0, 0.25, 0])
        grid = VGroup()
        block_w, block_h, gap = 0.85, 0.56, 0.20
        for r in range(3):
            for c in range(4):
                blk = Rectangle(width=block_w, height=block_h, stroke_color=GREY, stroke_width=2.5,
                                fill_color=GREY, fill_opacity=0.16)
                blk.move_to(map_center + np.array([(c - 1.5) * (block_w + gap), (1 - r) * (block_h + gap), 0]))
                grid.add(blk)
        town_box = SurroundingRectangle(grid, color=TEXT, stroke_width=3, buff=0.18, corner_radius=0.08)
        town_lab = T("town", size=28, color=TEXT).next_to(town_box, RIGHT, buff=0.25)
        self.play(FadeIn(grid), Create(town_box), FadeIn(town_lab), run_time=0.9)

        # Zoom step 1: town
        self.at("town")
        self.play(town_box.animate.set_stroke(color=TEAL, width=5), run_time=0.35)

        # Zoom step 2: one highlighted street (middle row)
        self.at("street")
        street_blocks = VGroup(*grid[4:8])
        street_hi = SurroundingRectangle(street_blocks, color=TEAL, stroke_width=4.5, buff=0.08)
        street_lab = T("street", size=28, color=TEAL).move_to(town_lab)
        self.play(
            FadeOut(town_box),
            Create(street_hi),
            swap(town_lab, street_lab, run_time=0.35),
            run_time=0.45,
        )

        # Zoom step 3: one block of 4 identical unmarked houses with single '?'
        self.at("block")
        target_blk = grid[6]
        houses = VGroup(*[
            Square(side_length=0.62, stroke_color=GREY, stroke_width=3, fill_color=GREY, fill_opacity=0.22)
            for _ in range(4)
        ]).arrange(RIGHT, buff=0.28).move_to(map_center + DOWN * 0.15)
        block_box = SurroundingRectangle(houses, color=TEAL, stroke_width=3.5, buff=0.22, corner_radius=0.1)
        q_mark = T("?", size=42, color=GOLD, weight=BOLD).next_to(block_box, UP, buff=0.14)
        block_lab = T("block", size=28, color=TEAL).next_to(block_box, RIGHT, buff=0.28)
        self.play(
            FadeOut(grid), FadeOut(street_hi), FadeOut(street_lab),
            ReplacementTransform(target_blk.copy(), block_box),
            FadeIn(houses),
            FadeIn(q_mark),
            FadeIn(block_lab),
            run_time=0.55,
        )

        # Morph block onto chromosome bar as dashed search bracket around 4 GRAY gene boxes
        self.at("linkage which dna")
        bracket_x0, bracket_x1 = -1.75, 1.75
        search_br = dashed_bracket(bracket_x0, bracket_x1, -1.92, height=0.34, color=TEAL, side=1)
        gene_boxes = build_gene_boxes(center=[0.0, -2.25, 0], box_w=0.66, box_h=0.34, gap=0.22, show_candidate=False)
        linkage_lab = T("linkage", size=28, color=TEAL, weight=BOLD).next_to(search_br, UP, buff=0.18)
        self.play(
            FadeOut(q_mark), FadeOut(block_lab),
            FadeOut(houses),
            ReplacementTransform(block_box, search_br),
            FadeIn(gene_boxes.boxes),
            FadeIn(linkage_lab),
            run_time=1.0,
        )

        # TEAL stripe travels along that stretch and follows filled TEAL symbols down pedigree
        self.at("travels with the trait")
        stripe = Rectangle(width=bracket_x1 - bracket_x0, height=0.12,
                           stroke_width=0, fill_color=TEAL, fill_opacity=0.92)
        stripe.move_to([0.0, -2.56, 0])
        travel_dot = Dot(color=TEAL, radius=0.12)
        travel_dot.move_to(ped.affected_gens[0][0].get_center())
        self.play(GrowFromCenter(stripe), FadeIn(travel_dot), run_time=0.45)
        for gen_idx in (1, 2):
            target = ped.affected_gens[gen_idx][0].get_center()
            self.play(
                travel_dot.animate.move_to(target),
                *[s.animate.set_stroke(TEAL, width=5) for s in ped.affected_gens[gen_idx]],
                run_time=0.55,
            )
        self.play(FadeOut(travel_dot), run_time=0.25)
        self.finish()


class S03HsLinkage(SpokenScene):
    def construct(self):
        # Start on rung 0 so Hex hops up to High school on "here one changed"
        badge = level_badge(0)
        scope = scope_tag("schematic")
        self.add(badge, scope)

        # Parent's two homologs: top has TEAL stripe + unresolved dashed interval
        bar_w = 8.4
        bar_h = 0.34
        cx = 0.8
        y_top = 0.75
        y_bot = -0.35

        hom1 = RoundedRectangle(corner_radius=0.14, width=bar_w, height=bar_h,
                                stroke_color=GREY, stroke_width=3, fill_color=GREY, fill_opacity=0.25).move_to([cx, y_top, 0])
        stripe1 = Rectangle(width=bar_w - 0.16, height=0.11, stroke_width=0,
                            fill_color=TEAL, fill_opacity=0.92).move_to([cx, y_top + 0.11, 0])
        dash_int = dashed_bracket(cx - 1.5, cx + 0.3, y_top + 0.2, height=0.22, color=TEAL, side=1)
        int_lab = T("trait region", size=24, color=TEAL).next_to(dash_int, UP, buff=0.08)

        hom2 = RoundedRectangle(corner_radius=0.14, width=bar_w, height=bar_h,
                                stroke_color=GREY, stroke_width=3, fill_color=GREY, fill_opacity=0.25).move_to([cx, y_bot, 0])

        self.add(hom1, stripe1, dash_int, int_lab, hom2)

        # Hop to High school on first spoken phrase
        self.at("here one changed")
        hop_badge(self, badge, 1, run_time=0.6)
        self.play(stripe1.animate.set_fill(TEAL, opacity=1.0), run_time=0.45)
        self.play(Indicate(dash_int, color=TEAL, scale_factor=1.06), run_time=0.75)

        # 5 ORANGE marker ticks: solid on trait copy, hollow on other copy
        self.at("markers dna spots")
        m_xs = [cx - 3.3, cx - 1.9, cx - 0.5, cx + 1.5, cx + 3.1]
        m_solid = VGroup(*[
            Circle(radius=0.115, stroke_color=ORANGE, stroke_width=2.5, fill_color=ORANGE, fill_opacity=1.0).move_to([x, y_top, 0])
            for x in m_xs
        ])
        m_hollow = VGroup(*[
            Circle(radius=0.115, stroke_color=ORANGE, stroke_width=2.8, fill_color=BG, fill_opacity=1.0).move_to([x, y_bot, 0])
            for x in m_xs
        ])
        m_lab = T("markers", size=26, color=ORANGE, weight=BOLD).next_to(m_solid[0], UP, buff=0.42)
        self.play(
            LaggedStart(*[FadeIn(a) for a in m_solid], lag_ratio=0.14),
            LaggedStart(*[FadeIn(b) for b in m_hollow], lag_ratio=0.14),
            FadeIn(m_lab),
            run_time=1.5,
        )
        # Highlight pair-by-pair correspondence to tell copies apart
        for i in range(5):
            self.play(
                m_solid[i].animate.scale(1.22),
                m_hollow[i].animate.scale(1.22),
                rate_func=there_and_back, run_time=0.35,
            )

        # Replicate each homolog into two parallel sister chromatids
        self.at("as eggs or sperm")
        ys = [1.05, 0.55, -0.15, -0.65]
        # Top sisters (c1a, c1b) and bottom sisters (c2a, c2b)
        c1a = RoundedRectangle(corner_radius=0.11, width=bar_w, height=0.22, stroke_color=GREY, stroke_width=2.5,
                               fill_color=GREY, fill_opacity=0.25).move_to([cx, ys[0], 0])
        s1a = Rectangle(width=bar_w - 0.14, height=0.08, stroke_width=0, fill_color=TEAL, fill_opacity=0.92).move_to([cx, ys[0] + 0.07, 0])
        c1b = c1a.copy().move_to([cx, ys[1], 0])
        s1b = s1a.copy().move_to([cx, ys[1] + 0.07, 0])

        c2a = RoundedRectangle(corner_radius=0.11, width=bar_w, height=0.22, stroke_color=GREY, stroke_width=2.5,
                               fill_color=GREY, fill_opacity=0.25).move_to([cx, ys[2], 0])
        c2b = c2a.copy().move_to([cx, ys[3], 0])

        m1a = VGroup(*[Circle(radius=0.085, stroke_color=ORANGE, stroke_width=2, fill_color=ORANGE, fill_opacity=1.0).move_to([x, ys[0], 0]) for x in m_xs])
        m1b = VGroup(*[Circle(radius=0.085, stroke_color=ORANGE, stroke_width=2, fill_color=ORANGE, fill_opacity=1.0).move_to([x, ys[1], 0]) for x in m_xs])
        m2a = VGroup(*[Circle(radius=0.085, stroke_color=ORANGE, stroke_width=2.4, fill_color=BG, fill_opacity=1.0).move_to([x, ys[2], 0]) for x in m_xs])
        m2b = VGroup(*[Circle(radius=0.085, stroke_color=ORANGE, stroke_width=2.4, fill_color=BG, fill_opacity=1.0).move_to([x, ys[3], 0]) for x in m_xs])

        self.play(
            FadeOut(m_lab),
            dash_int.animate.shift(UP * 0.22),
            int_lab.animate.shift(UP * 0.22),
            ReplacementTransform(hom1, VGroup(c1a, c1b)),
            ReplacementTransform(stripe1, VGroup(s1a, s1b)),
            ReplacementTransform(hom2, VGroup(c2a, c2b)),
            ReplacementTransform(m_solid, VGroup(m1a, m1b)),
            ReplacementTransform(m_hollow, VGroup(m2a, m2b)),
            run_time=1.1,
        )

        # Crossover + PURPLE spark between non-sister chromatids (c1b & c2a) at x_cross
        self.at("recombination")
        x_cross = cx + 0.65
        spark = Star(n=6, outer_radius=0.28, inner_radius=0.11, color=PURPLE, fill_color=PURPLE, fill_opacity=0.95)
        spark.move_to([x_cross, (ys[1] + ys[2]) / 2, 0])
        rec_lab = T("recombination", size=26, color=PURPLE, weight=BOLD).next_to(spark, RIGHT, buff=0.55)
        cross_x = VGroup(
            Line([x_cross - 0.35, ys[1], 0], [x_cross + 0.35, ys[2], 0], color=PURPLE, stroke_width=4),
            Line([x_cross - 0.35, ys[2], 0], [x_cross + 0.35, ys[1], 0], color=PURPLE, stroke_width=4),
        )
        self.play(Create(cross_x), FadeIn(spark, scale=0.4), FadeIn(rec_lab), run_time=0.7)

        # Exchange distal (right-side) segments of c1b & c2a: TEAL stripe shifts to right of c2a,
        # and markers 3,4 swap solid <-> hollow
        right_w = (cx + bar_w / 2) - x_cross
        s1b_left = Rectangle(width=(x_cross - (cx - bar_w / 2)) - 0.08, height=0.08, stroke_width=0,
                             fill_color=TEAL, fill_opacity=0.92).move_to([(cx - bar_w / 2 + x_cross) / 2, ys[1] + 0.07, 0])
        s2a_right = Rectangle(width=right_w - 0.08, height=0.08, stroke_width=0,
                              fill_color=TEAL, fill_opacity=0.92).move_to([(x_cross + cx + bar_w / 2) / 2, ys[2] + 0.07, 0])
        self.play(
            ReplacementTransform(s1b, VGroup(s1b_left, s2a_right)),
            m1b[3].animate.move_to([m_xs[3], ys[2], 0]),
            m1b[4].animate.move_to([m_xs[4], ys[2], 0]),
            m2a[3].animate.move_to([m_xs[3], ys[1], 0]),
            m2a[4].animate.move_to([m_xs[4], ys[1], 0]),
            FadeOut(cross_x),
            run_time=1.0,
        )
        self.play(FadeOut(rec_lab), spark.animate.scale(0.55), run_time=0.4)

        # Recombinant chromatid passes down to affected TEAL child symbol below
        self.at("nearby markers travel")
        child_y = -2.25
        child_sym = Circle(radius=0.28, stroke_color=TEAL, stroke_width=3.5, fill_color=TEAL, fill_opacity=0.92).move_to([-4.2, child_y, 0])
        child_lab = T("affected child", size=24, color=TEAL).next_to(child_sym, DOWN, buff=0.14)
        rec_copy = RoundedRectangle(corner_radius=0.11, width=bar_w, height=0.22, stroke_color=GREY, stroke_width=2.5,
                                    fill_color=GREY, fill_opacity=0.25).move_to([cx, child_y + 0.16, 0])
        rec_stripe = Rectangle(width=(x_cross - (cx - bar_w / 2)) - 0.08, height=0.08, stroke_width=0,
                               fill_color=TEAL, fill_opacity=0.92).move_to([(cx - bar_w / 2 + x_cross) / 2, child_y + 0.23, 0])
        rec_markers = VGroup(*[
            Circle(radius=0.085, stroke_color=ORANGE, stroke_width=2.2,
                   fill_color=ORANGE if i < 3 else BG, fill_opacity=1.0).move_to([m_xs[i], child_y + 0.16, 0])
            for i in range(5)
        ])
        other_parent = RoundedRectangle(corner_radius=0.11, width=bar_w, height=0.20, stroke_color=GREY, stroke_width=2.2,
                                        fill_color=GREY, fill_opacity=0.18).move_to([cx, child_y - 0.22, 0])
        op_lab = T("other parent", size=22, color=GREY).next_to(other_parent, DOWN, buff=0.08)

        stay_box = SurroundingRectangle(VGroup(rec_markers[1], rec_markers[2]), color=TEAL, stroke_width=3, buff=0.12)
        stay_lab = T("stays with trait", size=24, color=TEAL).next_to(stay_box, UP, buff=0.10)
        swap_box = SurroundingRectangle(VGroup(rec_markers[3], rec_markers[4]), color=PURPLE, stroke_width=3, buff=0.12)
        swap_lab = T("swapped away", size=24, color=PURPLE).next_to(swap_box, UP, buff=0.10)

        self.play(
            FadeIn(child_sym), FadeIn(child_lab),
            FadeIn(rec_copy), FadeIn(rec_stripe), FadeIn(rec_markers),
            FadeIn(other_parent), FadeIn(op_lab),
            run_time=0.85,
        )
        self.play(Create(stay_box), FadeIn(stay_lab), Create(swap_box), FadeIn(swap_lab), run_time=0.75)
        self.finish()


class S04HsNarrow(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        scope = scope_tag("schematic")
        self.add(badge, scope)

        bar_w = 8.4
        cx = 1.0
        left_x = cx - bar_w / 2
        right_x = cx + bar_w / 2
        swap1_x = cx - 1.35  # Rel 1: GRAY left, TEAL right
        swap2_x = cx + 1.35  # Rel 2: TEAL left, GRAY right

        def rel_bar(y, teal_left=False, swap_x=0.0, tag="relative"):
            base = RoundedRectangle(corner_radius=0.13, width=bar_w, height=0.34,
                                    stroke_color=GREY, stroke_width=3, fill_color=GREY, fill_opacity=0.22).move_to([cx, y, 0])
            if teal_left:
                sw = swap_x - left_x - 0.06
                st = Rectangle(width=sw, height=0.14, stroke_width=0, fill_color=TEAL, fill_opacity=0.92)
                st.move_to([left_x + 0.06 + sw / 2, y + 0.09, 0])
            else:
                sw = right_x - swap_x - 0.06
                st = Rectangle(width=sw, height=0.14, stroke_width=0, fill_color=TEAL, fill_opacity=0.92)
                st.move_to([swap_x + sw / 2, y + 0.09, 0])
            swp = Line([swap_x, y - 0.24, 0], [swap_x, y + 0.24, 0], color=PURPLE, stroke_width=5)
            lab = T(tag, size=24, color=TEAL).next_to(base, LEFT, buff=0.35)
            return VGroup(base, st, swp, lab)

        rel1 = rel_bar(1.35, teal_left=False, swap_x=swap1_x, tag="relative 1")
        rel2 = rel_bar(0.45, teal_left=True, swap_x=swap2_x, tag="relative 2")

        # Separate schematic search map below
        map_y = -0.65
        search_bar = RoundedRectangle(corner_radius=0.12, width=bar_w, height=0.28,
                                      stroke_color=GREY, stroke_width=3, fill_color=GREY, fill_opacity=0.22).move_to([cx, map_y, 0])
        search_lab = T("search map", size=24, color=TEXT).next_to(search_bar, LEFT, buff=0.35)
        self.add(rel1, rel2, search_bar, search_lab)
        self.play(Indicate(rel1[2], color=PURPLE, scale_factor=1.2), run_time=0.75)
        self.play(Indicate(rel2[2], color=PURPLE, scale_factor=1.2), run_time=0.75)

        # Left exclusion bracket
        self.at("cannot lie in")
        excl_l = dashed_bracket(left_x, swap1_x, map_y - 0.16, height=0.30, color=GREY, side=-1)
        excl_l_lab = T("excluded", size=22, color=TEXT).next_to(excl_l, DOWN, buff=0.08)
        drop1 = DashedLine([swap1_x, 1.11, 0], [swap1_x, map_y + 0.16, 0], color=PURPLE, stroke_width=2.5, dash_length=0.08)
        self.play(Create(drop1), run_time=0.75)
        self.play(Create(excl_l), FadeIn(excl_l_lab), run_time=1.15)
        self.play(Indicate(rel2[0], color=GREY, scale_factor=1.02), run_time=0.8)

        # Right exclusion bracket
        self.at("each swap trims")
        excl_r = dashed_bracket(swap2_x, right_x, map_y - 0.16, height=0.30, color=GREY, side=-1)
        excl_r_lab = T("excluded", size=22, color=TEXT).next_to(excl_r, DOWN, buff=0.08)
        drop2 = DashedLine([swap2_x, 0.21, 0], [swap2_x, map_y + 0.16, 0], color=PURPLE, stroke_width=2.5, dash_length=0.08)
        mid_hi = Rectangle(width=swap2_x - swap1_x, height=0.28, stroke_color=TEAL, stroke_width=3.5,
                           fill_color=TEAL, fill_opacity=0.28).move_to([(swap1_x + swap2_x) / 2, map_y, 0])
        self.play(Create(drop2), Create(excl_r), FadeIn(excl_r_lab), FadeIn(mid_hi), run_time=0.85)

        # Zoom into the narrow open interval: 4 GRAY gene boxes
        self.at("then they read")
        genes = build_gene_boxes(center=[cx, -2.35, 0], box_w=1.05, box_h=0.56, gap=0.45, candidate_idx=1, show_candidate=False)
        zoom_l = DashedLine([swap1_x, map_y - 0.14, 0], [genes.boxes.get_left()[0], -2.02, 0], color=TEAL, stroke_width=2.5)
        zoom_r = DashedLine([swap2_x, map_y - 0.14, 0], [genes.boxes.get_right()[0], -2.02, 0], color=TEAL, stroke_width=2.5)
        self.play(Create(zoom_l), Create(zoom_r), FadeIn(genes), run_time=0.9)

        # GOLD candidate mutation tick in gene box 2 (other 3 stay visible)
        self.at("a mutation")
        bx = genes.boxes[1].get_center()[0]
        cand_tick = Line([bx, -2.35 - 0.36, 0], [bx, -2.35 + 0.36, 0], color=GOLD, stroke_width=6.5)
        cand_lab = T("candidate mutation", size=26, color=GOLD, weight=BOLD).next_to(cand_tick, DOWN, buff=0.14)
        self.play(Create(cand_tick), FadeIn(cand_lab), run_time=0.65)
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # Narrowed interval holds small at left
        genes = build_gene_boxes(center=[-3.2, -0.25, 0], box_w=0.82, box_h=0.44, gap=0.30,
                                 candidate_idx=1, show_candidate=True)
        cand_lab = T("candidate", size=24, color=GOLD, weight=BOLD).next_to(genes.tick, DOWN, buff=0.18)
        self.add(genes, cand_lab)

        center_r = np.array([2.5, -0.25, 0])

        # (1) medical geneticist: miniature pedigree chart icon
        self.at("medical geneticists")
        ic1 = mini_pedigree_icon(color=TEAL, scale=1.35).move_to(center_r + UP * 0.45)
        l1 = T("medical geneticist", size=30, color=TEXT, weight=BOLD).next_to(ic1, DOWN, buff=0.35)
        g1 = VGroup(ic1, l1)
        self.play(FadeIn(g1, shift=UP * 0.15), run_time=0.55)

        # (2) plant breeder: stylized wheat stalk beside a tiny chromosome bar
        self.at("plant breeders")
        stalk = Line([0, -0.65, 0], [0, 0.72, 0], color=GOLD, stroke_width=4)
        grains = VGroup()
        for k in range(4):
            gy = -0.15 + k * 0.24
            grains.add(Ellipse(width=0.32, height=0.14, color=GOLD, fill_color=GOLD, fill_opacity=0.85)
                       .rotate(0.55).move_to([-0.18, gy, 0]))
            grains.add(Ellipse(width=0.32, height=0.14, color=GOLD, fill_color=GOLD, fill_opacity=0.85)
                       .rotate(-0.55).move_to([0.18, gy, 0]))
        wheat = VGroup(stalk, grains).move_to(center_r + LEFT * 0.65 + UP * 0.45)
        tiny_bar1 = RoundedRectangle(corner_radius=0.07, width=1.25, height=0.20,
                                     stroke_color=GREY, stroke_width=2.5, fill_color=GREY, fill_opacity=0.25)
        tiny_bar1.move_to(center_r + RIGHT * 0.65 + UP * 0.45)
        tiny_mk1 = Line(tiny_bar1.get_center() + DOWN * 0.14, tiny_bar1.get_center() + UP * 0.14, color=ORANGE, stroke_width=4)
        ic2 = VGroup(wheat, tiny_bar1, tiny_mk1)
        l2 = T("plant breeder", size=30, color=TEXT, weight=BOLD).next_to(ic2, DOWN, buff=0.35)
        g2 = VGroup(ic2, l2)
        self.play(swap(g1, g2, run_time=0.55))

        # (3) evolutionary biologist: branching evolutionary tree beside a tiny chromosome bar
        self.at("evolutionary biologists")
        tree = VGroup(
            Line([-0.5, -0.55, 0], [-0.5, 0.55, 0], color=TEAL, stroke_width=4),
            Line([-0.5, 0.55, 0], [0.4, 0.55, 0], color=TEAL, stroke_width=4),
            Line([-0.5, 0.0, 0], [0.05, 0.0, 0], color=TEAL, stroke_width=4),
            Line([0.05, 0.0, 0], [0.05, 0.25, 0], color=TEAL, stroke_width=4),
            Line([0.05, 0.0, 0], [0.05, -0.25, 0], color=TEAL, stroke_width=4),
            Line([0.05, 0.25, 0], [0.4, 0.25, 0], color=TEAL, stroke_width=4),
            Line([0.05, -0.25, 0], [0.4, -0.25, 0], color=TEAL, stroke_width=4),
            Line([-0.5, -0.55, 0], [0.4, -0.55, 0], color=TEAL, stroke_width=4),
        ).move_to(center_r + LEFT * 0.65 + UP * 0.45)
        tiny_bar2 = tiny_bar1.copy().move_to(center_r + RIGHT * 0.65 + UP * 0.45)
        tiny_mk2 = Line(tiny_bar2.get_center() + DOWN * 0.14, tiny_bar2.get_center() + UP * 0.14, color=ORANGE, stroke_width=4)
        ic3 = VGroup(tree, tiny_bar2, tiny_mk2)
        l3 = T("evolutionary biologist", size=30, color=TEXT, weight=BOLD).next_to(ic3, DOWN, buff=0.35)
        g3 = VGroup(ic3, l3)
        self.play(swap(g2, g3, run_time=0.55))

        # Clear all three examples completely at the end of the sentence
        self.wait(1.2)
        self.play(FadeOut(g3), run_time=0.45)
        self.finish()


class S06ColLod(SpokenScene):
    def construct(self):
        # Start on rung 1 so Hex hops up to College on "a lod score"
        badge = level_badge(1)
        ped = fill_pedigree_affected(build_pedigree(scale=0.52)).move_to([-4.6, -0.35, 0])
        self.add(badge, ped)

        # Hop to College on first words
        self.at("a lod score")
        lod_lhs = M("LOD =", size=38, color=TEXT).move_to([-2.4, 0.3, 0], aligned_edge=LEFT)
        hop_badge(self, badge, 2, run_time=0.6)
        self.play(FadeIn(lod_lhs), run_time=0.45)

        # Build fraction: linked likelihood / unlinked likelihood with 'best fit' tag
        self.at("likelier the data")
        num = T("linked likelihood", size=32, color=ORANGE, weight=BOLD)
        den = T("unlinked likelihood", size=32, color=TEXT)
        frac_line = Line(LEFT * 2.25, RIGHT * 2.25, color=TEXT, stroke_width=3.5)
        num.next_to(frac_line, UP, buff=0.18)
        den.next_to(frac_line, DOWN, buff=0.18)
        best_tag = T("best fit", size=28, color=TEAL, weight=BOLD).next_to(num, UP, buff=0.14)
        frac = VGroup(frac_line, num, den, best_tag).next_to(lod_lhs, RIGHT, buff=0.3)
        self.play(Create(frac_line), FadeIn(num), FadeIn(den), FadeIn(best_tag), run_time=1.0)

        # Wrap fraction in log10( ... )
        self.at("base 10 log")
        log_pre = M("log₁₀(", size=38, color=TEXT).next_to(lod_lhs, RIGHT, buff=0.22)
        log_post = M(")", size=38, color=TEXT).next_to(frac, RIGHT, buff=0.95)
        self.play(
            frac.animate.next_to(log_pre, RIGHT, buff=0.12),
            FadeIn(log_pre),
            run_time=0.5,
        )
        log_post.next_to(frac, RIGHT, buff=0.12)
        self.play(FadeIn(log_post), run_time=0.3)

        formula = VGroup(lod_lhs, log_pre, frac, log_post)

        # Slide formula up and reveal vertical score scale with GREEN dashed line at 3 = 1,000 : 1
        self.at("three or a thousand")
        scale = lod_score_scale(x=2.2, y0=-2.6, y1=0.65, y_max=3.8)
        self.play(formula.animate.scale(0.84).move_to([1.15, 2.0, 0]), run_time=0.65)
        self.play(Create(scale), run_time=0.85)
        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        scope = scope_tag("schematic")
        scale = lod_score_scale(x=3.8, y0=-1.6, y1=1.8, y_max=3.8)
        self.add(badge, scope, scale)

        # Affected parent's two copies: TEAL stripe carries solid A and hatched B
        y_top, y_bot = 0.65, -0.45
        cx = -1.6
        p_w = 5.0
        p1 = RoundedRectangle(corner_radius=0.12, width=p_w, height=0.34,
                              stroke_color=GREY, stroke_width=3, fill_color=GREY, fill_opacity=0.22).move_to([cx, y_top, 0])
        st1 = Rectangle(width=p_w - 0.16, height=0.11, stroke_width=0, fill_color=TEAL, fill_opacity=0.92).move_to([cx, y_top + 0.11, 0])
        a_sol = Rectangle(width=0.34, height=0.34, stroke_color=ORANGE, stroke_width=2.5, fill_color=ORANGE, fill_opacity=0.95).move_to([cx - 1.35, y_top, 0])
        a_lab = T("A", size=24, color=ORANGE, weight=BOLD).next_to(a_sol, UP, buff=0.10)
        b_hat = _hatched_rect(0.34, 0.34, color=ORANGE, fill_opacity=0.25, stroke_width=2.5, spacing=0.10).move_to([cx + 0.15, y_top, 0])
        b_lab = T("B", size=24, color=ORANGE, weight=BOLD).next_to(b_hat, UP, buff=0.10)
        trait_dot = Circle(radius=0.20, stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.92).move_to([cx + 1.55, y_top, 0])
        t_lab = T("trait", size=24, color=TEAL).next_to(trait_dot, UP, buff=0.10)

        p2 = RoundedRectangle(corner_radius=0.12, width=p_w, height=0.34,
                              stroke_color=GREY, stroke_width=3, fill_color=GREY, fill_opacity=0.22).move_to([cx, y_bot, 0])
        a_hol = Rectangle(width=0.34, height=0.34, stroke_color=ORANGE, stroke_width=2.5, fill_color=BG, fill_opacity=1.0).move_to([cx - 1.35, y_bot, 0])
        b_hol = Rectangle(width=0.34, height=0.34, stroke_color=ORANGE, stroke_width=2.5, fill_color=BG, fill_opacity=1.0).move_to([cx + 0.15, y_bot, 0])

        parent_grp = VGroup(p1, st1, a_sol, a_lab, b_hat, b_lab, trait_dot, t_lab, p2, a_hol, b_hol)
        self.play(FadeIn(parent_grp), run_time=0.8)
        self.play(Indicate(a_sol, color=ORANGE, scale_factor=1.18),
                  Indicate(b_hat, color=ORANGE, scale_factor=1.18), run_time=0.8)
        self.play(Indicate(trait_dot, color=TEAL, scale_factor=1.2), run_time=0.65)

        # Coin-like 1/2 split chip on "half the time"
        self.at("half the time")
        coin = VGroup(
            Circle(radius=0.46, stroke_color=GOLD, stroke_width=3.5, fill_color=GOLD, fill_opacity=0.16),
            M("1/2", size=28, color=GOLD),
        ).move_to([cx, -1.55, 0])
        self.play(FadeIn(coin, scale=0.6), run_time=0.45)

        # Replace parent picture with two rows of 10 child slots
        self.at("of ten children")
        rows = build_child_rows(x_left=-6.0, y_a=0.45, y_b=-0.75, slot_w=0.52, slot_h=0.56, gap=0.14)
        self.play(FadeOut(parent_grp), FadeOut(coin), FadeIn(rows), run_time=0.65)

        # Marker A: 10/10 match ticks left to right
        self.at("marker a always")
        self.play(LaggedStart(*[FadeIn(t, scale=0.6) for t in rows.ticks_a], lag_ratio=0.08), run_time=1.05)

        # Marker B: 9 match ticks + 1 PURPLE mismatch
        self.at("marker b misses")
        self.play(LaggedStart(*[FadeIn(t, scale=0.6) for t in rows.ticks_b], lag_ratio=0.08), run_time=1.15)

        # Question card in bottom band
        self.at("which clears")
        q = question_card("Which clears a LOD of 3?", y=-3.05, size=32, color=GOLD, max_w=9.5)
        self.play(FadeIn(q), run_time=0.5)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Which clears a LOD of 3?"
    CARD = {"y": -3.05, "size": 32, "max_w": 9.5}
    RING_AT = (5.75, -2.42, 0)
    SECONDS = 4.5

    def backdrop(self):
        badge = level_badge(2)
        scope = scope_tag("schematic")
        scale = lod_score_scale(x=3.8, y0=-1.6, y1=1.8, y_max=3.8)
        rows = build_child_rows(x_left=-6.0, y_a=0.45, y_b=-0.75, slot_w=0.52, slot_h=0.56, gap=0.14)
        return VGroup(badge, scope, scale, rows, rows.ticks_a, rows.ticks_b)


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        scope = scope_tag("idealized")
        scale = lod_score_scale(x=3.8, y0=-1.6, y1=1.8, y_max=3.8)
        rows = build_child_rows(x_left=-6.0, y_a=0.45, y_b=-0.75, slot_w=0.52, slot_h=0.56, gap=0.14)
        self.add(badge, scope, scale, rows, rows.ticks_a, rows.ticks_b)

        # Computed LOD values
        lod_a_val = float(np.log10(1.0 / (0.5 ** 10)))                    # 3.0103...
        lod_b_val = float(np.log10(((0.9 ** 9) * 0.1) / (0.5 ** 10)))     # 1.5988...

        # Highlight Marker A answer
        self.at("only marker a")
        ul_a = Line(rows.lab_a.get_corner(DL) + DOWN * 0.08, rows.lab_a.get_corner(DR) + DOWN * 0.08,
                    color=ORANGE, stroke_width=4.5)
        ans_tag = T("Only Marker A", size=30, color=ORANGE, weight=BOLD).move_to([-2.0, -2.05, 0], aligned_edge=LEFT)
        self.play(Create(ul_a), FadeIn(ans_tag), run_time=0.55)

        # Step 1: (1/2)^10 — sweep across the 10 Marker A matches that each carry probability 1/2
        self.at("one half to")
        eq1 = M("(1/2)¹⁰", size=28, color=TEXT).move_to([-5.8, -2.05, 0], aligned_edge=LEFT)
        self.play(FadeOut(ans_tag), FadeIn(eq1), run_time=0.45)
        self.play(
            LaggedStart(*[t.animate.scale(1.16) for t in rows.ticks_a], lag_ratio=0.07),
            rate_func=there_and_back, run_time=1.1,
        )

        # Step 2: fully linked = 1
        self.at("fully linked")
        eq2 = M("linked = 1", size=28, color=TEAL).next_to(eq1, RIGHT, buff=0.55)
        self.play(FadeIn(eq2), run_time=0.65)

        # Step 3: ratio = 1 ÷ (1/2)^10 = 2^10 = 1,024
        self.at("so the ratio")
        eq3 = M("1 ÷ (1/2)¹⁰ = 2¹⁰ = 1,024", size=26, color=TEXT).move_to([-5.8, -2.65, 0], aligned_edge=LEFT)
        self.play(FadeIn(eq3), run_time=0.75)

        # Step 4: log10(1,024) = 3.01 and Marker A bar rises dynamically driven by ValueTracker
        self.at("a log of")
        eq4 = M("log₁₀(1,024) = 3.01", size=28, color=ORANGE).move_to([-5.8, -3.22, 0], aligned_edge=LEFT)
        lod_a_tr = ValueTracker(0.0)
        bar_ax = 4.44
        bar_w = 0.88

        def make_bar_a():
            v = max(lod_a_tr.get_value(), 0.005)
            h = max(0.01, scale.y_of(v) - scale.y0)
            r = Rectangle(width=bar_w, height=h, stroke_color=ORANGE, stroke_width=2.5,
                          fill_color=ORANGE, fill_opacity=0.88)
            r.move_to([bar_ax, scale.y0 + h / 2, 0])
            return r

        bar_a = always_redraw(make_bar_a)

        def make_num_a():
            v = lod_a_tr.get_value()
            if v < 0.85:
                return VGroup()
            return M(f"{v:.2f}", size=22, color=BG).move_to(
                [bar_ax, scale.y_of(v) - 0.36, 0]
            )

        num_a = always_redraw(make_num_a)
        lab_bar_a = T("A", size=24, color=ORANGE, weight=BOLD).move_to([bar_ax, scale.y0 - 0.26, 0])

        self.add(bar_a, num_a, lab_bar_a)
        self.play(FadeIn(eq4), lod_a_tr.animate.set_value(lod_a_val), run_time=1.35, rate_func=smooth)

        # Marker B's mismatch pulses and hatched Marker B bar rises to 1.60 with NO numeral on it
        self.at("b's miss")
        mm = rows.ticks_b[rows.mismatch_idx]
        lod_b_tr = ValueTracker(0.0)
        bar_bx = 5.58

        def make_bar_b():
            v = max(lod_b_tr.get_value(), 0.005)
            h = max(0.01, scale.y_of(v) - scale.y0)
            r = _hatched_rect(bar_w, h, color=ORANGE, fill_opacity=0.22, stroke_width=2.5, spacing=0.14)
            r.move_to([bar_bx, scale.y0 + h / 2, 0])
            return r

        bar_b = always_redraw(make_bar_b)
        lab_bar_b = T("B", size=24, color=ORANGE, weight=BOLD).move_to([bar_bx, scale.y0 - 0.26, 0])

        self.add(bar_b, lab_bar_b)
        self.play(
            mm.animate.scale(1.22),
            rate_func=there_and_back,
            run_time=0.4,
        )
        self.play(lod_b_tr.animate.set_value(lod_b_val), run_time=1.0, rate_func=smooth)
        self.finish()


class S10GradFalsehit(SpokenScene):
    def construct(self):
        # Start on rung 2 so Hex hops up to Graduate on "a lot of"
        badge = level_badge(2)
        scope = scope_tag("schematic example")
        self.add(badge, scope)

        # Many GRAY chromosome bars with scattered ORANGE markers; one small dashed interval
        rng = np.random.default_rng(42)
        bars = VGroup()
        far_markers = VGroup()
        bar_ys = [1.35, 0.72, -0.10, -0.73, -1.36, -1.99]
        for idx, y in enumerate(bar_ys):
            b = RoundedRectangle(corner_radius=0.09, width=7.2, height=0.22,
                                 stroke_color=GREY, stroke_width=2.5, fill_color=GREY, fill_opacity=0.24)
            b.move_to([-1.2, y, 0])
            bars.add(b)
            n_m = 4
            mxs = rng.uniform(-4.5, 2.1, n_m)
            for mx in mxs:
                # keep away from the single gene interval on bar 2 near x = -1.2
                if idx == 2 and -1.8 < mx < -0.6:
                    continue
                d = Dot([mx, y, 0], radius=0.085, color=ORANGE)
                far_markers.add(d)

        gene_br = dashed_bracket(-1.75, -0.65, bar_ys[2] + 0.13, height=0.14, color=TEAL, side=1)
        gene_lab = T("gene", size=22, color=TEAL).next_to(gene_br, UP, buff=0.05)
        self.add(bars, far_markers, gene_br, gene_lab)

        # Hop to Graduate
        self.at("a lot of")
        hop_badge(self, badge, 3, run_time=0.6)

        # Most markers lie far from gene: tag '50 : 1 against'
        self.at("most markers lie")
        prior_tag = T("50 : 1 against", size=32, color=TEXT, weight=BOLD).move_to([4.35, 0.55, 0])
        self.play(
            LaggedStart(*[d.animate.scale(1.35) for d in far_markers], lag_ratio=0.03),
            FadeIn(prior_tag),
            run_time=1.0,
        )

        # A 1,000-fold boost leaves about 20 : 1 in favor
        self.at("thousand")
        eq_boost = M("1,000 ÷ 50 = 20", size=28, color=GOLD).move_to([4.35, -0.35, 0])
        fav_tag = T("20 : 1 for linkage", size=30, color=GREEN, weight=BOLD).move_to([4.35, -1.05, 0])
        self.play(FadeIn(eq_boost), run_time=0.55)
        self.play(FadeIn(fav_tag), run_time=0.55)

        # Replace with chromosome LOD map (Plot): hook family ORANGE peak above GREEN 3 line
        self.at("in favor")
        stack_grp = VGroup(bars, far_markers, gene_br, gene_lab, prior_tag, eq_boost, fav_tag)
        P = Plot(
            box=(-5.2, 5.2, -2.15, 1.35),
            xr=(0, 10), yr=(0, 4.2),
            xticks=[], yticks=[(0, "0"), (3, "3")],
            xlabel="chromosome position", ylabel="LOD",
            color=GREY, size=24, label_size=26,
        )
        thresh = P.hline(3.0, "3", color=GREEN, size=24, dashed=True)
        hook_fn = lambda x: 0.25 + 3.15 * np.exp(-((x - 5.0) / 0.85) ** 2)
        hook_t = ValueTracker(0.0)
        hook_curve = P.live_curve(hook_fn, hook_t, color=ORANGE, width=6)
        hook_lab = T("hook family", size=24, color=ORANGE, weight=BOLD).move_to(P.pt(5.0, 3.72))

        self.play(FadeOut(stack_grp), Create(P), FadeIn(thresh), run_time=0.55)
        self.add(hook_curve)
        self.play(hook_t.animate.set_value(10.0), FadeIn(hook_lab), run_time=0.75, rate_func=linear)

        # Independent family peak repeats in same interval -> 'supports linkage'
        self.at("independent families")
        ind_rep_fn = lambda x: 0.20 + 2.95 * np.exp(-((x - 5.05) / 0.90) ** 2)
        ind_curve = P.curve(ind_rep_fn, color=TEXT, width=5)
        sup_tag = T("supports linkage", size=28, color=TEXT, weight=BOLD).move_to(P.pt(8.0, 2.15))
        self.play(Create(ind_curve), FadeIn(sup_tag), run_time=0.50)

        # Alternative: flat curve with RED tag 'case weakens'
        self.at("case weakens")
        flat_fn = lambda x: 0.25 + 0.18 * np.sin(0.9 * x)
        flat_curve = P.curve(flat_fn, color=RED, width=5)
        weak_tag = T("case weakens", size=28, color=RED, weight=BOLD).move_to(P.pt(8.0, 1.05))
        self.play(FadeOut(ind_curve), FadeOut(sup_tag), run_time=0.18)
        self.play(Create(flat_curve), FadeIn(weak_tag), run_time=0.50)
        self.finish()


class S11GradProof(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        scope = scope_tag("schematic")
        self.add(badge, scope)

        # Anchor: exact narrowed interval and 4 GRAY gene boxes from s04 at top
        genes = build_gene_boxes(center=[1.0, 1.65, 0], box_w=1.05, box_h=0.56, gap=0.45,
                                 candidate_idx=1, show_candidate=True)
        cand_lab = T("candidate", size=24, color=GOLD, weight=BOLD).next_to(genes.tick, UP, buff=0.14)
        self.add(genes, cand_lab)

        g2_center = genes.boxes[1].get_center()
        g2_bot = genes.boxes[1].get_bottom()[1]

        # Check (1): 3 small independent pedigree icons pointing to different GOLD changes in gene box 2
        self.at("different mutations")
        p_xs = [-2.5, 1.0, 4.5]
        peds1 = VGroup(*[mini_pedigree_icon(color=TEAL, scale=0.82).move_to([x, -1.05, 0]) for x in p_xs])
        # 3 different GOLD ticks inside gene box 2
        tick_offsets = [-0.28, 0.0, 0.28]
        extra_ticks = VGroup(*[
            Line([g2_center[0] + dx, g2_center[1] - 0.28, 0],
                 [g2_center[0] + dx, g2_center[1] + 0.28, 0], color=GOLD, stroke_width=4.5)
            for dx in tick_offsets
        ])
        arrows1 = VGroup(*[
            Arrow(peds1[i].get_top() + UP * 0.08,
                  [g2_center[0] + tick_offsets[i], g2_bot - 0.06, 0],
                  color=GOLD, stroke_width=2.8, buff=0.05, max_tip_length_to_length_ratio=0.16)
            for i in range(3)
        ])
        lab1 = T("unrelated families", size=28, color=TEXT, weight=BOLD).move_to([1.0, -2.35, 0])
        grp1 = VGroup(peds1, arrows1, extra_ticks, lab1)
        self.play(
            LaggedStart(*[FadeIn(p) for p in peds1], lag_ratio=0.15),
            LaggedStart(*[Create(a) for a in arrows1], lag_ratio=0.15),
            FadeIn(extra_ticks),
            FadeIn(lab1),
            run_time=1.2,
        )

        # Check (2): hook family unaffected relative carrying GOLD change flashes RED -> 'model challenged'
        self.at("a relative with")
        ped2 = fill_pedigree_affected(build_pedigree(scale=0.68)).move_to([0.2, -1.35, 0])
        unaff_rel = ped2.unaffected_syms[1]  # Gen II unaffected square
        gold_dot = Dot(unaff_rel.get_center(), radius=0.11, color=GOLD)
        lab2 = T("model challenged", size=30, color=RED, weight=BOLD).move_to([4.15, -1.35, 0])
        grp2 = VGroup(ped2, gold_dot, lab2)
        self.play(FadeOut(grp1), FadeIn(ped2), FadeIn(gold_dot), run_time=0.65)
        self.play(
            unaff_rel.animate.set_stroke(RED, width=6).set_fill(RED, opacity=0.35),
            FadeIn(lab2),
            run_time=0.6,
        )

        # Check (3): schematic qualitative assay (GRAY 'normal protein' vs 'changed protein')
        self.at("altered protein function")
        base_y = -2.45
        base_line = Line([-2.0, base_y, 0], [3.6, base_y, 0], color=GREY, stroke_width=3)
        norm_bar = Rectangle(width=1.05, height=2.0, stroke_color=GREY, stroke_width=3,
                             fill_color=GREY, fill_opacity=0.45).move_to([-0.5, base_y + 1.0, 0])
        norm_lab = T("normal protein", size=24, color=TEXT).next_to(base_line, DOWN, buff=0.14).set_x(-0.5)

        chg_h = ValueTracker(0.70)
        chg_bar = always_redraw(lambda: Rectangle(
            width=1.05, height=max(0.05, chg_h.get_value()),
            stroke_color=GOLD, stroke_width=3, fill_color=GOLD, fill_opacity=0.42
        ).move_to([2.0, base_y + max(0.05, chg_h.get_value()) / 2, 0]))
        chg_lab = T("changed protein", size=24, color=GOLD).next_to(base_line, DOWN, buff=0.14).set_x(2.0)

        sup_lab = T("supports candidate", size=28, color=TEXT, weight=BOLD).move_to([4.55, -1.25, 0])
        unc_lab = T("uncertain", size=28, color=RED, weight=BOLD).move_to([4.55, -1.25, 0])

        self.play(FadeOut(grp2), run_time=0.3)
        self.play(
            Create(base_line), FadeIn(norm_bar), FadeIn(norm_lab),
            FadeIn(chg_lab), FadeIn(sup_lab),
            run_time=0.45,
        )
        self.add(chg_bar)

        # Normal function leaves doubt: changed protein bar rises equal to normal
        self.at("normal function leaves")
        self.play(
            chg_h.animate.set_value(2.0),
            swap(sup_lab, unc_lab, run_time=0.5),
            run_time=0.75,
            rate_func=smooth,
        )
        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        # Transition from candidate gene
        genes = build_gene_boxes(center=[-3.2, -0.2, 0], box_w=0.80, box_h=0.44, gap=0.28,
                                 candidate_idx=1, show_candidate=True)
        cand_lab = T("candidate", size=24, color=GOLD, weight=BOLD).next_to(genes.tick, DOWN, buff=0.18)
        self.add(genes, cand_lab)

        center_r = np.array([2.5, -0.2, 0])

        # (1) Huntington disease gene: unnumbered chromosome segment with repeat block
        self.at("huntington disease")
        seg = RoundedRectangle(corner_radius=0.12, width=3.4, height=0.38,
                               stroke_color=GREY, stroke_width=3, fill_color=GREY, fill_opacity=0.22)
        seg.move_to(center_r + UP * 0.4)
        rep = VGroup(*[
            Rectangle(width=0.26, height=0.34, stroke_color=GOLD, stroke_width=2,
                      fill_color=GOLD, fill_opacity=0.85)
            for _ in range(5)
        ]).arrange(RIGHT, buff=0.06).move_to(seg)
        l1 = T("Huntington disease gene", size=28, color=TEXT, weight=BOLD).next_to(seg, DOWN, buff=0.42)
        g1 = VGroup(seg, rep, l1)
        self.play(FadeIn(g1, shift=UP * 0.15), run_time=0.5)

        # (2) immune sensor TLR4: plain membrane receptor icon (no binding event)
        self.at("immune sensor")
        mem_top = Line([-1.6, 0.0, 0], [1.6, 0.0, 0], color=GREY, stroke_width=4)
        mem_bot = Line([-1.6, -0.26, 0], [1.6, -0.26, 0], color=GREY, stroke_width=4)
        rec = VGroup(
            Line([0, -0.58, 0], [0, 0.42, 0], color=TEAL, stroke_width=6),
            Line([0, 0.42, 0], [-0.45, 0.88, 0], color=TEAL, stroke_width=6),
            Line([0, 0.42, 0], [0.45, 0.88, 0], color=TEAL, stroke_width=6),
        )
        ic2 = VGroup(mem_top, mem_bot, rec).move_to(center_r + UP * 0.45)
        l2 = T("immune sensor TLR4", size=28, color=TEXT, weight=BOLD).next_to(ic2, DOWN, buff=0.42)
        g2 = VGroup(ic2, l2)
        self.play(swap(g1, g2, run_time=0.5))

        # (3) pain sodium channel: plain membrane channel icon (no spike trace)
        self.at("sodium channel")
        mem2_top = Line([-1.6, 0.15, 0], [-0.38, 0.15, 0], color=GREY, stroke_width=4)
        mem2_bot = Line([-1.6, -0.15, 0], [-0.38, -0.15, 0], color=GREY, stroke_width=4)
        mem3_top = Line([0.38, 0.15, 0], [1.6, 0.15, 0], color=GREY, stroke_width=4)
        mem3_bot = Line([0.38, -0.15, 0], [1.6, -0.15, 0], color=GREY, stroke_width=4)
        wall_l = RoundedRectangle(corner_radius=0.09, width=0.28, height=1.1,
                                  stroke_color=ORANGE, stroke_width=3, fill_color=ORANGE, fill_opacity=0.45).move_to([-0.24, 0, 0])
        wall_r = RoundedRectangle(corner_radius=0.09, width=0.28, height=1.1,
                                  stroke_color=ORANGE, stroke_width=3, fill_color=ORANGE, fill_opacity=0.45).move_to([0.24, 0, 0])
        ic3 = VGroup(mem2_top, mem2_bot, mem3_top, mem3_bot, wall_l, wall_r).move_to(center_r + UP * 0.45)
        l3 = T("pain sodium channel", size=28, color=TEXT, weight=BOLD).next_to(ic3, DOWN, buff=0.42)
        g3 = VGroup(ic3, l3)
        self.play(swap(g2, g3, run_time=0.5))

        # Clear all three at the end of the sentence
        self.wait(1.0)
        self.play(FadeOut(g3), run_time=0.4)
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        # Corner badge grows into the full HopLadder at frame left (here=3)
        badge = level_badge(3)
        lad = HopLadder(
            [dict(level="Grade 7"), dict(level="High school"), dict(level="College"), dict(level="Graduate")],
            here=3, x=-5.95, y_bottom=-2.45, spacing=1.35, text_w=6.55, hex_h=0.68,
            level_size=22, title_size=22, note_size=22,
        )

        # At right: hook's pedigree beside the narrowed interval and 4 GRAY gene boxes with GOLD candidate
        ped = fill_pedigree_affected(build_pedigree(scale=0.60)).move_to([4.05, 0.95, 0])
        genes = build_gene_boxes(center=[4.05, -1.65, 0], box_w=0.80, box_h=0.46, gap=0.28,
                                 candidate_idx=1, show_candidate=True)
        cand_lab = T("candidate", size=24, color=GOLD, weight=BOLD).next_to(genes.tick, DOWN, buff=0.18)

        self.add(badge, ped, genes, cand_lab)

        # Cues from TASK.md:
        # rung 0 on "positional", rung 1 on "narrows", rung 2 on "linked", rung 3 on "then"
        self.at("positional")
        r0 = lad.fill(0, "Narrow a gene's chromosome address")
        self.play(ReplacementTransform(badge, lad), run_time=0.55)
        self.play(FadeIn(r0, shift=RIGHT * 0.12), run_time=0.45)

        self.at("narrows")
        r1 = lad.fill(1, "Swaps narrow the linked stretch")
        self.play(FadeIn(r1, shift=RIGHT * 0.12), run_time=0.45)

        self.at("linked")
        r2 = lad.fill(2, "LOD scores weigh linkage against chance")
        self.play(FadeIn(r2, shift=RIGHT * 0.12), run_time=0.45)

        self.at("then")
        r3 = lad.fill(3, "Test which gene explains the trait")
        self.play(FadeIn(r3, shift=RIGHT * 0.12), run_time=0.45)
        self.finish()


class S14End(EndCard):
    LINE = "Positional cloning narrows a linked region, then tests which gene explains the trait."
