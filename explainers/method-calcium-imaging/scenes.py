"""Calcium Imaging, Reading the Glow (method-calcium-imaging-ladder)

COLOUR MAP (one colour per concept for the whole film):
- ORANGE_CA  (#F48C36) : Calcium (ions/dots, calcium gauge, internal calcium store dots)
- GREEN_FL   (#4ADE80) : Fluorescence / glowing sensor / ΔF/F₀ trace
- BLUE_LIGHT (#38BDF8) : Microscope illumination (constant width and intensity)
- YELLOW_EL  (#F5D547) : Electrical activity (pulses, spikes, Spikes track)
- WHITE_UI   (#E8EAF0) : Measurement outlines, text labels, check marks, brackets
- GRAY_NEUT  (#8B93A1) : Neutral material (dish, resting cell outlines, water, dimmer, pipette, stimulus bar, wiring)
- GOLD       (#D4A843) : Level badge current rung, level name, and Hex mascot ONLY

ONE PICTURE OF THE WORLD:
A clear circular culture dish of pale gray nerve cells seen from above, illuminated from above by a
fixed bright-blue microscope objective cone. Through the four ladder levels we zoom into one cell (A),
into its membrane and GCaMP sensor, back out to measure A and B's brightness frame by frame as a live
plot and ΔF/F₀ curve, add a gray recording pipette to test glow against spikes, and return to the
dish beside the expanded HopLadder.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
- s00_g7_hook       : Culture dish slowly zooms in; YELLOW electrical pulses travel along cell processes (parametric Bezier paths), then clear for '?' on the question.
- s02_g7_dimmer     : Existing ORANGE dots move across cell A's boundary via tracker t; cell A's GREEN fill tracks dots inside; neutral GRAY dimmer dial rotates with lamp luminance; ORANGE gauge rises Resting -> ~10× resting (illustrative); second cell B lights up from calcium entry with NO yellow pulse.
- s03_hs_setup      : Badge hops Grade 7 -> High school. Dish zooms into cell A with GCaMP badges; gene strip enters and new GREEN badges spawn (fixed seed); membrane zoom shows YELLOW spike sweeping across, gates opening, ORANGE dots flowing Outside -> Inside through open gates (linear interpolation).
- s04_hs_sensor     : Large abstract sensor cup: GRAY water dots drift in and dim center; ORANGE dots attach to outer edge; shell closes over center pushing water dots out (parametric interpolation); under constant BLUE arrow, central disk brightens GREEN with fluorescence rays.
- s05_hs_careers    : Three object cards pop in one per spoken job: Neuroscientist (animated nerve cell field), Pharmacologist (multiwell plate with varying GREEN wells computed with sines), Cardiac physiologist (recurring GREEN calcium wave traveling across heart cell strip).
- s06_col_trace     : Badge hops High school -> College. Cells A and B outlined in WHITE; live GREEN traces drawn frame-by-frame against time; fade B, zoom to A at left + larger plot at right with flat baseline at 10 camera units synchronized to time dot and cell brightness.
- s07_col_predict   : Live GREEN trace rises smoothly from 10 to 15 (sigmoid/smoothstep); cell A brightens in lockstep with dot; brief faded B baseline at 6; WHITE bracket marks difference; formula (Peak - baseline)/baseline -> (15 - 10)/10 = ?% and question card.
- s09_col_reveal    : Math panel solves 15 - 10 = 5, 5 / 10 = 50%, ΔF/F₀; clears panel; relabels y-axis to ΔF/F₀ (%) and normalizes curve by 100*(F-10)/10; single cursor continues down to 0% and negative (-25%) as cell A dims; Sensor 1 vs Sensor 2 show identical +50% tags beside unequal ORANGE calcium gauges.
- s10_grad_record   : Badge hops College -> Graduate. GRAY pipette slides onto cell A membrane; plot splits into aligned YELLOW Spikes and GREEN ΔF/F₀ (%) tracks; single cursor runs single spike, close double spike, and quiet period using alpha-function response; WHITE check marks appear under detected rises.
- s11_grad_overlap  : Zoomed two-track view with ORANGE calcium gauge: two close YELLOW spikes sum two alpha functions (tau = 1.5 s, dt = 1.0 s) into ONE unimodal rounded GREEN peak; YELLOW track fades briefly leaving one ambiguous swell, then returns.
- s12_grad_failure  : Trial 1: isolated YELLOW spike with flat 0% GREEN trace (tiny fixed-seed noise) tagged 'Missed spike'. Trial 2: flat YELLOW track; internal 'Calcium store' gate opens, ORANGE dots flow out raising GREEN cell & trace, then pump back. Summary 'Conditions tested' frame with two thumbnails.
- s13_grad_unlocked : Two side-by-side cards: Direction sensing (GRAY bar + external 'Stimulus motion' arrow move past one branch that lights up GREEN locally) and Activity and wiring (GREEN response map aligns onto GRAY traced network).
- s14_close         : Dish stays large at right with two cells responding asynchronously via computed pulses; corner badge expands into full HopLadder at left (here=3) and fills each rung on its cue.
"""

from bp_parts import *
from bp_ladder import HopLadder

# ── Colour map ────────────────────────────────────────────────────────────────
ORANGE_CA = "#F48C36"
GREEN_FL = "#4ADE80"
BLUE_LIGHT = "#38BDF8"
YELLOW_EL = YELLOW
WHITE_UI = TEXT
GRAY_NEUT = GREY

LEVELS = ["Grade 7", "High school", "College", "Graduate"]


# ── Computed response helpers ─────────────────────────────────────────────────
def _smoothstep(u):
    u = np.clip(u, 0.0, 1.0)
    return u * u * (3.0 - 2.0 * u)


def alpha_resp(t, t0, tau=1.5):
    dt = t - t0
    if dt <= 0.0:
        return 0.0
    return (dt / tau) * np.exp(1.0 - dt / tau)


def trace_s07_raw(t):
    """Cell A raw camera units over t in [0, 10]: baseline 10 -> peak 15 at t=5."""
    if t <= 2.0:
        return 10.0
    if t <= 5.0:
        return 10.0 + 5.0 * _smoothstep((t - 2.0) / 3.0)
    return 15.0


def trace_s09_dff(t):
    """Normalized ΔF/F₀ (%) over t in [0, 12]: 0% -> +50% at t=5 -> 0% at t=8 -> -25% at t=11."""
    if t <= 5.0:
        return 100.0 * (trace_s07_raw(t) - 10.0) / 10.0
    if t <= 8.0:
        return 50.0 * (1.0 - _smoothstep((t - 5.0) / 3.0))
    if t <= 11.0:
        return -25.0 * _smoothstep((t - 8.0) / 3.0)
    return -25.0


def trace_s10_dff(t):
    """Aligned ΔF/F₀ (%) for single spike (t=1.2), close pair (t=4.4, 5.2), quiet (t=8.5..12)."""
    return (
        38.0 * alpha_resp(t, 1.2, tau=0.65)
        + 30.0 * alpha_resp(t, 4.4, tau=0.75)
        + 30.0 * alpha_resp(t, 5.2, tau=0.75)
    )


def qalpha_resp(t, t0, tau=1.5):
    dt = t - t0
    if dt <= 0.0:
        return 0.0
    u = dt / tau
    return (u * u) * np.exp(2.0 * (1.0 - u))


def trace_s11_dff(t):
    """Two closely spaced spikes at t=1.2 and t=2.2 with C1-smooth onset -> ONE rounded peak, no kink."""
    return 29.0 * (qalpha_resp(t, 1.2, tau=1.5) + qalpha_resp(t, 2.2, tau=1.5))


def _cell_opacity(val, vmin=10.0, vmax=15.0, omin=0.14, omax=0.92):
    u = float(np.clip((val - vmin) / max(vmax - vmin, 1e-6), 0.0, 1.0))
    return omin + (omax - omin) * u


def _dff_opacity(dff):
    """Map ΔF/F₀ (%) cleanly: +50% -> 0.90 (peak), 0% -> 0.16 (s06 baseline), -25% -> 0.04 (visibly dimmer)."""
    if dff >= 0.0:
        return 0.16 + 0.74 * float(np.clip(dff / 50.0, 0.0, 1.0))
    return 0.16 - 0.12 * float(np.clip(-dff / 25.0, 0.0, 1.0))


def _dff_fill_color(dff):
    """Slightly darken fill tint below 0% ΔF/F₀ so dimmer-than-baseline reads unmistakably."""
    if dff < 0.0:
        u = float(np.clip(-dff / 25.0, 0.0, 1.0))
        return interpolate_color(ManimColor(GREEN_FL), ManimColor("#173d28"), u)
    return ManimColor(GREEN_FL)


# ── Mini level badge (always inside x: -6.3..-3.6, y: 1.7..3.5) ──────────────
def level_badge(idx, scale_factor=1.0):
    """Mini hop ladder + GOLD level name in top-left safe zone."""
    x = -6.02
    half = 0.16
    y_bot = 1.92
    sp = 0.38
    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.10, 0], [x + s * half, y_bot + 3 * sp + 0.34, 0],
             color=WHITE_UI, stroke_width=2.8)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * sp, 0], [x + half, y_bot + i * sp, 0],
             color=WHITE_UI, stroke_width=3.5)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True
    gold_rung = Line([x - half * 0.85, y_bot + idx * sp, 0],
                     [x + half * 0.85, y_bot + idx * sp, 0],
                     color=GOLD, stroke_width=4.0)
    gold_rung.layout_ok = True
    hx = hex_mascot(0.38)
    hx.move_to([x, y_bot + idx * sp + hx.height / 2 + 0.02, 0])
    hx.layout_ok = True
    # Size 32 fits inside x <= -3.6 for all four level names (tightest is "High school")
    lbl = T(LEVELS[idx], size=28, color=GOLD, weight=BOLD)
    if lbl.width > 1.95:
        lbl.scale(1.95 / lbl.width)
    lbl.move_to([x + half + 0.18 + lbl.width / 2, y_bot + 1.5 * sp, 0])
    g = VGroup(rails, rungs, gold_rung, hx, lbl)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_rung
    g.hex = hx
    g.label = lbl
    g.y_bot = y_bot
    g.sp = sp
    g.lx = x
    g.idx = idx
    if scale_factor != 1.0:
        g.scale(scale_factor)
    return g


def hop_badge(scene, badge, new_idx, cue_time=0.0):
    """Hop Hex up one rung, move gold bar, swap level name cleanly (no overlap), single pulse."""
    old_lbl = badge.label
    new_lbl = T(LEVELS[new_idx], size=28, color=GOLD, weight=BOLD)
    if new_lbl.width > 1.95:
        new_lbl.scale(1.95 / new_lbl.width)
    new_lbl.move_to([badge.lx + 0.16 + 0.18 + new_lbl.width / 2,
                     badge.y_bot + 1.5 * badge.sp, 0])
    target_gold_y = badge.y_bot + new_idx * badge.sp
    target_hex_pos = np.array([badge.lx, target_gold_y + badge.hex.height / 2 + 0.02, 0])
    badge.remove(old_lbl)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex_pos),
        badge.gold.animate.move_to([badge.lx, target_gold_y, 0]),
        FadeOut(old_lbl, run_time=0.22),
        run_time=0.55,
        rate_func=smooth,
    )
    scene.play(FadeIn(new_lbl, run_time=0.25))
    badge.add(new_lbl)
    badge.label = new_lbl
    badge.idx = new_idx
    scene.play(
        badge.animate.scale(1.15),
        rate_func=there_and_back,
        run_time=0.22,
    )


# ── Shared world builders: culture dish, cells, objective, illumination ──────
def make_neuron(center, r=0.46, seed=1, color=GRAY_NEUT, fill_color=GREEN_FL, fill_opacity=0.0,
                stroke_width=3.0, n_proc=4, proc_len=0.72):
    """Simple schematic nerve cell soma + thin radiating processes (never a molecular structure)."""
    rng = np.random.default_rng(seed)
    c = np.array([center[0], center[1], 0.0])
    soma = Circle(radius=r, stroke_color=color, stroke_width=stroke_width,
                  fill_color=fill_color, fill_opacity=fill_opacity).move_to(c)
    procs = VGroup()
    base_angles = np.linspace(0, TAU, n_proc, endpoint=False) + rng.uniform(-0.22, 0.22, n_proc)
    for ang in base_angles:
        p0 = c + np.array([np.cos(ang), np.sin(ang), 0.0]) * r
        mid_ang = ang + rng.uniform(-0.25, 0.25)
        p1 = c + np.array([np.cos(mid_ang), np.sin(mid_ang), 0.0]) * (r + proc_len * 0.55)
        end_ang = ang + rng.uniform(-0.35, 0.35)
        p2 = c + np.array([np.cos(end_ang), np.sin(end_ang), 0.0]) * (r + proc_len)
        b = CubicBezier(p0, p0 + 0.3 * (p1 - p0), p1, p2, stroke_color=color, stroke_width=2.6)
        procs.add(b)
    g = VGroup(procs, soma)
    g.soma = soma
    g.procs = procs
    g.center_pt = c
    g.r = r
    return g


def make_dish(center=(0.3, -0.35, 0), radius=2.75, with_light=False, with_objective=False,
              green_opacity=0.14):
    """Top/angled schematic culture dish with 5 distinct nerve cells (A and B labeled only when needed)."""
    c = np.array(center, dtype=float)
    rim = Circle(radius=radius, stroke_color=GRAY_NEUT, stroke_width=4.0,
                 fill_color="#161b26", fill_opacity=0.92).move_to(c)
    rim_inner = Circle(radius=radius - 0.14, stroke_color=GRAY_NEUT, stroke_width=1.4,
                       stroke_opacity=0.45, fill_opacity=0).move_to(c)
    offsets = [
        (-0.95, 0.55, 0.44, 11),   # 0: cell A
        (0.95, 0.35, 0.44, 22),    # 1: cell B
        (-0.15, -0.95, 0.40, 33),  # 2: cell C
        (0.15, 1.15, 0.36, 44),    # 3: cell D
        (-1.25, -0.80, 0.35, 55),  # 4: cell E
    ]
    cells = VGroup()
    for dx, dy, r, sd in offsets:
        n = make_neuron(c + np.array([dx, dy, 0.0]), r=r, seed=sd,
                        color=GRAY_NEUT, fill_color=GREEN_FL,
                        fill_opacity=green_opacity, stroke_width=3.0,
                        n_proc=3, proc_len=0.58)
        cells.add(n)

    parts = VGroup(rim, rim_inner)
    light_cone = None
    objective = None
    if with_light:
        # Uniform bright BLUE illumination circle covering ENTIRE cell field
        light_disk = Circle(radius=radius - 0.18, stroke_color=BLUE_LIGHT, stroke_width=2.5,
                            stroke_opacity=0.55, fill_color=BLUE_LIGHT, fill_opacity=0.14).move_to(c)
        light_disk.layout_ok = True
        light_cone = light_disk
        parts.add(light_disk)
    parts.add(cells)

    if with_objective:
        obj_y = c[1] + radius + 0.58
        obj_body = RoundedRectangle(corner_radius=0.08, width=1.15, height=0.46,
                                    stroke_color=GRAY_NEUT, stroke_width=2.6,
                                    fill_color="#2a3140", fill_opacity=1.0).move_to([c[0], obj_y, 0])
        obj_lens = Polygon(
            [c[0] - 0.42, obj_y - 0.23, 0],
            [c[0] + 0.42, obj_y - 0.23, 0],
            [c[0] + 0.28, obj_y - 0.44, 0],
            [c[0] - 0.28, obj_y - 0.44, 0],
            stroke_color=BLUE_LIGHT, stroke_width=2.2, fill_color=BLUE_LIGHT, fill_opacity=0.32,
        )
        beam_l = Line([c[0] - 0.28, obj_y - 0.44, 0], [c[0] - radius * 0.72, c[1] + radius * 0.65, 0],
                      color=BLUE_LIGHT, stroke_width=2.0, stroke_opacity=0.55)
        beam_r = Line([c[0] + 0.28, obj_y - 0.44, 0], [c[0] + radius * 0.72, c[1] + radius * 0.65, 0],
                      color=BLUE_LIGHT, stroke_width=2.0, stroke_opacity=0.55)
        for bm in (beam_l, beam_r):
            bm.layout_ok = True
        objective = VGroup(beam_l, beam_r, obj_lens, obj_body)
        parts.add(objective)

    parts.rim = rim
    parts.cells = cells
    parts.light_disk = light_cone
    parts.objective = objective
    parts.dish_center = c
    parts.dish_radius = radius
    return parts


def make_single_cell_stage(center=(-4.05, -0.35, 0), radius=1.22, glow_tracker=None,
                           show_objective=True, with_outline=True):
    """Cell A zoomed at frame left under fixed BLUE objective with optional WHITE outline."""
    c = np.array(center, dtype=float)
    light_halo = Circle(radius=radius + 0.45, stroke_color=BLUE_LIGHT, stroke_width=2.0,
                        stroke_opacity=0.45, fill_color=BLUE_LIGHT, fill_opacity=0.11).move_to(c)
    light_halo.layout_ok = True

    procs = VGroup()
    for ang in (0.65, 2.35, 3.85, 5.25):
        p0 = c + np.array([np.cos(ang), np.sin(ang), 0.0]) * radius
        p1 = c + np.array([np.cos(ang + 0.12), np.sin(ang + 0.12), 0.0]) * (radius + 0.48)
        procs.add(Line(p0, p1, color=GRAY_NEUT, stroke_width=3.2))

    soma = Circle(radius=radius, stroke_color=GRAY_NEUT, stroke_width=3.5,
                  fill_color=GREEN_FL, fill_opacity=0.18).move_to(c)
    if glow_tracker is not None:
        soma.add_updater(lambda m: m.set_fill(
            GREEN_FL, opacity=_cell_opacity(glow_tracker.get_value(), 10.0, 15.0, 0.16, 0.90)
        ))

    g = VGroup(light_halo, procs, soma)
    outline = None
    if with_outline:
        outline = DashedVMobject(
            Circle(radius=radius + 0.12, stroke_color=WHITE_UI, stroke_width=3.0).move_to(c),
            num_dashes=28,
        )
        outline.layout_ok = True
        g.add(outline)

    objective = None
    if show_objective:
        obj_y = c[1] + radius + 0.88
        obj_body = RoundedRectangle(corner_radius=0.07, width=0.92, height=0.34,
                                    stroke_color=GRAY_NEUT, stroke_width=2.2,
                                    fill_color="#2a3140", fill_opacity=1.0).move_to([c[0], obj_y, 0])
        obj_lens = Polygon(
            [c[0] - 0.34, obj_y - 0.17, 0],
            [c[0] + 0.34, obj_y - 0.17, 0],
            [c[0] + 0.22, obj_y - 0.34, 0],
            [c[0] - 0.22, obj_y - 0.34, 0],
            stroke_color=BLUE_LIGHT, stroke_width=2.0, fill_color=BLUE_LIGHT, fill_opacity=0.35,
        )
        bl = Line([c[0] - 0.22, obj_y - 0.34, 0], [c[0] - radius * 0.95, c[1] + radius * 0.72, 0],
                  color=BLUE_LIGHT, stroke_width=1.8, stroke_opacity=0.55)
        br = Line([c[0] + 0.22, obj_y - 0.34, 0], [c[0] + radius * 0.95, c[1] + radius * 0.72, 0],
                  color=BLUE_LIGHT, stroke_width=1.8, stroke_opacity=0.55)
        bl.layout_ok = True
        br.layout_ok = True
        objective = VGroup(bl, br, obj_lens, obj_body)
        g.add(objective)

    g.soma = soma
    g.outline = outline
    g.objective = objective
    g.center_pt = c
    g.radius = radius
    return g


def make_ca_gauge(center, height=2.2, width=0.46, level_tracker=None, label="Calcium", label_pos="UP"):
    """Vertical ORANGE calcium gauge driven by a ValueTracker (0..1)."""
    c = np.array(center, dtype=float)
    frame = RoundedRectangle(corner_radius=0.08, width=width, height=height,
                             stroke_color=WHITE_UI, stroke_width=2.4,
                             fill_color="#181c26", fill_opacity=0.95).move_to(c)
    inner_h = height - 0.12
    inner_w = width - 0.12
    bot_y = c[1] - inner_h / 2

    def _bar():
        v = float(np.clip(level_tracker.get_value(), 0.04, 1.0)) if level_tracker else 0.5
        bh = inner_h * v
        r = Rectangle(width=inner_w, height=bh, stroke_width=0,
                      fill_color=ORANGE_CA, fill_opacity=0.92)
        r.move_to([c[0], bot_y + bh / 2, 0])
        return r

    bar = always_redraw(_bar)
    side = DOWN if label_pos == "DOWN" else (RIGHT if label_pos == "RIGHT" else UP)
    lbl = T(label, size=24, color=ORANGE_CA).next_to(frame, side, buff=0.14)
    g = VGroup(frame, bar, lbl)
    g.frame = frame
    g.bar = bar
    g.lbl = lbl
    return g


def make_pipette(cell_center, cell_radius, approach_offset=0.0):
    """GRAY recording pipette pointing at the lower-left/left side of cell A."""
    tip = np.array([
        cell_center[0] - cell_radius * 0.96 - approach_offset,
        cell_center[1] - cell_radius * 0.25 - approach_offset * 0.35,
        0.0,
    ])
    top_end = tip + np.array([-1.45, -0.78, 0.0])
    d = top_end - tip
    u = d / np.linalg.norm(d)
    perp = np.array([-u[1], u[0], 0.0])
    poly = Polygon(
        tip + perp * 0.04,
        tip - perp * 0.04,
        top_end - perp * 0.22,
        top_end + perp * 0.22,
        stroke_color=WHITE_UI,
        stroke_width=2.2,
        fill_color=GRAY_NEUT,
        fill_opacity=0.65,
    )
    return poly


# ── S00: Hook (no level badge) ────────────────────────────────────────────────
class S00G7Hook(SpokenScene):
    def construct(self):
        dish = make_dish(center=(0.0, 0.05, 0), radius=2.75, with_light=False, with_objective=False, green_opacity=0.0)
        tag = scope_tag("schematic")
        self.add(dish, tag)

        # Slow continuous zoom in through the opening sentence
        self.play(dish.animate.scale(1.06), run_time=max(0.1, self.t_of("send messages") - 0.1), rate_func=linear)

        # Yellow electrical pulses travel along nerve cell processes (explanatory overlay)
        pulses = []
        anims = []
        for idx in (0, 1, 2):
            cell = dish.cells[idx]
            for pr in cell.procs[:2]:
                dot = Dot(radius=0.08, color=YELLOW_EL)
                dot.move_to(pr.get_start())
                pulses.append(dot)
                anims.append(MoveAlongPath(dot, pr, run_time=1.3, rate_func=linear))
        pulse_grp = VGroup(*pulses)
        self.add(pulse_grp)
        self.play(*anims, dish.animate.scale(1.06))

        # Wait briefly while keeping zoom moving
        self.at("how can we")
        qmark = T("?", size=120, color=GOLD, weight=BOLD).move_to([4.55, 0.25, 0])
        self.play(
            FadeOut(pulse_grp, run_time=0.4),
            FadeIn(qmark, shift=UP * 0.2, run_time=0.6),
            dish.animate.scale(1.06),
            run_time=1.8,
            rate_func=smooth,
        )
        self.play(dish.animate.scale(1.04), run_time=max(0.4, self.narration_s - self.elapsed()), rate_func=linear)
        self.finish()


# ── S01: Standard Title Card ──────────────────────────────────────────────────
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Calcium Imaging, Reading the Glow"


# ── S02: Grade 7 — Dimmer switch analogy ──────────────────────────────────────
class S02G7Dimmer(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        # Start UNLIT: dark dish, cells gray-teal, light disk and beams hidden
        dish = make_dish(center=(0.1, -0.35, 0), radius=2.55, with_light=True, with_objective=True, green_opacity=0.0)
        dish.light_disk.set_fill(BLUE_LIGHT, opacity=0.0).set_stroke(BLUE_LIGHT, opacity=0.0)
        beam_l, beam_r = dish.objective[0], dish.objective[1]
        beam_l.set_stroke(BLUE_LIGHT, opacity=0.0)
        beam_r.set_stroke(BLUE_LIGHT, opacity=0.0)
        dish.objective[2].set_fill(BLUE_LIGHT, opacity=0.08).set_stroke(GRAY_NEUT, opacity=0.6)
        for cell in dish.cells:
            cell.soma.set_fill("#2e3c44", opacity=0.65)
        tag = scope_tag("schematic")

        # Existing ORANGE calcium dots placed in medium around the cells (fixed seed)
        rng = np.random.default_rng(7)
        ca_dots = VGroup()
        cell_a = dish.cells[0]
        cell_b = dish.cells[1]
        dot_angles_a = [2.1 + i * 0.62 for i in range(5)]
        a_entry_dots = []
        for ang in dot_angles_a:
            p = cell_a.center_pt + np.array([np.cos(ang), np.sin(ang), 0.0]) * (cell_a.r + 0.36)
            d = Dot(p, radius=0.062, color=ORANGE_CA)
            a_entry_dots.append(d)
            ca_dots.add(d)
        dot_angles_b = [-0.55 + i * 0.62 for i in range(4)]
        b_entry_dots = []
        for ang in dot_angles_b:
            p = cell_b.center_pt + np.array([np.cos(ang), np.sin(ang), 0.0]) * (cell_b.r + 0.36)
            d = Dot(p, radius=0.062, color=ORANGE_CA)
            b_entry_dots.append(d)
            ca_dots.add(d)
        # Other resting extracellular dots
        for _ in range(9):
            r = rng.uniform(1.45, 2.2)
            ang = rng.uniform(0, TAU)
            p = dish.dish_center + np.array([np.cos(ang), np.sin(ang), 0.0]) * r
            ca_dots.add(Dot(p, radius=0.058, color=ORANGE_CA))

        self.add(badge, dish, ca_dots, tag)

        # On "marker": faint GREEN marker fades up inside every cell
        self.at("marker")
        self.play(
            *[cell.soma.animate.set_fill(GREEN_FL, opacity=0.08) for cell in dish.cells],
            run_time=0.9,
            rate_func=smooth,
        )

        # On "microscope light": BLUE light switches on from objective first, spreads over whole field,
        # and cells' faint GREEN glow rises as light reaches them
        self.at("microscope light")
        light_lbl = T("Blue light", size=26, color=BLUE_LIGHT).next_to(dish.objective, RIGHT, buff=0.25)
        self.play(
            beam_l.animate.set_stroke(BLUE_LIGHT, opacity=0.55),
            beam_r.animate.set_stroke(BLUE_LIGHT, opacity=0.55),
            dish.objective[2].animate.set_fill(BLUE_LIGHT, opacity=0.35).set_stroke(BLUE_LIGHT, opacity=1.0),
            FadeIn(light_lbl),
            run_time=0.45,
        )
        self.play(
            dish.light_disk.animate.set_fill(BLUE_LIGHT, opacity=0.20).set_stroke(BLUE_LIGHT, opacity=0.55),
            run_time=0.55,
            rate_func=smooth,
        )
        # Faint GREEN glow follows the blue light
        self.play(
            *[cell.soma.animate.set_fill(GREEN_FL, opacity=0.18) for cell in dish.cells],
            run_time=0.55,
            rate_func=smooth,
        )

        # Drift extracellular calcium dots slightly closer to cell A before entry
        a_targets_mid = [
            cell_a.center_pt + np.array([np.cos(ang), np.sin(ang), 0.0]) * (cell_a.r + 0.16)
            for ang in dot_angles_a
        ]
        wait_t = max(0.3, self.t_of("more calcium inside") - self.elapsed() - 0.1)
        self.play(
            *[d.animate.move_to(tgt) for d, tgt in zip(a_entry_dots, a_targets_mid)],
            run_time=wait_t,
            rate_func=linear,
        )

        # "More calcium inside a cell turns up its glow" — distinct, spaced dots stay separated inside cell A
        self.at("more calcium inside")
        self.play(FadeOut(light_lbl, run_time=0.25))
        a_inside_offsets = [
            np.array([-0.22, 0.12, 0.0]),
            np.array([0.0, 0.24, 0.0]),
            np.array([0.22, 0.12, 0.0]),
            np.array([-0.15, -0.17, 0.0]),
            np.array([0.15, -0.17, 0.0]),
        ]
        a_targets = [cell_a.center_pt + off for off in a_inside_offsets]
        self.play(
            *[d.animate.move_to(tgt) for d, tgt in zip(a_entry_dots, a_targets)],
            cell_a.soma.animate.set_fill(GREEN_FL, opacity=0.90),
            run_time=2.0,
            rate_func=smooth,
        )

        # "like a dimmer switch" — neutral GRAY lamp & dial inset (no GREEN in inset)
        self.at("dimmer switch")
        inset_box = RoundedRectangle(corner_radius=0.14, width=3.05, height=2.85,
                                     stroke_color=GRAY_NEUT, stroke_width=2.5,
                                     fill_color="#181c26", fill_opacity=0.96).move_to([4.55, -0.35, 0])
        inset_lbl = T("Dimmer switch", size=24, color=WHITE_UI).move_to([4.55, 0.72, 0])
        lamp = Circle(radius=0.38, stroke_color=WHITE_UI, stroke_width=2.5,
                      fill_color=GRAY_NEUT, fill_opacity=0.18).move_to([4.55, -0.04, 0])
        dial_bg = Circle(radius=0.30, stroke_color=GRAY_NEUT, stroke_width=3.0,
                         fill_color="#232836", fill_opacity=1.0).move_to([4.55, -1.08, 0])
        knob_line = Line(dial_bg.get_center(), dial_bg.get_center() + LEFT * 0.24,
                         color=WHITE_UI, stroke_width=4.0)
        dimmer_inset = VGroup(inset_box, inset_lbl, lamp, dial_bg, knob_line)
        self.play(FadeIn(dimmer_inset, shift=LEFT * 0.3), run_time=0.4)
        self.play(
            Rotate(knob_line, angle=-2.2, about_point=dial_bg.get_center()),
            lamp.animate.set_fill(WHITE_UI, opacity=0.88),
            run_time=1.35,
            rate_func=smooth,
        )

        # Remove entire inset BEFORE the number
        self.at("a signal")
        self.play(FadeOut(dimmer_inset, run_time=0.4))

        # "that calcium ... about ten times higher" — ORANGE gauge Rising Resting -> ~10x resting
        self.at("that calcium")
        g_tracker = ValueTracker(0.10)
        gauge = make_ca_gauge(center=[4.55, -0.45, 0], height=2.2, width=0.52,
                              level_tracker=g_tracker, label="Calcium inside")
        lbl_rest = T("Resting", size=22, color=GRAY_NEUT).next_to(gauge.frame, RIGHT, buff=0.16).align_to(gauge.frame, DOWN)
        lbl_10x = T("~10× resting", size=22, color=ORANGE_CA).next_to(gauge.frame, RIGHT, buff=0.16).align_to(gauge.frame, UP)
        self.play(FadeIn(gauge), FadeIn(lbl_rest), FadeIn(lbl_10x), run_time=0.35)
        self.play(g_tracker.animate.set_value(0.95), run_time=1.2, rate_func=smooth)
        # Cell dims as dots leave back outside
        a_out = [
            cell_a.center_pt + np.array([np.cos(ang), np.sin(ang), 0.0]) * (cell_a.r + 0.36)
            for ang in dot_angles_a
        ]
        self.play(
            *[d.animate.move_to(tgt) for d, tgt in zip(a_entry_dots, a_out)],
            cell_a.soma.animate.set_fill(GREEN_FL, opacity=0.18),
            g_tracker.animate.set_value(0.12),
            run_time=1.2,
            rate_func=smooth,
        )

        # "The glow reports calcium" — remove gauge, keep non-entering cells at dim baseline
        # Move cell B's orange dots slightly closer to show entry is coming
        self.at("the glow reports")
        b_mid = [
            cell_b.center_pt + np.array([np.cos(ang), np.sin(ang), 0.0]) * (cell_b.r + 0.16)
            for ang in dot_angles_b
        ]
        self.play(
            FadeOut(VGroup(gauge, lbl_rest, lbl_10x), run_time=0.4),
            *[d.animate.move_to(tgt) for d, tgt in zip(b_entry_dots, b_mid)],
            run_time=max(0.8, self.t_of("without electrical") - self.elapsed() - 0.1),
            rate_func=linear,
        )

        # "without electrical messages" — second cell B brightens from calcium entry, NO yellow pulse
        self.at("without electrical")
        b_inside_offsets = [
            np.array([-0.18, 0.16, 0.0]),
            np.array([0.18, 0.16, 0.0]),
            np.array([-0.18, -0.16, 0.0]),
            np.array([0.18, -0.16, 0.0]),
        ]
        b_targets = [cell_b.center_pt + off for off in b_inside_offsets]
        no_el_lbl = T("No electrical pulse", size=24, color=WHITE_UI).move_to([4.55, -0.35, 0])
        self.play(
            *[d.animate.move_to(tgt) for d, tgt in zip(b_entry_dots, b_targets)],
            cell_b.soma.animate.set_fill(GREEN_FL, opacity=0.86),
            FadeIn(no_el_lbl),
            run_time=1.3,
            rate_func=smooth,
        )
        self.finish()


# ── S03: High school — GCaMP setup + membrane spike & gates ───────────────────
class S03HsSetup(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # start on Grade 7 so hop is visible
        tag = scope_tag("schematic")

        # Initial dish zooms into selected cell
        dish = make_dish(center=(0.1, -0.35, 0), radius=2.55, with_light=True, with_objective=True, green_opacity=0.16)
        self.add(badge, dish, tag)

        # Hop to High school on "the marker is"
        self.at("the marker is", lead=0.0)
        hop_badge(self, badge, 1)

        # Zoom to a single cell interior with GREEN sensor badges
        cell_zoom = Circle(radius=2.05, stroke_color=GRAY_NEUT, stroke_width=4.0,
                           fill_color="#141923", fill_opacity=0.95).move_to([0.2, -0.25, 0])
        base_sensors = VGroup(*[
            Circle(radius=0.17, stroke_color=GREEN_FL, stroke_width=2.5,
                   fill_color=GREEN_FL, fill_opacity=0.30).move_to(cell_zoom.get_center() + np.array(pos))
            for pos in [(-0.8, 0.55, 0), (0.75, 0.45, 0), (-0.45, -0.75, 0), (0.65, -0.60, 0)]
        ])
        self.play(FadeOut(dish, run_time=0.45), FadeIn(cell_zoom), FadeIn(base_sensors), run_time=0.6)

        # "GCaMP" label — positioned cleanly above all sensors
        self.at("gcamp")
        gcamp_lbl = T("GCaMP", size=30, color=WHITE_UI, weight=BOLD).move_to(cell_zoom.get_center() + UP * 1.48)
        self.play(FadeIn(gcamp_lbl), run_time=0.55)

        # "give the cells its gene" — simple gene strip entering cell (no molecular structure)
        self.at("give the cells")
        gene_strip = RoundedRectangle(corner_radius=0.10, width=2.25, height=0.48,
                                      stroke_color=TEAL, stroke_width=2.6,
                                      fill_color=TEAL, fill_opacity=0.25).move_to([-3.6, -0.33, 0])
        gene_txt = T("GCaMP gene", size=24, color=WHITE_UI).move_to(gene_strip)
        gene_grp = VGroup(gene_strip, gene_txt)
        self.play(FadeIn(gene_grp), run_time=0.35)
        self.play(gene_grp.animate.move_to(cell_zoom.get_center() + DOWN * 0.08), run_time=1.3, rate_func=smooth)

        # "make it themselves" — new GREEN sensor badges appear in clear space inside cell
        # (well clear of gene pill, base sensors, GCaMP label, and cell outline)
        self.at("make it themselves")
        new_sensors = VGroup(*[
            Circle(radius=0.16, stroke_color=GREEN_FL, stroke_width=2.5,
                   fill_color=GREEN_FL, fill_opacity=0.35).move_to(cell_zoom.get_center() + np.array(pos))
            for pos in [(0.0, 0.90, 0), (-1.45, 0.58, 0), (1.45, 0.58, 0), (0.0, -1.32, 0)]
        ])
        self.play(FadeIn(new_sensors, scale=0.6), run_time=1.1)

        # "When a cell fires" — clear inset and enlarge horizontal stretch of cell membrane
        self.at("when a cell fires")
        self.play(FadeOut(VGroup(cell_zoom, base_sensors, new_sensors, gcamp_lbl, gene_grp), run_time=0.45))

        # Horizontal membrane with two simple channel gates
        mem_y = 0.0
        seg1 = Rectangle(width=2.6, height=0.24, stroke_color=GRAY_NEUT, stroke_width=2.2,
                         fill_color="#2a3140", fill_opacity=1.0).move_to([-2.4, mem_y, 0])
        seg2 = Rectangle(width=2.6, height=0.24, stroke_color=GRAY_NEUT, stroke_width=2.2,
                         fill_color="#2a3140", fill_opacity=1.0).move_to([0.9, mem_y, 0])
        seg3 = Rectangle(width=2.4, height=0.24, stroke_color=GRAY_NEUT, stroke_width=2.2,
                         fill_color="#2a3140", fill_opacity=1.0).move_to([4.1, mem_y, 0])
        # Gate doors (closed at first)
        g1_l = Rectangle(width=0.34, height=0.34, stroke_color=WHITE_UI, stroke_width=2.0,
                         fill_color=GRAY_NEUT, fill_opacity=0.9).move_to([-0.92, mem_y, 0])
        g1_r = Rectangle(width=0.34, height=0.34, stroke_color=WHITE_UI, stroke_width=2.0,
                         fill_color=GRAY_NEUT, fill_opacity=0.9).move_to([-0.58, mem_y, 0])
        g2_l = Rectangle(width=0.34, height=0.34, stroke_color=WHITE_UI, stroke_width=2.0,
                         fill_color=GRAY_NEUT, fill_opacity=0.9).move_to([2.38, mem_y, 0])
        g2_r = Rectangle(width=0.34, height=0.34, stroke_color=WHITE_UI, stroke_width=2.0,
                         fill_color=GRAY_NEUT, fill_opacity=0.9).move_to([2.72, mem_y, 0])
        lbl_out = T("Outside", size=28, color=WHITE_UI).move_to([0.9, 1.55, 0])
        lbl_in = T("Inside", size=28, color=WHITE_UI).move_to([0.9, -1.75, 0])

        # Small wide-view inset at lower left showing objective/BLUE light (NOT behind membrane)
        wv_box = RoundedRectangle(corner_radius=0.10, width=1.6, height=1.2,
                                  stroke_color=GRAY_NEUT, stroke_width=1.8,
                                  fill_color="#141923", fill_opacity=0.95).move_to([-5.2, -1.75, 0])
        wv_obj = Rectangle(width=0.44, height=0.18, stroke_color=GRAY_NEUT, stroke_width=1.4,
                           fill_color="#2a3140", fill_opacity=1.0).move_to([-5.2, -1.38, 0])
        wv_beam = Polygon([-5.35, -1.47, 0], [-5.05, -1.47, 0], [-4.8, -2.15, 0], [-5.6, -2.15, 0],
                          stroke_width=0, fill_color=BLUE_LIGHT, fill_opacity=0.28)
        wv_beam.layout_ok = True
        wv_cell = Circle(radius=0.20, stroke_color=GRAY_NEUT, stroke_width=1.6,
                         fill_color=GREEN_FL, fill_opacity=0.25).move_to([-5.2, -1.96, 0])
        wv_inset = VGroup(wv_box, wv_beam, wv_obj, wv_cell)

        # ORANGE dots waiting outside + GREEN sensor badges waiting inside
        outside_dots = VGroup(*[
            Dot(p, radius=0.095, color=ORANGE_CA)
            for p in [(-0.75, 0.95, 0), (-0.75, 1.30, 0), (2.55, 0.95, 0), (2.55, 1.30, 0), (0.9, 1.05, 0)]
        ])
        inside_sensors = VGroup(*[
            Circle(radius=0.24, stroke_color=GREEN_FL, stroke_width=2.8,
                   fill_color=GREEN_FL, fill_opacity=0.20).move_to(p)
            for p in [(-0.75, -1.25, 0), (2.55, -1.25, 0)]
        ])

        self.play(
            FadeIn(VGroup(seg1, seg2, seg3, g1_l, g1_r, g2_l, g2_r, lbl_out, lbl_in,
                          outside_dots, inside_sensors, wv_inset)),
            run_time=0.6,
        )

        # "spike" — YELLOW electrical pulse travels along membrane
        self.at("spike")
        spike_dot = Circle(radius=0.18, stroke_color=YELLOW_EL, stroke_width=4,
                           fill_color=YELLOW_EL, fill_opacity=0.85).move_to([-3.3, mem_y, 0])
        spike_lbl = T("Spike", size=26, color=YELLOW_EL, weight=BOLD).next_to(spike_dot, UP, buff=0.16)
        spike_grp = VGroup(spike_dot, spike_lbl)
        self.play(FadeIn(spike_grp, run_time=0.18))
        self.play(spike_grp.animate.move_to([4.6, mem_y + 0.30, 0]), run_time=0.95, rate_func=linear)
        self.play(FadeOut(spike_grp, run_time=0.25))

        # "tiny gates open and let calcium enter"
        self.at("tiny gates open")
        self.play(
            g1_l.animate.shift(LEFT * 0.24),
            g1_r.animate.shift(RIGHT * 0.24),
            g2_l.animate.shift(LEFT * 0.24),
            g2_r.animate.shift(RIGHT * 0.24),
            run_time=0.45,
        )
        # Dots move cleanly straight through open gates FULLY into interior (none parked in gate)
        self.play(
            outside_dots[0].animate.move_to([-0.75, -0.92, 0]),
            outside_dots[1].animate.move_to([-0.75, -0.58, 0]),
            outside_dots[2].animate.move_to([2.55, -0.92, 0]),
            outside_dots[3].animate.move_to([2.55, -0.58, 0]),
            inside_sensors[0].animate.set_fill(GREEN_FL, opacity=0.92),
            inside_sensors[1].animate.set_fill(GREEN_FL, opacity=0.92),
            wv_cell.animate.set_fill(GREEN_FL, opacity=0.85),
            run_time=1.35,
            rate_func=smooth,
        )
        self.finish()


# ── S04: High school — Sensor shape change & fluorescence ─────────────────────
class S04HsSensor(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Constant BLUE objective arrow from left, identical width & intensity throughout
        obj_box = RoundedRectangle(corner_radius=0.07, width=0.9, height=0.38,
                                   stroke_color=GRAY_NEUT, stroke_width=2.2,
                                   fill_color="#2a3140", fill_opacity=1.0).move_to([-4.2, -0.25, 0])
        blue_arrow = Arrow([-3.70, -0.25, 0], [-1.70, -0.25, 0], buff=0.0,
                           color=BLUE_LIGHT, stroke_width=7, max_tip_length_to_length_ratio=0.16)
        blue_lbl = T("Same light", size=24, color=BLUE_LIGHT).next_to(blue_arrow, DOWN, buff=0.22)

        # Large abstract sensor cup (neutral housing, open gap at top) + green light-emitting central disk
        sc = np.array([0.35, -0.25, 0.0])
        shell_color = "#647082"
        shell_open = Arc(radius=1.52, start_angle=PI * 0.72, angle=PI * 1.56,
                         arc_center=sc, stroke_color=shell_color, stroke_width=24)
        shell_closed = Arc(radius=1.52, start_angle=PI * 0.52, angle=PI * 1.96,
                           arc_center=sc, stroke_color=shell_color, stroke_width=24)
        core = Circle(radius=0.68, stroke_color=GREEN_FL, stroke_width=3.0,
                      fill_color=GREEN_FL, fill_opacity=0.60).move_to(sc)

        # Water dots above gap
        water_dots = VGroup(*[
            Dot(sc + np.array([dx, dy, 0.0]), radius=0.10, color=GRAY_NEUT)
            for dx, dy in [(-0.35, 2.05), (0.0, 2.25), (0.35, 2.05)]
        ])
        # Placed well right of final pushed-out dot positions so no dot ever touches the 'W'
        water_lbl = T("Water", size=28, color=WHITE_UI).move_to(sc + np.array([1.75, 2.28, 0.0]))

        self.add(obj_box, blue_arrow, blue_lbl, shell_open, core, water_dots, water_lbl)

        # "Water dims the sensor's light-emitting center"
        self.at("water dims")
        self.play(
            water_dots[0].animate.move_to(sc + np.array([-0.26, 0.92, 0.0])),
            water_dots[1].animate.move_to(sc + np.array([0.0, 1.05, 0.0])),
            water_dots[2].animate.move_to(sc + np.array([0.26, 0.92, 0.0])),
            core.animate.set_fill(GREEN_FL, opacity=0.10).set_stroke(GREEN_FL, opacity=0.45),
            run_time=2.4,
            rate_func=smooth,
        )

        # "Calcium attaches" — WHITE label so both dot kinds have a key
        self.at("calcium attaches")
        ca_left = Dot([sc[0] - 2.3, sc[1] + 0.9, 0], radius=0.14, color=ORANGE_CA)
        ca_right = Dot([sc[0] + 2.3, sc[1] + 0.9, 0], radius=0.14, color=ORANGE_CA)
        ca_lbl = T("Calcium", size=26, color=WHITE_UI).next_to(ca_right, RIGHT, buff=0.22)
        self.play(FadeIn(VGroup(ca_left, ca_right, ca_lbl)), run_time=0.25)
        self.play(
            ca_left.animate.move_to(sc + np.array([-1.46, 0.72, 0.0])),
            ca_right.animate.move_to(sc + np.array([1.46, 0.72, 0.0])),
            ca_lbl.animate.next_to(sc + np.array([1.46, 0.72, 0.0]), RIGHT, buff=0.22),
            run_time=0.95,
            rate_func=smooth,
        )

        # "changes the sensor's shape, shielding that center from water"
        # Push last gray water dots out of closing gap and clear of 'Water' label
        self.at("changes the sensor's shape")
        self.play(
            Transform(shell_open, shell_closed),
            water_dots[0].animate.move_to(sc + np.array([-0.55, 2.08, 0.0])),
            water_dots[1].animate.move_to(sc + np.array([0.0, 2.30, 0.0])),
            water_dots[2].animate.move_to(sc + np.array([0.55, 2.08, 0.0])),
            run_time=1.75,
            rate_func=smooth,
        )

        # Shielding completes: push water fully clear, then gently warm central disk once shielded
        self.at("shielding")
        self.play(
            water_dots[0].animate.move_to(sc + np.array([-0.85, 2.40, 0.0])),
            water_dots[1].animate.move_to(sc + np.array([-0.15, 2.65, 0.0])),
            water_dots[2].animate.move_to(sc + np.array([0.52, 2.40, 0.0])),
            run_time=1.2,
            rate_func=smooth,
        )
        # Once water is pushed out and center is shielded, begin recovering disk glow before comparison
        self.play(
            core.animate.set_fill(GREEN_FL, opacity=0.34).set_stroke(GREEN_FL, opacity=0.72),
            run_time=0.85,
            rate_func=smooth,
        )

        # "So under" — shift shielded sensor right and bring in already-dim "No calcium" reference together
        self.at("so under")
        bright_grp = VGroup(shell_open, core, ca_left, ca_right, obj_box, blue_arrow)
        target_bright = bright_grp.copy().scale(0.68)
        # Shorten right objective arrow slightly & keep close so it never touches the left sensor
        r_core_t = target_bright[1]
        r_obj_t = target_bright[4]
        r_arr_t = target_bright[5]
        r_arr_end = np.array([r_core_t.get_center()[0] - 1.12, r_core_t.get_center()[1], 0.0])
        r_arr_start = np.array([r_core_t.get_center()[0] - 1.85, r_core_t.get_center()[1], 0.0])
        r_arr_t.put_start_and_end_on(r_arr_start, r_arr_end)
        r_obj_t.move_to([r_arr_start[0] - r_obj_t.width / 2 - 0.04, r_core_t.get_center()[1], 0.0])
        target_shift = np.array([1.75, -0.35, 0.0]) - r_core_t.get_center()
        target_bright.shift(target_shift)

        # Side-by-side reference: small open, water-filled, permanently dim sensor labeled "No calcium"
        dim_sc = np.array([-3.35, -0.35, 0.0])
        dim_shell = Arc(radius=1.02, start_angle=PI * 0.72, angle=PI * 1.56,
                        arc_center=dim_sc, stroke_color=shell_color, stroke_width=16)
        dim_core = Circle(radius=0.46, stroke_color=GREEN_FL, stroke_width=2.2, stroke_opacity=0.45,
                          fill_color=GREEN_FL, fill_opacity=0.10).move_to(dim_sc)
        dim_water = VGroup(*[
            Dot(dim_sc + np.array([dx, dy, 0.0]), radius=0.072, color=GRAY_NEUT)
            for dx, dy in [(-0.19, 0.62), (0.0, 0.72), (0.19, 0.62)]
        ])
        dim_obj = RoundedRectangle(corner_radius=0.06, width=0.62, height=0.26,
                                   stroke_color=GRAY_NEUT, stroke_width=1.8,
                                   fill_color="#2a3140", fill_opacity=1.0).move_to([dim_sc[0] - 2.15, -0.35, 0])
        dim_arrow = Arrow([dim_sc[0] - 1.82, -0.35, 0], [dim_sc[0] - 1.15, -0.35, 0], buff=0.0,
                          color=BLUE_LIGHT, stroke_width=5.2, max_tip_length_to_length_ratio=0.20)
        dim_lbl = T("No calcium", size=24, color=WHITE_UI).next_to(dim_shell, DOWN, buff=0.35)
        dim_grp = VGroup(dim_shell, dim_core, dim_water, dim_obj, dim_arrow, dim_lbl)
        right_lbl = T("Calcium bound", size=24, color=WHITE_UI).next_to(target_bright[0], DOWN, buff=0.35)

        self.play(
            FadeOut(VGroup(water_dots, water_lbl, ca_lbl, blue_lbl)),
            Transform(bright_grp, target_bright),
            FadeIn(dim_grp),
            FadeIn(right_lbl),
            run_time=0.55,
            rate_func=smooth,
        )
        right_sc = core.get_center()

        # "same microscope light" — pulse once along both BLUE arrows at unchanged width/brightness
        self.at("same microscope light")
        pulse_l = Line(dim_arrow.get_start(), dim_arrow.get_end(), color=WHITE_UI, stroke_width=3.5)
        pulse_r = Line(blue_arrow.get_start(), blue_arrow.get_end(), color=WHITE_UI, stroke_width=3.5)
        self.play(
            ShowPassingFlash(pulse_l, time_width=0.55),
            ShowPassingFlash(pulse_r, time_width=0.55),
            run_time=0.75,
        )

        # "its glow" — central disk brightens GREEN strongly while "No calcium" stays dim
        self.at("its glow")
        self.play(
            core.animate.set_fill(GREEN_FL, opacity=0.72).set_stroke(GREEN_FL, opacity=0.95),
            run_time=0.65,
            rate_func=smooth,
        )

        # "fluorescence" — full brightness, emitted GREEN rays clear of "Fluorescence" label
        self.at("fluorescence")
        rays = VGroup(*[
            Line(
                right_sc + np.array([np.cos(a), np.sin(a), 0.0]) * 1.16,
                right_sc + np.array([np.cos(a), np.sin(a), 0.0]) * 1.54,
                color=GREEN_FL,
                stroke_width=3.6,
            )
            for a in (-0.52, 0.0, 0.52, -1.05)
        ])
        # Label sits cleanly to the right of every ray tip (max ray tip ~right_sc.x + 1.54 = 3.29)
        fl_lbl = T("Fluorescence", size=26, color=WHITE_UI, weight=BOLD)
        fl_lbl.move_to([right_sc[0] + 1.85 + fl_lbl.width / 2, right_sc[1], 0])
        if fl_lbl.get_right()[0] > 6.2:
            fl_lbl.shift(LEFT * (fl_lbl.get_right()[0] - 6.2))
        self.play(
            core.animate.set_fill(GREEN_FL, opacity=0.96),
            FadeIn(rays),
            FadeIn(fl_lbl),
            run_time=0.75,
            rate_func=smooth,
        )
        # Hold side-by-side comparison to end of scene
        self.finish()


# ── S05: High school — Quick application icons beside dimmed dish ────────────
class S05HsCareers(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        # Keep the dish at its place, slightly dimmed while icons pop in beside it
        dish = make_dish(center=(-1.55, -0.35, 0), radius=2.25, with_light=True, with_objective=True, green_opacity=0.18)
        self.add(badge, dish, tag)

        # Icon 1: Brain activity (small cell field whose GREEN dots blink)
        ix, iy = 3.35, -0.20
        n_cells = VGroup(*[
            Circle(radius=0.22, stroke_color=GRAY_NEUT, stroke_width=2.0,
                   fill_color=GREEN_FL, fill_opacity=0.20).move_to([ix + dx, iy + dy, 0])
            for dx, dy in [(-0.72, 0.42), (0.05, 0.52), (0.76, 0.25), (-0.40, -0.38), (0.50, -0.42)]
        ])
        ico1_lbl = T("Brain activity", size=26, color=WHITE_UI, weight=BOLD).move_to([ix, iy - 1.15, 0])
        ico1 = VGroup(n_cells, ico1_lbl)

        # Icon 2: Drug screens (small vial beside multiwell plate whose wells light GREEN unevenly)
        vial_body = RoundedRectangle(corner_radius=0.06, width=0.46, height=0.98,
                                     stroke_color=GRAY_NEUT, stroke_width=2.0,
                                     fill_color=BLUE_LIGHT, fill_opacity=0.25).move_to([ix - 0.98, iy - 0.05, 0])
        vial_cap = Rectangle(width=0.52, height=0.20, stroke_color=WHITE_UI, stroke_width=1.6,
                             fill_color=GRAY_NEUT, fill_opacity=0.8).next_to(vial_body, UP, buff=0.0)
        wells = VGroup(*[
            Circle(radius=0.20, stroke_color=GRAY_NEUT, stroke_width=1.8,
                   fill_color=GREEN_FL, fill_opacity=op).move_to(
                [ix + 0.35 + (col - 1) * 0.52, iy + (0.5 - row) * 0.52, 0]
            )
            for row, ops in enumerate([(0.18, 0.85, 0.42), (0.72, 0.22, 0.92)])
            for col, op in enumerate(ops)
        ])
        ico2_lbl = T("Drug screens", size=26, color=WHITE_UI, weight=BOLD).move_to([ix, iy - 1.15, 0])
        ico2 = VGroup(vial_body, vial_cap, wells, ico2_lbl)

        # Icon 3: Heart cell rhythms (short strip of heart cells with one GREEN wave)
        hcells = VGroup(*[
            RoundedRectangle(corner_radius=0.06, width=0.38, height=0.96,
                             stroke_color=GRAY_NEUT, stroke_width=1.8,
                             fill_color=GREEN_FL, fill_opacity=0.15).move_to([ix + (i - 2) * 0.48, iy, 0])
            for i in range(5)
        ])
        ico3_lbl = T("Heart cell rhythms", size=26, color=WHITE_UI, weight=BOLD).move_to([ix, iy - 1.15, 0])
        ico3 = VGroup(hcells, ico3_lbl)

        # Gentle opening activity before first icon
        dim_scrim = Circle(radius=2.36, stroke_width=0, fill_color="#0b0e14", fill_opacity=0.0).move_to([-1.55, -0.35, 0])
        dim_scrim.layout_ok = True
        self.add(dim_scrim)
        self.play(dish.cells[0].soma.animate.set_fill(GREEN_FL, opacity=0.72), run_time=0.7)

        # 1. Brain activity
        self.at("neuroscientists")
        self.play(dim_scrim.animate.set_fill("#0b0e14", opacity=0.55), FadeIn(ico1, scale=0.85), run_time=0.35)
        self.play(
            n_cells[0].animate.set_fill(GREEN_FL, opacity=0.92),
            n_cells[2].animate.set_fill(GREEN_FL, opacity=0.85),
            run_time=0.6,
        )
        self.play(
            n_cells[0].animate.set_fill(GREEN_FL, opacity=0.22),
            n_cells[1].animate.set_fill(GREEN_FL, opacity=0.90),
            n_cells[4].animate.set_fill(GREEN_FL, opacity=0.82),
            run_time=0.65,
        )

        # 2. Drug screens (icon 1 leaves when icon 2 arrives)
        self.at("pharmacologists")
        self.play(FadeOut(ico1, run_time=0.25), FadeIn(ico2, scale=0.85), run_time=0.35)
        self.play(
            wells[0].animate.set_fill(GREEN_FL, opacity=0.78),
            wells[4].animate.set_fill(GREEN_FL, opacity=0.90),
            wells[1].animate.set_fill(GREEN_FL, opacity=0.28),
            run_time=0.85,
        )

        # 3. Heart cell rhythms (icon 2 leaves when icon 3 arrives)
        self.at("cardiac")
        self.play(FadeOut(ico2, run_time=0.25), FadeIn(ico3, scale=0.85), run_time=0.35)
        wave_t = ValueTracker(0.0)
        for i, hc in enumerate(hcells):
            hc.add_updater(lambda m, idx=i: m.set_fill(
                GREEN_FL, opacity=0.14 + 0.80 * np.exp(-((wave_t.get_value() - idx) ** 2) / 0.55)
            ))
        wave_dur = max(0.7, self.t_of("rhythms") - self.elapsed())
        self.play(wave_t.animate.set_value(4.5), run_time=wave_dur, rate_func=linear)
        for hc in hcells:
            hc.clear_updaters()

        # Last icon leaves on "rhythms." and dish returns to full brightness
        self.at("rhythms")
        self.play(FadeOut(ico3, run_time=0.3), dim_scrim.animate.set_fill("#0b0e14", opacity=0.0), run_time=0.45)
        self.finish()


# ── S06: College — Frame-by-frame brightness trace & baseline 10 ──────────────
class S06ColTrace(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # starts on High school so hop shows
        tag = scope_tag("schematic").move_to([3.35, -3.30, 0])
        dish = make_dish(center=(-2.35, -0.55, 0), radius=2.15, with_light=True, with_objective=True, green_opacity=0.16)

        # WHITE outlines around JUST two cells: A and B
        cell_a = dish.cells[0]
        cell_b = dish.cells[1]
        out_a = DashedVMobject(Circle(radius=cell_a.r + 0.10, stroke_color=WHITE_UI, stroke_width=2.8).move_to(cell_a.center_pt), num_dashes=20)
        out_b = DashedVMobject(Circle(radius=cell_b.r + 0.10, stroke_color=WHITE_UI, stroke_width=2.8).move_to(cell_b.center_pt), num_dashes=20)
        out_a.layout_ok = True
        out_b.layout_ok = True
        tag_a = T("A", size=26, color=WHITE_UI, weight=BOLD).next_to(out_a, UP, buff=0.10)
        tag_b = T("B", size=26, color=WHITE_UI, weight=BOLD).next_to(out_b, LEFT, buff=0.14)

        # Compact plot at right for A and B
        P = Plot(box=(0.85, 5.75, -1.95, 1.55), xr=(0, 6), yr=(0, 18),
                 xticks=[0, 3, 6], yticks=[(0, "0"), (10, "10"), (15, "15")],
                 xlabel="time (s)", ylabel="brightness (camera units)", color=WHITE_UI, size=22, label_size=24)

        self.add(badge, dish, out_a, out_b, tag_a, tag_b, P, tag)

        # Hop to College on "measure brightness inside"
        self.at("measure brightness inside", lead=0.0)
        hop_badge(self, badge, 2)

        t_tr = ValueTracker(0.0)
        fn_a = lambda t: 10.0 + 3.2 * alpha_resp(t, 2.0, tau=0.75)
        fn_b = lambda t: 6.2 + 2.8 * alpha_resp(t, 3.6, tau=0.75)
        live_a = P.live_curve(fn_a, t_tr, color=GREEN_FL, width=5)
        live_b = P.live_curve(fn_b, t_tr, color=GREEN_FL, width=3.5)
        dot_a = P.dot(lambda: t_tr.get_value(), lambda: fn_a(t_tr.get_value()), color=GREEN_FL, ring=WHITE_UI, radius=0.09)
        dot_b = P.dot(lambda: t_tr.get_value(), lambda: fn_b(t_tr.get_value()), color=GREEN_FL, ring=WHITE_UI, radius=0.08)
        cell_a.soma.add_updater(lambda m: m.set_fill(GREEN_FL, opacity=_cell_opacity(fn_a(t_tr.get_value()), 10, 14, 0.16, 0.85)))
        cell_b.soma.add_updater(lambda m: m.set_fill(GREEN_FL, opacity=_cell_opacity(fn_b(t_tr.get_value()), 6, 10, 0.14, 0.78)))

        self.at("frame by frame")
        self.add(live_a, live_b, dot_a, dot_b)
        self.play(t_tr.animate.set_value(1.5), run_time=max(0.5, self.t_of("plot it against time") - self.elapsed() - 0.1), rate_func=linear)

        self.at("plot it against time")
        self.play(t_tr.animate.set_value(3.3), run_time=max(0.6, self.t_of("to see when each") - self.elapsed() - 0.1), rate_func=linear)

        # Land cell A's rise first and cell B's rise later on "to see when each responds"
        self.at("to see when each")
        self.play(t_tr.animate.set_value(5.6), run_time=1.8, rate_func=linear)

        # Label A and B at ends of their lines
        end_a = T("A", size=24, color=WHITE_UI, weight=BOLD).next_to(P.pt(5.6, fn_a(5.6)), RIGHT, buff=0.18)
        end_b = T("B", size=24, color=WHITE_UI, weight=BOLD).next_to(P.pt(5.6, fn_b(5.6)), RIGHT, buff=0.18)
        self.play(FadeIn(end_a), FadeIn(end_b), run_time=0.35)

        # "Suppose our chosen cell starts at 10 camera units, its baseline"
        self.at("suppose our chosen cell")
        cell_a.soma.clear_updaters()
        cell_b.soma.clear_updaters()
        self.play(
            FadeOut(VGroup(dish, out_a, out_b, tag_a, tag_b, P, live_a, live_b, dot_a, dot_b, end_a, end_b), run_time=0.5),
        )

        # Transition to zoomed cell A at left + large plot at right
        glow_tr = ValueTracker(10.0)
        stage_a = make_single_cell_stage(center=(-4.15, -0.35, 0), radius=1.18, glow_tracker=glow_tr)
        stage_lbl = T("Cell A", size=28, color=WHITE_UI, weight=BOLD).next_to(stage_a.soma, DOWN, buff=0.35)
        P2 = Plot(box=(-1.15, 5.75, -1.65, 2.05), xr=(0, 12), yr=(0, 18),
                  xticks=[0, 4, 8, 12], yticks=[(0, "0"), (10, "10"), (15, "15")],
                  xlabel="time (s)", ylabel="brightness (camera units)", color=WHITE_UI, size=22, label_size=24)
        t2 = ValueTracker(0.20)
        base_line = P2.live_curve(lambda t: 10.0, t2, color=GREEN_FL, width=6)
        base_dot = P2.dot(lambda: t2.get_value(), lambda: 10.0, color=GREEN_FL, ring=WHITE_UI, radius=0.10)
        self.add(stage_a, stage_lbl, P2, base_line, base_dot)
        self.play(t2.animate.set_value(2.0), run_time=1.0, rate_func=linear)

        self.at("10 camera units")
        bl_lbl = T("Baseline: 10", size=24, color=WHITE_UI, weight=BOLD).move_to(P2.pt(2.6, 8.0))
        self.play(FadeIn(bl_lbl), run_time=0.45)
        self.finish()


# ── Shared builder for S07 / S08 / S09 (Cell A + large plot) ──────────────────
def build_col_plot_world(t_val=5.0, include_formula=True, include_bracket=True,
                         include_b_ref=False, include_badge=True, normalized=False):
    glow_tr = ValueTracker(trace_s07_raw(t_val))
    stage_a = make_single_cell_stage(center=(-4.15, -0.35, 0), radius=1.18, glow_tracker=glow_tr)
    stage_lbl = T("Cell A", size=28, color=WHITE_UI, weight=BOLD).next_to(stage_a.soma, DOWN, buff=0.35)
    ylabel = "ΔF/F₀ (%)" if normalized else "brightness (camera units)"
    yticks = [(-25, "-25"), (0, "0"), (50, "50")] if normalized else [(0, "0"), (10, "10"), (15, "15")]
    yr = (-40, 80) if normalized else (0, 18)
    P = Plot(box=(-1.15, 5.75, -1.65, 2.05), xr=(0, 12), yr=yr,
             xticks=[0, 4, 8, 12], yticks=yticks,
             xlabel="time (s)", ylabel=ylabel, color=WHITE_UI, size=22, label_size=24)
    g = VGroup(stage_a, stage_lbl, P, scope_tag("schematic").move_to([3.35, -3.30, 0]))
    if include_badge:
        g.add(level_badge(2))
    g.glow_tr = glow_tr
    g.stage_a = stage_a
    g.P = P
    return g


# ── S07: College — Predict percentage brighter ────────────────────────────────
class S07ColPredict(SpokenScene):
    def construct(self):
        w = build_col_plot_world(t_val=2.0, include_badge=True)
        P = w.P
        t_tr = ValueTracker(2.0)
        # Drive Cell A's GREEN fill directly from t_tr (attached to visible soma mobject)
        w.stage_a.soma.clear_updaters()
        w.stage_a.soma.add_updater(lambda m: m.set_fill(
            GREEN_FL, opacity=_cell_opacity(trace_s07_raw(t_tr.get_value()), 10.0, 15.0, 0.16, 0.90)
        ))
        live = P.live_curve(trace_s07_raw, t_tr, color=GREEN_FL, width=6)
        dot = P.dot(lambda: t_tr.get_value(), lambda: trace_s07_raw(t_tr.get_value()),
                    color=GREEN_FL, ring=WHITE_UI, radius=0.11)
        bl_lbl = T("Baseline: 10", size=24, color=WHITE_UI, weight=BOLD).move_to(P.pt(2.6, 8.0))

        self.add(w, live, dot, bl_lbl)

        # Rise smoothly from 10 to peak 15
        self.at("brightness peaks", lead=0.0)
        self.play(t_tr.animate.set_value(5.0), run_time=2.3, rate_func=smooth)
        pk_lbl = T("Peak: 15", size=26, color=GREEN_FL, weight=BOLD).next_to(P.pt(5.0, 15.0), UP, buff=0.20)
        self.play(FadeIn(pk_lbl), run_time=0.4)

        # Briefly show cell B's flat line at different height (6)
        self.at("cells start at different")
        b_line = DashedLine(P.pt(0, 6), P.pt(5.0, 6), color=GRAY_NEUT, stroke_width=3.0)
        b_lbl = T("Cell B: 6", size=22, color=GRAY_NEUT).next_to(P.pt(2.5, 6), DOWN, buff=0.14)
        self.play(FadeIn(b_line), FadeIn(b_lbl), run_time=0.4)
        self.wait(0.8)
        self.play(FadeOut(b_line), FadeOut(b_lbl), run_time=0.4)

        # WHITE vertical bracket for the difference
        self.at("subtract the baseline")
        bx = P.pt(5.0, 10.0)[0] + 0.25
        y_lo = P.pt(5.0, 10.0)[1]
        y_hi = P.pt(5.0, 15.0)[1]
        bracket = VGroup(
            Line([bx, y_lo, 0], [bx, y_hi, 0], color=WHITE_UI, stroke_width=3.0),
            Line([bx - 0.12, y_lo, 0], [bx, y_lo, 0], color=WHITE_UI, stroke_width=3.0),
            Line([bx - 0.12, y_hi, 0], [bx, y_hi, 0], color=WHITE_UI, stroke_width=3.0),
        )
        f1 = M("(Peak − baseline)", size=24, color=WHITE_UI).move_to([4.05, 0.55, 0])
        f1_div = M("/ baseline", size=24, color=WHITE_UI).move_to([4.05, 0.12, 0])
        self.play(Create(bracket), FadeIn(f1), run_time=0.8)

        self.at("divide that difference")
        f2 = M("(15 − 10) / 10 = ?%", size=26, color=GOLD).move_to([4.05, -0.52, 0])
        self.play(FadeIn(f1_div), FadeIn(f2), run_time=0.7)

        self.at("what percentage brighter")
        q = question_card("What percentage brighter?", y=-3.05, size=30, color=GOLD)
        self.play(FadeIn(q), run_time=0.5)
        self.finish()


# ── S08: Silent predict pause ─────────────────────────────────────────────────
class S08Pause(PredictPause):
    QUESTION = "What percentage brighter?"
    SECONDS = 4.5
    CARD = {"y": -3.05, "size": 30}

    def backdrop(self):
        w = build_col_plot_world(t_val=5.0, include_badge=True)
        P = w.P
        curve = P.curve(trace_s07_raw, x0=0, x1=5.0, color=GREEN_FL, width=6)
        dot = Dot(P.pt(5.0, 15.0), radius=0.11, color=GREEN_FL, stroke_color=WHITE_UI, stroke_width=3)
        bl_lbl = T("Baseline: 10", size=24, color=WHITE_UI, weight=BOLD).move_to(P.pt(2.6, 8.0))
        pk_lbl = T("Peak: 15", size=26, color=GREEN_FL, weight=BOLD).next_to(P.pt(5.0, 15.0), UP, buff=0.20)
        bx = P.pt(5.0, 10.0)[0] + 0.25
        y_lo = P.pt(5.0, 10.0)[1]
        y_hi = P.pt(5.0, 15.0)[1]
        bracket = VGroup(
            Line([bx, y_lo, 0], [bx, y_hi, 0], color=WHITE_UI, stroke_width=3.0),
            Line([bx - 0.12, y_lo, 0], [bx, y_lo, 0], color=WHITE_UI, stroke_width=3.0),
            Line([bx - 0.12, y_hi, 0], [bx, y_hi, 0], color=WHITE_UI, stroke_width=3.0),
        )
        f1 = M("(Peak − baseline)", size=24, color=WHITE_UI).move_to([4.05, 0.55, 0])
        f1_div = M("/ baseline", size=24, color=WHITE_UI).move_to([4.05, 0.12, 0])
        f2 = M("(15 − 10) / 10 = ?%", size=26, color=GOLD).move_to([4.05, -0.52, 0])
        return VGroup(w, curve, dot, bl_lbl, pk_lbl, bracket, f1, f1_div, f2)


# ── S09: College — Reveal ΔF/F₀ & sensor sensitivity caveat ──────────────────
class S09ColReveal(SpokenScene):
    def construct(self):
        w = build_col_plot_world(t_val=5.0, include_badge=True, normalized=False)
        P = w.P
        t_tr = ValueTracker(5.0)
        curve_raw = P.curve(trace_s07_raw, x0=0, x1=5.0, color=GREEN_FL, width=6)
        dot_raw = Dot(P.pt(5.0, 15.0), radius=0.11, color=GREEN_FL, stroke_color=WHITE_UI, stroke_width=3)
        bl_lbl = T("Baseline: 10", size=24, color=WHITE_UI, weight=BOLD).move_to(P.pt(2.6, 8.0))
        pk_lbl = T("Peak: 15", size=26, color=GREEN_FL, weight=BOLD).next_to(P.pt(5.0, 15.0), UP, buff=0.20)
        q = question_card("What percentage brighter?", y=-3.05, size=30, color=GOLD)

        self.add(w, curve_raw, dot_raw, bl_lbl, pk_lbl, q)

        # Math panel in upper-right spare margin inside plot (well away from axes & Peak: 15)
        self.at("15 minus 10", lead=0.0)
        m1 = M("15 − 10 = 5", size=28, color=WHITE_UI).move_to([4.05, 0.95, 0])
        self.play(FadeOut(q, run_time=0.3), FadeIn(m1), run_time=0.55)

        self.at("5 divided by 10")
        m2 = M("5 / 10 = 50%", size=28, color=GREEN_FL).move_to([4.05, 0.35, 0])
        self.play(FadeIn(m2), run_time=0.55)

        self.at("delta f over")
        m3 = T("ΔF/F₀", size=34, color=WHITE_UI, weight=BOLD).move_to([4.05, -0.35, 0])
        m4 = T("F₀ = baseline brightness", size=22, color=GRAY_NEUT).move_to([4.05, -0.92, 0])
        self.play(FadeIn(m3), FadeIn(m4), run_time=0.6)

        # Clear ENTIRE math panel before changing axis label
        self.at("0 means unchanged")
        self.play(FadeOut(VGroup(m1, m2, m3, m4, bl_lbl, pk_lbl, curve_raw, dot_raw), run_time=0.45))

        # New ΔF/F₀ (%) plot in exact same box
        P_norm = Plot(box=(-1.15, 5.75, -1.65, 2.05), xr=(0, 12), yr=(-40, 80),
                      xticks=[0, 4, 8, 12], yticks=[(-25, "-25"), (0, "0"), (50, "50")],
                      xlabel="time (s)", ylabel="ΔF/F₀ (%)", color=WHITE_UI, size=22, label_size=24)
        zero_line = DashedLine(P_norm.pt(0, 0), P_norm.pt(12, 0), color=WHITE_UI, stroke_width=2.0)
        zero_line.layout_ok = True
        self.play(FadeOut(P, run_time=0.25))
        self.play(FadeIn(P_norm), FadeIn(zero_line), run_time=0.35)

        # Single time cursor only; cell A brightness tracks ΔF/F₀ (including dimmer below 0%)
        w.stage_a.soma.clear_updaters()
        w.stage_a.soma.add_updater(lambda m: m.set_fill(
            _dff_fill_color(trace_s09_dff(t_tr.get_value())),
            opacity=_dff_opacity(trace_s09_dff(t_tr.get_value())),
        ))
        live_norm = P_norm.live_curve(trace_s09_dff, t_tr, color=GREEN_FL, width=6)
        dot_norm = P_norm.dot(lambda: t_tr.get_value(), lambda: trace_s09_dff(t_tr.get_value()),
                              color=GREEN_FL, ring=WHITE_UI, radius=0.11)
        self.add(live_norm, dot_norm)
        # Drop from 50% back to 0%
        self.play(t_tr.animate.set_value(8.0), run_time=1.35, rate_func=smooth)

        # "negative means dimmer"
        self.at("negative")
        neg_lbl = T("Negative = dimmer", size=24, color=WHITE_UI).move_to([3.95, 0.95, 0])
        self.play(t_tr.animate.set_value(11.2), FadeIn(neg_lbl), run_time=1.7, rate_func=smooth)

        # "Because sensors differ in sensitivity" — two small Sensor gauges in cleared space above curve
        self.at("because sensors differ")
        self.play(FadeOut(neg_lbl, run_time=0.3))
        s1_t = ValueTracker(0.05)
        g1 = make_ca_gauge([3.65, 0.98, 0], height=1.15, width=0.38, level_tracker=s1_t, label="Sensor 1")
        g1_tag = T("+50%", size=24, color=GREEN_FL, weight=BOLD).next_to(g1.frame, DOWN, buff=0.14)
        self.play(FadeIn(g1), FadeIn(g1_tag), run_time=0.35)
        self.play(s1_t.animate.set_value(0.35), run_time=0.95, rate_func=smooth)

        self.at("unequal calcium")
        s2_t = ValueTracker(0.05)
        g2 = make_ca_gauge([5.25, 0.98, 0], height=1.15, width=0.38, level_tracker=s2_t, label="Sensor 2")
        g2_tag = T("+50%", size=24, color=GREEN_FL, weight=BOLD).next_to(g2.frame, DOWN, buff=0.14)
        self.play(FadeIn(g2), FadeIn(g2_tag), run_time=0.35)
        self.play(s2_t.animate.set_value(0.92), run_time=0.95, rate_func=smooth)
        self.finish()


# ── S10: Graduate — Recording pipette + aligned Spikes & ΔF/F₀ tracks ────────
class S10GradRecord(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # starts on College so hop shows
        glow_tr = ValueTracker(10.0)
        stage_a = make_single_cell_stage(center=(-3.85, -0.35, 0), radius=1.08, glow_tracker=glow_tr)
        tag = scope_tag("schematic")
        # Pipette starts retracted and moves immediately on first words
        pip = make_pipette(stage_a.center_pt, stage_a.radius, approach_offset=0.95)
        pip_seated = make_pipette(stage_a.center_pt, stage_a.radius, approach_offset=0.0)

        self.add(badge, stage_a, pip, tag)

        # Hop to Graduate on "to test whether" + pipette moves in
        self.at("to test whether", lead=0.0)
        self.play(pip.animate.move_to(pip_seated.get_center()), run_time=1.0, rate_func=smooth)
        hop_badge(self, badge, 3)

        # "electrical tip"
        self.at("electrical tip")
        tip_lbl = T("Electrical tip", size=24, color=WHITE_UI).next_to(pip, DOWN, buff=0.16)
        self.play(FadeIn(tip_lbl), run_time=0.45)

        # Two vertically aligned tracks sharing one time axis
        p_spk = Plot(box=(-0.95, 5.75, 0.55, 1.95), xr=(0, 12), yr=(0, 1.4),
                     xticks=[], yticks=[], xlabel="", ylabel="Spikes", color=YELLOW_EL, size=22, label_size=24)
        p_fl = Plot(box=(-0.95, 5.75, -1.95, -0.15), xr=(0, 12), yr=(-22, 65),
                    xticks=[0, 4, 8, 12], yticks=[(0, "0"), (50, "50")],
                    xlabel="time (s)", ylabel="ΔF/F₀ (%)", color=GREEN_FL, size=22, label_size=24)
        z_line = DashedLine(p_fl.pt(0, 0), p_fl.pt(12, 0), color=WHITE_UI, stroke_width=2.0)
        z_line.layout_ok = True
        self.play(FadeIn(VGroup(p_spk, p_fl, z_line)), run_time=0.55)

        t_tr = ValueTracker(0.0)
        spike_times = (1.2, 4.4, 5.2)

        def _spk_curve():
            x1 = t_tr.get_value()
            m = VMobject(stroke_color=YELLOW_EL, stroke_width=3.5, fill_opacity=0)
            xs = np.linspace(0, max(x1, 0.05), max(12, int(240 * x1 / 12.0)))
            ys = np.zeros_like(xs)
            for st in spike_times:
                ys += np.exp(-((xs - st) ** 2) / (0.06 ** 2))
            pts = [p_spk.pt(x, min(y, 1.25)) for x, y in zip(xs, ys)]
            if len(pts) >= 2:
                m.set_points_as_corners(pts)
            return m

        live_spk = always_redraw(_spk_curve)
        live_fl = p_fl.live_curve(trace_s10_dff, t_tr, color=GREEN_FL, width=5)
        dot_fl = p_fl.dot(lambda: t_tr.get_value(), lambda: trace_s10_dff(t_tr.get_value()),
                          color=GREEN_FL, ring=WHITE_UI, radius=0.09)
        stage_a.soma.clear_updaters()
        stage_a.soma.add_updater(lambda m: m.set_fill(
            GREEN_FL, opacity=_cell_opacity(10.0 + trace_s10_dff(t_tr.get_value()) / 10.0, 10.0, 15.0, 0.16, 0.90)
        ))
        self.add(live_spk, live_fl, dot_fl)

        self.play(t_tr.animate.set_value(0.95), run_time=max(0.5, self.t_of("single spikes") - self.elapsed() - 0.15), rate_func=linear)

        self.at("single spikes")
        self.play(t_tr.animate.set_value(3.6), run_time=1.35, rate_func=linear)

        self.at("closely spaced")
        self.play(t_tr.animate.set_value(8.2), run_time=1.35, rate_func=linear)

        self.at("quiet periods")
        self.play(t_tr.animate.set_value(11.8), run_time=max(2.0, self.t_of("detectable brightness change") - self.elapsed() - 0.15), rate_func=linear)

        self.at("detectable brightness change")
        chk1 = T("✓", size=30, color=WHITE_UI, weight=BOLD).move_to(p_fl.pt(1.9, -9))
        chk2 = T("✓", size=30, color=WHITE_UI, weight=BOLD).move_to(p_fl.pt(5.6, -9))
        self.play(FadeIn(chk1), FadeIn(chk2), run_time=0.65)
        self.finish()


# ── S11: Graduate — Close spikes blend into one broad peak ────────────────────
class S11GradOverlap(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        glow_tr = ValueTracker(10.0)
        stage_a = make_single_cell_stage(center=(-3.85, 0.05, 0), radius=1.02, glow_tracker=glow_tr)
        pip = make_pipette(stage_a.center_pt, stage_a.radius, approach_offset=0.0)
        ca_tr = ValueTracker(0.08)
        ca_gauge = make_ca_gauge([-3.85, -2.18, 0], height=1.05, width=0.42, level_tracker=ca_tr,
                                 label="Calcium", label_pos="DOWN")
        tag = scope_tag("schematic")

        p_spk = Plot(box=(-0.95, 5.75, 0.55, 1.95), xr=(0, 8), yr=(0, 1.4),
                     xticks=[], yticks=[], xlabel="", ylabel="Spikes", color=YELLOW_EL, size=22, label_size=24)
        p_fl = Plot(box=(-0.95, 5.75, -1.95, -0.15), xr=(0, 8), yr=(-5, 70),
                    xticks=[0, 2, 4, 6, 8], yticks=[(0, "0"), (50, "50")],
                    xlabel="time (s)", ylabel="ΔF/F₀ (%)", color=GREEN_FL, size=22, label_size=24)
        z_line = DashedLine(p_fl.pt(0, 0), p_fl.pt(8, 0), color=WHITE_UI, stroke_width=2.0)
        z_line.layout_ok = True

        self.add(badge, stage_a, pip, ca_gauge, p_spk, p_fl, z_line, tag)

        t_tr = ValueTracker(0.0)
        spike_times = (1.2, 2.2)

        def _spk_curve():
            x1 = t_tr.get_value()
            m = VMobject(stroke_color=YELLOW_EL, stroke_width=4.0, fill_opacity=0)
            xs = np.linspace(0, max(x1, 0.05), max(12, int(220 * x1 / 8.0)))
            ys = np.zeros_like(xs)
            for st in spike_times:
                ys += np.exp(-((xs - st) ** 2) / (0.055 ** 2))
            pts = [p_spk.pt(x, min(y, 1.25)) for x, y in zip(xs, ys)]
            if len(pts) >= 2:
                m.set_points_as_corners(pts)
            return m

        def _ca_level(t):
            return 0.08 + 0.86 * min(1.0, 0.56 * (alpha_resp(t, 1.2, tau=1.15) + alpha_resp(t, 2.2, tau=1.15)))

        live_spk = always_redraw(_spk_curve)
        live_fl = p_fl.live_curve(trace_s11_dff, t_tr, color=GREEN_FL, width=6)
        dot_fl = p_fl.dot(lambda: t_tr.get_value(), lambda: trace_s11_dff(t_tr.get_value()),
                          color=GREEN_FL, ring=WHITE_UI, radius=0.10)
        stage_a.soma.clear_updaters()
        stage_a.soma.add_updater(lambda m: m.set_fill(
            GREEN_FL, opacity=_cell_opacity(10.0 + trace_s11_dff(t_tr.get_value()) / 10.0, 10.0, 15.0, 0.16, 0.90)
        ))
        ca_tr.add_updater(lambda m: m.set_value(_ca_level(t_tr.get_value())))
        self.add(ca_tr, live_spk, live_fl, dot_fl)

        # First spike rises and lingers
        self.at("calcium and the glow", lead=0.0)
        self.play(t_tr.animate.set_value(2.0), run_time=2.2, rate_func=linear)

        # Second spike hits while still elevated -> ONE rounded peak
        self.at("spikes close in time")
        self.play(t_tr.animate.set_value(7.6), run_time=3.0, rate_func=linear)

        # "spike count uncertain" — fade YELLOW track briefly, restore
        self.at("spike count uncertain")
        unc_lbl = T("1 peak: 1 or 2 spikes?", size=26, color=WHITE_UI).move_to([2.4, 2.35, 0])
        self.play(FadeOut(p_spk), FadeOut(live_spk), FadeIn(unc_lbl), run_time=0.55)
        self.wait(0.7)
        self.play(FadeIn(p_spk), FadeIn(live_spk), FadeOut(unc_lbl), run_time=0.45)
        self.finish()


# ── S12: Graduate — Failure modes: missed spike & rise without spike ──────────
class S12GradFailure(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        glow_tr = ValueTracker(10.0)
        stage_a = make_single_cell_stage(center=(-3.85, -0.35, 0), radius=1.10, glow_tracker=glow_tr)
        pip = make_pipette(stage_a.center_pt, stage_a.radius, approach_offset=0.0)
        tag = scope_tag("schematic")

        p_spk = Plot(box=(-0.95, 5.75, 0.55, 1.95), xr=(0, 8), yr=(0, 1.4),
                     xticks=[], yticks=[], xlabel="", ylabel="Spikes", color=YELLOW_EL, size=22, label_size=24)
        p_fl = Plot(box=(-0.95, 5.75, -1.95, -0.15), xr=(0, 8), yr=(-10, 60),
                    xticks=[0, 4, 8], yticks=[(0, "0"), (40, "40")],
                    xlabel="time (s)", ylabel="ΔF/F₀ (%)", color=GREEN_FL, size=22, label_size=24)
        z_line = DashedLine(p_fl.pt(0, 0), p_fl.pt(8, 0), color=WHITE_UI, stroke_width=2.0)
        z_line.layout_ok = True
        self.add(badge, stage_a, pip, p_spk, p_fl, z_line, tag)

        # Trial 1: isolated spike, flat 0% GREEN trace (tiny fixed-seed noise)
        rng = np.random.default_rng(12)
        t1 = ValueTracker(0.0)
        noise_pts = rng.normal(0.0, 0.8, size=100)

        def _t1_spk():
            x1 = t1.get_value()
            m = VMobject(stroke_color=YELLOW_EL, stroke_width=4.0, fill_opacity=0)
            xs = np.linspace(0, max(x1, 0.05), max(12, int(200 * x1 / 8.0)))
            ys = np.exp(-((xs - 2.6) ** 2) / (0.06 ** 2))
            pts = [p_spk.pt(x, min(y, 1.25)) for x, y in zip(xs, ys)]
            if len(pts) >= 2:
                m.set_points_as_corners(pts)
            return m

        def _t1_fl(x):
            idx = int(np.clip(x / 8.0 * 99, 0, 99))
            return float(noise_pts[idx])

        l1_spk = always_redraw(_t1_spk)
        l1_fl = p_fl.live_curve(_t1_fl, t1, color=GREEN_FL, width=5)
        d1_fl = p_fl.dot(lambda: t1.get_value(), lambda: _t1_fl(t1.get_value()),
                         color=GREEN_FL, ring=WHITE_UI, radius=0.09)
        self.add(l1_spk, l1_fl, d1_fl)

        self.at("a spike with no", lead=0.0)
        self.play(t1.animate.set_value(7.4), run_time=2.5, rate_func=linear)

        self.at("missed")
        miss_lbl = T("Missed spike", size=28, color=GOLD, weight=BOLD).move_to([2.4, 2.35, 0])
        self.play(FadeIn(miss_lbl), run_time=0.45)

        # Trial 2: reset, flat YELLOW track on axis baseline, internal calcium store with opening gate & pump
        self.at("a rise without")
        self.play(FadeOut(VGroup(miss_lbl, l1_spk, l1_fl, d1_fl), run_time=0.35))

        sc_st = stage_a.center_pt + np.array([0.0, 0.14, 0.0])
        store_bg = Circle(radius=0.38, stroke_width=0, fill_color="#2a1d14", fill_opacity=0.95).move_to(sc_st)
        store_wall = Arc(radius=0.38, start_angle=PI * 0.36, angle=PI * 1.68,
                         arc_center=sc_st, stroke_color=ORANGE_CA, stroke_width=3.0)
        # Gate door closing the gap at top-right (slides away on release)
        door_p0 = sc_st + np.array([np.cos(PI * 0.36), np.sin(PI * 0.36), 0.0]) * 0.38
        door_p1 = sc_st + np.array([np.cos(PI * 0.04), np.sin(PI * 0.04), 0.0]) * 0.38
        store_door = Line(door_p0, door_p1, color=ORANGE_CA, stroke_width=3.2)
        # Small pump marker on lower-right wall (dots return through it)
        pump_pos = sc_st + np.array([np.cos(-PI * 0.30), np.sin(-PI * 0.30), 0.0]) * 0.38
        pump_box = RoundedRectangle(corner_radius=0.04, width=0.18, height=0.12,
                                    stroke_color=WHITE_UI, stroke_width=1.8,
                                    fill_color=GRAY_NEUT, fill_opacity=0.95).move_to(pump_pos)
        pump_box.rotate(-PI * 0.30 + PI * 0.5)
        store_lbl_txt = T("Calcium\nstore", size=22, color=ORANGE_CA).move_to(stage_a.center_pt + np.array([0.0, -0.58, 0.0]))
        store_lbl_bg = RoundedRectangle(corner_radius=0.06, width=store_lbl_txt.width + 0.16,
                                        height=store_lbl_txt.height + 0.08, stroke_width=0,
                                        fill_color="#141923", fill_opacity=0.88).move_to(store_lbl_txt)
        store_lbl_bg.layout_ok = True
        store_lbl = VGroup(store_lbl_bg, store_lbl_txt)
        s_dots = VGroup(*[
            Dot(sc_st + np.array([dx, dy, 0]), radius=0.068, color=ORANGE_CA)
            for dx, dy in [(-0.14, 0.08), (0.04, 0.14), (0.14, -0.06)]
        ])
        store_grp = VGroup(store_bg, store_wall, store_door, pump_box, store_lbl, s_dots)
        self.play(FadeIn(store_grp), run_time=0.4)

        t2 = ValueTracker(0.20)
        fn_t2 = lambda t: 42.0 * alpha_resp(t, 1.8, tau=1.1)
        # Single flat YELLOW line directly on the axis baseline (y=0.0, no doubled line)
        l2_spk = p_spk.live_curve(lambda t: 0.0, t2, color=YELLOW_EL, width=4.5)
        l2_fl = p_fl.live_curve(fn_t2, t2, color=GREEN_FL, width=5)
        d2_fl = p_fl.dot(lambda: t2.get_value(), lambda: fn_t2(t2.get_value()),
                         color=GREEN_FL, ring=WHITE_UI, radius=0.09)
        stage_a.soma.clear_updaters()
        stage_a.soma.add_updater(lambda m: m.set_fill(
            GREEN_FL, opacity=_cell_opacity(10.0 + fn_t2(t2.get_value()) / 10.0, 10.0, 15.0, 0.16, 0.90)
        ))
        self.add(l2_spk, l2_fl, d2_fl)

        self.at("calcium released")
        rise_lbl = T("Rise without spike", size=28, color=ORANGE_CA, weight=BOLD).move_to([2.4, 2.35, 0])
        # Dots exit cleanly through the open top-right gate
        gate_mid = (door_p0 + door_p1) * 0.5
        out_pos = [
            stage_a.center_pt + np.array([0.46, 0.56, 0.0]),
            stage_a.center_pt + np.array([0.66, 0.34, 0.0]),
            stage_a.center_pt + np.array([0.70, 0.04, 0.0]),
        ]
        in_pos = [sc_st + np.array([dx, dy, 0]) for dx, dy in [(-0.14, 0.08), (0.04, 0.14), (0.14, -0.06)]]
        self.play(
            store_door.animate.shift((gate_mid - sc_st) * 0.55).set_stroke(opacity=0.0),
            run_time=0.25,
        )
        self.play(
            FadeIn(rise_lbl),
            t2.animate.set_value(3.4),
            *[d.animate.move_to(p) for d, p in zip(s_dots, out_pos)],
            run_time=1.65,
            rate_func=smooth,
        )
        # Return toward baseline as dots pass through the pump back into the store
        pump_entry = [pump_pos + np.array([0.14, -0.08, 0.0]) for _ in range(3)]
        self.play(
            t2.animate.set_value(5.6),
            *[d.animate.move_to(p) for d, p in zip(s_dots, pump_entry)],
            pump_box.animate.set_fill(WHITE_UI, opacity=0.95),
            run_time=0.8,
            rate_func=smooth,
        )
        self.play(
            t2.animate.set_value(7.6),
            *[d.animate.move_to(p) for d, p in zip(s_dots, in_pos)],
            pump_box.animate.set_fill(GRAY_NEUT, opacity=0.95),
            run_time=0.8,
            rate_func=smooth,
        )

        # Last sentence: replace live plot with "Conditions tested" frame of two thumbnails
        self.at("conditions tested")
        stage_a.soma.clear_updaters()
        self.play(FadeOut(VGroup(p_spk, p_fl, z_line, l2_spk, l2_fl, d2_fl, rise_lbl), run_time=0.35))
        ct_frame = RoundedRectangle(corner_radius=0.18, width=6.6, height=3.8,
                                    stroke_color=WHITE_UI, stroke_width=3.2,
                                    fill_color="#161b26", fill_opacity=0.95).move_to([2.4, -0.25, 0])
        ct_title = T("Conditions tested", size=28, color=WHITE_UI, weight=BOLD).next_to(ct_frame.get_top(), DOWN, buff=0.25)

        # Thumbnail 1: YELLOW spike strictly above, flat GREEN baseline strictly below
        th1_box = RoundedRectangle(corner_radius=0.10, width=2.7, height=2.1, stroke_color=GOLD,
                                   stroke_width=2.0, fill_color="#0c1018", fill_opacity=1.0)
        th1_lbl = T("Missed spike", size=22, color=GOLD).move_to(th1_box.get_center() + DOWN * 0.68)
        spk_ico = VGroup(
            Line([-0.9, 0.36, 0], [0.9, 0.36, 0], color=YELLOW_EL, stroke_width=2.6),
            Line([0.0, 0.36, 0], [0.0, 0.72, 0], color=YELLOW_EL, stroke_width=3.2),
            Line([-0.9, -0.18, 0], [0.9, -0.18, 0], color=GREEN_FL, stroke_width=2.8),
        ).move_to(th1_box.get_center() + UP * 0.22)
        th1 = VGroup(th1_box, th1_lbl, spk_ico).move_to([0.9, -0.60, 0])

        # Thumbnail 2: flat YELLOW strictly above, GREEN rises and falls back down strictly below
        th2_box = RoundedRectangle(corner_radius=0.10, width=2.7, height=2.1, stroke_color=ORANGE_CA,
                                   stroke_width=2.0, fill_color="#0c1018", fill_opacity=1.0)
        th2_lbl = T("Rise without spike", size=22, color=ORANGE_CA).move_to(th2_box.get_center() + DOWN * 0.68)
        xs_th = np.linspace(0.0, 7.6, 50)
        pts_th = [
            np.array([-0.9 + 1.8 * (x / 7.6), -0.18 + 0.36 * alpha_resp(x, 1.4, tau=1.0), 0.0])
            for x in xs_th
        ]
        gr_curve = VMobject(stroke_color=GREEN_FL, stroke_width=2.8, fill_opacity=0)
        gr_curve.set_points_as_corners(pts_th)
        fl_ico = VGroup(
            Line([-0.9, 0.36, 0], [0.9, 0.36, 0], color=YELLOW_EL, stroke_width=2.6),
            gr_curve,
        ).move_to(th2_box.get_center() + UP * 0.22)
        th2 = VGroup(th2_box, th2_lbl, fl_ico).move_to([3.9, -0.60, 0])
        self.play(FadeIn(VGroup(ct_frame, ct_title, th1, th2)), run_time=0.55)
        self.play(ct_frame.animate.set_stroke(width=5.5), rate_func=there_and_back, run_time=0.7)
        self.finish()


# ── S13: Graduate — Quick application icons beside dimmed dish ────────────────
class S13GradUnlocked(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        dish = make_dish(center=(-1.55, -0.35, 0), radius=2.25, with_light=True, with_objective=True, green_opacity=0.18)
        self.add(badge, dish, tag)

        ix, iy = 2.95, -0.22

        # Icon 1: Direction sensing — small objective shines BLUE light on one branching cell;
        # neutral GRAY stimulus bar moves past top branch away from cell center with external
        # high-contrast GRAY 'Stimulus motion' arrow outside the cell.
        obj1 = RoundedRectangle(corner_radius=0.05, width=0.62, height=0.26,
                                stroke_color=GRAY_NEUT, stroke_width=1.8,
                                fill_color="#2a3140", fill_opacity=1.0).move_to([ix, iy + 1.62, 0])
        lens1 = Polygon(
            [ix - 0.22, iy + 1.49, 0], [ix + 0.22, iy + 1.49, 0],
            [ix + 0.14, iy + 1.33, 0], [ix - 0.14, iy + 1.33, 0],
            stroke_color=BLUE_LIGHT, stroke_width=1.4,
            fill_color=BLUE_LIGHT, fill_opacity=0.28,
        )
        cone1 = Polygon(
            [ix - 0.14, iy + 1.33, 0], [ix + 0.14, iy + 1.33, 0],
            [ix + 0.96, iy + 0.24, 0], [ix - 0.96, iy + 0.24, 0],
            stroke_width=0,
            fill_color=BLUE_LIGHT, fill_opacity=0.14,
        )
        cone1.layout_ok = True
        cone1_sides = VGroup(
            Line([ix - 0.14, iy + 1.33, 0], [ix - 0.96, iy + 0.24, 0], color=BLUE_LIGHT, stroke_width=1.0, stroke_opacity=0.45),
            Line([ix + 0.14, iy + 1.33, 0], [ix + 0.96, iy + 0.24, 0], color=BLUE_LIGHT, stroke_width=1.0, stroke_opacity=0.45),
        )
        blue_disk = Circle(radius=1.08, stroke_color=BLUE_LIGHT, stroke_width=1.8, stroke_opacity=0.50,
                           fill_color=BLUE_LIGHT, fill_opacity=0.18).move_to([ix, iy, 0])
        blue_disk.layout_ok = True
        soma1 = Circle(radius=0.26, stroke_color=GRAY_NEUT, stroke_width=2.6,
                       fill_color="#1c2230", fill_opacity=1.0).move_to([ix - 0.56, iy - 0.14, 0])
        branch_top = Line(soma1.get_center() + np.array([0.19, 0.17, 0]), [ix + 0.46, iy + 0.42, 0],
                          color=GRAY_NEUT, stroke_width=4.8)
        branch_bot = Line(soma1.get_center() + np.array([0.19, -0.15, 0]), [ix + 0.40, iy - 0.58, 0],
                          color=GRAY_NEUT, stroke_width=4.8)
        tip_glow = Dot([ix + 0.46, iy + 0.42, 0], radius=0.12, color=GREEN_FL, fill_opacity=0.0)
        stim_bar = Rectangle(width=0.14, height=0.62, stroke_color=WHITE_UI, stroke_width=1.4,
                             fill_color=GRAY_NEUT, fill_opacity=0.90).move_to([ix - 0.18, iy + 0.42, 0])
        # External high-contrast GRAY arrow indicating stimulus motion away from cell center
        motion_arrow = Arrow([ix + 1.24, iy + 0.42, 0], [ix + 2.26, iy + 0.42, 0], buff=0.0,
                             color="#C2C8D4", stroke_width=4.2, max_tip_length_to_length_ratio=0.24)
        motion_lbl = T("Stimulus motion", size=22, color=WHITE_UI).move_to([ix + 2.12, iy + 0.98, 0])
        if motion_lbl.get_right()[0] > 6.20:
            dx = motion_lbl.get_right()[0] - 6.20
            motion_lbl.shift(LEFT * dx)
        ico1_lbl = T("Direction sensing", size=26, color=WHITE_UI, weight=BOLD).move_to([ix + 0.18, iy - 1.52, 0])
        ico1 = VGroup(cone1, cone1_sides, blue_disk, obj1, lens1, branch_top, branch_bot, soma1, tip_glow,
                      stim_bar, motion_arrow, motion_lbl, ico1_lbl)

        # Icon 2: Activity + wiring — small GRAY wiring network whose nodes light GREEN
        nodes = [np.array([ix + dx, iy + dy, 0]) for dx, dy in [(-0.85, 0.42), (0.0, 0.62), (0.82, 0.26), (-0.48, -0.45), (0.52, -0.48)]]
        edges = VGroup(*[
            Line(nodes[i], nodes[j], color=GRAY_NEUT, stroke_width=2.6)
            for i, j in [(0, 1), (1, 2), (0, 3), (3, 4), (1, 4), (2, 4)]
        ])
        n_dots = VGroup(*[
            Circle(radius=0.16, stroke_color=GRAY_NEUT, stroke_width=2.0,
                   fill_color="#232836", fill_opacity=1.0).move_to(p)
            for p in nodes
        ])
        ico2_lbl = T("Activity + wiring", size=26, color=WHITE_UI, weight=BOLD).move_to([ix, iy - 1.55, 0])
        ico2 = VGroup(edges, n_dots, ico2_lbl)

        # Gentle opening activity on dish before first icon
        dim_scrim = Circle(radius=2.36, stroke_width=0, fill_color="#0b0e14", fill_opacity=0.0).move_to([-1.55, -0.35, 0])
        dim_scrim.layout_ok = True
        self.add(dim_scrim)
        self.play(dish.cells[1].soma.animate.set_fill(GREEN_FL, opacity=0.72), run_time=0.65)

        # 1. Direction sensing
        self.at("directions")
        self.play(dim_scrim.animate.set_fill("#0b0e14", opacity=0.55), FadeIn(ico1, scale=0.90), run_time=0.35)
        self.play(
            stim_bar.animate.shift(RIGHT * 1.12),
            tip_glow.animate.set_fill(GREEN_FL, opacity=0.95),
            branch_top.animate.set_color(GREEN_FL),
            run_time=1.55,
            rate_func=smooth,
        )

        # 2. Activity + wiring (icon 1 leaves when icon 2 arrives)
        self.at("link")
        self.play(FadeOut(ico1, run_time=0.25), FadeIn(ico2, scale=0.85), run_time=0.35)
        self.play(
            n_dots[0].animate.set_fill(GREEN_FL, opacity=0.90),
            n_dots[1].animate.set_fill(GREEN_FL, opacity=0.85),
            n_dots[4].animate.set_fill(GREEN_FL, opacity=0.88),
            run_time=0.75,
        )
        self.play(
            n_dots[2].animate.set_fill(GREEN_FL, opacity=0.92),
            n_dots[3].animate.set_fill(GREEN_FL, opacity=0.82),
            run_time=0.6,
        )

        # Second icon leaves on "maps." and dish returns to full brightness before s14
        self.at("maps")
        self.play(FadeOut(ico2, run_time=0.28), dim_scrim.animate.set_fill("#0b0e14", opacity=0.0), run_time=0.45)
        self.finish()


# ── S14: Close — Full HopLadder + live culture dish ───────────────────────────
class S14Close(SpokenScene):
    def construct(self):
        # Dish stays large at right under its objective
        dish = make_dish(center=(3.60, -0.35, 0), radius=2.25, with_light=True, with_objective=True, green_opacity=0.16)
        tag = scope_tag("schematic")
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.85,
            y_bottom=-2.45,
            spacing=1.35,
            text_w=5.8,
            hex_h=0.72,
            level_size=22,
            title_size=24,
        )
        self.add(lad, dish, tag)

        # Asynchronous activity in two distinct cells throughout the closing sentence
        c0 = dish.cells[0].soma
        c1 = dish.cells[1].soma
        t_anim = ValueTracker(0.0)
        c0.add_updater(lambda m: m.set_fill(GREEN_FL, opacity=0.18 + 0.72 * max(0.0, np.sin(t_anim.get_value() * 1.9))))
        c1.add_updater(lambda m: m.set_fill(GREEN_FL, opacity=0.18 + 0.72 * max(0.0, np.sin(t_anim.get_value() * 1.9 - 1.7))))

        r0 = lad.fill(0, "Calcium controls the glow")
        r1 = lad.fill(1, "Sensors brighten when calcium binds")
        r2 = lad.fill(2, "Measure relative brightness changes")
        r3 = lad.fill(3, "Check glow against spikes")

        self.at("calcium", lead=0.0)
        self.play(FadeIn(r0, shift=RIGHT * 0.15), t_anim.animate.set_value(1.2), run_time=0.6)

        self.at("lets")
        self.play(FadeIn(r1, shift=RIGHT * 0.15), t_anim.animate.set_value(2.4), run_time=0.6)

        self.at("watch")
        self.play(FadeIn(r2, shift=RIGHT * 0.15), t_anim.animate.set_value(3.3), run_time=0.5)

        self.at("cells")
        self.play(FadeIn(r3, shift=RIGHT * 0.15), t_anim.animate.set_value(4.5), run_time=0.6)

        rest = max(0.3, self.narration_s - self.elapsed())
        self.play(t_anim.animate.set_value(4.5 + rest * 1.3), run_time=rest, rate_func=linear)
        c0.clear_updaters()
        c1.clear_updaters()
        self.finish()


# ── S15: Standard End Card ────────────────────────────────────────────────────
class S15End(EndCard):
    LINE = "Calcium imaging lets us watch many cells respond by tracking changes in their calcium."
