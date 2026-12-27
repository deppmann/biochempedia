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


# ------------------------------------------------------------------ realistic gel helpers
def _gel_bg_image(w_units, h_units, base_rgb, grain_std=5.0, seed=42,
                  wells_x_fracs=(), free_atp_fracs=(), free_atp_alpha=0.0,
                  px_per_unit=85):
    """Build a subtle grainy raster background ImageMobject for a gel panel."""
    W = max(64, int(round(w_units * px_per_unit)))
    H = max(48, int(round(h_units * px_per_unit)))
    rng = np.random.default_rng(seed)

    arr = np.empty((H, W, 4), dtype=np.float32)
    base = np.array(base_rgb, dtype=np.float32)
    # Subtle vertical vignette + fine film/gel speckle grain
    yy = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
    vig = 1.0 - 0.08 * ((yy - 0.5) * 2.0) ** 2
    noise = rng.normal(0.0, grain_std, size=(H, W, 1)).astype(np.float32)
    color_noise = rng.normal(0.0, grain_std * 0.25, size=(H, W, 3)).astype(np.float32)
    rgb = base[None, None, :] * vig[:, :, None] + noise + color_noise

    # Subtle sparse dust specks on exposure film
    n_specks = max(8, (W * H) // 5200)
    sy = rng.integers(0, H, size=n_specks)
    sx = rng.integers(0, W, size=n_specks)
    rgb[sy, sx, :] += rng.uniform(14.0, 32.0, size=(n_specks, 1))

    # Optional faint free-ATP smear along bottom edge of top panel
    if free_atp_fracs and free_atp_alpha > 0.0:
        x_grid = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :]
        y_grid = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
        smear_col = np.array([245.0, 166.0, 35.0], dtype=np.float32)
        for xf in free_atp_fracs:
            hx = np.exp(-((np.abs(x_grid - xf) / 0.145) ** 3.8))
            hy = np.exp(-(((y_grid - 0.90) / 0.048) ** 2))
            sm = np.clip(hx * hy * free_atp_alpha, 0.0, 1.0)[:, :, None]
            rgb = rgb * (1.0 - sm) + smear_col[None, None, :] * sm

    # Optional recessed rounded loading wells along top edge
    if wells_x_fracs:
        x_grid = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :]
        y_grid = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
        well_hw = 0.155
        well_y0, well_y1 = 0.04, 0.125
        for xf in wells_x_fracs:
            dx = np.abs(x_grid - xf) / well_hw
            dy = np.abs(y_grid - (well_y0 + well_y1) * 0.5) / ((well_y1 - well_y0) * 0.5)
            d = (np.maximum(dx, 0.0) ** 4 + np.maximum(dy, 0.0) ** 4) ** 0.25
            inside = np.clip((1.0 - d) * 14.0, 0.0, 1.0)[:, :, None]
            rim = np.exp(-(((d - 1.0) / 0.14) ** 2))[:, :, None]
            rgb = rgb * (1.0 - 0.58 * inside) + np.array([7.0, 9.0, 12.0]) * (0.58 * inside)
            rgb = rgb + rim * 18.0

    arr[:, :, :3] = np.clip(rgb, 0.0, 255.0)
    arr[:, :, 3] = 255.0
    img = ImageMobject(arr.astype(np.uint8))
    img.stretch_to_fit_width(w_units)
    img.stretch_to_fit_height(h_units)
    return img


def _feathered_band_image(w_units, h_units, intensity=1.0, seed=101,
                          amber_glow=True, thickness=1.0, px_per_unit=110):
    """Build a realistic feathered horizontal gel band as a transparent RGBA ImageMobject."""
    W = max(64, int(round(w_units * px_per_unit)))
    H = max(32, int(round(h_units * px_per_unit)))
    rng = np.random.default_rng(seed)

    xs = np.linspace(-1.0, 1.0, W, dtype=np.float32)[None, :]
    ys = np.linspace(-1.0, 1.0, H, dtype=np.float32)[:, None]

    # Soft super-Gaussian horizontal profile with very gentle natural smile
    smile = 0.03 * (xs ** 2)
    sy = 0.34 * max(0.35, min(1.8, thickness))
    sx = 0.72
    prof_y = np.exp(-(((ys - smile) / sy) ** 2))
    prof_x = np.exp(-((np.abs(xs) / sx) ** 4.2))
    # Subtle natural band grain
    grain = 1.0 + np.clip(rng.normal(0.0, 0.055, size=(H, W)).astype(np.float32), -0.15, 0.15)
    raw = np.clip(prof_x * prof_y * grain * intensity, 0.0, 1.0)

    arr = np.zeros((H, W, 4), dtype=np.float32)
    if amber_glow:
        # Pale-amber glowing core fading smoothly into rich AMBER edges
        core = np.array([255.0, 241.0, 204.0], dtype=np.float32)
        mid = np.array([245.0, 166.0, 35.0], dtype=np.float32)
        t = np.clip((raw - 0.18) / 0.72, 0.0, 1.0)[:, :, None]
        arr[:, :, :3] = mid[None, None, :] * (1.0 - t) + core[None, None, :] * t
        arr[:, :, 3] = np.clip((raw ** 0.85) * 255.0, 0.0, 255.0)
    else:
        # Soft feathered PALE TEAL protein stain band
        core = np.array([196.0, 240.0, 244.0], dtype=np.float32)
        edge = np.array([112.0, 198.0, 206.0], dtype=np.float32)
        t = np.clip((raw - 0.15) / 0.75, 0.0, 1.0)[:, :, None]
        arr[:, :, :3] = edge[None, None, :] * (1.0 - t) + core[None, None, :] * t
        arr[:, :, 3] = np.clip((raw ** 0.90) * 248.0, 0.0, 255.0)

    img = ImageMobject(np.clip(arr, 0, 255).astype(np.uint8))
    img.stretch_to_fit_width(w_units)
    img.stretch_to_fit_height(h_units)
    return img


def make_tube_particles(tube, n=12, seed=19):
    """Subtle drifting background particles inside a schematic test tube."""
    rng = np.random.default_rng(seed)
    x0, x1, y0, y1 = tube.bounds
    parts = VGroup()
    for _ in range(n):
        d = Dot(radius=rng.uniform(0.025, 0.042), color=TEXT).set_opacity(rng.uniform(0.18, 0.36))
        d.move_to([rng.uniform(x0, x1), rng.uniform(y0, y1), 0])
        d._v = np.array([rng.uniform(-0.08, 0.08), rng.uniform(-0.06, 0.09), 0.0])
        d.layout_ok = True
        parts.add(d)

    def drift(grp, dt, bounds=tube.bounds):
        bx0, bx1, by0, by1 = bounds
        for m in grp:
            p = m.get_center() + m._v * dt
            if p[0] < bx0 or p[0] > bx1:
                m._v[0] *= -1
                p[0] = np.clip(p[0], bx0, bx1)
            if p[1] < by0 or p[1] > by1:
                m._v[1] *= -1
                p[1] = np.clip(p[1], by0, by1)
            m.move_to(p)

    parts.add_updater(drift)
    return parts


def make_two_panel_gel(origin=(-1.35, -0.22, 0),
                       pw=5.35, ph=1.82, gap_y=0.62,
                       top_title="phosphate signal",
                       bot_title="substrate signal",
                       lane_labels=("Lane A", "Lane B"),
                       show_wells=True,
                       show_size_ticks=True,
                       free_atp_alpha=0.22,
                       seed=42):
    """Shared real-looking two-panel gel readout (s04, s06, s07, s08, s09)."""
    ox, oy = origin[0], origin[1]
    y_top_c = oy + ph / 2 + gap_y / 2
    y_bot_c = oy - ph / 2 - gap_y / 2
    lane_x_fracs = (0.30, 0.70) if show_wells else ()
    lane_lx = ox + pw * (0.30 - 0.5)
    lane_rx = ox + pw * (0.70 - 0.5)

    top_bg = _gel_bg_image(
        pw, ph, base_rgb=(22, 26, 33), grain_std=5.5, seed=seed,
        wells_x_fracs=lane_x_fracs,
        free_atp_fracs=(0.30, 0.70) if free_atp_alpha > 0 else (),
        free_atp_alpha=free_atp_alpha,
    ).move_to([ox, y_top_c, 0])
    bot_bg = _gel_bg_image(
        pw, ph, base_rgb=(26, 40, 46), grain_std=4.8, seed=seed + 17,
        wells_x_fracs=lane_x_fracs,
    ).move_to([ox, y_bot_c, 0])

    top_border = Rectangle(width=pw, height=ph, stroke_color="#5B6576", stroke_width=2.2,
                           fill_opacity=0).move_to([ox, y_top_c, 0])
    bot_border = Rectangle(width=pw, height=ph, stroke_color="#587C84", stroke_width=2.2,
                           fill_opacity=0).move_to([ox, y_bot_c, 0])
    top_border.layout_ok = True
    bot_border.layout_ok = True

    top_lbl = T(top_title, size=26, color=PHOS_COL, weight=BOLD).next_to(top_border, UP, buff=0.14).align_to(top_border, LEFT)
    bot_lbl = T(bot_title, size=26, color=PALE_TEAL, weight=BOLD).next_to(bot_border, UP, buff=0.14).align_to(bot_border, LEFT)

    lane_l_hdr = T(lane_labels[0], size=26, color=TEXT, weight=BOLD).move_to([lane_lx, top_border.get_top()[1] + 0.72, 0])
    lane_r_hdr = T(lane_labels[1], size=26, color=TEXT, weight=BOLD).move_to([lane_rx, top_border.get_top()[1] + 0.72, 0])

    # Subtle vertical lane divider line (very faint) for instant well-to-well alignment
    div_top = DashedLine([ox, top_border.get_top()[1] - 0.14, 0], [ox, top_border.get_bottom()[1] + 0.10, 0],
                         color="#4B5565", stroke_width=1.4, dash_length=0.08)
    div_bot = DashedLine([ox, bot_border.get_top()[1] - 0.14, 0], [ox, bot_border.get_bottom()[1] + 0.10, 0],
                         color="#4A6B73", stroke_width=1.4, dash_length=0.08)
    div_top.layout_ok = True
    div_bot.layout_ok = True

    grp = Group(top_bg, bot_bg, div_top, div_bot, top_border, bot_border,
                top_lbl, bot_lbl, lane_l_hdr, lane_r_hdr)

    # Optional faint unnumbered size tick marks along far left margin
    ticks = VGroup()
    if show_size_ticks:
        for base_y in (y_top_c, y_bot_c):
            for frac in (0.28, 0.50, 0.72):
                ty = base_y + (0.5 - frac) * ph
                tk = Line([ox - pw / 2 - 0.14, ty, 0], [ox - pw / 2 - 0.02, ty, 0],
                          color=CROWD_COL, stroke_width=2.0)
                tk.layout_ok = True
                ticks.add(tk)
        size_lbl = T("size", size=22, color=TEXT).move_to([ox - pw / 2 - 0.56, y_bot_c, 0])
        ticks.add(size_lbl)
        grp.add(ticks)

    grp.top_bg = top_bg
    grp.bot_bg = bot_bg
    grp.top_border = top_border
    grp.bot_border = bot_border
    grp.top_lbl = top_lbl
    grp.bot_lbl = bot_lbl
    grp.lane_l_hdr = lane_l_hdr
    grp.lane_r_hdr = lane_r_hdr
    grp.lane_lx = lane_lx
    grp.lane_rx = lane_rx
    grp.y_top_c = y_top_c
    grp.y_bot_c = y_bot_c
    grp.pw = pw
    grp.ph = ph
    grp.ox = ox
    grp.oy = oy
    grp.ticks = ticks
    return grp


def make_col_gel_with_bands(origin=(-1.45, -0.20, 0), show_numbers=False, show_units=True):
    """Exact College two-panel gel readout shared across s06-s09 (Lane A: 8/4, Lane B: 6/2)."""
    gel = make_two_panel_gel(
        origin=origin,
        pw=5.35, ph=1.80, gap_y=0.60,
        top_title="phosphate signal",
        bot_title="substrate signal",
        lane_labels=("Lane A", "Lane B"),
        show_wells=True,
        show_size_ticks=True,
        free_atp_alpha=0.22,
        seed=51,
    )
    # Substrate height = middle third of each panel
    y_sub_top = gel.y_top_c - 0.04
    y_sub_bot = gel.y_bot_c - 0.04

    # Lane A: brighter AMBER (8), thicker PALE TEAL (4)
    pa_band = _feathered_band_image(1.62, 0.58, intensity=1.00, seed=201, amber_glow=True, thickness=1.05).move_to([gel.lane_lx, y_sub_top, 0])
    sa_band = _feathered_band_image(1.62, 0.68, intensity=0.96, seed=202, amber_glow=False, thickness=1.22).move_to([gel.lane_lx, y_sub_bot, 0])

    # Lane B: dimmer AMBER (6), thinner PALE TEAL (2)
    pb_band = _feathered_band_image(1.62, 0.52, intensity=0.58, seed=203, amber_glow=True, thickness=0.92).move_to([gel.lane_rx, y_sub_top, 0])
    sb_band = _feathered_band_image(1.62, 0.44, intensity=0.80, seed=204, amber_glow=False, thickness=0.72).move_to([gel.lane_rx, y_sub_bot, 0])

    # Small crisp tick marks + large numbers beside each band (inside each panel, clear of band)
    n_pa = M("8", size=32, color=PHOS_COL).move_to([gel.lane_lx + 1.00, y_sub_top, 0])
    n_sa = M("4", size=32, color=PALE_TEAL).move_to([gel.lane_lx + 1.00, y_sub_bot, 0])
    n_pb = M("6", size=32, color=PHOS_COL).move_to([gel.lane_rx + 1.00, y_sub_top, 0])
    n_sb = M("2", size=32, color=PALE_TEAL).move_to([gel.lane_rx + 1.00, y_sub_bot, 0])

    units = T("arbitrary signal units", size=24, color=TEXT).move_to([gel.ox, gel.top_border.get_top()[1] + 1.12, 0])

    gel.add(pa_band, pb_band, sa_band, sb_band)
    if show_units:
        gel.add(units)
    if show_numbers:
        gel.add(n_pa, n_sa, n_pb, n_sb)

    gel.pa_band, gel.pb_band = pa_band, pb_band
    gel.sa_band, gel.sb_band = sa_band, sb_band
    gel.n_pa, gel.n_sa, gel.n_pb, gel.n_sb = n_pa, n_sa, n_pb, n_sb
    gel.y_sub_top, gel.y_sub_bot = y_sub_top, y_sub_bot
    gel.units = units
    return gel


def make_formula_div(center=(3.95, 0.85, 0)):
    """Clean division formula: 'phosphate signal ÷ substrate signal'."""
    num = T("phosphate signal", size=26, color=PHOS_COL, weight=BOLD)
    div_sign = T("÷", size=36, color=TEXT, weight=BOLD)
    den = T("substrate signal", size=26, color=PALE_TEAL, weight=BOLD)
    return VGroup(num, div_sign, den).arrange(DOWN, buff=0.14).move_to(center)


def make_question_card_right(center=(3.95, -1.35, 0), width=4.35):
    """Clean crisp question card below the formula in the right third."""
    txt = T("More phosphate per\nsubstrate molecule?", size=26, color=GOLD, weight=BOLD,
            line_spacing=0.92).move_to(center)
    box = RoundedRectangle(corner_radius=0.16, width=width, height=1.32,
                           stroke_color=GOLD, stroke_width=2.8,
                           fill_color=GOLD, fill_opacity=0.10).move_to(center)
    return VGroup(box, txt)


def make_control_gel_strip(cx, oy=-0.45, pw=3.65, ph=1.38, gap_y=0.58, seed=80):
    """Cropped two-strip gel panel matching s04-s09 palette & grain (no wells, ticks, free ATP)."""
    y_top_c = oy + ph / 2 + gap_y / 2
    y_bot_c = oy - ph / 2 - gap_y / 2
    top_bg = _gel_bg_image(pw, ph, base_rgb=(22, 26, 33), grain_std=5.2, seed=seed).move_to([cx, y_top_c, 0])
    bot_bg = _gel_bg_image(pw, ph, base_rgb=(26, 40, 46), grain_std=4.8, seed=seed + 9).move_to([cx, y_bot_c, 0])
    top_b = Rectangle(width=pw, height=ph, stroke_color="#5B6576", stroke_width=2.2, fill_opacity=0).move_to([cx, y_top_c, 0])
    bot_b = Rectangle(width=pw, height=ph, stroke_color="#587C84", stroke_width=2.2, fill_opacity=0).move_to([cx, y_bot_c, 0])
    top_b.layout_ok = True
    bot_b.layout_ok = True
    top_lbl = T("phosphate signal", size=24, color=PHOS_COL, weight=BOLD).next_to(top_b, UP, buff=0.12).align_to(top_b, LEFT)
    bot_lbl = T("substrate signal", size=24, color=PALE_TEAL, weight=BOLD).next_to(bot_b, UP, buff=0.12).align_to(bot_b, LEFT)
    g = Group(top_bg, bot_bg, top_b, bot_b, top_lbl, bot_lbl)
    g.y_top_c, g.y_bot_c = y_top_c, y_bot_c
    g.top_b, g.bot_b = top_b, bot_b
    g.cx = cx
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
        stamp_lbl.add_updater(lambda m: m.next_to(stamp, LEFT, buff=0.35))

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
        atp1 = make_atp(scale=0.92, labeled=False).move_to([4.2, 0.55, 0])
        atp2 = make_atp(scale=0.72, labeled=False).move_to([4.8, -0.05, 0])
        self.play(
            atp1.animate.move_to([0.55, 0.25, 0]),
            atp2.animate.move_to([-0.52, -1.85, 0]),
            run_time=0.9,
        )
        atp_lbl = T("ATP", size=28, color=SILVER_COL, weight=BOLD).move_to([3.35, 0.25, 0])
        atp_arr = Arrow(atp_lbl.get_left() + LEFT * 0.08, [1.35, 0.25, 0],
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

        # Reaction tube at center-left (from s03) with subtle drifting particles
        tube = make_test_tube(width=3.15, height=4.25, center=(-1.15, -0.25, 0), liquid_frac=0.72)
        parts = make_tube_particles(tube, n=14, seed=29)
        kin = make_kinase(scale=0.88, color=KINASE_COL).move_to([-1.80, -0.25, 0])
        sub = make_substrate(width=1.42, height=0.40, color=SUBSTRATE_COL).move_to([-0.68, -1.25, 0])
        atp = make_atp(scale=0.88, labeled=True).move_to([-0.70, 0.28, 0])
        self.add(tube, parts, kin, sub, atp)

        # On 'moves ATP's labeled end phosphate onto the substrate'
        self.at("moves")
        self.play(
            sub.animate.move_to([-0.68, -0.25, 0]),
            atp.animate.move_to([-0.70, 0.22, 0]),
            run_time=0.95,
        )
        end_bead = atp.beads[-1].copy()
        end_dot = atp.label_dot.copy()
        end_group = VGroup(end_bead, end_dot)
        carrier_left = make_atp(scale=0.88, labeled=False, three_beads=False).move_to(atp.get_center() + LEFT * 0.14)
        self.remove(atp)
        self.add(carrier_left, end_group)
        self.play(
            end_group.animate(path_arc=-0.42).move_to(sub.get_top() + UP * 0.08),
            carrier_left.animate.move_to([-0.88, 0.44, 0]),
            run_time=1.05,
        )

        # On 'A gel sorts proteins by size': build real-looking two-panel gel readout across center
        self.at("a gel sorts")
        parts.clear_updaters()
        gel = make_two_panel_gel(
            origin=(0.45, -0.45, 0),
            pw=5.85, ph=1.88, gap_y=0.62,
            top_title="label (phosphate signal)",
            bot_title="total protein",
            lane_labels=("no kinase", "active kinase"),
            show_wells=True,
            show_size_ticks=False,
            free_atp_alpha=0.0,
            seed=42,
        )
        # Fade tube out smoothly as the gel appears (zero overlap between tube and gel labels)
        self.play(
            FadeOut(tube), FadeOut(parts), FadeOut(kin),
            FadeOut(sub), FadeOut(end_group), FadeOut(carrier_left),
            run_time=0.35,
        )
        gel.lane_l_hdr.shift(UP * 0.10)
        gel.lane_r_hdr.shift(UP * 0.10)
        self.play(FadeIn(gel), run_time=0.75)

        # Faint downward dashed arrow labeled 'by size' beside the gel + free ATP streaking fast
        self.at("free atp runs")
        arr_x = gel.ox + gel.pw / 2 + 0.55
        size_arrow = DashedLine([arr_x, gel.top_border.get_top()[1] - 0.15, 0],
                                [arr_x, gel.bot_border.get_bottom()[1] + 0.25, 0],
                                color=CROWD_COL, stroke_width=2.8, dash_length=0.14)
        size_tip = Triangle(color=CROWD_COL, fill_color=CROWD_COL, fill_opacity=1.0).scale(0.11).rotate(PI).move_to(size_arrow.get_end())
        size_lbl = T("by size", size=24, color=TEXT, weight=BOLD).next_to(size_arrow, RIGHT, buff=0.16)
        atp_start_y = gel.top_border.get_top()[1] - 0.26
        atp_end_y = gel.top_border.get_bottom()[1] + 0.16
        atp_l = _feathered_band_image(1.45, 0.26, intensity=0.95, seed=301, amber_glow=True, thickness=0.68).move_to([gel.lane_lx, atp_start_y, 0])
        atp_r = _feathered_band_image(1.45, 0.26, intensity=0.95, seed=302, amber_glow=True, thickness=0.68).move_to([gel.lane_rx, atp_start_y, 0])
        atp_lbl = T("free ATP", size=24, color=PHOS_COL, weight=BOLD).next_to(gel.top_border, RIGHT, buff=0.22).set_y(atp_end_y)

        self.play(Create(size_arrow), FadeIn(size_tip), FadeIn(size_lbl), FadeIn(atp_l), FadeIn(atp_r), run_time=0.35)
        self.play(
            atp_l.animate.move_to([gel.lane_lx, atp_end_y, 0]),
            atp_r.animate.move_to([gel.lane_rx, atp_end_y, 0]),
            run_time=1.05,
            rate_func=rush_into,
        )
        self.play(FadeIn(atp_lbl), FadeOut(size_arrow), FadeOut(size_tip), FadeOut(size_lbl), run_time=0.45)

        # Highlight top and bottom panels in sync with narration
        top_hl = Rectangle(width=gel.pw + 0.08, height=gel.ph + 0.08,
                           stroke_color=PHOS_COL, stroke_width=4.0,
                           fill_opacity=0).move_to(gel.top_border)
        top_hl.layout_ok = True
        bot_hl = Rectangle(width=gel.pw + 0.08, height=gel.ph + 0.08,
                           stroke_color=PALE_TEAL, stroke_width=4.0,
                           fill_opacity=0).move_to(gel.bot_border)
        bot_hl.layout_ok = True

        self.at("the top picture")
        self.play(FadeIn(top_hl), gel.top_lbl.animate.scale(1.12), run_time=0.5)
        self.at("only the label")
        self.play(
            top_hl.animate.set_stroke(width=6.2),
            gel.top_lbl.animate.scale(1.06),
            rate_func=there_and_back,
            run_time=0.85,
        )
        self.play(FadeOut(top_hl), gel.top_lbl.animate.scale(1.0 / 1.12), run_time=0.45)

        self.at("the bottom shows")
        self.play(FadeIn(bot_hl), gel.bot_lbl.animate.scale(1.12), run_time=0.5)
        self.at("the protein")
        self.play(
            bot_hl.animate.set_stroke(width=6.2),
            gel.bot_lbl.animate.scale(1.06),
            rate_func=there_and_back,
            run_time=0.85,
        )
        self.play(FadeOut(bot_hl), gel.bot_lbl.animate.scale(1.0 / 1.12), run_time=0.45)

        # Substrate and upper kinase vertical heights inside each panel
        y_sub_top = gel.y_top_c - 0.04
        y_sub_bot = gel.y_bot_c - 0.04
        y_kin_bot = gel.y_bot_c + 0.44

        # On 'With no kinase, the substrate stays dark up top'
        self.at("with no kinase")
        nk_tick_t = Line([gel.lane_lx, gel.top_border.get_top()[1] + 0.02, 0],
                         [gel.lane_lx, gel.top_border.get_top()[1] + 0.16, 0], color=PALE_TEAL, stroke_width=2.6)
        nk_tick_b = Line([gel.lane_lx, gel.bot_border.get_bottom()[1] - 0.14, 0],
                         [gel.lane_lx, gel.bot_border.get_bottom()[1] - 0.02, 0], color=PALE_TEAL, stroke_width=2.6)
        nk_sub_prot = _feathered_band_image(1.68, 0.48, intensity=0.90, seed=310, amber_glow=False, thickness=0.95).move_to([gel.lane_lx, y_sub_bot, 0])
        dark_brk = DashedVMobject(
            RoundedRectangle(corner_radius=0.06, width=1.65, height=0.40,
                             stroke_color=CROWD_COL, stroke_width=2.2).move_to([gel.lane_lx, y_sub_top, 0]),
            num_dashes=18,
        )
        dark_lbl = T("dark", size=24, color=TEXT, weight=BOLD).next_to(dark_brk, UP, buff=0.08)
        self.play(Create(nk_tick_t), Create(nk_tick_b), FadeIn(nk_sub_prot), run_time=0.6)
        self.play(Create(dark_brk), FadeIn(dark_lbl), run_time=0.55)

        # On 'With active kinase, it lights up'
        self.at("with active kinase")
        ak_sub_prot = _feathered_band_image(1.68, 0.48, intensity=0.90, seed=311, amber_glow=False, thickness=0.95).move_to([gel.lane_rx, y_sub_bot, 0])
        # Fainter separate unlabeled PALE TEAL band higher up (no 'kinase' text label)
        ak_upper_prot = _feathered_band_image(1.52, 0.38, intensity=0.52, seed=312, amber_glow=False, thickness=0.80).move_to([gel.lane_rx, y_kin_bot, 0])
        # Lit glowing AMBER-core substrate band directly above
        ak_sub_lit = _feathered_band_image(1.78, 0.56, intensity=1.00, seed=313, amber_glow=True, thickness=1.02).move_to([gel.lane_rx, y_sub_top, 0])
        # Vertical alignment guide down the active kinase lane
        align_guide = DashedLine([gel.lane_rx, y_sub_top - 0.16, 0], [gel.lane_rx, y_sub_bot + 0.16, 0],
                                 color=PHOS_COL, stroke_width=2.2, dash_length=0.10)
        align_guide.layout_ok = True
        # Matching left-margin 'substrate' ticks on both panels
        sub_tick_t = Line([gel.top_border.get_left()[0] - 0.16, y_sub_top, 0],
                          [gel.top_border.get_left()[0] - 0.02, y_sub_top, 0], color=SUBSTRATE_COL, stroke_width=3.0)
        sub_tick_b = Line([gel.bot_border.get_left()[0] - 0.16, y_sub_bot, 0],
                          [gel.bot_border.get_left()[0] - 0.02, y_sub_bot, 0], color=SUBSTRATE_COL, stroke_width=3.0)
        sub_lbl_t = T("substrate", size=24, color=SUBSTRATE_COL, weight=BOLD).next_to(sub_tick_t, LEFT, buff=0.12)
        sub_lbl_b = T("substrate", size=24, color=SUBSTRATE_COL, weight=BOLD).next_to(sub_tick_b, LEFT, buff=0.12)

        self.play(
            FadeIn(ak_sub_prot), FadeIn(ak_upper_prot),
            FadeIn(sub_tick_t), FadeIn(sub_lbl_t),
            FadeIn(sub_tick_b), FadeIn(sub_lbl_b),
            run_time=0.55,
        )
        self.play(FadeIn(ak_sub_lit), Create(align_guide), run_time=0.65)

        # On 'phosphate moved onto it', GREEN check pops beside the lit band
        self.at("phosphate moved")
        chk = T("✓", size=38, color=CHECK_COL, weight=BOLD).move_to([gel.top_border.get_right()[0] + 0.36, y_sub_top, 0])
        self.play(GrowFromCenter(chk), run_time=0.4)

        self.finish()


class S06ColReadout(SpokenScene):
    def construct(self):
        # Start on High school so Hex hops up to College on "how do you"
        badge = level_badge(1)
        carry_band = _feathered_band_image(1.75, 0.46, intensity=0.92, seed=401, amber_glow=True, thickness=0.95).move_to([-0.8, 0.0, 0])
        carry_lbl = T("gel band", size=28, color=PHOS_COL, weight=BOLD).next_to(carry_band, DOWN, buff=0.22)
        self.add(badge, carry_band, carry_lbl, scope_tag("schematic"))

        self.at("how do you")
        hop_badge(self, badge, 2)

        # Briefly show two TEAL substrate stacks (short vs tall), each molecule carrying one AMBER dot
        def stack_of(n, cx, y_base):
            st = VGroup()
            for i in range(n):
                bar = make_substrate(width=1.42, height=0.28, color=SUBSTRATE_COL).move_to([cx, y_base + i * 0.36, 0])
                dot = Circle(radius=0.075, stroke_width=0, fill_color=PHOS_COL, fill_opacity=1.0).move_to(bar.get_right() + LEFT * 0.24)
                dot.layout_ok = True
                st.add(VGroup(bar, dot))
            return st

        short_st = stack_of(2, -2.55, -1.40)
        tall_st = stack_of(5, 0.75, -1.40)
        s_band = _feathered_band_image(1.65, 0.48, intensity=0.52, seed=402, amber_glow=True, thickness=0.92).move_to([-2.55, 1.32, 0])
        t_band = _feathered_band_image(1.78, 0.56, intensity=1.00, seed=403, amber_glow=True, thickness=1.05).move_to([0.75, 1.32, 0])
        st_lbl_s = T("less substrate", size=26, color=SUBSTRATE_COL, weight=BOLD).next_to(short_st, DOWN, buff=0.22)
        st_lbl_t = T("more substrate", size=26, color=SUBSTRATE_COL, weight=BOLD).next_to(tall_st, DOWN, buff=0.22)

        self.at("brightens with")
        self.play(FadeOut(carry_lbl), FadeOut(carry_band), FadeIn(s_band), FadeIn(short_st), FadeIn(st_lbl_s), run_time=0.6)

        self.at("more substrate")
        self.play(FadeIn(tall_st), FadeIn(t_band), FadeIn(st_lbl_t), run_time=0.65)
        self.play(t_band.animate.scale(1.14), rate_func=there_and_back, run_time=0.55)

        # On 'So measure the substrate band too': stacks clear, real-looking two-panel gel builds
        self.at("measure the substrate")
        gel = make_col_gel_with_bands(origin=(-1.45, -0.22, 0), show_numbers=False, show_units=False)
        self.play(
            FadeOut(short_st), FadeOut(tall_st), FadeOut(s_band), FadeOut(t_band),
            FadeOut(st_lbl_s), FadeOut(st_lbl_t),
            FadeIn(gel),
            run_time=0.85,
        )

        # On 'divide phosphate signal by substrate signal': formula builds in right third (NO graph!)
        self.at("divide phosphate signal")
        formula = make_formula_div(center=(3.95, 0.35, 0))
        self.play(FadeIn(formula, shift=UP * 0.15), run_time=0.65)

        self.finish()


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        gel = make_col_gel_with_bands(origin=(-1.45, -0.22, 0), show_numbers=False, show_units=True)
        formula = make_formula_div(center=(3.95, 0.85, 0))
        self.add(badge, gel, formula, scope_tag("schematic"))

        # Each number pops in on its spoken cue with a gentle pulse on that band
        self.at("8")
        self.play(FadeIn(gel.n_pa, scale=1.2), gel.pa_band.animate.scale(1.08), run_time=0.35)
        self.play(gel.pa_band.animate.scale(1 / 1.08), run_time=0.25)

        self.at("4")
        self.play(FadeIn(gel.n_sa, scale=1.2), gel.sa_band.animate.scale(1.08), run_time=0.35)
        self.play(gel.sa_band.animate.scale(1 / 1.08), run_time=0.25)

        self.at("6")
        self.play(FadeIn(gel.n_pb, scale=1.2), gel.pb_band.animate.scale(1.08), run_time=0.35)
        self.play(gel.pb_band.animate.scale(1 / 1.08), run_time=0.25)

        self.at("2")
        self.play(FadeIn(gel.n_sb, scale=1.2), gel.sb_band.animate.scale(1.08), run_time=0.35)
        self.play(gel.sb_band.animate.scale(1 / 1.08), run_time=0.25)

        # Crisp question card below the formula in the right third
        self.at("which has more")
        q_card = make_question_card_right(center=(3.95, -1.25, 0))
        self.play(FadeIn(q_card, shift=UP * 0.12), run_time=0.5)

        self.finish()


class S08Pause(PredictPause):
    QUESTION = "More phosphate per substrate molecule?"
    RING_AT = (5.75, -2.55, 0)
    SECONDS = 4.5

    def backdrop(self):
        badge = level_badge(2)
        gel = make_col_gel_with_bands(origin=(-1.45, -0.22, 0), show_numbers=True, show_units=True)
        formula = make_formula_div(center=(3.95, 0.85, 0))
        q_card = make_question_card_right(center=(3.95, -1.25, 0))
        return Group(badge, gel, formula, q_card, scope_tag("schematic"))

    def construct(self):
        self.add(self.backdrop())
        ring, run = countdown(self.SECONDS, center=self.RING_AT)
        self.add(ring)
        self.play(run)
        self.finish()


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        gel = make_col_gel_with_bands(origin=(-1.45, -0.22, 0), show_numbers=True, show_units=True)
        formula = make_formula_div(center=(3.95, 1.35, 0))
        tag_lbl = T("relative signal ratios", size=24, color=TEXT, weight=BOLD).move_to([3.95, -0.02, 0])
        self.add(badge, gel, formula, tag_lbl, scope_tag("schematic"))

        # Computed equations built on each spoken number
        ratio_a = 8 / 4
        ratio_b = 6 / 2
        eq_a = M(f"Lane A: 8 ÷ 4 = {ratio_a:.0f}", size=30, color=TEXT).move_to([3.95, -0.78, 0])
        eq_b = M(f"Lane B: 6 ÷ 2 = {ratio_b:.0f}", size=30, color=CHECK_COL).move_to([3.95, -1.58, 0])

        self.at("lane a is")
        self.play(FadeIn(eq_a, shift=UP * 0.1), run_time=0.45)

        self.at("lane b is")
        self.play(FadeIn(eq_b, shift=UP * 0.1), run_time=0.45)

        # Crisp GREEN vertical highlight frame wrapping both of Lane B's aligned gel bands + its equation
        b_frame = RoundedRectangle(corner_radius=0.14, width=2.04, height=4.44,
                                   stroke_color=CHECK_COL, stroke_width=3.6,
                                   fill_opacity=0).move_to([gel.lane_rx + 0.14, gel.oy, 0])
        b_frame.layout_ok = True
        eq_b_box = SurroundingRectangle(eq_b, color=CHECK_COL, stroke_width=3.2,
                                        buff=0.14, corner_radius=0.12)
        eq_b_box.layout_ok = True
        self.play(Create(b_frame), Create(eq_b_box), run_time=0.55)

        self.at("so lane b")
        self.play(
            eq_b.animate.scale(1.08),
            b_frame.animate.set_stroke(width=5.5),
            rate_func=there_and_back,
            run_time=0.7,
        )

        # On 'though Lane A looked brighter', pulse Lane A's bright AMBER phosphate band & thick PALE TEAL '4' band with separate brackets
        self.at("though lane a")
        brk_x = gel.lane_lx - 0.94
        brk_top = VGroup(
            Line([brk_x, gel.y_sub_top + 0.28, 0], [brk_x, gel.y_sub_top - 0.28, 0],
                 color=PHOS_COL, stroke_width=3.2),
            Line([brk_x, gel.y_sub_top + 0.28, 0], [brk_x + 0.16, gel.y_sub_top + 0.28, 0],
                 color=PHOS_COL, stroke_width=3.2),
            Line([brk_x, gel.y_sub_top - 0.28, 0], [brk_x + 0.16, gel.y_sub_top - 0.28, 0],
                 color=PHOS_COL, stroke_width=3.2),
        )
        brk_bot = VGroup(
            Line([brk_x, gel.y_sub_bot + 0.34, 0], [brk_x, gel.y_sub_bot - 0.34, 0],
                 color=PHOS_COL, stroke_width=3.2),
            Line([brk_x, gel.y_sub_bot + 0.34, 0], [brk_x + 0.16, gel.y_sub_bot + 0.34, 0],
                 color=PHOS_COL, stroke_width=3.2),
            Line([brk_x, gel.y_sub_bot - 0.34, 0], [brk_x + 0.16, gel.y_sub_bot - 0.34, 0],
                 color=PHOS_COL, stroke_width=3.2),
        )
        a_bracket = VGroup(brk_top, brk_bot)
        self.play(FadeIn(a_bracket), run_time=0.25)
        for _ in range(2):
            self.play(
                gel.pa_band.animate.scale(1.14),
                gel.sa_band.animate.scale(1.14),
                gel.n_sa.animate.scale(1.16),
                rate_func=there_and_back,
                run_time=0.60,
            )

        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        # Start on College so Hex hops up to Graduate on "what could fool"
        badge = level_badge(2)
        gel_prev = make_col_gel_with_bands(origin=(-1.45, -0.22, 0), show_numbers=True, show_units=True)
        self.add(badge, gel_prev, scope_tag("schematic"))

        self.at("what could fool")
        hop_badge(self, badge, 3)

        # Two generous side-by-side cropped two-strip gel columns
        l_cx, r_cx = -2.55, 2.75
        l_strip = make_control_gel_strip(l_cx, oy=-0.78, pw=3.80, ph=1.30, gap_y=0.56, seed=81)
        r_strip = make_control_gel_strip(r_cx, oy=-0.78, pw=3.80, ph=1.30, gap_y=0.56, seed=92)

        # Inline schematic icons beside headers (clear of both badge rails above and 'phosphate signal' below)
        l_kin_icon = make_kinase(scale=0.35, color=KINASE_COL, active=False)
        l_sub_icon = make_substrate(width=0.62, height=0.19, color=SUBSTRATE_COL)
        l_hdr_txt = T("inactivated kinase", size=25, color=KINASE_COL, weight=BOLD)
        l_hdr = VGroup(l_kin_icon, l_sub_icon, l_hdr_txt).arrange(RIGHT, buff=0.12).move_to([l_cx, 1.62, 0])

        r_kin_icon = make_kinase(scale=0.35, color=KINASE_COL, active=True)
        r_sub_icon = make_substrate(width=0.62, height=0.19, color=SUBSTRATE_COL, known=True)
        r_hdr_txt = T("known substrate", size=25, color=SUBSTRATE_COL, weight=BOLD)
        r_hdr = VGroup(r_kin_icon, r_sub_icon, r_hdr_txt).arrange(RIGHT, buff=0.12).move_to([r_cx, 1.62, 0])

        # Bottom 'substrate signal' PALE TEAL bands in both columns (confirming protein loaded)
        l_sub_band = _feathered_band_image(1.92, 0.50, intensity=0.92, seed=501, amber_glow=False, thickness=0.96).move_to([l_cx, l_strip.y_bot_c, 0])
        r_sub_band = _feathered_band_image(1.92, 0.50, intensity=0.92, seed=502, amber_glow=False, thickness=0.96).move_to([r_cx, r_strip.y_bot_c, 0])

        self.at("inactivated kinase")
        self.play(FadeOut(gel_prev, scale=0.80, shift=LEFT * 0.4), run_time=0.45)
        self.play(FadeIn(l_hdr), FadeIn(l_strip), FadeIn(l_sub_band), run_time=0.55)

        self.at("stay dark")
        l_exp_lbl = T("✓ expected: dark", size=26, color=CHECK_COL, weight=BOLD).next_to(l_strip.bot_b, DOWN, buff=0.22)
        self.play(FadeIn(l_exp_lbl, scale=1.08), run_time=0.45)

        # On 'A signal can flag a contaminating kinase': unexpected AMBER band inside dashed CORAL warning box
        self.at("a signal can flag")
        l_warn_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.10, width=2.24, height=0.68,
                             stroke_color=WARN_COL, stroke_width=3.2).move_to([l_cx, l_strip.y_top_c, 0]),
            num_dashes=22,
        )
        l_bad_band = _feathered_band_image(1.92, 0.54, intensity=0.98, seed=503, amber_glow=True, thickness=0.98).move_to([l_cx, l_strip.y_top_c, 0])
        l_warn_lbl = T("contaminating kinase?", size=25, color=WARN_COL, weight=BOLD).next_to(l_strip.bot_b, DOWN, buff=0.22)
        self.play(
            swap(l_exp_lbl, l_warn_lbl, run_time=0.35),
            FadeIn(l_bad_band),
            Create(l_warn_box),
            run_time=0.55,
        )
        self.play(l_bad_band.animate.set_opacity(0.32), rate_func=there_and_back, run_time=0.50)

        # Right column: active kinase + known substrate
        self.at("with active kinase")
        r_lit_band = _feathered_band_image(1.92, 0.56, intensity=1.00, seed=504, amber_glow=True, thickness=1.02).move_to([r_cx, r_strip.y_top_c, 0])
        self.play(FadeIn(r_hdr), FadeIn(r_strip), FadeIn(r_sub_band), FadeIn(r_lit_band), run_time=0.65)

        self.at("light up")
        r_exp_lbl = T("✓ expected: lit", size=26, color=CHECK_COL, weight=BOLD).next_to(r_strip.bot_b, DOWN, buff=0.22)
        self.play(FadeIn(r_exp_lbl, scale=1.08), run_time=0.45)

        # On 'If it stays dark': lit band goes dark inside dashed CORAL warning box
        self.at("if it stays dark")
        r_warn_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.10, width=2.24, height=0.68,
                             stroke_color=WARN_COL, stroke_width=3.2).move_to([r_cx, r_strip.y_top_c, 0]),
            num_dashes=22,
        )
        r_warn_lbl = T("reaction failed?", size=25, color=WARN_COL, weight=BOLD).next_to(r_strip.bot_b, DOWN, buff=0.22)
        self.play(
            swap(r_exp_lbl, r_warn_lbl, run_time=0.35),
            FadeOut(r_lit_band),
            Create(r_warn_box),
            run_time=0.55,
        )

        self.finish()


class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge, scope_tag("schematic"))

        # Left third: glass test tube from s02-s03 with subtle drifting particles
        tube = make_test_tube(width=2.55, height=3.85, center=(-3.75, -0.35, 0), liquid_frac=0.72)
        t_parts = make_tube_particles(tube, n=12, seed=61)
        l_kin = make_kinase(scale=0.66, color=KINASE_COL).move_to([-4.22, -0.20, 0])
        l_sub = make_substrate(width=1.22, height=0.34, color=SUBSTRATE_COL).move_to([-3.42, -1.10, 0])
        l_tag = make_phosphate_tag(radius=0.12, color=PHOS_COL).move_to(l_kin.get_right() + UP * 0.22)
        t_lbl = T("in the tube", size=28, color=TEXT, weight=BOLD).next_to(tube, DOWN, buff=0.20)
        can_lbl = T("✓ can tag", size=26, color=CHECK_COL, weight=BOLD).move_to([-3.75, 1.92, 0])

        # Right third: schematic living cell from s00 (~55% frame height, NO compartment walls, NO purple enzymes)
        cell_c = np.array([3.35, -0.25, 0.0])
        cell = make_cell_outline(radius=2.25, center=cell_c)
        crowd = make_crowd(n=24, seed=71, rx=2.05, ry=1.55, center=cell_c)
        r_kin = make_kinase(scale=0.56, color=KINASE_COL).move_to(cell_c + LEFT * 0.68 + UP * 0.15)
        r_sub = make_substrate(width=1.12, height=0.32, color=SUBSTRATE_COL).move_to(cell_c + RIGHT * 0.48 + DOWN * 0.28)
        c_lbl = T("in living cells", size=28, color=TEXT, weight=BOLD).next_to(cell, DOWN, buff=0.22)
        conf_lbl = T("confirm here", size=26, color=SUBSTRATE_COL, weight=BOLD).move_to([cell_c[0], 2.25, 0])

        # Center dashed horizontal bridge with bold ≠ ('not automatic') flipping to '?'
        bridge_l = DashedLine([-2.22, -0.30, 0], [-0.92, -0.30, 0], color=CROWD_COL, stroke_width=3.0, dash_length=0.12)
        bridge_r = DashedLine([0.18, -0.30, 0], [0.95, -0.30, 0], color=CROWD_COL, stroke_width=3.0, dash_length=0.12)
        neq_chip = chip("≠", color=TEXT, size=42, pad=0.18, fill_opacity=0.16).move_to([-0.37, -0.30, 0])
        not_auto = T("not automatic", size=24, color=TEXT, weight=BOLD).next_to(neq_chip, DOWN, buff=0.20)
        q_chip = chip("?", color=PHOS_COL, size=42, pad=0.18, fill_opacity=0.22).move_to([-0.37, -0.30, 0])

        self.add(tube, t_parts, l_kin, l_sub, l_tag, t_lbl,
                 cell, crowd, r_kin, r_sub, c_lbl)

        self.at("can tag")
        self.play(
            l_tag.animate(path_arc=-0.4).move_to(l_sub.get_top() + UP * 0.13),
            FadeIn(can_lbl, scale=1.08),
            run_time=0.65,
        )

        self.at("not cell behavior")
        self.play(
            Create(bridge_l), Create(bridge_r),
            FadeIn(neq_chip, scale=1.15), FadeIn(not_auto),
            run_time=0.55,
        )

        self.at("confirm it in living cells")
        self.play(
            swap(neq_chip, q_chip, run_time=0.4),
            FadeIn(conf_lbl, shift=UP * 0.1),
            run_time=0.55,
        )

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
