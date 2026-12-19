"""Heterologous Expression — ladder film (16 scenes, ~172 s).

COLOUR MAP (one colour per concept for the entire film):
- DNA / selected gene:     GOLD   (#D4A843)  — selected gene region on DNA strips & recipe card
- RNA strip:               BLUE               — copied or directly delivered RNA
- Target protein:          TEAL   (#3FB8C0)  — the protein of interest & new dish analogy
- Native / other proteins: NATIVE (#B8C0CC)  — cell's own proteins, DNA backbone, machine, gray dishes
- Passed check:            GREEN              — verification check passed
- Failed check:            RED                — verification check failed (reserved for failed checks)
- Cell-count bars:         WHITE              — schematic Start/End population count bars (never gold)
- Primary text / outlines: TEXT               — labels, cell membranes, dish rims, ladder rails/rungs
- Subtle structural cues:  GREY               — dashed guides, clock ticks, scope_tag

ONE PICTURE OF THE WORLD:
A dark-ground view of cells inside culture dishes, filled with pale gray native proteins and (when
expressed) a TEAL protein whose gene is a GOLD strip on DNA (copied to a BLUE RNA strip). The
upper-left corner carries the four-rung hop ladder badge (Grade 7 at bottom, Graduate at top), with
Hex marking the current level; the top-right stays empty.

SCENE-BY-SCENE MOTION (what changes on screen and what drives it):
- s00_hook:           Zoom from culture dish into one cell; 18 native gray proteins move along
                      deterministic bounded paths (seed 7); one TEAL protein interacts with a
                      neighbor and receives a GOLD '?' on the question.
- s01_title:          Standard TitleCard ("Methods Library" / "Heterologous Expression").
- s02_g7_recipe:      Cell recedes; GOLD recipe card slides above a schematic oven; oven heats as
                      card moves into place and a new TEAL dish appears on the tray of gray dishes.
- s03_g7_gene:        Recipe card morphs into a DNA strip with a GOLD 'gene' segment; a second dish
                      appears; a prepared copy of the GOLD gene travels in a droplet along a 'lab
                      delivery' arrow; TEAL proteins emerge in the new cell; right dish expands.
- s04_hs_host:        Hex hops Grade 7 -> High school; zoom into host cell with nucleus; brief
                      'human cells' and 'frog egg cell' icons pop in and clear; multiple GOLD DNA
                      strips enter in droplets and one settles inside the nucleus.
- s05_hs_expression:  Inside the same cell, a BLUE RNA strip forms beside the GOLD DNA, exits to
                      a gray machine, and a TEAL protein emerges. A second BLUE RNA enters directly
                      from outside to the machine and yields another TEAL protein.
- s06_hs_uses:        Host dish shrinks slightly; three small schematic objects pop in one per job
                      ('drug researcher', 'geneticist', 'biochemist') and clear at sentence end.
- s07_col_control:    Hex hops High school -> College; two matching dishes with equal populations
                      (6 cells each, seed 11) and equal WHITE 'Start' bars; droplets deliver DNA
                      with GOLD gene (right) vs without gene (left); TEAL proteins appear right.
- s08_col_predict:    'Without gene' swaps to 'Control'; unnumbered clock sweeps; dishes transition
                      to paired WHITE Start/End bar groups (Control 1.4->2.2, Gene added 1.4->3.4)
                      and the predict question appears.
- s09_pause:          PredictPause (4.5 s): holds the exact Start/End bar chart and question.
- s10_col_answer:     Horizontal line links equal Start bar tops; WHITE gain brackets span Start
                      to End beside each group; 'Gene added' label highlights.
- s11_grad_checks:    Hex hops College -> Graduate; bars switch to 'If no extra growth' (equal End
                      bars); single cell checks 'made it' (check/cross) and 'location' using the
                      exact s00 target zone (check/cross); returns to equal End bars with '?'.
- s12_grad_limits:    One gene-added cell shows a dotted indirect arrow through a gray host protein
                      to a small count panel ('Possible indirect effect'); switches to paired
                      original-cell dishes where gene removal fades TEAL protein over a clock sweep,
                      leaving a '?' for their growth comparison.
- s13_grad_uses:      Host cell held at left; three schematic icons pop in and animate in place
                      ('Heat sensors' warming/opening, 'Lipid and channel' lipids & current falling,
                      'Electrical synapses' thick forward arrow replaced by thin reverse arrow),
                      then clear at sentence end.
- s14_close:          Corner badge expands into the full HopLadder at left; each rung fills on its
                      cue; TEAL protein pulses once on 'protein'; right side pulls back to show host
                      dish beside the original cell.
- s15_end:            Standard EndCard with script.endLine.
"""
from bp_parts import *
from bp_ladder import HopLadder, fit_width

# ------------------------------------------------------------------ Film palette
NATIVE = "#B8C0CC"   # pale gray native proteins, DNA backbone, machine, ordinary dishes
DARK_PANEL = "#121821"
OVEN_BODY = "#2A323F"
OVEN_GLASS = "#151A22"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Give cells a new gene",
    "Let cells make the protein",
    "Compare growth with a control",
    "Check what caused the response",
]

# Expected location of the TEAL protein inside a unit-radius cell (shared by s00 and s11)
TARGET_REL = np.array([0.45, 0.24, 0.0])

# Schematic bar heights (no numbers or units shown on screen)
BAR_START = 1.4
BAR_CTRL_END = 2.2
BAR_GENE_END = 3.4


# ------------------------------------------------------------------ Level badge
class LevelBadge(VGroup):
    """Mini 4-rung hop ladder in the top-left box (x -6.3..-3.6, y 1.7..3.5)."""

    def __init__(self, level_index=0):
        super().__init__()
        self.level_index = level_index
        self.x = -5.85
        self.half = 0.26
        self.y_bottom = 1.98
        self.spacing = 0.32
        top = self.rung_y(3)

        self.rails = VGroup(*[
            Line([self.x + s * self.half, self.y_bottom - 0.14, 0],
                 [self.x + s * self.half, top + 0.34, 0],
                 color=TEXT, stroke_width=2.8)
            for s in (-1, 1)
        ])
        self.rungs = VGroup(*[
            Line([self.x - self.half, self.rung_y(i), 0],
                 [self.x + self.half, self.rung_y(i), 0],
                 color=TEXT, stroke_width=3.6)
            for i in range(4)
        ])
        for m in (*self.rails, *self.rungs):
            m.set_cap_style(CapStyleType.ROUND)

        self.gold = Line(
            [self.x - self.half * 0.85, self.rung_y(level_index), 0],
            [self.x + self.half * 0.85, self.rung_y(level_index), 0],
            color=GOLD, stroke_width=4.2,
        )
        self.hex = hex_mascot(0.42)
        self.hex.move_to(self.stand(level_index))
        self.hex.layout_ok = True
        self.gold.layout_ok = True

        self.name_pos = np.array([-5.38, 2.58, 0.0])
        self.name = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
        self.name.move_to(self.name_pos, aligned_edge=LEFT)

        self.add(self.rails, self.rungs, self.gold, self.hex, self.name)

    def rung_y(self, i):
        return self.y_bottom + i * self.spacing

    def stand(self, i):
        return np.array([self.x, self.rung_y(i) + self.hex.height / 2 + 0.03, 0.0])


def level_badge(level_index):
    return LevelBadge(level_index)


def hop_badge(scene, badge, new_index, run_time=0.6):
    """Animate Hex hopping up one rung, gold bar moving up, name swapping, single scale pulse."""
    old_name = badge.name
    new_name = T(LEVEL_NAMES[new_index], size=32, color=GOLD, weight=BOLD)
    new_name.move_to(badge.name_pos, aligned_edge=LEFT)
    badge.level_index = new_index
    badge.name = new_name
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(badge.stand(new_index)),
        badge.gold.animate.move_to([badge.x, badge.rung_y(new_index), 0]),
        Succession(FadeOut(old_name, run_time=run_time * 0.4), FadeIn(new_name, run_time=run_time * 0.6)),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(old_name)
    badge.add(new_name)
    scene.play(
        badge.hex.animate.scale(1.22),
        run_time=0.14,
        rate_func=there_and_back,
    )


# ------------------------------------------------------------------ Shared geometry builders
def make_blob(radius=0.16, color=NATIVE, seed=0):
    """Simple smooth schematic protein shape (not a molecular structure)."""
    rng = np.random.default_rng(seed)
    kind = int(rng.integers(0, 3))
    if kind == 0:
        m = Circle(radius=radius, fill_color=color, fill_opacity=0.92, stroke_color=TEXT, stroke_width=1.2)
    elif kind == 1:
        m = RoundedRectangle(corner_radius=radius * 0.65, width=radius * 2.25, height=radius * 1.25,
                             fill_color=color, fill_opacity=0.92, stroke_color=TEXT, stroke_width=1.2)
    else:
        m = Ellipse(width=radius * 2.1, height=radius * 1.45,
                    fill_color=color, fill_opacity=0.92, stroke_color=TEXT, stroke_width=1.2)
    m.rotate(float(rng.uniform(0, PI)))
    return m


def make_dna_strip(width=2.6, height=0.22, has_gene=True, gene_frac=0.34, gene_offset=0.0):
    """Horizontal DNA strip: NATIVE backbone with optional GOLD gene segment."""
    base = RoundedRectangle(corner_radius=height * 0.45, width=width, height=height,
                            fill_color=NATIVE, fill_opacity=0.85, stroke_color=TEXT, stroke_width=1.6)
    g = VGroup(base)
    if has_gene:
        gw = width * gene_frac
        seg = RoundedRectangle(corner_radius=height * 0.38, width=gw, height=height * 1.08,
                               fill_color=GOLD, fill_opacity=1.0, stroke_color=GOLD, stroke_width=1.0)
        seg.move_to(base.get_center() + RIGHT * gene_offset)
        g.add(seg)
        g.gene = seg
    else:
        g.gene = None
    g.base = base
    return g


def make_rna_strip(width=1.35, height=0.14):
    """Simple BLUE RNA strip (clean bar, not a molecular structure)."""
    return RoundedRectangle(corner_radius=height * 0.45, width=width, height=height,
                            fill_color=BLUE, fill_opacity=0.96, stroke_color=TEXT, stroke_width=1.0)


def make_droplet(content, pad=0.16):
    """Clear schematic delivery droplet around a DNA/RNA strip."""
    r = max(content.width, content.height) * 0.56 + pad
    ring = Circle(radius=r, fill_color=TEXT, fill_opacity=0.08, stroke_color=TEXT, stroke_width=2.0)
    return VGroup(ring, content.copy().move_to(ring))


def make_dish(center, radius=1.55, stroke_width=3.2):
    """Top-down circular culture dish."""
    c = np.array(center, dtype=float)
    outer = Circle(radius=radius, fill_color=DARK_PANEL, fill_opacity=0.92,
                   stroke_color=TEXT, stroke_width=stroke_width).move_to(c)
    inner = Circle(radius=radius * 0.91, fill_opacity=0.0,
                   stroke_color=GREY, stroke_width=1.2).move_to(c)
    return VGroup(outer, inner)


def make_host_cell(center, radius=2.3, with_nucleus=True, nucleus_r_frac=0.40, nucleus_shift=(-0.22, -0.05)):
    """Schematic cell with optional nucleus."""
    c = np.array(center, dtype=float)
    mem = Circle(radius=radius, fill_color="#223244", fill_opacity=0.96,
                 stroke_color=TEXT, stroke_width=3.6).move_to(c)
    g = VGroup(mem)
    g.mem = mem
    if with_nucleus:
        nr = radius * nucleus_r_frac
        nc = c + np.array([nucleus_shift[0] * radius, nucleus_shift[1] * radius, 0.0])
        nuc = Circle(radius=nr, fill_color="#293B52", fill_opacity=0.96,
                     stroke_color=NATIVE, stroke_width=2.6).move_to(nc)
        g.add(nuc)
        g.nuc = nuc
    else:
        g.nuc = None
    return g


def make_ribosome(scale=1.0):
    """Simple pale gray protein-making machine (two rounded lobes)."""
    top = RoundedRectangle(corner_radius=0.18, width=0.92 * scale, height=0.42 * scale,
                           fill_color=NATIVE, fill_opacity=0.92, stroke_color=TEXT, stroke_width=1.8)
    bot = RoundedRectangle(corner_radius=0.14, width=0.72 * scale, height=0.30 * scale,
                           fill_color=NATIVE, fill_opacity=0.82, stroke_color=TEXT, stroke_width=1.6)
    bot.next_to(top, DOWN, buff=-0.05 * scale)
    return VGroup(bot, top)


def make_mini_cells(center, dish_r=1.55, count=6, seed=11, has_teal=False, has_gold=False):
    """Equal population of small cells positioned cleanly inside a dish."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    # Fixed well-spaced ring + center pattern so counts match visually across both dishes
    offsets = [
        (0.0, 0.0),
        (0.56, 0.02),
        (-0.56, -0.02),
        (0.28, 0.50),
        (-0.29, 0.49),
        (0.02, -0.54),
    ][:count]
    cells = VGroup()
    for i, (ox, oy) in enumerate(offsets):
        pos = c + np.array([ox * dish_r, oy * dish_r, 0.0])
        cr = dish_r * 0.21
        body = Circle(radius=cr, fill_color="#1A2634", fill_opacity=0.96,
                      stroke_color=TEXT, stroke_width=2.0).move_to(pos)
        cell = VGroup(body)
        # two tiny native gray protein dots
        cell.add(Dot(pos + np.array([-cr * 0.36, cr * 0.22, 0.0]), radius=cr * 0.14, color=NATIVE))
        cell.add(Dot(pos + np.array([cr * 0.32, -cr * 0.28, 0.0]), radius=cr * 0.14, color=NATIVE))
        if has_gold:
            gdot = RoundedRectangle(corner_radius=0.02, width=cr * 0.55, height=cr * 0.16,
                                    fill_color=GOLD, fill_opacity=1.0, stroke_width=0).move_to(pos + np.array([0.0, -cr * 0.05, 0.0]))
            cell.add(gdot)
        if has_teal:
            tdot = Dot(pos + np.array([cr * 0.26, cr * 0.30, 0.0]), radius=cr * 0.17, color=TEAL)
            cell.add(tdot)
        cell._phase = float(rng.uniform(0, TAU))
        cell._base = pos.copy()
        cells.add(cell)
    return cells


def attach_dish_drift(cells, amp=0.045, speed=1.35):
    """Deterministic gentle drift for cells inside a dish (anchored at current positions)."""
    for c in cells:
        c._base = c.get_center().copy()
    clock = {"t": 0.0}

    def step(mob, dt):
        clock["t"] += dt
        for k, c in enumerate(mob):
            ang = c._phase + speed * clock["t"] * (0.85 + 0.08 * (k % 3))
            c.move_to(c._base + np.array([amp * np.cos(ang), amp * 0.7 * np.sin(ang * 1.15), 0.0]))

    cells.add_updater(step)
    return cells


def make_clock(center, radius=0.58):
    """Simple unnumbered schematic clock (circle + hour/min hands, no digits)."""
    c = np.array(center, dtype=float)
    face = Circle(radius=radius, fill_color=DARK_PANEL, fill_opacity=0.95,
                  stroke_color=TEXT, stroke_width=3.0).move_to(c)
    ticks = VGroup(*[
        Line(c + radius * 0.80 * np.array([np.cos(a), np.sin(a), 0.0]),
             c + radius * 0.94 * np.array([np.cos(a), np.sin(a), 0.0]),
             color=GREY, stroke_width=2.0)
        for a in np.linspace(0, TAU, 12, endpoint=False)
    ])
    hand_long = Line(c, c + UP * radius * 0.70, color=TEXT, stroke_width=3.2)
    hand_short = Line(c, c + RIGHT * radius * 0.44, color=TEXT, stroke_width=3.8)
    pin = Dot(c, radius=0.05, color=TEXT)
    g = VGroup(face, ticks, hand_short, hand_long, pin)
    g.center_pt = c
    g.hand_long = hand_long
    g.hand_short = hand_short
    return g


def make_check_mark(center, size=0.45):
    c = np.array(center, dtype=float)
    pts = [c + np.array([-0.45 * size, -0.05 * size, 0.0]),
           c + np.array([-0.10 * size, -0.40 * size, 0.0]),
           c + np.array([0.52 * size, 0.42 * size, 0.0])]
    m = VMobject(stroke_color=GREEN, stroke_width=8.5, fill_opacity=0).set_points_as_corners(pts)
    m.set_cap_style(CapStyleType.ROUND)
    m.joint_type = LineJointType.ROUND
    return m


def make_cross_mark(center, size=0.42):
    c = np.array(center, dtype=float)
    d = 0.42 * size
    l1 = Line(c + np.array([-d, -d, 0.0]), c + np.array([d, d, 0.0]), stroke_color=RED, stroke_width=8.5)
    l2 = Line(c + np.array([-d, d, 0.0]), c + np.array([d, -d, 0.0]), stroke_color=RED, stroke_width=8.5)
    for l in (l1, l2):
        l.set_cap_style(CapStyleType.ROUND)
    return VGroup(l1, l2)


def build_comparison_bars(ctrl_end=BAR_CTRL_END, gene_end=BAR_GENE_END, start_h=BAR_START,
                          baseline_y=-1.65, bar_w=1.08, gap=0.42):
    """Shared schematic WHITE Start/End bar comparison (clear of top-left level badge)."""
    x_axis_l = -3.15
    x_axis_r = 5.15
    x_ctrl = -1.05
    x_gene = 3.05
    base_line = Line([x_axis_l, baseline_y, 0], [x_axis_r, baseline_y, 0], color=TEXT, stroke_width=3.2)
    y_axis = Line([x_axis_l, baseline_y, 0], [x_axis_l, baseline_y + 3.85, 0], color=TEXT, stroke_width=3.2)
    y_label = T("Cell count", size=28, color=TEXT).next_to([x_axis_l, baseline_y + 3.85, 0], UP, buff=0.14)
    y_label.align_to([x_axis_l, 0, 0], LEFT)

    def bar(cx, h):
        r = Rectangle(width=bar_w, height=h, fill_color=WHITE, fill_opacity=0.92,
                      stroke_color=TEXT, stroke_width=1.6)
        r.move_to([cx, baseline_y + h / 2.0, 0.0])
        return r

    c_start_x = x_ctrl - (bar_w + gap) / 2.0
    c_end_x = x_ctrl + (bar_w + gap) / 2.0
    g_start_x = x_gene - (bar_w + gap) / 2.0
    g_end_x = x_gene + (bar_w + gap) / 2.0

    b_c_s = bar(c_start_x, start_h)
    b_c_e = bar(c_end_x, ctrl_end)
    b_g_s = bar(g_start_x, start_h)
    b_g_e = bar(g_end_x, gene_end)

    t_c_s = T("Start", size=24, color=TEXT).next_to(b_c_s, DOWN, buff=0.14)
    t_c_e = T("End", size=24, color=TEXT).next_to(b_c_e, DOWN, buff=0.14)
    t_g_s = T("Start", size=24, color=TEXT).next_to(b_g_s, DOWN, buff=0.14)
    t_g_e = T("End", size=24, color=TEXT).next_to(b_g_e, DOWN, buff=0.14)

    lbl_ctrl = T("Control", size=30, color=TEXT, weight=BOLD).move_to([x_ctrl, baseline_y - 0.80, 0.0])
    lbl_gene = T("Gene added", size=30, color=TEXT, weight=BOLD).move_to([x_gene, baseline_y - 0.80, 0.0])

    g = VGroup(
        base_line, y_axis, y_label,
        b_c_s, b_c_e, b_g_s, b_g_e,
        t_c_s, t_c_e, t_g_s, t_g_e,
        lbl_ctrl, lbl_gene,
    )
    g.base_line = base_line
    g.y_axis = y_axis
    g.y_label = y_label
    g.ctrl_start = b_c_s
    g.ctrl_end = b_c_e
    g.gene_start = b_g_s
    g.gene_end = b_g_e
    g.lbl_ctrl = lbl_ctrl
    g.lbl_gene = lbl_gene
    g.t_c_s = t_c_s
    g.t_c_e = t_c_e
    g.t_g_s = t_g_s
    g.t_g_e = t_g_e
    g.x_ctrl = x_ctrl
    g.x_gene = x_gene
    g.baseline_y = baseline_y
    return g


# ================================================================== SCENES
class S00Hook(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(7)
        cell_center = np.array([0.0, -0.05, 0.0])
        cell_r = 2.85

        dish = make_dish(cell_center, radius=3.35, stroke_width=3.0)
        cell = make_host_cell(cell_center, radius=cell_r, with_nucleus=True, nucleus_r_frac=0.34,
                              nucleus_shift=(-0.30, -0.18))
        tag = scope_tag("schematic")

        # 18 pale gray native proteins inside the cell (avoiding center of nucleus)
        natives = VGroup()
        base_pts = []
        vel_pts = []
        for i in range(18):
            for _ in range(30):
                ang = float(rng.uniform(0, TAU))
                rad = float(rng.uniform(0.32, 0.84)) * cell_r
                p = cell_center + np.array([rad * np.cos(ang), rad * np.sin(ang), 0.0])
                if np.linalg.norm(p - cell.nuc.get_center()) > cell.nuc.radius + 0.25:
                    break
            b = make_blob(radius=float(rng.uniform(0.14, 0.20)), color=NATIVE, seed=100 + i).move_to(p)
            natives.add(b)
            base_pts.append(p)
            vel_pts.append((float(rng.uniform(0.9, 1.8)), float(rng.uniform(0, TAU)), float(rng.uniform(0.12, 0.22))))

        # Place one gray neighbor close to the TEAL protein target spot so interaction is clear
        teal_base = cell_center + TARGET_REL * cell_r
        neighbor_base = teal_base + np.array([-0.55, -0.25, 0.0])
        natives[0].move_to(neighbor_base)
        base_pts[0] = neighbor_base

        teal = make_blob(radius=0.22, color=TEAL, seed=999).move_to(teal_base)
        teal_ring = Circle(radius=0.38, stroke_color=TEAL, stroke_width=4.0, fill_opacity=0).move_to(teal_base)

        # Deterministic motion updater for proteins doing their jobs
        t_box = {"t": 0.0}

        def move_proteins(mob, dt):
            t_box["t"] += dt
            t = t_box["t"]
            for i, b in enumerate(mob):
                if i == 0:
                    # neighbor subtly approaches and separates
                    dx = 0.08 * np.sin(1.4 * t)
                    dy = 0.04 * np.cos(1.4 * t)
                    b.move_to(base_pts[0] + np.array([dx, dy, 0.0]))
                else:
                    spd, ph, amp = vel_pts[i]
                    b.move_to(base_pts[i] + np.array([amp * np.cos(spd * t + ph), amp * 0.8 * np.sin(spd * 0.9 * t + ph), 0.0]))

        # Start zoomed out slightly as a culture dish, then zoom into the cell filling the frame
        world = VGroup(dish, cell, natives, teal)
        world.scale(0.55).move_to(ORIGIN)
        self.add(world, tag)
        self.play(world.animate.scale(1.0 / 0.55).move_to(ORIGIN), FadeOut(dish), run_time=1.2, rate_func=smooth)
        # Recompute base_pts after scaling transform
        for i, b in enumerate(natives):
            base_pts[i] = b.get_center().copy()
        teal_base = teal.get_center().copy()
        teal_ring.move_to(teal_base)
        natives.add_updater(move_proteins)

        # Wait until "just one of them"
        self.at("how can scientists")
        q_mark = T("?", size=72, color=GOLD, weight=BOLD).move_to(cell_center + np.array([3.48, 0.82, 0.0]))
        self.play(
            natives[1:].animate.set_opacity(0.45),
            Create(teal_ring),
            run_time=0.55,
        )

        self.at("just one")
        self.play(
            teal.animate.shift(LEFT * 0.14 + DOWN * 0.06),
            teal_ring.animate.shift(LEFT * 0.14 + DOWN * 0.06),
            FadeIn(q_mark, scale=1.25),
            run_time=0.55,
        )
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Heterologous Expression"


class S02G7Recipe(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")

        # Brief receding original cell outline
        receding_cell = make_host_cell([-2.4, -0.35, 0], radius=1.9, with_nucleus=True)
        self.add(badge, tag, receding_cell)
        self.play(receding_cell.animate.scale(0.42).move_to([-4.7, -1.9, 0]).set_opacity(0.35), run_time=0.75)
        self.play(FadeOut(receding_cell), run_time=0.35)

        # GOLD recipe card with abstract mark lines
        card_bg = RoundedRectangle(corner_radius=0.16, width=1.9, height=1.32,
                                   fill_color=GOLD, fill_opacity=0.22, stroke_color=GOLD, stroke_width=3.5)
        marks = VGroup(
            Line([-0.62, 0.32, 0], [0.58, 0.32, 0], color=GOLD, stroke_width=4.0),
            Line([-0.62, 0.04, 0], [0.42, 0.04, 0], color=GOLD, stroke_width=3.0),
            Line([-0.62, -0.22, 0], [0.62, -0.22, 0], color=GOLD, stroke_width=3.0),
            Line([-0.62, -0.44, 0], [0.20, -0.44, 0], color=GOLD, stroke_width=3.0),
        )
        card = VGroup(card_bg, marks).move_to([-4.4, -0.55, 0])
        card_lbl = T("recipe", size=28, color=GOLD, weight=BOLD).next_to(card, DOWN, buff=0.18)

        # Simple schematic oven
        oven_box = RoundedRectangle(corner_radius=0.16, width=2.8, height=2.3,
                                    fill_color=OVEN_BODY, fill_opacity=1.0, stroke_color=TEXT, stroke_width=3.0)
        oven_win = RoundedRectangle(corner_radius=0.10, width=2.0, height=1.18,
                                    fill_color=OVEN_GLASS, fill_opacity=1.0, stroke_color=NATIVE, stroke_width=2.0)
        oven_win.move_to(oven_box.get_center() + DOWN * 0.22)
        handle = Line([-0.75, 0.56, 0], [0.75, 0.56, 0], color=NATIVE, stroke_width=5.5)
        knobs = VGroup(*[Circle(radius=0.10, fill_color=NATIVE, fill_opacity=0.9, stroke_width=0).move_to([x, 0.88, 0])
                         for x in (-0.85, -0.45, 0.45, 0.85)])
        oven = VGroup(oven_box, oven_win, handle, knobs).move_to([-0.25, -0.75, 0])
        oven_lbl = T("oven", size=28, color=TEXT).next_to(oven, DOWN, buff=0.18)

        # Tray of ordinary gray dishes
        tray = RoundedRectangle(corner_radius=0.06, width=3.3, height=0.18,
                                fill_color=NATIVE, fill_opacity=0.85, stroke_color=TEXT, stroke_width=1.8).move_to([3.75, -1.65, 0])
        gray_dishes = VGroup(*[
            RoundedRectangle(corner_radius=0.22, width=0.88, height=0.46,
                             fill_color=NATIVE, fill_opacity=0.9, stroke_color=TEXT, stroke_width=1.6)
            .move_to([2.65 + i * 0.72, -1.32, 0])
            for i in range(3)
        ])
        dishes_lbl = T("dishes", size=28, color=TEXT).next_to(tray, DOWN, buff=0.18)

        self.play(
            FadeIn(card, shift=RIGHT * 0.4), FadeIn(card_lbl),
            FadeIn(oven, shift=UP * 0.2), FadeIn(oven_lbl),
            FadeIn(tray), FadeIn(gray_dishes), FadeIn(dishes_lbl),
            run_time=0.85,
        )

        # On "new recipe", move card above oven
        self.at("a new recipe", nth=0)
        self.play(FadeOut(card_lbl, run_time=0.25))
        card_top_pos = np.array([-0.25, 1.48, 0.0])
        self.play(card.animate.move_to(card_top_pos), run_time=0.9, rate_func=smooth)
        down_arr = Arrow(card.get_bottom() + DOWN * 0.05, oven.get_top() + UP * 0.05,
                         buff=0.06, color=GOLD, stroke_width=4.0, max_tip_length_to_length_ratio=0.35)
        self.play(GrowArrow(down_arr), run_time=0.4)

        # On second "new recipe" / "make a dish", oven warms and new TEAL dish appears on tray
        self.at("make a dish")
        new_dish = RoundedRectangle(corner_radius=0.24, width=0.96, height=0.58,
                                    fill_color=TEAL, fill_opacity=0.98, stroke_color=TEXT, stroke_width=2.2)
        new_dish.move_to([-0.25, -0.98, 0.0])
        new_dish_target = np.array([4.82, -1.26, 0.0])
        new_dish_lbl = T("new dish", size=28, color=TEAL, weight=BOLD).move_to([4.82, -0.58, 0.0])
        self.play(oven_win.animate.set_fill(GOLD, opacity=0.42), run_time=0.5)
        self.play(FadeIn(new_dish, scale=0.6), run_time=0.4)
        self.play(new_dish.animate.move_to(new_dish_target), FadeIn(new_dish_lbl), run_time=0.9, rate_func=smooth)
        self.finish()


class S03G7Gene(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Original cell starts centered with recipe card morphing into DNA strip
        cell_l_center = np.array([0.0, -0.35, 0.0])
        cell_l = make_host_cell(cell_l_center, radius=1.85, with_nucleus=True, nucleus_r_frac=0.56,
                                nucleus_shift=(0.0, 0.0))
        natives_l = VGroup(
            make_blob(0.14, NATIVE, 21).move_to(cell_l_center + np.array([-1.25, 0.65, 0])),
            make_blob(0.13, NATIVE, 22).move_to(cell_l_center + np.array([1.22, -0.72, 0])),
            make_blob(0.14, NATIVE, 23).move_to(cell_l_center + np.array([0.85, 1.12, 0])),
        )
        recipe_card = RoundedRectangle(corner_radius=0.14, width=1.6, height=1.0,
                                       fill_color=GOLD, fill_opacity=0.25, stroke_color=GOLD, stroke_width=3.2).move_to(cell_l_center)
        dna_l = make_dna_strip(width=1.82, height=0.22, has_gene=True, gene_frac=0.38).move_to(cell_l_center)
        orig_lbl = T("original cell", size=26, color=TEXT).next_to(cell_l, DOWN, buff=0.18)

        self.add(cell_l, natives_l, recipe_card, orig_lbl)
        self.play(ReplacementTransform(recipe_card, dna_l), run_time=0.9, rate_func=smooth)

        # On "piece of DNA", highlight gene and label it
        self.at("piece of dna")
        gene_hl = SurroundingRectangle(dna_l.gene, color=GOLD, stroke_width=3.5, buff=0.07, corner_radius=0.06)
        gene_lbl = T("gene", size=28, color=GOLD, weight=BOLD).next_to(gene_hl, UP, buff=0.18)
        self.play(Create(gene_hl), FadeIn(gene_lbl), run_time=0.5)

        # On "instructions for making a protein", show the gene directing a protein in the original cell
        self.at("instructions for making")
        orig_teal = make_blob(0.16, TEAL, 24).move_to(cell_l_center + np.array([1.24, 0.42, 0.0]))
        inst_arr = Arrow(gene_hl.get_right() + RIGHT * 0.04, orig_teal.get_left() + LEFT * 0.08,
                         buff=0.04, color=GOLD, stroke_width=3.4, max_tip_length_to_length_ratio=0.32)
        self.play(GrowArrow(inst_arr), run_time=0.65)

        self.at("making a protein")
        self.play(FadeIn(orig_teal, scale=0.5), run_time=0.65)

        # On "heterologous", slide original cell left to make room for the second cell
        self.at("heterologous")
        orig_group = VGroup(cell_l, natives_l, dna_l, orig_lbl, gene_hl, gene_lbl, orig_teal)
        self.play(FadeOut(inst_arr, run_time=0.3), orig_group.animate.shift(LEFT * 3.0), run_time=0.85, rate_func=smooth)

        # On "different source", bring in second cell inside culture dish on right
        self.at("different source")
        dish_r_center = np.array([3.0, -0.35, 0.0])
        dish_r = make_dish(dish_r_center, radius=2.15, stroke_width=3.0)
        cell_r = make_host_cell(dish_r_center, radius=1.72, with_nucleus=True, nucleus_r_frac=0.54,
                                nucleus_shift=(0.0, 0.0))
        dna_r = make_dna_strip(width=1.55, height=0.20, has_gene=False).move_to(dish_r_center)
        natives_r = VGroup(
            make_blob(0.14, NATIVE, 31).move_to(dish_r_center + np.array([-1.12, 0.58, 0])),
            make_blob(0.13, NATIVE, 32).move_to(dish_r_center + np.array([1.08, -0.64, 0])),
            make_blob(0.14, NATIVE, 33).move_to(dish_r_center + np.array([0.82, 0.96, 0])),
        )
        new_lbl = T("different cell", size=26, color=TEXT).next_to(dish_r, DOWN, buff=0.16)
        self.play(
            FadeIn(dish_r, shift=LEFT * 0.35), FadeIn(cell_r, shift=LEFT * 0.35),
            FadeIn(dna_r, shift=LEFT * 0.35), FadeIn(natives_r, shift=LEFT * 0.35),
            FadeIn(new_lbl),
            run_time=0.85,
        )

        # On "give a cell", separate prepared copy of GOLD gene in clear droplet travels along arrow
        self.at("give a cell")
        copy_gene = RoundedRectangle(corner_radius=0.07, width=0.68, height=0.22,
                                     fill_color=GOLD, fill_opacity=1.0, stroke_color=TEXT, stroke_width=1.2)
        droplet = make_droplet(copy_gene, pad=0.16).move_to([-0.15, 1.38, 0.0])
        deliv_arr = Arrow([-0.15, 0.90, 0.0], [1.65, 0.10, 0.0],
                          buff=0.06, color=GOLD, stroke_width=3.6, max_tip_length_to_length_ratio=0.25)
        deliv_lbl = T("lab delivery", size=26, color=GOLD, weight=BOLD).move_to([0.55, 2.38, 0.0])
        self.play(FadeIn(droplet, scale=0.8), GrowArrow(deliv_arr), FadeIn(deliv_lbl), run_time=0.65)
        self.play(droplet.animate.move_to(dish_r_center + np.array([-0.25, 0.32, 0.0])), run_time=1.05, rate_func=smooth)
        self.play(FadeOut(droplet[0]), FadeOut(deliv_arr), FadeOut(deliv_lbl), run_time=0.35)
        self.play(droplet[1].animate.move_to(dish_r_center + UP * 0.28), run_time=0.35)

        # On "make the protein", TEAL proteins emerge inside the right cell
        self.at("make the protein")
        teals = VGroup(
            make_blob(0.16, TEAL, 41).move_to(dish_r_center + np.array([-0.85, -0.82, 0.0])),
            make_blob(0.15, TEAL, 42).move_to(dish_r_center + np.array([0.85, 0.32, 0.0])),
            make_blob(0.16, TEAL, 43).move_to(dish_r_center + np.array([0.28, -1.12, 0.0])),
        )
        p_lbl = T("protein", size=26, color=TEAL, weight=BOLD).move_to(dish_r_center + np.array([0.0, 2.52, 0.0]))
        self.play(LaggedStart(*[FadeIn(t, scale=0.5) for t in teals], lag_ratio=0.18), FadeIn(p_lbl), run_time=0.95)

        # On "test what changes", expand the right dish to fill more of the frame with gently moving cells
        self.at("test what changes")
        fade_left = VGroup(orig_group, new_lbl, p_lbl, cell_r, dna_r, natives_r, droplet[1], teals)
        big_dish = make_dish([0.2, -0.25, 0.0], radius=2.55, stroke_width=3.2)
        big_cells = make_mini_cells([0.2, -0.25, 0.0], dish_r=2.55, count=6, seed=11, has_teal=False, has_gold=False)
        self.play(FadeOut(fade_left, run_time=0.45), ReplacementTransform(dish_r, big_dish, run_time=0.75))
        self.play(FadeIn(big_cells), run_time=0.35)
        attach_dish_drift(big_cells, amp=0.05, speed=1.4)
        self.finish()


class S04HsHost(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        dish = make_dish([0.2, -0.25, 0.0], radius=2.55, stroke_width=3.2)
        cells = make_mini_cells([0.2, -0.25, 0.0], dish_r=2.55, count=6, seed=11, has_teal=False, has_gold=False)
        attach_dish_drift(cells, amp=0.05, speed=1.4)
        self.add(badge, tag, dish, cells)

        # Cue from TASK.md: hop Grade 7 -> High school on "we choose cells"
        self.at("we choose cells")
        hop_badge(self, badge, 1, run_time=0.6)

        # Zoom into one large host cell with nucleus and moving pale gray native proteins
        cell_center = np.array([-0.15, -0.25, 0.0])
        cell_r = 2.45
        host_cell = make_host_cell(cell_center, radius=cell_r, with_nucleus=True, nucleus_r_frac=0.42,
                                   nucleus_shift=(-0.18, -0.04))
        rng = np.random.default_rng(19)
        natives = VGroup()
        base_pts = []
        for i in range(9):
            ang = i * (TAU / 9) + 0.3
            rad = float(rng.uniform(0.56, 0.82)) * cell_r
            p = cell_center + np.array([rad * np.cos(ang), rad * np.sin(ang), 0.0])
            b = make_blob(0.16, NATIVE, 200 + i).move_to(p)
            natives.add(b)
            base_pts.append(p)

        t_box = {"t": 0.0}

        def drift_nat(mob, dt):
            t_box["t"] += dt
            for k, b in enumerate(mob):
                b.move_to(base_pts[k] + np.array([0.07 * np.cos(1.2 * t_box["t"] + k),
                                                  0.07 * np.sin(1.0 * t_box["t"] + k * 1.3), 0.0]))

        self.play(FadeOut(dish), FadeOut(cells), FadeIn(host_cell, scale=0.65), FadeIn(natives), run_time=0.95)
        natives.add_updater(drift_nat)

        # On "host cells", label it
        self.at("host cells")
        host_lbl = T("host cell", size=28, color=TEXT, weight=BOLD).next_to(host_cell, DOWN, buff=0.18)
        self.play(FadeIn(host_lbl), run_time=0.4)

        # On "cultured human cells" / "frog eggs", pop in two small labeled host icons beside it
        self.at("cultured human cells")
        human_icon = Circle(radius=0.34, fill_color="#1D2B3A", fill_opacity=0.95, stroke_color=TEXT, stroke_width=2.5).move_to([4.25, 0.85, 0.0])
        human_lbl = T("human cells", size=26, color=TEXT).next_to(human_icon, DOWN, buff=0.16)
        self.play(FadeIn(human_icon, scale=0.7), FadeIn(human_lbl), run_time=0.45)

        self.at("frog eggs")
        frog_icon = Circle(radius=0.88, fill_color="#1D2B3A", fill_opacity=0.95, stroke_color=TEXT, stroke_width=2.8).move_to([4.25, -1.25, 0.0])
        frog_lbl = T("frog egg cell", size=26, color=TEXT).next_to(frog_icon, DOWN, buff=0.16)
        self.play(FadeIn(frog_icon, scale=0.7), FadeIn(frog_lbl), run_time=0.45)

        # On "scientists deliver dna", clear the two icons and bring in several GOLD DNA droplets
        self.at("scientists deliver dna")
        self.play(FadeOut(human_icon), FadeOut(human_lbl), FadeOut(frog_icon), FadeOut(frog_lbl), run_time=0.4)

        drops = VGroup(*[
            make_droplet(make_dna_strip(width=0.82, height=0.12, has_gene=True, gene_frac=0.40), pad=0.06)
            .move_to([-4.65, -0.55 + (i - 1) * 0.98, 0.0])
            for i in range(3)
        ])
        deliv_lbl = T("DNA with gene", size=26, color=GOLD, weight=BOLD).move_to([-4.60, 1.38, 0.0])
        self.play(FadeIn(drops, shift=RIGHT * 0.25), FadeIn(deliv_lbl), run_time=0.55)
        targets = [
            host_cell.nuc.get_center() + np.array([0.0, 0.0, 0.0]),
            cell_center + np.array([-1.35, 0.95, 0.0]),
            cell_center + np.array([-1.15, -1.10, 0.0]),
        ]
        self.play(*[drops[i].animate.move_to(targets[i]) for i in range(3)], FadeOut(deliv_lbl), run_time=1.35, rate_func=smooth)

        # On "giving the cells", one DNA copy settles cleanly inside the nucleus
        self.at("giving the cells")
        nuc_dna = make_dna_strip(width=1.45, height=0.18, has_gene=True, gene_frac=0.38).move_to(host_cell.nuc.get_center())
        self.play(
            FadeOut(drops[1]), FadeOut(drops[2]), FadeOut(drops[0][0]),
            ReplacementTransform(drops[0][1], nuc_dna),
            run_time=0.85,
        )
        self.finish()


class S05HsExpression(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Carry the exact same host cell from s04
        cell_center = np.array([-0.15, -0.25, 0.0])
        cell_r = 2.45
        host_cell = make_host_cell(cell_center, radius=cell_r, with_nucleus=True, nucleus_r_frac=0.42,
                                   nucleus_shift=(-0.18, -0.04))
        nuc_dna = make_dna_strip(width=1.45, height=0.18, has_gene=True, gene_frac=0.38).move_to(host_cell.nuc.get_center())
        host_lbl = T("host cell", size=26, color=TEXT).next_to(host_cell, DOWN, buff=0.18)
        dna_lbl = T("DNA", size=24, color=GOLD, weight=BOLD).next_to(nuc_dna, UP, buff=0.14)

        self.add(badge, tag, host_cell, nuc_dna, host_lbl, dna_lbl)

        # On "copied into", BLUE RNA strip forms alongside GOLD DNA in nucleus
        self.at("copied into")
        rna1 = make_rna_strip(width=1.05, height=0.13).move_to(host_cell.nuc.get_center() + DOWN * 0.28)
        rna_lbl = T("RNA", size=26, color=BLUE, weight=BOLD).next_to(rna1, DOWN, buff=0.12)
        self.play(FadeIn(rna1, shift=DOWN * 0.12), FadeIn(rna_lbl), run_time=0.75)

        # Move RNA out into cytoplasm toward the pale gray protein-making machine
        ribo_pos = cell_center + np.array([1.22, 0.35, 0.0])
        ribo = make_ribosome(scale=0.88).move_to(ribo_pos)
        self.play(FadeIn(ribo), run_time=0.45)

        # On "reads rna", move RNA1 to the machine and sweep it across
        self.at("reads rna")
        self.play(FadeOut(rna_lbl, run_time=0.2))
        self.play(rna1.animate.move_to(ribo_pos + DOWN * 0.04), run_time=0.85, rate_func=smooth)
        rna_lbl2 = T("RNA", size=26, color=BLUE, weight=BOLD).next_to(ribo, UP, buff=0.16)
        self.play(FadeIn(rna_lbl2), rna1.animate.shift(RIGHT * 0.28), run_time=0.55)

        # On "build the protein", TEAL protein emerges and separates from machine
        self.at("build the protein")
        prot1 = make_blob(0.20, TEAL, 501).move_to(ribo_pos + RIGHT * 0.15)
        prot1_dest = cell_center + np.array([1.12, -0.68, 0.0])
        prot_lbl = T("protein", size=26, color=TEAL, weight=BOLD).move_to(prot1_dest + DOWN * 0.42)
        self.play(FadeIn(prot1, scale=0.4), run_time=0.4)
        self.play(prot1.animate.move_to(prot1_dest), FadeIn(prot_lbl), run_time=0.85, rate_func=smooth)

        # On "deliver rna directly", second BLUE RNA enters cell interior bypassing nucleus
        self.at("deliver rna directly")
        rna2 = make_rna_strip(width=1.05, height=0.13).move_to([-4.6, -2.0, 0.0])
        direct_lbl = T("RNA delivered", size=26, color=BLUE, weight=BOLD).move_to([-4.25, -1.48, 0.0])
        self.play(FadeIn(rna2, shift=RIGHT * 0.2), FadeIn(direct_lbl), FadeOut(rna_lbl2), run_time=0.5)

        # Path clearly goes underneath the nucleus straight to the machine
        bypass_path = VMobject().set_points_smoothly([
            [-4.6, -2.0, 0.0],
            [-1.3, -2.25, 0.0],
            [0.45, -1.55, 0.0],
            [ribo_pos[0], ribo_pos[1] - 0.10, 0.0],
        ])
        self.play(
            MoveAlongPath(rna2, bypass_path),
            FadeOut(direct_lbl, run_time=0.6),
            FadeOut(rna1, run_time=0.5),
            run_time=1.35,
            rate_func=smooth,
        )
        # Second TEAL protein emerges from machine
        prot2 = make_blob(0.20, TEAL, 502).move_to(ribo_pos + RIGHT * 0.12)
        prot2_dest = cell_center + np.array([0.85, 1.42, 0.0])
        self.play(FadeIn(prot2, scale=0.4), run_time=0.35)
        self.play(prot2.animate.move_to(prot2_dest), run_time=0.75, rate_func=smooth)
        self.finish()


class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Host dish stays visible and shrinks left to make room for 3 quick labeled objects
        dish_full = make_dish([0.0, -0.25, 0.0], radius=2.3, stroke_width=3.2)
        cells_full = make_mini_cells([0.0, -0.25, 0.0], dish_r=2.3, count=6, seed=11, has_teal=True, has_gold=True)
        dish_g = VGroup(dish_full, cells_full)
        self.add(badge, tag, dish_g)
        self.play(dish_g.animate.scale(0.58).move_to([-4.25, -0.95, 0.0]), run_time=0.65, rate_func=smooth)
        attach_dish_drift(cells_full, amp=0.03, speed=1.3)

        # 1. Drug researcher: medicine vial beside cells
        self.at("drug researchers")
        vial_body = RoundedRectangle(corner_radius=0.12, width=0.72, height=1.1,
                                     fill_color="#1D2A38", fill_opacity=0.95, stroke_color=TEXT, stroke_width=2.6)
        vial_liq = RoundedRectangle(corner_radius=0.08, width=0.60, height=0.58,
                                    fill_color=TEAL, fill_opacity=0.75, stroke_width=0).move_to(vial_body.get_bottom() + UP * 0.35)
        vial_cap = RoundedRectangle(corner_radius=0.06, width=0.48, height=0.22,
                                    fill_color=NATIVE, fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.8).next_to(vial_body, UP, buff=0.0)
        tiny_cells = VGroup(
            Circle(radius=0.17, fill_color="#1A2634", fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.8).move_to([0.75, -0.25, 0]),
            Circle(radius=0.17, fill_color="#1A2634", fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.8).move_to([0.75, 0.25, 0]),
        )
        drug_icon = VGroup(vial_body, vial_liq, vial_cap, tiny_cells).move_to([-1.25, 0.05, 0.0])
        drug_lbl = T("drug researcher", size=24, color=TEXT, weight=BOLD).next_to(drug_icon, DOWN, buff=0.28)
        self.play(FadeIn(drug_icon, scale=0.8), FadeIn(drug_lbl), run_time=0.45)

        # 2. Geneticist: two gold DNA strips with different marks
        self.at("geneticists")
        d1 = make_dna_strip(width=1.65, height=0.20, has_gene=True, gene_frac=0.65)
        d2 = make_dna_strip(width=1.65, height=0.20, has_gene=True, gene_frac=0.65)
        m1 = Dot(d1.gene.get_center() + LEFT * 0.22, radius=0.08, color=TEXT)
        m2 = Dot(d2.gene.get_center() + RIGHT * 0.26, radius=0.08, color=RED)
        gen_icon = VGroup(VGroup(d1, m1), VGroup(d2, m2)).arrange(DOWN, buff=0.38).move_to([1.75, 0.05, 0.0])
        gen_lbl = T("geneticist", size=24, color=TEXT, weight=BOLD).next_to(gen_icon, DOWN, buff=0.42)
        self.play(FadeIn(gen_icon, scale=0.8), FadeIn(gen_lbl), run_time=0.45)

        # 3. Biochemists: teal transport protein in membrane with passing particle
        self.at("biochemists")
        mem_l = Rectangle(width=0.58, height=0.26, fill_color=NATIVE, fill_opacity=0.85, stroke_color=TEXT, stroke_width=1.5)
        mem_r = mem_l.copy()
        ch_l = RoundedRectangle(corner_radius=0.08, width=0.28, height=0.86, fill_color=TEAL, fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.5)
        ch_r = ch_l.copy()
        mem_l.move_to([-0.62, 0, 0])
        ch_l.move_to([-0.22, 0, 0])
        ch_r.move_to([0.22, 0, 0])
        mem_r.move_to([0.62, 0, 0])
        particle = Dot([0.0, 0.62, 0.0], radius=0.10, color=WHITE)
        bio_icon = VGroup(mem_l, mem_r, ch_l, ch_r, particle).move_to([4.65, 0.05, 0.0])
        bio_lbl = T("biochemist", size=24, color=TEXT, weight=BOLD).next_to(bio_icon, DOWN, buff=0.30)
        self.play(FadeIn(bio_icon, scale=0.8), FadeIn(bio_lbl), run_time=0.45)
        self.play(particle.animate.shift(DOWN * 1.15), run_time=0.95, rate_func=smooth)

        # Clear all three at sentence end as the dish expands back
        self.at("membranes")
        self.play(
            FadeOut(drug_icon), FadeOut(drug_lbl),
            FadeOut(gen_icon), FadeOut(gen_lbl),
            FadeOut(bio_icon), FadeOut(bio_lbl),
            run_time=0.45,
        )
        cells_full.clear_updaters()
        self.play(dish_g.animate.scale(1.0 / 0.58).move_to([0.0, -0.25, 0.0]), run_time=0.55)
        self.finish()


class S07ColControl(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Pull back into matching left and right dishes
        c_left = np.array([-2.95, 0.25, 0.0])
        c_right = np.array([2.95, 0.25, 0.0])
        dish_r = 1.50

        d_left = make_dish(c_left, radius=dish_r, stroke_width=3.0)
        cells_l = make_mini_cells(c_left, dish_r=dish_r, count=6, seed=11, has_teal=False, has_gold=False)
        d_right = make_dish(c_right, radius=dish_r, stroke_width=3.0)
        cells_r = make_mini_cells(c_right, dish_r=dish_r, count=6, seed=11, has_teal=False, has_gold=False)

        self.add(badge, tag, d_left, cells_l)

        # Cue from TASK.md: hop High school -> College on "to test whether"
        self.at("to test whether")
        hop_badge(self, badge, 2, run_time=0.6)

        self.play(FadeIn(d_right, shift=LEFT * 0.35), FadeIn(cells_r, shift=LEFT * 0.35), run_time=0.75)
        attach_dish_drift(cells_l, amp=0.055, speed=1.35)
        attach_dish_drift(cells_r, amp=0.055, speed=1.35)

        # On "count living host cells", display two equal WHITE Start bars (no numbers/units)
        self.at("count living host cells")
        base_y = -2.65
        base_l = Line([-4.1, base_y, 0], [-1.8, base_y, 0], color=TEXT, stroke_width=2.8)
        base_r = Line([1.8, base_y, 0], [4.1, base_y, 0], color=TEXT, stroke_width=2.8)
        bar_l = Rectangle(width=0.9, height=0.88, fill_color=WHITE, fill_opacity=0.92, stroke_color=TEXT, stroke_width=1.4).move_to([-2.95, base_y + 0.44, 0])
        bar_r = Rectangle(width=0.9, height=0.88, fill_color=WHITE, fill_opacity=0.92, stroke_color=TEXT, stroke_width=1.4).move_to([2.95, base_y + 0.44, 0])
        s_lbl_l = T("Start", size=24, color=TEXT).next_to(bar_l, DOWN, buff=0.12)
        s_lbl_r = T("Start", size=24, color=TEXT).next_to(bar_r, DOWN, buff=0.12)
        cc_lbl = T("Cell count", size=26, color=TEXT, weight=BOLD).move_to([0.0, base_y + 0.50, 0])
        self.play(
            Create(base_l), Create(base_r),
            GrowFromEdge(bar_l, DOWN), GrowFromEdge(bar_r, DOWN),
            FadeIn(s_lbl_l), FadeIn(s_lbl_r), FadeIn(cc_lbl),
            run_time=0.8,
        )

        # On "equal counts", briefly connect the equal Start bar tops with a horizontal white line
        self.at("equal counts")
        eq_line = DashedLine(bar_l.get_top() + LEFT * 0.25, bar_r.get_top() + RIGHT * 0.25,
                             color=WHITE, stroke_width=2.8, dash_length=0.12)
        self.play(Create(eq_line), run_time=0.85)
        self.play(FadeOut(eq_line), run_time=0.55)

        # Labels for both dishes
        lbl_l = T("Without gene", size=28, color=TEXT, weight=BOLD).next_to(d_left, UP, buff=0.18)
        lbl_r = T("Gene added", size=28, color=TEXT, weight=BOLD).next_to(d_right, UP, buff=0.18)

        # On "give one dish", show 'Gene added' label and prepare the droplet
        drop_r = make_droplet(make_dna_strip(width=0.76, height=0.11, has_gene=True, gene_frac=0.40), pad=0.07).move_to([0.65, 2.35, 0.0])
        drop_l = make_droplet(make_dna_strip(width=0.76, height=0.11, has_gene=False), pad=0.07).move_to([-0.65, 2.35, 0.0])
        self.at("give one dish")
        self.play(FadeIn(lbl_r), FadeIn(drop_r, scale=0.8), run_time=0.5)

        # On "dna carrying the gene", deliver matching droplet with GOLD gene to right dish
        self.at("dna carrying the gene")
        self.play(drop_r.animate.move_to(c_right), run_time=0.95, rate_func=smooth)
        self.play(FadeOut(drop_r), run_time=0.25)

        self.at("matching dna")
        self.play(FadeIn(lbl_l), FadeIn(drop_l, scale=0.8), run_time=0.45)
        self.play(drop_l.animate.move_to(c_left), run_time=0.85, rate_func=smooth)
        self.play(FadeOut(drop_l), run_time=0.25)

        # Cells in right dish now show TEAL protein dots
        cells_r.clear_updaters()
        cells_r_teal = make_mini_cells(c_right, dish_r=dish_r, count=6, seed=11, has_teal=True, has_gold=True)
        self.play(ReplacementTransform(cells_r, cells_r_teal), run_time=0.45)
        attach_dish_drift(cells_r_teal, amp=0.055, speed=1.35)
        self.finish()


class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        # Local helper for larger end populations inside dishes (matches BAR_CTRL_END / BAR_GENE_END ratio)
        def make_end_cells(center, dish_r, count, has_teal=False, has_gold=False):
            c = np.array(center, dtype=float)
            cells = VGroup()
            if count == 9:
                cr = dish_r * 0.175
                pts = [(0.0, 0.0)] + [
                    (0.57 * np.cos(a), 0.57 * np.sin(a))
                    for a in np.linspace(0, TAU, 8, endpoint=False)
                ]
            else:
                cr = dish_r * 0.15
                pts = [(0.0, 0.0)]
                pts += [(0.36 * np.cos(a), 0.36 * np.sin(a)) for a in np.linspace(0.2, TAU + 0.2, 5, endpoint=False)]
                pts += [(0.68 * np.cos(a), 0.68 * np.sin(a)) for a in np.linspace(0.0, TAU, 8, endpoint=False)]
            for ox, oy in pts[:count]:
                pos = c + np.array([ox * dish_r, oy * dish_r, 0.0])
                body = Circle(radius=cr, fill_color="#1A2634", fill_opacity=0.96,
                              stroke_color=TEXT, stroke_width=1.8).move_to(pos)
                cell = VGroup(body)
                cell.add(Dot(pos + np.array([-cr * 0.36, cr * 0.22, 0.0]), radius=cr * 0.14, color=NATIVE))
                cell.add(Dot(pos + np.array([cr * 0.32, -cr * 0.28, 0.0]), radius=cr * 0.14, color=NATIVE))
                if has_gold:
                    gdot = RoundedRectangle(corner_radius=0.02, width=cr * 0.55, height=cr * 0.16,
                                            fill_color=GOLD, fill_opacity=1.0, stroke_width=0).move_to(pos + np.array([0.0, -cr * 0.05, 0.0]))
                    cell.add(gdot)
                if has_teal:
                    tdot = Dot(pos + np.array([cr * 0.26, cr * 0.30, 0.0]), radius=cr * 0.17, color=TEAL)
                    cell.add(tdot)
                cells.add(cell)
            return cells

        # Carry dishes from s07
        c_left = np.array([-2.95, 0.25, 0.0])
        c_right = np.array([2.95, 0.25, 0.0])
        dish_r = 1.50

        d_left = make_dish(c_left, radius=dish_r, stroke_width=3.0)
        cells_l = make_mini_cells(c_left, dish_r=dish_r, count=6, seed=11, has_teal=False, has_gold=False)
        d_right = make_dish(c_right, radius=dish_r, stroke_width=3.0)
        cells_r = make_mini_cells(c_right, dish_r=dish_r, count=6, seed=11, has_teal=True, has_gold=True)
        lbl_l = T("Without gene", size=28, color=TEXT, weight=BOLD).next_to(d_left, UP, buff=0.18)
        lbl_r = T("Gene added", size=28, color=TEXT, weight=BOLD).next_to(d_right, UP, buff=0.18)
        dishes_g = VGroup(d_left, cells_l, d_right, cells_r, lbl_l, lbl_r)
        self.add(badge, tag, dishes_g)

        # On "control", swap 'Without gene' -> 'Control'
        self.at("control")
        lbl_ctrl = T("Control", size=28, color=TEXT, weight=BOLD).move_to(lbl_l)
        self.play(swap(lbl_l, lbl_ctrl, run_time=0.6))
        dishes_g.remove(lbl_l)
        dishes_g.add(lbl_ctrl)

        # On "after the same time", sweep a shared unnumbered clock and update both dish counts
        # (no individual division animations: swap whole populations once to match Start/End bar ratio)
        self.at("after the same time")
        clk = make_clock([0.0, 0.25, 0.0], radius=0.62)
        cells_l_end = make_end_cells(c_left, dish_r, count=9, has_teal=False, has_gold=False)
        cells_r_end = make_end_cells(c_right, dish_r, count=14, has_teal=True, has_gold=True)
        self.play(FadeIn(clk, scale=0.75), run_time=0.25)
        self.play(
            Rotate(clk.hand_long, angle=-TAU, about_point=clk.center_pt),
            Rotate(clk.hand_short, angle=-TAU / 4, about_point=clk.center_pt),
            run_time=0.95,
            rate_func=linear,
        )
        self.play(
            FadeOut(cells_l), FadeIn(cells_l_end),
            FadeOut(cells_r), FadeIn(cells_r_end),
            FadeOut(clk, scale=0.8),
            run_time=0.45,
        )
        dishes_g.remove(cells_l, cells_r)
        dishes_g.add(cells_l_end, cells_r_end)

        # On "has more", transition to large WHITE Start/End bar groups (giving viewer time to see 9 vs 14 dishes)
        self.at("has more")
        bars = build_comparison_bars()
        self.play(
            FadeOut(dishes_g, run_time=0.45),
            FadeIn(VGroup(bars.base_line, bars.y_axis, bars.y_label,
                          bars.ctrl_start, bars.gene_start,
                          bars.t_c_s, bars.t_g_s,
                          bars.lbl_ctrl, bars.lbl_gene), run_time=0.55),
        )
        self.play(
            GrowFromEdge(bars.ctrl_end, DOWN),
            GrowFromEdge(bars.gene_end, DOWN),
            FadeIn(bars.t_c_e), FadeIn(bars.t_g_e),
            run_time=0.85,
        )

        # On "what can we conclude", show the exact predict question held in s09_pause
        self.at("what can we conclude")
        q = question_card("What can we conclude about growth in this host?",
                          y=BOTTOM_Y + 0.05, color=GOLD, size=29, max_w=10.6)
        self.play(FadeIn(q), run_time=0.55)
        self.finish()


class S09Pause(PredictPause):
    QUESTION = "What can we conclude about growth in this host?"
    SECONDS = 4.5
    RING_AT = (6.0, -2.25, 0)
    CARD = {"y": BOTTOM_Y + 0.05, "size": 29, "max_w": 10.6}

    def backdrop(self):
        return VGroup(build_comparison_bars(), scope_tag("schematic"))


class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        bars = build_comparison_bars()
        self.add(badge, tag, bars)

        # On "same count", briefly connect equal Start bar tops with thin horizontal white line
        self.at("started with the same")
        c_top = bars.ctrl_start.get_top()
        g_top = bars.gene_start.get_top()
        eq_line = Line(c_top + LEFT * 0.45, g_top + RIGHT * 0.45, color=WHITE, stroke_width=2.8)
        self.play(Create(eq_line), run_time=1.25)
        self.play(FadeOut(eq_line), run_time=0.75)

        # On "ended with more", animate neutral WHITE brackets spanning Start-to-End gain beside each group
        self.at("ended with more")
        def gain_bracket(bar_end, y_start, x_offset=0.58):
            bx = bar_end.get_center()[0] + x_offset
            y_end = bar_end.get_top()[1]
            v = Line([bx, y_start, 0], [bx, y_end, 0], color=WHITE, stroke_width=3.6)
            t_bot = Line([bx - 0.12, y_start, 0], [bx, y_start, 0], color=WHITE, stroke_width=3.6)
            t_top = Line([bx - 0.12, y_end, 0], [bx, y_end, 0], color=WHITE, stroke_width=3.6)
            return VGroup(v, t_bot, t_top)

        y_s = bars.ctrl_start.get_top()[1]
        br_ctrl = gain_bracket(bars.ctrl_end, y_s, x_offset=0.72)
        br_gene = gain_bracket(bars.gene_end, y_s, x_offset=0.72)
        self.play(Create(br_ctrl), run_time=1.1)
        self.play(Create(br_gene), run_time=1.2)

        # On "adding the gene", highlight the 'Gene added' label (no gold, no causal arrow)
        self.at("adding the gene")
        ul = Line(bars.lbl_gene.get_corner(DL) + DOWN * 0.14,
                  bars.lbl_gene.get_corner(DR) + DOWN * 0.14,
                  color=WHITE, stroke_width=4.5)
        self.play(Create(ul), bars.lbl_gene.animate.scale(1.10), run_time=0.75)
        self.play(bars.lbl_gene.animate.scale(1.0 / 1.10), run_time=0.55)
        self.finish()


class S11GradChecks(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        bars_orig = build_comparison_bars()
        self.add(badge, tag, bars_orig)

        # Cue from TASK.md: hop College -> Graduate on "if the protein"
        self.at("if the protein")
        hop_badge(self, badge, 3, run_time=0.6)

        # Alternative comparison: equal End bars labeled 'If no extra growth'
        bars_eq = build_comparison_bars(ctrl_end=BAR_CTRL_END, gene_end=BAR_CTRL_END)
        no_extra = T("If no extra growth", size=30, color=TEXT, weight=BOLD).move_to([1.0, 2.95, 0.0])
        self.play(ReplacementTransform(bars_orig, bars_eq), FadeIn(no_extra), run_time=0.75)

        # Check 1: "made it" — cell with TEAL protein (check) then GOLD DNA without TEAL protein (RED cross)
        self.at("whether the cells made it")
        cell_c = np.array([0.0, -0.25, 0.0])
        cell_r = 2.25
        cell = make_host_cell(cell_c, radius=cell_r, with_nucleus=True, nucleus_r_frac=0.40, nucleus_shift=(-0.22, -0.05))
        nuc_dna = make_dna_strip(width=1.25, height=0.16, has_gene=True, gene_frac=0.38).move_to(cell.nuc.get_center())
        teal_made = make_blob(0.24, TEAL, 601).move_to(cell_c + TARGET_REL * cell_r)
        chk1 = make_check_mark([3.15, 0.0, 0.0], size=0.95)
        c1_lbl = T("Made it?", size=28, color=TEXT, weight=BOLD).move_to([0.0, 2.65, 0.0])

        self.play(
            FadeOut(bars_eq), FadeOut(no_extra),
            FadeIn(cell), FadeIn(nuc_dna), FadeIn(teal_made), FadeIn(c1_lbl),
            FadeIn(chk1, scale=0.7),
            run_time=0.65,
        )
        # Switch to failed case: no TEAL protein -> RED cross
        crs1 = make_cross_mark([3.15, 0.0, 0.0], size=0.85)
        self.play(FadeOut(teal_made), FadeOut(chk1), FadeIn(crs1, scale=0.7), run_time=0.55)

        # Check 2: "reached the part" — target ring at EXACT same s00 target zone
        self.at("reached the part")
        c2_lbl = T("Right place?", size=28, color=TEXT, weight=BOLD).move_to([0.0, 2.65, 0.0])
        target_pt = cell_c + TARGET_REL * cell_r
        target_ring = DashedVMobject(Circle(radius=0.46, stroke_color=TEAL, stroke_width=3.2).move_to(target_pt), num_dashes=16)
        teal_loc = make_blob(0.24, TEAL, 602).move_to(target_pt)
        chk2 = make_check_mark([3.15, 0.0, 0.0], size=0.95)

        self.play(
            swap(c1_lbl, c2_lbl, run_time=0.45),
            FadeOut(crs1),
            Create(target_ring), FadeIn(teal_loc), FadeIn(chk2, scale=0.7),
            run_time=0.65,
        )
        # Failed case: stuck elsewhere -> RED cross
        stuck_pt = cell_c + np.array([-0.55, -1.25, 0.0])
        crs2 = make_cross_mark([3.15, 0.0, 0.0], size=0.85)
        self.play(teal_loc.animate.move_to(stuck_pt), FadeOut(chk2), FadeIn(crs2, scale=0.7), run_time=0.65)

        # Return to equal End bars with '?'
        self.at("either check fails")
        bars_ret = build_comparison_bars(ctrl_end=BAR_CTRL_END, gene_end=BAR_CTRL_END)
        no_extra2 = T("If no extra growth", size=30, color=TEXT, weight=BOLD).move_to([1.0, 2.95, 0.0])
        q_mid = T("?", size=64, color=GOLD, weight=BOLD).move_to([(bars_ret.x_ctrl + bars_ret.x_gene) / 2.0, 0.45, 0.0])
        self.play(
            FadeOut(cell), FadeOut(nuc_dna), FadeOut(target_ring), FadeOut(teal_loc), FadeOut(crs2), FadeOut(c2_lbl),
            FadeIn(bars_ret), FadeIn(no_extra2), FadeIn(q_mid, scale=1.2),
            run_time=0.75,
        )
        self.finish()


class S12GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Part 1: Possible indirect effect through a PALE GRAY host protein
        cell_c = np.array([-2.2, -0.35, 0.0])
        cell = make_host_cell(cell_c, radius=2.05, with_nucleus=True, nucleus_r_frac=0.38, nucleus_shift=(-0.28, -0.05))
        nuc_dna = make_dna_strip(width=1.10, height=0.14, has_gene=True, gene_frac=0.40).move_to(cell.nuc.get_center())
        teal_p = make_blob(0.20, TEAL, 701).move_to(cell_c + np.array([0.55, 0.65, 0.0]))
        gray_p = make_blob(0.22, NATIVE, 702).move_to(cell_c + np.array([0.92, -0.45, 0.0]))
        part1 = VGroup(cell, nuc_dna, teal_p, gray_p)
        self.add(part1)

        self.at("change what the")
        # Small schematic cell-count panel on right
        p_box = RoundedRectangle(corner_radius=0.14, width=2.8, height=2.2,
                                 fill_color=DARK_PANEL, fill_opacity=0.95, stroke_color=TEXT, stroke_width=2.6).move_to([3.3, -0.35, 0.0])
        p_b1 = Rectangle(width=0.58, height=0.85, fill_color=WHITE, fill_opacity=0.9, stroke_width=0).move_to([2.75, -0.82, 0.0])
        p_b2 = Rectangle(width=0.58, height=1.35, fill_color=WHITE, fill_opacity=0.9, stroke_width=0).move_to([3.85, -0.57, 0.0])
        p_lbl = T("Cell count", size=24, color=TEXT).next_to(p_box, DOWN, buff=0.16)
        panel = VGroup(p_box, p_b1, p_b2, p_lbl)

        # Dotted arrow: TEAL -> GRAY host protein -> panel
        arr1 = DashedLine(teal_p.get_bottom() + RIGHT * 0.05, gray_p.get_top() + LEFT * 0.02,
                          color=TEAL, stroke_width=3.6, dash_length=0.10)
        arr2 = DashedLine(gray_p.get_right() + RIGHT * 0.08, p_box.get_left() + LEFT * 0.08,
                          color=NATIVE, stroke_width=3.6, dash_length=0.10)
        tip2 = Triangle(fill_color=NATIVE, fill_opacity=1.0, stroke_width=0).scale(0.11).rotate(-PI / 2).move_to(p_box.get_left() + LEFT * 0.06)
        ind_lbl = T("Possible indirect effect", size=28, color=TEXT, weight=BOLD).move_to([0.95, 2.35, 0.0])

        self.play(FadeIn(panel), Create(arr1), Create(arr2), FadeIn(tip2), FadeIn(ind_lbl), run_time=0.95)

        # Part 2: Paired dishes of the original cell type (one keeps GOLD gene, other loses it)
        self.at("to test whether")
        self.play(FadeOut(part1), FadeOut(panel), FadeOut(arr1), FadeOut(arr2), FadeOut(tip2), FadeOut(ind_lbl), run_time=0.55)

        c_l = np.array([-2.9, -0.15, 0.0])
        c_r = np.array([2.9, -0.15, 0.0])
        d_l = make_dish(c_l, radius=1.62, stroke_width=3.0)
        d_r = make_dish(c_r, radius=1.62, stroke_width=3.0)
        cells_l = make_mini_cells(c_l, dish_r=1.62, count=6, seed=11, has_teal=True, has_gold=True)
        cells_r_start = make_mini_cells(c_r, dish_r=1.62, count=6, seed=11, has_teal=True, has_gold=True)
        lbl_l = T("Unchanged", size=28, color=TEXT, weight=BOLD).next_to(d_l, UP, buff=0.18)
        lbl_r = T("Gene removed", size=28, color=TEXT, weight=BOLD).next_to(d_r, UP, buff=0.18)
        self.play(FadeIn(d_l), FadeIn(cells_l), FadeIn(lbl_l), FadeIn(d_r), FadeIn(cells_r_start), FadeIn(lbl_r), run_time=0.7)

        # On "remove their gene", remove gold gene dots and fade teal proteins as clock sweeps
        self.at("remove their gene")
        clk = make_clock([0.0, -0.15, 0.0], radius=0.56)
        gold_dots_r = VGroup(*[c[3] for c in cells_r_start])
        teal_dots_r = VGroup(*[c[4] for c in cells_r_start])
        self.play(FadeOut(gold_dots_r), FadeIn(clk, scale=0.8), run_time=0.45)
        self.play(
            Rotate(clk.hand_long, angle=-TAU, about_point=clk.center_pt),
            Rotate(clk.hand_short, angle=-TAU / 4, about_point=clk.center_pt),
            teal_dots_r.animate.set_opacity(0.0),
            run_time=1.35,
            rate_func=linear,
        )

        # On "compare growth", remove clock and show '?' (no result shown)
        self.at("compare growth")
        q_res = T("?", size=64, color=GOLD, weight=BOLD).move_to([0.0, -0.15, 0.0])
        self.play(FadeOut(clk), FadeIn(q_res, scale=1.2), run_time=0.45)
        self.finish()


class S13GradUses(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        host_cell = make_host_cell([-4.9, -0.75, 0.0], radius=1.18, with_nucleus=True, nucleus_r_frac=0.42)
        teal_dot = make_blob(0.14, TEAL, 801).move_to([-4.45, -0.42, 0.0])
        self.add(badge, tag, host_cell, teal_dot)

        # 1. Heat sensors: teal membrane channel opening as thermometer warms
        self.at("heat")
        mem1_l = Rectangle(width=0.46, height=0.22, fill_color=NATIVE, fill_opacity=0.85, stroke_color=TEXT, stroke_width=1.4).move_to([-2.42, 0.05, 0])
        mem1_r = mem1_l.copy().move_to([-0.98, 0.05, 0])
        gate_l = RoundedRectangle(corner_radius=0.06, width=0.22, height=0.72, fill_color=TEAL, fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.4).move_to([-1.84, 0.05, 0])
        gate_r = gate_l.copy().move_to([-1.56, 0.05, 0])
        therm_body = RoundedRectangle(corner_radius=0.08, width=0.18, height=0.92, fill_color=DARK_PANEL, fill_opacity=1.0, stroke_color=TEXT, stroke_width=1.8).move_to([-0.46, 0.15, 0])
        therm_bulb = Circle(radius=0.15, fill_color=TEAL, fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.6).move_to([-0.46, -0.34, 0])
        therm_fill = Rectangle(width=0.10, height=0.18, fill_color=TEAL, fill_opacity=0.95, stroke_width=0).move_to([-0.46, -0.22, 0])
        heat_g = VGroup(mem1_l, mem1_r, gate_l, gate_r, therm_body, therm_bulb, therm_fill)
        heat_lbl = T("Heat sensors", size=24, color=TEXT, weight=BOLD).move_to([-1.50, -1.15, 0])
        self.play(FadeIn(heat_g), FadeIn(heat_lbl), run_time=0.4)
        self.play(
            gate_l.animate.shift(LEFT * 0.16),
            gate_r.animate.shift(RIGHT * 0.16),
            therm_fill.animate.stretch_to_fit_height(0.68, about_edge=DOWN).set_fill(GOLD),
            therm_bulb.animate.set_fill(GOLD),
            run_time=0.85,
        )

        # 2. Lipid and channel: neutral lipid marks decrease while current indicator falls
        self.at("lipid")
        mem2_l = Rectangle(width=0.46, height=0.22, fill_color=NATIVE, fill_opacity=0.85, stroke_color=TEXT, stroke_width=1.4).move_to([0.82, 0.05, 0])
        mem2_r = mem2_l.copy().move_to([2.18, 0.05, 0])
        ch2 = RoundedRectangle(corner_radius=0.06, width=0.56, height=0.72, fill_color=TEAL, fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.4).move_to([1.50, 0.05, 0])
        lipids = VGroup(*[
            Dot(p, radius=0.08, color=NATIVE)
            for p in ([1.06, 0.28, 0], [1.06, -0.18, 0], [1.94, 0.28, 0], [1.94, -0.18, 0])
        ])
        curr_bar = Rectangle(width=0.22, height=0.82, fill_color=TEAL, fill_opacity=0.9, stroke_color=TEXT, stroke_width=1.4).move_to([2.68, 0.08, 0])
        lipid_g = VGroup(mem2_l, mem2_r, ch2, lipids, curr_bar)
        lipid_lbl = T("Lipid and\nchannel", size=24, color=TEXT, weight=BOLD, line_spacing=0.85).move_to([1.68, -1.22, 0])
        self.play(FadeIn(lipid_g), FadeIn(lipid_lbl), run_time=0.4)
        self.play(
            lipids[1:].animate.set_opacity(0.08),
            curr_bar.animate.stretch_to_fit_height(0.24, about_edge=DOWN),
            run_time=0.85,
        )

        # 3. Electrical synapses: two cells joined by channel; thick forward arrow replaced by thin reverse arrow
        self.at("electrical synapses")
        sc1 = Circle(radius=0.44, fill_color="#223244", fill_opacity=0.96, stroke_color=TEXT, stroke_width=2.4).move_to([4.12, 0.05, 0])
        sc2 = Circle(radius=0.44, fill_color="#223244", fill_opacity=0.96, stroke_color=TEXT, stroke_width=2.4).move_to([5.42, 0.05, 0])
        bridge = Rectangle(width=0.42, height=0.24, fill_color=TEAL, fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.4).move_to([4.77, 0.05, 0])
        arr_fwd = Arrow([4.26, 0.05, 0], [5.28, 0.05, 0], buff=0.0, color=WHITE, stroke_width=7.5, max_tip_length_to_length_ratio=0.32)
        arr_rev = Arrow([5.28, 0.05, 0], [4.26, 0.05, 0], buff=0.0, color=WHITE, stroke_width=2.5, max_tip_length_to_length_ratio=0.26)
        syn_lbl = T("Electrical\nsynapses", size=24, color=TEXT, weight=BOLD, line_spacing=0.85).move_to([4.77, -1.22, 0])
        self.play(FadeIn(sc1), FadeIn(sc2), FadeIn(bridge), FadeIn(arr_fwd), FadeIn(syn_lbl), run_time=0.45)
        self.at("favor one direction")
        self.play(swap(arr_fwd, arr_rev, run_time=0.55))

        # Clear all three cleanly at the end of the sentence
        self.play(
            FadeOut(heat_g), FadeOut(heat_lbl),
            FadeOut(lipid_g), FadeOut(lipid_lbl),
            FadeOut(sc1), FadeOut(sc2), FadeOut(bridge), FadeOut(arr_rev), FadeOut(syn_lbl),
            run_time=0.45,
        )
        self.finish()


class S14Close(SpokenScene):
    def construct(self):
        tag = scope_tag("schematic")
        badge = level_badge(3)

        # Full HopLadder at frame left (expanded from corner badge)
        lad = HopLadder(
            [{"level": lvl} for lvl in LEVEL_NAMES],
            here=3, x=-5.65, y_bottom=-2.45, spacing=1.36, text_w=5.2, hex_h=0.66,
            level_size=22, title_size=23,
        )

        # Host cell on right side
        cell_c = np.array([3.35, -0.25, 0.0])
        host_cell = make_host_cell(cell_c, radius=1.95, with_nucleus=True, nucleus_r_frac=0.40, nucleus_shift=(-0.20, -0.04))
        dna = make_dna_strip(width=1.12, height=0.14, has_gene=True, gene_frac=0.38).move_to(host_cell.nuc.get_center())
        natives = VGroup(
            make_blob(0.14, NATIVE, 901).move_to(cell_c + np.array([0.85, -0.78, 0])),
            make_blob(0.14, NATIVE, 902).move_to(cell_c + np.array([-0.85, 0.92, 0])),
        )
        teal_p = make_blob(0.24, TEAL, 903).move_to(cell_c + TARGET_REL * 1.95)
        host_group = VGroup(host_cell, dna, natives, teal_p)

        self.add(tag, badge, host_group)

        # Rung 0 on "heterologous"
        self.at("heterologous")
        r0 = lad.fill(0, RUNG_TITLES[0])
        self.play(ReplacementTransform(badge, lad), run_time=0.55)
        self.play(FadeIn(r0, shift=RIGHT * 0.12), run_time=0.35)

        # Rung 1 on "tests"
        self.at("tests")
        r1 = lad.fill(1, RUNG_TITLES[1])
        self.play(FadeIn(r1, shift=RIGHT * 0.12), run_time=0.35)

        # Rung 2 on "a" (first occurrence, per TASK.md)
        self.at("a")
        r2 = lad.fill(2, RUNG_TITLES[2])
        self.play(FadeIn(r2, shift=RIGHT * 0.12), run_time=0.35)

        # Briefly pulse TEAL protein on "protein"
        self.at("protein")
        self.play(teal_p.animate.scale(1.38), rate_func=there_and_back, run_time=0.4)

        # Rung 3 on "can"
        self.at("can")
        r3 = lad.fill(3, RUNG_TITLES[3])
        self.play(FadeIn(r3, shift=RIGHT * 0.12), run_time=0.35)

        # Pull back on "different cell" to reveal host dish next to original cell
        # Shrink the exact same host_group so gold DNA, both gray proteins, and teal dot stay intact and unclipped
        self.at("different cell")
        dish_r = make_dish([4.25, -0.35, 0.0], radius=1.55, stroke_width=2.8)
        cells_r = make_mini_cells([4.25, -0.35, 0.0], dish_r=1.55, count=6, seed=11, has_teal=True, has_gold=True)
        self.play(
            host_group.animate.scale(0.40).move_to([1.65, -0.35, 0.0]),
            FadeIn(dish_r, shift=LEFT * 0.25),
            FadeIn(cells_r, shift=LEFT * 0.25),
            run_time=0.65,
            rate_func=smooth,
        )
        attach_dish_drift(cells_r, amp=0.032, speed=1.35)
        self.finish()


class S15End(EndCard):
    LINE = "Heterologous expression tests what a protein can do in a different cell."
