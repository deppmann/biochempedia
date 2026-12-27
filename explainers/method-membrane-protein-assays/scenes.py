"""
Protease Protection: Mapping Membrane Topology (ladder film)
=============================================================

COLOUR MAP (one colour per concept, kept across every scene):
- SLATE       #6D829E   lipid bilayer membrane / box wall / sac wall
- LUMEN_TEAL  #25897E   inner fluid / lumen (lower face of flat patch, interior of box & sac)
- VIOLET      #A87DF5   embedded target protein (cord threaded through the box wall)
- GOLD_TAG    #F2D150   outer protein end / gold tag
- CYAN        #3CE6FA   inner protein end / cyan tag (distinct from LUMEN_TEAL and SLATE)
- CORAL       #F46B6B   protease / outside scissors
- MAGENTA     #E04DA0   soap-like detergent / detergent-lipid particles
- CTRL_GREEN  #7AD06C   known cuttable lumen protein control
- PALE        #DCE3EC   unmarked proteins / unmarked ends
- WARN_RED    #FC6255   warning outline on failed control cases
- GOLD        #D4A843   active ladder rung and level name (matches bp_ladder.py)
- GEL_BG      #E8EDF4   pale antibody detection strip background (high-contrast dark bands)
- BAND_DARK   #141821   solid dark antibody band on pale gel strips

CARRIED WORLD:
A cross-section SLATE-BLUE lipid bilayer membrane patch with LUMEN_TEAL fluid on its inner
face and dark fluid on its outer face. It starts as a zoomed-in flat patch from a culture
dish (s00), morphs to a sealed box analogy (s02), reseals from broken arcs into a closed sac
with a LUMEN_TEAL interior (s04), and stays as that carried sac through the receptor use
case, assay readout, predict pause, answer, controls, and close (s05–s13).

SCENE-BY-SCENE MOTION (what changes and what drives it):
- s00_hook:          Culture dish zooms smoothly into flat SLATE bilayer patch (centre+right)
                     with two unmarked PALE proteins; '?' chips pulse on embedded protein
                     ends; 'protease protection' chip fades in above.
- s01_title:         Standard TitleCard (silent, 2 s).
- s02_g7_analogy:    Flat patch morphs into closed SLATE box (TEAL interior) with VIOLET cord
                     threaded through top-right wall (GOLD outside, CYAN inside); CORAL
                     scissors drift in, bounce off wall, snip GOLD end; TEAL glow traces
                     inside wall around untouched CYAN end.
- s04_hs_topology:   Hex hops to High school; broken SLATE arcs reseal into closed sac around
                     TEAL lumen with VIOLET protein fixed; 'topology' fades in above with
                     pointers to 'outside' and 'lumen'; CORAL protease bounces off wall and
                     clips only the outer pale end.
- s05_hs_uses:       Carried sac shifts left-centre with exposed receptor; vial icon fades in
                     at right labeled 'drug developer', then clears before College.
- s06_col_readout:   Hex hops to College; lone horizontal VIOLET protein at left receives GOLD
                     and CYAN tag dots; right two-thirds shows pale 'GOLD TAG' and 'CYAN TAG'
                     strips with size arrow, temporary demo bars, Y-shaped antibodies, and
                     one crisp dark untouched band per strip.
- s07_col_predict:   Left '?' card hides carried sac; right shows pale 'GOLD TAG'/'CYAN TAG'
                     strips with extra-large '- prot' and '+ prot' headers; '- prot' bands
                     appear, then '+ prot' shows empty gold and lower clipped cyan band with
                     dashed uncut line; top banner asks 'Which side does each tag face?'.
- s08_pause:         PredictPause holds exact s07_col_predict frame for 4.5 s.
- s09_col_answer:    '?' cover lifts to reveal spanning VIOLET protein (GOLD out, CYAN in);
                     CORAL scissors snip GOLD tag while empty gold slot pulses; TEAL glow
                     traces wall around CYAN while lower surviving cyan band pulses.
- s10_grad_controls: Hex hops to Graduate; Control 1 two-panel layout: EXPECTED (left, TEAL)
                     dissolves sac into MAGENTA particles and cuts both bands empty; CUTTING
                     UNCONFIRMED (right, RED) keeps surviving CYAN band with highlight ring.
- s11_grad_limits:   Control 2 two-panel mirror layout: EXPECTED (left, TEAL) keeps GREEN
                     lumen protein protected inside sealed sac with dark band; SEAL SUSPECT
                     (right, RED) shows gapped sac letting protease cut GREEN protein empty.
- s12_grad_enabled:  Carried sac floats calmly in centre; three check-chips ('sealed sacs',
                     'two tags', 'both controls') fade in one per spoken clause.
- s13_close:         Corner badge grows into full HopLadder (here=3); carried sac drifts
                     gently at right; four rung lines fill on spoken cues.
- s14_end:           Standard EndCard (silent, 3.5 s).
"""
import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ concept colours
SLATE       = "#6D829E"
LUMEN_TEAL  = "#25897E"
VIOLET      = "#A87DF5"
GOLD_TAG    = "#F2D150"
CYAN        = "#3CE6FA"
CORAL       = "#F46B6B"
MAGENTA     = "#E04DA0"
CTRL_GREEN  = "#7AD06C"
PALE        = "#DCE3EC"
WARN_RED    = "#FC6255"
GEL_BG      = "#E8EDF4"
BAND_DARK   = "#141821"
ICE         = "#BCEBFF"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ level badge
def level_badge(level_index):
    """Mini hop ladder in top-left safe box (x -6.3..-3.6, y 1.7..3.5).
    Same size and place in every spoken scene after the title card and pause."""
    x = -5.85
    y_bot = 1.92
    sp = 0.42
    half = 0.24
    top = y_bot + 3 * sp
    rails = VGroup(
        Line([x - half, y_bot - 0.14, 0], [x - half, top + 0.22, 0], color=TEXT, stroke_width=3.2),
        Line([x + half, y_bot - 0.14, 0], [x + half, top + 0.22, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x - half, y_bot + i * sp, 0], [x + half, y_bot + i * sp, 0], color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([x - half * 0.82, y_bot + level_index * sp, 0],
                [x + half * 0.82, y_bot + level_index * sp, 0],
                color=GOLD, stroke_width=4.6)
    gold.layout_ok = True
    hexm = hex_mascot(0.36)
    hexm.layout_ok = True
    hexm.move_to([x, y_bot + level_index * sp + hexm.height / 2 + 0.03, 0])
    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.24, y_bot + level_index * sp + 0.05, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold, hexm, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hexm
    g.label = label
    g.bx = x
    g.by_bot = y_bot
    g.bsp = sp
    g.level = level_index
    return g


def hop_badge(scene, badge, new_level):
    """Hop Hex up one rung, move gold highlight, swap level name, pulse badge once."""
    old_label = badge.label
    new_y = badge.by_bot + new_level * badge.bsp
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([badge.bx + 0.24 + 0.24, new_y + 0.05, 0], aligned_edge=LEFT)
    badge.level = new_level
    badge.label = new_label
    scene.play(
        badge.hex.animate(path_arc=-1.05).move_to([badge.bx, new_y + badge.hex.height / 2 + 0.03, 0]),
        badge.gold.animate.move_to([badge.bx, new_y, 0]),
        FadeOut(old_label),
        run_time=0.32,
        rate_func=smooth,
    )
    scene.remove(old_label)
    scene.play(FadeIn(new_label), run_time=0.26)
    scene.play(badge.animate.scale(1.14), rate_func=there_and_back, run_time=0.22)
    badge.submobjects = [badge.rails, badge.rungs, badge.gold, badge.hex, new_label]


# ------------------------------------------------------------------ shared drawing helpers
def make_scissors(scale=0.58, color=CORAL):
    """Simple schematic protease scissor icon (two blades + two handle rings)."""
    b1 = Line([-0.55, -0.18, 0], [0.55, 0.28, 0], color=color, stroke_width=5)
    b2 = Line([-0.55, 0.18, 0], [0.55, -0.28, 0], color=color, stroke_width=5)
    r1 = Circle(radius=0.14, color=color, stroke_width=3.5).move_to([-0.68, -0.24, 0])
    r2 = Circle(radius=0.14, color=color, stroke_width=3.5).move_to([-0.68, 0.24, 0])
    pivot = Dot([0.02, 0, 0], radius=0.05, color=TEXT)
    return VGroup(b1, b2, r1, r2, pivot).scale(scale)


def make_snip_anim(sc, times=2):
    """Quick snip animation rotating scissor blades slightly around pivot."""
    p = sc[4].get_center()
    return Succession(*[
        AnimationGroup(
            Rotate(sc[0], -0.26, about_point=p),
            Rotate(sc[1], 0.26, about_point=p),
            Rotate(sc[2], -0.26, about_point=p),
            Rotate(sc[3], 0.26, about_point=p),
            rate_func=there_and_back,
            run_time=0.18,
        )
        for _ in range(times)
    ])


def make_antibody_y(color=GOLD_TAG, scale=0.65):
    """Simple Y-shaped schematic antibody icon."""
    stem = Line([0, -0.45, 0], [0, 0.05, 0], color=TEXT, stroke_width=4.0)
    arm_l = Line([0, 0.05, 0], [-0.36, 0.42, 0], color=TEXT, stroke_width=4.0)
    arm_r = Line([0, 0.05, 0], [0.36, 0.42, 0], color=TEXT, stroke_width=4.0)
    tip_l = Dot([-0.36, 0.42, 0], radius=0.09, color=color)
    tip_r = Dot([0.36, 0.42, 0], radius=0.09, color=color)
    return VGroup(stem, arm_l, arm_r, tip_l, tip_r).scale(scale)


def make_bilayer_patch(width=7.4, x_center=0.0, y_center=0.0, thickness=0.82,
                       n_lipids=18, with_fluid=True, fluid_h=2.0):
    """Flat SLATE-BLUE lipid bilayer patch with optional LUMEN_TEAL lower fluid."""
    g = VGroup()
    if with_fluid:
        fluid_bot = Rectangle(
            width=width, height=fluid_h, fill_color=LUMEN_TEAL, fill_opacity=0.26,
            stroke_width=0,
        ).move_to([x_center, y_center - thickness / 2 - fluid_h / 2, 0])
        g.add(fluid_bot)
    core = Rectangle(
        width=width, height=thickness, fill_color=SLATE, fill_opacity=0.30,
        stroke_color=SLATE, stroke_width=2.6,
    ).move_to([x_center, y_center, 0])
    heads_top = VGroup()
    heads_bot = VGroup()
    xs = np.linspace(x_center - width / 2 + 0.22, x_center + width / 2 - 0.22, n_lipids)
    r = min(0.115, (width / n_lipids) * 0.27)
    for x in xs:
        heads_top.add(Circle(radius=r, fill_color=SLATE, fill_opacity=0.95,
                             stroke_color=SLATE, stroke_width=1.2).move_to([x, y_center + thickness / 2, 0]))
        heads_bot.add(Circle(radius=r, fill_color=SLATE, fill_opacity=0.95,
                             stroke_color=SLATE, stroke_width=1.2).move_to([x, y_center - thickness / 2, 0]))
    g.add(core, heads_top, heads_bot)
    g.core = core
    return g


def make_spanning_protein(x=0.0, y_center=0.0, body_h=1.28, body_w=0.58,
                          body_color=VIOLET, top_color=PALE, bot_color=PALE):
    """Schematic embedded protein spanning a bilayer with an end on each face."""
    body = RoundedRectangle(
        corner_radius=0.22, width=body_w, height=body_h,
        fill_color=body_color, fill_opacity=0.90, stroke_color=TEXT, stroke_width=2.0,
    ).move_to([x, y_center, 0])
    top_end = RoundedRectangle(
        corner_radius=0.14, width=body_w * 0.88, height=0.40,
        fill_color=top_color, fill_opacity=0.96, stroke_color=top_color, stroke_width=2.0,
    ).move_to([x, y_center + body_h / 2 + 0.24, 0])
    bot_end = RoundedRectangle(
        corner_radius=0.14, width=body_w * 0.88, height=0.40,
        fill_color=bot_color, fill_opacity=0.96, stroke_color=bot_color, stroke_width=2.0,
    ).move_to([x, y_center - body_h / 2 - 0.24, 0])
    g = VGroup(body, top_end, bot_end)
    g.body = body
    g.top_end = top_end
    g.bot_end = bot_end
    return g


def make_surface_protein(x=-2.2, y_top=0.34, color=PALE):
    """Schematic surface protein resting on the upper face of a membrane."""
    return RoundedRectangle(
        corner_radius=0.24, width=1.16, height=0.54,
        fill_color=color, fill_opacity=0.92, stroke_color=TEXT, stroke_width=2.0,
    ).move_to([x, y_top + 0.36, 0])


def make_sac(center=np.array([-2.2, -0.35, 0.0]), radius=1.55, wall_w=0.30,
             body_color=VIOLET, top_color=GOLD_TAG, bot_color=CYAN,
             with_protein=True, protein_angle=0.0, lumen_color=LUMEN_TEAL,
             gap_center=None, gap_angle=0.0):
    """Closed (or gapped) SLATE-BLUE sac enclosing LUMEN_TEAL lumen."""
    c = np.array(center, dtype=float)
    lumen = Circle(radius=radius - wall_w / 2, fill_color=lumen_color,
                   fill_opacity=0.30, stroke_width=0).move_to(c)
    if gap_center is None or gap_angle <= 0:
        outer = Circle(radius=radius + wall_w / 2, stroke_color=SLATE, stroke_width=4.0, fill_opacity=0).move_to(c)
        inner = Circle(radius=radius - wall_w / 2, stroke_color=SLATE, stroke_width=4.0, fill_opacity=0).move_to(c)
        ring = Annulus(inner_radius=radius - wall_w / 2, outer_radius=radius + wall_w / 2,
                       fill_color=SLATE, fill_opacity=0.28, stroke_width=0).move_to(c)
        wall = VGroup(ring, outer, inner)
    else:
        span = 2 * np.pi - gap_angle
        start = gap_center + gap_angle / 2
        outer = Arc(radius=radius + wall_w / 2, start_angle=start, angle=span,
                    color=SLATE, stroke_width=4.2, arc_center=c)
        inner = Arc(radius=radius - wall_w / 2, start_angle=start, angle=span,
                    color=SLATE, stroke_width=4.2, arc_center=c)
        ring = AnnularSector(inner_radius=radius - wall_w / 2, outer_radius=radius + wall_w / 2,
                             start_angle=start, angle=span, fill_color=SLATE, fill_opacity=0.28,
                             stroke_width=0, arc_center=c)
        wall = VGroup(ring, outer, inner)
    g = VGroup(lumen, wall)
    g.lumen = lumen
    g.wall = wall
    g.sac_center = c
    g.sac_radius = radius
    if with_protein:
        ang = np.pi / 2 + protein_angle
        p_pos = c + np.array([np.cos(ang), np.sin(ang), 0.0]) * radius
        prot = make_spanning_protein(x=0, y_center=0, body_h=wall_w + 0.50, body_w=0.40,
                                     body_color=body_color, top_color=top_color, bot_color=bot_color)
        prot.rotate(ang - np.pi / 2)
        prot.move_to(p_pos)
        g.add(prot)
        g.protein = prot
    else:
        g.protein = None
    return g


def make_pale_strip(center, title, border_color, lane_names=("- prot", "+ prot"),
                    strip_w=2.65, strip_h=2.75, header_size=26, lane_size=28,
                    with_ticks=True, show_divider=True):
    """High-contrast pale gel detection strip with tick marks (no kDa numbers) and bold headers."""
    cx, cy, _ = center
    box = RoundedRectangle(
        corner_radius=0.08, width=strip_w, height=strip_h,
        fill_color=GEL_BG, fill_opacity=0.98, stroke_color=border_color, stroke_width=3.6,
    ).move_to([cx, cy, 0])
    g = VGroup(box)

    if title:
        head = T(title, size=header_size, color=border_color, weight=BOLD)
        if lane_names:
            head.move_to([cx, cy + strip_h / 2 + 0.80, 0])
        else:
            head.move_to([cx, cy + strip_h / 2 + 0.34, 0])
        g.add(head)

    if with_ticks:
        for yf in (0.18, 0.36, 0.54, 0.72, 0.88):
            ty = cy + strip_h / 2 - yf * strip_h
            tick = Line([cx - strip_w / 2, ty, 0], [cx - strip_w / 2 + 0.14, ty, 0],
                        color="#4A5568", stroke_width=2.2)
            tick.layout_ok = True
            g.add(tick)

    n = len(lane_names) if lane_names else 1
    if n == 1:
        xs = [cx]
    else:
        xs = list(np.linspace(cx - strip_w / 2 + strip_w / (2 * n),
                              cx + strip_w / 2 - strip_w / (2 * n), n))

    if lane_names:
        for li, (lx, lname) in enumerate(zip(xs, lane_names)):
            if show_divider and li > 0:
                dx = (xs[li - 1] + lx) / 2
                div = Line([dx, cy + strip_h / 2 - 0.08, 0], [dx, cy - strip_h / 2 + 0.08, 0],
                           color="#8A96A8", stroke_width=1.4)
                div.layout_ok = True
                g.add(div)
            if lname:
                lb = T(lname, size=lane_size, color=TEXT, weight=BOLD)
                lb.move_to([lx, cy + strip_h / 2 + 0.30, 0])
                g.add(lb)

    lane_w = min(0.92, (strip_w / n) * 0.68)

    def make_band(l_idx, y_frac=0.36, height=0.18, width_scale=1.0, opacity=1.0, color=BAND_DARK):
        y = cy + strip_h / 2 - y_frac * strip_h
        b = RoundedRectangle(
            corner_radius=0.04, width=lane_w * width_scale, height=height,
            fill_color=color, fill_opacity=opacity, stroke_width=0,
        ).move_to([xs[l_idx], y, 0])
        b.layout_ok = True
        return b

    def make_margin_tick(l_idx, y_frac=0.36, color="#7A8699"):
        y = cy + strip_h / 2 - y_frac * strip_h
        t = Line([xs[l_idx] - lane_w / 2, y, 0], [xs[l_idx] - lane_w / 2 + 0.16, y, 0],
                 color=color, stroke_width=2.0)
        t.layout_ok = True
        return t

    def make_dashed_ref(l_idx, y_frac=0.36, color="#6B778C"):
        y = cy + strip_h / 2 - y_frac * strip_h
        d = DashedLine([xs[l_idx] - lane_w / 2, y, 0], [xs[l_idx] + lane_w / 2, y, 0],
                       color=color, stroke_width=2.0, dash_length=0.08)
        d.layout_ok = True
        return d

    def lane_col(l_idx, color=GOLD_TAG):
        r = Rectangle(width=strip_w / n - 0.10, height=strip_h - 0.10,
                      stroke_color=color, stroke_width=3.5,
                      fill_color=color, fill_opacity=0.14).move_to([xs[l_idx], cy, 0])
        r.layout_ok = True
        return r

    g.box = box
    g.lane_xs = xs
    g.lane_w = lane_w
    g.cy = cy
    g.strip_h = strip_h
    g.strip_w = strip_w
    g.make_band = make_band
    g.make_margin_tick = make_margin_tick
    g.make_dashed_ref = make_dashed_ref
    g.lane_col = lane_col
    return g


def make_size_arrow(x, cy, height=2.55):
    """Shared vertical size ladder arrow labeled 'large' at top and 'small' at bottom."""
    top = [x, cy + height / 2, 0]
    bot = [x, cy - height / 2, 0]
    arr = Arrow(top, bot, color=TEXT, stroke_width=3.2, buff=0.0,
                max_tip_length_to_length_ratio=0.14)
    lg = T("large", size=22, color=TEXT, weight=BOLD).next_to(arr, UP, buff=0.12)
    sm = T("small", size=22, color=TEXT, weight=BOLD).next_to(arr, DOWN, buff=0.12)
    return VGroup(arr, lg, sm)


def make_assay_gels(origin=(2.45, -0.45, 0), lane_names=("- prot", "+ prot"),
                    strip_w=2.65, strip_h=2.75, gap=0.72, header_size=26, lane_size=28):
    """Side-by-side pale 'GOLD TAG' and 'CYAN TAG' detection strips with shared size arrow."""
    ox, oy, _ = origin
    total_w = 2 * strip_w + gap
    x_gold = ox - total_w / 2 + strip_w / 2
    x_cyan = ox + total_w / 2 - strip_w / 2
    gold_strip = make_pale_strip((x_gold, oy, 0), "GOLD TAG", GOLD_TAG,
                                 lane_names=lane_names, strip_w=strip_w, strip_h=strip_h,
                                 header_size=header_size, lane_size=lane_size)
    cyan_strip = make_pale_strip((x_cyan, oy, 0), "CYAN TAG", CYAN,
                                 lane_names=lane_names, strip_w=strip_w, strip_h=strip_h,
                                 header_size=header_size, lane_size=lane_size)
    arrow_x = x_gold - strip_w / 2 - 0.56
    size_arrow = make_size_arrow(arrow_x, oy, height=strip_h - 0.25)
    g = VGroup(gold_strip, cyan_strip, size_arrow)
    g.gold = gold_strip
    g.cyan = cyan_strip
    g.size_arrow = size_arrow
    return g


# ------------------------------------------------------------------ s00_hook
class S00Hook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")

        # Left third: small culture dish
        dish_c = np.array([-4.45, -0.45, 0.0])
        dish_outer = Ellipse(width=2.1, height=0.95, stroke_color=TEXT, stroke_width=3.2,
                             fill_color=LUMEN_TEAL, fill_opacity=0.22).move_to(dish_c)
        dish_rim = Ellipse(width=2.1, height=0.95, stroke_color=TEXT, stroke_width=2.0,
                           fill_opacity=0).move_to(dish_c + UP * 0.24)
        rng = np.random.default_rng(7)
        cells = VGroup(*[
            Ellipse(width=rng.uniform(0.20, 0.30), height=rng.uniform(0.11, 0.16),
                    fill_color=SLATE, fill_opacity=0.88, stroke_color=TEXT, stroke_width=0.9)
            .move_to(dish_c + np.array([rng.uniform(-0.70, 0.70), rng.uniform(-0.20, 0.20), 0]))
            for _ in range(11)
        ])
        dish_lbl = T("culture dish", size=24, color=TEXT).next_to(dish_outer, DOWN, buff=0.22)
        dish = VGroup(dish_outer, cells, dish_rim, dish_lbl)

        # Centre and right thirds: flat SLATE-BLUE bilayer patch with TEAL lower fluid
        patch = make_bilayer_patch(width=7.2, x_center=2.2, y_center=-0.25,
                                   thickness=0.92, n_lipids=17, with_fluid=True, fluid_h=2.0)
        surf_prot = make_surface_protein(x=0.35, y_top=0.21, color=PALE)
        emb_prot = make_spanning_protein(x=3.55, y_center=-0.25, body_h=1.52, body_w=0.68,
                                         body_color=PALE, top_color=PALE, bot_color=PALE)
        fluid_top_lbl = T("outer fluid", size=24, color=TEXT).move_to([2.2, 1.35, 0])
        fluid_bot_lbl = T("inner fluid", size=24, color=LUMEN_TEAL, weight=BOLD).move_to([2.2, -2.15, 0])
        mem_lbl = T("lipid bilayer", size=24, color=SLATE, weight=BOLD).move_to([0.35, -1.15, 0])

        # Zoom connectors from culture dish to flat patch
        zoom_ring = Circle(radius=0.36, stroke_color=GOLD, stroke_width=3.2).move_to(dish_c)
        z_top = DashedLine(zoom_ring.get_top() + RIGHT * 0.22,
                           patch.core.get_corner(UL), color=GOLD, stroke_width=2.0, dash_length=0.10)
        z_bot = DashedLine(zoom_ring.get_bottom() + RIGHT * 0.22,
                           patch.core.get_corner(DL), color=GOLD, stroke_width=2.0, dash_length=0.10)
        z_top.layout_ok = True
        z_bot.layout_ok = True

        # High-contrast '?' chips on both ends of the embedded protein
        q_top = boxed_label("?", GOLD, size=38, box=(0.68, 0.68), fill_opacity=0.25).move_to(
            emb_prot.top_end.get_right() + RIGHT * 0.60
        )
        q_bot = boxed_label("?", GOLD, size=38, box=(0.68, 0.68), fill_opacity=0.25).move_to(
            emb_prot.bot_end.get_right() + RIGHT * 0.60
        )

        # Method label chip in upper centre-right third
        pp_chip = boxed_label("protease protection", CYAN, size=30, pad=0.24,
                              fill_opacity=0.18, stroke=3.0).move_to([1.6, 2.38, 0])

        self.add(tag)
        self.play(FadeIn(badge), FadeIn(dish, shift=RIGHT * 0.15), run_time=0.65)
        self.play(Create(zoom_ring), Create(z_top), Create(z_bot), run_time=0.55)
        self.play(
            FadeIn(patch, scale=0.65),
            FadeIn(surf_prot, scale=0.7),
            FadeIn(emb_prot, scale=0.7),
            run_time=1.05,
        )
        self.play(FadeIn(fluid_top_lbl), FadeIn(fluid_bot_lbl), FadeIn(mem_lbl), run_time=0.45)

        self.at("which way does one face")
        self.play(FadeIn(q_top, scale=0.65), FadeIn(q_bot, scale=0.65), run_time=0.45)
        self.play(
            q_top.animate.scale(1.20), q_bot.animate.scale(1.20),
            rate_func=there_and_back, run_time=0.75,
        )
        self.play(
            q_top.animate.scale(1.16), q_bot.animate.scale(1.16),
            rate_func=there_and_back, run_time=0.75,
        )

        self.at("protease protection")
        self.play(FadeIn(pp_chip, shift=DOWN * 0.12), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ s01_title
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Protease Protection: Mapping Membrane Topology"


# ------------------------------------------------------------------ s02_g7_analogy
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Start from carried flat SLATE-BLUE patch, morph smoothly into closed box
        patch = make_bilayer_patch(width=7.4, x_center=0.0, y_center=-0.35,
                                   thickness=0.72, n_lipids=16, with_fluid=True, fluid_h=1.5)
        self.play(FadeIn(patch), run_time=0.45)

        box_w, box_h = 5.4, 3.2
        box_c = np.array([0.0, -0.45, 0.0])
        box_outer = RoundedRectangle(corner_radius=0.22, width=box_w, height=box_h,
                                     stroke_color=SLATE, stroke_width=14,
                                     fill_color=LUMEN_TEAL, fill_opacity=0.26).move_to(box_c)
        box_inner = RoundedRectangle(corner_radius=0.14, width=box_w - 0.28, height=box_h - 0.28,
                                     stroke_color=SLATE, stroke_width=2.5, fill_opacity=0).move_to(box_c)
        sealed_box = VGroup(box_outer, box_inner)
        wall_lbl = T("sealed box", size=28, color=SLATE, weight=BOLD).next_to(box_outer, DOWN, buff=0.22)

        # VIOLET cord threaded snugly through the sealed top-right wall
        cord_x = box_c[0] + 1.25
        wall_top_y = box_c[1] + box_h / 2
        cord_body = RoundedRectangle(corner_radius=0.16, width=0.42, height=1.24,
                                     fill_color=VIOLET, fill_opacity=0.92,
                                     stroke_color=TEXT, stroke_width=2.0).move_to([cord_x, wall_top_y - 0.04, 0])
        end_gold = Circle(radius=0.25, fill_color=GOLD_TAG, fill_opacity=0.98,
                          stroke_color=TEXT, stroke_width=2.0).move_to([cord_x, wall_top_y + 0.80, 0])
        end_cyan = Circle(radius=0.25, fill_color=CYAN, fill_opacity=0.98,
                          stroke_color=TEXT, stroke_width=2.0).move_to([cord_x, wall_top_y - 0.88, 0])
        cord = VGroup(cord_body, end_gold, end_cyan)

        cord_lbl = T("cord", size=26, color=VIOLET, weight=BOLD).move_to(
            [cord_x + 0.78, wall_top_y - 0.52, 0]
        )
        out_lbl = T("outer end", size=26, color=GOLD_TAG, weight=BOLD).next_to(end_gold, LEFT, buff=0.28)
        in_lbl = T("inner end", size=26, color=CYAN, weight=BOLD).next_to(end_cyan, LEFT, buff=0.28)

        self.at("picture a sealed box")
        self.play(
            ReplacementTransform(patch.core, box_outer),
            FadeOut(patch[0]),
            FadeOut(patch[2]),
            FadeOut(patch[3]),
            FadeIn(box_inner),
            FadeIn(wall_lbl),
            run_time=1.05,
        )

        self.at("cord threaded")
        self.play(FadeIn(cord), FadeIn(cord_lbl), FadeIn(out_lbl), FadeIn(in_lbl), run_time=0.75)

        # Outside scissors drift in from outer right third, bounce off wall, snip GOLD outer end
        self.at("outside scissors")
        sc = make_scissors(scale=0.68, color=CORAL).move_to([5.15, wall_top_y + 0.85, 0])
        sc_lbl = T("scissors", size=26, color=CORAL, weight=BOLD).next_to(sc, UP, buff=0.22)
        self.play(FadeIn(sc), FadeIn(sc_lbl), run_time=0.35)

        # Bounce lightly off the intact SLATE-BLUE right wall
        hit_pt = np.array([box_c[0] + box_w / 2 + 0.50, wall_top_y - 0.45, 0])
        rebound_pt = np.array([box_c[0] + box_w / 2 + 1.25, wall_top_y + 0.15, 0])
        bump_line = Line([box_c[0] + box_w / 2 + 0.08, wall_top_y - 0.90, 0],
                         [box_c[0] + box_w / 2 + 0.08, wall_top_y - 0.20, 0],
                         color=CORAL, stroke_width=5.0)
        self.play(
            sc.animate.move_to(hit_pt),
            sc_lbl.animate.next_to(sc.copy().move_to(hit_pt), RIGHT, buff=0.20),
            run_time=0.55,
        )
        self.play(
            Create(bump_line, run_time=0.14),
            sc.animate.move_to(rebound_pt),
            sc_lbl.animate.next_to(sc.copy().move_to(rebound_pt), UP, buff=0.22),
            run_time=0.38,
        )
        self.play(FadeOut(bump_line), run_time=0.14)

        # Move to exposed GOLD outer end and snip it off
        cut_pt = np.array([cord_x + 0.58, wall_top_y + 0.80, 0])
        self.play(
            sc.animate.move_to(cut_pt),
            FadeOut(sc_lbl),
            run_time=0.45,
        )
        self.play(make_snip_anim(sc, times=2))
        self.play(
            end_gold.animate.shift(RIGHT * 1.3 + UP * 0.55).set_opacity(0.0),
            FadeOut(out_lbl),
            FadeOut(cord_lbl),
            run_time=0.70,
        )

        # Soft TEAL glow traces the inside wall around the untouched CYAN end
        self.at("shields the inside")
        inner_glow = RoundedRectangle(corner_radius=0.14, width=box_w - 0.34, height=box_h - 0.34,
                                      stroke_color=CYAN, stroke_width=6.0, fill_opacity=0).move_to(box_c)
        inner_glow.set_stroke(opacity=0.80)
        shield_ring = Circle(radius=0.40, stroke_color=LUMEN_TEAL, stroke_width=4.5).move_to(end_cyan.get_center())
        self.play(Create(inner_glow), Create(shield_ring), run_time=0.85)
        self.play(shield_ring.animate.scale(1.12), rate_func=there_and_back, run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ s04_hs_topology
class S04HsTopology(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        arc_c = np.array([0.15, -0.55, 0.0])
        r = 1.62
        # Broken arcs of SLATE-BLUE membrane with visible gap at bottom
        start_span = 1.42 * np.pi
        span_t = ValueTracker(start_span)

        def _make_wall():
            ang = float(span_t.get_value())
            start = -np.pi / 2 + (2 * np.pi - ang) / 2
            wall_r = AnnularSector(
                inner_radius=r - 0.15, outer_radius=r + 0.15,
                start_angle=start, angle=ang,
                fill_color=SLATE, fill_opacity=0.28, stroke_width=0, arc_center=arc_c,
            )
            o_arc = Arc(radius=r + 0.15, start_angle=start, angle=ang,
                        color=SLATE, stroke_width=4.2, arc_center=arc_c)
            i_arc = Arc(radius=r - 0.15, start_angle=start, angle=ang,
                        color=SLATE, stroke_width=4.2, arc_center=arc_c)
            return VGroup(wall_r, o_arc, i_arc)

        closing_wall = always_redraw(_make_wall)
        prot_fixed = make_spanning_protein(x=arc_c[0], y_center=arc_c[1] + r,
                                           body_h=0.86, body_w=0.44,
                                           body_color=VIOLET, top_color=PALE, bot_color=PALE)
        self.add(closing_wall, prot_fixed)

        # Hex hops Grade 7 -> High school on "protease protection"
        self.at("protease protection")
        hop_badge(self, badge, 1)

        # Show which side each end faces directly on the embedded protein (no freeze)
        self.at("which side")
        outer_ring = Circle(radius=0.34, stroke_color=GOLD_TAG, stroke_width=4.0).move_to(
            prot_fixed.top_end.get_center()
        )
        outer_arr = Arrow(prot_fixed.top_end.get_top() + UP * 0.06,
                          prot_fixed.top_end.get_top() + UP * 0.62,
                          color=GOLD_TAG, stroke_width=3.6, buff=0.05)
        inner_ring = Circle(radius=0.34, stroke_color=CYAN, stroke_width=4.0).move_to(
            prot_fixed.bot_end.get_center()
        )
        inner_arr = Arrow(prot_fixed.bot_end.get_bottom() + DOWN * 0.06,
                          prot_fixed.bot_end.get_bottom() + DOWN * 0.62,
                          color=CYAN, stroke_width=3.6, buff=0.05)
        self.play(Create(outer_ring), Create(outer_arr), run_time=0.55)
        self.play(Create(inner_ring), Create(inner_arr), run_time=0.55)
        self.play(
            outer_ring.animate.scale(1.14),
            inner_ring.animate.scale(1.14),
            rate_func=there_and_back,
            run_time=0.55,
        )

        # Broken arcs reseal smoothly into closed sac around TEAL lumen
        lumen_fill = Circle(radius=r - 0.15, fill_color=LUMEN_TEAL,
                            fill_opacity=0.30, stroke_width=0).move_to(arc_c)
        self.at("reseal into sacs")
        self.play(
            FadeOut(outer_ring), FadeOut(outer_arr),
            FadeOut(inner_ring), FadeOut(inner_arr),
            span_t.animate.set_value(2.0 * np.pi),
            FadeIn(lumen_fill, scale=0.75),
            run_time=1.85,
            rate_func=smooth,
        )
        # Swap to static closed wall so arrows/labels remain crisp
        sac = make_sac(center=arc_c, radius=r, wall_w=0.30,
                       body_color=VIOLET, top_color=PALE, bot_color=PALE)
        self.remove(closing_wall, lumen_fill, prot_fixed)
        self.add(sac)

        # Only after the sac seals: 'lumen', then 'topology' with clear non-colliding pointers
        self.at("the lumen")
        lumen_lbl = T("lumen", size=30, color=LUMEN_TEAL, weight=BOLD).move_to(arc_c + DOWN * 0.36)
        topo_lbl = T("topology", size=36, color=GOLD, weight=BOLD).move_to([arc_c[0], 2.80, 0])
        out_lbl = T("outside", size=28, color=TEXT, weight=BOLD).move_to([-2.15, 1.72, 0])
        ptr_out = Arrow(out_lbl.get_right(),
                        sac.protein.top_end.get_left(),
                        color=TEXT, stroke_width=3.2, buff=0.14)
        ptr_lum = Arrow(lumen_lbl.get_top(),
                        sac.protein.bot_end.get_bottom(),
                        color=LUMEN_TEAL, stroke_width=3.2, buff=0.14)
        self.play(FadeIn(lumen_lbl), run_time=0.45)
        self.play(FadeIn(topo_lbl, shift=DOWN * 0.12), FadeIn(out_lbl),
                  Create(ptr_out), Create(ptr_lum), run_time=0.80)

        # CORAL scissors labeled 'protease' drift in from right, bounce off wall
        self.at("cannot cross")
        sc = make_scissors(scale=0.66, color=CORAL).move_to([4.75, 0.35, 0])
        p_lbl = T("protease", size=28, color=CORAL, weight=BOLD).next_to(sc, UP, buff=0.22)
        self.play(FadeIn(sc), FadeIn(p_lbl), run_time=0.45)

        hit1 = arc_c + np.array([r + 0.62, 0.55, 0])
        rebound1 = arc_c + np.array([r + 1.25, 0.85, 0])
        bump_arc = Arc(radius=r + 0.20, start_angle=0.05 * np.pi, angle=0.22 * np.pi,
                       arc_center=arc_c, color=CORAL, stroke_width=5.0)
        self.play(
            sc.animate.move_to(hit1),
            p_lbl.animate.next_to(sc.copy().move_to(hit1), RIGHT, buff=0.22),
            run_time=0.60,
        )
        self.play(
            Create(bump_arc, run_time=0.16),
            sc.animate.move_to(rebound1),
            p_lbl.animate.next_to(sc.copy().move_to(rebound1), UP, buff=0.24),
            run_time=0.42,
        )
        self.play(FadeOut(bump_arc), run_time=0.15)

        # Move to exposed outer pale end and clip only the outer end
        self.at("exposed ends")
        cut_pos = sac.protein.top_end.get_right() + RIGHT * 0.55
        self.play(
            sc.animate.move_to(cut_pos),
            p_lbl.animate.next_to(sc.copy().move_to(cut_pos), RIGHT, buff=0.20),
            run_time=0.70,
        )
        self.play(make_snip_anim(sc, times=2))
        self.play(
            sac.protein.top_end.animate.shift(UP * 0.7 + RIGHT * 0.8).set_opacity(0.0),
            run_time=0.75,
        )
        surv_ring = Circle(radius=0.38, stroke_color=LUMEN_TEAL, stroke_width=4.0).move_to(
            sac.protein.bot_end.get_center()
        )
        self.play(Create(surv_ring), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ s05_hs_uses
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Carried sac shifts into left-centre third with an exposed receptor silhouette
        sac = make_sac(center=(-2.15, -0.45, 0), radius=1.42, wall_w=0.28,
                       body_color=VIOLET, top_color=PALE, bot_color=PALE,
                       protein_angle=-np.pi / 2)
        # Receptor cup extending from outer right wall
        rec_cup = Arc(radius=0.30, start_angle=-np.pi / 2, angle=np.pi,
                      color=VIOLET, stroke_width=6.0).move_to(
            sac.protein.top_end.get_right() + RIGHT * 0.16
        )
        sac.add(rec_cup)
        self.add(sac)

        # Single clean vial icon on right third beside exposed receptor, labeled 'drug developer'
        vial_body = RoundedRectangle(corner_radius=0.08, width=0.86, height=1.35,
                                     fill_color=ICE, fill_opacity=0.26,
                                     stroke_color=TEXT, stroke_width=3.2)
        vial_cap = RoundedRectangle(corner_radius=0.05, width=0.62, height=0.26,
                                    fill_color=GOLD_TAG, fill_opacity=0.95,
                                    stroke_color=TEXT, stroke_width=2.0).next_to(vial_body, UP, buff=0.0)
        vial_liquid = Rectangle(width=0.72, height=0.62, fill_color=CYAN, fill_opacity=0.45,
                                stroke_width=0).move_to(vial_body.get_bottom() + UP * 0.36)
        vial_icon = VGroup(vial_liquid, vial_body, vial_cap).move_to([2.95, 0.05, 0])
        drug_lbl = T("drug developer", size=30, color=TEXT, weight=BOLD).next_to(vial_icon, DOWN, buff=0.30)
        drug_group = VGroup(vial_icon, drug_lbl)

        self.at("drug developers")
        self.play(FadeIn(drug_group, shift=LEFT * 0.25), run_time=0.65)
        self.wait(2.8)
        # Clean out smoothly before College
        self.play(FadeOut(drug_group), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ s06_col_readout
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # Left third: lone horizontal VIOLET protein (no membrane or sac)
        prot_c = np.array([-4.05, -0.35, 0.0])
        prot_body = RoundedRectangle(corner_radius=0.24, width=2.35, height=0.56,
                                     fill_color=VIOLET, fill_opacity=0.92,
                                     stroke_color=TEXT, stroke_width=2.2).move_to(prot_c)
        end_l = Circle(radius=0.24, fill_color=PALE, fill_opacity=0.96,
                       stroke_color=TEXT, stroke_width=2.0).move_to(prot_c + LEFT * 1.38)
        end_r = Circle(radius=0.24, fill_color=PALE, fill_opacity=0.96,
                       stroke_color=TEXT, stroke_width=2.0).move_to(prot_c + RIGHT * 1.38)
        lone_prot = VGroup(prot_body, end_l, end_r)
        prot_lbl = T("protein", size=26, color=VIOLET, weight=BOLD).next_to(prot_body, UP, buff=0.35)
        self.add(lone_prot, prot_lbl)

        # Hex hops High school -> College on "to read a test"
        self.at("to read a test")
        hop_badge(self, badge, 2)

        # Lock GOLD tag dot onto left end, CYAN tag dot onto right end
        gold_lbl = T("gold tag", size=26, color=GOLD_TAG, weight=BOLD).next_to(end_l, DOWN, buff=0.28)
        cyan_lbl = T("cyan tag", size=26, color=CYAN, weight=BOLD).next_to(end_r, DOWN, buff=0.28)

        self.at("gold tag")
        self.play(
            end_l.animate.set_fill(GOLD_TAG, opacity=1.0).set_stroke(GOLD_TAG).scale(1.18),
            FadeIn(gold_lbl),
            run_time=0.55,
        )
        self.at("cyan tag")
        self.play(
            end_r.animate.set_fill(CYAN, opacity=1.0).set_stroke(CYAN).scale(1.18),
            FadeIn(cyan_lbl),
            run_time=0.55,
        )

        # Right two-thirds: temporary size-sorting demo lane first (separate from tag strips)
        schem_top = T("schematic", size=22, color=TEXT).move_to([2.45, 2.38, 0])
        schem_top.set_opacity(0.75)
        demo_strip = make_pale_strip((2.45, -0.55, 0), "SIZE DEMO", TEXT,
                                     lane_names=("",), strip_w=2.40, strip_h=2.85, header_size=26)
        demo_arrow = make_size_arrow(2.45 - 1.20 - 0.56, -0.55, height=2.60)
        demo_large = demo_strip.make_band(0, y_frac=0.14, height=0.24, width_scale=1.15)
        demo_small = demo_strip.make_band(0, y_frac=0.14, height=0.14, width_scale=0.68)

        self.at("sorts pieces by size")
        self.play(FadeIn(demo_strip), FadeIn(demo_arrow), FadeIn(schem_top), run_time=0.45)
        self.play(FadeIn(demo_large), FadeIn(demo_small), run_time=0.22)
        self.play(
            demo_large.animate.move_to([demo_strip.lane_xs[0], demo_strip.cy + 0.72, 0]),
            demo_small.animate.move_to([demo_strip.lane_xs[0], demo_strip.cy - 0.85, 0]),
            run_time=1.85,
            rate_func=smooth,
        )
        # Clear the temporary demo lane before showing the two antibody tag strips
        self.wait(0.85)
        self.play(FadeOut(demo_strip), FadeOut(demo_arrow),
                  FadeOut(demo_large), FadeOut(demo_small), run_time=0.40)

        # Side-by-side pale detection strips and Y-shaped antibodies touching each header
        gels = make_assay_gels(origin=(2.45, -0.55, 0), lane_names=("",),
                               strip_w=2.40, strip_h=2.85, gap=0.72, header_size=26)
        ab_gold = make_antibody_y(GOLD_TAG, scale=0.62).next_to(gels.gold[1], UP, buff=0.06)
        ab_cyan = make_antibody_y(CYAN, scale=0.62).next_to(gels.cyan[1], UP, buff=0.06)

        self.at("separate antibodies")
        self.play(FadeIn(gels), FadeIn(ab_gold, shift=DOWN * 0.2),
                  FadeIn(ab_cyan, shift=DOWN * 0.2), run_time=0.65)

        # Show one crisp solid dark untouched band per strip
        self.at("dark band")
        band_g = gels.gold.make_band(0, y_frac=0.38, height=0.20, width_scale=0.95)
        band_c = gels.cyan.make_band(0, y_frac=0.38, height=0.20, width_scale=0.95)
        self.play(FadeIn(band_g), FadeIn(band_c), run_time=0.60)
        self.finish()


# ------------------------------------------------------------------ s07_col_predict & s08_pause
def _build_predict_world():
    """Shared layout for s07_col_predict, s08_pause, and s09_col_answer."""
    sac_c = np.array([-4.05, -0.55, 0.0])
    sac = make_sac(center=sac_c, radius=1.28, wall_w=0.26,
                   body_color=VIOLET, top_color=GOLD_TAG, bot_color=CYAN)
    cover = RoundedRectangle(corner_radius=0.22, width=3.35, height=4.15,
                             fill_color="#1A202E", fill_opacity=0.99,
                             stroke_color=GOLD, stroke_width=3.6).move_to(sac_c + UP * 0.16)
    qmark = T("?", size=78, color=GOLD, weight=BOLD).move_to(cover.get_center())
    gels = make_assay_gels(origin=(2.45, -0.60, 0), lane_names=("- prot", "+ prot"),
                           strip_w=2.75, strip_h=2.75, gap=0.68,
                           header_size=26, lane_size=28)
    schem_top = T("schematic", size=22, color=TEXT).move_to([2.45, 1.98, 0])
    schem_top.set_opacity(0.75)
    return sac, cover, qmark, gels, schem_top


def _build_predict_backdrop():
    """Exact end state of s07_col_predict held during s08_pause."""
    sac, cover, qmark, gels, schem_top = _build_predict_world()
    b_g_minus = gels.gold.make_band(0, y_frac=0.36, height=0.20)
    b_c_minus = gels.cyan.make_band(0, y_frac=0.36, height=0.20)
    gold_tick = gels.gold.make_margin_tick(1, y_frac=0.36)
    cyan_dash = gels.cyan.make_dashed_ref(1, y_frac=0.36)
    b_c_plus = gels.cyan.make_band(1, y_frac=0.56, height=0.20)
    return VGroup(sac, cover, qmark, gels, schem_top,
                  b_g_minus, b_c_minus, gold_tick, cyan_dash, b_c_plus)


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        sac, cover, qmark, gels, schem_top = _build_predict_world()
        self.play(FadeIn(sac), FadeIn(cover), FadeIn(qmark),
                  FadeIn(gels), FadeIn(schem_top), run_time=0.65)

        # On 'no protease': both '- prot' columns pulse and solid dark bands appear
        self.at("no protease")
        hl_g0 = gels.gold.lane_col(0, GOLD_TAG)
        hl_c0 = gels.cyan.lane_col(0, CYAN)
        b_g_minus = gels.gold.make_band(0, y_frac=0.36, height=0.20)
        b_c_minus = gels.cyan.make_band(0, y_frac=0.36, height=0.20)
        self.play(FadeIn(hl_g0), FadeIn(hl_c0), run_time=0.30)
        self.play(FadeIn(b_g_minus, shift=DOWN * 0.10),
                  FadeIn(b_c_minus, shift=DOWN * 0.10), run_time=0.55)
        self.play(FadeOut(hl_g0), FadeOut(hl_c0), run_time=0.35)

        # On 'With protease': both '+ prot' columns pulse; gold empty (margin tick only),
        # cyan band sits clearly lower (y_frac=0.56) with dashed line at uncut height (y_frac=0.36)
        self.at("with protease")
        hl_g1 = gels.gold.lane_col(1, GOLD_TAG)
        hl_c1 = gels.cyan.lane_col(1, CYAN)
        gold_tick = gels.gold.make_margin_tick(1, y_frac=0.36)
        cyan_dash = gels.cyan.make_dashed_ref(1, y_frac=0.36)
        b_c_plus = gels.cyan.make_band(1, y_frac=0.56, height=0.20)
        self.play(FadeIn(hl_g1), FadeIn(hl_c1), run_time=0.30)
        self.play(FadeIn(gold_tick), FadeIn(cyan_dash),
                  FadeIn(b_c_plus, shift=DOWN * 0.12), run_time=0.60)
        self.play(FadeOut(hl_g1), FadeOut(hl_c1), run_time=0.35)

        # Top centre question banner
        self.at("which side does each tag face")
        q = question_card("Which side does each tag face?",
                          y=2.92, size=32, left=-2.45, color=GOLD)
        self.play(FadeIn(q, shift=DOWN * 0.12), run_time=0.55)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Which side does each tag face?"
    CARD = {"y": 2.92, "size": 32, "left": -2.45}
    SECONDS = 4.5

    def backdrop(self):
        return _build_predict_backdrop()


# ------------------------------------------------------------------ s09_col_answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        sac, cover, qmark, gels, schem_top = _build_predict_world()
        b_g_minus = gels.gold.make_band(0, y_frac=0.36, height=0.20)
        b_c_minus = gels.cyan.make_band(0, y_frac=0.36, height=0.20)
        gold_tick = gels.gold.make_margin_tick(1, y_frac=0.36)
        cyan_dash = gels.cyan.make_dashed_ref(1, y_frac=0.36)
        b_c_plus = gels.cyan.make_band(1, y_frac=0.56, height=0.20)
        self.add(sac, cover, qmark, gels, schem_top,
                 b_g_minus, b_c_minus, gold_tick, cyan_dash, b_c_plus)

        # Lift '?' cover smoothly off carried sac
        fits_lbl = T("fits the results", size=26, color=CTRL_GREEN, weight=BOLD).next_to(sac, DOWN, buff=0.30)
        self.play(
            FadeOut(qmark),
            cover.animate.shift(UP * 1.35).set_opacity(0.0),
            FadeIn(fits_lbl),
            run_time=1.35,
        )

        # On 'reached and clipped gold': scissors snip outer GOLD tag; empty slot pulses in GOLD outline
        self.at("reached and clipped gold")
        sc = make_scissors(scale=0.58, color=CORAL).move_to(sac.protein.top_end.get_right() + RIGHT * 0.48)
        empty_gold_outline = RoundedRectangle(
            corner_radius=0.05, width=gels.gold.lane_w, height=0.24,
            stroke_color=GOLD_TAG, stroke_width=3.5, fill_opacity=0,
        ).move_to([gels.gold.lane_xs[1], gels.gold.cy + gels.gold.strip_h / 2 - 0.36 * gels.gold.strip_h, 0])
        self.play(FadeIn(sc), run_time=0.32)
        self.play(make_snip_anim(sc, times=2))
        self.play(
            sac.protein.top_end.animate.shift(UP * 0.55 + RIGHT * 0.7).set_opacity(0.0),
            Create(empty_gold_outline),
            run_time=0.70,
        )
        self.play(empty_gold_outline.animate.scale(1.14), rate_func=there_and_back, run_time=0.45)

        # On 'may have shielded cyan': TEAL glow traces wall around CYAN; surviving cyan band pulses once
        self.at("may have shielded cyan")
        shield_arc = Arc(radius=1.28, start_angle=0.15 * np.pi, angle=0.70 * np.pi,
                         arc_center=sac.sac_center, color=LUMEN_TEAL, stroke_width=6.0)
        surv_box = SurroundingRectangle(b_c_plus, color=CYAN, stroke_width=3.8, buff=0.08)
        self.play(Create(shield_arc), Create(surv_box), FadeOut(sc), run_time=0.60)
        self.play(b_c_plus.animate.scale(1.16), rate_func=there_and_back, run_time=0.50)
        self.finish()


# ------------------------------------------------------------------ s10_grad_controls
def _make_ctrl_particles(center, radius=0.92, seed=23):
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    particles = VGroup()
    for ang in np.linspace(0, 2 * np.pi, 12, endpoint=False):
        rr = radius * rng.uniform(0.95, 1.18)
        p = c + np.array([np.cos(ang), np.sin(ang), 0]) * rr
        d1 = Dot(p, radius=0.11, color=SLATE)
        d2 = Dot(p + np.array([rng.uniform(-0.10, 0.10), rng.uniform(-0.10, 0.10), 0]),
                 radius=0.075, color=MAGENTA)
        particles.add(VGroup(d1, d2))
    return particles


def _make_ctrl1_pair(center, strip_h=1.28, strip_w=1.32, gap=0.48):
    """Side-by-side single-lane pale strips ('GOLD' and 'CYAN') beneath shared '+ det, + prot' header."""
    cx, cy, _ = center
    xg = cx - (strip_w + gap) / 2
    xc = cx + (strip_w + gap) / 2
    gs = make_pale_strip((xg, cy, 0), "GOLD", GOLD_TAG, lane_names=None,
                         strip_w=strip_w, strip_h=strip_h, header_size=22)
    cs = make_pale_strip((xc, cy, 0), "CYAN", CYAN, lane_names=None,
                         strip_w=strip_w, strip_h=strip_h, header_size=22)
    shared = T("+ det, + prot", size=24, color=TEXT, weight=BOLD).move_to(
        [cx, cy + strip_h / 2 + 0.80, 0]
    )
    g = VGroup(gs, cs, shared)
    g.gold = gs
    g.cyan = cs
    return g


class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        # Hex hops College -> Graduate on "what could fool"
        self.at("what could fool")
        hop_badge(self, badge, 3)

        header = T("CONTROL 1: CAN CYAN BE CUT?", size=28, color=TEXT, weight=BOLD).move_to([0.95, 2.75, 0])
        self.play(FadeIn(header, shift=DOWN * 0.12), run_time=0.45)

        # Two generous side-by-side panels clear of top-left badge
        pw, ph, py = 5.45, 4.55, -0.92
        lx, rx = -2.95, 2.95
        l_frame = RoundedRectangle(corner_radius=0.18, width=pw, height=ph,
                                   stroke_color=LUMEN_TEAL, stroke_width=3.2,
                                   fill_color="#111622", fill_opacity=0.65).move_to([lx, py, 0])
        l_lbl = T("EXPECTED", size=26, color=LUMEN_TEAL, weight=BOLD).move_to([lx, py + ph / 2 + 0.30, 0])
        r_frame = RoundedRectangle(corner_radius=0.18, width=pw, height=ph,
                                   stroke_color=WARN_RED, stroke_width=3.2,
                                   fill_color="#111622", fill_opacity=0.65).move_to([rx, py, 0])
        r_lbl = T("CUTTING UNCONFIRMED", size=26, color=WARN_RED, weight=BOLD).move_to([rx, py + ph / 2 + 0.30, 0])

        # Left panel contents
        l_sac_c = np.array([lx, py + 0.86, 0.0])
        l_sac = make_sac(center=l_sac_c, radius=0.62, wall_w=0.14,
                         body_color=VIOLET, top_color=GOLD_TAG, bot_color=CYAN)
        l_gels = _make_ctrl1_pair((lx, py - 1.48, 0), strip_h=1.18)
        l_hdr_det = T("+ det", size=24, color=TEXT, weight=BOLD).move_to(l_gels[2].get_center())
        l_hdr_both = l_gels[2]
        l_bg = l_gels.gold.make_band(0, y_frac=0.42, height=0.15)
        l_bc = l_gels.cyan.make_band(0, y_frac=0.42, height=0.15)
        l_gold_tick = l_gels.gold.make_margin_tick(0, y_frac=0.42)
        l_cyan_tick = l_gels.cyan.make_margin_tick(0, y_frac=0.42)
        l_parts = _make_ctrl_particles(l_sac_c, radius=0.64, seed=23)

        # Show intact sac and panel right away so frame isn't empty before "add soap"
        self.play(FadeIn(l_frame), FadeIn(l_lbl), FadeIn(l_sac), run_time=0.55)

        self.at("add soap")
        self.play(
            FadeIn(l_gels.gold), FadeIn(l_gels.cyan), FadeIn(l_hdr_det),
            FadeIn(l_bg), FadeIn(l_bc),
            run_time=0.55,
        )
        self.play(
            FadeOut(l_sac.lumen), FadeOut(l_sac.wall),
            FadeIn(l_parts, scale=0.95),
            run_time=0.85,
        )
        # Expose protein vertically inside dispersed particles
        self.play(
            *[pt.animate.shift((pt.get_center() - l_sac_c) * 0.16) for pt in l_parts],
            l_sac.protein.animate.move_to(l_sac_c),
            run_time=0.85,
        )

        # On 'protease': swap header to '+ det, + prot' and snip GOLD then CYAN sequentially
        self.at("protease")
        l_sc = make_scissors(scale=0.50, color=CORAL).move_to(
            l_sac.protein.top_end.get_right() + RIGHT * 0.45
        )
        self.play(
            FadeOut(l_hdr_det),
            FadeIn(l_hdr_both),
            FadeIn(l_sc, shift=LEFT * 0.25),
            run_time=0.38,
        )
        # First snip the top GOLD tag and erase the GOLD band
        self.play(make_snip_anim(l_sc, times=1))
        self.play(
            l_sac.protein.top_end.animate.shift(UP * 0.35 + RIGHT * 0.45).set_opacity(0.0),
            FadeOut(l_bg),
            FadeIn(l_gold_tick),
            run_time=0.45,
        )
        # Then move down to the bottom CYAN tag, snip it, and erase the CYAN band
        self.play(
            l_sc.animate.move_to(l_sac.protein.bot_end.get_right() + RIGHT * 0.45),
            run_time=0.38,
        )
        self.play(make_snip_anim(l_sc, times=1))
        self.play(
            l_sac.protein.bot_end.animate.shift(DOWN * 0.35 + RIGHT * 0.45).set_opacity(0.0),
            FadeOut(l_bc),
            FadeIn(l_cyan_tick),
            run_time=0.45,
        )

        # Right panel contents: CUTTING UNCONFIRMED
        r_sac_c = np.array([rx, py + 0.96, 0.0])
        r_parts = _make_ctrl_particles(r_sac_c, radius=0.78, seed=31)
        r_prot = make_spanning_protein(x=r_sac_c[0], y_center=r_sac_c[1],
                                       body_h=0.54, body_w=0.34,
                                       body_color=VIOLET, top_color=GOLD_TAG, bot_color=CYAN)
        r_sc = make_scissors(scale=0.50, color=CORAL).move_to(r_prot.top_end.get_right() + RIGHT * 0.45)
        r_gels = _make_ctrl1_pair((rx, py - 1.48, 0), strip_h=1.18)
        r_bg = r_gels.gold.make_band(0, y_frac=0.42, height=0.15)
        r_bc = r_gels.cyan.make_band(0, y_frac=0.42, height=0.15)
        r_ring = SurroundingRectangle(r_bc, color=CYAN, stroke_width=3.6, buff=0.08)
        r_gold_tick = r_gels.gold.make_margin_tick(0, y_frac=0.42)

        self.at("if cyan survives")
        self.play(
            FadeIn(r_frame), FadeIn(r_lbl),
            FadeIn(r_parts), FadeIn(r_prot), FadeIn(r_sc),
            FadeIn(r_gels), FadeIn(r_bg), FadeIn(r_bc),
            run_time=0.65,
        )
        self.play(
            make_snip_anim(r_sc, times=1),
            r_prot.top_end.animate.shift(UP * 0.35 + RIGHT * 0.45).set_opacity(0.0),
            run_time=0.65,
        )
        self.play(
            FadeOut(r_bg),
            FadeIn(r_gold_tick),
            Create(r_ring),
            run_time=0.45,
        )
        self.play(r_ring.animate.scale(1.12), rate_func=there_and_back, run_time=0.50)
        self.finish()


# ------------------------------------------------------------------ s11_grad_limits
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        header = T("CONTROL 2: WERE THE SACS SEALED?", size=28, color=TEXT, weight=BOLD).move_to([0.95, 2.86, 0])
        sub = T("no detergent", size=22, color=GOLD).next_to(header, DOWN, buff=0.08)
        self.play(FadeIn(header), FadeIn(sub), run_time=0.45)

        # Exact mirror layout of s10_grad_controls
        pw, ph, py = 5.45, 4.55, -0.92
        lx, rx = -2.95, 2.95
        l_frame = RoundedRectangle(corner_radius=0.18, width=pw, height=ph,
                                   stroke_color=LUMEN_TEAL, stroke_width=3.2,
                                   fill_color="#111622", fill_opacity=0.65).move_to([lx, py, 0])
        l_lbl = T("EXPECTED", size=26, color=LUMEN_TEAL, weight=BOLD).move_to([lx, py + ph / 2 + 0.30, 0])
        r_frame = RoundedRectangle(corner_radius=0.18, width=pw, height=ph,
                                   stroke_color=WARN_RED, stroke_width=3.2,
                                   fill_color="#111622", fill_opacity=0.65).move_to([rx, py, 0])
        r_lbl = T("SEAL SUSPECT", size=26, color=WARN_RED, weight=BOLD).move_to([rx, py + ph / 2 + 0.30, 0])

        # Left panel: intact sac holding GREEN known lumen protein
        l_sac_c = np.array([lx, py + 1.24, 0.0])
        l_sac = make_sac(center=l_sac_c, radius=0.76, wall_w=0.17, with_protein=False)
        l_green = RoundedRectangle(corner_radius=0.14, width=0.44, height=0.64,
                                   fill_color=CTRL_GREEN, fill_opacity=0.94,
                                   stroke_color=TEXT, stroke_width=2.0).move_to(l_sac_c)
        l_sc = make_scissors(scale=0.52, color=CORAL).move_to(l_sac_c + RIGHT * 1.85 + UP * 0.40)
        l_strip = make_pale_strip((lx, py - 1.48, 0), "LUMEN PROTEIN", CTRL_GREEN,
                                  lane_names=("+ prot",), strip_w=2.40, strip_h=1.22,
                                  header_size=22, lane_size=24)
        l_band = l_strip.make_band(0, y_frac=0.45, height=0.18)

        # Show panel & intact sac right away so frame isn't empty before "known cuttable"
        self.play(FadeIn(l_frame), FadeIn(l_lbl), FadeIn(l_sac), FadeIn(l_green), run_time=0.60)

        self.at("known cuttable lumen protein")
        self.play(FadeIn(l_sc), FadeIn(l_strip), FadeIn(l_band), run_time=0.65)

        # Protease drifts in outside and bounces off sealed wall (twice during the intact explanation)
        hit_pt = l_sac_c + RIGHT * 1.12 + UP * 0.25
        reb_pt = l_sac_c + RIGHT * 1.68 + UP * 0.45
        self.play(l_sc.animate.move_to(hit_pt), run_time=0.60)
        self.play(l_sc.animate.move_to(reb_pt), run_time=0.45)

        self.wait(1.8)
        self.play(l_sc.animate.move_to(hit_pt + DOWN * 0.35), run_time=0.65)
        self.play(l_sc.animate.move_to(reb_pt + DOWN * 0.20), run_time=0.50)
        self.play(l_band.animate.scale(1.14), rate_func=there_and_back, run_time=0.55)

        # Right panel: gapped sac lets protease stream inside and clip GREEN lumen protein
        r_sac_c = np.array([rx, py + 1.24, 0.0])
        r_sac = make_sac(center=r_sac_c, radius=0.76, wall_w=0.17, with_protein=False,
                         gap_center=np.pi / 4, gap_angle=0.88)
        r_green = RoundedRectangle(corner_radius=0.14, width=0.44, height=0.64,
                                   fill_color=CTRL_GREEN, fill_opacity=0.94,
                                   stroke_color=TEXT, stroke_width=2.0).move_to(r_sac_c)
        r_sc = make_scissors(scale=0.52, color=CORAL).move_to(r_sac_c + np.array([1.22, 0.90, 0]))
        r_strip = make_pale_strip((rx, py - 1.48, 0), "LUMEN PROTEIN", CTRL_GREEN,
                                  lane_names=("+ prot",), strip_w=2.40, strip_h=1.22,
                                  header_size=22, lane_size=24)
        r_tick = r_strip.make_margin_tick(0, y_frac=0.45)
        r_route_lbl = VGroup(
            T("one", size=22, color=TEXT, weight=BOLD),
            T("possible", size=22, color=TEXT, weight=BOLD),
            T("route", size=22, color=TEXT, weight=BOLD),
        ).arrange(DOWN, buff=0.06).move_to([rx - 1.78, py + 1.24, 0])

        self.at("if that band disappears")
        self.play(FadeIn(r_frame), FadeIn(r_lbl), FadeIn(r_sac), FadeIn(r_green),
                  FadeIn(r_sc), FadeIn(r_strip), FadeIn(r_tick), FadeIn(r_route_lbl), run_time=0.70)
        # Protease enters straight through upper-right gap and clips GREEN protein
        self.play(r_sc.animate.move_to(r_sac_c + RIGHT * 0.28 + UP * 0.12), run_time=0.75)
        self.play(make_snip_anim(r_sc, times=2))
        self.play(r_green.animate.scale(0.35).set_opacity(0.0), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ s12_grad_enabled
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Intact carried SLATE-BLUE sac floats calmly in centre
        sac = make_sac(center=(0.0, 0.35, 0), radius=1.50, wall_w=0.28,
                       body_color=VIOLET, top_color=GOLD_TAG, bot_color=CYAN)
        bob(sac, amp=0.06, speed=1.3)
        self.add(sac)

        # Three clean high-contrast check-chips along bottom third
        c1 = boxed_label("sealed sacs", LUMEN_TEAL, size=30, pad=0.24,
                         fill_opacity=0.22, stroke=3.2).move_to([-3.45, -2.35, 0])
        c1.label.set_color(TEXT)
        c2 = boxed_label("two tags", GOLD_TAG, size=30, pad=0.24,
                         fill_opacity=0.20, stroke=3.2).move_to([0.0, -2.35, 0])
        c3 = boxed_label("both controls", CTRL_GREEN, size=30, pad=0.24,
                         fill_opacity=0.20, stroke=3.2).move_to([3.45, -2.35, 0])

        self.at("sealed membrane sacs")
        self.play(FadeIn(c1, shift=UP * 0.18), run_time=0.55)
        self.at("distinct tags")
        self.play(FadeIn(c2, shift=UP * 0.18), run_time=0.55)
        self.at("both controls")
        self.play(FadeIn(c3, shift=UP * 0.18), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ s13_close
class S13Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.6, y_bottom=-2.45, spacing=1.35, text_w=6.8,
                        hex_h=0.72, level_size=22, title_size=23, note_size=22)

        sac = make_sac(center=(3.75, -0.3, 0), radius=1.42, wall_w=0.28,
                       body_color=VIOLET, top_color=GOLD_TAG, bot_color=CYAN)
        bob(sac, amp=0.08, speed=1.4)
        tag = scope_tag("schematic")

        self.play(
            ReplacementTransform(badge, lad),
            FadeIn(sac),
            FadeIn(tag),
            run_time=0.70,
        )

        r0 = lad.fill(0, "Sealed wall shields inner ends")
        r1 = lad.fill(1, "Protease cuts only outside the sac")
        r2 = lad.fill(2, "Gel bands read cut vs intact tags")
        r3 = lad.fill(3, "Controls check cutting and seals")

        self.at("protease protection")
        self.play(FadeIn(r0, shift=RIGHT * 0.15), run_time=0.40)
        self.at("maps which way")
        self.play(FadeIn(r1, shift=RIGHT * 0.15), run_time=0.40)
        self.at("membrane protein")
        self.play(FadeIn(r2, shift=RIGHT * 0.15), run_time=0.40)
        self.at("controls confirm")
        self.play(FadeIn(r3, shift=RIGHT * 0.15), run_time=0.40)
        self.finish()


# ------------------------------------------------------------------ s14_end
class S14End(EndCard):
    LINE = "Protease protection maps which way a membrane protein faces\nwhen controls confirm cutting and sealed sacs."
