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
                spot = Circle(radius=0.14, stroke_color=GREY, stroke_width=1.4,
                              fill_color=BG, fill_opacity=0.88).move_to(pos)
                extras.add(spot)
            if (with_protein or protein_empty) and not (changes and (r == 1 and c == 0)):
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


def mouse_outline(scale=1.0, color=TEXT):
    """Simple geometric side-view white mouse outline (no shading, no person/hand)."""
    body = ArcBetweenPoints([-0.95, -0.35, 0], [0.85, -0.35, 0], angle=-1.75,
                            color=color, stroke_width=4.0)
    belly = Line([-0.95, -0.35, 0], [0.85, -0.35, 0], color=color, stroke_width=4.0)
    snout = VMobject(color=color, stroke_width=4.0)
    snout.set_points_as_corners([
        [0.85, -0.35, 0], [1.18, -0.26, 0], [0.82, 0.05, 0],
    ])
    ear = Arc(radius=0.22, start_angle=-0.2, angle=PI * 1.15, color=color, stroke_width=3.6)
    ear.move_to([0.46, 0.30, 0])
    eye = Dot([0.82, -0.10, 0], radius=0.055, color=color)
    tail = CubicBezier(
        [-0.95, -0.25, 0],
        [-1.38, -0.15, 0],
        [-1.45, 0.42, 0],
        [-1.78, 0.25, 0],
        color=color, stroke_width=3.5,
    )
    tail.set_cap_style(CapStyleType.ROUND)
    leg_b = Line([-0.48, -0.35, 0], [-0.56, -0.50, 0], color=color, stroke_width=3.6)
    leg_f = Line([0.36, -0.35, 0], [0.42, -0.50, 0], color=color, stroke_width=3.6)
    g = VGroup(body, belly, snout, ear, eye, tail, leg_b, leg_f)
    g.scale(scale)
    for m in g:
        m.layout_ok = True
    return g


def illustrative_tag(pos=(6.25, 3.18, 0)):
    """Small muted white corner tag for illustrative data plots."""
    t = T("Illustrative example", size=22, color=TEXT)
    t.set_opacity(0.68)
    t.move_to(pos, aligned_edge=RIGHT)
    t.layout_ok = True
    return t


def dot_offsets(n=10, seed=7, mean=0.24, spread=0.075, jitter=0.34, min_v=0.06, max_v=0.96):
    """Deterministic (dx, dy_norm) pairs centered exactly on `mean`."""
    rng = np.random.default_rng(seed)
    xs = rng.uniform(-jitter, jitter, size=n)
    ys = rng.normal(mean, spread, size=n)
    ys = np.clip(ys, min_v, max_v)
    # Re-center so the horizontal white average line matches the exact cluster mean
    ys = ys - (np.mean(ys) - mean)
    ys = np.clip(ys, min_v, 1.10)
    return list(zip(xs, ys))


def build_dot_cluster(x_center, y0, y1, offsets, color=TEAL, dot_r=0.09, avg_w=0.95):
    """Hollow-ringed TEAL circular dots + ONE thick horizontal white average line (no bar/whiskers)."""
    def val_y(v):
        return y0 + v * (y1 - y0)

    dots = VGroup()
    vals = [dy for _, dy in offsets]
    for dx, dy in offsets:
        d = Circle(radius=dot_r, stroke_color=color, stroke_width=2.8,
                   fill_color=BG, fill_opacity=0.88)
        d.move_to([x_center + dx, val_y(dy), 0])
        d.layout_ok = True
        dots.add(d)
    mean_v = float(np.mean(vals))
    avg_line = Line([x_center - avg_w / 2, val_y(mean_v), 0],
                    [x_center + avg_w / 2, val_y(mean_v), 0],
                    color=TEXT, stroke_width=6.0)
    avg_line.set_cap_style(CapStyleType.ROUND)
    avg_line.layout_ok = True
    grp = VGroup(dots, avg_line)
    grp.dots = dots
    grp.avg_line = avg_line
    grp.mean_v = mean_v
    return grp


def col_label_block(title, status, x, y, title_size=24, status_size=22, buff=0.08):
    """Phone-readable white group label with crisp VIOLET gene ON/OFF line directly beneath."""
    t = T(title, size=title_size, color=TEXT, weight=BOLD)
    s = T(status, size=status_size, color=VIOLET, weight=BOLD)
    t.move_to([x, y, 0])
    s.next_to(t, DOWN, buff=buff)
    g = VGroup(t, s)
    g.title = t
    g.status = s
    return g


def dot_plot_axes(x_l=-4.2, x_r=5.4, y0=-2.05, y1=1.45, y_top=1.95,
                  ref_label="Control avg", y_label="Tissue function", label_size=24):
    """Clean white 0-to-1 plot frame with exactly TWO numeric ticks: '0' and '1'."""
    y_spine = Line([x_l, y0, 0], [x_l, y_top, 0], color=TEXT, stroke_width=3.2)
    x_spine = Line([x_l, y0, 0], [x_r, y0, 0], color=TEXT, stroke_width=3.2)
    y_spine.layout_ok = True
    x_spine.layout_ok = True

    t0_mark = Line([x_l - 0.14, y0, 0], [x_l, y0, 0], color=TEXT, stroke_width=3.0)
    t1_mark = Line([x_l - 0.14, y1, 0], [x_l, y1, 0], color=TEXT, stroke_width=3.0)
    t0_mark.layout_ok = True
    t1_mark.layout_ok = True

    t0_lab = T("0", size=24, color=TEXT, weight=BOLD).next_to(t0_mark, LEFT, buff=0.14)
    t1_lab = T("1", size=24, color=TEXT, weight=BOLD).next_to(t1_mark, LEFT, buff=0.14)

    ref_line = DashedVMobject(
        Line([x_l, y1, 0], [x_r, y1, 0], color=TEXT, stroke_width=2.2),
        num_dashes=34,
    )
    ref_line.set_opacity(0.65)
    ref_line.layout_ok = True

    ref_lab = None
    if ref_label:
        ref_lab = T(ref_label, size=22, color=TEXT)
        ref_lab.set_opacity(0.88)
        ref_lab.move_to([x_r, y1 + 0.56, 0], aligned_edge=RIGHT)

    y_lab = T(y_label, size=label_size, color=TEXT, weight=BOLD).rotate(PI / 2)
    y_lab.move_to([x_l - 0.92, (y0 + y1) / 2, 0])
    up_arr = Arrow([x_l - 0.92, y_lab.get_top()[1] + 0.12, 0],
                   [x_l - 0.92, y_lab.get_top()[1] + 0.62, 0],
                   color=TEXT, stroke_width=3.4, buff=0.0, max_tip_length_to_length_ratio=0.35)
    up_arr.layout_ok = True

    g = VGroup(y_spine, x_spine, t0_mark, t1_mark, t0_lab, t1_lab, ref_line, y_lab, up_arr)
    if ref_lab is not None:
        g.add(ref_lab)
    g.x_l, g.x_r, g.y0, g.y1, g.y_top = x_l, x_r, y0, y1, y_top
    g.t0_mark, g.t1_mark = t0_mark, t1_mark
    g.t0_lab, g.t1_lab = t0_lab, t1_lab
    g.ref_line, g.ref_lab = ref_line, ref_lab
    g.y_lab, g.up_arr = y_lab, up_arr
    return g


def mini_group_card(width=2.85, height=1.22, switch_on=True, with_protein=True, n_protein=3):
    """Compact group card (VIOLET gene switch + AMBER protein slots; no animals, no n-labels)."""
    box = RoundedRectangle(corner_radius=0.14, width=width, height=height,
                           stroke_color=TEXT, stroke_width=2.4,
                           fill_color=BG, fill_opacity=0.6)
    box.layout_ok = True
    sw = toggle_switch(on=switch_on, width=0.86, height=0.38)
    sw.move_to([box.get_center()[0] - width * 0.24, box.get_center()[1] + 0.06, 0])
    prots = protein_blocks(n=n_protein, size=0.26, buff=0.09, empty=not with_protein)
    prots.move_to([box.get_center()[0] + width * 0.22, box.get_center()[1] + 0.08, 0])
    g = VGroup(box, sw, prots)
    g.box, g.sw, g.prots = box, sw, prots
    return g


def pill_tag(text="procedure", stroke_color=TEXT, text_color=TEXT, fill_opacity=0.14, size=22):
    """Crisp white pill tag (can be outlined in RED for Graduate warning)."""
    lab = T(text, size=size, color=text_color, weight=BOLD)
    w = lab.width + 0.34
    h = lab.height + 0.18
    rect = RoundedRectangle(corner_radius=h / 2, width=w, height=h,
                            stroke_color=stroke_color, stroke_width=2.6,
                            fill_color=BG, fill_opacity=0.85)
    g = VGroup(rect, lab.move_to(rect))
    g.box, g.label = rect, lab
    return g


# Shared 3-column dot plot parameters (S06 end, S07, S08, S09)
DOTPLOT_X_L = -4.2
DOTPLOT_X_R = 5.5
DOTPLOT_Y0 = -2.05
DOTPLOT_Y1 = 1.45
COL3_X_STILL = -2.25
COL3_X_RES = 1.15
COL3_X_CTRL = 4.25
OFFSETS_STILL = dot_offsets(10, seed=11, mean=0.24, spread=0.065, jitter=0.36, min_v=0.10, max_v=0.40)
OFFSETS_RES_LOW = dot_offsets(10, seed=23, mean=0.24, spread=0.065, jitter=0.36, min_v=0.10, max_v=0.40)
OFFSETS_CTRL = dot_offsets(10, seed=37, mean=1.00, spread=0.050, jitter=0.30, min_v=0.90, max_v=1.06)
# FIX 1: the SAME 10 'Protein missing' mice are divided: 5 stay, 5 become 'Protein restored'.
_srt = sorted(range(10), key=lambda i: OFFSETS_STILL[i][1])
IDX_STAY, IDX_MOVE = sorted(_srt[0::2]), sorted(_srt[1::2])
def _recentre(idx, mean=0.24):
    sub = [OFFSETS_STILL[i] for i in idx]
    sh = mean - float(np.mean([v for _, v in sub]))
    return [(dx, v + sh) for dx, v in sub]
OFFSETS_STAY = _recentre(IDX_STAY)
OFFSETS_MOVE = _recentre(IDX_MOVE)
RESTORED_LIFT = 0.44  # 0.24 -> 0.68 (clearly above low, clearly below 1.0)


def build_col_dotplot_3(restored_lifted=False, with_proc_tags=False, show_illustrative=True):
    """Exact 3-column 0-to-1 dot plot shared pixel-for-pixel across S06/S07/S08/S09."""
    axes = dot_plot_axes(x_l=DOTPLOT_X_L, x_r=DOTPLOT_X_R, y0=DOTPLOT_Y0, y1=DOTPLOT_Y1,
                         y_top=1.95, ref_label="Control avg", y_label="Tissue function")

    val_y = lambda v: DOTPLOT_Y0 + v * (DOTPLOT_Y1 - DOTPLOT_Y0)
    before_y = val_y(0.24)
    before_line = DashedVMobject(
        Line([COL3_X_STILL - 0.85, before_y, 0], [COL3_X_RES + 0.85, before_y, 0],
             color=TEXT, stroke_width=2.2),
        num_dashes=24,
    )
    before_line.set_opacity(0.68)
    before_line.layout_ok = True
    before_lab = T("Before restoration", size=22, color=TEXT)
    before_lab.set_opacity(0.85)
    before_lab.move_to([COL3_X_RES + 1.0, before_y, 0], aligned_edge=LEFT)

    c_still = build_dot_cluster(COL3_X_STILL, DOTPLOT_Y0, DOTPLOT_Y1, OFFSETS_STAY,
                                color=TEAL, dot_r=0.09, avg_w=1.05)
    res_offsets = [(dx, dy + (RESTORED_LIFT if restored_lifted else 0.0)) for dx, dy in OFFSETS_MOVE]
    c_res = build_dot_cluster(COL3_X_RES, DOTPLOT_Y0, DOTPLOT_Y1, res_offsets,
                              color=TEAL, dot_r=0.09, avg_w=1.05)
    c_ctrl = build_dot_cluster(COL3_X_CTRL, DOTPLOT_Y0, DOTPLOT_Y1, OFFSETS_CTRL,
                               color=TEAL, dot_r=0.085, avg_w=0.90)

    lab_still = col_label_block("Protein\nstill missing", "gene OFF", COL3_X_STILL, -2.52, title_size=22, status_size=22, buff=0.14)
    lab_res = col_label_block("Protein\nrestored", "gene ON", COL3_X_RES, -2.52, title_size=22, status_size=22, buff=0.14)
    lab_ctrl = col_label_block("Control\ngroup", "gene ON", COL3_X_CTRL, -2.52, title_size=22, status_size=22, buff=0.14)

    grp = VGroup(axes, before_line, before_lab, c_still, c_res, c_ctrl, lab_still, lab_res, lab_ctrl)
    d = dict(
        axes=axes, before_line=before_line, before_lab=before_lab,
        c_still=c_still, c_res=c_res, c_ctrl=c_ctrl,
        lab_still=lab_still, lab_res=lab_res, lab_ctrl=lab_ctrl,
    )
    if show_illustrative:
        itag = illustrative_tag()
        grp.add(itag)
        d["itag"] = itag
    if with_proc_tags:
        p_l = pill_tag("procedure", size=22).move_to([COL3_X_STILL, 2.08, 0])
        p_r = pill_tag("procedure", size=22).move_to([COL3_X_RES, 2.08, 0])
        grp.add(p_l, p_r)
        d["proc_l"], d["proc_r"] = p_l, p_r
    return grp, d


def build_limits_summary(show_illustrative=True):
    """Calm 2-column summary matching s11_grad_limits (also reused static in s13_close)."""
    # Left half: Patient tissue + Low TEAL schematic bar + empty 'After restoration?' box
    pat_head = T("Patient tissue", size=28, color=TEXT, weight=BOLD).move_to([-3.6, 1.75, 0])
    pat = tissue_patch(rows=3, cols=4, cell_w=0.40, cell_h=0.35, buff=0.05,
                       outline=TEXT, fill_opacity=0.11, changes=True, seed=7)
    pat.move_to([-4.92, -0.35, 0])
    g_pat_low = function_gauge(ValueTracker(0.22), width=0.48, height=1.85, color=TEAL, label="Low")
    g_pat_low.move_to([-3.38, -0.35, 0])
    g_pat_low.label.next_to(g_pat_low.frame, UP, buff=0.12)
    pat_stag = T("schematic", size=22, color=GREY).next_to(g_pat_low.frame, DOWN, buff=0.14)

    unk_box = RoundedRectangle(corner_radius=0.10, width=1.18, height=1.85,
                               stroke_color=TEXT, stroke_width=2.8,
                               fill_color=BG, fill_opacity=0.55)
    unk_box.move_to([-1.85, -0.35, 0])
    unk_box.layout_ok = True
    unk_q = T("?", size=46, color=TEXT, weight=BOLD).move_to(unk_box)
    unk_lab = T("After\nrestoration?", size=22, color=TEXT).next_to(unk_box, UP, buff=0.10)
    unk_grp = VGroup(unk_box, unk_q, unk_lab)

    # Right half: Mouse findings compact 0-to-1 dot-and-bar summary (2 columns only!)
    m_head = T("Mouse findings", size=28, color=TEXT, weight=BOLD).move_to([3.35, 1.75, 0])
    mx_l, mx_r, my0, my1 = 1.45, 5.65, -1.65, 0.85
    m_y = lambda v: my0 + v * (my1 - my0)
    m_yspine = Line([mx_l, my0, 0], [mx_l, my1 + 0.28, 0], color=TEXT, stroke_width=2.8)
    m_xspine = Line([mx_l, my0, 0], [mx_r, my0, 0], color=TEXT, stroke_width=2.8)
    m_t0 = Line([mx_l - 0.12, my0, 0], [mx_l, my0, 0], color=TEXT, stroke_width=2.6)
    m_t1 = Line([mx_l - 0.12, my1, 0], [mx_l, my1, 0], color=TEXT, stroke_width=2.6)
    m_t0l = T("0", size=22, color=TEXT, weight=BOLD).next_to(m_t0, LEFT, buff=0.12)
    m_t1l = T("1", size=22, color=TEXT, weight=BOLD).next_to(m_t1, LEFT, buff=0.12)
    m_ref = DashedVMobject(Line([mx_l, my1, 0], [mx_r, my1, 0], color=TEXT, stroke_width=2.0), num_dashes=20)
    m_ref.set_opacity(0.65)
    m_refl = T("Control avg", size=22, color=TEXT).set_opacity(0.85)
    m_refl.move_to([mx_r, my1 + 0.22, 0], aligned_edge=RIGHT)
    for m in (m_yspine, m_xspine, m_t0, m_t1, m_ref):
        m.layout_ok = True

    x_mm, x_mr = 2.55, 4.55
    mm_bar = Rectangle(width=0.95, height=m_y(0.24) - my0, stroke_width=0,
                       fill_color=TEAL, fill_opacity=0.22)
    mm_bar.move_to([x_mm, my0 + (m_y(0.24) - my0) / 2, 0])
    mm_bar.layout_ok = True
    mr_bar = Rectangle(width=0.95, height=m_y(0.68) - my0, stroke_width=0,
                       fill_color=TEAL, fill_opacity=0.22)
    mr_bar.move_to([x_mr, my0 + (m_y(0.68) - my0) / 2, 0])
    mr_bar.layout_ok = True

    mm_dots = build_dot_cluster(x_mm, my0, my1, OFFSETS_STILL, color=TEAL, dot_r=0.075, avg_w=0.88)
    mr_offsets = [(dx, dy + RESTORED_LIFT) for dx, dy in OFFSETS_RES_LOW]
    mr_dots = build_dot_cluster(x_mr, my0, my1, mr_offsets, color=TEAL, dot_r=0.075, avg_w=0.88)

    mm_prots = protein_blocks(n=3, size=0.18, buff=0.06, empty=True).move_to([x_mm, -2.02, 0])
    mr_prots = protein_blocks(n=3, size=0.18, buff=0.06, empty=False).move_to([x_mr, -2.02, 0])
    mm_lab = T("Protein\nmissing", size=22, color=TEXT, weight=BOLD).next_to(mm_prots, DOWN, buff=0.12)
    mr_lab = T("Protein\nrestored", size=22, color=TEXT, weight=BOLD).next_to(mr_prots, DOWN, buff=0.12)

    mouse_grp = VGroup(
        m_head, m_yspine, m_xspine, m_t0, m_t1, m_t0l, m_t1l, m_ref, m_refl,
        mm_bar, mr_bar, mm_dots, mr_dots, mm_prots, mr_prots, mm_lab, mr_lab,
    )
    all_grp = VGroup(pat_head, pat, g_pat_low, pat_stag, unk_grp, mouse_grp)
    d = dict(
        pat_head=pat_head, pat=pat, g_pat_low=g_pat_low, pat_stag=pat_stag,
        unk_grp=unk_grp, unk_box=unk_box, unk_q=unk_q,
        mouse_grp=mouse_grp, mr_dots=mr_dots, mm_dots=mm_dots,
    )
    if show_illustrative:
        itag = illustrative_tag()
        all_grp.add(itag)
        d["itag"] = itag
    return all_grp, d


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
        rng = np.random.default_rng(7)
        cell_0_pos = patch.cells[0].get_center()
        spot_pos = patch.cells[4].get_center()
        gap_pos = patch.cells[6].get_center()
        spot = Circle(radius=0.14, stroke_color=GREY, stroke_width=1.4,
                      fill_color=BG, fill_opacity=0.88).move_to(spot_pos)
        gap = DashedVMobject(
            RoundedRectangle(corner_radius=0.08, width=0.95, height=0.80,
                             stroke_color=TEXT, stroke_width=2),
            num_dashes=10,
        ).move_to(gap_pos)
        gap.layout_ok = True
        self.play(
            patch.cells[0].animate.stretch(0.78, 1).rotate(0.18 + rng.uniform(-0.04, 0.04)),
            patch.cells[9].animate.stretch(1.12, 0).rotate(-0.14),
            FadeIn(spot, scale=0.6),
            FadeOut(patch.cells[6]),
            FadeIn(gap),
            run_time=0.8,
        )
        patch.extras.add(spot)
        patch.cells.submobjects[6] = gap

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
# SCENE 02: Grade 7 Model (patient left, living mouse + animal tissue panel)
# ==============================================================================
class S02G7Model(SpokenScene):
    def construct(self):
        badge = level_badge(0)

        # Left third: Patient tissue patch (4x3 matching S00) + low TEAL bar
        pat = tissue_patch(rows=3, cols=4, cell_w=0.38, cell_h=0.34, buff=0.05,
                           outline=TEXT, fill_opacity=0.10, changes=True, seed=7)
        pat.move_to([-5.08, -0.35, 0])
        pat_tag = T("Patient tissue", size=24, color=TEXT, weight=BOLD).next_to(pat, UP, buff=0.22)
        pat_gauge = function_gauge(ValueTracker(0.22), width=0.40, height=1.45, color=TEAL, label="Low")
        pat_gauge.move_to([-3.35, -0.35, 0])
        pat_gauge.label.next_to(pat_gauge.frame, UP, buff=0.12)
        pat_stag = T("schematic", size=22, color=GREY).next_to(pat_gauge.frame, DOWN, buff=0.22).shift(LEFT * 0.24)

        # Three small GOLD '?' marks in the open gap between Patient tissue and its bar
        gx_mid = (pat.get_right()[0] + pat_gauge.frame.get_left()[0]) / 2
        q_marks = VGroup(*[
            T("?", size=24, color=GOLD, weight=BOLD).move_to([gx_mid, pat.get_center()[1] + dy, 0])
            for dy in (0.38, 0.0, -0.38)
        ])

        self.add(badge, pat, pat_tag, pat_gauge, pat_stag, q_marks)

        # Centre & right thirds: crisp dark-backed panel with Animal tissue on right side
        panel = RoundedRectangle(corner_radius=0.2, width=8.75, height=4.25,
                                 stroke_color=TEXT, stroke_width=2.4,
                                 fill_color=BG, fill_opacity=0.72)
        panel.move_to([1.95, -0.35, 0])
        panel.layout_ok = True

        ani = tissue_patch(rows=3, cols=4, cell_w=0.44, cell_h=0.39, buff=0.06,
                           outline=TEXT, fill_opacity=0.12, changes=False)
        ani.move_to([2.65, -0.35, 0])
        gap_pos = ani.cells[6].get_center()
        ani_gap = DashedVMobject(
            RoundedRectangle(corner_radius=0.07, width=0.44, height=0.39,
                             stroke_color=TEXT, stroke_width=2.2),
            num_dashes=8,
        ).move_to(gap_pos)
        ani_gap.layout_ok = True
        ani.cells[6].become(ani_gap)
        ani_tag = T("Animal tissue", size=26, color=TEXT, weight=BOLD).next_to(ani, UP, buff=0.26)

        self.at("With animal models of disease")
        self.play(FadeIn(panel), FadeIn(ani), FadeIn(ani_tag), run_time=0.7)

        # Identical dashed TEAL squares outlining matching sub-region (cell 6) + subtle dotted white bridge
        self.at("recreate one feature")
        sq_p = DashedVMobject(
            Square(side_length=0.58, stroke_color=TEAL, stroke_width=3.2),
            num_dashes=12,
        ).move_to(pat.cells[6].get_center())
        sq_a = DashedVMobject(
            Square(side_length=0.58, stroke_color=TEAL, stroke_width=3.2),
            num_dashes=12,
        ).move_to(ani.cells[6].get_center())
        sq_p.layout_ok = True
        sq_a.layout_ok = True

        # Route bridge cleanly underneath so it never crosses mouse outline or labels
        bridge_path = VMobject()
        bridge_path.set_points_as_corners([
            [sq_p.get_center()[0], sq_p.get_bottom()[1] - 0.04, 0],
            [sq_p.get_center()[0], -1.92, 0],
            [sq_a.get_center()[0], -1.92, 0],
            [sq_a.get_center()[0], sq_a.get_bottom()[1] - 0.04, 0],
        ])
        bridge = DashedVMobject(bridge_path, num_dashes=36)
        bridge.set_stroke(color=TEXT, width=2.4, opacity=0.65)
        bridge.layout_ok = True
        self.play(Create(sq_p), Create(sq_a), Create(bridge), run_time=0.85)

        # Large simple white side-view mouse outline in centre third + zoom line to Animal tissue
        self.at("in a living animal")
        m_out = mouse_outline(scale=0.82, color=TEXT).move_to([-0.52, -0.25, 0])
        m_lab = T("mouse", size=28, color=TEXT, weight=BOLD).next_to(m_out, DOWN, buff=0.22)
        z_line = Line(m_out.get_right() + RIGHT * 0.14 + UP * 0.05,
                      ani.get_left() + LEFT * 0.14 + UP * 0.05,
                      color=TEXT, stroke_width=2.6)
        z_line.layout_ok = True
        self.play(FadeIn(m_out), FadeIn(m_lab), Create(z_line), run_time=0.7)

        # Second small cluster of geometric cells beside Animal tissue + white signal dots
        self.at("where the body's parts work together")
        nb = tissue_patch(rows=2, cols=2, cell_w=0.38, cell_h=0.34, buff=0.05,
                          outline=TEXT, fill_opacity=0.10)
        nb.move_to([5.32, -0.35, 0])
        self.play(FadeIn(nb), run_time=0.5)

        sig_t = ValueTracker(0.0)
        sx0 = ani.get_right()[0] + 0.12
        sx1 = nb.get_left()[0] - 0.12
        sy = ani.get_center()[1]

        def sig_dot(dir_right, offset):
            return always_redraw(lambda: Dot(
                point=[
                    (sx0 + (sx1 - sx0) * ((sig_t.get_value() + offset) % 1.0))
                    if dir_right
                    else (sx1 - (sx1 - sx0) * ((sig_t.get_value() + offset) % 1.0)),
                    sy + (0.18 if dir_right else -0.18),
                    0,
                ],
                radius=0.075,
                color=TEXT,
            ))

        dots = VGroup(sig_dot(True, 0.0), sig_dot(True, 0.5), sig_dot(False, 0.25), sig_dot(False, 0.75))
        self.add(dots)
        self.play(sig_t.animate.set_value(2.0), run_time=2.4, rate_func=linear)

        # Gently dim the question marks over Patient tissue while keeping mouse + Animal panel bright
        self.at("can't test")
        self.play(q_marks.animate.set_opacity(0.22), run_time=0.75)
        self.play(sig_t.animate.set_value(3.5), run_time=1.8, rate_func=linear)
        self.finish()


# ==============================================================================
# SCENE 03: High School Change (Hex hops G7 -> HS; gene strip; switch flips OFF)
# ==============================================================================
class S03HsChange(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # Starts on Grade 7 so hop is visible

        pat = tissue_patch(rows=3, cols=4, cell_w=0.38, cell_h=0.34, buff=0.05,
                           outline=TEXT, fill_opacity=0.10, changes=True, seed=7)
        pat.move_to([-5.05, -0.35, 0])
        pat_tag = T("Patient tissue", size=24, color=TEXT, weight=BOLD).next_to(pat, UP, buff=0.22)
        pat_gauge = function_gauge(ValueTracker(0.22), width=0.40, height=1.45, color=TEAL, label="Low")
        pat_gauge.move_to([-3.45, -0.35, 0])
        pat_gauge.label.next_to(pat_gauge.frame, UP, buff=0.12)
        pat_stag = T("schematic", size=22, color=GREY).next_to(pat_gauge.frame, DOWN, buff=0.22).shift(LEFT * 0.24)

        mouse = tissue_patch(rows=3, cols=4, cell_w=0.58, cell_h=0.50, buff=0.08,
                             outline=TEXT, fill_opacity=0.12)
        mouse.move_to([0.95, -0.35, 0])
        m_tag = T("Mouse group", size=28, color=TEXT, weight=BOLD).next_to(mouse, UP, buff=0.28)

        self.add(badge, pat, pat_tag, pat_gauge, pat_stag, mouse, m_tag)

        self.at("To recreate")
        hop_badge(self, badge, 1, run_time=0.6)

        self.at("alter a gene")
        g_strip = gene_strip(width=1.85, height=0.52, label="gene")
        g_strip.next_to(mouse, RIGHT, buff=0.45)
        self.play(FadeIn(g_strip, shift=LEFT * 0.12), run_time=0.55)

        self.at("instructions")
        inst_lab = T("instructions", size=24, color=VIOLET).next_to(g_strip, DOWN, buff=0.2)
        self.play(FadeIn(inst_lab), Indicate(g_strip, color=VIOLET, scale_factor=1.08), run_time=0.85)

        self.at("patients lack a protein")
        empty_slots = VGroup()
        for i, cell in enumerate(pat.cells):
            if i in (4, 6):
                # Skip darker-spot cell (4) and dashed missing-cell gap (6)
                continue
            slot = RoundedRectangle(corner_radius=0.04, width=0.22, height=0.16,
                                    stroke_color=AMBER, stroke_width=2.2,
                                    fill_color=BG, fill_opacity=0.0).move_to(cell.get_center())
            empty_slots.add(slot)
        no_prot_lab = T("protein missing", size=22, color=AMBER).next_to(pat, DOWN, buff=0.22)
        self.play(FadeIn(empty_slots, lag_ratio=0.04), FadeIn(no_prot_lab), FadeOut(inst_lab), run_time=0.75)
        pat.add(empty_slots)

        self.at("works poorly")
        self.play(Indicate(pat_gauge.frame, color=TEAL, scale_factor=1.08), run_time=0.85)

        # Smoothly zoom into Mouse group patch (filling centre and right thirds)
        self.at("In mice")
        self.play(FadeOut(mouse), FadeOut(m_tag), FadeOut(g_strip), run_time=0.4)

        mech_box = RoundedRectangle(corner_radius=0.2, width=7.9, height=3.8,
                                    stroke_color=TEXT, stroke_width=2.4,
                                    fill_color=BG, fill_opacity=0.45).move_to([1.65, -0.25, 0])
        mech_title = T("Mouse group", size=28, color=TEXT, weight=BOLD).next_to(
            mech_box, UP, buff=0.22
        )
        gene_z = gene_strip(width=2.0, height=0.62, label="gene").move_to([-0.85, 0.25, 0])
        sw_on = toggle_switch(on=True, width=1.25, height=0.52).next_to(gene_z, DOWN, buff=0.55)
        arrow_make = Arrow([0.3, 0.25, 0], [2.75, 0.25, 0], color=AMBER, stroke_width=5, buff=0.1)
        arrow_lab = T("cells make protein", size=24, color=AMBER).next_to(arrow_make, UP, buff=0.16)
        prots = protein_blocks(n=4, size=0.46, buff=0.16).move_to([4.15, 0.25, 0])
        prot_lab = T("protein", size=24, color=AMBER, weight=BOLD).next_to(prots, DOWN, buff=0.2)

        mech = VGroup(mech_box, mech_title, gene_z, sw_on, arrow_make, arrow_lab, prots, prot_lab)
        self.play(FadeIn(mech, scale=1.05), run_time=0.6)

        self.at("switch off")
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
        # Existing AMBER blocks stay visible; no mouse readout yet.
        self.finish()


# ==============================================================================
# SCENE 04: High School Compare (blocks fade; 2 cards upper; empty plot lower)
# ==============================================================================
class S04HsCompare(SpokenScene):
    def construct(self):
        badge = level_badge(1)

        # Carry zoomed-in Mouse group schematic from end of S03
        mech_box = RoundedRectangle(corner_radius=0.2, width=7.9, height=3.8,
                                    stroke_color=TEXT, stroke_width=2.4,
                                    fill_color=BG, fill_opacity=0.45).move_to([1.65, -0.25, 0])
        mech_title = T("Mouse group", size=28, color=TEXT, weight=BOLD).next_to(
            mech_box, UP, buff=0.22
        )
        gene_z = gene_strip(width=2.0, height=0.62, label="gene").move_to([-0.85, 0.25, 0])
        sw_off = toggle_switch(on=False, width=1.25, height=0.52).next_to(gene_z, DOWN, buff=0.55)
        arrow_make = Arrow([0.3, 0.25, 0], [2.75, 0.25, 0], color=AMBER, stroke_width=5, buff=0.1)
        arrow_make.set_opacity(0.18)
        arrow_make.tip.set_opacity(0.18)
        arrow_lab = T("cells make protein", size=24, color=AMBER).next_to(arrow_make, UP, buff=0.16)
        arrow_lab.set_opacity(0.28)
        prots = protein_blocks(n=4, size=0.46, buff=0.16).move_to([4.15, 0.25, 0])
        prot_lab = T("protein", size=24, color=AMBER, weight=BOLD).next_to(prots, DOWN, buff=0.2)
        mech = VGroup(mech_box, mech_title, gene_z, sw_off, arrow_make, arrow_lab, prots, prot_lab)

        self.add(badge, mech)

        self.at("stops the mice")
        for blk in reversed(prots):
            self.play(blk.animate.set_fill(opacity=0.0), run_time=0.5)

        # Columns aligned with S06 2-column plot positions
        x_miss, x_ctrl = -1.35, 2.55
        y_card = 1.02

        card_m = mini_group_card(width=2.9, height=1.28, switch_on=False, with_protein=False)
        card_m.move_to([x_miss, y_card, 0])
        lab_m = T("Protein missing", size=26, color=TEXT, weight=BOLD).next_to(card_m, UP, buff=0.2)

        self.at("so researchers can test")
        self.play(FadeOut(mech, scale=0.72), run_time=0.45, rate_func=smooth)
        self.play(FadeIn(card_m), FadeIn(lab_m), run_time=0.45, rate_func=smooth)

        card_c = mini_group_card(width=2.9, height=1.28, switch_on=True, with_protein=True)
        card_c.move_to([x_ctrl, y_card, 0])
        lab_c = T("Control group", size=26, color=TEXT, weight=BOLD).next_to(card_c, UP, buff=0.2)
        tag_m = pill_tag("procedure", size=22).next_to(card_m, DOWN, buff=0.18)
        tag_c = pill_tag("procedure", size=22).next_to(card_c, DOWN, buff=0.18)

        self.at("Other mice go through the same procedure")
        self.play(FadeIn(card_c), FadeIn(lab_c), FadeIn(tag_m), FadeIn(tag_c), run_time=0.65)

        # Lower half: empty publication-style plot frame matching S06, frosted '?' cover
        self.at("Both groups get the same test")
        px_l, px_r, py0, py1 = DOTPLOT_X_L, DOTPLOT_X_R, -2.95, -0.55
        y_spine = Line([px_l, py0, 0], [px_l, py1 + 0.15, 0], color=TEXT, stroke_width=3.2)
        x_spine = Line([px_l, py0, 0], [px_r, py0, 0], color=TEXT, stroke_width=3.2)
        y_lab = T("Tissue function", size=24, color=TEXT, weight=BOLD).rotate(PI / 2)
        y_lab.move_to([px_l - 0.65, (py0 + py1) / 2, 0])
        tick_m = Line([x_miss, py0 - 0.10, 0], [x_miss, py0, 0], color=TEXT, stroke_width=2.8)
        tick_c = Line([x_ctrl, py0 - 0.10, 0], [x_ctrl, py0, 0], color=TEXT, stroke_width=2.8)
        for m in (y_spine, x_spine, tick_m, tick_c):
            m.layout_ok = True
        frost = RoundedRectangle(corner_radius=0.12, width=(px_r - px_l) - 0.2, height=(py1 - py0) - 0.1,
                                 stroke_color=GREY, stroke_width=1.8,
                                 fill_color=GREY, fill_opacity=0.26)
        frost.move_to([(px_l + px_r) / 2 + 0.05, (py0 + py1) / 2 + 0.05, 0])
        frost.layout_ok = True
        q_band = T("?", size=56, color=TEXT, weight=BOLD).move_to(frost)
        plot_empty = VGroup(y_spine, x_spine, y_lab, tick_m, tick_c, frost, q_band)
        self.play(FadeIn(plot_empty, shift=UP * 0.22), run_time=0.65)

        # Thin marker line sweeps once under both cards to show identical measurement
        sweep_y = tag_m.get_bottom()[1] - 0.18
        sweep = Line([card_m.get_left()[0], sweep_y, 0], [card_m.get_left()[0] + 0.01, sweep_y, 0],
                     color=TEAL, stroke_width=4.0)
        sweep.layout_ok = True
        self.add(sweep)
        self.play(
            sweep.animate.put_start_and_end_on([card_m.get_left()[0], sweep_y, 0],
                                               [card_c.get_right()[0], sweep_y, 0]),
            run_time=1.25,
            rate_func=smooth,
        )
        self.finish()


# ==============================================================================
# SCENE 06: College Readout (Hex hops HS->College; clean 0-to-1 dot plot; split)
# ==============================================================================
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Starts on High school so hop is visible
        x_miss, x_ctrl = -1.35, 2.55

        axes = dot_plot_axes(x_l=DOTPLOT_X_L, x_r=DOTPLOT_X_R, y0=DOTPLOT_Y0, y1=DOTPLOT_Y1,
                             y_top=1.95, ref_label="Control avg", y_label="Tissue function")
        itag = illustrative_tag()
        lab_miss = col_label_block("Protein missing", "gene OFF", x_miss, -2.55, title_size=24, status_size=22)
        lab_ctrl = col_label_block("Control group", "gene ON", x_ctrl, -2.55, title_size=24, status_size=22)

        # Frosted '?' cover initially hiding the readings
        frost = RoundedRectangle(corner_radius=0.12, width=(DOTPLOT_X_R - DOTPLOT_X_L) - 0.25,
                                 height=(DOTPLOT_Y1 - DOTPLOT_Y0) + 0.3,
                                 stroke_color=GREY, stroke_width=1.8,
                                 fill_color=GREY, fill_opacity=0.28)
        frost.move_to([(DOTPLOT_X_L + DOTPLOT_X_R) / 2 + 0.08, (DOTPLOT_Y0 + DOTPLOT_Y1) / 2 + 0.1, 0])
        frost.layout_ok = True
        q_band = T("?", size=64, color=TEXT, weight=BOLD).move_to(frost)
        cover = VGroup(frost, q_band)

        c_miss = build_dot_cluster(x_miss, DOTPLOT_Y0, DOTPLOT_Y1, OFFSETS_STILL,
                                   color=TEAL, dot_r=0.095, avg_w=1.15)
        c_ctrl = build_dot_cluster(x_ctrl, DOTPLOT_Y0, DOTPLOT_Y1, OFFSETS_CTRL,
                                   color=TEAL, dot_r=0.095, avg_w=1.15)

        self.add(badge, axes, itag, lab_miss, lab_ctrl, cover)

        self.at("In this readout")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("each dot is one mouse")
        self.play(FadeOut(cover), FadeIn(c_miss), FadeIn(c_ctrl), run_time=0.65)
        # Briefly circle one single dot in white with pointer tag '1 mouse'
        target_dot = c_miss.dots[2]
        ring = Circle(radius=0.17, stroke_color=TEXT, stroke_width=3.0).move_to(target_dot)
        ring.layout_ok = True
        ptr = Line(ring.get_right() + RIGHT * 0.02, ring.get_right() + RIGHT * 0.65 + UP * 0.35,
                   color=TEXT, stroke_width=2.6)
        ptr.layout_ok = True
        m_tag = T("1 mouse", size=24, color=TEXT, weight=BOLD).next_to(ptr.get_end(), RIGHT, buff=0.12)
        one_mouse = VGroup(ring, ptr, m_tag)
        self.play(FadeIn(one_mouse), run_time=0.4)
        self.wait(1.0)
        self.play(FadeOut(one_mouse), run_time=0.35)

        self.at("Zero means no function")
        zero_sweep = Line([axes.x_l, axes.y0, 0], [axes.x_r, axes.y0, 0], color=GOLD, stroke_width=5.0)
        zero_sweep.layout_ok = True
        self.play(
            Indicate(axes.t0_lab, color=GOLD, scale_factor=1.45),
            Indicate(axes.t0_mark, color=GOLD, scale_factor=1.45),
            ShowPassingFlash(zero_sweep, time_width=0.45),
            run_time=1.05,
        )

        self.at("One is the control average")
        ref_sweep = Line([axes.x_l, axes.y1, 0], [axes.x_r, axes.y1, 0], color=GOLD, stroke_width=5.0)
        ref_sweep.layout_ok = True
        self.play(
            Indicate(axes.t1_lab, color=GOLD, scale_factor=1.45),
            Indicate(axes.t1_mark, color=GOLD, scale_factor=1.45),
            Indicate(axes.ref_lab, color=GOLD, scale_factor=1.15),
            ShowPassingFlash(ref_sweep, time_width=0.5),
            run_time=1.35,
        )

        self.at("Suppose mice missing")
        self.play(
            Indicate(lab_miss, color=GOLD, scale_factor=1.08),
            Indicate(c_miss.dots, color=TEAL, scale_factor=1.08),
            run_time=1.0,
        )

        self.at("cluster low")
        self.play(
            Indicate(c_miss.avg_line, color=GOLD, scale_factor=1.22),
            Indicate(c_miss.dots, color=GOLD, scale_factor=1.10),
            run_time=0.95,
        )

        self.at("controls cluster near one")
        ref_sweep2 = Line([axes.x_l, axes.y1, 0], [axes.x_r, axes.y1, 0], color=GOLD, stroke_width=4.5)
        ref_sweep2.layout_ok = True
        self.play(
            Indicate(c_ctrl.avg_line, color=GOLD, scale_factor=1.22),
            Indicate(c_ctrl.dots, color=GOLD, scale_factor=1.10),
            ShowPassingFlash(ref_sweep2, time_width=0.45),
            run_time=1.0,
        )

        # Rearrange smoothly into 3 columns on exact same 0-to-1 scale
        self.at("Now switch the gene back on")
        val_y = lambda v: DOTPLOT_Y0 + v * (DOTPLOT_Y1 - DOTPLOT_Y0)
        before_y = val_y(0.24)
        before_line = DashedVMobject(
            Line([COL3_X_STILL - 0.85, before_y, 0], [COL3_X_RES + 0.85, before_y, 0],
                 color=TEXT, stroke_width=2.2),
            num_dashes=24,
        )
        before_line.set_opacity(0.68)
        before_line.layout_ok = True
        before_lab = T("Before restoration", size=22, color=TEXT)
        before_lab.set_opacity(0.85)
        before_lab.move_to([COL3_X_RES + 1.0, before_y, 0], aligned_edge=LEFT)

        new_still = build_dot_cluster(COL3_X_STILL, DOTPLOT_Y0, DOTPLOT_Y1, OFFSETS_STAY,
                                      color=TEAL, dot_r=0.09, avg_w=1.05)
        new_res = build_dot_cluster(COL3_X_RES, DOTPLOT_Y0, DOTPLOT_Y1, OFFSETS_MOVE,
                                    color=TEAL, dot_r=0.09, avg_w=1.05)
        new_ctrl = build_dot_cluster(COL3_X_CTRL, DOTPLOT_Y0, DOTPLOT_Y1, OFFSETS_CTRL,
                                     color=TEAL, dot_r=0.085, avg_w=0.90)

        new_lab_still = col_label_block("Protein\nstill missing", "gene OFF", COL3_X_STILL, -2.52,
                                        title_size=22, status_size=22, buff=0.14)
        new_lab_res = col_label_block("Protein\nrestored", "gene OFF", COL3_X_RES, -2.52,
                                      title_size=22, status_size=22, buff=0.14)
        new_lab_ctrl = col_label_block("Control\ngroup", "gene ON", COL3_X_CTRL, -2.52,
                                       title_size=22, status_size=22, buff=0.14)

        # the same 10 dots divide: 5 stay, 5 slide to 'Protein restored' (no new dots)
        dot_moves = [Transform(c_miss.dots[i], new_still.dots[k]) for k, i in enumerate(IDX_STAY)]
        dot_moves += [Transform(c_miss.dots[i], new_res.dots[k]) for k, i in enumerate(IDX_MOVE)]
        avg_copy = c_miss.avg_line.copy()
        avg_copy.layout_ok = True
        self.add(avg_copy)
        self.play(
            Transform(c_ctrl, new_ctrl),
            swap(lab_ctrl, new_lab_ctrl, run_time=0.75),
            *dot_moves,
            Transform(c_miss.avg_line, new_still.avg_line),
            Transform(avg_copy, new_res.avg_line),
            swap(lab_miss, new_lab_still, run_time=0.75),
            FadeIn(new_lab_res),
            Create(before_line),
            FadeIn(before_lab),
            run_time=0.85,
        )

        # Switch centre column's 'gene OFF' to 'gene ON' and pulse in VIOLET
        gene_on_txt = T("gene ON", size=22, color=VIOLET, weight=BOLD)
        gene_on_txt.move_to(new_lab_res.status.get_center())
        self.play(swap(new_lab_res.status, gene_on_txt, run_time=0.45))
        new_lab_res.status = gene_on_txt
        self.play(Indicate(new_lab_res.status, color=VIOLET, scale_factor=1.35), run_time=0.75)
        self.finish()


# ==============================================================================
# SCENE 07: College Predict (exact 3-col dot plot; restored lifts partway)
# ==============================================================================
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        grp, d = build_col_dotplot_3(restored_lifted=False, with_proc_tags=False, show_illustrative=True)
        self.add(badge, grp)

        self.at("same procedure")
        p_l = pill_tag("procedure", size=22).move_to([COL3_X_STILL, 2.08, 0])
        p_r = pill_tag("procedure", size=22).move_to([COL3_X_RES, 2.08, 0])
        self.play(FadeIn(p_l), FadeIn(p_r), run_time=0.55)

        self.at("only the mice with the protein restored improve")
        dy_lift = RESTORED_LIFT * (DOTPLOT_Y1 - DOTPLOT_Y0)
        self.play(d["c_res"].animate.shift(UP * dy_lift), run_time=1.3, rate_func=smooth)

        self.at("what does that tell us")
        q = question_card("What does recovery tell us?", y=2.92, size=30, color=TEXT, left=-2.05, max_w=6.2)
        self.play(FadeIn(q.question), run_time=0.5)
        self.finish()


# ==============================================================================
# SCENE 08: Predict Pause (exact final frame of S07 for 4.5 s, silent)
# ==============================================================================
class S08Pause(PredictPause):
    QUESTION = "What does recovery tell us?"
    SECONDS = 4.5
    CARD = {"y": 2.92, "size": 30, "color": TEXT, "left": -2.05, "max_w": 6.2}
    RING_AT = (5.8, -2.55, 0)

    def backdrop(self):
        badge = level_badge(2)
        grp, _ = build_col_dotplot_3(restored_lifted=True, with_proc_tags=True, show_illustrative=True)
        return VGroup(badge, grp)


# ==============================================================================
# SCENE 09: College Answer (causal highlight on exact 3-col dot plot)
# ==============================================================================
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        grp, d = build_col_dotplot_3(restored_lifted=True, with_proc_tags=True, show_illustrative=True)
        self.add(badge, grp)

        self.at("mice missing the protein")
        hi_still = SurroundingRectangle(d["c_still"], color=TEXT, stroke_width=2.8, buff=0.18)
        hi_still.layout_ok = True
        self.play(Create(hi_still), run_time=0.55)

        self.at("restoring the protein improved it")
        self.play(FadeOut(hi_still), run_time=0.3)
        hi_res = SurroundingRectangle(d["lab_res"], color=TEXT, stroke_width=2.8, buff=0.12)
        hi_res.layout_ok = True
        val_y = lambda v: DOTPLOT_Y0 + v * (DOTPLOT_Y1 - DOTPLOT_Y0)
        up_arr = Arrow(
            [COL3_X_RES - 0.78, val_y(0.24), 0],
            [COL3_X_RES - 0.78, val_y(0.24 + RESTORED_LIFT), 0],
            color=TEAL, stroke_width=4.5, buff=0.04,
        )
        up_arr.layout_ok = True
        self.play(Create(hi_res), GrowArrow(up_arr), run_time=0.8)

        self.at("Both affected groups had the same procedure")
        self.play(FadeOut(hi_res), FadeOut(up_arr), run_time=0.3)
        ring_off = SurroundingRectangle(d["lab_still"].status, color=TEXT, stroke_width=2.4, buff=0.06)
        ring_on = SurroundingRectangle(d["lab_res"].status, color=TEXT, stroke_width=2.4, buff=0.06)
        ring_off.layout_ok = True
        ring_on.layout_ok = True
        self.play(
            Indicate(d["proc_l"], color=TEXT, scale_factor=1.16),
            Indicate(d["proc_r"], color=TEXT, scale_factor=1.16),
            Create(ring_off),
            Create(ring_on),
            run_time=0.95,
        )

        self.at("some function can return")
        rec_lab = T("Some function\nrecovered", size=22, color=TEAL, weight=BOLD)
        rec_lab.move_to([COL3_X_RES + 1.80, val_y(0.24 + RESTORED_LIFT) + 0.05, 0])
        self.play(FadeIn(rec_lab), run_time=0.6)
        self.finish()


# ==============================================================================
# SCENE 10: Graduate Controls (single 0-to-1 dot-and-bar plot + Clean/Failed toggle)
# ==============================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Starts on College so hop is visible
        itag = illustrative_tag()

        x_miss, x_ctrl = -1.65, 2.45
        y0, y1 = -2.32, 0.20
        val_y = lambda v: y0 + v * (y1 - y0)

        axes = dot_plot_axes(x_l=-4.1, x_r=5.2, y0=y0, y1=y1, y_top=0.68,
                             ref_label="", y_label="Tissue function", label_size=22)
        exp_lab = T("Expected normal", size=22, color=TEXT).set_opacity(0.88)
        exp_lab.move_to([5.2, y1 + 0.30, 0], aligned_edge=RIGHT)

        # Mini group cards above each column (with identical white 'procedure' pill tags clear of plot)
        card_m = mini_group_card(width=2.65, height=1.02, switch_on=False, with_protein=False)
        card_m.move_to([x_miss, 2.04, 0])
        card_c = mini_group_card(width=2.65, height=1.02, switch_on=True, with_protein=True)
        card_c.move_to([x_ctrl, 2.04, 0])

        proc_m = pill_tag("procedure", stroke_color=TEXT, text_color=TEXT, size=22).next_to(card_m, DOWN, buff=0.14)
        proc_c = pill_tag("procedure", stroke_color=TEXT, text_color=TEXT, size=22).next_to(card_c, DOWN, buff=0.14)

        lab_m = T("Protein missing", size=24, color=TEXT, weight=BOLD).move_to([x_miss, -2.72, 0])
        lab_c = T("Control group", size=24, color=TEXT, weight=BOLD).move_to([x_ctrl, -2.72, 0])

        # Segmented toggle pill above plot: 'Clean run' | 'Failed run'
        tog_bg = RoundedRectangle(corner_radius=0.28, width=3.9, height=0.56,
                                  stroke_color=TEXT, stroke_width=2.2,
                                  fill_color=BG, fill_opacity=0.8)
        tog_bg.move_to([0.4, 3.05, 0])
        tog_bg.layout_ok = True
        tog_hilite = RoundedRectangle(corner_radius=0.24, width=1.9, height=0.46,
                                      stroke_width=0, fill_color=TEXT, fill_opacity=0.24)
        tog_hilite.move_to([tog_bg.get_center()[0] - 0.94, tog_bg.get_center()[1], 0])
        tog_hilite.layout_ok = True
        t_clean = T("Clean run", size=22, color=TEXT, weight=BOLD).move_to(
            [tog_bg.get_center()[0] - 0.94, tog_bg.get_center()[1], 0]
        )
        t_fail = T("Failed run", size=22, color=TEXT, weight=BOLD).move_to(
            [tog_bg.get_center()[0] + 0.94, tog_bg.get_center()[1], 0]
        )
        t_fail.set_opacity(0.45)

        # Translucent bars + dots + thick white avg lines
        m_bar = Rectangle(width=1.25, height=val_y(0.24) - y0, stroke_width=0,
                          fill_color=TEAL, fill_opacity=0.22)
        m_bar.move_to([x_miss, y0 + (val_y(0.24) - y0) / 2, 0])
        m_bar.layout_ok = True
        c_miss = build_dot_cluster(x_miss, y0, y1, OFFSETS_STILL, color=TEAL, dot_r=0.085, avg_w=1.18)

        ctrl_v = ValueTracker(1.0)
        def make_ctrl_bar():
            h = max(0.05, val_y(ctrl_v.get_value()) - y0)
            b = Rectangle(width=1.25, height=h, stroke_width=0,
                          fill_color=TEAL, fill_opacity=0.22)
            b.move_to([x_ctrl, y0 + h / 2, 0])
            b.layout_ok = True
            return b

        c_bar = always_redraw(make_ctrl_bar)
        c_ctrl = build_dot_cluster(x_ctrl, y0, y1, OFFSETS_CTRL, color=TEAL, dot_r=0.085, avg_w=1.18)

        self.add(badge, itag, axes, exp_lab, card_m, card_c, proc_m, proc_c, lab_m, lab_c,
                 tog_bg, tog_hilite, t_clean, t_fail, m_bar, c_miss, c_bar, c_ctrl)

        self.at("Why must control")
        hop_badge(self, badge, 3, run_time=0.6)

        # Film's ONLY use of RED: outline both 'procedure' pill tags in RED
        self.at("procedure alone might harm")
        self.play(
            proc_m.box.animate.set_stroke(color=RED, width=3.8),
            proc_c.box.animate.set_stroke(color=RED, width=3.8),
            run_time=0.65,
        )

        # Flip toggle to 'Failed run' (lit RED) & drop Control dots + translucent bar + avg bar low
        self.at("If control dots drop low too")
        drop_dy = (0.24 - 1.0) * (y1 - y0)
        self.play(
            tog_hilite.animate.move_to([tog_bg.get_center()[0] + 0.94, tog_bg.get_center()[1], 0])
            .set_fill(color=RED, opacity=0.38),
            t_clean.animate.set_opacity(0.45),
            t_fail.animate.set_opacity(1.0).set_color(RED),
            ctrl_v.animate.set_value(0.24),
            c_ctrl.animate.shift(UP * drop_dy),
            run_time=1.35,
            rate_func=smooth,
        )

        # RED horizontal bracket across both low clusters
        self.at("not the missing protein")
        b_y = val_y(0.45)
        brk = VGroup(
            Line([x_miss - 0.55, b_y - 0.14, 0], [x_miss - 0.55, b_y, 0], color=RED, stroke_width=3.6),
            Line([x_miss - 0.55, b_y, 0], [x_ctrl + 0.55, b_y, 0], color=RED, stroke_width=3.6),
            Line([x_ctrl + 0.55, b_y - 0.14, 0], [x_ctrl + 0.55, b_y, 0], color=RED, stroke_width=3.6),
        )
        for m in brk:
            m.layout_ok = True
        brk_lab = T("Could be the procedure", size=26, color=RED, weight=BOLD).move_to(
            [(x_miss + x_ctrl) / 2, b_y + 0.34, 0]
        )
        self.play(Create(brk), FadeIn(brk_lab), run_time=0.7)
        self.finish()


# ==============================================================================
# SCENE 11: Graduate Limits (calm 2 halves: Patient tissue | Mouse findings)
# ==============================================================================
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        summary, d = build_limits_summary(show_illustrative=True)
        self.add(badge, summary)

        # Faint dashed white arrow from mouse restored cluster partway toward empty patient box
        self.at("people can respond differently")
        arr_start = np.array([d["mr_dots"].get_left()[0] - 0.14, 0.05, 0])
        arr_mid = np.array([0.15, 0.05, 0])
        p_arrow_line = DashedVMobject(
            Line(arr_start, arr_mid, color=TEXT, stroke_width=2.6),
            num_dashes=12,
        )
        p_arrow_line.set_opacity(0.65)
        p_arrow_line.layout_ok = True
        p_tip = Triangle(color=TEXT, fill_color=TEXT, fill_opacity=0.65, stroke_width=0).scale(0.11).rotate(PI / 2)
        p_tip.move_to(arr_mid)
        p_tip.layout_ok = True
        p_arrow = VGroup(p_arrow_line, p_tip)
        gap_q = T("?", size=34, color=TEXT, weight=BOLD).move_to([-0.55, 0.05, 0])
        self.play(Create(p_arrow), FadeIn(gap_q), run_time=0.8)

        # Brighten the white outline around the empty 'After restoration?' box
        self.at("confirmation in human studies")
        self.play(
            d["unk_box"].animate.set_stroke(color=TEXT, width=5.5),
            Indicate(d["unk_box"], color=TEXT, scale_factor=1.08),
            run_time=0.85,
        )
        self.finish()


# ==============================================================================
# SCENE 13: Close (static 2-col summary -> fade & expand badge into full HopLadder)
# ==============================================================================
class S13Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        summary, _ = build_limits_summary(show_illustrative=False)
        self.add(badge, summary)

        self.at("recreating")
        lad = HopLadder(
            [dict(level="Grade 7"), dict(level="High school"),
             dict(level="College"), dict(level="Graduate")],
            here=3, x=-5.15, y_bottom=-2.45, spacing=1.48, text_w=7.6, hex_h=0.68,
            level_size=24, title_size=28, note_size=22,
        )
        self.play(FadeOut(summary), FadeOut(badge), FadeIn(lad), run_time=0.45)

        titles = [
            "Recreate a disease feature",
            "Change something and compare",
            "Test whether function can recover",
            "Check controls and human relevance",
        ]
        for i, title in enumerate(titles):
            ri = lad.fill(i, title)
            self.play(FadeIn(ri), run_time=0.22)
            self.play(Indicate(ri, color=GOLD, scale_factor=1.03), run_time=0.18)

        self.finish()


# ==============================================================================
# SCENE 14: End Card (exact endLine from script.json, no construct override)
# ==============================================================================
class S14End(EndCard):
    LINE = "Animal models help us discover what causes disease by recreating some of its features."
