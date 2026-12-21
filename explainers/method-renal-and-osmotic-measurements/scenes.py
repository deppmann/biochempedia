"""Kidney Clearance, Micropuncture, and Osmometry (method-renal-and-osmotic-measurements-ladder)

COLOUR MAP (one colour per concept, distinct on #0f1117):
  RED_BLOOD     = #FC6255  blood and plasma
  BLUE_FLUID    = #58C4DD  water-based fluid outside the vessel (filtrate, urine, sample water)
  ORANGE_SUGAR  = #FF9234  sugar
  GREEN_INULIN  = #83C167  inulin
  TEAL_UNKNOWN  = #2DD4BF  unknown freely filtered test substance (s09 to s11)
  PURPLE_CREAT  = #9B5DE5  creatinine
  YELLOW_SALT   = #F5D547  salt
  LAVENDER_UREA = #D6B4FC  urea
  WHITE_REF     = #FFFFFF  GFR reference line, formula, thermometers, instrument readings
  GRAY_DOT      = #B8C0CC  generic dissolved particles (outlined dots)
  GOLD          = #D4A843  level badge highlight and Hex accents (from bp_style)
  TEXT          = #E8EAF0  body and structure labels
  GREY          = #8B93A1  structural outlines, axes, scope tags

ONE WORLD:
  A schematic kidney filter-and-tube unit (nephron): continuous RED blood vessel entering a
  knotted capillary filter inside its cup and running on alongside a winding tube carrying a
  thinner BLUE filtrate stream into a right-bench urine vial. Every measurement (pipette drop,
  virtual plasma clearance volume, cooling stage, clearance chart) attaches to this same unit.

WHAT CHANGES (one line per spoken scene, and what it is computed from):
  s00_g7_hook          Kidney outline zooms into one nephron; RED blood and BLUE filtrate dots flow along computed paths; BLUE arrows cross back; '?' chip pulses over the tube.
  s02_g7_analogy       Three bench icons light in turn; morphs to a locked treatment-plant box with three sampling taps lighting; morphs to a 180 L -> return / 1-2 L flow split with moving droplets.
  s03_hs_micropuncture Hex hops Grade 7 -> High school; microscope lens and glass pipette draw a BLUE drop from the cup; ORANGE sugar dots move into the drop beside zero-sugar urine, then cross back out of the tubule.
  s04_hs_clearance     RED plasma tube and BLUE urine cup appear; dashed bracket encloses matching GREEN inulin dot count (6 vs 6); GREEN dots split at filter with zero tubule transfer; unscaled GFR gauge rises.
  s05_hs_osmometry     BLUE urine drop moves to cooling stage; two equal drops (4 vs 14 GRAY outlined dots) cool on ValueTracker thermometers; few-particle drop freezes first at higher mark, setting higher osmolality bar for many.
  s06_hs_uses          Three compact labeled objects pop in one per clause: clinic chart with moving GFR gauge, bench osmometer with cooling vial, pill bottle beside plasma and urine vials.
  s07_col_formula      Hex hops High school -> College; WHITE formula panel builds term by term into C = (U x V) / P (mL/min) beside the flowing nephron.
  s08_col_math         GREEN values (U=30, P=0.5, V=2) slot into the formula, resolve to 60 mg/min and 120 mL/min; bar chart rises to computed 120 mL/min with WHITE dashed GFR reference line.
  s09_col_predict      Same chart holds GFR=120 line; TEAL bar rises to computed 300 mL/min (2.5x GFR); two equal TEAL '?' arrows sit on tubule wall beside the prediction prompt.
  s11_col_answer       Inward TEAL arrow lights and dots enter tubule; bracket spans 300-120 = 180 mL/min extra clearance; then bar shrinks to proportional 1 mL/min sliver with outward reabsorption dots.
  s12_grad_creatinine  Hex hops College -> Graduate; TEAL bar clears; PURPLE creatinine dots filter and slightly secrete into lumen; PURPLE bar rises just above WHITE 120 line (unlabelled value).
  s13_grad_urea        YELLOW salt and LAVENDER urea dots lower thermometer and raise osmolality bar; Case 1 cell membrane drives BLUE water toward trapped salt; Case 2 urea crosses until equal (6 vs 6).
  s14_grad_enabled     Three schematic icons appear in turn: filter cup with falling drop, kidney-slice gradient computed with rising dot density toward inner tip, falling thirst-neuron curve beside discrete raised osmolality dots.
  s15_close            Corner badge expands into full HopLadder (here=3) beside flowing nephron; four rung titles reveal bottom to top; High school bench icons flash once and clear.
"""
from bp_parts import *
from bp_ladder import HopLadder

# ── Film Colour Map ──────────────────────────────────────────────────────────
RED_BLOOD = "#FC6255"
BLUE_FLUID = "#58C4DD"
ORANGE_SUGAR = "#FF9234"
GREEN_INULIN = "#83C167"
TEAL_UNKNOWN = "#2DD4BF"
PURPLE_CREAT = "#9B5DE5"
YELLOW_SALT = "#F5D547"
LAVENDER_UREA = "#D6B4FC"
WHITE_REF = "#FFFFFF"
GRAY_DOT = "#B8C0CC"

LEVELS = ["Grade 7", "High school", "College", "Graduate"]


# ── Mini Level Badge (x: -6.3..-3.6, y: 1.7..3.5) ────────────────────────────
def level_badge(level_index):
    """Mini hop ladder in top-left safe box with Hex on current rung and GOLD level name."""
    lx = -6.00
    half = 0.22
    y_bot = 1.92
    spacing = 0.34
    rung_y = lambda i: y_bot + i * spacing
    top_y = rung_y(3) + 0.42

    rails = VGroup(
        Line([lx - half, y_bot - 0.12, 0], [lx - half, top_y, 0], color=TEXT, stroke_width=3.2),
        Line([lx + half, y_bot - 0.12, 0], [lx + half, top_y, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([lx - half, rung_y(i), 0], [lx + half, rung_y(i), 0], color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line([lx - half * 0.85, rung_y(level_index), 0],
                     [lx + half * 0.85, rung_y(level_index), 0],
                     color=GOLD, stroke_width=5.0)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.36)
    hx.move_to([lx, rung_y(level_index) + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    lbl = T(LEVELS[level_index], size=30, color=GOLD, weight=BOLD)
    lbl.move_to([lx + half + 0.22, 2.52, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_rung, hx, lbl)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_rung
    g.hex = hx
    g.label = lbl
    g.lx = lx
    g.rung_y = rung_y
    return g


def hop_badge(scene, badge, from_idx, to_idx, run_time=0.6):
    """Animate Hex hopping up one rung, gold moving, level label swapping, and one brief pulse."""
    old_lbl = badge.label
    target_y = badge.rung_y(to_idx)
    target_hex = np.array([badge.lx, target_y + badge.hex.height / 2 + 0.03, 0])
    new_lbl = T(LEVELS[to_idx], size=30, color=GOLD, weight=BOLD)
    new_lbl.move_to(old_lbl.get_left(), aligned_edge=LEFT)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to([badge.lx, target_y, 0]),
        FadeOut(old_lbl, run_time=run_time * 0.35),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(old_lbl)
    scene.remove(old_lbl)
    badge.label = new_lbl
    scene.play(FadeIn(new_lbl), run_time=0.22, rate_func=smooth)
    badge.add(new_lbl)
    scene.play(
        badge.hex.animate.shift(DOWN * 0.04),
        run_time=0.16,
        rate_func=there_and_back,
    )
    scene.play(
        badge.animate.scale(1.12, about_point=badge.get_corner(UL)),
        run_time=0.16,
        rate_func=there_and_back,
    )


# ── Core Path Helper: Continuous Flowing Dots ────────────────────────────────
def make_path_flow(path_mob, n_dots, color, radius=0.055, speed=0.18, seed=0, stroke_color=None, stroke_width=0):
    """Create n_dots that continuously march along path_mob (0..1) using an updater."""
    dots = VGroup()
    t_store = [0.0]
    for i in range(n_dots):
        kw = dict(radius=radius, color=color)
        if stroke_color:
            kw.update(stroke_color=stroke_color, stroke_width=stroke_width)
        d = Dot(**kw)
        u = (i / max(n_dots, 1) + seed * 0.13) % 1.0
        d.move_to(path_mob.point_from_proportion(u))
        d._u0 = u
        d.layout_ok = True
        dots.add(d)

    def _upd(mob, dt):
        t_store[0] += dt * speed
        for d in mob:
            u = (d._u0 + t_store[0]) % 1.0
            d.move_to(path_mob.point_from_proportion(u))

    dots.add_updater(_upd)
    return dots


# ── Shared Nephron Builder (Filter-and-Tube Unit) ────────────────────────────
def build_nephron(center=(-1.0, -0.4, 0), scale=1.0, with_vial=True, show_flow=True, flow_speed=0.16):
    """Build the schematic nephron carried across the film.

    Returns a VGroup with named attributes:
      .cup, .filter_loop, .blood_in, .blood_out, .tubule, .blood_path, .vial, .vial_fluid,
      .cup_pt, .tube_reabs_pt, .vessel_reabs_pt, .flow_group
    """
    c = np.array(center, dtype=float)
    P = lambda x, y: c + scale * np.array([x, y, 0.0])

    # Cup (Bowman's capsule) opening toward left-up around knotted capillaries
    cup = Arc(
        radius=0.72 * scale,
        start_angle=PI * 0.52,
        angle=-PI * 1.48,
        arc_center=P(-2.0, 0.75),
        color=TEXT,
        stroke_width=max(2.6, 4.0 * scale),
    )

    # Knotted capillary filter inside the cup (continuous loop)
    knot_pts = [
        P(-3.45, 0.85), P(-2.65, 0.85), P(-2.22, 0.96),
        P(-1.95, 1.12), P(-1.72, 0.88), P(-1.96, 0.62),
        P(-2.24, 0.72), P(-2.02, 0.44), P(-1.72, 0.50),
        P(-1.58, 0.76), P(-1.25, 0.95),
    ]
    filter_loop = VMobject(stroke_color=RED_BLOOD, stroke_width=max(3.5, 6.0 * scale))
    filter_loop.set_points_smoothly(knot_pts)

    # Outgoing continuous RED blood vessel running alongside the winding tube
    blood_out_pts = [
        P(-1.25, 0.95), P(-0.55, 1.12), P(0.10, 0.82),
        P(0.28, 0.05), P(0.32, -0.78), P(1.05, -0.95),
        P(1.90, -0.95), P(2.55, -0.95),
    ]
    blood_out = VMobject(stroke_color=RED_BLOOD, stroke_width=max(3.2, 5.2 * scale))
    blood_out.set_points_smoothly(blood_out_pts)

    # Full continuous blood path for animated RBC/blood markers
    blood_path = VMobject(stroke_opacity=0)
    blood_path.set_points_smoothly(knot_pts + blood_out_pts[1:])

    # Winding BLUE filtrate tubule leaving bottom of cup, running beside outgoing vessel
    tubule_pts = [
        P(-1.55, 0.20), P(-1.10, -0.15), P(-0.65, 0.30),
        P(-0.28, -0.25), P(-0.28, -1.05), P(0.15, -1.45),
        P(0.85, -1.45), P(1.65, -1.45), P(2.25, -1.45),
    ]
    tubule_wall_outer = VMobject(stroke_color=TEXT, stroke_width=max(6.5, 12.0 * scale), stroke_opacity=0.22)
    tubule_wall_outer.set_points_smoothly(tubule_pts)
    tubule = VMobject(stroke_color=BLUE_FLUID, stroke_width=max(2.6, 4.2 * scale))
    tubule.set_points_smoothly(tubule_pts)

    # Small connector entering cup
    g = VGroup(tubule_wall_outer, tubule, cup, filter_loop, blood_out, blood_path)

    # Optional urine vial on the right bench
    vial = VGroup()
    vial_fluid = None
    if with_vial:
        vx, vy = P(2.65, -1.78)[0], P(2.65, -1.78)[1]
        vw, vh = 0.62 * scale, 0.88 * scale
        glass = RoundedRectangle(
            corner_radius=0.06 * scale, width=vw, height=vh,
            stroke_color=TEXT, stroke_width=max(2.0, 2.8 * scale),
            fill_color=BG, fill_opacity=0.0,
        ).move_to([vx, vy, 0])
        vial_fluid = Rectangle(
            width=vw - 0.10 * scale, height=vh * 0.52,
            stroke_width=0, fill_color=BLUE_FLUID, fill_opacity=0.80,
        ).align_to(glass, DOWN).shift(UP * 0.05 * scale)
        vial_fluid.move_to([vx, vial_fluid.get_y(), 0])
        # Rim opening at top
        rim = Line(glass.get_corner(UL) + LEFT * 0.05 * scale,
                   glass.get_corner(UR) + RIGHT * 0.05 * scale,
                   color=TEXT, stroke_width=max(2.0, 3.0 * scale))
        vial = VGroup(vial_fluid, glass, rim)
        g.add(vial)

    flow_group = VGroup()
    if show_flow:
        rf = make_path_flow(blood_path, 8, RED_BLOOD, radius=max(0.055, 0.078 * scale),
                            speed=flow_speed, stroke_color=WHITE_REF, stroke_width=0.7)
        bf = make_path_flow(tubule, 7, BLUE_FLUID, radius=max(0.050, 0.068 * scale),
                            speed=flow_speed * 0.92, seed=2)
        flow_group.add(rf, bf)
        g.add(flow_group)

    g.cup = cup
    g.cup_pt = P(-1.95, 0.36)
    g.filter_center = P(-2.0, 0.75)
    g.filter_loop = filter_loop
    g.blood_out = blood_out
    g.blood_path = blood_path
    g.tubule = tubule
    g.tubule_wall = tubule_wall_outer
    g.vial = vial
    g.vial_fluid = vial_fluid
    g.flow_group = flow_group
    g.tube_reabs_pt = P(0.70, -1.42)
    g.vessel_reabs_pt = P(0.70, -0.96)
    g.drip_start = P(2.25, -1.45)
    g.P = P
    g.scale_val = scale
    return g


# ── Bench Icons (reused in s02 and s15) ──────────────────────────────────────
def vial_pair_icon(scale=1.0):
    r_glass = RoundedRectangle(corner_radius=0.05, width=0.38, height=0.62,
                               stroke_color=TEXT, stroke_width=2.4, fill_color=RED_BLOOD, fill_opacity=0.65)
    b_glass = RoundedRectangle(corner_radius=0.05, width=0.38, height=0.62,
                               stroke_color=TEXT, stroke_width=2.4, fill_color=BLUE_FLUID, fill_opacity=0.65)
    return VGroup(r_glass, b_glass).arrange(RIGHT, buff=0.14).scale(scale)


def pipette_icon(scale=1.0):
    body = Polygon([-0.55, 0.25, 0], [-0.42, 0.38, 0], [0.22, -0.18, 0], [0.16, -0.25, 0],
                   color=TEXT, stroke_width=2.4, fill_color=TEXT, fill_opacity=0.12)
    tip = Polygon([0.16, -0.25, 0], [0.22, -0.18, 0], [0.52, -0.48, 0],
                  color=TEXT, stroke_width=2.2, fill_color=BLUE_FLUID, fill_opacity=0.45)
    drop = Dot([0.56, -0.54, 0], radius=0.075, color=BLUE_FLUID)
    return VGroup(body, tip, drop).scale(scale)


def cooling_stage_icon(scale=1.0):
    base = RoundedRectangle(corner_radius=0.08, width=0.95, height=0.30,
                            stroke_color=WHITE_REF, stroke_width=2.4, fill_color=BLUE_FLUID, fill_opacity=0.22)
    drop = Circle(radius=0.18, stroke_color=BLUE_FLUID, stroke_width=2.4,
                  fill_color=BLUE_FLUID, fill_opacity=0.55).next_to(base, UP, buff=0.05)
    therm_stem = Line([0.32, 0.15, 0], [0.32, 0.62, 0], color=WHITE_REF, stroke_width=3.0)
    therm_bulb = Dot([0.32, 0.13, 0], radius=0.07, color=WHITE_REF)
    return VGroup(base, drop, therm_stem, therm_bulb).scale(scale)


# ── Clearance Bar Chart Builder (reused s08 -> s12) ──────────────────────────
def build_clearance_chart(box=(-0.4, 6.0, -2.15, 1.05)):
    """Zero-based mL/min bar chart with GFR=120 dashed reference line."""
    P = Plot(
        box=box,
        xr=(0, 3),
        yr=(0, 340),
        xticks=[],
        yticks=[(0, "0"), (120, "120"), (240, "240"), (300, "300")],
        ylabel="mL/min",
        color=GREY,
        size=22,
        label_size=24,
        stroke=3,
    )
    gfr_y = P.pt(0, 120)[1]
    gfr_line = DashedLine(
        [box[0], gfr_y, 0], [box[1], gfr_y, 0],
        color=WHITE_REF, stroke_width=3.0, dash_length=0.14,
    )
    gfr_lbl = T("GFR = 120 mL/min\n(filtration alone)", size=22, color=WHITE_REF, line_spacing=0.95)
    gfr_lbl.move_to([P.pt(0.85, 0)[0], gfr_y + 0.56, 0])
    return P, gfr_line, gfr_lbl


def make_live_bar(plot, x_center, width, tracker, color):
    """Vertical bar anchored strictly at y=0, height driven by tracker (in mL/min)."""
    def _mk():
        val = max(tracker.get_value(), 0.0)
        y0 = plot.pt(x_center, 0)[1]
        y1 = plot.pt(x_center, val)[1]
        h = max(y1 - y0, 0.03) if val > 0 else 0.001
        cx = plot.pt(x_center, 0)[0]
        return Rectangle(
            width=width, height=h,
            fill_color=color, fill_opacity=0.88 if val > 0 else 0.0,
            stroke_color=color, stroke_width=2.0 if val > 0 else 0.0,
        ).move_to([cx, y0 + h / 2, 0])
    return always_redraw(_mk)


# ── Kidney Outline Helper (s00 & s14) ────────────────────────────────────────
def build_kidney_outline(center=(-2.6, 0.0, 0), scale=1.0):
    pts = [
        (-0.2, 1.8), (0.85, 1.75), (1.35, 0.9), (1.35, -0.9),
        (0.85, -1.75), (-0.2, -1.8), (-0.9, -1.1), (-0.5, -0.35),
        (-0.5, 0.35), (-0.9, 1.1),
    ]
    c = np.array(center, dtype=float)
    poly = VMobject(stroke_color=TEXT, stroke_width=3.6, fill_color=RED_BLOOD, fill_opacity=0.14)
    poly.set_points_smoothly([c + scale * np.array([x, y, 0.0]) for x, y in pts], )
    poly.close_path()
    # Schematic cortex/medulla tint
    ureter = Line(c + scale * np.array([-0.52, -0.15, 0]), c + scale * np.array([-1.6, -1.35, 0]),
                  color=BLUE_FLUID, stroke_width=4.0)
    renal_a = Line(c + scale * np.array([-1.6, 0.35, 0]), c + scale * np.array([-0.52, 0.25, 0]),
                   color=RED_BLOOD, stroke_width=4.5)
    return VGroup(poly, renal_a, ureter)


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 0: Hook (no level badge)
# ═════════════════════════════════════════════════════════════════════════════
class S00G7Hook(SpokenScene):
    def construct(self):
        kidney = build_kidney_outline(center=(-2.0, 0.0, 0), scale=1.45)
        million_lbl = T("~1 million tiny filters", size=30, color=TEXT).move_to([2.4, 0.8, 0])
        sc_tag = scope_tag("schematic")

        # Tiny glowing filter dots inside kidney (representing ~1M)
        rng = np.random.default_rng(7)
        filter_dots = VGroup(*[
            Dot(kidney[0].get_center() + np.array([rng.uniform(0.15, 1.25), rng.uniform(-1.35, 1.35), 0]),
                radius=0.055, color=BLUE_FLUID, fill_opacity=0.85)
            for _ in range(18)
        ])

        self.play(FadeIn(kidney), FadeIn(sc_tag), run_time=0.7)
        self.play(FadeIn(filter_dots, lag_ratio=0.04), FadeIn(million_lbl), run_time=1.0)

        # Build the nephron zoomed in
        neph = build_nephron(center=(-0.15, -0.05, 0), scale=1.18, with_vial=True, show_flow=True, flow_speed=0.19)
        lbl_blood = T("blood vessel", size=26, color=RED_BLOOD).next_to(neph.P(-2.95, 1.05), UP, buff=0.30)
        lbl_filter = T("filter cup", size=26, color=TEXT).next_to(neph.cup, UP, buff=0.18)
        lbl_tube = T("tube", size=26, color=BLUE_FLUID).next_to(neph.P(0.85, -1.45), DOWN, buff=0.22)
        lbl_urine = T("urine", size=26, color=BLUE_FLUID).next_to(neph.vial, DOWN, buff=0.18)

        # Small BLUE reabsorption arrows crossing from tube back to RED vessel
        reabs_arrows = VGroup(*[
            Arrow(neph.P(x, -1.36), neph.P(x, -0.99), buff=0.04,
                  color=BLUE_FLUID, stroke_width=3.2, max_tip_length_to_length_ratio=0.35)
            for x in (0.42, 0.98, 1.54)
        ])

        self.at("each feeding")
        self.play(
            FadeOut(million_lbl),
            FadeOut(filter_dots),
            ReplacementTransform(kidney, neph),
            run_time=1.0,
        )
        self.play(
            FadeIn(lbl_blood), FadeIn(lbl_filter),
            FadeIn(lbl_tube), FadeIn(lbl_urine),
            FadeIn(reabs_arrows),
            run_time=0.8,
        )

        # Question chip pulsing over the tube
        q_chip = chip("?", GOLD, size=48, pad=0.24, fill_opacity=0.22)
        q_chip.move_to(neph.P(1.58, 0.55))
        q_lbl = T("How do we measure inside?", size=30, color=GOLD, weight=BOLD).next_to(q_chip, UP, buff=0.34).shift(RIGHT * 0.25)

        self.at("how can scientists")
        self.play(FadeIn(q_chip, scale=0.8), FadeIn(q_lbl), run_time=0.5)
        self.play(q_chip.animate.scale(1.16), run_time=0.45, rate_func=there_and_back)
        self.play(q_chip.animate.scale(1.16), run_time=0.45, rate_func=there_and_back)
        self.finish()


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 1: Standard Title Card (no level badge)
# ═════════════════════════════════════════════════════════════════════════════
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Kidney Clearance, Micropuncture, and Osmometry"


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 2: Grade 7 Analogy (methods icons -> locked plant -> 180 L split)
# ═════════════════════════════════════════════════════════════════════════════
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        sc_tag = scope_tag("schematic")
        neph = build_nephron(center=(-1.35, -0.35, 0), scale=0.88, with_vial=True, show_flow=True, flow_speed=0.17)
        self.add(badge, sc_tag, neph)

        # Beat 1: three bench icons on the right
        ic_clear = VGroup(vial_pair_icon(0.95), T("clearance", size=24, color=TEXT)).arrange(RIGHT, buff=0.25)
        ic_micro = VGroup(pipette_icon(0.95), T("micropuncture", size=24, color=TEXT)).arrange(RIGHT, buff=0.25)
        ic_osmo = VGroup(cooling_stage_icon(0.95), T("osmometry", size=24, color=TEXT)).arrange(RIGHT, buff=0.25)
        icons = VGroup(ic_clear, ic_micro, ic_osmo).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        icons.move_to([3.95, 0.25, 0])

        self.at("kidney clearance")
        self.play(FadeIn(ic_clear, shift=LEFT * 0.2), run_time=0.45)
        self.at("micropuncture")
        self.play(FadeIn(ic_micro, shift=LEFT * 0.2), run_time=0.45)
        self.at("freezing point osmometry")
        self.play(FadeIn(ic_osmo, shift=LEFT * 0.2), run_time=0.5)

        # Beat 2: morph into sealed gray locked treatment plant
        self.at("imagine testing")
        plant_box = RoundedRectangle(corner_radius=0.18, width=4.6, height=2.9,
                                     stroke_color=GREY, stroke_width=4.0,
                                     fill_color="#232833", fill_opacity=0.95).move_to([0.0, -0.25, 0])
        plant_title = T("locked treatment plant", size=28, color=TEXT, weight=BOLD).next_to(plant_box, DOWN, buff=0.28)
        in_pipe = Rectangle(width=2.1, height=0.44, stroke_color=TEXT, stroke_width=2.5,
                            fill_color=BLUE_FLUID, fill_opacity=0.45).next_to(plant_box, LEFT, buff=0)
        out_pipe = Rectangle(width=2.1, height=0.44, stroke_color=TEXT, stroke_width=2.5,
                             fill_color=BLUE_FLUID, fill_opacity=0.45).next_to(plant_box, RIGHT, buff=0)
        screen = DashedLine(plant_box.get_top() + DOWN * 0.25, plant_box.get_bottom() + UP * 0.25,
                            color=GOLD, stroke_width=4.0, dash_length=0.18)

        # Animated flow across plant
        plant_path = Line(in_pipe.get_left() + RIGHT * 0.1, out_pipe.get_right() + LEFT * 0.1, stroke_opacity=0)
        plant_flow = make_path_flow(plant_path, 10, BLUE_FLUID, radius=0.07, speed=0.22)

        tap_in = VGroup(
            Line(in_pipe.get_top(), in_pipe.get_top() + UP * 0.48, color=GREY, stroke_width=5),
            Dot(in_pipe.get_top() + UP * 0.48, radius=0.12, color=GREY),
        )
        tap_out = VGroup(
            Line(out_pipe.get_top(), out_pipe.get_top() + UP * 0.48, color=GREY, stroke_width=5),
            Dot(out_pipe.get_top() + UP * 0.48, radius=0.12, color=GREY),
        )
        tap_mid = VGroup(
            Line(plant_box.get_top() + LEFT * 0.7, plant_box.get_top() + LEFT * 0.7 + UP * 0.48, color=GREY, stroke_width=5),
            Dot(plant_box.get_top() + LEFT * 0.7 + UP * 0.48, radius=0.12, color=GREY),
        )
        lbl_in = T("entering", size=24, color=GOLD).next_to(tap_in, UP, buff=0.12)
        lbl_out = T("leaving", size=24, color=GOLD).next_to(tap_out, UP, buff=0.12)
        lbl_mid = T("inside", size=24, color=GOLD).next_to(tap_mid, UP, buff=0.12)

        plant_all = VGroup(in_pipe, out_pipe, plant_box, screen, plant_title,
                           tap_in, tap_out, tap_mid, plant_path, plant_flow)
        neph.flow_group.clear_updaters()
        for d in neph.flow_group:
            d.clear_updaters()
        self.play(
            FadeOut(icons),
            FadeOut(neph),
            FadeIn(plant_all),
            run_time=0.8,
        )

        self.at("entering")
        self.play(tap_in[1].animate.set_color(GOLD), tap_in[0].animate.set_color(GOLD), FadeIn(lbl_in), run_time=0.35)
        self.at("leaving")
        self.play(tap_out[1].animate.set_color(GOLD), tap_out[0].animate.set_color(GOLD), FadeIn(lbl_out), run_time=0.35)
        self.at("inside")
        self.play(tap_mid[1].animate.set_color(GOLD), tap_mid[0].animate.set_color(GOLD), FadeIn(lbl_mid), run_time=0.35)

        # Beat 3: schematic 180 L -> return to blood + 1 to 2 L urine
        self.at("adult kidneys")
        plant_flow.clear_updaters()
        split_title = T("Both kidneys, per day", size=30, color=TEXT, weight=BOLD).move_to([0.4, 2.2, 0])

        main_stream = Rectangle(width=4.6, height=1.25, stroke_color=BLUE_FLUID, stroke_width=2.5,
                                fill_color=BLUE_FLUID, fill_opacity=0.65).move_to([-2.7, -0.1, 0])
        lbl_180 = T("about 180 L filtered", size=26, color=WHITE_REF, weight=BOLD).move_to(main_stream)

        ret_stream = Polygon(
            [-0.4, 0.52, 0], [3.5, 1.35, 0], [3.5, 0.25, 0], [-0.4, -0.45, 0],
            stroke_color=BLUE_FLUID, stroke_width=2.0, fill_color=BLUE_FLUID, fill_opacity=0.55,
        )
        blood_recv = Rectangle(width=1.8, height=1.18, stroke_color=RED_BLOOD, stroke_width=2.5,
                               fill_color=RED_BLOOD, fill_opacity=0.72).move_to([4.4, 0.80, 0])
        lbl_ret = T("returned to blood", size=24, color=WHITE_REF).next_to(blood_recv, UP, buff=0.16)

        urine_stream = Polygon(
            [-0.4, -0.48, 0], [3.5, -1.35, 0], [3.5, -1.52, 0], [-0.4, -0.70, 0],
            stroke_color=BLUE_FLUID, stroke_width=2.0, fill_color=BLUE_FLUID, fill_opacity=0.82,
        )
        lbl_urine = T("1 to 2 L urine", size=26, color=BLUE_FLUID, weight=BOLD).next_to(urine_stream, RIGHT, buff=0.22)

        ret_path = VMobject(stroke_opacity=0).set_points_as_corners([[-4.8, 0.10, 0], [-0.4, 0.10, 0], [5.0, 0.80, 0]])
        ret_dots = make_path_flow(ret_path, 9, BLUE_FLUID, radius=0.072, speed=0.20,
                                  stroke_color=WHITE_REF, stroke_width=0.6)
        u_path = VMobject(stroke_opacity=0).set_points_as_corners([[-4.8, -0.58, 0], [-0.4, -0.58, 0], [3.4, -1.43, 0]])
        u_dots = make_path_flow(u_path, 5, BLUE_FLUID, radius=0.056, speed=0.16, seed=1)

        split_group = VGroup(
            split_title, main_stream, lbl_180, ret_stream, blood_recv, lbl_ret,
            urine_stream, lbl_urine, ret_path, ret_dots, u_path, u_dots,
        )

        self.play(
            FadeOut(plant_all), FadeOut(lbl_in), FadeOut(lbl_out), FadeOut(lbl_mid),
            FadeIn(split_group),
            run_time=0.8,
        )
        self.finish()


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 3: High school — Micropuncture (Hex hops Grade 7 -> High school)
# ═════════════════════════════════════════════════════════════════════════════
class S03HsMicropuncture(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        sc_tag = scope_tag("schematic")
        neph = build_nephron(center=(-0.85, -0.25, 0), scale=1.08, with_vial=True, show_flow=True, flow_speed=0.17)
        self.add(badge, sc_tag, neph)

        # Hop on first spoken words
        self.at("micropuncture uses a", lead=0.0)
        hop_badge(self, badge, 0, 1)

        # Microscope lens framing the cup around the filter
        lens_ring = Circle(radius=0.95, stroke_color=TEXT, stroke_width=3.5,
                           fill_color=BLUE_FLUID, fill_opacity=0.08).move_to(neph.filter_center)
        lens_lbl = T("microscope", size=24, color=TEXT).next_to(lens_ring, UP, buff=0.14)

        # Fine glass pipette entering the CUP (just past the filter)
        cup_tip = neph.cup_pt
        pip_shaft = Polygon(
            cup_tip + np.array([0.0, 0.0, 0]),
            cup_tip + np.array([0.95, 1.55, 0]),
            cup_tip + np.array([1.18, 1.42, 0]),
            cup_tip + np.array([0.08, -0.05, 0]),
            stroke_color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.16,
        )
        pip_fluid = Polygon(
            cup_tip + np.array([0.06, 0.02, 0]),
            cup_tip + np.array([0.55, 0.85, 0]),
            cup_tip + np.array([0.67, 0.78, 0]),
            cup_tip + np.array([0.10, -0.01, 0]),
            stroke_width=0, fill_color=BLUE_FLUID, fill_opacity=0.78,
        )
        pip_lbl = T("micropuncture", size=26, color=TEXT, weight=BOLD).next_to(pip_shaft, RIGHT, buff=0.16).shift(UP * 0.25)

        self.at("fine glass pipette")
        self.play(FadeIn(lens_ring), FadeIn(lens_lbl), run_time=0.5)
        self.play(FadeIn(pip_shaft, shift=DL * 0.4), run_time=0.55)
        self.play(FadeIn(pip_fluid), FadeIn(pip_lbl), run_time=0.45)

        # Sugar dots shine in the drop, then compare side by side with zero-sugar urine
        self.at("sugar there")
        drop_circle = Circle(radius=0.38, stroke_color=TEXT, stroke_width=2.6,
                             fill_color=BLUE_FLUID, fill_opacity=0.72).move_to(cup_tip + UP * 0.15 + RIGHT * 1.95)
        rng = np.random.default_rng(31)
        sugar_dots = VGroup(*[
            Dot(drop_circle.get_center() + np.array([rng.uniform(-0.19, 0.19), rng.uniform(-0.19, 0.19), 0]),
                radius=0.062, color=ORANGE_SUGAR)
            for _ in range(5)
        ])
        sugar_lbl = T("sugar", size=26, color=ORANGE_SUGAR, weight=BOLD).next_to(drop_circle, UP, buff=0.16)
        self.play(FadeIn(drop_circle), FadeIn(sugar_dots), FadeIn(sugar_lbl), run_time=0.55)

        # Move sample drop to right bench beside urine vial
        bench_drop_pos = np.array([4.10, 0.45, 0])
        bench_urine_pos = np.array([5.55, 0.45, 0])
        lbl_past = T("just past\nfilter", size=24, color=TEXT).move_to([4.10, -0.35, 0])
        lbl_urine_cmp = T("urine", size=24, color=BLUE_FLUID).move_to([5.55, -0.22, 0])
        zero_lbl = T("0 sugar", size=22, color=ORANGE_SUGAR).move_to([5.55, -0.62, 0])

        urine_cmp = VGroup(
            Rectangle(width=0.46, height=0.48, stroke_width=0, fill_color=BLUE_FLUID, fill_opacity=0.80).shift(DOWN * 0.12),
            RoundedRectangle(corner_radius=0.05, width=0.56, height=0.80,
                             stroke_color=TEXT, stroke_width=2.6, fill_color=BG, fill_opacity=0.0),
        ).move_to(bench_urine_pos)

        self.play(
            VGroup(drop_circle, sugar_dots).animate.move_to(bench_drop_pos),
            sugar_lbl.animate.next_to(bench_drop_pos, UP, buff=0.52),
            FadeIn(urine_cmp), FadeIn(lbl_past), FadeIn(lbl_urine_cmp), FadeIn(zero_lbl),
            run_time=0.85,
        )

        # Tubule label + ORANGE arrows carrying sugar dots back into RED vessel
        self.at("tubule")
        tubule_lbl = T("tubule", size=26, color=BLUE_FLUID, weight=BOLD).next_to(neph.P(0.85, -1.45), DOWN, buff=0.22)
        self.play(FadeIn(tubule_lbl), run_time=0.4)

        self.at("took it back")
        reabs_xs = [0.25, 0.85, 1.45]
        s_arrows = VGroup(*[
            Arrow(neph.P(x, -1.38), neph.P(x, -0.98), buff=0.04,
                  color=ORANGE_SUGAR, stroke_width=3.8, max_tip_length_to_length_ratio=0.35)
            for x in reabs_xs
        ])
        s_movers = VGroup(*[Dot(neph.P(x, -1.42), radius=0.068, color=ORANGE_SUGAR) for x in reabs_xs])
        self.play(FadeIn(s_arrows), FadeIn(s_movers), run_time=0.35)
        self.play(*[m.animate.move_to(neph.P(x, -0.95)) for m, x in zip(s_movers, reabs_xs)], run_time=0.9)
        self.finish()


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 4: High school — Clearance & Inulin
# ═════════════════════════════════════════════════════════════════════════════
class S04HsClearance(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc_tag = scope_tag("schematic")
        neph = build_nephron(center=(-1.75, -0.35, 0), scale=0.86, with_vial=True, show_flow=True, flow_speed=0.16)
        self.add(badge, sc_tag, neph)

        # Beat 1: RED plasma tube and BLUE urine cup on the right bench
        self.at("urine and plasma")
        px_tube, ux_cup = 2.90, 5.40
        plasma_tube = RoundedRectangle(corner_radius=0.08, width=1.15, height=2.55,
                                       stroke_color=TEXT, stroke_width=2.8, fill_color=BG, fill_opacity=0.0).move_to([px_tube, 0.35, 0])
        plasma_liq = Rectangle(width=1.02, height=2.05, stroke_width=0,
                               fill_color=RED_BLOOD, fill_opacity=0.58).align_to(plasma_tube, DOWN).shift(UP * 0.06)
        plasma_liq.move_to([px_tube, plasma_liq.get_y(), 0])
        lbl_plasma = T("plasma", size=26, color=RED_BLOOD, weight=BOLD).next_to(plasma_tube, UP, buff=0.16)

        urine_cup = RoundedRectangle(corner_radius=0.08, width=1.15, height=1.25,
                                     stroke_color=TEXT, stroke_width=2.8, fill_color=BG, fill_opacity=0.0).move_to([ux_cup, -0.30, 0])
        urine_liq = Rectangle(width=1.02, height=0.85, stroke_width=0,
                              fill_color=BLUE_FLUID, fill_opacity=0.68).align_to(urine_cup, DOWN).shift(UP * 0.06)
        urine_liq.move_to([ux_cup, urine_liq.get_y(), 0])
        lbl_urine = T("one minute\nof urine", size=24, color=BLUE_FLUID, weight=BOLD).next_to(urine_cup, DOWN, buff=0.18)

        self.play(
            FadeIn(plasma_liq), FadeIn(plasma_tube), FadeIn(lbl_plasma),
            FadeIn(urine_liq), FadeIn(urine_cup), FadeIn(lbl_urine),
            run_time=0.8,
        )

        # Beat 2: Dashed outline marks virtual volume holding same GREEN dot count (6 vs 6)
        self.at("plasma volume that held")
        rng = np.random.default_rng(42)
        p_dots_in = VGroup(*[
            Dot([px_tube + rng.uniform(-0.34, 0.34), -0.45 + (i * 0.16), 0], radius=0.065, color=GREEN_INULIN)
            for i in range(6)
        ])
        p_dots_other = VGroup(*[
            Dot([px_tube + rng.uniform(-0.34, 0.34), 0.65 + (i * 0.16), 0], radius=0.065, color=GREEN_INULIN)
            for i in range(4)
        ])
        u_dots = VGroup(*[
            Dot([ux_cup + rng.uniform(-0.34, 0.34), -0.78 + (i * 0.115), 0], radius=0.065, color=GREEN_INULIN)
            for i in range(6)
        ])
        dashed_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.06, width=1.32, height=1.08,
                             stroke_color=GREEN_INULIN, stroke_width=3.2).move_to([px_tube, -0.05, 0]),
            num_dashes=22,
        )
        virt_lbl = T("clearance\n(a virtual volume)", size=22, color=GREEN_INULIN, weight=BOLD).next_to(plasma_tube, DOWN, buff=0.18)

        self.play(
            FadeIn(p_dots_in), FadeIn(p_dots_other), FadeIn(u_dots),
            Create(dashed_box), FadeIn(virt_lbl),
            run_time=0.9,
        )

        # Beat 3: Inulin filters freely, splits between RED vessel & BLUE tubule, no wall arrows
        self.at("inulin filters freely")
        inulin_lbl = T("inulin", size=26, color=GREEN_INULIN, weight=BOLD).next_to(neph.filter_center, UP, buff=0.88)
        inulin_blood = make_path_flow(neph.blood_path, 5, GREEN_INULIN, radius=0.056, speed=0.18, seed=1)
        inulin_tube = make_path_flow(neph.tubule, 5, GREEN_INULIN, radius=0.056, speed=0.16, seed=3)
        self.play(FadeIn(inulin_lbl), FadeIn(inulin_blood), FadeIn(inulin_tube), run_time=0.7)

        # Beat 4: GFR label + unscaled schematic gauge (no number)
        self.at("glomerular filtration rate")
        gfr_lbl = T("GFR = plasma filtered per minute", size=26, color=WHITE_REF, weight=BOLD).move_to([0.2, 2.55, 0])
        gauge_t = ValueTracker(0.18)
        gauge_c = np.array([-3.35, -2.55, 0])
        g_track = Arc(radius=0.58, start_angle=PI, angle=-PI, arc_center=gauge_c, stroke_color=GREY, stroke_width=8)
        g_arc = always_redraw(lambda: Arc(
            radius=0.58, start_angle=PI, angle=-PI * float(np.clip(gauge_t.get_value(), 0.01, 1.0)),
            arc_center=gauge_c, stroke_color=WHITE_REF, stroke_width=8,
        ))
        g_needle = always_redraw(lambda: Line(
            gauge_c,
            gauge_c + 0.46 * np.array([np.cos(PI - PI * gauge_t.get_value()), np.sin(PI - PI * gauge_t.get_value()), 0]),
            color=WHITE_REF, stroke_width=4,
        ))
        g_txt = T("GFR", size=22, color=WHITE_REF).next_to(g_track, DOWN, buff=0.10)
        self.play(FadeIn(gfr_lbl), FadeIn(g_track), FadeIn(g_arc), FadeIn(g_needle), FadeIn(g_txt), run_time=0.6)
        self.play(gauge_t.animate.set_value(0.68), run_time=1.8, rate_func=smooth)
        self.finish()


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 5: High school — Freezing-point Osmometry
# ═════════════════════════════════════════════════════════════════════════════
class S05HsOsmometry(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc_tag = scope_tag("schematic")
        neph = build_nephron(center=(-3.8, -0.55, 0), scale=0.62, with_vial=True, show_flow=True, flow_speed=0.16)
        title = T("freezing-point osmometry", size=30, color=WHITE_REF, weight=BOLD).move_to([1.5, 2.75, 0])
        self.add(badge, sc_tag, neph, title)

        # Cooling stage on right bench
        stage = RoundedRectangle(corner_radius=0.12, width=6.6, height=0.45,
                                 stroke_color=WHITE_REF, stroke_width=2.6,
                                 fill_color="#233242", fill_opacity=0.92).move_to([2.0, -1.65, 0])
        moving_drop = Dot(neph.vial.get_center(), radius=0.12, color=BLUE_FLUID)
        self.play(FadeIn(stage), FadeIn(moving_drop), run_time=0.4)
        self.play(moving_drop.animate.move_to([0.4, -1.0, 0]), run_time=0.65)
        self.play(FadeOut(moving_drop), run_time=0.2)

        # Two equal-size BLUE drops: few (4) vs many (14) GRAY outlined dots
        drop_l_pos = np.array([0.45, -0.55, 0])
        drop_r_pos = np.array([3.65, -0.55, 0])
        drop_l = Circle(radius=0.82, stroke_color=BLUE_FLUID, stroke_width=3.2,
                        fill_color=BLUE_FLUID, fill_opacity=0.42).move_to(drop_l_pos)
        drop_r = Circle(radius=0.82, stroke_color=BLUE_FLUID, stroke_width=3.2,
                        fill_color=BLUE_FLUID, fill_opacity=0.42).move_to(drop_r_pos)

        rng = np.random.default_rng(55)
        def make_outlined_dots(center, n):
            pts = []
            while len(pts) < n:
                rx, ry = rng.uniform(-0.56, 0.56), rng.uniform(-0.56, 0.56)
                if rx * rx + ry * ry < 0.58 ** 2:
                    if all((rx - px) ** 2 + (ry - py) ** 2 > 0.19 ** 2 for px, py in pts):
                        pts.append((rx, ry))
            return VGroup(*[
                Circle(radius=0.075, stroke_color=GRAY_DOT, stroke_width=2.4,
                       fill_color=BG, fill_opacity=0.5).move_to(center + np.array([px, py, 0]))
                for px, py in pts
            ])

        dots_few = make_outlined_dots(drop_l_pos, 4)
        dots_many = make_outlined_dots(drop_r_pos, 14)
        same_lbl = T("same water", size=24, color=BLUE_FLUID).move_to([2.05, -2.25, 0])

        self.at("dissolved particles")
        self.play(
            FadeIn(drop_l), FadeIn(dots_few),
            FadeIn(drop_r), FadeIn(dots_many),
            FadeIn(same_lbl),
            run_time=0.85,
        )

        # WHITE thermometers driven by ValueTrackers (no numbers)
        tl = ValueTracker(0.88)   # normalized height 0..1
        tr = ValueTracker(0.88)
        tx_l, tx_r = -0.95, 2.25
        ty0, ty1 = -1.25, 1.45

        def make_therm(x, tracker):
            outline = RoundedRectangle(corner_radius=0.08, width=0.26, height=ty1 - ty0,
                                       stroke_color=WHITE_REF, stroke_width=2.6, fill_color=BG, fill_opacity=0.9).move_to([x, (ty0 + ty1) / 2, 0])
            bulb = Circle(radius=0.20, stroke_color=WHITE_REF, stroke_width=2.6, fill_color=WHITE_REF, fill_opacity=0.9).move_to([x, ty0 - 0.12, 0])
            col = always_redraw(lambda: Rectangle(
                width=0.14, height=max(0.05, tracker.get_value() * (ty1 - ty0 - 0.10)),
                stroke_width=0, fill_color=WHITE_REF, fill_opacity=0.92,
            ).move_to([x, ty0 + 0.05 + max(0.05, tracker.get_value() * (ty1 - ty0 - 0.10)) / 2, 0]))
            return VGroup(outline, bulb, col)

        th_l = make_therm(tx_l, tl)
        th_r = make_therm(tx_r, tr)

        # Osmolality indicator bars (set only as each drop freezes)
        osmo_l_lbl = T("osmolality", size=22, color=WHITE_REF).move_to([0.45, 0.72, 0])
        osmo_r_lbl = T("osmolality", size=22, color=WHITE_REF).move_to([3.65, 0.72, 0])
        bar_l_bg = Rectangle(width=1.4, height=0.22, stroke_color=GREY, stroke_width=2.0).move_to([0.45, 1.12, 0])
        bar_r_bg = Rectangle(width=1.4, height=0.22, stroke_color=GREY, stroke_width=2.0).move_to([3.65, 1.12, 0])
        bar_l_fill = Rectangle(width=0.40, height=0.18, stroke_width=0, fill_color=WHITE_REF, fill_opacity=0.92).align_to(bar_l_bg, LEFT).shift(RIGHT * 0.02)
        bar_l_fill.move_to([bar_l_fill.get_x(), bar_l_bg.get_y(), 0])
        bar_r_fill = Rectangle(width=1.22, height=0.18, stroke_width=0, fill_color=WHITE_REF, fill_opacity=0.92).align_to(bar_r_bg, LEFT).shift(RIGHT * 0.02)
        bar_r_fill.move_to([bar_r_fill.get_x(), bar_r_bg.get_y(), 0])

        self.at("more particles lower")
        self.play(FadeIn(th_l), FadeIn(th_r), run_time=0.45)

        # Both cool together; few-particle drop freezes FIRST at higher mark (0.48)
        self.play(tl.animate.set_value(0.48), tr.animate.set_value(0.48), run_time=1.8, rate_func=linear)
        freeze_mark_l = Line([tx_l - 0.22, ty0 + 0.48 * (ty1 - ty0), 0], [tx_l + 0.22, ty0 + 0.48 * (ty1 - ty0), 0],
                             color=BLUE_FLUID, stroke_width=3.5)
        self.play(
            drop_l.animate.set_fill(color="#CDEEFF", opacity=0.78).set_stroke(color=WHITE_REF),
            FadeIn(freeze_mark_l),
            FadeIn(osmo_l_lbl), FadeIn(bar_l_bg), FadeIn(bar_l_fill),
            run_time=0.55,
        )

        # Many-particle drop freezes LATER at lower mark (0.20)
        self.play(tr.animate.set_value(0.20), run_time=1.5, rate_func=linear)
        freeze_mark_r = Line([tx_r - 0.22, ty0 + 0.20 * (ty1 - ty0), 0], [tx_r + 0.22, ty0 + 0.20 * (ty1 - ty0), 0],
                             color=BLUE_FLUID, stroke_width=3.5)
        self.play(
            drop_r.animate.set_fill(color="#CDEEFF", opacity=0.78).set_stroke(color=WHITE_REF),
            FadeIn(freeze_mark_r),
            FadeIn(osmo_r_lbl), FadeIn(bar_r_bg), FadeIn(bar_r_fill),
            run_time=0.55,
        )
        self.finish()


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 6: High school — Common Uses (objects only, no people)
# ═════════════════════════════════════════════════════════════════════════════
class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc_tag = scope_tag("schematic")
        self.add(badge, sc_tag)

        # 1. Clinic chart with small GFR gauge (position board first, then dynamic always_redraw)
        chart_board = RoundedRectangle(corner_radius=0.12, width=2.2, height=2.1,
                                       stroke_color=TEXT, stroke_width=2.8, fill_color="#1A202C", fill_opacity=0.92).move_to([-4.05, -0.05, 0])
        chart_clip = RoundedRectangle(corner_radius=0.05, width=0.8, height=0.22,
                                      stroke_color=GREY, stroke_width=2.0, fill_color=GREY, fill_opacity=0.8).next_to(chart_board, UP, buff=-0.10)
        g_t = ValueTracker(0.2)
        gc = chart_board.get_center() + DOWN * 0.28
        g_arc_bg = Arc(radius=0.62, start_angle=PI, angle=-PI, arc_center=gc, stroke_color=GREY, stroke_width=7)
        g_arc = always_redraw(lambda: Arc(radius=0.62, start_angle=PI, angle=-PI * float(np.clip(g_t.get_value(), 0.02, 1.0)),
                                          arc_center=chart_board.get_center() + DOWN * 0.28, stroke_color=GREEN_INULIN, stroke_width=7))
        g_n = always_redraw(lambda: Line(
            chart_board.get_center() + DOWN * 0.28,
            chart_board.get_center() + DOWN * 0.28 + 0.50 * np.array([np.cos(PI - PI * g_t.get_value()), np.sin(PI - PI * g_t.get_value()), 0]),
            color=WHITE_REF, stroke_width=3.5,
        ))
        g_lbl = T("GFR", size=22, color=WHITE_REF).next_to(g_arc_bg, DOWN, buff=0.12)
        lbl1 = T("kidney doctor", size=28, color=TEXT, weight=BOLD).next_to(chart_board, DOWN, buff=0.30)
        g1 = VGroup(chart_board, chart_clip, g_arc_bg, g_lbl, lbl1)

        # 2. Bench osmometer with BLUE vial
        osmo_box = RoundedRectangle(corner_radius=0.12, width=2.2, height=1.5,
                                    stroke_color=WHITE_REF, stroke_width=2.6, fill_color="#1A202C", fill_opacity=0.92)
        osmo_screen = Rectangle(width=1.1, height=0.52, stroke_color=BLUE_FLUID, stroke_width=2.0,
                                fill_color=BLUE_FLUID, fill_opacity=0.22).move_to(osmo_box.get_center() + LEFT * 0.3 + UP * 0.15)
        osmo_vial = VGroup(
            RoundedRectangle(corner_radius=0.04, width=0.38, height=0.72, stroke_color=TEXT, stroke_width=2.2, fill_color=BG),
            Rectangle(width=0.30, height=0.42, stroke_width=0, fill_color=BLUE_FLUID, fill_opacity=0.78).shift(DOWN * 0.11),
        ).move_to(osmo_box.get_center() + RIGHT * 0.65 + UP * 0.15)
        osmo_line = Line(osmo_screen.get_left() + RIGHT * 0.12, osmo_screen.get_right() + LEFT * 0.12,
                         color=WHITE_REF, stroke_width=3.0)
        obj2 = VGroup(osmo_box, osmo_screen, osmo_line, osmo_vial)
        lbl2 = T("lab technician", size=28, color=TEXT, weight=BOLD).next_to(obj2, DOWN, buff=0.28)
        g2 = VGroup(obj2, lbl2).move_to([0.0, -0.58, 0])

        # 3. Pill bottle beside RED plasma vial and BLUE urine vial
        bottle = RoundedRectangle(corner_radius=0.08, width=0.92, height=1.42,
                                  stroke_color=GOLD, stroke_width=2.6, fill_color=GOLD, fill_opacity=0.24)
        cap = RoundedRectangle(corner_radius=0.04, width=0.98, height=0.28,
                               stroke_color=TEXT, stroke_width=2.2, fill_color=TEXT, fill_opacity=0.85).next_to(bottle, UP, buff=0.02)
        pv = RoundedRectangle(corner_radius=0.04, width=0.42, height=0.95, stroke_color=TEXT, stroke_width=2.2,
                              fill_color=RED_BLOOD, fill_opacity=0.68).next_to(bottle, RIGHT, buff=0.22).align_to(bottle, DOWN)
        uv = RoundedRectangle(corner_radius=0.04, width=0.42, height=0.95, stroke_color=TEXT, stroke_width=2.2,
                              fill_color=BLUE_FLUID, fill_opacity=0.68).next_to(pv, RIGHT, buff=0.14).align_to(bottle, DOWN)
        obj3 = VGroup(bottle, cap, pv, uv)
        lbl3 = T("pharmacologist", size=28, color=TEXT, weight=BOLD).next_to(obj3, DOWN, buff=0.28)
        g3 = VGroup(obj3, lbl3).move_to([4.05, -0.45, 0])

        self.at("kidney doctors")
        self.play(FadeIn(g1, scale=0.9), run_time=0.55)
        self.add(g_arc, g_n)
        self.play(g_t.animate.set_value(0.72), run_time=1.4, rate_func=smooth)

        self.at("lab technicians")
        self.play(FadeIn(g2, scale=0.9), run_time=0.55)
        self.play(osmo_line.animate.shift(DOWN * 0.14), run_time=1.3, rate_func=smooth)

        self.at("pharmacologists")
        self.play(FadeIn(g3, scale=0.9), run_time=0.55)
        self.play(g_t.animate.set_value(0.58), run_time=1.2, rate_func=there_and_back)
        self.finish()


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 7: College — Clearance Formula (Hex hops High school -> College)
# ═════════════════════════════════════════════════════════════════════════════
class S07ColFormula(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc_tag = scope_tag("schematic")
        neph = build_nephron(center=(-3.85, -0.65, 0), scale=0.64, with_vial=True, show_flow=True, flow_speed=0.17)
        self.add(badge, sc_tag, neph)

        self.at("urine concentration times", lead=0.0)
        hop_badge(self, badge, 1, 2)

        # WHITE formula panel on the right
        panel = RoundedRectangle(corner_radius=0.16, width=7.3, height=4.7,
                                 stroke_color=GREY, stroke_width=2.6, fill_color="#141923", fill_opacity=0.88).move_to([2.45, -0.15, 0])
        self.play(FadeIn(panel), run_time=0.45)

        u_sym = M("U", size=54, color=WHITE_REF).move_to([1.38, 0.55, 0])
        u_sub = T("urine\nconcentration", size=22, color=TEXT, line_spacing=0.92).next_to(u_sym, UP, buff=0.14)

        times_v = M("× V", size=54, color=WHITE_REF).move_to([3.45, 0.55, 0])
        v_sub = T("urine flow\nper minute", size=22, color=TEXT, line_spacing=0.92).next_to(times_v, UP, buff=0.14)

        amt_brace = Line([0.80, 0.08, 0], [4.18, 0.08, 0], color=WHITE_REF, stroke_width=3.5)
        amt_lbl = T("amount leaving per minute", size=24, color=GOLD).move_to([2.45, 2.58, 0])

        p_sym = M("P", size=54, color=WHITE_REF).move_to([2.50, -0.78, 0])
        p_sub = T("plasma concentration", size=24, color=TEXT).next_to(p_sym, DOWN, buff=0.16)

        c_eq = M("C =", size=54, color=WHITE_REF).move_to([-0.10, 0.08, 0])
        c_lbl = T("clearance", size=24, color=WHITE_REF).next_to(c_eq, DOWN, buff=0.28)
        unit_tag = M("mL/min", size=26, color=GOLD).move_to([5.15, 0.08, 0])

        self.play(FadeIn(u_sym), FadeIn(u_sub), run_time=0.55)
        self.at("times urine flow")
        self.play(FadeIn(times_v), FadeIn(v_sub), run_time=0.55)
        self.at("amount leaving")
        self.play(Create(amt_brace), FadeIn(amt_lbl), run_time=0.65)
        self.at("divide by plasma")
        self.play(FadeIn(p_sym), FadeIn(p_sub), run_time=0.6)
        self.at("for clearance")
        self.play(FadeIn(c_eq), FadeIn(c_lbl), FadeIn(unit_tag), run_time=0.6)
        self.finish()


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 8: College — Inulin Math & Bar Chart
# ═════════════════════════════════════════════════════════════════════════════
class S08ColMath(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        sc_tag = scope_tag("Schematic example")
        neph = build_nephron(center=(-3.85, -0.75, 0), scale=0.62, with_vial=True, show_flow=True, flow_speed=0.16)
        self.add(badge, sc_tag, neph)

        # Compact formula panel at top right (same symbols)
        f_box = RoundedRectangle(corner_radius=0.14, width=7.55, height=1.85,
                                 stroke_color=GREY, stroke_width=2.4, fill_color="#141923", fill_opacity=0.88).move_to([2.35, 2.38, 0])
        f_eq = M("C = (U × V) ÷ P", size=34, color=WHITE_REF).move_to([2.35, 2.78, 0])
        self.add(f_box, f_eq)

        # Values slotting in GREEN (arranged cleanly with generous spacing inside f_box)
        u_val = M("U = 30 mg/mL", size=22, color=GREEN_INULIN)
        p_val = M("P = 0.5 mg/mL", size=22, color=GREEN_INULIN)
        v_val = M("V = 2 mL/min", size=22, color=GREEN_INULIN)
        vals_row = VGroup(u_val, p_val, v_val).arrange(RIGHT, buff=0.36).move_to([2.35, 1.98, 0])

        self.at("urine inulin is 30")
        self.play(FadeIn(u_val, shift=UP * 0.12), run_time=0.5)
        self.at("plasma inulin 0")
        self.play(FadeIn(p_val, shift=UP * 0.12), run_time=0.55)
        self.at("at 2 milliliters")
        self.play(FadeIn(v_val, shift=UP * 0.12), run_time=0.55)

        # Resolve numerator -> 60 mg/min, then division -> 120 mL/min
        num_eq = M("30 × 2 = 60 mg/min", size=32, color=GREEN_INULIN).move_to([2.35, 2.78, 0])
        self.at("30 times 2")
        self.play(swap(f_eq, num_eq, run_time=0.55))

        res_eq = M("60 ÷ 0.5 = 120 mL/min", size=32, color=WHITE_REF).move_to([2.35, 2.78, 0])
        self.at("divided by 0")
        self.play(swap(num_eq, res_eq, run_time=0.55))

        # Clearance bar chart below
        chart, gfr_line, gfr_lbl = build_clearance_chart(box=(-0.65, 5.15, -2.15, 0.85))
        inulin_t = ValueTracker(0.0)
        inulin_bar = make_live_bar(chart, 0.85, 0.95, inulin_t, GREEN_INULIN)
        inulin_lbl = T("inulin", size=24, color=GREEN_INULIN, weight=BOLD).move_to([chart.pt(0.85, 0)[0], -2.52, 0])
        inulin_num = always_redraw(lambda: M(f"{inulin_t.get_value():.0f}", size=24, color=GREEN_INULIN).move_to(
            [chart.pt(0.85, 0)[0], chart.pt(0.85, max(inulin_t.get_value(), 0))[1] + 0.25, 0]
        ))

        self.play(Create(chart), FadeIn(inulin_bar), FadeIn(inulin_lbl), FadeIn(inulin_num), run_time=0.65)
        self.at("gfr is 120")
        self.play(inulin_t.animate.set_value(120.0), run_time=1.35, rate_func=smooth)
        self.play(FadeOut(inulin_num), Create(gfr_line), FadeIn(gfr_lbl), run_time=0.55)
        self.finish()


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 9: College — Predict (300 vs 120 mL/min)
# ═════════════════════════════════════════════════════════════════════════════
def build_s09_world():
    """Shared world builder for s09_col_predict and s10_pause so the handoff is seamless."""
    neph = build_nephron(center=(-3.85, -0.55, 0), scale=0.66, with_vial=True, show_flow=True, flow_speed=0.14)
    chart, gfr_line, gfr_lbl = build_clearance_chart(box=(-0.65, 5.15, -1.85, 1.45))

    inulin_y0, inulin_y1 = chart.pt(0.85, 0)[1], chart.pt(0.85, 120)[1]
    inulin_bar = Rectangle(width=0.95, height=inulin_y1 - inulin_y0,
                           fill_color=GREEN_INULIN, fill_opacity=0.88,
                           stroke_color=GREEN_INULIN, stroke_width=2.0).move_to([chart.pt(0.85, 0)[0], (inulin_y0 + inulin_y1) / 2, 0])
    inulin_lbl = T("inulin", size=24, color=GREEN_INULIN, weight=BOLD).move_to([chart.pt(0.85, 0)[0], -2.22, 0])

    # Equal question-marked arrows on tube wall (reabsorption vs secretion)
    arr_out = Arrow(neph.P(0.35, -1.42), neph.P(0.35, -0.96), buff=0.04,
                    color=TEAL_UNKNOWN, stroke_width=3.8, max_tip_length_to_length_ratio=0.35)
    q_out = T("?", size=24, color=TEAL_UNKNOWN, weight=BOLD).next_to(neph.P(0.35, -1.52), DOWN, buff=0.12)
    arr_in = Arrow(neph.P(1.18, -0.96), neph.P(1.18, -1.42), buff=0.04,
                   color=TEAL_UNKNOWN, stroke_width=3.8, max_tip_length_to_length_ratio=0.35)
    q_in = T("?", size=24, color=TEAL_UNKNOWN, weight=BOLD).next_to(neph.P(1.18, -0.88), UP, buff=0.12)
    arrows = VGroup(arr_out, q_out, arr_in, q_in)

    return neph, chart, gfr_line, gfr_lbl, inulin_bar, inulin_lbl, arrows


class S09ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        sc_tag = scope_tag("Schematic example")
        neph, chart, gfr_line, gfr_lbl, inulin_bar, inulin_lbl, arrows = build_s09_world()
        self.add(badge, sc_tag, neph, chart, gfr_line, gfr_lbl, inulin_bar, inulin_lbl)

        teal_t = ValueTracker(0.0)
        teal_bar = make_live_bar(chart, 2.05, 0.95, teal_t, TEAL_UNKNOWN)
        teal_lbl = T("freely filtered\ntest substance", size=22, color=TEAL_UNKNOWN, weight=BOLD).move_to([chart.pt(2.05, 0)[0], -2.35, 0])
        teal_num = always_redraw(lambda: M(f"{teal_t.get_value():.0f}", size=24, color=TEAL_UNKNOWN).move_to(
            [chart.pt(2.05, 0)[0], chart.pt(2.05, max(teal_t.get_value(), 0))[1] + 0.25, 0]
        ))

        self.at("another freely filtered")
        self.play(FadeIn(teal_bar), FadeIn(teal_lbl), FadeIn(teal_num), run_time=0.45)
        self.play(teal_t.animate.set_value(300.0), run_time=2.2, rate_func=smooth)

        self.at("assume only filtration")
        self.play(FadeIn(arrows), run_time=0.65)

        q_card = question_card("300 vs 120 mL/min: taken back or added, overall?",
                               y=-3.12, color=GOLD, size=28, left=-6.3, max_w=10.5)
        self.at("did tubules take")
        self.play(FadeIn(q_card), run_time=0.65)
        self.finish()


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 10: Silent Predict Pause (4.5 s, no level badge)
# ═════════════════════════════════════════════════════════════════════════════
class S10Pause(PredictPause):
    QUESTION = "300 vs 120 mL/min: taken back or added, overall?"
    OPTIONS = ()
    CARD = {"y": -3.12, "size": 28, "left": -6.3, "max_w": 10.5}
    RING_AT = (5.85, -3.05, 0)
    SECONDS = 4.5

    def backdrop(self):
        neph, chart, gfr_line, gfr_lbl, inulin_bar, inulin_lbl, arrows = build_s09_world()
        y0, y1 = chart.pt(2.05, 0)[1], chart.pt(2.05, 300)[1]
        teal_bar = Rectangle(width=0.95, height=y1 - y0,
                             fill_color=TEAL_UNKNOWN, fill_opacity=0.88,
                             stroke_color=TEAL_UNKNOWN, stroke_width=2.0).move_to([chart.pt(2.05, 0)[0], (y0 + y1) / 2, 0])
        teal_lbl = T("freely filtered\ntest substance", size=22, color=TEAL_UNKNOWN, weight=BOLD).move_to([chart.pt(2.05, 0)[0], -2.35, 0])
        teal_num = M("300", size=24, color=TEAL_UNKNOWN).move_to([chart.pt(2.05, 0)[0], y1 + 0.25, 0])
        sc_tag = scope_tag("Schematic example").move_to([4.45, 3.25, 0])
        return VGroup(sc_tag, neph, chart, gfr_line, gfr_lbl, inulin_bar, inulin_lbl, teal_bar, teal_lbl, teal_num, arrows)


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 11: College — Answer (Net Secretion, 180 extra, then 1 mL/min)
# ═════════════════════════════════════════════════════════════════════════════
class S11ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        sc_tag = scope_tag("Schematic example")
        neph, chart, gfr_line, gfr_lbl, inulin_bar, inulin_lbl, arrows = build_s09_world()
        arr_out, q_out, arr_in, q_in = arrows

        teal_t = ValueTracker(300.0)
        teal_bar = make_live_bar(chart, 2.05, 0.95, teal_t, TEAL_UNKNOWN)
        teal_lbl = T("freely filtered\ntest substance", size=22, color=TEAL_UNKNOWN, weight=BOLD).move_to([chart.pt(2.05, 0)[0], -2.35, 0])
        teal_num = always_redraw(lambda: M(f"{teal_t.get_value():.0f}", size=24, color=TEAL_UNKNOWN).move_to(
            [chart.pt(2.05, 0)[0], chart.pt(2.05, max(teal_t.get_value(), 0))[1] + 0.25, 0]
        ))
        self.add(badge, sc_tag, neph, chart, gfr_line, gfr_lbl, inulin_bar, inulin_lbl,
                 teal_bar, teal_lbl, teal_num, arrows)

        # Beat 1: inward arrow lights, extra TEAL dots cross into tube, net secretion
        self.at("tubules added extra")
        sec_dots = VGroup(*[Dot(neph.P(1.18, -0.95 + i * 0.01), radius=0.068, color=TEAL_UNKNOWN) for i in range(3)])
        sec_lbl = T("net secretion", size=26, color=TEAL_UNKNOWN, weight=BOLD).move_to(neph.P(0.15, -2.28))
        self.play(
            FadeOut(arr_out), FadeOut(q_out), FadeOut(q_in),
            arr_in.animate.set_stroke(width=6.0),
            FadeIn(sec_lbl), FadeIn(sec_dots),
            run_time=0.55,
        )
        self.play(*[d.animate.move_to(neph.P(1.18, -1.42)) for d in sec_dots], run_time=0.85, lag_ratio=0.15)

        # Beat 2: bracket spans TEAL bar from 120 to 300 -> "180 mL/min extra clearance"
        self.at("300 minus 120")
        bx = chart.pt(2.05, 0)[0] + 0.62
        by0, by1 = chart.pt(2.05, 120)[1], chart.pt(2.05, 300)[1]
        bracket = VGroup(
            Line([bx - 0.10, by0, 0], [bx + 0.08, by0, 0], color=GOLD, stroke_width=3.2),
            Line([bx + 0.08, by0, 0], [bx + 0.08, by1, 0], color=GOLD, stroke_width=3.2),
            Line([bx - 0.10, by1, 0], [bx + 0.08, by1, 0], color=GOLD, stroke_width=3.2),
        )
        extra_lbl = T("180 mL/min\nextra clearance", size=22, color=GOLD, weight=BOLD).next_to(bracket, RIGHT, buff=0.12)
        self.play(Create(bracket), FadeIn(extra_lbl), run_time=0.75)

        # Beat 3: "At 1 mL/min" -> tag, shrink to 1 mL/min sliver with leader line, outward reabsorption dots
        self.at("at 1 milliliter")
        lower_tag = T("If clearance were lower", size=26, color=GOLD, weight=BOLD).move_to([2.6, 2.35, 0])
        self.play(
            FadeOut(bracket), FadeOut(extra_lbl), FadeOut(arr_in), FadeOut(sec_lbl), FadeOut(sec_dots),
            FadeOut(teal_num),
            FadeIn(lower_tag),
            teal_t.animate.set_value(1.0),
            run_time=1.35,
            rate_func=smooth,
        )
        sliver_pt = chart.pt(2.05, 1.0)
        leader = Line(sliver_pt + UP * 0.04, sliver_pt + UP * 0.52, color=TEAL_UNKNOWN, stroke_width=2.6)
        one_lbl = M("1 mL/min", size=24, color=TEAL_UNKNOWN).next_to(leader, UP, buff=0.08)

        reabs_arr = Arrow(neph.P(0.75, -1.42), neph.P(0.75, -0.96), buff=0.04,
                          color=TEAL_UNKNOWN, stroke_width=5.5, max_tip_length_to_length_ratio=0.35)
        reabs_lbl = T("reabsorbed", size=26, color=TEAL_UNKNOWN, weight=BOLD).move_to(neph.P(0.15, -2.28))
        r_dots = VGroup(*[Dot(neph.P(0.75, -1.42), radius=0.068, color=TEAL_UNKNOWN) for _ in range(3)])
        self.play(Create(leader), FadeIn(one_lbl), FadeIn(reabs_arr), FadeIn(reabs_lbl), FadeIn(r_dots), run_time=0.55)
        self.play(*[d.animate.move_to(neph.P(0.75, -0.95)) for d in r_dots], run_time=0.85, lag_ratio=0.15)
        self.finish()


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 12: Graduate — Creatinine (Hex hops College -> Graduate)
# ═════════════════════════════════════════════════════════════════════════════
class S12GradCreatinine(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        sc_tag = scope_tag("schematic")
        neph = build_nephron(center=(-3.85, -0.55, 0), scale=0.66, with_vial=True, show_flow=True, flow_speed=0.16)
        chart, gfr_line, gfr_lbl = build_clearance_chart(box=(-0.65, 5.15, -1.85, 1.45))

        in_y0, in_y1 = chart.pt(0.85, 0)[1], chart.pt(0.85, 120)[1]
        inulin_bar = Rectangle(width=0.95, height=in_y1 - in_y0,
                               fill_color=GREEN_INULIN, fill_opacity=0.88,
                               stroke_color=GREEN_INULIN, stroke_width=2.0).move_to([chart.pt(0.85, 0)[0], (in_y0 + in_y1) / 2, 0])
        inulin_lbl = T("inulin", size=24, color=GREEN_INULIN, weight=BOLD).move_to([chart.pt(0.85, 0)[0], -2.22, 0])

        self.add(badge, sc_tag, neph, chart, gfr_line, gfr_lbl, inulin_bar, inulin_lbl)

        self.at("what can fool", lead=0.0)
        hop_badge(self, badge, 2, 3)

        # Creatinine dots appear in RED vessel and filter freely into tube
        self.at("creatinine a muscle")
        cr_lbl = T("creatinine", size=26, color=PURPLE_CREAT, weight=BOLD).next_to(neph.filter_center, UP, buff=0.68)
        cr_blood = make_path_flow(neph.blood_path, 5, PURPLE_CREAT, radius=0.056, speed=0.17, seed=2)
        cr_tube = make_path_flow(neph.tubule, 4, PURPLE_CREAT, radius=0.056, speed=0.16, seed=4)
        self.play(FadeIn(cr_lbl), FadeIn(cr_blood), FadeIn(cr_tube), run_time=0.7)

        # Small PURPLE arrow secretes a few extra dots -> THEN purple bar rises just above WHITE 120 line
        self.at("tubules slightly secrete")
        sec_arr = Arrow(neph.P(0.95, -0.96), neph.P(0.95, -1.42), buff=0.04,
                        color=PURPLE_CREAT, stroke_width=4.2, max_tip_length_to_length_ratio=0.35)
        extra_dots = VGroup(*[Dot(neph.P(0.95, -0.95), radius=0.065, color=PURPLE_CREAT) for _ in range(2)])
        self.play(FadeIn(sec_arr), FadeIn(extra_dots), run_time=0.4)
        self.play(*[d.animate.move_to(neph.P(0.95, -1.42)) for d in extra_dots], run_time=0.7, lag_ratio=0.2)

        cr_t = ValueTracker(0.0)
        cr_bar = make_live_bar(chart, 2.05, 0.95, cr_t, PURPLE_CREAT)
        cr_bar_lbl = T("creatinine", size=24, color=PURPLE_CREAT, weight=BOLD).move_to([chart.pt(2.05, 0)[0], -2.22, 0])
        over_lbl = T("may overestimate\nGFR", size=22, color=PURPLE_CREAT, weight=BOLD, line_spacing=0.95).move_to([chart.pt(2.05, 0)[0] + 0.15, chart.pt(2.05, 255)[1], 0])

        self.play(FadeIn(cr_bar), FadeIn(cr_bar_lbl), run_time=0.3)
        self.play(cr_t.animate.set_value(146.0), run_time=1.35, rate_func=smooth)
        self.play(FadeIn(over_lbl), run_time=0.5)
        self.finish()


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 13: Graduate — Urea & Osmotic Pull
# ═════════════════════════════════════════════════════════════════════════════
class S13GradUrea(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        sc_tag = scope_tag("schematic")
        self.add(badge, sc_tag)

        # Beat 1: Cooling stage with YELLOW salt + LAVENDER urea dots lowering thermometer & raising osmolality
        stage = RoundedRectangle(corner_radius=0.12, width=4.6, height=0.42,
                                 stroke_color=WHITE_REF, stroke_width=2.6,
                                 fill_color="#233242", fill_opacity=0.92).move_to([0.4, -1.55, 0])
        drop = Circle(radius=1.05, stroke_color=BLUE_FLUID, stroke_width=3.2,
                      fill_color=BLUE_FLUID, fill_opacity=0.40).move_to([0.4, -0.25, 0])

        therm_t = ValueTracker(0.85)
        osmo_t = ValueTracker(0.12)
        tx = -2.25
        ty0, ty1 = -1.2, 1.35
        th_box = RoundedRectangle(corner_radius=0.08, width=0.28, height=ty1 - ty0,
                                  stroke_color=WHITE_REF, stroke_width=2.6, fill_color=BG).move_to([tx, (ty0 + ty1) / 2, 0])
        th_bulb = Circle(radius=0.22, stroke_color=WHITE_REF, stroke_width=2.6, fill_color=WHITE_REF, fill_opacity=0.95).move_to([tx, ty0 - 0.14, 0])
        th_col = always_redraw(lambda: Rectangle(
            width=0.16, height=max(0.05, therm_t.get_value() * (ty1 - ty0 - 0.12)),
            stroke_width=0, fill_color=WHITE_REF, fill_opacity=0.95,
        ).move_to([tx, ty0 + 0.06 + max(0.05, therm_t.get_value() * (ty1 - ty0 - 0.12)) / 2, 0]))
        th_grp = VGroup(th_box, th_bulb, th_col)

        o_bg = Rectangle(width=2.2, height=0.28, stroke_color=GREY, stroke_width=2.2).move_to([3.5, 0.25, 0])
        o_fill = always_redraw(lambda: Rectangle(
            width=max(0.04, osmo_t.get_value() * 2.12), height=0.22,
            stroke_width=0, fill_color=WHITE_REF, fill_opacity=0.95,
        ).move_to([o_bg.get_left()[0] + 0.04 + max(0.04, osmo_t.get_value() * 2.12) / 2, o_bg.get_y(), 0]))
        o_lbl = T("osmolality", size=26, color=WHITE_REF, weight=BOLD).next_to(o_bg, UP, buff=0.18)

        rng = np.random.default_rng(77)
        salt_dots = VGroup(*[
            Dot(drop.get_center() + np.array([rng.uniform(-0.62, 0.62), rng.uniform(-0.62, 0.62), 0]),
                radius=0.075, color=YELLOW_SALT)
            for _ in range(5)
        ])
        urea_dots = VGroup(*[
            Dot(drop.get_center() + np.array([rng.uniform(-0.62, 0.62), rng.uniform(-0.62, 0.62), 0]),
                radius=0.075, color=LAVENDER_UREA)
            for _ in range(5)
        ])
        salt_lbl = T("salt", size=24, color=YELLOW_SALT, weight=BOLD).move_to([0.4, 1.38, 0]).shift(LEFT * 0.85)
        urea_lbl = T("urea", size=24, color=LAVENDER_UREA, weight=BOLD).move_to([0.4, 1.38, 0]).shift(RIGHT * 0.85)

        beat1 = VGroup(stage, drop, th_box, th_bulb, o_bg, o_lbl)
        self.add(beat1, th_col, o_fill)

        self.at("all dissolved particles")
        self.play(FadeIn(salt_dots), FadeIn(salt_lbl),
                  therm_t.animate.set_value(0.52), osmo_t.animate.set_value(0.48), run_time=1.0)
        self.at("urea included")
        self.play(FadeIn(urea_dots), FadeIn(urea_lbl),
                  therm_t.animate.set_value(0.24), osmo_t.animate.set_value(0.86), run_time=1.0)

        # Beat 2: Case 1 — cell membrane with extra YELLOW salt outside (cannot cross) -> BLUE water arrows
        self.at("water moves toward")
        mem_x = 0.0
        membrane = DashedLine([mem_x, -1.9, 0], [mem_x, 1.65, 0], color=TEXT, stroke_width=6.0, dash_length=0.22)
        in_lbl = T("inside cell", size=26, color=TEXT).move_to([-2.4, 1.95, 0])
        out_lbl = T("outside cell", size=26, color=TEXT).move_to([2.4, 1.95, 0])

        c1_salt_in = VGroup(*[Dot([-2.1 + (i % 2) * 0.65, -0.45 + (i // 2) * 0.65, 0], radius=0.095, color=YELLOW_SALT) for i in range(2)])
        c1_salt_out = VGroup(*[Dot([1.25 + (i % 3) * 0.65, -0.85 + (i // 3) * 0.72, 0], radius=0.095, color=YELLOW_SALT) for i in range(8)])
        c1_tag = T("cannot cross freely", size=26, color=YELLOW_SALT, weight=BOLD).move_to([0.0, -2.55, 0])
        w_arrows = VGroup(*[
            Arrow([-1.0, y, 0], [1.0, y, 0], buff=0.05, color=BLUE_FLUID, stroke_width=5.5,
                  max_tip_length_to_length_ratio=0.28)
            for y in (-0.6, 0.0, 0.6)
        ])
        w_lbl = T("water", size=24, color=BLUE_FLUID, weight=BOLD).move_to([0.0, 2.02, 0])

        case1 = VGroup(membrane, in_lbl, out_lbl, c1_salt_in, c1_salt_out, c1_tag)
        self.play(FadeOut(beat1), FadeOut(th_col), FadeOut(o_fill),
                  FadeOut(salt_dots), FadeOut(urea_dots), FadeOut(salt_lbl), FadeOut(urea_lbl),
                  FadeIn(case1), run_time=0.65)
        self.play(FadeIn(w_arrows, shift=RIGHT * 0.25), FadeIn(w_lbl), run_time=0.8)

        # Beat 3: Case 2 — same membrane with extra LAVENDER urea outside -> crosses until equal (5 vs 5)
        self.at("urea crosses cell")
        c2_in = VGroup(
            Dot([-2.70, -0.75, 0], radius=0.095, color=LAVENDER_UREA),
            Dot([-1.60, -0.75, 0], radius=0.095, color=LAVENDER_UREA),
        )
        c2_movers = VGroup(
            Dot([1.05, 0.35, 0], radius=0.095, color=LAVENDER_UREA),
            Dot([1.05, -0.20, 0], radius=0.095, color=LAVENDER_UREA),
            Dot([1.05, -0.75, 0], radius=0.095, color=LAVENDER_UREA),
        )
        c2_stay = VGroup(
            Dot([1.60, 0.35, 0], radius=0.095, color=LAVENDER_UREA),
            Dot([2.70, 0.35, 0], radius=0.095, color=LAVENDER_UREA),
            Dot([2.15, -0.20, 0], radius=0.095, color=LAVENDER_UREA),
            Dot([1.60, -0.75, 0], radius=0.095, color=LAVENDER_UREA),
            Dot([2.70, -0.75, 0], radius=0.095, color=LAVENDER_UREA),
        )

        self.play(FadeOut(c1_salt_in), FadeOut(c1_salt_out), FadeOut(c1_tag), FadeOut(w_arrows), FadeOut(w_lbl),
                  FadeIn(c2_in), FadeIn(c2_movers), FadeIn(c2_stay), run_time=0.6)

        # Move 3 urea dots across so both sides hold exactly 5 in mirrored clusters
        targets = [[-2.70, 0.35, 0], [-2.15, -0.20, 0], [-1.60, 0.35, 0]]
        self.play(*[m.animate.move_to(t) for m, t in zip(c2_movers, targets)], run_time=2.0, rate_func=smooth)

        eq_tag = T("After urea equilibrates", size=28, color=LAVENDER_UREA, weight=BOLD).move_to([0.0, -2.55, 0])
        self.play(FadeIn(eq_tag), run_time=0.55)
        self.finish()


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 14: Graduate — What These Tools Enabled (3 schematic icons)
# ═════════════════════════════════════════════════════════════════════════════
class S14GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        sc_tag = scope_tag("schematic")
        self.add(badge, sc_tag)

        # 1. Filter cup with falling BLUE drop
        cup = Arc(radius=0.68, start_angle=PI, angle=PI, arc_center=[0, 0.25, 0],
                  color=TEXT, stroke_width=4.0)
        drop = Dot([0, -0.58, 0], radius=0.14, color=BLUE_FLUID)
        lbl1 = T("filtration", size=28, color=BLUE_FLUID, weight=BOLD).move_to([0, -1.55, 0])
        g1 = VGroup(cup, drop, lbl1).move_to([-4.15, -0.25, 0])

        # 2. Kidney-slice strip with computed increasing particle density toward inner tip
        strip = RoundedRectangle(corner_radius=0.14, width=1.45, height=2.25,
                                 stroke_color=TEXT, stroke_width=2.8, fill_color="#1B2230", fill_opacity=0.92)
        rng = np.random.default_rng(101)
        grad_dots = VGroup()
        for row_idx, (y_frac, count) in enumerate([(0.78, 2), (0.35, 4), (-0.12, 8), (-0.65, 14)]):
            for _ in range(count):
                dx = rng.uniform(-0.55, 0.55)
                dy = rng.uniform(-0.18, 0.18)
                grad_dots.add(Dot([dx, y_frac + dy, 0], radius=0.048, color=GRAY_DOT))
        lbl2 = T("concentration\ngradient", size=26, color=TEXT, weight=BOLD).next_to(strip, DOWN, buff=0.22)
        g2 = VGroup(strip, grad_dots, lbl2).move_to([0.0, -0.35, 0])

        # 3. Falling thirst-neuron trace beside separate still-raised osmolality dots (NOT joined)
        g3_c = np.array([4.15, -0.25, 0])
        ax_x0, ax_x1 = g3_c[0] - 1.1, g3_c[0] + 1.1
        ax_y0, ax_y1 = g3_c[1] - 0.95, g3_c[1] + 0.95
        ax = VGroup(
            Line([ax_x0, ax_y0, 0], [ax_x1, ax_y0, 0], color=GREY, stroke_width=2.6),
            Line([ax_x0, ax_y0, 0], [ax_x0, ax_y1, 0], color=GREY, stroke_width=2.6),
        )
        trace_t = ValueTracker(0.05)
        trace_fn = lambda s: g3_c[1] + 0.72 * np.exp(-2.8 * s) - 0.55
        trace = always_redraw(lambda: VMobject(stroke_color=TEAL_UNKNOWN, stroke_width=4.0).set_points_as_corners([
            [ax_x0 + s * (ax_x1 - ax_x0), trace_fn(s), 0]
            for s in np.linspace(0, max(0.05, trace_t.get_value()), 28)
        ]))
        osmo_pts = VGroup(*[
            Dot([ax_x0 + sx * (ax_x1 - ax_x0), g3_c[1] + 0.62, 0], radius=0.085, color=WHITE_REF)
            for sx in (0.18, 0.44, 0.70, 0.92)
        ])
        lbl3 = T("thirst timing", size=28, color=TEXT, weight=BOLD).next_to(ax, DOWN, buff=0.28)

        # Show filter cup immediately so frame 0 is never empty while narrator starts
        self.add(g1)
        self.at("filter first")
        self.play(drop.animate.shift(DOWN * 0.42), run_time=0.9, rate_func=smooth)

        self.at("concentration gradient")
        self.play(FadeIn(g2), run_time=0.65)

        self.at("thirst neurons quieting")
        self.play(FadeIn(ax), FadeIn(osmo_pts), FadeIn(lbl3), run_time=0.45)
        self.add(trace)
        self.play(trace_t.animate.set_value(0.98), run_time=1.8, rate_func=smooth)
        self.finish()


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 15: Close — Corner badge grows into full HopLadder (here=3)
# ═════════════════════════════════════════════════════════════════════════════
class S15Close(SpokenScene):
    def construct(self):
        sc_tag = scope_tag("schematic")
        neph = build_nephron(center=(3.7, -0.35, 0), scale=0.72, with_vial=True, show_flow=True, flow_speed=0.17)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.65,
            y_bottom=-2.85,
            spacing=1.55,
            text_w=5.55,
            hex_h=0.68,
            level_size=22,
            title_size=24,
        )
        self.add(sc_tag, lad, neph)

        # Single-word cues required by TASK.md
        self.at("testing", lead=0.0)
        self.play(FadeIn(lad.fill(0, "Test fluid at different points")), run_time=0.45)

        self.at("in", lead=0.0)
        hs_icons = VGroup(pipette_icon(0.75), vial_pair_icon(0.75), cooling_stage_icon(0.75)).arrange(RIGHT, buff=0.35)
        hs_icons.move_to([3.5, 2.05, 0])
        self.play(FadeIn(lad.fill(1, "Drops, clearance, and freezing point")), FadeIn(hs_icons), run_time=0.45)

        self.at("a", lead=0.0)
        self.play(FadeIn(lad.fill(2, "Compare clearance with GFR")), FadeOut(hs_icons), run_time=0.45)

        self.at("reveals", lead=0.0)
        self.play(FadeIn(lad.fill(3, "Creatinine and urea can mislead")), run_time=0.5)
        self.finish()


# ═════════════════════════════════════════════════════════════════════════════
# SCENE 16: Standard End Card (no level badge, no construct override)
# ═════════════════════════════════════════════════════════════════════════════
class S16End(EndCard):
    LINE = "Testing fluids in and around a kidney reveals what its hidden filters and tubes do."
