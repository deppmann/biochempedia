# ==============================================================================
# COLOUR MAP (one colour per concept, kept identical across the entire film)
#   TEAL   (#3FB8C0) : tissue function (gauges, bars, "Higher = better")
#   AMBER  (#F28C28) : protein (working-part blocks and empty slots)
#   VIOLET (#A478E8) : gene (instruction strip in tissue/cells)
#   RED    (bp_style): possible source of damage / harmful substance / warning !
#   GOLD   (bp_style): level badge active rung, level name, questions, highlights
#   TEXT   (bp_style): comparison group labels, cell outlines, procedure tags, signals
#   GREY   (bp_style): "schematic" tag, subtle tracks/dividers (never main labels)
#
# ONE WORLD CARRIED ACROSS SCENES:
#   Schematic tissue patches (connected geometric cell tiles) paired with
#   vertical TEAL function gauges (no numeric axes; all marked "schematic").
#   Patient tissue sits on the left; mouse group patches sit center/right,
#   zooming into the gene -> protein ON/OFF switch mechanism when altered.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what drives it):
#   s00_g7_hook       : Patient TEAL bar lowers via ValueTracker; 3 cell changes & ? links appear.
#   s02_g7_model      : Crash-test sled slides into barrier & bumper compresses; signal dots flow between animal patch & neighbor.
#   s03_hs_change     : Hex hops Grade 7->HS; gene strip & brief RED droplet appear; patient AMBER slots empty; mouse switch flips OFF.
#   s04_hs_compare    : Mouse AMBER blocks dwindle away; zooms out to Missing vs Control pair; scan markers travel beneath both.
#   s05_hs_uses       : Vial fills, circuit signal travels, immune-cell icon rotates slightly per clause.
#   s06_col_readout   : Hex hops HS->College; bars reveal directly (Low vs Normal); Missing splits, switch flips ON & AMBER accumulates.
#   s07_col_predict   : Restored TEAL bar rises partway toward Normal via ValueTracker; Still-missing stays Low; question appears.
#   s09_col_answer    : Sequential left-to-right highlight & forward arrows; matching procedure tags pulse; partial-recovery label lands.
#   s10_grad_controls : Hex hops College->Graduate; RED warning markers appear; dashed Control copy shows TEAL bar dropping to Low.
#   s11_grad_limits   : Matching ticking clocks & food/housing icons appear; patient patch returns with empty "After restoration?" gauge.
#   s12_grad_enabled  : Receptor+antibody Y icon, circuit with GOLD target crosshair, cell pair exchanging signal dots appear per clause.
#   s13_close         : Mini badge becomes full HopLadder; 4 rung titles reveal & brighten bottom-to-top; comparison fades on "recreating".
# ==============================================================================

from bp_parts import *
from bp_ladder import HopLadder

AMBER = "#F28C28"
VIOLET = "#A478E8"
LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------------------
# Level badge (top-left safe zone: x -6.3..-3.6, y 1.7..3.5; never on hook/title/pause/end)
# ------------------------------------------------------------------------------
def level_badge(level_index):
    """Mini HopLadder with 4 rungs (bottom=Grade 7, top=Graduate) and level name in GOLD."""
    x, y0, dy, half = -5.75, 2.02, 0.34, 0.24
    top = y0 + 3 * dy
    rails = VGroup(
        Line([x - half, y0 - 0.14, 0], [x - half, top + 0.18, 0], color=TEXT, stroke_width=3.5),
        Line([x + half, y0 - 0.14, 0], [x + half, top + 0.18, 0], color=TEXT, stroke_width=3.5),
    )
    rungs = VGroup(*[
        Line([x - half, y0 + i * dy, 0], [x + half, y0 + i * dy, 0], color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([x - half * 0.85, y0 + level_index * dy, 0],
                [x + half * 0.85, y0 + level_index * dy, 0], color=GOLD, stroke_width=5.5)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True
    hx = hex_mascot(0.36)
    hx.move_to([x, y0 + level_index * dy + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True
    label = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    label.move_to([-5.32, 2.52, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold, hx, label)
    g.gold = gold
    g.hex = hx
    g.label = label
    g.rung_y = lambda i: y0 + i * dy
    g.stand = lambda i: np.array([x, y0 + i * dy + hx.height / 2 + 0.03, 0])
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hop Hex up one rung in a short arc, move the gold bar, swap the level name."""
    new_label = T(LEVEL_NAMES[new_level], size=30, color=GOLD, weight=BOLD)
    new_label.move_to([-5.32, 2.52, 0], aligned_edge=LEFT)
    old_label = badge.label
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(badge.stand(new_level)),
        badge.gold.animate.move_to([-5.75, badge.rung_y(new_level), 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_label
    badge.level_index = new_level
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)


# ------------------------------------------------------------------------------
# Reusable schematic building blocks (no molecular structures, no people/animals)
# ------------------------------------------------------------------------------
def tissue_patch(rows=3, cols=4, cell_w=0.68, cell_h=0.58, buff=0.08,
                 outline=TEXT, fill_opacity=0.10, with_protein=False, protein_empty=False,
                 changes=False, seed=7):
    """Connected geometric tissue cells (no organic/molecular shapes)."""
    rng = np.random.default_rng(seed)
    cells = VGroup()
    extras = VGroup()
    for r in range(rows):
        for c in range(cols):
            if changes and (r == 1 and c == 2):
                # Gap where a cell is missing
                gap = DashedVMobject(
                    RoundedRectangle(corner_radius=0.08, width=cell_w, height=cell_h,
                                     stroke_color=TEXT, stroke_width=2),
                    num_dashes=10,
                )
                gap.move_to([c * (cell_w + buff), -r * (cell_h + buff), 0])
                gap.layout_ok = True
                cells.add(gap)
                continue
            w, h = cell_w, cell_h
            cell = RoundedRectangle(corner_radius=0.1, width=w, height=h,
                                    stroke_color=outline, stroke_width=2.6,
                                    fill_color=outline, fill_opacity=fill_opacity)
            pos = np.array([c * (cell_w + buff), -r * (cell_h + buff), 0])
            cell.move_to(pos)
            if changes and (r == 0 and c == 0):
                cell.stretch(0.78, 1).rotate(0.18 + rng.uniform(-0.04, 0.04))
            elif changes and (r == 2 and c == 1):
                cell.stretch(1.12, 0).rotate(-0.14)
            cells.add(cell)
            if changes and (r == 1 and c == 0):
                spot = Circle(radius=0.15, color=BG, fill_color=BG, fill_opacity=0.85,
                              stroke_color=RED, stroke_width=2.5).move_to(pos)
                extras.add(spot)
            if with_protein or protein_empty:
                dot = RoundedRectangle(corner_radius=0.04, width=0.22, height=0.16,
                                       stroke_color=AMBER, stroke_width=2.2,
                                       fill_color=AMBER if with_protein else BG,
                                       fill_opacity=0.92 if with_protein else 0.0).move_to(pos)
                extras.add(dot)
    g = VGroup(cells, extras)
    g.cells = cells
    g.extras = extras
    g.center()
    return g


def function_gauge(tracker, width=0.72, height=2.45, color=TEAL,
                   label="Tissue function", show_baseline=False, baseline_val=0.25,
                   empty=False, concealed=False, dashed=False, tick_label=None):
    """Vertical TEAL function gauge driven by a ValueTracker (0..1). No numeric axes."""
    if dashed:
        frame = DashedVMobject(
            RoundedRectangle(corner_radius=0.1, width=width, height=height,
                             stroke_color=TEXT, stroke_width=2.8),
            num_dashes=18,
        )
    else:
        frame = RoundedRectangle(corner_radius=0.1, width=width, height=height,
                                 stroke_color=TEXT, stroke_width=2.8,
                                 fill_color=BG, fill_opacity=0.55)
    frame.layout_ok = True
    g = VGroup(frame)

    if empty:
        q = T("?", size=42, color=GOLD, weight=BOLD).move_to(frame)
        g.add(q)
        g.qmark = q
    elif concealed:
        cover = RoundedRectangle(corner_radius=0.08, width=width - 0.1, height=height - 0.1,
                                 stroke_width=0, fill_color=GREY, fill_opacity=0.35).move_to(frame)
        q = T("?", size=38, color=TEXT, weight=BOLD).move_to(frame)
        g.add(cover, q)
        g.cover = cover
        g.qmark = q
    else:
        inner_h = height - 0.16
        inner_w = width - 0.16

        def make_bar():
            v = max(0.03, min(0.98, tracker.get_value()))
            bh = inner_h * v
            b = RoundedRectangle(corner_radius=0.05, width=inner_w, height=bh,
                                 stroke_width=0, fill_color=color, fill_opacity=0.92)
            b.move_to([frame.get_center()[0], frame.get_bottom()[1] + 0.08 + bh / 2, 0])
            b.layout_ok = True
            return b

        bar = always_redraw(make_bar)
        g.add(bar)
        g.bar = bar

    if show_baseline:
        by = frame.get_bottom()[1] + 0.08 + (height - 0.16) * baseline_val
        tick = Line([frame.get_left()[0] - 0.18, by, 0],
                    [frame.get_right()[0] + 0.18, by, 0],
                    color=TEXT, stroke_width=3.5)
        tick.layout_ok = True
        g.add(tick)
        g.baseline = tick
        if tick_label:
            tl = T(tick_label, size=22, color=TEXT).next_to(tick, LEFT, buff=0.14)
            g.add(tl)
            g.tick_label = tl

    g.frame = frame
    if label:
        lab = T(label, size=24, color=color if not empty else TEXT)
        lab.next_to(frame, UP, buff=0.16)
        g.add(lab)
        g.label = lab
    return g


def toggle_switch(on=True, width=1.15, height=0.52):
    """Simple schematic ON/OFF switch for a gene."""
    col = VIOLET if on else GREY
    track = RoundedRectangle(corner_radius=height / 2, width=width, height=height,
                             stroke_color=col, stroke_width=3.0,
                             fill_color=col, fill_opacity=0.22 if on else 0.08)
    knob = Circle(radius=height * 0.36, stroke_color=TEXT, stroke_width=2.0,
                  fill_color=AMBER if on else TEXT, fill_opacity=1.0)
    dx = (width / 2 - height * 0.5) * (1 if on else -1)
    knob.move_to(track.get_center() + RIGHT * dx)
    txt = T("ON" if on else "OFF", size=22, color=TEXT, weight=BOLD)
    txt.next_to(track, DOWN, buff=0.1)
    g = VGroup(track, knob, txt)
    g.track, g.knob, g.txt = track, knob, txt
    return g


def gene_strip(width=1.8, height=0.46, label="gene"):
    rect = RoundedRectangle(corner_radius=0.1, width=width, height=height,
                            stroke_color=VIOLET, stroke_width=3.0,
                            fill_color=VIOLET, fill_opacity=0.25)
    t = T(label, size=24, color=VIOLET, weight=BOLD).move_to(rect)
    g = VGroup(rect, t)
    g.rect, g.label = rect, t
    return g


def protein_blocks(n=4, size=0.34, buff=0.12, empty=False):
    blocks = VGroup(*[
        RoundedRectangle(corner_radius=0.06, width=size, height=size,
                         stroke_color=AMBER, stroke_width=2.5,
                         fill_color=AMBER if not empty else BG,
                         fill_opacity=0.92 if not empty else 0.0)
        for _ in range(n)
    ]).arrange(RIGHT, buff=buff)
    return blocks


def proc_tag(text="procedure"):
    return boxed_label(text, color=TEXT, size=22, pad=0.12, stroke=2.0, fill_opacity=0.12)


def warning_mark(size=0.36):
    tri = RegularPolygon(n=3, radius=size * 0.65, color=RED, stroke_width=2.6,
                         fill_color=RED, fill_opacity=0.25).rotate(0)
    exc = T("!", size=22, color=RED, weight=BOLD).move_to(tri).shift(DOWN * 0.03)
    g = VGroup(tri, exc)
    g.layout_ok = True
    return g


def clock_icon(radius=0.28):
    face = Circle(radius=radius, stroke_color=TEXT, stroke_width=2.4, fill_color=BG, fill_opacity=0.6)
    h = Line(ORIGIN, UP * radius * 0.55, color=TEXT, stroke_width=2.4)
    m = Line(ORIGIN, RIGHT * radius * 0.72, color=GOLD, stroke_width=2.2)
    g = VGroup(face, h, m)
    g.hand = m
    return g


def housing_icon():
    roof = Polygon(LEFT * 0.28, UP * 0.26, RIGHT * 0.28, color=TEXT, stroke_width=2.2,
                   fill_color=TEXT, fill_opacity=0.12)
    body = Rectangle(width=0.42, height=0.26, color=TEXT, stroke_width=2.2,
                     fill_color=TEXT, fill_opacity=0.10).next_to(roof, DOWN, buff=0)
    dish = Arc(radius=0.18, start_angle=PI, angle=PI, color=AMBER, stroke_width=2.5)
    dish.next_to(body, RIGHT, buff=0.14).shift(DOWN * 0.04)
    return VGroup(roof, body, dish)


def group_panel(title, width=3.8, height=3.2, with_switch=True, switch_on=True,
                with_protein=True, n_protein=4, dashed=False, color=TEXT, title_above=False):
    """Reusable schematic group panel representing a whole group of mice."""
    if dashed:
        box = DashedVMobject(
            RoundedRectangle(corner_radius=0.18, width=width, height=height,
                             stroke_color=color, stroke_width=2.6),
            num_dashes=26,
        )
    else:
        box = RoundedRectangle(corner_radius=0.18, width=width, height=height,
                               stroke_color=color, stroke_width=2.4,
                               fill_color=BG, fill_opacity=0.35)
    box.layout_ok = True
    t_size = 24 if len(title) > 15 else 26
    head = T(title, size=t_size, color=color, weight=BOLD)
    if head.width > width - 0.28:
        head = T(title, size=22, color=color, weight=BOLD)
    if title_above:
        head.next_to(box, UP, buff=0.16)
    else:
        head.move_to([box.get_center()[0], box.get_top()[1] - 0.34, 0])
    patch = tissue_patch(rows=2, cols=3, cell_w=0.52 if width >= 3.3 else 0.44,
                         cell_h=0.44 if width >= 3.3 else 0.36, buff=0.07,
                         outline=TEXT, fill_opacity=0.10,
                         with_protein=with_protein, protein_empty=not with_protein)
    if title_above:
        patch.move_to(box.get_center() + (UP * 0.22 if with_switch else ORIGIN))
    else:
        patch.move_to([box.get_center()[0], box.get_center()[1] + 0.12, 0])
    parts = [box, head, patch]
    g = VGroup(*parts)
    g.box, g.head, g.patch = box, head, patch
    if with_switch:
        sw = toggle_switch(on=switch_on, width=0.92 if width >= 3.3 else 0.80, height=0.4 if width >= 3.3 else 0.36)
        sw.move_to([box.get_center()[0] - width * 0.22, box.get_bottom()[1] + 0.56, 0])
        prots = protein_blocks(n=n_protein, size=0.24 if width >= 3.3 else 0.20, buff=0.08, empty=not with_protein)
        prots.move_to([box.get_center()[0] + width * 0.23, box.get_bottom()[1] + 0.56, 0])
        g.add(sw, prots)
        g.sw, g.prots = sw, prots
    return g


def flip_switch(scene, sw, to_on=False, width=1.25, height=0.52, run_time=0.65):
    """Smoothly flip toggle switch without garbling ON/OFF text."""
    col = VIOLET if to_on else GREY
    dx = (width / 2 - height * 0.5) * (1 if to_on else -1)
    new_txt = T("ON" if to_on else "OFF", size=22, color=TEXT, weight=BOLD)
    new_txt.move_to(sw.txt.get_center())
    scene.play(
        sw.track.animate.set_stroke(color=col).set_fill(color=col, opacity=0.22 if to_on else 0.08),
        sw.knob.animate.move_to(sw.track.get_center() + RIGHT * dx).set_fill(color=AMBER if to_on else TEXT),
        swap(sw.txt, new_txt, run_time=run_time),
        run_time=run_time,
    )
    sw.txt = new_txt


# ==============================================================================
# SCENE 00: Grade 7 Hook (no level badge per TASK.md override)
# ==============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        patch = tissue_patch(rows=3, cols=4, cell_w=0.95, cell_h=0.80, buff=0.12,
                             outline=TEXT, fill_opacity=0.11, changes=False)
        patch.move_to([-1.55, -0.15, 0])
        tag = T("Patient tissue", size=32, color=TEXT, weight=BOLD).next_to(patch, UP, buff=0.35)

        val = ValueTracker(0.84)
        gauge = function_gauge(val, width=0.95, height=3.4, color=TEAL, label="How well it works")
        gauge.move_to([3.7, -0.15, 0])
        gauge.label.next_to(gauge.frame, UP, buff=0.3)
        stag = scope_tag("schematic")

        self.add(patch, tag, gauge, stag)
        self.at("works poorly")
        self.play(val.animate.set_value(0.22), run_time=1.35, rate_func=smooth)

        self.at("many things at once")
        changed_patch = tissue_patch(rows=3, cols=4, cell_w=0.95, cell_h=0.80, buff=0.12,
                                     outline=TEXT, fill_opacity=0.11, changes=True, seed=7)
        changed_patch.move_to(patch.get_center())
        self.play(Transform(patch, changed_patch), run_time=0.8)

        # Clean '?' markers in the open gap between patch and gauge (no crossing over cells!)
        px = patch.get_right()[0] + 0.16
        gx = gauge.frame.get_left()[0] - 0.18
        mx = (px + gx) / 2
        y_rows = [patch.get_top()[1] - 0.44, patch.get_center()[1], patch.get_bottom()[1] + 0.44]
        q_links = VGroup()
        for yr in y_rows:
            l1 = DashedVMobject(Line([px, yr, 0], [mx - 0.28, yr, 0], color=GOLD, stroke_width=2.6), num_dashes=5)
            l2 = DashedVMobject(Line([mx + 0.28, yr, 0], [gx, yr, 0], color=GOLD, stroke_width=2.6), num_dashes=5)
            l1.layout_ok = True
            l2.layout_ok = True
            q = T("?", size=30, color=GOLD, weight=BOLD).move_to([mx, yr, 0])
            q_links.add(l1, q, l2)

        self.at("Which change")
        self.play(FadeIn(q_links), run_time=0.6)
        self.play(Indicate(q_links, color=GOLD, scale_factor=1.08), run_time=0.9)
        self.finish()


# ==============================================================================
# SCENE 01: Title Card
# ==============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Animal Models of Disease"


# ==============================================================================
# SCENE 02: Grade 7 Model (crash test analogy + one feature + living animal)
# ==============================================================================
class S02G7Model(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = scope_tag("schematic")

        # Patient patch & low TEAL bar carried from hook (same 4x3 = 12-cell grid), shrunk to left edge
        pat = tissue_patch(rows=3, cols=4, cell_w=0.38, cell_h=0.34, buff=0.05,
                           outline=TEXT, fill_opacity=0.10, changes=True, seed=7)
        pat.move_to([-5.0, -0.45, 0])
        pat_tag = T("Patient tissue", size=24, color=TEXT, weight=BOLD).next_to(pat, UP, buff=0.2)
        p_val = ValueTracker(0.22)
        pat_gauge = function_gauge(p_val, width=0.42, height=1.50, color=TEAL, label="")
        pat_gauge.next_to(pat, RIGHT, buff=0.18)

        # Crash test sled & stationary barrier
        track = Line([-1.8, -1.35, 0], [5.1, -1.35, 0], color=GREY, stroke_width=4)
        barrier = RoundedRectangle(corner_radius=0.06, width=0.55, height=2.2,
                                   stroke_color=TEXT, stroke_width=3,
                                   fill_color=GREY, fill_opacity=0.45)
        barrier.move_to([4.6, -0.25, 0])
        barrier_lab = T("barrier", size=24, color=TEXT).next_to(barrier, UP, buff=0.18)

        sled_body = RoundedRectangle(corner_radius=0.1, width=1.9, height=0.85,
                                     stroke_color=TEXT, stroke_width=3,
                                     fill_color=TEXT, fill_opacity=0.14)
        bumper = RoundedRectangle(corner_radius=0.06, width=0.42, height=0.72,
                                  stroke_color=GOLD, stroke_width=3,
                                  fill_color=GOLD, fill_opacity=0.45)
        bumper.next_to(sled_body, RIGHT, buff=0)
        wheel_l = Circle(radius=0.22, color=TEXT, stroke_width=3, fill_color=BG, fill_opacity=1.0)
        wheel_r = wheel_l.copy()
        wheel_l.next_to(sled_body, DOWN, buff=0).shift(LEFT * 0.55)
        wheel_r.next_to(sled_body, DOWN, buff=0).shift(RIGHT * 0.55)
        test_tag = T("test", size=26, color=GOLD, weight=BOLD).move_to(sled_body)
        sled = VGroup(sled_body, bumper, wheel_l, wheel_r, test_tag)
        sled.move_to([-0.5, -0.7, 0])

        self.add(badge, pat, pat_tag, pat_gauge, stag)
        self.at("work like crash tests")
        self.play(FadeIn(track), FadeIn(barrier), FadeIn(barrier_lab), FadeIn(sled), run_time=0.6)

        self.at("recreate a condition")
        hit_dx = barrier.get_left()[0] - bumper.get_right()[0]
        self.play(sled.animate.shift(RIGHT * hit_dx), run_time=1.35, rate_func=rush_into)
        # Compress bumper WITHOUT shifting sled simultaneously (prevents Manim conflict)
        self.play(bumper.animate.stretch(0.45, 0, about_edge=RIGHT), run_time=0.22)
        self.wait(0.25)
        self.play(bumper.animate.stretch(1 / 0.45, 0, about_edge=RIGHT), run_time=0.22)
        self.play(sled.animate.shift(LEFT * (hit_dx * 0.55)), run_time=0.85)
        self.play(sled.animate.shift(RIGHT * (hit_dx * 0.55)), run_time=0.95, rate_func=rush_into)
        self.play(bumper.animate.stretch(0.45, 0, about_edge=RIGHT), run_time=0.22)

        self.at("Researchers usually can't")
        sled_grp = VGroup(track, barrier, barrier_lab, sled)
        self.play(FadeOut(sled_grp), run_time=0.6)

        # Animal tissue patch at center (matching 4x3 grid, NO function bar yet!)
        self.at("one feature")
        ani = tissue_patch(rows=3, cols=4, cell_w=0.58, cell_h=0.52, buff=0.07,
                           outline=TEXT, fill_opacity=0.12, changes=False)
        ani.move_to([0.6, -0.45, 0])
        # Copy the single missing-cell gap feature at (r=1, c=2), index 6
        gap_pos = ani.cells[6].get_center()
        ani_gap = DashedVMobject(
            RoundedRectangle(corner_radius=0.08, width=0.58, height=0.52,
                             stroke_color=TEXT, stroke_width=2.4),
            num_dashes=10,
        ).move_to(gap_pos)
        ani_gap.layout_ok = True
        ani.cells[6].become(ani_gap)
        ani_tag = T("Animal tissue", size=28, color=TEXT, weight=BOLD).next_to(ani, UP, buff=0.28)
        self.play(FadeIn(ani), FadeIn(ani_tag), run_time=0.65)

        # Highlight the matching disease feature (missing-cell gap) in BOTH patches using TEXT (not amber/gold)
        p_hl = SurroundingRectangle(pat.cells[6], color=TEXT, stroke_width=3.5, buff=0.04)
        a_hl = SurroundingRectangle(ani.cells[6], color=TEXT, stroke_width=3.5, buff=0.05)
        p_hl.layout_ok = True
        a_hl.layout_ok = True
        link_x0 = pat_gauge.get_right()[0] + 0.16
        link_x1 = ani.get_left()[0] - 0.16
        link_y = ani.get_center()[1]
        link = DashedVMobject(
            Line([link_x0, link_y, 0], [link_x1, link_y, 0], color=TEXT, stroke_width=2.8),
            num_dashes=10,
        )
        link.layout_ok = True
        one_lab = T("one feature", size=24, color=TEXT, weight=BOLD).move_to([(link_x0 + link_x1) / 2, link_y + 0.36, 0])
        self.play(Create(p_hl), Create(a_hl), Create(link), FadeIn(one_lab), run_time=0.8)

        # Neighboring cluster exchanging white signal dots
        self.at("the body's parts work together")
        nb = tissue_patch(rows=2, cols=2, cell_w=0.52, cell_h=0.46, buff=0.08,
                          outline=TEXT, fill_opacity=0.10)
        nb.move_to([4.25, -0.45, 0])
        nb_tag = T("Neighbor tissue", size=24, color=TEXT).next_to(nb, UP, buff=0.24)
        self.play(FadeIn(nb), FadeIn(nb_tag), run_time=0.55)

        sig_t = ValueTracker(0.0)
        start_x = ani.get_right()[0] + 0.14
        end_x = nb.get_left()[0] - 0.14
        y_mid = ani.get_center()[1]

        def sig_dot(dir_right, offset):
            return always_redraw(lambda: Dot(
                point=[
                    (start_x + (end_x - start_x) * ((sig_t.get_value() + offset) % 1.0))
                    if dir_right
                    else (end_x - (end_x - start_x) * ((sig_t.get_value() + offset) % 1.0)),
                    y_mid + (0.22 if dir_right else -0.22),
                    0,
                ],
                radius=0.09,
                color=TEXT,
            ))

        dots = VGroup(sig_dot(True, 0.0), sig_dot(True, 0.5), sig_dot(False, 0.25), sig_dot(False, 0.75))
        self.add(dots)
        self.play(sig_t.animate.set_value(2.6), run_time=2.8, rate_func=linear)
        self.finish()


# ==============================================================================
# SCENE 03: High School Change (Hex hops G7 -> HS; gene strip; switch flips OFF)
# ==============================================================================
class S03HsChange(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # Starts on Grade 7 so hop is visible
        stag = scope_tag("schematic")

        pat = tissue_patch(rows=3, cols=3, cell_w=0.46, cell_h=0.40, buff=0.07,
                           outline=TEXT, fill_opacity=0.10, changes=True, seed=7)
        pat.move_to([-4.6, -0.45, 0])
        pat_tag = T("Patient tissue", size=24, color=TEXT, weight=BOLD).next_to(pat, UP, buff=0.2)
        p_val = ValueTracker(0.22)
        pat_gauge = function_gauge(p_val, width=0.45, height=1.55, color=TEAL, label="")
        pat_gauge.next_to(pat, RIGHT, buff=0.28)

        mouse = tissue_patch(rows=3, cols=3, cell_w=0.68, cell_h=0.58, buff=0.09,
                             outline=TEXT, fill_opacity=0.12)
        mouse.move_to([0.6, -0.45, 0])
        m_tag = T("Mouse group", size=28, color=TEXT, weight=BOLD).next_to(mouse, UP, buff=0.26)

        self.add(badge, pat, pat_tag, pat_gauge, mouse, m_tag, stag)

        self.at("researchers can recreate")
        hop_badge(self, badge, 1, run_time=0.6)

        self.at("altering genes")
        g_strip = gene_strip(width=1.8, height=0.5, label="gene")
        g_strip.next_to(mouse, DOWN, buff=0.45)
        self.play(FadeIn(g_strip, shift=UP * 0.12), run_time=0.55)

        self.at("instructions")
        inst_lab = T("instructions", size=24, color=VIOLET).next_to(g_strip, RIGHT, buff=0.25)
        self.play(FadeIn(inst_lab), Indicate(g_strip, color=VIOLET, scale_factor=1.08), run_time=0.95)

        self.at("harmful substances")
        drop = VGroup(
            Circle(radius=0.26, color=RED, stroke_width=2.6, fill_color=RED, fill_opacity=0.4),
            Polygon(LEFT * 0.24, UP * 0.52, RIGHT * 0.24, color=RED, stroke_width=2.6,
                    fill_color=RED, fill_opacity=0.4).shift(UP * 0.08),
        ).move_to([3.85, -0.35, 0])
        drop_lab = T("harmful substance", size=24, color=RED).next_to(drop, DOWN, buff=0.18)
        self.play(FadeIn(drop), FadeIn(drop_lab), run_time=0.55)
        self.play(drop.animate.shift(DOWN * 0.22), run_time=1.0, rate_func=there_and_back)

        self.at("Suppose patients")
        self.play(FadeOut(drop), FadeOut(drop_lab), FadeOut(inst_lab), run_time=0.45)

        self.at("patients lack a protein")
        empty_pat = tissue_patch(rows=3, cols=3, cell_w=0.46, cell_h=0.40, buff=0.07,
                                 outline=TEXT, fill_opacity=0.10, protein_empty=True, seed=7)
        empty_pat.move_to(pat.get_center())
        no_prot_lab = T("protein missing", size=22, color=AMBER).next_to(pat, DOWN, buff=0.2)
        self.play(Transform(pat, empty_pat), FadeIn(no_prot_lab), run_time=0.8)
        self.play(Indicate(pat_gauge.frame, color=TEAL, scale_factor=1.08), run_time=1.0)

        # Zoom into mouse tissue mechanism
        self.at("In mice")
        self.play(FadeOut(mouse), FadeOut(m_tag), FadeOut(g_strip), run_time=0.45)

        mech_box = RoundedRectangle(corner_radius=0.2, width=8.2, height=3.8,
                                    stroke_color=TEXT, stroke_width=2.4,
                                    fill_color=BG, fill_opacity=0.4).move_to([1.3, -0.25, 0])
        mech_title = T("Inside mouse tissue", size=28, color=TEXT, weight=BOLD).next_to(
            mech_box, UP, buff=0.22
        )
        gene_z = gene_strip(width=2.0, height=0.62, label="gene").move_to([-1.25, 0.25, 0])
        sw_on = toggle_switch(on=True, width=1.25, height=0.52).next_to(gene_z, DOWN, buff=0.55)
        arrow_make = Arrow([-0.1, 0.25, 0], [2.45, 0.25, 0], color=AMBER, stroke_width=5, buff=0.1)
        arrow_lab = T("cells make protein", size=24, color=AMBER).next_to(arrow_make, UP, buff=0.16)
        prots = protein_blocks(n=4, size=0.46, buff=0.16).move_to([3.85, 0.25, 0])
        prot_lab = T("protein", size=24, color=AMBER, weight=BOLD).next_to(prots, DOWN, buff=0.2)

        mech = VGroup(mech_box, mech_title, gene_z, sw_on, arrow_make, arrow_lab, prots, prot_lab)
        self.play(FadeIn(mech), run_time=0.7)

        self.at("switch off")
        # Dim the 'cells make protein' arrow (both shaft and tip) and label simultaneously as the switch flips OFF
        col_off = GREY
        dx_off = (1.25 / 2 - 0.52 * 0.5) * -1
        new_off_txt = T("OFF", size=22, color=TEXT, weight=BOLD).move_to(sw_on.txt.get_center())
        self.play(
            sw_on.track.animate.set_stroke(color=col_off).set_fill(color=col_off, opacity=0.08),
            sw_on.knob.animate.move_to(sw_on.track.get_center() + RIGHT * dx_off).set_fill(color=TEXT),
            swap(sw_on.txt, new_off_txt, run_time=0.75),
            arrow_make.animate.set_opacity(0.18),
            arrow_make.tip.animate.set_opacity(0.18),
            arrow_lab.animate.set_opacity(0.28),
            run_time=0.75,
        )
        sw_on.txt = new_off_txt
        # Do NOT remove AMBER blocks yet, and NO mouse function bar!
        self.finish()


# ==============================================================================
# SCENE 04: High School Compare (blocks dwindle; Missing vs Control; same test)
# ==============================================================================
class S04HsCompare(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")

        # Carry zoomed-in mouse mechanism from end of S03
        mech_box = RoundedRectangle(corner_radius=0.2, width=8.2, height=3.8,
                                    stroke_color=TEXT, stroke_width=2.4,
                                    fill_color=BG, fill_opacity=0.4).move_to([0.0, -0.25, 0])
        mech_title = T("Inside mouse tissue", size=28, color=TEXT, weight=BOLD).next_to(
            mech_box, UP, buff=0.22
        )
        gene_z = gene_strip(width=2.0, height=0.62, label="gene").move_to([-2.55, 0.25, 0])
        sw_off = toggle_switch(on=False, width=1.25, height=0.52).next_to(gene_z, DOWN, buff=0.55)
        arrow_make = Arrow([-1.4, 0.25, 0], [1.15, 0.25, 0], color=AMBER, stroke_width=5, buff=0.1)
        arrow_make.set_opacity(0.18)
        arrow_make.tip.set_opacity(0.18)
        arrow_lab = T("cells make protein", size=24, color=AMBER).next_to(arrow_make, UP, buff=0.16)
        arrow_lab.set_opacity(0.28)
        prots = protein_blocks(n=4, size=0.46, buff=0.16).move_to([2.55, 0.25, 0])
        prot_lab = T("protein", size=24, color=AMBER, weight=BOLD).next_to(prots, DOWN, buff=0.2)
        mech = VGroup(mech_box, mech_title, gene_z, sw_off, arrow_make, arrow_lab, prots, prot_lab)

        self.add(badge, mech, stag)

        self.at("stops the mice")
        # Slowly dwindle existing AMBER blocks away one by one
        for blk in reversed(prots):
            self.play(
                blk.animate.set_fill(opacity=0.0),
                run_time=0.65,
            )

        self.at("so researchers can test")
        p_miss = group_panel("Protein missing", width=3.9, height=3.35,
                             with_switch=True, switch_on=False, with_protein=False)
        p_miss.move_to([-3.65, -0.35, 0])
        self.play(FadeOut(mech, scale=0.72), run_time=0.45, rate_func=smooth)
        self.play(FadeIn(p_miss, scale=1.08), run_time=0.45, rate_func=smooth)

        self.at("Other mice go through")
        p_ctrl = group_panel("Control group", width=3.9, height=3.35,
                             with_switch=True, switch_on=True, with_protein=True)
        p_ctrl.move_to([2.25, -0.35, 0])
        self.play(FadeIn(p_ctrl, shift=LEFT * 0.2), run_time=0.7)

        self.at("same procedure")
        tag_l = proc_tag("procedure").next_to(p_miss, DOWN, buff=0.24)
        tag_r = proc_tag("procedure").next_to(p_ctrl, DOWN, buff=0.24)
        self.play(FadeIn(tag_l), FadeIn(tag_r), run_time=0.55)

        self.at("the same test")
        g_l = function_gauge(ValueTracker(0.5), width=0.62, height=2.2,
                             color=TEAL, label="Tissue\nfunction", concealed=True)
        g_l.next_to(p_miss, RIGHT, buff=0.28).shift(DOWN * 0.1)
        g_r = function_gauge(ValueTracker(0.5), width=0.62, height=2.2,
                             color=TEAL, label="Tissue\nfunction", concealed=True)
        g_r.next_to(p_ctrl, RIGHT, buff=0.28).shift(DOWN * 0.1)
        self.play(FadeIn(g_l), FadeIn(g_r), run_time=0.6)

        # Identical measurement marker sweeping beneath each patch
        scan_t = ValueTracker(0.0)
        def make_scan(panel):
            return always_redraw(lambda: Dot(
                point=[
                    panel.get_left()[0] + 0.3 + (panel.width - 0.6) * scan_t.get_value(),
                    panel.get_bottom()[1] + 0.1,
                    0,
                ],
                radius=0.10,
                color=TEAL,
            ))

        s_l, s_r = make_scan(p_miss), make_scan(p_ctrl)
        self.add(s_l, s_r)
        self.play(scan_t.animate.set_value(1.0), run_time=1.4, rate_func=smooth)
        self.finish()


# ==============================================================================
# SCENE 05: High School Uses (quick 3 objects, one per clause)
# ==============================================================================
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        # Cancer researcher: medicine vial
        vial_body = RoundedRectangle(corner_radius=0.14, width=1.1, height=1.6,
                                     stroke_color=TEXT, stroke_width=3,
                                     fill_color=BG, fill_opacity=0.6)
        vial_neck = Rectangle(width=0.52, height=0.32, stroke_color=TEXT, stroke_width=3,
                              fill_color=BG, fill_opacity=0.6).next_to(vial_body, UP, buff=0)
        vial_cap = RoundedRectangle(corner_radius=0.06, width=0.64, height=0.22,
                                    stroke_color=TEXT, stroke_width=2.5,
                                    fill_color=GREY, fill_opacity=0.8).next_to(vial_neck, UP, buff=0)
        liquid = RoundedRectangle(corner_radius=0.08, width=0.92, height=0.85,
                                  stroke_width=0, fill_color=TEAL, fill_opacity=0.75)
        liquid.move_to(vial_body.get_bottom() + UP * 0.48)
        vial = VGroup(vial_body, vial_neck, vial_cap, liquid).move_to([-4.0, 0.0, 0])
        lab_c = T("Cancer researcher", size=26, color=TEXT, weight=BOLD).next_to(vial, DOWN, buff=0.38)

        self.at("Cancer researchers")
        self.play(FadeIn(vial), FadeIn(lab_c), run_time=0.5)
        self.play(liquid.animate.stretch(1.18, 1, about_edge=DOWN), run_time=0.7)

        # Neuroscientist: simple node-and-line circuit
        pts = [
            np.array([-1.1, 0.4, 0]),
            np.array([-0.2, 0.85, 0]),
            np.array([0.85, 0.35, 0]),
            np.array([-0.3, -0.35, 0]),
            np.array([0.75, -0.45, 0]),
        ]
        edges = [(0, 1), (1, 2), (0, 3), (3, 4), (1, 3), (2, 4)]
        lines = VGroup(*[Line(pts[a], pts[b], color=TEXT, stroke_width=3) for a, b in edges])
        nodes = VGroup(*[Circle(radius=0.18, color=VIOLET, stroke_width=3,
                                fill_color=VIOLET, fill_opacity=0.45).move_to(p) for p in pts])
        circuit = VGroup(lines, nodes).move_to([0.0, 0.05, 0])
        lab_n = T("Neuroscientist", size=26, color=TEXT, weight=BOLD).next_to(circuit, DOWN, buff=0.52)

        self.at("neuroscientists")
        self.play(FadeIn(circuit), FadeIn(lab_n), run_time=0.5)
        pulse_dot = Dot(pts[0], radius=0.11, color=GOLD)
        self.add(pulse_dot)
        self.play(pulse_dot.animate.move_to(pts[1]), run_time=0.35)
        self.play(pulse_dot.animate.move_to(pts[2]), run_time=0.35)
        self.play(pulse_dot.animate.move_to(pts[4]), run_time=0.35)

        # Immunologist: simple immune-cell icon
        core = Circle(radius=0.68, stroke_color=TEXT, stroke_width=3,
                      fill_color=AMBER, fill_opacity=0.22)
        spikes = VGroup(*[
            Line(core.point_at_angle(a), core.point_at_angle(a) * 1.32, color=AMBER, stroke_width=4)
            for a in np.linspace(0, TAU, 8, endpoint=False)
        ])
        imm = VGroup(spikes, core).move_to([4.0, 0.05, 0])
        lab_i = T("Immunologist", size=26, color=TEXT, weight=BOLD).next_to(imm, DOWN, buff=0.42)

        self.at("immunologists")
        self.play(FadeIn(imm), FadeIn(lab_i), run_time=0.5)
        self.play(Rotate(imm, angle=0.55), run_time=1.0, rate_func=smooth)
        self.finish()


# ==============================================================================
# SCENE 06: College Readout (Hex hops HS->College; reveal bars; split & restore)
# ==============================================================================
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Starts on High school so hop is visible
        stag = scope_tag("schematic")

        p_miss = group_panel("Protein missing", width=3.9, height=3.35,
                             with_switch=True, switch_on=False, with_protein=False)
        p_miss.move_to([-3.65, -0.35, 0])
        p_ctrl = group_panel("Control group", width=3.9, height=3.35,
                             with_switch=True, switch_on=True, with_protein=True)
        p_ctrl.move_to([2.25, -0.35, 0])

        g_l_hid = function_gauge(ValueTracker(0.24), width=0.62, height=2.2,
                                 color=TEAL, label="Tissue\nfunction", concealed=True)
        g_l_hid.next_to(p_miss, RIGHT, buff=0.28).shift(DOWN * 0.1)
        g_r_hid = function_gauge(ValueTracker(0.84), width=0.62, height=2.2,
                                 color=TEAL, label="Tissue\nfunction", concealed=True)
        g_r_hid.next_to(p_ctrl, RIGHT, buff=0.28).shift(DOWN * 0.1)

        self.add(badge, p_miss, p_ctrl, g_l_hid, g_r_hid, stag)

        self.at("in this test")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("higher reading")
        up_arrow = Arrow(
            g_r_hid.frame.get_right() + RIGHT * 0.36 + DOWN * 0.95,
            g_r_hid.frame.get_right() + RIGHT * 0.36 + UP * 0.95,
            color=TEAL, stroke_width=4.5, buff=0.04,
        )
        higher_lab = T("Higher =\nbetter function", size=24, color=TEAL, weight=BOLD).move_to([0.0, 2.55, 0])
        self.play(FadeIn(higher_lab), GrowArrow(up_arrow), run_time=0.6)

        # Reveal directly at their heights (NO falling animation!)
        self.at("Suppose")
        g_l_rev = function_gauge(ValueTracker(0.24), width=0.62, height=2.2,
                                 color=TEAL, label="Low")
        g_l_rev.move_to(g_l_hid.frame.get_center())
        g_l_rev.label.next_to(g_l_rev.frame, UP, buff=0.14)
        g_r_rev = function_gauge(ValueTracker(0.84), width=0.62, height=2.2,
                                 color=TEAL, label="Normal")
        g_r_rev.move_to(g_r_hid.frame.get_center())
        g_r_rev.label.next_to(g_r_rev.frame, UP, buff=0.14)
        self.remove(g_l_hid, g_r_hid)
        self.add(g_l_rev, g_r_rev)
        self.play(FadeOut(up_arrow), run_time=0.3)

        # Split Protein missing into two affected group panels; shrink Control to Normal reference bar
        self.at("switch the gene back on")
        self.play(FadeOut(p_ctrl), FadeOut(p_miss), FadeOut(g_l_rev), FadeOut(g_r_rev),
                  FadeOut(higher_lab), run_time=0.55)

        p_res = group_panel("Protein restored", width=3.45, height=3.1,
                            with_switch=True, switch_on=False, with_protein=False)
        p_res.move_to([-3.85, -0.15, 0])
        p_still = group_panel("Protein still missing", width=3.45, height=3.1,
                              with_switch=True, switch_on=False, with_protein=False)
        p_still.move_to([1.25, -0.15, 0])

        g_res = function_gauge(ValueTracker(0.24), width=0.56, height=2.2, color=TEAL,
                               label="", show_baseline=True, baseline_val=0.24)
        g_res.next_to(p_res, RIGHT, buff=0.24).shift(DOWN * 0.08)

        g_still = function_gauge(ValueTracker(0.24), width=0.56, height=2.2, color=TEAL,
                                 label="", show_baseline=True, baseline_val=0.24)
        g_still.next_to(p_still, RIGHT, buff=0.24).shift(DOWN * 0.08)

        bl_lab = T("Before restoration", size=22, color=TEXT).move_to([-1.2, -2.28, 0])

        g_ref = function_gauge(ValueTracker(0.84), width=0.52, height=2.2, color=TEAL,
                               label="Normal\nref.")
        g_ref.move_to([5.45, g_res.frame.get_center()[1], 0])
        g_ref.label.next_to(g_ref.frame, UP, buff=0.14)

        self.play(FadeIn(p_res), FadeIn(p_still), FadeIn(g_res), FadeIn(g_still),
                  FadeIn(g_ref), FadeIn(bl_lab), run_time=0.65)

        # Flip switch ON in restored group cleanly and accumulate AMBER blocks gradually
        flip_switch(self, p_res.sw, to_on=True, width=0.92, height=0.4, run_time=0.65)
        for blk in p_res.prots:
            self.play(blk.animate.set_fill(color=AMBER, opacity=0.92), run_time=0.45)
        self.finish()


# ==============================================================================
# Shared builder for S07/S08/S09 two-affected-panel layout
# ==============================================================================
def build_recovery_world(restored_val=0.62, with_question=False):
    p_res = group_panel("Protein restored", width=3.45, height=3.1,
                        with_switch=True, switch_on=True, with_protein=True)
    p_res.move_to([-3.85, -0.15, 0])
    p_still = group_panel("Protein still missing", width=3.45, height=3.1,
                          with_switch=True, switch_on=False, with_protein=False)
    p_still.move_to([1.25, -0.15, 0])

    tag_l = proc_tag("procedure").next_to(p_res, DOWN, buff=0.22)
    tag_r = proc_tag("procedure").next_to(p_still, DOWN, buff=0.22)

    t_res = ValueTracker(restored_val)
    t_still = ValueTracker(0.24)
    g_res = function_gauge(t_res, width=0.56, height=2.2, color=TEAL,
                           label="", show_baseline=True, baseline_val=0.24)
    g_res.next_to(p_res, RIGHT, buff=0.24).shift(DOWN * 0.08)
    bl_lab = T("Before restoration", size=22, color=TEXT).move_to([-1.2, -2.52, 0])

    g_still = function_gauge(t_still, width=0.56, height=2.2, color=TEAL,
                             label="", show_baseline=True, baseline_val=0.24)
    g_still.next_to(p_still, RIGHT, buff=0.24).shift(DOWN * 0.08)

    g_ref = function_gauge(ValueTracker(0.84), width=0.52, height=2.2, color=TEAL,
                           label="Normal\nref.")
    g_ref.move_to([5.45, g_res.frame.get_center()[1], 0])
    g_ref.label.next_to(g_ref.frame, UP, buff=0.14)

    grp = VGroup(p_res, p_still, tag_l, tag_r, g_res, g_still, g_ref, bl_lab, scope_tag("schematic"))
    return grp, dict(p_res=p_res, p_still=p_still, tag_l=tag_l, tag_r=tag_r,
                     g_res=g_res, g_still=g_still, g_ref=g_ref,
                     t_res=t_res, t_still=t_still, bl_lab=bl_lab)


# ==============================================================================
# SCENE 07: College Predict
# ==============================================================================
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        grp, d = build_recovery_world(restored_val=0.24)
        self.add(badge, grp)

        self.at("same procedure")
        self.play(Indicate(d["tag_l"], color=GOLD, scale_factor=1.12),
                  Indicate(d["tag_r"], color=GOLD, scale_factor=1.12), run_time=0.8)

        self.at("restored improve")
        self.play(d["t_res"].animate.set_value(0.62), run_time=1.2, rate_func=smooth)

        self.at("what does that tell us")
        q = question_card("What does recovery tell us?", y=-3.12, size=30, max_w=9.5)
        self.play(FadeIn(q.question), run_time=0.55)
        self.finish()


# ==============================================================================
# SCENE 08: Predict Pause (silent 4.5s, NO level badge)
# ==============================================================================
class S08Pause(PredictPause):
    QUESTION = "What does recovery tell us?"
    SECONDS = 4.5
    CARD = {"y": -3.12, "size": 30, "max_w": 9.5}
    RING_AT = (5.8, -2.55, 0)

    def backdrop(self):
        grp, _ = build_recovery_world(restored_val=0.62)
        return grp


# ==============================================================================
# SCENE 09: College Answer (chronological highlight, forward arrows, partial recovery)
# ==============================================================================
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        grp, d = build_recovery_world(restored_val=0.62)
        self.add(badge, grp)

        self.at("missing the protein")
        hi_miss = SurroundingRectangle(d["p_still"].box, color=TEAL, stroke_width=4, buff=0.05)
        hi_miss.layout_ok = True
        self.play(Create(hi_miss), run_time=0.6)

        self.at("restoring the protein improved it")
        self.play(FadeOut(hi_miss), run_time=0.35)
        hi_res = SurroundingRectangle(d["p_res"].box, color=AMBER, stroke_width=4, buff=0.05)
        hi_res.layout_ok = True
        up_arr = Arrow(d["g_res"].frame.get_bottom() + RIGHT * 0.42 + UP * 0.55,
                       d["g_res"].frame.get_top() + RIGHT * 0.42 + DOWN * 0.42,
                       color=TEAL, stroke_width=4, buff=0.02)
        self.play(Create(hi_res), GrowArrow(up_arr), run_time=0.8)

        self.at("same procedure")
        self.play(FadeOut(hi_res), FadeOut(up_arr), run_time=0.35)
        self.play(Indicate(d["tag_l"], color=GOLD, scale_factor=1.18),
                  Indicate(d["tag_r"], color=GOLD, scale_factor=1.18), run_time=0.9)

        self.at("some function can return")
        rec_lab = T("Some function recovered", size=24, color=TEAL, weight=BOLD)
        rec_lab.move_to([-0.8, 2.08, 0])
        rec_ptr = Line(rec_lab.get_bottom() + DOWN * 0.06,
                       d["g_res"].frame.get_top() + UP * 0.10,
                       color=TEAL, stroke_width=2.6)
        rec_ptr.layout_ok = True
        ref_y = d["g_ref"].frame.get_bottom()[1] + 0.08 + (2.2 - 0.16) * 0.84
        # Short matching dashed reference ticks on the restored gauge and Normal ref. gauge (never crossing middle panel)
        tick_res = DashedVMobject(
            Line([d["g_res"].frame.get_left()[0] - 0.14, ref_y, 0],
                 [d["g_res"].frame.get_right()[0] + 0.14, ref_y, 0],
                 color=GREY, stroke_width=2.6),
            num_dashes=6,
        )
        tick_ref = DashedVMobject(
            Line([d["g_ref"].frame.get_left()[0] - 0.14, ref_y, 0],
                 [d["g_ref"].frame.get_right()[0] + 0.14, ref_y, 0],
                 color=GREY, stroke_width=2.6),
            num_dashes=6,
        )
        tick_res.layout_ok = True
        tick_ref.layout_ok = True
        ref_line = VGroup(tick_res, tick_ref)
        self.play(FadeIn(rec_lab), Create(rec_ptr), Create(ref_line), run_time=0.75)
        self.finish()


# ==============================================================================
# SCENE 10: Graduate Controls (Hex hops College->Graduate; procedure warning)
# ==============================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Starts on College so hop is visible
        stag = scope_tag("schematic")

        p_miss = group_panel("Protein missing", width=2.95, height=2.95,
                             with_switch=True, switch_on=False, with_protein=False, title_above=True)
        p_miss.move_to([-4.65, -0.35, 0])
        g_miss = function_gauge(ValueTracker(0.24), width=0.46, height=2.0, color=TEAL, label="Low")
        g_miss.next_to(p_miss.box, RIGHT, buff=0.16)
        g_miss.label.next_to(g_miss.frame, UP, buff=0.12)
        tag_m = proc_tag("procedure").next_to(p_miss.box, DOWN, buff=0.22)

        p_ctrl = group_panel("Control group", width=2.95, height=2.95,
                             with_switch=True, switch_on=True, with_protein=True, title_above=True)
        p_ctrl.move_to([-0.35, -0.35, 0])
        g_ctrl = function_gauge(ValueTracker(0.84), width=0.46, height=2.0, color=TEAL, label="Normal")
        g_ctrl.next_to(p_ctrl.box, RIGHT, buff=0.16)
        g_ctrl.label.next_to(g_ctrl.frame, UP, buff=0.12)
        tag_c = proc_tag("procedure").next_to(p_ctrl.box, DOWN, buff=0.22)

        self.add(badge, p_miss, g_miss, tag_m, p_ctrl, g_ctrl, tag_c, stag)

        self.at("why must control")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("might harm the tissue")
        w_m = warning_mark(0.38).next_to(tag_m, RIGHT, buff=0.14)
        w_c = warning_mark(0.38).next_to(tag_c, RIGHT, buff=0.14)
        self.play(FadeIn(w_m, scale=1.2), FadeIn(w_c, scale=1.2), run_time=0.55)

        self.at("If control function drops too")
        alt_panel = group_panel("Possible effect", width=2.65, height=2.95,
                                with_switch=True, switch_on=True, with_protein=True,
                                n_protein=3, dashed=True, color=RED, title_above=True)
        alt_panel.move_to([3.95, -0.35, 0])
        alt_val = ValueTracker(0.84)
        g_alt = function_gauge(alt_val, width=0.46, height=2.0, color=TEAL, label="Low")
        g_alt.next_to(alt_panel.box, RIGHT, buff=0.16)
        g_alt.label.next_to(g_alt.frame, UP, buff=0.12)
        alt_note = T("procedure effect", size=22, color=RED).next_to(alt_panel.box, DOWN, buff=0.22)
        self.play(FadeIn(alt_panel), FadeIn(g_alt.frame), FadeIn(g_alt.bar), FadeIn(alt_note), run_time=0.55)
        self.play(alt_val.animate.set_value(0.24), FadeIn(g_alt.label), run_time=1.2, rate_func=smooth)
        self.finish()


# ==============================================================================
# SCENE 11: Graduate Limits (similar ages & housing; empty patient gauge)
# ==============================================================================
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")

        p_miss = group_panel("Protein missing", width=3.9, height=3.25,
                             with_switch=True, switch_on=False, with_protein=False)
        p_miss.move_to([-2.9, -0.3, 0])
        p_ctrl = group_panel("Control group", width=3.9, height=3.25,
                             with_switch=True, switch_on=True, with_protein=True)
        p_ctrl.move_to([2.9, -0.3, 0])
        self.add(badge, p_miss, p_ctrl, stag)

        self.at("similar ages")
        cl_l = clock_icon(0.28).next_to(p_miss, DOWN, buff=0.35).shift(LEFT * 1.15)
        cl_r = clock_icon(0.28).next_to(p_ctrl, DOWN, buff=0.35).shift(LEFT * 1.15)
        age_l = T("same age", size=22, color=TEXT).next_to(cl_l, DOWN, buff=0.1)
        age_r = T("same age", size=22, color=TEXT).next_to(cl_r, DOWN, buff=0.1)
        self.play(FadeIn(cl_l), FadeIn(cl_r), FadeIn(age_l), FadeIn(age_r), run_time=0.5)
        self.play(Rotate(cl_l.hand, angle=-PI / 2, about_point=cl_l[0].get_center()),
                  Rotate(cl_r.hand, angle=-PI / 2, about_point=cl_r[0].get_center()), run_time=0.6)

        self.at("living conditions")
        ho_l = housing_icon().next_to(p_miss, DOWN, buff=0.35).shift(RIGHT * 1.05)
        ho_r = housing_icon().next_to(p_ctrl, DOWN, buff=0.35).shift(RIGHT * 1.05)
        hc_l = T("same housing", size=22, color=TEXT).next_to(ho_l, DOWN, buff=0.1)
        hc_r = T("same housing", size=22, color=TEXT).next_to(ho_r, DOWN, buff=0.1)
        self.play(FadeIn(ho_l), FadeIn(ho_r), FadeIn(hc_l), FadeIn(hc_r), run_time=0.55)

        self.at("People can respond differently")
        self.play(FadeOut(p_miss), FadeOut(p_ctrl), FadeOut(cl_l), FadeOut(cl_r),
                  FadeOut(age_l), FadeOut(age_r), FadeOut(ho_l), FadeOut(ho_r),
                  FadeOut(hc_l), FadeOut(hc_r), run_time=0.55)

        # Patient patch with known Low TEAL bar + empty "After restoration?" gauge
        pat = tissue_patch(rows=3, cols=3, cell_w=0.62, cell_h=0.54, buff=0.09,
                           outline=TEXT, fill_opacity=0.11, changes=True, seed=7)
        pat.move_to([-3.85, -0.35, 0])
        pat_tag = T("Patient tissue", size=28, color=TEXT, weight=BOLD).next_to(pat, UP, buff=0.25)
        g_pat_low = function_gauge(ValueTracker(0.22), width=0.65, height=2.4, color=TEAL, label="Low")
        g_pat_low.next_to(pat, RIGHT, buff=0.45)
        g_pat_low.label.next_to(g_pat_low.frame, UP, buff=0.14)

        g_pat_unk = function_gauge(ValueTracker(0.0), width=0.72, height=2.4,
                                   empty=True, dashed=True, label="After\nrestoration?")
        g_pat_unk.next_to(g_pat_low, RIGHT, buff=0.75)
        g_pat_unk.label.next_to(g_pat_unk.frame, UP, buff=0.14)

        # Mouse restored bar beside it for honest comparison
        div = DashedVMobject(Line([1.25, -2.1, 0], [1.25, 1.5, 0], color=GREY, stroke_width=2),
                             num_dashes=16)
        div.layout_ok = True
        g_m_res = function_gauge(ValueTracker(0.62), width=0.72, height=2.4, color=TEAL,
                                 label="Mouse:\nrestored")
        g_m_res.move_to([3.35, g_pat_low.frame.get_center()[1], 0])
        g_m_res.label.next_to(g_m_res.frame, UP, buff=0.14)

        self.play(FadeIn(pat), FadeIn(pat_tag), FadeIn(g_pat_low),
                  FadeIn(g_pat_unk), FadeIn(div), FadeIn(g_m_res), run_time=0.65)

        self.at("confirmation in human studies")
        hl = SurroundingRectangle(g_pat_unk.frame, color=GOLD, stroke_width=4, buff=0.12)
        hl.layout_ok = True
        hum_lab = T("Human studies needed", size=26, color=GOLD, weight=BOLD).move_to([-0.8, -2.55, 0])
        self.play(Create(hl), FadeIn(hum_lab), run_time=0.65)
        self.play(Indicate(g_pat_unk.qmark, color=GOLD, scale_factor=1.25), run_time=0.9)
        self.finish()


# ==============================================================================
# SCENE 12: Graduate Enabled (3 small schematic objects, one per clause)
# ==============================================================================
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        # 1. Muscle weakness: receptor tile + abstract Y antibody
        rec = RoundedRectangle(corner_radius=0.1, width=1.45, height=0.52,
                               stroke_color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=0.14)
        ab_stem = Line([0, 0, 0], [0, 0.55, 0], color=AMBER, stroke_width=5)
        ab_l = Line([0, 0.55, 0], [-0.36, 0.96, 0], color=AMBER, stroke_width=5)
        ab_r = Line([0, 0.55, 0], [0.36, 0.96, 0], color=AMBER, stroke_width=5)
        ab = VGroup(ab_stem, ab_l, ab_r).next_to(rec, UP, buff=0.12)
        ab_tag = T("antibody", size=22, color=AMBER).next_to(ab, UP, buff=0.1)
        mw = VGroup(rec, ab, ab_tag).move_to([-4.05, 0.05, 0])
        lab_m = T("Muscle weakness", size=26, color=TEXT, weight=BOLD).next_to(mw, DOWN, buff=0.45)

        self.at("antibody")
        self.play(FadeIn(mw), FadeIn(lab_m), run_time=0.55)
        self.play(ab.animate.shift(DOWN * 0.12), run_time=0.55)

        # 2. Parkinson's disease: neural circuit node + ONE GOLD target marker
        pts = [np.array([-0.9, 0.4, 0]), np.array([0.0, 0.8, 0]),
               np.array([0.85, 0.25, 0]), np.array([0.0, -0.35, 0])]
        lines = VGroup(Line(pts[0], pts[1], color=TEXT, stroke_width=3),
                       Line(pts[1], pts[2], color=TEXT, stroke_width=3),
                       Line(pts[0], pts[3], color=TEXT, stroke_width=3),
                       Line(pts[3], pts[2], color=TEXT, stroke_width=3))
        nodes = VGroup(*[Circle(radius=0.18, color=VIOLET, stroke_width=3,
                                fill_color=VIOLET, fill_opacity=0.45).move_to(p) for p in pts])
        # One target marker on node 1
        t_ring = Circle(radius=0.34, color=GOLD, stroke_width=3.5).move_to(pts[1])
        t_cross = VGroup(
            Line(pts[1] + LEFT * 0.44, pts[1] + RIGHT * 0.44, color=GOLD, stroke_width=2.5),
            Line(pts[1] + DOWN * 0.44, pts[1] + UP * 0.44, color=GOLD, stroke_width=2.5),
        )
        pk = VGroup(lines, nodes, t_ring, t_cross).move_to([0.0, 0.08, 0])
        lab_p = T("Parkinson's disease", size=26, color=TEXT, weight=BOLD).next_to(pk, DOWN, buff=0.52)

        self.at("surgical target")
        self.play(FadeIn(pk), FadeIn(lab_p), run_time=0.55)
        self.play(Rotate(t_ring, angle=PI), run_time=0.7)

        # 3. Hearing loss: pair of cell tiles exchanging signal dots
        c1 = RoundedRectangle(corner_radius=0.12, width=0.85, height=1.1,
                              stroke_color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=0.12)
        c2 = c1.copy()
        c1.move_to([3.35, 0.1, 0])
        c2.move_to([4.95, 0.1, 0])
        lab_h = T("Hearing loss", size=26, color=TEXT, weight=BOLD).next_to(VGroup(c1, c2), DOWN, buff=0.48)

        self.at("hearing loss")
        self.play(FadeIn(c1), FadeIn(c2), FadeIn(lab_h), run_time=0.5)
        sd = Dot([3.88, 0.1, 0], radius=0.09, color=TEAL)
        self.add(sd)
        self.play(sd.animate.move_to([4.42, 0.1, 0]), run_time=0.9, rate_func=linear)
        self.finish()


# ==============================================================================
# SCENE 13: Close (fixed outcomes -> expand mini badge into full HopLadder)
# ==============================================================================
class S13Close(SpokenScene):
    def construct(self):
        # Right column: stacked fixed patient + two mouse outcomes (generous spacing, zero overlap)
        pat = tissue_patch(rows=2, cols=2, cell_w=0.44, cell_h=0.38, buff=0.06,
                           outline=TEXT, fill_opacity=0.10, changes=True, seed=7)
        pat.move_to([2.85, 1.95, 0])
        pat_t = T("Patient", size=22, color=TEXT, weight=BOLD).next_to(pat, UP, buff=0.12)
        g_p_low = function_gauge(ValueTracker(0.22), width=0.40, height=1.15, color=TEAL, label="Low")
        g_p_low.next_to(pat, RIGHT, buff=0.34)
        g_p_low.label.next_to(g_p_low.frame, UP, buff=0.08)
        g_p_unk = function_gauge(ValueTracker(0.0), width=0.44, height=1.15,
                                 empty=True, dashed=True, label="After?")
        g_p_unk.next_to(g_p_low.frame, RIGHT, buff=0.42)
        g_p_unk.label.next_to(g_p_unk.frame, UP, buff=0.08)

        m_miss = group_panel("Protein missing", width=2.85, height=1.35,
                             with_switch=False, with_protein=False, title_above=True)
        m_miss.move_to([3.1, -0.05, 0])
        g_mm = function_gauge(ValueTracker(0.22), width=0.40, height=1.15, color=TEAL, label="Low")
        g_mm.next_to(m_miss.box, RIGHT, buff=0.28)
        g_mm.label.next_to(g_mm.frame, UP, buff=0.08)

        m_res = group_panel("Protein restored", width=2.85, height=1.35,
                            with_switch=False, with_protein=True, title_above=True)
        m_res.move_to([3.1, -2.05, 0])
        g_mr = function_gauge(ValueTracker(0.62), width=0.40, height=1.15, color=TEAL, label="Partial")
        g_mr.next_to(m_res.box, RIGHT, buff=0.28)
        g_mr.label.next_to(g_mr.frame, UP, buff=0.08)

        summary = VGroup(pat, pat_t, g_p_low, g_p_unk, m_miss, g_mm, m_res, g_mr, scope_tag("schematic"))
        self.add(summary)

        # Full HopLadder at frame left (wider text_w so Graduate title stays >= 22 pt!)
        lad = HopLadder(
            [dict(level="Grade 7"), dict(level="High school"),
             dict(level="College"), dict(level="Graduate")],
            here=3, x=-5.65, y_bottom=-2.45, spacing=1.48, text_w=5.8, hex_h=0.68,
            level_size=22, title_size=24, note_size=22,
        )
        self.add(lad)

        # Reveal rung lines on exact single-word cues from TASK.md
        r0 = lad.fill(0, "Recreate a disease feature")
        self.play(FadeIn(r0), run_time=0.45)

        self.at("help")
        r1 = lad.fill(1, "Change something and compare")
        self.play(FadeIn(r1), run_time=0.45)

        self.at("discover")
        r2 = lad.fill(2, "Test whether function can recover")
        self.play(FadeIn(r2), run_time=0.45)

        self.at("causes")
        r3 = lad.fill(3, "Check controls and human relevance")
        self.play(FadeIn(r3), run_time=0.45)

        self.at("recreating")
        self.play(FadeOut(summary), run_time=0.6)
        self.finish()


# ==============================================================================
# SCENE 14: End Card (exact endLine from script.json, no construct override)
# ==============================================================================
class S14End(EndCard):
    LINE = "Animal models help us discover what causes disease by recreating some of its features."
