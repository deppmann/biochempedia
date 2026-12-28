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
        badge = level_badge(0)
        stag = schematic_tag()
        self.add(stag)

        # Left third: three identical sample cards stacked cleanly below the level badge
        card_ys = [0.95, -0.35, -1.65]
        names = ["Species X", "Species Y", "Species Z"]
        cards = VGroup()
        for i, (nm, y) in enumerate(zip(names, card_ys)):
            rect = RoundedRectangle(
                corner_radius=0.14, width=3.1, height=1.02,
                stroke_color=WHITE, stroke_width=2.6, fill_color=SLATE, fill_opacity=0.10,
            ).move_to([-4.35, y, 0])
            lab = T(nm, size=28, color=WHITE, weight=BOLD).move_to(rect.get_left() + RIGHT * 1.10)
            # Identical gray geometric trait badge on X and Y; different shape on Z
            if i < 2:
                trait = Square(side_length=0.36, stroke_color=SLATE, stroke_width=2.6,
                               fill_color=SLATE, fill_opacity=0.38)
            else:
                trait = RegularPolygon(n=3, radius=0.24, stroke_color=SLATE, stroke_width=2.6,
                                       fill_color=SLATE, fill_opacity=0.38)
            trait.move_to(rect.get_right() + LEFT * 0.48)
            card = VGroup(rect, lab, trait)
            card.rect = rect
            card.trait = trait
            cards.add(card)

        self.play(
            FadeIn(badge),
            LaggedStart(*[FadeIn(c, shift=RIGHT * 0.22) for c in cards], lag_ratio=0.16),
            run_time=1.0,
        )

        self.at("look alike")
        br_xy = BraceBetweenPoints(
            cards[0].get_right() + RIGHT * 0.16 + UP * 0.16,
            cards[1].get_right() + RIGHT * 0.16 + DOWN * 0.16,
            direction=RIGHT, color=WHITE,
        ).set_stroke(opacity=0.70).set_fill(opacity=0.70)
        br_xy.layout_ok = True
        similar_tag = T("similar look", size=24, color=WHITE).next_to(br_xy, RIGHT, buff=0.18)
        self.play(Create(br_xy), FadeIn(similar_tag, shift=RIGHT * 0.14), run_time=0.75)

        self.at("which share a more recent ancestor")
        # Simple 3-leaf rooted rectangular cladogram: tips top-to-bottom Species X, Species Z, Species Y
        y_x, y_z, y_y = 1.00, -0.30, -1.60
        y_yz = (y_z + y_y) / 2.0
        y_root = (y_x + y_yz) / 2.0
        x_root_in, x_root, x_yz, x_tip, x_lbl = -0.55, 0.45, 2.05, 3.25, 3.52

        p_root = np.array([x_root, y_root, 0.0])
        p_yz = np.array([x_yz, y_yz, 0.0])

        b_root_in = _elbow_path([[x_root_in, y_root, 0.0], p_root], SLATE, 5.6)
        b_x = _elbow_path([p_root, [x_root, y_x, 0.0], [x_tip, y_x, 0.0]], SLATE, 5.6)
        b_yz_stem = _elbow_path([p_root, [x_root, y_yz, 0.0], p_yz], SLATE, 5.6)
        b_z = _elbow_path([p_yz, [x_yz, y_z, 0.0], [x_tip, y_z, 0.0]], SLATE, 5.6)
        b_y = _elbow_path([p_yz, [x_yz, y_y, 0.0], [x_tip, y_y, 0.0]], SLATE, 5.6)
        tree_branches = VGroup(b_root_in, b_x, b_yz_stem, b_z, b_y)

        ring_root = _node_ring(p_root, stroke_color=SLATE, radius=0.12, stroke_width=3.6)
        ring_yz = _node_ring(p_yz, stroke_color=SLATE, radius=0.12, stroke_width=3.6)

        lbl_x = T("Species X", size=30, color=WHITE, weight=BOLD).move_to([x_lbl, y_x, 0.0], aligned_edge=LEFT)
        lbl_z = T("Species Z", size=30, color=WHITE, weight=BOLD).move_to([x_lbl, y_z, 0.0], aligned_edge=LEFT)
        lbl_y = T("Species Y", size=30, color=WHITE, weight=BOLD).move_to([x_lbl, y_y, 0.0], aligned_edge=LEFT)
        tree_labels = VGroup(lbl_x, lbl_z, lbl_y)

        self.play(FadeOut(br_xy), FadeOut(similar_tag), run_time=0.45)
        self.play(
            Create(tree_branches),
            FadeIn(ring_root), FadeIn(ring_yz),
            LaggedStart(*[FadeIn(lb, shift=RIGHT * 0.14) for lb in tree_labels], lag_ratio=0.10),
            run_time=1.4,
        )

        self.at("phylogenetic inference shows that as a phylogenetic tree")
        tree_heading = T("phylogenetic tree", size=32, color=WHITE, weight=BOLD).move_to([2.2, 2.05, 0.0])
        method_tag = T("method: phylogenetic inference", size=24, color=WHITE).move_to([2.2, -2.55, 0.0])
        yz_pulse = Circle(radius=0.25, stroke_color=WHITE, stroke_width=4.0).move_to(p_yz)
        yz_pulse.layout_ok = True
        closer_tag = T("closer ancestor", size=24, color=WHITE, weight=BOLD).next_to(p_yz, DL, buff=0.24)
        self.play(
            FadeIn(tree_heading, shift=DOWN * 0.12),
            FadeIn(method_tag, shift=UP * 0.12),
            Create(yz_pulse),
            FadeIn(closer_tag, shift=UP * 0.10),
            run_time=0.95,
        )
        self.play(yz_pulse.animate.scale(1.35).set_stroke(opacity=0.25), run_time=0.65)
        self.play(yz_pulse.animate.scale(1.0 / 1.35).set_stroke(opacity=0.95), run_time=0.65)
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

        def recipe_card(title, prefix, typo_ch, suffix, center, highlight=False, w=2.45, h=1.02):
            rect = RoundedRectangle(
                corner_radius=0.12, width=w, height=h,
                stroke_color=SLATE, stroke_width=2.6, fill_color=SLATE, fill_opacity=0.14,
            ).move_to(center)
            hd = T(title, size=22, color=WHITE).move_to(rect.get_top() + DOWN * 0.27)
            p_m = T(prefix, size=25, color=WHITE, weight=BOLD)
            t_m = T(typo_ch, size=25, color=GOLD if highlight else WHITE, weight=BOLD)
            s_m = T(suffix, size=25, color=WHITE, weight=BOLD)
            row = VGroup(p_m, t_m, s_m).arrange(RIGHT, buff=0.11).move_to(rect.get_bottom() + UP * 0.30)
            g = VGroup(rect, hd, row)
            g.rect = rect
            g.row = row
            g.typo_mob = t_m
            g.hd = hd
            return g

        # Original recipe card on left (everyday baking recipe, no DNA letters yet)
        orig = recipe_card("original", "bake", "2", "hr", [-3.85, -0.15, 0])
        self.play(FadeIn(orig, shift=RIGHT * 0.2), run_time=0.7)

        self.at("branching family tree of species")
        heading = T("phylogenetic tree = branching family tree", size=28, color=WHITE, weight=BOLD).move_to([1.0, 2.55, 0])
        copy_un = recipe_card("copy", "bake", "2", "hr", [-0.35, 1.15, 0])
        copy_ch = recipe_card("copy", "bake", "2", "hr", [-0.35, -1.25, 0])
        ln_un = _elbow_path([orig.get_right(), [-2.10, -0.15, 0], [-2.10, 1.15, 0], copy_un.get_left()], SLATE, 4.2)
        ln_ch = _elbow_path([orig.get_right(), [-2.10, -0.15, 0], [-2.10, -1.25, 0], copy_ch.get_left()], SLATE, 4.2)
        self.play(
            FadeIn(heading, shift=DOWN * 0.12),
            Create(ln_un), Create(ln_ch),
            FadeIn(copy_un), FadeIn(copy_ch),
            run_time=1.1,
        )

        self.at("copied recipes")
        self.play(heading.animate.set_opacity(0.0), run_time=0.55)
        self.remove(heading)

        self.at("a new typo")
        old_l = copy_ch.typo_mob
        new_l = T("9", size=25, color=GOLD, weight=BOLD).move_to(old_l)
        typo_glow = SurroundingRectangle(new_l, color=GOLD, stroke_width=3.2, buff=0.07, corner_radius=0.06)
        typo_glow.layout_ok = True
        self.play(
            Transform(old_l, new_l),
            Create(typo_glow),
            copy_ch.rect.animate.set_stroke(GOLD, 3.0),
            run_time=0.9,
        )

        self.at("copies made from that version")
        child1 = recipe_card("copy", "bake", "9", "hr", [3.45, -0.25, 0], highlight=True)
        child2 = recipe_card("copy", "bake", "9", "hr", [3.45, -2.00, 0], highlight=True)
        ln_c1 = _elbow_path([copy_ch.get_right(), [1.60, -1.25, 0], [1.60, -0.25, 0], child1.get_left()], GOLD, 4.0)
        ln_c2 = _elbow_path([copy_ch.get_right(), [1.60, -1.25, 0], [1.60, -2.00, 0], child2.get_left()], GOLD, 4.0)
        self.play(Create(ln_c1), Create(ln_c2), FadeIn(child1), FadeIn(child2), run_time=1.15)

        self.at("dna works the same way")
        # Clean fade-out of the recipe tree, then clean fade-in of the three DNA tile rows
        dna_ys = [0.95, -0.30, -1.55]
        row_x = make_dna_row("Species X", SEQ_X_NO_GAP, dna_ys[0], x0=-2.5, step=0.72, tile_w=0.60, tile_h=0.62,
                             highlight_col=None, label_x=-5.25, label_size=28)
        row_y = make_dna_row("Species Y", SEQ_Y, dna_ys[1], x0=-2.5, step=0.72, tile_w=0.60, tile_h=0.62,
                             highlight_col=WORK_COL, label_x=-5.25, label_size=28)
        row_z = make_dna_row("Species Z", SEQ_Z, dna_ys[2], x0=-2.5, step=0.72, tile_w=0.60, tile_h=0.62,
                             highlight_col=WORK_COL, label_x=-5.25, label_size=28)
        recipe_all = VGroup(orig, copy_un, copy_ch, child1, child2, typo_glow, ln_un, ln_ch, ln_c1, ln_c2)
        self.play(FadeOut(recipe_all, shift=UP * 0.22), run_time=0.45)
        self.play(
            LaggedStart(
                FadeIn(row_x, shift=RIGHT * 0.25),
                FadeIn(row_y, shift=RIGHT * 0.25),
                FadeIn(row_z, shift=RIGHT * 0.25),
                lag_ratio=0.14,
            ),
            run_time=0.80,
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

        row_x_lab = T("Species X", size=28, color=WHITE).move_to([-5.25, row_ys[0], 0], aligned_edge=LEFT)
        row_y_lab = T("Species Y", size=28, color=WHITE).move_to([-5.25, row_ys[1], 0], aligned_edge=LEFT)
        row_z_lab = T("Species Z", size=28, color=WHITE).move_to([-5.25, row_ys[2], 0], aligned_edge=LEFT)

        # Gap-free staggered rows: X keeps A in worked col; Y and Z keep GOLD G
        tiles_x = VGroup()
        for i, ch in enumerate(SEQ_X_NO_GAP):
            t = make_tile(ch, color=SLATE, w=0.60, h=0.62, fill_opacity=0.18, font_size=26, stroke_width=2.2)
            t.move_to([x0 + i * step + 0.40, row_ys[0], 0])
            tiles_x.add(t)

        tiles_y = VGroup()
        for i, ch in enumerate(SEQ_Y):
            c = GOLD if i == WORK_COL else SLATE
            t = make_tile(ch, color=c, w=0.60, h=0.62, fill_opacity=0.28 if c == GOLD else 0.18,
                          font_size=26, stroke_width=3.2 if c == GOLD else 2.2)
            t.move_to([x0 + i * step - 0.50, row_ys[1], 0])
            tiles_y.add(t)

        tiles_z = VGroup()
        for i, ch in enumerate(SEQ_Z):
            c = GOLD if i == WORK_COL else SLATE
            t = make_tile(ch, color=c, w=0.60, h=0.62, fill_opacity=0.28 if c == GOLD else 0.18,
                          font_size=26, stroke_width=3.2 if c == GOLD else 2.2)
            t.move_to([x0 + i * step + 0.50, row_ys[2], 0])
            tiles_z.add(t)

        self.add(row_x_lab, row_y_lab, row_z_lab, tiles_x, tiles_y, tiles_z)

        self.at("first scientists read")
        badge.hop_to(self, 1, run_time=0.6)

        self.at("an alignment lines up corresponding positions")
        align_tag = T("alignment", size=30, color=WHITE, weight=BOLD).move_to([0.9, 2.35, 0])
        anims = []
        for i, t in enumerate(tiles_x):
            anims.append(t.animate.move_to([x0 + i * step, row_ys[0], 0]))
        for i, t in enumerate(tiles_y):
            anims.append(t.animate.move_to([x0 + i * step, row_ys[1], 0]))
        for i, t in enumerate(tiles_z):
            anims.append(t.animate.move_to([x0 + i * step, row_ys[2], 0]))
        self.play(*anims, FadeIn(align_tag, shift=DOWN * 0.15), run_time=1.4)

        self.at("each column compares one spot")
        work_x = x0 + WORK_COL * step
        col_frame = RoundedRectangle(
            corner_radius=0.10, width=0.80, height=3.45,
            stroke_color=WHITE, stroke_width=3.0, fill_opacity=0.0,
        ).move_to([work_x, -0.30, 0])
        col_frame.layout_ok = True
        self.play(Create(col_frame), run_time=0.85)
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

        row_x = make_dna_row("Species X", SEQ_X_NO_GAP, row_ys[1], x0=x0, step=step, tile_w=0.60, tile_h=0.62,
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
        # Far left: worked Outgroup/X/Y/Z column stays visible throughout
        wcol = make_worked_column(center=(-5.15, -0.35, 0), scale=0.88)
        self.add(badge, stag, wcol)

        # Two candidate trees SIDE BY SIDE
        tree_c1 = build_cladogram(
            topology="yz", order="xz_y", center=(-1.00, 0.15, 0),
            width=3.85, height=3.10, label_size=24, show_root_a=True, short_labels=True,
        )
        tree_c2 = build_cladogram(
            topology="xy", order="xy_z", center=(3.75, 0.15, 0),
            width=3.85, height=3.10, label_size=24, show_root_a=True, short_labels=True,
        )

        # High-contrast tally boxes directly beneath each tree
        box_c1 = RoundedRectangle(
            corner_radius=0.12, width=3.15, height=0.76,
            stroke_color=SLATE, stroke_width=2.6, fill_color=SLATE, fill_opacity=0.14,
        ).move_to([-1.25, -2.58, 0])
        box_c2 = RoundedRectangle(
            corner_radius=0.12, width=3.55, height=0.76,
            stroke_color=SLATE, stroke_width=2.6, fill_color=SLATE, fill_opacity=0.14,
        ).move_to([3.50, -2.58, 0])
        box_c1.layout_ok = True
        box_c2.layout_ok = True

        self.play(
            FadeIn(tree_c1, shift=RIGHT * 0.16),
            FadeIn(tree_c2, shift=RIGHT * 0.16),
            FadeIn(box_c1),
            FadeIn(box_c2),
            run_time=0.85,
        )

        self.at("one change inherited by both")
        t_yz = make_tick(tree_c1.stem_change_pt, "A→G", GOLD, above=True, font_size=22)
        score_1 = T("1 change", size=28, color=GOLD, weight=BOLD).move_to(box_c1)
        self.play(
            Create(t_yz),
            box_c1.animate.set_stroke(GOLD, 3.0),
            FadeIn(score_1, scale=1.08),
            run_time=0.85,
        )

        self.at("grouping x with y needs at least two")
        pt_y_xy = np.array([(tree_c2.node_pts["newer"][0] + tree_c2.x_tip) / 2,
                            tree_c2.tip_pts["Y"][1], 0])
        pt_z_xy = np.array([(tree_c2.node_pts["older"][0] + tree_c2.x_tip) / 2,
                            tree_c2.tip_pts["Z"][1], 0])
        t_xy1 = make_tick(pt_y_xy, "A→G", GOLD, above=False, font_size=22)
        t_xy1.label.move_to([pt_y_xy[0] - 0.10, pt_y_xy[1] - 0.38, 0])
        t_xy2 = make_tick(pt_z_xy, "A→G", GOLD, above=False, font_size=22)
        t_xy2.label.next_to(t_xy2.bar, DOWN, buff=0.14)
        score_2 = T("at least 2 changes", size=26, color=GOLD, weight=BOLD).move_to(box_c2)
        self.play(
            Create(t_xy1), Create(t_xy2),
            box_c2.animate.set_stroke(GOLD, 3.0),
            FadeIn(score_2, scale=1.08),
            run_time=0.9,
        )

        self.at("this column favors y with z")
        cand2_all = VGroup(tree_c2, t_xy1, t_xy2, box_c2, score_2)
        # Dim branches via stroke opacity only so elbow paths never gain fill!
        dim_anims = [
            box_c1.animate.set_stroke(TEAL, 4.4).set_fill(TEAL, 0.16),
            box_c2.animate.set_stroke(opacity=0.30).set_fill(opacity=0.05),
            score_2.animate.set_opacity(0.30),
            t_xy1.animate.set_opacity(0.30),
            t_xy2.animate.set_opacity(0.30),
            tree_c2.labels_grp.animate.set_opacity(0.30),
            tree_c2.root_a.animate.set_opacity(0.30),
        ]
        for seg in tree_c2.branches_grp:
            dim_anims.append(seg.animate.set_stroke(opacity=0.30))
        for rg in tree_c2.rings_grp:
            dim_anims.append(rg.animate.set_stroke(opacity=0.30))
        self.play(*dim_anims, run_time=0.75)

        self.at("across thousands of columns")
        cand1_all = VGroup(tree_c1, t_yz, box_c1, score_1)
        tree_win = build_cladogram(
            topology="yz", order="xz_y", center=(0.55, -0.15, 0),
            width=5.8, height=4.3, label_size=30, show_root_a=True,
        )
        win_lbl = T("proposed tree", size=30, color=WHITE, weight=BOLD).move_to([0.55, 2.55, 0])
        few_tag = T("fewest changes", size=24, color=WHITE).move_to([0.55, -2.75, 0])

        # Larger schematic SLATE alignment strip along the left edge (clear of level badge)
        strip_clip = RoundedRectangle(
            corner_radius=0.12, width=2.40, height=3.45,
            stroke_color=SLATE, stroke_width=2.4, fill_color=SLATE, fill_opacity=0.12,
        ).move_to([-4.65, -0.45, 0])
        strip_clip.layout_ok = True
        row_names_s = ["Out", "X", "Y", "Z"]
        step_y_s = 0.80
        top_y_s = -0.45 + 1.5 * step_y_s
        strip_hd = T("columns →", size=22, color=SLATE).next_to(strip_clip, UP, buff=0.14)

        self.play(
            FadeOut(cand2_all),
            FadeOut(wcol),
            FadeOut(cand1_all),
            FadeIn(tree_win, scale=0.95),
            FadeIn(win_lbl, shift=DOWN * 0.1),
            FadeIn(few_tag, shift=UP * 0.1),
            FadeIn(strip_clip),
            FadeIn(strip_hd),
            run_time=0.8,
        )

        rng = np.random.default_rng(11)
        letters = ["A", "C", "G", "T"]
        pool = [[letters[rng.integers(0, 4)] for _ in range(4)] for _ in range(20)]
        scroll = ValueTracker(0.0)
        x_left_in = strip_clip.get_left()[0] + 0.24
        x_right_in = strip_clip.get_right()[0] - 0.24
        n_vis = 6
        dx = (x_right_in - x_left_in) / (n_vis - 1)

        def _make_strip():
            g = VGroup()
            off = scroll.get_value()
            frac = off - int(off)
            for c in range(n_vis + 1):
                idx = int(c + off) % len(pool)
                x = x_left_in + (c - frac) * dx
                if x < x_left_in - 0.10 or x > x_right_in + 0.10:
                    continue
                if x_left_in + 0.05 <= x <= x_right_in - 0.05:
                    op = 1.0
                else:
                    op = max(0.0, 1.0 - max(x_left_in - x, x - x_right_in, 0.0) / 0.20)
                col_vals = pool[idx]
                for r in range(4):
                    m = M(col_vals[r], size=22, color=SLATE, weight=BOLD).move_to([x, top_y_s - r * step_y_s, 0]).set_opacity(op)
                    m.layout_ok = True
                    g.add(m)
            return g

        strip_live = always_redraw(_make_strip)
        self.add(strip_live)
        self.play(scroll.animate.set_value(7.0), run_time=2.6, rate_func=linear)
        strip_live.clear_updaters()
        self.finish()


# ------------------------------------------------------------------ SCENE 06
class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = schematic_tag()
        tree = build_cladogram(topology="yz", order="xz_y", center=(-0.4, -0.2, 0),
                               width=5.6, height=4.1, label_size=28, show_root_a=False)
        lbl = T("proposed tree", size=28, color=WHITE, weight=BOLD).move_to([-0.4, 2.55, 0])
        self.add(badge, stag, tree, lbl)

        # Slide tree gently to left half
        self.play(
            tree.animate.shift(LEFT * 1.65),
            lbl.animate.shift(LEFT * 1.65),
            run_time=0.85,
        )

        # Single schematic icon: geometric virus particle beside tiny SLATE branching line
        def virus_outbreak_icon():
            c = Circle(radius=0.56, stroke_color=WHITE, stroke_width=2.8, fill_color=SLATE, fill_opacity=0.22)
            spikes = VGroup()
            for ang in np.linspace(0, TAU, 8, endpoint=False):
                p1 = np.array([np.cos(ang) * 0.56, np.sin(ang) * 0.56, 0])
                p2 = np.array([np.cos(ang) * 0.80, np.sin(ang) * 0.80, 0])
                spikes.add(Line(p1, p2, color=WHITE, stroke_width=2.6))
                spikes.add(Dot(p2, radius=0.065, color=GOLD))
            particle = VGroup(c, spikes)
            tiny = make_mini_tree("yz", center=(0, 0, 0), w=1.15, h=0.80, stroke_color=SLATE, show_labels=False)
            top_row = VGroup(particle, tiny).arrange(RIGHT, buff=0.45)
            tag = T("virus outbreaks", size=28, color=WHITE, weight=BOLD)
            return VGroup(top_row, tag).arrange(DOWN, buff=0.35).move_to([3.75, -0.15, 0])

        self.at("epidemiologists")
        v_ic = virus_outbreak_icon()
        self.play(FadeIn(v_ic, scale=0.92), run_time=0.65)

        self.at("virus outbreaks")
        self.wait(0.8)
        self.play(
            FadeOut(v_ic),
            tree.animate.shift(RIGHT * 1.65),
            lbl.animate.shift(RIGHT * 1.65),
            run_time=0.85,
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
        wcol = make_worked_column(center=(0.0, -0.15, 0), scale=1.05)
        self.add(badge, stag, wcol)

        # Hop to Graduate on opening words
        badge.hop_to(self, 3, run_time=0.6)

        # PART 1: worked column; CORAL outline rings the two G tiles on 'by chance'
        self.at("by chance")
        g_pair = VGroup(wcol.tiles[2], wcol.tiles[3])
        chance_ring = RoundedRectangle(
            corner_radius=0.12, width=0.98, height=1.90,
            stroke_color=CORAL, stroke_width=4.0, fill_opacity=0.0,
        ).move_to(g_pair.get_center())
        chance_ring.layout_ok = True
        chance_tag = T("chance match?", size=28, color=CORAL, weight=BOLD).next_to(chance_ring, RIGHT, buff=0.28)
        self.play(Create(chance_ring), FadeIn(chance_tag, shift=RIGHT * 0.14), run_time=0.7)

        # PART 2: Bootstrap with 4 visible resamples
        self.at("to test a grouping")
        part1 = VGroup(wcol, chance_ring, chance_tag)

        # LEFT SIDE (~28% width, below corner badge): 4x4 'original columns' alignment
        orig_cols_data = [
            ("1", ["C", "C", "C", "C"], SLATE, "no", SLATE, False),
            ("2", ["A", "A", "G", "G"], TEAL,  "Y-Z", TEAL, True),
            ("3", ["T", "C", "C", "T"], CORAL, "X-Y", CORAL, False),
            ("4", ["G", "G", "T", "T"], TEAL,  "Y-Z", TEAL, False),
        ]
        x_left0 = -4.95
        dx_c = 0.68
        y_top0 = 0.35
        dy_r = 0.64
        row_nms = ["Out", "X", "Y", "Z"]

        orig_hd = T("original columns", size=24, color=WHITE, weight=BOLD).move_to([-4.05, 1.32, 0])
        orig_row_labs = VGroup(*[
            T(nm, size=22, color=WHITE).move_to([x_left0 - 0.38, y_top0 - r * dy_r, 0], aligned_edge=RIGHT)
            for r, nm in enumerate(row_nms)
        ])
        orig_col_groups = VGroup()
        for ci, (idx_s, letters, vote_col, vote_txt, vote_lbl_col, white_border) in enumerate(orig_cols_data):
            cx = x_left0 + ci * dx_c
            cg = VGroup()
            num_lb = T(idx_s, size=22, color=WHITE, weight=BOLD).move_to([cx, y_top0 + 0.56, 0])
            cg.add(num_lb)
            for r, ch in enumerate(letters):
                if ci == 1:
                    tc = CYAN if ch == "A" else GOLD
                    fo = 0.30
                else:
                    tc = SLATE
                    fo = 0.22
                tl = make_tile(ch, color=tc, w=0.54, h=0.54, fill_opacity=fo, font_size=22, stroke_width=2.2)
                tl.move_to([cx, y_top0 - r * dy_r, 0])
                cg.add(tl)
            if white_border:
                wb = RoundedRectangle(
                    corner_radius=0.08, width=0.64, height=4 * dy_r + 0.04,
                    stroke_color=WHITE, stroke_width=2.8, fill_opacity=0.0,
                ).move_to([cx, y_top0 - 1.5 * dy_r, 0])
                wb.layout_ok = True
                cg.add(wb)
            v_lb = T(vote_txt, size=22, color=vote_lbl_col, weight=BOLD).move_to([cx, y_top0 - 3 * dy_r - 0.62, 0])
            cg.add(v_lb)
            orig_col_groups.add(cg)

        orig_all = VGroup(orig_hd, orig_row_labs, orig_col_groups)
        self.play(FadeOut(part1), run_time=0.45)
        self.play(FadeIn(orig_all, shift=RIGHT * 0.15), run_time=0.75)

        # Helper to build a single roomy resample card
        chip_colors = {1: SLATE, 2: TEAL, 3: CORAL, 4: TEAL}

        def build_resample_card(title, chip_nums, grouping, center, repeated_num):
            cx, cy, _ = center
            card_w, card_h = 3.85, 2.02
            card_bg = RoundedRectangle(
                corner_radius=0.14, width=card_w, height=card_h,
                stroke_color=TEAL if grouping == "yz" else CORAL,
                stroke_width=2.8, fill_color=SLATE, fill_opacity=0.10,
            ).move_to([cx, cy, 0])
            card_bg.layout_ok = True
            hd = T(title, size=22, color=WHITE, weight=BOLD).move_to(
                [card_bg.get_left()[0] + 0.20, card_bg.get_top()[1] - 0.26, 0], aligned_edge=LEFT
            )
            # 2x2 grid of large numbered column chips at left
            chips = VGroup()
            chip_x0 = card_bg.get_left()[0] + 0.56
            chip_y0 = cy + 0.16
            for k, num in enumerate(chip_nums):
                r_k, c_k = divmod(k, 2)
                cc = chip_colors[num]
                is_rep = (num == repeated_num)
                cbox = RoundedRectangle(
                    corner_radius=0.08, width=0.58, height=0.56,
                    stroke_color=WHITE if is_rep else cc,
                    stroke_width=3.6 if is_rep else 2.4,
                    fill_color=cc, fill_opacity=0.34 if cc != SLATE else 0.28,
                ).move_to([chip_x0 + c_k * 0.68, chip_y0 - r_k * 0.66, 0])
                cnum = M(str(num), size=24, color=WHITE, weight=BOLD).move_to(cbox)
                chips.add(VGroup(cbox, cnum))

            # Larger 4-tip mini cladogram at right
            tree_center = (cx + 0.72, cy - 0.18, 0)
            mt = make_mini_tree(grouping, center=tree_center, w=1.45, h=1.08,
                                stroke_color=SLATE, label_size=22)
            # Status check/tag in top-right of card
            if grouping == "yz":
                ck = make_check(TEAL, 0.22)
                tg = T("Y-Z", size=22, color=TEAL, weight=BOLD)
                status = VGroup(ck, tg).arrange(RIGHT, buff=0.08)
            else:
                status = T("X-Y", size=22, color=CORAL, weight=BOLD)
            status.move_to([card_bg.get_right()[0] - 0.20, card_bg.get_top()[1] - 0.26, 0], aligned_edge=RIGHT)
            return VGroup(card_bg, hd, chips, mt, status)

        cards_spec = [
            ("Resample 1", [1, 2, 2, 4], "yz", (-0.15, 1.15, 0), 2, None),
            ("Resample 2", [2, 2, 3, 4], "yz", (3.95, 1.15, 0), 2, 0),
            ("Resample 3", [1, 3, 3, 4], "xy", (-0.15, -1.10, 0), 3, 1),
            ("Resample 4", [1, 2, 3, 2], "yz", (3.95, -1.10, 0), 2, 3),
        ]
        # Bottom-right tally bar (4 slots)
        slot_centers = [[0.20 + i * 0.90, -2.72, 0] for i in range(4)]
        slots_bg = VGroup(*[
            RoundedRectangle(corner_radius=0.08, width=0.72, height=0.30,
                             stroke_color=SLATE, stroke_width=2.0, fill_color=SLATE, fill_opacity=0.14).move_to(p)
            for p in slot_centers
        ])
        for sb in slots_bg:
            sb.layout_ok = True
        self.play(FadeIn(slots_bg), run_time=0.4)

        self.at("redraws")
        # Build Resample 1 & 2, then 3 & 4 in sequence
        filled_slots = []
        for idx, (title, cnums, grp_type, ctr, rep_n, skip_ci) in enumerate(cards_spec):
            card = build_resample_card(title, cnums, grp_type, ctr, rep_n)
            slot_col = TEAL if grp_type == "yz" else CORAL
            slot_fill = RoundedRectangle(
                corner_radius=0.08, width=0.72, height=0.30,
                stroke_color=slot_col, stroke_width=2.2, fill_color=slot_col, fill_opacity=0.85,
            ).move_to(slot_centers[idx])
            slot_fill.layout_ok = True
            filled_slots.append(slot_fill)
            if idx == 2:
                self.at("rebuilds each tree")
            if skip_ci is not None:
                # Dim/restore without touching fill_opacity of border rectangle wb!
                cg = orig_col_groups[skip_ci]
                saved = []
                dim_a, res_a = [], []
                for m in cg.family_members_with_points():
                    fo = m.get_fill_opacity()
                    so = m.get_stroke_opacity()
                    saved.append((m, fo, so))
                    dim_a.append(m.animate.set_fill(opacity=fo * 0.25).set_stroke(opacity=so * 0.25))
                    res_a.append(m.animate.set_fill(opacity=fo).set_stroke(opacity=so))
                self.play(*dim_a, run_time=0.18)
                self.play(FadeIn(card, scale=0.95), FadeIn(slot_fill), run_time=0.48)
                self.play(*res_a, run_time=0.18)
            else:
                self.play(FadeIn(card, scale=0.95), FadeIn(slot_fill), run_time=0.55)

        self.at("three of four resamples")
        tally_p1 = T("3 of 4", size=28, color=TEAL, weight=BOLD)
        tally_p2 = T("keep Y with Z", size=28, color=WHITE, weight=BOLD)
        tally_txt = VGroup(tally_p1, tally_p2).arrange(RIGHT, buff=0.14).move_to([3.95, -2.72, 0])
        self.play(
            VGroup(slots_bg, *filled_slots).animate.shift(LEFT * 1.45),
            run_time=0.35,
        )
        tally_txt.next_to(slots_bg, RIGHT, buff=0.32)
        self.play(FadeIn(tally_txt, shift=RIGHT * 0.14), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ SCENE 12
class S12GradSupport(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        # Published-style figure panel below the level badge
        panel = RoundedRectangle(
            corner_radius=0.14, width=11.0, height=4.80,
            stroke_color=SLATE, stroke_width=2.4, fill_color=SLATE, fill_opacity=0.05,
        ).move_to([0.0, -0.75, 0])
        panel.layout_ok = True
        header = T(
            "example bootstrap tree - 100 resamples (schematic)",
            size=24, color=WHITE, weight=BOLD,
        ).move_to([panel.get_left()[0] + 0.28, panel.get_top()[1] - 0.34, 0], aligned_edge=LEFT)

        # 6-tip rooted rectangular cladogram: Outgroup, (V, W), (X, (Z, Y))
        tip_names = ["Outgroup", "Species V", "Species W", "Species X", "Species Z", "Species Y"]
        ys = np.linspace(0.78, -2.25, 6)
        y_o, y_v, y_w, y_x, y_z, y_y = ys
        y_vw = (y_v + y_w) / 2.0
        y_zy = (y_z + y_y) / 2.0
        y_xzy = (y_x + y_zy) / 2.0
        y_ing = (y_vw + y_xzy) / 2.0
        y_root = (y_o + y_ing) / 2.0

        x_root_in = -4.65
        x_root = -3.85
        x_ing = -2.45
        x_vw = -0.25
        x_xzy = -0.85
        x_zy = 1.05
        x_tip = 2.75
        x_lbl = 3.00

        p_root = np.array([x_root, y_root, 0.0])
        p_ing = np.array([x_ing, y_ing, 0.0])
        p_vw = np.array([x_vw, y_vw, 0.0])
        p_xzy = np.array([x_xzy, y_xzy, 0.0])
        p_zy = np.array([x_zy, y_zy, 0.0])

        sw = 4.6
        seg_root_in = _elbow_path([[x_root_in, y_root, 0.0], p_root], SLATE, sw)
        seg_o = _elbow_path([p_root, [x_root, y_o, 0.0], [x_tip, y_o, 0.0]], SLATE, sw).set_stroke(opacity=0.55)
        seg_ing_stem = _elbow_path([p_root, [x_root, y_ing, 0.0], p_ing], SLATE, sw)

        seg_vw_stem = _elbow_path([p_ing, [x_ing, y_vw, 0.0], p_vw], SLATE, sw)
        seg_v = _elbow_path([p_vw, [x_vw, y_v, 0.0], [x_tip, y_v, 0.0]], SLATE, sw)
        seg_w = _elbow_path([p_vw, [x_vw, y_w, 0.0], [x_tip, y_w, 0.0]], SLATE, sw)

        seg_xzy_stem = _elbow_path([p_ing, [x_ing, y_xzy, 0.0], p_xzy], SLATE, sw)
        seg_x = _elbow_path([p_xzy, [x_xzy, y_x, 0.0], [x_tip, y_x, 0.0]], SLATE, sw)
        seg_zy_stem = _elbow_path([p_xzy, [x_xzy, y_zy, 0.0], p_zy], SLATE, sw)
        seg_z = _elbow_path([p_zy, [x_zy, y_z, 0.0], [x_tip, y_z, 0.0]], SLATE, sw)
        seg_y = _elbow_path([p_zy, [x_zy, y_y, 0.0], [x_tip, y_y, 0.0]], SLATE, sw)

        branches = VGroup(
            seg_root_in, seg_o, seg_ing_stem,
            seg_vw_stem, seg_v, seg_w,
            seg_xzy_stem, seg_x, seg_zy_stem, seg_z, seg_y,
        )

        # Dotted horizontal guide ticks from shorter branches (already flush right, light guides add visual polish)
        rings = VGroup(
            _node_ring(p_root, stroke_color=SLATE, radius=0.095, stroke_width=3.0),
            _node_ring(p_ing, stroke_color=SLATE, radius=0.095, stroke_width=3.0),
            _node_ring(p_vw, stroke_color=SLATE, radius=0.105, stroke_width=3.2),
            _node_ring(p_xzy, stroke_color=SLATE, radius=0.105, stroke_width=3.2),
            _node_ring(p_zy, stroke_color=SLATE, radius=0.105, stroke_width=3.2),
        )

        tip_labels = VGroup()
        for i, (nm, y) in enumerate(zip(tip_names, ys)):
            lb = T(nm, size=24, color=WHITE, weight=BOLD if i > 0 else NORMAL)
            lb.move_to([x_lbl, y, 0.0], aligned_edge=LEFT)
            if i == 0:
                lb.set_opacity(0.60)
            tip_labels.add(lb)

        # Bottom-left compact legend inside the panel (NO extra numbers beyond 100)
        leg_dot = Dot(radius=0.085, color=TEAL)
        leg_t1 = T("strong support", size=22, color=WHITE)
        leg_r1 = VGroup(leg_dot, leg_t1).arrange(RIGHT, buff=0.12)

        leg_dash = DashedVMobject(Circle(radius=0.09, stroke_color=CORAL, stroke_width=2.8), num_dashes=8)
        leg_dash.layout_ok = True
        leg_t2 = T("weak support (unsettled)", size=22, color=WHITE)
        leg_r2 = VGroup(leg_dash, leg_t2).arrange(RIGHT, buff=0.12)

        leg_t3 = T("count = of 100 resamples", size=22, color=SLATE)
        legend = VGroup(leg_r1, leg_r2, leg_t3).arrange(DOWN, aligned_edge=LEFT, buff=0.10)
        legend.move_to([panel.get_left()[0] + 0.30, panel.get_bottom()[1] + 0.24, 0], aligned_edge=DL)

        self.play(
            FadeIn(panel), FadeIn(header),
            Create(branches), FadeIn(rings), FadeIn(tip_labels),
            FadeIn(legend),
            run_time=1.2,
        )

        self.at("y and z score 96")
        ring_96 = Circle(radius=0.16, stroke_color=TEAL, stroke_width=4.0,
                         fill_color=TEAL, fill_opacity=0.35).move_to(p_zy)
        ring_96.layout_ok = True
        badge_96 = T("96", size=30, color=TEAL, weight=BOLD).next_to(p_zy, UL, buff=0.12)
        tag_96 = T("strong support", size=22, color=TEAL).move_to([p_zy[0] - 0.10, p_zy[1] - 0.62, 0])
        self.play(FadeIn(ring_96, scale=0.8), FadeIn(badge_96, scale=1.15), FadeIn(tag_96), run_time=0.8)

        self.at("fork adding x scores 88")
        ring_88 = Circle(radius=0.16, stroke_color=TEAL, stroke_width=3.6,
                         fill_color=WHITE, fill_opacity=0.22).move_to(p_xzy)
        ring_88.layout_ok = True
        badge_88 = T("88", size=30, color=WHITE, weight=BOLD).next_to(p_xzy, UL, buff=0.12)
        self.play(FadeIn(ring_88, scale=0.8), FadeIn(badge_88, scale=1.15), run_time=0.75)

        self.at("but v and w score just 51")
        ring_51 = DashedVMobject(
            Circle(radius=0.17, stroke_color=CORAL, stroke_width=3.8), num_dashes=10
        ).move_to(p_vw)
        ring_51.layout_ok = True
        seg_v_dash = DashedVMobject(seg_v.copy().set_stroke(CORAL, 4.2), num_dashes=12)
        seg_w_dash = DashedVMobject(seg_w.copy().set_stroke(CORAL, 4.2), num_dashes=12)
        seg_v_dash.layout_ok = True
        seg_w_dash.layout_ok = True
        badge_51 = T("51", size=30, color=CORAL, weight=BOLD).next_to(p_vw, UL, buff=0.12)
        self.play(
            Create(ring_51),
            FadeIn(seg_v_dash), FadeIn(seg_w_dash),
            FadeIn(badge_51, scale=1.15),
            run_time=0.85,
        )

        self.at("weak support")
        tag_51 = T("weak support\nunsettled", size=22, color=CORAL, weight=BOLD,
                   line_spacing=0.85).move_to([p_vw[0] - 1.32, p_vw[1] + 0.56, 0])
        self.play(FadeIn(tag_51, shift=LEFT * 0.12), run_time=0.6)

        # Hold completed figure still through "Even 96 is not proof."
        self.at("even 96 is not proof")
        self.wait(1.0)
        self.finish()


# ------------------------------------------------------------------ SCENE 13
class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = schematic_tag()
        tree = build_cladogram(topology="yz", order="xz_y", center=(-0.4, -0.2, 0),
                               width=5.4, height=4.0, label_size=28)
        self.add(badge, stag, tree)

        self.play(tree.animate.shift(LEFT * 1.85), run_time=0.75)

        self.at("domains of life")
        # Stack of aligned SLATE sequence rows above three separate WHITE markers (NO connecting lines)
        rows = VGroup(*[
            M(s, size=24, color=SLATE, weight=BOLD) for s in ["CTAGCA", "CTAGCG", "CTAGCG"]
        ]).arrange(DOWN, buff=0.10)
        dom_tag = T("domains of life", size=28, color=WHITE, weight=BOLD)
        groups = VGroup(
            boxed_label("Bacteria", WHITE, size=26, pad=0.16),
            boxed_label("Archaea", WHITE, size=26, pad=0.16),
            boxed_label("Eukarya", WHITE, size=26, pad=0.16),
        ).arrange(DOWN, buff=0.20)
        dom = VGroup(rows, dom_tag, groups).arrange(DOWN, buff=0.26).move_to([3.75, -0.15, 0])
        self.play(FadeIn(dom, scale=0.94), run_time=0.75)

        self.at("archaea")
        self.wait(0.8)
        self.finish()


# ------------------------------------------------------------------ SCENE 14
class S14Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = schematic_tag()
        tree = build_cladogram(topology="yz", order="xy_z", center=(4.1, -0.15, 0),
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
        r0 = lad.fill(0, "Shared changes suggest shared ancestry")
        self.play(FadeOut(badge), run_time=0.25)
        self.play(FadeIn(lad), Create(trace), Create(yz_ring), run_time=0.55)
        self.play(FadeIn(r0, shift=UP * 0.06), run_time=0.5)

        self.at("changes")
        r1 = lad.fill(1, "Compare DNA to infer trees")
        self.play(FadeIn(r1, shift=UP * 0.06), run_time=0.55)

        self.at("scientists")
        r2 = lad.fill(2, "Read relatedness at shared nodes")
        self.play(FadeIn(r2, shift=UP * 0.06), run_time=0.55)

        self.at("which")
        r3 = lad.fill(3, "Check support with the bootstrap")
        self.play(FadeIn(r3, shift=UP * 0.06), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ SCENE 15
class S15End(EndCard):
    LINE = "Shared inherited changes let scientists estimate\nwhich species are each other's closest relatives."
