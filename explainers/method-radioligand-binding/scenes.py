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

        # Steady horizontal GRAY membrane strip spanning left and centre thirds
        # with 10 large evenly spaced GOLD cup-shaped hooks already standing on it.
        mem = membrane_strip(
            n_cups=10,
            length=8.2,
            thickness=0.34,
            cup_width=0.58,
            cup_height=0.38,
            cup_stroke=4.4,
        ).move_to([-1.25, -0.15, 0])

        def ringed_coat(scale=0.62, ring_opacity=0.65):
            c = glow_coat(scale=scale)
            r = 0.34 * scale * 1.35
            ticks = VGroup()
            for i in range(6):
                ang = i * TAU / 6 + 0.3
                d = np.array([np.cos(ang), np.sin(ang), 0])
                ticks.add(
                    Line(
                        d * r,
                        d * (r + 0.08),
                        color=LIGAND_COL,
                        stroke_width=2.2,
                        stroke_opacity=ring_opacity,
                    )
                )
            return VGroup(ticks, c)

        self.add(badge, mem)

        # (1) "radioligand binding" -> labels above and below membrane strip
        rl_lab = T("radioligand binding", size=34, color=LIGAND_COL, weight=BOLD).move_to([-1.25, 1.45, 0])
        hooks_lab = T("hooks = receptors", size=28, color=RECEPTOR_COL, weight=BOLD).move_to([-1.25, -0.95, 0])
        self.at("radioligand binding")
        self.play(FadeIn(rl_lab, shift=DOWN * 0.12), FadeIn(hooks_lab, shift=UP * 0.12), run_time=0.6)

        # On "radioactive tag": single TEAL dot with radiating tick ring above first GOLD cup
        tag_dot = radioligand_dot(radius=0.15, n_ticks=6, tick_len=0.08)
        tag_dot.move_to(mem.cups[0].get_center() + UP * 0.85)
        self.at("radioactive tag")
        self.play(FadeIn(tag_dot, scale=0.8), run_time=0.45)

        # Pulses gently on "count it"
        self.at("count it")
        self.play(tag_dot.animate.scale(1.32), rate_func=there_and_back, run_time=0.65)

        # (2) "glowing coats on 10 hooks": 10 tick-ringed TEAL coats fly in and hang on 10 cups
        # while 5 extra loose tick-ringed coats drift freely below the strip.
        self.at("glowing coats on 10")
        rng = np.random.default_rng(12)
        hung_coats = VGroup()
        for cup in mem.cups:
            c = ringed_coat(scale=0.58, ring_opacity=0.62)
            c.move_to(cup.get_center() + UP * 0.18)
            hung_coats.add(c)

        loose_positions = [
            [-4.4, -1.68, 0],
            [-2.85, -1.85, 0],
            [-1.25, -1.62, 0],
            [0.35, -1.88, 0],
            [1.90, -1.68, 0],
        ]
        loose_coats = VGroup()
        for p in loose_positions:
            lc = ringed_coat(scale=0.50, ring_opacity=0.52)
            lc.rotate(rng.uniform(-0.35, 0.35))
            lc.move_to(p)
            loose_coats.add(lc)

        self.play(
            FadeOut(tag_dot, run_time=0.25),
            FadeOut(hooks_lab, run_time=0.25),
            LaggedStart(
                *[FadeIn(c, shift=DOWN * 0.9) for c in hung_coats],
                lag_ratio=0.08,
            ),
            LaggedStart(
                *[FadeIn(lc, shift=UP * 0.5) for lc in loose_coats],
                lag_ratio=0.12,
            ),
            run_time=1.35,
        )

        # (3) "Filter out the loose coats": porous GRAY filter bar slides in beneath strip;
        # loose coats drop through pores and clear off-screen below.
        self.at("filter out the loose")
        f_bar = filter_slab(width=8.6, height=0.34).move_to([-1.25, -0.82, 0])
        self.play(FadeIn(f_bar, shift=LEFT * 1.4), run_time=0.5)
        self.play(
            loose_coats.animate.shift(DOWN * 3.4).set_opacity(0.0),
            run_time=0.95,
            rate_func=smooth,
        )
        self.remove(loose_coats)

        # (4) "and count": ten hung coats pulse sequentially L->R as crisp counter at right third runs 1..10
        self.at("and count")
        count_val = ValueTracker(1)
        count_box = RoundedRectangle(
            corner_radius=0.14,
            width=2.85,
            height=1.28,
            stroke_color=LIGAND_COL,
            stroke_width=2.8,
            fill_color=BG,
            fill_opacity=0.92,
        ).move_to([4.65, -0.15, 0])

        def _count_label():
            n = max(1, int(round(count_val.get_value())))
            g_word = "glow" if n == 1 else "glows"
            h_word = "hook" if n == 1 else "hooks"
            return T(
                f"{n} {g_word}\n= {n} {h_word}",
                size=28,
                color=LIGAND_COL,
                weight=BOLD,
            ).move_to(count_box.get_center())

        count_txt = always_redraw(_count_label)
        self.play(FadeIn(count_box), FadeIn(count_txt), run_time=0.22)
        for i, c in enumerate(hung_coats):
            count_val.set_value(i + 1)
            self.play(
                c.animate.scale(1.22),
                run_time=0.12,
                rate_func=there_and_back,
            )
        count_val.set_value(10)
        self.play(count_box.animate.set_stroke(color=GOLD, width=4.0), run_time=0.25)

        # (5) "One glow equals one receptor": bold label replaces counter;
        # each coat shrinks smoothly into a TEAL dot with radiating tick ring resting inside the exact same GOLD cup.
        self.at("one glow equals")
        eq_lab = T("1 glow =\n1 receptor", size=30, color=GOLD, weight=BOLD).move_to([4.65, -0.15, 0])
        final_dots = VGroup(*[
            radioligand_dot(radius=0.105, n_ticks=6, tick_len=0.06).move_to(cup.get_center() + UP * 0.05)
            for cup in mem.cups
        ])
        self.play(
            FadeOut(count_box),
            FadeOut(count_txt),
            FadeIn(eq_lab),
            *[Transform(hc, fd) for hc, fd in zip(hung_coats, final_dots)],
            run_time=0.95,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------ S03: High School Filter & Wash
class S03HsFilter(SpokenScene):
    def construct(self):
        # Start on Grade 7 and hop to High school on "mix the tissues'"
        badge = level_badge(0)
        tube = tube_outline(width=2.8, height=3.45).move_to([-0.3, -0.35, 0])
        liq = RoundedRectangle(corner_radius=0.16, width=2.55, height=2.15,
                               stroke_width=0, fill_color=LIGAND_COL, fill_opacity=0.10).move_to([-0.3, -0.92, 0])
        frags = VGroup(
            membrane_fragment(n_cups=2, length=1.28, angle=0.08).move_to([-0.68, -0.55, 0]),
            membrane_fragment(n_cups=2, length=1.28, angle=-0.10).move_to([0.18, -1.28, 0]),
        )
        hooks_echo = T("hooks", size=22, color=RECEPTOR_COL).set_opacity(0.85).next_to(frags[1].cups[0], DOWN, buff=0.28)
        self.add(badge, liq, tube, frags, hooks_echo)

        self.at("mix the tissues'")
        hop_badge(self, badge, 1, run_time=0.55)

        # Pour TEAL radioligand dots in, labeled 'radioligand' with faded sub-label 'glowing coats'
        rng = np.random.default_rng(3)
        dots = VGroup(*[radioligand_dot(radius=0.095, n_ticks=5, tick_len=0.055) for _ in range(10)])
        rl_lab = T("radioligand", size=28, color=LIGAND_COL, weight=BOLD).move_to([-0.3, 1.95, 0])
        rl_sub = T("glowing coats", size=22, color=LIGAND_COL).set_opacity(0.75).next_to(rl_lab, DOWN, buff=0.08)
        for i, d in enumerate(dots):
            d.move_to([-0.3 + rng.uniform(-0.8, 0.8), 1.65 + i * 0.12, 0])
        self.play(
            FadeIn(rl_lab),
            FadeIn(rl_sub),
            *[d.animate.move_to([-0.3 + rng.uniform(-0.95, 0.95), rng.uniform(-1.55, 0.05), 0]) for d in dots],
            run_time=1.0,
        )

        # (2) "binding and release balance": reversible docking + compact bound-count curve meter at right third
        self.at("binding and release")
        self.play(FadeOut(hooks_echo, run_time=0.3))
        m_plot = Plot(
            box=(2.5, 5.6, -1.55, 0.75),
            xr=(0, 6),
            yr=(0, 1.15),
            xticks=(),
            yticks=(),
            xlabel="time",
            ylabel="bound",
            color=MEMBRANE_COL,
            size=22,
            label_size=24,
        )
        m_sch = T("schematic", size=22, color=MEMBRANE_COL).next_to(m_plot, UP, buff=0.14)
        mt = ValueTracker(0.05)
        m_curve = m_plot.live_curve(lambda t: 0.92 * (1.0 - np.exp(-1.1 * t)), mt, color=LIGAND_COL, width=4.8)
        self.play(FadeIn(m_plot), FadeIn(m_sch), run_time=0.35)
        self.add(m_curve)

        cup_targets = [
            frags[0].cups[0].get_center() + UP * 0.05,
            frags[0].cups[1].get_center() + UP * 0.05,
            frags[1].cups[0].get_center() + UP * 0.05,
            frags[1].cups[1].get_center() + UP * 0.05,
        ]
        # Dock three dots as curve rises
        self.play(
            dots[0].animate.move_to(cup_targets[0]),
            dots[1].animate.move_to(cup_targets[1]),
            dots[2].animate.move_to(cup_targets[2]),
            dots[3].animate.move_to([-0.3 + rng.uniform(-0.85, 0.85), rng.uniform(-1.35, 0.0), 0]),
            mt.animate.set_value(2.6),
            run_time=1.05,
        )
        # Reversible swaps at equal rates while curve flattens steady
        self.play(
            dots[1].animate.move_to([0.55, -0.10, 0]),
            dots[4].animate.move_to(cup_targets[1]),
            dots[3].animate.move_to(cup_targets[3]),
            mt.animate.set_value(4.4),
            run_time=0.95,
        )
        self.play(
            dots[2].animate.move_to([-0.98, -0.15, 0]),
            dots[5].animate.move_to(cup_targets[2]),
            mt.animate.set_value(6.0),
            run_time=0.95,
        )

        # (3) "Filter and wash quickly": tube clears onto porous GRAY filter slab + waste flask below
        self.at("filter and wash")
        sw = stopwatch_icon(0.40).move_to([4.85, 1.55, 0])
        slab = filter_slab(width=4.8, height=0.38).move_to([-0.15, -0.35, 0])
        flask_body = Polygon(
            [-1.45, -1.28, 0], [1.15, -1.28, 0], [1.7, -2.65, 0], [-2.0, -2.65, 0],
            stroke_color=TEXT, stroke_width=2.8, fill_color=WASH_COL, fill_opacity=0.14,
        )
        bound_lbl = T("bound: coated hooks", size=26, color=LIGAND_COL, weight=BOLD).move_to([3.9, 0.15, 0])
        free_lbl = T("free: loose tags", size=26, color=WASH_COL, weight=BOLD).move_to([3.9, -1.95, 0])

        bound_dots = [dots[0], dots[4], dots[5], dots[3]]
        free_dots = [dots[1], dots[2], dots[6], dots[7], dots[8], dots[9]]

        f0_target = frags[0].copy().rotate(-0.08).move_to([-1.20, 0.0, 0])
        f0_target.shift(UP * (slab.get_top()[1] - f0_target.bar.get_bottom()[1]))
        f1_target = frags[1].copy().rotate(0.10).move_to([0.85, 0.0, 0])
        f1_target.shift(UP * (slab.get_top()[1] - f1_target.bar.get_bottom()[1]))

        new_targets = [
            f0_target.cups[0].get_center() + UP * 0.05,
            f0_target.cups[1].get_center() + UP * 0.05,
            f1_target.cups[0].get_center() + UP * 0.05,
            f1_target.cups[1].get_center() + UP * 0.05,
        ]
        free_above = [
            [-1.45, 1.25, 0],
            [-0.55, 0.88, 0],
            [0.25, 1.32, 0],
            [1.05, 0.92, 0],
            [-1.15, 0.72, 0],
            [0.45, 0.74, 0],
        ]

        self.play(
            FadeOut(VGroup(m_plot, m_sch, m_curve, rl_lab, rl_sub, liq, tube)),
            FadeIn(slab), FadeIn(flask_body), FadeIn(sw),
            frags[0].animate.rotate(-0.08).move_to(f0_target.get_center()),
            frags[1].animate.rotate(0.10).move_to(f1_target.get_center()),
            *[bd.animate.move_to(t) for bd, t in zip(bound_dots, new_targets)],
            *[fd.animate.move_to(p) for fd, p in zip(free_dots, free_above)],
            run_time=0.95,
        )

        # Blue wash droplets carry free dots through pores; stopwatch sweeps on "quickly"
        wash_drops = VGroup(*[
            Dot([-0.15 + rng.uniform(-1.55, 1.55), rng.uniform(1.05, 1.75), 0], radius=0.07, color=WASH_COL)
            for _ in range(14)
        ])
        self.play(
            FadeIn(wash_drops),
            Rotate(sw.hand, angle=-TAU * 0.55, about_point=sw.get_center()),
            *[wd.animate.move_to([-0.15 + rng.uniform(-1.35, 1.35), rng.uniform(-2.45, -1.65), 0]) for wd in wash_drops],
            *[fd.animate.move_to([-0.15 + rng.uniform(-1.25, 1.25), rng.uniform(-2.40, -1.65), 0]) for fd in free_dots],
            run_time=1.15,
            rate_func=smooth,
        )

        # On "before bound tags": one docked TEAL dot pops loose and slips through while others stay caught
        self.at("before bound tags")
        self.play(
            bound_dots[3].animate.move_to([0.78, -2.05, 0]),
            Rotate(sw.hand, angle=-TAU * 0.30, about_point=sw.get_center()),
            run_time=0.85,
            rate_func=smooth,
        )
        self.play(FadeIn(bound_lbl), FadeIn(free_lbl), run_time=0.4)

        self.at("loose tags")
        self.play(
            *[wd.animate.shift(DOWN * 0.12) for wd in wash_drops],
            *[fd.animate.shift(DOWN * 0.10) for fd in free_dots],
            Rotate(sw.hand, angle=-TAU * 0.15, about_point=sw.get_center()),
            run_time=0.85,
        )
        self.finish()


# ------------------------------------------------------------------ S04: High School Specific vs Nonspecific
class S04HsSpecific(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        # Stage (1): washed filter from s03 slides to left third, labeled 'total'; zoom slightly
        slab = filter_slab(width=4.5, height=0.38).move_to([-1.2, -0.35, 0])
        frag_l = membrane_fragment(n_cups=2, length=1.32, angle=0.0).move_to([-2.12, 0.03, 0])
        frag_r = membrane_fragment(n_cups=2, length=1.32, angle=0.0).move_to([-0.28, 0.03, 0])
        # Match s03_hs_filter: first 3 GOLD cups filled, 4th cup emptied during wash
        bound_cups = [frag_l.cups[0], frag_l.cups[1], frag_r.cups[0]]
        bound_dots = VGroup(*[
            radioligand_dot(radius=0.095, n_ticks=5, tick_len=0.055).move_to(c.get_center() + UP * 0.05)
            for c in bound_cups
        ])
        # Place 4 'stuck randomly' dots irregularly on BOTH membrane fragments and solid filter paper
        mem_sticky = VGroup(
            radioligand_dot(radius=0.085, n_ticks=5, tick_len=0.045).move_to(
                frag_l.bar.get_center() + np.array([0.06, -0.02, 0])
            ),
            radioligand_dot(radius=0.085, n_ticks=5, tick_len=0.045).move_to(
                frag_r.bar.get_center() + np.array([-0.14, 0.03, 0])
            ),
        )
        paper_sticky = VGroup(
            radioligand_dot(radius=0.085, n_ticks=5, tick_len=0.045).move_to(
                np.array([slab.get_left()[0] + 0.22, slab.get_center()[1] + 0.09, 0])
            ),
            radioligand_dot(radius=0.085, n_ticks=5, tick_len=0.045).move_to(
                np.array([-0.96, slab.get_center()[1] - 0.09, 0])
            ),
        )
        sticky_dots = VGroup(*mem_sticky, *paper_sticky)
        tot_lab = T("total", size=32, color=TEXT, weight=BOLD).next_to(slab, UP, buff=0.90)
        hooks_lbl = T("hooks", size=24, color=RECEPTOR_COL, weight=BOLD).next_to(frag_r.cups[1], RIGHT, buff=0.22)
        filter_art = VGroup(slab, frag_l, frag_r, bound_dots, sticky_dots)
        stage1 = VGroup(filter_art, tot_lab, hooks_lbl).move_to([0.25, -0.35, 0])
        tot_lab.set_opacity(0)
        hooks_lbl.set_opacity(0)
        self.add(badge, stage1)

        # Slide washed filter smoothly into zoomed view as narration introduces total binding
        self.play(
            stage1.animate.scale(1.22).move_to([-0.25, -0.35, 0]),
            run_time=1.4,
            rate_func=smooth,
        )

        self.at("total binding")
        self.play(
            tot_lab.animate(rate_func=smooth).set_opacity(1.0),
            hooks_lbl.animate(rate_func=smooth).set_opacity(1.0),
            *[bd.animate(rate_func=there_and_back).scale(1.22) for bd in bound_dots],
            *[sd.animate(rate_func=there_and_back).scale(1.22) for sd in sticky_dots],
            run_time=1.1,
        )

        sticky_rings = VGroup(*[
            Circle(radius=0.22, stroke_color=LIGAND_COL, stroke_width=2.6, fill_opacity=0).move_to(sd.get_center())
            for sd in sticky_dots
        ])
        for sr in sticky_rings:
            sr.layout_ok = True
        self.at("stuck randomly")
        self.play(
            FadeIn(sticky_rings),
            *[sd.animate(rate_func=there_and_back).scale(1.42) for sd in sticky_dots],
            run_time=0.85,
        )

        self.at("membrane")
        self.play(
            sticky_rings[0].animate(rate_func=there_and_back).scale(1.28),
            sticky_rings[1].animate(rate_func=there_and_back).scale(1.28),
            mem_sticky[0].animate(rate_func=there_and_back).scale(1.45),
            mem_sticky[1].animate(rate_func=there_and_back).scale(1.45),
            run_time=0.75,
        )

        self.at("filter paper")
        self.play(
            sticky_rings[2].animate(rate_func=there_and_back).scale(1.28),
            sticky_rings[3].animate(rate_func=there_and_back).scale(1.28),
            paper_sticky[0].animate(rate_func=there_and_back).scale(1.45),
            paper_sticky[1].animate(rate_func=there_and_back).scale(1.45),
            run_time=0.85,
        )

        # Stage (2): Two matched tubes side by side BEFORE filtering
        self.at("matched tube")
        self.play(FadeOut(stage1), FadeOut(sticky_rings), run_time=0.45)

        t_left = tube_outline(width=2.3, height=3.1).move_to([-2.4, -0.45, 0])
        t_right = tube_outline(width=2.3, height=3.1).move_to([2.4, -0.45, 0])
        fl_l = membrane_strip(n_cups=3, length=1.75, thickness=0.16, cup_width=0.38, cup_height=0.25, cup_stroke=3.6).move_to([-2.4, -0.95, 0])
        fl_r = membrane_strip(n_cups=3, length=1.75, thickness=0.16, cup_width=0.38, cup_height=0.25, cup_stroke=3.6).move_to([2.4, -0.95, 0])
        lbl_l = T("total tube", size=26, color=TEXT).next_to(t_left, DOWN, buff=0.22)
        lbl_r = T("excess unlabeled", size=26, color=UNLABELED_COL, weight=BOLD).next_to(t_right, DOWN, buff=0.20)
        lbl_r_sub = T("plain coats", size=22, color=UNLABELED_COL).set_opacity(0.85).next_to(lbl_r, DOWN, buff=0.06)

        teal_l = VGroup(*[
            radioligand_dot(radius=0.085, n_ticks=5, tick_len=0.045).move_to(c.get_center() + UP * 0.04)
            for c in fl_l.cups
        ])
        sticky_l = VGroup(
            radioligand_dot(radius=0.08, n_ticks=5, tick_len=0.04).move_to([-2.95, -1.12, 0]),
            radioligand_dot(radius=0.08, n_ticks=5, tick_len=0.04).move_to([-1.85, -1.12, 0]),
        )
        teal_r = VGroup(*[
            radioligand_dot(radius=0.085, n_ticks=5, tick_len=0.045).move_to(c.get_center() + UP * 0.04)
            for c in fl_r.cups
        ])
        sticky_r = VGroup(
            radioligand_dot(radius=0.08, n_ticks=5, tick_len=0.04).move_to([1.85, -1.12, 0]),
            radioligand_dot(radius=0.08, n_ticks=5, tick_len=0.04).move_to([2.95, -1.12, 0]),
        )
        tubes_grp = VGroup(t_left, t_right, fl_l, fl_r, lbl_l, teal_l, sticky_l, teal_r, sticky_r)
        self.play(FadeIn(tubes_grp), run_time=0.55)

        # Pour many round ORANGE dots (no tick ring) into right tube
        self.at("excess unlabeled")
        rng = np.random.default_rng(4)
        oranges = VGroup(*[
            unlabeled_dot(radius=0.085).move_to([2.4 + rng.uniform(-0.85, 0.85), 1.35 + i * 0.08, 0])
            for i in range(10)
        ])
        self.play(
            FadeIn(lbl_r),
            FadeIn(lbl_r_sub),
            *[o.animate.move_to([2.4 + rng.uniform(-0.85, 0.85), rng.uniform(-0.35, 0.85), 0]) for o in oranges],
            run_time=1.0,
        )

        # TEAL dots release on their own, ORANGE plain coats take the vacated hooks
        self.at("fill nearly every")
        cup_pts_r = [c.get_center() + UP * 0.04 for c in fl_r.cups]
        for i in range(3):
            self.play(
                teal_r[i].animate.move_to([2.4 + rng.uniform(-0.8, 0.8), rng.uniform(0.15, 0.85), 0]),
                run_time=0.35,
            )
            self.play(
                oranges[i].animate.move_to(cup_pts_r[i]),
                run_time=0.35,
            )

        # Stage (3): brief matching filter & wash across two porous GRAY slabs
        self.at("still counts")
        slab_l = filter_slab(width=2.6, height=0.28).move_to([-2.4, -1.05, 0])
        slab_r = filter_slab(width=2.6, height=0.28).move_to([2.4, -1.05, 0])
        self.play(
            FadeOut(VGroup(t_left, t_right, lbl_l, lbl_r, lbl_r_sub)),
            FadeIn(slab_l),
            FadeIn(slab_r),
            *[tr.animate.shift(DOWN * 1.45).set_opacity(0.0) for tr in teal_r],
            *[o.animate.shift(DOWN * 1.45).set_opacity(0.0) for o in oranges[3:]],
            run_time=0.95,
        )
        self.remove(t_left, t_right, lbl_l, lbl_r, lbl_r_sub, teal_r, *oranges[3:])

        # Stage (4): clear close-ups and build two vertical schematic bars
        self.at("estimates nonspecific")
        self.play(
            FadeOut(VGroup(slab_l, slab_r, fl_l, fl_r, teal_l, sticky_l, sticky_r, *oranges[:3])),
            run_time=0.45,
        )

        sch = scope_tag("schematic")
        base_y = -2.10
        bar_w = 1.85
        gray_h = 1.35
        teal_h = 2.55

        # Left bar: 'total' = GRAY ('random sticking') + TEAL
        l_gray = Rectangle(width=bar_w, height=gray_h, stroke_color=MEMBRANE_COL, stroke_width=2.5,
                           fill_color=MEMBRANE_COL, fill_opacity=0.65).move_to([-2.3, base_y + gray_h / 2, 0])
        l_teal = Rectangle(width=bar_w, height=teal_h, stroke_color=LIGAND_COL, stroke_width=2.5,
                           fill_color=LIGAND_COL, fill_opacity=0.82).move_to([-2.3, base_y + gray_h + teal_h / 2, 0])
        l_title = T("total", size=30, color=TEXT, weight=BOLD).next_to(l_gray, DOWN, buff=0.25)
        l_gray_lbl = T("random\nsticking", size=24, color=TEXT).move_to(l_gray.get_center())

        # Right bar: 'nonspecific binding' = matched GRAY segment + tag 'plain coats fill hooks'
        r_gray = Rectangle(width=bar_w, height=gray_h, stroke_color=MEMBRANE_COL, stroke_width=2.5,
                           fill_color=MEMBRANE_COL, fill_opacity=0.65).move_to([2.3, base_y + gray_h / 2, 0])
        r_title = T("nonspecific\nbinding", size=28, color=MEMBRANE_COL, weight=BOLD).next_to(r_gray, DOWN, buff=0.20)
        r_tag = T("plain coats\nfill hooks", size=22, color=UNLABELED_COL, weight=BOLD).next_to(r_gray, UP, buff=0.20)
        minus = T("−", size=52, color=TEXT, weight=BOLD).move_to([0.0, base_y + gray_h / 2, 0])

        self.play(
            FadeIn(sch),
            GrowFromEdge(l_gray, DOWN), GrowFromEdge(l_teal, DOWN), FadeIn(l_title), FadeIn(l_gray_lbl),
            GrowFromEdge(r_gray, DOWN), FadeIn(r_title), FadeIn(r_tag),
            run_time=1.0,
        )

        # Total minus nonspecific -> matched GRAY segments fade out together, leaving bright TEAL specific binding
        self.at("total minus")
        self.play(FadeIn(minus), run_time=0.3)
        self.play(
            l_gray.animate.set_opacity(0.0),
            l_gray_lbl.animate.set_opacity(0.0),
            l_title.animate.set_opacity(0.0),
            r_gray.animate.set_opacity(0.0),
            r_tag.animate.set_opacity(0.0),
            minus.animate.set_opacity(0.0),
            r_title.animate.set_opacity(0.0),
            run_time=0.9,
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
        # TEAL specific-binding bar from s04 shrinks gently to top centre
        spec_bar = Rectangle(
            width=1.85,
            height=2.55,
            stroke_color=LIGAND_COL,
            stroke_width=2.5,
            fill_color=LIGAND_COL,
            fill_opacity=0.82,
        ).move_to([-2.3, -0.82, 0])
        top_bar = Rectangle(
            width=1.8,
            height=0.36,
            stroke_color=LIGAND_COL,
            stroke_width=2.5,
            fill_color=LIGAND_COL,
            fill_opacity=0.82,
        ).move_to([0.0, 2.05, 0])
        top_lbl = T("specific binding", size=24, color=LIGAND_COL, weight=BOLD).next_to(top_bar, UP, buff=0.12)
        self.add(badge, spec_bar)

        # Single clean schematic icon centered at mid-frame:
        # multi-well assay plate + simple two-tone capsule + one small GOLD receptor cup
        plate = RoundedRectangle(
            corner_radius=0.14,
            width=3.6,
            height=2.1,
            stroke_color=TEXT,
            stroke_width=2.8,
            fill_color="#1A222C",
            fill_opacity=0.92,
        )
        hit_cells = {(0, 3), (1, 0), (2, 2)}  # dim wells: a hit competes, so less tracer is bound
        wells = VGroup(*[
            Circle(
                radius=0.19,
                stroke_color=LIGAND_COL,
                stroke_width=2.2,
                fill_color=LIGAND_COL,
                stroke_opacity=0.35 if (r, c) in hit_cells else 1.0,
                fill_opacity=0.10 if (r, c) in hit_cells else 0.75,
            ).move_to([-1.14 + c * 0.76, 0.56 - r * 0.56, 0])
            for r in range(3) for c in range(4)
        ])
        plate_grp = VGroup(plate, wells).move_to([-0.55, -0.45, 0])

        # Two-tone geometric capsule
        cap_l = RoundedRectangle(
            corner_radius=0.22,
            width=0.62,
            height=0.44,
            stroke_color=UNLABELED_COL,
            stroke_width=2.4,
            fill_color=UNLABELED_COL,
            fill_opacity=0.82,
        )
        cap_r = RoundedRectangle(
            corner_radius=0.22,
            width=0.62,
            height=0.44,
            stroke_color=TEXT,
            stroke_width=2.4,
            fill_color=TEXT,
            fill_opacity=0.72,
        ).next_to(cap_l, RIGHT, buff=-0.12)
        capsule = VGroup(cap_l, cap_r).move_to([2.35, 0.02, 0])

        cup = receptor_cup(RECEPTOR_COL, width=0.76, height=0.48, stroke_width=4.8).move_to([2.35, -1.00, 0])
        main_grp = VGroup(plate_grp, capsule, cup)
        lbl = T("drug screening", size=34, color=TEXT, weight=BOLD).move_to([0.35, -2.25, 0])
        hit_lbl = T("hit: less tracer", size=28, color=TEXT, weight=BOLD).move_to([2.0, 1.15, 0])
        feed_arr = Arrow(top_bar.get_bottom(), [0.0, 0.78, 0], color=LIGAND_COL, stroke_width=3.2, buff=0.10)

        self.play(
            Transform(spec_bar, top_bar),
            FadeIn(top_lbl),
            run_time=0.85,
            rate_func=smooth,
        )
        self.play(
            GrowArrow(feed_arr),
            FadeIn(main_grp, scale=0.92),
            FadeIn(lbl, shift=UP * 0.12),
            run_time=0.85,
        )
        # Soft glow pulse on hit wells during "screen candidate drugs"
        self.at("screen candidate")
        self.play(FadeIn(hit_lbl), run_time=0.4)
        hits = VGroup(*[wells[r * 4 + c] for r in range(3) for c in range(4) if (r, c) in hit_cells])
        self.play(
            hits.animate.scale(1.16),
            capsule.animate.shift(DOWN * 0.18),
            rate_func=there_and_back,
            run_time=1.05,
        )
        self.finish()


# ------------------------------------------------------------------ S06: College Saturation
class S06ColSaturation(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # Brief row of 5 matched tubes with progressively denser TEAL dots along the top
        rng = np.random.default_rng(6)
        tubes = VGroup()
        for i in range(5):
            t = tube_outline(width=1.10, height=1.75).move_to([-2.4 + i * 1.45, 0.85, 0])
            n_dots = 2 + i * 4
            tdots = VGroup(*[
                radioligand_dot(radius=0.052, n_ticks=4, tick_len=0.028).move_to(
                    t.get_center() + np.array([rng.uniform(-0.34, 0.34), rng.uniform(-0.60, 0.50), 0])
                )
                for _ in range(n_dots)
            ])
            tubes.add(VGroup(t, tdots))
        self.add(tubes)

        self.at("raise the free")
        hop_badge(self, badge, 2, run_time=0.55)
        self.play(
            LaggedStart(*[t.animate.shift(UP * 0.14) for t in tubes], lag_ratio=0.08),
            rate_func=there_and_back,
            run_time=0.55,
        )

        # Realistic lab-plot styling: subtle gridlines, crisp axes, NO numeric axis ticks
        P = saturation_plot(show_xticks=False)
        sch = scope_tag("schematic")
        grid = VGroup()
        for gx in (20, 40, 60, 80):
            grid.add(Line(P.pt(gx, 0), P.pt(gx, 112), color=MEMBRANE_COL, stroke_width=0.9, stroke_opacity=0.22))
        for gy in (25, 50, 75, 100):
            grid.add(Line(P.pt(0, gy), P.pt(80, gy), color=MEMBRANE_COL, stroke_width=0.9, stroke_opacity=0.22))

        # 7 measured concentrations with simulated scatter and short vertical error bars
        data_rng = np.random.default_rng(60)
        xs_meas = np.array([2.5, 5.0, 10.0, 20.0, 35.0, 55.0, 75.0])
        ns_ys = fn_ns(xs_meas) + data_rng.normal(0, 2.2, len(xs_meas))
        sp_ys = fn_a(xs_meas) + data_rng.normal(0, 2.8, len(xs_meas))
        ns_err = 3.2
        sp_err = 4.0
        # keep every marker and its error bar on or above the x axis (no negative bound amount)
        ns_ys = np.maximum(ns_ys, ns_err + 2.5)
        sp_ys = np.maximum(sp_ys, sp_err + 2.5)

        def make_pts(xs, ys, err, is_spec=True):
            grp = VGroup()
            for x, y in zip(xs, ys):
                ebar = Line(P.pt(x, max(0, y - err)), P.pt(x, min(110, y + err)),
                            color=LIGAND_COL if is_spec else MEMBRANE_COL, stroke_width=2.0)
                if is_spec:
                    mk = Dot(P.pt(x, y), radius=0.09, color=LIGAND_COL, stroke_color=TEXT, stroke_width=1.4)
                else:
                    mk = Square(side_length=0.16, stroke_color=MEMBRANE_COL, stroke_width=2.2,
                                fill_color=BG, fill_opacity=1.0).move_to(P.pt(x, y))
                grp.add(ebar, mk)
            return grp

        ns_pts = make_pts(xs_meas, ns_ys, ns_err, is_spec=False)
        sp_pts = make_pts(xs_meas, sp_ys, sp_err, is_spec=True)

        t_ns = ValueTracker(0.0)
        ns_curve = P.live_curve(fn_ns, t_ns, color=MEMBRANE_COL, width=4.4)
        ns_lbl = T("nonspecific", size=24, color=MEMBRANE_COL).move_to(P.pt(62, 16))

        t_sp = ValueTracker(0.0)
        sp_curve = P.live_curve(fn_a, t_sp, color=LIGAND_COL, width=5.6)
        sp_dot = P.dot(lambda: t_sp.get_value(), lambda: fn_a(t_sp.get_value()),
                       color=LIGAND_COL, ring=TEXT, radius=0.10)
        sp_lbl = T("specific", size=26, color=LIGAND_COL, weight=BOLD).move_to(P.pt(40, 74))

        strip = cup_strip_vertical(n=10, pos=(5.75, 0.1, 0), height=3.8)
        strip_lbl = T("10 hooks", size=24, color=RECEPTOR_COL).next_to(strip.cups, UP, buff=0.20)
        for d in strip.dots:
            d.set_opacity(0.0)

        # Slide tubes off top as plot opens directly WITH its first data points (never empty axes)
        self.play(
            tubes.animate.shift(UP * 3.8).set_opacity(0.0),
            FadeIn(grid), FadeIn(P), FadeIn(sch),
            FadeIn(ns_pts), FadeIn(sp_pts),
            FadeIn(strip.cups), FadeIn(strip_lbl),
            run_time=0.95,
        )
        self.remove(tubes)
        self.add(ns_curve, sp_curve, strip.dots)

        # Nonspecific straight rising line threads through open GRAY squares
        self.at("non")
        self.play(t_ns.animate.set_value(80), FadeIn(ns_lbl), run_time=2.3, rate_func=smooth)

        # Specific smooth hyperbola threads through filled TEAL circles; 10 GOLD hooks fill in step (never all 10)
        def sync_cups(mob):
            frac = fn_a(t_sp.get_value()) / 100.0
            n_full = int(np.floor(frac * 10.0))  # 5 at x=5, 9 at x=80
            for i, d in enumerate(strip.dots):
                d.set_opacity(1.0 if i < n_full else 0.0)

        strip.dots.add_updater(sync_cups)
        self.add(sp_dot)
        self.at("specific binding")
        self.play(t_sp.animate.set_value(80), FadeIn(sp_lbl), run_time=2.8, rate_func=smooth)
        strip.dots.remove_updater(sync_cups)

        # Ceiling Bmax line
        self.at("that ceiling")
        bmax_ln = P.hline(100, label="Bmax", color=REF_COL, size=28, dashed=True)
        self.play(Create(bmax_ln), run_time=0.75)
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
        P = saturation_plot(box=(-3.1, 3.6, -2.15, 2.35), show_xticks=True)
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

        # Kd tags at both feet + half-filled 10 GOLD hooks strip at right third
        self.at("kd")
        kd_a = T("Kd = 5 nM", size=22, color=LIGAND_COL, weight=BOLD).next_to(P.pt(0, 18), LEFT, buff=0.22)
        kd_b = T("Kd = 20 nM", size=22, color=LIGAND_B_COL, weight=BOLD).move_to(P.pt(38, 30))

        # Compact vertical strip of 10 GOLD coat hooks: 5 full, 5 empty
        strip = cup_strip_vertical(n=10, pos=(5.12, 0.98, 0), height=2.92)
        for i, d in enumerate(strip.dots):
            d.set_opacity(1.0 if i < 5 else 0.0)
        strip_lbl = T("half the hooks\nfull at Kd", size=22, color=RECEPTOR_COL, weight=BOLD).move_to([5.12, -1.06, 0])
        self.play(FadeIn(kd_a), FadeIn(kd_b), FadeIn(strip), FadeIn(strip_lbl), run_time=0.65)

        # Arrow sliding left along x-axis: "lower Kd = tighter"
        self.at("lower kd")
        arr_left = Arrow(P.pt(72, 10), P.pt(26, 10), color=GOLD, stroke_width=4.0, buff=0.05)
        arr_lbl = T("lower Kd = tighter", size=24, color=GOLD, weight=BOLD).next_to(arr_left, UP, buff=0.12)
        self.play(GrowArrow(arr_left), FadeIn(arr_lbl), run_time=1.45)

        # Arithmetic directly below the hook strip at right third
        self.at("20 divided")
        eq1 = M("20 ÷ 5 = 4", size=32, color=TEXT).move_to([5.12, -1.85, 0])
        self.play(FadeIn(eq1, shift=UP * 0.15), run_time=0.65)
        self.at("a grips")
        eq2 = T("A: 4× tighter\nbinding", size=26, color=LIGAND_COL, weight=BOLD).move_to([5.12, -2.62, 0])
        self.play(FadeIn(eq2, shift=UP * 0.15), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S10: Graduate Controls
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        # Small top-left inset keeping saturation plot with Kd mark
        inset_P = Plot(box=(-6.0, -4.1, 0.05, 1.30), xr=(0, 80), yr=(0, 110),
                       color=MEMBRANE_COL, size=22, label_size=22)
        inset_c = inset_P.curve(fn_a, color=LIGAND_COL, width=3.5)
        inset_dl = DashedLine(inset_P.pt(5, 50), inset_P.pt(5, 0), color=LIGAND_COL, stroke_width=2.0)
        inset_lbl = T("Kd", size=22, color=LIGAND_COL, weight=BOLD).next_to(inset_P.pt(5, 0), RIGHT, buff=0.08).shift(UP * 0.18)
        inset = VGroup(inset_P, inset_c, inset_dl, inset_lbl)
        sch = scope_tag("schematic")
        self.add(badge, inset, sch)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.55)

        # Side-by-side time-course panels (realistic lab-plot style, subtle gridlines, NO numeric ticks)
        def make_grid(P):
            g = VGroup()
            for gx in (2, 4, 6, 8, 10):
                g.add(Line(P.pt(gx, 0), P.pt(gx, 1.15), color=MEMBRANE_COL, stroke_width=0.9, stroke_opacity=0.22))
            for gy in (0.25, 0.5, 0.75, 1.0):
                g.add(Line(P.pt(0, gy), P.pt(10, gy), color=MEMBRANE_COL, stroke_width=0.9, stroke_opacity=0.22))
            return g

        P_l = Plot(box=(-5.45, -0.75, -1.85, 0.78), xr=(0, 10), yr=(0, 1.15),
                   xticks=(), yticks=(), xlabel="time", ylabel="bound radioligand",
                   color=MEMBRANE_COL, size=22, label_size=22)
        P_r = Plot(box=(0.95, 5.65, -1.85, 0.78), xr=(0, 10), yr=(0, 1.15),
                   xticks=(), yticks=(), xlabel="time", ylabel="bound radioligand",
                   color=MEMBRANE_COL, size=22, label_size=22)
        grid_l = make_grid(P_l)
        grid_r = make_grid(P_r)

        pill_l = RoundedRectangle(corner_radius=0.14, width=3.55, height=0.56,
                                  stroke_color=LIGAND_COL, stroke_width=2.4,
                                  fill_color=LIGAND_COL, fill_opacity=0.16).move_to([-3.10, 1.72, 0])
        pill_l_t = T("good run: balance", size=24, color=LIGAND_COL, weight=BOLD).move_to(pill_l.get_center())
        pill_r = RoundedRectangle(corner_radius=0.14, width=3.75, height=0.56,
                                  stroke_color=WARN_COL, stroke_width=2.4,
                                  fill_color=WARN_COL, fill_opacity=0.16).move_to([3.30, 1.72, 0])
        pill_r_t = T("failed run: too soon", size=24, color=WARN_COL, weight=BOLD).move_to(pill_r.get_center())

        self.at("measure binding")
        self.play(
            FadeOut(inset),
            FadeIn(grid_l), FadeIn(P_l), FadeIn(pill_l), FadeIn(pill_l_t),
            FadeIn(grid_r), FadeIn(P_r), FadeIn(pill_r), FadeIn(pill_r_t),
            run_time=0.65,
        )

        fn_ok = lambda t: 1.0 - np.exp(-t)
        fn_bad = lambda t: 1.0 - np.exp(-0.25 * t)
        rng = np.random.default_rng(10)

        # (1) Left half: 7 TEAL filled circles with scatter + error bars along smooth curve to plateau 'balance'
        t_ok_pts = np.array([0.8, 1.6, 2.8, 4.2, 5.8, 7.6, 9.2])
        y_ok_pts = fn_ok(t_ok_pts) + rng.normal(0, 0.032, len(t_ok_pts))
        pts_ok = VGroup()
        for t, y in zip(t_ok_pts, y_ok_pts):
            pts_ok.add(Line(P_l.pt(t, max(0.02, y - 0.055)), P_l.pt(t, min(1.12, y + 0.055)),
                            color=LIGAND_COL, stroke_width=2.0))
            pts_ok.add(Dot(P_l.pt(t, y), radius=0.08, color=LIGAND_COL, stroke_color=TEXT, stroke_width=1.2))
        plat_ln = P_l.hline(1.0, label="", color=REF_COL, size=22, dashed=True)
        plat_lbl = T("balance", size=22, color=REF_COL).move_to(P_l.pt(8.2, 1.18))
        t1 = ValueTracker(0.0)
        c_ok = P_l.live_curve(fn_ok, t1, color=LIGAND_COL, width=5.0)
        self.add(c_ok)

        self.at("a good run")
        self.play(
            t1.animate.set_value(10.0),
            FadeIn(pts_ok),
            Create(plat_ln),
            FadeIn(plat_lbl),
            run_time=1.8,
            rate_func=smooth,
        )

        # (2) Right half: open RED circle points climbing steeply along dashed RED curve cut off by filter / STOP
        t_bad_pts = np.array([0.6, 1.2, 1.8, 2.4, 3.0, 3.5, 4.0])
        y_bad_pts = fn_bad(t_bad_pts) + rng.normal(0, 0.025, len(t_bad_pts))
        pts_bad = VGroup()
        for t, y in zip(t_bad_pts, y_bad_pts):
            pts_bad.add(Line(P_r.pt(t, max(0.02, y - 0.05)), P_r.pt(t, min(1.10, y + 0.05)),
                             color=WARN_COL, stroke_width=2.0))
            pts_bad.add(Circle(radius=0.075, stroke_color=WARN_COL, stroke_width=2.4,
                               fill_color=BG, fill_opacity=1.0).move_to(P_r.pt(t, y)))

        t2 = ValueTracker(0.0)
        c_bad = always_redraw(lambda: DashedVMobject(
            P_r.curve(fn_bad, x0=0, x1=max(0.05, t2.get_value()), color=WARN_COL, width=5.0),
            num_dashes=16, dashed_ratio=0.55,
        ))
        self.add(c_bad)

        self.at("if the points")
        self.play(
            t2.animate.set_value(4.0),
            FadeIn(pts_bad),
            run_time=1.35,
            rate_func=smooth,
        )
        stop_ln = DashedLine(P_r.pt(4.0, 0), P_r.pt(4.0, 1.12), color=WARN_COL, stroke_width=4.0, dash_length=0.11)
        stop_lbl = T("filter / STOP", size=22, color=WARN_COL, weight=BOLD).next_to(P_r.pt(4.0, 1.12), RIGHT, buff=0.10).shift(DOWN * 0.14)
        sub_bad = T("still rising − stopped too soon", size=22, color=WARN_COL, weight=BOLD).move_to([3.30, -2.62, 0])
        self.play(Create(stop_ln), FadeIn(stop_lbl), FadeIn(sub_bad), run_time=0.55)

        # On "cannot trust": compact 'Kd?' chip beside STOP line crossed by a clean RED X
        self.at("cannot trust")
        kd_box = RoundedRectangle(corner_radius=0.10, width=1.05, height=0.58,
                                  stroke_color=WARN_COL, stroke_width=2.4,
                                  fill_color=BG, fill_opacity=0.92).move_to(P_r.pt(6.9, 0.56))
        kd_q = T("Kd?", size=26, color=TEXT, weight=BOLD).move_to(kd_box.get_center())
        x_a = Line(kd_box.get_corner(UL) + DR * 0.08, kd_box.get_corner(DR) + UL * 0.08, color=WARN_COL, stroke_width=4.0)
        x_b = Line(kd_box.get_corner(UR) + DL * 0.08, kd_box.get_corner(DL) + UR * 0.08, color=WARN_COL, stroke_width=4.0)
        x_a.layout_ok = True
        x_b.layout_ok = True
        self.play(FadeIn(kd_box), FadeIn(kd_q), Create(x_a), Create(x_b), run_time=0.6)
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

        # Right side: GRAY membrane strip lined with 10 GOLD hooks (5 occupied) beside compact saturation curve
        mem = membrane_strip(n_cups=10, length=4.6, thickness=0.24,
                             alt_indices=(), cup_width=0.32, cup_height=0.22, cup_stroke=3.2).move_to([3.45, 1.35, 0])
        m_dots = VGroup(*[
            radioligand_dot(radius=0.068, n_ticks=5, tick_len=0.038).move_to(mem.cups[i].get_center() + UP * 0.04)
            for i in range(5)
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
        self.play(FadeIn(lad.fill(3, "Check balance before\ntrusting Kd")), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S14: End Card
class S14End(EndCard):
    LINE = "Radioactive tags count receptors,\nand the concentration that fills half\nof them measures their grip."
