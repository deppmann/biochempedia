# ==============================================================================
# COLOUR MAP (one concept = one colour, kept identical across all 16 scenes)
#   CELL_FILL / CELL_STROKE : #253041 / #6E819A  dark-slate schematic cells
#   GRAY_GENE               : #A8B3C2            unlabelled RNA, cDNA, closed bags,
#                                                unidentified marbles, empty DNA ring,
#                                                neutral protein, gray dash (no response)
#   CORAL                   : #FF6B6B            test symbol / stimulus applied to dishes
#   GOLD                    : #D4A843            positive measured result check badge,
#                                                positive magnet hit, ladder current rung
#   TEAL                    : #3FB8C0            identified single winning gene / protein
#   PURPLE                  : #A78BFA            possible backup gene route (s10)
#   BLUE                    : #60A5FA            required partner gene ribbon (s12)
#   ORANGE                  : #FB923C            resident host protein in test cell (s12)
#   GREEN                   : #4ADE80            control "expected" check mark (s11)
#   RED                     : #EF4444            control "possible failure" warning (s11)
#   TEXT / BG               : house palette from bp_style
#
# ONE WORLD CARRIED:
#   Schematic petri dishes of rounded dark-slate cells tested by a CORAL drop,
#   compared with a GOLD check (pass) or GRAY dash (fail), fed by GRAY gene pools
#   in vertical stock tubes that narrow until a single TEAL gene passes.
#   Top-left corner carries the mini HopLadder level badge (scenes 02..14).
#   Top-right corner stays empty for the site's Hex mark.
#
# SCENE PLAN (what changes on screen and what computes it):
#   s00_g7_hook       : CORAL test drops onto 2 dishes; left gets GOLD check, right dash;
#                       zoom into a cell of passing dish; 28 GRAY ribbons swirl on seeded
#                       orbits (rng(11)) while a '?' spotlight sweeps across them.
#   s01_title         : Standard TitleCard (LESSON="Methods Library").
#   s02_g7_analogy    : Horseshoe magnet sweeps 10 closed bags (x100), splits winner (rng(3))
#                       into 10 bags (x10), splits winner into 10 marbles; winner turns TEAL;
#                       computed counter runs 0 -> 30 tests (10+10+10=30 vs crossed-out 1,000).
#   s03_hs_cdna       : Hex hops G7 -> High school. Passing dish slides left. 6 RNA ribbons
#                       in enlarged cell each spawn a sturdier double-strand GRAY cDNA copy,
#                       then all cDNA ribbons flow along arcs into 3 saved 'Pools' tubes.
#   s04_hs_express    : Single test-cell dish fails CORAL test; expands to 3 dishes fed by
#                       saved stock tubes; cell inset shows DNA -> RNA -> round protein;
#                       retest lights dish 2 GOLD, linked back to saved stock tube 2.
#   s05_hs_sib        : Saved stock tube 2 ('Positive pool') splits into 3 sibling tubes
#                       pouring into 3 fresh dishes; winner splits rapidly into 3 single-ribbon
#                       tubes; only the single winning ribbon turns TEAL on its GOLD check.
#   s06_hs_uses       : Three clause-timed icons pop in and clear: membrane receptor
#                       (neuroscientist), pill+dish (drug researcher), transporter passing
#                       hexagons (physiologist).
#   s07_col_readout   : Hex hops HS -> College. 'no pool' (dash) vs 'pool' (GOLD check) with
#                       '!='. Zoom into pool tube: 1 outlined GRAY ribbon among many while
#                       check shrinks/pales ('may be faint'). Retest TEAL single gene -> full GOLD.
#   s08_col_predict   : Split stage: before->after test-cell pair with TEAL 'gene added' arrow
#                       vs 'Original cells unchanged' with GOLD check; '?' + question card.
#   s09_pause         : PredictPause holding the exact split stage and question for 4.5 s
#                       with subtle shimmer on '?' only.
#   s10_col_answer    : 'No' replaces '?'. 'sufficient (in test cells)' under left pair.
#                       'Possible backup' inset: TEAL fades gray while PURPLE pulse keeps GOLD.
#                       Two original dishes: 'gene removed' vs 'gene present', both '?'.
#   s11_grad_controls : Hex hops College -> Graduate. Two control panels, each shown as a
#                       clean reset: no-gene (dash+GREEN expected | GOLD+RED background) and
#                       original cells (GOLD+GREEN expected | dash+RED unreliable).
#   s12_grad_limits   : Beat 1: GRAY+BLUE partner pool passes; split separates them -> both
#                       dishes dash. Beat 2: zoomed cell where TEAL added protein switches on
#                       ORANGE host protein -> GOLD check.
#   s13_grad_enabled  : Three clause-timed icons pop in and clear: thermometer+channel
#                       (heat & cold channels), receptor+cue (nerve-guidance receptors),
#                       vial of RNA (embryo-shaping signals).
#   s14_close         : Passing hook dish & retested single-gene dish at right. Corner badge
#                       grows into full HopLadder at left; 4 rungs fill on cues.
#   s15_end           : Standard EndCard with take-home LINE word for word.
# ==============================================================================
import numpy as np
from bp_parts import *
from bp_ladder import HopLadder

# Film colour constants
CELL_FILL = "#253041"
CELL_STROKE = "#6E819A"
GRAY_GENE = "#A8B3C2"
CORAL = "#FF6B6B"
PURPLE = "#A78BFA"
BLUE_PARTNER = "#60A5FA"
ORANGE_HOST = "#FB923C"
GREEN_OK = "#4ADE80"
RED_WARN = "#EF4444"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Test groups, split the winner",
    "Test gene pools in other cells",
    "Test what one gene supplies",
    "Check controls and screen limits",
]


# ==============================================================================
# LEVEL BADGE (mini HopLadder, top-left safe box x in [-6.3, -3.6], y in [1.7, 3.5])
# ==============================================================================
def level_badge(level_index):
    """Build the corner mini ladder badge inside x [-6.3, -3.6], y [1.7, 3.5]."""
    bx, by_bot, sp, half = -5.78, 1.88, 0.44, 0.24
    top = by_bot + 3 * sp
    rails = VGroup(*[
        Line([bx + s * half, by_bot - 0.12, 0], [bx + s * half, top + 0.16, 0],
             color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([bx - half, by_bot + i * sp, 0], [bx + half, by_bot + i * sp, 0],
             color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold_y = by_bot + level_index * sp
    gold_rung = Line([bx - half * 0.85, gold_y, 0], [bx + half * 0.85, gold_y, 0],
                     color=GOLD, stroke_width=5.0)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.36)
    hx.move_to([bx, gold_y + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    lbl = T(LEVEL_NAMES[level_index], size=28, color=GOLD, weight=BOLD)
    # Fit strictly inside [-6.3, -3.6]
    max_lw = 1.85
    if lbl.width > max_lw:
        lbl.scale(max_lw / lbl.width)
    lbl.move_to([bx + half + 0.16, 2.55, 0], aligned_edge=LEFT)
    lbl.layout_ok = True

    g = VGroup(rails, rungs, gold_rung, hx, lbl)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_rung
    g.hex = hx
    g.label = lbl
    g.bx = bx
    g.by_bot = by_bot
    g.sp = sp
    g.half = half
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hop Hex up one rung, move gold rung, swap level name, pulse badge once."""
    old_lbl = badge.label
    new_y = badge.by_bot + new_level * badge.sp
    new_hex_pos = np.array([badge.bx, new_y + badge.hex.height / 2 + 0.03, 0])
    new_lbl = T(LEVEL_NAMES[new_level], size=28, color=GOLD, weight=BOLD)
    max_lw = 1.85
    if new_lbl.width > max_lw:
        new_lbl.scale(max_lw / new_lbl.width)
    new_lbl.move_to([badge.bx + badge.half + 0.16, 2.55, 0], aligned_edge=LEFT)
    new_lbl.layout_ok = True

    badge.remove(old_lbl)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(new_hex_pos),
        badge.gold.animate.move_to([badge.bx, new_y, 0]),
        FadeOut(old_lbl, run_time=run_time * 0.42),
        run_time=run_time * 0.55,
        rate_func=smooth,
    )
    scene.remove(old_lbl)
    scene.play(FadeIn(new_lbl), run_time=run_time * 0.45)
    badge.add(new_lbl)
    badge.label = new_lbl
    scene.play(
        badge.animate.scale(1.14),
        rate_func=there_and_back,
        run_time=0.22,
    )


# ==============================================================================
# SHARED DRAWING HELPERS (schematic biology, zero molecular structures)
# ==============================================================================
def make_dish(radius=1.45, n_cells=9, seed=7, cell_r=0.26, center=ORIGIN):
    """Schematic petri dish with rounded dark-slate cells from a fixed seed."""
    rng = np.random.default_rng(seed)
    outer = Circle(radius=radius, color=CELL_STROKE, stroke_width=3.5,
                   fill_color="#141C28", fill_opacity=0.9)
    rim = Circle(radius=radius - 0.09, color=CELL_STROKE, stroke_width=1.2).set_opacity(0.45)
    cells = VGroup()
    pts = []
    if n_cells > 0:
        pts.append(np.array([0.0, 0.0, 0.0]))
        attempts = 0
        while len(pts) < n_cells and attempts < 400:
            attempts += 1
            ang = rng.uniform(0, TAU)
            rr = rng.uniform(0.32, 0.68) * radius
            p = np.array([rr * np.cos(ang), rr * np.sin(ang), 0.0])
            if all(np.linalg.norm(p - q) > cell_r * 1.95 for q in pts):
                pts.append(p)
        for p in pts:
            w = cell_r * rng.uniform(1.85, 2.25)
            h = cell_r * rng.uniform(1.55, 1.95)
            c = Ellipse(width=w, height=h, fill_color=CELL_FILL, fill_opacity=0.95,
                        stroke_color=CELL_STROKE, stroke_width=2.0).rotate(rng.uniform(0, PI))
            c.move_to(p)
            cells.add(c)
    g = VGroup(outer, rim, cells).move_to(center)
    g.outer = outer
    g.rim = rim
    g.cells = cells
    return g


def make_test_drop(size=0.52):
    """Small coral lightning-drop icon representing the test applied to a dish."""
    drop = Polygon(
        [0, 0.55, 0], [0.34, 0.05, 0], [0.24, -0.32, 0],
        [0, -0.45, 0], [-0.24, -0.32, 0], [-0.34, 0.05, 0],
        color=CORAL, stroke_width=2.0, fill_color=CORAL, fill_opacity=0.88,
    )
    drop.round_corners(0.14)
    bolt = VMobject(color=BG, stroke_width=3.2)
    bolt.set_points_as_corners([
        [0.05, 0.25, 0], [-0.10, 0.0, 0], [0.06, 0.0, 0], [-0.07, -0.25, 0]
    ])
    g = VGroup(drop, bolt)
    g.scale(size / g.height)
    return g


def make_gold_check(radius=0.34, opacity=1.0):
    """Gold check badge: the film's one sign of a positive measured result."""
    ring = Circle(radius=radius, stroke_color=GOLD, stroke_width=3.4, stroke_opacity=opacity,
                  fill_color=GOLD, fill_opacity=0.18 * opacity)
    tick = VMobject(stroke_color=GOLD, stroke_width=max(3.2, 13.0 * radius), stroke_opacity=opacity,
                    fill_opacity=0.0)
    tick.set_points_as_corners([
        [-0.44 * radius, 0.02 * radius, 0],
        [-0.12 * radius, -0.32 * radius, 0],
        [0.46 * radius, 0.32 * radius, 0],
    ])
    tick.set_cap_style(CapStyleType.ROUND)
    tick.joint_type = LineJointType.ROUND
    g = VGroup(ring, tick)
    g.ring = ring
    g.tick = tick
    g.layout_ok = True
    return g


def make_green_check(radius=0.26, opacity=1.0):
    """Green check for expected control outcome."""
    ring = Circle(radius=radius, stroke_color=GREEN_OK, stroke_width=3.0, stroke_opacity=opacity,
                  fill_color=GREEN_OK, fill_opacity=0.18 * opacity)
    tick = VMobject(stroke_color=GREEN_OK, stroke_width=max(2.8, 12.0 * radius), stroke_opacity=opacity,
                    fill_opacity=0.0)
    tick.set_points_as_corners([
        [-0.44 * radius, 0.02 * radius, 0],
        [-0.12 * radius, -0.32 * radius, 0],
        [0.46 * radius, 0.32 * radius, 0],
    ])
    tick.set_cap_style(CapStyleType.ROUND)
    tick.joint_type = LineJointType.ROUND
    g = VGroup(ring, tick)
    g.layout_ok = True
    return g


def make_gray_dash(width=0.52):
    """Plain gray dash: no response."""
    d = Line(LEFT * width / 2, RIGHT * width / 2, color=GRAY_GENE, stroke_width=5.5)
    d.set_cap_style(CapStyleType.ROUND)
    d.layout_ok = True
    return d


def make_warning_tri(radius=0.28):
    """Red warning triangle for possible control failure."""
    tri = RegularPolygon(n=3, radius=radius, color=RED_WARN, stroke_width=3.0,
                         fill_color=RED_WARN, fill_opacity=0.20)
    bar = Line([0, radius * 0.35, 0], [0, -radius * 0.08, 0], color=RED_WARN, stroke_width=3.2)
    dot = Dot([0, -radius * 0.25, 0], radius=radius * 0.09, color=RED_WARN)
    bar.set_cap_style(CapStyleType.ROUND)
    g = VGroup(tri, bar, dot)
    g.layout_ok = True
    return g


def make_ribbon(length=0.55, color=GRAY_GENE, double=False, stroke_width=3.0, amp=0.065, phase=0.0):
    """Short schematic ribbon (single-strand RNA or sturdier double-strand DNA/cDNA). No molecules."""
    xs = np.linspace(-length / 2, length / 2, 18)
    ys = amp * np.sin(2.5 * np.pi * (xs / length) + phase)
    s1 = VMobject(color=color, stroke_width=stroke_width)
    s1.set_points_smoothly([np.array([x, y, 0.0]) for x, y in zip(xs, ys)])
    s1.set_cap_style(CapStyleType.ROUND)
    if not double:
        return VGroup(s1)
    ys2 = amp * np.sin(2.5 * np.pi * (xs / length) + phase + np.pi)
    s2 = VMobject(color=color, stroke_width=stroke_width)
    s2.set_points_smoothly([np.array([x, y, 0.0]) for x, y in zip(xs, ys2)])
    s2.set_cap_style(CapStyleType.ROUND)
    return VGroup(s1, s2)


def make_tube(width=0.66, height=1.35, n_ribbons=6, ribbon_color=GRAY_GENE,
              stroke_color=CELL_STROKE, seed=1, double=True, extra_ribbons=None):
    """Schematic vertical stock tube filled with gene ribbons."""
    rng = np.random.default_rng(seed)
    body = RoundedRectangle(
        width=width, height=height, corner_radius=width * 0.36,
        stroke_color=stroke_color, stroke_width=2.8,
        fill_color="#17202D", fill_opacity=0.92,
    )
    cap = Rectangle(width=width * 1.12, height=0.14, stroke_color=stroke_color,
                    stroke_width=2.4, fill_color=CELL_FILL, fill_opacity=1.0)
    cap.move_to(body.get_top() + UP * 0.02)
    ribbons = VGroup()
    for i in range(n_ribbons):
        rx = rng.uniform(-width * 0.23, width * 0.23)
        ry = rng.uniform(-height * 0.30, height * 0.28)
        r = make_ribbon(length=width * 0.56, color=ribbon_color, double=double,
                        stroke_width=2.3, amp=0.04, phase=i * 0.9)
        r.rotate(rng.uniform(-0.8, 0.8)).move_to(body.get_center() + [rx, ry, 0])
        r.layout_ok = True
        ribbons.add(r)
    if extra_ribbons:
        for r in extra_ribbons:
            r.layout_ok = True
            ribbons.add(r)
    g = VGroup(body, ribbons, cap)
    g.body = body
    g.ribbons = ribbons
    g.cap = cap
    return g


def make_magnet(scale=0.65):
    """Simple horseshoe magnet icon for the marble analogy."""
    arc = Arc(radius=0.38, start_angle=0, angle=PI, stroke_color=TEXT, stroke_width=14)
    l_leg = Line([-0.38, 0, 0], [-0.38, -0.35, 0], stroke_color=TEXT, stroke_width=14)
    r_leg = Line([0.38, 0, 0], [0.38, -0.35, 0], stroke_color=TEXT, stroke_width=14)
    tip_l = Line([-0.38, -0.25, 0], [-0.38, -0.42, 0], stroke_color=CORAL, stroke_width=14)
    tip_r = Line([0.38, -0.25, 0], [0.38, -0.42, 0], stroke_color=GRAY_GENE, stroke_width=14)
    g = VGroup(arc, l_leg, r_leg, tip_l, tip_r).scale(scale)
    return g


def make_bag(width=0.72, height=0.82, fill_color=CELL_FILL, stroke_color=GRAY_GENE):
    """Compact closed bag icon for the 1,000-marble analogy."""
    pouch = RoundedRectangle(width=width, height=height * 0.78, corner_radius=0.14,
                             stroke_color=stroke_color, stroke_width=2.4,
                             fill_color=fill_color, fill_opacity=0.92)
    tie = Polygon([-0.18 * width, 0, 0], [0.18 * width, 0, 0],
                  [0.26 * width, 0.20 * height, 0], [-0.26 * width, 0.20 * height, 0],
                  stroke_color=stroke_color, stroke_width=2.0,
                  fill_color=fill_color, fill_opacity=0.92)
    tie.move_to(pouch.get_top() + UP * 0.08 * height)
    knot = Line([-0.18 * width, 0, 0], [0.18 * width, 0, 0],
                color=stroke_color, stroke_width=2.8).move_to(pouch.get_top() + UP * 0.02)
    g = VGroup(pouch, tie, knot)
    g.pouch = pouch
    g.tie = tie
    g.knot = knot
    return g


def make_ne_symbol(size=38):
    """Clean '≠' symbol built from lines."""
    l1 = Line(LEFT * 0.22 + UP * 0.08, RIGHT * 0.22 + UP * 0.08, color=TEXT, stroke_width=4.0)
    l2 = Line(LEFT * 0.22 + DOWN * 0.08, RIGHT * 0.22 + DOWN * 0.08, color=TEXT, stroke_width=4.0)
    sl = Line(DL * 0.24, UR * 0.24, color=GOLD, stroke_width=4.2)
    g = VGroup(l1, l2, sl).scale(size / 38.0)
    return g


# ==============================================================================
# S00: HOOK (Grade 7, no level badge per TASK.md override)
# ==============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        tag = scope_tag("schematic")
        left_dish = make_dish(radius=1.95, n_cells=11, seed=7, cell_r=0.30, center=[-2.7, -0.05, 0])
        right_dish = make_dish(radius=1.95, n_cells=11, seed=19, cell_r=0.30, center=[2.7, -0.05, 0])
        self.add(tag, left_dish, right_dish)

        # Gentle alive motion on cells before test hits
        t_anim = ValueTracker(0.0)
        left_base = [c.get_center().copy() for c in left_dish.cells]
        right_base = [c.get_center().copy() for c in right_dish.cells]

        def drift_cells(cells, bases):
            def u(mob, dt):
                tv = t_anim.get_value()
                for i, (c, b) in enumerate(zip(cells, bases)):
                    c.move_to(b + np.array([
                        0.035 * np.sin(1.4 * tv + i * 1.1),
                        0.035 * np.cos(1.1 * tv + i * 0.9), 0.0
                    ]))
            return u

        left_dish.cells.add_updater(drift_cells(left_dish.cells, left_base))
        right_dish.cells.add_updater(drift_cells(right_dish.cells, right_base))

        # Test drops land on both dishes
        drop_l = make_test_drop(0.62).move_to([-2.7, 2.75, 0])
        drop_r = make_test_drop(0.62).move_to([2.7, 2.75, 0])
        test_lbl_l = T("test", size=26, color=CORAL, weight=BOLD).next_to(drop_l, RIGHT, buff=0.16)
        test_lbl_r = T("test", size=26, color=CORAL, weight=BOLD).next_to(drop_r, RIGHT, buff=0.16)

        self.at("pass a test")
        self.play(
            FadeIn(drop_l), FadeIn(test_lbl_l),
            FadeIn(drop_r), FadeIn(test_lbl_r),
            t_anim.animate.set_value(0.8),
            run_time=0.35,
        )
        self.play(
            drop_l.animate.move_to([-2.7, 1.55, 0]),
            test_lbl_l.animate.move_to([-2.05, 2.2, 0]),
            drop_r.animate.move_to([2.7, 1.55, 0]),
            test_lbl_r.animate.move_to([3.35, 2.2, 0]),
            t_anim.animate.set_value(1.5),
            run_time=0.55,
            rate_func=smooth,
        )

        # Left dish passes with GOLD check
        check_l = make_gold_check(0.46).move_to([-2.7, -2.55, 0])
        pass_lbl = T("pass", size=26, color=GOLD, weight=BOLD).next_to(check_l, RIGHT, buff=0.18)
        self.play(
            FadeIn(check_l, scale=0.6),
            FadeIn(pass_lbl),
            left_dish.outer.animate.set_stroke(GOLD, 4.5),
            t_anim.animate.set_value(2.2),
            run_time=0.45,
        )

        # Right dish fails with gray dash
        self.at("other cells fail")
        dash_r = make_gray_dash(0.65).move_to([2.7, -2.55, 0])
        fail_lbl = T("fail", size=26, color=GRAY_GENE, weight=BOLD).next_to(dash_r, RIGHT, buff=0.18)
        self.play(
            FadeIn(dash_r), FadeIn(fail_lbl),
            t_anim.animate.set_value(3.0),
            run_time=0.45,
        )

        # Zoom inside one cell of the passing dish
        self.at("thousands of genes")
        left_dish.cells.clear_updaters()
        right_dish.cells.clear_updaters()

        big_cell = Circle(radius=2.38, color=GOLD, stroke_width=4.0,
                          fill_color=CELL_FILL, fill_opacity=0.95).move_to([0, -0.15, 0])
        cell_lbl = T("inside one passing cell", size=28, color=TEXT).move_to([0, 2.75, 0])

        rng = np.random.default_rng(11)
        n_ribbons = 28
        params = []
        ribbons = VGroup()
        for i in range(n_ribbons):
            rr = rng.uniform(0.25, 1.85)
            ang = rng.uniform(0, TAU)
            spd = rng.uniform(0.35, 0.85) * (1 if i % 2 == 0 else -1)
            r_amp = rng.uniform(0.08, 0.22)
            rot = rng.uniform(0, PI)
            rib = make_ribbon(length=rng.uniform(0.46, 0.68), color=GRAY_GENE,
                              double=True, stroke_width=2.6, amp=0.045, phase=i * 0.7)
            rib.rotate(rot)
            rib.move_to(big_cell.get_center() + [rr * np.cos(ang), rr * np.sin(ang), 0])
            rib.layout_ok = True
            ribbons.add(rib)
            params.append((rr, ang, spd, r_amp, rot))

        swirl_t = ValueTracker(0.0)

        def swirl(mob, dt=0):
            tv = swirl_t.get_value()
            c = big_cell.get_center()
            for r, (rr, ang, spd, r_amp, rot) in zip(mob, params):
                a = ang + spd * tv
                rad = rr + r_amp * np.sin(1.2 * tv + ang)
                r.move_to(c + np.array([rad * np.cos(a), rad * np.sin(a), 0.0]))

        ribbons.add_updater(swirl)

        spot_t = ValueTracker(-1.4)
        spotlight = VGroup(
            Circle(radius=0.68, color=GOLD, stroke_width=3.2,
                   fill_color=GOLD, fill_opacity=0.08),
            T("?", size=46, color=GOLD, weight=BOLD),
        )
        spotlight.layout_ok = True
        spotlight.add_updater(lambda m: m.move_to([
            spot_t.get_value(),
            -0.15 + 0.58 * np.sin(spot_t.get_value() * 1.4),
            0.0,
        ]))

        self.play(
            FadeOut(right_dish), FadeOut(drop_r), FadeOut(test_lbl_r),
            FadeOut(dash_r), FadeOut(fail_lbl),
            FadeOut(drop_l), FadeOut(test_lbl_l), FadeOut(check_l), FadeOut(pass_lbl),
            ReplacementTransform(left_dish, big_cell),
            FadeIn(cell_lbl),
            FadeIn(ribbons),
            FadeIn(spotlight),
            run_time=0.85,
        )

        # Sweep spotlight across swirling ribbons while narrator finishes
        rem = max(0.8, self.duration - self.elapsed())
        self.play(
            swirl_t.animate.set_value(rem * 1.1),
            spot_t.animate.set_value(1.5),
            run_time=rem,
            rate_func=linear,
        )
        ribbons.clear_updaters()
        spotlight.clear_updaters()
        self.finish()


# ==============================================================================
# S01: TITLE CARD
# ==============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Expression Cloning, From Sorting Pools to Controls"


# ==============================================================================
# S02: GRADE 7 ANALOGY (1,000 marbles -> 10 bags x 100 -> 10 x 10 -> 10 singles)
# ==============================================================================
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Round 1 strip shown right away so frame is never empty
        title_ec = T("expression cloning", size=34, color=TEXT, weight=BOLD).move_to([0.9, 3.05, 0])
        r1_lbl = T("1,000 marbles = 10 bags × 100", size=26, color=TEXT).move_to([0.2, 2.38, 0])
        bags1 = VGroup(*[make_bag(width=0.72, height=0.78) for _ in range(10)]).arrange(RIGHT, buff=0.14)
        bags1.move_to([0.2, 1.05, 0])
        for b in bags1:
            b.layout_ok = True

        magnet = make_magnet(0.56).move_to(bags1[0].get_top() + UP * 0.46)
        magnet.layout_ok = True

        test_count = ValueTracker(0.0)
        count_lbl = always_redraw(lambda: M(f"tests: {int(round(test_count.get_value()))}", 28, GOLD)
                                  .move_to([4.6, 3.05, 0]))

        self.add(r1_lbl, bags1, magnet, count_lbl)
        self.at("expression cloning")
        self.play(FadeIn(title_ec), run_time=0.45)

        self.at("picture finding")
        self.play(
            magnet.animate.shift(DOWN * 0.14),
            bags1.animate.arrange(RIGHT, buff=0.14).move_to([0.2, 1.05, 0]),
            run_time=0.7,
        )
        # Gently slide magnet across the strip as the narrator poses the 1,000-marble puzzle
        self.play(
            magnet.animate.move_to(bags1[4].get_top() + UP * 0.42),
            run_time=1.35,
            rate_func=smooth,
        )
        self.play(
            magnet.animate.move_to(bags1[0].get_top() + UP * 0.46),
            run_time=1.1,
            rate_func=smooth,
        )

        # Round 1 sweep: winner is bag 6 (fixed seed logic)
        win1 = 6
        self.at("test")
        for i in range(10):
            if i == win1:
                self.play(
                    magnet.animate.move_to(bags1[i].get_top() + UP * 0.36),
                    bags1[i].animate.scale(1.14).shift(UP * 0.14).set_stroke(GOLD, 3.6),
                    test_count.animate.set_value(i + 1),
                    run_time=0.24,
                )
            else:
                self.play(
                    magnet.animate.move_to(bags1[i].get_top() + UP * 0.46),
                    bags1[i].animate.scale(1.07),
                    test_count.animate.set_value(i + 1),
                    run_time=0.16,
                )
                self.play(bags1[i].animate.scale(1 / 1.07), run_time=0.05)

        # Round 2: split winning bag into 10 bags x 10
        self.at("split the bag")
        r2_lbl = T("100 = 10 bags × 10", size=24, color=TEXT).move_to([0.2, 0.25, 0])
        bags2 = VGroup(*[make_bag(width=0.62, height=0.66) for _ in range(10)]).arrange(RIGHT, buff=0.14)
        bags2.move_to([0.2, -0.82, 0])
        for b in bags2:
            b.layout_ok = True

        self.play(
            bags1.animate.set_opacity(0.32),
            FadeIn(r2_lbl),
            TransformFromCopy(bags1[win1], bags2),
            run_time=0.55,
        )

        win2 = 2
        for i in range(10):
            if i == win2:
                self.play(
                    magnet.animate.move_to(bags2[i].get_top() + UP * 0.34),
                    bags2[i].animate.scale(1.14).shift(UP * 0.12).set_stroke(GOLD, 3.6),
                    test_count.animate.set_value(10 + i + 1),
                    run_time=0.18,
                )
            else:
                self.play(
                    magnet.animate.move_to(bags2[i].get_top() + UP * 0.40),
                    test_count.animate.set_value(10 + i + 1),
                    run_time=0.13,
                )

        # Round 3: split winner into 10 single marbles
        self.at("then singles")
        r3_lbl = T("10 marbles", size=24, color=TEXT).move_to([0.2, -1.62, 0])
        marbles = VGroup(*[
            Circle(radius=0.22, stroke_color=GRAY_GENE, stroke_width=2.5,
                   fill_color=GRAY_GENE, fill_opacity=0.82)
            for _ in range(10)
        ]).arrange(RIGHT, buff=0.30).move_to([0.2, -2.42, 0])
        for m in marbles:
            m.layout_ok = True

        self.play(
            bags2.animate.set_opacity(0.32),
            FadeIn(r3_lbl),
            TransformFromCopy(bags2[win2], marbles),
            run_time=0.50,
        )

        win3 = 7
        for i in range(10):
            if i == win3:
                self.play(
                    magnet.animate.move_to(marbles[i].get_top() + UP * 0.30),
                    marbles[i].animate.scale(1.22).shift(UP * 0.14).set_fill(TEAL, 1.0).set_stroke(GOLD, 3.8),
                    test_count.animate.set_value(20 + i + 1),
                    run_time=0.20,
                )
            else:
                self.play(
                    magnet.animate.move_to(marbles[i].get_top() + UP * 0.35),
                    test_count.animate.set_value(20 + i + 1),
                    run_time=0.11,
                )

        # Summary beat: clear strips, build honest equation step by step
        self.at("three rounds")
        self.play(
            FadeOut(r1_lbl), FadeOut(bags1), FadeOut(r2_lbl), FadeOut(bags2),
            FadeOut(r3_lbl), FadeOut(marbles), FadeOut(magnet), FadeOut(count_lbl),
            run_time=0.45,
        )

        p1 = M("10", 44, GOLD)
        p2 = M(" + 10", 44, GOLD)
        p3 = M(" + 10", 44, GOLD)
        peq = M(" = 30 tests", 44, GOLD)
        eq_row = VGroup(p1, p2, p3, peq).arrange(RIGHT, buff=0.06).move_to([0.3, 0.35, 0])

        old_num = M("1,000 tests", 40, GRAY_GENE).move_to([0.3, -0.85, 0])
        cross = Line(old_num.get_left() + LEFT * 0.15 + DOWN * 0.05,
                     old_num.get_right() + RIGHT * 0.15 + UP * 0.05,
                     color=CORAL, stroke_width=5.0)
        cross.layout_ok = True
        not_lbl = T("not", size=30, color=TEXT).next_to(old_num, LEFT, buff=0.35)

        self.play(FadeIn(p1), run_time=0.35)
        self.play(FadeIn(p2), run_time=0.35)
        self.play(FadeIn(p3), run_time=0.35)
        self.play(FadeIn(peq), run_time=0.45)
        self.play(FadeIn(not_lbl), FadeIn(old_num), Create(cross), run_time=0.6)
        self.finish()


# ==============================================================================
# S03: HIGH SCHOOL — cDNA & POOLS (Hex hops G7 -> High school on "how do you")
# ==============================================================================
class S03HsCdna(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        hook_dish = make_dish(radius=1.15, n_cells=8, seed=7, cell_r=0.20, center=[-2.2, -0.35, 0])
        check = make_gold_check(0.32).next_to(hook_dish, DOWN, buff=0.2)
        self.add(badge, tag, hook_dish, check)

        # Hop to High school on first spoken words
        self.at("how do you")
        hop_badge(self, badge, 1, run_time=0.58)

        # Passing dish slides left; enlarged cell cutout opens at center
        cell = Circle(radius=1.78, color=CELL_STROKE, stroke_width=3.8,
                      fill_color=CELL_FILL, fill_opacity=0.95).move_to([-0.35, -0.35, 0])
        rna_lbl = T("RNA messages", size=26, color=GRAY_GENE, weight=BOLD).move_to([-0.35, 1.85, 0])

        rna_ys = [0.75, 0.30, -0.15, -0.60, -1.05, -1.50]
        rna_ribbons = VGroup()
        for i, ry in enumerate(rna_ys):
            r = make_ribbon(length=0.82, color=GRAY_GENE, double=False, stroke_width=2.8, amp=0.055, phase=i * 0.8)
            r.move_to([-0.85, ry, 0])
            r.layout_ok = True
            rna_ribbons.add(r)

        self.play(
            hook_dish.animate.move_to([-4.25, -0.35, 0]),
            check.animate.move_to([-4.25, -1.9, 0]),
            FadeIn(cell), FadeIn(rna_lbl), FadeIn(rna_ribbons),
            run_time=0.8,
        )

        # Copy each RNA ribbon into a sturdier double-strand GRAY cDNA ribbon beside it
        self.at("copy")
        cdna_lbl = T("cDNA", size=28, color=TEXT, weight=BOLD).move_to([0.15, -2.52, 0])
        cdna_ribbons = VGroup()
        self.play(FadeIn(cdna_lbl), run_time=0.25)
        for i, ry in enumerate(rna_ys):
            c = make_ribbon(length=0.82, color=GRAY_GENE, double=True, stroke_width=3.2, amp=0.055, phase=i * 0.8)
            c.move_to([0.15, ry, 0])
            c.layout_ok = True
            cdna_ribbons.add(c)
            self.play(TransformFromCopy(rna_ribbons[i], c), run_time=0.35)

        # Gentle alive motion while narrator explains "so you search genes they were using"
        gap_t = max(0.4, self.t_of("group the copies into pools") - self.elapsed() - 0.25)
        if gap_t > 0.5:
            self.play(
                *[r.animate.shift(RIGHT * 0.10) for r in rna_ribbons],
                *[c.animate.shift(LEFT * 0.10) for c in cdna_ribbons],
                run_time=gap_t / 2,
                rate_func=there_and_back,
            )
            self.play(
                *[r.animate.shift(UP * 0.08) for r in rna_ribbons],
                *[c.animate.shift(UP * 0.08) for c in cdna_ribbons],
                run_time=gap_t / 2,
                rate_func=there_and_back,
            )

        # Flow cDNA copies into 3 stock tubes labeled 'Pools'
        self.at("group the copies into pools")
        tubes = VGroup(*[
            make_tube(width=0.72, height=1.55, n_ribbons=3, ribbon_color=GRAY_GENE, seed=30 + i, double=True)
            for i in range(3)
        ]).arrange(RIGHT, buff=0.52).move_to([3.95, -0.35, 0])
        pools_lbl = T("Pools", size=30, color=TEXT, weight=BOLD).next_to(tubes, UP, buff=0.28)
        self.play(FadeOut(cdna_lbl), FadeIn(tubes), FadeIn(pools_lbl), run_time=0.45)

        # Animate ribbons flowing into the 3 tubes
        flow_anims = []
        for i, c in enumerate(cdna_ribbons):
            dest_tube = tubes[i % 3]
            target = dest_tube.body.get_center() + np.array([0, 0.18 * ((i // 3) - 0.5), 0])
            flow_anims.append(c.animate(path_arc=-0.35).scale(0.65).move_to(target))
        self.play(*flow_anims, run_time=1.35, rate_func=smooth)

        # Extra copies drop in so tubes visibly hold many ribbons
        extras = VGroup()
        for t in tubes:
            for k in range(3):
                e = make_ribbon(length=0.42, color=GRAY_GENE, double=True, stroke_width=2.2, amp=0.035, phase=k)
                e.move_to(t.body.get_top() + UP * 0.28)
                e.layout_ok = True
                extras.add(e)
        self.play(
            *[
                e.animate.move_to(tubes[idx // 3].body.get_center() + [0.12 * ((idx % 3) - 1), -0.32 + 0.18 * (idx % 3), 0])
                for idx, e in enumerate(extras)
            ],
            run_time=0.8,
        )
        self.finish()


# ==============================================================================
# S04: HIGH SCHOOL — EXPRESS & RETEST
# ==============================================================================
class S04HsExpress(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        tubes = VGroup(*[
            make_tube(width=0.72, height=1.35, n_ribbons=7, ribbon_color=GRAY_GENE, seed=40 + i, double=True)
            for i in range(3)
        ]).arrange(RIGHT, buff=1.55).move_to([0.6, 1.55, 0])
        pools_lbl = T("Pools", size=28, color=TEXT, weight=BOLD).next_to(tubes, UP, buff=0.18)
        self.add(badge, tag, tubes, pools_lbl)

        # Single test-cell dish that normally fails
        single_dish = make_dish(radius=1.18, n_cells=8, seed=21, cell_r=0.20, center=[0.6, -1.25, 0])
        tc_lbl = T("test cells", size=26, color=TEXT).next_to(single_dish, DOWN, buff=0.18)
        self.play(FadeIn(single_dish), FadeIn(tc_lbl), run_time=0.45)

        self.at("normally fail")
        d0 = make_test_drop(0.46).move_to([0.6, -0.05, 0])
        dash0 = make_gray_dash(0.52).next_to(single_dish, RIGHT, buff=0.3)
        self.play(FadeIn(d0), run_time=0.25)
        self.play(d0.animate.move_to([0.6, -0.55, 0]), run_time=0.35)
        self.play(FadeIn(dash0), run_time=0.3)

        # Replace with 3 fresh test-cell dishes; saved stock tubes pour a portion into each
        self.at("add one pool per dish")
        dishes = VGroup(*[
            make_dish(radius=0.98, n_cells=7, seed=50 + i, cell_r=0.17, center=[tubes[i].get_center()[0], -1.45, 0])
            for i in range(3)
        ])
        self.play(
            FadeOut(single_dish), FadeOut(tc_lbl), FadeOut(d0), FadeOut(dash0),
            FadeIn(dishes),
            run_time=0.5,
        )

        # Animate pouring droplets from each saved stock tube (tubes stay full!)
        drops = VGroup()
        for i in range(3):
            for k in range(3):
                r = make_ribbon(length=0.34, color=GRAY_GENE, double=True, stroke_width=2.2, amp=0.03, phase=k)
                r.move_to(tubes[i].get_bottom() + DOWN * (0.08 + k * 0.14))
                r.layout_ok = True
                drops.add(r)
        self.play(
            *[
                r.animate.move_to(dishes[idx // 3].get_center() + [0.16 * ((idx % 3) - 1), 0.1, 0])
                for idx, r in enumerate(drops)
            ],
            run_time=0.95,
            rate_func=smooth,
        )
        self.play(FadeOut(drops), run_time=0.25)

        # Inset inside one cell: DNA -> RNA -> neutral round protein in cytoplasm
        self.at("make proteins")
        inset_bg = RoundedRectangle(width=4.4, height=1.85, corner_radius=0.22,
                                    stroke_color=TEXT, stroke_width=2.4,
                                    fill_color=CELL_FILL, fill_opacity=0.97).move_to([0.6, -0.05, 0])
        dna_in = make_ribbon(0.68, GRAY_GENE, double=True, stroke_width=3.0).move_to([-0.85, -0.05, 0])
        dna_lbl = T("DNA", size=22, color=GRAY_GENE).next_to(dna_in, DOWN, buff=0.14)
        a1 = Arrow([-0.38, -0.05, 0], [0.15, -0.05, 0], buff=0, color=TEXT, stroke_width=2.8, max_tip_length_to_length_ratio=0.35)
        rna_in = make_ribbon(0.62, GRAY_GENE, double=False, stroke_width=2.8).move_to([0.6, -0.05, 0])
        rna_lbl = T("RNA", size=22, color=GRAY_GENE).next_to(rna_in, DOWN, buff=0.14)
        a2 = Arrow([1.02, -0.05, 0], [1.55, -0.05, 0], buff=0, color=TEXT, stroke_width=2.8, max_tip_length_to_length_ratio=0.35)
        prot_in = Circle(radius=0.24, stroke_color=TEXT, stroke_width=2.5,
                         fill_color=GRAY_GENE, fill_opacity=0.88).move_to([1.95, -0.05, 0])
        prot_lbl = T("protein", size=22, color=TEXT).next_to(prot_in, DOWN, buff=0.14)
        inset = VGroup(inset_bg, dna_in, dna_lbl, a1, rna_in, rna_lbl, a2, prot_in, prot_lbl)
        self.play(FadeIn(inset_bg), FadeIn(dna_in), FadeIn(dna_lbl), run_time=0.35)
        self.play(GrowArrow(a1), FadeIn(rna_in), FadeIn(rna_lbl), run_time=0.4)
        self.play(GrowArrow(a2), FadeIn(prot_in, scale=0.6), FadeIn(prot_lbl), run_time=0.45)

        # Retest every dish: stock tubes dim slightly, CORAL drops hit all 3 dishes
        # Note: adjust stroke opacity on ribbons (never set_opacity, which fills open sine curves).
        self.at("retest every dish")
        dim_anims = []
        for t in tubes:
            dim_anims.append(t.body.animate.set_fill(opacity=0.92 * 0.62).set_stroke(opacity=0.62))
            dim_anims.append(t.cap.animate.set_fill(opacity=0.62).set_stroke(opacity=0.62))
            dim_anims.append(t.ribbons.animate.set_stroke(opacity=0.62))
        self.play(FadeOut(inset), *dim_anims, run_time=0.35)
        t_drops = VGroup(*[
            make_test_drop(0.42).move_to(dishes[i].get_top() + UP * 0.42)
            for i in range(3)
        ])
        self.play(FadeIn(t_drops), run_time=0.2)
        self.play(*[d.animate.move_to(dishes[i].get_center() + UP * 0.45) for i, d in enumerate(t_drops)], run_time=0.38)

        # Dish 2 passes (index 1); dishes 1 & 3 dash; white line links dish 2 back to saved stock tube 2
        self.at("one passes")
        dash1 = make_gray_dash(0.48).next_to(dishes[0], DOWN, buff=0.24)
        check2 = make_gold_check(0.34).next_to(dishes[1], DOWN, buff=0.18)
        dash3 = make_gray_dash(0.48).next_to(dishes[2], DOWN, buff=0.24)
        link = Line(dishes[1].get_top() + UP * 0.05, tubes[1].get_bottom() + DOWN * 0.05,
                    color=TEXT, stroke_width=2.8)
        link.layout_ok = True
        self.play(
            FadeIn(dash1), FadeIn(dash3), FadeIn(check2, scale=0.6),
            dishes[1].outer.animate.set_stroke(GOLD, 4.2),
            tubes[1].body.animate.set_fill(opacity=0.92).set_stroke(opacity=1.0),
            tubes[1].cap.animate.set_fill(opacity=1.0).set_stroke(opacity=1.0),
            tubes[1].ribbons.animate.set_stroke(opacity=1.0),
            Create(link),
            run_time=0.55,
        )
        self.finish()


# ==============================================================================
# S05: HIGH SCHOOL — SIB SELECTION
# ==============================================================================
class S05HsSib(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        parent_tube = make_tube(width=0.78, height=1.42, n_ribbons=8, ribbon_color=GRAY_GENE, seed=60, double=True)
        parent_tube.move_to([0.3, 1.55, 0])
        parent_tube.body.set_stroke(TEXT, 3.6)
        pos_lbl = T("Positive pool", size=26, color=TEXT, weight=BOLD).next_to(parent_tube, RIGHT, buff=0.28)
        self.add(badge, tag, parent_tube, pos_lbl)

        # Brief beat showing dish 2 from previous scene before splitting
        prev_dish = make_dish(radius=0.92, n_cells=7, seed=51, cell_r=0.16, center=[0.3, -1.2, 0])
        prev_check = make_gold_check(0.32).next_to(prev_dish, DOWN, buff=0.18)
        self.add(prev_dish, prev_check)

        # Split saved pool into 3 smaller GRAY sibling tubes pouring into 3 fresh dishes
        self.at("split its saved pool")
        sib_tubes = VGroup(*[
            make_tube(width=0.62, height=1.12, n_ribbons=4, ribbon_color=GRAY_GENE, seed=70 + i, double=True)
            for i in range(3)
        ]).arrange(RIGHT, buff=1.55).move_to([0.3, -0.05, 0])
        sib_dishes = VGroup(*[
            make_dish(radius=0.82, n_cells=6, seed=80 + i, cell_r=0.15, center=[sib_tubes[i].get_center()[0], -2.05, 0])
            for i in range(3)
        ])

        self.play(FadeOut(prev_dish), FadeOut(prev_check), run_time=0.28)
        self.play(
            *[TransformFromCopy(parent_tube, sib_tubes[i]) for i in range(3)],
            FadeIn(sib_dishes),
            run_time=0.75,
        )

        # Test all 3 sibling dishes
        drops = VGroup(*[make_test_drop(0.36).move_to(sib_dishes[i].get_center() + UP * 0.45) for i in range(3)])
        dash_b = make_gray_dash(0.44).next_to(sib_dishes[1], DOWN, buff=0.2)
        dash_c = make_gray_dash(0.44).next_to(sib_dishes[2], DOWN, buff=0.2)
        check_a = make_gold_check(0.30).next_to(sib_dishes[0], DOWN, buff=0.16)
        self.play(FadeIn(drops), run_time=0.25)
        self.play(
            FadeIn(check_a, scale=0.6), FadeIn(dash_b), FadeIn(dash_c),
            sib_dishes[0].outer.animate.set_stroke(GOLD, 4.0),
            run_time=0.45,
        )

        # Show thin white lines connecting the 3 sibling tubes back to their parent
        self.at("the pools are siblings")
        lines = VGroup(*[
            Line(parent_tube.get_bottom() + DOWN * 0.04, sib_tubes[i].get_top() + UP * 0.06,
                 color=TEXT, stroke_width=2.6)
            for i in range(3)
        ])
        for ln in lines:
            ln.layout_ok = True
        sib_lbl = T("sib selection", size=28, color=TEXT, weight=BOLD).move_to([4.15, 0.95, 0])
        self.play(Create(lines), FadeIn(sib_lbl), run_time=0.6)

        # Rapid final cycle: winning sibling splits into 3 single-ribbon tubes; winner turns TEAL
        self.at("ends when one gene passes")
        self.play(
            FadeOut(sib_tubes[1]), FadeOut(sib_tubes[2]),
            FadeOut(sib_dishes[1]), FadeOut(sib_dishes[2]),
            FadeOut(dash_b), FadeOut(dash_c), FadeOut(lines),
            FadeOut(drops), FadeOut(check_a), FadeOut(sib_dishes[0]),
            FadeOut(parent_tube), FadeOut(pos_lbl), FadeOut(sib_lbl),
            sib_tubes[0].animate.move_to([0.3, 1.55, 0]),
            run_time=0.5,
        )

        single_tubes = VGroup(*[
            make_tube(width=0.58, height=1.08, n_ribbons=1, ribbon_color=GRAY_GENE, seed=90 + i, double=True)
            for i in range(3)
        ]).arrange(RIGHT, buff=1.55).move_to([0.3, -0.05, 0])
        single_dishes = VGroup(*[
            make_dish(radius=0.80, n_cells=6, seed=100 + i, cell_r=0.14, center=[single_tubes[i].get_center()[0], -2.0, 0])
            for i in range(3)
        ])
        self.play(
            *[TransformFromCopy(sib_tubes[0], single_tubes[i]) for i in range(3)],
            FadeIn(single_dishes),
            run_time=0.55,
        )
        sd_drops = VGroup(*[make_test_drop(0.35).move_to(single_dishes[i].get_center() + UP * 0.42) for i in range(3)])
        d_left = make_gray_dash(0.42).next_to(single_dishes[0], DOWN, buff=0.2)
        d_right = make_gray_dash(0.42).next_to(single_dishes[2], DOWN, buff=0.2)
        c_mid = make_gold_check(0.32).next_to(single_dishes[1], DOWN, buff=0.16)
        self.play(FadeIn(sd_drops), run_time=0.2)
        self.play(
            FadeIn(d_left), FadeIn(d_right), FadeIn(c_mid, scale=0.6),
            single_dishes[1].outer.animate.set_stroke(GOLD, 4.2),
            single_tubes[1].ribbons[0].animate.set_stroke(TEAL, 4.0),
            run_time=0.55,
        )
        self.finish()


# ==============================================================================
# S06: HIGH SCHOOL — COMMON USES (objects only, no people, clear between)
# ==============================================================================
class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # 1. neuroscientist: membrane receptor icon (shown right away so frame is never empty)
        bilayer = VGroup(
            Line([-2.4, 0.28, 0], [2.4, 0.28, 0], color=CELL_STROKE, stroke_width=6.5),
            Line([-2.4, -0.28, 0], [2.4, -0.28, 0], color=CELL_STROKE, stroke_width=6.5),
        )
        rec = VMobject(color=TEXT, stroke_width=6.5)
        rec.set_points_as_corners([
            [-0.48, 1.10, 0], [-0.48, -0.52, 0], [0.48, -0.52, 0], [0.48, 1.10, 0]
        ])
        cue_dot = Dot([0, 1.75, 0], radius=0.26, color=CORAL)
        lbl1 = T("neuroscientist", size=36, color=TEXT, weight=BOLD).move_to([0, -1.78, 0])
        g1 = VGroup(bilayer, rec, cue_dot, lbl1)
        self.play(FadeIn(bilayer), FadeIn(rec), FadeIn(lbl1), FadeIn(cue_dot), run_time=0.55)
        self.at("neuroscientists")
        self.play(cue_dot.animate.move_to([0, 0.40, 0]), run_time=1.0, rate_func=smooth)
        self.play(rec.animate.set_stroke(GOLD, 7.5), run_time=0.5)

        # 2. drug researcher: pill capsule beside small test dish
        self.at("drug researchers")
        self.play(FadeOut(g1), run_time=0.3)
        pill_l = RoundedRectangle(width=1.25, height=0.70, corner_radius=0.35,
                                  color=TEXT, stroke_width=3.2, fill_color=BLUE_PARTNER, fill_opacity=0.88)
        pill_r = RoundedRectangle(width=1.25, height=0.70, corner_radius=0.35,
                                  color=TEXT, stroke_width=3.2, fill_color=GRAY_GENE, fill_opacity=0.92)
        pill = VGroup(pill_l, pill_r.shift(RIGHT * 0.78)).rotate(0.28).move_to([-1.85, 0.18, 0])
        sm_dish = make_dish(radius=1.22, n_cells=7, seed=111, cell_r=0.20, center=[1.65, 0.08, 0])
        pill_dot = Dot([-0.65, 0.18, 0], radius=0.17, color=BLUE_PARTNER)
        lbl2 = T("drug researcher", size=36, color=TEXT, weight=BOLD).move_to([0, -1.95, 0])
        g2 = VGroup(pill, sm_dish, pill_dot, lbl2)
        self.play(FadeIn(pill), FadeIn(sm_dish), FadeIn(lbl2), FadeIn(pill_dot), run_time=0.45)
        self.play(pill_dot.animate.move_to([0.95, 0.08, 0]), run_time=1.0, rate_func=smooth)

        # 3. physiologist: membrane transporter passing small hexagons
        self.at("physiologists")
        self.play(FadeOut(g2), run_time=0.3)
        bl2 = VGroup(
            Line([-2.4, 0.32, 0], [-0.58, 0.32, 0], color=CELL_STROKE, stroke_width=6.5),
            Line([0.58, 0.32, 0], [2.4, 0.32, 0], color=CELL_STROKE, stroke_width=6.5),
            Line([-2.4, -0.32, 0], [-0.58, -0.32, 0], color=CELL_STROKE, stroke_width=6.5),
            Line([0.58, -0.32, 0], [2.4, -0.32, 0], color=CELL_STROKE, stroke_width=6.5),
        )
        gate_l = RoundedRectangle(width=0.36, height=1.42, corner_radius=0.14,
                                  color=TEXT, fill_color=CELL_FILL, fill_opacity=0.95).move_to([-0.42, 0, 0])
        gate_r = RoundedRectangle(width=0.36, height=1.42, corner_radius=0.14,
                                  color=TEXT, fill_color=CELL_FILL, fill_opacity=0.95).move_to([0.42, 0, 0])
        hexes = VGroup(*[
            RegularPolygon(n=6, radius=0.19, color=GOLD, fill_color=GOLD, fill_opacity=0.85).move_to([0, 1.28 - i * 0.72, 0])
            for i in range(2)
        ])
        lbl3 = T("physiologist", size=36, color=TEXT, weight=BOLD).move_to([0, -1.95, 0])
        self.play(FadeIn(bl2), FadeIn(gate_l), FadeIn(gate_r), FadeIn(hexes), FadeIn(lbl3), run_time=0.45)
        self.play(
            hexes[0].animate.move_to([0, -0.72, 0]),
            hexes[1].animate.move_to([0, -1.28, 0]),
            run_time=1.35,
            rate_func=smooth,
        )
        self.finish()


# ==============================================================================
# S07: COLLEGE — READOUT & DILUTION (Hex hops HS -> College on "read each dish")
# ==============================================================================
class S07ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        d_no = make_dish(radius=1.38, n_cells=8, seed=120, cell_r=0.22, center=[-2.35, -0.45, 0])
        d_pool = make_dish(radius=1.38, n_cells=8, seed=121, cell_r=0.22, center=[2.35, -0.45, 0])
        lbl_no = T("no pool", size=28, color=TEXT, weight=BOLD).next_to(d_no, UP, buff=0.58)
        lbl_pool = T("pool", size=28, color=TEXT, weight=BOLD).next_to(d_pool, UP, buff=0.58)
        self.add(badge, tag, d_no, d_pool, lbl_no, lbl_pool)

        # Hop to College on first spoken words
        self.at("read each dish")
        hop_badge(self, badge, 2, run_time=0.58)

        drop_no = make_test_drop(0.48).move_to(d_no.get_top() + UP * 0.25)
        drop_pool = make_test_drop(0.48).move_to(d_pool.get_top() + UP * 0.25)
        dash_no = make_gray_dash(0.55).next_to(d_no, DOWN, buff=0.28)
        check_pool = make_gold_check(0.40).next_to(d_pool, DOWN, buff=0.22)
        self.play(
            FadeIn(drop_no), FadeIn(drop_pool),
            FadeIn(dash_no), FadeIn(check_pool, scale=0.6),
            d_pool.outer.animate.set_stroke(GOLD, 4.2),
            run_time=0.6,
        )

        # Short '!=' between them
        self.at("a response they lack")
        neq = make_ne_symbol(48).move_to([0, -0.45, 0])
        self.play(FadeIn(neq, scale=0.7), run_time=0.45)

        # Big pools dilute: zoom into pool tube, 1 outlined GRAY ribbon among many
        self.at("big pools dilute")
        zoom_tube = make_tube(width=1.60, height=2.65, n_ribbons=11, ribbon_color=GRAY_GENE, seed=131, double=True)
        zoom_tube.move_to([-0.25, 0.0, 0])
        # Build a clean centered target ribbon outlined directly along its double-strand shape
        # (no rounded-rect UI box clipping the tube wall)
        one_rib = make_ribbon(length=0.88, color=GRAY_GENE, double=True, stroke_width=2.6, amp=0.058, phase=0.2)
        one_rib.rotate(0.18).move_to(zoom_tube.body.get_center() + [0.0, 0.08, 0])
        one_rib.layout_ok = True
        one_halo = one_rib.copy()
        for strand in one_halo:
            strand.set_stroke(color=TEXT, width=7.2, opacity=0.95)
        one_halo.layout_ok = True
        # Push background gray ribbons away from center so the outlined ribbon reads clearly
        center_pt = one_rib.get_center()
        for i, r in enumerate(zoom_tube.ribbons):
            vec = r.get_center() - center_pt
            if abs(vec[1]) < 0.42:
                shift_y = 0.56 if vec[1] >= 0 else -0.56
                r.move_to([
                    np.clip(r.get_center()[0], zoom_tube.body.get_left()[0] + 0.45, zoom_tube.body.get_right()[0] - 0.45),
                    np.clip(center_pt[1] + shift_y, zoom_tube.body.get_bottom()[1] + 0.35, zoom_tube.body.get_top()[1] - 0.35),
                    0.0,
                ])
            else:
                r.move_to([
                    np.clip(r.get_center()[0], zoom_tube.body.get_left()[0] + 0.45, zoom_tube.body.get_right()[0] - 0.45),
                    np.clip(r.get_center()[1], zoom_tube.body.get_bottom()[1] + 0.35, zoom_tube.body.get_top()[1] - 0.35),
                    0.0,
                ])
            r.set_stroke(opacity=0.65)
        one_group = VGroup(one_halo, one_rib)
        one_group.layout_ok = True
        zoom_tube.ribbons.add(one_group)

        faint_check = make_gold_check(0.24, opacity=0.45).move_to([3.35, -1.95, 0])
        faint_lbl = T("may be faint", size=26, color=GOLD, weight=BOLD).next_to(faint_check, DOWN, buff=0.22)

        self.play(
            FadeOut(neq), FadeOut(d_no), FadeOut(lbl_no), FadeOut(drop_no), FadeOut(dash_no),
            FadeOut(drop_pool),
            lbl_pool.animate.next_to(zoom_tube, UP, buff=0.24),
            FadeIn(zoom_tube),
            Transform(check_pool, faint_check),
            FadeIn(faint_lbl),
            d_pool.animate.scale(0.65).move_to([3.35, -0.60, 0]),
            run_time=0.85,
        )

        # Continuous gentle drift inside crowded tube until "retest the single gene"
        drift_ribs = list(zoom_tube.ribbons[:-1])
        base_pos = [r.get_center().copy() for r in drift_ribs]
        one_base = one_group.get_center().copy()
        rem_t = max(1.0, self.t_of("retest the single gene") - self.elapsed() - 0.15)
        half_t = rem_t / 2.0
        self.play(
            *[r.animate.move_to(p + [0.06 * np.sin(i * 1.1 + 0.4), 0.05 * np.cos(i * 1.3), 0])
              for i, (r, p) in enumerate(zip(drift_ribs, base_pos))],
            one_group.animate.move_to(one_base + [0.04, 0.05, 0]),
            run_time=half_t,
            rate_func=there_and_back,
        )
        self.play(
            *[r.animate.move_to(p + [-0.06 * np.sin(i * 1.1 + 0.4), -0.05 * np.cos(i * 1.3), 0])
              for i, (r, p) in enumerate(zip(drift_ribs, base_pos))],
            one_group.animate.move_to(one_base + [-0.04, -0.05, 0]),
            run_time=half_t,
            rate_func=there_and_back,
        )

        # Retest single gene in fresh cells -> full GOLD check
        self.at("retest the single gene")
        self.play(
            FadeOut(zoom_tube), FadeOut(lbl_pool), FadeOut(d_pool),
            FadeOut(check_pool), FadeOut(faint_lbl),
            run_time=0.35,
        )
        sg_tube = make_tube(width=0.76, height=1.35, n_ribbons=1, ribbon_color=TEAL, seed=140, double=True)
        sg_tube.move_to([-2.0, 0.35, 0])
        sg_tube.ribbons[0].set_stroke(TEAL, 4.2)
        fresh_dish = make_dish(radius=1.35, n_cells=8, seed=141, cell_r=0.22, center=[1.65, -0.35, 0])
        pour_arr = Arrow(sg_tube.get_right() + RIGHT * 0.15, fresh_dish.get_left() + LEFT * 0.15,
                         buff=0, color=TEAL, stroke_width=4.0)
        sg_drop = make_test_drop(0.48).move_to(fresh_dish.get_top() + UP * 0.32)
        full_check = make_gold_check(0.44).next_to(fresh_dish, RIGHT, buff=0.3)
        retest_lbl = T("retest", size=30, color=GOLD, weight=BOLD).next_to(full_check, DOWN, buff=0.18)

        self.play(FadeIn(sg_tube), FadeIn(fresh_dish), run_time=0.45)
        self.play(GrowArrow(pour_arr), FadeIn(sg_drop), run_time=0.45)
        self.play(
            FadeIn(full_check, scale=0.6), FadeIn(retest_lbl),
            fresh_dish.outer.animate.set_stroke(GOLD, 4.5),
            run_time=0.5,
        )
        self.finish()


# ==============================================================================
# SHARED HELPER FOR S08 / S09 / S10 SPLIT STAGE
# ==============================================================================
def build_predict_stage():
    """Shared split stage: left before->after pair, right original passing dish."""
    d_before = make_dish(radius=0.82, n_cells=6, seed=150, cell_r=0.15, center=[-4.65, -0.15, 0])
    d_after = make_dish(radius=0.82, n_cells=6, seed=151, cell_r=0.15, center=[-1.55, -0.15, 0])
    d_after.outer.set_stroke(GOLD, 3.8)

    lbl_before = T("before", size=24, color=TEXT).next_to(d_before, UP, buff=0.18)
    lbl_after = T("after", size=24, color=TEXT).next_to(d_after, UP, buff=0.18)
    dash_before = make_gray_dash(0.46).next_to(d_before, DOWN, buff=0.22)
    check_after = make_gold_check(0.30).next_to(d_after, DOWN, buff=0.16)

    arr = Arrow(d_before.get_right() + RIGHT * 0.14, d_after.get_left() + LEFT * 0.14,
                buff=0, color=TEAL, stroke_width=3.8, max_tip_length_to_length_ratio=0.3)
    rib = make_ribbon(0.56, TEAL, double=True, stroke_width=3.0).next_to(arr, UP, buff=0.16)
    gene_lbl = T("gene added", size=24, color=TEAL, weight=BOLD).move_to([-3.10, 1.38, 0])

    d_orig = make_dish(radius=1.22, n_cells=8, seed=7, cell_r=0.20, center=[3.55, -0.15, 0])
    d_orig.outer.set_stroke(GOLD, 4.0)
    lbl_orig = T("Original cells unchanged", size=26, color=TEXT).next_to(d_orig, UP, buff=0.22)
    check_orig = make_gold_check(0.36).next_to(d_orig, DOWN, buff=0.18)

    qmark = T("?", size=72, color=GOLD, weight=BOLD).move_to([0.95, -0.15, 0])

    g = VGroup(
        d_before, d_after, lbl_before, lbl_after, dash_before, check_after,
        arr, rib, gene_lbl, d_orig, lbl_orig, check_orig, qmark,
    )
    g.left_group = VGroup(d_before, d_after, lbl_before, lbl_after, dash_before, check_after, arr, rib, gene_lbl)
    g.right_group = VGroup(d_orig, lbl_orig, check_orig)
    g.d_orig = d_orig
    g.qmark = qmark
    return g


# ==============================================================================
# S08: COLLEGE — PREDICT
# ==============================================================================
class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        stage = build_predict_stage()
        qcard = question_card("Do the original cells need this gene?", y=-2.85, size=32, color=GOLD)

        self.add(badge, tag, stage.left_group)
        self.at("they responded")
        self.play(FadeIn(stage.right_group), run_time=0.55)
        self.at("does that prove")
        self.play(FadeIn(stage.qmark, scale=0.7), FadeIn(qcard), run_time=0.6)
        self.finish()


# ==============================================================================
# S09: SILENT PREDICT PAUSE (4.5 s)
# ==============================================================================
class S09Pause(PredictPause):
    QUESTION = "Do the original cells need this gene?"
    CARD = {"y": -2.95, "size": 32, "color": GOLD}
    RING_AT = (5.75, -2.18, 0)
    SECONDS = 4.5

    def backdrop(self):
        stage = build_predict_stage()
        pulse(stage.qmark, base=0.0, amp=0.0, speed=0.0)
        # Subtle slow opacity shimmer on '?' only
        stage.qmark._sh = 0.0

        def shimmer(m, dt):
            m._sh += dt
            m.set_opacity(0.68 + 0.32 * np.sin(2.4 * m._sh))

        stage.qmark.clear_updaters()
        stage.qmark.add_updater(shimmer)
        return VGroup(scope_tag("schematic"), stage)


# ==============================================================================
# S10: COLLEGE — ANSWER (Sufficient vs Necessary)
# ==============================================================================
class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        stage = build_predict_stage()
        self.add(badge, tag, stage)

        # Replace '?' with 'No' chip right on "Now" (transcript word for "No.")
        no_chip = boxed_label("No", color=CORAL, size=32, pad=0.22).move_to(stage.qmark.get_center())
        self.play(swap(stage.qmark, no_chip, run_time=0.55))

        # Sufficient under left pair (well below GOLD check)
        self.at("sufficient")
        suff_lbl = T("sufficient (in test cells)", size=26, color=TEAL, weight=BOLD).move_to([-3.10, -2.35, 0])
        self.play(FadeIn(suff_lbl), run_time=0.45)

        # Animate a TEAL ribbon crossing the arrow as narrator says "adding it gives them the response"
        gap_s = max(0.3, self.t_of("backup gene") - self.elapsed() - 0.25)
        if gap_s > 0.6:
            moving_rib = make_ribbon(0.50, TEAL, double=True, stroke_width=3.2).move_to(stage.left_group[6].get_start())
            moving_rib.layout_ok = True
            self.add(moving_rib)
            self.play(moving_rib.animate.move_to(stage.left_group[6].get_end()), run_time=gap_s * 0.55, rate_func=smooth)
            self.play(
                FadeOut(moving_rib),
                stage.left_group[1].outer.animate.set_stroke(GOLD, 5.2),
                run_time=gap_s * 0.45,
                rate_func=there_and_back,
            )

        # Possible backup inset beside original cells
        self.at("backup gene")
        inset_box = DashedVMobject(
            RoundedRectangle(width=4.6, height=2.25, corner_radius=0.18, stroke_color=TEXT, stroke_width=2.4),
            num_dashes=28,
        ).move_to([2.45, -0.15, 0])
        inset_fill = RoundedRectangle(width=4.6, height=2.25, corner_radius=0.18,
                                      stroke_width=0, fill_color=BG, fill_opacity=0.95).move_to(inset_box)
        bk_lbl = T("Possible backup", size=24, color=TEXT, weight=BOLD).next_to(inset_box, UP, buff=0.16)

        teal_node = boxed_label("gene", TEAL, size=22, pad=0.14).move_to([1.15, 0.42, 0])
        purp_node = boxed_label("backup", PURPLE, size=22, pad=0.14).move_to([1.15, -0.68, 0])
        bk_check = make_gold_check(0.36).move_to([3.95, -0.15, 0])
        arr_t = Arrow(teal_node.get_right() + RIGHT * 0.08, bk_check.get_left() + LEFT * 0.12 + UP * 0.15,
                      buff=0, color=TEAL, stroke_width=3.5)
        arr_p = Arrow(purp_node.get_right() + RIGHT * 0.08, bk_check.get_left() + LEFT * 0.12 + DOWN * 0.15,
                      buff=0, color=PURPLE, stroke_width=3.5)
        bk_pulse = Dot(color=PURPLE, radius=0.12).move_to(arr_p.get_start())
        bk_pulse.layout_ok = True

        self.play(
            FadeOut(stage.right_group), FadeOut(no_chip),
            FadeIn(inset_fill), Create(inset_box), FadeIn(bk_lbl),
            FadeIn(teal_node), FadeIn(purp_node), FadeIn(bk_check),
            GrowArrow(arr_t), GrowArrow(arr_p),
            run_time=0.65,
        )
        # TEAL fades to gray; PURPLE carries a live pulse to the GOLD check
        self.add(bk_pulse)
        self.play(
            teal_node.animate.set_opacity(0.35),
            arr_t.animate.set_color(GRAY_GENE).set_opacity(0.35),
            bk_pulse.animate.move_to(arr_p.get_end()),
            run_time=0.95,
            rate_func=smooth,
        )
        for _ in range(2):
            bk_pulse.move_to(arr_p.get_start())
            self.play(bk_pulse.animate.move_to(arr_p.get_end()), run_time=0.85, rate_func=smooth)

        # Clear inset; show necessary? comparison of two original-cell dishes
        self.at("remove it and compare")
        self.play(
            FadeOut(inset_fill), FadeOut(inset_box), FadeOut(bk_lbl),
            FadeOut(teal_node), FadeOut(purp_node), FadeOut(bk_check),
            FadeOut(arr_t), FadeOut(arr_p), FadeOut(bk_pulse),
            FadeOut(stage.left_group), FadeOut(suff_lbl),
            run_time=0.45,
        )
        nec_lbl = T("necessary?", size=36, color=GOLD, weight=BOLD).move_to([0.3, 2.25, 0])
        d_rem = make_dish(radius=1.22, n_cells=8, seed=160, cell_r=0.20, center=[-2.2, -0.20, 0])
        d_pres = make_dish(radius=1.22, n_cells=8, seed=161, cell_r=0.20, center=[2.8, -0.20, 0])
        l_rem = T("gene removed", size=26, color=TEXT).next_to(d_rem, DOWN, buff=0.82)
        l_pres = T("gene present", size=26, color=TEXT).next_to(d_pres, DOWN, buff=0.82)
        td_rem = make_test_drop(0.44).move_to(d_rem.get_top() + UP * 0.28)
        td_pres = make_test_drop(0.44).move_to(d_pres.get_top() + UP * 0.28)
        q1 = T("?", size=42, color=GOLD, weight=BOLD).next_to(d_rem, DOWN, buff=0.18)
        q2 = T("?", size=42, color=GOLD, weight=BOLD).next_to(d_pres, DOWN, buff=0.18)

        self.play(
            FadeIn(nec_lbl),
            FadeIn(d_rem), FadeIn(d_pres),
            FadeIn(l_rem), FadeIn(l_pres),
            FadeIn(td_rem), FadeIn(td_pres),
            FadeIn(q1), FadeIn(q2),
            run_time=0.7,
        )
        self.finish()


# ==============================================================================
# S11: GRADUATE — CONTROLS (Hex hops College -> Graduate on "what could fool")
# ==============================================================================
class S11GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        p_title = T("no-gene control", size=32, color=TEXT, weight=BOLD).move_to([0.4, 2.35, 0])
        self.add(badge, tag, p_title)

        # Hop to Graduate on first spoken words
        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.58)

        # Panel 1: expected outcome (empty GRAY ring -> dash + GREEN check 'expected')
        ring_dna = Circle(radius=0.38, stroke_color=GRAY_GENE, stroke_width=4.0).move_to([-2.4, -0.15, 0])
        ring_lbl = T("empty DNA ring", size=24, color=GRAY_GENE).next_to(ring_dna, DOWN, buff=0.22)
        dish1 = make_dish(radius=1.22, n_cells=8, seed=170, cell_r=0.20, center=[0.35, -0.25, 0])
        drop1 = make_test_drop(0.46).move_to(dish1.get_top() + UP * 0.30)
        dash1 = make_gray_dash(0.54).move_to([2.65, -0.25, 0])
        ok1 = make_green_check(0.36).next_to(dash1, RIGHT, buff=0.35)
        exp1 = T("expected", size=26, color=GREEN_OK, weight=BOLD).next_to(ok1, DOWN, buff=0.20)
        arr1 = Arrow(ring_dna.get_right() + RIGHT * 0.14, dish1.get_left() + LEFT * 0.14,
                     buff=0, color=GRAY_GENE, stroke_width=3.2)

        self.play(
            FadeIn(ring_dna), FadeIn(ring_lbl), FadeIn(dish1), GrowArrow(arr1), FadeIn(drop1),
            run_time=0.6,
        )
        self.play(FadeIn(dash1), FadeIn(ok1, scale=0.6), FadeIn(exp1), run_time=0.5)

        # Separate reset for Panel 1 alternative: background effect warning
        self.at("a response warns")
        self.play(FadeOut(dash1), FadeOut(ok1), FadeOut(exp1), FadeOut(dish1), FadeOut(drop1), run_time=0.32)
        dish1b = make_dish(radius=1.22, n_cells=8, seed=171, cell_r=0.20, center=[0.35, -0.25, 0])
        drop1b = make_test_drop(0.46).move_to(dish1b.get_top() + UP * 0.30)
        gold1b = make_gold_check(0.38).move_to([2.65, -0.25, 0])
        warn1 = make_warning_tri(0.36).next_to(gold1b, RIGHT, buff=0.35)
        fail1 = T("possible failure:\nbackground", size=24, color=RED_WARN, weight=BOLD, line_spacing=0.9)
        fail1.move_to([3.3, -1.55, 0])

        self.play(FadeIn(dish1b), FadeIn(drop1b), run_time=0.35)
        self.play(
            FadeIn(gold1b, scale=0.6), FadeIn(warn1, scale=0.6), FadeIn(fail1),
            dish1b.outer.animate.set_stroke(GOLD, 4.0),
            run_time=0.5,
        )

        # Panel 2: original responding cells expected outcome
        self.at("original responding")
        self.play(
            FadeOut(ring_dna), FadeOut(ring_lbl), FadeOut(arr1),
            FadeOut(dish1b), FadeOut(drop1b), FadeOut(gold1b), FadeOut(warn1), FadeOut(fail1),
            FadeOut(p_title),
            run_time=0.35,
        )
        p2_title = T("original cells", size=32, color=TEXT, weight=BOLD).move_to([0.4, 2.35, 0])
        dish2 = make_dish(radius=1.28, n_cells=8, seed=7, cell_r=0.21, center=[-0.35, -0.25, 0])
        drop2 = make_test_drop(0.48).move_to(dish2.get_top() + UP * 0.30)
        gold2 = make_gold_check(0.40).move_to([2.05, -0.25, 0])
        ok2 = make_green_check(0.36).next_to(gold2, RIGHT, buff=0.35)
        exp2 = T("expected", size=26, color=GREEN_OK, weight=BOLD).next_to(ok2, DOWN, buff=0.20)
        self.play(
            FadeIn(p2_title), FadeIn(dish2), FadeIn(drop2),
            FadeIn(gold2, scale=0.6), FadeIn(ok2, scale=0.6), FadeIn(exp2),
            dish2.outer.animate.set_stroke(GOLD, 4.0),
            run_time=0.65,
        )

        # Separate reset for Panel 2 alternative: test unreliable
        self.at("if not")
        self.play(FadeOut(dish2), FadeOut(drop2), FadeOut(gold2), FadeOut(ok2), FadeOut(exp2), run_time=0.32)
        dish2b = make_dish(radius=1.28, n_cells=8, seed=7, cell_r=0.21, center=[-0.35, -0.25, 0])
        drop2b = make_test_drop(0.48).move_to(dish2b.get_top() + UP * 0.30)
        dash2b = make_gray_dash(0.54).move_to([2.05, -0.25, 0])
        warn2 = make_warning_tri(0.36).next_to(dash2b, RIGHT, buff=0.35)
        fail2 = T("possible failure:\ntest unreliable", size=24, color=RED_WARN, weight=BOLD, line_spacing=0.9)
        fail2.move_to([2.65, -1.55, 0])
        self.play(
            FadeIn(dish2b), FadeIn(drop2b),
            FadeIn(dash2b), FadeIn(warn2, scale=0.6), FadeIn(fail2),
            run_time=0.55,
        )
        self.finish()


# ==============================================================================
# S12: GRADUATE — LIMITS (partner dependence & indirect host effect)
# ==============================================================================
class S12GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        t1 = T("Possible partner dependence", size=30, color=TEXT, weight=BOLD).move_to([0.75, 2.55, 0])
        self.add(badge, tag, t1)

        # Beat 1: one pool tube holding GRAY candidate + BLUE partner -> GOLD check
        cand = make_ribbon(0.55, GRAY_GENE, double=True, stroke_width=3.2).move_to([0.15, 0.95, 0])
        part = make_ribbon(0.55, BLUE_PARTNER, double=True, stroke_width=3.2).move_to([0.15, 0.55, 0])
        p_tube = make_tube(width=0.92, height=1.35, n_ribbons=0, seed=180, double=True, extra_ribbons=[cand, part])
        p_tube.move_to([0.15, 0.78, 0])
        cand.move_to(p_tube.body.get_center() + UP * 0.2)
        part.move_to(p_tube.body.get_center() + DOWN * 0.2)
        p_dish = make_dish(radius=0.88, n_cells=6, seed=181, cell_r=0.16, center=[0.15, -1.45, 0])
        p_check = make_gold_check(0.34).next_to(p_dish, RIGHT, buff=0.32)

        self.play(FadeIn(p_tube), FadeIn(p_dish), run_time=0.45)
        self.play(FadeIn(p_check, scale=0.6), p_dish.outer.animate.set_stroke(GOLD, 4.0), run_time=0.45)

        # Split separates GRAY and BLUE -> both smaller pools test negative
        self.at("if a split separates")
        tl = make_tube(width=0.78, height=1.18, n_ribbons=0, seed=182, double=True)
        tl.move_to([-2.15, 0.35, 0])
        tr = make_tube(width=0.78, height=1.18, n_ribbons=0, seed=183, double=True)
        tr.move_to([2.45, 0.35, 0])
        dl = make_dish(radius=0.85, n_cells=6, seed=184, cell_r=0.15, center=[-2.15, -1.55, 0])
        dr = make_dish(radius=0.85, n_cells=6, seed=185, cell_r=0.15, center=[2.45, -1.55, 0])

        self.play(
            FadeOut(p_tube), FadeOut(p_dish), FadeOut(p_check),
            FadeIn(tl), FadeIn(tr), FadeIn(dl), FadeIn(dr),
            cand.animate.move_to(tl.body.get_center()),
            part.animate.move_to(tr.body.get_center()),
            run_time=0.75,
        )
        self.bring_to_front(cand, part)
        drop_l = make_test_drop(0.38).move_to(dl.get_top() + UP * 0.24)
        drop_r = make_test_drop(0.38).move_to(dr.get_top() + UP * 0.24)
        dash_l = make_gray_dash(0.48).next_to(dl, DOWN, buff=0.2)
        dash_r = make_gray_dash(0.48).next_to(dr, DOWN, buff=0.2)
        self.play(FadeIn(drop_l), FadeIn(drop_r), FadeIn(dash_l), FadeIn(dash_r), run_time=0.45)

        # Beat 2: indirect effect through ORANGE resident host protein
        self.at("a protein already")
        self.play(
            FadeOut(t1), FadeOut(tl), FadeOut(tr), FadeOut(dl), FadeOut(dr),
            FadeOut(cand), FadeOut(part), FadeOut(drop_l), FadeOut(drop_r),
            FadeOut(dash_l), FadeOut(dash_r),
            run_time=0.4,
        )
        t2 = T("Possible indirect effect", size=30, color=TEXT, weight=BOLD).move_to([0.75, 2.55, 0])
        big_c = Circle(radius=2.28, color=CELL_STROKE, stroke_width=4.0,
                       fill_color=CELL_FILL, fill_opacity=0.95).move_to([-0.2, -0.22, 0])
        teal_p = Circle(radius=0.42, color=TEAL, stroke_width=3.5,
                        fill_color=TEAL, fill_opacity=0.78).move_to([-1.25, -0.22, 0])
        teal_lbl = T("added", size=22, color=TEAL, weight=BOLD).next_to(teal_p, DOWN, buff=0.16)
        org_p = Circle(radius=0.48, color=ORANGE_HOST, stroke_width=3.5,
                       fill_color=ORANGE_HOST, fill_opacity=0.78).move_to([0.65, -0.22, 0])
        org_lbl = T("host protein", size=22, color=ORANGE_HOST, weight=BOLD).next_to(org_p, DOWN, buff=0.16)
        sw_arr = Arrow(teal_p.get_right() + RIGHT * 0.1, org_p.get_left() + LEFT * 0.1,
                       buff=0, color=TEXT, stroke_width=3.6)
        gold_out = make_gold_check(0.46).move_to([3.35, -0.25, 0])
        out_arr = Arrow(org_p.get_right() + RIGHT * 0.12, gold_out.get_left() + LEFT * 0.14,
                        buff=0, color=ORANGE_HOST, stroke_width=3.8)
        sig_dot = Dot(color=TEAL, radius=0.12).move_to(sw_arr.get_start())
        sig_dot.layout_ok = True

        self.play(
            FadeIn(t2), FadeIn(big_c), FadeIn(teal_p), FadeIn(teal_lbl),
            FadeIn(org_p), FadeIn(org_lbl),
            run_time=0.55,
        )
        self.add(sig_dot)
        self.play(GrowArrow(sw_arr), sig_dot.animate.move_to(sw_arr.get_end()), run_time=0.65)
        self.play(
            FadeOut(sig_dot),
            GrowArrow(out_arr),
            org_p.animate.scale(1.12),
            FadeIn(gold_out, scale=0.6),
            run_time=0.55,
        )
        self.finish()


# ==============================================================================
# S13: GRADUATE — WHAT IT ENABLED (quick objects, clear between)
# ==============================================================================
class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # 1. heat & cold channels: thermometer + membrane channel (shown right away)
        tube = RoundedRectangle(width=0.42, height=2.05, corner_radius=0.21,
                                stroke_color=TEXT, stroke_width=3.2).move_to([-1.85, 0.35, 0])
        bulb = Circle(radius=0.38, color=CORAL, fill_color=CORAL, fill_opacity=0.95).move_to([-1.85, -0.78, 0])
        mercury = Line([-1.85, -0.62, 0], [-1.85, 0.1, 0], color=CORAL, stroke_width=12)
        bilayer = VGroup(
            Line([-0.25, 0.30, 0], [0.70, 0.30, 0], color=CELL_STROKE, stroke_width=6.5),
            Line([1.72, 0.30, 0], [2.65, 0.30, 0], color=CELL_STROKE, stroke_width=6.5),
            Line([-0.25, -0.30, 0], [0.70, -0.30, 0], color=CELL_STROKE, stroke_width=6.5),
            Line([1.72, -0.30, 0], [2.65, -0.30, 0], color=CELL_STROKE, stroke_width=6.5),
        )
        ch_l = RoundedRectangle(width=0.34, height=1.38, corner_radius=0.12,
                                color=TEXT, fill_color=CELL_FILL, fill_opacity=0.95).move_to([0.85, 0, 0])
        ch_r = RoundedRectangle(width=0.34, height=1.38, corner_radius=0.12,
                                color=TEXT, fill_color=CELL_FILL, fill_opacity=0.95).move_to([1.57, 0, 0])
        lbl1 = T("heat & cold channels", size=34, color=TEXT, weight=BOLD).move_to([0, -1.92, 0])
        g1 = VGroup(tube, bulb, mercury, bilayer, ch_l, ch_r, lbl1)
        self.play(FadeIn(g1), run_time=0.55)
        self.at("heat")
        self.play(mercury.animate.put_start_and_end_on([-1.85, -0.62, 0], [-1.85, 1.0, 0]), run_time=0.8)
        self.play(
            mercury.animate.put_start_and_end_on([-1.85, -0.62, 0], [-1.85, -0.15, 0]).set_color(BLUE_PARTNER),
            bulb.animate.set_fill(BLUE_PARTNER).set_stroke(BLUE_PARTNER),
            run_time=0.8,
        )

        # 2. nerve-guidance receptors
        self.at("nerve")
        self.play(FadeOut(g1), run_time=0.28)
        bl2 = VGroup(
            Line([-2.1, -0.2, 0], [2.1, -0.2, 0], color=CELL_STROKE, stroke_width=6),
            Line([-2.1, -0.65, 0], [2.1, -0.65, 0], color=CELL_STROKE, stroke_width=6),
        )
        rec = VMobject(color=TEXT, stroke_width=6)
        rec.set_points_as_corners([[-0.4, 0.65, 0], [-0.4, -0.7, 0], [0.4, -0.7, 0], [0.4, 0.65, 0]])
        cue = VGroup(
            Circle(radius=0.22, color=GOLD, fill_color=GOLD, fill_opacity=0.85),
            Line([0.22, 0, 0], [0.52, 0, 0], color=GOLD, stroke_width=4),
        ).move_to([-0.15, 1.45, 0])
        lbl2 = T("nerve-guidance receptors", size=32, color=TEXT, weight=BOLD).move_to([0, -1.75, 0])
        g2 = VGroup(bl2, rec, cue, lbl2)
        self.play(FadeIn(bl2), FadeIn(rec), FadeIn(cue), FadeIn(lbl2), run_time=0.4)
        self.play(cue.animate.move_to([0.05, 0.28, 0]), run_time=0.95, rate_func=smooth)

        # 3. embryo-shaping signals: small vial of RNA
        self.at("embryo")
        self.play(FadeOut(g2), run_time=0.28)
        vial = make_tube(width=1.05, height=1.85, n_ribbons=5, ribbon_color=GRAY_GENE, seed=200, double=False)
        vial.move_to([0, 0.25, 0])
        lbl3 = T("embryo-shaping signals", size=32, color=TEXT, weight=BOLD).move_to([0, -1.75, 0])
        self.play(FadeIn(vial), FadeIn(lbl3), run_time=0.45)
        self.play(vial.ribbons.animate.shift(UP * 0.14), run_time=0.9, rate_func=there_and_back)
        self.finish()


# ==============================================================================
# S14: CLOSE (badge grows into full HopLadder; 4 rungs fill on cues)
# ==============================================================================
class S14Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Right side: hook's original passing dish and retested single-gene test-cell dish
        d_orig = make_dish(radius=1.05, n_cells=8, seed=7, cell_r=0.17, center=[4.1, 1.35, 0])
        d_orig.outer.set_stroke(GOLD, 4.0)
        c_orig = make_gold_check(0.32).next_to(d_orig, RIGHT, buff=0.22)
        l_orig = T("original cells", size=24, color=TEXT).next_to(d_orig, DOWN, buff=0.16)

        d_retest = make_dish(radius=1.05, n_cells=8, seed=141, cell_r=0.17, center=[4.1, -1.55, 0])
        d_retest.outer.set_stroke(GOLD, 4.0)
        c_retest = make_gold_check(0.32).next_to(d_retest, RIGHT, buff=0.22)
        l_retest = T("retested gene", size=24, color=TEAL).next_to(d_retest, DOWN, buff=0.16)

        rungs = [{"level": n} for n in LEVEL_NAMES]
        lad = HopLadder(rungs, here=3, x=-5.65, y_bottom=-2.45, spacing=1.35, text_w=5.9,
                        hex_h=0.72, level_size=22, title_size=24, note_size=22)

        self.add(badge, tag, d_orig, c_orig, l_orig, d_retest, c_retest, l_retest)

        # Rung 0: Grade 7 on "expression"
        self.at("expression")
        self.play(ReplacementTransform(badge, lad), run_time=0.55)
        self.play(FadeIn(lad.fill(0, RUNG_TITLES[0])), run_time=0.45)

        # Rung 1: High school on "finds"
        self.at("finds")
        self.play(FadeIn(lad.fill(1, RUNG_TITLES[1])), run_time=0.45)

        # Rung 2: College on "by"
        self.at("by")
        self.play(FadeIn(lad.fill(2, RUNG_TITLES[2])), run_time=0.45)

        # Rung 3: Graduate on "it"
        self.at("it")
        self.play(FadeIn(lad.fill(3, RUNG_TITLES[3])), run_time=0.45)
        self.finish()


# ==============================================================================
# S15: END CARD (exact take-home LINE from script.json, no construct override)
# ==============================================================================
class S15End(EndCard):
    LINE = "Expression cloning finds a gene by what it does, narrowing pools until one gene passes."
