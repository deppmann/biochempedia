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


def question_badge(text="Template 5' → 3'?", center=(0.9, -3.22, 0)):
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
        self.add(badge, btag)

        # Build stack of identical strands right away so frame is never empty
        tpl_seq = "TGCATG"
        stack = VGroup()
        for row_i in range(4):
            row = VGroup(*[template_tile(ch, w=0.72, h=0.64, font_size=26) for ch in tpl_seq])
            row.arrange(RIGHT, buff=0.08)
            row.move_to([0.9 + row_i * 0.14, 1.0 - row_i * 0.86, 0])
            stack.add(row)
        stack_lbl = T("many copies of one DNA region", size=28, color=TEMPLATE_BORDER, weight=BOLD).move_to([0.9, -2.25, 0])

        self.add(stack[0])
        self.at("start with many")
        badge_hop(self, badge, 1, run_time=0.6)

        self.at("many copies of one")
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.25) for r in stack[1:]], lag_ratio=0.14), FadeIn(stack_lbl), run_time=0.85)

        # Zoom onto one single strand running across the top
        main_tpl = VGroup(*[template_tile(ch, w=0.84, h=0.76, font_size=32) for ch in tpl_seq])
        main_tpl.arrange(RIGHT, buff=0.12).move_to([1.35, 1.45, 0])
        self.play(FadeOut(stack_lbl), FadeOut(stack[1:]), Transform(stack[0], main_tpl), run_time=0.85)
        strand = stack[0]

        # Primer pairs at the strand's left end
        primer = primer_bar(w=1.42, h=0.70, label_text="primer")
        primer_target = np.array([strand[0].get_center()[0] - 1.38, 0.35, 0])
        primer.move_to(primer_target + LEFT * 1.8)

        self.at("primer")
        self.play(primer.animate.move_to(primer_target), run_time=0.75, rate_func=smooth)

        # Copying enzyme sits cleanly to the RIGHT of the primer (no overlap!) and behind tiles
        enz_rect = RoundedRectangle(
            corner_radius=0.16, width=2.05, height=1.12,
            stroke_color=TEXT, stroke_width=3.0,
            fill_color=ENZYME_PURPLE, fill_opacity=0.92,
        )
        enz_lbl = T("copying\nenzyme", size=24, color=TEXT, weight=BOLD, line_spacing=0.85).move_to(enz_rect)
        enzyme = VGroup(enz_rect, enz_lbl)
        enzyme.set_z_index(-2)
        enz_start = np.array([primer.get_right()[0] + enz_rect.width / 2 + 0.22, 0.35, 0])
        enzyme.move_to(enz_start + DOWN * 1.4)

        dir_arrow = Arrow(
            [primer.get_right()[0] + 0.14, -0.66, 0],
            [primer.get_right()[0] + 2.55, -0.66, 0],
            buff=0, color=TEXT, stroke_width=4.0, max_tip_length_to_length_ratio=0.14,
        )
        dir_arrow.layout_ok = True

        self.at("copying enzyme")
        self.play(enzyme.animate.move_to(enz_start), GrowArrow(dir_arrow), run_time=0.75, rate_func=smooth)

        # Add matching pale tiles one by one: opposite T, G, C -> A, C, G
        copy_pos_x = [strand[i].get_center()[0] for i in range(4)]
        t_a = notched_tile("A", w=0.80, h=0.70, stopper=False)
        t_c = notched_tile("C", w=0.80, h=0.70, stopper=False)
        t_g = notched_tile("G", w=0.80, h=0.70, stopper=False)
        for tt in (t_a, t_c, t_g):
            tt.set_z_index(2)
        dna_lbl = T("DNA letters", size=26, color=ORDINARY_WHITE, weight=BOLD).move_to([copy_pos_x[1], -1.28, 0])

        self.at("matching letters")
        t_a.move_to([copy_pos_x[0], -0.95, 0])
        enz_after_a = np.array([copy_pos_x[0] + 0.45 + enz_rect.width / 2 + 0.20, 0.35, 0])
        self.play(
            FadeIn(dna_lbl),
            t_a.animate.move_to([copy_pos_x[0], 0.35, 0]),
            enzyme.animate.move_to(enz_after_a),
            run_time=0.6,
        )

        # Pairing inset: A with T, G with C
        inset_box = RoundedRectangle(
            corner_radius=0.12, width=3.15, height=1.18,
            stroke_color=TEMPLATE_BORDER, stroke_width=2.6,
            fill_color=TEMPLATE_FILL, fill_opacity=0.95,
        ).move_to([3.8, -2.55, 0])
        inset_t1 = T("A – T", size=28, color=TEXT, font=MONO, weight=BOLD)
        inset_t2 = T("G – C", size=28, color=TEXT, font=MONO, weight=BOLD)
        inset_rows = VGroup(inset_t1, inset_t2).arrange(DOWN, buff=0.10).move_to(inset_box)
        inset = VGroup(inset_box, inset_rows)

        self.at("A with T")
        self.play(FadeIn(inset_box), FadeIn(inset_t1), run_time=0.45)

        self.at("G with C")
        t_c.move_to([copy_pos_x[1], 0.35, 0])
        t_g.move_to([copy_pos_x[2], 0.35, 0])
        enz_after_g = np.array([copy_pos_x[2] + 0.45 + enz_rect.width / 2 + 0.20, 0.35, 0])
        self.play(
            FadeIn(inset_t2),
            FadeIn(t_c, shift=UP * 0.35),
            FadeIn(t_g, shift=UP * 0.35),
            enzyme.animate.move_to(enz_after_g),
            run_time=0.8,
        )

        # Rare dideoxynucleotide tile joins opposite A (slot 3 -> T stopper, flat back!)
        stopper_x = copy_pos_x[3]
        stopper = notched_tile("T", w=0.80, h=0.70, stopper=True)
        stopper.set_z_index(2)
        stopper.move_to([stopper_x, -0.95, 0])
        stop_lbl = T("dideoxynucleotide", size=26, color=BASE_T, weight=BOLD).move_to([stopper_x - 0.1, -1.78, 0])
        enz_after_t = np.array([stopper_x + 0.45 + enz_rect.width / 2 + 0.20, 0.35, 0])

        self.at("dideoxynucleotides")
        self.play(
            FadeOut(dna_lbl),
            FadeIn(stop_lbl),
            stopper.animate.move_to([stopper_x, 0.35, 0]),
            enzyme.animate.move_to(enz_after_t),
            run_time=0.85,
        )

        # Flash missing notch (flat back), enzyme steps back, next pale tile bounces off cleanly!
        flat_back = Line(
            [stopper.get_right()[0], stopper.get_bottom()[1] + 0.04, 0],
            [stopper.get_right()[0], stopper.get_top()[1] - 0.04, 0],
            color=TEXT, stroke_width=7.5,
        )
        next_tile = notched_tile("A", w=0.80, h=0.70, stopper=False)
        next_tile.set_z_index(4)
        next_tile.move_to([stopper.get_right()[0] + 0.56, -0.82, 0])

        self.at("attachment point")
        self.play(
            Create(flat_back),
            Indicate(flat_back, color=TEXT, scale_factor=1.35),
            enzyme.animate.shift(RIGHT * 1.15),
            run_time=0.55,
        )
        self.play(next_tile.animate.move_to([stopper.get_right()[0] + 0.56, 0.35, 0]), run_time=0.35)
        self.play(next_tile.animate.shift(RIGHT * 0.25 + DOWN * 1.1).set_opacity(0.0), run_time=0.45)

        self.at("copying stops")
        self.play(
            FadeOut(dir_arrow),
            enzyme.animate.shift(RIGHT * 0.85 + DOWN * 1.25).set_opacity(0.0),
            FadeOut(inset),
            run_time=0.85,
        )
        self.finish()


# ------------------------------------------------------------------ SCENE 4: HIGH SCHOOL SORT
class S04HsSort(SpokenScene):
    def construct(self):
        self.add(workbench())
        badge = level_badge(1)
        btag = blood_sample_tag()
        self.add(badge, btag)

        tpl_seq = "TGCA"
        row_ys = [1.62, 0.56, -0.50, -1.56]
        copy_seqs = ["A", "AC", "ACG", "ACGT"]
        template_rows = VGroup()
        copies = VGroup()

        for y, cseq in zip(row_ys, copy_seqs):
            trow = VGroup(*[template_tile(ch, w=0.64, h=0.44, font_size=22) for ch in tpl_seq])
            trow.arrange(RIGHT, buff=0.08).move_to([0.05, y + 0.28, 0])
            template_rows.add(trow)

            parts = VGroup(primer_bar(w=0.92, h=0.44))
            for ch in cseq:
                parts.add(copy_tile(ch, w=0.64, h=0.44, stopped=False, font_size=22))
            parts.arrange(RIGHT, buff=0.08)
            parts.move_to([trow[0].get_left()[0] - (0.92 + 0.08) + parts.width / 2, y - 0.26, 0])
            copies.add(parts)
        copies.set_z_index(5)

        self.play(FadeIn(template_rows), run_time=0.5)
        self.at("stop at random spots")
        for c in copies:
            self.play(FadeIn(c, shift=RIGHT * 0.25), run_time=0.45)

        self.at("covering every position")
        pos_lbl = T("every position\ncovered", size=28, color=TEXT, weight=BOLD, line_spacing=0.95).move_to([4.15, 0.05, 0])
        self.play(FadeIn(pos_lbl), run_time=0.45)

        self.at("dye color")
        color_anims = []
        for c, cseq in zip(copies, copy_seqs):
            end_ch = cseq[-1]
            old_t = c[-1]
            new_t = copy_tile(end_ch, w=0.64, h=0.44, stopped=True, font_size=22).move_to(old_t)
            color_anims.append(Transform(old_t, new_t))
        self.play(*color_anims, FadeOut(pos_lbl), run_time=0.9)

        self.play(FadeOut(template_rows), run_time=0.5)

        # Horizontal gel-filled tube strictly behind copies (z_index = -5)
        tube = gel_tube(x0=-5.2, x1=5.2, y=-0.15, h=3.25, n_mesh=18)
        tube_lbl = T("gel-filled tube", size=28, color=TEXT, weight=BOLD).next_to(tube, UP, buff=0.18)
        plus_sign = T("+", size=48, color=TEXT, weight=BOLD).next_to(tube, RIGHT, buff=0.22)
        field_arrow = Arrow([-3.0, -2.15, 0], [3.0, -2.15, 0], buff=0, color=TEXT, stroke_width=4.0)
        field_arrow.layout_ok = True
        field_lbl = T("electric field", size=28, color=TEXT, weight=BOLD).next_to(field_arrow, DOWN, buff=0.14)
        sc = scope_tag("schematic", size=24, color=TEXT)

        self.at("electric field")
        self.play(
            FadeIn(tube), FadeIn(tube_lbl), FadeIn(plus_sign),
            GrowArrow(field_arrow), FadeIn(field_lbl), FadeIn(sc),
            run_time=0.75,
        )

        tube_ys = [0.90, 0.20, -0.50, -1.20]
        align_anims = [c.animate.move_to([-4.78 + c.width / 2, ty, 0]) for c, ty in zip(copies, tube_ys)]
        self.play(*align_anims, run_time=0.7)

        self.at("slows longer copies more")
        t_mig = ValueTracker(0.0)
        start_xs = [c.get_center()[0] for c in copies]
        lengths = [1, 2, 3, 4]
        v0 = 1.65
        for c, sx, L, ty in zip(copies, start_xs, lengths, tube_ys):
            speed = v0 / (1.0 + 0.55 * L)
            c.add_updater(lambda m, dt, x0=sx, v=speed, y0=ty: m.move_to([x0 + v * t_mig.get_value(), y0, 0]))
        self.add(t_mig)
        dur = max(1.8, self.narration_s - self.elapsed())
        self.play(t_mig.animate.set_value(min(3.8, dur * 1.15)), run_time=dur - 0.15, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ SCENE 5: HIGH SCHOOL USES
class S05HsUses(SpokenScene):
    def construct(self):
        self.add(workbench())
        badge = level_badge(1)
        btag = blood_sample_tag()
        self.add(badge, btag)

        # 1. Clinical report clip (lines stop cleanly above the highlighted DNA letter!)
        clip_board = RoundedRectangle(
            corner_radius=0.14, width=2.45, height=2.75,
            stroke_color=TEXT, stroke_width=3.0, fill_color="#1D2430", fill_opacity=0.95,
        )
        clip_top = RoundedRectangle(
            corner_radius=0.06, width=0.95, height=0.34,
            stroke_color=GOLD, stroke_width=2.5, fill_color=GOLD, fill_opacity=0.85,
        ).next_to(clip_board, UP, buff=-0.16)
        rep_lines = VGroup(*[
            Line([-0.85, 0.78 - i * 0.38, 0], [0.85, 0.78 - i * 0.38, 0], color=GEL_FRAME, stroke_width=3.5)
            for i in range(3)
        ])
        hi_letter = copy_tile("A", w=0.66, h=0.66, stopped=True, font_size=28).move_to([0.0, -0.68, 0])
        lbl1 = T("clinical technician", size=28, color=TEXT, weight=BOLD).next_to(clip_board, DOWN, buff=0.28)
        icon1 = VGroup(clip_board, clip_top, rep_lines, hi_letter, lbl1).move_to([-4.15, -0.20, 0])

        # 2. Plasmid ring with 'cloned gene' cleanly BELOW the ring beside microtube
        plasmid = Circle(radius=0.72, stroke_color=TEMPLATE_BORDER, stroke_width=7.0, fill_opacity=0)
        insert_arc = Arc(radius=0.72, start_angle=0.2, angle=1.35, color=BASE_C, stroke_width=9.5)
        pl_lbl = T("cloned gene", size=22, color=TEMPLATE_BORDER, weight=BOLD).next_to(plasmid, DOWN, buff=0.16)
        pl_g = VGroup(plasmid, insert_arc, pl_lbl).move_to([-0.65, 0.12, 0])
        tube_body = Polygon(
            [-0.32, 0.55, 0], [0.32, 0.55, 0], [0.22, -0.35, 0], [0.0, -0.78, 0], [-0.22, -0.35, 0],
            stroke_color=TEXT, stroke_width=2.8, fill_color="#3E4C63", fill_opacity=0.6,
        )
        tube_cap = Rectangle(width=0.78, height=0.16, stroke_color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.7).next_to(tube_body, UP, buff=0)
        mtube = VGroup(tube_body, tube_cap).move_to([0.85, 0.22, 0])
        lbl2 = T("molecular biologist", size=28, color=TEXT, weight=BOLD).move_to([0.1, -1.72, 0])
        icon2 = VGroup(pl_g, mtube, lbl2).move_to([0.05, -0.15, 0])

        # 3. Sample vial with species tag
        vial = RoundedRectangle(
            corner_radius=0.12, width=0.92, height=1.85,
            stroke_color=TEXT, stroke_width=3.0, fill_color="#3E4C63", fill_opacity=0.55,
        )
        vcap = RoundedRectangle(
            corner_radius=0.05, width=1.08, height=0.26,
            stroke_color=PRIMER_ORANGE, stroke_width=2.5, fill_color=PRIMER_ORANGE, fill_opacity=0.95,
        ).next_to(vial, UP, buff=-0.04)
        stag_box = RoundedRectangle(
            corner_radius=0.08, width=1.22, height=0.64,
            stroke_color=GOLD, stroke_width=2.5, fill_color=TEMPLATE_FILL, fill_opacity=0.95,
        ).move_to([1.05, 0.15, 0])
        stag_txt = T("sp.", size=24, color=GOLD, weight=BOLD).move_to(stag_box)
        stag_line = Line(vial.get_right(), stag_box.get_left(), color=GOLD, stroke_width=2.4)
        lbl3 = T("field biologist", size=28, color=TEXT, weight=BOLD).move_to([0.35, -1.60, 0])
        icon3 = VGroup(vial, vcap, stag_line, stag_box, stag_txt, lbl3).move_to([4.15, -0.20, 0])

        self.at("clinical technicians")
        self.play(FadeIn(icon1, scale=0.82), run_time=0.65)
        self.at("molecular biologists")
        self.play(FadeIn(icon2, scale=0.82), run_time=0.65)
        self.at("field biologists")
        self.play(FadeIn(icon3, scale=0.82), run_time=0.65)

        self.wait(0.8)
        self.finish()


# ------------------------------------------------------------------ SCENE 6: COLLEGE READOUT
class S06ColReadout(SpokenScene):
    def construct(self):
        self.add(workbench())
        badge = level_badge(1)  # starts at High school so hop to College is seen
        btag = blood_sample_tag()
        self.add(badge, btag)

        tube = gel_tube(x0=-3.2, x1=5.5, y=2.05, h=1.18, n_mesh=14)
        beam_x = 3.55
        beam = Line([beam_x, 2.86, 0], [beam_x, 1.24, 0], color=TEXT, stroke_width=4.0)
        beam.layout_ok = True
        det_lbl = T("detector", size=26, color=TEXT, weight=BOLD).next_to(beam, RIGHT, buff=0.14).shift(UP * 0.62)

        P = Plot(
            box=(-3.1, 4.9, -1.75, 0.35),
            xr=(0.0, 5.2), yr=(0.0, 1.15),
            xticks=(), yticks=(),
            xlabel="shortest to longest",
            ylabel="dye signal",
            color=TEXT, size=22, label_size=24, stroke=3,
        )
        sc = scope_tag("schematic", size=24, color=TEXT)
        sc.move_to([5.65, -2.55, 0])

        peak_info = [
            ("A", 1.15, 0.88, 0.25, BASE_A),
            ("C", 2.25, 0.68, 0.25, BASE_C),
            ("G", 3.35, 0.94, 0.25, BASE_G),
            ("T", 4.45, 0.76, 0.25, BASE_T),
        ]

        # Four copies brought in one by one cleanly — zero overlapping tiles!
        copy_seqs = ["A", "AC", "ACG", "ACGT"]
        copies = []
        for cseq in copy_seqs:
            st = copy_strip(cseq, tile_w=0.48, tile_h=0.44, gap=0.05, include_primer=True, primer_w=0.58, font_size=22)
            st.move_to([-2.8 + st.width / 2, 2.05, 0])
            st.set_z_index(5)
            copies.append(st)

        self.at("a light beam")
        self.play(FadeIn(tube), Create(beam), FadeIn(P), FadeIn(sc), FadeIn(copies[0]), run_time=0.5)
        badge_hop(self, badge, 2, run_time=0.6)

        self.at("detector")
        self.play(FadeIn(det_lbl), run_time=0.35)

        x_prog = ValueTracker(0.0)
        live_curves = VGroup()
        for ch, cx, chh, cs, col in peak_info:
            fn = lambda x, cx=cx, chh=chh, cs=cs: chh * np.exp(-0.5 * ((x - cx) / cs) ** 2)
            live_curves.add(P.live_curve(fn, x_prog, color=col, width=6, x0=0.0))
        self.add(live_curves)

        self.at("plots the colors")
        for idx, (c, (ch, cx, chh, cs, col)) in enumerate(zip(copies, peak_info)):
            if idx > 0:
                self.play(FadeIn(c, shift=RIGHT * 0.25), run_time=0.22)
            shift_x = beam_x - c[-1].get_center()[0]
            self.play(
                c.animate.shift(RIGHT * shift_x),
                x_prog.animate.set_value(cx + 0.55),
                run_time=0.82,
                rate_func=linear,
            )
            flash = Circle(radius=0.34, stroke_color=col, stroke_width=5.0, fill_color=col, fill_opacity=0.35).move_to(c[-1])
            flash.layout_ok = True
            lbl = T(ch, size=28, color=col, font=MONO, weight=BOLD).move_to(P.pt(cx, chh) + UP * 0.24)
            self.add(flash)
            self.play(
                FadeOut(flash, scale=1.5),
                FadeIn(lbl),
                c.animate.shift(RIGHT * 1.15).set_opacity(0.0),
                run_time=0.34,
            )

        self.play(x_prog.animate.set_value(5.15), run_time=0.35)

        self.at("shortest copy ends")
        mini_stack = VGroup(
            copy_strip("A", tile_w=0.46, tile_h=0.42, gap=0.04, include_primer=True, primer_w=0.58, font_size=22),
            copy_strip("AC", tile_w=0.46, tile_h=0.42, gap=0.04, include_primer=True, primer_w=0.58, font_size=22),
            copy_strip("ACG", tile_w=0.46, tile_h=0.42, gap=0.04, include_primer=True, primer_w=0.58, font_size=22),
        ).arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to([-4.6, 0.2, 0])
        self.play(FadeOut(tube), FadeOut(beam), FadeOut(det_lbl), FadeIn(mini_stack, scale=0.85), run_time=0.65)

        self.at("first new base")
        self.play(Indicate(mini_stack[0][-1], color=BASE_A, scale_factor=1.35), run_time=0.65)

        self.at("5' to 3'")
        ns_bar = Rectangle(
            width=6.9, height=0.22,
            fill_color=ORDINARY_WHITE, fill_opacity=0.92, stroke_width=0,
        ).move_to([0.9, -2.55, 0])
        ns_bar_arrow = Arrow([-2.55, -2.90, 0], [4.35, -2.90, 0], buff=0, color=ORDINARY_WHITE, stroke_width=3.6)
        ns_bar_lbl = T("new strand: 5' → 3'", size=26, color=ORDINARY_WHITE, weight=BOLD).next_to(ns_bar_arrow, DOWN, buff=0.10)
        self.play(GrowFromEdge(ns_bar, LEFT), GrowArrow(ns_bar_arrow), FadeIn(ns_bar_lbl), run_time=0.95)
        self.finish()


# ------------------------------------------------------------------ SCENE 7: COLLEGE PREDICT
class S07ColPredict(SpokenScene):
    def construct(self):
        pic = build_predict_picture()
        self.add(pic["wb"], level_badge(2))
        self.add(pic["plot"], pic["curves"], pic["peak_labels"], pic["new_arrow"], pic["new_lbl"], pic["scope"])

        self.at("template")
        self.play(FadeIn(pic["tpl_slots"], shift=LEFT * 0.2), run_time=0.65)

        self.at("opposite way")
        self.play(
            GrowArrow(pic["tpl_arrow"]),
            FadeIn(pic["tpl_lbl"]),
            FadeIn(pic["tpl_3p"]),
            FadeIn(pic["tpl_5p"]),
            run_time=0.75,
        )

        self.at("three clear peaks")
        self.play(*[Indicate(lbl, scale_factor=1.25) for lbl in pic["peak_labels"]], run_time=0.85)

        self.at("matching template bases")
        qcard = question_badge("Template 5' → 3'?")
        self.play(FadeIn(pic["pair_key"]), FadeIn(qcard, shift=UP * 0.15), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ SCENE 8: SILENT PREDICT PAUSE
class S08Pause(NarratedScene):
    """Hold the exact predict picture still for 4.5 s with a thin sweeping bottom bar."""

    def construct(self):
        pic = build_predict_picture()
        self.add(
            pic["wb"],
            pic["plot"], pic["curves"], pic["peak_labels"],
            pic["tpl_slots"], pic["tpl_lbl"], pic["tpl_3p"], pic["tpl_5p"], pic["tpl_arrow"],
            pic["new_arrow"], pic["new_lbl"],
            pic["pair_key"], pic["scope"],
            question_badge("Template 5' → 3'?"),
        )
        bar_w = 12.2
        bar_bg = Line([-bar_w / 2, -3.72, 0], [bar_w / 2, -3.72, 0], color=GEL_FRAME, stroke_width=5.0)
        bar_bg.layout_ok = True
        prog = ValueTracker(0.001)
        bar_fg = always_redraw(lambda: Line(
            [-bar_w / 2, -3.72, 0],
            [-bar_w / 2 + bar_w * prog.get_value(), -3.72, 0],
            color=GOLD, stroke_width=5.5,
        ))
        self.add(bar_bg, bar_fg)
        self.play(prog.animate.set_value(1.0), run_time=4.5, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ SCENE 9: COLLEGE ANSWER
class S09ColAnswer(SpokenScene):
    def construct(self):
        pic = build_predict_picture()
        self.add(
            pic["wb"],
            level_badge(2),
            pic["plot"], pic["curves"], pic["peak_labels"],
            pic["tpl_slots"], pic["tpl_lbl"], pic["tpl_3p"], pic["tpl_5p"], pic["tpl_arrow"],
            pic["new_arrow"], pic["new_lbl"],
            pic["pair_key"], pic["scope"],
        )
        qcard = question_badge("Template 5' → 3'?")
        self.add(qcard)

        self.at("C, G, T")
        ans_q = question_badge("Answer: 5'-CGT-3'")
        self.play(swap(qcard, ans_q, run_time=0.6))

        # Pale white new-strand bar cleanly BETWEEN peaks and template row, wide enough for all 3 letters!
        nby = pic["new_bar_y"]
        xs = pic["slot_positions"]
        new_bar_box = RoundedRectangle(
            corner_radius=0.10, width=6.2, height=0.64,
            fill_color=ORDINARY_WHITE, fill_opacity=0.96, stroke_color=TEXT, stroke_width=2.0,
        ).move_to([xs[1], nby, 0])
        new_bar_box.set_z_index(-1)
        new_letters = VGroup()
        for ch, sx in zip(["A", "C", "G"], xs):
            t = T(ch, size=32, color=DARK_INK, font=MONO, weight=BOLD).move_to([sx, nby, 0])
            t.set_z_index(4)
            new_letters.add(t)
        lbl_5p_new = M("5'", size=26, color=ORDINARY_WHITE).next_to(new_bar_box, LEFT, buff=0.18)
        lbl_3p_new = M("3'", size=26, color=ORDINARY_WHITE).next_to(new_bar_box, RIGHT, buff=0.18)

        self.at("copied bases")
        self.play(FadeIn(new_bar_box), FadeIn(lbl_5p_new), FadeIn(lbl_3p_new), run_time=0.35)
        for src_lbl, dst_lbl in zip(pic["peak_labels"], new_letters):
            fly = src_lbl.copy().set_z_index(4)
            self.play(ReplacementTransform(fly, dst_lbl), run_time=0.55)

        self.at("pairing gives")
        fill_defs = [("T", BASE_T), ("G", BASE_G), ("C", BASE_C)]
        for slot, (ch, col) in zip(pic["tpl_slots"], fill_defs):
            new_l = T(ch, size=32, color=col, font=MONO, weight=BOLD).move_to(slot.box)
            self.play(
                FadeOut(slot.lab, run_time=0.18),
                FadeIn(new_l, run_time=0.30),
                slot.box.animate.set_stroke(col, width=3.5),
            )
            slot.lab = new_l

        # White reading cursor starts at template 5' end (right) and sweeps left
        self.at("starting at its")
        cursor = RoundedRectangle(
            corner_radius=0.10, width=1.08, height=0.92,
            stroke_color=TEXT, stroke_width=4.2, fill_opacity=0,
        ).move_to(pic["tpl_slots"][-1].get_center())
        cursor.layout_ok = True
        ans_line = T("5' → 3' template:", size=24, color=TEXT, weight=BOLD).move_to([-5.0, -1.62, 0])
        self.play(Create(cursor), FadeIn(ans_line), run_time=0.45)

        self.at("5' end gives")
        for idx, (slot_idx, ch, col) in enumerate([(2, "C", BASE_C), (1, "G", BASE_G), (0, "T", BASE_T)]):
            self.play(cursor.animate.move_to(pic["tpl_slots"][slot_idx].get_center()), run_time=0.50)
            ot = T(ch, size=32, color=col, font=MONO, weight=BOLD).move_to([-5.65 + idx * 0.65, -2.28, 0])
            self.play(TransformFromCopy(pic["tpl_slots"][slot_idx].lab, ot), run_time=0.45)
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
        sc.move_to([5.65, -3.15, 0])
        self.add(sc)

        # Slightly lower plot top (0.35) so brackets & labels sit cleanly above 'dye signal'
        P = Plot(
            box=(-5.9, 5.9, -1.75, 0.35),
            xr=(0.0, 12.0), yr=(0.0, 1.15),
            xticks=(), yticks=(),
            ylabel="dye signal",
            color=TEXT, size=22, label_size=24, stroke=3,
        )
        rng = np.random.default_rng(11)
        colors_cycle = [BASE_A, BASE_C, BASE_G, BASE_T]

        traces = VGroup()
        for ch_i, col in enumerate(colors_cycle):
            pts = []
            for x in np.linspace(0.05, 11.9, 260):
                y = 0.0
                if x < 2.2:
                    for c in [0.4, 0.85, 1.25, 1.7, 2.0]:
                        y += 0.55 * np.exp(-0.5 * ((x - (c + 0.08 * ch_i)) / 0.24) ** 2)
                elif x <= 9.2:
                    for idx, c in enumerate(np.linspace(2.6, 8.9, 14)):
                        if idx % 4 == ch_i:
                            y += (0.72 + 0.16 * np.sin(idx * 1.7)) * np.exp(-0.5 * ((x - c) / 0.14) ** 2)
                else:
                    for idx, c in enumerate(np.linspace(9.6, 11.6, 5)):
                        if idx % 4 == ch_i:
                            fade = max(0.18, 0.75 - 0.14 * idx)
                            sig = 0.22 + 0.09 * idx
                            y += fade * np.exp(-0.5 * ((x - c) / sig) ** 2)
                pts.append(P.pt(x, np.clip(y + 0.02 * rng.uniform(0, 1), 0.01, 1.05)))
            m = VMobject(stroke_color=col, stroke_width=4.0, fill_opacity=0)
            m.set_points_as_corners(pts)
            traces.add(m)

        self.play(FadeIn(P), Create(traces), run_time=0.95)

        self.at("first few dozen bases")
        b1 = make_bracket_u(P.pt(0.1, 0)[0], P.pt(2.2, 0)[0], 1.12)
        b1_lbl = T("First few dozen bases", size=24, color=TEXT, weight=BOLD).move_to([(P.pt(0.1, 0)[0] + P.pt(2.2, 0)[0]) / 2 + 0.25, 1.44, 0])
        self.play(Create(b1), FadeIn(b1_lbl), run_time=0.65)

        self.at("800 to 1")
        b2 = make_bracket_u(P.pt(2.4, 0)[0], P.pt(9.2, 0)[0], 1.12)
        b2_lbl = T("Up to ~800–1,000 bases", size=28, color=TEXT, weight=BOLD).move_to([(P.pt(2.4, 0)[0] + P.pt(9.2, 0)[0]) / 2, 1.44, 0])
        self.play(Create(b2), FadeIn(b2_lbl), run_time=0.7)

        self.wait(1.0)
        self.at("pieced into a genome")
        self.play(FadeOut(VGroup(P, traces, b1, b1_lbl, b2, b2_lbl)), run_time=0.6)

        genome_bar = RoundedRectangle(
            corner_radius=0.10, width=11.4, height=0.95,
            stroke_color=TEMPLATE_BORDER, stroke_width=3.2,
            fill_color=TEMPLATE_FILL, fill_opacity=1.0,
        ).move_to([0.0, -0.35, 0])
        genome_lbl = T("genome", size=28, color=TEMPLATE_BORDER, weight=BOLD).next_to(genome_bar, UP, buff=1.05)

        rep1 = Rectangle(width=2.6, height=0.91, stroke_color=TEXT, stroke_width=2.5, fill_color="#3B4B62", fill_opacity=0.85).move_to([-2.4, -0.35, 0])
        rep2 = Rectangle(width=2.6, height=0.91, stroke_color=TEXT, stroke_width=2.5, fill_color="#3B4B62", fill_opacity=0.85).move_to([2.4, -0.35, 0])
        hatches = VGroup()
        for r in (rep1, rep2):
            for k in range(-4, 5):
                x0 = r.get_center()[0] + k * 0.25
                ln = Line([x0 - 0.14, r.get_bottom()[1] + 0.04, 0], [x0 + 0.14, r.get_top()[1] - 0.04, 0],
                          color=TEXT, stroke_width=1.6, stroke_opacity=0.45)
                ln.layout_ok = True
                hatches.add(ln)

        flanks = VGroup(
            T("AT", size=24, color=TEMPLATE_BORDER, font=MONO, weight=BOLD).move_to([-4.6, -0.35, 0]),
            T("GG", size=24, color=TEMPLATE_BORDER, font=MONO, weight=BOLD).move_to([0.0, -0.35, 0]),
            T("CA", size=24, color=TEMPLATE_BORDER, font=MONO, weight=BOLD).move_to([4.6, -0.35, 0]),
        )
        self.play(FadeIn(genome_bar), FadeIn(rep1), FadeIn(rep2), FadeIn(hatches), FadeIn(flanks), FadeIn(genome_lbl), run_time=0.85)

        short_read = RoundedRectangle(
            corner_radius=0.08, width=1.82, height=0.52,
            fill_color=ORDINARY_WHITE, fill_opacity=0.96, stroke_color=TEXT, stroke_width=2.2,
        )
        sr_lbl = T("short read", size=22, color=DARK_INK, weight=BOLD).move_to(short_read)
        read_g = VGroup(short_read, sr_lbl).move_to([0.0, -1.75, 0])
        read_g.set_z_index(6)

        self.at("two identical stretches")
        self.play(FadeIn(read_g, shift=UP * 0.2), run_time=0.45)

        q1 = T("?", size=44, color=TEXT, font=MONO, weight=BOLD).move_to([-2.4, 0.58, 0])
        q2 = T("?", size=44, color=TEXT, font=MONO, weight=BOLD).move_to([2.4, 0.58, 0])

        # Center cleanly INSIDE each repeated stretch (no straddling!)
        self.play(read_g.animate.move_to([-2.4, -0.35, 0]), run_time=0.65)
        self.play(FadeIn(q1), run_time=0.25)
        self.at("cannot be placed")
        self.play(read_g.animate.move_to([2.4, -0.35, 0]), run_time=0.65)
        self.play(FadeIn(q2), run_time=0.25)
        self.finish()


# ------------------------------------------------------------------ SCENE 12: GRADUATE ENABLED
class S12GradEnabled(SpokenScene):
    def construct(self):
        self.add(workbench())
        self.add(level_badge(3))

        # 1. Tiny genome bar assembled from overlapping short read tiles, with small visible gaps
        g_bg = Line([-1.25, 0.0, 0], [1.25, 0.0, 0], color=TEMPLATE_BORDER, stroke_width=6.0)
        reads = VGroup(
            Rectangle(width=0.66, height=0.22, fill_color=ORDINARY_WHITE, fill_opacity=0.95, stroke_width=0).move_to([-0.92, 0.34, 0]),
            Rectangle(width=0.66, height=0.22, fill_color=ORDINARY_WHITE, fill_opacity=0.95, stroke_width=0).move_to([-0.46, 0.62, 0]),
            Rectangle(width=0.66, height=0.22, fill_color=ORDINARY_WHITE, fill_opacity=0.95, stroke_width=0).move_to([0.50, 0.34, 0]),
            Rectangle(width=0.66, height=0.22, fill_color=ORDINARY_WHITE, fill_opacity=0.95, stroke_width=0).move_to([0.92, 0.62, 0]),
        )
        lbl1 = T("human genome\ndrafts", size=26, color=TEXT, weight=BOLD, line_spacing=0.92).move_to([0.0, -0.95, 0])
        icon1 = VGroup(g_bg, reads, lbl1).move_to([-4.35, -0.30, 0])

        # 2. Two aligned DNA strips with a single highlighted difference tick (behind tiles)
        strip_a = VGroup(*[template_tile(ch, w=0.52, h=0.46, font_size=22) for ch in "ACGT"]).arrange(RIGHT, buff=0.06)
        strip_b = VGroup(*[template_tile(ch, w=0.52, h=0.46, font_size=22) for ch in "ATGT"]).arrange(RIGHT, buff=0.06)
        pair_g = VGroup(strip_a, strip_b).arrange(DOWN, buff=0.28)
        diff_tick = SurroundingRectangle(VGroup(strip_a[1], strip_b[1]), color=GOLD, stroke_width=3.6, buff=0.08, corner_radius=0.08)
        diff_tick.set_z_index(-1)
        diff_tick.layout_ok = True
        lbl2 = T("comparative\ngenomics", size=26, color=TEXT, weight=BOLD, line_spacing=0.92).next_to(pair_g, DOWN, buff=0.38)
        icon2 = VGroup(diff_tick, pair_g, lbl2).move_to([0.0, -0.30, 0])

        # 3. Small test tube labeled 'genetic testing'
        t_body = RoundedRectangle(
            corner_radius=0.22, width=0.82, height=1.85,
            stroke_color=TEXT, stroke_width=3.0, fill_color="#3E4C63", fill_opacity=0.55,
        )
        t_liq = RoundedRectangle(
            corner_radius=0.16, width=0.68, height=0.72,
            stroke_width=0, fill_color=BLOOD_CRIMSON, fill_opacity=0.85,
        ).align_to(t_body, DOWN).shift(UP * 0.08)
        t_cap = Rectangle(width=0.98, height=0.20, stroke_color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.85).next_to(t_body, UP, buff=0)
        lbl3 = T("genetic\ntesting", size=26, color=TEXT, weight=BOLD, line_spacing=0.92).next_to(t_body, DOWN, buff=0.32)
        icon3 = VGroup(t_body, t_liq, t_cap, lbl3).move_to([4.35, -0.30, 0])

        self.at("human genome drafts")
        self.play(FadeIn(icon1, scale=0.82), run_time=0.65)
        self.at("comparative genomics")
        self.play(FadeIn(icon2, scale=0.82), run_time=0.65)
        self.at("genetic testing")
        self.play(FadeIn(icon3, scale=0.82), run_time=0.65)
        self.wait(0.6)
        self.finish()


# ------------------------------------------------------------------ SCENE 13: CLOSE
class S13Close(SpokenScene):
    def construct(self):
        self.add(workbench())
        badge = level_badge(3)
        self.add(badge)

        # Full HopLadder at frame left (here=3, Graduate) with text_w=5.0 so all titles stay >= 22 pt
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3, x=-5.65, y_bottom=-2.45, spacing=1.42, text_w=5.0, hex_h=0.72,
            level_size=22, title_size=22, note_size=22,
        )

        tpl_row = VGroup(*[template_tile("?", w=0.84, h=0.76, font_size=30) for _ in range(4)])
        tpl_row.arrange(RIGHT, buff=0.14).move_to([3.35, 1.35, 0])
        tpl_3p = M("3'", size=28, color=TEMPLATE_BORDER).next_to(tpl_row, LEFT, buff=0.18)
        tpl_5p = M("5'", size=28, color=TEMPLATE_BORDER).next_to(tpl_row, RIGHT, buff=0.18)

        copies = VGroup(
            copy_strip("A", tile_w=0.66, tile_h=0.52, gap=0.06),
            copy_strip("AC", tile_w=0.66, tile_h=0.52, gap=0.06),
            copy_strip("ACG", tile_w=0.66, tile_h=0.52, gap=0.06),
            copy_strip("ACGT", tile_w=0.66, tile_h=0.52, gap=0.06),
        ).arrange(DOWN, buff=0.16, aligned_edge=LEFT).move_to([3.35, -0.75, 0])

        # Use ReplacementTransform so lad itself is on screen and lad.fill() moves lad.levels[i] upward!
        self.at("sanger")
        r0 = lad.fill(0, "Stop copies; sort by length")
        self.play(ReplacementTransform(badge, lad), FadeIn(tpl_row), FadeIn(tpl_3p), FadeIn(tpl_5p), FadeIn(copies), run_time=0.65)
        self.play(FadeIn(r0, shift=RIGHT * 0.12), run_time=0.35)

        self.at("reads")
        r1 = lad.fill(1, "Chain stoppers and dye colors")
        self.play(FadeIn(r1, shift=RIGHT * 0.12), run_time=0.4)

        self.at("by")
        r2 = lad.fill(2, "Pair and reverse peak sequence")
        self.play(FadeIn(r2, shift=RIGHT * 0.12), run_time=0.4)

        self.at("stopped")
        r3 = lad.fill(3, "Check controls and read limits")
        self.play(FadeIn(r3, shift=RIGHT * 0.12), run_time=0.4)

        self.at("reading their colored ends")
        self.play(FadeOut(copies), run_time=0.25)
        pair_defs = [("T", BASE_T), ("G", BASE_G), ("C", BASE_C), ("A", BASE_A)]
        pair_anims = []
        new_labs = []
        for tile, (ch, col) in zip(tpl_row, pair_defs):
            nl = T(ch, size=30, color=col, font=MONO, weight=BOLD).move_to(tile.box)
            new_labs.append(nl)
            pair_anims.append(
                AnimationGroup(
                    FadeOut(tile.lab, run_time=0.16),
                    FadeIn(nl, run_time=0.20),
                    tile.box.animate(run_time=0.20).set_stroke(col, width=3.5),
                )
            )
        self.play(LaggedStart(*pair_anims, lag_ratio=0.35), run_time=0.55)
        for tile, nl in zip(tpl_row, new_labs):
            tile.remove(tile.lab)
            tile.add(nl)
            tile.lab = nl

        cursor = RoundedRectangle(
            corner_radius=0.10, width=0.98, height=0.92,
            stroke_color=TEXT, stroke_width=4.0, fill_opacity=0,
        ).move_to(tpl_row[-1].get_center())
        cursor.layout_ok = True
        self.play(Create(cursor), run_time=0.15)
        self.play(cursor.animate.move_to(tpl_row[0].get_center()), run_time=0.62, rate_func=smooth)
        self.finish()


# ------------------------------------------------------------------ SCENE 14: END CARD
class S14End(EndCard):
    LINE = "Sanger sequencing reads DNA by sorting\nstopped copies and reading their colored ends."
