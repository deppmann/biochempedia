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


# ---------------------------------------------------------------------------
# New helpers for repaired scenes (s04, s07, s08, s09, s10, s11)
# ---------------------------------------------------------------------------
def build_capsule_carrier(center=(0, 0, 0), has_gene=True, scale=1.0):
    """Simple capsule-shaped delivery carrier, with TEAL gene strip or hollow interior."""
    c = np.array([center[0], center[1], 0.0], dtype=float)
    shell = RoundedRectangle(
        corner_radius=0.22 * scale,
        width=0.96 * scale,
        height=0.44 * scale,
        stroke_color=CARRIER_COL,
        stroke_width=3.2,
        fill_color=DISH_FILL if not has_gene else "#1A2B36",
        fill_opacity=0.92 if has_gene else 0.35,
    ).move_to(c)
    shell.layout_ok = True
    g = VGroup(shell)
    if has_gene:
        gene = RoundedRectangle(
            corner_radius=0.04 * scale,
            width=0.50 * scale,
            height=0.18 * scale,
            stroke_color=TEAL,
            stroke_width=2.0,
            fill_color=TEAL,
            fill_opacity=0.95,
        ).move_to(c)
        gene.layout_ok = True
        g.add(gene)
        g.gene = gene
    else:
        inner = RoundedRectangle(
            corner_radius=0.16 * scale,
            width=0.72 * scale,
            height=0.26 * scale,
            stroke_color=GRAY_CELL,
            stroke_width=1.4,
            stroke_opacity=0.55,
            fill_opacity=0.0,
        ).move_to(c)
        inner.layout_ok = True
        g.add(inner)
        g.gene = None
    g.shell = shell
    return g


def build_mini_genome_strip(center=(0, 0, 0), width=1.95, seg_h=0.22,
                            gene_present=False, off_target_idx=0, show_rescue=False,
                            protein_count=0, seed=71):
    """Compact flat genome strip (no molecular structures)."""
    c = np.array([center[0], center[1], 0.0], dtype=float)
    n_segs = 5
    seg_gap = 0.04
    seg_w = (width - (n_segs - 1) * seg_gap) / n_segs
    x_start = c[0] - width / 2
    backbone = Line([x_start - 0.08, c[1], 0], [x_start + width + 0.08, c[1], 0],
                    color=GRAY_CELL, stroke_width=3.0)
    backbone.layout_ok = True
    segs = VGroup()
    target_idx = 2
    for i in range(n_segs):
        sx = x_start + i * (seg_w + seg_gap) + seg_w / 2
        if i == target_idx:
            if gene_present:
                r = RoundedRectangle(corner_radius=0.04, width=seg_w, height=seg_h,
                                     stroke_color=TEAL, stroke_width=2.2,
                                     fill_color=TEAL, fill_opacity=0.88).move_to([sx, c[1], 0])
            else:
                r = DashedVMobject(
                    RoundedRectangle(corner_radius=0.04, width=seg_w, height=seg_h,
                                     stroke_color=TEAL, stroke_width=2.2, fill_opacity=0).move_to([sx, c[1], 0]),
                    num_dashes=10,
                )
        elif off_target_idx is not None and i == off_target_idx:
            r = DashedVMobject(
                RoundedRectangle(corner_radius=0.04, width=seg_w, height=seg_h,
                                 stroke_color=GRAY_CELL, stroke_width=2.4,
                                 fill_color=GRAY_CELL, fill_opacity=0.14).move_to([sx, c[1], 0]),
                num_dashes=10,
            )
        else:
            r = RoundedRectangle(corner_radius=0.04, width=seg_w, height=seg_h,
                                 stroke_color=GRAY_CELL, stroke_width=1.6,
                                 fill_color=GRAY_CELL, fill_opacity=0.34).move_to([sx, c[1], 0])
        r.layout_ok = True
        segs.add(r)
    g = VGroup(backbone, segs)
    g.backbone = backbone
    g.segs = segs
    g.target_seg = segs[target_idx]
    g.off_seg = segs[off_target_idx] if off_target_idx is not None else None
    g.target_pos = np.array([x_start + target_idx * (seg_w + seg_gap) + seg_w / 2, c[1], 0])
    g.seg_w = seg_w
    g.seg_h = seg_h
    if show_rescue:
        ry = c[1] - seg_h * 1.95
        rb = Line([c[0] - seg_w * 0.95, ry, 0], [c[0] + seg_w * 0.95, ry, 0],
                  color=GRAY_CELL, stroke_width=2.6)
        rc = RoundedRectangle(corner_radius=0.04, width=seg_w, height=seg_h * 0.92,
                              stroke_color=TEAL, stroke_width=2.2,
                              fill_color=TEAL, fill_opacity=0.92).move_to([c[0], ry, 0])
        rb.layout_ok = True
        rc.layout_ok = True
        rgrp = VGroup(rb, rc)
        g.add(rgrp)
        g.rescue_strip = rgrp
    else:
        g.rescue_strip = None
    pdots = VGroup()
    if protein_count > 0:
        rng = np.random.default_rng(seed)
        py = c[1] - seg_h * 3.15 if show_rescue else c[1] - seg_h * 2.0
        for _ in range(protein_count):
            d = Dot([c[0] + rng.uniform(-width * 0.28, width * 0.28),
                     py + rng.uniform(-0.10, 0.10), 0],
                    radius=0.055, color=GOLD)
            d.layout_ok = True
            pdots.add(d)
        g.add(pdots)
    g.protein_dots = pdots
    return g


# Shared geometry for College % bar chart (s07, s08, s09)
COL_AXIS_X = -4.25
COL_Y0 = -2.25
COL_Y100 = 0.05
COL_H = COL_Y100 - COL_Y0
COL_Y50 = COL_Y0 + 0.5 * COL_H
COL_BAR_XS = [-2.65, -0.55, 1.55]
COL_BAR_W = 1.12
COL_DIV_X = 2.95
COL_EX_X = 4.45
COL_X_RIGHT = 5.55
COL_DISH_Y = 1.12
COL_DISH_R = 0.62
COL_COL_LABELS = ["Gene intact", "Working copy\nadded", "No copy\nadded"]


def build_college_chart(sim_intact, sim_copy, sim_nocopy, t_end_tracker, drift_tracker,
                        include_example=True, include_question=False):
    """Build the standardized College 'Net gain (% of normal)' bar chart reused by s07, s08, s09."""
    sims = [sim_intact, sim_copy, sim_nocopy]
    net_intact = max(1, sim_intact.count(1.0) - sim_intact.n_start)

    # Axes
    y_axis = Line([COL_AXIS_X, COL_Y0, 0], [COL_AXIS_X, COL_Y100 + 0.30, 0], color=TEXT, stroke_width=3.6)
    x_axis = Line([COL_AXIS_X, COL_Y0, 0], [COL_DIV_X - 0.15, COL_Y0, 0], color=TEXT, stroke_width=3.2)
    y_axis.layout_ok = True
    x_axis.layout_ok = True

    ticks = VGroup()
    tick_labels = VGroup()
    for val, yy in ((0, COL_Y0), (50, COL_Y50), (100, COL_Y100)):
        tk = Line([COL_AXIS_X - 0.14, yy, 0], [COL_AXIS_X, yy, 0], color=TEXT, stroke_width=3.0)
        tk.layout_ok = True
        ticks.add(tk)
        tl = T(f"{val}%", size=24, color=TEXT, weight=BOLD)
        tl.next_to(tk, LEFT, buff=0.12)
        tick_labels.add(tl)

    y_title = T("Net gain (% of normal)", size=23, color=TEXT, weight=BOLD).rotate(PI / 2)
    y_title.move_to([-5.58, (COL_Y0 + COL_Y100) / 2, 0])

    # Guide lines
    line_100 = DashedLine([COL_AXIS_X, COL_Y100, 0], [COL_X_RIGHT, COL_Y100, 0],
                          color=GRAY_CELL, stroke_width=2.8, dash_length=0.14)
    line_50 = DashedLine([COL_AXIS_X, COL_Y50, 0], [COL_X_RIGHT, COL_Y50, 0],
                         color=GRAY_CELL, stroke_width=1.8, stroke_opacity=0.50, dash_length=0.12)
    line_100.layout_ok = True
    line_50.layout_ok = True
    lab_100 = T("Normal (100%)", size=22, color=TEXT, weight=BOLD).move_to([COL_EX_X, COL_Y100 + 0.30, 0])

    # Dishes aligned above the three columns
    dishes = VGroup(*[
        build_dish_mobject((x, COL_DISH_Y, 0), radius=COL_DISH_R, sim=s,
                           t_tracker=t_end_tracker, drift_tracker=drift_tracker,
                           label=None, drift_amp=0.045)
        for x, s in zip(COL_BAR_XS, sims)
    ])

    # Experimental WHITE bars (strictly from simulation ratio)
    bars = VGroup()
    col_labels = VGroup()
    for x, s, lab in zip(COL_BAR_XS, sims, COL_COL_LABELS):
        net = max(1, s.count(1.0) - s.n_start)
        frac = net / net_intact
        h = frac * COL_H
        r = Rectangle(width=COL_BAR_W, height=h, stroke_color=INC_WHITE, stroke_width=2.5,
                      fill_color=INC_WHITE, fill_opacity=0.92).move_to([x, COL_Y0 + h / 2, 0])
        r.layout_ok = True
        bars.add(r)
        tl = T(lab, size=22, color=TEXT, weight=BOLD, line_spacing=0.84)
        tl.move_to([x, COL_Y0 - 0.18 - tl.height / 2, 0])
        col_labels.add(tl)

    # Vertical divider and Example: Partial (50%) column
    divider = Line([COL_DIV_X, COL_Y0 - 0.12, 0], [COL_DIV_X, COL_Y100 + 0.45, 0],
                   color=GRAY_CELL, stroke_width=2.0, stroke_opacity=0.65)
    divider.layout_ok = True
    ex_x_axis = Line([COL_DIV_X + 0.15, COL_Y0, 0], [COL_X_RIGHT, COL_Y0, 0],
                     color=GRAY_CELL, stroke_width=2.4, stroke_opacity=0.75)
    ex_x_axis.layout_ok = True
    ex_tag = T("Example", size=22, color=GRAY_CELL, weight=BOLD).move_to([COL_EX_X, COL_Y50 + 0.30, 0])
    ex_bar = DashedVMobject(
        Rectangle(width=COL_BAR_W, height=0.5 * COL_H,
                  stroke_color=GRAY_CELL, stroke_width=2.8,
                  fill_color=GRAY_CELL, fill_opacity=0.06).move_to([COL_EX_X, COL_Y0 + 0.25 * COL_H, 0]),
        num_dashes=26,
    )
    ex_bar.layout_ok = True
    ex_lab = T("Partial (50%)", size=22, color=TEXT, weight=BOLD)
    ex_lab.move_to([COL_EX_X, COL_Y0 - 0.18 - ex_lab.height / 2, 0])
    example_grp = VGroup(divider, ex_x_axis, ex_tag, ex_bar, ex_lab)

    question = T("What likely caused the slow growth?", size=30, color=GOLD, weight=BOLD).move_to([1.0, 2.68, 0])

    chart = VGroup(y_axis, x_axis, ticks, tick_labels, y_title, line_50, line_100, lab_100,
                   dishes, bars, col_labels)
    if include_example:
        chart.add(example_grp)
    if include_question:
        chart.add(question)

    chart.y_axis = y_axis
    chart.x_axis = x_axis
    chart.ticks = ticks
    chart.tick_labels = tick_labels
    chart.y_title = y_title
    chart.line_50 = line_50
    chart.line_100 = line_100
    chart.lab_100 = lab_100
    chart.dishes = dishes
    chart.bars = bars
    chart.col_labels = col_labels
    chart.example_grp = example_grp
    chart.divider = divider
    chart.ex_bar = ex_bar
    chart.ex_tag = ex_tag
    chart.ex_lab = ex_lab
    chart.question = question
    return chart


def _make_blot_image(lane_strengths, width_px=520, height_px=220, band_color=(212, 168, 67),
                     band_y_frac=0.58, band_sigma_y=0.055, band_height_scale=1.0, seed=7, stack=None):
    """Generate a realistic textured charcoal/slate western blot strip as uint8 RGBA array."""
    rng = np.random.default_rng(seed)
    n_lanes = len(lane_strengths)

    # Slightly noisy textured light-charcoal/slate membrane
    base = np.zeros((height_px, width_px, 4), dtype=np.float32)
    base[:, :, 0] = 54.0
    base[:, :, 1] = 62.0
    base[:, :, 2] = 72.0
    base[:, :, 3] = 255.0

    # Fine membrane grain + subtle horizontal/vertical sweep texture
    grain = rng.normal(0.0, 5.2, (height_px, width_px))
    low_y = rng.normal(0.0, 2.2, (height_px, 1))
    low_x = rng.normal(0.0, 1.8, (1, width_px))
    tex = grain + low_y + low_x
    for ch in range(3):
        base[:, :, ch] = np.clip(base[:, :, ch] + tex, 24, 248)

    # Subtle vertical lane dividers
    lane_w = width_px / n_lanes
    for i in range(1, n_lanes):
        dx = int(round(i * lane_w))
        base[:, max(0, dx - 1):min(width_px, dx + 1), :3] *= 0.80

    # Soft-edged Gaussian-blurred horizontal bands (not flat sharp boxes)
    yy = np.linspace(0.0, 1.0, height_px)[:, None]
    xx = np.linspace(0.0, 1.0, width_px)[None, :]
    sy = band_sigma_y * band_height_scale
    for i, strength in enumerate(lane_strengths):
        if strength <= 0.001:
            continue
        cx = (i + 0.5) / n_lanes
        hw = (0.31 / n_lanes)
        # Smooth super-Gaussian horizontally + Gaussian vertically with tiny organic warp
        y_warp = band_y_frac + 0.006 * np.sin(xx * TAU * 2.5 + i * 1.4)
        if stack:
            # many thin bands of varied thickness, identical in every lane (total protein)
            vert = np.zeros_like(y_warp * yy)
            for (yf, sg, amp) in stack:
                vert = np.maximum(vert, amp * np.exp(-0.5 * ((yy - (yf + (y_warp - band_y_frac))) / sg) ** 2))
        else:
            vert = np.exp(-0.5 * ((yy - y_warp) / sy) ** 2)
        horiz = np.exp(-0.5 * (np.abs((xx - cx) / hw) ** 5.2))
        band_noise = np.clip(1.0 + rng.normal(0.0, 0.08, (height_px, width_px)), 0.75, 1.25)
        alpha = np.clip(strength * vert * horiz * band_noise, 0.0, 0.96)
        for ch in range(3):
            base[:, :, ch] = base[:, :, ch] * (1.0 - alpha) + band_color[ch] * alpha

    # Crisp subtle dark edge vignette
    border = 2
    base[:border, :, :3] *= 0.65
    base[-border:, :, :3] *= 0.65
    base[:, :border, :3] *= 0.65
    base[:, -border:, :3] *= 0.65

    return np.clip(base, 0, 255).astype(np.uint8)


def build_realistic_blot(center=(0.0, -0.15, 0.0), width=6.6, target_h=2.55, loading_h=1.05,
                         lane_labels=("Intact", "Copy:\nnormal", "Copy:\nlow", "No copy"),
                         target_strengths=(0.95, 0.92, 0.30, 0.0),
                         loading_strengths=(0.82, 0.82, 0.82, 0.82),
                         label_size=22, gap=0.22, seed=107, show_side_labels=True,
                         show_bottom_loading_label=True):
    """Build a realistic code-drawn western blot with target GOLD strip and GRAY loading-control strip."""
    c = np.array([center[0], center[1], 0.0], dtype=float)
    n_lanes = len(lane_labels)
    total_h = target_h + gap + loading_h
    target_y = c[1] + total_h / 2 - target_h / 2
    loading_y = c[1] - total_h / 2 + loading_h / 2

    target_arr = _make_blot_image(
        target_strengths, width_px=560, height_px=220,
        band_color=(212, 168, 67), band_y_frac=0.58, band_sigma_y=0.062, seed=seed,
    )
    loading_arr = _make_blot_image(
        loading_strengths, width_px=560, height_px=100,
        band_color=(165, 174, 184), band_y_frac=0.56, band_sigma_y=0.115, seed=seed + 11,
        stack=[(0.12,0.018,0.85),(0.27,0.032,1.0),(0.42,0.014,0.8),(0.55,0.026,0.95),(0.71,0.016,0.85),(0.86,0.030,1.0)],
    )

    target_img = ImageMobject(target_arr)
    target_img.set(width=width)
    target_img.stretch_to_fit_height(target_h)
    target_img.move_to([c[0], target_y, 0])

    loading_img = ImageMobject(loading_arr)
    loading_img.set(width=width)
    loading_img.stretch_to_fit_height(loading_h)
    loading_img.move_to([c[0], loading_y, 0])

    target_border = Rectangle(width=width, height=target_h, stroke_color=GRAY_CELL,
                              stroke_width=2.6, fill_opacity=0).move_to([c[0], target_y, 0])
    loading_border = Rectangle(width=width, height=loading_h, stroke_color=GRAY_CELL,
                               stroke_width=2.2, fill_opacity=0).move_to([c[0], loading_y, 0])
    target_border.layout_ok = True
    loading_border.layout_ok = True

    lane_w = width / n_lanes
    lane_xs = [c[0] - width / 2 + (i + 0.5) * lane_w for i in range(n_lanes)]
    headers = VGroup()
    for lx, txt in zip(lane_xs, lane_labels):
        h = T(txt, size=label_size, color=TEXT, weight=BOLD, line_spacing=0.84)
        h.move_to([lx, target_y + target_h / 2 + 0.16 + h.height / 2, 0])
        headers.add(h)

    g = Group(target_img, loading_img, target_border, loading_border, headers)
    if show_side_labels:
        t_side = T("Target protein", size=24, color=GOLD, weight=BOLD)
        t_side.next_to(target_border, RIGHT, buff=0.28)
        l_side = T("Total protein", size=23, color=GRAY_CELL, weight=BOLD)
        l_side.next_to(loading_border, RIGHT, buff=0.28)
        g.add(t_side, l_side)
        g.target_side = t_side
        g.loading_side = l_side
    else:
        if show_bottom_loading_label:
            l_side = T("Total protein", size=22, color=GRAY_CELL, weight=BOLD)
            l_side.next_to(loading_border, DOWN, buff=0.14)
            g.add(l_side)
            g.loading_side = l_side
        else:
            g.loading_side = None
        g.target_side = None

    g.target_img = target_img
    g.loading_img = loading_img
    g.target_border = target_border
    g.loading_border = loading_border
    g.headers = headers
    g.lane_xs = lane_xs
    g.lane_w = lane_w
    g.target_y = target_y
    g.target_h = target_h
    g.loading_y = loading_y
    g.loading_h = loading_h
    g.center_pt = c
    g.width = width
    return g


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

        # Slide left and show matched 'Gene intact' dish at left and 'Gene removed' at right (matching s04)
        self.at("keep a dish")
        sim_t = ValueTracker(0.0)
        sim_rem = CellSim(n_start=8, birth_times=[1.2, 2.5], seed=41, cell_r=0.115)
        sim_int = CellSim(n_start=8, birth_times=[0.5, 1.0, 1.5, 2.0, 2.5], seed=42, cell_r=0.115)
        d_int = build_dish_mobject((-2.75, -0.45, 0), radius=1.90, sim=sim_int, t_tracker=sim_t,
                                   label="Gene intact", label_size=28, show_gold_dots=0)
        d_rem = build_dish_mobject((2.75, -0.45, 0), radius=1.90, sim=sim_rem, t_tracker=sim_t,
                                   label="Gene removed", label_size=28, show_gold_dots=0)
        # Attach GOLD protein dots cleanly inside each intact cell so they move with the cells
        int_gold = VGroup()
        for cell_m in d_int.cells:
            gd = Dot(cell_m.get_center(), radius=0.055, color=GOLD)
            gd.layout_ok = True

            def _make_gd_upd(cm=cell_m):
                def _upd(mob):
                    mob.move_to(cm.get_center())
                    mob.set_opacity(cm.get_stroke_opacity())
                return _upd

            gd.add_updater(_make_gd_upd())
            gd.update(0)
            int_gold.add(gd)
        d_int.add(int_gold)
        self.play(FadeOut(cell), FadeOut(gap), FadeOut(off_lab), run_time=0.25)
        self.play(
            FadeIn(d_int), FadeIn(d_rem),
            sim_t.animate.set_value(2.8),
            run_time=max(0.8, 17.0 - self.elapsed()),
            rate_func=linear,
        )
        self.finish()


class S04HsRestore(SpokenScene):
    """Split altered cells into two matched dishes -> capsule carriers (TEAL copy vs hollow Empty carrier) -> seed 3 dishes."""
    def construct(self):
        badge = level_badge(1)
        stag = schematic_tag()
        sim_t = ValueTracker(0.0)

        sim_intact = CellSim(n_start=8, birth_times=[0.8, 1.7, 2.6, 3.5, 4.4], seed=50, cell_r=0.12)
        sim_rem = CellSim(n_start=8, birth_times=[1.5, 3.2], seed=51, cell_r=0.12)

        d_intact = build_dish_mobject((-4.05, -0.35, 0), radius=1.18, sim=sim_intact, t_tracker=sim_t,
                                      label="Gene intact", label_size=26, show_gold_dots=0)
        # Match s03: attach GOLD protein dots cleanly inside each intact cell
        intact_gold = VGroup()
        for cell_m in d_intact.cells:
            gd = Dot(cell_m.get_center(), radius=0.044, color=GOLD)
            gd.layout_ok = True

            def _make_igd_upd(cm=cell_m):
                def _upd(mob):
                    mob.move_to(cm.get_center())
                    mob.set_opacity(cm.get_stroke_opacity())
                return _upd

            gd.add_updater(_make_igd_upd())
            gd.update(0)
            intact_gold.add(gd)
        d_intact.add(intact_gold)
        d_rem = build_dish_mobject((1.65, -0.35, 0), radius=1.18, sim=sim_rem, t_tracker=sim_t,
                                   label="Gene removed", label_size=26)

        self.add(badge, stag, d_intact, d_rem)
        # Move gene-removed dish toward the centre
        self.play(
            d_rem.animate.move_to([0.05, -0.35, 0]),
            sim_t.animate.set_value(0.8),
            run_time=max(0.6, self.t_of("split the altered cells") - self.elapsed()),
            rate_func=smooth,
        )

        # On 'split the altered cells', pour equal-sized samples into two fresh matched dishes side by side
        self.at("split the altered cells")
        sim_copy = CellSim(n_start=8, birth_times=[1.6, 3.4], seed=52, cell_r=0.12)
        sim_empty = CellSim(n_start=8, birth_times=[1.7, 3.6], seed=53, cell_r=0.12)

        d_copy = build_dish_mobject((0.05, -0.45, 0), radius=1.12, sim=sim_copy, t_tracker=sim_t,
                                    label="Working copy added", label_size=24)
        d_empty = build_dish_mobject((3.95, -0.45, 0), radius=1.12, sim=sim_empty, t_tracker=sim_t,
                                     label="No copy added", label_size=24)

        strip_copy = build_mini_genome_strip((0.05, -2.35, 0), width=1.90, gene_present=False, off_target_idx=0)
        strip_empty = build_mini_genome_strip((3.95, -2.35, 0), width=1.90, gene_present=False, off_target_idx=0)
        ot_tag_c = T("maybe changed too", size=22, color=TEXT).move_to([0.05, -2.80, 0])
        ot_tag_e = T("maybe changed too", size=22, color=TEXT).move_to([3.95, -2.80, 0])

        # Center the source dish symmetrically above BOTH altered dishes
        rem_top_lab = T("Gene removed", size=24, color=TEXT, weight=BOLD).move_to([2.00, 3.00, 0])
        self.play(
            FadeOut(d_rem.label),
            d_rem.animate.scale(0.58).move_to([2.00, 2.02, 0]),
            FadeIn(rem_top_lab),
            sim_t.animate.set_value(1.2),
            run_time=0.55,
            rate_func=smooth,
        )
        d_rem.remove(d_rem.label)
        p_arr_l = Arrow([1.42, 1.52, 0], [0.42, 0.72, 0], color=GRAY_CELL, stroke_width=3.5)
        p_arr_r = Arrow([2.58, 1.52, 0], [3.58, 0.72, 0], color=GRAY_CELL, stroke_width=3.5)
        p_arr_l.layout_ok = True
        p_arr_r.layout_ok = True
        self.play(
            GrowArrow(p_arr_l),
            GrowArrow(p_arr_r),
            FadeIn(d_copy), FadeIn(d_empty),
            FadeIn(strip_copy), FadeIn(strip_empty),
            FadeIn(ot_tag_c), FadeIn(ot_tag_e),
            sim_t.animate.set_value(1.9),
            run_time=0.95,
            rate_func=linear,
        )
        # Clear tiny pour arrows and source dish cleanly
        self.play(FadeOut(d_rem), FadeOut(rem_top_lab), FadeOut(p_arr_l), FadeOut(p_arr_r),
                  sim_t.animate.set_value(2.5),
                  run_time=max(0.4, self.t_of("carrier with a working copy") - self.elapsed()),
                  rate_func=linear)

        # On 'carrier with a working copy', capsule carrier holding TEAL strip moves into centre dish
        self.at("carrier with a working copy")
        cap_full = build_capsule_carrier((0.05, 2.15, 0), has_gene=True, scale=1.15)
        self.play(FadeIn(cap_full), run_time=0.25)
        self.play(cap_full.animate.move_to([0.05, -0.35, 0]).scale(0.85), run_time=0.75, rate_func=smooth)

        # Zoom briefly inside one representative cell (original gap still visible, TEAL lands on separate strip)
        cell_copy = build_genome_cell(center=(0.05, -0.35, 0), radius=1.80, gene_present=False,
                                      off_target_dashed=True, rescue_strip=False,
                                      show_off_target_label=True, label="Working copy added")
        self.play(
            FadeOut(d_intact), FadeOut(d_copy), FadeOut(d_empty),
            FadeOut(strip_copy), FadeOut(strip_empty), FadeOut(ot_tag_c), FadeOut(ot_tag_e),
            FadeOut(cap_full),
            run_time=0.22,
        )
        self.play(FadeIn(cell_copy), run_time=0.25)

        ry = cell_copy.cell_bg.get_center()[1] - 1.80 * 0.36
        cx = cell_copy.cell_bg.get_center()[0]
        rb = Line([cx - cell_copy.seg_w * 0.95, ry, 0], [cx + cell_copy.seg_w * 0.95, ry, 0],
                  color=GRAY_CELL, stroke_width=3.5)
        rc = RoundedRectangle(corner_radius=0.06, width=cell_copy.seg_w, height=cell_copy.seg_h * 0.92,
                              stroke_color=TEAL, stroke_width=3.0, fill_color=TEAL, fill_opacity=0.92).move_to([cx, ry, 0])
        rb.layout_ok = True
        rc.layout_ok = True
        rescue_grp = VGroup(rb, rc)
        self.play(FadeIn(rescue_grp, shift=DOWN * 0.35), run_time=0.50)

        # On 'protein returns', GOLD protein dots return inside the zoomed cell
        self.at("protein returns")
        rng = np.random.default_rng(57)
        gdots = VGroup(*[
            Dot([cx + rng.uniform(-0.75, 0.75), ry - 0.50 + rng.uniform(-0.18, 0.16), 0],
                radius=0.075, color=GOLD)
            for _ in range(7)
        ])
        for d in gdots:
            d.layout_ok = True
        self.play(LaggedStart(*[FadeIn(d, scale=0.6) for d in gdots], lag_ratio=0.08), run_time=0.80)
        self.wait(max(0.15, self.t_of("empty carrier") - self.elapsed() - 0.25))

        # On 'empty carrier', return to dishes; hollow capsule labeled 'Empty carrier' enters right dish
        self.at("empty carrier")
        empty_sub = T("Empty carrier", size=22, color=GOLD, weight=BOLD).next_to(d_empty.label, DOWN, buff=0.10)
        cap_empty = build_capsule_carrier((3.95, 2.05, 0), has_gene=False, scale=1.15)
        cap_empty_tag = T("Empty carrier", size=22, color=TEXT, weight=BOLD).next_to(cap_empty, UP, buff=0.12)
        self.play(FadeOut(cell_copy), FadeOut(rescue_grp), FadeOut(gdots), run_time=0.22)
        self.play(
            FadeIn(d_intact), FadeIn(d_copy), FadeIn(d_empty),
            FadeIn(empty_sub), FadeIn(cap_empty), FadeIn(cap_empty_tag),
            run_time=0.35,
        )
        self.play(
            cap_empty.animate.move_to([3.95, -0.35, 0]).scale(0.85),
            FadeOut(cap_empty_tag),
            sim_t.animate.set_value(3.3),
            run_time=0.75,
            rate_func=smooth,
        )

        # Zoom briefly inside right cell to confirm no TEAL copy & GOLD dots stay absent
        cell_none = build_genome_cell(center=(3.15, -0.35, 0), radius=1.65, gene_present=False,
                                      off_target_dashed=True, rescue_strip=False, protein_count=0,
                                      show_off_target_label=True, label="No copy added")
        none_sub = T("Empty carrier", size=22, color=GOLD, weight=BOLD).next_to(cell_none.label, DOWN, buff=0.10)
        self.play(
            FadeOut(d_intact), FadeOut(d_copy), FadeOut(d_empty),
            FadeOut(empty_sub), FadeOut(cap_empty),
            run_time=0.22,
        )
        self.play(FadeIn(cell_none), FadeIn(none_sub), run_time=0.30)
        self.wait(max(0.2, self.t_of("delivery alone changes growth") - self.elapsed()))

        # On 'delivery alone changes growth', seed three fresh equal-sized measurement dishes (sampling)
        self.at("delivery alone changes growth")
        s_i, s_c, s_n = make_three_sims()
        t_zero = ValueTracker(0.0)
        xs = [-4.05, 0.05, 3.95]
        src_small = VGroup(
            build_dish_mobject((xs[0], 1.52, 0), radius=0.66, sim=s_i, t_tracker=t_zero, label=None),
            build_dish_mobject((xs[1], 1.52, 0), radius=0.66, sim=s_c, t_tracker=t_zero, label=None),
            build_dish_mobject((xs[2], 1.52, 0), radius=0.66, sim=s_n, t_tracker=t_zero, label=None),
        )
        samp_arrows = VGroup(*[
            Arrow([x, 0.80, 0], [x, 0.32, 0], color=GRAY_CELL, stroke_width=3.2)
            for x in xs
        ])
        for a in samp_arrows:
            a.layout_ok = True
        fresh = VGroup(
            build_dish_mobject((xs[0], -0.78, 0), radius=1.06, sim=s_i, t_tracker=t_zero, label="Gene intact", label_size=24),
            build_dish_mobject((xs[1], -0.78, 0), radius=1.06, sim=s_c, t_tracker=t_zero, label="Working copy added", label_size=24),
            build_dish_mobject((xs[2], -0.78, 0), radius=1.06, sim=s_n, t_tracker=t_zero, label="No copy added", label_size=24),
        )
        fresh_empty = T("Empty carrier", size=22, color=GOLD, weight=BOLD).next_to(fresh[2].label, DOWN, buff=0.08)

        self.play(FadeOut(cell_none), FadeOut(none_sub), run_time=0.22)
        self.play(FadeIn(src_small), FadeIn(samp_arrows), FadeIn(fresh), FadeIn(fresh_empty), run_time=0.55)
        self.play(t_zero.animate.set_value(0.05), run_time=max(0.4, 16.95 - self.elapsed()), rate_func=linear)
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
    """Equal GRAY starting counts -> 0/50/100% College net-gain chart -> Partial (50%) example -> question."""
    def construct(self):
        badge = level_badge(2)
        stag = schematic_tag()
        s_i, s_c, s_n = make_three_sims()
        t_end = ValueTracker(0.0)
        drift_t = ValueTracker(0.0)

        # Flash equal starting-count GRAY bars briefly on 'All dishes started equal'
        start_h = 8 * BAR_UNIT_H
        gray_starts = VGroup(*[
            Rectangle(width=COL_BAR_W, height=start_h, stroke_color=TEXT, stroke_width=2.6,
                      fill_color=BAR_GRAY, fill_opacity=0.88).move_to([x, COL_Y0 + start_h / 2, 0])
            for x in COL_BAR_XS
        ])
        for g in gray_starts:
            g.layout_ok = True
        g_base = Line([COL_BAR_XS[0] - 0.9, COL_Y0, 0], [COL_BAR_XS[-1] + 0.9, COL_Y0, 0],
                      color=TEXT, stroke_width=3.0)
        g_base.layout_ok = True
        eq_lab = T("Equal starting counts", size=24, color=TEXT, weight=BOLD).move_to([COL_BAR_XS[1], COL_Y0 - 0.55, 0])

        init_dishes = VGroup(*[
            build_dish_mobject((x, COL_DISH_Y, 0), radius=COL_DISH_R, sim=s,
                               t_tracker=t_end, drift_tracker=drift_t, label=None, drift_amp=0.045)
            for x, s in zip(COL_BAR_XS, (s_i, s_c, s_n))
        ])
        self.add(badge, stag, init_dishes, g_base, gray_starts, eq_lab)
        self.play(drift_t.animate.set_value(2.0),
                  run_time=max(0.8, self.t_of("call the intact") - self.elapsed()),
                  rate_func=linear)

        # Build full College chart
        self.at("call the intact")
        chart = build_college_chart(s_i, s_c, s_n, t_end, drift_t,
                                    include_example=False, include_question=False)
        self.play(FadeOut(gray_starts), FadeOut(g_base), FadeOut(eq_lab), FadeOut(init_dishes), run_time=0.22)
        t_end.set_value(1.0)
        self.play(FadeIn(chart), drift_t.animate.set_value(3.0), run_time=0.55, rate_func=linear)

        # Highlight vertical axis and sweep along 100% dashed line
        sweep_100 = Line([COL_AXIS_X, COL_Y100, 0], [COL_X_RIGHT, COL_Y100, 0],
                         color=GOLD, stroke_width=5.0)
        sweep_100.layout_ok = True
        self.play(
            chart.y_axis.animate.set_stroke(color=GOLD, width=5.5),
            Create(sweep_100),
            drift_t.animate.set_value(4.5),
            run_time=1.05,
            rate_func=smooth,
        )
        self.play(
            chart.y_axis.animate.set_stroke(color=TEXT, width=3.6),
            FadeOut(sweep_100),
            drift_t.animate.set_value(6.0),
            run_time=max(0.4, self.t_of("working copy reaches") - self.elapsed()),
            rate_func=linear,
        )

        # On 'working copy reaches', trace across matching tops of 'Gene intact' and 'Working copy added'
        self.at("working copy reaches")
        match_trace = Line([COL_BAR_XS[0] - COL_BAR_W / 2 - 0.12, COL_Y100, 0],
                           [COL_BAR_XS[1] + COL_BAR_W / 2 + 0.12, COL_Y100, 0],
                           color=GOLD, stroke_width=5.5)
        match_trace.layout_ok = True
        self.play(Create(match_trace), drift_t.animate.set_value(7.8), run_time=0.95, rate_func=smooth)
        self.play(FadeOut(match_trace), drift_t.animate.set_value(8.5),
                  run_time=max(0.3, self.t_of("empty carrier dish stays low") - self.elapsed()),
                  rate_func=linear)

        # On 'empty carrier dish stays low', pulse the short 'No copy added' bar
        self.at("empty carrier dish stays low")
        self.play(
            chart.bars[2].animate.set_stroke(color=GOLD, width=4.5).scale(1.08),
            rate_func=there_and_back,
            run_time=0.85,
        )
        chart.bars[2].set_stroke(color=INC_WHITE, width=2.5)
        self.play(drift_t.animate.set_value(10.5),
                  run_time=max(0.3, self.t_of("partial rescue") - self.elapsed()),
                  rate_func=linear)

        # On 'partial rescue', fade in fourth distinct reference column 'Example: Partial (50%)'
        self.at("partial rescue")
        self.play(FadeIn(chart.example_grp), drift_t.animate.set_value(12.2), run_time=0.75, rate_func=smooth)
        self.play(
            chart.ex_bar.animate.set_stroke(color=TEXT),
            rate_func=there_and_back,
            run_time=0.65,
        )
        self.play(drift_t.animate.set_value(14.0),
                  run_time=max(0.3, self.t_of("what likely caused") - self.elapsed()),
                  rate_func=linear)

        # On 'what likely caused', display question across top above the dishes
        self.at("what likely caused")
        self.play(FadeIn(chart.question, shift=DOWN * 0.1), drift_t.animate.set_value(15.5),
                  run_time=max(0.6, 21.15 - self.elapsed()), rate_func=linear)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "What likely caused the slow growth?"
    SECONDS = 4.5
    RING_AT = (5.84, -1.65, 0)

    def construct(self):
        badge = level_badge(2)
        stag = schematic_tag()
        s_i, s_c, s_n = make_three_sims()
        t_end = ValueTracker(1.0)
        drift_t = ValueTracker(15.5)
        chart = build_college_chart(s_i, s_c, s_n, t_end, drift_t,
                                    include_example=True, include_question=True)
        ring, run = countdown(self.SECONDS, center=self.RING_AT, radius=0.36)
        self.add(badge, stag, t_end, drift_t, chart, ring)
        self.play(
            run,
            drift_t.animate(run_time=self.SECONDS, rate_func=linear).set_value(15.5 + self.SECONDS * 1.15),
        )
        self.finish()


class S09ColAnswer(SpokenScene):
    """Carry College 0/50/100% chart from s07/s08; fade Example & question; call out strips in right third; highlight match."""
    def construct(self):
        badge = level_badge(2)
        stag = schematic_tag()
        s_i, s_c, s_n = make_three_sims()
        t_end = ValueTracker(1.0)
        drift_t = ValueTracker(20.6)

        chart = build_college_chart(s_i, s_c, s_n, t_end, drift_t,
                                    include_example=True, include_question=True)
        self.add(badge, stag, chart)

        # Softly fade out the right-third Example bar and clear the question text
        self.play(
            FadeOut(chart.example_grp),
            FadeOut(chart.question),
            drift_t.animate.set_value(22.4),
            run_time=max(0.7, self.t_of("anything else") - self.elapsed()),
            rate_func=linear,
        )

        # On 'anything else', call out the genome strips in both altered dishes in the right third
        self.at("anything else")
        panel_bg = RoundedRectangle(corner_radius=0.14, width=3.14, height=3.02,
                                    stroke_color=GRAY_CELL, stroke_width=2.2,
                                    fill_color="#121A24", fill_opacity=0.95).move_to([4.60, -1.40, 0])
        panel_bg.layout_ok = True
        divider_p = Line([4.60 - 1.44, -1.46, 0], [4.60 + 1.44, -1.46, 0],
                         color=GRAY_CELL, stroke_width=2.0, stroke_opacity=0.75)
        divider_p.layout_ok = True
        p_head_c = T("Working copy", size=22, color=TEXT, weight=BOLD).move_to([4.60, -0.15, 0])
        strip_c = build_mini_genome_strip((4.60, -0.50, 0), width=2.15, seg_h=0.18,
                                          gene_present=False, off_target_idx=0, show_rescue=False)
        p_head_n = T("No copy", size=22, color=TEXT, weight=BOLD).move_to([4.60, -1.72, 0])
        strip_n = build_mini_genome_strip((4.60, -2.10, 0), width=2.15, seg_h=0.18,
                                          gene_present=False, off_target_idx=0, show_rescue=False)
        same_tag = T("maybe changed too", size=22, color=TEXT).move_to([4.60, -2.55, 0])

        self.play(
            FadeIn(panel_bg), FadeIn(divider_p), FadeIn(p_head_c), FadeIn(strip_c),
            FadeIn(p_head_n), FadeIn(strip_n), FadeIn(same_tag),
            drift_t.animate.set_value(24.0),
            run_time=0.65,
        )
        # Pulse identical dashed gray off-target segments together
        self.play(
            strip_c.off_seg.animate.set_stroke(color=TEXT),
            strip_n.off_seg.animate.set_stroke(color=TEXT),
            rate_func=there_and_back,
            run_time=0.75,
        )
        self.play(drift_t.animate.set_value(25.2),
                  run_time=max(0.3, self.t_of("only the working copy differs") - self.elapsed()),
                  rate_func=linear)

        # On 'only the working copy differs', show TEAL rescue copy + GOLD dots clearly INSIDE Working copy compartment
        self.at("only the working copy differs")
        strip_c_rescued = build_mini_genome_strip((4.60, -0.50, 0), width=2.15, seg_h=0.18,
                                                  gene_present=False, off_target_idx=0,
                                                  show_rescue=False)
        ry_c = -0.84
        rb_c = Line([4.60 - 0.38, ry_c, 0], [4.60 + 0.38, ry_c, 0], color=GRAY_CELL, stroke_width=2.6)
        rc_c = RoundedRectangle(corner_radius=0.04, width=0.40, height=0.165,
                                stroke_color=TEAL, stroke_width=2.2,
                                fill_color=TEAL, fill_opacity=0.92).move_to([4.60, ry_c, 0])
        rb_c.layout_ok = True
        rc_c.layout_ok = True
        gd_xs = [4.16, 4.38, 4.60, 4.82, 5.04]
        gd_ys = [-1.14, -1.21, -1.12, -1.21, -1.14]
        gdots_c = VGroup(*[Dot([gx, gy, 0], radius=0.056, color=GOLD) for gx, gy in zip(gd_xs, gd_ys)])
        for gd in gdots_c:
            gd.layout_ok = True
        strip_c_rescued.add(rb_c, rc_c, gdots_c)
        self.play(FadeOut(strip_c), FadeIn(strip_c_rescued), drift_t.animate.set_value(26.5), run_time=0.70)
        self.play(drift_t.animate.set_value(27.2),
                  run_time=max(0.25, self.t_of("only that group recovered") - self.elapsed()),
                  rate_func=linear)

        # On 'only that group recovered', trace bright highlight across WHITE bar tops at Normal (100%)
        self.at("only that group recovered")
        match_hi = Line([COL_BAR_XS[0] - COL_BAR_W / 2 - 0.14, COL_Y100, 0],
                        [COL_BAR_XS[1] + COL_BAR_W / 2 + 0.14, COL_Y100, 0],
                        color=GOLD, stroke_width=6.0)
        match_hi.layout_ok = True
        self.play(Create(match_hi), drift_t.animate.set_value(28.5),
                  run_time=max(0.65, 13.35 - self.elapsed()),
                  rate_func=linear)
        self.finish()


class S10GradCheckProtein(SpokenScene):
    """Hex hops to Graduate. Compact conditional header -> realistic 4-lane antibody blot + Total protein -> Amount only / Not function."""
    def construct(self):
        badge = level_badge(2)  # start College so hop is visible
        stag = schematic_tag()

        # Compact conditional header + tiny mini-bar cue showing working-copy bar staying low
        cond_box = RoundedRectangle(corner_radius=0.10, width=4.85, height=0.80,
                                    stroke_color=GOLD, stroke_width=2.4,
                                    fill_color="#1B222C", fill_opacity=0.95).move_to([0.25, 2.86, 0])
        cond_box.layout_ok = True
        cond_text = T("If growth stays slow", size=24, color=GOLD, weight=BOLD).move_to([-0.22, 2.86, 0])
        # Tiny mini-bar cue (Intact tall, Working copy low) + TEAL dot
        mb_base = Line([1.65, 2.59, 0], [2.42, 2.59, 0], color=TEXT, stroke_width=2.0)
        mb_int = Rectangle(width=0.22, height=0.46, stroke_width=0, fill_color=INC_WHITE, fill_opacity=0.90).move_to([1.84, 2.82, 0])
        mb_cop = Rectangle(width=0.22, height=0.18, stroke_width=0, fill_color=INC_WHITE, fill_opacity=0.90).move_to([2.20, 2.68, 0])
        mb_teal = Dot([2.20, 2.97, 0], radius=0.06, color=TEAL)
        for m in (mb_base, mb_int, mb_cop, mb_teal):
            m.layout_ok = True
        cond_hdr = VGroup(cond_box, cond_text, mb_base, mb_int, mb_cop, mb_teal)

        self.add(badge, stag, cond_hdr)

        # Hop to Graduate on "if growth stays"
        self.at("if growth stays")
        hop_badge(self, badge, 3, run_time=0.6)

        # On 'check the restored protein', fade in realistic 4-lane western blot spanning left and centre thirds
        self.at("check the restored protein")
        blot = build_realistic_blot(
            center=(-1.25, -0.62, 0),
            width=7.10,
            target_h=2.55,
            loading_h=1.05,
            lane_labels=("Intact", "Copy:\nnormal", "Copy:\nlow", "No copy"),
            target_strengths=(0.95, 0.92, 0.30, 0.0),
            loading_strengths=(0.82, 0.82, 0.82, 0.82),
            label_size=22,
            gap=0.24,
            seed=107,
            show_side_labels=False,
            show_bottom_loading_label=False,
        )
        # Clean uncrowded right-third labels
        t_side = T("Target protein", size=26, color=GOLD, weight=BOLD).move_to([4.15, blot.target_y, 0])
        l_side = T("Total protein", size=24, color=GRAY_CELL, weight=BOLD).move_to([4.15, blot.loading_y, 0])
        blot.add(t_side, l_side)

        self.play(FadeIn(blot), run_time=0.75)

        # Helper for lane highlight rectangles
        def lane_hi(i_start, i_end=None, color=GOLD, target=True):
            if i_end is None:
                i_end = i_start
            x0 = blot.lane_xs[i_start] - blot.lane_w / 2 + 0.05
            x1 = blot.lane_xs[i_end] + blot.lane_w / 2 - 0.05
            cy = blot.target_y if target else blot.loading_y
            hh = blot.target_h if target else blot.loading_h
            r = Rectangle(width=x1 - x0, height=hh + 0.08, stroke_color=color,
                          stroke_width=4.5, fill_opacity=0).move_to([(x0 + x1) / 2, cy, 0])
            r.layout_ok = True
            return r

        # On 'equal total protein', highlight the four matched GRAY bands across the bottom strip
        self.at("equal total protein")
        hi_load = lane_hi(0, 3, color=TEXT, target=False)
        self.play(Create(hi_load), run_time=0.60)
        self.wait(max(0.2, self.t_of("band that matches") - self.elapsed()))

        # On 'band that matches', highlight lanes 1 ('Intact') and 2 ('Copy: normal') together
        self.at("band that matches")
        hi_norm = lane_hi(0, 1, color=GOLD, target=True)
        self.play(FadeOut(hi_load), FadeIn(hi_norm), run_time=0.45)
        self.wait(max(0.2, self.t_of("faint band") - self.elapsed()))

        # On 'faint band', highlight lane 3 ('Copy: low')
        self.at("faint band")
        hi_low = lane_hi(2, 2, color=GOLD, target=True)
        self.play(FadeOut(hi_norm), FadeIn(hi_low), run_time=0.40)
        self.wait(max(0.2, self.t_of("without the copy") - self.elapsed()))

        # On 'without the copy', highlight lane 4 ('No copy')
        self.at("without the copy")
        hi_none = lane_hi(3, 3, color=GOLD, target=True)
        self.play(FadeOut(hi_low), FadeIn(hi_none), run_time=0.40)
        self.wait(max(0.2, self.t_of("only amount") - self.elapsed()))

        # On 'only amount', display one crisp two-line summary note 'Amount only / Not function'
        self.at("only amount")
        note_box = RoundedRectangle(corner_radius=0.12, width=3.15, height=1.35,
                                    stroke_color=TEXT, stroke_width=2.6,
                                    fill_color="#17202A", fill_opacity=0.95).move_to([4.15, 1.35, 0])
        note_box.layout_ok = True
        note_txt = T("Amount only\nNot function", size=28, color=TEXT, weight=BOLD, line_spacing=0.90).move_to([4.15, 1.35, 0])
        self.play(FadeOut(hi_none), FadeIn(note_box), FadeIn(note_txt), run_time=0.50)

        # Hold the full blot steady for ~4 seconds
        self.wait(max(0.4, 20.3 - self.elapsed()))
        self.finish()


class S11GradLimits(SpokenScene):
    """Two stacked genome strips ('First way', 'Second way') -> 2-lane blot left & dual outcome bars right."""
    def construct(self):
        badge = level_badge(3)
        stag = schematic_tag()
        self.add(badge, stag)

        # Phase 1: Two stacked flat gray genome strips labeled 'First way' and 'Second way'
        l1 = T("First way", size=30, color=TEXT, weight=BOLD).move_to([-3.65, 0.72, 0])
        s1 = build_mini_genome_strip((0.85, 0.72, 0), width=6.20, seg_h=0.54,
                                     gene_present=False, off_target_idx=0)
        l2 = T("Second way", size=30, color=TEXT, weight=BOLD).move_to([-3.65, -1.18, 0])
        s2 = build_mini_genome_strip((0.85, -1.18, 0), width=6.20, seg_h=0.54,
                                     gene_present=True, off_target_idx=4)

        self.play(FadeIn(l1), FadeIn(s1), FadeIn(l2), FadeIn(s2), run_time=0.65)

        # On 'second way', remove TEAL gene from Second way strip
        self.at("second way")
        gap2 = DashedVMobject(
            RoundedRectangle(corner_radius=0.04, width=s2.seg_w, height=s2.seg_h,
                             stroke_color=TEAL, stroke_width=2.6, fill_opacity=0).move_to(s2.target_pos),
            num_dashes=12,
        )
        gap2.layout_ok = True
        self.play(
            s2.target_seg.animate.shift(UP * 0.65).set_opacity(0),
            FadeIn(gap2),
            run_time=0.75,
        )

        # On 'rarely hit', pulse the two dashed gray segments in DIFFERENT spots
        self.at("rarely hit")
        self.play(
            s1.off_seg.animate.set_stroke(color=GOLD, width=4.0),
            s2.off_seg.animate.set_stroke(color=GOLD, width=4.0),
            rate_func=there_and_back,
            run_time=1.05,
        )
        self.wait(max(0.2, self.t_of("confirm on the blot") - self.elapsed()))

        # Phase 2: Clear strips, show 2-lane blot LEFT (no Ladder) and outcome mini bar-chart RIGHT
        self.at("confirm on the blot")
        self.play(FadeOut(l1), FadeOut(s1), FadeOut(l2), FadeOut(s2), FadeOut(gap2), run_time=0.30)

        blot = build_realistic_blot(
            center=(-3.25, -0.62, 0),
            width=4.00,
            target_h=2.25,
            loading_h=0.90,
            lane_labels=("Intact", "Second way"),
            target_strengths=(0.95, 0.0),
            loading_strengths=(0.82, 0.82),
            label_size=22,
            gap=0.20,
            seed=117,
            show_side_labels=False,
        )
        # Keep blot_t_lab clear of level badge ('Graduate') AND above single-line lane headers
        blot_t_lab = T("Target protein", size=24, color=GOLD, weight=BOLD).move_to([-3.25, 1.92, 0])
        self.play(FadeIn(blot), FadeIn(blot_t_lab), run_time=0.60)

        # Mini outcome bar chart on the RIGHT using the exact same 'Net gain (% of normal)' scale
        ax_x = 1.05
        by0 = -1.60
        by100 = 0.85
        bh = by100 - by0
        by50 = by0 + 0.5 * bh
        bx_exp = 2.60
        bx_nor = 4.75
        bw = 1.24

        y_ax = Line([ax_x, by0, 0], [ax_x, by100 + 0.25, 0], color=TEXT, stroke_width=3.2)
        x_ax = Line([ax_x, by0, 0], [5.85, by0, 0], color=TEXT, stroke_width=3.0)
        y_ax.layout_ok = True
        x_ax.layout_ok = True
        ticks = VGroup()
        t_labs = VGroup()
        for val, yy in ((0, by0), (50, by50), (100, by100)):
            tk = Line([ax_x - 0.12, yy, 0], [ax_x, yy, 0], color=TEXT, stroke_width=2.8)
            tk.layout_ok = True
            ticks.add(tk)
            tl = T(f"{val}%", size=22, color=TEXT, weight=BOLD).next_to(tk, LEFT, buff=0.10)
            t_labs.add(tl)
        y_ttl = T("Net gain (% of normal)", size=22, color=TEXT, weight=BOLD).rotate(PI / 2)
        y_ttl.move_to([-0.42, (by0 + by100) / 2, 0])

        l100 = DashedLine([ax_x, by100, 0], [5.85, by100, 0], color=GRAY_CELL, stroke_width=2.6, dash_length=0.14)
        l50 = DashedLine([ax_x, by50, 0], [5.85, by50, 0], color=GRAY_CELL, stroke_width=1.6, stroke_opacity=0.45, dash_length=0.12)
        l100.layout_ok = True
        l50.layout_ok = True
        l100_tag = T("Normal (100%)", size=22, color=TEXT, weight=BOLD).move_to([3.55, by100 + 0.28, 0])
        axes_grp = VGroup(y_ax, x_ax, ticks, t_labs, y_ttl, l100, l50, l100_tag)

        # Left outcome bar: Expected (low WHITE bar well below 50%, ratio 4/12)
        h_exp = (4.0 / 12.0) * bh
        b_exp = Rectangle(width=bw, height=h_exp, stroke_color=INC_WHITE, stroke_width=2.4,
                          fill_color=INC_WHITE, fill_opacity=0.92).move_to([bx_exp, by0 + h_exp / 2, 0])
        b_exp.layout_ok = True
        lbl_exp = T("Expected", size=22, color=TEXT, weight=BOLD).move_to([bx_exp, by0 - 0.30, 0])
        sub_exp = T("Slow growth\nreturns", size=22, color=GRAY_CELL, line_spacing=0.82).move_to([bx_exp, by0 - 0.92, 0])
        exp_grp = VGroup(b_exp, lbl_exp, sub_exp)

        # Right outcome bar: Normal growth (tall WHITE bar reaching 100%, pale gray dashed alert border)
        b_nor = Rectangle(width=bw, height=bh, stroke_width=0,
                          fill_color=INC_WHITE, fill_opacity=0.92).move_to([bx_nor, by0 + bh / 2, 0])
        b_nor_border = DashedVMobject(
            Rectangle(width=bw + 0.14, height=bh + 0.12, stroke_color=GRAY_CELL,
                      stroke_width=3.2, fill_opacity=0).move_to([bx_nor, by0 + bh / 2, 0]),
            num_dashes=28,
        )
        b_nor.layout_ok = True
        b_nor_border.layout_ok = True
        lbl_nor = T("Normal growth", size=22, color=TEXT, weight=BOLD).move_to([bx_nor, by0 - 0.30, 0])
        sub_nor = T("Doubt this\ngene", size=22, color=GRAY_CELL, line_spacing=0.82).move_to([bx_nor, by0 - 0.92, 0])
        nor_grp = VGroup(b_nor, b_nor_border, lbl_nor, sub_nor)

        # On 'slow growth should return', show axes and Expected bar
        self.at("slow growth should return")
        self.play(FadeIn(axes_grp), FadeIn(exp_grp), run_time=0.60)
        self.wait(max(0.2, self.t_of("if growth stays normal") - self.elapsed()))

        # On 'if growth stays normal', bring in Normal growth bar side by side simultaneously
        self.at("if growth stays normal")
        self.play(FadeIn(nor_grp), run_time=0.60)

        # Hold both outcome bars and the blank blot steady together through end
        self.wait(max(0.4, 17.2 - self.elapsed()))
        self.finish()


class S13Close(SpokenScene):
    """Replay successful rescue in 3-dish panel, expand corner badge to HopLadder (here=3), fill 4 rungs on cues."""
    def construct(self):
        badge = level_badge(3)
        stag = schematic_tag()
        lad = make_full_ladder(here=3)
        self.add(badge, stag)

        # Deterministic, clearly non-overlapping cell positions so counts match the bar chart by eye
        def make_clear_sim(n_base, extra_births, seed, cell_r=0.092):
            rng = np.random.default_rng(seed)
            n_total = n_base + len(extra_births)
            golden = np.pi * (3.0 - np.sqrt(5.0))
            pts = []
            for k in range(n_total):
                rad = 0.78 * np.sqrt((k + 0.55) / n_total)
                ang = k * golden + 0.25
                pts.append(np.array([rad * np.cos(ang), rad * np.sin(ang)]))
            rng.shuffle(pts)
            sim = CellSim(n_start=0, birth_times=(), seed=seed, cell_r=cell_r, max_r=0.82)
            sim.cells = []
            for k in range(n_total):
                bt = -1.0 if k < n_base else extra_births[k - n_base]
                sim.cells.append({
                    "birth": bt,
                    "death": 999.0,
                    "parent": max(0, k - 1),
                    "p0": pts[k],
                    "v": np.array([0.0, 0.0]),
                    "phase": float(rng.uniform(0, TAU)),
                    "r": cell_r,
                })
            sim.n_start = n_base
            return sim

        # Intact: 20 cells (tall bar); Working copy: 12 -> 20 cells (short -> tall); No copy: 12 cells (short bar)
        s_i = make_clear_sim(20, (), seed=401)
        s_c = make_clear_sim(12, list(np.linspace(0.08, 0.92, 8)), seed=402)
        s_n = make_clear_sim(12, (), seed=403)
        sims = [s_i, s_c, s_n]
        sim_t = ValueTracker(0.0)
        drift_t = ValueTracker(0.0)

        pxs = [1.85, 3.60, 5.35]
        dish_y = 1.15
        dish_r = 0.72
        dishes = VGroup(*[
            build_dish_mobject((x, dish_y, 0), radius=dish_r, sim=s, t_tracker=sim_t,
                               drift_tracker=drift_t, label=lab, label_pos=UP,
                               label_size=22, drift_amp=0.025)
            for x, s, lab in zip(pxs, sims, ["Intact", "Working copy", "No copy"])
        ])

        # Gold dots inside Intact cells so protein presence matches earlier scenes
        int_gold = VGroup()
        for cell_m in dishes[0].cells:
            gd = Dot(cell_m.get_center(), radius=0.030, color=GOLD)
            gd.layout_ok = True

            def _make_ig(cm=cell_m):
                def _upd(mob):
                    mob.move_to(cm.get_center())
                    mob.set_opacity(cm.get_stroke_opacity())
                return _upd

            gd.add_updater(_make_ig())
            gd.update(0)
            int_gold.add(gd)
        dishes[0].add(int_gold)

        # Gold dots inside Working copy cells (appear on rescue replay)
        cop_gold = VGroup()
        for cell_m in dishes[1].cells:
            gd = Dot(cell_m.get_center(), radius=0.030, color=GOLD)
            gd.layout_ok = True

            def _make_cg(cm=cell_m):
                def _upd(mob):
                    mob.move_to(cm.get_center())
                    mob.set_opacity(cm.get_stroke_opacity())
                return _upd

            gd.add_updater(_make_cg())
            gd.update(0)
            cop_gold.add(gd)

        base_y = -1.25
        bar_tall = 1.25
        bar_short = 0.42
        bline = Line([pxs[0] - 0.65, base_y, 0], [pxs[-1] + 0.65, base_y, 0], color=TEXT, stroke_width=2.8)
        bline.layout_ok = True
        b_int = Rectangle(width=0.84, height=bar_tall, stroke_color=INC_WHITE, stroke_width=2.2,
                          fill_color=INC_WHITE, fill_opacity=0.92).move_to([pxs[0], base_y + bar_tall / 2, 0])
        b_noc = Rectangle(width=0.84, height=bar_short, stroke_color=INC_WHITE, stroke_width=2.2,
                          fill_color=INC_WHITE, fill_opacity=0.92).move_to([pxs[2], base_y + bar_short / 2, 0])
        b_int.layout_ok = True
        b_noc.layout_ok = True
        copy_h = ValueTracker(bar_short)

        def mk_copy_bar():
            h = copy_h.get_value()
            r = Rectangle(width=0.84, height=h, stroke_color=INC_WHITE, stroke_width=2.2,
                          fill_color=INC_WHITE, fill_opacity=0.92).move_to([pxs[1], base_y + h / 2, 0])
            r.layout_ok = True
            return r
        b_cop = always_redraw(mk_copy_bar)

        # Mini genome strips under baseline showing intact gene vs original gaps + off-target dashes
        strip_y = -1.78
        st_int = build_mini_genome_strip((pxs[0], strip_y, 0), width=1.42, seg_h=0.16,
                                         gene_present=True, off_target_idx=None, show_rescue=False)
        st_cop = build_mini_genome_strip((pxs[1], strip_y, 0), width=1.42, seg_h=0.16,
                                         gene_present=False, off_target_idx=0, show_rescue=False)
        st_noc = build_mini_genome_strip((pxs[2], strip_y, 0), width=1.42, seg_h=0.16,
                                         gene_present=False, off_target_idx=0, show_rescue=False)

        # Separate TEAL rescue copy strip + returning GOLD protein dots for Working copy replay
        ry = strip_y - 0.34
        rb = Line([pxs[1] - 0.28, ry, 0], [pxs[1] + 0.28, ry, 0], color=GRAY_CELL, stroke_width=2.4)
        rc = RoundedRectangle(corner_radius=0.04, width=0.28, height=0.145,
                              stroke_color=TEAL, stroke_width=2.2,
                              fill_color=TEAL, fill_opacity=0.92).move_to([pxs[1], ry, 0])
        rb.layout_ok = True
        rc.layout_ok = True
        replay_teal = VGroup(rb, rc)
        replay_gold = VGroup(*[
            Dot([pxs[1] + dx, ry - 0.28 + dy, 0], radius=0.048, color=GOLD)
            for dx, dy in [(-0.28, 0.0), (-0.09, -0.05), (0.10, 0.02), (0.28, -0.04)]
        ])
        for d in replay_gold:
            d.layout_ok = True

        # Matching gold dots under Intact strip
        int_strip_gold = VGroup(*[
            Dot([pxs[0] + dx, ry - 0.14 + dy, 0], radius=0.048, color=GOLD)
            for dx, dy in [(-0.28, 0.0), (-0.09, -0.05), (0.10, 0.02), (0.28, -0.04)]
        ])
        for d in int_strip_gold:
            d.layout_ok = True

        panel = VGroup(dishes, bline, b_int, b_noc, b_cop, st_int, st_cop, st_noc, int_strip_gold)
        self.add(panel)

        # Rung 0: "rescue"
        self.at("rescue")
        r0 = lad.fill(0, RUNG_TITLES[0])
        self.play(
            ReplacementTransform(badge, lad), FadeIn(r0),
            drift_t.animate.set_value(0.9),
            run_time=0.65,
        )

        # Rung 1: "test"
        self.at("test")
        r1 = lad.fill(1, RUNG_TITLES[1])
        self.play(FadeIn(r1), drift_t.animate.set_value(1.5), run_time=0.40)

        # Rung 2: "caused"
        self.at("caused")
        r2 = lad.fill(2, RUNG_TITLES[2])
        self.play(FadeIn(r2), drift_t.animate.set_value(2.1), run_time=0.40)

        # Rung 3: "change" — replay rescue: separate TEAL copy + returning GOLD dots + bar & cells rise to match Intact
        self.at("change")
        r3 = lad.fill(3, RUNG_TITLES[3])
        self.play(
            FadeIn(r3),
            FadeIn(replay_teal, shift=UP * 0.16),
            FadeIn(replay_gold, scale=0.7),
            FadeIn(cop_gold),
            copy_h.animate.set_value(bar_tall),
            sim_t.animate.set_value(1.0),
            drift_t.animate.set_value(3.6),
            run_time=1.15,
            rate_func=smooth,
        )
        # Keep cells gently moving through the end of the scene
        rem_t = max(0.3, 4.95 - self.elapsed())
        self.play(drift_t.animate.set_value(3.6 + rem_t * 1.1), run_time=rem_t, rate_func=linear)
        self.finish()


class S14End(EndCard):
    LINE = "Rescue experiments test what caused a change by restoring what was lost."
