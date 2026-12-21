"""Thymidine Analog Birthdating — ladder film (15 scenes, ~189 s).

COLOUR MAP (one colour per concept, kept across every scene):
- SLATE  (#8294A8): untagged cells, untagged nuclei, old DNA strands, thymidine, untagged brickwork
- AMBER  (#F59E0B): thymidine analog (BrdU / EdU), gold bricks, tagged DNA strands, fluorescent tag glow
- TEAL   (#3FB8C0): S phase (active DNA copying)
- CORAL  (#E85D4A): warnings / false signals / failed controls (background, failure, repair, wrong cell)
- BLUE_ID(#5B9BFF): second cell-identity marker (cell body / neuron marker; distinct from TEAL)
- GOLD   (#D4A843): ladder badge highlight & current level name, question banner (UI accent only)
- CHECK  (#4CD97B): valid / expected control checkmarks and same-cell match
- TEXT   (#F2F4F8): primary labels, neutral outlines ("division evidence")

WORLD CARRIED FROM SCENE TO SCENE:
One schematic cross-section of a generic growing tissue slice (no organ, animal, or person):
a dividing basal layer along the bottom (row 0) and three stacked layers of cells above (rows 1-3),
built deterministically with np.random.default_rng(42). Nuclei are centred ovals/circles whose fill
opacity tracks remaining analog signal directly from a ValueTracker.

SCENE-BY-SCENE CHANGE LOG (what moves and what it is computed from):
- s00_g7_hook: Tissue slice cells drift/grow slowly upward (deterministic basal push); faint dotted
  tag outline sweeps across two cells and vanishes empty; '?' chip slides in beside upper cells.
- s01_title: Standard TitleCard ('Thymidine Analog Birthdating', 'Methods Library').
- s02_g7_analogy: Tissue shifts left while a schematic brick wall builds course by course (courses
  0-1 SLATE, 2-3 AMBER while crate opens, 4-5 SLATE); cross-fades back to zoomed base cell whose
  SLATE DNA strands unzip and double as AMBER blocks lock into the new strands of two copying cells.
- s03_hs_analog: Hex hops Grade 7 -> High school. Zoomed pair of cells: left S-phase cell unzips
  its SLATE double strand, slots thymidine tiles into the new strands, then snaps AMBER analog
  tiles in thymidine's place; right quiet cell stays SLATE.
- s04_hs_pulse_chase: Tissue slice + Pulse/Chase/Sample timeline with moving marker. Free AMBER
  dots flow across during Pulse (only two S-phase base cells absorb unlit AMBER); free dots clear
  during Chase as one tagged cell divides and a daughter moves upward; BrdU antibody inset binds
  and EdU chemical-tag inset clicks on, then tagged nuclei light up AMBER.
- s05_hs_uses: Tissue shrinks left; three schematic objects pop in one per clause: layered tissue
  with turning clock dial, culture dish with a few AMBER nuclei, renewing strip with AMBER basal
  cells pushing upward.
- s06_col_readout: Hex hops High school -> College. Two base parents divide into equal-tagged
  daughters (meters driven to 1.0); left daughter moves up and holds 1.0; right daughter opens a
  DNA unzip inset (half-AMBER duplexes pairing with SLATE), closes, divides into two cells whose
  glow opacity and meters animate together from 1.0 to 0.5.
- s07_col_predict: Same tissue slice spotlights Cell A (glow & meter = 1.0) and Cell B (glow &
  meter = 0.25), with 'equal starting tags' and the predict question banner.
- s08_pause: PredictPause holding the exact s07 frame with a 4.5 s countdown ring.
- s09_col_answer: Cell A highlights ('last S phase ≈ pulse'); focus shifts to Cell B with one
  computed bar (height = 1 / 2^n driven by ValueTracker n: 0 -> 1 -> 2), synced to 1 -> 1/2 -> 1/4,
  equation '1/2 × 1/2 = 1/4', and '≈ 2 more divisions'.
- s10_grad_controls: Hex hops College -> Graduate. TwoPanel controls: left 'no-analog control'
  stays SLATE (check), then hypothetical faint AMBER speckles appear with CORAL warning; right
  'growing-tissue control' glows AMBER (check), then dims to SLATE with CORAL failure frame.
- s11_grad_limits: Tissue slice + sequential insets: DNA repair patch (CORAL ring), dying cell
  failing mid-copy (CORAL ring), neutral WHITE 'division evidence' completed division, two nuclei
  with unequal meters ('uneven start'), adjacent AMBER+BLUE cells ('neighbors don't count' cross),
  and single cell with AMBER nucleus + BLUE body ('same cell' check).
- s12_grad_enabled: Tissue shifts left; three schematic objects appear one per clause: inside-out
  early/late pulse strips, curved progenitor arc with AMBER+BLUE new cell, and branching clone
  comparing equal pulse dots vs shifted daughter fates.
- s13_close: Corner level badge expands smoothly into the full HopLadder at left (here=3) while
  the carried tissue slice with glowing tagged nuclei sits at right; all four rung titles reveal
  on their spoken cues.
- s14_end: Standard EndCard with exact endLine.
"""
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Colour map
SLATE = "#8294A8"
AMBER = "#F59E0B"
TEAL = "#3FB8C0"
CORAL = "#E85D4A"
BLUE_ID = "#5B9BFF"
GOLD = "#D4A843"
CHECK = "#4CD97B"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Timed tags mark copied DNA",
    "Analogs enter DNA during copying",
    "Extra divisions roughly halve label",
    "Check division and cell identity",
]


# ------------------------------------------------------------------ Shared helpers
def level_badge(level_index=0):
    """Mini HopLadder in the top-left corner (inside x -6.3..-3.6, y 1.7..3.5).
    Four rungs, simplest at bottom; current rung in GOLD; Hex standing on it.
    Level name sits to the right in GOLD, bold, size 32.
    """
    x = -5.95
    y_bot = 1.95
    spacing = 0.42
    half = 0.22
    top = y_bot + 3 * spacing

    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, top + 0.22, 0],
             color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=3.8)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line(
        [x - half * 0.85, y_bot + level_index * spacing, 0],
        [x + half * 0.85, y_bot + level_index * spacing, 0],
        color=GOLD, stroke_width=5.0,
    )
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.36)
    hx.layout_ok = True
    stand_pos = lambda idx: np.array([x, y_bot + idx * spacing + hx.height / 2 + 0.03, 0.0])
    hx.move_to(stand_pos(level_index))

    lab_x = x + half + 0.18
    lab_y = (y_bot + top) / 2
    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([lab_x, lab_y, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.55:
        label.scale_to_fit_width(-3.55 - lab_x)
        label.move_to([lab_x, lab_y, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_rung, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold_rung = gold_rung
    g.hex = hx
    g.label = label
    g.level_index = level_index
    g.x_center = x
    g.y_bot = y_bot
    g.spacing = spacing
    g.half = half
    g.lab_x = lab_x
    g.lab_y = lab_y
    g.stand_pos = stand_pos
    return g


def hop_badge(scene, badge, new_level):
    """Hop Hex up one rung, move gold highlight, swap level name, single 1.25x pulse."""
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([badge.lab_x, badge.lab_y, 0], aligned_edge=LEFT)
    if new_label.get_right()[0] > -3.55:
        new_label.scale_to_fit_width(-3.55 - badge.lab_x)
        new_label.move_to([badge.lab_x, badge.lab_y, 0], aligned_edge=LEFT)

    y_new = badge.y_bot + new_level * badge.spacing
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(badge.stand_pos(new_level)),
        badge.gold_rung.animate.move_to([badge.x_center, y_new, 0]),
        swap(old_label, new_label, run_time=0.6),
        run_time=0.6,
        rate_func=smooth,
    )
    badge.label = new_label
    badge.level_index = new_level
    badge.remove(old_label)
    badge.add(new_label)
    scene.play(
        badge.animate.scale(1.18),
        rate_func=there_and_back,
        run_time=0.22,
    )


def build_tissue(center=(0.0, -0.35, 0.0), width=7.2, height=4.4, rows=4, cols=6,
                 tagged_map=None, s_phase_cells=(), blue_cells=(), seed=42):
    """Schematic cross-section of a generic growing tissue slice.
    Row 0 is the dividing basal layer along the bottom; rows 1..rows-1 are stacked above.
    tagged_map: dict (r, c) -> amber fill opacity (0..1)
    blue_cells: iterable of (r, c) with BLUE_ID cell body fill
    s_phase_cells: iterable of (r, c) outlined in TEAL
    """
    rng = np.random.default_rng(seed)
    tagged_map = tagged_map or {}
    s_phase_set = set(s_phase_cells)
    blue_set = set(blue_cells)

    cx, cy, _ = center
    cell_w = width / cols
    cell_h = height / rows
    base_y = cy - height / 2

    # Basement membrane bar along the very bottom
    basement = Line(
        [cx - width / 2 - 0.12, base_y - 0.04, 0],
        [cx + width / 2 + 0.12, base_y - 0.04, 0],
        color=SLATE, stroke_width=5,
    )
    basement.set_cap_style(CapStyleType.ROUND)

    cells_group = VGroup()
    cells = {}
    nuclei = {}
    bodies = {}
    s_outlines = {}

    for r in range(rows):
        row_shift = (0.28 * cell_w) if (r % 2 == 1) else 0.0
        for c in range(cols):
            jx = float(rng.uniform(-0.025, 0.025)) * cell_w
            jy = float(rng.uniform(-0.02, 0.02)) * cell_h
            x = cx - width / 2 + (c + 0.5) * cell_w + (row_shift if c < cols - 1 else 0.0)
            if r % 2 == 1:
                x = cx - width / 2 + 0.5 * cell_w + c * cell_w * 0.96 + 0.12 * cell_w
                if x + cell_w * 0.45 > cx + width / 2 + 0.1:
                    x = cx + width / 2 - 0.48 * cell_w
            y = base_y + (r + 0.5) * cell_h

            cw = cell_w * 0.92
            ch = cell_h * 0.88
            is_blue = (r, c) in blue_set
            body_fill = BLUE_ID if is_blue else SLATE
            body_op = 0.52 if is_blue else (0.18 if r == 0 else 0.12)
            body_stroke = BLUE_ID if is_blue else SLATE

            body = RoundedRectangle(
                corner_radius=min(0.18, ch * 0.28),
                width=cw, height=ch,
                stroke_color=body_stroke, stroke_width=2.6,
                fill_color=body_fill, fill_opacity=body_op,
            ).move_to([x + jx, y + jy, 0])

            nr = min(cw, ch) * 0.27
            tag_val = tagged_map.get((r, c), 0.0)
            if tag_val > 0.01:
                nuc_color = interpolate_color(ManimColor(SLATE), ManimColor(AMBER), float(np.clip(tag_val, 0.0, 1.0)))
                nuc_fill_op = 0.35 + 0.62 * float(np.clip(tag_val, 0.0, 1.0))
                nuc_stroke = AMBER if tag_val >= 0.4 else interpolate_color(ManimColor(SLATE), ManimColor(AMBER), 0.6)
            else:
                nuc_color = SLATE
                nuc_fill_op = 0.48
                nuc_stroke = SLATE

            nuc = Ellipse(
                width=nr * 2.15, height=nr * 1.75,
                stroke_color=nuc_stroke, stroke_width=2.2,
                fill_color=nuc_color, fill_opacity=nuc_fill_op,
            ).move_to(body.get_center())

            cell_g = VGroup(body, nuc)
            if (r, c) in s_phase_set:
                out = RoundedRectangle(
                    corner_radius=min(0.20, ch * 0.30),
                    width=cw + 0.07, height=ch + 0.07,
                    stroke_color=TEAL, stroke_width=4.0,
                    fill_opacity=0,
                ).move_to(body.get_center())
                cell_g.add(out)
                s_outlines[(r, c)] = out

            cells_group.add(cell_g)
            cells[(r, c)] = cell_g
            bodies[(r, c)] = body
            nuclei[(r, c)] = nuc

    g = VGroup(basement, cells_group)
    g.basement = basement
    g.cells_group = cells_group
    g.cells = cells
    g.bodies = bodies
    g.nuclei = nuclei
    g.s_outlines = s_outlines
    g.rows = rows
    g.cols = cols
    g.cell_w = cell_w
    g.cell_h = cell_h
    return g


def set_nucleus_signal(nuc, val):
    """Set nucleus appearance to match a signal level in [0, 1]."""
    v = float(np.clip(val, 0.0, 1.0))
    if v <= 0.01:
        nuc.set_fill(SLATE, opacity=0.48).set_stroke(SLATE, width=2.2)
    else:
        col = interpolate_color(ManimColor(SLATE), ManimColor(AMBER), v)
        nuc.set_fill(col, opacity=0.30 + 0.68 * v)
        nuc.set_stroke(AMBER if v >= 0.35 else col, width=2.2 + 1.8 * v)


def check_mark(size=0.42, color=CHECK):
    p1 = np.array([-0.45, 0.0, 0.0]) * size
    p2 = np.array([-0.12, -0.35, 0.0]) * size
    p3 = np.array([0.48, 0.38, 0.0]) * size
    g = VGroup(Line(p1, p2, color=color, stroke_width=6), Line(p2, p3, color=color, stroke_width=6))
    for m in g:
        m.set_cap_style(CapStyleType.ROUND)
    return g


def cross_mark(size=0.40, color=CORAL):
    g = VGroup(
        Line(np.array([-0.38, -0.38, 0]) * size, np.array([0.38, 0.38, 0]) * size, color=color, stroke_width=6),
        Line(np.array([-0.38, 0.38, 0]) * size, np.array([0.38, -0.38, 0]) * size, color=color, stroke_width=6),
    )
    for m in g:
        m.set_cap_style(CapStyleType.ROUND)
    return g


def vertical_meter(tracker, bottom_left, height=2.6, width=0.55, label=None, value_fmt=None, color=AMBER):
    """Vertical signal meter driven by a single ValueTracker (0..1)."""
    bx, by, _ = bottom_left
    cx = bx + width / 2
    frame = RoundedRectangle(
        corner_radius=0.08, width=width, height=height,
        stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.85,
    ).move_to([cx, by + height / 2, 0])

    def mk_fill():
        v = float(np.clip(tracker.get_value(), 0.015, 1.0))
        fh = max(0.05, height * v - 0.08)
        col = interpolate_color(ManimColor(SLATE), ManimColor(color), v)
        r = RoundedRectangle(
            corner_radius=0.05, width=width - 0.10, height=fh,
            stroke_width=0, fill_color=col, fill_opacity=0.92,
        )
        r.move_to([cx, by + 0.04 + fh / 2, 0])
        return r

    fill = always_redraw(mk_fill)
    g = VGroup(frame, fill)
    if label:
        lab = T(label, size=24, color=TEXT).next_to(frame, UP, buff=0.14)
        g.add(lab)
    if value_fmt:
        val_txt = always_redraw(lambda: M(value_fmt(tracker.get_value()), size=26, color=AMBER).next_to(frame, DOWN, buff=0.14))
        g.add(val_txt)
    g.frame = frame
    return g


def build_brick_wall(center=(1.8, -0.35, 0.0), cols=5, rows=6, brick_w=0.98, brick_h=0.52):
    """Build rows of bricks (bottom to top) as a list of row VGroups."""
    cx, cy, _ = center
    total_h = rows * (brick_h + 0.07)
    y0 = cy - total_h / 2 + brick_h / 2
    row_groups = []
    for r in range(rows):
        rg = VGroup()
        offset = (0.22 * brick_w) if r % 2 == 1 else 0.0
        for c in range(cols):
            x = cx - (cols - 1) * (brick_w + 0.06) / 2 + c * (brick_w + 0.06) + offset
            y = y0 + r * (brick_h + 0.07)
            b = RoundedRectangle(
                corner_radius=0.04, width=brick_w, height=brick_h,
                stroke_color=BG, stroke_width=2.5,
                fill_color=SLATE, fill_opacity=0.88,
            ).move_to([x, y, 0])
            rg.add(b)
        row_groups.append(rg)
    return row_groups


# ------------------------------------------------------------------ S00 Hook
class S00G7Hook(SpokenScene):
    def construct(self):
        # No level badge on hook (per TASK.md)
        tissue = build_tissue(center=(-0.85, -0.15, 0.0), width=8.2, height=4.8, rows=4, cols=7, seed=42)
        tag = scope_tag("schematic")
        base_label = T("dividing base layer", size=24, color=TEXT).next_to(tissue.basement, DOWN, buff=0.22)

        # Show tissue filling >60% height right away with gentle upward growth drift
        self.play(FadeIn(tissue, shift=UP * 0.15), FadeIn(tag), FadeIn(base_label), run_time=0.7)

        drift = ValueTracker(0.0)
        base_centers = {k: v.get_center().copy() for k, v in tissue.cells.items()}

        def tissue_drift(mob, dt):
            t = drift.get_value()
            for (r, c), cell in tissue.cells.items():
                amp = 0.055 * (r + 1) / tissue.rows
                cell.move_to(base_centers[(r, c)] + UP * (amp * np.sin(1.2 * t + c * 0.45)))

        tissue.add_updater(tissue_drift)
        self.add(drift)

        # Slow upward growth while first sentence plays
        self.play(drift.animate.set_value(2.6), run_time=max(0.4, self.t_of("no date stamps") - 0.2 - self.elapsed()), rate_func=linear)

        # On 'no date stamps': dotted tag outline sweeps across two cells and vanishes empty
        target_a = tissue.cells[(1, 3)]
        target_b = tissue.cells[(2, 2)]
        outline = DashedRectangle if False else DashedVMobject(
            RoundedRectangle(corner_radius=0.18, width=1.15, height=0.88, stroke_color=TEXT, stroke_width=3.5),
            num_dashes=18,
        ).move_to(target_a.get_center())
        stamp_txt = T("no date", size=24, color=TEXT).next_to(outline, UP, buff=0.12)
        sweep = VGroup(outline, stamp_txt)
        sweep.layout_ok = True

        self.play(FadeIn(sweep), drift.animate.set_value(4.0), run_time=0.45)
        self.play(sweep.animate.move_to(target_b.get_center() + UP * 0.12), drift.animate.set_value(5.6), run_time=0.9)
        self.play(FadeOut(sweep), drift.animate.set_value(7.0), run_time=0.4)

        self.at("when each cell")
        q_chip = chip("?", color=GOLD, size=38, pad=0.28, fill_opacity=0.22)
        q_chip.move_to([4.85, 0.55, 0])
        q_label = T("when born?", size=28, color=GOLD, weight=BOLD).next_to(q_chip, DOWN, buff=0.24)
        self.play(FadeIn(q_chip, shift=LEFT * 0.2), FadeIn(q_label), run_time=0.55)
        self.play(drift.animate.set_value(9.2), run_time=max(0.3, self.narration_s - self.elapsed() - 0.1), rate_func=linear)
        tissue.remove_updater(tissue_drift)
        self.finish()


# ------------------------------------------------------------------ S01 Title
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Thymidine Analog Birthdating"


# ------------------------------------------------------------------ S02 Analogy
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tissue = build_tissue(center=(0.0, -0.25, 0.0), width=8.4, height=4.4, rows=4, cols=6, seed=42)
        tag = scope_tag("schematic")
        self.add(badge, tissue, tag)

        # Slide tissue left and shrink slightly, build schematic brick wall at center-right
        self.play(
            tissue.animate.scale(0.50).move_to([-4.2, -0.55, 0]),
            run_time=1.0,
        )

        rows = build_brick_wall(center=(1.55, -0.30, 0.0), cols=5, rows=6, brick_w=0.92, brick_h=0.50)
        wall_label = T("brick wall (schematic)", size=24, color=TEXT).move_to([1.55, -2.55, 0])
        self.play(FadeIn(wall_label), Create(rows[0]), run_time=0.55)
        self.play(FadeIn(rows[1], shift=DOWN * 0.2), run_time=0.5)

        self.at("gold bricks handed")
        # Small open crate of AMBER bricks appears beside the wall
        crate_pos = np.array([5.1, -0.45, 0.0])
        crate_box = RoundedRectangle(
            corner_radius=0.08, width=1.65, height=1.25,
            stroke_color=AMBER, stroke_width=3, fill_color=AMBER, fill_opacity=0.14,
        ).move_to(crate_pos)
        crate_bricks = VGroup(*[
            RoundedRectangle(corner_radius=0.03, width=0.58, height=0.28,
                             stroke_color=BG, stroke_width=1.8, fill_color=AMBER, fill_opacity=0.95)
            for _ in range(4)
        ]).arrange_in_grid(2, 2, buff=0.08).move_to(crate_pos)
        crate_lab = T("gold bricks", size=24, color=AMBER).next_to(crate_box, UP, buff=0.12)
        crate = VGroup(crate_box, crate_bricks, crate_lab)
        self.play(FadeIn(crate, shift=LEFT * 0.2), run_time=0.45)

        # Lay courses 2 and 3 in AMBER while crate empties
        for b in rows[2]:
            b.set_fill(AMBER, opacity=0.95)
        for b in rows[3]:
            b.set_fill(AMBER, opacity=0.95)
        self.play(
            FadeIn(rows[2], shift=DOWN * 0.2),
            FadeOut(crate_bricks[0]), FadeOut(crate_bricks[1]),
            run_time=0.75,
        )
        self.play(
            FadeIn(rows[3], shift=DOWN * 0.2),
            FadeOut(crate_bricks[2]), FadeOut(crate_bricks[3]),
            run_time=0.75,
        )

        self.at("only brickwork laid")
        # Crate empty; courses 4 and 5 stay SLATE
        band_note = T("only courses laid then", size=26, color=AMBER).move_to([1.55, 2.15, 0])
        self.play(
            FadeIn(rows[4], shift=DOWN * 0.2),
            FadeIn(rows[5], shift=DOWN * 0.2),
            FadeIn(band_note),
            crate_box.animate.set_stroke(SLATE),
            run_time=1.0,
        )

        self.at("cells copy their dna")
        wall_all = VGroup(*rows, wall_label, crate_box, crate_lab, band_note)
        # Cross-fade wall back into carried tissue slice zoomed on two base-layer cells copying DNA
        zoom_tissue = build_tissue(center=(-3.8, -0.55, 0.0), width=4.6, height=3.2, rows=3, cols=4, seed=42)
        self.play(
            FadeOut(wall_all),
            Transform(tissue, zoom_tissue),
            run_time=0.85,
        )

        # Two large zoomed base cells on the right showing DNA bars doubling
        c1_box = RoundedRectangle(corner_radius=0.28, width=3.2, height=2.45,
                                  stroke_color=TEAL, stroke_width=3.5, fill_color=SLATE, fill_opacity=0.14).move_to([1.5, 0.55, 0])
        c2_box = RoundedRectangle(corner_radius=0.28, width=3.2, height=2.45,
                                  stroke_color=TEAL, stroke_width=3.5, fill_color=SLATE, fill_opacity=0.14).move_to([1.5, -2.05, 0])
        c_title = T("2 copying base cells", size=26, color=TEAL).move_to([1.5, 2.2, 0])

        def dna_pair(cy, cx=1.5):
            s1 = Line([cx - 1.15, cy + 0.22, 0], [cx + 1.15, cy + 0.22, 0], color=SLATE, stroke_width=8)
            s2 = Line([cx - 1.15, cy - 0.22, 0], [cx + 1.15, cy - 0.22, 0], color=SLATE, stroke_width=8)
            s1.set_cap_style(CapStyleType.ROUND)
            s2.set_cap_style(CapStyleType.ROUND)
            return VGroup(s1, s2)

        d1 = dna_pair(0.55)
        d2 = dna_pair(-2.05)
        quiet_note = T("non-copying cells\nstay gray", size=24, color=SLATE).move_to([4.85, -0.7, 0])
        self.play(FadeIn(c1_box), FadeIn(c2_box), FadeIn(c_title), Create(d1), Create(d2), run_time=0.8)

        # Unzip both DNA bars
        self.play(
            d1[0].animate.shift(UP * 0.40), d1[1].animate.shift(DOWN * 0.40),
            d2[0].animate.shift(UP * 0.40), d2[1].animate.shift(DOWN * 0.40),
            run_time=0.9,
        )

        self.at("tagged dna building")
        # Wave of solid, unlit AMBER blocks locks into newly copied DNA strands
        blocks1 = VGroup(*[
            RoundedRectangle(corner_radius=0.04, width=0.42, height=0.22,
                             stroke_color=BG, stroke_width=1.5, fill_color=AMBER, fill_opacity=0.88).move_to([0.55 + i * 0.56, 0.55 + s * 0.22, 0])
            for s in (1, -1) for i in range(4)
        ])
        blocks2 = VGroup(*[
            RoundedRectangle(corner_radius=0.04, width=0.42, height=0.22,
                             stroke_color=BG, stroke_width=1.5, fill_color=AMBER, fill_opacity=0.88).move_to([0.55 + i * 0.56, -2.05 + s * 0.22, 0])
            for s in (1, -1) for i in range(4)
        ])
        blocks1.shift(UP * 0.0)
        wave_lab = T("brief tag wave", size=26, color=AMBER).move_to([4.85, 1.05, 0])
        self.play(
            FadeIn(wave_lab, shift=LEFT * 0.3),
            LaggedStart(*[FadeIn(b, shift=LEFT * 0.35) for b in blocks1], lag_ratio=0.08),
            LaggedStart(*[FadeIn(b, shift=LEFT * 0.35) for b in blocks2], lag_ratio=0.08),
            run_time=1.8,
        )
        self.at("dna copied then")
        self.play(FadeIn(quiet_note), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S03 High school: analog
class S03HsAnalog(SpokenScene):
    def construct(self):
        # Start on Grade 7 so Hex hops up to High school on "cells copy all"
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Two large cells side by side
        left_box = RoundedRectangle(
            corner_radius=0.35, width=5.1, height=4.1,
            stroke_color=SLATE, stroke_width=3.5, fill_color=SLATE, fill_opacity=0.12,
        ).move_to([-2.95, -0.55, 0])
        right_box = RoundedRectangle(
            corner_radius=0.35, width=4.6, height=4.1,
            stroke_color=SLATE, stroke_width=3.0, fill_color=SLATE, fill_opacity=0.10,
        ).move_to([2.95, -0.55, 0])

        left_head = T("base cell", size=28, color=TEXT).next_to(left_box, UP, buff=0.16)
        right_head = T("quiet cell (not copying)", size=26, color=SLATE).next_to(right_box, UP, buff=0.16)

        # Double strand inside left cell
        top_old = Line([-4.85, -0.15, 0], [-1.05, -0.15, 0], color=SLATE, stroke_width=9)
        bot_old = Line([-4.85, -0.95, 0], [-1.05, -0.95, 0], color=SLATE, stroke_width=9)
        # Double strand inside right cell (stays intact SLATE)
        r_top = Line([1.35, -0.30, 0], [4.55, -0.30, 0], color=SLATE, stroke_width=9)
        r_bot = Line([1.35, -0.80, 0], [4.55, -0.80, 0], color=SLATE, stroke_width=9)
        for ln in (top_old, bot_old, r_top, r_bot):
            ln.set_cap_style(CapStyleType.ROUND)

        self.add(left_box, right_box, left_head, right_head, top_old, bot_old, r_top, r_bot)

        # Hop cue: "cells copy all"
        self.at("cells copy all")
        hop_badge(self, badge, 1)

        # Unzip left strand
        self.play(
            top_old.animate.move_to([-2.95, 0.45, 0]),
            bot_old.animate.move_to([-2.95, -1.55, 0]),
            run_time=1.2,
        )

        self.at("s phase")
        s_tag = chip("S phase", color=TEAL, size=28, pad=0.18, fill_opacity=0.20)
        s_tag.move_to([-2.95, 1.05, 0])
        self.play(
            left_box.animate.set_stroke(TEAL, width=4.5),
            FadeIn(s_tag),
            run_time=0.65,
        )

        # On 'thymidine': SLATE tiles labeled 'thymidine' slot into the new strands paired with the old gray strands
        self.at("thymidine")
        top_new_bb = Line([-4.85, 0.05, 0], [-1.05, 0.05, 0], color=SLATE, stroke_width=4)
        bot_new_bb = Line([-4.85, -1.15, 0], [-1.05, -1.15, 0], color=SLATE, stroke_width=4)
        top_new_bb.set_cap_style(CapStyleType.ROUND)
        bot_new_bb.set_cap_style(CapStyleType.ROUND)
        thy_tiles_top = VGroup(*[
            RoundedRectangle(corner_radius=0.04, width=0.52, height=0.26,
                             stroke_color=TEXT, stroke_width=1.5, fill_color=SLATE, fill_opacity=0.92).move_to([-4.25 + i * 0.85, 0.05, 0])
            for i in range(4)
        ])
        thy_tiles_bot = VGroup(*[
            RoundedRectangle(corner_radius=0.04, width=0.52, height=0.26,
                             stroke_color=TEXT, stroke_width=1.5, fill_color=SLATE, fill_opacity=0.92).move_to([-4.25 + i * 0.85, -1.15, 0])
            for i in range(4)
        ])
        thy_lab = T("thymidine (DNA only)", size=24, color=SLATE).move_to([-2.95, -2.22, 0])
        self.play(
            Create(top_new_bb),
            Create(bot_new_bb),
            LaggedStart(*[FadeIn(t, shift=UP * 0.25) for t in thy_tiles_top], lag_ratio=0.12),
            LaggedStart(*[FadeIn(t, shift=DOWN * 0.25) for t in thy_tiles_bot], lag_ratio=0.12),
            FadeIn(thy_lab),
            run_time=1.35,
        )

        # On 'lookalikes called analogs': side-by-side comparison tile then snap AMBER into new strands
        self.at("lookalikes called analogs")
        comp_thy = RoundedRectangle(corner_radius=0.06, width=0.68, height=0.34,
                                    stroke_color=TEXT, stroke_width=1.8, fill_color=SLATE, fill_opacity=0.95).move_to([-0.55, 2.72, 0])
        comp_ana = RoundedRectangle(corner_radius=0.06, width=0.68, height=0.34,
                                    stroke_color=TEXT, stroke_width=1.8, fill_color=AMBER, fill_opacity=0.95).move_to([0.45, 2.72, 0])
        comp_eq = T("≈", size=28, color=TEXT).move_to([-0.05, 2.72, 0])
        comp_thy_lab = T("thymidine", size=24, color=SLATE).next_to(comp_thy, LEFT, buff=0.16)
        comp_ana_lab = T("analog (BrdU / EdU)", size=24, color=AMBER).next_to(comp_ana, RIGHT, buff=0.16)
        comp_grp = VGroup(comp_thy_lab, comp_thy, comp_eq, comp_ana, comp_ana_lab)
        self.play(FadeIn(comp_grp, shift=DOWN * 0.15), run_time=0.65)

        self.at("take its place")
        # Show distinct paired old (gray) and new (amber) strands
        ana_top_bb = Line([-4.85, 0.05, 0], [-1.05, 0.05, 0], color=AMBER, stroke_width=5)
        ana_bot_bb = Line([-4.85, -1.15, 0], [-1.05, -1.15, 0], color=AMBER, stroke_width=5)
        ana_top_bb.set_cap_style(CapStyleType.ROUND)
        ana_bot_bb.set_cap_style(CapStyleType.ROUND)
        ana_top = VGroup(*[thy_tiles_top[i].copy().set_fill(AMBER, opacity=0.95).set_stroke(AMBER, width=1.8) for i in range(4)])
        ana_bot = VGroup(*[thy_tiles_bot[i].copy().set_fill(AMBER, opacity=0.95).set_stroke(AMBER, width=1.8) for i in range(4)])
        new_lab = T("old gray + new amber strand", size=24, color=AMBER).move_to([-2.95, -2.22, 0])
        self.play(
            ReplacementTransform(top_new_bb, ana_top_bb),
            ReplacementTransform(bot_new_bb, ana_bot_bb),
            *[ReplacementTransform(thy_tiles_top[i], ana_top[i]) for i in range(4)],
            *[ReplacementTransform(thy_tiles_bot[i], ana_bot[i]) for i in range(4)],
            swap(thy_lab, new_lab, run_time=0.6),
            run_time=1.0,
        )

        self.at("records dna copying")
        no_tag_lab = T("no new DNA:\nstays untagged", size=24, color=SLATE).move_to([2.95, -1.95, 0])
        self.play(
            FadeIn(no_tag_lab),
            right_box.animate.set_stroke(SLATE, width=3.5),
            run_time=0.7,
        )
        self.finish()


# ------------------------------------------------------------------ S04 High school: pulse-chase
class S04HsPulseChase(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        s_cells = [(0, 1), (0, 4)]
        tissue = build_tissue(center=(-1.15, -0.15, 0.0), width=7.2, height=3.8, rows=4, cols=6,
                              s_phase_cells=s_cells, seed=42)

        # Timeline along the bottom: Pulse (short) | Chase (long) | Sample tick
        tl_y = -2.75
        tl_x0, tl_x1 = -5.6, 3.6
        tl_line = Line([tl_x0, tl_y, 0], [tl_x1, tl_y, 0], color=SLATE, stroke_width=5)
        pulse_end = tl_x0 + 2.0
        pulse_bar = Line([tl_x0, tl_y, 0], [pulse_end, tl_y, 0], color=AMBER, stroke_width=8)
        t_pulse = T("Pulse", size=24, color=AMBER).next_to(pulse_bar, DOWN, buff=0.14)
        t_chase = T("Chase", size=24, color=TEXT).move_to([(pulse_end + tl_x1) / 2, tl_y - 0.34, 0])
        sample_tick = Line([tl_x1, tl_y - 0.18, 0], [tl_x1, tl_y + 0.18, 0], color=TEXT, stroke_width=4)
        t_sample = T("Sample", size=24, color=TEXT).next_to(sample_tick, RIGHT, buff=0.26)

        marker_x = ValueTracker(tl_x0)
        marker = always_redraw(lambda: Dot([marker_x.get_value(), tl_y, 0], radius=0.13, color=GOLD, stroke_color=TEXT, stroke_width=2))

        self.add(badge, tag, tissue, tl_line, pulse_bar, t_pulse, t_chase, sample_tick, t_sample, marker)

        # On 'short pulse supplies analog': broad wave of free AMBER analog dots sweeps across
        rng = np.random.default_rng(7)
        dots = VGroup(*[
            Dot(radius=0.075, color=AMBER, fill_opacity=0.85).move_to(
                [-4.6 + rng.uniform(-1.4, 1.4), -1.6 + rng.uniform(-0.2, 3.0), 0]
            )
            for _ in range(18)
        ])
        self.at("short pulse")
        self.play(
            marker_x.animate.set_value(pulse_end),
            FadeIn(dots),
            dots.animate.shift(RIGHT * 3.0),
            run_time=2.2,
            rate_func=linear,
        )

        # Two S-phase base cells take unlit (dim) AMBER blocks into their DNA
        for key in s_cells:
            tissue.nuclei[key].set_fill(AMBER, opacity=0.35).set_stroke(AMBER, width=2.0)
        unlit_note = T("unlit tag in\nS-phase cells", size=24, color=AMBER).move_to([4.55, 1.0, 0])
        self.play(
            FadeIn(unlit_note),
            dots.animate.shift(RIGHT * 1.4),
            run_time=0.9,
            rate_func=linear,
        )

        # On 'The chase is the wait': marker moves into Chase while dots continue drifting right
        self.at("the chase")
        self.play(
            marker_x.animate.set_value(tl_x0 + 5.2),
            dots.animate.shift(RIGHT * 1.8).set_opacity(0.45),
            run_time=1.6,
            rate_func=linear,
        )

        # On 'leftover analog clears': free dots exit frame completely
        self.at("leftover analog clears")
        self.play(
            dots.animate.shift(RIGHT * 3.6).set_opacity(0.0),
            FadeOut(tissue.s_outlines[(0, 1)]),
            FadeOut(tissue.s_outlines[(0, 4)]),
            marker_x.animate.set_value(tl_x0 + 7.2),
            run_time=1.2,
            rate_func=linear,
        )

        # One tagged cell divides once and a daughter moves cleanly into slot (1, 1)
        self.at("divide or move")
        src_cell = tissue.cells[(0, 1)]
        target_cell = tissue.cells[(1, 1)]
        daughter = VGroup(src_cell[0].copy(), src_cell[1].copy())
        daughter.move_to(src_cell.get_center()).scale(0.88)
        daughter.set_z_index(4)
        self.add(daughter)
        self.play(
            daughter.animate.scale(1.0 / 0.88).shift(UP * 0.55),
            src_cell[0].animate.set_stroke(AMBER, width=3.0),
            marker_x.animate.set_value(tl_x0 + 8.1),
            run_time=0.6,
        )
        self.play(
            daughter.animate.move_to(target_cell.get_center()),
            FadeOut(target_cell),
            src_cell[0].animate.set_stroke(SLATE, width=2.6),
            marker_x.animate.set_value(tl_x1),
            run_time=0.9,
        )

        # On 'analog is invisible': nothing glows yet
        self.at("invisible")
        invis_note = T("invisible until\nrevealed", size=24, color=TEXT).move_to([4.55, 1.0, 0])
        self.play(swap(unlit_note, invis_note, run_time=0.6), run_time=0.6)

        # On 'antibodies for brdu': clear invis_note first, then fade in inset showing Y-shaped antibody + fluorescent dot
        self.at("antibodies for brdu")
        b_box = RoundedRectangle(corner_radius=0.14, width=3.1, height=1.55,
                                 stroke_color=TEAL, stroke_width=2.5, fill_color=BG, fill_opacity=0.92).move_to([4.55, 0.95, 0])
        b_dna = Line([3.4, 0.65, 0], [5.7, 0.65, 0], color=SLATE, stroke_width=6)
        b_blk = Square(side_length=0.28, fill_color=AMBER, fill_opacity=0.9, stroke_width=0).move_to([4.55, 0.65, 0])
        # Y-shaped antibody
        y_stem = Line([4.55, 0.80, 0], [4.55, 1.18, 0], color=TEXT, stroke_width=4)
        y_l = Line([4.55, 1.18, 0], [4.25, 1.44, 0], color=TEXT, stroke_width=4)
        y_r = Line([4.55, 1.18, 0], [4.85, 1.44, 0], color=TEXT, stroke_width=4)
        y_dot = Dot([4.85, 1.44, 0], radius=0.10, color=AMBER)
        b_lab = T("BrdU: antibody", size=24, color=TEXT).next_to(b_box, UP, buff=0.08)
        brdu_inset = VGroup(b_box, b_dna, b_blk, y_stem, y_l, y_r, y_dot, b_lab)
        self.play(FadeOut(invis_note), run_time=0.25)
        self.play(FadeIn(brdu_inset, shift=LEFT * 0.2), run_time=0.6)

        # On 'chemical reaction for edu': second inset showing fluorescent dot clicking directly
        self.at("chemical reaction")
        e_box = RoundedRectangle(corner_radius=0.14, width=3.1, height=1.55,
                                 stroke_color=AMBER, stroke_width=2.5, fill_color=BG, fill_opacity=0.92).move_to([4.55, -1.25, 0])
        e_dna = Line([3.4, -1.45, 0], [5.7, -1.45, 0], color=SLATE, stroke_width=6)
        e_blk = Square(side_length=0.28, fill_color=AMBER, fill_opacity=0.9, stroke_width=0).move_to([4.55, -1.45, 0])
        e_dot = Dot([4.55, -1.00, 0], radius=0.12, color=AMBER, stroke_color=TEXT, stroke_width=2)
        e_click = Line([4.55, -1.12, 0], [4.55, -1.30, 0], color=TEXT, stroke_width=3)
        e_lab = T("EdU: chemical tag", size=24, color=AMBER).next_to(e_box, UP, buff=0.08)
        edu_inset = VGroup(e_box, e_dna, e_blk, e_click, e_dot, e_lab)
        self.play(FadeIn(edu_inset, shift=LEFT * 0.2), run_time=0.75)

        # Now tagged nuclei light up brightly in AMBER
        self.play(
            tissue.nuclei[(0, 1)].animate.set_fill(AMBER, opacity=0.98).set_stroke(AMBER, width=3.5),
            tissue.nuclei[(0, 4)].animate.set_fill(AMBER, opacity=0.98).set_stroke(AMBER, width=3.5),
            daughter[1].animate.set_fill(AMBER, opacity=0.98).set_stroke(AMBER, width=3.5),
            run_time=0.75,
        )
        self.finish()


# ------------------------------------------------------------------ S05 High school: uses
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        tissue = build_tissue(center=(-1.15, -0.15, 0.0), width=7.2, height=3.8, rows=4, cols=6,
                              tagged_map={(0, 1): 1.0, (0, 4): 1.0, (1, 1): 1.0}, seed=42)
        self.add(badge, tag, tissue)

        # Shrink tissue smoothly to frame left
        self.play(tissue.animate.scale(0.50).move_to([-4.35, -0.45, 0]), run_time=0.9)

        # Icon 1: developmental biologist (layered tissue + clock dial)
        ang = ValueTracker(PI / 2)
        layers = VGroup(*[
            RoundedRectangle(corner_radius=0.04, width=1.65, height=0.28,
                             stroke_color=BG, stroke_width=1.8,
                             fill_color=AMBER if i == 1 else SLATE, fill_opacity=0.85)
            for i in range(4)
        ]).arrange(UP, buff=0.05).move_to([-0.55, 0.25, 0])
        clk_c = np.array([0.85, 0.25, 0.0])
        clk = Circle(radius=0.42, stroke_color=TEXT, stroke_width=2.8, fill_color=BG, fill_opacity=0.8).move_to(clk_c)
        hand = always_redraw(lambda: Line(
            clk_c, clk_c + 0.30 * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0]),
            color=AMBER, stroke_width=3.5,
        ))
        lab1 = T("developmental\nbiologist", size=24, color=TEXT).move_to([0.05, -0.88, 0])
        g1 = VGroup(layers, clk, hand, lab1)

        self.play(FadeIn(g1, shift=UP * 0.2), run_time=0.55)
        self.play(ang.animate.set_value(PI / 2 - 1.5 * PI), run_time=1.4, rate_func=linear)

        # Icon 2: cancer researcher (culture dish with a few AMBER nuclei among gray)
        self.at("cancer researchers")
        dish = Circle(radius=0.72, stroke_color=TEXT, stroke_width=3.0, fill_color=SLATE, fill_opacity=0.14).move_to([2.65, 0.25, 0])
        rng = np.random.default_rng(11)
        dish_dots = VGroup(*[
            Dot(radius=0.085, color=AMBER if i in (1, 4, 7) else SLATE).move_to(
                dish.get_center() + np.array([rng.uniform(-0.46, 0.46), rng.uniform(-0.46, 0.46), 0])
            )
            for i in range(11)
        ])
        lab2 = T("cancer\nresearcher", size=24, color=TEXT).move_to([2.65, -0.88, 0])
        self.play(FadeIn(VGroup(dish, dish_dots, lab2), shift=UP * 0.2), run_time=0.65)

        # Icon 3: stem cell biologist (renewing tissue strip with AMBER basal cells pushing upward)
        self.at("stem cell biologists")
        strip = VGroup(*[
            RoundedRectangle(corner_radius=0.05, width=1.15, height=0.30,
                             stroke_color=BG, stroke_width=1.8,
                             fill_color=AMBER if i == 0 else SLATE, fill_opacity=0.88)
            for i in range(4)
        ]).arrange(UP, buff=0.06).move_to([5.1, 0.25, 0])
        arrow_up = Arrow([5.90, -0.40, 0], [5.90, 0.90, 0], color=AMBER, stroke_width=4, buff=0)
        lab3 = T("stem cell\nbiologist", size=24, color=TEXT).move_to([5.1, -0.88, 0])
        self.play(FadeIn(VGroup(strip, arrow_up, lab3), shift=UP * 0.2), run_time=0.65)
        self.play(strip[0].animate.shift(UP * 0.10), arrow_up.animate.shift(UP * 0.08), run_time=1.0, rate_func=there_and_back)
        self.finish()


# ------------------------------------------------------------------ S06 College: readout
class S06ColReadout(SpokenScene):
    def construct(self):
        # Start on High school so Hex hops to College on "how does glow"
        badge = level_badge(1)
        tag = scope_tag("schematic replay")
        tissue = build_tissue(center=(-1.1, -0.25, 0.0), width=7.2, height=4.0, rows=4, cols=6, seed=42)
        self.add(badge, tag, tissue)

        self.at("how does glow")
        hop_badge(self, badge, 2)

        # Vertical meter on the right
        self.at("brightness tracks")
        m_left_t = ValueTracker(0.0)
        m_right_t = ValueTracker(0.0)
        m_left = vertical_meter(m_left_t, [3.35, -1.65, 0], height=2.6, width=0.55,
                                label="left", value_fmt=lambda v: f"{v:.2f}")
        m_right = vertical_meter(m_right_t, [4.55, -1.65, 0], height=2.6, width=0.55,
                                 label="right", value_fmt=lambda v: f"{v:.2f}")
        meter_title = T("brightness = remaining tag\n(same staining)", size=22, color=TEXT).move_to([4.42, 1.92, 0])
        self.play(FadeIn(m_left), FadeIn(m_right), FadeIn(meter_title), run_time=0.7)

        # Two daughters start with equal tags (meters driven to 1.0)
        self.at("two daughters start")
        n_l = tissue.nuclei[(0, 1)]
        n_r = tissue.nuclei[(0, 4)]
        eq_lab = T("equal starting tags", size=26, color=AMBER).move_to([-1.1, 2.15, 0])
        self.play(
            m_left_t.animate.set_value(1.0),
            m_right_t.animate.set_value(1.0),
            n_l.animate.set_fill(AMBER, opacity=0.98).set_stroke(AMBER, width=3.5),
            n_r.animate.set_fill(AMBER, opacity=0.98).set_stroke(AMBER, width=3.5),
            FadeIn(eq_lab),
            run_time=1.0,
        )

        # Left daughter moves up and stops dividing (holds at 1.00, no hole in base row, on top of z-order)
        self.at("one stops dividing")
        left_mover = tissue.cells[(0, 1)].copy().set_z_index(6)
        left_base_stay = RoundedRectangle(
            corner_radius=tissue.bodies[(0, 1)].corner_radius,
            width=tissue.bodies[(0, 1)].width,
            height=tissue.bodies[(0, 1)].height,
            stroke_color=SLATE, stroke_width=2.6,
            fill_color=SLATE, fill_opacity=0.18,
        ).move_to(tissue.bodies[(0, 1)].get_center())
        left_base_nuc = tissue.nuclei[(0, 1)].copy().set_fill(SLATE, opacity=0.48).set_stroke(SLATE, width=2.2)
        left_base_cell = VGroup(left_base_stay, left_base_nuc)
        tissue.cells[(0, 1)].set_opacity(0)
        self.add(left_base_cell, left_mover)
        self.play(
            left_mover.animate.move_to(tissue.cells[(2, 1)].get_center()),
            FadeOut(tissue.cells[(2, 1)]),
            run_time=1.2,
        )

        # Right daughter opens brief DNA unzip inset
        self.at("copies dna again")
        inset_bg = RoundedRectangle(corner_radius=0.18, width=4.6, height=2.25,
                                    stroke_color=TEAL, stroke_width=3.5, fill_color=BG, fill_opacity=1.0).move_to([0.2, 0.35, 0])
        inset_bg.set_z_index(10)
        in_lab = T("copies without analog", size=24, color=TEXT).move_to([0.2, 2.15, 0])
        in_lab.set_z_index(11)
        s_a = Line([-1.5, 0.65, 0], [1.9, 0.65, 0], color=AMBER, stroke_width=7).set_z_index(11)
        s_b = Line([-1.5, -0.05, 0], [1.9, -0.05, 0], color=SLATE, stroke_width=7).set_z_index(11)
        s_a_new = Line([-1.5, 0.41, 0], [1.9, 0.41, 0], color=SLATE, stroke_width=7).set_z_index(11)
        s_b_new = Line([-1.5, 0.17, 0], [1.9, 0.17, 0], color=SLATE, stroke_width=7).set_z_index(11)
        inset = VGroup(inset_bg, in_lab, s_a, s_b)
        self.play(FadeOut(eq_lab), run_time=0.25)
        self.play(FadeIn(inset), run_time=0.45)
        self.play(
            s_a.animate.shift(UP * 0.22),
            s_b.animate.shift(DOWN * 0.22),
            FadeIn(s_a_new), FadeIn(s_b_new),
            run_time=1.2,
        )
        self.play(FadeOut(inset), FadeOut(s_a_new), FadeOut(s_b_new), run_time=0.35)
        self.play(FadeIn(eq_lab), run_time=0.25)

        # Right daughter divides into two distinct 0.50-tagged daughter cells occupying (0, 4) and (0, 5)
        self.at("each new cell")
        r_cell = tissue.cells[(0, 4)]
        r_cell.set_z_index(5)
        r_neighbor = tissue.cells[(0, 5)]
        r_target_pos = r_neighbor.get_center()
        half_col = interpolate_color(ManimColor(SLATE), ManimColor(AMBER), 0.5)
        r_clone_body = r_cell[0].copy().set_z_index(5)
        r_clone_nuc = r_cell[1].copy().set_z_index(6)
        r_cell[1].set_z_index(6)
        self.add(r_clone_body, r_clone_nuc)
        half_lab = T("≈ 1/2, on average", size=24, color=AMBER).next_to(m_right, DOWN, buff=0.60)
        self.play(
            m_right_t.animate.set_value(0.5),
            r_cell[1].animate.set_fill(half_col, opacity=0.58).set_stroke(half_col, width=2.4),
            r_clone_body.animate.move_to(r_target_pos),
            r_clone_nuc.animate.move_to(r_target_pos).set_fill(half_col, opacity=0.58).set_stroke(half_col, width=2.4),
            FadeOut(r_neighbor),
            FadeIn(half_lab),
            run_time=1.3,
        )
        self.finish()


# ------------------------------------------------------------------ Shared S07/S08 builder
def build_s07_world():
    badge = level_badge(2)
    tag = scope_tag("schematic")
    tissue = build_tissue(center=(-0.85, -0.55, 0.0), width=7.0, height=3.8, rows=4, cols=6,
                          tagged_map={(2, 0): 1.0, (1, 5): 0.25}, seed=42)
    eq_lab = T("equal starting tags", size=26, color=AMBER).move_to([-0.85, 1.72, 0])

    # Spotlight rings on Cell A (outer-left column) and Cell B (outer-right column) so labels sit clear
    ring_a = RoundedRectangle(corner_radius=0.18, width=tissue.cell_w * 0.98, height=tissue.cell_h * 0.94,
                              stroke_color=AMBER, stroke_width=4.0, fill_opacity=0).move_to(tissue.cells[(2, 0)].get_center())
    ring_b = RoundedRectangle(corner_radius=0.18, width=tissue.cell_w * 0.98, height=tissue.cell_h * 0.94,
                              stroke_color=AMBER, stroke_width=4.0, fill_opacity=0).move_to(tissue.cells[(1, 5)].get_center())
    lab_a = T("Cell A", size=26, color=AMBER, weight=BOLD).next_to(ring_a, LEFT, buff=0.22)
    lab_b = T("Cell B", size=26, color=AMBER, weight=BOLD).next_to(ring_b, RIGHT, buff=0.22)

    # Meters on right
    ta = ValueTracker(1.0)
    tb = ValueTracker(0.25)
    ma = vertical_meter(ta, [4.25, -1.85, 0], height=2.6, width=0.58, label="A")
    mb = vertical_meter(tb, [5.35, -1.85, 0], height=2.6, width=0.58, label="B")
    va = M("1", size=28, color=AMBER).next_to(ma.frame, DOWN, buff=0.14)
    vb = M("1/4", size=28, color=AMBER).next_to(mb.frame, DOWN, buff=0.14)

    q_banner = T("Which likely stopped dividing first?", size=32, color=GOLD, weight=BOLD).move_to([0.2, 2.55, 0])
    # Keep clear of level badge box (x < -3.55, y > 1.7)
    if q_banner.get_left()[0] < -3.2:
        q_banner.scale_to_fit_width(8.8)
        q_banner.move_to([1.3, 2.55, 0])

    return VGroup(badge, tag, tissue, eq_lab, ring_a, ring_b, lab_a, lab_b, ma, mb, va, vb, q_banner)


class S07ColPredict(SpokenScene):
    def construct(self):
        w = build_s07_world()
        badge, tag, tissue, eq_lab, ring_a, ring_b, lab_a, lab_b, ma, mb, va, vb, q_banner = w
        self.add(badge, tag, tissue, eq_lab)

        self.at("cell a shows")
        self.play(Create(ring_a), FadeIn(lab_a), FadeIn(ma), FadeIn(va), run_time=0.8)

        self.at("cell b a quarter")
        self.play(Create(ring_b), FadeIn(lab_b), FadeIn(mb), FadeIn(vb), run_time=0.8)

        self.at("which likely stopped")
        self.play(FadeIn(q_banner, shift=DOWN * 0.15), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S08 Pause
class S08Pause(PredictPause):
    QUESTION = ""
    OPTIONS = ()
    SECONDS = 4.5
    RING_AT = (3.45, -3.05, 0)

    def backdrop(self):
        return build_s07_world()


# ------------------------------------------------------------------ S09 College: answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        w = build_s07_world()
        badge, tag, tissue, eq_lab, ring_a, ring_b, lab_a, lab_b, ma, mb, va, vb, q_banner = w
        self.add(badge, tag, tissue, eq_lab, ring_a, ring_b, lab_a, lab_b, ma, mb, va, vb, q_banner)

        # On 'cell a': highlight Cell A and label 'last S phase ≈ pulse'
        self.at("cell a")
        a_ans = T("Cell A: last S phase ≈ pulse", size=28, color=AMBER, weight=BOLD).move_to([1.15, 2.55, 0])
        self.play(
            swap(q_banner, a_ans, run_time=0.6),
            ring_a.animate.set_stroke(width=7.0),
            run_time=0.9,
        )

        # Intermediate movement on 'last dna copying' and 'born around then' (no 8s freeze)
        self.at("last dna copying")
        self.play(ring_a.animate.scale(1.10), rate_func=there_and_back, run_time=0.9)
        self.at("born around then")
        born_tag = T("born ≈ pulse", size=24, color=AMBER, weight=BOLD).move_to([-5.52, -0.82, 0])
        self.play(FadeIn(born_tag, shift=UP * 0.15), FadeOut(ma), FadeOut(va), run_time=0.7)

        # Focus on Cell B; replace Cell B's meter with computed bar (height = 1/2^n)
        self.at("each extra division")
        n = ValueTracker(0.0)
        bx, by = 4.25, -1.75
        bar_h = 2.75
        bar_w = 0.72
        b_frame = RoundedRectangle(
            corner_radius=0.08, width=bar_w, height=bar_h,
            stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.85,
        ).move_to([bx, by + bar_h / 2, 0])

        def mk_bar():
            frac = float(0.5 ** n.get_value())
            fh = max(0.06, bar_h * frac - 0.08)
            col = interpolate_color(ManimColor(SLATE), ManimColor(AMBER), frac)
            return RoundedRectangle(
                corner_radius=0.05, width=bar_w - 0.10, height=fh,
                stroke_width=0, fill_color=col, fill_opacity=0.94,
            ).move_to([bx, by + 0.04 + fh / 2, 0])

        b_fill = always_redraw(mk_bar)
        b_val = always_redraw(lambda: M(f"{0.5 ** n.get_value():.2f}", size=26, color=AMBER).next_to(b_frame, DOWN, buff=0.14))
        b_title = T("Cell B tag", size=24, color=TEXT).next_to(b_frame, UP, buff=0.12)

        self.play(
            FadeOut(mb), FadeOut(vb),
            FadeIn(b_frame), FadeIn(b_fill), FadeIn(b_val), FadeIn(b_title),
            run_time=0.7,
        )

        # Drop 1 -> 1/2 on 'roughly halves'
        self.at("roughly halves")
        eq1 = M("1/2", size=30, color=AMBER).move_to([5.55, 0.55, 0])
        self.play(n.animate.set_value(1.0), FadeIn(eq1), run_time=1.2)

        # Drop 1/2 -> 1/4 on 'times one'
        self.at("equals a quarter")
        eq2 = M("× 1/2", size=30, color=AMBER).next_to(eq1, DOWN, buff=0.16)
        eq3 = M("= 1/4", size=30, color=GOLD).next_to(eq2, DOWN, buff=0.16)
        self.play(n.animate.set_value(2.0), FadeIn(eq2), FadeIn(eq3), run_time=1.2)

        self.at("about twice more")
        done_txt = T("≈ 2 more divisions", size=26, color=GOLD, weight=BOLD).move_to([4.65, -2.55, 0])
        self.play(FadeIn(done_txt, shift=UP * 0.15), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S10 Graduate: controls
class S10GradControls(SpokenScene):
    def construct(self):
        # Start on College so Hex hops to Graduate on "what could fool"
        badge = level_badge(2)
        tag = scope_tag("schematic")
        tp = TwoPanel("no-analog control", "growing-tissue control",
                      colors=(SLATE, AMBER), top=1.45, bottom=-2.35, gap=0.45, width=12.4, size=28)
        same_note = T("same detection steps", size=24, color=TEXT).move_to([1.2, 2.35, 0])

        t_left = build_tissue(width=4.6, height=2.55, rows=3, cols=5, seed=42)
        t_right = build_tissue(width=4.6, height=2.55, rows=3, cols=5,
                               tagged_map={(0, 1): 0.0, (0, 3): 0.0}, seed=42)
        tp.put(t_left, "left")
        tp.put(t_right, "right")
        self.add(badge, tag, tp, same_note, t_left, t_right)

        # Hop cue: "what could fool"
        self.at("what could fool")
        hop_badge(self, badge, 3)

        # Left panel: no analog enters -> stays SLATE (check mark)
        self.at("no analog")
        ck_l = check_mark(0.50).next_to(tp.left_head, RIGHT, buff=0.14)
        self.play(FadeIn(ck_l), run_time=0.55)

        # On 'any glow is background': faint diffuse AMBER background glow + CORAL warning frame
        self.at("any glow is background")
        rng = np.random.default_rng(19)
        bg_wash = RoundedRectangle(
            corner_radius=0.14, width=4.85, height=2.75,
            stroke_width=0, fill_color=AMBER, fill_opacity=0.13,
        ).move_to(t_left.get_center())
        bg_halos = VGroup(*[
            Circle(radius=float(rng.uniform(0.32, 0.58)), stroke_width=0,
                   fill_color=AMBER, fill_opacity=float(rng.uniform(0.08, 0.14))).move_to(
                t_left.get_center() + np.array([rng.uniform(-1.7, 1.7), rng.uniform(-0.8, 0.8), 0])
            )
            for _ in range(7)
        ])
        speckles = VGroup(bg_wash, bg_halos)
        warn_l = RoundedRectangle(corner_radius=0.18, width=tp.left_frame.width + 0.06, height=tp.left_frame.height + 0.06,
                                  stroke_color=CORAL, stroke_width=5.0, fill_opacity=0).move_to(tp.left_frame.get_center())
        bg_lab = T("background", size=26, color=CORAL, weight=BOLD).next_to(tp.left_frame, DOWN, buff=0.14)
        self.play(FadeIn(speckles), Create(warn_l), FadeIn(bg_lab), FadeOut(ck_l), run_time=0.8)

        # Right panel: analog enters growing tissue -> copying base nuclei glow AMBER (check mark)
        self.at("give analog")
        r_dots = VGroup(*[
            Dot(radius=0.10, color=AMBER, fill_opacity=0.95).move_to(
                t_right.get_center() + np.array([rng.uniform(-2.1, -1.1), rng.uniform(-0.95, 0.95), 0])
            )
            for _ in range(14)
        ])
        self.play(FadeIn(r_dots), r_dots.animate.shift(RIGHT * 3.1), run_time=1.5, rate_func=linear)
        self.play(FadeOut(r_dots), run_time=0.4)

        self.at("copying cells should glow")
        ck_r = check_mark(0.50).next_to(tp.right_head, RIGHT, buff=0.14)
        self.play(
            t_right.nuclei[(0, 1)].animate.set_fill(AMBER, opacity=0.98).set_stroke(AMBER, width=3.5),
            t_right.nuclei[(0, 3)].animate.set_fill(AMBER, opacity=0.98).set_stroke(AMBER, width=3.5),
            FadeIn(ck_r),
            run_time=0.9,
        )

        # On 'no glow points to failed': dims to SLATE with CORAL frame
        self.at("no glow points")
        warn_r = RoundedRectangle(corner_radius=0.18, width=tp.right_frame.width + 0.06, height=tp.right_frame.height + 0.06,
                                  stroke_color=CORAL, stroke_width=5.0, fill_opacity=0).move_to(tp.right_frame.get_center())
        fail_lab = T("labeling or detection failure", size=24, color=CORAL, weight=BOLD).next_to(tp.right_frame, DOWN, buff=0.14)
        self.play(
            t_right.nuclei[(0, 1)].animate.set_fill(SLATE, opacity=0.48).set_stroke(SLATE, width=2.2),
            t_right.nuclei[(0, 3)].animate.set_fill(SLATE, opacity=0.48).set_stroke(SLATE, width=2.2),
            Create(warn_r), FadeIn(fail_lab), FadeOut(ck_r),
            run_time=0.9,
        )
        self.finish()


# ------------------------------------------------------------------ S11 Graduate: limits
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        tissue = build_tissue(center=(-2.65, -0.45, 0.0), width=5.6, height=3.4, rows=4, cols=5, seed=42)
        self.add(badge, tag, tissue)

        # Inset 1: DNA repair patch
        in_box = RoundedRectangle(corner_radius=0.18, width=4.6, height=2.6,
                                  stroke_color=CORAL, stroke_width=3.5, fill_color=BG, fill_opacity=0.94).move_to([3.2, 0.15, 0])
        strand = Line([1.35, 0.15, 0], [5.05, 0.15, 0], color=SLATE, stroke_width=9)
        patch = Line([2.9, 0.15, 0], [3.55, 0.15, 0], color=AMBER, stroke_width=9)
        rep_lab = T("repair", size=28, color=CORAL, weight=BOLD).move_to([3.2, -0.75, 0])
        self.play(FadeIn(in_box), Create(strand), run_time=0.45)
        self.play(Create(patch), FadeIn(rep_lab), run_time=0.55)

        # Dying cell that starts copying DNA and fails (clean transition out of repair first)
        self.at("dying cells")
        self.play(FadeOut(strand), FadeOut(patch), FadeOut(rep_lab), run_time=0.35)
        d_cell = RoundedRectangle(corner_radius=0.30, width=2.8, height=1.40,
                                  stroke_color=CORAL, stroke_width=3.5, fill_color=SLATE, fill_opacity=0.20).move_to([3.2, 0.22, 0])
        d_nuc = Ellipse(width=1.85, height=0.90, stroke_color=SLATE, stroke_width=2.2,
                        fill_color=SLATE, fill_opacity=0.35).move_to([3.2, 0.22, 0])
        d_top = Line([2.45, 0.30, 0], [3.95, 0.30, 0], color=SLATE, stroke_width=4.5)
        d_bot = Line([2.45, 0.14, 0], [3.95, 0.14, 0], color=SLATE, stroke_width=4.5)
        d_part = Line([2.75, 0.22, 0], [3.45, 0.22, 0], color=AMBER, stroke_width=5.5)
        d_fail_x = cross_mark(0.55, color=CORAL).move_to([3.78, 0.22, 0])
        d_fail_txt = T("failed", size=22, color=CORAL, weight=BOLD).move_to([3.2, 1.16, 0])
        fail_lab = T("dying cell: failed copying", size=24, color=CORAL, weight=BOLD).move_to([3.2, -0.82, 0])
        self.play(
            FadeIn(d_cell), FadeIn(d_nuc), Create(d_top), Create(d_bot),
            FadeIn(fail_lab),
            run_time=0.65,
        )
        # Brief unzip & partial amber copying attempt, then stalled failure X
        self.play(
            d_top.animate.shift(UP * 0.14),
            d_bot.animate.shift(DOWN * 0.14),
            Create(d_part),
            run_time=0.9,
        )
        self.play(
            FadeIn(d_fail_x),
            FadeIn(d_fail_txt),
            d_cell.animate.set_fill(CORAL, opacity=0.14),
            run_time=0.55,
        )

        # Clear inset cleanly BEFORE showing completed division evidence (neutral WHITE outline)
        self.at("check for division")
        d_all = VGroup(in_box, d_cell, d_nuc, d_top, d_bot, d_part, d_fail_x, d_fail_txt, fail_lab)
        self.play(FadeOut(d_all), run_time=0.35)

        parent_body = RoundedRectangle(corner_radius=0.22, width=1.65, height=1.25,
                                       stroke_color=TEXT, stroke_width=3.5, fill_color=SLATE, fill_opacity=0.18).move_to([3.2, 0.25, 0])
        parent_nuc = Ellipse(width=0.72, height=0.56, stroke_color=AMBER, stroke_width=2.5,
                             fill_color=AMBER, fill_opacity=0.90).move_to([3.2, 0.25, 0])
        div_a_body = RoundedRectangle(corner_radius=0.22, width=1.45, height=1.18,
                                      stroke_color=TEXT, stroke_width=3.5, fill_color=SLATE, fill_opacity=0.18).move_to([2.32, 0.25, 0])
        div_a_nuc = Ellipse(width=0.62, height=0.48, stroke_color=AMBER, stroke_width=2.5,
                            fill_color=AMBER, fill_opacity=0.88).move_to([2.32, 0.25, 0])
        div_b_body = div_a_body.copy().move_to([4.08, 0.25, 0])
        div_b_nuc = div_a_nuc.copy().move_to([4.08, 0.25, 0])
        div_gap = DashedLine([3.2, -0.36, 0], [3.2, 0.86, 0], color=TEXT, stroke_width=2.2, dash_length=0.12)
        div_lab = T("division evidence", size=26, color=TEXT, weight=BOLD).move_to([3.2, -0.85, 0])
        self.play(FadeIn(parent_body), FadeIn(parent_nuc), FadeIn(div_lab), run_time=0.45)
        self.play(
            ReplacementTransform(parent_body, VGroup(div_a_body, div_b_body)),
            ReplacementTransform(parent_nuc, VGroup(div_a_nuc, div_b_nuc)),
            Create(div_gap),
            run_time=0.85,
        )
        div_a = VGroup(div_a_body, div_a_nuc)
        div_b = VGroup(div_b_body, div_b_nuc, div_gap)

        # Starting tags vary -> uneven start meters
        self.at("starting tags vary")
        t1 = ValueTracker(0.95)
        t2 = ValueTracker(0.55)
        m1 = vertical_meter(t1, [2.35, -1.25, 0], height=2.2, width=0.55)
        m2 = vertical_meter(t2, [3.55, -1.25, 0], height=2.2, width=0.55)
        unev_lab = T("uneven start", size=26, color=AMBER, weight=BOLD).move_to([3.25, 1.35, 0])
        self.play(
            FadeOut(div_a), FadeOut(div_b), FadeOut(div_lab),
            FadeIn(m1), FadeIn(m2), FadeIn(unev_lab),
            run_time=0.75,
        )

        # Identity needs a second marker in the same cell
        self.at("identity needs")
        # First: two adjacent cells (AMBER nucleus in one, BLUE cell body in neighbor)
        adj_l = RoundedRectangle(corner_radius=0.18, width=1.45, height=1.35,
                                 stroke_color=SLATE, stroke_width=3, fill_color=SLATE, fill_opacity=0.15).move_to([2.4, 0.2, 0])
        adj_ln = Dot([2.4, 0.2, 0], radius=0.28, color=AMBER)
        adj_r = RoundedRectangle(corner_radius=0.18, width=1.45, height=1.35,
                                 stroke_color=BLUE_ID, stroke_width=3, fill_color=BLUE_ID, fill_opacity=0.55).move_to([4.05, 0.2, 0])
        adj_rn = Dot([4.05, 0.2, 0], radius=0.28, color=SLATE)
        bad = cross_mark(0.55).move_to([3.22, -0.95, 0])
        bad_lab = T("neighbors don't count", size=24, color=CORAL, weight=BOLD).next_to(bad, DOWN, buff=0.12)
        self.play(
            FadeOut(m1), FadeOut(m2), FadeOut(unev_lab),
            FadeIn(VGroup(adj_l, adj_ln, adj_r, adj_rn, bad, bad_lab)),
            run_time=0.75,
        )

        self.at("same cell")
        same_b = RoundedRectangle(corner_radius=0.22, width=1.75, height=1.50,
                                  stroke_color=BLUE_ID, stroke_width=3.5, fill_color=BLUE_ID, fill_opacity=0.60).move_to([3.22, 0.2, 0])
        same_n = Dot([3.22, 0.2, 0], radius=0.33, color=AMBER)
        good = check_mark(0.55).move_to([3.22, -0.95, 0])
        good_lab = T("same cell", size=26, color=CHECK, weight=BOLD).next_to(good, DOWN, buff=0.12)
        self.play(
            FadeOut(VGroup(adj_l, adj_ln, adj_r, adj_rn, bad, bad_lab)),
            FadeIn(VGroup(same_b, same_n, good, good_lab)),
            run_time=0.75,
        )
        self.finish()


# ------------------------------------------------------------------ S12 Graduate: enabled
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        tissue = build_tissue(center=(-2.5, -0.45, 0.0), width=5.6, height=3.4, rows=4, cols=5,
                              tagged_map={(0, 1): 1.0, (1, 2): 0.7, (2, 3): 0.9}, seed=42)
        self.add(badge, tag, tissue)

        self.play(tissue.animate.scale(0.62).move_to([-4.35, -0.55, 0]), run_time=0.8)

        # Icon 1: inside-out brain layers (early pulse deep, late pulse superficial)
        self.at("inside out")
        s_early = VGroup(*[
            Rectangle(width=0.95, height=0.26, stroke_color=BG, stroke_width=1.5,
                      fill_color=AMBER if i == 0 else SLATE, fill_opacity=0.9)
            for i in range(4)
        ]).arrange(UP, buff=0.04).move_to([-0.95, 0.3, 0])
        s_late = VGroup(*[
            Rectangle(width=0.95, height=0.26, stroke_color=BG, stroke_width=1.5,
                      fill_color=AMBER if i == 3 else SLATE, fill_opacity=0.9)
            for i in range(4)
        ]).arrange(UP, buff=0.04).move_to([0.20, 0.3, 0])
        el_l = T("early", size=22, color=TEXT).next_to(s_early, UP, buff=0.08)
        el_r = T("late", size=22, color=TEXT).next_to(s_late, UP, buff=0.08)
        l1 = T("inside-out\nlayers", size=24, color=TEXT).move_to([-0.38, -0.82, 0])
        t1 = T("radioactive\nthymidine", size=22, color=TEXT).move_to([-0.38, -1.62, 0])
        self.play(FadeIn(VGroup(s_early, s_late, el_l, el_r, l1, t1), shift=UP * 0.2), run_time=0.7)

        # Icon 2: adult neurogenesis (curved progenitor arc + AMBER & BLUE_ID new cell)
        self.at("adult neurogenesis")
        arc = Arc(radius=0.85, start_angle=PI * 0.15, angle=PI * 0.7, stroke_color=SLATE, stroke_width=8).move_to([2.45, 0.28, 0])
        new_body = Circle(radius=0.24, stroke_color=BLUE_ID, stroke_width=3, fill_color=BLUE_ID, fill_opacity=0.65).move_to([2.45, 0.58, 0])
        new_nuc = Dot([2.45, 0.58, 0], radius=0.11, color=AMBER)
        l2 = T("adult\nneurogenesis", size=24, color=TEXT).move_to([2.45, -0.82, 0])
        t2 = T("radioactive\nthymidine", size=22, color=TEXT).move_to([2.45, -1.62, 0])
        self.play(FadeIn(VGroup(arc, new_body, new_nuc, l2, t2), shift=UP * 0.2), run_time=0.7)

        # Icon 3: speed vs fate (branching clone diagram)
        self.at("separate division")
        root = Dot([5.05, 0.85, 0], radius=0.12, color=AMBER)
        br_l = Line([5.05, 0.85, 0], [4.55, 0.05, 0], color=TEXT, stroke_width=3)
        br_r = Line([5.05, 0.85, 0], [5.55, 0.05, 0], color=TEXT, stroke_width=3)
        d_l = Dot([4.55, 0.05, 0], radius=0.12, color=AMBER)
        d_r = Dot([5.55, 0.05, 0], radius=0.12, color=BLUE_ID)
        l3 = T("speed vs.\nfate", size=24, color=TEXT).move_to([5.05, -0.82, 0])
        t3 = T("EdU", size=22, color=AMBER).move_to([5.05, -1.52, 0])
        self.play(FadeIn(VGroup(root, br_l, br_r, d_l, d_r, l3, t3), shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S13 Close
class S13Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tissue = build_tissue(center=(3.65, -0.35, 0.0), width=4.8, height=3.8, rows=4, cols=5,
                              tagged_map={(0, 1): 1.0, (1, 2): 0.55, (2, 1): 1.0, (2, 3): 0.28}, seed=42)
        tag = scope_tag("schematic")
        lad = HopLadder(
            [{"level": lv} for lv in LEVEL_NAMES],
            here=3, x=-5.65, y_bottom=-2.45, spacing=1.32, text_w=5.55, hex_h=0.68,
            level_size=22, title_size=24, note_size=22,
        )
        self.add(badge, tissue, tag)
        self.play(ReplacementTransform(badge, lad), run_time=0.38)

        # Single-word cues from TASK.md
        cues = ["a", "tag", "newly", "dna"]
        for i, cue in enumerate(cues):
            self.at(cue)
            row_mob = lad.fill(i, RUNG_TITLES[i])
            self.play(FadeIn(row_mob, shift=RIGHT * 0.15), run_time=0.34)

        self.finish()


# ------------------------------------------------------------------ S14 End
class S14End(EndCard):
    LINE = "A brief tag in newly copied DNA estimates when a cell was born."
