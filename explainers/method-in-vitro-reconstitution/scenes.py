"""
COLOUR MAP (one colour per concept for the entire film):
- WARM_GRAY (#B8B0A4) : starting material (dots; the only thing that becomes product)
- TEAL      (#3FB8C0) : supplies / energy molecules (diamonds)
- PURPLE    (#A97BFF) : the protein we test (rounded capsule)
- BLUE      (#4B9EFF) : its working partners (rounded bracket / wedge)
- GOLD      (#D4A843) : product (gold dots & bulk liquid gold tint) + active ladder rung + questions
- TEXT      (#E8EAF0) : background cell molecules (small unfilled white outlines) & labels
- SLATE     (#64748B) : cell boundary (intact membrane outline)
- CORAL     (#FF7A59) : caution / ambiguous control outline (s12)
- NEUTRAL   (#9EA7B6) : neutral schematic apparatus (tube glass, flashlight, beads, stock vials, career/enabled icons)

ONE WORLD, CARRIED:
A large schematic cell (slate boundary holding warm-gray starting dots, teal supply diamonds,
purple protein, blue working partners, and unfilled white-outline background molecules) opens
into a schematic test tube whose liquid tint deepens smoothly to gold as a single ValueTracker
advances the conversion of warm-gray starting material into gold product beside the purple+blue pair.
The corner hop ladder tracks the level from Grade 7 to Graduate and expands into the closing HopLadder.

SCENE PLAN (what changes on screen & what drives it):
- s00_g7_hook       : Large schematic cell; warm-gray dots move to purple+blue and become gold dots (computed paths, fixed seed); camera zooms toward working pair on question.
- s01_title         : Standard TitleCard ("Cell-free Extracts and Reconstitution").
- s02_g7_analogy    : Released molecules flow from cell into tube leaving slate boundary behind; neutral schematic flashlight circuit loses its case (stays lit), loses battery (dark), regains battery (lit).
- s03_hs_extract    : Hex hops G7->HS; cells inside tube rupture into fragments; intact cells/debris exit to discard; stock vials pour warm-gray dots & teal diamonds; product gold dots form beside purple+blue.
- s04_hs_fractions  : Fresh extract passes through separation column into two fraction tubes (purple vs blue); neither makes gold alone; reserved portions mix in one tube and gold product accumulates.
- s05_hs_uses       : Extract tube held at left; three neutral schematic icons pop in one per clause (biochemist, pharmacologist, biotechnology engineer) and clear together.
- s06_col_readout   : Hex hops HS->College; magnified inset converts gray dots to gold; one ValueTracker drives both product dot count and bulk liquid gold tint; matching tube & ticking unnumbered stopwatch appear.
- s07_col_predict   : Three equal-volume colorless tubes (Original, Protein removed, Protein returned); neutral binder beads lift purple protein out of middle & right; purified purple returns to right; gray stock vial poised above; question shown.
- s08_pause         : PredictPause (4.5 s) holding the exact end state of s07 with countdown ring.
- s09_col_needed    : Equal gray drops enter all three tubes simultaneously as stopwatch runs; Original & Protein returned deepen to gold while Protein removed stays colorless; empty purple slot highlighted then right purple pulsed; 'needed' label appears.
- s10_col_enough    : Three tubes clear; clean tube grows; purified purple, blue, gray, teal vessels pour in and clear; no extract or white outlines; gold product forms and tints liquid; labeled 'reconstitution' then 'enough'.
- s11_grad_controls : Hex hops College->Grad; Original & Protein removed return beside fresh Removal control; uncoated beads dip and lift leaving purple behind; stopwatch runs; expected gold outcome shown, then dashed 'treatment may interfere' alternative.
- s12_grad_limit    : Magnified inset checks residual intact cells; extract gold tube compared to intact-cell upper-estimate tube (stays pale) with dashed coral 'extract result ambiguous' alternative; clears to tube vs. opening cell & living-cell perturbation pair with open '?'.
- s13_grad_enabled  : Gold tube at left; three neutral schematic icons pop in one per clause (fermentation flask, RNA triplet/peptide strip, ubiquitin-tagged protein) and fade together.
- s14_close         : Corner badge expands into full HopLadder (here=3), filling all 4 rungs bottom-to-top on cues; reconstituted tube converts gray to gold with purple pulse; opening cell at right keeps '?' by purple.
- s15_end           : Standard EndCard with take-home line verbatim.

NOTES:
- TASK.md ladder rule overrides the earlier s00 visual note: NO level badge on s00_g7_hook, s01_title, s08_pause, or s15_end.
- No decorative ambient motion or filler particles; every moving mark is a molecule, bead, clock hand, or transition tied to the narration.
"""

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# Concept colours
WARM_GRAY = "#B8B0A4"   # starting material
SUPPLY = TEAL           # #3FB8C0 supplies / energy
PROT_A = "#A97BFF"      # purple: protein we test
PARTNER = "#4B9EFF"     # blue: working partners
PRODUCT = GOLD          # #D4A843 product & tint
BG_MOL = TEXT           # #E8EAF0 unfilled white outlines
MEMBRANE = "#64748B"    # slate cell boundary
CAUTION = "#FF7A59"     # coral caution outline
NEUTRAL = "#9EA7B6"     # apparatus, glass, beads, icons

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Test parts outside the cell",
    "Separate and recombine the parts",
    "Find what's needed and enough",
    "Check controls and test cells",
]

# Fixed corner safe positions
BADGE_X = -5.85
BADGE_Y0 = 2.02
BADGE_STEP = 0.40
BADGE_HALF = 0.21
BADGE_HEX_H = 0.34


# ------------------------------------------------------------------ shared helpers
def schematic_tag(text="schematic"):
    t = T(text, size=22, color=TEXT)
    t.move_to([FRAME_X - 0.15 - t.width / 2, -FRAME_Y + 0.28 + t.height / 2, 0])
    return t


def start_dot(r=0.09):
    return Dot(radius=r, color=WARM_GRAY, stroke_width=0)


def prod_dot(r=0.09):
    return Dot(radius=r, color=PRODUCT, stroke_width=0)


def supply_diamond(s=0.14):
    d = Square(side_length=s, color=SUPPLY, fill_color=SUPPLY, fill_opacity=0.95, stroke_width=0)
    return d.rotate(PI / 4)


def bg_outline_mol(r=0.075):
    return Circle(radius=r, color=BG_MOL, stroke_width=1.8, fill_opacity=0.0)


def purple_protein(scale=1.0):
    """Distinct capsule shape for the protein we test."""
    body = RoundedRectangle(
        corner_radius=0.13 * scale,
        width=0.46 * scale,
        height=0.28 * scale,
        stroke_color=PROT_A,
        stroke_width=2.5,
        fill_color=PROT_A,
        fill_opacity=0.88,
    )
    notch = Arc(radius=0.08 * scale, start_angle=-PI / 2, angle=PI, stroke_color=TEXT, stroke_width=2.0)
    notch.move_to(body.get_right() + LEFT * 0.08 * scale)
    g = VGroup(body, notch)
    g.layout_ok = True
    return g


def blue_partner(scale=1.0):
    """Distinct rounded wedge/bracket shape for the working partner."""
    body = RoundedRectangle(
        corner_radius=0.11 * scale,
        width=0.34 * scale,
        height=0.46 * scale,
        stroke_color=PARTNER,
        stroke_width=2.5,
        fill_color=PARTNER,
        fill_opacity=0.85,
    )
    dent = Line(
        body.get_left() + UP * 0.09 * scale + RIGHT * 0.05 * scale,
        body.get_left() + DOWN * 0.09 * scale + RIGHT * 0.05 * scale,
        color=TEXT,
        stroke_width=2.0,
    )
    g = VGroup(body, dent)
    g.layout_ok = True
    return g


def make_tube(center=(0, -0.1, 0), w=1.7, h=3.2, fill_frac=0.72, tint_opacity=0.0):
    """Schematic test tube: glass outline, liquid column, meniscus, and top rim."""
    cx, cy = center[0], center[1]
    bottom_y = cy - h / 2
    top_y = cy + h / 2
    liq_h = h * fill_frac
    liq_top = bottom_y + liq_h
    r = w / 2

    # Build clean U-shaped tube glass (straight vertical walls + exact semicircle bottom)
    arc_pts = [
        [cx + r * np.cos(a), bottom_y + r + r * np.sin(a), 0]
        for a in np.linspace(PI, 2 * PI, 28)
    ]
    glass = VMobject(stroke_color=NEUTRAL, stroke_width=4.5, fill_opacity=0.0)
    glass.set_points_as_corners([[cx - r, top_y, 0]] + arc_pts + [[cx + r, top_y, 0]])

    rim = Line([cx - r - 0.14, top_y, 0], [cx + r + 0.14, top_y, 0], color=NEUTRAL, stroke_width=5.5)
    rim.set_cap_style(CapStyleType.ROUND)

    # Liquid fill clipped to tube bottom
    liq_arc = [
        [cx + (r - 0.04) * np.cos(a), bottom_y + r + (r - 0.04) * np.sin(a), 0]
        for a in np.linspace(PI, 2 * PI, 24)
    ]
    liq_pts = [[cx - r + 0.04, liq_top, 0]] + liq_arc + [[cx + r - 0.04, liq_top, 0]]
    liquid = Polygon(*liq_pts, stroke_width=0, fill_color=PRODUCT, fill_opacity=tint_opacity)
    base_liquid = Polygon(*liq_pts, stroke_width=0, fill_color="#2A364C", fill_opacity=0.80)
    meniscus = Line(
        [cx - r + 0.05, liq_top, 0],
        [cx + r - 0.05, liq_top, 0],
        color=NEUTRAL,
        stroke_width=2.6,
    )

    g = VGroup(base_liquid, liquid, meniscus, glass, rim)
    g.base_liquid = base_liquid
    g.liquid = liquid
    g.meniscus = meniscus
    g.glass = glass
    g.rim = rim
    g.cx = cx
    g.bottom_y = bottom_y
    g.top_y = top_y
    g.liq_top = liq_top
    g.w = w
    g.h = h
    g.inner_box = (cx - r + 0.2, cx + r - 0.2, bottom_y + r * 0.55, liq_top - 0.2)
    return g


def make_cell(center=(0, -0.1, 0), rx=2.6, ry=2.0, seed=7, n_gray=8, n_teal=5, n_bg=10,
              include_purple=True, include_blue=True):
    """Schematic cell with slate boundary and seeded molecules."""
    rng = np.random.default_rng(seed)
    cx, cy = center[0], center[1]
    angles = np.linspace(0, TAU, 36, endpoint=False)
    wobble = 1.0 + 0.05 * np.sin(3 * angles + 0.4) + 0.03 * np.cos(5 * angles - 0.2)
    pts = [[cx + rx * wobble[i] * np.cos(a), cy + ry * wobble[i] * np.sin(a), 0] for i, a in enumerate(angles)]
    mem = Polygon(*pts, stroke_color=MEMBRANE, stroke_width=6.0, fill_color="#202B3F", fill_opacity=0.86)
    mem.round_corners(radius=0.05)

    def rand_pt(scale_r=0.74):
        for _ in range(40):
            u, v = rng.uniform(-1, 1), rng.uniform(-1, 1)
            if u * u + v * v <= scale_r * scale_r:
                return np.array([cx + u * rx, cy + v * ry, 0.0])
        return np.array([cx, cy, 0.0])

    bgs = VGroup(*[bg_outline_mol(0.075).move_to(rand_pt(0.80)) for _ in range(n_bg)])
    grays = VGroup(*[start_dot(0.095).move_to(rand_pt(0.68)) for _ in range(n_gray)])
    teals = VGroup(*[supply_diamond(0.15).move_to(rand_pt(0.70)) for _ in range(n_teal)])
    parts = VGroup()
    prot = purple_protein(1.0).move_to([cx - 0.38, cy + 0.08, 0]) if include_purple else VGroup()
    part = blue_partner(1.0).move_to([cx + 0.16, cy + 0.05, 0]) if include_blue else VGroup()
    if include_purple:
        parts.add(prot)
    if include_blue:
        parts.add(part)

    g = VGroup(mem, bgs, grays, teals, parts)
    g.mem = mem
    g.bgs = bgs
    g.grays = grays
    g.teals = teals
    g.prot = prot
    g.part = part
    g.cx, g.cy, g.rx, g.ry = cx, cy, rx, ry
    return g


def make_stopwatch(center=(4.7, 1.3, 0), r=0.45):
    """Unnumbered schematic stopwatch driven by an angle ValueTracker."""
    c = np.array([center[0], center[1], 0.0])
    body = Circle(radius=r, stroke_color=NEUTRAL, stroke_width=3.2, fill_color="#141923", fill_opacity=0.85).move_to(c)
    crown = RoundedRectangle(corner_radius=0.04, width=0.22, height=0.12, stroke_color=NEUTRAL,
                             stroke_width=2.5, fill_color=NEUTRAL, fill_opacity=0.8).next_to(body, UP, buff=0.02)
    ticks = VGroup(*[
        Line(
            c + (r - 0.11) * np.array([np.cos(a), np.sin(a), 0]),
            c + (r - 0.02) * np.array([np.cos(a), np.sin(a), 0]),
            stroke_color=TEXT,
            stroke_width=2.2,
        )
        for a in np.linspace(0, TAU, 12, endpoint=False)
    ])
    angle = ValueTracker(0.0)
    hand = always_redraw(lambda: Line(
        c,
        c + (r - 0.12) * np.array([np.cos(PI / 2 - angle.get_value()), np.sin(PI / 2 - angle.get_value()), 0]),
        stroke_color=GOLD,
        stroke_width=3.5,
    ))
    hub = Dot(c, radius=0.045, color=TEXT)
    g = VGroup(body, crown, ticks, hand, hub)
    g.angle = angle
    g.layout_ok = True
    return g


def make_vial(center=(0, 0, 0), color=WARM_GRAY, w=0.58, h=0.82, label_text=None):
    c = np.array([center[0], center[1], 0.0])
    body = RoundedRectangle(corner_radius=0.08, width=w, height=h, stroke_color=NEUTRAL,
                            stroke_width=2.6, fill_color=color, fill_opacity=0.45).move_to(c)
    neck = Rectangle(width=w * 0.56, height=0.16, stroke_color=NEUTRAL, stroke_width=2.4,
                     fill_color=color, fill_opacity=0.25).next_to(body, UP, buff=0)
    g = VGroup(body, neck)
    if label_text:
        lab = T(label_text, size=22, color=color).next_to(body, DOWN, buff=0.10)
        g.add(lab)
        g.lab = lab
    g.body = body
    return g


def make_bead_stick(x=0.0, y_top=2.2, n_beads=4, coated=True):
    """Neutral binder bead column on a thin stem."""
    stem = Line([x, y_top, 0], [x, y_top - 0.9, 0], color=NEUTRAL, stroke_width=2.6)
    beads = VGroup()
    for i in range(n_beads):
        ox = (-0.16 if i % 2 == 0 else 0.16)
        oy = y_top - 0.95 - i * 0.22
        b = Circle(radius=0.11, stroke_color=NEUTRAL, stroke_width=2.2, fill_color=NEUTRAL, fill_opacity=0.72).move_to([x + ox, oy, 0])
        beads.add(b)
        if coated:
            # Tiny neutral Y-binder stub (not a molecular structure)
            stub = Line(b.get_center() + (LEFT if ox < 0 else RIGHT) * 0.11,
                        b.get_center() + (LEFT if ox < 0 else RIGHT) * 0.20,
                        color=TEXT, stroke_width=2.0)
            beads.add(stub)
    g = VGroup(stem, beads)
    g.layout_ok = True
    return g


def level_badge(level_index):
    """Standard mini hop ladder in the top-left corner (x in -6.3..-3.6, y in 1.7..3.5)."""
    y_bot = BADGE_Y0
    y_top = y_bot + 3 * BADGE_STEP
    rails = VGroup(*[
        Line([BADGE_X + s * BADGE_HALF, y_bot - 0.12, 0], [BADGE_X + s * BADGE_HALF, y_top + 0.30, 0],
             color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([BADGE_X - BADGE_HALF, y_bot + i * BADGE_STEP, 0], [BADGE_X + BADGE_HALF, y_bot + i * BADGE_STEP, 0],
             color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    gold_rung = Line(
        [BADGE_X - BADGE_HALF * 0.85, y_bot + level_index * BADGE_STEP, 0],
        [BADGE_X + BADGE_HALF * 0.85, y_bot + level_index * BADGE_STEP, 0],
        color=GOLD, stroke_width=5.0,
    )
    hexm = hex_mascot(BADGE_HEX_H)
    hexm.move_to([BADGE_X, y_bot + level_index * BADGE_STEP + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True
    gold_rung.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([BADGE_X + BADGE_HALF + 0.20, y_bot + 1.5 * BADGE_STEP, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_rung, hexm, label)
    g.rails = rails
    g.rungs = rungs
    g.gold_rung = gold_rung
    g.hex = hexm
    g.label = label
    g.level_index = level_index
    return g


def badge_hop(scene, badge, new_index, run_time=0.55):
    """Hex hops up one rung with gold rung moving and level name swapping cleanly (no overlap)."""
    y_new = BADGE_Y0 + new_index * BADGE_STEP
    new_stand = np.array([BADGE_X, y_new + badge.hex.height / 2 + 0.03, 0.0])
    new_label = T(LEVEL_NAMES[new_index], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([BADGE_X + BADGE_HALF + 0.20, BADGE_Y0 + 1.5 * BADGE_STEP, 0], aligned_edge=LEFT)
    old_label = badge.label
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(new_stand),
        badge.gold_rung.animate.move_to([BADGE_X, y_new, 0]),
        FadeOut(old_label),
        run_time=run_time * 0.65,
        rate_func=smooth,
    )
    scene.remove(old_label)
    badge.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = new_index
    scene.play(
        FadeIn(new_label),
        badge.animate.scale(1.12),
        rate_func=there_and_back,
        run_time=0.35,
    )
    new_label.set_opacity(1.0)


def attach_solution_drift(contents, inner_box, seed=99):
    """Computed thermal drift for dissolved molecules inside a tube's liquid box."""
    rng = np.random.default_rng(seed)
    x0, x1, y0, y1 = inner_box
    mols = [*contents.bgs, *contents.grays, *contents.teals, *contents.golds]
    vels = [np.array([rng.uniform(-0.22, 0.22), rng.uniform(-0.18, 0.18), 0.0]) for _ in mols]

    def step(m, dt):
        for d, v in zip(mols, vels):
            p = d.get_center() + v * dt
            if p[0] < x0 + 0.08 or p[0] > x1 - 0.08:
                v[0] *= -1
            if p[1] < y0 + 0.08 or p[1] > y1 - 0.08:
                v[1] *= -1
            d.move_to(d.get_center() + v * dt)

    contents.add_updater(step)
    return step


def add_tube_molecules(tube, seed=11, n_gray=5, n_teal=3, n_bg=5, n_gold=0,
                       has_purple=True, has_blue=True, purple_pos=None, blue_pos=None, scale=0.78):
    """Populate a tube's inner liquid box deterministically."""
    rng = np.random.default_rng(seed)
    x0, x1, y0, y1 = tube.inner_box
    cx = (x0 + x1) / 2
    cy = (y0 + y1) / 2

    def rp():
        return np.array([rng.uniform(x0, x1), rng.uniform(y0, y1), 0.0])

    bgs = VGroup(*[bg_outline_mol(0.062).move_to(rp()) for _ in range(n_bg)])
    grays = VGroup(*[start_dot(0.078).move_to(rp()) for _ in range(n_gray)])
    teals = VGroup(*[supply_diamond(0.12).move_to(rp()) for _ in range(n_teal)])
    golds = VGroup(*[prod_dot(0.078).move_to(rp()) for _ in range(n_gold)])
    pp = purple_pos if purple_pos is not None else [cx - 0.22 * scale, cy + 0.08, 0]
    bp = blue_pos if blue_pos is not None else [cx + 0.18 * scale, cy + 0.05, 0]
    prot = purple_protein(scale).move_to(pp) if has_purple else VGroup()
    part = blue_partner(scale).move_to(bp) if has_blue else VGroup()

    contents = VGroup(bgs, grays, teals, golds, prot, part)
    contents.bgs = bgs
    contents.grays = grays
    contents.teals = teals
    contents.golds = golds
    contents.prot = prot
    contents.part = part
    return contents


def build_three_tubes(seed=42, has_middle_purple=False, returned_purple=True, gray_present=False,
                      gold_left=0.0, gold_mid=0.0, gold_right=0.0, show_labels=True):
    """Consistent 3-tube layout shared by s07_col_predict, s08_pause, s09_col_needed."""
    xs = [-3.25, 0.0, 3.25]
    titles = ["Original", "Protein removed", "Protein returned"]
    tubes = VGroup()
    labels = VGroup()
    contents = []
    specs = [
        (True, gold_left, seed + 1),
        (has_middle_purple, gold_mid, seed + 2),
        (returned_purple, gold_right, seed + 3),
    ]
    for x, ttl, (hp, gf, sd) in zip(xs, titles, specs):
        t = make_tube(center=(x, -0.45, 0), w=1.55, h=2.85, fill_frac=0.70, tint_opacity=gf * 0.58)
        n_gr = 5 if (gray_present and gf == 0.0) else (2 if gray_present else 0)
        n_go = int(round(gf * 7))
        c = add_tube_molecules(
            t, seed=sd, n_gray=n_gr, n_teal=3, n_bg=4, n_gold=n_go,
            has_purple=hp, has_blue=True, scale=0.72,
        )
        tubes.add(t)
        contents.append(c)
        if show_labels:
            lab = T(ttl, size=26, color=TEXT, weight=BOLD).next_to(t, DOWN, buff=0.18)
            labels.add(lab)
    g = VGroup(tubes, *contents, labels)
    g.tubes = tubes
    g.contents = contents
    g.labels = labels
    g.xs = xs
    return g


# ------------------------------------------------------------------ scenes
class S00G7Hook(SpokenScene):
    def construct(self):
        cell = make_cell(center=(0.0, 0.0, 0), rx=3.1, ry=2.25, seed=7, n_gray=9, n_teal=5, n_bg=12)
        tag = schematic_tag()
        self.add(cell, tag)

        # Gentle computed motion inside the cell while narration starts
        rng = np.random.default_rng(17)
        bg_vels = [np.array([rng.uniform(-0.22, 0.22), rng.uniform(-0.18, 0.18), 0]) for _ in cell.bgs]
        teal_vels = [np.array([rng.uniform(-0.18, 0.18), rng.uniform(-0.16, 0.16), 0]) for _ in cell.teals]

        def drift_mols(m, dt):
            for d, v in zip(cell.bgs, bg_vels):
                p = d.get_center() + v * dt
                if ((p[0] - cell.cx) / (cell.rx * 0.82)) ** 2 + ((p[1] - cell.cy) / (cell.ry * 0.82)) ** 2 > 1:
                    v *= -1
                d.move_to(d.get_center() + v * dt)
            for d, v in zip(cell.teals, teal_vels):
                p = d.get_center() + v * dt
                if ((p[0] - cell.cx) / (cell.rx * 0.78)) ** 2 + ((p[1] - cell.cy) / (cell.ry * 0.78)) ** 2 > 1:
                    v *= -1
                d.move_to(d.get_center() + v * dt)

        cell.add_updater(drift_mols)

        self.at("tiny parts")
        self.play(cell.prot.animate.shift(RIGHT * 0.10), cell.part.animate.shift(LEFT * 0.10), run_time=0.7)

        # Convert warm gray dots to gold beside purple+blue
        self.at("make new molecules")
        meet = (cell.prot.get_center() + cell.part.get_center()) / 2 + DOWN * 0.18
        chosen = list(cell.grays[:4])
        for i, gd in enumerate(chosen):
            off = np.array([(i - 1.5) * 0.24, -0.35 - (i % 2) * 0.22, 0])
            self.play(gd.animate.move_to(meet + UP * 0.05), run_time=0.22)
            self.play(gd.animate.set_color(PRODUCT).move_to(meet + off), run_time=0.22)

        self.at("which parts")
        cell.remove_updater(drift_mols)
        self.play(
            cell.animate.scale(1.06).shift(LEFT * 1.95),
            run_time=0.75,
        )
        q = T("Which parts\nare needed?", size=38, color=GOLD, weight=BOLD, line_spacing=0.95)
        q.next_to(cell.mem, RIGHT, buff=0.45)
        self.play(FadeIn(q, shift=UP * 0.12), run_time=0.45)
        self.play(q.animate.scale(1.06), rate_func=there_and_back, run_time=0.55)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Cell-free Extracts and Reconstitution"

    def construct(self):
        brand = T(SITE_NAME, size=22, color=TEAL, weight=BOLD).set_opacity(0.9)
        brand.layout_ok = True
        lesson = T(self.LESSON.upper(), size=22, color=GREY)
        title = T(self.TITLE, size=54, font=TITLE_FONT)
        fit(title, max_w=11.5)
        rule = Line(LEFT * 1.2, RIGHT * 1.2, color=GOLD, stroke_width=4)
        g = VGroup(brand, lesson, title, rule).arrange(DOWN, buff=0.32)
        self.add(g)
        self.play(GrowFromCenter(rule), run_time=self.beat(0.2))
        self.wait(self.beat(0.8))
        self.finish()


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        cell = make_cell(center=(-3.55, -0.35, 0), rx=1.85, ry=1.45, seed=21, n_gray=5, n_teal=3, n_bg=6)
        tube = make_tube(center=(0.6, -0.35, 0), w=1.75, h=3.0, fill_frac=0.72, tint_opacity=0.0)
        self.add(badge, cell, tube)

        self.at("separate cell parts")
        # Move released molecules into the tube while slate cell boundary stays behind
        tx0, tx1, ty0, ty1 = tube.inner_box
        t_cx, t_cy = (tx0 + tx1) / 2, (ty0 + ty1) / 2
        self.play(
            cell.prot.animate.move_to([t_cx - 0.22, t_cy + 0.12, 0]).scale(0.82),
            cell.part.animate.move_to([t_cx + 0.22, t_cy + 0.10, 0]).scale(0.82),
            cell.grays.animate.move_to([t_cx, t_cy - 0.45, 0]).scale(0.65),
            cell.teals.animate.move_to([t_cx, t_cy + 0.55, 0]).scale(0.65),
            cell.bgs.animate.move_to([t_cx + 0.1, t_cy - 0.15, 0]).scale(0.60),
            run_time=1.8,
        )
        tube_contents = VGroup(cell.prot, cell.part, cell.grays, cell.teals, cell.bgs)
        cell_shell = cell.mem

        self.at("rebuild a process")
        self.play(
            cell_shell.animate.set_opacity(0.35),
            tube.animate.shift(LEFT * 3.15),
            tube_contents.animate.shift(LEFT * 3.15),
            run_time=1.0,
        )
        self.play(FadeOut(cell_shell), run_time=0.4)

        # Schematic flashlight circuit at right (neutral colors, no hands)
        self.at("flashlight")
        fx, fy = 2.6, -0.35
        case = RoundedRectangle(corner_radius=0.22, width=4.6, height=1.75, stroke_color=NEUTRAL,
                                stroke_width=4.0, fill_color="#252B38", fill_opacity=0.68).move_to([fx, fy, 0])
        case_lab = T("case", size=24, color=NEUTRAL).next_to(case, UP, buff=0.14)

        # Inner circuit: battery, wires, bulb
        bat = VGroup(
            RoundedRectangle(corner_radius=0.06, width=1.15, height=0.62, stroke_color=TEXT, stroke_width=2.6,
                             fill_color=NEUTRAL, fill_opacity=0.45),
            Rectangle(width=0.10, height=0.26, stroke_color=TEXT, stroke_width=2.0, fill_color=TEXT, fill_opacity=0.8),
        )
        bat[1].next_to(bat[0], RIGHT, buff=0)
        bat.move_to([fx - 0.85, fy, 0])
        bat_lab = T("battery", size=24, color=TEXT, weight=BOLD).move_to([fx - 0.85, fy - 0.96, 0])

        bulb_c = np.array([fx + 1.45, fy, 0.0])
        bulb = Circle(radius=0.42, stroke_color=TEXT, stroke_width=2.8, fill_color=GOLD, fill_opacity=0.72).move_to(bulb_c)
        rays = VGroup(*[
            Line(
                bulb_c + 0.52 * np.array([np.cos(a), np.sin(a), 0]),
                bulb_c + 0.80 * np.array([np.cos(a), np.sin(a), 0]),
                color=GOLD, stroke_width=3.2,
            )
            for a in np.linspace(-PI / 2 + 0.25, PI / 2 - 0.25, 5)
        ])
        wires = VGroup(
            Line([fx - 0.22, fy, 0], [fx + 1.03, fy, 0], color=TEXT, stroke_width=3.0),
            Line([fx + 1.45, fy - 0.42, 0], [fx + 1.45, fy - 0.68, 0], color=TEXT, stroke_width=3.0),
            Line([fx + 1.45, fy - 0.68, 0], [fx - 1.72, fy - 0.68, 0], color=TEXT, stroke_width=3.0),
            Line([fx - 1.72, fy - 0.68, 0], [fx - 1.72, fy, 0], color=TEXT, stroke_width=3.0),
            Line([fx - 1.72, fy, 0], [fx - 1.43, fy, 0], color=TEXT, stroke_width=3.0),
        )
        circuit = VGroup(wires, bat, bulb, rays)
        self.play(FadeIn(circuit), FadeIn(case), FadeIn(case_lab), run_time=0.8)

        self.at("case off")
        self.play(VGroup(case, case_lab).animate.shift(UP * 1.95), FadeIn(bat_lab), run_time=0.9)

        self.at("still lights")
        self.play(bulb.animate.set_fill(GOLD, opacity=0.90), FadeIn(rays), run_time=0.4)
        self.play(rays.animate.scale(1.12), rate_func=there_and_back, run_time=0.5)

        self.at("remove the battery")
        self.play(
            VGroup(bat, bat_lab).animate.shift(DOWN * 1.45),
            bulb.animate.set_fill("#2A303C", opacity=0.55),
            FadeOut(rays),
            run_time=0.95,
        )

        self.at("put it back")
        self.play(
            VGroup(bat, bat_lab).animate.shift(UP * 1.45),
            bulb.animate.set_fill(GOLD, opacity=0.90),
            FadeIn(rays),
            run_time=0.95,
        )
        self.play(rays.animate.scale(1.10), rate_func=there_and_back, run_time=0.45)

        # Clear flashlight before High school, grow tube toward center
        self.play(
            FadeOut(VGroup(case, case_lab, circuit, bat_lab)),
            VGroup(tube, tube_contents).animate.move_to([0.0, -0.30, 0]).scale(1.12),
            run_time=0.9,
        )
        self.finish()


class S03HsExtract(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tube = make_tube(center=(0.0, -0.35, 0), w=2.2, h=3.45, fill_frac=0.72, tint_opacity=0.0)
        tag = schematic_tag()
        self.add(badge, tube, tag)

        # Schematic cells inside the tube before rupture
        c1 = make_cell(center=(-0.42, -0.65, 0), rx=0.48, ry=0.38, seed=31, n_gray=0, n_teal=0, n_bg=2,
                       include_purple=True, include_blue=False)
        c2 = make_cell(center=(0.42, -0.95, 0), rx=0.46, ry=0.36, seed=32, n_gray=0, n_teal=0, n_bg=2,
                       include_purple=False, include_blue=True)
        c3 = make_cell(center=(0.0, -0.15, 0), rx=0.44, ry=0.34, seed=33, n_gray=0, n_teal=0, n_bg=2,
                       include_purple=False, include_blue=False)
        c1.prot.scale(0.65)
        c2.part.scale(0.65)
        self.add(c1, c2, c3)

        self.at("break cells open")
        badge_hop(self, badge, 1)
        # Rupture c1 and c2; c3 stays intact for the separation step
        debris1 = DashedVMobject(c1.mem.copy().set_stroke(MEMBRANE, 3.0), num_dashes=10)
        debris2 = DashedVMobject(c2.mem.copy().set_stroke(MEMBRANE, 3.0), num_dashes=10)
        self.play(
            Transform(c1.mem, debris1),
            Transform(c2.mem, debris2),
            c1.prot.animate.move_to([-0.38, -0.18, 0]).scale(1.15),
            c2.part.animate.move_to([0.28, -0.22, 0]).scale(1.15),
            run_time=1.0,
        )

        self.at("remove intact cells")
        discard = RoundedRectangle(corner_radius=0.14, width=1.8, height=1.2, stroke_color=NEUTRAL,
                                   stroke_width=2.5, fill_color="#1A202C", fill_opacity=0.65).move_to([3.95, -1.2, 0])
        d_lab = T("discard", size=24, color=TEXT).next_to(discard, DOWN, buff=0.12)
        self.play(FadeIn(discard), FadeIn(d_lab), run_time=0.35)
        self.play(
            c3.animate.move_to([3.68, -1.18, 0]).scale(0.68),
            c1.mem.animate.move_to([4.28, -0.98, 0]).scale(0.45),
            c2.mem.animate.move_to([4.25, -1.42, 0]).scale(0.45),
            run_time=0.70,
        )
        self.wait(0.65)
        self.play(FadeOut(VGroup(c3, c1.mem, c2.mem, discard, d_lab)), run_time=0.45)

        self.at("cell-free extract")
        ext_lab = T("cell-free extract", size=30, color=TEXT, weight=BOLD).next_to(tube, DOWN, buff=0.22)
        self.play(FadeIn(ext_lab, shift=UP * 0.1), run_time=0.5)

        self.at("starting material")
        v_gray = make_vial(center=(-2.35, 1.85, 0), color=WARM_GRAY, label_text="starting")
        grays = VGroup(*[start_dot(0.085).move_to(v_gray.body.get_center()) for _ in range(6)])
        self.play(FadeIn(v_gray), run_time=0.35)
        targets_g = [[-0.55, -0.75, 0], [-0.12, -0.85, 0], [0.42, -0.70, 0],
                     [-0.48, -1.25, 0], [0.10, -1.35, 0], [0.55, -1.18, 0]]
        self.play(*[g.animate.move_to(p) for g, p in zip(grays, targets_g)], run_time=1.0)

        self.at("supplies")
        v_teal = make_vial(center=(2.35, 1.85, 0), color=SUPPLY, label_text="supplies")
        teals = VGroup(*[supply_diamond(0.14).move_to(v_teal.body.get_center()) for _ in range(4)])
        self.play(FadeIn(v_teal), run_time=0.35)
        targets_t = [[-0.65, 0.25, 0], [0.62, 0.20, 0], [-0.20, 0.42, 0], [0.45, -0.05, 0]]
        self.play(*[t.animate.move_to(p) for t, p in zip(teals, targets_t)], run_time=0.95)
        self.play(FadeOut(VGroup(v_gray, v_teal)), run_time=0.45)

        self.at("look for the product")
        meet = (c1.prot.get_center() + c2.part.get_center()) / 2
        prod_spots = [[-0.52, -0.95, 0], [0.05, -0.92, 0], [0.52, -0.98, 0], [0.22, -1.32, 0]]
        for g, sp in zip(grays[:4], prod_spots):
            self.play(g.animate.move_to(meet), run_time=0.18)
            self.play(g.animate.set_color(PRODUCT).move_to(sp), run_time=0.20)
        p_lab = T("product", size=28, color=PRODUCT, weight=BOLD).next_to(tube, RIGHT, buff=0.35).shift(DOWN * 0.85)
        p_arr = Arrow(p_lab.get_left() + LEFT * 0.05, [0.62, -1.05, 0], color=PRODUCT, stroke_width=3.0, buff=0.08)
        self.play(FadeIn(p_lab), GrowArrow(p_arr), run_time=0.45)
        self.finish()


class S04HsFractions(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = schematic_tag()
        self.add(badge, tag)

        # Fresh extract (no gold product) entering a separation column
        orig = make_tube(center=(-3.8, 0.45, 0), w=1.2, h=2.0, fill_frac=0.72, tint_opacity=0.0)
        orig_c = add_tube_molecules(orig, seed=41, n_gray=0, n_teal=0, n_bg=4, has_purple=True, has_blue=True, scale=0.62)
        col = RoundedRectangle(corner_radius=0.12, width=1.1, height=2.5, stroke_color=NEUTRAL,
                               stroke_width=3.2, fill_color="#1D2636", fill_opacity=0.65).move_to([0.0, 0.55, 0])
        col_bands = VGroup(*[
            Line([-0.48, 0.55 + dy, 0], [0.48, 0.55 + dy, 0], color=NEUTRAL, stroke_width=1.8).set_opacity(0.45)
            for dy in (-0.75, -0.25, 0.25, 0.75)
        ])
        col_lab = T("separation column", size=24, color=TEXT).next_to(col, UP, buff=0.14)
        self.add(orig, orig_c, col, col_bands, col_lab)

        f1 = make_tube(center=(-2.1, -1.35, 0), w=1.35, h=2.15, fill_frac=0.68, tint_opacity=0.0)
        f2 = make_tube(center=(2.1, -1.35, 0), w=1.35, h=2.15, fill_frac=0.68, tint_opacity=0.0)
        f1_c = add_tube_molecules(f1, seed=42, n_gray=0, n_teal=0, n_bg=3, has_purple=True, has_blue=False, scale=0.65)
        f2_c = add_tube_molecules(f2, seed=43, n_gray=0, n_teal=0, n_bg=3, has_purple=False, has_blue=True, scale=0.65)

        self.at("groups of molecules")
        self.play(
            orig_c.prot.animate.move_to(col.get_center() + UP * 0.45),
            orig_c.part.animate.move_to(col.get_center() + DOWN * 0.35),
            run_time=1.0,
        )
        self.play(
            FadeIn(f1), FadeIn(f2),
            FadeIn(f1_c.bgs), FadeIn(f2_c.bgs),
            TransformFromCopy(orig_c.prot, f1_c.prot),
            TransformFromCopy(orig_c.part, f2_c.part),
            run_time=1.1,
        )

        self.at("called fractions")
        frac_lab = T("fractions", size=30, color=TEXT, weight=BOLD).move_to([0.0, -2.85, 0])
        self.play(FadeIn(frac_lab), run_time=0.45)

        # Clear column and original tube, move fractions up slightly
        self.play(
            FadeOut(VGroup(orig, orig_c, col, col_bands, col_lab)),
            VGroup(f1, f1_c).animate.move_to([-2.4, -0.35, 0]),
            VGroup(f2, f2_c).animate.move_to([2.4, -0.35, 0]),
            run_time=0.8,
        )

        # Add equal starting material & supplies to both fraction tubes; neither makes product
        f1_cx = f1.base_liquid.get_center()[0]
        f1_top = f1.base_liquid.get_top()[1]
        f2_cx = f2.base_liquid.get_center()[0]
        f2_top = f2.base_liquid.get_top()[1]
        g1 = VGroup(*[start_dot(0.075).move_to([f1_cx + ox, f1_top - 0.32 + oy, 0])
                      for ox, oy in [(-0.28, -0.22), (0.26, -0.28), (0.0, -0.62)]])
        t1 = VGroup(*[supply_diamond(0.12).move_to([f1_cx + ox, f1_top - 0.14 + oy, 0])
                      for ox, oy in [(-0.26, 0.0), (0.26, -0.06)]])
        g2 = VGroup(*[start_dot(0.075).move_to([f2_cx + ox, f2_top - 0.32 + oy, 0])
                      for ox, oy in [(-0.28, -0.22), (0.26, -0.28), (0.0, -0.62)]])
        t2 = VGroup(*[supply_diamond(0.12).move_to([f2_cx + ox, f2_top - 0.14 + oy, 0])
                      for ox, oy in [(-0.26, 0.0), (0.26, -0.06)]])
        self.play(FadeIn(g1), FadeIn(t1), FadeIn(g2), FadeIn(t2), run_time=0.55)

        self.at("needed parts")
        no_lab1 = T("no product", size=24, color=TEXT).next_to(f1, UP, buff=0.14)
        no_lab2 = T("no product", size=24, color=TEXT).next_to(f2, UP, buff=0.14)
        self.play(FadeIn(no_lab1), FadeIn(no_lab2), run_time=0.45)

        # Mix fractions into one new large tube
        self.at("mix fractions")
        mix = make_tube(center=(0.0, -0.25, 0), w=1.95, h=3.15, fill_frac=0.72, tint_opacity=0.0)
        mix_c = add_tube_molecules(mix, seed=44, n_gray=5, n_teal=3, n_bg=5, has_purple=True, has_blue=True, scale=0.80)
        self.play(
            FadeOut(VGroup(no_lab1, no_lab2, frac_lab)),
            FadeOut(VGroup(f1, f1_c, g1, t1, f2, f2_c, g2, t2)),
            FadeIn(mix), FadeIn(mix_c),
            run_time=0.85,
        )
        p = ValueTracker(0.0)
        mix.liquid.add_updater(lambda m: m.set_fill(PRODUCT, opacity=0.60 * p.get_value()))
        mix_lab = T("mixed fractions", size=28, color=PRODUCT, weight=BOLD).next_to(mix, DOWN, buff=0.18)
        self.play(FadeIn(mix_lab), run_time=0.35)
        self.play(
            p.animate.set_value(0.95),
            *[gd.animate.set_color(PRODUCT) for gd in mix_c.grays],
            run_time=1.8,
        )
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tube = make_tube(center=(-3.8, -0.35, 0), w=1.7, h=2.9, fill_frac=0.72, tint_opacity=0.48)
        tc = add_tube_molecules(tube, seed=51, n_gray=2, n_teal=3, n_bg=4, n_gold=4, has_purple=True, has_blue=True, scale=0.72)
        self.add(badge, tube, tc)

        # Three neutral schematic objects popping in one per clause (no people)
        # 1. Biochemist: two abstract contacting shapes
        bio_s1 = RoundedRectangle(corner_radius=0.14, width=0.85, height=0.55, stroke_color=NEUTRAL, stroke_width=3.0, fill_color=NEUTRAL, fill_opacity=0.35)
        bio_s2 = RoundedRectangle(corner_radius=0.14, width=0.65, height=0.75, stroke_color=NEUTRAL, stroke_width=3.0, fill_color=NEUTRAL, fill_opacity=0.35).next_to(bio_s1, RIGHT, buff=-0.06)
        bio_lab = T("biochemist", size=28, color=TEXT, weight=BOLD)
        bio = VGroup(VGroup(bio_s1, bio_s2), bio_lab).arrange(DOWN, buff=0.22).move_to([0.2, 0.2, 0])

        # 2. Pharmacologist: drug vial beside mini reaction tube
        ph_vial = make_vial(center=(0, 0, 0), color=NEUTRAL, w=0.48, h=0.70)
        ph_tube = make_tube(center=(0.75, 0, 0), w=0.52, h=0.95, fill_frac=0.68, tint_opacity=0.25)
        ph_lab = T("pharmacologist", size=28, color=TEXT, weight=BOLD)
        ph = VGroup(VGroup(ph_vial, ph_tube), ph_lab).arrange(DOWN, buff=0.22).move_to([3.7, 0.2, 0])

        # 3. Biotechnology engineer: mini tube with emerging bead chain
        en_tube = make_tube(center=(0, 0, 0), w=0.62, h=1.05, fill_frac=0.65, tint_opacity=0.0)
        chain = VGroup(*[Circle(radius=0.085, color=NEUTRAL, stroke_width=2.2, fill_color=NEUTRAL, fill_opacity=0.55).move_to([0.55 + i * 0.22, 0.15 + (i % 2) * 0.12, 0]) for i in range(4)])
        en_lab = T("biotechnology engineer", size=28, color=TEXT, weight=BOLD)
        en = VGroup(VGroup(en_tube, chain), en_lab).arrange(DOWN, buff=0.22).move_to([1.95, -1.75, 0])

        self.at("biochemists")
        self.play(FadeIn(bio, shift=UP * 0.15), run_time=0.55)

        self.at("pharmacologists")
        self.play(FadeIn(ph, shift=UP * 0.15), run_time=0.55)

        self.at("biotechnology")
        self.play(FadeIn(en, shift=UP * 0.15), run_time=0.55)

        self.wait(0.8)
        self.play(FadeOut(VGroup(bio, ph, en)), run_time=0.55)
        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tube = make_tube(center=(-0.8, -0.35, 0), w=1.9, h=3.15, fill_frac=0.72, tint_opacity=0.0)
        tc = add_tube_molecules(tube, seed=61, n_gray=6, n_teal=3, n_bg=4, n_gold=0, has_purple=True, has_blue=True, scale=0.78)
        tag = schematic_tag()
        self.add(badge, tube, tc, tag)

        # ValueTracker drives both tint opacity and gold dot count
        prod_t = ValueTracker(0.0)
        tube.liquid.add_updater(lambda m: m.set_fill(PRODUCT, opacity=0.62 * prod_t.get_value()))

        self.at("suppose our product")
        badge_hop(self, badge, 2)

        # Magnified circular inset showing conversion
        inset_c = np.array([2.9, 0.25, 0.0])
        inset_ring = Circle(radius=1.32, stroke_color=NEUTRAL, stroke_width=3.2, fill_color="#141923", fill_opacity=0.92).move_to(inset_c)
        lead_line = Line([tube.cx + 0.45, -0.25, 0], inset_ring.get_left() + RIGHT * 0.04, color=NEUTRAL, stroke_width=2.2)
        in_prot = purple_protein(0.95).move_to(inset_c + LEFT * 0.30 + UP * 0.15)
        in_part = blue_partner(0.95).move_to(inset_c + RIGHT * 0.24 + UP * 0.12)
        in_dots = VGroup(*[
            start_dot(0.11).move_to(inset_c + np.array([-0.75 + i * 0.30, -0.58 + (i % 2) * 0.18, 0]))
            for i in range(6)
        ])
        self.play(Create(lead_line), FadeIn(inset_ring), FadeIn(in_prot), FadeIn(in_part), FadeIn(in_dots), run_time=0.7)

        self.at("more product")
        # Progressive tint deepening tied to product formation
        anims = [prod_t.animate.set_value(0.95)]
        for i, d in enumerate(in_dots):
            anims.append(d.animate.set_color(PRODUCT))
        for gd in tc.grays:
            anims.append(gd.animate.set_color(PRODUCT))
        self.play(*anims, run_time=2.3, rate_func=linear)

        self.at("equal volumes")
        self.play(FadeOut(VGroup(lead_line, inset_ring, in_prot, in_part, in_dots)), run_time=0.45)
        tube2 = make_tube(center=(2.15, -0.35, 0), w=1.9, h=3.15, fill_frac=0.72, tint_opacity=0.0)
        tc2 = add_tube_molecules(tube2, seed=62, n_gray=4, n_teal=3, n_bg=4, n_gold=2, has_purple=True, has_blue=True, scale=0.78)
        tc2.liquid_t = ValueTracker(0.28)
        tube2.liquid.set_fill(PRODUCT, opacity=0.28)
        sw = make_stopwatch(center=(4.75, 1.35, 0), r=0.48)
        eq_lab = T("equal volumes, same time", size=26, color=TEXT).move_to([0.7, -2.55, 0])
        self.play(FadeIn(tube2), FadeIn(tc2), FadeIn(sw), FadeIn(eq_lab), run_time=0.7)
        self.play(sw.angle.animate.set_value(TAU * 0.75), run_time=1.8, rate_func=linear)
        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = schematic_tag()
        g = build_three_tubes(seed=42, has_middle_purple=True, returned_purple=True, gray_present=False,
                              gold_left=0.0, gold_mid=0.0, gold_right=0.0, show_labels=True)
        # Start with one tube at center and split it into three equal tubes
        g.tubes[0].save_state()
        g.contents[0].save_state()
        g.tubes[1].save_state()
        g.contents[1].save_state()
        g.tubes[2].save_state()
        g.contents[2].save_state()
        g.tubes[0].move_to([0.0, -0.45, 0])
        g.contents[0].move_to([0.0, -0.45, 0])
        g.tubes[1].move_to([0.0, -0.45, 0]).set_opacity(0.0)
        g.contents[1].move_to([0.0, -0.45, 0]).set_opacity(0.0)
        g.tubes[2].move_to([0.0, -0.45, 0]).set_opacity(0.0)
        g.contents[2].move_to([0.0, -0.45, 0]).set_opacity(0.0)
        g.labels.set_opacity(0.0)
        self.add(badge, tag, g)

        # Split fresh extract into three tubes
        self.play(
            g.tubes[0].animate.restore(),
            g.contents[0].animate.restore(),
            g.tubes[1].animate.restore(),
            g.contents[1].animate.restore(),
            g.tubes[2].animate.restore(),
            g.contents[2].animate.restore(),
            run_time=1.35,
        )
        self.play(g.labels.animate.set_opacity(1.0), run_time=0.55)
        drifters = [attach_solution_drift(g.contents[i], g.tubes[i].inner_box, seed=70 + i) for i in range(3)]

        self.at("leave one alone")
        orig_ring = RoundedRectangle(corner_radius=0.22, width=1.82, height=3.10, stroke_color=GOLD, stroke_width=2.8).move_to([g.xs[0], -0.45, 0])
        self.play(Create(orig_ring), run_time=0.45)
        self.play(FadeOut(orig_ring), run_time=0.55)

        # Hold stock vial of gray starting material poised above the three tubes
        vial = make_vial(center=(0.0, 2.35, 0), color=WARM_GRAY, w=0.68, h=0.78, label_text=None)
        v_lab = T("starting material", size=24, color=WARM_GRAY, weight=BOLD).next_to(vial, RIGHT, buff=0.22)
        drops = VGroup(*[start_dot(0.085).move_to([x, 1.55, 0]) for x in g.xs])

        self.at("remove our protein")
        b_mid = make_bead_stick(x=g.xs[1], y_top=2.3, n_beads=3, coated=True)
        b_rgt = make_bead_stick(x=g.xs[2], y_top=2.3, n_beads=3, coated=True)
        self.play(FadeIn(b_mid), FadeIn(b_rgt), run_time=0.4)
        self.play(b_mid.animate.shift(DOWN * 1.65), b_rgt.animate.shift(DOWN * 1.65), run_time=0.8)
        # Purple attaches and lifts out of middle and right tubes
        self.play(
            b_mid.animate.shift(UP * 1.85),
            g.contents[1].prot.animate.shift(UP * 1.85),
            b_rgt.animate.shift(UP * 1.85),
            g.contents[2].prot.animate.shift(UP * 1.85),
            run_time=1.0,
        )
        self.play(
            FadeOut(b_mid), FadeOut(b_rgt),
            FadeOut(g.contents[1].prot), FadeOut(g.contents[2].prot),
            run_time=0.4,
        )

        self.at("return just that protein")
        ret_prot = purple_protein(0.72).move_to([g.xs[2], 1.85, 0])
        target_pos = [g.xs[2] - 0.16, -0.62, 0]
        self.play(FadeIn(ret_prot), run_time=0.3)
        self.play(ret_prot.animate.move_to(target_pos), run_time=0.9)

        self.at("which tubes make color")
        for i in range(3):
            g.contents[i].remove_updater(drifters[i])
        q = question_card("Which tubes make color?", y=BOTTOM_Y + 0.12, color=GOLD, size=32, max_w=9.2)
        self.play(FadeIn(vial), FadeIn(v_lab), FadeIn(drops), FadeIn(q), run_time=0.6)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Which tubes make color?"
    CARD = {"y": BOTTOM_Y + 0.12, "color": GOLD, "size": 32, "max_w": 9.2}
    RING_AT = (5.8, -2.95, 0)
    SECONDS = 4.5

    def backdrop(self):
        g = build_three_tubes(seed=42, has_middle_purple=False, returned_purple=True, gray_present=False,
                              gold_left=0.0, gold_mid=0.0, gold_right=0.0, show_labels=True)
        vial = make_vial(center=(0.0, 2.35, 0), color=WARM_GRAY, w=0.68, h=0.78, label_text=None)
        v_lab = T("starting material", size=24, color=WARM_GRAY, weight=BOLD).next_to(vial, RIGHT, buff=0.22)
        drops = VGroup(*[start_dot(0.085).move_to([x, 1.55, 0]) for x in g.xs])
        tag = T("schematic", size=22, color=TEXT).move_to([-5.65, -3.28, 0])
        return VGroup(g, vial, v_lab, drops, tag)


class S09ColNeeded(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = schematic_tag()
        g = build_three_tubes(seed=42, has_middle_purple=False, returned_purple=True, gray_present=False,
                              gold_left=0.0, gold_mid=0.0, gold_right=0.0, show_labels=True)
        vial = make_vial(center=(0.0, 2.35, 0), color=WARM_GRAY, w=0.68, h=0.78, label_text=None)
        drops = VGroup(*[start_dot(0.085).move_to([x, 1.55, 0]) for x in g.xs])
        sw = make_stopwatch(center=(5.15, 1.35, 0), r=0.45)
        self.add(badge, tag, g, vial, drops, sw)

        # Simultaneous drop of starting material & stopwatch start
        self.play(
            *[d.animate.move_to([x, -0.45, 0]) for d, x in zip(drops, g.xs)],
            FadeOut(vial),
            run_time=0.75,
        )
        self.play(FadeOut(drops), run_time=0.15)
        grays_all = [VGroup(*[start_dot(0.075).move_to([x + ox, -0.65 + oy, 0])
                              for ox, oy in [(-0.28, -0.22), (0.28, -0.18), (0.0, -0.58), (-0.18, 0.12), (0.22, -0.48)]])
                     for x in g.xs]
        self.add(*grays_all)
        drifters9 = [attach_solution_drift(g.contents[i], g.tubes[i].inner_box, seed=90 + i) for i in range(3)]

        p = ValueTracker(0.0)
        g.tubes[0].liquid.add_updater(lambda m: m.set_fill(PRODUCT, opacity=0.58 * p.get_value()))
        g.tubes[2].liquid.add_updater(lambda m: m.set_fill(PRODUCT, opacity=0.58 * p.get_value()))

        self.at("original and returned")
        self.play(
            p.animate.set_value(0.95),
            sw.angle.animate.set_value(TAU * 0.75),
            *[d.animate.set_color(PRODUCT) for d in grays_all[0]],
            *[d.animate.set_color(PRODUCT) for d in grays_all[2]],
            run_time=4.8,
            rate_func=linear,
        )

        self.at("restores")
        # Highlight empty purple position in middle tube, then pulse purple in right tube
        empty_slot = DashedVMobject(
            RoundedRectangle(corner_radius=0.09, width=0.38, height=0.24, stroke_color=PROT_A, stroke_width=2.8)
            .move_to([g.xs[1] - 0.16, -0.37, 0]),
            num_dashes=10,
        )
        self.play(Create(empty_slot), run_time=0.45)
        self.play(g.contents[2].prot.animate.scale(1.38), rate_func=there_and_back, run_time=0.65)

        self.at("needed")
        for i in range(3):
            g.contents[i].remove_updater(drifters9[i])
        brace = Line([g.xs[1] - 0.4, -2.42, 0], [g.xs[2] + 0.4, -2.42, 0], color=GOLD, stroke_width=3.5)
        need_lab = T("needed", size=32, color=GOLD, weight=BOLD).next_to(brace, DOWN, buff=0.14)
        self.play(Create(brace), FadeIn(need_lab), run_time=0.55)
        self.finish()


class S10ColEnough(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = schematic_tag()
        g = build_three_tubes(seed=42, has_middle_purple=False, returned_purple=True, gray_present=True,
                              gold_left=0.95, gold_mid=0.0, gold_right=0.95, show_labels=False)
        self.add(badge, tag, g)
        drifters = [attach_solution_drift(g.contents[i], g.tubes[i].inner_box, seed=70 + i) for i in range(3)]

        # Slide comparison tubes out and bring clean empty tube to center
        # Build clean empty tube slightly larger
        tube = make_tube(center=(0.0, -0.35, 0), w=2.15, h=3.35, fill_frac=0.72, tint_opacity=0.0)
        self.play(
            g.animate.shift(RIGHT * 2.5).set_opacity(0.0),
            run_time=0.85,
        )
        self.remove(g)
        self.play(GrowFromCenter(tube), run_time=0.65)

        # Successive pours: purified purple, purified blue, gray starting material, teal supplies
        self.at("purified away")
        v_p = make_vial(center=(-2.3, 1.8, 0), color=PROT_A, label_text="purified")
        prot = purple_protein(0.85).move_to(v_p.body.get_center())
        self.play(FadeIn(v_p), run_time=0.3)
        self.play(prot.animate.move_to([-0.26, -0.22, 0]), run_time=0.75)
        self.play(FadeOut(v_p), run_time=0.25)

        v_b = make_vial(center=(2.3, 1.8, 0), color=PARTNER, label_text="purified")
        part = blue_partner(0.85).move_to(v_b.body.get_center())
        self.play(FadeIn(v_b), run_time=0.3)
        self.play(part.animate.move_to([0.24, -0.24, 0]), run_time=0.75)
        self.play(FadeOut(v_b), run_time=0.25)

        self.at("starting material")
        v_g = make_vial(center=(-2.3, 1.8, 0), color=WARM_GRAY, label_text="starting")
        grays = VGroup(*[start_dot(0.085).move_to(v_g.body.get_center()) for _ in range(5)])
        g_targets = [[-0.50, -0.82, 0], [0.02, -0.92, 0], [0.46, -0.78, 0], [-0.25, -1.25, 0], [0.30, -1.22, 0]]
        self.play(FadeIn(v_g), run_time=0.25)
        self.play(*[d.animate.move_to(p) for d, p in zip(grays, g_targets)], run_time=0.75)
        self.play(FadeOut(v_g), run_time=0.25)

        self.at("and supplies")
        v_t = make_vial(center=(2.3, 1.8, 0), color=SUPPLY, label_text="supplies")
        teals = VGroup(*[supply_diamond(0.14).move_to(v_t.body.get_center()) for _ in range(3)])
        t_targets = [[-0.55, 0.25, 0], [0.55, 0.20, 0], [0.0, 0.42, 0]]
        self.play(FadeIn(v_t), run_time=0.25)
        self.play(*[d.animate.move_to(p) for d, p in zip(teals, t_targets)], run_time=0.7)
        self.play(FadeOut(v_t), run_time=0.25)

        self.at("reconstitution")
        lab_rec = T("reconstitution", size=34, color=TEXT, weight=BOLD).next_to(tube, DOWN, buff=0.22)
        self.play(FadeIn(lab_rec, shift=UP * 0.1), run_time=0.45)

        self.at("makes product")
        p = ValueTracker(0.0)
        tube.liquid.add_updater(lambda m: m.set_fill(PRODUCT, opacity=0.60 * p.get_value()))
        self.play(
            p.animate.set_value(0.95),
            *[d.animate.set_color(PRODUCT) for d in grays],
            run_time=1.8,
            rate_func=linear,
        )

        self.at("enough")
        lab_en = T("enough", size=36, color=GOLD, weight=BOLD).next_to(tube, DOWN, buff=0.22)
        self.play(swap(lab_rec, lab_en, run_time=0.6))
        self.finish()


class S11GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = schematic_tag()
        xs = [-3.25, 0.0, 3.25]
        t_orig = make_tube(center=(xs[0], -0.45, 0), w=1.55, h=2.85, fill_frac=0.70, tint_opacity=0.0)
        t_rem = make_tube(center=(xs[1], -0.45, 0), w=1.55, h=2.85, fill_frac=0.70, tint_opacity=0.0)
        t_ctrl = make_tube(center=(xs[2], -0.45, 0), w=1.55, h=2.85, fill_frac=0.70, tint_opacity=0.0)

        c_orig = add_tube_molecules(t_orig, seed=111, n_gray=4, n_teal=3, n_bg=4, has_purple=True, has_blue=True, scale=0.70)
        c_rem = add_tube_molecules(t_rem, seed=112, n_gray=4, n_teal=3, n_bg=4, has_purple=False, has_blue=True, scale=0.70)
        c_ctrl = add_tube_molecules(t_ctrl, seed=113, n_gray=4, n_teal=3, n_bg=4, has_purple=True, has_blue=True, scale=0.70)

        l_orig = T("Original", size=26, color=TEXT, weight=BOLD).next_to(t_orig, DOWN, buff=0.26)
        l_rem = T("Protein removed", size=26, color=TEXT, weight=BOLD).next_to(t_rem, DOWN, buff=0.26)
        l_ctrl = T("Removal control", size=26, color=TEXT, weight=BOLD).next_to(t_ctrl, DOWN, buff=0.26)

        self.add(badge, tag, t_orig, c_orig, l_orig, t_rem, c_rem, l_rem)

        self.at("could removal itself")
        badge_hop(self, badge, 3)

        self.at("another portion")
        self.play(FadeIn(t_ctrl), FadeIn(c_ctrl), FadeIn(l_ctrl), run_time=0.6)

        self.at("beads that grab nothing")
        beads = make_bead_stick(x=xs[2], y_top=2.3, n_beads=3, coated=False)
        self.play(FadeIn(beads), run_time=0.35)
        self.play(beads.animate.shift(DOWN * 1.65), run_time=0.7)
        self.play(beads.animate.shift(UP * 1.65), run_time=0.7)
        self.play(FadeOut(beads), run_time=0.3)

        self.at("work as well")
        sw = make_stopwatch(center=(5.55, 0.35, 0), r=0.45)
        self.add(sw)
        p = ValueTracker(0.0)
        t_orig.liquid.add_updater(lambda m: m.set_fill(PRODUCT, opacity=0.58 * p.get_value()))
        t_ctrl.liquid.add_updater(lambda m: m.set_fill(PRODUCT, opacity=0.58 * p.get_value()))
        self.play(
            p.animate.set_value(0.95),
            sw.angle.animate.set_value(TAU * 0.72),
            *[d.animate.set_color(PRODUCT) for d in c_orig.grays],
            *[d.animate.set_color(PRODUCT) for d in c_ctrl.grays],
            run_time=2.0,
            rate_func=linear,
        )

        self.at("less product")
        t_ctrl.liquid.clear_updaters()
        alt_outline = DashedVMobject(
            RoundedRectangle(corner_radius=0.22, width=1.82, height=2.98, stroke_color=CAUTION, stroke_width=3.2)
            .move_to([xs[2], -0.35, 0]),
            num_dashes=20,
        )
        alt_lab = T("treatment may interfere", size=24, color=CAUTION, weight=BOLD).move_to([xs[2], 1.55, 0])
        self.play(
            Create(alt_outline),
            t_ctrl.liquid.animate.set_fill(PRODUCT, opacity=0.14),
            *[d.animate.set_color(WARM_GRAY) for d in c_ctrl.grays[1:]],
            FadeIn(alt_lab),
            run_time=0.85,
        )
        self.finish()


class S12GradLimit(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = schematic_tag()
        t_ext = make_tube(center=(-2.15, -0.35, 0), w=1.75, h=3.0, fill_frac=0.72, tint_opacity=0.56)
        c_ext = add_tube_molecules(t_ext, seed=121, n_gray=1, n_teal=3, n_bg=4, n_gold=6, has_purple=True, has_blue=True, scale=0.76)
        l_ext = T("Extract", size=28, color=TEXT, weight=BOLD).next_to(t_ext, DOWN, buff=0.18)
        self.add(badge, tag, t_ext, c_ext, l_ext)

        # Magnified inset checking for residual intact cells
        inset = Circle(radius=0.95, stroke_color=NEUTRAL, stroke_width=3.0, fill_color="#141923", fill_opacity=0.92).move_to([2.2, 0.35, 0])
        mini_cell = make_cell(center=(2.2, 0.35, 0), rx=0.38, ry=0.28, seed=122, n_gray=0, n_teal=0, n_bg=1,
                              include_purple=False, include_blue=False)
        in_lab = T("residual intact cells?", size=24, color=TEXT).next_to(inset, UP, buff=0.16)
        self.play(FadeIn(inset), FadeIn(mini_cell), FadeIn(in_lab), run_time=0.65)

        self.at("test as many")
        self.play(FadeOut(VGroup(inset, mini_cell, in_lab)), run_time=0.4)
        t_intact = make_tube(center=(2.15, -0.35, 0), w=1.75, h=3.0, fill_frac=0.72, tint_opacity=0.06)
        cell_a = make_cell(center=(1.85, -0.75, 0), rx=0.34, ry=0.26, seed=123, n_gray=0, n_teal=0, n_bg=1, include_purple=False, include_blue=False)
        cell_b = make_cell(center=(2.45, -1.05, 0), rx=0.34, ry=0.26, seed=124, n_gray=0, n_teal=0, n_bg=1, include_purple=False, include_blue=False)
        l_intact = T("Intact cells only", size=28, color=TEXT, weight=BOLD).next_to(t_intact, DOWN, buff=0.26)
        sw = make_stopwatch(center=(4.7, 1.35, 0), r=0.45)
        self.play(FadeIn(t_intact), FadeIn(cell_a), FadeIn(cell_b), FadeIn(l_intact), FadeIn(sw), run_time=0.65)
        self.play(sw.angle.animate.set_value(TAU * 0.65), run_time=1.3, rate_func=linear)

        self.at("explain the extract")
        caution_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.22, width=2.05, height=3.10, stroke_color=CAUTION, stroke_width=3.2)
            .move_to([2.15, -0.25, 0]),
            num_dashes=20,
        )
        caution_lab = T("extract result ambiguous", size=24, color=CAUTION, weight=BOLD).move_to([2.15, 1.62, 0])
        self.play(
            Create(caution_box),
            t_intact.liquid.animate.set_fill(PRODUCT, opacity=0.52),
            FadeIn(caution_lab),
            run_time=0.8,
        )

        # Clear comparison and show clean reconstituted tube vs opening cell
        self.at("tube shows what's possible")
        self.play(
            FadeOut(VGroup(t_intact, cell_a, cell_b, l_intact, sw, caution_box, caution_lab)),
            FadeOut(c_ext.bgs),
            run_time=0.5,
        )
        cell_open = make_cell(center=(2.4, -0.25, 0), rx=1.75, ry=1.35, seed=125, n_gray=4, n_teal=3, n_bg=6)
        q_open = T("?", size=44, color=GOLD, weight=BOLD).next_to(cell_open.prot, UP, buff=0.12)
        tube_cap = T("In a tube", size=28, color=PRODUCT, weight=BOLD).next_to(t_ext, DOWN, buff=0.18)
        self.play(swap(l_ext, tube_cap, run_time=0.45), FadeIn(cell_open), FadeIn(q_open), run_time=0.7)

        self.at("test living cells")
        self.play(FadeOut(VGroup(cell_open, q_open)), run_time=0.35)
        u_cell = make_cell(center=(1.2, -0.25, 0), rx=1.18, ry=0.95, seed=126, n_gray=3, n_teal=2, n_bg=4)
        u_lab = T("Untreated cell", size=24, color=TEXT, weight=BOLD).next_to(u_cell, DOWN, buff=0.16)
        p_cell = make_cell(center=(4.1, -0.25, 0), rx=1.18, ry=0.95, seed=127, n_gray=3, n_teal=2, n_bg=4)
        p_cell.prot.set_opacity(0.28)
        x_mark = VGroup(
            Line(p_cell.prot.get_corner(UL), p_cell.prot.get_corner(DR), color=CAUTION, stroke_width=3.5),
            Line(p_cell.prot.get_corner(UR), p_cell.prot.get_corner(DL), color=CAUTION, stroke_width=3.5),
        )
        p_lab = T("Perturbed cell", size=24, color=TEXT, weight=BOLD).next_to(p_cell, DOWN, buff=0.16)
        q_live = T("?", size=46, color=GOLD, weight=BOLD).move_to([2.65, 1.15, 0])
        self.play(FadeIn(u_cell), FadeIn(u_lab), FadeIn(p_cell), FadeIn(x_mark), FadeIn(p_lab), FadeIn(q_live), run_time=0.8)
        self.finish()


class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tube = make_tube(center=(-3.8, -0.35, 0), w=1.7, h=2.9, fill_frac=0.72, tint_opacity=0.52)
        tc = add_tube_molecules(tube, seed=131, n_gray=1, n_teal=3, n_bg=0, n_gold=5, has_purple=True, has_blue=True, scale=0.72)
        self.add(badge, tube, tc)

        # 1. Fermentation flask with bubbles
        flask_pts = [[-0.22, 0.55, 0], [-0.22, 0.15, 0], [-0.58, -0.48, 0], [0.58, -0.48, 0], [0.22, 0.15, 0], [0.22, 0.55, 0]]
        flask = Polygon(*flask_pts, stroke_color=NEUTRAL, stroke_width=3.2, fill_color=NEUTRAL, fill_opacity=0.22)
        bubbles = VGroup(*[Circle(radius=r, color=NEUTRAL, stroke_width=2.0).move_to(p)
                           for r, p in [(0.07, [-0.15, -0.18, 0]), (0.06, [0.12, -0.02, 0]), (0.05, [-0.04, 0.25, 0])]])
        f_lab = T("fermentation", size=28, color=TEXT, weight=BOLD)
        ferm = VGroup(VGroup(flask, bubbles), f_lab).arrange(DOWN, buff=0.20).move_to([0.25, 0.45, 0])

        # 2. RNA strip with triplets aligned to peptide beads
        rna = VGroup(*[
            VGroup(
                RoundedRectangle(corner_radius=0.06, width=0.92, height=0.46, stroke_color=NEUTRAL, stroke_width=2.4),
                M(tri, 22, TEXT),
            )
            for tri in ("UUU", "AAA", "GGG")
        ])
        for box, txt in rna:
            txt.move_to(box)
        rna.arrange(RIGHT, buff=0.10)
        peps = VGroup(*[Circle(radius=0.13, stroke_color=NEUTRAL, stroke_width=2.2, fill_color=NEUTRAL, fill_opacity=0.55).next_to(r, DOWN, buff=0.18) for r in rna])
        g_lab = T("genetic code", size=28, color=TEXT, weight=BOLD)
        gen = VGroup(VGroup(rna, peps), g_lab).arrange(DOWN, buff=0.20).move_to([3.95, 0.45, 0])

        # 3. Protein carrying a chain of small tags (ubiquitin-based protein breakdown)
        big_p = RoundedRectangle(corner_radius=0.16, width=0.95, height=0.55, stroke_color=NEUTRAL, stroke_width=3.0, fill_color=NEUTRAL, fill_opacity=0.38)
        tags = VGroup(*[Square(side_length=0.20, stroke_color=TEXT, stroke_width=2.0, fill_color=NEUTRAL, fill_opacity=0.72) for _ in range(3)]).arrange(RIGHT, buff=0.08).next_to(big_p, RIGHT, buff=0.12)
        u_lab = T("ubiquitin-based protein breakdown", size=26, color=TEXT, weight=BOLD)
        ubq = VGroup(VGroup(big_p, tags), u_lab).arrange(DOWN, buff=0.20).move_to([2.05, -1.75, 0])

        self.at("fermentation")
        self.play(FadeIn(ferm, shift=UP * 0.12), run_time=0.5)
        self.play(bubbles.animate.shift(UP * 0.18), run_time=0.6)

        self.at("genetic code")
        self.play(FadeIn(gen, shift=UP * 0.12), run_time=0.5)

        self.at("ubiquitin")
        self.play(FadeIn(ubq, shift=UP * 0.12), run_time=0.55)

        self.wait(0.75)
        self.play(FadeOut(VGroup(ferm, gen, ubq)), run_time=0.5)
        self.finish()


class S14Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = schematic_tag()
        tube = make_tube(center=(1.65, -0.35, 0), w=1.65, h=2.8, fill_frac=0.72, tint_opacity=0.0)
        tc = add_tube_molecules(tube, seed=141, n_gray=4, n_teal=3, n_bg=0, n_gold=0, has_purple=True, has_blue=True, scale=0.72)
        cell = make_cell(center=(4.75, -0.35, 0), rx=1.22, ry=0.98, seed=142, n_gray=2, n_teal=2, n_bg=4)
        q_cell = T("?", size=38, color=GOLD, weight=BOLD).next_to(cell.prot, UP, buff=0.10)
        self.add(badge, tag, tube, tc, cell, q_cell)

        lad = HopLadder(
            [{"level": nm} for nm in LEVEL_NAMES],
            here=3,
            x=-5.75,
            y_bottom=-2.45,
            spacing=1.35,
            text_w=5.1,
            hex_h=0.68,
            level_size=22,
            title_size=22,
            note_size=22,
        )

        # Grow corner ladder into full HopLadder
        self.play(ReplacementTransform(badge, lad), run_time=0.7)

        p = ValueTracker(0.0)
        tube.liquid.add_updater(lambda m: m.set_fill(PRODUCT, opacity=0.58 * p.get_value()))

        self.at("rebuilding")
        self.play(FadeIn(lad.fill(0, RUNG_TITLES[0])), p.animate.set_value(0.25), run_time=0.45)

        self.at("process")
        self.play(FadeIn(lad.fill(1, RUNG_TITLES[1])), p.animate.set_value(0.55), run_time=0.45)

        self.at("parts")
        self.play(FadeIn(lad.fill(2, RUNG_TITLES[2])), p.animate.set_value(0.80), run_time=0.45)

        self.at("what")
        self.play(
            FadeIn(lad.fill(3, RUNG_TITLES[3])),
            p.animate.set_value(0.95),
            *[d.animate.set_color(PRODUCT) for d in tc.grays],
            tc.prot.animate.scale(1.25),
            run_time=0.65,
        )
        self.play(tc.prot.animate.scale(1 / 1.25), run_time=0.35)
        self.finish()


class S15End(EndCard):
    LINE = "Rebuilding a process from cell parts shows what it needs, at least in a tube."
