"""
Membrane Protein Extraction and Topology Assays (ladder film)
=============================================================

COLOUR MAP (one colour per concept, kept across every scene):
- SLATE       #6D829E   lipid bilayer membrane / box wall / sac wall
- LUMEN_TEAL  #25897E   inner fluid / lumen (lower face of flat patch, interior of box & sac)
- VIOLET      #A87DF5   embedded target protein (cord threaded through the box wall)
- AMBER       #E08E26   surface protein (sticker resting on the outer box wall)
- GOLD_TAG    #F2D150   outer protein end / gold tag
- CYAN        #3CE6FA   inner protein end / cyan tag (distinct from LUMEN_TEAL and SLATE)
- ICE         #BCEBFF   ice-blue wash stream / alkaline extraction wave (high salt or high pH)
- CORAL       #F46B6B   protease / outside scissors
- MAGENTA     #E04DA0   soap-like detergent / detergent-lipid particles
- CTRL_GREEN  #7AD06C   known cuttable lumen protein control
- TAIL_ORANGE #F26F21   greasy lipid tail anchor (alternative tethered protein)
- PALE        #DCE3EC   unmarked proteins / unmarked ends / separate pale SRP factor
- WARN_RED    #FC6255   warning outline on failed control cases
- GOLD        #D4A843   active ladder rung and level name (matches bp_ladder.py)

CARRIED WORLD:
A cross-section SLATE-BLUE lipid bilayer membrane patch with LUMEN_TEAL fluid on its inner
face and dark fluid on its outer face. It starts as a zoomed-in flat patch from a culture
dish (s00), morphs to a sealed box analogy (s02), returns as a flat membrane patch and spins
in a tube (s03), reseals into a closed sac with a LUMEN_TEAL interior (s04), and stays as
that carried sac through the assay readout, predict pause, controls, limits, enabled
discoveries, and close (s05–s13).

SCENE-BY-SCENE MOTION (what changes and what drives it):
- s00_hook:          Culture dish zooms smoothly into the flat SLATE bilayer revealing two
                     unmarked PALE proteins; '?' chips pulse gently on both ends of the
                     embedded protein as the question is asked.
- s01_title:         Standard TitleCard (silent, 2 s).
- s02_g7_analogy:    Flat patch morphs into a closed box with AMBER sticker & VIOLET cord;
                     ICE droplets sweep outside and wash the sticker away; CORAL scissors
                     bounce off the wall and snip the outer GOLD_TAG end.
- s03_hs_extraction: Hex hops to High school; box morphs back to flat patch; ICE wave breaks
                     surface contact ticks; membrane fragments + VIOLET protein spin down to
                     a pellet in a tube while the AMBER protein stays in the liquid; oily core
                     glows once around the VIOLET protein.
- s04_hs_topology:   Fresh-portion tube opens onto broken SLATE arcs that curve and reseal
                     around LUMEN_TEAL lumen with VIOLET protein fixed; CORAL protease bounces
                     off the wall and clips the exposed outer end.
- s05_hs_uses:       Carried sac shifts left while three small labeled schematic objects pop
                     in one per clause (drug developer, virologist, cell biologist) and clear.
- s06_col_readout:   Hex hops to College; GOLD_TAG and CYAN tags appear on the untouched
                     protein ends; two schematic gel strips build; small vs large pieces run
                     by size; one band darkens as more tagged piece is loaded.
- s07_col_predict:   '?' cover hides the sac; wash bands fill pellet (dark) and liquid (empty);
                     protease bands show gold disappearing and cyan remaining; question card
                     appears.
- s08_pause:         PredictPause holds the covered sac, gel lanes, and question card for 4.5 s.
- s09_col_answer:    '?' cover lifts to reveal the spanning VIOLET protein (GOLD_TAG out, CYAN
                     in); pellet bands pulse; CORAL protease clips GOLD_TAG; intact membrane
                     highlights around CYAN and its surviving band.
- s10_grad_controls: Hex hops to Graduate; MAGENTA detergent breaks the bilayer into particles;
                     CORAL protease erases both bands (expected), vs red-framed surviving CYAN
                     (cutting unconfirmed); fresh sac with CTRL_GREEN lumen protein survives
                     protease (expected), vs gapped sac losing CTRL_GREEN (seal suspect).
- s11_grad_limits:   Pale protein with TAIL_ORANGE lipid tail dips into outer leaflet and spins
                     down into the pellet with membranes; clears so original VIOLET target
                     returns with 'supported if controls pass'.
- s12_grad_enabled:  Carried sac shifts left while three small schematic objects pop in per
                     clause (sorting signals, signal recognition particle, protein orientation)
                     and clear before the close.
- s13_close:         Corner badge grows into full HopLadder (here=3); carried sac drifts gently
                     at right; four rung lines fill on the narrated cues.
- s14_end:           Standard EndCard (silent, 3.5 s).
"""
import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ concept colours
SLATE       = "#6D829E"
LUMEN_TEAL  = "#25897E"
VIOLET      = "#A87DF5"
AMBER       = "#E08E26"
GOLD_TAG    = "#F2D150"
CYAN        = "#3CE6FA"
ICE         = "#BCEBFF"
CORAL       = "#F46B6B"
MAGENTA     = "#E04DA0"
CTRL_GREEN  = "#7AD06C"
TAIL_ORANGE = "#F26F21"
PALE        = "#DCE3EC"
WARN_RED    = "#FC6255"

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
        Succession(FadeOut(old_label, run_time=0.20), Wait(0.06), FadeIn(new_label, run_time=0.32)),
        run_time=0.58,
        rate_func=smooth,
    )
    scene.play(badge.animate.scale(1.16), rate_func=there_and_back, run_time=0.22)
    badge.submobjects = [badge.rails, badge.rungs, badge.gold, badge.hex, new_label]


# ------------------------------------------------------------------ shared drawing helpers
def make_scissors(scale=0.55, color=CORAL):
    """Simple schematic protease scissor icon (two blades + two handle rings)."""
    b1 = Line([-0.55, -0.18, 0], [0.55, 0.28, 0], color=color, stroke_width=5)
    b2 = Line([-0.55, 0.18, 0], [0.55, -0.28, 0], color=color, stroke_width=5)
    r1 = Circle(radius=0.14, color=color, stroke_width=3.5).move_to([-0.68, -0.24, 0])
    r2 = Circle(radius=0.14, color=color, stroke_width=3.5).move_to([-0.68, 0.24, 0])
    pivot = Dot([0.02, 0, 0], radius=0.05, color=TEXT)
    g = VGroup(b1, b2, r1, r2, pivot).scale(scale)
    return g


def make_snip_anim(sc, times=2):
    """Quick snip animation rotating scissor handles slightly around pivot."""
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


def make_bilayer_patch(width=9.2, y_center=0.0, thickness=0.68, n_lipids=20, with_fluid=True):
    """Flat SLATE-BLUE lipid bilayer patch with optional LUMEN_TEAL lower fluid."""
    g = VGroup()
    if with_fluid:
        fluid_bot = Rectangle(
            width=width, height=2.2, fill_color=LUMEN_TEAL, fill_opacity=0.22,
            stroke_width=0,
        ).move_to([0, y_center - thickness / 2 - 1.1, 0])
        g.add(fluid_bot)
    core = Rectangle(
        width=width, height=thickness, fill_color=SLATE, fill_opacity=0.28,
        stroke_color=SLATE, stroke_width=2.5,
    ).move_to([0, y_center, 0])
    heads_top = VGroup()
    heads_bot = VGroup()
    xs = np.linspace(-width / 2 + 0.22, width / 2 - 0.22, n_lipids)
    r = min(0.115, (width / n_lipids) * 0.27)
    for x in xs:
        heads_top.add(Circle(radius=r, fill_color=SLATE, fill_opacity=0.95, stroke_color=SLATE, stroke_width=1.2).move_to([x, y_center + thickness / 2, 0]))
        heads_bot.add(Circle(radius=r, fill_color=SLATE, fill_opacity=0.95, stroke_color=SLATE, stroke_width=1.2).move_to([x, y_center - thickness / 2, 0]))
    g.add(core, heads_top, heads_bot)
    g.core = core
    return g


def make_spanning_protein(x=0.0, y_center=0.0, body_h=1.28, body_w=0.58,
                          body_color=VIOLET, top_color=PALE, bot_color=PALE):
    """Schematic embedded protein spanning a bilayer with an end on each face."""
    body = RoundedRectangle(
        corner_radius=0.24, width=body_w, height=body_h,
        fill_color=body_color, fill_opacity=0.88, stroke_color=TEXT, stroke_width=2.0,
    ).move_to([x, y_center, 0])
    top_end = RoundedRectangle(
        corner_radius=0.16, width=body_w * 0.86, height=0.42,
        fill_color=top_color, fill_opacity=0.95, stroke_color=top_color, stroke_width=2.0,
    ).move_to([x, y_center + body_h / 2 + 0.26, 0])
    bot_end = RoundedRectangle(
        corner_radius=0.16, width=body_w * 0.86, height=0.42,
        fill_color=bot_color, fill_opacity=0.95, stroke_color=bot_color, stroke_width=2.0,
    ).move_to([x, y_center - body_h / 2 - 0.26, 0])
    g = VGroup(body, top_end, bot_end)
    g.body = body
    g.top_end = top_end
    g.bot_end = bot_end
    return g


def make_surface_protein(x=-2.2, y_top=0.34, color=PALE):
    """Schematic surface protein resting on the upper face of a membrane."""
    body = RoundedRectangle(
        corner_radius=0.26, width=1.18, height=0.56,
        fill_color=color, fill_opacity=0.90, stroke_color=TEXT, stroke_width=2.0,
    ).move_to([x, y_top + 0.48, 0])
    return body


def make_sac(center=np.array([-2.2, -0.35, 0.0]), radius=1.55, wall_w=0.30,
             body_color=VIOLET, top_color=GOLD_TAG, bot_color=CYAN,
             with_protein=True, protein_angle=0.0, lumen_color=LUMEN_TEAL,
             gap_angle=None):
    """Closed SLATE-BLUE sac enclosing LUMEN_TEAL lumen with an embedded protein spanning the wall."""
    c = np.array(center, dtype=float)
    lumen = Circle(radius=radius - wall_w / 2, fill_color=lumen_color, fill_opacity=0.30, stroke_width=0).move_to(c)
    if gap_angle is None:
        outer = Circle(radius=radius + wall_w / 2, stroke_color=SLATE, stroke_width=4.0, fill_opacity=0).move_to(c)
        inner = Circle(radius=radius - wall_w / 2, stroke_color=SLATE, stroke_width=4.0, fill_opacity=0).move_to(c)
        ring = Annulus(inner_radius=radius - wall_w / 2, outer_radius=radius + wall_w / 2,
                       fill_color=SLATE, fill_opacity=0.26, stroke_width=0).move_to(c)
        wall = VGroup(ring, outer, inner)
    else:
        span = 2 * np.pi - gap_angle
        start = np.pi / 2 + gap_angle / 2
        outer = Arc(radius=radius + wall_w / 2, start_angle=start, angle=span,
                    color=SLATE, stroke_width=4.5, arc_center=c)
        inner = Arc(radius=radius - wall_w / 2, start_angle=start, angle=span,
                    color=SLATE, stroke_width=4.5, arc_center=c)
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
        # protein spanning top of sac (at angle pi/2 + protein_angle)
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


def make_tube(center=(0, -0.3, 0), w=2.2, h=3.4):
    """Simple schematic centrifuge tube outline."""
    c = np.array(center, dtype=float)
    left = c[0] - w / 2
    right = c[0] + w / 2
    top = c[1] + h / 2
    bot = c[1] - h / 2
    r_bot = w / 2
    body_pts = [
        [left, top, 0],
        [left, bot + r_bot, 0],
    ]
    arc = Arc(radius=r_bot, start_angle=np.pi, angle=np.pi, arc_center=[c[0], bot + r_bot, 0],
              color=TEXT, stroke_width=3.5)
    l_line = Line([left, top, 0], [left, bot + r_bot, 0], color=TEXT, stroke_width=3.5)
    r_line = Line([right, bot + r_bot, 0], [right, top, 0], color=TEXT, stroke_width=3.5)
    rim = Line([left - 0.14, top, 0], [right + 0.14, top, 0], color=TEXT, stroke_width=4.5)
    liquid = VGroup(
        Sector(radius=r_bot - 0.05, start_angle=np.pi, angle=np.pi,
               arc_center=[c[0], bot + r_bot, 0], fill_color=ICE, fill_opacity=0.14, stroke_width=0),
        Rectangle(width=w - 0.10, height=h - r_bot - 0.35,
                  fill_color=ICE, fill_opacity=0.14, stroke_width=0).move_to(
            [c[0], (top - 0.35 + bot + r_bot) / 2, 0]
        ),
    )
    pellet = Sector(radius=r_bot - 0.06, start_angle=np.pi + 0.25, angle=np.pi - 0.50,
                    arc_center=[c[0], bot + r_bot, 0], fill_color=SLATE, fill_opacity=0.65, stroke_width=0)
    g = VGroup(liquid, pellet, arc, l_line, r_line, rim)
    g.liquid = liquid
    g.pellet = pellet
    g.top_y = top
    g.bot_y = bot
    g.tc = c
    return g


def make_gel_strips(origin=(2.8, -0.3, 0), lane_names=("untouched",), strip_w=None,
                    strip_h=2.3, gap=0.55, title_tag=True):
    """Two aligned schematic antibody detection strips: 'gold tag' and 'cyan tag'.
    Returns group with .band(strip_idx, lane_idx, y_frac, opacity, color) helper."""
    n = len(lane_names)
    if strip_w is None:
        strip_w = max(1.6, n * 0.92 + 0.25)
    ox, oy, _ = origin
    total_w = 2 * strip_w + gap
    x_left = ox - total_w / 2 + strip_w / 2
    x_right = ox + total_w / 2 - strip_w / 2
    centers = [x_left, x_right]
    titles = [("gold tag", GOLD_TAG), ("cyan tag", CYAN)]
    g = VGroup()
    frames = []
    lane_xs = [[], []]
    for s_idx, (cx, (ttl, col)) in enumerate(zip(centers, titles)):
        box = RoundedRectangle(
            corner_radius=0.1, width=strip_w, height=strip_h,
            fill_color="#171B26", fill_opacity=0.95, stroke_color=col, stroke_width=2.6,
        ).move_to([cx, oy, 0])
        head = T(ttl, size=24, color=col, weight=BOLD).next_to(box, UP, buff=0.16)
        g.add(box, head)
        frames.append(box)
        if n == 1:
            xs = [cx]
        else:
            xs = np.linspace(cx - strip_w / 2 + 0.44, cx + strip_w / 2 - 0.44, n)
        for li, lx in enumerate(xs):
            lane_xs[s_idx].append(lx)
            if n > 1 and li > 0:
                div_x = (xs[li - 1] + lx) / 2
                g.add(Line([div_x, oy + strip_h / 2 - 0.08, 0], [div_x, oy - strip_h / 2 + 0.08, 0],
                           color=GREY, stroke_width=1.2).set_opacity(0.35))
            lbl_text = lane_names[li]
            lbl = T(lbl_text, size=22, color=TEXT, line_spacing=0.85)
            max_lw = strip_w / n - 0.10
            if lbl.width > max_lw:
                # only scale if genuinely wider than lane slot; callers should pass short/wrapped names
                lbl.scale(max_lw / lbl.width)
            lbl.move_to([lx, oy - strip_h / 2 - 0.14 - lbl.height / 2, 0])
            g.add(lbl)
    g.frames = frames
    g.lane_xs = lane_xs
    g.oy = oy
    g.strip_h = strip_h
    g.strip_w = strip_w
    g.lane_w = min(0.72, (strip_w / max(n, 1)) * 0.72)

    def make_band(s_idx, l_idx, y_frac=0.42, opacity=0.92, color=None):
        c = (GOLD_TAG if s_idx == 0 else CYAN) if color is None else color
        y = oy + strip_h / 2 - y_frac * strip_h
        b = RoundedRectangle(
            corner_radius=0.04, width=g.lane_w, height=0.16,
            fill_color=c, fill_opacity=opacity, stroke_width=0,
        ).move_to([lane_xs[s_idx][l_idx], y, 0])
        return b

    g.make_band = make_band
    if title_tag:
        st = T("schematic", size=22, color=GREY).next_to(
            VGroup(*frames), DOWN, buff=0.92
        )
        g.add(st)
    return g


def make_single_strip(center=(2.8, -0.3, 0), title="cyan tag", color=CYAN,
                      lane_names=("+ det", "+ prot"), strip_w=2.4, strip_h=2.2):
    """Single schematic antibody detection strip (for graduate controls)."""
    cx, cy, _ = center
    box = RoundedRectangle(
        corner_radius=0.1, width=strip_w, height=strip_h,
        fill_color="#171B26", fill_opacity=0.95, stroke_color=color, stroke_width=2.6,
    ).move_to([cx, cy, 0])
    head = T(title, size=24, color=color, weight=BOLD).next_to(box, UP, buff=0.16)
    g = VGroup(box, head)
    n = len(lane_names)
    xs = [cx] if n == 1 else np.linspace(cx - strip_w / 2 + 0.56, cx + strip_w / 2 - 0.56, n)
    for li, lx in enumerate(xs):
        if li > 0:
            dx = (xs[li - 1] + lx) / 2
            g.add(Line([dx, cy + strip_h / 2 - 0.08, 0], [dx, cy - strip_h / 2 + 0.08, 0],
                       color=GREY, stroke_width=1.2).set_opacity(0.35))
        lb = T(lane_names[li], size=22, color=TEXT).move_to([lx, cy - strip_h / 2 - 0.34, 0])
        g.add(lb)
    g.box = box
    g.lane_xs = xs
    g.lane_w = min(0.84, (strip_w / max(n, 1)) * 0.72)

    def make_band(l_idx, y_frac=0.42, opacity=0.95, bcolor=None):
        y = cy + strip_h / 2 - y_frac * strip_h
        return RoundedRectangle(
            corner_radius=0.04, width=g.lane_w, height=0.17,
            fill_color=color if bcolor is None else bcolor, fill_opacity=opacity, stroke_width=0,
        ).move_to([xs[l_idx], y, 0])

    g.make_band = make_band
    return g


# ------------------------------------------------------------------ s00_hook
class S00Hook(SpokenScene):
    def construct(self):
        # Start with a small culture dish at left
        dish_outer = Ellipse(width=2.1, height=0.95, stroke_color=TEXT, stroke_width=3.2,
                             fill_color=LUMEN_TEAL, fill_opacity=0.22).move_to([-4.2, 0.2, 0])
        dish_rim = Ellipse(width=2.1, height=0.95, stroke_color=TEXT, stroke_width=2.0,
                           fill_opacity=0).move_to([-4.2, 0.45, 0])
        rng = np.random.default_rng(7)
        cells = VGroup(*[
            Ellipse(width=rng.uniform(0.20, 0.30), height=rng.uniform(0.11, 0.16),
                    fill_color=SLATE, fill_opacity=0.85, stroke_color=TEXT, stroke_width=0.9)
            .move_to([-4.2 + rng.uniform(-0.72, 0.72), 0.22 + rng.uniform(-0.22, 0.22), 0])
            for _ in range(11)
        ])
        dish_lbl = T("culture dish", size=24, color=TEXT).next_to(dish_outer, DOWN, buff=0.22)
        dish = VGroup(dish_outer, cells, dish_rim, dish_lbl)

        # Target flat SLATE bilayer patch filling the frame
        patch = make_bilayer_patch(width=10.6, y_center=-0.1, thickness=0.92, n_lipids=22, with_fluid=True)
        surf_prot = make_surface_protein(x=-2.5, y_top=0.36, color=PALE)
        emb_prot = make_spanning_protein(x=2.0, y_center=-0.1, body_h=1.52, body_w=0.68,
                                         body_color=PALE, top_color=PALE, bot_color=PALE)
        mem_lbl = T("lipid bilayer", size=26, color=SLATE, weight=BOLD).move_to([-0.2, 1.38, 0])
        fluid_top_lbl = T("outer fluid", size=24, color=TEXT).move_to([4.5, 2.0, 0])
        fluid_bot_lbl = T("inner fluid", size=24, color=LUMEN_TEAL).move_to([4.5, -2.05, 0])
        tag = scope_tag("schematic")

        # Question chips on both ends of the embedded protein
        q_top = boxed_label("?", GOLD_TAG, size=34, box=(0.64, 0.64), fill_opacity=0.22).move_to(
            emb_prot.top_end.get_right() + RIGHT * 0.62
        )
        q_bot = boxed_label("?", CYAN, size=34, box=(0.64, 0.64), fill_opacity=0.22).move_to(
            emb_prot.bot_end.get_right() + RIGHT * 0.62
        )
        q_prompt = T("How deep? Which way?", size=34, color=GOLD, weight=BOLD).move_to([0, 2.85, 0])

        self.add(tag)
        self.play(FadeIn(dish, shift=RIGHT * 0.2), run_time=0.55)
        self.at("holds membranes")
        # Smooth zoom from dish into bilayer patch with proteins already in place
        zoom_ring = Circle(radius=0.38, stroke_color=GOLD, stroke_width=3.5).move_to(dish_outer.get_center())
        self.play(Create(zoom_ring), run_time=0.32)
        self.play(
            FadeOut(dish, shift=LEFT * 0.4),
            FadeOut(zoom_ring),
            FadeIn(patch, scale=0.45),
            FadeIn(surf_prot, scale=0.5),
            FadeIn(emb_prot, scale=0.5),
            run_time=1.05,
        )
        self.play(FadeIn(mem_lbl), FadeIn(fluid_top_lbl), FadeIn(fluid_bot_lbl), run_time=0.45)

        self.at("how can scientists")
        self.play(FadeIn(q_top, scale=0.7), FadeIn(q_bot, scale=0.7), FadeIn(q_prompt, shift=DOWN * 0.15), run_time=0.55)

        # Gentle emphasis pulse on the question chips while the question is spoken
        self.play(
            q_top.animate.scale(1.18), q_bot.animate.scale(1.18),
            rate_func=there_and_back, run_time=0.85,
        )
        self.play(
            q_top.animate.scale(1.14), q_bot.animate.scale(1.14),
            rate_func=there_and_back, run_time=0.85,
        )
        self.finish()


# ------------------------------------------------------------------ s01_title
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Membrane Protein Extraction and Topology Assays"


# ------------------------------------------------------------------ s02_g7_analogy
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Start from the carried flat patch, morph into a closed box cross-section
        patch = make_bilayer_patch(width=9.2, y_center=-0.25, thickness=0.72, n_lipids=18, with_fluid=True)
        self.play(FadeIn(patch), run_time=0.5)

        # Closed box: SLATE wall, LUMEN_TEAL interior
        box_w, box_h = 5.6, 3.3
        box_c = np.array([0.35, -0.35, 0.0])
        box_outer = RoundedRectangle(corner_radius=0.22, width=box_w, height=box_h,
                                     stroke_color=SLATE, stroke_width=14,
                                     fill_color=LUMEN_TEAL, fill_opacity=0.26).move_to(box_c)
        box_inner = RoundedRectangle(corner_radius=0.14, width=box_w - 0.28, height=box_h - 0.28,
                                     stroke_color=SLATE, stroke_width=2.5, fill_opacity=0).move_to(box_c)
        sealed_box = VGroup(box_outer, box_inner)
        wall_lbl = T("sealed box", size=28, color=SLATE, weight=BOLD).next_to(box_outer, DOWN, buff=0.22)

        # AMBER sticker on outer left/top wall
        sticker = RoundedRectangle(corner_radius=0.14, width=1.18, height=0.52,
                                   fill_color=AMBER, fill_opacity=0.95, stroke_color=TEXT, stroke_width=2.0)
        sticker.move_to([box_c[0] - 1.35, box_c[1] + box_h / 2 + 0.36, 0])
        sticker_lbl = T("sticker", size=24, color=AMBER).next_to(sticker, UP, buff=0.14)

        # VIOLET cord threaded snugly through the top wall: GOLD_TAG outside, CYAN inside
        cord_x = box_c[0] + 1.05
        wall_top_y = box_c[1] + box_h / 2
        cord_body = RoundedRectangle(corner_radius=0.16, width=0.40, height=1.22,
                                     fill_color=VIOLET, fill_opacity=0.92, stroke_color=TEXT, stroke_width=2.0).move_to(
            [cord_x, wall_top_y - 0.04, 0]
        )
        end_gold = Circle(radius=0.22, fill_color=GOLD_TAG, fill_opacity=0.96, stroke_color=TEXT, stroke_width=2.0).move_to(
            [cord_x, wall_top_y + 0.78, 0]
        )
        end_cyan = Circle(radius=0.22, fill_color=CYAN, fill_opacity=0.96, stroke_color=TEXT, stroke_width=2.0).move_to(
            [cord_x, wall_top_y - 0.86, 0]
        )
        cord = VGroup(cord_body, end_gold, end_cyan)
        cord_lbl = T("cord", size=24, color=VIOLET).next_to(cord_body, LEFT, buff=0.22).shift(DOWN * 0.42)
        out_lbl = T("outer end", size=24, color=GOLD_TAG).next_to(end_gold, RIGHT, buff=0.20)
        in_lbl = T("inner end", size=24, color=CYAN).next_to(end_cyan, LEFT, buff=0.22)

        title = T("Wash-and-trim test", size=34, color=TEXT, weight=BOLD).move_to([0.5, 2.98, 0])

        self.at("wash and trim")
        self.play(FadeIn(title, shift=DOWN * 0.12), run_time=0.45)

        self.at("picture a sealed box")
        self.play(ReplacementTransform(patch, sealed_box), FadeIn(wall_lbl), run_time=1.0)

        self.at("with stickers outside")
        self.play(FadeIn(sticker, shift=DOWN * 0.2), FadeIn(sticker_lbl), run_time=0.55)

        self.at("and cords threaded")
        self.play(FadeIn(cord), FadeIn(cord_lbl), FadeIn(out_lbl), FadeIn(in_lbl), run_time=0.7)

        # Rinsing: smooth translucent ICE stream sweeps across sticker height, clear of gold dot & outer end label
        self.at("rinsing")
        stream_y = wall_top_y + 0.32
        stream_band = RoundedRectangle(
            corner_radius=0.22, width=2.8, height=0.46,
            fill_color=ICE, fill_opacity=0.18, stroke_width=0,
        ).move_to([box_c[0] - 3.3, stream_y, 0])
        wave_lines = VGroup()
        for dy, phase in [(-0.12, 0.0), (0.0, 1.3), (0.12, 2.5)]:
            xs = np.linspace(-1.25, 1.25, 24)
            pts = np.array([
                [box_c[0] - 3.3 + x, stream_y + dy + 0.035 * np.sin(x * 3.8 + phase), 0]
                for x in xs
            ])
            wl = VMobject(color=ICE, stroke_width=2.6, stroke_opacity=0.75)
            wl.set_points_smoothly(pts)
            wl.set_cap_style(CapStyleType.ROUND)
            wave_lines.add(wl)
        drops = VGroup(
            Ellipse(width=0.22, height=0.09, fill_color=ICE, fill_opacity=0.75, stroke_width=0).move_to([box_c[0] - 2.6, stream_y + 0.07, 0]),
            Ellipse(width=0.18, height=0.08, fill_color=ICE, fill_opacity=0.65, stroke_width=0).move_to([box_c[0] - 3.85, stream_y - 0.06, 0]),
        )
        stream = VGroup(stream_band, wave_lines, drops)
        stream.set_z_index(-1)
        cord.set_z_index(2)
        out_lbl.set_z_index(2)
        rinse_lbl = T("rinse", size=26, color=ICE, weight=BOLD).move_to([box_c[0] - 2.6, wall_top_y + 1.18, 0])
        self.play(FadeIn(stream), FadeIn(rinse_lbl), FadeOut(sticker_lbl, run_time=0.25), run_time=0.35)
        self.play(
            stream.animate.shift(RIGHT * 7.2),
            sticker.animate.shift(RIGHT * 4.9 + UP * 0.2).set_opacity(0.0),
            run_time=2.1,
            rate_func=linear,
        )
        self.play(FadeOut(stream), FadeOut(rinse_lbl), run_time=0.25)

        # Outside scissors: CORAL scissors drift in, bounce off closed wall, snip exposed GOLD_TAG end
        self.at("outside scissors")
        sc = make_scissors(scale=0.62, color=CORAL).move_to([cord_x - 2.8, wall_top_y + 0.85, 0])
        self.play(FadeIn(sc), run_time=0.35)
        # First try hitting the sealed wall and bouncing back
        self.play(sc.animate.move_to([box_c[0] - 0.8, wall_top_y + 0.25, 0]), run_time=0.55)
        self.play(sc.animate.move_to([box_c[0] - 0.9, wall_top_y + 0.78, 0]), run_time=0.35)
        # Now move to exposed outer GOLD_TAG end and snip
        self.play(sc.animate.move_to([cord_x - 0.46, wall_top_y + 0.78, 0]), run_time=0.45)
        self.play(make_snip_anim(sc, times=2))
        self.play(
            end_gold.animate.shift(RIGHT * 1.4 + UP * 0.65).set_opacity(0.0),
            FadeOut(out_lbl),
            FadeOut(cord_lbl),
            run_time=0.75,
        )
        shield_ring = Circle(radius=0.36, stroke_color=CYAN, stroke_width=3.5).move_to(end_cyan.get_center())
        self.play(Create(shield_ring), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ s03_hs_extraction
class S03HsExtraction(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Brief starting sealed box that morphs back into the carried flat patch
        box_c = np.array([0.3, -0.35, 0.0])
        box_start = RoundedRectangle(corner_radius=0.22, width=5.6, height=3.3,
                                     stroke_color=SLATE, stroke_width=14,
                                     fill_color=LUMEN_TEAL, fill_opacity=0.26).move_to(box_c)
        self.add(box_start)

        patch = make_bilayer_patch(width=8.6, y_center=-0.25, thickness=0.78, n_lipids=18, with_fluid=True)
        surf = make_surface_protein(x=-2.1, y_top=0.14, color=AMBER)
        ticks = VGroup(*[
            Line([-2.1 + dx, 0.14, 0], [-2.1 + dx, 0.34, 0], color=AMBER, stroke_width=3.2)
            for dx in (-0.36, 0.0, 0.36)
        ])
        emb = make_spanning_protein(x=2.0, y_center=-0.25, body_h=1.34, body_w=0.60,
                                    body_color=VIOLET, top_color=PALE, bot_color=PALE)
        surf_lbl = T("surface protein", size=26, color=AMBER, weight=BOLD).next_to(surf, UP, buff=0.24)
        emb_lbl = T("embedded protein", size=26, color=VIOLET, weight=BOLD).next_to(emb.bot_end, DOWN, buff=0.22)

        # Hex hops from Grade 7 -> High school on "first wash membranes"
        self.at("first wash membranes")
        hop_badge(self, badge, 1)

        self.play(
            ReplacementTransform(box_start, patch),
            FadeIn(surf), FadeIn(ticks), FadeIn(emb),
            FadeIn(surf_lbl), FadeIn(emb_lbl),
            run_time=0.9,
        )

        # Smooth translucent ICE liquid wave labeled "high salt or high pH" -> settles to "alkaline extraction"
        w_ys = np.linspace(-0.85, 0.85, 22)
        wave_pts = [[1.1 + 0.16 * np.sin(y * 4.2), y, 0] for y in w_ys]
        wave_pts += [[-1.1 + 0.14 * np.sin(y * 4.2 + 1.2), y, 0] for y in reversed(w_ys)]
        wave_fill = Polygon(*wave_pts, fill_color=ICE, fill_opacity=0.24, stroke_width=0)
        wave_crests = VGroup()
        for dx, ph in [(-0.45, 0.6), (0.15, 1.4), (0.72, 0.0)]:
            wl = VMobject(color=ICE, stroke_width=2.8, stroke_opacity=0.72)
            wl.set_points_smoothly([[dx + 0.14 * np.sin(y * 4.2 + ph), y, 0] for y in np.linspace(-0.72, 0.72, 18)])
            wl.set_cap_style(CapStyleType.ROUND)
            wave_crests.add(wl)
        wave = VGroup(wave_fill, wave_crests).move_to([-4.2, -0.05, 0])
        wave.set_z_index(-1)
        wave_lbl = T("high salt or high pH", size=28, color=ICE, weight=BOLD).move_to([0.4, 2.55, 0])
        alk_lbl = T("alkaline extraction", size=28, color=ICE, weight=BOLD).move_to([0.4, 2.55, 0])

        self.at("high salt")
        self.play(FadeIn(wave_lbl), FadeIn(wave), run_time=0.35)
        self.play(wave.animate.move_to([4.5, -0.05, 0]), run_time=1.8, rate_func=linear)
        self.play(FadeOut(wave), run_time=0.25)

        self.at("alkaline extraction")
        self.play(swap(wave_lbl, alk_lbl, run_time=0.75))

        # Break surface contact ticks & wash AMBER surface protein off (RIGHT & slightly UP, clear of badge!)
        self.at("loosens")
        self.play(
            *[t.animate.shift(DOWN * 0.14).set_opacity(0.0) for t in ticks],
            surf.animate.shift(UP * 0.42 + RIGHT * 0.75),
            surf_lbl.animate.shift(UP * 0.42 + RIGHT * 0.75),
            run_time=1.35,
        )
        self.at("wash off")
        self.play(
            surf.animate.shift(RIGHT * 1.65 + UP * 0.10),
            surf_lbl.animate.shift(RIGHT * 1.65 + UP * 0.10),
            run_time=1.1,
        )

        # Zoom out into centrifuge tube: pellet (membranes + VIOLET) vs liquid (released AMBER)
        self.at("spinning")
        tube = make_tube(center=(0.6, -0.45, 0), w=2.5, h=3.8)
        pellet_lbl = T("pellet", size=28, color=SLATE, weight=BOLD).move_to([3.3, -1.75, 0])
        liq_lbl = T("liquid", size=28, color=ICE, weight=BOLD).move_to([3.3, 0.45, 0])
        p_arrow = Arrow([2.55, -1.75, 0], [1.75, -1.75, 0], color=SLATE, stroke_width=3, buff=0.05)
        l_arrow = Arrow([2.55, 0.45, 0], [1.9, 0.45, 0], color=ICE, stroke_width=3, buff=0.05)

        frag = VGroup(
            RoundedRectangle(corner_radius=0.06, width=1.4, height=0.22,
                             fill_color=SLATE, fill_opacity=0.88, stroke_color=SLATE, stroke_width=1.5),
            RoundedRectangle(corner_radius=0.08, width=0.26, height=0.58,
                             fill_color=VIOLET, fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.2),
        ).move_to([0.6, -0.1, 0])
        free_amber = RoundedRectangle(corner_radius=0.14, width=0.72, height=0.34,
                                      fill_color=AMBER, fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.5).move_to([0.45, 0.55, 0])
        pellet_note = T("embedded stays", size=24, color=VIOLET).next_to(pellet_lbl, DOWN, buff=0.18)
        liq_note = T("surface released", size=24, color=AMBER).next_to(liq_lbl, UP, buff=0.18)

        self.play(
            FadeOut(patch), FadeOut(emb), FadeOut(emb_lbl),
            FadeOut(surf), FadeOut(surf_lbl), FadeOut(alk_lbl),
            FadeIn(tube), FadeIn(frag), FadeIn(free_amber),
            run_time=0.75,
        )
        # Spin animation: fragment carrying VIOLET protein descends into pellet
        self.play(
            frag.animate.move_to([0.6, -1.72, 0]),
            free_amber.animate.move_to([0.6, 0.45, 0]),
            run_time=1.35,
            rate_func=smooth,
        )
        self.play(FadeIn(pellet_lbl), FadeIn(p_arrow), FadeIn(liq_lbl), FadeIn(l_arrow),
                  FadeIn(liq_note), run_time=0.55)

        # Glow oily core once around embedded VIOLET protein
        self.at("oily")
        core_glow = RoundedRectangle(corner_radius=0.12, width=1.62, height=0.42,
                                     stroke_color=GOLD_TAG, stroke_width=4.0,
                                     fill_color=GOLD_TAG, fill_opacity=0.22).move_to([0.6, -1.72, 0])
        oily_lbl = T("oily core", size=24, color=GOLD_TAG, weight=BOLD).move_to([-2.2, -1.72, 0])
        o_arrow = Arrow([-1.35, -1.72, 0], [-0.28, -1.72, 0], color=GOLD_TAG, stroke_width=3, buff=0.05)
        self.play(FadeIn(core_glow), FadeIn(oily_lbl), FadeIn(o_arrow), FadeIn(pellet_note), run_time=0.55)
        self.play(core_glow.animate.scale(1.12), rate_func=there_and_back, run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ s04_hs_topology
class S04HsTopology(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        heading = T("topology", size=34, color=GOLD, weight=BOLD).move_to([0.4, 3.05, 0])
        tube = make_tube(center=(-3.8, -0.5, 0), w=1.7, h=2.7)
        fresh_lbl = T("fresh portion", size=24, color=TEXT).next_to(tube, DOWN, buff=0.18)

        # Broken arc of SLATE membrane emerging from the tube
        arc_c = np.array([0.55, -0.45, 0.0])
        r = 1.62
        broken_arc = Arc(radius=r, start_angle=0.35 * np.pi, angle=1.35 * np.pi,
                         arc_center=arc_c, color=SLATE, stroke_width=14)
        prot_start = make_spanning_protein(x=arc_c[0], y_center=arc_c[1] + r,
                                           body_h=0.84, body_w=0.44,
                                           body_color=VIOLET, top_color=PALE, bot_color=PALE)

        self.play(FadeIn(heading), FadeIn(tube), FadeIn(fresh_lbl), run_time=0.6)

        # Broken membrane curves and reseals into a closed sac
        self.at("broken membranes")
        self.play(Create(broken_arc), FadeIn(prot_start), run_time=0.85)

        sac = make_sac(center=arc_c, radius=r, wall_w=0.30,
                       body_color=VIOLET, top_color=PALE, bot_color=PALE)
        lumen_lbl = T("lumen", size=28, color=LUMEN_TEAL, weight=BOLD).move_to(arc_c + DOWN * 0.25)
        out_ptr = Arrow([3.25, 1.05, 0], [arc_c[0] + 1.55, arc_c[1] + 1.25, 0],
                        color=TEXT, stroke_width=3.0, buff=0.06)
        out_lbl = T("outside", size=26, color=TEXT).move_to([4.15, 1.08, 0])
        lum_ptr = Arrow([3.25, -0.7, 0], [arc_c[0] + 0.85, arc_c[1] - 0.25, 0],
                        color=LUMEN_TEAL, stroke_width=3.0, buff=0.06)

        self.at("reseal")
        span_t = ValueTracker(1.35 * np.pi)
        def _closing_wall():
            ang = float(span_t.get_value())
            start = -np.pi / 2 + (2 * np.pi - ang) / 2
            wall_r = AnnularSector(
                inner_radius=r - 0.15, outer_radius=r + 0.15,
                start_angle=start, angle=ang,
                fill_color=SLATE, fill_opacity=0.26, stroke_width=0, arc_center=arc_c,
            )
            o_arc = Arc(radius=r + 0.15, start_angle=start, angle=ang,
                        color=SLATE, stroke_width=4.0, arc_center=arc_c)
            i_arc = Arc(radius=r - 0.15, start_angle=start, angle=ang,
                        color=SLATE, stroke_width=4.0, arc_center=arc_c)
            return VGroup(wall_r, o_arc, i_arc)
        closing_wall = always_redraw(_closing_wall)
        self.remove(broken_arc)
        self.add(closing_wall)
        self.play(
            FadeOut(tube), FadeOut(fresh_lbl),
            span_t.animate.set_value(2.0 * np.pi),
            FadeIn(sac.lumen, scale=0.8),
            ReplacementTransform(prot_start, sac.protein),
            run_time=1.9,
        )
        self.remove(closing_wall)
        self.add(sac.wall)
        self.bring_to_front(sac.protein)
        self.at("the lumen")
        self.play(FadeIn(lumen_lbl), FadeIn(out_lbl), Create(out_ptr), Create(lum_ptr), run_time=0.95)

        # Add protease outside and drift down toward the sealed sac
        self.at("add a protease")
        sc = make_scissors(scale=0.60, color=CORAL).move_to([4.55, 2.35, 0])
        prot_lbl = T("protease", size=26, color=CORAL, weight=BOLD).next_to(sc, UP, buff=0.28)
        self.play(FadeIn(sc), FadeIn(prot_lbl), run_time=0.55)
        approach_pt = arc_c + np.array([2.55, 2.05, 0])
        self.play(
            sc.animate.move_to(approach_pt),
            prot_lbl.animate.next_to(sc.copy().move_to(approach_pt), UP, buff=0.30),
            run_time=1.55,
            rate_func=smooth,
        )

        # Actively bounces off the intact sealed membrane (no frozen hold!)
        self.at("cannot cross")
        hit1 = arc_c + np.array([np.cos(0.24 * np.pi), np.sin(0.24 * np.pi), 0]) * (r + 0.42)
        rebound1 = arc_c + np.array([np.cos(0.24 * np.pi), np.sin(0.24 * np.pi), 0]) * (r + 1.05)
        bump_arc1 = Arc(radius=r + 0.19, start_angle=0.14 * np.pi, angle=0.22 * np.pi,
                        arc_center=arc_c, color=CORAL, stroke_width=5.0)
        self.play(
            sc.animate.move_to(hit1),
            prot_lbl.animate.next_to(sc.copy().move_to(hit1), UP, buff=0.32),
            run_time=0.55,
        )
        self.play(
            Create(bump_arc1, run_time=0.18),
            sc.animate.move_to(rebound1),
            prot_lbl.animate.next_to(sc.copy().move_to(rebound1), UP, buff=0.30),
            run_time=0.45,
        )
        self.play(FadeOut(bump_arc1), run_time=0.18)

        # Smoothly arcs around top to probe and bounce off the left wall, then lands at outer end
        hit2 = arc_c + np.array([np.cos(0.76 * np.pi), np.sin(0.76 * np.pi), 0]) * (r + 0.44)
        rebound2 = arc_c + np.array([np.cos(0.76 * np.pi), np.sin(0.76 * np.pi), 0]) * (r + 1.02)
        bump_arc2 = Arc(radius=r + 0.19, start_angle=0.66 * np.pi, angle=0.22 * np.pi,
                        arc_center=arc_c, color=CORAL, stroke_width=5.0)
        self.play(
            sc.animate(path_arc=0.55).move_to(hit2),
            prot_lbl.animate(path_arc=0.55).next_to(sc.copy().move_to(hit2), LEFT, buff=0.28).shift(UP * 0.28),
            run_time=0.75,
        )
        self.play(
            Create(bump_arc2, run_time=0.18),
            sc.animate.move_to(rebound2),
            prot_lbl.animate.next_to(sc.copy().move_to(rebound2), LEFT, buff=0.28).shift(UP * 0.22),
            run_time=0.38,
        )
        self.play(FadeOut(bump_arc2), run_time=0.15)

        # Moves to exposed outer end and clips it while inner lumen end survives
        self.at("exposed ends")
        cut_pos = sac.protein.top_end.get_left() + LEFT * 0.46
        self.play(
            sc.animate.move_to(cut_pos),
            prot_lbl.animate.next_to(sc.copy().move_to(cut_pos), UP, buff=0.30),
            run_time=0.75,
        )
        self.play(make_snip_anim(sc, times=2))
        self.play(
            sac.protein.top_end.animate.shift(UP * 0.8 + LEFT * 0.9).set_opacity(0.0),
            run_time=0.85,
        )
        surv_ring = Circle(radius=0.34, stroke_color=LUMEN_TEAL, stroke_width=3.5).move_to(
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

        # Carried sac shifts left
        sac = make_sac(center=(-3.2, -0.45, 0), radius=1.32, wall_w=0.26,
                       body_color=VIOLET, top_color=PALE, bot_color=PALE)
        self.add(sac)

        # Three small labeled objects (objects only, no people, no big cards)
        # 1. Drug developer: vial beside a receptor silhouette
        vial_body = RoundedRectangle(corner_radius=0.06, width=0.44, height=0.72,
                                     fill_color=ICE, fill_opacity=0.25, stroke_color=TEXT, stroke_width=2.5)
        vial_cap = Rectangle(width=0.30, height=0.14, fill_color=GOLD_TAG, fill_opacity=0.9, stroke_width=0).next_to(vial_body, UP, buff=0)
        rec_stem = RoundedRectangle(corner_radius=0.06, width=0.18, height=0.56,
                                    fill_color=VIOLET, fill_opacity=0.9, stroke_width=0).shift(RIGHT * 0.56 + DOWN * 0.08)
        rec_cup = Arc(radius=0.22, start_angle=np.pi, angle=np.pi, color=VIOLET, stroke_width=6).move_to([0.56, 0.28, 0])
        drug_icon = VGroup(vial_body, vial_cap, rec_stem, rec_cup)
        drug_lbl = T("drug developer", size=24, color=TEXT).next_to(drug_icon, RIGHT, buff=0.34)
        drug_row = VGroup(drug_icon, drug_lbl).move_to([2.4, 1.45, 0])

        # 2. Virologist: small spiked virus circle
        v_core = Circle(radius=0.34, fill_color=CORAL, fill_opacity=0.35, stroke_color=CORAL, stroke_width=3.0)
        spikes = VGroup(*[
            Line(v_core.point_at_angle(a), v_core.point_at_angle(a) * 1.45, color=CORAL, stroke_width=3.0)
            for a in np.linspace(0, 2 * np.pi, 8, endpoint=False)
        ])
        vir_icon = VGroup(spikes, v_core)
        vir_lbl = T("virologist", size=24, color=TEXT).next_to(vir_icon, RIGHT, buff=0.38)
        vir_row = VGroup(vir_icon, vir_lbl).move_to([2.4, -0.35, 0]).align_to(drug_row, LEFT)

        # 3. Cell biologist: small culture dish with a tagged protein
        cd_outer = Ellipse(width=0.92, height=0.44, fill_color=LUMEN_TEAL, fill_opacity=0.28,
                           stroke_color=TEXT, stroke_width=2.5)
        cd_prot = RoundedRectangle(corner_radius=0.06, width=0.18, height=0.42,
                                   fill_color=VIOLET, fill_opacity=0.95, stroke_width=0).move_to([0, 0.14, 0])
        cd_tag = Dot([0, 0.40, 0], radius=0.08, color=GOLD_TAG)
        cell_icon = VGroup(cd_outer, cd_prot, cd_tag)
        cell_lbl = T("cell biologist", size=24, color=TEXT).next_to(cell_icon, RIGHT, buff=0.34)
        cell_row = VGroup(cell_icon, cell_lbl).move_to([2.4, -2.05, 0]).align_to(drug_row, LEFT)

        self.at("drug developers")
        self.play(FadeIn(drug_row, shift=LEFT * 0.25), run_time=0.55)
        self.at("virologists")
        self.play(FadeIn(vir_row, shift=LEFT * 0.25), run_time=0.55)
        self.at("cell biologists")
        self.play(FadeIn(cell_row, shift=LEFT * 0.25), run_time=0.55)
        self.at("insert")
        self.wait(0.65)
        # Clear all three cleanly at the end of the scene
        self.play(FadeOut(drug_row), FadeOut(vir_row), FadeOut(cell_row), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ s06_col_readout
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        sac = make_sac(center=(-3.25, -0.45, 0), radius=1.35, wall_w=0.26,
                       body_color=VIOLET, top_color=PALE, bot_color=PALE)
        self.add(sac)

        # Hex hops High school -> College on "to read the"
        self.at("to read the")
        hop_badge(self, badge, 2)

        # Untouched protein gets GOLD_TAG and CYAN tags on each end
        gold_tag_lbl = T("gold tag", size=24, color=GOLD_TAG, weight=BOLD).next_to(sac.protein.top_end, RIGHT, buff=0.22)
        cyan_tag_lbl = T("cyan tag", size=24, color=CYAN, weight=BOLD).next_to(sac.protein.bot_end, DOWN, buff=0.22)

        self.at("gold")
        self.play(
            sac.protein.top_end.animate.set_fill(GOLD_TAG, opacity=0.95).set_stroke(GOLD_TAG),
            FadeIn(gold_tag_lbl),
            run_time=0.5,
        )
        self.at("cyan")
        self.play(
            sac.protein.bot_end.animate.set_fill(CYAN, opacity=0.95).set_stroke(CYAN),
            FadeIn(cyan_tag_lbl),
            run_time=0.5,
        )

        # Schematic gel panel at right: two aligned detection strips (no duplicate schematic tag)
        gel = make_gel_strips(origin=(2.75, -0.35, 0), lane_names=("untouched",), strip_w=1.95, strip_h=2.55, gap=0.65, title_tag=False)
        self.at("a gel")
        self.play(FadeIn(gel), run_time=0.55)

        # Demo sorting by size: small piece runs farther down than large piece
        self.at("by size")
        large_bar = RoundedRectangle(corner_radius=0.05, width=0.86, height=0.22,
                                     fill_color=PALE, fill_opacity=0.9, stroke_width=0).move_to(
            [gel.lane_xs[0][0], gel.oy + gel.strip_h / 2 - 0.25, 0]
        )
        small_bar = RoundedRectangle(corner_radius=0.05, width=0.52, height=0.14,
                                     fill_color=PALE, fill_opacity=0.9, stroke_width=0).move_to(
            [gel.lane_xs[0][0], gel.oy + gel.strip_h / 2 - 0.25, 0]
        )
        self.play(FadeIn(large_bar), FadeIn(small_bar), run_time=0.25)
        self.play(
            large_bar.animate.move_to([gel.lane_xs[0][0], gel.oy + 0.35, 0]),
            small_bar.animate.move_to([gel.lane_xs[0][0], gel.oy - 0.72, 0]),
            run_time=1.85,
            rate_func=smooth,
        )
        lg_lbl = T("large", size=22, color=PALE).next_to(large_bar, UP, buff=0.08)
        sm_lbl = T("small", size=22, color=PALE).next_to(small_bar, UP, buff=0.08)
        self.play(FadeIn(lg_lbl), FadeIn(sm_lbl), run_time=0.35)

        # Clear sizing demo, reveal antibody bands running down separately
        self.at("antibodies")
        b_gold = gel.make_band(0, 0, y_frac=0.40, opacity=0.35, color=GOLD_TAG)
        b_cyan = gel.make_band(1, 0, y_frac=0.40, opacity=0.92, color=CYAN)
        self.play(
            FadeOut(large_bar), FadeOut(small_bar), FadeOut(lg_lbl), FadeOut(sm_lbl),
            FadeIn(b_gold, shift=DOWN * 0.55), FadeIn(b_cyan, shift=DOWN * 0.55),
            run_time=1.15,
        )

        # Within ONE strip only (gold tag): light blot background so band visibly DARKENS as more is loaded;
        # dim the cyan strip so strips are never compared side-by-side.
        self.at("more of a tagged")
        load_t = ValueTracker(0.16)
        more_lbl = T("more loaded", size=22, color=GOLD_TAG).move_to([gel.lane_xs[0][0], gel.oy + gel.strip_h / 2 + 0.88, 0])
        dark_band = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.04, width=gel.lane_w, height=0.18,
            fill_color="#1A1506", fill_opacity=float(load_t.get_value()), stroke_width=0,
        ).move_to([gel.lane_xs[0][0], gel.oy + gel.strip_h / 2 - 0.40 * gel.strip_h, 0]))
        self.play(
            FadeOut(b_cyan, run_time=0.3),
            gel.frames[1].animate.set_fill(opacity=0.22).set_stroke(opacity=0.22),
            gel.frames[0].animate.set_fill("#E6ECF2", opacity=0.96),
            FadeOut(b_gold, run_time=0.25),
            FadeIn(more_lbl),
            run_time=0.38,
        )
        self.add(dark_band)
        self.play(load_t.animate.set_value(1.0), run_time=2.5, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ s07_col_predict & s08_pause
def _build_predict_backdrop():
    """Exact shared backdrop for s07_col_predict (end state) and s08_pause."""
    sac = make_sac(center=(-3.35, -0.05, 0), radius=1.28, wall_w=0.24,
                   with_protein=False)
    cover = RoundedRectangle(corner_radius=0.22, width=3.15, height=3.15,
                             fill_color="#1A202E", fill_opacity=0.98,
                             stroke_color=GOLD, stroke_width=3.5).move_to([-3.35, -0.05, 0])
    qmark = T("?", size=72, color=GOLD, weight=BOLD).move_to(cover.get_center())
    gel = make_gel_strips(origin=(2.45, 0.08, 0),
                          lane_names=("pel", "liq", "no\nprot", "+\nprot"),
                          strip_w=3.55, strip_h=2.25, gap=0.45, title_tag=True)
    # Wash header and sac header above lane pairs
    g_x0 = gel.lane_xs[0]
    g_x1 = gel.lane_xs[1]
    bands = VGroup(
        gel.make_band(0, 0, y_frac=0.38, opacity=0.95),  # gold pellet
        gel.make_band(1, 0, y_frac=0.38, opacity=0.95),  # cyan pellet
        gel.make_band(0, 2, y_frac=0.38, opacity=0.95),  # gold no prot
        gel.make_band(1, 2, y_frac=0.38, opacity=0.95),  # cyan no prot
        gel.make_band(1, 3, y_frac=0.38, opacity=0.95),  # cyan + prot
    )
    return VGroup(sac, cover, qmark, gel, bands)


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        sac = make_sac(center=(-3.35, -0.05, 0), radius=1.28, wall_w=0.24, with_protein=False)
        cover = RoundedRectangle(corner_radius=0.22, width=3.15, height=3.15,
                                 fill_color="#1A202E", fill_opacity=0.98,
                                 stroke_color=GOLD, stroke_width=3.5).move_to([-3.35, -0.05, 0])
        qmark = T("?", size=72, color=GOLD, weight=BOLD).move_to(cover.get_center())

        gel = make_gel_strips(origin=(2.45, 0.08, 0),
                              lane_names=("pel", "liq", "no\nprot", "+\nprot"),
                              strip_w=3.55, strip_h=2.25, gap=0.45, title_tag=True)

        self.play(FadeIn(sac), FadeIn(cover), FadeIn(qmark), FadeIn(gel), run_time=0.65)

        b_gp = gel.make_band(0, 0, y_frac=0.38, opacity=0.95)
        b_cp = gel.make_band(1, 0, y_frac=0.38, opacity=0.95)
        self.at("pellet")
        self.play(FadeIn(b_gp, shift=DOWN * 0.15), FadeIn(b_cp, shift=DOWN * 0.15), run_time=0.6)

        b_gnp = gel.make_band(0, 2, y_frac=0.38, opacity=0.95)
        b_cnp = gel.make_band(1, 2, y_frac=0.38, opacity=0.95)
        b_gpp = gel.make_band(0, 3, y_frac=0.38, opacity=0.95)
        b_cpp = gel.make_band(1, 3, y_frac=0.38, opacity=0.95)
        self.at("with protease")
        self.play(FadeIn(b_gnp), FadeIn(b_cnp), FadeIn(b_gpp), FadeIn(b_cpp), run_time=0.55)

        self.at("gold disappears")
        self.play(FadeOut(b_gpp), run_time=0.75)

        self.at("how might this")
        q = question_card("How might this protein sit?", y=-3.05, color=GOLD, size=32)
        self.play(FadeIn(q, shift=UP * 0.15), run_time=0.55)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "How might this protein sit?"
    CARD = {"y": -3.05, "size": 32}
    SECONDS = 4.5

    def backdrop(self):
        return _build_predict_backdrop()


# ------------------------------------------------------------------ s09_col_answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        sac = make_sac(center=(-3.35, -0.05, 0), radius=1.28, wall_w=0.24,
                       body_color=VIOLET, top_color=GOLD_TAG, bot_color=CYAN)
        cover = RoundedRectangle(corner_radius=0.22, width=3.15, height=3.15,
                                 fill_color="#1A202E", fill_opacity=0.98,
                                 stroke_color=GOLD, stroke_width=3.5).move_to([-3.35, -0.05, 0])
        qmark = T("?", size=72, color=GOLD, weight=BOLD).move_to(cover.get_center())
        gel = make_gel_strips(origin=(2.45, 0.08, 0),
                              lane_names=("pel", "liq", "no\nprot", "+\nprot"),
                              strip_w=3.55, strip_h=2.25, gap=0.45, title_tag=True)
        b_gp = gel.make_band(0, 0, y_frac=0.38, opacity=0.95)
        b_cp = gel.make_band(1, 0, y_frac=0.38, opacity=0.95)
        b_gnp = gel.make_band(0, 2, y_frac=0.38, opacity=0.95)
        b_cnp = gel.make_band(1, 2, y_frac=0.38, opacity=0.95)
        b_cpp = gel.make_band(1, 3, y_frac=0.38, opacity=0.95)
        self.add(sac, cover, qmark, gel, b_gp, b_cp, b_gnp, b_cnp, b_cpp)

        # Lift '?' cover to reveal spanning protein
        fits_lbl = T("fits the results", size=26, color=CTRL_GREEN, weight=BOLD).move_to([-3.35, -2.25, 0])
        self.play(
            FadeOut(qmark),
            cover.animate.shift(UP * 1.4).set_opacity(0.0),
            sac.animate.scale(1.08),
            FadeIn(fits_lbl),
            run_time=1.4,
        )
        self.play(sac.animate.scale(1 / 1.08), run_time=0.6)

        # Pulse pellet bands on "stayed with membranes"
        self.at("stayed with membranes")
        r_gp = SurroundingRectangle(b_gp, color=GOLD_TAG, stroke_width=3.5, buff=0.08)
        r_cp = SurroundingRectangle(b_cp, color=CYAN, stroke_width=3.5, buff=0.08)
        self.play(
            Create(r_gp), Create(r_cp),
            b_gp.animate.scale(1.25), b_cp.animate.scale(1.25),
            run_time=0.75,
        )
        self.play(
            FadeOut(r_gp), FadeOut(r_cp),
            b_gp.animate.scale(0.8), b_cp.animate.scale(0.8),
            run_time=0.75,
        )

        # Protease clips outer GOLD_TAG; empty '+ prot' gold lane pulses
        self.at("protease reached gold")
        sc = make_scissors(scale=0.56, color=CORAL).move_to(sac.protein.top_end.get_left() + LEFT * 0.45)
        empty_gold = RoundedRectangle(corner_radius=0.04, width=gel.lane_w, height=0.22,
                                      stroke_color=CORAL, stroke_width=3.0, fill_opacity=0).move_to(
            [gel.lane_xs[0][3], gel.oy + gel.strip_h / 2 - 0.38 * gel.strip_h, 0]
        )
        self.play(FadeIn(sc), run_time=0.4)
        self.play(make_snip_anim(sc, times=2))
        self.play(
            sac.protein.top_end.animate.shift(UP * 0.5 + LEFT * 0.7).set_opacity(0.0),
            Create(empty_gold),
            run_time=0.95,
        )

        # Highlight intact membrane around CYAN tag and its surviving band
        self.at("shielding cyan")
        shield_arc = Arc(radius=1.28, start_angle=0.15 * np.pi, angle=0.7 * np.pi,
                         arc_center=sac.sac_center, color=CYAN, stroke_width=5.0)
        surv_box = SurroundingRectangle(b_cpp, color=CYAN, stroke_width=3.5, buff=0.08)
        self.play(Create(shield_arc), Create(surv_box), FadeOut(sc), run_time=1.3)
        self.finish()


# ------------------------------------------------------------------ s10_grad_controls
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Hex hops College -> Graduate on "what could fool"
        self.at("what could fool")
        hop_badge(self, badge, 3)

        # --- Control 1: Detergent + protease ---
        sac1 = make_sac(center=(-2.7, -0.35, 0), radius=1.28, wall_w=0.26,
                        body_color=VIOLET, top_color=GOLD_TAG, bot_color=CYAN)
        ctrl_title = T("Control 1: detergent + protease", size=28, color=TEXT, weight=BOLD).move_to([1.2, 2.75, 0])
        strip1 = make_single_strip(center=(2.75, -0.35, 0), title="both tags", color=TEXT,
                                   lane_names=("+ det", "+ prot"), strip_w=2.7, strip_h=2.3)
        bg0 = strip1.make_band(0, y_frac=0.30, bcolor=GOLD_TAG)
        bc0 = strip1.make_band(0, y_frac=0.56, bcolor=CYAN)
        bg1 = strip1.make_band(1, y_frac=0.30, bcolor=GOLD_TAG)
        bc1 = strip1.make_band(1, y_frac=0.56, bcolor=CYAN)

        self.play(FadeIn(sac1), FadeIn(ctrl_title), FadeIn(strip1), FadeIn(bg0), FadeIn(bc0), run_time=0.7)

        # MAGENTA detergent breaks SLATE bilayer into detergent-lipid particles
        self.at("detergent")
        rng = np.random.default_rng(23)
        particles = VGroup()
        for ang in np.linspace(0, 2 * np.pi, 14, endpoint=False):
            p = sac1.sac_center + np.array([np.cos(ang), np.sin(ang), 0]) * 1.28
            d1 = Dot(p, radius=0.14, color=SLATE)
            d2 = Dot(p + np.array([rng.uniform(-0.14, 0.14), rng.uniform(-0.14, 0.14), 0]), radius=0.09, color=MAGENTA)
            particles.add(VGroup(d1, d2))
        det_lbl = T("detergent", size=24, color=MAGENTA, weight=BOLD).move_to([-2.7, -2.72, 0])
        self.play(
            FadeOut(sac1.lumen),
            FadeOut(sac1.wall),
            FadeIn(particles, scale=0.95),
            FadeIn(det_lbl),
            run_time=1.0,
        )
        # Scatter particles slightly so both ends of VIOLET protein are visibly exposed
        self.play(
            *[pt.animate.shift(
                (pt.get_center() - sac1.sac_center) * 0.42
            ) for pt in particles],
            run_time=1.15,
        )

        # Protease erases both tags -> expected
        self.at("protease should then")
        sc1 = make_scissors(scale=0.58, color=CORAL).move_to(sac1.protein.get_left() + LEFT * 0.55)
        self.play(FadeIn(sc1), FadeIn(bg1), FadeIn(bc1), run_time=0.35)
        self.play(make_snip_anim(sc1, times=2))
        exp1 = T("expected", size=26, color=CTRL_GREEN, weight=BOLD).move_to([2.75, -2.42, 0])
        exp1_box = SurroundingRectangle(strip1.box, color=CTRL_GREEN, stroke_width=3.5, buff=0.06)
        self.play(
            FadeOut(sac1.protein.top_end),
            FadeOut(sac1.protein.bot_end),
            FadeOut(bg1),
            FadeOut(bc1),
            Create(exp1_box),
            FadeIn(exp1),
            run_time=0.85,
        )

        # Failure case: CYAN survives inside red warning outline labeled "cutting unconfirmed"
        self.at("if cyan survives")
        warn_box = SurroundingRectangle(strip1.box, color=WARN_RED, stroke_width=4.0, buff=0.06)
        warn_lbl = T("cutting unconfirmed", size=26, color=WARN_RED, weight=BOLD).move_to([2.75, -2.42, 0])
        surv_warn = Circle(radius=0.30, stroke_color=WARN_RED, stroke_width=3.2).move_to(
            sac1.protein.bot_end.get_center()
        )
        self.play(
            Succession(FadeOut(exp1_box, run_time=0.22), FadeIn(warn_box, run_time=0.26)),
            swap(exp1, warn_lbl, run_time=0.55),
            FadeIn(bc1),
            FadeIn(sac1.protein.bot_end),
            Create(surv_warn),
            run_time=0.75,
        )

        # --- Control 2: Known cuttable lumen protein ---
        self.at("a known")
        ctrl2_title = T("Control 2: known lumen protein", size=28, color=TEXT, weight=BOLD).move_to([1.2, 2.75, 0])
        sac2 = make_sac(center=(-2.7, -0.35, 0), radius=1.28, wall_w=0.26, with_protein=False)
        green_prot = RoundedRectangle(corner_radius=0.18, width=0.58, height=0.86,
                                      fill_color=CTRL_GREEN, fill_opacity=0.92,
                                      stroke_color=TEXT, stroke_width=2.0).move_to(sac2.sac_center)
        strip2 = make_single_strip(center=(2.75, -0.35, 0), title="lumen control", color=CTRL_GREEN,
                                   lane_names=("no prot", "+ prot"), strip_w=2.7, strip_h=2.3)
        g_b0 = strip2.make_band(0, y_frac=0.42, bcolor=CTRL_GREEN)
        g_b1 = strip2.make_band(1, y_frac=0.42, bcolor=CTRL_GREEN)
        sc2 = make_scissors(scale=0.56, color=CORAL).move_to([-0.85, 0.55, 0])
        exp2_box = SurroundingRectangle(strip2.box, color=CTRL_GREEN, stroke_width=3.5, buff=0.06)
        exp2_lbl = T("expected", size=26, color=CTRL_GREEN, weight=BOLD).move_to([2.75, -2.42, 0])

        # Clean two-step clear then bring in Control 2 (no crossfade collisions!)
        self.play(
            FadeOut(particles), FadeOut(sac1.protein), FadeOut(sc1), FadeOut(det_lbl),
            FadeOut(strip1), FadeOut(bg0), FadeOut(bc0), FadeOut(bc1),
            FadeOut(warn_box), FadeOut(warn_lbl), FadeOut(surv_warn), FadeOut(ctrl_title),
            run_time=0.35,
        )
        self.play(
            FadeIn(ctrl2_title),
            FadeIn(sac2), FadeIn(green_prot), FadeIn(strip2),
            FadeIn(g_b0), FadeIn(g_b1), FadeIn(sc2),
            run_time=0.48,
        )
        self.play(Create(exp2_box), FadeIn(exp2_lbl), run_time=0.42)

        # Failure case: leaky sac with gap at 12 o'clock lets protease enter through the gap
        self.at("losing it")
        sac_gap = make_sac(center=(-2.7, -0.35, 0), radius=1.28, wall_w=0.26, with_protein=False, gap_angle=0.85)
        seal_box = SurroundingRectangle(strip2.box, color=WARN_RED, stroke_width=4.0, buff=0.06)
        seal_lbl = T("seal suspect", size=26, color=WARN_RED, weight=BOLD).move_to([2.75, -2.42, 0])
        gap_top = sac2.sac_center + UP * 1.88 + RIGHT * 0.08
        lumen_in = sac2.sac_center + UP * 0.25
        self.play(
            Succession(FadeOut(sac2.wall, run_time=0.18), FadeIn(sac_gap.wall, run_time=0.22)),
            Succession(FadeOut(exp2_box, run_time=0.18), FadeIn(seal_box, run_time=0.22)),
            swap(exp2_lbl, seal_lbl, run_time=0.5),
            sc2.animate.move_to(gap_top),
            run_time=0.65,
        )
        self.play(sc2.animate.move_to(lumen_in), run_time=0.48, rate_func=smooth)
        self.play(make_snip_anim(sc2, times=1))
        self.play(FadeOut(green_prot), FadeOut(g_b1), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ s11_grad_limits
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Carried sac on left + separate pale protein with ORANGE lipid tail on right
        sac = make_sac(center=(-3.2, -0.45, 0), radius=1.22, wall_w=0.24,
                       body_color=VIOLET, top_color=GOLD_TAG, bot_color=CYAN)
        self.add(sac)

        patch = make_bilayer_patch(width=5.2, y_center=-0.75, thickness=0.66, n_lipids=11, with_fluid=True)
        patch.shift(RIGHT * 2.55)
        # Pale protein resting outside upper face, anchored only by ORANGE lipid tail
        alt_prot = RoundedRectangle(corner_radius=0.22, width=1.1, height=0.58,
                                    fill_color=PALE, fill_opacity=0.92, stroke_color=TEXT, stroke_width=2.0).move_to(
            [2.55, 0.38, 0]
        )
        tail = VMobject(color=TAIL_ORANGE, stroke_width=6.0)
        tail.set_points_as_corners([
            [2.55, 0.09, 0],
            [2.43, -0.18, 0],
            [2.67, -0.42, 0],
            [2.55, -0.68, 0],
        ])
        alt_lbl = T("lipid-tethered", size=26, color=TAIL_ORANGE, weight=BOLD).next_to(alt_prot, UP, buff=0.24)
        alt_group = VGroup(patch, tail, alt_prot, alt_lbl)

        self.at("a greasy lipid tail")
        self.play(FadeIn(patch), FadeIn(alt_prot), Create(tail), FadeIn(alt_lbl), run_time=0.85)

        # Wash & spin repeat in small tube; tethered protein goes down with pellet
        self.at("keeping it")
        tube = make_tube(center=(2.55, -0.45, 0), w=2.0, h=3.1)
        mini_mem = VGroup(
            RoundedRectangle(corner_radius=0.05, width=1.15, height=0.20,
                             fill_color=SLATE, fill_opacity=0.9, stroke_width=0),
            Line([0, 0.1, 0], [0, 0.38, 0], color=TAIL_ORANGE, stroke_width=5),
            RoundedRectangle(corner_radius=0.08, width=0.46, height=0.24,
                             fill_color=PALE, fill_opacity=0.95, stroke_width=0).move_to([0, 0.50, 0]),
        ).move_to([2.55, 0.05, 0])
        pel_lbl = T("pellet", size=26, color=SLATE, weight=BOLD).move_to([4.55, -1.55, 0])
        self.play(FadeOut(alt_group), FadeIn(tube), FadeIn(mini_mem), run_time=0.55)
        self.play(mini_mem.animate.move_to([2.55, -1.48, 0]), FadeIn(pel_lbl), run_time=1.05)

        # Clear alternative and highlight original VIOLET spanning target
        self.at("if our controls pass")
        self.play(
            FadeOut(tube), FadeOut(mini_mem), FadeOut(pel_lbl),
            sac.animate.move_to([0.2, 0.25, 0]).scale(1.18),
            run_time=0.9,
        )
        hl = Circle(radius=sac.sac_radius * 1.18 + 0.26, stroke_color=CTRL_GREEN, stroke_width=4.0).move_to(
            sac.lumen.get_center()
        )
        sup_lbl = T("supported if controls pass", size=28, color=CTRL_GREEN, weight=BOLD).next_to(
            hl, DOWN, buff=0.28
        )
        self.play(Create(hl), FadeIn(sup_lbl), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ s12_grad_enabled
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        sac = make_sac(center=(-3.25, -0.45, 0), radius=1.28, wall_w=0.26,
                       body_color=VIOLET, top_color=GOLD_TAG, bot_color=CYAN)
        self.add(sac)

        # 1. Protein-sorting signals: strand with tiny address tag
        strand1 = Arc(radius=0.55, start_angle=-0.4, angle=2.2, color=VIOLET, stroke_width=6)
        addr_tag = RoundedRectangle(corner_radius=0.05, width=0.28, height=0.18,
                                    fill_color=GOLD_TAG, fill_opacity=0.95, stroke_width=0).move_to(
            strand1.get_end() + UP * 0.08
        )
        i1 = VGroup(strand1, addr_tag)
        l1 = T("sorting signals", size=24, color=TEXT).next_to(i1, RIGHT, buff=0.38)
        row1 = VGroup(i1, l1).move_to([2.4, 1.45, 0])

        # 2. Signal recognition particle: ribosome icon docking at bilayer + separate pale factor
        ribo = RoundedRectangle(corner_radius=0.22, width=0.68, height=0.46,
                                fill_color=SLATE, fill_opacity=0.85, stroke_color=TEXT, stroke_width=2.0)
        bil = Line([-0.45, -0.28, 0], [0.45, -0.28, 0], color=SLATE, stroke_width=6)
        srp_factor = Circle(radius=0.14, fill_color=PALE, fill_opacity=0.95, stroke_width=0).move_to([0.52, 0.14, 0])
        i2 = VGroup(ribo, bil, srp_factor)
        l2 = T("signal recognition particle", size=24, color=TEXT).next_to(i2, RIGHT, buff=0.28)
        row2 = VGroup(i2, l2).move_to([2.65, -0.35, 0]).align_to(row1, LEFT)

        # 3. Protein orientation: turning strand inside a membrane channel
        ch_l = Line([-0.24, -0.36, 0], [-0.24, 0.36, 0], color=SLATE, stroke_width=6)
        ch_r = Line([0.24, -0.36, 0], [0.24, 0.36, 0], color=SLATE, stroke_width=6)
        rot_strand = Line([0, -0.34, 0], [0, 0.34, 0], color=VIOLET, stroke_width=6)
        turn_arr = Arc(radius=0.46, start_angle=0.2, angle=1.9, color=CYAN, stroke_width=3.0).add_tip(tip_length=0.14)
        i3 = VGroup(ch_l, ch_r, rot_strand, turn_arr)
        l3 = T("protein orientation", size=24, color=TEXT).next_to(i3, RIGHT, buff=0.34)
        row3 = VGroup(i3, l3).move_to([2.4, -2.05, 0]).align_to(row1, LEFT)

        self.at("sorting signals")
        self.play(FadeIn(row1, shift=LEFT * 0.25), run_time=0.55)
        self.at("signal recognition")
        self.play(FadeIn(row2, shift=LEFT * 0.25), run_time=0.55)
        self.at("orient")
        self.play(FadeIn(row3, shift=LEFT * 0.25), Rotate(rot_strand, angle=np.pi / 4), run_time=0.65)
        self.wait(0.45)
        self.play(FadeOut(row1), FadeOut(row2), FadeOut(row3), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ s13_close
class S13Close(SpokenScene):
    def construct(self):
        # Corner badge grows into the full HopLadder at frame left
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
            run_time=0.75,
        )

        # Fill rung titles on exact cues specified in TASK.md
        r0 = lad.fill(0, "Wash loose proteins, trim exposed ends")
        r1 = lad.fill(1, "Alkaline washes and protease protection")
        r2 = lad.fill(2, "Gel bands suggest attachment and sides")
        r3 = lad.fill(3, "Controls check seals and wash limits")

        self.at("washes")
        self.play(FadeIn(r0, shift=RIGHT * 0.15), run_time=0.4)
        self.at("membrane")
        self.play(FadeIn(r1, shift=RIGHT * 0.15), run_time=0.4)
        self.at("and")
        self.play(FadeIn(r2, shift=RIGHT * 0.15), run_time=0.4)
        self.at("cuts")
        self.play(FadeIn(r3, shift=RIGHT * 0.15), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ s14_end
class S14End(EndCard):
    LINE = "Washes test membrane attachment,\nand controlled cuts help map which way proteins face."
