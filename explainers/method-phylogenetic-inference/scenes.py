# =============================================================================
# PLAN — Building and Reading Phylogenetic Trees (method-phylogenetic-inference-ladder)
#
# COLOUR MAP (one colour per concept, kept in every scene on #0E131B canvas):
#   CANVAS = "#0E131B"   deep charcoal-navy background
#   WHITE  = "#E8EAF0"   species labels, questions, column frames, node traces/rings,
#                        pivot arrows, pause progress
#   SLATE  = "#7A8BA3"   tree branches and ordinary DNA letter tiles
#   GOLD   = "#D4A843"   new letter and its inheritance (recipe typo, worked G,
#                        change ticks, active level-badge rung & label)
#   CYAN   = "#52B6FF"   proposed starting letter (A)
#   TEAL   = "#2DD4A0"   evidence agreeing with a proposed grouping (checks, tally, node glow)
#   CORAL  = "#F26B5E"   conflicting evidence or warnings (outline or label)
#
# ONE WORLD CARRIED ACROSS SCENES:
#   A schematic DNA alignment grid (Outgroup, Species X, Species Y, Species Z) with a
#   worked column (A, A, G, G) and one left-to-right rectangular cladogram style
#   (uniform SLATE branches, rounded 90-degree elbows, dark-filled node rings,
#   flush-right WHITE tip labels).
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
#   s00_g7_hook      Three species cards appear with trait badges; bracket links X–Y then
#                    dissolves into '?' comparing X–Y vs Y–Z as blank SLATE DNA tracks slide out.
#   s02_g7_analogy   Recipe card branches into unchanged & changed copies; typo flips to GOLD,
#                    propagates to two child copies; end cards morph into aligned X/Y/Z DNA rows.
#   s03_hs_align     Hex hops 0->1. Staggered X/Y/Z DNA rows slide into vertical alignment,
#                    '-' gap tile drops into X shifting downstream tiles right, WHITE column frame locks.
#   s04_hs_outgroup  Outgroup row slides in at top, frame extends up; A tiles turn CYAN as
#                    proposed starting letter; dashed GOLD bracket links Y and Z's G tiles.
#   s05_hs_score     Worked column stays right; candidate trees swap left computing 1 GOLD tick
#                    (Y–Z) vs 2 GOLD ticks (X–Y); alignment strip scrolls right as Y–Z tree grows.
#   s06_hs_uses      Proposed tree shifts left while three small schematic objects (virus,
#                    field vial, pressed leaf) enter one per clause and fade; tree returns center.
#   s07_col_readout  Hex hops 1->2. Tips pulse, internal nodes light, WHITE trace travels from
#                    older node to newer Y–Z node, bracket marks Y and Z as closer relatives.
#   s08_col_predict  Pivot arrow appears at Y–Z node; Y–Z subtree flips about its incoming stem
#                    keeping labels attached (Outgroup, X, Y, Z); question card appears at top.
#   s10_col_reveal   Question card swaps to 'No'; WHITE traces travel right-to-left from Y and Z
#                    into their newer shared fork, then left to the older fork shared with X.
#   s11_grad_traps   Hex hops 2->3. Worked column stays right; separate-gain tree (2 ticks),
#                    changed-outgroup ring, conflicting gene tree, 3-outgroup panel, and cycling
#                    gene trees build a TEAL tally on Y–Z with a CORAL conflict warning.
#   s12_grad_support Fixed-seed bootstrap (rng(7)) draws 8 columns with replacement (highlighting
#                    a repeated & omitted slot), builds one replicate tree at a time, accumulates
#                    TEAL checks for Y–Z, shows rare CORAL low-support case and biased 'poor rules' case.
#   s13_grad_enabled Proposed tree shifts left while three schematic emblems (domains of life,
#                    molting animals, mosses/liverworts/hornworts) pop in per clause and fade.
#   s14_close        Corner badge grows into full HopLadder (here=3) at left while proposed tree
#                    highlights the Y–Z path at right; each rung fills on its spoken word cue.
# =============================================================================

import numpy as np
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ palette
CANVAS = "#0E131B"
WHITE = "#E8EAF0"
SLATE = "#7A8BA3"
GOLD = "#D4A843"
CYAN = "#52B6FF"
TEAL = "#2DD4A0"
CORAL = "#F26B5E"

config.background_color = CANVAS

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Shared changes suggest shared ancestry",
    "Compare DNA to infer trees",
    "Read relatedness at shared nodes",
    "Check trees with many genes",
]

# Fixed alignment sequences (10 columns; col 5 is the worked A/A/G/G column, col 2 has gap in X)
WORK_COL = 5
GAP_COL = 2
SEQ_O = list("CTAGCATCTA")
SEQ_X_NO_GAP = list("CTAGCATATA")
SEQ_X_RAW = list("CT" + "GCATATA")   # 9 letters before gap insertion at col 2
SEQ_X = list("CT-GCATATA")
SEQ_Y = list("CTAGCGTCAA")
SEQ_Z = list("CTAGCGTC" + "TG")

# 8-column alignment for bootstrap in s12 (cols selected from the same region)
BOOT_COLS = [
    ("C", "C", "C", "C"),
    ("T", "T", "T", "T"),
    ("A", "A", "G", "G"),   # informative Y-Z col
    ("G", "G", "G", "G"),
    ("A", "A", "G", "G"),   # worked col
    ("T", "T", "T", "T"),
    ("C", "C", "A", "C"),   # noise
    ("A", "A", "A", "G"),   # noise
]


def schematic_tag(text="schematic"):
    """Small scope tag in the bottom-right safe corner."""
    return scope_tag(text, size=22, color=SLATE)


# ------------------------------------------------------------------ level badge
class LevelBadge(VGroup):
    """Mini hop ladder inside x in [-6.3, -3.6], y in [1.7, 3.5].
    Four rungs bottom to top: Grade 7, High school, College, Graduate.
    """
    def __init__(self, level_idx=0):
        super().__init__()
        self.x = -5.96
        self.half = 0.21
        self.y_bottom = 1.92
        self.spacing = 0.37
        self.level_idx = level_idx

        top_y = self.rung_y(3)
        self.rails = VGroup(*[
            Line([self.x + s * self.half, self.y_bottom - 0.14, 0],
                 [self.x + s * self.half, top_y + 0.36, 0],
                 color=WHITE, stroke_width=3.2)
            for s in (-1, 1)
        ])
        self.rungs = VGroup(*[
            Line([self.x - self.half, self.rung_y(i), 0],
                 [self.x + self.half, self.rung_y(i), 0],
                 color=WHITE, stroke_width=3.6)
            for i in range(4)
        ])
        for m in (*self.rails, *self.rungs):
            m.set_cap_style(CapStyleType.ROUND)
            m.layout_ok = True

        self.gold = Line(
            [self.x - self.half * 0.9, self.rung_y(level_idx), 0],
            [self.x + self.half * 0.9, self.rung_y(level_idx), 0],
            color=GOLD, stroke_width=5.0,
        )
        self.gold.set_cap_style(CapStyleType.ROUND)
        self.gold.layout_ok = True

        self.hex = hex_mascot(0.36)
        self.hex.move_to(self.stand(level_idx))
        self.hex.layout_ok = True

        self.label = T(LEVEL_NAMES[level_idx], size=28, color=GOLD, weight=BOLD)
        self.label.move_to([-5.58, self.rung_y(level_idx), 0], aligned_edge=LEFT)
        if self.label.get_right()[0] > -3.55:
            self.label.scale_to_fit_width(-3.55 - (-5.58))
            self.label.move_to([-5.58, self.rung_y(level_idx), 0], aligned_edge=LEFT)

        self.add(self.rails, self.rungs, self.gold, self.hex, self.label)

    def rung_y(self, i):
        return self.y_bottom + i * self.spacing

    def stand(self, i):
        return np.array([self.x, self.rung_y(i) + self.hex.height / 2 + 0.03, 0.0])

    def hop_to(self, scene, new_idx, run_time=0.6):
        """Hex arcs up one rung, gold moves up, label swaps, gentle scale bump."""
        new_lab = T(LEVEL_NAMES[new_idx], size=28, color=GOLD, weight=BOLD)
        new_lab.move_to([-5.58, self.rung_y(new_idx), 0], aligned_edge=LEFT)
        if new_lab.get_right()[0] > -3.55:
            new_lab.scale_to_fit_width(-3.55 - (-5.58))
            new_lab.move_to([-5.58, self.rung_y(new_idx), 0], aligned_edge=LEFT)
        old_lab = self.label
        self.label = new_lab
        self.level_idx = new_idx
        scene.play(
            self.hex.animate(path_arc=-1.0).move_to(self.stand(new_idx)),
            self.gold.animate.move_to([self.x, self.rung_y(new_idx), 0]),
            swap(old_lab, new_lab, run_time=run_time),
            run_time=run_time,
        )
        # Swap replaces old_lab in scene; ensure badge group tracks new_lab
        self.remove(old_lab)
        self.add(new_lab)
        scene.play(
            self.hex.animate.shift(DOWN * 0.04),
            rate_func=there_and_back, run_time=0.18,
        )


def level_badge(level_index):
    return LevelBadge(level_index)


# ------------------------------------------------------------------ DNA tiles
def make_tile(letter, color=SLATE, w=0.58, h=0.62, fill_opacity=0.28, font_size=28, stroke_width=2.6):
    box = RoundedRectangle(
        corner_radius=0.08, width=w, height=h,
        stroke_color=color, stroke_width=stroke_width,
        fill_color=color, fill_opacity=fill_opacity,
    )
    txt = M(letter, size=font_size, color=WHITE if color == SLATE else color, weight=BOLD)
    txt.move_to(box)
    g = VGroup(box, txt)
    g.box = box
    g.txt = txt
    g.letter = letter
    return g


def make_dna_row(label_text, seq, y, x0=-2.7, step=0.68, tile_w=0.58, tile_h=0.62,
                 highlight_col=None, highlight_color=GOLD, a_cyan=False, label_x=-5.25, label_size=26):
    lab = T(label_text, size=label_size, color=WHITE)
    lab.move_to([label_x, y, 0], aligned_edge=LEFT)
    tiles = VGroup()
    for i, ch in enumerate(seq):
        c = SLATE
        fo = 0.28
        sw = 2.4
        if highlight_col is not None and i == highlight_col:
            if ch == "G":
                c = highlight_color
                fo = 0.36
                sw = 3.5
            elif ch == "A" and a_cyan:
                c = CYAN
                fo = 0.36
                sw = 3.5
        t = make_tile(ch, color=c, w=tile_w, h=tile_h, fill_opacity=fo, font_size=26, stroke_width=sw)
        t.move_to([x0 + i * step, y, 0])
        tiles.add(t)
    g = VGroup(lab, tiles)
    g.label = lab
    g.tiles = tiles
    return g


# ------------------------------------------------------------------ worked column strip
def make_worked_column(center=(4.75, 0.0, 0.0), scale=1.0, show_header=True):
    """Compact vertical worked column: Outgroup A, X A, Y G, Z G."""
    cx, cy, _ = center
    rows = [("Out", "A", CYAN), ("X", "A", CYAN), ("Y", "G", GOLD), ("Z", "G", GOLD)]
    step_y = 0.88 * scale
    top_y = cy + 1.5 * step_y
    grp = VGroup()
    tiles = []
    labs = []
    for i, (nm, ch, col) in enumerate(rows):
        y = top_y - i * step_y
        t = make_tile(ch, color=col, w=0.68 * scale, h=0.68 * scale,
                      fill_opacity=0.25, font_size=max(22, int(30 * scale)), stroke_width=3.0)
        t.move_to([cx + 0.35 * scale, y, 0])
        lb = T(nm, size=max(22, int(26 * scale)), color=WHITE)
        lb.move_to([cx - 0.12 * scale, y, 0], aligned_edge=RIGHT)
        grp.add(lb, t)
        tiles.append(t)
        labs.append(lb)
    frame = RoundedRectangle(
        corner_radius=0.12,
        width=0.92 * scale,
        height=4 * step_y + 0.14 * scale,
        stroke_color=WHITE, stroke_width=2.8, fill_opacity=0.0,
    ).move_to([cx + 0.35 * scale, cy, 0])
    frame.layout_ok = True
    grp.add(frame)
    if show_header:
        hd = T("column", size=max(22, int(24 * scale)), color=WHITE)
        hd.next_to(frame, UP, buff=0.16)
        grp.add(hd)
        grp.header = hd
    grp.tiles = tiles
    grp.labs = labs
    grp.frame = frame
    return grp


# ------------------------------------------------------------------ cladogram builder
def _elbow_path(pts, color=SLATE, width=4.5, radius=0.14):
    """Build a crisp polyline with rounded 90-degree corners."""
    m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
    m.set_points_as_corners([np.array(p, dtype=float) for p in pts])
    m.joint_type = LineJointType.ROUND
    m.set_cap_style(CapStyleType.ROUND)
    m.layout_ok = True
    return m


def _node_ring(pt, stroke_color=SLATE, radius=0.11, stroke_width=3.4):
    c = Circle(radius=radius, fill_color=CANVAS, fill_opacity=1.0,
               stroke_color=stroke_color, stroke_width=stroke_width)
    c.move_to(pt)
    c.set_z_index(5)
    c.layout_ok = True
    return c


def build_cladogram(topology="yz", order="xz_y", center=(-0.4, -0.1, 0),
                    width=5.4, height=3.8, label_size=28, show_root_a=False,
                    dim_outgroup=False, branch_color=SLATE, stroke_w=5.8, short_labels=False):
    """Rooted rectangular cladogram in the film's single style.

    topology: "yz" -> (Outgroup, (X, (Z, Y)))
              "xy" -> (Outgroup, ((X, Y), Z))
    order:    "xz_y" -> tips top-to-bottom Outgroup, Species X, Species Z, Species Y
              "xy_z" -> tips top-to-bottom Outgroup, Species X, Species Y, Species Z
    """
    cx, cy, _ = center
    x_root = cx - width * 0.46
    x_tip = cx + width * 0.20
    x_label = x_tip + 0.22

    ys = np.linspace(cy + height / 2, cy - height / 2, 4)
    y_o, y_1, y_2, y_3 = ys

    if topology == "yz":
        if order == "xz_y":
            tip_names = ["Out", "X", "Z", "Y"] if short_labels else ["Outgroup", "Species X", "Species Z", "Species Y"]
        else:
            tip_names = ["Out", "X", "Y", "Z"] if short_labels else ["Outgroup", "Species X", "Species Y", "Species Z"]
        y_n_yz = (y_2 + y_3) / 2
        y_n_ing = (y_1 + y_n_yz) / 2
        y_n_root = (y_o + y_n_ing) / 2

        x_n_root = x_root + 0.16 * width
        x_n_ing = x_root + 0.40 * width
        x_n_yz = x_root + 0.62 * width

        p_root_in = np.array([x_root, y_n_root, 0])
        p_root = np.array([x_n_root, y_n_root, 0])
        p_ing = np.array([x_n_ing, y_n_ing, 0])
        p_yz = np.array([x_n_yz, y_n_yz, 0])

        seg_root_in = _elbow_path([p_root_in, p_root], branch_color, stroke_w)
        seg_o = _elbow_path([p_root, [x_n_root, y_o, 0], [x_tip, y_o, 0]], branch_color, stroke_w)
        seg_ing_stem = _elbow_path([p_root, [x_n_root, y_n_ing, 0], p_ing], branch_color, stroke_w)
        seg_x = _elbow_path([p_ing, [x_n_ing, y_1, 0], [x_tip, y_1, 0]], branch_color, stroke_w)
        seg_yz_stem = _elbow_path([p_ing, [x_n_ing, y_n_yz, 0], p_yz], branch_color, stroke_w)
        seg_t2 = _elbow_path([p_yz, [x_n_yz, y_2, 0], [x_tip, y_2, 0]], branch_color, stroke_w)
        seg_t3 = _elbow_path([p_yz, [x_n_yz, y_3, 0], [x_tip, y_3, 0]], branch_color, stroke_w)

        branches_list = [seg_root_in, seg_o, seg_ing_stem, seg_x, seg_yz_stem, seg_t2, seg_t3]
        branches_dict = {
            "root_in": seg_root_in, "outgroup": seg_o, "ing_stem": seg_ing_stem,
            "x": seg_x, "yz_stem": seg_yz_stem, "t2": seg_t2, "t3": seg_t3,
        }
        node_pts = {"root": p_root, "older": p_ing, "newer": p_yz}
        stem_change_pt = np.array([(x_n_ing + x_n_yz) / 2, y_n_yz, 0])
        tip_pts = {
            tip_names[0]: np.array([x_tip, y_o, 0]),
            tip_names[1]: np.array([x_tip, y_1, 0]),
            tip_names[2]: np.array([x_tip, y_2, 0]),
            tip_names[3]: np.array([x_tip, y_3, 0]),
        }
        # Subtree group for s08 rotation
        subtree_segs = [seg_t2, seg_t3]
        t2_name, t3_name = tip_names[2], tip_names[3]
    else:
        # topology == "xy": (Outgroup, ((X, Y), Z))
        tip_names = ["Out", "X", "Y", "Z"] if short_labels else ["Outgroup", "Species X", "Species Y", "Species Z"]
        y_n_xy = (y_1 + y_2) / 2
        y_n_ing = (y_n_xy + y_3) / 2
        y_n_root = (y_o + y_n_ing) / 2

        x_n_root = x_root + 0.16 * width
        x_n_ing = x_root + 0.40 * width
        x_n_xy = x_root + 0.62 * width

        p_root_in = np.array([x_root, y_n_root, 0])
        p_root = np.array([x_n_root, y_n_root, 0])
        p_ing = np.array([x_n_ing, y_n_ing, 0])
        p_xy = np.array([x_n_xy, y_n_xy, 0])

        seg_root_in = _elbow_path([p_root_in, p_root], branch_color, stroke_w)
        seg_o = _elbow_path([p_root, [x_n_root, y_o, 0], [x_tip, y_o, 0]], branch_color, stroke_w)
        seg_ing_stem = _elbow_path([p_root, [x_n_root, y_n_ing, 0], p_ing], branch_color, stroke_w)
        seg_xy_stem = _elbow_path([p_ing, [x_n_ing, y_n_xy, 0], p_xy], branch_color, stroke_w)
        seg_x = _elbow_path([p_xy, [x_n_xy, y_1, 0], [x_tip, y_1, 0]], branch_color, stroke_w)
        seg_y = _elbow_path([p_xy, [x_n_xy, y_2, 0], [x_tip, y_2, 0]], branch_color, stroke_w)
        seg_z = _elbow_path([p_ing, [x_n_ing, y_3, 0], [x_tip, y_3, 0]], branch_color, stroke_w)

        branches_list = [seg_root_in, seg_o, seg_ing_stem, seg_xy_stem, seg_x, seg_y, seg_z]
        branches_dict = {
            "root_in": seg_root_in, "outgroup": seg_o, "ing_stem": seg_ing_stem,
            "xy_stem": seg_xy_stem, "x": seg_x, "y": seg_y, "z": seg_z,
        }
        node_pts = {"root": p_root, "older": p_ing, "newer": p_xy}
        stem_change_pt = None
        tip_pts = {
            tip_names[0]: np.array([x_tip, y_o, 0]),
            tip_names[1]: np.array([x_tip, y_1, 0]),
            tip_names[2]: np.array([x_tip, y_2, 0]),
            tip_names[3]: np.array([x_tip, y_3, 0]),
        }
        subtree_segs = []
        t2_name, t3_name = tip_names[2], tip_names[3]

    branches_grp = VGroup(*branches_list)
    rings_dict = {k: _node_ring(pt, stroke_color=branch_color, radius=max(0.08, 0.028 * height))
                  for k, pt in node_pts.items()}
    rings_grp = VGroup(*rings_dict.values())

    labels_dict = {}
    labels_grp = VGroup()
    out_key = tip_names[0]
    for nm, pt in tip_pts.items():
        lb = T(nm, size=label_size, color=WHITE)
        lb.move_to([x_label, pt[1], 0], aligned_edge=LEFT)
        if dim_outgroup and nm == out_key:
            lb.set_opacity(0.60)
        labels_dict[nm] = lb
        labels_grp.add(lb)

    if dim_outgroup:
        branches_dict["outgroup"].set_stroke(opacity=0.55)

    g = VGroup(branches_grp, rings_grp, labels_grp)
    if show_root_a:
        ra = M("A", size=max(24, int(label_size * 0.95)), color=CYAN, weight=BOLD)
        ra.next_to(p_root_in, LEFT, buff=0.14)
        g.add(ra)
        g.root_a = ra
    else:
        g.root_a = None

    g.branches = branches_dict
    g.branches_grp = branches_grp
    g.node_pts = node_pts
    g.rings = rings_dict
    g.rings_grp = rings_grp
    g.tip_pts = tip_pts
    g.labels = labels_dict
    g.labels_grp = labels_grp
    g.stem_change_pt = stem_change_pt
    g.tip_names = tip_names
    g.subtree_segs = subtree_segs
    g.t2_name = t2_name
    g.t3_name = t3_name
    g.x_root = x_root
    g.x_tip = x_tip
    g.y_vals = ys
    return g


def make_tick(pt, label_text="A → G", color=GOLD, above=True, font_size=22):
    bar = Line(UP * 0.16, DOWN * 0.16, color=color, stroke_width=5.5).move_to(pt)
    bar.layout_ok = True
    grp = VGroup(bar)
    if label_text:
        lb = M(label_text, size=font_size, color=color, weight=BOLD)
        lb.next_to(bar, UP if above else DOWN, buff=0.10)
        grp.add(lb)
        grp.label = lb
    grp.bar = bar
    return grp


def make_mini_tree(grouping="yz", center=(0, 0, 0), w=1.7, h=1.2, stroke_color=SLATE,
                   outline_color=None, show_labels=True, label_size=22):
    """Compact 4-tip mini cladogram for cycling gene trees and bootstrap replicates."""
    cx, cy, _ = center
    ys = np.linspace(cy + h / 2, cy - h / 2, 4)
    y0, y1, y2, y3 = ys
    x0 = cx - w * 0.45
    x1 = cx - w * 0.22
    x2 = cx + w * 0.02
    x3 = cx + w * 0.24
    xt = cx + w * 0.42

    if grouping == "yz":
        names = ["O", "X", "Z", "Y"]
        y_yz = (y2 + y3) / 2
        y_i = (y1 + y_yz) / 2
        y_r = (y0 + y_i) / 2
        segs = [
            _elbow_path([[x0, y_r, 0], [x1, y_r, 0]], stroke_color, 3.4),
            _elbow_path([[x1, y_r, 0], [x1, y0, 0], [xt, y0, 0]], stroke_color, 3.4),
            _elbow_path([[x1, y_r, 0], [x1, y_i, 0], [x2, y_i, 0]], stroke_color, 3.4),
            _elbow_path([[x2, y_i, 0], [x2, y1, 0], [xt, y1, 0]], stroke_color, 3.4),
            _elbow_path([[x2, y_i, 0], [x2, y_yz, 0], [x3, y_yz, 0]], stroke_color, 3.4),
            _elbow_path([[x3, y_yz, 0], [x3, y2, 0], [xt, y2, 0]], stroke_color, 3.4),
            _elbow_path([[x3, y_yz, 0], [x3, y3, 0], [xt, y3, 0]], stroke_color, 3.4),
        ]
    else:
        names = ["O", "X", "Y", "Z"]
        y_xy = (y1 + y2) / 2
        y_i = (y_xy + y3) / 2
        y_r = (y0 + y_i) / 2
        segs = [
            _elbow_path([[x0, y_r, 0], [x1, y_r, 0]], stroke_color, 3.4),
            _elbow_path([[x1, y_r, 0], [x1, y0, 0], [xt, y0, 0]], stroke_color, 3.4),
            _elbow_path([[x1, y_r, 0], [x1, y_i, 0], [x2, y_i, 0]], stroke_color, 3.4),
            _elbow_path([[x2, y_i, 0], [x2, y_xy, 0], [x3, y_xy, 0]], stroke_color, 3.4),
            _elbow_path([[x3, y_xy, 0], [x3, y1, 0], [xt, y1, 0]], stroke_color, 3.4),
            _elbow_path([[x3, y_xy, 0], [x3, y2, 0], [xt, y2, 0]], stroke_color, 3.4),
            _elbow_path([[x2, y_i, 0], [x2, y3, 0], [xt, y3, 0]], stroke_color, 3.4),
        ]

    g = VGroup(*segs)
    if show_labels:
        for nm, y in zip(names, ys):
            lb = T(nm, size=label_size, color=WHITE)
            lb.move_to([xt + 0.12, y, 0], aligned_edge=LEFT)
            g.add(lb)
    if outline_color:
        box = RoundedRectangle(
            corner_radius=0.12, width=g.width + 0.34, height=g.height + 0.30,
            stroke_color=outline_color, stroke_width=3.0, fill_color=CANVAS, fill_opacity=0.25,
        ).move_to(g)
        box.layout_ok = True
        g.add_to_back(box)
        g.box = box
    return g


def make_check(color=TEAL, size=0.26):
    pts = [[-0.5 * size, 0.0, 0], [-0.1 * size, -0.42 * size, 0], [0.55 * size, 0.45 * size, 0]]
    m = VMobject(stroke_color=color, stroke_width=4.2, fill_opacity=0)
    m.set_points_as_corners(pts)
    m.set_cap_style(CapStyleType.ROUND)
    m.joint_type = LineJointType.ROUND
    m.layout_ok = True
    return m


# ------------------------------------------------------------------ SCENE 00
class S00G7Hook(SpokenScene):
    def construct(self):
        stag = schematic_tag()
        self.add(stag)

        # Three identical sample cards stacked cleanly on left
        card_ys = [1.65, 0.0, -1.65]
        names = ["Species X", "Species Y", "Species Z"]
        cards = VGroup()
        for i, (nm, y) in enumerate(zip(names, card_ys)):
            rect = RoundedRectangle(
                corner_radius=0.14, width=3.2, height=1.18,
                stroke_color=WHITE, stroke_width=2.6, fill_color=SLATE, fill_opacity=0.10,
            ).move_to([-4.2, y, 0])
            lab = T(nm, size=30, color=WHITE, weight=BOLD).move_to(rect.get_left() + RIGHT * 1.15)
            # Small geometric trait badge: X and Y identical squares, Z a triangle
            if i < 2:
                badge = Square(side_length=0.38, stroke_color=SLATE, stroke_width=2.6,
                               fill_color=SLATE, fill_opacity=0.35)
            else:
                badge = RegularPolygon(n=3, radius=0.25, stroke_color=SLATE, stroke_width=2.6,
                                       fill_color=SLATE, fill_opacity=0.35)
            badge.move_to(rect.get_right() + LEFT * 0.52)
            card = VGroup(rect, lab, badge)
            card.rect = rect
            card.badge = badge
            cards.add(card)

        self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.25) for c in cards], lag_ratio=0.18),
                  run_time=1.0)

        self.at("look alike")
        similar_tag = T("similar look", size=24, color=WHITE)
        br_xy = BraceBetweenPoints(
            cards[0].get_right() + RIGHT * 0.18 + UP * 0.2,
            cards[1].get_right() + RIGHT * 0.18 + DOWN * 0.2,
            direction=RIGHT, color=WHITE,
        )
        br_xy.layout_ok = True
        similar_tag.next_to(br_xy, RIGHT, buff=0.20)
        self.play(Create(br_xy), FadeIn(similar_tag, shift=RIGHT * 0.15), run_time=0.8)

        # Hold briefly while "yet be distant relatives" plays
        self.at("share a more recent ancestor")
        # Dissolve bracket, add '?' comparing X-Y vs Y-Z with dotted arcs, and blank SLATE DNA tracks
        arc_xy = DashedVMobject(
            ArcBetweenPoints([-2.2, 1.65, 0], [-2.2, 0.0, 0], angle=-0.85, color=WHITE),
            num_dashes=10,
        )
        arc_yz = DashedVMobject(
            ArcBetweenPoints([-2.2, 0.0, 0], [-2.2, -1.65, 0], angle=-0.85, color=WHITE),
            num_dashes=10,
        )
        arc_xy.layout_ok = True
        arc_yz.layout_ok = True
        qmark = T("?", size=56, color=WHITE, weight=BOLD).move_to([-1.2, 0.0, 0])

        tracks = VGroup()
        for y in card_ys:
            row = VGroup()
            for j in range(9):
                tile = RoundedRectangle(
                    corner_radius=0.06, width=0.52, height=0.56,
                    stroke_color=SLATE, stroke_width=2.0, fill_color=SLATE, fill_opacity=0.14,
                ).move_to([0.2 + j * 0.64, y, 0])
                row.add(tile)
            tracks.add(row)

        self.play(
            FadeOut(br_xy), FadeOut(similar_tag),
            Create(arc_xy), Create(arc_yz), FadeIn(qmark, scale=1.2),
            LaggedStart(*[FadeIn(tr, shift=RIGHT * 0.3) for tr in tracks], lag_ratio=0.15),
            run_time=1.3,
        )
        self.finish()


# ------------------------------------------------------------------ SCENE 01
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Building and Reading Phylogenetic Trees"


# ------------------------------------------------------------------ SCENE 02
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = schematic_tag()
        self.add(badge, stag)

        def recipe_card(title, letters, center, highlight_idx=None, w=2.25, h=1.02):
            rect = RoundedRectangle(
                corner_radius=0.12, width=w, height=h,
                stroke_color=SLATE, stroke_width=2.6, fill_color=SLATE, fill_opacity=0.14,
            ).move_to(center)
            hd = T(title, size=22, color=WHITE).move_to(rect.get_top() + DOWN * 0.28)
            row = VGroup()
            for i, ch in enumerate(letters):
                col = GOLD if highlight_idx == i else WHITE
                m = M(ch, size=26, color=col, weight=BOLD)
                row.add(m)
            row.arrange(RIGHT, buff=0.14).move_to(rect.get_bottom() + UP * 0.30)
            g = VGroup(rect, hd, row)
            g.rect = rect
            g.row = row
            g.hd = hd
            return g

        # Original recipe card on left
        orig = recipe_card("original", "CTAGCAT", [-3.8, 0.0, 0])
        self.play(FadeIn(orig, shift=RIGHT * 0.2), run_time=0.7)

        self.at("phylogenetic trees")
        heading = T("phylogenetic tree", size=34, color=WHITE, weight=BOLD).move_to([0.5, 2.85, 0])
        # Branch out to unchanged copy (top) and changed copy (bottom)
        copy_un = recipe_card("copy", "CTAGCAT", [-0.3, 1.5, 0])
        copy_ch = recipe_card("copy", "CTAGCAT", [-0.3, -1.0, 0])
        ln_un = _elbow_path([orig.get_right(), [-2.1, 0.0, 0], [-2.1, 1.5, 0], copy_un.get_left()], SLATE, 4.2)
        ln_ch = _elbow_path([orig.get_right(), [-2.1, 0.0, 0], [-2.1, -1.0, 0], copy_ch.get_left()], SLATE, 4.2)
        self.play(FadeIn(heading, shift=DOWN * 0.15), Create(ln_un), Create(ln_ch),
                  FadeIn(copy_un), FadeIn(copy_ch), run_time=1.2)

        self.at("copied recipes")
        self.play(heading.animate.set_opacity(0.0), run_time=0.6)
        self.remove(heading)

        self.at("a new typo")
        typo_idx = 5
        old_l = copy_ch.row[typo_idx]
        new_l = M("G", size=26, color=GOLD, weight=BOLD).move_to(old_l)
        typo_glow = SurroundingRectangle(new_l, color=GOLD, stroke_width=3.2, buff=0.07, corner_radius=0.06)
        typo_glow.layout_ok = True
        self.play(
            Transform(old_l, new_l),
            Create(typo_glow),
            copy_ch.rect.animate.set_stroke(GOLD, 3.0),
            run_time=0.9,
        )

        self.at("copies made from that version")
        child1 = recipe_card("copy", "CTAGCG", [3.6, -0.05, 0], highlight_idx=5)
        child2 = recipe_card("copy", "CTAGCG", [3.6, -1.85, 0], highlight_idx=5)
        # Keep full 7 letters to match copy_ch
        self.remove(child1, child2)
        child1 = recipe_card("copy", "CTAGCGT", [3.6, -0.05, 0], highlight_idx=5)
        child2 = recipe_card("copy", "CTAGCGT", [3.6, -1.85, 0], highlight_idx=5)
        ln_c1 = _elbow_path([copy_ch.get_right(), [1.65, -1.0, 0], [1.65, -0.05, 0], child1.get_left()], GOLD, 4.0)
        ln_c2 = _elbow_path([copy_ch.get_right(), [1.65, -1.0, 0], [1.65, -1.85, 0], child2.get_left()], GOLD, 4.0)
        self.play(Create(ln_c1), Create(ln_c2), FadeIn(child1), FadeIn(child2), run_time=1.2)

        self.at("dna works the same way")
        # Cleanly fade out recipe cards and fade in horizontal DNA rows (X uses 9-letter SEQ_X_RAW to match s03)
        dna_ys = [1.0, -0.25, -1.50]
        row_x = make_dna_row("Species X", SEQ_X_RAW, dna_ys[0], x0=-2.5, step=0.72, tile_w=0.60, tile_h=0.62,
                             highlight_col=None, label_x=-5.25, label_size=28)
        row_y = make_dna_row("Species Y", SEQ_Y, dna_ys[1], x0=-2.5, step=0.72, tile_w=0.60, tile_h=0.62,
                             highlight_col=WORK_COL, label_x=-5.25, label_size=28)
        row_z = make_dna_row("Species Z", SEQ_Z, dna_ys[2], x0=-2.5, step=0.72, tile_w=0.60, tile_h=0.62,
                             highlight_col=WORK_COL, label_x=-5.25, label_size=28)
        recipe_all = VGroup(orig, copy_un, copy_ch, child1, child2, typo_glow, ln_un, ln_ch, ln_c1, ln_c2)
        self.play(FadeOut(recipe_all, shift=LEFT * 0.2), run_time=0.55)
        self.play(
            LaggedStart(
                FadeIn(row_x, shift=RIGHT * 0.2),
                FadeIn(row_y, shift=RIGHT * 0.2),
                FadeIn(row_z, shift=RIGHT * 0.2),
                lag_ratio=0.12,
            ),
            run_time=0.95,
        )

        self.at("shared changes")
        col_box = RoundedRectangle(
            corner_radius=0.10, width=0.80, height=2.12,
            stroke_color=GOLD, stroke_width=3.0, fill_opacity=0.0,
        ).move_to([row_y.tiles[WORK_COL].get_center()[0], (dna_ys[1] + dna_ys[2]) / 2, 0])
        col_box.layout_ok = True
        self.play(Create(col_box), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ SCENE 03
class S03HsAlign(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = schematic_tag()
        self.add(badge, stag)

        row_ys = [0.95, -0.30, -1.55]
        x0 = -2.55
        step = 0.72

        # Start staggered (unaligned): X missing gap at col 2, Y shifted left, Z shifted right
        row_x_lab = T("Species X", size=28, color=WHITE).move_to([-5.25, row_ys[0], 0], aligned_edge=LEFT)
        row_y_lab = T("Species Y", size=28, color=WHITE).move_to([-5.25, row_ys[1], 0], aligned_edge=LEFT)
        row_z_lab = T("Species Z", size=28, color=WHITE).move_to([-5.25, row_ys[2], 0], aligned_edge=LEFT)

        tiles_x = VGroup()
        for i, ch in enumerate(SEQ_X_RAW):
            col_i = i if i < GAP_COL else i + 1
            is_work = (col_i == WORK_COL)
            t = make_tile(ch, color=SLATE, w=0.60, h=0.62, fill_opacity=0.16, font_size=26, stroke_width=2.0)
            # Staggered initial position
            t.move_to([x0 + i * step + 0.35, row_ys[0], 0])
            tiles_x.add(t)

        tiles_y = VGroup()
        for i, ch in enumerate(SEQ_Y):
            c = GOLD if i == WORK_COL else SLATE
            t = make_tile(ch, color=c, w=0.60, h=0.62, fill_opacity=0.26 if c == GOLD else 0.16,
                          font_size=26, stroke_width=3.0 if c == GOLD else 2.0)
            t.move_to([x0 + i * step - 0.55, row_ys[1], 0])
            tiles_y.add(t)

        tiles_z = VGroup()
        for i, ch in enumerate(SEQ_Z):
            c = GOLD if i == WORK_COL else SLATE
            t = make_tile(ch, color=c, w=0.60, h=0.62, fill_opacity=0.26 if c == GOLD else 0.16,
                          font_size=26, stroke_width=3.0 if c == GOLD else 2.0)
            t.move_to([x0 + i * step + 0.55, row_ys[2], 0])
            tiles_z.add(t)

        self.add(row_x_lab, row_y_lab, row_z_lab, tiles_x, tiles_y, tiles_z)

        self.at("first scientists read")
        badge.hop_to(self, 1, run_time=0.6)

        self.at("an alignment lines up")
        align_tag = T("alignment", size=30, color=WHITE, weight=BOLD).move_to([0.9, 2.35, 0])
        anims = []
        # Y, Z, and X align to their corresponding columns (leaving col 2 open in X for the gap)
        for i, t in enumerate(tiles_y):
            anims.append(t.animate.move_to([x0 + i * step, row_ys[1], 0]))
        for i, t in enumerate(tiles_z):
            anims.append(t.animate.move_to([x0 + i * step, row_ys[2], 0]))
        for i, t in enumerate(tiles_x):
            col_i = i if i < GAP_COL else i + 1
            anims.append(t.animate.move_to([x0 + col_i * step, row_ys[0], 0]))
        self.play(*anims, FadeIn(align_tag, shift=DOWN * 0.15), run_time=1.4)

        self.at("each column compares one spot")
        work_x = x0 + WORK_COL * step
        col_frame = RoundedRectangle(
            corner_radius=0.10, width=0.80, height=3.45,
            stroke_color=WHITE, stroke_width=3.0, fill_opacity=0.0,
        ).move_to([work_x, -0.30, 0])
        col_frame.layout_ok = True
        self.play(Create(col_frame), run_time=0.8)

        self.at("gaps can mark")
        # Drop '-' gap tile directly into the open GAP_COL slot in X
        gap_tile = make_tile("-", color=WHITE, w=0.60, h=0.62, fill_opacity=0.20, font_size=30, stroke_width=2.6)
        gap_tile.move_to([x0 + GAP_COL * step, row_ys[0] + 0.85, 0])
        self.play(FadeIn(gap_tile, scale=1.05), gap_tile.animate.move_to([x0 + GAP_COL * step, row_ys[0], 0]), run_time=1.0)
        self.finish()


# ------------------------------------------------------------------ SCENE 04
class S04HsOutgroup(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = schematic_tag()
        self.add(badge, stag)

        x0 = -2.55
        step = 0.72
        row_ys = [1.20, 0.08, -1.04, -2.16]  # Outgroup, X, Y, Z (clear of level badge y >= 1.7)

        row_x = make_dna_row("Species X", SEQ_X, row_ys[1], x0=x0, step=step, tile_w=0.60, tile_h=0.62,
                             highlight_col=WORK_COL, label_x=-5.25, label_size=28)
        row_y = make_dna_row("Species Y", SEQ_Y, row_ys[2], x0=x0, step=step, tile_w=0.60, tile_h=0.62,
                             highlight_col=WORK_COL, label_x=-5.25, label_size=28)
        row_z = make_dna_row("Species Z", SEQ_Z, row_ys[3], x0=x0, step=step, tile_w=0.60, tile_h=0.62,
                             highlight_col=WORK_COL, label_x=-5.25, label_size=28)
        work_x = x0 + WORK_COL * step
        col_frame = RoundedRectangle(
            corner_radius=0.10, width=0.80, height=3.14,
            stroke_color=WHITE, stroke_width=3.0, fill_opacity=0.0,
        ).move_to([work_x, -1.04, 0])
        col_frame.layout_ok = True
        self.add(row_x, row_y, row_z, col_frame)

        self.at("add an outgroup")
        row_o = make_dna_row("Outgroup", SEQ_O, row_ys[0], x0=x0, step=step, tile_w=0.60, tile_h=0.62,
                             highlight_col=None, label_x=-5.25, label_size=28)
        new_frame = RoundedRectangle(
            corner_radius=0.10, width=0.80, height=4.26,
            stroke_color=WHITE, stroke_width=3.0, fill_opacity=0.0,
        ).move_to([work_x, -0.48, 0])
        new_frame.layout_ok = True
        self.play(
            FadeIn(row_o, shift=RIGHT * 0.35),
            Transform(col_frame, new_frame),
            run_time=1.0,
        )

        self.at("outside the group")
        out_tag = T("outside the group", size=24, color=WHITE)
        out_tag.move_to([x0 + 2.0 * step, row_ys[0] + 0.66, 0])
        self.play(FadeIn(out_tag, shift=DOWN * 0.1), run_time=0.6)

        self.at("starting letter")
        o_tile = row_o.tiles[WORK_COL]
        x_tile = row_x.tiles[WORK_COL]
        start_tag = T("possible starting letter", size=24, color=CYAN)
        start_tag.next_to(o_tile, UP, buff=0.18).shift(RIGHT * 1.1)
        if start_tag.get_right()[0] > 6.4:
            start_tag.align_to([6.4, 0, 0], RIGHT)
        self.play(
            FadeOut(out_tag),
            o_tile.box.animate.set_stroke(CYAN, 3.4).set_fill(CYAN, 0.28),
            o_tile.txt.animate.set_color(CYAN),
            x_tile.box.animate.set_stroke(CYAN, 3.4).set_fill(CYAN, 0.28),
            x_tile.txt.animate.set_color(CYAN),
            FadeIn(start_tag, shift=DOWN * 0.1),
            run_time=0.9,
        )

        self.at("y and z share g")
        y_tile = row_y.tiles[WORK_COL]
        z_tile = row_z.tiles[WORK_COL]
        d_br = DashedVMobject(
            ArcBetweenPoints(
                y_tile.get_right() + RIGHT * 0.12 + UP * 0.08,
                z_tile.get_right() + RIGHT * 0.12 + DOWN * 0.08,
                angle=-0.9, color=GOLD,
            ),
            num_dashes=8,
        )
        d_br.layout_ok = True
        sc_tag = T("shared change?", size=24, color=GOLD, weight=BOLD)
        sc_tag.next_to(d_br, RIGHT, buff=0.18)
        self.play(Create(d_br), FadeIn(sc_tag, shift=RIGHT * 0.15), run_time=0.9)
        self.finish()


# ------------------------------------------------------------------ SCENE 05
class S05HsScore(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = schematic_tag()
        wcol = make_worked_column(center=(4.75, -0.1, 0), scale=1.0)
        self.add(badge, stag, wcol)

        tree_yz = build_cladogram(topology="yz", order="xz_y", center=(-0.6, -0.2, 0),
                                  width=5.4, height=3.8, label_size=28, show_root_a=True)
        self.play(FadeIn(tree_yz, shift=RIGHT * 0.2), run_time=0.8)

        self.at("one change inherited by both")
        t_yz = make_tick(tree_yz.stem_change_pt, "A → G", GOLD, above=True, font_size=22)
        score_1 = T("1 change", size=30, color=GOLD, weight=BOLD).move_to([-0.6, -2.75, 0])
        self.play(Create(t_yz), FadeIn(score_1, shift=UP * 0.15), run_time=0.9)

        self.at("grouping x with y")
        cand1_grp = VGroup(tree_yz, t_yz, score_1)
        tree_xy = build_cladogram(topology="xy", order="xy_z", center=(-0.6, -0.2, 0),
                                  width=5.4, height=3.8, label_size=28, show_root_a=True)
        self.play(cand1_grp.animate.shift(LEFT * 8.0).set_opacity(0.0), run_time=0.6)
        self.remove(cand1_grp)
        self.play(FadeIn(tree_xy, shift=RIGHT * 0.25), run_time=0.7)

        self.at("at least two")
        pt_y_xy = np.array([(tree_xy.node_pts["newer"][0] + tree_xy.x_tip) / 2,
                            tree_xy.tip_pts["Species Y"][1], 0])
        pt_z_xy = np.array([(tree_xy.node_pts["older"][0] + tree_xy.x_tip) / 2,
                            tree_xy.tip_pts["Species Z"][1], 0])
        t_xy1 = make_tick(pt_y_xy, "A → G", GOLD, above=False, font_size=22)
        t_xy2 = make_tick(pt_z_xy, "A → G", GOLD, above=True, font_size=22)
        score_2 = T("at least 2 changes", size=30, color=GOLD, weight=BOLD).move_to([-0.6, -2.75, 0])
        self.play(Create(t_xy1), Create(t_xy2), FadeIn(score_2, shift=UP * 0.15), run_time=0.9)

        self.at("this column favors y with z")
        cand2_grp = VGroup(tree_xy, t_xy1, t_xy2, score_2)
        tree_win = build_cladogram(topology="yz", order="xz_y", center=(-0.6, -0.2, 0),
                                   width=5.8, height=4.2, label_size=30, show_root_a=True)
        win_lbl = T("proposed tree", size=30, color=WHITE, weight=BOLD).move_to([-0.6, 2.55, 0])
        self.play(FadeOut(cand2_grp), run_time=0.55)
        self.play(FadeIn(tree_win, scale=0.96), FadeIn(win_lbl, shift=DOWN * 0.1), run_time=0.8)

        self.at("thousands of columns")
        # Bounded horizontal scrolling alignment strip at right (4 rows: Out/X/Y/Z, columns scroll left)
        strip_clip = RoundedRectangle(corner_radius=0.12, width=2.55, height=3.66,
                                      stroke_color=SLATE, stroke_width=2.4, fill_color=SLATE, fill_opacity=0.12).move_to([4.95, -0.1, 0])
        strip_clip.layout_ok = True
        row_names_s = ["Out", "X", "Y", "Z"]
        step_y_s = 0.88
        top_y_s = -0.1 + 1.5 * step_y_s
        strip_labs = VGroup(*[
            T(nm, size=24, color=WHITE).move_to([3.52, top_y_s - r * step_y_s, 0], aligned_edge=RIGHT)
            for r, nm in enumerate(row_names_s)
        ])
        strip_hd = T("columns →", size=22, color=SLATE).next_to(strip_clip, UP, buff=0.16)
        self.play(FadeOut(wcol), FadeIn(strip_clip), FadeIn(strip_labs), FadeIn(strip_hd), run_time=0.4)

        rng = np.random.default_rng(11)
        letters = ["A", "C", "G", "T"]
        pool = [[letters[rng.integers(0, 4)] for _ in range(4)] for _ in range(20)]
        scroll = ValueTracker(0.0)
        x_left_in = strip_clip.get_left()[0] + 0.28
        x_right_in = strip_clip.get_right()[0] - 0.28
        n_vis = 6
        dx = (x_right_in - x_left_in) / (n_vis - 1)

        def _make_strip():
            g = VGroup()
            off = scroll.get_value()
            frac = off - int(off)
            for c in range(n_vis + 1):
                idx = int(c + off) % len(pool)
                x = x_left_in + (c - frac) * dx
                if x < x_left_in - 0.12 or x > x_right_in + 0.12:
                    continue
                if x_left_in + 0.06 <= x <= x_right_in - 0.06:
                    op = 1.0
                else:
                    op = max(0.0, 1.0 - max(x_left_in - x, x - x_right_in, 0.0) / 0.24)
                col_vals = pool[idx]
                for r in range(4):
                    m = M(col_vals[r], size=24, color=SLATE, weight=BOLD).move_to([x, top_y_s - r * step_y_s, 0]).set_opacity(op)
                    m.layout_ok = True
                    g.add(m)
            return g

        strip_live = always_redraw(_make_strip)
        self.add(strip_live)
        self.play(scroll.animate.set_value(8.0), run_time=3.4, rate_func=linear)
        strip_live.clear_updaters()
        self.play(FadeOut(strip_clip), FadeOut(strip_live), FadeOut(strip_labs), FadeOut(strip_hd), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ SCENE 06
class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = schematic_tag()
        tree = build_cladogram(topology="yz", order="xz_y", center=(-0.6, -0.2, 0),
                               width=5.8, height=4.2, label_size=30, show_root_a=False)
        lbl = T("proposed tree", size=28, color=WHITE, weight=BOLD).move_to([-0.6, 2.55, 0])
        self.add(badge, stag, tree, lbl)

        # Slide tree gently left
        self.play(
            tree.animate.shift(LEFT * 1.4),
            lbl.animate.shift(LEFT * 1.4),
            run_time=0.8,
        )

        # 1. Epidemiologist: schematic virus particle + tiny branching line
        def virus_icon():
            c = Circle(radius=0.52, stroke_color=WHITE, stroke_width=2.8, fill_color=SLATE, fill_opacity=0.22)
            spikes = VGroup()
            for ang in np.linspace(0, TAU, 8, endpoint=False):
                p1 = np.array([np.cos(ang) * 0.52, np.sin(ang) * 0.52, 0])
                p2 = np.array([np.cos(ang) * 0.74, np.sin(ang) * 0.74, 0])
                spikes.add(Line(p1, p2, color=WHITE, stroke_width=2.6))
                spikes.add(Dot(p2, radius=0.06, color=GOLD))
            tiny = make_mini_tree("yz", center=(0, -1.15, 0), w=1.0, h=0.65, stroke_color=SLATE, show_labels=False)
            lb = T("epidemiologist", size=28, color=WHITE).move_to([0, -1.85, 0])
            return VGroup(c, spikes, tiny, lb).move_to([3.9, -0.1, 0])

        # 2. Wildlife biologist: tagged field sample vial + tiny branching line
        def vial_icon():
            body = RoundedRectangle(corner_radius=0.14, width=0.66, height=1.25,
                                    stroke_color=WHITE, stroke_width=2.8, fill_color=TEAL, fill_opacity=0.18)
            cap = RoundedRectangle(corner_radius=0.06, width=0.76, height=0.24,
                                   stroke_color=SLATE, stroke_width=2.4, fill_color=SLATE, fill_opacity=0.55)
            cap.next_to(body, UP, buff=0.02)
            tag = Line(body.get_right() + LEFT * 0.02, body.get_right() + RIGHT * 0.42 + UP * 0.12,
                       color=GOLD, stroke_width=2.4)
            tag_box = Square(side_length=0.22, stroke_color=GOLD, stroke_width=2.0, fill_color=GOLD, fill_opacity=0.3)
            tag_box.move_to(body.get_right() + RIGHT * 0.50 + UP * 0.15)
            tiny = make_mini_tree("yz", center=(0, -1.15, 0), w=1.0, h=0.65, stroke_color=SLATE, show_labels=False)
            lb = T("wildlife biologist", size=28, color=WHITE).move_to([0, -1.85, 0])
            return VGroup(body, cap, tag, tag_box, tiny, lb).move_to([3.9, -0.1, 0])

        # 3. Botanist: pressed schematic leaf outline + tag
        def leaf_icon():
            leaf = VMobject(stroke_color=TEAL, stroke_width=3.0, fill_color=TEAL, fill_opacity=0.18)
            leaf.set_points_smoothly([
                [0, -0.65, 0], [0.46, -0.1, 0], [0.28, 0.48, 0], [0, 0.72, 0],
                [-0.28, 0.48, 0], [-0.46, -0.1, 0], [0, -0.65, 0],
            ])
            vein = Line([0, -0.68, 0], [0, 0.58, 0], color=WHITE, stroke_width=2.2)
            tiny = make_mini_tree("yz", center=(0, -1.15, 0), w=1.0, h=0.65, stroke_color=SLATE, show_labels=False)
            lb = T("botanist", size=28, color=WHITE).move_to([0, -1.85, 0])
            return VGroup(leaf, vein, tiny, lb).move_to([3.9, -0.1, 0])

        self.at("epidemiologists")
        v_ic = virus_icon()
        self.play(FadeIn(v_ic, scale=0.9), run_time=0.55)

        self.at("wildlife biologists")
        f_ic = vial_icon()
        self.play(FadeOut(v_ic), run_time=0.35)
        self.play(FadeIn(f_ic, scale=0.9), run_time=0.55)

        self.at("botanists")
        b_ic = leaf_icon()
        self.play(FadeOut(f_ic), run_time=0.35)
        self.play(FadeIn(b_ic, scale=0.9), run_time=0.55)

        self.wait(1.4)
        self.play(
            FadeOut(b_ic),
            tree.animate.shift(RIGHT * 1.4),
            lbl.animate.shift(RIGHT * 1.4),
            run_time=0.8,
        )
        self.finish()


# ------------------------------------------------------------------ SCENE 07
class S07ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = schematic_tag()
        tree = build_cladogram(topology="yz", order="xz_y", center=(-0.2, -0.2, 0),
                               width=6.2, height=4.4, label_size=30, dim_outgroup=True)
        lbl = T("proposed tree", size=30, color=WHITE, weight=BOLD).move_to([-0.2, 2.75, 0])
        self.add(badge, stag, tree, lbl)

        self.at("the tips show")
        badge.hop_to(self, 2, run_time=0.6)
        tip_dots = VGroup(*[Dot(pt, radius=0.12, color=WHITE) for pt in tree.tip_pts.values()])
        self.play(*[FadeIn(d, scale=1.5) for d in tip_dots], run_time=0.5)
        self.play(*[d.animate.scale(0.6).set_opacity(0.0) for d in tip_dots], run_time=0.6)
        self.remove(tip_dots)

        self.at("each fork or node")
        node_glow = VGroup(*[Circle(radius=0.22, stroke_color=WHITE, stroke_width=3.6).move_to(pt)
                             for pt in tree.node_pts.values()])
        node_lbl = T("node = ancestral population", size=28, color=WHITE).move_to([0.2, -3.0, 0])
        self.play(*[FadeIn(c, scale=0.75) for c in node_glow], FadeIn(node_lbl, shift=UP * 0.12), run_time=0.9)

        self.at("y and z share a newer node")
        self.play(FadeOut(node_glow), FadeOut(node_lbl), run_time=0.35)
        older_ring = Circle(radius=0.26, stroke_color=WHITE, stroke_width=4.0).move_to(tree.node_pts["older"])
        older_lbl = T("older node", size=26, color=WHITE, weight=BOLD).next_to(older_ring, UL, buff=0.16)
        trace_stem = _elbow_path(
            [tree.node_pts["older"], [tree.node_pts["older"][0], tree.node_pts["newer"][1], 0],
             tree.node_pts["newer"]],
            WHITE, 6.2,
        )
        newer_ring = Circle(radius=0.26, stroke_color=WHITE, stroke_width=4.0).move_to(tree.node_pts["newer"])
        newer_lbl = T("newer node", size=24, color=WHITE, weight=BOLD).move_to(
            [(tree.node_pts["older"][0] + tree.node_pts["newer"][0]) / 2,
             tree.node_pts["newer"][1] - 0.52, 0]
        )
        self.play(Create(older_ring), FadeIn(older_lbl), run_time=0.6)
        self.play(Create(trace_stem), Create(newer_ring), FadeIn(newer_lbl), run_time=1.0)

        self.at("closer relatives")
        p_z = tree.labels["Species Z"].get_right() + RIGHT * 0.18
        p_y = tree.labels["Species Y"].get_right() + RIGHT * 0.18
        br = BraceBetweenPoints(p_z, p_y, direction=RIGHT, color=WHITE)
        br.layout_ok = True
        rel_lbl = T("closer\nrelatives", size=26, color=WHITE, weight=BOLD).next_to(br, RIGHT, buff=0.18)
        self.play(Create(br), FadeIn(rel_lbl, shift=RIGHT * 0.12), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ SCENE 08
class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = schematic_tag()
        tree = build_cladogram(topology="yz", order="xz_y", center=(-0.2, -0.35, 0),
                               width=6.2, height=4.3, label_size=30, dim_outgroup=True)
        self.add(badge, stag, tree)

        self.at("watch y and z")
        pivot_c = tree.node_pts["newer"]
        pivot_arc = Arc(radius=0.45, start_angle=-0.9, angle=1.8, arc_center=pivot_c,
                        color=WHITE, stroke_width=3.6).add_tip(tip_length=0.18, tip_width=0.16)
        pivot_arc.layout_ok = True
        self.play(Create(pivot_arc), run_time=0.6)

        self.at("turn around their shared node")
        tree_turned = build_cladogram(topology="yz", order="xy_z", center=(-0.2, -0.35, 0),
                                      width=6.2, height=4.3, label_size=30, dim_outgroup=True)
        # Swap the Y and Z tip positions cleanly keeping labels attached to their branches
        self.play(
            FadeOut(pivot_arc),
            Transform(tree.branches["t2"], tree_turned.branches["t3"]),
            Transform(tree.branches["t3"], tree_turned.branches["t2"]),
            tree.labels["Species Z"].animate.move_to(tree_turned.labels["Species Z"]),
            tree.labels["Species Y"].animate.move_to(tree_turned.labels["Species Y"]),
            run_time=1.4,
        )

        self.at("is y closer to x now")
        q_box = RoundedRectangle(corner_radius=0.14, width=6.4, height=0.84,
                                 stroke_color=WHITE, stroke_width=3.0, fill_color=CANVAS, fill_opacity=0.92)
        q_box.move_to([0.3, 2.72, 0])
        q_txt = T("Is Y closer to X now?", size=32, color=WHITE, weight=BOLD).move_to(q_box)
        q_card = VGroup(q_box, q_txt)
        self.play(FadeIn(q_card, shift=DOWN * 0.15), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ SCENE 09
class S09Pause(PredictPause):
    QUESTION = "Is Y closer to X now?"
    SECONDS = 4.5

    def construct(self):
        stag = schematic_tag()
        tree = build_cladogram(topology="yz", order="xy_z", center=(-0.2, -0.35, 0),
                               width=6.2, height=4.3, label_size=30, dim_outgroup=True)
        q_box = RoundedRectangle(corner_radius=0.14, width=6.4, height=0.84,
                                 stroke_color=WHITE, stroke_width=3.0, fill_color=CANVAS, fill_opacity=0.92)
        q_box.move_to([0.3, 2.72, 0])
        q_txt = T(self.QUESTION, size=32, color=WHITE, weight=BOLD).move_to(q_box)

        bar_bg = Line([q_box.get_left()[0], q_box.get_bottom()[1] - 0.16, 0],
                      [q_box.get_right()[0], q_box.get_bottom()[1] - 0.16, 0],
                      color=SLATE, stroke_width=4.0)
        prog = ValueTracker(0.0)
        bar_fg = always_redraw(lambda: Line(
            bar_bg.get_start(),
            bar_bg.get_start() + (bar_bg.get_end() - bar_bg.get_start()) * max(0.005, prog.get_value()),
            color=WHITE, stroke_width=5.5,
        ))
        bar_bg.layout_ok = True
        bar_fg.layout_ok = True

        # Soft alternating rings on older and newer nodes
        r_old = Circle(radius=0.28, stroke_color=WHITE, stroke_width=3.0).move_to(tree.node_pts["older"])
        r_new = Circle(radius=0.28, stroke_color=WHITE, stroke_width=3.0).move_to(tree.node_pts["newer"])
        r_old.layout_ok = True
        r_new.layout_ok = True

        def _pulse_old(m, dt):
            t = prog.get_value() * self.SECONDS
            m.set_stroke(opacity=0.2 + 0.7 * max(0.0, np.sin(t * 2.8)))

        def _pulse_new(m, dt):
            t = prog.get_value() * self.SECONDS
            m.set_stroke(opacity=0.2 + 0.7 * max(0.0, -np.sin(t * 2.8)))

        r_old.add_updater(_pulse_old)
        r_new.add_updater(_pulse_new)

        self.add(stag, tree, q_box, q_txt, bar_bg, bar_fg, r_old, r_new)
        self.play(prog.animate.set_value(1.0), run_time=self.SECONDS, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ SCENE 10
class S10ColReveal(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = schematic_tag()
        tree = build_cladogram(topology="yz", order="xy_z", center=(-0.2, -0.35, 0),
                               width=6.2, height=4.3, label_size=30, dim_outgroup=True)
        q_box = RoundedRectangle(corner_radius=0.14, width=6.4, height=0.84,
                                 stroke_color=WHITE, stroke_width=3.0, fill_color=CANVAS, fill_opacity=0.92)
        q_box.move_to([0.3, 2.72, 0])
        q_txt = T("Is Y closer to X now?", size=32, color=WHITE, weight=BOLD).move_to(q_box)
        self.add(badge, stag, tree, q_box, q_txt)

        # Swap immediately on "No" (words.json transcribed it as "Now," at 0.0)
        no_txt = T("No", size=38, color=WHITE, weight=BOLD).move_to(q_box)
        self.play(swap(q_txt, no_txt, run_time=0.6))

        self.at("trace y and z back")
        p_y = tree.tip_pts["Species Y"]
        p_z = tree.tip_pts["Species Z"]
        p_new = tree.node_pts["newer"]
        p_old = tree.node_pts["older"]

        tr_y = _elbow_path([p_y, [p_new[0], p_y[1], 0], p_new], WHITE, 6.5)
        tr_z = _elbow_path([p_z, [p_new[0], p_z[1], 0], p_new], WHITE, 6.5)
        new_ring = Circle(radius=0.26, stroke_color=WHITE, stroke_width=4.0).move_to(p_new)
        new_lbl = T("newer node", size=24, color=WHITE, weight=BOLD).move_to(
            [(p_old[0] + p_new[0]) / 2, p_new[1] - 0.52, 0]
        )
        self.play(Create(tr_y), Create(tr_z), Create(new_ring), FadeIn(new_lbl), run_time=1.3)

        self.at("still newer")
        tr_stem = _elbow_path([p_new, [p_old[0], p_new[1], 0], p_old], WHITE, 6.5)
        old_ring = Circle(radius=0.26, stroke_color=WHITE, stroke_width=4.0).move_to(p_old)
        old_lbl = T("older node", size=26, color=WHITE, weight=BOLD).next_to(old_ring, UL, buff=0.16)
        self.play(Create(tr_stem), Create(old_ring), FadeIn(old_lbl), run_time=1.1)
        self.finish()


# ------------------------------------------------------------------ SCENE 11
class S11GradTraps(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = schematic_tag()
        wcol = make_worked_column(center=(5.0, -0.1, 0), scale=0.98)
        tree_yz = build_cladogram(topology="yz", order="xz_y", center=(-0.5, -0.25, 0),
                                  width=5.4, height=3.8, label_size=28, show_root_a=True)
        lbl_prop = T("proposed tree", size=28, color=WHITE, weight=BOLD).move_to([-0.5, 2.50, 0])
        self.add(badge, stag, wcol, tree_yz, lbl_prop)

        self.at("what could fool")
        badge.hop_to(self, 3, run_time=0.6)

        self.at("gained g separately")
        tree_alt = build_cladogram(topology="xy", order="xy_z", center=(-0.5, -0.25, 0),
                                   width=5.4, height=3.8, label_size=28, show_root_a=True)
        pt_y = np.array([(tree_alt.node_pts["newer"][0] + tree_alt.x_tip) / 2,
                         tree_alt.tip_pts["Species Y"][1], 0])
        pt_z = np.array([(tree_alt.node_pts["older"][0] + tree_alt.x_tip) / 2,
                         tree_alt.tip_pts["Species Z"][1], 0])
        tk1 = make_tick(pt_y, "A → G", GOLD, above=False, font_size=22)
        tk2 = make_tick(pt_z, "A → G", GOLD, above=True, font_size=22)
        sep_tag = boxed_label("separate gains", CORAL, size=24, fill_opacity=0.14).move_to([-0.5, -2.85, 0])
        self.play(FadeOut(tree_yz), FadeOut(lbl_prop), run_time=0.4)
        self.play(FadeIn(tree_alt), Create(tk1), Create(tk2), FadeIn(sep_tag), run_time=0.9)

        self.at("mimicking one shared change")
        alt_grp = VGroup(tree_alt, tk1, tk2, sep_tag)
        t_alt_s = build_cladogram(topology="xy", order="xy_z", center=(-2.65, -0.35, 0),
                                  width=3.6, height=2.55, label_size=22, show_root_a=True, short_labels=True)
        pt_y_s = np.array([(t_alt_s.node_pts["newer"][0] + t_alt_s.x_tip) / 2,
                           t_alt_s.tip_pts["Y"][1], 0])
        pt_z_s = np.array([(t_alt_s.node_pts["older"][0] + t_alt_s.x_tip) / 2,
                           t_alt_s.tip_pts["Z"][1], 0])
        tk1_s = make_tick(pt_y_s, "A→G", GOLD, above=False, font_size=22)
        tk2_s = make_tick(pt_z_s, "A→G", GOLD, above=False, font_size=22)
        sep_s = boxed_label("separate gains", CORAL, size=22, fill_opacity=0.16).move_to([-2.65, -2.75, 0])
        alt_s_grp = VGroup(t_alt_s, tk1_s, tk2_s, sep_s)

        t_yz_s = build_cladogram(topology="yz", order="xz_y", center=(1.55, -0.35, 0),
                                 width=3.6, height=2.55, label_size=22, show_root_a=True, short_labels=True)
        tk_s = make_tick(t_yz_s.stem_change_pt, "A→G", GOLD, above=True, font_size=22)
        self.play(FadeOut(alt_grp), run_time=0.35)
        self.play(FadeIn(alt_s_grp), FadeIn(t_yz_s), Create(tk_s), run_time=0.75)

        self.at("letter may have changed")
        self.play(FadeOut(alt_s_grp), FadeOut(t_yz_s), FadeOut(tk_s), run_time=0.4)
        # Keep main proposed tree shifted cleanly left so right column x in [0.9..3.6] is open
        tree_yz_L = build_cladogram(topology="yz", order="xz_y", center=(-2.35, -0.25, 0),
                                    width=4.6, height=3.8, label_size=26, show_root_a=True)
        lbl_prop_L = T("proposed tree", size=28, color=WHITE, weight=BOLD).move_to([-2.35, 2.40, 0])
        self.play(FadeIn(tree_yz_L), FadeIn(lbl_prop_L), run_time=0.5)
        out_ring = Circle(radius=0.48, stroke_color=CORAL, stroke_width=4.0).move_to(wcol.tiles[0])
        out_ring.layout_ok = True
        out_q = T("?", size=30, color=CORAL, weight=BOLD).next_to(out_ring, LEFT, buff=0.65)
        self.play(Create(out_ring), FadeIn(out_q), run_time=0.7)

        self.at("gene trees can also disagree")
        self.play(FadeOut(out_ring), FadeOut(out_q), run_time=0.35)
        gene_bad = make_mini_tree("xy", center=(2.45, -0.55, 0), w=1.65, h=1.25,
                                  stroke_color=WHITE, outline_color=CORAL, label_size=22)
        gene_bad_lbl = T("gene tree", size=24, color=CORAL).next_to(gene_bad, UP, buff=0.18)
        self.play(FadeIn(gene_bad, scale=0.9), FadeIn(gene_bad_lbl), run_time=0.7)

        self.at("check several")
        self.play(FadeOut(gene_bad), FadeOut(gene_bad_lbl), run_time=0.35)
        # 3 outgroups panel cleanly centered in open gap x = 2.45
        o_panel = VGroup()
        for i, (ch, col, ok) in enumerate([("A", CYAN, True), ("A", CYAN, True), ("G", GOLD, False)]):
            tl = make_tile(ch, color=col, w=0.62, h=0.62, fill_opacity=0.26, font_size=26)
            tl.move_to([1.95, 0.85 - i * 0.90, 0])
            o_panel.add(tl)
            if ok:
                ck = make_check(TEAL, 0.28).next_to(tl, RIGHT, buff=0.22)
                o_panel.add(ck)
            else:
                cr = SurroundingRectangle(tl, color=CORAL, stroke_width=3.0, buff=0.07, corner_radius=0.08)
                cr.layout_ok = True
                cl = T("changed?", size=22, color=CORAL).next_to(cr, RIGHT, buff=0.16)
                o_panel.add(cr, cl)
        o_hd = T("outgroups", size=24, color=WHITE, weight=BOLD).next_to(o_panel, UP, buff=0.20)
        self.play(FadeIn(o_hd), FadeIn(o_panel), run_time=0.8)

        self.at("and many genes")
        self.play(FadeOut(o_hd), FadeOut(o_panel), run_time=0.35)
        tally = VGroup()
        seq_genes = ["yz", "yz", "xy", "yz"]
        g_cur = None
        for idx, grp_type in enumerate(seq_genes):
            gt = make_mini_tree(grp_type, center=(2.45, -0.55, 0), w=1.65, h=1.25,
                                stroke_color=WHITE,
                                outline_color=TEAL if grp_type == "yz" else CORAL,
                                label_size=22)
            if g_cur is not None:
                self.play(FadeOut(g_cur), run_time=0.18)
            self.play(FadeIn(gt, scale=0.92), run_time=0.28)
            g_cur = gt
            if grp_type == "yz":
                ck = make_check(TEAL, 0.26).move_to(
                    [tree_yz_L.node_pts["newer"][0] - 0.55 + len(tally) * 0.38,
                     tree_yz_L.node_pts["newer"][1] + 0.55, 0]
                )
                tally.add(ck)
                self.play(FadeIn(ck, scale=1.3), run_time=0.22)
            else:
                self.wait(0.35)

        self.at("agreement supports")
        yz_glow = Circle(radius=0.28, stroke_color=TEAL, stroke_width=4.8,
                         fill_color=TEAL, fill_opacity=0.24).move_to(tree_yz_L.node_pts["newer"])
        yz_glow.layout_ok = True
        self.play(Create(yz_glow), run_time=0.6)

        self.at("conflict flags uncertainty")
        g_conflict = make_mini_tree("xy", center=(2.45, -0.55, 0), w=1.65, h=1.25,
                                    stroke_color=WHITE, outline_color=CORAL, label_size=22)
        unc = T("uncertain", size=24, color=CORAL, weight=BOLD).next_to(g_conflict, UP, buff=0.18)
        self.play(FadeOut(g_cur), FadeIn(g_conflict, scale=0.92), FadeIn(unc), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ SCENE 12
class S12GradSupport(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = schematic_tag()
        tree = build_cladogram(topology="yz", order="xz_y", center=(4.15, 0.25, 0),
                               width=4.0, height=3.3, label_size=24, short_labels=True)
        self.add(badge, stag, tree)

        # Compact 8-column alignment at left (x from -5.75 to -2.1)
        x0 = -5.70
        step = 0.48
        top_y = 1.12
        row_step = 0.48
        orig_cols = VGroup()
        for c_idx, col_vals in enumerate(BOOT_COLS):
            cg = VGroup()
            for r_idx, ch in enumerate(col_vals):
                col = GOLD if (c_idx in (2, 4) and ch == "G") else (CYAN if (c_idx in (2, 4) and ch == "A") else SLATE)
                tl = make_tile(ch, color=col, w=0.42, h=0.44, fill_opacity=0.26, font_size=22, stroke_width=1.8)
                tl.move_to([x0 + c_idx * step, top_y - r_idx * row_step, 0])
                cg.add(tl)
            orig_cols.add(cg)

        orig_lbl = T("original columns", size=24, color=WHITE).move_to([x0 + 3.5 * step, top_y + 0.56, 0])
        self.play(FadeIn(orig_lbl), FadeIn(orig_cols), run_time=0.8)

        self.at("redraw the same number")
        # Fixed-seed draw with replacement: ensure col 4 appears twice and col 6 is omitted
        draw_idx = [0, 4, 1, 2, 4, 3, 5, 7]
        boot_y0 = -1.78
        boot_cols = VGroup()
        for j, ci in enumerate(draw_idx):
            cg = orig_cols[ci].copy()
            cg.move_to([x0 + j * step, boot_y0 - 1.5 * row_step, 0])
            boot_cols.add(cg)
        boot_lbl = T("resampled columns", size=24, color=WHITE).move_to([x0 + 3.5 * step, boot_y0 + 0.52, 0])
        self.play(FadeIn(boot_lbl), LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in boot_cols], lag_ratio=0.08),
                  run_time=1.3)

        self.at("allowing repeats")
        rep1 = SurroundingRectangle(boot_cols[1], color=WHITE, stroke_width=2.8, buff=0.03, corner_radius=0.06)
        rep2 = SurroundingRectangle(boot_cols[4], color=WHITE, stroke_width=2.8, buff=0.03, corner_radius=0.06)
        rep1.layout_ok = True
        rep2.layout_ok = True
        self.play(Create(rep1), Create(rep2), orig_cols[6].animate.set_opacity(0.28), run_time=0.8)

        self.at("rebuild the tree each time")
        checks = VGroup()
        rep_pos = np.array([0.45, 0.20, 0])
        rep_tree = None
        for k in range(4):
            rt = make_mini_tree("yz", center=rep_pos, w=1.45, h=1.05, stroke_color=WHITE, outline_color=TEAL, label_size=22)
            if rep_tree is not None:
                self.play(FadeOut(rep_tree), run_time=0.18)
            self.play(FadeIn(rt, scale=0.92), run_time=0.30)
            rep_tree = rt
            ck = make_check(TEAL, 0.24).move_to([0.45 + (k - 1.5) * 0.38, -1.05, 0])
            checks.add(ck)
            self.play(FadeIn(ck, scale=1.25), run_time=0.22)

        self.at("support is how often")
        sup_lbl = T("support", size=28, color=WHITE, weight=BOLD).next_to(checks, DOWN, buff=0.20)
        self.play(FadeIn(sup_lbl), run_time=0.6)

        self.at("rare returns")
        self.play(FadeOut(checks), FadeOut(sup_lbl), FadeOut(rep_tree), run_time=0.35)
        low_ck = make_check(CORAL, 0.28).move_to([0.45, -0.95, 0])
        low_lbl = T("low support", size=26, color=CORAL, weight=BOLD).next_to(low_ck, DOWN, buff=0.20)
        self.play(FadeIn(low_ck), FadeIn(low_lbl), run_time=0.7)

        self.at("poor dna change rules")
        self.play(FadeOut(low_ck), FadeOut(low_lbl), FadeOut(rep1), FadeOut(rep2),
                  orig_cols[6].animate.set_opacity(1.0), run_time=0.35)
        poor_tag = boxed_label("poor rules", CORAL, size=24, fill_opacity=0.18).move_to([0.45, 1.55, 0])
        self.play(FadeIn(poor_tag), run_time=0.5)

        wrong_checks = VGroup()
        rep_tree = None
        for k in range(4):
            rt = make_mini_tree("xy", center=rep_pos, w=1.45, h=1.05, stroke_color=WHITE, outline_color=CORAL, label_size=22)
            if rep_tree is not None:
                self.play(FadeOut(rep_tree), run_time=0.14)
            self.play(FadeIn(rt, scale=0.92), run_time=0.22)
            rep_tree = rt
            ck = make_check(CORAL, 0.24).move_to([0.45 + (k - 1.5) * 0.38, -1.05, 0])
            wrong_checks.add(ck)
            self.play(FadeIn(ck, scale=1.2), run_time=0.16)

        hi_lbl = T("high support", size=26, color=WHITE, weight=BOLD).next_to(wrong_checks, DOWN, buff=0.20)
        warn_lbl = T("possible wrong\ngrouping", size=24, color=CORAL, weight=BOLD,
                     line_spacing=0.85).next_to(hi_lbl, DOWN, buff=0.16)
        self.play(FadeIn(hi_lbl), FadeIn(warn_lbl), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ SCENE 13
class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = schematic_tag()
        tree = build_cladogram(topology="yz", order="xz_y", center=(-0.4, -0.2, 0),
                               width=5.6, height=4.0, label_size=28)
        self.add(badge, stag, tree)

        self.play(tree.animate.shift(LEFT * 1.8), run_time=0.75)

        self.at("domains of life")
        # Sequence-comparison icon + 3 separate group markers (NO connecting lines)
        rows = VGroup(*[
            M(s, size=22, color=SLATE) for s in ["CTAGCA", "CTAGCG", "CTAGCG"]
        ]).arrange(DOWN, buff=0.08)
        groups = VGroup(
            boxed_label("Bacteria", WHITE, size=22, pad=0.14),
            boxed_label("Archaea", WHITE, size=22, pad=0.14),
            boxed_label("Eukarya", WHITE, size=22, pad=0.14),
        ).arrange(DOWN, buff=0.14)
        dom_tag = T("domains of life", size=26, color=WHITE, weight=BOLD)
        dom = VGroup(dom_tag, rows, groups).arrange(DOWN, buff=0.22).move_to([3.85, -0.1, 0])
        self.play(FadeIn(dom, scale=0.92), run_time=0.6)

        self.at("regrouping molting animals")
        self.play(FadeOut(dom), run_time=0.3)
        stem_m = _elbow_path([[2.7, -0.1, 0], [3.9, -0.1, 0]], TEAL, 6.0)
        br_m1 = _elbow_path([[3.9, -0.1, 0], [3.9, 0.55, 0], [4.9, 0.55, 0]], WHITE, 4.0)
        br_m2 = _elbow_path([[3.9, -0.1, 0], [3.9, -0.75, 0], [4.9, -0.75, 0]], WHITE, 4.0)
        nd_m = _node_ring([3.9, -0.1, 0], stroke_color=TEAL, radius=0.12)
        molt_tag = T("molting animals", size=28, color=WHITE, weight=BOLD).move_to([3.85, -1.45, 0])
        molt = VGroup(stem_m, br_m1, br_m2, nd_m, molt_tag)
        self.play(FadeIn(molt, scale=0.92), run_time=0.6)

        self.at("uniting mosses")
        self.play(FadeOut(molt), run_time=0.3)
        stem_b = _elbow_path([[2.7, 0.0, 0], [4.8, 0.0, 0]], TEAL, 7.0)
        nd_b = _node_ring([4.8, 0.0, 0], stroke_color=TEAL, radius=0.14)
        moss_tag = T("mosses, liverworts,\nhornworts", size=26, color=WHITE, weight=BOLD,
                     line_spacing=0.85).move_to([3.85, -1.05, 0])
        moss = VGroup(stem_b, nd_b, moss_tag)
        self.play(FadeIn(moss, scale=0.92), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ SCENE 14
class S14Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = schematic_tag()
        tree = build_cladogram(topology="yz", order="xz_y", center=(4.1, -0.15, 0),
                               width=3.8, height=3.8, label_size=26, dim_outgroup=True, short_labels=True)
        lbl = T("proposed tree", size=26, color=WHITE, weight=BOLD).move_to([3.9, 2.35, 0])
        self.add(badge, stag, tree, lbl)

        lad = HopLadder(
            [{"level": lv} for lv in LEVEL_NAMES],
            here=3, x=-5.85, y_bottom=-2.45, spacing=1.42, text_w=6.5,
            hex_h=0.62, level_size=22, title_size=24, note_size=22,
        )

        # Highlight Y-Z shared node and path back to older node
        trace = _elbow_path(
            [tree.node_pts["older"], [tree.node_pts["older"][0], tree.node_pts["newer"][1], 0],
             tree.node_pts["newer"]],
            WHITE, 5.8,
        )
        yz_ring = Circle(radius=0.22, stroke_color=WHITE, stroke_width=3.8).move_to(tree.node_pts["newer"])
        yz_ring.layout_ok = True

        self.at("shared")
        r0 = lad.fill(0, RUNG_TITLES[0])
        self.play(FadeOut(badge), run_time=0.25)
        self.play(FadeIn(lad), Create(trace), Create(yz_ring), run_time=0.55)
        self.play(FadeIn(r0, shift=UP * 0.06), run_time=0.5)

        self.at("changes")
        r1 = lad.fill(1, RUNG_TITLES[1])
        self.play(FadeIn(r1, shift=UP * 0.06), run_time=0.55)

        self.at("scientists")
        r2 = lad.fill(2, RUNG_TITLES[2])
        self.play(FadeIn(r2, shift=UP * 0.06), run_time=0.55)

        self.at("which")
        r3 = lad.fill(3, RUNG_TITLES[3])
        self.play(FadeIn(r3, shift=UP * 0.06), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ SCENE 15
class S15End(EndCard):
    LINE = "Shared inherited changes let scientists estimate\nwhich species are each other's closest relatives."
