# ==============================================================================
# FILM: "Clonal and Colony Assays, From One Cell to Controls"
# LESSON: method-clonal-and-colony-assays-ladder
#
# COLOUR MAP (one colour per concept for the entire film):
#   TEAL (#3FB8C0)         - branched identifiable cell type
#   GOLD (#D4A843)         - rounded identifiable cell type; active ladder rung & level name
#   TEXT (#E8E8E8)         - untyped founder cells & not-yet-identified descendants (outline)
#   HELPER_GREY (#7C8594)  - flat HATCHED gray helper (feeder) cell layer
#   ORANGE (#F28B30)       - tumor-like cells in soft agar ONLY
#   SLATE_BLUE (#486C8C)   - soft agar gel ONLY
#   GREEN (#58C178)        - passed check or correct answer (20%) ONLY
#   RED (#E05A5A, dashed)  - failed check / false mixed clone ONLY
#   PURPLE (#A870D8)       - lineage mark in living tissue ONLY
#   TUFT_GREEN (#6AA66A)   - garden plant tuft in the seed analogy (s02 only)
#
# ONE WORLD CARRIED:
#   A schematic top-down round culture dish (carried across s00, s02, s03, s04,
#   s06, s07, s12, s13, s14) paired with a side cross-section view when anchoring
#   or soft agar is shown (s05, s11) and a 10x10 well grid for the count (s08-s10).
#
# SCENE-BY-SCENE MOTION (what changes and what it is computed from):
#   s00_g7_hook       - crowded dish cells drift smoothly inside the dish boundary (seeded rng);
#                       one founder rings while neighbours dim and '?' appears
#   s02_g7_analogy    - 4 spaced seeds sprout tufts -> morph to spaced founders -> inset doubles
#                       1->2->4->8 computed cell-by-cell -> round counter 4->10 packs cluster to 1,024
#   s03_hs_isolate    - Hex hops G7->HS; cell clump loosens into singles, scatters across dish,
#                       grows separated clusters -> zoomed wells with liquid -> hatched helper slides in
#   s04_hs_renew      - asymmetric division (1 white + 1 teal); short-lived cell divides 1->2->4->8
#                       then turns gold and stops; colony disperses into fresh wells twice (self-renewal)
#   s05_hs_agar       - anchored normal cell grips floor and divides -> cross-fade to slate-blue soft agar
#                       where normal cell stays single and orange tumor-like cell divides into suspended cluster
#   s06_hs_uses       - carried dish shrinks slightly and feeds 3 small animated objects:
#                       dropper+agar dish, wells with regrown colonies, spread plate with growing dots
#   s07_col_readout   - Hex hops HS->Col; 2 enlarged wells (grows vs single); stain wash sweeps across
#                       colony revealing TEAL branched & GOLD rounded shapes; trace line to founder
#   s08_col_predict   - 10x10 grid of 100 wells populates; border pulses (100), 50 grown outlined (50),
#                       10 mixed highlighted with one magnifying briefly (10); question card appears
#   s09_pause         - PredictPause holds exact s08 grid, counts, and question with 4.5s countdown ring
#   s10_col_answer    - GREEN 20% appears; numerator (10) & denominator (50) highlight as 10/50 = 1/5 = 20%
#                       builds; 100 border pulses; 50 non-growing wells dim with '?'
#   s11_grad_controls - Hex hops Col->Grad; 1-founder GREEN well vs 2-founder merging RED dashed well
#                       -> soft agar normal single (GREEN) + tumor colony (GREEN) -> normal grows (RED dashed)
#   s12_grad_limit    - left dish ('potential') vs right layered tissue ('fate'); tissue cue arrows steer
#                       to TEAL only; dish signal arcs coax GOLD; tissue resets, PURPLE mark inherited
#   s13_grad_enabled  - carried dish feeds 3 labeled static objects popping in per clause:
#                       TGF dropper+agar, multipotent mixed colony, iPSC white-outline colonies
#   s14_close         - corner badge expands to full HopLadder (here=3); rungs fill on cues while
#                       one founder divides into a mixed TEAL+GOLD colony on the right
#   s15_end           - standard EndCard verbatim endLine
# ==============================================================================
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ palette
HELPER_GREY = "#7C8594"
ORANGE = "#F28B30"
SLATE_BLUE = "#486C8C"
GREEN = "#58C178"
RED = "#E05A5A"
PURPLE = "#A870D8"
TUFT_GREEN = "#6AA66A"
LIQUID_TINT = "#223442"
SOIL_BROWN = "#4A3A2C"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ level badge
def level_badge(level_index, x=-5.88, y_bottom=1.88, rung_sp=0.38):
    """Mini hop ladder inside x [-6.3, -3.6], y [1.7, 3.5].
    Returns a VGroup with attributes: rails, rungs, gold, hex, label, level_index."""
    half = 0.22
    ys = [y_bottom + i * rung_sp for i in range(4)]
    rails = VGroup(*[
        Line([x + s * half, ys[0] - 0.14, 0], [x + s * half, ys[-1] + 0.36, 0],
             color=TEXT, stroke_width=2.6)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y, 0], [x + half, y, 0], color=TEXT, stroke_width=3.2)
        for y in ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line([x - half * 0.85, ys[level_index], 0],
                [x + half * 0.85, ys[level_index], 0],
                color=GOLD, stroke_width=4.2)
    gold.layout_ok = True

    hx = hex_mascot(0.36)
    hx.move_to([x, ys[level_index] + hx.height / 2 + 0.02, 0])
    hx.layout_ok = True

    lbl = T(LEVEL_NAMES[level_index], size=28, color=GOLD, weight=BOLD)
    lbl.next_to(VGroup(rails, rungs), RIGHT, buff=0.16)
    lbl.align_to([0, ys[level_index] + 0.1, 0], DOWN)
    # keep right edge safely inside x = -3.4
    if lbl.get_right()[0] > -3.45:
        lbl.scale_to_fit_width(-3.45 - lbl.get_left()[0])
    lbl.layout_ok = True

    g = VGroup(rails, rungs, gold, hx, lbl)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = lbl
    g.ys = ys
    g.bx = x
    g.level_index = level_index
    return g


def badge_hop(scene, badge, to_index, run_time=0.6):
    """Hop Hex up one rung, move gold rung bar, swap level label."""
    y_to = badge.ys[to_index]
    new_lbl = T(LEVEL_NAMES[to_index], size=28, color=GOLD, weight=BOLD)
    new_lbl.next_to(VGroup(badge.rails, badge.rungs), RIGHT, buff=0.16)
    new_lbl.align_to([0, y_to + 0.1, 0], DOWN)
    if new_lbl.get_right()[0] > -3.45:
        new_lbl.scale_to_fit_width(-3.45 - new_lbl.get_left()[0])
    new_lbl.layout_ok = True

    old_lbl = badge.label
    target_hex = np.array([badge.bx, y_to + badge.hex.height / 2 + 0.02, 0])
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(target_hex),
        badge.gold.animate.move_to([badge.bx, y_to, 0]),
        FadeOut(old_lbl, run_time=run_time * 0.4),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.play(
        FadeIn(new_lbl, run_time=0.22, rate_func=smooth),
        badge.hex.animate(rate_func=there_and_back).shift(DOWN * 0.03),
        run_time=0.22,
    )
    badge.remove(old_lbl)
    badge.add(new_lbl)
    badge.label = new_lbl
    badge.level_index = to_index


# ------------------------------------------------------------------ reusable biology drawings
def untyped_cell(radius=0.14, stroke_width=2.6, fill_opacity=0.82):
    c = Circle(radius=radius, stroke_color=TEXT, stroke_width=stroke_width,
               fill_color=BG, fill_opacity=fill_opacity)
    return c


def rounded_cell(radius=0.14, color=GOLD, stroke_width=2.6, fill_opacity=0.78):
    outer = Circle(radius=radius, stroke_color=color, stroke_width=stroke_width,
                   fill_color=color, fill_opacity=fill_opacity)
    nuc = Dot(radius=radius * 0.30, color=BG).set_opacity(0.45)
    return VGroup(outer, nuc)


def branched_cell(radius=0.16, color=TEAL, stroke_width=3.2, angle=0.0):
    """Organic 4-arm branched cell shape (distinct from rounded cells even without colour)."""
    arms = VGroup()
    for k in range(4):
        a = angle + k * (TAU / 4) + (0.2 if k % 2 else -0.15)
        tip = np.array([np.cos(a) * radius * 1.15, np.sin(a) * radius * 1.15, 0])
        arms.add(Line(ORIGIN, tip, color=color, stroke_width=stroke_width))
    core = Dot(radius=radius * 0.46, color=color, fill_opacity=0.9)
    g = VGroup(arms, core)
    return g


def dish_topdown(radius=2.6, center=(0.4, -0.05, 0), tint=LIQUID_TINT, tint_opacity=0.55):
    """Standard round culture dish rim + faint even liquid tint."""
    c = np.array(center, dtype=float)
    outer = Circle(radius=radius + 0.14, stroke_color=GREY, stroke_width=4.5,
                   fill_color="#1A222A", fill_opacity=0.65).move_to(c)
    inner = Circle(radius=radius, stroke_color="#6E7B88", stroke_width=2.0,
                   fill_color=tint, fill_opacity=tint_opacity).move_to(c)
    return VGroup(outer, inner)


def hatched_layer(width=3.4, height=0.34, color=HELPER_GREY, angle_step=0.22):
    """Flat HATCHED gray helper (feeder) cell layer."""
    bg = Rectangle(width=width, height=height, stroke_color=color, stroke_width=2.0,
                   fill_color="#3A414A", fill_opacity=0.85)
    lines = VGroup()
    x = -width / 2 - height
    while x < width / 2 + 0.05:
        x1 = max(-width / 2, x)
        y1 = -height / 2 + (x1 - x)
        x2 = min(width / 2, x + height)
        y2 = -height / 2 + (x2 - x)
        if x2 > x1 + 0.01:
            lines.add(Line([x1, y1, 0], [x2, y2, 0], stroke_color=color, stroke_width=1.8))
        x += angle_step
    g = VGroup(bg, lines)
    return g


def packed_offsets(n, spacing=0.22, seed=7):
    """Deterministic phyllotaxis spiral packing for n cells."""
    rng = np.random.default_rng(seed)
    golden = np.pi * (3.0 - np.sqrt(5.0))
    pts = []
    for i in range(n):
        if i == 0:
            pts.append(np.array([0.0, 0.0, 0.0]))
        else:
            r = spacing * np.sqrt(i)
            theta = i * golden + rng.uniform(-0.08, 0.08)
            pts.append(np.array([r * np.cos(theta), r * np.sin(theta), 0.0]))
    return pts


def grid_100_state(seed=7):
    """Deterministic 10x10 well outcomes: 50 grown (10 mixed TEAL+GOLD, 20 TEAL, 20 GOLD), 50 single."""
    rng = np.random.default_rng(seed)
    perm = rng.permutation(100)
    grown = set(int(i) for i in perm[:50])
    mixed = set(int(i) for i in perm[:10])
    teal_only = set(int(i) for i in perm[10:30])
    gold_only = set(int(i) for i in perm[30:50])
    return grown, mixed, teal_only, gold_only


# ==============================================================================
# S00: HOOK (Grade 7 — NO level badge per TASK.md override)
# ==============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(42)
        dish_c = np.array([0.0, -0.05, 0.0])
        dish_r = 2.65
        dish = dish_topdown(radius=dish_r, center=dish_c)
        self.add(dish)

        # Crowd of TEAL branched, GOLD rounded, and neutral WHITE-OUTLINE cells
        cells = VGroup()
        vels = []
        n_cells = 44
        target_idx = 0
        target_pos = dish_c + np.array([0.32, 0.18, 0.0])

        for i in range(n_cells):
            if i == target_idx:
                mob = untyped_cell(radius=0.17, stroke_width=3.2)
                mob.move_to(target_pos)
                vx, vy = 0.0, 0.0
            else:
                kind = i % 3
                for _ in range(40):
                    ang = rng.uniform(0, TAU)
                    rad = dish_r * 0.87 * np.sqrt(rng.uniform(0.02, 1.0))
                    p = dish_c + np.array([rad * np.cos(ang), rad * np.sin(ang), 0.0])
                    if np.linalg.norm(p - target_pos) > 0.45:
                        break
                if kind == 0:
                    mob = branched_cell(radius=0.16, color=TEAL, angle=rng.uniform(0, TAU))
                elif kind == 1:
                    mob = rounded_cell(radius=0.13, color=GOLD)
                else:
                    mob = untyped_cell(radius=0.13, stroke_width=2.4)
                mob.move_to(p)
                ang_v = rng.uniform(0, TAU)
                spd = rng.uniform(0.08, 0.18)
                vx, vy = spd * np.cos(ang_v), spd * np.sin(ang_v)
            cells.add(mob)
            vels.append([vx, vy])

        def drift(m, dt):
            if dt <= 0:
                return
            for idx, (c, v) in enumerate(zip(m, vels)):
                if idx == target_idx:
                    continue
                c.shift(np.array([v[0] * dt, v[1] * dt, 0.0]))
                rel = c.get_center() - dish_c
                dist = np.linalg.norm(rel[:2])
                limit = dish_r - 0.24
                if dist > limit:
                    n = rel[:2] / dist
                    dot = v[0] * n[0] + v[1] * n[1]
                    if dot > 0:
                        v[0] -= 2 * dot * n[0]
                        v[1] -= 2 * dot * n[1]
                    c.move_to(dish_c + np.array([n[0] * limit, n[1] * limit, 0.0]))

        cells.add_updater(drift)
        self.add(cells, scope_tag("schematic"))

        # Wait until "just one cell"
        self.at("just one cell")
        ring = Circle(radius=0.34, stroke_color=TEXT, stroke_width=4.0).move_to(cells[target_idx].get_center())
        qchip = chip("?", color=GOLD, size=34, pad=0.16).next_to(ring, UR, buff=0.12)
        others = VGroup(*[cells[i] for i in range(n_cells) if i != target_idx])
        self.play(
            Create(ring),
            FadeIn(qchip, scale=0.8),
            others.animate.set_opacity(0.45),
            run_time=0.55,
        )
        self.finish()


# ==============================================================================
# S01: TITLE CARD
# ==============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Clonal and Colony Assays, From One Cell to Controls"


# ==============================================================================
# S02: GRADE 7 ANALOGY (seeds -> spaced dish -> doubling 1,2,4,8 -> 1,024)
# ==============================================================================
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge, scope_tag("schematic"))

        # Garden tray with 4 widely spaced seeds (visible immediately from t=0)
        tray = RoundedRectangle(corner_radius=0.2, width=7.2, height=4.4,
                                stroke_color="#7A6248", stroke_width=4.0,
                                fill_color=SOIL_BROWN, fill_opacity=0.85).move_to([0.5, -0.1, 0])
        seed_pts = [
            tray.get_center() + np.array([-2.0, 1.0, 0]),
            tray.get_center() + np.array([2.0, 1.0, 0]),
            tray.get_center() + np.array([-2.0, -1.0, 0]),
            tray.get_center() + np.array([2.0, -1.0, 0]),
        ]
        seeds = VGroup(*[
            Ellipse(width=0.26, height=0.16, stroke_color="#C9A86A", fill_color="#A88246", fill_opacity=1.0).move_to(p)
            for p in seed_pts
        ])
        self.play(FadeIn(tray), FadeIn(seeds), run_time=0.6)

        # Sprout green tufts on "sprouts its own patch"
        self.at("sprouts")
        tuft_p = ValueTracker(0.0)

        def make_tufts():
            s = max(0.05, tuft_p.get_value())
            g = VGroup()
            for p in seed_pts:
                leaves = VGroup()
                for k in range(7):
                    ang = k * (TAU / 7) + 0.15
                    ell = Ellipse(width=0.52 * s, height=0.24 * s,
                                  stroke_color=TUFT_GREEN, fill_color=TUFT_GREEN, fill_opacity=0.85)
                    ell.rotate(ang)
                    ell.move_to(p + np.array([np.cos(ang) * 0.28 * s, np.sin(ang) * 0.28 * s, 0]))
                    leaves.add(ell)
                g.add(leaves)
            return g

        tufts = always_redraw(make_tufts)
        self.add(tufts)
        self.play(tuft_p.animate.set_value(1.25), run_time=1.3, rate_func=smooth)

        # Morph to carried round culture dish on "If every cell divides"
        self.at("if every cell divides")
        dish = dish_topdown(radius=2.35, center=(-1.55, -0.1, 0))
        founder_pts = [
            dish.get_center() + np.array([-0.95, 0.78, 0]),
            dish.get_center() + np.array([0.95, 0.78, 0]),
            dish.get_center() + np.array([-0.95, -0.78, 0]),
            dish.get_center() + np.array([0.95, -0.78, 0]),
        ]
        founders = VGroup(*[untyped_cell(radius=0.14, stroke_width=2.8).move_to(p) for p in founder_pts])
        cond_tag = T("if every cell divides", size=26, color=GOLD).move_to([-1.55, -2.92, 0])

        # Magnified inset on the right
        inset_c = np.array([3.3, -0.05, 0])
        inset_r = 2.05
        inset_ring = Circle(radius=inset_r, stroke_color=TEXT, stroke_width=3.2,
                            fill_color=LIQUID_TINT, fill_opacity=0.85).move_to(inset_c)
        hl_ring = Circle(radius=0.28, stroke_color=GOLD, stroke_width=3.0).move_to(founder_pts[1])
        zoom_line = Line(hl_ring.get_right(), inset_ring.get_left(), stroke_color=GOLD, stroke_width=2.2)

        self.remove(tufts)
        self.play(
            ReplacementTransform(tray, dish),
            FadeOut(tufts),
            ReplacementTransform(seeds, founders),
            FadeIn(cond_tag),
            run_time=0.8,
        )
        self.play(Create(hl_ring), Create(zoom_line), Create(inset_ring), run_time=0.5)

        # Doubling inside inset: 1, 2, 4, 8
        count_lbl = M("1", size=44, color=TEXT).move_to(inset_c + UP * (inset_r + 0.48))
        round_lbl = M("round 0", size=28, color=GREY).move_to(inset_c + DOWN * (inset_r + 0.42))
        cluster = VGroup(untyped_cell(radius=0.22, stroke_width=3.0).move_to(inset_c))
        self.play(FadeIn(cluster), FadeIn(count_lbl), FadeIn(round_lbl), run_time=0.3)

        def show_doubling(n, rnd, radius):
            pts = packed_offsets(n, spacing=radius * 2.15, seed=7)
            new_cluster = VGroup(*[
                untyped_cell(radius=radius, stroke_width=max(1.2, 2.6 - rnd * 0.16)).move_to(inset_c + p)
                for p in pts
            ])
            new_cnt = M(f"{n:,}", size=44, color=TEXT).move_to(inset_c + UP * (inset_r + 0.48))
            new_rnd = M(f"round {rnd}", size=28, color=GOLD if rnd == 10 else GREY).move_to(inset_c + DOWN * (inset_r + 0.42))
            return new_cluster, new_cnt, new_rnd

        self.at("two")
        nc, ncnt, nrnd = show_doubling(2, 1, 0.21)
        self.play(ReplacementTransform(cluster, nc), ReplacementTransform(count_lbl, ncnt),
                  ReplacementTransform(round_lbl, nrnd), run_time=0.45)
        cluster, count_lbl, round_lbl = nc, ncnt, nrnd

        self.at("four")
        nc, ncnt, nrnd = show_doubling(4, 2, 0.19)
        self.play(ReplacementTransform(cluster, nc), ReplacementTransform(count_lbl, ncnt),
                  ReplacementTransform(round_lbl, nrnd), run_time=0.42)
        cluster, count_lbl, round_lbl = nc, ncnt, nrnd

        self.at("eight")
        nc, ncnt, nrnd = show_doubling(8, 3, 0.17)
        self.play(ReplacementTransform(cluster, nc), ReplacementTransform(count_lbl, ncnt),
                  ReplacementTransform(round_lbl, nrnd), run_time=0.42)
        cluster, count_lbl, round_lbl = nc, ncnt, nrnd

        # Fast round counter 4 -> 10 on "ten rounds"
        self.at("ten rounds")
        self.remove(count_lbl, round_lbl)
        rnd_t = ValueTracker(3.0)
        live_cnt = always_redraw(lambda: M(
            f"{2 ** int(round(rnd_t.get_value())):,}",
            size=44, color=TEXT
        ).move_to(inset_c + UP * (inset_r + 0.48)))
        live_rnd = always_redraw(lambda: M(
            f"round {int(round(rnd_t.get_value()))}",
            size=28, color=GOLD if int(round(rnd_t.get_value())) == 10 else GREY
        ).move_to(inset_c + DOWN * (inset_r + 0.42)))
        self.add(live_cnt, live_rnd)

        # Step through packed clusters cleanly for rounds 4, 6, 8, 10
        target_steps = [(4, 16, 0.14), (6, 48, 0.11), (8, 96, 0.085), (10, 148, 0.072)]
        step_dur = 0.42
        for rnd, draw_n, rad in target_steps:
            pts = packed_offsets(draw_n, spacing=rad * 2.02, seed=7)
            nc = VGroup(*[
                untyped_cell(radius=rad, stroke_width=1.4, fill_opacity=0.9).move_to(inset_c + p)
                for p in pts
            ])
            self.play(
                rnd_t.animate.set_value(float(rnd)),
                ReplacementTransform(cluster, nc),
                run_time=step_dur,
                rate_func=linear,
            )
            cluster = nc

        # Replace live counters with locked final values: 1,024 and 2^10
        self.remove(live_cnt, live_rnd)
        final_cnt = M("1,024", size=44, color=GOLD).move_to(inset_c + UP * (inset_r + 0.80))
        exp_two = M("2", size=24, color=TEXT)
        exp_ten = M("10", size=22, color=TEXT).next_to(exp_two, UR, buff=0.05).shift(DOWN * 0.14)
        exp_grp = VGroup(exp_two, exp_ten).move_to(inset_c + UP * (inset_r + 0.34))
        about_lbl = T("about 1,000", size=28, color=TEXT).move_to(inset_c + DOWN * (inset_r + 0.44))
        self.add(final_cnt, exp_grp, about_lbl)

        self.at("a colony from one cell")
        clone_lbl = T("clone: colony from one founder", size=28, color=GOLD).move_to([-1.4, -3.0, 0])
        self.play(FadeOut(cond_tag), FadeIn(clone_lbl, shift=UP * 0.1), run_time=0.4)
        self.finish()


# ==============================================================================
# S03: HIGH SCHOOL — ISOLATION (Hex hops G7 -> HS)
# ==============================================================================
class S03HsIsolate(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # starts on Grade 7 so hop is visible
        self.add(badge, scope_tag("schematic"))

        dish_c = np.array([0.4, 0.0, 0.0])
        dish_r = 2.35
        dish = dish_topdown(radius=dish_r, center=dish_c)
        self.add(dish)

        # Clump of untyped cells in center
        clump_pts = packed_offsets(10, spacing=0.28, seed=11)
        cells = VGroup(*[untyped_cell(radius=0.14, stroke_width=2.6).move_to(dish_c + p) for p in clump_pts])
        self.add(cells)

        # Hop on "first scientists break"
        self.at("first scientists break")
        badge_hop(self, badge, 1, run_time=0.6)

        # Loosen clump into separate single cells
        loose_pts = packed_offsets(10, spacing=0.48, seed=11)
        self.play(*[cells[i].animate.move_to(dish_c + loose_pts[i]) for i in range(10)], run_time=1.0)

        # Scatter far apart across dish floor
        self.at("spread them far apart")
        scatter_pts = [
            dish_c + np.array([-1.45, 0.95, 0]),
            dish_c + np.array([-0.15, 1.38, 0]),
            dish_c + np.array([1.22, 1.05, 0]),
            dish_c + np.array([-1.58, -0.35, 0]),
            dish_c + np.array([0.05, 0.08, 0]),
            dish_c + np.array([1.52, -0.25, 0]),
            dish_c + np.array([-0.92, -1.35, 0]),
            dish_c + np.array([0.75, -1.38, 0]),
            dish_c + np.array([-0.68, 0.62, 0]),
            dish_c + np.array([0.85, 0.35, 0]),
        ]
        # Keep 8 well-spaced founders and fade 2 extra so colonies stay clearly separated
        keep_pts = scatter_pts[:6]
        self.play(
            *[cells[i].animate.move_to(keep_pts[i]) for i in range(6)],
            *[FadeOut(cells[i]) for i in range(6, 10)],
            run_time=1.1,
        )
        # Grow each into its own small separated cluster
        clusters = VGroup()
        for idx, p in enumerate(keep_pts):
            sub_pts = packed_offsets(5, spacing=0.22, seed=20 + idx)
            cl = VGroup(*[untyped_cell(radius=0.09, stroke_width=2.0).move_to(p + sp) for sp in sub_pts])
            clusters.add(cl)
        self.play(*[ReplacementTransform(cells[i], clusters[i]) for i in range(6)], run_time=0.95)

        # Zoomed strip of tiny wells on "one per tiny well"
        self.at("one per tiny well")
        well_w, well_h = 1.8, 1.9
        wells = VGroup()
        well_founders = VGroup()
        xs = [-3.1, -0.5, 2.1, 4.7]
        for wx in xs:
            wc = np.array([wx, -0.35, 0])
            liquid = Rectangle(width=well_w - 0.1, height=well_h * 0.68,
                               stroke_width=0, fill_color=LIQUID_TINT, fill_opacity=0.85)
            liquid.move_to(wc + DOWN * (well_h * 0.12))
            u_shape = VGroup(
                Line(wc + np.array([-well_w / 2, well_h / 2, 0]), wc + np.array([-well_w / 2, -well_h / 2, 0]), color=GREY, stroke_width=3.5),
                Line(wc + np.array([-well_w / 2, -well_h / 2, 0]), wc + np.array([well_w / 2, -well_h / 2, 0]), color=GREY, stroke_width=3.5),
                Line(wc + np.array([well_w / 2, -well_h / 2, 0]), wc + np.array([well_w / 2, well_h / 2, 0]), color=GREY, stroke_width=3.5),
            )
            wells.add(VGroup(liquid, u_shape))
            wf = untyped_cell(radius=0.17, stroke_width=2.8).move_to(wc + DOWN * (well_h * 0.25))
            well_founders.add(wf)

        well_lbl = T("1 cell per well", size=28, color=TEXT).move_to([0.8, 1.1, 0])
        self.play(FadeOut(dish), FadeOut(clusters), FadeIn(wells), FadeIn(well_founders), FadeIn(well_lbl), run_time=0.85)

        # Helper cells on "need added helper cells"
        self.at("need added helper cells")
        hl_well = wells[1]
        hl_founder = well_founders[1]
        helper = hatched_layer(width=well_w - 0.12, height=0.34, color=HELPER_GREY, angle_step=0.2)
        helper.move_to([hl_well.get_center()[0], -0.35 - well_h / 2 + 0.19, 0])
        helper_lbl = T("helper cells (not counted)", size=26, color=HELPER_GREY).next_to(hl_well, DOWN, buff=0.28)
        self.play(
            FadeIn(helper, shift=RIGHT * 0.5),
            hl_founder.animate.shift(UP * 0.36),
            FadeIn(helper_lbl),
            run_time=0.8,
        )
        # Founder divides smoothly above helper layer
        div_pts = packed_offsets(6, spacing=0.28, seed=31)
        grown = VGroup(*[untyped_cell(radius=0.12, stroke_width=2.2).move_to(hl_founder.get_center() + p) for p in div_pts])
        self.play(ReplacementTransform(hl_founder, grown), run_time=1.0)
        self.finish()


# ==============================================================================
# S04: HIGH SCHOOL — SELF-RENEWAL
# ==============================================================================
class S04HsRenew(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge, scope_tag("schematic"))

        dish_c = np.array([-0.2, 0.05, 0.0])
        dish = dish_topdown(radius=2.55, center=dish_c)
        self.add(dish)

        # Left side: stem cell asymmetric division
        stem_pos = dish_c + np.array([-1.05, 0.55, 0])
        stem = untyped_cell(radius=0.28, stroke_width=3.2).move_to(stem_pos)
        self.add(stem)

        self.at("specialized cells")
        d_white = untyped_cell(radius=0.25, stroke_width=3.2).move_to(stem_pos + np.array([-0.55, -0.9, 0]))
        d_teal = branched_cell(radius=0.27, color=TEAL, angle=0.4).move_to(stem_pos + np.array([0.55, -0.9, 0]))
        a1 = Arrow(stem_pos + DOWN * 0.28, d_white.get_top() + UP * 0.04, buff=0.05, stroke_width=2.8, color=TEXT, max_tip_length_to_length_ratio=0.22)
        a2 = Arrow(stem_pos + DOWN * 0.28, d_teal.get_top() + UP * 0.04, buff=0.05, stroke_width=2.8, color=TEAL, max_tip_length_to_length_ratio=0.22)
        stem_lbl = T("stem cell", size=26, color=TEXT).next_to(stem, UP, buff=0.16)
        self.play(FadeIn(stem_lbl), run_time=0.5)
        self.play(GrowArrow(a1), GrowArrow(a2), run_time=1.0)
        self.play(FadeIn(d_white, shift=DOWN * 0.15), FadeIn(d_teal, shift=DOWN * 0.15), run_time=1.2)

        # Right side: short-lived cell divides briefly then specializes (GOLD)
        self.at("short")
        short_pos = dish_c + np.array([1.08, 0.55, 0])
        short_cell = untyped_cell(radius=0.20, stroke_width=2.8).move_to(short_pos)
        short_lbl = T("short-lived", size=26, color=GOLD).next_to(short_cell, UP, buff=0.16)
        self.play(FadeIn(short_cell), FadeIn(short_lbl), run_time=0.55)

        # Divide briefly: 1 -> 2 -> 4 -> 8
        for n, rad in [(2, 0.16), (4, 0.14), (8, 0.12)]:
            pts = packed_offsets(n, spacing=rad * 2.1, seed=44)
            cl = VGroup(*[untyped_cell(radius=rad, stroke_width=2.2).move_to(short_pos + DOWN * 0.58 + p) for p in pts])
            self.play(ReplacementTransform(short_cell, cl), run_time=0.65)
            short_cell = cl

        self.at("specialize")
        gold_pts = packed_offsets(8, spacing=0.12 * 2.1, seed=44)
        gold_cl = VGroup(*[rounded_cell(radius=0.12, color=GOLD).move_to(short_pos + DOWN * 0.58 + p) for p in gold_pts])
        self.play(ReplacementTransform(short_cell, gold_cl), run_time=0.75)
        stop_lbl = T("stops dividing", size=24, color=GOLD).next_to(dish, RIGHT, buff=0.25).shift(DOWN * 0.35)
        self.play(FadeIn(stop_lbl), run_time=0.5)

        # Serial replating / regrowing colonies from single cells
        self.at("regrowing colonies")
        self.play(
            FadeOut(dish), FadeOut(stem), FadeOut(stem_lbl), FadeOut(a1), FadeOut(a2),
            FadeOut(d_white), FadeOut(d_teal), FadeOut(short_lbl), FadeOut(gold_cl), FadeOut(stop_lbl),
            run_time=0.45,
        )

        # Three rounds side by side: round 1 -> round 2 -> round 3
        r_xs = [-3.6, 0.0, 3.6]
        r_y = -0.35
        r_dishes = VGroup(*[dish_topdown(radius=1.18, center=(x, r_y, 0)) for x in r_xs])
        c1_pts = packed_offsets(7, spacing=0.32, seed=5)
        c2_pts = packed_offsets(7, spacing=0.32, seed=19)
        c3_pts = packed_offsets(7, spacing=0.32, seed=27)
        c1 = VGroup(*[
            untyped_cell(radius=0.12, stroke_width=2.4, fill_opacity=0.85)
            .set_stroke(TEXT, 2.4, opacity=1.0)
            .move_to([r_xs[0] + p[0], r_y + p[1], 0])
            for p in c1_pts
        ])
        self.play(FadeIn(r_dishes[0]), FadeIn(c1), run_time=0.45)

        # Transfer one single descendant from dish 1 into fresh dish 2, then regrow
        arr1 = Arrow([r_xs[0] + 1.32, r_y, 0], [r_xs[1] - 1.32, r_y, 0], buff=0.05, stroke_width=3.2, color=TEXT)
        mover1 = untyped_cell(radius=0.14, stroke_width=2.8, fill_opacity=0.9).set_stroke(TEXT, 2.8, opacity=1.0).move_to(c1[0].get_center())
        self.add(mover1)
        self.play(FadeIn(r_dishes[1]), GrowArrow(arr1), mover1.animate.move_to([r_xs[1], r_y, 0]), run_time=0.75)
        c2 = VGroup(*[
            untyped_cell(radius=0.12, stroke_width=2.4, fill_opacity=0.85)
            .set_stroke(TEXT, 2.4, opacity=1.0)
            .move_to([r_xs[1] + p[0], r_y + p[1], 0])
            for p in c2_pts
        ])
        self.play(
            FadeOut(mover1, run_time=0.25),
            LaggedStart(*[GrowFromCenter(cell) for cell in c2], lag_ratio=0.08, run_time=0.65),
        )

        # Repeat: transfer one single descendant from dish 2 into fresh dish 3, then regrow
        self.at("again and again")
        arr2 = Arrow([r_xs[1] + 1.32, r_y, 0], [r_xs[2] - 1.32, r_y, 0], buff=0.05, stroke_width=3.2, color=TEXT)
        mover2 = untyped_cell(radius=0.14, stroke_width=2.8, fill_opacity=0.9).set_stroke(TEXT, 2.8, opacity=1.0).move_to(c2[0].get_center())
        self.add(mover2)
        self.play(FadeIn(r_dishes[2]), GrowArrow(arr2), mover2.animate.move_to([r_xs[2], r_y, 0]), run_time=0.65)
        c3 = VGroup(*[
            untyped_cell(radius=0.12, stroke_width=2.4, fill_opacity=0.85)
            .set_stroke(TEXT, 2.4, opacity=1.0)
            .move_to([r_xs[2] + p[0], r_y + p[1], 0])
            for p in c3_pts
        ])
        self.play(
            FadeOut(mover2, run_time=0.22),
            LaggedStart(*[GrowFromCenter(cell) for cell in c3], lag_ratio=0.08, run_time=0.6),
        )

        self.at("test")
        sr_lbl = T("self-renewal test", size=32, color=GOLD, weight=BOLD).move_to([0.0, -2.45, 0])
        self.play(FadeIn(sr_lbl, shift=UP * 0.1), run_time=0.45)
        self.finish()


# ==============================================================================
# S05: HIGH SCHOOL — SOFT AGAR (side cross-section)
# ==============================================================================
class S05HsAgar(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge, scope_tag("schematic"))

        # Side cross-section of a dish filling ~65% height
        dc = np.array([0.4, -0.1, 0])
        dw, dh = 8.4, 4.6
        left_w = Line(dc + [-dw / 2, dh / 2, 0], dc + [-dw / 2, -dh / 2, 0], color=GREY, stroke_width=5)
        bot_w = Line(dc + [-dw / 2, -dh / 2, 0], dc + [dw / 2, -dh / 2, 0], color=TEXT, stroke_width=6)
        right_w = Line(dc + [dw / 2, -dh / 2, 0], dc + [dw / 2, dh / 2, 0], color=GREY, stroke_width=5)
        liquid = Rectangle(width=dw - 0.1, height=dh * 0.72, stroke_width=0, fill_color=LIQUID_TINT, fill_opacity=0.65)
        liquid.move_to(dc + DOWN * (dh * 0.13))
        surface_lbl = T("surface", size=26, color=TEXT).next_to(bot_w, DOWN, buff=0.18)

        # Flat normal cell anchored on surface
        flat_c = Ellipse(width=0.95, height=0.34, stroke_color=TEXT, stroke_width=3.2, fill_color=BG, fill_opacity=0.9)
        flat_c.move_to(dc + [-0.0, -dh / 2 + 0.19, 0])
        norm_lbl = T("normal cell", size=28, color=TEXT).next_to(flat_c, UP, buff=0.22)
        self.add(liquid, left_w, bot_w, right_w, surface_lbl, flat_c, norm_lbl)

        self.at("anchored")
        two_cells = VGroup(
            Ellipse(width=0.82, height=0.34, stroke_color=TEXT, stroke_width=3.2, fill_color=BG, fill_opacity=0.9).move_to(dc + [-0.55, -dh / 2 + 0.19, 0]),
            Ellipse(width=0.82, height=0.34, stroke_color=TEXT, stroke_width=3.2, fill_color=BG, fill_opacity=0.9).move_to(dc + [0.55, -dh / 2 + 0.19, 0]),
        )
        self.play(ReplacementTransform(flat_c, two_cells), norm_lbl.animate.shift(UP * 0.25), run_time=1.3)

        # Cross-fade to translucent SLATE BLUE soft agar gel
        self.at("soft agar")
        agar = Rectangle(width=dw - 0.1, height=dh * 0.78, stroke_width=0, fill_color=SLATE_BLUE, fill_opacity=0.58)
        agar.move_to(dc + DOWN * (dh * 0.10))
        agar_lbl = T("soft agar", size=30, color="#9BC4E8", weight=BOLD).move_to(dc + [0, dh * 0.37, 0])

        susp_norm = untyped_cell(radius=0.24, stroke_width=3.2).move_to(dc + [-2.0, -0.1, 0])
        susp_norm_lbl = T("normal cell", size=26, color=TEXT).next_to(susp_norm, DOWN, buff=0.24)
        susp_tum = rounded_cell(radius=0.24, color=ORANGE, stroke_width=3.2).move_to(dc + [2.0, -0.1, 0])
        susp_tum_lbl = T("tumor-like cell", size=26, color=ORANGE).next_to(susp_tum, DOWN, buff=0.24)

        self.play(
            FadeOut(liquid), FadeOut(surface_lbl), FadeOut(two_cells), FadeOut(norm_lbl),
            FadeIn(agar), FadeIn(agar_lbl),
            FadeIn(susp_norm), FadeIn(susp_norm_lbl),
            FadeIn(susp_tum), FadeIn(susp_tum_lbl),
            run_time=1.2,
        )

        # Normal cell stays single
        self.at("stay single")
        stay_ring = Circle(radius=0.40, stroke_color=TEXT, stroke_width=2.0).move_to(susp_norm.get_center())
        self.play(Create(stay_ring), run_time=0.8)

        # Tumor-like cell divides repeatedly into suspended cluster
        self.at("tumor")
        tum_cluster = susp_tum
        for n, rad in [(2, 0.21), (4, 0.19), (8, 0.16), (14, 0.14)]:
            pts = packed_offsets(n, spacing=rad * 2.05, seed=7)
            nc = VGroup(*[rounded_cell(radius=rad, color=ORANGE, stroke_width=2.0).move_to(dc + [2.0, -0.1, 0] + p) for p in pts])
            self.play(
                ReplacementTransform(tum_cluster, nc),
                susp_tum_lbl.animate.next_to(nc, DOWN, buff=0.22),
                run_time=0.55,
            )
            tum_cluster = nc
        self.finish()


# ==============================================================================
# S06: HIGH SCHOOL — COMMON USES (objects only, no people)
# ==============================================================================
class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge, scope_tag("schematic"))

        # Carried dish shrinks slightly at top center and feeds 3 small objects below
        dish = dish_topdown(radius=1.05, center=(0.0, 1.55, 0))
        seed_cl = VGroup(*[untyped_cell(radius=0.10, stroke_width=2.0).move_to(dish.get_center() + p)
                           for p in packed_offsets(5, spacing=0.25, seed=3)])
        self.add(dish, seed_cl)

        xs = [-4.0, 0.0, 4.0]
        obj_y = -0.95

        # 1. Cancer researcher: soft-agar dish + clear dropper beside upper-right rim
        self.at("cancer researchers")
        agar_d = dish_topdown(radius=0.82, center=(xs[0], obj_y, 0), tint=SLATE_BLUE, tint_opacity=0.65)
        tum_dot = VGroup(*[rounded_cell(radius=0.10, color=ORANGE, stroke_width=1.6).move_to([xs[0] + p[0], obj_y + p[1], 0])
                           for p in packed_offsets(5, spacing=0.21, seed=8)])
        # Recognizable dropper: bulb + collar + tapered glass tube + tip + droplet
        bulb = RoundedRectangle(corner_radius=0.09, width=0.22, height=0.28,
                                stroke_color=TEXT, stroke_width=2.0,
                                fill_color=HELPER_GREY, fill_opacity=0.9).move_to([0, 0.36, 0])
        collar = RoundedRectangle(corner_radius=0.02, width=0.24, height=0.07,
                                  stroke_color=TEXT, stroke_width=1.6,
                                  fill_color=TEXT, fill_opacity=0.85).move_to([0, 0.21, 0])
        tube = Polygon([-0.08, 0.18, 0], [0.08, 0.18, 0], [0.035, -0.22, 0], [-0.035, -0.22, 0],
                       stroke_color=TEXT, stroke_width=2.0,
                       fill_color="#BFD8EA", fill_opacity=0.35)
        tip = Polygon([-0.035, -0.22, 0], [0.035, -0.22, 0], [0.0, -0.34, 0],
                      stroke_color=TEXT, stroke_width=1.8,
                      fill_color="#BFD8EA", fill_opacity=0.55)
        droplet = Dot(radius=0.04, color=TEXT).move_to([0, -0.44, 0])
        dropper = VGroup(bulb, collar, tube, tip, droplet).rotate(0.55).move_to([xs[0] - 0.98, obj_y + 0.82, 0])
        a1 = Arrow(dish.get_bottom() + LEFT * 0.55, [xs[0] + 0.12, obj_y + 1.02, 0],
                   buff=0.08, stroke_width=2.8, color=GREY, max_tip_length_to_length_ratio=0.14)
        lbl1 = T("cancer researcher", size=26, color=TEXT).move_to([xs[0], obj_y - 1.32, 0])
        self.play(GrowArrow(a1), FadeIn(agar_d), FadeIn(tum_dot), FadeIn(dropper), FadeIn(lbl1), run_time=0.7)

        # 2. Stem-cell biologist: row of wells with regrown WHITE-OUTLINE colonies
        self.at("stem cell biologists")
        row_wells = VGroup()
        for dx in (-0.72, 0.0, 0.72):
            w = Circle(radius=0.30, stroke_color=GREY, stroke_width=2.8, fill_color=LIQUID_TINT, fill_opacity=0.8).move_to([xs[1] + dx, obj_y, 0])
            col = VGroup(*[untyped_cell(radius=0.06, stroke_width=1.5).move_to([xs[1] + dx + p[0], obj_y + p[1], 0])
                           for p in packed_offsets(4, spacing=0.13, seed=9)])
            row_wells.add(VGroup(w, col))
        a2 = Arrow(dish.get_bottom(), row_wells.get_top() + UP * 0.02,
                   buff=0.08, stroke_width=2.8, color=GREY, max_tip_length_to_length_ratio=0.22)
        lbl2 = T("stem-cell biologist", size=26, color=TEXT).move_to([xs[1], obj_y - 1.32, 0])
        self.play(GrowArrow(a2), FadeIn(row_wells), FadeIn(lbl2), run_time=0.7)

        # 3. Microbiologist: spread plate dotted evenly with discrete small colonies
        self.at("microbiologists")
        a3 = Arrow(dish.get_bottom() + RIGHT * 0.4, [xs[2], obj_y + 1.0, 0], buff=0.1, stroke_width=2.8, color=GREY)
        plate = dish_topdown(radius=0.82, center=(xs[2], obj_y, 0), tint="#2B2E26", tint_opacity=0.75)
        rng = np.random.default_rng(19)
        dots = VGroup()
        for _ in range(14):
            ang = rng.uniform(0, TAU)
            r = 0.65 * np.sqrt(rng.uniform(0.05, 1.0))
            dots.add(Dot(radius=0.055, color=TEXT).move_to([xs[2] + r * np.cos(ang), obj_y + r * np.sin(ang), 0]))
        lbl3 = T("microbiologist", size=26, color=TEXT).move_to([xs[2], obj_y - 1.32, 0])
        self.play(GrowArrow(a3), FadeIn(plate), FadeIn(dots), FadeIn(lbl3), run_time=0.7)
        self.finish()


# ==============================================================================
# S07: COLLEGE — READOUT (Hex hops HS -> College)
# ==============================================================================
class S07ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # start on HS
        self.add(badge, scope_tag("schematic"))

        # Two enlarged wells side by side
        w_left_c = np.array([-1.9, 0.0, 0])
        w_right_c = np.array([2.2, 0.0, 0])
        wr = 1.65
        w_left = Circle(radius=wr, stroke_color=GREY, stroke_width=4.0, fill_color=LIQUID_TINT, fill_opacity=0.8).move_to(w_left_c)
        w_right = Circle(radius=wr, stroke_color=GREY, stroke_width=4.0, fill_color=LIQUID_TINT, fill_opacity=0.8).move_to(w_right_c)

        f_left = untyped_cell(radius=0.18, stroke_width=2.8).move_to(w_left_c)
        f_right = untyped_cell(radius=0.18, stroke_width=2.8).move_to(w_right_c)
        self.add(w_left, w_right, f_left, f_right)

        self.at("first count how")
        badge_hop(self, badge, 2, run_time=0.6)

        # Left grows into a colony; right stays single (dimmed)
        pts = packed_offsets(10, spacing=0.38, seed=13)
        colony_raw = VGroup()
        for idx, p in enumerate(pts):
            if idx % 2 == 0:
                colony_raw.add(branched_cell(radius=0.16, color=TEXT, stroke_width=2.6, angle=idx * 0.6).move_to(w_left_c + p))
            else:
                colony_raw.add(untyped_cell(radius=0.14, stroke_width=2.6).move_to(w_left_c + p))

        lbl_grew = T("grew a colony", size=26, color=TEXT).next_to(w_left, DOWN, buff=0.22)
        lbl_single = T("stayed single", size=26, color=GREY).next_to(w_right, DOWN, buff=0.22)
        self.play(
            ReplacementTransform(f_left, colony_raw),
            f_right.animate.set_opacity(0.35),
            FadeIn(lbl_grew),
            FadeIn(lbl_single),
            run_time=1.0,
        )

        # Stain wash sweeps across grown colony revealing TEAL branched & GOLD rounded
        self.at("stain colonies")
        wash = Rectangle(width=0.55, height=wr * 2.1, stroke_width=0, fill_color=TEAL, fill_opacity=0.28)
        wash.move_to(w_left_c + LEFT * (wr + 0.1))
        colony_stained = VGroup()
        for idx, p in enumerate(pts):
            if idx % 2 == 0:
                colony_stained.add(branched_cell(radius=0.16, color=TEAL, stroke_width=2.8, angle=idx * 0.6).move_to(w_left_c + p))
            else:
                colony_stained.add(rounded_cell(radius=0.14, color=GOLD, stroke_width=2.6).move_to(w_left_c + p))
        self.play(FadeIn(wash), run_time=0.2)
        self.play(
            wash.animate.move_to(w_left_c + RIGHT * (wr + 0.1)),
            ReplacementTransform(colony_raw, colony_stained),
            run_time=1.1,
        )
        self.play(FadeOut(wash), run_time=0.2)

        # Compare two colonies: single-type (all TEAL) vs mixed (TEAL + GOLD)
        self.at("a mixed colony")
        teal_only = VGroup(*[
            branched_cell(radius=0.16, color=TEAL, stroke_width=2.8, angle=idx * 0.5).move_to(w_right_c + p)
            for idx, p in enumerate(pts)
        ])
        new_lbl_left = T("mixed", size=30, color=GOLD, weight=BOLD).next_to(w_left, DOWN, buff=0.22)
        new_lbl_right = T("single-type", size=30, color=TEAL, weight=BOLD).next_to(w_right, DOWN, buff=0.22)
        self.play(
            FadeOut(f_right),
            FadeIn(teal_only),
            swap(lbl_grew, new_lbl_left, run_time=0.45),
            swap(lbl_single, new_lbl_right, run_time=0.45),
            run_time=0.75,
        )

        # Trace line from mixed colony back to its single founder
        self.at("one founder made both")
        founder_dot = untyped_cell(radius=0.16, stroke_width=3.2).move_to(w_left_c + UP * (wr + 0.72))
        trace = Line(founder_dot.get_bottom(), w_left_c + UP * 0.1, color=TEXT, stroke_width=2.8)
        f_lbl = T("1 founder", size=24, color=TEXT).next_to(founder_dot, RIGHT, buff=0.16)
        self.play(FadeIn(founder_dot), FadeIn(f_lbl), Create(trace), run_time=0.65)
        self.finish()


# ==============================================================================
# HELPER: build the exact 10x10 well grid shared by s08, s09, s10
# ==============================================================================
def build_100_grid(center=(-1.05, 0.05, 0), cell_s=0.43, buff=0.06, stage="all"):
    """Build 10x10 well grid. Returns (grid_group, wells_list, outer_border, grown_rects)."""
    grown, mixed, teal_only, gold_only = grid_100_state(seed=7)
    cx, cy, _ = center
    step = cell_s + buff
    start_x = cx - 4.5 * step
    start_y = cy + 4.5 * step

    wells = []
    vg = VGroup()
    grown_marks = VGroup()
    mixed_marks = VGroup()
    non_grown = VGroup()

    for idx in range(100):
        r, c = divmod(idx, 10)
        px = start_x + c * step
        py = start_y - r * step
        box = Square(side_length=cell_s, stroke_color="#55606E", stroke_width=1.4,
                     fill_color=LIQUID_TINT, fill_opacity=0.85).move_to([px, py, 0])
        if idx in mixed:
            inner = VGroup(
                Dot(radius=0.09, color=TEAL).move_to([px - 0.075, py + 0.02, 0]),
                Dot(radius=0.085, color=GOLD).move_to([px + 0.075, py - 0.02, 0]),
            )
            gm = Square(side_length=cell_s + 0.02, stroke_color=TEXT, stroke_width=2.2, fill_opacity=0).move_to([px, py, 0])
            grown_marks.add(gm)
            mixed_marks.add(Square(side_length=cell_s + 0.03, stroke_color=GOLD, stroke_width=2.6, fill_opacity=0).move_to([px, py, 0]))
        elif idx in teal_only:
            inner = Dot(radius=0.115, color=TEAL).move_to([px, py, 0])
            gm = Square(side_length=cell_s + 0.02, stroke_color=TEXT, stroke_width=2.2, fill_opacity=0).move_to([px, py, 0])
            grown_marks.add(gm)
        elif idx in gold_only:
            inner = Dot(radius=0.115, color=GOLD).move_to([px, py, 0])
            gm = Square(side_length=cell_s + 0.02, stroke_color=TEXT, stroke_width=2.2, fill_opacity=0).move_to([px, py, 0])
            grown_marks.add(gm)
        else:
            inner = Circle(radius=0.06, stroke_color=TEXT, stroke_width=1.5, fill_opacity=0).move_to([px, py, 0])
            non_grown.add(VGroup(box, inner))
        w = VGroup(box, inner)
        wells.append(w)
        vg.add(w)

    outer = SurroundingRectangle(vg, color=TEXT, stroke_width=3.2, buff=0.1, corner_radius=0.08)
    grid_grp = VGroup(vg, outer, grown_marks, mixed_marks)
    return grid_grp, vg, outer, grown_marks, mixed_marks, non_grown, sorted(mixed)


# ==============================================================================
# S08: COLLEGE — PREDICT
# ==============================================================================
class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge, scope_tag("schematic"))

        grid_grp, vg, outer, grown_marks, mixed_marks, non_grown, mixed_ids = build_100_grid()
        # Start with unstained founders in all 100 wells (hide stroke only, keep fill_opacity=0!)
        grown_marks.set_stroke(opacity=0)
        mixed_marks.set_stroke(opacity=0)
        self.add(vg, outer)

        # Readout column on the right
        rx = 4.15
        r1 = M("100 cells plated", size=28, color=TEXT).move_to([rx, 1.55, 0])
        r2 = M("50 colonies grew", size=28, color=TEAL).move_to([rx, 0.72, 0])
        r3 = M("10 mixed clones", size=28, color=GOLD).move_to([rx, -0.11, 0])

        self.at("100")
        self.play(outer.animate.set_stroke(GOLD, 5.0), FadeIn(r1, shift=LEFT * 0.15), run_time=0.65)
        self.play(outer.animate.set_stroke(TEXT, 3.2), run_time=0.45)

        self.at("50")
        self.play(grown_marks.animate.set_stroke(opacity=1.0), FadeIn(r2, shift=LEFT * 0.15), run_time=0.85)

        self.at("10")
        # Magnify one mixed well briefly then return (kept inside outer border)
        m_well = vg[mixed_ids[0]].copy()
        m_pos = m_well.get_center().copy()
        grid_center = outer.get_center()
        nudge = (grid_center - m_pos) * 0.25
        self.add(m_well)
        self.play(
            mixed_marks.animate.set_stroke(opacity=1.0),
            FadeIn(r3, shift=LEFT * 0.15),
            m_well.animate.scale(1.8).move_to(m_pos + nudge),
            run_time=0.7,
        )
        self.play(m_well.animate.scale(1 / 1.8).move_to(m_pos), run_time=0.55)
        self.remove(m_well)

        self.at("what percent")
        q = question_card("What percent of the clones are mixed?", left=-6.1, y=-3.05, size=29, max_w=9.0)
        self.play(FadeIn(q, shift=UP * 0.12), run_time=0.55)
        self.finish()


# ==============================================================================
# S09: PREDICT PAUSE (4.5 s silent)
# ==============================================================================
class S09Pause(PredictPause):
    QUESTION = "What percent of the clones are mixed?"
    SECONDS = 4.5
    CARD = {"left": -6.1, "y": -3.05, "size": 29, "max_w": 9.0}
    RING_AT = (5.75, -2.25, 0)

    def backdrop(self):
        badge = level_badge(2)
        grid_grp, vg, outer, grown_marks, mixed_marks, non_grown, _ = build_100_grid()
        rx = 4.15
        r1 = M("100 cells plated", size=28, color=TEXT).move_to([rx, 1.55, 0])
        r2 = M("50 colonies grew", size=28, color=TEAL).move_to([rx, 0.72, 0])
        r3 = M("10 mixed clones", size=28, color=GOLD).move_to([rx, -0.11, 0])
        return VGroup(badge, grid_grp, r1, r2, r3, scope_tag("schematic"))


# ==============================================================================
# S10: COLLEGE — ANSWER (20% = 10 / 50 = 1/5)
# ==============================================================================
class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        grid_grp, vg, outer, grown_marks, mixed_marks, non_grown, _ = build_100_grid()
        rx = 4.15
        r1 = M("100 cells plated", size=28, color=TEXT).move_to([rx, 2.05, 0])
        r2 = M("50 colonies grew", size=28, color=TEAL).move_to([rx, 1.35, 0])
        r3 = M("10 mixed clones", size=28, color=GOLD).move_to([rx, 0.45, 0])
        q = question_card("What percent of the clones are mixed?", left=-6.1, y=-3.05, size=29, max_w=9.0)
        self.add(badge, grid_grp, r1, r2, r3, q, scope_tag("schematic"))

        # Answer pops GREEN beside question (clear of q and scope_tag)
        ans_big = M("20%", size=44, color=GREEN).move_to([4.25, -3.05, 0])
        self.play(FadeIn(ans_big, scale=1.15), run_time=0.6)

        # Build equation piece by piece
        self.at("ten mixed clones")
        num_tag = T("numerator", size=22, color=GOLD).move_to([rx, 0.08, 0])
        eq1 = M("10 ÷ 50", size=34, color=TEXT).move_to([rx, -0.68, 0])
        self.play(mixed_marks.animate.set_stroke(GOLD, 4.0), FadeIn(eq1), FadeIn(num_tag), run_time=0.75)

        self.at("fifty colonies")
        den_tag = T("denominator", size=22, color=TEAL).move_to([rx, 0.98, 0])
        self.play(grown_marks.animate.set_stroke(TEXT, 3.0), FadeIn(den_tag), run_time=0.65)

        self.at("one")
        eq2 = M("= 1/5", size=34, color=TEXT).move_to([rx, -1.22, 0])
        eq3 = M("= 20%", size=38, color=GREEN).move_to([rx, -1.78, 0])
        sub_lbl = T("of colonies that grew", size=22, color=GREEN).move_to([rx, -2.25, 0])
        self.play(FadeIn(eq2), run_time=0.45)
        self.play(FadeIn(eq3), FadeIn(sub_lbl), run_time=0.55)

        self.at("not the one hundred plated")
        self.play(outer.animate.set_stroke(GOLD, 5.2), run_time=0.45)
        self.play(outer.animate.set_stroke(TEXT, 3.2), run_time=0.45)

        self.at("cells that never grew")
        qmarks = VGroup()
        fade_inners = []
        for w in list(non_grown):
            fade_inners.append(w[1].animate.set_opacity(0))
            qmarks.add(T("?", size=22, color=GREY).move_to(w.get_center()))
        self.play(non_grown.animate.set_opacity(0.28), *fade_inners, FadeIn(qmarks), run_time=0.75)
        self.finish()


# ==============================================================================
# S11: GRADUATE — CONTROLS (Hex hops College -> Graduate)
# ==============================================================================
class S11GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # start on College
        self.add(badge, scope_tag("schematic"))

        # Well check: left GREEN (1 founder) vs right RED dashed (2 founders merge)
        w1_c = np.array([-1.9, -0.1, 0])
        w2_c = np.array([2.4, -0.1, 0])
        wr = 1.65

        w1_bg = Circle(radius=wr, stroke_color=GREEN, stroke_width=4.5, fill_color=LIQUID_TINT, fill_opacity=0.85).move_to(w1_c)
        h1 = hatched_layer(width=2.1, height=0.28, color=HELPER_GREY, angle_step=0.22).move_to(w1_c + DOWN * 1.05)
        f1 = untyped_cell(radius=0.18, stroke_width=3.0).move_to(w1_c + UP * 0.1)
        lbl1 = T("1 founder: valid", size=26, color=GREEN).next_to(w1_bg, DOWN, buff=0.22)
        self.add(w1_bg, h1, f1, lbl1)

        self.at("what could fool")
        badge_hop(self, badge, 3, run_time=0.6)

        self.at("starts with one founder")
        c1 = VGroup(*[untyped_cell(radius=0.13, stroke_width=2.2).move_to(w1_c + UP * 0.1 + p)
                      for p in packed_offsets(7, spacing=0.28, seed=17)])
        self.play(ReplacementTransform(f1, c1), run_time=0.8)

        # Second well: dashed RED, 2 founders merge into false mixed clone
        self.at("two can merge")
        w2_bg = DashedVMobject(Circle(radius=wr, stroke_color=RED, stroke_width=4.5).move_to(w2_c), num_dashes=26)
        w2_fill = Circle(radius=wr - 0.02, stroke_width=0, fill_color=LIQUID_TINT, fill_opacity=0.85).move_to(w2_c)
        fa = branched_cell(radius=0.18, color=TEAL, angle=0.3).move_to(w2_c + LEFT * 0.65)
        fb = rounded_cell(radius=0.16, color=GOLD).move_to(w2_c + RIGHT * 0.65)
        self.play(FadeIn(w2_fill), Create(w2_bg), FadeIn(fa), FadeIn(fb), run_time=0.55)

        ca = VGroup(*[branched_cell(radius=0.13, color=TEAL, angle=i * 0.5).move_to(w2_c + LEFT * 0.38 + p)
                      for i, p in enumerate(packed_offsets(5, spacing=0.26, seed=3))])
        cb = VGroup(*[rounded_cell(radius=0.12, color=GOLD).move_to(w2_c + RIGHT * 0.38 + p)
                      for p in packed_offsets(5, spacing=0.26, seed=4)])
        lbl2 = T("false mixed clone", size=26, color=RED).next_to(w2_fill, DOWN, buff=0.22)
        self.play(ReplacementTransform(fa, ca), ReplacementTransform(fb, cb), FadeIn(lbl2), run_time=0.9)

        # Transition to soft agar controls
        self.at("in soft agar")
        self.play(
            FadeOut(w1_bg), FadeOut(h1), FadeOut(c1), FadeOut(lbl1),
            FadeOut(w2_fill), FadeOut(w2_bg), FadeOut(ca), FadeOut(cb), FadeOut(lbl2),
            run_time=0.45,
        )

        dc = np.array([0.4, -0.1, 0])
        dw, dh = 8.4, 4.3
        agar = Rectangle(width=dw, height=dh, stroke_color=GREY, stroke_width=3.5, fill_color=SLATE_BLUE, fill_opacity=0.52).move_to(dc)
        agar_title = T("soft agar controls", size=28, color="#9BC4E8", weight=BOLD).next_to(agar, UP, buff=0.18)

        norm_c = untyped_cell(radius=0.22, stroke_width=3.0).move_to(dc + LEFT * 2.1)
        norm_ring = Circle(radius=0.58, stroke_color=GREEN, stroke_width=4.0).move_to(norm_c.get_center())
        norm_lbl = T("needs anchoring", size=26, color=GREEN).next_to(norm_ring, DOWN, buff=0.2)

        tum_c = rounded_cell(radius=0.22, color=ORANGE, stroke_width=3.0).move_to(dc + RIGHT * 2.1)
        tum_ring = Circle(radius=0.72, stroke_color=GREEN, stroke_width=4.0).move_to(tum_c.get_center())
        tum_lbl = T("known tumor cells", size=26, color=GREEN).next_to(tum_ring, DOWN, buff=0.2)

        self.play(FadeIn(agar), FadeIn(agar_title), FadeIn(norm_c), FadeIn(tum_c), run_time=0.5)

        self.at("stay single")
        self.play(Create(norm_ring), FadeIn(norm_lbl), run_time=0.5)

        self.at("known tumor cells")
        tum_col = VGroup(*[rounded_cell(radius=0.13, color=ORANGE, stroke_width=1.8).move_to(dc + RIGHT * 2.1 + p)
                           for p in packed_offsets(9, spacing=0.26, seed=7)])
        self.play(ReplacementTransform(tum_c, tum_col), Create(tum_ring), FadeIn(tum_lbl), run_time=0.8)

        self.at("if normal cells grow")
        norm_fail = VGroup(*[untyped_cell(radius=0.13, stroke_width=2.0).move_to(dc + LEFT * 2.1 + p)
                             for p in packed_offsets(8, spacing=0.26, seed=12)])
        fail_ring = DashedVMobject(Circle(radius=0.72, stroke_color=RED, stroke_width=4.5).move_to(dc + LEFT * 2.1), num_dashes=20)
        fail_lbl = T("test failed", size=28, color=RED, weight=BOLD).next_to(fail_ring, DOWN, buff=0.2)
        self.play(
            ReplacementTransform(norm_c, norm_fail),
            FadeOut(norm_ring),
            Create(fail_ring),
            swap(norm_lbl, fail_lbl, run_time=0.45),
            run_time=0.85,
        )
        self.finish()


# ==============================================================================
# S12: GRADUATE — LIMIT (potential in dish vs fate in tissue)
# ==============================================================================
class S12GradLimit(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge, scope_tag("schematic"))

        # Left: carried round dish ('potential: dish')
        dish_c = np.array([-2.9, -0.15, 0])
        dish = dish_topdown(radius=2.05, center=dish_c)
        dish_lbl = T("potential: dish", size=28, color=GOLD, weight=BOLD).move_to([dish_c[0], -2.65, 0])
        d_founder = untyped_cell(radius=0.18, stroke_width=3.0).move_to(dish_c)

        # Right: generic layered tissue block ('fate: tissue')
        tis_c = np.array([2.9, -0.15, 0])
        tw, th = 4.3, 3.8
        layer_h = th / 3
        layers = VGroup(*[
            Rectangle(width=tw, height=layer_h, stroke_color="#64707D", stroke_width=2.0,
                      fill_color=c, fill_opacity=0.65).move_to([tis_c[0], tis_c[1] + (1 - i) * layer_h, 0])
            for i, c in enumerate(["#27323C", "#2F3B47", "#27323C"])
        ])
        tis_lbl = T("fate: tissue", size=28, color=TEAL, weight=BOLD).move_to([tis_c[0], -2.65, 0])
        t_founder = untyped_cell(radius=0.18, stroke_width=3.0).move_to(tis_c)

        self.add(dish, dish_lbl, d_founder, layers, tis_lbl, t_founder)

        # Potential: dish founder produces both TEAL and GOLD
        self.at("potential")
        d_pts = packed_offsets(8, spacing=0.46, seed=21)
        d_col = VGroup(*[
            (branched_cell(radius=0.19, color=TEAL, angle=i * 0.6) if i % 2 == 0 else rounded_cell(radius=0.17, color=GOLD))
            .move_to(dish_c + p)
            for i, p in enumerate(d_pts)
        ])
        self.play(ReplacementTransform(d_founder, d_col), run_time=1.8)

        # Cue arrows in tissue steer descendants to TEAL only
        self.at("steer choices")
        cue_arrows = VGroup(
            Arrow(tis_c + UP * 1.65, tis_c + UP * 0.72, buff=0.05, stroke_width=3.5, color=TEAL),
            Arrow(tis_c + DOWN * 1.65, tis_c + DOWN * 0.72, buff=0.05, stroke_width=3.5, color=TEAL),
        )
        t_pts = packed_offsets(6, spacing=0.46, seed=22)
        t_col = VGroup(*[
            branched_cell(radius=0.19, color=TEAL, angle=i * 0.5).move_to(tis_c + p)
            for i, p in enumerate(t_pts)
        ])
        one_lbl = T("one possible outcome", size=24, color=TEAL).next_to(layers, UP, buff=0.16)
        self.play(GrowArrow(cue_arrows[0]), GrowArrow(cue_arrows[1]), FadeIn(one_lbl), run_time=0.75)
        self.play(ReplacementTransform(t_founder, t_col), run_time=1.1)

        # Wavy dish signal arcs coax GOLD
        self.at("coax out types")
        sig_arcs = VGroup(
            Arc(radius=1.55, start_angle=PI * 0.15, angle=PI * 0.35, arc_center=dish_c, stroke_color=GOLD, stroke_width=3.2),
            Arc(radius=1.55, start_angle=PI * 1.15, angle=PI * 0.35, arc_center=dish_c, stroke_color=GOLD, stroke_width=3.2),
        )
        self.play(Create(sig_arcs), run_time=1.2)

        # Lineage tracing: reset tissue to undivided founder with PURPLE mark
        self.at("mark a cell")
        t_marked = untyped_cell(radius=0.20, stroke_width=3.2).move_to(tis_c)
        pmark = Dot(radius=0.09, color=PURPLE).move_to(tis_c + UR * 0.16)
        marked_grp = VGroup(t_marked, pmark)
        pm_lbl = T("lineage mark", size=24, color=PURPLE).next_to(layers, UP, buff=0.16)
        self.play(
            FadeOut(t_col), FadeOut(cue_arrows),
            swap(one_lbl, pm_lbl, run_time=0.5),
            FadeIn(marked_grp),
            run_time=0.8,
        )

        self.at("follow its descendants")
        desc = VGroup()
        for i, p in enumerate(t_pts):
            cell = branched_cell(radius=0.19, color=TEAL, angle=i * 0.5).move_to(tis_c + p)
            tag = Dot(radius=0.075, color=PURPLE).move_to(tis_c + p + UR * 0.16)
            desc.add(VGroup(cell, tag))
        self.play(ReplacementTransform(marked_grp, desc), run_time=1.4)
        self.finish()


# ==============================================================================
# S13: GRADUATE — WHAT THE METHOD ENABLED (3 small objects, no people)
# ==============================================================================
class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge, scope_tag("schematic"))

        # Carried dish sits at left and feeds 3 small labeled objects popping in one per clause
        dish = dish_topdown(radius=1.05, center=(-4.3, -0.25, 0))
        d_cells = VGroup(*[untyped_cell(radius=0.09, stroke_width=2.0).move_to(dish.get_center() + p)
                           for p in packed_offsets(5, spacing=0.24, seed=10)])
        self.add(dish, d_cells)

        ys = [1.45, -0.25, -1.95]
        ix = -0.7
        lx = 0.55

        # 1. Transforming growth factors
        self.at("transforming growth factors")
        a1 = Arrow(dish.get_right() + UP * 0.35, [ix - 0.95, ys[0], 0], buff=0.1, stroke_width=2.6, color=GREY)
        g_dish = dish_topdown(radius=0.58, center=(ix, ys[0], 0), tint=SLATE_BLUE, tint_opacity=0.65)
        g_col = VGroup(*[rounded_cell(radius=0.08, color=ORANGE, stroke_width=1.4).move_to([ix + p[0], ys[0] + p[1], 0])
                         for p in packed_offsets(4, spacing=0.17, seed=1)])
        bulb = RoundedRectangle(corner_radius=0.07, width=0.18, height=0.22,
                                stroke_color=TEXT, stroke_width=1.8,
                                fill_color=HELPER_GREY, fill_opacity=0.9).move_to([0, 0.28, 0])
        collar = RoundedRectangle(corner_radius=0.02, width=0.20, height=0.055,
                                  stroke_color=TEXT, stroke_width=1.4,
                                  fill_color=TEXT, fill_opacity=0.85).move_to([0, 0.16, 0])
        tube = Polygon([-0.065, 0.13, 0], [0.065, 0.13, 0], [0.028, -0.17, 0], [-0.028, -0.17, 0],
                       stroke_color=TEXT, stroke_width=1.8,
                       fill_color="#BFD8EA", fill_opacity=0.35)
        tip = Polygon([-0.028, -0.17, 0], [0.028, -0.17, 0], [0.0, -0.27, 0],
                      stroke_color=TEXT, stroke_width=1.6,
                      fill_color="#BFD8EA", fill_opacity=0.55)
        droplet = Dot(radius=0.032, color=TEXT).move_to([0, -0.35, 0])
        drp = VGroup(bulb, collar, tube, tip, droplet).rotate(-0.55).move_to([ix + 0.72, ys[0] + 0.78, 0])
        l1 = T("transforming growth factors", size=26, color=TEXT).move_to([lx, ys[0], 0], aligned_edge=LEFT)
        self.play(GrowArrow(a1), FadeIn(g_dish), FadeIn(g_col), FadeIn(drp), FadeIn(l1), run_time=0.65)

        # 2. Multipotent neural progenitors
        self.at("multipotent")
        a2 = Arrow(dish.get_right(), [ix - 0.95, ys[1], 0], buff=0.1, stroke_width=2.6, color=GREY)
        m_dish = dish_topdown(radius=0.58, center=(ix, ys[1], 0))
        m_col = VGroup(*[
            (branched_cell(radius=0.10, color=TEAL, angle=i * 0.6) if i % 2 == 0 else rounded_cell(radius=0.09, color=GOLD))
            .move_to([ix + p[0], ys[1] + p[1], 0])
            for i, p in enumerate(packed_offsets(5, spacing=0.22, seed=2))
        ])
        l2 = T("multipotent neural progenitors", size=26, color=TEXT).move_to([lx, ys[1], 0], aligned_edge=LEFT)
        self.play(GrowArrow(a2), FadeIn(m_dish), FadeIn(m_col), FadeIn(l2), run_time=0.65)

        # 3. Induced pluripotent stem cells
        self.at("induced pluripotent")
        a3 = Arrow(dish.get_right() + DOWN * 0.35, [ix - 0.95, ys[2], 0], buff=0.1, stroke_width=2.6, color=GREY)
        i_dish = dish_topdown(radius=0.58, center=(ix, ys[2], 0))
        i_cols = VGroup(*[
            untyped_cell(radius=0.11, stroke_width=2.2).move_to([ix + dx, ys[2] + dy, 0])
            for dx, dy in ((-0.22, 0.14), (0.22, 0.14), (0.0, -0.20))
        ])
        l3 = T("induced pluripotent stem cells", size=26, color=TEXT).move_to([lx, ys[2], 0], aligned_edge=LEFT)
        self.play(GrowArrow(a3), FadeIn(i_dish), FadeIn(i_cols), FadeIn(l3), run_time=0.65)
        self.finish()


# ==============================================================================
# S14: CLOSE (full HopLadder + hook founder growing into mixed colony)
# ==============================================================================
class S14Close(SpokenScene):
    def construct(self):
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.85, y_bottom=-2.65, spacing=1.50,
                        text_w=6.3, hex_h=0.82, level_size=22, title_size=22, note_size=22)
        self.add(lad, scope_tag("schematic"))

        # Right side: hook's single founder grows into a mixed TEAL + GOLD colony
        col_c = np.array([3.95, 0.0, 0])
        dish = dish_topdown(radius=2.02, center=col_c)
        founder = untyped_cell(radius=0.22, stroke_width=3.2).move_to(col_c)
        self.add(dish, founder)

        pts = packed_offsets(12, spacing=0.40, seed=7)

        self.at("grow")
        f0 = lad.fill(0, "One cell grows a visible clone")
        c1 = VGroup(*[untyped_cell(radius=0.17, stroke_width=2.6).move_to(col_c + p) for p in pts[:3]])
        self.play(FadeIn(f0), ReplacementTransform(founder, c1), run_time=0.55)

        self.at("cell")
        f1 = lad.fill(1, "Test growth of isolated cells")
        c2 = VGroup(*[untyped_cell(radius=0.15, stroke_width=2.4).move_to(col_c + p) for p in pts[:6]])
        self.play(FadeIn(f1), ReplacementTransform(c1, c2), run_time=0.55)

        self.at("its")
        f2 = lad.fill(2, "Count mixed clones among grown colonies")
        c3 = VGroup(*[
            (branched_cell(radius=0.16, color=TEAL, angle=i * 0.6) if i % 2 == 0 else rounded_cell(radius=0.14, color=GOLD))
            .move_to(col_c + p)
            for i, p in enumerate(pts[:9])
        ])
        self.play(FadeIn(f2), ReplacementTransform(c2, c3), run_time=0.55)

        self.at("shows")
        f3 = lad.fill(3, "Check controls; read potential, not fate")
        c4 = VGroup(*[
            (branched_cell(radius=0.16, color=TEAL, angle=i * 0.6) if i % 2 == 0 else rounded_cell(radius=0.14, color=GOLD))
            .move_to(col_c + p)
            for i, p in enumerate(pts)
        ])
        self.play(FadeIn(f3), ReplacementTransform(c3, c4), run_time=0.65)
        self.finish()


# ==============================================================================
# S15: END CARD (verbatim endLine, no construct override)
# ==============================================================================
class S15End(EndCard):
    LINE = "Grow one cell alone, and its colony shows what it can make in a dish."
