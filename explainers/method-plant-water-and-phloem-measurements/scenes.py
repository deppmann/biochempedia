"""
COLOUR MAP (one colour per concept for the whole film; distinct hues):
  BLUE_XYLEM = "#4B9EFF"   dead hollow xylem pipes, water under tension (pull, negative water potential)
  AMBER      = "#F5A623"   living phloem tubes with sieve plates, sugar sap, positive turgor (push)
  TEAL_GAS   = "#2AD4B8"   chamber gas pressure, known balance weight, pressure dial
  SILVER     = "#CBD5E1"   trapped oil pocket inside the glass pressure probe
  CORAL      = "#FF6B5E"   air bubbles / embolisms inside xylem pipes
  GREEN_CTRL = "#7ED36B"   rehydrated control stem tag (never used on answer highlights)
  GOLD       = "#D4A843"   active rung & level name on the HopLadder badge only
  TEXT       = "#E8EAF0"   neutral labels, outlines, white "added" rings, answer outline
  GREY       = "#8B93A1"   axes, subtle structural walls, scope tag
  BG         = "#0f1117"   dark background

ONE WORLD CARRIED ACROSS SCENES:
  A schematic cutaway of one leafy plant stem from leaf (top) to growing root tip (bottom),
  with dead hollow BLUE xylem pipes on the left and living AMBER phloem tubes (chained cells
  with perforated sieve end plates) on the right. BLUE water always drifts root -> leaf;
  AMBER sap always drifts leaf -> root tip.

SCENE-BY-SCENE MOTION PLAN (what changes and what computes it):
  s00_g7_hook       BLUE water drifts up xylem, AMBER sap drifts down phloem, mist rises from leaf;
                    '?' veiled gauge beside stem pulses on "measure those hidden pressures".
  s01_title         Standard TitleCard (2.0 s).
  s02_g7_analogy    Stem slides left; balance scale beam levels via ValueTracker as TEAL weight drops
                    against veiled '?' load; then stem returns with AMBER highlighted while a
                    ValueTracker-driven bar rises from 1x past 10x air pressure.
  s03_hs_chamber    Hex hops to High school; gauge un-veils and pull marker dips below 0 as mist rises;
                    cut detaches leaf, BLUE meniscus retracts; Scholander chamber seals leaf with cut
                    end out; TEAL inward arrows press leaf as TEAL dial climbs and meniscus returns to
                    form a bead at the cut edge, locking together.
  s04_hs_phloem     Pan to phloem tubes; AMBER sugar dots enter at leaf end, BLUE water arrows cross
                    from xylem, gauge rises above 0 ("turgor"); gradient from leaf ("higher") to root
                    ("lower") drives downward AMBER sap drift.
  s04b_hs_probe     AMBER droplets ooze and drip from severed hollow feeding tube; then glass probe
                    enters a phloem cell and AMBER sap compresses the SILVER oil pocket while a bracket
                    and the gauge marker move together via one ValueTracker.
  s05_hs_uses       Three quick clause-synced object pairs pulse and swap cleanly: chamber->irrigation
                    valve, chamber->tree tag, glass probe->stem-to-fruit sap arrow.
  s06_col_readout   Hex hops to College; TEAL dial climbs 0->0.6 MPa while mirrored BLUE marker drops
                    0->-0.6 MPa (one ValueTracker); then stronger evaporation thickens mist and drops
                    marker to -1.2 MPa, requiring dial to climb to 1.2 MPa to form the bead.
  s07_col_predict   Two chamber panels (Leaf A 0.3 MPa, Leaf B 1.2 MPa) climb on shared 0..1.5 MPa
                    scale (computed angles 20% and 80%), beside blank BLUE scale with '0' and question.
  s08_pause         PredictPause holds exact s07 picture and question for 4.5 s with countdown ring.
  s09_col_answer    Neutral white outline marks Leaf B; minus signs attach and dial readings slide to
                    computed positions -0.3 and -1.2 MPa on the BLUE scale; 1.2 / 0.3 = 4 builds and
                    turns into "4x the tension".
  s10_grad_controls Hex hops to Graduate; blade cuts tense xylem underwater and CORAL embolisms snap
                    open; X-ray arc sweeps intact then cut stem cross-section (fixed seed), marking new
                    CORAL circles with white "added" outlines; GREEN control stem relaxes and shows
                    fewer added outlines; side-by-side tallies briefly show hypothetical equal counts.
  s11_grad_limits   Glass probe enters wider neighboring cell beside narrow AMBER root phloem tube;
                    dashed "root phloem?" marker rises via ValueTracker while leaf-to-root drop bar
                    shortens to match.
  s12_grad_enabled  Three quick clause-synced objects: source-to-root AMBER tube + probe, X-ray stem
                    cross-section, severed feeding tube with AMBER droplet.
  s13_close         Corner badge expands into full HopLadder at left (here=3) and fills each rung on
                    speech cues while the carried stem runs steadily at right.
  s14_end           Standard EndCard with verbatim take-home line.
"""

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ film palette
BLUE_XYLEM = "#4B9EFF"
AMBER      = "#F5A623"
TEAL_GAS   = "#2AD4B8"
SILVER     = "#CBD5E1"
CORAL      = "#FF6B5E"
GREEN_CTRL = "#7ED36B"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ level badge
def level_badge(level_index):
    """Mini hop ladder pinned inside x -6.3..-3.6, y 1.7..3.5 with level name in GOLD (size 32)."""
    bx = -5.95
    half = 0.24
    y0 = 1.98
    dy = 0.42
    top = y0 + 3 * dy

    rails = VGroup(*[
        Line([bx + s * half, y0 - 0.14, 0], [bx + s * half, top + 0.14, 0],
             color=TEXT, stroke_width=3.2).set_cap_style(CapStyleType.ROUND)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([bx - half, y0 + i * dy, 0], [bx + half, y0 + i * dy, 0],
             color=TEXT, stroke_width=4.0).set_cap_style(CapStyleType.ROUND)
        for i in range(4)
    ])
    gold_rung = Line([bx - half * 0.85, y0 + level_index * dy, 0],
                     [bx + half * 0.85, y0 + level_index * dy, 0],
                     color=GOLD, stroke_width=5.5).set_cap_style(CapStyleType.ROUND)
    hx = hex_mascot(0.42)
    hx.move_to([bx, y0 + level_index * dy + hx.height / 2 + 0.03, 0])

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([bx + half + 0.22, (y0 + top) / 2, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.55:
        label.scale_to_fit_width(-3.55 - label.get_left()[0])

    for m in (rails, rungs, gold_rung, hx, label):
        m.layout_ok = True

    g = VGroup(rails, rungs, gold_rung, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold_rung = gold_rung
    g.hex = hx
    g.label = label
    g.bx, g.y0, g.dy, g.half = bx, y0, dy, half
    g.level_index = level_index
    return g


def badge_hop(scene, badge, to_level, run_time=0.6):
    """Hex hops up one rung in a short arc, gold rung moves up, level name swaps, quick 1.3x pop."""
    target_y = badge.y0 + to_level * badge.dy
    hex_target = np.array([badge.bx, target_y + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[to_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to(badge.label.get_left(), aligned_edge=LEFT)
    if new_label.get_right()[0] > -3.55:
        new_label.scale_to_fit_width(-3.55 - new_label.get_left()[0])
    new_label.layout_ok = True

    scene.play(
        badge.hex.animate(path_arc=-0.95).move_to(hex_target),
        badge.gold_rung.animate.move_to([badge.bx, target_y, 0]),
        swap(badge.label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_label
    badge.level_index = to_level
    badge.submobjects[4] = new_label
    scene.play(
        badge.hex.animate.scale(1.22),
        run_time=0.14, rate_func=there_and_back,
    )


# ------------------------------------------------------------------ particle helpers
def _make_stream_dots(x_vals, y_bot, y_top, n_per_col, direction, color, speed, radius=0.055, seed=7):
    """Deterministic vertical stream of dots moving strictly up (+1) or down (-1)."""
    rng = np.random.default_rng(seed)
    grp = VGroup()
    h = y_top - y_bot
    for x in x_vals:
        offsets = np.linspace(0, 1, n_per_col, endpoint=False) + rng.uniform(-0.04, 0.04, n_per_col)
        for off in offsets:
            p = float(off % 1.0)
            y = y_bot + p * h
            d = Dot([x + rng.uniform(-0.03, 0.03), y, 0], radius=radius, color=color, fill_opacity=0.92)
            d._base_x = d.get_x()
            d._phase = p
            d._y0 = y_bot
            d._y1 = y_top
            d._dir = direction
            d._spd = speed

            def _upd(mob, dt):
                mob._phase = (mob._phase + mob._dir * mob._spd * dt) % 1.0
                mob.move_to([mob._base_x, mob._y0 + mob._phase * (mob._y1 - mob._y0), 0])

            d.add_updater(_upd)
            grp.add(d)
    return grp


def _make_mist(center, width=1.6, height=0.9, n=8, speed=0.55, color=BLUE_XYLEM, radius=0.055, seed=11):
    """Evaporation mist rising from a leaf surface (only active when evaporation happens)."""
    rng = np.random.default_rng(seed)
    cx, cy = center[0], center[1]
    grp = VGroup()
    for i in range(n):
        off = float(i) / n
        dx = rng.uniform(-width / 2, width / 2)
        d = Dot([cx + dx, cy + off * height, 0], radius=radius, color=color, fill_opacity=0.75)
        d._phase = off
        d._dx = dx
        d._cx = cx
        d._cy = cy
        d._h = height
        d._spd = speed * rng.uniform(0.85, 1.15)

        def _upd(mob, dt):
            mob._phase = (mob._phase + mob._spd * dt) % 1.0
            y = mob._cy + mob._phase * mob._h
            x = mob._cx + mob._dx + 0.06 * np.sin(mob._phase * TAU)
            mob.move_to([x, y, 0])
            mob.set_opacity(0.8 * (1.0 - mob._phase * 0.75))

        d.add_updater(_upd)
        grp.add(d)
    return grp


# ------------------------------------------------------------------ leaf & stem builders
def build_leaf(attach_pt, scale=1.0, angle=0.0, color=GREEN_CTRL, vein_color=BLUE_XYLEM):
    """Clean schematic botanical leaf attached at petiole base `attach_pt`."""
    # Leaf blade pointing right-up from petiole
    petiole = Line([0, 0, 0], [0.0, 0.45, 0], color=TEXT, stroke_width=5)
    left_side = CubicBezier([0, 0.45, 0], [-0.85, 0.75, 0], [-0.75, 1.75, 0], [0, 2.15, 0])
    right_side = CubicBezier([0, 2.15, 0], [0.75, 1.75, 0], [0.85, 0.75, 0], [0, 0.45, 0])
    blade = VMobject(stroke_color=TEXT, stroke_width=3.2, fill_color="#233B2E", fill_opacity=0.92)
    blade.append_points(left_side.points)
    blade.append_points(right_side.points)

    midrib = Line([0, 0.46, 0], [0, 2.02, 0], color=vein_color, stroke_width=3.0)
    veins = VGroup(
        Line([0, 0.85, 0], [-0.38, 1.12, 0], color=vein_color, stroke_width=1.8),
        Line([0, 0.85, 0], [0.38, 1.12, 0], color=vein_color, stroke_width=1.8),
        Line([0, 1.28, 0], [-0.42, 1.56, 0], color=vein_color, stroke_width=1.8),
        Line([0, 1.28, 0], [0.42, 1.56, 0], color=vein_color, stroke_width=1.8),
        Line([0, 1.68, 0], [-0.22, 1.88, 0], color=vein_color, stroke_width=1.5),
        Line([0, 1.68, 0], [0.22, 1.88, 0], color=vein_color, stroke_width=1.5),
    )
    g = VGroup(blade, midrib, veins, petiole)
    g.scale(scale, about_point=ORIGIN)
    if angle != 0:
        g.rotate(angle, about_point=ORIGIN)
    g.shift(attach_pt)
    g.blade = blade
    g.petiole = petiole
    return g


def build_stem(center=(0.0, -0.1, 0), height=5.8, width=1.45, with_particles=True, with_mist=True,
               highlight=None, seed=7):
    """Carried leafy plant stem cutaway: BLUE xylem (left), AMBER phloem w/ sieve plates (right),
    leaf at top, growing root tip at bottom."""
    cx, cy = center[0], center[1]
    stem_h = height * 0.56
    y_bot = cy - stem_h / 2
    y_top = cy + stem_h / 2

    # Outer cortex shell
    cortex = RoundedRectangle(
        corner_radius=0.18, width=width, height=stem_h,
        stroke_color=GREY, stroke_width=3.0, fill_color="#1A202C", fill_opacity=0.95,
    ).move_to([cx, cy, 0])

    # Left conduit: dead hollow BLUE xylem pipe
    xw = width * 0.28
    xx = cx - width * 0.22
    x_op = 0.28 if highlight == "phloem" else 0.95
    x_fill_op = 0.08 if highlight == "phloem" else 0.20
    xylem_pipe = Rectangle(
        width=xw, height=stem_h - 0.14,
        stroke_color=BLUE_XYLEM, stroke_width=3.5 if highlight != "phloem" else 2.2,
        stroke_opacity=x_op, fill_color=BLUE_XYLEM, fill_opacity=x_fill_op,
    ).move_to([xx, cy, 0])
    # Hollow annular ring ticks inside xylem to signify dead hollow pipe
    x_rings = VGroup(*[
        Line([xx - xw / 2, y, 0], [xx + xw / 2, y, 0],
             color=BLUE_XYLEM, stroke_width=1.6, stroke_opacity=0.35 if highlight == "phloem" else 0.55)
        for y in np.linspace(y_bot + 0.35, y_top - 0.35, 6)
    ])

    # Right conduit: living AMBER phloem tube (chained cells with perforated end plates)
    pw = width * 0.28
    px = cx + width * 0.22
    p_op = 0.28 if highlight == "xylem" else 0.95
    p_fill_op = 0.08 if highlight == "xylem" else 0.22
    phloem_pipe = Rectangle(
        width=pw, height=stem_h - 0.14,
        stroke_color=AMBER, stroke_width=4.2 if highlight == "phloem" else (2.2 if highlight == "xylem" else 3.5),
        stroke_opacity=p_op, fill_color=AMBER, fill_opacity=p_fill_op,
    ).move_to([px, cy, 0])
    # Perforated sieve end plates
    sieve_plates = VGroup()
    for y in np.linspace(y_bot + 0.65, y_top - 0.65, 4):
        plate = DashedLine(
            [px - pw / 2 + 0.02, y, 0], [px + pw / 2 - 0.02, y, 0],
            color=AMBER, stroke_width=2.6, dash_length=0.06, dashed_ratio=0.55,
            stroke_opacity=p_op,
        )
        sieve_plates.add(plate)

    # Leaf at top
    leaf_scale = height / 6.2
    leaf = build_leaf(np.array([cx, y_top - 0.04, 0]), scale=leaf_scale)

    # Growing root tip at bottom
    rt_h = height * 0.20
    root_pts = [
        [cx - width * 0.44, y_bot + 0.04, 0],
        [cx - width * 0.36, y_bot - rt_h * 0.55, 0],
        [cx, y_bot - rt_h, 0],
        [cx + width * 0.36, y_bot - rt_h * 0.55, 0],
        [cx + width * 0.44, y_bot + 0.04, 0],
    ]
    root = Polygon(*root_pts, stroke_color=GREY, stroke_width=3.0, fill_color="#25201A", fill_opacity=0.95)
    root_hairs = VGroup(
        Line([cx - width * 0.38, y_bot - rt_h * 0.35, 0], [cx - width * 0.68, y_bot - rt_h * 0.48, 0], color=GREY, stroke_width=2.0),
        Line([cx + width * 0.38, y_bot - rt_h * 0.35, 0], [cx + width * 0.68, y_bot - rt_h * 0.48, 0], color=GREY, stroke_width=2.0),
        Line([cx - width * 0.26, y_bot - rt_h * 0.65, 0], [cx - width * 0.52, y_bot - rt_h * 0.78, 0], color=GREY, stroke_width=2.0),
        Line([cx + width * 0.26, y_bot - rt_h * 0.65, 0], [cx + width * 0.52, y_bot - rt_h * 0.78, 0], color=GREY, stroke_width=2.0),
    )

    body = VGroup(cortex, xylem_pipe, x_rings, phloem_pipe, sieve_plates, root, root_hairs, leaf)
    body.cortex = cortex
    body.xylem = xylem_pipe
    body.x_rings = x_rings
    body.phloem = phloem_pipe
    body.sieve_plates = sieve_plates
    body.leaf = leaf
    body.root = root
    body.root_hairs = root_hairs
    body.xylem_x = xx
    body.phloem_x = px
    body.y_bot = y_bot
    body.y_top = y_top

    if with_particles:
        xp = _make_stream_dots([xx], y_bot + 0.16, y_top - 0.16, 6, +1, BLUE_XYLEM, speed=0.22,
                               radius=0.055 if highlight != "phloem" else 0.04, seed=seed)
        pp = _make_stream_dots([px], y_bot + 0.16, y_top - 0.16, 6, -1, AMBER, speed=0.19,
                               radius=0.055 if highlight != "xylem" else 0.04, seed=seed + 5)
        if highlight == "phloem":
            xp.set_opacity(0.30)
        if highlight == "xylem":
            pp.set_opacity(0.30)
        body.xylem_particles = xp
        body.phloem_particles = pp
        body.add(xp, pp)

    if with_mist:
        mist_c = np.array([cx, leaf.get_top()[1] + 0.06, 0])
        mist = _make_mist(mist_c, width=1.1 * leaf_scale, height=0.72 * leaf_scale, n=7, seed=seed + 13)
        body.mist = mist
        body.add(mist)

    return body


# ------------------------------------------------------------------ pressure gauge
def build_veiled_gauge(center=(3.2, -0.1, 0), height=4.4, width=0.95):
    """Vertical pressure gauge veiled behind a '?' — no numbers, no zero line, no sign colors."""
    shell = RoundedRectangle(
        corner_radius=0.18, width=width, height=height,
        stroke_color=TEXT, stroke_width=3.2, fill_color="#1B2230", fill_opacity=0.95,
    ).move_to(center)
    qmark = T("?", size=64, color=GOLD, weight=BOLD).move_to(center)
    g = VGroup(shell, qmark)
    g.shell = shell
    g.qmark = qmark
    return g


def build_pressure_gauge(center=(4.4, -0.25, 0), height=4.2, width=0.68, tracker=None,
                         show_zero=True, show_signs=True):
    """Vertical schematic pressure gauge: 0 in middle, BLUE below 0 (pull), AMBER above 0 (turgor).
    `tracker` ranges from -1.0 (full pull) to +1.0 (full turgor)."""
    cx, cy = center[0], center[1]
    h2 = height / 2
    shell = RoundedRectangle(
        corner_radius=0.16, width=width, height=height,
        stroke_color=TEXT, stroke_width=3.0, fill_color="#161B26", fill_opacity=0.96,
    ).move_to([cx, cy, 0])
    top_zone = Rectangle(
        width=width - 0.14, height=h2 - 0.08,
        stroke_width=0, fill_color=AMBER, fill_opacity=0.18,
    ).move_to([cx, cy + h2 / 2, 0])
    bot_zone = Rectangle(
        width=width - 0.14, height=h2 - 0.08,
        stroke_width=0, fill_color=BLUE_XYLEM, fill_opacity=0.18,
    ).move_to([cx, cy - h2 / 2, 0])
    zero_line = Line([cx - width / 2 - 0.12, cy, 0], [cx + width / 2 + 0.12, cy, 0],
                     color=TEXT, stroke_width=3.2)
    zero_lbl = M("0", size=24, color=TEXT).next_to(zero_line, RIGHT, buff=0.10)

    g = VGroup(shell)
    if show_signs:
        g.add(top_zone, bot_zone)
    if show_zero:
        g.add(zero_line, zero_lbl)

    if tracker is not None:
        def _marker():
            v = float(np.clip(tracker.get_value(), -0.92, 0.92))
            y = cy + v * (h2 - 0.22)
            col = AMBER if v > 0.02 else (BLUE_XYLEM if v < -0.02 else TEXT)
            bar = Rectangle(
                width=width - 0.18, height=max(0.04, abs(y - cy)),
                stroke_width=0, fill_color=col, fill_opacity=0.72,
            ).move_to([cx, (y + cy) / 2, 0])
            tri = Triangle(color=col, fill_color=col, fill_opacity=1.0, stroke_width=1.5).scale(0.14)
            tri.rotate(PI / 2)
            tri.move_to([cx - width / 2 - 0.18, y, 0])
            return VGroup(bar, tri)

        live = always_redraw(_marker)
        g.add(live)
        g.live = live

    g.shell = shell
    g.zero_y = cy
    g.h2 = h2
    g.top_zone = top_zone
    g.bot_zone = bot_zone
    return g


# ------------------------------------------------------------------ Scholander chamber & dial
def build_chamber(leaf_center=(-1.0, 0.2, 0), width=3.2, height=3.1):
    """Cutaway steel Scholander pressure chamber around a leaf; rubber seal grips stalk, cut end outside."""
    cx, cy = leaf_center[0], leaf_center[1]
    box = RoundedRectangle(
        corner_radius=0.28, width=width, height=height,
        stroke_color=TEAL_GAS, stroke_width=6.0, fill_color="#141C26", fill_opacity=0.88,
    ).move_to([cx, cy, 0])
    # Top lid collar & dark rubber seal gripping the stalk pointing UP through the lid
    lid_y = cy + height / 2
    seal_left = Rectangle(width=0.52, height=0.28, stroke_color=TEXT, stroke_width=2.0,
                          fill_color="#3A4252", fill_opacity=1.0).move_to([cx - 0.42, lid_y, 0])
    seal_right = Rectangle(width=0.52, height=0.28, stroke_color=TEXT, stroke_width=2.0,
                           fill_color="#3A4252", fill_opacity=1.0).move_to([cx + 0.42, lid_y, 0])
    # Cut stalk pointing upward through the seal, cut end visibly outside
    stalk = Rectangle(width=0.28, height=1.25, stroke_color=TEXT, stroke_width=2.6,
                      fill_color="#222C3A", fill_opacity=1.0).move_to([cx, lid_y + 0.15, 0])
    # Enclosed leaf upside-down inside chamber
    leaf = build_leaf(np.array([cx, lid_y - 0.42, 0]), scale=0.85, angle=PI)
    g = VGroup(box, leaf, stalk, seal_left, seal_right)
    g.box = box
    g.leaf = leaf
    g.stalk = stalk
    g.cut_y = stalk.get_top()[1]
    g.stalk_x = cx
    return g


def build_inward_arrows(center, rx=1.22, ry=1.18):
    """Short TEAL arrows pressing inward evenly from all sides around the enclosed leaf."""
    cx, cy = center[0], center[1]
    arrows = VGroup()
    angles = [0, PI / 4, PI / 2, 3 * PI / 4, PI, 5 * PI / 4, 3 * PI / 2, 7 * PI / 4]
    for a in angles:
        # skip exact top where stalk exits
        if abs(a - PI / 2) < 0.15:
            continue
        outer = np.array([cx + rx * np.cos(a), cy + ry * np.sin(a), 0])
        inner = np.array([cx + (rx - 0.42) * np.cos(a), cy + (ry - 0.42) * np.sin(a), 0])
        arr = Arrow(outer, inner, buff=0, stroke_width=4.0, color=TEAL_GAS,
                    max_tip_length_to_length_ratio=0.45)
        arrows.add(arr)
    return arrows


def build_gas_dial(tracker, center, radius=0.95, max_val=1.5, fmt="{:.1f} MPa", label="", color=TEAL_GAS):
    """Half-circle TEAL pressure dial tied directly to a ValueTracker in [0, max_val]."""
    c = np.array(center, dtype=float)
    track = Arc(radius=radius, start_angle=PI, angle=-PI, arc_center=c, stroke_color=GREY, stroke_width=8)
    frac = lambda: float(np.clip(tracker.get_value() / max_val, 0.002, 1.0))
    arc = always_redraw(lambda: Arc(radius=radius, start_angle=PI, angle=-PI * frac(),
                                    arc_center=c, stroke_color=color, stroke_width=8))
    needle = always_redraw(lambda: Line(
        c, c + 0.78 * radius * np.array([np.cos(PI - PI * frac()), np.sin(PI - PI * frac()), 0]),
        color=TEXT, stroke_width=4.5,
    ))
    hub = Dot(c, radius=0.06, color=TEXT)
    val_lbl = always_redraw(lambda: M(fmt.format(tracker.get_value()), size=26, color=color).move_to(c + DOWN * 0.34))
    g = VGroup(track, arc, needle, hub, val_lbl)
    if label:
        g.add(T(label, size=24, color=TEXT).next_to(val_lbl, DOWN, buff=0.14))
    g.val_lbl = val_lbl
    g.center_pt = c
    return g


# ------------------------------------------------------------------ cross-section helper
def build_cross_section(center, radius=1.25, air_indices=(), added_indices=(), show_legend=True):
    """Schematic 3D-angled stem cross-section: BLUE circles = water, CORAL circles = air,
    white outline = newly added embolism."""
    cx, cy = center[0], center[1]
    outer = Ellipse(width=radius * 2.15, height=radius * 1.45,
                    stroke_color=TEXT, stroke_width=3.5, fill_color="#1A2130", fill_opacity=0.95).move_to(center)
    # 16 deterministic xylem vessel positions inside the ellipse
    positions = [
        (-0.72, 0.16), (-0.42, 0.32), (-0.08, 0.38), (0.28, 0.34), (0.62, 0.22),
        (-0.68, -0.14), (-0.36, -0.02), (0.00, 0.04), (0.36, 0.02), (0.68, -0.12),
        (-0.46, -0.34), (-0.12, -0.36), (0.24, -0.34), (0.54, -0.26),
        (-0.18, 0.18), (0.18, -0.16),
    ]
    circles = VGroup()
    for i, (px, py) in enumerate(positions):
        is_air = i in air_indices or i in added_indices
        is_added = i in added_indices
        col = CORAL if is_air else BLUE_XYLEM
        sc = TEXT if is_added else col
        sw = 4.2 if is_added else 2.2
        c = Ellipse(width=0.26, height=0.20,
                    stroke_color=sc, stroke_width=sw,
                    fill_color=col, fill_opacity=0.88).move_to([cx + px * radius, cy + py * radius, 0])
        circles.add(c)
    g = VGroup(outer, circles)
    g.outer = outer
    g.circles = circles
    if show_legend:
        leg = VGroup(
            Dot(radius=0.09, color=BLUE_XYLEM),
            T("water", size=22, color=BLUE_XYLEM),
            Dot(radius=0.09, color=CORAL),
            T("air", size=22, color=CORAL),
        ).arrange(RIGHT, buff=0.14).next_to(outer, DOWN, buff=0.20)
        g.add(leg)
        g.legend = leg
    return g


# ------------------------------------------------------------------ shared predict backdrop
def predict_backdrop():
    """Shared scene builder for s07_col_predict, s08_pause, and s09_col_answer."""
    header = T("Illustrative readings", size=28, color=TEXT, weight=BOLD).move_to([-1.8, 2.22, 0])

    # Panel A: Leaf A before dawn, 0.3 MPa (dial range 0..1.5 internally, prints only 0.3 MPa)
    # Top edge kept at y=1.55 so it sits completely clear below the College level badge (y>=1.70).
    pa_box = RoundedRectangle(corner_radius=0.18, width=3.15, height=3.20,
                              stroke_color=GREY, stroke_width=2.5, fill_color="#141923", fill_opacity=0.92).move_to([-3.75, -0.05, 0])
    pa_lbl = T("Leaf A", size=28, color=TEXT, weight=BOLD).move_to([-4.05, 1.15, 0])
    # Crescent moon icon (before dawn)
    moon_o = Circle(radius=0.20, color=TEXT, fill_color=TEXT, fill_opacity=0.95, stroke_width=0)
    moon_cut = Circle(radius=0.17, color="#141923", fill_color="#141923", fill_opacity=1.0, stroke_width=0).shift(RIGHT * 0.09 + UP * 0.05)
    moon = Difference(moon_o, moon_cut, color=TEXT, fill_color=TEXT, fill_opacity=0.95, stroke_width=0).move_to([-2.88, 1.15, 0])
    ta = ValueTracker(0.3)
    da = build_gas_dial(ta, center=[-3.75, -0.42, 0], radius=0.92, max_val=1.5, fmt="{:.1f} MPa", color=TEAL_GAS)

    # Panel B: Leaf B midday, 1.2 MPa (4x as far around)
    pb_box = RoundedRectangle(corner_radius=0.18, width=3.15, height=3.20,
                              stroke_color=GREY, stroke_width=2.5, fill_color="#141923", fill_opacity=0.92).move_to([-0.15, -0.05, 0])
    pb_lbl = T("Leaf B", size=28, color=TEXT, weight=BOLD).move_to([-0.45, 1.15, 0])
    # Sun icon (midday)
    sun_c = Dot([0.72, 1.15, 0], radius=0.13, color=AMBER)
    sun_rays = VGroup(*[
        Line(sun_c.get_center() + 0.17 * np.array([np.cos(a), np.sin(a), 0]),
             sun_c.get_center() + 0.25 * np.array([np.cos(a), np.sin(a), 0]),
             color=AMBER, stroke_width=2.4)
        for a in np.linspace(0, TAU, 8, endpoint=False)
    ])
    sun = VGroup(sun_c, sun_rays)
    tb = ValueTracker(1.2)
    db = build_gas_dial(tb, center=[-0.15, -0.42, 0], radius=0.92, max_val=1.5, fmt="{:.1f} MPa", color=TEAL_GAS)

    # Right side: rule + blank BLUE vertical scale with ONLY '0' marked
    rule = T("water potential ≈ −gas pressure", size=23, color=TEXT).move_to([4.15, 2.05, 0])
    sc_x = 3.75
    sc_top = 1.38
    sc_bot = -1.45
    scale_line = Line([sc_x, sc_top, 0], [sc_x, sc_bot, 0], color=BLUE_XYLEM, stroke_width=5.5)
    zero_tick = Line([sc_x - 0.18, sc_top, 0], [sc_x + 0.18, sc_top, 0], color=BLUE_XYLEM, stroke_width=4.0)
    zero_lbl = M("0", size=26, color=TEXT).next_to(zero_tick, RIGHT, buff=0.14)
    scale_grp = VGroup(scale_line, zero_tick, zero_lbl)

    g = VGroup(header, pa_box, pa_lbl, moon, da, pb_box, pb_lbl, sun, db, rule, scale_grp, scope_tag("schematic"))
    g.pa_box, g.pa_lbl, g.moon, g.da, g.ta = pa_box, pa_lbl, moon, da, ta
    g.pb_box, g.pb_lbl, g.sun, g.db, g.tb = pb_box, pb_lbl, sun, db, tb
    g.rule, g.scale_grp = rule, scale_grp
    g.sc_x, g.sc_top, g.sc_bot = sc_x, sc_top, sc_bot
    g.header = header
    return g


# ================================================================== SCENES
class S00G7Hook(SpokenScene):
    def construct(self):
        # No level badge on the hook (TASK.md rule).
        stem = build_stem(center=(-1.0, -0.35, 0), height=5.5, width=1.6, with_particles=True, with_mist=False, seed=7)
        mist = _make_mist([-1.0, stem.leaf.get_top()[1] + 0.06, 0], width=1.1, height=0.52, n=7, seed=20)
        x_lbl = T("xylem", size=28, color=BLUE_XYLEM, weight=BOLD).move_to([-3.0, -0.35, 0])
        p_lbl = T("phloem", size=28, color=AMBER, weight=BOLD).move_to([1.05, -0.35, 0])
        leaf_lbl = T("leaf", size=24, color=TEXT).next_to(stem.leaf, LEFT, buff=0.25)
        root_lbl = T("root tip", size=24, color=TEXT).next_to(stem.root, DOWN, buff=0.20)

        gauge = build_veiled_gauge(center=(3.7, -0.25, 0), height=4.4, width=1.15)
        sc = scope_tag("schematic")

        self.play(FadeIn(stem), FadeIn(x_lbl), FadeIn(p_lbl), FadeIn(leaf_lbl), FadeIn(root_lbl), run_time=0.9)
        self.add(mist, sc)
        self.play(FadeIn(gauge, shift=LEFT * 0.2), run_time=0.7)

        self.at("measure those hidden pressures")
        self.play(gauge.qmark.animate.scale(1.24), run_time=0.28, rate_func=there_and_back)
        self.play(gauge.shell.animate.set_stroke(GOLD, 5.0), run_time=0.28, rate_func=there_and_back)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Measuring Plant Water Potential and Phloem Pressure"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stem = build_stem(center=(0.0, -0.60, 0), height=4.35, width=1.28, with_particles=False, with_mist=False, seed=7)
        self.add(badge, stem, scope_tag("schematic"))

        # Balance scale builds on right while stem slides left (kept clear of badge y>=1.7)
        self.play(stem.animate.shift(LEFT * 3.45), run_time=0.9)
        xp_l = _make_stream_dots([stem.xylem.get_x()], stem.y_bot + 0.16, stem.y_top - 0.16, 6, +1, BLUE_XYLEM, speed=0.22, radius=0.050, seed=7)
        pp_l = _make_stream_dots([stem.phloem.get_x()], stem.y_bot + 0.16, stem.y_top - 0.16, 6, -1, AMBER, speed=0.19, radius=0.050, seed=12)
        self.add(xp_l, pp_l)

        sc_cx = 1.95
        base = Polygon([sc_cx - 0.60, -1.75, 0], [sc_cx + 0.60, -1.75, 0], [sc_cx, -0.78, 0],
                       stroke_color=TEXT, stroke_width=3.0, fill_color="#232B3B", fill_opacity=0.95)
        stand = Line([sc_cx, -0.78, 0], [sc_cx, 0.85, 0], color=TEXT, stroke_width=5.0)
        pivot = np.array([sc_cx, 0.85, 0])

        tilt = ValueTracker(0.24)  # positive = left side heavier (down)
        show_known = ValueTracker(0.0)  # 0 = hidden, 1 = seated on right pan

        def _beam_group():
            ang = tilt.get_value()
            half = 2.05
            lp = pivot + np.array([-half * np.cos(ang), -half * np.sin(ang), 0])
            rp = pivot + np.array([half * np.cos(ang), half * np.sin(ang), 0])
            beam = Line(lp, rp, color=TEXT, stroke_width=6.0)
            # Short rope from beam ends to pan yokes at the TOP of each box (never crosses text!)
            l_rope = Line(lp, lp + DOWN * 0.45, color=GREY, stroke_width=3.0)
            r_rope = Line(rp, rp + DOWN * 0.45, color=GREY, stroke_width=3.0)
            # Left pan with anonymous veiled '?' box hanging beneath rope end
            q_box = RoundedRectangle(corner_radius=0.10, width=1.18, height=0.84,
                                     stroke_color=TEXT, stroke_width=2.8, fill_color="#2B3345", fill_opacity=0.96)
            q_box.move_to(lp + DOWN * (0.45 + 0.42))
            q_txt = T("?", size=38, color=TEXT, weight=BOLD).move_to(q_box)
            l_pan = Line(q_box.get_bottom() + LEFT * 0.72, q_box.get_bottom() + RIGHT * 0.72, color=TEXT, stroke_width=4.5)
            # Right pan always drawn cleanly underneath
            r_pan_y = rp[1] - (0.45 + 0.84)
            r_pan = Line([rp[0] - 0.72, r_pan_y, 0], [rp[0] + 0.72, r_pan_y, 0], color=TEXT, stroke_width=4.5)
            grp = VGroup(beam, l_rope, r_rope, l_pan, r_pan, q_box, q_txt)
            if show_known.get_value() > 0.5:
                w_box = RoundedRectangle(corner_radius=0.10, width=1.32, height=0.84,
                                         stroke_color=TEAL_GAS, stroke_width=3.0, fill_color=TEAL_GAS, fill_opacity=0.28)
                w_box.move_to(rp + DOWN * (0.45 + 0.42))
                w_lbl = T("known", size=24, color=TEAL_GAS, weight=BOLD).move_to(w_box)
                grp.add(w_box, w_lbl)
            return grp

        scale_dyn = always_redraw(_beam_group)
        scale_lbl = T("balance scale", size=26, color=TEXT).next_to(base, DOWN, buff=0.22)
        self.play(FadeIn(base), FadeIn(stand), FadeIn(scale_dyn), FadeIn(scale_lbl), run_time=0.8)

        self.at("known force")
        # Known TEAL weight drops onto right pan and levels beam
        half = 2.05
        rp_seat = pivot + np.array([half * np.cos(0.24), half * np.sin(0.24), 0]) + DOWN * (0.45 + 0.42)
        drop_box = RoundedRectangle(corner_radius=0.10, width=1.32, height=0.84,
                                    stroke_color=TEAL_GAS, stroke_width=3.0, fill_color=TEAL_GAS, fill_opacity=0.28)
        drop_lbl = T("known", size=24, color=TEAL_GAS, weight=BOLD).move_to(drop_box)
        known_w = VGroup(drop_box, drop_lbl).move_to(rp_seat + UP * 1.65)
        self.play(FadeIn(known_w), run_time=0.25)
        self.play(known_w.animate.move_to(rp_seat), run_time=0.45, rate_func=rush_into)
        show_known.set_value(1.0)
        self.remove(known_w)
        self.play(tilt.animate.set_value(0.0), run_time=0.95, rate_func=smooth)

        # Sugar sap can push > 10x air pressure
        self.at("sugar sap can push")
        xp_l.clear_updaters()
        pp_l.clear_updaters()
        stem_hi = build_stem(center=(-1.0, -0.35, 0), height=5.0, width=1.38,
                             with_particles=True, with_mist=False, highlight="phloem", seed=7)
        self.play(
            FadeOut(base), FadeOut(stand), FadeOut(scale_dyn), FadeOut(scale_lbl),
            FadeOut(stem), FadeOut(xp_l), FadeOut(pp_l),
            run_time=0.4,
        )
        self.play(FadeIn(stem_hi), run_time=0.4)

        # Vertical schematic positive-pressure bar labeled 'phloem push'
        bar_x = 2.35
        bar_bot = -2.05
        bar_top = 1.95
        bar_w = 1.02
        bar_frame = Rectangle(width=bar_w, height=bar_top - bar_bot,
                              stroke_color=GREY, stroke_width=2.8, fill_color="#161C28", fill_opacity=0.92)
        bar_frame.move_to([bar_x, (bar_bot + bar_top) / 2, 0])
        bar_title = T("phloem push", size=28, color=AMBER, weight=BOLD).next_to(bar_frame, UP, buff=0.22)

        def _y_at(val):
            return bar_bot + (val / 12.0) * (bar_top - bar_bot)

        t1 = Line([bar_x - bar_w / 2 - 0.14, _y_at(1.0), 0], [bar_x + bar_w / 2 + 0.14, _y_at(1.0), 0], color=TEXT, stroke_width=2.5)
        l1 = T("1× air pressure", size=24, color=TEXT).next_to(t1, RIGHT, buff=0.18)
        t10 = Line([bar_x - bar_w / 2 - 0.14, _y_at(10.0), 0], [bar_x + bar_w / 2 + 0.14, _y_at(10.0), 0], color=AMBER, stroke_width=2.8)
        l10 = T("10× air pressure", size=24, color=AMBER).next_to(t10, RIGHT, buff=0.18)

        p_val = ValueTracker(1.0)

        def _bar_fill():
            v = p_val.get_value()
            h = max(0.06, _y_at(v) - bar_bot)
            return Rectangle(width=bar_w - 0.12, height=h, stroke_width=0,
                             fill_color=AMBER, fill_opacity=0.88).move_to([bar_x, bar_bot + h / 2, 0])

        live_bar = always_redraw(_bar_fill)
        self.play(FadeIn(bar_frame), FadeIn(bar_title), FadeIn(t1), FadeIn(l1), FadeIn(t10), FadeIn(l10), run_time=0.45)
        self.add(live_bar)
        self.play(p_val.animate.set_value(11.2), run_time=2.4, rate_func=smooth)
        self.finish()


class S03HsChamber(SpokenScene):
    def construct(self):
        # Badge starts on Grade 7 and hops up to High school on "evaporation pulls water"
        badge = level_badge(0)
        p_tracker = ValueTracker(0.0)
        gauge = build_pressure_gauge(center=(4.6, -0.25, 0), height=4.2, width=0.66, tracker=p_tracker)
        pull_lbl = T("pull", size=24, color=BLUE_XYLEM, weight=BOLD).move_to([4.6, -2.65, 0])

        # Zoomed top of stem + attached leaf
        leaf = build_leaf(np.array([-0.8, -0.35, 0]), scale=1.25)
        stalk_cut = Rectangle(width=0.34, height=1.85, stroke_color=TEXT, stroke_width=2.6,
                              fill_color="#1A2230", fill_opacity=1.0).move_to([-0.8, -1.25, 0])
        xylem_col = Rectangle(width=0.16, height=1.80, stroke_width=0,
                              fill_color=BLUE_XYLEM, fill_opacity=0.85).move_to([-0.8, -1.25, 0])
        xp = _make_stream_dots([-0.8], -2.05, -0.45, 5, +1, BLUE_XYLEM, speed=0.28, radius=0.05, seed=3)
        mist = _make_mist([-0.8, leaf.get_top()[1] + 0.08, 0], width=1.6, height=0.95, n=8, seed=11)

        self.add(badge, scope_tag("schematic"), gauge, stalk_cut, xylem_col, leaf, xp, mist)

        self.at("evaporation pulls water")
        badge_hop(self, badge, 1, run_time=0.6)
        self.play(
            p_tracker.animate.set_value(-0.58),
            FadeIn(pull_lbl),
            run_time=1.8, rate_func=smooth,
        )

        # Cutting a leaf stops evaporation and retracts sap meniscus below cut surface
        self.at("cutting a leaf")
        blade = Line([-1.6, -0.35, 0], [0.0, -0.35, 0], color=TEXT, stroke_width=5.0)
        self.play(Create(blade), run_time=0.28)
        mist.clear_updaters()
        xp.clear_updaters()
        self.play(FadeOut(mist), FadeOut(blade), FadeOut(xp), run_time=0.4)

        self.at("draw sap inside")
        retracted_col = Rectangle(width=0.16, height=1.32, stroke_width=0,
                                  fill_color=BLUE_XYLEM, fill_opacity=0.88).move_to([-0.8, -1.49, 0])
        self.play(Transform(xylem_col, retracted_col), run_time=0.9, rate_func=smooth)

        # Seal it in a Scholander pressure chamber, cut end out
        self.at("seal it")
        chamber = build_chamber(leaf_center=(-0.8, -0.15, 0), width=3.25, height=3.15)
        ch_lbl = T("Scholander pressure chamber", size=26, color=TEAL_GAS, weight=BOLD).move_to([-0.8, -2.25, 0])
        # Sap meniscus sits retracted below cut top
        cut_top = chamber.cut_y
        men_level = ValueTracker(0.0)  # 0 = retracted, 1 = flush at cut surface forming bead

        def _meniscus():
            f = men_level.get_value()
            y_hi = (cut_top - 0.55) + f * 0.55
            h = max(0.08, y_hi - (cut_top - 1.15))
            col = Rectangle(width=0.14, height=h, stroke_width=0,
                            fill_color=BLUE_XYLEM, fill_opacity=0.92).move_to([chamber.stalk_x, cut_top - 1.15 + h / 2, 0])
            grp = VGroup(col)
            if f > 0.85:
                r = 0.05 + 0.09 * ((f - 0.85) / 0.15)
                bead = Dot([chamber.stalk_x, cut_top + r * 0.65, 0], radius=r, color=BLUE_XYLEM)
                grp.add(bead)
            return grp

        live_men = always_redraw(_meniscus)
        self.play(FadeOut(leaf), FadeOut(stalk_cut), FadeOut(xylem_col), run_time=0.35)
        self.play(FadeIn(chamber), FadeIn(ch_lbl), run_time=0.55)
        self.add(live_men)

        # Raise gas pressure: inward TEAL arrows, TEAL dial climbs, BLUE sap returns and forms bead
        self.at("raise gas pressure")
        arrows = build_inward_arrows((-0.8, -0.15, 0), rx=1.22, ry=1.18)
        gas_t = ValueTracker(0.0)
        gdial = build_gas_dial(gas_t, center=(2.25, -0.45, 0), radius=0.95, max_val=1.0,
                               fmt="{:.2f}", label="gas pressure", color=TEAL_GAS)
        # Keep only schematic arrow + dial without invented MPa units on High school rung
        gdial_clean = VGroup(gdial[0], gdial[1], gdial[2], gdial[3])
        dial_lbl = T("gas pressure", size=24, color=TEAL_GAS, weight=BOLD).move_to([2.25, -1.05, 0])
        self.play(FadeIn(arrows), FadeIn(gdial_clean), FadeIn(dial_lbl), run_time=0.5)
        self.play(
            gas_t.animate.set_value(0.58),
            men_level.animate.set_value(1.0),
            run_time=2.4, rate_func=smooth,
        )

        self.at("balancing the pull")
        bal_note = T("balanced!", size=26, color=TEAL_GAS, weight=BOLD).next_to(chamber.stalk, RIGHT, buff=0.25).shift(UP * 0.25)
        self.play(FadeIn(bal_note, scale=1.1), run_time=0.45)
        self.finish()


class S04HsPhloem(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        p_tracker = ValueTracker(0.0)
        gauge = build_pressure_gauge(center=(4.6, -0.25, 0), height=4.2, width=0.66, tracker=p_tracker)
        self.add(badge, gauge, scope_tag("schematic"))

        # Close-up vertical xylem (left) + living AMBER phloem (right) with sieve plates
        x_pipe = Rectangle(width=0.95, height=4.75, stroke_color=BLUE_XYLEM, stroke_width=3.5,
                           fill_color=BLUE_XYLEM, fill_opacity=0.16).move_to([-1.85, -0.35, 0])
        p_pipe = Rectangle(width=1.25, height=4.75, stroke_color=AMBER, stroke_width=3.8,
                           fill_color=AMBER, fill_opacity=0.18).move_to([0.0, -0.35, 0])
        plates = VGroup(*[
            DashedLine([-0.60, y, 0], [0.60, y, 0], color=AMBER, stroke_width=3.0, dash_length=0.08, dashed_ratio=0.55)
            for y in (-1.55, -0.35, 0.85)
        ])
        x_lbl = T("xylem", size=24, color=BLUE_XYLEM, weight=BOLD).next_to(x_pipe, UP, buff=0.18)
        p_lbl = T("phloem", size=24, color=AMBER, weight=BOLD).next_to(p_pipe, UP, buff=0.18)
        xp = _make_stream_dots([-1.85], -2.55, 1.85, 6, +1, BLUE_XYLEM, speed=0.18, radius=0.05, seed=7)
        pp = _make_stream_dots([0.0], -2.55, 1.85, 6, -1, AMBER, speed=0.16, radius=0.055, seed=12)

        self.play(FadeIn(x_pipe), FadeIn(p_pipe), FadeIn(plates), FadeIn(x_lbl), FadeIn(p_lbl), run_time=0.6)
        self.add(xp, pp)

        # Sugar loaded in leaves draws in water from xylem
        self.at("sugar loaded in leaves")
        # Small schematic leaf attached to the upper-right of the phloem tube
        src_leaf_blade = Polygon(
            [0.88, 1.48, 0], [1.45, 1.88, 0], [2.28, 1.62, 0],
            [2.45, 1.28, 0], [1.85, 1.02, 0], [0.88, 1.28, 0],
            stroke_color=GREEN_CTRL, stroke_width=3.0, fill_color="#1D3324", fill_opacity=0.92,
        )
        src_vein = Line([0.62, 1.38, 0], [2.20, 1.38, 0], color=AMBER, stroke_width=3.0)
        src_leaf_lbl = T("leaf", size=24, color=GREEN_CTRL, weight=BOLD).next_to(src_leaf_blade, UP, buff=0.14)
        src_leaf = VGroup(src_leaf_blade, src_vein, src_leaf_lbl)
        self.play(FadeIn(src_leaf, shift=LEFT * 0.15), run_time=0.45)

        sugar_dots = VGroup(*[
            Dot([1.28 + i * 0.28, 1.38 + (0.08 if i % 2 == 0 else -0.06), 0], radius=0.078, color=AMBER)
            for i in range(4)
        ])
        self.play(FadeIn(sugar_dots, scale=0.6), run_time=0.25)
        self.play(
            *[d.animate.move_to([0.08 + (i % 2) * 0.20 - 0.10, 1.56 - i * 0.18, 0]) for i, d in enumerate(sugar_dots)],
            run_time=0.85, rate_func=smooth,
        )

        water_arrows = VGroup(*[
            Arrow([-1.42, 1.45 - i * 0.34, 0], [-0.55, 1.45 - i * 0.34, 0],
                  buff=0.04, stroke_width=3.8, color=BLUE_XYLEM, max_tip_length_to_length_ratio=0.35)
            for i in range(3)
        ])
        self.play(FadeIn(water_arrows), p_tracker.animate.set_value(0.68), run_time=1.0, rate_func=smooth)

        self.at("turgor")
        turgor_lbl = T("turgor", size=26, color=AMBER, weight=BOLD).move_to([4.6, 2.15, 0])
        self.play(FadeIn(turgor_lbl), run_time=0.45)

        # Shading gradient dense at leaf (top) to pale at root (bottom)
        self.at("toward lower pressure parts")
        bands = VGroup(*[
            Rectangle(width=1.18, height=4.65 / 8, stroke_width=0,
                      fill_color=AMBER, fill_opacity=0.06 + 0.06 * i).move_to([0.0, -2.38 + (i + 0.5) * (4.65 / 8), 0])
            for i in range(8)
        ])
        hi_lbl = T("higher", size=24, color=AMBER, weight=BOLD).move_to([1.62, 0.72, 0])
        lo_lbl = T("lower", size=24, color=TEXT).move_to([1.62, -2.05, 0])
        grad_arr = Arrow([1.62, 0.40, 0], [1.62, -1.72, 0], color=AMBER, stroke_width=4.5, max_tip_length_to_length_ratio=0.14)
        self.play(FadeOut(sugar_dots), FadeIn(bands), FadeIn(hi_lbl), FadeIn(lo_lbl), GrowArrow(grad_arr), run_time=1.1)
        self.finish()


class S04bHsProbe(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        p_tracker = ValueTracker(0.45)
        gauge = build_pressure_gauge(center=(4.6, -0.25, 0), height=4.2, width=0.66, tracker=p_tracker)
        self.add(badge, gauge, scope_tag("schematic"))

        # Close-up living AMBER phloem tube
        p_pipe = Rectangle(width=1.55, height=4.85, stroke_color=AMBER, stroke_width=4.0,
                           fill_color=AMBER, fill_opacity=0.20).move_to([-1.25, -0.35, 0])
        plates = VGroup(*[
            DashedLine([-2.0, y, 0], [-0.5, y, 0], color=AMBER, stroke_width=3.0, dash_length=0.08, dashed_ratio=0.55)
            for y in (-1.55, -0.35, 0.85)
        ])
        pp = _make_stream_dots([-1.25], -2.6, 1.9, 6, -1, AMBER, speed=0.16, radius=0.06, seed=19)
        self.add(p_pipe, plates, pp)

        # Hollow severed aphid feeding tube (NO insect drawn!)
        ft_top = Line([-0.95, 0.30, 0], [1.55, 0.30, 0], color=TEXT, stroke_width=3.0)
        ft_bot = Line([-0.95, 0.16, 0], [1.55, 0.16, 0], color=TEXT, stroke_width=3.0)
        snip = DashedLine([1.55, -0.10, 0], [1.55, 0.56, 0], color=GREY, stroke_width=2.6)
        ft_lbl = T("feeding tube", size=24, color=TEXT).move_to([0.65, 0.72, 0])
        feed_grp = VGroup(ft_top, ft_bot, snip, ft_lbl)
        self.play(FadeIn(feed_grp), run_time=0.6)

        self.at("oozes")
        droplets = VGroup()
        for i in range(4):
            d = Dot([1.68, 0.23, 0], radius=0.085, color=AMBER)
            d._phase = i * 0.25
            def _drip(mob, dt):
                mob._phase = (mob._phase + 0.52 * dt) % 1.0
                mob.move_to([1.68, 0.23 - mob._phase * 1.45, 0])
                mob.set_opacity(1.0 - mob._phase * 0.65)
            d.add_updater(_drip)
            droplets.add(d)
        self.add(droplets)

        # Glass probe with bounded SILVER pocket of trapped oil
        self.at("a glass probe")
        droplets.clear_updaters()
        self.play(FadeOut(feed_grp), FadeOut(droplets), run_time=0.45)

        probe_y = 0.22
        # Tapered glass tube entering from right
        tip_pts = [
            [-0.88, probe_y, 0],
            [0.25, probe_y + 0.26, 0],
            [2.85, probe_y + 0.26, 0],
            [2.85, probe_y - 0.26, 0],
            [0.25, probe_y - 0.26, 0],
        ]
        glass = Polygon(*tip_pts, stroke_color=TEXT, stroke_width=3.2, fill_color="#1D2636", fill_opacity=0.65)
        gp_lbl = T("glass probe", size=24, color=TEXT).move_to([1.45, probe_y + 0.66, 0])

        squeeze = ValueTracker(0.0)  # 0 = uncompressed oil, 1 = compressed oil

        def _oil_and_sap():
            s = squeeze.get_value()
            x_men = 0.35 + s * 1.10
            oil_len = max(0.35, 2.78 - x_men)
            sap_fill = Polygon(
                [-0.86, probe_y, 0],
                [0.25, probe_y + 0.22, 0],
                [x_men, probe_y + 0.22, 0],
                [x_men, probe_y - 0.22, 0],
                [0.25, probe_y - 0.22, 0],
                stroke_width=0, fill_color=AMBER, fill_opacity=0.82,
            )
            oil_fill = Rectangle(
                width=oil_len, height=0.44,
                stroke_color=TEXT, stroke_width=1.8, fill_color=SILVER, fill_opacity=0.92,
            ).move_to([x_men + oil_len / 2, probe_y, 0])
            # Squeeze bracket underneath
            br = Line([0.35, probe_y - 0.44, 0], [x_men, probe_y - 0.44, 0], color=TEXT, stroke_width=2.6)
            t1 = Line([0.35, probe_y - 0.36, 0], [0.35, probe_y - 0.52, 0], color=TEXT, stroke_width=2.6)
            t2 = Line([x_men, probe_y - 0.36, 0], [x_men, probe_y - 0.52, 0], color=TEXT, stroke_width=2.6)
            oil_lbl = T("oil", size=22, color=BG, weight=BOLD).move_to(oil_fill)
            return VGroup(sap_fill, oil_fill, oil_lbl, br, t1, t2)

        live_oil = always_redraw(_oil_and_sap)
        self.play(FadeIn(glass), FadeIn(gp_lbl), run_time=0.5)
        self.add(live_oil)

        self.at("squeezes trapped oil")
        self.play(
            squeeze.animate.set_value(0.88),
            p_tracker.animate.set_value(0.78),
            run_time=1.6, rate_func=smooth,
        )
        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge, scope_tag("schematic"))

        def _mini_chamber(pos):
            mc = build_chamber(leaf_center=(pos[0], pos[1], 0), width=1.85, height=1.75)
            # Re-scale cleanly around pos while keeping stalk/seal/leaf crisp and recognizable
            mc_group = build_chamber(leaf_center=(0.0, 0.0, 0), width=2.9, height=2.7)
            bead = Dot([mc_group.stalk_x, mc_group.cut_y + 0.11, 0], radius=0.12, color=BLUE_XYLEM)
            mc_group.add(bead)
            mc_group.scale(0.62)
            mc_group.move_to(pos)
            return mc_group

        # Clause 1: orchard grower — drip-irrigation valve with leaf gauge
        self.at("orchard growers")
        ch1 = _mini_chamber((-2.35, 0.0, 0))
        ch1_l = T("chamber", size=24, color=TEAL_GAS).next_to(ch1, DOWN, buff=0.22)
        arr1 = Arrow([-1.15, 0.0, 0], [0.45, 0.0, 0], color=TEAL_GAS, stroke_width=5.0)
        # Drip-irrigation pipe + gate valve + droplets + mini leaf gauge
        pipe_l = Rectangle(width=0.72, height=0.22, stroke_color=BLUE_XYLEM, stroke_width=2.6,
                           fill_color=BLUE_XYLEM, fill_opacity=0.35).move_to([-0.82, -0.05, 0])
        pipe_r = Rectangle(width=0.72, height=0.22, stroke_color=BLUE_XYLEM, stroke_width=2.6,
                           fill_color=BLUE_XYLEM, fill_opacity=0.35).move_to([0.82, -0.05, 0])
        valve_body = Polygon(
            [-0.44, 0.24, 0], [0.0, 0.0, 0], [-0.44, -0.34, 0],
            stroke_color=TEXT, stroke_width=2.8, fill_color="#2D3748", fill_opacity=1.0,
        )
        valve_body2 = Polygon(
            [0.44, 0.24, 0], [0.0, 0.0, 0], [0.44, -0.34, 0],
            stroke_color=TEXT, stroke_width=2.8, fill_color="#2D3748", fill_opacity=1.0,
        )
        valve_stem = Line([0.0, 0.05, 0], [0.0, 0.62, 0], color=TEXT, stroke_width=4.5)
        valve_handle = Line([-0.42, 0.62, 0], [0.42, 0.62, 0], color=TEAL_GAS, stroke_width=6.0)
        nozzle = Polygon(
            [0.72, -0.16, 0], [0.92, -0.16, 0], [0.86, -0.36, 0], [0.78, -0.36, 0],
            stroke_color=BLUE_XYLEM, stroke_width=2.0, fill_color=BLUE_XYLEM, fill_opacity=0.7,
        )
        drops = VGroup(
            Dot([0.82, -0.56, 0], radius=0.065, color=BLUE_XYLEM),
            Dot([0.82, -0.82, 0], radius=0.055, color=BLUE_XYLEM, fill_opacity=0.75),
        )
        # Small leaf gauge beside valve
        lg_arc = Arc(radius=0.34, start_angle=PI, angle=-PI, arc_center=[0.85, 0.56, 0],
                     stroke_color=GREEN_CTRL, stroke_width=5.0)
        lg_needle = Line([0.85, 0.56, 0], [0.85 + 0.24 * np.cos(0.7), 0.56 + 0.24 * np.sin(0.7), 0],
                         color=TEXT, stroke_width=3.0)
        lg_leaf = build_leaf(np.array([0.85, 0.28, 0]), scale=0.22, angle=-0.35)
        valve = VGroup(pipe_l, pipe_r, valve_body, valve_body2, valve_stem, valve_handle,
                       nozzle, drops, lg_arc, lg_needle, lg_leaf).move_to([1.95, 0.05, 0])
        lbl1 = T("orchard grower", size=30, color=TEXT, weight=BOLD).move_to([1.95, -1.45, 0])
        g1 = VGroup(ch1, ch1_l, arr1, valve, lbl1)
        self.play(FadeIn(g1, scale=0.94), run_time=0.55)
        self.play(ch1.animate.scale(1.07), run_time=0.25, rate_func=there_and_back)

        # Clause 2: forest ecologist — tree-trunk tag with drought gauge
        self.at("forest ecologists")
        self.play(FadeOut(g1), run_time=0.25)
        ch2 = _mini_chamber((-2.35, 0.0, 0))
        ch2_l = T("chamber", size=24, color=TEAL_GAS).next_to(ch2, DOWN, buff=0.22)
        arr2 = Arrow([-1.15, 0.0, 0], [0.45, 0.0, 0], color=TEAL_GAS, stroke_width=5.0)
        # Organic tree trunk with roots + canopy tuft + hanging tag with drought gauge
        trunk_body = Polygon(
            [-0.58, -0.92, 0], [-0.38, -0.35, 0], [-0.36, 0.72, 0], [-0.55, 1.05, 0],
            [-0.22, 0.90, 0], [0.36, 0.90, 0], [0.58, 1.08, 0], [0.38, 0.72, 0],
            [0.38, -0.35, 0], [0.60, -0.92, 0],
            stroke_color="#8C6D46", stroke_width=3.2, fill_color="#3E2E1E", fill_opacity=0.96,
        )
        bark = VGroup(
            Line([-0.20, -0.75, 0], [-0.18, 0.65, 0], color="#614930", stroke_width=2.2),
            Line([0.16, -0.72, 0], [0.18, 0.58, 0], color="#614930", stroke_width=2.2),
        )
        canopy = VGroup(
            Circle(radius=0.38, stroke_color=GREEN_CTRL, stroke_width=2.0, fill_color="#233B2E", fill_opacity=0.95).move_to([-0.25, 1.15, 0]),
            Circle(radius=0.42, stroke_color=GREEN_CTRL, stroke_width=2.0, fill_color="#233B2E", fill_opacity=0.95).move_to([0.22, 1.18, 0]),
        )
        # Hanging drought-gauge tag pinned to the trunk
        tag_string = Line([0.0, 0.36, 0], [0.78, 0.22, 0], color=TEXT, stroke_width=2.4)
        tag_pin = Dot([0.0, 0.36, 0], radius=0.055, color=GOLD)
        tag_card = RoundedRectangle(corner_radius=0.10, width=0.98, height=0.82,
                                    stroke_color=TEAL_GAS, stroke_width=2.8, fill_color="#141C26", fill_opacity=0.98).move_to([0.85, -0.18, 0])
        dg_blue = Arc(radius=0.32, start_angle=PI, angle=-PI * 0.5, arc_center=[0.85, -0.34, 0],
                      stroke_color=BLUE_XYLEM, stroke_width=6.0)
        dg_coral = Arc(radius=0.32, start_angle=PI / 2, angle=-PI * 0.5, arc_center=[0.85, -0.34, 0],
                       stroke_color=CORAL, stroke_width=6.0)
        dg_needle = Line([0.85, -0.34, 0], [0.85 + 0.26 * np.cos(0.45), -0.34 + 0.26 * np.sin(0.45), 0],
                         color=TEXT, stroke_width=3.2)
        dg_hub = Dot([0.85, -0.34, 0], radius=0.045, color=TEXT)
        trunk = VGroup(canopy, trunk_body, bark, tag_string, tag_pin, tag_card, dg_blue, dg_coral, dg_needle, dg_hub).move_to([1.95, 0.12, 0])
        lbl2 = T("forest ecologist", size=30, color=TEXT, weight=BOLD).move_to([1.95, -1.45, 0])
        g2 = VGroup(ch2, ch2_l, arr2, trunk, lbl2)
        self.play(FadeIn(g2, scale=0.94), run_time=0.55)
        self.play(ch2.animate.scale(1.07), run_time=0.25, rate_func=there_and_back)

        # Clause 3: plant physiologist
        self.at("plant physiologists")
        self.play(FadeOut(g2), run_time=0.25)
        pr = VGroup(
            Polygon([-0.85, 0, 0], [0.15, 0.22, 0], [0.95, 0.22, 0], [0.95, -0.22, 0], [0.15, -0.22, 0],
                    stroke_color=TEXT, stroke_width=3.2, fill_color="#1D2636", fill_opacity=0.9),
            Rectangle(width=0.65, height=0.34, stroke_width=0, fill_color=SILVER, fill_opacity=0.95).move_to([0.55, 0, 0]),
        ).move_to([-2.15, -0.1, 0])
        pr_l = T("glass probe", size=24, color=SILVER).next_to(pr, DOWN, buff=0.35)
        arr3 = Arrow([-0.95, -0.1, 0], [0.55, -0.1, 0], color=AMBER, stroke_width=5.0)
        fruit = VGroup(
            Rectangle(width=0.32, height=1.25, stroke_color=AMBER, stroke_width=3.0, fill_color=AMBER, fill_opacity=0.25),
            Circle(radius=0.52, stroke_color=AMBER, stroke_width=3.5, fill_color=AMBER, fill_opacity=0.45).shift(DOWN * 0.72),
            Arrow([0, 0.45, 0], [0, -0.55, 0], color=AMBER, stroke_width=4.0, buff=0),
        ).move_to([1.75, 0.15, 0])
        lbl3 = T("plant physiologist", size=30, color=TEXT, weight=BOLD).move_to([1.75, -1.45, 0])
        g3 = VGroup(pr, pr_l, arr3, fruit, lbl3)
        self.play(FadeIn(g3, scale=0.94), run_time=0.55)
        self.play(pr.animate.scale(1.08), run_time=0.25, rate_func=there_and_back)
        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        # Badge starts High school and hops to College on "one megapascal is"
        badge = level_badge(1)
        chamber = build_chamber(leaf_center=(-2.35, 0.25, 0), width=2.85, height=2.85)
        gas_val = ValueTracker(0.0)   # balancing gas pressure in MPa (TEAL dial)
        pull_val = ValueTracker(0.0)  # leaf tension magnitude in MPa (BLUE marker)
        gdial = build_gas_dial(gas_val, center=(-2.35, -2.05, 0), radius=0.82, max_val=1.5,
                               fmt="{:.1f} MPa", color=TEAL_GAS)

        # Expanded vertical BLUE scale at right marked 'MPa' (0 at top, negative downward)
        sc_x = 2.95
        sc_top = 1.95
        sc_bot = -2.05
        max_mpa = 1.5

        def _sy(v):
            return sc_top + (v / max_mpa) * (sc_top - sc_bot)

        sc_line = Line([sc_x, sc_top, 0], [sc_x, sc_bot, 0], color=BLUE_XYLEM, stroke_width=5.5)
        sc_title = M("MPa", size=26, color=BLUE_XYLEM).next_to([sc_x, sc_top, 0], UP, buff=0.22)
        ticks = VGroup()
        for tv in (0.0, -0.5, -1.0, -1.5):
            y = _sy(tv)
            tk = Line([sc_x - 0.16, y, 0], [sc_x + 0.16, y, 0], color=BLUE_XYLEM, stroke_width=3.2)
            lb = M(f"{tv:g}" if tv == 0 else f"−{abs(tv):.1f}", size=24, color=TEXT).next_to(tk, RIGHT, buff=0.14)
            ticks.add(tk, lb)

        mpa_note = T("1 MPa ≈ 10× air pressure", size=24, color=GOLD).move_to([2.95, 2.95, 0])

        # Live mirrored BLUE marker driven by pull_val
        def _blue_marker():
            v = -pull_val.get_value()
            y = _sy(v)
            dot = Dot([sc_x, y, 0], radius=0.13, color=BLUE_XYLEM, stroke_color=TEXT, stroke_width=2.5)
            bar = Line([sc_x, sc_top, 0], [sc_x, y, 0], color=BLUE_XYLEM, stroke_width=10.0, stroke_opacity=0.45)
            return VGroup(bar, dot)

        b_marker = always_redraw(_blue_marker)

        self.add(badge, chamber, gdial, sc_line, sc_title, ticks, b_marker, scope_tag("schematic"))

        self.at("one megapascal is")
        badge_hop(self, badge, 2, run_time=0.6)
        self.play(FadeIn(mpa_note), run_time=0.6)

        self.at("pure water at air pressure")
        beaker = VGroup(
            Polygon([-0.34, 0.32, 0], [-0.28, -0.26, 0], [0.28, -0.26, 0], [0.34, 0.32, 0],
                    stroke_color=TEXT, stroke_width=2.6, fill_color="#1A2230", fill_opacity=0.85),
        ).move_to([4.65, sc_top, 0])
        b_water = Polygon([-0.30, 0.06, 0], [-0.26, -0.23, 0], [0.26, -0.23, 0], [0.30, 0.06, 0],
                          stroke_width=0, fill_color=BLUE_XYLEM, fill_opacity=0.72).move_to([4.65, sc_top - 0.08, 0])
        bk_lbl = T("pure water", size=22, color=TEXT).next_to(beaker, UP, buff=0.12)
        self.play(FadeIn(beaker), FadeIn(bk_lbl), run_time=0.55)
        self.play(GrowFromEdge(b_water, DOWN), run_time=1.4, rate_func=smooth)

        self.at("xylem sap is nearly pure water")
        bead = Dot([chamber.stalk_x, chamber.cut_y + 0.08, 0], radius=0.10, color=BLUE_XYLEM)
        pure_tag = T("nearly pure water", size=22, color=BLUE_XYLEM).next_to(bead, RIGHT, buff=0.20)
        self.play(GrowFromCenter(bead), FadeIn(pure_tag, shift=RIGHT * 0.15), run_time=0.85)

        self.at("roughly minus the balancing pressure")
        eq_lbl = T("water potential ≈ −gas pressure", size=24, color=TEXT).move_to([2.95, -2.75, 0])
        self.play(
            FadeIn(eq_lbl),
            gas_val.animate.set_value(0.6),
            pull_val.animate.set_value(0.6),
            run_time=3.2, rate_func=smooth,
        )

        # Stronger evaporation: unsealed leaf in open air -> ONLY pull marker drops to -1.2 MPa
        # (chamber and gas dial are absent while evaporating unsealed)
        self.at("stronger evaporation")
        leaf_att = build_leaf(np.array([-2.35, -0.65, 0]), scale=1.18)
        thick_mist = _make_mist([-2.35, leaf_att.get_top()[1] + 0.08, 0], width=1.8, height=1.05, n=12, speed=0.85, radius=0.065, seed=21)
        self.play(FadeOut(chamber), FadeOut(gdial), FadeOut(bead), FadeOut(pure_tag), FadeIn(leaf_att), run_time=0.35)
        self.add(thick_mist)
        self.play(pull_val.animate.set_value(1.2), run_time=0.75, rate_func=smooth)

        # Needs more balancing pressure: reseal leaf in chamber, reset dial to 0, add inward gas arrows,
        # climb dial smoothly from 0.0 -> 1.2 MPa, and form the bead only when balanced at 1.2 MPa.
        self.at("needs more balancing pressure")
        gas_val.set_value(0.0)
        gdial.update(0)
        in_arrows = build_inward_arrows((-2.35, 0.25, 0), rx=1.12, ry=1.08)
        thick_mist.clear_updaters()
        self.play(FadeOut(thick_mist), FadeOut(leaf_att), FadeIn(chamber), FadeIn(gdial), FadeIn(in_arrows), run_time=0.35)
        self.play(gas_val.animate.set_value(1.2), run_time=1.35, rate_func=smooth)
        bead_high = Dot([chamber.stalk_x, chamber.cut_y + 0.08, 0], radius=0.10, color=BLUE_XYLEM)
        self.play(GrowFromCenter(bead_high), run_time=0.3)
        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        bg = predict_backdrop()
        # Reset dials to 0 and force always_redraw submobjects to refresh before frame 0
        bg.ta.set_value(0.0)
        bg.tb.set_value(0.0)
        bg.da.update(0)
        bg.db.update(0)
        for m in (bg.da, bg.db):
            for sm in m.submobjects:
                sm.update(0)
        self.add(badge, bg)

        self.at("leaf a")
        self.play(bg.ta.animate.set_value(0.3), run_time=3.2, rate_func=smooth)

        self.at("leaf b")
        self.play(bg.tb.animate.set_value(1.2), run_time=3.2, rate_func=smooth)

        self.at("which has lower water potential")
        q = question_card("Which has lower water potential?\nHow many times stronger is its tension?",
                          y=-2.65, size=28, max_w=9.8)
        self.play(FadeIn(q.question), run_time=0.65)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Which has lower water potential?\nHow many times stronger is its tension?"
    CARD = {"y": -2.65, "size": 28, "max_w": 9.8}
    RING_AT = (5.6, -2.65, 0)
    SECONDS = 4.5

    def backdrop(self):
        return predict_backdrop()


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        bg = predict_backdrop()
        self.add(badge, bg)

        # Neutral white outline on Leaf B (NO GREEN here)
        self.at("leaf b")
        b_outline = SurroundingRectangle(bg.pb_box, color=TEXT, stroke_width=5.0, corner_radius=0.18, buff=0.05)
        self.play(Create(b_outline), run_time=0.5)

        # Minus signs attach and readings slide onto the BLUE scale at computed positions
        self.at("with a minus sign")
        sc_x, sc_top, sc_bot = bg.sc_x, bg.sc_top, bg.sc_bot
        def _sy(v):
            return sc_top + (v / 1.5) * (sc_top - sc_bot)

        ya = _sy(-0.3)
        yb = _sy(-1.2)
        dot_a = Dot([sc_x, ya, 0], radius=0.12, color=BLUE_XYLEM, stroke_color=TEXT, stroke_width=2.0)
        lbl_a = M("A: ≈ −0.3 MPa", size=24, color=TEXT).next_to(dot_a, RIGHT, buff=0.18)
        dot_b = Dot([sc_x, yb, 0], radius=0.12, color=BLUE_XYLEM, stroke_color=TEXT, stroke_width=2.0)
        lbl_b = M("B: ≈ −1.2 MPa", size=24, color=TEXT).next_to(dot_b, RIGHT, buff=0.18)

        self.at("leaf a")
        fly_a = Dot(bg.da.val_lbl.get_center(), radius=0.11, color=BLUE_XYLEM)
        self.play(
            bg.da.val_lbl.animate.scale(1.12),
            fly_a.animate(path_arc=-0.45).move_to([sc_x, ya, 0]),
            run_time=1.4, rate_func=smooth,
        )
        self.remove(fly_a)
        self.play(FadeIn(dot_a), FadeIn(lbl_a, shift=RIGHT * 0.2), run_time=0.5)

        self.at("sits lower")
        fly_b = Dot(bg.db.val_lbl.get_center(), radius=0.11, color=BLUE_XYLEM)
        self.play(
            bg.db.val_lbl.animate.scale(1.12),
            fly_b.animate(path_arc=0.45).move_to([sc_x, yb, 0]),
            run_time=1.4, rate_func=smooth,
        )
        self.remove(fly_b)
        self.play(FadeIn(dot_b), FadeIn(lbl_b, shift=RIGHT * 0.2), run_time=0.5)

        # Panels cleanly fade out before calculation appears (zero mid-fade text overlap)
        self.at("divided by")
        calc = M("1.2 ÷ 0.3 = 4", size=44, color=TEXT).move_to([-1.85, -0.15, 0])
        self.play(
            FadeOut(bg.pa_box), FadeOut(bg.pa_lbl), FadeOut(bg.moon), FadeOut(bg.da),
            FadeOut(bg.pb_box), FadeOut(bg.pb_lbl), FadeOut(bg.sun), FadeOut(bg.db),
            FadeOut(b_outline),
            run_time=0.35,
        )
        self.play(FadeIn(calc), run_time=0.45)

        self.at("times the tension")
        ans = T("4× the tension", size=48, color=BLUE_XYLEM, weight=BOLD).move_to([-1.85, -0.15, 0])
        self.play(swap(calc, ans, run_time=0.65))
        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        # Badge starts College and hops to Graduate on "what could fool"
        badge = level_badge(2)
        self.add(badge, scope_tag("schematic"))

        self.at("what could fool")
        badge_hop(self, badge, 3, run_time=0.6)

        # Sentence 1: tense xylem cut underwater -> visible blade, cut gap, broken water column & CORAL embolism
        water_line = Line([-3.8, 0.78, 0], [3.8, 0.78, 0], color=BLUE_XYLEM, stroke_width=3.0)
        water_bg = Rectangle(width=7.6, height=3.65, stroke_width=0, fill_color=BLUE_XYLEM, fill_opacity=0.08).move_to([0, -1.04, 0])
        pipe_xs = (-1.2, 0.0, 1.2)
        cut_y = -0.25
        # Intact tube walls + water column inside
        pipe_walls = VGroup(*[
            Rectangle(width=0.58, height=3.10, stroke_color=BLUE_XYLEM, stroke_width=3.5,
                      fill_color="#121822", fill_opacity=0.88).move_to([x, -0.92, 0])
            for x in pipe_xs
        ])
        water_cols = VGroup(*[
            Rectangle(width=0.46, height=2.98, stroke_width=0,
                      fill_color=BLUE_XYLEM, fill_opacity=0.52).move_to([x, -0.92, 0])
            for x in pipe_xs
        ])
        # Horizontal razor blade that slices across all three tubes
        blade_bar = Rectangle(width=0.95, height=0.14, stroke_color=TEXT, stroke_width=2.5,
                              fill_color=SILVER, fill_opacity=0.95).move_to([-2.55, cut_y, 0])
        self.play(FadeIn(water_bg), FadeIn(water_line), FadeIn(pipe_walls), FadeIn(water_cols), run_time=0.45)

        self.at("cutting tense xylem")
        # Slide blade across all 3 tubes and leave a crisp dark cut gap across each wall
        self.play(FadeIn(blade_bar), run_time=0.18)
        self.play(blade_bar.animate.move_to([2.55, cut_y, 0]), run_time=0.75, rate_func=smooth)
        cut_gap = Rectangle(width=3.20, height=0.16, stroke_width=0, fill_color=BG, fill_opacity=0.98).move_to([0.0, cut_y, 0])
        cut_marks = VGroup(*[
            Line([x - 0.31, cut_y, 0], [x + 0.31, cut_y, 0], color=TEXT, stroke_width=2.0)
            for x in pipe_xs
        ])
        self.play(FadeIn(cut_gap), FadeIn(cut_marks), FadeOut(blade_bar), run_time=0.25)

        self.at("embolisms")
        # Break the water column inside each tube and expand CORAL air bubbles from the cut gap downward
        gap_heights = ValueTracker(0.08)

        def _broken_tubes():
            h = gap_heights.get_value()
            grp = VGroup()
            for x in pipe_xs:
                # Upper water stub above cut
                up_col = Rectangle(width=0.46, height=0.72, stroke_width=0,
                                   fill_color=BLUE_XYLEM, fill_opacity=0.58).move_to([x, cut_y + 0.44, 0])
                # Lower retracted water stub below expanding gas bubble
                bot_y = -2.41
                bubble_top = cut_y - 0.08
                bubble_bot = bubble_top - h
                lo_h = max(0.18, bubble_bot - bot_y)
                lo_col = Rectangle(width=0.46, height=lo_h, stroke_width=0,
                                   fill_color=BLUE_XYLEM, fill_opacity=0.58).move_to([x, bot_y + lo_h / 2, 0])
                # Expanding coral gas bubble blocking the lumen
                bub = RoundedRectangle(corner_radius=0.18, width=0.46, height=max(0.16, h),
                                       stroke_color=TEXT, stroke_width=2.4,
                                       fill_color=CORAL, fill_opacity=0.94).move_to([x, (bubble_top + bubble_bot) / 2, 0])
                grp.add(up_col, lo_col, bub)
            return grp

        broken_live = always_redraw(_broken_tubes)
        em_lbl = T("embolism", size=26, color=CORAL, weight=BOLD).move_to([0.0, -2.85, 0])
        self.remove(water_cols)
        self.add(broken_live)
        self.play(gap_heights.animate.set_value(0.95), FadeIn(em_lbl), run_time=1.35, rate_func=smooth)
        # Continue slowly blocking the tube during "gas bubbles that block tubes"
        self.at("gas bubbles")
        block_lbl = T("air blocks tube", size=24, color=TEXT).next_to(pipe_walls[2], RIGHT, buff=0.25).shift(DOWN * 0.35)
        self.play(gap_heights.animate.set_value(1.42), FadeIn(block_lbl), run_time=1.45, rate_func=smooth)

        # Sentence 2: X-ray scan cross-section before and after cutting
        self.at("ray scans")
        self.play(
            FadeOut(water_bg), FadeOut(water_line), FadeOut(pipe_walls), FadeOut(broken_live),
            FadeOut(cut_gap), FadeOut(cut_marks), FadeOut(em_lbl), FadeOut(block_lbl),
            run_time=0.35,
        )

        xs_pre = build_cross_section(center=(0.0, -0.25, 0), radius=1.32, air_indices=(2, 9), added_indices=(), show_legend=True)
        xray_arc = Arc(radius=1.82, start_angle=-PI / 3, angle=2 * PI / 3, arc_center=[0.0, -0.25, 0],
                       stroke_color=TEXT, stroke_width=5.0)
        xs_title = T("before cut", size=26, color=TEXT, weight=BOLD).move_to([0.0, 2.08, 0])
        self.play(FadeIn(xs_pre), FadeIn(xs_title), Create(xray_arc), run_time=0.8)

        self.at("after cutting")
        xs_post = build_cross_section(center=(0.0, -0.25, 0), radius=1.32, air_indices=(2, 9),
                                      added_indices=(0, 3, 6, 7, 10, 13), show_legend=False)
        xs_title2 = T("after cut: added", size=26, color=TEXT, weight=BOLD).move_to([0.0, 2.08, 0])
        self.play(FadeOut(xs_pre.outer), FadeOut(xs_pre.circles), run_time=0.25)
        self.play(
            FadeIn(xs_post),
            swap(xs_title, xs_title2, run_time=0.45),
            Rotate(xray_arc, angle=PI, about_point=[0.0, -0.25, 0]),
            run_time=0.85,
        )

        # Sentence 3: GREEN-tagged control stem — qualitative tension dial (no invented numbers)
        # + full sequence: scan -> rehydrate/relax -> rescan -> cut -> post-cut rescan
        self.at("control")
        self.play(FadeOut(xs_post), FadeOut(xs_pre.legend), FadeOut(xs_title2), FadeOut(xray_arc), run_time=0.3)
        ctrl_tag = boxed_label("control", GREEN_CTRL, size=26).move_to([-0.6, 2.05, 0])
        ct = ValueTracker(0.85)  # qualitative needle only, 0=relaxed .. 1=tense
        cdial_raw = build_gas_dial(ct, center=(3.35, -0.25, 0), radius=0.88, max_val=1.0,
                                   fmt="", color=GREEN_CTRL)
        # Keep only arc track, fill arc, needle, and hub — no numeric text
        cdial_clean = VGroup(cdial_raw[0], cdial_raw[1], cdial_raw[2], cdial_raw[3])
        cdial_lbl = T("tension", size=24, color=GREEN_CTRL, weight=BOLD).move_to([3.35, -0.82, 0])
        xs_ctrl = build_cross_section(center=(-0.6, -0.25, 0), radius=1.22, air_indices=(2, 9), added_indices=(), show_legend=False)
        ctrl_arc = Arc(radius=1.62, start_angle=-PI / 3, angle=2 * PI / 3, arc_center=[-0.6, -0.25, 0],
                       stroke_color=TEXT, stroke_width=4.5)
        step_lbl = T("scan", size=24, color=TEXT).move_to([-0.6, -2.25, 0])
        self.play(FadeIn(ctrl_tag), FadeIn(xs_ctrl), FadeIn(cdial_clean), FadeIn(cdial_lbl), Create(ctrl_arc), FadeIn(step_lbl), run_time=0.45)

        self.at("rehydrate")
        step_reh = T("relaxed — rescan", size=24, color=BLUE_XYLEM).move_to([-0.6, -2.25, 0])
        self.play(
            ct.animate.set_value(0.10),
            swap(step_lbl, step_reh, run_time=0.45),
            Rotate(ctrl_arc, angle=PI, about_point=[-0.6, -0.25, 0]),
            run_time=1.05, rate_func=smooth,
        )

        self.at("then repeat")
        # Brief cut flash + post-cut rescan revealing only 2 newly added coral outlines
        cut_flash = Line([-2.05, -0.25, 0], [0.85, -0.25, 0], color=SILVER, stroke_width=5.0)
        xs_ctrl_post = build_cross_section(center=(-0.6, -0.25, 0), radius=1.22, air_indices=(2, 9),
                                           added_indices=(4, 11), show_legend=False)
        step_post = T("cut & rescan", size=24, color=TEXT).move_to([-0.6, -2.25, 0])
        self.play(Create(cut_flash), run_time=0.25)
        self.play(
            FadeOut(cut_flash),
            FadeOut(xs_ctrl), FadeIn(xs_ctrl_post),
            swap(step_reh, step_post, run_time=0.35),
            Rotate(ctrl_arc, angle=PI, about_point=[-0.6, -0.25, 0]),
            run_time=0.75,
        )

        # Sentence 4: side-by-side added-embolism tallies
        self.at("fewer added")
        self.play(
            FadeOut(ctrl_tag), FadeOut(xs_ctrl_post), FadeOut(ctrl_arc),
            FadeOut(cdial_clean), FadeOut(cdial_lbl), FadeOut(step_post),
            run_time=0.28,
        )
        tense_xs = build_cross_section(center=(-2.35, -0.25, 0), radius=1.18, air_indices=(2, 9),
                                       added_indices=(0, 3, 6, 7, 10, 13), show_legend=False)
        t_lbl = T("tense cut", size=26, color=TEXT, weight=BOLD).next_to(tense_xs, UP, buff=0.22)
        ctrl_xs = build_cross_section(center=(2.35, -0.25, 0), radius=1.18, air_indices=(2, 9),
                                      added_indices=(4, 11), show_legend=False)
        c_lbl = T("control", size=26, color=GREEN_CTRL, weight=BOLD).next_to(ctrl_xs, UP, buff=0.22)
        self.play(FadeIn(tense_xs), FadeIn(t_lbl), FadeIn(ctrl_xs), FadeIn(c_lbl), run_time=0.5)

        self.at("similar counts")
        hyp_xs = build_cross_section(center=(2.35, -0.25, 0), radius=1.18, air_indices=(2, 9),
                                     added_indices=(0, 3, 6, 10, 13), show_legend=False)
        hyp_lbl = T("hypothetical", size=26, color=CORAL, weight=BOLD).next_to(hyp_xs, UP, buff=0.22)
        self.play(
            FadeOut(ctrl_xs), FadeIn(hyp_xs),
            swap(c_lbl, hyp_lbl, run_time=0.4),
            run_time=0.55,
        )
        self.finish()


class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge, scope_tag("schematic"))

        # Narrow AMBER root phloem tube + wider neighboring cell (NO CORAL in this scene)
        ph_tube = Rectangle(width=0.88, height=4.4, stroke_color=AMBER, stroke_width=4.0,
                            fill_color=AMBER, fill_opacity=0.22).move_to([-2.75, -0.35, 0])
        ph_lbl = T("root phloem", size=24, color=AMBER, weight=BOLD).next_to(ph_tube, UP, buff=0.18)
        pp = _make_stream_dots([-2.75], -2.35, 1.65, 5, -1, AMBER, speed=0.14, radius=0.055, seed=25)

        nbr = Rectangle(width=1.65, height=3.15, stroke_color=TEXT, stroke_width=3.2,
                        fill_color="#1D2433", fill_opacity=0.92).move_to([-1.15, -0.75, 0])
        nbr_lbl = T("neighboring cell", size=24, color=TEXT).next_to(nbr, DOWN, buff=0.20)

        # Glass probe entering the neighboring cell (NOT the phloem tube)
        tip = Polygon([-1.0, -0.65, 0], [0.05, -0.45, 0], [1.25, -0.45, 0], [1.25, -0.85, 0], [0.05, -0.85, 0],
                      stroke_color=TEXT, stroke_width=3.0, fill_color="#1D2636", fill_opacity=0.75)
        oil = Rectangle(width=0.72, height=0.32, stroke_width=0, fill_color=SILVER, fill_opacity=0.92).move_to([0.82, -0.65, 0])
        probe_grp = VGroup(tip, oil)

        self.add(ph_tube, ph_lbl, pp, nbr, nbr_lbl)

        self.at("neighboring cells")
        self.play(FadeIn(probe_grp, shift=LEFT * 0.35), run_time=0.65)

        # Schematic leaf-to-root pressure-drop bar
        bx = 3.55
        leaf_y = 1.75
        meas_y = -1.65
        leaf_dot = Line([bx - 0.55, leaf_y, 0], [bx + 0.55, leaf_y, 0], color=AMBER, stroke_width=5.0)
        leaf_lbl = T("leaf phloem", size=22, color=AMBER).next_to(leaf_dot, UP, buff=0.14)
        meas_line = Line([bx - 0.55, meas_y, 0], [bx + 0.55, meas_y, 0], color=TEXT, stroke_width=4.5)
        meas_lbl = T("measured", size=22, color=TEXT).next_to(meas_line, DOWN, buff=0.22)

        root_y = ValueTracker(meas_y)

        def _drop_bar():
            ry = root_y.get_value()
            bar = Line([bx, leaf_y, 0], [bx, ry, 0], color=AMBER, stroke_width=14.0, stroke_opacity=0.65)
            dashed = DashedLine([bx - 0.65, ry, 0], [bx + 0.65, ry, 0], color=TEXT, stroke_width=4.0, dash_length=0.12)
            q_lbl = T("root phloem?", size=22, color=TEXT).next_to(dashed, RIGHT, buff=0.20)
            return VGroup(bar, dashed, q_lbl)

        live_drop = always_redraw(_drop_bar)
        self.play(FadeIn(leaf_dot), FadeIn(leaf_lbl), FadeIn(meas_line), FadeIn(meas_lbl), run_time=0.5)
        self.add(live_drop)

        self.at("may be higher")
        self.play(root_y.animate.set_value(-0.25), run_time=1.8, rate_func=smooth)
        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge, scope_tag("schematic"))

        # Show first object right away (no empty frame before "pressure flow"!)
        tube = Rectangle(width=1.25, height=4.0, stroke_color=AMBER, stroke_width=3.8,
                         fill_color=AMBER, fill_opacity=0.22).move_to([-0.2, -0.15, 0])
        pp = _make_stream_dots([-0.2], -1.95, 1.65, 6, -1, AMBER, speed=0.24, radius=0.06, seed=31)
        pr_tip = Polygon([0.05, -0.15, 0], [1.05, 0.06, 0], [2.15, 0.06, 0], [2.15, -0.36, 0], [1.05, -0.36, 0],
                         stroke_color=TEXT, stroke_width=2.8, fill_color="#1D2636", fill_opacity=0.8)
        pr_oil = Rectangle(width=0.68, height=0.30, stroke_width=0, fill_color=SILVER, fill_opacity=0.92).move_to([1.75, -0.15, 0])
        lbl1 = T("pressure-flow tests", size=30, color=AMBER, weight=BOLD).move_to([0.0, -2.65, 0])
        g1 = VGroup(tube, pr_tip, pr_oil, lbl1)
        self.play(FadeIn(tube), run_time=0.45)
        self.add(pp)

        self.at("pressure flow")
        self.play(FadeIn(pr_tip), FadeIn(pr_oil), FadeIn(lbl1), run_time=0.45)

        # Clause 2: embolism counts
        self.at("embolism counts")
        pp.clear_updaters()
        self.play(FadeOut(g1), FadeOut(pp), run_time=0.25)
        xs = build_cross_section(center=(0.0, -0.05, 0), radius=1.42, air_indices=(2, 7, 9, 13), added_indices=(), show_legend=True)
        arc = Arc(radius=1.95, start_angle=-PI / 3, angle=2 * PI / 3, arc_center=[0.0, -0.05, 0], stroke_color=TEXT, stroke_width=4.5)
        lbl2 = T("embolism counts", size=30, color=CORAL, weight=BOLD).move_to([0.0, -2.75, 0])
        self.play(FadeIn(xs), Create(arc), FadeIn(lbl2), run_time=0.5)
        self.play(Rotate(arc, angle=PI, about_point=[0.0, -0.05, 0]), run_time=0.75)

        # Clause 3: phloem sap
        self.at("nearly pure")
        self.play(FadeOut(xs), FadeOut(arc), FadeOut(lbl2), run_time=0.25)
        ft1 = Line([-1.65, 0.32, 0], [0.55, 0.32, 0], color=TEXT, stroke_width=3.5)
        ft2 = Line([-1.65, 0.14, 0], [0.55, 0.14, 0], color=TEXT, stroke_width=3.5)
        drip = Dot([0.72, 0.23, 0], radius=0.14, color=AMBER)
        drip._p = 0.0
        def _d(mob, dt):
            mob._p = (mob._p + 0.55 * dt) % 1.0
            mob.move_to([0.72, 0.23 - mob._p * 1.15, 0])
        drip.add_updater(_d)
        lbl3 = T("phloem sap", size=30, color=AMBER, weight=BOLD).move_to([0.0, -2.35, 0])
        self.play(FadeIn(ft1), FadeIn(ft2), FadeIn(lbl3), run_time=0.45)
        self.add(drip)
        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        # Full HopLadder at frame left (here=3), carried stem at right
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3, x=-5.6, y_bottom=-2.78, spacing=1.54, text_w=6.2,
            hex_h=0.72, level_size=22, title_size=24, note_size=22,
        )
        stem = build_stem(center=(3.9, -0.15, 0), height=5.4, width=1.42, with_particles=True, with_mist=True, seed=7)
        self.add(lad, stem, scope_tag("schematic"))

        # Exact single-word cues from TASK.md; natural line breaks keep every letter >= 24 pt
        self.at("a", lead=0.0)
        self.play(FadeIn(lad.fill(0, "Balance hidden pull and push")), run_time=0.45)

        self.at("gas", lead=0.1)
        self.play(FadeIn(lad.fill(1, "Chamber for xylem,\nprobes for phloem")), run_time=0.45)

        self.at("xylem", lead=0.1)
        self.play(FadeIn(lad.fill(2, "Minus gas pressure\nestimates water potential")), run_time=0.45)

        self.at("and", lead=0.1)
        self.play(FadeIn(lad.fill(3, "Check cutting damage\nand probe limits")), run_time=0.45)
        self.finish()


class S14End(EndCard):
    LINE = "A balancing gas pressure estimates xylem pull,\nand a tiny probe measures phloem push."
