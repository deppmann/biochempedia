"""
Live-Cell Time-Lapse Imaging (method-live-cell-imaging-ladder)

COLOUR MAP (one colour per concept, used across every scene):
  CREAM      #EDE6D6  living untagged cell outlines, DNA bar, dark-control border
  GRAY_FIX   #7A818D  fixed / dead / frozen cells and rigid photo frame
  GREEN_GFP  #5CE65C  GFP gene segment, GFP tag dots, glowing green protein, emitted green light
  BLUE_EX    #4A8BFF  blue excitation light, flashes, light-sheet plane
  TEAL       #3FB8C0  tracking path, Cell A (distance/time comparison), ladder Deeper/Simpler accent
  AMBER      #FF9F1C  Cell B (distance/time comparison, distinct from GOLD)
  GOLD       #D4A843  active ladder rung, level name, highlight, mature organelle rim
  CORAL      #FF6B5E  phototoxicity / light damage ONLY
  WARM_STAGE #E08E45  warm stage chamber double frame and thermometer
  VIOLET     #B49BFF  background autofluorescence haze (untagged control)
  MAGENTA    #E066C0  immature organelle rim (shifts smoothly to GOLD)
  TEXT       #E8EAF0  primary text, neutral pause icon, equations

ONE WORLD CARRIED:
  A circular microscope view of a dish of schematic living cells, viewed from above
  (and in side view once for the light sheet), linked to clocks, interval rulers, tracks,
  and a computed distance-vs-time plot.

SCENE-BY-SCENE MOTION (what changes and what computes it):
  s00_g7_hook       7 living cells drift smoothly inside the dish; a flash locks them in a rigid GRAY frame and '?' chips pulse beside two cells.
  s01_title         Standard TitleCard.
  s02_g7_flipbook   Frozen photo shrinks left; living dish moves center; clock ticks 0/5/10/15 min snapping 4 frame cards with a cell moving right; playback glides the cell through the exact same positions.
  s03_hs_gfp        Hex hops 0->1; fixing droplet freezes one cell GRAY then clears; DNA bar gains GREEN GFP segment then shrinks as unlit tag dots appear; BLUE arrow lights dots GREEN, filter blocks BLUE, dark camera shows GREEN spots.
  s04_hs_stage      Dish sits in warm chamber while thermometer climbs; two 0-10 min rulers flash BLUE (30 s vs 5 min) as chromosomes pull apart (dimming with flashes) vs a slow cell migrating brightly.
  s05_hs_uses       Three labeled icons animate left to right: dropper pulsing on dish, cell cluster dividing 2->4, cell wrapping around a rod microbe.
  s06_col_track     Hex hops 1->2; tracked cell moves right then divides while a TEAL path traces and branches; computed distance-time line rises in sync, stops at 'divides' dot, and shows rise-over-run triangle.
  s07_col_predict   Computed Cell A (0,0)->(10,30) TEAL and Cell B (0,0)->(5,20) AMBER draw in both dish (with 10 µm bar) and plot; question card appears.
  s08_pause         PredictPause holding dish, both computed tracks, plot, and question with countdown ring.
  s09_col_answer    Plot shifts left; Cell B pulses; guide compares endpoint height (30 vs 20) then slope; three equations build in right half (3 vs 4 µm/min).
  s10_grad_controls Hex hops 2->3; left filmed dish takes BLUE flashes while CORAL meter rises; center dark control stays unlit and reaches 4 cells vs 2; right untagged dish shows black camera then faint VIOLET haze.
  s11_grad_limits   Side view lights only middle layer with BLUE sheet and drops CORAL damage bar; two dividing cells pause ('stop early', '?') then advance ('final fate': divide vs stalled); dish zooms out beside two distinct dishes.
  s12_grad_enabled  Three objects animate left to right: branching lineage tree 1->2->4->8, organelle rim morphing MAGENTA->GOLD, 3D wireframe cell block sliced by sweeping BLUE plane.
  s13_close         Corner badge grows into full HopLadder while GREEN dish advances frame by frame; four rung lines fill on cues.
  s14_end           Standard EndCard with exact endLine.
"""
from bp_parts import *
from bp_ladder import HopLadder

# ── Film Colour Map ───────────────────────────────────────────────────────
CREAM = "#EDE6D6"
GRAY_FIX = "#7A818D"
GREEN_GFP = "#5CE65C"
BLUE_EX = "#4A8BFF"
AMBER = "#FF9F1C"
CORAL = "#FF6B5E"
WARM_STAGE = "#E08E45"
VIOLET = "#B49BFF"
MAGENTA = "#E066C0"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ── Shared Level Badge (TASK.md rules) ────────────────────────────────────
def level_badge(level_index=0):
    """Mini hop ladder inside x -6.3..-3.6, y 1.7..3.5 with level name to its right in GOLD bold 32.
    Returns a VGroup with attributes: .hex, .gold, .name, .rungs_y, .lx, .level_index.
    """
    lx = -6.0
    half = 0.20
    y_bot = 1.92
    spacing = 0.44
    rungs_y = [y_bot + i * spacing for i in range(4)]
    top_y = rungs_y[-1]

    rails = VGroup(*[
        Line([lx + s * half, y_bot - 0.14, 0], [lx + s * half, top_y + 0.22, 0],
             color=TEXT, stroke_width=3.2).set_cap_style(CapStyleType.ROUND)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([lx - half, ry, 0], [lx + half, ry, 0],
             color=TEXT, stroke_width=4.0).set_cap_style(CapStyleType.ROUND)
        for ry in rungs_y
    ])
    gold_rung = Line([lx - half * 0.85, rungs_y[level_index], 0],
                     [lx + half * 0.85, rungs_y[level_index], 0],
                     color=GOLD, stroke_width=5.0).set_cap_style(CapStyleType.ROUND)
    hexm = hex_mascot(0.38)
    hexm.layout_ok = True
    gold_rung.layout_ok = True
    hexm.move_to([lx, rungs_y[level_index] + hexm.height / 2 + 0.03, 0])

    name = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    name.move_to([-5.58, 2.58, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_rung, hexm, name)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_rung
    g.hex = hexm
    g.name = name
    g.rungs_y = rungs_y
    g.lx = lx
    g.level_index = level_index
    g.set_z_index(20)
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung on the mini badge, gold moving, name swapping."""
    old_name = badge.name
    new_name = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_name.move_to([-5.58, 2.58, 0], aligned_edge=LEFT)
    target_y = badge.rungs_y[new_level]
    target_hex = np.array([badge.lx, target_y + badge.hex.height / 2 + 0.03, 0])

    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(target_hex),
        badge.gold.animate.move_to([badge.lx, target_y, 0]),
        swap(old_name, new_name, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(old_name)
    badge.add(new_name)
    badge.name = new_name
    badge.level_index = new_level
    scene.play(badge.animate.scale(1.18), rate_func=there_and_back, run_time=0.22)


# ── Shared Cell & Dish Helpers ────────────────────────────────────────────
def make_cell(radius=0.38, color=CREAM, fill_opacity=0.14, stroke_width=3.0, seed=0, granules=True):
    """A rounded living cell (schematic) with subtle internal granules."""
    rng = np.random.default_rng(seed)
    pts = []
    n = 16
    for i in range(n):
        ang = i * TAU / n
        wob = 1.0 + 0.08 * np.sin(2 * ang + rng.uniform(0, TAU)) + 0.05 * np.cos(3 * ang + seed)
        pts.append([radius * wob * np.cos(ang), radius * wob * np.sin(ang), 0.0])
    body = Polygon(*pts, color=color, stroke_width=stroke_width, fill_color=color, fill_opacity=fill_opacity)
    body.round_corners(radius=radius * 0.35)
    g = VGroup(body)
    if granules:
        n_g = 3
        for k in range(n_g):
            ga = rng.uniform(0, TAU)
            gr = rng.uniform(0.18, 0.55) * radius
            dot = Dot([gr * np.cos(ga), gr * np.sin(ga), 0.0],
                      radius=radius * 0.11, color=color).set_opacity(0.45)
            dot.layout_ok = True
            g.add(dot)
    g.body = body
    return g


def make_dish(center=(0, 0, 0), radius=2.3, color=CREAM, n_cells=7, seed=7, cell_color=CREAM,
              cell_radius=0.36, fill_color="#161B26", fill_opacity=0.92, stroke_width=4.0):
    """Circular microscope view of a dish containing schematic living cells."""
    c = np.array(center, dtype=float)
    rim = Circle(radius=radius, color=color, stroke_width=stroke_width,
                 fill_color=fill_color, fill_opacity=fill_opacity).move_to(c)
    inner_ring = Circle(radius=radius * 0.94, color=color, stroke_width=1.5,
                        stroke_opacity=0.25, fill_opacity=0).move_to(c)
    rng = np.random.default_rng(seed)
    cells = VGroup()
    placed = []
    attempts = 0
    while len(placed) < n_cells and attempts < 200:
        attempts += 1
        ang = rng.uniform(0, TAU)
        dist = np.sqrt(rng.uniform(0.05, 0.62)) * radius
        pos = np.array([dist * np.cos(ang), dist * np.sin(ang), 0.0])
        if all(np.linalg.norm(pos - p) > cell_radius * 2.15 for p in placed):
            placed.append(pos)
            cell = make_cell(radius=cell_radius, color=cell_color, seed=seed + len(placed) * 13)
            cell.move_to(c + pos)
            cells.add(cell)
    dish = VGroup(rim, inner_ring, cells)
    dish.rim = rim
    dish.cells = cells
    dish.center_pt = c
    dish.radius = radius
    return dish


def attach_cell_drift(cells, frozen_tracker=None, amp=0.10, seed=11):
    """Gentle computed sinusoidal drift for living cells inside a dish."""
    rng = np.random.default_rng(seed)
    bases = [cell.get_center().copy() for cell in cells]
    freqs = [(rng.uniform(0.55, 1.05), rng.uniform(0.50, 0.95)) for _ in cells]
    phases = [(rng.uniform(0, TAU), rng.uniform(0, TAU)) for _ in cells]
    state = {"t": 0.0}

    def drift(mob, dt):
        if frozen_tracker is not None and frozen_tracker.get_value() > 0.5:
            return
        state["t"] += dt
        t = state["t"]
        for i, cell in enumerate(mob):
            fx, fy = freqs[i]
            px, py = phases[i]
            cell.move_to(bases[i] + np.array([
                amp * np.sin(fx * t + px),
                amp * np.cos(fy * t + py),
                0.0,
            ]))

    cells.add_updater(drift)
    return drift


def dim_dish_anims(dish, stroke_op=0.45, cell_fill_op=0.06):
    """Dim a dish without filling its dark interior circle with opaque grey."""
    anims = [dish.rim.animate.set_stroke(opacity=stroke_op)]
    if len(dish) > 1 and isinstance(dish[1], Circle):
        anims.append(dish[1].animate.set_stroke(opacity=stroke_op * 0.4))
    for c in dish.cells:
        anims.append(c.body.animate.set_stroke(opacity=stroke_op).set_fill(opacity=cell_fill_op))
        for sub in c[1:]:
            anims.append(sub.animate.set_opacity(stroke_op * 0.7))
    return anims


# ── S00: Hook (no level badge per TASK.md) ────────────────────────────────
class S00G7Hook(SpokenScene):
    def construct(self):
        dish = make_dish(center=(0, 0.12, 0), radius=2.55, n_cells=7, seed=7,
                         cell_color=CREAM, cell_radius=0.38)
        frozen = ValueTracker(0.0)
        attach_cell_drift(dish.cells, frozen_tracker=frozen, amp=0.14, seed=21)

        tag = scope_tag("schematic")
        self.add(dish, tag)

        # Let cells drift visibly before the camera freeze
        self.at("photo freezes")
        flash = Circle(radius=2.55, color=WHITE, fill_color=WHITE, fill_opacity=0.85, stroke_width=0).move_to([0, 0.12, 0])
        photo_frame = RoundedRectangle(corner_radius=0.06, width=5.55, height=5.55,
                                       color=GRAY_FIX, stroke_width=10, fill_opacity=0).move_to([0, 0.12, 0])
        frozen.set_value(1.0)
        self.play(FadeIn(flash, run_time=0.10), Create(photo_frame, run_time=0.25))
        self.play(
            FadeOut(flash, run_time=0.35),
            dish.rim.animate.set_stroke(color=GRAY_FIX),
            *[c.body.animate.set_stroke(color=GRAY_FIX).set_fill(color=GRAY_FIX, opacity=0.18) for c in dish.cells],
            run_time=0.45,
        )

        # Small '?' chips pop beside two cells on 'hiding what moves or divides'
        self.at("hiding what moves")
        c1, c2 = dish.cells[0], dish.cells[3]
        q1 = boxed_label("?", color=GOLD, size=30, box=(0.56, 0.56), pad=0.08, fill_opacity=0.10)
        q2 = boxed_label("?", color=GOLD, size=30, box=(0.56, 0.56), pad=0.08, fill_opacity=0.10)
        q1.box.set_fill(color=BG, opacity=0.92)
        q2.box.set_fill(color=BG, opacity=0.92)
        q1.next_to(c1, RIGHT, buff=0.28)
        q2.next_to(c2, LEFT, buff=0.30).shift(DOWN * 0.25)
        self.play(FadeIn(q1, scale=0.7), FadeIn(q2, scale=0.7), run_time=0.4)

        # Gentle pulse through the question
        q_t = {"t": 0.0}
        def q_pulse(mob, dt):
            q_t["t"] += dt
            w = 2.6 + 2.0 * np.sin(5.0 * q_t["t"])
            q1.box.set_stroke(width=w)
            q2.box.set_stroke(width=w)
        q_driver = Mobject()
        q_driver.add_updater(q_pulse)
        self.add(q_driver)

        self.at("watch living cells")
        hook_q = fit_text("How can scientists watch living cells change?", max_w=9.8, size=30, color=GOLD)
        hook_q.move_to([0, -3.28, 0])
        self.play(FadeIn(hook_q, shift=UP * 0.12), run_time=0.5)
        self.finish()


# ── S01: Title Card ───────────────────────────────────────────────────────
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Live-Cell Time-Lapse Imaging"


# ── S02: Grade 7 — Flipbook ───────────────────────────────────────────────
class S02G7Flipbook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        # Start with the frozen GRAY snapshot from S00
        frozen_dish = make_dish(center=(0, -0.1, 0), radius=2.3, n_cells=7, seed=7,
                                cell_color=GRAY_FIX, cell_radius=0.33, color=GRAY_FIX)
        photo_frame = RoundedRectangle(corner_radius=0.06, width=4.9, height=4.9,
                                       color=GRAY_FIX, stroke_width=8, fill_opacity=0).move_to([0, -0.1, 0])
        frozen_grp = VGroup(frozen_dish, photo_frame)
        frozen_lbl = T("1 photo", size=24, color=GRAY_FIX).next_to(photo_frame, DOWN, buff=0.14)

        # Living dish + schematic lens
        living_center = np.array([-2.3, -0.55, 0.0])
        living_dish = make_dish(center=living_center, radius=1.95, n_cells=6, seed=13,
                                cell_color=CREAM, cell_radius=0.28)
        # Hero cell whose exact position is computed from time t in [0, 15] min
        def hero_pos(t_min):
            frac = np.clip(t_min / 15.0, 0.0, 1.0)
            return living_center + np.array([-1.05 + 2.1 * frac, 0.18 * np.sin(frac * PI), 0.0])

        t_min = ValueTracker(0.0)
        hero = make_cell(radius=0.30, color=GOLD, fill_opacity=0.22, stroke_width=3.5, seed=99)
        hero.move_to(hero_pos(0.0))
        # Clear any background cell near hero path
        for c in list(living_dish.cells):
            if abs(c.get_center()[1] - living_center[1]) < 0.72:
                living_dish.cells.remove(c)
        living_dish.cells.add(hero)

        # Schematic microscope lens above dish
        lens = VGroup(
            Polygon([-0.55, 0.55, 0], [0.55, 0.55, 0], [0.28, 0.0, 0], [-0.28, 0.0, 0],
                    color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.12),
            Line([-0.28, 0.0, 0], [0.28, 0.0, 0], color=BLUE_EX, stroke_width=4.0),
        ).move_to(living_center + UP * 2.25)

        tag = scope_tag("schematic")
        self.add(badge, frozen_grp, tag)

        # Slide frozen snapshot left & shrink; living dish moves center-left
        self.play(
            frozen_grp.animate.scale(0.32).move_to([-5.0, -1.65, 0]),
            FadeIn(living_dish, shift=RIGHT * 0.3),
            FadeIn(lens, shift=DOWN * 0.2),
            run_time=0.9,
        )
        frozen_lbl.next_to(frozen_grp, DOWN, buff=0.12)
        self.play(FadeIn(frozen_lbl), run_time=0.3)

        # Flipbook frame cards in a clean 2x2 grid beside dish (no overlap, labels always >= 22 pt)
        self.at("flipbook for living cells")
        times = [0, 5, 10, 15]
        cards = VGroup()
        card_pos = [
            np.array([2.05, 0.68, 0.0]),
            np.array([4.45, 0.68, 0.0]),
            np.array([2.05, -1.02, 0.0]),
            np.array([4.45, -1.02, 0.0]),
        ]
        for i, tm in enumerate(times):
            card_bg = RoundedRectangle(corner_radius=0.10, width=2.05, height=1.38,
                                       color=CREAM, stroke_width=2.6, fill_color="#161B26", fill_opacity=0.95)
            card_bg.move_to(card_pos[i])
            lbl = M(f"{tm} min", size=22, color=TEXT).move_to(card_bg.get_top() + DOWN * 0.24)
            # Mini cell inside card matching exact fractional position
            mini_x = (card_bg.get_center()[0] - 0.68) + 1.36 * (tm / 15.0)
            mini_y = card_bg.get_center()[1] - 0.18 + 0.12 * np.sin((tm / 15.0) * PI)
            mini_dot = Dot([mini_x, mini_y, 0.0], radius=0.16, color=GOLD, stroke_color=TEXT, stroke_width=1.5)
            mini_dot.layout_ok = True
            track_line = Line([card_bg.get_left()[0] + 0.24, card_bg.get_center()[1] - 0.18, 0.0],
                              [card_bg.get_right()[0] - 0.24, card_bg.get_center()[1] - 0.18, 0.0],
                              color=GREY, stroke_width=1.5, stroke_opacity=0.35)
            cards.add(VGroup(card_bg, track_line, lbl, mini_dot))

        # Clock readout synchronized to t_min
        clock = counter("{:2.0f} min", t_min, at=[3.25, 2.52, 0], size=34, color=GOLD)
        clock_lbl = T("interval: 5 min", size=24, color=TEXT).move_to([3.25, 2.02, 0])
        self.play(FadeIn(clock), FadeIn(clock_lbl), run_time=0.45)

        # Gentle drift of non-hero cells so the living dish feels alive before snapshots
        other_cells = VGroup(*[c for c in living_dish.cells if c is not hero])
        attach_cell_drift(other_cells, amp=0.07, seed=17)

        # Snap frame cards on each tick
        self.at("camera snaps")
        hero.add_updater(lambda m: m.move_to(hero_pos(t_min.get_value())))
        for i, tm in enumerate(times):
            if i == 0:
                self.play(FadeIn(cards[i], scale=0.85), run_time=0.55)
            else:
                self.play(t_min.animate.set_value(tm), run_time=0.75, rate_func=smooth)
                snap_flash = lens[1].copy().set_stroke(color=WHITE, width=10)
                self.play(FadeIn(snap_flash, run_time=0.08), FadeIn(cards[i], scale=0.85, run_time=0.35))
                self.play(FadeOut(snap_flash, run_time=0.18))

        # Play those frames smoothly into continuous movie playback (highlight each card in sequence)
        self.at("turns slow cell motion")
        play_lbl = T("playback movie", size=28, color=TEAL, weight=BOLD).move_to([3.25, -2.18, 0])
        self.play(FadeIn(play_lbl), t_min.animate.set_value(0.0), run_time=0.45)
        for i in range(4):
            target_t = i * 5.0
            self.play(
                t_min.animate.set_value(target_t),
                cards[i][0].animate.set_stroke(color=GOLD, width=5.0),
                *[cards[j][0].animate.set_stroke(color=CREAM, width=2.6) for j in range(4) if j != i],
                run_time=0.65,
                rate_func=linear,
            )
        # Keep gentle smooth playback through narration end
        rem = self.narration_s - self.elapsed() - 0.1
        if rem > 0.6:
            self.play(t_min.animate.set_value(0.0), run_time=0.35)
            self.play(t_min.animate.set_value(15.0), run_time=rem - 0.35, rate_func=linear)
        self.finish()


# ── S03: High School — GFP Tag & Filter ───────────────────────────────────
class S03HsGfp(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # Start on Grade 7 so hop is visible
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Beat 1: Hex hops 0 -> 1 on "fixing and staining"
        self.at("fixing and staining", lead=0.1)
        # Droplet + cell that freezes GRAY on left
        fix_cell = make_cell(radius=0.68, color=CREAM, seed=31).move_to([-3.3, -0.55, 0])
        droplet = Polygon([0, 0.36, 0], [0.22, -0.05, 0], [0, -0.26, 0], [-0.22, -0.05, 0],
                          color=GRAY_FIX, fill_color=GRAY_FIX, fill_opacity=0.85, stroke_width=2)
        droplet.round_corners(radius=0.10).move_to([-3.3, 0.95, 0])
        fix_lbl = T("fixed and stained", size=26, color=GRAY_FIX).next_to(fix_cell, DOWN, buff=0.25)
        self.add(fix_cell)
        hop_badge(self, badge, 1, run_time=0.6)

        self.play(droplet.animate.move_to([-3.3, 0.15, 0]), run_time=0.55)
        self.play(
            FadeOut(droplet, run_time=0.25),
            fix_cell.body.animate.set_stroke(color=GRAY_FIX, width=5).set_fill(color=GRAY_FIX, opacity=0.35),
            FadeIn(fix_lbl, run_time=0.35),
        )
        self.at("locking them")
        lock_lbl = T("frozen", size=24, color=GRAY_FIX).next_to(fix_lbl, DOWN, buff=0.10)
        self.play(FadeIn(lock_lbl), run_time=0.3)

        # Fade out fixed droplet & cell completely before DNA beat
        self.at("scientists write", lead=0.45)
        self.play(FadeOut(VGroup(fix_cell, fix_lbl, lock_lbl)), run_time=0.45)

        # Beat 2: Living cell at center with simple DNA bar gaining GREEN GFP segment
        cell = make_cell(radius=1.85, color=CREAM, fill_opacity=0.10, stroke_width=3.5, seed=42, granules=False)
        cell.move_to([-1.1, -0.55, 0])
        dna_bar = RoundedRectangle(corner_radius=0.06, width=2.45, height=0.46,
                                   color=CREAM, stroke_width=3.0, fill_color=CREAM, fill_opacity=0.18)
        dna_bar.move_to(cell.get_center())
        dna_lbl = T("one gene", size=24, color=CREAM).next_to(dna_bar, UP, buff=0.22)
        self.play(FadeIn(cell, scale=0.9), FadeIn(dna_bar), FadeIn(dna_lbl), run_time=0.65)

        self.at("green fluorescent protein")
        gfp_seg = RoundedRectangle(corner_radius=0.05, width=0.98, height=0.42,
                                   color=GREEN_GFP, stroke_width=3.0, fill_color=GREEN_GFP, fill_opacity=0.65)
        gfp_seg.move_to(dna_bar.get_center() + RIGHT * 0.25)
        gfp_txt = T("GFP", size=24, color=BG, weight=BOLD).move_to(gfp_seg)
        gfp_seg.layout_ok = True
        gfp_txt.layout_ok = True
        self.play(FadeIn(gfp_seg, scale=0.4), FadeIn(gfp_txt), run_time=0.6)
        # Slide the GFP segment gently into position and pulse its stroke while narrator finishes sentence
        self.play(gfp_seg.animate.set_stroke(color=WHITE, width=4.0), rate_func=there_and_back, run_time=0.9)
        self.play(cell.animate.scale(1.03), rate_func=there_and_back, run_time=1.0)
        self.play(gfp_seg.animate.set_stroke(color=GREEN_GFP, width=3.5), run_time=0.4)

        # Beat 3: Cell builds tagged protein -> DNA shrinks away, unlit tag dots drift inside
        self.at("builds the tagged protein")
        tag_offsets = [(-0.75, 0.55), (0.65, 0.60), (0.05, -0.05), (-0.65, -0.65), (0.70, -0.55)]
        tag_dots = VGroup(*[
            Dot(cell.get_center() + np.array([dx, dy, 0.0]), radius=0.14,
                color=GREEN_GFP, fill_opacity=0.18, stroke_color=GREEN_GFP, stroke_width=2.5)
            for dx, dy in tag_offsets
        ])
        for d in tag_dots:
            d.layout_ok = True
        attach_cell_drift(tag_dots, amp=0.12, seed=55)
        tag_lbl = T("GFP tag", size=26, color=GREEN_GFP).next_to(cell, DOWN, buff=0.22)
        self.play(
            FadeOut(VGroup(dna_bar, dna_lbl, gfp_seg, gfp_txt), scale=0.3),
            FadeIn(tag_dots, scale=0.7),
            FadeIn(tag_lbl),
            run_time=0.8,
        )

        # Beat 4: Blue light makes it glow green
        self.at("blue light makes")
        blue_in = Arrow([-4.6, -0.55, 0], [-2.95, -0.55, 0], buff=0, color=BLUE_EX, stroke_width=7, max_tip_length_to_length_ratio=0.22)
        blue_lbl = T("blue light", size=26, color=BLUE_EX).next_to(blue_in, UP, buff=0.15)
        green_outs = VGroup(*[
            Arrow([0.85, -0.55 + dy, 0], [2.15, -0.55 + dy * 0.7, 0], buff=0, color=GREEN_GFP, stroke_width=5, max_tip_length_to_length_ratio=0.25)
            for dy in (-0.45, 0.0, 0.45)
        ])
        self.play(GrowArrow(blue_in), FadeIn(blue_lbl), run_time=0.45)
        self.play(
            *[d.animate.set_fill(color=GREEN_GFP, opacity=1.0).set_stroke(color=WHITE, width=2.0) for d in tag_dots],
            *[GrowArrow(a) for a in green_outs],
            run_time=0.65,
        )

        # Beat 5: Filter blocks blue, passes only green to dark camera view
        self.at("a filter blocks")
        filter_bar = RoundedRectangle(corner_radius=0.04, width=0.22, height=3.2,
                                      color=GOLD, stroke_width=2.5, fill_color=GOLD, fill_opacity=0.65)
        filter_bar.move_to([2.35, -0.55, 0])
        filter_lbl = T("filter", size=26, color=GOLD).next_to(filter_bar, UP, buff=0.16)

        blue_reflected = VGroup(*[
            Arrow([0.90, -0.55 + dy, 0], [2.18, -0.55 + dy, 0], buff=0, color=BLUE_EX, stroke_width=4, max_tip_length_to_length_ratio=0.24)
            for dy in (-0.85, 0.85)
        ])
        green_pass = VGroup(*[
            Arrow([2.52, -0.55 + dy, 0], [3.55, -0.55 + dy, 0], buff=0, color=GREEN_GFP, stroke_width=5, max_tip_length_to_length_ratio=0.28)
            for dy in (-0.32, 0.32)
        ])
        cam_box = RoundedRectangle(corner_radius=0.14, width=2.45, height=2.55,
                                   color=TEXT, stroke_width=3.0, fill_color="#050608", fill_opacity=1.0)
        cam_box.move_to([4.90, -0.55, 0])
        cam_lbl = T("camera view", size=24, color=TEXT).next_to(cam_box, UP, buff=0.16)
        cam_spots = VGroup(*[
            Dot(cam_box.get_center() + np.array([dx * 0.65, dy * 0.65, 0.0]), radius=0.13,
                color=GREEN_GFP, fill_opacity=1.0)
            for dx, dy in tag_offsets
        ])
        for s in cam_spots:
            s.layout_ok = True

        self.play(FadeIn(filter_bar), FadeIn(filter_lbl), FadeIn(cam_box), FadeIn(cam_lbl), run_time=0.55)
        self.play(*[GrowArrow(a) for a in blue_reflected], run_time=0.45)
        self.play(*[GrowArrow(a) for a in green_pass], FadeIn(cam_spots, scale=0.6), run_time=0.65)
        # Keep the spots alive gently as the scene concludes
        attach_cell_drift(cam_spots, amp=0.05, seed=55)
        self.finish()


# ── S04: High School — Warm Stage & Interval Rulers ───────────────────────
class S04HsStage(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Warm stage chamber box with thin double warm-orange frame
        stage_center = np.array([-3.75, -0.65, 0.0])
        dish = make_dish(center=stage_center, radius=1.55, n_cells=5, seed=17,
                         cell_color=GREEN_GFP, cell_radius=0.25, color=CREAM)
        attach_cell_drift(dish.cells, amp=0.08, seed=19)

        outer_box = RoundedRectangle(corner_radius=0.18, width=3.95, height=3.65,
                                     color=WARM_STAGE, stroke_width=3.0, fill_opacity=0).move_to(stage_center)
        inner_box = RoundedRectangle(corner_radius=0.14, width=3.72, height=3.42,
                                     color=WARM_STAGE, stroke_width=1.8, fill_opacity=0).move_to(stage_center)
        stage_lbl = T("warm chamber", size=26, color=WARM_STAGE).next_to(outer_box, UP, buff=0.14)

        # Thermometer climbing to a steady mark
        temp_frac = ValueTracker(0.15)
        therm_x = stage_center[0] + 2.28
        therm_tube = RoundedRectangle(corner_radius=0.08, width=0.22, height=2.2,
                                      color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=1.0)
        therm_tube.move_to([therm_x, stage_center[1] + 0.1, 0])
        therm_bulb = Circle(radius=0.18, color=WARM_STAGE, fill_color=WARM_STAGE, fill_opacity=1.0, stroke_width=2)
        therm_bulb.move_to([therm_x, stage_center[1] - 1.02, 0])
        therm_fill = always_redraw(lambda: Rectangle(
            width=0.12, height=max(0.08, 1.85 * temp_frac.get_value()),
            color=WARM_STAGE, fill_color=WARM_STAGE, fill_opacity=0.95, stroke_width=0,
        ).move_to([therm_x, stage_center[1] - 0.85 + 0.925 * temp_frac.get_value(), 0]))
        therm_mark = Line([therm_x - 0.2, stage_center[1] + 0.65, 0],
                          [therm_x + 0.2, stage_center[1] + 0.65, 0], color=GOLD, stroke_width=3.0)

        self.play(FadeIn(dish), FadeIn(outer_box), FadeIn(inner_box), FadeIn(stage_lbl),
                  FadeIn(therm_tube), FadeIn(therm_bulb), FadeIn(therm_mark), run_time=0.65)
        self.add(therm_fill)
        self.play(temp_frac.animate.set_value(0.81), run_time=1.8, rate_func=smooth)

        # Two schematic interval rulers at right: 0 to 10 min
        self.at("the interval fits")
        rx0, rx1 = -0.35, 5.75
        y_top, y_bot = 0.85, -1.65

        top_line = Line([rx0, y_top, 0], [rx1, y_top, 0], color=TEXT, stroke_width=3.5)
        bot_line = Line([rx0, y_bot, 0], [rx1, y_bot, 0], color=TEXT, stroke_width=3.5)
        top_ticks = VGroup(*[
            Line([rx0 + (rx1 - rx0) * (k / 20), y_top - 0.14, 0],
                 [rx0 + (rx1 - rx0) * (k / 20), y_top + 0.14, 0], color=BLUE_EX, stroke_width=2.5)
            for k in range(21)
        ])
        bot_ticks = VGroup(*[
            Line([rx0 + (rx1 - rx0) * (k / 2), y_bot - 0.20, 0],
                 [rx0 + (rx1 - rx0) * (k / 2), y_bot + 0.20, 0], color=BLUE_EX, stroke_width=3.5)
            for k in range(3)
        ])
        t0_lbl = M("0", size=22, color=GREY).next_to([rx0, y_bot - 0.34, 0], DOWN, buff=0.10)
        t10_lbl = M("10 min", size=22, color=GREY).next_to([rx1, y_bot - 0.34, 0], DOWN, buff=0.10)

        top_lbl = T("30 s  moving chromosomes", size=26, color=GREEN_GFP).move_to([(rx0 + rx1) / 2, y_top + 1.05, 0])
        bot_lbl = T("5 min  slower change", size=26, color=TEAL).move_to([(rx0 + rx1) / 2, y_bot + 1.05, 0])

        # Trackers for timeline cursor (0..10 min) and explicit excitation flashes
        t_fast = ValueTracker(0.0)
        t_slow = ValueTracker(0.0)
        fast_active = ValueTracker(0.0)   # 1 while fast sweep runs, 0 before/after
        slow_flash = ValueTracker(0.0)    # explicit 0..1 pulse for the 3 slow ticks
        chromo_dim = ValueTracker(1.0)    # photobleaching dimming on top ruler

        def fast_flash_val():
            if fast_active.get_value() < 0.5:
                return 0.0
            t = t_fast.get_value()
            dist = abs((t * 2.0) - round(t * 2.0))
            if dist < 0.18:
                return 1.0 - (dist / 0.18) * 0.25
            return 0.0

        def fast_x():
            return rx0 + (rx1 - rx0) * (t_fast.get_value() / 10.0)

        def slow_x():
            return rx0 + (rx1 - rx0) * (t_slow.get_value() / 10.0)

        fast_cursor = always_redraw(lambda: Line(
            [fast_x(), y_top - 0.22, 0],
            [fast_x(), y_top + 0.18, 0],
            color=GOLD, stroke_width=2.5, stroke_opacity=0.85,
        ))
        slow_cursor = always_redraw(lambda: Line(
            [slow_x(), y_bot - 0.22, 0],
            [slow_x(), y_bot + 0.18, 0],
            color=GOLD, stroke_width=2.5, stroke_opacity=0.85,
        ))

        def _make_fast_beam():
            f = fast_flash_val()
            x = fast_x()
            sep = 0.12 + 0.28 * (t_fast.get_value() / 10.0)
            beam = Rectangle(
                width=2.0 * sep + 0.30, height=0.82,
                color=BLUE_EX, stroke_width=1.8, stroke_opacity=0.85 * f,
                fill_color=BLUE_EX, fill_opacity=0.38 * f,
            ).move_to([x, y_top + 0.44, 0])
            pulse = Line(
                [x, y_top - 0.20, 0], [x, y_top + 0.20, 0],
                color=BLUE_EX, stroke_width=7.0, stroke_opacity=0.95 * f,
            )
            g = VGroup(beam, pulse)
            g.layout_ok = True
            return g

        def _make_slow_beam():
            f = slow_flash.get_value()
            x = slow_x()
            beam = Rectangle(
                width=0.56, height=0.88,
                color=BLUE_EX, stroke_width=2.0, stroke_opacity=0.85 * f,
                fill_color=BLUE_EX, fill_opacity=0.40 * f,
            ).move_to([x, y_bot + 0.46, 0])
            pulse = Line(
                [x, y_bot - 0.24, 0], [x, y_bot + 0.24, 0],
                color=BLUE_EX, stroke_width=8.0, stroke_opacity=0.95 * f,
            )
            g = VGroup(beam, pulse)
            g.layout_ok = True
            return g

        fast_beam = always_redraw(_make_fast_beam)
        slow_beam = always_redraw(_make_slow_beam)
        fast_beam.layout_ok = True
        slow_beam.layout_ok = True

        # Chromosomes pulling apart (top ruler): dim outline between ticks, bright ONLY during BLUE flash
        def _make_chromo():
            f = fast_flash_val()
            dim = chromo_dim.get_value()
            cx = fast_x()
            sep = 0.12 + 0.28 * (t_fast.get_value() / 10.0)
            fill_op = (0.07 + 0.90 * f) * dim
            stroke_op = (0.48 + 0.52 * f) * max(0.35, dim)
            left_bar = RoundedRectangle(
                corner_radius=0.05, width=0.14, height=0.46,
                color=GREEN_GFP, fill_color=GREEN_GFP,
                fill_opacity=fill_op, stroke_opacity=stroke_op, stroke_width=2.2,
            ).move_to([cx - sep, y_top + 0.56, 0])
            right_bar = RoundedRectangle(
                corner_radius=0.05, width=0.14, height=0.46,
                color=GREEN_GFP, fill_color=GREEN_GFP,
                fill_opacity=fill_op, stroke_opacity=stroke_op, stroke_width=2.2,
            ).move_to([cx + sep, y_top + 0.56, 0])
            g = VGroup(left_bar, right_bar)
            g.layout_ok = True
            return g

        # Slow cell (bottom ruler): dim outline between ticks, bright ONLY during BLUE flash
        def _make_slow_cell():
            f = slow_flash.get_value()
            return Dot(
                [slow_x(), y_bot + 0.56, 0],
                radius=0.22, color=GREEN_GFP,
                fill_opacity=0.07 + 0.92 * f,
                stroke_color=GREEN_GFP, stroke_opacity=0.52 + 0.48 * f, stroke_width=2.6,
            )

        chromo = always_redraw(_make_chromo)
        slow_cell = always_redraw(_make_slow_cell)

        self.play(
            Create(top_line), Create(top_ticks), FadeIn(top_lbl),
            Create(bot_line), Create(bot_ticks), FadeIn(bot_lbl),
            FadeIn(t0_lbl), FadeIn(t10_lbl),
            run_time=0.8,
        )
        self.add(fast_beam, slow_beam, fast_cursor, slow_cursor, chromo, slow_cell)

        # Animate fast ruler on 'fast events' — brief blue flashes at every 30 s tick
        self.at("fast events")
        fast_active.set_value(1.0)
        self.play(t_fast.animate.set_value(10.0), run_time=4.6, rate_func=linear)
        fast_active.set_value(0.0)

        # Animate slower ruler on 'slower ones' — 3 ticks, 3 brief blue flashes (0, 5, 10 min)
        self.at("slower ones")
        self.play(slow_flash.animate.set_value(1.0), run_time=0.14)
        self.play(slow_flash.animate.set_value(0.0), run_time=0.16)
        self.play(t_slow.animate.set_value(5.0), run_time=0.65, rate_func=linear)
        self.play(slow_flash.animate.set_value(1.0), run_time=0.14)
        self.play(slow_flash.animate.set_value(0.0), run_time=0.16)
        self.play(t_slow.animate.set_value(10.0), run_time=0.65, rate_func=linear)
        self.play(slow_flash.animate.set_value(1.0), run_time=0.14)
        self.play(slow_flash.animate.set_value(0.0), run_time=0.16)

        # Fade/dim the top ruler's GREEN chromosomes on 'harm cells and fade' while bottom stays bright
        self.at("harm cells")
        dim_lbl = T("fades faster", size=24, color=CORAL).next_to(top_line, DOWN, buff=0.22)
        fast_active.set_value(1.0)
        self.play(
            chromo_dim.animate.set_value(0.28),
            FadeIn(dim_lbl),
            slow_flash.animate.set_value(1.0),
            run_time=0.45,
        )
        self.play(slow_flash.animate.set_value(0.0), run_time=0.35)
        fast_active.set_value(0.0)
        self.finish()


# ── S05: High School — Common Uses (3 quick icons) ────────────────────────
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # 1) Cancer biologist: petri dish + dropper pulsing onto GREEN cells
        self.at("cancer biologists", lead=0.1)
        c_pos = np.array([-4.0, -0.35, 0.0])
        c_dish = make_dish(center=c_pos, radius=1.22, n_cells=5, seed=3,
                           cell_color=GREEN_GFP, cell_radius=0.22, color=CREAM)
        dropper = Polygon([-0.14, 0.55, 0], [0.14, 0.55, 0], [0.06, 0.0, 0], [-0.06, 0.0, 0],
                          color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.25)
        dropper.move_to(c_pos + UP * 1.48)
        drop_dot = Dot(c_pos + UP * 0.92, radius=0.10, color=BLUE_EX)
        drop_dot.layout_ok = True
        c_lbl = T("cancer biologist", size=26, color=TEXT).move_to(c_pos + DOWN * 1.72)
        self.play(FadeIn(c_dish, scale=0.85), FadeIn(dropper), FadeIn(c_lbl), run_time=0.45)
        self.play(FadeIn(drop_dot), drop_dot.animate.move_to(c_pos + UP * 0.15), run_time=0.55)
        self.play(FadeOut(drop_dot), *[cell.body.animate.set_fill(opacity=0.45) for cell in c_dish.cells], run_time=0.35)
        attach_cell_drift(c_dish.cells, amp=0.06, seed=3)

        # 2) Developmental biologist: cluster of cells dividing 2 -> 4
        self.at("developmental biologists", lead=0.1)
        d_pos = np.array([0.0, -0.35, 0.0])
        d_bg = Circle(radius=1.22, color=CREAM, stroke_width=3.0, fill_color="#161B26", fill_opacity=0.92).move_to(d_pos)
        sep = ValueTracker(0.0)
        d_cells = always_redraw(lambda: VGroup(
            make_cell(radius=0.32, color=TEAL, seed=11, granules=False).move_to(d_pos + np.array([-0.36, -0.32 * sep.get_value(), 0])),
            make_cell(radius=0.32, color=TEAL, seed=12, granules=False).move_to(d_pos + np.array([0.36, -0.32 * sep.get_value(), 0])),
            make_cell(radius=0.32, color=TEAL, seed=13, granules=False).move_to(d_pos + np.array([-0.36, 0.34 * sep.get_value(), 0])).set_opacity(min(1.0, sep.get_value() * 1.5)),
            make_cell(radius=0.32, color=TEAL, seed=14, granules=False).move_to(d_pos + np.array([0.36, 0.34 * sep.get_value(), 0])).set_opacity(min(1.0, sep.get_value() * 1.5)),
        ))
        d_lbl = T("developmental biologist", size=26, color=TEXT).move_to(d_pos + DOWN * 1.72)
        self.play(FadeIn(d_bg, scale=0.85), FadeIn(d_lbl), run_time=0.4)
        self.add(d_cells)
        self.play(sep.animate.set_value(1.0), run_time=1.35, rate_func=smooth)

        # 3) Immunologist: rounded cell outline wrapping around and enclosing a tiny rod microbe
        self.at("immunologists", lead=0.1)
        i_pos = np.array([4.0, -0.35, 0.0])
        i_bg = Circle(radius=1.22, color=CREAM, stroke_width=3.0, fill_color="#161B26", fill_opacity=0.92).move_to(i_pos)
        microbe = RoundedRectangle(corner_radius=0.10, width=0.52, height=0.20,
                                   color=AMBER, fill_color=AMBER, fill_opacity=0.9, stroke_width=2.0).move_to(i_pos + RIGHT * 0.42)
        engulf = ValueTracker(0.0)
        mac = always_redraw(lambda: Arc(
            radius=0.56,
            start_angle=0.55 * (1.0 - engulf.get_value()),
            angle=TAU - 1.10 * (1.0 - engulf.get_value()),
            arc_center=i_pos + LEFT * (0.28 * (1.0 - engulf.get_value())),
            color=GREEN_GFP, stroke_width=5.0,
        ))
        i_lbl = T("immunologist", size=26, color=TEXT).move_to(i_pos + DOWN * 1.72)
        self.play(FadeIn(i_bg, scale=0.85), FadeIn(microbe), FadeIn(i_lbl), run_time=0.4)
        self.add(mac)
        self.play(
            engulf.animate.set_value(1.0),
            microbe.animate.move_to(i_pos),
            run_time=1.25,
            rate_func=smooth,
        )
        self.finish()


# ── S06: College — Tracking & Speed = Distance / Time ─────────────────────
class S06ColTrack(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Start on High school
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Dish on left
        dish_c = np.array([-3.45, -0.65, 0.0])
        dish = make_dish(center=dish_c, radius=1.95, n_cells=5, seed=29,
                         cell_color=GREEN_GFP, cell_radius=0.24, color=CREAM)
        # Clear middle lane for tracked cell; gently drift remaining cell
        for c in list(dish.cells):
            if abs(c.get_center()[1] - dish_c[1]) < 0.65:
                dish.cells.remove(c)
        attach_cell_drift(dish.cells, amp=0.08, seed=29)
        self.add(dish)

        # Hop 1 -> 2 on "how do you"
        self.at("how do you", lead=0.1)
        hop_badge(self, badge, 2, run_time=0.6)

        # Tracked cell and TEAL path
        self.at("linking one cell")
        track_t = ValueTracker(0.0)
        start_pt = dish_c + LEFT * 1.15
        div_pt = dish_c + RIGHT * 0.45

        def tracked_xy(t):
            return start_pt + (div_pt - start_pt) * np.clip(t / 10.0, 0.0, 1.0)

        t_cell = always_redraw(lambda: make_cell(radius=0.27, color=GREEN_GFP, fill_opacity=0.28,
                                                 stroke_width=3.5, seed=88, granules=False).move_to(tracked_xy(track_t.get_value())))
        t_path = always_redraw(lambda: Line(start_pt, tracked_xy(track_t.get_value()) + RIGHT * 1e-4,
                                            color=TEAL, stroke_width=4.5))
        t_lbl = T("tracking", size=26, color=TEAL).next_to(dish, DOWN, buff=0.18)
        self.add(t_path, t_cell)
        self.play(FadeIn(t_lbl), track_t.animate.set_value(10.0), run_time=3.2, rate_func=linear)
        # Keep gentle pulsing on the tracked cell until the branch cue
        track_wait = max(0.2, self.t_of("moving before dividing") - 0.2 - self.elapsed())
        if track_wait > 0.6:
            self.play(t_cell.animate.scale(1.12), rate_func=there_and_back, run_time=min(1.6, track_wait * 0.6))

        # Branching daughter cells on "moving before dividing"
        self.at("moving before dividing")
        d1_end = div_pt + np.array([0.65, 0.55, 0.0])
        d2_end = div_pt + np.array([0.65, -0.55, 0.0])
        branch1 = Line(div_pt, d1_end, color=TEAL, stroke_width=4.0)
        branch2 = Line(div_pt, d2_end, color=TEAL, stroke_width=4.0)
        d1 = make_cell(radius=0.23, color=GREEN_GFP, fill_opacity=0.28, stroke_width=3.0, seed=89, granules=False).move_to(div_pt)
        d2 = make_cell(radius=0.23, color=GREEN_GFP, fill_opacity=0.28, stroke_width=3.0, seed=90, granules=False).move_to(div_pt)
        order_lbl = T("order of events", size=24, color=GOLD).move_to(dish_c + UP * 2.25)
        self.play(
            FadeOut(t_cell, run_time=0.15),
            Create(branch1), Create(branch2),
            d1.animate.move_to(d1_end), d2.animate.move_to(d2_end),
            FadeIn(order_lbl),
            run_time=1.0,
        )

        # Right side: coordinate plot rising in sync
        self.at("plotting distance")
        P = Plot(box=(0.45, 5.75, -1.75, 1.55), xr=(0, 12), yr=(0, 12),
                 xticks=[0, 5, 10], yticks=[0, 5, 10],
                 xlabel="time (min)", ylabel="distance")
        pt_t = ValueTracker(0.0)
        line_fn = lambda x: x
        live_line = P.live_curve(line_fn, pt_t, color=TEAL, width=6, x0=0)
        live_dot = P.dot(lambda: pt_t.get_value(), lambda: line_fn(pt_t.get_value()), color=TEAL, ring=TEXT, radius=0.11)
        self.play(Create(P), run_time=0.7)
        self.add(live_line, live_dot)
        self.play(pt_t.animate.set_value(10.0), run_time=1.7, rate_func=linear)
        div_lbl = T("divides", size=24, color=GOLD).next_to(P.pt(10, 10), UP, buff=0.26)
        self.play(FadeIn(div_lbl), run_time=0.35)

        # Dashed rise-over-run triangle on "distance divided by time"
        self.at("distance divided by time")
        p0, px, p1 = P.pt(2, 2), P.pt(9, 2), P.pt(9, 9)
        run_ln = DashedLine(p0, px, color=GOLD, stroke_width=3.5)
        rise_ln = DashedLine(px, p1, color=GOLD, stroke_width=3.5)
        eq = M("speed = distance / time", size=28, color=GOLD).move_to([3.1, 2.35, 0])
        self.play(Create(run_ln), Create(rise_ln), FadeIn(eq), run_time=0.8)
        self.finish()


# ── Shared Predict/Answer Plot Builder (computed from lesson numbers) ─────
def make_speed_plot(box=(0.55, 5.75, -1.35, 1.85)):
    P = Plot(box=box, xr=(0, 12), yr=(0, 35),
             xticks=[0, 5, 10], yticks=[0, 10, 20, 30],
             xlabel="time (min)", ylabel="distance (µm)")
    note = T("µm = micrometers", size=22, color=GREY).next_to(P.ylabel, RIGHT, buff=0.35)
    return P, note


def make_ab_dish(center=(-3.55, -0.35, 0.0), radius=1.80):
    c = np.array(center, dtype=float)
    dish = make_dish(center=c, radius=radius, n_cells=0, seed=7,
                     cell_color=GREEN_GFP, cell_radius=0.22, color=CREAM)
    # 10 µm scale bar inside bottom of dish
    bar_w = 0.80
    sb = Line(c + np.array([-bar_w / 2, -radius + 0.45, 0]),
              c + np.array([bar_w / 2, -radius + 0.45, 0]), color=TEXT, stroke_width=4.0)
    sb_lbl = M("10 µm", size=22, color=TEXT).next_to(sb, UP, buff=0.06)
    dish.scale_bar = VGroup(sb, sb_lbl)
    dish.add(dish.scale_bar)
    # Track paths computed proportionally: Cell A = 30 µm, Cell B = 20 µm
    # 1 µm -> bar_w / 10 = 0.08 scene units
    a0 = c + np.array([-1.20, 0.48, 0])
    a1 = a0 + RIGHT * (30 * 0.08)
    b0 = c + np.array([-1.20, -0.32, 0])
    b1 = b0 + RIGHT * (20 * 0.08)
    dish.a0, dish.a1, dish.b0, dish.b1 = a0, a1, b0, b1
    return dish


# ── S07: College — Predict ────────────────────────────────────────────────
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = T("example numbers", size=24, color=GREY).move_to([4.1, -3.15, 0])
        dish = make_ab_dish()
        P, um_note = make_speed_plot()
        self.add(badge, tag, dish, P, um_note)

        # Cell A: 30 µm in 10 min (TEAL)
        self.at("cell a")
        ta = ValueTracker(0.0)
        fa = lambda x: 3.0 * x
        line_a = P.live_curve(fa, ta, color=TEAL, width=6, x0=0)
        dot_a = P.dot(lambda: ta.get_value(), lambda: fa(ta.get_value()), color=TEAL, ring=TEXT, radius=0.11)
        track_a = always_redraw(lambda: Line(dish.a0, dish.a0 + (dish.a1 - dish.a0) * (ta.get_value() / 10.0) + RIGHT * 1e-4,
                                             color=TEAL, stroke_width=4.5))
        cell_a = always_redraw(lambda: Dot(dish.a0 + (dish.a1 - dish.a0) * (ta.get_value() / 10.0),
                                           radius=0.16, color=TEAL, stroke_color=TEXT, stroke_width=2.0))
        self.add(line_a, dot_a, track_a, cell_a)
        self.play(ta.animate.set_value(10.0), run_time=1.8, rate_func=linear)
        lbl_a = T("Cell A\n30 µm, 10 min", size=24, color=TEAL, line_spacing=0.9).next_to(P.pt(10, 30), DOWN, buff=0.52).shift(RIGHT * 0.55)
        self.play(FadeIn(lbl_a), run_time=0.35)

        # Cell B: 20 µm in 5 min (AMBER)
        self.at("cell b")
        tb = ValueTracker(0.0)
        fb = lambda x: 4.0 * x
        line_b = P.live_curve(fb, tb, color=AMBER, width=6, x0=0)
        dot_b = P.dot(lambda: tb.get_value(), lambda: fb(tb.get_value()), color=AMBER, ring=TEXT, radius=0.11)
        track_b = always_redraw(lambda: Line(dish.b0, dish.b0 + (dish.b1 - dish.b0) * (tb.get_value() / 5.0) + RIGHT * 1e-4,
                                             color=AMBER, stroke_width=4.5))
        cell_b = always_redraw(lambda: Dot(dish.b0 + (dish.b1 - dish.b0) * (tb.get_value() / 5.0),
                                           radius=0.16, color=AMBER, stroke_color=TEXT, stroke_width=2.0))
        self.add(line_b, dot_b, track_b, cell_b)
        self.play(tb.animate.set_value(5.0), run_time=1.6, rate_func=linear)
        lbl_b = T("Cell B\n20 µm, 5 min", size=24, color=AMBER, line_spacing=0.9).next_to(P.pt(5, 20), UL, buff=0.18)
        self.play(FadeIn(lbl_b), run_time=0.35)

        # Question card appears; dish fades slightly (preserve dark interior)
        self.at("which cell moved")
        q = question_card("Which cell moved faster?", y=-3.05, color=GOLD, size=30)
        self.play(*dim_dish_anims(dish, stroke_op=0.45, cell_fill_op=0.05), FadeIn(q), run_time=0.55)
        self.finish()


# ── S08: Predict Pause (no level badge per TASK.md) ───────────────────────
class S08Pause(PredictPause):
    QUESTION = "Which cell moved faster?"
    SECONDS = 4.5
    CARD = {"y": -3.05, "size": 30}

    def backdrop(self):
        tag = T("example numbers", size=24, color=GREY).move_to([4.1, -3.15, 0])
        dish = make_ab_dish()
        dish.rim.set_stroke(opacity=0.45)
        dish[1].set_stroke(opacity=0.18)
        ta = Line(dish.a0, dish.a1, color=TEAL, stroke_width=4.5).set_opacity(0.55)
        ca = Dot(dish.a1, radius=0.16, color=TEAL, stroke_color=TEXT, stroke_width=2.0).set_opacity(0.55)
        tb = Line(dish.b0, dish.b1, color=AMBER, stroke_width=4.5).set_opacity(0.55)
        cb = Dot(dish.b1, radius=0.16, color=AMBER, stroke_color=TEXT, stroke_width=2.0).set_opacity(0.55)

        P, um_note = make_speed_plot()
        la = P.curve(lambda x: 3.0 * x, 0, 10, color=TEAL, width=6)
        da = Dot(P.pt(10, 30), radius=0.11, color=TEAL, stroke_color=TEXT, stroke_width=3)
        lbl_a = T("Cell A\n30 µm, 10 min", size=24, color=TEAL, line_spacing=0.9).next_to(P.pt(10, 30), DOWN, buff=0.52).shift(RIGHT * 0.55)

        lb = P.curve(lambda x: 4.0 * x, 0, 5, color=AMBER, width=6)
        db = Dot(P.pt(5, 20), radius=0.11, color=AMBER, stroke_color=TEXT, stroke_width=3)
        lbl_b = T("Cell B\n20 µm, 5 min", size=24, color=AMBER, line_spacing=0.9).next_to(P.pt(5, 20), UL, buff=0.18)
        return VGroup(tag, dish, ta, ca, tb, cb, P, um_note, la, da, lbl_a, lb, db, lbl_b)


# ── S09: College — Answer ─────────────────────────────────────────────────
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("example numbers")

        P, um_note = make_speed_plot(box=(-4.95, -0.10, -2.00, 1.25))
        la = P.curve(lambda x: 3.0 * x, 0, 10, color=TEAL, width=6)
        da = Dot(P.pt(10, 30), radius=0.11, color=TEAL, stroke_color=TEXT, stroke_width=3)
        lbl_a = T("Cell A", size=26, color=TEAL).next_to(P.pt(10, 30), UP, buff=0.22)

        lb = P.curve(lambda x: 4.0 * x, 0, 5, color=AMBER, width=6)
        db = Dot(P.pt(5, 20), radius=0.11, color=AMBER, stroke_color=TEXT, stroke_width=3)
        lbl_b = T("Cell B", size=26, color=AMBER).next_to(P.pt(5, 20), UL, buff=0.16)

        self.add(badge, tag, P, um_note, la, da, lbl_a, lb, db, lbl_b)

        # Highlight Cell B right away
        ans_chip = boxed_label("Answer: Cell B", color=AMBER, size=32, fill_opacity=0.22).move_to([3.2, 2.05, 0])
        self.play(FadeIn(ans_chip, scale=0.85), lb.animate.set_stroke(width=10), db.animate.scale(1.25), run_time=0.55)
        pulse(lb, base=8.5, amp=2.2, speed=5.0)

        # Horizontal guide comparing 30 vs 20 on 'went farther'
        self.at("went farther")
        guide_30 = DashedLine(P.pt(0, 30), P.pt(10, 30), color=TEAL, stroke_width=3.0)
        guide_20 = DashedLine(P.pt(0, 20), P.pt(5, 20), color=AMBER, stroke_width=3.0)
        self.play(Create(guide_30), Create(guide_20), run_time=0.7)

        # Equations in right half (size >= 28)
        self.at("speed is distance")
        eq1 = M("speed = distance / time", size=30, color=TEXT).move_to([3.2, 0.75, 0])
        self.play(FadeOut(guide_30), FadeOut(guide_20), FadeIn(eq1, shift=UP * 0.1), run_time=0.55)

        self.at("cell a moved")
        eq2 = M("Cell A: 30 / 10 = 3 µm/min", size=28, color=TEAL).move_to([3.2, -0.35, 0])
        tri_a = VGroup(
            DashedLine(P.pt(0, 0), P.pt(10, 0), color=TEAL, stroke_width=2.5),
            DashedLine(P.pt(10, 0), P.pt(10, 30), color=TEAL, stroke_width=2.5),
        )
        self.play(FadeIn(eq2, shift=UP * 0.1), Create(tri_a), run_time=0.7)

        self.at("cell b moved")
        eq3 = M("Cell B: 20 / 5 = 4 µm/min", size=28, color=AMBER).move_to([3.2, -1.45, 0])
        tri_b = VGroup(
            DashedLine(P.pt(0, 0), P.pt(5, 0), color=AMBER, stroke_width=3.0),
            DashedLine(P.pt(5, 0), P.pt(5, 20), color=AMBER, stroke_width=3.0),
        )
        slope_note = T("steeper slope = faster", size=26, color=AMBER).move_to([3.2, -2.45, 0])
        self.play(FadeIn(eq3, shift=UP * 0.1), Create(tri_b), FadeIn(slope_note), run_time=0.75)
        self.finish()


# ── S10: Graduate — Controls & Phototoxicity ──────────────────────────────
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Start on College
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Three comparison dish panels left to right
        cx_l, cx_c, cx_r = -4.15, 0.0, 4.15
        cy = -0.35
        d_left = make_dish(center=(cx_l, cy, 0), radius=1.35, n_cells=2, seed=41,
                           cell_color=GREEN_GFP, cell_radius=0.28, color=CREAM)
        l_head = T("filmed dish", size=26, color=TEXT).move_to([cx_l, cy + 1.75, 0])
        attach_cell_drift(d_left.cells, amp=0.05, seed=41)
        self.add(d_left, l_head)

        # Hop 2 -> 3 on "what could fool"
        self.at("what could fool", lead=0.1)
        hop_badge(self, badge, 3, run_time=0.6)

        # Panel 1: Filmed dish with repeated BLUE flashes + rising CORAL phototoxicity meter
        self.at("imaging light")
        tox = ValueTracker(0.05)
        meter_bg = Rectangle(width=2.1, height=0.28, color=CORAL, stroke_width=2.5, fill_opacity=0.12).move_to([cx_l, cy - 1.85, 0])
        meter_fill = always_redraw(lambda: Rectangle(
            width=max(0.04, 2.04 * tox.get_value()), height=0.20,
            color=CORAL, fill_color=CORAL, fill_opacity=0.95, stroke_width=0,
        ).move_to([cx_l - 1.02 + 1.02 * tox.get_value(), cy - 1.85, 0]))
        meter_lbl = T("phototoxicity", size=24, color=CORAL).next_to(meter_bg, DOWN, buff=0.12)

        self.play(FadeIn(meter_bg), FadeIn(meter_lbl), run_time=0.45)
        self.add(meter_fill)

        # Repeated brief BLUE flashes while CORAL meter rises
        for _ in range(3):
            flash_l = Circle(radius=1.35, color=BLUE_EX, fill_color=BLUE_EX, fill_opacity=0.35, stroke_width=4).move_to([cx_l, cy, 0])
            self.play(FadeIn(flash_l, run_time=0.14), tox.animate.set_value(min(0.88, tox.get_value() + 0.27)), run_time=0.45)
            self.play(FadeOut(flash_l, run_time=0.22))

        # Panel 2: Dark control (warm stage, unlit, 2 -> 4 cells)
        self.at("dark control", lead=0.3)
        d_mid = make_dish(center=(cx_c, cy, 0), radius=1.35, n_cells=2, seed=42,
                          cell_color=GREEN_GFP, cell_radius=0.26, color=CREAM)
        m_head = T("dark control", size=26, color=CREAM).move_to([cx_c, cy + 1.75, 0])
        unlit_lbl = T("unlit", size=24, color=CREAM).move_to([cx_c, cy - 1.85, 0])
        # Crossed-out flash symbol
        no_flash = VGroup(
            Circle(radius=0.22, color=CORAL, stroke_width=3),
            Line([-0.15, -0.15, 0], [0.15, 0.15, 0], color=CORAL, stroke_width=3),
        ).move_to([cx_c - 0.85, cy - 1.85, 0])
        count_mid = T("2 cells", size=24, color=CREAM).next_to(unlit_lbl, DOWN, buff=0.10)
        self.play(
            *dim_dish_anims(d_left, stroke_op=0.55, cell_fill_op=0.06),
            FadeIn(d_mid), FadeIn(m_head), FadeIn(unlit_lbl), FadeIn(no_flash), FadeIn(count_mid),
            run_time=0.65,
        )

        # Dark control reaches 4 cells while filmed dish lags at 2 cells
        self.at("divide slower")
        extra_c1 = make_cell(radius=0.25, color=GREEN_GFP, seed=61).move_to([cx_c - 0.45, cy + 0.45, 0])
        extra_c2 = make_cell(radius=0.25, color=GREEN_GFP, seed=62).move_to([cx_c + 0.45, cy - 0.45, 0])
        new_count_mid = T("4 cells", size=24, color=GREEN_GFP).next_to(unlit_lbl, DOWN, buff=0.10)
        lag_lbl = T("lag = light damage", size=22, color=CORAL).move_to([cx_l, cy - 2.68, 0])
        self.play(
            FadeIn(extra_c1, scale=0.6), FadeIn(extra_c2, scale=0.6),
            swap(count_mid, new_count_mid, run_time=0.5),
            FadeIn(lag_lbl),
            run_time=0.9,
        )

        # Panel 3: Untagged dish (no GFP) -> black, then faint VIOLET haze on 'any glow there'
        self.at("untagged dish", lead=0.25)
        d_right = make_dish(center=(cx_r, cy, 0), radius=1.35, n_cells=0, seed=43,
                            color=CREAM, fill_color="#050608", fill_opacity=1.0)
        r_head = T("untagged dish", size=26, color=TEXT).move_to([cx_r, cy + 1.75, 0])
        r_sub = T("no GFP", size=24, color=GREY).move_to([cx_r, cy - 1.85, 0])
        self.play(
            *dim_dish_anims(d_mid, stroke_op=0.55, cell_fill_op=0.06),
            extra_c1.body.animate.set_stroke(opacity=0.55).set_fill(opacity=0.06),
            extra_c2.body.animate.set_stroke(opacity=0.55).set_fill(opacity=0.06),
            FadeIn(d_right), FadeIn(r_head), FadeIn(r_sub),
            run_time=0.55,
        )
        # First flash stays black
        flash_r1 = Circle(radius=1.35, color=BLUE_EX, fill_color=BLUE_EX, fill_opacity=0.28, stroke_width=4).move_to([cx_r, cy, 0])
        self.play(FadeIn(flash_r1, run_time=0.16))
        self.play(FadeOut(flash_r1, run_time=0.22))

        # Second flash shows faint VIOLET dashed haze
        self.at("any glow there")
        haze = DashedVMobject(Circle(radius=0.82, color=VIOLET, stroke_width=3.5), num_dashes=18).move_to([cx_r, cy, 0])
        haze_fill = Circle(radius=0.82, color=VIOLET, fill_color=VIOLET, fill_opacity=0.18, stroke_width=0).move_to([cx_r, cy, 0])
        bg_lbl = T("background,\nnot the tag", size=22, color=VIOLET, line_spacing=0.9).next_to(r_sub, DOWN, buff=0.10)
        flash_r2 = Circle(radius=1.35, color=BLUE_EX, fill_color=BLUE_EX, fill_opacity=0.24, stroke_width=4).move_to([cx_r, cy, 0])
        self.play(FadeIn(flash_r2, run_time=0.16), FadeIn(haze_fill), FadeIn(haze), FadeIn(bg_lbl), run_time=0.55)
        self.play(FadeOut(flash_r2, run_time=0.25))
        self.finish()


# ── S11: Graduate — Light Sheet, Final Fate, Separate Dishes ─────────────
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Beat 1: Side view with thin horizontal BLUE light sheet lighting only middle layer
        layers = VGroup()
        for row_idx, ry in enumerate((0.85, -0.05, -0.95)):
            col = GREEN_GFP if row_idx == 1 else GRAY_FIX
            op = 0.85 if row_idx == 1 else 0.30
            row = VGroup(*[
                Circle(radius=0.28, color=col, stroke_width=2.8, fill_color=col, fill_opacity=op * 0.35)
                .move_to([-1.2 + j * 0.8, ry, 0])
                for j in range(4)
            ])
            layers.add(row)
        side_box = RoundedRectangle(corner_radius=0.12, width=4.0, height=2.9,
                                    color=CREAM, stroke_width=2.8, fill_opacity=0).move_to([0, -0.05, 0])
        sheet = Rectangle(width=5.4, height=0.38, color=BLUE_EX, fill_color=BLUE_EX, fill_opacity=0.38, stroke_width=2.5)
        sheet.layout_ok = True  # light sheet beam deliberately spans outside the dish side-view walls
        sheet.move_to([-6.5, -0.05, 0])
        sheet_lbl = T("slice in focus", size=28, color=BLUE_EX).move_to([0, 1.95, 0])

        # CORAL damage bar drops low
        dmg = ValueTracker(0.82)
        dmg_bg = Rectangle(width=2.6, height=0.30, color=CORAL, stroke_width=2.5, fill_opacity=0.12).move_to([0, -2.05, 0])
        dmg_fill = always_redraw(lambda: Rectangle(
            width=max(0.06, 2.54 * dmg.get_value()), height=0.22,
            color=CORAL, fill_color=CORAL, fill_opacity=0.95, stroke_width=0,
        ).move_to([-1.27 + 1.27 * dmg.get_value(), -2.05, 0]))
        dmg_lbl = T("light damage", size=24, color=CORAL).next_to(dmg_bg, DOWN, buff=0.12)

        beat1 = VGroup(side_box, layers, sheet_lbl, dmg_bg, dmg_lbl)
        self.play(FadeIn(side_box), FadeIn(layers), FadeIn(dmg_bg), FadeIn(dmg_lbl), run_time=0.55)
        self.add(dmg_fill)
        self.play(sheet.animate.move_to([0, -0.05, 0]), FadeIn(sheet_lbl), dmg.animate.set_value(0.22), run_time=1.35)
        self.at("yet movies still")
        self.play(FadeOut(beat1), FadeOut(sheet), FadeOut(dmg_fill), run_time=0.5)

        # Beat 2: Two dividing cells — stop early vs final fate
        c_top = make_cell(radius=0.55, color=GREEN_GFP, seed=71).move_to([-1.6, 0.45, 0])
        c_bot = make_cell(radius=0.55, color=GREEN_GFP, seed=72).move_to([-1.6, -1.05, 0])
        tl_line = Line([-3.5, -2.2, 0], [3.5, -2.2, 0], color=TEXT, stroke_width=3.5)
        tl_t = ValueTracker(0.35)
        cursor = always_redraw(lambda: Line(
            [-3.5 + 7.0 * tl_t.get_value(), -2.48, 0],
            [-3.5 + 7.0 * tl_t.get_value(), -1.92, 0],
            color=GOLD, stroke_width=5.0,
        ))
        stop_lbl = T("stop early", size=28, color=GOLD).move_to([-1.05, -2.75, 0])
        q1 = boxed_label("?", color=GOLD, size=30, box=(0.56, 0.56), pad=0.06).next_to(c_top, RIGHT, buff=0.28)
        q2 = boxed_label("?", color=GOLD, size=30, box=(0.56, 0.56), pad=0.06).next_to(c_bot, RIGHT, buff=0.28)

        self.play(FadeIn(c_top), FadeIn(c_bot), Create(tl_line), run_time=0.45)
        self.add(cursor)
        self.play(FadeIn(stop_lbl), FadeIn(q1), FadeIn(q2), run_time=0.5)

        # Advance to final fate
        self.at("track each cell")
        fate_lbl = T("final fate", size=28, color=GREEN_GFP).move_to([2.8, -2.75, 0])
        d1 = make_cell(radius=0.44, color=GREEN_GFP, seed=73).move_to([1.2, 0.72, 0])
        d2 = make_cell(radius=0.44, color=GREEN_GFP, seed=74).move_to([1.2, -0.02, 0])
        div_lbl = T("divided", size=26, color=GREEN_GFP).next_to(VGroup(d1, d2), RIGHT, buff=0.28)
        pause_icon = VGroup(
            Rectangle(width=0.14, height=0.44, color=TEXT, fill_color=TEXT, fill_opacity=1, stroke_width=0).shift(LEFT * 0.14),
            Rectangle(width=0.14, height=0.44, color=TEXT, fill_color=TEXT, fill_opacity=1, stroke_width=0).shift(RIGHT * 0.14),
        ).move_to([1.2, -1.15, 0])
        stall_lbl = T("stalled", size=26, color=TEXT).next_to(pause_icon, RIGHT, buff=0.28)

        self.play(
            tl_t.animate.set_value(0.90),
            FadeOut(q1), FadeOut(q2), swap(stop_lbl, fate_lbl, run_time=0.6),
            FadeOut(c_top, run_time=0.25),
            FadeIn(d1, shift=RIGHT * 0.8), FadeIn(d2, shift=RIGHT * 0.8), FadeIn(div_lbl),
            c_bot.animate.shift(RIGHT * 0.5), FadeIn(pause_icon), FadeIn(stall_lbl),
            run_time=1.25,
        )

        # Beat 3: Three separate dishes with visibly different cell counts & paths
        self.at("test separate dishes")
        beat2 = VGroup(c_bot, d1, d2, div_lbl, pause_icon, stall_lbl, tl_line, fate_lbl)
        self.play(FadeOut(beat2), FadeOut(cursor), run_time=0.4)

        dishes = VGroup(
            make_dish(center=(-4.0, -0.45, 0), radius=1.35, n_cells=3, seed=101, cell_color=GREEN_GFP, cell_radius=0.24),
            make_dish(center=(0.0, -0.45, 0), radius=1.35, n_cells=6, seed=102, cell_color=GREEN_GFP, cell_radius=0.21),
            make_dish(center=(4.0, -0.45, 0), radius=1.35, n_cells=4, seed=103, cell_color=GREEN_GFP, cell_radius=0.23),
        )
        for i, d in enumerate(dishes):
            attach_cell_drift(d.cells, amp=0.07 + 0.02 * i, seed=110 + i)
        sep_lbl = T("separate dishes", size=30, color=TEXT).move_to([0, 1.55, 0])
        self.play(FadeIn(dishes, scale=0.85), FadeIn(sep_lbl), run_time=0.8)
        self.finish()


# ── S12: Graduate — What Live Imaging Enabled (3 quick icons) ─────────────
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # 1) Lineage tracing: branching tree of dots (show root right away so frame is never empty)
        x1 = -4.1
        r0 = Dot([x1, 0.95, 0], radius=0.14, color=TEAL)
        l1 = T("lineage tracing", size=26, color=TEXT).move_to([x1, -1.55, 0])
        self.add(r0, l1)
        self.at("lineage tracing", lead=0.1)
        n1 = VGroup(Dot([x1 - 0.72, 0.05, 0], radius=0.12, color=TEAL), Dot([x1 + 0.72, 0.05, 0], radius=0.12, color=TEAL))
        e1 = VGroup(Line(r0.get_center(), n1[0].get_center(), color=TEAL, stroke_width=3),
                    Line(r0.get_center(), n1[1].get_center(), color=TEAL, stroke_width=3))
        n2 = VGroup(
            Dot([x1 - 1.12, -0.85, 0], radius=0.10, color=TEAL),
            Dot([x1 - 0.34, -0.85, 0], radius=0.10, color=TEAL),
            Dot([x1 + 0.34, -0.85, 0], radius=0.10, color=TEAL),
            Dot([x1 + 1.12, -0.85, 0], radius=0.10, color=TEAL),
        )
        e2 = VGroup(
            Line(n1[0].get_center(), n2[0].get_center(), color=TEAL, stroke_width=2.5),
            Line(n1[0].get_center(), n2[1].get_center(), color=TEAL, stroke_width=2.5),
            Line(n1[1].get_center(), n2[2].get_center(), color=TEAL, stroke_width=2.5),
            Line(n1[1].get_center(), n2[3].get_center(), color=TEAL, stroke_width=2.5),
        )
        self.play(Create(e1), FadeIn(n1), run_time=0.65)
        self.play(Create(e2), FadeIn(n2), run_time=0.65)

        # 2) Organelle maturation: MAGENTA rim morphing smoothly to GOLD
        self.at("organelles mature", lead=0.25)
        x2 = 0.0
        org_rim = Circle(radius=0.88, color=MAGENTA, stroke_width=10.0, fill_color=MAGENTA, fill_opacity=0.14).move_to([x2, 0.05, 0])
        org_core = Dot([x2, 0.05, 0], radius=0.20, color=CREAM)
        l2 = T("organelle maturation", size=26, color=TEXT).move_to([x2, -1.55, 0])
        self.play(FadeIn(org_rim, scale=0.75), FadeIn(org_core), FadeIn(l2), run_time=0.45)
        self.play(org_rim.animate.set_stroke(color=GOLD).set_fill(color=GOLD, opacity=0.18), run_time=1.35)

        # 3) 3D tissue movies: wireframe block sliced by sweeping thin BLUE plane
        self.at("three-dimensional movies", lead=0.15)
        x3 = 4.1
        front = Square(side_length=1.45, color=CREAM, stroke_width=2.5).move_to([x3 - 0.22, -0.10, 0])
        back = Square(side_length=1.45, color=CREAM, stroke_width=2.0, stroke_opacity=0.55).move_to([x3 + 0.28, 0.30, 0])
        edges = VGroup(*[
            Line(front.get_corner(c), back.get_corner(c), color=CREAM, stroke_width=2.0, stroke_opacity=0.65)
            for c in (UL, UR, DL, DR)
        ])
        s_t = ValueTracker(0.0)
        slice_p = always_redraw(lambda: Polygon(
            [x3 - 0.95 + 0.50 * s_t.get_value(), -0.82 + 0.40 * s_t.get_value(), 0],
            [x3 + 0.50 + 0.50 * s_t.get_value(), -0.82 + 0.40 * s_t.get_value(), 0],
            [x3 + 0.50 + 0.50 * s_t.get_value(), 0.63 + 0.40 * s_t.get_value(), 0],
            [x3 - 0.95 + 0.50 * s_t.get_value(), 0.63 + 0.40 * s_t.get_value(), 0],
            color=BLUE_EX, stroke_width=3.0, fill_color=BLUE_EX, fill_opacity=0.30,
        ))
        l3 = T("3D tissue movies", size=26, color=TEXT).move_to([x3, -1.55, 0])
        self.play(FadeIn(VGroup(front, back, edges)), FadeIn(l3), run_time=0.45)
        self.add(slice_p)
        self.play(s_t.animate.set_value(1.0), run_time=1.35, rate_func=smooth)
        self.finish()


# ── S13: Close — Badge grows into full HopLadder ──────────────────────────
class S13Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        lad = HopLadder([
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ], here=3, x=-5.6, y_bottom=-2.25, spacing=1.35, text_w=5.6, hex_h=0.68,
            level_size=22, title_size=26)

        dish = make_dish(center=(3.75, -0.25, 0), radius=2.05, n_cells=6, seed=131,
                         cell_color=GREEN_GFP, cell_radius=0.28, color=CREAM)
        attach_cell_drift(dish.cells, amp=0.10, seed=131)

        self.add(badge, dish)
        # Single-word cues from words.json: live, imaging, living, change
        self.at("live", lead=0.05)
        self.play(FadeOut(badge, run_time=0.22), FadeIn(lad, run_time=0.32))
        self.play(FadeIn(lad.fill(0, "A flipbook for living cells")), run_time=0.4)

        self.at("imaging", lead=0.1)
        self.play(FadeIn(lad.fill(1, "Glowing tags and timed frames")), run_time=0.4)

        self.at("living", lead=0.1)
        self.play(FadeIn(lad.fill(2, "Track cells to measure speed")), run_time=0.4)

        self.at("change", lead=0.1)
        self.play(FadeIn(lad.fill(3, "Controls catch light damage")), run_time=0.4)
        self.finish()


# ── S14: Standard End Card ────────────────────────────────────────────────
class S14End(EndCard):
    LINE = "Live-cell imaging reveals how living cells change\nby filming them gently, frame by frame."
