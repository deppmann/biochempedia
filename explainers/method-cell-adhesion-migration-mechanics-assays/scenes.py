"""Traction Force Microscopy: How Hard Cells Pull — Ladder Film (16 scenes)

COLOUR MAP (one colour per concept for the entire film):
- TEAL (#1D9AA6 body, #0C565E outline) = the crawling cell (body & outline).
- AMBER (#E59A23 body, #7A4B00 outline) = grip pads (focal adhesions) only.
- WHITE (#FFFFFF dot/ring, #3B4958 thin dark rim on pale gel) = beads:
    * filled white dot = bead's current position
    * hollow white ring = bead's relaxed reference position (after cell removal)
- CORAL (#E85A4F) = shift arrows (bead shift = pull), spring-scale stretch bracket, and '?' mystery chip.
- GRAY (#4D5766 on gel / #9AA5B4 on dark slate) = cell's inner cables, inactive/removed pads, spring hardware.
- SKY (#3498DB) = dashed crawl path behind the cell & speed-gap bracket.
- MINT (#2ECC71) = rescue check mark only.
- VIOLET (#8E5CE6) = removed/restored adhesion protein block only.
- GOLD (#D4A843) = level badge current rung and level name (house rule).
- Treatment pill = dark slate (#29303C) with crisp white outline.
- Gel = the painted plates' pale translucent blue-gray (never recolored).

ONE WORLD CARRIED:
ONE teal cell crawling left to right on ONE soft beaded gel, seen strictly from ABOVE
through the microscope (top-down only; the sole exception is the small 'side view' zoom
callout in s11_grad_block). Shift arrows are computed from a Gaussian elastic pull kernel
toward the cell's middle, running strictly FROM each bead's hollow relaxed ring TO its
filled current dot.

PER-SCENE PLAN (what changes and what it is computed from):
- s00_g7_hook: Microscope plate pushes into round top-down inset; teal cell crawls continuously along a dashed sky path; amber front pads blink on grip; coral '?' pulses on invisible pull.
- s01_title: Standard TitleCard (no level badge).
- s02_g7_scale: Inset slides down; coil spring scale extends in two computed steps (light, then heavy weight) as a coral stretch bracket grows beside ticks; inset returns big as soft gel.
- s03_hs_grip: Hex hops Grade 7->High school. Large top-down cell executes one computed crawl cycle: front extends, 3 new amber pads anchor, 2 gray inner cables shorten and pull taut, rear pads fade and tail snaps forward.
- s04_hs_beads: Fixed-seed beads (rng=7) populate the field; white shutter frame flashes; beads shift smoothly toward the cell's middle via Gaussian pull kernel near each amber pad while rim beads stay fixed.
- s05_hs_uses: Three quick clause-timed icons appear and clear on microscope plate right third: tumor-cell beaded square, folding tissue sheet, porous scaffold mesh with teal cells.
- s06_col_reference: Hex hops High school->College. Shifted bead pulses with 'started where?' pointer; cell and pads fade out; every bead springs back along its negative displacement vector; shutter flashes and 'with cell' + 'reference (no cell)' thumbnails form.
- s07_col_map: Thumbnails merge into big field; hollow white rings + filled white dots appear; coral shift arrows draw from each ring to its dot; spring bracket slides over and becomes the 'strong pull' legend arrow; longest arrows brighten under pads.
- s08_col_predict: Live crawling cell with updating Gaussian arrow map; 'treatment' pill drops; amber pads widen; question card appears for predict pause.
- s09_pause: PredictPause (4.5 s) holding s08 frame, badge at College, question card and countdown ring; gentle front-edge ripple only (no answer, no stuck tail).
- s10_col_answer: Treated cell front advances while rear pads hold on and tail stretches thin, then releases late with rear arrows staying long; scene splits into two matched horizontal lanes with a live sweeping stopwatch showing the shorter sky track for tight grip.
- s11_grad_block: Hex hops College->Graduate. Side-view zoom ring opens on one pad (amber gel block, violet protein block, gray cable); violet block lifts out and fades to dashed outline; ring closes, pads turn gray, arrows collapse to zero, beads return to rings; two unresolved hypothesis chips stay side by side.
- s12_grad_rescue: Three matched painted fields (normal, protein removed, removed then put back). Violet block drops onto right cell, pads turn amber, arrows regrow to match left; both conditional outcomes ('likely cause: protein loss' with mint check, and 'cause unclear' icon) appear in the bottom band.
- s13_grad_enabled: Two quick clause-timed icons in microscope plate right third: animated clutch-model cell with sliding gray cable over amber pad; stacked animated dashed cable streaks above short coral pull arrow.
- s14_close: Dark scrim dims left half of microscope plate; corner badge grows into full HopLadder (here=3, Graduate) filling all four rungs on single-word cues; right-third inset shows cell with '?' transforming into rings + shifted dots + coral shift arrows.
- s15_end: Standard EndCard (exact take-home line, no construct override).
"""
from pathlib import Path
import numpy as np
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ paths & palette
MEDIA = Path(__file__).resolve().parent / "media"
PLATE_MICROSCOPE = str(MEDIA / "plate_microscope_dish.png")
PLATE_GEL = str(MEDIA / "plate_gel_field.png")
PLATE_THREE = str(MEDIA / "plate_three_dishes.png")

CELL_FILL = "#1D9AA6"
CELL_STROKE = "#0C565E"
PAD_FILL = "#E59A23"
PAD_STROKE = "#7A4B00"
BEAD_FILL = "#FFFFFF"
BEAD_RIM = "#3B4958"
ARROW_COL = "#E85A4F"
CABLE_GEL = "#465060"
CABLE_DARK = "#9AA5B4"
PATH_COL = "#2980D9"
CHECK_COL = "#2ECC71"
PROT_COL = "#8E5CE6"

# Painted circle geometry measured from plate PNGs (16:9 Manim frame 14.222 x 8.0)
GEL_CENTER = np.array([-2.376, 0.005, 0.0])
GEL_R = 3.60

THREE_SCALE = 0.85
THREE_SHIFT = DOWN * 0.52
DISH_CENTERS = [
    np.array([-4.717, 0.060, 0.0]) * THREE_SCALE + THREE_SHIFT,
    np.array([-0.013, 0.064, 0.0]) * THREE_SCALE + THREE_SHIFT,
    np.array([4.687, 0.060, 0.0]) * THREE_SCALE + THREE_SHIFT,
]
DISH_R = 2.23 * THREE_SCALE

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ shared plate helpers
def add_plate(path, scale_to_frame=True, shift=ORIGIN):
    img = ImageMobject(path)
    if scale_to_frame:
        img.set(height=config.frame_height)
    img.shift(shift)
    img.set_z_index(-20)
    return img


def level_badge(level_index=0):
    """Mini HopLadder in the upper-left safe zone: x in [-6.3, -3.6], y in [1.7, 3.5]."""
    x_lad = -5.92
    y_bot = 2.02
    spacing = 0.40
    half = 0.16
    top = y_bot + 3 * spacing

    rails = VGroup(
        Line([x_lad - half, y_bot - 0.10, 0], [x_lad - half, top + 0.18, 0], color=TEXT, stroke_width=2.5),
        Line([x_lad + half, y_bot - 0.10, 0], [x_lad + half, top + 0.18, 0], color=TEXT, stroke_width=2.5),
    )
    rungs = VGroup(*[
        Line([x_lad - half, y_bot + i * spacing, 0], [x_lad + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=3.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold_rung = Line(
        [x_lad - half * 0.92, y_bot + level_index * spacing, 0],
        [x_lad + half * 0.92, y_bot + level_index * spacing, 0],
        color=GOLD, stroke_width=4.5,
    )
    gold_rung.layout_ok = True

    hx = hex_mascot(0.46)
    hx.move_to([x_lad, y_bot + level_index * spacing + hx.height / 2 + 0.02, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=28, color=GOLD, weight=BOLD)
    label.move_to([x_lad + half + 0.22, y_bot + 1.5 * spacing, 0], aligned_edge=LEFT)
    label.layout_ok = True

    # Subtle dark slate pill behind the badge so it stays crisp even near the bright gel rim.
    pad_x, pad_y = 0.16, 0.14
    left_x = x_lad - half - pad_x
    right_x = max(label.get_right()[0] + pad_x, x_lad + half + 1.85)
    bot_y = y_bot - 0.18 - pad_y
    top_y = top + 0.48 + pad_y
    backing = RoundedRectangle(
        corner_radius=0.14,
        width=right_x - left_x,
        height=top_y - bot_y,
        fill_color=BG,
        fill_opacity=0.80,
        stroke_width=0,
    ).move_to([(left_x + right_x) / 2, (bot_y + top_y) / 2, 0])
    backing.layout_ok = True

    g = VGroup(backing, rails, rungs, gold_rung, hx, label)
    g.backing = backing
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_rung
    g.hex = hx
    g.label = label
    g.x_lad = x_lad
    g.y_bot = y_bot
    g.spacing = spacing
    g.half = half
    g.level_index = level_index
    g.set_z_index(40)
    return g


def hop_badge(scene, badge, new_index, run_time=0.6):
    """Hop Hex up one rung, move gold bar, swap level label, and pulse badge once."""
    x_lad, y_bot, spacing = badge.x_lad, badge.y_bot, badge.spacing
    new_y = y_bot + new_index * spacing
    target_hex = np.array([x_lad, new_y + badge.hex.height / 2 + 0.02, 0])
    old_lab = badge.label
    new_lab = T(LEVEL_NAMES[new_index], size=28, color=GOLD, weight=BOLD)
    new_lab.move_to([x_lad + badge.half + 0.22, y_bot + 1.5 * spacing, 0], aligned_edge=LEFT)
    new_lab.layout_ok = True
    new_lab.set_z_index(41)

    # Expand backing if new name is wider
    pad_x = 0.16
    need_right = new_lab.get_right()[0] + pad_x
    cur_left = badge.backing.get_left()[0]
    new_w = max(badge.backing.width, need_right - cur_left)
    target_cx = cur_left + new_w / 2
    target_cy = badge.backing.get_center()[1]

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to([x_lad, new_y, 0]),
        badge.backing.animate.stretch_to_fit_width(new_w).move_to([target_cx, target_cy, 0]),
        swap(old_lab, new_lab, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_lab
    badge.add(new_lab)
    badge.remove(old_lab)
    badge.level_index = new_index
    scene.play(
        badge.animate.scale(1.10),
        run_time=0.14,
        rate_func=there_and_back,
    )


def mystery_chip(text="?", pos=ORIGIN, size=32, pad=0.16):
    """Coral '?' badge for the invisible pull."""
    t = T(text, size=size, color=ARROW_COL, weight=BOLD)
    if len(text) == 1:
        box = Circle(radius=max(t.width, t.height) * 0.78 + pad * 0.55,
                     fill_color=BG, fill_opacity=0.92, stroke_color=ARROW_COL, stroke_width=3.2)
    else:
        box = RoundedRectangle(corner_radius=0.12, width=t.width + 2 * pad, height=t.height + 1.5 * pad,
                               fill_color=BG, fill_opacity=0.92, stroke_color=ARROW_COL, stroke_width=2.8)
    g = VGroup(box, t.move_to(box)).move_to(pos)
    g.set_z_index(25)
    return g


def treatment_pill(pos=ORIGIN, size=22):
    """Neutral dark-slate pill with crisp white outline for 'treatment'."""
    t = T("treatment", size=size, color=TEXT, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.18, width=t.width + 0.34, height=t.height + 0.18,
                           fill_color=BG, fill_opacity=0.95, stroke_color=TEXT, stroke_width=2.5)
    g = VGroup(box, t.move_to(box)).move_to(pos)
    g.set_z_index(28)
    return g


def shutter_flash(center, radius, scene, run_time=0.35):
    """Thin white camera-shutter frame that flashes once around a circular field."""
    s = radius * 2.02
    corners = VGroup()
    c_len = radius * 0.28
    for sx, sy in ((-1, 1), (1, 1), (1, -1), (-1, -1)):
        cx = center[0] + sx * s / 2
        cy = center[1] + sy * s / 2
        corners.add(
            Line([cx, cy, 0], [cx - sx * c_len, cy, 0], color=WHITE, stroke_width=5),
            Line([cx, cy, 0], [cx, cy - sy * c_len, 0], color=WHITE, stroke_width=5),
        )
    flash = Circle(radius=radius * 0.99, stroke_color=WHITE, stroke_width=6,
                   fill_color=WHITE, fill_opacity=0.16).move_to(center)
    g = VGroup(corners, flash).set_z_index(30)
    scene.play(FadeIn(g, run_time=run_time * 0.3), run_time=run_time * 0.3)
    scene.play(FadeOut(g, run_time=run_time * 0.7), run_time=run_time * 0.7)


# ------------------------------------------------------------------ cell & pad geometry (top-down only)
def cell_outline_points(center, scale=1.0, front_ext=0.0, tail_ext=0.0, phase=0.0, n=56):
    """Smooth top-down crawling cell: broad rounded front on RIGHT, narrower tail on LEFT."""
    thetas = np.linspace(0, TAU, n, endpoint=False)
    pts = []
    for th in thetas:
        ct, st = np.cos(th), np.sin(th)
        # Base asymmetric shape: fan-like front (+x), tapered tail (-x)
        if ct >= 0:
            rx = (1.35 + front_ext) * scale
            ry = (1.02 + 0.14 * np.sin(2 * th)) * scale
        else:
            rx = (1.18 + tail_ext) * scale
            # Narrow smoothly toward the rear tail
            taper = 1.0 - 0.52 * ((-ct) ** 1.4)
            ry = (0.96 * taper) * scale
        # Gentle living membrane ripple at front edge only
        rip = 0.0
        if ct > 0.2:
            rip = 0.045 * scale * (ct ** 2) * np.sin(3 * th + phase)
        x = center[0] + (rx + rip) * ct
        y = center[1] + (ry + rip) * st
        pts.append([x, y, 0.0])
    return pts


def make_cell_body(center, scale=1.0, front_ext=0.0, tail_ext=0.0, phase=0.0, fill_opacity=0.80, stroke_width=3.5):
    pts = cell_outline_points(center, scale=scale, front_ext=front_ext, tail_ext=tail_ext, phase=phase)
    poly = Polygon(*pts, fill_color=CELL_FILL, fill_opacity=fill_opacity,
                   stroke_color=CELL_STROKE, stroke_width=stroke_width)
    poly.make_smooth()
    poly.set_z_index(10)
    return poly


def default_pad_offsets(scale=1.0, front_ext=0.0, tail_ext=0.0):
    """Three front pads (+x) and two rear pads (-x) in local cell coords."""
    fx = (0.92 + front_ext * 0.85) * scale
    rx = -(0.72 + tail_ext * 0.85) * scale
    front = [
        np.array([fx, 0.56 * scale, 0.0]),
        np.array([fx + 0.16 * scale, 0.0, 0.0]),
        np.array([fx, -0.56 * scale, 0.0]),
    ]
    rear = [
        np.array([rx, 0.34 * scale, 0.0]),
        np.array([rx, -0.34 * scale, 0.0]),
    ]
    return front, rear


def make_pad(pos, angle=0.0, length=0.38, width=0.14, color=PAD_FILL, stroke=PAD_STROKE, stroke_width=2.0):
    p = RoundedRectangle(corner_radius=width * 0.45, width=length, height=width,
                         fill_color=color, fill_opacity=0.98, stroke_color=stroke, stroke_width=stroke_width)
    p.rotate(angle).move_to(pos)
    p.set_z_index(14)
    return p


def make_pads_for_cell(center, scale=1.0, front_ext=0.0, tail_ext=0.0, pad_w=1.0, color=PAD_FILL, stroke=PAD_STROKE,
                       rear_shift=ORIGIN):
    """Returns (front_VGroup, rear_VGroup, pad_specs) where pad_specs are (world_pos, strength)."""
    f_offs, r_offs = default_pad_offsets(scale=scale, front_ext=front_ext, tail_ext=tail_ext)
    fg, rg = VGroup(), VGroup()
    specs = []
    for off, ang in zip(f_offs, (0.32, 0.0, -0.32)):
        pos = center + off
        fg.add(make_pad(pos, angle=ang, length=0.38 * scale * pad_w, width=0.15 * scale * (0.85 + 0.15 * pad_w),
                        color=color, stroke=stroke))
        specs.append((pos, 1.0))
    for off, ang in zip(r_offs, (-0.28, 0.28)):
        pos = center + off + rear_shift
        rg.add(make_pad(pos, angle=ang, length=0.34 * scale * pad_w, width=0.14 * scale * (0.85 + 0.15 * pad_w),
                        color=color, stroke=stroke))
        specs.append((pos, 0.88))
    return fg, rg, specs


# ------------------------------------------------------------------ computed bead field & displacement kernel
def generate_beads(center, radius, seed=7, n_rings=4):
    """Deterministic, generously spaced beads inside a circular field (zero overlap)."""
    rng = np.random.default_rng(seed)
    pts = []
    # Hex-like concentric rings + subtle jitter so spacing stays even and readable
    step = radius * 0.24
    for r_i in range(n_rings + 1):
        rr = r_i * step
        if r_i == 0:
            j = rng.uniform(-0.08, 0.08, 2) * step
            pts.append(center + np.array([j[0], j[1], 0.0]))
        else:
            count = int(round(TAU * r_i))
            offset = rng.uniform(0, TAU)
            for k in range(count):
                th = offset + k * TAU / count
                jr = rng.uniform(-0.10, 0.10) * step
                jt = rng.uniform(-0.08, 0.08)
                pr = min(rr + jr, radius * 0.89)
                pts.append(center + np.array([pr * np.cos(th + jt), pr * np.sin(th + jt), 0.0]))
    return np.array(pts)


def compute_displacements(beads, cell_center, pad_specs, max_shift=0.34, sigma=0.95, field_center=None, field_r=None):
    """Elasticity-inspired Gaussian pull kernel: each pad drags nearby gel TOWARD the cell's middle."""
    disps = np.zeros_like(beads)
    for px_pos, strength in pad_specs:
        # Direction from pad toward cell middle
        to_mid = cell_center[:2] - px_pos[:2]
        norm = np.linalg.norm(to_mid)
        if norm < 1e-6:
            continue
        pull_dir = to_mid / norm
        diffs = beads[:, :2] - px_pos[:2]
        d2 = np.sum(diffs ** 2, axis=1)
        w = strength * np.exp(-d2 / (2.0 * sigma ** 2))
        disps[:, 0] += w * pull_dir[0]
        disps[:, 1] += w * pull_dir[1]

    # Cap displacement magnitude smoothly so beads never collide
    mags = np.linalg.norm(disps[:, :2], axis=1)
    if mags.max() > 1e-6:
        scale = max_shift / max(mags.max(), max_shift * 0.85)
        disps *= scale

    # Pin beads smoothly to zero near the outer rim of the circular field
    if field_center is not None and field_r is not None:
        r_dist = np.linalg.norm(beads[:, :2] - field_center[:2], axis=1)
        pin = np.clip((field_r * 0.86 - r_dist) / (field_r * 0.20), 0.0, 1.0)
        disps[:, 0] *= pin
        disps[:, 1] *= pin
    return disps


def make_bead_dot(pos, radius=0.075):
    return Dot(pos, radius=radius, color=BEAD_FILL, stroke_color=BEAD_RIM, stroke_width=1.8).set_z_index(12)


def make_bead_ring(pos, radius=0.082):
    return Circle(radius=radius, stroke_color=BEAD_FILL, stroke_width=2.4, fill_opacity=0).move_to(pos).set_z_index(8)


def make_shift_arrow(p_ref, p_cur, color=ARROW_COL, min_len=0.07, stroke_width=4.5, tip_len=0.14):
    vec = p_cur - p_ref
    L = np.linalg.norm(vec[:2])
    if L < min_len:
        return VGroup()
    arr = Arrow(
        p_ref, p_cur, buff=0.0, color=color,
        stroke_width=stroke_width, max_tip_length_to_length_ratio=0.45,
        tip_length=min(tip_len, L * 0.55),
    )
    arr.set_z_index(16)
    return arr


def make_coil_spring(top_pt, bottom_pt, coils=7, width=0.34, color=CABLE_DARK, stroke_width=3.8):
    """Crisp vertical coil spring between top_pt and bottom_pt."""
    total_h = top_pt[1] - bottom_pt[1]
    lead = min(0.18, total_h * 0.14)
    y_start = top_pt[1] - lead
    y_end = bottom_pt[1] + lead
    pts = [top_pt, np.array([top_pt[0], y_start, 0.0])]
    steps = coils * 2
    for i in range(1, steps):
        frac = i / steps
        y = y_start - frac * (y_start - y_end)
        sx = width / 2 * (1 if i % 2 == 1 else -1)
        pts.append(np.array([top_pt[0] + sx, y, 0.0]))
    pts.append(np.array([top_pt[0], y_end, 0.0]))
    pts.append(bottom_pt)
    m = VMobject(stroke_color=color, stroke_width=stroke_width, fill_opacity=0)
    m.set_points_as_corners(pts)
    return m


# ------------------------------------------------------------------ circular inset (for microscope plate scenes)
def make_inset(center, radius=1.55):
    bg = Circle(radius=radius, fill_color="#C5D5E0", fill_opacity=1.0, stroke_color=TEXT, stroke_width=4.0).move_to(center)
    inner_glow = Circle(radius=radius * 0.72, fill_color="#DDE8F0", fill_opacity=0.55, stroke_width=0).move_to(center)
    bg.set_z_index(5)
    inner_glow.set_z_index(6)
    g = VGroup(bg, inner_glow)
    g.center_pt = np.array(center, dtype=float)
    g.radius = radius
    return g


# ------------------------------------------------------------------ S00: Hook (Grade 7)
class S00G7Hook(SpokenScene):
    def construct(self):
        plate = add_plate(PLATE_MICROSCOPE)
        self.add(plate)
        badge = level_badge(0)

        inset_c = np.array([3.65, 0.35, 0.0])
        inset_r = 1.65
        inset = make_inset(inset_c, inset_r)

        # Tracker drives cell crawl left -> right across the inset continuously
        prog = ValueTracker(0.0)

        def cell_pos():
            return inset_c + np.array([-0.55 + 1.05 * prog.get_value(), 0.0, 0.0])

        path_line = always_redraw(lambda: DashedLine(
            inset_c + np.array([-0.95, 0.0, 0.0]),
            cell_pos() + LEFT * 0.32,
            color=PATH_COL, stroke_width=3.8, dash_length=0.12,
        ).set_z_index(7))

        cell = always_redraw(lambda: make_cell_body(
            cell_pos(), scale=0.46, phase=prog.get_value() * 14.0, stroke_width=2.8
        ).set_z_index(10))

        # Amber front pads blink on 'grips the surface'
        pad_op = ValueTracker(0.0)

        def make_front_pads():
            if pad_op.get_value() < 0.02:
                return VGroup()
            fg, _, _ = make_pads_for_cell(cell_pos(), scale=0.46)
            fg.set_opacity(pad_op.get_value())
            return fg

        pads = always_redraw(make_front_pads)
        lbl_cell = T("one crawling cell", size=28, color=TEXT).next_to(inset, DOWN, buff=0.25)
        lbl_cell.set_z_index(20)
        qchip = mystery_chip("?", pos=inset_c + np.array([1.56, 1.52, 0.0]), size=34)

        self.play(FadeIn(badge), GrowFromCenter(inset), run_time=0.6)
        self.add(path_line, cell, pads)
        self.play(FadeIn(lbl_cell, shift=UP * 0.1), prog.animate.set_value(0.20), run_time=1.0, rate_func=linear)

        self.at("grips the surface")
        self.play(
            pad_op.animate.set_value(1.0),
            prog.animate.set_value(0.45),
            run_time=1.2,
            rate_func=linear,
        )

        self.at("pulls itself along")
        self.play(prog.animate.set_value(0.68), run_time=1.6, rate_func=linear)

        self.at("a pull is invisible")
        self.play(FadeIn(qchip, scale=0.8), prog.animate.set_value(0.84), run_time=0.9, rate_func=smooth)

        self.at("how can scientists measure")
        self.play(
            qchip.animate.scale(1.25),
            prog.animate.set_value(1.0),
            run_time=1.1,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------ S01: TitleCard
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Traction Force Microscopy: How Hard Cells Pull"


# ------------------------------------------------------------------ S02: Spring scale analogy (Grade 7)
class S02G7Scale(SpokenScene):
    def construct(self):
        plate = add_plate(PLATE_MICROSCOPE)
        self.add(plate)
        badge = level_badge(0)
        self.add(badge)

        inset_c = np.array([3.65, 0.35, 0.0])
        inset_r = 1.65
        inset_bg = make_inset(inset_c, inset_r)
        prog = ValueTracker(0.15)
        pad_pulse = ValueTracker(1.0)

        def inset_cell():
            p = inset_bg.get_center() + np.array([-0.40 + 0.80 * prog.get_value(), 0.0, 0.0])
            sc = inset_bg.height / (2 * inset_r)
            body = make_cell_body(p, scale=0.46 * sc, phase=prog.get_value() * 14.0, stroke_width=2.6)
            fg, _, _ = make_pads_for_cell(p, scale=0.46 * sc, pad_w=pad_pulse.get_value())
            path = DashedLine(
                inset_bg.get_center() + LEFT * (0.85 * sc),
                p + LEFT * (0.30 * sc),
                color=PATH_COL, stroke_width=3.2 * sc, dash_length=0.11,
            ).set_z_index(7)
            return VGroup(path, body, fg)

        inset_live = always_redraw(inset_cell)
        self.add(inset_bg, inset_live)

        # Header
        self.at("traction force microscopy")
        header = fit_text("traction force microscopy", max_w=5.2, size=32, color=TEAL, weight=BOLD)
        header.move_to([3.65, 2.55, 0.0])
        self.play(Write(header), prog.animate.set_value(0.32), run_time=1.3, rate_func=linear)

        self.at("the pull a crawling cell")
        self.play(
            pad_pulse.animate.set_value(1.38),
            prog.animate.set_value(0.48),
            run_time=0.6,
            rate_func=smooth,
        )
        self.play(
            pad_pulse.animate.set_value(1.0),
            prog.animate.set_value(0.62),
            run_time=0.6,
            rate_func=smooth,
        )

        # Transition to spring scale
        self.at("spring scale")
        stretch = ValueTracker(0.0)
        sx = 3.55
        top_y = 2.68
        rest_y = 1.25

        bar = Line([sx - 0.85, top_y, 0], [sx + 0.85, top_y, 0], color=CABLE_DARK, stroke_width=6)
        bar_ticks = VGroup(*[
            Line([sx - 0.75 + i * 0.25, top_y, 0], [sx - 0.60 + i * 0.25, top_y + 0.16, 0],
                 color=CABLE_DARK, stroke_width=2.5)
            for i in range(7)
        ])

        # Plain ruler ticks (no digits)
        rx = sx + 0.90
        ruler = Line([rx, rest_y + 0.15, 0], [rx, rest_y - 2.00, 0], color=CABLE_DARK, stroke_width=3)
        ticks = VGroup(*[
            Line([rx - 0.10, rest_y - i * 0.32, 0], [rx + 0.10, rest_y - i * 0.32, 0],
                 color=TEXT if i == 0 else CABLE_DARK, stroke_width=2.8 if i == 0 else 2.0)
            for i in range(7)
        ])

        def spring_assembly():
            cur_y = rest_y - stretch.get_value()
            sp = make_coil_spring(np.array([sx, top_y, 0]), np.array([sx, cur_y, 0]), coils=8, width=0.38, color=CABLE_DARK)
            hook = Arc(radius=0.12, start_angle=PI, angle=PI * 1.15, arc_center=[sx, cur_y - 0.12, 0],
                       stroke_color=CABLE_DARK, stroke_width=4)
            return VGroup(sp, hook)

        def stretch_bracket():
            s = stretch.get_value()
            if s < 0.08:
                return VGroup()
            bx = sx + 1.30
            y1 = rest_y
            y2 = rest_y - s
            return VGroup(
                Line([bx, y1, 0], [bx, y2, 0], color=ARROW_COL, stroke_width=5),
                Line([bx - 0.14, y1, 0], [bx + 0.14, y1, 0], color=ARROW_COL, stroke_width=3.5),
                Line([bx - 0.14, y2, 0], [bx + 0.14, y2, 0], color=ARROW_COL, stroke_width=3.5),
            )

        spring_mob = always_redraw(spring_assembly)
        bracket_mob = always_redraw(stretch_bracket)
        lbl_scale = T("spring scale", size=28, color=TEXT).move_to([3.65, -1.78, 0])

        # Move inset down cleanly to bottom edge (shrunk)
        self.play(
            FadeOut(header),
            inset_bg.animate.scale(0.30).move_to([3.65, -2.85, 0]),
            FadeIn(bar), FadeIn(bar_ticks), FadeIn(ruler), FadeIn(ticks), FadeIn(lbl_scale),
            run_time=0.8,
        )
        self.add(spring_mob, bracket_mob)

        # Step 1: light weight clips on
        self.at("the harder the pull")
        w1 = RoundedRectangle(corner_radius=0.06, width=0.50, height=0.34,
                              fill_color=CABLE_DARK, fill_opacity=0.85, stroke_color=TEXT, stroke_width=2)
        w1.move_to([sx, rest_y - 0.40, 0])
        self.play(FadeIn(w1, shift=UP * 0.2), run_time=0.35)
        self.play(
            stretch.animate.set_value(0.68),
            w1.animate.move_to([sx, rest_y - 0.68 - 0.40, 0]),
            run_time=0.9,
            rate_func=smooth,
        )

        # Step 2: second weight clips on -> stretches farther
        self.at("the farther the spring stretches")
        w2 = RoundedRectangle(corner_radius=0.06, width=0.50, height=0.34,
                              fill_color=CABLE_DARK, fill_opacity=0.85, stroke_color=TEXT, stroke_width=2)
        w2.move_to([sx, rest_y - 0.68 - 0.78, 0])
        self.play(FadeIn(w2, shift=UP * 0.2), run_time=0.3)
        self.play(
            stretch.animate.set_value(1.38),
            w1.animate.move_to([sx, rest_y - 1.38 - 0.40, 0]),
            w2.animate.move_to([sx, rest_y - 1.38 - 0.78, 0]),
            run_time=1.0,
            rate_func=smooth,
        )

        # Return inset big: the gel is the spring
        self.at("soft gel")
        lbl_gel = T("soft gel", size=30, color=TEAL, weight=BOLD).move_to([3.65, -1.78, 0])
        self.play(
            FadeOut(bar), FadeOut(bar_ticks), FadeOut(ruler), FadeOut(ticks),
            FadeOut(spring_mob), FadeOut(bracket_mob), FadeOut(w1), FadeOut(w2),
            FadeOut(lbl_scale),
            run_time=0.35,
        )
        self.play(
            inset_bg.animate.scale(1.0 / 0.30).move_to(inset_c),
            FadeIn(lbl_gel, shift=UP * 0.1),
            prog.animate.set_value(0.95),
            run_time=0.85,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------ S03: Grip pads & crawl cycle (High school)
class S03HsGrip(SpokenScene):
    def construct(self):
        plate = add_plate(PLATE_GEL)
        self.add(plate)
        badge = level_badge(0)  # starts at Grade 7 so Hex hops visibly on first word!
        self.add(badge)

        # Cell state trackers for smooth overlapping crawl cycle
        cx = ValueTracker(GEL_CENTER[0] - 0.25)
        front_ext = ValueTracker(0.0)
        tail_ext = ValueTracker(0.0)
        phase = ValueTracker(0.0)
        sc = 1.18

        cell_mob = always_redraw(lambda: make_cell_body(
            np.array([cx.get_value(), GEL_CENTER[1], 0.0]),
            scale=sc, front_ext=front_ext.get_value(), tail_ext=tail_ext.get_value(), phase=phase.get_value()
        ))

        path_line = always_redraw(lambda: DashedLine(
            GEL_CENTER + LEFT * 2.55,
            np.array([cx.get_value() - 0.95 * sc, GEL_CENTER[1], 0.0]),
            color=PATH_COL, stroke_width=4.5, dash_length=0.18,
        ).set_z_index(7))

        # Initial pads: 2 old front pads + 2 rear pads
        c0 = np.array([cx.get_value(), GEL_CENTER[1], 0.0])
        old_front = VGroup(
            make_pad(c0 + np.array([0.82 * sc, 0.45 * sc, 0.0]), angle=0.25, length=0.40 * sc, width=0.16 * sc),
            make_pad(c0 + np.array([0.82 * sc, -0.45 * sc, 0.0]), angle=-0.25, length=0.40 * sc, width=0.16 * sc),
        )
        old_rear = VGroup(
            make_pad(c0 + np.array([-0.72 * sc, 0.34 * sc, 0.0]), angle=-0.28, length=0.38 * sc, width=0.15 * sc),
            make_pad(c0 + np.array([-0.72 * sc, -0.34 * sc, 0.0]), angle=0.28, length=0.38 * sc, width=0.15 * sc),
        )

        # 3 new front pads under extended front
        c_ext = np.array([cx.get_value() + 0.25, GEL_CENTER[1], 0.0])
        new_front = VGroup(
            make_pad(c_ext + np.array([1.10 * sc, 0.54 * sc, 0.0]), angle=0.30, length=0.40 * sc, width=0.16 * sc),
            make_pad(c_ext + np.array([1.24 * sc, 0.0, 0.0]), angle=0.0, length=0.42 * sc, width=0.16 * sc),
            make_pad(c_ext + np.array([1.10 * sc, -0.54 * sc, 0.0]), angle=-0.30, length=0.40 * sc, width=0.16 * sc),
        )

        self.add(path_line, cell_mob, old_front, old_rear)

        # Step 1: Hop Grade 7 -> High school on first words
        self.at("the cell's front")
        hop_badge(self, badge, 1, run_time=0.6)

        # Right-third clean column
        rx = 4.15
        list_y = [2.05, 1.30, 0.55]

        # Step 2: Front reaches forward
        self.at("reaches forward")
        self.play(front_ext.animate.set_value(0.32), phase.animate.set_value(2.0), run_time=1.0, rate_func=smooth)

        # Step 3: Three new amber pads anchor; focal adhesions label + leader line
        self.at("sticks to the gel")
        l_front = T("front grips", size=30, color=PAD_FILL, weight=BOLD).move_to([rx, list_y[0], 0])
        self.play(
            FadeIn(new_front, scale=0.6),
            FadeOut(old_front[1]),
            FadeIn(l_front, shift=LEFT * 0.15),
            run_time=0.9,
        )

        self.at("focal adhesions")
        l_fa = T("focal adhesions", size=28, color=PAD_FILL).move_to([rx, -0.65, 0])
        fa_line = Line(l_fa.get_left() + LEFT * 0.12, new_front[2].get_right() + RIGHT * 0.08,
                       color=PAD_FILL, stroke_width=2.5).set_z_index(18)
        self.play(FadeIn(l_fa), Create(fa_line), run_time=0.8)

        # Step 4: Inner gray cables tighten between front and rear pads
        self.at("inner cables tighten")
        l_cables = T("cables pull", size=30, color=CABLE_DARK, weight=BOLD).move_to([rx, list_y[1], 0])
        cable_top = Line(old_rear[0].get_center(), new_front[0].get_center(), color=CABLE_GEL, stroke_width=5.5).set_z_index(13)
        cable_bot = Line(old_rear[1].get_center(), new_front[2].get_center(), color=CABLE_GEL, stroke_width=5.5).set_z_index(13)
        self.play(
            FadeIn(cable_top), FadeIn(cable_bot),
            FadeIn(l_cables, shift=LEFT * 0.15),
            run_time=0.6,
        )
        # Cables visibly shorten & pull taut as body shifts slightly forward
        self.play(
            cable_top.animate.set_stroke(width=8.5, color="#2D3642"),
            cable_bot.animate.set_stroke(width=8.5, color="#2D3642"),
            cx.animate.set_value(GEL_CENTER[0] + 0.02),
            front_ext.animate.set_value(0.16),
            tail_ext.animate.set_value(0.18),
            phase.animate.set_value(4.5),
            run_time=1.2,
            rate_func=smooth,
        )

        # Step 5: Gel stays unchanged -> coral '?' chip reappears near nearest front pad
        self.at("dragging the gel")
        qchip = mystery_chip("?", pos=new_front[1].get_right() + RIGHT * 0.72 + UP * 0.45, size=32)
        self.play(FadeIn(qchip, scale=0.8), phase.animate.set_value(5.6), run_time=0.7)

        # Step 6: Rear pads let go, tail snaps forward
        self.at("rear pads let go")
        l_rear = T("rear lets go", size=30, color=TEXT, weight=BOLD).move_to([rx, list_y[2], 0])
        self.play(
            FadeOut(old_rear),
            FadeOut(cable_top), FadeOut(cable_bot),
            FadeOut(fa_line), FadeOut(l_fa),
            FadeIn(l_rear, shift=LEFT * 0.15),
            run_time=0.7,
        )

        self.at("the tail can follow")
        self.play(
            cx.animate.set_value(GEL_CENTER[0] + 0.35),
            tail_ext.animate.set_value(0.0),
            front_ext.animate.set_value(0.05),
            phase.animate.set_value(7.0),
            run_time=1.0,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------ S04: Beads mixed into soft gel (High school)
class S04HsBeads(SpokenScene):
    def construct(self):
        plate = add_plate(PLATE_GEL)
        self.add(plate)
        badge = level_badge(1)
        self.add(badge)

        sc = 1.15
        cell_c = GEL_CENTER + RIGHT * 0.12
        path_line = DashedLine(GEL_CENTER + LEFT * 2.55, cell_c + LEFT * (0.95 * sc),
                               color=PATH_COL, stroke_width=4.5, dash_length=0.18).set_z_index(7)
        cell_body = make_cell_body(cell_c, scale=sc)
        fg, rg, pad_specs = make_pads_for_cell(cell_c, scale=sc)
        qchip = mystery_chip("?", pos=fg[1].get_right() + RIGHT * 0.45 + UP * 0.35, size=32)

        # Carry over previous scene's list briefly, then fade it
        rx = 4.15
        prev_list = VGroup(
            T("front grips", size=30, color=PAD_FILL, weight=BOLD).move_to([rx, 2.05, 0]),
            T("cables pull", size=30, color=CABLE_DARK, weight=BOLD).move_to([rx, 1.30, 0]),
            T("rear lets go", size=30, color=TEXT, weight=BOLD).move_to([rx, 0.55, 0]),
        )
        self.add(path_line, cell_body, fg, rg, qchip, prev_list)

        # Compute deterministic bead positions & Gaussian pull displacements
        beads_ref = generate_beads(GEL_CENTER, GEL_R, seed=7, n_rings=4)
        disps = compute_displacements(beads_ref, cell_c, pad_specs, max_shift=0.34, sigma=0.95,
                                      field_center=GEL_CENTER, field_r=GEL_R)
        bead_dots = VGroup(*[make_bead_dot(p, radius=0.072) for p in beads_ref])

        scope = scope_tag("schematic")
        self.add(scope)

        self.play(FadeOut(prev_list), run_time=0.5)

        self.at("tiny glowing beads")
        lbl_beads = T("beads", size=32, color=BEAD_FILL, weight=BOLD).move_to([rx, 1.65, 0])
        self.play(
            FadeOut(qchip),
            LaggedStart(*[FadeIn(b, scale=0.4) for b in bead_dots], lag_ratio=0.015),
            FadeIn(lbl_beads, shift=LEFT * 0.15),
            run_time=1.3,
        )

        self.at("photograph them")
        shutter_flash(GEL_CENTER, GEL_R * 0.96, self, run_time=0.45)

        self.at("fixed in the gel")
        lbl_fixed = T("fixed in gel", size=30, color=TEXT).move_to([rx, 0.75, 0])
        self.play(FadeIn(lbl_fixed, shift=LEFT * 0.15), run_time=0.6)

        self.at("move only when it stretches")
        # Smooth pull: beads near amber pads shift TOWARD the cell's middle!
        shift_anims = [
            b.animate.move_to(p + d)
            for b, p, d in zip(bead_dots, beads_ref, disps)
        ]
        self.play(*shift_anims, run_time=2.0, rate_func=smooth)

        self.at("soft gel")
        lbl_soft = T("soft gel", size=30, color=TEAL, weight=BOLD).move_to([rx, -0.35, 0])
        self.play(FadeIn(lbl_soft, shift=LEFT * 0.15), run_time=0.6)

        self.at("shift them")
        # Slight extra stretch pulse to show softness clearly
        self.play(*[
            b.animate.move_to(p + d * 1.15)
            for b, p, d in zip(bead_dots, beads_ref, disps)
        ], run_time=0.8, rate_func=there_and_back)
        self.finish()


# ------------------------------------------------------------------ S05: Common uses (High school)
class S05HsUses(SpokenScene):
    def construct(self):
        plate = add_plate(PLATE_MICROSCOPE)
        self.add(plate)
        badge = level_badge(1)
        self.add(badge)

        ic_c = np.array([3.95, 0.25, 0.0])

        # 1. Cancer biologist: beaded gel square + teal cell with dashed 'tumor cell' tag
        def build_cancer():
            sq = RoundedRectangle(corner_radius=0.14, width=2.2, height=1.8,
                                  fill_color="#BFD0DC", fill_opacity=0.92, stroke_color=TEXT, stroke_width=2.5).move_to(ic_c)
            rng = np.random.default_rng(11)
            dots = VGroup(*[
                make_bead_dot(ic_c + np.array([rng.uniform(-0.85, 0.85), rng.uniform(-0.65, 0.65), 0]), radius=0.05)
                for _ in range(10)
            ])
            cell = make_cell_body(ic_c, scale=0.45)
            ring = DashedVMobject(Circle(radius=0.82, color=CABLE_DARK, stroke_width=3.0).move_to(ic_c), num_dashes=18)
            tag = T("tumor cell", size=24, color=TEXT).next_to(ring, UP, buff=0.16)
            lab = T("cancer biologist", size=30, color=TEAL, weight=BOLD).next_to(sq, DOWN, buff=0.35)
            return VGroup(sq, dots, cell, ring, tag, lab)

        # 2. Developmental biologist: tissue sheet with a fold and two gray arrows
        def build_dev():
            pts_left = [ic_c + np.array([-1.3, 0.2, 0]), ic_c + np.array([-0.35, 0.2, 0])]
            pts_right = [ic_c + np.array([0.35, 0.2, 0]), ic_c + np.array([1.3, 0.2, 0])]
            fold = ArcBetweenPoints(pts_left[1], pts_right[0], angle=1.7, color=CABLE_DARK, stroke_width=14)
            l1 = Line(*pts_left, color=CABLE_DARK, stroke_width=14)
            l2 = Line(*pts_right, color=CABLE_DARK, stroke_width=14)
            a1 = Arrow(ic_c + np.array([-0.95, 0.72, 0]), ic_c + np.array([-0.28, 0.42, 0]),
                       color=TEXT, stroke_width=4, buff=0)
            a2 = Arrow(ic_c + np.array([0.95, 0.72, 0]), ic_c + np.array([0.28, 0.42, 0]),
                       color=TEXT, stroke_width=4, buff=0)
            lab = T("developmental\nbiologist", size=28, color=TEAL, weight=BOLD).move_to(ic_c + DOWN * 1.15)
            return VGroup(l1, l2, fold, a1, a2, lab)

        # 3. Tissue engineer: porous gray mesh square with teal cells on it
        def build_eng():
            sq = Square(side_length=2.1, fill_color="#3A4554", fill_opacity=0.85,
                        stroke_color=CABLE_DARK, stroke_width=3).move_to(ic_c)
            lines = VGroup()
            for k in np.linspace(-0.7, 0.7, 3):
                lines.add(Line(ic_c + np.array([k, -1.05, 0]), ic_c + np.array([k, 1.05, 0]), color=CABLE_DARK, stroke_width=3.2))
                lines.add(Line(ic_c + np.array([-1.05, k, 0]), ic_c + np.array([1.05, k, 0]), color=CABLE_DARK, stroke_width=3.2))
            c1 = make_cell_body(ic_c + np.array([-0.42, 0.36, 0]), scale=0.28)
            c2 = make_cell_body(ic_c + np.array([0.42, -0.30, 0]), scale=0.28)
            lab = T("tissue engineer", size=30, color=TEAL, weight=BOLD).next_to(sq, DOWN, buff=0.35)
            return VGroup(sq, lines, c1, c2, lab)

        g1 = build_cancer()
        g2 = build_dev()
        g3 = build_eng()

        self.at("cancer biologists")
        self.play(FadeIn(g1, scale=0.9), run_time=0.6)

        self.at("developmental biologists")
        self.play(FadeOut(g1), run_time=0.35)
        self.play(FadeIn(g2, scale=0.9), run_time=0.6)

        self.at("tissue engineers")
        self.play(FadeOut(g2), run_time=0.35)
        self.play(FadeIn(g3, scale=0.9), run_time=0.6)

        # All cleared by scene's end (keep microscope dish visible, never blank!)
        self.wait(0.8)
        self.play(FadeOut(g3), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S06: Remove cell & reference photo (College)
class S06ColReference(SpokenScene):
    def construct(self):
        plate = add_plate(PLATE_GEL)
        self.add(plate)
        badge = level_badge(1)  # starts at High school so Hex hops to College!
        self.add(badge)

        sc = 1.15
        cell_c = GEL_CENTER + RIGHT * 0.12
        path_line = DashedLine(GEL_CENTER + LEFT * 2.55, cell_c + LEFT * (0.95 * sc),
                               color=PATH_COL, stroke_width=4.5, dash_length=0.18).set_z_index(7)
        cell_body = make_cell_body(cell_c, scale=sc)
        fg, rg, pad_specs = make_pads_for_cell(cell_c, scale=sc)

        beads_ref = generate_beads(GEL_CENTER, GEL_R, seed=7, n_rings=4)
        disps = compute_displacements(beads_ref, cell_c, pad_specs, max_shift=0.34, sigma=0.95,
                                      field_center=GEL_CENTER, field_r=GEL_R)
        bead_dots = VGroup(*[make_bead_dot(p + d, radius=0.072) for p, d in zip(beads_ref, disps)])

        self.add(path_line, cell_body, fg, rg, bead_dots)

        # Pick the most shifted bead near a front pad
        mags = np.linalg.norm(disps[:, :2], axis=1)
        front_idx = [i for i, p in enumerate(beads_ref) if p[0] > cell_c[0]]
        pick = max(front_idx, key=lambda i: mags[i])
        pick_dot = bead_dots[pick]

        # Hop High school -> College on first words
        self.at("a bead spot")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("means little alone")
        q_chip = mystery_chip("?", pos=[2.75, 1.45, 0], size=26, pad=0.14)
        q_lbl = T("started where?", size=26, color=ARROW_COL, weight=BOLD).next_to(q_chip, RIGHT, buff=0.20)
        ptr = Line(q_chip.get_left() + LEFT * 0.08, pick_dot.get_center() + RIGHT * 0.14,
                   color=ARROW_COL, stroke_width=2.8).set_z_index(20)
        self.play(
            pick_dot.animate.scale(1.55),
            FadeIn(q_chip), FadeIn(q_lbl), Create(ptr),
            run_time=0.8,
        )

        # Remove cell & pads
        self.at("the cell is removed")
        self.play(
            FadeOut(cell_body), FadeOut(fg), FadeOut(rg), FadeOut(path_line),
            pick_dot.animate.scale(1.0 / 1.55),
            run_time=1.0,
        )

        # Gel springs back: every bead slides to its relaxed starting spot
        self.at("the gel springs back")
        self.play(
            *[b.animate.move_to(p) for b, p in zip(bead_dots, beads_ref)],
            FadeOut(q_chip), FadeOut(q_lbl), FadeOut(ptr),
            run_time=1.3,
            rate_func=smooth,
        )

        # Flash + two thumbnails in the right third
        self.at("that relaxed photo")
        shutter_flash(GEL_CENTER, GEL_R * 0.96, self, run_time=0.4)

        def make_thumb(center, with_cell=True, label_text="with cell"):
            r = 0.98
            bg = Circle(radius=r, fill_color="#C5D5E0", fill_opacity=1.0, stroke_color=TEXT, stroke_width=3).move_to(center)
            sc_t = r / GEL_R
            items = VGroup(bg)
            if with_cell:
                cb = make_cell_body(center + RIGHT * (0.12 * sc_t), scale=sc * sc_t, stroke_width=2.0)
                fgt, rgt, _ = make_pads_for_cell(center + RIGHT * (0.12 * sc_t), scale=sc * sc_t)
                items.add(cb, fgt, rgt)
                for p, d in zip(beads_ref[::2], disps[::2]):
                    dp = center + (p + d - GEL_CENTER) * sc_t
                    items.add(make_bead_dot(dp, radius=0.036))
            else:
                for p in beads_ref[::2]:
                    dp = center + (p - GEL_CENTER) * sc_t
                    items.add(make_bead_dot(dp, radius=0.036))
            lab = T(label_text, size=24, color=TEXT).next_to(bg, DOWN, buff=0.14)
            return VGroup(items, lab)

        th_with = make_thumb(np.array([4.15, 1.48, 0.0]), with_cell=True, label_text="with cell")
        th_ref = make_thumb(np.array([4.15, -1.25, 0.0]), with_cell=False, label_text="reference (no cell)")
        self.play(FadeIn(th_with, shift=LEFT * 0.2), FadeIn(th_ref, shift=UP * 0.2), run_time=0.9)
        self.finish()


# ------------------------------------------------------------------ S07: Arrow map (College)
class S07ColMap(SpokenScene):
    def construct(self):
        plate = add_plate(PLATE_GEL)
        self.add(plate)
        badge = level_badge(2)
        self.add(badge)

        sc = 1.15
        cell_c = GEL_CENTER + RIGHT * 0.12
        # Faint outline-only cell so arrows read crisply
        cell_outline = make_cell_body(cell_c, scale=sc, fill_opacity=0.12, stroke_width=3.5)
        fg, rg, pad_specs = make_pads_for_cell(cell_c, scale=sc)
        beads_ref = generate_beads(GEL_CENTER, GEL_R, seed=7, n_rings=4)
        disps = compute_displacements(beads_ref, cell_c, pad_specs, max_shift=0.52, sigma=0.95,
                                      field_center=GEL_CENTER, field_r=GEL_R)

        rings = VGroup(*[make_bead_ring(p, radius=0.064) for p in beads_ref])
        dots = VGroup(*[make_bead_dot(p + d, radius=0.052) for p, d in zip(beads_ref, disps)])
        arrows = VGroup(*[make_shift_arrow(p, p + d, min_len=0.075, stroke_width=5.4, tip_len=0.16)
                          for p, d in zip(beads_ref, disps)])
        non_empty = [a for a in arrows if len(a) > 0]
        scope = scope_tag("schematic")
        self.add(scope)

        # Start with thumbnails at right briefly, then merge into the big field
        th_with = RoundedRectangle(corner_radius=0.14, width=2.4, height=1.2, fill_color=BG,
                                   fill_opacity=0.85, stroke_color=TEAL, stroke_width=2.5).move_to([4.15, 1.45, 0])
        th_with_t = T("with cell", size=24, color=TEAL).move_to(th_with)
        th_ref = RoundedRectangle(corner_radius=0.14, width=2.8, height=1.2, fill_color=BG,
                                  fill_opacity=0.85, stroke_color=TEXT, stroke_width=2.5).move_to([4.15, -1.05, 0])
        th_ref_t = T("reference (no cell)", size=22, color=TEXT).move_to(th_ref)
        g_with, g_ref = VGroup(th_with, th_with_t), VGroup(th_ref, th_ref_t)
        self.add(g_with, g_ref, rings)

        self.at("compare the two photos")
        self.play(
            g_with.animate.move_to(GEL_CENTER).set_opacity(0),
            g_ref.animate.move_to(GEL_CENTER).set_opacity(0),
            FadeIn(cell_outline), FadeIn(fg), FadeIn(rg), FadeIn(dots),
            run_time=1.0,
        )

        # Draw coral arrows from each hollow ring to its filled dot
        self.at("each arrow")
        first_few = non_empty[:5]
        rest = non_empty[5:]
        for a in first_few:
            self.play(Create(a), run_time=0.20)
        self.play(LaggedStart(*[Create(a) for a in rest], lag_ratio=0.04), run_time=1.4)

        # Gently pulse shifted beads from relaxed ring to pulled spot to illustrate displacement
        self.at("from relaxed")
        self.play(
            *[d.animate.move_to(p + dd * 1.12) for d, p, dd in zip(dots, beads_ref, disps)],
            run_time=0.9,
            rate_func=there_and_back,
        )

        # Displacement map title and legend (bead displacement: small shift / large shift)
        self.at("several pulls")
        map_lbl = T("displacement map", size=28, color=ARROW_COL, weight=BOLD).move_to([4.05, 2.05, 0])
        leg_hdr = T("bead displacement", size=24, color=TEXT, weight=BOLD).move_to([4.05, 1.25, 0])
        small_arr = Arrow([2.25, 0.50, 0], [2.85, 0.50, 0], buff=0, color=ARROW_COL, stroke_width=5, tip_length=0.14)
        small_lbl = T("small shift", size=24, color=TEXT).next_to(small_arr, RIGHT, buff=0.20)
        large_arr = Arrow([2.25, -0.22, 0], [3.65, -0.22, 0], buff=0, color=ARROW_COL, stroke_width=6.5, tip_length=0.18)
        large_lbl = T("large shift", size=24, color=ARROW_COL, weight=BOLD).next_to(large_arr, RIGHT, buff=0.20)
        self.play(
            FadeIn(map_lbl, shift=DOWN * 0.1),
            FadeIn(leg_hdr, shift=DOWN * 0.08),
            Create(small_arr), FadeIn(small_lbl),
            Create(large_arr), FadeIn(large_lbl),
            run_time=0.8,
        )

        # Largest shifts pulse under the grip pads (not necessarily strongest traction)
        self.at("the largest shift")
        mags = np.linalg.norm(disps[:, :2], axis=1)
        top_thr = np.percentile(mags, 82)
        long_arrows = [a for a, m in zip(arrows, mags) if len(a) > 0 and m >= top_thr]
        self.play(
            fg.animate.scale(1.18),
            rg.animate.scale(1.18),
            *[a.animate.set_stroke(width=7.5) for a in long_arrows],
            run_time=0.8,
            rate_func=there_and_back,
        )

        # Note: estimating traction stress requires fitting a mechanical gel model
        self.at("fitting a gel model")
        model_note = fit_text(
            "Estimating traction stress\nrequires fitting a mechanical\ngel model to displacement",
            max_w=4.35, size=22, color=TEXT,
        ).move_to([4.05, -1.60, 0])
        self.play(FadeIn(model_note, shift=UP * 0.1), run_time=0.7)
        self.play(
            *[d.animate.move_to(p + dd * 1.10) for d, p, dd in zip(dots, beads_ref, disps)],
            run_time=0.9,
            rate_func=there_and_back,
        )
        self.finish()


# ------------------------------------------------------------------ helper for S08 & S09 live arrow world
def build_predict_world(treat=True, pad_w=1.35):
    plate = add_plate(PLATE_GEL)
    badge = level_badge(2)
    sc = 1.12
    cell_c = GEL_CENTER + RIGHT * 0.08
    cell_outline = make_cell_body(cell_c, scale=sc, fill_opacity=0.20, stroke_width=3.5)
    fg, rg, pad_specs = make_pads_for_cell(cell_c, scale=sc, pad_w=pad_w)
    beads_ref = generate_beads(GEL_CENTER, GEL_R, seed=7, n_rings=4)
    disps = compute_displacements(beads_ref, cell_c, pad_specs, max_shift=0.38, sigma=0.95,
                                  field_center=GEL_CENTER, field_r=GEL_R)
    rings = VGroup(*[make_bead_ring(p, radius=0.068) for p in beads_ref])
    dots = VGroup(*[make_bead_dot(p + d, radius=0.058) for p, d in zip(beads_ref, disps)])
    arrows = VGroup(*[make_shift_arrow(p, p + d, min_len=0.075, stroke_width=4.6, tip_len=0.14)
                      for p, d in zip(beads_ref, disps)])
    rx = 4.15
    reminders = VGroup(
        T("front grips", size=28, color=PAD_FILL, weight=BOLD).move_to([rx, 2.05, 0]),
        T("rear lets go", size=28, color=TEXT, weight=BOLD).move_to([rx, 1.35, 0]),
    )
    qbox = RoundedRectangle(corner_radius=0.16, width=4.65, height=1.55,
                            fill_color=BG, fill_opacity=0.92, stroke_color=GOLD, stroke_width=3.2).move_to([rx, -0.35, 0])
    qtxt = fit_text("Tighter grip:\nfaster or slower?", max_w=4.2, size=30, color=GOLD, weight=BOLD).move_to(qbox)
    qcard = VGroup(qbox, qtxt)
    scope = scope_tag("schematic")
    g = Group(plate, badge, rings, dots, arrows, cell_outline, fg, rg, reminders, qcard, scope)
    if treat:
        pill = treatment_pill(cell_c + UP * 2.16)
        g.add(pill)
    return g, cell_c, sc


# ------------------------------------------------------------------ S08: Predict (College)
class S08ColPredict(SpokenScene):
    def construct(self):
        plate = add_plate(PLATE_GEL)
        self.add(plate)
        badge = level_badge(2)
        self.add(badge)

        sc = 1.12
        prog = ValueTracker(0.0)
        pad_w = ValueTracker(1.0)
        beads_ref = generate_beads(GEL_CENTER, GEL_R, seed=7, n_rings=4)

        def live_scene():
            c = GEL_CENTER + RIGHT * (-0.12 + 0.30 * prog.get_value())
            body = make_cell_body(c, scale=sc, phase=prog.get_value() * 10.0, fill_opacity=0.20, stroke_width=3.5)
            fg, rg, pad_specs = make_pads_for_cell(c, scale=sc, pad_w=pad_w.get_value())
            disps = compute_displacements(beads_ref, c, pad_specs, max_shift=0.38, sigma=0.95,
                                          field_center=GEL_CENTER, field_r=GEL_R)
            rings = VGroup(*[make_bead_ring(p, radius=0.068) for p in beads_ref])
            dots = VGroup(*[make_bead_dot(p + d, radius=0.058) for p, d in zip(beads_ref, disps)])
            arrows = VGroup(*[make_shift_arrow(p, p + d, min_len=0.08, stroke_width=4.6, tip_len=0.14)
                              for p, d in zip(beads_ref, disps)])
            return VGroup(rings, dots, arrows, body, fg, rg)

        world = always_redraw(live_scene)
        self.add(world, scope_tag("schematic"))

        rx = 4.15
        reminders = VGroup(
            T("front grips", size=28, color=PAD_FILL, weight=BOLD).move_to([rx, 2.05, 0]),
            T("rear lets go", size=28, color=TEXT, weight=BOLD).move_to([rx, 1.35, 0]),
        )
        pill = treatment_pill(GEL_CENTER + RIGHT * 0.08 + UP * 2.16)
        qbox = RoundedRectangle(corner_radius=0.16, width=4.65, height=1.55,
                                fill_color=BG, fill_opacity=0.92, stroke_color=GOLD, stroke_width=3.2).move_to([rx, -0.35, 0])
        qtxt = fit_text("Tighter grip:\nfaster or slower?", max_w=4.2, size=30, color=GOLD, weight=BOLD).move_to(qbox)
        qcard = VGroup(qbox, qtxt)

        self.at("a treatment")
        self.play(FadeIn(pill, shift=DOWN * 0.3), prog.animate.set_value(0.35), run_time=0.8)

        self.at("hold much tighter")
        self.play(
            pad_w.animate.set_value(1.38),
            FadeIn(reminders, shift=LEFT * 0.15),
            prog.animate.set_value(0.68),
            run_time=1.0,
        )

        self.at("faster or slower")
        self.play(FadeIn(qcard, scale=0.92), prog.animate.set_value(1.0), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S09: Silent predict pause (4.5 s)
class S09Pause(NarratedScene):
    def construct(self):
        # Hold the exact treated cell + arrow map + question card + College badge for 4.5s
        world, cell_c, sc = build_predict_world(treat=True, pad_w=1.38)
        self.add(world)

        # Gentle front-edge ripple ONLY (no stuck tail, no speed change, no answer)
        rip_t = ValueTracker(0.0)
        front_ripple = always_redraw(lambda: make_cell_body(
            cell_c, scale=sc, phase=rip_t.get_value(), fill_opacity=0.14, stroke_width=3.5
        ).set_z_index(11))
        self.add(front_ripple)

        ring, run = countdown(4.5, center=(5.95, -2.05, 0), radius=0.45, color=GOLD)
        self.add(ring)
        self.play(run, rip_t.animate.set_value(8.5), rate_func=linear, run_time=4.5)
        self.finish()


# ------------------------------------------------------------------ S10: Answer + speed comparison (College)
class S10ColAnswer(SpokenScene):
    def construct(self):
        plate = add_plate(PLATE_GEL)
        badge = level_badge(2)
        self.add(plate, badge, scope_tag("schematic"))

        sc = 1.12
        cx0 = GEL_CENTER[0] + 0.08
        cx = ValueTracker(cx0)
        front_ext = ValueTracker(0.0)
        tail_ext = ValueTracker(0.0)
        rear_engaged = ValueTracker(1.0)  # 1.0 = engaged amber pads pinned on gel; 0.0 = disengaged gray & faded
        rear_boost = ValueTracker(0.0)
        rear_pulse = ValueTracker(0.0)
        beads_ref = generate_beads(GEL_CENTER, GEL_R, seed=7, n_rings=4)

        # Pin rear pads to their exact initial world gel coordinates while engaged
        _, r_offs0 = default_pad_offsets(scale=sc, front_ext=0.0, tail_ext=0.0)
        pinned_rear_pos = [np.array([cx0, GEL_CENTER[1], 0.0]) + off for off in r_offs0]

        def cell_live():
            c = np.array([cx.get_value(), GEL_CENTER[1], 0.0])
            body = make_cell_body(c, scale=sc, front_ext=front_ext.get_value(), tail_ext=tail_ext.get_value(),
                                  fill_opacity=0.22, stroke_width=3.5)
            f_offs, _ = default_pad_offsets(scale=sc, front_ext=front_ext.get_value(), tail_ext=tail_ext.get_value())
            fg = VGroup()
            pad_specs = []
            for off, ang in zip(f_offs, (0.32, 0.0, -0.32)):
                pos = c + off
                fg.add(make_pad(pos, angle=ang, length=0.38 * sc * 1.35, width=0.15 * sc * (0.85 + 0.15 * 1.35),
                                color=PAD_FILL, stroke=PAD_STROKE))
                pad_specs.append((pos, 1.0))

            re = rear_engaged.get_value()
            rb = rear_boost.get_value()
            r_col = interpolate_color(ManimColor(CABLE_GEL), ManimColor(PAD_FILL), re)
            r_str = interpolate_color(ManimColor(CABLE_DARK), ManimColor(PAD_STROKE), re)
            rg = VGroup()
            for pos, ang in zip(pinned_rear_pos, (-0.28, 0.28)):
                p = make_pad(pos, angle=ang, length=0.34 * sc * 1.35, width=0.14 * sc * (0.85 + 0.15 * 1.35),
                             color=r_col, stroke=r_str)
                p.set_opacity(0.98 * re)
                rg.add(p)
                if re > 0.02:
                    pad_specs.append((pos, (0.88 + 0.55 * rb) * re))

            disps = compute_displacements(beads_ref, c, pad_specs, max_shift=0.46, sigma=1.05,
                                          field_center=GEL_CENTER, field_r=GEL_R)
            rings = VGroup(*[make_bead_ring(p, radius=0.068) for p in beads_ref])
            dots = VGroup(*[make_bead_dot(p + d, radius=0.058) for p, d in zip(beads_ref, disps)])
            rp = rear_pulse.get_value()
            arrows = VGroup()
            for p, d in zip(beads_ref, disps):
                is_rear = (p[0] < c[0] - 0.15) and (d[0] > 0.02)
                sw = (5.4 + 2.8 * rp) if is_rear else 4.6
                tl = (0.16 + 0.04 * rp) if is_rear else 0.14
                arr = make_shift_arrow(p, p + d, min_len=0.075, stroke_width=sw, tip_len=tl)
                arr.set_z_index(18)
                arrows.add(arr)
            # Draw arrows after fg/rg so thickened rear amber pads never hide rear shift arrows
            return VGroup(body, rings, dots, fg, rg, arrows)

        world = always_redraw(cell_live)
        rx = 4.05
        pill = treatment_pill([rx, 2.45, 0])
        ans_lbl = fit_text(
            "slower if rear release\nlimits speed",
            max_w=4.3, size=26, color=GOLD, weight=BOLD,
        ).move_to([rx, 1.48, 0])
        self.add(world, pill)

        self.at("slower when rear release")
        self.play(FadeIn(ans_lbl, shift=DOWN * 0.1), run_time=0.6)

        self.at("strengthening weak grip")
        self.play(front_ext.animate.set_value(0.28), run_time=0.8, rate_func=smooth)

        self.at("rear shifts fit")
        # Front advances (+0.47); tail stretches by d_cx/sc so rear edge & amber pads stay pinned on same gel sites
        d_cx = 0.47
        self.play(
            cx.animate.set_value(cx0 + d_cx),
            tail_ext.animate.set_value(d_cx / sc),
            rear_boost.animate.set_value(1.0),
            run_time=1.2,
            rate_func=smooth,
        )

        self.at("yet pulls elsewhere")
        rear_lbl = fit_text(
            "consistent with held tail\n(verify contacts directly)",
            max_w=4.35, size=22, color=ARROW_COL, weight=BOLD,
        ).move_to([rx, 0.18, 0])
        d_cx2 = 0.54
        self.play(
            FadeIn(rear_lbl, shift=LEFT * 0.15),
            rear_pulse.animate.set_value(1.0),
            cx.animate.set_value(cx0 + d_cx2),
            front_ext.animate.set_value(0.34),
            tail_ext.animate.set_value(d_cx2 / sc),
            run_time=0.75,
            rate_func=smooth,
        )
        self.play(
            rear_pulse.animate.set_value(0.15),
            front_ext.animate.set_value(0.30),
            run_time=0.65,
            rate_func=smooth,
        )

        self.at("so observe pads")
        # First visibly disengage rear pads (turn gray and fade out) while tail is still held pinned
        self.play(
            rear_engaged.animate.set_value(0.0),
            rear_pulse.animate.set_value(0.0),
            run_time=0.40,
            rate_func=smooth,
        )
        # Then retract the tail forward after the rear pads have disengaged
        self.play(
            tail_ext.animate.set_value(0.06),
            front_ext.animate.set_value(0.24),
            run_time=0.50,
            rate_func=smooth,
        )

        # Split into two matched horizontal lanes with one shared stopwatch
        self.at("shorter track")
        self.play(FadeOut(world), FadeOut(pill), FadeOut(rear_lbl), FadeOut(plate), FadeOut(ans_lbl), run_time=0.35)
        slate_bg = Rectangle(width=config.frame_width + 0.2, height=config.frame_height + 0.2,
                             fill_color=BG, fill_opacity=1.0, stroke_width=0).set_z_index(-25)
        self.add(slate_bg)

        lane_y_top = 0.90
        lane_y_bot = -1.45
        x_start = -4.60
        lane_bg_top = RoundedRectangle(corner_radius=0.22, width=7.9, height=1.38,
                                       fill_color="#C5D5E0", fill_opacity=0.95, stroke_color=TEXT, stroke_width=2.5).move_to([-1.25, lane_y_top, 0])
        lane_bg_bot = RoundedRectangle(corner_radius=0.22, width=7.9, height=1.38,
                                       fill_color="#C5D5E0", fill_opacity=0.95, stroke_color=TEXT, stroke_width=2.5).move_to([-1.25, lane_y_bot, 0])
        start_line = DashedLine([x_start, lane_y_top + 0.65, 0], [x_start, lane_y_bot - 0.65, 0],
                                color=TEXT, stroke_width=2.5, dash_length=0.14)
        lbl_norm = T("normal grip", size=28, color=TEAL, weight=BOLD).move_to([4.15, lane_y_top, 0])
        lbl_tight = T("tight grip", size=28, color=PAD_FILL, weight=BOLD).move_to([4.15, lane_y_bot, 0])
        lane_note = fit_text(
            "from weak grip, stronger\nadhesion can speed crawling",
            max_w=5.2, size=22, color=TEXT,
        ).move_to([0.35, 2.25, 0])

        # Plain stopwatch icon (sweep hand only, no digits)
        sw_c = np.array([5.85, -0.27, 0.0])
        sw_ring = Circle(radius=0.52, stroke_color=TEXT, stroke_width=3.5, fill_color=BG, fill_opacity=0.92).move_to(sw_c)
        sw_knob = Rectangle(width=0.16, height=0.12, fill_color=TEXT, stroke_width=0).next_to(sw_ring, UP, buff=0.02)
        sw_t = ValueTracker(0.0)
        sw_hand = always_redraw(lambda: Line(
            sw_c,
            sw_c + 0.40 * np.array([np.sin(TAU * sw_t.get_value()), np.cos(TAU * sw_t.get_value()), 0.0]),
            color=GOLD, stroke_width=4.0,
        ))

        def lane_cell(y, dist, pad_w=1.0, show_pill=False):
            c = np.array([x_start + dist, y, 0.0])
            p = DashedLine([x_start, y, 0.0], c + LEFT * 0.25, color=PATH_COL, stroke_width=4.5, dash_length=0.14)
            b = make_cell_body(c, scale=0.45, fill_opacity=0.88, stroke_width=2.6)
            fg, rg, _ = make_pads_for_cell(c, scale=0.45, pad_w=pad_w)
            g = VGroup(p, b, fg, rg)
            if show_pill:
                g.add(treatment_pill(c + DOWN * 1.02, size=22))
            return g

        top_live = always_redraw(lambda: lane_cell(lane_y_top, 4.95 * sw_t.get_value(), pad_w=1.0, show_pill=False))
        bot_live = always_redraw(lambda: lane_cell(lane_y_bot, 2.35 * sw_t.get_value(), pad_w=1.42, show_pill=True))

        self.play(
            FadeIn(lane_bg_top), FadeIn(lane_bg_bot), Create(start_line),
            FadeIn(lbl_norm), FadeIn(lbl_tight), FadeIn(lane_note),
            FadeIn(sw_ring), FadeIn(sw_knob),
            run_time=0.35,
        )
        self.add(sw_hand, top_live, bot_live)
        self.play(sw_t.animate.set_value(1.0), run_time=1.6, rate_func=linear)

        # Sky bracket marks the gap between path ends + speed = distance / time between lanes
        x_end_top = x_start + 4.95
        x_end_bot = x_start + 2.35
        gap_br = VGroup(
            Line([x_end_bot, 0.01, 0], [x_end_top, 0.01, 0], color=PATH_COL, stroke_width=5),
            Line([x_end_bot, -0.10, 0], [x_end_bot, 0.12, 0], color=PATH_COL, stroke_width=3.5),
            Line([x_end_top, -0.10, 0], [x_end_top, 0.12, 0], color=PATH_COL, stroke_width=3.5),
        )
        spd_lbl = M("speed = distance / time", size=24, color=TEXT).move_to([-1.25, -0.43, 0])
        self.play(Create(gap_br), FadeIn(spd_lbl, shift=UP * 0.08), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S11: Confound & protein removal (Graduate)
class S11GradBlock(SpokenScene):
    def construct(self):
        plate = add_plate(PLATE_GEL)
        badge = level_badge(2)  # starts at College so Hex hops to Graduate!
        self.add(plate, badge, scope_tag("schematic"))

        sc = 1.12
        cell_c = GEL_CENTER + RIGHT * 0.10
        cell_body = make_cell_body(cell_c, scale=sc, fill_opacity=0.22, stroke_width=3.5)
        fg, rg, pad_specs = make_pads_for_cell(cell_c, scale=sc)
        beads_ref = generate_beads(GEL_CENTER, GEL_R, seed=7, n_rings=4)
        disps = compute_displacements(beads_ref, cell_c, pad_specs, max_shift=0.38, sigma=0.95,
                                      field_center=GEL_CENTER, field_r=GEL_R)
        rings = VGroup(*[make_bead_ring(p, radius=0.068) for p in beads_ref])
        dots = VGroup(*[make_bead_dot(p + d, radius=0.058) for p, d in zip(beads_ref, disps)])
        arrows = VGroup(*[make_shift_arrow(p, p + d, min_len=0.08, stroke_width=4.6, tip_len=0.14)
                          for p, d in zip(beads_ref, disps)])
        self.add(rings, dots, arrows, cell_body, fg, rg)

        # Hop College -> Graduate on first words
        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # Side-view zoom ring callout in right third
        self.at("removing one protein")
        zc = np.array([4.15, 0.40, 0.0])
        zr = 1.98
        zoom_ring = Circle(radius=zr, fill_color=BG, fill_opacity=0.96, stroke_color=TEXT, stroke_width=3.5).move_to(zc)
        side_lbl = T("side view", size=22, color=TEXT).move_to(zc + UP * (zr - 0.36))
        bc = zc + LEFT * 0.26
        gel_bar = Line(bc + np.array([-1.15, -0.95, 0]), bc + np.array([1.15, -0.95, 0]), color="#BFD0DC", stroke_width=10)
        amber_blk = RoundedRectangle(corner_radius=0.08, width=1.10, height=0.38,
                                     fill_color=PAD_FILL, fill_opacity=0.95, stroke_color=PAD_STROKE, stroke_width=2).move_to(bc + DOWN * 0.70)
        prot_blk = RoundedRectangle(corner_radius=0.08, width=0.86, height=0.46,
                                    fill_color=PROT_COL, fill_opacity=0.95, stroke_color=TEXT, stroke_width=2).move_to(bc + DOWN * 0.18)
        prot_lbl = T("protein", size=22, color=PROT_COL, weight=BOLD).next_to(prot_blk, RIGHT, buff=0.16)
        cable_ln = Line(bc + UP * 0.08, bc + UP * 0.95, color=CABLE_DARK, stroke_width=6)
        cable_lbl = T("cable", size=22, color=CABLE_DARK).next_to(cable_ln, LEFT, buff=0.16)
        conn = Line(fg[1].get_right() + RIGHT * 0.06, zoom_ring.get_left() + LEFT * 0.04, color=PAD_FILL, stroke_width=2.5)

        self.play(
            Create(conn), FadeIn(zoom_ring), FadeIn(side_lbl),
            FadeIn(gel_bar), FadeIn(amber_blk), FadeIn(prot_blk), FadeIn(prot_lbl),
            FadeIn(cable_ln), FadeIn(cable_lbl),
            run_time=0.8,
        )

        # Violet protein block lifts out -> dashed 'removed' outline
        dashed_slot = DashedVMobject(
            RoundedRectangle(corner_radius=0.08, width=0.86, height=0.46, color=PROT_COL, stroke_width=2.5).move_to(bc + DOWN * 0.18),
            num_dashes=16,
        )
        rem_tag = T("removed", size=22, color=PROT_COL).next_to(dashed_slot, RIGHT, buff=0.16)
        self.play(
            prot_blk.animate.shift(RIGHT * 0.55 + UP * 0.45).set_opacity(0.0),
            FadeIn(dashed_slot),
            swap(prot_lbl, rem_tag, run_time=0.6),
            run_time=0.9,
        )

        # Close ring -> pads turn gray, arrows vanish, beads spring back to rings
        self.at("makes the arrows vanish")
        zoom_all = VGroup(conn, zoom_ring, side_lbl, gel_bar, amber_blk, prot_blk, dashed_slot, rem_tag, cable_ln, cable_lbl)
        self.play(FadeOut(zoom_all), run_time=0.45)
        self.play(
            fg.animate.set_fill(CABLE_GEL).set_stroke(CABLE_DARK),
            rg.animate.set_fill(CABLE_GEL).set_stroke(CABLE_DARK),
            *[FadeOut(a) for a in arrows if len(a) > 0],
            *[d.animate.move_to(p) for d, p in zip(dots, beads_ref)],
            run_time=1.0,
        )

        # Two unresolved hypothesis chips side by side
        self.at("losing the protein")
        c1 = chip("protein loss?", color=PROT_COL, size=24, pad=0.18).move_to([3.05, 0.25, 0])
        self.play(FadeIn(c1, shift=UP * 0.15), run_time=0.6)

        self.at("harm the cell some other way")
        c2 = chip("removal harmed cell?", color=TEXT, size=22, pad=0.16).move_to([4.15, -0.75, 0])
        self.play(
            FadeIn(c2, shift=UP * 0.15),
            cell_body.animate.set_fill(opacity=0.09),
            run_time=0.7,
        )
        self.finish()


# ------------------------------------------------------------------ S12: Rescue control (Graduate)
class S12GradRescue(SpokenScene):
    def construct(self):
        plate_bg = Rectangle(width=config.frame_width + 0.4, height=config.frame_height + 0.4,
                             fill_color="#29303C", fill_opacity=1.0, stroke_width=0).set_z_index(-25)
        self.add(plate_bg)
        plate = add_plate(PLATE_THREE, scale_to_frame=True, shift=THREE_SHIFT)
        plate.scale(THREE_SCALE, about_point=THREE_SHIFT)
        self.add(plate)
        badge = level_badge(3)
        self.add(badge, scope_tag("schematic"))

        # Top labels in clear band above each dish (clear of top-left badge!)
        lbl_l = T("normal", size=28, color=TEAL, weight=BOLD).move_to([DISH_CENTERS[0][0], 1.62, 0])
        lbl_m = T("protein removed", size=28, color=CABLE_DARK, weight=BOLD).move_to([DISH_CENTERS[1][0], 1.62, 0])
        lbl_r = T("removed, then put back", size=24, color=PROT_COL, weight=BOLD).move_to([DISH_CENTERS[2][0], 1.62, 0])
        self.add(lbl_l, lbl_m, lbl_r)

        def build_dish_cell(center, active=True, show_arrows=True):
            sc = 0.72
            body = make_cell_body(center, scale=sc, fill_opacity=0.22, stroke_width=2.8)
            p_col = PAD_FILL if active else CABLE_GEL
            p_str = PAD_STROKE if active else CABLE_DARK
            fg, rg, pad_specs = make_pads_for_cell(center, scale=sc, color=p_col, stroke=p_str)
            beads_ref = generate_beads(center, DISH_R * 0.90, seed=19, n_rings=2)
            disps = compute_displacements(beads_ref, center, pad_specs, max_shift=0.30, sigma=0.72,
                                          field_center=center, field_r=DISH_R * 0.90)
            rings = VGroup(*[make_bead_ring(p, radius=0.056) for p in beads_ref])
            dots = VGroup(*[make_bead_dot(p + (d if show_arrows else ORIGIN), radius=0.048)
                            for p, d in zip(beads_ref, disps)])
            arrs = VGroup(*[make_shift_arrow(p, p + d, min_len=0.06, stroke_width=4.2, tip_len=0.11)
                            for p, d in zip(beads_ref, disps)]) if show_arrows else VGroup()
            return body, fg, rg, rings, dots, arrs, beads_ref, disps

        l_parts = build_dish_cell(DISH_CENTERS[0], active=True, show_arrows=True)
        m_parts = build_dish_cell(DISH_CENTERS[1], active=False, show_arrows=False)
        r_body, r_fg, r_rg, r_rings, r_dots, _, r_ref, r_disps = build_dish_cell(DISH_CENTERS[2], active=False, show_arrows=False)
        r_arrs = VGroup(*[make_shift_arrow(p, p + d, min_len=0.06, stroke_width=4.2, tip_len=0.11)
                          for p, d in zip(r_ref, r_disps)])

        for parts in (l_parts, m_parts):
            for m in parts[:6]:
                self.add(m)
        self.add(r_rings, r_dots, r_body, r_fg, r_rg)

        # Put the protein back onto the right cell
        self.at("puts the protein back")
        prot = RoundedRectangle(corner_radius=0.08, width=0.58, height=0.32,
                                fill_color=PROT_COL, fill_opacity=0.95, stroke_color=TEXT, stroke_width=2)
        prot.move_to(DISH_CENTERS[2] + UP * 1.15).set_z_index(25)
        self.play(FadeIn(prot), run_time=0.25)
        self.play(
            prot.animate.move_to(DISH_CENTERS[2]).scale(0.65),
            r_fg.animate.set_fill(PAD_FILL).set_stroke(PAD_STROKE),
            r_rg.animate.set_fill(PAD_FILL).set_stroke(PAD_STROKE),
            run_time=0.85,
        )

        # Outcome 1: arrows return -> MINT check + likely cause: protein loss
        self.at("if the arrows return")
        self.play(
            *[d.animate.move_to(p + dd) for d, p, dd in zip(r_dots, r_ref, r_disps)],
            *[Create(a) for a in r_arrs if len(a) > 0],
            run_time=1.0,
        )
        chk = VGroup(
            Line([-0.14, 0.0, 0], [-0.03, -0.12, 0], color=CHECK_COL, stroke_width=5),
            Line([-0.03, -0.12, 0], [0.18, 0.14, 0], color=CHECK_COL, stroke_width=5),
        )
        o1_tag = T("if arrows return", size=22, color=TEXT)
        o1_txt = T("likely cause: protein loss", size=24, color=CHECK_COL, weight=BOLD)
        o1 = VGroup(o1_tag, VGroup(chk, o1_txt).arrange(RIGHT, buff=0.14)).arrange(DOWN, buff=0.10)
        o1.move_to([-2.70, -2.92, 0])
        self.play(FadeIn(o1, shift=UP * 0.12), run_time=0.7)

        # Outcome 2: if still missing -> mini icon + cause unclear (no check, no cross)
        self.at("if they stay missing")
        o2_tag = T("if still missing", size=22, color=TEXT)
        mini_c = np.array([1.45, -3.02, 0.0])
        mini_cell = make_cell_body(mini_c, scale=0.22, fill_opacity=0.28, stroke_width=2.0)
        mini_beads = VGroup(*[
            make_bead_ring(mini_c + np.array([dx, dy, 0]), radius=0.05)
            for dx, dy in ((-0.26, 0.12), (0.0, 0.22), (0.26, 0.08), (-0.18, -0.18), (0.20, -0.16))
        ])
        mini_icon = VGroup(mini_cell, mini_beads)
        o2_txt = T("cause unclear", size=24, color=CABLE_DARK, weight=BOLD)
        o2_row = VGroup(mini_icon, o2_txt).arrange(RIGHT, buff=0.18)
        o2 = VGroup(o2_tag, o2_row).arrange(DOWN, buff=0.08).move_to([2.65, -2.92, 0])
        self.play(FadeIn(o2, shift=UP * 0.12), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S13: What the method enabled (Graduate)
class S13GradEnabled(SpokenScene):
    def construct(self):
        plate = add_plate(PLATE_MICROSCOPE)
        self.add(plate)
        badge = level_badge(3)
        self.add(badge)

        ic_c = np.array([3.95, 0.25, 0.0])
        slide_t = ValueTracker(0.0)

        # 1. Clutch model: teal cell with gray cable sliding rearward over amber pad
        self.at("clutch model")
        cell = make_cell_body(ic_c, scale=0.72)
        pad = make_pad(ic_c + np.array([0.42, -0.18, 0.0]), angle=0.0, length=0.48, width=0.18)
        lbl1 = T("clutch model", size=30, color=TEAL, weight=BOLD).move_to(ic_c + DOWN * 1.15)

        def clutch_cable():
            dx = -0.35 * (slide_t.get_value() % 1.0)
            y = ic_c[1] + 0.08
            segs = VGroup(*[
                Line([ic_c[0] - 0.55 + i * 0.34 + dx, y, 0],
                     [ic_c[0] - 0.35 + i * 0.34 + dx, y, 0],
                     color=CABLE_GEL, stroke_width=6)
                for i in range(4)
            ])
            return segs.set_z_index(16)

        cable_mob = always_redraw(clutch_cable)
        g1 = VGroup(cell, pad, lbl1)
        self.play(FadeIn(g1), run_time=0.45)
        self.add(cable_mob)
        self.play(slide_t.animate.set_value(1.8), run_time=1.4, rate_func=linear)

        # 2. Traction stress vs. cable speed: fast leftward dashed gray cable streaks above distinct non-coral stress patch/bar
        self.at("compare modeled")
        self.play(FadeOut(g1), FadeOut(cable_mob), run_time=0.35)
        t2 = ValueTracker(0.0)

        def streaks():
            off = -0.55 * (t2.get_value() % 1.0)
            g = VGroup()
            for row, yy in enumerate((0.92, 0.64)):
                for k in range(3):
                    x0 = ic_c[0] - 1.1 + k * 0.90 + off
                    g.add(Line([x0, yy, 0], [x0 + 0.48, yy, 0], color=CABLE_DARK, stroke_width=6.0))
            return g

        s_mob = always_redraw(streaks)

        # Distinct white/slate modeled traction-stress magnitude patch (force per area, non-coral)
        patch_w, patch_h = 2.15, 0.44
        patch_c = np.array([ic_c[0], -0.22, 0.0])
        stress_frame = RoundedRectangle(
            corner_radius=0.08, width=patch_w, height=patch_h,
            fill_color="#3A4554", fill_opacity=0.92, stroke_color=TEXT, stroke_width=2.5,
        ).move_to(patch_c)
        stress_ticks = VGroup(*[
            Line(
                [patch_c[0] - patch_w / 2 + i * (patch_w / 4), patch_c[1] - patch_h / 2, 0],
                [patch_c[0] - patch_w / 2 + i * (patch_w / 4), patch_c[1] + patch_h / 2, 0],
                color=CABLE_DARK, stroke_width=1.8, stroke_opacity=0.65,
            )
            for i in range(1, 4)
        ])
        bar_left = patch_c[0] - patch_w / 2 + 0.08
        max_bar_w = patch_w - 0.16

        def stress_bar_mob():
            frac = 0.25 + 0.55 * min(t2.get_value() / 1.4, 1.0)
            bw = max(0.18, max_bar_w * frac)
            return RoundedRectangle(
                corner_radius=0.05, width=bw, height=patch_h - 0.16,
                fill_color=TEXT, fill_opacity=0.88, stroke_width=0,
            ).move_to([bar_left + bw / 2, patch_c[1], 0])

        stress_bar = always_redraw(stress_bar_mob)
        stress_group = VGroup(stress_frame, stress_ticks)
        lbl2 = fit_text(
            "traction stress vs.\ncable speed",
            max_w=4.2, size=26, color=TEXT, weight=BOLD,
        ).move_to(ic_c + DOWN * 1.18)

        self.add(s_mob)
        self.play(FadeIn(stress_group), FadeIn(lbl2), run_time=0.25)
        self.add(stress_bar)
        self.play(t2.animate.set_value(2.2), run_time=1.55, rate_func=linear)
        self.play(FadeOut(s_mob), FadeOut(stress_bar), FadeOut(stress_group), FadeOut(lbl2), run_time=0.35)
        self.finish()


# ------------------------------------------------------------------ S14: Close (full HopLadder + inset)
class S14Close(SpokenScene):
    def construct(self):
        plate = add_plate(PLATE_MICROSCOPE)
        self.add(plate)

        # Dark scrim over the left half so the full HopLadder reads cleanly
        scrim = Rectangle(width=8.6, height=config.frame_height + 0.2,
                          fill_color=BG, fill_opacity=0.72, stroke_width=0).move_to([-2.9, 0, 0])
        scrim.set_z_index(-5)
        self.add(scrim)

        # Full HopLadder at frame left, here = 3 (Graduate)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3, x=-5.85, y_bottom=-2.85, spacing=1.52, text_w=6.2,
            hex_h=0.72, level_size=22, title_size=24, note_size=22,
        )
        lad.set_z_index(10)
        self.add(lad)

        # Right-third inset returning from opening
        inset_c = np.array([4.05, 0.05, 0.0])
        inset_r = 1.85
        inset = make_inset(inset_c, inset_r)
        cell_body = make_cell_body(inset_c, scale=0.58, fill_opacity=0.28, stroke_width=3.0)
        fg, rg, pad_specs = make_pads_for_cell(inset_c, scale=0.58)
        beads_ref = generate_beads(inset_c, inset_r * 0.90, seed=7, n_rings=2)
        disps = compute_displacements(beads_ref, inset_c, pad_specs, max_shift=0.30, sigma=0.62,
                                      field_center=inset_c, field_r=inset_r * 0.90)
        rings = VGroup(*[make_bead_ring(p, radius=0.055) for p in beads_ref])
        dots = VGroup(*[make_bead_dot(p + d, radius=0.048) for p, d in zip(beads_ref, disps)])
        arrs = VGroup(*[make_shift_arrow(p, p + d, min_len=0.06, stroke_width=4.2, tip_len=0.11)
                        for p, d in zip(beads_ref, disps)])
        qchip = mystery_chip("?", pos=inset_c + np.array([0.95, 0.95, 0.0]), size=32)

        self.add(inset, cell_body, fg, rg, qchip)

        # Single-word cues specified in TASK.md (exact order: "a", "pull", "but", "in")
        self.at("a")
        self.play(FadeIn(lad.fill(0, "A gel works like a scale")), run_time=0.45)

        self.at("pull")
        self.play(FadeIn(lad.fill(1, "Grip pads drag beads in gel")), run_time=0.45)

        self.at("but")
        self.play(
            FadeOut(qchip),
            FadeIn(lad.fill(2, "Arrows map bead displacement")),
            FadeIn(rings), FadeIn(dots),
            run_time=0.50,
        )

        self.at("soft")
        self.play(
            FadeIn(lad.fill(3, "Put the protein back to check")),
            *[Create(a) for a in arrs if len(a) > 0],
            run_time=0.70,
        )
        self.finish()


# ------------------------------------------------------------------ S15: Standard EndCard
class S15End(EndCard):
    LINE = "A cell's pull is invisible, but beads in soft gel show where and how hard."
