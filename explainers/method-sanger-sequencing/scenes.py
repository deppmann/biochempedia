"""Sanger Sequencing, From Stopped Copies to Limits — Ladder Film (method-sanger-sequencing-ladder).

COLOUR MAP (one colour per concept, kept across every scene):
  WORKBENCH_BG    = #29303C   dark-slate workbench ground
  TEMPLATE_FILL   = #1B2330   original DNA strand tile fill (dark slate)
  TEMPLATE_BORDER = #3FB8C0   TEAL: original DNA strand (template) border
  BLOOD_CRIMSON   = #A8263A   crimson blood drop / corner 'blood sample' tag
  PRIMER_ORANGE   = #F28C38   short primer bar
  ENZYME_PURPLE   = #9B72CF   copying enzyme block
  ORDINARY_WHITE  = #EDF0F5   pale white ordinary copy tiles (dNTPs), dark ink
  BASE_A          = #4CD964   bright GREEN: base A dye / peak (only for A)
  BASE_C          = #4EA8FF   bright BLUE:  base C dye / peak (only for C)
  BASE_G          = #F2C94C   bright GOLD:  base G dye / peak (only for G)
  BASE_T          = #FF6B6B   bright CORAL: base T dye / peak (only for T)
  GOLD            = #D4A843   level badge active rung & level name
  TEXT            = #E8EAF0   primary labels, arrows, white checks / crosses
  GEL_FRAME       = #6B7B94   gel-filled tube outline and faint mesh

WORLD CARRIED SCENE TO SCENE:
  A dark-slate workbench (#29303C) with a generic blood drop / corner 'blood sample' tag,
  dark-slate TEAL-bordered template DNA tiles, pale ordinary copy tiles, base-colored
  stopped ends (A=GREEN, C=BLUE, G=GOLD, T=CORAL), a gel-filled tube, and computed
  Gaussian dye-signal traces. A mini HopLadder LEVEL BADGE sits at top-left
  (x -6.3..-3.6, y 1.7..3.5) on every spoken scene; top-right stays clear for the Hex mark.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
  s00_g7_hook       Zoom circle expands from blood drop to drifting '?' DNA tile ribbon;
                    one tile flips to a letter and back; magnifying ring sweeps left->right.
  s02_g7_analogy    Printer slot feeds 4 pale copy strips (lengths 1..4) in jumbled order;
                    strips slide into a 1->4 staircase; colored ends light up to stamp A C G T.
  s03_hs_stoppers   Stack of identical DNA strands zooms to one strand; primer & enzyme dock;
                    notched pale tiles click in (with A-T/G-C inset); flat-back stopper tile
                    clicks in, missing notch flashes, next tile bounces off, enzyme drifts away.
  s04_hs_sort       Four strands extend in parallel to 1..4 tiles; ends glow in dye colors;
                    copies move into gel-filled tube and migrate at v = v0 / (1 + k * length).
  s05_hs_uses       Three small labeled schematic objects pop in one per spoken clause:
                    clinical report clip, plasmid + microtube, sample vial with species tag.
  s06_col_readout   Copies cross the detector light beam and flash their dye; Gaussian peaks
                    draw live via ValueTracker; shortest copies enlarge; 5'->3' bar extends.
  s07_col_predict   Opposite-direction template row enters; zooms to 3 clear peaks A, C, G
                    over 5'->3' arrow with empty 3'->5' template slots, pairing key & question.
  s09_col_answer    Question card fills 5'-CGT-3'; A,C,G drop into new strand bar above peaks;
                    template fills T,G,C in place; reading cursor sweeps 5'->3' (right->left).
  s10_grad_controls Sample trace slides left; control 1 (baseline -> contamination peaks -> X),
                    clears; control 2 (expected peaks -> jumbled fail -> X); sample dims/tagged.
  s11_grad_limits   Computed wide trace: messy start bracket, crisp ~800-1,000 bracket, fading
                    tail; clears to genome bar with 2 identical repeats; short read tests both.
  s12_grad_enabled  Three small labeled objects pop in one per clause: overlapping-read genome
                    bar, aligned DNA strips with difference tick, small genetic-testing tube.
  s13_close         Corner badge grows into full HopLadder (here=3); 4 rung titles fill on
                    cues; stopped copies pair onto template slots; cursor reads from 5' end.
"""
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ COLOUR MAP
WORKBENCH_BG = "#29303C"
TEMPLATE_FILL = "#1B2330"
TEMPLATE_BORDER = TEAL          # #3FB8C0
BLOOD_CRIMSON = "#A8263A"
PRIMER_ORANGE = "#F28C38"
ENZYME_PURPLE = "#9B72CF"
ORDINARY_WHITE = "#EDF0F5"
DARK_INK = "#18202B"
GEL_FRAME = "#6B7B94"

BASE_A = "#4CD964"   # GREEN
BASE_C = "#4EA8FF"   # BLUE
BASE_G = "#F2C94C"   # GOLD
BASE_T = "#FF6B6B"   # CORAL
BASE_COLORS = {"A": BASE_A, "C": BASE_C, "G": BASE_G, "T": BASE_T}
COMPLEMENT = {"A": "T", "T": "A", "C": "G", "G": "C"}

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ SHARED HELPERS
def workbench():
    """Dark-slate ground filling the entire frame behind all objects."""
    r = Rectangle(
        width=config.frame_width + 0.6,
        height=config.frame_height + 0.6,
        fill_color=WORKBENCH_BG,
        fill_opacity=1.0,
        stroke_width=0,
    )
    r.set_z_index(-20)
    r.layout_ok = True
    return r


def level_badge(level_index):
    """Mini HopLadder corner badge inside x -6.3..-3.6, y 1.7..3.5.

    Four rungs, simplest at the bottom (0=Grade 7 .. 3=Graduate).
    Current rung laid in GOLD with Hex standing on it, level name to the right in GOLD bold.
    """
    x_c = -6.02
    half = 0.19
    y_bot = 1.92
    sp = 0.42
    top = y_bot + 3 * sp
    rails = VGroup(*[
        Line([x_c + s * half, y_bot - 0.12, 0], [x_c + s * half, top + 0.25, 0],
             color=TEXT, stroke_width=2.6)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x_c - half, y_bot + i * sp, 0], [x_c + half, y_bot + i * sp, 0],
             color=TEXT, stroke_width=3.6)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold_rung = Line(
        [x_c - half * 0.85, y_bot + level_index * sp, 0],
        [x_c + half * 0.85, y_bot + level_index * sp, 0],
        color=GOLD, stroke_width=4.2,
    )
    gold_rung.layout_ok = True

    hx = hex_mascot(0.36)
    hx.move_to([x_c, y_bot + level_index * sp + hx.height / 2 + 0.02, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    if label.width > 2.02:
        label.scale(2.02 / label.width)
    label.move_to([x_c + half + 0.18, y_bot + level_index * sp + 0.02, 0], aligned_edge=LEFT)
    label.layout_ok = True

    g = VGroup(rails, rungs, gold_rung, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold_rung = gold_rung
    g.hx = hx
    g.label = label
    g.x_c = x_c
    g.y_bot = y_bot
    g.sp = sp
    g.half = half
    g.level_index = level_index
    g.set_z_index(15)
    return g


def badge_hop(scene, badge, new_index, run_time=0.6):
    """Animate Hex hopping up one rung, gold moving, level name swapping, brief pop."""
    old_label = badge.label
    new_y = badge.y_bot + new_index * badge.sp
    new_hex_pos = np.array([badge.x_c, new_y + badge.hx.height / 2 + 0.02, 0])
    new_label = T(LEVEL_NAMES[new_index], size=32, color=GOLD, weight=BOLD)
    if new_label.width > 2.02:
        new_label.scale(2.02 / new_label.width)
    new_label.move_to([badge.x_c + badge.half + 0.18, new_y + 0.02, 0], aligned_edge=LEFT)
    new_label.layout_ok = True

    scene.play(
        badge.hx.animate(path_arc=-0.9).move_to(new_hex_pos),
        badge.gold_rung.animate.move_to([badge.x_c, new_y, 0]),
        FadeOut(old_label, run_time=run_time * 0.4),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = new_index
    anchor = badge.get_corner(UL)
    scene.play(
        FadeIn(new_label, run_time=0.22),
        badge.animate.scale(1.18, about_point=anchor),
        run_time=0.24,
        rate_func=smooth,
    )
    scene.play(badge.animate.scale(1.0 / 1.18, about_point=anchor), run_time=0.22, rate_func=smooth)


def blood_drop(height=1.1):
    """Generic crimson drop of blood (no patient/disease label)."""
    pts = [
        np.array([0, 0.55, 0]),
        np.array([0.36, -0.05, 0]),
        np.array([0.28, -0.45, 0]),
        np.array([0, -0.58, 0]),
        np.array([-0.28, -0.45, 0]),
        np.array([-0.36, -0.05, 0]),
    ]
    d = Polygon(*pts, color=BLOOD_CRIMSON, stroke_width=2.5, fill_color=BLOOD_CRIMSON, fill_opacity=0.95)
    d.round_corners(0.28)
    d.set_height(height)
    return d


def blood_sample_tag():
    """Small corner tag carrying the crimson drop from s00."""
    drop = blood_drop(0.46)
    txt = T("blood sample", size=24, color=TEXT, weight=BOLD)
    row = VGroup(drop, txt).arrange(RIGHT, buff=0.14)
    box = RoundedRectangle(
        corner_radius=0.12,
        width=row.width + 0.30,
        height=row.height + 0.20,
        stroke_color=BLOOD_CRIMSON,
        stroke_width=2.5,
        fill_color=TEMPLATE_FILL,
        fill_opacity=0.95,
    )
    g = VGroup(box, row.move_to(box))
    g.move_to([-4.9, -3.05, 0])
    g.layout_ok = True
    return g


def template_tile(letter="?", w=0.72, h=0.72, font_size=30):
    """Dark slate tile with bright TEAL border representing one template DNA base."""
    rect = RoundedRectangle(
        corner_radius=0.08, width=w, height=h,
        fill_color=TEMPLATE_FILL, fill_opacity=1.0,
        stroke_color=TEMPLATE_BORDER, stroke_width=3.2,
    )
    lab = T(letter, size=font_size, color=TEXT, font=MONO, weight=BOLD).move_to(rect)
    g = VGroup(rect, lab)
    g.box = rect
    g.lab = lab
    g.letter = letter
    return g


def copy_tile(letter, w=0.72, h=0.72, stopped=False, font_size=30):
    """Pale white ordinary copy tile, or saturated base-colored stopped end tile."""
    if stopped:
        fill = BASE_COLORS[letter]
        stroke = TEXT
        txt_col = DARK_INK
    else:
        fill = ORDINARY_WHITE
        stroke = "#C6CDD8"
        txt_col = DARK_INK
    rect = RoundedRectangle(
        corner_radius=0.08, width=w, height=h,
        fill_color=fill, fill_opacity=1.0,
        stroke_color=stroke, stroke_width=2.6 if not stopped else 3.2,
    )
    lab = T(letter, size=font_size, color=txt_col, font=MONO, weight=BOLD).move_to(rect)
    g = VGroup(rect, lab)
    g.box = rect
    g.lab = lab
    g.letter = letter
    g.stopped = stopped
    return g


def notched_tile(letter, w=0.80, h=0.74, stopper=False, font_size=30):
    """Puzzle-like copy tile: front tab on left, back notch on right (or flat back if stopper)."""
    hw, hh = w / 2, h / 2
    tab = 0.13
    nh = 0.17
    if stopper:
        pts = [
            [-hw, hh, 0], [hw, hh, 0],
            [hw, -hh, 0],
            [-hw, -hh, 0],
            [-hw, -nh, 0], [-hw - tab, -nh * 0.72, 0],
            [-hw - tab, nh * 0.72, 0], [-hw, nh, 0],
        ]
        fill = BASE_COLORS[letter]
        stroke = TEXT
    else:
        pts = [
            [-hw, hh, 0], [hw, hh, 0],
            [hw, nh, 0], [hw - tab, nh * 0.72, 0],
            [hw - tab, -nh * 0.72, 0], [hw, -nh, 0],
            [hw, -hh, 0],
            [-hw, -hh, 0],
            [-hw, -nh, 0], [-hw - tab, -nh * 0.72, 0],
            [-hw - tab, nh * 0.72, 0], [-hw, nh, 0],
        ]
        fill = ORDINARY_WHITE
        stroke = "#C0C8D4"
    poly = Polygon(*pts, fill_color=fill, fill_opacity=1.0, stroke_color=stroke, stroke_width=2.8)
    lab = T(letter, size=font_size, color=DARK_INK, font=MONO, weight=BOLD).move_to([0.0, 0.0, 0])
    g = VGroup(poly, lab)
    g.body = poly
    g.lab = lab
    g.letter = letter
    g.stopper = stopper
    return g


def primer_bar(w=1.18, h=0.66, label_text=None):
    """ORANGE short primer bar."""
    rect = RoundedRectangle(
        corner_radius=0.08, width=w, height=h,
        fill_color=PRIMER_ORANGE, fill_opacity=1.0,
        stroke_color=TEXT, stroke_width=2.5,
    )
    g = VGroup(rect)
    if label_text:
        t = T(label_text, size=24, color=DARK_INK, weight=BOLD).move_to(rect)
        g.add(t)
    g.box = rect
    return g


def copy_strip(letters, tile_w=0.68, tile_h=0.64, gap=0.06, include_primer=False, primer_w=0.95, font_size=26):
    """Build a horizontal strip of pale tiles ending in one colored stopper tile."""
    parts = VGroup()
    if include_primer:
        parts.add(primer_bar(w=primer_w, h=tile_h))
    for i, ch in enumerate(letters):
        stopped = (i == len(letters) - 1)
        parts.add(copy_tile(ch, w=tile_w, h=tile_h, stopped=stopped, font_size=font_size))
    parts.arrange(RIGHT, buff=gap)
    return parts


def gel_tube(x0=-4.6, x1=4.8, y=0.0, h=2.5, n_mesh=16):
    """Horizontal schematic gel-filled tube with faint uniform polymer mesh (always behind copies)."""
    outer = RoundedRectangle(
        corner_radius=0.18, width=x1 - x0, height=h,
        stroke_color=GEL_FRAME, stroke_width=3.5,
        fill_color="#1D2633", fill_opacity=0.88,
    ).move_to([(x0 + x1) / 2, y, 0])
    mesh = VGroup()
    for i in range(1, n_mesh):
        xm = x0 + (x1 - x0) * i / n_mesh
        mesh.add(Line([xm, y - h / 2 + 0.08, 0], [xm, y + h / 2 - 0.08, 0],
                      stroke_color=GEL_FRAME, stroke_width=1.2, stroke_opacity=0.26))
    for j in range(1, 5):
        ym = y - h / 2 + h * j / 5
        mesh.add(Line([x0 + 0.12, ym, 0], [x1 - 0.12, ym, 0],
                      stroke_color=GEL_FRAME, stroke_width=1.2, stroke_opacity=0.24))
    mesh.layout_ok = True
    outer.layout_ok = True
    g = VGroup(outer, mesh)
    g.outer = outer
    g.set_z_index(-5)
    return g


def white_check(size=0.42):
    """Crisp white checkmark (no GREEN/RED checks)."""
    p = VMobject(stroke_color=TEXT, stroke_width=5.5, fill_opacity=0)
    p.set_points_as_corners([
        [-size * 0.45, 0.0, 0],
        [-size * 0.10, -size * 0.35, 0],
        [size * 0.48, size * 0.38, 0],
    ])
    p.set_cap_style(CapStyleType.ROUND)
    return p


def white_cross(size=0.38):
    """Crisp white X mark (no GREEN/RED marks)."""
    l1 = Line([-size / 2, -size / 2, 0], [size / 2, size / 2, 0], color=TEXT, stroke_width=5.5)
    l2 = Line([-size / 2, size / 2, 0], [size / 2, -size / 2, 0], color=TEXT, stroke_width=5.5)
    l1.set_cap_style(CapStyleType.ROUND)
    l2.set_cap_style(CapStyleType.ROUND)
    return VGroup(l1, l2)


def make_bracket_u(x0, x1, y, height=0.26, color=TEXT):
    """Crisp horizontal bracket above a span."""
    p = VMobject(stroke_color=color, stroke_width=3.2, fill_opacity=0)
    p.set_points_as_corners([
        [x0, y - height, 0],
        [x0, y, 0],
        [x1, y, 0],
        [x1, y - height, 0],
    ])
    p.layout_ok = True
    return p


def build_predict_picture():
    """Shared picture for s07_col_predict, s08_pause, and s09_col_answer."""
    wb = workbench()

    xs_peaks = [1.5, 3.0, 4.5]
    peak_defs = [
        ("A", 1.5, 0.86, 0.28, BASE_A),
        ("C", 3.0, 0.72, 0.28, BASE_C),
        ("G", 4.5, 0.82, 0.28, BASE_G),
    ]
    # Plot neatly in the middle-lower lane, leaving a clean row above for 5'-ACG-3'
    P = Plot(
        box=(-3.1, 4.9, -1.68, -0.02),
        xr=(0.5, 5.5), yr=(0.0, 1.05),
        xticks=(), yticks=(),
        ylabel="dye signal",
        color=TEXT, size=22, label_size=24, stroke=3,
    )
    curves = VGroup()
    peak_labels = VGroup()
    for ch, cx, chh, cs, col in peak_defs:
        fn = lambda x, cx=cx, chh=chh, cs=cs: chh * np.exp(-0.5 * ((x - cx) / cs) ** 2)
        c = P.curve(fn, x0=cx - 0.9, x1=cx + 0.9, color=col, width=7, n=90)
        curves.add(c)
        lbl = T(ch, size=32, color=col, font=MONO, weight=BOLD).move_to(P.pt(cx, chh) + UP * 0.36)
        peak_labels.add(lbl)

    slot_positions = [P.pt(cx, 0)[0] for cx in xs_peaks]
    tpl_y = 2.08
    tpl_slots = VGroup()
    for sx in slot_positions:
        r = RoundedRectangle(
            corner_radius=0.08, width=0.90, height=0.76,
            fill_color=TEMPLATE_FILL, fill_opacity=1.0,
            stroke_color=TEMPLATE_BORDER, stroke_width=3.2,
        ).move_to([sx, tpl_y, 0])
        q = T("?", size=30, color=TEXT, font=MONO, weight=BOLD).move_to(r)
        g = VGroup(r, q)
        g.box = r
        g.lab = q
        tpl_slots.add(g)

    tpl_3p = M("3'", size=28, color=TEMPLATE_BORDER).next_to(tpl_slots[0], LEFT, buff=0.20)
    tpl_5p = M("5'", size=28, color=TEMPLATE_BORDER).next_to(tpl_slots[-1], RIGHT, buff=0.20)
    tpl_arrow = Arrow(
        [tpl_slots[-1].get_right()[0] + 0.05, tpl_y + 0.56, 0],
        [tpl_slots[0].get_left()[0] - 0.05, tpl_y + 0.56, 0],
        buff=0, color=TEMPLATE_BORDER, stroke_width=3.2, max_tip_length_to_length_ratio=0.14,
    )
    tpl_lbl = T("template", size=26, color=TEMPLATE_BORDER, weight=BOLD).next_to(tpl_arrow, UP, buff=0.08)

    # New strand arrow 5' -> 3' beneath peaks (generous gap above question card)
    new_y = -1.98
    new_arrow = Arrow(
        [P.x0 + 0.25, new_y, 0], [P.x1 - 0.25, new_y, 0],
        buff=0, color=ORDINARY_WHITE, stroke_width=3.4, max_tip_length_to_length_ratio=0.08,
    )
    new_lbl = T("new strand: 5' → 3'", size=25, color=ORDINARY_WHITE, weight=BOLD).next_to(new_arrow, DOWN, buff=0.10)

    # Pairing key in middle-left column (clear of level badge)
    key_txt = T("A–T, G–C", size=26, color=TEXT, font=MONO, weight=BOLD)
    key_box = RoundedRectangle(
        corner_radius=0.12, width=key_txt.width + 0.36, height=key_txt.height + 0.24,
        stroke_color=TEMPLATE_BORDER, stroke_width=2.4,
        fill_color=TEMPLATE_FILL, fill_opacity=0.95,
    )
    pair_key = VGroup(key_box, key_txt.move_to(key_box)).move_to([-5.0, -0.35, 0])

    sc = scope_tag("schematic", size=24, color=TEXT)
    sc.move_to([5.65, -2.55, 0])

    return {
        "wb": wb,
        "plot": P,
        "curves": curves,
        "peak_labels": peak_labels,
        "tpl_slots": tpl_slots,
        "tpl_lbl": tpl_lbl,
        "tpl_3p": tpl_3p,
        "tpl_5p": tpl_5p,
        "tpl_arrow": tpl_arrow,
        "new_arrow": new_arrow,
        "new_lbl": new_lbl,
        "pair_key": pair_key,
        "scope": sc,
        "slot_positions": slot_positions,
        "tpl_y": tpl_y,
        "new_bar_y": 1.02,
    }


def dye_key_corner(pos=(4.75, 3.00, 0)):
    """Compact top-right 4-swatch dye key matching across s04_hs_sort and s06_col_readout."""
    tiles = VGroup()
    for ch in ("A", "C", "G", "T"):
        t = copy_tile(ch, w=0.58, h=0.58, stopped=True, font_size=28)
        t.box.set_stroke(TEXT, width=2.4)
        tiles.add(t)
    tiles.arrange(RIGHT, buff=0.10).move_to(pos)
    tiles.set_z_index(12)
    return tiles


def build_predict_picture_v2():
    """Shared new-strand trace picture for s07_col_predict, s08_pause, and s09_col_answer."""
    wb = workbench()

    # Bold top-center 4-swatch dye key
    dk_chips = VGroup()
    for ch in ("A", "C", "G", "T"):
        t = copy_tile(ch, w=0.78, h=0.66, stopped=True, font_size=30)
        t.box.set_stroke(TEXT, width=2.6)
        dk_chips.add(t)
    dk_chips.arrange(RIGHT, buff=0.20)
    dk_lbl = T("dye key", size=26, color=TEXT, weight=BOLD)
    dye_key = VGroup(dk_lbl, dk_chips).arrange(RIGHT, buff=0.26).move_to([0.65, 2.55, 0])

    # Recessed darker slate trace panel
    plot_box = (-4.2, 4.4, -0.82, 1.48)
    panel = RoundedRectangle(
        corner_radius=0.16,
        width=(plot_box[1] - plot_box[0]) + 0.56,
        height=(plot_box[3] - plot_box[2]) + 0.44,
        fill_color=TEMPLATE_FILL,
        fill_opacity=0.92,
        stroke_color=GEL_FRAME,
        stroke_width=2.2,
    ).move_to([(plot_box[0] + plot_box[1]) / 2, (plot_box[2] + plot_box[3]) / 2, 0])
    panel.set_z_index(-4)
    panel.layout_ok = True

    P = Plot(
        box=plot_box,
        xr=(0.0, 5.4), yr=(0.0, 1.12),
        xticks=(), yticks=(),
        ylabel="dye signal",
        color=TEXT, size=22, label_size=24, stroke=3,
    )
    # Faint horizontal grid lines inside panel
    grid = VGroup()
    for gy in (0.25, 0.50, 0.75, 1.00):
        ln = Line(P.pt(0.0, gy), P.pt(5.4, gy), stroke_color=GEL_FRAME, stroke_width=1.2, stroke_opacity=0.26)
        ln.layout_ok = True
        grid.add(ln)

    # Subtle baseline wiggle (fixed seed)
    rng = np.random.default_rng(23)
    bxs = np.linspace(0.02, 5.38, 120)
    bys = 0.025 + 0.012 * np.sin(bxs * 8.0) + 0.010 * rng.uniform(-1, 1, len(bxs))
    baseline = VMobject(stroke_color=GEL_FRAME, stroke_width=2.2, stroke_opacity=0.75, fill_opacity=0)
    baseline.set_points_as_corners([P.pt(x, max(0.008, y)) for x, y in zip(bxs, bys)])
    baseline.layout_ok = True

    peak_defs = [
        ("C", 1.2, 0.80, 0.28, BASE_C),
        ("G", 2.7, 0.94, 0.28, BASE_G),
        ("T", 4.2, 0.74, 0.28, BASE_T),
    ]
    curves = VGroup()
    peak_labels = VGroup()
    for ch, cx, chh, cs, col in peak_defs:
        fn = lambda x, cx=cx, chh=chh, cs=cs: 0.02 + chh * np.exp(-0.5 * ((x - cx) / cs) ** 2)
        c = P.curve(fn, x0=cx - 0.95, x1=cx + 0.95, color=col, width=7, n=90)
        curves.add(c)
        lbl = T(ch, size=34, color=col, font=MONO, weight=BOLD).move_to(P.pt(cx, chh) + UP * 0.34)
        peak_labels.add(lbl)

    slot_xs = [P.pt(cx, 0)[0] for _, cx, _, _, _ in peak_defs]

    # X-axis arrow left to right
    ax_y = -1.26
    x_arrow = Arrow([plot_box[0] + 0.15, ax_y, 0], [plot_box[1] - 0.15, ax_y, 0],
                    buff=0, color=TEXT, stroke_width=3.6, max_tip_length_to_length_ratio=0.05)
    x_arrow.layout_ok = True
    x_arrow_lbl = T("shortest → longest (first → last added)", size=24, color=TEXT, weight=BOLD).next_to(x_arrow, DOWN, buff=0.10)

    # Pale white readout bar with three slots aligned under peaks
    bar_y = -2.28
    bar_box = RoundedRectangle(
        corner_radius=0.12, width=8.6, height=0.66,
        fill_color=ORDINARY_WHITE, fill_opacity=0.96, stroke_color=TEXT, stroke_width=2.0,
    ).move_to([0.10, bar_y, 0])
    slot_xs_adj = [sx + 1.05 for sx in slot_xs]
    slot_qs = VGroup(*[
        T("?", size=30, color=DARK_INK, font=MONO, weight=BOLD).move_to([sx, bar_y, 0])
        for sx in slot_xs_adj
    ])
    bar_prefix = T("new strand:", size=26, color=DARK_INK, weight=BOLD).move_to([-2.95, bar_y, 0])
    readout_bar = VGroup(bar_box, bar_prefix, slot_qs)

    sc = scope_tag("schematic", size=24, color=TEXT)
    sc.move_to([5.45, -3.15, 0])

    return {
        "wb": wb,
        "dye_key": dye_key,
        "panel": panel,
        "grid": grid,
        "plot": P,
        "baseline": baseline,
        "curves": curves,
        "peak_labels": peak_labels,
        "x_arrow": x_arrow,
        "x_arrow_lbl": x_arrow_lbl,
        "bar_box": bar_box,
        "bar_prefix": bar_prefix,
        "slot_qs": slot_qs,
        "readout_bar": readout_bar,
        "peak_xs": slot_xs,
        "slot_xs": slot_xs_adj,
        "bar_y": bar_y,
        "scope": sc,
    }


def question_badge(text="New strand?", center=(0.1, -3.22, 0)):
    """Bottom question card with distinct gold border, clear of new-strand label."""
    t = T(text, size=28, color=GOLD, weight=BOLD)
    b = RoundedRectangle(
        corner_radius=0.14, width=max(4.6, t.width + 0.56), height=0.62,
        stroke_color=GOLD, stroke_width=3.0, fill_color=TEMPLATE_FILL, fill_opacity=0.96,
    ).move_to(center)
    g = VGroup(b, t.move_to(b))
    g.box = b
    g.label = t
    return g


# ------------------------------------------------------------------ SCENE 0: HOOK
class S00G7Hook(SpokenScene):
    def construct(self):
        self.add(workbench())
        badge = level_badge(0)

        slide = RoundedRectangle(
            corner_radius=0.10, width=2.4, height=0.95,
            stroke_color="#9AA8BC", stroke_width=2.5,
            fill_color="#4A586E", fill_opacity=0.45,
        ).move_to([-4.2, -0.55, 0])
        slide.layout_ok = True
        drop = blood_drop(1.15).move_to([-4.2, 0.25, 0])
        slide_lbl = T("blood drop", size=28, color=TEXT).next_to(slide, DOWN, buff=0.22)

        zoom_c = Circle(radius=2.15, stroke_color=TEMPLATE_BORDER, stroke_width=3.5,
                        fill_color="#1D2430", fill_opacity=0.92).move_to([2.25, -0.15, 0])
        zoom_c.layout_ok = True
        line_top = Line(drop.get_right() + UP * 0.25, zoom_c.get_top() + LEFT * 0.9,
                        stroke_color=TEMPLATE_BORDER, stroke_width=2.2, stroke_opacity=0.75)
        line_bot = Line(drop.get_right() + DOWN * 0.25, zoom_c.get_bottom() + LEFT * 0.9,
                        stroke_color=TEMPLATE_BORDER, stroke_width=2.2, stroke_opacity=0.75)
        line_top.layout_ok = True
        line_bot.layout_ok = True

        core_tiles = VGroup(*[template_tile("?", w=0.72, h=0.72, font_size=30) for _ in range(5)])
        core_tiles.arrange(RIGHT, buff=0.11).move_to(zoom_c.get_center())
        ribbon_lbl = T("DNA bases: ?", size=28, color=TEMPLATE_BORDER, weight=BOLD).next_to(zoom_c, DOWN, buff=0.20)

        drift_t = ValueTracker(0.0)
        base_ys = [t.get_center()[1] for t in core_tiles]
        for idx, t in enumerate(core_tiles):
            by = base_ys[idx]
            t.add_updater(lambda m, dt, i=idx, y0=by: m.set_y(y0 + 0.14 * np.sin(1.8 * drift_t.get_value() + i * 0.8)))

        self.play(FadeIn(badge), FadeIn(slide), FadeIn(drop, shift=DOWN * 0.15), FadeIn(slide_lbl), run_time=0.6)
        self.add(drift_t)
        self.play(drift_t.animate.set_value(0.8), run_time=0.5, rate_func=linear)

        self.at("DNA")
        self.play(
            Create(line_top), Create(line_bot),
            GrowFromPoint(zoom_c, drop.get_right()),
            FadeIn(core_tiles, scale=0.6),
            FadeIn(ribbon_lbl),
            run_time=0.8,
        )
        self.play(drift_t.animate.set_value(2.5), run_time=1.6, rate_func=linear)

        self.at("letters called bases")
        mid = core_tiles[2]
        mid_a = T("A", size=30, color=TEXT, font=MONO, weight=BOLD).move_to(mid.box)
        mid_q = T("?", size=30, color=TEXT, font=MONO, weight=BOLD).move_to(mid.box)
        self.play(FadeOut(mid.lab), mid.box.animate.scale(np.array([0.15, 1.0, 1.0])), run_time=0.20)
        mid.remove(mid.lab)
        mid_a.move_to(mid.box)
        self.play(FadeIn(mid_a), mid.box.animate.scale(np.array([1.0 / 0.15, 1.0, 1.0])), run_time=0.20)
        mid.add(mid_a)
        mid.lab = mid_a
        self.play(drift_t.animate.set_value(3.8), run_time=0.9, rate_func=linear)
        self.play(FadeOut(mid.lab), mid.box.animate.scale(np.array([0.15, 1.0, 1.0])), run_time=0.20)
        mid.remove(mid.lab)
        mid_q.move_to(mid.box)
        self.play(FadeIn(mid_q), mid.box.animate.scale(np.array([1.0 / 0.15, 1.0, 1.0])), run_time=0.20)
        mid.add(mid_q)
        mid.lab = mid_q

        self.at("read their order")
        mag_ring = Circle(radius=0.56, stroke_color=TEXT, stroke_width=4.0, fill_opacity=0).move_to(core_tiles[0].get_center())
        mag_ring.layout_ok = True
        self.play(Create(mag_ring), run_time=0.25)
        self.play(
            mag_ring.animate.move_to(core_tiles[-1].get_center()),
            drift_t.animate.set_value(5.6),
            run_time=1.3,
            rate_func=smooth,
        )
        self.play(FadeOut(mag_ring), run_time=0.25)
        rem = max(0.2, self.narration_s - self.elapsed())
        if rem > 0.2:
            self.play(drift_t.animate.set_value(5.6 + rem), run_time=rem, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ SCENE 1: TITLE
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Sanger Sequencing, From Stopped Copies to Limits"


# ------------------------------------------------------------------ SCENE 2: GRADE 7 ANALOGY
class S02G7Analogy(SpokenScene):
    def construct(self):
        self.add(workbench())
        badge = level_badge(0)
        self.add(badge)

        top_strand = VGroup(*[template_tile("?", w=0.78, h=0.74, font_size=30) for _ in range(4)])
        top_strand.arrange(RIGHT, buff=0.14).move_to([0.9, 2.35, 0])
        strand_lbl = T("Sanger sequencing", size=34, color=TEMPLATE_BORDER, weight=BOLD).next_to(top_strand, UP, buff=0.16)

        printer_body = RoundedRectangle(
            corner_radius=0.14, width=1.65, height=2.55,
            stroke_color=TEXT, stroke_width=3.2,
            fill_color="#1D2430", fill_opacity=0.95,
        ).move_to([-4.6, -0.35, 0])
        printer_slot = Line([-3.78, 0.55, 0], [-3.78, -1.25, 0], color=GOLD, stroke_width=6.0)
        printer_lbl = T("printer", size=28, color=TEXT, weight=BOLD).next_to(printer_body, DOWN, buff=0.18)
        printer = VGroup(printer_body, printer_slot, printer_lbl)

        seqs = ["ACGT", "A", "ACG", "AC"]
        y_jumbled = [0.65, -0.20, -1.05, -1.90]
        strips = {}
        for seq, yj in zip(seqs, y_jumbled):
            st = copy_strip(seq, tile_w=0.80, tile_h=0.66, gap=0.07)
            st.move_to([-3.2 + st.width / 2, yj, 0])
            strips[len(seq)] = st

        self.at("Sanger sequencing")
        self.play(FadeIn(top_strand, shift=DOWN * 0.12), Write(strand_lbl), run_time=0.85)

        self.at("printer")
        self.play(FadeIn(printer, shift=RIGHT * 0.2), run_time=0.6)

        self.at("stops each copy")
        for k in [4, 1, 3, 2]:
            st = strips[k]
            st.save_state()
            st.shift(LEFT * 1.4)
            st.set_opacity(0.0)
            self.play(Restore(st), run_time=0.55, rate_func=smooth)

        self.at("colors its last letter")
        anims = [Indicate(strips[k][-1], color=BASE_COLORS[strips[k][-1].letter], scale_factor=1.22) for k in [1, 2, 3, 4]]
        self.play(*anims, run_time=0.9)

        self.at("Sort the copies shortest to longest")
        stair_x = -2.35
        stair_ys = [0.85, 0.0, -0.85, -1.70]
        slide_anims = [
            strips[k].animate.move_to([stair_x + strips[k].width / 2, stair_ys[idx], 0])
            for idx, k in enumerate([1, 2, 3, 4])
        ]
        self.play(FadeOut(printer), *slide_anims, run_time=1.3, rate_func=smooth)

        self.at("spell the newly copied letters")
        readout_title = T("new copy", size=30, color=TEXT, weight=BOLD).move_to([3.55, 0.95, 0])
        self.play(FadeIn(readout_title), run_time=0.35)
        for idx, (k, ch) in enumerate([(1, "A"), (2, "C"), (3, "G"), (4, "T")]):
            end_tile = strips[k][-1]
            badge_tile = copy_tile(ch, w=0.72, h=0.72, stopped=True, font_size=32)
            badge_tile.move_to([2.25 + idx * 0.88, -0.05, 0])
            self.play(
                Indicate(end_tile, color=BASE_COLORS[ch], scale_factor=1.25),
                TransformFromCopy(end_tile, badge_tile),
                run_time=0.55,
            )
        self.finish()


# ------------------------------------------------------------------ SCENE 3: HIGH SCHOOL STOPPERS
class S03HsStoppers(SpokenScene):
    def construct(self):
        self.add(workbench())
        badge = level_badge(0)  # start on Grade 7 so hop to High school is visible
        btag = blood_sample_tag()
        btag.move_to([-4.95, 1.32, 0])
        self.add(badge, btag)

        # Single TEAL-bordered dark-slate DNA strand across upper center (no 3'/5', no 'template')
        tpl_seq = "TGCATG"
        strand = VGroup(*[template_tile(ch, w=0.84, h=0.76, font_size=32) for ch in tpl_seq])
        strand.arrange(RIGHT, buff=0.10).move_to([1.15, 0.90, 0])
        # Template extended left so it runs under the whole primer (primer pairs at its left end)
        ext = VGroup(*[template_tile(ch, w=0.84, h=0.76, font_size=32) for ch in "GC"])
        ext.arrange(RIGHT, buff=0.10)
        ext.next_to(strand, LEFT, buff=0.10, aligned_edge=DOWN)
        self.add(ext, strand)

        self.at("primer")
        badge_hop(self, badge, 1, run_time=0.55)

        # ORANGE short bar labeled 'primer' pairs at left end
        primer = primer_bar(w=1.45, h=0.68, label_text="primer")
        primer_target = np.array([strand[0].get_left()[0] - 0.85, -0.25, 0])
        primer.move_to(primer_target + LEFT * 1.9)
        self.play(primer.animate.move_to(primer_target), run_time=0.75, rate_func=smooth)
        pair_rungs = VGroup(*[
            Line([x, primer.get_top()[1] + 0.03, 0], [x, ext.get_bottom()[1] - 0.03, 0], color=TEXT, stroke_width=4.0)
            for x in np.linspace(primer.get_left()[0] + 0.3, primer.get_right()[0] - 0.3, 4)
        ])
        pair_rungs.layout_ok = True
        self.play(Create(pair_rungs), run_time=0.35)

        # PURPLE geometric block labeled 'copying enzyme' docks at primer's right end
        enz_rect = RoundedRectangle(
            corner_radius=0.16, width=2.05, height=1.10,
            stroke_color=TEXT, stroke_width=3.0,
            fill_color=ENZYME_PURPLE, fill_opacity=0.92,
        )
        enz_lbl = T("copying\nenzyme", size=24, color=TEXT, weight=BOLD, line_spacing=0.85).move_to(enz_rect)
        enzyme = VGroup(enz_rect, enz_lbl)
        enzyme.set_z_index(-2)
        enz_start = np.array([primer.get_right()[0] + enz_rect.width / 2 + 0.24, -0.25, 0])
        enzyme.move_to(enz_start + DOWN * 1.35)

        dir_arrow = Arrow(
            [primer.get_right()[0] + 0.14, -1.32, 0],
            [primer.get_right()[0] + 2.55, -1.32, 0],
            buff=0, color=TEXT, stroke_width=4.0, max_tip_length_to_length_ratio=0.14,
        )
        dir_arrow.layout_ok = True

        self.at("copying enzyme")
        self.play(enzyme.animate.move_to(enz_start), GrowArrow(dir_arrow), run_time=0.75, rate_func=smooth)

        # Pairing chip 'A–T, G–C' at top right
        pair_txt = T("A–T, G–C", size=28, color=TEXT, font=MONO, weight=BOLD)
        pair_box = RoundedRectangle(
            corner_radius=0.12, width=pair_txt.width + 0.42, height=pair_txt.height + 0.26,
            stroke_color=TEMPLATE_BORDER, stroke_width=2.6,
            fill_color=TEMPLATE_FILL, fill_opacity=0.95,
        )
        pair_chip = VGroup(pair_box, pair_txt.move_to(pair_box)).move_to([4.65, 2.95, 0])

        self.at("A with T")
        self.play(FadeIn(pair_chip, scale=0.88), run_time=0.55)

        # Pale ordinary tiles with front tab and back notch click in one after another
        copy_pos_x = [strand[i].get_center()[0] for i in range(5)]
        t_a = notched_tile("A", w=0.80, h=0.70, stopper=False)
        t_c = notched_tile("C", w=0.80, h=0.70, stopper=False)
        t_g = notched_tile("G", w=0.80, h=0.70, stopper=False)
        for tt in (t_a, t_c, t_g):
            tt.set_z_index(2)

        self.at("Ordinary letters")
        for idx, tt in enumerate((t_a, t_c, t_g)):
            tt.move_to([copy_pos_x[idx], -1.60, 0])
            enz_next = np.array([copy_pos_x[idx] + 0.56 + enz_rect.width / 2 + 0.20, -0.25, 0])
            self.play(
                tt.animate.move_to([copy_pos_x[idx], -0.25, 0]),
                enzyme.animate.move_to(enz_next),
                dir_arrow.animate.shift(RIGHT * 0.45),
                run_time=0.62,
                rate_func=smooth,
            )

        # Rare chain stopper 'T' opposite 'A' (slot 3): flat back, no notch, external label 'chain stopper'
        stopper_x = copy_pos_x[3]
        stopper = notched_tile("T", w=0.80, h=0.70, stopper=True)
        # Start pale white so the dye halo reveal on 'copying stops' contrasts sharply
        stopper.body.set_fill(ORDINARY_WHITE, opacity=1.0)
        stopper.body.set_stroke("#C0C8D4", width=2.8)
        stopper.set_z_index(2)
        stopper.move_to([stopper_x, -1.60, 0])
        stopper_lbl = T("chain stopper", size=28, color=TEXT, weight=BOLD).move_to([stopper_x, -2.05, 0])
        stopper_ptr = Line([stopper_x, -1.72, 0], [stopper_x, -0.68, 0], color=TEXT, stroke_width=2.6)
        stopper_ptr.layout_ok = True
        enz_at_stop = np.array([stopper_x + 1.55 + enz_rect.width / 2 + 0.16, -0.25, 0])

        self.at("dideoxynucleotides")
        self.play(
            stopper.animate.move_to([stopper_x, -0.25, 0]),
            enzyme.animate.move_to(enz_at_stop),
            run_time=0.8,
            rate_func=smooth,
        )
        self.play(FadeOut(dir_arrow, run_time=0.2), FadeIn(stopper_lbl), Create(stopper_ptr), run_time=0.35)

        # Flat back flashes white and next pale ordinary tile bounces off
        flat_back = Line(
            [stopper.get_right()[0], stopper.get_bottom()[1] + 0.04, 0],
            [stopper.get_right()[0], stopper.get_top()[1] - 0.04, 0],
            color=TEXT, stroke_width=8.0,
        )
        next_tile = notched_tile("A", w=0.80, h=0.70, stopper=False)
        next_tile.set_z_index(4)
        next_tile.move_to([stopper.get_right()[0] + 0.56, -1.35, 0])

        self.at("attachment point")
        self.play(
            Create(flat_back),
            Indicate(flat_back, color=TEXT, scale_factor=1.35),
            run_time=0.5,
        )
        self.play(next_tile.animate.move_to([stopper.get_right()[0] + 0.56, -0.25, 0]), run_time=0.35)
        self.play(next_tile.animate.shift(RIGHT * 0.45 + DOWN * 1.15).set_opacity(0.0), run_time=0.45)

        # Enzyme drifts away, arrow stops, crisp glowing CORAL halo lights up around 'T'
        dye_halo = RoundedRectangle(
            corner_radius=0.14, width=1.08, height=0.98,
            stroke_color=BASE_T, stroke_width=5.5,
            fill_color=BASE_T, fill_opacity=0.22,
        ).move_to([stopper_x, -0.25, 0])
        dye_halo.set_z_index(1)
        dye_halo.layout_ok = True
        dye_lbl = T("dye on stopper", size=28, color=BASE_T, weight=BOLD).move_to([stopper_x, -2.05, 0])

        self.at("copying stops")
        self.play(
            FadeOut(stopper_lbl),
            FadeIn(dye_halo, scale=0.85),
            stopper.body.animate.set_fill(BASE_T, opacity=1.0).set_stroke(TEXT, width=3.2),
            run_time=0.35,
        )
        self.play(
            enzyme.animate.shift(RIGHT * 1.0 + DOWN * 1.2).set_opacity(0.0),
            FadeIn(dye_lbl),
            run_time=0.55,
        )
        self.play(Indicate(dye_halo, color=BASE_T, scale_factor=1.18), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ SCENE 4: HIGH SCHOOL SORT
class S04HsSort(SpokenScene):
    def construct(self):
        self.add(workbench())
        badge = level_badge(1)
        btag = blood_sample_tag()
        btag.move_to([-4.95, 1.32, 0])
        self.add(badge, btag)

        tpl_seq = "TGCA"
        row_ys = [1.65, 0.65, -0.35, -1.35]
        copy_seqs = ["A", "AC", "ACG", "ACGT"]
        template_rows = VGroup()
        copies = VGroup()

        for y, cseq in zip(row_ys, copy_seqs):
            trow = VGroup(*[template_tile(ch, w=0.64, h=0.44, font_size=22) for ch in tpl_seq])
            trow.arrange(RIGHT, buff=0.08).move_to([0.35, y + 0.28, 0])
            template_rows.add(trow)

            parts = VGroup(primer_bar(w=0.92, h=0.44))
            for ch in cseq:
                parts.add(copy_tile(ch, w=0.64, h=0.44, stopped=False, font_size=22))
            parts.arrange(RIGHT, buff=0.08)
            parts.move_to([trow[0].get_left()[0] - (0.92 + 0.08) + parts.width / 2, y - 0.24, 0])
            copies.add(parts)
        copies.set_z_index(5)

        self.add(template_rows)
        self.at("stoppers land")
        for c in copies:
            self.play(FadeIn(c, shift=RIGHT * 0.25), run_time=0.45)

        # Each letter's stopper lights up in its dye halo + top-right dye key pops in
        self.at("dye color")
        dk = dye_key_corner()
        halos = VGroup()
        color_anims = []
        for c, cseq in zip(copies, copy_seqs):
            end_ch = cseq[-1]
            old_t = c[-1]
            new_t = copy_tile(end_ch, w=0.64, h=0.44, stopped=True, font_size=22).move_to(old_t)
            color_anims.append(Transform(old_t, new_t))
            h = RoundedRectangle(
                corner_radius=0.10, width=0.80, height=0.60,
                stroke_color=BASE_COLORS[end_ch], stroke_width=4.0,
                fill_color=BASE_COLORS[end_ch], fill_opacity=0.20,
            ).move_to(old_t)
            h.set_z_index(4)
            h.layout_ok = True
            halos.add(h)
        self.play(*color_anims, FadeIn(halos), FadeIn(dk, scale=0.85), run_time=0.85)

        # Fade out dark-slate strands leaving only the four stopped copies
        self.play(FadeOut(template_rows), FadeOut(halos), run_time=0.55)

        # Horizontal translucent gel-filled tube across center third (clear of blood sample tag!)
        tube = gel_tube(x0=-5.2, x1=5.1, y=-0.56, h=2.82, n_mesh=18)
        tube_lbl = T("gel-filled tube", size=28, color=TEXT, weight=BOLD).next_to(tube, UP, buff=0.22)
        plus_sign = T("+", size=48, color=TEXT, weight=BOLD).next_to(tube, RIGHT, buff=0.22)
        field_arrow = Arrow([-3.1, -2.35, 0], [3.1, -2.35, 0], buff=0, color=TEXT, stroke_width=4.0)
        field_arrow.layout_ok = True
        field_lbl = T("DNA moves", size=28, color=TEXT, weight=BOLD).next_to(field_arrow, DOWN, buff=0.14)
        sc = scope_tag("schematic", size=24, color=TEXT)
        sc.move_to([5.45, -3.15, 0])

        self.at("electric field")
        self.play(
            FadeIn(tube), FadeIn(plus_sign),
            GrowArrow(field_arrow), FadeIn(field_lbl), FadeIn(sc),
            run_time=0.7,
        )

        tube_ys = [0.38, -0.25, -0.88, -1.51]
        align_anims = [c.animate.move_to([-4.78 + c.width / 2, ty, 0]) for c, ty in zip(copies, tube_ys)]
        self.play(*align_anims, run_time=0.65)
        self.play(FadeIn(tube_lbl), run_time=0.25)

        self.at("slowing longer copies more")
        t_mig = ValueTracker(0.0)
        start_xs = [c.get_center()[0] for c in copies]
        lengths = [1, 2, 3, 4]
        v0 = 3.25
        for c, sx, L, ty in zip(copies, start_xs, lengths, tube_ys):
            speed = v0 / (1.0 + 0.72 * L)
            c.add_updater(lambda m, dt, x0=sx, v=speed, y0=ty: m.move_to([x0 + v * t_mig.get_value(), y0, 0]))
        self.add(t_mig)
        dur = max(1.6, self.narration_s - self.elapsed())
        self.play(t_mig.animate.set_value(min(3.5, dur * 1.15)), run_time=dur - 0.15, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ SCENE 6: COLLEGE READOUT
class S06ColReadout(SpokenScene):
    def construct(self):
        self.add(workbench())
        badge = level_badge(1)  # starts at High school so hop to College is seen
        btag = blood_sample_tag()
        btag.move_to([-4.95, 1.32, 0])
        dk = dye_key_corner()
        self.add(badge, btag, dk)

        # Seamless horizontal gel-filled tube in upper third (clear of badge/tag & dye key)
        tube = gel_tube(x0=-3.3, x1=5.6, y=1.80, h=1.18, n_mesh=14)
        beam_x = 3.85
        emitter = RoundedRectangle(
            corner_radius=0.06, width=0.46, height=0.22,
            stroke_color=TEXT, stroke_width=2.2, fill_color=ORDINARY_WHITE, fill_opacity=0.9,
        ).move_to([beam_x, 2.52, 0])
        sensor = RoundedRectangle(
            corner_radius=0.06, width=0.46, height=0.22,
            stroke_color=TEXT, stroke_width=2.2, fill_color=TEMPLATE_FILL, fill_opacity=0.95,
        ).move_to([beam_x, 1.08, 0])
        beam = Line([beam_x, 2.41, 0], [beam_x, 1.19, 0], color=TEXT, stroke_width=4.5)
        beam.layout_ok = True
        beam_lbl = T("light beam", size=22, color=TEXT, weight=BOLD).next_to(emitter, LEFT, buff=0.14)
        det_lbl = T("detector", size=22, color=TEXT, weight=BOLD).next_to(sensor, LEFT, buff=0.14)

        # Recessed darker slate chromatogram panel in lower two-thirds
        plot_box = (-3.2, 4.9, -2.02, 0.28)
        panel = RoundedRectangle(
            corner_radius=0.16,
            width=(plot_box[1] - plot_box[0]) + 0.56,
            height=(plot_box[3] - plot_box[2]) + 0.44,
            fill_color=TEMPLATE_FILL, fill_opacity=0.92,
            stroke_color=GEL_FRAME, stroke_width=2.2,
        ).move_to([(plot_box[0] + plot_box[1]) / 2, (plot_box[2] + plot_box[3]) / 2, 0])
        panel.set_z_index(-4)
        panel.layout_ok = True

        P = Plot(
            box=plot_box,
            xr=(0.0, 5.2), yr=(0.0, 1.15),
            xticks=(), yticks=(),
            xlabel="shortest to longest",
            ylabel="dye signal",
            color=TEXT, size=22, label_size=24, stroke=3,
        )
        grid = VGroup()
        for gy in (0.25, 0.50, 0.75, 1.00):
            ln = Line(P.pt(0.0, gy), P.pt(5.2, gy), stroke_color=GEL_FRAME, stroke_width=1.2, stroke_opacity=0.25)
            ln.layout_ok = True
            grid.add(ln)

        rng = np.random.default_rng(31)
        bxs = np.linspace(0.02, 5.18, 120)
        bys = 0.022 + 0.010 * np.sin(bxs * 8.0) + 0.008 * rng.uniform(-1, 1, len(bxs))
        baseline = VMobject(stroke_color=GEL_FRAME, stroke_width=2.0, stroke_opacity=0.75, fill_opacity=0)
        baseline.set_points_as_corners([P.pt(x, max(0.008, y)) for x, y in zip(bxs, bys)])
        baseline.layout_ok = True

        sc = scope_tag("schematic", size=24, color=TEXT)
        sc.move_to([5.45, -3.15, 0])

        peak_info = [
            ("A", 1.05, 0.86, 0.25, BASE_A),
            ("C", 2.20, 0.68, 0.25, BASE_C),
            ("G", 3.35, 0.94, 0.25, BASE_G),
            ("T", 4.50, 0.76, 0.25, BASE_T),
        ]

        copy_seqs = ["A", "AC", "ACG", "ACGT"]
        copies = []
        for cseq in copy_seqs:
            st = copy_strip(cseq, tile_w=0.46, tile_h=0.42, gap=0.05, include_primer=True, primer_w=0.56, font_size=22)
            st.move_to([-2.9 + st.width / 2, 1.80, 0])
            st.set_z_index(5)
            copies.append(st)

        self.at("a light beam")
        self.play(
            FadeIn(tube), FadeIn(emitter), FadeIn(sensor), Create(beam),
            FadeIn(beam_lbl), FadeIn(panel), FadeIn(grid), FadeIn(P), FadeIn(baseline), FadeIn(sc),
            FadeIn(copies[0]),
            run_time=0.55,
        )
        badge_hop(self, badge, 2, run_time=0.55)

        self.at("detector")
        self.play(FadeIn(det_lbl), run_time=0.35)

        peak_lbls = []
        for idx, (c, (ch, cx, chh, cs, col)) in enumerate(zip(copies, peak_info)):
            if idx > 0:
                self.play(FadeIn(c, shift=RIGHT * 0.25), run_time=0.18)
            shift_x = beam_x - c[-1].get_center()[0]
            fn = lambda x, cx=cx, chh=chh, cs=cs: 0.02 + chh * np.exp(-0.5 * ((x - cx) / cs) ** 2)
            pk_curve = P.curve(fn, x0=cx - 0.8, x1=cx + 0.8, color=col, width=6, n=70)
            self.play(c.animate.shift(RIGHT * shift_x), run_time=0.62, rate_func=linear)
            flash = Circle(radius=0.34, stroke_color=col, stroke_width=5.0, fill_color=col, fill_opacity=0.38).move_to(c[-1])
            flash.layout_ok = True
            lbl = T(ch, size=28, color=col, font=MONO, weight=BOLD).move_to(P.pt(cx, chh) + UP * 0.36)
            peak_lbls.append(lbl)
            self.add(flash)
            self.play(
                FadeOut(flash, scale=1.5),
                Create(pk_curve),
                FadeIn(lbl),
                c.animate.shift(RIGHT * 1.15).set_opacity(0.0),
                run_time=0.45,
            )

        # Ring first peak (GREEN 'A') and tag '1st new base' clearly outside y-axis
        self.at("shortest copy ends")
        first_ring = Circle(radius=0.28, stroke_color=BASE_A, stroke_width=3.8, fill_opacity=0).move_to(peak_lbls[0])
        first_ring.layout_ok = True
        first_tag = T("1st new base", size=24, color=BASE_A, weight=BOLD).move_to([-4.68, -0.35, 0])
        self.play(Create(first_ring), FadeIn(first_tag), run_time=0.6)

        # Pale white bar beneath the peaks displaying 'new strand: A  C  G  T'
        self.at("Shortest first")
        ns_bar = RoundedRectangle(
            corner_radius=0.10, width=7.2, height=0.58,
            fill_color=ORDINARY_WHITE, fill_opacity=0.96, stroke_color=TEXT, stroke_width=2.0,
        ).move_to([0.85, -3.02, 0])
        ns_txt = T("new strand:   A    C    G    T", size=26, color=DARK_INK, font=MONO, weight=BOLD).move_to(ns_bar)
        self.play(GrowFromEdge(ns_bar, LEFT), FadeIn(ns_txt), run_time=0.85)
        self.finish()


# ------------------------------------------------------------------ SCENE 7: COLLEGE PREDICT
class S07ColPredict(SpokenScene):
    def construct(self):
        pic = build_predict_picture_v2()
        self.add(
            pic["wb"], level_badge(2), pic["dye_key"],
            pic["panel"], pic["grid"], pic["plot"], pic["baseline"], pic["curves"],
            pic["x_arrow"], pic["x_arrow_lbl"], pic["readout_bar"], pic["scope"],
        )
        # Note: NO letters on the peaks!
        self.at("Three clear peaks")
        self.play(*[Indicate(c, scale_factor=1.06, color=c.get_color()) for c in pic["curves"]], run_time=0.85)

        self.at("die key")
        qcard = question_badge("New strand?", center=(0.1, -3.20, 0))
        self.play(Indicate(pic["dye_key"], scale_factor=1.08), FadeIn(qcard, shift=UP * 0.15), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ SCENE 8: SILENT PREDICT PAUSE
class S08Pause(NarratedScene):
    """Hold the exact predict picture still for 4.5 s with a thin pale sweeping bottom bar."""

    def construct(self):
        pic = build_predict_picture_v2()
        self.add(
            pic["wb"], level_badge(2),
            pic["dye_key"],
            pic["panel"], pic["grid"], pic["plot"], pic["baseline"], pic["curves"],
            pic["x_arrow"], pic["x_arrow_lbl"], pic["readout_bar"], pic["scope"],
            question_badge("New strand?", center=(0.1, -3.20, 0)),
        )
        bar_w = 12.2
        bar_bg = Line([-bar_w / 2, -3.72, 0], [bar_w / 2, -3.72, 0], color=GEL_FRAME, stroke_width=5.0)
        bar_bg.layout_ok = True
        prog = ValueTracker(0.001)
        bar_fg = always_redraw(lambda: Line(
            [-bar_w / 2, -3.72, 0],
            [-bar_w / 2 + bar_w * prog.get_value(), -3.72, 0],
            color=ORDINARY_WHITE, stroke_width=5.5,
        ))
        self.add(bar_bg, bar_fg)
        self.play(prog.animate.set_value(1.0), run_time=4.5, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ SCENE 9: COLLEGE ANSWER
class S09ColAnswer(SpokenScene):
    def construct(self):
        pic = build_predict_picture_v2()
        self.add(
            pic["wb"], level_badge(2),
            pic["dye_key"],
            pic["panel"], pic["grid"], pic["plot"], pic["baseline"], pic["curves"],
            pic["x_arrow"], pic["x_arrow_lbl"], pic["readout_bar"], pic["scope"],
        )
        qcard = question_badge("New strand?", center=(0.1, -3.20, 0))
        self.add(qcard)

        # On 'C' (first word: "C, G, T"): flip card, stamp C/G/T on peaks, fade out top dye key
        self.at("C")
        ans_q = question_badge("C  G  T", center=(0.1, -3.20, 0))
        self.play(
            swap(qcard, ans_q, run_time=0.5),
            FadeIn(pic["peak_labels"], scale=1.2),
            run_time=0.55,
        )
        self.play(FadeOut(pic["dye_key"]), run_time=0.4)

        # Schematic stopped copies in freed upper band aligned above each peak
        band_y = 2.28
        pxs = pic["peak_xs"]
        sxs = pic["slot_xs"]
        by = pic["bar_y"]

        c1 = copy_strip("C", tile_w=0.42, tile_h=0.40, gap=0.04, include_primer=True, primer_w=0.50, font_size=22).move_to([pxs[0], band_y, 0])
        c1_lbl = T("1st", size=24, color=TEXT, weight=BOLD).next_to(c1, UP, buff=0.10)
        c2 = copy_strip("CG", tile_w=0.42, tile_h=0.40, gap=0.04, include_primer=True, primer_w=0.50, font_size=22).move_to([pxs[1], band_y, 0])
        c3 = copy_strip("CGT", tile_w=0.42, tile_h=0.40, gap=0.04, include_primer=True, primer_w=0.50, font_size=22).move_to([pxs[2], band_y, 0])

        self.at("Shortest first")
        dst_c = T("C", size=30, color=DARK_INK, font=MONO, weight=BOLD).move_to([sxs[0], by, 0])
        self.play(FadeIn(c1, shift=DOWN * 0.25), FadeIn(c1_lbl), run_time=0.55)
        self.play(
            FadeOut(pic["slot_qs"][0], run_time=0.2),
            TransformFromCopy(pic["peak_labels"][0], dst_c),
            run_time=0.55,
        )

        self.at("then gold")
        dst_g = T("G", size=30, color=DARK_INK, font=MONO, weight=BOLD).move_to([sxs[1], by, 0])
        self.play(FadeIn(c2, shift=DOWN * 0.25), run_time=0.5)
        self.play(
            FadeOut(pic["slot_qs"][1], run_time=0.2),
            TransformFromCopy(pic["peak_labels"][1], dst_g),
            run_time=0.5,
        )

        self.at("then coral")
        dst_t = T("T", size=30, color=DARK_INK, font=MONO, weight=BOLD).move_to([sxs[2], by, 0])
        self.play(FadeIn(c3, shift=DOWN * 0.25), run_time=0.5)
        self.play(
            FadeOut(pic["slot_qs"][2], run_time=0.2),
            TransformFromCopy(pic["peak_labels"][2], dst_t),
            run_time=0.5,
        )

        # Soft white highlight sweeps left to right across completed pale white bar
        self.at("Peaks left to right")
        hi = RoundedRectangle(
            corner_radius=0.12, width=1.4, height=0.66,
            stroke_color=TEXT, stroke_width=4.0, fill_color=TEXT, fill_opacity=0.14,
        ).move_to([pic["bar_box"].get_left()[0] + 0.7, by, 0])
        hi.set_z_index(1)
        hi.layout_ok = True
        self.play(Create(hi), run_time=0.25)
        self.play(hi.animate.move_to([pic["bar_box"].get_right()[0] - 0.7, by, 0]), run_time=1.0, rate_func=smooth)
        self.play(FadeOut(hi), run_time=0.3)
        self.finish()


# ------------------------------------------------------------------ SCENE 10: GRADUATE CONTROLS
class S10GradControls(SpokenScene):
    def construct(self):
        self.add(workbench())
        badge = level_badge(2)  # start at College so hop to Graduate is seen
        self.add(badge)

        sample_frame = RoundedRectangle(
            corner_radius=0.16, width=4.35, height=3.35,
            stroke_color=BLOOD_CRIMSON, stroke_width=3.0, fill_color="#1D2430", fill_opacity=0.92,
        ).move_to([-3.95, -0.55, 0])
        sample_hdr = T("blood sample", size=28, color=TEXT, weight=BOLD).next_to(sample_frame, UP, buff=0.16)
        s_plot = Plot(box=(-5.75, -2.15, -1.75, 0.55), xr=(0, 5), yr=(0, 1.1), xticks=(), yticks=(), color=TEXT, stroke=2.5)
        s_curves = VGroup(*[
            s_plot.curve(lambda x, c=c, h=h: h * np.exp(-0.5 * ((x - c) / 0.25) ** 2), x0=c - 0.8, x1=c + 0.8, color=col, width=5)
            for c, h, col in [(1.0, 0.82, BASE_A), (2.1, 0.65, BASE_C), (3.2, 0.90, BASE_G), (4.2, 0.74, BASE_T)]
        ])
        sample_panel = VGroup(sample_frame, sample_hdr, s_plot, s_curves)

        self.at("what could fool")
        self.play(FadeIn(sample_panel), run_time=0.5)
        badge_hop(self, badge, 3, run_time=0.6)

        sc = scope_tag("schematic", size=24, color=TEXT)
        sc.move_to([5.65, -3.15, 0])
        self.add(sc)

        # Control 1: "no sample DNA"
        rng = np.random.default_rng(7)
        c1_frame = RoundedRectangle(
            corner_radius=0.16, width=6.15, height=3.35,
            stroke_color=TEXT, stroke_width=2.8, fill_color="#1D2430", fill_opacity=0.92,
        ).move_to([2.65, -0.55, 0])
        c1_hdr = T("no sample DNA", size=30, color=TEXT, weight=BOLD).next_to(c1_frame, UP, buff=0.16)
        c1_plot = Plot(box=(0.05, 5.25, -1.75, 0.55), xr=(0, 5), yr=(0, 1.1), xticks=(), yticks=(), color=TEXT, stroke=2.5)
        noise_xs = np.linspace(0, 5, 90)
        noise_ys = 0.06 + 0.03 * rng.uniform(-1, 1, len(noise_xs))
        flat_curve = VMobject(stroke_color=TEXT, stroke_width=3.2, fill_opacity=0)
        flat_curve.set_points_as_corners([c1_plot.pt(x, max(0.01, y)) for x, y in zip(noise_xs, noise_ys)])
        chk1 = white_check(0.42).move_to([0.95, 0.35, 0])
        exp1 = T("expected", size=26, color=TEXT, weight=BOLD).next_to(chk1, RIGHT, buff=0.14)

        self.at("without sample DNA")
        self.play(FadeIn(c1_frame), FadeIn(c1_hdr), FadeIn(c1_plot), Create(flat_curve), FadeIn(chk1), FadeIn(exp1), run_time=0.85)

        contam_curves = VGroup(*[
            c1_plot.curve(lambda x, c=c, h=h: h * np.exp(-0.5 * ((x - c) / 0.25) ** 2), x0=c - 0.8, x1=c + 0.8, color=col, width=5)
            for c, h, col in [(1.1, 0.72, BASE_A), (2.2, 0.64, BASE_G), (3.3, 0.78, BASE_T), (4.2, 0.66, BASE_C)]
        ])
        dash1 = DashedVMobject(
            RoundedRectangle(corner_radius=0.18, width=6.35, height=3.55, stroke_color=TEXT, stroke_width=4.0),
            num_dashes=32,
        ).move_to(c1_frame)
        dash1.layout_ok = True
        x1 = white_cross(0.36).move_to([0.95, 0.35, 0])
        contam_lbl = T("possible contamination", size=26, color=TEXT, weight=BOLD).next_to(x1, RIGHT, buff=0.14)

        self.at("suggests contamination")
        self.play(FadeOut(flat_curve), FadeOut(chk1), FadeOut(exp1), run_time=0.25)
        self.play(FadeIn(contam_curves), Create(dash1), FadeIn(x1), FadeIn(contam_lbl), run_time=0.7)
        self.wait(0.8)
        self.play(FadeOut(VGroup(c1_frame, c1_hdr, c1_plot, contam_curves, dash1, x1, contam_lbl)), run_time=0.45)

        # Control 2: "known DNA"
        c2_frame = RoundedRectangle(
            corner_radius=0.16, width=6.15, height=3.35,
            stroke_color=TEXT, stroke_width=2.8, fill_color="#1D2430", fill_opacity=0.92,
        ).move_to([2.65, -0.55, 0])
        c2_hdr = T("known DNA", size=30, color=TEXT, weight=BOLD).next_to(c2_frame, UP, buff=0.16)
        c2_plot = Plot(box=(0.05, 5.25, -1.75, 0.55), xr=(0, 5), yr=(0, 1.1), xticks=(), yticks=(), color=TEXT, stroke=2.5)
        exp_defs = [("T", 1.1, 0.78, BASE_T), ("C", 2.2, 0.70, BASE_C), ("A", 3.3, 0.82, BASE_A), ("G", 4.4, 0.72, BASE_G)]
        exp_curves = VGroup(*[
            c2_plot.curve(lambda x, c=c, h=h: h * np.exp(-0.5 * ((x - c) / 0.24) ** 2), x0=c - 0.8, x1=c + 0.8, color=col, width=5)
            for _, c, h, col in exp_defs
        ])
        exp_letters = VGroup(*[
            T(ch, size=24, color=col, font=MONO, weight=BOLD).move_to(c2_plot.pt(c, h) + UP * 0.26)
            for ch, c, h, col in exp_defs
        ])
        chk2 = white_check(0.40)
        exp2 = T("expected", size=26, color=TEXT, weight=BOLD)
        chk2_grp = VGroup(chk2, exp2).arrange(RIGHT, buff=0.14).move_to([2.65, 0.80, 0])

        self.at("known DNA")
        self.play(FadeIn(c2_frame), FadeIn(c2_hdr), FadeIn(c2_plot), FadeIn(exp_curves), FadeIn(exp_letters), run_time=0.6)
        self.at("expected sequence")
        self.play(FadeIn(chk2), FadeIn(exp2), run_time=0.45)

        rng2 = np.random.default_rng(19)
        jxs = np.linspace(0, 5, 100)
        jys = 0.14 + 0.12 * np.abs(np.sin(jxs * 5.2)) + 0.08 * rng2.uniform(-1, 1, len(jxs))
        jumbled = VMobject(stroke_color=TEXT, stroke_width=3.2, fill_opacity=0)
        jumbled.set_points_as_corners([c2_plot.pt(x, np.clip(y, 0.02, 0.45)) for x, y in zip(jxs, jys)])
        dash2 = DashedVMobject(
            RoundedRectangle(corner_radius=0.18, width=6.35, height=3.55, stroke_color=TEXT, stroke_width=4.0),
            num_dashes=32,
        ).move_to(c2_frame)
        dash2.layout_ok = True
        x2 = white_cross(0.36).move_to([0.95, 0.35, 0])
        fail_lbl = T("control failed", size=26, color=TEXT, weight=BOLD).next_to(x2, RIGHT, buff=0.14)

        self.at("either control fails")
        self.play(FadeOut(exp_curves), FadeOut(exp_letters), FadeOut(chk2), FadeOut(exp2), run_time=0.25)
        self.play(Create(jumbled), Create(dash2), FadeIn(x2), FadeIn(fail_lbl), run_time=0.7)

        self.at("needs checking")
        chk_tag = boxed_label("result needs checking", color=TEXT, size=24, fill_opacity=0.28).move_to([-3.95, -2.75, 0])
        self.play(sample_panel.animate.set_opacity(0.45), FadeIn(chk_tag), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ SCENE 11: GRADUATE LIMITS
class S11GradLimits(SpokenScene):
    def construct(self):
        self.add(workbench())
        self.add(level_badge(3))

        sc = scope_tag("schematic", size=24, color=TEXT)
        sc.move_to([5.45, -3.15, 0])
        self.add(sc)

        # Wide full-frame schematic four-color chromatogram (no empty pause frame)
        P = Plot(
            box=(-5.4, 5.8, -1.75, 0.55),
            xr=(0.0, 1300.0), yr=(0.0, 1.15),
            xticks=((0, "0"), (200, "200"), (400, "400"), (600, "600"), (800, "800"), (1000, "1,000")),
            yticks=(),
            xlabel="bases along one region",
            ylabel="dye signal",
            color=TEXT, size=22, label_size=24, stroke=3,
        )
        rng = np.random.default_rng(11)
        colors_cycle = [BASE_A, BASE_C, BASE_G, BASE_T]

        traces = VGroup()
        for ch_i, col in enumerate(colors_cycle):
            pts = []
            for x in np.linspace(5.0, 1290.0, 320):
                y = 0.02 + 0.01 * np.sin(x * 0.08)
                if x < 95:
                    # Short low overlapping start stretch (no label, no bracket)
                    for c in [18, 42, 66, 86]:
                        y += 0.24 * np.exp(-0.5 * ((x - (c + 6 * ch_i)) / 18.0) ** 2)
                elif x <= 1010:
                    # Tall, crisp, cleanly separated peaks through ~800-1,000
                    for idx, c in enumerate(np.linspace(125, 985, 22)):
                        if idx % 4 == ch_i:
                            y += (0.74 + 0.14 * np.sin(idx * 1.7)) * np.exp(-0.5 * ((x - c) / 14.0) ** 2)
                else:
                    # Beyond 1,000: progressively broaden, overlap, drop into low hazy baseline
                    for idx, c in enumerate(np.linspace(1040, 1265, 6)):
                        if idx % 4 == ch_i:
                            fade = max(0.10, 0.56 - 0.10 * idx)
                            sig = 26.0 + 10.0 * idx
                            y += fade * np.exp(-0.5 * ((x - c) / sig) ** 2)
                pts.append(P.pt(x, np.clip(y + 0.015 * rng.uniform(0, 1), 0.01, 1.05)))
            m = VMobject(stroke_color=col, stroke_width=4.0, fill_opacity=0)
            m.set_points_as_corners(pts)
            traces.add(m)

        self.add(P)
        self.play(Create(traces), run_time=1.0)

        self.at("commonly")
        b_x0 = P.pt(105, 0)[0]
        b_x1 = P.pt(1000, 0)[0]
        b_main = make_bracket_u(b_x0, b_x1, 1.32, height=0.24, color=TEXT)
        b_lbl = T("Up to ~800–1,000 bases", size=28, color=TEXT, weight=BOLD).move_to([(b_x0 + b_x1) / 2, 1.66, 0])
        self.play(Create(b_main), FadeIn(b_lbl), run_time=0.85)

        self.at("Beyond that")
        fade_lbl = T("fading signal", size=26, color=TEXT, weight=BOLD).move_to([P.pt(1150, 0)[0], 0.92, 0])
        self.play(FadeIn(fade_lbl), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ SCENE 12: GRADUATE ENABLED
class S12GradEnabled(SpokenScene):
    def construct(self):
        self.add(workbench())
        self.add(level_badge(3))

        # Left half: horizontal genome bar built from overlapping short read tiles with two small gaps
        g_bg = Line([-2.05, 0.0, 0], [2.05, 0.0, 0], color=TEMPLATE_BORDER, stroke_width=7.0)
        reads = VGroup(
            Rectangle(width=1.02, height=0.30, fill_color=BASE_A, fill_opacity=0.88, stroke_color=TEXT, stroke_width=1.6).move_to([-1.52, 0.42, 0]),
            Rectangle(width=1.02, height=0.30, fill_color=BASE_C, fill_opacity=0.88, stroke_color=TEXT, stroke_width=1.6).move_to([-0.86, 0.80, 0]),
            Rectangle(width=1.02, height=0.30, fill_color=BASE_G, fill_opacity=0.88, stroke_color=TEXT, stroke_width=1.6).move_to([0.22, 0.42, 0]),
            Rectangle(width=1.02, height=0.30, fill_color=BASE_T, fill_opacity=0.88, stroke_color=TEXT, stroke_width=1.6).move_to([1.50, 0.80, 0]),
        )
        lbl1 = T("early human genome drafts", size=26, color=TEXT, weight=BOLD).move_to([0.0, -0.78, 0])
        left_grp = VGroup(g_bg, reads, lbl1).move_to([-3.25, -0.35, 0])

        # Right half: two paired compact lab icons sitting side by side
        # 1) Clinical report clip with one highlighted base letter
        clip_board = RoundedRectangle(
            corner_radius=0.12, width=1.85, height=2.15,
            stroke_color=TEXT, stroke_width=2.8, fill_color="#1D2430", fill_opacity=0.95,
        )
        clip_top = RoundedRectangle(
            corner_radius=0.05, width=0.78, height=0.28,
            stroke_color=GOLD, stroke_width=2.2, fill_color=GOLD, fill_opacity=0.88,
        ).next_to(clip_board, UP, buff=-0.14)
        rep_lines = VGroup(*[
            Line([-0.62, 0.56 - i * 0.30, 0], [0.62, 0.56 - i * 0.30, 0], color=GEL_FRAME, stroke_width=3.2)
            for i in range(3)
        ])
        hi_letter = copy_tile("A", w=0.58, h=0.58, stopped=True, font_size=26).move_to([0.0, -0.52, 0])
        lbl_mut = T("confirm\nmutations", size=24, color=TEXT, weight=BOLD, line_spacing=0.92).next_to(clip_board, DOWN, buff=0.22)
        icon_mut = VGroup(clip_board, clip_top, rep_lines, hi_letter, lbl_mut)

        # 2) Small plasmid ring labeled 'check cloned genes' (hollow center, NO fill!)
        plasmid = Circle(radius=0.78, stroke_color=TEMPLATE_BORDER, stroke_width=7.5, fill_opacity=0)
        insert_arc = Arc(radius=0.78, start_angle=0.25, angle=1.45, color=BASE_C, stroke_width=10.0, fill_opacity=0)
        lbl_clone = T("check\ncloned genes", size=24, color=TEXT, weight=BOLD, line_spacing=0.92).next_to(plasmid, DOWN, buff=0.45)
        icon_clone = VGroup(plasmid, insert_arc, lbl_clone)

        right_grp = VGroup(icon_mut, icon_clone).arrange(RIGHT, buff=0.65, aligned_edge=DOWN).move_to([3.35, -0.35, 0])

        # Dim overlays fade away in turn (preserves hollow strokes cleanly!)
        dim_l = Rectangle(width=left_grp.width + 0.5, height=left_grp.height + 0.5,
                          fill_color=WORKBENCH_BG, fill_opacity=0.62, stroke_width=0).move_to(left_grp)
        dim_r = Rectangle(width=right_grp.width + 0.5, height=right_grp.height + 0.5,
                          fill_color=WORKBENCH_BG, fill_opacity=0.62, stroke_width=0).move_to(right_grp)
        dim_l.set_z_index(10)
        dim_r.set_z_index(10)
        dim_l.layout_ok = True
        dim_r.layout_ok = True
        self.add(left_grp, right_grp, dim_l, dim_r)

        self.at("early human genome drafts")
        self.play(FadeOut(dim_l), run_time=0.85)

        self.at("confirm mutations")
        self.play(FadeOut(dim_r), run_time=0.85)
        self.finish()


# ------------------------------------------------------------------ SCENE 13: CLOSE
class S13Close(SpokenScene):
    def construct(self):
        self.add(workbench())
        badge = level_badge(3)
        self.add(badge)

        # Full HopLadder at frame left (here=3, Graduate)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3, x=-5.65, y_bottom=-2.45, spacing=1.42, text_w=4.9, hex_h=0.72,
            level_size=22, title_size=22, note_size=22,
        )

        # Four sorted stopped copies directly above compact matching 4-peak schematic trace
        copies = VGroup(
            copy_strip("A", tile_w=0.52, tile_h=0.44, gap=0.05, include_primer=True, primer_w=0.62, font_size=22),
            copy_strip("AC", tile_w=0.52, tile_h=0.44, gap=0.05, include_primer=True, primer_w=0.62, font_size=22),
            copy_strip("ACG", tile_w=0.52, tile_h=0.44, gap=0.05, include_primer=True, primer_w=0.62, font_size=22),
            copy_strip("ACGT", tile_w=0.52, tile_h=0.44, gap=0.05, include_primer=True, primer_w=0.62, font_size=22),
        ).arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to([3.05, 1.45, 0])

        P = Plot(
            box=(0.75, 5.65, -1.68, -0.02),
            xr=(0.0, 5.2), yr=(0.0, 1.15),
            xticks=(), yticks=(),
            color=TEXT, size=22, label_size=22, stroke=2.5,
        )
        peak_defs = [
            ("A", 1.1, 0.84, BASE_A),
            ("C", 2.2, 0.68, BASE_C),
            ("G", 3.3, 0.92, BASE_G),
            ("T", 4.4, 0.76, BASE_T),
        ]
        curves = VGroup(*[
            P.curve(lambda x, c=c, h=h: h * np.exp(-0.5 * ((x - c) / 0.25) ** 2), x0=c - 0.8, x1=c + 0.8, color=col, width=5)
            for _, c, h, col in peak_defs
        ])
        sc = scope_tag("schematic", size=22, color=TEXT).move_to([5.45, -3.22, 0])

        readout_box = RoundedRectangle(
            corner_radius=0.10, width=4.9, height=0.60,
            fill_color=ORDINARY_WHITE, fill_opacity=0.25, stroke_color=TEXT, stroke_width=2.0,
        ).move_to([3.20, -2.35, 0])
        readout_txt = T("new strand: A  C  G  T", size=24, color=DARK_INK, font=MONO, weight=BOLD).move_to(readout_box)
        readout_txt.set_opacity(0.0)

        self.at("sanger")
        r0 = lad.fill(0, "Stop copies; sort by length")
        self.play(ReplacementTransform(badge, lad), FadeIn(copies), FadeIn(P), FadeIn(curves), FadeIn(sc), FadeIn(readout_box), run_time=0.65)
        self.play(FadeIn(r0, shift=RIGHT * 0.12), run_time=0.32)

        self.at("reads")
        r1 = lad.fill(1, "Chain stoppers and dye colors")
        self.play(FadeIn(r1, shift=RIGHT * 0.12), run_time=0.35)

        self.at("by")
        r2 = lad.fill(2, "Read peaks as the new strand")
        self.play(FadeIn(r2, shift=RIGHT * 0.12), run_time=0.35)

        self.at("stopped")
        r3 = lad.fill(3, "Check controls and read limits")
        self.play(FadeIn(r3, shift=RIGHT * 0.12), run_time=0.35)

        self.at("reading their colored ends")
        sweep = RoundedRectangle(
            corner_radius=0.12, width=0.9, height=4.4,
            stroke_color=TEXT, stroke_width=3.6, fill_color=TEXT, fill_opacity=0.18,
        ).move_to([copies[0][-1].get_center()[0], 0.35, 0])
        sweep.layout_ok = True
        self.play(
            Create(sweep),
            readout_box.animate.set_fill(ORDINARY_WHITE, opacity=0.96),
            readout_txt.animate.set_opacity(1.0),
            run_time=0.25,
        )
        self.play(sweep.animate.move_to([copies[-1][-1].get_center()[0] + 0.15, 0.35, 0]), run_time=0.85, rate_func=smooth)
        self.play(FadeOut(sweep), run_time=0.22)
        self.finish()


# ------------------------------------------------------------------ SCENE 14: END CARD
class S14End(EndCard):
    LINE = "Sanger sequencing reads DNA by sorting\nstopped copies and reading their colored ends."
