# ==============================================================================
# Misexpression and Gain-of-Function Tests — Animation Plan
# ==============================================================================
# COLOUR MAP (one concept per colour across the entire film):
#   DNA_TEAL      = "#3FB8C0"  chosen gene DNA segment (on strip or in plasmid loop)
#   PROTEIN_AMBER = "#F29E38"  chosen gene's protein (dots, dimmer lamp glow, check dot)
#   CELL_GRAY     = "#B8C0CE"  cells and membrane outlines (distinct from BG & muted chrome)
#   OTHER_GENE    = "#5E6878"  other gene segments on the cell's own DNA strip
#   PULSE_VIOLET  = "#A78BFA"  brief electric pulses during electroporation
#   MSG_BLUE      = "#8ECAE6"  copied message (mRNA) strand in s04_hs_expression
#   GOLD          = "#D4A843"  HopLadder/corner badge active rung & level name, predict ring
#   TEXT / GREY   = house palette from bp_style (labels, rails, schematic tags)
#
# ONE WORLD CARRIED ACROSS SCENES:
#   A schematic culture dish of PALE GRAY cells on dark slate (BG). We zoom into a
#   single cell and its nucleus/DNA strip, deliver DNA loops across its membrane,
#   step back out to paired dishes (Comparison/Control vs Added gene), and finally
#   settle on the full HopLadder beside the single matched dish pair.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what drives it):
#   s00_hook           Dish appears, zooms into one cell; DNA segments highlight; TEAL gene outlined with "Gene off" and "?".
#   s02_g7_add         Dimmer dial ValueTracker (0->1) turns up; lamp brightens, "Gene off"->"Gene active", AMBER dots spawn; second beat adds extra AMBER dots from existing level; clears back to off.
#   s03_hs_delivery    Badge hops Grade 7->High school; pipette dispenses DNA loops; VIOLET pulse sweeps between electrodes; membrane gaps open so some loops cross in, then gaps close.
#   s04_hs_expression  Delivered loop moves into nucleus beside DNA strip; PALE BLUE message copies off TEAL segment and exits; AMBER dots appear near message; inset adds external AMBER protein binding boundary.
#   s05_hs_uses        Main dish shrinks left; three schematic field icons (plant sheet, clustered dish, nerve junction) appear one per clause and clear.
#   s06_col_count      Badge hops High school->College; two identical dishes receive VIOLET pulses & loops (TEAL only on right); protein checks appear side-by-side; shared stopwatch sweeps & cell-counting ring sweeps both dishes.
#   s07_col_predict    Same dishes reveal unequal endpoint cell counts (7 vs 13, no division animated) with "What can we conclude?" and shared label.
#   s09_col_answer     Right cell group outlined, "Sufficiency" linked to TEAL gene; two small "Possible" schematic sequences step through survival then division, returning to endpoint.
#   s10_grad_control   Badge hops College->Graduate; rewind to delivery with equal pulses & DNA ("Same DNA, minus gene" left); equal-count endpoint ("No effect detected") then second "Repeat" pair with seeded jitter.
#   s11_grad_context   Paired dishes bracketed "These cells, this stage"; zooms into one cell showing AMBER among existing gray components; pulls back to excess-AMBER inset with "?" and "Amount matters".
#   s12_grad_necessity Separate native "Gene normally active" pair: TEAL segment is excised from right DNA strip, AMBER fades over time, endpoint drops to fewer cells (12 vs 6), labeled "Necessity".
#   s13_grad_enabled   Dish stays left; three schematic icons (organizer territories, nerve guidance cue, cell reprogramming arrow) appear one per clause and clear.
#   s14_close          Corner badge grows into full HopLadder (here=3); four rung titles fill on word cues; paired endpoint dishes settle right and opening "?" resolves.
# ==============================================================================

from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# Film concept colours
DNA_TEAL = "#3FB8C0"
PROTEIN_AMBER = "#F29E38"
CELL_GRAY = "#B8C0CE"
OTHER_GENE = "#5E6878"
PULSE_VIOLET = "#A78BFA"
MSG_BLUE = "#8ECAE6"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ shared helpers
def level_badge(level_index):
    """Mini HopLadder badge fixed in top-left safe zone (x -6.3..-3.6, y 1.7..3.5).
    Four rungs, simplest at bottom; current rung in GOLD with Hex standing on it.
    Returns a VGroup with attributes: .rails, .rungs, .gold, .hex, .label, .ladder, .level_index.
    """
    x_c = -5.78
    half = 0.22
    y_bot = 1.98
    sp = 0.38
    rung_y = lambda i: y_bot + i * sp

    rails = VGroup(
        Line([x_c - half, y_bot - 0.14, 0], [x_c - half, rung_y(3) + 0.36, 0], color=TEXT, stroke_width=2.6),
        Line([x_c + half, y_bot - 0.14, 0], [x_c + half, rung_y(3) + 0.36, 0], color=TEXT, stroke_width=2.6),
    )
    rungs = VGroup(*[
        Line([x_c - half, rung_y(i), 0], [x_c + half, rung_y(i), 0], color=TEXT, stroke_width=3.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold = Line([x_c - half * 0.85, rung_y(level_index), 0],
                [x_c + half * 0.85, rung_y(level_index), 0],
                color=GOLD, stroke_width=4.0)
    gold.layout_ok = True

    hx = hex_mascot(0.32)
    hx.move_to([x_c, rung_y(level_index) + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    lab = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    # Keep level label compact inside x <= -3.4
    if lab.width > 1.95:
        lab.scale(1.95 / lab.width)
    lab.move_to([x_c + half + 0.22, rung_y(level_index), 0], aligned_edge=LEFT)
    if lab.get_top()[1] > 3.55:
        lab.shift(DOWN * (lab.get_top()[1] - 3.55))
    lab.layout_ok = True

    g = VGroup(rails, rungs, gold, hx, lab)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = lab
    g.x_c = x_c
    g.half = half
    g.y_bot = y_bot
    g.sp = sp
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hop Hex up one rung on the corner badge, move gold, swap level label, pulse scale once."""
    rung_y = lambda i: badge.y_bot + i * badge.sp
    new_gold_pos = np.array([badge.x_c, rung_y(new_level), 0])
    new_hex_pos = np.array([badge.x_c, rung_y(new_level) + badge.hex.height / 2 + 0.03, 0])

    new_lab = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    if new_lab.width > 1.95:
        new_lab.scale(1.95 / new_lab.width)
    new_lab.move_to([badge.x_c + badge.half + 0.22, rung_y(new_level), 0], aligned_edge=LEFT)
    if new_lab.get_top()[1] > 3.55:
        new_lab.shift(DOWN * (new_lab.get_top()[1] - 3.55))
    new_lab.layout_ok = True

    old_lab = badge.label
    anchor = badge.get_center()
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(new_hex_pos),
        badge.gold.animate.move_to(new_gold_pos),
        swap(old_lab, new_lab, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(old_lab)
    badge.add(new_lab)
    badge.label = new_lab
    badge.level_index = new_level
    scene.play(
        badge.animate.scale(1.18, about_point=anchor),
        run_time=0.14,
        rate_func=there_and_back,
    )


def make_dish_cells(n, radius=1.55, seed=7, cell_r=0.22, center=ORIGIN):
    """Deterministic, non-overlapping schematic cells inside a dish circle."""
    rng = np.random.default_rng(seed)
    pts = []
    max_r = radius - cell_r * 1.45
    attempts = 0
    while len(pts) < n and attempts < 4000:
        attempts += 1
        ang = rng.uniform(0, TAU)
        rr = max_r * np.sqrt(rng.uniform(0.0, 1.0))
        cand = np.array([rr * np.cos(ang), rr * np.sin(ang), 0.0])
        if all(np.linalg.norm(cand - p) >= cell_r * 2.25 for p in pts):
            pts.append(cand)
    cells = VGroup()
    c_arr = np.array(center, dtype=float)
    for p in pts:
        outer = Circle(radius=cell_r, color=CELL_GRAY, stroke_width=3.0,
                       fill_color=CELL_GRAY, fill_opacity=0.26)
        nuc = Circle(radius=cell_r * 0.36, color=GREY, stroke_width=1.8,
                     fill_color=GREY, fill_opacity=0.34)
        cells.add(VGroup(outer, nuc).move_to(c_arr + p))
    return cells


def make_dish(n, radius=1.55, seed=7, cell_r=0.22, center=ORIGIN, rim_color=CELL_GRAY, label=None, label_pos=UP):
    """A schematic culture dish with rim, faint base tint, deterministic cells, and optional label."""
    c_arr = np.array(center, dtype=float)
    rim = Circle(radius=radius, color=rim_color, stroke_width=3.8, fill_color="#1c2230", fill_opacity=0.95).move_to(c_arr)
    inner_rim = Circle(radius=radius - 0.08, color=GREY, stroke_width=1.4, stroke_opacity=0.5).move_to(c_arr)
    cells = make_dish_cells(n, radius=radius - 0.1, seed=seed, cell_r=cell_r, center=c_arr)
    g = VGroup(rim, inner_rim, cells)
    g.rim = rim
    g.cells = cells
    g.label_mob = None
    if label:
        lb = T(label, size=28, color=TEXT, weight=BOLD).next_to(rim, label_pos, buff=0.22)
        g.add(lb)
        g.label_mob = lb
    return g


def make_dna_strip(width=3.4, height=0.34, center=ORIGIN, teal_index=2, include_teal=True):
    """Segmented schematic DNA strip: 5 segments, one is the TEAL chosen gene (optional)."""
    n_seg = 5
    gap = 0.08
    seg_w = (width - gap * (n_seg - 1)) / n_seg
    backbone = Line(LEFT * (width / 2 + 0.18), RIGHT * (width / 2 + 0.18), color=GREY, stroke_width=3.5)
    segs = VGroup()
    teal_seg = None
    for i in range(n_seg):
        x = -width / 2 + seg_w / 2 + i * (seg_w + gap)
        if i == teal_index and include_teal:
            col, op = DNA_TEAL, 0.35
            s = RoundedRectangle(corner_radius=0.06, width=seg_w, height=height,
                                 stroke_color=col, stroke_width=3.0, fill_color=col, fill_opacity=op)
            teal_seg = s
        elif i == teal_index and not include_teal:
            # Empty gap placeholder when gene is excised
            s = DashedVMobject(RoundedRectangle(corner_radius=0.06, width=seg_w, height=height,
                                                stroke_color=GREY, stroke_width=1.8), num_dashes=10)
        else:
            col, op = OTHER_GENE, 0.28
            s = RoundedRectangle(corner_radius=0.06, width=seg_w, height=height,
                                 stroke_color=col, stroke_width=2.0, fill_color=col, fill_opacity=op)
        s.move_to([x, 0, 0])
        segs.add(s)
    g = VGroup(backbone, segs).move_to(center)
    g.backbone = backbone
    g.segs = segs
    g.teal_seg = teal_seg
    return g


def make_zoomed_cell(center=ORIGIN, radius=2.15, nuc_radius=1.18, dna_width=2.0, include_teal=True):
    """Large schematic cell with nucleus and segmented DNA strip inside."""
    c_arr = np.array(center, dtype=float)
    membrane = Circle(radius=radius, color=CELL_GRAY, stroke_width=4.4,
                      fill_color=CELL_GRAY, fill_opacity=0.14).move_to(c_arr)
    nucleus = Circle(radius=nuc_radius, color=GREY, stroke_width=2.8,
                     fill_color="#1f2738", fill_opacity=0.92).move_to(c_arr + LEFT * 0.1 + UP * 0.05)
    dna = make_dna_strip(width=dna_width, height=0.28, center=nucleus.get_center(), include_teal=include_teal)
    g = VGroup(membrane, nucleus, dna)
    g.membrane = membrane
    g.nucleus = nucleus
    g.dna = dna
    return g


def make_dna_loop(radius=0.22, has_teal=True, center=ORIGIN):
    """Schematic plasmid DNA loop with optional TEAL chosen-gene arc."""
    ring = Circle(radius=radius, color=GREY, stroke_width=3.2).move_to(center)
    g = VGroup(ring)
    if has_teal:
        arc = Arc(radius=radius, start_angle=0.25, angle=1.45, color=DNA_TEAL, stroke_width=5.6).move_arc_center_to(center)
        g.add(arc)
        g.teal_arc = arc
    else:
        g.teal_arc = None
    g.ring = ring
    return g


def make_amber_dots(positions, radius=0.085):
    """Small AMBER protein dots at given positions."""
    return VGroup(*[
        Dot(np.array(p, dtype=float), radius=radius, color=PROTEIN_AMBER)
        for p in positions
    ])


def make_electrode(x, y_top=2.3, y_bot=-2.3, width=0.22):
    bar = RoundedRectangle(corner_radius=0.06, width=width, height=y_top - y_bot,
                           stroke_color=TEXT, stroke_width=2.2,
                           fill_color="#2a3140", fill_opacity=0.95)
    bar.move_to([x, (y_top + y_bot) / 2, 0])
    return bar


def make_dimmer_dial(tracker, center, radius=0.78):
    """Schematic rotary dimmer dial (0..1) paired with an AMBER lamp whose glow is driven by tracker."""
    c = np.array(center, dtype=float)
    base = Circle(radius=radius, color=GREY, stroke_width=3.0, fill_color="#181c26", fill_opacity=0.95).move_to(c)
    track = Arc(radius=radius * 0.78, start_angle=PI * 1.25, angle=-PI * 1.5, arc_center=c,
                stroke_color=OTHER_GENE, stroke_width=6.0)
    arc = always_redraw(lambda: Arc(
        radius=radius * 0.78,
        start_angle=PI * 1.25,
        angle=-PI * 1.5 * max(0.01, min(1.0, tracker.get_value())),
        arc_center=c,
        stroke_color=PROTEIN_AMBER,
        stroke_width=6.5,
    ))
    knob = always_redraw(lambda: Line(
        c,
        c + radius * 0.62 * np.array([
            np.cos(PI * 1.25 - PI * 1.5 * max(0.0, min(1.0, tracker.get_value()))),
            np.sin(PI * 1.25 - PI * 1.5 * max(0.0, min(1.0, tracker.get_value()))),
            0.0,
        ]),
        color=TEXT,
        stroke_width=4.5,
    ))
    lamp_c = c + UP * (radius + 0.68)
    lamp_ring = Circle(radius=0.34, color=GREY, stroke_width=2.5, fill_color="#181c26", fill_opacity=1.0).move_to(lamp_c)
    lamp_fill = always_redraw(lambda: Circle(
        radius=0.30,
        stroke_width=0,
        fill_color=PROTEIN_AMBER,
        fill_opacity=0.05 + 0.90 * max(0.0, min(1.0, tracker.get_value())),
    ).move_to(lamp_c))
    lab_off = T("OFF", size=22, color=GREY).move_to(c + LEFT * 0.68 + DOWN * 1.04)
    lab_on = T("ON", size=22, color=PROTEIN_AMBER).move_to(c + RIGHT * 0.68 + DOWN * 1.04)
    g = VGroup(base, track, arc, knob, lamp_ring, lamp_fill, lab_off, lab_on)
    return g


def make_stopwatch(tracker, center=ORIGIN, radius=0.46):
    """Analog stopwatch with NO numbers; sweeping hand driven by tracker (0..1)."""
    c = np.array(center, dtype=float)
    face = Circle(radius=radius, color=TEXT, stroke_width=3.0, fill_color="#161b25", fill_opacity=0.95).move_to(c)
    stem = Rectangle(width=0.14, height=0.14, color=TEXT, stroke_width=2.0, fill_color=TEXT, fill_opacity=0.8).next_to(face, UP, buff=0.0)
    ticks = VGroup(*[
        Line(
            c + (radius - 0.11) * np.array([np.cos(a), np.sin(a), 0]),
            c + (radius - 0.03) * np.array([np.cos(a), np.sin(a), 0]),
            color=GREY, stroke_width=2.0,
        )
        for a in np.linspace(0, TAU, 8, endpoint=False)
    ])
    hand = always_redraw(lambda: Line(
        c,
        c + (radius - 0.14) * np.array([
            np.cos(PI / 2 - TAU * tracker.get_value()),
            np.sin(PI / 2 - TAU * tracker.get_value()),
            0.0,
        ]),
        color=GOLD, stroke_width=3.8,
    ))
    dot = Dot(c, radius=0.045, color=TEXT)
    return VGroup(stem, face, ticks, hand, dot)


# ------------------------------------------------------------------ scenes
class S00Hook(SpokenScene):
    def construct(self):
        dish = make_dish(16, radius=2.65, seed=11, cell_r=0.30, center=ORIGIN)
        tag = scope_tag("schematic")
        self.add(dish, tag)

        # Highlight several cells gently as "use many genes at once"
        self.at("many genes")
        zoom_cell = make_zoomed_cell(center=ORIGIN, radius=2.35, nuc_radius=1.38, dna_width=2.35)
        self.play(
            FadeOut(dish, scale=1.35),
            FadeIn(zoom_cell, scale=0.72),
            run_time=1.35,
            rate_func=smooth,
        )

        # Briefly illuminate the non-chosen gene segments to show multiple genes in use
        other_hl = VGroup(*[
            s.copy().set_stroke(color=TEXT, width=3.5)
            for i, s in enumerate(zoom_cell.dna.segs) if i != 2
        ])
        self.play(Create(other_hl), run_time=0.65)
        self.play(FadeOut(other_hl), run_time=0.4)

        self.at("single gene")
        ts = zoom_cell.dna.teal_seg
        outline = SurroundingRectangle(ts, color=DNA_TEAL, stroke_width=4.0, buff=0.07, corner_radius=0.08)
        off_lab = T("Gene off", size=28, color=DNA_TEAL, weight=BOLD).next_to(ts, DOWN, buff=0.45)
        self.play(Create(outline), FadeIn(off_lab, shift=UP * 0.1), run_time=0.65)

        self.at("can do")
        qmark = T("?", size=68, color=GOLD, weight=BOLD).next_to(zoom_cell.membrane, RIGHT, buff=0.55)
        self.play(FadeIn(qmark, scale=0.8), run_time=0.45)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Misexpression and Gain-of-Function Tests"


class S02G7Add(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        cell = make_zoomed_cell(center=LEFT * 1.15 + DOWN * 0.25, radius=2.15, nuc_radius=1.18, dna_width=2.05)
        ts = cell.dna.teal_seg
        off_lab = T("Gene off", size=24, color=DNA_TEAL, weight=BOLD).next_to(ts, DOWN, buff=0.14)
        self.add(badge, tag, cell, off_lab)

        # Beat 1: Misexpression
        self.at("misexpression")
        mis_lab = T("Misexpression", size=34, color=TEXT, weight=BOLD).move_to([0.9, 2.85, 0])
        gene_hl = SurroundingRectangle(ts, color=DNA_TEAL, stroke_width=3.8, buff=0.06, corner_radius=0.08)
        self.play(FadeIn(mis_lab, shift=DOWN * 0.1), Create(gene_hl), run_time=0.8)

        # Bring in dimmer dial (still OFF) and start turning up as narration reaches "produce" / "protein"
        self.at("produce")
        dial_val = ValueTracker(0.0)
        dimmer = make_dimmer_dial(dial_val, center=RIGHT * 3.25 + DOWN * 0.55, radius=0.78)
        dot_coords = [
            cell.get_center() + np.array([1.28, 0.72, 0]),
            cell.get_center() + np.array([1.58, 0.35, 0]),
            cell.get_center() + np.array([1.45, -0.15, 0]),
            cell.get_center() + np.array([1.68, -0.58, 0]),
            cell.get_center() + np.array([1.22, -0.88, 0]),
            cell.get_center() + np.array([0.85, -1.25, 0]),
            cell.get_center() + np.array([1.52, -1.08, 0]),
        ]
        # Dots appear strictly according to dial_val
        live_dots = VGroup(*[
            always_redraw(lambda i=i, p=p: Dot(
                p, radius=0.095, color=PROTEIN_AMBER,
                fill_opacity=1.0 if dial_val.get_value() >= (i + 1) / (len(dot_coords) + 1) else 0.0,
            ))
            for i, p in enumerate(dot_coords)
        ])
        arrow = Arrow(ts.get_top() + UP * 0.04, dot_coords[0] + LEFT * 0.14 + DOWN * 0.04,
                      color=PROTEIN_AMBER, stroke_width=4.0, buff=0.05)
        self.play(FadeOut(gene_hl), FadeIn(dimmer), run_time=0.55)

        self.at("protein")
        active_lab = T("Gene active", size=24, color=PROTEIN_AMBER, weight=BOLD).move_to(off_lab)
        self.add(live_dots)
        self.play(
            GrowArrow(arrow),
            dial_val.animate.set_value(0.38),
            swap(off_lab, active_lab, run_time=0.85),
            run_time=1.8,
            rate_func=smooth,
        )

        # Turn dimmer switch further up
        self.at("dimmer switch")
        self.play(
            dial_val.animate.set_value(0.88),
            run_time=2.0,
            rate_func=smooth,
        )

        # Beat 2: Gain of function (existing protein -> extra protein)
        self.at("gain")
        self.play(FadeOut(mis_lab), FadeOut(dimmer), FadeOut(arrow), run_time=0.55)
        live_dots.clear_updaters()
        for d in live_dots:
            d.clear_updaters()
        self.remove(live_dots)

        self.at("making extra")
        base_dots = make_amber_dots(dot_coords[:3], radius=0.095)
        gof_lab = T("Gain of function", size=34, color=PROTEIN_AMBER, weight=BOLD).move_to([0.9, 2.85, 0])
        dial_val2 = ValueTracker(0.32)
        dimmer2 = make_dimmer_dial(dial_val2, center=RIGHT * 3.25 + DOWN * 0.55, radius=0.78)
        extra_coords = dot_coords[3:] + [
            cell.get_center() + np.array([1.05, 1.18, 0]),
            cell.get_center() + np.array([1.72, 0.02, 0]),
            cell.get_center() + np.array([0.45, -1.52, 0]),
        ]
        extra_dots = VGroup(*[
            always_redraw(lambda i=i, p=p: Dot(
                p, radius=0.095, color=PROTEIN_AMBER,
                fill_opacity=1.0 if dial_val2.get_value() >= 0.38 + i * 0.09 else 0.0,
            ))
            for i, p in enumerate(extra_coords)
        ])
        self.play(FadeIn(base_dots), FadeIn(gof_lab), FadeIn(dimmer2), run_time=0.6)
        self.add(extra_dots)
        self.play(dial_val2.animate.set_value(1.0), run_time=2.4, rate_func=smooth)

        # Beat 3: Clear back to original Gene off cell before next scene
        self.at("watch what changes")
        off_lab2 = T("Gene off", size=24, color=DNA_TEAL, weight=BOLD).move_to(active_lab)
        self.play(
            FadeOut(dimmer2),
            FadeOut(base_dots),
            FadeOut(extra_dots),
            FadeOut(gof_lab),
            swap(active_lab, off_lab2, run_time=0.65),
            run_time=1.1,
        )
        self.finish()


class S03HsDelivery(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        # Cell boundary centered slightly down/right to leave room for badge
        cell_c = RIGHT * 0.55 + DOWN * 0.35
        cell = make_zoomed_cell(center=cell_c, radius=2.1, nuc_radius=1.02, dna_width=1.78)
        off_lab = T("Gene off", size=24, color=DNA_TEAL).next_to(cell.dna.teal_seg, DOWN, buff=0.22)
        neighbor = Circle(radius=0.72, color=CELL_GRAY, stroke_width=2.8, fill_color=CELL_GRAY, fill_opacity=0.07).move_to(LEFT * 4.2 + DOWN * 1.65)
        neighbor_n = Circle(radius=0.28, color=GREY, stroke_width=1.8).move_to(neighbor)
        self.add(badge, tag, cell, off_lab, neighbor, neighbor_n)

        # Hex hops Grade 7 -> High school on "to make the"
        self.at("to make the")
        hop_badge(self, badge, 1, run_time=0.6)

        # Pipette tip dispenses DNA loops outside cell
        self.at("place")
        pipette = Polygon(
            [-3.9, 1.55, 0], [-2.55, 1.05, 0], [-2.25, 0.72, 0], [-2.38, 0.60, 0], [-3.9, 1.10, 0],
            color=TEXT, stroke_width=2.5, fill_color="#2a3140", fill_opacity=0.92,
        )
        self.play(FadeIn(pipette, shift=RIGHT * 0.35 + DOWN * 0.2), run_time=0.55)

        loop_starts = [
            [-2.15, 0.52, 0],
            [-1.95, -0.15, 0],
            [-2.18, -0.82, 0],
            [-2.62, 0.05, 0],
            [-2.85, -0.62, 0],
        ]
        loops = VGroup(*[make_dna_loop(radius=0.20, has_teal=True, center=p) for p in loop_starts])
        self.play(LaggedStart(*[FadeIn(lp, scale=0.6) for lp in loops], lag_ratio=0.14), run_time=1.0)
        self.play(FadeOut(pipette, shift=LEFT * 0.3 + UP * 0.15), run_time=0.45)

        self.at("switched on")
        seg_lab = T("Chosen gene, switched on", size=26, color=DNA_TEAL, weight=BOLD).move_to([0.9, 2.55, 0])
        seg_arr = Arrow(seg_lab.get_bottom() + LEFT * 1.15, loops[0].get_top() + UP * 0.06,
                        color=DNA_TEAL, stroke_width=2.8, buff=0.05)
        self.play(FadeIn(seg_lab), GrowArrow(seg_arr), run_time=0.65)

        # Flanking electrodes and VIOLET pulse
        self.at("electric pulses")
        el_l = make_electrode(-3.25, y_top=1.55, y_bot=-2.25)
        el_r = make_electrode(3.85, y_top=1.55, y_bot=-2.25)
        self.play(FadeIn(el_l), FadeIn(el_r), run_time=0.5)

        # Sweep two brief violet pulse waves between electrodes
        for _ in range(2):
            wave = Rectangle(width=0.35, height=3.6, stroke_width=0, fill_color=PULSE_VIOLET, fill_opacity=0.28)
            wave.move_to([-2.95, -0.35, 0])
            self.play(wave.animate.move_to([3.55, -0.35, 0]), run_time=0.55, rate_func=linear)
            self.play(FadeOut(wave), run_time=0.15)

        # Temporary openings in cell membrane: swap solid rim for 3 arcs with clean rounded caps and subtle violet pore glows
        self.at("temporary paths")
        r_mem = 2.1
        # Angles around the left side of the membrane (PI = left): two clean narrow pores
        gap_spans = [(PI - 0.30, PI - 0.14), (PI + 0.16, PI + 0.32)]
        mem_arcs = VGroup(
            Arc(radius=r_mem, start_angle=gap_spans[0][1], angle=(gap_spans[1][0] - gap_spans[0][1]),
                arc_center=cell_c, color=CELL_GRAY, stroke_width=4.4),
            Arc(radius=r_mem, start_angle=gap_spans[1][1], angle=(TAU + gap_spans[0][0] - gap_spans[1][1]),
                arc_center=cell_c, color=CELL_GRAY, stroke_width=4.4),
        )
        for a in mem_arcs:
            a.set_cap_style(CapStyleType.ROUND)
        pore_glows = VGroup(*[
            Arc(radius=r_mem, start_angle=a0, angle=(a1 - a0), arc_center=cell_c,
                color=PULSE_VIOLET, stroke_width=7.5, stroke_opacity=0.65)
            for a0, a1 in gap_spans
        ])
        mem_arcs.set_z_index(1)
        pore_glows.set_z_index(2)
        loops.set_z_index(3)
        pore_lab = T("Temporary openings", size=24, color=PULSE_VIOLET).move_to([-1.85, -2.55, 0])
        self.play(
            FadeOut(cell.membrane),
            FadeIn(mem_arcs),
            FadeIn(pore_glows),
            FadeIn(pore_lab),
            run_time=0.65,
        )
        # Drift the two entering loops cleanly up to the pore mouths while openings are active
        p_top = cell_c + r_mem * np.array([np.cos(PI - 0.22), np.sin(PI - 0.22), 0]) + LEFT * 0.25
        p_bot = cell_c + r_mem * np.array([np.cos(PI + 0.24), np.sin(PI + 0.24), 0]) + LEFT * 0.25
        self.play(
            loops[0].animate.move_to(p_top),
            loops[2].animate.move_to(p_bot),
            FadeOut(seg_lab),
            FadeOut(seg_arr),
            run_time=1.0,
            rate_func=smooth,
        )

        # Some DNA loops cross into the cell; others remain outside
        self.at("can enter")
        self.play(
            loops[0].animate.move_to(cell_c + np.array([-1.32, 0.32, 0])),
            loops[2].animate.move_to(cell_c + np.array([-1.28, -0.58, 0])),
            run_time=0.95,
            rate_func=smooth,
        )
        # Openings close after pulses
        self.play(
            FadeOut(mem_arcs),
            FadeOut(pore_glows),
            FadeIn(cell.membrane),
            FadeOut(pore_lab),
            run_time=0.55,
        )
        self.finish()


class S04HsExpression(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        cell_c = RIGHT * 0.1 + DOWN * 0.35
        cell = make_zoomed_cell(center=cell_c, radius=2.1, nuc_radius=1.02, dna_width=1.78)
        off_lab = T("Gene off", size=24, color=DNA_TEAL).next_to(cell.dna.teal_seg, DOWN, buff=0.22)
        neighbor = Circle(radius=0.68, color=CELL_GRAY, stroke_width=2.8, fill_color=CELL_GRAY, fill_opacity=0.07).move_to(LEFT * 4.25 + DOWN * 1.65)
        neighbor_n = Circle(radius=0.26, color=GREY, stroke_width=1.8).move_to(neighbor)
        # Loops matching end of s03 (2 inside + 3 outside = 5 total)
        lp_in1 = make_dna_loop(radius=0.20, has_teal=True, center=cell_c + np.array([-1.32, 0.32, 0]))
        lp_in2 = make_dna_loop(radius=0.20, has_teal=True, center=cell_c + np.array([-1.28, -0.58, 0]))
        lp_out = VGroup(
            make_dna_loop(radius=0.20, has_teal=True, center=[-1.95, -0.15, 0]),
            make_dna_loop(radius=0.20, has_teal=True, center=[-2.62, 0.05, 0]),
            make_dna_loop(radius=0.20, has_teal=True, center=[-2.85, -0.62, 0]),
        )
        self.add(badge, tag, cell, off_lab, neighbor, neighbor_n, lp_in1, lp_in2, lp_out)

        self.at("electroporation")
        ep_lab = T("Electroporation", size=34, color=PULSE_VIOLET, weight=BOLD).move_to([0.6, 2.75, 0])
        self.play(FadeIn(ep_lab, shift=DOWN * 0.1), run_time=0.55)

        # Follow one delivered loop into the nucleus beside the cell's own DNA strip
        self.at("inside")
        self.play(
            FadeOut(ep_lab),
            lp_in1.animate.move_to(cell.nucleus.get_center() + UP * 0.56 + LEFT * 0.16),
            run_time=1.0,
            rate_func=smooth,
        )

        # Copy gene into a PALE BLUE message strand (kept well inside nucleus; label placed cleanly above cell)
        self.at("copy")
        msg_line = VMobject(color=MSG_BLUE, stroke_width=5.0)
        msg_pts = [np.array([x, 0.06 * np.sin(x * 11.0), 0.0]) for x in np.linspace(0, 0.56, 14)]
        msg_line.set_points_as_corners(msg_pts).move_to(cell.nucleus.get_center() + UP * 0.36 + RIGHT * 0.34)
        msg_lab_target = cell_c + np.array([0.85, 2.35, 0])
        msg_lab = T("Message", size=24, color=MSG_BLUE, weight=BOLD).move_to(msg_lab_target)
        self.play(Create(msg_line), FadeIn(msg_lab), run_time=0.85)

        # Message exits nucleus into open cytoplasm, clear of both nucleus and outer membrane
        self.at("message")
        cyto_msg_pos = cell_c + np.array([1.28, 0.12, 0])
        self.play(
            msg_line.animate.move_to(cyto_msg_pos),
            run_time=1.2,
            rate_func=smooth,
        )

        # AMBER protein dots appear near the message
        self.at("make protein")
        p_coords = [
            cyto_msg_pos + np.array([-0.14, -0.34, 0]),
            cyto_msg_pos + np.array([0.16, -0.44, 0]),
            cyto_msg_pos + np.array([0.32, -0.18, 0]),
            cyto_msg_pos + np.array([-0.04, -0.66, 0]),
            cyto_msg_pos + np.array([0.24, -0.76, 0]),
        ]
        proteins = make_amber_dots(p_coords, radius=0.09)
        p_lab = T("Protein", size=24, color=PROTEIN_AMBER, weight=BOLD).move_to(cell_c + np.array([2.65, -1.65, 0]))
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in proteins], lag_ratio=0.22), FadeIn(p_lab), run_time=1.4)

        # Separate inset: external AMBER protein binding boundary (no DNA, no electrodes)
        self.at("some tests")
        inset_box = RoundedRectangle(corner_radius=0.16, width=3.2, height=2.9,
                                     stroke_color=GREY, stroke_width=2.4, fill_color="#141822", fill_opacity=0.95)
        inset_box.move_to([4.55, -0.25, 0])
        inset_title = T("Or add protein", size=24, color=PROTEIN_AMBER, weight=BOLD).next_to(inset_box.get_top(), DOWN, buff=0.18)
        # Draw a filled schematic cell edge with small surface receptor docks
        cell_edge_c = np.array([3.35, -0.52, 0])
        cell_edge_r = 1.05
        # Filled sector/circle clipped visually on the left side of the inset
        cell_fill = Sector(radius=cell_edge_r, start_angle=-0.95, angle=1.9,
                           arc_center=cell_edge_c, fill_color=CELL_GRAY, fill_opacity=0.20, stroke_width=0)
        cell_edge = Arc(radius=cell_edge_r, start_angle=-0.95, angle=1.9,
                        arc_center=cell_edge_c, color=CELL_GRAY, stroke_width=4.4)
        cell_lbl = T("Cell", size=22, color=CELL_GRAY).move_to([3.65, -0.52, 0])
        bind_angles = [0.42, 0.0, -0.42]
        dot_r = 0.095
        ext_dots = make_amber_dots([
            [5.38, 0.08, 0],
            [5.52, -0.48, 0],
            [5.32, -1.04, 0],
        ], radius=dot_r)
        inset_g = VGroup(inset_box, inset_title, cell_fill, cell_edge, cell_lbl, ext_dots)
        self.play(FadeIn(inset_g, shift=LEFT * 0.25), run_time=0.6)

        self.at("outside")
        bind_targets = [
            cell_edge_c + (cell_edge_r + dot_r) * np.array([np.cos(a), np.sin(a), 0])
            for a in bind_angles
        ]
        self.play(*[ext_dots[i].animate.move_to(bind_targets[i]) for i in range(3)], run_time=0.9, rate_func=smooth)
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        dish = make_dish(12, radius=1.55, seed=11, cell_r=0.20, center=LEFT * 3.45 + DOWN * 0.45)
        self.add(badge, dish)

        # Icon 1: Plant-cell sheet
        self.at("plant")
        grid = VGroup()
        for r in range(2):
            for c in range(3):
                cell_sq = RoundedRectangle(corner_radius=0.06, width=0.52, height=0.42,
                                           stroke_color=CELL_GRAY, stroke_width=2.4,
                                           fill_color=CELL_GRAY, fill_opacity=0.14)
                cell_sq.move_to([c * 0.56 - 0.56, r * 0.46 - 0.23, 0])
                grid.add(cell_sq)
        l1 = T("Plant scientist", size=26, color=TEXT, weight=BOLD).next_to(grid, DOWN, buff=0.22)
        g1 = VGroup(grid, l1).move_to([0.95, 1.35, 0])
        self.play(FadeIn(g1, scale=0.85), run_time=0.55)

        # Icon 2: Culture dish of clustered cells
        self.at("cancer")
        c_rim = Circle(radius=0.72, color=CELL_GRAY, stroke_width=2.8, fill_color="#171b24", fill_opacity=0.9)
        rng = np.random.default_rng(21)
        cluster = VGroup(*[
            Circle(radius=0.14, color=CELL_GRAY, stroke_width=2.0, fill_color=CELL_GRAY, fill_opacity=0.22).move_to(
                [rng.uniform(-0.28, 0.28), rng.uniform(-0.26, 0.26), 0]
            )
            for _ in range(7)
        ])
        l2 = T("Cancer researcher", size=26, color=TEXT, weight=BOLD).next_to(c_rim, DOWN, buff=0.20)
        g2 = VGroup(c_rim, cluster, l2).move_to([4.15, 0.35, 0])
        self.play(FadeIn(g2, scale=0.85), run_time=0.55)

        # Icon 3: Junction between branching nerve-cell fibers
        self.at("neuroscientists")
        stem_l = Line([-0.85, 0.0, 0], [-0.12, 0.0, 0], color=CELL_GRAY, stroke_width=3.6)
        fork1 = Line([-0.12, 0.0, 0], [0.22, 0.32, 0], color=CELL_GRAY, stroke_width=3.2)
        fork2 = Line([-0.12, 0.0, 0], [0.22, -0.32, 0], color=CELL_GRAY, stroke_width=3.2)
        recv_top = Circle(radius=0.14, color=CELL_GRAY, stroke_width=2.6, fill_color=CELL_GRAY, fill_opacity=0.18).move_to([0.48, 0.36, 0])
        recv_bot = Circle(radius=0.14, color=CELL_GRAY, stroke_width=2.6, fill_color=CELL_GRAY, fill_opacity=0.18).move_to([0.48, -0.36, 0])
        l3 = T("Neuroscientist", size=26, color=TEXT, weight=BOLD).next_to(VGroup(stem_l, recv_top, recv_bot), DOWN, buff=0.24)
        g3 = VGroup(stem_l, fork1, fork2, recv_top, recv_bot, l3).move_to([1.15, -1.65, 0])
        self.play(FadeIn(g3, scale=0.85), run_time=0.55)

        self.wait(0.8)
        self.play(FadeOut(g1), FadeOut(g2), FadeOut(g3), dish.animate.move_to(DOWN * 0.25).scale(1.15), run_time=0.75)
        self.finish()


class S06ColCount(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        left_c = LEFT * 2.85 + DOWN * 0.2
        right_c = RIGHT * 2.85 + DOWN * 0.2
        # Identical starting cell arrangements
        dish_l = make_dish(7, radius=1.75, seed=42, cell_r=0.22, center=left_c, label="Comparison")
        dish_r = make_dish(7, radius=1.75, seed=42, cell_r=0.22, center=right_c, label="Added gene")
        self.add(badge, tag, dish_l, dish_r)

        # Hex hops High school -> College on "start with two"
        self.at("start with two")
        hop_badge(self, badge, 2, run_time=0.6)

        # Treat alike: violet pulses & matching loops
        self.at("treat them alike")
        wave_l = Circle(radius=1.72, stroke_color=PULSE_VIOLET, stroke_width=6.0, fill_color=PULSE_VIOLET, fill_opacity=0.18).move_to(left_c)
        wave_r = Circle(radius=1.72, stroke_color=PULSE_VIOLET, stroke_width=6.0, fill_color=PULSE_VIOLET, fill_opacity=0.18).move_to(right_c)
        loops_l = VGroup(*[make_dna_loop(radius=0.14, has_teal=False, center=left_c + p) for p in [[-0.95, 0.85, 0], [0.85, 0.72, 0]]])
        loops_r = VGroup(*[make_dna_loop(radius=0.14, has_teal=False, center=right_c + p) for p in [[-0.95, 0.85, 0], [0.85, 0.72, 0]]])
        self.play(FadeIn(wave_l), FadeIn(wave_r), FadeIn(loops_l), FadeIn(loops_r), run_time=0.45)
        self.play(FadeOut(wave_l), FadeOut(wave_r), run_time=0.4)

        # Only right dish's loops carry the TEAL chosen gene
        self.at("chosen gene")
        teal_arcs = VGroup(*[
            Arc(radius=0.14, start_angle=0.25, angle=1.45, color=DNA_TEAL, stroke_width=5.2).move_arc_center_to(lp.get_center())
            for lp in loops_r
        ])
        self.play(FadeIn(teal_arcs), run_time=0.55)

        # Check both for the new protein side-by-side
        self.at("check both")
        chk_l_box = RoundedRectangle(corner_radius=0.1, width=2.3, height=0.62, stroke_color=GREY, stroke_width=2.2, fill_color="#161a24", fill_opacity=0.95).move_to(left_c + DOWN * 2.45)
        chk_l_dot = Circle(radius=0.14, stroke_color=GREY, stroke_width=2.0).move_to(chk_l_box.get_left() + RIGHT * 0.42)
        chk_l_txt = T("None", size=24, color=GREY).next_to(chk_l_dot, RIGHT, buff=0.22)
        chk_l = VGroup(chk_l_box, chk_l_dot, chk_l_txt)

        chk_r_box = RoundedRectangle(corner_radius=0.1, width=2.3, height=0.62, stroke_color=PROTEIN_AMBER, stroke_width=2.4, fill_color="#161a24", fill_opacity=0.95).move_to(right_c + DOWN * 2.45)
        chk_r_dot = Dot(chk_r_box.get_left() + RIGHT * 0.42, radius=0.14, color=PROTEIN_AMBER)
        chk_r_txt = T("Detected", size=24, color=PROTEIN_AMBER, weight=BOLD).next_to(chk_r_dot, RIGHT, buff=0.22)
        chk_r = VGroup(chk_r_box, chk_r_dot, chk_r_txt)
        self.play(FadeIn(chk_l), FadeIn(chk_r), run_time=0.6)

        # Clear checks, run shared stopwatch & cell-counting sweep
        self.at("count")
        sw_t = ValueTracker(0.0)
        sw = make_stopwatch(sw_t, center=DOWN * 0.2, radius=0.52)
        cn_lab = T("Cell number", size=28, color=TEXT, weight=BOLD).move_to([0.0, -2.55, 0])
        self.play(FadeOut(chk_l), FadeOut(chk_r), FadeOut(loops_l), FadeOut(loops_r), FadeOut(teal_arcs), FadeIn(sw), FadeIn(cn_lab), run_time=0.5)
        self.play(sw_t.animate.set_value(1.0), run_time=1.3, rate_func=linear)

        # Brief counting sweep outlining cells in each dish (neutral TEXT color, never amber/gold)
        ring_l = VGroup(*[Circle(radius=0.28, color=TEXT, stroke_width=3.2).move_to(c) for c in dish_l.cells])
        ring_r = VGroup(*[Circle(radius=0.28, color=TEXT, stroke_width=3.2).move_to(c) for c in dish_r.cells])
        self.play(
            LaggedStart(*[Create(r) for r in ring_l], lag_ratio=0.08),
            LaggedStart(*[Create(r) for r in ring_r], lag_ratio=0.08),
            run_time=1.1,
        )
        self.play(FadeOut(ring_l), FadeOut(ring_r), run_time=0.35)
        self.finish()


CTRL_REPS = [7.0, 7.5, 6.5]
ADDED_REPS = [13.0, 12.0, 14.0]
CH_NEED = "Needed for growth?"
CH_ENOUGH = "Enough to raise cell number?"


def predict_choices(y=-2.75):
    """Two answer choices side by side (same place in s07, s08, s09)."""
    a = chip(CH_NEED, TEXT, 28)
    b = chip(CH_ENOUGH, TEXT, 28)
    row = VGroup(a, b).arrange(RIGHT, buff=0.35)
    fit(row, max_w=11.0)
    row.move_to([-0.6, y, 0])
    return a, b


def predict_plot_parts():
    """Replicate-count plot: y 'cells counted', groups control / added gene, dots and mean lines
    all computed from CTRL_REPS / ADDED_REPS."""
    P = Plot(box=(1.0, 6.1, -1.35, 1.75), xr=(0.3, 2.7), yr=(0, 16),
             xticks=[(1, "control"), (2, "added gene")], yticks=[0, 5, 10, 15],
             ylabel="cells counted", size=24, label_size=28)
    P.ylabel.set_color(TEXT)
    for tl in P.tick_labels:
        if tl.get_center()[1] < P.y0:
            tl.set_color(TEXT)
    jit = [-0.14, 0.0, 0.14]
    ctrl = VGroup(*[Dot(P.pt(1 + j, v), radius=0.11, color=CELL_GRAY, stroke_color=TEXT, stroke_width=2)
                    for j, v in zip(jit, CTRL_REPS)])
    added = VGroup(*[Dot(P.pt(2 + j, v), radius=0.11, color=CELL_GRAY, stroke_color=TEXT, stroke_width=2)
                     for j, v in zip(jit, ADDED_REPS)])
    m1, m2 = float(np.mean(CTRL_REPS)), float(np.mean(ADDED_REPS))
    mean1 = Line(P.pt(0.75, m1), P.pt(1.25, m1), color=TEXT, stroke_width=5)
    mean2 = Line(P.pt(1.75, m2), P.pt(2.25, m2), color=TEXT, stroke_width=5)
    return P, ctrl, added, mean1, mean2


PRED_L = LEFT * 5.1 + DOWN * 0.2
PRED_R = LEFT * 2.5 + DOWN * 0.2


def predict_dishes(final=True):
    dl = make_dish(7, radius=0.95, seed=42, cell_r=0.12, center=PRED_L, label="Comparison")
    dr = make_dish(13 if final else 7, radius=0.95, seed=77 if final else 42, cell_r=0.12, center=PRED_R,
                   label="Added gene")
    return dl, dr


def predict_shared():
    return T("Same start, treatment, time", size=24, color=TEXT).move_to([-3.85, -1.75, 0]).align_to([-6.1, 0, 0], LEFT)


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        dish_l, dish_r_start = predict_dishes(final=False)
        _, dish_r_end = predict_dishes(final=True)
        amber_r = make_amber_dots([c.get_center() + RIGHT * 0.05 + UP * 0.04 for c in dish_r_end.cells[:5]], radius=0.04)
        shared = predict_shared()
        P, ctrl, added, mean1, mean2 = predict_plot_parts()
        ch_a, ch_b = predict_choices()

        self.add(badge, tag, dish_l, dish_r_start)

        self.at("new protein")
        amber_start = make_amber_dots([c.get_center() + RIGHT * 0.05 + UP * 0.04 for c in dish_r_start.cells[:3]], radius=0.04)
        self.play(FadeIn(amber_start), FadeIn(shared), Create(P), run_time=0.7)

        # control replicates, then the added-gene replicates on "more cells" with the dish endpoint
        self.at("ends with")
        self.play(FadeIn(ctrl, lag_ratio=0.3), Create(mean1), run_time=0.5)

        self.at("more cells")
        self.play(
            FadeOut(dish_r_start.cells), FadeOut(amber_start),
            FadeIn(dish_r_end.cells), FadeIn(amber_r),
            FadeIn(added, lag_ratio=0.3), Create(mean2),
            run_time=0.75,
        )

        self.at("needed for growth")
        self.play(FadeIn(ch_a, shift=UP * 0.1), run_time=0.45)
        self.at("enough to raise")
        self.play(FadeIn(ch_b, shift=UP * 0.1), run_time=0.45)
        self.finish()


class S08PredictPause(PredictPause):
    QUESTION = "Same start, treatment, time"
    CARD = {"y": -1.75, "size": 24, "color": TEXT, "left": -6.1, "max_w": 4.6}
    RING_AT = (-0.3, -0.2, 0)
    SECONDS = 4.5

    def backdrop(self):
        dish_l, dish_r = predict_dishes(final=True)
        amber_r = make_amber_dots([c.get_center() + RIGHT * 0.05 + UP * 0.04 for c in dish_r.cells[:5]], radius=0.04)
        P, ctrl, added, mean1, mean2 = predict_plot_parts()
        ch_a, ch_b = predict_choices()
        return VGroup(scope_tag("schematic"), dish_l, dish_r, amber_r, P, ctrl, added, mean1, mean2, ch_a, ch_b)


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        left_c = LEFT * 2.85 + DOWN * 0.72
        right_c = RIGHT * 2.85 + DOWN * 0.72
        dish_l = make_dish(7, radius=1.52, seed=42, cell_r=0.19, center=left_c, label="Comparison")
        dish_r = make_dish(13, radius=1.52, seed=77, cell_r=0.19, center=right_c, label="Added gene")
        amber_r = make_amber_dots([c.get_center() + RIGHT * 0.08 + UP * 0.06 for c in dish_r.cells[:5]], radius=0.05)
        ch_a, ch_b = predict_choices(y=-3.0)
        self.add(badge, tag, dish_l, dish_r, amber_r, ch_a, ch_b)

        self.at("enough")
        green_box = ch_b[0]
        self.play(
            ch_a.animate.set_opacity(0.3),
            green_box.animate.set_stroke(GREEN, width=5).set_fill(GREEN, opacity=0.3),
            run_time=0.5,
        )

        self.at("adding the gene")
        gene_tag = chip("Chosen gene", color=DNA_TEAL, size=24).move_to([0.0, 2.55, 0])
        self.play(FadeIn(gene_tag, shift=DOWN * 0.08), run_time=0.55)

        self.at("cell number")
        outline = Circle(radius=1.65, color=DNA_TEAL, stroke_width=4.5).move_to(right_c)
        self.play(Create(outline), run_time=0.75)
        self.play(FadeOut(outline), run_time=0.4)

        self.at("sufficiency")
        suf = T("Sufficiency", size=34, color=TEXT, weight=BOLD).move_to([2.85, 2.55, 0])
        link = Arrow(gene_tag.get_right() + RIGHT * 0.08, suf.get_left() + LEFT * 0.08,
                     color=DNA_TEAL, stroke_width=3.0, buff=0.04)
        self.play(GrowArrow(link), FadeIn(suf), run_time=0.7)

        # Two side-by-side alternative schematic boxes so both can be read and compared without crossfade
        self.at("counting")
        pos_box1 = RoundedRectangle(corner_radius=0.12, width=4.05, height=1.22,
                                    stroke_color=GREY, stroke_width=2.2, fill_color="#151923", fill_opacity=0.95).move_to([-0.95, 2.58, 0])
        pos_lab1 = T("Possible: more survived", size=22, color=TEXT, weight=BOLD).next_to(pos_box1.get_top(), DOWN, buff=0.10)
        s_cells = VGroup(*[Circle(radius=0.14, color=CELL_GRAY, stroke_width=2.4, fill_color=CELL_GRAY, fill_opacity=0.26) for _ in range(3)]).arrange(RIGHT, buff=0.20).move_to(pos_box1.get_center() + DOWN * 0.20 + LEFT * 0.98)
        s_fade = VGroup(*[Circle(radius=0.14, color=CELL_GRAY, stroke_width=2.4, fill_color=CELL_GRAY, fill_opacity=0.26) for _ in range(3)]).arrange(RIGHT, buff=0.20).move_to(pos_box1.get_center() + DOWN * 0.20 + RIGHT * 0.98)
        arr_s = Arrow(s_cells.get_right() + RIGHT * 0.08, s_fade.get_left() + LEFT * 0.08,
                      color=TEXT, stroke_width=2.8, max_tip_length_to_length_ratio=0.35, buff=0.04)
        alt1 = VGroup(pos_box1, pos_lab1, s_cells, arr_s, s_fade)
        self.play(FadeOut(gene_tag), FadeOut(link), FadeOut(suf), FadeIn(alt1), run_time=0.55)

        self.at("survived")
        self.play(s_fade[0].animate.set_opacity(0.18), s_fade[2].animate.set_opacity(0.18), run_time=0.6)

        self.at("or")
        pos_box2 = RoundedRectangle(corner_radius=0.12, width=4.05, height=1.22,
                                    stroke_color=GREY, stroke_width=2.2, fill_color="#151923", fill_opacity=0.95).move_to([3.45, 2.58, 0])
        pos_lab2 = T("Possible: more divided", size=22, color=TEXT, weight=BOLD).next_to(pos_box2.get_top(), DOWN, buff=0.10)
        d_one = Circle(radius=0.15, color=CELL_GRAY, stroke_width=2.4, fill_color=CELL_GRAY, fill_opacity=0.26).move_to(pos_box2.get_center() + DOWN * 0.20 + LEFT * 0.85)
        d_two = VGroup(
            Circle(radius=0.14, color=CELL_GRAY, stroke_width=2.4, fill_color=CELL_GRAY, fill_opacity=0.26),
            Circle(radius=0.14, color=CELL_GRAY, stroke_width=2.4, fill_color=CELL_GRAY, fill_opacity=0.26),
        ).arrange(RIGHT, buff=0.18).move_to(pos_box2.get_center() + DOWN * 0.20 + RIGHT * 0.85)
        arr_d = Arrow(d_one.get_right() + RIGHT * 0.12, d_two.get_left() + LEFT * 0.12,
                      color=TEXT, stroke_width=2.8, max_tip_length_to_length_ratio=0.35, buff=0.04)
        alt2 = VGroup(pos_box2, pos_lab2, d_one, arr_d, d_two)
        self.play(FadeIn(alt2), run_time=0.5)
        self.finish()


class S10GradControl(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        left_c = LEFT * 2.85 + DOWN * 0.25
        right_c = RIGHT * 2.85 + DOWN * 0.25
        dish_l = make_dish(8, radius=1.65, seed=31, cell_r=0.20, center=left_c, label="Control")
        dish_r = make_dish(8, radius=1.65, seed=31, cell_r=0.20, center=right_c, label="Added gene")
        self.add(badge, tag, dish_l, dish_r)

        # Hex hops College -> Graduate on "electric pulses and"
        self.at("electric pulses and")
        hop_badge(self, badge, 3, run_time=0.6)

        # Rewind to identical pulses & equal amounts of DNA
        self.at("controls")
        wave_l = Circle(radius=1.62, stroke_color=PULSE_VIOLET, stroke_width=5.5, fill_color=PULSE_VIOLET, fill_opacity=0.16).move_to(left_c)
        wave_r = Circle(radius=1.62, stroke_color=PULSE_VIOLET, stroke_width=5.5, fill_color=PULSE_VIOLET, fill_opacity=0.16).move_to(right_c)
        self.play(FadeIn(wave_l), FadeIn(wave_r), run_time=0.45)
        self.play(FadeOut(wave_l), FadeOut(wave_r), run_time=0.4)

        self.at("equal amounts")
        loops_l = VGroup(*[make_dna_loop(radius=0.15, has_teal=False, center=left_c + p) for p in [[-0.85, 0.72, 0], [0.82, 0.65, 0]]])
        loops_r = VGroup(*[make_dna_loop(radius=0.15, has_teal=True, center=right_c + p) for p in [[-0.85, 0.72, 0], [0.82, 0.65, 0]]])
        self.play(FadeIn(loops_l), FadeIn(loops_r), run_time=0.65)

        self.at("minus the chosen gene")
        minus_lab = T("Same DNA, minus gene", size=26, color=GREY, weight=BOLD).move_to(left_c + DOWN * 2.25)
        self.play(FadeIn(minus_lab), run_time=0.55)

        # Equal counts endpoint -> No effect detected, AMBER still present on right
        self.at("if counts match")
        amber_r = make_amber_dots([c.get_center() + RIGHT * 0.08 + UP * 0.06 for c in dish_r.cells[:4]], radius=0.055)
        no_eff = T("No effect detected", size=30, color=TEXT, weight=BOLD).move_to([0.9, 2.55, 0])
        self.play(FadeOut(loops_l), FadeOut(loops_r), FadeIn(amber_r), FadeIn(no_eff), run_time=0.65)

        # Repeat with second matched pair (fresh labels >= 24pt, zero overlap)
        self.at("repeat")
        top_l = make_dish(8, radius=1.02, seed=31, cell_r=0.135, center=LEFT * 1.6 + UP * 1.38, label="Control", label_pos=UP)
        top_r = make_dish(8, radius=1.02, seed=31, cell_r=0.135, center=RIGHT * 1.6 + UP * 1.38, label="Added gene", label_pos=UP)
        top_amber = make_amber_dots([c.get_center() + RIGHT * 0.05 + UP * 0.04 for c in top_r.cells[:4]], radius=0.045)
        pair2_l = make_dish(8, radius=1.02, seed=91, cell_r=0.135, center=LEFT * 1.6 + DOWN * 1.48, label="Control", label_pos=DOWN)
        pair2_r = make_dish(8, radius=1.02, seed=91, cell_r=0.135, center=RIGHT * 1.6 + DOWN * 1.48, label="Added gene", label_pos=DOWN)
        pair2_amber = make_amber_dots([c.get_center() + RIGHT * 0.05 + UP * 0.04 for c in pair2_r.cells[:4]], radius=0.045)
        no_eff2 = T("No effect detected", size=26, color=TEXT, weight=BOLD).move_to([4.55, 1.38, 0])
        rep_lab = T("Repeat", size=28, color=GOLD, weight=BOLD).move_to([4.55, -1.48, 0])
        self.play(
            FadeOut(dish_l), FadeOut(dish_r), FadeOut(amber_r), FadeOut(minus_lab), FadeOut(no_eff),
            run_time=0.4,
        )
        self.play(
            FadeIn(top_l), FadeIn(top_r), FadeIn(top_amber), FadeIn(no_eff2),
            FadeIn(pair2_l), FadeIn(pair2_r), FadeIn(pair2_amber), FadeIn(rep_lab),
            run_time=0.75,
        )
        self.finish()


class S11GradContext(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        left_c = LEFT * 2.85 + DOWN * 0.25
        right_c = RIGHT * 2.85 + DOWN * 0.25
        dish_l = make_dish(7, radius=1.65, seed=42, cell_r=0.20, center=left_c, label="Control")
        dish_r = make_dish(13, radius=1.65, seed=77, cell_r=0.20, center=right_c, label="Added gene")
        amber_r = make_amber_dots([c.get_center() + RIGHT * 0.08 + UP * 0.06 for c in dish_r.cells[:5]], radius=0.05)
        self.add(badge, tag, dish_l, dish_r, amber_r)

        # Bracket right dish
        self.at("cells and stage")
        bracket = Brace(dish_r.rim, DOWN, color=GOLD, buff=0.14)
        b_lab = T("These cells, this stage", size=26, color=GOLD, weight=BOLD).next_to(bracket, DOWN, buff=0.12)
        self.play(GrowFromCenter(bracket), FadeIn(b_lab), run_time=0.65)

        # Zoom into one cell showing AMBER protein among existing gray components
        # Separate delivered DNA loop with TEAL segment sits beside the cell's own DNA strip (consistent with s03/s04)
        self.at("already contain")
        z_cell = make_zoomed_cell(center=ORIGIN + DOWN * 0.2, radius=1.95, nuc_radius=0.88, dna_width=1.45, include_teal=True)
        # Keep the cell's own DNA strip neutral grey (the added gene is on the separate delivered loop)
        z_cell.dna.teal_seg.set_stroke(color=OTHER_GENE, width=2.0).set_fill(color=OTHER_GENE, opacity=0.28)
        z_loop = make_dna_loop(radius=0.17, has_teal=True, center=z_cell.nucleus.get_center() + UP * 0.48 + RIGHT * 0.12)
        z_amber = make_amber_dots([
            [-1.35, 0.35, 0], [-1.15, -0.58, 0], [1.28, 0.22, 0], [1.08, -0.78, 0]
        ], radius=0.095)
        # Existing gray components (simple neutral shapes)
        z_existing = VGroup(
            RoundedRectangle(corner_radius=0.08, width=0.45, height=0.22, color=OTHER_GENE, stroke_width=2.2, fill_color=OTHER_GENE, fill_opacity=0.28).move_to([1.22, 0.72, 0]),
            Circle(radius=0.14, color=OTHER_GENE, stroke_width=2.2, fill_color=OTHER_GENE, fill_opacity=0.28).move_to([-0.92, 1.05, 0]),
            RoundedRectangle(corner_radius=0.08, width=0.38, height=0.24, color=OTHER_GENE, stroke_width=2.2, fill_color=OTHER_GENE, fill_opacity=0.28).move_to([0.35, -1.32, 0]),
            Circle(radius=0.13, color=OTHER_GENE, stroke_width=2.2, fill_color=OTHER_GENE, fill_opacity=0.28).move_to([-1.25, -0.15, 0]),
        )
        z_lab = T("Existing cell components", size=26, color=TEXT).move_to([0.0, -2.55, 0])
        zoom_group = VGroup(z_cell, z_loop, z_amber, z_existing, z_lab)
        self.play(
            FadeOut(dish_l), FadeOut(dish_r), FadeOut(amber_r), FadeOut(bracket), FadeOut(b_lab),
            FadeIn(zoom_group, scale=0.75),
            run_time=0.85,
        )

        # Pull back -> Too much protein inset cleanly to the right of shifted dishes (no dip to black)
        self.at("too much")
        dl2 = make_dish(7, radius=1.42, seed=42, cell_r=0.18, center=LEFT * 3.75 + DOWN * 0.35, label="Control")
        dr2 = make_dish(13, radius=1.42, seed=77, cell_r=0.18, center=LEFT * 0.35 + DOWN * 0.35, label="Added gene")
        am2 = make_amber_dots([c.get_center() + RIGHT * 0.06 + UP * 0.05 for c in dr2.cells[:5]], radius=0.045)
        inset_box = RoundedRectangle(corner_radius=0.14, width=3.6, height=2.7, stroke_color=PROTEIN_AMBER, stroke_width=2.6, fill_color="#141822", fill_opacity=0.96).move_to([4.15, 0.05, 0])
        inset_title = T("Amount matters", size=26, color=PROTEIN_AMBER, weight=BOLD).next_to(inset_box.get_top(), DOWN, buff=0.18)
        rng = np.random.default_rng(55)
        dense = make_amber_dots([[3.75 + rng.uniform(-0.65, 0.65), -0.15 + rng.uniform(-0.60, 0.50), 0] for _ in range(18)], radius=0.08)
        qm = T("?", size=58, color=GOLD, weight=BOLD).move_to([5.15, -0.15, 0])
        self.play(
            FadeOut(zoom_group, scale=0.75),
            FadeIn(dl2), FadeIn(dr2), FadeIn(am2),
            FadeIn(inset_box), FadeIn(inset_title),
            LaggedStart(*[FadeIn(d) for d in dense], lag_ratio=0.04),
            FadeIn(qm),
            run_time=1.1,
        )
        self.finish()


class S12GradNecessity(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        hdr = T("Gene normally active", size=30, color=DNA_TEAL, weight=BOLD).move_to([0.9, 2.75, 0])
        left_c = LEFT * 2.85 + DOWN * 0.25
        right_c = RIGHT * 2.85 + DOWN * 0.25
        dish_l = make_dish(12, radius=1.65, seed=61, cell_r=0.20, center=left_c, label="Normal control")
        dish_r = make_dish(12, radius=1.65, seed=61, cell_r=0.20, center=right_c, label="Test dish")
        amber_l = make_amber_dots([c.get_center() + RIGHT * 0.08 + UP * 0.06 for c in dish_l.cells[:6]], radius=0.055)
        amber_r = make_amber_dots([c.get_center() + RIGHT * 0.08 + UP * 0.06 for c in dish_r.cells[:6]], radius=0.055)
        # Small representative DNA strip under each dish
        strip_l = make_dna_strip(width=1.8, height=0.22, center=left_c + DOWN * 2.65, include_teal=True)
        strip_r = make_dna_strip(width=1.8, height=0.22, center=right_c + DOWN * 2.65, include_teal=True)
        self.add(badge, tag, hdr, dish_l, dish_r, amber_l, amber_r, strip_l, strip_r)

        self.at("necessity")
        nec_hdr = T("Necessity test", size=30, color=GOLD, weight=BOLD).move_to([0.9, 2.75, 0])
        hl_l = SurroundingRectangle(strip_l.teal_seg, color=DNA_TEAL, stroke_width=3.2, buff=0.06)
        hl_r = SurroundingRectangle(strip_r.teal_seg, color=DNA_TEAL, stroke_width=3.2, buff=0.06)
        self.play(swap(hdr, nec_hdr, run_time=0.6), Create(hl_l), Create(hl_r), run_time=0.8)
        self.play(FadeOut(hl_l), FadeOut(hl_r), run_time=0.55)

        # Remove TEAL segment from right dish's DNA strip and swap label to "Gene removed" simultaneously
        self.at("remove or block")
        teal_seg_r = strip_r.teal_seg
        gap_dash = DashedVMobject(
            RoundedRectangle(corner_radius=0.06, width=teal_seg_r.width, height=teal_seg_r.height,
                             stroke_color=GREY, stroke_width=1.8),
            num_dashes=10,
        ).move_to(teal_seg_r)
        removed_lab = T("Gene removed", size=28, color=TEXT, weight=BOLD).move_to(dish_r.label_mob)
        self.play(
            teal_seg_r.animate.shift(DOWN * 0.48).set_opacity(0.0),
            FadeIn(gap_dash),
            swap(dish_r.label_mob, removed_lab, run_time=0.65),
            run_time=1.35,
        )

        # Fade AMBER protein dots in right dish over time
        self.at("usually use it")
        self.play(FadeOut(amber_r), run_time=1.8)

        # Fewer cells in Gene removed dish at endpoint: fade 6 of the 12 existing cells in place
        self.at("fewer")
        fade_idx = [1, 3, 5, 7, 9, 11]
        to_fade = VGroup(*[dish_r.cells[i] for i in fade_idx])
        self.play(FadeOut(to_fade), run_time=1.1)

        self.at("supports necessity")
        nec_badge = chip("Necessity", color=GOLD, size=28).move_to([0.0, -0.25, 0])
        self.play(FadeIn(nec_badge, scale=0.85), run_time=0.55)
        self.finish()


class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        dish = make_dish(12, radius=1.55, seed=11, cell_r=0.20, center=LEFT * 3.45 + DOWN * 0.45)
        amber_d = make_amber_dots([c.get_center() + RIGHT * 0.08 + UP * 0.06 for c in dish.cells[:4]], radius=0.05)
        self.add(badge, dish, amber_d)

        # 1: Organizer signals (tissue sheet of adjacent cell territories)
        self.at("embryo patterning")
        t1 = Rectangle(width=0.78, height=0.68, color=CELL_GRAY, stroke_width=2.4, fill_color=CELL_GRAY, fill_opacity=0.14)
        t2 = Rectangle(width=0.78, height=0.68, color=TEXT, stroke_width=2.4, fill_color=GREY, fill_opacity=0.28).next_to(t1, RIGHT, buff=0.02)
        t_arr = Arrow(t1.get_center() + RIGHT * 0.15, t2.get_center() + LEFT * 0.15, color=TEXT, stroke_width=2.6, buff=0.02)
        l1 = T("Embryo-patterning signals", size=26, color=TEXT, weight=BOLD).next_to(VGroup(t1, t2), DOWN, buff=0.2)
        g1 = VGroup(t1, t2, t_arr, l1).move_to([1.25, 1.4, 0])
        self.play(FadeIn(g1, scale=0.85), run_time=0.55)

        # 2: Nerve guidance cues
        self.at("nerve steering")
        fiber = CurvedArrow([-0.65, -0.25, 0], [0.55, 0.25, 0], angle=-0.45, color=CELL_GRAY, stroke_width=3.6)
        cue = Dot([0.78, 0.32, 0], radius=0.12, color=TEXT)
        l2 = T("Nerve-steering cues", size=26, color=TEXT, weight=BOLD).next_to(VGroup(fiber, cue), DOWN, buff=0.22)
        g2 = VGroup(fiber, cue, l2).move_to([4.15, 0.05, 0])
        self.play(FadeIn(g2, scale=0.85), run_time=0.55)

        # 3: Cell reprogramming
        self.at("cell reprogramming")
        c_a = Circle(radius=0.34, color=CELL_GRAY, stroke_width=2.8, fill_color=CELL_GRAY, fill_opacity=0.18).move_to(LEFT * 0.72)
        c_b = RoundedRectangle(corner_radius=0.08, width=0.68, height=0.54, color=TEXT, stroke_width=2.8, fill_color=GREY, fill_opacity=0.26).move_to(RIGHT * 0.72)
        r_arr = Arrow(c_a.get_right() + RIGHT * 0.08, c_b.get_left() + LEFT * 0.08, color=TEXT, stroke_width=3.0, buff=0.04)
        l3 = T("Cell reprogramming", size=26, color=TEXT, weight=BOLD).next_to(VGroup(c_a, c_b), DOWN, buff=0.22)
        g3 = VGroup(c_a, r_arr, c_b, l3).move_to([1.35, -1.75, 0])
        self.play(FadeIn(g3, scale=0.85), run_time=0.55)

        self.wait(0.45)
        self.play(FadeOut(g1), FadeOut(g2), FadeOut(g3), run_time=0.45)
        self.finish()


class S14Close(SpokenScene):
    def construct(self):
        lad = HopLadder([
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ], here=3, x=-5.85, y_bottom=-2.65, spacing=1.42, text_w=4.9, hex_h=0.68, level_size=22, title_size=24)

        left_c = RIGHT * 1.45 + DOWN * 0.1
        right_c = RIGHT * 4.55 + DOWN * 0.1
        dish_l = make_dish(7, radius=1.25, seed=42, cell_r=0.15, center=left_c, label="Control")
        dish_r = make_dish(13, radius=1.25, seed=77, cell_r=0.15, center=right_c, label="Added gene")
        amber_r = make_amber_dots([c.get_center() + RIGHT * 0.06 + UP * 0.04 for c in dish_r.cells[:5]], radius=0.045)
        tag = scope_tag("schematic")
        q_old = T("?", size=54, color=GOLD, weight=BOLD).move_to([3.0, 2.25, 0])

        self.add(lad, dish_l, dish_r, amber_r, tag, q_old)

        self.at("misexpression")
        self.play(FadeIn(lad.fill(0, "Add a gene's activity")), FadeOut(q_old, scale=0.5), run_time=0.45)

        self.at("a")
        self.play(FadeIn(lad.fill(1, "Deliver DNA to cells")), run_time=0.4)

        self.at("show")
        self.play(FadeIn(lad.fill(2, "Test what is sufficient")), run_time=0.35)

        self.at("it")
        self.play(FadeIn(lad.fill(3, "Check controls and test necessity")), run_time=0.45)
        self.finish()


class S15End(EndCard):
    LINE = "Misexpression adds a gene to show what it can do, not whether cells need it."
