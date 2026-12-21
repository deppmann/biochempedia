"""Bacterial and Phage Genetic Mapping — ladder film (17 scenes, ~190 s).

COLOUR MAP (one colour per concept, kept identical in every scene):
  DONOR_CELL     = TEAL    (#3FB8C0)  donor cell / Hfr donor
  RECIPIENT_CELL = #B8C0CC            recipient cell (light gray)
  DONOR_DNA      = GOLD    (#D4A843)  transferred or transferable donor DNA & donor gene tiles
  RECIPIENT_DNA  = WHITE   (#FFFFFF)  resident recipient chromosome & recipient broken gene tile
  PHAGE_COL      = #A56EF5            phage coat / virus
  GROWTH_COL     = GREEN   (#83C167)  colony growth / successful selection
  FAIL_COL       = RED     (#FC6255)  control failure outline
  NEUTRAL        = TEXT    (#E8EAF0)  general labels, ladder rails/rungs, box outlines

ONE WORLD CARRIED ACROSS SCENES:
  A teal Hfr donor cell carrying a circular gold chromosome (genes A, B close together;
  C farther away) beside a light-gray recipient cell with a white chromosome, on a dark
  culture dish background. Phages (purple) carry short fixed-length gold fragments;
  selective dishes (green colonies) test for working genes.

PER-SCENE MOTION (what changes and what computes it):
  s00_hook:          Culture dish zooms into touching donor/recipient pair; gold DNA segment
                     travels from donor to recipient, then view pulls back to circular DNA
                     with dashed zoom boundary and '?' indicating unknown gene order.
  s01_title:         Standard TitleCard.
  s02_g7_clues:      Purple phage docks on gray cell; then a box unrolls a fixed-spacing
                     gold sticker strip revealing order, retracts, and slides a fixed-length
                     cutting window across the strip showing nearby vs distant stickers.
  s03_hs_contact:    Hex hops Grade 7 -> High school. Cells meet; gold strand feeds continuously
                     from the Hfr origin into recipient while A, B, C cross in order.
  s04_hs_phage:      Phage coat production inset packs dashed viral DNA, then mistakenly packs
                     short equal-length gold fragments from shifting chromosome positions; a
                     gold-filled phage injects its fragment into a fresh recipient.
  s05_hs_select:     Recipients with broken white A vs gained gold A sit on a selective dish;
                     gold-A cells visibly divide into growing green colonies while broken-A
                     cells stay single and fade out.
  s06_hs_uses:       Three quick job-labeled objects appear and clear per clause: gene map with
                     moving marker, tube rack with gold-marked tube, test dish with green colony.
  s07_col_time:      Hex hops High school -> College. Three interrupted matings pull apart at
                     short/medium/long times; markers land on 'mating duration' timeline;
                     brackets measure A-B vs B-C gaps and transform into the gold DNA map.
  s08_col_predict:   Phages deliver indistinct gold fragments to recipients; green A-selected
                     dish feeds equal 'also B?' and 'also C?' tests beside the schematic map
                     and a 'phage DNA piece' length bar.
  s09_pause:         PredictPause holding the map, length bar, cohort, both tests, and question.
  s10_col_answer:    Sliding fixed-length window scans starts containing A (B fits more often
                     than C); phage delivers A-B fragment giving green colony; schematic bars
                     grow for 'A and B' vs 'A and C' over 'all A'.
  s11_grad_growth:   Hex hops College -> Graduate. Linear gold donor fragment aligns with white
                     recipient chromosome; two flanking crossovers swap the segment in, leftover
                     fades, cell divides into two daughters, grows into green colony.
  s12_grad_controls: Side-by-side dishes show expected empty no-donor vs growing known-working;
                     then two failure modes flash RED outlines one at a time.
  s13_grad_limits:   B's timeline marker slides later (delayed detection); B's cotransduction
                     bar shrinks; then A-B-C and B-A-C maps appear side by side with equal
                     A-anchored distances and fractions.
  s14_grad_enabled:  Three quick objects per clause: circular chromosome map, two mutant phages
                     pointing to an enlarged gene with site marks, and grouped DNA letter row.
  s15_close:         Gold map shows transfer arrow and short A-B phage fragment; corner badge
                     expands into full HopLadder filling all 4 rungs on the required cues.
  s16_end:           Standard EndCard.
"""
import numpy as np
from bp_parts import *       # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ concept colour map
DONOR_CELL = TEAL
RECIPIENT_CELL = "#B8C0CC"
DONOR_DNA = GOLD
RECIPIENT_DNA = "#FFFFFF"
PHAGE_COL = "#A56EF5"
GROWTH_COL = GREEN
FAIL_COL = RED
NEUTRAL = TEXT

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Follow genes as they travel",
    "Transfer and select inherited genes",
    "Time gaps and shared transfer",
    "Controls, recovery and map limits",
]

# Consistent chromosome gene positions (radians around donor circle; 0 = origin facing recipient)
# A-B gap = 0.70 rad (short); B-C gap = 1.95 rad (~2.8x longer); C-A other way = 3.63 rad (even longer)
THETA_A = 0.36
THETA_B = 1.06
THETA_C = 3.01

# Consistent linear map fractions along [0, 1]
MAP_A = 0.16
MAP_B = 0.34
MAP_C = 0.86
# Shared phage DNA piece length as a fraction of the linear map (spans A-to-C = 0.70)
PHAGE_WIN_FRAC = 0.82


def _rng(seed=7):
    return np.random.default_rng(seed)


# ------------------------------------------------------------------ level badge
def level_badge(level_index):
    """Mini HopLadder in the top-left corner (x -6.3..-3.6, y 1.7..3.5).
    Four rungs, simplest at bottom; current rung in GOLD; Hex standing on it.
    """
    x = -6.02
    half = 0.17
    rung_ys = [1.96, 2.34, 2.72, 3.10]
    rails = VGroup(*[
        Line([x + s * half, rung_ys[0] - 0.14, 0], [x + s * half, rung_ys[-1] + 0.16, 0],
             color=TEXT, stroke_width=3)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, ry, 0], [x + half, ry, 0], color=TEXT, stroke_width=3.5)
        for ry in rung_ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line([x - half * 0.82, rung_ys[level_index], 0],
                [x + half * 0.82, rung_ys[level_index], 0],
                color=GOLD, stroke_width=4.5)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hx = hex_mascot(0.38)
    hx.move_to([x, rung_ys[level_index] + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.18, 2.53, 0], aligned_edge=LEFT)
    label.layout_ok = True

    g = VGroup(rails, rungs, gold, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.rung_ys = rung_ys
    g.bx = x
    g.half = half
    g.gold = gold
    g.hex = hx
    g.label = label
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung, moving gold, swapping level name, brief scale pulse."""
    target_y = badge.rung_ys[new_level]
    new_hx_pos = np.array([badge.bx, target_y + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([badge.bx + badge.half + 0.18, 2.53, 0], aligned_edge=LEFT)
    new_label.layout_ok = True
    old_label = badge.label

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(new_hx_pos),
        badge.gold.animate.move_to([badge.bx, target_y, 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_label
    badge.level_index = new_level
    if old_label in badge.submobjects:
        idx = badge.submobjects.index(old_label)
        badge.submobjects[idx] = new_label
    scene.play(badge.animate.scale(1.20), run_time=0.14, rate_func=smooth)
    scene.play(badge.animate.scale(1 / 1.20), run_time=0.16, rate_func=smooth)


# ------------------------------------------------------------------ reusable drawing helpers
def gene_tile(letter, color=DONOR_DNA, broken=False, size=0.50, text_size=24):
    """Lettered square tile representing a gene on DNA (not a molecular structure)."""
    bg_fill = "#201B0E" if color == DONOR_DNA else "#1B1E24"
    sq = RoundedRectangle(corner_radius=0.08, width=size, height=size,
                          stroke_color=color, stroke_width=3.5,
                          fill_color=bg_fill, fill_opacity=1.0)
    lab = T(letter, size=max(22, text_size), color=color, weight=BOLD).move_to(sq)
    g = VGroup(sq, lab)
    g.set_z_index(3)
    if broken:
        s1 = Line(sq.get_corner(DL) + RIGHT * 0.06 + UP * 0.06,
                  sq.get_corner(UR) + LEFT * 0.06 + DOWN * 0.06,
                  color=FAIL_COL, stroke_width=3.8)
        s1.layout_ok = True
        g.add(s1)
    g.sq = sq
    g.lab = lab
    return g


def make_cell(center=ORIGIN, width=3.8, height=2.45, color=DONOR_CELL, label=None, label_pos=DOWN, fill_opacity=0.14):
    """Rounded-pill bacterial cell outline."""
    body = RoundedRectangle(corner_radius=height * 0.48, width=width, height=height,
                            stroke_color=color, stroke_width=4.8,
                            fill_color=color, fill_opacity=fill_opacity).move_to(center)
    g = VGroup(body)
    g.body = body
    if label:
        t = T(label, size=28, color=color, weight=BOLD).next_to(body, label_pos, buff=0.22)
        g.add(t)
        g.label = t
    return g


def make_chrom(center, radius=0.92, color=DONOR_DNA, double=True, stroke=4.6, stroke_opacity=1.0):
    """Simple circular chromosome schematic (paired concentric rings if double)."""
    outer = Circle(radius=radius, stroke_color=color, stroke_width=stroke,
                   stroke_opacity=stroke_opacity, fill_opacity=0).move_to(center)
    outer.layout_ok = True  # gene tiles sit intentionally on the circular DNA backbone
    g = VGroup(outer)
    if double:
        inner = Circle(radius=radius - 0.08, stroke_color=color, stroke_width=stroke * 0.62,
                       stroke_opacity=stroke_opacity * 0.65, fill_opacity=0).move_to(center)
        inner.layout_ok = True
        g.add(inner)
    g.outer = outer
    g.radius = radius
    return g


def place_tiles_on_circle(center, radius, angles, letters, color=DONOR_DNA, size=0.44, text_size=22):
    tiles = VGroup()
    for ang, let in zip(angles, letters):
        p = np.array([center[0] + radius * np.cos(ang),
                      center[1] + radius * np.sin(ang), 0.0])
        t = gene_tile(let, color=color, size=size, text_size=text_size).move_to(p)
        tiles.add(t)
    return tiles


def make_phage(scale=1.0, color=PHAGE_COL, cargo=None):
    """Simple geometric phage icon (head + sheath + tail legs)."""
    head = RegularPolygon(n=6, radius=0.38, stroke_color=color, stroke_width=4.0,
                          fill_color=color, fill_opacity=0.25).rotate(PI / 2)
    neck = Line([0, -0.38, 0], [0, -0.74, 0], color=color, stroke_width=5.0)
    base = Line([-0.16, -0.74, 0], [0.16, -0.74, 0], color=color, stroke_width=4.0)
    legs = VGroup(
        Line([-0.13, -0.74, 0], [-0.34, -1.00, 0], color=color, stroke_width=2.8),
        Line([0.13, -0.74, 0], [0.34, -1.00, 0], color=color, stroke_width=2.8),
        Line([-0.06, -0.74, 0], [-0.15, -1.03, 0], color=color, stroke_width=2.6),
        Line([0.06, -0.74, 0], [0.15, -1.03, 0], color=color, stroke_width=2.6),
    )
    g = VGroup(legs, neck, base, head)
    if cargo == "viral":
        strand = DashedLine([-0.18, 0.0, 0], [0.18, 0.0, 0], color=TEXT,
                            stroke_width=3.8, dash_length=0.06)
        g.add(strand)
        g.cargo = strand
    elif cargo == "donor":
        bar = Line([-0.18, 0.0, 0], [0.18, 0.0, 0], color=DONOR_DNA, stroke_width=6.5)
        g.add(bar)
        g.cargo = bar
    else:
        g.cargo = None
    g.scale(scale)
    g.head = head
    return g


def make_dish(center=ORIGIN, radius=2.5, stroke_color=GREY, stroke_width=4.5,
              stroke_opacity=1.0, fill_opacity=0.95, label=None, label_pos=UP):
    """Simple circular Petri culture dish."""
    rim = Circle(radius=radius, stroke_color=stroke_color, stroke_width=stroke_width,
                 stroke_opacity=stroke_opacity, fill_color="#141821", fill_opacity=fill_opacity).move_to(center)
    inner = Circle(radius=radius - 0.14, stroke_color=stroke_color, stroke_width=1.8,
                   stroke_opacity=0.35 * stroke_opacity, fill_opacity=0).move_to(center)
    inner.layout_ok = True
    g = VGroup(rim, inner)
    g.rim = rim
    g.radius = radius
    if label:
        t = T(label, size=26, color=TEXT, weight=BOLD).next_to(rim, label_pos, buff=0.22)
        g.add(t)
        g.label = t
    return g


def make_colonies(center, coords, radii, color=GROWTH_COL):
    g = VGroup()
    for (dx, dy), r in zip(coords, radii):
        c = Circle(radius=r, stroke_color=color, stroke_width=2.5,
                   fill_color=color, fill_opacity=0.90).move_to(
            [center[0] + dx, center[1] + dy, 0.0])
        g.add(c)
    return g


def linear_map(x0, x1, y, show_tiles=True, tile_size=0.52, text_size=26):
    """Horizontal gold DNA map line with A, B close together and C farther away."""
    line = Line([x0, y, 0], [x1, y, 0], color=DONOR_DNA, stroke_width=7.0)
    line.layout_ok = True  # tiles sit intentionally on the gold DNA line
    xa = x0 + MAP_A * (x1 - x0)
    xb = x0 + MAP_B * (x1 - x0)
    xc = x0 + MAP_C * (x1 - x0)
    g = VGroup(line)
    g.line = line
    g.xs = {"A": xa, "B": xb, "C": xc}
    if show_tiles:
        ta = gene_tile("A", DONOR_DNA, size=tile_size, text_size=text_size).move_to([xa, y, 0])
        tb = gene_tile("B", DONOR_DNA, size=tile_size, text_size=text_size).move_to([xb, y, 0])
        tc = gene_tile("C", DONOR_DNA, size=tile_size, text_size=text_size).move_to([xc, y, 0])
        tiles = VGroup(ta, tb, tc)
        g.add(tiles)
        g.tiles = {"A": ta, "B": tb, "C": tc}
    return g


def sticker_shape(kind, color=DONOR_DNA, size=0.56):
    """Distinct geometric sticker shapes for the Grade 7 box analogy."""
    if kind == 0:
        s = Circle(radius=size * 0.45, color=color, stroke_width=3.5, fill_color=color, fill_opacity=0.28)
    elif kind == 1:
        s = Triangle(color=color, stroke_width=3.5, fill_color=color, fill_opacity=0.28).scale(size * 0.56)
    elif kind == 2:
        s = Square(side_length=size * 0.80, color=color, stroke_width=3.5, fill_color=color, fill_opacity=0.28)
    else:
        s = RegularPolygon(n=5, radius=size * 0.48, color=color, stroke_width=3.5,
                           fill_color=color, fill_opacity=0.28)
    return s


# ================================================================== SCENES

class S00Hook(SpokenScene):
    """Culture dish zooms into touching donor/recipient pair; gold DNA moves across;
    pull back reveals circular DNA with dashed zoom boundary and '?'."""

    def construct(self):
        tag = scope_tag("schematic")
        dish = make_dish(center=[0, -0.05, 0], radius=3.05, stroke_color=GREY)
        rng = _rng(7)
        tiny_cells = VGroup()
        for i in range(8):
            ang = i * TAU / 8 + 0.25
            r = 1.25 + 0.7 * rng.random()
            px, py = r * np.cos(ang), r * np.sin(ang) - 0.05
            col = DONOR_CELL if i % 2 == 0 else RECIPIENT_CELL
            tiny_cells.add(RoundedRectangle(corner_radius=0.10, width=0.52, height=0.24,
                                            stroke_color=col, stroke_width=2.8,
                                            fill_color=col, fill_opacity=0.35).move_to([px, py, 0]).rotate(ang + 0.4))
        self.add(dish, tiny_cells, tag)

        donor_c = np.array([-2.65, -0.1, 0])
        recip_c = np.array([2.65, -0.1, 0])
        donor = make_cell(donor_c, width=4.1, height=2.95, color=DONOR_CELL, label="donor", label_pos=DOWN)
        recip = make_cell(recip_c, width=4.1, height=2.95, color=RECIPIENT_CELL, label="recipient", label_pos=DOWN)
        d_chrom = make_chrom(donor_c, radius=1.02, color=DONOR_DNA)
        r_chrom = make_chrom(recip_c, radius=0.98, color=RECIPIENT_DNA, double=False, stroke=3.8)
        d_tiles = place_tiles_on_circle(donor_c, 1.02, [THETA_A, THETA_B, THETA_C], ["A", "B", "C"],
                                        color=DONOR_DNA, size=0.44, text_size=22)

        self.at("bacteria in a dish")
        self.play(
            FadeOut(dish, scale=2.2),
            FadeOut(tiny_cells, scale=2.2),
            FadeIn(donor, scale=0.5),
            FadeIn(recip, scale=0.5),
            FadeIn(d_chrom, scale=0.5),
            FadeIn(r_chrom, scale=0.5),
            run_time=1.3,
        )

        # Bridge forms and gold DNA segment moves from donor toward recipient
        self.at("pass genes")
        bridge = Line(donor.body.get_right() + LEFT * 0.05, recip.body.get_left() + RIGHT * 0.05,
                      color=DONOR_DNA, stroke_width=9)
        bridge.layout_ok = True
        traveler = ValueTracker(0.0)
        start_x = donor_c[0] + 1.04
        end_x = recip_c[0] - 0.94
        seg = always_redraw(lambda: Line(
            [start_x, -0.1, 0],
            [start_x + max(0.08, traveler.get_value() * (end_x - start_x)), -0.1, 0],
            color=DONOR_DNA, stroke_width=7.5,
        ))
        self.play(Create(bridge), run_time=0.4)
        self.add(seg)
        self.play(traveler.animate.set_value(1.0), run_time=1.8, rate_func=smooth)

        # Pull back on the question: expose circular donor DNA with dashed zoom boundary
        self.at("how can scientists")
        mask_ring = DashedVMobject(
            Circle(radius=1.28, stroke_color=TEXT, stroke_width=4.0, fill_opacity=0).move_to(donor_c),
            num_dashes=26,
        )
        mask_ring.layout_ok = True
        q_mark = T("?", size=68, color=GOLD, weight=BOLD).move_to(donor_c)
        q_head = T("Where along the DNA?", size=38, color=GOLD, weight=BOLD).move_to([0, 2.55, 0])
        self.play(
            FadeOut(seg),
            FadeOut(bridge),
            FadeIn(d_tiles),
            Create(mask_ring),
            FadeIn(q_mark),
            FadeIn(q_head),
            run_time=1.1,
        )
        self.play(q_mark.animate.scale(1.12), rate_func=there_and_back, run_time=0.9)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Bacterial and Phage Genetic Mapping"


class S02G7Clues(SpokenScene):
    """Restore donor gold DNA -> brief phage docking inset -> box with unrolling sticker
    strip -> retract & slide fixed-length cutting window -> dissolve into gold gene tiles."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        donor_c = np.array([-2.5, -0.25, 0])
        recip_c = np.array([2.5, -0.25, 0])
        donor = make_cell(donor_c, width=3.8, height=2.65, color=DONOR_CELL, label="donor", label_pos=DOWN)
        recip = make_cell(recip_c, width=3.8, height=2.65, color=RECIPIENT_CELL, label="recipient", label_pos=DOWN)
        d_chrom = make_chrom(donor_c, radius=0.92, color=DONOR_DNA)
        d_tiles = place_tiles_on_circle(donor_c, 0.92, [THETA_A, THETA_B, THETA_C], ["A", "B", "C"],
                                        color=DONOR_DNA, size=0.40, text_size=22)
        self.add(badge, tag, donor, recip, d_chrom, d_tiles)

        # Follow moving DNA
        self.at("follows moving")
        dot_t = ValueTracker(0.0)
        dna_pulse = always_redraw(lambda: Line(
            donor_c + np.array([0.94, 0, 0]),
            donor_c + np.array([0.94 + 1.5 * dot_t.get_value(), 0, 0]),
            color=DONOR_DNA, stroke_width=7.5,
        ))
        self.add(dna_pulse)
        self.play(dot_t.animate.set_value(1.0), run_time=1.8, rate_func=smooth)

        # Phage briefly docks on gray bacterium
        self.at("phages are viruses")
        phage = make_phage(scale=1.25, color=PHAGE_COL, cargo="viral").move_to([2.5, 2.35, 0])
        ph_lab = T("phage", size=30, color=PHAGE_COL, weight=BOLD).next_to(phage, RIGHT, buff=0.28)
        self.play(FadeOut(dna_pulse), FadeIn(phage), FadeIn(ph_lab), run_time=0.55)
        self.play(
            phage.animate.move_to([2.5, 1.55, 0]),
            ph_lab.animate.move_to([3.85, 1.65, 0]),
            run_time=1.6, rate_func=smooth,
        )

        # Clear cell-pair and phage; bring in box analogy
        self.at("imagine stickers")
        box = RoundedRectangle(corner_radius=0.20, width=2.7, height=3.4,
                               stroke_color=TEXT, stroke_width=4.5,
                               fill_color="#1A1E28", fill_opacity=1.0).move_to([-4.55, -0.35, 0])
        box_slot = Line([-3.20, -1.15, 0], [-3.20, 0.45, 0], color=GOLD, stroke_width=6.5)
        box_lab = T("hidden box", size=28, color=TEXT).next_to(box, DOWN, buff=0.24)
        self.play(
            FadeOut(VGroup(donor, recip, d_chrom, d_tiles, phage, ph_lab)),
            FadeIn(VGroup(box, box_slot, box_lab)),
            run_time=0.9,
        )

        # Long strip unrolls revealing 4 distinct stickers in order
        self.at("long strip")
        strip_t = ValueTracker(0.0)
        strip_y = -0.35
        strip_x0 = -3.18
        strip_len = 8.4
        st_xs = [strip_x0 + f * strip_len for f in (0.14, 0.28, 0.56, 0.84)]
        stickers = VGroup(*[
            sticker_shape(i, DONOR_DNA, size=0.68).move_to([x, strip_y, 0])
            for i, x in enumerate(st_xs)
        ])

        strip_bar = always_redraw(lambda: Rectangle(
            width=max(0.05, strip_t.get_value() * strip_len), height=1.35,
            stroke_color=DONOR_DNA, stroke_width=4.0,
            fill_color=DONOR_DNA, fill_opacity=0.14,
        ).move_to([strip_x0 + max(0.05, strip_t.get_value() * strip_len) / 2, strip_y, 0]))
        self.add(strip_bar)
        self.play(strip_t.animate.set_value(1.0), run_time=1.8, rate_func=smooth)
        self.play(LaggedStart(*[FadeIn(s, scale=0.65) for s in stickers], lag_ratio=0.22), run_time=1.4)
        order_lab = T("order revealed", size=30, color=DONOR_DNA, weight=BOLD).move_to([1.0, 1.05, 0])
        self.play(FadeIn(order_lab), run_time=0.45)

        # Retract strip concept and slide fixed-length cutting window across strip
        self.at("nearby stickers")
        self.play(FadeOut(order_lab), run_time=0.3)
        win_w = 2.05
        win_x = ValueTracker(st_xs[0] - 0.42)
        window = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.12, width=win_w, height=1.75,
            stroke_color=TEXT, stroke_width=4.5,
            fill_color=TEXT, fill_opacity=0.06,
        ).move_to([win_x.get_value() + win_w / 2, strip_y, 0]))
        window.layout_ok = True
        scrap_lab = T("short scrap", size=30, color=TEXT).move_to([1.0, 1.15, 0])
        near_note = T("nearby fit together", size=30, color=GROWTH_COL, weight=BOLD).move_to([1.0, -1.95, 0])
        self.play(FadeIn(window), FadeIn(scrap_lab), FadeIn(near_note), run_time=0.5)

        # On 'short scraps', clear green label and slide window to frame distant pair gap
        self.at("short scraps")
        dist_pair_bar = Line([st_xs[2], strip_y - 1.05, 0], [st_xs[3], strip_y - 1.05, 0],
                             color=FAIL_COL, stroke_width=4.0)
        dist_pair_bar.layout_ok = True
        dist_ticks = VGroup(
            Line([st_xs[2], strip_y - 0.92, 0], [st_xs[2], strip_y - 1.18, 0], color=FAIL_COL, stroke_width=4.0),
            Line([st_xs[3], strip_y - 0.92, 0], [st_xs[3], strip_y - 1.18, 0], color=FAIL_COL, stroke_width=4.0),
        )
        dist_ticks.layout_ok = True
        self.play(
            FadeOut(near_note),
            win_x.animate.set_value(st_xs[2] - 0.38),
            stickers[0].animate.set_opacity(0.35),
            stickers[1].animate.set_opacity(0.35),
            run_time=1.0,
            rate_func=smooth,
        )
        dist_note = T("distant rarely do", size=30, color=FAIL_COL, weight=BOLD).move_to([1.0, -1.95, 0])
        self.play(Create(dist_pair_bar), FadeIn(dist_ticks), FadeIn(dist_note), run_time=0.45)

        # Clear text before fading in cell pair so 'distant rarely do' never collides with 'recipient'
        self.play(
            FadeOut(VGroup(dist_note, scrap_lab, window, dist_pair_bar, dist_ticks)),
            run_time=0.25,
        )
        # Dissolve stickers into lettered gold gene tiles on donor cell pair
        self.play(
            FadeOut(VGroup(box, box_slot, box_lab, strip_bar, stickers)),
            FadeIn(VGroup(donor, recip, d_chrom, d_tiles)),
            run_time=0.65,
        )
        self.finish()


class S03HsContact(SpokenScene):
    """Hex hops Grade 7 -> High school. Cells enlarge; conjugation bridge opens;
    Hfr donor shows built-in transfer DNA region and origin; single copied strand
    moves linearly into recipient with A, B, C crossing in order."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        donor_c = np.array([-2.75, -0.35, 0])
        recip_c = np.array([2.75, -0.35, 0])
        donor = make_cell(donor_c, width=4.3, height=3.25, color=DONOR_CELL, label="donor", label_pos=DOWN)
        recip = make_cell(recip_c, width=4.3, height=3.25, color=RECIPIENT_CELL, label="recipient", label_pos=DOWN)
        d_chrom = make_chrom(donor_c, radius=1.12, color=DONOR_DNA)
        r_chrom = make_chrom(recip_c + np.array([0.0, -0.52, 0]), radius=0.74, color=RECIPIENT_DNA, double=False, stroke=3.8)
        d_tiles = place_tiles_on_circle(donor_c, 1.12, [THETA_A, THETA_B, THETA_C], ["A", "B", "C"],
                                        color=DONOR_DNA, size=0.46, text_size=24)
        donor.set_z_index(0)
        recip.set_z_index(0)
        d_chrom.set_z_index(1)
        r_chrom.set_z_index(1)
        d_tiles.set_z_index(4)
        self.add(badge, tag, donor, recip, d_chrom, r_chrom, d_tiles)

        # Hop cue: "a donor passes"
        self.at("a donor passes")
        hop_badge(self, badge, 1)

        # Contact & conjugation
        self.at("contact")
        bridge = Line(donor.body.get_right() + LEFT * 0.04, recip.body.get_left() + RIGHT * 0.04,
                      color=DONOR_DNA, stroke_width=11)
        bridge.layout_ok = True
        bridge.set_z_index(1)
        conj_lab = T("conjugation", size=38, color=DONOR_DNA, weight=BOLD).move_to([0.0, 2.25, 0])
        self.play(Create(bridge), FadeIn(conj_lab), run_time=0.8)

        # Hfr donor built-in transfer DNA region & fixed origin
        self.at("hfr donor")
        hfr_lab = T("Hfr donor", size=28, color=DONOR_CELL, weight=BOLD).move_to(donor.label.get_center())
        donor.label.layout_ok = True
        t_arc = Arc(radius=1.12, start_angle=-0.28, angle=0.56, arc_center=donor_c,
                    stroke_color=TEXT, stroke_width=10)
        t_arc.layout_ok = True
        origin_dot = Dot(donor_c + np.array([1.12, 0, 0]), radius=0.12, color=TEXT,
                         stroke_color=DONOR_DNA, stroke_width=3.5)
        origin_dot.set_z_index(5)
        orig_lab = T("transfer start", size=26, color=TEXT).move_to([0.0, 1.15, 0])
        self.play(
            swap(donor.label, hfr_lab, run_time=0.5),
            Create(t_arc),
            FadeIn(origin_dot),
            FadeIn(orig_lab),
            run_time=1.0,
        )
        donor.label = hfr_lab

        # Transfer starts: linear copied strand feeds across bridge and routes ABOVE recipient chromosome
        self.at("transfer starts")
        prog = ValueTracker(0.0)
        sx = donor_c[0] + 1.12
        ex = recip_c[0] + 0.92

        def _strand_y(x):
            x_enter = recip_c[0] - 2.15  # left wall of recipient (~0.60)
            x_flat = recip_c[0] - 1.05   # leveled above white chromosome (~1.70)
            y0, y1 = -0.35, 0.56
            if x <= x_enter:
                return y0
            if x >= x_flat:
                return y1
            t = (x - x_enter) / (x_flat - x_enter)
            s = t * t * (3.0 - 2.0 * t)
            return y0 + s * (y1 - y0)

        def _make_strand(y_off, sw, op):
            cur_x = sx + max(0.05, prog.get_value() * (ex - sx))
            xs = np.linspace(sx, cur_x, 28)
            pts = [[x, _strand_y(x) + y_off, 0.0] for x in xs]
            m = VMobject(stroke_color=DONOR_DNA, stroke_width=sw, stroke_opacity=op)
            m.set_points_as_corners(pts)
            m.layout_ok = True
            m.set_z_index(2)
            return m

        strand_top = always_redraw(lambda: _make_strand(0.0, 6.5, 1.0))
        strand_bot = always_redraw(lambda: _make_strand(-0.12, 3.6, 0.85))
        self.add(strand_top, strand_bot)

        # Moving gene tiles emerge in order A, B, C with fixed spacing along the strand
        def _mk_moving_tile(letter, offset):
            t = gene_tile(letter, DONOR_DNA, size=0.44, text_size=22)
            t.set_z_index(5)
            for sm in t.submobjects:
                sm.set_z_index(5)

            def u(m):
                cur_x = sx + prog.get_value() * (ex - sx)
                px = cur_x - offset
                if px < sx + 0.05:
                    m.move_to([sx, -0.35, 0])
                    m.set_opacity(0)
                else:
                    m.move_to([px, _strand_y(px), 0])
                    m.set_opacity(1)
            t.add_updater(u)
            return t

        ta = _mk_moving_tile("A", 0.0)
        tb = _mk_moving_tile("B", 0.72)
        tc = _mk_moving_tile("C", 1.82)
        self.add(ta, tb, tc)
        self.bring_to_front(ta, tb, tc)
        self.play(prog.animate.set_value(1.0), run_time=3.1, rate_func=linear)
        for m in (ta, tb, tc):
            m.clear_updaters()
        self.finish()


class S04HsPhage(SpokenScene):
    """Phage coat production inset packs dashed viral DNA, then mistakenly packs
    short equal-length gold fragments from shifting positions; gold-filled phage
    delivers fragment to fresh gray recipient ('transduction')."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        donor_c = np.array([-2.9, -0.4, 0])
        recip_c = np.array([3.3, -0.4, 0])
        donor = make_cell(donor_c, width=4.1, height=3.35, color=DONOR_CELL, label="donor", label_pos=DOWN)
        d_chrom = make_chrom(donor_c, radius=1.16, color=DONOR_DNA)
        d_tiles = place_tiles_on_circle(donor_c, 1.16, [THETA_A, THETA_B, THETA_C], ["A", "B", "C"],
                                        color=DONOR_DNA, size=0.44, text_size=22)
        phage_ext = make_phage(scale=1.15, color=PHAGE_COL, cargo="viral").move_to([-0.15, 1.45, 0])
        ph_lab = T("phage", size=28, color=PHAGE_COL, weight=BOLD).next_to(phage_ext, RIGHT, buff=0.22)
        self.add(badge, tag, donor, d_chrom, d_tiles, phage_ext, ph_lab)

        self.at("accidentally pack")
        coat_v = make_phage(scale=0.95, color=PHAGE_COL, cargo=None).move_to(donor_c + np.array([0, 0.05, 0]))
        v_strand = DashedLine(donor_c + LEFT * 0.28, donor_c + RIGHT * 0.28, color=TEXT, stroke_width=4.5)
        self.play(FadeIn(coat_v), FadeIn(v_strand), run_time=0.55)
        self.play(v_strand.animate.scale(0.6).move_to(coat_v.head.get_center()), run_time=0.85)

        self.at("short pieces")
        coat_d = make_phage(scale=0.95, color=PHAGE_COL, cargo="donor").move_to(donor_c + np.array([0, 0.05, 0]))
        self.play(FadeOut(v_strand), Transform(coat_v, coat_d), run_time=0.45)

        arc_len = 0.72
        arc_starts = [THETA_A - 0.14, THETA_B + 0.10, THETA_C - 0.30]
        frag_arc = Arc(radius=1.16, start_angle=arc_starts[0], angle=arc_len,
                       arc_center=donor_c, stroke_color=TEXT, stroke_width=10)
        frag_arc.layout_ok = True
        self.play(Create(frag_arc), run_time=0.45)
        for sa in arc_starts[1:]:
            new_arc = Arc(radius=1.16, start_angle=sa, angle=arc_len,
                          arc_center=donor_c, stroke_color=TEXT, stroke_width=10)
            new_arc.layout_ok = True
            self.play(Transform(frag_arc, new_arc), run_time=0.75)

        self.at("delivering it")
        recip = make_cell(recip_c, width=3.45, height=2.55, color=RECIPIENT_CELL, label="recipient", label_pos=DOWN)
        r_chrom = make_chrom(recip_c, radius=0.86, color=RECIPIENT_DNA, double=False, stroke=3.6)
        carrier = make_phage(scale=1.15, color=PHAGE_COL, cargo="donor").move_to([0.2, 1.45, 0])
        self.play(
            FadeOut(VGroup(frag_arc, coat_v, phage_ext, ph_lab)),
            FadeIn(VGroup(recip, r_chrom, carrier)),
            run_time=0.65,
        )
        self.play(carrier.animate.move_to([recip_c[0], 1.75, 0]), run_time=1.0, rate_func=smooth)

        gold_inj = Line([recip_c[0], 0.96, 0], [recip_c[0], 0.56, 0], color=DONOR_DNA, stroke_width=7.5)
        self.play(
            carrier.cargo.animate.set_opacity(0.15),
            Create(gold_inj),
            run_time=0.55,
        )
        self.play(gold_inj.animate.rotate(PI / 2).move_to([recip_c[0], -0.40, 0]), run_time=0.65)
        td_lab = T("transduction", size=38, color=PHAGE_COL, weight=BOLD).move_to([0.3, 2.55, 0])
        self.play(FadeIn(td_lab), run_time=0.45)
        self.finish()


class S05HsSelect(SpokenScene):
    """Selective dish: 'growth requires working A'. Broken white A cells stay single
    and fade; cells that gained gold working A visibly divide into green colonies."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        rule = T("growth requires working A", size=34, color=GROWTH_COL, weight=BOLD).move_to([0.75, 2.75, 0])
        dish = make_dish(center=[0.3, -0.35, 0], radius=2.65, stroke_color=GREY)
        self.add(badge, tag, rule, dish)

        # Broken white A vs gained gold A inside recipient cells (font size >= 22!)
        broken_cell = VGroup(
            make_cell([-4.55, -0.25, 0], width=2.45, height=1.55, color=RECIPIENT_CELL),
            make_chrom([-4.55, -0.25, 0], radius=0.48, color=RECIPIENT_DNA, double=False, stroke=3.2),
            gene_tile("A", RECIPIENT_DNA, broken=True, size=0.40, text_size=22).move_to([-4.07, -0.25, 0]),
        )
        b_lab = T("broken A", size=26, color=RECIPIENT_CELL).next_to(broken_cell, DOWN, buff=0.20)
        gained_cell = VGroup(
            make_cell([4.85, -0.25, 0], width=2.45, height=1.55, color=RECIPIENT_CELL),
            make_chrom([4.85, -0.25, 0], radius=0.48, color=RECIPIENT_DNA, double=False, stroke=3.2),
            gene_tile("A", DONOR_DNA, size=0.40, text_size=22).move_to([5.33, -0.25, 0]),
        )
        g_lab = T("working A", size=26, color=DONOR_DNA, weight=BOLD).next_to(gained_cell, DOWN, buff=0.20)

        broken_pts = [(-1.10, 0.78), (-0.15, -1.30), (1.38, 0.58), (0.60, -0.35), (-0.90, -0.72)]
        gained_pts = [(-0.30, 0.70), (0.90, 0.90), (1.18, -0.90), (-0.70, -0.15)]
        broken_dots = VGroup(*[
            Dot([0.3 + dx, -0.35 + dy, 0], radius=0.11, color=RECIPIENT_CELL)
            for dx, dy in broken_pts
        ])
        col_r = ValueTracker(0.11)
        colonies = always_redraw(lambda: VGroup(*[
            Circle(radius=col_r.get_value(), stroke_color=GROWTH_COL, stroke_width=2.5,
                   fill_color=GROWTH_COL, fill_opacity=0.88).move_to([0.3 + dx, -0.35 + dy, 0])
            for dx, dy in gained_pts
        ]))
        self.add(broken_cell, b_lab, gained_cell, g_lab, broken_dots, colonies)

        self.at("their own a is broken")
        self.play(
            broken_dots.animate.set_opacity(0.22),
            col_r.animate.set_value(0.20),
            run_time=1.8,
            rate_func=smooth,
        )

        self.at("form colonies")
        self.play(
            col_r.animate.set_value(0.50),
            FadeOut(broken_dots),
            run_time=2.6,
            rate_func=smooth,
        )

        self.at("selection")
        sel_lab = T("selection", size=36, color=GROWTH_COL, weight=BOLD).move_to([0.3, -3.35, 0])
        self.play(FadeIn(sel_lab), run_time=0.5)
        self.finish()


class S06HsUses(SpokenScene):
    """Subdued dish background (fill_opacity=0 so no brown fill!). One enlarged,
    job-labeled object per clause, cleared before the next."""

    def construct(self):
        badge = level_badge(1)
        dish = make_dish(center=[0, -0.25, 0], radius=2.75, stroke_color=GREY,
                         stroke_opacity=0.28, fill_opacity=0.0)
        dish.rim.layout_ok = True  # subdued background dish carried from s05_hs_select
        self.add(badge, dish)

        # 1. Microbial geneticist
        self.at("microbial geneticists")
        gmap = linear_map(-3.8, 3.8, -0.1, tile_size=0.58, text_size=28)
        marker_x = ValueTracker(-3.3)
        marker = always_redraw(lambda: Triangle(color=TEXT, fill_color=TEXT, fill_opacity=1.0).scale(0.22).rotate(PI).move_to([marker_x.get_value(), 0.65, 0]))
        lab1 = T("microbial geneticist", size=34, color=DONOR_DNA, weight=BOLD).move_to([0, -1.7, 0])
        self.play(FadeIn(gmap), FadeIn(marker), FadeIn(lab1), run_time=0.45)
        self.play(marker_x.animate.set_value(3.2), run_time=2.2, rate_func=smooth)
        self.play(FadeOut(VGroup(gmap, marker, lab1)), run_time=0.2)

        # 2. Biotechnology researcher
        self.at("biotechnology researchers")
        rack = RoundedRectangle(corner_radius=0.12, width=5.2, height=0.42,
                                stroke_color=GREY, stroke_width=3.5, fill_color=GREY, fill_opacity=0.28).move_to([0, -0.95, 0])
        tubes = VGroup()
        for i in range(4):
            tx = -1.65 + i * 1.1
            tube = RoundedRectangle(corner_radius=0.20, width=0.64, height=2.55,
                                    stroke_color=TEXT, stroke_width=3.5, fill_color=DONOR_CELL, fill_opacity=0.20).move_to([tx, 0.28, 0])
            tubes.add(tube)
        lab2 = T("biotechnology researcher", size=34, color=DONOR_CELL, weight=BOLD).move_to([0, -1.85, 0])
        self.play(FadeIn(rack), FadeIn(tubes), FadeIn(lab2), run_time=0.4)
        gold_fill = RoundedRectangle(corner_radius=0.16, width=0.52, height=1.30,
                                     stroke_color=DONOR_DNA, stroke_width=2.5, fill_color=DONOR_DNA, fill_opacity=0.88).move_to([0.55, -0.25, 0])
        self.play(FadeIn(gold_fill, shift=UP * 0.35), run_time=1.4)
        self.play(FadeOut(VGroup(rack, tubes, gold_fill, lab2)), run_time=0.2)

        # 3. Microbiologist
        self.at("microbiologists")
        test_dish = make_dish(center=[0, 0.15, 0], radius=1.95, stroke_color=TEXT, stroke_width=4.5)
        col_r = ValueTracker(0.10)
        col = always_redraw(lambda: Circle(radius=col_r.get_value(), stroke_color=GROWTH_COL, stroke_width=3,
                                           fill_color=GROWTH_COL, fill_opacity=0.90).move_to([0.4, 0.25, 0]))
        lab3 = T("microbiologist", size=34, color=GROWTH_COL, weight=BOLD).move_to([0, -2.35, 0])
        self.play(FadeIn(test_dish), FadeIn(col), FadeIn(lab3), run_time=0.45)
        self.play(col_r.animate.set_value(0.68), run_time=2.2, rate_func=smooth)
        self.finish()


class S07ColTime(SpokenScene):
    """Hex hops High school -> College. Interrupted matings show contact, DNA transfer,
    pulling apart, and testing on a dish; markers land on 'mating duration' timeline;
    cells clear before brackets and gold DNA map appear."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        donor_c = np.array([-2.3, 1.25, 0])
        recip_c = np.array([1.25, 1.25, 0])
        dish_c = np.array([4.85, 1.25, 0])
        donor = make_cell(donor_c, width=3.0, height=2.0, color=DONOR_CELL, label="Hfr donor", label_pos=DOWN)
        recip = make_cell(recip_c, width=3.0, height=2.0, color=RECIPIENT_CELL, label="recipient", label_pos=DOWN)
        d_chrom = make_chrom(donor_c, radius=0.66, color=DONOR_DNA)
        d_tiles = place_tiles_on_circle(donor_c, 0.66, [THETA_A, THETA_B, THETA_C], ["A", "B", "C"],
                                        color=DONOR_DNA, size=0.34, text_size=22)
        test_dish = make_dish(center=dish_c, radius=0.76, stroke_color=GREY, stroke_width=3.8,
                              label="test", label_pos=DOWN)

        tx0, tx1, ty = -5.0, 5.0, -2.15
        tl = Line([tx0, ty, 0], [tx1, ty, 0], color=TEXT, stroke_width=4.5)
        tl_arrow = Triangle(color=TEXT, fill_color=TEXT, fill_opacity=1.0).scale(0.16).rotate(-PI / 2).move_to([tx1 + 0.08, ty, 0])
        tl_lab = T("mating duration", size=28, color=TEXT).move_to([0.0, ty - 0.55, 0])
        self.add(badge, tag, donor, recip, d_chrom, d_tiles, test_dish, tl, tl_arrow, tl_lab)

        # Hop cue: "stop separate matings"
        self.at("stop separate matings")
        hop_badge(self, badge, 2)

        def _make_bridge():
            b = Line(donor.body.get_right() + LEFT * 0.04, recip.body.get_left() + RIGHT * 0.04,
                     color=DONOR_DNA, stroke_width=7.5)
            b.layout_ok = True
            return b

        def _drop_marker(x, letter):
            tick = Line([x, ty - 0.18, 0], [x, ty + 0.18, 0], color=DONOR_DNA, stroke_width=5.5)
            tile = gene_tile(letter, DONOR_DNA, size=0.52, text_size=26).move_to([x, ty + 0.62, 0])
            return VGroup(tick, tile)

        xa = tx0 + MAP_A * (tx1 - tx0)
        xb = tx0 + MAP_B * (tx1 - tx0)
        xc = tx0 + MAP_C * (tx1 - tx0)

        def _run_mating(letters, strand_len, drop_x, drop_letter=None, fast=False):
            br = _make_bridge()
            sx = donor_c[0] + 0.68
            strand = Line([sx, 1.25, 0], [sx + strand_len, 1.25, 0], color=DONOR_DNA, stroke_width=5.5)
            strand.layout_ok = True
            self.play(Create(br), Create(strand), run_time=0.45 if fast else 0.75)
            # Pull apart
            tiles = VGroup(*[
                gene_tile(ch, DONOR_DNA, size=0.34, text_size=22).move_to(
                    [recip_c[0] + 0.55 - i * 0.48, 1.25, 0]
                )
                for i, ch in enumerate(letters)
            ])
            tiles.set_z_index(4)
            col_dot = Circle(radius=0.22, stroke_color=GROWTH_COL, stroke_width=2.0,
                             fill_color=GROWTH_COL, fill_opacity=0.92).move_to(dish_c)
            self.play(
                FadeOut(br),
                FadeOut(strand),
                recip.animate.shift(RIGHT * 0.95),
                FadeIn(tiles),
                run_time=0.45 if fast else 0.7,
            )
            anims = [FadeIn(col_dot, scale=0.4)]
            marker = None
            if drop_letter is not None:
                marker = _drop_marker(drop_x, drop_letter)
                anims.append(FadeIn(marker, shift=DOWN * 0.2))
            self.play(*anims, run_time=0.4 if fast else 0.6)
            self.play(
                FadeOut(tiles),
                FadeOut(col_dot),
                recip.animate.shift(LEFT * 0.95),
                run_time=0.35 if fast else 0.55,
            )
            return marker

        # Initial demonstration during "then test recipients for each gene"
        self.at("then test")
        _run_mating(["A"], 1.85, xa, drop_letter=None, fast=False)

        # Early stop -> A marker
        self.at("early stop")
        _run_mating(["A"], 1.95, xa, drop_letter="A", fast=True)

        # Slightly later -> B marker
        self.at("slightly later")
        _run_mating(["A", "B"], 2.35, xb, drop_letter="B", fast=True)

        # Much later -> C marker
        self.at("much later")
        _run_mating(["A", "B", "C"], 2.95, xc, drop_letter="C", fast=True)

        # Clear cells completely BEFORE brackets and gold DNA map appear
        self.at("steady transfer")
        self.play(FadeOut(VGroup(donor, recip, d_chrom, d_tiles, test_dish)), run_time=0.4)
        br_ab = BraceBetweenPoints([xa, ty + 0.94, 0], [xb, ty + 0.94, 0], direction=UP, color=GROWTH_COL)
        lab_ab = T("short", size=26, color=GROWTH_COL, weight=BOLD).next_to(br_ab, UP, buff=0.10)
        br_bc = BraceBetweenPoints([xb, ty + 0.94, 0], [xc, ty + 0.94, 0], direction=UP, color=DONOR_DNA)
        lab_bc = T("long", size=26, color=DONOR_DNA, weight=BOLD).next_to(br_bc, UP, buff=0.10)
        gmap = linear_map(tx0, tx1, 0.85, tile_size=0.54, text_size=26)
        self.play(
            GrowFromCenter(br_ab), FadeIn(lab_ab),
            GrowFromCenter(br_bc), FadeIn(lab_bc),
            FadeIn(gmap),
            run_time=0.9,
        )
        self.finish()


def _predict_world(show_badge=True):
    """Shared builder for s08_col_predict and s09_pause so pause starts on exact same frame."""
    badge = level_badge(2) if show_badge else VGroup()
    tag = scope_tag("schematic")
    map_x0, map_x1 = -3.4, 1.4
    gmap = linear_map(map_x0, map_x1, 1.75, tile_size=0.50, text_size=24)
    # Match exact scale of PHAGE_WIN_FRAC (longer than A-to-C)
    piece_len = PHAGE_WIN_FRAC * (map_x1 - map_x0)
    piece_line = Line([-1.30, 1.00, 0], [-1.30 + piece_len, 1.00, 0], color=PHAGE_COL, stroke_width=8.5)
    piece_lab = T("phage DNA piece", size=24, color=PHAGE_COL, weight=BOLD).next_to(piece_line, RIGHT, buff=0.22)
    dish = make_dish(center=[-2.6, -0.7, 0], radius=1.42, stroke_color=GROWTH_COL, stroke_width=4.5)
    d_lab = T("growth requires working A", size=24, color=GROWTH_COL, weight=BOLD).next_to(dish, DOWN, buff=0.14)
    cols = make_colonies([-2.6, -0.7, 0], [(-0.48, 0.36), (0.36, 0.48), (0.48, -0.46), (-0.36, -0.42)],
                         [0.26, 0.24, 0.28, 0.22])
    b_chip = boxed_label("also B?", color=TEXT, size=32, box=(2.7, 0.90)).move_to([2.45, -0.18, 0])
    c_chip = boxed_label("also C?", color=TEXT, size=32, box=(2.7, 0.90)).move_to([2.45, -1.32, 0])
    arr_b = Arrow([-1.10, -0.48, 0], [b_chip.get_left()[0] - 0.14, b_chip.get_center()[1], 0],
                  color=TEXT, stroke_width=3.5, buff=0)
    arr_c = Arrow([-1.10, -0.92, 0], [c_chip.get_left()[0] - 0.14, c_chip.get_center()[1], 0],
                  color=TEXT, stroke_width=3.5, buff=0)
    arr_b.layout_ok = True
    arr_c.layout_ok = True

    g = VGroup()
    if show_badge:
        g.add(badge)
    g.add(tag, gmap, piece_line, piece_lab, dish, d_lab, cols, b_chip, c_chip, arr_b, arr_c)
    g.gmap = gmap
    g.cohort = VGroup(dish, d_lab, cols)
    g.tests = VGroup(b_chip, c_chip, arr_b, arr_c)
    g.piece = VGroup(piece_line, piece_lab)
    g.b_chip = b_chip
    g.c_chip = c_chip
    return g


class S08ColPredict(SpokenScene):
    """Phages deliver indistinct gold fragments to recipients; green A-selected dish
    feeds equal 'also B?' and 'also C?' tests beside map and length bar."""

    def construct(self):
        world = _predict_world(show_badge=True)
        # Add only badge, tag, map, and phage piece reference initially (NO set_opacity hack!)
        self.add(world.submobjects[0], world.submobjects[1], world.gmap, world.piece)

        self.at("phages from the donor")
        p1 = make_phage(scale=0.95, color=PHAGE_COL, cargo="donor").move_to([-3.3, 0.35, 0])
        p2 = make_phage(scale=0.95, color=PHAGE_COL, cargo="donor").move_to([-1.2, 0.35, 0])
        self.play(FadeIn(p1), FadeIn(p2), run_time=0.55)
        self.play(p1.animate.shift(DOWN * 1.15), p2.animate.shift(DOWN * 1.15), run_time=1.35)
        self.play(FadeOut(p1), FadeOut(p2), run_time=0.35)

        # FadeIn preserves each object's exact fill_opacity!
        self.at("select colonies")
        self.play(FadeIn(world.cohort), run_time=0.75)

        self.at("test those colonies")
        self.play(FadeIn(world.tests), run_time=0.65)
        self.at("working b")
        self.play(world.b_chip.animate.scale(1.12), run_time=0.25, rate_func=there_and_back)
        self.play(world.c_chip.animate.scale(1.12), run_time=0.25, rate_func=there_and_back)

        self.at("which gene")
        qc = question_card("Which gene travels with A more often?", y=-3.05, size=32, max_w=9.8)
        self.play(FadeIn(qc), run_time=0.55)
        self.finish()


class S09Pause(PredictPause):
    QUESTION = "Which gene travels with A more often?"
    CARD = {"y": -3.05, "size": 32, "max_w": 9.8}
    RING_AT = (5.95, -2.05, 0)   # clear of scope_tag("schematic") in bottom-right corner
    SECONDS = 4.5

    def backdrop(self):
        return _predict_world(show_badge=False)


class S10ColAnswer(SpokenScene):
    """Gene B lights up; fixed-length window (PHAGE_WIN_FRAC, longer than A-to-C) scans
    starts containing A (B fits far more often than C); phage delivers A-B fragment;
    schematic bars match the exact window-to-map fractions."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        map_x0, map_x1 = -2.4, 3.0
        map_len = map_x1 - map_x0
        gmap = linear_map(map_x0, map_x1, 1.35, tile_size=0.50, text_size=24)
        self.add(badge, tag, gmap)

        self.at("gene b")
        hl_a = SurroundingRectangle(gmap.tiles["A"], color=DONOR_DNA, stroke_width=5.5, buff=0.07)
        hl_b = SurroundingRectangle(gmap.tiles["B"], color=GROWTH_COL, stroke_width=5.5, buff=0.07)
        hl_a.layout_ok = True
        hl_b.layout_ok = True
        ans = T("Gene B", size=38, color=GROWTH_COL, weight=BOLD).move_to([0.0, 2.45, 0])
        self.play(Create(hl_a), Create(hl_b), FadeIn(ans), run_time=0.6)

        # Slide fixed-length window across multiple starts that all include A
        self.at("short piece")
        win_w = PHAGE_WIN_FRAC * map_len
        xa = gmap.xs["A"]
        win_x = ValueTracker(xa + 0.28 - win_w)  # A only
        window = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.12, width=win_w, height=1.08,
            stroke_color=PHAGE_COL, stroke_width=4.8,
            fill_color=PHAGE_COL, fill_opacity=0.14,
        ).move_to([win_x.get_value() + win_w / 2, 1.35, 0]))
        window.layout_ok = True
        self.play(FadeIn(window), FadeOut(hl_a), FadeOut(hl_b), run_time=0.35)

        cap_a = T("window covers: A only", size=26, color=TEXT).move_to([0.0, 0.35, 0])
        self.play(FadeIn(cap_a), run_time=0.25)

        # Shift right -> covers A and B
        cap_ab = T("window covers: A and B", size=26, color=GROWTH_COL, weight=BOLD).move_to([0.0, 0.35, 0])
        self.play(
            win_x.animate.set_value(-3.95),
            swap(cap_a, cap_ab, run_time=0.45),
            run_time=1.35, rate_func=smooth,
        )
        # Shift further right -> still A and B
        self.play(win_x.animate.set_value(-2.80), run_time=1.15, rate_func=smooth)
        # Rightmost start covering A -> covers A, B, and C!
        cap_abc = T("window covers: A, B, and C", size=26, color=DONOR_DNA, weight=BOLD).move_to([0.0, 0.35, 0])
        self.play(
            win_x.animate.set_value(xa - 0.28),
            swap(cap_ab, cap_abc, run_time=0.45),
            run_time=1.35, rate_func=smooth,
        )
        # Return to an A-and-B start before cotransduction
        self.play(
            win_x.animate.set_value(-3.10),
            FadeOut(cap_abc),
            run_time=0.95, rate_func=smooth,
        )

        self.at("cotransduction")
        cot_lab = T("cotransduction", size=36, color=PHAGE_COL, weight=BOLD).move_to([0.0, 2.45, 0])
        recip = make_cell([0.0, -0.95, 0], width=3.9, height=2.05, color=RECIPIENT_CELL)
        r_chrom = make_chrom([0.0, -0.95, 0], radius=0.70, color=RECIPIENT_DNA, double=False, stroke=3.6)
        phage = make_phage(scale=0.92, color=PHAGE_COL, cargo="donor").move_to([-2.6, -0.15, 0])
        self.play(swap(ans, cot_lab, run_time=0.45), FadeIn(VGroup(recip, r_chrom, phage)), run_time=0.65)
        self.play(phage.animate.move_to([0.0, 0.45, 0]), run_time=0.8)
        ab_frag = VGroup(
            Line([-0.52, -0.95, 0], [0.52, -0.95, 0], color=DONOR_DNA, stroke_width=6),
            gene_tile("A", DONOR_DNA, size=0.40, text_size=22).move_to([-0.28, -0.95, 0]),
            gene_tile("B", DONOR_DNA, size=0.40, text_size=22).move_to([0.28, -0.95, 0]),
        )
        ab_frag[0].layout_ok = True
        self.play(FadeIn(ab_frag, shift=DOWN * 0.45), FadeOut(phage), run_time=0.75)

        self.at("divide")
        self.play(FadeOut(VGroup(recip, r_chrom, ab_frag, window)), run_time=0.4)
        # Compute exact cotransduction fractions from PHAGE_WIN_FRAC and map positions
        d_ab = MAP_B - MAP_A
        d_ac = MAP_C - MAP_A
        p_b = (PHAGE_WIN_FRAC - d_ab) / PHAGE_WIN_FRAC
        p_c = max(0.0, (PHAGE_WIN_FRAC - d_ac) / PHAGE_WIN_FRAC)
        target_b_h = 2.25
        target_c_h = target_b_h * (p_c / p_b)

        base_y = -2.35
        bar_b_h = ValueTracker(0.08)
        bar_c_h = ValueTracker(0.08)
        bar_b = always_redraw(lambda: Rectangle(
            width=1.85, height=bar_b_h.get_value(),
            stroke_color=GROWTH_COL, stroke_width=3.5,
            fill_color=GROWTH_COL, fill_opacity=0.84,
        ).move_to([-2.0, base_y + bar_b_h.get_value() / 2, 0]))
        bar_c = always_redraw(lambda: Rectangle(
            width=1.85, height=bar_c_h.get_value(),
            stroke_color=DONOR_DNA, stroke_width=3.5,
            fill_color=DONOR_DNA, fill_opacity=0.84,
        ).move_to([2.0, base_y + bar_c_h.get_value() / 2, 0]))
        baseline = Line([-3.8, base_y, 0], [3.8, base_y, 0], color=TEXT, stroke_width=3.5)
        lb = T("A and B / all A", size=26, color=GROWTH_COL, weight=BOLD).move_to([-2.0, base_y - 0.46, 0])
        lc = T("A and C / all A", size=26, color=DONOR_DNA, weight=BOLD).move_to([2.0, base_y - 0.46, 0])
        self.add(baseline, bar_b, bar_c, lb, lc)
        self.play(bar_b_h.animate.set_value(target_b_h), bar_c_h.animate.set_value(target_c_h), run_time=2.4, rate_func=smooth)
        self.finish()


class S11GradGrowth(SpokenScene):
    """Hex hops College -> Graduate. Linear gold fragment aligns with white recipient
    chromosome; two flanking crossovers replace segment with gold; leftover fades;
    cell divides into two daughters and yields green colony."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        cell_c = np.array([0.0, -0.35, 0])
        cell = make_cell(cell_c, width=6.2, height=3.8, color=RECIPIENT_CELL)
        r_chrom = make_chrom(cell_c + DOWN * 0.25, radius=1.22, color=RECIPIENT_DNA, double=False, stroke=4.6)
        broken_a = gene_tile("A", RECIPIENT_DNA, broken=True, size=0.46, text_size=24).move_to(
            cell_c + DOWN * 0.25 + UP * 1.22)
        frag_line = Line([-1.45, 1.15, 0], [1.45, 1.15, 0], color=DONOR_DNA, stroke_width=6.8)
        frag_line.layout_ok = True
        gold_a = gene_tile("A", DONOR_DNA, size=0.46, text_size=24).move_to([0.0, 1.15, 0])
        self.add(badge, tag, cell, r_chrom, broken_a, frag_line, gold_a)

        self.at("growth measures more")
        hop_badge(self, badge, 3)

        self.at("must join")
        x1 = DashedLine([-0.82, 1.15, 0], [-0.82, 0.56, 0], color=GOLD, stroke_width=4.0)
        x2 = DashedLine([0.82, 1.15, 0], [0.82, 0.56, 0], color=GOLD, stroke_width=4.0)
        x1.layout_ok = True
        x2.layout_ok = True
        int_arc = Arc(radius=1.22, start_angle=PI / 2 - 0.52, angle=1.04,
                      arc_center=cell_c + DOWN * 0.25, stroke_color=DONOR_DNA, stroke_width=8.5)
        int_arc.layout_ok = True
        self.play(Create(x1), Create(x2), run_time=0.5)
        self.play(
            gold_a.animate.move_to(broken_a.get_center()),
            FadeOut(broken_a),
            Create(int_arc),
            FadeOut(frag_line),
            FadeOut(x1),
            FadeOut(x2),
            run_time=1.05,
        )

        self.at("inherited")
        d1 = VGroup(
            make_cell([-2.45, -0.35, 0], width=3.5, height=2.35, color=RECIPIENT_CELL),
            make_chrom([-2.45, -0.35, 0], radius=0.76, color=RECIPIENT_DNA, double=False, stroke=3.8),
            gene_tile("A", DONOR_DNA, size=0.42, text_size=22).move_to([-2.45, 0.41, 0]),
        )
        d2 = VGroup(
            make_cell([2.45, -0.35, 0], width=3.5, height=2.35, color=RECIPIENT_CELL),
            make_chrom([2.45, -0.35, 0], radius=0.76, color=RECIPIENT_DNA, double=False, stroke=3.8),
            gene_tile("A", DONOR_DNA, size=0.42, text_size=22).move_to([2.45, 0.41, 0]),
        )
        self.play(
            FadeOut(VGroup(cell, r_chrom, int_arc, gold_a)),
            FadeIn(d1, shift=LEFT * 0.4),
            FadeIn(d2, shift=RIGHT * 0.4),
            run_time=0.9,
        )
        col = Circle(radius=0.62, stroke_color=GROWTH_COL, stroke_width=3,
                     fill_color=GROWTH_COL, fill_opacity=0.88).move_to([0, -2.55, 0])
        col_lab = T("inherited growth", size=28, color=GROWTH_COL, weight=BOLD).next_to(col, RIGHT, buff=0.28)
        self.play(FadeIn(col, scale=0.4), FadeIn(col_lab), run_time=0.55)
        self.finish()


class S12GradControls(SpokenScene):
    """Side-by-side selective dishes: left = no donor DNA (empty expected), right = known
    working A (green colonies expected). Then two RED failure modes one at a time."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        head = T("growth requires working A", size=32, color=GROWTH_COL, weight=BOLD).move_to([0.9, 2.75, 0])
        left_dish = make_dish(center=[-2.95, -0.45, 0], radius=1.75, stroke_color=GREY, label="no donor DNA", label_pos=DOWN)
        right_dish = make_dish(center=[2.95, -0.45, 0], radius=1.75, stroke_color=GREY, label="known working A", label_pos=DOWN)
        col_pts = [(-0.56, 0.48), (0.40, 0.56), (0.56, -0.40), (-0.40, -0.48), (0.04, 0.04)]
        col_r = ValueTracker(0.08)
        cols = always_redraw(lambda: VGroup(*[
            Circle(radius=col_r.get_value(), stroke_color=GROWTH_COL, stroke_width=2.5,
                   fill_color=GROWTH_COL, fill_opacity=0.90).move_to([2.95 + dx, -0.45 + dy, 0])
            for dx, dy in col_pts
        ]))
        self.add(badge, tag, head, left_dish, right_dish, cols)

        # Expected right-dish growth
        self.play(col_r.animate.set_value(0.28), run_time=2.8, rate_func=smooth)

        # Failure 1: unexpected colony on no-donor dish
        self.at("growth without transfer")
        bad_col = Circle(radius=0.38, stroke_color=GROWTH_COL, stroke_width=2.5,
                         fill_color=GROWTH_COL, fill_opacity=0.90).move_to([-2.95, -0.45, 0])
        bad_ring = Circle(radius=1.81, stroke_color=FAIL_COL, stroke_width=8).move_to([-2.95, -0.45, 0])
        bad_ring.layout_ok = True
        f1 = T("growth without transfer", size=26, color=FAIL_COL, weight=BOLD).move_to([-2.95, 1.66, 0])
        self.play(FadeIn(bad_col, scale=0.4), Create(bad_ring), FadeIn(f1), run_time=0.7)

        # Failure 2: reset left, unexpectedly empty known-working dish
        self.at("miss transfers")
        bad_ring2 = Circle(radius=1.81, stroke_color=FAIL_COL, stroke_width=8).move_to([2.95, -0.45, 0])
        bad_ring2.layout_ok = True
        f2 = T("test misses transfer", size=26, color=FAIL_COL, weight=BOLD).move_to([2.95, 1.66, 0])
        self.play(
            FadeOut(VGroup(bad_col, bad_ring, f1)),
            col_r.animate.set_value(0.01),
            Create(bad_ring2),
            FadeIn(f2),
            run_time=0.8,
        )
        note = T("each gene test uses this control pair", size=24, color=TEXT).move_to([-0.5, -3.20, 0])
        self.play(FadeIn(note), run_time=0.45)
        self.finish()


class S13GradLimits(SpokenScene):
    """Fixed gold DNA map. B's timeline marker slides later ('delay detection'); B's
    cotransduction bar shrinks ('lower counts'); then A-B-C beside B-A-C with equal
    distances from A ('phage data with A alone')."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        tx0, tx1, ty = -4.9, 4.9, -1.65
        gmap = linear_map(tx0, tx1, 1.05, tile_size=0.52, text_size=26)
        tl = Line([tx0, ty, 0], [tx1, ty, 0], color=TEXT, stroke_width=4.5)
        xa = tx0 + MAP_A * (tx1 - tx0)
        xb = tx0 + MAP_B * (tx1 - tx0)
        xc = tx0 + MAP_C * (tx1 - tx0)
        ma = gene_tile("A", DONOR_DNA, size=0.52, text_size=26).move_to([xa, ty + 0.52, 0])
        mb = gene_tile("B", DONOR_DNA, size=0.52, text_size=26).move_to([xb, ty + 0.52, 0])
        mc = gene_tile("C", DONOR_DNA, size=0.52, text_size=26).move_to([xc, ty + 0.52, 0])
        tl_lab = T("mating duration", size=26, color=TEXT).move_to([0, ty - 0.46, 0])
        self.add(badge, tag, gmap, tl, ma, mb, mc, tl_lab)

        self.at("delay detection")
        self.play(mb.animate.shift(RIGHT * 2.4), run_time=1.4, rate_func=smooth)

        self.at("lower")
        self.play(FadeOut(VGroup(tl, ma, mb, mc, tl_lab)), run_time=0.35)
        by = -2.40
        bh = ValueTracker(2.05)
        ch = ValueTracker(0.60)
        bar_b = always_redraw(lambda: Rectangle(
            width=1.75, height=bh.get_value(), stroke_color=GROWTH_COL, stroke_width=3.5,
            fill_color=GROWTH_COL, fill_opacity=0.84,
        ).move_to([-2.0, by + bh.get_value() / 2, 0]))
        bar_c = always_redraw(lambda: Rectangle(
            width=1.75, height=ch.get_value(), stroke_color=DONOR_DNA, stroke_width=3.5,
            fill_color=DONOR_DNA, fill_opacity=0.84,
        ).move_to([2.0, by + ch.get_value() / 2, 0]))
        bl = Line([-3.8, by, 0], [3.8, by, 0], color=TEXT, stroke_width=3.5)
        lb = T("B with A", size=26, color=GROWTH_COL, weight=BOLD).move_to([-2.0, by - 0.42, 0])
        lc = T("C with A", size=26, color=DONOR_DNA, weight=BOLD).move_to([2.0, by - 0.42, 0])
        self.add(bl, bar_b, bar_c, lb, lc)
        self.play(bh.animate.set_value(0.95), run_time=1.5, rate_func=smooth)

        self.at("shared transfer")
        self.play(FadeOut(VGroup(gmap, bl, bar_b, bar_c, lb, lc)), run_time=0.4)

        def _order_map(y, order, x_pos):
            line = Line([-4.2, y, 0], [4.2, y, 0], color=DONOR_DNA, stroke_width=6.0)
            line.layout_ok = True
            tiles = VGroup(*[
                gene_tile(let, DONOR_DNA, size=0.54, text_size=26).move_to([xp, y, 0])
                for let, xp in zip(order, x_pos)
            ])
            return VGroup(line, tiles)

        m1 = _order_map(0.65, ["A", "B", "C"], [-1.7, -0.35, 2.2])
        m2 = _order_map(-1.05, ["B", "A", "C"], [-3.05, -1.7, 2.2])
        amb_lab = T("phage data with A alone", size=32, color=FAIL_COL, weight=BOLD).move_to([0.0, -2.45, 0])
        self.play(FadeIn(m1), FadeIn(m2), FadeIn(amb_lab), run_time=0.75)
        self.finish()


class S14GradEnabled(SpokenScene):
    """Subdued donor DNA background (fill_opacity=0 so no brown fill!). Three quick objects."""

    def construct(self):
        badge = level_badge(3)
        bg_dna = make_chrom([0, -0.2, 0], radius=2.35, color=DONOR_DNA, stroke=4.0, stroke_opacity=0.22)
        self.add(badge, bg_dna)

        # 1. Chromosome maps (keep visible until phage crosses clause)
        c_map = make_chrom([0, 0.15, 0], radius=1.75, color=DONOR_DNA, stroke=5.5)
        tiles = place_tiles_on_circle([0, 0.15, 0], 1.75, [0.3, 0.9, 2.2, 3.8, 5.1],
                                      ["A", "B", "C", "D", "E"], color=DONOR_DNA, size=0.46, text_size=24)
        lab1 = T("chromosome maps", size=34, color=DONOR_DNA, weight=BOLD).move_to([0, -2.35, 0])
        g1 = VGroup(c_map, tiles, lab1)
        self.play(FadeIn(g1), run_time=0.6)

        # 2. Phage crosses within genes
        self.at("phage crosses")
        p1 = make_phage(scale=0.95, color=PHAGE_COL, cargo="donor").move_to([-2.6, 1.15, 0])
        p2 = make_phage(scale=0.95, color=PHAGE_COL, cargo="donor").move_to([2.6, 1.15, 0])
        mp_lab = T("mutant phages", size=26, color=PHAGE_COL, weight=BOLD).move_to([0, 1.45, 0])
        gene_bar = RoundedRectangle(corner_radius=0.14, width=6.6, height=0.95,
                                    stroke_color=DONOR_DNA, stroke_width=4.5,
                                    fill_color=DONOR_DNA, fill_opacity=0.16).move_to([0, -0.75, 0])
        sites = VGroup(*[
            Line([x, -1.22, 0], [x, -0.28, 0], color=TEXT, stroke_width=4.5)
            for x in (-2.2, -1.2, 0.1, 1.75)
        ])
        lab2 = T("maps within genes", size=34, color=PHAGE_COL, weight=BOLD).move_to([0, -2.35, 0])
        g2 = VGroup(p1, p2, mp_lab, gene_bar, sites, lab2)
        self.play(FadeOut(g1), FadeIn(g2), run_time=0.45)

        # 3. Genetic code (schematic row of DNA letters divided into groups)
        self.at("genetic code")
        letters = ["A", "T", "G", "C", "G", "A", "T", "C", "C"]
        row = VGroup()
        for i, ch in enumerate(letters):
            gx = -3.4 + i * 0.72 + (i // 3) * 0.48
            row.add(M(ch, size=40, color=DONOR_DNA).move_to([gx, 0.05, 0]))
        braces = VGroup(*[
            Line([-3.65 + g * 2.64, -0.52, 0], [-1.72 + g * 2.64, -0.52, 0],
                 color=TEXT, stroke_width=4.0)
            for g in range(3)
        ])
        lab3 = T("genetic code", size=34, color=TEXT, weight=BOLD).move_to([0, -1.40, 0])
        sc = scope_tag("schematic")
        g3 = VGroup(row, braces, lab3, sc)
        self.play(FadeOut(g2), FadeIn(g3), run_time=0.45)
        self.finish()


class S15Close(SpokenScene):
    """Corner badge expands into full HopLadder at frame left (here=3) beside the
    schematic gold gene map. Each rung fills on the required single-word cue."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        gmap = linear_map(1.5, 6.2, 0.10, tile_size=0.46, text_size=24)
        ab_frag = Line([gmap.xs["A"] - 0.35, 0.85, 0], [gmap.xs["B"] + 0.35, 0.85, 0],
                       color=PHAGE_COL, stroke_width=7.5)
        ab_lab = T("phage fragment", size=24, color=PHAGE_COL, weight=BOLD).next_to(ab_frag, UP, buff=0.14)
        dir_arr = Arrow([1.5, -0.55, 0], [6.2, -0.55, 0], color=DONOR_DNA, stroke_width=4.5, buff=0)
        dir_arr.layout_ok = True
        lad = HopLadder(
            [dict(level=lv) for lv in LEVEL_NAMES],
            here=3, x=-5.85, y_bottom=-2.45, spacing=1.52, text_w=5.85, hex_h=0.72,
            level_size=22, title_size=23, note_size=22,
        )
        self.add(tag, badge, gmap, ab_frag, ab_lab)

        self.at("watching")
        r0 = lad.fill(0, RUNG_TITLES[0])
        self.play(FadeOut(badge), FadeIn(lad), FadeIn(r0), run_time=0.55)

        self.at("genes")
        self.play(FadeIn(lad.fill(1, RUNG_TITLES[1])), GrowArrow(dir_arr), run_time=0.45)

        self.at("between")
        self.play(FadeIn(lad.fill(2, RUNG_TITLES[2])), run_time=0.4)

        self.at("reveals")
        self.play(FadeIn(lad.fill(3, RUNG_TITLES[3])), run_time=0.4)
        self.finish()


class S16End(EndCard):
    LINE = "Watching how genes move between cells reveals where they sit along the DNA."
