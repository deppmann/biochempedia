# =============================================================================
# Cre-lox, From DNA Tags to Controls  (method-cre-lox-ladder)
# =============================================================================
# COLOUR MAP (fixed for the entire film, one concept per colour):
#   DNA_COL      = WHITE     chromosome DNA (incl. Cre gene segment, ref lines, control gene)
#   GENE_COL     = BLUE      target gene present on chromosome (presence only) & intact-DNA test signal
#   LOX_COL      = YELLOW    loxP directional tags (right-pointing chevrons)
#   CRE_COL      = GREEN     Cre recombinase enzyme (and scissors icon in Grade 7 analogy)
#   CHOSEN_COL   = TEAL      chosen cell type
#   OTHER_COL    = GREY      other tissue cell types
#   GROWTH_COL   = #A678F0   cell-growth readout (Graduate s10 only)
#   REPORTER_COL = #F078B6   inherited reporter mark (s12 only)
#   FLP_COL      = #F2994A   Flp activity history (s12 only)
#   WARN_COL     = RED       failure or unintended effect (extra/missed deletion, changed growth)
#   GOLD         = #D4A843   HopLadder / level badge active rung & level name, question card
#
# CARRIED WORLD:
#   A schematic cross-section of a tissue slice (cluster of rounded TEAL chosen cells nested
#   among polygonal GREY other cells, deterministic layout with seed 7) and a schematic
#   horizontal WHITE chromosome strip carrying a BLUE target gene block (flanked by two
#   right-pointing YELLOW loxP chevrons when floxed, or rejoined with ONE YELLOW chevron
#   after deletion).
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
#   s00_g7_hook       BLUE gene bars illuminate across all TEAL & GREY cells; highlight ring & '?' select TEAL cluster.
#   s02_g7_analogy    Tissue shifts left; center strip is snipped by GREEN scissors, BLUE+loxP curls into a loop and exits, WHITE strip rejoins with 1 YELLOW mark; then TEAL cells alone lose their BLUE bars.
#   s03_hs_floxed     Hex hops 0->1; zoom into intact GREY cell's chromosome; two right-pointing YELLOW chevrons slide in; dashed bracket marks excised stretch; solid bracket names 'floxed'.
#   s04_hs_cre        TEAL switch toggles ON Cre driver to produce GREEN Cre; Cre brings loxP chevrons together, loops out BLUE+1 loxP circle, rejoins WHITE strip with 1 YELLOW chevron.
#   s05_hs_uses       CUT.
#   s06_col_readout   Hex hops 1->2; 2-column layout with painted DNA gel plate + slim horizontal percent bar; 3 intact chromosomes step 'untouched' band & bar to 100%; 2 deleted stop outside; dashed arrow links band to 100% tick.
#   s07_col_predict   10x10 schematic grid (80 GREY + 20 TEAL, all with BLUE dots); 'whole' lane & bar masked with '?'; GREEN Cre sweeps 2 TEAL rows; question card enters.
#   s09_col_answer    Question card clears; both '?' lift simultaneously -> 'whole' 80% band & bar 'whole: 80%'; equations '100 - 20 = 80' and '80 / 100 = 80%' build; bracket compares 100% vs 80% bands.
#   s09b_col_sort     20 empty TEAL cells funnel into sorted tube; 'sorted' trace band & bar shrinks 80% -> near 0%; bottom row of equal WHITE 'control' bands reveals across all 3 lanes with check mark.
#   s10_grad_controls Hex hops 2->3; calm two-panel layout ('floxed-only', 'Cre-only') with shared dashed 'untouched growth' line; PURPLE growth bars match line; dashed RED 'failed control' bars appear.
#   s11_grad_limit    Schematic tissue slice with ~5 missed TEAL (intact BLUE from frame 0) & ~5 stray left-side GRAY (Cre flash -> deleted + solid RED 'extra deletion'); dashed RED 'missed deletion'; pointers to 'DNA test: check each group'.
#   s12_grad_methods  CUT.
#   s13_close         Corner badge grows into full HopLadder at left (here=Graduate) beside matching patch tissue slice (no PINK/ORANGE); 4 rung titles fill sequentially on spoken cues.
# =============================================================================

from bp_parts import *
from bp_ladder import HopLadder
from pathlib import Path
from PIL import Image

# Concept colour aliases
DNA_COL = WHITE
GENE_COL = BLUE
LOX_COL = YELLOW
CRE_COL = GREEN
CHOSEN_COL = TEAL
OTHER_COL = GREY
GROWTH_COL = "#A678F0"
REPORTER_COL = "#F078B6"
FLP_COL = "#F2994A"
WARN_COL = RED

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# -----------------------------------------------------------------------------
# Level badge (identical size and position in every scene after TitleCard)
# -----------------------------------------------------------------------------
def level_badge(level_index):
    """Mini HopLadder inside x -6.3..-3.6, y 1.7..3.5 with level name to its right in GOLD."""
    x = -5.92
    y_bot = 1.98
    spacing = 0.38
    half = 0.21
    top = y_bot + 3 * spacing

    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, top + 0.28, 0],
             color=TEXT, stroke_width=3)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=4)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line([x - half * 0.85, y_bot + level_index * spacing, 0],
                     [x + half * 0.85, y_bot + level_index * spacing, 0],
                     color=GOLD, stroke_width=5)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.38)
    hx.move_to([x, y_bot + level_index * spacing + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.22, (y_bot + top) / 2, 0], aligned_edge=LEFT)

    badge = VGroup(rails, rungs, gold_rung, hx, label)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold_rung = gold_rung
    badge.hex = hx
    badge.label = label
    badge.x = x
    badge.y_bot = y_bot
    badge.spacing = spacing
    badge.level_index = level_index
    return badge


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hex hops up one rung in a short arc, gold moves up, label swaps, gentle scale pulse once."""
    new_y = badge.y_bot + new_level * badge.spacing
    new_hex_pos = np.array([badge.x, new_y + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([badge.x + 0.21 + 0.22, badge.y_bot + 1.5 * badge.spacing, 0], aligned_edge=LEFT)

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(new_hex_pos),
        badge.gold_rung.animate.move_to([badge.x, new_y, 0]),
        swap(badge.label, new_label, run_time=run_time),
        run_time=run_time,
    )
    badge.label = new_label
    badge.level_index = new_level
    scene.play(
        badge.hex.animate.scale(1.25),
        rate_func=there_and_back,
        run_time=0.22,
    )


# -----------------------------------------------------------------------------
# Shared schematic builders (deterministic, fixed seed)
# -----------------------------------------------------------------------------
def make_chevron(height=0.42, color=LOX_COL, stroke_width=4):
    """A crisp right-pointing loxP chevron."""
    h = height / 2
    w = height * 0.45
    chev = Polygon(
        [-w * 0.6, h, 0],
        [w * 0.6, 0, 0],
        [-w * 0.6, -h, 0],
        [-w * 0.12, 0, 0],
        color=color,
        stroke_width=stroke_width * 0.4,
        fill_color=color,
        fill_opacity=1.0,
    )
    return chev


def make_scissors(scale=0.55, color=CRE_COL):
    """Simple geometric scissors icon (no molecular structure)."""
    r1 = Circle(radius=0.18 * scale, color=color, stroke_width=4).move_to([-0.32 * scale, 0.22 * scale, 0])
    r2 = Circle(radius=0.18 * scale, color=color, stroke_width=4).move_to([-0.32 * scale, -0.22 * scale, 0])
    b1 = Line([-0.16 * scale, 0.14 * scale, 0], [0.58 * scale, -0.22 * scale, 0], color=color, stroke_width=4.5)
    b2 = Line([-0.16 * scale, -0.14 * scale, 0], [0.58 * scale, 0.22 * scale, 0], color=color, stroke_width=4.5)
    pivot = Dot([0.08 * scale, 0, 0], radius=0.045 * scale, color=TEXT)
    return VGroup(r1, r2, b1, b2, pivot)


def make_cre_enzyme(scale=0.55, color=CRE_COL):
    """Simple geometric Cre enzyme shape (pac-man wedge clamp) distinct from a molecule."""
    body = AnnularSector(
        inner_radius=0,
        outer_radius=0.42 * scale,
        angle=TAU * 0.80,
        start_angle=TAU * 0.10,
        fill_color=color,
        fill_opacity=0.88,
        stroke_color=TEXT,
        stroke_width=2,
    )
    return body


def make_chromosome(width=5.4, gene_w=1.7, height=0.22, floxed=False, deleted=False,
                    gene_label=None, show_lox_left=True, show_lox_right=True):
    """Horizontal WHITE chromosome strip with optional BLUE gene and YELLOW loxP chevrons."""
    g = VGroup()
    if deleted:
        strip = RoundedRectangle(corner_radius=0.06, width=width * 0.72, height=height,
                                 fill_color=DNA_COL, fill_opacity=0.92, stroke_width=0)
        chev = make_chevron(height=height * 2.1, color=LOX_COL).move_to(strip.get_center())
        g.add(strip, chev)
        g.strip = strip
        g.chev_single = chev
        return g

    strip = RoundedRectangle(corner_radius=0.06, width=width, height=height,
                             fill_color=DNA_COL, fill_opacity=0.92, stroke_width=0)
    gene = Rectangle(width=gene_w, height=height * 1.45,
                     fill_color=GENE_COL, fill_opacity=1.0,
                     stroke_color=WHITE, stroke_width=1.5).move_to(strip.get_center())
    g.add(strip, gene)
    g.strip = strip
    g.gene = gene
    if gene_label:
        lbl = T(gene_label, size=24, color=TEXT, weight=BOLD).move_to(gene.get_center())
        g.add(lbl)
        g.gene_label = lbl
    if floxed:
        cl = make_chevron(height=height * 2.1, color=LOX_COL).move_to(
            gene.get_left() + LEFT * 0.34
        )
        cr = make_chevron(height=height * 2.1, color=LOX_COL).move_to(
            gene.get_right() + RIGHT * 0.34
        )
        if show_lox_left:
            g.add(cl)
        if show_lox_right:
            g.add(cr)
        g.chev_l = cl
        g.chev_r = cr
    return g


def make_tissue_slice(center=ORIGIN, scale=1.0, show_gene=True,
                      teal_deleted_indices=(), gray_deleted_indices=(),
                      extra_del_indices=(), missed_teal_indices=(),
                      with_labels=False):
    """Deterministic schematic cross-section of tissue: TEAL chosen cluster inside GREY cells."""
    rng = np.random.default_rng(7)
    outer = RoundedRectangle(corner_radius=0.75 * scale, width=6.2 * scale, height=4.5 * scale,
                             stroke_color=GREY, stroke_width=2.5,
                             fill_color="#1B222C", fill_opacity=0.95).move_to(center)

    # Polygonal GREY cells around the outer ring (10 cells)
    gray_angles = np.linspace(0, TAU, 10, endpoint=False)
    gray_cells = VGroup()
    gray_genes = VGroup()
    for i, ang in enumerate(gray_angles):
        rx = 2.05 * scale
        ry = 1.48 * scale
        px = center[0] + rx * np.cos(ang) + rng.uniform(-0.10, 0.10) * scale
        py = center[1] + ry * np.sin(ang) + rng.uniform(-0.08, 0.08) * scale
        n_sides = 6
        r_cell = (0.58 + rng.uniform(-0.04, 0.06)) * scale
        verts = [
            np.array([px + r_cell * np.cos(a + rng.uniform(-0.12, 0.12)),
                      py + r_cell * np.sin(a + rng.uniform(-0.12, 0.12)), 0])
            for a in np.linspace(0, TAU, n_sides, endpoint=False)
        ]
        stroke_col = WARN_COL if i in extra_del_indices else "#9BA6B2"
        stroke_w = 3.5 if i in extra_del_indices else 2.0
        cell = Polygon(*verts, fill_color=OTHER_COL, fill_opacity=0.45,
                       stroke_color=stroke_col, stroke_width=stroke_w)
        gray_cells.add(cell)

        is_del = (i in gray_deleted_indices) or (i in extra_del_indices)
        gene = RoundedRectangle(corner_radius=0.05 * scale, width=0.36 * scale, height=0.14 * scale,
                                fill_color=GENE_COL, fill_opacity=1.0 if (show_gene and not is_del) else 0.0,
                                stroke_width=0).move_to(cell.get_center())
        gray_genes.add(gene)

    # Cluster of rounded TEAL chosen cells nested at center (5 cells)
    teal_offsets = [
        (0.0, 0.0),
        (-0.72, 0.42),
        (0.72, 0.40),
        (-0.66, -0.46),
        (0.68, -0.44),
    ]
    teal_cells = VGroup()
    teal_genes = VGroup()
    for i, (ox, oy) in enumerate(teal_offsets):
        pos = np.array([center[0] + ox * scale, center[1] + oy * scale, 0])
        cell = Circle(radius=0.40 * scale, fill_color=CHOSEN_COL, fill_opacity=0.52,
                      stroke_color=CHOSEN_COL, stroke_width=2.8).move_to(pos)
        teal_cells.add(cell)
        is_del = i in teal_deleted_indices
        gene = RoundedRectangle(corner_radius=0.05 * scale, width=0.34 * scale, height=0.14 * scale,
                                fill_color=GENE_COL, fill_opacity=1.0 if (show_gene and not is_del) else 0.0,
                                stroke_width=0).move_to(pos)
        teal_genes.add(gene)

    g = VGroup(outer, gray_cells, gray_genes, teal_cells, teal_genes)
    g.outer = outer
    g.gray_cells = gray_cells
    g.gray_genes = gray_genes
    g.teal_cells = teal_cells
    g.teal_genes = teal_genes

    if with_labels:
        l_teal = T("chosen cells", size=28, color=CHOSEN_COL, weight=BOLD).next_to(outer, RIGHT, buff=0.35).shift(UP * 0.8)
        l_gray = T("other cells", size=28, color=OTHER_COL, weight=BOLD).next_to(outer, RIGHT, buff=0.35).shift(DOWN * 0.8)
        g.add(l_teal, l_gray)
        g.l_teal = l_teal
        g.l_gray = l_gray

    return g


def make_grid_10x10(center=(-2.1, -0.35, 0), cell_size=0.40, buff=0.08, deleted_teal=False):
    """10x10 schematic grid: top 8 rows GREY (80), bottom 2 rows TEAL (20 chosen cells)."""
    grid = VGroup()
    cells = []
    dots = []
    gray_cells = VGroup()
    teal_cells = VGroup()
    gray_dots = VGroup()
    teal_dots = VGroup()

    step = cell_size + buff
    w = 10 * step - buff
    x0 = center[0] - w / 2 + cell_size / 2
    y_top = center[1] + w / 2 - cell_size / 2

    for r in range(10):
        is_teal = (r >= 8)
        for c in range(10):
            pos = np.array([x0 + c * step, y_top - r * step, 0])
            col = CHOSEN_COL if is_teal else OTHER_COL
            sq = RoundedRectangle(corner_radius=0.06, width=cell_size, height=cell_size,
                                  fill_color=col, fill_opacity=0.48 if is_teal else 0.38,
                                  stroke_color=col, stroke_width=1.8).move_to(pos)
            dot = Dot(pos, radius=cell_size * 0.22, color=GENE_COL)
            if is_teal and deleted_teal:
                dot.set_opacity(0.0)
            grid.add(sq, dot)
            cells.append(sq)
            dots.append(dot)
            if is_teal:
                teal_cells.add(sq)
                teal_dots.add(dot)
            else:
                gray_cells.add(sq)
                gray_dots.add(dot)

    grid.gray_cells = gray_cells
    grid.teal_cells = teal_cells
    grid.gray_dots = gray_dots
    grid.teal_dots = teal_dots
    return grid


def make_readout_bar(tracker, x=3.6, y_bot=-1.75, width=1.15, height=3.5,
                     label="intact DNA", show_ref=True, ref_text="untouched tissue = 100%",
                     color=GENE_COL, show_value=True):
    """Vertical bar tied to a ValueTracker in [0, 1]."""
    frame = Rectangle(width=width, height=height, stroke_color=GREY, stroke_width=2.5,
                      fill_color="#1A2029", fill_opacity=0.8)
    frame.move_to([x, y_bot + height / 2, 0])

    def _bar():
        v = float(np.clip(tracker.get_value(), 0.0, 1.0))
        h = max(0.02, v * height)
        b = Rectangle(width=width - 0.08, height=h, fill_color=color,
                      fill_opacity=0.92 if v > 0.005 else 0.0, stroke_width=0)
        b.move_to([x, y_bot + h / 2, 0])
        return b

    fill_bar = always_redraw(_bar)
    g = VGroup(frame, fill_bar)
    g.frame = frame
    g.fill_bar = fill_bar

    if show_ref:
        ref_y = y_bot + height
        ref_line = DashedLine([x - width * 0.95, ref_y, 0], [x + width * 0.95, ref_y, 0],
                              color=DNA_COL, stroke_width=3, dash_length=0.14)
        ref_lbl = T(ref_text, size=22, color=DNA_COL).next_to(ref_line, UP, buff=0.14)
        g.add(ref_line, ref_lbl)
        g.ref_line = ref_line
        g.ref_lbl = ref_lbl

    if show_value:
        val_txt = always_redraw(lambda: M(f"{tracker.get_value() * 100:.0f}%", 28, TEXT)
                                .next_to(frame, DOWN, buff=0.16))
        g.add(val_txt)
        g.val_txt = val_txt

    if label:
        top_lbl = T(label, size=24, color=color, weight=BOLD).next_to(
            g.ref_lbl if show_ref else frame, UP, buff=0.14
        )
        g.add(top_lbl)
        g.top_lbl = top_lbl

    return g


# -----------------------------------------------------------------------------
# Painted DNA gel plate & horizontal percent bar helpers (College scenes)
# -----------------------------------------------------------------------------
_GEL_PLATE_PATH = Path(__file__).resolve().parent / "media" / "plate_dna_gel.png"
_GEL_CROP_CACHE = None


def _load_gel_crop_rgba():
    """Crop plate_dna_gel.png around the slate tray, add subtle agarose grain, feather edges."""
    global _GEL_CROP_CACHE
    if _GEL_CROP_CACHE is not None:
        return _GEL_CROP_CACHE
    im = Image.open(_GEL_PLATE_PATH).convert("RGBA")
    arr = np.array(im, dtype=np.float32)
    # Crop bounds measured on 1672x941 plate_dna_gel.png
    crop = arr[44:864, 42:1010].copy()  # (820, 968, 4)
    ch, cw, _ = crop.shape
    # Subtle fine-grain agarose noise inside the translucent slab only
    rng = np.random.default_rng(7)
    x0, x1 = int(0.1085 * cw), int(0.8946 * cw)
    y0, y1 = int(0.1427 * ch), int(0.8829 * ch)
    noise = rng.normal(0.0, 3.8, size=(y1 - y0, x1 - x0, 1)).astype(np.float32)
    crop[y0:y1, x0:x1, :3] = np.clip(crop[y0:y1, x0:x1, :3] + noise, 0, 255)
    # Feather outer 14 px to alpha=0 so slate blends seamlessly onto BG
    edge = 14
    fx = np.ones(cw, dtype=np.float32)
    fy = np.ones(ch, dtype=np.float32)
    ramp = np.linspace(0.0, 1.0, edge, dtype=np.float32)
    fx[:edge] = ramp
    fx[-edge:] = ramp[::-1]
    fy[:edge] = ramp
    fy[-edge:] = ramp[::-1]
    crop[:, :, 3] = np.clip(crop[:, :, 3] * (fy[:, None] * fx[None, :]), 0, 255)
    _GEL_CROP_CACHE = crop.astype(np.uint8)
    return _GEL_CROP_CACHE


def make_gel_band_img(width_u, height_u, color_hex=GENE_COL, alpha=1.0, px_w=160, px_h=56):
    """Soft-edged glowing Gaussian DNA band ImageMobject."""
    c_rgb = np.array(ManimColor(color_hex).to_rgb(), dtype=np.float32) * 255.0
    xs = np.linspace(-1.0, 1.0, px_w, dtype=np.float32)
    ys = np.linspace(-1.0, 1.0, px_h, dtype=np.float32)
    X, Y = np.meshgrid(xs, ys)
    # Flat-topped horizontal band with soft Gaussian shoulders and vertical Gaussian profile
    gx = np.exp(-((np.maximum(0.0, np.abs(X) - 0.56)) / 0.28) ** 2)
    gy = np.exp(-(Y / 0.42) ** 2)
    core = np.exp(-(Y / 0.18) ** 2) * gx
    env = np.clip(gx * gy, 0.0, 1.0)
    rgba = np.zeros((px_h, px_w, 4), dtype=np.uint8)
    # Brighten the hot center slightly toward white for a real fluorescence look
    rgb = np.clip(c_rgb[None, None, :] * (0.78 + 0.22 * core[:, :, None]) + 42.0 * core[:, :, None], 0, 255)
    rgba[:, :, :3] = rgb.astype(np.uint8)
    rgba[:, :, 3] = np.clip(env * 255.0 * alpha, 0, 255).astype(np.uint8)
    mob = ImageMobject(rgba)
    mob.set(width=width_u)
    mob.set(height=height_u)
    return mob


def make_dna_gel(center=(2.65, 0.48, 0), width=4.95):
    """Painted DNA gel plate with code-drawn 3 wells, faint lane guides, headers & row label."""
    arr = _load_gel_crop_rgba()
    ch, cw, _ = arr.shape
    height = width * (ch / cw)
    plate = ImageMobject(arr)
    plate.set(width=width)
    plate.move_to(center)

    left = center[0] - width / 2
    top = center[1] + height / 2
    slab_x0 = left + 0.1085 * width
    slab_x1 = left + 0.8946 * width
    slab_y_top = top - 0.1427 * height
    slab_y_bot = top - 0.8829 * height
    slab_w = slab_x1 - slab_x0
    slab_h = slab_y_top - slab_y_bot

    # Dark agarose tint so glowing bands pop cleanly
    tint = Rectangle(width=slab_w, height=slab_h, fill_color="#0E1520", fill_opacity=0.58,
                     stroke_width=0).move_to([(slab_x0 + slab_x1) / 2, (slab_y_top + slab_y_bot) / 2, 0])

    # 3 equal lanes
    lane_w = slab_w / 3.0
    lane_xs = [slab_x0 + (i + 0.5) * lane_w for i in range(3)]
    guides = VGroup(*[
        Line([slab_x0 + i * lane_w, slab_y_top - 0.08, 0],
             [slab_x0 + i * lane_w, slab_y_bot + 0.08, 0],
             color="#7E8FA6", stroke_width=1.4, stroke_opacity=0.28)
        for i in (1, 2)
    ])

    # 3 wide recessed dark rectangular wells along top edge of slab
    well_y = slab_y_top - 0.24
    well_w = lane_w * 0.72
    well_h = 0.22
    wells = VGroup(*[
        Rectangle(width=well_w, height=well_h, fill_color="#070A10", fill_opacity=0.96,
                  stroke_color="#536378", stroke_width=1.8).move_to([lx, well_y, 0])
        for lx in lane_xs
    ])

    # Phone-readable lane headers sitting clearly above the tray (spaced so none touch)
    header_names = ["untouched", "whole", "sorted"]
    headers = VGroup(*[
        T(nm, size=22, color=TEXT, weight=BOLD).move_to([lx, top + 0.28, 0])
        for lx, nm in zip(lane_xs, header_names)
    ])

    # Band row coordinates
    intact_y = slab_y_top - slab_h * 0.44
    ctrl_y = slab_y_top - slab_h * 0.77
    band_w = lane_w * 0.78
    band_h = 0.42

    # Single right-edge BLUE row label 'intact'
    intact_lbl = T("intact", size=24, color=GENE_COL, weight=BOLD).next_to(
        [left + width, intact_y, 0], RIGHT, buff=0.14
    )

    g = Group(plate, tint, guides, wells, headers, intact_lbl)
    g.plate = plate
    g.tint = tint
    g.guides = guides
    g.wells = wells
    g.headers = headers
    g.intact_lbl = intact_lbl
    g.lane_xs = lane_xs
    g.lane_w = lane_w
    g.slab_x0 = slab_x0
    g.slab_x1 = slab_x1
    g.slab_y_top = slab_y_top
    g.slab_y_bot = slab_y_bot
    g.slab_w = slab_w
    g.slab_h = slab_h
    g.well_y = well_y
    g.well_h = well_h
    g.intact_y = intact_y
    g.ctrl_y = ctrl_y
    g.band_w = band_w
    g.band_h = band_h
    g.tray_left = left
    g.tray_right = left + width
    g.tray_top = top
    g.tray_bot = top - height
    return g


def make_lane_question_mask(gel, lane_idx=1):
    """Solid dark matte panel holding a large crisp WHITE '?' covering one gel lane beneath its well."""
    lx = gel.lane_xs[lane_idx]
    mask_top = gel.well_y - gel.well_h / 2 - 0.06
    mask_bot = gel.slab_y_bot + 0.08
    mh = mask_top - mask_bot
    mw = gel.lane_w * 0.88
    panel = RoundedRectangle(corner_radius=0.06, width=mw, height=mh,
                             fill_color="#12161E", fill_opacity=0.98,
                             stroke_color="#465264", stroke_width=2.0).move_to([lx, (mask_top + mask_bot) / 2, 0])
    q = T("?", size=56, color=WHITE, weight=BOLD).move_to(panel.get_center())
    g = VGroup(panel, q)
    g.panel = panel
    g.q = q
    return g


def make_horiz_percent_bar(tracker, x0=0.62, x1=5.12, y=-2.08, height=0.34,
                           label=None, color=GENE_COL, show_tick_label=True):
    """Slim horizontal percent bar tied to a ValueTracker in [0, 1], with dashed WHITE 100% tick."""
    bar_w = x1 - x0
    track = Rectangle(width=bar_w, height=height,
                      stroke_color=GREY, stroke_width=2.0,
                      fill_color="#1A2029", fill_opacity=0.92).move_to([(x0 + x1) / 2, y, 0])

    def _fill():
        v = float(np.clip(tracker.get_value(), 0.0, 1.0))
        fw = max(0.01, v * (bar_w - 0.04))
        rect = Rectangle(width=fw, height=height - 0.05,
                         fill_color=color, fill_opacity=0.95 if v > 0.005 else 0.0,
                         stroke_width=0)
        rect.move_to([x0 + 0.02 + fw / 2, y, 0])
        return rect

    fill_m = always_redraw(_fill)
    tick = DashedLine([x1, y - height * 0.92, 0], [x1, y + height * 0.92, 0],
                      color=DNA_COL, stroke_width=3.0, dash_length=0.09)
    g = VGroup(track, fill_m, tick)
    g.track = track
    g.fill_m = fill_m
    g.tick = tick
    g.x0 = x0
    g.x1 = x1
    g.y = y
    g.bar_w = bar_w
    g.bar_h = height

    if show_tick_label:
        tl = T("100%", size=22, color=DNA_COL, weight=BOLD).next_to(tick, RIGHT, buff=0.12)
        g.add(tl)
        g.tick_lbl = tl

    if label:
        bl = T(label, size=24, color=color, weight=BOLD).next_to(track, UP, buff=0.12).align_to(track, LEFT)
        g.add(bl)
        g.top_lbl = bl

    return g


def make_patch_tissue_slice(center=(0.0, -0.25, 0), scale=1.0,
                            stray_deleted=False, show_missed_ring=False, show_extra_ring=False):
    """Schematic tissue slice for s11 & s13 with ~5 stray GRAY cells on left & ~5 missed TEAL cells inside."""
    rng = np.random.default_rng(11)
    cx, cy = center[0], center[1]
    outer = RoundedRectangle(corner_radius=0.80 * scale, width=7.2 * scale, height=4.45 * scale,
                             stroke_color=GREY, stroke_width=2.5,
                             fill_color="#1B222C", fill_opacity=0.95).move_to(center)

    # Outer ring / flanks of GRAY cells (20 polygonal cells)
    # Indices 0..4 form a coherent patch of 5 stray GRAY cells on the LEFT side
    gray_pos = [
        # Stray left patch (5 cells)
        (-2.55, 0.55), (-1.95, 0.85), (-2.68, -0.18), (-2.05, 0.08), (-2.42, -0.88),
        # Remaining intact GRAY cells (15 cells)
        (-1.35, 1.48), (-0.48, 1.56), (0.45, 1.55), (1.35, 1.48), (2.25, 1.25),
        (2.72, 0.48), (2.78, -0.28), (2.55, -1.02), (1.88, -1.48), (0.98, -1.56),
        (0.08, -1.58), (-0.82, -1.54), (-1.70, -1.40), (2.08, 0.46), (2.05, -0.42),
    ]
    gray_cells = VGroup()
    gray_dots = VGroup()
    for i, (ox, oy) in enumerate(gray_pos):
        px = cx + ox * scale
        py = cy + oy * scale
        r_cell = (0.40 + rng.uniform(-0.02, 0.03)) * scale
        verts = [
            np.array([px + r_cell * np.cos(a + rng.uniform(-0.10, 0.10)),
                      py + r_cell * np.sin(a + rng.uniform(-0.10, 0.10)), 0])
            for a in np.linspace(0, TAU, 6, endpoint=False)
        ]
        cell = Polygon(*verts, fill_color=OTHER_COL, fill_opacity=0.42,
                       stroke_color="#9BA6B2", stroke_width=1.8)
        is_del = stray_deleted and (i < 5)
        dot = Dot([px, py, 0], radius=0.115 * scale, color=GENE_COL)
        if is_del:
            dot.set_opacity(0.0)
        gray_cells.add(cell)
        gray_dots.add(dot)

    # Central cluster of 16 rounded TEAL chosen cells
    # Indices 0..10 deleted (11 cells); indices 11..15 form coherent patch of 5 MISSED TEAL cells (right side of cluster)
    teal_pos = [
        # Deleted TEAL cells (11 cells)
        (-1.12, 0.62), (-0.50, 0.78), (0.12, 0.78),
        (-1.28, 0.02), (-0.66, 0.16), (-0.04, 0.16),
        (-1.12, -0.58), (-0.50, -0.46), (0.12, -0.48),
        (-0.82, -1.04), (-0.18, -1.04),
        # Missed intact TEAL patch (5 cells)
        (0.76, 0.68), (1.30, 0.34), (0.76, 0.04), (1.30, -0.30), (0.76, -0.62),
    ]
    teal_cells = VGroup()
    teal_dots = VGroup()
    for i, (ox, oy) in enumerate(teal_pos):
        pos = np.array([cx + ox * scale, cy + oy * scale, 0])
        cell = Circle(radius=0.30 * scale, fill_color=CHOSEN_COL, fill_opacity=0.50,
                      stroke_color=CHOSEN_COL, stroke_width=2.2).move_to(pos)
        is_missed = (i >= 11)
        dot = Dot(pos, radius=0.11 * scale, color=GENE_COL)
        if not is_missed:
            dot.set_opacity(0.0)
        teal_cells.add(cell)
        teal_dots.add(dot)

    stray_patch_cells = VGroup(*[gray_cells[i] for i in range(5)])
    stray_patch_dots = VGroup(*[gray_dots[i] for i in range(5)])
    missed_patch_cells = VGroup(*[teal_cells[i] for i in range(11, 16)])
    missed_patch_dots = VGroup(*[teal_dots[i] for i in range(11, 16)])

    # Outlines sized tightly around the two 5-cell patches
    extra_ring = RoundedRectangle(
        corner_radius=0.30 * scale,
        width=stray_patch_cells.width + 0.22 * scale,
        height=stray_patch_cells.height + 0.20 * scale,
        stroke_color=WARN_COL, stroke_width=4.2, fill_opacity=0.0,
    ).move_to(stray_patch_cells.get_center())

    missed_ring = DashedVMobject(
        RoundedRectangle(
            corner_radius=0.28 * scale,
            width=missed_patch_cells.width + 0.20 * scale,
            height=missed_patch_cells.height + 0.18 * scale,
            stroke_color=WARN_COL, stroke_width=4.2, fill_opacity=0.0,
        ).move_to(missed_patch_cells.get_center()),
        num_dashes=26,
    )

    g = VGroup(outer, gray_cells, gray_dots, teal_cells, teal_dots)
    g.outer = outer
    g.gray_cells = gray_cells
    g.gray_dots = gray_dots
    g.teal_cells = teal_cells
    g.teal_dots = teal_dots
    g.stray_patch_cells = stray_patch_cells
    g.stray_patch_dots = stray_patch_dots
    g.missed_patch_cells = missed_patch_cells
    g.missed_patch_dots = missed_patch_dots
    g.extra_ring = extra_ring
    g.missed_ring = missed_ring
    if show_extra_ring:
        g.add(extra_ring)
    if show_missed_ring:
        g.add(missed_ring)
    return g


# =============================================================================
# Scene 0: Grade 7 Hook (no level badge, per TASK.md)
# =============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        slice_g = make_tissue_slice(center=[-0.8, 0.0, 0], scale=1.08, show_gene=False, with_labels=True)
        stag = scope_tag("schematic")
        self.add(slice_g, stag)
        self.play(FadeIn(slice_g.outer, run_time=0.45),
                  FadeIn(slice_g.gray_cells, run_time=0.6),
                  FadeIn(slice_g.teal_cells, run_time=0.6))
        self.play(FadeIn(slice_g.l_teal), FadeIn(slice_g.l_gray), run_time=0.45)

        self.at("sharing one gene")
        # Illuminate identical bright BLUE gene bar inside every TEAL and GREY cell
        all_genes = [*slice_g.gray_genes, *slice_g.teal_genes]
        gene_key = VGroup(
            RoundedRectangle(corner_radius=0.05, width=0.52, height=0.20,
                             fill_color=GENE_COL, fill_opacity=1.0, stroke_width=0),
            T("one gene", size=28, color=GENE_COL, weight=BOLD),
        ).arrange(RIGHT, buff=0.18).move_to([4.1, -2.0, 0])

        self.play(
            *[g.animate.set_fill(GENE_COL, opacity=1.0) for g in all_genes],
            FadeIn(gene_key),
            run_time=0.7,
        )
        self.play(
            *[g.animate.scale(1.3) for g in all_genes],
            rate_func=there_and_back,
            run_time=0.55,
        )

        self.at("delete it in just one type")
        # Crisp highlight ring around ONLY the TEAL cluster + '?' chip clear of all cells
        ring = Circle(radius=1.42, color=GOLD, stroke_width=5).move_to(slice_g.teal_cells.get_center())
        q_chip = chip("?", color=GOLD, size=38, pad=0.22, fill_opacity=0.22)
        q_chip.move_to([3.35, 1.95, 0])
        self.play(Create(ring), FadeIn(q_chip, scale=0.8), run_time=0.65)
        self.finish()


# =============================================================================
# Scene 1: Standard Title Card
# =============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Cre-lox, From DNA Tags to Controls"


# =============================================================================
# Scene 2: Grade 7 Analogy
# =============================================================================
class S02G7Analogy(SpokenScene):
    def construct(self):
        # Frame 0: zero blank frames — every core element is already visible immediately
        badge = level_badge(0)
        stag = scope_tag("schematic")

        # Crisp WHITE title banner at top center (clear of corner badge at x -6.3..-3.6)
        banner_txt = T("Cre-lox: deleting a gene in one cell type", size=30, color=WHITE, weight=BOLD)
        banner_bg = RoundedRectangle(corner_radius=0.14, width=banner_txt.width + 0.55,
                                     height=banner_txt.height + 0.30,
                                     fill_color="#1A222E", fill_opacity=0.92,
                                     stroke_color="#536378", stroke_width=2.0)
        banner = VGroup(banner_bg, banner_txt).move_to([1.15, 2.82, 0])

        # Carried schematic tissue slice settled in left third (about one-third frame width)
        slice_g = make_tissue_slice(center=[-4.25, -0.45, 0], scale=0.50, show_gene=True)
        t_chosen = T("chosen", size=24, color=CHOSEN_COL, weight=BOLD).next_to(slice_g, DOWN, buff=0.22).shift(LEFT * 0.90)
        t_other = T("other", size=24, color=OTHER_COL, weight=BOLD).next_to(slice_g, DOWN, buff=0.22).shift(RIGHT * 0.90)

        # Horizontal WHITE chromosome strip with centered BLUE gene bar (center to right two-thirds)
        chrom = make_chromosome(width=5.4, gene_w=1.8, height=0.26, floxed=False)
        chrom.move_to([2.25, -0.45, 0])

        # GREEN scissors + label above the strip on frame 0
        scis_l = make_scissors(scale=0.68, color=CRE_COL).move_to([0.95, 1.12, 0])
        cre_lbl = T("Cre recombinase", size=28, color=CRE_COL, weight=BOLD).next_to(scis_l, RIGHT, buff=0.24)

        # Two YELLOW loxP marks flanking the BLUE gene + YELLOW 'loxP' label on frame 0
        lox_l = make_chevron(height=0.50, color=LOX_COL).move_to(chrom.gene.get_left() + LEFT * 0.88)
        lox_r = make_chevron(height=0.50, color=LOX_COL).move_to(chrom.gene.get_right() + RIGHT * 0.88)
        lox_lbl = T("loxP", size=28, color=LOX_COL, weight=BOLD).move_to([2.25, -1.42, 0])

        self.add(badge, stag, banner, slice_g, t_chosen, t_other, chrom, scis_l, cre_lbl, lox_l, lox_r, lox_lbl)

        self.at("picture scissors")
        target_l = chrom.gene.get_left() + LEFT * 0.34
        target_r = chrom.gene.get_right() + RIGHT * 0.34
        self.play(
            banner.animate.set_opacity(0.0),
            lox_l.animate.move_to(target_l),
            lox_r.animate.move_to(target_r),
            FadeOut(lox_lbl),
            run_time=0.65,
        )

        self.at("snip out the piece")
        scis_r = make_scissors(scale=0.52, color=CRE_COL).move_to(target_r + UP * 0.72)
        self.play(
            scis_l.animate.scale(0.76).move_to(target_l + UP * 0.72),
            FadeIn(scis_r),
            FadeOut(cre_lbl),
            run_time=0.45,
        )
        # Excised BLUE piece with one YELLOW mark curls into a closed loop and drifts off
        loop_ring = Circle(radius=0.52, stroke_color=GENE_COL, stroke_width=10, fill_opacity=0)
        loop_mark = make_chevron(height=0.36, color=LOX_COL).move_to(loop_ring.get_top())
        loop_g = VGroup(loop_ring, loop_mark).move_to(chrom.gene.get_center())

        left_seg = RoundedRectangle(corner_radius=0.05, width=1.45, height=0.26,
                                    fill_color=DNA_COL, fill_opacity=0.92, stroke_width=0)
        left_seg.move_to(chrom.strip.get_left() + RIGHT * 0.725)
        right_seg = RoundedRectangle(corner_radius=0.05, width=1.45, height=0.26,
                                     fill_color=DNA_COL, fill_opacity=0.92, stroke_width=0)
        right_seg.move_to(chrom.strip.get_right() + LEFT * 0.725)
        single_lox = make_chevron(height=0.50, color=LOX_COL).move_to(target_l)

        self.play(
            FadeOut(chrom.gene),
            FadeOut(chrom.strip),
            FadeOut(lox_r),
            FadeIn(left_seg),
            FadeIn(right_seg),
            Transform(lox_l, single_lox),
            FadeIn(loop_g),
            run_time=0.55,
        )
        self.play(
            loop_g.animate.shift(UP * 1.45 + RIGHT * 1.1).rotate(0.8).set_opacity(0.0),
            run_time=0.85,
        )

        self.at("tape the ends together")
        # Close WHITE strip smoothly into one continuous strip carrying ONE YELLOW mark
        rejoined = make_chromosome(width=5.4, height=0.26, deleted=True).move_to([2.25, -0.45, 0])
        self.play(
            FadeOut(scis_l), FadeOut(scis_r),
            left_seg.animate.move_to(rejoined.strip.get_center() + LEFT * 1.15),
            right_seg.animate.move_to(rejoined.strip.get_center() + RIGHT * 1.15),
            lox_l.animate.move_to(rejoined.strip.get_center()),
            run_time=0.65,
        )
        self.play(
            ReplacementTransform(VGroup(left_seg, right_seg, lox_l), rejoined),
            run_time=0.35,
        )

        self.at("every cell has the marked gene")
        # Reset center strip to intact marked form; small marked WHITE-BLUE-YELLOW strips inside GRAY & TEAL cells
        intact_marked = make_chromosome(width=5.4, gene_w=1.8, height=0.26, floxed=True).move_to([2.25, -0.45, 0])
        cell_lox_marks = VGroup()
        teal_lox_l = []
        teal_lox_r = []
        for g in slice_g.gray_genes:
            ws = RoundedRectangle(corner_radius=0.02, width=0.28, height=0.04,
                                  fill_color=DNA_COL, fill_opacity=0.88, stroke_width=0).move_to(g.get_center())
            ws.z_index = -1
            m1 = make_chevron(height=0.11, color=LOX_COL).next_to(g, LEFT, buff=0.02)
            m2 = make_chevron(height=0.11, color=LOX_COL).next_to(g, RIGHT, buff=0.02)
            cell_lox_marks.add(ws, m1, m2)
        for g in slice_g.teal_genes:
            ws = RoundedRectangle(corner_radius=0.02, width=0.26, height=0.04,
                                  fill_color=DNA_COL, fill_opacity=0.92, stroke_width=0).move_to(g.get_center())
            m1 = make_chevron(height=0.11, color=LOX_COL).next_to(g, LEFT, buff=0.02)
            m2 = make_chevron(height=0.11, color=LOX_COL).next_to(g, RIGHT, buff=0.02)
            teal_lox_l.append(m1)
            teal_lox_r.append(m2)
            cell_lox_marks.add(ws, m1, m2)
        self.play(
            ReplacementTransform(rejoined, intact_marked),
            FadeIn(cell_lox_marks),
            run_time=0.55,
        )

        self.at("only chosen cells make cre")
        # GREEN scissors appear only inside TEAL cells; their BLUE bars loop out leaving 1 YELLOW mark on each rejoined WHITE strip
        mini_scis = VGroup(*[
            make_scissors(scale=0.19, color=CRE_COL).move_to(c.get_center() + UP * 0.14)
            for c in slice_g.teal_cells
        ])
        mini_loops = VGroup(*[
            Circle(radius=0.09, stroke_color=GENE_COL, stroke_width=3.5, fill_opacity=0).move_to(g.get_center())
            for g in slice_g.teal_genes
        ])
        self.play(FadeIn(mini_scis), run_time=0.32)
        self.play(
            *[g.animate.set_fill(GENE_COL, opacity=0.0) for g in slice_g.teal_genes],
            FadeIn(mini_loops),
            *[m2.animate.set_opacity(0.0) for m2 in teal_lox_r],
            *[m1.animate.move_to(g.get_center()) for m1, g in zip(teal_lox_l, slice_g.teal_genes)],
            run_time=0.45,
        )
        self.play(
            *[lp.animate.shift(UP * 0.35 + RIGHT * 0.25).set_opacity(0.0) for lp in mini_loops],
            FadeOut(mini_scis),
            run_time=0.55,
        )
        self.finish()


# =============================================================================
# Scene 3: High school — Floxed tags
# =============================================================================
class S03HsFloxed(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # Starts on Grade 7 so hop to High school is visible!
        stag = scope_tag("schematic")
        # Carried intact GREY cell & chromosome strip
        chrom = make_chromosome(width=9.6, gene_w=3.0, height=0.44, floxed=False)
        chrom.move_to([0.0, -0.22, 0])
        gene_lbl = T("target gene", size=28, color=BG, weight=BOLD).move_to(chrom.gene.get_center())
        cell_bg = RoundedRectangle(corner_radius=0.55, width=11.0, height=4.55,
                                   stroke_color=OTHER_COL, stroke_width=2.5,
                                   fill_color=OTHER_COL, fill_opacity=0.14).move_to([0.0, -0.45, 0])
        cell_tag = T("intact other cell", size=26, color=OTHER_COL, weight=BOLD).next_to(cell_bg, UP, buff=0.14).align_to(cell_bg, RIGHT)

        self.add(badge, stag, cell_bg, cell_tag, chrom, gene_lbl)

        self.at("how do the")
        hop_badge(self, badge, 1, run_time=0.6)

        self.at("one lox p tag")
        chev_l = make_chevron(height=0.88, color=LOX_COL).move_to([-5.0, -0.22, 0])
        chev_r = make_chevron(height=0.88, color=LOX_COL).move_to([5.0, -0.22, 0])
        target_l = chrom.gene.get_left() + LEFT * 0.68
        target_r = chrom.gene.get_right() + RIGHT * 0.68
        self.add(chev_l, chev_r)
        self.play(
            chev_l.animate.move_to(target_l),
            chev_r.animate.move_to(target_r),
            run_time=1.0,
        )
        lox_lbl_l = T("loxP", size=28, color=LOX_COL, weight=BOLD).next_to(chev_l, UP, buff=0.22)
        lox_lbl_r = T("loxP", size=28, color=LOX_COL, weight=BOLD).next_to(chev_r, UP, buff=0.22)
        self.play(FadeIn(lox_lbl_l), FadeIn(lox_lbl_r), run_time=0.55)

        self.at("both facing the same way")
        # Show two small right arrows directly below the chevrons
        dir_l = Arrow(target_l + DOWN * 0.72 + LEFT * 0.42, target_l + DOWN * 0.72 + RIGHT * 0.42,
                      color=LOX_COL, stroke_width=5, buff=0)
        dir_r = Arrow(target_r + DOWN * 0.72 + LEFT * 0.42, target_r + DOWN * 0.72 + RIGHT * 0.42,
                      color=LOX_COL, stroke_width=5, buff=0)
        self.play(GrowArrow(dir_l), GrowArrow(dir_r), run_time=0.85)
        self.play(
            dir_l.animate.shift(RIGHT * 0.16),
            dir_r.animate.shift(RIGHT * 0.16),
            rate_func=there_and_back,
            run_time=0.75,
        )

        self.at("matching directions")
        # Highlight the stretch between both same-direction chevrons (clear of loxP labels)
        mid_box = DashedVMobject(
            Rectangle(width=(target_r[0] - target_l[0]) + 0.55, height=1.10,
                      stroke_color=LOX_COL, stroke_width=4),
            num_dashes=28,
        ).move_to(chrom.gene.get_center())
        self.play(Create(mid_box), run_time=1.35)
        self.play(
            chev_l.animate.scale(1.22),
            chev_r.animate.scale(1.22),
            rate_func=there_and_back,
            run_time=1.0,
        )

        self.at("called")
        # Solid bracket spanning BOTH yellow chevrons and BLUE gene -> "floxed" (cleanly inside box)
        span_line = Line(target_l + LEFT * 0.28 + DOWN * 1.25,
                         target_r + RIGHT * 0.28 + DOWN * 1.25,
                         color=GOLD, stroke_width=4.5)
        tick_l = Line(span_line.get_start(), span_line.get_start() + UP * 0.24, color=GOLD, stroke_width=4.5)
        tick_r = Line(span_line.get_end(), span_line.get_end() + UP * 0.24, color=GOLD, stroke_width=4.5)
        flox_lbl = T("floxed", size=34, color=GOLD, weight=BOLD).next_to(span_line, DOWN, buff=0.18)
        self.play(
            FadeOut(mid_box), FadeOut(dir_l), FadeOut(dir_r),
            Create(span_line), Create(tick_l), Create(tick_r),
            FadeIn(flox_lbl),
            run_time=0.85,
        )
        self.finish()


# =============================================================================
# Scene 4: High school — Cre driver & conditional knockout
# =============================================================================
class S04HsCre(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")

        # Lower half: floxed chromosome in TEAL cell (left) & dimmed intact GREY cell (right)
        teal_box = RoundedRectangle(corner_radius=0.35, width=7.5, height=4.4,
                                    stroke_color=CHOSEN_COL, stroke_width=3,
                                    fill_color=CHOSEN_COL, fill_opacity=0.09).move_to([-1.6, -0.55, 0])
        gray_box = RoundedRectangle(corner_radius=0.35, width=3.8, height=4.4,
                                    stroke_color=OTHER_COL, stroke_width=2,
                                    fill_color=OTHER_COL, fill_opacity=0.07).move_to([4.5, -0.55, 0])
        teal_head = T("chosen cell", size=26, color=CHOSEN_COL, weight=BOLD).next_to(teal_box, UP, buff=0.12)
        gray_head = T("other cell", size=26, color=OTHER_COL, weight=BOLD).next_to(gray_box, UP, buff=0.12)

        chrom_t = make_chromosome(width=6.0, gene_w=1.8, height=0.28, floxed=True).move_to([-1.6, -1.35, 0])
        chrom_g = make_chromosome(width=3.1, gene_w=1.0, height=0.20, floxed=True).move_to([4.5, -1.35, 0])

        # Upper driver strip inside TEAL cell
        drv_strip = RoundedRectangle(corner_radius=0.06, width=5.8, height=0.26,
                                     fill_color=DNA_COL, fill_opacity=0.92, stroke_width=0).move_to([-1.6, 0.55, 0])
        cre_seg = Rectangle(width=2.1, height=0.58, fill_color=DNA_COL, fill_opacity=0.96,
                            stroke_color=DNA_COL, stroke_width=2.5).move_to([-0.55, 0.55, 0])
        cre_seg_lbl = T("Cre gene", size=24, color=BG, weight=BOLD).move_to(cre_seg.get_center())
        sw_box = RoundedRectangle(corner_radius=0.10, width=1.5, height=0.58,
                                  stroke_color=CHOSEN_COL, stroke_width=2.5,
                                  fill_color="#1D2B30", fill_opacity=0.95).move_to([-3.0, 0.55, 0])
        sw_lbl = T("switch", size=22, color=CHOSEN_COL, weight=BOLD).move_to(sw_box.get_center())
        drv_g = VGroup(drv_strip, cre_seg, cre_seg_lbl, sw_box, sw_lbl)

        # Dimmed OFF switch in GREY cell
        g_sw = RoundedRectangle(corner_radius=0.08, width=1.1, height=0.44,
                                stroke_color=OTHER_COL, stroke_width=2,
                                fill_color=OTHER_COL, fill_opacity=0.12).move_to([4.5, 0.55, 0])
        g_sw_lbl = T("OFF", size=22, color=OTHER_COL, weight=BOLD).move_to(g_sw.get_center())

        self.add(badge, stag, teal_box, gray_box, teal_head, gray_head, chrom_t, chrom_g)

        self.at("Kree")
        drv_lbl = T("Cre driver", size=26, color=DNA_COL, weight=BOLD).next_to(drv_strip, UP, buff=0.25)
        self.play(FadeIn(drv_g), FadeIn(drv_lbl), run_time=0.6)

        self.at("behind a dna switch")
        self.play(FadeIn(g_sw), FadeIn(g_sw_lbl), run_time=0.45)

        self.at("meant for one cell type")
        # Toggle switch ON in TEAL cell, produce GREEN Cre enzyme (no overlapping text)
        on_lbl = T("ON", size=22, color=BG, weight=BOLD).move_to(sw_box.get_center())
        cre_enz = make_cre_enzyme(scale=0.65, color=CRE_COL).move_to([-0.55, -0.35, 0])
        cre_enz_lbl = T("Cre", size=26, color=CRE_COL, weight=BOLD).next_to(cre_enz, RIGHT, buff=0.18)
        self.play(FadeOut(sw_lbl), sw_box.animate.set_fill(CHOSEN_COL, opacity=0.95), run_time=0.25)
        self.play(
            FadeIn(on_lbl),
            FadeIn(cre_enz, shift=DOWN * 0.4),
            FadeIn(cre_enz_lbl),
            run_time=0.55,
        )

        self.at("cuts")
        # Clear switch panel cleanly before the cut
        self.remove(on_lbl)
        self.play(FadeOut(drv_g), FadeOut(drv_lbl), FadeOut(cre_enz_lbl), run_time=0.4)
        # Move Cre down to bring the two YELLOW loxP chevrons together
        mid = chrom_t.gene.get_center()
        self.play(
            cre_enz.animate.move_to(mid + UP * 0.15),
            chrom_t.chev_l.animate.move_to(mid + LEFT * 0.25),
            chrom_t.chev_r.animate.move_to(mid + RIGHT * 0.25),
            run_time=0.6,
        )
        # Loop out BLUE gene + 1 YELLOW chevron as a closed circle
        exc_ring = Circle(radius=0.56, stroke_color=GENE_COL, stroke_width=10, fill_opacity=0)
        exc_lox = make_chevron(height=0.34, color=LOX_COL).move_to(exc_ring.get_top())
        exc_loop = VGroup(exc_ring, exc_lox).move_to(mid + UP * 0.65)
        self.play(
            FadeOut(chrom_t.gene),
            FadeOut(chrom_t.chev_r),
            FadeIn(exc_loop),
            run_time=0.45,
        )
        self.play(
            exc_loop.animate.shift(UP * 1.45 + RIGHT * 0.9).rotate(0.7).set_opacity(0.0),
            FadeOut(cre_enz),
            run_time=0.7,
        )

        self.at("rejoins the dna")
        rejoined = make_chromosome(width=6.0, height=0.28, deleted=True).move_to(mid)
        self.play(
            ReplacementTransform(VGroup(chrom_t.strip, chrom_t.chev_l), rejoined),
            run_time=0.6,
        )

        self.at("leaving one lox")
        one_lbl = T("1 loxP left", size=26, color=LOX_COL, weight=BOLD).next_to(rejoined.chev_single, UP, buff=0.25)
        self.play(FadeIn(one_lbl), run_time=0.45)

        self.at("conditional knockout")
        ko_lbl = T("conditional knockout", size=30, color=CHOSEN_COL, weight=BOLD).next_to(rejoined, DOWN, buff=0.45)
        self.play(FadeIn(ko_lbl), run_time=0.5)
        self.finish()


# =============================================================================
# Scene 6: College — DNA test readout with painted gel plate
# =============================================================================
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Starts on High school for hop to College!
        stag = scope_tag("schematic")

        # Right half: painted DNA gel plate on top, slim horizontal BLUE percent bar below
        gel = make_dna_gel(center=(2.20, 0.55, 0), width=5.10)
        sig = ValueTracker(0.0)
        hbar = make_horiz_percent_bar(
            sig, x0=gel.slab_x0, x1=gel.slab_x1,
            y=-2.55, height=0.34, label="intact DNA", color=GENE_COL, show_tick_label=True,
        )

        # Left half: compact 'DNA test' box ready to receive schematic chromosome inputs
        test_box = RoundedRectangle(corner_radius=0.18, width=2.45, height=1.18,
                                    stroke_color=GENE_COL, stroke_width=3,
                                    fill_color="#1D2633", fill_opacity=0.95).move_to([-2.95, -0.35, 0])
        test_lbl = T("DNA test", size=28, color=TEXT, weight=BOLD).move_to(test_box.get_center())
        arr_to_gel = Arrow(test_box.get_right() + RIGHT * 0.12, [gel.tray_left - 0.14, -0.35, 0],
                           color=GENE_COL, stroke_width=3.5, buff=0)

        # Untouched lane glowing BLUE 'intact' band (starts at opacity 0 — NO preview glow)
        band_unt = make_gel_band_img(gel.band_w, gel.band_h, GENE_COL, alpha=1.0)
        band_unt.move_to([gel.lane_xs[0], gel.intact_y, 0])
        band_unt.set_opacity(0.0)

        self.add(badge, stag, gel, band_unt, hbar, test_box, test_lbl, arr_to_gel)

        self.at("how do you")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("a dna test measures")
        # Clean idle beat: untouched lane and horizontal bar sit cleanly at 0
        self.play(test_box.animate.set_stroke(GOLD, width=3.5), rate_func=there_and_back, run_time=0.55)

        self.at("picture the result as a band")
        # Three intact WHITE-BLUE-YELLOW chromosomes enter 'DNA test' one by one
        # stepping both the 'untouched' BLUE band and horizontal bar to 100%
        for k in range(3):
            c = make_chromosome(width=2.1, gene_w=0.72, height=0.18, floxed=True).move_to([-2.95, 1.15, 0])
            self.add(c)
            self.play(c.animate.move_to(test_box.get_top() + UP * 0.16), run_time=0.40)
            frac = (k + 1) / 3.0
            self.play(
                FadeOut(c, scale=0.55),
                band_unt.animate.set_opacity(frac),
                sig.animate.set_value(frac),
                run_time=0.52,
            )

        self.at("deleted cells add none")
        # Two rejoined WHITE chromosomes with 1 YELLOW mark move toward 'DNA test' and stop outside
        d1 = make_chromosome(width=1.85, height=0.16, deleted=True).move_to([-4.65, -2.05, 0])
        d2 = make_chromosome(width=1.85, height=0.16, deleted=True).move_to([-4.65, -2.45, 0])
        del_pair = VGroup(d1, d2)
        del_lbl = T("deleted: no signal", size=24, color=OTHER_COL, weight=BOLD).next_to(
            [-2.95, -2.25, 0], DOWN, buff=0.52
        )
        self.add(del_pair)
        self.play(
            del_pair.animate.move_to([-2.95, -2.25, 0]),
            run_time=0.60,
        )
        self.play(FadeIn(del_lbl), run_time=0.40)

        self.at("we read it as a percent")
        # Thin dashed WHITE arrow linking bright BLUE 'intact' band in 'untouched' lane down to 100% tick
        # Routed cleanly between gel tray bottom (-1.61) and 'intact DNA' label top (~-1.98)
        mid_y = (gel.tray_bot + hbar.top_lbl.get_top()[1]) / 2.0
        link_pts = [
            np.array([gel.lane_xs[0], gel.intact_y - gel.band_h * 0.55, 0]),
            np.array([gel.lane_xs[0], mid_y, 0]),
            np.array([hbar.x1, mid_y, 0]),
            np.array([hbar.x1, hbar.y + hbar.bar_h * 0.96, 0]),
        ]
        link_path = DashedVMobject(
            VMobject().set_points_as_corners(link_pts).set_stroke(DNA_COL, width=2.8),
            num_dashes=26,
        )
        link_tip = Triangle(fill_color=DNA_COL, fill_opacity=1.0, stroke_width=0).scale(0.11).rotate(PI)
        link_tip.move_to([hbar.x1, hbar.y + hbar.bar_h * 1.00, 0])
        self.play(Create(link_path), FadeIn(link_tip), run_time=0.75)
        self.finish()


# =============================================================================
# Scene 7: College — Predict (10x10 grid + masked gel & bar)
# =============================================================================
def _build_predict_world():
    badge = level_badge(2)
    stag = scope_tag("schematic")
    grid = make_grid_10x10(center=(-3.25, -0.35, 0), cell_size=0.36, buff=0.06, deleted_teal=True)
    g_lbl = T("100 cells (schematic)", size=26, color=TEXT, weight=BOLD).next_to(grid, UP, buff=0.18)
    t_lbl = T("20 chosen cells", size=24, color=CHOSEN_COL, weight=BOLD).next_to(grid.teal_cells, DOWN, buff=0.18)

    gel = make_dna_gel(center=(2.20, 0.55, 0), width=5.10)
    band_unt = make_gel_band_img(gel.band_w, gel.band_h, GENE_COL, alpha=1.0)
    band_unt.move_to([gel.lane_xs[0], gel.intact_y, 0])
    whole_mask = make_lane_question_mask(gel, lane_idx=1)

    sig_zero = ValueTracker(0.0)
    hbar = make_horiz_percent_bar(
        sig_zero, x0=gel.slab_x0, x1=gel.slab_x1,
        y=-2.05, height=0.38, label=None, color=GENE_COL, show_tick_label=True,
    )
    bar_mask_rect = Rectangle(
        width=hbar.bar_w - 0.04, height=hbar.bar_h + 0.08,
        fill_color="#12161E", fill_opacity=0.98, stroke_color="#465264", stroke_width=2.0,
    ).move_to(hbar.track.get_center())
    bar_mask_q = T("?", size=30, color=WHITE, weight=BOLD).move_to(bar_mask_rect.get_center())
    bar_mask = VGroup(bar_mask_rect, bar_mask_q)

    return Group(badge, stag, grid, g_lbl, t_lbl, gel, band_unt, whole_mask, hbar, bar_mask)


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        grid = make_grid_10x10(center=(-3.25, -0.35, 0), cell_size=0.36, buff=0.06, deleted_teal=False)
        g_lbl = T("100 cells (schematic)", size=26, color=TEXT, weight=BOLD).next_to(grid, UP, buff=0.18)
        t_lbl = T("20 chosen cells", size=24, color=CHOSEN_COL, weight=BOLD).next_to(grid.teal_cells, DOWN, buff=0.18)

        gel = make_dna_gel(center=(2.20, 0.55, 0), width=5.10)
        band_unt = make_gel_band_img(gel.band_w, gel.band_h, GENE_COL, alpha=1.0)
        band_unt.move_to([gel.lane_xs[0], gel.intact_y, 0])
        whole_mask = make_lane_question_mask(gel, lane_idx=1)

        sig_zero = ValueTracker(0.0)
        hbar = make_horiz_percent_bar(
            sig_zero, x0=gel.slab_x0, x1=gel.slab_x1,
            y=-2.05, height=0.38, label=None, color=GENE_COL, show_tick_label=True,
        )
        bar_mask_rect = Rectangle(
            width=hbar.bar_w - 0.04, height=hbar.bar_h + 0.08,
            fill_color="#12161E", fill_opacity=0.98, stroke_color="#465264", stroke_width=2.0,
        ).move_to(hbar.track.get_center())
        bar_mask_q = T("?", size=30, color=WHITE, weight=BOLD).move_to(bar_mask_rect.get_center())
        bar_mask = VGroup(bar_mask_rect, bar_mask_q)

        self.add(badge, stag, grid, g_lbl, gel, band_unt, whole_mask, hbar, bar_mask)

        self.at("20 are the chosen")
        self.play(FadeIn(t_lbl), grid.teal_cells.animate.set_stroke(GOLD, width=2.8), run_time=0.55)
        self.play(grid.teal_cells.animate.set_stroke(CHOSEN_COL, width=1.8), run_time=0.30)

        self.at("deletes it in all 20")
        # GREEN Cre sweeps across only the two TEAL rows removing all 20 BLUE dots; both '?' stay locked
        cre_sweep = make_cre_enzyme(scale=0.50, color=CRE_COL).move_to(grid.teal_cells.get_left() + LEFT * 0.44)
        self.play(FadeIn(cre_sweep), run_time=0.28)
        self.play(
            cre_sweep.animate.move_to(grid.teal_cells.get_right() + LEFT * 0.12),
            *[d.animate.set_opacity(0.0) for d in grid.teal_dots],
            run_time=1.05,
        )
        self.play(FadeOut(cre_sweep), run_time=0.22)

        self.at("what percent of signal")
        q_card = question_card("What percent of intact signal remains?", y=-3.12, size=28, max_w=10.2)
        self.play(FadeIn(q_card), run_time=0.45)
        self.finish()


# =============================================================================
# Scene 8: Silent Predict Pause (4.5 s)
# =============================================================================
class S08Pause(PredictPause):
    QUESTION = "What percent of intact signal remains?"
    CARD = {"y": -3.12, "size": 28, "max_w": 10.2}
    RING_AT = (-5.95, -3.12, 0)
    SECONDS = 4.5

    def backdrop(self):
        return _build_predict_world()


# =============================================================================
# Scene 9: College — Answer (80%)
# =============================================================================
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        grid = make_grid_10x10(center=(-3.25, -0.35, 0), cell_size=0.36, buff=0.06, deleted_teal=True)
        g_lbl = T("100 cells (schematic)", size=26, color=TEXT, weight=BOLD).next_to(grid, UP, buff=0.18)

        gel = make_dna_gel(center=(2.20, 0.55, 0), width=5.10)
        band_unt = make_gel_band_img(gel.band_w, gel.band_h, GENE_COL, alpha=1.0)
        band_unt.move_to([gel.lane_xs[0], gel.intact_y, 0])
        # 'whole' lane 80% brightness band sitting beneath its '?' mask initially
        band_whl = make_gel_band_img(gel.band_w, gel.band_h, GENE_COL, alpha=0.80)
        band_whl.move_to([gel.lane_xs[1], gel.intact_y, 0])
        whole_mask = make_lane_question_mask(gel, lane_idx=1)

        sig = ValueTracker(0.0)
        hbar = make_horiz_percent_bar(
            sig, x0=gel.slab_x0, x1=gel.slab_x1,
            y=-2.05, height=0.38, label=None, color=GENE_COL, show_tick_label=True,
        )
        bar_mask_rect = Rectangle(
            width=hbar.bar_w - 0.04, height=hbar.bar_h + 0.08,
            fill_color="#12161E", fill_opacity=0.98, stroke_color="#465264", stroke_width=2.0,
        ).move_to(hbar.track.get_center())
        bar_mask_q = T("?", size=30, color=WHITE, weight=BOLD).move_to(bar_mask_rect.get_center())
        bar_mask = VGroup(bar_mask_rect, bar_mask_q)

        # Question card removed immediately on scene start
        self.add(badge, stag, grid, g_lbl, gel, band_unt, band_whl, whole_mask, hbar, bar_mask)

        self.at("80 percent")
        whole_bar_lbl = T("whole: 80%", size=26, color=GENE_COL, weight=BOLD).next_to(
            hbar.track, UP, buff=0.14
        ).align_to(hbar.track, LEFT)
        self.play(
            FadeOut(whole_mask),
            FadeOut(bar_mask),
            sig.animate.set_value(0.80),
            FadeIn(whole_bar_lbl),
            run_time=0.75,
        )

        self.at("100 minus 20")
        eq1 = M("100 − 20 = 80", size=30, color=WHITE).next_to(grid, DOWN, buff=0.22)
        g_brk = Brace(grid.gray_cells, LEFT, color=DNA_COL, buff=0.12)
        self.play(FadeIn(eq1), Create(g_brk), run_time=0.65)

        self.at("80 out of 100")
        eq2 = M("80 / 100 = 80%", size=30, color=GENE_COL).next_to(eq1, DOWN, buff=0.20)
        self.play(FadeIn(eq2), run_time=0.55)

        self.at("whole tissue can hide")
        # Clean horizontal bracket comparing bright 'untouched' (100%) and still-bright 'whole' (80%) bands
        cmp_y = gel.intact_y - gel.band_h * 0.68
        cmp_line = Line([gel.lane_xs[0], cmp_y, 0], [gel.lane_xs[1], cmp_y, 0], color=GOLD, stroke_width=3.5)
        cmp_tl = Line([gel.lane_xs[0], cmp_y, 0], [gel.lane_xs[0], cmp_y + 0.14, 0], color=GOLD, stroke_width=3.5)
        cmp_tr = Line([gel.lane_xs[1], cmp_y, 0], [gel.lane_xs[1], cmp_y + 0.14, 0], color=GOLD, stroke_width=3.5)
        cmp_brk = VGroup(cmp_line, cmp_tl, cmp_tr)
        self.play(
            grid.teal_cells.animate.set_stroke(GOLD, width=3.5),
            rate_func=there_and_back,
            run_time=0.85,
        )
        self.play(Create(cmp_brk), run_time=0.45)
        self.finish()


# =============================================================================
# Scene 9b: College — Sort chosen cells & control band
# =============================================================================
class S09bColSort(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        grid = make_grid_10x10(center=(-3.25, -0.35, 0), cell_size=0.36, buff=0.06, deleted_teal=True)
        g_lbl = T("100 cells (schematic)", size=26, color=TEXT, weight=BOLD).next_to(grid, UP, buff=0.18)

        gel = make_dna_gel(center=(2.20, 0.55, 0), width=5.10)
        band_unt = make_gel_band_img(gel.band_w, gel.band_h, GENE_COL, alpha=1.0)
        band_unt.move_to([gel.lane_xs[0], gel.intact_y, 0])
        band_whl = make_gel_band_img(gel.band_w, gel.band_h, GENE_COL, alpha=0.80)
        band_whl.move_to([gel.lane_xs[1], gel.intact_y, 0])
        # Trace 'sorted' band (barely visible ~11% alpha so it reads on screen without printing any number)
        band_srt = make_gel_band_img(gel.band_w, gel.band_h, GENE_COL, alpha=0.11)
        band_srt.move_to([gel.lane_xs[2], gel.intact_y, 0])
        band_srt.set_opacity(0.0)

        sig = ValueTracker(0.80)
        hbar = make_horiz_percent_bar(
            sig, x0=gel.slab_x0, x1=gel.slab_x1,
            y=-2.05, height=0.38, label=None, color=GENE_COL, show_tick_label=True,
        )
        bar_lbl = T("whole: 80%", size=26, color=GENE_COL, weight=BOLD).next_to(
            hbar.track, UP, buff=0.14
        ).align_to(hbar.track, LEFT)

        tube = RoundedRectangle(corner_radius=0.28, width=1.28, height=2.05,
                                stroke_color=CHOSEN_COL, stroke_width=3,
                                fill_color="#1A222D", fill_opacity=0.92).move_to([-1.22, -0.38, 0])
        tube_lbl = T("sorted\nchosen cells", size=22, color=CHOSEN_COL, weight=BOLD).next_to(tube, DOWN, buff=0.22)

        self.add(badge, stag, grid, g_lbl, gel, band_unt, band_whl, band_srt, hbar, bar_lbl)

        self.at("sort the chosen cells")
        self.play(
            grid.gray_cells.animate.set_opacity(0.15),
            grid.gray_dots.animate.set_opacity(0.0),
            FadeIn(tube),
            run_time=0.50,
        )
        self.bring_to_front(grid.teal_cells)
        targets = []
        for idx, c in enumerate(grid.teal_cells):
            col = idx % 4
            row = idx // 4
            pos = tube.get_center() + np.array([(col - 1.5) * 0.26, -0.66 + row * 0.33, 0])
            targets.append(c.animate.scale(0.56).set_fill(CHOSEN_COL, opacity=0.78).set_stroke(CHOSEN_COL, width=2.0).move_to(pos))
        self.play(*targets, run_time=0.95)
        self.play(FadeIn(tube_lbl), run_time=0.35)

        self.at("intact band fades near zero")
        new_bar_lbl = T("sorted: near 0%", size=26, color=GENE_COL, weight=BOLD).next_to(
            hbar.track, UP, buff=0.14
        ).align_to(hbar.track, LEFT)
        self.play(
            band_srt.animate.set_opacity(1.0),
            sig.animate.set_value(0.03),
            swap(bar_lbl, new_bar_lbl, run_time=0.65),
            run_time=0.80,
        )

        self.at("a control gene")
        # Reveal bottom row of equal-brightness WHITE 'control' bands across all 3 lanes
        ctrl_bands = Group(*[
            make_gel_band_img(gel.band_w, gel.band_h * 0.85, WHITE, alpha=0.92).move_to([lx, gel.ctrl_y, 0])
            for lx in gel.lane_xs
        ])
        ctrl_lbl = T("control ✓", size=24, color=WHITE, weight=BOLD).next_to(
            [gel.tray_right, gel.ctrl_y, 0], RIGHT, buff=0.14
        )
        self.play(FadeIn(ctrl_bands), FadeIn(ctrl_lbl), run_time=0.75)
        self.finish()


# =============================================================================
# Scene 10: Graduate — Controls (floxed-only & Cre-only)
# =============================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Starts on College for hop to Graduate!
        stag = scope_tag("schematic")
        tp = TwoPanel("floxed-only", "Cre-only", colors=(LOX_COL, CRE_COL), top=1.60, bottom=-2.95, width=12.4, size=30)

        # Shared dashed WHITE horizontal reference line spanning both panels
        ref_y = -0.35
        y_bot = -2.35
        bar_h = ref_y - y_bot  # height of untouched growth = 2.0
        shared_ref = DashedLine([-5.85, ref_y, 0], [5.85, ref_y, 0],
                                color=DNA_COL, stroke_width=3.0, dash_length=0.16)
        ref_swatch = DashedLine([0.0, 0.0, 0.0], [0.68, 0.0, 0.0],
                                color=DNA_COL, stroke_width=3.0, dash_length=0.14)
        ref_txt = T("untouched growth", size=24, color=DNA_COL, weight=BOLD)
        ref_lbl = VGroup(ref_swatch, ref_txt).arrange(RIGHT, buff=0.16).move_to([0.0, 1.98, 0])

        # Bar trackers (max = 1.0 corresponds to ref_y)
        gl = ValueTracker(0.0)
        gr = ValueTracker(0.0)
        bar_l = make_readout_bar(gl, x=-2.20, y_bot=y_bot, width=0.82, height=bar_h,
                                 label=None, show_ref=False, color=GROWTH_COL, show_value=False)
        bar_r = make_readout_bar(gr, x=3.95, y_bot=y_bot, width=0.82, height=bar_h,
                                 label=None, show_ref=False, color=GROWTH_COL, show_value=False)

        # Cell cartoons inside each panel (clear below shared_ref; labels sit cleanly below cells)
        cell_l = Circle(radius=0.76, fill_color=CHOSEN_COL, fill_opacity=0.28,
                        stroke_color=CHOSEN_COL, stroke_width=3).move_to([-4.35, -1.28, 0])
        chr_l = make_chromosome(width=1.28, gene_w=0.45, height=0.14, floxed=True).move_to(cell_l.get_center())
        no_cre = T("no Cre", size=24, color=TEXT, weight=BOLD).next_to(cell_l, DOWN, buff=0.18)

        cell_r = Circle(radius=0.76, fill_color=CHOSEN_COL, fill_opacity=0.28,
                        stroke_color=CHOSEN_COL, stroke_width=3).move_to([1.80, -1.28, 0])
        chr_r = make_chromosome(width=1.28, gene_w=0.45, height=0.14, floxed=False).move_to(cell_r.get_center())
        cre_r = make_cre_enzyme(scale=0.33, color=CRE_COL).move_to(cell_r.get_center() + UP * 0.42)
        no_tags = T("no tags", size=24, color=TEXT, weight=BOLD).next_to(cell_r, DOWN, buff=0.18)

        self.add(badge, stag, tp, cell_l, chr_l, no_cre, cell_r, chr_r, cre_r, no_tags)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("suppose you test")
        self.play(Create(shared_ref), FadeIn(ref_lbl), FadeIn(bar_l), FadeIn(bar_r), run_time=0.70)

        self.at("floxed only cells")
        self.play(
            chr_l.chev_l.animate.scale(1.35),
            chr_l.chev_r.animate.scale(1.35),
            chr_l.gene.animate.set_stroke(WHITE, width=3.0),
            rate_func=there_and_back,
            run_time=0.85,
        )

        self.at("cre only cells")
        self.play(
            cre_r.animate.scale(1.35),
            chr_r.gene.animate.set_stroke(WHITE, width=3.0),
            rate_func=there_and_back,
            run_time=0.85,
        )

        self.at("both should match")
        chk_l = T("✓", size=34, color=GREEN, weight=BOLD).next_to(bar_l.frame, UP, buff=0.10)
        chk_r = T("✓", size=34, color=GREEN, weight=BOLD).next_to(bar_r.frame, UP, buff=0.10)
        self.play(gl.animate.set_value(1.0), gr.animate.set_value(1.0), run_time=0.80)
        self.play(FadeIn(chk_l), FadeIn(chk_r), run_time=0.35)

        self.at("if either differs")
        # Clear dashed RED-outlined failure bar beside each PURPLE bar (shorter left, taller right)
        fail_l = DashedVMobject(
            Rectangle(width=0.68, height=1.10, stroke_color=WARN_COL, stroke_width=3.5), num_dashes=18
        ).move_to([-1.25, y_bot + 1.10 / 2, 0])
        fail_r = DashedVMobject(
            Rectangle(width=0.68, height=2.55, stroke_color=WARN_COL, stroke_width=3.5), num_dashes=26
        ).move_to([4.90, y_bot + 2.55 / 2, 0])
        lbl_fl = T("failed control", size=22, color=WARN_COL, weight=BOLD).next_to(
            VGroup(bar_l.frame, fail_l), DOWN, buff=0.14
        )
        lbl_fr = T("failed control", size=22, color=WARN_COL, weight=BOLD).next_to(
            VGroup(bar_r.frame, fail_r), DOWN, buff=0.14
        )
        self.play(
            FadeOut(chk_l), FadeOut(chk_r),
            Create(fail_l), Create(fail_r),
            FadeIn(lbl_fl), FadeIn(lbl_fr),
            run_time=0.75,
        )
        self.finish()


# =============================================================================
# Scene 11: Graduate — Extra & missed deletion patches
# =============================================================================
class S11GradLimit(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")

        # Frame 0: ~5 missed TEAL cells ALREADY hold intact BLUE dots (unmarked);
        # other TEAL cells lost their BLUE dot; all GRAY cells keep intact BLUE dots.
        slice_g = make_patch_tissue_slice(center=(0.0, 0.15, 0), scale=0.88, stray_deleted=False)
        self.add(badge, stag, slice_g)

        self.at("hit a stray other cell")
        # Brief flash of GREEN Cre on left stray patch of 5 GRAY cells -> BLUE dots loop out & disappear
        flash_cre = make_cre_enzyme(scale=0.52, color=CRE_COL).move_to(slice_g.stray_patch_cells.get_center())
        loops = VGroup(*[
            Circle(radius=0.13, stroke_color=GENE_COL, stroke_width=3.2, fill_opacity=0).move_to(d.get_center())
            for d in slice_g.stray_patch_dots
        ])
        self.play(FadeIn(flash_cre, scale=0.7), run_time=0.28)
        self.play(
            *[d.animate.set_opacity(0.0) for d in slice_g.stray_patch_dots],
            FadeIn(loops),
            FadeOut(flash_cre),
            run_time=0.45,
        )
        extra_lbl = T("extra deletion", size=26, color=WARN_COL, weight=BOLD).move_to([-4.65, -0.55, 0])
        extra_ldr = Line(extra_lbl.get_right() + RIGHT * 0.10, slice_g.extra_ring.get_left(),
                         color=WARN_COL, stroke_width=2.6)
        self.play(
            *[lp.animate.shift(UP * 0.45 + LEFT * 0.25).set_opacity(0.0) for lp in loops],
            Create(slice_g.extra_ring),
            FadeIn(extra_lbl),
            Create(extra_ldr),
            run_time=0.65,
        )

        self.at("or miss a chosen one")
        # Add bold dashed RED outline around the ~5 TEAL cells that ALREADY held BLUE dots from frame 0
        missed_lbl = T("missed deletion", size=26, color=WARN_COL, weight=BOLD).move_to([4.65, 0.35, 0])
        missed_ldr = Line(missed_lbl.get_left() + LEFT * 0.10, slice_g.missed_ring.get_right(),
                          color=WARN_COL, stroke_width=2.6)
        self.play(
            Create(slice_g.missed_ring),
            FadeIn(missed_lbl),
            Create(missed_ldr),
            run_time=0.70,
        )

        self.at("create false or hidden effects")
        self.play(slice_g.extra_ring.animate.set_stroke(width=7.5), rate_func=there_and_back, run_time=0.65)
        self.play(slice_g.missed_ring.animate.set_stroke(width=7.5), rate_func=there_and_back, run_time=0.65)

        self.at("always test each cell")
        # Two subtle WHITE pointers from 'chosen cells' and 'other cells' down to minimal badge
        badge_test = boxed_label("DNA test: check each group", color=WHITE, size=24, pad=0.18,
                                 stroke=2.4, fill_opacity=0.12).move_to([0.0, -2.85, 0])
        ptr_other = Arrow(slice_g.outer.get_bottom() + LEFT * 1.45, badge_test.get_top() + LEFT * 1.15,
                          color=OTHER_COL, stroke_width=2.8, buff=0.08)
        ptr_chosen = Arrow(slice_g.outer.get_bottom() + RIGHT * 1.45, badge_test.get_top() + RIGHT * 1.15,
                           color=CHOSEN_COL, stroke_width=2.8, buff=0.08)
        lbl_other = T("other cells", size=22, color=OTHER_COL, weight=BOLD).next_to(ptr_other, LEFT, buff=0.14)
        lbl_chosen = T("chosen cells", size=22, color=CHOSEN_COL, weight=BOLD).next_to(ptr_chosen, RIGHT, buff=0.14)
        self.play(
            FadeIn(badge_test),
            GrowArrow(ptr_other), GrowArrow(ptr_chosen),
            FadeIn(lbl_other), FadeIn(lbl_chosen),
            run_time=0.75,
        )
        self.finish()


# =============================================================================
# Scene 13: Close — Full HopLadder fills in sequence beside mapped tissue
# =============================================================================
class S13Close(SpokenScene):
    def construct(self):
        stag = scope_tag("schematic")
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.72,
            y_bottom=-2.45,
            spacing=1.35,
            text_w=4.4,
            hex_h=0.72,
            level_size=24,
            title_size=25,
            note_size=22,
        )
        # Carried tissue slice at right matching s11_grad_limit (NO PINK or ORANGE)
        slice_g = make_patch_tissue_slice(
            center=(3.25, -0.05, 0), scale=0.72,
            stray_deleted=True, show_extra_ring=True, show_missed_ring=True,
        )
        extra_lbl = T("extra deletion", size=22, color=WARN_COL, weight=BOLD).next_to(
            slice_g.outer, UP, buff=0.18
        ).shift(LEFT * 1.15)
        missed_lbl = T("missed deletion", size=22, color=WARN_COL, weight=BOLD).next_to(
            slice_g.outer, DOWN, buff=0.18
        ).shift(RIGHT * 0.95)
        self.add(lad, slice_g, extra_lbl, missed_lbl, stag)

        r0 = lad.fill(0, "Marked DNA can be removed")
        r1 = lad.fill(1, "Cre driver directs\nCre production")
        r2 = lad.fill(2, "Separate cells to test deletion")
        r3 = lad.fill(3, "Check controls and\nactual targeting")

        self.at("cre")
        self.play(FadeIn(r0, shift=RIGHT * 0.15), run_time=0.45)

        self.at("deletes")
        self.play(FadeIn(r1, shift=RIGHT * 0.15), run_time=0.45)

        self.at("gene")
        self.play(FadeIn(r2, shift=RIGHT * 0.15), run_time=0.45)

        self.at("cre", nth=1)
        self.play(FadeIn(r3, shift=RIGHT * 0.15), run_time=0.45)
        self.finish()


# =============================================================================
# Scene 14: Standard End Card
# =============================================================================
class S14End(EndCard):
    LINE = "Cre-lox deletes a tagged gene wherever Cre acts, so check where that really was."
