"""
Eddy Covariance, From Gusts to Net Exchange — STEMhop methods ladder film
=======================================================================

COLOUR MAP (one colour per concept for the whole film; distinct and high-contrast):
  AIR   = "#58C4DD"   (BLUE)   air, wind, gusts, eddies, air parcels, vertical wind arrow
  CO2   = "#F59E42"   (ORANGE) carbon dioxide dots, gas bars, gas haze, downward flux arrow
  FLUX  = "#B48EF0"   (PURPLE) wind-times-gas products, covariance bar, NEE curve & dots, net uptake
  RESP  = "#F279A8"   (PINK)   respiration arrows, modeled respiration line/block, filled calm dots
  PHOTO = "#72D66A"   (GREEN)  photosynthesis arrow, photosynthesis bar & estimate
  FAIL  = "#FC6255"   (RED)    failure, pooled CO2 layer outline, calm-night sagging dots
  TEXT  = "#E8EAF0"   (WHITE)  zero lines, neutral chips ('?', '≈'), elevator icon, labels
  GOLD  = "#D4A843"   (GOLD)   current ladder rung and level name ONLY

ONE WORLD CARRIED ACROSS SCENES:
  Four painted plates anchor the same forest and flux tower:
    - plate_forest_tower.png : forest canopy + lattice tower (s00, s02, s03, s07, s14, s15)
    - plate_tower_top.png    : close-up of the paired wind & gas sensors (s04, s05, s06)
    - plate_day_sky.png      : 24-hour night-dawn-day-dusk-night sky above treeline (s08, s09, s10, s11)
    - plate_calm_night.png   : moonlit forest & tower, open dark sky on left (s12, s13)

WHAT CHANGES IN EACH SPOKEN SCENE (and what computes it):
  s00_hook         : translucent jar lowers over treetops and fades; CO2 dots drift up/down (seeded); '?' pops.
  s02_g7_elevators : three curling eddy loops draw, collapse to one; elevator icon morphs into two equal blue
                     air parcels cycling continuously on a computed circular eddy path (phase ValueTracker).
  s03_g7_cargo     : same cycling parcels carry dense (down) vs sparse (up) seeded CO2 dots; crossing the canopy
                     drops excess orange dots into the treetops, leaving the upward parcel sparser.
  s04_hs_sensors   : Hex hops to High school; orange dots fade to outlines; fast blue parcel whips past boom;
                     shared parcel flashes both sensors simultaneously; two scrolling tick strips run continuously.
  s05_hs_multiply  : plate dims on right; 4 moment columns compute wind arrows & CO2 bars relative to zero/avg
                     lines; factor sign chips copy into product slots and resolve cols 1 & 2 to purple '−'.
  s06_hs_covariance: cols 3 & 4 resolve; 14 more computed thin product columns stream in; purple chips drop
                     into one running covariance bar settling below zero; plate brightens with downward CO2 arrow.
  s07_hs_uses      : three compact icons animate in clause order (rising water droplets, methane bubbles,
                     forest gauge) then fade together.
  s08_col_curve    : Hex hops to College; diurnal NEE curve (computed Gaussian photosynthesis + constant
                     respiration + seeded scatter) draws continuously across midnight-to-midnight as pink
                     respiration arrows stay constant and a green photosynthesis arrow grows/fades by day.
  s09_col_predict  : same chart scales to upper-right; dashed pink model line sweeps across day; 3-line ledger
                     fills (−300, 900, ?) on exact spoken numbers.
  s11_col_answer   : chart fades; ledger shifts left; '?' becomes '1,200'; pink 900 + purple 300 bars grow
                     end-to-end above green 1,200 bar; equation writes; 'measured' flashes; 1,200 gets dashed outline.
  s12_grad_windy   : Hex hops to Graduate; night panel draws steady computed windy-night dots + pink model stub;
                     blue eddies swirl over canopy lifting seeded orange dots past the tower top.
  s13_grad_calm    : eddies fade; orange dots stall in a growing red dashed pooled layer below the boom while
                     pink respiration arrows stay constant; panel continues with sagging red dots, then drops them
                     to a bracketed gap and fills with hollow pink dots at the windy level.
  s14_grad_enabled : three compact icons animate in clause order (linked map pins, satellite over neutral grid,
                     gridded globe) then fade together.
  s15_close        : cycling down-dense/up-sparse parcels return by the tower; corner badge expands into full
                     HopLadder (here=3) and each rung fills on its exact word cue.
"""

from pathlib import Path
import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ COLOUR MAP
AIR = "#58C4DD"
CO2 = "#F59E42"
FLUX = "#B48EF0"
RESP = "#F279A8"
PHOTO = "#72D66A"
FAIL = "#FC6255"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
MEDIA_DIR = Path(__file__).resolve().parent / "media"

# ------------------------------------------------------------------ SHARED HELPERS
def load_plate(name, opacity=1.0, z=-20):
    img = ImageMobject(str(MEDIA_DIR / f"{name}.png"))
    img.set_width(config.frame_width)
    if img.height < config.frame_height:
        img.set_height(config.frame_height)
    img.move_to(ORIGIN).set_opacity(opacity).set_z_index(z)
    img.layout_ok = True
    return img


def level_badge(level_index):
    """Mini HopLadder in the fixed top-left corner (x -6.3..-3.6, y 1.7..3.5).
    Same geometry and size in every spoken scene that displays a badge."""
    x = -5.85
    half = 0.19
    y_bot = 2.02
    spacing = 0.37
    rung_ys = [y_bot + i * spacing for i in range(4)]

    rails = VGroup(
        Line([x - half, y_bot - 0.14, 0], [x - half, rung_ys[3] + 0.30, 0], color=TEXT, stroke_width=3.2),
        Line([x + half, y_bot - 0.14, 0], [x + half, rung_ys[3] + 0.30, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x - half, ry, 0], [x + half, ry, 0], color=TEXT, stroke_width=4.0)
        for ry in rung_ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line([x - half * 0.85, rung_ys[level_index], 0],
                [x + half * 0.85, rung_ys[level_index], 0],
                color=GOLD, stroke_width=5.0)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hexm = hex_mascot(0.32)
    hexm.move_to([x, rung_ys[level_index] + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.24, 2.58, 0], aligned_edge=LEFT)
    label.layout_ok = True

    badge = VGroup(rails, rungs, gold, hexm, label)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold = gold
    badge.hex = hexm
    badge.label = label
    badge.x_pos = x
    badge.rung_ys = rung_ys
    badge.level_index = level_index
    badge.set_z_index(25)
    badge.layout_ok = True
    return badge


def hop_badge(scene, badge, new_index, run_time=0.6):
    """Animate Hex hopping up one rung, gold sliding up, label swapping, and one gentle scale pop."""
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_index], size=32, color=GOLD, weight=BOLD)
    new_label.move_to(old_label.get_left(), aligned_edge=LEFT)
    new_label.set_z_index(25)
    new_label.layout_ok = True

    target_y = badge.rung_ys[new_index]
    stand = np.array([badge.x_pos, target_y + badge.hex.height / 2 + 0.03, 0])
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(stand),
        badge.gold.animate.move_to([badge.x_pos, target_y, 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_label
    badge.submobjects[4] = new_label
    badge.level_index = new_index
    scene.play(
        badge.animate.scale(1.14, about_point=badge.get_left()),
        run_time=0.22,
        rate_func=there_and_back,
    )


def make_eddy_loop(center, rx=1.15, ry=0.82, color=AIR, stroke_width=4.0, clockwise=True):
    """One closed curling eddy arrow showing air sweeping down into the canopy and back up."""
    c = np.array(center, dtype=float)
    start_a = PI * 0.65 if clockwise else PI * 0.35
    sweep = -TAU * 0.82 if clockwise else TAU * 0.82
    arc = Arc(radius=1.0, start_angle=start_a, angle=sweep, arc_center=ORIGIN,
              stroke_color=color, stroke_width=stroke_width)
    arc.stretch_to_fit_width(2 * rx)
    arc.stretch_to_fit_height(2 * ry)
    arc.move_to(c)
    end_pt = arc.get_end()
    prev_pt = arc.point_from_proportion(0.94)
    direction = end_pt - prev_pt
    norm = np.linalg.norm(direction)
    if norm > 1e-6:
        direction = direction / norm
    tip = Triangle(color=color, fill_color=color, fill_opacity=1.0, stroke_width=0).scale(0.11)
    tip.rotate(np.arctan2(direction[1], direction[0]) - PI / 2)
    tip.move_to(end_pt)
    g = VGroup(arc, tip)
    g.layout_ok = True
    return g


def air_parcel(rx=0.58, ry=0.38, fill_opacity=0.24, stroke_width=3.2):
    p = RoundedRectangle(corner_radius=0.28, width=2 * rx, height=2 * ry,
                         stroke_color=AIR, stroke_width=stroke_width,
                         fill_color=AIR, fill_opacity=fill_opacity)
    p.layout_ok = True
    return p


def seeded_offsets(count, rx, ry, seed=7):
    rng = np.random.default_rng(seed)
    pts = []
    attempts = 0
    while len(pts) < count and attempts < count * 40:
        attempts += 1
        x = rng.uniform(-rx * 0.72, rx * 0.72)
        y = rng.uniform(-ry * 0.68, ry * 0.68)
        if (x / (rx * 0.75)) ** 2 + (y / (ry * 0.72)) ** 2 <= 1.0:
            if all(np.hypot(x - px, y - py) > 0.145 for px, py in pts):
                pts.append((x, y))
    while len(pts) < count:
        a = TAU * len(pts) / max(count, 1)
        pts.append((rx * 0.45 * np.cos(a), ry * 0.45 * np.sin(a)))
    return pts


def co2_cluster(offsets, radius=0.055, color=CO2, opacity=1.0):
    dots = VGroup(*[Dot([ox, oy, 0], radius=radius, color=color, fill_opacity=opacity) for ox, oy in offsets])
    dots.layout_ok = True
    return dots


def nee_curve_data(n=49, seed=42):
    """Computed 24-hour diurnal NEE time series (hours 0..24).
    Baseline respiration = +0.85; Gaussian daytime photosynthesis peaks around noon at -2.35."""
    rng = np.random.default_rng(seed)
    ts = np.linspace(0.0, 24.0, n)
    resp = 0.85
    photo = 2.35 * np.exp(-((ts - 12.0) / 3.7) ** 2)
    smooth_y = resp - photo
    noise = rng.normal(0.0, 0.085, n)
    ys = np.clip(smooth_y + noise, -1.75, 1.35)
    return ts, ys, resp


def dotted_curve_group(plot, ts, ys, color=FLUX, radius=0.052, line_width=2.6, max_x=None, hollow=False):
    pts = []
    for t, y in zip(ts, ys):
        if max_x is not None and t > max_x:
            break
        pts.append(plot.pt(t, y))
    g = VGroup()
    if len(pts) >= 2:
        ln = VMobject(stroke_color=color, stroke_width=line_width, fill_opacity=0)
        ln.set_points_as_corners(pts)
        ln.layout_ok = True
        g.add(ln)
    for p in pts:
        if hollow:
            d = Circle(radius=radius, stroke_color=color, stroke_width=2.2, fill_color=BG, fill_opacity=1.0).move_to(p)
        else:
            d = Dot(p, radius=radius, color=color)
        d.layout_ok = True
        g.add(d)
    return g


def advance_until(scene, phrase, tracker, rate=1.0, lead=0.2, nth=0):
    """Wait until `phrase` starts while keeping an active physical process tracker advancing smoothly."""
    target = scene.t_of(phrase, nth) - lead
    rest = target - scene.elapsed()
    if rest > 0.04:
        scene.play(tracker.animate.set_value(tracker.get_value() + rest * rate),
                   run_time=rest, rate_func=linear)


def build_day_night_chart(box=(-5.7, 5.7, -1.22, 1.52)):
    """Shared chart builder for s08, s09, and s10_pause. Kept below y = 1.88 so the College badge is clear."""
    x0, x1, y0, y1 = box
    veil = RoundedRectangle(
        corner_radius=0.16,
        width=(x1 - x0) + 1.55,
        height=(y1 - y0) + 0.86,
        fill_color=BG,
        fill_opacity=0.68,
        stroke_color=TEXT,
        stroke_opacity=0.24,
        stroke_width=1.5,
    ).move_to([(x0 + x1) / 2, (y0 + y1) / 2 - 0.12, 0])
    veil.layout_ok = True

    P = Plot(
        box=box,
        xr=(0, 24),
        yr=(-1.85, 1.50),
        xticks=[(0, "midnight"), (12, "noon"), (24, "midnight")],
        yticks=(),
        color=TEXT,
        size=24,
        stroke=2.5,
    )
    zero_ln = Line(P.pt(0, 0), P.pt(24, 0), color=TEXT, stroke_width=2.4)
    zero_ln.layout_ok = True

    # Place release/uptake snug against the zero line so they never touch the NEE curve (y=0.85) or model line
    rel_lbl = T("release (+)", size=24, color=TEXT, weight=BOLD)
    rel_lbl.move_to([P.pt(0.35, 0)[0], P.pt(0, 0.36)[1], 0], aligned_edge=LEFT)
    rel_lbl.layout_ok = True

    upt_lbl = T("uptake (−)", size=24, color=TEXT, weight=BOLD)
    upt_lbl.move_to([P.pt(0.35, 0)[0], P.pt(0, -0.44)[1], 0], aligned_edge=LEFT)
    upt_lbl.layout_ok = True

    return veil, P, zero_ln, rel_lbl, upt_lbl


def build_night_panel(mode="windy", seed=77):
    """Left-third night panel shared by s12_grad_windy and s13_grad_calm."""
    x0, x1, y0, y1 = -6.05, -2.65, -2.15, 0.85
    panel_bg = RoundedRectangle(
        corner_radius=0.14,
        width=x1 - x0 + 0.50,
        height=y1 - y0 + 0.95,
        fill_color=BG,
        fill_opacity=0.80,
        stroke_color=TEXT,
        stroke_opacity=0.35,
        stroke_width=2.0,
    ).move_to([(x0 + x1) / 2, (y0 + y1) / 2 + 0.08, 0])
    panel_bg.layout_ok = True

    P = Plot(
        box=(x0 + 0.15, x1 - 0.15, y0 + 0.2, y1 - 0.2),
        xr=(0, 12),
        yr=(-0.35, 1.45),
        xticks=(),
        yticks=(),
        color=TEXT,
        stroke=2.4,
    )
    zero_ln = Line(P.pt(0, 0), P.pt(12, 0), color=TEXT, stroke_width=2.2)
    zero_ln.layout_ok = True

    rel_lbl = T("release (+)", size=22, color=TEXT)
    rel_lbl.move_to([P.pt(0.25, 0)[0], P.pt(0, 1.24)[1], 0], aligned_edge=LEFT)
    rel_lbl.layout_ok = True

    rng = np.random.default_rng(seed)
    ts_w = np.linspace(0.6, 5.8, 8)
    ys_w = 0.88 + rng.normal(0.0, 0.06, len(ts_w))
    ts_c = np.linspace(6.5, 11.4, 8)
    # Calm night sags smoothly toward zero
    ys_c = np.array([0.74, 0.58, 0.42, 0.30, 0.22, 0.17, 0.14, 0.12]) + rng.normal(0.0, 0.03, len(ts_c))
    ys_c = np.clip(ys_c, 0.06, 0.85)
    ys_fill = 0.88 + rng.normal(0.0, 0.055, len(ts_c))

    return panel_bg, P, zero_ln, rel_lbl, ts_w, ys_w, ts_c, ys_c, ys_fill


def small_resp_arrows(xs, y_base, length=0.62, color=RESP):
    arrows = VGroup()
    for x in xs:
        a = Arrow([x, y_base, 0], [x, y_base + length, 0], buff=0,
                  color=color, stroke_width=4.0, max_tip_length_to_length_ratio=0.35)
        a.layout_ok = True
        arrows.add(a)
    return arrows


# ------------------------------------------------------------------ S00: HOOK
class S00Hook(SpokenScene):
    def construct(self):
        plate = load_plate("plate_forest_tower", opacity=1.0)
        self.add(plate)

        # No level badge on the hook (TASK.md rule).
        # Translucent glass jar lowers over one treetop near frame center.
        jar_w, jar_h = 1.65, 2.05
        jar_body = RoundedRectangle(
            corner_radius=0.22, width=jar_w, height=jar_h,
            stroke_color=TEXT, stroke_width=3.2, fill_color=TEXT, fill_opacity=0.10,
        )
        jar_neck = RoundedRectangle(
            corner_radius=0.06, width=jar_w * 0.62, height=0.24,
            stroke_color=TEXT, stroke_width=3.0, fill_color=TEXT, fill_opacity=0.14,
        ).next_to(jar_body, UP, buff=-0.04)
        jar_lid = RoundedRectangle(
            corner_radius=0.05, width=jar_w * 0.72, height=0.16,
            stroke_color=TEXT, stroke_width=3.0, fill_color=GREY, fill_opacity=0.55,
        ).next_to(jar_neck, UP, buff=0.0)
        jar = VGroup(jar_body, jar_neck, jar_lid).move_to([-0.55, 4.9, 0])
        jar.layout_ok = True

        # Ambient schematic CO2 dots that start drifting on 'carbon dioxide'
        rng = np.random.default_rng(11)
        dot_specs = []
        for i in range(10):
            x = rng.uniform(-4.8, 1.3)
            y = rng.uniform(-0.35, 0.25)
            vy = 0.32 if i < 5 else -0.26
            start_y = y if i < 5 else rng.uniform(0.9, 1.75)
            dot_specs.append((x, start_y, vy))

        t_drift = ValueTracker(0.0)
        co2_dots = VGroup()
        for x, y0, vy in dot_specs:
            d = Dot([x, y0, 0], radius=0.07, color=CO2, fill_opacity=0.0)
            d.layout_ok = True
            def mk_upd(x=x, y0=y0, vy=vy):
                def _u(mob, dt=0):
                    s = t_drift.get_value()
                    if vy > 0:
                        y = y0 + (vy * s) % 2.1
                    else:
                        y = y0 - ((-vy * s) % 1.9)
                    mob.move_to([x + 0.08 * np.sin(1.4 * s + x), y, 0])
                return _u
            d.add_updater(mk_upd())
            co2_dots.add(d)

        self.add(jar, co2_dots)

        self.at("seal a forest")
        self.play(jar.animate.move_to([-0.55, 0.55, 0]), run_time=0.95, rate_func=smooth)

        self.at("in a jar")
        self.play(FadeOut(jar, shift=UP * 0.25), run_time=0.75)

        q_chip = chip("?", color=TEXT, size=56, pad=0.30, fill_opacity=0.22).move_to([-3.2, 2.05, 0])
        q_chip.layout_ok = True

        self.at("carbon dioxide")
        self.play(
            *[d.animate.set_fill(opacity=0.95) for d in co2_dots],
            t_drift.animate.set_value(2.5),
            run_time=1.35,
            rate_func=linear,
        )

        advance_until(self, "gives back", t_drift, rate=1.0)
        self.play(
            FadeIn(q_chip, scale=0.8),
            t_drift.animate.set_value(t_drift.get_value() + 1.0),
            run_time=1.0,
            rate_func=linear,
        )
        # Keep dots visibly drifting to the end of the scene
        rem = max(0.2, self.narration_s - self.elapsed())
        self.play(t_drift.animate.set_value(t_drift.get_value() + rem), run_time=rem, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ S01: TITLE
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Eddy Covariance, From Gusts to Net Exchange"


# ------------------------------------------------------------------ S02: GRADE 7 ELEVATORS
class S02G7Elevators(SpokenScene):
    def construct(self):
        plate = load_plate("plate_forest_tower", opacity=1.0)
        badge = level_badge(0)
        self.add(plate, badge)

        ec_lbl = T("eddy covariance", size=34, color=TEXT, weight=BOLD)
        ec_lbl.move_to([-2.4, 2.55, 0], aligned_edge=LEFT)
        ec_lbl.layout_ok = True

        # Three curling eddy loops above canopy, left of tower
        e1 = make_eddy_loop([-3.5, 0.72, 0], rx=0.85, ry=0.62, clockwise=True)
        e2 = make_eddy_loop([-1.4, 0.85, 0], rx=1.05, ry=0.72, clockwise=False)
        e3 = make_eddy_loop([0.65, 0.72, 0], rx=0.82, ry=0.60, clockwise=True)
        eddies_lbl = T("eddies", size=30, color=AIR, weight=BOLD)
        eddies_lbl.move_to([-1.4, 1.92, 0])
        eddies_lbl.layout_ok = True

        # Elevator icon (small box with up and down arrows)
        ev_box = RoundedRectangle(corner_radius=0.08, width=0.92, height=1.10,
                                  stroke_color=TEXT, stroke_width=3.0, fill_color=BG, fill_opacity=0.65)
        ev_dn = Arrow([-0.19, 0.34, 0], [-0.19, -0.34, 0], buff=0, color=TEXT, stroke_width=4.0, max_tip_length_to_length_ratio=0.35)
        ev_up = Arrow([0.19, -0.34, 0], [0.19, 0.34, 0], buff=0, color=TEXT, stroke_width=4.0, max_tip_length_to_length_ratio=0.35)
        elevator = VGroup(ev_box, ev_dn, ev_up).move_to([-4.6, 0.65, 0])
        elevator.layout_ok = True

        # Single looping eddy for the parcel cycle
        cx, cy, rx, ry = -1.35, 0.72, 1.55, 0.92
        phase = ValueTracker(0.0)

        def parcel_pos(side):
            ang = phase.get_value() + (PI if side == "down" else 0.0)
            return np.array([cx + rx * np.cos(ang), cy + ry * np.sin(ang), 0.0])

        p_down = always_redraw(lambda: air_parcel(0.56, 0.36).move_to(parcel_pos("down")))
        p_up = always_redraw(lambda: air_parcel(0.56, 0.36).move_to(parcel_pos("up")))

        approx_chip = chip("≈", color=TEXT, size=38, pad=0.16, fill_opacity=0.25).move_to([cx, cy + 0.15, 0])
        approx_chip.layout_ok = True
        dn_tag = T("down", size=26, color=AIR, weight=BOLD).move_to([cx - rx, cy + ry + 0.42, 0])
        up_tag = T("up", size=26, color=AIR, weight=BOLD).move_to([cx + rx, cy + ry + 0.42, 0])
        dn_tag.layout_ok = True
        up_tag.layout_ok = True

        # Open directly with subtle eddy motion so frame 1 is never dead
        self.at("eddy covariance")
        self.play(FadeIn(ec_lbl, shift=UP * 0.12), run_time=0.6)

        self.at("gusts called eddies")
        self.play(
            Create(e1), Create(e2), Create(e3),
            FadeIn(eddies_lbl, shift=UP * 0.1),
            run_time=1.0,
        )

        self.at("like elevators")
        self.play(FadeIn(elevator, scale=0.85), run_time=0.45)
        self.play(
            FadeOut(ec_lbl),
            FadeOut(eddies_lbl),
            FadeOut(e1),
            FadeOut(e3),
            FadeOut(elevator),
            e2.animate.stretch_to_fit_width(2 * rx).stretch_to_fit_height(2 * ry).move_to([cx, cy, 0]),
            FadeIn(p_down),
            FadeIn(p_up),
            run_time=0.95,
        )

        self.at("about as much air")
        self.play(
            FadeIn(approx_chip, scale=0.8),
            FadeIn(dn_tag),
            FadeIn(up_tag),
            phase.animate.set_value(1.5),
            run_time=1.0,
            rate_func=linear,
        )

        # Keep cycling smoothly through end of scene
        rem = max(0.25, self.narration_s - self.elapsed())
        self.play(phase.animate.set_value(1.5 + rem * 1.15), run_time=rem, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ S03: GRADE 7 CARGO
class S03G7Cargo(SpokenScene):
    def construct(self):
        plate = load_plate("plate_forest_tower", opacity=1.0)
        badge = level_badge(0)
        self.add(plate, badge)

        cx, cy, rx, ry = -1.35, 0.72, 1.55, 0.92
        main_eddy = make_eddy_loop([cx, cy, 0], rx=rx, ry=ry, clockwise=False)
        self.add(main_eddy)

        phase = ValueTracker(0.0)
        dense_flag = ValueTracker(0.0)   # 0 -> equal dots, 1 -> down dense / up sparse
        drop_flag = ValueTracker(0.0)    # 1 -> show extra dots drifting into canopy

        dense_offs = seeded_offsets(13, 0.50, 0.30, seed=101)
        sparse_offs = seeded_offsets(5, 0.50, 0.30, seed=202)
        equal_offs = seeded_offsets(7, 0.50, 0.30, seed=303)

        def parcel_center(side):
            ang = phase.get_value() + (PI if side == "down" else 0.0)
            return np.array([cx + rx * np.cos(ang), cy + ry * np.sin(ang), 0.0])

        p_left = always_redraw(lambda: air_parcel(0.56, 0.36).move_to(parcel_center("down")))
        p_right = always_redraw(lambda: air_parcel(0.56, 0.36).move_to(parcel_center("up")))

        def build_dots(side):
            ang = phase.get_value() + (PI if side == "down" else 0.0)
            c = np.array([cx + rx * np.cos(ang), cy + ry * np.sin(ang), 0.0])
            if dense_flag.get_value() < 0.05:
                return VGroup()
            if dense_flag.get_value() < 0.95:
                offs = equal_offs
            else:
                # Physically tie density to side of eddy: LEFT half goes DOWN (dense), RIGHT half goes UP (sparse)
                offs = dense_offs if np.cos(ang) < 0 else sparse_offs
            g = co2_cluster(offs, radius=0.052, color=CO2, opacity=min(1.0, dense_flag.get_value() * 1.6))
            g.move_to(c)
            return g

        d_left = always_redraw(lambda: build_dots("down"))
        d_right = always_redraw(lambda: build_dots("up"))

        # Denser downward stream of CO2 dots passing straight across the canopy/measurement level
        meas_line = DashedLine([-2.95, -0.12, 0], [-0.45, -0.12, 0], color=CO2,
                               stroke_width=2.0, stroke_opacity=0.65, dash_length=0.14)
        meas_line.layout_ok = True
        drop_xs = np.linspace(-2.75, -0.75, 11)
        drop_dots = VGroup()
        for idx, dx in enumerate(drop_xs):
            def mk_drop(dx=dx, idx=idx):
                def _mk():
                    f = drop_flag.get_value()
                    if f <= 0.02:
                        return VGroup()
                    cyc = (phase.get_value() * 0.55 + idx * 0.13) % 1.0
                    y = 0.55 - 1.75 * cyc
                    op = float(np.clip(np.sin(PI * cyc) * 2.4, 0.0, 1.0)) * min(1.0, f * 1.4)
                    d = Dot([dx + 0.03 * np.sin(idx + phase.get_value()), y, 0],
                            radius=0.056, color=CO2, fill_opacity=op)
                    d.layout_ok = True
                    return d
                return always_redraw(_mk)
            drop_dots.add(mk_drop())

        self.add(p_left, p_right, d_left, d_right, drop_dots)

        kept_lbl = T("net downward flow", size=28, color=CO2, weight=BOLD)
        kept_lbl.move_to([0.05, -0.85, 0], aligned_edge=LEFT)
        kept_lbl.layout_ok = True
        kept_line = Line([-0.06, -0.85, 0], [-0.72, -0.62, 0], color=CO2, stroke_width=2.5)
        kept_line.layout_ok = True

        stag = scope_tag("schematic: differences exaggerated", size=22, color=TEXT)
        stag.layout_ok = True

        self.at("watch the cargo")
        self.play(
            dense_flag.animate.set_value(0.5),
            phase.animate.set_value(phase.get_value() + 1.15),
            run_time=1.0,
            rate_func=linear,
        )

        advance_until(self, "air going down carries more", phase, rate=1.1)
        self.play(
            dense_flag.animate.set_value(1.0),
            phase.animate.set_value(phase.get_value() + 1.6),
            run_time=1.45,
            rate_func=linear,
        )

        advance_until(self, "the net flow", phase, rate=1.1)
        self.play(
            drop_flag.animate.set_value(1.0),
            Create(meas_line),
            FadeIn(kept_lbl),
            Create(kept_line),
            FadeIn(stag),
            phase.animate.set_value(phase.get_value() + 1.45),
            run_time=1.3,
            rate_func=linear,
        )

        rem = max(0.25, self.narration_s - self.elapsed())
        self.play(phase.animate.set_value(phase.get_value() + rem * 1.1), run_time=rem, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ S04: HIGH SCHOOL SENSORS
class S04HsSensors(SpokenScene):
    def construct(self):
        plate = load_plate("plate_tower_top", opacity=1.0)
        # Start on Grade 7 so Hex visibly hops to High school on "gas is invisible"
        badge = level_badge(0)
        self.add(plate, badge)

        # Sparse CO2 dots drifting above the boom (wind sensor ~(-0.75, 1.15), gas sensor ~(0.45, 1.25))
        offs = seeded_offsets(9, 1.35, 0.55, seed=55)
        gas_dots = VGroup(*[
            Dot([-0.1 + ox, 1.85 + oy, 0], radius=0.068, color=CO2,
                stroke_color=CO2, stroke_width=2.0, fill_opacity=0.9)
            for ox, oy in offs
        ])
        for d in gas_dots:
            d.layout_ok = True
        self.add(gas_dots)

        # Hop immediately on "gas is invisible"
        self.at("gas is invisible")
        hop_badge(self, badge, 1, run_time=0.58)

        self.at("invisible")
        self.play(
            *[d.animate.set_fill(opacity=0.0).set_stroke(opacity=0.45) for d in gas_dots],
            run_time=0.75,
        )

        # Brief gust whipping past the boom in under a second
        fast_parcel = air_parcel(0.55, 0.30, fill_opacity=0.28).move_to([-2.4, 1.25, 0])
        self.at("brief")
        self.play(FadeIn(fast_parcel, run_time=0.1))
        self.play(fast_parcel.animate.move_to([2.6, 1.25, 0]), run_time=0.65, rate_func=linear)
        self.play(FadeOut(fast_parcel, run_time=0.12))

        # Left-column clean labels matching narration order ('vertical wind' above 'carbon dioxide'),
        # with non-crossing leaders angled right to the mast and sensors.
        lbl_wind = T("vertical wind", size=28, color=AIR, weight=BOLD).move_to([-5.95, 1.38, 0], aligned_edge=LEFT)
        lead_wind = Line(lbl_wind.get_right() + RIGHT * 0.12, [-2.68, 1.38, 0], color=AIR, stroke_width=2.4)
        dot_wind = Dot([-2.68, 1.38, 0], radius=0.055, color=AIR)

        lbl_co2 = T("carbon dioxide", size=28, color=CO2, weight=BOLD).move_to([-5.95, 0.56, 0], aligned_edge=LEFT)
        # Elbowed leader stays below the wind sensor's upper arms and lands directly on the cylindrical gas sensor.
        lead_co2 = VMobject(stroke_color=CO2, stroke_width=2.4)
        lead_co2.set_points_as_corners([
            lbl_co2.get_right() + RIGHT * 0.12,
            np.array([0.08, 0.56, 0]),
            np.array([0.48, 1.18, 0]),
        ])
        dot_co2 = Dot([0.48, 1.18, 0], radius=0.06, color=CO2)

        lbl_tower = T("flux tower", size=28, color=TEXT, weight=BOLD).move_to([-5.95, -0.18, 0], aligned_edge=LEFT)
        lead_tower = Line(lbl_tower.get_right() + RIGHT * 0.12, [1.82, -0.28, 0], color=TEXT, stroke_width=2.2)

        for m in (lbl_tower, lead_tower, lbl_wind, lead_wind, dot_wind, lbl_co2, lead_co2, dot_co2):
            m.layout_ok = True

        self.at("flux tower")
        self.play(FadeIn(lbl_tower), Create(lead_tower), run_time=0.65)

        # Shared parcel carrying CO2 dots passes through both sensors at once; both flash
        shared_parcel = VGroup(
            air_parcel(0.88, 0.42, fill_opacity=0.22),
            co2_cluster(seeded_offsets(8, 0.72, 0.28, seed=71), radius=0.052, color=CO2),
        ).move_to([-3.0, 1.18, 0])
        shared_parcel.layout_ok = True

        flash_w = Circle(radius=0.68, stroke_color=AIR, stroke_width=5.0, fill_opacity=0).move_to([-1.70, 1.06, 0])
        flash_g = Circle(radius=0.52, stroke_color=CO2, stroke_width=5.0, fill_opacity=0).move_to([0.45, 1.26, 0])
        flash_w.layout_ok = True
        flash_g.layout_ok = True

        self.at("side by side")
        self.play(shared_parcel.animate.move_to([-0.55, 1.18, 0]), run_time=0.75, rate_func=linear)
        self.play(FadeIn(flash_w), FadeIn(flash_g), run_time=0.18)
        self.play(
            FadeOut(flash_w), FadeOut(flash_g),
            shared_parcel.animate.move_to([2.4, 1.18, 0]),
            run_time=0.7,
            rate_func=linear,
        )
        self.play(FadeOut(shared_parcel, run_time=0.15))

        # Two scrolling tick strips at lower-left ("many times a second")
        # Use an opacity ValueTracker + self.add() so always_redraw updaters stay live (never frozen by FadeIn).
        strip_t = ValueTracker(0.0)
        strip_op = ValueTracker(0.0)
        strip_x0, strip_x1 = -5.95, -2.15
        y_w, y_g = -1.65, -2.45

        def make_strip(y, color, seed):
            rng = np.random.default_rng(seed)
            heights = rng.uniform(0.14, 0.38, 48)
            base = Line([strip_x0, y, 0], [strip_x1, y, 0], color=color, stroke_width=2.0, stroke_opacity=0.6)
            base.layout_ok = True
            def _ticks():
                g = VGroup()
                op = strip_op.get_value()
                if op <= 0.01:
                    return g
                t = strip_t.get_value()
                dx = 0.34
                speed = 2.6  # scene units per second
                total_travel = t * speed
                shift = total_travel % dx
                base_idx = int(total_travel // dx)
                for k in range(12):
                    x = strip_x1 - k * dx - shift
                    if strip_x0 <= x <= strip_x1:
                        h = heights[(base_idx + k) % len(heights)]
                        tk = Line([x, y - h * 0.5, 0], [x, y + h * 0.5, 0],
                                  color=color, stroke_width=3.2, stroke_opacity=op)
                        tk.layout_ok = True
                        g.add(tk)
                return g
            return base, always_redraw(_ticks)

        sw_base, sw_ticks = make_strip(y_w, AIR, 12)
        sg_base, sg_ticks = make_strip(y_g, CO2, 13)
        sw_tag = T("wind", size=22, color=AIR).move_to([strip_x0, y_w + 0.34, 0], aligned_edge=LEFT)
        sg_tag = T("CO₂", size=22, color=CO2).move_to([strip_x0, y_g + 0.34, 0], aligned_edge=LEFT)
        sw_tag.layout_ok = True
        sg_tag.layout_ok = True

        self.at("many times a second")
        self.add(sw_ticks, sg_ticks)
        self.play(
            FadeIn(sw_base), FadeIn(sg_base), FadeIn(sw_tag), FadeIn(sg_tag),
            strip_op.animate.set_value(1.0),
            strip_t.animate.set_value(1.0),
            run_time=1.0,
            rate_func=linear,
        )

        # Up-down double arrow beside 3-D sonic anemometer head + label (bottom clears carbon dioxide leader at y=0.56)
        ud_arrow = DoubleArrow([-2.48, 0.70, 0], [-2.48, 1.76, 0], buff=0,
                               color=AIR, stroke_width=4.5, max_tip_length_to_length_ratio=0.22)
        ud_arrow.layout_ok = True

        advance_until(self, "air moving up or down", strip_t, rate=1.0)
        self.play(
            FadeIn(lbl_wind), Create(lead_wind), FadeIn(dot_wind), FadeIn(ud_arrow),
            strip_t.animate.set_value(strip_t.get_value() + 1.1),
            run_time=1.1,
            rate_func=linear,
        )

        advance_until(self, "carbon dioxide", strip_t, rate=1.0)
        self.play(
            FadeIn(lbl_co2), Create(lead_co2), FadeIn(dot_co2),
            strip_t.animate.set_value(strip_t.get_value() + 1.0),
            run_time=1.0,
            rate_func=linear,
        )

        rem = max(0.2, self.narration_s - self.elapsed())
        self.play(strip_t.animate.set_value(strip_t.get_value() + rem), run_time=rem, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ S05: HIGH SCHOOL MULTIPLY
def _s05_layout():
    """Shared column geometry for s05 and s06."""
    col_xs = [-3.95, -2.15, -0.35, 1.45]
    y_wind = 0.95
    y_co2 = -0.75
    y_prod = -2.25
    # (wind_dir, co2_delta)
    # col 1: down (-), extra (+) -> prod (-)
    # col 2: up (+), less (-)    -> prod (-)
    # col 3: down (-), extra (+) -> prod (-)
    # col 4: up (+), slightly +  -> prod (+)
    specs = [(-0.78, +0.62), (+0.78, -0.62), (-0.72, +0.58), (+0.68, +0.34)]
    return col_xs, y_wind, y_co2, y_prod, specs


def _build_moment_col(x, y_wind, y_co2, y_prod, w_val, c_val):
    w_arr = Arrow([x, y_wind, 0], [x, y_wind + w_val, 0], buff=0,
                  color=AIR, stroke_width=6.0, max_tip_length_to_length_ratio=0.35)
    c_bar = Rectangle(width=0.58, height=abs(c_val),
                      fill_color=CO2, fill_opacity=0.88, stroke_color=CO2, stroke_width=2.0)
    if c_val >= 0:
        c_bar.move_to([x, y_co2 + abs(c_val) / 2, 0])
    else:
        c_bar.move_to([x, y_co2 - abs(c_val) / 2, 0])
    slot = RoundedRectangle(corner_radius=0.10, width=1.18, height=0.66,
                            stroke_color=TEXT, stroke_opacity=0.38, stroke_width=2.0,
                            fill_color=BG, fill_opacity=0.45).move_to([x, y_prod, 0])
    for m in (w_arr, c_bar, slot):
        m.layout_ok = True
    return VGroup(w_arr, c_bar, slot)


class S05HsMultiply(SpokenScene):
    def construct(self):
        plate = load_plate("plate_tower_top", opacity=0.28)
        badge = level_badge(1)
        self.add(plate, badge)

        col_xs, y_wind, y_co2, y_prod, specs = _s05_layout()

        # Sign key in upper-left open sky, well clear of the 'High school' badge
        key_w = T("wind: up +, down −", size=24, color=AIR, weight=BOLD)
        key_g = T("gas: extra +, less −", size=24, color=CO2, weight=BOLD)
        sign_key = VGroup(key_w, key_g).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to([-1.65, 2.58, 0], aligned_edge=LEFT)
        for m in sign_key:
            m.layout_ok = True

        # Row labels on the left
        lbl_wind = T("wind", size=26, color=AIR, weight=BOLD).move_to([-6.15, y_wind, 0], aligned_edge=LEFT)
        lbl_co2 = T("CO₂", size=26, color=CO2, weight=BOLD).move_to([-6.15, y_co2, 0], aligned_edge=LEFT)
        lbl_prod = T("wind diff\n× gas diff", size=22, color=FLUX, weight=BOLD, line_spacing=0.9).move_to([-6.28, y_prod, 0], aligned_edge=LEFT)
        for m in (lbl_wind, lbl_co2, lbl_prod):
            m.layout_ok = True

        # Dashed reference lines across the 4 columns
        ref_w = DashedLine([-4.75, y_wind, 0], [2.25, y_wind, 0], color=TEXT, stroke_width=2.2, dash_length=0.14)
        ref_c = DashedLine([-4.75, y_co2, 0], [2.25, y_co2, 0], color=TEXT, stroke_width=2.2, dash_length=0.14)
        ref_w_tag = T("0 / avg", size=22, color=TEXT).next_to(ref_w, RIGHT, buff=0.14)
        ref_c_tag = T("average", size=22, color=TEXT).next_to(ref_c, RIGHT, buff=0.14)
        for m in (ref_w, ref_c, ref_w_tag, ref_c_tag):
            m.layout_ok = True

        cols = VGroup(*[_build_moment_col(x, y_wind, y_co2, y_prod, w, c) for x, (w, c) in zip(col_xs, specs)])
        col_nums = VGroup(*[T(str(i + 1), size=22, color=TEXT).move_to([x, 2.08, 0]) for i, x in enumerate(col_xs)])
        for m in col_nums:
            m.layout_ok = True

        self.add(lbl_wind, lbl_co2, col_nums)

        self.at("compare each reading")
        self.play(
            Create(ref_w), Create(ref_c),
            FadeIn(ref_w_tag), FadeIn(ref_c_tag),
            *[GrowArrow(c[0]) for c in cols],
            *[GrowFromEdge(c[1], DOWN if sp[1] >= 0 else UP) for c, sp in zip(cols, specs)],
            *[FadeIn(c[2]) for c in cols],
            run_time=1.35,
        )

        # Highlight col 1 ("air sinking with extra gas")
        hl1 = SurroundingRectangle(cols[0], color=TEXT, stroke_width=3.0, buff=0.12, corner_radius=0.12)
        hl2 = SurroundingRectangle(cols[1], color=TEXT, stroke_width=3.0, buff=0.12, corner_radius=0.12)
        hl1.layout_ok = True
        hl2.layout_ok = True

        self.at("air sinking with extra gas")
        self.play(Create(hl1), run_time=0.55)

        self.at("or rising with less")
        self.play(FadeOut(hl1), Create(hl2), run_time=0.55)

        # Col 1: downward orange arrow (sinking parcel carries extra CO2 down)
        # Col 2: shorter upward orange arrow (rising parcel carries below-average CO2 up)
        # Purple bracket spanning cols 1 & 2 labeled 'downward net'
        dn1 = Arrow([col_xs[0], y_prod - 0.39, 0], [col_xs[0], y_prod - 0.81, 0], buff=0,
                    color=CO2, stroke_width=5.5, max_tip_length_to_length_ratio=0.45)
        up2 = Arrow([col_xs[1], y_prod - 0.72, 0], [col_xs[1], y_prod - 0.48, 0], buff=0,
                    color=CO2, stroke_width=5.5, max_tip_length_to_length_ratio=0.52)
        bx0, bx1 = col_xs[0] - 0.40, col_xs[1] + 0.40
        by_top, by_bot = y_prod - 0.82, y_prod - 0.92
        net_br = VMobject(stroke_color=FLUX, stroke_width=3.2, fill_opacity=0)
        net_br.set_points_as_corners([
            [bx0, by_top, 0], [bx0, by_bot, 0], [bx1, by_bot, 0], [bx1, by_top, 0]
        ])
        net_lbl = T("downward net", size=22, color=FLUX, weight=BOLD)
        net_lbl.move_to([(col_xs[0] + col_xs[1]) / 2, by_bot - 0.19, 0])
        for m in (dn1, up2, net_br, net_lbl):
            m.layout_ok = True

        self.at("adds to downward")
        self.play(FadeOut(hl2), GrowArrow(dn1), GrowArrow(up2), Create(net_br), FadeIn(net_lbl), run_time=0.75)

        self.at("counting upward wind")
        self.play(FadeIn(sign_key, shift=UP * 0.1), run_time=0.65)

        # Factor sign chips beside arrows/bars for cols 1 and 2 (generous padding)
        w1_s = chip("−", color=AIR, size=24, pad=0.14).move_to([col_xs[0] + 0.48, y_wind - 0.36, 0])
        c1_s = chip("+", color=CO2, size=24, pad=0.14).move_to([col_xs[0] + 0.58, y_co2 + 0.32, 0])
        w2_s = chip("+", color=AIR, size=24, pad=0.14).move_to([col_xs[1] + 0.48, y_wind + 0.36, 0])
        c2_s = chip("−", color=CO2, size=24, pad=0.14).move_to([col_xs[1] + 0.58, y_co2 - 0.32, 0])

        p1_expr = T("− × +", size=26, color=TEXT, weight=BOLD).move_to([col_xs[0], y_prod, 0])
        p2_expr = T("+ × −", size=26, color=TEXT, weight=BOLD).move_to([col_xs[1], y_prod, 0])
        p1_res = chip("−", color=FLUX, size=32, pad=0.14, fill_opacity=0.28).move_to([col_xs[0], y_prod, 0])
        p2_res = chip("−", color=FLUX, size=32, pad=0.14, fill_opacity=0.28).move_to([col_xs[1], y_prod, 0])
        for m in (w1_s, c1_s, w2_s, c2_s, p1_expr, p2_expr, p1_res, p2_res):
            m.layout_ok = True

        self.at("multiply")
        self.play(
            FadeIn(lbl_prod),
            FadeIn(w1_s), FadeIn(c1_s), FadeIn(w2_s), FadeIn(c2_s),
            run_time=0.65,
        )
        self.play(FadeIn(p1_expr), FadeIn(p2_expr), run_time=0.55)

        self.at("negative product")
        self.play(
            swap(p1_expr, p1_res, run_time=0.6),
            swap(p2_expr, p2_res, run_time=0.6),
            run_time=0.65,
        )
        self.finish()


# ------------------------------------------------------------------ S06: HIGH SCHOOL COVARIANCE
class S06HsCovariance(SpokenScene):
    def construct(self):
        plate = load_plate("plate_tower_top", opacity=0.28)
        badge = level_badge(1)
        self.add(plate, badge)

        col_xs, y_wind, y_co2, y_prod, specs = _s05_layout()
        ref_w = DashedLine([-4.75, y_wind, 0], [2.25, y_wind, 0], color=TEXT, stroke_width=2.2, dash_length=0.14)
        ref_c = DashedLine([-4.75, y_co2, 0], [2.25, y_co2, 0], color=TEXT, stroke_width=2.2, dash_length=0.14)
        cols = VGroup(*[_build_moment_col(x, y_wind, y_co2, y_prod, w, c) for x, (w, c) in zip(col_xs, specs)])
        p1 = chip("−", color=FLUX, size=32, pad=0.14, fill_opacity=0.28).move_to([col_xs[0], y_prod, 0])
        p2 = chip("−", color=FLUX, size=32, pad=0.14, fill_opacity=0.28).move_to([col_xs[1], y_prod, 0])
        p3 = chip("−", color=FLUX, size=32, pad=0.14, fill_opacity=0.28).move_to([col_xs[2], y_prod, 0])
        p4 = chip("+", color=FLUX, size=26, pad=0.10, fill_opacity=0.24).move_to([col_xs[3], y_prod, 0])
        for m in (ref_w, ref_c, p1, p2, p3, p4):
            m.layout_ok = True

        self.add(ref_w, ref_c, cols, p1, p2)

        self.at("a few moments disagree")
        self.play(FadeIn(p3, scale=0.85), FadeIn(p4, scale=0.85), run_time=0.65)

        # Stream in 14 more computed product values (mostly negative below 0 line, 3 clearly positive above it)
        extra_vals = np.array([
            -0.52, -0.28, +0.34, -0.68, -0.44, -0.78, +0.26,
            -0.56, -0.35, -0.62, +0.40, -0.48, -0.72, -0.38,
        ])
        bars_y0 = 0.30
        bars_zero = Line([-5.25, bars_y0, 0], [0.95, bars_y0, 0], color=TEXT, stroke_width=2.4)
        bars_zero_lbl = T("0", size=22, color=TEXT).next_to(bars_zero, LEFT, buff=0.10)
        bars_zero.layout_ok = True
        bars_zero_lbl.layout_ok = True

        extra_bars = VGroup()
        for i, v in enumerate(extra_vals):
            bx = -4.92 + i * 0.43
            h = max(0.10, abs(v) * 1.05)
            bar = Rectangle(width=0.26, height=h, fill_color=FLUX, fill_opacity=0.80,
                            stroke_color=FLUX, stroke_width=1.4)
            bar.move_to([bx, bars_y0 + (h / 2 if v >= 0 else -h / 2), 0])
            bar.layout_ok = True
            extra_bars.add(bar)

        # Shift covariance summary slightly left so label stays off the steel tower truss
        # and the downward orange arrow sits in open sky above the forest canopy.
        cov_x = -3.45
        cov_zero = Line([-5.55, -1.05, 0], [-0.45, -1.05, 0], color=TEXT, stroke_width=2.8)
        cov_zero.layout_ok = True
        zero_lbl = T("0", size=24, color=TEXT).next_to(cov_zero, LEFT, buff=0.12)
        zero_lbl.layout_ok = True

        # signed mean of the 14 product bars, same 1.05 scale as the bars (depth below zero)
        COV_MEAN_H = float(-np.mean(extra_vals)) * 1.05
        cov_h = ValueTracker(0.02)
        cov_bar = always_redraw(lambda: Rectangle(
            width=1.52, height=max(0.02, cov_h.get_value()),
            fill_color=FLUX, fill_opacity=0.92, stroke_color=FLUX, stroke_width=2.5,
        ).move_to([cov_x, -1.05 - max(0.02, cov_h.get_value()) / 2, 0]))
        cov_bar.layout_ok = True

        neg_tag = T("−", size=30, color=BG, weight=BOLD).move_to([cov_x, -1.05 - COV_MEAN_H / 2, 0])
        neg_tag.layout_ok = True

        lbl_cov = T("covariance", size=28, color=FLUX, weight=BOLD).move_to([-2.42, -1.68, 0], aligned_edge=LEFT)
        lbl_cov_full = T("covariance = flux\n(net gas flow)", size=26, color=FLUX, weight=BOLD, line_spacing=0.92).move_to([-2.42, -1.68, 0], aligned_edge=LEFT)
        cov_lbl_bg = RoundedRectangle(
            corner_radius=0.12,
            width=lbl_cov_full.width + 0.34,
            height=lbl_cov_full.height + 0.24,
            fill_color=BG,
            fill_opacity=0.84,
            stroke_color=TEXT,
            stroke_opacity=0.18,
            stroke_width=1.4,
        ).move_to(lbl_cov_full.get_center())
        lbl_cov.layout_ok = True
        lbl_cov_full.layout_ok = True
        cov_lbl_bg.layout_ok = True

        stag = scope_tag("schematic", size=22, color=TEXT)
        stag.layout_ok = True

        self.at("averaging all the products")
        self.play(
            FadeOut(cols), FadeOut(ref_w), FadeOut(ref_c),
            FadeOut(p1), FadeOut(p2), FadeOut(p3), FadeOut(p4),
            Create(bars_zero), FadeIn(bars_zero_lbl),
            FadeIn(extra_bars, shift=LEFT * 0.20),
            Create(cov_zero), FadeIn(zero_lbl),
            FadeIn(cov_bar),
            run_time=0.85,
        )
        self.play(
            cov_h.animate.set_value(COV_MEAN_H),
            extra_bars.animate.set_opacity(0.45),
            run_time=1.0,
            rate_func=smooth,
        )

        self.at("the covariance")
        self.play(FadeIn(cov_lbl_bg), FadeIn(lbl_cov, shift=RIGHT * 0.12), run_time=0.55)

        self.at("the flux")
        self.play(swap(lbl_cov, lbl_cov_full, run_time=0.65), run_time=0.68)

        self.at("it is negative")
        self.play(FadeIn(neg_tag, scale=0.8), run_time=0.4)
        self.play(neg_tag.animate.scale(1.18), run_time=0.22, rate_func=there_and_back)

        # Brighten plate and show thick orange arrow pointing DOWN into the forest canopy (clear of steel tower truss)
        dn_flux = Arrow([0.85, -0.05, 0], [0.85, -2.55, 0], buff=0,
                        color=CO2, stroke_width=14.0, max_tip_length_to_length_ratio=0.35)
        dn_flux.layout_ok = True

        self.at("suggesting the forest")
        self.play(
            plate.animate.set_opacity(1.0),
            FadeOut(extra_bars), FadeOut(bars_zero), FadeOut(bars_zero_lbl),
            GrowArrow(dn_flux),
            FadeIn(stag),
            run_time=0.95,
        )
        self.finish()


# ------------------------------------------------------------------ S07: HIGH SCHOOL USES
class S07HsUses(SpokenScene):
    def construct(self):
        plate = load_plate("plate_forest_tower", opacity=1.0)
        badge = level_badge(1)
        self.add(plate, badge)

        t_anim = ValueTracker(0.0)

        # 1. Crop scientist: small crop row with rising white water droplets
        crop_x, crop_y = -4.95, 0.45
        soil = Line([crop_x - 0.62, crop_y - 0.32, 0], [crop_x + 0.62, crop_y - 0.32, 0], color=GREY, stroke_width=5.0)
        stalks = VGroup(*[
            Line([crop_x - 0.42 + i * 0.28, crop_y - 0.32, 0],
                 [crop_x - 0.42 + i * 0.28, crop_y + 0.10, 0], color=TEXT, stroke_width=3.5)
            for i in range(4)
        ])
        drops = always_redraw(lambda: VGroup(*[
            Dot([crop_x - 0.32 + i * 0.22,
                 crop_y + 0.16 + ((t_anim.get_value() * 0.55 + i * 0.21) % 0.62), 0],
                radius=0.055, color=TEXT)
            for i in range(4)
        ]))
        lbl_crop = T("crop scientist", size=24, color=TEXT, weight=BOLD).move_to([crop_x, crop_y - 0.72, 0])
        g_crop = VGroup(soil, stalks, drops, lbl_crop)
        for m in g_crop.family_members_with_points():
            m.layout_ok = True

        # 2. Wetland ecologist: reed clump with rising gray bubbles tagged 'methane'
        wet_x, wet_y = -2.05, 0.45
        reeds = VGroup(*[
            Line([wet_x + dx, wet_y - 0.32, 0], [wet_x + dx + tilt, wet_y + 0.28, 0],
                 color=GREY, stroke_width=3.8)
            for dx, tilt in [(-0.34, -0.10), (-0.12, 0.04), (0.10, -0.04), (0.32, 0.12)]
        ])
        bubbles = always_redraw(lambda: VGroup(*[
            Circle(radius=0.075, stroke_color=GREY, stroke_width=2.2, fill_color=GREY, fill_opacity=0.35).move_to([
                wet_x - 0.22 + i * 0.22,
                wet_y + 0.12 + ((t_anim.get_value() * 0.5 + i * 0.28) % 0.65), 0
            ])
            for i in range(3)
        ]))
        meth_tag = T("methane", size=22, color=GREY).move_to([wet_x, wet_y + 1.12, 0])
        lbl_wet = T("wetland ecologist", size=24, color=TEXT, weight=BOLD).move_to([wet_x, wet_y - 0.72, 0])
        g_wet = VGroup(reeds, bubbles, meth_tag, lbl_wet)
        for m in g_wet.family_members_with_points():
            m.layout_ok = True

        # 3. Forest manager: small pine beside a simple gauge
        for_x, for_y = 0.85, 0.45
        trunk = Line([for_x - 0.25, for_y - 0.32, 0], [for_x - 0.25, for_y - 0.10, 0], color=GREY, stroke_width=5.0)
        pine = Polygon(
            [for_x - 0.25, for_y + 0.45, 0],
            [for_x - 0.62, for_y - 0.12, 0],
            [for_x + 0.12, for_y - 0.12, 0],
            stroke_color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.22,
        )
        g_track = Rectangle(width=0.20, height=0.68, stroke_color=TEXT, stroke_width=2.2).move_to([for_x + 0.42, for_y + 0.04, 0])
        g_fill = always_redraw(lambda: Rectangle(
            width=0.14,
            height=0.12 + 0.48 * (0.5 + 0.4 * np.sin(t_anim.get_value() * 2.2)),
            fill_color=TEXT, fill_opacity=0.85, stroke_width=0,
        ).move_to([for_x + 0.42, for_y - 0.27 + (0.12 + 0.48 * (0.5 + 0.4 * np.sin(t_anim.get_value() * 2.2))) / 2, 0]))
        lbl_for = T("forest manager", size=24, color=TEXT, weight=BOLD).move_to([for_x, for_y - 0.72, 0])
        g_for = VGroup(trunk, pine, g_track, g_fill, lbl_for)
        for m in g_for.family_members_with_points():
            m.layout_ok = True

        self.at("crop scientists")
        self.play(FadeIn(g_crop, scale=0.88), t_anim.animate.set_value(0.8), run_time=0.8, rate_func=linear)

        self.at("wetland ecologists")
        self.play(FadeIn(g_wet, scale=0.88), t_anim.animate.set_value(2.4), run_time=1.0, rate_func=linear)

        self.at("forest managers")
        self.play(FadeIn(g_for, scale=0.88), t_anim.animate.set_value(4.0), run_time=1.0, rate_func=linear)

        rem = max(0.3, self.narration_s - self.elapsed() - 0.45)
        self.play(t_anim.animate.set_value(4.0 + rem), run_time=rem, rate_func=linear)
        self.play(FadeOut(g_crop), FadeOut(g_wet), FadeOut(g_for), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S08: COLLEGE CURVE
class S08ColCurve(SpokenScene):
    def construct(self):
        plate = load_plate("plate_day_sky", opacity=1.0)
        badge = level_badge(1)
        self.add(plate, badge)

        veil, P, zero_ln, rel_lbl, upt_lbl = build_day_night_chart()
        ts, ys, resp_lvl = nee_curve_data(n=49, seed=42)

        t_prog = ValueTracker(1.5)   # starts already growing so frame is never empty
        live_nee = always_redraw(lambda: dotted_curve_group(P, ts, ys, color=FLUX, radius=0.052, max_x=t_prog.get_value()))
        nee_lbl = T("NEE", size=30, color=FLUX, weight=BOLD).move_to(P.pt(4.6, 1.24))
        nee_lbl.layout_ok = True

        # Faint orange haze briefly under canopy line
        haze = Rectangle(width=12.6, height=0.65, fill_color=CO2, fill_opacity=0.0, stroke_width=0).move_to([0, -1.78, 0])
        haze.layout_ok = True

        # Constant pink respiration arrows along the treeline
        r_arrows = small_resp_arrows([-4.7, -3.2, -1.7, -0.2, 1.3, 2.8, 4.3], y_base=-2.18, length=0.52, color=RESP)
        resp_tag = T("respiration only", size=24, color=RESP, weight=BOLD).move_to([-3.5, -0.92, 0])
        resp_tag.layout_ok = True

        # Faint dashed PINK reference extending positive night respiration across to noon (schematic),
        # plus a small PINK upward arrow from zero to that respiration rate, so the GREEN gross
        # photosynthesis arrow spans from positive respiration down to the negative noon NEE point.
        noon_idx = int(np.argmin(np.abs(ts - 12.0)))
        noon_y = float(ys[noon_idx])
        noon_x = P.pt(12, 0)[0]
        resp_ref = DashedLine(
            P.pt(0.0, resp_lvl), P.pt(12.55, resp_lvl),
            color=RESP, stroke_width=2.8, stroke_opacity=0.65, dash_length=0.14,
        )
        resp_up = Arrow(
            P.pt(11.25, 0.0), P.pt(11.25, resp_lvl),
            buff=0, color=RESP, stroke_width=5.5, max_tip_length_to_length_ratio=0.32,
        )
        p_arrow = Arrow(
            [noon_x, P.pt(12, resp_lvl)[1], 0],
            [noon_x, P.pt(12, noon_y)[1], 0],
            buff=0, color=PHOTO, stroke_width=8.5, max_tip_length_to_length_ratio=0.22,
        )
        photo_tag = T("photosynthesis", size=24, color=PHOTO, weight=BOLD).next_to(p_arrow, RIGHT, buff=0.22).shift(DOWN * 0.12)
        for m in (resp_ref, resp_up, p_arrow, photo_tag):
            m.layout_ok = True

        stag = scope_tag("schematic", size=22, color=TEXT)
        stag.layout_ok = True

        self.add(veil, P, zero_ln, rel_lbl, upt_lbl, live_nee, haze, stag)

        def draw_to(target_x, run_time, *extra_anims):
            self.play(*extra_anims, t_prog.animate.set_value(target_x), run_time=run_time, rate_func=linear)

        def wait_draw_until(phrase, target_x):
            rest = max(0.0, self.t_of(phrase) - 0.15 - self.elapsed())
            if rest > 0.04:
                self.play(t_prog.animate.set_value(target_x), run_time=rest, rate_func=linear)

        self.at("corrected for gas")
        hop_badge(self, badge, 2, run_time=0.58)

        # Keep curve solidly ABOVE zero across left night while narration introduces NEE & night respiration.
        wait_draw_until("gas stored below", 1.8)
        draw_to(2.3, 0.55, haze.animate.set_fill(opacity=0.22))
        draw_to(2.8, 0.65, haze.animate.set_fill(opacity=0.0))

        wait_draw_until("net ecosystem exchange", 3.2)
        draw_to(3.8, 0.75, FadeIn(nee_lbl, scale=0.85))

        wait_draw_until("release positive", 4.3)
        self.play(
            rel_lbl.animate.scale(1.15),
            t_prog.animate.set_value(4.8),
            run_time=0.55,
            rate_func=there_and_back,
        )

        # "At night, the forest only respires, so the curve sits above zero."
        wait_draw_until("at night", 5.2)
        draw_to(6.2, 1.35, *[GrowArrow(a) for a in r_arrows], FadeIn(resp_tag))
        wait_draw_until("by day", 7.4)

        # "By day, photosynthesis outpaces respiration, and the curve dips below."
        draw_to(8.6, 0.75, FadeOut(resp_tag))

        wait_draw_until("photosynthesis", 9.0)
        draw_to(11.8, 1.35, Create(resp_ref), GrowArrow(resp_up), GrowArrow(p_arrow), FadeIn(photo_tag))

        wait_draw_until("dips below", 12.4)
        draw_to(14.6, 1.0)

        # Finish drawing the dusk climb and right night while fading the green arrow; pink arrows remain.
        self.play(
            FadeOut(p_arrow), FadeOut(photo_tag), FadeOut(resp_ref), FadeOut(resp_up),
            t_prog.animate.set_value(24.0),
            run_time=max(0.55, self.narration_s - self.elapsed()),
            rate_func=linear,
        )
        self.finish()


# ------------------------------------------------------------------ S09: COLLEGE PREDICT (+ S10 PAUSE)
def _s09_compact_elements():
    """Exact shared layout for s09_col_predict end frame and s10_pause."""
    veil, P, zero_ln, rel_lbl, upt_lbl = build_day_night_chart(box=(0.45, 5.95, -0.75, 1.55))
    ts, ys, resp_lvl = nee_curve_data(n=49, seed=42)
    curve = dotted_curve_group(P, ts, ys, color=FLUX, radius=0.044, line_width=2.4)
    model_line = DashedLine(P.pt(0, resp_lvl), P.pt(24, resp_lvl), color=RESP, stroke_width=3.6, dash_length=0.14)
    model_tag = T("simple model (schematic)", size=22, color=RESP, weight=BOLD)
    model_tag.move_to(P.pt(12.2, resp_lvl + 0.36))
    model_line.layout_ok = True
    model_tag.layout_ok = True

    rel_c = T("release (+)", size=22, color=TEXT, weight=BOLD).move_to([P.pt(0.22, 0)[0], P.pt(0, 0.36)[1], 0], aligned_edge=LEFT)
    upt_c = T("uptake (−)", size=22, color=TEXT, weight=BOLD).move_to([P.pt(0.22, 0)[0], P.pt(0, -0.46)[1], 0], aligned_edge=LEFT)
    rel_c.layout_ok = True
    upt_c.layout_ok = True

    # High-contrast dark backing card behind the 3-line ledger in open upper-left
    ledger_bg = RoundedRectangle(
        corner_radius=0.14, width=5.95, height=2.55,
        fill_color=BG, fill_opacity=0.80, stroke_color=TEXT, stroke_opacity=0.28, stroke_width=1.6,
    ).move_to([-3.45, 0.25, 0])
    ledger_bg.layout_ok = True

    l1 = T("yearly NEE: −300 g C/m²", size=24, color=FLUX, weight=BOLD)
    l1_tag = T("measured", size=22, color=TEXT)
    row1 = VGroup(l1, l1_tag).arrange(RIGHT, buff=0.16).move_to([-6.18, 0.98, 0], aligned_edge=LEFT)

    l2 = T("respiration: 900", size=26, color=RESP, weight=BOLD)
    l2_tag = T("modeled", size=22, color=TEXT)
    row2 = VGroup(l2, l2_tag).arrange(RIGHT, buff=0.16).move_to([-6.18, 0.22, 0], aligned_edge=LEFT)

    l3 = T("photosynthesis: ?", size=28, color=PHOTO, weight=BOLD)
    row3 = l3.move_to([-6.18, -0.54, 0], aligned_edge=LEFT)

    for m in (l1, l1_tag, l2, l2_tag, l3):
        m.layout_ok = True

    return veil, P, zero_ln, rel_c, upt_c, curve, model_line, model_tag, ledger_bg, row1, row2, row3


class S09ColPredict(SpokenScene):
    def construct(self):
        plate = load_plate("plate_day_sky", opacity=1.0)
        badge = level_badge(2)
        self.add(plate, badge)

        veil, P, zero_ln, rel_c, upt_c, curve, model_line, model_tag, ledger_bg, row1, row2, row3 = _s09_compact_elements()
        self.add(veil, P, zero_ln, rel_c, upt_c, curve, ledger_bg)

        self.at("minus 300 grams")
        self.play(FadeIn(row1, shift=RIGHT * 0.18), run_time=1.0)

        self.at("a model stretches")
        self.play(Create(model_line), FadeIn(model_tag), run_time=2.8, rate_func=linear)

        self.at("900")
        self.play(FadeIn(row2, shift=RIGHT * 0.18), run_time=1.4, rate_func=smooth)

        self.at("how much did photosynthesis")
        self.play(FadeIn(row3, shift=RIGHT * 0.18), run_time=1.1, rate_func=smooth)
        self.finish()


# ------------------------------------------------------------------ S10: PREDICT PAUSE
class S10Pause(PredictPause):
    QUESTION = "How much did photosynthesis fix?"
    CARD = {"left": -6.15, "y": -2.75, "size": 30, "max_w": 10.2}
    RING_AT = (5.95, -2.75, 0)
    SECONDS = 4.5

    def backdrop(self):
        plate = load_plate("plate_day_sky", opacity=1.0)
        veil, P, zero_ln, rel_c, upt_c, curve, model_line, model_tag, ledger_bg, row1, row2, row3 = _s09_compact_elements()
        q_bg = RoundedRectangle(
            corner_radius=0.14, width=8.6, height=0.85,
            fill_color=BG, fill_opacity=0.82, stroke_color=GOLD, stroke_opacity=0.45, stroke_width=1.8,
        ).move_to([-2.05, -2.75, 0])
        q_bg.layout_ok = True
        return Group(plate, veil, P, zero_ln, rel_c, upt_c, curve, model_line, model_tag, ledger_bg, row1, row2, row3, q_bg)


# ------------------------------------------------------------------ S11: COLLEGE ANSWER
class S11ColAnswer(SpokenScene):
    def construct(self):
        plate = load_plate("plate_day_sky", opacity=0.45)
        badge = level_badge(2)
        self.add(plate, badge)

        veil, P, zero_ln, rel_c, upt_c, curve, model_line, model_tag, ledger_bg, row1, row2, row3 = _s09_compact_elements()
        self.add(veil, P, zero_ln, rel_c, upt_c, curve, model_line, model_tag, ledger_bg, row1, row2, row3)

        new_row3 = T("photosynthesis: 1,200", size=28, color=PHOTO, weight=BOLD).move_to(row3.get_left(), aligned_edge=LEFT)
        new_row3.layout_ok = True

        # Right-half stacked bars (scale: 1200 -> 5.4 units wide; 900 -> 4.05, 300 -> 1.35)
        x_start = 0.05
        y_top_bar = 0.85
        y_bot_bar = -0.35
        bar_h = 0.78

        w_900 = 4.05
        w_300 = 1.35
        w_1200 = w_900 + w_300

        b_resp = Rectangle(width=w_900, height=bar_h, fill_color=RESP, fill_opacity=0.88,
                           stroke_color=RESP, stroke_width=2.5).move_to([x_start + w_900 / 2, y_top_bar, 0])
        t_resp = T("900", size=28, color=BG, weight=BOLD).move_to(b_resp)

        b_net = Rectangle(width=w_300, height=bar_h, fill_color=FLUX, fill_opacity=0.88,
                          stroke_color=FLUX, stroke_width=2.5).move_to([x_start + w_900 + w_300 / 2, y_top_bar, 0])
        t_net = T("300", size=26, color=BG, weight=BOLD).move_to(b_net)
        net_cap = T("net uptake", size=22, color=FLUX, weight=BOLD).next_to(b_net, UP, buff=0.12)

        b_photo = Rectangle(width=w_1200, height=bar_h, fill_color=PHOTO, fill_opacity=0.88,
                            stroke_color=PHOTO, stroke_width=2.5).move_to([x_start + w_1200 / 2, y_bot_bar, 0])
        t_photo = T("1,200", size=30, color=BG, weight=BOLD).move_to(b_photo)

        eq_900 = M("900", size=36, color=RESP)
        eq_p = M(" + ", size=36, color=TEXT)
        eq_300 = M("300", size=36, color=FLUX)
        eq_eq = M(" = ", size=36, color=TEXT)
        eq_1200 = M("1,200", size=36, color=PHOTO)
        eq = VGroup(eq_900, eq_p, eq_300, eq_eq, eq_1200).arrange(RIGHT, buff=0.06).move_to([x_start + w_1200 / 2, -1.55, 0])

        dash_1200 = DashedVMobject(
            Rectangle(width=w_1200 + 0.14, height=bar_h + 0.14, stroke_color=PHOTO, stroke_width=3.2).move_to(b_photo),
            num_dashes=32,
        )
        est_tag = T("estimate", size=24, color=PHOTO, weight=BOLD).next_to(b_photo, RIGHT, buff=0.16)
        if est_tag.get_right()[0] > 6.3:
            est_tag.next_to(b_photo, DOWN, buff=0.14).align_to(b_photo, RIGHT)

        for m in (b_resp, t_resp, b_net, t_net, net_cap, b_photo, t_photo, eq, dash_1200, est_tag):
            m.layout_ok = True

        self.at("1200")
        self.play(
            FadeOut(veil), FadeOut(P), FadeOut(zero_ln), FadeOut(rel_c), FadeOut(upt_c),
            FadeOut(curve), FadeOut(model_line), FadeOut(model_tag),
            swap(row3, new_row3, run_time=0.55),
            run_time=0.65,
        )
        self.play(
            GrowFromEdge(b_resp, LEFT), FadeIn(t_resp),
            GrowFromEdge(b_net, LEFT), FadeIn(t_net), FadeIn(net_cap),
            run_time=1.35,
            rate_func=smooth,
        )
        self.play(GrowFromEdge(b_photo, LEFT), FadeIn(t_photo), run_time=1.25, rate_func=smooth)

        self.at("900 plus 300")
        self.play(Write(eq), run_time=1.5, rate_func=linear)

        self.at("measured only the net")
        self.play(row1[1].animate.set_color(GOLD).scale(1.18), run_time=0.35, rate_func=there_and_back)

        self.at("is an estimate")
        self.play(
            b_photo.animate.set_stroke(opacity=0.0),
            Create(dash_1200),
            FadeIn(est_tag),
            run_time=0.75,
        )
        self.finish()


# ------------------------------------------------------------------ S12: GRADUATE WINDY
class S12GradWindy(SpokenScene):
    def construct(self):
        plate = load_plate("plate_calm_night", opacity=1.0)
        badge = level_badge(2)   # starts on College to hop to Graduate
        self.add(plate, badge)

        panel_bg, P, zero_ln, rel_lbl, ts_w, ys_w, ts_c, ys_c, ys_fill = build_night_panel()
        windy_dots = dotted_curve_group(P, ts_w, ys_w, color=FLUX, radius=0.055, line_width=2.6)
        model_stub = DashedLine(P.pt(5.8, 0.88), P.pt(11.4, 0.88), color=RESP, stroke_width=3.2, dash_length=0.14)
        model_tag = T("model", size=22, color=RESP, weight=BOLD).move_to(P.pt(8.6, 1.16))
        check_lbl = T("check: wind?", size=24, color=TEXT, weight=BOLD).move_to([-4.35, 1.08, 0])
        trusted_tag = T("windy: trusted", size=22, color=FLUX, weight=BOLD).move_to(P.pt(5.2, 0.36))

        for m in (model_stub, model_tag, check_lbl, trusted_tag):
            m.layout_ok = True

        self.add(panel_bg, P, zero_ln, rel_lbl, windy_dots)

        # Hop immediately on "what could fool"
        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.58)

        self.at("that model leans")
        self.play(Create(model_stub), FadeIn(model_tag), run_time=0.75)

        self.at("need wind")
        self.play(FadeIn(check_lbl, shift=DOWN * 0.1), run_time=0.6)

        # Windy night eddies swirling over canopy lifting CO2 dots past tower top
        phase = ValueTracker(0.0)
        e_left = make_eddy_loop([0.65, 0.88, 0], rx=1.15, ry=0.78, clockwise=False)
        e_right = make_eddy_loop([2.55, 1.25, 0], rx=1.05, ry=0.82, clockwise=True)
        r_arrows = small_resp_arrows([0.2, 1.4, 2.6, 3.6, 4.9], y_base=-0.35, length=0.62, color=RESP)

        rng = np.random.default_rng(88)
        dot_xs = rng.uniform(0.0, 3.85, 12)
        dot_offs = rng.uniform(0.0, 1.0, 12)
        rising_dots = always_redraw(lambda: VGroup(*[
            Dot([dx + 0.18 * np.sin(phase.get_value() * 1.4 + off * TAU),
                 0.0 + ((phase.get_value() * 0.72 + off * 3.1) % 3.1), 0],
                radius=0.06, color=CO2, fill_opacity=0.92)
            for dx, off in zip(dot_xs, dot_offs)
        ]))
        rising_dots.layout_ok = True

        self.at("windy night")
        self.play(
            FadeIn(e_left), FadeIn(e_right),
            *[GrowArrow(a) for a in r_arrows],
            FadeIn(rising_dots),
            phase.animate.set_value(1.8),
            run_time=1.35,
            rate_func=linear,
        )

        self.at("holds steady")
        self.play(
            FadeIn(trusted_tag),
            phase.animate.set_value(3.8),
            run_time=max(0.8, self.narration_s - self.elapsed()),
            rate_func=linear,
        )
        self.finish()


# ------------------------------------------------------------------ S13: GRADUATE CALM
class S13GradCalm(SpokenScene):
    def construct(self):
        plate = load_plate("plate_calm_night", opacity=1.0)
        badge = level_badge(3)
        self.add(plate, badge)

        panel_bg, P, zero_ln, rel_lbl, ts_w, ys_w, ts_c, ys_c, ys_fill = build_night_panel()
        windy_dots = dotted_curve_group(P, ts_w, ys_w, color=FLUX, radius=0.055, line_width=2.6)
        calm_dots = dotted_curve_group(P, ts_c, ys_c, color=FAIL, radius=0.055, line_width=2.6)
        fill_dots = dotted_curve_group(P, ts_c, ys_fill, color=RESP, radius=0.055, line_width=2.2, hollow=True)

        self.add(panel_bg, P, zero_ln, rel_lbl, windy_dots)

        # Start with eddies fading out as calm night settles
        e_left = make_eddy_loop([0.65, 0.88, 0], rx=1.15, ry=0.78, clockwise=False)
        e_right = make_eddy_loop([2.55, 1.25, 0], rx=1.05, ry=0.82, clockwise=True)
        r_arrows = small_resp_arrows([0.2, 1.4, 2.6, 3.6, 4.9], y_base=-0.35, length=0.62, color=RESP)
        self.add(e_left, e_right, r_arrows)

        # Pooled red layer BELOW tower top (sensor boom ~ y = 2.05)
        pool_rect = RoundedRectangle(corner_radius=0.14, width=6.1, height=1.15,
                                     stroke_width=0, fill_color=FAIL, fill_opacity=0.14).move_to([2.45, 0.72, 0])
        pool_dash = DashedVMobject(
            RoundedRectangle(corner_radius=0.14, width=6.1, height=1.15, stroke_color=FAIL, stroke_width=3.2).move_to([2.45, 0.72, 0]),
            num_dashes=42,
        )
        pool_lbl = T("pooled below sensors", size=24, color=FAIL, weight=BOLD).move_to([-2.35, 2.25, 0], aligned_edge=LEFT)
        pool_lead = Line(pool_lbl.get_bottom() + DOWN * 0.06, [0.15, 1.32, 0], color=FAIL, stroke_width=2.5)
        for m in (pool_rect, pool_dash, pool_lbl, pool_lead):
            m.layout_ok = True

        # CO2 dots stalling inside the pooled layer
        pool_t = ValueTracker(0.0)
        rng = np.random.default_rng(123)
        pxs = rng.uniform(-0.35, 5.2, 18)
        pys = rng.uniform(0.26, 1.12, 18)
        stalled_dots = always_redraw(lambda: VGroup(*[
            Dot([px + 0.08 * np.sin(pool_t.get_value() * 1.1 + i), py + 0.04 * np.cos(pool_t.get_value() * 0.9 + i), 0],
                radius=0.062, color=CO2, fill_opacity=min(1.0, pool_t.get_value() * 1.2))
            for i, (px, py) in enumerate(zip(pxs, pys))
        ]))
        stalled_dots.layout_ok = True

        calm_tag = T("uncorrected turbulent flux\n(calm: too low)", size=22, color=FAIL, weight=BOLD,
                     line_spacing=0.95).move_to([-4.35, -2.92, 0])
        calm_tag.layout_ok = True

        gap_br = BraceBetweenPoints(P.pt(6.4, 0.35), P.pt(11.5, 0.35), direction=DOWN, color=TEXT)
        gap_lbl = T("dropped", size=22, color=TEXT, weight=BOLD).move_to([gap_br.get_center()[0], -1.68, 0])
        fill_lbl = T("filled (model)", size=22, color=RESP, weight=BOLD).move_to([gap_br.get_center()[0], -1.68, 0])
        for m in (gap_br, gap_lbl, fill_lbl):
            m.layout_ok = True

        self.at("calm night")
        self.play(FadeOut(e_left), FadeOut(e_right), run_time=0.75)

        self.at("pools below")
        self.play(
            FadeIn(pool_rect), Create(pool_dash),
            FadeIn(pool_lbl), Create(pool_lead),
            FadeIn(stalled_dots),
            pool_t.animate.set_value(1.6),
            run_time=1.35,
            rate_func=linear,
        )

        advance_until(self, "sags toward zero", pool_t, rate=1.0)
        self.play(
            FadeIn(calm_dots), FadeIn(calm_tag),
            pool_t.animate.set_value(pool_t.get_value() + 1.1),
            run_time=1.1,
            rate_func=linear,
        )

        advance_until(self, "still respires", pool_t, rate=1.0)
        self.play(
            *[a.animate.set_stroke(width=7.5) for a in r_arrows],
            run_time=0.35,
            rate_func=there_and_back,
        )

        advance_until(self, "drop calm hours", pool_t, rate=1.0)
        # Remove 'calm: too low' cleanly BEFORE revealing 'dropped' so the two labels never collide.
        self.play(
            FadeOut(calm_dots), FadeOut(calm_tag),
            pool_t.animate.set_value(pool_t.get_value() + 0.35),
            run_time=0.35,
            rate_func=linear,
        )
        self.play(
            FadeIn(gap_br), FadeIn(gap_lbl),
            pool_t.animate.set_value(pool_t.get_value() + 0.55),
            run_time=0.55,
            rate_func=linear,
        )

        advance_until(self, "filling them", pool_t, rate=1.0)
        self.play(
            FadeIn(fill_dots),
            swap(gap_lbl, fill_lbl, run_time=0.6),
            pool_t.animate.set_value(pool_t.get_value() + 1.15),
            run_time=1.15,
            rate_func=linear,
        )
        rem = max(0.2, self.narration_s - self.elapsed())
        self.play(pool_t.animate.set_value(pool_t.get_value() + rem), run_time=rem, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ S14: GRADUATE ENABLED
class S14GradEnabled(SpokenScene):
    def construct(self):
        plate = load_plate("plate_forest_tower", opacity=1.0)
        badge = level_badge(3)
        self.add(plate, badge)

        t_anim = ValueTracker(0.0)

        # 1. Flux networks: map rectangle with linked tower pins
        mx, my = -4.6, 0.45
        m_box = RoundedRectangle(corner_radius=0.08, width=1.22, height=0.82,
                                 stroke_color=TEXT, stroke_width=2.6, fill_color=BG, fill_opacity=0.65).move_to([mx, my, 0])
        pins = [np.array([mx - 0.36, my + 0.16, 0]), np.array([mx + 0.05, my + 0.20, 0]),
                np.array([mx + 0.38, my - 0.12, 0]), np.array([mx - 0.14, my - 0.20, 0])]
        links = VGroup(*[Line(pins[i], pins[j], color=TEXT, stroke_width=2.0, stroke_opacity=0.75)
                         for i, j in [(0, 1), (1, 2), (0, 3), (3, 2)]])
        pin_dots = VGroup(*[Dot(p, radius=0.068, color=GOLD) for p in pins])
        lbl_net = T("flux networks", size=24, color=TEXT, weight=BOLD).move_to([mx, my - 0.72, 0])
        g_net = VGroup(m_box, links, pin_dots, lbl_net)

        # 2. Satellite maps: small satellite over neutral gray/tan land grid
        sx, sy = -2.05, 0.45
        grid = VGroup()
        for r in range(3):
            for c in range(4):
                col = "#7E796D" if (r + c) % 2 == 0 else "#9A9386"
                cell = Rectangle(width=0.28, height=0.20, fill_color=col, fill_opacity=0.82,
                                 stroke_color=BG, stroke_width=1.0).move_to([sx - 0.42 + c * 0.28, sy - 0.30 + r * 0.20, 0])
                grid.add(cell)
        sat_body = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.04, width=0.28, height=0.16, fill_color=TEXT, stroke_color=TEXT, stroke_width=1.5
        ).move_to([sx + 0.26 * np.sin(t_anim.get_value() * 1.4), sy + 0.38, 0]))
        sat_wings = always_redraw(lambda: VGroup(
            Rectangle(width=0.22, height=0.10, fill_color=GREY, stroke_color=TEXT, stroke_width=1.2).next_to(sat_body, LEFT, buff=0.04),
            Rectangle(width=0.22, height=0.10, fill_color=GREY, stroke_color=TEXT, stroke_width=1.2).next_to(sat_body, RIGHT, buff=0.04),
        ))
        lbl_sat = T("satellite maps", size=24, color=TEXT, weight=BOLD).move_to([sx, sy - 0.72, 0])
        g_sat = VGroup(grid, sat_body, sat_wings, lbl_sat)

        # 3. Climate models: small gridded globe
        gx, gy = 0.55, 0.45
        globe = Circle(radius=0.44, stroke_color=TEXT, stroke_width=2.6, fill_color=BG, fill_opacity=0.65).move_to([gx, gy, 0])
        lats = VGroup(*[Line([gx - 0.40, gy + dy, 0], [gx + 0.40, gy + dy, 0], color=GREY, stroke_width=1.8)
                        for dy in (-0.18, 0.0, 0.18)])
        lons = VGroup(
            Arc(radius=0.44, start_angle=-PI / 2, angle=PI, arc_center=[gx, gy, 0], color=GREY, stroke_width=1.8).stretch_to_fit_width(0.38).move_to([gx, gy, 0]),
            Line([gx, gy - 0.44, 0], [gx, gy + 0.44, 0], color=GREY, stroke_width=1.8),
        )
        lbl_cli = T("climate models", size=24, color=TEXT, weight=BOLD).move_to([gx, gy - 0.72, 0])
        g_cli = VGroup(globe, lats, lons, lbl_cli)

        for grp in (g_net, g_sat, g_cli):
            for m in grp.family_members_with_points():
                m.layout_ok = True

        self.at("flux networks")
        self.play(FadeIn(g_net, scale=0.88), t_anim.animate.set_value(0.8), run_time=0.8, rate_func=linear)

        self.at("satellite carbon maps")
        self.play(FadeIn(g_sat, scale=0.88), t_anim.animate.set_value(2.2), run_time=1.0, rate_func=linear)

        self.at("climate model tests")
        self.play(FadeIn(g_cli, scale=0.88), t_anim.animate.set_value(3.6), run_time=1.0, rate_func=linear)

        rem = max(0.25, self.narration_s - self.elapsed() - 0.4)
        self.play(t_anim.animate.set_value(3.6 + rem), run_time=rem, rate_func=linear)
        self.play(FadeOut(g_net), FadeOut(g_sat), FadeOut(g_cli), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S15: CLOSE
class S15Close(SpokenScene):
    def construct(self):
        plate = load_plate("plate_forest_tower", opacity=0.82)
        self.add(plate)

        # Cycling parcels in open sky RIGHT of the tower (completely clear of the steel lattice struts).
        # Left side ALWAYS shows the dense parcel descending; right side ALWAYS shows the sparse parcel ascending.
        cx, cy, rx, ry = 4.92, 0.80, 0.86, 0.72
        eddy = make_eddy_loop([cx, cy, 0], rx=rx, ry=ry, clockwise=False)
        phase = ValueTracker(0.0)
        dense_offs = seeded_offsets(12, 0.42, 0.24, seed=101)
        sparse_offs = seeded_offsets(4, 0.42, 0.24, seed=202)

        def _mk_parcel(side):
            s = (phase.get_value() * 0.22 + (0.25 if side == "down" else 0.75)) % 1.0
            fade = float(np.clip(np.sin(PI * s) * 1.9, 0.0, 1.0))
            if side == "down":
                x = cx - rx * np.cos(PI * (s - 0.5) * 0.52)
                y = cy + ry * 0.92 * (1.0 - 2.0 * s)
                offs = dense_offs
            else:
                x = cx + rx * np.cos(PI * (s - 0.5) * 0.52)
                y = cy - ry * 0.92 * (1.0 - 2.0 * s)
                offs = sparse_offs
            p = air_parcel(0.45, 0.29, fill_opacity=0.24 * fade, stroke_width=3.0)
            p.set_stroke(opacity=fade)
            d = co2_cluster(offs, radius=0.044, opacity=fade)
            return VGroup(p, d).move_to([x, y, 0.0])

        p_dn = always_redraw(lambda: _mk_parcel("down"))
        p_up = always_redraw(lambda: _mk_parcel("up"))
        self.add(eddy, p_dn, p_up)

        # Full HopLadder at frame left, here=3 (Graduate)
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad_bg = RoundedRectangle(corner_radius=0.18, width=7.25, height=6.95,
                                  fill_color=BG, fill_opacity=0.72, stroke_width=0).move_to([-2.95, 0.05, 0])
        lad_bg.layout_ok = True
        lad = HopLadder(rungs, here=3, x=-5.85, y_bottom=-2.80, spacing=1.52,
                        text_w=5.15, hex_h=0.78, level_size=22, title_size=25)
        self.add(lad_bg, lad)

        r0 = lad.fill(0, "Gusts are elevators for gas")
        r1 = lad.fill(1, "Multiply wind and gas differences")
        r2 = lad.fill(2, "NEE = respiration − photosynthesis")
        r3 = lad.fill(3, "Calm nights hide respiration")

        self.at("eddy")
        self.play(FadeIn(r0, shift=RIGHT * 0.15), phase.animate.set_value(0.9), run_time=0.65, rate_func=linear)

        self.at("covariance")
        self.play(FadeIn(r1, shift=RIGHT * 0.15), phase.animate.set_value(2.1), run_time=0.7, rate_func=linear)

        self.at("forest's")
        self.play(FadeIn(r2, shift=RIGHT * 0.15), phase.animate.set_value(3.3), run_time=0.7, rate_func=linear)

        self.at("exchange")
        self.play(FadeIn(r3, shift=RIGHT * 0.15), phase.animate.set_value(4.5), run_time=0.7, rate_func=linear)

        rem = max(0.2, self.narration_s - self.elapsed())
        self.play(phase.animate.set_value(4.5 + rem * 1.1), run_time=rem, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ S16: END CARD
class S16End(EndCard):
    LINE = "Eddy covariance measures a forest's net carbon exchange\nby pairing each gust with its gas."
