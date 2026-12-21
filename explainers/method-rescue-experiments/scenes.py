"""
Rescue Experiments — method-rescue-experiments-ladder

COLOUR MAP (one colour per concept, kept identical in every scene):
- TEAL (#3FB8C0)      : The gene being tested and its working copy (original segment and rescue copy).
- GOLD (#D4A843)      : Protein made from that gene (dots, antibody bands, folded/misfolded shapes),
                        plus standard ladder active rung / level name / predict question / countdown.
- GRAY_CELL (#B8C0C8) : Pale gray cell outlines, dish rims, genome strip background & other gene segments,
                        dashed "maybe changed too" off-target segment.
- BAR_GRAY (#6C7885)  : Neutral gray total-count bars and starting-count outlines.
- INC_WHITE (#FFFFFF) : ONLY the increase in cell number (net-gain bar segment above starting count).
- BEAM_BLUE (#7EC8E3) : ONLY the flashlight beam in s02_g7_analogy (never white).
- TEXT (#ECEEF2)      : High-contrast readable labels, full opacity, size >= 24 (22 floor for ticks only).

WORLD CARRIED THROUGH THE FILM:
Top-down petri dish(es) of pale-gray dividing cells on dark slate, zooming into one representative cell's
flat genome strip (no molecular structures) with a TEAL target gene, an optional dashed "maybe changed too"
off-target segment, a separate rescue-copy strip, and GOLD protein dots. Matched dishes feed neutral GRAY
total-count bars and WHITE net-increase bars on a common baseline, paired with a schematic antibody blot.

WHAT CHANGES PER SCENE (computed from deterministic simulations, fixed integer seeds):
- s00_g7_hook            : Cells divide & expand (seeded growth schedule); dish tags "Treated", zooms into
                           one cell where the TEAL gene segment leaves the genome strip, returns to slower
                           divisions, and poses "?" beside the slowly dividing dish.
- s01_title              : Standard TitleCard (LESSON = "Methods Library", TITLE = "Rescue Experiments").
- s02_g7_analogy         : Flashlight cutaway gets a sliding battery; pale BLUE beam turns on; returns to
                           the dish and zooms in to restore the TEAL gene on a separate strip; division
                           rate accelerates back to normal (continuous, never stopped).
- s03_hs_remove          : Hex hops Grade 7 -> High school. TEAL gene sends arrow to GOLD protein dots;
                           TEAL segment removed, GOLD dots decay and division slows; another gray segment
                           gets dashed "maybe changed too"; intact dish slides in at right.
- s04_hs_restore         : Gene-removed dish splits into two equal samples; delivery carriers bring a
                           TEAL working copy to one and nothing to the other; GOLD dots accumulate only
                           with the working copy; three equal-size measurement dishes are seeded.
- s05_hs_uses            : Dishes hold smaller while three schematic job objects pop in and pulse once
                           each (dividing cells, signal dot arriving at cell, plant-cell culture dish).
- s06_col_measure        : Hex hops High school -> College. Live cell-count simulation drives three GRAY
                           total-count bars (8->20, 8->20, 8->12 schematic net counts with occasional cell
                           loss); starting-count outline stays while WHITE net-gain segments lift to a
                           common baseline with formula "Final count − starting count = net gain".
- s07_col_predict        : Briefly shows equal GRAY starting bars, then restores the three WHITE net-gain
                           bars, traces across intact & working-copy heights, and shows the question card.
- s08_pause              : PredictPause (4.5 s) holding dishes, WHITE bars, schematic tag and question;
                           gentle cell drift only, counts unchanged.
- s09_col_answer         : Highlights shared missing TEAL gap & dashed off-target in both altered groups,
                           shows rescue copy making GOLD dots only in working-copy group, traces matching
                           WHITE net-gain bars.
- s10_grad_check_protein : Hex hops College -> Graduate. Conditional "If growth stays slow" case: working
                           copy WHITE bar stays short; two equal-protein sample wells feed antibody blot
                           showing GOLD bands (matched, then dimmed "Too little"); clears to "Misfolded"
                           shape comparison; clears to "Misplaced" cell-region dot comparison.
- s11_grad_limits        : Conditional "If growth recovers" case with "Another defect" notch; excess GOLD
                           dots & bright blot band ("Too much") with dashed arrow ("Possible compensation");
                           clears to second removal icon targeting same TEAL segment while touching a
                           different gray segment; no GOLD band/dots; expected slow WHITE bar briefly swaps
                           to normal ("If growth is normal") then returns to "Expected".
- s12_grad_enabled       : Reduced dish stays visible while "Human cells"->"Yeast" gray-strip rescue grows
                           yeast colony ("Shared gene functions"), then flat cell field restores a local
                           pattern stripe around a delivery dot ("Developmental signals").
- s13_close              : Replays successful rescue in the three-dish comparison (TEAL copy added, GOLD
                           dots return, WHITE bar rises to match intact), then groups panel beside the
                           expanding HopLadder (here=3) filling all four rungs from script.rungs.
- s14_end                : Standard EndCard with script.endLine word for word, no construct override.
"""
import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ---------------------------------------------------------------------------
# Concept colour palette
# ---------------------------------------------------------------------------
GRAY_CELL = "#B8C0C8"
BAR_GRAY = "#6C7885"
INC_WHITE = "#FFFFFF"
BEAM_BLUE = "#7EC8E3"
DISH_FILL = "#16202A"
DISH_RIM = "#8A98A8"
CARRIER_COL = "#9AA8B6"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Put the missing part back",
    "Remove, restore, compare",
    "Compare changes in cell number",
    "Check protein and repeat removal",
]

# ---------------------------------------------------------------------------
# Standard tags and level badge (same size & place in every spoken scene)
# ---------------------------------------------------------------------------
def schematic_tag(text="schematic"):
    t = T(text, size=24, color=TEXT)
    t.move_to([6.25 - t.width / 2, -3.40 + t.height / 2, 0])
    t.layout_ok = True
    return t


def level_badge(level_index):
    """Mini HopLadder inside top-left box x in [-6.3, -3.6], y in [1.7, 3.5]."""
    x = -5.85
    half = 0.24
    y0, step = 1.92, 0.36
    top = y0 + 3 * step
    rails = VGroup(
        Line([x - half, y0 - 0.14, 0], [x - half, top + 0.36, 0], color=TEXT, stroke_width=3.2),
        Line([x + half, y0 - 0.14, 0], [x + half, top + 0.36, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x - half, y0 + i * step, 0], [x + half, y0 + i * step, 0], color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([x - half * 0.85, y0 + level_index * step, 0],
                [x + half * 0.85, y0 + level_index * step, 0],
                color=GOLD, stroke_width=5.0)
    gold.set_cap_style(CapStyleType.ROUND)
    hexm = hex_mascot(0.46)
    hexm.move_to([x, y0 + level_index * step + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True
    gold.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([-5.40 + label.width / 2, (y0 + top) / 2 + 0.06, 0])

    g = VGroup(rails, rungs, gold, hexm, label)
    g.x = x
    g.y0 = y0
    g.step = step
    g.gold = gold
    g.hex = hexm
    g.label = label
    g.level_index = level_index
    g.rails = rails
    g.rungs = rungs
    g.anchor_pt = np.array([-5.40, (y0 + top) / 2 + 0.06, 0.0])
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hex hops up one rung on an arc, gold moves up, level name swaps, single 1.18x pulse."""
    target_y = badge.y0 + new_level * badge.step
    target_hex = np.array([badge.x, target_y + badge.hex.height / 2 + 0.03, 0.0])
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([badge.anchor_pt[0] + new_label.width / 2, badge.anchor_pt[1], 0.0])
    old_label = badge.label

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to([badge.x, target_y, 0.0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = new_level
    # Subtle landing dip
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)


def make_full_ladder(here=3):
    rungs = [dict(level=name) for name in LEVEL_NAMES]
    lad = HopLadder(
        rungs,
        here=here,
        x=-5.88,
        y_bottom=-2.45,
        spacing=1.42,
        text_w=5.35,
        hex_h=0.72,
        level_size=22,
        title_size=22,
        note_size=22,
    )
    return lad


# ---------------------------------------------------------------------------
# Deterministic Cell Colony Simulation (positions, births, occasional deaths)
# ---------------------------------------------------------------------------
class CellSim:
    """Precomputed deterministic cell population inside a unit disk.

    Every cell has:
      (birth_t, death_t, px, py, vx, vy, radius, seed_phase)
    So at any simulation time t, alive cells and count(t) are 100% consistent.
    """
    def __init__(self, n_start=8, birth_times=(), death_indices_times=(), seed=7, cell_r=0.13, max_r=0.80):
        self.rng = np.random.default_rng(seed)
        self.cell_r = cell_r
        self.max_r = max_r
        self.cells = []

        # Place initial cells well-spaced using rejection/golden spiral with jitter
        angles = np.linspace(0, TAU, n_start, endpoint=False) + self.rng.uniform(-0.2, 0.2, n_start)
        radii = np.sqrt(np.linspace(0.12, 0.72, n_start)) * max_r
        for i in range(n_start):
            ang = angles[i]
            rad = radii[i]
            px = rad * np.cos(ang)
            py = rad * np.sin(ang)
            vx = self.rng.uniform(-0.08, 0.08)
            vy = self.rng.uniform(-0.08, 0.08)
            phase = self.rng.uniform(0, TAU)
            self.cells.append({
                "birth": -1.0,
                "death": 999.0,
                "parent": None,
                "p0": np.array([px, py]),
                "v": np.array([vx, vy]),
                "phase": phase,
                "r": cell_r * self.rng.uniform(0.92, 1.06),
            })

        # Add scheduled divisions
        for k, bt in enumerate(birth_times):
            # Pick a living parent deterministically
            alive_idx = [i for i, c in enumerate(self.cells) if c["birth"] < bt < c["death"]]
            if not alive_idx:
                continue
            pidx = alive_idx[int(self.rng.integers(0, len(alive_idx)))]
            parent = self.cells[pidx]
            ang = self.rng.uniform(0, TAU)
            offset = np.array([np.cos(ang), np.sin(ang)]) * (cell_r * 1.45)
            child_p = parent["p0"] + offset
            # Pull inside disk
            nrm = np.linalg.norm(child_p)
            if nrm > max_r * 0.92:
                child_p = child_p * (max_r * 0.92 / nrm)
            self.cells.append({
                "birth": bt,
                "death": 999.0,
                "parent": pidx,
                "p0": child_p,
                "v": np.array([self.rng.uniform(-0.08, 0.08), self.rng.uniform(-0.08, 0.08)]),
                "phase": self.rng.uniform(0, TAU),
                "r": cell_r * self.rng.uniform(0.92, 1.06),
            })

        # Mark occasional cell fade-outs (so count is net)
        for idx, dt in death_indices_times:
            if 0 <= idx < len(self.cells):
                self.cells[idx]["death"] = dt

        self.n_start = n_start

    def count(self, t):
        return sum(1 for c in self.cells if c["birth"] <= t < c["death"])

    def pos_and_scale(self, idx, t, dish_center, dish_r, drift_amp=0.06):
        c = self.cells[idx]
        if t < c["birth"]:
            return dish_center, 0.0, 0.0
        # Gentle bounded orbital/harmonic drift (no teleporting, stays inside dish)
        dx = drift_amp * np.sin(0.9 * t + c["phase"]) + drift_amp * 0.4 * np.cos(0.5 * t + 2 * c["phase"])
        dy = drift_amp * np.cos(0.8 * t + c["phase"]) + drift_amp * 0.4 * np.sin(0.6 * t + 1.5 * c["phase"])
        p = c["p0"].copy() + np.array([dx, dy])
        # Clamp strictly inside dish rim
        max_p = self.max_r
        r_len = np.linalg.norm(p)
        if r_len > max_p:
            p = p * (max_p / r_len)
        age = t - c["birth"]
        if c["birth"] >= 0 and age < 0.14:
            # Smooth budding from parent position
            s = max(0.01, age / 0.14)
            parent = self.cells[c["parent"]]
            pp = parent["p0"] + np.array([
                drift_amp * np.sin(0.9 * t + parent["phase"]),
                drift_amp * np.cos(0.8 * t + parent["phase"]),
            ])
            p = pp * (1 - s) + p * s
            opacity = min(1.0, s * 1.4)
            scale = 0.55 + 0.45 * s
        elif t >= c["death"]:
            fade = max(0.0, 1.0 - (t - c["death"]) / 0.12)
            opacity = fade
            scale = 0.6 + 0.4 * fade
        else:
            opacity = 1.0
            scale = 1.0
        pos = np.array([dish_center[0] + p[0] * dish_r, dish_center[1] + p[1] * dish_r, 0.0])
        return pos, scale, opacity


def build_dish_mobject(center, radius, sim, t_tracker, label=None, label_pos=DOWN, label_size=26,
                       cell_color=GRAY_CELL, rim_color=DISH_RIM, show_gold_dots=0, seed=11,
                       drift_tracker=None, drift_amp=0.055):
    """Build a top-down petri dish whose cells are always synchronized with t_tracker."""
    c = np.array([center[0], center[1], 0.0], dtype=float)
    outer = Circle(radius=radius, stroke_color=rim_color, stroke_width=3.5, fill_color=DISH_FILL, fill_opacity=0.95).move_to(c)
    inner = Circle(radius=radius * 0.93, stroke_color=rim_color, stroke_width=1.4, stroke_opacity=0.5, fill_opacity=0).move_to(c)
    outer.layout_ok = True
    inner.layout_ok = True

    cells_grp = VGroup()
    for i, cell_data in enumerate(sim.cells):
        base_r_frac = cell_data["r"]
        dot = Circle(radius=base_r_frac * radius, stroke_color=cell_color, stroke_width=2.6,
                     fill_color=cell_color, fill_opacity=0.34)
        dot.layout_ok = True

        def make_updater(idx=i, brf=base_r_frac, out_m=outer):
            def upd(mob):
                t = t_tracker.get_value()
                c_live = out_m.get_center()
                r_live = max(0.05, out_m.width / 2.0)
                pos, sc, op = sim.pos_and_scale(idx, t, c_live, r_live, drift_amp=drift_amp)
                if drift_tracker is not None:
                    dt_drift = drift_tracker.get_value()
                    cd = sim.cells[idx]
                    dx = drift_amp * np.sin(0.9 * dt_drift + cd["phase"])
                    dy = drift_amp * np.cos(0.8 * dt_drift + cd["phase"])
                    p = cd["p0"] + np.array([dx, dy])
                    r_len = np.linalg.norm(p)
                    if r_len > sim.max_r:
                        p = p * (sim.max_r / r_len)
                    pos = np.array([c_live[0] + p[0] * r_live, c_live[1] + p[1] * r_live, 0.0])
                mob.move_to(pos)
                if sc <= 0.01 or op <= 0.01:
                    mob.set_stroke(opacity=0)
                    mob.set_fill(opacity=0)
                else:
                    mob.set(width=2 * brf * r_live * sc)
                    mob.set_stroke(opacity=op)
                    mob.set_fill(opacity=0.34 * op)
            return upd

        dot.add_updater(make_updater())
        dot.update(0)
        cells_grp.add(dot)

    # Optional subtle GOLD protein dots inside dish (only when needed)
    g_dots = VGroup()
    if show_gold_dots > 0:
        rng = np.random.default_rng(seed)
        for _ in range(show_gold_dots):
            ang = rng.uniform(0, TAU)
            rad = rng.uniform(0.1, 0.72) * radius
            gd = Dot(c + np.array([rad * np.cos(ang), rad * np.sin(ang), 0]), radius=0.045, color=GOLD)
            gd.layout_ok = True
            g_dots.add(gd)

    g = VGroup(outer, inner, cells_grp)
    if len(g_dots):
        g.add(g_dots)
    if label is not None:
        lab = T(label, size=label_size, color=TEXT, weight=BOLD)
        if np.allclose(label_pos, DOWN):
            lab.next_to(outer, DOWN, buff=0.22)
        else:
            lab.next_to(outer, UP, buff=0.22)
        g.add(lab)
        g.label = lab
    g.outer = outer
    g.inner = inner
    g.cells = cells_grp
    g.gold_dots = g_dots
    g.center_pt = c
    g.radius = radius
    return g


def make_three_sims():
    """Consistent schematic cell counts across College/Graduate scenes.
    Start = 8 in all three.
    Over t in [0, 1]:
      Intact        : 13 births, 1 death => 8 -> 20 (net +12)
      Working copy  : 13 births, 1 death => 8 -> 20 (net +12)
      No copy added :  5 births, 1 death => 8 -> 12 (net +4)
    """
    intact_births = list(np.linspace(0.06, 0.94, 13))
    copy_births = list(np.linspace(0.07, 0.95, 13))
    nocopy_births = list(np.linspace(0.15, 0.88, 5))
    sim_intact = CellSim(n_start=8, birth_times=intact_births, death_indices_times=[(2, 0.62)], seed=101, cell_r=0.115)
    sim_copy = CellSim(n_start=8, birth_times=copy_births, death_indices_times=[(4, 0.68)], seed=202, cell_r=0.115)
    sim_nocopy = CellSim(n_start=8, birth_times=nocopy_births, death_indices_times=[(1, 0.58)], seed=303, cell_r=0.115)
    return sim_intact, sim_copy, sim_nocopy


# ---------------------------------------------------------------------------
# Zoomed representative cell with flat genome strip (no molecular structures)
# ---------------------------------------------------------------------------
def build_genome_cell(
    center=(0.0, -0.35, 0.0),
    radius=1.95,
    gene_present=True,
    off_target_dashed=False,
    rescue_strip=False,
    notch_defect=False,
    show_off_target_label=False,
    protein_count=0,
    protein_seed=17,
    label=None,
):
    c = np.array([center[0], center[1], 0.0], dtype=float)
    cell_bg = Circle(radius=radius, stroke_color=GRAY_CELL, stroke_width=4.0,
                     fill_color=DISH_FILL, fill_opacity=0.95).move_to(c)
    cell_bg.layout_ok = True

    # Flat horizontal genome strip
    strip_w = radius * 1.48
    strip_y = c[1] + radius * 0.22
    seg_h = 0.34
    seg_gap = 0.05
    n_segs = 5
    seg_w = (strip_w - (n_segs - 1) * seg_gap) / n_segs
    x_start = c[0] - strip_w / 2

    backbone = Line(
        [x_start - 0.14, strip_y, 0],
        [x_start + strip_w + 0.14, strip_y, 0],
        color=GRAY_CELL, stroke_width=4.0,
    )
    backbone.layout_ok = True

    segs = VGroup()
    target_idx = 2
    off_idx = 0
    for i in range(n_segs):
        sx = x_start + i * (seg_w + seg_gap) + seg_w / 2
        if i == target_idx:
            if gene_present:
                r = RoundedRectangle(corner_radius=0.06, width=seg_w, height=seg_h,
                                     stroke_color=TEAL, stroke_width=3.0,
                                     fill_color=TEAL, fill_opacity=0.85).move_to([sx, strip_y, 0])
            else:
                r = DashedVMobject(
                    RoundedRectangle(corner_radius=0.06, width=seg_w, height=seg_h,
                                     stroke_color=TEAL, stroke_width=2.4, fill_opacity=0).move_to([sx, strip_y, 0]),
                    num_dashes=14,
                )
        elif i == off_idx and off_target_dashed:
            r = DashedVMobject(
                RoundedRectangle(corner_radius=0.06, width=seg_w, height=seg_h,
                                 stroke_color=GRAY_CELL, stroke_width=2.8, fill_color=GRAY_CELL, fill_opacity=0.12).move_to([sx, strip_y, 0]),
                num_dashes=14,
            )
        else:
            r = RoundedRectangle(corner_radius=0.06, width=seg_w, height=seg_h,
                                 stroke_color=GRAY_CELL, stroke_width=2.0,
                                 fill_color=GRAY_CELL, fill_opacity=0.32).move_to([sx, strip_y, 0])
        r.layout_ok = True
        segs.add(r)

    target_pos = np.array([x_start + target_idx * (seg_w + seg_gap) + seg_w / 2, strip_y, 0])
    off_pos = np.array([x_start + off_idx * (seg_w + seg_gap) + seg_w / 2, strip_y, 0])

    g = VGroup(cell_bg, backbone, segs)
    g.cell_bg = cell_bg
    g.backbone = backbone
    g.segs = segs
    g.target_seg = segs[target_idx]
    g.off_seg = segs[off_idx]
    g.target_pos = target_pos
    g.off_pos = off_pos
    g.seg_w = seg_w
    g.seg_h = seg_h
    g.strip_y = strip_y

    if show_off_target_label:
        ot = T("maybe changed too", size=22, color=TEXT, weight=BOLD)
        ot.move_to([off_pos[0] + 0.15, c[1] + radius + 0.30, 0])
        g.add(ot)
        g.off_label = ot
    else:
        g.off_label = None

    # Optional rescue copy on a SEPARATE flat strip
    if rescue_strip:
        ry = c[1] - radius * 0.36
        rb = Line([c[0] - seg_w * 0.95, ry, 0], [c[0] + seg_w * 0.95, ry, 0], color=GRAY_CELL, stroke_width=3.5)
        rc = RoundedRectangle(corner_radius=0.06, width=seg_w, height=seg_h * 0.92,
                              stroke_color=TEAL, stroke_width=3.0,
                              fill_color=TEAL, fill_opacity=0.90).move_to([c[0], ry, 0])
        rb.layout_ok = True
        rc.layout_ok = True
        rgrp = VGroup(rb, rc)
        g.add(rgrp)
        g.rescue_strip = rgrp
        g.rescue_seg = rc
    else:
        g.rescue_strip = None
        g.rescue_seg = None

    # Optional abstract second defect notch (s11)
    if notch_defect:
        ny = c[1] + radius * 0.56
        nb = Line([c[0] - 0.85, ny, 0], [c[0] + 0.85, ny, 0], color=GRAY_CELL, stroke_width=3.0)
        notch = Polygon(
            [c[0] - 0.18, ny + 0.08, 0],
            [c[0] + 0.18, ny + 0.08, 0],
            [c[0], ny - 0.14, 0],
            stroke_color=GRAY_CELL, stroke_width=2.6, fill_color=BG, fill_opacity=1.0,
        )
        nb.layout_ok = True
        notch.layout_ok = True
        g.add(nb, notch)
        g.notch = notch
    else:
        g.notch = None

    # Optional GOLD protein dots inside the lower cell area
    pdots = VGroup()
    if protein_count > 0:
        rng = np.random.default_rng(protein_seed)
        py_base = c[1] - radius * 0.66 if rescue_strip else c[1] - radius * 0.42
        for _ in range(protein_count):
            dx = rng.uniform(-radius * 0.44, radius * 0.44)
            dy = rng.uniform(-radius * 0.16, radius * 0.14)
            p = Dot([c[0] + dx, py_base + dy, 0], radius=0.072 if radius > 1.2 else 0.055, color=GOLD)
            p.layout_ok = True
            pdots.add(p)
        g.add(pdots)
    g.protein_dots = pdots

    if label:
        lb = T(label, size=26, color=TEXT, weight=BOLD).next_to(cell_bg, DOWN, buff=0.20)
        g.add(lb)
        g.label = lb
    else:
        g.label = None

    return g


# ---------------------------------------------------------------------------
# Flashlight schematic (side cutaway, no person/hand)
# ---------------------------------------------------------------------------
def build_flashlight(center=(2.4, -0.35, 0.0)):
    c = np.array([center[0], center[1], 0.0], dtype=float)
    # Barrel
    barrel = RoundedRectangle(corner_radius=0.14, width=2.8, height=1.18,
                              stroke_color=GRAY_CELL, stroke_width=3.5,
                              fill_color="#1D2630", fill_opacity=0.95).move_to(c + LEFT * 0.45)
    # Head cone
    head = Polygon(
        c + np.array([0.95, 0.60, 0]),
        c + np.array([1.75, 0.92, 0]),
        c + np.array([1.75, -0.92, 0]),
        c + np.array([0.95, -0.60, 0]),
        stroke_color=GRAY_CELL, stroke_width=3.5,
        fill_color="#222E3A", fill_opacity=0.95,
    )
    lens = Line(c + np.array([1.75, 0.88, 0]), c + np.array([1.75, -0.88, 0]),
                color=BEAM_BLUE, stroke_width=5.0, stroke_opacity=0.55)
    # Battery compartment gap
    slot = DashedVMobject(
        RoundedRectangle(corner_radius=0.08, width=1.65, height=0.72,
                         stroke_color=GRAY_CELL, stroke_width=2.4, fill_color=BG, fill_opacity=0.9).move_to(c + LEFT * 0.55),
        num_dashes=18,
    )
    # Metal contacts
    contact_l = Line(c + np.array([-1.42, 0.20, 0]), c + np.array([-1.42, -0.20, 0]), color=TEXT, stroke_width=4.0)
    contact_r = Line(c + np.array([0.33, 0.20, 0]), c + np.array([0.33, -0.20, 0]), color=TEXT, stroke_width=4.0)

    # Battery piece (separate so it can slide in)
    bat_body = RoundedRectangle(corner_radius=0.07, width=1.50, height=0.64,
                                stroke_color=TEXT, stroke_width=2.8,
                                fill_color=GOLD, fill_opacity=0.85)
    bat_nub = Rectangle(width=0.14, height=0.28, stroke_color=TEXT, stroke_width=2.2,
                        fill_color=TEXT, fill_opacity=0.9).next_to(bat_body, RIGHT, buff=0)
    bat_plus = T("+", size=24, color=BG, weight=BOLD).move_to(bat_body.get_right() + LEFT * 0.28)
    bat_minus = T("−", size=24, color=BG, weight=BOLD).move_to(bat_body.get_left() + RIGHT * 0.28)
    battery = VGroup(bat_body, bat_nub, bat_plus, bat_minus)
    battery.move_to(c + LEFT * 0.55 + UP * 1.65)

    # Pale BLUE beam (never white)
    beam = Polygon(
        c + np.array([1.78, 0.86, 0]),
        c + np.array([3.65, 1.48, 0]),
        c + np.array([3.65, -1.48, 0]),
        c + np.array([1.78, -0.86, 0]),
        stroke_width=0,
        fill_color=BEAM_BLUE, fill_opacity=0.45,
    )
    beam.layout_ok = True

    g = VGroup(barrel, head, lens, slot, contact_l, contact_r)
    for m in g:
        m.layout_ok = True
    g.barrel = barrel
    g.head = head
    g.lens = lens
    g.slot = slot
    g.battery = battery
    g.slot_center = c + LEFT * 0.55
    g.beam = beam
    return g


# ---------------------------------------------------------------------------
# Schematic antibody blot panel
# ---------------------------------------------------------------------------
def build_antibody_blot(center=(2.4, -0.3, 0.0), left_label="Gene intact", right_label="Working copy",
                        left_alpha=0.85, right_alpha=0.85, width=4.2, height=3.1):
    c = np.array([center[0], center[1], 0.0], dtype=float)
    frame = RoundedRectangle(corner_radius=0.14, width=width, height=height,
                             stroke_color=GRAY_CELL, stroke_width=3.0,
                             fill_color="#121922", fill_opacity=0.96).move_to(c)
    title = T("Equal total protein", size=24, color=TEXT, weight=BOLD).next_to(frame, UP, buff=0.16)

    lx = c[0] - width * 0.24
    rx = c[0] + width * 0.24
    wy = c[1] + height * 0.30
    by = c[1] - height * 0.14

    well_l = Rectangle(width=1.05, height=0.28, stroke_color=GRAY_CELL, stroke_width=2.2,
                       fill_color=BAR_GRAY, fill_opacity=0.85).move_to([lx, wy, 0])
    well_r = Rectangle(width=1.05, height=0.28, stroke_color=GRAY_CELL, stroke_width=2.2,
                       fill_color=BAR_GRAY, fill_opacity=0.85).move_to([rx, wy, 0])

    band_l = RoundedRectangle(corner_radius=0.06, width=1.18, height=0.34,
                              stroke_color=GOLD, stroke_width=2.0,
                              fill_color=GOLD, fill_opacity=left_alpha).move_to([lx, by, 0])
    band_r = RoundedRectangle(corner_radius=0.06, width=1.18, height=0.34,
                              stroke_color=GOLD, stroke_width=2.0,
                              fill_color=GOLD, fill_opacity=right_alpha).move_to([rx, by, 0])

    llab = T(left_label, size=22, color=TEXT).next_to(frame, DOWN, buff=0.16).set_x(lx)
    rlab = T(right_label, size=22, color=TEXT).next_to(frame, DOWN, buff=0.16).set_x(rx)

    for m in (frame, well_l, well_r, band_l, band_r):
        m.layout_ok = True

    g = VGroup(frame, title, well_l, well_r, band_l, band_r, llab, rlab)
    g.frame = frame
    g.well_l = well_l
    g.well_r = well_r
    g.band_l = band_l
    g.band_r = band_r
    g.left_lab = llab
    g.right_lab = rlab
    return g


# ---------------------------------------------------------------------------
# Three-dish comparison helper (shared by s06, s07, s08, s09, s13)
# ---------------------------------------------------------------------------
DISH_XS = [-2.65, 0.75, 4.15]
DISH_LABELS = ["Gene intact", "Working copy added", "No copy added"]
DISH_Y = 0.35
DISH_R = 0.90
BAR_BASE_Y = -2.42
BAR_UNIT_H = 0.082  # 20 cells => 1.64 units tall
BAR_W = 1.32


def build_white_bars(sim_intact, sim_copy, sim_nocopy, t_val=1.0, dish_xs=DISH_XS, base_y=BAR_BASE_Y,
                     unit_h=BAR_UNIT_H, bar_w=BAR_W, labels=DISH_LABELS):
    """Static WHITE net-increase bars matching simulated counts at t_val."""
    sims = [sim_intact, sim_copy, sim_nocopy]
    baseline = Line([dish_xs[0] - 1.1, base_y, 0], [dish_xs[-1] + 1.1, base_y, 0],
                    color=TEXT, stroke_width=3.0)
    baseline.layout_ok = True
    bars = VGroup()
    tags = VGroup()
    for x, sim, lab_text in zip(dish_xs, sims, labels):
        net = max(1, sim.count(t_val) - sim.n_start)
        h = net * unit_h
        r = Rectangle(width=bar_w, height=h, stroke_color=INC_WHITE, stroke_width=2.5,
                      fill_color=INC_WHITE, fill_opacity=0.92)
        r.move_to([x, base_y + h / 2, 0])
        r.layout_ok = True
        bars.add(r)
        t = T(lab_text, size=22, color=TEXT).move_to([x, base_y - 0.34, 0])
        tags.add(t)
    axis_lab = T("Increase in cell number", size=24, color=TEXT, weight=BOLD).move_to(
        [dish_xs[1], base_y - 0.80, 0]
    )
    return VGroup(baseline, bars, tags, axis_lab), bars, tags, baseline, axis_lab


# ===========================================================================
# SCENES
# ===========================================================================

class S00G7Hook(SpokenScene):
    """Hook: large dish of dividing cells -> Treated tag -> zoom to gene removal -> slower growth + ?"""
    def construct(self):
        # NO level badge on hook (ladder override rule)
        sim_t = ValueTracker(0.0)
        sim = CellSim(
            n_start=8,
            birth_times=[0.30, 0.65, 1.00, 1.35, 1.70, 2.15, 2.65, 3.25, 4.10, 5.20, 6.40],
            death_indices_times=[],
            seed=7,
            cell_r=0.115,
        )
        dish = build_dish_mobject((-0.3, -0.1, 0), radius=2.55, sim=sim, t_tracker=sim_t, drift_amp=0.055)
        stag = schematic_tag()
        self.add(dish, stag)
        self.play(sim_t.animate.set_value(2.1), run_time=max(0.5, self.t_of("remove a gene") - self.elapsed()), rate_func=linear)

        # Brief "Treated" tag around the whole dish
        self.at("remove a gene")
        treated = chip("Treated", color=TEAL, size=28, fill_opacity=0.18).move_to([2.95, 2.15, 0])
        self.play(FadeIn(treated, shift=DOWN * 0.1), sim_t.animate.set_value(2.5), run_time=0.45, rate_func=linear)

        # Zoom into one representative cell showing TEAL gene disappearing from flat genome strip
        cell = build_genome_cell(center=(-0.3, -0.1, 0), radius=2.25, gene_present=True)
        self.play(FadeOut(dish), FadeOut(treated), FadeIn(cell), run_time=0.40)
        orig_seg = cell.target_seg
        gap_outline = DashedVMobject(
            RoundedRectangle(corner_radius=0.06, width=cell.seg_w, height=cell.seg_h,
                             stroke_color=TEAL, stroke_width=2.6, fill_opacity=0).move_to(cell.target_pos),
            num_dashes=14,
        )
        gap_outline.layout_ok = True
        self.play(orig_seg.animate.shift(UP * 0.85).set_opacity(0), FadeIn(gap_outline), run_time=0.65)
        self.remove(orig_seg)

        # Return to dish after a short time-lapse tick; divisions continue slowly
        tick = T("later", size=24, color=TEXT).move_to([3.05, 2.15, 0])
        self.play(FadeOut(cell), FadeOut(gap_outline), FadeIn(dish), FadeIn(tick),
                  sim_t.animate.set_value(3.8), run_time=0.55, rate_func=linear)

        self.at("how can scientists")
        qmark = T("?", size=120, color=GOLD, weight=BOLD).move_to([3.65, -0.05, 0])
        self.play(FadeOut(tick), run_time=0.20)
        self.play(FadeIn(qmark, scale=0.85), sim_t.animate.set_value(6.5),
                  run_time=max(0.8, 7.6 - self.elapsed()), rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Rescue Experiments"


class S02G7Analogy(SpokenScene):
    """Flashlight battery analogy -> restore TEAL gene copy on separate strip -> faster division resumes."""
    def construct(self):
        badge = level_badge(0)
        stag = schematic_tag()
        sim_t = ValueTracker(0.0)
        sim = CellSim(
            n_start=9,
            birth_times=[0.8, 1.9, 3.1, 4.1, 4.5, 4.9, 5.3, 5.7, 6.1, 6.5, 6.9],
            death_indices_times=[],
            seed=22,
            cell_r=0.115,
        )
        dish = build_dish_mobject((-0.3, -0.1, 0), radius=2.30, sim=sim, t_tracker=sim_t, drift_amp=0.05)
        fl = build_flashlight(center=(2.05, -0.35, 0))
        self.add(badge, stag, dish)

        # Slide dish left and bring in flashlight cutaway with empty slot
        self.play(
            dish.animate.scale(0.66).move_to([-3.65, -0.45, 0]),
            FadeIn(fl),
            sim_t.animate.set_value(0.9),
            run_time=0.75,
            rate_func=linear,
        )

        # On 'putting a battery back', slide battery into compartment
        self.at("putting a battery back")
        self.add(fl.battery)
        self.play(
            fl.battery.animate.move_to(fl.slot_center),
            sim_t.animate.set_value(2.0),
            run_time=0.95,
            rate_func=smooth,
        )

        # On 'light comes back', pale BLUE beam turns on and holds
        self.at("light comes back")
        self.play(
            FadeIn(fl.beam),
            fl.lens.animate.set_stroke(color=BEAM_BLUE, opacity=1.0, width=7.0),
            sim_t.animate.set_value(3.3),
            run_time=0.55,
        )
        self.play(sim_t.animate.set_value(3.9), run_time=max(0.4, self.t_of("in cells") - self.elapsed()), rate_func=linear)

        # Fade flashlight, enlarge dish again
        self.at("in cells")
        self.play(
            FadeOut(fl), FadeOut(fl.battery), FadeOut(fl.beam),
            dish.animate.scale(1 / 0.66).move_to([-0.2, -0.25, 0]),
            sim_t.animate.set_value(4.2),
            run_time=0.65,
            rate_func=smooth,
        )

        # On 'restore the missing part', zoom into representative cell & add TEAL gene on separate strip
        self.at("restore the missing part")
        cell = build_genome_cell(center=(-0.2, -0.25, 0), radius=2.15, gene_present=False, rescue_strip=False)
        self.play(FadeOut(dish), FadeIn(cell), run_time=0.35)
        ry = cell.cell_bg.get_center()[1] - 2.15 * 0.36
        cx = cell.cell_bg.get_center()[0]
        rb = Line([cx - cell.seg_w * 0.95, ry, 0], [cx + cell.seg_w * 0.95, ry, 0], color=GRAY_CELL, stroke_width=3.5)
        rc = RoundedRectangle(corner_radius=0.06, width=cell.seg_w, height=cell.seg_h * 0.92,
                              stroke_color=TEAL, stroke_width=3.0, fill_color=TEAL, fill_opacity=0.90).move_to([cx, ry, 0])
        rb.layout_ok = True
        rc.layout_ok = True
        rescue_strip = VGroup(rb, rc)
        r_lab = T("Working copy", size=24, color=TEAL, weight=BOLD).next_to(rescue_strip, DOWN, buff=0.18)
        self.play(FadeIn(rescue_strip, shift=UP * 0.25), FadeIn(r_lab), run_time=0.65)

        # Return to dish; short time-lapse tick, growth speeds back up
        self.at("normal behavior")
        tick = T("Faster growth returns", size=26, color=TEXT, weight=BOLD).move_to([2.95, 1.95, 0])
        self.play(FadeOut(cell), FadeOut(rescue_strip), FadeOut(r_lab), run_time=0.25)
        self.play(FadeIn(dish), FadeIn(tick),
                  sim_t.animate.set_value(7.2), run_time=max(0.8, 16.2 - self.elapsed()), rate_func=linear)
        self.finish()


class S03HsRemove(SpokenScene):
    """Hex hops to High school; TEAL gene -> arrow -> GOLD dots; remove gene -> dots decay; off-target dashed; intact dish."""
    def construct(self):
        badge = level_badge(0)  # Start on Grade 7 so hop is visible
        stag = schematic_tag()
        cell = build_genome_cell(center=(-0.2, -0.25, 0), radius=2.35, gene_present=True, protein_count=0)
        self.add(badge, stag, cell)

        # Hop to High school on "genes carry instructions"
        self.at("genes carry instructions")
        hop_badge(self, badge, 1, run_time=0.6)

        # Moving arrow from TEAL gene to GOLD protein dots
        p_target = np.array([cell.cell_bg.get_center()[0], cell.cell_bg.get_center()[1] - 0.95, 0])
        arrow = Arrow(cell.target_pos + DOWN * 0.22, p_target + UP * 0.35,
                      color=TEAL, stroke_width=4.5, buff=0.05)
        arrow.layout_ok = True
        rng = np.random.default_rng(31)
        pdots = VGroup(*[
            Dot(p_target + np.array([rng.uniform(-0.95, 0.95), rng.uniform(-0.32, 0.32), 0]),
                radius=0.085, color=GOLD)
            for _ in range(9)
        ])
        for d in pdots:
            d.layout_ok = True
        p_lab = T("Protein", size=26, color=GOLD, weight=BOLD).next_to(pdots, DOWN, buff=0.14)
        self.play(GrowArrow(arrow), run_time=0.55)
        self.play(LaggedStart(*[FadeIn(d, scale=0.6) for d in pdots], lag_ratio=0.1), FadeIn(p_lab), run_time=1.0)

        # Remove gene; production stops, existing GOLD dots fade away
        self.at("remove the gene")
        gap = DashedVMobject(
            RoundedRectangle(corner_radius=0.06, width=cell.seg_w, height=cell.seg_h,
                             stroke_color=TEAL, stroke_width=2.6, fill_opacity=0).move_to(cell.target_pos),
            num_dashes=14,
        )
        gap.layout_ok = True
        self.play(
            cell.target_seg.animate.shift(UP * 0.7).set_opacity(0),
            FadeIn(gap),
            FadeOut(arrow),
            run_time=0.65,
        )
        self.play(
            LaggedStart(*[FadeOut(d, scale=0.5) for d in pdots], lag_ratio=0.14),
            FadeOut(p_lab),
            run_time=2.8,
        )

        # Off-target dashed outline + tag 'maybe changed too' cleanly above the cell rim
        self.at("can also hit other genes")
        off_dashed = DashedVMobject(
            RoundedRectangle(corner_radius=0.06, width=cell.seg_w, height=cell.seg_h,
                             stroke_color=GRAY_CELL, stroke_width=3.0,
                             fill_color=GRAY_CELL, fill_opacity=0.15).move_to(cell.off_pos),
            num_dashes=14,
        )
        off_dashed.layout_ok = True
        off_lab = T("maybe changed too", size=24, color=TEXT, weight=BOLD).move_to(
            [cell.cell_bg.get_center()[0] + 0.35, cell.cell_bg.get_top()[1] + 0.34, 0]
        )
        self.play(Transform(cell.off_seg, off_dashed), FadeIn(off_lab), run_time=0.85)
        # Keep the off-target segment highlighted subtly while sentence finishes
        rem_t = max(0.2, self.t_of("keep a dish") - self.elapsed())
        self.play(cell.off_seg.animate.set_stroke(color=TEXT), rate_func=there_and_back, run_time=rem_t)

        # Slide left and show matched 'Gene intact' dish at right with live dividing cells + GOLD dots
        self.at("keep a dish")
        sim_t = ValueTracker(0.0)
        sim_rem = CellSim(n_start=8, birth_times=[1.2, 2.5], seed=41, cell_r=0.115)
        sim_int = CellSim(n_start=8, birth_times=[0.5, 1.0, 1.5, 2.0, 2.5], seed=42, cell_r=0.115)
        d_rem = build_dish_mobject((-2.75, -0.45, 0), radius=1.90, sim=sim_rem, t_tracker=sim_t,
                                   label="Gene removed", label_size=28, show_gold_dots=0)
        d_int = build_dish_mobject((2.75, -0.45, 0), radius=1.90, sim=sim_int, t_tracker=sim_t,
                                   label="Gene intact", label_size=28, show_gold_dots=10, seed=43)
        self.play(FadeOut(cell), FadeOut(gap), FadeOut(off_lab), run_time=0.25)
        self.play(
            FadeIn(d_rem), FadeIn(d_int),
            sim_t.animate.set_value(2.8),
            run_time=max(0.8, 17.0 - self.elapsed()),
            rate_func=linear,
        )
        self.finish()


class S04HsRestore(SpokenScene):
    """Split altered cells into two matched dishes -> carriers deliver working copy vs empty -> seed 3 dishes."""
    def construct(self):
        badge = level_badge(1)
        stag = schematic_tag()
        sim_t = ValueTracker(0.0)
        sim_src = CellSim(n_start=10, birth_times=[1.0, 2.4, 3.8], seed=50, cell_r=0.12)
        src = build_dish_mobject((-3.9, -0.25, 0), radius=1.45, sim=sim_src, t_tracker=sim_t,
                                 label="Gene removed", label_size=26)
        self.add(badge, stag, src)

        # Split into two matched fresh dishes
        self.at("split the altered cells")
        sim_a = CellSim(n_start=8, birth_times=[1.2, 2.8], seed=51, cell_r=0.12)
        sim_b = CellSim(n_start=8, birth_times=[1.3, 3.0], seed=52, cell_r=0.12)
        d_a = build_dish_mobject((0.2, 0.72, 0), radius=1.18, sim=sim_a, t_tracker=sim_t,
                                 label="Working copy", label_pos=UP, label_size=24)
        d_b = build_dish_mobject((3.65, 0.72, 0), radius=1.18, sim=sim_b, t_tracker=sim_t,
                                 label="Empty carrier", label_pos=UP, label_size=24)
        arr_a = Arrow(src.outer.get_right() + RIGHT * 0.1, d_a.outer.get_left() + LEFT * 0.1, color=GRAY_CELL, stroke_width=3.5)
        arr_b = CurvedArrow(
            src.outer.get_bottom() + RIGHT * 0.45 + DOWN * 0.05,
            d_b.outer.get_bottom() + LEFT * 0.45 + DOWN * 0.05,
            color=GRAY_CELL, stroke_width=3.5, angle=0.18,
        )
        arr_a.layout_ok = True
        arr_b.layout_ok = True
        self.play(GrowArrow(arr_a), Create(arr_b), FadeIn(d_a), FadeIn(d_b),
                  sim_t.animate.set_value(1.5), run_time=1.0, rate_func=linear)

        # Delivery carriers approach: TEAL gene copy in one, empty in the other
        self.at("working copy")
        c_full = VGroup(
            Circle(radius=0.34, stroke_color=CARRIER_COL, stroke_width=3.0, fill_color=DISH_FILL, fill_opacity=0.95),
            RoundedRectangle(corner_radius=0.04, width=0.38, height=0.16, stroke_color=TEAL, stroke_width=2.0,
                             fill_color=TEAL, fill_opacity=0.95),
        ).move_to([0.2, -2.05, 0])
        c_empty = VGroup(
            Circle(radius=0.34, stroke_color=CARRIER_COL, stroke_width=3.0, fill_color=DISH_FILL, fill_opacity=0.95),
        ).move_to([3.65, -2.05, 0])
        for m in (c_full, c_empty):
            for sub in m:
                sub.layout_ok = True
        self.play(FadeIn(c_full), FadeIn(c_empty), run_time=0.45)
        self.play(
            c_full.animate.move_to([0.2, -0.58, 0]),
            c_empty.animate.move_to([3.65, -0.58, 0]),
            sim_t.animate.set_value(2.4),
            run_time=0.85,
            rate_func=smooth,
        )

        # Zoom into Working copy cell (shows TEAL rescue strip + original gap + dashed off-target + GOLD dots)
        cell_copy = build_genome_cell(center=(0.2, -0.55, 0), radius=1.85, gene_present=False,
                                      off_target_dashed=True, rescue_strip=True, protein_count=7, protein_seed=53,
                                      show_off_target_label=True, label="Working copy added")
        self.play(
            FadeOut(src), FadeOut(arr_a), FadeOut(arr_b), FadeOut(d_a), FadeOut(d_b),
            FadeOut(c_full), FadeOut(c_empty),
            run_time=0.25,
        )
        self.play(FadeIn(cell_copy), run_time=0.30)
        self.wait(max(0.2, self.t_of("same treatment") - self.elapsed()))

        # Zoom into No copy added cell (same gap & dashed off-target, NO rescue strip, NO GOLD dots)
        self.at("same treatment")
        cell_none = build_genome_cell(center=(0.2, -0.55, 0), radius=1.85, gene_present=False,
                                      off_target_dashed=True, rescue_strip=False, protein_count=0,
                                      show_off_target_label=True, label="No copy added")
        self.play(FadeOut(cell_copy), run_time=0.22)
        self.play(FadeIn(cell_none), run_time=0.35)
        self.wait(max(0.2, self.t_of("delivery alone") - self.elapsed()))

        # Seed three fresh matched measurement dishes (equal starts, final growth NOT revealed yet)
        self.at("delivery alone")
        s_i, s_c, s_n = make_three_sims()
        t_zero = ValueTracker(0.0)
        d0 = build_dish_mobject((DISH_XS[0], -0.25, 0), radius=1.22, sim=s_i, t_tracker=t_zero, label=DISH_LABELS[0], label_size=24)
        d1 = build_dish_mobject((DISH_XS[1], -0.25, 0), radius=1.22, sim=s_c, t_tracker=t_zero, label=DISH_LABELS[1], label_size=24)
        d2 = build_dish_mobject((DISH_XS[2], -0.25, 0), radius=1.22, sim=s_n, t_tracker=t_zero, label=DISH_LABELS[2], label_size=24)
        self.play(FadeOut(cell_none), run_time=0.25)
        self.play(FadeIn(d0), FadeIn(d1), FadeIn(d2), run_time=0.40)
        self.play(t_zero.animate.set_value(0.05), run_time=max(0.4, 16.9 - self.elapsed()), rate_func=linear)
        self.finish()


class S05HsUses(SpokenScene):
    """Hold reduced dishes; three small schematic job objects pop in and pulse once each."""
    def construct(self):
        badge = level_badge(1)
        stag = schematic_tag()
        s_i, s_c, s_n = make_three_sims()
        t0 = ValueTracker(0.0)
        dishes = VGroup(
            build_dish_mobject((DISH_XS[0], 1.15, 0), radius=0.80, sim=s_i, t_tracker=t0, label="Intact", label_size=22),
            build_dish_mobject((DISH_XS[1], 1.15, 0), radius=0.80, sim=s_c, t_tracker=t0, label="Working copy", label_size=22),
            build_dish_mobject((DISH_XS[2], 1.15, 0), radius=0.80, sim=s_n, t_tracker=t0, label="No copy", label_size=22),
        )
        self.add(badge, stag, dishes)

        # 1. Cell biologist: pair of dividing cells
        c_div = VGroup(
            Circle(radius=0.38, stroke_color=GRAY_CELL, stroke_width=3.0, fill_color=DISH_FILL, fill_opacity=0.9),
            Circle(radius=0.38, stroke_color=GRAY_CELL, stroke_width=3.0, fill_color=DISH_FILL, fill_opacity=0.9).shift(RIGHT * 0.56),
        ).move_to([-3.65, -1.35, 0])
        l1 = T("Cell biologist", size=26, color=TEXT, weight=BOLD).next_to(c_div, DOWN, buff=0.22)
        g1 = VGroup(c_div, l1)

        # 2. Neuroscientist: cell with signal dot arriving
        n_cell = Circle(radius=0.45, stroke_color=GRAY_CELL, stroke_width=3.0, fill_color=DISH_FILL, fill_opacity=0.9).move_to([0.25, -1.35, 0])
        n_sig = Dot([0.25 - 0.85, -1.35 + 0.32, 0], radius=0.10, color=GOLD)
        n_arr = Arrow(n_sig.get_center() + RIGHT * 0.08, n_cell.get_left() + UP * 0.14, color=GOLD, stroke_width=3.0, buff=0.05)
        n_arr.layout_ok = True
        l2 = T("Neuroscientist", size=26, color=TEXT, weight=BOLD).next_to(n_cell, DOWN, buff=0.22)
        g2 = VGroup(n_cell, n_sig, n_arr, l2)

        # 3. Plant biologist: plant-cell culture dish (rounded square wall cells)
        p_rim = Circle(radius=0.58, stroke_color=DISH_RIM, stroke_width=3.0, fill_color=DISH_FILL, fill_opacity=0.9).move_to([3.95, -1.35, 0])
        p_cells = VGroup(*[
            RoundedRectangle(corner_radius=0.04, width=0.28, height=0.22,
                             stroke_color=GRAY_CELL, stroke_width=2.0, fill_color=GRAY_CELL, fill_opacity=0.2)
            for _ in range(4)
        ]).arrange_in_grid(rows=2, cols=2, buff=0.07).move_to(p_rim)
        l3 = T("Plant biologist", size=26, color=TEXT, weight=BOLD).next_to(p_rim, DOWN, buff=0.22)
        g3 = VGroup(p_rim, p_cells, l3)

        for g in (g1, g2, g3):
            for m in g.family_members_with_points():
                if not isinstance(m, Text):
                    m.layout_ok = True

        self.at("cell biologists")
        self.play(FadeIn(g1, scale=0.85), t0.animate.set_value(0.2), run_time=0.45)
        self.play(c_div.animate.scale(1.12), rate_func=there_and_back, run_time=0.30)

        self.at("neuroscientists")
        self.play(FadeIn(g2, scale=0.85), t0.animate.set_value(0.45), run_time=0.45)
        self.play(n_sig.animate.shift(RIGHT * 0.30 + DOWN * 0.12), rate_func=there_and_back, run_time=0.35)

        self.at("plant biologists")
        self.play(FadeIn(g3, scale=0.85), t0.animate.set_value(0.70), run_time=0.45)
        self.play(p_rim.animate.scale(1.10), rate_func=there_and_back, run_time=0.30)

        self.wait(max(0.2, 7.9 - self.elapsed()))
        self.play(FadeOut(g1), FadeOut(g2), FadeOut(g3), run_time=0.45)
        self.finish()


class S06ColMeasure(SpokenScene):
    """Hex hops to College; live cell counts drive GRAY total bars -> outline start + WHITE net gain lift."""
    def construct(self):
        badge = level_badge(1)  # start High school
        stag = schematic_tag()
        s_i, s_c, s_n = make_three_sims()
        sims = [s_i, s_c, s_n]
        sim_t = ValueTracker(0.0)

        dishes = VGroup(*[
            build_dish_mobject((x, DISH_Y + 0.35, 0), radius=DISH_R, sim=s, t_tracker=sim_t,
                               label=lab, label_pos=UP, label_size=24)
            for x, s, lab in zip(DISH_XS, sims, DISH_LABELS)
        ])

        baseline = Line([DISH_XS[0] - 1.1, BAR_BASE_Y, 0], [DISH_XS[-1] + 1.1, BAR_BASE_Y, 0],
                        color=TEXT, stroke_width=3.0)
        baseline.layout_ok = True

        # Dynamic GRAY total-count bars synced to sim.count(sim_t)
        def make_gray_bar(idx):
            def builder():
                cnt = sims[idx].count(sim_t.get_value())
                h = max(0.08, cnt * BAR_UNIT_H)
                r = Rectangle(width=BAR_W, height=h, stroke_color=GRAY_CELL, stroke_width=2.0,
                              fill_color=BAR_GRAY, fill_opacity=0.90)
                r.move_to([DISH_XS[idx], BAR_BASE_Y + h / 2, 0])
                r.layout_ok = True
                return r
            return always_redraw(builder)

        gray_bars = VGroup(*[make_gray_bar(i) for i in range(3)])
        start_h = 8 * BAR_UNIT_H
        start_outlines = VGroup(*[
            Rectangle(width=BAR_W, height=start_h, stroke_color=TEXT, stroke_width=2.6, fill_opacity=0)
            .move_to([x, BAR_BASE_Y + start_h / 2, 0])
            for x in DISH_XS
        ])
        for o in start_outlines:
            o.layout_ok = True

        self.add(badge, stag, dishes, baseline, gray_bars)

        # Hop to College on "here we measure"
        self.at("here we measure")
        hop_badge(self, badge, 2, run_time=0.6)

        # Shared unnumbered time arrow from Start to End (kept clear of 'schematic')
        self.at("count the cells")
        time_line = Arrow([DISH_XS[0] - 0.65, BAR_BASE_Y - 0.52, 0],
                          [DISH_XS[-1] + 0.15, BAR_BASE_Y - 0.52, 0],
                          color=TEXT, stroke_width=3.0)
        time_line.layout_ok = True
        t_start = T("Start", size=22, color=TEXT).next_to(time_line.get_start(), DOWN, buff=0.08)
        t_end = T("End", size=22, color=TEXT).next_to(time_line.get_end(), DOWN, buff=0.08)
        self.play(FadeIn(time_line), FadeIn(t_start), FadeIn(t_end), run_time=0.45)

        # Grow cells & gray bars together over the same interval
        self.play(sim_t.animate.set_value(1.0), run_time=max(1.2, self.t_of("subtract the starting count") - self.elapsed() - 0.3),
                  rate_func=linear)

        # Remove time arrow; show starting-count outline and fill net gain in WHITE
        self.play(FadeOut(time_line), FadeOut(t_start), FadeOut(t_end), FadeIn(start_outlines), run_time=0.40)

        self.at("subtract the starting count")
        white_segs = VGroup()
        for x, s in zip(DISH_XS, sims):
            net = s.count(1.0) - s.n_start
            h = net * BAR_UNIT_H
            w = Rectangle(width=BAR_W, height=h, stroke_color=INC_WHITE, stroke_width=2.5,
                          fill_color=INC_WHITE, fill_opacity=0.92)
            w.move_to([x, BAR_BASE_Y + start_h + h / 2, 0])
            w.layout_ok = True
            white_segs.add(w)
        formula = T("Final count − starting count = net gain", size=26, color=TEXT, weight=BOLD).move_to(
            [DISH_XS[1], BAR_BASE_Y - 0.65, 0]
        )
        self.play(FadeIn(white_segs), FadeIn(formula), run_time=0.65)
        self.wait(0.35)

        # Move only the WHITE net-gain segments down to the shared baseline
        self.play(
            FadeOut(gray_bars), FadeOut(start_outlines),
            *[w.animate.move_to([x, BAR_BASE_Y + w.height / 2, 0]) for w, x in zip(white_segs, DISH_XS)],
            swap(formula, T("Increase in cell number", size=24, color=TEXT, weight=BOLD).move_to([DISH_XS[1], BAR_BASE_Y - 0.65, 0]), run_time=0.65),
            run_time=0.85,
            rate_func=smooth,
        )
        self.wait(max(0.2, 13.6 - self.elapsed()))
        self.finish()


class S07ColPredict(SpokenScene):
    """Briefly show equal GRAY starts -> restore WHITE net-gain bars -> trace intact/copy match -> ask question."""
    def construct(self):
        badge = level_badge(2)
        stag = schematic_tag()
        s_i, s_c, s_n = make_three_sims()
        sims = [s_i, s_c, s_n]
        t_end = ValueTracker(0.0)
        drift_t = ValueTracker(0.0)

        dishes = VGroup(*[
            build_dish_mobject((x, DISH_Y + 0.35, 0), radius=DISH_R, sim=s, t_tracker=t_end,
                               drift_tracker=drift_t, label=lab, label_pos=UP, label_size=24, drift_amp=0.04)
            for x, s, lab in zip(DISH_XS, sims, DISH_LABELS)
        ])

        baseline = Line([DISH_XS[0] - 1.1, BAR_BASE_Y, 0], [DISH_XS[-1] + 1.1, BAR_BASE_Y, 0],
                        color=TEXT, stroke_width=3.0)
        baseline.layout_ok = True

        # Start by briefly showing equal GRAY starting bars (matched to 8 cells in dishes)
        start_h = 8 * BAR_UNIT_H
        gray_starts = VGroup(*[
            Rectangle(width=BAR_W, height=start_h, stroke_color=TEXT, stroke_width=2.6,
                      fill_color=BAR_GRAY, fill_opacity=0.88).move_to([x, BAR_BASE_Y + start_h / 2, 0])
            for x in DISH_XS
        ])
        for g in gray_starts:
            g.layout_ok = True
        eq_lab = T("Equal starting counts", size=24, color=TEXT, weight=BOLD).move_to([DISH_XS[1], BAR_BASE_Y - 0.55, 0])

        self.add(badge, stag, dishes, baseline, gray_starts, eq_lab)
        self.play(drift_t.animate.set_value(2.2), run_time=max(0.8, self.t_of("of the altered groups") - self.elapsed()),
                  rate_func=linear)

        # Restore WHITE net-increase bars and advance dishes to final counts
        self.at("of the altered groups")
        wb_grp, white_bars, tags, _, axis_lab = build_white_bars(s_i, s_c, s_n, t_val=1.0, base_y=BAR_BASE_Y + 0.15)
        self.play(FadeOut(gray_starts), FadeOut(eq_lab), FadeOut(baseline), run_time=0.25)
        self.play(
            FadeIn(wb_grp),
            t_end.animate.set_value(1.0),
            drift_t.animate.set_value(4.5),
            run_time=0.85,
            rate_func=linear,
        )

        # Trace across matching heights for intact and working-copy
        top_y = white_bars[0].get_top()[1]
        trace = DashedLine([DISH_XS[0] - 0.75, top_y, 0], [DISH_XS[1] + 0.75, top_y, 0],
                           color=GOLD, stroke_width=3.5, dash_length=0.14)
        trace.layout_ok = True
        self.play(Create(trace), drift_t.animate.set_value(6.5), run_time=max(0.6, self.t_of("what does that suggest") - self.elapsed()),
                  rate_func=linear)

        # Show question in bottom band (use swap so no crossfade overlap)
        self.at("what does that suggest")
        q = T("What likely caused slow growth?", size=30, color=GOLD, weight=BOLD).move_to([-0.6, -3.22, 0])
        self.play(swap(axis_lab, q, run_time=0.55), drift_t.animate.set_value(8.5),
                  run_time=max(0.6, 13.1 - self.elapsed()), rate_func=linear)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "What likely caused slow growth?"
    SECONDS = 4.5
    RING_AT = (5.82, -1.52, 0)

    def construct(self):
        badge = level_badge(2)
        s_i, s_c, s_n = make_three_sims()
        sims = [s_i, s_c, s_n]
        t_end = ValueTracker(1.0)
        drift_t = ValueTracker(8.5)
        dishes = VGroup(*[
            build_dish_mobject((x, DISH_Y + 0.35, 0), radius=DISH_R, sim=s, t_tracker=t_end,
                               drift_tracker=drift_t, label=lab, label_pos=UP, label_size=24, drift_amp=0.055)
            for x, s, lab in zip(DISH_XS, sims, DISH_LABELS)
        ])
        wb_grp, white_bars, tags, baseline, axis_lab = build_white_bars(s_i, s_c, s_n, t_val=1.0, base_y=BAR_BASE_Y + 0.15)
        top_y = white_bars[0].get_top()[1]
        trace = DashedLine([DISH_XS[0] - 0.75, top_y, 0], [DISH_XS[1] + 0.75, top_y, 0],
                           color=GOLD, stroke_width=3.5, dash_length=0.14)
        trace.layout_ok = True
        stag = schematic_tag()
        q = T(self.QUESTION, size=30, color=GOLD, weight=BOLD).move_to([-0.6, -3.22, 0])
        ring, run = countdown(self.SECONDS, center=self.RING_AT, radius=0.38)
        self.add(badge, t_end, drift_t, dishes, baseline, white_bars, tags, trace, stag, q, ring)
        self.play(
            run,
            drift_t.animate(run_time=self.SECONDS, rate_func=linear).set_value(8.5 + self.SECONDS * 1.35),
        )
        self.finish()


class S09ColAnswer(SpokenScene):
    """Highlight shared gap & off-target in both altered groups; show rescue copy GOLD dots; trace matching recovery."""
    def construct(self):
        badge = level_badge(2)
        stag = schematic_tag()
        s_i, s_c, s_n = make_three_sims()
        sims = [s_i, s_c, s_n]
        t_end = ValueTracker(1.0)
        drift_t = ValueTracker(0.0)

        dishes = VGroup(*[
            build_dish_mobject((x, DISH_Y + 0.35, 0), radius=DISH_R, sim=s, t_tracker=t_end,
                               drift_tracker=drift_t, label=lab, label_pos=UP, label_size=24, drift_amp=0.04)
            for x, s, lab in zip(DISH_XS, sims, DISH_LABELS)
        ])
        wb_grp, white_bars, tags, baseline, axis_lab = build_white_bars(s_i, s_c, s_n, t_val=1.0, base_y=BAR_BASE_Y + 0.15)
        self.add(badge, stag, dishes, wb_grp)

        self.play(drift_t.animate.set_value(2.2), run_time=max(0.6, self.t_of("anything else") - self.elapsed()), rate_func=linear)

        # Highlight identical missing TEAL gap & dashed off-target in BOTH altered groups
        self.at("anything else")
        mini_cells = VGroup()
        for idx, rescue in ((1, False), (2, False)):
            mc = build_genome_cell(center=(DISH_XS[idx], -1.52, 0), radius=0.72,
                                   gene_present=False, off_target_dashed=True, rescue_strip=rescue)
            mini_cells.add(mc)
        same_note = T("Same gap & off-target", size=24, color=TEXT, weight=BOLD).move_to([2.45, -2.56, 0])
        self.play(FadeOut(wb_grp), run_time=0.22)
        self.play(FadeIn(mini_cells), FadeIn(same_note), drift_t.animate.set_value(4.5), run_time=0.60)

        # On 'only the working copy differs', show TEAL rescue strip + GOLD dots only in working copy
        self.at("only the working copy differs")
        mc_rescued = build_genome_cell(center=(DISH_XS[1], -1.52, 0), radius=0.72,
                                       gene_present=False, off_target_dashed=True, rescue_strip=True,
                                       protein_count=5, protein_seed=91)
        self.play(Transform(mini_cells[0], mc_rescued), drift_t.animate.set_value(6.5), run_time=0.75)

        # On 'only that group recovered', bring back WHITE bars & trace matching increase
        self.at("only that group recovered")
        wb_grp2, white_bars2, _, _, _ = build_white_bars(s_i, s_c, s_n, t_val=1.0, base_y=BAR_BASE_Y + 0.15)
        top_y = white_bars2[0].get_top()[1]
        trace = DashedLine([DISH_XS[0] - 0.75, top_y, 0], [DISH_XS[1] + 0.75, top_y, 0],
                           color=GOLD, stroke_width=3.5, dash_length=0.14)
        trace.layout_ok = True
        self.play(FadeOut(mini_cells), FadeOut(same_note), run_time=0.22)
        self.play(
            FadeIn(wb_grp2), Create(trace),
            drift_t.animate.set_value(8.5),
            run_time=max(0.7, 13.3 - self.elapsed()),
            rate_func=linear,
        )
        self.finish()


class S10GradCheckProtein(SpokenScene):
    """Hex hops to Graduate. 'If growth stays slow' -> blot bands -> 'Too little' -> 'Misfolded' -> 'Misplaced'."""
    def construct(self):
        badge = level_badge(2)  # start College
        stag = schematic_tag()
        case_tag = chip("If growth stays slow", color=GOLD, size=26, fill_opacity=0.16).move_to([0.9, 2.75, 0])

        # Left side: small comparison bars showing working copy STILL short
        base_y = -2.15
        xs = [-4.65, -3.15, -1.65]
        hs = [1.45, 0.48, 0.48]
        blabs = ["Intact", "Copy", "No copy"]
        bars = VGroup()
        for x, h, lb in zip(xs, hs, blabs):
            r = Rectangle(width=0.95, height=h, stroke_color=INC_WHITE, stroke_width=2.2,
                          fill_color=INC_WHITE, fill_opacity=0.92).move_to([x, base_y + h / 2, 0])
            r.layout_ok = True
            t = T(lb, size=22, color=TEXT).move_to([x, base_y - 0.30, 0])
            bars.add(VGroup(r, t))
        bline = Line([xs[0] - 0.7, base_y, 0], [xs[-1] + 0.7, base_y, 0], color=TEXT, stroke_width=2.8)
        bline.layout_ok = True
        left_panel = VGroup(bline, bars)

        self.add(badge, stag, case_tag, left_panel)

        # Hop to Graduate on "if growth stays"
        self.at("if growth stays")
        hop_badge(self, badge, 3, run_time=0.6)

        # Antibody blot with equal total protein wells
        self.at("antibody")
        blot = build_antibody_blot(center=(2.45, -0.35, 0), left_label="Gene intact", right_label="Working copy",
                                   left_alpha=0.90, right_alpha=0.90)
        self.play(FadeIn(blot.frame), FadeIn(blot[1]), FadeIn(blot.well_l), FadeIn(blot.well_r),
                  FadeIn(blot.left_lab), FadeIn(blot.right_lab), run_time=0.65)

        # Brighter band means more -> show matched bands, then dim right band ('Too little')
        self.at("brighter band means more")
        self.play(FadeIn(blot.band_l), FadeIn(blot.band_r), run_time=0.55)
        self.wait(0.35)
        too_little = T("Too little", size=26, color=GOLD, weight=BOLD).next_to(blot.band_r, UP, buff=0.18)
        self.play(blot.band_r.animate.set_fill(opacity=0.22), FadeIn(too_little), run_time=0.70)
        self.wait(max(0.2, self.t_of("even then") - self.elapsed()))

        # Clear blot cleanly before introducing shape and location failures
        self.at("even then")
        self.play(FadeOut(blot), FadeOut(too_little), run_time=0.35)

        # Show Misfolded protein symbol vs normal shape (top row, clear of bottom row)
        self.at("misfolded")
        good_shape = RoundedRectangle(corner_radius=0.20, width=0.95, height=0.95,
                                      stroke_color=GOLD, stroke_width=3.8, fill_color=GOLD, fill_opacity=0.35).move_to([1.15, 1.15, 0])
        bad_shape = Polygon(
            [3.45, 1.58, 0], [4.10, 1.42, 0], [4.45, 0.85, 0], [3.75, 1.10, 0],
            [3.25, 0.72, 0], [3.58, 1.25, 0],
            stroke_color=GOLD, stroke_width=3.8, fill_color=GOLD, fill_opacity=0.35,
        )
        good_shape.layout_ok = True
        bad_shape.layout_ok = True
        g_lab = T("Normal shape", size=23, color=TEXT, weight=BOLD).next_to(good_shape, DOWN, buff=0.16)
        b_lab = T("Misfolded", size=23, color=GOLD, weight=BOLD).next_to(bad_shape, DOWN, buff=0.16)
        misf_grp = VGroup(good_shape, bad_shape, g_lab, b_lab)
        self.play(FadeIn(misf_grp), run_time=0.38)
        self.wait(max(0.1, self.t_of("misplaced") - self.elapsed()))

        # Show Misplaced GOLD dots outside normal region (bottom row, zero overlap with Misfolded)
        self.at("misplaced")
        c_norm = Circle(radius=0.92, stroke_color=GRAY_CELL, stroke_width=3.0, fill_color=DISH_FILL, fill_opacity=0.95).move_to([1.15, -1.35, 0])
        c_misp = Circle(radius=0.92, stroke_color=GRAY_CELL, stroke_width=3.0, fill_color=DISH_FILL, fill_opacity=0.95).move_to([3.85, -1.35, 0])
        reg_norm = Circle(radius=0.38, stroke_color=TEXT, stroke_width=2.0, stroke_opacity=0.65, fill_opacity=0).move_to([1.15, -1.35, 0])
        reg_misp = Circle(radius=0.38, stroke_color=TEXT, stroke_width=2.0, stroke_opacity=0.65, fill_opacity=0).move_to([3.85, -1.35, 0])
        for m in (c_norm, c_misp, reg_norm, reg_misp):
            m.layout_ok = True
        rng = np.random.default_rng(104)
        dots_norm = VGroup(*[
            Dot([1.15 + rng.uniform(-0.20, 0.20), -1.35 + rng.uniform(-0.20, 0.20), 0], radius=0.068, color=GOLD)
            for _ in range(5)
        ])
        dots_misp = VGroup(*[
            Dot([3.85 + 0.64 * np.cos(a), -1.35 + 0.64 * np.sin(a), 0], radius=0.068, color=GOLD)
            for a in np.linspace(0.3, TAU - 0.3, 5)
        ])
        for d in (*dots_norm, *dots_misp):
            d.layout_ok = True
        ln = T("Normal spot", size=23, color=TEXT, weight=BOLD).next_to(c_norm, DOWN, buff=0.16)
        lm = T("Misplaced", size=23, color=GOLD, weight=BOLD).next_to(c_misp, DOWN, buff=0.16)
        misp_grp = VGroup(c_norm, c_misp, reg_norm, reg_misp, dots_norm, dots_misp, ln, lm)
        self.play(FadeIn(misp_grp), run_time=0.45)
        self.wait(max(0.2, 20.1 - self.elapsed()))
        self.finish()


class S11GradLimits(SpokenScene):
    """'If growth recovers' -> excess protein compensation -> second removal method -> confirm protein gone -> expected vs normal."""
    def construct(self):
        badge = level_badge(3)
        stag = schematic_tag()
        case_tag = chip("If growth recovers", color=GOLD, size=26, fill_opacity=0.16).move_to([0.9, 2.75, 0])
        self.add(badge, stag, case_tag)

        # Part 1: Another defect (separate strip with notched cutout, offset from TEAL gap) + excess protein compensation
        cell = build_genome_cell(center=(-3.85, -0.35, 0), radius=1.62, gene_present=False,
                                 rescue_strip=True, notch_defect=False, protein_count=16, protein_seed=111)
        # Draw a separate second strip in the upper-right of the cell with a clear V-notch cut into the strip
        nx, ny = cell.cell_bg.get_center()[0] + 0.42, cell.cell_bg.get_center()[1] + 0.90
        notch_strip = Polygon(
            [nx - 0.72, ny + 0.11, 0],
            [nx - 0.16, ny + 0.11, 0],
            [nx, ny - 0.03, 0],
            [nx + 0.16, ny + 0.11, 0],
            [nx + 0.72, ny + 0.11, 0],
            [nx + 0.72, ny - 0.11, 0],
            [nx - 0.72, ny - 0.11, 0],
            stroke_color=GRAY_CELL, stroke_width=2.6, fill_color=GRAY_CELL, fill_opacity=0.26,
        )
        notch_strip.layout_ok = True
        notch_lab = T("Another defect", size=22, color=TEXT, weight=BOLD).move_to([nx + 0.18, cell.cell_bg.get_top()[1] + 0.30, 0])
        notch_ptr = Line([nx + 0.10, cell.cell_bg.get_top()[1] + 0.12, 0], [nx, ny + 0.14, 0],
                         color=GRAY_CELL, stroke_width=2.0)
        notch_ptr.layout_ok = True
        notch_grp = VGroup(notch_strip, notch_ptr, notch_lab)
        self.play(FadeIn(cell), FadeIn(notch_grp), run_time=0.55)

        self.at("excess protein")
        # WHITE net-increase bar between cell and blot (shows recovered growth)
        wb_base_y = -1.78
        wb_x = 0.42
        wb_line = Line([wb_x - 0.72, wb_base_y, 0], [wb_x + 0.72, wb_base_y, 0], color=TEXT, stroke_width=2.8)
        wb_bar = Rectangle(width=0.92, height=1.22, stroke_color=INC_WHITE, stroke_width=2.2,
                           fill_color=INC_WHITE, fill_opacity=0.92).move_to([wb_x, wb_base_y + 0.61, 0])
        wb_lab = T("Growth", size=22, color=TEXT, weight=BOLD).move_to([wb_x, wb_base_y - 0.34, 0])
        wb_line.layout_ok = True
        wb_bar.layout_ok = True
        wb_grp = VGroup(wb_line, wb_bar, wb_lab)

        blot = build_antibody_blot(center=(4.15, -0.15, 0), left_label="Intact", right_label="Copy",
                                   left_alpha=0.50, right_alpha=1.0, width=3.45, height=2.45)
        too_much = T("Too much", size=22, color=GOLD, weight=BOLD).next_to(blot.band_r, UP, buff=0.14).shift(LEFT * 0.08)

        # Dashed GOLD arrow routing from excess GOLD dots AROUND the notch straight to the WHITE net-increase bar
        comp_curve = ArcBetweenPoints(
            start=np.array([-2.85, -1.35, 0.0]),
            end=np.array([wb_x - 0.50, wb_base_y + 0.65, 0.0]),
            angle=0.52,
            color=GOLD, stroke_width=3.5,
        )
        comp_dashed = DashedVMobject(comp_curve, num_dashes=14)
        comp_tip = ArrowTriangleFilledTip(color=GOLD, length=0.18, width=0.15).move_to(
            np.array([wb_x - 0.50, wb_base_y + 0.65, 0.0])
        )
        comp_tip.rotate(0.25)
        comp_dashed.layout_ok = True
        comp_tip.layout_ok = True
        comp_arrow = VGroup(comp_dashed, comp_tip)
        comp_lab = T("Possible\ncompensation", size=22, color=GOLD, weight=BOLD, line_spacing=0.85).move_to([-1.52, -2.16, 0])
        self.play(FadeIn(wb_grp), FadeIn(blot), FadeIn(too_much), Create(comp_dashed), FadeIn(comp_tip), FadeIn(comp_lab), run_time=0.85)
        self.wait(max(0.2, self.t_of("remove the gene another way") - self.elapsed()))

        # Clear part 1 completely
        self.at("remove the gene another way")
        cell2 = build_genome_cell(center=(-2.55, -0.35, 0), radius=1.85, gene_present=True,
                                  off_target_dashed=False, rescue_strip=False, protein_count=0)
        # Distinct removal icon (X-scissors diamond marker) targeting the TEAL segment
        method2 = T("Method 2", size=24, color=TEAL, weight=BOLD).move_to([-2.55, 1.85, 0])
        icon = VGroup(
            RegularPolygon(n=4, radius=0.28, stroke_color=TEAL, stroke_width=3.0, fill_color=BG, fill_opacity=1.0),
            Line([-0.14, -0.14, 0], [0.14, 0.14, 0], color=TEAL, stroke_width=3.0),
            Line([-0.14, 0.14, 0], [0.14, -0.14, 0], color=TEAL, stroke_width=3.0),
        ).move_to(cell2.target_pos + UP * 0.72)
        for m in icon:
            m.layout_ok = True
        # Different gray segment (rightmost) gets dashed outline
        diff_seg = cell2.segs[4]
        diff_dashed = DashedVMobject(
            RoundedRectangle(corner_radius=0.06, width=cell2.seg_w, height=cell2.seg_h,
                             stroke_color=GRAY_CELL, stroke_width=2.8, fill_opacity=0).move_to(diff_seg.get_center()),
            num_dashes=14,
        )
        diff_dashed.layout_ok = True
        gap2 = DashedVMobject(
            RoundedRectangle(corner_radius=0.06, width=cell2.seg_w, height=cell2.seg_h,
                             stroke_color=TEAL, stroke_width=2.6, fill_opacity=0).move_to(cell2.target_pos),
            num_dashes=14,
        )
        gap2.layout_ok = True

        self.play(
            FadeOut(cell), FadeOut(notch_grp), FadeOut(wb_grp), FadeOut(blot), FadeOut(too_much),
            FadeOut(comp_arrow), FadeOut(comp_lab), FadeOut(case_tag),
            FadeIn(cell2), FadeIn(method2), FadeIn(icon),
            run_time=0.65,
        )
        self.play(
            cell2.target_seg.animate.shift(UP * 0.5).set_opacity(0),
            FadeIn(gap2),
            Transform(diff_seg, diff_dashed),
            run_time=0.75,
        )

        # Confirm protein is gone (empty GOLD band lane)
        self.at("confirm the protein is gone")
        blot2 = build_antibody_blot(center=(2.45, 1.15, 0), left_label="Intact", right_label="Method 2",
                                    left_alpha=0.88, right_alpha=0.0, width=3.6, height=1.85)
        self.play(FadeIn(blot2), run_time=0.55)

        # Slow growth should recur (Expected) — bar labels cleanly BELOW baseline
        self.at("slow growth should recur")
        base_y = -2.25
        bline = Line([0.65, base_y, 0], [4.35, base_y, 0], color=TEXT, stroke_width=2.8)
        bline.layout_ok = True
        b_int = Rectangle(width=0.95, height=1.18, stroke_color=INC_WHITE, stroke_width=2.2,
                          fill_color=INC_WHITE, fill_opacity=0.92).move_to([1.45, base_y + 0.59, 0])
        b_exp = Rectangle(width=0.95, height=0.40, stroke_color=INC_WHITE, stroke_width=2.2,
                          fill_color=INC_WHITE, fill_opacity=0.92).move_to([3.45, base_y + 0.20, 0])
        b_int.layout_ok = True
        b_exp.layout_ok = True
        tag_int = T("Intact", size=22, color=TEXT).move_to([1.45, base_y - 0.34, 0])
        tag_exp = T("Expected", size=22, color=TEXT, weight=BOLD).move_to([3.45, base_y - 0.34, 0])
        self.play(FadeIn(bline), FadeIn(b_int), FadeIn(b_exp), FadeIn(tag_int), FadeIn(tag_exp), run_time=0.55)

        # If it does not -> briefly swap tall bar 'If growth is normal', then return to 'Expected'
        self.at("if it does not")
        b_tall = Rectangle(width=0.95, height=1.18, stroke_color=GOLD, stroke_width=2.5,
                           fill_color=INC_WHITE, fill_opacity=0.92).move_to([3.45, base_y + 0.59, 0])
        b_tall.layout_ok = True
        tag_norm = T("If growth\nis normal", size=22, color=GOLD, weight=BOLD, line_spacing=0.82).move_to([3.45, base_y - 0.46, 0])
        self.play(Transform(b_exp, b_tall), swap(tag_exp, tag_norm, run_time=0.35), run_time=0.45)
        self.wait(0.45)
        b_back = Rectangle(width=0.95, height=0.40, stroke_color=INC_WHITE, stroke_width=2.2,
                           fill_color=INC_WHITE, fill_opacity=0.92).move_to([3.45, base_y + 0.20, 0])
        b_back.layout_ok = True
        tag_exp2 = T("Expected", size=22, color=TEXT, weight=BOLD).move_to([3.45, base_y - 0.34, 0])
        self.play(Transform(b_exp, b_back), swap(tag_norm, tag_exp2, run_time=0.35), run_time=0.45)
        self.finish()


class S12GradEnabled(SpokenScene):
    """Two small schematic objects: Human->Yeast shared gene functions (gray strips, NOT teal), and developmental signals."""
    def construct(self):
        badge = level_badge(3)
        stag = schematic_tag()
        t0 = ValueTracker(0.0)
        sim_small = CellSim(n_start=7, birth_times=[0.8, 1.8], seed=120, cell_r=0.12)
        dish_small = build_dish_mobject((-4.25, -0.55, 0), radius=1.05, sim=sim_small, t_tracker=t0,
                                        label="Cell dish", label_size=22)
        self.add(badge, stag, dish_small)

        # 1. Human cells -> Yeast (neutral GRAY gene strips, NOT TEAL)
        self.at("shared functions")
        d_hum = Circle(radius=0.80, stroke_color=DISH_RIM, stroke_width=2.8, fill_color=DISH_FILL, fill_opacity=0.95).move_to([-0.85, 0.72, 0])
        d_yst = Circle(radius=0.80, stroke_color=DISH_RIM, stroke_width=2.8, fill_color=DISH_FILL, fill_opacity=0.95).move_to([2.45, 0.72, 0])
        d_hum.layout_ok = True
        d_yst.layout_ok = True
        s_hum = RoundedRectangle(corner_radius=0.04, width=0.62, height=0.22,
                                 stroke_color=TEXT, stroke_width=2.2, fill_color=GRAY_CELL, fill_opacity=0.85).move_to(d_hum)
        s_yst = DashedVMobject(
            RoundedRectangle(corner_radius=0.04, width=0.62, height=0.22,
                             stroke_color=GRAY_CELL, stroke_width=2.2, fill_opacity=0).move_to(d_yst),
            num_dashes=10,
        )
        s_hum.layout_ok = True
        s_yst.layout_ok = True
        lh = T("Human cells", size=22, color=TEXT).next_to(d_hum, UP, buff=0.16)
        ly = T("Yeast", size=22, color=TEXT).next_to(d_yst, UP, buff=0.16)
        l_shared = T("Shared gene functions", size=24, color=TEXT, weight=BOLD).move_to([0.80, -0.42, 0])
        s_copy = s_hum.copy()
        self.play(FadeIn(d_hum), FadeIn(d_yst), FadeIn(s_hum), FadeIn(s_yst), FadeIn(lh), FadeIn(ly), FadeIn(l_shared),
                  t0.animate.set_value(1.2), run_time=0.55)
        self.play(s_copy.animate.move_to(d_yst), run_time=0.75, rate_func=smooth)

        # 2. Developmental signals: flat field of cells missing a pattern stripe, delivery dot restores locally
        self.at("signals")
        grid = VGroup()
        for r in range(3):
            for c_i in range(6):
                sq = Square(side_length=0.34, stroke_color=GRAY_CELL, stroke_width=1.6,
                            fill_color=GRAY_CELL, fill_opacity=(0.75 if r == 1 and c_i in (0, 5) else 0.14))
                sq.move_to([-0.25 + c_i * 0.40, -1.75 + (1 - r) * 0.40, 0])
                sq.layout_ok = True
                grid.add(sq)
        sig_dot = Dot([0.75, -1.75, 0], radius=0.11, color=GOLD)
        sig_dot.layout_ok = True
        l_dev = T("Developmental signals", size=24, color=TEXT, weight=BOLD).move_to([0.80, -2.65, 0])
        self.play(FadeIn(grid), FadeIn(sig_dot), FadeIn(l_dev), t0.animate.set_value(2.2), run_time=0.45)
        # Restore local stripe cells around the delivery dot
        self.play(
            grid[7].animate.set_fill(color=GOLD, opacity=0.75),
            grid[8].animate.set_fill(color=GOLD, opacity=0.75),
            grid[9].animate.set_fill(color=GOLD, opacity=0.75),
            run_time=0.65,
        )
        self.wait(0.25)
        self.play(FadeOut(d_hum), FadeOut(d_yst), FadeOut(s_hum), FadeOut(s_yst), FadeOut(s_copy),
                  FadeOut(lh), FadeOut(ly), FadeOut(l_shared),
                  FadeOut(grid), FadeOut(sig_dot), FadeOut(l_dev), run_time=0.45)
        self.finish()


class S13Close(SpokenScene):
    """Replay successful rescue in 3-dish panel, expand corner badge to HopLadder (here=3), fill 4 rungs on cues."""
    def construct(self):
        badge = level_badge(3)
        stag = schematic_tag()
        lad = make_full_ladder(here=3)
        self.add(badge, stag)

        # Build compact three-dish comparison panel at right (clear of expanded ladder text_w=5.35)
        s_i, s_c, s_n = make_three_sims()
        sims = [s_i, s_c, s_n]
        sim_t = ValueTracker(0.0)
        pxs = [1.85, 3.60, 5.35]
        dishes = VGroup(*[
            build_dish_mobject((x, 0.95, 0), radius=0.70, sim=s, t_tracker=sim_t,
                               label=lab, label_pos=UP, label_size=22, drift_amp=0.04)
            for x, s, lab in zip(pxs, sims, ["Intact", "Working copy", "No copy"])
        ])
        base_y = -2.05
        bline = Line([pxs[0] - 0.65, base_y, 0], [pxs[-1] + 0.65, base_y, 0], color=TEXT, stroke_width=2.8)
        bline.layout_ok = True
        b_int = Rectangle(width=0.84, height=1.35, stroke_color=INC_WHITE, stroke_width=2.2,
                          fill_color=INC_WHITE, fill_opacity=0.92).move_to([pxs[0], base_y + 0.675, 0])
        b_noc = Rectangle(width=0.84, height=0.45, stroke_color=INC_WHITE, stroke_width=2.2,
                          fill_color=INC_WHITE, fill_opacity=0.92).move_to([pxs[2], base_y + 0.225, 0])
        b_int.layout_ok = True
        b_noc.layout_ok = True
        copy_h = ValueTracker(0.45)

        def mk_copy_bar():
            h = copy_h.get_value()
            r = Rectangle(width=0.84, height=h, stroke_color=INC_WHITE, stroke_width=2.2,
                          fill_color=INC_WHITE, fill_opacity=0.92).move_to([pxs[1], base_y + h / 2, 0])
            r.layout_ok = True
            return r
        b_cop = always_redraw(mk_copy_bar)

        panel = VGroup(dishes, bline, b_int, b_noc, b_cop)
        self.add(panel)

        # Rung 0: "rescue"
        self.at("rescue")
        r0 = lad.fill(0, RUNG_TITLES[0])
        self.play(ReplacementTransform(badge, lad), FadeIn(r0), sim_t.animate.set_value(0.35), run_time=0.65)

        # Rung 1: "test"
        self.at("test")
        r1 = lad.fill(1, RUNG_TITLES[1])
        self.play(FadeIn(r1), sim_t.animate.set_value(0.55), run_time=0.40)

        # Rung 2: "caused"
        self.at("caused")
        r2 = lad.fill(2, RUNG_TITLES[2])
        self.play(FadeIn(r2), sim_t.animate.set_value(0.75), run_time=0.40)

        # Rung 3: "change" — and replay rescue bar rising to match Intact
        self.at("change")
        r3 = lad.fill(3, RUNG_TITLES[3])
        self.play(FadeIn(r3), copy_h.animate.set_value(1.35), sim_t.animate.set_value(1.0), run_time=0.85, rate_func=smooth)
        self.finish()


class S14End(EndCard):
    LINE = "Rescue experiments test what caused a change by restoring what was lost."
