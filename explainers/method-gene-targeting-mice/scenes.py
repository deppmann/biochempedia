"""
Gene Targeting: Knockout and Knock-in Mice — STEMhop ladder teaching film.

COLOUR MAP (one colour per concept for the entire film):
- TEAL (#3FB8C0)      : working version of the chosen gene, AND working protein made from it
- ORANGE (#F08A3C)    : targeted change (interrupted knockout segment or short knock-in substitution)
- GOLD (#D4A843)      : drug resistance gene, AND current rung highlight on the ladder badge
- PURPLE (#B07AE8)    : cell rims of embryonic stem (ES) cells and their descendants
- HOST_BLUE (#5B9BF0) : thin cell rims of host embryo cells
- DNA_GREY (#8B939E)  : DNA outside the targeted change (never used for text labels)
- CHECK_GREEN (#5FD38D): verification checkmark on the correctly targeted cell
- TEXT                : all labels, headings, outlines, and ladder rails/rungs (full opacity)

ONE PICTURE OF THE WORLD (carried across scenes):
A schematic DNA strip with patterned gray flanking DNA and a central TEAL working gene
(replaced by an interrupted ORANGE knockout segment or a short ORANGE knock-in substitution).
That strip lives inside purple-rimmed ES cells (or thin blue-rimmed host cells in the embryo),
pairs into diploid copies for carriers and littermates, and drives a schematic cell-count plot
comparing working-copy littermates against knockout mice.

PER-SCENE PLAN (what changes on screen and what drives it):
- s00_g7_hook          : Zoom into a schematic patch of cells, pull out one DNA strip, highlight
                         one TEAL gene segment, and unfold a question mark next to it.
- s01_title            : Standard TitleCard (LESSON="Methods Library", TITLE=script title).
- s02_g7_recipe        : Fold DNA strip into a recipe page, rewrite one TEAL line in ORANGE,
                         fold back, then transform one strip into a knockout change and show a
                         second strip with a knock-in substitution.
- s03_hs_cells         : Hex hops Grade 7 -> High school. Zoom out to dish of purple-rimmed ES
                         cells that divide to fill the dish, differentiate into nerve/blood/skin
                         cell shapes, then zoom into one cell and slide in supplied DNA with
                         matching gray flanks and an ORANGE+GOLD change.
- s04_hs_exchange      : Pull back briefly to dish so one rare cell lights up, zoom back in,
                         align matching gray stretches, outline matches, and exchange DNA across
                         both flanks to replace TEAL with ORANGE+GOLD (one copy of two).
- s05_hs_check         : Pull back to three ES cells (untouched, random insert, targeted). Label
                         GOLD drug protection, fade unprotected cell on drug addition, outline
                         random insert's untouched TEAL site, sample survivors into schematic
                         DNA tests, checkmark only the targeted cell and fade the other.
- s06_hs_inherit       : Divide checked ES cell, inject into hollow blue-rimmed embryo cross-
                         section, dissolve into mixed blue/purple tissue, branch one purple cell
                         into TEAL vs ORANGE egg/sperm boxes, advance ORANGE + partner TEAL to
                         offspring, run schematic DNA test, tag carrier.
- s07_hs_uses          : Keep paired gene strips small at center; pop in immune cell cluster,
                         dividing tissue cluster, and vial + protein symbol in turn for each clause.
- s08_col_compare      : Hex hops High school -> College. Cross two carrier boxes to form
                         working-copies (2 TEAL) and knockout (2 ORANGE) offspring groups; count
                         age-matched samples and plot the common starting count on schematic axes.
- s09_col_predict      : Continue same schematic plot; grow both lines from common start to end
                         counts (shallower ORANGE, steeper TEAL) and present the predict question.
- s10_pause            : PredictPause holding the schematic plot, counts, and question for 4.5 s.
- s11_col_answer       : Mark both count increases with brackets; show TEAL gene tagged needed /
                         dimmed enough?; swap to schematic patches for slower division and more
                         cell death, then return to paired DNA strips.
- s12_grad_verify      : Hex hops College -> Graduate. Beside paired strips run schematic working-
                         protein test (TEAL active, ORANGE none), then show shortened TEAL protein
                         with still works? warning.
- s13_grad_background  : Expand gray flanking DNA around TEAL and ORANGE littermate strips with
                         matching patterns (genetic background), highlight differing hatch stretch
                         beside ORANGE (from ES cells), and show small growth lines with ?.
- s14_grad_compensation: Step through gene A off, gene B (related gene) off, and A and B off
                         against the same TEAL reference trace on a schematic plot (possible outcome).
- s15_grad_enabled     : Keep paired strips small at center; pop in tissue-specific deletions,
                         inherited disease models, and gene interactions objects in turn.
- s16_close            : Return to paired strips and schematic cell-count plot; expand corner
                         badge into full HopLadder at left and fill all four rungs on cue.
- s17_end              : Standard EndCard with exact endLine from script.json.
"""
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film colour map
ORANGE = "#F08A3C"
PURPLE = "#B07AE8"
HOST_BLUE = "#5B9BF0"
DNA_GREY = "#8B939E"
CHECK_GREEN = "#5FD38D"
LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]

# Schematic growth model (computed deterministically for the plot scenes)
AGE_START, AGE_END = 0.0, 4.0
COUNT_START = 100.0
WORKING_RATE = 0.28   # exponential growth constant (schematic)
KNOCKOUT_RATE = 0.13  # shallower growth constant (schematic)


def working_count(age):
    return COUNT_START * np.exp(WORKING_RATE * age)


def knockout_count(age):
    return COUNT_START * np.exp(KNOCKOUT_RATE * age)


# ------------------------------------------------------------------ Level badge helper
def level_badge(level_index):
    """Consistent top-left mini HopLadder badge (x -6.3..-3.6, y 1.7..3.5).
    Four rungs (Grade 7 at bottom, Graduate at top), current rung in GOLD, Hex standing on it.
    """
    x = -5.92
    half = 0.22
    y_bot = 1.92
    step = 0.42
    top = y_bot + 3 * step

    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, top + 0.24, 0],
             color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * step, 0], [x + half, y_bot + i * step, 0],
             color=TEXT, stroke_width=3.6)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line(
        [x - half * 0.85, y_bot + level_index * step, 0],
        [x + half * 0.85, y_bot + level_index * step, 0],
        color=GOLD, stroke_width=5.0,
    )
    gold_rung.layout_ok = True

    hx = hex_mascot(0.38)
    hx.move_to([x, y_bot + level_index * step + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.20, y_bot + level_index * step, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.55:
        label.scale_to_fit_width(-3.55 - label.get_left()[0])

    g = VGroup(rails, rungs, gold_rung, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_rung
    g.hex = hx
    g.label = label
    g.level_index = level_index
    g.rung_x = x
    g.y_bot = y_bot
    g.step = step
    g.half = half
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung on the badge, moving the gold rung and swapping the label."""
    old_level = badge.level_index
    target_y = badge.y_bot + new_level * badge.step
    hex_target = np.array([badge.rung_x, target_y + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([badge.rung_x + badge.half + 0.20, target_y, 0], aligned_edge=LEFT)
    if new_label.get_right()[0] > -3.55:
        new_label.scale_to_fit_width(-3.55 - new_label.get_left()[0])

    old_label = badge.label
    badge.remove(old_label)
    badge.level_index = new_level
    badge.label = new_label

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(hex_target),
        badge.gold.animate.move_to([badge.rung_x, target_y, 0]),
        FadeOut(old_label),
        run_time=run_time * 0.55,
        rate_func=smooth,
    )
    scene.remove(old_label)
    badge.add(new_label)
    scene.play(
        FadeIn(new_label, shift=RIGHT * 0.08),
        run_time=run_time * 0.45,
        rate_func=smooth,
    )
    scene.play(
        badge.animate.scale(1.16),
        rate_func=there_and_back,
        run_time=0.22,
    )


# ------------------------------------------------------------------ Shared schematic builders
def dna_flank(width=2.0, height=0.38, pattern="diag", color=DNA_GREY, side="left"):
    """A gray flanking DNA strip with simple deterministic line patterns to show matching regions."""
    rect = Rectangle(
        width=width, height=height,
        stroke_color=color, stroke_width=2.4,
        fill_color=color, fill_opacity=0.22,
    )
    lines = VGroup()
    n = max(3, int(width / 0.30))
    for i in range(n):
        fx = -width / 2 + (i + 0.5) * width / n
        if pattern == "diag":
            a = np.array([fx - 0.08, -height / 2 + 0.04, 0])
            b = np.array([fx + 0.08, height / 2 - 0.04, 0])
            lines.add(Line(a, b, stroke_color=color, stroke_width=2.0))
        elif pattern == "ticks":
            a = np.array([fx, -height / 2 + 0.04, 0])
            b = np.array([fx, height / 2 - 0.04, 0])
            lines.add(Line(a, b, stroke_color=color, stroke_width=2.0))
        elif pattern == "cross":
            a = np.array([fx - 0.08, -height / 2 + 0.04, 0])
            b = np.array([fx + 0.08, height / 2 - 0.04, 0])
            c = np.array([fx - 0.08, height / 2 - 0.04, 0])
            d = np.array([fx + 0.08, -height / 2 + 0.04, 0])
            lines.add(Line(a, b, stroke_color=color, stroke_width=1.8),
                      Line(c, d, stroke_color=color, stroke_width=1.8))
        else:  # "alt" (distinct hatch for ES-cell flanking DNA)
            a = np.array([fx + 0.09, -height / 2 + 0.03, 0])
            b = np.array([fx - 0.09, height / 2 - 0.03, 0])
            lines.add(Line(a, b, stroke_color=GOLD, stroke_width=2.4))
    g = VGroup(rect, lines)
    g.rect = rect
    return g


def dna_strip(kind="teal", flank_w=2.0, gene_w=1.8, h=0.40, with_gold=False,
              left_pat="diag", right_pat="ticks", center=ORIGIN):
    """Build a consistent DNA strip: gray flank | gene segment | gray flank.

    kind:
      "teal"     : intact working gene (TEAL)
      "knockout" : interrupted ORANGE segment (gap in the middle + broken inner bars)
      "knockin"  : intact TEAL gene with a short ORANGE substitution inside
      "blank"    : plain gray DNA only
    """
    left = dna_flank(flank_w, h, pattern=left_pat, side="left")
    right = dna_flank(flank_w, h, pattern=right_pat, side="right")

    if kind == "teal":
        gene = RoundedRectangle(
            corner_radius=0.06, width=gene_w, height=h + 0.06,
            stroke_color=TEAL, stroke_width=3.2,
            fill_color=TEAL, fill_opacity=0.55,
        )
    elif kind == "knockout":
        if with_gold:
            pw = (gene_w - 0.16) * 0.30
            gw = (gene_w - 0.16) * 0.40
            o_l = RoundedRectangle(corner_radius=0.04, width=pw, height=h + 0.06,
                                   stroke_color=ORANGE, stroke_width=3.0, fill_color=ORANGE, fill_opacity=0.55)
            gold_seg = RoundedRectangle(corner_radius=0.04, width=gw, height=h + 0.06,
                                        stroke_color=GOLD, stroke_width=3.0, fill_color=GOLD, fill_opacity=0.65)
            o_r = RoundedRectangle(corner_radius=0.04, width=pw, height=h + 0.06,
                                   stroke_color=ORANGE, stroke_width=3.0, fill_color=ORANGE, fill_opacity=0.55)
            gene = VGroup(o_l, gold_seg, o_r).arrange(RIGHT, buff=0.08)
            gene.gold_seg = gold_seg
        else:
            pw = (gene_w - 0.32) / 2
            o_l = RoundedRectangle(corner_radius=0.04, width=pw, height=h + 0.06,
                                   stroke_color=ORANGE, stroke_width=3.0, fill_color=ORANGE, fill_opacity=0.55)
            gap_l = Line([-0.08, -h * 0.42, 0], [0.08, h * 0.42, 0], color=ORANGE, stroke_width=3.0)
            o_r = RoundedRectangle(corner_radius=0.04, width=pw, height=h + 0.06,
                                   stroke_color=ORANGE, stroke_width=3.0, fill_color=ORANGE, fill_opacity=0.55)
            gene = VGroup(o_l, gap_l, o_r).arrange(RIGHT, buff=0.10)
    elif kind == "knockin":
        base = RoundedRectangle(
            corner_radius=0.06, width=gene_w, height=h + 0.06,
            stroke_color=TEAL, stroke_width=3.2,
            fill_color=TEAL, fill_opacity=0.45,
        )
        sub = Rectangle(
            width=gene_w * 0.28, height=h + 0.06,
            stroke_color=ORANGE, stroke_width=3.0,
            fill_color=ORANGE, fill_opacity=0.78,
        ).move_to(base)
        gene = VGroup(base, sub)
    else:
        gene = dna_flank(gene_w, h, pattern="cross")

    strip = VGroup(left, gene, right).arrange(RIGHT, buff=0.04).move_to(center)
    strip.left_flank = left
    strip.gene = gene
    strip.right_flank = right
    return strip


def cell_blob(radius=0.52, rim_color=PURPLE, fill_opacity=0.14, center=ORIGIN, stroke_w=4.0):
    c = Circle(radius=radius, stroke_color=rim_color, stroke_width=stroke_w,
               fill_color=rim_color, fill_opacity=fill_opacity).move_to(center)
    return c


def schematic_protein(color=TEAL, width=1.1, height=0.58, intact=True):
    """Simple geometric protein symbol (no molecular structure!): rounded capsule or shortened notch."""
    if intact:
        body = RoundedRectangle(
            corner_radius=height * 0.45, width=width, height=height,
            stroke_color=color, stroke_width=3.2, fill_color=color, fill_opacity=0.55,
        )
        notch = Arc(radius=height * 0.22, start_angle=PI * 0.6, angle=PI * 0.8,
                    stroke_color=BG, stroke_width=4.0).move_to(body.get_right() + LEFT * 0.08)
        return VGroup(body, notch)
    else:
        body = RoundedRectangle(
            corner_radius=height * 0.40, width=width * 0.62, height=height * 0.85,
            stroke_color=color, stroke_width=3.2, fill_color=color, fill_opacity=0.55,
        )
        cut = Line(body.get_left() + UP * height * 0.42, body.get_left() + DOWN * height * 0.42,
                   color=ORANGE, stroke_width=4.5)
        return VGroup(body, cut)


def schematic_tag(text="schematic"):
    t = T(text, size=24, color=TEXT)
    return t.move_to([FRAME_X - 0.2 - t.width / 2, -FRAME_Y + 0.3 + t.height / 2, 0])


def count_plot(box=(-4.2, 3.8, -1.7, 2.3)):
    """Shared schematic cell-count plot used across College and Close scenes."""
    P = Plot(
        box=box,
        xr=(AGE_START, AGE_END),
        yr=(0, 350),
        xticks=[(0, "0"), (1, "1"), (2, "2"), (3, "3"), (4, "4")],
        yticks=[(0, "0"), (100, "100"), (200, "200"), (300, "300")],
        xlabel="age (schematic)",
        ylabel="cell count",
        color=TEXT,
        size=24,
        label_size=26,
        stroke=3.2,
    )
    return P


def check_mark(color=CHECK_GREEN, size=0.55):
    p1 = np.array([-size * 0.45, -size * 0.05, 0])
    p2 = np.array([-size * 0.10, -size * 0.42, 0])
    p3 = np.array([size * 0.50, size * 0.38, 0])
    m = VMobject(stroke_color=color, stroke_width=6.5)
    m.set_points_as_corners([p1, p2, p3])
    m.set_cap_style(CapStyleType.ROUND)
    m.joint_type = LineJointType.ROUND
    return m


def tissue_patch(n_cols=5, n_rows=3, radius=0.52, rim_color=HOST_BLUE, seed=7, center=ORIGIN,
                 highlight_idx=None, purple_indices=()):
    """Deterministic patch of schematic cells packed cleanly."""
    rng = np.random.default_rng(seed)
    cells = VGroup()
    dx = radius * 1.92
    dy = radius * 1.72
    for r in range(n_rows):
        for c in range(n_cols):
            idx = r * n_cols + c
            ox = (c - (n_cols - 1) / 2) * dx + (radius * 0.45 if r % 2 else -radius * 0.45)
            oy = (r - (n_rows - 1) / 2) * dy
            jx, jy = rng.uniform(-0.08, 0.08), rng.uniform(-0.08, 0.08)
            col = PURPLE if idx in purple_indices else rim_color
            cell = cell_blob(radius=radius * rng.uniform(0.92, 1.04), rim_color=col,
                             fill_opacity=0.22 if idx == highlight_idx else 0.13,
                             center=[ox + jx, oy + jy, 0], stroke_w=3.8)
            nuc = Dot(cell.get_center() + np.array([rng.uniform(-0.10, 0.10), rng.uniform(-0.08, 0.08), 0]),
                      radius=radius * 0.24, color=col, fill_opacity=0.35)
            cells.add(VGroup(cell, nuc))
    cells.move_to(center)
    return cells


# ================================================================== SCENES
class S00G7Hook(SpokenScene):
    """Hook scene (no level badge, per TASK.md override)."""
    def construct(self):
        patch = tissue_patch(n_cols=5, n_rows=3, radius=0.58, rim_color=HOST_BLUE, seed=11,
                             center=[0, 0.15, 0], highlight_idx=7)
        tag = T("mouse tissue", size=30, color=TEXT, weight=BOLD).next_to(patch, UP, buff=0.32)
        stag = schematic_tag("schematic")

        # Show tissue patch right away
        self.add(stag)
        self.play(FadeIn(patch, lag_ratio=0.05), FadeIn(tag), run_time=1.0)

        # Zoom into center cell and pull out many gray DNA strips
        target_cell = patch[7]
        self.at("thousands of genes")
        zoom_cell = Circle(radius=2.25, stroke_color=HOST_BLUE, stroke_width=4.5,
                           fill_color=HOST_BLUE, fill_opacity=0.10).move_to([0, 0.1, 0])
        bg_strips = VGroup(*[
            dna_strip("blank", flank_w=1.2, gene_w=1.0, h=0.22,
                      center=[0, 0.1 + y, 0]).set_opacity(0.65)
            for y in [-1.25, -0.75, 0.95, 1.45]
        ])
        chosen_strip = dna_strip("teal", flank_w=2.3, gene_w=2.1, h=0.46, center=[0, 0.1, 0])
        self.play(
            ReplacementTransform(target_cell[0].copy(), zoom_cell),
            FadeOut(patch), FadeOut(tag),
            FadeIn(bg_strips, lag_ratio=0.1),
            FadeIn(chosen_strip, scale=0.4),
            run_time=1.2,
        )

        # Enlarge chosen strip clearly
        self.at("How do scientists")
        self.play(
            FadeOut(bg_strips), FadeOut(zoom_cell),
            chosen_strip.animate.scale(1.22).move_to([0, 0.2, 0]),
            run_time=1.0,
        )

        # Outline the TEAL gene segment and unfold a question mark
        self.at("just one")
        outline = SurroundingRectangle(
            chosen_strip.gene, color=GOLD, stroke_width=5.0, buff=0.16, corner_radius=0.12
        )
        outline.layout_ok = True
        qmark = T("?", size=84, color=GOLD, weight=BOLD).next_to(outline, UP, buff=0.28)
        gene_lab = T("one chosen gene", size=30, color=TEAL, weight=BOLD).next_to(outline, DOWN, buff=0.35)
        self.play(Create(outline), FadeIn(qmark, shift=UP * 0.25), FadeIn(gene_lab), run_time=0.9)

        self.at("to the animal")
        self.play(
            qmark.animate.scale(1.18),
            rate_func=there_and_back,
            run_time=0.8,
        )
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Gene Targeting: Knockout and Knock-in Mice"


class S02G7Recipe(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = schematic_tag("schematic")
        strip = dna_strip("teal", flank_w=2.4, gene_w=2.2, h=0.48, center=[0, 0.15, 0])
        self.add(badge, stag, strip)

        # Build recipe page and transform strip into it
        self.at("recipe")
        page_bg = RoundedRectangle(
            corner_radius=0.16, width=7.2, height=4.1,
            stroke_color=TEXT, stroke_width=3.2, fill_color=BG, fill_opacity=0.96,
        ).move_to([0, 0.05, 0])
        page_title = T("Recipe (analogy)", size=28, color=TEXT, weight=BOLD).move_to([0, 1.55, 0])
        lines_text = [
            "1. Stir the base evenly",
            "2. Warm slowly for ten minutes",
            "3. Add one pinch of spice",
            "4. Cool before serving",
        ]
        recipe_lines = VGroup()
        for i, lt in enumerate(lines_text):
            col = TEAL if i == 2 else TEXT
            t = T(lt, size=28, color=col, weight=BOLD if i == 2 else NORMAL)
            t.move_to([-3.0, 0.85 - i * 0.72, 0], aligned_edge=LEFT)
            recipe_lines.add(t)
        underline = Line(
            recipe_lines[2].get_corner(DL) + DOWN * 0.08,
            recipe_lines[2].get_corner(DR) + DOWN * 0.08,
            color=TEAL, stroke_width=4.0,
        )
        recipe_grp = VGroup(page_bg, page_title, recipe_lines, underline)
        self.play(ReplacementTransform(strip.copy(), page_bg), FadeOut(strip),
                  FadeIn(page_title), FadeIn(recipe_lines), Create(underline), run_time=1.0)

        # Wait — "changing one line" precedes "recipe" in the audio!
        # Let's check exact order in s02_g7_recipe words.json:
        # "changing@2.06 one@2.46 line@2.80 ... recipe@3.80 ... knockout@6.72 ... knock@9.94"
        # Replace line 3 with ORANGE right after recipe appears
        new_line = T("3. Change this one line", size=28, color=ORANGE, weight=BOLD)
        new_line.move_to(recipe_lines[2].get_left(), aligned_edge=LEFT)
        new_ul = Line(
            new_line.get_corner(DL) + DOWN * 0.08,
            new_line.get_corner(DR) + DOWN * 0.08,
            color=ORANGE, stroke_width=4.0,
        )
        self.play(
            swap(recipe_lines[2], new_line, run_time=0.7),
            Transform(underline, new_ul, run_time=0.7),
        )

        # Fold back to DNA strip before "knockout"
        self.at("A knockout")
        ko_base = dna_strip("teal", flank_w=2.1, gene_w=1.9, h=0.42, center=[0.0, 0.85, 0])
        ko_target = dna_strip("knockout", flank_w=2.1, gene_w=1.9, h=0.42, center=[0.0, 0.85, 0])
        ko_lab = T("knockout change", size=30, color=ORANGE, weight=BOLD).next_to(ko_target, RIGHT, buff=0.35)
        if ko_lab.get_right()[0] > 6.3:
            ko_base.shift(LEFT * 1.1)
            ko_target.shift(LEFT * 1.1)
            ko_lab.next_to(ko_target, RIGHT, buff=0.32)
        self.play(
            FadeOut(page_bg), FadeOut(page_title),
            FadeOut(recipe_lines[0]), FadeOut(recipe_lines[1]), FadeOut(recipe_lines[3]),
            FadeOut(underline), FadeOut(new_line),
            FadeIn(ko_base),
            run_time=0.6,
        )
        self.play(
            ReplacementTransform(ko_base.gene, ko_target.gene),
            FadeIn(ko_lab, shift=LEFT * 0.15),
            run_time=0.9,
        )
        ko_full = VGroup(ko_base.left_flank, ko_target.gene, ko_base.right_flank)

        # Knock-in on a second strip
        self.at("A knock")
        ki_base = dna_strip("teal", flank_w=2.1, gene_w=1.9, h=0.42, center=ko_target.get_center() + DOWN * 1.45)
        ki_target = dna_strip("knockin", flank_w=2.1, gene_w=1.9, h=0.42, center=ki_base.get_center())
        ki_lab = T("knock-in change", size=30, color=ORANGE, weight=BOLD).next_to(ki_target, RIGHT, buff=0.32)
        self.play(FadeIn(ki_base), run_time=0.5)
        self.play(
            ReplacementTransform(ki_base.gene, ki_target.gene),
            FadeIn(ki_lab, shift=LEFT * 0.15),
            run_time=0.9,
        )
        ki_full = VGroup(ki_base.left_flank, ki_target.gene, ki_base.right_flank)

        # Keep TEAL original strip as starting material with knockout design small above it
        orig_strip = dna_strip("teal", flank_w=2.2, gene_w=2.0, h=0.44, center=[0, -0.45, 0])
        orig_lab = T("original gene", size=28, color=TEAL, weight=BOLD).next_to(orig_strip, DOWN, buff=0.25)
        self.play(
            FadeOut(ki_full), FadeOut(ki_lab), FadeOut(ko_lab),
            ko_full.animate.scale(0.75).move_to([0, 1.0, 0]),
            FadeIn(orig_strip), FadeIn(orig_lab),
            run_time=0.85,
        )
        self.finish()


class S03HsCells(SpokenScene):
    def construct(self):
        # Start on Grade 7 badge so the hop to High school is visible on cue
        badge = level_badge(0)
        stag = schematic_tag("schematic")
        orig_strip = dna_strip("teal", flank_w=2.2, gene_w=2.0, h=0.44, center=[0, -0.45, 0])
        self.add(badge, stag, orig_strip)

        # Hop to High school on "researchers use embryonic"
        self.at("researchers use embryonic")
        hop_badge(self, badge, 1, run_time=0.6)

        # Zoom out to dish of purple-rimmed ES cells
        dish = Circle(radius=2.55, stroke_color=TEXT, stroke_width=3.5,
                      fill_color=BG, fill_opacity=0.2).move_to([0.6, -0.15, 0])
        es_lab = T("embryonic stem cells", size=28, color=PURPLE, weight=BOLD).next_to(dish, UP, buff=0.22)
        seed_cells = VGroup(*[
            cell_blob(radius=0.38, rim_color=PURPLE, fill_opacity=0.18,
                      center=dish.get_center() + np.array([dx, dy, 0]))
            for dx, dy in [(-0.7, 0.3), (0.6, 0.4), (0.0, -0.6)]
        ])
        self.play(
            ReplacementTransform(orig_strip, seed_cells[1]),
            Create(dish),
            FadeIn(seed_cells[0]), FadeIn(seed_cells[2]),
            FadeIn(es_lab),
            run_time=1.0,
        )

        self.at("ES cells")
        es_short = T("ES cells", size=30, color=PURPLE, weight=BOLD).move_to(es_lab)
        self.play(swap(es_lab, es_short, run_time=0.55))

        # Grow in a dish: cells multiply deterministically to fill dish
        self.at("grow in a dish")
        rng = np.random.default_rng(19)
        extra_cells = VGroup()
        positions = [
            (-1.4, -0.2), (-0.8, -0.9), (0.0, 0.1), (0.7, -0.9), (1.4, -0.1),
            (-0.2, 1.1), (1.0, 1.1), (-1.1, 1.0), (0.1, -1.5), (-1.2, -1.4),
            (1.3, -1.3), (-1.7, 0.5),
        ]
        for dx, dy in positions:
            c = cell_blob(radius=rng.uniform(0.30, 0.38), rim_color=PURPLE, fill_opacity=0.16,
                          center=dish.get_center() + np.array([dx, dy, 0]))
            extra_cells.add(c)
        self.play(LaggedStart(*[GrowFromCenter(c) for c in extra_cells], lag_ratio=0.07), run_time=1.1)

        # Form every tissue: three descendant cell shapes with purple rims
        self.at("form every tissue")
        # Nerve-like cell (long), blood-like cell (round), skin-like cell (flat)
        nerve = VGroup(
            Circle(radius=0.30, stroke_color=PURPLE, stroke_width=4, fill_color=PURPLE, fill_opacity=0.2),
            Line([0.30, 0, 0], [1.45, 0, 0], stroke_color=PURPLE, stroke_width=4),
            Line([1.45, 0, 0], [1.75, 0.25, 0], stroke_color=PURPLE, stroke_width=3.5),
            Line([1.45, 0, 0], [1.75, -0.25, 0], stroke_color=PURPLE, stroke_width=3.5),
        ).move_to([-2.4, -1.1, 0])
        nerve_lab = T("nerve-like", size=26, color=TEXT).next_to(nerve, DOWN, buff=0.2)

        blood = Circle(radius=0.45, stroke_color=PURPLE, stroke_width=4.5,
                       fill_color=PURPLE, fill_opacity=0.28).move_to([0.4, -1.1, 0])
        blood_dimple = Circle(radius=0.18, stroke_color=PURPLE, stroke_width=2.5,
                              fill_color=BG, fill_opacity=0.6).move_to(blood)
        blood_grp = VGroup(blood, blood_dimple)
        blood_lab = T("blood-like", size=26, color=TEXT).next_to(blood_grp, DOWN, buff=0.2)

        skin = RoundedRectangle(corner_radius=0.12, width=1.6, height=0.58,
                                stroke_color=PURPLE, stroke_width=4, fill_color=PURPLE,
                                fill_opacity=0.22).move_to([3.2, -1.1, 0])
        skin_lab = T("skin-like", size=26, color=TEXT).next_to(skin, DOWN, buff=0.2)

        self.play(
            FadeOut(dish), FadeOut(extra_cells), FadeOut(seed_cells), FadeOut(es_short),
            FadeIn(nerve, shift=LEFT * 0.2), FadeIn(nerve_lab),
            FadeIn(blood_grp, scale=0.6), FadeIn(blood_lab),
            FadeIn(skin, shift=RIGHT * 0.2), FadeIn(skin_lab),
            run_time=1.0,
        )

        # Return to central DNA strip in one ES cell; slide in supplied DNA with matching flanks
        self.at("They supply DNA")
        target_strip = dna_strip("teal", flank_w=2.1, gene_w=2.0, h=0.44, center=[0.3, -0.75, 0])
        target_lab = T("chosen gene site", size=28, color=TEAL, weight=BOLD).next_to(target_strip, DOWN, buff=0.25)
        supplied = dna_strip("knockout", flank_w=2.1, gene_w=2.0, h=0.44, with_gold=True,
                             center=[0.3, 1.35, 0])
        sup_lab = T("supplied DNA", size=28, color=ORANGE, weight=BOLD).next_to(supplied, UP, buff=0.22)

        self.play(
            FadeOut(nerve), FadeOut(nerve_lab),
            FadeOut(blood_grp), FadeOut(blood_lab),
            FadeOut(skin), FadeOut(skin_lab),
            FadeIn(target_strip), FadeIn(target_lab),
            run_time=0.75,
        )
        self.play(FadeIn(supplied, shift=DOWN * 0.4), FadeIn(sup_lab), run_time=0.95)

        # Highlight matching gray stretches on "match the gene's"
        self.at("match")
        l_hl1 = SurroundingRectangle(supplied.left_flank, color=TEXT, stroke_width=3.5, buff=0.06)
        l_hl2 = SurroundingRectangle(target_strip.left_flank, color=TEXT, stroke_width=3.5, buff=0.06)
        r_hl1 = SurroundingRectangle(supplied.right_flank, color=TEXT, stroke_width=3.5, buff=0.06)
        r_hl2 = SurroundingRectangle(target_strip.right_flank, color=TEXT, stroke_width=3.5, buff=0.06)
        for h in (l_hl1, l_hl2, r_hl1, r_hl2):
            h.layout_ok = True
        match_lab = T("matching stretches", size=26, color=TEXT, weight=BOLD).move_to([0.3, 0.30, 0])
        self.play(Create(l_hl1), Create(l_hl2), Create(r_hl1), Create(r_hl2), FadeIn(match_lab), run_time=0.8)
        self.finish()


class S04HsExchange(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = schematic_tag("schematic")
        self.add(badge, stag)

        # Pull back briefly to the dish: one rare cell lights up
        dish = Circle(radius=2.3, stroke_color=TEXT, stroke_width=3.2).move_to([0.5, -0.1, 0])
        rng = np.random.default_rng(23)
        cells = VGroup()
        pts = [
            (-1.2, 0.6), (-0.4, 0.9), (0.6, 0.8), (1.3, 0.3),
            (-1.3, -0.4), (-0.5, -0.1), (0.4, -0.1), (1.2, -0.6),
            (-0.8, -1.2), (0.1, -1.2), (0.8, 1.3), (-0.1, 1.4),
        ]
        for i, (dx, dy) in enumerate(pts):
            c = cell_blob(radius=0.33, rim_color=PURPLE, fill_opacity=0.14,
                          center=dish.get_center() + np.array([dx, dy, 0]))
            cells.add(c)
        rare_idx = 5
        rare_ring = Circle(radius=0.46, stroke_color=GOLD, stroke_width=5.0).move_to(cells[rare_idx])
        rare_lab = T("rare cell", size=28, color=GOLD, weight=BOLD).next_to(dish, UP, buff=0.2)

        self.play(Create(dish), FadeIn(cells), run_time=0.6)
        self.play(
            cells[rare_idx].animate.set_fill(GOLD, opacity=0.45).set_stroke(GOLD, width=5),
            Create(rare_ring),
            FadeIn(rare_lab),
            run_time=0.8,
        )

        # Zoom into the two strips inside that rare cell
        self.at("an exchange")
        supplied = dna_strip("knockout", flank_w=2.1, gene_w=2.0, h=0.42, with_gold=True, center=[0.3, 0.95, 0])
        target = dna_strip("teal", flank_w=2.1, gene_w=2.0, h=0.42, center=[0.3, -0.65, 0])
        copy2 = dna_strip("teal", flank_w=2.1, gene_w=2.0, h=0.30, center=[0.3, -1.85, 0]).set_opacity(0.65)
        copy2_lab = T("second copy (unchanged)", size=24, color=TEXT).next_to(copy2, DOWN, buff=0.16)
        self.play(
            FadeOut(dish), FadeOut(cells), FadeOut(rare_ring), FadeOut(rare_lab),
            FadeIn(supplied), FadeIn(target), FadeIn(copy2), FadeIn(copy2_lab),
            run_time=0.9,
        )

        # Outline both matching flanks and show crossover X lines
        self.at("matching stretches")
        x_left = VGroup(
            Line(supplied.left_flank.get_bottom() + LEFT * 0.15, target.left_flank.get_top() + RIGHT * 0.15,
                 color=GOLD, stroke_width=4),
            Line(supplied.left_flank.get_bottom() + RIGHT * 0.15, target.left_flank.get_top() + LEFT * 0.15,
                 color=GOLD, stroke_width=4),
        )
        x_right = VGroup(
            Line(supplied.right_flank.get_bottom() + LEFT * 0.15, target.right_flank.get_top() + RIGHT * 0.15,
                 color=GOLD, stroke_width=4),
            Line(supplied.right_flank.get_bottom() + RIGHT * 0.15, target.right_flank.get_top() + LEFT * 0.15,
                 color=GOLD, stroke_width=4),
        )
        self.play(Create(x_left), Create(x_right), run_time=0.7)

        # Label homologous recombination
        self.at("homologous recombination")
        hr_lab = T("homologous recombination", size=30, color=GOLD, weight=BOLD).move_to([0.3, 2.05, 0])
        self.play(FadeIn(hr_lab, shift=DOWN * 0.15), run_time=0.6)

        # Exchange: TEAL segment swaps up out, ORANGE+GOLD segment swaps down into target site
        self.at("puts the change")
        new_pos_down = target.gene.get_center().copy()
        new_pos_up = supplied.gene.get_center().copy()
        self.play(
            supplied.gene.animate.move_to(new_pos_down),
            target.gene.animate.move_to(new_pos_up),
            FadeOut(x_left), FadeOut(x_right),
            run_time=1.1,
        )
        # Fade the discarded upper strand so the cell's targeted chromosome reads clearly
        done_lab = T("targeted replacement", size=28, color=ORANGE, weight=BOLD).next_to(target, UP, buff=0.25)
        self.play(
            FadeOut(supplied.left_flank), FadeOut(supplied.right_flank), FadeOut(target.gene),
            FadeIn(done_lab),
            run_time=0.7,
        )
        self.finish()


class S05HsCheck(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = schematic_tag("schematic")
        self.add(badge, stag)

        # Three purple-rimmed ES cells side by side
        xs = [-3.9, 0.1, 4.1]
        c_un = cell_blob(radius=1.25, rim_color=PURPLE, fill_opacity=0.14, center=[xs[0], 0.35, 0])
        c_rnd = cell_blob(radius=1.25, rim_color=PURPLE, fill_opacity=0.14, center=[xs[1], 0.35, 0])
        c_tgt = cell_blob(radius=1.25, rim_color=PURPLE, fill_opacity=0.14, center=[xs[2], 0.35, 0])

        s_un = dna_strip("teal", flank_w=0.62, gene_w=0.68, h=0.26, center=[xs[0], 0.35, 0])
        s_rnd_gene = dna_strip("teal", flank_w=0.62, gene_w=0.68, h=0.26, center=[xs[1], 0.65, 0])
        s_rnd_ins = dna_strip("knockout", flank_w=0.35, gene_w=0.80, h=0.24, with_gold=True,
                              center=[xs[1], -0.05, 0])
        s_tgt = dna_strip("knockout", flank_w=0.62, gene_w=0.68, h=0.26, with_gold=True,
                          center=[xs[2], 0.35, 0])

        l_un = T("unchanged", size=26, color=TEXT).next_to(c_un, UP, buff=0.18)
        l_rnd = T("other site", size=26, color=TEXT).next_to(c_rnd, UP, buff=0.18)
        l_tgt = T("chosen site", size=26, color=TEXT).next_to(c_tgt, UP, buff=0.18)

        self.play(
            FadeIn(c_un), FadeIn(s_un), FadeIn(l_un),
            FadeIn(c_rnd), FadeIn(s_rnd_gene), FadeIn(s_rnd_ins), FadeIn(l_rnd),
            FadeIn(c_tgt), FadeIn(s_tgt), FadeIn(l_tgt),
            run_time=1.0,
        )

        # Label GOLD patch "drug protection"
        self.at("survive a drug")
        dp_lab = T("drug protection", size=26, color=GOLD, weight=BOLD).move_to([2.1, -1.35, 0])
        arr_rnd = Arrow(dp_lab.get_top() + LEFT * 0.4, s_rnd_ins.gene.gold_seg.get_bottom() + DOWN * 0.05,
                        color=GOLD, stroke_width=3, buff=0.05, max_tip_length_to_length_ratio=0.18)
        arr_tgt = Arrow(dp_lab.get_top() + RIGHT * 0.4, s_tgt.gene.gold_seg.get_bottom() + DOWN * 0.05,
                        color=GOLD, stroke_width=3, buff=0.05, max_tip_length_to_length_ratio=0.18)
        self.play(FadeIn(dp_lab), GrowArrow(arr_rnd), GrowArrow(arr_tgt), run_time=0.8)

        # Adding the drug: unprotected cell fades
        self.at("Adding the drug")
        drug_tag = boxed_label("drug added", color=GOLD, size=28, pad=0.18).move_to([0.1, 2.7, 0])
        self.play(
            FadeIn(drug_tag),
            c_un.animate.set_opacity(0.18),
            s_un.animate.set_opacity(0.18),
            l_un.animate.set_opacity(0.25),
            FadeOut(arr_rnd), FadeOut(arr_tgt),
            run_time=0.9,
        )

        # Insert elsewhere: outline random cell's unchanged TEAL gene and separate insertion
        self.at("insert elsewhere")
        ol_teal = SurroundingRectangle(s_rnd_gene.gene, color=TEAL, stroke_width=3.5, buff=0.06)
        ol_ins = SurroundingRectangle(s_rnd_ins.gene, color=ORANGE, stroke_width=3.5, buff=0.06)
        ol_teal.layout_ok = True
        ol_ins.layout_ok = True
        self.play(Create(ol_teal), Create(ol_ins), run_time=0.8)

        # Test the chosen site: schematic DNA test strips below both surviving cells
        self.at("test the chosen site")
        self.play(FadeOut(ol_teal), FadeOut(ol_ins), FadeOut(dp_lab), run_time=0.35)
        test_box_l = RoundedRectangle(corner_radius=0.14, width=3.1, height=1.35,
                                      stroke_color=TEXT, stroke_width=2.8, fill_color=BG, fill_opacity=0.95).move_to([xs[1], -1.85, 0])
        test_box_r = RoundedRectangle(corner_radius=0.14, width=3.1, height=1.35,
                                      stroke_color=TEXT, stroke_width=2.8, fill_color=BG, fill_opacity=0.95).move_to([xs[2], -1.85, 0])
        test_lab = T("chosen site test", size=26, color=TEXT, weight=BOLD).move_to([2.1, -2.92, 0])
        res_l = dna_strip("teal", flank_w=0.68, gene_w=0.72, h=0.28, center=[xs[1], -1.85, 0])
        res_r = dna_strip("knockout", flank_w=0.68, gene_w=0.72, h=0.28, with_gold=True, center=[xs[2], -1.85, 0])
        sample_arr_l = Arrow(c_rnd.get_bottom() + DOWN * 0.05, test_box_l.get_top() + UP * 0.05, color=TEXT, stroke_width=2.8)
        sample_arr_r = Arrow(c_tgt.get_bottom() + DOWN * 0.05, test_box_r.get_top() + UP * 0.05, color=TEXT, stroke_width=2.8)
        self.play(
            FadeIn(test_lab),
            GrowArrow(sample_arr_l), GrowArrow(sample_arr_r),
            FadeIn(test_box_l), FadeIn(test_box_r),
            FadeIn(res_l), FadeIn(res_r),
            run_time=0.9,
        )

        # Checkmark only the correctly targeted cell; fade the other survivor
        chk = check_mark(CHECK_GREEN, size=0.68).next_to(c_tgt, RIGHT, buff=0.16)
        self.play(
            Create(chk),
            c_rnd.animate.set_opacity(0.22),
            s_rnd_gene.animate.set_opacity(0.22),
            s_rnd_ins.animate.set_opacity(0.22),
            l_rnd.animate.set_opacity(0.25),
            test_box_l.animate.set_opacity(0.28),
            res_l.animate.set_opacity(0.28),
            run_time=0.8,
        )
        self.finish()


class S06HsInherit(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = schematic_tag("schematic")
        self.add(badge, stag)

        # Verified ES cell divides into a small cluster
        es_cluster = VGroup(*[
            cell_blob(radius=0.30, rim_color=PURPLE, fill_opacity=0.28,
                      center=[-4.4 + dx, 0.1 + dy, 0])
            for dx, dy in [(-0.28, 0.22), (0.28, 0.22), (0.0, -0.26)]
        ])
        es_lab = T("verified ES cells", size=26, color=PURPLE, weight=BOLD).next_to(es_cluster, DOWN, buff=0.25)

        # Early embryo cross-section: hollow ball of thin BLUE-rimmed host cells with inner cluster
        embryo_outer = Circle(radius=1.85, stroke_color=HOST_BLUE, stroke_width=4.0,
                              fill_color=HOST_BLUE, fill_opacity=0.06).move_to([0.3, 0.0, 0])
        host_rim_cells = VGroup(*[
            cell_blob(radius=0.20, rim_color=HOST_BLUE, fill_opacity=0.16, stroke_w=2.8,
                      center=embryo_outer.get_center() + 1.85 * np.array([np.cos(a), np.sin(a), 0]))
            for a in np.linspace(0, TAU, 18, endpoint=False)
        ])
        inner_host = VGroup(*[
            cell_blob(radius=0.27, rim_color=HOST_BLUE, fill_opacity=0.22, stroke_w=3.0,
                      center=embryo_outer.get_center() + np.array([dx, dy, 0]))
            for dx, dy in [(-0.45, 0.72), (0.05, 0.92), (0.50, 0.68), (-0.15, 0.40)]
        ])
        emb_lab = T("early embryo", size=26, color=HOST_BLUE, weight=BOLD).next_to(embryo_outer, UP, buff=0.28)
        self.play(
            FadeIn(es_cluster), FadeIn(es_lab),
            Create(embryo_outer), FadeIn(host_rim_cells), FadeIn(inner_host), FadeIn(emb_lab),
            run_time=1.0,
        )

        # Inject purple ES cells into inner cell cluster
        self.at("verified ES cells")
        target_pts = [
            embryo_outer.get_center() + np.array([0.28, 0.36, 0]),
            embryo_outer.get_center() + np.array([-0.18, 0.78, 0]),
            embryo_outer.get_center() + np.array([0.25, 0.85, 0]),
        ]
        self.play(
            *[es_cluster[i].animate.move_to(target_pts[i]) for i in range(3)],
            FadeOut(es_lab),
            run_time=1.1,
        )

        # Dissolve into mixed BLUE and PURPLE tissue patch
        self.at("developing tissues")
        mixed = tissue_patch(n_cols=4, n_rows=3, radius=0.40, rim_color=HOST_BLUE, seed=31,
                             center=[-2.95, -0.05, 0], purple_indices=(2, 7, 9, 10))
        mix_lab = T("developed mouse tissues", size=26, color=TEXT, weight=BOLD).next_to(mixed, UP, buff=0.18)
        self.play(
            FadeOut(embryo_outer), FadeOut(host_rim_cells), FadeOut(inner_host),
            FadeOut(es_cluster), FadeOut(emb_lab),
            FadeIn(mixed), FadeIn(mix_lab),
            run_time=1.0,
        )

        # Branch one purple cell (index 7: middle row, rightmost edge, purple-rimmed ES descendant)
        # into two egg/sperm boxes in turn
        self.at("eggs or sperm")
        box_t = RoundedRectangle(corner_radius=0.14, width=2.85, height=1.0,
                                 stroke_color=PURPLE, stroke_width=3.0, fill_color=BG, fill_opacity=0.95).move_to([2.2, 1.35, 0])
        box_o = RoundedRectangle(corner_radius=0.14, width=2.85, height=1.0,
                                 stroke_color=PURPLE, stroke_width=3.0, fill_color=BG, fill_opacity=0.95).move_to([2.2, 0.15, 0])
        hdr = T("egg or sperm", size=26, color=PURPLE, weight=BOLD).next_to(box_t, UP, buff=0.18)
        s_t = dna_strip("teal", flank_w=0.60, gene_w=0.68, h=0.25, center=box_t.get_center()).set_z_index(4)
        s_o = dna_strip("knockout", flank_w=0.60, gene_w=0.68, h=0.25, center=box_o.get_center()).set_z_index(4)
        branch_start = mixed[7].get_right() + RIGHT * 0.08
        arr_branch = Arrow(branch_start, [box_t.get_left()[0] - 0.08, box_t.get_center()[1], 0],
                           color=PURPLE, stroke_width=3.4, buff=0.04)
        arr_branch_o = Arrow(branch_start, [box_o.get_left()[0] - 0.08, box_o.get_center()[1], 0],
                             color=PURPLE, stroke_width=3.4, buff=0.04)
        self.play(
            GrowArrow(arr_branch), FadeIn(hdr),
            FadeIn(box_t), FadeIn(s_t),
            run_time=0.8,
        )
        self.play(GrowArrow(arr_branch_o), FadeIn(box_o), FadeIn(s_o), run_time=0.8)

        # Advance ORANGE copy into offspring box with TEAL copy from other parent
        self.at("Breeding")
        off_box = RoundedRectangle(corner_radius=0.14, width=2.85, height=1.35,
                                   stroke_color=GOLD, stroke_width=3.2, fill_color=BG, fill_opacity=0.95).move_to([2.2, -1.60, 0]).set_z_index(1)
        off_lab = T("offspring", size=26, color=TEXT, weight=BOLD).next_to(off_box, LEFT, buff=0.24)
        off_o = dna_strip("knockout", flank_w=0.60, gene_w=0.68, h=0.25, center=[2.2, -1.32, 0]).set_z_index(5)
        off_t = dna_strip("teal", flank_w=0.60, gene_w=0.68, h=0.25, center=[2.2, -1.88, 0]).set_z_index(5)
        arr_down = Arrow(box_o.get_bottom() + DOWN * 0.04, off_box.get_top() + UP * 0.04,
                         color=ORANGE, stroke_width=3.2, buff=0.02).set_z_index(3)
        self.play(
            FadeOut(box_t), FadeOut(s_t), FadeOut(arr_branch),
            hdr.animate.next_to(box_o, UP, buff=0.18),
            run_time=0.35,
        )
        flying_o = s_o.copy().set_z_index(6)
        self.play(
            FadeIn(off_box), FadeIn(off_lab), GrowArrow(arr_down),
            Transform(flying_o, off_o),
            FadeIn(off_t, shift=LEFT * 0.25),
            run_time=0.85,
        )
        self.remove(flying_o)
        self.add(off_o)

        # Schematic DNA test beside offspring box and "carrier" tag
        self.at("testing offspring DNA")
        test_box = RoundedRectangle(corner_radius=0.12, width=1.95, height=1.25,
                                    stroke_color=TEXT, stroke_width=2.8, fill_color=BG, fill_opacity=0.95).move_to([4.95, -1.60, 0]).set_z_index(1)
        test_lab = T("DNA test", size=22, color=TEXT, weight=BOLD).next_to(test_box, UP, buff=0.12)
        test_o = dna_strip("knockout", flank_w=0.30, gene_w=0.46, h=0.22, center=[4.95, -1.34, 0]).set_z_index(5)
        test_t = dna_strip("teal", flank_w=0.30, gene_w=0.46, h=0.22, center=[4.95, -1.86, 0]).set_z_index(5)
        arr_test = Arrow(off_box.get_right() + RIGHT * 0.04, test_box.get_left() + LEFT * 0.04,
                         color=TEXT, stroke_width=2.8, buff=0.02).set_z_index(3)
        carrier_tag = boxed_label("carrier", color=ORANGE, size=26, pad=0.14).next_to(off_box, DOWN, buff=0.18)
        self.play(
            GrowArrow(arr_test), FadeIn(test_box), FadeIn(test_lab),
            FadeIn(test_o), FadeIn(test_t),
            FadeIn(carrier_tag, shift=UP * 0.12),
            run_time=0.8,
        )
        self.finish()


class S07HsUses(SpokenScene):
    """Quick icon pops for the three clauses, paired strips small at center."""
    def construct(self):
        badge = level_badge(1)
        stag = schematic_tag("schematic")
        pair = VGroup(
            dna_strip("teal", flank_w=0.95, gene_w=1.05, h=0.30, center=[0, 0.28, 0]),
            dna_strip("knockout", flank_w=0.95, gene_w=1.05, h=0.30, center=[0, -0.28, 0]),
        )
        self.add(badge, stag, pair)

        # Clause 1: Immunologists
        self.at("Immunologists")
        imm_cells = VGroup(*[
            cell_blob(radius=0.30, rim_color=TEAL, fill_opacity=0.28, center=[dx, dy, 0])
            for dx, dy in [(-0.35, 0.25), (0.35, 0.25), (0.0, -0.32)]
        ]).move_to([-3.8, -1.65, 0])
        imm_lab = T("immunologist", size=26, color=TEXT, weight=BOLD).next_to(imm_cells, DOWN, buff=0.2)
        self.play(FadeIn(imm_cells, scale=0.7), FadeIn(imm_lab), run_time=0.65)
        self.wait(0.8)

        # Clause 2: Developmental biologists
        self.at("developmental biologists")
        dev_cells = VGroup(
            cell_blob(radius=0.36, rim_color=PURPLE, fill_opacity=0.22, center=[-0.28, 0, 0]),
            cell_blob(radius=0.36, rim_color=PURPLE, fill_opacity=0.22, center=[0.28, 0, 0]),
        ).move_to([0.0, -1.65, 0])
        dev_lab = T("developmental biologist", size=26, color=TEXT, weight=BOLD).next_to(dev_cells, DOWN, buff=0.2)
        self.play(FadeOut(imm_cells), FadeOut(imm_lab), FadeIn(dev_cells, scale=0.7), FadeIn(dev_lab), run_time=0.65)
        self.wait(0.8)

        # Clause 3: Pharmacologists
        self.at("pharmacologists")
        vial_body = RoundedRectangle(corner_radius=0.08, width=0.58, height=0.88,
                                     stroke_color=GOLD, stroke_width=3.2, fill_color=GOLD, fill_opacity=0.22)
        vial_cap = Rectangle(width=0.40, height=0.18, stroke_color=TEXT, stroke_width=2.5,
                             fill_color=TEXT, fill_opacity=0.4).next_to(vial_body, UP, buff=0.02)
        vial = VGroup(vial_body, vial_cap)
        prot = schematic_protein(TEAL, width=0.85, height=0.46).next_to(vial, RIGHT, buff=0.22)
        pharm_ico = VGroup(vial, prot).move_to([3.5, -1.65, 0])
        pharm_lab = T("pharmacologist", size=26, color=TEXT, weight=BOLD).next_to(pharm_ico, DOWN, buff=0.2)
        self.play(FadeOut(dev_cells), FadeOut(dev_lab), FadeIn(pharm_ico, scale=0.7), FadeIn(pharm_lab), run_time=0.65)
        self.wait(0.75)

        # Clear object and enlarge paired strips
        self.play(FadeOut(pharm_ico), FadeOut(pharm_lab), pair.animate.scale(1.35), run_time=0.7)
        self.finish()


class S08ColCompare(SpokenScene):
    def construct(self):
        # Start on High school badge so hop to College is seen on cue
        badge = level_badge(1)
        stag = schematic_tag("schematic")
        self.add(badge, stag)

        self.at("breeding two carriers")
        hop_badge(self, badge, 2, run_time=0.6)

        # Two carrier parent boxes
        p1 = RoundedRectangle(corner_radius=0.14, width=3.3, height=1.35,
                              stroke_color=TEXT, stroke_width=3.0, fill_color=BG, fill_opacity=0.95).move_to([-2.4, 1.05, 0])
        p2 = RoundedRectangle(corner_radius=0.14, width=3.3, height=1.35,
                              stroke_color=TEXT, stroke_width=3.0, fill_color=BG, fill_opacity=0.95).move_to([2.4, 1.05, 0])
        p1_lab = T("carrier", size=26, color=TEXT, weight=BOLD).next_to(p1, UP, buff=0.16)
        p2_lab = T("carrier", size=26, color=TEXT, weight=BOLD).next_to(p2, UP, buff=0.16)
        p1_t = dna_strip("teal", flank_w=0.65, gene_w=0.75, h=0.25, center=[-2.4, 1.32, 0])
        p1_o = dna_strip("knockout", flank_w=0.65, gene_w=0.75, h=0.25, center=[-2.4, 0.78, 0])
        p2_t = dna_strip("teal", flank_w=0.65, gene_w=0.75, h=0.25, center=[2.4, 1.32, 0])
        p2_o = dna_strip("knockout", flank_w=0.65, gene_w=0.75, h=0.25, center=[2.4, 0.78, 0])

        self.play(
            FadeIn(p1), FadeIn(p2), FadeIn(p1_lab), FadeIn(p2_lab),
            FadeIn(p1_t), FadeIn(p1_o), FadeIn(p2_t), FadeIn(p2_o),
            run_time=0.9,
        )

        # Two selected offspring outcomes: working copies (left) and knockout (right)
        o_wt = RoundedRectangle(corner_radius=0.14, width=3.3, height=1.40,
                                stroke_color=TEAL, stroke_width=3.4, fill_color=TEAL, fill_opacity=0.10).move_to([-2.4, -1.45, 0])
        o_ko = RoundedRectangle(corner_radius=0.14, width=3.3, height=1.40,
                                stroke_color=ORANGE, stroke_width=3.4, fill_color=ORANGE, fill_opacity=0.10).move_to([2.4, -1.45, 0])
        wt_lab = T("working copies", size=26, color=TEAL, weight=BOLD).next_to(o_wt, DOWN, buff=0.18)
        ko_lab = T("knockout", size=26, color=ORANGE, weight=BOLD).next_to(o_ko, DOWN, buff=0.18)

        wt1 = dna_strip("teal", flank_w=0.65, gene_w=0.75, h=0.25, center=[-2.4, -1.18, 0])
        wt2 = dna_strip("teal", flank_w=0.65, gene_w=0.75, h=0.25, center=[-2.4, -1.72, 0])
        ko1 = dna_strip("knockout", flank_w=0.65, gene_w=0.75, h=0.25, center=[2.4, -1.18, 0])
        ko2 = dna_strip("knockout", flank_w=0.65, gene_w=0.75, h=0.25, center=[2.4, -1.72, 0])

        # Move one copy from each parent cleanly around the outside/center gap so no strips collide
        def bezier_arc(p0, p1, p2, p3):
            return CubicBezier(np.array(p0, dtype=float), np.array(p1, dtype=float),
                               np.array(p2, dtype=float), np.array(p3, dtype=float))

        # Left parent TEAL (top) curves around the outer LEFT edge -> wt1 (top)
        fly_p1t = p1_t.copy().set_z_index(5)
        path_p1t = bezier_arc(p1_t.get_center(), [-4.95, 1.32, 0], [-4.95, -1.18, 0], wt1.get_center())
        # Right parent TEAL (top) curves through the center gap -> wt2 (bottom)
        fly_p2t = p2_t.copy().set_z_index(5)
        path_p2t = bezier_arc(p2_t.get_center(), [0.0, 1.55, 0], [0.0, -1.72, 0], wt2.get_center())
        # Left parent ORANGE (bottom) curves through the center gap -> ko1 (top)
        fly_p1o = p1_o.copy().set_z_index(5)
        path_p1o = bezier_arc(p1_o.get_center(), [0.0, 0.55, 0], [0.0, -1.18, 0], ko1.get_center())
        # Right parent ORANGE (bottom) curves around the outer RIGHT edge -> ko2 (bottom)
        fly_p2o = p2_o.copy().set_z_index(5)
        path_p2o = bezier_arc(p2_o.get_center(), [4.95, 0.78, 0], [4.95, -1.72, 0], ko2.get_center())

        self.play(FadeIn(o_wt), FadeIn(o_ko), FadeIn(wt_lab), FadeIn(ko_lab), run_time=0.45)
        self.play(
            MoveAlongPath(fly_p1t, path_p1t),
            MoveAlongPath(fly_p2t, path_p2t),
            run_time=0.85,
            rate_func=smooth,
        )
        self.remove(fly_p1t, fly_p2t)
        self.add(wt1, wt2)
        self.play(
            MoveAlongPath(fly_p1o, path_p1o),
            MoveAlongPath(fly_p2o, path_p2o),
            run_time=0.85,
            rate_func=smooth,
        )
        self.remove(fly_p1o, fly_p2o)
        self.add(ko1, ko2)

        # Transition to schematic cell-count plot, reveal only the common starting count
        self.at("Count cells")
        P = count_plot(box=(-3.0, 3.6, -1.65, 1.85))
        start_pt = P.pt(AGE_START, COUNT_START)
        dot_wt = Dot(start_pt, radius=0.14, color=TEAL, stroke_color=TEXT, stroke_width=2.5)
        dot_ko = Dot(start_pt + RIGHT * 0.16, radius=0.14, color=ORANGE, stroke_color=TEXT, stroke_width=2.5)
        wt_key = T("working copies", size=26, color=TEAL, weight=BOLD).move_to([2.2, 1.65, 0])
        ko_key = T("knockout", size=26, color=ORANGE, weight=BOLD).move_to([2.2, 1.15, 0])

        self.play(
            FadeOut(p1), FadeOut(p2), FadeOut(p1_lab), FadeOut(p2_lab),
            FadeOut(p1_t), FadeOut(p1_o), FadeOut(p2_t), FadeOut(p2_o),
            FadeOut(o_wt), FadeOut(o_ko), FadeOut(wt1), FadeOut(wt2), FadeOut(ko1), FadeOut(ko2),
            FadeOut(wt_lab), FadeOut(ko_lab),
            run_time=0.35,
        )
        self.play(Create(P), run_time=0.75)
        self.play(FadeIn(dot_wt, scale=0.4), FadeIn(dot_ko, scale=0.4),
                  FadeIn(wt_key), FadeIn(ko_key), run_time=0.8)
        self.finish()


class S09ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = schematic_tag("schematic")
        P = count_plot(box=(-3.0, 2.5, -1.45, 1.85))
        self.add(badge, stag, P)

        age_t = ValueTracker(AGE_START)
        wt_curve = P.live_curve(working_count, age_t, color=TEAL, width=6.5)
        ko_curve = P.live_curve(knockout_count, age_t, color=ORANGE, width=6.5)
        wt_dot = P.dot(lambda: age_t.get_value(), lambda: working_count(age_t.get_value()),
                       color=TEAL, ring=TEXT, radius=0.11)
        ko_dot = P.dot(lambda: age_t.get_value(), lambda: knockout_count(age_t.get_value()),
                       color=ORANGE, ring=TEXT, radius=0.11)
        self.add(wt_curve, ko_curve, wt_dot, ko_dot)

        # Grow both schematic curves from the common start
        self.at("knockout tissue gains")
        self.play(age_t.animate.set_value(AGE_END), run_time=2.6, rate_func=linear)

        # Direct end labels matching computed endpoints
        wt_end = int(round(working_count(AGE_END)))
        ko_end = int(round(knockout_count(AGE_END)))
        wt_end_lab = T(f"working ({wt_end})", size=26, color=TEAL, weight=BOLD).next_to(
            P.pt(AGE_END, working_count(AGE_END)), RIGHT, buff=0.18
        )
        ko_end_lab = T(f"knockout ({ko_end})", size=26, color=ORANGE, weight=BOLD).next_to(
            P.pt(AGE_END, knockout_count(AGE_END)), RIGHT, buff=0.18
        )
        self.play(FadeIn(wt_end_lab), FadeIn(ko_end_lab), run_time=0.6)

        # Question card in the bottom band (matches PredictPause)
        self.at("What might")
        q = question_card("What might the gene be needed for?", y=-2.95, color=GOLD, size=30, max_w=10.0)
        self.play(FadeIn(q), run_time=0.7)
        self.finish()


class S10Pause(PredictPause):
    QUESTION = "What might the gene be needed for?"
    CARD = {"y": -2.95, "color": GOLD, "size": 30, "max_w": 10.0}
    RING_AT = (5.9, -2.15, 0)
    SECONDS = 4.5

    def backdrop(self):
        P = count_plot(box=(-3.0, 2.5, -1.45, 1.85))
        wt_end = int(round(working_count(AGE_END)))
        ko_end = int(round(knockout_count(AGE_END)))
        g = VGroup(
            level_badge(2),
            schematic_tag("schematic"),
            P,
            P.curve(working_count, color=TEAL, width=6.5),
            P.curve(knockout_count, color=ORANGE, width=6.5),
            Dot(P.pt(AGE_END, working_count(AGE_END)), radius=0.11, color=TEAL, stroke_color=TEXT, stroke_width=2.5),
            Dot(P.pt(AGE_END, knockout_count(AGE_END)), radius=0.11, color=ORANGE, stroke_color=TEXT, stroke_width=2.5),
            T(f"working ({wt_end})", size=26, color=TEAL, weight=BOLD).next_to(
                P.pt(AGE_END, working_count(AGE_END)), RIGHT, buff=0.18
            ),
            T(f"knockout ({ko_end})", size=26, color=ORANGE, weight=BOLD).next_to(
                P.pt(AGE_END, knockout_count(AGE_END)), RIGHT, buff=0.18
            ),
        )
        return g


class S11ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = schematic_tag("schematic")
        P = count_plot(box=(-3.0, 2.5, -1.45, 1.85))
        wt_c = P.curve(working_count, color=TEAL, width=6.5)
        ko_c = P.curve(knockout_count, color=ORANGE, width=6.5)
        wt_end_pt = P.pt(AGE_END, working_count(AGE_END))
        ko_end_pt = P.pt(AGE_END, knockout_count(AGE_END))
        wt_end = int(round(working_count(AGE_END)))
        ko_end = int(round(knockout_count(AGE_END)))
        self.add(badge, stag, P, wt_c, ko_c)

        # Mark the two count increases with vertical brackets
        self.at("normal cell gain")
        y0 = P.pt(0, COUNT_START)[1]
        wt_br = Line([wt_end_pt[0] + 0.25, y0, 0], [wt_end_pt[0] + 0.25, wt_end_pt[1], 0],
                     color=TEAL, stroke_width=4.5)
        ko_br = Line([ko_end_pt[0] + 0.85, y0, 0], [ko_end_pt[0] + 0.85, ko_end_pt[1], 0],
                     color=ORANGE, stroke_width=4.5)
        wt_d_lab = T(f"+{wt_end - 100}", size=26, color=TEAL, weight=BOLD).next_to(wt_br, RIGHT, buff=0.14)
        ko_d_lab = T(f"+{ko_end - 100}", size=26, color=ORANGE, weight=BOLD).next_to(ko_br, RIGHT, buff=0.14)
        self.play(Create(wt_br), Create(ko_br), FadeIn(wt_d_lab), FadeIn(ko_d_lab), run_time=0.9)

        # "Needed is not the same as enough"
        self.at("Needed is not")
        g_strip = dna_strip("teal", flank_w=1.8, gene_w=2.1, h=0.48, center=[0.1, 1.15, 0])
        need_tag = boxed_label("needed", color=TEAL, size=32, pad=0.22).move_to([-1.8, -0.35, 0])
        engh_tag = boxed_label("enough?", color=GOLD, size=32, pad=0.22).move_to([2.0, -0.35, 0])
        neq_sym = T("≠", size=48, color=TEXT, weight=BOLD).move_to([0.1, -0.35, 0])
        self.play(
            FadeOut(P), FadeOut(wt_c), FadeOut(ko_c),
            FadeOut(wt_br), FadeOut(ko_br), FadeOut(wt_d_lab), FadeOut(ko_d_lab),
            run_time=0.35,
        )
        self.play(
            FadeIn(g_strip), FadeIn(need_tag), FadeIn(neq_sym), FadeIn(engh_tag),
            run_time=0.55,
        )

        # Two alternative schematic patches under "possible causes"
        self.at("Slower division")
        pc_head = T("possible causes", size=30, color=ORANGE, weight=BOLD).move_to([0.2, 2.0, 0])
        slow_box = RoundedRectangle(corner_radius=0.14, width=4.3, height=2.6,
                                    stroke_color=ORANGE, stroke_width=3.0, fill_color=ORANGE, fill_opacity=0.07).move_to([-2.4, -0.1, 0])
        slow_lab = T("slower division", size=28, color=TEXT, weight=BOLD).next_to(slow_box, UP, buff=0.16)
        sc1 = cell_blob(radius=0.36, rim_color=ORANGE, fill_opacity=0.2, center=[-3.1, -0.1, 0])
        sc2 = cell_blob(radius=0.36, rim_color=ORANGE, fill_opacity=0.2, center=[-1.7, -0.1, 0])
        self.play(
            FadeOut(g_strip), FadeOut(need_tag), FadeOut(neq_sym), FadeOut(engh_tag),
            run_time=0.30,
        )
        self.play(
            FadeIn(pc_head),
            FadeIn(slow_box), FadeIn(slow_lab), FadeIn(sc1), FadeIn(sc2),
            run_time=0.50,
        )

        self.at("more cell death")
        death_box = RoundedRectangle(corner_radius=0.14, width=4.3, height=2.6,
                                     stroke_color=ORANGE, stroke_width=3.0, fill_color=ORANGE, fill_opacity=0.07).move_to([2.8, -0.1, 0])
        death_lab = T("more cell death", size=28, color=TEXT, weight=BOLD).next_to(death_box, UP, buff=0.16)
        dc1 = cell_blob(radius=0.34, rim_color=ORANGE, fill_opacity=0.22, center=[1.85, 0.25, 0])
        dc2 = cell_blob(radius=0.34, rim_color=ORANGE, fill_opacity=0.22, center=[2.8, -0.45, 0])
        dc3 = cell_blob(radius=0.34, rim_color=ORANGE, fill_opacity=0.22, center=[3.75, 0.25, 0])
        cross = VGroup(
            Line(dc2.get_center() + [-0.22, -0.22, 0], dc2.get_center() + [0.22, 0.22, 0], color=TEXT, stroke_width=4),
            Line(dc2.get_center() + [-0.22, 0.22, 0], dc2.get_center() + [0.22, -0.22, 0], color=TEXT, stroke_width=4),
        )
        self.play(
            FadeIn(death_box), FadeIn(death_lab),
            FadeIn(dc1), FadeIn(dc2), FadeIn(dc3),
            Create(cross),
            run_time=0.85,
        )

        # Return to paired DNA strips at the end
        self.wait(0.3)
        pair_wt = VGroup(
            dna_strip("teal", flank_w=1.2, gene_w=1.2, h=0.30, center=[-2.6, 0.2, 0]),
            dna_strip("teal", flank_w=1.2, gene_w=1.2, h=0.30, center=[-2.6, -0.35, 0]),
        )
        pair_ko = VGroup(
            dna_strip("knockout", flank_w=1.2, gene_w=1.2, h=0.30, center=[2.6, 0.2, 0]),
            dna_strip("knockout", flank_w=1.2, gene_w=1.2, h=0.30, center=[2.6, -0.35, 0]),
        )
        self.play(
            FadeOut(pc_head), FadeOut(slow_box), FadeOut(slow_lab), FadeOut(sc1), FadeOut(sc2),
            FadeOut(death_box), FadeOut(death_lab), FadeOut(dc1), FadeOut(dc2), FadeOut(dc3), FadeOut(cross),
            run_time=0.30,
        )
        self.play(
            FadeIn(pair_wt), FadeIn(pair_ko),
            run_time=0.50,
        )
        self.finish()


class S12GradVerify(SpokenScene):
    def construct(self):
        # Start on College badge so hop to Graduate is seen on cue
        badge = level_badge(2)
        stag = schematic_tag("schematic")
        pair_wt = VGroup(
            dna_strip("teal", flank_w=1.05, gene_w=1.05, h=0.28, center=[-3.1, 0.55, 0]),
            dna_strip("teal", flank_w=1.05, gene_w=1.05, h=0.28, center=[-3.1, 0.05, 0]),
        )
        pair_ko = VGroup(
            dna_strip("knockout", flank_w=1.05, gene_w=1.05, h=0.28, center=[-3.1, -1.25, 0]),
            dna_strip("knockout", flank_w=1.05, gene_w=1.05, h=0.28, center=[-3.1, -1.75, 0]),
        )
        self.add(badge, stag, pair_wt, pair_ko)

        self.at("for a protein")
        hop_badge(self, badge, 3, run_time=0.6)

        # Functional test panel beside the paired strips
        test_frame = RoundedRectangle(corner_radius=0.16, width=6.4, height=3.8,
                                      stroke_color=TEXT, stroke_width=3.0, fill_color=BG, fill_opacity=0.9).move_to([2.4, -0.5, 0])
        test_head = T("working protein test", size=28, color=TEXT, weight=BOLD).next_to(test_frame, UP, buff=0.2)
        wt_prot = schematic_protein(TEAL, width=1.45, height=0.70, intact=True).move_to([0.9, 0.35, 0])
        wt_act = T("active", size=28, color=TEAL, weight=BOLD).next_to(wt_prot, RIGHT, buff=0.45)

        ko_none = T("none", size=28, color=ORANGE, weight=BOLD).move_to([2.4, -1.45, 0])
        self.play(FadeIn(test_frame), FadeIn(test_head), FadeIn(wt_prot, scale=0.6), FadeIn(wt_act), run_time=0.8)

        self.at("working protein is lost")
        self.play(FadeIn(ko_none), run_time=0.7)

        # Shortened protein warning
        self.at("shortened protein")
        short_prot = schematic_protein(TEAL, width=1.35, height=0.65, intact=False).move_to([0.9, -1.45, 0])
        warn_lab = T("still works?", size=28, color=GOLD, weight=BOLD).next_to(short_prot, RIGHT, buff=0.45)
        warn_ring = SurroundingRectangle(VGroup(short_prot, warn_lab), color=GOLD, stroke_width=3.5, buff=0.16, corner_radius=0.12)
        warn_ring.layout_ok = True
        self.play(
            FadeOut(ko_none),
            FadeIn(short_prot, shift=LEFT * 0.3),
            FadeIn(warn_lab),
            Create(warn_ring),
            run_time=0.9,
        )
        self.finish()


class S13GradBackground(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = schematic_tag("schematic")
        self.add(badge, stag)

        # Two littermate gene panels with expanded gray flanking DNA
        wt_strip = dna_strip("teal", flank_w=3.0, gene_w=1.9, h=0.50, left_pat="diag", right_pat="ticks",
                             center=[0.3, 0.80, 0])
        ko_strip = dna_strip("knockout", flank_w=3.0, gene_w=1.9, h=0.50, left_pat="diag", right_pat="ticks",
                             center=[0.3, -0.60, 0])
        lit_lab = T("littermates", size=32, color=TEXT, weight=BOLD).move_to([0.3, 1.95, 0])
        bg_lab = T("genetic background", size=28, color=TEXT).move_to([-2.4, -1.55, 0])

        self.play(FadeIn(lit_lab), FadeIn(wt_strip), FadeIn(ko_strip), run_time=1.0)

        self.at("genetic background")
        br_l = SurroundingRectangle(VGroup(wt_strip.left_flank, ko_strip.left_flank), color=TEXT, stroke_width=3.2, buff=0.10)
        br_r = SurroundingRectangle(VGroup(wt_strip.right_flank, ko_strip.right_flank), color=TEXT, stroke_width=3.2, buff=0.10)
        br_l.layout_ok = True
        br_r.layout_ok = True
        self.play(Create(br_l), Create(br_r), FadeIn(bg_lab), run_time=1.8)

        # Highlight differing ES-cell stretch right beside the ORANGE gene only
        self.at("beside the change")
        es_patch = dna_flank(width=1.15, height=0.50, pattern="alt", color=GOLD).move_to(
            ko_strip.right_flank.get_left() + RIGHT * 0.575
        )
        es_lab = T("from ES cells", size=28, color=GOLD, weight=BOLD).next_to(es_patch, DOWN, buff=0.35)
        self.play(FadeOut(br_l), FadeOut(br_r), FadeIn(es_patch, shift=LEFT * 0.2), FadeIn(es_lab, shift=UP * 0.15), run_time=1.4)

        # Small schematic growth lines with a question mark
        self.at("still differ")
        mini_p = Plot(
            box=(3.2, 6.0, -2.55, -0.75),
            xr=(0, 4), yr=(0, 350),
            color=TEXT, size=22, stroke=2.8,
        )
        t_mini = ValueTracker(0.0)
        mw = mini_p.live_curve(working_count, t_mini, color=TEAL, width=5.0)
        mk = mini_p.live_curve(knockout_count, t_mini, color=ORANGE, width=5.0)
        mq = T("?", size=48, color=GOLD, weight=BOLD).move_to([4.6, -0.35, 0])
        self.play(
            VGroup(wt_strip, ko_strip, es_patch, es_lab, bg_lab, lit_lab).animate.scale(0.80).shift(LEFT * 1.15 + UP * 0.3),
            Create(mini_p), FadeIn(mq),
            run_time=0.9,
        )
        self.add(mw, mk)
        self.play(t_mini.animate.set_value(AGE_END), run_time=1.6, rate_func=linear)
        self.finish()


class S14GradCompensation(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = schematic_tag("schematic")
        P = count_plot(box=(-1.2, 5.2, -1.6, 2.1))
        wt_ref = P.curve(working_count, color=TEAL, width=6.0)
        ref_lab = T("reference (working)", size=26, color=TEAL, weight=BOLD).next_to(P.pt(4, working_count(4)), UP, buff=0.14).align_to(P.pt(4, 0), RIGHT)
        po_tag = T("possible outcome", size=26, color=GOLD, weight=BOLD).move_to([2.0, 2.55, 0])
        self.add(badge, stag, P, wt_ref, ref_lab, po_tag)

        # Strips on the left showing gene A and related gene B
        strip_a = dna_strip("teal", flank_w=0.62, gene_w=0.95, h=0.34, center=[-4.0, 0.3, 0])
        strip_b = dna_strip("teal", flank_w=0.62, gene_w=0.95, h=0.34, center=[-4.0, -0.95, 0])
        lab_a = T("gene A", size=26, color=TEAL, weight=BOLD).next_to(strip_a, UP, buff=0.16)
        lab_b = T("related gene B", size=26, color=TEAL, weight=BOLD).next_to(strip_b, UP, buff=0.16)
        self.play(FadeIn(strip_a), FadeIn(lab_a), FadeIn(strip_b), FadeIn(lab_b), run_time=0.8)

        # Case 1: gene A off -> overlaps reference
        self.at("Test each alone")
        a_off = dna_strip("knockout", flank_w=0.62, gene_w=0.95, h=0.34, center=strip_a.get_center())
        t1 = ValueTracker(0.0)
        c1 = P.live_curve(lambda x: working_count(x) * 0.97, t1, color=ORANGE, width=5.5)
        case1_lab = T("gene A off", size=26, color=ORANGE, weight=BOLD).move_to([-4.0, -2.0, 0])
        self.add(c1)
        self.play(
            ReplacementTransform(strip_a.gene, a_off.gene),
            FadeIn(case1_lab),
            t1.animate.set_value(AGE_END),
            run_time=1.35,
        )

        # Case 2: gene B off alone -> reset A back to teal, flip B to orange
        self.at("and both together")
        a_on = dna_strip("teal", flank_w=0.62, gene_w=0.95, h=0.34, center=strip_a.get_center())
        b_off = dna_strip("knockout", flank_w=0.62, gene_w=0.95, h=0.34, center=strip_b.get_center())
        case2_lab = T("gene B off", size=26, color=ORANGE, weight=BOLD).move_to([-4.0, -2.0, 0])
        t2 = ValueTracker(0.0)
        c2 = P.live_curve(lambda x: working_count(x) * 0.97, t2, color=ORANGE, width=5.5)
        self.play(
            FadeOut(c1),
            ReplacementTransform(a_off.gene, a_on.gene),
            ReplacementTransform(strip_b.gene, b_off.gene),
            swap(case1_lab, case2_lab, run_time=0.5),
            run_time=0.6,
        )
        self.add(c2)
        self.play(t2.animate.set_value(AGE_END), run_time=1.2)

        # Case 3: both A and B off -> shallower trace appears
        self.at("both together change")
        a_off2 = dna_strip("knockout", flank_w=0.62, gene_w=0.95, h=0.34, center=strip_a.get_center())
        case3_lab = T("A and B off", size=26, color=ORANGE, weight=BOLD).move_to([-4.0, -2.0, 0])
        t3 = ValueTracker(0.0)
        c3 = P.live_curve(knockout_count, t3, color=ORANGE, width=6.5)
        self.play(
            FadeOut(c2),
            ReplacementTransform(a_on.gene, a_off2.gene),
            swap(case2_lab, case3_lab, run_time=0.5),
            run_time=0.55,
        )
        self.add(c3)
        self.play(t3.animate.set_value(AGE_END), run_time=1.7)
        self.finish()


class S15GradEnabled(SpokenScene):
    """Quick icon pops for the three Graduate clauses, paired strips small at center."""
    def construct(self):
        badge = level_badge(3)
        stag = schematic_tag("schematic")
        pair = VGroup(
            dna_strip("teal", flank_w=0.95, gene_w=1.05, h=0.30, center=[0, 0.45, 0]),
            dna_strip("knockout", flank_w=0.95, gene_w=1.05, h=0.30, center=[0, -0.10, 0]),
        )
        self.add(badge, stag, pair)

        # Clause 1: tissue-specific deletions
        self.at("tissue")
        t1_box = RoundedRectangle(corner_radius=0.12, width=1.85, height=1.10,
                                  stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.10)
        t1_cells = VGroup(*[
            VGroup(
                cell_blob(radius=0.22, rim_color=TEAL, fill_opacity=0.20, stroke_w=2.4,
                          center=t1_box.get_center() + np.array([dx, dy, 0])),
                RoundedRectangle(corner_radius=0.02, width=0.18, height=0.07,
                                 stroke_width=0, fill_color=TEAL, fill_opacity=0.9)
                .move_to(t1_box.get_center() + np.array([dx, dy, 0])),
            )
            for dx, dy in [(-0.46, 0.16), (0.0, -0.18), (0.46, 0.16)]
        ])
        t1_patch = VGroup(t1_box, t1_cells)

        t2_box = RoundedRectangle(corner_radius=0.12, width=1.85, height=1.10,
                                  stroke_color=ORANGE, stroke_width=3, fill_color=ORANGE, fill_opacity=0.10)
        t2_cells = VGroup(*[
            VGroup(
                cell_blob(radius=0.22, rim_color=ORANGE, fill_opacity=0.20, stroke_w=2.4,
                          center=t2_box.get_center() + np.array([dx, dy, 0])),
                VGroup(
                    Rectangle(width=0.07, height=0.07, stroke_width=0, fill_color=ORANGE, fill_opacity=0.95)
                    .move_to(t2_box.get_center() + np.array([dx - 0.06, dy, 0])),
                    Rectangle(width=0.07, height=0.07, stroke_width=0, fill_color=ORANGE, fill_opacity=0.95)
                    .move_to(t2_box.get_center() + np.array([dx + 0.06, dy, 0])),
                ),
            )
            for dx, dy in [(-0.46, 0.16), (0.0, -0.18), (0.46, 0.16)]
        ])
        t2_patch = VGroup(t2_box, t2_cells)

        t_ico = VGroup(t1_patch, t2_patch).arrange(RIGHT, buff=0.35).move_to([0.0, -1.55, 0])
        t_lab = T("tissue-specific deletions", size=28, color=TEXT, weight=BOLD).next_to(t_ico, DOWN, buff=0.20)
        self.play(FadeIn(t_ico, scale=0.85), FadeIn(t_lab), run_time=0.55)
        self.wait(0.85)

        # Clause 2: inherited disease models (clear fade-out before fade-in)
        self.at("models")
        self.play(FadeOut(t_ico), FadeOut(t_lab), run_time=0.25)
        vial_body = RoundedRectangle(corner_radius=0.10, width=0.66, height=0.84,
                                     stroke_color=TEXT, stroke_width=3.0, fill_color=BG, fill_opacity=0.95)
        vial_liquid = RoundedRectangle(corner_radius=0.06, width=0.54, height=0.42,
                                       stroke_width=0, fill_color=GOLD, fill_opacity=0.55)
        vial_liquid.move_to(vial_body.get_bottom() + UP * 0.25)
        vial_neck = Rectangle(width=0.36, height=0.16, stroke_color=TEXT, stroke_width=2.8,
                              fill_color=BG, fill_opacity=0.95).next_to(vial_body, UP, buff=-0.02)
        vial_cap = RoundedRectangle(corner_radius=0.04, width=0.46, height=0.16,
                                    stroke_color=GOLD, stroke_width=2.6, fill_color=GOLD, fill_opacity=0.85)
        vial_cap.next_to(vial_neck, UP, buff=-0.01)
        vial = VGroup(vial_body, vial_liquid, vial_neck, vial_cap)
        st = dna_strip("knockin", flank_w=0.48, gene_w=0.68, h=0.26)
        m_ico = VGroup(vial, st).arrange(RIGHT, buff=0.32).move_to([0.0, -1.55, 0])
        m_lab = T("inherited disease models", size=28, color=TEXT, weight=BOLD).next_to(m_ico, DOWN, buff=0.20)
        self.play(FadeIn(m_ico, scale=0.85), FadeIn(m_lab), run_time=0.50)
        self.wait(0.75)

        # Clause 3: gene interactions (clear fade-out before fade-in)
        self.at("tests")
        self.play(FadeOut(m_ico), FadeOut(m_lab), run_time=0.25)
        ga = dna_strip("teal", flank_w=0.34, gene_w=0.58, h=0.22)
        gb = dna_strip("knockout", flank_w=0.34, gene_w=0.58, h=0.22)
        g_col = VGroup(ga, gb).arrange(DOWN, buff=0.24)
        read_box = RoundedRectangle(corner_radius=0.10, width=1.18, height=0.88,
                                    stroke_color=GOLD, stroke_width=3.0, fill_color=BG, fill_opacity=0.95)
        b1 = Rectangle(width=0.18, height=0.54, stroke_width=0, fill_color=TEAL, fill_opacity=0.85)
        b2 = Rectangle(width=0.18, height=0.46, stroke_width=0, fill_color=TEAL, fill_opacity=0.85)
        b3 = Rectangle(width=0.18, height=0.22, stroke_width=0, fill_color=ORANGE, fill_opacity=0.90)
        bars = VGroup(b1, b2, b3).arrange(RIGHT, buff=0.12, aligned_edge=DOWN).move_to(read_box.get_center() + DOWN * 0.04)
        readout = VGroup(read_box, bars)
        g_core = VGroup(g_col, readout).arrange(RIGHT, buff=0.70).move_to([0.0, -1.55, 0])
        link_a = Line(ga.get_right() + RIGHT * 0.04, readout.get_left() + LEFT * 0.04 + UP * 0.16,
                      color=TEAL, stroke_width=3.0)
        link_b = Line(gb.get_right() + RIGHT * 0.04, readout.get_left() + LEFT * 0.04 + DOWN * 0.16,
                      color=ORANGE, stroke_width=3.0)
        g_ico = VGroup(g_core, link_a, link_b)
        g_lab = T("gene interactions", size=28, color=TEXT, weight=BOLD).next_to(g_core, DOWN, buff=0.20)
        self.play(FadeIn(g_ico, scale=0.85), FadeIn(g_lab), run_time=0.45)
        self.wait(0.85)
        self.play(FadeOut(g_ico), FadeOut(g_lab), run_time=0.35)
        self.finish()


class S16Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = schematic_tag("schematic")

        # Paired inherited strips + schematic cell-count plot on the right
        pair_wt = VGroup(
            dna_strip("teal", flank_w=0.75, gene_w=0.80, h=0.24, center=[3.6, 2.75, 0]),
            dna_strip("teal", flank_w=0.75, gene_w=0.80, h=0.24, center=[3.6, 2.32, 0]),
        )
        pair_ko = VGroup(
            dna_strip("knockout", flank_w=0.75, gene_w=0.80, h=0.24, center=[3.6, 1.65, 0]),
            dna_strip("knockout", flank_w=0.75, gene_w=0.80, h=0.24, center=[3.6, 1.22, 0]),
        )
        P = count_plot(box=(1.55, 5.95, -2.35, 0.05))
        t_prog = ValueTracker(AGE_START)
        wt_c = P.live_curve(working_count, t_prog, color=TEAL, width=5.5)
        ko_c = P.live_curve(knockout_count, t_prog, color=ORANGE, width=5.5)

        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3, x=-5.6, y_bottom=-2.45, spacing=1.32, text_w=5.2, hex_h=0.72,
            level_size=22, title_size=26, note_size=22,
        )

        self.add(badge, stag, pair_wt, pair_ko, P, wt_c, ko_c)

        # Single-word cues in exact words.json order:
        # "gene" (0.00), "changes" (1.06), "chosen" (2.06), "in" (2.82)
        self.at("gene")
        self.play(ReplacementTransform(badge, lad), run_time=0.55)
        r0 = lad.fill(0, "Change one chosen gene")
        self.play(FadeIn(r0, shift=RIGHT * 0.12), t_prog.animate.set_value(1.2), run_time=0.65)

        self.at("changes")
        r1 = lad.fill(1, "Target, select, then inherit")
        self.play(FadeIn(r1, shift=RIGHT * 0.12), t_prog.animate.set_value(2.4), run_time=0.65)

        self.at("chosen")
        r2 = lad.fill(2, "Compare cell gain")
        self.play(FadeIn(r2, shift=RIGHT * 0.12), t_prog.animate.set_value(3.3), run_time=0.6)

        self.at("in")
        r3 = lad.fill(3, "Check the comparison")
        self.play(FadeIn(r3, shift=RIGHT * 0.12), t_prog.animate.set_value(AGE_END), run_time=0.8)
        self.finish()


class S17End(EndCard):
    LINE = "Gene targeting changes one chosen gene in mice,\nthen compares them with unchanged littermates."
