# COLOUR MAP (one colour per concept for the whole film)
#   ORANGE  (#F59038): electrodes, their leads, microphone glyphs
#   WHITE   (#F4F6F9): raw voltage traces, generic cells, charge +/- marks, time axis, cursors
#   TEAL    (#3FB8C0): cell A and unit A
#   MAGENTA (#F062B2): cell B and unit B
#   SKY     (#5EA8FF): hidden cell C (revealed only from s13; dim WHITE at 0.30 opacity before s13)
#   YELLOW  (#F5D04E): recovery-time windows
#   RED     (#F25C54): failure marks (close-pair brackets, cross, "too close", "fail: likely mixed")
#   GREEN   (#4CD97B): passed check mark
#   GOLD    (#D4A843): level badge active rung & level name, title rule (house standard)
#
# ONE WORLD CARRIED:
#   A dish of nerve cells grown on a gold electrode grid (plate_dish.png), zooming into a four-pad
#   macro patch of that grid (plate_patch.png) with three fixed cells beside the pads (A, B, and
#   hidden C), building four live voltage traces in the empty right slate area, sorting them into
#   two spike-tick rows on a shared clock, checking recovery-time windows, revealing the hidden cell,
#   and returning to the whole dish at the close.
#
# PER-SCENE CHANGE LOG (what changes on screen and what it is computed from):
#   s00_g7_hook       Randomly seeded cell flashes crackle across the dish grid; orange ring pulses
#                     around the grid; two far-apart dots flash in sequence with fading halos and '?' appears.
#   s01_title         Standard TitleCard over dimmed plate_dish with gently flashing glow dots.
#   s02_g7_array      Pushes from dish to plate_patch; draws fixed cells A/B/hidden C; analogy beat
#                     shows orange microphone glyphs and expanding/fading white sound rings from cell A,
#                     with computed 1/d^2-style loudness bars jumping beside each pad (tall, short, 0, 0).
#   s03_hs_fire       Hex hops to High school; gap bracket marks cell A-to-pad-1 distance; zoomed
#                     inset opens showing white '+' charges streaming across the membrane INTO cell A,
#                     while the outside fluid ring briefly turns dark slate with white '-' marks.
#   s04_hs_trace      Four computed white voltage traces (fixed-seed noise + A, B, C spike waveforms)
#                     draw left-to-right behind a sweeping vertical pen line; source cells flash when
#                     the pen crosses each spike; circle marks first spike; fuzz bracket; pad 4 brightens.
#   s05_hs_uses       Cutaway to plate_uses; each object brightens in turn with a live action (wavy
#                     recorded lines draw on chart paper; drug drop falls from dropper into dish; wells
#                     shimmer), labeled by job title, then fades back to plate_patch traces.
#   s06_col_clues     Hex hops to College; cell A/B pills appear; electrode 2 brightens with dashed
#                     leaders from A & B; vertical teal/magenta bands highlight and recolor example
#                     spikes at t=1.0 (A) and t=1.8 (B) while source cells pulse.
#   s07_col_sort      Remaining spikes recolor left-to-right (including C at 2.92 as teal); traces
#                     compress upward; ticks drop straight down into unit A and unit B rows on one
#                     shared clock; vertical guides flash from t=1.0 and t=1.8 to the time axis.
#   s08_col_predict   Traces fade; rows expand; unit A ticks pulse as teal '4' appears, unit B ticks
#                     pulse as magenta '4' appears; predict question card appears.
#   s09_pause         Silent PredictPause holding rows, counts, time axis, cells and question still.
#   s10_col_answer    Question fades; '=' appears between counts; vertical white cursor sweeps 0..6,
#                     flashing ticks and matching cells (at 2.92 cell A stays dark, hidden C flickers
#                     faint white), showing cursor never hits both rows at once; counts dim slightly.
#   s11_grad_recovery Hex hops to Graduate; row B dims; yellow recovery window grows rightward from
#                     unit A's t=1.0 tick (0.40 on the 0-6 clock), stops well short of t=2.6, flashes.
#   s12_grad_check    Yellow recovery windows grow after every tick in both rows; green check on B;
#                     red bracket + 'too close' on A's (2.6, 2.92) pair; both rows scroll left through
#                     a computed longer stretch showing 3 more close pairs in A and none in B; red cross.
#   s13_grad_hidden   Hidden cell C separates slightly along pad 1's rim, lights sky blue with
#                     'hidden cell' pill; second tick of every red-bracketed pair in view recolors
#                     sky blue; 'pass: not proof' and 'fail: likely mixed' tags appear.
#   s14_grad_enabled  Cutaway to plate_enabled; band of white glow dots sweeps across the developing
#                     retina sheet; smooth computed frequency-increasing wave curve draws below the
#                     organoid tissue ball.
#   s15_close         Back to plate_dish with teal and magenta dots firing into two small tick rows;
#                     corner badge grows into full HopLadder filling each rung title on its cue.
#   s16_end           Standard EndCard with word-for-word endLine from script.json.

from bp_parts import *
from bp_ladder import HopLadder

# ---------------------------------------------------------------------------
# Film palette
# ---------------------------------------------------------------------------
ORANGE = "#F59038"
WHITE = "#F4F6F9"
TEAL = "#3FB8C0"
MAGENTA = "#F062B2"
SKY = "#5EA8FF"
YELLOW = "#F5D04E"
RED = "#F25C54"
GREEN = "#4CD97B"
GOLD = "#D4A843"
SLATE_PILL = "#141923"

LEVELS = ["Grade 7", "High school", "College", "Graduate"]

# ---------------------------------------------------------------------------
# Plate geometry (measured from the actual PNGs at 16:9 Manim frame 14.222 x 8)
# ---------------------------------------------------------------------------
FRAME_W = 14.222222
FRAME_H = 8.0

# plate_patch.png gold pads
PAD_X = -4.006
PAD_YS = [2.482, 0.701, -1.088, -2.878]
PAD_R = 0.500

# Fixed cell positions on plate_patch.png (same across every patch scene)
CELL_A_POS = np.array([-4.88, 2.10, 0.0])       # beside pad 1 left edge, clear gap
CELL_C_HIDDEN_POS = np.array([-4.93, 2.26, 0.0])  # tucked under A, same dist to pad 1
CELL_C_REVEAL_POS = np.array([-4.90, 2.70, 0.0])  # separated along pad 1 rim in s13
CELL_B_POS = np.array([-4.92, 0.05, 0.0])       # beside pads 2 & 3, nearer pad 2

# Trace / raster clock x-range on plate_patch.png
TX0 = -1.25
TX1 = 5.45
T_MIN = 0.0
T_MAX = 6.0

# Schematic spike times (0..6 window)
SPIKES_A_TRUE = [1.0, 2.6, 4.4]
SPIKES_C_TRUE = [2.92]
SPIKES_A = sorted(SPIKES_A_TRUE + SPIKES_C_TRUE)   # [1.0, 2.6, 2.92, 4.4]
SPIKES_B = [1.8, 3.4, 5.0, 5.6]
REFRAC_W = 0.40  # 1/15 of 0..6 window (schematic)

# Extended scroll stretch for s12 and s13 (same scale, scrolled left to [5.5, 11.5])
EXT_A_TRUE = [6.6, 8.0, 9.6]
EXT_C_TRUE = [6.95, 8.32, 9.90]
EXT_A_ALL = sorted(SPIKES_A_TRUE + SPIKES_C_TRUE + EXT_A_TRUE + EXT_C_TRUE)
EXT_B_ALL = SPIKES_B + [6.8, 7.9, 9.0, 10.1]
CLOSE_PAIRS_ALL = [(2.6, 2.92), (6.6, 6.95), (8.0, 8.32), (9.6, 9.90)]
SCROLL_T0 = 5.5
SCROLL_T1 = 11.5

# plate_dish.png grid landmark
DISH_GRID_CENTER = np.array([2.159, 0.225, 0.0])
DISH_GRID_W = 1.97
DISH_GRID_H = 1.55

# Raster row y-positions (expanded mode s08..s13, and compact mode s07)
ROW_A_Y_FULL = 0.95
ROW_B_Y_FULL = -0.70
AXIS_Y_FULL = -1.75

ROW_A_Y_COMPACT = -0.88
ROW_B_Y_COMPACT = -1.88
AXIS_Y_COMPACT = -2.62


def t_to_x(t, t0=T_MIN, t1=T_MAX, x0=TX0, x1=TX1):
    return x0 + (t - t0) / (t1 - t0) * (x1 - x0)


def plate_img(filename, opacity=1.0):
    img = ImageMobject(f"media/{filename}")
    img.set_height(FRAME_H)
    img.move_to(ORIGIN)
    img.set_opacity(opacity)
    img.set_z_index(-20)
    img.layout_ok = True
    return img


def dark_pill(label, pad_x=0.16, pad_y=0.10, fill_opacity=0.88, stroke_color=None, stroke_width=1.5):
    sc = stroke_color if stroke_color is not None else label.get_color()
    box = RoundedRectangle(
        corner_radius=0.10,
        width=label.width + 2 * pad_x,
        height=label.height + 2 * pad_y,
        fill_color=SLATE_PILL,
        fill_opacity=fill_opacity,
        stroke_color=sc,
        stroke_width=stroke_width,
    ).move_to(label)
    g = VGroup(box, label)
    g.box = box
    g.label = label
    return g


def make_cell_body(pos, color, radius=0.22, opacity=1.0, seed=0):
    """Filled, softly glowing rounded nerve cell body with 3 short branches."""
    rng = np.random.default_rng(seed)
    p = np.array(pos, dtype=float)
    halo = Circle(radius=radius * 1.48, stroke_width=0, fill_color=color, fill_opacity=0.18 * opacity).move_to(p)
    halo.layout_ok = True
    branches = VGroup()
    base_angles = [np.pi * 0.72, np.pi * 1.05, np.pi * 1.38]
    for a in base_angles:
        ang = a + rng.uniform(-0.18, 0.18)
        d = np.array([np.cos(ang), np.sin(ang), 0.0])
        b1 = p + d * (radius * 0.75)
        b2 = p + d * (radius * 1.85)
        ln = Line(b1, b2, color=color, stroke_width=3.8, stroke_opacity=0.85 * opacity)
        ln.set_cap_style(CapStyleType.ROUND)
        ln.layout_ok = True
        branches.add(ln)
    soma = Circle(radius=radius, stroke_color=color, stroke_width=1.6, stroke_opacity=opacity,
                  fill_color=color, fill_opacity=0.92 * opacity).move_to(p)
    soma.layout_ok = True
    core = Circle(radius=radius * 0.36, stroke_width=0, fill_color=WHITE, fill_opacity=0.25 * opacity).move_to(p)
    core.layout_ok = True
    g = VGroup(halo, branches, soma, core)
    g.soma = soma
    g.halo = halo
    g.branches = branches
    g.set_z_index(5)
    return g


def make_three_cells(c_revealed=False):
    cell_a = make_cell_body(CELL_A_POS, TEAL, radius=0.22, opacity=1.0, seed=11)
    cell_b = make_cell_body(CELL_B_POS, MAGENTA, radius=0.24, opacity=1.0, seed=22)
    if c_revealed:
        cell_c = make_cell_body(CELL_C_REVEAL_POS, SKY, radius=0.21, opacity=1.0, seed=33)
    else:
        cell_c = make_cell_body(CELL_C_HIDDEN_POS, WHITE, radius=0.21, opacity=0.30, seed=33)
    cell_c.set_z_index(4)
    cell_a.set_z_index(6)
    cell_b.set_z_index(6)
    return cell_a, cell_b, cell_c


def make_cell_pills():
    pa = dark_pill(T("cell A", 24, TEAL, weight=BOLD), pad_x=0.14, pad_y=0.09, stroke_color=TEAL, stroke_width=1.5)
    pa.move_to([CELL_A_POS[0] - 0.12, CELL_A_POS[1] - 0.48, 0.0])
    pb = dark_pill(T("cell B", 24, MAGENTA, weight=BOLD), pad_x=0.14, pad_y=0.09, stroke_color=MAGENTA, stroke_width=1.5)
    pb.move_to([CELL_B_POS[0] - 0.12, CELL_B_POS[1] - 0.52, 0.0])
    pa.set_z_index(12)
    pb.set_z_index(12)
    return pa, pb


# ---------------------------------------------------------------------------
# Mini level badge (identical size & position in every spoken ladder scene)
# Inside x: -6.35 .. -3.60, y: 1.75 .. 3.55
# ---------------------------------------------------------------------------
def level_badge(level_index, over_glass=True):
    """Mini HopLadder on top-left corner with level name to its right in GOLD bold size 32."""
    x = -6.10
    half = 0.18
    y_bot = 1.98
    spacing = 0.38
    y_top = y_bot + 3 * spacing

    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.10, 0], [x + s * half, y_top + 0.28, 0],
             color=TEXT, stroke_width=2.8)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=3.8)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold_rung = Line([x - half * 0.85, y_bot + level_index * spacing, 0],
                     [x + half * 0.85, y_bot + level_index * spacing, 0],
                     color=GOLD, stroke_width=5.0)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hexm = hex_mascot(height=0.33)
    hexm.move_to([x, y_bot + level_index * spacing + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True

    lab_txt = T(LEVELS[level_index], size=32, color=GOLD, weight=BOLD)
    lab_txt.move_to([-5.70, 3.24, 0], aligned_edge=LEFT)
    if over_glass:
        lab_bg = RoundedRectangle(
            corner_radius=0.08,
            width=lab_txt.width + 0.16,
            height=lab_txt.height + 0.10,
            fill_color=SLATE_PILL,
            fill_opacity=0.80,
            stroke_width=0,
        ).move_to(lab_txt)
        lab_bg.layout_ok = True
        label = VGroup(lab_bg, lab_txt)
    else:
        label = lab_txt

    badge = VGroup(rails, rungs, gold_rung, hexm, label)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold_rung = gold_rung
    badge.hex = hexm
    badge.label = label
    badge.label_txt = lab_txt
    badge.x_pos = x
    badge.y_bot = y_bot
    badge.spacing = spacing
    badge.level_index = level_index
    badge.over_glass = over_glass
    badge.set_z_index(30)
    return badge


def hop_badge(scene, badge, new_index, run_time=0.6):
    """Hop Hex up one rung in a short arc, slide gold rung, swap level name, single 1.3x pop."""
    x = badge.x_pos
    y_new = badge.y_bot + new_index * badge.spacing
    hex_target = np.array([x, y_new + badge.hex.height / 2 + 0.03, 0])

    new_txt = T(LEVELS[new_index], size=32, color=GOLD, weight=BOLD)
    new_txt.move_to([-5.70, 3.24, 0], aligned_edge=LEFT)
    if badge.over_glass:
        new_bg = RoundedRectangle(
            corner_radius=0.08,
            width=new_txt.width + 0.16,
            height=new_txt.height + 0.10,
            fill_color=SLATE_PILL,
            fill_opacity=0.80,
            stroke_width=0,
        ).move_to(new_txt)
        new_bg.layout_ok = True
        new_label = VGroup(new_bg, new_txt)
    else:
        new_label = new_txt
    new_label.set_z_index(30)

    old_label = badge.label
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(hex_target),
        badge.gold_rung.animate.move_to([x, y_new, 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.remove(old_label)
    badge.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    badge.label_txt = new_txt
    badge.level_index = new_index
    scene.play(
        badge.hex.animate.scale(1.3).shift(UP * 0.02),
        rate_func=there_and_back,
        run_time=0.22,
    )


# ---------------------------------------------------------------------------
# Computed voltage waveforms (shared between s04, s06, s07)
# ---------------------------------------------------------------------------
def _spike_wave_a(dt):
    """Cell A & C waveform: narrow downward trough then small upward rebound."""
    if dt < -0.08 or dt > 0.24:
        return 0.0
    neg = -1.0 * np.exp(-((dt / 0.026) ** 2))
    pos = 0.28 * np.exp(-(((dt - 0.075) / 0.045) ** 2))
    return neg + pos


def _spike_wave_b(dt):
    """Cell B waveform: wider downward trough with larger slow upward rebound."""
    if dt < -0.10 or dt > 0.34:
        return 0.0
    neg = -1.0 * np.exp(-((dt / 0.044) ** 2))
    pos = 0.44 * np.exp(-(((dt - 0.115) / 0.068) ** 2))
    return neg + pos


def compute_traces(n_pts=480, seed=7):
    """Return (ts, waves[4]) for channels 1..4 on the 0..6 window."""
    rng = np.random.default_rng(seed)
    ts = np.linspace(T_MIN, T_MAX, n_pts)
    noise_amp = 0.095
    waves = [rng.normal(0.0, noise_amp, n_pts) for _ in range(4)]
    for t0 in SPIKES_A:
        dt = ts - t0
        w = np.array([_spike_wave_a(d) for d in dt])
        waves[0] += 0.72 * w   # big on ch 1 (~6-7x fuzz)
        waves[1] += 0.24 * w   # small on ch 2
    for t0 in SPIKES_B:
        dt = ts - t0
        w = np.array([_spike_wave_b(d) for d in dt])
        waves[1] += 0.68 * w   # big on ch 2
        waves[2] += 0.40 * w   # medium on ch 3
    return ts, waves


def build_trace_curve(ts, ys, ch_y, x0=TX0, x1=TX1, y_scale=0.62, color=WHITE, width=3.8, t_start=T_MIN, t_end=T_MAX):
    mask = (ts >= t_start - 1e-6) & (ts <= t_end + 1e-6)
    sub_t = ts[mask]
    sub_y = ys[mask]
    if len(sub_t) < 2:
        return VMobject()
    pts = [np.array([t_to_x(t, T_MIN, T_MAX, x0, x1), ch_y + y * y_scale, 0.0]) for t, y in zip(sub_t, sub_y)]
    m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
    m.set_points_as_corners(pts)
    m.layout_ok = True
    return m


def make_channel_elements(pad_ys=PAD_YS, x0=TX0, x1=TX1):
    """Gold lead extensions to white channel labels '1'..'4'."""
    leads = VGroup()
    labels = VGroup()
    for i, py in enumerate(pad_ys):
        ln = Line([PAD_X + PAD_R + 0.02, py, 0], [x0 - 0.50, py, 0],
                  color=ORANGE, stroke_width=2.5, stroke_opacity=0.75)
        ln.layout_ok = True
        leads.add(ln)
        lb = T(str(i + 1), size=26, color=WHITE, weight=BOLD).move_to([x0 - 0.28, py, 0])
        labels.add(lb)
    return leads, labels


def make_dish_dots(seed=42, n=32):
    """About 30 small soft WHITE glow dots over the blurred cell web on plate_dish.png."""
    rng = np.random.default_rng(seed)
    dots = VGroup()
    cx, cy = DISH_GRID_CENTER[0], DISH_GRID_CENTER[1]
    for _ in range(n):
        ang = rng.uniform(0, TAU)
        rad = rng.uniform(0.15, 2.35)
        px = cx + rad * np.cos(ang) * 1.15
        py = cy + rad * np.sin(ang) * 0.88
        r = rng.uniform(0.055, 0.095)
        halo = Dot([px, py, 0], radius=r * 1.9, color=WHITE).set_opacity(0.08)
        core = Dot([px, py, 0], radius=r, color=WHITE).set_opacity(0.28)
        halo.layout_ok = True
        core.layout_ok = True
        d = VGroup(halo, core)
        d.halo = halo
        d.core = core
        dots.add(d)
    dots.set_z_index(4)
    return dots


def make_time_axis(y, x0=TX0, x1=TX1, label="time →"):
    ax = Line([x0, y, 0], [x1 + 0.12, y, 0], color=WHITE, stroke_width=3.2)
    tip = Triangle(fill_color=WHITE, fill_opacity=1.0, stroke_width=0).scale(0.10).rotate(-PI / 2).move_to([x1 + 0.14, y, 0])
    lab = T(label, size=24, color=WHITE).next_to(ax, DOWN, buff=0.14).align_to(ax, RIGHT)
    ax.layout_ok = True
    tip.layout_ok = True
    g = VGroup(ax, tip, lab)
    g.line = ax
    g.label = lab
    return g


def make_tick(x, y, color=WHITE, height=0.46, width=7.0):
    tk = Line([x, y - height / 2, 0], [x, y + height / 2, 0], color=color, stroke_width=width)
    tk.set_cap_style(CapStyleType.ROUND)
    tk.layout_ok = True
    return tk


def make_row_label(text, color, y, x0=TX0):
    lab = T(text, size=26, color=color, weight=BOLD).move_to([x0 - 0.55, y + 0.44, 0], aligned_edge=LEFT)
    return lab


def make_count_chip(text, color, y, x=TX1 + 0.56):
    box = RoundedRectangle(corner_radius=0.12, width=0.66, height=0.58,
                           fill_color=SLATE_PILL, fill_opacity=0.92,
                           stroke_color=color, stroke_width=3.0).move_to([x, y, 0])
    num = M(text, size=32, color=color, weight=BOLD).move_to(box)
    g = VGroup(box, num)
    g.box = box
    g.num = num
    return g


def make_check_mark(pos, color=GREEN, scale=0.34):
    p = np.array(pos, dtype=float)
    pts = [p + scale * np.array([-0.45, -0.02, 0]),
           p + scale * np.array([-0.10, -0.38, 0]),
           p + scale * np.array([0.48, 0.42, 0])]
    m = VMobject(stroke_color=color, stroke_width=7.0)
    m.set_points_as_corners(pts)
    m.set_cap_style(CapStyleType.ROUND)
    m.joint_type = LineJointType.ROUND
    m.layout_ok = True
    return m


def make_cross_mark(pos, color=RED, scale=0.28):
    p = np.array(pos, dtype=float)
    l1 = Line(p + scale * np.array([-0.42, -0.42, 0]), p + scale * np.array([0.42, 0.42, 0]),
              color=color, stroke_width=7.0)
    l2 = Line(p + scale * np.array([-0.42, 0.42, 0]), p + scale * np.array([0.42, -0.42, 0]),
              color=color, stroke_width=7.0)
    l1.set_cap_style(CapStyleType.ROUND)
    l2.set_cap_style(CapStyleType.ROUND)
    l1.layout_ok = True
    l2.layout_ok = True
    return VGroup(l1, l2)


def make_bracket_above(x_left, x_right, y_base, color=RED, label="too close"):
    h = 0.16
    p1 = [x_left, y_base, 0]
    p2 = [x_left, y_base + h, 0]
    p3 = [x_right, y_base + h, 0]
    p4 = [x_right, y_base, 0]
    br = VMobject(stroke_color=color, stroke_width=3.6)
    br.set_points_as_corners([p1, p2, p3, p4])
    br.layout_ok = True
    g = VGroup(br)
    if label:
        lab = T(label, size=22, color=color, weight=BOLD).move_to([(x_left + x_right) / 2, y_base + h + 0.18, 0])
        g.add(lab)
        g.label = lab
    g.bracket = br
    return g


def make_mic_glyph(pos, color=ORANGE, size=0.34):
    p = np.array(pos, dtype=float)
    head = RoundedRectangle(corner_radius=size * 0.24, width=size * 0.48, height=size * 0.72,
                            fill_color=color, fill_opacity=0.85, stroke_color=SLATE_PILL, stroke_width=2.0).move_to(p + UP * size * 0.12)
    cradle = Arc(radius=size * 0.36, start_angle=PI, angle=PI, arc_center=p + UP * size * 0.04,
                 stroke_color=color, stroke_width=3.5)
    stem = Line(p + DOWN * size * 0.32, p + DOWN * size * 0.56, color=color, stroke_width=3.5)
    base = Line(p + DOWN * size * 0.56 + LEFT * size * 0.22, p + DOWN * size * 0.56 + RIGHT * size * 0.22,
                color=color, stroke_width=3.5)
    g = VGroup(head, cradle, stem, base)
    for m in g:
        m.layout_ok = True
    g.head = head
    g.set_z_index(12)
    return g


def build_raster_rows(ts_a, ts_b, row_a_y, row_b_y, axis_y, t0=T_MIN, t1=T_MAX, color_a=TEAL, color_b=MAGENTA,
                      tick_h=0.46, tick_w=7.5):
    """Build baseline lines and ticks for unit A & unit B on [t0, t1]."""
    base_a = Line([TX0, row_a_y, 0], [TX1, row_a_y, 0], color=GREY, stroke_width=2.0, stroke_opacity=0.55)
    base_b = Line([TX0, row_b_y, 0], [TX1, row_b_y, 0], color=GREY, stroke_width=2.0, stroke_opacity=0.55)
    base_a.layout_ok = True
    base_b.layout_ok = True
    ticks_a = VGroup()
    for t in ts_a:
        if t0 <= t <= t1:
            tk = make_tick(t_to_x(t, t0, t1), row_a_y, color=color_a, height=tick_h, width=tick_w)
            tk.spike_t = t
            ticks_a.add(tk)
    ticks_b = VGroup()
    for t in ts_b:
        if t0 <= t <= t1:
            tk = make_tick(t_to_x(t, t0, t1), row_b_y, color=color_b, height=tick_h, width=tick_w)
            tk.spike_t = t
            ticks_b.add(tk)
    axis = make_time_axis(axis_y)
    return base_a, base_b, ticks_a, ticks_b, axis


def make_refrac_window(t, y, t0=T_MIN, t1=T_MAX, height=0.52, opacity=0.30, width_t=REFRAC_W):
    x_l = t_to_x(t, t0, t1)
    x_r = min(TX1, t_to_x(t + width_t, t0, t1))
    w = max(0.02, x_r - x_l)
    r = Rectangle(width=w, height=height, stroke_color=YELLOW, stroke_width=1.2, stroke_opacity=0.55,
                  fill_color=YELLOW, fill_opacity=opacity).move_to([x_l + w / 2, y, 0])
    r.layout_ok = True
    r.set_z_index(1)
    return r


def make_left_schematic_tag():
    t = T("schematic", size=22, color=GREY)
    t.move_to([-6.25 + t.width / 2, -3.35, 0])
    return t


# ---------------------------------------------------------------------------
# Scenes
# ---------------------------------------------------------------------------
class S00G7Hook(SpokenScene):
    def construct(self):
        dish = plate_img("plate_dish.png")
        dots = make_dish_dots(seed=42, n=32)
        badge = level_badge(0, over_glass=False)
        stag = make_left_schematic_tag()

        self.add(dish, dots, stag)
        self.play(FadeIn(badge), run_time=0.4)

        # Random crackle updater over the whole dish
        rng = np.random.default_rng(101)
        flash_phase = ValueTracker(0.0)
        events = []
        t_cur = 0.25
        while t_cur < 9.4:
            k = int(rng.integers(2, 4))
            idxs = rng.choice(len(dots), size=k, replace=False)
            for idx in idxs:
                events.append((t_cur + float(rng.uniform(0.0, 0.25)), int(idx)))
            t_cur += float(rng.uniform(0.32, 0.55))

        def crackle(mob, dt):
            now = flash_phase.get_value()
            for i, d in enumerate(mob):
                glow = 0.0
                for et, ei in events:
                    if ei == i and 0.0 <= now - et <= 0.42:
                        u = (now - et) / 0.42
                        glow = max(glow, np.sin(u * np.pi))
                d.core.set_opacity(0.24 + 0.76 * glow)
                d.halo.set_opacity(0.06 + 0.42 * glow)

        dots.add_updater(crackle)
        self.play(flash_phase.animate.set_value(2.0), run_time=2.0, rate_func=linear)

        self.at("fire tiny electrical signals")
        self.play(flash_phase.animate.set_value(5.4), run_time=3.4, rate_func=linear)

        self.at("record many at once")
        ring = RoundedRectangle(corner_radius=0.14, width=DISH_GRID_W + 0.36, height=DISH_GRID_H + 0.36,
                                stroke_color=ORANGE, stroke_width=5.0, fill_opacity=0).move_to(DISH_GRID_CENTER)
        ring.layout_ok = True
        self.play(
            Create(ring, run_time=0.5),
            flash_phase.animate.set_value(6.8),
            rate_func=linear,
        )
        self.play(FadeOut(ring, run_time=0.55), flash_phase.animate.set_value(7.4), rate_func=linear)

        self.at("which cell fired when")
        dots.remove_updater(crackle)
        d_left = dots[2]
        d_right = dots[17]
        # pick two visibly far apart dots explicitly
        p_a = DISH_GRID_CENTER + np.array([-1.65, 0.65, 0])
        p_b = DISH_GRID_CENTER + np.array([1.75, -0.75, 0])
        halo_a = Circle(radius=0.38, stroke_color=WHITE, stroke_width=4.0, fill_color=WHITE, fill_opacity=0.25).move_to(p_a)
        halo_b = Circle(radius=0.38, stroke_color=WHITE, stroke_width=4.0, fill_color=WHITE, fill_opacity=0.25).move_to(p_b)
        dot_a = Dot(p_a, radius=0.11, color=WHITE)
        dot_b = Dot(p_b, radius=0.11, color=WHITE)
        q_chip = RoundedRectangle(corner_radius=0.22, width=1.45, height=1.45,
                                  fill_color=SLATE_PILL, fill_opacity=0.90,
                                  stroke_color=WHITE, stroke_width=4.0).move_to([-4.55, -0.35, 0])
        q_txt = T("?", size=84, color=WHITE, weight=BOLD).move_to(q_chip)
        q_group = VGroup(q_chip, q_txt)
        q_group.set_z_index(10)

        self.play(FadeIn(dot_a), FadeIn(halo_a), halo_a.animate.scale(1.6).set_opacity(0.25), run_time=0.55)
        self.play(
            FadeOut(halo_a),
            FadeIn(dot_b),
            FadeIn(halo_b),
            halo_b.animate.scale(1.6).set_opacity(0.25),
            FadeIn(q_group, scale=0.85),
            run_time=0.65,
        )
        self.play(FadeOut(halo_b), run_time=0.45)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Multielectrode Arrays, From Microphones to Sorted Spikes"


class S02G7Array(SpokenScene):
    def construct(self):
        dish = plate_img("plate_dish.png")
        dots = make_dish_dots(seed=42, n=28)
        badge = level_badge(0, over_glass=True)
        stag = scope_tag("schematic", size=22, color=GREY)
        self.add(dish, dots, badge, stag)

        self.at("multi")
        mea_txt = T("multielectrode array\n(MEA)", size=30, color=ORANGE, weight=BOLD, line_spacing=0.95)
        mea_txt.move_to([-4.65, -0.35, 0])
        ring = RoundedRectangle(corner_radius=0.14, width=DISH_GRID_W + 0.36, height=DISH_GRID_H + 0.36,
                                stroke_color=ORANGE, stroke_width=5.0, fill_opacity=0).move_to(DISH_GRID_CENTER)
        ring.layout_ok = True
        self.play(FadeIn(mea_txt, shift=UP * 0.1), Create(ring), run_time=0.65)
        self.play(FadeOut(ring), run_time=0.55)

        self.at("tiny sensors called electrodes")
        patch = plate_img("plate_patch.png", opacity=1.0)
        cell_a, cell_b, cell_c = make_three_cells(c_revealed=False)
        self.play(
            FadeOut(mea_txt),
            FadeOut(dots),
            FadeOut(dish),
            FadeIn(patch),
            run_time=0.85,
        )
        self.play(FadeIn(cell_a), FadeIn(cell_b), FadeIn(cell_c), run_time=0.6)

        elec_lab = T("electrode", size=30, color=ORANGE, weight=BOLD).move_to([-1.15, PAD_YS[0], 0], aligned_edge=LEFT)
        leader = Line([PAD_X + PAD_R + 0.06, PAD_YS[0], 0], [elec_lab.get_left()[0] - 0.12, PAD_YS[0], 0],
                      color=ORANGE, stroke_width=3.2)
        leader.layout_ok = True
        self.play(Create(leader), FadeIn(elec_lab), run_time=0.55)

        self.at("like microphones under a crowd")
        mics = VGroup(*[make_mic_glyph([PAD_X, py, 0], color=ORANGE, size=0.40) for py in PAD_YS])
        bars_x = -0.30
        bar_max_w = 2.60
        bar_vals = [ValueTracker(0.0) for _ in range(4)]
        bar_labels = VGroup(*[T(f"{i+1}", size=24, color=WHITE, weight=BOLD).move_to([bars_x - 0.35, py, 0]) for i, py in enumerate(PAD_YS)])
        loud_head = T("signal strength", size=24, color=ORANGE).move_to([bars_x + bar_max_w / 2, PAD_YS[0] + 0.56, 0])
        bar_bgs = VGroup(*[
            Rectangle(width=bar_max_w, height=0.28, stroke_color=GREY, stroke_width=1.5, stroke_opacity=0.45,
                      fill_color=SLATE_PILL, fill_opacity=0.55).move_to([bars_x + bar_max_w / 2, py, 0])
            for py in PAD_YS
        ])
        for b in bar_bgs:
            b.layout_ok = True

        def mk_bar(i):
            def _make():
                w = max(0.01, bar_vals[i].get_value() * bar_max_w)
                r = Rectangle(width=w, height=0.24, stroke_width=0, fill_color=ORANGE,
                              fill_opacity=0.90 if bar_vals[i].get_value() > 0.02 else 0.0)
                r.move_to([bars_x + w / 2, PAD_YS[i], 0])
                r.layout_ok = True
                return r
            return always_redraw(_make)

        bars = VGroup(*[mk_bar(i) for i in range(4)])

        self.play(
            FadeOut(leader),
            FadeOut(elec_lab),
            FadeIn(mics),
            FadeIn(loud_head),
            FadeIn(bar_bgs),
            FadeIn(bar_labels),
            run_time=0.65,
        )
        self.add(bars)

        self.at("hears the nearest")
        # Expanding white sound rings from cell A, fading as they travel
        ring_prog = ValueTracker(0.0)

        def make_rings():
            p = ring_prog.get_value()
            g = VGroup()
            g.layout_ok = True
            for k in range(3):
                u = p - k * 0.28
                if 0.0 < u < 1.0:
                    rad = 0.25 + u * 4.4
                    op = (1.0 - u) ** 1.6 * 0.90
                    c = Circle(radius=rad, stroke_color=WHITE, stroke_width=max(1.0, 4.5 * (1.0 - u)),
                               stroke_opacity=op, fill_opacity=0).move_to(CELL_A_POS)
                    c.layout_ok = True
                    g.add(c)
            return g

        sound_rings = always_redraw(make_rings)
        sound_rings.layout_ok = True
        sound_rings.set_z_index(8)
        self.add(sound_rings)
        self.play(
            cell_a.soma.animate.set_fill(WHITE, opacity=1.0),
            ring_prog.animate.set_value(0.95),
            bar_vals[0].animate.set_value(0.94),
            bar_vals[1].animate.set_value(0.24),
            bar_vals[2].animate.set_value(0.0),
            bar_vals[3].animate.set_value(0.0),
            mics[0].head.animate.set_fill(WHITE, opacity=1.0),
            mics[1].head.animate.set_fill(ORANGE, opacity=0.45),
            mics[2].head.animate.set_fill(GREY, opacity=0.35),
            mics[3].head.animate.set_fill(GREY, opacity=0.35),
            run_time=1.4,
            rate_func=linear,
        )
        self.play(cell_a.soma.animate.set_fill(TEAL, opacity=0.92), run_time=0.25)

        self.at("fade fast with distance")
        ring_prog2 = ValueTracker(0.0)
        def make_rings2():
            p = ring_prog2.get_value()
            g = VGroup()
            g.layout_ok = True
            for k in range(3):
                u = p - k * 0.24
                if 0.0 < u < 1.0:
                    c = Circle(radius=0.25 + u * 4.2,
                               stroke_color=WHITE,
                               stroke_width=max(0.8, 4.0 * (1.0 - u)),
                               stroke_opacity=max(0.0, (1.0 - u) ** 1.9 * 0.85),
                               fill_opacity=0).move_to(CELL_A_POS)
                    c.layout_ok = True
                    g.add(c)
            return g

        sound_rings2 = always_redraw(make_rings2)
        sound_rings2.layout_ok = True
        sound_rings2.set_z_index(8)
        self.remove(sound_rings)
        self.add(sound_rings2)
        self.play(ring_prog2.animate.set_value(1.55), run_time=1.6, rate_func=linear)
        self.remove(sound_rings2)
        self.play(
            FadeOut(mics),
            FadeOut(bars),
            FadeOut(bar_bgs),
            FadeOut(bar_labels),
            FadeOut(loud_head),
            run_time=0.55,
        )
        self.finish()


class S03HsFire(SpokenScene):
    def construct(self):
        patch = plate_img("plate_patch.png")
        cell_a, cell_b, cell_c = make_three_cells(c_revealed=False)
        badge = level_badge(0, over_glass=True)
        stag = scope_tag("schematic", size=22, color=GREY)
        self.add(patch, cell_a, cell_b, cell_c, badge, stag)

        self.at("cells grow on")
        hop_badge(self, badge, 1, run_time=0.6)

        self.at("many sit near an electrode")
        # Short ORANGE bracket marking small gap between cell A and pad 1
        gx_l = CELL_A_POS[0] + 0.22
        gx_r = PAD_X - PAD_R
        gy = CELL_A_POS[1]
        gap_br = VGroup(
            Line([gx_l, gy, 0], [gx_r, gy, 0], color=ORANGE, stroke_width=4.0),
            Line([gx_l, gy - 0.12, 0], [gx_l, gy + 0.12, 0], color=ORANGE, stroke_width=3.5),
            Line([gx_r, gy - 0.12, 0], [gx_r, gy + 0.12, 0], color=ORANGE, stroke_width=3.5),
        )
        for m in gap_br:
            m.layout_ok = True
        gap_br.set_z_index(10)
        self.play(Create(gap_br), run_time=0.45)
        self.wait(0.6)
        self.play(FadeOut(gap_br), run_time=0.4)

        self.at("positive charges rush into it")
        # Zoomed circle inset in the empty right area (~40% frame height -> radius 1.72)
        ic = np.array([2.05, 0.22, 0.0])
        ir = 1.72
        inset_bg = Circle(radius=ir, fill_color=SLATE_PILL, fill_opacity=0.96, stroke_color=WHITE, stroke_width=3.5).move_to(ic)
        inset_bg.layout_ok = True
        # Uniform calm extracellular fluid inside the inset (no full charged ring)
        fluid_bg = Circle(radius=ir - 0.08, fill_color="#233040", fill_opacity=0.45, stroke_width=0).move_to(ic)
        fluid_bg.layout_ok = True
        # Zoomed TEAL cell shifted slightly left so the gap facing pad 1 is wide and clear
        cell_c_in = ic + np.array([-0.34, 0.0, 0.0])
        cell_r_in = 0.80
        zoom_cell = Circle(radius=cell_r_in, fill_color=TEAL, fill_opacity=0.88, stroke_color=TEAL, stroke_width=4.0).move_to(cell_c_in)
        zoom_cell.layout_ok = True
        # One small active membrane segment facing electrode pad 1
        active_seg = Arc(
            radius=cell_r_in, start_angle=-0.56, angle=1.12,
            arc_center=cell_c_in, color=WHITE, stroke_width=7.5,
        )
        active_seg.layout_ok = True
        active_seg.set_z_index(6)
        # Small edge of electrode pad 1 facing the active segment on the right side of the inset
        pad_edge = Arc(
            radius=0.68, start_angle=PI - 0.62, angle=1.24,
            arc_center=ic + np.array([1.74, 0.0, 0.0]),
            color=ORANGE, stroke_width=10.0,
        )
        pad_edge.layout_ok = True
        pad_edge.set_z_index(6)
        pad_in_lab = T("pad 1", size=22, color=ORANGE, weight=BOLD).next_to(inset_bg, RIGHT, buff=0.16)

        # Connector lines from cell A to inset
        c_top = Line(CELL_A_POS + np.array([0.18, 0.18, 0]), ic + np.array([-ir * 0.72, ir * 0.68, 0]),
                     color=WHITE, stroke_width=2.0, stroke_opacity=0.45)
        c_bot = Line(CELL_A_POS + np.array([0.18, -0.18, 0]), ic + np.array([-ir * 0.72, -ir * 0.68, 0]),
                     color=WHITE, stroke_width=2.0, stroke_opacity=0.45)
        c_top.layout_ok = True
        c_bot.layout_ok = True
        inset_title = T("zoom: active membrane", size=24, color=WHITE).next_to(inset_bg, UP, buff=0.18)

        # Inward '+' marks entering ONLY through the active membrane segment facing pad 1
        plus_ys = [-0.36, 0.0, 0.36]
        plus_x_start = cell_c_in[0] + cell_r_in + 0.34
        plus_x_end = cell_c_in[0] + cell_r_in - 0.38
        plus_marks = VGroup(*[
            T("+", size=28, color=WHITE, weight=BOLD).move_to([plus_x_start, ic[1] + dy, 0])
            for dy in plus_ys
        ])
        plus_marks.set_z_index(8)

        self.play(
            Create(c_top), Create(c_bot),
            FadeIn(inset_bg), FadeIn(fluid_bg), FadeIn(zoom_cell),
            FadeIn(active_seg), FadeIn(pad_edge), FadeIn(pad_in_lab),
            FadeIn(inset_title), FadeIn(plus_marks),
            run_time=0.65,
        )

        flow = ValueTracker(0.0)
        def move_plus(mob, dt):
            u = flow.get_value()
            x = plus_x_start + (plus_x_end - plus_x_start) * u
            for i, dy in enumerate(plus_ys):
                mob[i].move_to([x, ic[1] + dy, 0])

        plus_marks.add_updater(move_plus)
        self.play(flow.animate.set_value(1.0), run_time=1.35, rate_func=smooth)
        plus_marks.remove_updater(move_plus)

        self.at("local voltage outside can briefly drop")
        # Localized negative-deflection spot only in the fluid gap near pad 1 (not a ring around the cell)
        spot_pos = np.array([cell_c_in[0] + cell_r_in + 0.30, ic[1], 0.0])
        local_spot = Circle(
            radius=0.25, fill_color="#0D1219", fill_opacity=0.96,
            stroke_color=WHITE, stroke_width=2.6,
        ).move_to(spot_pos)
        local_spot.layout_ok = True
        local_spot.set_z_index(9)
        local_minus = T("−", size=30, color=WHITE, weight=BOLD).move_to(spot_pos)
        local_minus.layout_ok = True
        local_minus.set_z_index(10)

        # Compact label + reference dip marker below/right of the inset
        ref_group = VGroup()
        dv_lab = T("local ΔV− vs. ref", size=24, color=WHITE, weight=BOLD)
        dip_x0, dip_x1 = -1.05, 1.05
        dip_base = DashedLine([dip_x0, -0.34, 0], [dip_x1, -0.34, 0], color=WHITE, stroke_width=1.8, stroke_opacity=0.55)
        dip_xs = np.linspace(dip_x0, dip_x1, 60)
        dip_ys = -0.34 - 0.30 * np.exp(-((dip_xs / 0.24) ** 2))
        dip_curve = VMobject(color=WHITE, stroke_width=3.2)
        dip_curve.set_points_smoothly(np.column_stack([dip_xs, dip_ys, np.zeros_like(dip_xs)]))
        ref_tag = T("ref", size=22, color=WHITE).next_to(dip_base, RIGHT, buff=0.10)
        dv_lab.move_to([0.0, 0.0, 0.0])
        dip_row = VGroup(dip_base, dip_curve, ref_tag).next_to(dv_lab, DOWN, buff=0.14)
        ref_group.add(dv_lab, dip_row).move_to([ic[0] + 0.05, ic[1] - ir - 0.72, 0])
        for m in (dip_base, dip_curve):
            m.layout_ok = True
        ref_lead = Line(
            spot_pos + np.array([0.0, -0.25, 0.0]),
            dv_lab.get_top() + np.array([0.0, 0.08, 0.0]),
            color=WHITE, stroke_width=2.0, stroke_opacity=0.65,
        )
        ref_lead.layout_ok = True
        ref_lead.set_z_index(8)

        # Matching tiny local spot on the main patch, only in the gap next to pad 1
        patch_spot_pos = np.array([(CELL_A_POS[0] + 0.22 + (PAD_X - PAD_R)) / 2.0, CELL_A_POS[1] + 0.06, 0.0])
        patch_local_spot = Circle(
            radius=0.13, fill_color="#0D1219", fill_opacity=0.95,
            stroke_color=WHITE, stroke_width=2.0,
        ).move_to(patch_spot_pos)
        patch_local_spot.layout_ok = True
        patch_local_spot.set_z_index(6)

        self.play(
            FadeOut(plus_marks),
            FadeIn(local_spot),
            FadeIn(local_minus),
            Create(ref_lead),
            FadeIn(ref_group),
            FadeIn(patch_local_spot),
            run_time=0.45,
        )
        self.wait(0.85)
        self.play(
            FadeOut(local_spot),
            FadeOut(local_minus),
            FadeOut(ref_lead),
            FadeOut(ref_group),
            FadeOut(patch_local_spot),
            run_time=0.5,
        )
        self.finish()


class S04HsTrace(SpokenScene):
    def construct(self):
        patch = plate_img("plate_patch.png")
        cell_a, cell_b, cell_c = make_three_cells(c_revealed=False)
        badge = level_badge(1, over_glass=True)
        stag = make_left_schematic_tag()
        leads, ch_labels = make_channel_elements()
        t_axis = make_time_axis(PAD_YS[3] - 0.36)

        ts, waves = compute_traces()
        self.add(patch, cell_a, cell_b, cell_c, badge, stag, leads, ch_labels, t_axis)

        pen_t = ValueTracker(0.0)
        pen_line = always_redraw(lambda: Line(
            [t_to_x(pen_t.get_value()), PAD_YS[0] + 0.45, 0],
            [t_to_x(pen_t.get_value()), PAD_YS[3] - 0.48, 0],
            color=WHITE, stroke_width=2.6, stroke_opacity=0.80,
        ))
        pen_line.layout_ok = True

        live_traces = VGroup(*[
            always_redraw(lambda i=i: build_trace_curve(ts, waves[i], PAD_YS[i], t_end=pen_t.get_value(), color=WHITE, width=3.8))
            for i in range(4)
        ])
        live_traces.set_z_index(8)
        self.add(live_traces, pen_line)

        # Flash source cells whenever pen crosses spike times
        def cell_flash(mob, dt):
            now = pen_t.get_value()
            ga = max([np.exp(-(((now - s) / 0.08) ** 2)) for s in SPIKES_A_TRUE])
            gb = max([np.exp(-(((now - s) / 0.08) ** 2)) for s in SPIKES_B])
            gc = np.exp(-(((now - SPIKES_C_TRUE[0]) / 0.08) ** 2))
            cell_a.halo.set_opacity(0.18 + 0.65 * ga)
            cell_a.soma.set_fill(TEAL if ga < 0.4 else WHITE, opacity=0.92)
            cell_b.halo.set_opacity(0.18 + 0.65 * gb)
            cell_b.soma.set_fill(MAGENTA if gb < 0.4 else WHITE, opacity=0.92)
            cell_c.soma.set_fill(WHITE, opacity=0.30 + 0.55 * gc)

        cell_a.add_updater(cell_flash)

        # First sweep reaches cell A's first spike at t=1.0 on "a sharp voltage dip"
        self.at("a sharp voltage dip")
        self.play(pen_t.animate.set_value(1.06), run_time=0.95, rate_func=linear)

        # Circle first spike on channel 1 and label 'spike'
        sp_pos = np.array([t_to_x(1.0), PAD_YS[0] - 0.16, 0])
        sp_circ = Circle(radius=0.34, stroke_color=WHITE, stroke_width=3.2, fill_opacity=0).move_to(sp_pos)
        sp_circ.layout_ok = True
        sp_lab = T("spike", size=24, color=WHITE, weight=BOLD).next_to(sp_circ, UP, buff=0.08)
        self.play(Create(sp_circ), FadeIn(sp_lab), run_time=0.45)

        self.at("each trace is one")
        self.play(FadeOut(sp_circ), FadeOut(sp_lab), run_time=0.35)
        self.play(pen_t.animate.set_value(2.45), run_time=1.85, rate_func=linear)

        self.at("fuzz is noise")
        n_br = make_bracket_above(t_to_x(1.38), t_to_x(2.25), PAD_YS[0] + 0.18, color=WHITE, label="noise")
        n_br.set_z_index(12)
        self.play(Create(n_br.bracket), FadeIn(n_br.label),
                  pen_t.animate.set_value(4.55), run_time=2.8, rate_func=linear)

        self.at("electrode 4")
        self.play(FadeOut(n_br), pen_t.animate.set_value(T_MAX), run_time=1.8, rate_func=linear)
        cell_a.remove_updater(cell_flash)
        cell_a.soma.set_fill(TEAL, opacity=0.92)
        cell_b.soma.set_fill(MAGENTA, opacity=0.92)
        cell_c.soma.set_fill(WHITE, opacity=0.30)

        # Highlight channel 4 and pad 4 briefly
        pad4_ring = Circle(radius=PAD_R + 0.06, stroke_color=ORANGE, stroke_width=5.5, fill_opacity=0).move_to([PAD_X, PAD_YS[3], 0])
        pad4_ring.layout_ok = True
        ch4_band = Rectangle(width=TX1 - TX0 + 0.12, height=0.50, fill_color=ORANGE, fill_opacity=0.14,
                             stroke_color=ORANGE, stroke_width=2.2).move_to([(TX0 + TX1) / 2, PAD_YS[3], 0])
        ch4_band.layout_ok = True
        ch4_band.set_z_index(2)
        self.play(Create(pad4_ring), FadeIn(ch4_band), run_time=0.45)
        self.wait(0.85)
        self.play(FadeOut(pad4_ring), FadeOut(ch4_band), run_time=0.4)
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        uses = plate_img("plate_uses.png", opacity=1.0)
        badge = level_badge(1, over_glass=True)

        # Dark slate veils dim all three objects to ~25% until each clause lights its object
        veil_l = Rectangle(width=4.25, height=4.90, fill_color="#1D2530", fill_opacity=0.75, stroke_width=0).move_to([-4.85, 0.90, 0])
        veil_m = Rectangle(width=4.55, height=5.55, fill_color="#1D2530", fill_opacity=0.75, stroke_width=0).move_to([-0.25, 1.25, 0])
        veil_r = Rectangle(width=5.10, height=4.35, fill_color="#1D2530", fill_opacity=0.75, stroke_width=0).move_to([4.60, 1.10, 0])
        for v in (veil_l, veil_m, veil_r):
            v.layout_ok = True
            v.set_z_index(2)
        self.add(uses, veil_l, veil_m, veil_r, badge)

        self.at("neuroscientists")
        # Ink-colored wavy lines curving along the perspective of the top curling chart-paper strip
        waves_g = VGroup()
        us = np.linspace(0.0, 1.0, 64)
        for j in range(3):
            off = -0.32 + j * 0.28
            pts = []
            for u in us:
                # Follow the strip's lower-left to upper-right upward curl
                bx = -5.78 + 2.08 * u
                by = -0.10 + 1.15 * u + 0.95 * (u ** 2) + off * (1.0 - 0.18 * u)
                wiggle = 0.085 * np.sin(u * 4.5 * TAU + j * 1.1)
                pts.append(np.array([bx, by + wiggle, 0.0]))
            wm = VMobject(stroke_color="#243040", stroke_width=3.2)
            wm.set_points_as_corners(pts)
            wm.set_z_index(5)
            wm.layout_ok = True
            waves_g.add(wm)
        lab1 = T("neuroscientist", size=30, color=WHITE, weight=BOLD).move_to([-4.65, -2.15, 0])
        self.play(veil_l.animate.set_fill(opacity=0.0), Create(waves_g, lag_ratio=0.15), FadeIn(lab1, shift=UP * 0.1), run_time=1.0)

        self.at("pharmacologists")
        # Falling white drop straight down from the measured dropper tip (0.157, 0.438) to grid center (0.153, 0.027)
        drop_x = 0.155
        drop = Dot([drop_x, 0.42, 0], radius=0.075, color=WHITE)
        drop.set_z_index(6)
        drop.layout_ok = True
        ripple = Circle(radius=0.10, stroke_color=WHITE, stroke_width=2.8, fill_opacity=0).move_to([drop_x, 0.03, 0])
        ripple.set_z_index(6)
        ripple.layout_ok = True
        lab2 = T("pharmacologist", size=30, color=WHITE, weight=BOLD).move_to([-0.15, -2.15, 0])
        self.play(veil_m.animate.set_fill(opacity=0.0), FadeIn(lab2, shift=UP * 0.1), drop.animate.move_to([drop_x, 0.03, 0]), run_time=0.65, rate_func=rush_into)
        self.play(FadeOut(drop), FadeIn(ripple), ripple.animate.scale(3.4).set_opacity(0.0), run_time=0.6)
        self.remove(ripple)

        self.at("tissue engineers")
        # Measured gold-grid well centers on the right multi-well plate; white shimmer (not recovery yellow)
        well_centers = [
            (2.96, 2.10), (3.98, 2.14), (4.94, 2.14), (5.95, 2.09),
            (2.86, 1.24), (3.93, 1.24), (5.00, 1.24), (6.03, 1.22),
            (2.93, 0.25), (4.02, 0.25), (5.06, 0.25), (6.11, 0.27),
        ]
        shimmer_dots = VGroup(*[
            Circle(radius=0.28, stroke_color=WHITE, stroke_width=2.2, fill_color=WHITE, fill_opacity=0.18).move_to([wx, wy, 0])
            for wx, wy in well_centers
        ])
        for s in shimmer_dots:
            s.layout_ok = True
        shimmer_dots.set_z_index(6)
        lab3 = T("tissue engineer", size=30, color=WHITE, weight=BOLD).move_to([4.35, -2.15, 0])
        self.play(veil_r.animate.set_fill(opacity=0.0), FadeIn(lab3, shift=UP * 0.1), FadeIn(shimmer_dots, lag_ratio=0.05), run_time=0.75)
        self.play(FadeOut(shimmer_dots, lag_ratio=0.04), run_time=0.55)
        self.finish()


class S06ColClues(SpokenScene):
    def construct(self):
        patch = plate_img("plate_patch.png")
        cell_a, cell_b, cell_c = make_three_cells(c_revealed=False)
        badge = level_badge(1, over_glass=True)
        stag = make_left_schematic_tag()
        leads, ch_labels = make_channel_elements()
        t_axis = make_time_axis(PAD_YS[3] - 0.36)
        ts, waves = compute_traces()
        traces = VGroup(*[build_trace_curve(ts, waves[i], PAD_YS[i], color=WHITE, width=3.6) for i in range(4)])
        traces.set_z_index(8)

        self.add(patch, cell_a, cell_b, cell_c, badge, stag, leads, ch_labels, t_axis, traces)

        self.at("electrode 2 hears")
        hop_badge(self, badge, 2, run_time=0.6)
        ch2_band = Rectangle(width=TX1 - TX0 + 0.12, height=0.54, fill_color=ORANGE, fill_opacity=0.14,
                             stroke_color=ORANGE, stroke_width=2.0).move_to([(TX0 + TX1) / 2, PAD_YS[1], 0])
        ch2_band.layout_ok = True
        ch2_band.set_z_index(2)
        d_a = DashedLine(CELL_A_POS + np.array([0.20, -0.10, 0]), np.array([PAD_X - PAD_R + 0.05, PAD_YS[1] + 0.18, 0]),
                         color=TEAL, stroke_width=3.6, dash_length=0.10)
        d_b = DashedLine(CELL_B_POS + np.array([0.22, 0.06, 0]), np.array([PAD_X - PAD_R + 0.05, PAD_YS[1] - 0.12, 0]),
                         color=MAGENTA, stroke_width=3.6, dash_length=0.10)
        d_a.set_z_index(11)
        d_b.set_z_index(11)
        d_a.layout_ok = True
        d_b.layout_ok = True
        self.play(FadeIn(ch2_band), Create(d_a), Create(d_b), run_time=0.6)

        self.at("cell a and cell b")
        pill_a, pill_b = make_cell_pills()
        self.play(FadeIn(pill_a), FadeIn(pill_b), run_time=0.5)

        self.at("which spike is whose")
        q_chip = dark_pill(T("?", size=34, color=WHITE, weight=BOLD), pad_x=0.18, pad_y=0.06, stroke_color=WHITE, stroke_width=2.5)
        q_chip.move_to([t_to_x(2.2), PAD_YS[1] + 0.68, 0])
        q_chip.set_z_index(12)
        self.play(FadeIn(q_chip, scale=0.85), run_time=0.45)

        self.at("cell a's spike is narrow")
        band_a = Rectangle(width=0.42, height=PAD_YS[0] - PAD_YS[3] + 0.82,
                           fill_color=TEAL, fill_opacity=0.22, stroke_color=TEAL, stroke_width=2.4).move_to(
            [t_to_x(1.0), (PAD_YS[0] + PAD_YS[3]) / 2, 0]
        )
        band_a.layout_ok = True
        band_a.set_z_index(3)
        ex_a = VGroup(*[
            build_trace_curve(ts, waves[i], PAD_YS[i], t_start=0.93, t_end=1.15, color=TEAL, width=5.2)
            for i in (0, 1)
        ])
        ex_a.set_z_index(10)
        self.play(
            FadeOut(ch2_band),
            FadeIn(band_a),
            FadeIn(ex_a),
            cell_a.soma.animate(rate_func=there_and_back).scale(1.22),
            run_time=0.6,
        )
        self.wait(2.4)
        self.play(FadeOut(band_a), run_time=0.4)

        self.at("cell b's is wider")
        band_b = Rectangle(width=0.52, height=PAD_YS[0] - PAD_YS[3] + 0.82,
                           fill_color=MAGENTA, fill_opacity=0.22, stroke_color=MAGENTA, stroke_width=2.4).move_to(
            [t_to_x(1.8), (PAD_YS[0] + PAD_YS[3]) / 2, 0]
        )
        band_b.layout_ok = True
        band_b.set_z_index(3)
        ex_b = VGroup(*[
            build_trace_curve(ts, waves[i], PAD_YS[i], t_start=1.71, t_end=2.03, color=MAGENTA, width=5.2)
            for i in (1, 2)
        ])
        ex_b.set_z_index(10)
        self.play(
            FadeOut(q_chip),
            FadeOut(d_a),
            FadeOut(d_b),
            FadeIn(band_b),
            FadeIn(ex_b),
            cell_b.soma.animate(rate_func=there_and_back).scale(1.22),
            run_time=0.6,
        )
        self.wait(2.2)
        self.play(FadeOut(band_b), run_time=0.4)
        self.finish()


class S07ColSort(SpokenScene):
    def construct(self):
        patch = plate_img("plate_patch.png")
        cell_a, cell_b, cell_c = make_three_cells(c_revealed=False)
        pill_a, pill_b = make_cell_pills()
        badge = level_badge(2, over_glass=True)
        stag = make_left_schematic_tag()
        leads, ch_labels = make_channel_elements()
        t_axis = make_time_axis(PAD_YS[3] - 0.36)
        ts, waves = compute_traces()
        traces = VGroup(*[build_trace_curve(ts, waves[i], PAD_YS[i], color=WHITE, width=3.6) for i in range(4)])
        traces.set_z_index(8)

        # Keep the two already-colored example spikes from s06
        ex_a0 = VGroup(*[build_trace_curve(ts, waves[i], PAD_YS[i], t_start=0.93, t_end=1.15, color=TEAL, width=5.0) for i in (0, 1)])
        ex_b0 = VGroup(*[build_trace_curve(ts, waves[i], PAD_YS[i], t_start=1.71, t_end=2.03, color=MAGENTA, width=5.0) for i in (1, 2)])
        ex_a0.set_z_index(9)
        ex_b0.set_z_index(9)

        self.add(patch, cell_a, cell_b, cell_c, pill_a, pill_b, badge, stag, leads, ch_labels, t_axis, traces, ex_a0, ex_b0)

        self.at("groups the spikes by shape")
        sort_lab = T("spike sorting", size=28, color=WHITE, weight=BOLD).move_to([TX1 - 0.05, 3.25, 0], aligned_edge=RIGHT)
        self.play(FadeIn(sort_lab), run_time=0.45)

        # Recolor remaining spikes left-to-right (including C at 2.92 as TEAL without singling it out)
        events = sorted([(t, "A") for t in SPIKES_A if t != 1.0] + [(t, "B") for t in SPIKES_B if t != 1.8])
        colored = VGroup(ex_a0, ex_b0)
        for st, who in events:
            col = TEAL if who == "A" else MAGENTA
            chs = (0, 1) if who == "A" else (1, 2)
            s0, s1 = (st - 0.07, st + 0.15) if who == "A" else (st - 0.09, st + 0.23)
            seg = VGroup(*[build_trace_curve(ts, waves[i], PAD_YS[i], t_start=s0, t_end=s1, color=col, width=5.0) for i in chs])
            seg.set_z_index(9)
            self.play(FadeIn(seg), run_time=0.28)
            colored.add(seg)

        self.at("called a unit")
        # Compress traces into top 45% of right area (y: 0.72 .. 2.68), fade out diagonal leads
        comp_ys = [2.68, 2.02, 1.36, 0.70]
        comp_traces = VGroup(*[build_trace_curve(ts, waves[i], comp_ys[i], y_scale=0.38, color=WHITE, width=3.0) for i in range(4)])
        comp_labels = VGroup(*[T(str(i + 1), size=22, color=WHITE, weight=BOLD).move_to([TX0 - 0.28, comp_ys[i], 0]) for i in range(4)])
        comp_colored = VGroup()
        for st, who in [(t, "A") for t in SPIKES_A] + [(t, "B") for t in SPIKES_B]:
            col = TEAL if who == "A" else MAGENTA
            chs = (0, 1) if who == "A" else (1, 2)
            s0, s1 = (st - 0.07, st + 0.15) if who == "A" else (st - 0.09, st + 0.23)
            seg = VGroup(*[build_trace_curve(ts, waves[i], comp_ys[i], y_scale=0.38, t_start=s0, t_end=s1, color=col, width=4.2) for i in chs])
            comp_colored.add(seg)
        comp_traces.set_z_index(8)
        comp_colored.set_z_index(9)

        base_a, base_b, ticks_a, ticks_b, axis_c = build_raster_rows(
            SPIKES_A, SPIKES_B, ROW_A_Y_COMPACT, ROW_B_Y_COMPACT, AXIS_Y_COMPACT, tick_h=0.40, tick_w=6.8
        )
        lab_ua = make_row_label("unit A", TEAL, ROW_A_Y_COMPACT)
        lab_ub = make_row_label("unit B", MAGENTA, ROW_B_Y_COMPACT)

        self.play(
            FadeOut(leads),
            FadeOut(t_axis),
            ReplacementTransform(traces, comp_traces),
            ReplacementTransform(colored, comp_colored),
            ReplacementTransform(ch_labels, comp_labels),
            FadeIn(base_a), FadeIn(base_b),
            FadeIn(lab_ua), FadeIn(lab_ub),
            run_time=0.85,
        )

        # Drop colored ticks straight down from their spike times into unit A and unit B rows
        self.play(
            LaggedStart(*[FadeIn(tk, shift=DOWN * 0.5) for tk in ticks_a], lag_ratio=0.14),
            LaggedStart(*[FadeIn(tk, shift=DOWN * 0.5) for tk in ticks_b], lag_ratio=0.14),
            run_time=1.35,
        )
        self.play(
            cell_a.soma.animate.scale(1.18),
            cell_b.soma.animate.scale(1.18),
            rate_func=there_and_back,
            run_time=0.4,
        )

        self.at("one shared clock")
        self.play(Create(axis_c.line), FadeIn(axis_c[1]), FadeIn(axis_c.label), run_time=0.6)
        g_a = DashedLine([t_to_x(1.0), ROW_A_Y_COMPACT, 0], [t_to_x(1.0), AXIS_Y_COMPACT, 0],
                         color=TEAL, stroke_width=2.6, dash_length=0.10)
        g_b = DashedLine([t_to_x(1.8), ROW_B_Y_COMPACT, 0], [t_to_x(1.8), AXIS_Y_COMPACT, 0],
                         color=MAGENTA, stroke_width=2.6, dash_length=0.10)
        g_a.layout_ok = True
        g_b.layout_ok = True
        self.play(Create(g_a), run_time=0.4)
        self.play(FadeOut(g_a), Create(g_b), run_time=0.45)
        self.play(FadeOut(g_b), run_time=0.35)
        self.finish()


class S08ColPredict(SpokenScene):
    def construct(self):
        patch = plate_img("plate_patch.png")
        cell_a, cell_b, cell_c = make_three_cells(c_revealed=False)
        pill_a, pill_b = make_cell_pills()
        badge = level_badge(2, over_glass=True)
        stag = scope_tag("schematic", size=22, color=GREY)

        base_a, base_b, ticks_a, ticks_b, axis = build_raster_rows(
            SPIKES_A, SPIKES_B, ROW_A_Y_FULL, ROW_B_Y_FULL, AXIS_Y_FULL
        )
        lab_ua = make_row_label("unit A", TEAL, ROW_A_Y_FULL)
        lab_ub = make_row_label("unit B", MAGENTA, ROW_B_Y_FULL)
        cnt_a = make_count_chip("4", TEAL, ROW_A_Y_FULL)
        cnt_b = make_count_chip("4", MAGENTA, ROW_B_Y_FULL)

        self.add(patch, cell_a, cell_b, cell_c, pill_a, pill_b, badge, stag,
                 base_a, base_b, ticks_a, ticks_b, axis, lab_ua, lab_ub)

        self.at("four spikes")
        self.play(
            LaggedStart(*[tk.animate.scale(1.35) for tk in ticks_a], lag_ratio=0.18, rate_func=there_and_back),
            FadeIn(cnt_a, scale=0.85),
            run_time=1.0,
        )

        self.at("so did unit b")
        self.play(
            LaggedStart(*[tk.animate.scale(1.35) for tk in ticks_b], lag_ratio=0.18, rate_func=there_and_back),
            FadeIn(cnt_b, scale=0.85),
            run_time=1.0,
        )

        self.at("did those two units fire together")
        q_txt = T("Did those two units fire together?", size=32, color=GOLD, weight=BOLD)
        q_card = dark_pill(q_txt, pad_x=0.28, pad_y=0.16, stroke_color=GOLD, stroke_width=2.5)
        q_card.move_to([(TX0 + TX1) / 2, 2.55, 0])
        self.play(FadeIn(q_card, shift=DOWN * 0.1), run_time=0.55)
        self.finish()


class S09Pause(PredictPause):
    QUESTION = "Did those two units fire together?"
    SECONDS = 4.5
    CARD = {"y": 2.55, "size": 32, "color": GOLD, "max_w": 7.0}
    RING_AT = (6.0, -3.0, 0)

    def backdrop(self):
        patch = plate_img("plate_patch.png")
        cell_a, cell_b, cell_c = make_three_cells(c_revealed=False)
        pill_a, pill_b = make_cell_pills()
        badge = level_badge(2, over_glass=True)
        stag = make_left_schematic_tag()
        base_a, base_b, ticks_a, ticks_b, axis = build_raster_rows(
            SPIKES_A, SPIKES_B, ROW_A_Y_FULL, ROW_B_Y_FULL, AXIS_Y_FULL
        )
        lab_ua = make_row_label("unit A", TEAL, ROW_A_Y_FULL)
        lab_ub = make_row_label("unit B", MAGENTA, ROW_B_Y_FULL)
        cnt_a = make_count_chip("4", TEAL, ROW_A_Y_FULL)
        cnt_b = make_count_chip("4", MAGENTA, ROW_B_Y_FULL)
        return Group(patch, cell_a, cell_b, cell_c, pill_a, pill_b, badge, stag,
                     base_a, base_b, ticks_a, ticks_b, axis, lab_ua, lab_ub, cnt_a, cnt_b)

    def construct(self):
        self.add(self.backdrop())
        q_txt = T(self.QUESTION, size=32, color=GOLD, weight=BOLD)
        q_card = dark_pill(q_txt, pad_x=0.28, pad_y=0.16, stroke_color=GOLD, stroke_width=2.5)
        q_card.move_to([(TX0 + TX1) / 2, 2.55, 0])
        self.add(q_card)
        ring, run = countdown(self.SECONDS, center=self.RING_AT)
        self.add(ring)
        self.play(run)
        self.finish()


class S10ColAnswer(SpokenScene):
    def construct(self):
        patch = plate_img("plate_patch.png")
        cell_a, cell_b, cell_c = make_three_cells(c_revealed=False)
        pill_a, pill_b = make_cell_pills()
        badge = level_badge(2, over_glass=True)
        stag = scope_tag("schematic", size=22, color=GREY)
        base_a, base_b, ticks_a, ticks_b, axis = build_raster_rows(
            SPIKES_A, SPIKES_B, ROW_A_Y_FULL, ROW_B_Y_FULL, AXIS_Y_FULL
        )
        lab_ua = make_row_label("unit A", TEAL, ROW_A_Y_FULL)
        lab_ub = make_row_label("unit B", MAGENTA, ROW_B_Y_FULL)
        cnt_a = make_count_chip("4", TEAL, ROW_A_Y_FULL)
        cnt_b = make_count_chip("4", MAGENTA, ROW_B_Y_FULL)
        q_txt = T("Did those two units fire together?", size=32, color=GOLD, weight=BOLD)
        q_card = dark_pill(q_txt, pad_x=0.28, pad_y=0.16, stroke_color=GOLD, stroke_width=2.5)
        q_card.move_to([(TX0 + TX1) / 2, 2.55, 0])

        self.add(patch, cell_a, cell_b, cell_c, pill_a, pill_b, badge, stag,
                 base_a, base_b, ticks_a, ticks_b, axis, lab_ua, lab_ub, cnt_a, cnt_b, q_card)

        self.play(FadeOut(q_card), run_time=0.4)

        self.at("the counts match")
        eq_sign = T("=", size=42, color=WHITE, weight=BOLD).move_to([TX1 + 0.56, (ROW_A_Y_FULL + ROW_B_Y_FULL) / 2, 0])
        self.play(FadeIn(eq_sign, scale=0.8), run_time=0.45)

        self.at("slide a line along the clock")
        cur_t = ValueTracker(0.0)
        cursor = always_redraw(lambda: VGroup(
            Line(
                [t_to_x(cur_t.get_value()), ROW_A_Y_FULL + 0.62, 0],
                [t_to_x(cur_t.get_value()), AXIS_Y_FULL, 0],
                color=WHITE, stroke_width=4.4,
            ),
            Triangle(fill_color=WHITE, fill_opacity=1.0, stroke_width=0).scale(0.11).rotate(PI).move_to(
                [t_to_x(cur_t.get_value()), ROW_A_Y_FULL + 0.68, 0]
            ),
        ))
        cursor.layout_ok = True
        cursor.set_z_index(15)
        self.add(cursor)

        def react(mob, dt):
            now = cur_t.get_value()
            # Ticks & cells: at 2.92 cell A stays DARK, dim white C flickers faintly!
            ga = max([np.exp(-(((now - s) / 0.11) ** 2)) for s in SPIKES_A_TRUE])
            gc = np.exp(-(((now - SPIKES_C_TRUE[0]) / 0.11) ** 2))
            gb = max([np.exp(-(((now - s) / 0.11) ** 2)) for s in SPIKES_B])
            cell_a.halo.set_opacity(0.18 + 0.68 * ga)
            cell_a.soma.set_fill(TEAL if ga < 0.4 else WHITE, opacity=0.92)
            cell_b.halo.set_opacity(0.18 + 0.68 * gb)
            cell_b.soma.set_fill(MAGENTA if gb < 0.4 else WHITE, opacity=0.92)
            cell_c.soma.set_fill(WHITE, opacity=0.30 + 0.62 * gc)
            for tk in ticks_a:
                hit = np.exp(-(((now - tk.spike_t) / 0.11) ** 2))
                tk.set_stroke(color=WHITE if hit > 0.50 else TEAL, width=7.5 + 5.0 * hit)
            for tk in ticks_b:
                hit = np.exp(-(((now - tk.spike_t) / 0.11) ** 2))
                tk.set_stroke(color=WHITE if hit > 0.50 else MAGENTA, width=7.5 + 5.0 * hit)

        cell_a.add_updater(react)
        self.play(cur_t.animate.set_value(T_MAX), run_time=4.4, rate_func=linear)
        cell_a.remove_updater(react)
        cell_a.soma.set_fill(TEAL, opacity=0.92)
        cell_b.soma.set_fill(MAGENTA, opacity=0.92)
        cell_c.soma.set_fill(WHITE, opacity=0.30)
        for tk in ticks_a:
            tk.set_stroke(color=TEAL, width=7.5)
        for tk in ticks_b:
            tk.set_stroke(color=MAGENTA, width=7.5)

        self.at("counts alone would hide that")
        self.play(cnt_a.animate.set_opacity(0.35), cnt_b.animate.set_opacity(0.35),
                  eq_sign.animate.set_opacity(0.35), run_time=0.8)
        self.finish()


class S11GradRecovery(SpokenScene):
    def construct(self):
        patch = plate_img("plate_patch.png")
        cell_a, cell_b, cell_c = make_three_cells(c_revealed=False)
        pill_a, pill_b = make_cell_pills()
        badge = level_badge(2, over_glass=True)
        stag = scope_tag("schematic", size=22, color=GREY)
        base_a, base_b, ticks_a, ticks_b, axis = build_raster_rows(
            SPIKES_A, SPIKES_B, ROW_A_Y_FULL, ROW_B_Y_FULL, AXIS_Y_FULL
        )
        lab_ua = make_row_label("unit A", TEAL, ROW_A_Y_FULL)
        lab_ub = make_row_label("unit B", MAGENTA, ROW_B_Y_FULL)

        self.add(patch, cell_a, cell_b, cell_c, pill_a, pill_b, badge, stag,
                 base_a, base_b, ticks_a, ticks_b, axis, lab_ua, lab_ub)

        self.at("but is unit")
        hop_badge(self, badge, 3, run_time=0.6)
        self.play(
            base_b.animate.set_opacity(0.35),
            ticks_b.animate.set_opacity(0.35),
            lab_ub.animate.set_opacity(0.45),
            cell_a.soma.animate.scale(1.2),
            rate_func=there_and_back,
            run_time=0.55,
        )

        self.at("a brief recovery time")
        w_prog = ValueTracker(0.01)
        x_l = t_to_x(1.0)
        full_w = t_to_x(1.0 + REFRAC_W) - x_l

        def mk_win():
            w = max(0.02, w_prog.get_value() * full_w)
            r = Rectangle(width=w, height=0.56, stroke_color=YELLOW, stroke_width=2.2,
                          fill_color=YELLOW, fill_opacity=0.38).move_to([x_l + w / 2, ROW_A_Y_FULL, 0])
            r.layout_ok = True
            r.set_z_index(1)
            return r

        win = always_redraw(mk_win)
        rec_lab = T("recovery time", size=24, color=YELLOW, weight=BOLD).move_to([x_l + full_w / 2 + 0.35, ROW_A_Y_FULL - 0.52, 0])
        self.add(win)
        self.play(w_prog.animate.set_value(1.0), FadeIn(rec_lab), run_time=2.4, rate_func=smooth)

        self.at("almost never fire twice")
        self.play(win.animate.set_fill(YELLOW, opacity=0.72), rate_func=there_and_back, run_time=0.75)
        self.play(win.animate.set_fill(YELLOW, opacity=0.68), rate_func=there_and_back, run_time=0.75)
        self.finish()


class S12GradCheck(SpokenScene):
    def construct(self):
        patch = plate_img("plate_patch.png")
        cell_a, cell_b, cell_c = make_three_cells(c_revealed=False)
        pill_a, pill_b = make_cell_pills()
        badge = level_badge(3, over_glass=True)
        stag = scope_tag("schematic", size=22, color=GREY)
        base_a, base_b, ticks_a, ticks_b, axis = build_raster_rows(
            SPIKES_A, SPIKES_B, ROW_A_Y_FULL, ROW_B_Y_FULL, AXIS_Y_FULL
        )
        lab_ua = make_row_label("unit A", TEAL, ROW_A_Y_FULL)
        lab_ub = make_row_label("unit B", MAGENTA, ROW_B_Y_FULL)

        self.add(patch, cell_a, cell_b, cell_c, pill_a, pill_b, badge, stag,
                 base_a, base_b, ticks_a, ticks_b, axis, lab_ua, lab_ub)

        self.at("give every spike its window")
        wins_a = VGroup(*[make_refrac_window(t, ROW_A_Y_FULL) for t in SPIKES_A])
        wins_b = VGroup(*[make_refrac_window(t, ROW_B_Y_FULL) for t in SPIKES_B])
        self.play(
            LaggedStart(*[GrowFromEdge(w, LEFT) for w in wins_a], lag_ratio=0.18),
            LaggedStart(*[GrowFromEdge(w, LEFT) for w in wins_b], lag_ratio=0.18),
            run_time=1.8,
        )

        self.at("unit b passes")
        chk = make_check_mark([TX1 + 0.52, ROW_B_Y_FULL, 0], color=GREEN, scale=0.38)
        self.play(
            Create(chk),
            LaggedStart(*[tk.animate.scale(1.28) for tk in ticks_b], lag_ratio=0.16, rate_func=there_and_back),
            run_time=1.2,
        )

        self.at("unit a fails")
        br0 = make_bracket_above(t_to_x(2.6), t_to_x(2.92), ROW_A_Y_FULL + 0.30, color=RED, label="too close")
        self.play(Create(br0.bracket), FadeIn(br0.label), run_time=0.7)

        self.at("a second spike lands inside")
        self.play(br0.animate.scale(1.16), rate_func=there_and_back, run_time=0.65)

        self.at("over a longer stretch")
        # Fixed-pool smooth chart-recorder scroll left from [0, 6] to [5.5, 11.5]
        # Remove both parent VGroups and any submobjects promoted by LaggedStart.
        t_scroll = ValueTracker(0.0)
        self.remove(ticks_a, *ticks_a, ticks_b, *ticks_b, wins_a, *wins_a, wins_b, *wins_b, br0, *br0)

        a_items = []
        for t in EXT_A_ALL:
            tk = make_tick(TX0, ROW_A_Y_FULL, color=TEAL, width=7.5)
            tk.set_z_index(6)
            w = Rectangle(width=0.45, height=0.52, stroke_color=YELLOW, stroke_width=1.2,
                          stroke_opacity=0.55, fill_color=YELLOW, fill_opacity=0.30)
            w.layout_ok = True
            w.set_z_index(1)
            a_items.append((t, tk, w))

        b_items = []
        for t in EXT_B_ALL:
            tk = make_tick(TX0, ROW_B_Y_FULL, color=MAGENTA, width=7.5)
            tk.set_z_index(6)
            w = Rectangle(width=0.45, height=0.52, stroke_color=YELLOW, stroke_width=1.2,
                          stroke_opacity=0.55, fill_color=YELLOW, fill_opacity=0.30)
            w.layout_ok = True
            w.set_z_index(1)
            b_items.append((t, tk, w))

        br_items = []
        for p1, p2 in CLOSE_PAIRS_ALL:
            br = make_bracket_above(t_to_x(p1, 0, 6), t_to_x(p2, 0, 6), ROW_A_Y_FULL + 0.30, color=RED, label="too close")
            br.set_z_index(8)
            br_items.append((p1, p2, br))

        scroll_pool = VGroup(
            *[w for _, _, w in a_items],
            *[w for _, _, w in b_items],
            *[tk for _, tk, _ in a_items],
            *[tk for _, tk, _ in b_items],
            *[br for _, _, br in br_items],
        )

        def update_scroll(mob, dt=0):
            s = t_scroll.get_value()
            t0, t1 = T_MIN + s, T_MAX + s
            for t, tk, w in a_items:
                if t0 <= t <= t1:
                    tk.move_to([t_to_x(t, t0, t1), ROW_A_Y_FULL, 0])
                    tk.set_stroke(opacity=1.0)
                else:
                    tk.set_stroke(opacity=0.0)
                xl = max(TX0, t_to_x(t, t0, t1))
                xr = min(TX1, t_to_x(t + REFRAC_W, t0, t1))
                if xr > xl + 0.01:
                    w.stretch_to_fit_width(xr - xl)
                    w.move_to([(xl + xr) / 2, ROW_A_Y_FULL, 0])
                    w.set_fill(opacity=0.30).set_stroke(opacity=0.55)
                else:
                    w.set_fill(opacity=0.0).set_stroke(opacity=0.0)

            for t, tk, w in b_items:
                if t0 <= t <= t1:
                    tk.move_to([t_to_x(t, t0, t1), ROW_B_Y_FULL, 0])
                    tk.set_stroke(opacity=1.0)
                else:
                    tk.set_stroke(opacity=0.0)
                xl = max(TX0, t_to_x(t, t0, t1))
                xr = min(TX1, t_to_x(t + REFRAC_W, t0, t1))
                if xr > xl + 0.01:
                    w.stretch_to_fit_width(xr - xl)
                    w.move_to([(xl + xr) / 2, ROW_B_Y_FULL, 0])
                    w.set_fill(opacity=0.30).set_stroke(opacity=0.55)
                else:
                    w.set_fill(opacity=0.0).set_stroke(opacity=0.0)

            for p1, p2, br in br_items:
                if t0 + 0.35 <= p1 and p2 <= t1:
                    cx = (t_to_x(p1, t0, t1) + t_to_x(p2, t0, t1)) / 2
                    dx = cx - br.bracket.get_center()[0]
                    br.shift(RIGHT * dx)
                    br.bracket.set_stroke(opacity=1.0)
                    br.label.set_fill(opacity=1.0)
                else:
                    br.bracket.set_stroke(opacity=0.0)
                    br.label.set_fill(opacity=0.0)

        update_scroll(scroll_pool)
        scroll_pool.add_updater(update_scroll)
        self.add(scroll_pool)

        def flicker_c(mob, dt):
            s = t_scroll.get_value()
            right_t = T_MAX + s
            gc = max([np.exp(-(((right_t - ct) / 0.25) ** 2)) for ct in EXT_C_TRUE])
            mob.soma.set_fill(WHITE, opacity=0.30 + 0.55 * gc)

        cell_c.add_updater(flicker_c)
        self.play(t_scroll.animate.set_value(SCROLL_T0), run_time=3.1, rate_func=linear)
        scroll_pool.remove_updater(update_scroll)
        update_scroll(scroll_pool)
        cell_c.remove_updater(flicker_c)
        cell_c.soma.set_fill(WHITE, opacity=0.30)

        cross = make_cross_mark([TX1 + 0.52, ROW_A_Y_FULL, 0], color=RED, scale=0.34)
        self.play(FadeIn(cross, scale=0.85), run_time=0.35)
        self.finish()


class S13GradHidden(SpokenScene):
    def construct(self):
        patch = plate_img("plate_patch.png")
        cell_a, cell_b, cell_c = make_three_cells(c_revealed=False)
        pill_a, pill_b = make_cell_pills()
        badge = level_badge(3, over_glass=True)
        stag = scope_tag("schematic", size=22, color=GREY)

        t0, t1 = SCROLL_T0, SCROLL_T1
        base_a, base_b, ticks_a, ticks_b, axis = build_raster_rows(
            EXT_A_ALL, EXT_B_ALL, ROW_A_Y_FULL, ROW_B_Y_FULL, AXIS_Y_FULL, t0=t0, t1=t1
        )
        lab_ua = make_row_label("unit A", TEAL, ROW_A_Y_FULL)
        lab_ub = make_row_label("unit B", MAGENTA, ROW_B_Y_FULL)
        wins_a = VGroup(*[make_refrac_window(t, ROW_A_Y_FULL, t0=t0, t1=t1) for t in EXT_A_ALL if t0 - REFRAC_W <= t <= t1])
        wins_b = VGroup(*[make_refrac_window(t, ROW_B_Y_FULL, t0=t0, t1=t1) for t in EXT_B_ALL if t0 - REFRAC_W <= t <= t1])
        brackets = VGroup(*[
            make_bracket_above(t_to_x(p1, t0, t1), t_to_x(p2, t0, t1), ROW_A_Y_FULL + 0.30, color=RED, label="too close")
            for p1, p2 in CLOSE_PAIRS_ALL if t0 <= p1 and p2 <= t1
        ])
        chk = make_check_mark([TX1 + 0.52, ROW_B_Y_FULL, 0], color=GREEN, scale=0.38)
        cross = make_cross_mark([TX1 + 0.52, ROW_A_Y_FULL, 0], color=RED, scale=0.34)

        self.add(patch, cell_a, cell_b, cell_c, pill_a, pill_b, badge, stag,
                 base_a, base_b, wins_a, wins_b, ticks_a, ticks_b, axis, lab_ua, lab_ub, brackets, chk, cross)

        self.at("likely mixes two cells")
        pill_c = dark_pill(T("hidden cell", 22, SKY, weight=BOLD), pad_x=0.14, pad_y=0.08, stroke_color=SKY, stroke_width=1.5)
        pill_c.move_to([-5.58, 0.96, 0])
        c_lead = DashedLine(CELL_C_REVEAL_POS + np.array([-0.19, -0.04, 0]), np.array([-5.82, 1.18, 0]),
                            color=SKY, stroke_width=2.2, dash_length=0.08)
        c_lead.layout_ok = True

        # Second tick of every red-bracketed pair in view recolors SKY blue
        c_ticks = [tk for tk in ticks_a if tk.spike_t in EXT_C_TRUE]

        self.play(
            cell_c.animate.move_to(CELL_C_REVEAL_POS),
            cell_c.soma.animate.set_fill(SKY, opacity=0.95).set_stroke(SKY, opacity=1.0),
            cell_c.halo.animate.set_fill(SKY, opacity=0.22),
            cell_c.branches.animate.set_stroke(SKY, opacity=0.90),
            *[tk.animate.set_stroke(SKY) for tk in c_ticks],
            run_time=1.35,
        )
        self.play(FadeIn(pill_c), Create(c_lead), run_time=0.65)

        self.at("passing doesn't prove one cell")
        tag_pass = T("pass: not proof", size=22, color=GREEN, weight=BOLD).move_to([TX1 + 0.15, ROW_B_Y_FULL - 0.56, 0], aligned_edge=RIGHT)
        self.play(FadeIn(tag_pass), chk.animate.scale(1.18), rate_func=there_and_back, run_time=0.65)

        self.at("repeated failures point to a mix")
        tag_fail = T("fail: likely mixed", size=22, color=RED, weight=BOLD).move_to([TX1 + 0.15, ROW_A_Y_FULL - 0.56, 0], aligned_edge=RIGHT)
        self.play(
            FadeIn(tag_fail),
            brackets.animate.scale(1.10),
            rate_func=there_and_back,
            run_time=0.75,
        )
        self.finish()


class S14GradEnabled(SpokenScene):
    def construct(self):
        en = plate_img("plate_enabled.png", opacity=0.28)
        badge = level_badge(3, over_glass=True)
        self.add(en, badge)

        self.at("waves of activity in developing retinas")
        self.play(en.animate.set_opacity(1.0), run_time=0.45)

        # Band of small white glow dots sweeping across left retina sheet
        rc = np.array([-3.44, 1.19, 0.0])
        rng = np.random.default_rng(55)
        w_dots = VGroup()
        for _ in range(34):
            a = rng.uniform(0, TAU)
            r = np.sqrt(rng.uniform(0, 1)) * 1.65
            d = Dot([rc[0] + r * np.cos(a) * 1.15, rc[1] + r * np.sin(a) * 0.85, 0],
                    radius=0.075, color=WHITE).set_opacity(0.0)
            d.layout_ok = True
            w_dots.add(d)
        self.add(w_dots)
        lab_ret = T("retinal waves", size=30, color=WHITE, weight=BOLD).move_to([-3.44, -2.55, 0])
        self.play(FadeIn(lab_ret, shift=UP * 0.1), run_time=0.4)

        wave_x = ValueTracker(rc[0] - 2.2)
        def sweep_wave(mob, dt):
            wx = wave_x.get_value()
            for d in mob:
                dist = abs(d.get_x() - wx)
                op = np.exp(-((dist / 0.55) ** 2)) * 0.90
                d.set_opacity(op)

        w_dots.add_updater(sweep_wave)
        self.play(wave_x.animate.set_value(rc[0] + 2.2), run_time=1.8, rate_func=linear)
        w_dots.remove_updater(sweep_wave)
        self.play(FadeOut(w_dots), run_time=0.25)

        self.at("increasingly complex rhythms")
        # Smooth computed wave curve with increasing harmonic complexity left->right
        # Place 'schematic rhythm' cleanly on dark slate BELOW the right dish rim (y = -1.43)
        r_tag = T("schematic rhythm", size=22, color="#D8E0EA").move_to([3.61, -1.72, 0])
        r_prog = ValueTracker(0.01)
        x0, x1 = 1.05, 6.15
        y_mid = -2.32

        def mk_rhythm():
            u_end = r_prog.get_value()
            us = np.linspace(0, u_end, max(4, int(120 * u_end)))
            pts = []
            for u in us:
                x = x0 + u * (x1 - x0)
                y = y_mid + 0.18 * np.sin(2.4 * TAU * u) + 0.13 * u * np.sin(6.3 * TAU * u) + 0.06 * (u ** 2) * np.cos(11.0 * TAU * u)
                pts.append(np.array([x, y, 0.0]))
            m = VMobject(stroke_color=WHITE, stroke_width=4.0)
            m.set_points_as_corners(pts)
            m.layout_ok = True
            return m

        rhythm = always_redraw(mk_rhythm)
        lab_tis = T("tissue rhythms", size=30, color=WHITE, weight=BOLD).move_to([3.61, -3.02, 0])
        self.add(rhythm)
        self.play(FadeIn(r_tag), FadeIn(lab_tis, shift=UP * 0.1), r_prog.animate.set_value(1.0), run_time=2.2, rate_func=linear)
        self.finish()


class S15Close(SpokenScene):
    def construct(self):
        dish = plate_img("plate_dish.png")
        dots = make_dish_dots(seed=42, n=28)
        badge = level_badge(3, over_glass=False)
        self.add(dish, dots, badge)

        # Full HopLadder in the empty left third (here = Graduate = 3)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-6.05,
            y_bottom=-2.45,
            spacing=1.35,
            text_w=3.55,
            hex_h=0.62,
            level_size=22,
            title_size=24,
        )
        # Grow the corner badge into the full HopLadder
        self.play(ReplacementTransform(badge, lad), run_time=0.45)

        # One TEAL dot and one MAGENTA dot in the dish with two small tick rows below the dish
        p_a = DISH_GRID_CENTER + np.array([-1.05, 0.55, 0])
        p_b = DISH_GRID_CENTER + np.array([1.25, -0.45, 0])
        dot_a = Dot(p_a, radius=0.11, color=TEAL)
        dot_b = Dot(p_b, radius=0.11, color=MAGENTA)
        dot_a.layout_ok = True
        dot_b.layout_ok = True
        row_a_y, row_b_y = -2.90, -3.32
        rx0, rx1 = -0.35, 5.20
        rows_bg = RoundedRectangle(
            corner_radius=0.14,
            width=(rx1 - rx0) + 0.56,
            height=0.92,
            fill_color=SLATE_PILL,
            fill_opacity=0.94,
            stroke_color="#2E3847",
            stroke_width=1.8,
        ).move_to([(rx0 + rx1) / 2, (row_a_y + row_b_y) / 2, 0])
        rows_bg.layout_ok = True
        rows_bg.set_z_index(6)
        r_a = Line([rx0, row_a_y, 0], [rx1, row_a_y, 0], color=TEAL, stroke_width=2.4, stroke_opacity=0.80)
        r_b = Line([rx0, row_b_y, 0], [rx1, row_b_y, 0], color=MAGENTA, stroke_width=2.4, stroke_opacity=0.80)
        r_a.layout_ok = True
        r_b.layout_ok = True
        r_a.set_z_index(7)
        r_b.set_z_index(7)
        self.add(dot_a, dot_b, rows_bg, r_a, r_b)

        # Rung fills on the exact single-word cues from TASK.md (wrapped to stay >= 22 pt)
        self.at("a")
        f0 = lad.fill(0, "Electrodes hear the\nnearest cells")
        self.play(FadeIn(f0), run_time=0.45)

        self.at("electrode")
        f1 = lad.fill(1, "A spike is a\nvoltage deflection")
        tk_a1 = make_tick(t_to_x(1.0, 0, 6, rx0, rx1), row_a_y, color=TEAL, height=0.28, width=6.0)
        tk_a1.set_z_index(8)
        self.play(FadeIn(f1), FadeIn(tk_a1), dot_a.animate(rate_func=there_and_back).scale(1.6), run_time=0.45)

        self.at("many")
        f2 = lad.fill(2, "Sorted spikes on\none clock")
        tk_b1 = make_tick(t_to_x(2.0, 0, 6, rx0, rx1), row_b_y, color=MAGENTA, height=0.28, width=6.0)
        tk_a2 = make_tick(t_to_x(3.0, 0, 6, rx0, rx1), row_a_y, color=TEAL, height=0.28, width=6.0)
        tk_b1.set_z_index(8)
        tk_a2.set_z_index(8)
        self.play(FadeIn(f2), FadeIn(tk_b1), FadeIn(tk_a2), dot_b.animate(rate_func=there_and_back).scale(1.6), run_time=0.45)

        self.at("once")
        f3 = lad.fill(3, "Recovery time catches\nmixed units")
        tk_b2 = make_tick(t_to_x(4.1, 0, 6, rx0, rx1), row_b_y, color=MAGENTA, height=0.28, width=6.0)
        tk_a3 = make_tick(t_to_x(5.0, 0, 6, rx0, rx1), row_a_y, color=TEAL, height=0.28, width=6.0)
        tk_b2.set_z_index(8)
        tk_a3.set_z_index(8)
        self.play(FadeIn(f3), FadeIn(tk_b2), FadeIn(tk_a3), dot_a.animate(rate_func=there_and_back).scale(1.6), run_time=0.45)
        self.finish()


class S16End(EndCard):
    LINE = "A multielectrode array hears many cells at once,\nand sorting helps tell which fired when."
