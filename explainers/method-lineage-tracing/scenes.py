"""
Lineage Tracing (method-lineage-tracing-ladder) — STEMhop narrated teaching film.

COLOUR MAP (one colour per concept for the entire film):
  TEAL      (#3FB8C0) = glowing inherited mark (fluorescent protein & glowing cells only)
  ORANGE    (#F27A24) = removable DNA stop
  PURPLE    (#B07CE8) = Cre enzyme
  GOLD      (#D4A843) = cell-type protein test (also level-badge current rung & name)
  GREEN     (#83C167) = passing check
  RED       (#FC6255) = failing check
  GRAY      (#8B93A1) = unmarked cells & neutral tissue context
  REPORTER  (#E8EAF0) = neutral white rectangle with dark outline for the reporter gene

ONE CARRIED WORLD:
  A schematic slice of growing tissue inside a living organism (not a culture dish), with
  round and elongated neutral GRAY cells placed deterministically from seed 7. Every scene
  reuses this same tissue field and viewing orientation, plus the circular DNA-track inset
  when zooming into a cell nucleus.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
  s00_g7_hook       : cells settle & expand radially outward along a computed growth factor,
                      then split into side-by-side Earlier (round) and Later (mixed) patches.
  s02_g7_family     : one marked cell divides 1 -> 2 -> 4 while neighbors divide; thin TEAL
                      connectors follow actual parent->daughter vectors as descendants spread.
  s03_hs_reporter   : reading dot travels along a schematic DNA track; in the key it makes
                      TEAL protein dots; on the real track it hits the ORANGE stop and halts.
  s04_hs_activate   : drug brightens PURPLE Cre, Cre lifts the ORANGE stop out, DNA ends slide
                      together, reading dot traverses reporter gene, TEAL dots emerge, cell
                      glows, treatment-window bar runs, and sparse field zooms to 1 isolated cell.
  s05_hs_inherit    : drug fades, joined DNA track duplicates into 2 copies entering 2 daughters
                      while a neighbor keeps the stopped track; inset shrinks and cell divides 2 -> 4.
  s06_hs_uses       : three small schematic vignettes grow and recede beside the living tissue.
  s07_col_read      : Early isolated TEAL cell zooms to reveal GOLD protein test separate from
                      TEAL mark; shrinks to left while a Later cell test & clone outline appear.
  s08_col_predict   : Early (1 TEAL round) and Later (TEAL round + elongated with distinct GOLD
                      symbols) pulse in sequence as the predict question arrives.
  s10_col_answer    : bracket wraps Later TEAL cells, dashed inferred-ancestry line connects from
                      Early TEAL cell, fate-map label and crossed-out cause arrow appear.
  s11_grad_founders : three cleared-between checks: timing bar + extra late TEAL cell (RED),
                      two nearby founders intermingling (RED) vs sparse spacing check (GREEN),
                      and two nearby founders carrying distinct striped DNA-tag rectangles.
  s12_grad_controls : two matched panels (no-drug control + stray TEAL leak in RED; stop-free
                      visibility check + silent elongated cell in RED) shown one at a time.
  s13_grad_enabled  : neural crest cluster, branched microglia cell, and plant stem cross-section
                      with a narrow TEAL cambium sector animate in one per phrase.
  s14_close         : Early + Later TEAL field holds with dashed inferred-ancestry line; TEAL
                      marks pulse as the corner badge expands into the full HopLadder at left.
"""

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film colour map
MARK_TEAL = "#3FB8C0"
STOP_ORANGE = "#F27A24"
CRE_PURPLE = "#B07CE8"
TEST_GOLD = "#D4A843"
PASS_GREEN = "#83C167"
FAIL_RED = "#FC6255"
CELL_GRAY = "#8B93A1"
REPORTER_WHITE = "#E8EAF0"
DARK_INK = "#161B24"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Level badge helper
def level_badge(level_index):
    """Mini HopLadder in the reserved top-left box: x -6.3..-3.6, y 1.7..3.5.
    Simplest rung (Grade 7) is at the bottom (index 0); Graduate is at top (index 3).
    """
    x = -5.92
    half = 0.22
    y_bottom = 1.92
    spacing = 0.36
    rung_ys = [y_bottom + i * spacing for i in range(4)]

    rails = VGroup(*[
        Line([x + s * half, y_bottom - 0.14, 0], [x + s * half, rung_ys[-1] + 0.38, 0],
             color=TEXT, stroke_width=2.8)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, ry, 0], [x + half, ry, 0], color=TEXT, stroke_width=3.6)
        for ry in rung_ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line([x - half * 0.85, rung_ys[level_index], 0],
                [x + half * 0.85, rung_ys[level_index], 0],
                color=GOLD, stroke_width=4.5)
    gold.layout_ok = True

    hexm = hex_mascot(0.30)
    hexm.move_to([x, rung_ys[level_index] + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([-5.54, (y_bottom + rung_ys[-1]) / 2 + 0.04, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.62:
        label.scale_to_fit_width(-3.62 - (-5.54))
        label.move_to([-5.54, (y_bottom + rung_ys[-1]) / 2 + 0.04, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold, hexm, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hexm
    g.label = label
    g.rung_ys = rung_ys
    g.x_mid = x
    g.level_index = level_index
    return g


def badge_hop(scene, badge, new_level):
    """Hop Hex up one rung on the badge, move gold, swap the level name cleanly (no overlap)."""
    new_y = badge.rung_ys[new_level]
    new_hex_pos = np.array([badge.x_mid, new_y + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    old_label = badge.label
    anchor = old_label.get_left()
    new_label.move_to(anchor, aligned_edge=LEFT)
    if new_label.get_right()[0] > -3.62:
        new_label.scale_to_fit_width(-3.62 - anchor[0])
        new_label.move_to(anchor, aligned_edge=LEFT)

    badge.remove(old_label)
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(new_hex_pos),
        badge.gold.animate.move_to([badge.x_mid, new_y, 0]),
        FadeOut(old_label),
        run_time=0.52,
        rate_func=smooth,
    )
    scene.remove(old_label)
    badge.label = new_label
    badge.level_index = new_level
    badge.add(new_label)
    scene.play(
        FadeIn(new_label),
        badge.animate.scale(1.12, about_point=badge.get_corner(UL)),
        rate_func=there_and_back,
        run_time=0.34,
    )


# ------------------------------------------------------------------ Cell & tissue builders
def make_cell(kind="round", radius=0.28, color=CELL_GRAY, marked=False, angle=0.0,
              fill_opacity=None, stroke_width=2.8, glow=False):
    """Build a schematic round or elongated cell (no molecular structure)."""
    c = MARK_TEAL if marked else color
    if fill_opacity is None:
        fill_opacity = 0.42 if marked else 0.22
    if kind == "round":
        body = Circle(radius=radius, stroke_color=c, stroke_width=stroke_width,
                      fill_color=c, fill_opacity=fill_opacity)
        nuc = Circle(radius=radius * 0.36, stroke_color=c, stroke_width=1.4,
                     fill_color=c, fill_opacity=0.28 if marked else 0.14)
        cell = VGroup(body, nuc)
    else:
        body = RoundedRectangle(corner_radius=radius * 0.72, width=radius * 2.55,
                                height=radius * 1.12, stroke_color=c, stroke_width=stroke_width,
                                fill_color=c, fill_opacity=fill_opacity).rotate(angle)
        nuc = Ellipse(width=radius * 0.85, height=radius * 0.42, stroke_color=c,
                      stroke_width=1.4, fill_color=c,
                      fill_opacity=0.28 if marked else 0.14).rotate(angle)
        cell = VGroup(body, nuc)
    if glow and marked:
        halo = body.copy().set_fill(opacity=0.0).set_stroke(MARK_TEAL, width=stroke_width + 5, opacity=0.32)
        cell.add_to_back(halo)
    cell.body = body
    cell.nuc = nuc
    cell.kind = kind
    cell.radius = radius
    return cell


def cell_test_symbol(kind="round", center=ORIGIN, scale=1.0):
    """Distinct GOLD protein-test symbol for cell type identification."""
    if kind == "round":
        s = Square(side_length=0.22 * scale, stroke_color=TEST_GOLD, stroke_width=2.4,
                   fill_color=TEST_GOLD, fill_opacity=0.88).rotate(PI / 4)
    else:
        s = Triangle(stroke_color=TEST_GOLD, stroke_width=2.4,
                     fill_color=TEST_GOLD, fill_opacity=0.88).scale(0.15 * scale)
    s.move_to(center)
    return s


def make_cre_block(center=ORIGIN, active=False, scale=1.0, with_label=True):
    """PURPLE functional block representing Cre enzyme."""
    op = 0.88 if active else 0.30
    sw = 2.8 if active else 1.8
    box = RoundedRectangle(corner_radius=0.08, width=0.92 * scale, height=0.44 * scale,
                           stroke_color=CRE_PURPLE, stroke_width=sw,
                           fill_color=CRE_PURPLE, fill_opacity=op)
    g = VGroup(box)
    if with_label:
        lbl = T("Cre", size=22, color=TEXT if active else CRE_PURPLE, weight=BOLD)
        g.add(lbl.move_to(box))
    g.move_to(center)
    return g


def make_dna_track(center=ORIGIN, width=4.4, has_stop=True, joined=False, label_size=22,
                   rep_text="reporter gene"):
    """Schematic DNA track with neutral white reporter rectangle and optional ORANGE stop.
    Track lines STOP at the box edges and labels sit cleanly ABOVE the boxes so nothing ever
    straddles or scales below 22 pt.
    """
    c = np.array(center, dtype=float)
    left_x = c[0] - width / 2
    right_x = c[0] + width / 2
    y = c[1]
    gap = 0.12

    rep_w = max(1.15, width * 0.28)
    stop_w = max(0.82, width * 0.20)
    rep_x = c[0] + (width * 0.12 if joined else width * 0.20)
    stop_x = c[0] - width * 0.19

    rep_l, rep_r = rep_x - rep_w / 2, rep_x + rep_w / 2
    stop_l, stop_r = stop_x - stop_w / 2, stop_x + stop_w / 2

    def _seg(x0, x1):
        return VGroup(
            Line([x0, y + gap / 2, 0], [x1, y + gap / 2, 0], color=TEXT, stroke_width=3.2),
            Line([x0, y - gap / 2, 0], [x1, y - gap / 2, 0], color=TEXT, stroke_width=3.2),
        )

    if joined or not has_stop:
        track = VGroup(_seg(left_x, rep_l), _seg(rep_r, right_x))
    else:
        track = VGroup(_seg(left_x, stop_l), _seg(stop_r, rep_l), _seg(rep_r, right_x))

    # Neutral white reporter rectangle with crisp dark inner outline
    rep_outer = Rectangle(width=rep_w + 0.05, height=0.52, stroke_color=CELL_GRAY,
                          stroke_width=1.6, fill_opacity=0).move_to([rep_x, y, 0])
    rep_box = Rectangle(width=rep_w, height=0.47, stroke_color=DARK_INK, stroke_width=3.0,
                        fill_color=REPORTER_WHITE, fill_opacity=0.96).move_to([rep_x, y, 0])
    rep_lbl = T(rep_text, size=label_size, color=REPORTER_WHITE, weight=BOLD)
    rep_lbl.next_to(rep_outer, UP, buff=0.10)
    rep_group = VGroup(rep_outer, rep_box, rep_lbl)

    g = VGroup(track, rep_group)
    g.track = track
    g.rep_box = rep_box
    g.rep_lbl = rep_lbl
    g.rep_group = rep_group
    g.start_pt = np.array([left_x + 0.14, y, 0])
    g.end_pt = np.array([right_x - 0.14, y, 0])
    g.rep_pt = np.array([rep_x, y, 0])
    g.stop_pt = np.array([stop_x, y, 0])
    g.stop_left_x = stop_l

    # Flanking boundary marks for Cre excision
    bm_l = Line([stop_l - 0.10, y - 0.34, 0], [stop_l - 0.10, y + 0.34, 0],
                color=CRE_PURPLE, stroke_width=3.0)
    bm_r = Line([stop_r + 0.10, y - 0.34, 0], [stop_r + 0.10, y + 0.34, 0],
                color=CRE_PURPLE, stroke_width=3.0)
    g.boundaries = VGroup(bm_l, bm_r)

    if has_stop:
        stop_box = RoundedRectangle(corner_radius=0.06, width=stop_w, height=0.48,
                                    stroke_color=STOP_ORANGE, stroke_width=3.0,
                                    fill_color=STOP_ORANGE, fill_opacity=0.90).move_to([stop_x, y, 0])
        stop_lbl = T("stop", size=label_size, color=STOP_ORANGE, weight=BOLD)
        stop_lbl.next_to(stop_box, UP, buff=0.10)
        stop_group = VGroup(stop_box, stop_lbl)
        g.stop_group = stop_group
        g.stop_box = stop_box
        g.stop_lbl = stop_lbl
        g.add(stop_group)
    else:
        g.stop_group = None

    return g


def make_striped_tag(pattern="vertical", center=ORIGIN, scale=1.0):
    """Small neutral DNA-tag rectangle with vertical or diagonal stripe pattern."""
    w, h = 0.34 * scale, 0.22 * scale
    box = Rectangle(width=w, height=h, stroke_color=TEXT, stroke_width=2.0,
                    fill_color=BG, fill_opacity=0.92).move_to(center)
    stripes = VGroup()
    if pattern == "vertical":
        for dx in (-0.09, 0.0, 0.09):
            stripes.add(Line(box.get_center() + np.array([dx * scale, -h / 2 + 0.02, 0]),
                             box.get_center() + np.array([dx * scale, h / 2 - 0.02, 0]),
                             color=TEXT, stroke_width=2.2))
    else:
        for dx in (-0.10, -0.02, 0.06):
            stripes.add(Line(box.get_center() + np.array([(dx - 0.04) * scale, -h / 2 + 0.02, 0]),
                             box.get_center() + np.array([(dx + 0.06) * scale, h / 2 - 0.02, 0]),
                             color=GOLD, stroke_width=2.2))
    g = VGroup(box, stripes)
    g.layout_ok = True
    return g


def make_tissue_frame(width=6.8, height=4.4, center=ORIGIN, label="tissue, schematic", label_size=22):
    """Organic living-tissue slice border (distinct from a circular petri dish)."""
    outer = RoundedRectangle(corner_radius=0.55, width=width, height=height,
                             stroke_color=CELL_GRAY, stroke_width=3.2,
                             fill_color="#171C26", fill_opacity=0.92).move_to(center)
    inner = RoundedRectangle(corner_radius=0.45, width=width - 0.16, height=height - 0.16,
                             stroke_color=CELL_GRAY, stroke_width=1.2,
                             stroke_opacity=0.45, fill_opacity=0).move_to(center)
    g = VGroup(outer, inner)
    g.outer = outer
    g.inner = inner
    if label:
        tag = T(label, size=label_size, color=CELL_GRAY)
        tag.move_to([outer.get_right()[0] - 0.25 - tag.width / 2,
                     outer.get_bottom()[1] - 0.26, 0])
        g.tag = tag
        g.add(tag)
    else:
        g.tag = None
    return g


def _base_layout_early():
    """Deterministic positions & scales for the Early tissue patch (relative coords in [-1, 1])."""
    rng = np.random.default_rng(7)
    pts = [
        (-0.62,  0.46), (-0.18,  0.55), ( 0.30,  0.50), ( 0.68,  0.34),
        (-0.70, -0.02), (-0.28,  0.04), ( 0.14,  0.08), ( 0.54, -0.08),
        (-0.56, -0.50), (-0.12, -0.46), ( 0.34, -0.48), ( 0.72, -0.46),
        ( 0.02, -0.18), (-0.42,  0.26), ( 0.42,  0.24),
    ]
    out = []
    for x, y in pts:
        jx, jy = rng.uniform(-0.04, 0.04, 2)
        out.append((x + jx, y + jy, float(rng.uniform(0.92, 1.08))))
    return out


def _base_layout_later():
    """Deterministic positions, kinds & angles for the Later mixed tissue patch."""
    rng = np.random.default_rng(19)
    specs = [
        (-0.72,  0.56, "round", 0.0),
        (-0.36,  0.60, "elong", 0.35),
        ( 0.06,  0.62, "round", 0.0),
        ( 0.48,  0.56, "elong", -0.28),
        ( 0.78,  0.36, "round", 0.0),
        (-0.76,  0.14, "elong", -0.42),
        (-0.36,  0.18, "round", 0.0),
        ( 0.04,  0.20, "elong", 0.22),
        ( 0.44,  0.14, "round", 0.0),
        ( 0.78, -0.08, "elong", 0.50),
        (-0.66, -0.32, "round", 0.0),
        (-0.24, -0.26, "elong", -0.18),
        ( 0.16, -0.24, "round", 0.0),
        ( 0.56, -0.38, "elong", 0.15),
        (-0.72, -0.64, "elong", 0.30),
        (-0.30, -0.64, "round", 0.0),
        ( 0.18, -0.64, "elong", -0.35),
        ( 0.62, -0.66, "round", 0.0),
    ]
    out = []
    for x, y, kind, ang in specs:
        jx, jy = rng.uniform(-0.03, 0.03, 2)
        out.append((x + jx, y + jy, kind, ang, float(rng.uniform(0.92, 1.06))))
    return out


EARLY_SPECS = _base_layout_early()
LATER_SPECS = _base_layout_later()


def build_early_field(width=5.4, height=3.8, center=ORIGIN, marked_indices=(), cell_scale=1.0,
                      label="tissue, schematic", label_size=22):
    frame = make_tissue_frame(width, height, center=center, label=label, label_size=label_size)
    cells = VGroup()
    c = np.array(center, dtype=float)
    for i, (rx, ry, sc) in enumerate(EARLY_SPECS):
        pos = c + np.array([rx * (width * 0.42), ry * (height * 0.40), 0])
        m = make_cell("round", radius=0.25 * sc * cell_scale, marked=(i in marked_indices), glow=(i in marked_indices))
        m.move_to(pos)
        cells.add(m)
    return frame, cells


def build_later_field(width=5.4, height=3.8, center=ORIGIN, marked_indices=(), test_indices=(),
                      cell_scale=1.0, label="tissue, schematic", label_size=22):
    frame = make_tissue_frame(width, height, center=center, label=label, label_size=label_size)
    cells = VGroup()
    tests = VGroup()
    c = np.array(center, dtype=float)
    for i, (rx, ry, kind, ang, sc) in enumerate(LATER_SPECS):
        pos = c + np.array([rx * (width * 0.42), ry * (height * 0.40), 0])
        m = make_cell(kind, radius=0.22 * sc * cell_scale, marked=(i in marked_indices),
                      angle=ang, glow=(i in marked_indices))
        m.move_to(pos)
        cells.add(m)
        if i in test_indices:
            sym = cell_test_symbol(kind, center=pos, scale=1.0 * cell_scale)
            tests.add(sym)
    return frame, cells, tests


# Indices used consistently across s07, s08, s09, s10, s14:
SOLE_EARLY_IDX = 5   # round cell near center-left
LATER_MARKED_IDXS = (6, 7, 8, 12, 13)  # mix of round (6, 8, 12) and elongated (7, 13)


def make_treatment_bar(center=ORIGIN, width=4.4, height=0.82):
    """Schematic treatment-window bar (rises and falls on a timeline, no numbers)."""
    c = np.array(center, dtype=float)
    axis = Line(c + LEFT * width / 2, c + RIGHT * width / 2, color=TEXT, stroke_width=2.6)
    arrow_tip = Arrow(c + RIGHT * (width / 2 - 0.15), c + RIGHT * (width / 2 + 0.18),
                      color=TEXT, stroke_width=2.6, buff=0, max_tip_length_to_length_ratio=0.6)
    w = width * 0.24
    x_bar = c[0] - width * 0.08
    y0 = c[1] + 0.02
    h = height * 0.68
    bar = Polygon(
        [x_bar - w * 0.75, y0, 0],
        [x_bar - w * 0.45, y0 + h, 0],
        [x_bar + w * 0.45, y0 + h, 0],
        [x_bar + w * 0.75, y0, 0],
        stroke_color=CRE_PURPLE, stroke_width=2.8, fill_color=CRE_PURPLE, fill_opacity=0.45,
    )
    lbl = T("drug window", size=22, color=CRE_PURPLE).next_to(bar, UP, buff=0.08)
    tlbl = T("time", size=22, color=CELL_GRAY).next_to(arrow_tip, RIGHT, buff=0.08)
    g = VGroup(axis, arrow_tip, bar, lbl, tlbl)
    g.bar = bar
    g.axis = axis
    return g


def make_check_icon(passed=True, center=ORIGIN, scale=1.0):
    col = PASS_GREEN if passed else FAIL_RED
    ring = Circle(radius=0.28 * scale, stroke_color=col, stroke_width=3.5,
                  fill_color=col, fill_opacity=0.18).move_to(center)
    if passed:
        mark = VMobject(stroke_color=col, stroke_width=4.2).set_points_as_corners([
            ring.get_center() + np.array([-0.12, -0.01, 0]) * scale,
            ring.get_center() + np.array([-0.02, -0.11, 0]) * scale,
            ring.get_center() + np.array([0.14, 0.11, 0]) * scale,
        ])
    else:
        mark = VGroup(
            Line(ring.get_center() + np.array([-0.10, -0.10, 0]) * scale,
                 ring.get_center() + np.array([0.10, 0.10, 0]) * scale, color=col, stroke_width=4.0),
            Line(ring.get_center() + np.array([-0.10, 0.10, 0]) * scale,
                 ring.get_center() + np.array([0.10, -0.10, 0]) * scale, color=col, stroke_width=4.0),
        )
    return VGroup(ring, mark)


# ------------------------------------------------------------------ Shared scenes
class S00G7Hook(SpokenScene):
    def construct(self):
        # Fill the frame with a growing schematic slice of tissue (no badge on hook)
        frame, cells, _ = build_later_field(width=8.6, height=5.1, center=[0.0, 0.15, 0],
                                            cell_scale=1.22, label="tissue, schematic", label_size=24)
        later_tag = frame.tag
        self.add(frame, cells)

        base_centers = [c.get_center().copy() for c in cells]
        origin = np.array([0.0, 0.15, 0.0])
        grow = ValueTracker(0.90)

        def update_growth(mob):
            s = grow.get_value()
            for cell, bc in zip(mob, base_centers):
                cell.move_to(origin + (bc - origin) * s)

        cells.add_updater(update_growth)
        self.play(grow.animate.set_value(1.07), run_time=3.6, rate_func=smooth)
        cells.remove_updater(update_growth)

        # On "how can scientists": slide Later patch right, reveal Earlier patch left + arrow + ?
        self.at("how can scientists")
        frame.remove(later_tag)
        self.play(FadeOut(later_tag, run_time=0.2))
        later_grp = VGroup(frame, cells)
        later_lbl = T("Later", size=30, color=TEXT, weight=BOLD).move_to([3.2, 2.55, 0])

        e_frame, e_cells = build_early_field(width=4.9, height=3.9, center=[-3.2, 0.05, 0],
                                             cell_scale=0.92, label="tissue, schematic", label_size=22)
        earlier_lbl = T("Earlier", size=30, color=TEXT, weight=BOLD).move_to([-3.2, 2.55, 0])
        arrow = Arrow([-0.6, 0.05, 0], [0.6, 0.05, 0], color=TEXT, stroke_width=4.5, buff=0.05)
        qmark = T("?", size=56, color=GOLD, weight=BOLD).next_to(arrow, UP, buff=0.22)
        qsub = T("which came from which?", size=26, color=GOLD).move_to([0.0, -2.95, 0])

        self.play(
            later_grp.animate.scale(0.57).move_to([3.2, -0.02, 0]),
            run_time=0.80,
            rate_func=smooth,
        )
        new_ltag = T("tissue, schematic", size=22, color=CELL_GRAY)
        new_ltag.move_to([frame.outer.get_right()[0] - 0.15 - new_ltag.width / 2,
                          frame.outer.get_bottom()[1] - 0.28, 0])

        self.play(
            FadeIn(e_frame), FadeIn(e_cells), FadeIn(new_ltag),
            FadeIn(earlier_lbl), FadeIn(later_lbl),
            GrowArrow(arrow), FadeIn(qmark, scale=0.8),
            run_time=0.85,
        )
        self.at("same starting cell")
        self.play(FadeIn(qsub, shift=UP * 0.1), run_time=0.55)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Lineage Tracing"


class S02G7Family(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        frame, cells = build_early_field(width=7.8, height=4.7, center=[0.65, -0.25, 0],
                                         cell_scale=1.06, label="tissue, schematic", label_size=22)
        self.add(badge, frame, cells)

        founder_idx = 5
        founder = cells[founder_idx]
        fpos = founder.get_center().copy()
        nb1 = cells[2]
        nb2 = cells[10]

        # Non-overlapping coordinates for neighbors pushed aside when the marked family divides
        nb_shifts = {
            0:  np.array([-0.55,  0.22, 0]),
            1:  np.array([-0.10,  0.34, 0]),
            4:  np.array([-0.26, -0.04, 0]),
            6:  np.array([ 0.34,  0.24, 0]),
            8:  np.array([-0.32, -0.18, 0]),
            9:  np.array([-0.20, -0.26, 0]),
            12: np.array([ 0.28, -0.28, 0]),
            13: np.array([-0.56,  0.44, 0]),
            14: np.array([ 0.36,  0.24, 0]),
        }

        # Place label cleanly BELOW the tissue box with thin pointer
        self.at("family name")
        tag0 = boxed_label("family name", MARK_TEAL, size=22, pad=0.10, fill_opacity=0.22)
        tag0.move_to([-1.25, -2.98, 0])
        ptr0 = Line(tag0.box.get_top() + UP * 0.04, fpos + DOWN * 0.30,
                    color=MARK_TEAL, stroke_width=2.0, stroke_opacity=0.85)
        ptr0.layout_ok = True
        self.play(FadeIn(tag0, shift=UP * 0.1), Create(ptr0), run_time=0.55)

        self.at("mark one cell")
        marked_founder = make_cell("round", radius=founder.radius, marked=True, glow=True).move_to(fpos)
        self.play(Transform(founder, marked_founder), run_time=0.55)

        self.at("divides")
        d1_pos = fpos + np.array([-0.46, 0.32, 0])
        d2_pos = fpos + np.array([0.46, -0.30, 0])
        d2 = make_cell("round", radius=0.23, marked=True, glow=True).move_to(d2_pos)
        conn12 = Line(d1_pos, d2_pos, color=MARK_TEAL, stroke_width=2.6)
        conn12.layout_ok = True
        nb1_d = make_cell("round", radius=0.22, marked=False).move_to(nb1.get_center() + np.array([0.52, 0.10, 0]))
        nb2_d = make_cell("round", radius=0.22, marked=False).move_to(nb2.get_center() + np.array([0.50, -0.04, 0]))
        ptr_d1 = Line(tag0.box.get_top() + UP * 0.04, d1_pos + DOWN * 0.26,
                      color=MARK_TEAL, stroke_width=2.0, stroke_opacity=0.8)
        ptr_d1.layout_ok = True

        # Gently part immediate neighbors so no cell overlaps
        part_anims = [cells[idx].animate.shift(vec) for idx, vec in nb_shifts.items()]
        self.play(
            founder.animate.move_to(d1_pos),
            FadeIn(d2, scale=0.6),
            Create(conn12),
            Transform(ptr0, ptr_d1),
            FadeIn(nb1_d, scale=0.6),
            FadeIn(nb2_d, scale=0.6),
            *part_anims,
            run_time=0.9,
        )
        d1_ref = founder

        self.at("inherit")
        # Second division: 2 -> 4 cleanly separated marked descendants, remove orphaned family-name box
        d1a_pos = fpos + np.array([-0.92, 0.42, 0])
        d1b_pos = fpos + np.array([-0.12, 0.48, 0])
        d2a_pos = fpos + np.array([0.74, -0.10, 0])
        d2b_pos = fpos + np.array([-0.02, -0.52, 0])

        d1b = make_cell("round", radius=0.23, marked=True, glow=True).move_to(d1b_pos)
        d2b = make_cell("round", radius=0.23, marked=True, glow=True).move_to(d2b_pos)
        c_1 = Line(d1a_pos, d1b_pos, color=MARK_TEAL, stroke_width=2.4)
        c_2 = Line(d2a_pos, d2b_pos, color=MARK_TEAL, stroke_width=2.4)
        c_mid = Line(d1b_pos, d2a_pos, color=MARK_TEAL, stroke_width=2.4)
        for ln in (c_1, c_2, c_mid):
            ln.layout_ok = True

        self.play(
            d1_ref.animate.move_to(d1a_pos),
            d2.animate.move_to(d2a_pos),
            FadeIn(d1b, scale=0.6),
            FadeIn(d2b, scale=0.6),
            FadeOut(conn12), FadeOut(ptr0), FadeOut(tag0),
            Create(c_1), Create(c_2), Create(c_mid),
            run_time=1.05,
        )

        self.at("lineage")
        # Highlight only the 4 marked cells with individual TEAL rings (never enclose/slice gray neighbors)
        lineage_rings = VGroup(*[
            Circle(radius=0.33, stroke_color=MARK_TEAL, stroke_width=3.0).move_to(p)
            for p in (d1a_pos, d1b_pos, d2a_pos, d2b_pos)
        ])
        lineage_lbl = T("lineage = family of marked cells", size=26, color=MARK_TEAL, weight=BOLD)
        lineage_lbl.move_to([0.65, 2.52, 0])
        self.play(
            LaggedStart(*[Create(r) for r in lineage_rings], lag_ratio=0.18),
            FadeIn(lineage_lbl),
            run_time=1.1,
        )

        self.at("identify")
        # Pulse only the connected marked family to illustrate identification
        marked_grp = VGroup(d1_ref, d1b, d2, d2b)
        self.play(
            marked_grp.animate.scale(1.08),
            lineage_rings.animate.set_stroke(width=4.6),
            rate_func=there_and_back,
            run_time=1.0,
        )

        self.at("spread apart")
        s1a = d1a_pos + np.array([-0.55, 0.32, 0])
        s1b = d1b_pos + np.array([0.42, 0.36, 0])
        s2a = d2a_pos + np.array([0.65, -0.22, 0])
        s2b = d2b_pos + np.array([-0.48, -0.40, 0])

        lc1 = always_redraw(lambda: Line(d1_ref.get_center(), d1b.get_center(), color=MARK_TEAL, stroke_width=2.4))
        lc2 = always_redraw(lambda: Line(d2.get_center(), d2b.get_center(), color=MARK_TEAL, stroke_width=2.4))
        lcm = always_redraw(lambda: Line(d1b.get_center(), d2.get_center(), color=MARK_TEAL, stroke_width=2.4))
        for ln in (lc1, lc2, lcm):
            ln.layout_ok = True
        self.remove(c_1, c_2, c_mid)
        self.add(lc1, lc2, lcm)

        # Keep gray neighbors gently clear of spreading teal cells
        spread_nbs = [
            cells[0].animate.shift(LEFT * 0.36 + UP * 0.16),
            cells[1].animate.shift(UP * 0.16),
            cells[8].animate.shift(LEFT * 0.25),
            cells[12].animate.shift(RIGHT * 0.20 + DOWN * 0.10),
        ]
        self.play(
            FadeOut(lineage_rings),
            d1_ref.animate.move_to(s1a),
            d1b.animate.move_to(s1b),
            d2.animate.move_to(s2a),
            d2b.animate.move_to(s2b),
            *spread_nbs,
            run_time=1.35,
            rate_func=smooth,
        )
        dot_row = VGroup(*[Dot(radius=0.09, color=MARK_TEAL) for _ in range(4)]).arrange(RIGHT, buff=0.22)
        dot_row.move_to([-1.25, -2.98, 0])
        self.play(FadeIn(dot_row, scale=0.7), run_time=0.55)
        self.finish()


class S03HsReporter(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        frame, cells = build_early_field(width=4.5, height=3.8, center=[-3.6, -0.45, 0],
                                         cell_scale=0.80, label="tissue, schematic", label_size=22)
        self.add(badge, frame, cells)

        self.at("for a lasting")
        badge_hop(self, badge, 1)

        self.at("changes DNA")
        target = cells[5]
        ring = Circle(radius=0.30, stroke_color=TEXT, stroke_width=3.2).move_to(target.get_center())
        inset = Circle(radius=2.55, stroke_color=TEXT, stroke_width=3.0,
                       fill_color="#121620", fill_opacity=0.96).move_to([2.15, 0.05, 0])
        zoom_l1 = Line(ring.get_top(), inset.get_center() + np.array([-1.8, 1.8, 0]),
                       color=CELL_GRAY, stroke_width=2.0)
        zoom_l2 = Line(ring.get_bottom(), inset.get_center() + np.array([-1.8, -1.8, 0]),
                       color=CELL_GRAY, stroke_width=2.0)
        zoom_l1.layout_ok = True
        zoom_l2.layout_ok = True

        dna = make_dna_track(center=[2.15, 0.65, 0], width=4.2, has_stop=False, label_size=22)
        inset_title = T("inside one cell (DNA, schematic)", size=24, color=CELL_GRAY).move_to([2.15, 2.95, 0])
        self.play(
            Create(ring),
            FadeIn(inset), Create(zoom_l1), Create(zoom_l2),
            FadeIn(inset_title), Create(dna.track), FadeIn(dna.rep_group),
            run_time=0.85,
        )

        # Separate illustration key showing reporter -> glowing protein
        self.at("glowing protein")
        key_box = RoundedRectangle(corner_radius=0.14, width=3.9, height=1.28,
                                   stroke_color=CELL_GRAY, stroke_width=2.0,
                                   fill_color="#171C26", fill_opacity=0.92).move_to([2.15, -0.95, 0])
        key_tag = T("key (illustration only)", size=22, color=CELL_GRAY).move_to([2.15, -0.52, 0])
        key_rep = Rectangle(width=1.25, height=0.38, stroke_color=DARK_INK, stroke_width=2.2,
                            fill_color=REPORTER_WHITE, fill_opacity=0.95).move_to([2.05, -1.12, 0])
        key_tl = Line([0.65, -1.12, 0], [key_rep.get_left()[0], -1.12, 0], color=TEXT, stroke_width=2.6)
        key_tr = Line([key_rep.get_right()[0], -1.12, 0], [3.55, -1.12, 0], color=TEXT, stroke_width=2.6)
        key_rl = T("reporter", size=22, color=REPORTER_WHITE, weight=BOLD).next_to(key_box, DOWN, buff=0.16)
        self.play(
            FadeIn(key_box), FadeIn(key_tag),
            Create(key_tl), Create(key_tr), FadeIn(key_rep),
            run_time=0.55,
        )

        rdot_key = Dot(radius=0.09, color=GOLD).move_to([0.75, -1.12, 0])
        prot_dots = VGroup(*[
            Dot(radius=0.08, color=MARK_TEAL).move_to([2.85 + dx, -1.12 + dy, 0])
            for dx, dy in ((0.18, 0.22), (0.44, 0.14), (0.28, -0.18), (0.56, -0.10))
        ])
        prot_lbl = T("glowing protein", size=24, color=MARK_TEAL).move_to([2.15, -2.95, 0])
        self.add(rdot_key)
        self.play(rdot_key.animate.move_to([3.45, -1.12, 0]), run_time=1.35, rate_func=linear)
        self.play(FadeIn(prot_dots, scale=0.5), FadeIn(prot_lbl), FadeOut(rdot_key), run_time=0.55)

        # ORANGE stop appears upstream on real track
        self.at("stop")
        dna_with_stop = make_dna_track(center=[2.15, 0.65, 0], width=4.2, has_stop=True, label_size=22)
        self.play(
            Transform(dna.track, dna_with_stop.track),
            FadeIn(dna_with_stop.stop_group, shift=DOWN * 0.22),
            run_time=0.55,
        )

        # Reading dot hits the ORANGE stop and disappears
        self.at("blocks that reading")
        rdot_real = Dot(radius=0.10, color=GOLD).move_to(dna_with_stop.start_pt)
        hit_x = dna_with_stop.stop_left_x - 0.10
        self.add(rdot_real)
        self.play(rdot_real.animate.move_to([hit_x, 0.65, 0]), run_time=1.1, rate_func=linear)
        self.play(FadeOut(rdot_real, scale=1.5), run_time=0.35)
        no_glow = T("cell stays dark", size=24, color=CELL_GRAY).move_to([-3.6, -3.12, 0])
        self.play(FadeIn(no_glow), run_time=0.45)
        self.finish()


class S04HsActivate(SpokenScene):
    def construct(self):
        # Distinct drug color (never TEAL, never PURPLE)
        DRUG_ROSE = "#F28EB5"
        chosen_idxs = (1, 5, 6, 9, 13)

        def _make_drug_window(center, width=3.6, height=0.62):
            c = np.array(center, dtype=float)
            axis = Line(c + LEFT * width / 2, c + RIGHT * width / 2, color=TEXT, stroke_width=2.6)
            arrow_tip = Arrow(c + RIGHT * (width / 2 - 0.15), c + RIGHT * (width / 2 + 0.18),
                              color=TEXT, stroke_width=2.6, buff=0, max_tip_length_to_length_ratio=0.6)
            w = width * 0.24
            x_bar = c[0] - width * 0.08
            y0 = c[1] + 0.02
            h = height * 0.68
            bar = Polygon(
                [x_bar - w * 0.75, y0, 0],
                [x_bar - w * 0.45, y0 + h, 0],
                [x_bar + w * 0.45, y0 + h, 0],
                [x_bar + w * 0.75, y0, 0],
                stroke_color=DRUG_ROSE, stroke_width=2.8, fill_color=DRUG_ROSE, fill_opacity=0.45,
            )
            lbl = T("drug window", size=22, color=DRUG_ROSE).next_to(bar, UP, buff=0.07)
            tlbl = T("time", size=22, color=CELL_GRAY).next_to(arrow_tip, RIGHT, buff=0.08)
            g = VGroup(axis, arrow_tip, bar, lbl, tlbl)
            g.bar = bar
            g.axis = axis
            return g

        badge = level_badge(1)
        frame, cells = build_early_field(width=4.5, height=3.8, center=[-3.6, -0.45, 0],
                                         cell_scale=0.80, label="tissue, schematic", label_size=22)
        # Distinguish the chosen cell type (round) from other cell types (elongated)
        for i in range(len(cells)):
            if i not in chosen_idxs:
                pos = cells[i].get_center().copy()
                elong = make_cell("elong", radius=0.19, marked=False, angle=0.35 * ((i % 3) - 1)).move_to(pos)
                cells[i].become(elong)

        target = cells[5]
        ring = Circle(radius=0.30, stroke_color=TEXT, stroke_width=3.2).move_to(target.get_center())
        # Slightly higher, tighter inset so the drug-window timeline sits cleanly BELOW it
        inset = Circle(radius=2.18, stroke_color=TEXT, stroke_width=3.0,
                       fill_color="#121620", fill_opacity=0.96).move_to([2.15, 0.45, 0])
        zoom_l1 = Line(ring.get_top(), inset.get_center() + np.array([-1.55, 1.52, 0]),
                       color=CELL_GRAY, stroke_width=2.0)
        zoom_l2 = Line(ring.get_bottom(), inset.get_center() + np.array([-1.55, -1.52, 0]),
                       color=CELL_GRAY, stroke_width=2.0)
        zoom_l1.layout_ok = True
        zoom_l2.layout_ok = True

        dna = make_dna_track(center=[2.15, 0.25, 0], width=3.8, has_stop=True, label_size=22)
        inset_title = T("inside one cell (DNA, schematic)", size=24, color=CELL_GRAY).move_to([2.15, 3.00, 0])
        self.add(badge, frame, cells, ring, inset, zoom_l1, zoom_l2, inset_title, dna)

        self.at("chosen cell type")
        # Dim, inactive PURPLE Cre markers only in round (chosen) cells
        cre_badges = VGroup(*[
            RoundedRectangle(corner_radius=0.05, width=0.22, height=0.14,
                             stroke_color=CRE_PURPLE, stroke_width=1.5, stroke_opacity=0.55,
                             fill_color=CRE_PURPLE, fill_opacity=0.18).move_to(cells[i].get_center())
            for i in chosen_idxs
        ])
        cre_note = T("round type has Cre", size=24, color=CRE_PURPLE).move_to([-3.6, -3.12, 0])
        self.play(FadeIn(cre_badges), FadeIn(cre_note), run_time=0.65)

        # Floating Cre block positioned high above reporter gene so there is generous clearance
        cre_in = make_cre_block(center=[2.22, 1.72, 0], active=False, scale=0.86, with_label=True)
        cre_in[0].set_fill(opacity=0.12).set_stroke(opacity=0.60)
        self.play(FadeIn(cre_in), run_time=0.45)

        self.at("drug switches")
        drop_dot = Circle(radius=0.14, stroke_color=TEXT, stroke_width=2.0, fill_color=DRUG_ROSE, fill_opacity=0.92)
        drop_lbl = T("drug", size=22, color=DRUG_ROSE, weight=BOLD).next_to(drop_dot, LEFT, buff=0.08)
        drop = VGroup(drop_dot, drop_lbl).move_to([1.22, 1.98, 0])
        cre_active = make_cre_block(center=[2.22, 1.72, 0], active=True, scale=0.86, with_label=True)
        cre_badges_active = VGroup(*[
            RoundedRectangle(corner_radius=0.05, width=0.22, height=0.14,
                             stroke_color=CRE_PURPLE, stroke_width=2.2, stroke_opacity=1.0,
                             fill_color=CRE_PURPLE, fill_opacity=0.90).move_to(cells[i].get_center())
            for i in chosen_idxs
        ])
        self.play(drop.animate.move_to([1.22, 1.68, 0]), run_time=0.65)
        self.play(Transform(cre_in, cre_active), Transform(cre_badges, cre_badges_active), run_time=0.50)

        self.at("cut out the stop")
        self.play(FadeIn(dna.boundaries), run_time=0.35)
        dna_joined = make_dna_track(center=[2.15, 0.25, 0], width=3.8, has_stop=False, joined=True, label_size=22)
        self.play(
            dna.stop_group.animate.shift(DOWN * 1.05).set_opacity(0.65),
            FadeOut(dna.boundaries),
            run_time=0.8,
        )
        self.play(
            FadeOut(dna.stop_group),
            Transform(dna.track, dna_joined.track),
            Transform(dna.rep_group, dna_joined.rep_group),
            run_time=0.65,
        )

        self.at("cell glows")
        rdot = Dot(radius=0.10, color=GOLD).move_to(dna_joined.start_pt)
        self.add(rdot)
        self.play(rdot.animate.move_to(dna_joined.end_pt), run_time=1.0, rate_func=linear)
        tdots = VGroup(*[
            Dot(radius=0.08, color=MARK_TEAL).move_to([2.65 + dx, -0.58 + dy, 0])
            for dx, dy in ((0.0, 0.0), (0.34, -0.18), (0.64, 0.06), (-0.28, -0.22))
        ])
        glowing_target = make_cell("round", radius=target.radius, marked=True, glow=True).move_to(target.get_center())
        self.play(FadeIn(tdots, scale=0.6), FadeOut(rdot), Transform(target, glowing_target), run_time=0.6)

        self.at("brief dose")
        # Placed cleanly BELOW the inset (inset bottom is y = -1.73)
        tbar = _make_drug_window(center=[2.15, -2.72, 0], width=3.6, height=0.64)
        self.play(FadeIn(tbar), run_time=0.6)

        # Low dose -> pull back to wide tissue; mark indices (3, 5, 11) so index 5 is TRULY isolated
        self.at("low dose")
        self.play(
            FadeOut(inset), FadeOut(zoom_l1), FadeOut(zoom_l2), FadeOut(inset_title),
            FadeOut(dna.track), FadeOut(dna.rep_group), FadeOut(cre_in), FadeOut(drop),
            FadeOut(tdots), FadeOut(ring), FadeOut(cre_badges), FadeOut(cre_note), FadeOut(tbar),
            run_time=0.55,
        )
        w_frame, w_cells = build_early_field(width=8.0, height=4.7, center=[0.4, -0.2, 0],
                                             marked_indices=(3, 5, 11), cell_scale=1.06,
                                             label="one possible sparse pattern, schematic", label_size=22)
        self.play(Transform(frame, w_frame), Transform(cells, w_cells), run_time=0.8)

        sub_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.22, width=2.55, height=2.15,
                             stroke_color=MARK_TEAL, stroke_width=3.2).move_to(cells[5].get_center()),
            num_dashes=26,
        )
        sub_lbl = T("one isolated cell", size=24, color=MARK_TEAL, weight=BOLD).next_to(sub_box, UP, buff=0.14)
        self.play(Create(sub_box), FadeIn(sub_lbl), run_time=0.65)
        self.finish()


class S05HsInherit(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        frame, cells = build_early_field(width=4.5, height=3.8, center=[-3.6, -0.45, 0],
                                         marked_indices=(5,), cell_scale=0.80,
                                         label="tissue, schematic", label_size=22)
        target = cells[5]
        ring = Circle(radius=0.30, stroke_color=MARK_TEAL, stroke_width=3.2).move_to(target.get_center())
        inset = Circle(radius=2.55, stroke_color=TEXT, stroke_width=3.0,
                       fill_color="#121620", fill_opacity=0.96).move_to([2.15, 0.05, 0])
        zoom_l1 = Line(ring.get_top(), inset.get_center() + np.array([-1.8, 1.8, 0]),
                       color=CELL_GRAY, stroke_width=2.0)
        zoom_l2 = Line(ring.get_bottom(), inset.get_center() + np.array([-1.8, -1.8, 0]),
                       color=CELL_GRAY, stroke_width=2.0)
        zoom_l1.layout_ok = True
        zoom_l2.layout_ok = True

        dna_top = make_dna_track(center=[2.15, 0.65, 0], width=3.9, has_stop=False, joined=True, label_size=22)
        drop_dot = Circle(radius=0.13, stroke_color=TEXT, stroke_width=1.8, fill_color=BLUE, fill_opacity=0.88)
        drop_lbl = T("drug", size=22, color=BLUE).next_to(drop_dot, UP, buff=0.06)
        drop = VGroup(drop_dot, drop_lbl).move_to([1.05, 1.55, 0])
        cre_in = make_cre_block(center=[2.05, 1.55, 0], active=True, scale=0.88, with_label=True)
        inset_lbl = T("changed DNA persists", size=24, color=MARK_TEAL).move_to([2.15, 2.95, 0])

        self.add(badge, frame, cells, ring, inset, zoom_l1, zoom_l2, dna_top, drop, cre_in, inset_lbl)

        self.at("drug can be gone")
        cre_dim = make_cre_block(center=[2.05, 1.55, 0], active=False, scale=0.88, with_label=True)
        self.play(FadeOut(drop), Transform(cre_in, cre_dim), run_time=0.85)
        self.play(FadeOut(cre_in), run_time=0.45)

        self.at("at each division")
        dna_copy = make_dna_track(center=[2.15, 0.65, 0], width=3.9, has_stop=False, joined=True, label_size=22)
        self.play(
            dna_top.animate.move_to([2.15, 1.25, 0]),
            dna_copy.animate.move_to([2.15, 0.12, 0]),
            run_time=0.9,
        )

        nb_lbl = T("neighbor (unchanged):", size=22, color=CELL_GRAY).move_to([2.15, -0.58, 0])
        dna_nb = make_dna_track(center=[2.15, -1.58, 0], width=3.4, has_stop=True, label_size=22, rep_text="reporter")
        self.play(FadeIn(nb_lbl), FadeIn(dna_nb), run_time=0.6)

        fpos = target.get_center().copy()
        d1_pos = fpos + np.array([-0.34, 0.24, 0])
        d2_pos = fpos + np.array([0.34, -0.22, 0])
        d2 = make_cell("round", radius=0.21, marked=True, glow=True).move_to(d2_pos)
        self.play(
            target.animate.move_to(d1_pos),
            FadeIn(d2, scale=0.6),
            FadeOut(ring),
            run_time=0.75,
        )

        self.at("glow wherever")
        glow_note = T("active reporter → TEAL glow", size=24, color=MARK_TEAL).move_to([2.15, -2.95, 0])
        self.play(FadeIn(glow_note), run_time=0.45)

        d1b = make_cell("round", radius=0.21, marked=True, glow=True).move_to(d1_pos + np.array([0.22, 0.34, 0]))
        d2b = make_cell("round", radius=0.21, marked=True, glow=True).move_to(d2_pos + np.array([-0.22, -0.34, 0]))
        self.play(
            FadeOut(inset), FadeOut(zoom_l1), FadeOut(zoom_l2), FadeOut(inset_lbl),
            FadeOut(dna_top), FadeOut(dna_copy), FadeOut(nb_lbl), FadeOut(dna_nb),
            FadeIn(d1b, scale=0.6), FadeIn(d2b, scale=0.6),
            run_time=0.95,
        )
        self.finish()


class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        frame, cells = build_early_field(width=6.0, height=4.4, center=[-2.1, -0.30, 0],
                                         marked_indices=(5,), cell_scale=1.0,
                                         label="tissue, schematic", label_size=22)
        self.add(badge, frame, cells)

        def icon_dev():
            top = Circle(radius=0.20, stroke_color=MARK_TEAL, stroke_width=2.6, fill_color=MARK_TEAL, fill_opacity=0.35).move_to([0, 0.75, 0])
            l1 = Circle(radius=0.17, stroke_color=MARK_TEAL, stroke_width=2.4, fill_color=MARK_TEAL, fill_opacity=0.35).move_to([-0.55, 0.05, 0])
            r1 = Circle(radius=0.17, stroke_color=MARK_TEAL, stroke_width=2.4, fill_color=MARK_TEAL, fill_opacity=0.35).move_to([0.55, 0.05, 0])
            l2 = Circle(radius=0.15, stroke_color=MARK_TEAL, stroke_width=2.2, fill_color=MARK_TEAL, fill_opacity=0.35).move_to([-0.82, -0.60, 0])
            l3 = Circle(radius=0.15, stroke_color=MARK_TEAL, stroke_width=2.2, fill_color=MARK_TEAL, fill_opacity=0.35).move_to([-0.26, -0.60, 0])
            lines = VGroup(
                Line(top.get_bottom(), l1.get_top(), color=TEXT, stroke_width=2.2),
                Line(top.get_bottom(), r1.get_top(), color=TEXT, stroke_width=2.2),
                Line(l1.get_bottom(), l2.get_top(), color=TEXT, stroke_width=2.2),
                Line(l1.get_bottom(), l3.get_top(), color=TEXT, stroke_width=2.2),
            )
            lbl = T("developmental biologist", size=24, color=TEXT, weight=BOLD).move_to([0, -1.15, 0])
            return VGroup(lines, top, l1, r1, l2, l3, lbl).move_to([3.65, -0.15, 0])

        def icon_cancer():
            offsets = [(0, 0), (0.34, 0.14), (-0.30, 0.22), (0.16, -0.28), (-0.24, -0.22),
                       (0.56, -0.12), (-0.52, -0.02), (0.04, 0.42)]
            blobs = VGroup(*[
                Circle(radius=0.19 if i % 2 == 0 else 0.16, stroke_color=MARK_TEAL,
                       stroke_width=2.2, fill_color=MARK_TEAL, fill_opacity=0.45).move_to([dx, dy, 0])
                for i, (dx, dy) in enumerate(offsets)
            ])
            lbl = T("cancer researcher", size=24, color=TEXT, weight=BOLD).move_to([0, -1.05, 0])
            return VGroup(blobs, lbl).move_to([3.65, -0.15, 0])

        def icon_stem():
            pocket = Arc(radius=0.55, start_angle=PI, angle=PI, color=CELL_GRAY, stroke_width=3.2).move_to([0, -0.35, 0])
            ribbon = VGroup(*[
                RoundedRectangle(corner_radius=0.10, width=0.58, height=0.28,
                                 stroke_color=MARK_TEAL, stroke_width=2.2,
                                 fill_color=MARK_TEAL, fill_opacity=0.48).move_to([0.08 * np.sin(i * 0.9), -0.45 + i * 0.34, 0])
                for i in range(5)
            ])
            lbl = T("stem cell biologist", size=24, color=TEXT, weight=BOLD).move_to([0, -1.15, 0])
            return VGroup(pocket, ribbon, lbl).move_to([3.65, -0.15, 0])

        self.at("developmental biologists")
        d_ic = icon_dev()
        self.play(FadeIn(d_ic, scale=0.88), run_time=0.55)

        self.at("cancer researchers")
        c_ic = icon_cancer()
        self.play(FadeOut(d_ic, scale=0.85), run_time=0.28)
        self.play(FadeIn(c_ic, scale=0.88), run_time=0.45)

        self.at("stem cell biologists")
        s_ic = icon_stem()
        self.play(FadeOut(c_ic, scale=0.85), run_time=0.28)
        self.play(FadeIn(s_ic, scale=0.88), run_time=0.45)

        self.wait(0.8)
        self.play(FadeOut(s_ic, scale=0.85), run_time=0.45)
        self.finish()


class S07ColRead(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        frame, cells = build_early_field(width=4.6, height=3.8, center=[-3.45, -0.45, 0],
                                         marked_indices=(SOLE_EARLY_IDX,), cell_scale=0.82,
                                         label="tissue, schematic", label_size=22)
        early_head = T("Early", size=30, color=TEXT, weight=BOLD).move_to([-3.45, 1.78, 0])
        self.add(badge, frame, cells, early_head)

        self.at("soon after marking")
        badge_hop(self, badge, 2)

        self.at("which cells glow")
        target = cells[SOLE_EARLY_IDX]
        ring = Circle(radius=0.30, stroke_color=MARK_TEAL, stroke_width=3.2).move_to(target.get_center())
        inset = Circle(radius=1.85, stroke_color=MARK_TEAL, stroke_width=3.2,
                       fill_color=MARK_TEAL, fill_opacity=0.20).move_to([2.15, 0.25, 0])
        zl1 = Line(ring.get_top(), inset.get_top() + LEFT * 0.6, color=MARK_TEAL, stroke_width=2.0)
        zl2 = Line(ring.get_bottom(), inset.get_bottom() + LEFT * 0.6, color=MARK_TEAL, stroke_width=2.0)
        zl1.layout_ok = True
        zl2.layout_ok = True
        mark_lbl = T("TEAL = inherited mark", size=24, color=MARK_TEAL).move_to([2.15, 2.45, 0])
        self.play(Create(ring), FadeIn(inset), Create(zl1), Create(zl2), FadeIn(mark_lbl), run_time=0.65)

        self.at("test which proteins")
        gold_sym = cell_test_symbol("round", center=[2.15, 0.25, 0], scale=2.6)
        type_lbl = T("GOLD = protein test (round type)", size=24, color=TEST_GOLD).move_to([2.15, -2.05, 0])
        self.play(FadeIn(gold_sym, scale=0.6), FadeIn(type_lbl), run_time=0.65)

        self.at("later")
        later_inset = Circle(radius=1.15, stroke_color=MARK_TEAL, stroke_width=3.0,
                             fill_color=MARK_TEAL, fill_opacity=0.22).move_to([2.35, 0.35, 0])
        later_gold = cell_test_symbol("round", center=[2.35, 0.35, 0], scale=1.6)
        later_head = T("Later (sample cell)", size=28, color=TEXT, weight=BOLD).move_to([2.35, 1.92, 0])
        self.play(
            FadeOut(ring), FadeOut(zl1), FadeOut(zl2), FadeOut(mark_lbl), FadeOut(type_lbl),
            Transform(inset, later_inset),
            Transform(gold_sym, later_gold),
            FadeIn(later_head),
            run_time=0.75,
        )

        self.at("a clone")
        # Fade out the Later sample cell completely BEFORE bringing in the clone schematic (no double-exposure)
        self.play(FadeOut(inset), FadeOut(gold_sym), FadeOut(later_head), run_time=0.28)
        # All neutral round cells so the clone schematic does not hint at both types before s08_col_predict
        placeholder = VGroup(*[
            make_cell("round", radius=0.22, marked=True).move_to([2.35 + dx, 0.25 + dy, 0])
            for dx, dy in ((-0.55, 0.32), (0.48, 0.36), (-0.42, -0.36), (0.52, -0.30))
        ])
        clone_ring = DashedVMobject(
            Ellipse(width=2.6, height=1.85, stroke_color=MARK_TEAL, stroke_width=3.0).move_to([2.35, 0.25, 0]),
            num_dashes=26,
        )
        clone_lbl = T("clone (schematic)", size=26, color=MARK_TEAL, weight=BOLD).next_to(clone_ring, DOWN, buff=0.22)
        self.play(
            FadeIn(placeholder, scale=0.75),
            Create(clone_ring), FadeIn(clone_lbl),
            run_time=0.65,
        )
        self.finish()


def _predict_pair_backdrop():
    """Shared Early + Later snapshots for s08_col_predict, s09_pause, and s10_col_answer."""
    e_frame, e_cells = build_early_field(width=4.8, height=3.8, center=[-3.15, 0.02, 0],
                                         marked_indices=(SOLE_EARLY_IDX,), cell_scale=0.86,
                                         label="tissue, schematic", label_size=22)
    e_head = T("Early", size=30, color=TEXT, weight=BOLD).move_to([-3.15, 2.25, 0])
    l_frame, l_cells, l_tests = build_later_field(width=4.8, height=3.8, center=[3.15, 0.02, 0],
                                                  marked_indices=LATER_MARKED_IDXS,
                                                  test_indices=LATER_MARKED_IDXS,
                                                  cell_scale=0.86, label="tissue, schematic", label_size=22)
    l_head = T("Later", size=30, color=TEXT, weight=BOLD).move_to([3.15, 2.25, 0])
    return e_frame, e_cells, e_head, l_frame, l_cells, l_tests, l_head


def _gold_legend():
    key_r = VGroup(cell_test_symbol("round", scale=0.9), T("round type", size=22, color=TEST_GOLD)).arrange(RIGHT, buff=0.10)
    key_e = VGroup(cell_test_symbol("elong", scale=0.9), T("elongated type", size=22, color=TEST_GOLD)).arrange(RIGHT, buff=0.10)
    return VGroup(key_r, key_e).arrange(RIGHT, buff=0.45).move_to([2.45, -2.95, 0])


class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        e_frame, e_cells, e_head, l_frame, l_cells, l_tests, l_head = _predict_pair_backdrop()
        # Keep GOLD protein-test symbols strictly ON TOP of the TEAL cells throughout every animation
        l_tests.set_z_index(10)
        for m in l_tests:
            m.set_z_index(10)
        l_cells.set_z_index(2)
        for m in l_cells:
            m.set_z_index(2)
        self.add(badge, e_frame, e_cells, e_head, l_frame, l_cells, l_tests, l_head)
        self.bring_to_front(l_tests)

        self.at("only one cell glowed")
        sole = e_cells[SOLE_EARLY_IDX]
        self.play(sole.animate.scale(1.42), rate_func=there_and_back, run_time=0.95)
        self.play(sole.animate.scale(1.28), rate_func=there_and_back, run_time=0.85)

        self.at("protein tests identify")
        later_marked = VGroup(*[l_cells[i] for i in LATER_MARKED_IDXS])
        key_row = _gold_legend()
        self.play(FadeIn(key_row), run_time=0.45)
        self.play(later_marked.animate.scale(1.16), l_tests.animate.scale(1.32),
                  rate_func=there_and_back, run_time=0.95)
        self.bring_to_front(l_tests)
        self.play(later_marked.animate.scale(1.14), l_tests.animate.scale(1.28),
                  rate_func=there_and_back, run_time=0.85)
        self.bring_to_front(l_tests)

        self.at("did the starting cell")
        q = question_card("One cell, both types?", y=-2.95, size=32, color=GOLD, left=-5.8, max_w=6.2)
        self.play(FadeIn(q.question, shift=UP * 0.1), run_time=0.65)
        self.finish()


class S09Pause(PredictPause):
    QUESTION = "One cell, both types?"
    CARD = {"left": -5.8, "y": -2.95, "size": 32, "max_w": 6.2}
    RING_AT = (6.0, -2.95, 0)
    SECONDS = 4.5

    def backdrop(self):
        e_frame, e_cells, e_head, l_frame, l_cells, l_tests, l_head = _predict_pair_backdrop()
        key_row = _gold_legend()
        return VGroup(e_frame, e_cells, e_head, l_frame, l_cells, l_tests, l_head, key_row)


class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        e_frame, e_cells, e_head, l_frame, l_cells, l_tests, l_head = _predict_pair_backdrop()
        l_tests.set_z_index(10)
        for m in l_tests:
            m.set_z_index(10)
        self.add(badge, e_frame, e_cells, e_head, l_frame, l_cells, l_tests, l_head)

        sole = e_cells[SOLE_EARLY_IDX]
        later_unmarked = VGroup(*[l_cells[i] for i in range(len(l_cells)) if i not in LATER_MARKED_IDXS])

        self.at("only that cell")
        cond = boxed_label("only that cell marked", MARK_TEAL, size=24, pad=0.12, fill_opacity=0.20)
        cond.move_to([-3.15, -3.02, 0])
        e_ring = Circle(radius=0.38, stroke_color=MARK_TEAL, stroke_width=3.6).move_to(sole.get_center())
        self.play(Create(e_ring), FadeIn(cond), run_time=0.6)

        self.at("both types inherited")
        # Highlight only the 5 marked Later cells individually (no box enclosing/slicing unmarked gray cells)
        l_rings = VGroup(*[
            Circle(radius=0.29, stroke_color=MARK_TEAL, stroke_width=2.8).move_to(l_cells[i].get_center())
            if l_cells[i].kind == "round"
            else RoundedRectangle(corner_radius=0.22, width=0.66, height=0.36,
                                  stroke_color=MARK_TEAL, stroke_width=2.8)
            .rotate(LATER_SPECS[i][3]).move_to(l_cells[i].get_center())
            for i in LATER_MARKED_IDXS
        ])
        l_rings.set_z_index(4)
        # Clean vertical bracket on the LEFT outside edge of the Later panel
        bx = l_frame.outer.get_left()[0] - 0.14
        bracket = VMobject(color=MARK_TEAL, stroke_width=3.2).set_points_as_corners([
            [bx + 0.14, 1.15, 0],
            [bx,        1.15, 0],
            [bx,       -1.15, 0],
            [bx + 0.14, -1.15, 0],
        ])
        inf_line = DashedLine(e_ring.get_right(), [bx, 0.02, 0],
                              color=MARK_TEAL, stroke_width=3.6, dash_length=0.16)
        inf_lbl = T("inferred\nancestry", size=22, color=MARK_TEAL, line_spacing=0.85).move_to([-0.08, 0.72, 0])
        self.play(
            later_unmarked.animate.set_opacity(0.35),
            Create(l_rings),
            Create(bracket),
            Create(inf_line),
            FadeIn(inf_lbl),
            run_time=0.85,
        )
        self.bring_to_front(l_tests)

        self.at("a fate map")
        fm_lbl = T("fate map", size=30, color=GOLD, weight=BOLD).move_to([2.35, -3.02, 0])
        self.play(FadeIn(fm_lbl), run_time=0.55)

        self.at("not what made them")
        cause_arr = Arrow([3.85, -3.02, 0], [4.75, -3.02, 0], color=FAIL_RED, stroke_width=3.4, buff=0.05)
        cross1 = Line(cause_arr.get_center() + np.array([-0.16, -0.16, 0]),
                      cause_arr.get_center() + np.array([0.16, 0.16, 0]), color=FAIL_RED, stroke_width=3.8)
        cross2 = Line(cause_arr.get_center() + np.array([-0.16, 0.16, 0]),
                      cause_arr.get_center() + np.array([0.16, -0.16, 0]), color=FAIL_RED, stroke_width=3.8)
        cause_lbl = T("cause", size=22, color=FAIL_RED).next_to(cause_arr, RIGHT, buff=0.12)
        self.play(GrowArrow(cause_arr), Create(cross1), Create(cross2), FadeIn(cause_lbl), run_time=0.65)
        self.finish()


class S11GradFounders(SpokenScene):
    def construct(self):
        DRUG_ROSE = "#F28EB5"

        def _make_drug_window(center, width=4.6, height=0.66):
            c = np.array(center, dtype=float)
            axis = Line(c + LEFT * width / 2, c + RIGHT * width / 2, color=TEXT, stroke_width=2.6)
            arrow_tip = Arrow(c + RIGHT * (width / 2 - 0.15), c + RIGHT * (width / 2 + 0.18),
                              color=TEXT, stroke_width=2.6, buff=0, max_tip_length_to_length_ratio=0.6)
            w = width * 0.24
            x_bar = c[0] - width * 0.08
            y0 = c[1] + 0.02
            h = height * 0.68
            bar = Polygon(
                [x_bar - w * 0.75, y0, 0],
                [x_bar - w * 0.45, y0 + h, 0],
                [x_bar + w * 0.45, y0 + h, 0],
                [x_bar + w * 0.75, y0, 0],
                stroke_color=DRUG_ROSE, stroke_width=2.8, fill_color=DRUG_ROSE, fill_opacity=0.45,
            )
            lbl = T("drug window", size=22, color=DRUG_ROSE).next_to(bar, UP, buff=0.07)
            tlbl = T("time", size=22, color=CELL_GRAY).next_to(arrow_tip, RIGHT, buff=0.08)
            g = VGroup(axis, arrow_tip, bar, lbl, tlbl)
            g.bar = bar
            g.axis = axis
            return g

        badge = level_badge(2)
        # Show the tissue field & question heading immediately at t=0 so the opening is never blank
        frame1, cells1 = build_early_field(width=5.4, height=3.5, center=[-2.2, 0.15, 0],
                                           marked_indices=(5,), cell_scale=0.90,
                                           label="tissue, schematic", label_size=22)
        intro_title = T("What could fool you?", size=30, color=GOLD, weight=BOLD).move_to([0.3, 2.55, 0])
        self.add(badge, frame1, cells1, intro_title)

        self.at("what could fool")
        badge_hop(self, badge, 3)

        # ---- Comparison 1: Timing check
        tbar = _make_drug_window(center=[0.3, -2.98, 0], width=4.6, height=0.66)
        # Small PURPLE Cre dot (NOT a wide horizontal band) + legend key clearly naming it
        cre_dot = Dot(radius=0.09, color=CRE_PURPLE).move_to(cells1[5].get_center() + np.array([0.13, 0.13, 0]))
        cre_key = VGroup(Dot(radius=0.09, color=CRE_PURPLE),
                         T("Cre active", size=22, color=CRE_PURPLE)).arrange(RIGHT, buff=0.10)
        cre_key.move_to([-3.65, -2.18, 0])

        # Connected right-side readout panel linking the marked cell to reporter + type test
        panel = RoundedRectangle(corner_radius=0.16, width=4.1, height=2.55,
                                 stroke_color=CELL_GRAY, stroke_width=2.0,
                                 fill_color="#171C26", fill_opacity=0.90).move_to([3.45, 0.20, 0])
        link_line = DashedLine(frame1.outer.get_right() + UP * 0.10, panel.get_left() + UP * 0.10,
                               color=MARK_TEAL, stroke_width=2.6, dash_length=0.14)
        dna_mini = make_dna_track(center=[3.45, 0.72, 0], width=3.3, has_stop=False, joined=True,
                                  label_size=22, rep_text="reporter")
        gold_check_lbl = VGroup(cell_test_symbol("round", scale=0.95),
                                T("type test", size=22, color=TEST_GOLD)).arrange(RIGHT, buff=0.12).move_to([3.45, -0.35, 0])
        comp1_title = T("1. Timing check", size=28, color=TEXT, weight=BOLD).move_to([0.3, 2.55, 0])

        self.at("only cells making")
        self.play(
            swap(intro_title, comp1_title, run_time=0.35),
            FadeIn(cre_dot), FadeIn(cre_key),
            FadeIn(tbar),
            Create(link_line), FadeIn(panel), FadeIn(dna_mini), FadeIn(gold_check_lbl),
            run_time=0.75,
        )
        # Reading dot sweeps through the joined reporter track to connect it visually
        rdot = Dot(radius=0.08, color=GOLD).move_to(dna_mini.start_pt)
        self.add(rdot)
        self.play(rdot.animate.move_to(dna_mini.end_pt), run_time=0.9, rate_func=linear)
        self.play(FadeOut(rdot), run_time=0.2)

        self.at("check which cells")
        extra_cell = cells1[9]
        extra_teal = make_cell("round", radius=extra_cell.radius, marked=True, glow=True).move_to(extra_cell.get_center())
        # Show the purple Cre mark on the late extra cell too, so it agrees with "Only cells making Cre..."
        extra_cre = Dot(radius=0.09, color=CRE_PURPLE).move_to(extra_cell.get_center() + np.array([0.13, 0.13, 0]))
        fail_ring = Circle(radius=0.38, stroke_color=FAIL_RED, stroke_width=4.0).move_to(extra_cell.get_center())
        fail_lbl = T("late extra cell", size=24, color=FAIL_RED, weight=BOLD).move_to([3.45, -1.62, 0])
        self.play(
            Transform(extra_cell, extra_teal),
            FadeIn(extra_cre, scale=0.6),
            Create(fail_ring),
            FadeIn(fail_lbl),
            run_time=0.7,
        )

        self.at("two nearby marked")
        self.play(
            FadeOut(comp1_title), FadeOut(frame1), FadeOut(cells1),
            FadeOut(cre_dot), FadeOut(cre_key), FadeOut(extra_cre),
            FadeOut(tbar), FadeOut(link_line), FadeOut(panel),
            FadeOut(dna_mini), FadeOut(gold_check_lbl), FadeOut(fail_ring), FadeOut(fail_lbl),
            run_time=0.45,
        )

        # ---- Comparison 2: Two nearby founders mix -> spacing check
        comp2_title = T("2. Nearby founders can mix", size=28, color=TEXT, weight=BOLD).move_to([0.3, 2.55, 0])
        f2, c2 = build_early_field(width=6.0, height=3.8, center=[0.3, -0.05, 0],
                                   marked_indices=(5, 6), cell_scale=0.96,
                                   label="tissue, schematic", label_size=22)
        patch_ring = DashedVMobject(
            Ellipse(width=2.6, height=1.55, stroke_color=FAIL_RED, stroke_width=3.6).move_to(
                (c2[5].get_center() + c2[6].get_center()) / 2
            ), num_dashes=24
        )
        ambig_lbl = T("ambiguous origin", size=26, color=FAIL_RED, weight=BOLD).move_to([0.3, -2.85, 0])
        self.play(FadeIn(comp2_title), FadeIn(f2), FadeIn(c2), run_time=0.55)
        self.play(
            c2[5].animate.shift(RIGHT * 0.25),
            c2[6].animate.shift(LEFT * 0.25),
            Create(patch_ring), FadeIn(ambig_lbl),
            run_time=0.8,
        )

        self.at("check early")
        f2_sp, c2_sp = build_early_field(width=6.0, height=3.8, center=[0.3, -0.05, 0],
                                         marked_indices=(0, 11), cell_scale=0.96,
                                         label="tissue, schematic", label_size=22)
        sp_chk = make_check_icon(passed=True, center=[4.45, 0.25, 0], scale=1.1)
        sp_lbl = T("spacing check", size=24, color=PASS_GREEN, weight=BOLD).move_to([4.65, -0.45, 0])
        sp_sub = T("lower risk, not proof", size=24, color=PASS_GREEN).move_to([0.3, -2.85, 0])
        self.play(
            FadeOut(patch_ring),
            swap(ambig_lbl, sp_sub, run_time=0.45),
            Transform(f2, f2_sp), Transform(c2, c2_sp),
            FadeIn(sp_chk), FadeIn(sp_lbl),
            run_time=0.75,
        )

        self.at("distinct DNA marks")
        self.play(
            FadeOut(comp2_title), FadeOut(f2), FadeOut(c2),
            FadeOut(sp_chk), FadeOut(sp_lbl), FadeOut(sp_sub),
            run_time=0.45,
        )

        # ---- Comparison 3: Distinct DNA marks (vertical vs diagonal stripes)
        comp3_title = T("3. Distinct DNA marks", size=28, color=TEXT, weight=BOLD).move_to([0.3, 2.55, 0])
        f3, c3 = build_early_field(width=6.0, height=3.8, center=[0.3, -0.05, 0],
                                   marked_indices=(5, 6), cell_scale=0.96,
                                   label="tissue, schematic", label_size=22)
        tag_a1 = make_striped_tag("vertical", center=c3[5].get_center())
        tag_b1 = make_striped_tag("diagonal", center=c3[6].get_center())
        self.play(FadeIn(comp3_title), FadeIn(f3), FadeIn(c3), FadeIn(tag_a1), FadeIn(tag_b1), run_time=0.65)

        self.at("separate families")
        a2_pos = c3[5].get_center() + np.array([0.85, 0.52, 0])
        b2_pos = c3[6].get_center() + np.array([-0.82, -0.45, 0])
        a2 = make_cell("round", radius=0.25, marked=True, glow=True).move_to(a2_pos)
        b2 = make_cell("round", radius=0.25, marked=True, glow=True).move_to(b2_pos)
        tag_a2 = make_striped_tag("vertical", center=a2_pos)
        tag_b2 = make_striped_tag("diagonal", center=b2_pos)
        end_lbl = T("distinct DNA marks separate families", size=26, color=TEXT).move_to([0.3, -2.85, 0])
        self.play(
            FadeIn(a2, scale=0.6), FadeIn(b2, scale=0.6),
            FadeIn(tag_a2, scale=0.6), FadeIn(tag_b2, scale=0.6),
            FadeIn(end_lbl),
            run_time=0.85,
        )
        self.finish()


class S12GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        # Panel 1: No-drug control
        p1_head = T("No-drug control", size=28, color=TEXT, weight=BOLD).move_to([-2.4, 1.65, 0])
        p1_frame, p1_cells = build_early_field(width=4.6, height=3.2, center=[-2.4, -0.20, 0],
                                               cell_scale=0.80, label="schematic", label_size=22)
        p1_check = make_check_icon(passed=True, center=[-0.2, -0.20, 0], scale=0.95)
        p1_lbl = T("no drug: stays dark", size=24, color=PASS_GREEN).move_to([-2.4, -2.65, 0])

        # Panel 2: Visibility check
        p2_head = T("Visibility check", size=28, color=TEXT, weight=BOLD).move_to([3.3, 1.92, 0])
        p2_frame, p2_cells, _ = build_later_field(width=4.6, height=3.0, center=[3.3, 0.08, 0],
                                                  marked_indices=(6, 7, 8, 12), cell_scale=0.76,
                                                  label="schematic", label_size=22)

        self.at("without the drug")
        self.play(FadeIn(p1_head), FadeIn(p1_frame), FadeIn(p1_cells), run_time=0.65)
        self.play(FadeIn(p1_check), FadeIn(p1_lbl), run_time=0.55)

        self.at("glowing cells their")
        stray = p1_cells[6]
        stray_teal = make_cell("round", radius=stray.radius, marked=True, glow=True).move_to(stray.get_center())
        stray_ring = Circle(radius=0.35, stroke_color=FAIL_RED, stroke_width=3.8).move_to(stray.get_center())
        leak_lbl = T("marking leaked", size=24, color=FAIL_RED, weight=BOLD).move_to([-2.4, -2.65, 0])
        self.play(
            Transform(stray, stray_teal),
            Create(stray_ring),
            FadeOut(p1_check),
            swap(p1_lbl, leak_lbl, run_time=0.55),
            run_time=0.65,
        )

        self.at("cells known to carry")
        p1_all = VGroup(p1_head, p1_frame, p1_cells, stray_ring, leak_lbl)
        dna_ver = make_dna_track(center=[3.3, -2.68, 0], width=3.6, has_stop=False, joined=True,
                                 label_size=22, rep_text="reporter")
        p2_check = make_check_icon(passed=True, center=[5.90, 0.08, 0], scale=0.95)
        self.play(
            p1_all.animate.set_opacity(0.26),
            FadeIn(p2_head), FadeIn(p2_frame), FadeIn(p2_cells),
            FadeIn(dna_ver), FadeIn(p2_check),
            run_time=0.75,
        )

        self.at("dark ones")
        missed = p2_cells[13]
        missed_ring = RoundedRectangle(corner_radius=0.22, width=0.85, height=0.45,
                                       stroke_color=FAIL_RED, stroke_width=3.8).rotate(0.15).move_to(missed.get_center())
        miss_lbl = T("missed descendant", size=24, color=FAIL_RED, weight=BOLD).move_to([3.3, -3.32, 0])
        self.play(FadeOut(p2_check), Create(missed_ring), FadeIn(miss_lbl), run_time=0.65)
        self.finish()


class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        frame, cells = build_early_field(width=5.8, height=4.3, center=[-2.1, -0.30, 0],
                                         marked_indices=(5,), cell_scale=0.98,
                                         label="tissue, schematic", label_size=22)
        self.add(badge, frame, cells)

        def icon_nc():
            shapes = VGroup(
                make_cell("round", radius=0.22, marked=True).move_to([-0.35, 0.25, 0]),
                make_cell("elong", radius=0.20, marked=True, angle=0.45).move_to([0.32, 0.35, 0]),
                make_cell("elong", radius=0.20, marked=False, angle=-0.35).move_to([-0.15, -0.28, 0]),
                make_cell("round", radius=0.20, marked=True).move_to([0.42, -0.22, 0]),
            )
            lbl = T("neural crest", size=26, color=TEXT, weight=BOLD).move_to([0, -0.92, 0])
            return VGroup(shapes, lbl).move_to([3.65, -0.15, 0])

        def icon_microglia():
            c = np.array([0.0, 0.15, 0.0])
            core = Circle(radius=0.18, stroke_color=MARK_TEAL, stroke_width=2.6, fill_color=MARK_TEAL, fill_opacity=0.45).move_to(c)
            branches = VGroup()
            for ang in (0.3, 1.35, 2.35, 3.35, 4.45, 5.45):
                p1 = c + 0.55 * np.array([np.cos(ang), np.sin(ang), 0])
                p2a = p1 + 0.30 * np.array([np.cos(ang + 0.4), np.sin(ang + 0.4), 0])
                p2b = p1 + 0.30 * np.array([np.cos(ang - 0.4), np.sin(ang - 0.4), 0])
                branches.add(Line(c, p1, color=MARK_TEAL, stroke_width=2.6),
                             Line(p1, p2a, color=MARK_TEAL, stroke_width=2.0),
                             Line(p1, p2b, color=MARK_TEAL, stroke_width=2.0))
            lbl = T("microglia", size=26, color=TEXT, weight=BOLD).move_to([0, -1.05, 0])
            return VGroup(branches, core, lbl).move_to([3.65, -0.15, 0])

        def icon_stem():
            c = np.array([0.0, 0.18, 0.0])
            outer = Circle(radius=0.95, stroke_color=CELL_GRAY, stroke_width=3.2, fill_color="#1B212E", fill_opacity=0.9).move_to(c)
            cambium = Circle(radius=0.58, stroke_color=GOLD, stroke_width=2.6, fill_opacity=0).move_to(c)
            sector = AnnularSector(inner_radius=0.30, outer_radius=0.93, angle=0.48, start_angle=0.42,
                                   arc_center=c, stroke_color=MARK_TEAL, stroke_width=2.2,
                                   fill_color=MARK_TEAL, fill_opacity=0.62)
            lbl = T("plant stem", size=26, color=TEXT, weight=BOLD).move_to([0, -1.15, 0])
            return VGroup(outer, cambium, sector, lbl).move_to([3.65, -0.15, 0])

        self.at("neural crest")
        nc = icon_nc()
        self.play(FadeIn(nc, scale=0.88), run_time=0.55)

        self.at("microglia")
        mg = icon_microglia()
        self.play(FadeOut(nc, scale=0.85), run_time=0.25)
        self.play(FadeIn(mg, scale=0.88), run_time=0.45)

        self.at("plant stems")
        ps = icon_stem()
        self.play(FadeOut(mg, scale=0.85), run_time=0.25)
        self.play(FadeIn(ps, scale=0.88), run_time=0.45)
        self.wait(0.8)
        self.finish()


class S14Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        e_frame, e_cells = build_early_field(width=2.85, height=2.55, center=[2.05, -0.15, 0],
                                             marked_indices=(SOLE_EARLY_IDX,), cell_scale=0.56,
                                             label="", label_size=22)
        l_frame, l_cells, _ = build_later_field(width=2.85, height=2.55, center=[5.10, -0.15, 0],
                                                marked_indices=LATER_MARKED_IDXS, test_indices=(),
                                                cell_scale=0.56, label="schematic", label_size=22)
        sole = e_cells[SOLE_EARLY_IDX]
        later_marked = VGroup(*[l_cells[i] for i in LATER_MARKED_IDXS])
        inf_line = DashedLine(sole.get_right(), later_marked.get_left(),
                              color=MARK_TEAL, stroke_width=3.2, dash_length=0.14)
        self.add(badge, e_frame, e_cells, l_frame, l_cells, inf_line)

        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.75,
            y_bottom=-2.20,
            spacing=1.24,
            text_w=5.15,
            hex_h=0.70,
            level_size=22,
            title_size=22,
            note_size=22,
        )

        # Cue 0: "lineage" -> replace corner badge with full HopLadder & fill rung 0
        self.at("lineage")
        r0 = lad.fill(0, "Pass down a mark")
        self.play(FadeOut(badge, run_time=0.2), FadeIn(lad, run_time=0.35))
        self.play(FadeIn(r0, shift=RIGHT * 0.1), run_time=0.30)

        # Cue 1: "follows" -> fill rung 1
        self.at("follows")
        r1 = lad.fill(1, "Change DNA to mark cells")
        self.play(FadeIn(r1, shift=RIGHT * 0.1), run_time=0.32)

        # Cue 2: "family" -> fill rung 2
        self.at("family")
        r2 = lad.fill(2, "Read what marked cells become")
        self.play(FadeIn(r2, shift=RIGHT * 0.1), run_time=0.32)

        # Cue 3: "cells" -> fill rung 3
        self.at("cells")
        r3 = lad.fill(3, "Check which cells were marked")
        self.play(FadeIn(r3, shift=RIGHT * 0.1), run_time=0.32)

        # Pulse TEAL marks on "mark"
        self.at("mark")
        self.play(
            sole.animate.scale(1.30),
            later_marked.animate.scale(1.18),
            rate_func=there_and_back,
            run_time=0.80,
        )
        self.finish()


class S15End(EndCard):
    LINE = "Lineage tracing follows a family of cells by a mark each one inherits."
