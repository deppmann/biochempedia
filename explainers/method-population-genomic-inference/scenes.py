"""
Population Genomic Inference: Reading History and Selection
Ladder film (Grade 7 -> High school -> College -> Graduate), ~201 s.

COLOUR MAP (one colour per concept for the entire film):
  BLUE   (#58C4DD) = Species A
  PURPLE (#B07CE8) = Species B
  WHITE  (#F5F7FA) = DNA change whose kind is not yet known
  TEAL   (#3FB8C0) = neutral reference (neutral changes, synonymous rate dS, assumed neutral baseline)
  GOLD   (#D4A843) = amino-acid-changing (nonsynonymous) changes and dN, regardless of effect
  GREEN  (#83C167) = a model check's expected result (null simulation where low ratio is rare)
  CORAL  (#E87A5D) = a failed model check only (null simulation where low ratio is common / weak evidence)
  TEXT   (#E8EAF0) = neutral text, labels, ladder rails/rungs, outlines
  GREY   (#8B93A1) = axis ticks, inactive pool dots, scope tags (never for subject labels)
  BG     (#0f1117) = dark slate background

ONE WORLD CARRIED FROM SCENE TO SCENE:
  Two aligned horizontal DNA strips (Species A in BLUE, Species B in PURPLE) joined at left by a
  branching fork, carrying observed difference ticks, paired with an open-ended dN/dS ratio scale
  for the college and graduate scenes.

WHAT CHANGES IN EACH SPOKEN SCENE (and what computes it):
  s00_g7_hook       : DNA strips grow from a branching fork and scatter deterministic WHITE difference ticks;
                      a blank '?' date box and '?' tick tags mark the two open questions.
  s02_g7_analogy    : DNA strips morph into branching paper-page bands; parent marks copy to children and
                      irregular TEAL typos (computed exponential gaps) accumulate; older vs younger forks
                      count differences; slow vs fast page bands race under a dashed TEAL average-pace line.
  s03_hs_neutral    : Badge hops G7->HS. Computed Wright-Fisher neutral drift (fixed seed) runs in a small
                      (N=8) and larger (N=20) pool; fixed mutations feed two live irregular staircases with
                      matching dashed average slope; reference fork calibrates A-B fork to 2x time.
  s04_hs_codons     : Zoom into one gene segment (5 codons linked to 5 amino-acid beads). Real genetic code
                      substitutions: CTG->CTA (TEAL, Leu->Leu, synonymous) and CTG->CCG (GOLD, Leu->Pro,
                      nonsynonymous). Two computed selection trajectories (s=+0.25, s=-0.25) shift copy
                      counts of the GOLD allele in opposite directions without recoloring it.
  s05_hs_uses       : Dimmed genome strips at top; three schematic icons animate in left-to-right per clause
                      (growing virus-lineage tree, drawing past-size curve, scanning selection site).
  s06_col_readout   : Badge hops HS->Col. Single-letter mutations of real codons are computed from the
                      standard genetic code table and sorted into GOLD vs TEAL piles (~3:1); observed counts
                      divide by pile sizes to grow dN and dS bars; ValueTracker drives ratio pointer & readout.
  s07_col_predict   : Exact-scale bars dN=0.004 (GOLD) and dS=0.040 (TEAL, 10x taller) grow from zero
                      beside small carried strips; open-ended ratio scale (no pointer); question card rises.
  s09_col_answer    : Division 0.004 / 0.040 = 0.10 builds; single ValueTracker drops pointer to 0.10 and
                      updates its numeric label; then a 20-site bar profile (computed mean exactly 0.10)
                      reveals one raised '?' possible favored site hidden inside the whole-gene average.
  s10_grad_controls : Badge hops Col->Grad. Unequal-rate staircases grow on the two fork branches; a single
                      site mutates A->G->T while counter updates 'seen 1, happened 2'; simulated null clouds
                      (computed log-normal draws, fixed seed) rain onto the scale: GREEN (rare) vs CORAL (common).
  s11_grad_limits   : Stamp 'clue, not proof' lands on 0.10. Computed Wright-Fisher drift with slightly
                      harmful GOLD allele (s=-0.06) in N=10 (fixes) vs N=30 (dies out) nudges dN bar up;
                      lowering dS with dN fixed recomputes ratio = dN/dS every frame and moves pointer right;
                      schematic protein-activity assay curve draws itself.
  s12_grad_enabled  : Dimmed genomic tree at left; three schematic icons animate in and clear per clause
                      (braided African origin branches, cross-threaded ancient mixing lines, lake speciation).
  s13_close         : Corner badge expands into full HopLadder (here=Graduate) beside carried A-B fork
                      (estimated split) and rate bars (clue); four rung titles fill in order on cue.
"""

from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder, fit_width

# ------------------------------------------------------------------ film palette
PURPLE = "#B07CE8"
CORAL = "#E87A5D"
WHITE = "#F5F7FA"
# BLUE, TEAL, GOLD, GREEN, TEXT, GREY, BG come from bp_style via bp_parts.

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]

# Standard genetic code (just the codons used in s04 and s06)
CODON_TABLE = {
    "ATG": "Met", "CTG": "Leu", "CTA": "Leu", "CTC": "Leu", "CTT": "Leu",
    "TTG": "Leu", "TTA": "Leu", "CCG": "Pro", "CCA": "Pro", "CCC": "Pro",
    "CCT": "Pro", "CGG": "Arg", "CAG": "Gln", "GTG": "Val", "GCG": "Ala",
    "GGG": "Gly", "GCA": "Ala", "GCG": "Ala", "GCC": "Ala", "GCT": "Ala",
    "ACA": "Thr", "CCA": "Pro", "TCA": "Ser", "GAA": "Glu", "GAG": "Glu",
    "GAT": "Asp", "GAC": "Asp", "GTA": "Val", "GGA": "Gly", "TTC": "Phe",
    "TTT": "Phe", "TTA": "Leu", "TTG": "Leu", "CTC": "Leu", "ATC": "Ile",
    "GTC": "Val", "TAC": "Tyr", "TCC": "Ser", "TGC": "Cys", "TAA": "Stop",
    "TAG": "Stop", "TGA": "Stop", "AAG": "Lys", "AAA": "Lys", "AAT": "Asn",
    "AAC": "Asn", "CAT": "His", "CAC": "His", "CAA": "Gln", "CAG": "Gln",
    "AGT": "Ser", "AGC": "Ser", "AGA": "Arg", "AGG": "Arg", "CGT": "Arg",
    "CGC": "Arg", "CGA": "Arg", "TGG": "Trp", "TCT": "Ser", "TCG": "Ser",
    "TGT": "Cys", "ACC": "Thr", "ACG": "Thr", "ACT": "Thr", "ATA": "Ile",
    "ATT": "Ile", "GTT": "Val", "GGT": "Gly", "GGC": "Gly",
}

BASES = ["A", "C", "G", "T"]


# ------------------------------------------------------------------ shared helpers
def level_badge(level_index):
    """Corner mini hop ladder inside x -6.3..-3.6, y 1.7..3.5 (same size and place in every scene).
    Returns VGroup with attributes: .rails, .rungs, .gold, .hex, .label, .rung_ys, .ladder_x.
    """
    lx = -6.05
    half = 0.24
    y_bot = 1.92
    step = 0.42
    rung_ys = [y_bot + i * step for i in range(4)]
    rails = VGroup(*[
        Line([lx + s * half, y_bot - 0.12, 0], [lx + s * half, rung_ys[-1] + 0.34, 0],
             color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([lx - half, ry, 0], [lx + half, ry, 0], color=TEXT, stroke_width=4.5)
        for ry in rung_ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True
    gold = Line([lx - half * 0.85, rung_ys[level_index], 0],
                [lx + half * 0.85, rung_ys[level_index], 0], color=GOLD, stroke_width=5)
    gold.layout_ok = True
    hx = hex_mascot(0.42)
    hx.move_to([lx, rung_ys[level_index] + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True
    lbl = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    lbl.move_to([lx + half + 0.20, rung_ys[level_index] + 0.02, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold, hx, lbl)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = lbl
    g.rung_ys = rung_ys
    g.ladder_x = lx
    g.half = half
    return g


def badge_hop(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung, gold moving up, label swapping, subtle 1.15x pulse once."""
    ry = badge.rung_ys[new_level]
    new_hx_pos = np.array([badge.ladder_x, ry + badge.hex.height / 2 + 0.03, 0])
    new_lbl = T(LEVEL_NAMES[new_level], size=30, color=GOLD, weight=BOLD)
    new_lbl.move_to([badge.ladder_x + badge.half + 0.20, ry + 0.02, 0], aligned_edge=LEFT)
    scene.play(
        badge.hex.animate(path_arc=-1.05).move_to(new_hx_pos),
        badge.gold.animate.move_to([badge.ladder_x, ry, 0]),
        FadeOut(badge.label, run_time=run_time * 0.4),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(badge.label)
    badge.label = new_lbl
    badge.add(new_lbl)
    scene.play(
        FadeIn(new_lbl, run_time=0.25),
        run_time=0.25,
    )
    scene.play(
        badge.hex.animate.shift(DOWN * 0.04),
        run_time=0.18,
        rate_func=there_and_back,
    )


def build_dna_strips(x_left=-3.6, x_right=5.4, y_top=0.85, y_bot=-0.85, stroke_w=10,
                     with_fork=True, label_size=28, show_labels=True):
    """The carried genomic world: two aligned DNA strips joined at left by a branching fork."""
    fork_x = x_left - 1.3
    mid_y = (y_top + y_bot) / 2
    strip_a = Line([x_left, y_top, 0], [x_right, y_top, 0], color=BLUE, stroke_width=stroke_w)
    strip_b = Line([x_left, y_bot, 0], [x_right, y_bot, 0], color=PURPLE, stroke_width=stroke_w)
    for s in (strip_a, strip_b):
        s.set_cap_style(CapStyleType.ROUND)
        s.layout_ok = True
    g = VGroup()
    fork = VGroup()
    if with_fork:
        stem = Line([fork_x - 0.55, mid_y, 0], [fork_x, mid_y, 0], color=GREY, stroke_width=6)
        up_b = Line([fork_x, mid_y, 0], [x_left, y_top, 0], color=BLUE, stroke_width=6)
        dn_b = Line([fork_x, mid_y, 0], [x_left, y_bot, 0], color=PURPLE, stroke_width=6)
        joint = Dot([fork_x, mid_y, 0], radius=0.11, color=TEXT)
        for m in (stem, up_b, dn_b):
            m.set_cap_style(CapStyleType.ROUND)
            m.layout_ok = True
        fork.add(stem, up_b, dn_b, joint)
        fork.joint = joint
        g.add(fork)
    g.add(strip_a, strip_b)
    la = lb = None
    if show_labels:
        la = T("Species A", size=label_size, color=BLUE, weight=BOLD).next_to(strip_a, UP, buff=0.18).align_to(strip_a, LEFT)
        lb = T("Species B", size=label_size, color=PURPLE, weight=BOLD).next_to(strip_b, DOWN, buff=0.18).align_to(strip_b, LEFT)
        g.add(la, lb)
    g.strip_a, g.strip_b, g.fork, g.la, g.lb = strip_a, strip_b, fork, la, lb
    g.x_left, g.x_right, g.y_top, g.y_bot, g.fork_x, g.mid_y = x_left, x_right, y_top, y_bot, fork_x, mid_y
    return g


def make_ticks(x_positions, y, color=WHITE, height=0.44, width=4.5):
    """Vertical difference ticks centered on y at the given x positions."""
    ticks = VGroup()
    for x in x_positions:
        tk = Line([x, y - height / 2, 0], [x, y + height / 2, 0], color=color, stroke_width=width)
        tk.set_cap_style(CapStyleType.ROUND)
        tk.layout_ok = True
        ticks.add(tk)
    return ticks


def ratio_scale(x_left=-5.2, x_right=5.2, y=-2.15, show_assumption=True, show_zones=True):
    """Schematic open-ended dN/dS ratio scale: 0 at left, dashed TEAL 1 at x_one, arrow at right.
    Uses a piecewise linear map so 0..1 occupies 48% and 1..2+ extends cleanly to the right arrow.
    """
    x_one = x_left + 0.48 * (x_right - x_left)
    axis = Arrow([x_left - 0.15, y, 0], [x_right + 0.35, y, 0], color=TEXT, stroke_width=4,
                 max_tip_length_to_length_ratio=0.04, buff=0)
    axis.layout_ok = True
    tick0 = Line([x_left, y - 0.14, 0], [x_left, y + 0.14, 0], color=TEXT, stroke_width=3.5)
    lab0 = M("0", size=24, color=TEXT).next_to(tick0, DOWN, buff=0.12)
    ref_line = DashedLine([x_one, y - 0.50, 0], [x_one, y + 0.65, 0], color=TEAL, stroke_width=4, dash_length=0.11)
    ref_line.layout_ok = True
    lab1 = M("1", size=26, color=TEAL, weight=BOLD).next_to(ref_line, DOWN, buff=0.10)

    def val_to_x(v):
        v = max(0.0, float(v))
        if v <= 1.0:
            return x_left + v * (x_one - x_left)
        return x_one + min(v - 1.0, 1.35) * ((x_right - x_one) / 1.35)

    g = VGroup(axis, tick0, lab0, ref_line, lab1)
    if show_assumption:
        assump = T("if synonymous changes are neutral", size=22, color=TEAL)
        assump.move_to([x_one, y + 1.18, 0])
        g.add(assump)
        g.assump = assump
    if show_zones:
        z_low = T("Below 1: removal", size=24, color=TEXT).move_to([(x_left + x_one) / 2, y + 0.78, 0])
        z_hi = T("Above 1: favoring", size=24, color=TEXT).move_to([(x_one + x_right) / 2 + 0.1, y + 0.78, 0])
        g.add(z_low, z_hi)
        g.z_low, g.z_hi = z_low, z_hi
    g.val_to_x = val_to_x
    g.y_line = y
    g.x_left, g.x_right, g.x_one = x_left, x_right, x_one
    g.ref_line = ref_line
    return g


def make_ratio_pointer(scale, tracker_or_fn, label_fmt="{:.2f}", color=GOLD, size=24):
    """Live pointer triangle + exact numeric readout driven by one ValueTracker or callable."""
    get_v = tracker_or_fn if callable(tracker_or_fn) else tracker_or_fn.get_value

    def _build():
        v = max(0.0, get_v())
        px = scale.val_to_x(v)
        py = scale.y_line
        tri = Triangle(color=color, fill_color=color, fill_opacity=1.0, stroke_width=0)
        tri.scale(0.14).rotate(PI).move_to([px, py + 0.15, 0])
        tri.layout_ok = True
        lbl = M(label_fmt.format(v), size=size, color=color, weight=BOLD).next_to(tri, UP, buff=0.05)
        return VGroup(tri, lbl)
    return always_redraw(_build)


def wf_substitutions(N, n_gen, mu, seed):
    """Exact independent-site neutral Wright-Fisher substitution simulation.
    New mutations arise at Poisson(N*mu) per generation; each drifts neutrally until loss or fixation.
    Returns (history_active_counts, fixed_gens).
    """
    rng = np.random.default_rng(seed)
    active = []
    fixed = []
    hist_counts = []
    for g in range(n_gen):
        nxt = []
        for k in active:
            k2 = int(rng.binomial(N, k / N))
            if k2 >= N:
                fixed.append(g)
            elif k2 > 0:
                nxt.append(k2)
        active = nxt
        n_new = int(rng.poisson(N * mu))
        for _ in range(n_new):
            active.append(1)
        hist_counts.append(min(N, sum(active)))
    return hist_counts, fixed


def wright_fisher_neutral(N, n_gen, mut_prob, seed):
    """Simulate a neutral Wright-Fisher pool of N gene copies.
    Returns list of (gen, active_counts_dict, fixed_gens, total_muts).
    """
    rng = np.random.default_rng(seed)
    copies = np.zeros(N, dtype=int)  # 0 = ancestral
    next_id = 1
    history = []
    fixed_gens = []
    fixed_ids = set()
    for g in range(n_gen):
        # Wright-Fisher resample
        if g > 0:
            idx = rng.integers(0, N, size=N)
            copies = copies[idx].copy()
        # Introduce new mutations
        for i in range(N):
            if rng.random() < mut_prob:
                copies[i] = next_id
                next_id += 1
        # Check fixation of any derived allele
        uniq, cnts = np.unique(copies, return_counts=True)
        for u, c in zip(uniq, cnts):
            if u != 0 and c == N and u not in fixed_ids:
                fixed_ids.add(u)
                fixed_gens.append(g)
        history.append((copies.copy(), list(fixed_gens)))
    return history


def wright_fisher_selected(N, n_gen, s, seed, init_k=1):
    """Single-allele Wright-Fisher trajectory with selection coefficient s.
    Returns list of copy counts (0..N) at each generation.
    """
    rng = np.random.default_rng(seed)
    k = init_k
    traj = [k]
    for _ in range(n_gen - 1):
        if k == 0 or k == N:
            traj.append(k)
            continue
        p = (k * (1.0 + s)) / (k * (1.0 + s) + (N - k))
        p = float(np.clip(p, 0.0, 1.0))
        k = int(rng.binomial(N, p))
        traj.append(k)
    return traj


# ================================================================== SCENES

class S00G7Hook(SpokenScene):
    """Opening hook: carried genomic world with WHITE unknown differences and two open questions."""

    def construct(self):
        # No level badge on hook per TASK.md override.
        tag = scope_tag("schematic")
        strips = build_dna_strips(x_left=-3.3, x_right=5.7, y_top=1.15, y_bot=-1.05, stroke_w=12, label_size=30)

        rng = np.random.default_rng(7)
        xs_a = np.sort(rng.uniform(-2.7, 5.3, size=11))
        xs_b = np.sort(rng.uniform(-2.7, 5.3, size=11))
        ticks_a = make_ticks(xs_a, strips.y_top, color=WHITE, height=0.58, width=5)
        ticks_b = make_ticks(xs_b, strips.y_bot, color=WHITE, height=0.58, width=5)

        self.add(tag)
        # Grow fork and strips as narrator begins
        self.play(
            Create(strips.fork[0]),
            Create(strips.fork[1]),
            Create(strips.fork[2]),
            FadeIn(strips.fork.joint),
            run_time=0.9,
        )
        self.play(
            Create(strips.strip_a),
            Create(strips.strip_b),
            FadeIn(strips.la),
            FadeIn(strips.lb),
            run_time=1.3,
        )

        # Scattered letter differences
        self.at("scattered letter differences")
        self.play(
            LaggedStart(*[GrowFromCenter(t) for t in ticks_a], lag_ratio=0.07),
            LaggedStart(*[GrowFromCenter(t) for t in ticks_b], lag_ratio=0.07),
            run_time=1.8,
        )

        # Blank date-stamp box with '?' chip beside the fork
        self.at("no date stamp")
        date_box = RoundedRectangle(corner_radius=0.12, width=1.65, height=0.82,
                                    stroke_color=TEXT, stroke_width=3, fill_color=BG, fill_opacity=0.9)
        date_box.move_to([strips.fork_x - 0.1, -0.05 + 0.0, 0]).shift(DOWN * 1.15)
        date_lbl = T("date: ?", size=26, color=TEXT).move_to(date_box)
        date_grp = VGroup(date_box, date_lbl)
        date_conn = DashedLine([strips.fork_x, strips.mid_y - 0.12, 0], date_box.get_top(),
                               color=GREY, stroke_width=2.5, dash_length=0.09)
        date_conn.layout_ok = True
        self.play(Create(date_conn), FadeIn(date_grp, shift=UP * 0.15), run_time=0.8)

        # Highlight fork joint on "when did they split"
        self.at("when did they split")
        ring = Circle(radius=0.34, color=GOLD, stroke_width=4.5).move_to(strips.fork.joint)
        ring.layout_ok = True
        q_split = T("when?", size=26, color=GOLD, weight=BOLD).next_to(ring, UP, buff=0.16)
        self.play(Create(ring), FadeIn(q_split), run_time=0.6)
        self.play(ring.animate.scale(1.22), run_time=0.45, rate_func=there_and_back)

        # '?' chips on 3 WHITE ticks on "helped them survive"
        self.at("helped them survive")
        sel_chips = VGroup()
        for t_mob, direction in [(ticks_a[2], UP), (ticks_b[5], DOWN), (ticks_a[8], UP)]:
            c = chip("?", color=WHITE, size=24, pad=0.10, fill_opacity=0.22)
            c.next_to(t_mob, direction, buff=0.14)
            sel_chips.add(c)
        self.play(LaggedStart(*[FadeIn(c, scale=0.85) for c in sel_chips], lag_ratio=0.18), run_time=0.9)

        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Population Genomic Inference: Reading History and Selection"


class S02G7Analogy(SpokenScene):
    """DNA strips morph into branching paper-page bands; inherited + irregular typos; fork comparison; slow vs fast."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Title appears on opening phrase
        heading = T("Population genomic inference", size=34, color=TEXT, weight=BOLD)
        heading.move_to([1.0, 2.95, 0])

        # Start from the carried DNA strips (slightly shifted right/down for badge clearance)
        strips = build_dna_strips(x_left=-2.8, x_right=4.8, y_top=0.9, y_bot=-0.9, stroke_w=10, show_labels=False)
        self.add(strips)
        self.play(FadeIn(heading, shift=DOWN * 0.1), run_time=0.6)

        # Morph DNA strips into original page + two branching paper-page bands
        self.at("copies of a handwritten")
        orig_page = RoundedRectangle(corner_radius=0.08, width=1.6, height=0.82,
                                     stroke_color=TEXT, stroke_width=3, fill_color=TEXT, fill_opacity=0.10)
        orig_page.move_to([-4.6, 0.0, 0])
        orig_lbl = T("original", size=24, color=TEXT).next_to(orig_page, DOWN, buff=0.14)

        page_a = RoundedRectangle(corner_radius=0.08, width=6.2, height=0.62,
                                  stroke_color=BLUE, stroke_width=3, fill_color=BLUE, fill_opacity=0.12)
        page_a.move_to([1.2, 0.9, 0])
        page_b = RoundedRectangle(corner_radius=0.08, width=6.2, height=0.62,
                                  stroke_color=PURPLE, stroke_width=3, fill_color=PURPLE, fill_opacity=0.12)
        page_b.move_to([1.2, -0.9, 0])
        conn_a = Line(orig_page.get_right(), page_a.get_left(), color=BLUE, stroke_width=3.5)
        conn_b = Line(orig_page.get_right(), page_b.get_left(), color=PURPLE, stroke_width=3.5)
        conn_a.layout_ok = True
        conn_b.layout_ok = True

        self.play(
            ReplacementTransform(strips.strip_a, page_a),
            ReplacementTransform(strips.strip_b, page_b),
            ReplacementTransform(strips.fork, VGroup(orig_page, conn_a, conn_b)),
            FadeIn(orig_lbl),
            run_time=1.3,
        )

        # Inherited earlier typos + new irregular TEAL typos
        self.at("inherits earlier typos")
        rng = np.random.default_rng(14)
        base_x_rel = [-0.4, 0.25]
        base_marks = VGroup(*[
            Line([orig_page.get_center()[0] + dx, -0.22, 0],
                 [orig_page.get_center()[0] + dx, 0.22, 0], color=TEAL, stroke_width=5)
            for dx in base_x_rel
        ])
        for m in base_marks:
            m.layout_ok = True
        self.play(LaggedStart(*[GrowFromCenter(m) for m in base_marks], lag_ratio=0.2), run_time=0.6)

        # Copy parent marks onto both child page bands
        inh_a = VGroup(*[
            Line([page_a.get_left()[0] + 0.5 + i * 0.65, 0.9 - 0.2, 0],
                 [page_a.get_left()[0] + 0.5 + i * 0.65, 0.9 + 0.2, 0], color=TEAL, stroke_width=5)
            for i in range(2)
        ])
        inh_b = VGroup(*[
            Line([page_b.get_left()[0] + 0.5 + i * 0.65, -0.9 - 0.2, 0],
                 [page_b.get_left()[0] + 0.5 + i * 0.65, -0.9 + 0.2, 0], color=TEAL, stroke_width=5)
            for i in range(2)
        ])
        for m in (*inh_a, *inh_b):
            m.layout_ok = True
        self.play(
            TransformFromCopy(base_marks, inh_a),
            TransformFromCopy(base_marks, inh_b),
            run_time=1.0,
        )

        # Add new TEAL typos at irregular spacing (computed exponential gaps)
        gaps_a = rng.exponential(0.95, size=4)
        xs_new_a = page_a.get_left()[0] + 1.55 + np.cumsum(gaps_a)
        xs_new_a = xs_new_a[xs_new_a < page_a.get_right()[0] - 0.3]
        gaps_b = rng.exponential(1.05, size=4)
        xs_new_b = page_b.get_left()[0] + 1.55 + np.cumsum(gaps_b)
        xs_new_b = xs_new_b[xs_new_b < page_b.get_right()[0] - 0.3]

        new_a = make_ticks(xs_new_a, 0.9, color=TEAL, height=0.40, width=5)
        new_b = make_ticks(xs_new_b, -0.9, color=TEAL, height=0.40, width=5)

        self.at("rough average pace")
        pace_lbl = T("rough average pace", size=26, color=TEAL).move_to([1.2, 0.0, 0])
        self.play(
            LaggedStart(*[GrowFromCenter(t) for t in new_a], lag_ratio=0.22),
            LaggedStart(*[GrowFromCenter(t) for t in new_b], lag_ratio=0.26),
            FadeIn(pace_lbl),
            run_time=1.6,
        )

        # Clear page analogy for fork comparison ("more differences mean more time apart")
        self.at("more differences mean")
        old_grp = VGroup(orig_page, orig_lbl, page_a, page_b, conn_a, conn_b, base_marks, inh_a, inh_b, new_a, new_b, pace_lbl)

        # Older fork (left) vs Younger fork (right)
        def make_fork(cx, span_x, n_ticks, title, color_top, color_bot, seed):
            r = np.random.default_rng(seed)
            top = Line([cx - span_x, 0.72, 0], [cx + span_x, 0.72, 0], color=color_top, stroke_width=6)
            bot = Line([cx - span_x, -0.42, 0], [cx + span_x, -0.42, 0], color=color_bot, stroke_width=6)
            f_up = Line([cx - span_x - 0.45, 0.15, 0], [cx - span_x, 0.72, 0], color=color_top, stroke_width=4.5)
            f_dn = Line([cx - span_x - 0.45, 0.15, 0], [cx - span_x, -0.42, 0], color=color_bot, stroke_width=4.5)
            for m in (top, bot, f_up, f_dn):
                m.layout_ok = True
            k_top = n_ticks // 2
            k_bot = n_ticks - k_top

            def _spread_ticks(k):
                lo, hi = cx - span_x + 0.24, cx + span_x - 0.24
                if k == 1:
                    return np.array([(lo + hi) / 2])
                base = np.linspace(lo, hi, k)
                max_jit = 0.22 * (hi - lo) / (k - 1)
                return base + r.uniform(-max_jit, max_jit, size=k)

            xt = _spread_ticks(k_top)
            xb = _spread_ticks(k_bot)
            tks = VGroup(*make_ticks(xt, 0.72, color=TEAL, height=0.34, width=4.5),
                         *make_ticks(xb, -0.42, color=TEAL, height=0.34, width=4.5))
            head = T(title, size=26, color=TEXT, weight=BOLD).move_to([cx, 1.32, 0])
            cnt = M(f"{n_ticks} differences", size=24, color=TEAL).move_to([cx, -1.00, 0])
            return VGroup(top, bot, f_up, f_dn, head), tks, cnt

        old_fork, old_tks, old_cnt = make_fork(-1.6, 1.85, 10, "older split", BLUE, PURPLE, 21)
        yng_fork, yng_tks, yng_cnt = make_fork(3.6, 0.95, 4, "younger split", BLUE, PURPLE, 22)

        self.play(FadeOut(old_grp, run_time=0.45))
        self.play(
            Create(old_fork), Create(yng_fork),
            LaggedStart(*[GrowFromCenter(t) for t in old_tks], lag_ratio=0.08),
            LaggedStart(*[GrowFromCenter(t) for t in yng_tks], lag_ratio=0.14),
            FadeIn(old_cnt), FadeIn(yng_cnt),
            run_time=2.0,
        )

        # Slow vs fast page bands under dashed TEAL average-pace line
        self.at("unusually slowly")
        dash = DashedLine([-4.8, -1.90, 0], [3.6, -1.90, 0], color=TEAL, stroke_width=3, dash_length=0.13)
        dash.layout_ok = True
        dash_lbl = T("average pace", size=22, color=TEAL).next_to(dash, UP, buff=0.08).align_to(dash, LEFT)

        band_slow = RoundedRectangle(corner_radius=0.07, width=5.6, height=0.46,
                                     stroke_color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.08)
        band_slow.move_to([-1.2, -2.50, 0])
        lbl_slow = T("slowly: possible selection", size=22, color=TEXT).next_to(band_slow, RIGHT, buff=0.22)
        tks_slow = make_ticks([-3.1, -0.3], -2.50, color=TEAL, height=0.34, width=5)

        self.play(Create(dash), FadeIn(dash_lbl), FadeIn(band_slow), FadeIn(lbl_slow), run_time=0.6)
        self.play(LaggedStart(*[GrowFromCenter(t) for t in tks_slow], lag_ratio=0.4), run_time=0.6)

        self.at("or fast")
        band_fast = RoundedRectangle(corner_radius=0.07, width=5.6, height=0.46,
                                     stroke_color=TEXT, stroke_width=2.5, fill_color=TEXT, fill_opacity=0.08)
        band_fast.move_to([-1.2, -3.12, 0])
        lbl_fast = T("fast: possible selection", size=22, color=TEXT).next_to(band_fast, RIGHT, buff=0.22)
        xs_fast = np.linspace(-3.6, 1.2, 9)
        tks_fast = make_ticks(xs_fast, -3.12, color=TEAL, height=0.34, width=5)
        self.play(FadeIn(band_fast), FadeIn(lbl_fast),
                  LaggedStart(*[GrowFromCenter(t) for t in tks_fast], lag_ratio=0.08),
                  run_time=1.0)

        self.finish()


class S03HsNeutral(SpokenScene):
    """Hop G7->HS. Computed Wright-Fisher neutral drift in small & large pools -> matching staircases -> dated split."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Cue: Hex hops from Grade 7 to High school on "first follow neutral"
        self.at("first follow neutral")
        badge_hop(self, badge, 1, run_time=0.6)

        # Small pool (N=8) and larger pool (N=20)
        small_title = T("small pool (8 copies)", size=24, color=TEXT, weight=BOLD).move_to([-3.2, 1.15, 0])
        large_title = T("larger pool (20 copies)", size=24, color=TEXT, weight=BOLD).move_to([-3.2, -1.35, 0])

        small_frame = RoundedRectangle(corner_radius=0.14, width=4.6, height=1.55,
                                       stroke_color=GREY, stroke_width=2.5, fill_color=BG, fill_opacity=0.6)
        small_frame.move_to([-3.2, 0.08, 0])
        large_frame = RoundedRectangle(corner_radius=0.14, width=4.6, height=1.95,
                                       stroke_color=GREY, stroke_width=2.5, fill_color=BG, fill_opacity=0.6)
        large_frame.move_to([-3.2, -2.55, 0])

        def pool_dots(n, cols, center, dx=0.58, dy=0.52):
            rows = int(np.ceil(n / cols))
            dots = VGroup()
            for i in range(n):
                r, c = divmod(i, cols)
                x = center[0] + (c - (cols - 1) / 2) * dx
                y = center[1] + ((rows - 1) / 2 - r) * dy
                d = Dot([x, y, 0], radius=0.16, color=GREY, fill_opacity=0.85)
                d.layout_ok = True
                dots.add(d)
            return dots

        small_dots = pool_dots(8, 4, small_frame.get_center(), dx=0.80, dy=0.58)
        large_dots = pool_dots(20, 5, large_frame.get_center(), dx=0.72, dy=0.42)

        # Staircase plot on the right (computed fixation histories from Wright-Fisher)
        P = Plot(box=(0.4, 5.8, -1.9, 1.8), xr=(0, 40), yr=(0, 5),
                 xticks=[0, 20, 40], yticks=[0, 2, 4],
                 xlabel="generations", ylabel="fixed changes", color=GREY, size=22, label_size=24)
        mu_sim = 0.08
        avg_line = DashedLine(P.pt(0, 0), P.pt(40, 40 * mu_sim), color=TEAL, stroke_width=3, dash_length=0.12)
        avg_line.layout_ok = True
        avg_lbl = T("average rate", size=22, color=TEAL).move_to(P.pt(28, 1.75))

        # Compact legend distinguishing the two pools (neutral TEXT and TEAL; no BLUE/PURPLE collision)
        leg_s_ln = Line([0.75, 1.55, 0], [1.30, 1.55, 0], color=TEXT, stroke_width=4.0)
        leg_s_tx = T("small (8)", size=22, color=TEXT).next_to(leg_s_ln, RIGHT, buff=0.12)
        leg_l_ln = Line([0.75, 1.15, 0], [1.30, 1.15, 0], color=TEAL, stroke_width=4.5)
        leg_l_tx = T("large (20)", size=22, color=TEAL).next_to(leg_l_ln, RIGHT, buff=0.12)
        leg_s_ln.layout_ok = True
        leg_l_ln.layout_ok = True
        legend = VGroup(leg_s_ln, leg_s_tx, leg_l_ln, leg_l_tx)

        self.play(
            FadeIn(small_frame), FadeIn(small_title), FadeIn(small_dots),
            FadeIn(large_frame), FadeIn(large_title), FadeIn(large_dots),
            Create(P), Create(avg_line), FadeIn(avg_lbl), FadeIn(legend),
            run_time=1.0,
        )

        # Exact independent-site neutral Wright-Fisher substitutions (N=8 and N=20, mu=0.08)
        def _wf_track(N, n_gen, mu, seed):
            rng = np.random.default_rng(seed)
            active = []
            fixed = []
            disp_counts = []
            for g in range(n_gen):
                nxt = []
                fixed_now = False
                for k in active:
                    k2 = int(rng.binomial(N, k / N))
                    if k2 >= N:
                        fixed.append(g)
                        fixed_now = True
                    elif k2 > 0:
                        nxt.append(k2)
                active = nxt
                n_new = int(rng.poisson(N * mu))
                for _ in range(n_new):
                    active.append(1)
                if fixed_now:
                    disp_counts.append(N)
                else:
                    # Show count of the leading drifting mutation (never clamped solid N unless fixed)
                    disp_counts.append(max(active) if active else 0)
            return disp_counts, fixed

        cnt_s, fixed_s = _wf_track(8, 40, mu=mu_sim, seed=1)
        cnt_l, fixed_l = _wf_track(20, 40, mu=mu_sim, seed=28)

        t_gen = ValueTracker(0.0)
        def _step_pts(fixed_gens, g_now):
            pts = [P.pt(0, 0)]
            c = 0
            for fg in fixed_gens:
                if fg <= g_now:
                    pts.append(P.pt(fg, c))
                    c += 1
                    pts.append(P.pt(fg, c))
            pts.append(P.pt(min(g_now, 40), c))
            return pts

        stair_s = always_redraw(lambda: VMobject(stroke_color=TEXT, stroke_width=4.0, fill_opacity=0)
                                .set_points_as_corners(_step_pts(fixed_s, t_gen.get_value())))
        stair_l = always_redraw(lambda: VMobject(stroke_color=TEAL, stroke_width=4.5, fill_opacity=0)
                                .set_points_as_corners(_step_pts(fixed_l, t_gen.get_value())))
        stair_s.layout_ok = True
        stair_l.layout_ok = True
        self.add(stair_s, stair_l)

        dot_rng = np.random.default_rng(77)
        def _color_count(dots, k, n):
            chosen = set(dot_rng.choice(n, size=min(k, n), replace=False).tolist()) if k > 0 else set()
            return [dots[i].animate.set_color(TEAL if i in chosen else GREY) for i in range(n)]

        self.at("bigger populations make more")
        for g_step, rt in [(4, 0.65), (8, 0.65), (12, 0.65)]:
            self.play(*_color_count(small_dots, cnt_s[g_step], 8),
                      *_color_count(large_dots, cnt_l[g_step], 20),
                      t_gen.animate.set_value(g_step), run_time=rt)

        self.at("less likely to spread")
        for g_step, rt in [(16, 0.65), (20, 0.65), (24, 0.65)]:
            self.play(*_color_count(small_dots, cnt_s[g_step], 8),
                      *_color_count(large_dots, cnt_l[g_step], 20),
                      t_gen.animate.set_value(g_step), run_time=rt)

        self.at("reach every copy")
        for g_step, rt in [(28, 0.7), (34, 0.7), (39, 0.8)]:
            self.play(*_color_count(small_dots, cnt_s[g_step], 8),
                      *_color_count(large_dots, cnt_l[g_step], 20),
                      t_gen.animate.set_value(40 if g_step == 39 else g_step), run_time=rt)

        # Dated split calibration ("One dated split turns counts into years")
        self.at("one dated split")
        self.play(
            FadeOut(VGroup(small_frame, small_title, small_dots, large_frame, large_title, large_dots,
                           P, avg_line, avg_lbl, legend, stair_s, stair_l)),
            run_time=0.5,
        )

        # Time axis at bottom
        t_axis = Arrow([-4.8, -2.15, 0], [5.4, -2.15, 0], color=TEXT, stroke_width=4,
                       max_tip_length_to_length_ratio=0.04, buff=0)
        t_axis.layout_ok = True
        t_lbl = T("time (relative scale)", size=24, color=TEXT).next_to(t_axis, DOWN, buff=0.18)

        # Reference fork (1x time, 4 TEAL ticks)
        ref_x = 1.0
        ref_top = Line([ref_x, 0.95, 0], [4.6, 0.95, 0], color=TEXT, stroke_width=6)
        ref_bot = Line([ref_x, 0.10, 0], [4.6, 0.10, 0], color=TEXT, stroke_width=6)
        ref_f1 = Line([ref_x - 0.5, 0.525, 0], [ref_x, 0.95, 0], color=TEXT, stroke_width=4.5)
        ref_f2 = Line([ref_x - 0.5, 0.525, 0], [ref_x, 0.10, 0], color=TEXT, stroke_width=4.5)
        ref_tks = VGroup(*make_ticks([1.7, 3.6], 0.95, color=TEAL, height=0.34, width=4.5),
                         *make_ticks([2.2, 4.1], 0.10, color=TEAL, height=0.34, width=4.5))
        ref_lbl = T("known split date (4 changes)", size=22, color=TEAL).move_to([2.6, 1.42, 0])
        ref_drop = DashedLine([ref_x - 0.5, 0.525, 0], [ref_x - 0.5, -2.15, 0], color=TEAL, stroke_width=3, dash_length=0.10)
        ref_drop.layout_ok = True
        ref_mk = Dot([ref_x - 0.5, -2.15, 0], radius=0.11, color=TEAL)

        # Species A-B fork (2x time, 8 TEAL ticks)
        ab_x = -2.6
        ab_top = Line([ab_x, -0.55, 0], [4.6, -0.55, 0], color=BLUE, stroke_width=7)
        ab_bot = Line([ab_x, -1.40, 0], [4.6, -1.40, 0], color=PURPLE, stroke_width=7)
        ab_f1 = Line([ab_x - 0.5, -0.975, 0], [ab_x, -0.55, 0], color=BLUE, stroke_width=5)
        ab_f2 = Line([ab_x - 0.5, -0.975, 0], [ab_x, -1.40, 0], color=PURPLE, stroke_width=5)
        ab_tks = VGroup(*make_ticks([-1.9, -0.2, 1.4, 3.5], -0.55, color=TEAL, height=0.36, width=4.5),
                        *make_ticks([-1.1, 0.7, 2.3, 4.2], -1.40, color=TEAL, height=0.36, width=4.5))
        ab_lbl = T("Species A & B (8 changes)", size=22, color=TEXT).move_to([-0.3, -0.15, 0])
        ab_drop = DashedLine([ab_x - 0.5, -0.975, 0], [ab_x - 0.5, -2.15, 0], color=GOLD, stroke_width=3, dash_length=0.10)
        ab_drop.layout_ok = True
        ab_mk = Dot([ab_x - 0.5, -2.15, 0], radius=0.12, color=GOLD)
        est_lbl = T("estimated split", size=24, color=GOLD, weight=BOLD).next_to(ab_mk, UP, buff=0.14).shift(LEFT * 0.8)

        self.play(
            Create(t_axis), FadeIn(t_lbl),
            Create(ref_top), Create(ref_bot), Create(ref_f1), Create(ref_f2),
            FadeIn(ref_tks), FadeIn(ref_lbl),
            Create(ref_drop), FadeIn(ref_mk),
            run_time=1.2,
        )
        self.at("into years")
        self.play(
            Create(ab_top), Create(ab_bot), Create(ab_f1), Create(ab_f2),
            FadeIn(ab_tks), FadeIn(ab_lbl),
            Create(ab_drop), FadeIn(ab_mk), FadeIn(est_lbl),
            run_time=1.2,
        )

        self.finish()


class S04HsCodons(SpokenScene):
    """Codons to amino acids: CTG->CTA (synonymous, TEAL) and CTG->CCG (nonsynonymous, GOLD) + copy frequencies."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Row of 5 codons above 5 linked protein beads
        codons = ["ATG", "CTG", "GCA", "TTC", "GAA"]
        aas = ["Met", "Leu", "Ala", "Phe", "Glu"]
        xs = [-3.0, -1.0, 1.0, 3.0, 5.0]
        y_dna = 1.15
        y_aa = -0.35

        dna_lbl = T("DNA letters", size=26, color=TEXT, weight=BOLD).move_to([1.0, 2.75, 0])
        aa_lbl = T("protein building blocks", size=26, color=TEXT, weight=BOLD).move_to([1.0, -1.18, 0])

        codon_boxes = VGroup()
        links = VGroup()
        beads = VGroup()
        for x, cod, aa in zip(xs, codons, aas):
            cb = RoundedRectangle(corner_radius=0.10, width=1.42, height=0.72,
                                  stroke_color=BLUE, stroke_width=2.5, fill_color=BLUE, fill_opacity=0.12)
            cb.move_to([x, y_dna, 0])
            ct = M(cod, size=30, color=TEXT, weight=BOLD).move_to(cb)
            codon_boxes.add(VGroup(cb, ct))
            ln = Line([x, y_dna - 0.36, 0], [x, y_aa + 0.44, 0], color=GREY, stroke_width=3)
            ln.layout_ok = True
            links.add(ln)
            bd = Circle(radius=0.44, stroke_color=TEXT, stroke_width=3, fill_color=BG, fill_opacity=0.95)
            bd.move_to([x, y_aa, 0])
            at = T(aa, size=24, color=TEXT, weight=BOLD).move_to(bd)
            beads.add(VGroup(bd, at))

        # Chain backbone connecting beads
        chain = Line([xs[0], y_aa, 0], [xs[-1], y_aa, 0], color=GREY, stroke_width=5)
        chain.set_z_index(-1)
        chain.layout_ok = True

        # Start with the DNA codon row immediately so the opening frame is never sparse
        self.add(dna_lbl)
        self.play(LaggedStart(*[FadeIn(cb, shift=DOWN * 0.1) for cb in codon_boxes], lag_ratio=0.12), run_time=1.0)

        self.at("one amino acid")
        self.play(
            Create(chain),
            LaggedStart(*[Create(l) for l in links], lag_ratio=0.08),
            LaggedStart(*[FadeIn(b, scale=0.85) for b in beads], lag_ratio=0.12),
            FadeIn(aa_lbl),
            run_time=1.5,
        )

        # Synonymous change: CTG -> CTA (last letter TEAL, bead stays Leu)
        self.at("synonymous changes")
        target_cb = codon_boxes[1][0]
        old_cod = codon_boxes[1][1]
        cta_txt = M("CTA", size=30, color=TEXT, weight=BOLD).move_to(target_cb)
        cta_txt[2].set_color(TEAL)
        syn_tag = chip("synonymous: Leu → Leu", color=TEAL, size=24, pad=0.14).next_to(target_cb, UP, buff=0.22)
        self.play(
            target_cb.animate.set_stroke(TEAL, width=3.5),
            ReplacementTransform(old_cod, cta_txt),
            FadeIn(syn_tag),
            run_time=0.9,
        )
        self.play(beads[1][0].animate.set_stroke(TEAL, width=4.5), run_time=0.35)

        self.at("neutral baseline")
        baseline = DashedLine([-3.8, -1.62, 0], [5.8, -1.62, 0], color=TEAL, stroke_width=3.5, dash_length=0.13)
        baseline.layout_ok = True
        base_lbl = T("assumed neutral reference", size=22, color=TEAL).next_to(baseline, DOWN, buff=0.10).align_to(baseline, RIGHT)
        self.play(Create(baseline), FadeIn(base_lbl), run_time=0.8)

        # Nonsynonymous change: CTG -> CCG (middle letter GOLD, bead Leu -> Pro)
        self.at("non synonymous")
        ccg_txt = M("CCG", size=30, color=TEXT, weight=BOLD).move_to(target_cb)
        ccg_txt[1].set_color(GOLD)
        nonsyn_tag = chip("nonsynonymous: Leu → Pro", color=GOLD, size=24, pad=0.14).next_to(target_cb, UP, buff=0.22)
        pro_bead = VGroup(
            Circle(radius=0.44, stroke_color=GOLD, stroke_width=4, fill_color=GOLD, fill_opacity=0.22).move_to(beads[1][0]),
            T("Pro", size=24, color=GOLD, weight=BOLD).move_to(beads[1][0]),
        )
        self.play(
            target_cb.animate.set_stroke(GOLD, width=3.5),
            ReplacementTransform(cta_txt, ccg_txt),
            swap(syn_tag, nonsyn_tag, run_time=0.5),
            ReplacementTransform(beads[1], pro_bead),
            run_time=1.0,
        )

        # Two rows showing GOLD copy becoming commoner in one row and rarer in another
        self.at("favor or remove")
        traj_fav = wright_fisher_selected(12, 6, s=+0.6, seed=3, init_k=3)
        traj_rem = wright_fisher_selected(12, 6, s=-0.5, seed=9, init_k=6)

        fav_lbl = T("favored:", size=22, color=TEXT).move_to([-4.5, -2.35, 0], aligned_edge=LEFT)
        rem_lbl = T("removed:", size=22, color=TEXT).move_to([-4.5, -2.95, 0], aligned_edge=LEFT)

        def row_dots(y, k, n=12, x0=-2.6, dx=0.52):
            g = VGroup()
            for i in range(n):
                col = GOLD if i < k else GREY
                d = Dot([x0 + i * dx, y, 0], radius=0.15, color=col)
                d.layout_ok = True
                g.add(d)
            return g

        fav_dots = row_dots(-2.35, traj_fav[0])
        rem_dots = row_dots(-2.95, traj_rem[0])
        self.play(FadeIn(fav_lbl), FadeIn(rem_lbl), FadeIn(fav_dots), FadeIn(rem_dots), run_time=0.45)

        for step in (2, 4, 5):
            k_f, k_r = traj_fav[step], traj_rem[step]
            self.play(
                *[fav_dots[i].animate.set_color(GOLD if i < k_f else GREY) for i in range(12)],
                *[rem_dots[i].animate.set_color(GOLD if i < k_r else GREY) for i in range(12)],
                run_time=0.55,
            )

        self.finish()


class S05HsUses(SpokenScene):
    """Three quick schematic objects popping in left to right, one per spoken clause."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        strips = build_dna_strips(x_left=-1.2, x_right=5.6, y_top=2.75, y_bot=2.25, stroke_w=6, show_labels=False)
        strips.set_opacity(0.45)
        self.add(badge, tag, strips)

        # 1. Virus lineage tree icon (epidemiologist)
        self.at("epidemiologists")
        tx = -4.2
        tree = VGroup(
            Line([tx - 1.1, 0.1, 0], [tx - 0.3, 0.1, 0], color=TEAL, stroke_width=4.5),
            Line([tx - 0.3, 0.1, 0], [tx + 0.3, 0.75, 0], color=TEAL, stroke_width=4),
            Line([tx - 0.3, 0.1, 0], [tx + 0.3, -0.55, 0], color=TEAL, stroke_width=4),
            Line([tx + 0.3, 0.75, 0], [tx + 1.0, 1.05, 0], color=BLUE, stroke_width=3.5),
            Line([tx + 0.3, 0.75, 0], [tx + 1.0, 0.45, 0], color=BLUE, stroke_width=3.5),
            Line([tx + 0.3, -0.55, 0], [tx + 1.0, -0.25, 0], color=PURPLE, stroke_width=3.5),
            Line([tx + 0.3, -0.55, 0], [tx + 1.0, -0.85, 0], color=PURPLE, stroke_width=3.5),
        )
        for m in tree:
            m.layout_ok = True
        lbl1 = T("viral splits", size=24, color=TEXT).move_to([tx, -1.45, 0])
        job1 = T("epidemiologist", size=24, color=GOLD, weight=BOLD).move_to([tx, -1.95, 0])
        self.play(LaggedStart(*[Create(m) for m in tree], lag_ratio=0.12), FadeIn(lbl1), FadeIn(job1), run_time=1.3)

        # 2. Past population size line chart (conservation biologist)
        self.at("conservation biologists")
        P2 = Plot(box=(-1.3, 1.4, -0.85, 0.95), xr=(0, 10), yr=(0, 10), color=GREY, stroke=3)
        t_pop = ValueTracker(0.0)
        pop_fn = lambda x: 3.5 + 3.2 * np.sin(x * 0.55) + 0.3 * x
        pop_curve = P2.live_curve(pop_fn, t_pop, color=TEAL, width=4.5)
        lbl2 = T("estimated past size", size=24, color=TEXT).move_to([0.05, -1.45, 0])
        job2 = T("conservation biologist", size=24, color=GOLD, weight=BOLD).move_to([0.05, -1.95, 0])
        self.play(Create(P2), FadeIn(lbl2), FadeIn(job2), run_time=0.5)
        self.add(pop_curve)
        self.play(t_pop.animate.set_value(10.0), run_time=1.4)

        # 3. Gene strip with highlighted selection candidate (evolutionary biologist)
        self.at("evolutionary biologists")
        gx = 4.35
        g_strip = Line([gx - 1.35, 0.1, 0], [gx + 1.35, 0.1, 0], color=BLUE, stroke_width=8)
        g_strip.layout_ok = True
        g_ticks = make_ticks([gx - 0.9, gx - 0.35, gx + 0.45, gx + 1.0], 0.1, color=TEAL, height=0.38, width=4)
        cand = Line([gx + 0.05, -0.25, 0], [gx + 0.05, 0.45, 0], color=GOLD, stroke_width=7)
        cand.layout_ok = True
        cand_ring = Circle(radius=0.34, color=GOLD, stroke_width=3.5).move_to([gx + 0.05, 0.1, 0])
        cand_ring.layout_ok = True
        lbl3 = T("selection candidate", size=24, color=TEXT).move_to([gx, -1.45, 0])
        job3 = T("evolutionary biologist", size=24, color=GOLD, weight=BOLD).move_to([gx, -1.95, 0])
        self.play(Create(g_strip), FadeIn(g_ticks), Create(cand), Create(cand_ring),
                  FadeIn(lbl3), FadeIn(job3), run_time=1.2)

        self.finish()


class S06ColReadout(SpokenScene):
    """Hop HS->Col. Sort possible single-letter mutations (computed from CODON_TABLE), grow dN/dS bars, glide ratio pointer."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        strips = build_dna_strips(x_left=-1.2, x_right=5.6, y_top=2.75, y_bot=2.25, stroke_w=6, show_labels=False)
        self.add(badge, tag, strips)

        # Cue: Hex hops from High school to College on "most possible letter"
        self.at("most possible letter")
        badge_hop(self, badge, 2, run_time=0.6)

        # Compute actual synonymous vs nonsynonymous single-letter changes for a 4-codon region
        sample_codons = ["ATG", "CTG", "GCA", "TTC"]
        n_syn = 0
        n_non = 0
        for cod in sample_codons:
            aa0 = CODON_TABLE[cod]
            for pos in range(3):
                for b in BASES:
                    if b == cod[pos]:
                        continue
                    alt = cod[:pos] + b + cod[pos + 1:]
                    aa1 = CODON_TABLE.get(alt, "Stop")
                    if aa1 == "Stop":
                        continue
                    if aa1 == aa0:
                        n_syn += 1
                    else:
                        n_non += 1

        # Draw two sorting piles scaled to exact counts
        # Build bars representing possible sites (n_non GOLD vs n_syn TEAL)
        bar_base = 0.25
        scale_h = 0.048
        pile_non = Rectangle(width=1.45, height=n_non * scale_h, stroke_color=GOLD, stroke_width=3,
                             fill_color=GOLD, fill_opacity=0.28).move_to([-3.65, bar_base + n_non * scale_h / 2, 0])
        pile_syn = Rectangle(width=1.45, height=n_syn * scale_h, stroke_color=TEAL, stroke_width=3,
                             fill_color=TEAL, fill_opacity=0.28).move_to([-0.85, bar_base + n_syn * scale_h / 2, 0])
        lbl_non = T("changes\namino acid", size=22, color=GOLD, line_spacing=0.85).next_to(pile_non, DOWN, buff=0.12)
        lbl_syn = T("keeps\namino acid", size=22, color=TEAL, line_spacing=0.85).next_to(pile_syn, DOWN, buff=0.12)
        cnt_non = M(f"{n_non} sites", size=24, color=GOLD).next_to(pile_non, UP, buff=0.10)
        cnt_syn = M(f"{n_syn} sites", size=24, color=TEAL).next_to(pile_syn, UP, buff=0.10)

        self.play(
            GrowFromEdge(pile_non, DOWN), GrowFromEdge(pile_syn, DOWN),
            FadeIn(lbl_non), FadeIn(lbl_syn), FadeIn(cnt_non), FadeIn(cnt_syn),
            run_time=1.6,
        )

        # Rate bars dN and dS on the right
        self.at("per possible site")
        div_arrow = Arrow([0.2, 0.78, 0], [1.4, 0.78, 0], color=TEXT, stroke_width=3.5, buff=0.1)
        div_lbl = T("÷ sites", size=22, color=TEXT).next_to(div_arrow, UP, buff=0.10)
        dn_bar = Rectangle(width=1.15, height=1.05, stroke_color=GOLD, stroke_width=3,
                           fill_color=GOLD, fill_opacity=0.55).move_to([2.4, bar_base + 0.525, 0])
        ds_bar = Rectangle(width=1.15, height=1.05, stroke_color=TEAL, stroke_width=3,
                           fill_color=TEAL, fill_opacity=0.55).move_to([4.1, bar_base + 0.525, 0])
        dn_lbl = M("dN", size=28, color=GOLD, weight=BOLD).next_to(dn_bar, DOWN, buff=0.14)
        ds_lbl = M("dS", size=28, color=TEAL, weight=BOLD).next_to(ds_bar, DOWN, buff=0.14)

        self.play(Create(div_arrow), FadeIn(div_lbl), run_time=0.5)
        self.at("dN and dS")
        self.play(
            GrowFromEdge(dn_bar, DOWN), GrowFromEdge(ds_bar, DOWN),
            FadeIn(dn_lbl), FadeIn(ds_lbl),
            run_time=0.9,
        )

        # Open-ended ratio scale below — attach assumption cleanly BELOW the dashed '1' line
        self.at("if synonymous changes")
        sc = ratio_scale(x_left=-5.0, x_right=5.2, y=-2.15, show_assumption=False, show_zones=False)
        sc.z_low = T("Below 1: removal", size=24, color=TEXT).move_to([(sc.x_left + sc.x_one) / 2, sc.y_line + 1.12, 0])
        sc.z_hi = T("Above 1: favoring", size=24, color=TEXT).move_to([(sc.x_one + sc.x_right) / 2 + 0.1, sc.y_line + 1.12, 0])
        sc.assump = T("if synonymous changes are neutral", size=22, color=TEAL).move_to([sc.x_one, sc.y_line - 1.15, 0])
        sc.add(sc.z_low, sc.z_hi, sc.assump)
        self.play(Create(sc), run_time=1.0)

        ratio_tr = ValueTracker(1.0)
        def _clean_ptr():
            v = max(0.0, ratio_tr.get_value())
            px = sc.val_to_x(v)
            py = sc.y_line
            tri = Triangle(color=GOLD, fill_color=GOLD, fill_opacity=1.0, stroke_width=0)
            tri.scale(0.14).rotate(PI).move_to([px, py + 0.15, 0])
            tri.layout_ok = True
            lbl = M("dN/dS = {:.2f}".format(v), size=22, color=GOLD, weight=BOLD).next_to(tri, UP, buff=0.14)
            bg_rect = BackgroundRectangle(lbl, fill_color=BG, fill_opacity=0.94, buff=0.06)
            bg_rect.layout_ok = True
            return VGroup(tri, bg_rect, lbl)
        ptr = always_redraw(_clean_ptr)

        self.at("near one")
        self.add(ptr)
        self.play(ratio_tr.animate.set_value(1.0), run_time=0.4)

        self.at("below one")
        self.play(ratio_tr.animate.set_value(0.35), dn_bar.animate.stretch_to_fit_height(0.42, about_edge=DOWN),
                  run_time=1.1)

        self.at("above one")
        self.play(ratio_tr.animate.set_value(1.75), dn_bar.animate.stretch_to_fit_height(1.55, about_edge=DOWN),
                  run_time=1.1)

        self.finish()


def build_predict_backdrop():
    """Shared exact-scale backdrop for s07_col_predict, s08_pause, and s09_col_answer."""
    tag = scope_tag("schematic, illustrative values")
    strips = build_dna_strips(x_left=-2.0, x_right=5.6, y_top=2.75, y_bot=2.25, stroke_w=6, show_labels=False)
    # Exact 10:1 bar heights grouped on LEFT (clear of the 'Above 1: favoring' ratio zone)
    y0 = -0.35
    h_ds = 2.00
    h_dn = h_ds * (0.004 / 0.040)
    dn_bar = Rectangle(width=1.25, height=h_dn, stroke_color=GOLD, stroke_width=3,
                       fill_color=GOLD, fill_opacity=0.65).move_to([-3.6, y0 + h_dn / 2, 0])
    ds_bar = Rectangle(width=1.25, height=h_ds, stroke_color=TEAL, stroke_width=3,
                       fill_color=TEAL, fill_opacity=0.65).move_to([-1.6, y0 + h_ds / 2, 0])
    dn_lbl = M("dN = 0.004", size=24, color=GOLD, weight=BOLD).next_to(dn_bar, UP, buff=0.12)
    ds_lbl = M("dS = 0.040", size=24, color=TEAL, weight=BOLD).next_to(ds_bar, UP, buff=0.12)
    base_ln = Line([-4.6, y0, 0], [-0.6, y0, 0], color=GREY, stroke_width=3)
    base_ln.layout_ok = True
    sc = ratio_scale(x_left=-5.0, x_right=5.2, y=-2.15, show_assumption=False, show_zones=True)
    g = VGroup(tag, strips, base_ln, dn_bar, ds_bar, dn_lbl, ds_lbl, sc)
    g.dn_bar, g.ds_bar, g.dn_lbl, g.ds_lbl, g.sc, g.y0 = dn_bar, ds_bar, dn_lbl, ds_lbl, sc, y0
    return g


class S07ColPredict(SpokenScene):
    """Exact 10:1 bars dN=0.004 and dS=0.040 with open-ended ratio scale and question card (no pointer)."""

    def construct(self):
        badge = level_badge(2)
        bg = build_predict_backdrop()
        self.add(badge, bg.sc)
        self.play(FadeIn(bg[0]), FadeIn(bg[1]), Create(bg[2]), run_time=0.8)

        # Hide bars initially and grow them on their spoken values
        self.at("dN of")
        self.play(GrowFromEdge(bg.dn_bar, DOWN), FadeIn(bg.dn_lbl), run_time=1.0)

        self.at("its dS is")
        self.play(GrowFromEdge(bg.ds_bar, DOWN), FadeIn(bg.ds_lbl), run_time=1.4)

        self.at("what does the ratio")
        q = question_card("What does the ratio suggest?", left=-5.4, y=-3.32, color=GOLD, size=28, max_w=7.6)
        self.play(FadeIn(q, shift=UP * 0.12), run_time=0.7)

        self.finish()


class S08Pause(PredictPause):
    QUESTION = "What does the ratio suggest?"
    CARD = {"left": -5.4, "y": -3.32, "size": 28, "max_w": 7.6}
    RING_AT = (5.6, -0.5, 0)
    SECONDS = 4.5

    def backdrop(self):
        return build_predict_backdrop()

    def construct(self):
        badge = level_badge(2)
        bg = self.backdrop()
        q = question_card(self.QUESTION, self.OPTIONS, chips_at=self.CHIPS_AT, **self.CARD)
        self.add(badge, bg, q)
        # No progress bar / countdown ring per script.json; slow ambient shimmer on dashed reference mark.
        ref = bg.sc.ref_line
        self.play(ref.animate.set_stroke(opacity=0.35), run_time=1.5, rate_func=smooth)
        self.play(ref.animate.set_stroke(opacity=1.0), run_time=1.5, rate_func=smooth)
        self.play(ref.animate.set_stroke(opacity=0.45), run_time=1.5, rate_func=smooth)
        self.finish()


class S09ColAnswer(SpokenScene):
    """Division 0.004 / 0.040 = 0.10, single ValueTracker drives pointer to 0.10, then 20-site profile hiding one favored site."""

    def construct(self):
        badge = level_badge(2)
        bg = build_predict_backdrop()
        # Keep everything visible except add pointer when answer arrives
        self.add(badge, bg)

        eq_left = M("0.004 ÷ 0.040", size=32, color=TEXT, weight=BOLD).move_to([2.65, 0.90, 0])
        eq_res = M("= 0.10", size=38, color=GOLD, weight=BOLD).next_to(eq_left, DOWN, buff=0.20)

        self.at("divided by")
        self.play(FadeIn(eq_left, shift=LEFT * 0.15), run_time=0.9)

        # Single ValueTracker drives pointer sliding smoothly to 0.10 right as narrator says "is 0.10"
        ratio_tr = ValueTracker(1.0)
        ptr = make_ratio_pointer(bg.sc, ratio_tr, label_fmt="{:.2f}", color=GOLD, size=24)

        self.at("is 0 10")
        self.add(ptr)
        self.play(
            FadeIn(eq_res, scale=0.9),
            ratio_tr.animate.set_value(0.10),
            run_time=1.1,
            rate_func=smooth,
        )

        self.at("one tenth")
        tenth_tag = T("1/10 of synonymous rate", size=22, color=GOLD).move_to([2.65, -0.25, 0])
        self.play(FadeIn(tenth_tag), run_time=0.5)

        # On "whole gene average" transition arithmetic to 20-site hypothetical gene profile
        # Mean of 19 sites at 0.04 plus 1 site at 1.24 = (0.76 + 1.24)/20 = 2.00/20 = 0.10 exactly!
        self.at("whole gene average")
        self.play(
            FadeOut(VGroup(eq_left, eq_res, tenth_tag, bg.dn_bar, bg.ds_bar, bg.dn_lbl, bg.ds_lbl, bg[2])),
            run_time=0.5,
        )

        vals = [0.04] * 20
        vals[13] = 1.24
        assert abs(sum(vals) / len(vals) - 0.10) < 1e-9

        x0, x1 = -4.2, 4.6
        y_base = -0.35
        w_bar = (x1 - x0) / 20 - 0.06
        h_scale = 1.28
        site_bars = VGroup()
        for i, v in enumerate(vals):
            bx = x0 + (i + 0.5) * (x1 - x0) / 20
            col = GOLD if i == 13 else TEAL
            bh = max(0.08, v * h_scale)
            rect = Rectangle(width=w_bar, height=bh, stroke_color=col, stroke_width=2,
                             fill_color=col, fill_opacity=0.65).move_to([bx, y_base + bh / 2, 0])
            rect.layout_ok = True
            site_bars.add(rect)
        base_s = Line([x0 - 0.1, y_base, 0], [x1 + 0.1, y_base, 0], color=GREY, stroke_width=3)
        base_s.layout_ok = True
        brace = Brace(VGroup(site_bars[0], site_bars[-1]), DOWN, color=TEXT, buff=0.10)
        avg_lbl = T("whole-gene average 0.10", size=24, color=TEXT).next_to(brace, DOWN, buff=0.08)

        self.play(Create(base_s), LaggedStart(*[GrowFromEdge(b, DOWN) for b in site_bars], lag_ratio=0.03),
                  Create(brace), FadeIn(avg_lbl), run_time=1.3)

        self.at("hide a few favored")
        fav_q = chip("? possible favored site", color=GOLD, size=24, pad=0.12).next_to(site_bars[13], UP, buff=0.16)
        self.play(FadeIn(fav_q, shift=DOWN * 0.12), run_time=0.7)

        self.finish()


class S10GradControls(SpokenScene):
    """Hop Col->Grad. Unequal rates on fork; hidden double hit A->G->T; GREEN vs CORAL null simulation clouds."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Cue: Hex hops from College to Graduate on "what could fool"
        self.at("what could fool")
        badge_hop(self, badge, 3, run_time=0.6)

        # 1. Unequal rates on the two branches of the A-B fork
        self.at("steady rate")
        strips = build_dna_strips(x_left=-2.4, x_right=4.8, y_top=1.1, y_bot=0.1, stroke_w=7, show_labels=False)
        tks_fast = make_ticks([-1.9, -0.9, 0.0, 1.1, 2.0, 3.1, 4.1], 1.1, color=TEAL, height=0.36, width=4.5)
        tks_slow = make_ticks([-0.6, 2.7], 0.1, color=TEAL, height=0.36, width=4.5)
        rate_tag = T("rates can differ", size=24, color=TEXT).next_to(strips.strip_a, UP, buff=0.18).align_to(strips.strip_a, RIGHT)
        self.play(Create(strips), LaggedStart(*[GrowFromCenter(t) for t in tks_fast], lag_ratio=0.1),
                  LaggedStart(*[GrowFromCenter(t) for t in tks_slow], lag_ratio=0.35),
                  FadeIn(rate_tag), run_time=1.3)

        # 2. Double hit at one site: A -> G -> T
        self.at("change twice")
        site_box = RoundedRectangle(corner_radius=0.10, width=1.1, height=0.80,
                                    stroke_color=WHITE, stroke_width=3, fill_color=BG, fill_opacity=0.9).move_to([-1.2, -1.0, 0])
        l_a = M("A", size=38, color=TEXT, weight=BOLD).move_to(site_box)
        l_g = M("G", size=38, color=WHITE, weight=BOLD).move_to(site_box)
        l_t = M("T", size=38, color=WHITE, weight=BOLD).move_to(site_box)
        seen_1 = M("seen 1, happened 1", size=24, color=TEXT).next_to(site_box, RIGHT, buff=0.4)
        seen_2 = M("seen 1, happened 2", size=24, color=GOLD).next_to(site_box, RIGHT, buff=0.4)

        self.play(FadeIn(site_box), FadeIn(l_a), FadeIn(seen_1), run_time=0.4)
        self.play(ReplacementTransform(l_a, l_g), run_time=0.55)
        self.play(ReplacementTransform(l_g, l_t), swap(seen_1, seen_2, run_time=0.5), run_time=0.7)

        self.at("corrected")
        corr_tag = chip("corrected count", color=TEAL, size=22, pad=0.12).next_to(seen_2, RIGHT, buff=0.35)
        self.play(FadeIn(corr_tag), run_time=0.5)

        # 3. Simulate gene under null (no selection): GREEN expected vs CORAL weak evidence
        self.at("simulate our gene")
        self.play(FadeOut(VGroup(strips, tks_fast, tks_slow, rate_tag, site_box, l_t, seen_2, corr_tag)), run_time=0.45)

        sc = ratio_scale(x_left=-5.0, x_right=5.2, y=-2.15, show_assumption=False, show_zones=False)
        sc.z_low = T("Below 1: removal", size=24, color=TEXT).move_to([(sc.x_left + sc.x_one) / 2, sc.y_line - 0.92, 0])
        sc.z_hi = T("Above 1: favoring", size=24, color=TEXT).move_to([(sc.x_one + sc.x_right) / 2 + 0.1, sc.y_line - 0.92, 0])
        sc.add(sc.z_low, sc.z_hi)

        obs_x = sc.val_to_x(0.10)
        obs_tri = Triangle(color=GOLD, fill_color=GOLD, fill_opacity=1.0, stroke_width=0)
        obs_tri.scale(0.13).rotate(PI).move_to([obs_x, sc.y_line + 0.14, 0])
        obs_tri.layout_ok = True
        obs_line = DashedLine([obs_x, sc.y_line, 0], [obs_x, 0.95, 0], color=GOLD, stroke_width=3, dash_length=0.10)
        obs_line.layout_ok = True
        obs_lbl = M("observed 0.10", size=22, color=GOLD, weight=BOLD).move_to([obs_x, 1.22, 0])
        obs_lbl_bg = BackgroundRectangle(obs_lbl, fill_color=BG, fill_opacity=0.92, buff=0.05)
        obs_lbl_bg.layout_ok = True
        obs_ptr = VGroup(obs_tri, obs_lbl_bg, obs_lbl)
        sim_lbl = T("simulated genes (no selection, schematic)", size=24, color=TEXT).move_to([1.3, 1.68, 0])

        self.play(Create(sc), Create(obs_line), FadeIn(obs_ptr), FadeIn(sim_lbl), run_time=0.8)

        # GREEN cloud: tight around 1.0 (rare to fall as low as 0.10)
        rng = np.random.default_rng(101)
        green_vals = np.clip(rng.normal(1.0, 0.22, size=28), 0.32, 1.85)
        green_dots = VGroup()
        bins = {}
        for v in green_vals:
            bx = round(sc.val_to_x(v) * 4) / 4
            row = bins.get(bx, 0)
            bins[bx] = row + 1
            d = Dot([bx, sc.y_line + 0.28 + row * 0.20, 0], radius=0.08, color=GREEN, fill_opacity=0.88)
            d.layout_ok = True
            green_dots.add(d)

        self.at("no selection")
        self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.6) for d in green_dots], lag_ratio=0.04), run_time=1.8)

        # CORAL cloud: wide spread, many fall as low as 0.10 (weak evidence)
        self.at("as low as ours")
        coral_vals = np.clip(rng.lognormal(mean=-0.35, sigma=0.95, size=34), 0.04, 1.95)
        coral_dots = VGroup()
        bins2 = {}
        for v in coral_vals:
            bx = round(sc.val_to_x(v) * 4) / 4
            row = bins2.get(bx, 0)
            bins2[bx] = row + 1
            d = Dot([bx, sc.y_line + 0.28 + row * 0.20, 0], radius=0.08, color=CORAL, fill_opacity=0.88)
            d.layout_ok = True
            coral_dots.add(d)
        weak_tag = chip("weak evidence", color=CORAL, size=24, pad=0.12).move_to([-2.4, 0.55, 0])

        self.play(FadeOut(green_dots, run_time=0.4))
        self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.6) for d in coral_dots], lag_ratio=0.04), run_time=1.5)
        self.at("are common")
        self.play(FadeIn(weak_tag), run_time=0.6)

        self.finish()


class S11GradLimits(SpokenScene):
    """'Clue, not proof'; small vs large pool drift of slightly harmful GOLD allele; lowering dS inflates ratio; assay curve."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Start with the ratio scale & 'clue, not proof' stamp over 0.10
        sc = ratio_scale(x_left=-5.0, x_right=5.2, y=-2.25, show_assumption=False, show_zones=False)
        sc.z_low = T("Below 1: removal", size=24, color=TEXT).move_to([(sc.x_left + sc.x_one) / 2, sc.y_line - 0.90, 0])
        sc.z_hi = T("Above 1: favoring", size=24, color=TEXT).move_to([(sc.x_one + sc.x_right) / 2 + 0.1, sc.y_line - 0.90, 0])
        sc.add(sc.z_low, sc.z_hi)

        ds_tr = ValueTracker(0.040)
        dn_val = 0.004
        ptr = make_ratio_pointer(sc, lambda: dn_val / ds_tr.get_value(), label_fmt="dN/dS = {:.2f}", color=GOLD, size=22)

        self.add(sc, ptr)
        self.at("clue not proof")
        stamp = chip("clue, not proof", color=TEXT, size=26, pad=0.16, fill_opacity=0.22).move_to([3.6, 2.75, 0])
        self.play(FadeIn(stamp, scale=1.15), run_time=0.65)

        # Small vs large pool drift of slightly harmful GOLD allele + small GOLD dN bar edging up
        self.at("in small populations")
        sm_lbl = T("small pool (10)", size=24, color=TEXT).move_to([-3.6, 1.35, 0])
        lg_lbl = T("large pool (30)", size=24, color=TEXT).move_to([0.75, 1.35, 0])
        harm_tag = T("slightly harmful (GOLD)", size=22, color=GOLD).move_to([-1.4, 1.85, 0])

        def grid_dots(n, cols, center, dx=0.44, dy=0.38):
            rows = int(np.ceil(n / cols))
            g = VGroup()
            for i in range(n):
                r, c = divmod(i, cols)
                d = Dot([center[0] + (c - (cols - 1) / 2) * dx,
                         center[1] + ((rows - 1) / 2 - r) * dy, 0], radius=0.12, color=GREY)
                d.layout_ok = True
                g.add(d)
            return g

        sm_dots = grid_dots(10, 5, [-3.6, 0.35, 0], dx=0.52, dy=0.50)
        lg_dots = grid_dots(30, 6, [0.75, 0.35, 0], dx=0.46, dy=0.36)

        # Gold dN bar beside the pools so "raising dN" is visibly shown
        dn_pool_base = -0.55
        dn_pool_bar = Rectangle(width=1.0, height=0.34, stroke_color=GOLD, stroke_width=3,
                                fill_color=GOLD, fill_opacity=0.65).move_to([4.2, dn_pool_base + 0.17, 0])
        dn_pool_ln = Line([3.4, dn_pool_base, 0], [5.0, dn_pool_base, 0], color=GREY, stroke_width=3)
        dn_pool_ln.layout_ok = True
        dn_pool_lbl = M("dN", size=24, color=GOLD, weight=BOLD).next_to(dn_pool_ln, DOWN, buff=0.12)
        dn_pool_grp = VGroup(dn_pool_ln, dn_pool_bar, dn_pool_lbl)

        # Clear small-pool drift fixation & large-pool loss
        sm_seq = [3, 4, 6, 8, 10]
        lg_seq = [6, 4, 2, 1, 0]

        self.play(FadeIn(sm_lbl), FadeIn(lg_lbl), FadeIn(harm_tag),
                  FadeIn(sm_dots), FadeIn(lg_dots), FadeIn(dn_pool_grp), run_time=0.6)
        self.at("slightly harmful")
        for ks, kl in zip(sm_seq, lg_seq):
            self.play(
                *[sm_dots[i].animate.set_color(GOLD if i < ks else GREY) for i in range(10)],
                *[lg_dots[i].animate.set_color(GOLD if i < kl else GREY) for i in range(30)],
                run_time=0.44,
            )

        self.at("raising")
        self.play(dn_pool_bar.animate.stretch_to_fit_height(0.66, about_edge=DOWN), run_time=0.65)

        # Transition to rate bars: hold dN fixed, lower dS, ratio moves rightward cleanly
        self.at("selection on synonymous")
        self.play(FadeOut(VGroup(sm_lbl, lg_lbl, harm_tag, sm_dots, lg_dots, dn_pool_grp)), run_time=0.45)

        # EXACT shared vertical scale: H_FULL = 2.00 corresponds to 0.040
        # so dN = 0.004 -> height 0.20 (10% of dS=0.040; 28.6% ≈ 29% of dS=0.014)
        H_FULL = 2.00
        y_bar = -0.35
        h_dn_exact = H_FULL * (dn_val / 0.040)
        bars_ln = Line([-4.8, y_bar, 0], [-1.3, y_bar, 0], color=GREY, stroke_width=3)
        bars_ln.layout_ok = True
        dn_bar = Rectangle(width=1.15, height=h_dn_exact, stroke_color=GOLD, stroke_width=3,
                           fill_color=GOLD, fill_opacity=0.65).move_to([-3.9, y_bar + h_dn_exact / 2, 0])
        dn_lbl = M("dN fixed", size=24, color=GOLD).next_to(dn_bar, DOWN, buff=0.14)

        def _ds_rect():
            h = H_FULL * (ds_tr.get_value() / 0.040)
            r = Rectangle(width=1.15, height=max(0.08, h), stroke_color=TEAL, stroke_width=3,
                          fill_color=TEAL, fill_opacity=0.65)
            r.move_to([-2.2, y_bar + max(0.08, h) / 2, 0])
            r.layout_ok = True
            return r

        ds_bar = always_redraw(_ds_rect)
        ds_lbl = M("dS", size=24, color=TEAL).move_to([-2.2, y_bar - 0.30, 0])
        self.play(Create(bars_ln), FadeIn(dn_bar), FadeIn(dn_lbl), FadeIn(ds_lbl), run_time=0.4)
        self.add(ds_bar)

        # Drive ratio directly from lambda: dn_val / ds_tr.get_value() (pointer glides right in exact sync)
        self.at("lower")
        self.play(ds_tr.animate.set_value(0.014), run_time=1.4, rate_func=smooth)

        self.at("inflating the ratio")
        note = T("ratio rises without more dN", size=22, color=TEXT).move_to([-3.0, 1.85, 0])
        self.play(FadeIn(note), run_time=0.5)

        # Schematic protein-activity assay curve (neutral TEXT color, clear of ratio scale zones)
        self.at("testing protein function")
        Pa = Plot(box=(1.7, 5.4, -0.25, 1.35), xr=(0, 10), yr=(0, 1.1),
                  xlabel="substrate", ylabel="activity", color=GREY, size=22, label_size=22)
        t_ac = ValueTracker(0.0)
        ac_fn = lambda x: 0.95 * x / (1.8 + x)
        ac_curve = Pa.live_curve(ac_fn, t_ac, color=TEXT, width=4)
        test_lbl = T("test function", size=24, color=TEXT, weight=BOLD).move_to([3.55, 1.75, 0])
        self.play(Create(Pa), FadeIn(test_lbl), run_time=0.5)
        self.add(ac_curve)
        self.play(t_ac.animate.set_value(10.0), run_time=1.5)

        self.finish()


class S12GradEnabled(SpokenScene):
    """Dimmed genomic tree at left; three schematic icons appear and clear per clause."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        tree = build_dna_strips(x_left=-4.6, x_right=-1.6, y_top=0.35, y_bot=-0.85, stroke_w=6, show_labels=False)
        tree.set_opacity(0.45)
        self.add(badge, tag, tree)

        cx, cy = 2.0, 0.1

        # 1. African origin: braided network of interconnected branches
        self.at("human origins")
        braid = VGroup(
            Line([cx - 2.2, cy + 0.7, 0], [cx + 2.0, cy + 0.7, 0], color=BLUE, stroke_width=4),
            Line([cx - 2.2, cy, 0], [cx + 2.0, cy, 0], color=TEAL, stroke_width=4),
            Line([cx - 2.2, cy - 0.7, 0], [cx + 2.0, cy - 0.7, 0], color=PURPLE, stroke_width=4),
            Line([cx - 1.4, cy + 0.7, 0], [cx - 0.8, cy, 0], color=TEXT, stroke_width=2.5),
            Line([cx - 0.4, cy, 0], [cx + 0.2, cy - 0.7, 0], color=TEXT, stroke_width=2.5),
            Line([cx + 0.6, cy + 0.7, 0], [cx + 1.1, cy - 0.7, 0], color=TEXT, stroke_width=2.5),
            Line([cx - 1.0, cy - 0.7, 0], [cx - 0.2, cy + 0.7, 0], color=TEXT, stroke_width=2.5),
        )
        for m in braid:
            m.layout_ok = True
        lbl1 = T("African origin", size=28, color=GOLD, weight=BOLD).move_to([cx, cy - 1.45, 0])
        self.play(LaggedStart(*[Create(m) for m in braid], lag_ratio=0.10), FadeIn(lbl1), run_time=1.2)

        # 2. Ancient mixing: two parallel lineage lines joined by thin cross-threads
        self.at("neanderthal")
        self.play(FadeOut(braid), FadeOut(lbl1), run_time=0.35)
        mix = VGroup(
            Line([cx - 2.2, cy + 0.6, 0], [cx + 2.2, cy + 0.6, 0], color=BLUE, stroke_width=5),
            Line([cx - 2.2, cy - 0.6, 0], [cx + 2.2, cy - 0.6, 0], color=PURPLE, stroke_width=5),
            Line([cx - 1.0, cy + 0.6, 0], [cx - 0.4, cy - 0.6, 0], color=GOLD, stroke_width=2.8),
            Line([cx + 0.2, cy - 0.6, 0], [cx + 0.9, cy + 0.6, 0], color=GOLD, stroke_width=2.8),
            Line([cx + 1.1, cy + 0.6, 0], [cx + 1.6, cy - 0.6, 0], color=GOLD, stroke_width=2.8),
        )
        for m in mix:
            m.layout_ok = True
        lbl2 = T("ancient mixing", size=28, color=GOLD, weight=BOLD).move_to([cx, cy - 1.45, 0])
        self.play(LaggedStart(*[Create(m) for m in mix], lag_ratio=0.12), FadeIn(lbl2), run_time=1.2)

        # 3. Speciation history: two diverging branches inside a circular lake outline
        self.at("new species split")
        self.play(FadeOut(mix), FadeOut(lbl2), run_time=0.35)
        lake = Circle(radius=1.25, stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.10).move_to([cx, cy, 0])
        lake.layout_ok = True
        div = VGroup(
            Line([cx - 0.75, cy, 0], [cx - 0.1, cy, 0], color=TEXT, stroke_width=4.5),
            Line([cx - 0.1, cy, 0], [cx + 0.75, cy + 0.55, 0], color=BLUE, stroke_width=4.5),
            Line([cx - 0.1, cy, 0], [cx + 0.75, cy - 0.55, 0], color=PURPLE, stroke_width=4.5),
        )
        for m in div:
            m.layout_ok = True
        lbl3 = T("speciation history", size=28, color=GOLD, weight=BOLD).move_to([cx, cy - 1.72, 0])
        self.play(Create(lake), Create(div), FadeIn(lbl3), run_time=0.9)

        self.finish()


class S13Close(SpokenScene):
    """Corner badge expands into full HopLadder beside carried A-B fork and rate bars; four rungs fill on cues."""

    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.65, y_bottom=-2.80, spacing=1.52,
                        text_w=6.6, hex_h=0.68, level_size=22, title_size=22)

        # Right-side calm summary visual: carried A-B fork + rate bars with 'clue' stamp
        fork = build_dna_strips(x_left=2.9, x_right=5.8, y_top=1.75, y_bot=0.75, stroke_w=7, show_labels=False)
        est = T("estimated split", size=22, color=GOLD).next_to(fork, DOWN, buff=0.12)
        dn_bar = Rectangle(width=0.9, height=0.35, stroke_color=GOLD, stroke_width=3,
                           fill_color=GOLD, fill_opacity=0.65).move_to([3.3, -1.75 + 0.175, 0])
        ds_bar = Rectangle(width=0.9, height=1.35, stroke_color=TEAL, stroke_width=3,
                           fill_color=TEAL, fill_opacity=0.65).move_to([4.9, -1.75 + 0.675, 0])
        dn_l = M("dN", size=22, color=GOLD).next_to(dn_bar, DOWN, buff=0.12)
        ds_l = M("dS", size=22, color=TEAL).next_to(ds_bar, DOWN, buff=0.12)
        clue = chip("clue", color=TEXT, size=24, pad=0.12, fill_opacity=0.18).move_to([4.1, -0.15, 0])

        # Grow corner badge smoothly into full HopLadder
        self.play(ReplacementTransform(badge, lad), run_time=0.75)
        self.play(FadeIn(fork), FadeIn(est), FadeIn(dn_bar), FadeIn(ds_bar),
                  FadeIn(dn_l), FadeIn(ds_l), FadeIn(clue), run_time=0.65)

        # Fill rung titles on exact single-word cues from TASK.md
        r0 = lad.fill(0, "Read DNA like copied books")
        r1 = lad.fill(1, "Neutral changes help date splits")
        r2 = lad.fill(2, "Compare coding-change rates per site")
        r3 = lad.fill(3, "Check assumptions against alternatives")

        # Note: r0 is on "neutral" (0.0s), r1 on "changes" (1.16s), r2 on "date" (2.08s), r3 on "and" (3.34s)
        self.at("neutral")
        self.play(FadeIn(r0, shift=RIGHT * 0.12), run_time=0.35)

        self.at("changes")
        self.play(FadeIn(r1, shift=RIGHT * 0.12), run_time=0.45)

        self.at("date")
        self.play(FadeIn(r2, shift=RIGHT * 0.12), run_time=0.45)

        self.at("and")
        self.play(FadeIn(r3, shift=RIGHT * 0.12), run_time=0.55)

        self.finish()


class S14End(EndCard):
    LINE = "Neutral DNA changes help date splits, and unusual rates can hint at selection."
