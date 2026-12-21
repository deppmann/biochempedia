"""
Radioligand Binding, From Coat Hooks to Controls
================================================

COLOUR MAP (one colour per concept, kept identical across every scene):
- GOLD   (#D4A843) : target receptor cups, current ladder rung & level name
- TEAL   (#3FB8C0) : radioligand (dot + radiating tick ring; glowing coats in closet analogy;
                     specific binding bar/curve; ligand A; equilibrium curve)
- GREY   (#88929E) : tissue slice, cell membranes, non-target pockets, filter slab, nonspecific
                     binding (random sticking)
- ORANGE (#E07B39) : excess unlabeled competitor molecules (round dot, NO tick ring)
- PURPLE (#A78BFA) : second radioligand B (Kd = 20 nM)
- BLUE   (#5B9BD5) : wash buffer droplets
- GREEN  (#4EBE80) : intracellular signaling cascade & cellular response curve
- RED    (#E05A5A) : control failure warnings ("too soon" curve, stop tick, "free < added")
- WHITE  (TEXT)    : reference lines (Bmax, 1/2 Bmax), neutral labels

ONE PICTURE OF THE WORLD:
A GRAY cell membrane lined with GOLD cup-shaped receptor pockets that bind TEAL radioligand
dots (with radiating tick rings marking radioactivity). That same membrane-and-cup unit is
zoomed in the hook, filtered and washed in High school, filled along computed saturation curves
in College, tested for time and depletion controls plus downstream amplification in Graduate,
and recalled beside the full HopLadder at the close.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
- s00_g7_hook       : tissue slice zooms smoothly into a GRAY membrane strip with GOLD cups
                      and dim GRAY pockets; dashed outlines pulse around GOLD cups only as '?' pops in.
- s02_g7_analogy    : TEAL ticked dot slides into a GOLD cup and detector counter ticks 0 -> 1;
                      shifts into dark closet wall with 10 dashed GOLD hooks; 10 glowing TEAL coats
                      hang one by one while loose coats pile on floor; floor coats sweep off;
                      hung coats pulse as counter runs 1 -> 10 ("10 glows = 10 hooks").
- s03_hs_filter     : Hex hops Grade 7 -> High school. TEAL dots pour into tube and undergo
                      reversible dock/release with GOLD cups while schematic meter settles steady;
                      tube tips onto GRAY filter, BLUE wash carries free dots (plus 1 unbinding
                      dot) into waste flask below while stopwatch sweeps.
- s04_hs_specific   : Total filter zooms to show random membrane/filter sticking; matched tube
                      appears with ORANGE excess unlabeled dots replacing released TEAL dots in
                      GOLD cups; both filter; two schematic bars show total vs nonspecific;
                      matched GRAY segments fade out leaving TEAL specific binding.
- s05_hs_uses       : Specific-binding filter icon shrinks to top center and feeds three small
                      labeled icons popping in one per clause (assay plate, brain outline, vial).
- s06_col_saturation: Hex hops High school -> College. Five tubes of increasing TEAL density
                      slide off top as saturation plot draws computed nonspecific y = 0.6x and
                      specific y = 100x/(5+x) over x=0..80; 10 GOLD cups fill in step with curve
                      (half full at x=5, 9/10 at x=80); dashed WHITE Bmax at y=100.
- s07_col_predict   : Nonspecific line fades out; x ticks 0..80 nM appear; curve B (PURPLE,
                      y = 100x/(20+x)) draws toward Bmax; dashed 1/2 Bmax at y=50 with drop lines
                      at x=5 nM (A) and x=20 nM (B); question card appears.
- s09_col_kd        : Curve A thickens and dot at 5 nM pulses; Kd tags land at both feet;
                      arrow slides left along x axis ("lower Kd = tighter"); arithmetic builds
                      "20 ÷ 5 = 4" and "A: 4× tighter binding".
- s10_grad_controls : Hex hops College -> Graduate. Time-course plot draws computed TEAL
                      y = 1 - exp(-t) reaching plateau and dashed RED y = 1 - exp(-0.25t) cut by
                      RED stop tick at t=4; clears to two matched tubes (little membrane: bound <
                      about 10%; much membrane: free solution visibly thinned, RED "free < added").
- s11_grad_response : Intact cell binds TEAL on 3 of 10 GOLD cups, triggering branching GREEN
                      cascade that drives response meter to full while 7 cups stay empty; inset
                      grows into log-concentration plot comparing binding (Kd=5 nM) and amplified
                      response (EC50=0.3 nM); gap arrow pulses between midpoints.
- s12_grad_enabled  : Left receptor icon feeds three clause-timed small icons: brain with GOLD
                      opiate dots, two matched cell dishes (many vs few TEAL-ticked LDL spheres),
                      and GOLD cup where TEAL releases and ORANGE unlabeled dot takes its place.
- s13_close         : Corner badge expands smoothly into full HopLadder (here=3); four rung
                      titles fill on cues; right side shows membrane + compact saturation curve
                      with Bmax and Kd marks.
"""

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ concept colours
RECEPTOR_COL = GOLD
LIGAND_COL = TEAL
MEMBRANE_COL = "#88929E"
UNLABELED_COL = "#E07B39"
LIGAND_B_COL = "#A78BFA"
WASH_COL = "#5B9BD5"
RESPONSE_COL = "#4EBE80"
WARN_COL = "#E05A5A"
REF_COL = TEXT

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ level badge
def level_badge(level_index=0):
    """Mini HopLadder in top-left box x in [-6.3, -3.6], y in [1.7, 3.5].
    Four rungs, simplest at bottom; gold rung + Hex on current level; label in GOLD bold 32."""
    bx = -5.88
    y_bottom = 1.98
    spacing = 0.36
    half = 0.16
    top = y_bottom + 3 * spacing
    rails = VGroup(*[
        Line([bx + s * half, y_bottom - 0.10, 0], [bx + s * half, top + 0.24, 0],
             color=TEXT, stroke_width=2.6)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([bx - half, y_bottom + i * spacing, 0], [bx + half, y_bottom + i * spacing, 0],
             color=TEXT, stroke_width=3.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold_y = y_bottom + level_index * spacing
    gold_rung = Line([bx - half * 0.9, gold_y, 0], [bx + half * 0.9, gold_y, 0],
                     color=GOLD, stroke_width=4.2)
    gold_rung.layout_ok = True
    h = hex_mascot(0.38)
    h.layout_ok = True
    h.move_to([bx, gold_y + h.height / 2 + 0.02, 0])
    lab = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    lab.move_to([bx + half + 0.22, gold_y + 0.02, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold_rung, h, lab)
    g.rails = rails
    g.rungs = rungs
    g.gold_rung = gold_rung
    g.hex = h
    g.label = lab
    g.bx = bx
    g.y_bottom = y_bottom
    g.spacing = spacing
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung, gold moving up, label swapping, subtle 1.15x pulse."""
    old_y = badge.y_bottom + badge.level_index * badge.spacing
    new_y = badge.y_bottom + new_level * badge.spacing
    badge.level_index = new_level
    new_lab = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_lab.move_to([badge.bx + 0.16 + 0.22, new_y + 0.02, 0], aligned_edge=LEFT)
    old_lab = badge.label
    badge.label = new_lab
    badge.submobjects[-1] = new_lab
    # Keep badge on top of scene
    center_anchor = badge.get_center().copy()
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to([badge.bx, new_y + badge.hex.height / 2 + 0.02, 0]),
        badge.gold_rung.animate.move_to([badge.bx, new_y, 0]),
        FadeOut(old_lab, run_time=run_time * 0.4),
        FadeIn(new_lab, run_time=run_time * 0.5),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.play(
        badge.animate.scale(1.12, about_point=badge.get_corner(UL)),
        rate_func=there_and_back,
        run_time=0.22,
    )
    return badge


# ------------------------------------------------------------------ shared physical parts
def receptor_cup(color=RECEPTOR_COL, width=0.46, height=0.30, stroke_width=4.0):
    """Plain U-shaped receptor cup opening UP."""
    hw, h = width / 2, height
    pts = [
        np.array([-hw, h, 0]),
        np.array([-hw, h * 0.35, 0]),
        np.array([-hw * 0.55, 0, 0]),
        np.array([hw * 0.55, 0, 0]),
        np.array([hw, h * 0.35, 0]),
        np.array([hw, h, 0]),
    ]
    m = VMobject(stroke_color=color, stroke_width=stroke_width, fill_opacity=0)
    m.set_points_as_corners(pts)
    m.set_cap_style(CapStyleType.ROUND)
    m.joint_type = LineJointType.ROUND
    return m


def alt_pocket(color=MEMBRANE_COL, width=0.44, height=0.26, stroke_width=3.0):
    """Dim non-target pocket with a distinct triangular/flat shape."""
    hw, h = width / 2, height
    pts = [
        np.array([-hw, h, 0]),
        np.array([0, 0, 0]),
        np.array([hw, h, 0]),
    ]
    m = VMobject(stroke_color=color, stroke_width=stroke_width, fill_opacity=0)
    m.set_points_as_corners(pts)
    m.set_stroke(opacity=0.55)
    return m


def radioligand_dot(radius=0.11, color=LIGAND_COL, n_ticks=6, tick_len=0.07):
    """TEAL dot with radiating tick ring (the film's symbol for radioactivity)."""
    core = Dot(ORIGIN, radius=radius, color=color, stroke_width=0)
    ticks = VGroup()
    for i in range(n_ticks):
        ang = i * TAU / n_ticks + 0.3
        d = np.array([np.cos(ang), np.sin(ang), 0])
        ticks.add(Line(d * (radius + 0.03), d * (radius + 0.03 + tick_len),
                       color=color, stroke_width=2.4))
    g = VGroup(core, ticks)
    g.core = core
    return g


def unlabeled_dot(radius=0.11, color=UNLABELED_COL):
    """Round ORANGE unlabeled molecule: same shape as radioligand core, NO tick ring."""
    return Dot(ORIGIN, radius=radius, color=color, stroke_width=0)


def membrane_strip(n_cups=5, length=5.2, thickness=0.26, color=MEMBRANE_COL,
                   alt_indices=(), cup_width=0.48, cup_height=0.30, cup_stroke=4.2):
    """Horizontal GRAY membrane slab lined with GOLD receptor cups along its top edge."""
    bar = RoundedRectangle(corner_radius=0.08, width=length, height=thickness,
                           stroke_color=color, stroke_width=2.4,
                           fill_color=color, fill_opacity=0.35)
    cups = VGroup()
    alts = VGroup()
    total_slots = n_cups + len(alt_indices)
    xs = np.linspace(-length * 0.42, length * 0.42, total_slots)
    cup_idx = 0
    for s_i, x in enumerate(xs):
        if s_i in alt_indices:
            p = alt_pocket(color=MEMBRANE_COL, width=cup_width * 0.9, height=cup_height * 0.85)
            p.move_to([x, bar.get_top()[1] + p.height / 2 - 0.03, 0])
            alts.add(p)
        else:
            c = receptor_cup(RECEPTOR_COL, width=cup_width, height=cup_height, stroke_width=cup_stroke)
            c.move_to([x, bar.get_top()[1] + c.height / 2 - 0.03, 0])
            cups.add(c)
            cup_idx += 1
    g = VGroup(bar, alts, cups)
    g.bar = bar
    g.cups = cups
    g.alts = alts
    return g


def tube_outline(width=2.1, height=2.9, color=TEXT):
    """Schematic glass test tube (open top, rounded bottom)."""
    hw = width / 2
    r = hw
    left_top = np.array([-hw, height / 2, 0])
    left_bot = np.array([-hw, -height / 2 + r, 0])
    right_bot = np.array([hw, -height / 2 + r, 0])
    right_top = np.array([hw, height / 2, 0])
    body = VMobject(stroke_color=color, stroke_width=3.2, fill_color=TEXT, fill_opacity=0.04)
    body.set_points_as_corners([left_top, left_bot])
    arc = Arc(radius=r, start_angle=PI, angle=PI, arc_center=np.array([0, -height / 2 + r, 0]),
              stroke_color=color, stroke_width=3.2)
    rwall = Line(right_bot, right_top, color=color, stroke_width=3.2)
    rim = Line(left_top + LEFT * 0.10, right_top + RIGHT * 0.10, color=color, stroke_width=2.0).set_opacity(0.0)
    g = VGroup(body, arc, rwall, rim)
    return g


def membrane_fragment(n_cups=2, length=1.15, angle=0.0):
    """Small tilted GRAY membrane piece with GOLD cups."""
    frag = membrane_strip(n_cups=n_cups, length=length, thickness=0.14,
                          cup_width=0.34, cup_height=0.22, cup_stroke=3.4)
    frag.rotate(angle)
    return frag


def cup_dock_point(cup, offset=0.14):
    """Point inside a cup (handles rotated cups via bottom+normal)."""
    bot = cup.get_center()
    return bot + np.array([0, 0.03, 0])


def glow_coat(scale=1.0):
    """Simple glowing coat silhouette on a hanger hook (used ONLY in s02 closet analogy)."""
    # Coat body polygon + two sleeves, soft outer glow layer
    pts = [
        [-0.18, 0.34, 0], [0.18, 0.34, 0],
        [0.44, 0.06, 0], [0.34, -0.06, 0], [0.22, 0.10, 0],
        [0.24, -0.52, 0], [-0.24, -0.52, 0],
        [-0.22, 0.10, 0], [-0.34, -0.06, 0], [-0.44, 0.06, 0],
    ]
    glow = Polygon(*pts, stroke_color=LIGAND_COL, stroke_width=10, stroke_opacity=0.28,
                   fill_color=LIGAND_COL, fill_opacity=0.22)
    body = Polygon(*pts, stroke_color=LIGAND_COL, stroke_width=3.0,
                   fill_color=LIGAND_COL, fill_opacity=0.80)
    collar = Line([-0.10, 0.34, 0], [0.10, 0.34, 0], color=TEXT, stroke_width=2.5)
    g = VGroup(glow, body, collar).scale(scale)
    return g


def coat_hook(scale=1.0):
    """Plain dashed GOLD coat hook outline."""
    stem = DashedLine([0, 0.18, 0], [0, -0.06, 0], color=RECEPTOR_COL, stroke_width=3.5, dash_length=0.06)
    j = DashedVMobject(
        Arc(radius=0.11, start_angle=PI, angle=PI, arc_center=[0.11, -0.06, 0],
            stroke_color=RECEPTOR_COL, stroke_width=3.5),
        num_dashes=6, dashed_ratio=0.6,
    )
    return VGroup(stem, j).scale(scale)


def stopwatch_icon(radius=0.38):
    """Small corner stopwatch with a rotatable hand."""
    ring = Circle(radius=radius, color=TEXT, stroke_width=3.0)
    cap = Line(UP * radius, UP * (radius + 0.11), color=TEXT, stroke_width=4.0)
    hand = Line(ORIGIN, UP * (radius * 0.72), color=GOLD, stroke_width=3.5)
    center = Dot(ORIGIN, radius=0.04, color=GOLD)
    g = VGroup(ring, cap, hand, center)
    g.hand = hand
    return g


def filter_slab(width=4.6, height=0.36):
    """Horizontal porous GRAY filter slab with pore slits."""
    slab = Rectangle(width=width, height=height, stroke_color=MEMBRANE_COL, stroke_width=2.5,
                     fill_color=MEMBRANE_COL, fill_opacity=0.45)
    pores = VGroup()
    for x in np.linspace(-width * 0.42, width * 0.42, 9):
        pores.add(Rectangle(width=0.16, height=height + 0.02, stroke_width=0,
                            fill_color=BG, fill_opacity=1.0).move_to([x, 0, 0]))
    g = VGroup(slab, pores)
    g.slab = slab
    return g


def brain_outline(scale=1.0, color=MEMBRANE_COL):
    """Clean schematic brain-slice silhouette (two smooth rounded lobes, no anatomical detail)."""
    lobe_l = Ellipse(width=1.35, height=1.55, stroke_color=color, stroke_width=3.0,
                     fill_color=color, fill_opacity=0.16).shift(LEFT * 0.45)
    lobe_r = Ellipse(width=1.35, height=1.55, stroke_color=color, stroke_width=3.0,
                     fill_color=color, fill_opacity=0.16).shift(RIGHT * 0.45)
    # Soft outer outline
    outline = RoundedRectangle(corner_radius=0.68, width=2.25, height=1.62,
                               stroke_color=color, stroke_width=3.0,
                               fill_color=color, fill_opacity=0.16)
    mid = Line([0, -0.78, 0], [0, 0.78, 0], color=color, stroke_width=2.2).set_opacity(0.65)
    g = VGroup(outline, mid).scale(scale)
    return g


def saturation_plot(box=(-3.1, 4.9, -2.15, 2.35), show_xticks=False):
    """Shared saturation plot helper across s06, s07, s08, s09."""
    xticks = [0, 20, 40, 60, 80] if show_xticks else ()
    xlabel = "free radioligand (nM)" if show_xticks else "free radioligand concentration"
    P = Plot(
        box=box,
        xr=(0, 80),
        yr=(0, 112),
        xticks=xticks,
        yticks=(),
        xlabel=xlabel,
        ylabel="bound radioligand",
        color=MEMBRANE_COL,
        size=24,
        label_size=26,
    )
    return P


def fn_a(x):
    return 100.0 * x / (5.0 + x)


def fn_b(x):
    return 100.0 * x / (20.0 + x)


def fn_ns(x):
    return 0.6 * x


def cup_strip_vertical(n=10, pos=(5.65, 0.1, 0), height=4.0):
    """Vertical strip of 10 GOLD cups beside the saturation plot."""
    ys = np.linspace(-height / 2, height / 2, n)
    cups = VGroup()
    dots = VGroup()
    for y in ys:
        c = receptor_cup(RECEPTOR_COL, width=0.40, height=0.25, stroke_width=3.2)
        c.move_to([pos[0], pos[1] + y, 0])
        cups.add(c)
        d = radioligand_dot(radius=0.075, n_ticks=5, tick_len=0.045)
        d.move_to(c.get_center() + UP * 0.04)
        dots.add(d)
    g = VGroup(cups, dots)
    g.cups = cups
    g.dots = dots
    return g


# ------------------------------------------------------------------ S00: Hook
class S00G7Hook(SpokenScene):
    def construct(self):
        # Schematic tissue slice: soft slate block of cell outlines
        rng = np.random.default_rng(7)
        slice_box = RoundedRectangle(corner_radius=0.35, width=6.4, height=4.1,
                                     stroke_color=MEMBRANE_COL, stroke_width=3.2,
                                     fill_color=MEMBRANE_COL, fill_opacity=0.20)
        cells = VGroup()
        for r in range(3):
            for c in range(4):
                ox = -2.1 + c * 1.4 + rng.uniform(-0.12, 0.12)
                oy = -1.15 + r * 1.15 + rng.uniform(-0.10, 0.10)
                cell = RoundedRectangle(corner_radius=0.32, width=1.22, height=0.96,
                                        stroke_color=MEMBRANE_COL, stroke_width=2.2,
                                        fill_color=MEMBRANE_COL, fill_opacity=0.14).move_to([ox, oy, 0])
                cells.add(cell)
        tissue = VGroup(slice_box, cells)
        tissue_lab = T("tissue slice (schematic)", size=26, color=TEXT).next_to(slice_box, DOWN, buff=0.26)
        self.add(tissue)
        self.play(FadeIn(tissue_lab), run_time=0.5)

        # Build the zoomed membrane strip with GOLD cups and dim GRAY pockets
        mem = membrane_strip(n_cups=5, length=9.0, thickness=0.42,
                             alt_indices=(1, 4), cup_width=0.72, cup_height=0.48, cup_stroke=5.2)
        mem.move_to(DOWN * 0.2)
        mem_lab = T("cell membrane", size=28, color=MEMBRANE_COL).next_to(mem.bar, DOWN, buff=0.28)
        rec_lab = T("receptors", size=32, color=RECEPTOR_COL, weight=BOLD).next_to(mem.cups[2], UP, buff=0.55)

        # Zoom smoothly into the membrane on "receptors"
        self.at("receptors")
        self.play(
            tissue.animate.scale(2.8).set_opacity(0.0),
            FadeOut(tissue_lab),
            FadeIn(mem, scale=0.45),
            FadeIn(mem_lab),
            run_time=1.0,
        )
        self.remove(tissue)

        # Highlight GOLD cups gently + label "receptors"
        highlights = VGroup(*[
            c.copy().set_stroke(color=RECEPTOR_COL, width=8.5, opacity=0.35)
            for c in mem.cups
        ])
        self.play(FadeIn(highlights), FadeIn(rec_lab), run_time=0.6)

        # On "count one kind and measure its grip", dashed outlines pulse over GOLD cups only + '?' chip
        self.at("count one kind")
        dashes = VGroup(*[
            DashedVMobject(
                RoundedRectangle(corner_radius=0.14, width=0.92, height=0.70,
                                 stroke_color=RECEPTOR_COL, stroke_width=3.0).move_to(c.get_center() + UP * 0.03),
                num_dashes=12, dashed_ratio=0.55,
            )
            for c in mem.cups
        ])
        q_chip = chip("?", color=GOLD, size=46, pad=0.32, fill_opacity=0.20)
        q_chip.move_to([mem.bar.get_right()[0] + 0.95, 0.25, 0])
        q_chip.shift(LEFT * 0.35)
        if q_chip.get_right()[0] > 6.1:
            mem.save_state()
            self.play(mem.animate.shift(LEFT * 0.6), highlights.animate.shift(LEFT * 0.6),
                      rec_lab.animate.shift(LEFT * 0.6), mem_lab.animate.shift(LEFT * 0.6), run_time=0.35)
            for d, c in zip(dashes, mem.cups):
                d.move_to(c.get_center() + UP * 0.03)
            q_chip.move_to([5.45, 0.35, 0])
        self.play(Create(dashes), FadeIn(q_chip, scale=0.8), run_time=0.6)
        self.play(dashes.animate.scale(1.06), rate_func=there_and_back, run_time=0.7)
        self.play(dashes.animate.scale(1.06), rate_func=there_and_back, run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S01: Title Card
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Radioligand Binding, From Coat Hooks to Controls"


# ------------------------------------------------------------------ S02: Grade 7 Analogy
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        mem = membrane_strip(n_cups=4, length=6.2, thickness=0.36,
                             alt_indices=(2,), cup_width=0.64, cup_height=0.42, cup_stroke=4.8)
        mem.move_to([-0.8, -0.5, 0])
        rl_lab = T("radioligand binding", size=34, color=LIGAND_COL, weight=BOLD).move_to([0.3, 1.45, 0])
        tag_dot = radioligand_dot(radius=0.16, n_ticks=6, tick_len=0.09)
        tag_dot.move_to([mem.cups[1].get_center()[0], 0.95, 0])
        # Detector box beside membrane
        det_box = RoundedRectangle(corner_radius=0.14, width=1.9, height=1.55,
                                   stroke_color=TEXT, stroke_width=2.8,
                                   fill_color=TEXT, fill_opacity=0.08).move_to([4.1, -0.35, 0])
        det_title = T("detector", size=24, color=TEXT).move_to(det_box.get_top() + DOWN * 0.30)
        det_val = ValueTracker(0)
        det_num = counter("{:.0f}", det_val, at=det_box.get_bottom() + UP * 0.42, size=40, color=LIGAND_COL)
        detector = VGroup(det_box, det_title, det_num)

        self.add(badge, mem)
        self.at("radioligand binding")
        self.play(FadeIn(rl_lab), FadeIn(tag_dot), run_time=0.5)
        self.play(tag_dot.animate.move_to(mem.cups[1].get_center() + UP * 0.05), run_time=0.9, rate_func=smooth)

        self.at("detector")
        self.play(FadeIn(detector), run_time=0.4)
        self.play(
            det_box.animate.set_stroke(color=LIGAND_COL, width=5),
            det_val.animate.set_value(1),
            run_time=0.45,
        )
        self.play(det_box.animate.set_stroke(color=TEXT, width=2.8), run_time=0.25)

        # Closet analogy: membrane shifts left & fades while closet wall slides into center
        self.at("picture hooks")
        wall = RoundedRectangle(corner_radius=0.22, width=10.2, height=4.4,
                                stroke_color=MEMBRANE_COL, stroke_width=3.0,
                                fill_color="#1A222C", fill_opacity=0.95).move_to([0.0, -0.45, 0])
        floor_line = Line([-5.1, -2.55, 0], [5.1, -2.55, 0], color=MEMBRANE_COL, stroke_width=3.5)
        hooks = VGroup()
        hook_xs = np.linspace(-4.2, 4.2, 10)
        for x in hook_xs:
            hk = coat_hook(scale=1.1)
            hk.move_to([x, 0.55, 0])
            hooks.add(hk)
        closet_title = T("dark closet analogy", size=28, color=TEXT).move_to([1.2, 2.35, 0])
        closet_grp = VGroup(wall, floor_line, hooks)

        self.play(
            FadeOut(VGroup(mem, tag_dot, detector, rl_lab), shift=LEFT * 1.5),
            FadeIn(closet_grp, shift=LEFT * 1.2),
            run_time=0.75,
        )
        self.play(FadeIn(closet_title), run_time=0.35)
        self.remove(mem, tag_dot, detector, rl_lab)

        # Hang 10 glowing TEAL coats one by one while loose coats pile on the floor
        self.at("hang a coat")
        rng = np.random.default_rng(12)
        hung_coats = VGroup()
        floor_coats = VGroup()
        for i, hk in enumerate(hooks):
            c = glow_coat(scale=0.80)
            c.move_to([hk.get_center()[0], hk.get_bottom()[1] - 0.30, 0])
            hung_coats.add(c)
        # 5 loose coats piled on the closet floor
        for j in range(5):
            fc = glow_coat(scale=0.70)
            fc.rotate(rng.uniform(-0.85, 0.85))
            fc.move_to([-3.2 + j * 1.6 + rng.uniform(-0.2, 0.2), -2.18, 0])
            floor_coats.add(fc)

        self.play(
            LaggedStart(*[FadeIn(c, shift=DOWN * 0.6) for c in hung_coats], lag_ratio=0.14),
            LaggedStart(*[FadeIn(fc, shift=DOWN * 0.9) for fc in floor_coats], lag_ratio=0.22),
            run_time=1.35,
        )

        # Clear the loose coats off-screen
        self.at("clear the loose")
        broom_line = Line([-5.1, -1.75, 0], [-5.1, -2.6, 0], color=GOLD, stroke_width=6.0)
        self.play(
            broom_line.animate.move_to([5.4, -2.18, 0]),
            floor_coats.animate.shift(RIGHT * 9.5).set_opacity(0.0),
            run_time=0.75,
            rate_func=smooth,
        )
        self.remove(broom_line, floor_coats)

        # Count 1..10 as coats pulse one by one
        self.at("count")
        count_val = ValueTracker(0)
        count_box = RoundedRectangle(corner_radius=0.14, width=5.6, height=0.88,
                                     stroke_color=LIGAND_COL, stroke_width=2.8,
                                     fill_color=BG, fill_opacity=0.92).move_to([0.0, -1.85, 0])
        count_txt = always_redraw(
            lambda: M(f"{int(round(count_val.get_value()))} glows = {int(round(count_val.get_value()))} hooks",
                      size=30, color=LIGAND_COL).move_to(count_box.get_center())
        )
        self.play(FadeIn(count_box), FadeIn(count_txt), run_time=0.2)
        for i, c in enumerate(hung_coats):
            self.play(
                c.animate.scale(1.18),
                count_val.animate.set_value(i + 1),
                run_time=0.12,
                rate_func=there_and_back,
            )
        count_val.set_value(10)
        self.play(count_box.animate.set_stroke(color=GOLD, width=4.2), run_time=0.35)
        self.finish()


# ------------------------------------------------------------------ S03: High School Filter & Wash
class S03HsFilter(SpokenScene):
    def construct(self):
        # Start on Grade 7 and hop to High school on "mix the tissues'"
        badge = level_badge(0)
        tube = tube_outline(width=2.7, height=3.4).move_to([-0.2, -0.35, 0])
        # Liquid fill in tube
        liq = RoundedRectangle(corner_radius=0.16, width=2.46, height=2.1,
                               stroke_width=0, fill_color=LIGAND_COL, fill_opacity=0.10).move_to([-0.2, -0.92, 0])
        frags = VGroup(
            membrane_fragment(n_cups=2, length=1.25, angle=0.10).move_to([-0.55, -0.55, 0]),
            membrane_fragment(n_cups=2, length=1.25, angle=-0.12).move_to([0.28, -1.25, 0]),
        )
        self.add(badge, liq, tube, frags)

        self.at("mix the tissues'")
        hop_badge(self, badge, 1, run_time=0.55)

        # Pour TEAL radioligand dots in
        rng = np.random.default_rng(3)
        dots = VGroup(*[radioligand_dot(radius=0.095, n_ticks=5, tick_len=0.055) for _ in range(10)])
        rl_lab = T("radioligand", size=26, color=LIGAND_COL).move_to([2.0, 1.82, 0])
        for i, d in enumerate(dots):
            d.move_to([-0.2 + rng.uniform(-0.8, 0.8), 1.9 + i * 0.14, 0])
        self.play(
            FadeIn(rl_lab),
            *[d.animate.move_to([-0.2 + rng.uniform(-0.9, 0.9), rng.uniform(-1.5, 0.0), 0]) for d in dots],
            run_time=1.0,
        )

        # Reversible binding & release dynamics + schematic bound meter
        self.at("binding and release")
        meter_bg = RoundedRectangle(corner_radius=0.12, width=0.58, height=2.5,
                                    stroke_color=TEXT, stroke_width=2.5,
                                    fill_color=TEXT, fill_opacity=0.06).move_to([3.4, -0.45, 0])
        meter_val = ValueTracker(0.25)
        meter_fill = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.08, width=0.42,
            height=max(0.08, 2.34 * meter_val.get_value()),
            stroke_width=0, fill_color=LIGAND_COL, fill_opacity=0.85,
        ).move_to([meter_bg.get_center()[0], meter_bg.get_bottom()[1] + 0.08 + max(0.08, 2.34 * meter_val.get_value()) / 2, 0]))
        meter_lbl = T("bound", size=26, color=LIGAND_COL).next_to(meter_bg, UP, buff=0.18)
        meter_sch = T("schematic", size=22, color=GREY).next_to(meter_bg, DOWN, buff=0.18)
        self.play(FadeIn(meter_bg), FadeIn(meter_fill), FadeIn(meter_lbl), FadeIn(meter_sch), run_time=0.4)

        cup_targets = [
            frags[0].cups[0].get_center() + UP * 0.05,
            frags[0].cups[1].get_center() + UP * 0.05,
            frags[1].cups[0].get_center() + UP * 0.05,
            frags[1].cups[1].get_center() + UP * 0.05,
        ]
        # Animate docking and release equilibrating
        self.play(
            dots[0].animate.move_to(cup_targets[0]),
            dots[1].animate.move_to(cup_targets[1]),
            dots[2].animate.move_to(cup_targets[2]),
            dots[3].animate.move_to([-0.2 + rng.uniform(-0.8, 0.8), rng.uniform(-1.3, 0.0), 0]),
            meter_val.animate.set_value(0.72),
            run_time=1.0,
        )
        # Swap one bound dot off while another binds (equal rates)
        self.play(
            dots[1].animate.move_to([0.65, -0.15, 0]),
            dots[4].animate.move_to(cup_targets[1]),
            dots[3].animate.move_to(cup_targets[3]),
            meter_val.animate.set_value(0.76),
            run_time=0.95,
        )
        self.play(
            dots[2].animate.move_to([-0.9, -0.2, 0]),
            dots[5].animate.move_to(cup_targets[2]),
            meter_val.animate.set_value(0.75),
            run_time=0.95,
        )

        # Filter and wash quickly
        self.at("filter and wash")
        sw = stopwatch_icon(0.42).move_to([4.9, 1.55, 0])
        slab = filter_slab(width=4.8, height=0.38).move_to([0.0, -0.35, 0])
        flask_body = Polygon(
            [-1.3, -1.3, 0], [1.3, -1.3, 0], [1.85, -2.65, 0], [-1.85, -2.65, 0],
            stroke_color=TEXT, stroke_width=2.8, fill_color=WASH_COL, fill_opacity=0.14,
        )
        bound_lbl = T("bound", size=28, color=LIGAND_COL, weight=BOLD).move_to([3.3, 0.25, 0])
        free_lbl = T("free", size=28, color=WASH_COL, weight=BOLD).move_to([3.3, -1.95, 0])

        # Move membrane fragments onto filter WITH their bound dots attached,
        # while free dots stay clearly above the filter waiting to be washed through
        bound_dots = [dots[0], dots[4], dots[5], dots[3]]
        free_dots = [dots[1], dots[2], dots[6], dots[7], dots[8], dots[9]]

        f0_target = frags[0].copy().rotate(-0.10).move_to([-1.05, 0.0, 0])
        f0_target.shift(UP * (slab.get_top()[1] - f0_target.bar.get_bottom()[1]))
        f1_target = frags[1].copy().rotate(0.12).move_to([0.95, 0.0, 0])
        f1_target.shift(UP * (slab.get_top()[1] - f1_target.bar.get_bottom()[1]))

        new_targets = [
            f0_target.cups[0].get_center() + UP * 0.05,
            f0_target.cups[1].get_center() + UP * 0.05,
            f1_target.cups[0].get_center() + UP * 0.05,
            f1_target.cups[1].get_center() + UP * 0.05,
        ]
        free_above = [
            [-1.35, 1.32, 0],
            [-0.45, 0.92, 0],
            [0.35, 1.38, 0],
            [1.15, 0.95, 0],
            [-1.05, 0.78, 0],
            [0.55, 0.76, 0],
        ]

        self.play(
            FadeOut(VGroup(meter_bg, meter_fill, meter_lbl, meter_sch, rl_lab, liq, tube)),
            FadeIn(slab), FadeIn(flask_body), FadeIn(sw),
            frags[0].animate.rotate(-0.10).move_to(f0_target.get_center()),
            frags[1].animate.rotate(0.12).move_to(f1_target.get_center()),
            *[bd.animate.move_to(t) for bd, t in zip(bound_dots, new_targets)],
            *[fd.animate.move_to(p) for fd, p in zip(free_dots, free_above)],
            run_time=0.95,
        )

        # Blue wash droplets + free dots rinse through; ONE bound dot slips off!
        wash_drops = VGroup(*[
            Dot([rng.uniform(-1.6, 1.6), rng.uniform(1.1, 1.8), 0], radius=0.07, color=WASH_COL)
            for _ in range(14)
        ])
        self.play(
            FadeIn(wash_drops),
            Rotate(sw.hand, angle=-TAU * 0.65, about_point=sw.get_center()),
            *[wd.animate.move_to([rng.uniform(-1.4, 1.4), rng.uniform(-2.45, -1.65), 0]) for wd in wash_drops],
            *[fd.animate.move_to([rng.uniform(-1.3, 1.3), rng.uniform(-2.4, -1.65), 0]) for fd in free_dots],
            bound_dots[3].animate.move_to([0.95, -2.1, 0]),
            run_time=1.35,
            rate_func=smooth,
        )
        self.play(FadeIn(bound_lbl), FadeIn(free_lbl), run_time=0.4)
        # Keep stopwatch sweeping gently on "free tags rinse away"
        self.at("free tags")
        self.play(
            *[wd.animate.shift(DOWN * 0.12) for wd in wash_drops],
            *[fd.animate.shift(DOWN * 0.10) for fd in free_dots],
            Rotate(sw.hand, angle=-TAU * 0.35, about_point=sw.get_center()),
            run_time=0.9,
        )
        self.finish()


# ------------------------------------------------------------------ S04: High School Specific vs Nonspecific
class S04HsSpecific(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        # Stage (1): washed filter from previous scene shifted left, labeled 'total'
        slab = filter_slab(width=4.6, height=0.38).move_to([-1.2, -0.35, 0])
        frag_l = membrane_fragment(n_cups=2, length=1.35, angle=0.0).move_to([-2.15, 0.03, 0])
        frag_r = membrane_fragment(n_cups=2, length=1.35, angle=0.0).move_to([-0.25, 0.03, 0])
        bound_dots = VGroup(*[
            radioligand_dot(radius=0.095, n_ticks=5, tick_len=0.055).move_to(c.get_center() + UP * 0.05)
            for f in (frag_l, frag_r) for c in f.cups
        ])
        # Randomly stuck dots on membrane and filter fibers (kept cleanly inside slab)
        sticky_dots = VGroup(
            radioligand_dot(radius=0.085, n_ticks=5, tick_len=0.045).move_to([-2.78, -0.35, 0]),
            radioligand_dot(radius=0.085, n_ticks=5, tick_len=0.045).move_to([-1.25, -0.35, 0]),
            radioligand_dot(radius=0.085, n_ticks=5, tick_len=0.045).move_to([0.38, -0.35, 0]),
            radioligand_dot(radius=0.085, n_ticks=5, tick_len=0.045).move_to([-2.05, -0.35, 0]),
        )
        tot_lab = T("total", size=32, color=TEXT, weight=BOLD).next_to(slab, UP, buff=0.95)
        stage1 = VGroup(slab, frag_l, frag_r, bound_dots, sticky_dots, tot_lab).scale(1.38).move_to([0.2, -0.35, 0])
        self.add(badge, stage1)

        # Gently pulse bound dots once as "total" is named so stage 1 feels alive
        self.play(*[bd.animate.scale(1.22) for bd in bound_dots], rate_func=there_and_back, run_time=0.75)

        self.at("sticks randomly")
        self.play(
            *[sd.animate.scale(1.42) for sd in sticky_dots],
            rate_func=there_and_back,
            run_time=0.9,
        )
        self.play(
            *[sd.animate.scale(1.42) for sd in sticky_dots],
            rate_func=there_and_back,
            run_time=0.9,
        )

        # Stage (2): Two matched tubes side by side before filtering
        self.at("matched tube")
        self.play(FadeOut(stage1), run_time=0.45)

        t_left = tube_outline(width=2.3, height=3.1).move_to([-2.3, -0.45, 0])
        t_right = tube_outline(width=2.3, height=3.1).move_to([2.3, -0.45, 0])
        fl_l = membrane_strip(n_cups=3, length=1.75, thickness=0.16, cup_width=0.38, cup_height=0.25, cup_stroke=3.6).move_to([-2.3, -0.95, 0])
        fl_r = membrane_strip(n_cups=3, length=1.75, thickness=0.16, cup_width=0.38, cup_height=0.25, cup_stroke=3.6).move_to([2.3, -0.95, 0])
        lbl_l = T("total tube", size=26, color=TEXT).next_to(t_left, DOWN, buff=0.22)
        lbl_r = T("+ excess unlabeled", size=26, color=UNLABELED_COL).next_to(t_right, DOWN, buff=0.22)

        teal_l = VGroup(*[
            radioligand_dot(radius=0.085, n_ticks=5, tick_len=0.045).move_to(c.get_center() + UP * 0.04)
            for c in fl_l.cups
        ])
        sticky_l = VGroup(
            radioligand_dot(radius=0.08, n_ticks=5, tick_len=0.04).move_to([-2.85, -1.12, 0]),
            radioligand_dot(radius=0.08, n_ticks=5, tick_len=0.04).move_to([-1.75, -1.12, 0]),
        )
        teal_r = VGroup(*[
            radioligand_dot(radius=0.085, n_ticks=5, tick_len=0.045).move_to(c.get_center() + UP * 0.04)
            for c in fl_r.cups
        ])
        sticky_r = VGroup(
            radioligand_dot(radius=0.08, n_ticks=5, tick_len=0.04).move_to([1.75, -1.12, 0]),
            radioligand_dot(radius=0.08, n_ticks=5, tick_len=0.04).move_to([2.85, -1.12, 0]),
        )
        tubes_grp = VGroup(t_left, t_right, fl_l, fl_r, lbl_l, lbl_r, teal_l, sticky_l, teal_r, sticky_r)
        self.play(FadeIn(tubes_grp), run_time=0.6)

        # Pour many ORANGE unlabeled dots into right tube
        self.at("excess unlabeled")
        rng = np.random.default_rng(4)
        oranges = VGroup(*[
            unlabeled_dot(radius=0.085).move_to([2.3 + rng.uniform(-0.85, 0.85), 1.35 + i * 0.08, 0])
            for i in range(10)
        ])
        self.play(
            *[o.animate.move_to([2.3 + rng.uniform(-0.85, 0.85), rng.uniform(-0.35, 0.85), 0]) for o in oranges],
            run_time=1.0,
        )

        # TEAL dots release from GOLD cups on their own, ORANGE takes vacated cups
        self.at("fill nearly every")
        cup_pts_r = [c.get_center() + UP * 0.04 for c in fl_r.cups]
        for i in range(3):
            self.play(
                teal_r[i].animate.move_to([2.3 + rng.uniform(-0.8, 0.8), rng.uniform(0.15, 0.85), 0]),
                run_time=0.35,
            )
            self.play(
                oranges[i].animate.move_to(cup_pts_r[i]),
                run_time=0.35,
            )

        # Stage (3) & (4): clear close-ups and build two schematic bars
        self.at("estimates nonspecific")
        self.play(FadeOut(tubes_grp), FadeOut(oranges), run_time=0.5)

        sch = scope_tag("schematic")
        base_y = -2.15
        bar_w = 1.8
        gray_h = 1.35
        teal_h = 2.55
        # Left bar: 'total' = GRAY (random sticking) + TEAL (specific)
        l_gray = Rectangle(width=bar_w, height=gray_h, stroke_color=MEMBRANE_COL, stroke_width=2.5,
                           fill_color=MEMBRANE_COL, fill_opacity=0.65).move_to([-2.3, base_y + gray_h / 2, 0])
        l_teal = Rectangle(width=bar_w, height=teal_h, stroke_color=LIGAND_COL, stroke_width=2.5,
                           fill_color=LIGAND_COL, fill_opacity=0.82).move_to([-2.3, base_y + gray_h + teal_h / 2, 0])
        l_title = T("total", size=30, color=TEXT, weight=BOLD).next_to(l_gray, DOWN, buff=0.25)
        l_gray_lbl = T("random\nsticking", size=24, color=TEXT).move_to(l_gray.get_center())

        # Right bar: 'nonspecific binding' = GRAY only
        r_gray = Rectangle(width=bar_w, height=gray_h, stroke_color=MEMBRANE_COL, stroke_width=2.5,
                           fill_color=MEMBRANE_COL, fill_opacity=0.65).move_to([2.3, base_y + gray_h / 2, 0])
        r_title = T("nonspecific\nbinding", size=28, color=MEMBRANE_COL, weight=BOLD).next_to(r_gray, DOWN, buff=0.20)
        minus = T("−", size=52, color=TEXT, weight=BOLD).move_to([0.0, base_y + gray_h / 2, 0])

        self.play(
            FadeIn(sch),
            GrowFromEdge(l_gray, DOWN), GrowFromEdge(l_teal, DOWN), FadeIn(l_title), FadeIn(l_gray_lbl),
            GrowFromEdge(r_gray, DOWN), FadeIn(r_title),
            run_time=1.0,
        )

        # Total minus nonspecific -> fade out matched GRAY segments and 'total'/'nonspecific' labels,
        # leaving TEAL specific binding settled on the baseline
        self.at("total minus")
        self.play(FadeIn(minus), run_time=0.35)
        self.play(
            l_gray.animate.set_opacity(0.0),
            l_gray_lbl.animate.set_opacity(0.0),
            l_title.animate.set_opacity(0.0),
            r_gray.animate.set_opacity(0.0),
            minus.animate.set_opacity(0.0),
            r_title.animate.set_opacity(0.0),
            run_time=0.95,
        )
        l_teal_target = l_teal.copy().shift(DOWN * gray_h)
        spec_lbl = T("specific binding", size=32, color=LIGAND_COL, weight=BOLD).next_to(l_teal_target, RIGHT, buff=0.45)
        self.play(
            l_teal.animate.shift(DOWN * gray_h),
            FadeIn(spec_lbl),
            run_time=0.75,
        )
        self.finish()


# ------------------------------------------------------------------ S05: High School Uses
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        # Top center: compact specific-binding filter icon
        mini_slab = filter_slab(width=2.0, height=0.20)
        mini_cup = receptor_cup(RECEPTOR_COL, width=0.38, height=0.24, stroke_width=3.2).next_to(mini_slab, UP, buff=0.0)
        mini_dot = radioligand_dot(radius=0.08, n_ticks=5, tick_len=0.045).move_to(mini_cup.get_center() + UP * 0.04)
        top_icon = VGroup(mini_slab, mini_cup, mini_dot).scale(1.28).move_to([0.3, 1.85, 0])
        top_lbl = T("specific binding", size=26, color=LIGAND_COL, weight=BOLD).next_to(top_icon, UP, buff=0.14)
        self.add(badge, top_icon, top_lbl)

        # Icon 1: pharmacologist — multi-well assay plate + capsule icon
        plate = RoundedRectangle(corner_radius=0.10, width=2.2, height=1.35,
                                 stroke_color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.06)
        wells = VGroup(*[
            Circle(radius=0.14, stroke_color=LIGAND_COL, stroke_width=2.0,
                   fill_color=LIGAND_COL, fill_opacity=0.45 if (r + c) % 2 == 0 else 0.15).move_to(
                [-0.65 + c * 0.43, 0.30 - r * 0.42, 0]
            )
            for r in range(2) for c in range(4)
        ])
        cap = RoundedRectangle(corner_radius=0.18, width=0.80, height=0.34,
                               stroke_color=UNLABELED_COL, stroke_width=2.4,
                               fill_color=UNLABELED_COL, fill_opacity=0.55).next_to(plate, UP, buff=0.18)
        icon1 = VGroup(plate, wells, cap).move_to([-4.0, -0.55, 0])
        lbl1 = T("pharmacologist", size=26, color=TEXT).next_to(icon1, DOWN, buff=0.28)
        arr1 = Arrow(top_icon.get_bottom(), icon1.get_top() + UP * 0.08, color=LIGAND_COL, stroke_width=2.8, buff=0.10)

        # Icon 2: neuroscientist — brain slice outline dotted with GOLD receptor spots
        brain = brain_outline(scale=0.92).move_to([0.3, -0.55, 0])
        rng = np.random.default_rng(5)
        spots = VGroup(*[
            Dot(brain.get_center() + np.array([rng.uniform(-0.7, 0.7), rng.uniform(-0.48, 0.48), 0]),
                radius=0.065, color=RECEPTOR_COL)
            for _ in range(10)
        ])
        icon2 = VGroup(brain, spots)
        lbl2 = T("neuroscientist", size=26, color=TEXT).next_to(icon2, DOWN, buff=0.28)
        arr2 = Arrow(top_icon.get_bottom(), icon2.get_top() + UP * 0.08, color=LIGAND_COL, stroke_width=2.8, buff=0.10)

        # Icon 3: endocrinologist — tissue sample vial + simple geometric signal triangle
        vial = RoundedRectangle(corner_radius=0.12, width=1.15, height=1.55,
                                stroke_color=TEXT, stroke_width=2.6, fill_color=LIGAND_COL, fill_opacity=0.16)
        vcap = Rectangle(width=0.82, height=0.24, stroke_color=MEMBRANE_COL, stroke_width=2.2,
                         fill_color=MEMBRANE_COL, fill_opacity=0.65).next_to(vial, UP, buff=0.0)
        tri = Triangle(color=RECEPTOR_COL, stroke_width=2.6, fill_color=RECEPTOR_COL, fill_opacity=0.75).scale(0.28).move_to(vial.get_center())
        icon3 = VGroup(vial, vcap, tri).move_to([4.2, -0.55, 0])
        lbl3 = T("endocrinologist", size=26, color=TEXT).next_to(icon3, DOWN, buff=0.28)
        arr3 = Arrow(top_icon.get_bottom(), icon3.get_top() + UP * 0.08, color=LIGAND_COL, stroke_width=2.8, buff=0.10)

        self.play(GrowArrow(arr1), FadeIn(icon1, scale=0.85), FadeIn(lbl1), run_time=0.65)
        self.at("neuroscientists")
        self.play(GrowArrow(arr2), FadeIn(icon2, scale=0.85), FadeIn(lbl2), run_time=0.65)
        self.at("endocrinologists")
        self.play(GrowArrow(arr3), FadeIn(icon3, scale=0.85), FadeIn(lbl3), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ S06: College Saturation
class S06ColSaturation(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # Brief row of 5 matched tubes filling with increasingly dense TEAL dots
        rng = np.random.default_rng(6)
        tubes = VGroup()
        for i in range(5):
            t = tube_outline(width=1.15, height=1.85).move_to([-3.6 + i * 1.8, -0.35, 0])
            n_dots = 2 + i * 4
            tdots = VGroup(*[
                radioligand_dot(radius=0.055, n_ticks=4, tick_len=0.03).move_to(
                    t.get_center() + np.array([rng.uniform(-0.36, 0.36), rng.uniform(-0.65, 0.55), 0])
                )
                for _ in range(n_dots)
            ])
            tubes.add(VGroup(t, tdots))
        self.add(tubes)

        self.at("raise the free")
        hop_badge(self, badge, 2, run_time=0.55)
        self.play(
            LaggedStart(*[t.animate.shift(UP * 0.14) for t in tubes], lag_ratio=0.1),
            rate_func=there_and_back,
            run_time=0.6,
        )

        # Build saturation plot with first curve starting immediately as tubes leave
        P = saturation_plot(show_xticks=False)
        sch = scope_tag("schematic")
        t_ns = ValueTracker(0.0)
        ns_curve = P.live_curve(fn_ns, t_ns, color=MEMBRANE_COL, width=4.8)
        ns_lbl = T("nonspecific", size=24, color=MEMBRANE_COL).move_to(P.pt(62, 16))

        t_sp = ValueTracker(0.0)
        sp_curve = P.live_curve(fn_a, t_sp, color=LIGAND_COL, width=6.0)
        sp_dot = P.dot(lambda: t_sp.get_value(), lambda: fn_a(t_sp.get_value()), color=LIGAND_COL, ring=TEXT, radius=0.10)
        sp_lbl = T("specific", size=26, color=LIGAND_COL, weight=BOLD).move_to(P.pt(40, 76))

        # Strip of 10 GOLD cups beside plot filling in step with the curve (never all 10!)
        strip = cup_strip_vertical(n=10, pos=(5.75, 0.1, 0), height=3.8)
        strip_lbl = T("10 sites", size=24, color=RECEPTOR_COL).next_to(strip.cups, UP, buff=0.20)
        for d in strip.dots:
            d.set_opacity(0.0)

        self.play(
            tubes.animate.shift(UP * 4.5).set_opacity(0.0),
            FadeIn(P), FadeIn(sch), FadeIn(strip.cups), FadeIn(strip_lbl),
            run_time=0.95,
        )
        self.remove(tubes)
        self.add(ns_curve, sp_curve, strip.dots)

        # Nonspecific keeps rising
        self.at("non")
        self.play(t_ns.animate.set_value(80), FadeIn(ns_lbl), run_time=2.6, rate_func=smooth)

        # Specific levels off, filling the 10 GOLD cups dynamically (9 of 10 at x=80)
        def sync_cups(mob):
            frac = fn_a(t_sp.get_value()) / 100.0
            n_full = int(np.floor(frac * 10.0))  # 0..9, never 10 at x=80 (94.1% -> 9)
            for i, d in enumerate(strip.dots):
                d.set_opacity(1.0 if i < n_full else 0.0)

        strip.dots.add_updater(sync_cups)
        self.add(sp_dot)
        self.at("specific binding")
        self.play(t_sp.animate.set_value(80), FadeIn(sp_lbl), run_time=3.1, rate_func=smooth)
        strip.dots.remove_updater(sync_cups)

        # Ceiling Bmax line
        self.at("that ceiling")
        bmax_ln = P.hline(100, label="Bmax", color=REF_COL, size=28, dashed=True)
        self.play(Create(bmax_ln), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S07: College Predict
def _s07_base():
    """Shared builder for s07_col_predict end state and s08_pause backdrop."""
    badge = level_badge(2)
    P = saturation_plot(show_xticks=True)
    sch = scope_tag("schematic")
    curve_a = P.curve(fn_a, color=LIGAND_COL, width=6.0)
    lbl_a = T("A", size=30, color=LIGAND_COL, weight=BOLD).move_to(P.pt(14, 83))
    curve_b = P.curve(fn_b, color=LIGAND_B_COL, width=6.0)
    lbl_b = T("B", size=30, color=LIGAND_B_COL, weight=BOLD).move_to(P.pt(42, 60))
    bmax_ln = P.hline(100, label="Bmax", color=REF_COL, size=26, dashed=True)
    half_ln = P.hline(50, label="½ Bmax", color=REF_COL, size=24, dashed=True)
    dl_a = DashedLine(P.pt(5, 50), P.pt(5, 0), color=LIGAND_COL, stroke_width=3.0, dash_length=0.12)
    dot_a = Dot(P.pt(5, 50), radius=0.11, color=LIGAND_COL, stroke_color=TEXT, stroke_width=2.5)
    t_a = T("5 nM", size=24, color=LIGAND_COL, weight=BOLD).next_to(P.pt(5, 0), UP, buff=0.14).shift(RIGHT * 0.45)
    dl_b = DashedLine(P.pt(20, 50), P.pt(20, 0), color=LIGAND_B_COL, stroke_width=3.0, dash_length=0.12)
    dot_b = Dot(P.pt(20, 50), radius=0.11, color=LIGAND_B_COL, stroke_color=TEXT, stroke_width=2.5)
    t_b = T("20 nM", size=24, color=LIGAND_B_COL, weight=BOLD).next_to(P.pt(20, 0), UP, buff=0.14).shift(RIGHT * 0.55)
    return VGroup(badge, P, sch, curve_a, lbl_a, curve_b, lbl_b, bmax_ln, half_ln, dl_a, dot_a, t_a, dl_b, dot_b, t_b)


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        P = saturation_plot(show_xticks=True)
        sch = scope_tag("schematic")
        ns_curve = P.curve(fn_ns, color=MEMBRANE_COL, width=4.5)
        ns_lbl = T("nonspecific", size=24, color=MEMBRANE_COL).move_to(P.pt(62, 22))
        curve_a = P.curve(fn_a, color=LIGAND_COL, width=6.0)
        lbl_a = T("A", size=30, color=LIGAND_COL, weight=BOLD).move_to(P.pt(14, 83))
        bmax_ln = P.hline(100, label="Bmax", color=REF_COL, size=26, dashed=True)
        self.add(badge, P, sch, ns_curve, ns_lbl, curve_a, bmax_ln)

        # Fade out nonspecific line and label A
        self.play(FadeOut(ns_curve), FadeOut(ns_lbl), FadeIn(lbl_a), run_time=0.6)

        # Draw curve B on "and B"
        self.at("and b")
        tb = ValueTracker(0.0)
        live_b = P.live_curve(fn_b, tb, color=LIGAND_B_COL, width=6.0)
        lbl_b = T("B", size=30, color=LIGAND_B_COL, weight=BOLD).move_to(P.pt(42, 60))
        self.add(live_b)
        self.play(tb.animate.set_value(80), FadeIn(lbl_b), run_time=1.35, rate_func=smooth)

        # Half Bmax
        self.at("half of")
        half_ln = P.hline(50, label="½ Bmax", color=REF_COL, size=24, dashed=True)
        self.play(Create(half_ln), run_time=0.6)

        # 5 nM mark for A
        self.at("5 nanomolar")
        dl_a = DashedLine(P.pt(5, 50), P.pt(5, 0), color=LIGAND_COL, stroke_width=3.0, dash_length=0.12)
        dot_a = Dot(P.pt(5, 50), radius=0.11, color=LIGAND_COL, stroke_color=TEXT, stroke_width=2.5)
        t_a = T("5 nM", size=24, color=LIGAND_COL, weight=BOLD).next_to(P.pt(5, 0), UP, buff=0.14).shift(RIGHT * 0.45)
        self.play(Create(dl_a), FadeIn(dot_a), FadeIn(t_a), run_time=0.55)

        # 20 nM mark for B
        self.at("20")
        dl_b = DashedLine(P.pt(20, 50), P.pt(20, 0), color=LIGAND_B_COL, stroke_width=3.0, dash_length=0.12)
        dot_b = Dot(P.pt(20, 50), radius=0.11, color=LIGAND_B_COL, stroke_color=TEXT, stroke_width=2.5)
        t_b = T("20 nM", size=24, color=LIGAND_B_COL, weight=BOLD).next_to(P.pt(20, 0), UP, buff=0.14).shift(RIGHT * 0.55)
        self.play(Create(dl_b), FadeIn(dot_b), FadeIn(t_b), run_time=0.55)

        # Question card at lower right
        self.at("which grips")
        qc = question_card("Which grips more tightly?", y=-3.42, color=GOLD, size=28, left=-2.8, max_w=7.5)
        self.play(FadeIn(qc), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S08: Predict Pause
class S08Pause(PredictPause):
    QUESTION = "Which grips more tightly?"
    CARD = {"y": -3.42, "size": 28, "left": -2.8, "max_w": 7.5}
    RING_AT = (5.85, -1.95, 0)
    SECONDS = 4.5

    def backdrop(self):
        return _s07_base()


# ------------------------------------------------------------------ S09: College Kd
class S09ColKd(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        P = saturation_plot(box=(-3.1, 3.8, -2.15, 2.35), show_xticks=True)
        sch = scope_tag("schematic")
        curve_a = P.curve(fn_a, color=LIGAND_COL, width=6.0)
        lbl_a = T("A", size=30, color=LIGAND_COL, weight=BOLD).move_to(P.pt(14, 83))
        curve_b = P.curve(fn_b, color=LIGAND_B_COL, width=6.0)
        lbl_b = T("B", size=30, color=LIGAND_B_COL, weight=BOLD).move_to(P.pt(42, 60))
        bmax_ln = P.hline(100, label="Bmax", color=REF_COL, size=26, dashed=True)
        half_ln = P.hline(50, label="½ Bmax", color=REF_COL, size=24, dashed=True)
        dl_a = DashedLine(P.pt(5, 50), P.pt(5, 0), color=LIGAND_COL, stroke_width=3.0, dash_length=0.12)
        dot_a = Dot(P.pt(5, 50), radius=0.11, color=LIGAND_COL, stroke_color=TEXT, stroke_width=2.5)
        dl_b = DashedLine(P.pt(20, 50), P.pt(20, 0), color=LIGAND_B_COL, stroke_width=3.0, dash_length=0.12)
        dot_b = Dot(P.pt(20, 50), radius=0.11, color=LIGAND_B_COL, stroke_color=TEXT, stroke_width=2.5)
        self.add(badge, P, sch, curve_a, lbl_a, curve_b, lbl_b, bmax_ln, half_ln, dl_a, dot_a, dl_b, dot_b)

        # Immediately emphasize A ("A." transcribed as "Say," at 0.0)
        self.play(
            curve_a.animate.set_stroke(width=8.5),
            curve_b.animate.set_stroke(opacity=0.45),
            dot_a.animate.scale(1.45),
            run_time=0.55,
        )
        self.play(dot_a.animate.scale(1 / 1.45), run_time=0.35)
        self.at("for simple")
        self.play(dot_a.animate.scale(1.25), rate_func=there_and_back, run_time=0.8)

        # Kd tags at both feet (placed cleanly clear of drop lines and curves)
        self.at("kd")
        kd_a = T("Kd = 5 nM", size=22, color=LIGAND_COL, weight=BOLD).next_to(P.pt(0, 18), LEFT, buff=0.22)
        kd_b = T("Kd = 20 nM", size=22, color=LIGAND_B_COL, weight=BOLD).move_to(P.pt(38, 30))
        self.play(FadeIn(kd_a), FadeIn(kd_b), run_time=0.6)

        # Arrow sliding left along x-axis: "lower Kd = tighter"
        self.at("lower kd")
        arr_left = Arrow(P.pt(72, 10), P.pt(26, 10), color=GOLD, stroke_width=4.0, buff=0.05)
        arr_lbl = T("lower Kd = tighter", size=24, color=GOLD, weight=BOLD).next_to(arr_left, UP, buff=0.12)
        self.play(GrowArrow(arr_left), FadeIn(arr_lbl), run_time=1.45)

        # Arithmetic beside plot
        self.at("20 divided")
        eq1 = M("20 ÷ 5 = 4", size=34, color=TEXT).move_to([5.0, 0.55, 0])
        self.play(FadeIn(eq1, shift=UP * 0.15), run_time=0.65)
        self.at("a grips")
        eq2 = T("A: 4× tighter\nbinding", size=28, color=LIGAND_COL, weight=BOLD).move_to([5.0, -0.55, 0])
        self.play(FadeIn(eq2, shift=UP * 0.15), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S10: Graduate Controls
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        # Small corner inset keeping saturation plot with Kd mark
        inset_P = Plot(box=(-6.0, -4.1, 0.1, 1.35), xr=(0, 80), yr=(0, 110),
                       color=MEMBRANE_COL, size=22, label_size=22)
        inset_c = inset_P.curve(fn_a, color=LIGAND_COL, width=3.5)
        inset_dl = DashedLine(inset_P.pt(5, 50), inset_P.pt(5, 0), color=LIGAND_COL, stroke_width=2.0)
        inset_lbl = T("Kd", size=22, color=LIGAND_COL, weight=BOLD).next_to(inset_P.pt(5, 0), RIGHT, buff=0.08).shift(UP * 0.18)
        inset = VGroup(inset_P, inset_c, inset_dl, inset_lbl)
        sch = scope_tag("schematic")
        self.add(badge, inset, sch)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.55)

        # Panel 1: time course plot (bring in right after hop so frame is never empty)
        P = Plot(box=(-2.3, 4.9, -2.15, 2.2), xr=(0, 10), yr=(0, 1.15),
                 xticks=(), yticks=(), xlabel="time", ylabel="bound",
                 color=MEMBRANE_COL, size=24, label_size=26)
        t1 = ValueTracker(0.0)
        fn_ok = lambda t: 1.0 - np.exp(-t)
        fn_bad = lambda t: 1.0 - np.exp(-0.25 * t)
        c_ok = P.live_curve(fn_ok, t1, color=LIGAND_COL, width=6.0)
        lbl_ok = T("level", size=28, color=LIGAND_COL, weight=BOLD).move_to(P.pt(7.8, 1.06))
        self.play(FadeIn(P), run_time=0.45)
        self.add(c_ok)
        self.at("measure binding")
        self.play(t1.animate.set_value(10), FadeIn(lbl_ok), run_time=2.1, rate_func=smooth)

        # Still rising -> too soon (dashed RED)
        self.at("if it still")
        t2 = ValueTracker(0.0)
        c_bad = always_redraw(lambda: DashedVMobject(
            P.curve(fn_bad, x0=0, x1=max(0.05, t2.get_value()), color=WARN_COL, width=5.5),
            num_dashes=18, dashed_ratio=0.55,
        ))
        self.add(c_bad)
        self.play(t2.animate.set_value(4.0), run_time=1.1, rate_func=smooth)
        stop_ln = DashedLine(P.pt(4.0, 0), P.pt(4.0, 1.15), color=WARN_COL, stroke_width=3.8, dash_length=0.12)
        stop_lbl = T("stop", size=26, color=WARN_COL, weight=BOLD).next_to(stop_ln, UP, buff=0.12)
        bad_lbl = T("too soon", size=26, color=WARN_COL, weight=BOLD).move_to(P.pt(5.8, 0.52))
        self.play(Create(stop_ln), FadeIn(stop_lbl), FadeIn(bad_lbl), run_time=0.6)

        # Clear panel 1 -> Panel 2: two matched tubes of equal volume, different membrane amounts
        self.at("keep bound tag")
        self.play(FadeOut(VGroup(P, c_ok, c_bad, lbl_ok, stop_ln, stop_lbl, bad_lbl)), run_time=0.45)

        t_l = tube_outline(width=2.55, height=3.45).move_to([-1.2, -0.35, 0])
        t_r = tube_outline(width=2.55, height=3.45).move_to([3.3, -0.35, 0])
        liq_l = RoundedRectangle(corner_radius=0.14, width=2.30, height=2.50, stroke_width=0,
                                 fill_color=LIGAND_COL, fill_opacity=0.22).move_to([-1.2, -0.82, 0])
        liq_r = RoundedRectangle(corner_radius=0.14, width=2.30, height=2.50, stroke_width=0,
                                 fill_color=LIGAND_COL, fill_opacity=0.22).move_to([3.3, -0.82, 0])

        # Left tube: little membrane (1 small fragment, 2 cups)
        frag_l = membrane_fragment(n_cups=2, length=1.2, angle=0.05).move_to([-1.2, -1.48, 0])
        # Right tube: much membrane (3 fragments, 6 cups)
        frags_r = VGroup(
            membrane_fragment(n_cups=2, length=1.20, angle=0.04).move_to([2.88, -1.62, 0]),
            membrane_fragment(n_cups=2, length=1.20, angle=-0.05).move_to([3.68, -1.10, 0]),
            membrane_fragment(n_cups=2, length=1.20, angle=0.04).move_to([2.95, -0.58, 0]),
        )
        # Exactly 12 matched radioligand dots in EACH tube, cleanly spaced with no overlaps:
        # Left tube: 1 docked (1/12 = 8.3% < 10%) + 11 clearly free well above both cups
        # Right tube: 6 docked + 6 clearly free in the upper liquid (total 12 = same added amount)
        left_free_pos = [
            [-1.95, 0.22, 0], [-1.45, 0.22, 0], [-0.95, 0.22, 0], [-0.45, 0.22, 0],
            [-1.95, -0.22, 0], [-1.45, -0.22, 0], [-0.95, -0.22, 0], [-0.45, -0.22, 0],
            [-1.72, -0.66, 0], [-1.20, -0.66, 0], [-0.68, -0.66, 0],
        ]
        right_free_pos = [
            [2.55, 0.22, 0], [3.30, 0.22, 0], [4.05, 0.22, 0],
            [2.55, -0.14, 0], [3.30, -0.14, 0], [4.05, -0.14, 0],
        ]
        dots_l = VGroup(
            radioligand_dot(radius=0.075, n_ticks=4, tick_len=0.036).move_to([-1.20, -1.04, 0]),
            *[
                radioligand_dot(radius=0.075, n_ticks=4, tick_len=0.036).move_to(p)
                for p in left_free_pos
            ],
        )
        dots_r = VGroup(*[
            radioligand_dot(radius=0.075, n_ticks=4, tick_len=0.036).move_to(p)
            for p in (
                right_free_pos + [
                    [3.92, -0.50, 0], [3.95, -0.78, 0], [3.45, -0.78, 0],
                    [2.55, -1.06, 0], [3.95, -1.48, 0], [2.52, -1.32, 0],
                ]
            )
        ])
        lbl_l = T("bound < about 10%", size=26, color=TEXT).next_to(t_l, DOWN, buff=0.25)
        lbl_r = T("free < added", size=28, color=WARN_COL, weight=BOLD).next_to(t_r, DOWN, buff=0.25)

        self.play(
            FadeIn(VGroup(liq_l, liq_r, t_l, t_r, frag_l, frags_r, dots_l, dots_r)),
            run_time=0.55,
        )
        # Left tube: only 1 of 12 dots docks (8.3%); 11 stay clearly free
        self.play(
            dots_l[0].animate.move_to(frag_l.cups[0].get_center() + UP * 0.04),
            FadeIn(lbl_l),
            run_time=0.9,
        )
        # Right tube: 6 of 12 dots dock, 6 stay free, solution visibly thins, RED warning
        self.at("free tag runs")
        r_targets = [c.get_center() + UP * 0.04 for f in frags_r for c in f.cups]
        self.play(
            *[dots_r[6 + i].animate.move_to(r_targets[i]) for i in range(6)],
            liq_r.animate.set_fill(opacity=0.04),
            FadeIn(lbl_r),
            run_time=1.1,
        )
        self.finish()


# ------------------------------------------------------------------ S11: Graduate Binding vs Response
class S11GradResponse(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        sch = scope_tag("schematic")
        # Intact cell at left/center
        cell_mem = RoundedRectangle(corner_radius=0.55, width=4.8, height=3.3,
                                    stroke_color=MEMBRANE_COL, stroke_width=4.0,
                                    fill_color=MEMBRANE_COL, fill_opacity=0.10).move_to([-1.2, -0.55, 0])
        # 10 GOLD receptor cups along top edge of cell
        cup_xs = np.linspace(-3.15, 0.75, 10)
        cups = VGroup(*[
            receptor_cup(RECEPTOR_COL, width=0.33, height=0.22, stroke_width=3.2).move_to(
                [x, cell_mem.get_top()[1] + 0.08, 0]
            )
            for x in cup_xs
        ])
        cell = VGroup(cell_mem, cups)
        self.add(badge, sch, cell)

        # Response meter beside cell
        m_bg = RoundedRectangle(corner_radius=0.10, width=0.52, height=2.5,
                                stroke_color=TEXT, stroke_width=2.5,
                                fill_color=TEXT, fill_opacity=0.06).move_to([2.35, -0.55, 0])
        m_val = ValueTracker(0.05)
        m_fill = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.06, width=0.38,
            height=max(0.06, 2.34 * m_val.get_value()),
            stroke_width=0, fill_color=RESPONSE_COL, fill_opacity=0.88,
        ).move_to([m_bg.get_center()[0], m_bg.get_bottom()[1] + 0.08 + max(0.06, 2.34 * m_val.get_value()) / 2, 0]))
        m_lbl = T("response", size=24, color=RESPONSE_COL).next_to(m_bg, UP, buff=0.18)
        m_full = T("full", size=24, color=RESPONSE_COL, weight=BOLD).next_to(m_bg, RIGHT, buff=0.15).shift(UP * 0.95)
        self.play(FadeIn(m_bg), FadeIn(m_fill), FadeIn(m_lbl), run_time=0.45)

        # 3 TEAL activating molecules dock on 3 of 10 GOLD receptors (indices 1, 4, 7)
        self.at("amplify")
        active_idx = [1, 4, 7]
        ligs = VGroup(*[
            radioligand_dot(radius=0.085, n_ticks=5, tick_len=0.045).move_to(
                cups[i].get_center() + UP * 0.95
            )
            for i in active_idx
        ])
        lig_lbl = T("activating molecule", size=24, color=LIGAND_COL).move_to([-1.2, 2.75, 0])
        self.play(FadeIn(lig_lbl), FadeIn(ligs), run_time=0.4)
        self.play(
            *[ligs[k].animate.move_to(cups[i].get_center() + UP * 0.04) for k, i in enumerate(active_idx)],
            run_time=0.85,
        )

        # Branching GREEN cascade inside cell -> response climbs to full
        cascade = VGroup()
        for k, i in enumerate(active_idx):
            top_pt = cups[i].get_bottom() + DOWN * 0.12
            mid_pt = top_pt + DOWN * 0.65
            cascade.add(Arrow(top_pt, mid_pt, color=RESPONSE_COL, stroke_width=3.2, buff=0.04))
            for dx in (-0.42, 0.42):
                bot_pt = mid_pt + np.array([dx, -0.82, 0])
                cascade.add(Arrow(mid_pt, bot_pt, color=RESPONSE_COL, stroke_width=2.6, buff=0.04))
                for dx2 in (-0.18, 0.18):
                    cascade.add(Dot(bot_pt + np.array([dx2, -0.25, 0]), radius=0.07, color=RESPONSE_COL))
        self.play(
            Create(cascade),
            m_val.animate.set_value(0.98),
            FadeIn(m_full),
            run_time=1.35,
        )

        # Log-concentration plot comparing binding (Kd=5 nM) and response (EC50=0.3 nM)
        self.at("half the maximum")
        self.play(FadeOut(VGroup(cell, ligs, lig_lbl, cascade, m_bg, m_fill, m_lbl, m_full)), run_time=0.45)

        P = Plot(box=(-2.8, 4.9, -2.0, 2.2), xr=(-1.5, 3.0), yr=(0, 108),
                 xticks=((-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1000")),
                 yticks=((0, "0%"), (50, "50%"), (100, "100%")),
                 xlabel="concentration (nM, log scale)", ylabel="% of max",
                 color=MEMBRANE_COL, size=22, label_size=24)
        fn_bind = lambda lx: 100.0 * (10 ** lx) / (5.0 + 10 ** lx)
        fn_resp = lambda lx: 100.0 * (10 ** lx) / (0.3 + 10 ** lx)
        c_resp = P.curve(fn_resp, color=RESPONSE_COL, width=6.0)
        c_bind = P.curve(fn_bind, color=LIGAND_COL, width=6.0)
        lbl_resp = T("response", size=28, color=RESPONSE_COL, weight=BOLD).move_to(P.pt(-0.55, 86))
        lbl_bind = T("binding", size=28, color=LIGAND_COL, weight=BOLD).move_to(P.pt(2.1, 60))

        half_ln = P.hline(50, color=REF_COL, dashed=True)
        x_resp50 = np.log10(0.3)
        x_bind50 = np.log10(5.0)
        d_resp = Dot(P.pt(x_resp50, 50), radius=0.11, color=RESPONSE_COL, stroke_color=TEXT, stroke_width=2.5)
        d_bind = Dot(P.pt(x_bind50, 50), radius=0.11, color=LIGAND_COL, stroke_color=TEXT, stroke_width=2.5)
        t_resp = T("50%\nresponse", size=22, color=RESPONSE_COL).move_to(P.pt(-1.02, 68))
        t_bind = T("Kd", size=26, color=LIGAND_COL, weight=BOLD).next_to(P.pt(x_bind50, 50), DOWN, buff=0.55)

        self.play(FadeIn(P), Create(half_ln), Create(c_bind), Create(c_resp),
                  FadeIn(lbl_bind), FadeIn(lbl_resp),
                  FadeIn(d_bind), FadeIn(d_resp), FadeIn(t_bind), FadeIn(t_resp), run_time=1.0)

        # Gap arrow pulses between the two midpoints
        self.at("measure grip")
        gap_arr = DoubleArrow(P.pt(x_resp50 + 0.08, 50), P.pt(x_bind50 - 0.08, 50),
                              color=GOLD, stroke_width=4.5, buff=0.04)
        self.play(GrowFromCenter(gap_arr), run_time=0.6)
        self.play(gap_arr.animate.scale(1.12), rate_func=there_and_back, run_time=0.6)
        self.play(gap_arr.animate.scale(1.12), rate_func=there_and_back, run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S12: Graduate Enabled
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        sch = scope_tag("schematic")
        # Small receptor + radioligand icon at left
        src_cup = receptor_cup(RECEPTOR_COL, width=0.62, height=0.40, stroke_width=4.5)
        src_dot = radioligand_dot(radius=0.13, n_ticks=6, tick_len=0.07).move_to(src_cup.get_center() + UP * 0.06)
        src = VGroup(src_cup, src_dot).move_to([-4.9, -0.35, 0])
        self.add(badge, sch, src)

        # Object 1: brain outline with GOLD opiate receptor dots
        brain = brain_outline(scale=0.88).move_to([-2.0, -0.25, 0])
        rng = np.random.default_rng(12)
        op_dots = VGroup(*[
            Dot(brain.get_center() + np.array([rng.uniform(-0.65, 0.65), rng.uniform(-0.45, 0.45), 0]),
                radius=0.07, color=RECEPTOR_COL)
            for _ in range(9)
        ])
        obj1 = VGroup(brain, op_dots)
        lbl1 = T("opiate\nreceptors", size=24, color=TEXT).next_to(obj1, DOWN, buff=0.28)
        arr1 = Arrow(src.get_right(), obj1.get_left() + LEFT * 0.08, color=LIGAND_COL, stroke_width=2.8, buff=0.12)

        # Object 2: two matched cell-sample dishes (many vs few TEAL-ticked LDL spheres)
        d1 = Circle(radius=0.62, stroke_color=MEMBRANE_COL, stroke_width=2.6, fill_color=MEMBRANE_COL, fill_opacity=0.16).move_to([0.95, 0.45, 0])
        d2 = Circle(radius=0.62, stroke_color=MEMBRANE_COL, stroke_width=2.6, fill_color=MEMBRANE_COL, fill_opacity=0.16).move_to([0.95, -0.95, 0])
        ldl_many = VGroup(*[
            radioligand_dot(radius=0.065, n_ticks=4, tick_len=0.032).move_to(
                d1.get_center() + np.array([rng.uniform(-0.36, 0.36), rng.uniform(-0.36, 0.36), 0])
            )
            for _ in range(7)
        ])
        ldl_few = VGroup(*[
            radioligand_dot(radius=0.065, n_ticks=4, tick_len=0.032).move_to(
                d2.get_center() + np.array([dx, 0.05 * (k - 0.5), 0])
            )
            for k, dx in enumerate((-0.18, 0.18))
        ])
        obj2 = VGroup(d1, d2, ldl_many, ldl_few)
        lbl2 = T("defective LDL\nbinding", size=24, color=TEXT).next_to(obj2, DOWN, buff=0.22)

        # Object 3: GOLD cup where TEAL releases and ORANGE unlabeled dot takes empty cup
        c3 = receptor_cup(RECEPTOR_COL, width=0.66, height=0.44, stroke_width=4.6).move_to([4.25, -0.35, 0])
        t3 = radioligand_dot(radius=0.12, n_ticks=6, tick_len=0.06).move_to(c3.get_center() + UP * 0.06)
        o3 = unlabeled_dot(radius=0.12).move_to([4.95, 0.65, 0])
        obj3 = VGroup(c3, t3, o3)
        lbl3 = T("competition", size=24, color=TEXT).next_to(c3, DOWN, buff=0.45)

        self.at("opiate receptors")
        self.play(GrowArrow(arr1), FadeIn(obj1, scale=0.85), FadeIn(lbl1), run_time=0.65)
        self.at("defective")
        self.play(FadeIn(obj2, scale=0.85), FadeIn(lbl2), run_time=0.65)
        self.at("competition")
        self.play(FadeIn(c3), FadeIn(t3), FadeIn(o3), FadeIn(lbl3), run_time=0.45)
        self.play(t3.animate.move_to([3.65, 0.72, 0]), run_time=0.45)
        self.play(o3.animate.move_to(c3.get_center() + UP * 0.06), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S13: Close
class S13Close(SpokenScene):
    def construct(self):
        # Corner badge expands into full HopLadder at frame left (here=3)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.65,
            y_bottom=-2.8,
            spacing=1.50,
            text_w=5.1,
            hex_h=0.72,
            level_size=22,
            title_size=25,
            note_size=22,
        )
        self.play(FadeIn(lad), run_time=0.6)

        # Right side: hook's GRAY membrane + TEAL tags in GOLD cups beside compact saturation curve
        mem = membrane_strip(n_cups=4, length=4.2, thickness=0.28,
                             alt_indices=(), cup_width=0.48, cup_height=0.30, cup_stroke=4.0).move_to([3.55, 1.35, 0])
        m_dots = VGroup(*[
            radioligand_dot(radius=0.095, n_ticks=5, tick_len=0.05).move_to(c.get_center() + UP * 0.05)
            for c in mem.cups
        ])
        P = Plot(box=(1.6, 5.4, -2.15, 0.35), xr=(0, 80), yr=(0, 112),
                 xticks=(), yticks=(), xlabel="free", ylabel="bound",
                 color=MEMBRANE_COL, size=22, label_size=22)
        c_sp = P.curve(fn_a, color=LIGAND_COL, width=5.2)
        bmax_ln = P.hline(100, label="Bmax", color=REF_COL, size=22, dashed=True)
        dl_kd = DashedLine(P.pt(5, 50), P.pt(5, 0), color=LIGAND_COL, stroke_width=2.8, dash_length=0.10)
        d_kd = Dot(P.pt(5, 50), radius=0.09, color=LIGAND_COL, stroke_color=TEXT, stroke_width=2.0)
        t_kd = T("Kd", size=22, color=LIGAND_COL, weight=BOLD).next_to(P.pt(5, 0), RIGHT, buff=0.14).shift(UP * 0.24)
        sch = scope_tag("schematic")
        self.play(FadeIn(mem), FadeIn(m_dots), FadeIn(P), Create(c_sp), Create(bmax_ln),
                  Create(dl_kd), FadeIn(d_kd), FadeIn(t_kd), FadeIn(sch), run_time=0.75)

        # Fill rungs on exact single-word cues from TASK.md (wrapped onto 2 lines so font stays 25 pt)
        self.at("radioactive")
        self.play(FadeIn(lad.fill(0, "Count hidden sites with\ntagged signals")), run_time=0.45)

        self.at("count")
        self.play(FadeIn(lad.fill(1, "Filter, wash, subtract\nnonspecific sticking")), run_time=0.45)

        self.at("the")
        self.play(FadeIn(lad.fill(2, "Bmax counts sites;\nKd measures grip")), run_time=0.45)

        self.at("that")
        self.play(FadeIn(lad.fill(3, "Check controls; binding\nis not response")), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S14: End Card
class S14End(EndCard):
    LINE = "Radioactive tags count receptors,\nand the concentration that fills half\nof them measures their grip."
