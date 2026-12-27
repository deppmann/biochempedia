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
    """Cell A raw camera units over t in [0, 10]: baseline 10, rise from 2.5 s, peak 15 at t=4."""
    if t <= 2.5:
        return 10.0
    if t <= 4.0:
        return 10.0 + 5.0 * _smoothstep((t - 2.5) / 1.5)
    return 15.0


def trace_s09_dff(t):
    """Normalized ΔF/F₀ (%) over t in [0, 12]: 0% -> +50% at t=4 -> 0% at t=7 -> -25% at t=10."""
    if t <= 4.0:
        return 100.0 * (trace_s07_raw(t) - 10.0) / 10.0
    if t <= 7.0:
        return 50.0 * (1.0 - _smoothstep((t - 4.0) / 3.0))
    if t <= 10.0:
        return -25.0 * _smoothstep((t - 7.0) / 3.0)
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
    """Two closely spaced spikes at t=1.0 and t=1.45 (0.45 s apart, closer than s10's 0.8 s) -> ONE rounded peak."""
    return 29.0 * (qalpha_resp(t, 1.0, tau=1.5) + qalpha_resp(t, 1.45, tau=1.5))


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


# ── Painted dish plate helpers (media/plate_dish.png) ────────────────────────
PLATE_PATH = "media/plate_dish.png"
_PLATE_CX, _PLATE_CY, _PLATE_R = 483.5, 470.5, 482.5

# Detected soma coordinates (px in original 1672x941 plate_dish.png)
PLATE_CELLS_PX = [
    (639, 490), (678, 307), (261, 171), (607, 154), (227, 573),
    (530, 350), (560, 670), (238, 382), (523, 553), (454, 158),
    (389, 414), (852, 585), (353, 250), (370, 617), (114, 500),
    (331, 808), (531, 823), (797, 449), (118, 318), (198, 732),
    (765, 694), (673, 756), (814, 277),
]


def _load_dish_rgba(out_px=720, add_noise=False, glows=None, seed=7):
    """Crop plate_dish.png to a circular RGBA dish with optional Gaussian GREEN glows & shot noise."""
    from PIL import Image
    img = Image.open(PLATE_PATH).convert("RGB")
    half = _PLATE_CY  # 470.5 keeps dish vertically unclipped
    x0 = int(round(_PLATE_CX - half))
    y0 = int(round(_PLATE_CY - half))
    side = int(round(2 * half))
    crop = img.crop((x0, y0, x0 + side, y0 + side)).resize((out_px, out_px), Image.BICUBIC)
    arr = np.asarray(crop, dtype=np.float32)

    scale = out_px / float(side)
    yy, xx = np.mgrid[0:out_px, 0:out_px]
    cxy = (out_px - 1) / 2.0
    dist = np.sqrt((xx - cxy) ** 2 + (yy - cxy) ** 2)
    r_px = out_px * 0.495

    if glows:
        for cell_idx, amp, sigma_frac in glows:
            px, py = PLATE_CELLS_PX[cell_idx]
            gx = (px - x0) * scale
            gy = (py - y0) * scale
            sig = max(2.0, sigma_frac * out_px)
            g = np.exp(-((xx - gx) ** 2 + (yy - gy) ** 2) / (2.0 * sig ** 2))
            # Soft green fluorescence + slight warm core at high brightness
            arr[:, :, 0] += amp * 74.0 * g + (amp ** 2) * 55.0 * g
            arr[:, :, 1] += amp * 218.0 * g + (amp ** 2) * 35.0 * g
            arr[:, :, 2] += amp * 112.0 * g

    if add_noise:
        rng = np.random.default_rng(seed)
        # Mild dark vignette near dish rim
        vig = np.clip(1.0 - 0.35 * ((dist / r_px) ** 4), 0.55, 1.0)
        arr *= vig[:, :, None]
        # Subtle camera shot noise (Poisson-like scaled by sqrt(intensity))
        noise_std = 2.6 + 0.16 * np.sqrt(np.clip(arr, 0.0, 255.0))
        arr += rng.normal(0.0, 1.0, arr.shape) * noise_std

    arr = np.clip(arr, 0.0, 255.0).astype(np.uint8)
    alpha = np.clip((r_px - dist) / 4.0, 0.0, 1.0) * 255.0
    rgba = np.dstack([arr, alpha.astype(np.uint8)])
    return rgba


def _make_glow_rgba(size=128, rgb=(74, 222, 128), peak_alpha=0.95):
    yy, xx = np.mgrid[0:size, 0:size]
    c = (size - 1) / 2.0
    r2 = ((xx - c) ** 2 + (yy - c) ** 2) / ((size * 0.48) ** 2)
    g = np.exp(-3.2 * r2)
    rgba = np.zeros((size, size, 4), dtype=np.uint8)
    rgba[:, :, 0] = rgb[0]
    rgba[:, :, 1] = rgb[1]
    rgba[:, :, 2] = rgb[2]
    rgba[:, :, 3] = np.clip(g * peak_alpha * 255.0, 0.0, 255.0).astype(np.uint8)
    return rgba


def plate_cell_pos(cell_idx, dish_center, dish_radius):
    """Map a detected cell index in plate_dish.png to Manim scene coordinates."""
    px, py = PLATE_CELLS_PX[cell_idx]
    nx = (px - _PLATE_CX) / _PLATE_CY
    ny = -(py - _PLATE_CY) / _PLATE_CY
    return np.array([dish_center[0] + nx * dish_radius, dish_center[1] + ny * dish_radius, 0.0])


def make_plate_dish(center=(-0.25, -0.25, 0), radius=2.75, with_light=False, with_objective=False,
                    dim_glow_alpha=0.0, out_px=720, glow_cells=None):
    """Circular painted dish from plate_dish.png with optional uniform BLUE light, objective, and Gaussian GREEN glows."""
    c = np.array(center, dtype=float)
    rgba = _load_dish_rgba(out_px=out_px, add_noise=False)
    dish_img = ImageMobject(rgba)
    dish_img.height = radius * 2.0
    dish_img.width = radius * 2.0
    dish_img.move_to(c)
    dish_img.layout_ok = True

    grp = Group(dish_img)
    light_disk = None
    if with_light:
        light_disk = Circle(radius=radius * 0.96, stroke_color=BLUE_LIGHT, stroke_width=2.6,
                            stroke_opacity=0.60, fill_color=BLUE_LIGHT, fill_opacity=0.14).move_to(c)
        light_disk.layout_ok = True
        grp.add(light_disk)

    glow_template = _make_glow_rgba(size=96, rgb=(74, 222, 128), peak_alpha=1.0)
    glow_map = {}
    if dim_glow_alpha > 0.0 or glow_cells:
        indices = glow_cells if glow_cells is not None else list(range(len(PLATE_CELLS_PX)))
        for ci in indices:
            gm = ImageMobject(glow_template.copy())
            gm.width = radius * 0.24
            gm.height = radius * 0.24
            gm.move_to(plate_cell_pos(ci, c, radius))
            gm.set_opacity(dim_glow_alpha)
            gm.layout_ok = True
            glow_map[ci] = gm
            grp.add(gm)

    objective = None
    if with_objective:
        obj_y = c[1] + radius + 0.36
        if obj_y > 3.12:
            obj_y = 3.12
        obj_body = RoundedRectangle(corner_radius=0.07, width=1.05, height=0.34,
                                    stroke_color=GRAY_NEUT, stroke_width=2.4,
                                    fill_color="#2a3140", fill_opacity=1.0).move_to([c[0], obj_y, 0])
        obj_lens = Polygon(
            [c[0] - 0.38, obj_y - 0.17, 0],
            [c[0] + 0.38, obj_y - 0.17, 0],
            [c[0] + 0.24, obj_y - 0.34, 0],
            [c[0] - 0.24, obj_y - 0.34, 0],
            stroke_color=BLUE_LIGHT, stroke_width=2.0, fill_color=BLUE_LIGHT, fill_opacity=0.35,
        )
        bl = Line([c[0] - 0.24, obj_y - 0.34, 0], [c[0] - radius * 0.72, c[1] + radius * 0.64, 0],
                  color=BLUE_LIGHT, stroke_width=1.8, stroke_opacity=0.52)
        br = Line([c[0] + 0.24, obj_y - 0.34, 0], [c[0] + radius * 0.72, c[1] + radius * 0.64, 0],
                  color=BLUE_LIGHT, stroke_width=1.8, stroke_opacity=0.52)
        bl.layout_ok = True
        br.layout_ok = True
        objective = VGroup(bl, br, obj_lens, obj_body)
        grp.add(objective)

    grp.dish_img = dish_img
    grp.light_disk = light_disk
    grp.glow_map = glow_map
    grp.objective = objective
    grp.dish_center = c
    grp.dish_radius = radius
    return grp


# ── S00: Hook (Grade 7 corner badge + painted dish) ───────────────────────────
class S00G7Hook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        dish_c = (-0.30, -0.22, 0.0)
        dish_r = 2.88
        dish = make_plate_dish(center=dish_c, radius=dish_r, with_light=False, with_objective=False, dim_glow_alpha=0.0)
        tag = scope_tag("schematic")
        self.add(dish, badge, tag)

        # Gentle continuous zoom on opening sentence
        self.play(dish.animate.scale(1.035), run_time=max(0.4, self.t_of("how do we turn") - 0.2), rate_func=linear)

        # Small YELLOW electrical pulse overlays along thin radiating paths of several cells
        self.at("how do we turn", lead=0.0)
        qmark = T("?", size=144, color=WHITE_UI, weight=BOLD).move_to([4.55, 0.10, 0])
        self.play(
            FadeIn(qmark, shift=UP * 0.18, run_time=0.55),
            dish.animate.scale(1.02),
            run_time=max(0.35, self.t_of("invisible messages") - self.elapsed() - 0.05),
            rate_func=linear,
        )

        # On 'invisible messages': briefly move small YELLOW electrical pulse overlays along thin processes
        self.at("invisible messages", lead=0.0)
        pulse_paths = [
            (10, 5), (5, 0), (1, 22), (7, 12), (8, 6), (13, 4),
        ]
        pulses = VGroup()
        anims = []
        for c_src, c_dst in pulse_paths:
            p0 = plate_cell_pos(c_src, dish_c, dish_r * 1.055)
            p1 = plate_cell_pos(c_dst, dish_c, dish_r * 1.055)
            mid = (p0 + p1) * 0.5 + np.array([0.0, 0.12, 0.0])
            path = CubicBezier(p0, (p0 + mid) * 0.5, (mid + p1) * 0.5, p1)
            dot = Dot(p0, radius=0.075, color=YELLOW_EL)
            dot.layout_ok = True
            pulses.add(dot)
            anims.append(MoveAlongPath(dot, path, run_time=0.85, rate_func=linear))
        self.add(pulses)
        self.play(*anims, dish.animate.scale(1.015), run_time=0.85, rate_func=linear)

        # Remove YELLOW overlays on the end of the question as gentle zoom continues
        self.play(FadeOut(pulses, run_time=0.3), dish.animate.scale(1.02), run_time=max(0.35, self.narration_s - self.elapsed()), rate_func=linear)
        self.finish()


# ── S01: Standard Title Card ──────────────────────────────────────────────────
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Calcium Imaging, Reading the Glow"


# ── S02: Grade 7 — Dimmer switch analogy (painted dish + zoom into chosen cell) ──
class S02G7Dimmer(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        dish_c = (-0.30, -0.22, 0.0)
        dish_r = 2.88
        dish = make_plate_dish(
            center=dish_c, radius=dish_r,
            with_light=True, with_objective=True,
            dim_glow_alpha=0.22,
        )
        tag = scope_tag("schematic")

        # Existing ORANGE calcium dots already sit in the medium around the cells (fixed seed)
        rng = np.random.default_rng(7)
        chosen_idx = 10  # left-center cell
        chosen_pt = plate_cell_pos(chosen_idx, dish_c, dish_r)
        ca_dots = VGroup()
        for ci in (0, 1, 5, 7, 8, 12, 13):
            cp = plate_cell_pos(ci, dish_c, dish_r)
            for _ in range(2):
                ang = rng.uniform(0, TAU)
                d = Dot(cp + np.array([np.cos(ang), np.sin(ang), 0.0]) * rng.uniform(0.32, 0.56),
                        radius=0.062, color=ORANGE_CA)
                d.layout_ok = True
                ca_dots.add(d)
        for _ in range(8):
            r = rng.uniform(0.7, dish_r * 0.84)
            ang = rng.uniform(0, TAU)
            p = np.array(dish_c) + np.array([np.cos(ang), np.sin(ang), 0.0]) * r
            d = Dot(p, radius=0.058, color=ORANGE_CA)
            d.layout_ok = True
            ca_dots.add(d)

        self.add(dish, ca_dots, badge, tag)

        # Beat 1: "A marker inside the cells glows under microscope light."
        self.at("marker inside", lead=0.0)
        # Subtle pulse of baseline GREEN glows inside the lit field (blue illumination stays constant)
        self.play(
            *[gm.animate.set_opacity(0.34) for gm in dish.glow_map.values()],
            run_time=1.4,
            rate_func=smooth,
        )
        self.play(
            *[gm.animate.set_opacity(0.24) for gm in dish.glow_map.values()],
            run_time=max(0.5, self.t_of("more calcium inside a cell") - self.elapsed() - 0.1),
            rate_func=smooth,
        )

        # Beat 2: "More calcium inside a cell turns up its glow"
        # Smoothly zoom in on the chosen left-center cell until it fills ~half the frame height
        self.at("more calcium inside a cell", lead=0.0)
        zoom_c = np.array([-1.35, -0.25, 0.0])
        zoom_r = 1.65  # diameter 3.3 -> ~42-48% frame height

        # Phone-readable chosen cell with soft Gaussian GREEN glow inside boundary + lit background halo
        light_halo = Circle(radius=zoom_r + 0.55, stroke_color=BLUE_LIGHT, stroke_width=2.2,
                            stroke_opacity=0.45, fill_color=BLUE_LIGHT, fill_opacity=0.14).move_to(zoom_c)
        light_halo.layout_ok = True
        z_procs = VGroup()
        for ang in (0.55, 2.20, 3.65, 5.15):
            p0 = zoom_c + np.array([np.cos(ang), np.sin(ang), 0.0]) * zoom_r
            p1 = zoom_c + np.array([np.cos(ang + 0.12), np.sin(ang + 0.12), 0.0]) * (zoom_r + 0.65)
            z_procs.add(Line(p0, p1, color=GRAY_NEUT, stroke_width=4.0))
        z_glow = ImageMobject(_make_glow_rgba(size=160, rgb=(74, 222, 128), peak_alpha=0.95))
        z_glow.width = zoom_r * 1.95
        z_glow.height = zoom_r * 1.95
        z_glow.move_to(zoom_c)
        z_glow.set_opacity(0.24)
        z_glow.layout_ok = True
        z_soma = Circle(radius=zoom_r, stroke_color=WHITE_UI, stroke_width=3.6,
                        fill_color=GREEN_FL, fill_opacity=0.12).move_to(zoom_c)
        z_cell = Group(light_halo, z_procs, z_glow, z_soma)

        # Existing ORANGE calcium dots positioned outside chosen cell boundary
        dot_angles = [2.4, 1.75, 0.95, -0.55, -2.35]
        z_dots_out = [zoom_c + np.array([np.cos(a), np.sin(a), 0.0]) * (zoom_r + 0.42) for a in dot_angles]
        z_dots_in = [
            zoom_c + np.array([-0.72, 0.35, 0.0]),
            zoom_c + np.array([-0.12, 0.72, 0.0]),
            zoom_c + np.array([0.62, 0.32, 0.0]),
            zoom_c + np.array([0.48, -0.55, 0.0]),
            zoom_c + np.array([-0.52, -0.52, 0.0]),
        ]
        z_dots = VGroup(*[Dot(p, radius=0.11, color=ORANGE_CA) for p in z_dots_out])
        for d in z_dots:
            d.layout_ok = True

        # Transition smoothly from wide painted dish to zoomed chosen cell
        self.play(
            FadeOut(VGroup(ca_dots), run_time=0.45),
            FadeOut(dish, run_time=0.55),
            FadeIn(z_cell, scale=0.42, run_time=0.75),
            FadeIn(z_dots, scale=0.65, run_time=0.75),
            run_time=0.8,
            rate_func=smooth,
        )

        # Existing ORANGE dots travel visibly across chosen cell's boundary into its interior;
        # GREEN glow brightens smoothly in step
        self.play(
            *[d.animate.move_to(tgt) for d, tgt in zip(z_dots, z_dots_in)],
            z_glow.animate.set_opacity(0.92),
            z_soma.animate.set_fill(GREEN_FL, opacity=0.38),
            run_time=1.8,
            rate_func=smooth,
        )

        # Beat 3: "like a dimmer switch" — compact neutral GRAY inset in right third (NO green inside)
        self.at("like a dimmer switch", lead=0.0)
        inset_box = RoundedRectangle(corner_radius=0.14, width=3.15, height=3.10,
                                     stroke_color=GRAY_NEUT, stroke_width=2.6,
                                     fill_color="#181c26", fill_opacity=0.96).move_to([4.15, -0.25, 0])
        inset_lbl = T("Dimmer switch", size=26, color=WHITE_UI, weight=BOLD).move_to([4.15, 0.88, 0])
        lamp = Circle(radius=0.44, stroke_color=WHITE_UI, stroke_width=2.6,
                      fill_color=GRAY_NEUT, fill_opacity=0.16).move_to([4.15, 0.08, 0])
        dial_bg = Circle(radius=0.34, stroke_color=GRAY_NEUT, stroke_width=3.0,
                         fill_color="#232836", fill_opacity=1.0).move_to([4.15, -1.05, 0])
        knob_line = Line(dial_bg.get_center(), dial_bg.get_center() + LEFT * 0.27,
                         color=WHITE_UI, stroke_width=4.5)
        dimmer_inset = VGroup(inset_box, inset_lbl, lamp, dial_bg, knob_line)
        self.play(FadeIn(dimmer_inset, shift=LEFT * 0.25), run_time=0.35)
        self.play(
            Rotate(knob_line, angle=-2.2, about_point=dial_bg.get_center()),
            lamp.animate.set_fill(WHITE_UI, opacity=0.88),
            run_time=0.85,
            rate_func=smooth,
        )

        # Right after "switch": remove the inset and return the cell to rest (dots out, dim glow)
        self.play(
            FadeOut(dimmer_inset),
            *[d.animate.move_to(tgt) for d, tgt in zip(z_dots, z_dots_out)],
            z_glow.animate.set_opacity(0.24),
            z_soma.animate.set_fill(GREEN_FL, opacity=0.12),
            run_time=0.6,
            rate_func=smooth,
        )

        # Gauge appears at 'Resting' before "A signal"
        g_tracker = ValueTracker(0.10)
        gauge = make_ca_gauge(center=[3.65, -0.35, 0], height=2.55, width=0.58,
                              level_tracker=g_tracker, label="Calcium inside\nthe cell")
        lbl_rest = T("Resting", size=24, color=WHITE_UI).next_to(gauge.frame, RIGHT, buff=0.18).align_to(gauge.frame, DOWN)
        lbl_10x = T("~10× resting", size=24, color=ORANGE_CA, weight=BOLD).next_to(gauge.frame, RIGHT, buff=0.18).align_to(gauge.frame, UP)
        self.play(FadeIn(VGroup(gauge, lbl_rest)), run_time=0.35)

        # Beat 4: "raise that calcium about ten times higher": dots enter, glow brightens, gauge rises together
        self.at("raise that calcium", lead=0.0)
        self.play(
            *[d.animate.move_to(tgt) for d, tgt in zip(z_dots, z_dots_in)],
            z_glow.animate.set_opacity(0.92),
            z_soma.animate.set_fill(GREEN_FL, opacity=0.38),
            g_tracker.animate.set_value(0.96),
            FadeIn(lbl_10x),
            run_time=1.8,
            rate_func=smooth,
        )

        # As sentence ends: ORANGE dots leave cell interior across boundary, gauge falls back, cell dims
        self.play(
            *[d.animate.move_to(tgt) for d, tgt in zip(z_dots, z_dots_out)],
            z_glow.animate.set_opacity(0.24),
            z_soma.animate.set_fill(GREEN_FL, opacity=0.12),
            g_tracker.animate.set_value(0.10),
            FadeOut(lbl_10x),
            run_time=max(0.85, self.narration_s - self.elapsed()),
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


# ── S04: High school — Clean side-by-side sensor badge & fluorescence ────────
class S04HsSensor(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        lx, rx, cy = -2.85, 2.05, -0.55

        def _make_obj_and_arrow(cx):
            obj = RoundedRectangle(corner_radius=0.07, width=1.12, height=0.38,
                                   stroke_color=GRAY_NEUT, stroke_width=2.4,
                                   fill_color="#2a3140", fill_opacity=1.0).move_to([cx, 1.85, 0])
            lens = Polygon(
                [cx - 0.38, 1.66, 0], [cx + 0.38, 1.66, 0],
                [cx + 0.24, 1.48, 0], [cx - 0.24, 1.48, 0],
                stroke_color=BLUE_LIGHT, stroke_width=2.0, fill_color=BLUE_LIGHT, fill_opacity=0.35,
            )
            arr = Arrow([cx, 1.48, 0], [cx, 0.48, 0], buff=0.0,
                        color=BLUE_LIGHT, stroke_width=7.5, max_tip_length_to_length_ratio=0.22)
            return VGroup(obj, lens, arr)

        # LEFT: "No calcium" — dim muted-GREEN central disk, identical blue arrow
        l_obj = _make_obj_and_arrow(lx)
        l_badge = RoundedRectangle(corner_radius=0.45, width=2.15, height=1.72,
                                   stroke_color=GREEN_FL, stroke_width=4.0, stroke_opacity=0.55,
                                   fill_color="#162920", fill_opacity=0.95).move_to([lx, cy, 0])
        l_disk = Circle(radius=0.50, stroke_color=GREEN_FL, stroke_width=2.8, stroke_opacity=0.45,
                        fill_color="#2d6e47", fill_opacity=0.50).move_to([lx, cy, 0])
        l_lbl = T("No calcium", size=28, color=WHITE_UI, weight=BOLD).move_to([lx, -2.10, 0])

        # RIGHT: "Calcium bound" — identical starting badge, identical blue arrow
        r_obj = _make_obj_and_arrow(rx)
        r_badge = RoundedRectangle(corner_radius=0.45, width=2.15, height=1.72,
                                   stroke_color=GREEN_FL, stroke_width=4.0, stroke_opacity=0.55,
                                   fill_color="#162920", fill_opacity=0.95).move_to([rx, cy, 0])
        r_badge_tight = RoundedRectangle(corner_radius=0.30, width=1.84, height=1.94,
                                         stroke_color=GREEN_FL, stroke_width=5.0, stroke_opacity=0.95,
                                         fill_color="#1a3d29", fill_opacity=0.95).move_to([rx, cy, 0])
        r_halo = ImageMobject(_make_glow_rgba(size=180, rgb=(74, 222, 128), peak_alpha=0.95))
        r_halo.width = 2.65
        r_halo.height = 2.65
        r_halo.move_to([rx, cy, 0])
        r_halo.set_opacity(0.0)
        r_halo.layout_ok = True
        r_disk = Circle(radius=0.50, stroke_color=GREEN_FL, stroke_width=2.8, stroke_opacity=0.45,
                        fill_color="#2d6e47", fill_opacity=0.50).move_to([rx, cy, 0])
        r_lbl = T("Calcium bound", size=28, color=WHITE_UI, weight=BOLD).move_to([rx, -2.10, 0])

        # One large ORANGE calcium dot moving from outside to dock cleanly at the right edge
        ca_dot = Dot([rx + 2.35, cy + 0.55, 0], radius=0.22, color=ORANGE_CA,
                     stroke_color=WHITE_UI, stroke_width=2.2)
        ca_dot.layout_ok = True
        ca_dock = np.array([rx + 1.14, cy, 0.0])

        self.add(r_halo, l_obj, l_badge, l_disk, l_lbl, r_obj, r_badge, r_disk, r_lbl, ca_dot)

        # "When calcium attaches" — dot travels unobstructed and docks at badge edge
        self.at("when calcium attaches", lead=0.0)
        self.play(ca_dot.animate.move_to(ca_dock), run_time=1.35, rate_func=smooth)

        # "changes shape" — sensor badge smoothly shifts outline as calcium docks
        self.at("changes shape", lead=0.0)
        self.play(
            Transform(r_badge, r_badge_tight),
            ca_dot.animate.move_to([rx + 0.98, cy, 0.0]),
            run_time=1.1,
            rate_func=smooth,
        )

        # "glows brighter" — central disk lights up vivid GREEN with soft glowing halo
        self.at("glows brighter", lead=0.0)
        self.play(
            r_disk.animate.set_fill(GREEN_FL, opacity=0.98).set_stroke(WHITE_UI, width=3.0, opacity=0.9),
            r_halo.animate.set_opacity(0.88),
            run_time=1.0,
            rate_func=smooth,
        )

        # "same microscope light" — simultaneous pulse down BOTH identical BLUE arrows
        self.at("same microscope light", lead=0.0)
        p_l = Line(l_obj[2].get_start(), l_obj[2].get_end(), color=WHITE_UI, stroke_width=4.0)
        p_r = Line(r_obj[2].get_start(), r_obj[2].get_end(), color=WHITE_UI, stroke_width=4.0)
        self.play(
            ShowPassingFlash(p_l, time_width=0.55),
            ShowPassingFlash(p_r, time_width=0.55),
            run_time=0.85,
        )

        # "That glow is called fluorescence." — large WHITE label beside the bright GREEN halo
        self.at("that glow is called fluorescence", lead=0.0)
        fl_lbl = T("Fluorescence", size=30, color=WHITE_UI, weight=BOLD).move_to([4.78, cy + 0.62, 0])
        if fl_lbl.get_right()[0] > 6.20:
            fl_lbl.shift(LEFT * (fl_lbl.get_right()[0] - 6.20))
        self.play(
            FadeIn(fl_lbl, shift=LEFT * 0.15),
            r_halo.animate.set_opacity(1.0),
            run_time=0.85,
            rate_func=smooth,
        )
        self.finish()


# ── S06: College — 3 dish snapshots -> 7-row noisy trace stack -> cell A ──────
class S06ColTrace(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # starts on High school so hop shows on Beat 2
        tag = scope_tag("Schematic recording").move_to([4.95, -3.38, 0])
        self.add(badge, tag)

        # Seven distinct well-spaced cells (A..G) using exact plate_dish.png soma coordinates
        # (cell_idx, label_or_None)
        roi_specs = [
            (10, "A"),  # A: peaks at 4 s
            (9,  "B"),  # B: quiet
            (1,  "C"),  # C: peaks ~2.5 s, moderate at 4 s, baseline at 8 s
            (13, "D"),  # D: quiet
            (7,  "E"),  # E: quiet
            (0,  "F"),  # F: peaks at 8 s
            (6,  "G"),  # G: quiet
        ]

        def _make_snapshot(cx, cy, size, glows, time_label):
            rgba = _load_dish_rgba(out_px=520, add_noise=True, glows=glows, seed=100 + int(cx * 10))
            img = ImageMobject(rgba)
            img.width = size
            img.height = size
            img.move_to([cx, cy, 0])
            img.layout_ok = True
            frame = Square(side_length=size, stroke_color=GRAY_NEUT, stroke_width=2.0,
                           fill_opacity=0.0).move_to([cx, cy, 0])
            frame.layout_ok = True
            r_dish = size * 0.5
            grp = Group(img, frame)
            for ci, lbl in roi_specs:
                pos = plate_cell_pos(ci, (cx, cy, 0), r_dish)
                ring = Circle(radius=size * 0.058, stroke_color=WHITE_UI, stroke_width=2.4,
                              fill_opacity=0.0).move_to(pos)
                ring.layout_ok = True
                grp.add(ring)
                if lbl in ("A", "C", "F"):
                    side = RIGHT if lbl == "F" else UP
                    lt = T(lbl, size=24, color=WHITE_UI, weight=BOLD).next_to(ring, side, buff=0.07)
                    grp.add(lt)
            tl = T(time_label, size=30, color=WHITE_UI, weight=BOLD).move_to([cx, cy - size / 2 - 0.38, 0])
            grp.add(tl)
            return grp

        # Beat 1: three side-by-side square dish snapshots alone across the frame
        snap_size = 3.55
        snap_y = -0.22
        glows_0 = [(ci, 0.14, 0.032) for ci, _ in roi_specs]
        glows_4 = [
            (10, 0.96, 0.044),  # A bright peak
            (9,  0.14, 0.032),
            (1,  0.54, 0.038),  # C moderate (decaying)
            (13, 0.14, 0.032),
            (7,  0.14, 0.032),
            (0,  0.14, 0.032),  # F dim
            (6,  0.14, 0.032),
        ]
        glows_8 = [
            (10, 0.15, 0.032),  # A back to baseline
            (9,  0.14, 0.032),
            (1,  0.14, 0.032),  # C back to baseline
            (13, 0.14, 0.032),
            (7,  0.14, 0.032),
            (0,  0.96, 0.044),  # F bright peak
            (6,  0.14, 0.032),
        ]
        s0 = _make_snapshot(-4.05, snap_y, snap_size, glows_0, "0 s")
        s4 = _make_snapshot(0.0,   snap_y, snap_size, glows_4, "4 s")
        s8 = _make_snapshot(4.05,  snap_y, snap_size, glows_8, "8 s")

        # Show 0 s snapshot immediately (no blank screen) and hop badge to College at scene start
        self.add(s0)
        hop_badge(self, badge, 2)

        self.at("zero", lead=0.0)
        self.play(s0.animate.scale(1.03), rate_func=there_and_back, run_time=0.35)

        self.at("four", lead=0.0)
        self.play(FadeIn(s4, scale=0.96), run_time=0.35)

        self.at("eight", lead=0.0)
        self.play(FadeIn(s8, scale=0.96), run_time=0.35)

        # Hold briefly while "seconds as cells light up" plays, then clear ALL three snapshots completely
        wait_b2 = max(0.35, self.t_of("measure brightness inside") - self.elapsed() - 0.35)
        self.wait(wait_b2)
        self.play(FadeOut(Group(s0, s4, s8), run_time=0.35))

        # Beat 2: Full-frame stack of 7 noisy GREEN traces (badge is already College)
        self.at("measure brightness inside", lead=0.0)

        x_left, x_right = -4.25, 5.25
        y_top, y_bot = 1.25, -1.92
        row_ys = np.linspace(y_top, y_bot, 7)
        row_names = ["A", "B", "C", "D", "E", "F", "G"]
        # Slightly different resting baselines for each row
        base_offsets = [0.00, 0.05, -0.04, 0.03, -0.04, 0.00, -0.03]

        rng = np.random.default_rng(42)
        ts = np.linspace(0.0, 8.0, 180)
        row_traces = []
        for idx, name in enumerate(row_names):
            noise = rng.normal(0.0, 0.022, size=len(ts))
            sig = np.zeros_like(ts)
            if name == "A":
                # Flat until ~2.5 s, fast rise to peak at 4 s, slow decay near baseline by ~7.5 s
                for k, t in enumerate(ts):
                    if t >= 2.5:
                        sig[k] = 0.38 * alpha_resp(t, 2.5, tau=1.5)
            elif name == "C":
                # Rises from baseline at 0 s to peak near 2.5 s, partially elevated at 4 s, baseline by 8 s
                for k, t in enumerate(ts):
                    sig[k] = 0.32 * alpha_resp(t, 0.25, tau=1.8)
            elif name == "F":
                # Flat until 6 s, fast rise to peak at 8 s (kept cleanly below row E)
                for k, t in enumerate(ts):
                    if t >= 6.0:
                        sig[k] = 0.30 * alpha_resp(t, 6.0, tau=1.9)
            row_traces.append(base_offsets[idx] + sig + noise)

        # Shared axes (NO vertical dashed drop lines, NO unspoken numeric y-ticks)
        axis_x = Line([x_left, y_bot - 0.36, 0], [x_right, y_bot - 0.36, 0], color=WHITE_UI, stroke_width=2.4)
        axis_y = Line([x_left, y_bot - 0.36, 0], [x_left, y_top + 0.38, 0], color=WHITE_UI, stroke_width=2.4)
        x_lbl = T("Time (s)", size=24, color=WHITE_UI).move_to([(x_left + x_right) / 2.0, y_bot - 0.96, 0])
        y_lbl = T("Brightness (camera units)", size=23, color=WHITE_UI).rotate(PI / 2).move_to([x_left - 1.15, (y_top + y_bot) / 2.0, 0])
        x_ticks = VGroup()
        for tv in (0, 4, 8):
            tx = x_left + (tv / 8.0) * (x_right - x_left)
            tk = Line([tx, y_bot - 0.36, 0], [tx, y_bot - 0.48, 0], color=WHITE_UI, stroke_width=2.2)
            tl = T(str(tv), size=22, color=WHITE_UI).move_to([tx, y_bot - 0.68, 0])
            x_ticks.add(tk, tl)

        row_lbls = VGroup(*[
            T(name, size=24, color=WHITE_UI, weight=BOLD).move_to([x_left - 0.38, row_ys[i], 0])
            for i, name in enumerate(row_names)
        ])

        stack_axes = VGroup(axis_x, axis_y, x_lbl, y_lbl, x_ticks, row_lbls)
        self.play(FadeIn(stack_axes, shift=RIGHT * 0.25), run_time=0.45)

        t_stack = ValueTracker(0.15)
        trace_mobs = []
        for idx, ys in enumerate(row_traces):
            def _make_fn(i=idx, arr=ys):
                def _curve():
                    t_max = t_stack.get_value()
                    n = max(2, int(len(ts) * t_max / 8.0))
                    pts = [
                        np.array([x_left + (ts[k] / 8.0) * (x_right - x_left), row_ys[i] + arr[k], 0.0])
                        for k in range(n)
                    ]
                    m = VMobject(stroke_color=GREEN_FL, stroke_width=2.8, fill_opacity=0)
                    m.set_points_as_corners(pts)
                    m.layout_ok = True
                    return m
                return _curve
            tm = always_redraw(_make_fn())
            trace_mobs.append(tm)
            self.add(tm)

        self.play(
            t_stack.animate.set_value(8.0),
            run_time=max(1.2, self.t_of("a bump means") - self.elapsed() - 0.1),
            rate_func=linear,
        )

        # Freeze traces into static VMobjects so we can highlight peaks and quiet rows cleanly
        static_traces = []
        for idx, (tm, ys) in enumerate(zip(trace_mobs, row_traces)):
            self.remove(tm)
            pts = [
                np.array([x_left + (ts[k] / 8.0) * (x_right - x_left), row_ys[idx] + ys[k], 0.0])
                for k in range(len(ts))
            ]
            st = VMobject(stroke_color=GREEN_FL, stroke_width=2.8, fill_opacity=0)
            st.set_points_as_corners(pts)
            st.layout_ok = True
            static_traces.append(st)
            self.add(st)

        # "A bump means a cell responded"
        self.at("a bump means", lead=0.0)
        resp_lbl = T("Responded", size=24, color=WHITE_UI, weight=BOLD).move_to(
            [x_left + (4.55 / 8.0) * (x_right - x_left), row_ys[0] + 0.72, 0]
        )
        self.play(
            static_traces[0].animate.set_stroke(GREEN_FL, width=4.4),
            static_traces[2].animate.set_stroke(GREEN_FL, width=4.4),
            static_traces[5].animate.set_stroke(GREEN_FL, width=4.4),
            FadeIn(resp_lbl),
            run_time=0.65,
        )

        # "flat means no change seen"
        self.at("flat means no change", lead=0.0)
        quiet_lbl = T("No change", size=24, color=WHITE_UI, weight=BOLD).move_to(
            [x_left + (6.45 / 8.0) * (x_right - x_left), row_ys[1] + 0.24, 0]
        )
        self.play(
            static_traces[1].animate.set_stroke(color=WHITE_UI, width=3.4, opacity=0.75),
            static_traces[3].animate.set_stroke(color=WHITE_UI, width=3.4, opacity=0.75),
            static_traces[4].animate.set_stroke(color=WHITE_UI, width=3.4, opacity=0.75),
            static_traces[6].animate.set_stroke(color=WHITE_UI, width=3.4, opacity=0.75),
            FadeIn(quiet_lbl),
            run_time=0.65,
        )

        # Beat 3: "Zoom into cell A: it starts at ten camera units, its baseline."
        self.at("zoom into cell a", lead=0.0)
        self.play(
            FadeOut(VGroup(stack_axes, resp_lbl, quiet_lbl, *static_traces), run_time=0.45),
        )

        # Exact single-cell measurement layout used by s07_col_predict (code-drawn cell A)
        glow_tr = ValueTracker(10.0)
        stage_a = make_single_cell_stage(center=(-4.15, -0.35, 0), radius=1.18, glow_tracker=glow_tr)
        stage_lbl = T("Cell A", size=28, color=WHITE_UI, weight=BOLD).next_to(stage_a.soma, DOWN, buff=0.35)
        P2 = Plot(box=(-1.15, 5.75, -1.65, 2.05), xr=(0, 12), yr=(0, 18),
                  xticks=[0, 4, 8, 12], yticks=[(0, "0"), (10, "10"), (15, "15")],
                  xlabel="Time (s)", ylabel="Brightness (camera units)", color=WHITE_UI, size=22, label_size=24)
        t2 = ValueTracker(0.20)
        base_line = P2.live_curve(lambda t: 10.0, t2, color=GREEN_FL, width=6)
        base_dot = P2.dot(lambda: t2.get_value(), lambda: 10.0, color=GREEN_FL, ring=WHITE_UI, radius=0.10)
        self.play(FadeIn(Group(stage_a, stage_lbl, P2)), run_time=0.45)
        self.add(base_line, base_dot)
        self.play(t2.animate.set_value(2.0), run_time=max(0.5, self.t_of("ten camera units") - self.elapsed() - 0.1), rate_func=linear)

        # "ten camera units, its baseline."
        self.at("ten camera units", lead=0.0)
        bl_dash = DashedLine(P2.pt(0, 10.0), P2.pt(12, 10.0), color=WHITE_UI, stroke_width=2.2)
        bl_dash.layout_ok = True
        bl_lbl = T("Baseline: 10", size=24, color=WHITE_UI, weight=BOLD).move_to(P2.pt(3.2, 8.0))
        self.play(Create(bl_dash), FadeIn(bl_lbl), run_time=0.55)
        self.finish()


# ── Shared builder for S07 / S08 / S09 (Cell A + large plot) ──────────────────
def build_col_plot_world(t_val=4.0, include_formula=True, include_bracket=True,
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
        self.play(t_tr.animate.set_value(4.0), run_time=2.3, rate_func=smooth)
        pk_lbl = T("Peak: 15", size=26, color=GREEN_FL, weight=BOLD).next_to(P.pt(4.0, 15.0), UP, buff=0.20)
        self.play(FadeIn(pk_lbl), run_time=0.4)

        # Briefly show cell B's flat line at different height (6)
        self.at("cells start at different")
        b_line = DashedLine(P.pt(0, 6), P.pt(4.0, 6), color=GRAY_NEUT, stroke_width=3.0)
        b_lbl = T("Cell B: 6", size=22, color=GRAY_NEUT).next_to(P.pt(2.0, 6), DOWN, buff=0.14)
        self.play(FadeIn(b_line), FadeIn(b_lbl), run_time=0.4)
        self.wait(0.8)
        self.play(FadeOut(b_line), FadeOut(b_lbl), run_time=0.4)

        # WHITE vertical bracket for the difference
        self.at("subtract the baseline")
        bx = P.pt(4.0, 10.0)[0] + 0.25
        y_lo = P.pt(4.0, 10.0)[1]
        y_hi = P.pt(4.0, 15.0)[1]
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
        w = build_col_plot_world(t_val=4.0, include_badge=True)
        P = w.P
        curve = P.curve(trace_s07_raw, x0=0, x1=4.0, color=GREEN_FL, width=6)
        dot = Dot(P.pt(4.0, 15.0), radius=0.11, color=GREEN_FL, stroke_color=WHITE_UI, stroke_width=3)
        bl_lbl = T("Baseline: 10", size=24, color=WHITE_UI, weight=BOLD).move_to(P.pt(2.6, 8.0))
        pk_lbl = T("Peak: 15", size=26, color=GREEN_FL, weight=BOLD).next_to(P.pt(4.0, 15.0), UP, buff=0.20)
        bx = P.pt(4.0, 10.0)[0] + 0.25
        y_lo = P.pt(4.0, 10.0)[1]
        y_hi = P.pt(4.0, 15.0)[1]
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
        w = build_col_plot_world(t_val=4.0, include_badge=True, normalized=False)
        P = w.P
        t_tr = ValueTracker(4.0)
        curve_raw = P.curve(trace_s07_raw, x0=0, x1=4.0, color=GREEN_FL, width=6)
        dot_raw = Dot(P.pt(4.0, 15.0), radius=0.11, color=GREEN_FL, stroke_color=WHITE_UI, stroke_width=3)
        bl_lbl = T("Baseline: 10", size=24, color=WHITE_UI, weight=BOLD).move_to(P.pt(2.6, 8.0))
        pk_lbl = T("Peak: 15", size=26, color=GREEN_FL, weight=BOLD).next_to(P.pt(4.0, 15.0), UP, buff=0.20)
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
        self.play(t_tr.animate.set_value(7.0), run_time=1.35, rate_func=smooth)

        # "negative means dimmer"
        self.at("negative means dimmer", lead=0.0)
        neg_lbl = T("Negative = dimmer", size=24, color=WHITE_UI).move_to([3.95, 0.95, 0])
        self.play(
            t_tr.animate.set_value(10.2),
            FadeIn(neg_lbl),
            run_time=max(1.2, self.narration_s - self.elapsed()),
            rate_func=smooth,
        )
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
        spike_times = (1.0, 1.45)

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
            return 0.08 + 0.86 * min(1.0, 0.56 * (alpha_resp(t, 1.0, tau=1.15) + alpha_resp(t, 1.45, tau=1.15)))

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

        # First spike rises and lingers smoothly straight into second spike (no mid-rise freeze)
        self.at("calcium and the glow", lead=0.0)
        self.play(
            t_tr.animate.set_value(1.4),
            run_time=max(1.5, self.t_of("spikes close in time") - self.elapsed() - 0.05),
            rate_func=linear,
        )

        # Second spike hits 0.45 s later while still elevated -> ONE rounded peak
        self.at("spikes close in time", lead=0.0)
        self.play(
            t_tr.animate.set_value(7.6),
            run_time=max(2.5, self.t_of("spike count uncertain") - self.elapsed() - 0.05),
            rate_func=linear,
        )

        # "spike count uncertain" — fade YELLOW track briefly, restore
        self.at("spike count uncertain")
        unc_lbl = T("1 peak: 1 or 2 spikes?", size=26, color=WHITE_UI).move_to([2.4, 2.35, 0])
        self.play(FadeOut(p_spk), FadeOut(live_spk), FadeIn(unc_lbl), run_time=0.55)
        self.wait(0.7)
        self.play(FadeIn(p_spk), FadeIn(live_spk), FadeOut(unc_lbl), run_time=0.45)
        self.finish()


# ── S12: Graduate — Single failure trial: missed spike ───────────────────────
class S12GradFailure(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        glow_tr = ValueTracker(10.0)
        stage_a = make_single_cell_stage(center=(-3.85, -0.35, 0), radius=1.10, glow_tracker=glow_tr)
        pip = make_pipette(stage_a.center_pt, stage_a.radius, approach_offset=0.0)
        tip_lbl = T("Electrical tip", size=24, color=WHITE_UI).next_to(pip, DOWN, buff=0.16)
        tag = scope_tag("schematic")

        p_spk = Plot(box=(-0.95, 5.75, 0.55, 1.95), xr=(0, 8), yr=(0, 1.4),
                     xticks=[], yticks=[], xlabel="", ylabel="Spikes", color=YELLOW_EL, size=22, label_size=24)
        p_fl = Plot(box=(-0.95, 5.75, -1.95, -0.15), xr=(0, 8), yr=(-10, 60),
                    xticks=[0, 4, 8], yticks=[(0, "0"), (40, "40")],
                    xlabel="Time (s)", ylabel="ΔF/F₀ (%)", color=GREEN_FL, size=22, label_size=24)
        z_line = DashedLine(p_fl.pt(0, 0), p_fl.pt(8, 0), color=WHITE_UI, stroke_width=2.0)
        z_line.layout_ok = True
        self.add(badge, stage_a, pip, tip_lbl, p_spk, p_fl, z_line, tag)

        # Single calm failure trial: isolated YELLOW spike at t=2.6, flat noisy GREEN trace around 0%
        rng = np.random.default_rng(12)
        t1 = ValueTracker(0.0)
        noise_pts = rng.normal(0.0, 1.35, size=180)
        spike_t = 2.6

        def _t1_spk():
            x1 = t1.get_value()
            m = VMobject(stroke_color=YELLOW_EL, stroke_width=4.2, fill_opacity=0)
            xs = np.linspace(0, max(x1, 0.05), max(12, int(220 * x1 / 8.0)))
            ys = np.exp(-((xs - spike_t) ** 2) / (0.055 ** 2))
            pts = [p_spk.pt(x, min(y, 1.25)) for x, y in zip(xs, ys)]
            if len(pts) >= 2:
                m.set_points_as_corners(pts)
            return m

        def _t1_fl(x):
            idx = int(np.clip(x / 8.0 * (len(noise_pts) - 1), 0, len(noise_pts) - 1))
            return float(noise_pts[idx])

        l1_spk = always_redraw(_t1_spk)
        l1_fl = p_fl.live_curve(_t1_fl, t1, color=GREEN_FL, width=3.6)
        d1_fl = p_fl.dot(lambda: t1.get_value(), lambda: _t1_fl(t1.get_value()),
                         color=GREEN_FL, ring=WHITE_UI, radius=0.09)
        self.add(l1_spk, l1_fl, d1_fl)

        # "A spike" — cursor advances past spike at t=2.6 while GREEN stays flat inside noise band
        self.at("a spike", lead=0.0)
        self.play(
            t1.animate.set_value(4.2),
            run_time=max(1.2, self.t_of("missed") - self.elapsed() - 0.05),
            rate_func=linear,
        )

        # "missed" — drop faint vertical WHITE dashed alignment line + crisp large WHITE tag 'Missed spike'
        self.at("missed", lead=0.0)
        align_line = DashedLine(
            p_spk.pt(spike_t, 0.0), p_fl.pt(spike_t, 0.0),
            color=WHITE_UI, stroke_width=2.0, stroke_opacity=0.65,
        )
        align_line.layout_ok = True
        miss_lbl = T("Missed spike", size=28, color=WHITE_UI, weight=BOLD).move_to(p_fl.pt(4.65, 30.0))
        self.play(
            Create(align_line),
            FadeIn(miss_lbl, shift=UP * 0.12),
            t1.animate.set_value(5.8),
            run_time=1.0,
            rate_func=smooth,
        )

        # Keep advancing live through "On the paired traces," with zero freeze
        self.play(
            t1.animate.set_value(7.8),
            run_time=max(0.6, self.t_of("the electrical spike") - self.elapsed() - 0.05),
            rate_func=linear,
        )

        # "the electrical spike appears" — clearly pulse the YELLOW spike with a bright overlay and halo
        self.at("the electrical spike", lead=0.0)
        spk_hi = Line(p_spk.pt(spike_t, 0.0), p_spk.pt(spike_t, 1.25), color=YELLOW_EL, stroke_width=10.0)
        spk_hi.set_stroke(opacity=0.95)
        spk_hi.layout_ok = True
        spk_ring = Circle(radius=0.22, stroke_color=WHITE_UI, stroke_width=3.5, fill_color=YELLOW_EL, fill_opacity=0.35).move_to(p_spk.pt(spike_t, 1.22))
        spk_ring.layout_ok = True
        self.play(FadeIn(spk_hi), FadeIn(spk_ring), run_time=0.22)
        self.play(
            spk_hi.animate.set_stroke(width=14.0),
            spk_ring.animate.scale(1.55),
            run_time=0.55,
            rate_func=there_and_back,
        )
        self.play(FadeOut(VGroup(spk_hi, spk_ring)), run_time=max(0.25, self.t_of("while the glow stays flat") - self.elapsed() - 0.05))

        # "while the glow stays flat" — clearly highlight the flat noisy GREEN trace beneath it
        self.at("while the glow stays flat", lead=0.0)
        fl_hi_band = Rectangle(
            width=p_fl.pt(8.0, 0)[0] - p_fl.pt(0.0, 0)[0],
            height=p_fl.pt(0.0, 8.0)[1] - p_fl.pt(0.0, -8.0)[1],
            stroke_color=GREEN_FL,
            stroke_width=2.0,
            stroke_opacity=0.65,
            fill_color=GREEN_FL,
            fill_opacity=0.22,
        ).move_to(p_fl.pt(4.0, 0.0))
        fl_hi_band.layout_ok = True
        fl_hi = p_fl.curve(_t1_fl, x0=0.0, x1=7.8, color=GREEN_FL, width=7.5)
        fl_hi.set_stroke(opacity=0.95)
        fl_hi.layout_ok = True
        self.play(
            FadeIn(fl_hi_band),
            FadeIn(fl_hi),
            t1.animate.set_value(8.0),
            run_time=0.6,
            rate_func=smooth,
        )
        self.play(
            fl_hi_band.animate.set_fill(opacity=0.10),
            FadeOut(fl_hi),
            run_time=max(0.45, self.narration_s - self.elapsed()),
            rate_func=smooth,
        )
        self.finish()


# ── S14: Close — Full HopLadder + painted culture dish ───────────────────────
class S14Close(SpokenScene):
    def construct(self):
        # Large painted dish at right under schematic GRAY objective & bright BLUE illumination
        dish_c = (3.60, -0.35, 0.0)
        dish_r = 2.25
        dish = make_plate_dish(
            center=dish_c, radius=dish_r,
            with_light=True, with_objective=True,
            dim_glow_alpha=0.14,
            glow_cells=[10, 0],
        )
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

        # Asynchronous vivid GREEN glow in two distinct cells inside the lit painted dish
        g0 = dish.glow_map[10]
        g1 = dish.glow_map[0]
        t_anim = ValueTracker(0.0)
        g0.add_updater(lambda m: m.set_opacity(0.16 + 0.80 * max(0.0, np.sin(t_anim.get_value() * 1.9))))
        g1.add_updater(lambda m: m.set_opacity(0.16 + 0.80 * max(0.0, np.sin(t_anim.get_value() * 1.9 - 1.7))))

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
        g0.clear_updaters()
        g1.clear_updaters()
        self.finish()


# ── S15: Standard End Card ────────────────────────────────────────────────────
class S15End(EndCard):
    LINE = "Calcium imaging lets us watch many cells respond by tracking changes in their calcium."
