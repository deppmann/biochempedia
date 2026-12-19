# =============================================================================
# PLAN & COLOUR MAP — "The Ames Test, From Broken Genes to Controls"
# =============================================================================
# COLOUR MAP (one colour per concept across the whole film):
#   CHEM      = BLUE       # test chemical (vial outline, drops, chemical token, processed chemical keeps BLUE outline)
#   COLONY    = TEAL       # restored growth, unlock marks, growing bacterial colonies, colony readout curves/points
#   HISTIDINE = "#F4C430"  # AMBER: histidine amino acid trace supply & draining gauge
#   S9_COL    = "#F06A28"  # ORANGE: S9 rat-liver enzyme mix vial & small S9 tags
#   WARN      = RED        # contamination outlines/label and "run failed" warning
#   GOLD      = "#D4A843"  # level ladder badge active rung/label & predict question card
#   MUT_FLASH = TEXT       # DNA change flash outlines, definition chips, dashed background lines, neutral labels
#   STALL     = GREY       # stalled/untreated bacteria, dish rims, lock bodies, DNA backbone, plot axes
#
# ONE WORLD CARRIED:
#   A dark-slate lab bench holding the BLUE-outlined "test chemical" vial,
#   GRAY-rimmed petri dishes of Salmonella turning TEAL as colonies grow,
#   and computed colony-count plots with dashed background lines.
#
# SCENE-BY-SCENE MOTION (what changes & what it is computed from):
#   s00_hook          : Drop forms at pipette tip and falls into BLUE vial; DNA ladder slides in with '?' chip.
#   s01_title         : Standard TitleCard (Methods Library).
#   s02_g7_locks      : 12 dial locks (rng(7) gentle, rng(19) vigorous) click open to TEAL; tray morphs to dish where random mutations flash and 4 cells multiply into TEAL colonies.
#   s03_hs_histidine  : Badge hops 0->1. AMBER histidine gauge (ValueTracker) drains while GRAY cells divide; one gets a DNA flash and its descendants grow into a large TEAL colony.
#   s04_hs_strains_s9 : Dish splits into base-swap & frameshift; DNA rung swaps (brackets intact) vs drops (brackets regroup by 1). Chemical travels to both dishes; S9 path reshapes token (BLUE outline kept) and grows extra TEAL colonies.
#   s05_hs_uses       : Dish feeds 3 small labeled objects popping in per clause (medicine bottle, dye bottle, water jar).
#   s06_col_readout   : Badge hops 1->2. Untreated dish colonies tick & ValueTracker counter counts 0->4; schematic Plot draws dashed background line and 3 rising TEAL points.
#   s07_col_predict   : Vial dispenses 3 increasing drops, slides off. Two computed Plots (exact counts: bs bg=120, noS9=125/118/130, S9=240/480/950; fs bg=30, S9=30/28/35) draw via ValueTrackers; question appears.
#   s08_pause         : PredictPause holds both plots, 3 lines, 2 baselines, and question for 4.5 s with countdown ring.
#   s09_col_answer    : Computed ratios 240/120=2x, 480/120=4x, 950/120~8x reveal over points; rising line highlights; schematic S9 processing inset grows TEAL colonies on base-swap dish.
#   s10_grad_controls : Badge hops 2->3. 5 separate schematic control dishes build left to right: untreated (bg), contamination (RED), known mutagen (grows), needs S9 (grows), failed run (flat, RED).
#   s11_grad_limits   : Positive dish + 'human cancer risk: unknown' (no arrow); negative dish + 'safety: unknown' and 2 neutral chips ('no DNA mutation needed', 'processes bacteria lack').
#   s12_grad_enabled  : Left dish feeds 3 small objects: ticking stopwatch ('faster screening'), hazard vial + dish ('many carcinogens mutate bacteria'), dye bottle + skillet ('hair dyes & cooked beef').
#   s13_close         : Corner badge expands into full HopLadder (here=3); rungs fill on exact word cues while right-side vial + dish + schematic curve summarize the test.
#   s14_end           : Standard EndCard with exact endLine word for word.
# =============================================================================

import numpy as np
from bp_parts import *
from bp_ladder import HopLadder

# Concept colour aliases
CHEM = BLUE
COLONY = TEAL
HISTIDINE = "#F4C430"
S9_COL = "#F06A28"
WARN = RED
STALL = GREY
MUT_FLASH = TEXT

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# -----------------------------------------------------------------------------
# Shared helpers
# -----------------------------------------------------------------------------
def level_badge(level_index, show_name=True):
    """Mini hop ladder badge placed in top-left safe zone: x in [-6.3, -3.6], y in [1.7, 3.5]."""
    x_c = -6.00
    half = 0.22
    y_bot = 2.00
    spacing = 0.40
    top = y_bot + 3 * spacing

    rails = VGroup(
        Line([x_c - half, y_bot - 0.14, 0], [x_c - half, top + 0.28, 0], color=TEXT, stroke_width=3),
        Line([x_c + half, y_bot - 0.14, 0], [x_c + half, top + 0.28, 0], color=TEXT, stroke_width=3),
    )
    rungs = VGroup(*[
        Line([x_c - half, y_bot + i * spacing, 0], [x_c + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=4)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line(
        [x_c - half * 0.85, y_bot + level_index * spacing, 0],
        [x_c + half * 0.85, y_bot + level_index * spacing, 0],
        color=GOLD, stroke_width=5,
    )
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.42)
    hx.move_to([x_c, y_bot + level_index * spacing + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    name_lbl = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    name_lbl.move_to([-5.60, y_bot + 1.5 * spacing, 0], aligned_edge=LEFT)
    if not show_name:
        name_lbl.set_opacity(0)

    g = VGroup(rails, rungs, gold_rung, hx, name_lbl)
    g.rails = rails
    g.rungs = rungs
    g.gold_rung = gold_rung
    g.hex = hx
    g.label = name_lbl
    g.x_c = x_c
    g.y_bot = y_bot
    g.spacing = spacing
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_level):
    """Hop Hex up one rung, move the gold bar, swap the level name, and briefly scale 1.12x once."""
    y_new = badge.y_bot + new_level * badge.spacing
    hex_target = np.array([badge.x_c, y_new + badge.hex.height / 2 + 0.03, 0])
    old_lbl = badge.label
    new_lbl = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_lbl.move_to([-5.60, badge.y_bot + 1.5 * badge.spacing, 0], aligned_edge=LEFT)
    badge.remove(old_lbl)
    scene.add(old_lbl)
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(hex_target),
        badge.gold_rung.animate.move_to([badge.x_c, y_new, 0]),
        FadeOut(old_lbl, run_time=0.22),
        run_time=0.35,
        rate_func=smooth,
    )
    scene.remove(old_lbl)
    scene.play(FadeIn(new_lbl, run_time=0.28))
    badge.add(new_lbl)
    badge.label = new_lbl
    badge.level_index = new_level
    scene.play(badge.animate.scale(1.12), rate_func=there_and_back, run_time=0.22)


def chem_vial(height=1.8, label="test chemical", label_size=26, label_dir=DOWN, show_label=True):
    """Glass vial with BLUE outline representing the test chemical."""
    w = height * 0.48
    body_h = height * 0.72
    neck_w = w * 0.56
    neck_h = height * 0.16
    cap_h = height * 0.10

    body = RoundedRectangle(
        corner_radius=w * 0.18, width=w, height=body_h,
        stroke_color=CHEM, stroke_width=3.5, fill_color=CHEM, fill_opacity=0.06,
    )
    liquid_h = body_h * 0.62
    liquid = RoundedRectangle(
        corner_radius=w * 0.14, width=w * 0.86, height=liquid_h,
        stroke_color=CHEM, stroke_width=1.5, fill_color=CHEM, fill_opacity=0.22,
    )
    liquid.move_to(body.get_bottom() + UP * (liquid_h / 2 + w * 0.06))
    meniscus = Line(
        liquid.get_corner(UL) + RIGHT * (w * 0.05),
        liquid.get_corner(UR) + LEFT * (w * 0.05),
        color=CHEM, stroke_width=2.5,
    )
    neck = Rectangle(
        width=neck_w, height=neck_h,
        stroke_color=CHEM, stroke_width=3, fill_color=BG, fill_opacity=0.4,
    ).next_to(body, UP, buff=0)
    cap = RoundedRectangle(
        corner_radius=0.04, width=neck_w * 1.18, height=cap_h,
        stroke_color=CHEM, stroke_width=2.5, fill_color=CHEM, fill_opacity=0.35,
    ).next_to(neck, UP, buff=0.01)

    v = VGroup(body, liquid, meniscus, neck, cap)
    v.liquid = liquid
    v.meniscus = meniscus
    v.body = body
    if show_label and label:
        lbl = T(label, size=label_size, color=CHEM)
        lbl.next_to(v, label_dir, buff=0.16)
        v.add(lbl)
        v.lbl = lbl
    return v


def s9_vial(height=1.2, label="S9 liver enzymes", label_size=24):
    """ORANGE enzyme vial representing S9 rat-liver enzyme mix."""
    tag = T("S9", size=22, color=TEXT, weight=BOLD)
    w = max(height * 0.68, tag.width + 0.65)
    body_h = max(height * 0.78, tag.height + 0.56)
    body = RoundedRectangle(
        corner_radius=w * 0.14, width=w, height=body_h,
        stroke_color=S9_COL, stroke_width=3.5, fill_color=S9_COL, fill_opacity=0.16,
    )
    liq = RoundedRectangle(
        corner_radius=w * 0.10, width=w * 0.90, height=body_h * 0.74,
        stroke_color=S9_COL, stroke_width=1, fill_color=S9_COL, fill_opacity=0.38,
    ).move_to(body.get_bottom() + UP * (body_h * 0.40))
    cap = RoundedRectangle(
        corner_radius=0.03, width=w * 0.58, height=height * 0.16,
        stroke_color=S9_COL, stroke_width=2.5, fill_color=S9_COL, fill_opacity=0.55,
    ).next_to(body, UP, buff=0)
    tag.move_to(liq.get_center())
    g = VGroup(body, liq, cap, tag)
    if label:
        lbl = T(label, size=label_size, color=S9_COL).next_to(g, DOWN, buff=0.14)
        g.add(lbl)
        g.lbl = lbl
    return g


def pipette_tip(length=1.4):
    """Simple schematic pipette tip pointing downward."""
    shaft = Rectangle(width=0.22, height=length * 0.55, stroke_color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.12)
    cone = Polygon(
        [-0.11, 0, 0], [0.11, 0, 0], [0.025, -length * 0.45, 0], [-0.025, -length * 0.45, 0],
        stroke_color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.12,
    ).next_to(shaft, DOWN, buff=0)
    g = VGroup(shaft, cone)
    g.tip = cone.get_bottom()
    return g


def dna_ladder(n_rungs=8, height=3.0, width=0.9, rung_color=STALL, vertical=True):
    """Schematic DNA ladder (NO molecular structures: parallel rails + horizontal rungs)."""
    if vertical:
        left_rail = Line([-width / 2, -height / 2, 0], [-width / 2, height / 2, 0], color=STALL, stroke_width=4)
        right_rail = Line([width / 2, -height / 2, 0], [width / 2, height / 2, 0], color=STALL, stroke_width=4)
        ys = np.linspace(height / 2 - 0.18, -height / 2 + 0.18, n_rungs)
        rungs = VGroup(*[Line([-width / 2, y, 0], [width / 2, y, 0], color=rung_color, stroke_width=4) for y in ys])
        g = VGroup(left_rail, right_rail, rungs)
    else:
        top_rail = Line([-height / 2, width / 2, 0], [height / 2, width / 2, 0], color=STALL, stroke_width=3.5)
        bot_rail = Line([-height / 2, -width / 2, 0], [height / 2, -width / 2, 0], color=STALL, stroke_width=3.5)
        xs = np.linspace(-height / 2 + 0.22, height / 2 - 0.22, n_rungs)
        rungs = VGroup(*[Line([x, -width / 2, 0], [x, width / 2, 0], color=rung_color, stroke_width=4.5) for x in xs])
        g = VGroup(top_rail, bot_rail, rungs)
    g.rungs = rungs
    return g


def petri_dish(radius=1.8, rim_color=STALL, fill_opacity=0.06):
    """Simple GRAY-rimmed petri dish top view."""
    outer = Circle(radius=radius, stroke_color=rim_color, stroke_width=4.5, fill_color=rim_color, fill_opacity=fill_opacity)
    inner = Circle(radius=radius * 0.92, stroke_color=rim_color, stroke_width=1.8, stroke_opacity=0.55, fill_opacity=0)
    g = VGroup(outer, inner)
    g.radius = radius
    return g


def scatter_points(center, max_r, count, seed, min_dist=0.0):
    """Deterministic points inside a circle using a fixed integer seed."""
    rng = np.random.default_rng(seed)
    pts = []
    tries = 0
    while len(pts) < count and tries < count * 80:
        tries += 1
        r = max_r * np.sqrt(rng.random())
        theta = rng.random() * TAU
        p = np.array([center[0] + r * np.cos(theta), center[1] + r * np.sin(theta), 0.0])
        if min_dist > 0 and any(np.linalg.norm(p - q) < min_dist for q in pts):
            continue
        pts.append(p)
    return pts


def colony_cluster(center, radius=0.14, color=COLONY, outline_color=None, n_sub=1):
    """A TEAL colony dot (or small cluster of merged dots for larger colonies)."""
    if n_sub <= 1:
        sw = 2.5 if outline_color else 0
        sc = outline_color if outline_color else color
        return Dot(center, radius=radius, color=color, stroke_width=sw, stroke_color=sc)
    dots = VGroup(Dot(center, radius=radius * 0.72, color=color))
    for k in range(n_sub - 1):
        ang = k * TAU / (n_sub - 1)
        dots.add(Dot(center + radius * 0.45 * np.array([np.cos(ang), np.sin(ang), 0]), radius=radius * 0.56, color=color))
    return dots


def dial_lock(radius=0.44):
    """Schematic combination-dial lock: dial sits 1 notch CCW from the TEAL unlock mark at top (12 o'clock)."""
    body = Circle(radius=radius, stroke_color=STALL, stroke_width=3.5, fill_color=STALL, fill_opacity=0.14)
    shackle = Arc(
        radius=radius * 0.55, start_angle=0, angle=PI,
        arc_center=UP * (radius * 0.92), stroke_color=STALL, stroke_width=4,
    )
    # Unlock mark at 90 degrees (top)
    mark_in = UP * (radius * 0.68)
    mark_out = UP * (radius * 1.06)
    mark = Line(mark_in, mark_out, color=COLONY, stroke_width=4.5)
    # Needle starts 1 notch off (112 deg)
    ang = PI / 2 + 0.42
    needle = Line(ORIGIN, radius * 0.74 * np.array([np.cos(ang), np.sin(ang), 0]), color=TEXT, stroke_width=4)
    hub = Dot(ORIGIN, radius=0.055, color=TEXT)
    g = VGroup(shackle, body, mark, needle, hub)
    g.shackle = shackle
    g.body = body
    g.mark = mark
    g.needle = needle
    g.hub = hub
    g.radius = radius
    return g


def ames_plots():
    """Two adjacent computed line plots shared by s07, s08 and s09 (exact data from script.json)."""
    # Y range 0..1080 so 950 has breathing room below plot top
    x_ticks = [(0, "low"), (1, "med"), (2, "high")]
    y_ticks = [(0, "0"), (200, "200"), (400, "400"), (600, "600"), (800, "800"), (1000, "1000")]

    p_bs = Plot(
        box=(-5.3, -0.50, -2.25, 1.35), xr=(-0.3, 2.35), yr=(0, 1080),
        xticks=x_ticks, yticks=y_ticks, xlabel="dose", ylabel="colonies",
        color=STALL, size=22, label_size=24, stroke=3,
    )
    p_fs = Plot(
        box=(0.75, 5.55, -2.25, 1.35), xr=(-0.3, 2.35), yr=(0, 1080),
        xticks=x_ticks, yticks=[(0, "0"), (200, ""), (400, ""), (600, ""), (800, ""), (1000, "")],
        xlabel="dose", ylabel="",
        color=STALL, size=22, label_size=24, stroke=3,
    )
    t_bs = T("base-swap", size=30, color=TEXT, weight=BOLD).move_to([(p_bs.x0 + p_bs.x1) / 2, 1.75, 0])
    t_fs = T("frameshift", size=30, color=TEXT, weight=BOLD).move_to([(p_fs.x0 + p_fs.x1) / 2, 1.75, 0])
    return p_bs, p_fs, t_bs, t_fs


# Exact data arrays for s07, s08, s09
BS_BG = 120
BS_NO_S9 = [125, 118, 130]
BS_WITH_S9 = [240, 480, 950]
FS_BG = 30
FS_WITH_S9 = [30, 28, 35]


def make_line_seg(plot, xs, ys, color=COLONY, width=5, dashed=False):
    pts = [plot.pt(x, y) for x, y in zip(xs, ys)]
    if dashed:
        segs = VGroup(*[
            DashedLine(pts[i], pts[i + 1], color=color, stroke_width=width, dash_length=0.14)
            for i in range(len(pts) - 1)
        ])
        return segs
    m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
    m.set_points_as_corners(pts)
    return m


# -----------------------------------------------------------------------------
# S00 HOOK (7.95 s) — no level badge per TASK.md
# -----------------------------------------------------------------------------
class S00Hook(SpokenScene):
    def construct(self):
        vial = chem_vial(height=3.6, label="test chemical", label_size=28)
        vial.move_to([-1.2, -0.3, 0])

        pip = pipette_tip(length=1.7)
        pip.move_to([vial.get_center()[0], vial.get_top()[1] + 1.05, 0])

        tip_pos = pip.get_bottom() + DOWN * 0.08
        drop = Dot(tip_pos, radius=0.09, color=CHEM)
        drop_target = vial.meniscus.get_center() + DOWN * 0.02

        tag = scope_tag("schematic")
        self.add(tag)

        self.play(FadeIn(vial, shift=UP * 0.15), FadeIn(pip, shift=DOWN * 0.15), run_time=0.9)
        # Drop forms and falls into vial, raising liquid slightly
        self.play(drop.animate.scale(1.25), run_time=0.7)
        self.play(
            drop.animate.move_to(drop_target),
            run_time=0.85,
            rate_func=rush_into,
        )
        self.play(
            FadeOut(drop, run_time=0.15),
            vial.liquid.animate.stretch_to_fit_height(vial.liquid.height * 1.06).align_to(vial.liquid, DOWN),
            vial.meniscus.animate.shift(UP * 0.08),
            run_time=0.45,
        )
        # Second drop gently forms on pipette while narrator speaks "clear as water"
        drop2 = Dot(tip_pos, radius=0.04, color=CHEM)
        self.play(GrowFromCenter(drop2), drop2.animate.scale(2.1), run_time=1.2)
        self.play(drop2.animate.move_to(drop_target), run_time=0.7, rate_func=rush_into)
        self.play(FadeOut(drop2, run_time=0.12), run_time=0.15)

        self.at("whether it mutates")
        # Shift vial slightly left so DNA ladder + '?' sit comfortably beside it
        dna = dna_ladder(n_rungs=9, height=3.8, width=1.15).move_to([2.4, -0.1, 0])
        q_chip = chip("?", color=GOLD, size=48, pad=0.28).move_to([0.4, -0.1, 0])
        self.play(
            vial.animate.shift(LEFT * 0.8),
            pip.animate.shift(LEFT * 0.8),
            FadeIn(dna, shift=LEFT * 0.3),
            FadeIn(q_chip, scale=0.7),
            run_time=0.85,
        )
        # Highlight one DNA rung on the question finish
        self.play(dna.rungs[4].animate.set_color(MUT_FLASH).set_stroke(width=8), run_time=0.55)
        self.finish()


# -----------------------------------------------------------------------------
# S01 TITLE (2.0 s)
# -----------------------------------------------------------------------------
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "The Ames Test, From Broken Genes to Controls"


# -----------------------------------------------------------------------------
# S02 GRADE 7 — LOCKS ANALOGY (21.95 s)
# -----------------------------------------------------------------------------
class S02G7Locks(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge)

        vial = chem_vial(height=2.2, label="test chemical", label_size=24)
        vial.move_to([-5.0, -1.0, 0])
        self.play(FadeIn(vial), run_time=0.5)

        self.at("ames test")
        t_ames = chip("Ames test", color=MUT_FLASH, size=30, pad=0.2).move_to([-0.5, 2.75, 0])
        self.play(FadeIn(t_ames, shift=DOWN * 0.1), run_time=0.45)

        self.at("mutagens")
        t_def = chip("mutagen = alters DNA", color=MUT_FLASH, size=26, pad=0.18).move_to([2.9, 2.75, 0])
        self.play(FadeIn(t_def, shift=DOWN * 0.1), run_time=0.5)

        self.at("picture jammed locks")
        # 4 x 3 grid of dial locks filling center-right
        locks = VGroup(*[dial_lock(radius=0.44) for _ in range(12)])
        locks.arrange_in_grid(rows=3, cols=4, buff=(0.85, 0.55))
        locks.move_to([0.9, -0.45, 0])
        tray = RoundedRectangle(
            corner_radius=0.25, width=locks.width + 0.8, height=locks.height + 0.8,
            stroke_color=STALL, stroke_width=3, fill_color=STALL, fill_opacity=0.05,
        ).move_to(locks.get_center())
        tag = scope_tag("schematic")
        self.play(FadeIn(tray), FadeIn(locks), FadeIn(tag), run_time=0.8)

        # Trial 1: gentle random bumps -> 2 scattered dials open
        self.at("random bumps open")
        rng1 = np.random.default_rng(7)
        open1 = sorted(rng1.choice(12, size=2, replace=False))
        jitter1 = []
        for idx, lk in enumerate(locks):
            dx, dy = rng1.uniform(-0.07, 0.07, 2)
            jitter1.append(lk.animate.shift(RIGHT * dx + UP * dy))
        self.play(*jitter1, run_time=0.35, rate_func=there_and_back)
        self.play(
            *[locks[i].needle.animate.rotate(-0.42, about_point=locks[i].hub.get_center()).set_color(COLONY) for i in open1],
            *[locks[i].body.animate.set_stroke(COLONY).set_fill(COLONY, opacity=0.25) for i in open1],
            *[locks[i].shackle.animate.shift(UP * 0.15).set_stroke(COLONY) for i in open1],
            run_time=0.55,
        )

        # Quick reset wipe before Trial 2
        self.at("harder shaking opens")
        reset_bar = Line(tray.get_corner(UL), tray.get_corner(DL), color=TEXT, stroke_width=5)
        self.play(
            FadeOut(locks),
            FadeIn(reset_bar),
            run_time=0.22,
        )
        locks2 = VGroup(*[dial_lock(radius=0.44) for _ in range(12)])
        locks2.arrange_in_grid(rows=3, cols=4, buff=(0.85, 0.55))
        locks2.move_to(locks.get_center())
        self.play(
            reset_bar.animate.move_to(tray.get_right()),
            FadeIn(locks2),
            run_time=0.3,
        )
        self.remove(reset_bar)

        # Trial 2: vigorous random shaking -> 8 scattered dials open
        rng2 = np.random.default_rng(19)
        open2 = sorted(rng2.choice(12, size=8, replace=False))
        jitter2 = []
        for idx, lk in enumerate(locks2):
            dx, dy = rng2.uniform(-0.18, 0.18, 2)
            jitter2.append(lk.animate.shift(RIGHT * dx + UP * dy))
        self.play(*jitter2, run_time=0.35, rate_func=there_and_back)
        self.play(
            *[locks2[i].needle.animate.rotate(-0.42, about_point=locks2[i].hub.get_center()).set_color(COLONY) for i in open2],
            *[locks2[i].body.animate.set_stroke(COLONY).set_fill(COLONY, opacity=0.25) for i in open2],
            *[locks2[i].shackle.animate.shift(UP * 0.15).set_stroke(COLONY) for i in open2],
            run_time=0.65,
        )

        # Morph tray into petri dish of stuck bacteria
        self.at("likewise mutagens make")
        dish = petri_dish(radius=2.35).move_to([0.9, -0.55, 0])
        dish_lbl = T("stuck bacteria", size=28, color=STALL).next_to(dish, RIGHT, buff=0.35)
        pts = scatter_points(dish.get_center(), max_r=1.95, count=42, seed=23, min_dist=0.30)
        cells = VGroup(*[Dot(p, radius=0.075, color=STALL) for p in pts])
        self.play(
            ReplacementTransform(tray, dish),
            ReplacementTransform(locks2, cells),
            FadeIn(dish_lbl),
            run_time=0.95,
        )

        # Random DNA change flashes (brief TEXT outlines on many random cells)
        rng3 = np.random.default_rng(31)
        flash_idxs = rng3.choice(len(cells), size=14, replace=False)
        flashes = VGroup(*[Circle(radius=0.14, color=MUT_FLASH, stroke_width=3).move_to(cells[i]) for i in flash_idxs])
        self.play(LaggedStart(*[FadeIn(f, scale=0.8) for f in flashes], lag_ratio=0.08), run_time=1.35)
        self.play(FadeOut(flashes), run_time=0.4)

        # Just a few outlined cells multiply into bright TEAL colonies
        self.at("happen to grow")
        winners = flash_idxs[:4]
        col_groups = VGroup()
        anims = []
        for idx in winners:
            c_pt = cells[idx].get_center()
            col = colony_cluster(c_pt, radius=0.28, color=COLONY, n_sub=6)
            col_groups.add(col)
            anims.append(ReplacementTransform(cells[idx], col))
        self.play(*anims, run_time=1.15)
        self.finish()


# -----------------------------------------------------------------------------
# S03 HIGH SCHOOL — HISTIDINE (20.90 s)
# -----------------------------------------------------------------------------
class S03HsHistidine(SpokenScene):
    def construct(self):
        # Starts on Grade 7 so Hex hops up to High school on "the test uses"
        badge = level_badge(0)
        self.add(badge)

        dish = petri_dish(radius=2.55).move_to([-0.4, -0.45, 0])
        sal_lbl = T("Salmonella", size=30, color=TEXT, weight=BOLD).next_to(dish, UP, buff=0.22)
        pts = scatter_points(dish.get_center(), max_r=2.1, count=18, seed=41, min_dist=0.52)
        cells = VGroup(*[Dot(p, radius=0.075, color=STALL) for p in pts])

        # AMBER histidine gauge on the right
        g_x, g_bot, g_h, g_w = 4.35, -2.15, 3.6, 0.72
        hist_val = ValueTracker(0.68)
        g_outline = RoundedRectangle(corner_radius=0.1, width=g_w, height=g_h, stroke_color=HISTIDINE, stroke_width=3.5).move_to([g_x, g_bot + g_h / 2, 0])
        g_fill = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.06, width=g_w - 0.14,
            height=max(0.01, (g_h - 0.14) * hist_val.get_value()),
            stroke_width=0, fill_color=HISTIDINE, fill_opacity=0.82,
        ).move_to([g_x, g_bot + 0.07 + max(0.01, (g_h - 0.14) * hist_val.get_value()) / 2, 0]))
        g_lbl = T("histidine", size=28, color=HISTIDINE, weight=BOLD).next_to(g_outline, DOWN, buff=0.22)

        tag = scope_tag("schematic")
        self.add(dish, cells, g_outline, g_fill, g_lbl, tag)

        # Hop badge on first spoken words
        self.at("the test uses")
        hop_badge(self, badge, 1)

        self.play(FadeIn(sal_lbl), run_time=0.4)

        self.at("trace of histidine")
        self.play(g_outline.animate.scale(1.06), rate_func=there_and_back, run_time=0.5)

        # Divisions while gauge drains
        self.at("allows a few divisions")
        pairs = VGroup()
        for p in pts:
            d1 = Dot(p + LEFT * 0.09, radius=0.065, color=STALL)
            d2 = Dot(p + RIGHT * 0.09, radius=0.065, color=STALL)
            pairs.add(VGroup(d1, d2))
        self.play(
            ReplacementTransform(cells, pairs),
            hist_val.animate.set_value(0.38),
            run_time=1.35,
            rate_func=linear,
        )

        # One cell mutates while histidine is still present
        self.at("so mutations can arise")
        mut_idx = 5
        mut_center = pts[mut_idx]
        mut_ring = Circle(radius=0.22, color=MUT_FLASH, stroke_width=4).move_to(mut_center)
        fours = VGroup()
        for i, p in enumerate(pts):
            grp = VGroup(*[
                Dot(p + off, radius=0.058, color=STALL)
                for off in (UL * 0.08, UR * 0.08, DL * 0.08, DR * 0.08)
            ])
            fours.add(grp)
        self.play(
            ReplacementTransform(pairs, fours),
            hist_val.animate.set_value(0.16),
            Create(mut_ring),
            run_time=1.4,
            rate_func=linear,
        )

        # Gauge hits empty -> ordinary cells stall into faint haze
        self.at("when it runs out")
        self.play(
            hist_val.animate.set_value(0.0),
            fours.animate.set_opacity(0.45),
            run_time=1.2,
            rate_func=linear,
        )

        # Outlined mutant grows into a large TEAL colony
        self.at("only cells with")
        mut_dot = Dot(mut_center, radius=0.14, color=COLONY)
        self.play(
            FadeOut(fours[mut_idx]),
            FadeIn(mut_dot),
            mut_ring.animate.set_stroke(COLONY),
            run_time=0.7,
        )

        self.at("keep growing into colonies")
        col_big = colony_cluster(mut_center, radius=0.62, color=COLONY, n_sub=8)
        col_lbl = T("colony", size=28, color=COLONY, weight=BOLD).next_to(col_big, RIGHT, buff=0.22)
        self.play(
            ReplacementTransform(mut_dot, col_big),
            FadeOut(mut_ring),
            FadeIn(col_lbl),
            run_time=1.5,
        )
        self.finish()


# -----------------------------------------------------------------------------
# S04 HIGH SCHOOL — STRAINS & S9 (22.025 s)
# -----------------------------------------------------------------------------
class S04HsStrainsS9(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        tag = scope_tag("schematic")
        self.add(tag)

        # Start with one dish splitting into two side-by-side dishes
        d_center = petri_dish(radius=1.55).move_to([0, 0.35, 0])
        d_left = petri_dish(radius=1.35).move_to([-2.9, 0.35, 0])
        d_right = petri_dish(radius=1.35).move_to([2.9, 0.35, 0])
        lbl_left = T("base-swap", size=28, color=TEXT, weight=BOLD).next_to(d_left, UP, buff=0.16)
        lbl_right = T("frameshift", size=28, color=TEXT, weight=BOLD).next_to(d_right, UP, buff=0.16)

        self.add(d_center)
        self.play(
            ReplacementTransform(d_center, VGroup(d_left, d_right)),
            FadeIn(lbl_left),
            FadeIn(lbl_right),
            run_time=0.85,
        )

        # Horizontal DNA ladders below each dish with 3-rung reading brackets
        dna_l = dna_ladder(n_rungs=9, height=3.8, width=0.58, vertical=False).move_to([-2.9, -1.95, 0])
        dna_r = dna_ladder(n_rungs=9, height=3.8, width=0.58, vertical=False).move_to([2.9, -1.95, 0])

        def brackets_for(dna, indices_groups, color=TEXT):
            brks = VGroup()
            for idxs in indices_groups:
                x0 = dna.rungs[idxs[0]].get_center()[0] - 0.14
                x1 = dna.rungs[idxs[-1]].get_center()[0] + 0.14
                y = dna.get_bottom()[1] - 0.14
                b = VGroup(
                    Line([x0, y + 0.08, 0], [x0, y, 0], color=color, stroke_width=2.5),
                    Line([x0, y, 0], [x1, y, 0], color=color, stroke_width=2.5),
                    Line([x1, y, 0], [x1, y + 0.08, 0], color=color, stroke_width=2.5),
                )
                brks.add(b)
            return brks

        brk_l = brackets_for(dna_l, [(0, 1, 2), (3, 4, 5), (6, 7, 8)], color=STALL)
        brk_r = brackets_for(dna_r, [(0, 1, 2), (3, 4, 5), (6, 7, 8)], color=STALL)

        self.play(FadeIn(dna_l), FadeIn(dna_r), FadeIn(brk_l), FadeIn(brk_r), run_time=0.7)

        # Base-swap: one rung visibly changes (thick MUT_FLASH rung + center bead + solid box), brackets stay intact
        self.at("swap a base pair")
        swap_rung = dna_l.rungs[3]
        swap_pos = swap_rung.get_center()
        swapped_rung = Line(
            swap_rung.get_start(), swap_rung.get_end(),
            color=MUT_FLASH, stroke_width=8,
        )
        swap_bead = Dot(swap_pos, radius=0.09, color=MUT_FLASH)
        swap_box = SurroundingRectangle(VGroup(swapped_rung, swap_bead), color=MUT_FLASH, buff=0.07, stroke_width=3)
        swap_lbl = T("changed", size=22, color=MUT_FLASH).move_to([swap_pos[0], dna_l.get_bottom()[1] - 0.45, 0])
        self.play(
            ReplacementTransform(swap_rung, VGroup(swapped_rung, swap_bead)),
            Create(swap_box),
            FadeIn(swap_lbl),
            run_time=0.65,
        )

        # Frameshift: one rung physically drops out leaving a clear empty gap, then downstream rungs & brackets shift left
        self.at("add or drop one")
        dna_r_bot = dna_r.get_bottom()[1]
        drop_rung = dna_r.rungs[3]
        rung_dx = dna_r.rungs[4].get_center()[0] - dna_r.rungs[3].get_center()[0]
        gap_pos = drop_rung.get_center().copy()
        gap_dash = DashedVMobject(
            Rectangle(width=0.18, height=dna_r.rungs[3].height + 0.10, color=MUT_FLASH, stroke_width=2.5),
            num_dashes=10,
        ).move_to(gap_pos)
        drop_lbl = T("dropped", size=22, color=MUT_FLASH).move_to([gap_pos[0], dna_r_bot - 0.45, 0])
        self.play(
            drop_rung.animate.shift(DOWN * 0.55).set_stroke(opacity=0),
            Create(gap_dash),
            FadeIn(drop_lbl),
            run_time=0.7,
        )

        self.at("shifting every later")
        # Close the deletion gap by shifting rungs 4..8 left by one spacing, and regroup brackets in TEAL
        shift_rungs = VGroup(*[dna_r.rungs[i] for i in range(4, 9)])
        shift_target_x = [dna_r.rungs[i].get_center()[0] - rung_dx for i in range(4, 9)]
        def shifted_brackets(color=COLONY):
            groups = [(0, 1, 2), (3, 4, 5), (6, 7)]
            xs_new = [dna_r.rungs[i].get_center()[0] for i in range(3)] + shift_target_x
            brks = VGroup()
            y = dna_r_bot - 0.14
            for idxs in groups:
                x0 = xs_new[idxs[0]] - 0.14
                x1 = xs_new[idxs[-1]] + 0.14
                b = VGroup(
                    Line([x0, y + 0.08, 0], [x0, y, 0], color=color, stroke_width=2.5),
                    Line([x0, y, 0], [x1, y, 0], color=color, stroke_width=2.5),
                    Line([x1, y, 0], [x1, y + 0.08, 0], color=color, stroke_width=2.5),
                )
                brks.add(b)
            return brks
        new_brk_r = shifted_brackets(color=COLONY)
        caret_x = (dna_r.rungs[2].get_center()[0] + shift_target_x[0]) / 2
        gap_caret = Polygon(
            [caret_x - 0.07, dna_r.get_top()[1] + 0.14, 0],
            [caret_x + 0.07, dna_r.get_top()[1] + 0.14, 0],
            [caret_x, dna_r.get_top()[1] + 0.03, 0],
            color=MUT_FLASH, fill_color=MUT_FLASH, fill_opacity=0.9, stroke_width=1,
        )
        self.play(
            shift_rungs.animate.shift(LEFT * rung_dx),
            FadeOut(gap_dash),
            FadeOut(drop_lbl),
            FadeIn(gap_caret),
            Transform(brk_r, new_brk_r),
            run_time=0.95,
        )

        self.at("separate salmonella types")
        mainly_l = T("mainly", size=24, color=COLONY).next_to(d_left, DOWN, buff=0.14)
        mainly_r = T("mainly", size=24, color=COLONY).next_to(d_right, DOWN, buff=0.14)
        self.play(FadeIn(mainly_l), FadeIn(mainly_r), run_time=0.5)

        # Clear base-swap/frameshift dishes, labels, and DNA insets BEFORE showing S9 liver processing
        self.at("some chemicals mutate")
        self.play(
            FadeOut(VGroup(
                d_left, d_right, lbl_left, lbl_right,
                dna_l, dna_r, brk_l, brk_r,
                swapped_rung, swap_bead, swap_box, swap_lbl,
                gap_caret, mainly_l, mainly_r,
            )),
            run_time=0.55,
        )

        # Show chemical passing through S9 vial and transforming (animates the ~5 s liver-processing sentence)
        chem_tok = Circle(radius=0.28, stroke_color=CHEM, stroke_width=4, fill_color=CHEM, fill_opacity=0.25).move_to([-2.3, 0.25, 0])
        chem_lbl = T("test chemical", size=24, color=CHEM).next_to(chem_tok, UP, buff=0.18)
        s9 = s9_vial(height=1.20, label="S9 liver enzymes", label_size=24).move_to([0.0, 0.10, 0])
        proc_tok = Square(side_length=0.46, stroke_color=CHEM, stroke_width=4, fill_color=CHEM, fill_opacity=0.25).rotate(PI / 4)
        proc_tok.move_to([2.3, 0.25, 0])
        proc_lbl = T("processed chemical", size=24, color=CHEM).next_to(proc_tok, UP, buff=0.18)

        self.play(FadeIn(chem_tok), FadeIn(chem_lbl), FadeIn(s9), run_time=0.65)
        self.play(
            chem_tok.animate.move_to(s9.get_left() + LEFT * 0.12),
            chem_lbl.animate.next_to(s9.get_left() + LEFT * 0.4, UP, buff=0.42),
            run_time=0.95,
        )
        self.play(
            s9.animate.scale(1.08),
            rate_func=there_and_back,
            run_time=0.55,
        )
        in_transit = chem_tok.copy()
        self.play(
            ReplacementTransform(in_transit, proc_tok),
            FadeIn(proc_lbl),
            run_time=0.95,
        )

        # Bring in TWO FRESH matching dishes labeled "without S9" and "with S9" directly (no relabeling of old strain dishes)
        self.at("with and without s9")
        d_wo = petri_dish(radius=1.35).move_to([-3.3, 0.45, 0])
        d_w = petri_dish(radius=1.35).move_to([3.3, 0.45, 0])
        lbl_wo = T("without S9", size=28, color=TEXT, weight=BOLD).next_to(d_wo, UP, buff=0.16)
        lbl_w = T("with S9", size=28, color=TEXT, weight=BOLD).next_to(d_w, UP, buff=0.16)
        ex_tag = T("example response", size=24, color=TEXT).move_to([0, -3.20, 0])

        # Both dishes start with 2 small TEAL colonies
        base_l = VGroup(*[colony_cluster(p, radius=0.16, color=COLONY) for p in scatter_points(d_wo.get_center(), 0.9, 2, 51, 0.45)])
        base_r = VGroup(*[colony_cluster(p, radius=0.16, color=COLONY) for p in scatter_points(d_w.get_center(), 0.9, 2, 52, 0.45)])

        self.play(
            s9.animate.move_to([0.0, -1.25, 0]),
            FadeOut(chem_lbl),
            chem_tok.animate.move_to([-1.1, 0.45, 0]),
            proc_tok.animate.move_to([1.35, -0.55, 0]),
            proc_lbl.animate.move_to([3.60, -2.05, 0]),
            FadeIn(d_wo), FadeIn(d_w), FadeIn(lbl_wo), FadeIn(lbl_w),
            FadeIn(base_l), FadeIn(base_r), FadeIn(ex_tag),
            run_time=0.85,
        )
        self.play(
            chem_tok.animate.move_to(d_wo.get_center() + RIGHT * 0.95),
            proc_tok.animate.move_to(d_w.get_center() + LEFT * 0.95 + DOWN * 0.35),
            run_time=0.8,
        )
        # Extra TEAL colonies grow ONLY on "with S9"
        extra_pts = scatter_points(d_w.get_center(), 0.95, 7, 55, 0.40)
        extra_r = VGroup(*[colony_cluster(p, radius=0.18, color=COLONY) for p in extra_pts])
        self.play(
            FadeOut(chem_tok),
            FadeOut(proc_tok),
            LaggedStart(*[GrowFromCenter(c) for c in extra_r], lag_ratio=0.1),
            run_time=1.05,
        )
        self.finish()


# -----------------------------------------------------------------------------
# S05 HIGH SCHOOL — USES (9.65 s)
# -----------------------------------------------------------------------------
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        dish = petri_dish(radius=1.45).move_to([-4.2, -0.45, 0])
        cols = VGroup(*[colony_cluster(p, radius=0.16, color=COLONY) for p in scatter_points(dish.get_center(), 1.0, 9, 61, 0.38)])
        dish_grp = VGroup(dish, cols)
        tag = scope_tag("schematic")
        self.add(dish_grp, tag)

        # Medicine bottle
        def med_bottle():
            b = RoundedRectangle(corner_radius=0.12, width=0.9, height=1.25, stroke_color=TEXT, stroke_width=3, fill_color=CHEM, fill_opacity=0.22)
            c = RoundedRectangle(corner_radius=0.05, width=0.62, height=0.24, stroke_color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.35).next_to(b, UP, buff=0)
            cross_h = Line(LEFT * 0.16, RIGHT * 0.16, color=TEXT, stroke_width=4).move_to(b.get_center())
            cross_v = Line(DOWN * 0.16, UP * 0.16, color=TEXT, stroke_width=4).move_to(b.get_center())
            lbl = T("drug developer", size=24, color=TEXT).next_to(b, DOWN, buff=0.24)
            return VGroup(b, c, cross_h, cross_v, lbl)

        # Dye bottle
        def dye_bottle():
            b = RoundedRectangle(corner_radius=0.2, width=0.9, height=1.2, stroke_color=TEXT, stroke_width=3, fill_color=COLONY, fill_opacity=0.28)
            neck = Rectangle(width=0.36, height=0.26, stroke_color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.18).next_to(b, UP, buff=0)
            cap = RoundedRectangle(corner_radius=0.04, width=0.46, height=0.16, stroke_color=TEXT, stroke_width=2.5, fill_color=GOLD, fill_opacity=0.7).next_to(neck, UP, buff=0)
            lbl = T("cosmetic chemist", size=24, color=TEXT).next_to(b, DOWN, buff=0.24)
            return VGroup(b, neck, cap, lbl)

        # Water-sample jar
        def water_jar():
            b = RoundedRectangle(corner_radius=0.08, width=0.98, height=1.2, stroke_color=TEXT, stroke_width=3, fill_color=CHEM, fill_opacity=0.15)
            water = Rectangle(width=0.86, height=0.68, stroke_width=0, fill_color=CHEM, fill_opacity=0.42).move_to(b.get_bottom() + UP * 0.39)
            lid = RoundedRectangle(corner_radius=0.04, width=1.08, height=0.2, stroke_color=TEXT, stroke_width=2.5, fill_color=STALL, fill_opacity=0.5).next_to(b, UP, buff=0)
            lbl = T("environmental\nscientist", size=24, color=TEXT, line_spacing=0.85).next_to(b, DOWN, buff=0.24)
            return VGroup(b, water, lid, lbl)

        self.at("drug developers")
        o1 = med_bottle().move_to([-1.05, -0.45, 0])
        a1 = Arrow(dish.get_right() + RIGHT * 0.1, o1.get_left() + LEFT * 0.15, buff=0, color=COLONY, stroke_width=3.5)
        self.play(GrowArrow(a1), FadeIn(o1, scale=0.85), run_time=0.65)

        self.at("cosmetic chemists")
        o2 = dye_bottle().move_to([1.95, -0.45, 0])
        self.play(FadeIn(o2, scale=0.85), run_time=0.6)

        self.at("environmental scientists")
        o3 = water_jar().move_to([4.95, -0.45, 0])
        self.play(FadeIn(o3, scale=0.85), run_time=0.65)

        self.wait(0.8)
        self.play(FadeOut(VGroup(a1, o1, o2, o3)), run_time=0.5)
        self.finish()


# -----------------------------------------------------------------------------
# S06 COLLEGE — READOUT (14.775 s)
# -----------------------------------------------------------------------------
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        dish = petri_dish(radius=1.75).move_to([-3.8, -0.55, 0])
        d_lbl = T("untreated", size=28, color=TEXT, weight=BOLD).next_to(dish, UP, buff=0.18)
        haze = VGroup(*[Dot(p, radius=0.04, color=STALL, fill_opacity=0.45) for p in scatter_points(dish.get_center(), 1.45, 22, 70, 0.25)])
        col_pts = scatter_points(dish.get_center(), 1.25, 4, 71, 0.6)
        cols = VGroup(*[colony_cluster(p, radius=0.17, color=COLONY) for p in col_pts])

        cnt = ValueTracker(0)
        c_box = counter("colonies = {:.0f}", cnt, at=[-3.8, -2.85, 0], size=28, color=COLONY)
        tag = scope_tag("schematic")
        self.add(dish, d_lbl, haze, cols, c_box, tag)

        # Hop badge on first spoken words
        self.at("to read the")
        hop_badge(self, badge, 2)

        # Count colonies with ticks
        self.at("count the colonies")
        ticks = VGroup()
        for i, col in enumerate(cols):
            t_mark = T("✓", size=26, color=TEXT, weight=BOLD).next_to(col, UR, buff=0.04)
            ticks.add(t_mark)
            self.play(FadeIn(t_mark, scale=0.7), cnt.animate.set_value(i + 1), run_time=0.42)

        self.at("even untreated bacteria")
        self.play(dish.animate.scale(1.03), rate_func=there_and_back, run_time=0.55)

        # Transform tally into schematic dose-response plot
        self.at("a baseline called background")
        P = Plot(
            box=(-0.4, 5.4, -2.15, 1.55), xr=(0, 3.2), yr=(0, 12),
            xticks=[(0, "0"), (1, "low"), (2, "med"), (3, "high")],
            yticks=[(0, "0"), (4, "4"), (8, "8"), (12, "12")],
            xlabel="dose", ylabel="colonies",
            color=STALL, size=22, label_size=26, stroke=3,
        )
        bg_line = P.hline(4, label="background", color=MUT_FLASH, size=24, dashed=True)
        bg_dot = Dot(P.pt(0, 4), radius=0.11, color=COLONY)
        self.play(Create(P), FadeIn(bg_dot), run_time=0.8)
        self.play(Create(bg_line[0]), FadeIn(bg_line[1]), run_time=0.75)

        # Rise above background step by step
        self.at("arise above background")
        pts_data = [(0, 4), (1, 6.2), (2, 8.8), (3, 11.2)]
        dots = VGroup(bg_dot)
        segs = VGroup()
        for i in range(1, len(pts_data)):
            p0 = P.pt(*pts_data[i - 1])
            p1 = P.pt(*pts_data[i])
            seg = Line(p0, p1, color=COLONY, stroke_width=5)
            dt = Dot(p1, radius=0.12, color=COLONY)
            segs.add(seg)
            dots.add(dt)
            self.play(Create(seg), GrowFromCenter(dt), run_time=0.65)

        self.at("flags")
        ring = Circle(radius=0.28, color=COLONY, stroke_width=3.5).move_to(dots[-1].get_center())
        self.play(Create(ring), run_time=0.55)
        self.finish()


# -----------------------------------------------------------------------------
# S07 COLLEGE — PREDICT (21.50 s)
# -----------------------------------------------------------------------------
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        # Vial dispenses 3 increasing drops briefly at left then slides off
        vial = chem_vial(height=1.9, label="test chemical", label_size=24).move_to([-4.6, 0.2, 0])
        self.play(FadeIn(vial), run_time=0.4)

        self.at("at three doses")
        drops = VGroup(
            Dot([-2.6, 0.0, 0], radius=0.14, color=CHEM),
            Dot([-1.2, 0.0, 0], radius=0.22, color=CHEM),
            Dot([0.3, 0.0, 0], radius=0.31, color=CHEM),
        )
        d_lbls = VGroup(
            T("low", size=24, color=CHEM).next_to(drops[0], DOWN, buff=0.2),
            T("medium", size=24, color=CHEM).next_to(drops[1], DOWN, buff=0.2),
            T("high", size=24, color=CHEM).next_to(drops[2], DOWN, buff=0.2),
        )
        self.play(
            LaggedStart(*[FadeIn(d, shift=DOWN * 0.2) for d in drops], lag_ratio=0.18),
            LaggedStart(*[FadeIn(l) for l in d_lbls], lag_ratio=0.18),
            run_time=0.9,
        )
        self.play(FadeOut(VGroup(vial, drops, d_lbls), shift=LEFT * 1.2), run_time=0.55)

        # Two computed plots fill the frame
        p_bs, p_fs, t_bs, t_fs = ames_plots()
        self.play(Create(p_bs), Create(p_fs), FadeIn(t_bs), FadeIn(t_fs), run_time=0.75)

        # Base-swap without S9
        self.at("base swap without s9")
        bs_bg_line = p_bs.hline(BS_BG, label="background 120", color=MUT_FLASH, size=22, dashed=True)
        bs_no_seg = make_line_seg(p_bs, [0, 1, 2], BS_NO_S9, color=COLONY, width=4, dashed=True)
        bs_no_dots = VGroup(*[Dot(p_bs.pt(i, y), radius=0.08, color=COLONY) for i, y in enumerate(BS_NO_S9)])
        bs_no_lbl = T("without S9", size=22, color=COLONY).move_to(p_bs.pt(1.50, 325))
        self.play(Create(bs_bg_line[0]), FadeIn(bs_bg_line[1]), run_time=0.55)
        self.play(Create(bs_no_seg), FadeIn(bs_no_dots), FadeIn(bs_no_lbl), run_time=0.9)

        # Base-swap with S9 climbing through 240, 480, 950
        self.at("with s9")
        bs_w_lbl = T("with", size=24, color=COLONY, weight=BOLD).move_to(p_bs.pt(0.25, 860))
        s9_tag = T("S9", size=24, color=S9_COL, weight=BOLD).next_to(bs_w_lbl, RIGHT, buff=0.10)
        self.play(FadeIn(bs_w_lbl), FadeIn(s9_tag), run_time=0.45)

        self.at("240")
        d0 = Dot(p_bs.pt(0, 240), radius=0.11, color=COLONY)
        l0 = M("240", size=24, color=COLONY).next_to(d0, UP, buff=0.18)
        self.play(GrowFromCenter(d0), FadeIn(l0), run_time=0.55)

        self.at("480")
        d1 = Dot(p_bs.pt(1, 480), radius=0.11, color=COLONY)
        s01 = Line(p_bs.pt(0, 240), p_bs.pt(1, 480), color=COLONY, stroke_width=5)
        l1 = M("480", size=24, color=COLONY).next_to(d1, UL, buff=0.16)
        self.play(Create(s01), GrowFromCenter(d1), FadeIn(l1), run_time=0.6)

        self.at("950")
        d2 = Dot(p_bs.pt(2, 950), radius=0.11, color=COLONY)
        s12 = Line(p_bs.pt(1, 480), p_bs.pt(2, 950), color=COLONY, stroke_width=5)
        l2 = M("950", size=24, color=COLONY).next_to(d2, LEFT, buff=0.18)
        self.play(Create(s12), GrowFromCenter(d2), FadeIn(l2), run_time=0.6)

        # Frameshift with S9
        self.at("frame shift with s9")
        fs_bg_line = p_fs.hline(FS_BG, label="background 30", color=MUT_FLASH, size=22, dashed=True)
        fs_seg = make_line_seg(p_fs, [0, 1, 2], FS_WITH_S9, color=COLONY, width=5, dashed=False)
        fs_dots = VGroup(*[Dot(p_fs.pt(i, y), radius=0.09, color=COLONY) for i, y in enumerate(FS_WITH_S9)])
        fs_lbl = T("with", size=24, color=COLONY, weight=BOLD).next_to(fs_dots[1], UP, buff=0.45).shift(LEFT * 0.22)
        fs_s9 = T("S9", size=24, color=S9_COL, weight=BOLD).next_to(fs_lbl, RIGHT, buff=0.10)
        self.play(Create(fs_bg_line[0]), FadeIn(fs_bg_line[1]), run_time=0.55)
        self.play(Create(fs_seg), FadeIn(fs_dots), FadeIn(fs_lbl), FadeIn(fs_s9), run_time=0.9)

        # Question above plots
        self.at("what does this show")
        q = T("What does this show?", size=34, color=GOLD, weight=BOLD).move_to([0.3, 2.65, 0])
        self.play(FadeIn(q, shift=DOWN * 0.1), run_time=0.55)
        self.finish()


# -----------------------------------------------------------------------------
# S08 PREDICT PAUSE (4.5 s)
# -----------------------------------------------------------------------------
class S08Pause(NarratedScene):
    def construct(self):
        badge = level_badge(2)
        p_bs, p_fs, t_bs, t_fs = ames_plots()

        bs_bg_line = p_bs.hline(BS_BG, label="background 120", color=MUT_FLASH, size=22, dashed=True)
        bs_no_seg = make_line_seg(p_bs, [0, 1, 2], BS_NO_S9, color=COLONY, width=4, dashed=True)
        bs_no_dots = VGroup(*[Dot(p_bs.pt(i, y), radius=0.08, color=COLONY) for i, y in enumerate(BS_NO_S9)])
        bs_no_lbl = T("without S9", size=22, color=COLONY).move_to(p_bs.pt(1.50, 325))

        bs_w_lbl = T("with", size=24, color=COLONY, weight=BOLD).move_to(p_bs.pt(0.25, 860))
        s9_tag = T("S9", size=24, color=S9_COL, weight=BOLD).next_to(bs_w_lbl, RIGHT, buff=0.10)
        bs_w_seg = make_line_seg(p_bs, [0, 1, 2], BS_WITH_S9, color=COLONY, width=5, dashed=False)
        bs_w_dots = VGroup(*[Dot(p_bs.pt(i, y), radius=0.11, color=COLONY) for i, y in enumerate(BS_WITH_S9)])
        l0 = M("240", size=24, color=COLONY).next_to(bs_w_dots[0], UP, buff=0.18)
        l1 = M("480", size=24, color=COLONY).next_to(bs_w_dots[1], UL, buff=0.16)
        l2 = M("950", size=24, color=COLONY).next_to(bs_w_dots[2], LEFT, buff=0.18)

        fs_bg_line = p_fs.hline(FS_BG, label="background 30", color=MUT_FLASH, size=22, dashed=True)
        fs_seg = make_line_seg(p_fs, [0, 1, 2], FS_WITH_S9, color=COLONY, width=5, dashed=False)
        fs_dots = VGroup(*[Dot(p_fs.pt(i, y), radius=0.09, color=COLONY) for i, y in enumerate(FS_WITH_S9)])
        fs_lbl = T("with", size=24, color=COLONY, weight=BOLD).next_to(fs_dots[1], UP, buff=0.45).shift(LEFT * 0.22)
        fs_s9 = T("S9", size=24, color=S9_COL, weight=BOLD).next_to(fs_lbl, RIGHT, buff=0.10)

        q = T("What does this show?", size=34, color=GOLD, weight=BOLD).move_to([0.3, 2.65, 0])

        self.add(
            badge, p_bs, p_fs, t_bs, t_fs,
            bs_bg_line, bs_no_seg, bs_no_dots, bs_no_lbl,
            bs_w_lbl, s9_tag, bs_w_seg, bs_w_dots, l0, l1, l2,
            fs_bg_line, fs_seg, fs_dots, fs_lbl, fs_s9,
            q,
        )
        ring, run = countdown(4.5, center=(6.0, -3.0, 0), radius=0.38, color=GOLD)
        self.add(ring)
        self.play(run)
        self.finish()


# -----------------------------------------------------------------------------
# S09 COLLEGE — ANSWER (19.40 s)
# -----------------------------------------------------------------------------
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        p_bs, p_fs, t_bs, t_fs = ames_plots()

        bs_bg_line = p_bs.hline(BS_BG, label="background 120", color=MUT_FLASH, size=22, dashed=True)
        bs_no_seg = make_line_seg(p_bs, [0, 1, 2], BS_NO_S9, color=COLONY, width=4, dashed=True)
        bs_no_dots = VGroup(*[Dot(p_bs.pt(i, y), radius=0.08, color=COLONY) for i, y in enumerate(BS_NO_S9)])
        bs_no_lbl = T("without S9", size=22, color=COLONY).move_to(p_bs.pt(1.50, 325))

        bs_w_lbl = T("with", size=24, color=COLONY, weight=BOLD).move_to(p_bs.pt(0.25, 860))
        s9_tag = T("S9", size=24, color=S9_COL, weight=BOLD).next_to(bs_w_lbl, RIGHT, buff=0.10)
        bs_w_seg = make_line_seg(p_bs, [0, 1, 2], BS_WITH_S9, color=COLONY, width=5, dashed=False)
        bs_w_dots = VGroup(*[Dot(p_bs.pt(i, y), radius=0.11, color=COLONY) for i, y in enumerate(BS_WITH_S9)])

        fs_bg_line = p_fs.hline(FS_BG, label="background 30", color=MUT_FLASH, size=22, dashed=True)
        fs_seg = make_line_seg(p_fs, [0, 1, 2], FS_WITH_S9, color=COLONY, width=5, dashed=False)
        fs_dots = VGroup(*[Dot(p_fs.pt(i, y), radius=0.09, color=COLONY) for i, y in enumerate(FS_WITH_S9)])
        fs_lbl = T("with", size=24, color=COLONY, weight=BOLD).next_to(fs_dots[1], UP, buff=0.45).shift(LEFT * 0.22)
        fs_s9 = T("S9", size=24, color=S9_COL, weight=BOLD).next_to(fs_lbl, RIGHT, buff=0.10)

        self.add(
            badge, p_bs, p_fs, t_bs, t_fs,
            bs_bg_line, bs_no_seg, bs_no_dots, bs_no_lbl,
            bs_w_lbl, s9_tag, bs_w_seg, bs_w_dots,
            fs_bg_line, fs_seg, fs_dots, fs_lbl, fs_s9,
        )

        self.at("divide each count")
        formula = M("colonies ÷ background", size=30, color=GOLD).move_to([0.3, 2.65, 0])
        self.play(FadeIn(formula), run_time=0.6)

        self.at("240 over 120")
        r0 = M("240 ÷ 120 = 2×", size=22, color=COLONY).move_to(p_bs.pt(2.42, 300), aligned_edge=RIGHT)
        self.play(
            bs_no_lbl.animate.move_to(p_bs.pt(0.45, 58)),
            FadeIn(r0),
            bs_w_dots[0].animate.scale(1.3),
            rate_func=smooth, run_time=0.55,
        )

        self.at("480 is 4")
        r1 = M("480 ÷ 120 = 4×", size=22, color=COLONY).move_to(p_bs.pt(2.42, 415), aligned_edge=RIGHT)
        self.play(FadeIn(r1), bs_w_dots[1].animate.scale(1.3), rate_func=smooth, run_time=0.55)

        self.at("950 is about 8")
        r2 = M("950 ÷ 120 ≈ 8×", size=22, color=COLONY).move_to(p_bs.pt(0.92, 955))
        self.play(FadeOut(VGroup(bs_w_lbl, s9_tag)), FadeIn(r2), bs_w_dots[2].animate.scale(1.3), rate_func=smooth, run_time=0.55)

        self.at("only base swap")
        nb_bs = T("near background", size=22, color=MUT_FLASH).move_to(p_bs.pt(1.15, 290))
        nb_fs = T("near background", size=22, color=MUT_FLASH).move_to(p_fs.pt(1.15, 360))
        self.play(
            FadeOut(VGroup(formula, r0, r1, r2)),
            bs_w_seg.animate.set_stroke(width=9),
            FadeIn(nb_bs),
            FadeIn(nb_fs),
            run_time=0.7,
        )
        self.play(bs_w_seg.animate.set_stroke(width=5), run_time=0.45)

        # Schematic S9 inset
        self.at("so liver enzymes")
        inset_bg = RoundedRectangle(
            corner_radius=0.18, width=5.6, height=2.6,
            stroke_color=STALL, stroke_width=2.5, fill_color=BG, fill_opacity=0.95,
        ).move_to([3.05, -0.35, 0])
        in_tok = Circle(radius=0.22, stroke_color=CHEM, stroke_width=3.5, fill_color=CHEM, fill_opacity=0.25).move_to([0.95, -0.20, 0])
        in_s9 = s9_vial(height=0.85, label="S9", label_size=22).move_to([2.35, -0.25, 0])
        in_proc = Square(side_length=0.38, stroke_color=CHEM, stroke_width=3.5, fill_color=CHEM, fill_opacity=0.25).rotate(PI / 4).move_to([3.60, -0.20, 0])
        in_dish = petri_dish(radius=0.72).move_to([4.90, -0.20, 0])
        in_cols = VGroup(*[colony_cluster(p, radius=0.10, color=COLONY) for p in scatter_points(in_dish.get_center(), 0.48, 7, 91, 0.24)])
        in_lbl_p = T("processed chemical", size=22, color=CHEM).move_to([3.05, -1.28, 0])
        in_tag = T("base-swap mutagen after S9", size=22, color=COLONY).next_to(inset_bg, DOWN, buff=0.22)
        in_sc = scope_tag("schematic")

        self.play(
            FadeOut(VGroup(nb_bs, nb_fs, fs_lbl, fs_s9, fs_bg_line, fs_seg, fs_dots, p_fs, t_fs)),
            FadeIn(inset_bg),
            FadeIn(in_tok),
            FadeIn(in_s9),
            FadeIn(in_dish),
            FadeIn(in_sc),
            run_time=0.55,
        )
        self.play(
            in_tok.animate.move_to(in_s9.get_left() + LEFT * 0.14),
            run_time=0.55,
        )
        self.play(
            ReplacementTransform(in_tok, in_proc),
            FadeIn(in_lbl_p),
            run_time=0.55,
        )
        self.play(
            LaggedStart(*[GrowFromCenter(c) for c in in_cols], lag_ratio=0.08),
            FadeIn(in_tag),
            run_time=0.85,
        )
        self.finish()


# -----------------------------------------------------------------------------
# S10 GRADUATE — CONTROLS (20.375 s)
# -----------------------------------------------------------------------------
class S10GradControls(SpokenScene):
    def construct(self):
        # Starts on College so Hex hops to Graduate on "what could fool"
        badge = level_badge(2)
        self.add(badge)

        vial = chem_vial(height=1.35, label="", show_label=False).move_to([-5.75, -2.2, 0])
        tag = scope_tag("schematic")
        self.add(vial, tag)

        self.at("what could fool")
        hop_badge(self, badge, 3)

        xs = [-4.4, -2.15, 0.1, 2.35, 4.6]
        cy = -0.25
        rad = 0.72

        # 1. Untreated control (sparse TEAL at background)
        self.at("a dish without")
        d1 = petri_dish(radius=rad).move_to([xs[0], cy, 0])
        c1 = VGroup(*[colony_cluster(p, radius=0.085, color=COLONY) for p in scatter_points(d1.get_center(), 0.50, 3, 101, 0.28)])
        l1 = T("untreated", size=22, color=TEXT).next_to(d1, UP, buff=0.18)
        b1 = T("background", size=22, color=MUT_FLASH).next_to(d1, DOWN, buff=0.22)
        self.play(FadeIn(d1), FadeIn(c1), FadeIn(l1), FadeIn(b1), run_time=0.75)

        # 2. Contamination (extra colonies with RED outlines)
        self.at("extra colonies")
        d2 = petri_dish(radius=rad).move_to([xs[1], cy, 0])
        c2 = VGroup(*[colony_cluster(p, radius=0.09, color=COLONY, outline_color=WARN) for p in scatter_points(d2.get_center(), 0.52, 12, 102, 0.21)])
        l2 = T("untreated", size=22, color=TEXT).next_to(d2, UP, buff=0.18)
        b2 = T("contamination?", size=22, color=WARN, weight=BOLD).next_to(d2, DOWN, buff=0.22)
        self.play(FadeIn(d2), FadeIn(l2), LaggedStart(*[GrowFromCenter(c) for c in c2], lag_ratio=0.04), FadeIn(b2), run_time=1.15)

        # 3. Known mutagen (grows extra TEAL colonies)
        self.at("a known mutagen")
        d3 = petri_dish(radius=rad).move_to([xs[2], cy, 0])
        c3 = VGroup(*[colony_cluster(p, radius=0.09, color=COLONY) for p in scatter_points(d3.get_center(), 0.52, 13, 103, 0.21)])
        l3 = T("known mutagen", size=22, color=TEXT).next_to(d3, UP, buff=0.18)
        self.play(FadeIn(d3), FadeIn(l3), LaggedStart(*[GrowFromCenter(c) for c in c3], lag_ratio=0.04), run_time=1.0)

        self.at("showing the bacteria")
        b3 = T("bacteria\nrespond", size=22, color=COLONY, line_spacing=0.85).next_to(d3, DOWN, buff=0.22)
        self.play(FadeIn(b3), run_time=0.5)

        # 4. Needs S9 (beside ORANGE S9 vial, grows extra TEAL colonies)
        self.at("one needing s9")
        d4 = petri_dish(radius=rad).move_to([xs[3], cy, 0])
        c4 = VGroup(*[colony_cluster(p, radius=0.09, color=COLONY) for p in scatter_points(d4.get_center(), 0.52, 12, 104, 0.21)])
        l4 = T("needs S9", size=22, color=TEXT).next_to(d4, UP, buff=0.18)
        mini_s9 = s9_vial(height=0.72, label="", label_size=22).move_to([xs[3], cy - rad - 1.35, 0])
        b4 = T("enzymes\nwork", size=22, color=COLONY, line_spacing=0.85).next_to(d4, DOWN, buff=0.22)
        self.play(FadeIn(d4), FadeIn(l4), FadeIn(mini_s9), LaggedStart(*[GrowFromCenter(c) for c in c4], lag_ratio=0.04), FadeIn(b4), run_time=1.15)

        # 5. Failed run (separate known-mutagen dish sitting flat at background)
        self.at("if these stay flat")
        d5 = petri_dish(radius=rad).move_to([xs[4], cy, 0])
        c5 = VGroup(*[colony_cluster(p, radius=0.085, color=COLONY) for p in scatter_points(d5.get_center(), 0.48, 2, 105, 0.32)])
        l5 = T("known mutagen", size=22, color=TEXT).next_to(d5, UP, buff=0.18)
        b5 = T("run failed", size=22, color=WARN, weight=BOLD).next_to(d5, DOWN, buff=0.22)
        self.play(FadeIn(d5), FadeIn(c5), FadeIn(l5), FadeIn(b5), run_time=0.85)
        self.finish()


# -----------------------------------------------------------------------------
# S11 GRADUATE — LIMITS (21.60 s)
# -----------------------------------------------------------------------------
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        tag = scope_tag("schematic")
        self.add(tag)

        # Left: positive dish + vial
        vial = chem_vial(height=1.8, label="", show_label=False).move_to([-4.95, 0.55, 0])
        d_pos = petri_dish(radius=1.35).move_to([-2.75, 0.55, 0])
        c_pos = VGroup(*[colony_cluster(p, radius=0.13, color=COLONY) for p in scatter_points(d_pos.get_center(), 0.95, 16, 111, 0.30)])
        l_pos = T("bacterial mutation detected", size=24, color=COLONY, weight=BOLD).next_to(d_pos, UP, buff=0.22)

        self.at("even clean controls")
        self.play(FadeIn(vial), FadeIn(d_pos), run_time=0.65)

        self.at("our positive shows")
        self.play(LaggedStart(*[GrowFromCenter(c) for c in c_pos], lag_ratio=0.05), FadeIn(l_pos), run_time=1.05)

        self.at("rat liver enzymes")
        s9_tag = chip("rat-liver S9", color=S9_COL, size=24, pad=0.14).next_to(d_pos, DOWN, buff=0.2)
        self.play(FadeIn(s9_tag), run_time=0.55)

        # Neutral human cancer risk label (NO arrow, nothing crossed out)
        self.at("cannot measure cancer risk")
        risk_lbl = chip("human cancer risk: unknown", color=MUT_FLASH, size=24, pad=0.16).next_to(s9_tag, DOWN, buff=0.24)
        self.play(FadeIn(risk_lbl), run_time=0.65)

        # Right: negative dish
        self.at("a negative never")
        d_neg = petri_dish(radius=1.35).move_to([3.0, 0.55, 0])
        c_neg = VGroup(*[colony_cluster(p, radius=0.11, color=COLONY) for p in scatter_points(d_neg.get_center(), 0.85, 3, 112, 0.45)])
        l_neg = T("negative", size=28, color=TEXT, weight=BOLD).next_to(d_neg, UP, buff=0.22)
        safe_lbl = chip("safety: unknown", color=MUT_FLASH, size=24, pad=0.16).next_to(d_neg, DOWN, buff=0.2)
        self.play(FadeIn(d_neg), FadeIn(c_neg), FadeIn(l_neg), FadeIn(safe_lbl), run_time=0.95)

        # Last sentence: two neutral TEXT chips
        self.at("without mutating dna")
        ch1 = chip("no DNA mutation needed", color=MUT_FLASH, size=24, pad=0.14).next_to(safe_lbl, DOWN, buff=0.20)
        self.play(FadeIn(ch1), run_time=0.6)

        self.at("processes bacteria lack")
        ch2 = chip("processes bacteria lack", color=MUT_FLASH, size=24, pad=0.14).next_to(ch1, DOWN, buff=0.18)
        self.play(FadeIn(ch2), run_time=0.6)
        self.finish()


# -----------------------------------------------------------------------------
# S12 GRADUATE — ENABLED (9.10 s)
# -----------------------------------------------------------------------------
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        dish = petri_dish(radius=1.35).move_to([-4.6, -0.45, 0])
        cols = VGroup(*[colony_cluster(p, radius=0.14, color=COLONY) for p in scatter_points(dish.get_center(), 0.92, 9, 121, 0.35)])
        tag = scope_tag("schematic")
        self.add(dish, cols, tag)

        # 1. Stopwatch beside small dish ('faster screening')
        self.at("sped chemical screening")
        sw_c = np.array([-1.45, -0.2, 0])
        sw_face = Circle(radius=0.52, stroke_color=TEXT, stroke_width=3.5, fill_color=STALL, fill_opacity=0.12).move_to(sw_c)
        sw_top = Rectangle(width=0.22, height=0.14, stroke_color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.5).next_to(sw_face, UP, buff=0)
        sw_hand = Line(sw_c, sw_c + UP * 0.36, color=GOLD, stroke_width=4)
        d_sm1 = petri_dish(radius=0.38).move_to([-0.35, -0.2, 0])
        c_sm1 = VGroup(*[Dot(p, radius=0.055, color=COLONY) for p in scatter_points(d_sm1.get_center(), 0.25, 5, 122, 0.14)])
        l1 = T("faster screening", size=24, color=TEXT).move_to([-0.9, -1.25, 0])
        a1 = Arrow(dish.get_right() + RIGHT * 0.08, sw_face.get_left() + LEFT * 0.1, buff=0, color=COLONY, stroke_width=3)
        self.play(GrowArrow(a1), FadeIn(VGroup(sw_face, sw_top, sw_hand, d_sm1, c_sm1, l1)), run_time=0.55)
        self.play(Rotate(sw_hand, angle=-PI * 0.85, about_point=sw_c), run_time=0.75, rate_func=smooth)

        # 2. Hazard-tagged vial beside dish ('many carcinogens mutate bacteria')
        self.at("many carcinogens")
        hv = RoundedRectangle(corner_radius=0.08, width=0.58, height=0.88, stroke_color=WARN, stroke_width=3, fill_color=WARN, fill_opacity=0.18).move_to([1.3, -0.2, 0])
        h_lbl = T("!", size=32, color=WARN, weight=BOLD).move_to(hv.get_center())
        d_sm2 = petri_dish(radius=0.45).move_to([2.4, -0.2, 0])
        c_sm2 = VGroup(*[Dot(p, radius=0.06, color=COLONY) for p in scatter_points(d_sm2.get_center(), 0.30, 7, 123, 0.15)])
        l2 = T("many carcinogens\nmutate bacteria", size=22, color=TEXT, line_spacing=0.85).move_to([1.85, -1.35, 0])
        self.play(FadeIn(VGroup(hv, h_lbl, d_sm2, c_sm2, l2), scale=0.85), run_time=0.65)

        # 3. Dye bottle beside skillet ('hair dyes & cooked beef')
        self.at("hair dyes")
        db = RoundedRectangle(corner_radius=0.14, width=0.56, height=0.82, stroke_color=TEXT, stroke_width=3, fill_color=COLONY, fill_opacity=0.28).move_to([4.15, -0.2, 0])
        dc = RoundedRectangle(corner_radius=0.03, width=0.34, height=0.16, stroke_color=TEXT, stroke_width=2, fill_color=GOLD, fill_opacity=0.6).next_to(db, UP, buff=0)
        l3 = T("hair dyes &\ncooked beef", size=22, color=TEXT, line_spacing=0.85).move_to([4.85, -1.35, 0])
        self.play(FadeIn(VGroup(db, dc, l3), scale=0.85), run_time=0.5)

        self.at("cooked beef")
        pan = Circle(radius=0.46, stroke_color=TEXT, stroke_width=3.5, fill_color=STALL, fill_opacity=0.35).move_to([5.35, -0.2, 0])
        handle = Line(pan.get_right(), pan.get_right() + RIGHT * 0.45 + UP * 0.18, color=TEXT, stroke_width=6)
        self.play(FadeIn(VGroup(pan, handle), scale=0.85), run_time=0.5)

        self.wait(0.45)
        self.play(FadeOut(VGroup(a1, sw_face, sw_top, sw_hand, d_sm1, c_sm1, l1, hv, h_lbl, d_sm2, c_sm2, l2, db, dc, l3, pan, handle)), run_time=0.45)
        self.finish()


# -----------------------------------------------------------------------------
# S13 CLOSE (7.15 s) — Badge expands into full HopLadder
# -----------------------------------------------------------------------------
class S13Close(SpokenScene):
    def construct(self):
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3, x=-5.65, y_bottom=-2.45, spacing=1.28, text_w=6.6,
            hex_h=0.68, level_size=22, title_size=22, note_size=22,
        )
        # Right-side summary visual: BLUE vial + with-S9 dish + small schematic plot
        vial = chem_vial(height=1.65, label="", show_label=False).move_to([2.4, 0.75, 0])
        dish = petri_dish(radius=1.15).move_to([4.5, 0.75, 0])
        cols = VGroup(*[colony_cluster(p, radius=0.12, color=COLONY) for p in scatter_points(dish.get_center(), 0.80, 11, 131, 0.30)])
        p_sm = Plot(
            box=(1.9, 5.4, -2.55, -0.85), xr=(0, 3), yr=(0, 10),
            xticks=(), yticks=(), xlabel="dose", ylabel="colonies",
            color=STALL, size=22, label_size=22, stroke=2.5,
        )
        bg_sm = p_sm.hline(2.2, label="background", color=MUT_FLASH, size=22, dashed=True)
        curve_sm = make_line_seg(p_sm, [0, 1, 2, 3], [2.2, 3.8, 6.2, 9.2], color=COLONY, width=4.5)
        tag = scope_tag("schematic")

        # Start from mini badge and expand smoothly into full HopLadder
        mini = level_badge(3)
        self.add(mini, vial, dish, cols, p_sm, bg_sm, curve_sm, tag)
        self.play(ReplacementTransform(mini, lad), run_time=0.65)

        outlines = []
        # Exact single-word cues from TASK.md
        self.at("the")
        g0 = lad.fill(0, "Some mutations restore bacterial growth")
        o0 = lad.outline(0, color=COLONY)
        outlines.append(o0)
        self.play(FadeIn(g0), Create(o0), run_time=0.45)

        self.at("test")
        g1 = lad.fill(1, "Bacterial types, with or without S9")
        o1 = lad.outline(1, color=COLONY)
        outlines.append(o1)
        self.play(FadeIn(g1), Create(o1), run_time=0.45)

        self.at("bacterial")
        g2 = lad.fill(2, "Compare colonies to background")
        o2 = lad.outline(2, color=COLONY)
        outlines.append(o2)
        self.play(FadeIn(g2), Create(o2), run_time=0.45)

        self.at("when")
        g3 = lad.fill(3, "Controls check results, risk remains unknown")
        o3 = lad.outline(3, color=COLONY)
        outlines.append(o3)
        self.play(FadeIn(g3), Create(o3), run_time=0.45)

        self.wait(0.8)
        self.play(FadeOut(VGroup(*outlines)), run_time=0.55)
        self.finish()


# -----------------------------------------------------------------------------
# S14 END CARD (3.5 s)
# -----------------------------------------------------------------------------
class S14End(EndCard):
    LINE = "The Ames test flags a bacterial mutagen\nwhen treated dishes grow more colonies than background."
