# ==============================================================================
# FILM: "In Vitro Kinase Assay, From Glowing Stamp to Controls"
#
# COLOUR MAP (one colour per concept, kept identical across every scene):
#   KINASE_COL      = "#58A6FF"  (BLUE)       One purified kinase enzyme / stamp
#   SUBSTRATE_COL   = "#3FB8C0"  (TEAL)       Target protein / substrate / blank card
#   PALE_TEAL       = "#9EDCE0"  (PALE TEAL)  Separate substrate loading signal band
#   PHOS_COL        = "#F5A623"  (AMBER)      Phosphate tag / labeled end bead / ink / signal
#   CROWD_COL       = "#8B949E"  (GRAY)       Other unknown enzymes inside the cell
#   SLATE_COL       = "#6E7681"  (SLATE)      Neutral ATP carrier block
#   SILVER_COL      = "#C9D1D9"  (SILVER)     Unlabeled phosphate beads on ATP
#   PHOSPHATASE_COL = "#B388FF"  (PURPLE)     Phosphatase enzyme (removes phosphate)
#   CHECK_COL       = "#56D364"  (GREEN)      Expected control result / Lane B winner
#   WARN_COL        = "#FF7B72"  (CORAL)      Unexpected / failed control warning (not in s11)
#   NEUTRAL_WHITE   = "#F0F4F8"  (WHITE)      Mutation marker, blocker glyph, cascade nodes
#   BADGE_GOLD      = "#D4A843"  (GOLD)       Level badge current rung & level name ONLY
#
# ONE WORLD CARRIED:
#   A crowded living cell (s00) gives up one BLUE kinase into a glass test tube (s02-s04).
#   The tube reaction loads into a vertical gel lane (s04), which fans out to uses (s05),
#   expands into two aligned Lane A / Lane B signal panels (s06-s09), splits into two
#   control tubes + lanes (s10), returns to a split comparison with the original cell (s11),
#   shrinks beside enabled discoveries (s12), and closes beside the full HopLadder (s13).
#
# SCENE-BY-SCENE MOTION (what changes & what it is computed from):
#   s00_g7_hook       Dozens of GRAY enzymes drift continuously inside the cell around one
#                     TEAL substrate; an AMBER tag emerges from the crowd and settles onto
#                     the substrate; a '?' chip pops over the enzyme crowd.
#   s01_title         Standard TitleCard (silent, 2.0 s).
#   s02_g7_analogy    Cell shrinks left as one BLUE kinase glides out into a glass test tube;
#                     tube transforms into BLUE stamp + AMBER ink pad + blank TEAL card;
#                     stamp dips in pad, presses card, and AMBER glow blooms only after press.
#   s03_hs_ingredients Hex hops Grade 7 -> High school. Stamp transforms back into the test
#                     tube; kinase, substrate, and drifting ATP tokens (SLATE + 3 SILVER
#                     beads) enter; solid AMBER dot clips onto the end bead only.
#   s04_hs_transfer   Substrate docks into kinase cleft; AMBER-marked end bead transfers
#                     to substrate while SLATE+2 SILVER carrier drifts away. Mix loads into
#                     a vertical gel lane; current runs bands down at computed speeds (free
#                     ATP fastest, substrate mid, kinase slowest) until power cuts; AMBER
#                     signal lights only on the substrate band.
#   s05_hs_uses       Substrate band feeds three small labeled objects sliding in on each
#                     clause: mini gel lane, mutant kinase tube, multi-well plate + blocker.
#   s06_col_readout   Hex hops High school -> College. Two substrate stacks show more copies
#                     = brighter AMBER band. Stacks clear into aligned phosphate/substrate
#                     panels for Lanes A & B. Formula builds, and a computed linear line
#                     y = x draws through the origin then fades.
#   s07_col_predict   Aligned Lane A (8 / 4) and Lane B (6 / 2) bands and numbers build as
#                     spoken; formula stays; question card rises at bottom.
#   s08_pause         PredictPause (silent, 4.5 s): holds panels, numbers, formula, question.
#   s09_col_answer    Computed ratios (8/4=2, 6/2=3) build beside panels; GREEN ring highlights
#                     Lane B; Lane A's bright phosphate band and thick '4' substrate band
#                     pulse together to reveal the loading illusion.
#   s10_grad_controls Hex hops College -> Graduate. Two control tubes + lanes build side by
#                     side: inactivated kinase (expected dark + check, then dashed CORAL
#                     warning band + '?') and active kinase + known substrate (expected
#                     lit + check, then dashed CORAL dark warning + '?').
#   s11_grad_limits   Split view: tube freely tags substrate on left; cell on right shows
#                     compartment walls separating kinase and substrate, then transitions to
#                     shared compartment where a PURPLE phosphatase removes the AMBER tag;
#                     '?' chip bridges tube and cell.
#   s12_grad_enabled  Test tube shrinks left and feeds three small objects on each clause:
#                     receptor tyrosine kinase on membrane, 3-node cascade with travelling
#                     outline pulse, blocker docking into kinase pocket.
#   s13_close         Corner badge grows into full HopLadder at left (here=Graduate) while
#                     test tube gently runs beside it; rung lines fill bottom-to-top on cues.
#   s14_end           Standard EndCard (silent, 3.5 s).
# ==============================================================================

import numpy as np
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ colour map
KINASE_COL      = "#58A6FF"   # BLUE: purified kinase enzyme / stamp
SUBSTRATE_COL   = "#3FB8C0"   # TEAL: target protein / substrate / blank card
PALE_TEAL       = "#9EDCE0"   # PALE TEAL: separate substrate signal band
PHOS_COL        = "#F5A623"   # AMBER: phosphate tag / labeled end bead / ink / signal
CROWD_COL       = "#8B949E"   # GRAY: unknown candidate enzymes in the cell
SLATE_COL       = "#6E7681"   # SLATE: neutral ATP carrier block
SILVER_COL      = "#C9D1D9"   # SILVER: unlabeled phosphate beads
PHOSPHATASE_COL = "#B388FF"   # PURPLE: phosphatase enzyme
CHECK_COL       = "#56D364"   # GREEN: expected control result / Lane B winner
WARN_COL        = "#FF7B72"   # CORAL: unexpected/failed control warning
NEUTRAL_WHITE   = "#F0F4F8"   # WHITE: mutation marker, blocker glyph, cascade nodes
BADGE_GOLD      = GOLD        # GOLD: level badge current rung & level name

LEVELS = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ level badge
def level_badge(level_index):
    """Consistent corner hop-ladder badge inside x -6.3..-3.6, y 1.7..3.5.
    Four rungs, simplest at BOTTOM; current rung laid in GOLD; Hex standing on it;
    level name in GOLD, bold, size 32 (width-capped only if needed)."""
    x = -6.0
    half = 0.22
    ys = [2.04, 2.40, 2.76, 3.12]
    rails = VGroup(
        Line([x - half, ys[0] - 0.14, 0], [x - half, ys[-1] + 0.30, 0], color=TEXT, stroke_width=3.5),
        Line([x + half, ys[0] - 0.14, 0], [x + half, ys[-1] + 0.30, 0], color=TEXT, stroke_width=3.5),
    )
    rungs = VGroup(*[
        Line([x - half, y, 0], [x + half, y, 0], color=TEXT, stroke_width=4.5)
        for y in ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold_rung = Line([x - half * 0.85, ys[level_index], 0],
                     [x + half * 0.85, ys[level_index], 0],
                     color=BADGE_GOLD, stroke_width=5.5)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.42)
    hx.move_to([x, ys[level_index] + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    name = T(LEVELS[level_index], size=32, color=BADGE_GOLD, weight=BOLD)
    if name.width > 1.95:
        name.scale(1.95 / name.width)
    name.move_to([x + half + 0.18, ys[level_index] + 0.02, 0], aligned_edge=LEFT)
    # Keep level name comfortably inside y 1.75..3.45
    if name.get_top()[1] > 3.42:
        name.shift(DOWN * (name.get_top()[1] - 3.42))

    badge = VGroup(rails, rungs, gold_rung, hx, name)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold_rung = gold_rung
    badge.hex = hx
    badge.label = name
    badge.ys = ys
    badge.lx = x
    badge.half = half
    badge.level_index = level_index
    return badge


def hop_badge(scene, badge, to_index):
    """Arc Hex up one rung, slide gold rung, replace level name cleanly, and pulse badge once."""
    y_to = badge.ys[to_index]
    new_name = T(LEVELS[to_index], size=32, color=BADGE_GOLD, weight=BOLD)
    if new_name.width > 1.95:
        new_name.scale(1.95 / new_name.width)
    new_name.move_to([badge.lx + badge.half + 0.18, y_to + 0.02, 0], aligned_edge=LEFT)
    if new_name.get_top()[1] > 3.42:
        new_name.shift(DOWN * (new_name.get_top()[1] - 3.42))

    old_name = badge.label
    badge.remove(old_name)
    target_hex = np.array([badge.lx, y_to + badge.hex.height / 2 + 0.03, 0])
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold_rung.animate.move_to([badge.lx, y_to, 0]),
        FadeOut(old_name, run_time=0.25),
        run_time=0.6,
    )
    scene.remove(old_name)
    scene.play(FadeIn(new_name, run_time=0.25))
    badge.label = new_name
    badge.level_index = to_index
    badge.add(new_name)
    center = badge.get_center().copy()
    scene.play(
        badge.animate.scale(1.18, about_point=center),
        rate_func=there_and_back,
        run_time=0.35,
    )


# ------------------------------------------------------------------ reusable shapes
def make_cell_outline(radius=2.85, center=(0, -0.1, 0), stroke_width=4.0, fill_opacity=0.07):
    """Schematic circular/oval cell cross-section with subtle double membrane."""
    c = np.array(center, dtype=float)
    outer = Ellipse(width=radius * 2.35, height=radius * 1.92,
                    stroke_color=CROWD_COL, stroke_width=stroke_width,
                    fill_color=CROWD_COL, fill_opacity=fill_opacity).move_to(c)
    inner = Ellipse(width=radius * 2.27, height=radius * 1.84,
                    stroke_color=CROWD_COL, stroke_width=1.6, stroke_opacity=0.45,
                    fill_opacity=0).move_to(c)
    return VGroup(outer, inner)


def make_kinase(scale=1.0, color=KINASE_COL, active=True, fill_opacity=0.88):
    """Schematic two-lobed C-shaped kinase with active cleft facing RIGHT."""
    # Vertices trace a chunky C shape around origin; cleft opens right at y in [-0.26, 0.26]
    pts = [
        (-0.55, 0.62), (0.35, 0.62), (0.62, 0.42), (0.58, 0.22),
        (0.05, 0.22), (-0.08, 0.08), (-0.08, -0.08), (0.05, -0.22),
        (0.58, -0.22), (0.62, -0.42), (0.35, -0.62), (-0.55, -0.62),
        (-0.78, -0.32), (-0.78, 0.32),
    ]
    body = Polygon(*[[x, y, 0] for x, y in pts],
                   color=color, stroke_width=3,
                   fill_color=color, fill_opacity=fill_opacity if active else 0.32)
    body.round_corners(radius=0.11)
    g = VGroup(body)
    if not active:
        # Clear notch wedge across the cleft showing inactivation
        notch1 = Line([-0.02, 0.36, 0], [0.46, -0.36, 0], color=BG, stroke_width=7)
        notch2 = Line([-0.02, -0.36, 0], [0.46, 0.36, 0], color=BG, stroke_width=7)
        notch1.layout_ok = True
        notch2.layout_ok = True
        g.add(notch1, notch2)
    g.scale(scale)
    return g


def make_substrate(width=1.45, height=0.42, color=SUBSTRATE_COL, known=False, fill_opacity=0.88):
    """Schematic target protein bar (substrate); known=True has distinct notched tabs."""
    if not known:
        bar = RoundedRectangle(corner_radius=height * 0.42, width=width, height=height,
                               stroke_color=color, stroke_width=2.8,
                               fill_color=color, fill_opacity=fill_opacity)
        return VGroup(bar)
    # Differently shaped known substrate with two rounded shoulders
    hw, hh = width / 2, height / 2
    pts = [
        (-hw, -hh), (hw, -hh), (hw, hh * 0.45),
        (hw * 0.42, hh * 0.45), (hw * 0.32, hh * 1.45),
        (-hw * 0.32, hh * 1.45), (-hw * 0.42, hh * 0.45), (-hw, hh * 0.45),
    ]
    bar = Polygon(*[[x, y, 0] for x, y in pts],
                  stroke_color=color, stroke_width=2.8,
                  fill_color=color, fill_opacity=fill_opacity)
    bar.round_corners(radius=0.08)
    return VGroup(bar)


def make_phosphate_tag(radius=0.14, color=PHOS_COL, glowing=False):
    """Small solid AMBER phosphate dot; optional outer glow ring only for detection."""
    dot = Circle(radius=radius, color=color, stroke_width=2.2,
                 fill_color=color, fill_opacity=1.0)
    if glowing:
        h1 = Circle(radius=radius * 1.55, stroke_width=0, fill_color=color, fill_opacity=0.35)
        h2 = Circle(radius=radius * 2.15, stroke_width=0, fill_color=color, fill_opacity=0.14)
        h1.layout_ok = True
        h2.layout_ok = True
        return VGroup(h2, h1, dot)
    return VGroup(dot)


def make_atp(scale=1.0, labeled=False, three_beads=True):
    """ATP schematic: plain SLATE carrier block + chain of 3 (or 2) SILVER beads.
    When labeled=True, the end bead carries a small solid AMBER dot (no glow)."""
    carrier = RoundedRectangle(corner_radius=0.09, width=0.56, height=0.34,
                               stroke_color=SLATE_COL, stroke_width=2.4,
                               fill_color=SLATE_COL, fill_opacity=0.92)
    beads = VGroup()
    stems = VGroup()
    n = 3 if three_beads else 2
    prev = carrier.get_right()
    for i in range(n):
        cx = carrier.get_right()[0] + 0.19 + i * 0.27
        b = Circle(radius=0.095, stroke_color=TEXT, stroke_width=1.6,
                   fill_color=SILVER_COL, fill_opacity=0.96).move_to([cx, 0, 0])
        st = Line(prev, b.get_left(), color=SILVER_COL, stroke_width=3.2)
        stems.add(st)
        beads.add(b)
        prev = b.get_right()
    g = VGroup(stems, carrier, beads)
    g.carrier = carrier
    g.beads = beads
    g.stems = stems
    g.label_dot = None
    if labeled and three_beads:
        dot = Circle(radius=0.058, stroke_width=0, fill_color=PHOS_COL, fill_opacity=1.0)
        dot.move_to(beads[-1].get_center())
        g.add(dot)
        g.label_dot = dot
    g.scale(scale)
    return g


def make_test_tube(width=2.7, height=4.15, center=(0, -0.25, 0), liquid_frac=0.68):
    """Clean schematic glass test tube with rounded bottom, rim lip, and liquid surface."""
    c = np.array(center, dtype=float)
    hw = width / 2
    y_top = c[1] + height / 2
    y_bot = c[1] - height / 2
    r = hw
    angs = np.linspace(PI, TAU, 36)
    arc_pts = [[c[0] + r * np.cos(a), y_bot + r + r * np.sin(a), 0] for a in angs]
    glass = VMobject(stroke_color=TEXT, stroke_width=3.4, fill_color=TEXT, fill_opacity=0.04)
    glass.set_points_as_corners([[c[0] - hw, y_top, 0], *arc_pts, [c[0] + hw, y_top, 0]])
    rim = RoundedRectangle(corner_radius=0.06, width=width + 0.34, height=0.14,
                           stroke_color=TEXT, stroke_width=3.0,
                           fill_color=BG, fill_opacity=0.95).move_to([c[0], y_top + 0.04, 0])

    # Liquid fill
    l_top = y_bot + height * liquid_frac
    ri = r - 0.07
    l_arc = [[c[0] + ri * np.cos(a), y_bot + r + ri * np.sin(a), 0] for a in angs]
    liq = Polygon([c[0] - hw + 0.07, l_top, 0], *l_arc, [c[0] + hw - 0.07, l_top, 0],
                  stroke_width=0, fill_color=KINASE_COL, fill_opacity=0.10)
    meniscus = Line([c[0] - hw + 0.08, l_top, 0], [c[0] + hw - 0.08, l_top, 0],
                    color=SUBSTRATE_COL, stroke_width=2.2, stroke_opacity=0.65)
    liq.layout_ok = True
    meniscus.layout_ok = True
    g = VGroup(liq, meniscus, glass, rim)
    g.liquid_top = l_top
    g.inner_center = np.array([c[0], (y_bot + l_top) / 2, 0])
    g.bounds = (c[0] - hw + 0.25, c[0] + hw - 0.25, y_bot + 0.45, l_top - 0.25)
    return g


def make_crowd(n=30, seed=7, rx=2.55, ry=1.95, center=(0, -0.1, 0)):
    """Dozens of drifting GRAY candidate enzyme shapes inside the cell (deterministic RNG)."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    crowd = VGroup()
    for i in range(n):
        ang = rng.uniform(0, TAU)
        dist = np.sqrt(rng.uniform(0.18, 0.88))
        pos = c + np.array([np.cos(ang) * rx * dist, np.sin(ang) * ry * dist, 0])
        kind = i % 3
        if kind == 0:
            m = make_kinase(scale=rng.uniform(0.28, 0.42), color=CROWD_COL, active=True,
                            fill_opacity=rng.uniform(0.28, 0.55))
            m.rotate(rng.uniform(0, TAU))
        elif kind == 1:
            m = RoundedRectangle(corner_radius=0.12, width=rng.uniform(0.38, 0.62),
                                 height=rng.uniform(0.24, 0.40),
                                 stroke_color=CROWD_COL, stroke_width=2.0,
                                 fill_color=CROWD_COL, fill_opacity=rng.uniform(0.26, 0.52))
            m.rotate(rng.uniform(0, TAU))
        else:
            m = Circle(radius=rng.uniform(0.14, 0.24), stroke_color=CROWD_COL, stroke_width=2.0,
                       fill_color=CROWD_COL, fill_opacity=rng.uniform(0.26, 0.52))
        m.move_to(pos)
        m._vel = np.array([rng.uniform(-0.22, 0.22), rng.uniform(-0.18, 0.18), 0.0])
        m.layout_ok = True
        crowd.add(m)

    def drift(group, dt, c=c, rx=rx * 0.92, ry=ry * 0.92):
        for mob in group:
            p = mob.get_center() + mob._vel * dt
            dx, dy = (p[0] - c[0]) / rx, (p[1] - c[1]) / ry
            if dx * dx + dy * dy > 1.0:
                # Reflect smoothly back toward cell interior
                nrm = np.array([dx, dy, 0.0])
                nrm /= max(np.linalg.norm(nrm), 1e-6)
                mob._vel -= 2.0 * np.dot(mob._vel, nrm) * nrm
                p = mob.get_center() + mob._vel * dt
            mob.move_to(p)

    crowd.add_updater(drift)
    return crowd


def make_gel_slab(center=(3.2, -0.2, 0), width=1.9, height=4.4, label="gel"):
    """Vertical gel lane slab with loading well at the top."""
    c = np.array(center, dtype=float)
    slab = RoundedRectangle(corner_radius=0.10, width=width, height=height,
                            stroke_color=TEXT, stroke_width=2.8,
                            fill_color=SLATE_COL, fill_opacity=0.14).move_to(c)
    well = Rectangle(width=width * 0.72, height=0.22, stroke_color=TEXT, stroke_width=2.2,
                     fill_color=BG, fill_opacity=0.95).move_to([c[0], c[1] + height / 2 - 0.18, 0])
    lbl = T(label, size=28, color=TEXT, weight=BOLD).next_to(slab, UP, buff=0.18)
    g = VGroup(slab, well, lbl)
    g.slab = slab
    g.well = well
    g.label = lbl
    g.top_y = well.get_bottom()[1] - 0.10
    g.bot_y = slab.get_bottom()[1] + 0.25
    return g


def make_two_panels(origin=(-1.6, -0.1, 0), show_numbers=False):
    """Two aligned College readout panels (Lane A and Lane B).
    Top panel: 'phosphate signal' (AMBER bands, 8 vs 6).
    Bottom panel: 'substrate signal' (PALE TEAL bands, 4 vs 2)."""
    ox, oy = origin[0], origin[1]
    pw, ph = 4.65, 1.50
    gap_y = 0.82
    y_top_c = oy + ph / 2 + gap_y / 2
    y_bot_c = oy - ph / 2 - gap_y / 2

    lane_ax = ox - 1.12
    lane_bx = ox + 1.12

    top_box = RoundedRectangle(corner_radius=0.14, width=pw, height=ph,
                               stroke_color=PHOS_COL, stroke_width=2.6,
                               fill_color=BG, fill_opacity=0.92).move_to([ox, y_top_c, 0])
    bot_box = RoundedRectangle(corner_radius=0.14, width=pw, height=ph,
                               stroke_color=PALE_TEAL, stroke_width=2.6,
                               fill_color=BG, fill_opacity=0.92).move_to([ox, y_bot_c, 0])

    top_lbl = T("phosphate signal", size=28, color=PHOS_COL, weight=BOLD).next_to(top_box, UP, buff=0.16)
    bot_lbl = T("substrate signal", size=28, color=PALE_TEAL, weight=BOLD).next_to(bot_box, UP, buff=0.18)

    hdr_a = T("Lane A", size=28, color=TEXT, weight=BOLD).move_to([lane_ax, top_lbl.get_top()[1] + 0.36, 0])
    hdr_b = T("Lane B", size=28, color=TEXT, weight=BOLD).move_to([lane_bx, top_lbl.get_top()[1] + 0.36, 0])

    # Phosphate bands: Lane A brighter (signal 8), Lane B dimmer (signal 6)
    pa_glow = RoundedRectangle(corner_radius=0.18, width=1.48, height=0.62,
                               stroke_width=0, fill_color=PHOS_COL, fill_opacity=0.28).move_to([lane_ax, y_top_c, 0])
    pa_band = RoundedRectangle(corner_radius=0.10, width=1.22, height=0.38,
                               stroke_color=PHOS_COL, stroke_width=2.0,
                               fill_color=PHOS_COL, fill_opacity=0.98).move_to([lane_ax, y_top_c, 0])
    pa_glow.layout_ok = True

    pb_glow = RoundedRectangle(corner_radius=0.18, width=1.42, height=0.52,
                               stroke_width=0, fill_color=PHOS_COL, fill_opacity=0.14).move_to([lane_bx, y_top_c, 0])
    pb_band = RoundedRectangle(corner_radius=0.10, width=1.22, height=0.34,
                               stroke_color=PHOS_COL, stroke_width=1.8,
                               fill_color=PHOS_COL, fill_opacity=0.64).move_to([lane_bx, y_top_c, 0])
    pb_glow.layout_ok = True

    # Substrate bands: Lane A thick (signal 4), Lane B thinner (signal 2)
    sa_band = RoundedRectangle(corner_radius=0.10, width=1.22, height=0.56,
                               stroke_color=PALE_TEAL, stroke_width=2.0,
                               fill_color=PALE_TEAL, fill_opacity=0.92).move_to([lane_ax, y_bot_c, 0])
    sb_band = RoundedRectangle(corner_radius=0.10, width=1.22, height=0.28,
                               stroke_color=PALE_TEAL, stroke_width=2.0,
                               fill_color=PALE_TEAL, fill_opacity=0.80).move_to([lane_bx, y_bot_c, 0])

    # Numbers beside each band (inside box, clear of band)
    n_pa = M("8", size=30, color=PHOS_COL).next_to(pa_band, RIGHT, buff=0.12)
    n_pb = M("6", size=30, color=PHOS_COL).next_to(pb_band, RIGHT, buff=0.12)
    n_sa = M("4", size=30, color=PALE_TEAL).next_to(sa_band, RIGHT, buff=0.12)
    n_sb = M("2", size=30, color=PALE_TEAL).next_to(sb_band, RIGHT, buff=0.12)

    units = T("arbitrary signal units", size=22, color=TEXT).next_to(bot_box, DOWN, buff=0.18)

    g = VGroup(top_box, bot_box, top_lbl, bot_lbl, hdr_a, hdr_b,
               pa_glow, pa_band, pb_glow, pb_band, sa_band, sb_band, units)
    if show_numbers:
        g.add(n_pa, n_pb, n_sa, n_sb)

    g.top_box, g.bot_box = top_box, bot_box
    g.top_lbl, g.bot_lbl = top_lbl, bot_lbl
    g.hdr_a, g.hdr_b = hdr_a, hdr_b
    g.pa_glow, g.pa_band = pa_glow, pa_band
    g.pb_glow, g.pb_band = pb_glow, pb_band
    g.sa_band, g.sb_band = sa_band, sb_band
    g.n_pa, g.n_pb, g.n_sa, g.n_sb = n_pa, n_pb, n_sa, n_sb
    g.lane_ax, g.lane_bx = lane_ax, lane_bx
    g.units = units
    return g


def make_formula_box(center=(3.75, 0.25, 0)):
    """Fraction display: phosphate signal ÷ substrate signal."""
    num = T("phosphate signal", size=28, color=PHOS_COL, weight=BOLD)
    bar = Line(LEFT * 1.85, RIGHT * 1.85, color=TEXT, stroke_width=3.5)
    den = T("substrate signal", size=28, color=PALE_TEAL, weight=BOLD)
    g = VGroup(num, bar, den).arrange(DOWN, buff=0.18).move_to(center)
    return g


# ==============================================================================
# SCENES
# ==============================================================================

class S00G7Hook(SpokenScene):
    def construct(self):
        cell_c = np.array([0.0, -0.05, 0.0])
        cell = make_cell_outline(radius=2.92, center=cell_c)
        crowd = make_crowd(n=30, seed=7, rx=2.55, ry=1.98, center=cell_c)

        # One TEAL target protein near center
        sub = make_substrate(width=1.55, height=0.46, color=SUBSTRATE_COL).move_to(cell_c)
        sub_lbl = T("protein", size=28, color=SUBSTRATE_COL, weight=BOLD).next_to(sub, DOWN, buff=0.18)

        # Keep crowd shapes visually clear of the center protein label
        self.add(cell, crowd, sub, sub_lbl, scope_tag("schematic"))

        # On 'chemical tags', an AMBER tag emerges from behind the crowd and settles onto substrate
        self.at("chemical tags")
        tag = make_phosphate_tag(radius=0.16, color=PHOS_COL)
        tag.move_to(cell_c + np.array([-2.2, 1.1, 0]))
        tag_lbl = T("tag", size=26, color=PHOS_COL, weight=BOLD)
        self.play(FadeIn(tag), run_time=0.25)
        self.play(
            tag.animate(path_arc=-0.45).move_to(sub.get_top() + UP * 0.17),
            run_time=1.0,
            rate_func=smooth,
        )
        tag_lbl.next_to(tag, UP, buff=0.10)
        self.play(FadeIn(tag_lbl), run_time=0.25)

        # On 'which enzyme', a '?' chip pops over the crowd
        self.at("which enzyme")
        q_chip = chip("?", color=PHOS_COL, size=40, pad=0.22, fill_opacity=0.22)
        q_chip.move_to(cell_c + np.array([2.15, 1.45, 0]))
        self.play(GrowFromCenter(q_chip), run_time=0.45)

        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "In Vitro Kinase Assay, From Glowing Stamp to Controls"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge)

        # Start with the carried living cell centered
        cell_c = np.array([0.0, -0.1, 0.0])
        cell = make_cell_outline(radius=2.55, center=cell_c)
        crowd = make_crowd(n=24, seed=11, rx=2.2, ry=1.7, center=cell_c)
        kin = make_kinase(scale=0.82, color=KINASE_COL).move_to(cell_c + RIGHT * 0.35)
        self.add(cell, crowd, kin, scope_tag("schematic"))

        # Slide cell left & shrink while one BLUE enzyme glides into a clean glass test tube
        # Clear crowd's initial drift updater and group cell+crowd so shapes stay strictly inside
        crowd.clear_updaters()
        cell_group = VGroup(cell, crowd)

        tube = make_test_tube(width=2.55, height=3.95, center=(1.05, -0.35, 0))
        vitro_lbl = T("in vitro = outside the cell", size=28, color=TEXT, weight=BOLD)
        vitro_lbl.next_to(tube, RIGHT, buff=0.42).shift(UP * 0.85)
        if vitro_lbl.get_right()[0] > 6.2:
            vitro_lbl.move_to([1.05, 2.15, 0])

        self.play(
            cell_group.animate.scale(0.55).move_to([-3.8, -0.4, 0]),
            FadeIn(tube),
            kin.animate(path_arc=-0.35).move_to(tube.inner_center + LEFT * 0.25),
            run_time=1.35,
        )
        # Re-attach gentle drift updater bounded strictly inside the shrunk cell
        shrunk_c = cell.get_center().copy()
        rx_s = (2.55 * 2.27 / 2) * 0.55 * 0.78
        ry_s = (2.55 * 1.84 / 2) * 0.55 * 0.78
        for mob in crowd:
            mob._vel = mob._vel * 0.55
            p = mob.get_center()
            dx, dy = (p[0] - shrunk_c[0]) / rx_s, (p[1] - shrunk_c[1]) / ry_s
            d = np.hypot(dx, dy)
            if d > 0.95:
                mob.move_to([shrunk_c[0] + (dx / d) * 0.92 * rx_s,
                             shrunk_c[1] + (dy / d) * 0.92 * ry_s, 0])

        def drift_shrunk(group, dt, c=shrunk_c, rx=rx_s, ry=ry_s):
            for mob in group:
                p = mob.get_center() + mob._vel * dt
                dx, dy = (p[0] - c[0]) / rx, (p[1] - c[1]) / ry
                if dx * dx + dy * dy > 1.0:
                    nrm = np.array([dx, dy, 0.0])
                    nrm /= max(np.linalg.norm(nrm), 1e-6)
                    mob._vel -= 2.0 * np.dot(mob._vel, nrm) * nrm
                    d = np.hypot(dx, dy)
                    p = np.array([c[0] + (dx / d) * 0.98 * rx,
                                  c[1] + (dy / d) * 0.98 * ry, 0.0])
                mob.move_to(p)

        crowd.add_updater(drift_shrunk)
        self.play(FadeIn(vitro_lbl, shift=UP * 0.1), run_time=0.4)

        # On 'A kinase', label 'kinase' sits cleanly below the tube; 'phosphate' cleanly right of the tube
        self.at("a kinase")
        k_lbl = T("kinase", size=28, color=KINASE_COL, weight=BOLD).next_to(tube, DOWN, buff=0.22)
        p_tag = make_phosphate_tag(radius=0.16, color=PHOS_COL).move_to(kin.get_right() + RIGHT * 0.45 + UP * 0.15)
        p_lbl = T("phosphate", size=26, color=PHOS_COL, weight=BOLD).move_to([3.55, -0.15, 0])
        p_arr = Arrow(p_lbl.get_left() + LEFT * 0.08, p_tag.get_right() + RIGHT * 0.10,
                      color=PHOS_COL, stroke_width=2.8, buff=0.05)
        self.play(FadeIn(k_lbl), FadeIn(p_tag), FadeIn(p_lbl), Create(p_arr), run_time=0.55)

        # On 'lone stamp', cell fades completely and tube transforms into stamp + ink pad + blank card
        self.at("lone stamp")
        crowd.clear_updaters()

        # Build stamp (BLUE), ink pad (AMBER), blank card (TEAL-bordered)
        handle = RoundedRectangle(corner_radius=0.16, width=0.52, height=1.25,
                                  stroke_color=KINASE_COL, stroke_width=2.8,
                                  fill_color=KINASE_COL, fill_opacity=0.88)
        base = RoundedRectangle(corner_radius=0.08, width=1.45, height=0.38,
                                stroke_color=KINASE_COL, stroke_width=2.8,
                                fill_color=KINASE_COL, fill_opacity=0.95).next_to(handle, DOWN, buff=0.0)
        stamp = VGroup(handle, base).move_to([-2.3, 0.85, 0])
        stamp_lbl = T("stamp", size=28, color=KINASE_COL, weight=BOLD).next_to(stamp, LEFT, buff=0.35)

        pad = RoundedRectangle(corner_radius=0.12, width=1.95, height=0.42,
                               stroke_color=PHOS_COL, stroke_width=3.0,
                               fill_color=PHOS_COL, fill_opacity=0.82).move_to([-2.3, -1.65, 0])
        pad_lbl = T("glowing ink", size=28, color=PHOS_COL, weight=BOLD).next_to(pad, DOWN, buff=0.20)

        card = RoundedRectangle(corner_radius=0.14, width=2.45, height=1.55,
                                stroke_color=SUBSTRATE_COL, stroke_width=4.0,
                                fill_color=BG, fill_opacity=0.96).move_to([2.45, -1.10, 0])
        card_lbl = T("blank card", size=28, color=SUBSTRATE_COL, weight=BOLD).next_to(card, DOWN, buff=0.22)

        self.play(
            FadeOut(cell), FadeOut(crowd), FadeOut(vitro_lbl),
            FadeOut(k_lbl), FadeOut(p_tag), FadeOut(p_lbl), FadeOut(p_arr),
            ReplacementTransform(tube, card),
            ReplacementTransform(kin, stamp),
            FadeIn(pad), FadeIn(stamp_lbl), FadeIn(pad_lbl), FadeIn(card_lbl),
            run_time=1.0,
        )

        # Stamp dips into ink pad, lifts, travels across and presses the card
        self.play(stamp.animate.move_to([-2.3, -0.68, 0]), run_time=0.55)
        # Ink coats bottom of stamp
        ink_tip = Rectangle(width=1.35, height=0.12, stroke_width=0,
                            fill_color=PHOS_COL, fill_opacity=1.0).move_to(stamp[1].get_bottom() + UP * 0.04)
        stamp.add(ink_tip)
        self.play(stamp.animate.move_to([2.45, 0.95, 0]), run_time=0.75)
        self.play(stamp.animate.move_to([2.45, -0.02, 0]), run_time=0.42)
        self.play(stamp.animate.move_to([2.45, 1.15, 0]), run_time=0.45)

        # ONLY after the press, on 'If the card glows', AMBER glow blooms on card
        self.at("if the card glows")
        glow_halo = RoundedRectangle(corner_radius=0.22, width=2.75, height=1.85,
                                     stroke_width=0, fill_color=PHOS_COL, fill_opacity=0.28).move_to(card)
        glow_mark = RoundedRectangle(corner_radius=0.12, width=1.45, height=0.72,
                                     stroke_color=PHOS_COL, stroke_width=3.0,
                                     fill_color=PHOS_COL, fill_opacity=0.88).move_to(card)
        glow_halo.layout_ok = True
        glow_mark.layout_ok = True
        marked_lbl = T("marked!", size=30, color=PHOS_COL, weight=BOLD).next_to(card, RIGHT, buff=0.35)
        self.play(FadeIn(glow_halo), FadeIn(glow_mark), FadeIn(marked_lbl), run_time=0.55)

        self.finish()


class S03HsIngredients(SpokenScene):
    def construct(self):
        # Start on Grade 7 so Hex hops up to High school on "what goes in"
        badge = level_badge(0)
        self.add(badge, scope_tag("schematic"))

        # Stamp icon carried briefly, transforming into the test tube at center
        handle = RoundedRectangle(corner_radius=0.16, width=0.52, height=1.15,
                                  stroke_color=KINASE_COL, stroke_width=2.8,
                                  fill_color=KINASE_COL, fill_opacity=0.88)
        base = RoundedRectangle(corner_radius=0.08, width=1.4, height=0.36,
                                stroke_color=KINASE_COL, stroke_width=2.8,
                                fill_color=KINASE_COL, fill_opacity=0.95).next_to(handle, DOWN, buff=0)
        stamp = VGroup(handle, base).move_to([0.0, -0.1, 0])
        self.add(stamp)

        self.at("what goes in")
        hop_badge(self, badge, 1)

        tube = make_test_tube(width=3.3, height=4.4, center=(0.0, -0.25, 0), liquid_frac=0.72)
        self.play(
            FadeOut(stamp, scale=0.85),
            FadeIn(tube, scale=0.92),
            run_time=0.65,
        )

        # Gentle fluid motion for molecules placed in the tube
        def float_inside(mob, amp=0.05, spd=1.7, phase=0.0):
            base_pos = mob.get_center().copy()
            mob._ft = phase
            def u(m, dt):
                m._ft += dt
                m.move_to(base_pos + np.array([amp * 0.6 * np.sin(spd * 0.7 * m._ft),
                                               amp * np.sin(spd * m._ft), 0]))
            mob.add_updater(u)

        # On 'one purified kinase'
        self.at("one purified kinase")
        kin = make_kinase(scale=0.86, color=KINASE_COL).move_to([0.0, 2.55, 0])
        self.play(kin.animate.move_to([-0.68, -0.20, 0]), run_time=0.85)
        float_inside(kin, amp=0.04, spd=1.5, phase=0.0)
        k_lbl = T("kinase", size=28, color=KINASE_COL, weight=BOLD).move_to([-3.35, -0.20, 0])
        k_arr = Arrow(k_lbl.get_right() + RIGHT * 0.08, [-1.52, -0.20, 0],
                      color=KINASE_COL, stroke_width=3.0, buff=0.05)
        self.play(FadeIn(k_lbl), Create(k_arr), run_time=0.45)

        # On 'substrate'
        self.at("substrate")
        sub = make_substrate(width=1.55, height=0.44, color=SUBSTRATE_COL).move_to([0.35, 2.55, 0])
        self.play(sub.animate.move_to([0.52, -1.25, 0]), run_time=0.8)
        float_inside(sub, amp=0.045, spd=1.4, phase=1.4)
        s_lbl = T("substrate", size=28, color=SUBSTRATE_COL, weight=BOLD).move_to([3.60, -1.25, 0])
        s_arr = Arrow(s_lbl.get_left() + LEFT * 0.08, [1.45, -1.25, 0],
                      color=SUBSTRATE_COL, stroke_width=3.0, buff=0.05)
        self.play(FadeIn(s_lbl), Create(s_arr), run_time=0.45)

        # On 'ATP'
        self.at("atp")
        atp1 = make_atp(scale=0.92, labeled=False).move_to([4.2, 0.9, 0])
        atp2 = make_atp(scale=0.72, labeled=False).move_to([4.8, 0.2, 0])
        self.play(
            atp1.animate.move_to([0.45, 0.62, 0]),
            atp2.animate.move_to([-0.52, -1.85, 0]),
            run_time=0.9,
        )
        atp_lbl = T("ATP", size=28, color=SILVER_COL, weight=BOLD).move_to([3.35, 0.62, 0])
        atp_arr = Arrow(atp_lbl.get_left() + LEFT * 0.08, [1.35, 0.62, 0],
                        color=SILVER_COL, stroke_width=3.0, buff=0.05)
        self.play(FadeIn(atp_lbl), Create(atp_arr), run_time=0.4)

        # On 'carries a label', small solid AMBER dot clips onto end bead ONLY (no glow)
        self.at("carries a label")
        d1 = Circle(radius=0.062, stroke_width=0, fill_color=PHOS_COL, fill_opacity=1.0).move_to(atp1.beads[-1].get_center())
        d2 = Circle(radius=0.050, stroke_width=0, fill_color=PHOS_COL, fill_opacity=1.0).move_to(atp2.beads[-1].get_center())
        d1.layout_ok = True
        d2.layout_ok = True
        lab_lbl = T("labeled phosphate", size=28, color=PHOS_COL, weight=BOLD).move_to([3.95, 1.48, 0])
        lab_arr = Arrow(lab_lbl.get_bottom() + DOWN * 0.05, d1.get_top() + UP * 0.08,
                        color=PHOS_COL, stroke_width=3.0, buff=0.05)
        self.play(GrowFromCenter(d1), GrowFromCenter(d2), FadeIn(lab_lbl), Create(lab_arr), run_time=0.55)
        atp1.add(d1)
        atp2.add(d2)
        float_inside(atp1, amp=0.04, spd=1.8, phase=2.2)
        float_inside(atp2, amp=0.035, spd=1.6, phase=3.1)

        self.finish()


class S04HsTransfer(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge, scope_tag("schematic"))

        # Reaction tube at center-left
        tube = make_test_tube(width=3.1, height=4.2, center=(-1.5, -0.25, 0), liquid_frac=0.72)
        kin = make_kinase(scale=0.88, color=KINASE_COL).move_to([-2.15, -0.25, 0])
        sub = make_substrate(width=1.40, height=0.40, color=SUBSTRATE_COL).move_to([-1.05, -1.25, 0])
        atp = make_atp(scale=0.88, labeled=True).move_to([-1.20, 0.72, 0])
        self.add(tube, kin, sub, atp)

        # Substrate docks into kinase cleft; labeled end bead transfers onto substrate
        self.at("moves")
        self.play(
            sub.animate.move_to([-1.05, -0.25, 0]),
            atp.animate.move_to([-1.10, 0.32, 0]),
            run_time=0.95,
        )

        # Separate end bead + label dot from ATP carrier + 2 remaining beads
        end_bead = atp.beads[-1].copy()
        end_dot = atp.label_dot.copy()
        end_group = VGroup(end_bead, end_dot)
        carrier_left = make_atp(scale=0.88, labeled=False, three_beads=False).move_to(atp.get_center() + LEFT * 0.14)
        self.remove(atp)
        self.add(carrier_left, end_group)

        self.play(
            end_group.animate(path_arc=-0.4).move_to(sub.get_top() + UP * 0.08),
            carrier_left.animate.shift(UP * 0.78 + LEFT * 0.45),
            run_time=1.0,
        )
        sub_tagged = VGroup(sub, end_group)

        # On 'sorts proteins' (words.json has "Agel" transcribed for "A gel")
        self.at("sorts proteins")
        gel = make_gel_slab(center=(2.45, -0.2, 0), width=2.05, height=4.45, label="gel")
        curr_lbl = T("current on", size=24, color=CHECK_COL, weight=BOLD).next_to(gel.slab, LEFT, buff=0.35).shift(UP * 1.45)
        self.play(
            tube.animate.scale(0.62).move_to([-3.65, -0.45, 0]),
            kin.animate.scale(0.62).move_to([-3.85, -0.35, 0]),
            sub_tagged.animate.scale(0.62).move_to([-3.35, -0.95, 0]),
            carrier_left.animate.scale(0.62).move_to([-3.65, 0.25, 0]),
            FadeIn(gel),
            FadeIn(curr_lbl),
            run_time=0.85,
        )

        # Bands start in the well and move downward driven by a single ValueTracker t
        t = ValueTracker(0.0)
        y_start = gel.top_y - 0.12
        # Computed speeds (scene units per unit t): ATP fastest, substrate medium, kinase slowest
        b_kin = RoundedRectangle(corner_radius=0.07, width=1.42, height=0.28,
                                 stroke_color=KINASE_COL, stroke_width=2.0,
                                 fill_color=KINASE_COL, fill_opacity=0.88)
        b_sub = RoundedRectangle(corner_radius=0.07, width=1.42, height=0.28,
                                 stroke_color=SUBSTRATE_COL, stroke_width=2.0,
                                 fill_color=SUBSTRATE_COL, fill_opacity=0.88)
        b_atp = RoundedRectangle(corner_radius=0.05, width=0.86, height=0.14,
                                 stroke_color=SILVER_COL, stroke_width=1.6,
                                 fill_color=SILVER_COL, fill_opacity=0.85)
        b_kin.add_updater(lambda m: m.move_to([gel.slab.get_center()[0], y_start - 1.05 * t.get_value(), 0]))
        b_sub.add_updater(lambda m: m.move_to([gel.slab.get_center()[0], y_start - 2.05 * t.get_value(), 0]))
        b_atp.add_updater(lambda m: m.move_to([gel.slab.get_center()[0], y_start - 3.65 * t.get_value(), 0]))
        self.add(b_kin, b_sub, b_atp)

        self.play(t.animate.set_value(1.0), run_time=2.55, rate_func=linear)
        b_kin.clear_updaters()
        b_sub.clear_updaters()
        b_atp.clear_updaters()

        # On 'runs ahead', indicator switches off and all movement stops
        self.at("runs ahead")
        off_lbl = T("current off", size=24, color=CROWD_COL, weight=BOLD).move_to(curr_lbl)
        atp_band_lbl = T("free ATP", size=26, color=SILVER_COL, weight=BOLD).next_to(b_atp, RIGHT, buff=0.68)
        self.play(swap(curr_lbl, off_lbl, run_time=0.4), FadeIn(atp_band_lbl), run_time=0.5)

        # On 'label at', AMBER detected signal lights ONLY at the TEAL substrate band
        self.at("label at")
        sig_halo = RoundedRectangle(corner_radius=0.16, width=1.68, height=0.54,
                                    stroke_width=0, fill_color=PHOS_COL, fill_opacity=0.35).move_to(b_sub)
        sig_band = RoundedRectangle(corner_radius=0.07, width=1.44, height=0.30,
                                    stroke_color=PHOS_COL, stroke_width=2.6,
                                    fill_color=PHOS_COL, fill_opacity=0.92).move_to(b_sub)
        sig_halo.layout_ok = True
        sig_band.layout_ok = True
        kin_lbl = T("kinase", size=28, color=KINASE_COL, weight=BOLD).next_to(b_kin, RIGHT, buff=0.45)
        sub_lbl = T("substrate", size=28, color=PHOS_COL, weight=BOLD).next_to(b_sub, RIGHT, buff=0.45)
        self.play(FadeIn(sig_halo), FadeIn(sig_band), FadeIn(kin_lbl), FadeIn(sub_lbl), run_time=0.65)

        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge, scope_tag("schematic"))

        # Carried AMBER-marked substrate band at left
        left_band = RoundedRectangle(corner_radius=0.12, width=1.9, height=0.50,
                                     stroke_color=PHOS_COL, stroke_width=3.0,
                                     fill_color=SUBSTRATE_COL, fill_opacity=0.88).move_to([-4.6, -0.3, 0])
        left_glow = RoundedRectangle(corner_radius=0.18, width=2.15, height=0.72,
                                     stroke_width=0, fill_color=PHOS_COL, fill_opacity=0.28).move_to(left_band)
        left_glow.layout_ok = True
        left_lbl = T("labeled\nsubstrate", size=24, color=PHOS_COL, weight=BOLD, line_spacing=0.9).next_to(left_band, DOWN, buff=0.22)
        self.add(left_glow, left_band, left_lbl)

        # 1) Cell biologist: mini gel lane linking BLUE kinase to TEAL band with AMBER mark
        self.at("cell biologists")
        g_slab = RoundedRectangle(corner_radius=0.07, width=1.1, height=1.7,
                                  stroke_color=TEXT, stroke_width=2.2,
                                  fill_color=SLATE_COL, fill_opacity=0.14)
        g_kb = RoundedRectangle(corner_radius=0.04, width=0.75, height=0.18,
                                stroke_width=0, fill_color=KINASE_COL, fill_opacity=0.9).move_to(g_slab.get_center() + UP * 0.42)
        g_sb = RoundedRectangle(corner_radius=0.04, width=0.75, height=0.18,
                                stroke_color=PHOS_COL, stroke_width=2.0,
                                fill_color=SUBSTRATE_COL, fill_opacity=0.9).move_to(g_slab.get_center() + DOWN * 0.28)
        obj1 = VGroup(g_slab, g_kb, g_sb).move_to([-1.2, 0.35, 0])
        lbl1 = T("cell biologist", size=26, color=TEXT, weight=BOLD).next_to(obj1, DOWN, buff=0.26)
        arr1 = Arrow(left_band.get_right() + RIGHT * 0.12, obj1.get_left() + LEFT * 0.15,
                     color=PHOS_COL, stroke_width=2.5, buff=0.05)
        self.play(Create(arr1), FadeIn(obj1, shift=UP * 0.15), FadeIn(lbl1), run_time=0.55)

        # 2) Cancer researcher: small test tube holding BLUE kinase with neutral WHITE mutation marker
        self.at("cancer researchers")
        t2 = make_test_tube(width=1.15, height=1.7, center=(1.65, 0.35, 0), liquid_frac=0.68)
        k2 = make_kinase(scale=0.38, color=KINASE_COL).move_to(t2.inner_center + DOWN * 0.05)
        mut = Triangle(color=NEUTRAL_WHITE, fill_color=NEUTRAL_WHITE, fill_opacity=1.0).scale(0.11).move_to(k2.get_corner(UR) + LEFT * 0.04)
        mut.layout_ok = True
        obj2 = VGroup(t2, k2, mut)
        lbl2 = T("cancer researcher", size=26, color=TEXT, weight=BOLD).next_to(obj2, DOWN, buff=0.26)
        arr2 = Arrow(obj1.get_right() + RIGHT * 0.15, obj2.get_left() + LEFT * 0.15,
                     color=CROWD_COL, stroke_width=2.2, buff=0.05)
        self.play(Create(arr2), FadeIn(obj2, shift=UP * 0.15), FadeIn(lbl2), run_time=0.55)

        # 3) Drug developer: multi-well plate with neutral WHITE-outline blocker docking in a pocket
        self.at("drug developers")
        plate = RoundedRectangle(corner_radius=0.10, width=1.85, height=1.25,
                                 stroke_color=TEXT, stroke_width=2.2,
                                 fill_color=SLATE_COL, fill_opacity=0.18).move_to([4.65, 0.35, 0])
        wells = VGroup(*[
            Circle(radius=0.13, stroke_color=TEXT, stroke_width=1.5, fill_color=BG, fill_opacity=0.9)
            for _ in range(6)
        ]).arrange_in_grid(2, 3, buff=0.20).move_to(plate)
        blocker = RoundedRectangle(corner_radius=0.04, width=0.26, height=0.20,
                                   stroke_color=NEUTRAL_WHITE, stroke_width=2.4,
                                   fill_color=BG, fill_opacity=1.0).move_to(wells[4].get_center() + UP * 0.35)
        obj3 = VGroup(plate, wells, blocker)
        lbl3 = T("drug developer", size=26, color=TEXT, weight=BOLD).next_to(plate, DOWN, buff=0.48)
        arr3 = Arrow(obj2.get_right() + RIGHT * 0.15, plate.get_left() + LEFT * 0.15,
                     color=CROWD_COL, stroke_width=2.2, buff=0.05)
        self.play(Create(arr3), FadeIn(obj3, shift=UP * 0.15), FadeIn(lbl3), run_time=0.5)
        self.play(blocker.animate.move_to(wells[4].get_center()), run_time=0.45)

        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        # Start on High school so Hex hops up to College on "how do you"
        badge = level_badge(1)
        # Keep the carried labeled substrate band on screen during the hop (no empty frame!)
        carry_band = RoundedRectangle(corner_radius=0.10, width=1.65, height=0.38,
                                      stroke_color=PHOS_COL, stroke_width=2.6,
                                      fill_color=PHOS_COL, fill_opacity=0.82).move_to([-0.8, 0.0, 0])
        carry_lbl = T("gel band", size=28, color=PHOS_COL, weight=BOLD).next_to(carry_band, DOWN, buff=0.22)
        self.add(badge, carry_band, carry_lbl, scope_tag("schematic"))

        self.at("how do you")
        hop_badge(self, badge, 2)

        # Briefly show two TEAL substrate stacks: short (2) vs tall (5), each with ONE AMBER mark
        def stack_of(n, cx, y_base):
            st = VGroup()
            for i in range(n):
                bar = make_substrate(width=1.35, height=0.26, color=SUBSTRATE_COL).move_to([cx, y_base + i * 0.34, 0])
                dot = Circle(radius=0.075, stroke_width=0, fill_color=PHOS_COL, fill_opacity=1.0).move_to(bar.get_right() + LEFT * 0.22)
                dot.layout_ok = True
                st.add(VGroup(bar, dot))
            return st

        short_st = stack_of(2, -2.5, -1.35)
        tall_st = stack_of(5, 0.85, -1.35)
        s_band = RoundedRectangle(corner_radius=0.09, width=1.45, height=0.34,
                                  stroke_color=PHOS_COL, stroke_width=2.0,
                                  fill_color=PHOS_COL, fill_opacity=0.48).move_to([-2.5, 1.35, 0])
        t_band = RoundedRectangle(corner_radius=0.09, width=1.45, height=0.34,
                                  stroke_color=PHOS_COL, stroke_width=2.4,
                                  fill_color=PHOS_COL, fill_opacity=0.98).move_to([0.85, 1.35, 0])
        t_glow = RoundedRectangle(corner_radius=0.18, width=1.78, height=0.62,
                                  stroke_width=0, fill_color=PHOS_COL, fill_opacity=0.32).move_to(t_band)
        t_glow.layout_ok = True
        st_lbl_s = T("less substrate", size=26, color=SUBSTRATE_COL, weight=BOLD).next_to(short_st, DOWN, buff=0.22)
        st_lbl_t = T("more substrate", size=26, color=SUBSTRATE_COL, weight=BOLD).next_to(tall_st, DOWN, buff=0.22)

        self.at("brightens with")
        self.play(FadeOut(carry_lbl), ReplacementTransform(carry_band, s_band), FadeIn(short_st), FadeIn(st_lbl_s), run_time=0.6)

        self.at("more substrate")
        self.play(FadeIn(tall_st), FadeIn(t_glow), FadeIn(t_band), FadeIn(st_lbl_t), run_time=0.65)
        # Pulse brighter band briefly
        self.play(t_glow.animate.scale(1.15), rate_func=there_and_back, run_time=0.55)

        # Clear stacks and build the two aligned panels for Lane A and Lane B
        self.at("measure the substrate")
        panels = make_two_panels(origin=(-1.85, -0.1, 0), show_numbers=False)
        self.play(
            FadeOut(short_st), FadeOut(tall_st), FadeOut(s_band), FadeOut(t_band),
            FadeOut(t_glow), FadeOut(st_lbl_s), FadeOut(st_lbl_t),
            FadeIn(panels),
            run_time=0.85,
        )

        # On 'divide', build formula at right
        self.at("divide")
        formula = make_formula_box(center=(3.75, 1.15, 0))
        self.play(FadeIn(formula, shift=UP * 0.15), run_time=0.65)

        # On 'rises in step', small unnumbered schematic straight-line plot through origin
        self.at("rises in step")
        lin_plot = Plot(box=(2.35, 5.2, -1.95, -0.05), xr=(0, 10), yr=(0, 10),
                        xticks=[], yticks=[],
                        xlabel="amount", ylabel="signal", color=TEXT, size=22, label_size=24)
        lin_t = ValueTracker(0.0)
        lin_curve = lin_plot.live_curve(lambda x: x, lin_t, color=SUBSTRATE_COL, width=4.5)
        lin_dot = lin_plot.dot(lambda: lin_t.get_value(), lambda: lin_t.get_value(),
                               color=PHOS_COL, ring=TEXT, radius=0.09)
        self.play(Create(lin_plot), run_time=0.45)
        self.add(lin_curve, lin_dot)
        self.play(lin_t.animate.set_value(10.0), run_time=1.35, rate_func=linear)

        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        panels = make_two_panels(origin=(-1.85, 0.12, 0), show_numbers=False)
        formula = make_formula_box(center=(3.75, 0.55, 0))
        self.add(badge, panels, formula, scope_tag("schematic"))

        # Numbers pop beside each band as spoken, with gentle pulse on that band
        self.at("8")
        self.play(FadeIn(panels.n_pa, scale=1.2), panels.pa_band.animate.scale(1.08), run_time=0.35)
        self.play(panels.pa_band.animate.scale(1 / 1.08), run_time=0.25)

        self.at("4")
        self.play(FadeIn(panels.n_sa, scale=1.2), panels.sa_band.animate.scale(1.08), run_time=0.35)
        self.play(panels.sa_band.animate.scale(1 / 1.08), run_time=0.25)

        self.at("6")
        self.play(FadeIn(panels.n_pb, scale=1.2), panels.pb_band.animate.scale(1.08), run_time=0.35)
        self.play(panels.pb_band.animate.scale(1 / 1.08), run_time=0.25)

        self.at("2")
        self.play(FadeIn(panels.n_sb, scale=1.2), panels.sb_band.animate.scale(1.08), run_time=0.35)
        self.play(panels.sb_band.animate.scale(1 / 1.08), run_time=0.25)

        # Question card appears on the question
        self.at("which has more")
        q = question_card("More phosphate per substrate molecule?", y=-2.95, size=30, max_w=9.8)
        self.play(FadeIn(q, shift=UP * 0.12), run_time=0.5)

        self.finish()


class S08Pause(PredictPause):
    QUESTION = "More phosphate per substrate molecule?"
    CARD = {"y": -2.95, "size": 30, "max_w": 9.8}
    RING_AT = (5.7, -2.15, 0)
    SECONDS = 4.5

    def backdrop(self):
        badge = level_badge(2)
        panels = make_two_panels(origin=(-1.85, 0.12, 0), show_numbers=True)
        formula = make_formula_box(center=(3.75, 0.55, 0))
        return VGroup(badge, panels, formula, scope_tag("schematic"))


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        panels = make_two_panels(origin=(-1.85, 0.12, 0), show_numbers=True)
        self.add(badge, panels, scope_tag("schematic"))

        # Tag equations as relative signal ratios
        tag_lbl = T("relative signal ratios", size=26, color=TEXT, weight=BOLD).move_to([3.65, 1.55, 0])
        self.add(tag_lbl)

        # Equations built from computed values
        ratio_a = 8 / 4
        ratio_b = 6 / 2
        eq_a = M(f"Lane A: 8 ÷ 4 = {ratio_a:.0f}", size=30, color=TEXT).move_to([3.65, 0.65, 0])
        eq_b = M(f"Lane B: 6 ÷ 2 = {ratio_b:.0f}", size=30, color=CHECK_COL).move_to([3.65, -0.25, 0])

        self.at("lane a is")
        self.play(FadeIn(eq_a, shift=UP * 0.1), run_time=0.45)

        self.at("lane b is")
        self.play(FadeIn(eq_b, shift=UP * 0.1), run_time=0.45)

        # Two crisp GREEN highlight boxes INSIDE the panels around Lane B (clear of all labels!)
        ring_bt = SurroundingRectangle(VGroup(panels.pb_band, panels.n_pb), color=CHECK_COL,
                                       stroke_width=3.8, buff=0.14, corner_radius=0.10)
        ring_bb = SurroundingRectangle(VGroup(panels.sb_band, panels.n_sb), color=CHECK_COL,
                                       stroke_width=3.8, buff=0.14, corner_radius=0.10)
        ring_bt.layout_ok = True
        ring_bb.layout_ok = True
        self.play(Create(ring_bt), Create(ring_bb), run_time=0.55)

        # On 'so lane b', briefly emphasize Lane B result and highlight boxes
        self.at("so lane b")
        self.play(
            eq_b.animate.scale(1.10),
            ring_bt.animate.set_stroke(width=6.0),
            ring_bb.animate.set_stroke(width=6.0),
            rate_func=there_and_back,
            run_time=0.75,
        )

        # On 'though lane a', pulse Lane A's bright amber phosphate band & thick pale-teal '4' substrate band together
        self.at("though lane a")
        lane_a_phos = VGroup(panels.pa_band, panels.n_pa)
        lane_a_sub = VGroup(panels.sa_band, panels.n_sa)
        self.play(
            panels.pa_glow.animate.scale(1.30).set_fill(opacity=0.58),
            lane_a_phos.animate.scale(1.16),
            lane_a_sub.animate.scale(1.16),
            rate_func=there_and_back,
            run_time=0.65,
        )
        self.play(
            panels.pa_glow.animate.scale(1.30).set_fill(opacity=0.58),
            lane_a_phos.animate.scale(1.16),
            lane_a_sub.animate.scale(1.16),
            rate_func=there_and_back,
            run_time=0.65,
        )

        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        # Start on College so Hex hops up to Graduate on "what could fool"
        badge = level_badge(2)
        panels = make_two_panels(origin=(-1.85, 0.12, 0), show_numbers=True)
        self.add(badge, panels, scope_tag("schematic"))

        self.at("what could fool")
        hop_badge(self, badge, 3)

        # Shrink College panels out and build two control setups side by side
        # Left: inactivated kinase + test substrate
        l_cx = -2.75
        l_title = T("inactivated kinase", size=28, color=KINASE_COL, weight=BOLD).move_to([l_cx, 1.55, 0])
        l_tube = make_test_tube(width=1.45, height=1.95, center=(l_cx - 0.72, -0.35, 0), liquid_frac=0.68)
        l_kin = make_kinase(scale=0.42, color=KINASE_COL, active=False).move_to(l_tube.inner_center + UP * 0.22)
        l_sub = make_substrate(width=0.72, height=0.22, color=SUBSTRATE_COL).move_to(l_tube.inner_center + DOWN * 0.38)
        l_gel = make_gel_slab(center=(l_cx + 0.92, -0.35, 0), width=1.18, height=1.95, label="lane")
        l_band_dark = RoundedRectangle(corner_radius=0.06, width=0.84, height=0.24,
                                       stroke_color=CROWD_COL, stroke_width=2.0,
                                       fill_color=BG, fill_opacity=0.92).move_to([l_cx + 0.92, -0.55, 0])
        l_check = T("✓", size=38, color=CHECK_COL, weight=BOLD).next_to(l_gel.slab, DOWN, buff=0.26)

        # Right: active kinase + known substrate
        r_cx = 2.75
        r_title = T("known substrate", size=28, color=SUBSTRATE_COL, weight=BOLD).move_to([r_cx, 1.55, 0])
        r_tube = make_test_tube(width=1.45, height=1.95, center=(r_cx - 0.72, -0.35, 0), liquid_frac=0.68)
        r_kin = make_kinase(scale=0.42, color=KINASE_COL, active=True).move_to(r_tube.inner_center + UP * 0.22)
        r_sub = make_substrate(width=0.72, height=0.22, color=SUBSTRATE_COL, known=True).move_to(r_tube.inner_center + DOWN * 0.38)
        r_gel = make_gel_slab(center=(r_cx + 0.92, -0.35, 0), width=1.18, height=1.95, label="lane")
        r_band_lit = RoundedRectangle(corner_radius=0.06, width=0.84, height=0.24,
                                      stroke_color=PHOS_COL, stroke_width=2.2,
                                      fill_color=PHOS_COL, fill_opacity=0.95).move_to([r_cx + 0.92, -0.55, 0])
        r_check = T("✓", size=38, color=CHECK_COL, weight=BOLD).next_to(r_gel.slab, DOWN, buff=0.26)

        self.at("inactivated kinase")
        self.play(FadeOut(panels, shift=LEFT * 0.6), run_time=0.38)
        self.play(
            FadeIn(l_title), FadeIn(l_tube), FadeIn(l_kin), FadeIn(l_sub),
            FadeIn(l_gel), FadeIn(l_band_dark),
            run_time=0.55,
        )
        self.at("stay dark")
        self.play(FadeIn(l_check, scale=1.2), run_time=0.35)

        # On 'a signal could', unexpected AMBER band flashes inside dashed CORAL warning + '?'
        self.at("a signal could")
        l_warn_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.10, width=1.08, height=0.48,
                             stroke_color=WARN_COL, stroke_width=3.2).move_to(l_band_dark),
            num_dashes=16,
        )
        l_bad_band = RoundedRectangle(corner_radius=0.06, width=0.84, height=0.24,
                                      stroke_color=PHOS_COL, stroke_width=2.2,
                                      fill_color=PHOS_COL, fill_opacity=0.95).move_to(l_band_dark)
        l_q = chip("?", color=WARN_COL, size=28, pad=0.14, fill_opacity=0.22).next_to(l_gel.slab, DOWN, buff=0.26)
        self.play(
            FadeOut(l_check),
            FadeIn(l_bad_band),
            Create(l_warn_box),
            FadeIn(l_q),
            run_time=0.55,
        )
        # Brief warning flash
        self.play(l_bad_band.animate.set_opacity(0.35), rate_func=there_and_back, run_time=0.45)

        # Right control: active kinase + known substrate
        self.at("with active kinase")
        self.play(
            FadeIn(r_title), FadeIn(r_tube), FadeIn(r_kin), FadeIn(r_sub),
            FadeIn(r_gel), FadeIn(r_band_lit),
            run_time=0.8,
        )
        self.at("light up")
        self.play(FadeIn(r_check, scale=1.2), run_time=0.35)

        # On 'if it stays dark', unexpected dark band inside dashed CORAL warning + '?'
        self.at("if it stays dark")
        r_warn_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.10, width=1.08, height=0.48,
                             stroke_color=WARN_COL, stroke_width=3.2).move_to(r_band_lit),
            num_dashes=16,
        )
        r_bad_band = RoundedRectangle(corner_radius=0.06, width=0.84, height=0.24,
                                      stroke_color=CROWD_COL, stroke_width=2.0,
                                      fill_color=BG, fill_opacity=0.95).move_to(r_band_lit)
        r_q = chip("?", color=WARN_COL, size=28, pad=0.14, fill_opacity=0.22).next_to(r_gel.slab, DOWN, buff=0.26)
        self.play(
            FadeOut(r_check),
            FadeOut(r_band_lit),
            FadeIn(r_bad_band),
            Create(r_warn_box),
            FadeIn(r_q),
            run_time=0.55,
        )

        self.finish()


class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge, scope_tag("schematic"))

        # Left: glass test tube showing free kinase -> substrate tagging
        tube = make_test_tube(width=2.6, height=3.8, center=(-3.55, -0.35, 0), liquid_frac=0.72)
        t_lbl = T("in the tube", size=28, color=TEXT, weight=BOLD).next_to(tube, DOWN, buff=0.18)
        l_kin = make_kinase(scale=0.68, color=KINASE_COL).move_to([-4.05, -0.20, 0])
        l_sub = make_substrate(width=1.22, height=0.34, color=SUBSTRATE_COL).move_to([-3.25, -1.10, 0])
        l_tag = make_phosphate_tag(radius=0.12, color=PHOS_COL).move_to(l_kin.get_right() + UP * 0.25)
        self.play(FadeIn(tube), FadeIn(t_lbl), FadeIn(l_kin), FadeIn(l_sub), FadeIn(l_tag), run_time=0.75)
        self.at("can tag")
        self.play(l_tag.animate(path_arc=-0.4).move_to(l_sub.get_top() + UP * 0.13), run_time=0.8)

        # Right: living cell returning in the same style, labeled 'possible cell outcomes'
        cell_c = np.array([2.65, -0.25, 0.0])
        cell = make_cell_outline(radius=2.30, center=cell_c)
        c_lbl = T("possible cell outcomes", size=28, color=TEXT, weight=BOLD).move_to([cell_c[0], 2.38, 0])
        wall = Line(cell_c + UP * 1.98, cell_c + DOWN * 1.98, color=CROWD_COL, stroke_width=4.0)
        r_kin = make_kinase(scale=0.66, color=KINASE_COL).move_to(cell_c + LEFT * 1.15)
        r_sub = make_substrate(width=1.22, height=0.34, color=SUBSTRATE_COL).move_to(cell_c + RIGHT * 1.15)

        self.at("in cells")
        self.play(FadeIn(cell), FadeIn(c_lbl), run_time=0.75)

        self.at("separate proteins")
        self.play(Create(wall), FadeIn(r_kin), FadeIn(r_sub), run_time=0.75)

        self.at("compartments")
        # Kinase nudges against wall and cannot cross
        self.play(r_kin.animate.shift(RIGHT * 0.42), rate_func=there_and_back, run_time=0.65)

        # On 'phosphatases', first remove divider wall so substrate never crosses through it
        self.at("phosphatases")
        self.play(FadeOut(wall), run_time=0.30)
        self.play(
            r_kin.animate.move_to(cell_c + LEFT * 1.05 + UP * 0.25),
            r_sub.animate.move_to(cell_c + RIGHT * 0.15 + DOWN * 0.65),
            run_time=0.55,
        )
        r_tag = make_phosphate_tag(radius=0.13, color=PHOS_COL).move_to(r_kin.get_right() + UP * 0.1)
        self.play(FadeIn(r_tag), run_time=0.2)
        self.play(r_tag.animate(path_arc=-0.35).move_to(r_sub.get_top() + UP * 0.13), run_time=0.55)

        # PURPLE phosphatase enters and strips the AMBER phosphate off (stays cleanly inside cell)
        phos = make_kinase(scale=0.55, color=PHOSPHATASE_COL).rotate(PI).move_to(cell_c + RIGHT * 1.15 + UP * 0.25)
        phos_lbl = T("phosphatase", size=24, color=PHOSPHATASE_COL, weight=BOLD).next_to(phos, UP, buff=0.10)
        self.play(FadeIn(phos), FadeIn(phos_lbl), run_time=0.45)
        self.play(phos.animate.move_to(r_sub.get_top() + UP * 0.35 + RIGHT * 0.55), run_time=0.6)
        self.play(
            r_tag.animate.move_to(cell_c + RIGHT * 1.55 + DOWN * 1.15).set_opacity(0.2),
            run_time=0.65,
        )
        self.play(FadeOut(r_tag), run_time=0.2)

        # On 'testing in living cells', a '?' chip bridges tube and cell
        self.at("testing in living cells")
        q_bridge = chip("?", color=PHOS_COL, size=36, pad=0.18, fill_opacity=0.22).move_to([-0.85, -0.25, 0])
        self.play(GrowFromCenter(q_bridge), run_time=0.45)

        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge, scope_tag("schematic"))

        # Test tube shrunk at left
        tube = make_test_tube(width=1.75, height=2.95, center=(-4.75, -0.25, 0), liquid_frac=0.68)
        t_kin = make_kinase(scale=0.46, color=KINASE_COL).move_to(tube.inner_center + UP * 0.25)
        t_sub = make_substrate(width=0.92, height=0.26, color=SUBSTRATE_COL).move_to(tube.inner_center + DOWN * 0.45)
        self.add(tube, t_kin, t_sub)

        # 1) Receptor tyrosine kinase crossing a membrane strip with AMBER tag on inner tail
        self.at("receptor tyrosine")
        mem = Line([-2.2, 0.35, 0], [-0.45, 0.35, 0], color=CROWD_COL, stroke_width=5.5)
        rec = Line([-1.32, 1.05, 0], [-1.32, -0.45, 0], color=KINASE_COL, stroke_width=7.5)
        rec_head = Circle(radius=0.18, color=KINASE_COL, stroke_width=2.5, fill_color=KINASE_COL, fill_opacity=0.85).move_to([-1.32, 1.12, 0])
        rec_tag = make_phosphate_tag(radius=0.11, color=PHOS_COL).move_to([-1.08, -0.35, 0])
        obj1 = VGroup(mem, rec, rec_head, rec_tag)
        lbl1 = T("receptor tyrosine\nkinases", size=24, color=TEXT, weight=BOLD, line_spacing=0.9).move_to([-1.32, -1.20, 0])
        arr1 = Arrow(tube.get_right() + RIGHT * 0.14, [-2.35, 0.25, 0], color=CROWD_COL, stroke_width=2.4, buff=0.05)
        self.play(Create(arr1), FadeIn(obj1, shift=UP * 0.15), FadeIn(lbl1), run_time=0.55)

        # 2) Three neutral WHITE-outlined nodes connected by directional arrows (brief outline emphasis)
        self.at("signaling cascades")
        n1 = Circle(radius=0.26, stroke_color=NEUTRAL_WHITE, stroke_width=2.8, fill_color=BG, fill_opacity=1.0).move_to([0.65, 0.35, 0])
        n2 = Circle(radius=0.26, stroke_color=NEUTRAL_WHITE, stroke_width=2.8, fill_color=BG, fill_opacity=1.0).move_to([1.65, 0.35, 0])
        n3 = Circle(radius=0.26, stroke_color=NEUTRAL_WHITE, stroke_width=2.8, fill_color=BG, fill_opacity=1.0).move_to([2.65, 0.35, 0])
        a12 = Arrow(n1.get_right(), n2.get_left(), color=NEUTRAL_WHITE, stroke_width=2.5, buff=0.06)
        a23 = Arrow(n2.get_right(), n3.get_left(), color=NEUTRAL_WHITE, stroke_width=2.5, buff=0.06)
        lbl2 = T("signaling\ncascades", size=24, color=TEXT, weight=BOLD, line_spacing=0.9).move_to([1.65, -1.20, 0])
        self.play(FadeIn(n1), FadeIn(n2), FadeIn(n3), Create(a12), Create(a23), FadeIn(lbl2), run_time=0.55)
        for nd in (n1, n2, n3):
            self.play(nd.animate.set_stroke(width=6.0), rate_func=there_and_back, run_time=0.28)

        # 3) Neutral WHITE-outline blocker glyph fitting into BLUE kinase pocket
        self.at("targeted kinase drugs")
        k3 = make_kinase(scale=0.62, color=KINASE_COL).move_to([4.75, 0.35, 0])
        blk = RoundedRectangle(corner_radius=0.06, width=0.38, height=0.22,
                               stroke_color=NEUTRAL_WHITE, stroke_width=2.8,
                               fill_color=BG, fill_opacity=1.0).move_to([5.45, 0.35, 0])
        lbl3 = T("targeted kinase\ndrugs", size=24, color=TEXT, weight=BOLD, line_spacing=0.9).move_to([4.75, -1.20, 0])
        self.play(FadeIn(k3), FadeIn(blk), FadeIn(lbl3), run_time=0.45)
        self.play(blk.animate.move_to([4.92, 0.35, 0]), run_time=0.45)

        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        # Corner badge grows into full HopLadder at frame left (here = 3, Graduate)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.85,
            y_bottom=-2.85,
            spacing=1.55,
            text_w=6.85,
            hex_h=0.72,
            level_size=22,
            title_size=24,
        )
        # Right: glass test tube gently holding the BLUE kinase, TEAL substrate, and AMBER phosphate
        tube = make_test_tube(width=2.35, height=3.75, center=(4.55, -0.35, 0), liquid_frac=0.70)
        kin = make_kinase(scale=0.70, color=KINASE_COL).move_to([4.05, -0.15, 0])
        sub = make_substrate(width=1.18, height=0.32, color=SUBSTRATE_COL).move_to([4.85, -1.15, 0])
        tag = make_phosphate_tag(radius=0.12, color=PHOS_COL).move_to(sub.get_top() + UP * 0.14)
        bob(kin, amp=0.05, speed=1.6, seed=0)
        bob(sub, amp=0.04, speed=1.4, seed=1)
        bob(tag, amp=0.04, speed=1.4, seed=1)

        self.add(lad, tube, kin, sub, tag, scope_tag("schematic"))

        # Exact single-word cues from TASK.md
        self.at("and")
        self.play(FadeIn(lad.fill(0, "Test one kinase outside the cell")), run_time=0.45)

        self.at("vitro")
        self.play(FadeIn(lad.fill(1, "Transfer labeled phosphate from ATP")), run_time=0.45)

        self.at("isolates")
        self.play(FadeIn(lad.fill(2, "Divide phosphate signal by substrate signal")), run_time=0.45)

        self.at("enzyme")
        self.play(FadeIn(lad.fill(3, "Run controls; confirm hits in cells")), run_time=0.45)

        self.finish()


class S14End(EndCard):
    LINE = "An in vitro kinase assay isolates one enzyme\nto test which proteins it can phosphorylate."
