# COLOUR MAP (fixed for the whole film; one colour per concept)
#   FLOWER_TEAL (#3FB8C0) : the wildflower — sighting pins, chart dots, climate-envelope box,
#                           painted map squares (solid) and projected squares (dashed TEAL)
#   WARM_CORAL  (#F07058) : warmth — x axis, warming arrow, warmth slider, exiting squares flash, thermometer
#   RAIN_BLUE   (#4DA6FF) : rain — y axis, rain slider
#   HELD_GOLD   (#D4A843) : held-back sightings (College only) & level-badge current rung/label
#   EMPTY_GRAY  (#B8BFC9) : spots surveyed and found empty (College only)
#   NBR_PURPLE  (#A77BDB) : wetter neighbor slopes & climates with no sightings (Graduate only)
#   WILT_BROWN  (#9B7B5C) : wilted / dead sprouts (Graduate seed plots only)
#   TEXT/WHITE  (#E8EAF0) : thin map grid lines, neutral labels, question chips, check/X marks
#   SLATE       (#242D39) : matches the plates' empty slate panel / sky
#
# ONE WORLD CARRIED THROUGH THE FILM:
#   One wildflower on one broad main mountain, with a smaller, wetter neighbor peak across a valley.
#   Top-down plate_map fills the left two thirds (x = -7.11..2.09); a 14 x 14 grid computes schematic
#   warmth (falls with elevation) and rain (higher across the valley stream) per square. The chart in
#   the empty right slate third (x = 2.09..7.11) plots those exact same values, labeled "schematic".
#
# SCENE-BY-SCENE: WHAT CHANGES ON SCREEN (and what it is computed from)
#   s00_hook         : 24 TEAL pins drop in turn onto the main meadow belt; 3 '?' chips pop; CORAL thermometer fills upward.
#   s01_title        : Standard TitleCard.
#   s02_g7_filter    : Side view cross-fades to plate_map; pins land; pins send ticks to warmth/rain sliders; handles slide to min..max; 14x14 grid matches light up TEAL (0 on neighbor).
#   s03_hs_match     : Hex hops Grade 7->High school; glow fades; odd-year stray tick flickers & fades; sliders rotate into x/y chart axes; pins fly to computed (warmth, rain) dots.
#   s04_hs_box       : Vertical min/max warmth lines + horizontal min/max rain lines form the TEAL climate-envelope box; axis handles move to match the box edges.
#   s05_hs_paint     : White scan line sweeps 14x14 grid row-by-row; each square sends a white dot to chart; squares inside box fill TEAL.
#   s06_hs_warm      : Warming arrow appears; white square-dots shift +2.6 C right (rain fixed); exiting squares flash CORAL & unpaint; entering cooler squares light dashed TEAL; band climbs uphill.
#   s07_hs_uses      : Map dims to 40%; 3 neutral icon+label vignettes (refuge shield, field+CORAL thermometer, zone+cross) pop & pulse in turn, then clear as map returns bright.
#   s08_col_check    : Hex hops High school->College; 10 pins turn GOLD & leave chart; box shrinks from remaining 14 dots; map repaints thinner; 10 GRAY empty spots appear & check/blink.
#   s09_col_predict  : Map splits into side-by-side Map A (thin ring) and Map B (all painted TEAL); identical 10 GOLD + 10 GRAY markers; tally board fills A:9/10, A:2/10, B:20; question banner.
#   s10_pause        : PredictPause holds both maps, 20 markers, tally board, question banner + 4.5 s countdown ring.
#   s11_col_answer   : Map A frames TEAL; wrong empty spots get white X; caught GOLD + blank GRAY get white checks; tallies complete A: 9 + 8 = 17 of 20, B: 10 + 0 = 10 of 20.
#   s12_grad_limit   : Hex hops College->Graduate; full map/box restored; dashed TEAL arrow fades across valley with PURPLE '?'; neighbor squares outline PURPLE & fly dots above the box.
#   s13_grad_control : Cross-fade to plate_seedplots; seeds drop into both plots; meadow sprouts grow; then control fails (droop to WILT_BROWN, 'control failed', test dimmed 'test tells nothing').
#   s14_grad_read    : Both plots sprout; Outcome 1: wet slope wilts ('likely keeps it out'); Outcome 2: wet slope regrows & multiplies over Year 1..3 ('likely never reached'); map inset fills neighbor TEAL.
#   s15_grad_enabled : plate_map dims to 40%; 3 neutral icon+label vignettes (Köppen-Geiger grid, range-shift mountain+lat, invasive coastline+pin) pop & pulse, then clear.
#   s16_close        : plate_map at full brightness with TEAL ring + PURPLE neighbor squares; badge grows into full HopLadder; 4 rungs fill on spoken cues; arrow & PURPLE '?' pulse.
#   s17_end          : Standard EndCard with exact take-home line.

import numpy as np
from pathlib import Path
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ palette
FLOWER_TEAL = "#3FB8C0"
WARM_CORAL = "#F07058"
RAIN_BLUE = "#4DA6FF"
HELD_GOLD = "#D4A843"
EMPTY_GRAY = "#B8BFC9"
NBR_PURPLE = "#A77BDB"
WILT_BROWN = "#9B7B5C"
SLATE = "#242D39"

MEDIA = Path(__file__).resolve().parent / "media"
LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]

# ------------------------------------------------------------------ climate model (deterministic)
GRID_N = 14
GX0, GX1 = -6.35, 1.91
GY0, GY1 = -3.60, 3.60
DW = (GX1 - GX0) / GRID_N
DH = (GY1 - GY0) / GRID_N

MAIN_C = np.array([-3.20, 0.50])
NBR_C = np.array([0.65, 2.55])
WARM_SHIFT = 2.6  # schematic warming scenario step (C), rain held fixed


def sq_center(r, c):
    return np.array([GX0 + (c + 0.5) * DW, GY1 - (r + 0.5) * DH, 0.0])


def climate(x, y):
    e_main = np.exp(-(((x - MAIN_C[0]) / 2.25) ** 2 + ((y - MAIN_C[1]) / 2.05) ** 2))
    e_nbr = 0.78 * np.exp(-(((x - NBR_C[0]) / 1.55) ** 2 + ((y - NBR_C[1]) / 1.40) ** 2))
    elev = max(e_main, e_nbr)
    warmth = 22.0 - 16.0 * elev + 0.25 * np.sin(x * 1.1 + y * 0.7)
    rain_step = 1.0 / (1.0 + np.exp(-2.6 * (x + 0.68 * y - 0.18)))
    rain = 62.0 + 18.0 * elev + 58.0 * rain_step + 2.0 * np.cos(x * 0.9 - y * 1.1)
    return float(warmth), float(rain)


def in_box(w, rn, box):
    return box[0] <= w <= box[1] and box[2] <= rn <= box[3]


def _build_world_data():
    rng = np.random.default_rng(7)
    squares = []
    for r in range(GRID_N):
        for c in range(GRID_N):
            p = sq_center(r, c)
            w, rn = climate(p[0], p[1])
            squares.append((r, c, p, w, rn))

    # 24 sighting pins scattered around the main mountain meadow ring (avoiding badge box)
    candidates = []
    for r, c, p, w, rn in squares:
        x, y = p[0], p[1]
        if x < -3.4 and y > 1.55:
            continue
        e_main = np.exp(-(((x - MAIN_C[0]) / 2.25) ** 2 + ((y - MAIN_C[1]) / 2.05) ** 2))
        rain_step = 1.0 / (1.0 + np.exp(-2.6 * (x + 0.68 * y - 0.18)))
        if 0.29 <= e_main <= 0.56 and rain_step < 0.12:
            candidates.append((r, c, x, y, w, rn))

    angles = [np.arctan2(y - MAIN_C[1], x - MAIN_C[0]) for (_, _, x, y, _, _) in candidates]
    order = np.argsort(angles)
    idxs = np.linspace(0, len(order) - 1, 24).round().astype(int)
    pins = []
    for idx_k, i in enumerate(idxs):
        r, c, x, y, sw, sr = candidates[order[i]]
        if idx_k == 4:
            # Place one duplicate meadow-ring pin on (8,6) so train_box naturally covers 2 unoccupied visible cells
            r, c = 8, 6
            sp = sq_center(r, c)
            x, y = sp[0], sp[1]
            sw, sr = climate(x, y)
            px, py = x, y
        else:
            px = x + float(rng.uniform(-0.12, 0.12))
            py = y + float(rng.uniform(-0.10, 0.10))
            if px < -3.45 and py > 1.60:
                px, py = x, y
        # Assign every sighting pin the warmth and rain of its containing grid square
        pins.append((np.array([px, py, 0.0]), sw, sr, r, c))

    full_box = (
        min(p[1] for p in pins),
        max(p[1] for p in pins),
        min(p[2] for p in pins),
        max(p[2] for p in pins),
    )

    # Verify every sighting's containing grid square falls inside full_box
    assert all(in_box(p[1], p[2], full_box) for p in pins), "Sighting square outside full_box"

    # Hold out entire grid squares (no gold pin shares a cell with any teal training pin),
    # keeping cell (4,1) as the single warmest held-back pin outside train_box and cell (7,1) in training.
    held_idx = [0, 2, 7, 9, 10, 14, 15, 18, 21, 22]
    held_cells = {(pins[i][3], pins[i][4]) for i in held_idx}
    train_pins = [p for p in pins if (p[3], p[4]) not in held_cells]
    held_pins = [p for p in pins if (p[3], p[4]) in held_cells]
    train_cells = {(p[3], p[4]) for p in train_pins}
    assert len(held_pins) == 10, f"Expected 10 held-back pins, got {len(held_pins)}"
    assert not (held_cells & train_cells), f"Shared cells between train and held: {held_cells & train_cells}"
    train_box = (
        min(p[1] for p in train_pins),
        max(p[1] for p in train_pins),
        min(p[2] for p in train_pins),
        max(p[2] for p in train_pins),
    )
    assert all(in_box(p[1], p[2], train_box) for p in train_pins), "Training square outside train_box"

    # Verify held-back pins: 9 inside, 1 outside
    held_in = [in_box(p[1], p[2], train_box) for p in held_pins]
    assert sum(held_in) == 9, f"Expected 9 held-back inside, got {sum(held_in)}"

    # Choose 10 surveyed-empty spots on the main mountain (none on neighbor peak):
    # EXACTLY 2 inside train_box and 8 outside (warm valley floor + rocky summit)
    in_cands, out_cands = [], []
    for r, c, p, w, rn in squares:
        x, y = p[0], p[1]
        if x < -3.4 and y > 1.55:
            continue
        rain_step = 1.0 / (1.0 + np.exp(-2.6 * (x + 0.68 * y - 0.18)))
        if rain_step > 0.20:
            continue
        # Stay well clear of pins
        if any(np.linalg.norm(p[:2] - pin[0][:2]) < 0.42 for pin in pins):
            continue
        if in_box(w, rn, train_box):
            in_cands.append((p, w, rn, r, c))
        else:
            e_main = np.exp(-(((x - MAIN_C[0]) / 2.25) ** 2 + ((y - MAIN_C[1]) / 2.05) ** 2))
            if (e_main > 0.72) or (0.06 < e_main < 0.20 and x < 1.2 and y > -3.1 and y < 2.6):
                out_cands.append((p, w, rn, r, c))

    # Pick 2 inside (spread apart) and 8 outside (mix of summit and valley floor)
    empty_in = [in_cands[0], in_cands[len(in_cands) // 2]]
    out_summit = [q for q in out_cands if np.linalg.norm(q[0][:2] - MAIN_C) < 1.35]
    out_low = [q for q in out_cands if np.linalg.norm(q[0][:2] - MAIN_C) >= 1.35]
    sel_s = [out_summit[int(i)] for i in np.linspace(0, len(out_summit) - 1, 3)]
    sel_l = [out_low[int(i)] for i in np.linspace(0, len(out_low) - 1, 5)]
    empty_spots = empty_in + sel_s + sel_l
    empty_in_flags = [in_box(q[1], q[2], train_box) for q in empty_spots]
    assert sum(empty_in_flags) == 2, f"Expected 2 empty inside, got {sum(empty_in_flags)}"

    # Neighbor peak middle-slope squares (PURPLE dashed) with warmth inside full_box and rain well above
    nbr_purple = []
    for r, c, p, w, rn in squares:
        is_nbr = (p[0] + 0.68 * p[1] > 0.55) and (p[1] > 0.90)
        if is_nbr and (full_box[0] <= w <= full_box[1]) and (rn > full_box[3] + 15):
            nbr_purple.append((r, c, p, w, rn))

    # Verify neighbor peak has 0 painted squares in full_box
    nbr_painted = sum(
        1 for r, c, p, w, rn in squares
        if (p[0] + 0.68 * p[1] > 0.55) and (p[1] > 0.90) and in_box(w, rn, full_box)
    )
    assert nbr_painted == 0, f"Expected 0 neighbor painted, got {nbr_painted}"

    return squares, pins, full_box, train_pins, held_pins, held_in, train_box, empty_spots, empty_in_flags, nbr_purple


(
    SQUARES,
    PINS,
    FULL_BOX,
    TRAIN_PINS,
    HELD_PINS,
    HELD_IN,
    TRAIN_BOX,
    EMPTY_SPOTS,
    EMPTY_IN_FLAGS,
    NBR_SQUARES,
) = _build_world_data()

# Chart region in the right slate panel (x = 2.09..7.11; keep top-right corner clear)
CHART_BOX = (2.82, 6.32, -1.35, 1.85)
CHART_XR = (6.0, 23.0)
CHART_YR = (52.0, 152.0)


def plate_img(filename, opacity=1.0):
    img = ImageMobject(str(MEDIA / filename))
    img.set_height(config.frame_height)
    img.move_to(ORIGIN)
    img.set_opacity(opacity)
    img.set_z_index(-20)
    return img


# ------------------------------------------------------------------ level badge
def level_badge(level_index):
    """Mini HopLadder badge fixed in x -6.3..-3.6, y 1.7..3.5 (top-left corner)."""
    x = -5.88
    y_bot = 1.92
    dy = 0.36
    half = 0.19

    # Subtle dark slate backing so the badge and Hex read cleanly inside the box
    bg = RoundedRectangle(
        corner_radius=0.14, width=2.68, height=1.74,
        fill_color=SLATE, fill_opacity=0.84,
        stroke_color=TEXT, stroke_width=1.2, stroke_opacity=0.35,
    ).move_to([-4.95, 2.62, 0])
    bg.layout_ok = True

    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.12, 0], [x + s * half, y_bot + 3 * dy + 0.24, 0],
             color=TEXT, stroke_width=2.8)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * dy, 0], [x + half, y_bot + i * dy, 0],
             color=TEXT, stroke_width=3.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line(
        [x - half * 0.9, y_bot + level_index * dy, 0],
        [x + half * 0.9, y_bot + level_index * dy, 0],
        color=HELD_GOLD, stroke_width=4.5,
    )
    gold.layout_ok = True

    hx = hex_mascot(0.40)
    hx.move_to([x, y_bot + level_index * dy + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    lab = T(LEVEL_NAMES[level_index], size=32, color=HELD_GOLD, weight=BOLD)
    fit(lab, max_w=1.84)
    lab.move_to([x + half + 0.14, y_bot + 1.5 * dy, 0], aligned_edge=LEFT)
    lab.layout_ok = True

    g = VGroup(bg, rails, rungs, gold, hx, lab)
    g.bg = bg
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = lab
    g.x = x
    g.y_bot = y_bot
    g.dy = dy
    g.half = half
    g.level_index = level_index
    g.set_z_index(40)
    return g


def hop_badge(scene, badge, new_idx, run_time=0.6):
    """Hex arcs up one rung, gold moves up, level name swaps, single 1.12x pulse."""
    target_y = badge.y_bot + new_idx * badge.dy
    target_hx = np.array([badge.x, target_y + badge.hex.height / 2 + 0.03, 0])
    new_lab = T(LEVEL_NAMES[new_idx], size=32, color=HELD_GOLD, weight=BOLD)
    fit(new_lab, max_w=1.84)
    new_lab.move_to([badge.x + badge.half + 0.14, badge.y_bot + 1.5 * badge.dy, 0], aligned_edge=LEFT)
    new_lab.layout_ok = True
    new_lab.set_z_index(41)

    scene.play(
        badge.hex.animate(path_arc=-0.95).move_to(target_hx),
        badge.gold.animate.move_to([badge.x, target_y, 0]),
        swap(badge.label, new_lab),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_lab
    badge.level_index = new_idx
    badge.submobjects[-1] = new_lab
    scene.play(badge.animate.scale(1.12), rate_func=there_and_back, run_time=0.22)


# ------------------------------------------------------------------ map & markers
def map_pin(pos, color=FLOWER_TEAL, scale=1.0, z=10):
    """Small crisp teardrop/dot map pin."""
    head = Circle(radius=0.095 * scale, fill_color=color, fill_opacity=1.0,
                  stroke_color="#0F141B", stroke_width=1.8 * scale)
    ring = Dot(radius=0.032 * scale, color="#0F141B")
    pin = VGroup(head, ring).move_to(pos)
    pin.set_z_index(z)
    pin.layout_ok = True
    return pin


def empty_ring(pos, color=EMPTY_GRAY, scale=1.0, z=10):
    c = Circle(radius=0.10 * scale, stroke_color=color, stroke_width=3.0 * scale,
               fill_color="#0F141B", fill_opacity=0.25)
    c.move_to(pos)
    c.set_z_index(z)
    c.layout_ok = True
    return c


def check_mark(pos, color=TEXT, scale=1.0, z=18):
    m = VGroup(
        Line([-0.065, -0.005, 0], [-0.015, -0.06, 0], color=color, stroke_width=3.0 * scale),
        Line([-0.015, -0.06, 0], [0.075, 0.065, 0], color=color, stroke_width=3.0 * scale),
    ).move_to(pos + np.array([0.13 * scale, 0.12 * scale, 0]))
    m.set_z_index(z)
    m.layout_ok = True
    return m


def x_mark(pos, color=TEXT, scale=1.0, z=18):
    m = VGroup(
        Line([-0.055, -0.055, 0], [0.055, 0.055, 0], color=color, stroke_width=3.0 * scale),
        Line([-0.055, 0.055, 0], [0.055, -0.055, 0], color=color, stroke_width=3.0 * scale),
    ).move_to(pos + np.array([0.13 * scale, 0.12 * scale, 0]))
    m.set_z_index(z)
    m.layout_ok = True
    return m


def make_grid(stroke_opacity=0.28):
    lines = VGroup()
    for r in range(GRID_N + 1):
        y = GY1 - r * DH
        lines.add(Line([GX0, y, 0], [GX1, y, 0], color=TEXT, stroke_width=0.9, stroke_opacity=stroke_opacity))
    for c in range(GRID_N + 1):
        x = GX0 + c * DW
        lines.add(Line([x, GY0, 0], [x, GY1, 0], color=TEXT, stroke_width=0.9, stroke_opacity=stroke_opacity))
    lines.set_z_index(3)
    for l in lines:
        l.layout_ok = True
    return lines


def make_square(r, c, fill_color=FLOWER_TEAL, fill_opacity=0.42, stroke_color=FLOWER_TEAL,
                stroke_width=1.4, dashed=False, z=5):
    p = sq_center(r, c)
    rect = Rectangle(
        width=DW * 0.96, height=DH * 0.96,
        fill_color=fill_color, fill_opacity=fill_opacity,
        stroke_color=stroke_color, stroke_width=stroke_width,
    ).move_to(p)
    if dashed:
        dash = DashedVMobject(
            Rectangle(width=DW * 0.94, height=DH * 0.94, stroke_color=stroke_color, stroke_width=stroke_width + 0.5),
            num_dashes=12, dashed_ratio=0.55,
        ).move_to(p)
        dash.set_z_index(z + 1)
        dash.layout_ok = True
        rect.set_stroke(width=0)
        rect.set_z_index(z)
        rect.layout_ok = True
        return VGroup(rect, dash)
    rect.set_z_index(z)
    rect.layout_ok = True
    return rect


def painted_squares(box, fill_opacity=0.42, dashed=False, color=FLOWER_TEAL):
    g = VGroup()
    for r, c, p, w, rn in SQUARES:
        if in_box(w, rn, box):
            sq = make_square(r, c, fill_color=color, fill_opacity=fill_opacity,
                             stroke_color=color, stroke_width=1.2, dashed=dashed)
            g.add(sq)
    return g


def neighbor_purple_squares(with_q=False, filled_teal=False):
    g = VGroup()
    qs = VGroup()
    for r, c, p, w, rn in NBR_SQUARES:
        fill_c = FLOWER_TEAL if filled_teal else NBR_PURPLE
        fill_op = 0.36 if filled_teal else 0.10
        sq = make_square(r, c, fill_color=fill_c, fill_opacity=fill_op,
                         stroke_color=NBR_PURPLE, stroke_width=2.0, dashed=True, z=6)
        g.add(sq)
        if with_q:
            q = T("?", size=22, color=NBR_PURPLE, weight=BOLD).move_to(p)
            q.set_z_index(9)
            q.layout_ok = True
            qs.add(q)
    return (g, qs) if with_q else g


def make_all_pins(color=FLOWER_TEAL):
    return VGroup(*[map_pin(p[0], color=color) for p in PINS])


def make_chart():
    """Schematic warmth vs rain chart in the right slate third."""
    P = Plot(
        box=CHART_BOX, xr=CHART_XR, yr=CHART_YR,
        xticks=[], yticks=[],
        color=TEXT, size=22, label_size=26, stroke=2.8,
    )
    # Recolor axes to concept colors
    P.axes[0].set_color(WARM_CORAL)
    P.axes[1].set_color(RAIN_BLUE)
    x_lab = T("warmth", size=28, color=WARM_CORAL, weight=BOLD).move_to(
        [(CHART_BOX[0] + CHART_BOX[1]) / 2, CHART_BOX[2] - 0.36, 0]
    )
    y_lab = T("rain", size=28, color=RAIN_BLUE, weight=BOLD).move_to(
        [CHART_BOX[0] - 0.05, CHART_BOX[3] + 0.30, 0], aligned_edge=LEFT
    )
    stag = T("schematic", size=22, color=TEXT).move_to(
        [CHART_BOX[1] - 0.02, CHART_BOX[3] + 0.30, 0], aligned_edge=RIGHT
    )
    P.add(x_lab, y_lab, stag)
    P.x_lab = x_lab
    P.y_lab = y_lab
    P.stag = stag
    P.set_z_index(12)
    return P


def chart_dots(P, pins=PINS, color=FLOWER_TEAL, radius=0.068):
    g = VGroup(*[
        Dot(P.pt(w, rn), radius=radius, color=color).set_z_index(15)
        for (_, w, rn, _, _) in pins
    ])
    for d in g:
        d.layout_ok = True
    return g


def chart_box_rect(P, box, fill_opacity=0.18, color=FLOWER_TEAL, stroke_width=3.0):
    p_bl = P.pt(box[0], box[2])
    p_tr = P.pt(box[1], box[3])
    w = p_tr[0] - p_bl[0]
    h = p_tr[1] - p_bl[1]
    rect = Rectangle(
        width=w, height=h,
        fill_color=color, fill_opacity=fill_opacity,
        stroke_color=color, stroke_width=stroke_width,
    ).move_to((p_bl + p_tr) / 2)
    rect.set_z_index(14)
    rect.layout_ok = True
    return rect


def make_sliders():
    """Filter panel with CORAL warmth slider (top) and BLUE rain slider (bottom)."""
    x0, x1 = 2.85, 6.18
    yw, yr = 0.65, -0.75
    panel = RoundedRectangle(
        corner_radius=0.18, width=3.95, height=2.95,
        fill_color="#1A222C", fill_opacity=0.88,
        stroke_color=TEXT, stroke_width=1.6, stroke_opacity=0.35,
    ).move_to([4.52, -0.05, 0])
    panel.layout_ok = True

    w_track = Line([x0, yw, 0], [x1, yw, 0], color=WARM_CORAL, stroke_width=5)
    r_track = Line([x0, yr, 0], [x1, yr, 0], color=RAIN_BLUE, stroke_width=5)
    w_lab = T("warmth", size=28, color=WARM_CORAL, weight=BOLD).move_to([x0, yw + 0.42, 0], aligned_edge=LEFT)
    r_lab = T("rain", size=28, color=RAIN_BLUE, weight=BOLD).move_to([x0, yr + 0.42, 0], aligned_edge=LEFT)

    wl_h = Circle(radius=0.13, fill_color=WARM_CORAL, fill_opacity=1.0, stroke_color=TEXT, stroke_width=2).move_to([x0, yw, 0])
    wr_h = Circle(radius=0.13, fill_color=WARM_CORAL, fill_opacity=1.0, stroke_color=TEXT, stroke_width=2).move_to([x1, yw, 0])
    rl_h = Circle(radius=0.13, fill_color=RAIN_BLUE, fill_opacity=1.0, stroke_color=TEXT, stroke_width=2).move_to([x0, yr, 0])
    rr_h = Circle(radius=0.13, fill_color=RAIN_BLUE, fill_opacity=1.0, stroke_color=TEXT, stroke_width=2).move_to([x1, yr, 0])
    for m in (wl_h, wr_h, rl_h, rr_h):
        m.layout_ok = True

    g = VGroup(panel, w_track, r_track, w_lab, r_lab, wl_h, wr_h, rl_h, rr_h)
    g.panel = panel
    g.w_track, g.r_track = w_track, r_track
    g.w_lab, g.r_lab = w_lab, r_lab
    g.wl_h, g.wr_h = wl_h, wr_h
    g.rl_h, g.rr_h = rl_h, rr_h
    g.x0, g.x1, g.yw, g.yr = x0, x1, yw, yr
    g.set_z_index(12)
    return g


def w_to_slider_x(w, x0=2.85, x1=6.18):
    return x0 + (w - CHART_XR[0]) / (CHART_XR[1] - CHART_XR[0]) * (x1 - x0)


def r_to_slider_x(rn, x0=2.85, x1=6.18):
    return x0 + (rn - CHART_YR[0]) / (CHART_YR[1] - CHART_YR[0]) * (x1 - x0)


def make_valley_arrow():
    """Dashed TEAL arrow fading out partway across the valley floor with a small PURPLE '?'."""
    start = np.array([-1.25, 0.70, 0])
    end = np.array([-0.22, 1.32, 0])
    dashed = DashedLine(start, end, dash_length=0.14, dashed_ratio=0.55, color=FLOWER_TEAL, stroke_width=4.0)
    tip = Triangle(fill_color=FLOWER_TEAL, fill_opacity=0.65, stroke_width=0).scale(0.11).rotate(-0.98).move_to(end)
    q = T("?", size=30, color=NBR_PURPLE, weight=BOLD).move_to(end + np.array([0.24, 0.14, 0]))
    q.layout_ok = True
    g = VGroup(dashed, tip, q)
    g.set_z_index(16)
    return g


# ------------------------------------------------------------------ seed plot helpers (s13, s14)
LEFT_PLOT_CORNERS = [
    np.array([-5.25, -0.88, 0]),
    np.array([-3.02, -1.12, 0]),
    np.array([-3.65, -2.02, 0]),
    np.array([-6.28, -1.55, 0]),
]
RIGHT_PLOT_CORNERS = [
    np.array([3.02, -1.12, 0]),
    np.array([5.25, -0.88, 0]),
    np.array([6.28, -1.55, 0]),
    np.array([3.65, -2.02, 0]),
]


def plot_points(corners, n=9, seed=11):
    """Bilinearly spaced points inside a perspective quad plot."""
    rng = np.random.default_rng(seed)
    c0, c1, c2, c3 = corners
    pts = []
    for u in [0.22, 0.50, 0.78]:
        for v in [0.25, 0.52, 0.79]:
            uu = np.clip(u + rng.uniform(-0.04, 0.04), 0.12, 0.88)
            vv = np.clip(v + rng.uniform(-0.04, 0.04), 0.12, 0.88)
            top = (1 - uu) * c0 + uu * c1
            bot = (1 - uu) * c3 + uu * c2
            pts.append((1 - vv) * top + vv * bot)
    return pts[:n]


def make_sprout(base, height=0.52, color=FLOWER_TEAL, droop=False):
    stem = Line(base, base + np.array([0.0, height, 0.0]), color=color, stroke_width=4.0)
    if droop:
        tip = base + np.array([0.22, height * 0.42, 0.0])
        stem = CubicBezier(
            base,
            base + np.array([0.02, height * 0.65, 0.0]),
            base + np.array([0.16, height * 0.72, 0.0]),
            tip,
            color=color, stroke_width=4.0,
        )
        l1 = Ellipse(width=0.18, height=0.075, fill_color=color, fill_opacity=0.9, stroke_width=0).rotate(-0.8).move_to(tip + np.array([-0.06, -0.05, 0]))
        l2 = Ellipse(width=0.18, height=0.075, fill_color=color, fill_opacity=0.9, stroke_width=0).rotate(-1.3).move_to(tip + np.array([0.04, -0.08, 0]))
    else:
        tip = base + np.array([0.0, height, 0.0])
        l1 = Ellipse(width=0.22, height=0.09, fill_color=color, fill_opacity=0.95, stroke_width=0).rotate(0.55).move_to(tip + np.array([-0.09, -0.04, 0]))
        l2 = Ellipse(width=0.22, height=0.09, fill_color=color, fill_opacity=0.95, stroke_width=0).rotate(-0.55).move_to(tip + np.array([0.09, -0.04, 0]))
    g = VGroup(stem, l1, l2)
    g.set_z_index(12)
    g.layout_ok = True
    return g


# ------------------------------------------------------------------ split map helper (s09, s10, s11)
def build_split_maps():
    """Two side-by-side copies of plate_map's mountain filling the left two thirds."""
    # Crop plate_map to just the painted map area (first 64.71% width)
    from PIL import Image
    import tempfile
    src = Image.open(MEDIA / "plate_map.png")
    crop_w = int(round(src.width * 0.6471))
    cropped_path = Path(tempfile.gettempdir()) / "sdm_plate_map_crop.png"
    src.crop((0, 0, crop_w, src.height)).save(cropped_path)

    panel_h = 4.65
    # Crop aspect is (0.6471 * 1672) / 941 = 1.150
    panel_w = panel_h * (crop_w / src.height)
    # Place Map A and Map B side-by-side in x = -6.75..+2.05 (width 8.80)
    panel_w = 4.15
    panel_h = panel_w / (crop_w / src.height)
    cA = np.array([-4.50, -0.25, 0.0])
    cB = np.array([-0.08, -0.25, 0.0])

    imgA = ImageMobject(str(cropped_path)).set_width(panel_w).move_to(cA).set_z_index(-10)
    imgB = ImageMobject(str(cropped_path)).set_width(panel_w).move_to(cB).set_z_index(-10)

    def to_panel(pt, center):
        # map original coords x in [-7.11, 2.09], y in [-4.0, 4.0] into panel
        fx = (pt[0] - (-7.111)) / 9.203
        fy = (pt[1] - (-4.0)) / 8.0
        return np.array([
            center[0] - panel_w / 2 + fx * panel_w,
            center[1] - panel_h / 2 + fy * panel_h,
            0.0,
        ])

    # Map A thin TEAL ring (from train_box)
    sqA = VGroup()
    for r, c, p, w, rn in SQUARES:
        if in_box(w, rn, TRAIN_BOX):
            q = Rectangle(
                width=DW * (panel_w / 9.203) * 0.96,
                height=DH * (panel_h / 8.0) * 0.96,
                fill_color=FLOWER_TEAL, fill_opacity=0.48,
                stroke_color=FLOWER_TEAL, stroke_width=0.9,
            ).move_to(to_panel(p, cA))
            q.set_z_index(-5)
            q.layout_ok = True
            sqA.add(q)

    # Map B whole mountain & neighbor peak painted TEAL (looser filter)
    ovB = Rectangle(
        width=panel_w, height=panel_h,
        fill_color=FLOWER_TEAL, fill_opacity=0.40,
        stroke_width=0,
    ).move_to(cB).set_z_index(-5)
    ovB.layout_ok = True

    # Identical 10 GOLD pins + 10 GRAY circles on both maps
    goldA = VGroup(*[map_pin(to_panel(p[0], cA), color=HELD_GOLD, scale=0.78, z=8) for p in HELD_PINS])
    goldB = VGroup(*[map_pin(to_panel(p[0], cB), color=HELD_GOLD, scale=0.78, z=8) for p in HELD_PINS])
    grayA = VGroup(*[empty_ring(to_panel(p[0], cA), color=EMPTY_GRAY, scale=0.78, z=8) for p in EMPTY_SPOTS])
    grayB = VGroup(*[empty_ring(to_panel(p[0], cB), color=EMPTY_GRAY, scale=0.78, z=8) for p in EMPTY_SPOTS])

    # Frames & headers
    frameA = Rectangle(width=panel_w, height=panel_h, stroke_color=TEXT, stroke_width=2.0, stroke_opacity=0.55).move_to(cA).set_z_index(12)
    frameB = Rectangle(width=panel_w, height=panel_h, stroke_color=TEXT, stroke_width=2.0, stroke_opacity=0.55).move_to(cB).set_z_index(12)
    frameA.layout_ok = True
    frameB.layout_ok = True

    lblA = T("Map A", size=28, color=TEXT, weight=BOLD).move_to([cA[0], cA[1] - panel_h / 2 - 0.34, 0])
    lblB = T("Map B", size=28, color=TEXT, weight=BOLD).move_to([cB[0], cB[1] - panel_h / 2 - 0.34, 0])
    subB = T("looser filter", size=24, color=FLOWER_TEAL).move_to([cB[0], cB[1] + panel_h / 2 + 0.28, 0])
    for m in (lblA, lblB, subB):
        m.set_z_index(15)

    # Right third tally board + 'schematic' tag
    stag = T("schematic", size=24, color=TEXT).move_to([4.50, 2.48, 0])
    title = T("Scorecard", size=30, color=TEXT, weight=BOLD).move_to([4.50, 1.96, 0])
    subhead = T("label match", size=22, color=TEXT).move_to([4.50, 1.56, 0])
    rule = Line([2.65, 1.32, 0], [6.35, 1.32, 0], color=TEXT, stroke_width=1.6, stroke_opacity=0.5)
    for m in (stag, title, subhead, rule):
        m.set_z_index(15)

    return {
        "imgA": imgA, "imgB": imgB,
        "sqA": sqA, "ovB": ovB,
        "goldA": goldA, "goldB": goldB,
        "grayA": grayA, "grayB": grayB,
        "frameA": frameA, "frameB": frameB,
        "lblA": lblA, "lblB": lblB, "subB": subB,
        "stag": stag, "title": title, "subhead": subhead, "rule": rule,
        "cA": cA, "cB": cB, "panel_w": panel_w, "panel_h": panel_h,
        "to_panel": to_panel,
    }


def make_tally_rows():
    r1 = T("A: 9 of 10 sightings", size=28, color=HELD_GOLD, weight=BOLD).move_to([2.65, 0.90, 0], aligned_edge=LEFT)
    r2 = T("A: 2 of 10 empty", size=28, color=EMPTY_GRAY, weight=BOLD).move_to([2.65, 0.26, 0], aligned_edge=LEFT)
    r3 = T("B: all 20 painted", size=28, color=FLOWER_TEAL, weight=BOLD).move_to([2.65, -0.38, 0], aligned_edge=LEFT)
    for m in (r1, r2, r3):
        m.set_z_index(15)
    return r1, r2, r3


# ================================================================== SCENES
class S00Hook(SpokenScene):
    def construct(self):
        bg = plate_img("plate_mountainside.png")
        self.add(bg)

        # ~24 TEAL pins on the main mountain's meadow belt
        rng = np.random.default_rng(19)
        pin_pts = []
        for i in range(24):
            t = i / 23.0
            x = -5.45 + t * 5.05 + rng.uniform(-0.14, 0.14)
            # meadow belt slopes gently down from left (-0.25) to right (-0.95)
            y = -0.25 - 0.65 * t + rng.uniform(-0.22, 0.22)
            pin_pts.append(np.array([x, y, 0.0]))
        pins = VGroup(*[map_pin(p, color=FLOWER_TEAL, scale=0.88) for p in pin_pts])

        self.at("found a wildflower")
        tag = T("wildflower sightings", size=28, color=FLOWER_TEAL, weight=BOLD).move_to([-1.05, 2.35, 0])
        leader = Line(tag.get_bottom() + DOWN * 0.08, np.array([-2.35, -0.15, 0]),
                      color=FLOWER_TEAL, stroke_width=2.2, stroke_opacity=0.85)
        leader.layout_ok = True
        self.play(
            LaggedStart(*[FadeIn(p, shift=DOWN * 0.28) for p in pins], lag_ratio=0.07),
            run_time=2.3,
        )
        self.play(FadeIn(tag), Create(leader), run_time=0.7)

        # Three white '?' chips pop in turn over other regions
        def qchip(pos):
            circ = Circle(radius=0.30, fill_color=SLATE, fill_opacity=0.88, stroke_color=TEXT, stroke_width=2.6)
            q = T("?", size=30, color=TEXT, weight=BOLD).move_to(circ)
            g = VGroup(circ, q).move_to(pos).set_z_index(18)
            g.layout_ok = True
            return g

        q_valley = qchip(np.array([0.05, -2.55, 0]))
        q_summit = qchip(np.array([-3.25, 1.35, 0]))
        q_nbr = qchip(np.array([5.45, 0.05, 0]))

        self.at("Where else could it grow")
        self.play(FadeIn(q_valley, scale=0.7), run_time=0.4)
        self.play(FadeIn(q_summit, scale=0.7), run_time=0.4)
        self.play(FadeIn(q_nbr, scale=0.7), run_time=0.4)

        # Small CORAL thermometer icon in the empty sky fills upward once
        self.at("as climate warms")
        tx, ty = 2.65, 2.05
        bulb = Circle(radius=0.18, fill_color=WARM_CORAL, fill_opacity=1.0, stroke_color=TEXT, stroke_width=2.2).move_to([tx, ty - 0.38, 0])
        tube = RoundedRectangle(corner_radius=0.08, width=0.16, height=0.82,
                                fill_color=SLATE, fill_opacity=0.85, stroke_color=TEXT, stroke_width=2.2).move_to([tx, ty + 0.12, 0])
        fill = Rectangle(width=0.09, height=0.02, fill_color=WARM_CORAL, fill_opacity=1.0, stroke_width=0).move_to([tx, ty - 0.25, 0], aligned_edge=DOWN)
        thermo = VGroup(tube, fill, bulb).set_z_index(20)
        for m in thermo:
            m.layout_ok = True
        self.play(FadeIn(thermo), run_time=0.25)
        self.play(fill.animate.stretch_to_fit_height(0.68, about_edge=DOWN), run_time=0.95)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Species Distribution Modeling, From Climate Filter to Field Test"



class S02G7Filter(SpokenScene):
    def construct(self):
        bg = plate_img("plate_map.png")
        badge = level_badge(0)
        pins = make_all_pins(FLOWER_TEAL)
        self.add(bg, badge)
        self.play(
            LaggedStart(*[FadeIn(p, shift=DOWN * 0.2) for p in pins], lag_ratio=0.03),
            run_time=1.0,
        )

        self.at("species distribution model")
        sdm_lab = T("SDM = species\ndistribution model", size=24, color=TEXT, weight=BOLD, line_spacing=0.9).move_to([4.50, 2.25, 0])
        self.play(FadeIn(sdm_lab), run_time=0.5)

        self.at("shopping filter")
        sl = make_sliders()
        self.play(FadeIn(sl), run_time=0.7)

        self.at("Set it to")
        # Each pin sends a tiny TEAL tick to both sliders
        w_ticks = VGroup()
        r_ticks = VGroup()
        fly_anims = []
        for pin, (_, w, rn, _, _) in zip(pins, PINS):
            wx = w_to_slider_x(w, sl.x0, sl.x1)
            rx = r_to_slider_x(rn, sl.x0, sl.x1)
            tw = Line([wx, sl.yw - 0.14, 0], [wx, sl.yw + 0.14, 0], color=FLOWER_TEAL, stroke_width=2.0)
            tr = Line([rx, sl.yr - 0.14, 0], [rx, sl.yr + 0.14, 0], color=FLOWER_TEAL, stroke_width=2.0)
            tw.layout_ok = True
            tr.layout_ok = True
            w_ticks.add(tw)
            r_ticks.add(tr)
            fly_anims.append(
                AnimationGroup(
                    TransformFromCopy(pin[0], tw),
                    TransformFromCopy(pin[0], tr),
                )
            )
        self.play(LaggedStart(*fly_anims, lag_ratio=0.04), run_time=1.7)

        # Handles slide in to bracket min..max of the TEAL ticks
        self.play(
            sl.wl_h.animate.move_to([w_to_slider_x(FULL_BOX[0], sl.x0, sl.x1), sl.yw, 0]),
            sl.wr_h.animate.move_to([w_to_slider_x(FULL_BOX[1], sl.x0, sl.x1), sl.yw, 0]),
            sl.rl_h.animate.move_to([r_to_slider_x(FULL_BOX[2], sl.x0, sl.x1), sl.yr, 0]),
            sl.rr_h.animate.move_to([r_to_slider_x(FULL_BOX[3], sl.x0, sl.x1), sl.yr, 0]),
            run_time=1.0,
        )

        self.at("lights up every match")
        grid = make_grid(0.28)
        band = painted_squares(FULL_BOX, fill_opacity=0.45)
        self.play(FadeIn(grid), run_time=0.45)
        self.play(LaggedStart(*[FadeIn(sq) for sq in band], lag_ratio=0.03), run_time=1.2)
        self.finish()


class S03HsMatch(SpokenScene):
    def construct(self):
        bg = plate_img("plate_map.png")
        badge = level_badge(0)
        grid = make_grid(0.28)
        band = painted_squares(FULL_BOX, fill_opacity=0.45)
        pins = make_all_pins(FLOWER_TEAL)
        sl = make_sliders()
        sl.wl_h.move_to([w_to_slider_x(FULL_BOX[0], sl.x0, sl.x1), sl.yw, 0])
        sl.wr_h.move_to([w_to_slider_x(FULL_BOX[1], sl.x0, sl.x1), sl.yw, 0])
        sl.rl_h.move_to([r_to_slider_x(FULL_BOX[2], sl.x0, sl.x1), sl.yr, 0])
        sl.rr_h.move_to([r_to_slider_x(FULL_BOX[3], sl.x0, sl.x1), sl.yr, 0])
        w_ticks = VGroup(*[
            Line([w_to_slider_x(w, sl.x0, sl.x1), sl.yw - 0.14, 0],
                 [w_to_slider_x(w, sl.x0, sl.x1), sl.yw + 0.14, 0],
                 color=FLOWER_TEAL, stroke_width=2.0)
            for (_, w, _, _, _) in PINS
        ])
        r_ticks = VGroup(*[
            Line([r_to_slider_x(rn, sl.x0, sl.x1), sl.yr - 0.14, 0],
                 [r_to_slider_x(rn, sl.x0, sl.x1), sl.yr + 0.14, 0],
                 color=FLOWER_TEAL, stroke_width=2.0)
            for (_, _, rn, _, _) in PINS
        ])
        for m in (*w_ticks, *r_ticks):
            m.layout_ok = True

        self.add(bg, grid, band, pins, sl, w_ticks, r_ticks, badge)

        self.at("first give each")
        hop_badge(self, badge, 1, run_time=0.55)

        self.at("usual warmth")
        self.play(FadeOut(band), FadeOut(grid), run_time=0.6)
        # Highlight one pin
        hi_idx = 5
        hi_ring = Circle(radius=0.22, stroke_color=TEXT, stroke_width=3.0).move_to(PINS[hi_idx][0]).set_z_index(16)
        hi_ring.layout_ok = True
        self.play(FadeIn(hi_ring, scale=1.4), run_time=0.45)

        self.at("one odd year")
        # Stray TEAL tick flickers far from averaged ticks and fades
        odd_w = Line([sl.x1 - 0.25, sl.yw - 0.24, 0], [sl.x1 - 0.25, sl.yw + 0.24, 0],
                     color=FLOWER_TEAL, stroke_width=3.2).set_z_index(18)
        odd_r = Line([sl.x1 - 0.30, sl.yr - 0.24, 0], [sl.x1 - 0.30, sl.yr + 0.24, 0],
                     color=FLOWER_TEAL, stroke_width=3.2).set_z_index(18)
        odd_w.layout_ok = True
        odd_r.layout_ok = True
        self.play(FadeIn(odd_w), FadeIn(odd_r), run_time=0.25)
        self.play(
            odd_w.animate.set_opacity(0.25),
            odd_r.animate.set_opacity(0.25),
            run_time=0.25, rate_func=there_and_back,
        )
        self.play(
            FadeOut(odd_w), FadeOut(odd_r), FadeOut(hi_ring),
            w_ticks[hi_idx].animate.scale(1.6).set_color(TEXT),
            r_ticks[hi_idx].animate.scale(1.6).set_color(TEXT),
            run_time=0.45,
        )
        self.play(
            w_ticks[hi_idx].animate.scale(1 / 1.6).set_color(FLOWER_TEAL),
            r_ticks[hi_idx].animate.scale(1 / 1.6).set_color(FLOWER_TEAL),
            run_time=0.35,
        )

        self.at("becomes a dot")
        P = make_chart()
        self.play(
            FadeOut(sl.panel), FadeOut(w_ticks), FadeOut(r_ticks),
            FadeOut(sl.wl_h), FadeOut(sl.wr_h), FadeOut(sl.rl_h), FadeOut(sl.rr_h),
            ReplacementTransform(sl.w_track, P.axes[0]),
            ReplacementTransform(sl.r_track, P.axes[1]),
            ReplacementTransform(sl.w_lab, P.x_lab),
            ReplacementTransform(sl.r_lab, P.y_lab),
            FadeIn(P.stag),
            run_time=0.95,
        )
        self.add(P)

        # Each pin sends a TEAL dot flying to its (warmth, rain) spot on the chart
        dots = chart_dots(P, PINS)
        self.play(
            LaggedStart(*[TransformFromCopy(pin[0], dot) for pin, dot in zip(pins, dots)], lag_ratio=0.05),
            run_time=1.8,
        )
        self.finish()


class S04HsBox(SpokenScene):
    def construct(self):
        bg = plate_img("plate_map.png")
        badge = level_badge(1)
        pins = make_all_pins(FLOWER_TEAL)
        P = make_chart()
        dots = chart_dots(P, PINS)
        self.add(bg, pins, P, dots, badge)

        p_bl = P.pt(FULL_BOX[0], FULL_BOX[2])
        p_tr = P.pt(FULL_BOX[1], FULL_BOX[3])
        p_tl = np.array([p_bl[0], p_tr[1], 0])
        p_br = np.array([p_tr[0], p_bl[1], 0])

        # Vertical min/max warmth lines + x-axis handles
        v_left = Line([p_bl[0], CHART_BOX[2], 0], [p_bl[0], CHART_BOX[3], 0], color=FLOWER_TEAL, stroke_width=2.6)
        v_right = Line([p_tr[0], CHART_BOX[2], 0], [p_tr[0], CHART_BOX[3], 0], color=FLOWER_TEAL, stroke_width=2.6)
        hx0 = Circle(radius=0.10, fill_color=WARM_CORAL, fill_opacity=1.0, stroke_color=TEXT, stroke_width=1.8).move_to([p_bl[0], CHART_BOX[2], 0])
        hx1 = Circle(radius=0.10, fill_color=WARM_CORAL, fill_opacity=1.0, stroke_color=TEXT, stroke_width=1.8).move_to([p_tr[0], CHART_BOX[2], 0])
        for m in (v_left, v_right, hx0, hx1):
            m.set_z_index(16)
            m.layout_ok = True

        self.at("coolest to warmest")
        self.play(Create(v_left), Create(v_right), FadeIn(hx0), FadeIn(hx1), run_time=1.0)

        # Horizontal min/max rain lines + y-axis handles
        h_bot = Line([CHART_BOX[0], p_bl[1], 0], [CHART_BOX[1], p_bl[1], 0], color=FLOWER_TEAL, stroke_width=2.6)
        h_top = Line([CHART_BOX[0], p_tr[1], 0], [CHART_BOX[1], p_tr[1], 0], color=FLOWER_TEAL, stroke_width=2.6)
        hy0 = Circle(radius=0.10, fill_color=RAIN_BLUE, fill_opacity=1.0, stroke_color=TEXT, stroke_width=1.8).move_to([CHART_BOX[0], p_bl[1], 0])
        hy1 = Circle(radius=0.10, fill_color=RAIN_BLUE, fill_opacity=1.0, stroke_color=TEXT, stroke_width=1.8).move_to([CHART_BOX[0], p_tr[1], 0])
        for m in (h_bot, h_top, hy0, hy1):
            m.set_z_index(16)
            m.layout_ok = True

        self.at("driest to wettest")
        self.play(Create(h_bot), Create(h_top), FadeIn(hy0), FadeIn(hy1), run_time=1.0)

        # Join into TEAL rectangle with light TEAL fill
        box_rect = chart_box_rect(P, FULL_BOX, fill_opacity=0.22, stroke_width=3.2)
        self.play(
            FadeOut(v_left), FadeOut(v_right), FadeOut(h_bot), FadeOut(h_top),
            FadeIn(box_rect),
            run_time=0.8,
        )

        self.at("climate envelope")
        env_lab = T("climate envelope", size=28, color=FLOWER_TEAL, weight=BOLD).move_to(
            [(p_bl[0] + p_tr[0]) / 2, p_tr[1] + 0.34, 0]
        ).set_z_index(18)
        self.play(FadeIn(env_lab, shift=UP * 0.12), run_time=0.55)

        self.at("filter settings")
        handles = VGroup(hx0, hx1, hy0, hy1)
        self.play(
            *[h.animate.scale(1.55) for h in handles],
            rate_func=there_and_back,
            run_time=0.65,
        )
        self.finish()


class S05HsPaint(SpokenScene):
    def construct(self):
        bg = plate_img("plate_map.png")
        badge = level_badge(1)
        grid = make_grid(0.28)
        pins = make_all_pins(FLOWER_TEAL)
        P = make_chart()
        dots = chart_dots(P, PINS)
        box_rect = chart_box_rect(P, FULL_BOX, fill_opacity=0.22, stroke_width=3.2)
        env_lab = T("climate\nenvelope", size=28, color=FLOWER_TEAL, weight=BOLD).move_to(
            [4.05, 0.22, 0]
        ).set_z_index(18)
        env_leader = Line(
            env_lab.get_bottom() + DOWN * 0.05,
            np.array([(P.pt(FULL_BOX[0], 0)[0] + P.pt(FULL_BOX[1], 0)[0]) / 2, P.pt(0, FULL_BOX[3])[1] + 0.02, 0]),
            color=FLOWER_TEAL, stroke_width=2.0, stroke_opacity=0.80,
        ).set_z_index(17)
        env_leader.layout_ok = True
        self.add(bg, pins, P, dots, box_rect, env_lab, env_leader, badge)

        self.at("Then paint")
        self.play(FadeIn(grid), run_time=0.4)

        # White scan line sweeps grid row by row; squares send white dots to chart and fill TEAL if inside
        scan = Line([GX0, GY1, 0], [GX1, GY1, 0], color=TEXT, stroke_width=3.0).set_z_index(15)
        scan.layout_ok = True
        self.add(scan)

        sq_dots = VGroup()
        painted = VGroup()
        row_anims = []
        for r in range(GRID_N):
            y_row = GY1 - (r + 0.5) * DH
            sub = [scan.animate.move_to([(GX0 + GX1) / 2, y_row, 0])]
            for rr, c, p, w, rn in SQUARES:
                if rr != r:
                    continue
                if (r + c) % 2 == 0 or in_box(w, rn, FULL_BOX):
                    wd = Dot(P.pt(w, rn), radius=0.042, color=TEXT).set_opacity(0.62).set_z_index(13)
                    wd.layout_ok = True
                    sq_dots.add(wd)
                    sub.append(FadeIn(wd))
                if in_box(w, rn, FULL_BOX):
                    sq = make_square(rr, c, fill_opacity=0.44)
                    painted.add(sq)
                    sub.append(FadeIn(sq))
            row_anims.append(AnimationGroup(*sub))

        self.play(Succession(*row_anims), run_time=3.1)
        self.play(FadeOut(scan), run_time=0.25)

        self.at("the painted band")
        band_lab = T("where the climate fits", size=26, color=FLOWER_TEAL, weight=BOLD).move_to([4.50, -2.35, 0])
        leader = Line(band_lab.get_left() + LEFT * 0.10, np.array([-1.25, -1.05, 0]),
                      color=FLOWER_TEAL, stroke_width=2.2, stroke_opacity=0.85)
        leader.layout_ok = True
        self.play(FadeIn(band_lab), Create(leader), run_time=0.7)
        self.finish()


class S06HsWarm(SpokenScene):
    def construct(self):
        bg = plate_img("plate_map.png")
        badge = level_badge(1)
        grid = make_grid(0.24)
        pins = make_all_pins(FLOWER_TEAL)
        P = make_chart()
        box_rect = chart_box_rect(P, FULL_BOX, fill_opacity=0.20, stroke_width=3.2)

        def _dashed_teal_sq(r, c, fill_opacity=0.36):
            p = sq_center(r, c)
            fill_r = Rectangle(
                width=DW * 0.96, height=DH * 0.96,
                fill_color=FLOWER_TEAL, fill_opacity=fill_opacity,
                stroke_width=0,
            ).move_to(p).set_z_index(5)
            fill_r.layout_ok = True
            dash_r = DashedVMobject(
                Rectangle(
                    width=DW * 0.92, height=DH * 0.92,
                    stroke_color=FLOWER_TEAL, stroke_width=3.2,
                ),
                num_dashes=16, dashed_ratio=0.50,
            ).move_to(p).set_z_index(7)
            dash_r.layout_ok = True
            return VGroup(fill_r, dash_r)

        # Build square-dots cloud & present-day squares by category
        sq_dot_group = VGroup()
        exit_sqs = VGroup()
        stay_sqs = VGroup()
        enter_sqs = VGroup()
        exit_dots = VGroup()
        enter_dots = VGroup()
        orig_outlines = VGroup()

        for r, c, p, w, rn in SQUARES:
            was_in = in_box(w, rn, FULL_BOX)
            now_in = in_box(w + WARM_SHIFT, rn, FULL_BOX)
            d = Dot(P.pt(w, rn), radius=0.044, color=TEXT).set_opacity(0.68).set_z_index(13)
            d.layout_ok = True
            if (r + c) % 2 == 0 or was_in or now_in:
                sq_dot_group.add(d)
            if was_in and not now_in:
                exit_sqs.add(make_square(r, c, fill_opacity=0.45))
                exit_dots.add(d)
                o = make_square(r, c, fill_opacity=0.0, stroke_color=FLOWER_TEAL, stroke_width=2.0, z=4)
                o.set_stroke(opacity=0.60)
                orig_outlines.add(o)
            elif was_in and now_in:
                stay_sqs.add(make_square(r, c, fill_opacity=0.45))
                o = make_square(r, c, fill_opacity=0.0, stroke_color=FLOWER_TEAL, stroke_width=2.0, z=4)
                o.set_stroke(opacity=0.60)
                orig_outlines.add(o)
            elif not was_in and now_in:
                enter_sqs.add(_dashed_teal_sq(r, c, fill_opacity=0.38))
                enter_dots.add(d)

        rain_fixed = T("rain held fixed", size=22, color=TEXT).move_to([4.50, 2.52, 0])
        self.add(bg, grid, exit_sqs, stay_sqs, pins, P, box_rect, sq_dot_group, rain_fixed, badge)

        self.at("warming scenario")
        arrow = Arrow(
            [CHART_BOX[0] + 0.65, CHART_BOX[2] - 0.78, 0],
            [CHART_BOX[1] - 0.65, CHART_BOX[2] - 0.78, 0],
            color=WARM_CORAL, buff=0, stroke_width=5, max_tip_length_to_length_ratio=0.14,
        )
        arrow_lab = T("warming scenario", size=24, color=WARM_CORAL, weight=BOLD).move_to(
            [(CHART_BOX[0] + CHART_BOX[1]) / 2, CHART_BOX[2] - 1.12, 0]
        )
        shift_x = P.pt(CHART_XR[0] + WARM_SHIFT, 0)[0] - P.pt(CHART_XR[0], 0)[0]
        self.play(GrowArrow(arrow), FadeIn(arrow_lab), run_time=0.65)
        self.play(sq_dot_group.animate.shift(RIGHT * shift_x), run_time=1.6, rate_func=smooth)

        self.at("Low squares grow too warm")
        self.play(
            exit_dots.animate.set_color(WARM_CORAL).set_opacity(1.0),
            exit_sqs.animate.set_fill(WARM_CORAL, opacity=0.62).set_stroke(WARM_CORAL, width=2.0),
            run_time=0.55,
        )
        self.play(
            FadeOut(exit_sqs),
            FadeIn(orig_outlines),
            run_time=0.70,
        )

        self.at("cooler ones warm into the box")
        self.play(
            enter_dots.animate.set_color(FLOWER_TEAL).set_opacity(1.0).scale(1.65),
            LaggedStart(*[FadeIn(sq) for sq in enter_sqs], lag_ratio=0.07),
            run_time=0.95,
        )
        self.play(enter_dots.animate.scale(1 / 1.65), run_time=0.30)

        self.at("The band climbs uphill")
        # Convert staying squares to dashed TEAL so the whole projected ring reads dashed TEAL
        stay_dashed = VGroup()
        for r, c, p, w, rn in SQUARES:
            if in_box(w, rn, FULL_BOX) and in_box(w + WARM_SHIFT, rn, FULL_BOX):
                stay_dashed.add(_dashed_teal_sq(r, c, fill_opacity=0.34))
        proj_lab = T("projected, if this scenario", size=24, color=FLOWER_TEAL, weight=BOLD).move_to([4.50, -3.02, 0])
        fit(proj_lab, max_w=4.1)
        self.play(
            ReplacementTransform(stay_sqs, stay_dashed),
            FadeIn(proj_lab),
            run_time=0.75,
        )
        self.finish()


class S07HsUses(SpokenScene):
    def construct(self):
        bg = plate_img("plate_map.png", opacity=0.36)
        badge = level_badge(1)
        band = painted_squares(FULL_BOX, fill_opacity=0.18)
        pins = make_all_pins(FLOWER_TEAL).set_opacity(0.35)
        self.add(bg, band, pins, badge)

        def pill_label(txt, size=26, color=TEXT):
            t = T(txt, size=size, color=color, weight=BOLD)
            p = RoundedRectangle(corner_radius=0.10, width=t.width + 0.28, height=t.height + 0.16,
                                 fill_color=SLATE, fill_opacity=0.88, stroke_width=0)
            p.layout_ok = True
            return VGroup(p, t.move_to(p))

        # 1. Conservation planner: shaded refuge outline + shield icon (neutral white/gray)
        refuge_outline = Polygon(
            [-0.7, 0.25, 0], [0.55, 0.55, 0], [0.85, -0.35, 0], [-0.25, -0.65, 0],
            fill_color=EMPTY_GRAY, fill_opacity=0.22, stroke_color=TEXT, stroke_width=2.6,
        )
        shield = Polygon(
            [-0.22, 0.28, 0], [0.22, 0.28, 0], [0.22, -0.05, 0], [0.0, -0.28, 0], [-0.22, -0.05, 0],
            fill_color=SLATE, fill_opacity=0.9, stroke_color=TEXT, stroke_width=2.6,
        ).move_to(refuge_outline.get_center())
        l1 = pill_label("conservation planner", size=24).next_to(refuge_outline, DOWN, buff=0.28)
        v1 = VGroup(refuge_outline, shield, l1).move_to([-3.85, -0.20, 0]).set_z_index(20)

        # 2. Crop scientist: gridded field + CORAL thermometer
        field = VGroup(
            Rectangle(width=1.45, height=1.05, fill_color=EMPTY_GRAY, fill_opacity=0.18, stroke_color=TEXT, stroke_width=2.4),
            *[Line([-0.725, -0.525 + k * 0.2625, 0], [0.725, -0.525 + k * 0.2625, 0], color=TEXT, stroke_width=1.4) for k in range(1, 4)],
            *[Line([-0.725 + k * 0.3625, -0.525, 0], [-0.725 + k * 0.3625, 0.525, 0], color=TEXT, stroke_width=1.4) for k in range(1, 4)],
        )
        t_bulb = Circle(radius=0.13, fill_color=WARM_CORAL, fill_opacity=1.0, stroke_color=TEXT, stroke_width=1.8).move_to([0.96, -0.26, 0])
        t_stem = RoundedRectangle(corner_radius=0.05, width=0.11, height=0.66, fill_color=WARM_CORAL, fill_opacity=0.85, stroke_color=TEXT, stroke_width=1.8).move_to([0.96, 0.14, 0])
        l2 = pill_label("crop scientist", size=24).next_to(VGroup(field, t_stem, t_bulb), DOWN, buff=0.28)
        v2 = VGroup(field, t_stem, t_bulb, l2).move_to([0.15, -0.20, 0]).set_z_index(20)

        # 3. Epidemiologist: shaded circular zone + medical-cross badge (neutral white/gray)
        zone = Circle(radius=0.62, fill_color=EMPTY_GRAY, fill_opacity=0.22, stroke_color=TEXT, stroke_width=2.6)
        cross = VGroup(
            Rectangle(width=0.16, height=0.52, fill_color=TEXT, fill_opacity=1.0, stroke_width=0),
            Rectangle(width=0.52, height=0.16, fill_color=TEXT, fill_opacity=1.0, stroke_width=0),
        ).move_to(zone)
        l3 = pill_label("epidemiologist", size=24).next_to(zone, DOWN, buff=0.28)
        v3 = VGroup(zone, cross, l3).move_to([4.15, -0.20, 0]).set_z_index(20)

        self.at("Conservation planners")
        self.play(FadeIn(v1, scale=0.85), run_time=0.5)
        self.play(v1.animate.scale(1.08), rate_func=there_and_back, run_time=0.35)

        self.at("Crop scientists")
        self.play(FadeIn(v2, scale=0.85), run_time=0.5)
        self.play(v2.animate.scale(1.08), rate_func=there_and_back, run_time=0.35)

        self.at("epidemiologists")
        self.play(FadeIn(v3, scale=0.85), run_time=0.5)
        self.play(v3.animate.scale(1.08), rate_func=there_and_back, run_time=0.35)

        self.wait(0.6)
        self.play(
            FadeOut(v1), FadeOut(v2), FadeOut(v3),
            bg.animate.set_opacity(1.0),
            band.animate.set_opacity(0.45),
            pins.animate.set_opacity(1.0),
            run_time=0.8,
        )
        self.finish()


class S08ColCheck(SpokenScene):
    def construct(self):
        bg = plate_img("plate_map.png")
        badge = level_badge(1)
        grid = make_grid(0.24)
        band = painted_squares(FULL_BOX, fill_opacity=0.42)
        pins = make_all_pins(FLOWER_TEAL)
        P = make_chart()
        dots = chart_dots(P, PINS)
        box_rect = chart_box_rect(P, FULL_BOX, fill_opacity=0.20, stroke_width=3.2)
        self.add(bg, grid, band, pins, P, dots, box_rect, badge)

        self.at("is the map")
        hop_badge(self, badge, 2, run_time=0.55)

        self.at("holds its own dots")
        self.play(*[d.animate.scale(1.5) for d in dots], rate_func=there_and_back, run_time=0.55)

        self.at("hold back sightings")
        # Identify held-back vs training pin indices
        held_pos_set = {tuple(np.round(p[0][:2], 3)) for p in HELD_PINS}
        held_pin_mobs = VGroup()
        held_dot_mobs = VGroup()
        for i, p in enumerate(PINS):
            if tuple(np.round(p[0][:2], 3)) in held_pos_set:
                held_pin_mobs.add(pins[i])
                held_dot_mobs.add(dots[i])

        leg1_dot = Dot(radius=0.09, color=HELD_GOLD).move_to([2.95, -2.28, 0])
        leg1_txt = T("held-back sightings", size=24, color=HELD_GOLD, weight=BOLD).next_to(leg1_dot, RIGHT, buff=0.18)
        leg1 = VGroup(leg1_dot, leg1_txt).set_z_index(18)

        thin_band = painted_squares(TRAIN_BOX, fill_opacity=0.42)
        thin_box = chart_box_rect(P, TRAIN_BOX, fill_opacity=0.20, stroke_width=3.2)

        self.play(
            *[hp[0].animate.set_fill(HELD_GOLD) for hp in held_pin_mobs],
            FadeOut(held_dot_mobs),
            FadeIn(leg1),
            run_time=0.75,
        )
        self.play(
            ReplacementTransform(box_rect, thin_box),
            ReplacementTransform(band, thin_band),
            run_time=0.8,
        )

        self.at("the map should paint them")
        g_checks = VGroup(*[check_mark(p[0], color=TEXT, scale=0.95) for p, flag in zip(HELD_PINS, HELD_IN) if flag])
        self.play(LaggedStart(*[Create(ck) for ck in g_checks], lag_ratio=0.08), run_time=1.0)

        self.at("surveyed empty spots")
        empties = VGroup(*[empty_ring(e[0], color=EMPTY_GRAY, scale=0.98) for e in EMPTY_SPOTS])
        leg2_ring = Circle(radius=0.085, stroke_color=EMPTY_GRAY, stroke_width=2.6).move_to([2.95, -2.76, 0])
        leg2_txt = T("surveyed, empty", size=24, color=EMPTY_GRAY, weight=BOLD).next_to(leg2_ring, RIGHT, buff=0.18)
        leg2 = VGroup(leg2_ring, leg2_txt).set_z_index(18)
        self.play(
            LaggedStart(*[FadeIn(em, scale=0.7) for em in empties], lag_ratio=0.06),
            FadeIn(leg2),
            run_time=1.1,
        )

        self.at("climate can match")
        e_in = VGroup(*[empties[i] for i, flag in enumerate(EMPTY_IN_FLAGS) if flag])
        self.play(
            *[ei.animate.scale(1.42) for ei in e_in],
            rate_func=there_and_back, run_time=0.7,
        )
        self.finish()


class S09ColPredict(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        badge = level_badge(2)
        m = build_split_maps()
        r1, r2, r3 = make_tally_rows()

        self.add(
            m["imgA"], m["imgB"], m["sqA"], m["ovB"],
            m["goldA"], m["goldB"], m["grayA"], m["grayB"],
            m["frameA"], m["frameB"], m["lblA"], m["lblB"], m["subB"],
            m["stag"], m["title"], m["subhead"], m["rule"], badge,
        )

        self.at("nine of ten held")
        caughtA = VGroup(*[m["goldA"][i] for i, flag in enumerate(HELD_IN) if flag])
        self.play(
            FadeIn(r1, shift=RIGHT * 0.15),
            *[gp.animate.scale(1.38) for gp in caughtA],
            run_time=0.65,
        )
        self.play(*[gp.animate.scale(1 / 1.38) for gp in caughtA], run_time=0.45)

        self.at("two of ten empty")
        badA = VGroup(*[m["grayA"][i] for i, flag in enumerate(EMPTY_IN_FLAGS) if flag])
        self.play(
            FadeIn(r2, shift=RIGHT * 0.15),
            *[eb.animate.scale(1.45).set_stroke(width=4.5) for eb in badA],
            run_time=0.65,
        )
        self.play(*[eb.animate.scale(1 / 1.45).set_stroke(width=2.4) for eb in badA], run_time=0.45)

        self.at("paints all 20")
        self.play(
            FadeIn(r3, shift=RIGHT * 0.15),
            m["ovB"].animate.set_fill(opacity=0.62),
            run_time=0.45,
        )
        self.play(
            m["ovB"].animate.set_fill(opacity=0.36),
            run_time=0.40,
        )

        self.at("Which is better")
        q = question_card("Which map is better?", color=TEXT, y=-3.22, size=32)
        self.play(
            FadeIn(q.question, shift=UP * 0.1),
            m["frameA"].animate.set_stroke(width=4.0),
            m["frameB"].animate.set_stroke(width=4.0),
            run_time=0.55,
        )
        self.play(
            m["frameA"].animate.set_stroke(width=2.0),
            m["frameB"].animate.set_stroke(width=2.0),
            run_time=0.45,
        )
        self.finish()


class S10Pause(PredictPause):
    QUESTION = "Which map is better?"
    CARD = {"color": TEXT, "y": -3.22, "size": 32}
    RING_AT = (5.85, -2.95, 0)
    SECONDS = 4.5

    def backdrop(self):
        self.camera.background_color = SLATE
        m = build_split_maps()
        r1, r2, r3 = make_tally_rows()
        badge = level_badge(2)
        return Group(
            m["imgA"], m["imgB"], m["sqA"], m["ovB"],
            m["goldA"], m["goldB"], m["grayA"], m["grayB"],
            m["frameA"], m["frameB"], m["lblA"], m["lblB"], m["subB"],
            m["stag"], m["title"], m["subhead"], m["rule"], r1, r2, r3, badge,
        )


class S11ColAnswer(SpokenScene):
    def construct(self):
        self.camera.background_color = SLATE
        badge = level_badge(2)
        m = build_split_maps()
        r1, r2, r3 = make_tally_rows()
        self.add(
            m["imgA"], m["imgB"], m["sqA"], m["ovB"],
            m["goldA"], m["goldB"], m["grayA"], m["grayB"],
            m["frameA"], m["frameB"], m["lblA"], m["lblB"], m["subB"],
            m["stag"], m["title"], m["subhead"], m["rule"], r1, r2, r3, badge,
        )

        self.at("Map A")
        self.play(m["frameA"].animate.set_stroke(FLOWER_TEAL, width=5.5), run_time=0.5)

        self.at("paints everything")
        self.play(
            m["ovB"].animate.set_fill(opacity=0.60),
            rate_func=there_and_back,
            run_time=0.95,
        )

        self.at("matches nine sightings")
        self.play(FadeOut(r1), FadeOut(r2), FadeOut(r3), run_time=0.35)
        ckA_g = VGroup(*[check_mark(m["to_panel"](p[0], m["cA"]), color=TEXT, scale=0.82)
                         for p, flag in zip(HELD_PINS, HELD_IN) if flag])
        tA1 = T("A: 9", size=28, color=HELD_GOLD, weight=BOLD).move_to([2.65, 0.85, 0], aligned_edge=LEFT).set_z_index(15)
        self.play(LaggedStart(*[Create(c) for c in ckA_g], lag_ratio=0.06), FadeIn(tA1), run_time=0.9)

        self.at("eight empty labels")
        ckA_e = VGroup(*[check_mark(m["to_panel"](e[0], m["cA"]), color=TEXT, scale=0.82)
                         for e, flag in zip(EMPTY_SPOTS, EMPTY_IN_FLAGS) if not flag])
        tA2 = T("A: 9 + 8", size=28, color=TEXT, weight=BOLD).move_to([2.65, 0.85, 0], aligned_edge=LEFT).set_z_index(15)
        self.play(LaggedStart(*[Create(c) for c in ckA_e], lag_ratio=0.06), swap(tA1, tA2), run_time=0.9)

        self.at("17 of 20")
        tA3 = T("A: 9 + 8 =\n17 of 20 match", size=28, color=FLOWER_TEAL, weight=BOLD, line_spacing=0.95).move_to([2.65, 0.72, 0], aligned_edge=LEFT).set_z_index(15)
        self.play(swap(tA2, tA3), run_time=0.55)

        self.at("Map B")
        ckB_g = VGroup(*[check_mark(m["to_panel"](p[0], m["cB"]), color=TEXT, scale=0.82) for p in HELD_PINS])
        tB = T("B: 10 + 0 =\n10 of 20 match", size=28, color=EMPTY_GRAY, weight=BOLD, line_spacing=0.95).move_to([2.65, -0.42, 0], aligned_edge=LEFT).set_z_index(15)
        self.play(LaggedStart(*[Create(c) for c in ckB_g], lag_ratio=0.05), FadeIn(tB), run_time=0.9)
        self.finish()


class S12GradLimit(SpokenScene):
    def construct(self):
        bg = plate_img("plate_map.png")
        badge = level_badge(2)
        grid = make_grid(0.24)
        band = painted_squares(FULL_BOX, fill_opacity=0.42)
        pins = make_all_pins(FLOWER_TEAL)
        P = make_chart()
        dots = chart_dots(P, PINS)
        box_rect = chart_box_rect(P, FULL_BOX, fill_opacity=0.20, stroke_width=3.2)
        self.add(bg, grid, band, pins, P, dots, box_rect, badge)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.55)

        self.at("where the flower got to")
        self.play(*[p.animate.scale(1.35) for p in pins], rate_func=there_and_back, run_time=0.55)

        self.at("never crossed the valley")
        v_arrow = make_valley_arrow()
        self.play(Create(v_arrow[0]), FadeIn(v_arrow[1]), FadeIn(v_arrow[2]), run_time=0.95)

        self.at("wetter slopes")
        p_sqs, p_qs = neighbor_purple_squares(with_q=True)
        self.play(LaggedStart(*[FadeIn(sq) for sq in p_sqs], lag_ratio=0.05), run_time=0.8)

        # Their climate dots fly to chart ABOVE the TEAL box
        nbr_dots = VGroup(*[
            Dot(P.pt(w, rn), radius=0.055, color=NBR_PURPLE).set_z_index(16)
            for (_, _, _, w, rn) in NBR_SQUARES
        ])
        for d in nbr_dots:
            d.layout_ok = True
        self.play(
            LaggedStart(*[TransformFromCopy(sq, nd) for sq, nd in zip(p_sqs, nbr_dots)], lag_ratio=0.06),
            run_time=1.1,
        )
        w_vals = [w for (_, _, _, w, _) in NBR_SQUARES]
        r_vals = [rn for (_, _, _, _, rn) in NBR_SQUARES]
        p_bl = P.pt(min(w_vals) - 0.35, min(r_vals) - 3.0)
        p_tr = P.pt(max(w_vals) + 0.35, max(r_vals) + 3.0)
        nbr_reg = DashedVMobject(
            Rectangle(width=p_tr[0] - p_bl[0], height=p_tr[1] - p_bl[1],
                      stroke_color=NBR_PURPLE, stroke_width=2.6).move_to((p_bl + p_tr) / 2),
            num_dashes=26, dashed_ratio=0.55,
        ).set_z_index(15)
        nbr_reg.layout_ok = True
        nbr_lab = T("wetter, no sightings", size=24, color=NBR_PURPLE, weight=BOLD).move_to(
            [(p_bl[0] + p_tr[0]) / 2, p_tr[1] + 0.28, 0]
        ).set_z_index(18)
        self.play(Create(nbr_reg), FadeIn(nbr_lab), run_time=0.65)

        self.at("the box stops short")
        b_bl = P.pt(FULL_BOX[0], FULL_BOX[2])
        b_tr = P.pt(FULL_BOX[1], FULL_BOX[3])
        top_edge = Line([b_bl[0], b_tr[1], 0], [b_tr[0], b_tr[1], 0], color=FLOWER_TEAL, stroke_width=6.0).set_z_index(19)
        top_edge.layout_ok = True
        stop_lab = T("box stops short", size=24, color=FLOWER_TEAL, weight=BOLD).move_to(
            [(b_bl[0] + b_tr[0]) / 2, b_tr[1] + 0.34, 0]
        ).set_z_index(19)
        self.play(Create(top_edge), FadeIn(stop_lab), run_time=0.65)

        self.at("leaving them blank")
        self.play(LaggedStart(*[FadeIn(q) for q in p_qs], lag_ratio=0.05), run_time=0.75)
        self.finish()


class S13GradControl(SpokenScene):
    def construct(self):
        bg = plate_img("plate_seedplots.png")
        badge = level_badge(3)
        def sp_pill(txt, size=26, color=TEXT, pos=ORIGIN):
            t = T(txt, size=size, color=color, weight=BOLD)
            p = RoundedRectangle(corner_radius=0.10, width=t.width + 0.28, height=t.height + 0.16,
                                 fill_color=SLATE, fill_opacity=0.86, stroke_width=0)
            p.layout_ok = True
            return VGroup(p, t.move_to(p)).move_to(pos).set_z_index(20)

        lbl_l = sp_pill("meadow: control", size=26, color=FLOWER_TEAL, pos=[-4.65, 1.32, 0])
        lbl_r = sp_pill("wet slope: test", size=26, color=NBR_PURPLE, pos=[4.65, 1.32, 0])
        self.add(bg, badge, lbl_l, lbl_r)

        l_pts = plot_points(LEFT_PLOT_CORNERS, n=9, seed=11)
        r_pts = plot_points(RIGHT_PLOT_CORNERS, n=9, seed=23)
        l_seeds = VGroup(*[Dot(p, radius=0.062, color=TEXT).set_z_index(12) for p in l_pts])
        r_seeds = VGroup(*[Dot(p, radius=0.062, color=TEXT).set_z_index(12) for p in r_pts])
        for d in (*l_seeds, *r_seeds):
            d.layout_ok = True

        self.at("plant seeds on a wet slope")
        self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.4) for s in r_seeds], lag_ratio=0.08), run_time=1.0)

        self.at("the same way in the meadow")
        self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.4) for s in l_seeds], lag_ratio=0.08), run_time=1.0)

        self.at("Meadow seeds should grow")
        l_sprouts = VGroup(*[make_sprout(p, height=0.52, color=FLOWER_TEAL) for p in l_pts])
        sg_tag = sp_pill("should grow", size=24, color=FLOWER_TEAL, pos=[-4.65, 0.50, 0])
        self.play(LaggedStart(*[GrowFromPoint(sp, sp[0].get_start()) for sp in l_sprouts], lag_ratio=0.07),
                  FadeIn(sg_tag), run_time=1.05)

        self.at("the flower lives there")
        # Brief TEAL outline around painted wildflowers near left plot
        fl_hi = VGroup(*[
            Circle(radius=0.18, stroke_color=FLOWER_TEAL, stroke_width=2.6).move_to(pt).set_z_index(11)
            for pt in [[-6.3, -2.1, 0], [-5.2, -2.9, 0], [-4.7, -3.1, 0], [-4.2, -3.2, 0]]
        ])
        for c in fl_hi:
            c.layout_ok = True
        self.play(FadeIn(fl_hi), run_time=0.4)
        self.play(FadeOut(fl_hi), run_time=0.45)

        self.at("If meadow seeds die")
        self.play(FadeOut(sg_tag), run_time=0.3)
        l_wilted = VGroup(*[make_sprout(p, height=0.44, color=WILT_BROWN, droop=True) for p in l_pts])
        cf_tag = sp_pill("control failed", size=26, color=TEXT, pos=[-4.65, 0.50, 0])
        tt_tag = sp_pill("test tells nothing", size=26, color=TEXT, pos=[4.65, 0.50, 0])
        dim_r = Polygon(*RIGHT_PLOT_CORNERS, fill_color="#0F141B", fill_opacity=0.50, stroke_width=0).set_z_index(11)
        dim_r.layout_ok = True
        self.play(
            ReplacementTransform(l_sprouts, l_wilted),
            FadeIn(cf_tag),
            FadeIn(dim_r),
            FadeIn(tt_tag),
            run_time=1.1,
        )

        self.at("bad year or handling")
        self.wait(0.8)
        self.play(
            FadeOut(l_wilted), FadeOut(l_seeds), FadeOut(r_seeds),
            FadeOut(cf_tag), FadeOut(tt_tag), FadeOut(dim_r),
            run_time=0.7,
        )
        self.finish()


class S14GradRead(SpokenScene):
    def construct(self):
        bg = plate_img("plate_seedplots.png")
        badge = level_badge(3)
        def sp_pill(txt, size=26, color=TEXT, pos=ORIGIN):
            t = T(txt, size=size, color=color, weight=BOLD)
            p = RoundedRectangle(corner_radius=0.10, width=t.width + 0.28, height=t.height + 0.16,
                                 fill_color=SLATE, fill_opacity=0.86, stroke_width=0)
            p.layout_ok = True
            return VGroup(p, t.move_to(p)).move_to(pos).set_z_index(20)

        lbl_l = sp_pill("meadow: control", size=26, color=FLOWER_TEAL, pos=[-4.65, 1.32, 0])
        lbl_r = sp_pill("wet slope: test", size=26, color=NBR_PURPLE, pos=[4.65, 1.32, 0])
        l_pts = plot_points(LEFT_PLOT_CORNERS, n=9, seed=11)
        r_pts = plot_points(RIGHT_PLOT_CORNERS, n=9, seed=23)
        l_sprouts = VGroup(*[make_sprout(p, height=0.52, color=FLOWER_TEAL) for p in l_pts])
        r_sprouts = VGroup(*[make_sprout(p, height=0.52, color=FLOWER_TEAL) for p in r_pts])
        self.add(bg, badge, lbl_l, lbl_r, l_sprouts, r_sprouts)

        # Outcome 1: wet slope dies
        self.at("If only wet slope seeds die")
        r_wilted = VGroup(*[make_sprout(p, height=0.44, color=WILT_BROWN, droop=True) for p in r_pts])
        self.play(ReplacementTransform(r_sprouts, r_wilted), run_time=0.95)

        self.at("keep the flower out")
        out_tag = sp_pill("likely keeps it out", size=26, color=TEXT, pos=[4.65, 0.50, 0])
        self.play(FadeIn(out_tag), run_time=0.5)

        # Outcome 2: clear tag, regrow wet slope sprouts
        self.at("If they thrive")
        r_regrow = VGroup(*[make_sprout(p, height=0.56, color=FLOWER_TEAL) for p in r_pts])
        self.play(FadeOut(out_tag), ReplacementTransform(r_wilted, r_regrow), run_time=0.75)

        self.at("for years")
        y_lab = T("year 1", size=28, color=TEXT, weight=BOLD).move_to([0.0, 2.35, 0])
        y_stag = T("schematic", size=22, color=TEXT).move_to([0.0, 1.92, 0])
        self.play(FadeIn(y_lab), FadeIn(y_stag), run_time=0.35)

        extra2 = plot_points(RIGHT_PLOT_CORNERS, n=6, seed=41)
        sp2 = VGroup(*[make_sprout(p + np.array([0.14, 0.04, 0]), height=0.46, color=FLOWER_TEAL) for p in extra2])
        y2 = T("year 2", size=28, color=TEXT, weight=BOLD).move_to([0.0, 2.35, 0])
        self.play(
            swap(y_lab, y2),
            LaggedStart(*[GrowFromPoint(sp, sp[0].get_start()) for sp in sp2], lag_ratio=0.06),
            run_time=0.75,
        )

        extra3 = plot_points(RIGHT_PLOT_CORNERS, n=6, seed=67)
        sp3 = VGroup(*[make_sprout(p + np.array([-0.14, -0.05, 0]), height=0.50, color=FLOWER_TEAL) for p in extra3])
        y3 = T("year 3", size=28, color=TEXT, weight=BOLD).move_to([0.0, 2.35, 0])
        self.play(
            swap(y2, y3),
            LaggedStart(*[GrowFromPoint(sp, sp[0].get_start()) for sp in sp3], lag_ratio=0.06),
            run_time=0.75,
        )

        self.at("never reached that slope")
        nr_tag = T("likely never reached", size=28, color=TEXT, weight=BOLD).move_to([0.0, 1.15, 0])
        self.play(FadeIn(nr_tag), run_time=0.5)

        self.at("the map missed it")
        # Slide small map inset into top-right sky, keeping 'wet slope: test' centered above right plot
        from PIL import Image
        import tempfile
        src = Image.open(MEDIA / "plate_map.png")
        crop_w = int(round(src.width * 0.6471))
        cropped_path = Path(tempfile.gettempdir()) / "sdm_plate_map_crop.png"
        src.crop((0, 0, crop_w, src.height)).save(cropped_path)

        iw = 2.38
        ih = iw / (crop_w / src.height)
        ic = np.array([4.65, 2.74, 0.0])
        inset_img = ImageMobject(str(cropped_path)).set_width(iw).move_to(ic).set_z_index(14)
        inset_border = Rectangle(width=iw, height=ih, stroke_color=TEXT, stroke_width=2.0).move_to(ic).set_z_index(16)
        inset_border.layout_ok = True

        def to_inset(pt):
            fx = (pt[0] - (-7.111)) / 9.203
            fy = (pt[1] - (-4.0)) / 8.0
            return np.array([ic[0] - iw / 2 + fx * iw, ic[1] - ih / 2 + fy * ih, 0.0])

        in_teal = VGroup()
        for r, c, p, w, rn in SQUARES:
            if in_box(w, rn, FULL_BOX):
                q = Rectangle(width=DW * (iw / 9.203), height=DH * (ih / 8.0),
                              fill_color=FLOWER_TEAL, fill_opacity=0.52, stroke_width=0).move_to(to_inset(p)).set_z_index(15)
                q.layout_ok = True
                in_teal.add(q)

        in_nbr = VGroup()
        for r, c, p, w, rn in NBR_SQUARES:
            q = Rectangle(width=DW * (iw / 9.203), height=DH * (ih / 8.0),
                          fill_color=FLOWER_TEAL, fill_opacity=0.48,
                          stroke_color=NBR_PURPLE, stroke_width=1.4).move_to(to_inset(p)).set_z_index(16)
            q.layout_ok = True
            in_nbr.add(q)

        inset = Group(inset_img, in_teal, in_nbr, inset_border)
        self.play(
            FadeOut(y3), FadeOut(y_stag),
            FadeIn(inset, shift=LEFT * 0.4),
            run_time=0.85,
        )
        self.finish()


class S15GradEnabled(SpokenScene):
    def construct(self):
        bg = plate_img("plate_map.png", opacity=0.40)
        badge = level_badge(3)
        self.add(bg, badge)

        # 1. Köppen-Geiger maps: finely gridded square in muted neutral hues + scale bar
        neutrals = ["#5A626E", "#737B87", "#8B93A1", "#474E59", "#69707A", "#9DA5B2"]
        kg_grid = VGroup()
        for rr in range(4):
            for cc in range(4):
                cell = Square(
                    side_length=0.31,
                    fill_color=neutrals[(rr * 3 + cc) % len(neutrals)],
                    fill_opacity=0.92,
                    stroke_color=SLATE, stroke_width=1.0,
                ).move_to([-0.465 + cc * 0.31, 0.465 - rr * 0.31, 0])
                kg_grid.add(cell)
        sbar = Line([-0.62, -0.82, 0], [0.05, -0.82, 0], color=TEXT, stroke_width=3.2)
        sbar_l = Line([-0.62, -0.74, 0], [-0.62, -0.90, 0], color=TEXT, stroke_width=2.6)
        sbar_r = Line([0.05, -0.74, 0], [0.05, -0.90, 0], color=TEXT, stroke_width=2.6)
        def pill15(txt, size=24, color=TEXT):
            t = T(txt, size=size, color=color, weight=BOLD)
            p = RoundedRectangle(corner_radius=0.10, width=t.width + 0.28, height=t.height + 0.16,
                                 fill_color=SLATE, fill_opacity=0.88, stroke_width=0)
            p.layout_ok = True
            return VGroup(p, t.move_to(p))

        l1 = pill15("Köppen-Geiger maps", size=24).next_to(VGroup(kg_grid, sbar), DOWN, buff=0.25)
        v1 = VGroup(kg_grid, sbar, sbar_l, sbar_r, l1).move_to([-3.95, -0.20, 0]).set_z_index(20)

        # 2. Range-shift tests: tiny mountain + latitude grid + upward & poleward arrows
        lat_box = Rectangle(width=1.45, height=1.15, stroke_color=TEXT, stroke_width=2.2, fill_color=SLATE, fill_opacity=0.65)
        lat_lines = VGroup(*[
            Line([-0.725, -0.28 + k * 0.28, 0], [0.725, -0.28 + k * 0.28, 0], color=EMPTY_GRAY, stroke_width=1.2)
            for k in range(3)
        ])
        mtn = Polygon([-0.55, -0.52, 0], [-0.05, 0.28, 0], [0.45, -0.52, 0],
                      fill_color=EMPTY_GRAY, fill_opacity=0.35, stroke_color=TEXT, stroke_width=2.0)
        a_up = Arrow([-0.05, -0.35, 0], [-0.05, 0.38, 0], buff=0, color=TEXT, stroke_width=2.8, max_tip_length_to_length_ratio=0.28)
        a_pol = Arrow([0.38, -0.35, 0], [0.38, 0.45, 0], buff=0, color=TEXT, stroke_width=2.8, max_tip_length_to_length_ratio=0.28)
        l2 = pill15("range-shift tests", size=24).next_to(lat_box, DOWN, buff=0.25)
        v2 = VGroup(lat_box, lat_lines, mtn, a_up, a_pol, l2).move_to([0.15, -0.20, 0]).set_z_index(20)

        # 3. Invasive-species forecasts: coastline outline + plain warning pin
        coast = Polygon(
            [-0.68, 0.52, 0], [0.15, 0.48, 0], [0.42, 0.12, 0], [0.22, -0.22, 0],
            [0.58, -0.48, 0], [-0.15, -0.58, 0], [-0.68, -0.35, 0],
            fill_color=EMPTY_GRAY, fill_opacity=0.22, stroke_color=TEXT, stroke_width=2.4,
        )
        wpin_tri = Triangle(fill_color=TEXT, fill_opacity=0.95, stroke_color=SLATE, stroke_width=1.5).scale(0.24).move_to([0.08, 0.08, 0])
        wpin_ex = T("!", size=22, color=SLATE, weight=BOLD).move_to([0.08, 0.04, 0])
        wpin_ex.layout_ok = True
        l3 = pill15("invasive-species forecasts", size=22).next_to(coast, DOWN, buff=0.25)
        v3 = VGroup(coast, wpin_tri, wpin_ex, l3).move_to([4.15, -0.20, 0]).set_z_index(20)

        self.at("kilometer")
        self.play(FadeIn(v1, scale=0.85), run_time=0.5)
        self.play(v1.animate.scale(1.08), rate_func=there_and_back, run_time=0.35)

        self.at("range shifts")
        self.play(FadeIn(v2, scale=0.85), run_time=0.5)
        self.play(v2.animate.scale(1.08), rate_func=there_and_back, run_time=0.35)

        self.at("invasive species forecasts")
        self.play(FadeIn(v3, scale=0.85), run_time=0.5)
        self.play(v3.animate.scale(1.08), rate_func=there_and_back, run_time=0.35)

        self.wait(0.55)
        self.play(FadeOut(v1), FadeOut(v2), FadeOut(v3), bg.animate.set_opacity(1.0), run_time=0.7)
        self.finish()


class S16Close(SpokenScene):
    def construct(self):
        # Crop plate_map to the painted map area and place it in the right half
        from PIL import Image
        import tempfile
        src = Image.open(MEDIA / "plate_map.png")
        crop_w = int(round(src.width * 0.6471))
        cropped_path = Path(tempfile.gettempdir()) / "sdm_plate_map_crop.png"
        if not cropped_path.exists():
            src.crop((0, 0, crop_w, src.height)).save(cropped_path)

        panel_w = 5.95
        panel_h = panel_w / (crop_w / src.height)
        cR = np.array([3.20, -0.25, 0.0])
        sx = panel_w / 9.203
        sy = panel_h / 8.0

        def to_panel(pt):
            fx = (pt[0] - (-7.111)) / 9.203
            fy = (pt[1] - (-4.0)) / 8.0
            return np.array([
                cR[0] - panel_w / 2 + fx * panel_w,
                cR[1] - panel_h / 2 + fy * panel_h,
                0.0,
            ])

        map_img = ImageMobject(str(cropped_path)).set_width(panel_w).move_to(cR).set_z_index(-10)
        map_frame = Rectangle(
            width=panel_w, height=panel_h,
            stroke_color=TEXT, stroke_width=2.0, stroke_opacity=0.45,
        ).move_to(cR).set_z_index(12)
        map_frame.layout_ok = True

        band = VGroup()
        for r, c, p, w, rn in SQUARES:
            if in_box(w, rn, FULL_BOX):
                q = Rectangle(
                    width=DW * sx * 0.98,
                    height=DH * sy * 0.98,
                    fill_color=FLOWER_TEAL, fill_opacity=0.45,
                    stroke_color=FLOWER_TEAL, stroke_width=1.0,
                ).move_to(to_panel(p)).set_z_index(4)
                q.layout_ok = True
                band.add(q)

        p_sqs = VGroup()
        p_qs = VGroup()
        for r, c, p, w, rn in NBR_SQUARES:
            pt = to_panel(p)
            sq = DashedVMobject(
                Rectangle(
                    width=DW * sx * 0.98,
                    height=DH * sy * 0.98,
                    fill_color=NBR_PURPLE, fill_opacity=0.10,
                    stroke_color=NBR_PURPLE, stroke_width=1.8,
                ),
                num_dashes=12, dashed_ratio=0.55,
            ).move_to(pt).set_z_index(6)
            sq.layout_ok = True
            p_sqs.add(sq)
            q = T("?", size=22, color=NBR_PURPLE, weight=BOLD).move_to(pt).set_z_index(9)
            q.layout_ok = True
            p_qs.add(q)

        badge = level_badge(3)
        self.add(map_img, map_frame, band, p_sqs, badge)

        # Full HopLadder at frame LEFT (house-film placement)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-6.05, y_bottom=-2.45, spacing=1.35, text_w=5.1,
            hex_h=0.68, level_size=22, title_size=22, note_size=22,
        )
        self.play(FadeOut(badge), FadeIn(lad), run_time=0.65)

        self.at("distribution")
        self.play(FadeIn(lad.fill(0, "Filter the map by climate")), run_time=0.45)

        self.at("map")
        self.play(FadeIn(lad.fill(1, "Box the sightings,\npaint the squares")), run_time=0.45)

        self.at("climate")
        self.play(FadeIn(lad.fill(2, "Check with held-back sightings")), run_time=0.45)

        self.at("a")
        self.play(FadeIn(lad.fill(3, "Plant seeds to test the edge")), run_time=0.45)

        self.at("could live")
        a_start = to_panel(np.array([-1.25, 0.70, 0.0]))
        a_end = to_panel(np.array([-0.55, 1.12, 0.0]))
        v_dash = DashedLine(a_start, a_end, dash_length=0.09, dashed_ratio=0.55,
                            color=FLOWER_TEAL, stroke_width=3.6)
        v_tip = Triangle(fill_color=FLOWER_TEAL, fill_opacity=0.65, stroke_width=0).scale(0.085).rotate(-0.98).move_to(a_end)
        v_q = T("?", size=24, color=NBR_PURPLE, weight=BOLD).move_to(a_end + np.array([0.14, 0.08, 0.0]))
        v_q.layout_ok = True
        v_arrow = VGroup(v_dash, v_tip, v_q).set_z_index(16)
        self.play(
            FadeIn(p_qs),
            Create(v_arrow[0]), FadeIn(v_arrow[1]), FadeIn(v_arrow[2]),
            run_time=0.45,
        )
        self.play(
            *[sq.animate.scale(1.12) for sq in p_sqs],
            *[q.animate.scale(1.25) for q in p_qs],
            rate_func=there_and_back,
            run_time=0.50,
        )
        self.finish()


class S17End(EndCard):
    LINE = "Distribution models map where climate matches\na species' sightings, not everywhere it could live."
