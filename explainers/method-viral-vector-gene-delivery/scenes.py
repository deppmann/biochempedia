"""Viral Vector Gene Delivery — STEMhop ladder teaching film.

COLOUR MAP (one colour per concept, kept identical across every scene):
    TEAL   (#3FB8C0)  chosen genetic instructions (DNA bar, reading-instructions segment, thin working copy)
    AMBER  (#F59E0B)  engineered virus / viral vector (shell, delivery truck analogy, surface protrusions)
    GRAY   (#8B93A1)  cell, membrane, nucleus, and existing host DNA (fills #232836 / #191D28)
    PURPLE (#A78BFA)  chosen protein (abstract folded-pill symbol; never a molecular structure)
    GREEN  (#6CD96C)  detected emitted light signal ONLY (never the stain reagent itself)
    RED    (#FC6255)  failed control outline ("If control fails")
    TEXT   (#E8EAF0)  neutral unlit stain dots, "Virus-making genes" unfilled blocks, DNA-test ring, labels
    GOLD   (#D4A843)  level badge current rung & level name, predict question & highlights

ONE WORLD CARRIED:
    A schematic shallow circular culture dish viewed from above containing gray cells on the dark
    background. We zoom into the central gray cell (membrane + nucleus + host DNA) for delivery,
    entry, and gene expression, widen back to the dish (and its countable 10x10 grid) for staining,
    readout, prediction, and controls, and return to the central cell for the closing replay.

PER-SCENE CHANGES (what moves and what computes it):
    s00_g7_hook              TEAL gene bar drifts in liquid, bumps the cell membrane, bounces back outside
    s01_title                Standard TitleCard ("Viral Vector Gene Delivery" / "Methods Library")
    s02_g7_delivery          AMBER truck morphs into AMBER vector shell, attaches, enters in vesicle, releases TEAL DNA
    s03_hs_package           Hex hops to High school; white-outlined viral genes slide out; TEAL gene + reader slide in
    s04_hs_entry             Naked DNA bounces off; matching AMBER vector binds & enters; unmatched vector drifts past neighbor
    s05_hs_expression        TEAL DNA enters nucleus; splits to inserted vs separate insets; thin working copy exits & builds PURPLE protein
    s06_hs_uses              Three small vector-linked objects pop in sequentially (geneticist, physician, neuroscientist)
    s07_col_readout          Hex hops to College; white stain binds PURPLE proteins; light sweeps dish; high-protein cells glow GREEN
    s08_col_predict          Empty-protein starting dish gives way to 10x10 grid computed with rng(7); 70 cells turn GREEN
    s09_pause                PredictPause holds the 10x10 grid (70 GREEN / 30 gray), question, and 4.5 s ring
    s10_col_answer           Traces 70 GREEN / 100 total; builds (70 / 100) x 100 = 70%; zooms to possible dark cell with DNA & low protein
    s11_grad_vector_control  Hex hops to Graduate; empty AMBER vector delivered to control dish, stained & lit (dark), cuts to RED failed snapshot & back
    s12_grad_detection_control Known-protein control dish stained & lit (GREEN), cuts to RED failed dark snapshot with "?" on treated gray cells & back
    s13_grad_dna             Separate dark cell magnified; white sequence-specific ring highlights TEAL DNA in nucleus (no GREEN)
    s14_grad_enabled         iPSC colony with TEAL DNA pops in, then membrane with PURPLE light-sensitive protein & single light pulse
    s15_close                Badge expands into full HopLadder; cell replays entry -> nucleus -> working copy -> PURPLE protein
    s16_end                  Standard EndCard with the take-home line
"""
import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film palette
AMBER = "#F59E0B"
PURPLE = "#A78BFA"
SIG_GREEN = "#6CD96C"
CELL_FILL = "#242A38"
CELL_STROKE = "#9AA3B2"
NUC_FILL = "#171B26"
NUC_STROKE = "#7A8494"
DISH_FILL = "#131722"
DISH_STROKE = "#5B6475"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Viruses carry chosen genes",
    "Matching surface molecules allow entry",
    "Detect the protein cells make",
    "Controls test the readout",
]
PREDICT_Q = "Does glow prove 70% delivery?"

# Fixed random seed for the 10x10 grid (exactly 70 glowing cells, 30 dark).
def _grid_glow_mask(seed=7, n=100, k=70):
    rng = np.random.default_rng(seed)
    idx = rng.choice(n, size=k, replace=False)
    mask = np.zeros(n, dtype=bool)
    mask[idx] = True
    return mask

GLOW_MASK = _grid_glow_mask(7, 100, 70)

# Fixed cell positions inside a schematic dish (normalized to radius 1).
def _dish_cell_offsets():
    return [
        (0.0, 0.0),
        (0.36, 0.16), (-0.34, 0.22), (0.12, -0.38), (-0.28, -0.28),
        (0.56, -0.24), (-0.58, -0.08), (0.28, 0.56), (-0.12, 0.58),
        (0.62, 0.28), (-0.48, -0.52), (0.38, -0.58), (-0.52, 0.44),
        (0.04, -0.66), (0.68, -0.04),
    ]

DISH_OFFSETS = _dish_cell_offsets()


# ------------------------------------------------------------------ Shared builders
def level_badge(level_idx, with_label=True):
    """Mini HopLadder in the top-left safe zone: x in [-6.3, -3.6], y in [1.7, 3.5].
    Four rungs, simplest (Grade 7) at the bottom. Returns a VGroup with attributes:
    .ladder, .gold, .hex, .label, .rung_y(i), .stand(i), .bx, .half.
    """
    bx = -5.98
    y_bot = 1.90
    sp = 0.36
    half = 0.18
    top_y = y_bot + 3 * sp
    rails = VGroup(
        Line([bx - half, y_bot - 0.12, 0], [bx - half, top_y + 0.34, 0], color=TEXT, stroke_width=3.0),
        Line([bx + half, y_bot - 0.12, 0], [bx + half, top_y + 0.34, 0], color=TEXT, stroke_width=3.0),
    )
    rungs = VGroup(*[
        Line([bx - half, y_bot + i * sp, 0], [bx + half, y_bot + i * sp, 0], color=TEXT, stroke_width=3.5)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    def rung_y(i):
        return y_bot + i * sp

    gold = Line([bx - half * 0.85, rung_y(level_idx), 0], [bx + half * 0.85, rung_y(level_idx), 0],
                color=GOLD, stroke_width=5.0)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hx = hex_mascot(0.32)
    hx.layout_ok = True

    def stand(i):
        return np.array([bx, rung_y(i) + hx.height / 2 + 0.02, 0.0])

    hx.move_to(stand(level_idx))
    g = VGroup(rails, rungs, gold, hx)
    g.rails, g.rungs, g.gold, g.hex = rails, rungs, gold, hx
    g.rung_y, g.stand, g.bx, g.half, g.level_idx = rung_y, stand, bx, half, level_idx

    if with_label:
        lab = T(LEVEL_NAMES[level_idx], size=28, color=GOLD, weight=BOLD)
        lab.move_to([bx + half + 0.18, rung_y(level_idx) + 0.02, 0], aligned_edge=LEFT)
        lab.layout_ok = True
        g.add(lab)
        g.label = lab
    else:
        g.label = None
    return g


def hop_badge(scene, badge, new_idx, run_time=0.6):
    """Hex hops up one rung on the badge, gold follows, level name swaps, quick 1.25x pulse."""
    old_lab = badge.label
    new_lab = T(LEVEL_NAMES[new_idx], size=28, color=GOLD, weight=BOLD)
    new_lab.move_to([badge.bx + badge.half + 0.18, badge.rung_y(new_idx) + 0.02, 0], aligned_edge=LEFT)
    new_lab.layout_ok = True

    badge.level_idx = new_idx
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(badge.stand(new_idx)),
        badge.gold.animate.move_to([badge.bx, badge.rung_y(new_idx), 0]),
        swap(old_lab, new_lab, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(old_lab)
    badge.add(new_lab)
    badge.label = new_lab
    scene.play(badge.animate.scale(1.22, about_point=badge.get_left()), rate_func=there_and_back, run_time=0.25)


def make_gene_bar(length=0.95, height=0.20, color=TEAL, with_reader=False):
    """Short TEAL bar representing chosen genetic instructions (optionally with adjoining reading segment)."""
    bar = RoundedRectangle(corner_radius=0.06, width=length, height=height,
                           fill_color=color, fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.5)
    g = VGroup(bar)
    if with_reader:
        r_len = length * 0.42
        reader = RoundedRectangle(corner_radius=0.05, width=r_len, height=height * 0.85,
                                  fill_color=color, fill_opacity=0.45, stroke_color=color, stroke_width=2.5)
        reader.next_to(bar, LEFT, buff=0.05)
        g = VGroup(reader, bar)
        g.reader, g.gene = reader, bar
    return g


def make_working_copy(length=0.95, color=TEAL):
    """Distinctly thin TEAL wavy strand (working copy / mRNA leaving the nucleus)."""
    xs = np.linspace(-length / 2, length / 2, 28)
    ys = 0.07 * np.sin(xs * 14.0)
    pts = [np.array([x, y, 0.0]) for x, y in zip(xs, ys)]
    m = VMobject(stroke_color=color, stroke_width=3.5, fill_opacity=0)
    m.set_points_smoothly(pts)
    return m


def make_protein(scale=1.0, color=PURPLE):
    """Simple schematic PURPLE protein symbol (compact notched shape, NOT a molecular structure)."""
    p = RoundedRectangle(corner_radius=0.14 * scale, width=0.46 * scale, height=0.34 * scale,
                         fill_color=color, fill_opacity=0.9, stroke_color=TEXT, stroke_width=1.8)
    notch = Circle(radius=0.09 * scale, fill_color=color, fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.5)
    notch.move_to(p.get_right() + LEFT * 0.04 * scale)
    g = VGroup(p, notch)
    return g


def make_stain_dot(radius=0.06):
    """Neutral white, unlit stain reagent dot (never GREEN!)."""
    return Dot(radius=radius, fill_color=TEXT, fill_opacity=0.95, stroke_color=GREY, stroke_width=1.0)


def make_vector(radius=0.52, with_gene=True, with_protrusions=False, empty_viral=False, gene_length=None):
    """Schematic AMBER engineered virus shell (hexagon + optional surface protrusions + optional TEAL cargo)."""
    angles = [PI / 6 + i * TAU / 6 for i in range(6)]
    verts = [np.array([radius * np.cos(a), radius * np.sin(a), 0.0]) for a in angles]
    shell = Polygon(*verts, fill_color=AMBER, fill_opacity=0.22, stroke_color=AMBER, stroke_width=4.0)
    g = VGroup(shell)
    g.shell = shell
    g.protrusions = None
    g.cargo = None

    if with_protrusions:
        prots = VGroup()
        for a in angles:
            # Small triangular binding protrusion pointing outward
            base_c = np.array([radius * np.cos(a), radius * np.sin(a), 0.0])
            dir_v = np.array([np.cos(a), np.sin(a), 0.0])
            perp = np.array([-np.sin(a), np.cos(a), 0.0])
            p1 = base_c - perp * (radius * 0.14)
            p2 = base_c + perp * (radius * 0.14)
            p3 = base_c + dir_v * (radius * 0.28)
            tri = Polygon(p1, p2, p3, fill_color=AMBER, fill_opacity=0.95, stroke_color=AMBER, stroke_width=1.5)
            prots.add(tri)
        g.add(prots)
        g.protrusions = prots

    if with_gene:
        gl = gene_length if gene_length is not None else radius * 1.15
        cargo = make_gene_bar(length=gl, height=radius * 0.24)
        cargo.move_to(ORIGIN)
        g.add(cargo)
        g.cargo = cargo
    elif empty_viral:
        b1 = Rectangle(width=radius * 0.48, height=radius * 0.26, fill_opacity=0, stroke_color=TEXT, stroke_width=2.5)
        b2 = Rectangle(width=radius * 0.48, height=radius * 0.26, fill_opacity=0, stroke_color=TEXT, stroke_width=2.5)
        cargo = VGroup(b1, b2).arrange(RIGHT, buff=0.08).move_to(ORIGIN)
        g.add(cargo)
        g.cargo = cargo
    return g


def make_truck(scale=1.0):
    """Simple schematic AMBER delivery truck icon carrying a TEAL gene bar in its cargo bay."""
    bay = RoundedRectangle(corner_radius=0.08 * scale, width=1.6 * scale, height=0.95 * scale,
                           fill_color=AMBER, fill_opacity=0.22, stroke_color=AMBER, stroke_width=4.0)
    cab = RoundedRectangle(corner_radius=0.08 * scale, width=0.68 * scale, height=0.66 * scale,
                           fill_color=AMBER, fill_opacity=0.32, stroke_color=AMBER, stroke_width=4.0)
    cab.next_to(bay, RIGHT, buff=0.05 * scale, aligned_edge=DOWN)
    win = Rectangle(width=0.34 * scale, height=0.28 * scale, fill_color=BG, fill_opacity=0.8,
                    stroke_color=AMBER, stroke_width=2.0).move_to(cab.get_center() + UP * 0.1 * scale + RIGHT * 0.05 * scale)
    w1 = Circle(radius=0.20 * scale, fill_color=BG, fill_opacity=1.0, stroke_color=AMBER, stroke_width=4.0)
    w2 = Circle(radius=0.20 * scale, fill_color=BG, fill_opacity=1.0, stroke_color=AMBER, stroke_width=4.0)
    w1.move_to(bay.get_bottom() + LEFT * 0.42 * scale + DOWN * 0.04 * scale)
    w2.move_to(cab.get_bottom() + DOWN * 0.04 * scale)
    gene = make_gene_bar(length=1.05 * scale, height=0.24 * scale).move_to(bay.get_center() + UP * 0.04 * scale)
    g = VGroup(bay, cab, win, w1, w2, gene)
    g.cargo = gene
    return g


def make_dish(radius=2.5, center=ORIGIN, cell_scale=1.0, glowing_indices=(), protein_indices=(),
              stained=False, outline_color=DISH_STROKE, outline_width=4.0, q_on_dark=False):
    """Schematic shallow circular culture dish viewed from above with gray cells."""
    c = np.array(center, dtype=float)
    rim = Circle(radius=radius, fill_color=DISH_FILL, fill_opacity=1.0,
                 stroke_color=outline_color, stroke_width=outline_width).move_to(c)
    cells = VGroup()
    glows = VGroup()
    proteins = VGroup()
    stains = VGroup()
    qmarks = VGroup()

    glow_set = set(glowing_indices)
    prot_set = set(protein_indices)

    for i, (ox, oy) in enumerate(DISH_OFFSETS):
        pos = c + np.array([ox * radius * 0.88, oy * radius * 0.88, 0.0])
        cr = 0.24 * radius * 0.44 * cell_scale * 2.25
        # keep radius sensible relative to dish
        cr = radius * 0.145 * cell_scale
        is_glow = i in glow_set
        if is_glow:
            aura = Circle(radius=cr * 1.38, fill_color=SIG_GREEN, fill_opacity=0.25, stroke_width=0).move_to(pos)
            glows.add(aura)
        body = Circle(
            radius=cr,
            fill_color=SIG_GREEN if is_glow else CELL_FILL,
            fill_opacity=0.65 if is_glow else 0.95,
            stroke_color=SIG_GREEN if is_glow else CELL_STROKE,
            stroke_width=3.2 if is_glow else 2.2,
        ).move_to(pos)
        cells.add(body)
        if i in prot_set:
            p = make_protein(scale=0.55 * (radius / 2.2)).move_to(pos)
            proteins.add(p)
            if stained:
                sd = make_stain_dot(radius=0.045 * (radius / 2.2)).move_to(p.get_top() + DOWN * 0.02)
                stains.add(sd)
        elif stained:
            sd = make_stain_dot(radius=0.04 * (radius / 2.2)).move_to(pos + RIGHT * cr * 0.3 + UP * cr * 0.2)
            stains.add(sd)
        if q_on_dark and not is_glow:
            qm = T("?", size=max(22, int(24 * (radius / 2.2))), color=GOLD, weight=BOLD).move_to(pos)
            qm.layout_ok = True
            qmarks.add(qm)

    g = VGroup(rim, glows, cells, proteins, stains, qmarks)
    g.rim, g.glows, g.cells, g.proteins, g.stains, g.qmarks = rim, glows, cells, proteins, stains, qmarks
    return g


def make_grid_10x10(center=ORIGIN, cell_r=0.185, pitch=0.44, glow_mask=GLOW_MASK, glow_on=True, q_on_dark=False):
    """Countable 10x10 grid of 100 cell symbols."""
    c = np.array(center, dtype=float)
    cells = VGroup()
    qmarks = VGroup()
    for row in range(10):
        for col in range(10):
            i = row * 10 + col
            x = c[0] + (col - 4.5) * pitch
            y = c[1] + (4.5 - row) * pitch
            is_g = bool(glow_on and glow_mask[i])
            dot = Circle(
                radius=cell_r,
                fill_color=SIG_GREEN if is_g else CELL_FILL,
                fill_opacity=0.88 if is_g else 0.95,
                stroke_color=SIG_GREEN if is_g else CELL_STROKE,
                stroke_width=2.0,
            ).move_to([x, y, 0.0])
            cells.add(dot)
            if q_on_dark and not glow_mask[i]:
                qm = T("?", size=22, color=GOLD, weight=BOLD).move_to([x, y, 0.0])
                qm.layout_ok = True
                qmarks.add(qm)
    g = VGroup(cells, qmarks)
    g.cells = cells
    g.qmarks = qmarks
    return g


def make_cell_cross_section(center=ORIGIN, rx=2.85, ry=2.25, nuc_r=1.05, with_host_dna=False):
    """Large schematic gray cell cross-section with membrane and nucleus."""
    c = np.array(center, dtype=float)
    membrane = Ellipse(width=2 * rx, height=2 * ry, fill_color=CELL_FILL, fill_opacity=0.95,
                       stroke_color=CELL_STROKE, stroke_width=5.0).move_to(c)
    nuc_pos = c + RIGHT * (rx * 0.12)
    nucleus = Circle(radius=nuc_r, fill_color=NUC_FILL, fill_opacity=1.0,
                     stroke_color=NUC_STROKE, stroke_width=3.5).move_to(nuc_pos)
    g = VGroup(membrane, nucleus)
    g.membrane = membrane
    g.nucleus = nucleus
    g.host_dna = None
    if with_host_dna:
        pts = [nuc_pos + np.array([x, 0.16 * np.sin(x * 3.8), 0.0]) for x in np.linspace(-nuc_r * 0.72, nuc_r * 0.72, 24)]
        dna = VMobject(stroke_color=GREY, stroke_width=5.0, fill_opacity=0)
        dna.set_points_smoothly(pts)
        g.add(dna)
        g.host_dna = dna
    return g


def light_sweep(scene, target_mob, color=TEAL, run_time=0.8):
    """A single illumination band sweeping once across target_mob (special light readout)."""
    h = target_mob.height * 0.90
    bar = Rectangle(width=0.52, height=h, fill_color=color, fill_opacity=0.22, stroke_color=TEXT, stroke_width=1.5)
    bar.move_to([target_mob.get_left()[0] - 0.1, target_mob.get_center()[1], 0])
    bar.layout_ok = True
    scene.add(bar)
    scene.play(bar.animate.move_to([target_mob.get_right()[0] + 0.1, target_mob.get_center()[1], 0]),
               run_time=run_time, rate_func=linear)
    scene.remove(bar)


# ------------------------------------------------------------------ Scenes
class S00G7Hook(SpokenScene):
    def construct(self):
        # Background dish establishing the world (partial edges around central cell close-up).
        dish = make_dish(radius=4.6, center=ORIGIN, cell_scale=0.95)
        dish.set_opacity(0.32)
        dish.layout_ok = True

        # Central cell zoomed in on the right-center so its thin boundary faces the TEAL bar at left.
        cell = Ellipse(width=6.2, height=4.9, fill_color=CELL_FILL, fill_opacity=0.96,
                       stroke_color=CELL_STROKE, stroke_width=6.0).move_to([2.4, -0.2, 0])
        nuc = Circle(radius=1.4, fill_color=NUC_FILL, fill_opacity=1.0,
                     stroke_color=NUC_STROKE, stroke_width=3.5).move_to([3.0, -0.2, 0])
        cell_lab = T("living cell", size=28, color=TEXT).move_to([2.6, -1.95, 0])
        tag = scope_tag("schematic")

        # TEAL chosen genetic instructions bar drifting in the liquid outside.
        gene = make_gene_bar(length=1.45, height=0.30, color=TEAL).move_to([-3.2, 0.25, 0])
        gene_lab = T("chosen gene", size=28, color=TEAL, weight=BOLD).next_to(gene, UP, buff=0.22)

        self.add(dish, cell, nuc, cell_lab, gene, gene_lab, tag)

        # Drift toward the cell boundary, bump gently, bounce back into liquid.
        self.at("floating among")
        self.play(
            gene.animate.move_to([-1.85, 0.15, 0]),
            gene_lab.animate.move_to([-1.85, 0.57, 0]),
            run_time=1.35, rate_func=smooth,
        )
        # Gentle bump near the boundary (membrane at x ~ -0.7), keeping label clear of outline.
        self.play(
            gene.animate.move_to([-1.65, 0.08, 0]),
            gene_lab.animate.move_to([-1.95, 0.52, 0]),
            cell.animate.shift(RIGHT * 0.06),
            run_time=0.24, rate_func=there_and_back,
        )
        self.play(
            gene.animate.move_to([-3.35, -0.15, 0]),
            gene_lab.animate.move_to([-3.35, 0.27, 0]),
            run_time=1.4, rate_func=smooth,
        )

        # Question appears beside the drifting bar as it continues drifting outside.
        self.at("how can scientists")
        q = fit_text("How can scientists get it inside?", max_w=5.2, size=34, color=GOLD, weight=BOLD, max_lines=2)
        q.move_to([-3.2, 1.95, 0])
        self.play(
            FadeIn(q, shift=UP * 0.12),
            gene.animate.move_to([-2.05, -0.1, 0]),
            gene_lab.animate.move_to([-2.05, 0.32, 0]),
            run_time=1.2, rate_func=smooth,
        )
        self.play(
            gene.animate.move_to([-3.1, 0.22, 0]),
            gene_lab.animate.move_to([-3.1, 0.64, 0]),
            run_time=1.1, rate_func=smooth,
        )
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Viral Vector Gene Delivery"


class S02G7Delivery(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")

        # Carry the central cell close-up at right, truck analogy at left.
        cell = Ellipse(width=5.4, height=4.4, fill_color=CELL_FILL, fill_opacity=0.96,
                       stroke_color=CELL_STROKE, stroke_width=5.5).move_to([3.1, -0.35, 0])
        nuc = Circle(radius=1.25, fill_color=NUC_FILL, fill_opacity=1.0,
                     stroke_color=NUC_STROKE, stroke_width=3.5).move_to([3.65, -0.35, 0])
        cell_lab = T("cell", size=28, color=TEXT).move_to([3.55, -2.0, 0])

        truck = make_truck(scale=1.08).move_to([-3.95, -0.2, 0])
        truck_lab = T("delivery truck", size=28, color=AMBER, weight=BOLD).next_to(truck, DOWN, buff=0.28)
        self.add(badge, tag, cell, nuc, cell_lab, truck, truck_lab)

        self.at("uses an engineered")
        self.play(truck.animate.shift(RIGHT * 1.45), truck_lab.animate.shift(RIGHT * 1.45), run_time=3.2, rate_func=smooth)

        # Transform the delivery truck into the AMBER virus shell carrying the same TEAL bar.
        self.at("the virus is the vector")
        vec = make_vector(radius=0.82, with_gene=True, gene_length=0.98).move_to(truck.get_center())
        vec_lab = T("viral vector", size=30, color=AMBER, weight=BOLD).next_to(vec, DOWN, buff=0.28)
        self.play(
            ReplacementTransform(truck, vec),
            swap(truck_lab, vec_lab, run_time=0.9),
            run_time=1.1,
        )

        self.at("carries a gene")
        gene_lab = T("chosen gene", size=28, color=TEAL, weight=BOLD).next_to(vec, UP, buff=0.26)
        self.play(FadeIn(gene_lab, shift=DOWN * 0.1), vec.cargo.animate.scale(1.16), rate_func=there_and_back, run_time=0.7)
        self.play(FadeIn(gene_lab, shift=DOWN * 0.05), run_time=0.3)

        # Vector moves to the outside of the cell membrane and attaches (tangent, not overlapping).
        self.at("viruses naturally enter")
        attach_pos = np.array([-0.42, -0.35, 0.0])
        self.play(
            FadeOut(gene_lab, run_time=0.3),
            vec.animate.move_to(attach_pos),
            vec_lab.animate.move_to([attach_pos[0] - 0.65, attach_pos[1] - 1.25, 0]),
            run_time=1.6, rate_func=smooth,
        )

        # Simple cutaway: vesicle forms around entering vector and moves inside the cell (clear of nucleus).
        self.at("give them a chosen gene")
        vesicle = Circle(radius=0.84, fill_color=CELL_FILL, fill_opacity=0.25,
                         stroke_color=CELL_STROKE, stroke_width=4.0).move_to([1.38, -0.35, 0])
        enter_pos = np.array([1.38, -0.35, 0.0])
        self.play(
            vec.animate.scale(0.76).move_to(enter_pos),
            FadeIn(vesicle),
            FadeOut(vec_lab, run_time=0.4),
            run_time=1.4, rate_func=smooth,
        )

        # Cutaway releases TEAL bar visibly inside the cell (never naked gene crossing membrane).
        self.at("bring inside")
        released_gene = vec.cargo
        vec.remove(released_gene)
        self.add(released_gene)
        self.play(
            vec.shell.animate.set_stroke(opacity=0.35).set_fill(opacity=0.08).scale(1.25),
            FadeOut(vesicle, run_time=0.6),
            released_gene.animate.move_to([1.95, 0.72, 0]).scale(1.12),
            run_time=1.0, rate_func=smooth,
        )
        inside_lab = T("gene inside cell", size=28, color=TEAL, weight=BOLD).move_to([2.95, 2.22, 0])
        self.play(FadeIn(inside_lab, shift=UP * 0.08), FadeOut(vec.shell, run_time=0.4), run_time=0.55)
        self.remove(vec)
        self.finish()


class S03HsPackage(SpokenScene):
    def construct(self):
        # Start on Grade 7 badge so Hex is seen hopping to High school.
        badge = level_badge(0)
        tag = scope_tag("schematic")

        # Magnified schematic cross-section of the AMBER virus shell (design & packaging sequence).
        shell = make_vector(radius=2.15, with_gene=False, empty_viral=True).move_to([-0.2, -0.25, 0])
        old_blocks = shell.cargo
        old_lab = T("Virus-making genes", size=28, color=TEXT, weight=BOLD).next_to(shell, DOWN, buff=0.32)
        design_lab = T("Vector design", size=28, color=AMBER, weight=BOLD).move_to([-0.2, 2.55, 0])

        self.add(badge, tag, shell, old_lab, design_lab)

        self.at("researchers usually remove")
        hop_badge(self, badge, 1, run_time=0.6)

        # Slide the white-outlined viral-making genes out to the right and remove them.
        self.at("viral genes needed")
        self.play(
            old_blocks.animate.shift(RIGHT * 4.55),
            old_lab.animate.move_to([4.35, -1.25, 0]),
            run_time=1.6, rate_func=smooth,
        )
        # Cross out removed blocks cleanly.
        cross = VGroup(
            Line(old_blocks.get_corner(DL) + LEFT * 0.15, old_blocks.get_corner(UR) + RIGHT * 0.15, color=RED, stroke_width=5),
            Line(old_blocks.get_corner(UL) + LEFT * 0.15, old_blocks.get_corner(DR) + RIGHT * 0.15, color=RED, stroke_width=5),
        )
        self.at("cannot multiply")
        no_mult = T("cannot multiply", size=28, color=RED, weight=BOLD).move_to([4.35, 0.55, 0])
        self.play(Create(cross), FadeIn(no_mult, shift=UP * 0.1), run_time=0.9)

        # Prepare TEAL gene + adjoining reading-instructions segment at left.
        self.at("the chosen gene")
        self.play(FadeOut(old_blocks), FadeOut(cross), FadeOut(old_lab), FadeOut(no_mult), run_time=0.5)
        payload = make_gene_bar(length=1.75, height=0.40, color=TEAL, with_reader=True).move_to([-4.6, -0.25, 0])
        p_gene = payload.gene
        p_reader = payload.reader
        gene_lab = T("chosen gene", size=28, color=TEAL, weight=BOLD).next_to(p_gene, DOWN, buff=0.35)
        self.play(FadeIn(p_gene, shift=RIGHT * 0.12), FadeIn(gene_lab), run_time=0.7)

        self.at("instructions for reading")
        reader_lab = T("reading\ninstructions", size=24, color=TEAL).next_to(p_reader, UP, buff=0.25)
        self.play(FadeIn(p_reader, shift=RIGHT * 0.12), FadeIn(reader_lab), run_time=0.7)

        # Slide the whole set cleanly to the exact center of the AMBER shell interior.
        self.at("must fit inside")
        space_lab = T("limited space", size=28, color=AMBER, weight=BOLD).next_to(shell.shell, DOWN, buff=0.32)
        target_shift = shell.shell.get_center() - VGroup(p_reader, p_gene).get_center()
        self.play(
            FadeOut(gene_lab, run_time=0.25),
            FadeOut(reader_lab, run_time=0.25),
            p_gene.animate.shift(target_shift),
            p_reader.animate.shift(target_shift),
            FadeIn(space_lab),
            run_time=1.25, rate_func=smooth,
        )
        # Highlight the interior fit with a brief outline pulse.
        fit_ring = shell.shell.copy().set_stroke(GOLD, width=6).set_fill(opacity=0)
        fit_ring.scale(0.90)
        self.play(Create(fit_ring), run_time=0.7)
        self.play(FadeOut(fit_ring), run_time=0.5)
        self.finish()


class S04HsEntry(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Main target cell at center-left-ish/center, neighboring unmatched cell at right.
        cell = Ellipse(width=4.6, height=4.1, fill_color=CELL_FILL, fill_opacity=0.96,
                       stroke_color=CELL_STROKE, stroke_width=5.5).move_to([0.2, -0.45, 0])
        nuc = Circle(radius=0.98, fill_color=NUC_FILL, fill_opacity=1.0,
                     stroke_color=NUC_STROKE, stroke_width=3.0).move_to([0.95, -0.45, 0])
        mem_lab = T("membrane", size=28, color=CELL_STROKE, weight=BOLD).move_to([0.2, -2.85, 0])

        # Complementary triangular socket on target cell left boundary.
        socket_pos = np.array([-2.1, -0.45, 0.0])
        target_rec = Polygon(
            socket_pos + np.array([0.0, 0.24, 0.0]),
            socket_pos + np.array([0.26, 0.0, 0.0]),
            socket_pos + np.array([0.0, -0.24, 0.0]),
            fill_color=BG, fill_opacity=1.0, stroke_color=TEXT, stroke_width=3.5,
        )

        # Neighboring cell with unmatched square receptor at right.
        nb = Ellipse(width=2.9, height=3.3, fill_color=CELL_FILL, fill_opacity=0.88,
                     stroke_color=CELL_STROKE, stroke_width=4.0).move_to([4.75, -0.45, 0])
        nb_rec = Square(side_length=0.38, fill_color=BG, fill_opacity=1.0,
                        stroke_color=GREY, stroke_width=3.5).move_to([3.32, -0.45, 0])
        nb_lab = T("other cell", size=26, color=TEXT).move_to([4.75, -2.45, 0])

        # Naked TEAL DNA bar outside at left.
        naked = make_gene_bar(length=1.05, height=0.22, color=TEAL).move_to([-4.6, 0.9, 0])
        naked_lab = T("naked DNA", size=26, color=TEAL).next_to(naked, UP, buff=0.18)

        # Prepared AMBER vector with angular surface protrusions.
        vec = make_vector(radius=0.62, with_gene=True, with_protrusions=True).move_to([-4.6, -0.45, 0])

        self.add(badge, tag, cell, nuc, target_rec, mem_lab, naked, naked_lab, vec)

        # Membrane keeps most large molecules outside: naked DNA approaches and bounces back.
        self.at("keeps most large")
        self.play(
            naked.animate.move_to([-2.85, 0.72, 0]),
            naked_lab.animate.move_to([-2.85, 1.06, 0]),
            run_time=1.0, rate_func=smooth,
        )
        self.play(
            naked.animate.move_to([-4.35, 0.85, 0]),
            naked_lab.animate.move_to([-4.35, 1.19, 0]),
            run_time=1.0, rate_func=smooth,
        )

        # Vector protrusions bind to matching receptor on target cell.
        self.at("proteins on the vector")
        vec_lab = T("matching\nsurface proteins", size=24, color=AMBER, weight=BOLD).move_to([-4.1, -1.75, 0])
        self.play(FadeIn(vec_lab), run_time=0.5)

        self.at("bind to matching")
        bind_pos = np.array([-2.86, -0.45, 0.0])
        self.play(
            vec.animate.move_to(bind_pos),
            FadeOut(vec_lab, run_time=0.3),
            run_time=1.2, rate_func=smooth,
        )
        # Brief zoom-in ring at contact point to emphasize the match.
        ring = Circle(radius=0.45, stroke_color=GOLD, stroke_width=4.0, fill_opacity=0).move_to(socket_pos)
        self.play(Create(ring), run_time=0.5)
        self.play(FadeOut(ring), run_time=0.4)

        # Membrane curves inward and encloses the bound vector in a small vesicle (clear of nucleus).
        self.at("attach and enter")
        vesicle = Circle(radius=0.68, fill_color=CELL_FILL, fill_opacity=0.28,
                         stroke_color=CELL_STROKE, stroke_width=3.8).move_to([-1.12, -0.45, 0])
        self.play(
            vec.animate.scale(0.72).move_to([-1.12, -0.45, 0]),
            FadeIn(vesicle),
            run_time=1.3, rate_func=smooth,
        )

        # Neighboring cell with unmatched receptor: a second vector drifts past without attaching.
        self.at("researchers choose")
        vec2 = make_vector(radius=0.46, with_gene=True, with_protrusions=True).move_to([2.95, 1.85, 0])
        self.play(FadeIn(nb), FadeIn(nb_rec), FadeIn(nb_lab), FadeIn(vec2), run_time=0.5)

        self.at("enter the cells")
        no_match = T("no match", size=24, color=RED, weight=BOLD).move_to([4.75, 1.65, 0])
        self.play(
            vec2.animate.move_to([2.95, -2.55, 0]),
            FadeIn(no_match),
            run_time=1.6, rate_func=smooth,
        )
        self.finish()


class S05HsExpression(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Large cell cross-section filling most of the frame.
        cell = make_cell_cross_section(center=[0.3, -0.2, 0], rx=4.1, ry=2.65, nuc_r=1.35, with_host_dna=True)
        nuc_lab = T("nucleus", size=26, color=TEXT, weight=BOLD).next_to(cell.nucleus, DOWN, buff=0.14)
        vesicle = Circle(radius=0.68, fill_color=CELL_FILL, fill_opacity=0.28,
                         stroke_color=CELL_STROKE, stroke_width=3.5).move_to([-2.4, 0.35, 0])
        vec = make_vector(radius=0.48, with_gene=True, with_protrusions=False).move_to([-2.4, 0.35, 0])
        dna_bar = vec.cargo
        vec.remove(dna_bar)

        self.add(badge, tag, cell, vesicle, vec, dna_bar)

        # Cargo leaves the vesicle and TEAL DNA reaches the nucleus (move single bar directly).
        self.at("reaches the nucleus")
        self.play(
            FadeOut(vesicle, run_time=0.4),
            FadeOut(vec.shell, run_time=0.4),
            dna_bar.animate.move_to(cell.nucleus.get_center() + UP * 0.25).scale(1.1),
            FadeIn(nuc_lab),
            run_time=1.4, rate_func=smooth,
        )
        self.remove(vec)

        self.at("cell reads")
        self.play(dna_bar.animate.scale(1.12), rate_func=there_and_back, run_time=0.6)

        # Split nucleus view into two side-by-side insets: inserted vs separate (below badge zone y=1.7).
        self.at("some vectors insert")
        main_grp = VGroup(cell, nuc_lab, dna_bar)
        tp = TwoPanel("inserted", "separate", colors=(TEAL, AMBER), top=1.45, bottom=-2.35, gap=0.55, width=10.6, size=30)

        # Left inset: TEAL bar spliced into long GRAY host DNA strand.
        left_h1 = Line([-2.0, 0, 0], [-0.55, 0, 0], color=GREY, stroke_width=8)
        left_gene = make_gene_bar(length=1.1, height=0.24, color=TEAL).move_to([0, 0, 0])
        left_h2 = Line([0.55, 0, 0], [2.0, 0, 0], color=GREY, stroke_width=8)
        left_pic = VGroup(left_h1, left_gene, left_h2)
        tp.put(left_pic, "left")

        # Right inset: TEAL bar as a separate small loop beside the GRAY host DNA.
        right_host = Line([-1.8, -0.45, 0], [1.8, -0.45, 0], color=GREY, stroke_width=8)
        right_loop = RoundedRectangle(corner_radius=0.35, width=1.45, height=0.72,
                                      stroke_color=TEAL, stroke_width=6.0, fill_opacity=0).move_to([0, 0.55, 0])
        right_pic = VGroup(right_host, right_loop)
        tp.put(right_pic, "right")

        self.play(FadeOut(main_grp, run_time=0.35), FadeIn(tp), FadeIn(left_pic), run_time=0.7)

        self.at("others leave it separate")
        self.play(FadeIn(right_pic), run_time=0.7)

        # Collapse back to one nucleus.
        self.at("the cell sends")
        self.play(FadeOut(tp), FadeOut(left_pic), FadeOut(right_pic), FadeIn(main_grp), run_time=0.65)

        # Solid TEAL DNA stays inside the nucleus; thin TEAL working copy emerges to cytoplasm.
        self.at("working copy out")
        wcopy = make_working_copy(length=1.10, color=TEAL).move_to(cell.nucleus.get_center() + UP * 0.15)
        wc_lab = T("Working copy", size=26, color=TEAL, weight=BOLD).move_to([-1.65, 0.92, 0])
        self.play(FadeIn(wcopy), run_time=0.3)
        self.play(
            wcopy.animate.move_to([-1.65, 0.32, 0]),
            FadeIn(wc_lab, shift=UP * 0.08),
            run_time=1.25, rate_func=smooth,
        )

        # Simple PURPLE protein symbol assembled in the cytoplasm.
        self.at("build the chosen protein")
        prot = make_protein(scale=1.25, color=PURPLE).move_to([-1.65, -0.52, 0])
        prot_lab = T("chosen protein", size=26, color=PURPLE, weight=BOLD).move_to([-1.55, -1.25, 0])
        self.play(FadeIn(prot, scale=0.4), FadeIn(prot_lab, shift=DOWN * 0.08), run_time=0.9)
        self.finish()


class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Keep the dish visible at center-left as context.
        dish = make_dish(radius=2.15, center=[-0.9, -0.25, 0], cell_scale=1.0)
        self.add(badge, tag, dish)

        # 1. Geneticist: TEAL gene strip + mini AMBER vector.
        self.at("geneticists")
        g1_vec = make_vector(radius=0.36, with_gene=True, gene_length=0.42)
        g1_strip = make_gene_bar(length=1.1, height=0.22, color=TEAL)
        g1_icon = VGroup(g1_vec, g1_strip).arrange(RIGHT, buff=0.18).move_to([3.4, 0.25, 0])
        g1_lab = T("geneticist", size=30, color=TEXT, weight=BOLD).next_to(g1_icon, DOWN, buff=0.28)
        g1 = VGroup(g1_icon, g1_lab)
        self.play(FadeIn(g1, scale=0.8), run_time=0.55)
        self.wait(1.3)
        self.play(FadeOut(g1), run_time=0.35)

        # 2. Physician: vial holding a TEAL gene strip + mini AMBER vector.
        self.at("physicians")
        vial_body = RoundedRectangle(corner_radius=0.14, width=0.85, height=1.25,
                                     stroke_color=TEXT, stroke_width=3.5, fill_color=CELL_FILL, fill_opacity=0.6)
        vial_cap = Rectangle(width=0.55, height=0.22, fill_color=GREY, fill_opacity=0.9,
                             stroke_color=TEXT, stroke_width=2.5).next_to(vial_body, UP, buff=0.0)
        vial_gene = make_gene_bar(length=0.52, height=0.16, color=TEAL).move_to(vial_body.get_center() + DOWN * 0.15)
        vial_vec = make_vector(radius=0.24, with_gene=False).move_to(vial_body.get_center() + UP * 0.22)
        g2_icon = VGroup(vial_body, vial_cap, vial_gene, vial_vec).move_to([3.4, 0.25, 0])
        g2_lab = T("physician", size=30, color=TEXT, weight=BOLD).next_to(g2_icon, DOWN, buff=0.28)
        g2 = VGroup(g2_icon, g2_lab)
        self.play(FadeIn(g2, scale=0.8), run_time=0.55)
        self.wait(1.2)
        self.play(FadeOut(g2), run_time=0.35)

        # 3. Neuroscientist: schematic nerve cell with small white tag (NO green glow).
        self.at("neuroscientists")
        soma = Circle(radius=0.42, fill_color=CELL_FILL, fill_opacity=0.95, stroke_color=CELL_STROKE, stroke_width=3.5)
        axon = Line(soma.get_right(), soma.get_right() + RIGHT * 1.15, color=CELL_STROKE, stroke_width=4.0)
        br1 = Line(axon.get_end(), axon.get_end() + UR * 0.36, color=CELL_STROKE, stroke_width=3.0)
        br2 = Line(axon.get_end(), axon.get_end() + DR * 0.36, color=CELL_STROKE, stroke_width=3.0)
        wtag = Square(side_length=0.18, fill_color=TEXT, fill_opacity=1.0, stroke_color=TEXT, stroke_width=1.5).move_to(soma.get_center() + UP * 0.18)
        n_vec = make_vector(radius=0.22, with_gene=True).next_to(soma, LEFT, buff=0.18)
        g3_icon = VGroup(soma, axon, br1, br2, wtag, n_vec).move_to([3.4, 0.25, 0])
        g3_lab = T("neuroscientist", size=30, color=TEXT, weight=BOLD).next_to(g3_icon, DOWN, buff=0.28)
        g3 = VGroup(g3_icon, g3_lab)
        self.play(FadeIn(g3, scale=0.8), run_time=0.55)
        self.wait(0.85)
        self.play(FadeOut(g3), dish.animate.move_to([0.0, -0.25, 0]).scale(1.12), run_time=0.65)
        self.finish()


class S07ColReadout(SpokenScene):
    def construct(self):
        # Start on High school badge so Hex hops to College.
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Carry cell cross-section from s05 with TEAL DNA and PURPLE protein already made.
        cell = make_cell_cross_section(center=[0.3, -0.2, 0], rx=3.8, ry=2.45, nuc_r=1.25)
        dna_bar = make_gene_bar(length=1.1, height=0.22, color=TEAL).move_to(cell.nucleus.get_center())
        wcopy = make_working_copy(length=1.0, color=TEAL).move_to([-1.85, 0.35, 0])
        prot = make_protein(scale=1.35, color=PURPLE).move_to([-1.85, -0.55, 0])
        cell_grp = VGroup(cell, dna_bar, wcopy, prot)
        self.add(badge, tag, cell_grp)

        self.at("when cells use")
        hop_badge(self, badge, 2, run_time=0.6)
        self.play(
            dna_bar.animate.scale(1.12),
            wcopy.animate.move_to([-1.85, 0.05, 0]),
            prot.animate.scale(1.10),
            rate_func=there_and_back, run_time=1.6,
        )

        self.at("we call that")
        expr_lab = T("gene expression", size=32, color=PURPLE, weight=BOLD).move_to([0.3, 2.75, 0])
        self.play(
            FadeIn(expr_lab, shift=UP * 0.1, rate_func=smooth),
            prot.animate(rate_func=there_and_back).scale(1.15),
            run_time=0.7,
        )

        # Transition to full dish with PURPLE proteins in a subset of cells; white stain added to EVERY cell.
        self.at("a stain binds")
        high_prot = (0, 1, 2, 3, 5, 7, 9, 10, 11, 13)
        dish_pre = make_dish(radius=2.55, center=[0.3, -0.2, 0], protein_indices=high_prot, stained=False)
        dish_stained = make_dish(radius=2.55, center=[0.3, -0.2, 0], protein_indices=high_prot, stained=True)
        stain_lab = T("stain (white dots)", size=26, color=TEXT).move_to([-4.2, -0.2, 0])
        self.play(FadeOut(cell_grp), FadeOut(expr_lab), FadeIn(dish_pre), run_time=0.65)
        self.play(FadeIn(dish_stained.stains), FadeIn(stain_lab), run_time=0.8)

        # Illuminate the whole dish once: cells with enough stained PURPLE proteins emit GREEN light.
        self.at("under special light")
        dish_lit = make_dish(radius=2.55, center=[0.3, -0.2, 0], glowing_indices=high_prot, protein_indices=high_prot, stained=True)
        light_sweep(self, dish_pre.rim, color=TEAL, run_time=0.95)

        self.at("cells with enough")
        glow_lab = T("emitted light", size=26, color=SIG_GREEN, weight=BOLD).move_to([4.5, -0.2, 0])
        self.play(
            FadeOut(dish_pre),
            FadeOut(dish_stained.stains),
            FadeIn(dish_lit),
            FadeIn(glow_lab),
            run_time=0.65,
        )
        self.finish()


class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        # Starting dish assumed to have NO chosen protein (no PURPLE symbols, no negative stain claim).
        start_dish = make_dish(radius=2.35, center=[0.3, -0.15, 0], glowing_indices=(), protein_indices=(), stained=False)
        assumed_lab = T("Assumed: no chosen protein", size=30, color=TEXT, weight=BOLD).move_to([0.3, 2.75, 0])
        self.add(badge, tag, start_dish, assumed_lab)

        self.at("suppose that protein")
        self.play(start_dish.animate.scale(1.06), rate_func=there_and_back, run_time=1.8)

        # Replace with the countable 10x10 grid (initially all gray).
        self.at("now 70")
        grid_dark = make_grid_10x10(center=[0.3, 0.25, 0], cell_r=0.175, pitch=0.43, glow_mask=GLOW_MASK, glow_on=False)
        grid_lit = make_grid_10x10(center=[0.3, 0.25, 0], cell_r=0.175, pitch=0.43, glow_mask=GLOW_MASK, glow_on=True)
        self.play(FadeOut(start_dish), FadeOut(assumed_lab), FadeIn(grid_dark), run_time=0.45)

        # Light up exactly 70 cells in GREEN (fixed seed rng(7)).
        anims = []
        for i, m in enumerate(grid_dark.cells):
            if GLOW_MASK[i]:
                anims.append(m.animate.set_fill(SIG_GREEN, opacity=0.88).set_stroke(SIG_GREEN, width=2.0))
        self.play(*anims, run_time=1.0)

        # Bracket spans the whole 100-cell grid.
        self.at("100 cells")
        br = Brace(grid_dark.cells, RIGHT, color=TEXT, buff=0.22)
        count_lab = T("70 of 100 glow", size=30, color=SIG_GREEN, weight=BOLD).next_to(br, RIGHT, buff=0.22)
        self.play(Create(br), FadeIn(count_lab, shift=RIGHT * 0.1), run_time=0.8)

        # Predict question in the bottom band (matches S09Pause verbatim).
        self.at("does that prove")
        q = question_card(PREDICT_Q, y=BOTTOM_Y + 0.12, size=32, color=GOLD)
        self.play(FadeIn(q.question, shift=UP * 0.1), run_time=0.7)
        self.finish()


class S09Pause(PredictPause):
    QUESTION = PREDICT_Q
    CARD = {"y": BOTTOM_Y + 0.12, "size": 32}
    RING_AT = (5.75, -1.95, 0)
    SECONDS = 4.5

    def backdrop(self):
        tag = scope_tag("schematic")
        grid = make_grid_10x10(center=[0.3, 0.25, 0], cell_r=0.175, pitch=0.43, glow_mask=GLOW_MASK, glow_on=True)
        br = Brace(grid.cells, RIGHT, color=TEXT, buff=0.22)
        count_lab = T("70 of 100 glow", size=30, color=SIG_GREEN, weight=BOLD).next_to(br, RIGHT, buff=0.22)
        return VGroup(tag, grid, br, count_lab)


class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        # Carry exact 10x10 grid from S08/S09.
        grid = make_grid_10x10(center=[-0.6, 0.35, 0], cell_r=0.165, pitch=0.40, glow_mask=GLOW_MASK, glow_on=True)
        self.add(badge, tag, grid)

        # Build "(70 ÷ 100) × 100 = 70%" piece by piece on the spoken arithmetic.
        eq_y = -2.45
        self.at("70 divided by")
        green_rings = VGroup(*[
            Circle(radius=0.19, stroke_color=GOLD, stroke_width=2.5, fill_opacity=0).move_to(grid.cells[i].get_center())
            for i in range(100) if GLOW_MASK[i]
        ])
        t1 = M("(70", size=34, color=SIG_GREEN)
        t2 = M("÷ 100)", size=34, color=TEXT)
        t3 = M("× 100", size=34, color=TEXT)
        t4 = M("= 70%", size=34, color=SIG_GREEN)
        eq = VGroup(t1, t2, t3, t4).arrange(RIGHT, buff=0.16).move_to([-0.6, eq_y, 0])
        self.play(FadeIn(green_rings), FadeIn(t1), run_time=0.65)

        total_box = SurroundingRectangle(grid.cells, color=TEXT, stroke_width=3.0, buff=0.12)
        self.play(Create(total_box), FadeIn(t2), run_time=0.75)

        self.at("times 100")
        self.play(FadeIn(t3), run_time=0.55)

        self.at("gives 70")
        self.play(FadeIn(t4), run_time=0.65)

        self.at("detectable stain signal")
        sig_lab = T("Stain signal detected", size=28, color=SIG_GREEN, weight=BOLD).next_to(grid.cells, RIGHT, buff=0.55)
        self.play(FadeIn(sig_lab, shift=RIGHT * 0.1), run_time=0.7)

        # Clear equation and traces first so nothing smears or collides during the transition.
        self.at("some dark cells")
        self.play(
            FadeOut(green_rings),
            FadeOut(total_box),
            FadeOut(eq),
            FadeOut(sig_lab),
            run_time=0.35,
        )

        grid_mini = grid.copy().scale(0.48).move_to([-4.6, -1.25, 0])
        deliv_q = T("delivery: ?", size=26, color=GOLD, weight=BOLD).next_to(grid_mini, DOWN, buff=0.2)

        # Zoom into one gray cell as a separate schematic possibility labeled "Possible".
        cell = make_cell_cross_section(center=[1.35, -0.25, 0], rx=2.95, ry=2.25, nuc_r=0.98)
        dna_bar = make_gene_bar(length=0.95, height=0.20, color=TEAL).move_to(cell.nucleus.get_center())
        poss_lab = T("Possible", size=30, color=GOLD, weight=BOLD).move_to([1.35, 2.55, 0])
        no_glow_lab = T("stays gray", size=26, color=TEXT, weight=BOLD).move_to([1.35, -2.85, 0])

        self.play(
            Transform(grid, grid_mini),
            FadeIn(deliv_q),
            FadeIn(cell),
            FadeIn(dna_bar),
            FadeIn(poss_lab),
            run_time=0.85,
        )

        # Only a few PURPLE proteins made, with white stain dots, NO GREEN light.
        self.at("make too little")
        p1 = make_protein(scale=0.85, color=PURPLE).move_to([-0.55, 0.35, 0])
        p2 = make_protein(scale=0.85, color=PURPLE).move_to([-0.45, -0.65, 0])
        s1 = make_stain_dot(radius=0.06).move_to(p1.get_top())
        s2 = make_stain_dot(radius=0.06).move_to(p2.get_top())
        self.play(FadeIn(p1), FadeIn(p2), FadeIn(s1), FadeIn(s2), FadeIn(no_glow_lab), run_time=0.9)
        self.finish()


class S11GradVectorControl(SpokenScene):
    def construct(self):
        # Start on College badge so Hex hops to Graduate.
        badge = level_badge(2)
        tag = scope_tag("schematic")

        # Treated dish moves left; Vector control dish grows at right.
        high_prot = (0, 1, 2, 3, 5, 7, 9, 10, 11, 13)
        treated = make_dish(radius=1.95, center=[-3.1, -0.35, 0], glowing_indices=high_prot, protein_indices=high_prot, stained=True)
        tr_lab = T("Treated dish", size=26, color=TEXT, weight=BOLD).next_to(treated, UP, buff=0.22)

        ctrl_empty = make_dish(radius=1.95, center=[2.8, -0.35, 0], glowing_indices=(), protein_indices=(), stained=False)
        ctrl_lab = T("Vector control", size=28, color=AMBER, weight=BOLD).next_to(ctrl_empty, UP, buff=0.22)

        self.add(badge, tag, treated, tr_lab)

        self.at("staying a matching")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("called a control")
        self.play(FadeIn(ctrl_empty, scale=0.85), FadeIn(ctrl_lab), run_time=0.8)

        # Show otherwise identical AMBER vector with NO TEAL chosen-gene bar delivering.
        self.at("same vector without")
        empty_vec = make_vector(radius=0.45, with_gene=False, with_protrusions=True).move_to([0.35, 1.45, 0])
        no_gene_lab = T("no chosen gene", size=24, color=AMBER).next_to(empty_vec, UP, buff=0.14)
        self.play(FadeIn(empty_vec), FadeIn(no_gene_lab), run_time=0.45)
        self.play(empty_vec.animate.move_to([2.8, -0.35, 0]), run_time=1.0, rate_func=smooth)
        self.play(FadeOut(empty_vec), FadeOut(no_gene_lab), run_time=0.35)

        # Apply same white stain dots and illumination sweep; control stays dark.
        self.at("its cells should stay dark")
        ctrl_stained = make_dish(radius=1.95, center=[2.8, -0.35, 0], glowing_indices=(), protein_indices=(), stained=True)
        exp_lab = T("Expected", size=28, color=TEXT, weight=BOLD).next_to(ctrl_empty, DOWN, buff=0.22)
        self.add(ctrl_stained.stains)
        light_sweep(self, ctrl_empty.rim, color=TEAL, run_time=0.75)
        self.play(FadeIn(exp_lab), run_time=0.35)

        # Cut (no animated switch-on!) to hypothetical failed snapshot outlined in RED.
        self.at("if they glow")
        ctrl_fail = make_dish(radius=1.95, center=[2.8, -0.35, 0], glowing_indices=(1, 4, 6, 10, 12),
                              protein_indices=(), stained=True, outline_color=RED, outline_width=6.0)
        fail_lab = T("If control fails", size=28, color=RED, weight=BOLD).next_to(ctrl_fail, DOWN, buff=0.22)
        self.remove(ctrl_empty, ctrl_stained.stains, exp_lab)
        self.add(ctrl_fail, fail_lab)
        self.wait(1.75)

        # Cut back to expected dark snapshot.
        self.remove(ctrl_fail, fail_lab)
        self.add(ctrl_empty, ctrl_stained.stains, exp_lab)
        self.finish()


class S12GradDetectionControl(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Treated dish stays at left.
        high_prot = (0, 1, 2, 3, 5, 7, 9, 10, 11, 13)
        treated = make_dish(radius=1.95, center=[-3.1, -0.35, 0], glowing_indices=high_prot, protein_indices=high_prot, stained=True)
        treated_q = make_dish(radius=1.95, center=[-3.1, -0.35, 0], glowing_indices=high_prot, protein_indices=high_prot, stained=True, q_on_dark=True)
        tr_lab = T("Treated dish", size=26, color=TEXT, weight=BOLD).next_to(treated, UP, buff=0.22)

        # Right: Known protein control dish (PURPLE proteins present).
        all_idx = tuple(range(len(DISH_OFFSETS)))
        kp_pre = make_dish(radius=1.95, center=[2.8, -0.35, 0], glowing_indices=(), protein_indices=all_idx, stained=False)
        kp_lab = T("Known protein control", size=28, color=PURPLE, weight=BOLD).next_to(kp_pre, UP, buff=0.22)

        self.add(badge, tag, treated, tr_lab, kp_pre, kp_lab)

        self.at("stain cells known")
        kp_stained = make_dish(radius=1.95, center=[2.8, -0.35, 0], glowing_indices=(), protein_indices=all_idx, stained=True)
        self.play(FadeIn(kp_stained.stains, lag_ratio=0.08), run_time=1.4)

        # Expected: glows GREEN under illumination.
        self.at("they should glow")
        kp_lit = make_dish(radius=1.95, center=[2.8, -0.35, 0], glowing_indices=all_idx, protein_indices=all_idx, stained=True)
        exp_lab = T("Expected", size=28, color=SIG_GREEN, weight=BOLD).next_to(kp_lit, DOWN, buff=0.22)
        light_sweep(self, kp_pre.rim, color=TEAL, run_time=0.75)
        self.remove(kp_pre, kp_stained.stains)
        self.add(kp_lit, exp_lab)

        # Cut to hypothetical failed snapshot (PURPLE protein + stain present, NO GREEN, RED outline);
        # while shown, treated dish gray cells gain a "?".
        self.at("if they stay dark")
        kp_fail = make_dish(radius=1.95, center=[2.8, -0.35, 0], glowing_indices=(), protein_indices=all_idx,
                            stained=True, outline_color=RED, outline_width=6.0)
        fail_lab = T("If control fails", size=28, color=RED, weight=BOLD).next_to(kp_fail, DOWN, buff=0.22)
        self.remove(kp_lit, exp_lab, treated)
        self.add(kp_fail, fail_lab, treated_q)
        self.wait(1.9)

        # Cut back to expected glowing control and remove question marks before next scene.
        self.remove(kp_fail, fail_lab, treated_q)
        self.add(kp_lit, exp_lab, treated)
        self.finish()


class S13GradDna(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Separate schematic possible outcome labeled "If DNA detected" (not the treated dish).
        title = T("If DNA detected", size=32, color=TEXT, weight=BOLD).move_to([0.3, 2.75, 0])
        cell = make_cell_cross_section(center=[0.3, -0.25, 0], rx=3.65, ry=2.45, nuc_r=1.28, with_host_dna=True)
        dna_bar = make_gene_bar(length=1.15, height=0.24, color=TEAL).move_to(cell.nucleus.get_center() + UP * 0.32)
        nuc_lab = T("nucleus", size=26, color=TEXT).next_to(cell.nucleus, DOWN, buff=0.14)
        self.add(badge, tag, title, cell, dna_bar, nuc_lab)

        # Neutral white outline circles the TEAL delivered gene inside the nucleus.
        self.at("inside a dark cell")
        probe_ring = Circle(radius=0.82, stroke_color=TEXT, stroke_width=4.5, fill_opacity=0).move_to(dna_bar.get_center())
        arrived_lab = T("gene arrived", size=28, color=TEAL, weight=BOLD).move_to([-4.80, -0.25, 0])
        self.play(Create(probe_ring), FadeIn(arrived_lab, shift=RIGHT * 0.1), run_time=1.0)

        self.at("even if the protein")
        no_prot = T("no GREEN signal", size=26, color=TEXT, weight=BOLD).move_to([0.3, -3.05, 0])
        self.play(FadeIn(no_prot, shift=UP * 0.08), run_time=0.8)
        self.finish()


class S14GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        vec = make_vector(radius=0.72, with_gene=True, with_protrusions=True).move_to([-3.2, -0.15, 0])
        vec_lab = T("viral vector", size=28, color=AMBER, weight=BOLD).next_to(vec, DOWN, buff=0.25)
        self.add(badge, tag, vec, vec_lab)

        # 1. Induced pluripotent stem cells: gray colony of round cells with TEAL delivered instructions.
        self.at("induced pluripotent")
        col_offsets = [(0, 0), (0.62, 0.25), (-0.58, 0.28), (0.35, -0.52), (-0.38, -0.48), (0.04, 0.62)]
        colony = VGroup()
        for ox, oy in col_offsets:
            c = Circle(radius=0.34, fill_color=CELL_FILL, fill_opacity=0.95, stroke_color=CELL_STROKE, stroke_width=2.8).move_to([ox, oy, 0])
            g = make_gene_bar(length=0.30, height=0.08, color=TEAL).move_to([ox, oy, 0])
            colony.add(VGroup(c, g))
        colony.move_to([2.4, 0.2, 0])
        c_lab = T("induced pluripotent\nstem cells", size=28, color=TEXT, weight=BOLD).next_to(colony, DOWN, buff=0.26)
        c_grp = VGroup(colony, c_lab)
        self.play(FadeIn(c_grp, scale=0.8), run_time=0.6)
        self.wait(1.3)
        self.play(FadeOut(c_grp), run_time=0.3)

        # 2. Optogenetics: gray cell membrane with a PURPLE light-sensitive protein and a single light pulse.
        self.at("optogenetics")
        mem = Line([0.6, 0.0, 0], [4.3, 0.0, 0], color=CELL_STROKE, stroke_width=8.0)
        prot = make_protein(scale=1.25, color=PURPLE).move_to([2.45, 0.0, 0])
        pulse_ray = Arrow([1.55, 1.35, 0], [2.32, 0.32, 0], color=GOLD, stroke_width=5.0, buff=0.05)
        o_lab = T("optogenetics", size=28, color=TEXT, weight=BOLD).move_to([2.45, -1.05, 0])
        o_grp = VGroup(mem, prot, pulse_ray, o_lab)
        self.play(FadeIn(mem), FadeIn(prot), GrowArrow(pulse_ray), FadeIn(o_lab), run_time=0.7)
        self.wait(0.75)
        self.play(FadeOut(o_grp), run_time=0.35)
        self.finish()


class S15Close(SpokenScene):
    def construct(self):
        # Corner badge expands into full HopLadder at frame left (here=3).
        badge = level_badge(3)
        lad = HopLadder(
            [dict(level=LEVEL_NAMES[i]) for i in range(4)],
            here=3, x=-5.95, y_bottom=-2.25, spacing=1.22, text_w=5.95,
            hex_h=0.58, level_size=22, title_size=22, note_size=22,
        )
        # Replay cell pathway at frame right (no GREEN light, no extra labels).
        cell = make_cell_cross_section(center=[3.55, -0.25, 0], rx=2.35, ry=1.95, nuc_r=0.84)
        vec = make_vector(radius=0.44, with_gene=True, with_protrusions=True).move_to([0.60, -0.25, 0])

        self.add(badge, cell, vec)
        self.play(ReplacementTransform(badge, lad), run_time=0.55)

        # Rung 0: "engineered"
        self.at("engineered")
        f0 = lad.fill(0, RUNG_TITLES[0])
        self.play(FadeIn(f0, shift=RIGHT * 0.1), run_time=0.45)

        # Rung 1: "carry" — vector attaches and enters cell.
        self.at("carry")
        f1 = lad.fill(1, RUNG_TITLES[1])
        self.play(
            FadeIn(f1, shift=RIGHT * 0.1),
            vec.animate.scale(0.85).move_to([2.05, -0.25, 0]),
            run_time=0.8, rate_func=smooth,
        )

        # Rung 2: "gene" — releases TEAL DNA into nucleus (move vec.cargo directly, no duplicate).
        self.at("gene")
        f2 = lad.fill(2, RUNG_TITLES[2])
        dna_bar = vec.cargo
        self.play(
            FadeIn(f2, shift=RIGHT * 0.1),
            FadeOut(vec.shell),
            FadeOut(vec.protrusions),
            dna_bar.animate.move_to(cell.nucleus.get_center()),
            run_time=0.7, rate_func=smooth,
        )

        # Rung 3: "cells" — thin TEAL working copy emerges to cytoplasm.
        self.at("cells")
        f3 = lad.fill(3, RUNG_TITLES[3])
        wcopy = make_working_copy(length=0.80, color=TEAL).move_to(cell.nucleus.get_center())
        self.play(
            FadeIn(f3, shift=RIGHT * 0.1),
            wcopy.animate.move_to([2.05, 0.28, 0]),
            run_time=0.8, rate_func=smooth,
        )

        # PURPLE protein builds in the cytoplasm.
        self.at("build its protein")
        prot = make_protein(scale=1.10, color=PURPLE).move_to([2.05, -0.55, 0])
        self.play(FadeIn(prot, scale=0.4), run_time=0.75)
        self.finish()


class S16End(EndCard):
    LINE = "Engineered viruses carry a chosen gene into cells, so the cells can build its protein."
