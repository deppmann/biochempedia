# ==============================================================================
# COLOUR MAP (one colour per concept, used consistently across all 15 scenes)
#   ENZYME_TEAL = "#2CC4A8"   enzymes (notched circles that bind, convert, release)
#   SUB_GREY    = "#9BA3B0"   substrate dots, no-enzyme fluid dots, substrate bar
#   PROD_AMBER  = "#F28A2E"   product diamonds, ink drops, absorbance bar, progress curves
#   BEAM_GOLD   = "#D4A843"   light beam (GOLD) and current rung accent on the HopLadder
#   RATE_BLUE   = "#5B9BFF"   starting rate, early slope line, rate curve, rate points, Km dot
#   VMAX_GREEN  = "#83C167"   Vmax ceiling line and half-Vmax guide
#   WARN_RED    = "#FC6255"   control-failure traces (background drift, assay failure, shallow slope)
#   TEXT        = "#E8EAF0"   labels, '?' chip, stopwatch, readouts, Km vertical guide, outlines
#
# WORLD picture carried through the film:
#   A clear glass cuvette (tube) holding pale liquid, paired with either a circular
#   zoom inset of TEAL enzymes converting GRAY substrate to AMBER product, a GOLD
#   light beam + meter, or a computed/schematic plot at right.
#
# WHAT CHANGES in each spoken scene (and what it is computed from):
#   s00_g7_hook       Enzymes drift, bind GRAY substrate, convert, release AMBER product;
#                     stopwatch ring sweeps once on "how fast it works" (seeded simulation).
#   s02_g7_light      AMBER ink drops fall and darken fluid; exiting GOLD beam dims and meter
#                     needle sweeps down from Beer-Lambert transmittance; drop rate doubles;
#                     5 s readout ticks appear; enzyme inset cycles.
#   s03_hs_absorbance GOLD rays cross tube; rays hitting AMBER dots are absorbed while GRAY
#                     rays pass; out readout and AMBER absorbance bar update from log10(in/out)
#                     as enzymes convert substrate to product.
#   s04_hs_velocity   Enzymes deplete GRAY substrate into AMBER product while progress curve
#                     P(t) = 1 - exp(-k*t) draws; y-axis swaps to product made; BLUE initial
#                     slope tangent overlays the early straight region.
#   s05_hs_uses       Carried tube keeps cycling gently; blood tube, capsule, milk bottle
#                     pop in one per clause and fade before the next.
#   s06_col_curve     Tube refills at increasing S; each run's BLUE slope dot flies to the
#                     rate plot; zoomed enzyme shortens idle wait while conversion stays fixed;
#                     v = Vmax*S/(Km+S) curve draws toward GREEN Vmax ceiling; Km guides drop.
#   s07_col_predict   Idealized plot v = 60*S/(4+S) draws up to S=4; Vmax=60, (4,30), 30=½×60,
#                     and vertical '?' marker at S=12 appear, then question card.
#   s09_col_answer    '90?' fades above ceiling; curve completes from S=4 to S=24; equation
#                     steps build beside plot; BLUE dot and guides lock at computed (12, 45).
#   s10_grad_controls Three cases sequentially: no-enzyme flat vs rising RED drift; active
#                     enzyme rising vs flat RED failure; 10% substrate bar drives early window
#                     for BLUE slope vs shallower long-stretch RED slope.
#   s11_grad_limits   Computed points & curves for 1× (Vmax=60) and 2× enzyme (Vmax=120) at
#                     same Km=4; then single enzyme shows substrate falling off vs converting.
#   s12_grad_enabled  Carried tube stays at left; electron-transport route map, capped vial,
#                     and enzyme+P phosphorylation with changing BLUE rate bar appear in turn.
#   s13_close         Corner badge expands to full HopLadder (here=3); compact tube+beam and
#                     rate curve sit at right; four rung titles fill on their spoken words.
# ==============================================================================
import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------------------
# Colour constants
# ------------------------------------------------------------------------------
ENZYME_TEAL = "#2CC4A8"
SUB_GREY = "#9BA3B0"
PROD_AMBER = "#F28A2E"
BEAM_GOLD = GOLD          # "#D4A843"
RATE_BLUE = "#5B9BFF"
VMAX_GREEN = GREEN        # "#83C167"
WARN_RED = RED            # "#FC6255"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------------------
# Level badge helper (kept inside x -6.3..-3.6, y 1.7..3.5)
# ------------------------------------------------------------------------------
def level_badge(level_index):
    """Mini HopLadder badge at top-left, 4 rungs, current rung GOLD + Hex + level name."""
    x_l = -5.75
    half = 0.22
    y_bot = 1.92
    sp = 0.42
    top_y = y_bot + 3 * sp
    rails = VGroup(
        Line([x_l - half, y_bot - 0.14, 0], [x_l - half, top_y + 0.28, 0], color=TEXT, stroke_width=2.5),
        Line([x_l + half, y_bot - 0.14, 0], [x_l + half, top_y + 0.28, 0], color=TEXT, stroke_width=2.5),
    )
    rungs = VGroup(*[
        Line([x_l - half, y_bot + i * sp, 0], [x_l + half, y_bot + i * sp, 0], color=TEXT, stroke_width=3.5)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line(
        [x_l - half * 0.85, y_bot + level_index * sp, 0],
        [x_l + half * 0.85, y_bot + level_index * sp, 0],
        color=BEAM_GOLD, stroke_width=4.5,
    )
    gold.layout_ok = True

    hexm = hex_mascot(0.36)
    hexm.layout_ok = True
    hexm.move_to([x_l, y_bot + level_index * sp + hexm.height / 2 + 0.03, 0])

    # Place level name to the right of the mini ladder, centered vertically on the ladder
    name = T(LEVEL_NAMES[level_index], size=32, color=BEAM_GOLD, weight=BOLD)
    if name.width > 1.70:
        name.scale(1.70 / name.width)
    name.next_to([x_l + half, (y_bot + top_y) / 2, 0], RIGHT, buff=0.20)

    g = VGroup(rails, rungs, gold, hexm, name)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hexm
    g.label = name
    g.y_bot = y_bot
    g.sp = sp
    g.x_l = x_l
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_level):
    """Animate Hex hopping up one rung, gold moving up, label swapping, subtle 1.3x pop."""
    y_target = badge.y_bot + new_level * badge.sp
    hex_target = np.array([badge.x_l, y_target + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[new_level], size=32, color=BEAM_GOLD, weight=BOLD)
    if new_label.width > 1.70:
        new_label.scale(1.70 / new_label.width)
    new_label.next_to([badge.x_l + 0.22, (badge.y_bot + badge.y_bot + 3 * badge.sp) / 2, 0], RIGHT, buff=0.20)

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(hex_target),
        badge.gold.animate.move_to([badge.x_l, y_target, 0]),
        swap(badge.label, new_label, run_time=0.6),
        run_time=0.6,
        rate_func=smooth,
    )
    badge.label = new_label
    badge.level_index = new_level
    scene.play(
        badge.hex.animate.scale(1.25),
        rate_func=there_and_back,
        run_time=0.2,
    )


# ------------------------------------------------------------------------------
# Drawing helpers (molecular-structure-free schematics)
# ------------------------------------------------------------------------------
def make_cuvette(center=ORIGIN, width=1.8, height=4.0, liquid_frac=0.78, liquid_color="#1D2B38", liquid_opacity=0.45):
    """Clear glass tube (cuvette) filled with pale liquid."""
    c = np.array(center, dtype=float)
    liq_h = height * liquid_frac
    liq = Rectangle(
        width=width - 0.14,
        height=liq_h,
        fill_color=liquid_color,
        fill_opacity=liquid_opacity,
        stroke_width=0,
    )
    liq.move_to([c[0], c[1] - height / 2 + 0.08 + liq_h / 2, 0])

    # Open-top glass walls + rounded bottom rim
    x0, x1 = c[0] - width / 2, c[0] + width / 2
    y0, y1 = c[1] - height / 2, c[1] + height / 2
    glass = VMobject(stroke_color=TEXT, stroke_width=4, fill_opacity=0)
    glass.set_points_as_corners([
        [x0 - 0.08, y1, 0],
        [x0, y1 - 0.08, 0],
        [x0, y0 + 0.18, 0],
        [x0 + 0.18, y0, 0],
        [x1 - 0.18, y0, 0],
        [x1, y0 + 0.18, 0],
        [x1, y1 - 0.08, 0],
        [x1 + 0.08, y1, 0],
    ])
    # Subtle glass highlight
    glint = Line([x0 + 0.14, y0 + 0.35, 0], [x0 + 0.14, y1 - 0.28, 0], color=TEXT, stroke_width=2, stroke_opacity=0.22)
    meniscus = Line([x0 + 0.07, liq.get_top()[1], 0], [x1 - 0.07, liq.get_top()[1], 0], color=TEXT, stroke_width=2, stroke_opacity=0.45)
    glass.layout_ok = True
    glint.layout_ok = True
    meniscus.layout_ok = True
    liq.layout_ok = True

    g = VGroup(liq, glass, glint, meniscus)
    g.liquid = liq
    g.glass = glass
    g.meniscus = meniscus
    g.inner_box = (x0 + 0.18, x1 - 0.18, y0 + 0.20, liq.get_top()[1] - 0.14)
    return g


def make_enzyme(radius=0.28, color=ENZYME_TEAL, angle=0.0):
    """Notched-circle enzyme (Pac-Man / cup shape) that grips a substrate dot."""
    e = AnnularSector(
        inner_radius=0.0,
        outer_radius=radius,
        angle=TAU * 0.78,
        start_angle=angle + TAU * 0.11,
        fill_color=color,
        fill_opacity=0.92,
        stroke_color=TEXT,
        stroke_width=1.5,
    )
    e.layout_ok = True
    return e


def make_substrate(radius=0.085, color=SUB_GREY):
    d = Dot(radius=radius, color=color)
    d.layout_ok = True
    return d


def make_product(size=0.17, color=PROD_AMBER):
    d = Square(side_length=size * 0.72, fill_color=color, fill_opacity=1.0, stroke_color=TEXT, stroke_width=1.0)
    d.rotate(PI / 4)
    d.layout_ok = True
    return d


def make_flashlight(center=ORIGIN, scale=1.0):
    """Simple side-facing flashlight icon pointing RIGHT."""
    c = np.array(center, dtype=float)
    body = RoundedRectangle(corner_radius=0.08, width=0.95 * scale, height=0.42 * scale,
                            fill_color="#2A3240", fill_opacity=1.0, stroke_color=TEXT, stroke_width=2.5)
    head = Polygon(
        [0.47 * scale, 0.21 * scale, 0],
        [0.82 * scale, 0.36 * scale, 0],
        [0.82 * scale, -0.36 * scale, 0],
        [0.47 * scale, -0.21 * scale, 0],
        fill_color="#3A4454", fill_opacity=1.0, stroke_color=TEXT, stroke_width=2.5,
    )
    lens = Line([0.82 * scale, -0.32 * scale, 0], [0.82 * scale, 0.32 * scale, 0], color=BEAM_GOLD, stroke_width=6 * scale)
    g = VGroup(body, head, lens).move_to(c)
    g.lens = lens
    return g


def make_lamp_box(center=ORIGIN):
    """Simple rectangular lab lamp box pointing RIGHT."""
    c = np.array(center, dtype=float)
    box = RoundedRectangle(corner_radius=0.1, width=1.1, height=1.25,
                           fill_color="#2A3240", fill_opacity=1.0, stroke_color=TEXT, stroke_width=2.5)
    slot = Rectangle(width=0.14, height=0.72, fill_color=BEAM_GOLD, fill_opacity=0.95, stroke_width=0)
    slot.move_to(box.get_right() + LEFT * 0.05)
    lbl = T("lamp", size=24, color=TEXT).move_to(box.get_center() + LEFT * 0.08)
    g = VGroup(box, slot, lbl).move_to(c)
    g.slot = slot
    return g


def make_meter(center=ORIGIN, radius=0.68):
    """Right-hand light meter with half-circle dial."""
    c = np.array(center, dtype=float)
    box = RoundedRectangle(corner_radius=0.12, width=1.8, height=1.55,
                           fill_color="#1D222D", fill_opacity=1.0, stroke_color=TEXT, stroke_width=2.5)
    arc_c = box.get_center() + DOWN * 0.25
    track = Arc(radius=radius, start_angle=PI, angle=-PI, arc_center=arc_c, stroke_color=SUB_GREY, stroke_width=7)
    box.move_to(c)
    arc_c = box.get_center() + DOWN * 0.25
    track.move_arc_center_to(arc_c)
    box.layout_ok = True
    track.layout_ok = True
    return box, track, arc_c


def make_enzyme_inset_sim(center, radius=1.35, n_enz=3, n_sub=12, seed=7, active_tracker=None,
                          convert_prob_rate=0.55, enzyme_radius=0.22):
    """Circular zoom inset showing TEAL enzymes drifting, gripping GRAY substrate, releasing AMBER product.
    Returns (inset_group, updater_fn) — call inset_group.add_updater(updater_fn) to run."""
    c = np.array(center, dtype=float)
    rng = np.random.default_rng(seed)
    bg = Circle(radius=radius, fill_color="#151D27", fill_opacity=0.92, stroke_color=TEXT, stroke_width=3).move_to(c)
    bg.layout_ok = True

    enz_list = []
    for i in range(n_enz):
        ang = rng.uniform(0, TAU)
        rr = rng.uniform(0.2, radius * 0.52)
        pos = c + np.array([rr * np.cos(ang), rr * np.sin(ang), 0])
        mob = make_enzyme(radius=enzyme_radius, angle=float(rng.uniform(0, TAU)))
        mob.move_to(pos)
        vel = np.array([rng.uniform(-0.35, 0.35), rng.uniform(-0.35, 0.35), 0])
        enz_list.append({"mob": mob, "pos": pos, "vel": vel, "state": "idle", "timer": 0.0, "target": None})

    dots = []
    for i in range(n_sub):
        ang = rng.uniform(0, TAU)
        rr = np.sqrt(rng.uniform(0.05, 1.0)) * (radius - 0.22)
        pos = c + np.array([rr * np.cos(ang), rr * np.sin(ang), 0])
        mob = make_substrate(radius=0.075)
        mob.move_to(pos)
        vel = np.array([rng.uniform(-0.5, 0.5), rng.uniform(-0.5, 0.5), 0])
        dots.append({"mob": mob, "pos": pos, "vel": vel, "kind": "S", "held": False})

    layer = VGroup(bg, *[d["mob"] for d in dots], *[e["mob"] for e in enz_list])

    state = {"t": 0.0}

    def update(mob, dt):
        if dt <= 0:
            return
        dt = min(dt, 0.06)
        state["t"] += dt
        rate = 1.0 if active_tracker is None else float(active_tracker.get_value())

        # Move free dots
        for d in dots:
            if d["held"]:
                continue
            d["pos"] = d["pos"] + d["vel"] * dt * (0.4 + 0.6 * rate)
            rel = d["pos"] - c
            dist = np.linalg.norm(rel)
            max_r = radius - 0.16
            if dist > max_r:
                n = rel / max(dist, 1e-6)
                d["pos"] = c + n * max_r
                d["vel"] = d["vel"] - 2 * np.dot(d["vel"], n) * n
            d["mob"].move_to(d["pos"])

        # Move enzymes and cycle bind -> convert -> release
        for e in enz_list:
            e["pos"] = e["pos"] + e["vel"] * dt
            rel = e["pos"] - c
            dist = np.linalg.norm(rel)
            max_r = radius - enzyme_radius - 0.12
            if dist > max_r:
                n = rel / max(dist, 1e-6)
                e["pos"] = c + n * max_r
                e["vel"] = e["vel"] - 2 * np.dot(e["vel"], n) * n
            e["mob"].move_to(e["pos"])

            if e["state"] == "idle":
                if rate > 0.05:
                    # Look for nearest free substrate dot
                    best = None
                    best_d = 0.58
                    for idx, d in enumerate(dots):
                        if d["kind"] == "S" and not d["held"]:
                            dd = np.linalg.norm(d["pos"] - e["pos"])
                            if dd < best_d:
                                best_d = dd
                                best = idx
                    if best is not None:
                        dots[best]["held"] = True
                        e["target"] = best
                        e["state"] = "bound"
                        e["timer"] = 0.0
            elif e["state"] == "bound":
                e["timer"] += dt * max(rate, 0.25)
                d = dots[e["target"]]
                # Tuck substrate inside the notch
                d["pos"] = e["pos"] + np.array([0.08, 0.0, 0.0])
                d["mob"].move_to(d["pos"])
                if e["timer"] >= 0.72:
                    # Convert to amber product diamond and release
                    d["kind"] = "P"
                    new_p = make_product(size=0.16)
                    new_p.move_to(e["pos"] + np.array([enzyme_radius + 0.1, 0.0, 0.0]))
                    d["pos"] = new_p.get_center().copy()
                    layer.remove(d["mob"])
                    d["mob"] = new_p
                    layer.add(new_p)
                    # Keep enzyme drawn on top
                    layer.remove(e["mob"])
                    layer.add(e["mob"])
                    d["vel"] = np.array([0.55, rng.uniform(-0.35, 0.35), 0])
                    d["held"] = False
                    e["target"] = None
                    e["state"] = "idle"
                    # If almost no substrates remain, keep a visual pool only when recycling allowed
        mob._dots_ref = dots

    layer.dots = dots
    layer.enz_list = enz_list
    layer.updater_fn = update
    layer.product_count = lambda: sum(1 for d in dots if d["kind"] == "P")
    return layer, update


def make_mm_plot(box=(-4.5, 1.5, -1.6, 2.3), xr=(0, 24), yr=(0, 70),
                 xticks=(4, 12), yticks=(30, 60),
                 xlabel="substrate (mM)", ylabel="starting rate (µmol/min)"):
    P = Plot(box=box, xr=xr, yr=yr, xticks=xticks, yticks=yticks,
             xlabel=xlabel, ylabel=ylabel, color=TEXT, size=22, label_size=24, stroke=3)
    return P


def mm(s, vmax=60.0, km=4.0):
    return vmax * s / (km + s)


# ==============================================================================
# SCENES
# ==============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")

        # World: clear glass cuvette at center-left (~65% of frame height)
        cuvette = make_cuvette(center=(-0.6, -0.1, 0), width=1.95, height=4.5, liquid_frac=0.80)
        inset, inset_upd = make_enzyme_inset_sim(center=(2.65, 0.35, 0), radius=1.42, n_enz=3, n_sub=12, seed=7)
        connector = DashedLine(
            cuvette.glass.get_right() + LEFT * 0.1 + UP * 0.35,
            inset.get_left() + RIGHT * 0.08,
            color=TEXT, stroke_width=2.5, dash_length=0.12,
        )
        connector.layout_ok = True

        # Start with world visible + badge fading in
        self.add(cuvette, tag)
        self.play(FadeIn(badge, shift=RIGHT * 0.1), run_time=0.5)

        self.at("turning one molecule")
        self.play(Create(connector), GrowFromCenter(inset), run_time=0.65)
        inset.add_updater(inset_upd)

        # Tiny legend below inset (clear of cuvette & scope tag)
        leg_e = VGroup(make_enzyme(0.14), T("enzyme", size=24, color=ENZYME_TEAL)).arrange(RIGHT, buff=0.10)
        leg_s = VGroup(make_substrate(0.07), T("substrate", size=24, color=SUB_GREY)).arrange(RIGHT, buff=0.10)
        leg_p = VGroup(make_product(0.14), T("product", size=24, color=PROD_AMBER)).arrange(RIGHT, buff=0.10)
        legend = VGroup(leg_e, leg_s, leg_p).arrange(RIGHT, buff=0.28).move_to([3.25, -1.65, 0])
        self.play(FadeIn(legend), run_time=0.45)

        self.at("how fast it works")
        # White '?' chip beside tube + white stopwatch ring sweeping once
        q_chip = chip("?", color=TEXT, size=44, pad=0.22, fill_opacity=0.14).move_to([-2.45, 0.35, 0])
        sw_center = np.array([-2.45, -1.15, 0])
        sw_t = ValueTracker(0.0)
        sw_bg = Circle(radius=0.52, color=TEXT, stroke_width=4).move_to(sw_center).set_opacity(0.35)
        sw_arc = always_redraw(lambda: Arc(
            radius=0.52, start_angle=PI / 2, angle=-max(sw_t.get_value(), 0.001) * TAU,
            color=TEXT, stroke_width=6, arc_center=sw_center
        ))
        sw_hand = always_redraw(lambda: Line(
            sw_center,
            sw_center + 0.38 * np.array([np.cos(PI / 2 - sw_t.get_value() * TAU), np.sin(PI / 2 - sw_t.get_value() * TAU), 0]),
            color=TEXT, stroke_width=4,
        ))
        sw_top = Line(sw_center + UP * 0.56 + LEFT * 0.14, sw_center + UP * 0.56 + RIGHT * 0.14, color=TEXT, stroke_width=5)
        sw = VGroup(sw_bg, sw_top, sw_arc, sw_hand)
        self.play(FadeIn(q_chip, scale=0.85), FadeIn(sw), run_time=0.35)
        self.play(sw_t.animate.set_value(1.0), run_time=1.35, rate_func=linear)

        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Spectrophotometry and Enzyme Kinetics"


class S02G7Light(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        cuvette = make_cuvette(center=(-0.6, -0.35, 0), width=1.9, height=3.8, liquid_frac=0.80)
        self.add(badge, cuvette, tag)

        self.at("spectrophotometry")
        lbl_spec = T("spectrophotometry", size=30, color=TEXT, weight=BOLD).move_to([-0.85, 2.60, 0])
        self.play(FadeIn(lbl_spec, shift=UP * 0.1), run_time=0.5)

        self.at("enzyme kinetics")
        lbl_kin = T("enzyme kinetics", size=30, color=TEXT, weight=BOLD).move_to([3.45, 2.60, 0])
        self.play(FadeIn(lbl_kin, shift=UP * 0.1), run_time=0.5)

        self.at("flashlight shining")
        flash = make_flashlight(center=(-3.8, -0.55, 0), scale=1.0)
        meter_box, meter_track, arc_c = make_meter(center=(3.2, -0.55, 0), radius=0.68)
        meter_lbl = T("meter", size=26, color=TEXT).next_to(meter_box, DOWN, buff=0.16)

        # Ink concentration tracker (0 = clear, 1 = dark amber)
        ink_t = ValueTracker(0.0)
        trans = lambda: float(np.exp(-1.9 * ink_t.get_value()))

        beam_in = Rectangle(
            width=flash.get_right()[0] * -1 + cuvette.glass.get_left()[0],
            height=0.38,
            fill_color=BEAM_GOLD, fill_opacity=0.85, stroke_width=0,
        )
        beam_in.move_to([(flash.get_right()[0] + cuvette.glass.get_left()[0]) / 2, -0.55, 0])
        beam_in.layout_ok = True

        beam_mid = always_redraw(lambda: Rectangle(
            width=cuvette.liquid.width,
            height=0.38,
            fill_color=BEAM_GOLD, fill_opacity=0.85 * (0.45 + 0.55 * trans()), stroke_width=0,
        ).move_to([cuvette.glass.get_center()[0], -0.55, 0]))
        beam_out = always_redraw(lambda: Rectangle(
            width=meter_box.get_left()[0] - cuvette.glass.get_right()[0],
            height=0.38,
            fill_color=BEAM_GOLD, fill_opacity=max(0.08, 0.85 * trans()), stroke_width=0,
        ).move_to([(cuvette.glass.get_right()[0] + meter_box.get_left()[0]) / 2, -0.55, 0]))

        # Needle sweeps from full right (angle ~ 0.12*PI) down to left (0.88*PI) as trans drops
        needle = always_redraw(lambda: Line(
            arc_c,
            arc_c + 0.56 * np.array([
                np.cos(PI * (0.88 - 0.76 * trans())),
                np.sin(PI * (0.88 - 0.76 * trans())),
                0,
            ]),
            color=TEXT, stroke_width=4.5,
        ))
        # Tint overlay inside liquid
        tint = always_redraw(lambda: Rectangle(
            width=cuvette.liquid.width,
            height=cuvette.liquid.height,
            fill_color=PROD_AMBER,
            fill_opacity=0.68 * ink_t.get_value(),
            stroke_width=0,
        ).move_to(cuvette.liquid.get_center()))

        # Dropper above cuvette
        dropper = VGroup(
            Rectangle(width=0.28, height=0.52, fill_color="#3A4454", fill_opacity=1.0, stroke_color=TEXT, stroke_width=2),
            Polygon([-0.14, -0.26, 0], [0.14, -0.26, 0], [0.04, -0.58, 0], [-0.04, -0.58, 0],
                    fill_color="#3A4454", fill_opacity=1.0, stroke_color=TEXT, stroke_width=2),
        ).move_to([-0.6, 1.92, 0])

        self.play(FadeIn(flash), FadeIn(meter_box), Create(meter_track), FadeIn(meter_lbl),
                  FadeIn(beam_in), FadeIn(tint), FadeIn(beam_mid), FadeIn(beam_out), FadeIn(needle),
                  run_time=0.6)

        self.at("ink drips in")
        self.play(FadeIn(dropper, shift=DOWN * 0.1), run_time=0.3)

        # Animate slow drops (2 drops) while tinting & needle drops slightly
        def drop_anim(count, target_ink, dur):
            drops = VGroup()
            anims = []
            for i in range(count):
                d = Dot(radius=0.09, color=PROD_AMBER).move_to([-0.6, 1.48, 0])
                d.layout_ok = True
                drops.add(d)
                anims.append(Succession(
                    Wait(i * dur / count),
                    d.animate(run_time=0.42, rate_func=rush_into).move_to([-0.6, 0.25, 0]),
                    FadeOut(d, run_time=0.08),
                ))
            self.add(drops)
            self.play(ink_t.animate(run_time=dur, rate_func=linear).set_value(target_ink), *anims)
            self.remove(drops)

        drop_anim(2, 0.30, 1.6)

        self.at("faster drops")
        drop_anim(6, 0.92, 2.2)

        self.at("in the enzyme tube")
        # Fade out dropper, bring back zoom inset at right/above meter
        inset, inset_upd = make_enzyme_inset_sim(center=(4.65, 1.25, 0), radius=0.92, n_enz=2, n_sub=8, seed=11, enzyme_radius=0.17)
        self.play(FadeOut(dropper), GrowFromCenter(inset), run_time=0.55)
        inset.add_updater(inset_upd)

        self.at("every five seconds")
        # Equal 5-second tick marks along a horizontal readout strip beneath the meter
        strip = Line([1.3, -2.55, 0], [4.9, -2.55, 0], color=TEXT, stroke_width=3)
        self.play(Create(strip), run_time=0.25)
        ticks_lbls = ["0 s", "5 s", "10 s", "15 s"]
        for i, txt in enumerate(ticks_lbls):
            tx = 1.6 + i * 1.0
            tk = Line([tx, -2.42, 0], [tx, -2.68, 0], color=TEXT, stroke_width=4)
            lb = T(txt, size=24, color=TEXT).move_to([tx, -2.95, 0])
            self.play(Create(tk), FadeIn(lb), run_time=0.25)

        self.finish()


class S03HsAbsorbance(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        cuvette = make_cuvette(center=(-0.4, -0.3, 0), width=2.2, height=4.0, liquid_frac=0.80)
        lamp = make_lamp_box(center=(-4.0, -0.3, 0))
        meter_box, meter_track, arc_c = make_meter(center=(3.2, -0.3, 0), radius=0.68)
        meter_lbl = T("light meter", size=26, color=TEXT).next_to(meter_box, DOWN, buff=0.16)
        self.add(badge, cuvette, lamp, meter_box, meter_track, meter_lbl, tag)

        # Hop from Grade 7 -> High school on "choose light the"
        self.at("choose light the")
        hop_badge(self, badge, 1)

        # Seeded dots inside the cuvette (GRAY substrates + a few AMBER products)
        rng = np.random.default_rng(19)
        x0, x1, y0, y1 = cuvette.inner_box
        dots = []
        for i in range(18):
            pos = np.array([rng.uniform(x0 + 0.12, x1 - 0.12), rng.uniform(y0 + 0.15, y1 - 0.15), 0])
            is_prod = i < 3
            mob = make_product(0.15) if is_prod else make_substrate(0.08)
            mob.move_to(pos)
            dots.append({"mob": mob, "kind": "P" if is_prod else "S", "pos": pos,
                         "vel": np.array([rng.uniform(-0.18, 0.18), rng.uniform(-0.18, 0.18), 0])})
        dot_group = VGroup(*[d["mob"] for d in dots])
        self.play(FadeIn(dot_group), run_time=0.45)

        # Light-in / light-out and absorbance driven by ONE tracker (product fraction p in 0..1)
        p_frac = ValueTracker(3 / 18)
        I_IN = 100.0
        # Beer-Lambert: A = 0.8 * p_frac, I_OUT = I_IN * 10^(-A)
        abs_val = lambda: 0.90 * p_frac.get_value()
        out_val = lambda: I_IN * (10 ** (-abs_val()))

        # Narrow GOLD beam rays (5 parallel horizontal rays)
        ray_ys = np.linspace(-0.75, 0.15, 5)
        rays_in = VGroup(*[
            Line([lamp.get_right()[0], y, 0], [cuvette.glass.get_left()[0], y, 0],
                 color=BEAM_GOLD, stroke_width=4, stroke_opacity=0.92)
            for y in ray_ys
        ])
        for r in rays_in:
            r.layout_ok = True

        # Exiting rays dim smoothly with Beer-Lambert transmittance
        rays_out = always_redraw(lambda: VGroup(*[
            Line([cuvette.glass.get_right()[0], y, 0], [meter_box.get_left()[0], y, 0],
                 color=BEAM_GOLD, stroke_width=4, stroke_opacity=max(0.10, 0.92 * (out_val() / I_IN)))
            for y in ray_ys
        ]))
        # Rays passing inside: absorb visually when fraction climbs
        rays_mid = always_redraw(lambda: VGroup(*[
            Line([cuvette.glass.get_left()[0], y, 0], [cuvette.glass.get_right()[0], y, 0],
                 color=BEAM_GOLD, stroke_width=3, stroke_opacity=max(0.18, 0.72 * (out_val() / I_IN)))
            for y in ray_ys
        ]))
        needle = always_redraw(lambda: Line(
            arc_c,
            arc_c + 0.56 * np.array([
                np.cos(PI * (0.88 - 0.76 * (out_val() / I_IN))),
                np.sin(PI * (0.88 - 0.76 * (out_val() / I_IN))),
                0,
            ]),
            color=TEXT, stroke_width=4.5,
        ))

        self.at("light the product absorbs")
        self.play(Create(rays_in), FadeIn(rays_mid), FadeIn(rays_out), FadeIn(needle), run_time=0.55)

        self.at("light in with light out")
        in_lbl = VGroup(
            T("in", size=26, color=TEXT),
            M("100", size=26, color=BEAM_GOLD),
        ).arrange(DOWN, buff=0.06).move_to([-2.3, 1.05, 0])
        out_title = T("out", size=26, color=TEXT).move_to([1.55, 1.30, 0])
        out_num = counter("{:.0f}", ValueTracker(0), at=[1.55, 0.85, 0], size=26, color=BEAM_GOLD)
        # Bind out_num directly to out_val()
        out_num = always_redraw(lambda: M(f"{out_val():.0f}", size=26, color=BEAM_GOLD).move_to([1.55, 0.85, 0]))
        self.play(FadeIn(in_lbl), FadeIn(out_title), FadeIn(out_num), run_time=0.45)

        self.at("giving absorbance")
        # Vertical AMBER bar labeled 'absorbance' computed as log10(in/out)
        bar_base = np.array([5.35, -1.55, 0])
        bar_h_max = 2.7
        bar_frame = Rectangle(width=0.68, height=bar_h_max, stroke_color=TEXT, stroke_width=2.5, fill_opacity=0)
        bar_frame.move_to(bar_base + UP * bar_h_max / 2)
        bar_fill = always_redraw(lambda: Rectangle(
            width=0.62,
            height=max(0.05, bar_h_max * (abs_val() / 1.0)),
            fill_color=PROD_AMBER, fill_opacity=0.92, stroke_width=0,
        ).move_to(bar_base + UP * max(0.05, bar_h_max * (abs_val() / 1.0)) / 2))
        bar_lbl = T("absorbance", size=24, color=PROD_AMBER).next_to(bar_frame, DOWN, buff=0.14)
        bar_num = always_redraw(lambda: M(f"{abs_val():.2f}", size=24, color=PROD_AMBER).next_to(bar_frame, UP, buff=0.12))
        self.play(Create(bar_frame), FadeIn(bar_fill), FadeIn(bar_lbl), FadeIn(bar_num), run_time=0.5)

        # Gentle drift updater for dots inside cuvette
        def drift(m, dt):
            dt = min(dt, 0.05)
            for d in dots:
                d["pos"] = d["pos"] + d["vel"] * dt
                if d["pos"][0] < x0 + 0.12 or d["pos"][0] > x1 - 0.12:
                    d["vel"][0] *= -1
                if d["pos"][1] < y0 + 0.14 or d["pos"][1] > y1 - 0.14:
                    d["vel"][1] *= -1
                d["mob"].move_to(d["pos"])
        dot_group.add_updater(drift)

        self.at("rises in step with product")
        # Convert remaining substrates into amber products in step with p_frac
        enzymes = VGroup(
            make_enzyme(0.20, angle=0.3).move_to([-0.85, 0.55, 0]),
            make_enzyme(0.20, angle=2.5).move_to([0.05, -0.95, 0]),
        )
        self.play(FadeIn(enzymes), run_time=0.3)

        sub_indices = [i for i, d in enumerate(dots) if d["kind"] == "S"]
        n_convert = 12
        for k, idx in enumerate(sub_indices[:n_convert]):
            d = dots[idx]
            new_p = make_product(0.15).move_to(d["pos"])
            dot_group.remove(d["mob"])
            d["mob"] = new_p
            d["kind"] = "P"
            dot_group.add(new_p)
            target_p = (3 + k + 1) / 18
            self.play(p_frac.animate.set_value(target_p), run_time=0.19, rate_func=linear)

        self.finish()


class S04HsVelocity(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        cuvette = make_cuvette(center=(-4.55, -0.45, 0), width=1.65, height=3.4, liquid_frac=0.82)
        tube_lbl = T("assay tube", size=24, color=TEXT).next_to(cuvette, DOWN, buff=0.16)

        # Progress plot at frame right
        P = Plot(
            box=(-1.8, 5.5, -1.9, 2.1),
            xr=(0, 10),
            yr=(0, 1.15),
            xticks=(),
            yticks=(),
            xlabel="time",
            ylabel="absorbance",
            color=TEXT,
            size=22,
            label_size=26,
            stroke=3,
        )
        self.add(badge, cuvette, tube_lbl, P, tag)

        # Active enzyme + substrate dots inside left tube
        rng = np.random.default_rng(23)
        x0, x1, y0, y1 = cuvette.inner_box
        enz = VGroup(
            make_enzyme(0.18, angle=0.4).move_to([cuvette.glass.get_center()[0] - 0.28, -0.2, 0]),
            make_enzyme(0.18, angle=3.1).move_to([cuvette.glass.get_center()[0] + 0.28, -0.8, 0]),
        )
        dots = []
        for _ in range(16):
            pos = np.array([rng.uniform(x0 + 0.1, x1 - 0.1), rng.uniform(y0 + 0.12, y1 - 0.12), 0])
            m = make_substrate(0.07)
            m.move_to(pos)
            dots.append({"mob": m, "pos": pos, "kind": "S",
                         "vel": np.array([rng.uniform(-0.22, 0.22), rng.uniform(-0.22, 0.22), 0])})
        dot_group = VGroup(*[d["mob"] for d in dots])

        def drift(m, dt):
            dt = min(dt, 0.05)
            for d in dots:
                d["pos"] = d["pos"] + d["vel"] * dt
                if d["pos"][0] < x0 + 0.1 or d["pos"][0] > x1 - 0.1:
                    d["vel"][0] *= -1
                if d["pos"][1] < y0 + 0.12 or d["pos"][1] > y1 - 0.12:
                    d["vel"][1] *= -1
                d["mob"].move_to(d["pos"])
        dot_group.add_updater(drift)

        self.at("mix enzyme and substrate")
        self.play(FadeIn(enz), FadeIn(dot_group), run_time=0.5)

        # Progress curve: P(t) = 1 - exp(-0.32 * t)
        k_rate = 0.32
        prog_fn = lambda t: 1.0 * (1.0 - np.exp(-k_rate * t))
        t_tr = ValueTracker(0.0)
        live = P.live_curve(prog_fn, t_tr, color=PROD_AMBER, width=6)
        dot_tip = P.dot(lambda: t_tr.get_value(), lambda: prog_fn(t_tr.get_value()),
                        color=PROD_AMBER, ring=TEXT, radius=0.10)

        self.at("straight at first")
        self.add(live, dot_tip)

        # Advance curve smoothly while converting substrates inside tube
        converted = {"n": 0}
        def sync_convert(m, dt):
            frac = prog_fn(t_tr.get_value())
            want = min(len(dots) - 2, int(frac * len(dots)))
            while converted["n"] < want:
                d = dots[converted["n"]]
                if d["kind"] == "S":
                    np_mob = make_product(0.14).move_to(d["pos"])
                    dot_group.remove(d["mob"])
                    d["mob"] = np_mob
                    d["kind"] = "P"
                    dot_group.add(np_mob)
                converted["n"] += 1
        enz.add_updater(sync_convert)

        self.play(t_tr.animate.set_value(9.6), run_time=3.4, rate_func=linear)

        self.at("a known factor")
        new_ylabel = T("product made", size=26, color=TEXT).move_to(P.ylabel.get_center())
        new_ylabel.align_to(P.ylabel, LEFT)
        self.play(swap(P.ylabel, new_ylabel, run_time=0.75))
        P.ylabel = new_ylabel

        self.at("the early straight slope")
        # Tangent line at t = 0: y = k_rate * t, shown over t in [0, 3.3]
        slope_line = Line(P.pt(0, 0), P.pt(3.3, k_rate * 3.3), color=RATE_BLUE, stroke_width=6)
        slope_lbl = T("starting rate", size=28, color=RATE_BLUE, weight=BOLD).move_to([2.40, 2.08, 0])
        rate_sub = T("product per minute", size=24, color=RATE_BLUE).next_to(slope_lbl, DOWN, buff=0.12)
        self.play(Create(slope_line), FadeIn(slope_lbl, shift=UP * 0.1), FadeIn(rate_sub), run_time=0.6)

        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        cuvette = make_cuvette(center=(-3.8, -0.35, 0), width=1.8, height=3.8, liquid_frac=0.80)
        # Keep tube gently alive with enzymes & dots
        rng = np.random.default_rng(29)
        x0, x1, y0, y1 = cuvette.inner_box
        enz = make_enzyme(0.20, angle=0.5).move_to([cuvette.glass.get_center()[0], -0.45, 0])
        dots = []
        for i in range(10):
            pos = np.array([rng.uniform(x0 + 0.12, x1 - 0.12), rng.uniform(y0 + 0.12, y1 - 0.12), 0])
            m = make_product(0.14) if i < 4 else make_substrate(0.075)
            m.move_to(pos)
            dots.append({"mob": m, "pos": pos,
                         "vel": np.array([rng.uniform(-0.22, 0.22), rng.uniform(-0.22, 0.22), 0])})
        dot_group = VGroup(*[d["mob"] for d in dots])

        def drift(m, dt):
            dt = min(dt, 0.05)
            for d in dots:
                d["pos"] = d["pos"] + d["vel"] * dt
                if d["pos"][0] < x0 + 0.12 or d["pos"][0] > x1 - 0.12:
                    d["vel"][0] *= -1
                if d["pos"][1] < y0 + 0.12 or d["pos"][1] > y1 - 0.12:
                    d["vel"][1] *= -1
                d["mob"].move_to(d["pos"])
        dot_group.add_updater(drift)

        self.add(badge, cuvette, dot_group, enz)

        # 1. Blood-collection tube
        blood_tube = VGroup(
            RoundedRectangle(corner_radius=0.18, width=0.95, height=2.65, stroke_color=TEXT, stroke_width=3.5, fill_opacity=0),
            Rectangle(width=0.81, height=1.35, fill_color=WARN_RED, fill_opacity=0.65, stroke_width=0).shift(DOWN * 0.52),
            RoundedRectangle(corner_radius=0.06, width=1.12, height=0.45, fill_color=RATE_BLUE, fill_opacity=0.88, stroke_color=TEXT, stroke_width=2.5).shift(UP * 1.38),
        ).move_to([1.6, 0.15, 0])
        lbl1 = T("hospital technician", size=30, color=TEXT, weight=BOLD).next_to(blood_tube, DOWN, buff=0.35)
        obj1 = VGroup(blood_tube, lbl1)

        # 2. Capsule (clean non-overlapping pill halves)
        cap_shell = RoundedRectangle(corner_radius=0.52, width=2.4, height=1.04, fill_color=TEXT, fill_opacity=0.92, stroke_color=TEXT, stroke_width=3)
        cap_half_l = RoundedRectangle(corner_radius=0.52, width=2.4, height=1.04, fill_color=RATE_BLUE, fill_opacity=0.92, stroke_width=0)
        cap_clip = Rectangle(width=1.2, height=1.1).move_to([-0.6, 0, 0])
        cap_left = Intersection(cap_half_l, cap_clip, fill_color=RATE_BLUE, fill_opacity=0.92, stroke_width=0)
        cap_seam = Line([0, -0.52, 0], [0, 0.52, 0], color=BG, stroke_width=4)
        capsule = VGroup(cap_shell, cap_left, cap_seam).move_to([1.6, 0.15, 0])
        lbl2 = T("pharmacologist", size=30, color=TEXT, weight=BOLD).next_to(capsule, DOWN, buff=0.35)
        obj2 = VGroup(capsule, lbl2)

        # 3. Milk bottle
        bottle_body = RoundedRectangle(corner_radius=0.22, width=1.35, height=1.9, fill_color=TEXT, fill_opacity=0.88, stroke_color=TEXT, stroke_width=3).shift(DOWN * 0.35)
        bottle_neck = Rectangle(width=0.68, height=0.65, fill_color=TEXT, fill_opacity=0.88, stroke_color=TEXT, stroke_width=3).shift(UP * 0.85)
        bottle_cap = RoundedRectangle(corner_radius=0.06, width=0.82, height=0.28, fill_color=PROD_AMBER, fill_opacity=0.95, stroke_color=TEXT, stroke_width=2.5).shift(UP * 1.25)
        bottle_band = Rectangle(width=1.22, height=0.42, fill_color=RATE_BLUE, fill_opacity=0.75, stroke_width=0).shift(DOWN * 0.35)
        bottle = VGroup(bottle_body, bottle_neck, bottle_cap, bottle_band).move_to([1.6, 0.15, 0])
        lbl3 = T("food scientist", size=30, color=TEXT, weight=BOLD).next_to(bottle, DOWN, buff=0.35)
        obj3 = VGroup(bottle, lbl3)

        self.at("hospital technicians")
        self.play(FadeIn(obj1, scale=0.85), run_time=0.45)

        self.at("pharmacologists")
        self.play(swap(obj1, obj2, run_time=0.55))

        self.at("food scientists")
        self.play(swap(obj2, obj3, run_time=0.55))

        self.finish()


class S06ColCurve(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Left column: tube + 'same enzyme amount' + small progress inset below
        cuvette = make_cuvette(center=(-4.85, 0.35, 0), width=1.45, height=2.5, liquid_frac=0.78)
        same_tag = T("same enzyme amount", size=22, color=TEXT).next_to(cuvette, DOWN, buff=0.14)
        mini_P = Plot(box=(-5.6, -3.5, -3.1, -1.65), xr=(0, 6), yr=(0, 1.0),
                      xticks=(), yticks=(), xlabel="time", ylabel="", color=TEXT, size=22, label_size=22, stroke=2)
        mini_P.xlabel.move_to([-4.55, -3.38, 0])

        # Main rate plot at right
        P = Plot(
            box=(-1.9, 5.5, -1.65, 2.25),
            xr=(0, 24),
            yr=(0, 70),
            xticks=(),
            yticks=(),
            xlabel="substrate concentration",
            ylabel="starting rate",
            color=TEXT,
            size=22,
            label_size=26,
            stroke=3,
        )

        # Single zoomed enzyme inset in open gap between tube and plot (clear of badge & title)
        enz_c = np.array([-3.0, 1.08, 0])
        enz_ring = Circle(radius=0.62, fill_color="#151D27", fill_opacity=0.92, stroke_color=TEXT, stroke_width=2.5).move_to(enz_c)
        big_enz = make_enzyme(0.26, angle=0.0).move_to(enz_c)

        # Fixed enzyme dots inside the cuvette so "same enzyme amount" is visible across refills
        x0_c, x1_c, y0_c, y1_c = cuvette.inner_box
        cuv_enz = VGroup(*[
            make_enzyme(0.095, angle=a).move_to([px, py, 0])
            for px, py, a in [
                (x0_c + 0.30, y0_c + 0.45, 0.3),
                (x1_c - 0.34, y0_c + 0.85, -0.4),
                ((x0_c + x1_c) / 2, y1_c - 0.42, 0.1),
            ]
        ])

        self.add(badge, cuvette, cuv_enz, same_tag, mini_P, P, enz_ring, big_enz, tag)

        # Hop High school -> College on "repeat at several"
        self.at("repeat at several")
        hop_badge(self, badge, 2)

        # Five substrate levels, computed from v = 60 * S / (4 + S)
        S_vals = [1.5, 4.0, 8.0, 14.0, 21.0]
        VMAX, KM = 60.0, 4.0
        plotted_dots = VGroup()

        def make_enz_turnover(bind_t=0.35, conv_t=0.40, rel_t=0.35):
            """One bind -> convert -> release turnover inside the zoomed enzyme inset."""
            sub_d = make_substrate(0.085).move_to(enz_c + RIGHT * 0.52)
            prod_d = make_product(0.16).move_to(enz_c + RIGHT * 0.10)
            return Succession(
                FadeIn(sub_d, run_time=0.14),
                sub_d.animate(run_time=bind_t).move_to(enz_c + RIGHT * 0.10),
                Transform(sub_d, prod_d, run_time=conv_t),
                sub_d.animate(run_time=rel_t).move_to(enz_c + RIGHT * 0.58),
                FadeOut(sub_d, run_time=0.16),
            )

        def run_level(s_val, dur_prog=0.55, slope_t=0.24, fly_t=0.42, fade_t=0.18, with_enz_cycle=False):
            v_val = mm(s_val, VMAX, KM)
            # Refill tube with substrate dots scaled to s_val
            rng = np.random.default_rng(int(s_val * 10))
            x0, x1, y0, y1 = cuvette.inner_box
            n_dots = int(4 + s_val * 0.9)
            s_dots = VGroup(*[
                make_substrate(0.062).move_to([rng.uniform(x0 + 0.08, x1 - 0.08), rng.uniform(y0 + 0.08, y1 - 0.08), 0])
                for _ in range(n_dots)
            ])
            # Smooth first-order saturating progress curve: P(t) = A * (1 - exp(-k * t))
            A_plat = 0.90
            k_rate = (v_val / VMAX) * 0.68
            init_slope = A_plat * k_rate
            mini_curve = mini_P.curve(
                lambda t, kr=k_rate: A_plat * (1.0 - np.exp(-kr * t)),
                x0=0,
                x1=5.5,
                color=PROD_AMBER,
                width=3.5,
            )
            t_end = min(2.2, 0.72 / init_slope)
            mini_slope = Line(
                mini_P.pt(0, 0),
                mini_P.pt(t_end, init_slope * t_end),
                color=RATE_BLUE,
                stroke_width=4,
            )
            if with_enz_cycle:
                self.play(
                    FadeIn(s_dots, run_time=0.45),
                    Create(mini_curve, run_time=dur_prog),
                    make_enz_turnover(bind_t=0.35, conv_t=0.42, rel_t=0.38),
                )
            else:
                self.play(FadeIn(s_dots), Create(mini_curve), run_time=dur_prog)
            self.play(Create(mini_slope), run_time=slope_t)
            fly = Dot(mini_slope.get_end(), radius=0.11, color=RATE_BLUE, stroke_color=TEXT, stroke_width=2)
            target_pt = P.pt(s_val, v_val)
            self.play(fly.animate.move_to(target_pt), run_time=fly_t)
            plotted_dots.add(fly)
            self.play(FadeOut(s_dots), FadeOut(mini_curve), FadeOut(mini_slope), run_time=fade_t)

        # First two levels paced smoothly across 0.8–7.9 s so tube, mini plot, and inset stay alive
        run_level(S_vals[0], dur_prog=1.65, slope_t=0.50, fly_t=0.80, fade_t=0.22, with_enz_cycle=True)
        run_level(S_vals[1], dur_prog=1.65, slope_t=0.50, fly_t=0.80, fade_t=0.22, with_enz_cycle=True)

        self.at("added substrate fills")
        # Show single zoomed enzyme binding/converting/releasing with shortening idle gap
        for wait_gap in (0.35, 0.12):
            sub_d = make_substrate(0.085).move_to(enz_c + RIGHT * 0.52)
            self.play(FadeIn(sub_d), run_time=0.12)
            self.play(sub_d.animate.move_to(enz_c + RIGHT * 0.10), run_time=0.2)
            prod_d = make_product(0.16).move_to(enz_c + RIGHT * 0.10)
            self.play(Transform(sub_d, prod_d), run_time=0.25)
            self.play(sub_d.animate.move_to(enz_c + RIGHT * 0.58), FadeOut(sub_d), run_time=0.22)
            self.wait(wait_gap)

        run_level(S_vals[2], dur_prog=0.50, slope_t=0.22, fly_t=0.42, fade_t=0.18)
        run_level(S_vals[3], dur_prog=0.50, slope_t=0.22, fly_t=0.42, fade_t=0.18)

        self.at("nearly every enzyme is busy")
        run_level(S_vals[4], dur_prog=0.50, slope_t=0.22, fly_t=0.42, fade_t=0.18)

        # Draw computed Michaelis-Menten curve + GREEN dashed Vmax ceiling
        vmax_line = P.hline(VMAX, label="Vmax", color=VMAX_GREEN, size=26, dashed=True)
        mm_tr = ValueTracker(0.0)
        mm_live = P.live_curve(lambda s: mm(s, VMAX, KM), mm_tr, color=RATE_BLUE, width=6)
        self.play(Create(vmax_line), run_time=0.45)
        self.add(mm_live)
        self.play(mm_tr.animate.set_value(24.0), run_time=1.35, rate_func=smooth)

        self.at("half vmax")
        half_h = DashedLine(P.pt(0, 30), P.pt(KM, 30), color=VMAX_GREEN, stroke_width=3, dash_length=0.12)
        half_lbl = T("½ Vmax", size=24, color=VMAX_GREEN, weight=BOLD).next_to(P.pt(0, 30), LEFT, buff=0.14)
        km_v = DashedLine(P.pt(KM, 30), P.pt(KM, 0), color=TEXT, stroke_width=3, dash_length=0.12)
        km_lbl = T("Km", size=26, color=TEXT, weight=BOLD).next_to(P.pt(KM, 0), DOWN, buff=0.14)
        km_dot = Dot(P.pt(KM, 30), radius=0.11, color=RATE_BLUE, stroke_color=TEXT, stroke_width=2.5)
        self.play(Create(half_h), FadeIn(half_lbl), Create(km_v), FadeIn(km_lbl), FadeIn(km_dot), run_time=0.7)

        self.finish()


# Shared geometry for s07_col_predict, s08_pause, s09_col_answer
_PRED_BOX = (-4.0, 1.45, -1.60, 1.55)


def _build_predict_plot(show_curve_to=4.0, show_vmax=True, show_km_pt=True, show_half_eq=True, show_12_marker=True):
    P = make_mm_plot(
        box=_PRED_BOX,
        xr=(0, 24),
        yr=(0, 70),
        xticks=(4, 12),
        yticks=(30, 60),
        xlabel="substrate (mM)",
        ylabel="starting rate (µmol/min)",
    )
    # Shift y-axis label right so it has wide clearance from the top-left level badge
    P.ylabel.move_to([-1.65, 1.92, 0])
    g = VGroup(P)
    vmax_ln = P.hline(60.0, label="Vmax = 60", color=VMAX_GREEN, size=24, dashed=True)
    if show_vmax:
        g.add(vmax_ln)
    if show_curve_to > 0:
        curve = P.curve(lambda s: mm(s, 60.0, 4.0), x0=0, x1=show_curve_to, color=RATE_BLUE, width=6)
        g.add(curve)
    if show_km_pt:
        pt4 = Dot(P.pt(4, 30), radius=0.12, color=RATE_BLUE, stroke_color=TEXT, stroke_width=2.5)
        g4_v = DashedLine(P.pt(4, 30), P.pt(4, 0), color=TEXT, stroke_width=2.5, dash_length=0.10)
        g4_h = DashedLine(P.pt(0, 30), P.pt(4, 30), color=TEXT, stroke_width=2.5, dash_length=0.10)
        km_lbl = T("Km = 4 mM", size=22, color=TEXT).move_to([(P.pt(4, 0)[0] + P.pt(12, 0)[0]) / 2, P.pt(4, 30)[1] - 0.55, 0])
        g.add(g4_v, g4_h, pt4, km_lbl)
    if show_half_eq:
        half_lbl = T("30 = ½ × 60", size=24, color=TEXT).move_to([P.pt(0, 30)[0] - 1.55, P.pt(0, 30)[1] + 0.55, 0])
        g.add(half_lbl)
    if show_12_marker:
        m12 = DashedLine(P.pt(12, 0), P.pt(12, 60), color=TEXT, stroke_width=2.5, dash_length=0.12)
        q12 = T("?", size=34, color=TEXT, weight=BOLD).next_to(P.pt(12, 42), RIGHT, buff=0.16)
        g.add(m12, q12)
    return P, g


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("idealized example")
        P, _ = _build_predict_plot(show_curve_to=0, show_vmax=False, show_km_pt=False, show_half_eq=False, show_12_marker=False)
        curve_4 = P.curve(lambda s: mm(s, 60.0, 4.0), x0=0, x1=4.0, color=RATE_BLUE, width=6)
        self.add(badge, P, tag)
        self.play(Create(curve_4), run_time=0.8)

        self.at("60 micromoles")
        vmax_ln = P.hline(60.0, label="Vmax = 60", color=VMAX_GREEN, size=24, dashed=True)
        self.play(Create(vmax_ln), run_time=0.55)

        self.at("at 4 millimolar")
        pt4 = Dot(P.pt(4, 30), radius=0.12, color=RATE_BLUE, stroke_color=TEXT, stroke_width=2.5)
        g4_v = DashedLine(P.pt(4, 30), P.pt(4, 0), color=TEXT, stroke_width=2.5, dash_length=0.10)
        g4_h = DashedLine(P.pt(0, 30), P.pt(4, 30), color=TEXT, stroke_width=2.5, dash_length=0.10)
        km_lbl = T("Km = 4 mM", size=22, color=TEXT).move_to([(P.pt(4, 0)[0] + P.pt(12, 0)[0]) / 2, P.pt(4, 30)[1] - 0.55, 0])
        self.play(Create(g4_v), Create(g4_h), FadeIn(pt4), FadeIn(km_lbl), run_time=0.5)
        self.play(pt4.animate.scale(1.4), rate_func=there_and_back, run_time=0.4)

        self.at("the rate is 30")
        half_lbl = T("30 = ½ × 60", size=24, color=TEXT).move_to([P.pt(0, 30)[0] - 1.55, P.pt(0, 30)[1] + 0.55, 0])
        self.play(FadeIn(half_lbl), run_time=0.4)

        self.at("triple substrate to 12")
        m12 = DashedLine(P.pt(12, 0), P.pt(12, 60), color=TEXT, stroke_width=2.5, dash_length=0.12)
        q12 = T("?", size=34, color=TEXT, weight=BOLD).next_to(P.pt(12, 42), RIGHT, buff=0.16)
        self.play(Create(m12), FadeIn(q12), run_time=0.5)

        self.at("does the rate triple")
        q_card = question_card("At 12 mM substrate, does the rate triple?", y=-3.05, max_w=9.5, left=-5.4, size=28)
        self.play(FadeIn(q_card), run_time=0.4)

        self.finish()


class S08Pause(PredictPause):
    QUESTION = "At 12 mM substrate, does the rate triple?"
    CARD = {"y": -3.05, "max_w": 9.5, "left": -5.4, "size": 28}
    RING_AT = (5.45, -1.65, 0)
    SECONDS = 4.5

    def backdrop(self):
        badge = level_badge(2)
        tag = scope_tag("idealized example")
        _, plot_g = _build_predict_plot(show_curve_to=4.0, show_vmax=True, show_km_pt=True, show_half_eq=True, show_12_marker=True)
        return VGroup(badge, plot_g, tag)


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("idealized example")
        P, plot_g = _build_predict_plot(show_curve_to=4.0, show_vmax=True, show_km_pt=True, show_half_eq=True, show_12_marker=False)
        self.add(badge, plot_g, tag)

        # Keep vertical marker at 12 ready
        m12 = DashedLine(P.pt(12, 0), P.pt(12, 45), color=TEXT, stroke_width=2.5, dash_length=0.12)

        self.at("tripling 30 gives 90")
        tag90 = T("90?", size=30, color=TEXT, weight=BOLD).move_to(P.pt(12, 60) + UP * 0.45 + RIGHT * 0.35)
        self.play(FadeIn(tag90), run_time=0.35)
        self.wait(0.8)
        self.play(FadeOut(tag90), run_time=0.35)

        # Draw full curve smoothly from S=4 to S=24
        curve_tr = ValueTracker(4.0)
        live_ext = P.live_curve(lambda s: mm(s, 60.0, 4.0), curve_tr, color=RATE_BLUE, width=6, x0=4.0)
        self.add(live_ext)
        self.play(curve_tr.animate.set_value(24.0), run_time=2.2, rate_func=smooth)

        # Right-side equation stack (clear of plot curve and top-right corner)
        eq_x = 4.35
        self.at("the busy share")
        eq1 = M("busy share = S/(Km+S)", size=23, color=TEXT).move_to([eq_x, 1.25, 0])
        self.play(FadeIn(eq1, shift=UP * 0.1), run_time=0.45)

        self.at("four plus twelve")
        eq2 = M("12 / (4 + 12)", size=26, color=TEXT).move_to([eq_x, 0.45, 0])
        self.play(FadeIn(eq2, shift=UP * 0.1), run_time=0.45)

        self.at("twelve sixteenths")
        eq3 = M("= 12 / 16 = 3/4", size=26, color=TEXT).move_to([eq_x, -0.35, 0])
        self.play(FadeIn(eq3, shift=UP * 0.1), run_time=0.45)

        self.at("three quarters of sixty")
        eq4 = M("3/4 × 60 = 45", size=28, color=RATE_BLUE).move_to([eq_x, -1.15, 0])
        self.play(FadeIn(eq4, shift=UP * 0.1), run_time=0.45)

        self.at("forty five micromoles")
        g12_h = DashedLine(P.pt(0, 45), P.pt(12, 45), color=TEXT, stroke_width=2.5, dash_length=0.10)
        lbl45 = M("45", size=22, color=RATE_BLUE).next_to(P.pt(0, 45), LEFT, buff=0.14)
        pt12 = Dot(P.pt(12, 45), radius=0.13, color=RATE_BLUE, stroke_color=TEXT, stroke_width=2.5)
        self.play(Create(m12), Create(g12_h), FadeIn(lbl45), FadeIn(pt12), run_time=0.55)
        self.play(pt12.animate.scale(1.45), rate_func=there_and_back, run_time=0.45)

        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        cuvette = make_cuvette(center=(-4.5, -0.4, 0), width=1.65, height=3.4, liquid_frac=0.80)
        self.add(badge, cuvette, tag)

        # Hop College -> Graduate on "what could fool"
        self.at("what could fool")
        hop_badge(self, badge, 3)

        # Helper for substrate dots inside tube
        rng = np.random.default_rng(31)
        x0, x1, y0, y1 = cuvette.inner_box
        sub_dots = VGroup(*[
            make_substrate(0.075).move_to([rng.uniform(x0 + 0.12, x1 - 0.12), rng.uniform(y0 + 0.12, y1 - 0.12), 0])
            for _ in range(12)
        ])

        # Case 1: no enzyme
        P1 = Plot(box=(-1.6, 5.4, -1.75, 2.0), xr=(0, 10), yr=(-0.15, 1.1),
                  xticks=(), yticks=((0, "0"),), xlabel="time", ylabel="Δ absorbance",
                  color=TEXT, size=22, label_size=24, stroke=3)
        tag_c1 = T("no enzyme", size=26, color=TEXT, weight=BOLD).next_to(cuvette, DOWN, buff=0.16)
        flat_amber = P1.curve(lambda t: 0.0, x0=0, x1=9.6, color=PROD_AMBER, width=5)
        drift_red = DashedVMobject(P1.curve(lambda t: 0.065 * t, x0=0, x1=9.6, color=WARN_RED, width=5), num_dashes=18)
        lbl_bg = T("background change", size=24, color=WARN_RED).next_to(P1.pt(6.2, 0.72), UP, buff=0.12)

        self.at("without enzyme")
        self.play(FadeIn(sub_dots), FadeIn(tag_c1), FadeIn(P1), run_time=0.45)
        self.play(Create(flat_amber), run_time=0.9)

        self.at("a rise warns")
        self.play(Create(drift_red), FadeIn(lbl_bg), run_time=0.75)

        # Case 2: known active enzyme
        self.at("known active enzyme")
        self.play(FadeOut(P1), FadeOut(flat_amber), FadeOut(drift_red), FadeOut(lbl_bg), FadeOut(tag_c1), run_time=0.35)
        enz_c2 = VGroup(
            make_enzyme(0.19, angle=0.3).move_to([cuvette.glass.get_center()[0] - 0.25, -0.25, 0]),
            make_enzyme(0.19, angle=3.2).move_to([cuvette.glass.get_center()[0] + 0.25, -0.85, 0]),
        )
        tag_c2 = T("known active enzyme", size=24, color=TEXT, weight=BOLD).next_to(cuvette, DOWN, buff=0.16)
        P2 = Plot(box=(-1.6, 5.4, -1.75, 2.0), xr=(0, 10), yr=(-0.15, 1.1),
                  xticks=(), yticks=((0, "0"),), xlabel="time", ylabel="Δ absorbance",
                  color=TEXT, size=22, label_size=24, stroke=3)
        rise_amber = P2.curve(lambda t: 0.9 * (1 - np.exp(-0.28 * t)), x0=0, x1=9.6, color=PROD_AMBER, width=5)
        flat_red = DashedVMobject(P2.curve(lambda t: 0.0, x0=0, x1=9.6, color=WARN_RED, width=5), num_dashes=18)
        lbl_fail = T("assay failure", size=24, color=WARN_RED).next_to(P2.pt(6.2, 0.06), UP, buff=0.12)

        self.play(FadeIn(enz_c2), FadeIn(tag_c2), FadeIn(P2), run_time=0.4)
        self.play(Create(rise_amber), run_time=0.85)

        self.at("a flat reading flags")
        self.play(Create(flat_red), FadeIn(lbl_fail), run_time=0.7)

        # Case 3: 10% substrate window
        self.at("read before about")
        self.play(FadeOut(P2), FadeOut(rise_amber), FadeOut(flat_red), FadeOut(lbl_fail),
                  FadeOut(tag_c2), FadeOut(enz_c2), FadeOut(sub_dots), FadeOut(cuvette), run_time=0.35)

        P3 = Plot(box=(-1.6, 5.4, -1.75, 2.0), xr=(0, 10), yr=(0, 1.15),
                  xticks=(), yticks=(), xlabel="time", ylabel="product made",
                  color=TEXT, size=22, label_size=24, stroke=3)
        prog_fn = lambda t: 1.0 * (1 - np.exp(-0.28 * t))
        prog_curve = P3.curve(prog_fn, x0=0, x1=9.6, color=PROD_AMBER, width=5.5)

        # Substrate bar (replaces tube cleanly) with WHITE tick at 10% used
        bar_h = 3.0
        s_bar_frame = Rectangle(width=0.65, height=bar_h, stroke_color=TEXT, stroke_width=2.5, fill_opacity=0).move_to([-4.5, -0.35, 0])
        s_bar_fill = Rectangle(width=0.59, height=bar_h * 0.90, fill_color=SUB_GREY, fill_opacity=0.82, stroke_width=0)
        s_bar_fill.move_to([s_bar_frame.get_center()[0], s_bar_frame.get_bottom()[1] + 0.03 + (bar_h * 0.90) / 2, 0])
        tick_y = s_bar_frame.get_top()[1] - bar_h * 0.10
        tick_10 = Line([-4.95, tick_y, 0], [-4.05, tick_y, 0], color=TEXT, stroke_width=3.5)
        lbl_10 = T("10% used", size=22, color=TEXT).next_to(tick_10, RIGHT, buff=0.14)
        lbl_sbar = T("substrate", size=24, color=SUB_GREY).next_to(s_bar_frame, DOWN, buff=0.18)

        # Early window where 10% is reached (drawn wider visually for clarity)
        t_win = 1.65
        win_box = Rectangle(
            width=P3.pt(t_win, 0)[0] - P3.pt(0, 0)[0],
            height=P3.pt(0, 1.05)[1] - P3.pt(0, 0)[1],
            stroke_color=TEXT, stroke_width=2.5, fill_opacity=0,
        ).align_to(P3.pt(0, 0), DL)
        blue_slope = Line(P3.pt(0, 0), P3.pt(3.5, 0.28 * 3.5), color=RATE_BLUE, stroke_width=5.5)
        lbl_blue = T("early slope", size=24, color=RATE_BLUE).move_to([1.35, 2.02, 0])

        self.play(FadeIn(VGroup(s_bar_frame, s_bar_fill, tick_10, lbl_10, lbl_sbar)),
                  FadeIn(P3), Create(prog_curve), run_time=0.75)
        self.play(Create(win_box), Create(blue_slope), FadeIn(lbl_blue), run_time=0.55)

        self.at("or the slope can run low")
        # Shallower straight line fitted over much longer stretch (0 to 9)
        red_slope = Line(P3.pt(0, 0), P3.pt(9.0, prog_fn(9.0)), color=WARN_RED, stroke_width=5)
        lbl_red = T("too late: runs low", size=24, color=WARN_RED).move_to([3.45, -1.05, 0])
        self.play(Create(red_slope), FadeIn(lbl_red), run_time=0.65)

        self.finish()


class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("idealized example")

        # Rate plot with room for BOTH 1x (Vmax=60) and 2x (Vmax=120) enzyme curves
        P = make_mm_plot(
            box=(-3.8, 3.6, -1.75, 1.75),
            xr=(0, 24),
            yr=(0, 138),
            xticks=(1, 2, 4, 8, 12, 24),
            yticks=((30, "30"), (60, "60"), (120, "120")),
            xlabel="substrate (mM)",
            ylabel="starting rate (µmol/min)",
        )
        # Shift y-axis label right for wide clearance from Graduate badge
        P.ylabel.move_to([-1.45, 2.12, 0])
        self.add(badge, P, tag)

        S_pts = [1, 2, 4, 8, 12, 24]
        pts1 = VGroup(*[Dot(P.pt(s, mm(s, 60, 4)), radius=0.095, color=RATE_BLUE, stroke_color=TEXT, stroke_width=1.8) for s in S_pts])
        c1_tr = ValueTracker(0.0)
        c1 = P.live_curve(lambda s: mm(s, 60, 4), c1_tr, color=RATE_BLUE, width=5.5)
        self.add(c1)
        self.play(FadeIn(pts1), c1_tr.animate.set_value(24.0), run_time=1.35, rate_func=smooth)

        self.at("estimate vmax and km")
        vmax1 = P.hline(60, label="Vmax = 60", color=VMAX_GREEN, size=22, dashed=True)
        km_v = DashedLine(P.pt(4, 0), P.pt(4, 60), color=TEXT, stroke_width=2.5, dash_length=0.10)
        km_lbl = T("Km = 4 mM", size=22, color=TEXT).next_to(P.pt(4, 0), UP + RIGHT, buff=0.12)
        self.play(Create(vmax1), Create(km_v), FadeIn(km_lbl), run_time=0.6)

        self.at("vmax also scales")
        c2_tr = ValueTracker(0.0)
        c2 = P.live_curve(lambda s: mm(s, 120, 4), c2_tr, color=RATE_BLUE, width=5.5)
        vmax2 = P.hline(120, label="2× enzyme: Vmax = 120", color=VMAX_GREEN, size=22, dashed=True)
        self.add(c2)
        self.play(Create(vmax2), c2_tr.animate.set_value(24.0), run_time=1.25, rate_func=smooth)

        # Fade plot, show schematic enzyme with two outgoing arrows
        self.at("not simply binding strength")
        plot_all = VGroup(P, pts1, c1, c2, vmax1, vmax2, km_v, km_lbl)
        self.play(FadeOut(plot_all), run_time=0.4)

        enz_c = np.array([-1.6, 0.0, 0])
        enz = make_enzyme(0.85, angle=0.0).move_to(enz_c)
        sub_in = make_substrate(0.22).move_to(enz_c + RIGHT * 0.34)
        es_lbl = T("enzyme + substrate", size=26, color=ENZYME_TEAL).next_to(enz, DOWN, buff=0.35)

        arr_off = Arrow(enz_c + UP * 0.72 + RIGHT * 0.4, np.array([2.2, 1.55, 0]),
                        color=SUB_GREY, stroke_width=5, buff=0.1)
        off_dot = make_substrate(0.18).move_to(arr_off.get_end() + RIGHT * 0.32)
        off_lbl = T("substrate falls off", size=28, color=SUB_GREY).next_to(off_dot, RIGHT, buff=0.22)

        arr_prod = Arrow(enz_c + DOWN * 0.72 + RIGHT * 0.4, np.array([2.2, -1.55, 0]),
                         color=PROD_AMBER, stroke_width=5, buff=0.1)
        prod_dot = make_product(0.32).move_to(arr_prod.get_end() + RIGHT * 0.32)
        prod_lbl = T("converted to product", size=28, color=PROD_AMBER).next_to(prod_dot, RIGHT, buff=0.22)

        self.play(FadeIn(enz), FadeIn(sub_in), FadeIn(es_lbl), run_time=0.45)

        self.at("reflects binding")
        self.play(GrowArrow(arr_off), FadeIn(off_dot), FadeIn(off_lbl), run_time=0.55)
        self.play(GrowArrow(arr_prod), FadeIn(prod_dot), FadeIn(prod_lbl), run_time=0.55)

        # Gentle pulse along both arrows to show dynamic competition
        d1 = make_substrate(0.13).move_to(arr_off.get_start())
        d2 = make_product(0.22).move_to(arr_prod.get_start())
        self.play(
            d1.animate.move_to(arr_off.get_end()),
            d2.animate.move_to(arr_prod.get_end()),
            run_time=1.0,
        )
        self.remove(d1, d2)

        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        cuvette = make_cuvette(center=(-3.8, -0.35, 0), width=1.8, height=3.8, liquid_frac=0.80)
        rng = np.random.default_rng(37)
        x0, x1, y0, y1 = cuvette.inner_box
        enz = make_enzyme(0.20, angle=0.5).move_to([cuvette.glass.get_center()[0], -0.45, 0])
        dots = []
        for i in range(10):
            pos = np.array([rng.uniform(x0 + 0.12, x1 - 0.12), rng.uniform(y0 + 0.12, y1 - 0.12), 0])
            m = make_product(0.14) if i < 4 else make_substrate(0.075)
            m.move_to(pos)
            dots.append({"mob": m, "pos": pos,
                         "vel": np.array([rng.uniform(-0.22, 0.22), rng.uniform(-0.22, 0.22), 0])})
        dot_group = VGroup(*[d["mob"] for d in dots])

        def drift(m, dt):
            dt = min(dt, 0.05)
            for d in dots:
                d["pos"] = d["pos"] + d["vel"] * dt
                if d["pos"][0] < x0 + 0.12 or d["pos"][0] > x1 - 0.12:
                    d["vel"][0] *= -1
                if d["pos"][1] < y0 + 0.12 or d["pos"][1] > y1 - 0.12:
                    d["vel"][1] *= -1
                d["mob"].move_to(d["pos"])
        dot_group.add_updater(drift)

        self.add(badge, cuvette, dot_group, enz)

        # 1. Four connected stations: electron-transport chain (no light beam)
        nodes = VGroup(*[
            Circle(radius=0.34, color=TEXT, stroke_width=3.5, fill_color="#1D222D", fill_opacity=1.0).move_to([0.2 + i * 1.45, 0.25, 0])
            for i in range(4)
        ])
        links = VGroup(*[
            Arrow(nodes[i].get_right(), nodes[i + 1].get_left(), color=TEXT, stroke_width=3.5, buff=0.06, max_tip_length_to_length_ratio=0.3)
            for i in range(3)
        ])
        lbl1 = T("electron-transport chain", size=28, color=TEXT, weight=BOLD).move_to([2.38, -0.75, 0])
        obj1 = VGroup(nodes, links, lbl1)

        # 2. Small capped vial: enzyme inhibitors
        vial_body = RoundedRectangle(corner_radius=0.14, width=1.15, height=1.85, stroke_color=TEXT, stroke_width=3.5, fill_color="#1D222D", fill_opacity=0.8)
        vial_cap = RoundedRectangle(corner_radius=0.06, width=1.28, height=0.36, fill_color=WARN_RED, fill_opacity=0.9, stroke_color=TEXT, stroke_width=2.5).next_to(vial_body, UP, buff=0)
        vial = VGroup(vial_body, vial_cap).move_to([1.9, 0.15, 0])
        lbl2 = T("enzyme inhibitors", size=28, color=TEXT, weight=BOLD).next_to(vial, DOWN, buff=0.32)
        obj2 = VGroup(vial, lbl2)

        # 3. TEAL enzyme + small WHITE 'P' disk attaching + tiny BLUE rate bar changing height
        e3 = make_enzyme(0.62, angle=0.2).move_to([1.3, 0.15, 0])
        p_disk = VGroup(
            Circle(radius=0.24, fill_color=TEXT, fill_opacity=0.96, stroke_color=TEXT, stroke_width=2),
            T("P", size=24, color=BG, weight=BOLD),
        ).move_to([2.05, 1.1, 0])
        rate_base = np.array([3.35, -0.75, 0])
        rate_h = ValueTracker(0.7)
        rate_bar = always_redraw(lambda: Rectangle(
            width=0.52, height=max(0.15, rate_h.get_value()),
            fill_color=RATE_BLUE, fill_opacity=0.92, stroke_color=TEXT, stroke_width=2,
        ).move_to(rate_base + UP * max(0.15, rate_h.get_value()) / 2))
        rate_lbl = T("rate", size=22, color=RATE_BLUE).next_to(rate_base, DOWN, buff=0.14)
        lbl3 = T("phosphorylation", size=28, color=TEXT, weight=BOLD).move_to([2.25, -1.55, 0])
        obj3 = VGroup(e3, p_disk, rate_bar, rate_lbl, lbl3)

        self.at("electron transport chain")
        self.play(FadeIn(obj1, scale=0.9), run_time=0.5)

        self.at("classify enzyme inhibitors")
        self.play(swap(obj1, obj2, run_time=0.5))

        self.at("phosphorylation")
        self.play(FadeOut(obj2), FadeIn(e3), FadeIn(p_disk), FadeIn(rate_bar), FadeIn(rate_lbl), FadeIn(lbl3), run_time=0.45)
        self.play(p_disk.animate.move_to(e3.get_top() + UP * 0.28),
                  rate_h.animate.set_value(1.85), run_time=0.85, rate_func=smooth)

        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        # Full HopLadder at frame left (here = 3, compact spacing so all 4 fit cleanly)
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.65, y_bottom=-2.45, spacing=1.35, text_w=5.1, hex_h=0.68,
                        level_size=22, title_size=24, note_size=22)

        # Compact tube + GOLD beam and compact rate curve at right
        cuvette = make_cuvette(center=(3.7, 1.35, 0), width=1.15, height=2.1, liquid_frac=0.78)
        beam = Rectangle(width=2.6, height=0.22, fill_color=BEAM_GOLD, fill_opacity=0.85, stroke_width=0).move_to(cuvette.glass.get_center() + DOWN * 0.05)
        beam.layout_ok = True

        mini_plot = Plot(box=(1.8, 5.8, -2.55, -0.35), xr=(0, 24), yr=(0, 70),
                         xticks=(), yticks=(), xlabel="substrate", ylabel="rate",
                         color=TEXT, size=22, label_size=22, stroke=2.5)
        mini_vmax = mini_plot.hline(60, label="Vmax", color=VMAX_GREEN, size=22, dashed=True)
        mini_curve_tr = ValueTracker(0.0)
        mini_curve = mini_plot.live_curve(lambda s: mm(s, 60, 4), mini_curve_tr, color=RATE_BLUE, width=4.5)

        self.add(lad, beam, cuvette, mini_plot, mini_vmax, mini_curve)

        # Single-word cues required by TASK.md
        self.at("light")
        self.play(FadeIn(lad.fill(0, "Light tracks reaction progress")), run_time=0.45)

        self.at("a")
        self.play(FadeIn(lad.fill(1, "Early slope gives starting rate")), run_time=0.45)

        self.at("it")
        self.play(FadeIn(lad.fill(2, "Curves give Vmax and Km")),
                  mini_curve_tr.animate.set_value(24.0), run_time=0.85)

        self.at("and")
        self.play(FadeIn(lad.fill(3, "Controls keep the rates honest")), run_time=0.45)

        self.finish()


class S14End(EndCard):
    LINE = "Light tracks a reaction as it runs, and early rates reveal the enzyme's speed limit."
