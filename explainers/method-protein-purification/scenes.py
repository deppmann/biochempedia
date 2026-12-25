# =============================================================================
# PLAN & COLOUR MAP — "Protein Purification and Column Chromatography"
# =============================================================================
# COLOUR MAP (one colour per concept, strictly kept across every scene):
#   C_TARGET  = TEAL (#3FB8C0)    — target protein molecules (fixed notched bean shape)
#   C_OTHER   = GREY (#9AA0A6)    — other (contaminating) proteins of varied sizes
#   C_BEAD    = WHITE (#FFFFFF)   — bead bodies in chromatography columns
#   C_LIQUID  = BLUE (#58C4DD)    — aqueous liquid / column buffer flow
#   C_CHARGE  = ORANGE (#F48C06)  — charge marks (+ or −) and free salt ions
#   C_BAIT    = GOLD (#D4A843)    — bait sites on beads and free competing bait
#   C_ASSAY   = MAGENTA (#E84393) — assay product dots, traces, and activity readouts
#   C_SA      = GREEN (#5CD68D)   — specific activity ONLY (ratio units ÷ mg)
#   C_HELPER  = PURPLE (#8E6CEF)  — helper protein required for the real effect
#   C_WARN    = RED (#EF5350)     — warnings, unexpected signals/retention
#
# ONE WORLD CARRIED:
#   A crowded schematic human cell (hook) opens and spills its mixture into a
#   single tall glass column at center (ion exchange → gel filtration → affinity
#   chromatography). Drops collect in tubes that feed the colorless-tube assay,
#   then the quantitative specific-activity panel and two-row calculation table,
#   then control experiments (no-protein tube, bare-bead column) and purification
#   limits (co-purifying contaminant, stripped helper protein), closing with the
#   full HopLadder beside the crowded cell pouring into a purified tube.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what computes it):
#   s00_g7_hook       : Mixed GRAY/TEAL proteins drift inside cell (fixed-seed velocities);
#                       TEAL targets pulse together while a '?' tube slides in.
#   s02_g7_sort       : Fixed-seed buttons pour from jar through Chute 1 (feature 1) into
#                       keep/discard cups, then keep cup pours through Chute 2 (feature 2),
#                       progressively enriching TEAL share (tracked numerically by counts).
#   s03_hs_charge     : Cell splits open and spills into BLUE flask, pours into tall bead
#                       column with fixed ORANGE '−' beads; '+' proteins bind while uncharged
#                       GRAY flow out; free '+' salt ions crowd '−' sites and release targets.
#   s04_hs_size       : Same column with porous beads; small GRAY proteins actually detour
#                       in and out of bead pores (multi-waypoint paths), delaying them, while
#                       large TEAL/GRAY skip straight through gaps into the early tube.
#   s05_hs_affinity   : Same column with GOLD cup bait; TEAL targets lock onto bait cups,
#                       GRAY wash past into waste (one lingers briefly then washes off), then
#                       free GOLD bait enters and displaces TEAL into the collection tube.
#   s06_hs_assay      : Four clear tubes receive reagent from a dropper; a live timer runs
#                       while computed MAGENTA product dots accumulate inside the target tube
#                       (and faintly in one neighbour) driving a live MAGENTA activity meter.
#   s07_hs_uses       : Three independent neutral icons (medicine vial, antibody test strip,
#                       cheese wedge) pop in one per clause and pulse as named.
#   s08_col_readout   : Live bars driven by ValueTrackers: total activity (units), total
#                       protein (mg, GRAY+TEAL), and computed ratio specific activity = u/mg
#                       driving a live GREEN gauge as the TEAL share grows.
#   s09_col_predict   : Two-row schematic table fills live from narration (1,000 u / 100 mg,
#                       500 u / 5 mg) with proportional MAGENTA/GRAY bars; question card appears.
#   s11_col_answer    : Same table computes 1,000 ÷ 100 = 10 and 500 ÷ 5 = 100 live in GREEN,
#                       then 100 ÷ 10 = 10× tag; MAGENTA 1,000→500 highlights with '½' tag.
#   s12_grad_controls : Control 1: live MAGENTA trace stays flat at background, then dashed
#                       RED trace rises above it. Control 2: TEAL targets flow straight past
#                       bare beads, then dashed RED retention outline holds one on a bead.
#   s13_grad_limits   : Limit 1: GREEN specific-activity curve climbs 3 steps then plateaus
#                       while a GRAY contaminant clings to a TEAL target. Limit 2: column strips
#                       PURPLE helper from TEAL target and live WHITE effect gauge drops low.
#   s14_grad_enabled  : Three independent icons pop in per clause: crystal with reaction arrow,
#                       signal dot docking on receptor cup, test tube with interlocking gears
#                       actively rotating.
#   s15_close         : Corner badge expands into full HopLadder (filling all 4 rungs on cues)
#                       while mixed proteins pour through a column into a TEAL-rich tube and
#                       a small MAGENTA activity meter rises in sync.
# =============================================================================

import numpy as np
from bp_parts import *
from bp_ladder import HopLadder

# Concept colour constants (strictly following the COLOUR MAP above)
C_TARGET = "#3FB8C0"   # TEAL
C_OTHER  = "#9AA0A6"   # GRAY
C_BEAD   = "#F2F4F7"   # WHITE
C_LIQUID = "#58C4DD"   # BLUE
C_CHARGE = "#F48C06"   # ORANGE
C_BAIT   = "#D4A843"   # GOLD
C_ASSAY  = "#E84393"   # MAGENTA
C_SA     = "#5CD68D"   # GREEN
C_HELPER = "#8E6CEF"   # PURPLE
C_WARN   = "#EF5350"   # RED

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ shared helpers
def target_protein(height=0.28, color=C_TARGET, stroke_width=1.8):
    """Fixed rounded bean/notched shape representing one target protein molecule."""
    pts = [
        (-0.55,  0.10), (-0.42,  0.32), (-0.08,  0.36), ( 0.25,  0.32),
        ( 0.52,  0.18), ( 0.58, -0.04), ( 0.44, -0.26), ( 0.22, -0.32),
        ( 0.14, -0.16), ( 0.00, -0.12), (-0.14, -0.16), (-0.22, -0.32),
        (-0.46, -0.24), (-0.58, -0.06),
    ]
    p = Polygon(*[[x, y, 0] for x, y in pts],
                color=color, fill_color=color, fill_opacity=0.92,
                stroke_color=WHITE, stroke_width=stroke_width)
    p.round_corners(radius=0.08)
    p.set_height(height)
    p.layout_ok = True
    return p


def other_protein(radius=0.12, seed=0, shape=None, color=C_OTHER):
    """Generic other protein shape of varied neutral silhouette."""
    if shape is None:
        shape = seed % 3
    if shape == 0:
        m = Circle(radius=radius, fill_color=color, fill_opacity=0.80,
                   stroke_color="#C5CBD1", stroke_width=1.2)
    elif shape == 1:
        m = RoundedRectangle(width=radius * 2.1, height=radius * 1.45,
                             corner_radius=radius * 0.45,
                             fill_color=color, fill_opacity=0.80,
                             stroke_color="#C5CBD1", stroke_width=1.2)
    else:
        m = RegularPolygon(n=5, radius=radius * 1.08,
                           fill_color=color, fill_opacity=0.80,
                           stroke_color="#C5CBD1", stroke_width=1.2)
    m.layout_ok = True
    return m


def charge_badge(sign="+", radius=0.095, color=C_CHARGE):
    """Small circular ORANGE charge mark ('+' or '−')."""
    c = Circle(radius=radius, fill_color=color, fill_opacity=1.0,
               stroke_color=BG, stroke_width=1.0)
    if sign == "+":
        sym = VGroup(
            Line(LEFT * radius * 0.55, RIGHT * radius * 0.55, color=BG, stroke_width=2.2),
            Line(DOWN * radius * 0.55, UP * radius * 0.55, color=BG, stroke_width=2.2),
        )
    else:
        sym = Line(LEFT * radius * 0.55, RIGHT * radius * 0.55, color=BG, stroke_width=2.2)
    g = VGroup(c, sym)
    g.layout_ok = True
    return g


def salt_ion(radius=0.068):
    """Tiny free-floating ORANGE dot carrying '+' for salt ions."""
    c = Circle(radius=radius, fill_color=C_CHARGE, fill_opacity=0.95,
               stroke_color="#FFD166", stroke_width=1.0)
    plus = VGroup(
        Line(LEFT * radius * 0.52, RIGHT * radius * 0.52, color=BG, stroke_width=1.8),
        Line(DOWN * radius * 0.52, UP * radius * 0.52, color=BG, stroke_width=1.8),
    )
    g = VGroup(c, plus)
    g.layout_ok = True
    return g


def bait_cup(size=0.14, color=C_BAIT):
    """Small GOLD cup-shaped bait site attached to a bead."""
    arc = Arc(radius=size, start_angle=PI * 0.15, angle=PI * 0.7,
              color=color, stroke_width=4.0)
    arc.rotate(PI)
    arc.layout_ok = True
    return arc


def free_bait(size=0.10, color=C_BAIT):
    """Loose GOLD bait piece flowing in solution."""
    d = Dot(radius=size, color=color, stroke_color="#FFF3B0", stroke_width=1.4)
    d.layout_ok = True
    return d


def glass_column(center=ORIGIN, width=2.3, height=4.4):
    """Tall glass chromatography column centered at `center`."""
    cx, cy = center[0], center[1]
    hw, hh = width / 2, height / 2
    neck_w = 0.28
    neck_h = 0.42
    # Main liquid fill slightly inset
    liq = Rectangle(width=width - 0.10, height=height - 0.20,
                    fill_color=C_LIQUID, fill_opacity=0.28, stroke_width=0)
    liq.move_to([cx, cy + 0.02, 0])
    # Glass outline with tapered funnel bottom
    pts = [
        [cx - hw - 0.14, cy + hh + 0.14, 0],
        [cx - hw,        cy + hh,        0],
        [cx - hw,        cy - hh + 0.35, 0],
        [cx - neck_w / 2, cy - hh,       0],
        [cx - neck_w / 2, cy - hh - neck_h, 0],
    ]
    pts_r = [
        [cx + hw + 0.14, cy + hh + 0.14, 0],
        [cx + hw,        cy + hh,        0],
        [cx + hw,        cy - hh + 0.35, 0],
        [cx + neck_w / 2, cy - hh,       0],
        [cx + neck_w / 2, cy - hh - neck_h, 0],
    ]
    left_wall = VMobject(stroke_color=TEXT, stroke_width=3.2).set_points_as_corners(pts)
    right_wall = VMobject(stroke_color=TEXT, stroke_width=3.2).set_points_as_corners(pts_r)
    frit = Line([cx - hw + 0.08, cy - hh + 0.36, 0], [cx + hw - 0.08, cy - hh + 0.36, 0],
                color=C_BEAD, stroke_width=3.0, stroke_opacity=0.55)
    g = VGroup(liq, frit, left_wall, right_wall)
    g.liq = liq
    g.nozzle = np.array([cx, cy - hh - neck_h, 0])
    g.top_y = cy + hh
    g.bot_y = cy - hh + 0.38
    g.inner_w = width - 0.25
    g.layout_ok = True
    return g


def make_beads(center=ORIGIN, col_w=2.1, col_h=3.6, rows=4, cols=3, radius=0.29,
               mode="plain", seed=7):
    """Packed WHITE beads inside the column.
    mode: 'plain' | 'charge_neg' | 'porous' | 'bait'
    """
    cx, cy = center[0], center[1]
    beads = VGroup()
    centers = []
    ys = np.linspace(cy - col_h / 2 + 0.55, cy + col_h / 2 - 0.55, rows)
    for r, y in enumerate(ys):
        n_c = cols if r % 2 == 0 else cols - 1
        span = col_w - 0.65 if r % 2 == 0 else (col_w - 1.05)
        xs = np.linspace(cx - span / 2, cx + span / 2, n_c) if n_c > 1 else [cx]
        for x in xs:
            pos = np.array([x, y, 0.0])
            centers.append(pos)
            body = Circle(radius=radius, fill_color=C_BEAD, fill_opacity=0.36,
                          stroke_color=C_BEAD, stroke_width=2.6).move_to(pos)
            b = VGroup(body)
            if mode == "charge_neg":
                for ang in (0.35, PI - 0.35, PI + 0.5, -0.5):
                    m = charge_badge("−", radius=0.075).move_to(
                        pos + radius * 0.92 * np.array([np.cos(ang), np.sin(ang), 0]))
                    b.add(m)
            elif mode == "porous":
                # Open pores around the rim (curved channels inside the bead)
                p1 = RoundedRectangle(width=radius * 0.72, height=radius * 0.32,
                                      corner_radius=0.06, fill_color=C_LIQUID, fill_opacity=0.22,
                                      stroke_color=C_BEAD, stroke_width=1.4).move_to(pos + LEFT * 0.06 + UP * 0.07)
                p2 = RoundedRectangle(width=radius * 0.68, height=radius * 0.30,
                                      corner_radius=0.06, fill_color=C_LIQUID, fill_opacity=0.22,
                                      stroke_color=C_BEAD, stroke_width=1.4).move_to(pos + RIGHT * 0.07 + DOWN * 0.08)
                b.add(p1, p2)
            elif mode == "bait":
                for ang in (PI * 0.15, PI * 0.85, -PI * 0.35):
                    cup = bait_cup(size=0.105).move_to(
                        pos + (radius + 0.05) * np.array([np.cos(ang), np.sin(ang), 0]))
                    cup.rotate(ang - PI / 2)
                    b.add(cup)
            b.pos = pos
            b.layout_ok = True
            beads.add(b)
    beads.centers = centers
    beads.layout_ok = True
    return beads


def small_tube(width=0.58, height=1.18, liquid_frac=0.0, liquid_color=C_LIQUID,
               stroke_color=TEXT, stroke_width=2.4):
    """Small rounded-bottom test tube."""
    hw = width / 2
    r = hw
    body_h = height - r
    # U-shaped outline
    arc = Arc(radius=r, start_angle=PI, angle=PI, stroke_color=stroke_color, stroke_width=stroke_width)
    arc.move_to([0, -body_h / 2 - r / 2, 0])
    l_line = Line(arc.get_start(), arc.get_start() + UP * body_h, color=stroke_color, stroke_width=stroke_width)
    r_line = Line(arc.get_end(), arc.get_end() + UP * body_h, color=stroke_color, stroke_width=stroke_width)
    rim = Line(l_line.get_end() + LEFT * 0.06, r_line.get_end() + RIGHT * 0.06,
               color=stroke_color, stroke_width=stroke_width * 1.15)
    g = VGroup(arc, l_line, r_line, rim)
    if liquid_frac > 0:
        fh = max(0.06, (height - 0.12) * liquid_frac)
        liq = RoundedRectangle(width=width - 0.08, height=fh, corner_radius=min(hw - 0.04, fh / 2),
                               fill_color=liquid_color, fill_opacity=0.42, stroke_width=0)
        liq.move_to([0, arc.get_bottom()[1] + fh / 2 + 0.04, 0])
        g.add(liq)
        g.liq = liq
    g.layout_ok = True
    return g


def level_badge(level_index, x=-5.88, y_bottom=1.88, spacing=0.36):
    """Standard mini hop ladder badge inside x [-6.3, -3.6], y [1.7, 3.5].
    Four rungs: Grade 7 (0, bottom), High school (1), College (2), Graduate (3, top).
    """
    half = 0.24
    top_y = y_bottom + 3 * spacing
    rails = VGroup(
        Line([x - half, y_bottom - 0.12, 0], [x - half, top_y + 0.32, 0], color=TEXT, stroke_width=3.2),
        Line([x + half, y_bottom - 0.12, 0], [x + half, top_y + 0.32, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x - half, y_bottom + i * spacing, 0], [x + half, y_bottom + i * spacing, 0],
             color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([x - half * 0.85, y_bottom + level_index * spacing, 0],
                [x + half * 0.85, y_bottom + level_index * spacing, 0],
                color=GOLD, stroke_width=5.5)
    hm = hex_mascot(0.42)
    hm.move_to([x, y_bottom + level_index * spacing + hm.height / 2 + 0.02, 0])
    label = T(LEVEL_NAMES[level_index], size=28, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.20, y_bottom + level_index * spacing + 0.02, 0], aligned_edge=LEFT)
    for m in (rails, rungs, gold, hm, label):
        m.layout_ok = True
    g = VGroup(rails, rungs, gold, hm, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hm
    g.label = label
    g.x = x
    g.y_bottom = y_bottom
    g.spacing = spacing
    g.level_index = level_index
    return g


def fill_tube_anim(tube, liquid_frac, liquid_color=C_LIQUID, stroke_color=None, stroke_width=None,
                   opacity=0.42):
    """Animate filling a small_tube without morphing its glass outline."""
    arc = tube[0]
    rim = tube[3]
    width = arc.width
    hw = width / 2
    bottom_y = arc.get_bottom()[1]
    top_y = rim.get_center()[1]
    height = top_y - bottom_y
    cx = arc.get_center()[0]
    anims = []
    if hasattr(tube, "liq") and tube.liq is not None:
        anims.append(tube.liq.animate.set_fill(liquid_color, opacity=opacity))
    else:
        fh = max(0.06, (height - 0.12) * liquid_frac)
        liq = RoundedRectangle(
            width=width - 0.08,
            height=fh,
            corner_radius=min(hw - 0.04, fh / 2),
            fill_color=liquid_color,
            fill_opacity=opacity,
            stroke_width=0,
        )
        liq.move_to([cx, bottom_y + fh / 2 + 0.04, 0])
        liq.layout_ok = True
        tube.liq = liq
        anims.append(GrowFromEdge(liq, DOWN))
    if stroke_color is not None:
        for i in range(4):
            sw = stroke_width if stroke_width is not None else tube[i].get_stroke_width()
            if i == 3 and stroke_width is not None:
                sw = stroke_width * 1.15
            anims.append(tube[i].animate.set_stroke(color=stroke_color, width=sw))
    return anims


def hop_badge(scene, badge, new_index, run_time=0.60):
    """Animate Hex hopping up one rung on the mini level badge and swap the level name."""
    y_new = badge.y_bottom + new_index * badge.spacing
    new_pos = np.array([badge.x, y_new + badge.hex.height / 2 + 0.02, 0])
    new_lab = T(LEVEL_NAMES[new_index], size=28, color=GOLD, weight=BOLD)
    new_lab.move_to([badge.x + 0.24 + 0.20, y_new + 0.02, 0], aligned_edge=LEFT)
    new_lab.layout_ok = True
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(new_pos),
        badge.gold.animate.move_to([badge.x, y_new, 0]),
        FadeOut(badge.label, run_time=run_time * 0.4),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.play(FadeIn(new_lab), run_time=0.22, rate_func=smooth)
    scene.play(
        badge.hex.animate.shift(DOWN * 0.04),
        run_time=0.18,
        rate_func=there_and_back,
    )
    badge.label = new_lab
    badge.level_index = new_index


def scene_title(text, y=3.18, x=0.65, color=TEXT, size=32):
    """Clear heading aligned right of the level badge area."""
    t = T(text, size=size, color=color, weight=BOLD).move_to([x, y, 0])
    return t


def schematic_cell(center=ORIGIN, radius=2.65, stroke_color=TEXT):
    """Rounded schematic cell membrane outline."""
    cell = Ellipse(width=radius * 2.25, height=radius * 1.72,
                   fill_color=C_LIQUID, fill_opacity=0.08,
                   stroke_color=stroke_color, stroke_width=3.5).move_to(center)
    cell.layout_ok = True
    return cell


def populate_cell(cell, n_other=44, n_target=8, seed=7):
    """Create drifting GRAY proteins and TEAL targets inside `cell`."""
    rng = np.random.default_rng(seed)
    rx = cell.width * 0.42
    ry = cell.height * 0.39
    cx, cy = cell.get_center()[:2]
    others = VGroup()
    targets = VGroup()
    for i in range(n_other):
        ang = rng.uniform(0, TAU)
        rad = np.sqrt(rng.uniform(0.05, 0.95))
        p = other_protein(radius=rng.uniform(0.08, 0.16), seed=i)
        p.move_to([cx + np.cos(ang) * rx * rad, cy + np.sin(ang) * ry * rad, 0])
        p._vel = np.array([rng.uniform(-0.28, 0.28), rng.uniform(-0.22, 0.22), 0.0])
        p._base_r = (rx, ry, cx, cy)
        others.add(p)
    for i in range(n_target):
        ang = i * (TAU / n_target) + rng.uniform(-0.25, 0.25)
        rad = rng.uniform(0.25, 0.78)
        t = target_protein(height=0.28)
        t.move_to([cx + np.cos(ang) * rx * rad, cy + np.sin(ang) * ry * rad, 0])
        t._vel = np.array([rng.uniform(-0.22, 0.22), rng.uniform(-0.18, 0.18), 0.0])
        t._base_r = (rx, ry, cx, cy)
        targets.add(t)
    return others, targets


def attach_cell_drift(group):
    """Attach bounded intracellular drift updater to proteins inside a cell."""
    for m in group:
        def drift(mob, dt):
            rx, ry, cx, cy = mob._base_r
            pos = mob.get_center() + mob._vel * dt
            dx, dy = (pos[0] - cx) / rx, (pos[1] - cy) / ry
            if dx * dx + dy * dy > 0.92:
                mob._vel = -mob._vel
                pos = mob.get_center() + mob._vel * dt
            mob.move_to(pos)
        m.add_updater(drift)


# =============================================================================
# S00: HOOK (Grade 7, no level badge per TASK.md override)
# =============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        cell = schematic_cell(center=[-0.55, -0.15, 0], radius=2.55)
        others, targets = populate_cell(cell, n_other=48, n_target=8, seed=11)
        attach_cell_drift(others)
        attach_cell_drift(targets)
        tag = scope_tag("schematic")

        # Start immediately with crowded cell visible and alive
        self.add(cell, others, targets, tag)

        # Cue: "about" (10,000 kinds of protein)
        self.at("about")
        lab_count = T("about 10,000 kinds", size=34, color=TEXT, weight=BOLD)
        lab_count.move_to([-0.55, 2.75, 0])
        self.play(FadeIn(lab_count, shift=DOWN * 0.12), run_time=0.55)

        # Cue: "just one kind"
        self.at("just one kind")
        # Pause drift gently on targets while pulsing them together, slide in '?' tube
        tube = small_tube(width=1.05, height=2.25, liquid_frac=0.0, stroke_color=TEXT, stroke_width=3.2)
        qmark = T("?", size=56, color=C_TARGET, weight=BOLD).move_to(tube.get_center() + UP * 0.05)
        q_grp = VGroup(tube, qmark).move_to([4.55, -0.15, 0])
        q_arrow = Arrow(cell.get_right() + RIGHT * 0.15, q_grp.get_left() + LEFT * 0.15,
                        color=C_TARGET, stroke_width=4.0, buff=0.08)
        self.play(
            FadeIn(q_grp, shift=LEFT * 0.45),
            GrowArrow(q_arrow),
            *[t.animate.scale(1.28) for t in targets],
            run_time=0.55,
        )
        self.play(*[t.animate.scale(1 / 1.28) for t in targets], run_time=0.4)
        self.finish()


# =============================================================================
# S01: TITLE CARD (2.0 s silent)
# =============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Protein Purification and Column Chromatography"


# =============================================================================
# S02: GRADE 7 — SORTING MIXED BUTTONS (LEVEL BADGE: Grade 7)
# =============================================================================
class S02G7Sort(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Mixed jar of buttons at center
        jar = RoundedRectangle(width=2.6, height=1.55, corner_radius=0.18,
                               stroke_color=TEXT, stroke_width=3.0,
                               fill_color=C_LIQUID, fill_opacity=0.10).move_to([-0.2, 1.35, 0])
        jar_cap = Line(jar.get_top() + LEFT * 1.15, jar.get_top() + RIGHT * 1.15,
                       color=BG, stroke_width=5.0)
        rng = np.random.default_rng(21)
        # 24 gray buttons + 8 teal buttons inside jar
        buttons_g = VGroup()
        buttons_t = VGroup()
        for i in range(24):
            b = other_protein(radius=0.115, seed=i)
            b.move_to(jar.get_center() + np.array([rng.uniform(-1.05, 1.05), rng.uniform(-0.55, 0.55), 0]))
            buttons_g.add(b)
        for i in range(8):
            t = target_protein(height=0.22)
            t.move_to(jar.get_center() + np.array([rng.uniform(-0.95, 0.95), rng.uniform(-0.48, 0.48), 0]))
            buttons_t.add(t)

        # Subtle idle settling in jar while waiting
        self.play(FadeIn(jar), FadeIn(jar_cap), FadeIn(buttons_g), FadeIn(buttons_t), run_time=0.6)

        # Cue: "column chromatography"
        self.at("column chromatography")
        head = scene_title("column chromatography", y=3.12, x=0.95, color=C_TARGET, size=34)
        self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)

        # Cue: "one feature at a time"
        self.at("one feature at a time")
        chute1_l = Line([-0.65, 0.52, 0], [-1.35, -0.45, 0], color=TEXT, stroke_width=3.2)
        chute1_r = Line([ 0.25, 0.52, 0], [ 0.95, -0.45, 0], color=TEXT, stroke_width=3.2)
        chute1_m = Line([-0.20, 0.20, 0], [-0.20, -0.45, 0], color=GOLD, stroke_width=3.0)
        chute1_lab = T("feature 1", size=26, color=GOLD, weight=BOLD).move_to([1.68, 0.30, 0])
        keep_cup = small_tube(width=2.05, height=1.55, liquid_frac=0.0, stroke_color=C_TARGET, stroke_width=3.2)
        keep_cup.move_to([-1.65, -1.65, 0])
        disc_cup = small_tube(width=2.05, height=1.55, liquid_frac=0.0, stroke_color=C_OTHER, stroke_width=2.8)
        disc_cup.move_to([1.25, -1.65, 0])
        keep_lab = T("keep", size=26, color=C_TARGET, weight=BOLD).next_to(keep_cup, DOWN, buff=0.14)
        disc_lab = T("discard", size=26, color=C_OTHER).next_to(disc_cup, DOWN, buff=0.14)
        self.play(
            Create(chute1_l), Create(chute1_r), Create(chute1_m),
            FadeIn(chute1_lab),
            FadeIn(keep_cup), FadeIn(disc_cup),
            FadeIn(keep_lab), FadeIn(disc_lab),
            run_time=0.8,
        )

        # Cue: "each pass keeps most"
        self.at("each pass keeps most")
        # Pass 1: 16 GRAY -> discard, 8 GRAY -> keep; 1 TEAL -> discard, 7 TEAL -> keep
        anims1 = []
        keep_g1, keep_t1 = [], []
        disc_g1, disc_t1 = [], []
        for idx, b in enumerate(buttons_g):
            if idx < 16:
                dest = disc_cup.get_center() + np.array([rng.uniform(-0.68, 0.68), rng.uniform(-0.48, 0.28), 0])
                disc_g1.append(b)
            else:
                dest = keep_cup.get_center() + np.array([rng.uniform(-0.62, 0.62), rng.uniform(-0.45, 0.28), 0])
                keep_g1.append(b)
            anims1.append(b.animate.move_to(dest))
        for idx, t in enumerate(buttons_t):
            if idx == 0:
                dest = disc_cup.get_center() + np.array([0.18, 0.05, 0])
                disc_t1.append(t)
            else:
                dest = keep_cup.get_center() + np.array([rng.uniform(-0.58, 0.58), rng.uniform(-0.42, 0.28), 0])
                keep_t1.append(t)
            anims1.append(t.animate.move_to(dest))
        self.play(LaggedStart(*anims1, lag_ratio=0.04), run_time=1.85)

        # Second pass: clear chute 1 completely before introducing chute 2
        self.play(
            FadeOut(chute1_l), FadeOut(chute1_r), FadeOut(chute1_m), FadeOut(chute1_lab),
            FadeOut(jar), FadeOut(jar_cap), FadeOut(keep_lab),
            run_time=0.35,
        )

        # Lift keep_cup (with its buttons) up to become the new jar above chute 2
        keep_shift = np.array([1.75, 1.35, 0]) - keep_cup.get_center()
        disc_shift = np.array([0.30, -1.65, 0]) - disc_cup.get_center()
        chute2_l = Line([1.30, 0.52, 0], [0.55, -0.45, 0], color=TEXT, stroke_width=3.2)
        chute2_r = Line([2.20, 0.52, 0], [2.95, -0.45, 0], color=TEXT, stroke_width=3.2)
        chute2_m = Line([1.75, 0.20, 0], [1.75, -0.45, 0], color=GOLD, stroke_width=3.0)
        chute2_lab = T("feature 2", size=26, color=GOLD, weight=BOLD).move_to([3.65, 0.30, 0])
        final_cup = small_tube(width=2.05, height=1.55, liquid_frac=0.0, stroke_color=C_TARGET, stroke_width=3.2)
        final_cup.move_to([3.20, -1.65, 0])
        final_lab = T("final cup", size=26, color=C_TARGET, weight=BOLD).next_to(final_cup, DOWN, buff=0.14)
        self.play(
            keep_cup.animate.shift(keep_shift),
            *[b.animate.shift(keep_shift) for b in keep_g1],
            *[t.animate.shift(keep_shift) for t in keep_t1],
            disc_cup.animate.shift(disc_shift),
            disc_lab.animate.shift(disc_shift),
            *[b.animate.shift(disc_shift) for b in disc_g1],
            *[t.animate.shift(disc_shift) for t in disc_t1],
            run_time=0.65,
        )
        self.play(
            Create(chute2_l), Create(chute2_r), Create(chute2_m),
            FadeIn(chute2_lab),
            FadeIn(final_cup), FadeIn(final_lab),
            run_time=0.45,
        )

        # Pass 2: pour down through chute 2: 6 GRAY + 1 TEAL -> discard, 2 GRAY + 6 TEAL -> final cup
        anims2 = []
        for idx, b in enumerate(keep_g1):
            if idx < 6:
                dest = disc_cup.get_center() + np.array([rng.uniform(-0.62, 0.62), rng.uniform(-0.38, 0.35), 0])
                mid = np.array([1.22, -0.15, 0])
            else:
                dest = final_cup.get_center() + np.array([rng.uniform(-0.52, 0.52), rng.uniform(-0.38, 0.22), 0])
                mid = np.array([2.28, -0.15, 0])
            p = VMobject().set_points_smoothly([b.get_center(), mid, dest])
            anims2.append(MoveAlongPath(b, p, rate_func=smooth))
        for idx, t in enumerate(keep_t1):
            if idx == 0:
                dest = disc_cup.get_center() + np.array([-0.22, 0.22, 0])
                mid = np.array([1.22, -0.15, 0])
            else:
                dest = final_cup.get_center() + np.array([rng.uniform(-0.55, 0.55), rng.uniform(-0.42, 0.26), 0])
                mid = np.array([2.28, -0.15, 0])
            p = VMobject().set_points_smoothly([t.get_center(), mid, dest])
            anims2.append(MoveAlongPath(t, p, rate_func=smooth))
        self.play(LaggedStart(*anims2, lag_ratio=0.05), run_time=1.35)
        self.finish()


# =============================================================================
# S03: HIGH SCHOOL — ION EXCHANGE (LEVEL BADGE hops 0 → 1)
# =============================================================================
class S03HsCharge(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # Start at Grade 7, hop up on first words
        tag = scope_tag("schematic")

        # --- cell (circle, 2.6 across, left of center): two halves of ONE circle ---
        CC = np.array([-2.8, 0.45, 0.0])
        R = 1.3
        cell_l = Arc(radius=R, start_angle=PI / 2, angle=PI, arc_center=CC,
                     color=TEXT, stroke_width=3.5)
        cell_r = Arc(radius=R, start_angle=-PI / 2, angle=PI, arc_center=CC,
                     color=TEXT, stroke_width=3.5)
        cell_l.layout_ok = True
        cell_r.layout_ok = True
        top_pt = CC + UP * R

        # --- beaker below: glass outline + pale BLUE liquid ---
        BC = np.array([-2.8, -2.1, 0.0])
        bw, bh = 2.4, 1.8
        hw = bw / 2
        b_top, b_bot = BC[1] + bh / 2, BC[1] - bh / 2
        liq_top = b_bot + 1.25
        liquid = Polygon([BC[0] - hw, b_bot, 0], [BC[0] + hw, b_bot, 0],
                         [BC[0] + hw, liq_top, 0], [BC[0] - hw, liq_top, 0],
                         fill_color=C_LIQUID, fill_opacity=0.38, stroke_width=0)
        glass = VMobject(color=TEXT, stroke_width=4.0)
        glass.set_points_as_corners([
            [BC[0] - hw - 0.12, b_top, 0], [BC[0] - hw, b_top, 0],
            [BC[0] - hw, b_bot, 0], [BC[0] + hw, b_bot, 0],
            [BC[0] + hw, b_top, 0], [BC[0] + hw + 0.12, b_top, 0]])
        glass.set_fill(opacity=0)
        liquid.layout_ok = True
        glass.layout_ok = True
        flask = VGroup(liquid, glass)
        flask.layout_ok = True
        ext_lab = T("cell extract", size=28, color=TEXT, weight=BOLD).move_to([BC[0], b_bot - 0.3, 0])

        # --- proteins start inside the cell (4 TEAL + 6 GRAY) ---
        rng = np.random.default_rng(23)
        spill_t = VGroup()
        spill_g = VGroup()
        for i in range(6):
            ang = i * TAU / 6 + rng.uniform(-0.3, 0.3)
            rad = rng.uniform(0.35, 0.8)
            g = other_protein(radius=0.09, seed=i)
            g.move_to(CC + np.array([np.cos(ang) * 1.05 * rad, np.sin(ang) * 1.0 * rad, 0]))
            spill_g.add(g)
        for i in range(4):
            ang = i * TAU / 4 + 0.6 + rng.uniform(-0.3, 0.3)
            rad = rng.uniform(0.2, 0.7)
            t = target_protein(height=0.22)
            t.move_to(CC + np.array([np.cos(ang) * 1.05 * rad, np.sin(ang) * 1.0 * rad, 0]))
            spill_t.add(t)
        allp = list(spill_t) + list(spill_g)
        for m in allp:
            m._vel = np.array([rng.uniform(-0.22, 0.22), rng.uniform(-0.18, 0.18), 0.0])
            m._base_r = (1.092, 1.014, CC[0], CC[1])
        attach_cell_drift(spill_t)
        attach_cell_drift(spill_g)

        self.add(flask, cell_l, cell_r, spill_g, spill_t, badge, tag)

        # Cue: "break open cells": Hex hops, then the membrane tears open at the bottom
        self.at("break open cells")
        hop_badge(self, badge, 1, run_time=0.6)
        self.play(
            Rotate(cell_l, -0.5, about_point=top_pt),
            Rotate(cell_r, 0.5, about_point=top_pt),
            run_time=0.9,
        )

        # Cue: "spill into liquid": proteins fall through the opening into the beaker
        self.at("spill into liquid")
        for m in allp:
            m.clear_updaters()
        order = [0, 5, 1, 6, 2, 7, 3, 8, 4, 9]
        dests = {}
        for k, idx in enumerate(order):
            sx, sy = -0.7 + (k % 5) * 0.35, (k // 5) * 0.42
            dests[idx] = np.array([BC[0] + sx, b_bot + 0.30 + sy + 0.2 * rng.uniform(0, 1), 0])
        falls = []
        for idx, m in enumerate(allp):
            d = dests[idx]
            mid = np.array([d[0] * 0.5 + m.get_center()[0] * 0.5, CC[1] - R - 0.1, 0])
            path = VMobject().set_points_smoothly([m.get_center(), mid, d])
            falls.append(MoveAlongPath(m, path, rate_func=smooth))
        self.play(LaggedStart(*falls, lag_ratio=0.06), run_time=1.3)
        self.play(FadeOut(cell_l), FadeOut(cell_r), FadeIn(ext_lab, shift=UP * 0.1), run_time=0.5)

        # Proteins keep drifting gently in the liquid until "pour"
        lo_x, hi_x = BC[0] - hw + 0.18, BC[0] + hw - 0.18
        lo_y, hi_y = b_bot + 0.18, liq_top - 0.18

        def liquid_drift(mob, dt):
            p = mob.get_center() + mob._vel * dt
            for ax, lo, hi in ((0, lo_x, hi_x), (1, lo_y, hi_y)):
                if p[ax] < lo or p[ax] > hi:
                    mob._vel[ax] = -mob._vel[ax]
                    p[ax] = min(max(p[ax], lo), hi)
            mob.move_to(p)

        for m in allp:
            m._vel = np.array([rng.uniform(-0.16, 0.16), rng.uniform(-0.12, 0.12), 0.0])
            m.add_updater(liquid_drift)

        # Cue: "pour it through a column"
        self.at("pour it through a column")
        for m in allp:
            m.clear_updaters()
        col = glass_column(center=[0.1, 0.35, 0], width=2.45, height=4.4)
        beads = make_beads(center=[0.1, 0.35, 0], col_w=2.25, col_h=3.6, rows=4, cols=3,
                           radius=0.30, mode="plain")
        self.play(
            FadeIn(col), FadeIn(beads), FadeOut(ext_lab),
            flask.animate.move_to([-2.05, 2.75, 0]).rotate(-0.65).scale(0.6),
            spill_t.animate.move_to([0.1, 2.25, 0]),
            spill_g.animate.move_to([0.1, 1.98, 0]),
            run_time=1.35,
        )

        # Cue: "collecting drips in tubes"
        self.at("collecting drips in tubes")
        tube_xs = [-1.15, 0.1, 1.35]
        tubes = VGroup(*[small_tube(width=0.62, height=1.18, liquid_frac=0.0).move_to([x, -2.65, 0])
                         for x in tube_xs])
        self.play(FadeIn(tubes), run_time=0.4)
        for _ in range(2):
            drop = Dot(radius=0.085, color=C_LIQUID).move_to(col.nozzle)
            self.play(drop.animate.move_to([0.1, -2.35, 0]), run_time=0.65, rate_func=linear)
            self.remove(drop)

        # Cue: "ion exchange"
        self.at("ion exchange")
        head = scene_title("ion exchange", y=3.15, x=0.1, color=C_CHARGE, size=34)
        neg_beads = make_beads(center=[0.1, 0.35, 0], col_w=2.25, col_h=3.6, rows=4, cols=3,
                               radius=0.30, mode="charge_neg")
        self.play(
            FadeOut(flask),
            FadeIn(head, shift=DOWN * 0.1),
            Transform(beads, neg_beads),
            run_time=0.7,
        )

        # Cue: "proteins stick"
        self.at("proteins stick")
        # Create (+) badges on TEAL targets and 2 GRAY proteins; remaining 4 GRAY wash out into tube 0
        plus_targets = VGroup()
        stick_pts = [
            beads.centers[1] + UP * 0.34,
            beads.centers[4] + RIGHT * 0.34,
            beads.centers[6] + LEFT * 0.34,
            beads.centers[8] + UP * 0.34,
        ]
        for i, t in enumerate(spill_t):
            p = charge_badge("+", radius=0.07).move_to(t.get_center() + RIGHT * 0.14 + UP * 0.10)
            plus_targets.add(p)
        plus_grays = VGroup(
            charge_badge("+", radius=0.07).move_to(spill_g[0].get_center() + UP * 0.10),
            charge_badge("+", radius=0.07).move_to(spill_g[1].get_center() + UP * 0.10),
        )
        gray_stick_pts = [
            beads.centers[2] + LEFT * 0.33,
            beads.centers[7] + RIGHT * 0.33,
        ]
        # Attach charge badges for movement
        t_charged = [VGroup(spill_t[i], plus_targets[i]) for i in range(4)]
        g_charged = [VGroup(spill_g[0], plus_grays[0]), VGroup(spill_g[1], plus_grays[1])]
        self.play(
            *[FadeIn(pt) for pt in plus_targets],
            *[FadeIn(pg) for pg in plus_grays],
            run_time=0.35,
        )
        self.play(
            *[tc.animate.move_to(stick_pts[i]) for i, tc in enumerate(t_charged)],
            *[gc.animate.move_to(gray_stick_pts[i]) for i, gc in enumerate(g_charged)],
            *[spill_g[i].animate.move_to([tube_xs[0] + (i - 3.5) * 0.10, -2.75 + (i % 2) * 0.15, 0])
              for i in range(2, 6)],
            *fill_tube_anim(tubes[0], 0.55, liquid_color=C_LIQUID),
            run_time=1.35,
        )

        # Cue: "salt ions"
        self.at("salt ions")
        ions = VGroup(*[salt_ion(radius=0.064).move_to([0.1 + (i - 4.5) * 0.20, 2.35 + (i % 2) * 0.18, 0])
                        for i in range(10)])
        salt_lab = T("salt ions (+)", size=26, color=C_CHARGE, weight=BOLD).move_to([2.95, 1.55, 0])
        self.play(FadeIn(ions, shift=DOWN * 0.2), FadeIn(salt_lab), run_time=0.45)

        # Crowd onto beads and release stuck targets/gray into later tube (tube 2)
        self.play(
            *[ions[i].animate.move_to(beads.centers[i % len(beads.centers)] +
                                      np.array([np.cos(i * 1.1), np.sin(i * 1.1), 0]) * 0.30)
              for i in range(10)],
            run_time=0.95,
        )

        # Cue: "releasing them"
        self.at("releasing them")
        enr_lab = T("partly enriched", size=26, color=C_TARGET, weight=BOLD).next_to(tubes[2], RIGHT, buff=0.22)
        self.play(
            *fill_tube_anim(tubes[2], 0.62, liquid_color=C_TARGET, stroke_color=C_TARGET, stroke_width=3.2),
            *[tc.animate.move_to([tube_xs[2] + (i - 1.5) * 0.12, -2.78 + (i % 2) * 0.18, 0])
              for i, tc in enumerate(t_charged)],
            *[gc.animate.move_to([tube_xs[2] + (i - 0.5) * 0.16, -2.55, 0])
              for i, gc in enumerate(g_charged)],
            FadeIn(enr_lab, shift=LEFT * 0.15),
            run_time=0.95,
        )
        self.finish()


# =============================================================================
# S04: HIGH SCHOOL — GEL FILTRATION (carried column world)
# =============================================================================
class S04HsSize(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        col = glass_column(center=[0.1, 0.35, 0], width=2.45, height=4.4)
        beads = make_beads(center=[0.1, 0.35, 0], col_w=2.25, col_h=3.6, rows=4, cols=3,
                           radius=0.31, mode="porous")
        head = scene_title("gel filtration", y=3.15, x=0.1, color=C_LIQUID, size=34)
        tube_xs = [-1.15, 0.1, 1.35]
        tubes = VGroup(*[small_tube(width=0.62, height=1.18, liquid_frac=0.0).move_to([x, -2.65, 0])
                         for x in tube_xs])
        self.add(badge, tag, col, beads, head, tubes)

        # Large TEAL targets, 2 large GRAY, 4 small GRAY
        big_t = VGroup(*[target_protein(height=0.32).move_to([-0.55 + i * 0.35, 2.35, 0]) for i in range(4)])
        big_g = VGroup(*[other_protein(radius=0.15, seed=i).move_to([-0.35 + i * 0.7, 2.05, 0]) for i in range(2)])
        small_g = VGroup(*[other_protein(radius=0.075, seed=i + 4).move_to([-0.6 + i * 0.4, 2.22, 0]) for i in range(4)])
        self.add(big_t, big_g, small_g)

        # Labels on right side clear of column
        lab_small = T("small: enters pores", size=26, color=C_OTHER).move_to([3.55, 0.85, 0])
        lab_large = T("large: skips pores", size=26, color=C_TARGET, weight=BOLD).move_to([3.55, -0.05, 0])

        # Cue: "wander in and out"
        self.at("wander in and out")
        self.play(FadeIn(lab_small), run_time=0.4)
        # First phase: small proteins wander in and out of upper bead pores (staying inside column)
        # Note: make_beads orders centers bottom-to-top: row0=[0,1,2], row1=[3,4], row2=[5,6,7], row3=[8,9]
        top_row = [beads.centers[8], beads.centers[9]]
        mid_hi_row = [beads.centers[5], beads.centers[6], beads.centers[7]]
        mid_lo_row = [beads.centers[3], beads.centers[4]]
        bot_row = [beads.centers[0], beads.centers[1], beads.centers[2]]
        wander_mid_pts = []
        upper_detours = []
        for i, sg in enumerate(small_g):
            b0 = top_row[i % len(top_row)]
            b1 = mid_hi_row[i % len(mid_hi_row)]
            p_in = b1 + LEFT * 0.06
            p_out = b1 + RIGHT * 0.16 + DOWN * 0.18
            upper_path = VMobject().set_points_smoothly([
                sg.get_center(),
                b0 + LEFT * 0.24 + UP * 0.18,
                b0 + RIGHT * 0.04,
                b0 + LEFT * 0.20 + DOWN * 0.16,
                b1 + UP * 0.18,
                p_in,
                p_out,
            ])
            wander_mid_pts.append(p_out)
            upper_detours.append(MoveAlongPath(sg, upper_path, rate_func=linear))
        self.play(*upper_detours, run_time=2.2)

        # Cue: "large ones skip"
        self.at("large ones skip")
        self.play(FadeIn(lab_large), run_time=0.3)
        fast_anims = []
        for i, bt in enumerate(big_t):
            path = VMobject().set_points_smoothly([
                bt.get_center(),
                [0.1 + (-0.85 if i % 2 == 0 else 0.85), 1.0, 0],
                [0.1 + (-0.85 if i % 2 == 0 else 0.85), -0.5, 0],
                [tube_xs[0] + (i - 1.5) * 0.10, -2.65 + (i % 2) * 0.14, 0],
            ])
            fast_anims.append(MoveAlongPath(bt, path, rate_func=smooth))
        for i, bg in enumerate(big_g):
            path = VMobject().set_points_smoothly([
                bg.get_center(),
                [0.1 + (-0.78 if i == 0 else 0.78), 0.8, 0],
                [0.1 + (-0.78 if i == 0 else 0.78), -0.7, 0],
                [tube_xs[0] + (i - 0.5) * 0.16, -2.42, 0],
            ])
            fast_anims.append(MoveAlongPath(bg, path, rate_func=smooth))
        # Large ones exit FIRST into tubes[0]
        early_lab = T("exits first", size=26, color=C_TARGET, weight=BOLD).next_to(tubes[0], LEFT, buff=0.22)
        self.play(
            *fast_anims,
            *fill_tube_anim(tubes[0], 0.62, liquid_color=C_TARGET, stroke_color=C_TARGET, stroke_width=3.2),
            run_time=1.35,
        )
        self.play(FadeIn(early_lab, shift=RIGHT * 0.12), run_time=0.35)

        # Small proteins finally exit LATER into tubes[2]
        late_detours = []
        for i, sg in enumerate(small_g):
            b2 = mid_lo_row[i % len(mid_lo_row)]
            b3 = bot_row[i % len(bot_row)]
            late_path = VMobject().set_points_smoothly([
                wander_mid_pts[i],
                b2 + RIGHT * 0.04,
                b2 + LEFT * 0.18 + DOWN * 0.16,
                b3 + RIGHT * 0.02,
                b3 + DOWN * 0.22,
                [tube_xs[2] + (i - 1.5) * 0.10, -2.65, 0],
            ])
            late_detours.append(MoveAlongPath(sg, late_path, rate_func=linear))
        self.play(
            *late_detours,
            *fill_tube_anim(tubes[2], 0.48, liquid_color=C_LIQUID),
            run_time=1.25,
        )
        self.finish()


# =============================================================================
# S05: HIGH SCHOOL — AFFINITY CHROMATOGRAPHY (carried column world)
# =============================================================================
class S05HsAffinity(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        col = glass_column(center=[0.1, 0.35, 0], width=2.45, height=4.4)
        beads = make_beads(center=[0.1, 0.35, 0], col_w=2.25, col_h=3.6, rows=4, cols=3,
                           radius=0.30, mode="bait")
        head = scene_title("affinity chromatography", y=3.15, x=0.45, color=C_BAIT, size=32)
        waste = small_tube(width=1.05, height=1.12, liquid_frac=0.0, stroke_color=C_OTHER).move_to([-1.45, -2.65, 0])
        waste_lab = T("waste", size=24, color=C_OTHER).next_to(waste, LEFT, buff=0.18)
        coll = small_tube(width=0.72, height=1.18, liquid_frac=0.0, stroke_color=C_TARGET, stroke_width=3.0).move_to([1.35, -2.65, 0])
        coll_lab = T("target tube", size=24, color=C_TARGET, weight=BOLD).next_to(coll, RIGHT, buff=0.18)
        self.add(badge, tag, col, beads, head, waste, waste_lab, coll, coll_lab)

        targets = VGroup(*[target_protein(height=0.28).move_to([-0.45 + i * 0.34, 2.35, 0]) for i in range(4)])
        grays = VGroup(*[other_protein(radius=0.12, seed=i).move_to([-0.5 + i * 0.36, 2.08, 0]) for i in range(4)])
        self.add(targets, grays)

        # Cue: "grips better"
        self.at("grips better")
        grip_pts = [
            beads.centers[1] + UP * 0.36,
            beads.centers[4] + RIGHT * 0.36,
            beads.centers[6] + LEFT * 0.36,
            beads.centers[8] + UP * 0.36,
        ]
        # One gray lingers loosely on bead 2
        linger_pt = beads.centers[2] + RIGHT * 0.36
        self.play(
            *[targets[i].animate.move_to(grip_pts[i]) for i in range(4)],
            grays[0].animate.move_to(linger_pt),
            run_time=1.0,
        )

        # Cue: "others wash past"
        self.at("others wash past")
        self.play(
            *[grays[i].animate.move_to([-1.45 + (i - 2) * 0.22, -2.72, 0]) for i in range(1, 4)],
            *fill_tube_anim(waste, 0.58, liquid_color=C_LIQUID, stroke_color=C_OTHER),
            run_time=1.0,
        )
        # Lingering gray washes off too
        self.play(grays[0].animate.move_to([-1.25, -2.48, 0]), run_time=0.65)

        # Cue: "free bait"
        self.at("free bait")
        baits = VGroup(*[free_bait(size=0.095).move_to([-0.4 + i * 0.32, 2.40, 0]) for i in range(4)])
        bait_lab = T("free bait", size=26, color=C_BAIT, weight=BOLD).move_to([3.05, 1.45, 0])
        self.play(FadeIn(baits, shift=DOWN * 0.2), FadeIn(bait_lab), run_time=0.4)
        self.play(*[baits[i].animate.move_to(grip_pts[i] + DOWN * 0.08) for i in range(4)], run_time=0.85)

        # Cue: "releasing it"
        self.at("releasing it")
        self.play(
            *fill_tube_anim(coll, 0.64, liquid_color=C_TARGET, stroke_color=C_TARGET, stroke_width=3.2),
            *[VGroup(targets[i], baits[i]).animate.move_to([1.35 + (i - 1.5) * 0.13, -2.72 + (i % 2) * 0.16, 0])
              for i in range(4)],
            run_time=1.1,
        )
        self.finish()


# =============================================================================
# S06: HIGH SCHOOL — ASSAY TESTS EVERY TUBE
# =============================================================================
class S06HsAssay(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic example")
        head = scene_title("assay", y=3.15, x=0.1, color=C_ASSAY, size=34)
        xs = [-2.45, -0.75, 0.95, 2.65]
        tubes = VGroup(*[small_tube(width=1.02, height=2.45, liquid_frac=0.60, liquid_color="#D8F3FA",
                                    stroke_color=TEXT, stroke_width=2.8).move_to([x, -0.45, 0])
                         for x in xs])
        tube_nums = VGroup(*[M(str(i + 1), size=26, color=TEXT).next_to(tubes[i], DOWN, buff=0.18)
                             for i in range(4)])
        # Hidden TEAL targets inside tube 3 (index 2) — NOT shown while tubes "look clear"
        inner_t = VGroup(*[target_protein(height=0.22).move_to([xs[2] + (i - 1.5) * 0.15, -0.95 + (i % 2) * 0.28, 0]).set_opacity(0.45)
                           for i in range(4)])
        self.add(badge, tag, head, tubes, tube_nums)

        # Cue: "look clear"
        self.at("look clear")
        clear_lab = T("all look clear", size=28, color=TEXT, weight=BOLD).move_to([0.1, 1.45, 0])
        self.play(FadeIn(clear_lab), run_time=0.35)

        # Cue: "an assay tests"
        self.at("an assay tests")
        dropper = VGroup(
            RoundedRectangle(width=0.28, height=0.85, corner_radius=0.08,
                             fill_color=C_LIQUID, fill_opacity=0.25, stroke_color=TEXT, stroke_width=2.2),
            Polygon([-0.14, -0.42, 0], [0.14, -0.42, 0], [0, -0.72, 0],
                    fill_color=TEXT, fill_opacity=0.85, stroke_width=0),
        ).move_to([xs[0], 1.75, 0])
        self.play(FadeOut(clear_lab), FadeIn(dropper), run_time=0.3)
        for i, x in enumerate(xs):
            drop = Dot(radius=0.075, color=C_LIQUID).move_to([x, 1.0, 0])
            self.play(dropper.animate.move_to([x, 1.75, 0]), run_time=0.22)
            self.play(drop.animate.move_to([x, -0.25, 0]), run_time=0.22)
            self.remove(drop)
        self.play(FadeOut(dropper), run_time=0.25)

        # Live timer + product dots + activity meter
        timer_v = ValueTracker(0.0)
        timer_lab = counter("t = {:.1f} s", timer_v, at=[-4.95, 0.8, 0], size=28, color=TEXT)
        rng = np.random.default_rng(42)
        dots_strong = VGroup(*[Dot(radius=0.055, color=C_ASSAY).move_to(
            [xs[2] + rng.uniform(-0.30, 0.30), rng.uniform(-1.35, -0.05), 0])
            for _ in range(28)])
        dots_faint = VGroup(*[Dot(radius=0.048, color=C_ASSAY).set_opacity(0.65).move_to(
            [xs[1] + rng.uniform(-0.28, 0.28), rng.uniform(-1.35, -0.10), 0])
            for _ in range(7)])

        # Activity meter beside brightest tube (tube 3)
        act = ValueTracker(0.0)
        meter_bg = Rectangle(width=0.42, height=2.25, stroke_color=TEXT, stroke_width=2.4,
                             fill_opacity=0.0).move_to([4.55, -0.45, 0])
        meter_fill = always_redraw(lambda: Rectangle(
            width=0.34, height=max(0.02, 2.15 * act.get_value()),
            fill_color=C_ASSAY, fill_opacity=0.9, stroke_width=0
        ).move_to([4.55, -1.52 + max(0.02, 2.15 * act.get_value()) / 2, 0]))
        meter_lab = T("activity", size=26, color=C_ASSAY, weight=BOLD).next_to(meter_bg, UP, buff=0.18)

        # Cue: "its signal"
        self.at("its signal")
        self.add(timer_lab, meter_bg, meter_fill, meter_lab)
        self.play(
            timer_v.animate.set_value(10.0),
            act.animate.set_value(0.92),
            FadeIn(inner_t),
            *fill_tube_anim(tubes[2], 0.60, liquid_color=C_ASSAY, stroke_color=C_ASSAY, stroke_width=3.2),
            *fill_tube_anim(tubes[1], 0.60, liquid_color="#804065", stroke_color=TEXT, stroke_width=2.8),
            LaggedStart(*[FadeIn(d) for d in dots_strong], lag_ratio=0.03),
            LaggedStart(*[FadeIn(d) for d in dots_faint], lag_ratio=0.08),
            run_time=2.4,
            rate_func=linear,
        )
        self.finish()


# =============================================================================
# S07: HIGH SCHOOL — COMMON USES (3 quick independent icons, no people)
# =============================================================================
class S07HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # 1. Medicine vial
        vial = VGroup(
            RoundedRectangle(width=1.05, height=1.55, corner_radius=0.14,
                             stroke_color=TEXT, stroke_width=3.0, fill_color=C_LIQUID, fill_opacity=0.20),
            Rectangle(width=0.62, height=0.28, stroke_color=TEXT, stroke_width=2.6, fill_color=GOLD, fill_opacity=0.8),
            T("insulin", size=24, color=TEXT),
        )
        vial[1].next_to(vial[0], UP, buff=0.0)
        vial[2].move_to(vial[0].get_center())
        vial_lab = T("pharmaceutical\nchemist", size=26, color=TEXT, line_spacing=0.9).next_to(vial, DOWN, buff=0.28)
        g1 = VGroup(vial, vial_lab).move_to([-4.0, -0.35, 0])

        # 2. Antibody test strip with small Y-shape
        strip = RoundedRectangle(width=2.3, height=0.72, corner_radius=0.12,
                                 stroke_color=TEXT, stroke_width=3.0, fill_color=WHITE, fill_opacity=0.10)
        y_icon = VGroup(
            Line([0, -0.18, 0], [0, 0.02, 0], color=C_ASSAY, stroke_width=4.0),
            Line([0, 0.02, 0], [-0.16, 0.20, 0], color=C_ASSAY, stroke_width=4.0),
            Line([0, 0.02, 0], [ 0.16, 0.20, 0], color=C_ASSAY, stroke_width=4.0),
        ).move_to(strip.get_center() + LEFT * 0.45)
        band = Line(strip.get_center() + RIGHT * 0.35 + DOWN * 0.22,
                    strip.get_center() + RIGHT * 0.35 + UP * 0.22,
                    color=C_ASSAY, stroke_width=5.0)
        strip_grp = VGroup(strip, y_icon, band)
        strip_lab = T("biotech\nengineer", size=26, color=TEXT, line_spacing=0.9).next_to(strip_grp, DOWN, buff=0.35)
        g2 = VGroup(strip_grp, strip_lab).move_to([0.0, -0.35, 0])

        # 3. Schematic cheese wedge
        cheese = VGroup(
            Polygon([-0.95, -0.45, 0], [0.95, -0.45, 0], [0.85, 0.55, 0], [-0.95, -0.05, 0],
                    stroke_color=GOLD, stroke_width=3.0, fill_color=GOLD, fill_opacity=0.28),
            Circle(radius=0.13, color=GOLD, fill_color=BG, fill_opacity=0.75, stroke_width=2.0).move_to([-0.15, -0.12, 0]),
            Circle(radius=0.09, color=GOLD, fill_color=BG, fill_opacity=0.75, stroke_width=2.0).move_to([0.38, 0.08, 0]),
        )
        cheese_lab = T("food\nscientist", size=26, color=TEXT, line_spacing=0.9).next_to(cheese, DOWN, buff=0.32)
        g3 = VGroup(cheese, cheese_lab).move_to([4.0, -0.35, 0])

        # Cue: "pharmaceutical chemists"
        self.at("pharmaceutical chemists")
        self.play(FadeIn(g1, shift=UP * 0.2), run_time=0.45)
        self.play(g1[0].animate.scale(1.08), run_time=0.35, rate_func=there_and_back)

        # Cue: "biotech engineers"
        self.at("biotech engineers")
        self.play(FadeIn(g2, shift=UP * 0.2), run_time=0.45)
        self.play(g2[0].animate.scale(1.08), run_time=0.35, rate_func=there_and_back)

        # Cue: "food scientists"
        self.at("food scientists")
        self.play(FadeIn(g3, shift=UP * 0.2), run_time=0.45)
        self.play(g3[0].animate.scale(1.08), run_time=0.35, rate_func=there_and_back)
        self.finish()


# =============================================================================
# S08: COLLEGE — SPECIFIC ACTIVITY READOUT (LEVEL BADGE hops 1 → 2)
# =============================================================================
class S08ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Start at High school, hop to College
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Live trackers: activity (units), protein (mg), target fraction inside protein
        act_t = ValueTracker(1.0)    # normalized 1.0 → 0.55
        prot_t = ValueTracker(1.0)   # normalized 1.0 → 0.20 (target stays ~0.55 of initial)
        targ_m = ValueTracker(0.14)  # target band height proportion

        bar_base_y = -1.65
        max_h = 3.1
        # Total activity bar (MAGENTA)
        act_bg = Line([-4.6, bar_base_y, 0], [-3.3, bar_base_y, 0], color=TEXT, stroke_width=2.5)
        act_bar = always_redraw(lambda: Rectangle(
            width=1.05, height=max(0.08, max_h * act_t.get_value()),
            fill_color=C_ASSAY, fill_opacity=0.88, stroke_color=WHITE, stroke_width=1.5
        ).move_to([-3.95, bar_base_y + max(0.08, max_h * act_t.get_value()) / 2, 0]))
        act_lab = T("total activity\n(units)", size=24, color=C_ASSAY, line_spacing=0.9).move_to([-3.95, -2.35, 0])

        # Total protein bar (GRAY with TEAL target band inside)
        prot_bg = Line([-2.2, bar_base_y, 0], [-0.9, bar_base_y, 0], color=TEXT, stroke_width=2.5)
        prot_bar = always_redraw(lambda: Rectangle(
            width=1.05, height=max(0.10, max_h * prot_t.get_value()),
            fill_color=C_OTHER, fill_opacity=0.82, stroke_color=WHITE, stroke_width=1.5
        ).move_to([-1.55, bar_base_y + max(0.10, max_h * prot_t.get_value()) / 2, 0]))
        teal_band = always_redraw(lambda: Rectangle(
            width=1.02, height=max(0.06, max_h * min(targ_m.get_value(), prot_t.get_value())),
            fill_color=C_TARGET, fill_opacity=0.95, stroke_width=0
        ).move_to([-1.55, bar_base_y + max(0.06, max_h * min(targ_m.get_value(), prot_t.get_value())) / 2, 0]))
        prot_lab = T("total protein\n(mg)", size=24, color=C_OTHER, line_spacing=0.9).move_to([-1.55, -2.35, 0])

        # Specific activity gauge (GREEN) driven by act_t / prot_t normalized
        sa_val = ValueTracker(0.18)
        sa_dial = dial(sa_val, center=[3.25, -0.85, 0], radius=1.35,
                       label="specific activity", color=C_SA, fmt="{:.1f}×", scale=5.55, size=34)

        self.add(act_bg, act_bar, act_lab, prot_bg, prot_bar, teal_band, prot_lab)

        # Cue: "how do you" — Hex hops from High school to College
        self.at("how do you")
        hop_badge(self, badge, 2, run_time=0.6)

        # Cue: "total activity falls"
        self.at("total activity falls")
        self.play(
            act_t.animate.set_value(0.65),
            prot_t.animate.set_value(0.28),
            targ_m.animate.set_value(0.12),
            run_time=2.6,
        )

        # Cue: "divided by milligrams"
        self.at("divided by milligrams")
        formula = M("specific activity = units ÷ mg", size=28, color=C_SA).move_to([1.95, 2.25, 0])
        self.play(FadeIn(formula, shift=UP * 0.12), run_time=0.8)

        # Cue: "equally active"
        self.at("equally active")
        note = T("same assay, same activity per molecule", size=24, color=TEXT).move_to([1.95, 1.55, 0])
        self.play(FadeIn(note), run_time=0.7)

        # Cue: "rises as"
        self.at("rises as")
        self.play(FadeIn(sa_dial), run_time=0.45)
        self.play(
            prot_t.animate.set_value(0.16),
            targ_m.animate.set_value(0.115),
            sa_val.animate.set_value(0.73),
            run_time=2.2,
        )
        self.finish()


# =============================================================================
# S09: COLLEGE — PREDICT TABLE (numbers kept on screen through s10_pause)
# =============================================================================
def build_predict_table():
    """Shared table builder so S09, S10Pause, and S11 match pixel-for-pixel."""
    formula = M("specific activity = units ÷ mg", size=28, color=C_SA).move_to([0.95, 2.38, 0])
    # Header row
    col_xs = [-4.2, -1.6, 1.15, 4.15]
    hy = 1.42
    headers = VGroup(
        T("Step", size=25, color=TEXT, weight=BOLD).move_to([col_xs[0], hy, 0]),
        T("Activity\n(units)", size=24, color=C_ASSAY, weight=BOLD, line_spacing=0.85).move_to([col_xs[1], hy, 0]),
        T("Protein\n(mg)", size=24, color=C_OTHER, weight=BOLD, line_spacing=0.85).move_to([col_xs[2], hy, 0]),
        T("Specific activity\n(units/mg)", size=24, color=C_SA, weight=BOLD, line_spacing=0.85).move_to([col_xs[3], hy, 0]),
    )
    h_line = Line([-5.6, 0.85, 0], [5.85, 0.85, 0], color=GREY, stroke_width=2.5)
    m_line = Line([-5.6, -0.35, 0], [5.85, -0.35, 0], color=GREY, stroke_width=2.0)
    b_line = Line([-5.6, -1.55, 0], [5.85, -1.55, 0], color=GREY, stroke_width=2.0)

    r1y, r2y = 0.25, -0.95
    r1_name = T("Start", size=28, color=TEXT, weight=BOLD).move_to([col_xs[0], r1y, 0])
    r2_name = T("After column", size=26, color=TEXT, weight=BOLD).move_to([col_xs[0], r2y, 0])

    r1_act = M("1,000", size=30, color=C_ASSAY).move_to([col_xs[1], r1y + 0.14, 0])
    r1_act_bar = Rectangle(width=1.4, height=0.22, fill_color=C_ASSAY, fill_opacity=0.85, stroke_width=0).move_to([col_xs[1], r1y - 0.28, 0])
    r1_prot = M("100", size=30, color=C_OTHER).move_to([col_xs[2], r1y + 0.14, 0])
    r1_prot_bar = Rectangle(width=1.4, height=0.22, fill_color=C_OTHER, fill_opacity=0.85, stroke_width=0).move_to([col_xs[2], r1y - 0.28, 0])
    r1_q = M("?", size=34, color=GOLD).move_to([col_xs[3], r1y, 0])

    r2_act = M("500", size=30, color=C_ASSAY).move_to([col_xs[1], r2y + 0.14, 0])
    r2_act_bar = Rectangle(width=0.70, height=0.22, fill_color=C_ASSAY, fill_opacity=0.85, stroke_width=0).move_to([col_xs[1] - 0.35, r2y - 0.28, 0])
    r2_prot = M("5", size=30, color=C_OTHER).move_to([col_xs[2], r2y + 0.14, 0])
    r2_prot_bar = Rectangle(width=0.07, height=0.22, fill_color=C_OTHER, fill_opacity=0.90, stroke_width=0).move_to([col_xs[2] - 0.665, r2y - 0.28, 0])
    r2_q = M("?", size=34, color=GOLD).move_to([col_xs[3], r2y, 0])

    g = VGroup(formula, headers, h_line, m_line, b_line, r1_name, r2_name,
               r1_act, r1_act_bar, r1_prot, r1_prot_bar, r1_q,
               r2_act, r2_act_bar, r2_prot, r2_prot_bar, r2_q)
    g.formula = formula
    g.r1_act, g.r1_prot, g.r1_q = r1_act, r1_prot, r1_q
    g.r2_act, g.r2_prot, g.r2_q = r2_act, r2_prot, r2_q
    g.r1_act_bar, g.r1_prot_bar = r1_act_bar, r1_prot_bar
    g.r2_act_bar, g.r2_prot_bar = r2_act_bar, r2_prot_bar
    g.col_xs, g.r1y, g.r2y = col_xs, r1y, r2y
    return g


class S09ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic example")
        tbl = build_predict_table()
        # Show frame immediately; values fill on spoken cues
        self.add(badge, tag, tbl.formula, tbl[1], tbl[2], tbl[3], tbl[4], tbl[5], tbl[6])

        # Cue: "extract has" (1,000 units)
        self.at("extract has")
        self.play(FadeIn(tbl.r1_act), GrowFromEdge(tbl.r1_act_bar, LEFT), run_time=1.0)

        # Cue: "100" (100 milligrams)
        self.at("100")
        self.play(FadeIn(tbl.r1_prot), GrowFromEdge(tbl.r1_prot_bar, LEFT), FadeIn(tbl.r1_q), run_time=1.0)

        # Cue: "500" (500 units remain)
        self.at("500")
        self.play(FadeIn(tbl.r2_act), GrowFromEdge(tbl.r2_act_bar, LEFT), run_time=0.9)

        # Cue: "5 milligrams"
        self.at("5 milligrams")
        self.play(FadeIn(tbl.r2_prot), GrowFromEdge(tbl.r2_prot_bar, LEFT), FadeIn(tbl.r2_q), run_time=0.9)

        # Cue: "how much purer"
        self.at("how much purer")
        q = question_card("How much purer is the sample?", y=-2.85, color=GOLD, size=32)
        self.play(FadeIn(q.question, shift=UP * 0.12), run_time=0.55)
        self.finish()


# =============================================================================
# S10: SILENT PREDICT PAUSE (4.5 s, no level badge)
# =============================================================================
class S10Pause(PredictPause):
    QUESTION = "How much purer is the sample?"
    CARD = {"y": -2.85, "size": 32}
    RING_AT = (5.8, -2.35, 0)
    SECONDS = 4.5

    def backdrop(self):
        return VGroup(build_predict_table(), scope_tag("schematic example"))


# =============================================================================
# S11: COLLEGE — ANSWER (same table, fills answers live)
# =============================================================================
class S11ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic example")
        tbl = build_predict_table()
        self.add(badge, tag, tbl)

        # Cue: "1000 divided"
        self.at("1000 divided")
        calc1 = M("1,000 ÷ 100 = 10", size=28, color=C_SA).move_to([0.95, 2.38, 0])
        # Replace formula briefly? No, keep formula clear; show calculation directly in cell 1 then swap
        self.play(tbl.r1_q.animate.set_color(C_SA), run_time=0.35)

        # Cue: "is 10"
        self.at("is 10")
        ans1 = M("10", size=34, color=C_SA).move_to(tbl.r1_q.get_center())
        self.play(swap(tbl.r1_q, ans1, run_time=0.45))

        # Cue: "500 divided"
        self.at("500 divided")
        self.play(tbl.r2_q.animate.set_color(C_SA), run_time=0.35)

        # Cue: "is 100"
        self.at("is 100")
        ans2 = M("100", size=34, color=C_SA).move_to(tbl.r2_q.get_center())
        self.play(swap(tbl.r2_q, ans2, run_time=0.45))

        # Cue: "10 times higher"
        self.at("10 times higher")
        calc = M("100 ÷ 10 = 10", size=30, color=C_SA).move_to([-0.8, -2.55, 0])
        tag_10x = chip("10× specific activity", color=C_SA, size=28).move_to([3.1, -2.55, 0])
        self.play(FadeIn(calc, shift=UP * 0.1), run_time=0.45)
        self.play(FadeIn(tag_10x, shift=LEFT * 0.12), run_time=0.45)

        # Cue: "kept half"
        self.at("kept half")
        half_arrow = Arrow([-0.68, tbl.r1y + 0.08, 0], [-0.68, tbl.r2y + 0.08, 0],
                           color=C_ASSAY, stroke_width=3.2, buff=0, max_tip_length_to_length_ratio=0.22)
        half_tag = chip("× ½", color=C_ASSAY, size=24).move_to([-0.14, (tbl.r1y + tbl.r2y) / 2, 0])
        half_tag.set_z_index(10)
        # The opaque '× ½' chip intentionally sits over the table divider line between rows 1 and 2
        tbl[3].layout_ok = True
        self.play(
            tbl.r1_act.animate.scale(1.12),
            tbl.r2_act.animate.scale(1.12),
            Create(half_arrow),
            FadeIn(half_tag),
            run_time=0.65,
        )

        # Cue: "tenfold purer"
        self.at("tenfold purer")
        self.play(tag_10x.animate.scale(1.12), run_time=0.35, rate_func=there_and_back)
        self.finish()


# =============================================================================
# S12: GRADUATE — CONTROLS (LEVEL BADGE hops 2 → 3)
# =============================================================================
class S12GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Start at College, hop to Graduate
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Panel 1: no-protein control
        p1_head = scene_title("no-protein control", y=3.12, x=0.25, color=C_ASSAY, size=34)
        ctrl_tube = small_tube(width=1.25, height=2.65, liquid_frac=0.60, liquid_color="#D8F3FA",
                               stroke_color=TEXT, stroke_width=3.0).move_to([-3.6, -0.35, 0])
        no_prot_lab = T("no protein\nreagents only", size=24, color=TEXT, line_spacing=0.9).next_to(ctrl_tube, DOWN, buff=0.22)
        P = Plot(box=(-1.1, 5.2, -1.65, 1.85), xr=(0, 10), yr=(0, 1.0),
                 xticks=[0, 5, 10], yticks=[(0.15, "bg"), (0.8, "high")],
                 xlabel="time", ylabel="signal", color=GREY, size=22, label_size=24)
        bg_line = P.hline(0.15, "background", color=GREY, size=22, dashed=True)

        self.add(p1_head, ctrl_tube, no_prot_lab, P, bg_line)

        # Cue: "what could fool" — Hex hops from College to Graduate
        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # Cue: "no activity above background"
        self.at("no activity above background")
        tx = ValueTracker(0.0)
        flat_curve = P.live_curve(lambda t: 0.15 + 0.015 * np.sin(2.5 * t), tx, color=C_ASSAY, width=5)
        self.add(flat_curve)
        self.play(tx.animate.set_value(10.0), run_time=2.8, rate_func=linear)

        # Cue: "extra signal"
        self.at("extra signal")
        tx2 = ValueTracker(0.0)
        rise_fn = lambda t: 0.15 + 0.68 * (1 - np.exp(-0.35 * t))
        bad_curve = always_redraw(lambda: DashedVMobject(
            P.curve(rise_fn, x0=0, x1=max(0.05, tx2.get_value()), color=C_WARN, width=5),
            num_dashes=18
        ) if tx2.get_value() > 0.1 else VMobject())
        bad_lab = T("unexpected signal", size=26, color=C_WARN, weight=BOLD).move_to([2.95, 1.45, 0])
        self.add(bad_curve)
        self.play(tx2.animate.set_value(10.0), FadeIn(bad_lab), run_time=2.6, rate_func=linear)

        # Clear panel 1, show panel 2: no-bait control
        self.at("beads without bait")
        p2_head = scene_title("no-bait control", y=3.12, x=0.25, color=C_BEAD, size=34)
        col = glass_column(center=[0.1, 0.25, 0], width=2.45, height=4.15)
        bare_beads = make_beads(center=[0.1, 0.25, 0], col_w=2.25, col_h=3.35, rows=4, cols=3,
                                radius=0.29, mode="plain")
        coll = small_tube(width=0.78, height=1.18, liquid_frac=0.0, stroke_color=C_TARGET, stroke_width=3.0).move_to([0.1, -2.65, 0])
        t_flow = VGroup(*[target_protein(height=0.26).move_to([-0.35 + i * 0.35, 2.25, 0]) for i in range(3)])
        self.play(
            FadeOut(p1_head), FadeOut(ctrl_tube), FadeOut(no_prot_lab),
            FadeOut(P), FadeOut(bg_line), FadeOut(flat_curve), FadeOut(bad_curve), FadeOut(bad_lab),
            run_time=0.35,
        )
        self.play(
            FadeIn(p2_head), FadeIn(col), FadeIn(bare_beads), FadeIn(coll), FadeIn(t_flow),
            run_time=0.5,
        )

        # Cue: "let your target pass"
        self.at("let your target pass")
        path_line = Line([0.1, 2.2, 0], [0.1, -2.1, 0], color=WHITE, stroke_width=2.5, stroke_opacity=0.6)
        self.play(
            Create(path_line),
            *[t_flow[i].animate.move_to([0.1 + (i - 1) * 0.16, -2.75 + (i % 2) * 0.15, 0]) for i in range(3)],
            *fill_tube_anim(coll, 0.58, liquid_color=C_TARGET, stroke_color=C_TARGET, stroke_width=3.0),
            run_time=1.35,
        )

        # Cue: "if it stays"
        self.at("if it stays")
        stuck_pt = bare_beads.centers[4] + RIGHT * 0.34
        stuck_outline = DashedVMobject(
            target_protein(height=0.30, color=C_WARN, stroke_width=2.5).set_fill(opacity=0.18).move_to(stuck_pt),
            num_dashes=12
        )
        ret_lab = T("unexpected retention", size=26, color=C_WARN, weight=BOLD).move_to([3.55, 0.25, 0])
        self.play(FadeIn(stuck_outline), FadeIn(ret_lab, shift=LEFT * 0.15), run_time=0.65)
        self.finish()


# =============================================================================
# S13: GRADUATE — LIMITS (plateau + co-purifying contaminant + helper stripped)
# =============================================================================
class S13GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Part 1: specific activity climbs 3 steps and plateaus
        P = Plot(box=(-4.5, 0.8, -1.65, 1.85), xr=(0, 4), yr=(0, 1.0),
                 xticks=[(1, "1"), (2, "2"), (3, "3"), (4, "4")],
                 yticks=[(0.2, "low"), (0.85, "flat")],
                 xlabel="purification step", ylabel="specific activity", color=GREY, size=22, label_size=24)
        sa_fn = lambda x: 0.18 + 0.67 * (1 - np.exp(-1.15 * x))
        tx = ValueTracker(0.08)
        curve = P.live_curve(sa_fn, tx, color=C_SA, width=6)
        dot = P.dot(lambda: tx.get_value(), lambda: sa_fn(tx.get_value()), color=C_SA, ring=WHITE)

        tube = small_tube(width=1.45, height=2.55, liquid_frac=0.58, liquid_color=C_LIQUID,
                          stroke_color=C_TARGET, stroke_width=3.0).move_to([3.35, -0.15, 0])
        t_pair = target_protein(height=0.34).move_to([3.18, -0.25, 0])
        g_cling = other_protein(radius=0.14, seed=2).move_to([3.58, -0.25, 0])
        q_warn = T("?", size=38, color=C_WARN, weight=BOLD).move_to([3.35, 0.55, 0])
        self.add(P, curve, dot, tube)

        # Cue: "stops rising"
        self.at("stops rising")
        self.play(tx.animate.set_value(4.0), run_time=3.2, rate_func=linear)

        # Cue: "travel with your target"
        self.at("travel with your target")
        self.play(FadeIn(t_pair), FadeIn(g_cling), FadeIn(q_warn), run_time=0.55)
        self.play(VGroup(t_pair, g_cling).animate.shift(UP * 0.22), run_time=0.75, rate_func=there_and_back)

        # Part 2: helper stripped away, real effect gauge drops
        self.at("helper your target needs")
        pair_t = target_protein(height=0.46).move_to([-3.65, 0.35, 0])
        pair_h = other_protein(radius=0.22, shape=0, color=C_HELPER).move_to([-1.35, 0.35, 0])
        h_lab = T("helper protein", size=24, color=C_HELPER, weight=BOLD).move_to([-1.35, -0.45, 0])
        t_lab = T("target", size=24, color=C_TARGET, weight=BOLD).move_to([-3.65, -0.45, 0])

        eff = ValueTracker(0.92)
        eff_bg = Rectangle(width=0.68, height=3.15, stroke_color=WHITE, stroke_width=3.0,
                           fill_opacity=0.0).move_to([3.55, -0.15, 0])
        eff_fill = always_redraw(lambda: Rectangle(
            width=0.56, height=max(0.06, 3.0 * eff.get_value()),
            fill_color=WHITE, fill_opacity=0.88, stroke_width=0
        ).move_to([3.55, -1.68 + max(0.06, 3.0 * eff.get_value()) / 2, 0]))
        eff_lab = T("effect", size=28, color=WHITE, weight=BOLD).next_to(eff_bg, UP, buff=0.18)

        # Clear part 1 completely before bringing in part 2 to prevent text/graph overlap
        self.play(
            FadeOut(P), FadeOut(curve), FadeOut(dot), FadeOut(tube),
            FadeOut(t_pair), FadeOut(g_cling), FadeOut(q_warn),
            run_time=0.35,
        )
        self.play(
            FadeIn(pair_t), FadeIn(pair_h), FadeIn(h_lab), FadeIn(t_lab),
            FadeIn(eff_bg), FadeIn(eff_fill), FadeIn(eff_lab),
            run_time=0.45,
        )
        # Strip helper aside, drop effect gauge low with RED warning mark
        warn_tri = Polygon([-0.34, -0.28, 0], [0.34, -0.28, 0], [0, 0.36, 0],
                           stroke_color=C_WARN, stroke_width=3.2, fill_color=C_WARN, fill_opacity=0.25)
        warn_x = T("!", size=26, color=C_WARN, weight=BOLD).move_to(warn_tri.get_center() + DOWN * 0.08)
        warn_m = VGroup(warn_tri, warn_x).move_to([4.65, -0.15, 0])
        self.play(
            pair_h.animate.shift(RIGHT * 2.15 + DOWN * 0.95),
            h_lab.animate.shift(RIGHT * 2.15 + DOWN * 0.95),
            eff.animate.set_value(0.18),
            FadeIn(warn_m),
            run_time=2.0,
        )

        # Cue: "test it on the real effect"
        self.at("test it on the real effect")
        self.play(eff_bg.animate.set_stroke(color=GOLD, width=5.5), run_time=0.5)
        self.play(eff_bg.animate.set_stroke(color=WHITE, width=3.5), run_time=0.45)
        self.finish()


# =============================================================================
# S14: GRADUATE — WHAT PURIFICATION ENABLED (3 independent icons)
# =============================================================================
class S14GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # 1. Faceted crystal + reaction arrow
        crystal = Polygon([-0.65, -0.1, 0], [-0.2, 0.65, 0], [0.35, 0.52, 0],
                          [0.68, -0.05, 0], [0.15, -0.62, 0], [-0.45, -0.52, 0],
                          stroke_color=C_TARGET, stroke_width=3.0, fill_color=C_TARGET, fill_opacity=0.20)
        rx_arrow = Arrow([-0.35, 0.0, 0], [0.38, 0.0, 0], color=GOLD, stroke_width=3.2, buff=0)
        c_lab = T("enzymes can\nbe proteins", size=26, color=TEXT, line_spacing=0.9).next_to(crystal, DOWN, buff=0.35)
        g1 = VGroup(crystal, rx_arrow, c_lab).move_to([-4.05, -0.35, 0])

        # 2. Signal dot docking on receptor cup
        cup = Arc(radius=0.48, start_angle=PI, angle=PI, color=TEXT, stroke_width=4.0)
        sig_dot = Dot(radius=0.17, color=C_BAIT).move_to(cup.get_top() + UP * 0.68)
        g_lab = T("growth\nfactors", size=26, color=TEXT, line_spacing=0.9).next_to(cup, DOWN, buff=0.42)
        g2 = VGroup(cup, sig_dot, g_lab).move_to([0.0, -0.35, 0])

        # 3. Glass test tube with interlocking turning gears
        tube = small_tube(width=1.45, height=2.25, liquid_frac=0.52, liquid_color=C_LIQUID,
                          stroke_color=TEXT, stroke_width=2.8)
        gear1 = RegularPolygon(n=8, radius=0.26, stroke_color=GOLD, stroke_width=3.0,
                               fill_color=GOLD, fill_opacity=0.28).move_to(tube.get_center() + LEFT * 0.22 + UP * 0.05)
        gear2 = RegularPolygon(n=8, radius=0.22, stroke_color=C_TARGET, stroke_width=3.0,
                               fill_color=C_TARGET, fill_opacity=0.28).move_to(tube.get_center() + RIGHT * 0.22 + DOWN * 0.16)
        r_lab = T("rebuilt cell\nreactions", size=26, color=TEXT, line_spacing=0.9).next_to(tube, DOWN, buff=0.30)
        g3 = VGroup(tube, gear1, gear2, r_lab).move_to([4.05, -0.35, 0])

        # Cue: "enzymes can be proteins"
        self.at("enzymes can be proteins")
        self.play(FadeIn(g1, shift=UP * 0.18), run_time=0.55)

        # Cue: "growth factors"
        self.at("growth factors")
        self.play(FadeIn(g2, shift=UP * 0.18), run_time=0.4)
        self.play(sig_dot.animate.move_to(cup.get_center() + UP * 0.06), run_time=0.65)

        # Cue: "rebuilding cell reactions"
        self.at("rebuilding cell reactions")
        self.play(FadeIn(g3, shift=UP * 0.18), run_time=0.45)
        gear1.add_updater(lambda m, dt: m.rotate(1.6 * dt))
        gear2.add_updater(lambda m, dt: m.rotate(-1.9 * dt))
        self.wait(1.6)
        self.finish()


# =============================================================================
# S15: CLOSE — FULL HOP LADDER + PURIFIED TUBE & ACTIVITY METER
# =============================================================================
class S15Close(SpokenScene):
    def construct(self):
        tag = scope_tag("schematic")
        lad = HopLadder(
            [
                {"level": "Grade 7"},
                {"level": "High school"},
                {"level": "College"},
                {"level": "Graduate"},
            ],
            here=3,
            x=-5.65,
            y_bottom=-2.45,
            spacing=1.32,
            text_w=5.1,
            hex_h=0.68,
            level_size=22,
            title_size=24,
            note_size=22,
        )
        # Visual picture on the right: crowded cell pouring through compact column into purified tube
        cell = schematic_cell(center=[3.35, 2.15, 0], radius=0.62)
        col = glass_column(center=[3.35, 0.25, 0], width=1.18, height=1.85)
        tube = small_tube(width=1.05, height=1.45, liquid_frac=0.60, liquid_color=C_TARGET,
                          stroke_color=C_TARGET, stroke_width=3.0).move_to([3.35, -1.78, 0])
        act_v = ValueTracker(0.15)
        m_bg = Rectangle(width=0.34, height=1.45, stroke_color=TEXT, stroke_width=2.2,
                         fill_opacity=0.0).move_to([4.55, -1.78, 0])
        m_fill = always_redraw(lambda: Rectangle(
            width=0.26, height=max(0.04, 1.38 * act_v.get_value()),
            fill_color=C_ASSAY, fill_opacity=0.90, stroke_width=0
        ).move_to([4.55, -2.47 + max(0.04, 1.38 * act_v.get_value()) / 2, 0]))
        m_lab = T("activity", size=22, color=C_ASSAY, weight=BOLD).next_to(m_bg, UP, buff=0.12)

        t_mols = VGroup(*[target_protein(height=0.20).move_to([3.35 + (i - 2) * 0.16, 2.15 + (i % 2) * 0.16, 0])
                          for i in range(5)])
        g_mols = VGroup(*[other_protein(radius=0.075, seed=i).move_to([3.35 + (i - 2.5) * 0.15, 2.02, 0])
                          for i in range(5)])

        self.add(lad, tag, cell, col, tube, m_bg, m_fill, m_lab, t_mols, g_mols)

        # Single-word cues required by TASK.md
        self.at("scientists")
        self.play(FadeIn(lad.fill(0, "Sort one kind, trait by trait")), run_time=0.45)

        self.at("one")
        self.play(FadeIn(lad.fill(1, "Columns sort by charge, size, bait")), run_time=0.45)

        self.at("thousands")
        self.play(
            FadeIn(lad.fill(2, "Specific activity estimates purity")),
            *[t_mols[i].animate.move_to([3.35 + (i - 2) * 0.15, -1.92 + (i % 2) * 0.24, 0]) for i in range(5)],
            *[g_mols[i].animate.move_to([3.35 + (i - 0.5) * 0.24, -1.78, 0]) for i in range(2)],
            *[g_mols[i].animate.move_to([3.35 + (i - 3) * 0.20, 0.35, 0]) for i in range(2, 5)],
            act_v.animate.set_value(0.92),
            run_time=0.95,
        )

        self.at("sorting")
        self.play(FadeIn(lad.fill(3, "Check what the assay misses")), run_time=0.45)
        self.finish()


# =============================================================================
# S16: STANDARD END CARD (word-for-word endLine from script.json)
# =============================================================================
class S16End(EndCard):
    LINE = "Scientists pull one protein from thousands\nby sorting step by step and following its activity."
