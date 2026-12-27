# =============================================================================
# Western Blot, From Sieve to Controls — method-western-blot-ladder
# =============================================================================
#
# COLOUR MAP (one concept = one colour for the whole film)
#   TEAL   (#3FB8C0) = target protein
#   GRAY   (#8D96A0) = other proteins (non-target; text labels use TEXT/WHITE)
#   ORANGE (#F28C28) = SDS negative coat
#   GOLD   (#D4A843) = antibodies and tags (and current ladder rung)
#   WHITE  (#FFFFFF) = emitted light (chemiluminescence)
#   PURPLE (#B388EB) = size ladder only
#   GREEN  (#52C77E) = loading-control protein only
#   RED    (#E85454) = failed checks, stray signal, or maxed-out signal
#   WASH   (#5AA9E6) = wash buffer wave (used only during washes in s04b)
#
# ONE WORLD CARRIED THROUGH THE FILM
#   Cell mixture (dish/tube) -> size sieve -> SDS gel slab -> membrane
#   transfer -> antibody/enzyme detection -> ladder + loading-control blot
#   -> controls + linear-range calibration -> compact gel-to-light reprise.
#   Top-right corner stays clear for the Hex mark. Level badge occupies
#   the top-left box (x -6.3..-3.6, y 1.7..3.5) on every spoken scene after
#   the title card and predict pause (omitted on hook, title, pause, end).
#
# SCENE-BY-SCENE MOTION PLAN (what changes, and what it is computed from)
#   s00_g7_hook       Cells break open into tube; zoomed mixture of 30 GRAY
#                     and 3 TEAL proteins swirl along computed velocities;
#                     '?' badge tracks one moving TEAL protein.
#   s01_title         Standard TitleCard (2 s silent).
#   s02_g7_analogy    Mixed beads pushed through mesh sieve at computed
#                     size-dependent speeds until halted; sheet presses and
#                     peels away carrying rows; GOLD tags stick to TEAL row
#                     and emit WHITE light while bouncing off GRAY rows.
#   s03_hs_sort       Hex hops Grade 7->High school. Folded chains unfold
#                     under heat glow and gain ORANGE SDS '-' signs in
#                     proportion to length (3, 5, 8); chains migrate in
#                     electric field at steady size-dependent speeds.
#   s04_hs_transfer   GOLD antibody bounces off gel face; exploded side view
#                     transfers bands perpendicular from gel to membrane
#                     (faint trace stays in gel); face-on view gets GRAY
#                     blocking dots that deflect a drifting antibody.
#   s04b_hs_detect    Zoomed TEAL band: primary GOLD antibodies dock, wash
#                     wave sweeps loose ones away; 3 enzyme-carrying
#                     secondary GOLD antibodies dock per primary; second
#                     wash clears loose ones; chemical tint triggers WHITE
#                     light from each enzyme dot.
#   s05_hs_uses       Glowing blot shrinks left; 3 compact schematic icons
#                     slide in and fade one per clause (lab technician,
#                     cell biologist, biochemist).
#   s06_col_readout   Hex hops High school->College. Two cell dishes feed
#                     Sample A and B lanes beside PURPLE size ladder; dashed
#                     guide measures TEAL height against ladder; fixed WHITE
#                     glow shows B > A; GREEN loading control strip slides
#                     below (B > A).
#   s07_col_predict   Ladder exits; two columns (A, B) x two rows (target,
#                     loading control) show computed glow intensities 1x, 4x,
#                     1x, 2x with question card in bottom band.
#   s08_pause         PredictPause: same two-column blot, values, question
#                     card, and 4.5 s countdown ring.
#   s09_col_answer    Answer chip '2x' pops beside B; division equations
#                     build and morph into TEAL bars of relative heights
#                     1 (A) and 2 (B) driven by computed ratios.
#   s10_grad_controls Hex hops College->Graduate. Ambiguous GRAY band sits
#                     at TEAL height with '?'; Known target lane toggles to
#                     dashed RED 'test failed'; No target lane toggles to
#                     dashed RED 'stray signal'; Sample A dims to faint
#                     TEAL proteins 'too faint to see'.
#   s11_grad_linear   Computed soft-knee saturation curve f(x) tracks two
#                     ValueTracker dots (B = 2*A): linear range (ratio 2:1)
#                     -> overloaded RED ceiling (equal brightness bands) ->
#                     diluted left into linear range (B = 2*A) -> halved
#                     again (both dim to half).
#   s12_grad_enabled  3 compact schematic icons appear one per clause:
#                     Control vs Duchenne muscular dystrophy lanes, active/
#                     inactive cell-switch lanes, bead with bound TEAL+GRAY
#                     pair and partner blot strip.
#   s13_close         Corner badge expands into full HopLadder filling 4
#                     rungs on single-word cues; right half reprises compact
#                     gel -> membrane -> antibody -> WHITE light.
#   s14_end           Standard EndCard with script.json endLine.
# =============================================================================

from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Color Map
C_TARGET = TEAL          # #3FB8C0 target protein
C_OTHER = "#8D96A0"      # other proteins
C_SDS = "#F28C28"        # SDS negative coat
C_AB = GOLD              # #D4A843 antibodies and tags
C_LIGHT = WHITE          # emitted light
C_LADDER = "#B388EB"     # size ladder only
C_CTRL = "#52C77E"       # loading-control protein only
C_FAIL = "#E85454"       # failed checks, stray signal, maxed-out signal
C_WASH = "#5AA9E6"       # wash buffer wave (s04b only)
LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Level Badge
class LevelBadge(VGroup):
    """Mini 4-rung HopLadder in the top-left corner: x -6.3..-3.6, y 1.7..3.5.
    Static except when a level transition calls hop_to(scene, next_idx)."""

    def __init__(self, level_index=0):
        super().__init__()
        self.level_index = level_index
        self.lx = -6.0
        self.y_bot = 1.90
        self.sp = 0.44
        self.half = 0.21
        top = self.y_bot + 3 * self.sp

        self.rails = VGroup(*[
            Line([self.lx + s * self.half, self.y_bot - 0.14, 0],
                 [self.lx + s * self.half, top + 0.30, 0],
                 color=TEXT, stroke_width=3)
            for s in (-1, 1)
        ])
        self.rungs = VGroup(*[
            Line([self.lx - self.half, self._ry(i), 0],
                 [self.lx + self.half, self._ry(i), 0],
                 color=TEXT, stroke_width=4)
            for i in range(4)
        ])
        for m in (*self.rails, *self.rungs):
            m.set_cap_style(CapStyleType.ROUND)

        self.gold = Line([self.lx - self.half * 0.85, self._ry(level_index), 0],
                         [self.lx + self.half * 0.85, self._ry(level_index), 0],
                         color=GOLD, stroke_width=5)
        self.gold.set_cap_style(CapStyleType.ROUND)
        self.gold.layout_ok = True

        self.hex = hex_mascot(0.42)
        self.hex.move_to(self._stand(level_index))
        self.hex.layout_ok = True

        self.label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
        self.label.move_to([self.lx + self.half + 0.18, self._ry(level_index), 0], aligned_edge=LEFT)
        self.label.layout_ok = True

        self.add(self.rails, self.rungs, self.gold, self.hex, self.label)

    def _ry(self, i):
        return self.y_bot + i * self.sp

    def _stand(self, i):
        return np.array([self.lx, self._ry(i) + self.hex.height / 2 + 0.03, 0.0])

    def hop_to(self, scene, next_index, run_time=0.6):
        """Short hop arc to next_index, gold moves up, label swaps cleanly."""
        self.level_index = next_index
        new_lbl = T(LEVEL_NAMES[next_index], size=32, color=GOLD, weight=BOLD)
        new_lbl.move_to([self.lx + self.half + 0.18, self._ry(next_index), 0], aligned_edge=LEFT)
        new_lbl.layout_ok = True
        old_lbl = self.label
        self.label = new_lbl
        scene.play(
            self.hex.animate(path_arc=-1.0).move_to(self._stand(next_index)),
            self.gold.animate.move_to([self.lx, self._ry(next_index), 0]),
            swap(old_lbl, new_lbl, run_time=run_time),
            run_time=run_time,
            rate_func=smooth,
        )
        scene.play(self.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)


def level_badge(level_index):
    return LevelBadge(level_index)


# ------------------------------------------------------------------ Shared Drawings
def y_antibody(scale=1.0, color=C_AB, stroke=4.0, enzyme=False):
    """Simple schematic Y-shaped antibody (no molecular structure)."""
    stem = Line([0, -0.22, 0], [0, 0.02, 0], color=color, stroke_width=stroke)
    arm_l = Line([0, 0.02, 0], [-0.16, 0.20, 0], color=color, stroke_width=stroke)
    arm_r = Line([0, 0.02, 0], [0.16, 0.20, 0], color=color, stroke_width=stroke)
    g = VGroup(stem, arm_l, arm_r)
    for m in g:
        m.set_cap_style(CapStyleType.ROUND)
    if enzyme:
        enz = Circle(radius=0.075, color=C_AB, stroke_width=2, fill_color="#6E6340", fill_opacity=0.95)
        enz.move_to([0, -0.28, 0])
        g.add(enz)
        g.enzyme = enz
    g.scale(scale)
    return g


def protein_blob(radius=0.14, color=C_OTHER, aspect=1.0, angle=0.0):
    """Simple schematic protein shape (rounded oval)."""
    b = Ellipse(width=radius * 2.2 * aspect, height=radius * 1.6 / aspect,
                color=color, stroke_width=2, fill_color=color, fill_opacity=0.82)
    b.rotate(angle)
    return b


def band_rect(width, height, color, glow=0.0, stroke=2.0):
    """A blot band with optional computed WHITE glow halo (0..1)."""
    g = VGroup()
    if glow > 0.01:
        outer = RoundedRectangle(
            corner_radius=min(0.18, height * 0.9),
            width=width + 0.26 * glow + 0.08,
            height=height + 0.28 * glow + 0.06,
            stroke_width=0, fill_color=C_LIGHT,
            fill_opacity=float(np.clip(0.55 * glow, 0.0, 0.72)),
        )
        inner = RoundedRectangle(
            corner_radius=min(0.12, height * 0.6),
            width=width + 0.10 * glow,
            height=height + 0.12 * glow,
            stroke_width=0, fill_color=C_LIGHT,
            fill_opacity=float(np.clip(0.75 * glow, 0.0, 0.92)),
        )
        g.add(outer, inner)
    core = RoundedRectangle(
        corner_radius=min(0.08, height * 0.45),
        width=width, height=height,
        stroke_color=color, stroke_width=stroke,
        fill_color=color, fill_opacity=0.88 if glow < 0.7 else 0.95,
    )
    if glow >= 0.4:
        core.set_fill(interpolate_color(ManimColor(color), ManimColor(C_LIGHT), float(np.clip(glow * 0.65, 0, 0.72))))
    g.add(core)
    g.core = core
    return g


def build_cell_dish(center=LEFT * 3.1, radius=1.15, seed=7):
    """Schematic petri dish with pale cells inside."""
    rng = np.random.default_rng(seed)
    rim = Circle(radius=radius, color=TEXT, stroke_width=3, fill_color="#1E2830", fill_opacity=0.85).move_to(center)
    cells = VGroup()
    for _ in range(18):
        r = rng.uniform(0.1, radius - 0.25)
        th = rng.uniform(0, TAU)
        sz = rng.uniform(0.13, 0.21)
        c = Ellipse(width=sz * 1.3, height=sz * 0.9,
                    color="#A8BAC7", stroke_width=1.5, fill_color="#B8CBD8", fill_opacity=0.65)
        c.move_to(center + np.array([r * np.cos(th), r * np.sin(th), 0]))
        c.rotate(rng.uniform(0, PI))
        cells.add(c)
    g = VGroup(rim, cells)
    g.rim, g.cells = rim, cells
    return g


def build_tube(center=ORIGIN, w=0.85, h=1.85):
    """Clear schematic microtube."""
    body = RoundedRectangle(corner_radius=0.22, width=w, height=h,
                            color=TEXT, stroke_width=3, fill_color="#1D262E", fill_opacity=0.65).move_to(center)
    cap = Rectangle(width=w + 0.16, height=0.16, color=TEXT, stroke_width=2.5,
                    fill_color="#2A3640", fill_opacity=0.9).next_to(body, UP, buff=0)
    liq = RoundedRectangle(corner_radius=0.16, width=w - 0.12, height=h * 0.58,
                           stroke_width=0, fill_color="#354654", fill_opacity=0.65)
    liq.move_to(body.get_bottom() + UP * (liq.height / 2 + 0.08))
    g = VGroup(liq, body, cap)
    g.body, g.liq = body, liq
    return g


def build_ab_blot(show_ladder=True, x_center=-0.2, y_top=2.3, y_bot=-1.3,
                  a_target_glow=0.25, b_target_glow=0.92,
                  a_ctrl_glow=0.25, b_ctrl_glow=0.52,
                  show_ctrl=True, label_size=26, pad_right=0.3):
    """Reusable schematic blot for s06/s07/s08/s09/s10."""
    g = VGroup()
    lane_w = 1.65
    gap = 0.65
    x_a = x_center - (lane_w + gap) / 2 + (0.95 if show_ladder else 0.0)
    x_b = x_a + lane_w + gap
    x_lad = x_a - lane_w - gap

    mem_left = (x_lad - lane_w / 2 - 0.3) if show_ladder else (x_a - lane_w / 2 - 0.3)
    mem_right = x_b + lane_w / 2 + pad_right
    mem_w = mem_right - mem_left
    mem_h = y_top - y_bot
    mem_cx = (mem_left + mem_right) / 2
    mem_cy = (y_top + y_bot) / 2

    mem = RoundedRectangle(corner_radius=0.12, width=mem_w, height=mem_h,
                           stroke_color=TEXT, stroke_width=2.5,
                           fill_color="#182028", fill_opacity=0.92).move_to([mem_cx, mem_cy, 0])
    g.add(mem)

    y_targ = y_top - mem_h * 0.44
    y_ctrl = y_bot + mem_h * 0.22

    # Headers
    lbl_a = T("Sample A", label_size, TEXT, weight=BOLD).next_to([x_a, y_top, 0], UP, buff=0.16)
    lbl_b = T("Sample B", label_size, TEXT, weight=BOLD).next_to([x_b, y_top, 0], UP, buff=0.16)
    g.add(lbl_a, lbl_b)

    lad_group = VGroup()
    if show_ladder:
        lbl_l = T("size ladder", 24, C_LADDER, weight=BOLD).next_to([x_lad, y_top, 0], UP, buff=0.16)
        g.add(lbl_l)
        lad_ys = np.linspace(y_top - 0.45, y_bot + 0.45, 6)
        lad_ws = [1.25, 1.15, 1.05, 0.98, 0.90, 0.82]
        for yy, ww in zip(lad_ys, lad_ws):
            b = band_rect(ww, 0.16, C_LADDER, glow=0.0, stroke=1.5).move_to([x_lad, yy, 0])
            lad_group.add(b)
        g.add(lad_group)
        g.lad_ys = lad_ys
        g.x_lad = x_lad
        g.lbl_lad = lbl_l

    # Target bands
    b_a = band_rect(1.18, 0.22, C_TARGET, glow=a_target_glow, stroke=2.0).move_to([x_a, y_targ, 0])
    b_b = band_rect(1.18, 0.22, C_TARGET, glow=b_target_glow, stroke=2.0).move_to([x_b, y_targ, 0])
    g.add(b_a, b_b)

    ctrl_group = VGroup()
    if show_ctrl:
        sep = DashedLine([mem_left + 0.15, y_ctrl + 0.48, 0], [mem_right - 0.15, y_ctrl + 0.48, 0],
                         color=GREY, stroke_width=2, dash_length=0.12)
        c_a = band_rect(1.18, 0.20, C_CTRL, glow=a_ctrl_glow, stroke=2.0).move_to([x_a, y_ctrl, 0])
        c_b = band_rect(1.18, 0.20, C_CTRL, glow=b_ctrl_glow, stroke=2.0).move_to([x_b, y_ctrl, 0])
        ctrl_group.add(sep, c_a, c_b)
        g.add(ctrl_group)
        g.c_a, g.c_b, g.sep = c_a, c_b, sep

    g.mem = mem
    g.b_a, g.b_b = b_a, b_b
    g.lbl_a, g.lbl_b = lbl_a, lbl_b
    g.x_a, g.x_b, g.y_targ, g.y_ctrl = x_a, x_b, y_targ, y_ctrl
    return g


# =================================================================== s00_g7_hook
class S00G7Hook(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(11)
        tag = scope_tag("schematic")
        self.add(tag)

        # Dish of cells at left-center
        dish = build_cell_dish(center=LEFT * 3.8 + DOWN * 0.2, radius=1.55, seed=7)
        dish_lbl = T("cells", 30, TEXT).next_to(dish.rim, DOWN, buff=0.22)
        self.add(dish, dish_lbl)

        # Tube beside the dish
        tube = build_tube(center=LEFT * 1.1 + DOWN * 0.2, w=0.95, h=2.3)

        # Zoomed circle holding swirling mixture (right side, filling frame height)
        z_center = np.array([2.55, -0.05, 0.0])
        z_r = 2.65
        zoom_ring = Circle(radius=z_r, color=TEXT, stroke_width=3.5,
                           fill_color="#162028", fill_opacity=0.92).move_to(z_center)
        zoom_lines = VGroup(
            Line(tube.liq.get_corner(UR), z_center + np.array([-z_r * 0.85, z_r * 0.52, 0]), color=GREY, stroke_width=2),
            Line(tube.liq.get_corner(DR), z_center + np.array([-z_r * 0.85, -z_r * 0.52, 0]), color=GREY, stroke_width=2),
        )
        zoom_lines.layout_ok = True

        # Generate 30 GRAY proteins and 3 TEAL targets inside the zoom circle
        proteins = VGroup()
        velocities = []
        teal_mobs = []
        for i in range(33):
            is_target = i < 3
            col = C_TARGET if is_target else C_OTHER
            rad = 0.20 if is_target else rng.uniform(0.11, 0.26)
            asp = 1.15 if is_target else rng.uniform(0.8, 1.45)
            p = protein_blob(radius=rad, color=col, aspect=asp, angle=rng.uniform(0, PI))
            r_pos = rng.uniform(0.25, z_r - 0.55)
            th = rng.uniform(0, TAU)
            p.move_to(z_center + np.array([r_pos * np.cos(th), r_pos * np.sin(th), 0]))
            spd = rng.uniform(0.45, 0.95)
            ang = rng.uniform(0, TAU)
            velocities.append(np.array([spd * np.cos(ang), spd * np.sin(ang), 0.0]))
            proteins.add(p)
            if is_target:
                teal_mobs.append(p)

        # Ensure one teal target starts near right-center so '?' sits cleanly inside
        teal_mobs[0].move_to(z_center + np.array([0.4, 0.35, 0.0]))

        def swirl(mob, dt):
            for p, v in zip(mob, velocities):
                p.shift(v * dt)
                rel = p.get_center() - z_center
                dist = np.linalg.norm(rel[:2])
                lim = z_r - 0.42
                if dist > lim and dist > 1e-6:
                    n = rel / dist
                    p.move_to(z_center + n * lim)
                    dot_vn = np.dot(v[:2], n[:2])
                    if dot_vn > 0:
                        v[0] -= 2 * dot_vn * n[0]
                        v[1] -= 2 * dot_vn * n[1]

        proteins.add_updater(swirl)

        self.at("thousands of different")
        # Cells break open into the tube + zoom opens
        self.play(
            dish.cells.animate.shift(RIGHT * 1.4).set_opacity(0.25),
            FadeIn(tube),
            FadeIn(zoom_ring),
            Create(zoom_lines),
            FadeIn(proteins),
            run_time=1.2,
        )
        # Keep dish and tube clean after break-open
        self.play(FadeOut(dish.cells), run_time=0.4)

        self.at("find just one of them")
        # '?' badge tracks the first TEAL target protein
        target_p = teal_mobs[0]
        q_bg = Circle(radius=0.36, color=GOLD, stroke_width=3.5, fill_color=BG, fill_opacity=0.95)
        q_txt = T("?", 38, GOLD, weight=BOLD).move_to(q_bg)
        q_badge = VGroup(q_bg, q_txt)
        q_badge.layout_ok = True
        ring_hi = Circle(radius=0.38, color=C_TARGET, stroke_width=3.5)
        ring_hi.layout_ok = True

        def track_q(m):
            m.move_to(target_p.get_center() + np.array([0.52, 0.48, 0.0]))

        def track_ring(m):
            m.move_to(target_p.get_center())

        ring_hi.add_updater(track_ring)
        q_badge.add_updater(track_q)
        track_ring(ring_hi)
        track_q(q_badge)
        self.play(FadeIn(ring_hi, scale=0.8), FadeIn(q_badge, scale=0.7), run_time=0.5)

        self.finish()


# =================================================================== s01_title
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Western Blot, From Sieve to Controls"


# =================================================================== s02_g7_analogy
class S02G7Analogy(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(22)
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Tube starts right-ish and slides left
        tube = build_tube(center=LEFT * 1.1 + DOWN * 0.2, w=0.95, h=2.3)
        self.add(tube)

        # Sieve mesh at center
        sieve_w, sieve_h = 3.8, 4.9
        sieve_c = np.array([0.35, -0.15, 0.0])
        sieve_box = RoundedRectangle(corner_radius=0.14, width=sieve_w, height=sieve_h,
                                     stroke_color=TEXT, stroke_width=3,
                                     fill_color="#1A242D", fill_opacity=0.88).move_to(sieve_c)
        grid = VGroup()
        for x in np.linspace(sieve_c[0] - sieve_w / 2 + 0.35, sieve_c[0] + sieve_w / 2 - 0.35, 9):
            grid.add(Line([x, sieve_c[1] - sieve_h / 2 + 0.1, 0],
                          [x, sieve_c[1] + sieve_h / 2 - 0.1, 0],
                          color="#465564", stroke_width=1.4))
        for y in np.linspace(sieve_c[1] - sieve_h / 2 + 0.35, sieve_c[1] + sieve_h / 2 - 0.35, 11):
            grid.add(Line([sieve_c[0] - sieve_w / 2 + 0.1, y, 0],
                          [sieve_c[0] + sieve_w / 2 - 0.1, y, 0],
                          color="#465564", stroke_width=1.4))
        sieve = VGroup(sieve_box, grid)
        sieve_lbl = T("sieve", 28, TEXT).next_to(sieve_box, DOWN, buff=0.18)

        self.at("western blot")
        wb_title = T("western blot", 36, C_TARGET, weight=BOLD).move_to([0.35, 3.05, 0])
        self.play(
            tube.animate.move_to(LEFT * 4.5 + DOWN * 0.6),
            FadeIn(sieve), FadeIn(sieve_lbl), FadeIn(wb_title, shift=UP * 0.1),
            run_time=0.9,
        )

        # Mixed beads at top of sieve: small GRAY (fast), medium TEAL (mid), large GRAY (slow)
        y_start = sieve_c[1] + sieve_h / 2 - 0.55
        beads_data = []  # (mob, x0, speed_units_per_s, is_teal)
        xs = np.linspace(sieve_c[0] - 1.35, sieve_c[0] + 1.35, 10)
        rng.shuffle(xs)
        # 4 small gray, 3 medium teal, 3 large gray
        specs = ([("small", 0.13, C_OTHER, 1.38)] * 4 +
                 [("med", 0.19, C_TARGET, 0.88)] * 3 +
                 [("large", 0.27, C_OTHER, 0.42)] * 3)
        beads = VGroup()
        for (kind, rad, col, spd), xx in zip(specs, xs):
            b = Circle(radius=rad, color=col, stroke_width=2, fill_color=col, fill_opacity=0.9)
            b.move_to([xx, y_start + rng.uniform(-0.12, 0.12), 0.0])
            beads.add(b)
            beads_data.append((b, b.get_center().copy(), spd, kind == "med"))

        # Compute movement tracker (seconds of pushing)
        push_t = ValueTracker(0.0)
        def update_beads(m):
            t = push_t.get_value()
            for b, p0, spd, _ in beads_data:
                b.move_to([p0[0], p0[1] - spd * t, 0.0])

        beads.add_updater(update_beads)

        self.at("mixed beads")
        self.play(FadeIn(beads), run_time=0.45)

        self.at("small ones slip faster")
        push_arrow = Arrow(sieve_c + UP * 2.1 + RIGHT * 2.25, sieve_c + DOWN * 1.4 + RIGHT * 2.25,
                           color=TEXT, stroke_width=4, buff=0)
        push_lbl = T("push", 28, TEXT).next_to(push_arrow, RIGHT, buff=0.15)
        self.play(FadeIn(push_arrow), FadeIn(push_lbl), run_time=0.25)
        # Push runs smoothly until "Stop pushing"
        stop_time = self.t_of("Stop pushing") - 0.15
        dur = max(1.2, stop_time - self.elapsed())
        self.play(push_t.animate.set_value(2.75), run_time=dur, rate_func=linear)
        beads.clear_updaters()

        self.at("Stop pushing")
        self.play(FadeOut(push_arrow), FadeOut(push_lbl), run_time=0.35)

        # Press sorted pattern onto a flat sheet and peel away
        self.at("press the sorted pattern")
        sheet_c = np.array([3.6, -0.15, 0.0])
        sheet_box = RoundedRectangle(corner_radius=0.12, width=sieve_w * 0.9, height=sieve_h * 0.95,
                                     stroke_color=TEXT, stroke_width=3,
                                     fill_color="#23303B", fill_opacity=0.95).move_to(sieve_c)
        sheet_lbl = T("sheet", 28, TEXT).next_to(sheet_box, DOWN, buff=0.18)

        # Clone sorted beads onto sheet at exact same heights
        sheet_beads = VGroup()
        teal_on_sheet = []
        gray_on_sheet = []
        for b, p0, spd, is_teal in beads_data:
            nb = b.copy()
            nb.move_to(b.get_center())
            sheet_beads.add(nb)
            if is_teal:
                teal_on_sheet.append(nb)
            else:
                gray_on_sheet.append(nb)

        self.play(FadeIn(sheet_box, scale=0.96), swap(sieve_lbl, sheet_lbl, run_time=0.45), run_time=0.55)
        sheet_group = VGroup(sheet_box, sheet_beads, sheet_lbl)
        self.play(
            sheet_group.animate.move_to([sheet_c[0], sieve_c[1] - 0.25, 0.0]),
            FadeOut(sieve), FadeOut(beads), FadeOut(tube),
            run_time=1.0,
        )
        # Re-anchor sheet center after moving the group (with label below)
        sheet_lbl.next_to(sheet_box, DOWN, buff=0.18)

        self.at("glowing tag")
        # GOLD tags drift in oriented arms-down (rotated 180°, stem pointing up away from target):
        # 3 bind TEAL beads by the tips of their two Fab arms and emit WHITE light;
        # 2 near GRAY beads also face arms toward the beads, fail to bind, and slide off.
        tags = VGroup()
        stick_anims = []
        glow_halos = VGroup()
        for tb in teal_on_sheet:
            tg = y_antibody(scale=0.85, color=C_AB, stroke=3.5).rotate(PI)
            tg.move_to(tb.get_center() + LEFT * 2.4 + UP * 0.30)
            tags.add(tg)
            dest = tb.get_center() + UP * 0.30
            halo = Circle(radius=0.38, stroke_width=0, fill_color=C_LIGHT, fill_opacity=0.68).move_to(tb.get_center())
            glow_halos.add(halo)
            stick_anims.append(tg.animate.move_to(dest))

        bounce_tags = VGroup()
        for gb in gray_on_sheet[:2]:
            tg = y_antibody(scale=0.85, color=C_AB, stroke=3.5).rotate(PI)
            tg.move_to(gb.get_center() + LEFT * 2.4 + UP * (gb.height / 2 + 0.14))
            bounce_tags.add(tg)

        self.play(FadeIn(tags), FadeIn(bounce_tags), run_time=0.3)
        self.play(
            *stick_anims,
            *[bt.animate.move_to(gb.get_center() + RIGHT * 0.15 + UP * (gb.height / 2 + 0.14))
              for bt, gb in zip(bounce_tags, gray_on_sheet[:2])],
            run_time=0.8,
        )
        self.play(
            FadeIn(glow_halos),
            *[tb.animate.set_fill(interpolate_color(ManimColor(C_TARGET), ManimColor(C_LIGHT), 0.55)) for tb in teal_on_sheet],
            *[bt.animate.shift(RIGHT * 1.4 + DOWN * 0.6).set_opacity(0.0) for bt in bounce_tags],
            run_time=0.8,
        )
        self.finish()


# =================================================================== s03_hs_sort
class S03HsSort(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # starts on Grade 7, hops on "heat and the"
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Gel slab positioned right of center so sample tube sits cleanly beside it
        gel_w, gel_h = 4.2, 5.0
        gel_c = np.array([1.55, -0.12, 0.0])
        gel = RoundedRectangle(corner_radius=0.14, width=gel_w, height=gel_h,
                               stroke_color=TEXT, stroke_width=3,
                               fill_color="#1A242D", fill_opacity=0.90).move_to(gel_c)
        well = Rectangle(width=3.2, height=1.34, stroke_color=TEXT, stroke_width=2,
                         fill_color="#0E151B", fill_opacity=0.95)
        well.move_to([gel_c[0], gel_c[1] + gel_h / 2 - 0.77, 0])
        gel_lbl = T("gel", 28, TEXT).next_to(gel, RIGHT, buff=0.25).align_to(gel, UP).shift(DOWN * 0.35)

        elec_top = Line([gel_c[0] - 2.35, gel_c[1] + gel_h / 2 + 0.22, 0],
                        [gel_c[0] + 2.35, gel_c[1] + gel_h / 2 + 0.22, 0],
                        color=GREY, stroke_width=6)
        elec_bot = Line([gel_c[0] - 2.35, gel_c[1] - gel_h / 2 - 0.22, 0],
                        [gel_c[0] + 2.35, gel_c[1] - gel_h / 2 - 0.22, 0],
                        color=GREY, stroke_width=6)
        minus_lbl = M("−", 36, TEXT).next_to(elec_top, RIGHT, buff=0.22)
        plus_lbl = M("+", 36, TEXT).next_to(elec_bot, RIGHT, buff=0.22)

        # Separate sample tube beside the gel (below top-left LevelBadge)
        tube_c = np.array([-3.70, -0.58, 0.0])
        tube_w, tube_h = 2.75, 2.95
        tube_body = RoundedRectangle(corner_radius=0.28, width=tube_w, height=tube_h,
                                     stroke_color=TEXT, stroke_width=3,
                                     fill_color="#1D262E", fill_opacity=0.80).move_to(tube_c)
        tube_cap = Rectangle(width=tube_w + 0.22, height=0.18, stroke_color=TEXT, stroke_width=2.5,
                             fill_color="#2A3640", fill_opacity=0.92).next_to(tube_body, UP, buff=0)
        tube_liq = RoundedRectangle(corner_radius=0.20, width=tube_w - 0.16, height=tube_h * 0.78,
                                    stroke_width=0, fill_color="#263542", fill_opacity=0.72)
        tube_liq.move_to(tube_body.get_bottom() + UP * (tube_liq.height / 2 + 0.08))
        tube_lbl = T("sample tube", 24, TEXT).next_to(tube_body, DOWN, buff=0.36)
        sample_tube = VGroup(tube_liq, tube_body, tube_cap)

        self.add(gel, well, gel_lbl, elec_top, elec_bot, minus_lbl, plus_lbl, sample_tube, tube_lbl)

        # Three folded ribbons inside the sample tube (long GRAY, medium TEAL, short GRAY)
        # with mixed '+' and '−' native charges shown on each ribbon
        def folded_chain(col, size_factor, center, charges):
            pts = [
                center + np.array([-0.26, 0.03, 0]) * size_factor,
                center + np.array([-0.12, 0.10, 0]) * size_factor,
                center + np.array([0.0, -0.06, 0]) * size_factor,
                center + np.array([0.14, 0.09, 0]) * size_factor,
                center + np.array([0.26, -0.02, 0]) * size_factor,
            ]
            line = VMobject(stroke_color=col, stroke_width=5).set_points_smoothly(pts)
            marks = VGroup()
            xs = np.linspace(-0.22 * size_factor, 0.22 * size_factor, len(charges))
            for idx, (xx, ch) in enumerate(zip(xs, charges)):
                yy = 0.20 if idx % 2 == 0 else -0.20
                sg = M(ch, 22, TEXT).move_to(center + np.array([xx, yy, 0]))
                sg.layout_ok = True
                marks.add(sg)
            return VGroup(line, marks)

        def sds_chain(col, length, n_minus, center):
            line = Line(center + LEFT * (length / 2), center + RIGHT * (length / 2),
                        color=col, stroke_width=6)
            line.set_cap_style(CapStyleType.ROUND)
            dots = VGroup()
            signs = VGroup()
            xs = np.linspace(-length / 2 + 0.11, length / 2 - 0.11, n_minus)
            for xx in xs:
                dot = Dot(center + np.array([xx, 0.13, 0]), radius=0.062, color=C_SDS)
                sgn = M("−", 22, C_SDS).move_to(center + np.array([xx, -0.14, 0]))
                dots.add(dot)
                signs.add(sgn)
            g = VGroup(line, dots, signs)
            g.dots = dots
            g.signs = signs
            g.line = line
            return g

        t_align_x = tube_c[0] - 1.02
        y_t_long = tube_c[1] + 0.56
        y_t_med = tube_c[1] - 0.16
        y_t_short = tube_c[1] - 0.88

        folded = VGroup(
            folded_chain(C_OTHER, 1.02, np.array([tube_c[0], y_t_long, 0]), ["+", "−", "+"]),
            folded_chain(C_TARGET, 0.86, np.array([tube_c[0], y_t_med, 0]), ["−", "+", "−"]),
            folded_chain(C_OTHER, 0.68, np.array([tube_c[0], y_t_short, 0]), ["+", "−"]),
        )
        self.add(folded)

        self.at("heat and the")
        badge.hop_to(self, 1, run_time=0.6)

        # Warm orange heat glow AROUND the sample tube (not inside the gel well)
        heat_glow = RoundedRectangle(corner_radius=0.36, width=tube_w + 0.50, height=tube_h + 0.42,
                                     stroke_color=C_SDS, stroke_width=2.5,
                                     fill_color=C_SDS, fill_opacity=0.20).move_to(tube_c)
        sds_lbl = T("SDS", 28, C_SDS, weight=BOLD).next_to(tube_cap, RIGHT, buff=0.18).shift(UP * 0.05)

        # Unfolded lengths inside the sample tube: long=2.04 (8 signs), med=1.28 (5 signs), short=0.76 (3 signs)
        unfolded_long = sds_chain(C_OTHER, 2.04, 8, np.array([t_align_x + 2.04 / 2, y_t_long, 0]))
        unfolded_med = sds_chain(C_TARGET, 1.28, 5, np.array([t_align_x + 1.28 / 2, y_t_med, 0]))
        unfolded_short = sds_chain(C_OTHER, 0.76, 3, np.array([t_align_x + 0.76 / 2, y_t_short, 0]))

        # Fade out native mixed charges cleanly as heat & SDS unfold the ribbons inside the tube
        self.play(FadeIn(heat_glow), FadeIn(sds_lbl), run_time=0.45)
        self.play(
            ReplacementTransform(folded[0][0], unfolded_long.line),
            ReplacementTransform(folded[1][0], unfolded_med.line),
            ReplacementTransform(folded[2][0], unfolded_short.line),
            FadeOut(folded[0][1]), FadeOut(folded[1][1]), FadeOut(folded[2][1]),
            run_time=1.35,
        )
        # Coat every unfolded chain sequentially with ORANGE SDS dots and '−' signs
        self.play(
            LaggedStart(
                *[FadeIn(VGroup(d, s), scale=1.2)
                  for ch in (unfolded_long, unfolded_med, unfolded_short)
                  for d, s in zip(ch.dots, ch.signs)],
                lag_ratio=0.13,
            ),
            run_time=2.5,
        )
        self.play(FadeOut(heat_glow), run_time=0.45)

        # Highlight proportional length -> proportional negative charge during "roughly matching its length"
        coat_bars = VGroup(*[
            SurroundingRectangle(ch.dots, color=C_SDS, buff=0.06, stroke_width=2.0, corner_radius=0.08)
            for ch in (unfolded_long, unfolded_med, unfolded_short)
        ])
        self.play(
            LaggedStart(*[Create(b) for b in coat_bars], lag_ratio=0.25),
            run_time=1.2,
        )
        self.play(FadeOut(coat_bars), run_time=0.4)

        self.at("size the main difference")
        # Load all three unfolded, SDS-coated chains from the sample tube into the top well
        # and HOLD them inside the well while electrodes remain OFF.
        w_align_x = gel_c[0] - 1.02
        y_w = well.get_center()[1]
        self.play(
            unfolded_long.animate.move_to([w_align_x + 2.04 / 2, y_w + 0.42, 0]),
            unfolded_med.animate.move_to([w_align_x + 1.28 / 2, y_w, 0]),
            unfolded_short.animate.move_to([w_align_x + 0.76 / 2, y_w - 0.42, 0]),
            run_time=1.05,
            rate_func=smooth,
        )

        self.at("in an electric field")
        # Electrodes turn on; ONLY NOW do the loaded chains move down from the well into the gel slab
        self.play(
            elec_top.animate.set_color(C_SDS).set_stroke(width=8),
            elec_bot.animate.set_color(C_TARGET).set_stroke(width=8),
            minus_lbl.animate.set_color(C_SDS),
            plus_lbl.animate.set_color(C_TARGET),
            run_time=0.35,
        )
        migrate_dur = max(2.2, self.duration - self.elapsed() - 0.65)
        self.play(
            unfolded_long.animate.move_to([gel_c[0], 0.15, 0]),
            unfolded_med.animate.move_to([gel_c[0], -1.00, 0]),
            unfolded_short.animate.move_to([gel_c[0], -2.15, 0]),
            run_time=migrate_dur,
            rate_func=linear,
        )

        # Switch electrodes off — bands hold
        self.play(
            elec_top.animate.set_color(GREY).set_stroke(width=6),
            elec_bot.animate.set_color(GREY).set_stroke(width=6),
            minus_lbl.animate.set_color(TEXT),
            plus_lbl.animate.set_color(TEXT),
            run_time=0.45,
        )
        self.finish()


# ------------------------------------------------------------------ Realistic Blot Renderer
def _hex_rgb(hex_color):
    s = hex_color.lstrip("#")
    return np.array([int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)], dtype=np.float32)


def _blot_panel_image(
    width_u,
    height_u,
    lanes,
    px_per_u=115,
    seed=7,
    bg_rgb=(19, 24, 30),
    dividers=True,
    mottle_amp=9.0,
    grain_amp=5.0,
    speck_count=26,
):
    """Render a realistic charcoal grainy western blot membrane as an ImageMobject.

    Each item in `lanes` is a dict:
      - x0, x1: normalized horizontal bounds in [0, 1]
      - smear: optional float (0..1) subtle vertical protein smear strength
      - bands: list of dicts with:
          y: normalized vertical position in [0, 1] (0 = top, 1 = bottom)
          h: band vertical sigma in normalized units (e.g. 0.022)
          w_frac: band width fraction inside lane (default 0.72)
          color: hex string (e.g. C_TARGET, C_LADDER, C_CTRL, C_OTHER)
          intensity: float brightness multiplier (0..1.5+)
          glow: float WHITE chemiluminescent halo strength (0..1.5)
          fuzzy: float extra edge softness / smudge (0..1)
    """
    from PIL import Image

    W = max(32, int(round(width_u * px_per_u)))
    H = max(32, int(round(height_u * px_per_u)))
    rng = np.random.default_rng(seed)

    # Low-frequency mottled membrane texture (bicubic upsampled noise)
    gh, gw = max(4, H // 26), max(4, W // 26)
    coarse = rng.normal(0.0, 1.0, (gh, gw)).astype(np.float32)
    mottle = np.asarray(
        Image.fromarray(((coarse * 0.25 + 0.5).clip(0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC),
        dtype=np.float32,
    ) / 255.0 - 0.5

    # Fine grain
    grain = rng.normal(0.0, 1.0, (H, W)).astype(np.float32)

    img = np.zeros((H, W, 3), dtype=np.float32)
    img[:, :, 0] = bg_rgb[0]
    img[:, :, 1] = bg_rgb[1]
    img[:, :, 2] = bg_rgb[2]
    img += (mottle * mottle_amp + grain * grain_amp)[:, :, None]

    # Subtle overall vignette inside the membrane
    yy = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
    xx = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :]
    vig = 1.0 - 0.14 * ((xx - 0.5) ** 2 + (yy - 0.5) ** 2) * 3.2
    img *= vig[:, :, None]

    # Tiny sparse film specks (dark and bright dust motes)
    for _ in range(speck_count):
        sx = int(rng.integers(2, W - 2))
        sy = int(rng.integers(2, H - 2))
        sr = int(rng.integers(1, 2))
        delta = float(rng.uniform(12.0, 32.0)) if rng.random() > 0.38 else float(rng.uniform(-16.0, -7.0))
        img[max(0, sy - sr):sy + sr + 1, max(0, sx - sr):sx + sr + 1, :] += delta

    # Subtle vertical lane dividers
    if dividers and len(lanes) > 1:
        for i in range(len(lanes) - 1):
            bx = int(round(0.5 * (lanes[i]["x1"] + lanes[i + 1]["x0"]) * W))
            if 1 <= bx < W - 1:
                img[:, bx:bx + 1, :] += 11.0

    # Draw lanes (smear + feathered bands), clipped to each lane's horizontal bounds
    for ln in lanes:
        lx0, lx1 = float(ln["x0"]), float(ln["x1"])
        lcx = 0.5 * (lx0 + lx1)
        lw = lx1 - lx0
        lane_img = img.copy()

        smear = float(ln.get("smear", 0.0))
        if smear > 0.0:
            sx_env = np.exp(-0.5 * ((xx - lcx) / max(0.01, lw * 0.34)) ** 4)
            sy_env = np.exp(-0.5 * ((yy - 0.48) / 0.34) ** 2)
            streak = rng.normal(0.0, 1.0, (1, W)).astype(np.float32)
            streak_s = np.asarray(
                Image.fromarray(((streak * 0.25 + 0.5).clip(0, 1) * 255).astype(np.uint8)).resize((W, 1), Image.BICUBIC),
                dtype=np.float32,
            ) / 255.0
            sm_val = smear * (18.0 + 14.0 * streak_s) * sx_env * sy_env
            lane_img += sm_val[:, :, None]

        for bd in ln.get("bands", []):
            by = float(bd["y"])
            bh = float(bd.get("h", 0.022))
            bw = lw * float(bd.get("w_frac", 0.72))
            col = _hex_rgb(bd.get("color", C_TARGET))
            inten = float(bd.get("intensity", 0.9))
            glow = float(bd.get("glow", 0.0))
            fuzzy = float(bd.get("fuzzy", 0.0))

            # Gentle organic smile / wobble across band width
            phase = float(rng.uniform(0.0, TAU))
            wobble = 0.003 * np.sin((xx - lcx) / max(0.02, bw) * PI * 1.4 + phase)
            dx = np.abs(xx - lcx) / max(0.01, bw * 0.5)
            # Soft rounded horizontal profile (flat middle, feathered edges)
            x_env = np.exp(-np.power(np.clip(dx, 0.0, 6.0), 4.2 - 1.4 * fuzzy) * 0.95)
            # Subtle vertical feathered core
            sigma_y = bh * (1.0 + 0.85 * fuzzy)
            y_env = np.exp(-0.5 * ((yy - (by + wobble)) / max(0.004, sigma_y)) ** 2)
            # Micro-texture inside the band so it feels photographic
            core_prof = x_env * y_env * (0.94 + 0.12 * (mottle + 0.5))

            # Optional bright WHITE chemiluminescent halation
            if glow > 0.01:
                gx_env = np.exp(-0.5 * (dx / (1.0 + 0.45 * glow)) ** 2)
                gy_env = np.exp(-0.5 * ((yy - by) / max(0.01, bh * (2.5 + 1.8 * glow))) ** 2)
                halo = gx_env * gy_env * np.clip(glow * 0.58, 0.0, 0.92)
                lane_img += halo[:, :, None] * 255.0

            # Add colored band core (blend strongly toward white at high intensity/glow)
            white_mix = float(np.clip(glow * 0.55, 0.0, 0.80))
            band_rgb = col * (1.0 - white_mix) + np.array([255.0, 255.0, 255.0], dtype=np.float32) * white_mix
            alpha = np.clip(core_prof * inten, 0.0, 1.0)[:, :, None]
            lane_img = lane_img * (1.0 - alpha) + band_rgb[None, None, :] * alpha

            # Hot bright center filament for strong glowing bands
            if glow >= 0.45:
                hot_y = np.exp(-0.5 * ((yy - (by + wobble)) / max(0.003, bh * 0.52)) ** 2)
                hot = x_env * hot_y * np.clip((glow - 0.30) * 0.85, 0.0, 0.92)
                lane_img = lane_img + hot[:, :, None] * 210.0

        # Apply clipped lane pixels cleanly so glow never bleeds across lanes
        ix0 = max(0, int(np.floor(lx0 * W)))
        ix1 = min(W, int(np.ceil(lx1 * W)))
        img[:, ix0:ix1, :] = lane_img[:, ix0:ix1, :]

    arr = np.clip(img, 0, 255).astype(np.uint8)
    mob = ImageMobject(arr)
    mob.width = width_u
    mob.height = height_u
    return mob


def _ladder_bands(intensity=0.95):
    """7 unequally spaced PURPLE marker bands (closer near top, wider near bottom; 2 brighter reference rungs)."""
    # y positions in normalized [0..1] (top=0, bottom=1)
    ys = [0.13, 0.21, 0.30, 0.42, 0.57, 0.74, 0.90]
    hs = [0.017, 0.016, 0.025, 0.016, 0.024, 0.016, 0.017]
    its = [0.80, 0.76, 1.02, 0.78, 1.00, 0.76, 0.72]
    gl = [0.08, 0.06, 0.28, 0.08, 0.24, 0.06, 0.05]
    return [
        {"y": y, "h": h, "w_frac": 0.66, "color": C_LADDER, "intensity": it * intensity, "glow": g, "fuzzy": 0.12}
        for y, h, it, g in zip(ys, hs, its, gl)
    ]


def _sample_lane(x0, x1, target_y=0.49, target_glow=0.28, target_int=0.92, smear=0.14):
    """Realistic sample lane with TEAL target band + faint fuzzy GRAY non-specific bands."""
    return {
        "x0": x0,
        "x1": x1,
        "smear": smear,
        "bands": [
            # faint fuzzy non-specific GRAY background bands
            {"y": 0.23, "h": 0.019, "w_frac": 0.68, "color": C_OTHER, "intensity": 0.18, "glow": 0.0, "fuzzy": 0.55},
            {"y": 0.35, "h": 0.015, "w_frac": 0.62, "color": C_OTHER, "intensity": 0.14, "glow": 0.0, "fuzzy": 0.60},
            {"y": 0.77, "h": 0.021, "w_frac": 0.70, "color": C_OTHER, "intensity": 0.16, "glow": 0.0, "fuzzy": 0.55},
            # main TEAL target band
            {"y": target_y, "h": 0.026, "w_frac": 0.72, "color": C_TARGET, "intensity": target_int, "glow": target_glow, "fuzzy": 0.18},
        ],
    }


def _ctrl_lane(x0, x1, band_y=0.52, glow=0.24, inten=0.88, smear=0.10):
    """Realistic loading-control lane with feathered GREEN band."""
    return {
        "x0": x0,
        "x1": x1,
        "smear": smear,
        "bands": [
            {"y": band_y, "h": 0.068, "w_frac": 0.72, "color": C_CTRL, "intensity": inten, "glow": glow, "fuzzy": 0.16},
        ],
    }


def _size_scale_ticks(left_x, top_y, bot_y, count=7):
    """Subtle vertical tick scale along left edge of ladder with 'large' and 'small' (no numbers)."""
    rail = Line([left_x, top_y, 0], [left_x, bot_y, 0], color=GREY, stroke_width=2)
    ticks = VGroup(*[
        Line([left_x - 0.11, y, 0], [left_x, y, 0], color=GREY, stroke_width=2)
        for y in np.linspace(top_y, bot_y, count)
    ])
    lbl_lg = T("large", 22, TEXT, weight=BOLD).next_to([left_x - 0.14, top_y, 0], LEFT, buff=0.08)
    lbl_sm = T("small", 22, TEXT, weight=BOLD).next_to([left_x - 0.14, bot_y, 0], LEFT, buff=0.08)
    return VGroup(rail, ticks, lbl_lg, lbl_sm)


# =================================================================== s04_hs_transfer
class S04HsTransfer(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Face-on vertical gel slab from s03 holding its three sorted bands
        gel_w, gel_h = 3.9, 4.7
        gel_c = np.array([0.0, -0.22, 0.0])
        gel = RoundedRectangle(corner_radius=0.14, width=gel_w, height=gel_h,
                               stroke_color=TEXT, stroke_width=3,
                               fill_color="#1A242D", fill_opacity=0.92).move_to(gel_c)
        # Subtle mesh lines inside gel
        mesh = VGroup()
        for xx in np.linspace(-1.6, 1.6, 7):
            mesh.add(Line([xx, gel_c[1] - gel_h / 2 + 0.16, 0], [xx, gel_c[1] + gel_h / 2 - 0.16, 0],
                          color="#2B3A46", stroke_width=1.0))
        for yy in np.linspace(gel_c[1] - 2.0, gel_c[1] + 2.0, 9):
            mesh.add(Line([-gel_w / 2 + 0.16, yy, 0], [gel_w / 2 - 0.16, yy, 0],
                          color="#2B3A46", stroke_width=1.0))
        gel_lbl = T("gel", 28, TEXT, weight=BOLD).next_to(gel, UP, buff=0.18)
        b_long = band_rect(2.5, 0.26, C_OTHER).move_to([0.0, 0.92, 0])
        b_med = band_rect(2.5, 0.26, C_TARGET).move_to([0.0, -0.22, 0])
        b_short = band_rect(2.5, 0.26, C_OTHER).move_to([0.0, -1.36, 0])
        bands = VGroup(b_long, b_med, b_short)
        self.add(gel, mesh, gel_lbl, bands)

        # Single large phone-readable GOLD Y-shaped antibody drifts from right and bounces off
        self.at("Those tags are antibodies")
        ab = y_antibody(scale=1.55, color=C_AB, stroke=5.0).move_to([4.15, -0.22, 0])
        ab_lbl = T("antibody", 28, C_AB, weight=BOLD).next_to(ab, RIGHT, buff=0.22)
        self.play(FadeIn(ab), FadeIn(ab_lbl), run_time=0.4)
        self.play(
            ab.animate.move_to([2.35, -0.22, 0]),
            ab_lbl.animate.move_to([3.55, -0.22, 0]),
            run_time=1.2,
            rate_func=smooth,
        )
        # Gentle bounce off the gel mesh without entering
        self.play(
            ab.animate.move_to([3.40, 0.30, 0]),
            ab_lbl.animate.move_to([4.60, 0.30, 0]),
            run_time=1.0,
            rate_func=smooth,
        )
        self.play(
            ab.animate.move_to([3.15, -0.10, 0]),
            ab_lbl.animate.move_to([4.35, -0.10, 0]),
            run_time=0.9,
            rate_func=smooth,
        )

        # Side view: '-' electrode | gel (touching) membrane | '+' electrode (no gap between gel and membrane)
        self.at("electricity moves")
        side_gel = Rectangle(width=1.00, height=4.4, stroke_color=TEXT, stroke_width=2.5,
                             fill_color="#1A242D", fill_opacity=0.94).move_to([-0.50, -0.22, 0])
        side_mem = Rectangle(width=0.34, height=4.4, stroke_color=TEXT, stroke_width=2.5,
                             fill_color="#2A3945", fill_opacity=0.96).move_to([0.17, -0.22, 0])
        s_gel_lbl = T("gel", 28, TEXT, weight=BOLD).next_to(side_gel, UP, buff=0.20).align_to(side_gel, RIGHT).shift(LEFT * 0.25)
        s_mem_lbl = T("membrane", 28, TEXT, weight=BOLD).next_to(side_mem, UP, buff=0.20).align_to(side_mem, LEFT).shift(RIGHT * 0.08)
        e_left = Line([-1.95, -2.25, 0], [-1.95, 1.82, 0], color=C_SDS, stroke_width=6)
        e_right = Line([1.45, -2.25, 0], [1.45, 1.82, 0], color=C_TARGET, stroke_width=6)
        m_sign = M("−", 40, C_SDS).next_to(e_left, LEFT, buff=0.24)
        p_sign = M("+", 40, C_TARGET).next_to(e_right, RIGHT, buff=0.24)

        # Side-view protein bars inside the gel
        s_bars_move = VGroup(
            Rectangle(width=0.26, height=0.24, stroke_width=0, fill_color=C_OTHER, fill_opacity=0.94).move_to([-0.50, 0.92, 0]),
            Rectangle(width=0.26, height=0.24, stroke_width=0, fill_color=C_TARGET, fill_opacity=0.94).move_to([-0.50, -0.22, 0]),
            Rectangle(width=0.26, height=0.24, stroke_width=0, fill_color=C_OTHER, fill_opacity=0.94).move_to([-0.50, -1.36, 0]),
        )
        # Faint traces remain inside the gel (incomplete transfer)
        s_traces = s_bars_move.copy().set_opacity(0.24)

        self.play(
            FadeOut(ab), FadeOut(ab_lbl),
            FadeOut(gel), FadeOut(mesh), FadeOut(gel_lbl), FadeOut(bands),
            FadeIn(side_gel), FadeIn(side_mem), FadeIn(s_gel_lbl), FadeIn(s_mem_lbl),
            FadeIn(e_left), FadeIn(e_right), FadeIn(m_sign), FadeIn(p_sign),
            FadeIn(s_traces), FadeIn(s_bars_move),
            run_time=0.65,
        )
        # Bands travel straight across the touching interface into the membrane at matching heights
        self.play(
            s_bars_move.animate.shift(RIGHT * 0.67),
            run_time=1.35,
            rate_func=smooth,
        )

        # Rotate smoothly to a crisp face-on view of the flat membrane at center
        mem_face = RoundedRectangle(corner_radius=0.14, width=gel_w, height=gel_h,
                                    stroke_color=TEXT, stroke_width=3,
                                    fill_color="#23303B", fill_opacity=0.95).move_to(gel_c)
        mem_lbl = T("membrane", 28, TEXT, weight=BOLD).next_to(mem_face, UP, buff=0.18)
        m_long = band_rect(2.5, 0.26, C_OTHER).move_to([0.0, 0.92, 0])
        m_med = band_rect(2.5, 0.26, C_TARGET).move_to([0.0, -0.22, 0])
        m_short = band_rect(2.5, 0.26, C_OTHER).move_to([0.0, -1.36, 0])
        m_bands = VGroup(m_long, m_med, m_short)

        self.play(
            FadeOut(side_gel), FadeOut(s_gel_lbl), FadeOut(s_traces),
            FadeOut(e_left), FadeOut(e_right), FadeOut(m_sign), FadeOut(p_sign),
            FadeOut(side_mem), FadeOut(s_mem_lbl), FadeOut(s_bars_move),
            FadeIn(mem_face), FadeIn(mem_lbl), FadeIn(m_bands),
            run_time=0.75,
        )
        self.finish()


# =================================================================== s04b_hs_detect
class S04bHsDetect(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Bold chunky Y-shaped antibody prong with a SIDE-mounted diamond enzyme tag
        # (reads unmistakably as a biochemical Y-antibody, never a stick-figure person)
        def y_ab_prong(scale=1.0, color=C_AB, enzyme=True):
            pts_stem = [[-0.06, 0.34, 0], [0.06, 0.34, 0], [0.06, 0.04, 0],
                        [0.24, -0.22, 0], [0.13, -0.27, 0], [0.0, -0.06, 0],
                        [-0.13, -0.27, 0], [-0.24, -0.22, 0], [-0.06, 0.04, 0]]
            body = Polygon(*pts_stem, color=color, stroke_width=2.0,
                           fill_color=color, fill_opacity=0.95)
            body.round_corners(radius=0.025)
            g = VGroup(body)
            if enzyme:
                linker = Line([0.06, 0.20, 0], [0.16, 0.20, 0], color=color, stroke_width=3.5)
                enz = Square(side_length=0.17, color=color, stroke_width=2.0,
                             fill_color="#6E6340", fill_opacity=0.95).rotate(PI / 4)
                enz.move_to([0.23, 0.20, 0])
                enz.layout_ok = True
                g.add(linker, enz)
                g.enzyme = enz
            g.scale(scale)
            return g

        # Gently zoom in on face-on membrane shifted slightly left so 'antibody' sits cleanly outside right border
        mem_w, mem_h = 6.3, 4.7
        mem_c = np.array([0.45, -0.35, 0.0])
        mem_bg = RoundedRectangle(corner_radius=0.16, width=mem_w, height=mem_h,
                                  stroke_color=TEXT, stroke_width=2.8,
                                  fill_color="#1B252E", fill_opacity=0.95).move_to(mem_c)

        y_top_b, y_mid_b, y_bot_b = 1.28, -0.35, -1.80
        b_top = band_rect(4.4, 0.30, C_OTHER, glow=0.0, stroke=2.0).move_to([mem_c[0], y_top_b, 0])
        b_mid = band_rect(4.4, 0.38, C_TARGET, glow=0.0, stroke=2.4).move_to([mem_c[0], y_mid_b, 0])
        b_bot = band_rect(4.4, 0.30, C_OTHER, glow=0.0, stroke=2.0).move_to([mem_c[0], y_bot_b, 0])
        mem_grp = VGroup(mem_bg, b_top, b_mid, b_bot)
        mem_grp.save_state()
        mem_grp.scale(0.84)
        self.add(mem_grp)
        self.play(mem_grp.animate.restore(), run_time=0.65, rate_func=smooth)

        # Step 1: 3 bold chunky GOLD Y-shaped antibodies tilted slightly as they grip the TEAL band
        self.at("antibody sticks")
        dock_xs = [mem_c[0] - 1.35, mem_c[0], mem_c[0] + 1.35]
        docked = VGroup()
        dests = []
        for xx in dock_xs:
            ab = y_ab_prong(scale=1.18, color=C_AB, enzyme=True)
            ab.rotate(-0.30)  # tilted prong gripping down onto band with side-mounted enzyme
            dest = np.array([xx, y_mid_b + 0.45, 0.0])
            start = np.array([xx + 4.2, y_mid_b + 0.45, 0.0])
            ab.move_to(start)
            docked.add(ab)
            dests.append(dest)
        self.play(FadeIn(docked), run_time=0.25)
        self.play(
            *[ab.animate.move_to(d) for ab, d in zip(docked, dests)],
            run_time=1.15,
            rate_func=smooth,
        )
        # Label placed cleanly OUTSIDE the right white border of mem_bg
        ab_lbl = T("antibody", 26, C_AB, weight=BOLD).next_to(mem_bg, RIGHT, buff=0.30).set_y(y_mid_b + 0.45)
        ab_ptr = Line([mem_bg.get_right()[0] + 0.06, y_mid_b + 0.45, 0],
                      [ab_lbl.get_left()[0] - 0.06, y_mid_b + 0.45, 0],
                      color=C_AB, stroke_width=2.2)
        self.play(FadeIn(ab_lbl), Create(ab_ptr), run_time=0.3)

        # 2 extra unbound Y-antibodies oriented sideways brush past top & bottom GRAY bands,
        # fail to stick, and fade cleanly before reaching the top-left 'High school' badge
        self.at("leaving other bands alone")
        pass_top = y_ab_prong(scale=0.95, color=C_AB, enzyme=True).rotate(PI / 2 - 0.25).move_to([3.2, y_top_b + 0.22, 0])
        pass_bot = y_ab_prong(scale=0.95, color=C_AB, enzyme=True).rotate(PI / 2 + 0.25).move_to([3.2, y_bot_b + 0.22, 0])
        self.play(FadeIn(pass_top), FadeIn(pass_bot), run_time=0.2)
        self.play(
            pass_top.animate.move_to([-1.6, y_top_b + 0.22, 0]),
            pass_bot.animate.move_to([-1.6, y_bot_b + 0.22, 0]),
            run_time=1.05,
            rate_func=linear,
        )
        self.play(
            FadeOut(pass_top, shift=LEFT * 0.8),
            FadeOut(pass_bot, shift=LEFT * 0.8),
            run_time=0.45,
        )

        # Step 2: Enzyme diamond sparks bright and entire TEAL band emits soft WHITE glow
        self.at("An enzyme on it")
        enz_target = docked[1].enzyme
        enz_lbl = T("enzyme", 26, TEXT, weight=BOLD).move_to([mem_c[0] + 0.28, y_mid_b + 1.24, 0])
        enz_ptr = Arrow(enz_lbl.get_bottom() + DOWN * 0.03, enz_target.get_top() + UP * 0.04,
                        color=TEXT, stroke_width=2.5, buff=0, max_tip_length_to_length_ratio=0.30)

        # Subtle pale chemical tint sweeping across the membrane
        tint = RoundedRectangle(corner_radius=0.16, width=mem_w, height=mem_h,
                                stroke_width=0, fill_color="#DCEBF5", fill_opacity=0.09).move_to(mem_c)
        self.play(FadeIn(enz_lbl), Create(enz_ptr), FadeIn(tint, shift=RIGHT * 0.35), run_time=0.65)

        soft_glow = VGroup(*[
            RoundedRectangle(
                corner_radius=0.20 + 0.08 * i,
                width=4.4 + 0.32 * i,
                height=0.38 + 0.26 * i,
                stroke_width=0, fill_color=C_LIGHT, fill_opacity=op,
            ).move_to([mem_c[0], y_mid_b, 0])
            for i, op in enumerate([0.38, 0.24, 0.14, 0.08, 0.04])
        ])
        pinpoints = VGroup()
        for ab in docked:
            p = ab.enzyme.get_center()
            pinpoints.add(
                Circle(radius=0.20, stroke_width=0, fill_color=C_LIGHT, fill_opacity=0.32).move_to(p),
                Circle(radius=0.11, stroke_width=0, fill_color=C_LIGHT, fill_opacity=0.92).move_to(p),
            )
        light_lbl = T("light", 28, C_LIGHT, weight=BOLD).next_to(mem_bg, LEFT, buff=0.26).set_y(y_mid_b)

        self.play(
            *[ab.enzyme.animate.set_fill(C_LIGHT).set_stroke(C_LIGHT) for ab in docked],
            b_mid.core.animate.set_fill(
                interpolate_color(ManimColor(C_TARGET), ManimColor(C_LIGHT), 0.62), opacity=0.94
            ),
            FadeIn(soft_glow),
            FadeIn(pinpoints),
            FadeIn(light_lbl),
            run_time=1.05,
        )
        self.finish()


# =================================================================== s06_col_readout
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # starts on High school, hops to College on first words
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Realistic multi-lane western blot centered slightly right of corner badge
        blot_w = 6.9
        main_h = 2.95
        ctrl_h = 1.05
        bx_c = 0.65
        main_cy = 0.35
        main_top = main_cy + main_h / 2  # 1.825
        main_bot = main_cy - main_h / 2  # -1.125
        ctrl_cy = -2.02

        # Normalized lane boundaries (3 lanes inside [0, 1])
        # Keep Sample B glow rich TEAL-WHITE and well inside lane bounds (no hard vertical clipping or blown-out white)
        lanes_main = [
            {"x0": 0.04, "x1": 0.30, "smear": 0.04, "bands": _ladder_bands()},
            _sample_lane(0.36, 0.64, target_y=0.48, target_glow=0.14, target_int=0.80, smear=0.12),
            _sample_lane(0.70, 0.96, target_y=0.48, target_glow=0.52, target_int=0.98, smear=0.14),
        ]
        main_img = _blot_panel_image(blot_w, main_h, lanes_main, px_per_u=115, seed=19)
        main_img.move_to([bx_c, main_cy, 0])
        main_border = Rectangle(width=blot_w, height=main_h, stroke_color="#6E7C88", stroke_width=2.0, fill_opacity=0).move_to(main_img)

        # Aligned narrow loading control strip beneath Sample A and Sample B
        def lane_to_x(norm_x):
            return bx_c - blot_w / 2 + norm_x * blot_w

        x_lad = lane_to_x(0.17)
        x_a = lane_to_x(0.50)
        x_b = lane_to_x(0.83)
        y_targ = main_top - 0.48 * main_h

        ctrl_left = lane_to_x(0.32)
        ctrl_right = blot_w / 2 + bx_c
        ctrl_w = ctrl_right - ctrl_left
        ctrl_cx = 0.5 * (ctrl_left + ctrl_right)
        # Re-normalize Sample A & B inside ctrl strip so they align column-for-column
        a0_c = (lane_to_x(0.36) - ctrl_left) / ctrl_w
        a1_c = (lane_to_x(0.64) - ctrl_left) / ctrl_w
        b0_c = (lane_to_x(0.70) - ctrl_left) / ctrl_w
        b1_c = (lane_to_x(0.96) - ctrl_left) / ctrl_w
        lanes_ctrl = [
            _ctrl_lane(a0_c, a1_c, band_y=0.50, glow=0.14, inten=0.78, smear=0.08),
            _ctrl_lane(b0_c, b1_c, band_y=0.50, glow=0.44, inten=0.95, smear=0.10),
        ]
        ctrl_img = _blot_panel_image(ctrl_w, ctrl_h, lanes_ctrl, px_per_u=115, seed=23, speck_count=12)
        ctrl_img.move_to([ctrl_cx, ctrl_cy, 0])
        ctrl_border = Rectangle(width=ctrl_w, height=ctrl_h, stroke_color="#6E7C88", stroke_width=2.0, fill_opacity=0).move_to(ctrl_img)

        # Headers & scale ticks (NO numbers, NO kDa)
        lbl_lad = T("Ladder", 25, C_LADDER, weight=BOLD).next_to([x_lad, main_top, 0], UP, buff=0.16)
        lbl_a = T("Sample A", 25, TEXT, weight=BOLD).next_to([x_a, main_top, 0], UP, buff=0.16)
        lbl_b = T("Sample B", 25, TEXT, weight=BOLD).next_to([x_b, main_top, 0], UP, buff=0.16)
        scale_ticks = _size_scale_ticks(bx_c - blot_w / 2 - 0.14, main_top - 0.28, main_bot + 0.28, count=7)
        lc_lbl = T("loading control", 24, C_CTRL, weight=BOLD).next_to(ctrl_img, LEFT, buff=0.26)

        self.add(main_img, main_border, ctrl_img, ctrl_border, lbl_lad, lbl_a, lbl_b, scale_ticks, lc_lbl)

        # Hex hops to rung 3 ('College') on first spoken words
        self.at("Now compare")
        badge.hop_to(self, 2, run_time=0.6)

        # Brief schematic cell dishes A & B above second and third lanes sending arrows down
        self.at("dishes A and B")
        dish_a = build_cell_dish(center=[x_a, 3.00, 0], radius=0.68, seed=1).scale(0.50)
        dish_b = build_cell_dish(center=[x_b, 3.00, 0], radius=0.68, seed=2).scale(0.50)
        da_lbl = T("A", 24, TEXT, weight=BOLD).next_to(dish_a.rim, LEFT, buff=0.10)
        db_lbl = T("B", 24, TEXT, weight=BOLD).next_to(dish_b.rim, RIGHT, buff=0.10)
        arr_a = Arrow([x_a, 2.63, 0], [x_a, 2.34, 0], color=TEXT, stroke_width=2.5, buff=0, max_tip_length_to_length_ratio=0.38)
        arr_b = Arrow([x_b, 2.63, 0], [x_b, 2.34, 0], color=TEXT, stroke_width=2.5, buff=0, max_tip_length_to_length_ratio=0.38)
        dishes_grp = VGroup(dish_a, dish_b, da_lbl, db_lbl, arr_a, arr_b)
        self.play(FadeIn(dishes_grp, shift=DOWN * 0.14), run_time=0.55)
        self.wait(1.1)
        self.play(FadeOut(dishes_grp), run_time=0.45)

        # Dashed horizontal guide ONLY between Sample A left edge and PURPLE ladder rungs
        # (never slices through Sample A or Sample B band cores!)
        self.at("Read size by the ladder")
        guide_l = DashedLine([lane_to_x(0.36), y_targ, 0], [lane_to_x(0.06), y_targ, 0],
                             color=C_LADDER, stroke_width=2.6, dash_length=0.12)
        guide_tick = Line([bx_c + blot_w / 2 + 0.04, y_targ, 0],
                          [bx_c + blot_w / 2 + 0.20, y_targ, 0],
                          color=C_LADDER, stroke_width=2.6)
        est_lbl = T("estimated size", 24, C_LADDER, weight=BOLD).next_to(
            guide_tick, RIGHT, buff=0.10
        )
        self.play(Create(guide_l), Create(guide_tick), FadeIn(est_lbl), run_time=1.2)

        # Frame both TEAL bands cleanly with generous padding so stroke never crosses either halo
        self.at("Within limits")
        frame_ab = RoundedRectangle(
            corner_radius=0.12,
            width=lane_to_x(0.96) - lane_to_x(0.36) + 0.24,
            height=0.92,
            stroke_color=TEXT, stroke_width=1.8, stroke_opacity=0.72, fill_opacity=0,
        ).move_to([0.5 * (x_a + x_b), y_targ, 0])
        lim_lbl = T("within limits", 24, TEXT, weight=BOLD).next_to(est_lbl, DOWN, buff=0.28).align_to(est_lbl, LEFT)
        self.play(Create(frame_ab), FadeIn(lim_lbl), run_time=0.8)

        # Gently highlight the GREEN loading-control strip beneath both lanes
        self.at("Below, a loading control")
        ctrl_hi = Rectangle(width=ctrl_w + 0.08, height=ctrl_h + 0.08,
                            stroke_color=C_CTRL, stroke_width=3.5, fill_opacity=0).move_to(ctrl_img)
        self.play(
            FadeOut(VGroup(guide_l, guide_tick, est_lbl, frame_ab, lim_lbl)),
            Create(ctrl_hi),
            lc_lbl.animate.scale(1.06),
            run_time=0.75,
        )
        self.finish()


# =================================================================== s07/s08 predict helpers
def build_predict_world():
    """Exact picture shared by s07_col_predict and s08_pause."""
    blot = build_ab_blot(show_ladder=False, x_center=-0.25, y_top=2.15, y_bot=-1.35,
                         a_target_glow=0.22, b_target_glow=0.88,
                         a_ctrl_glow=0.22, b_ctrl_glow=0.44, show_ctrl=True,
                         label_size=28, pad_right=1.0)
    row_t = T("target", 28, C_TARGET, weight=BOLD).next_to([blot.mem.get_left()[0], blot.y_targ, 0], LEFT, buff=0.28)
    row_c = T("loading control", 28, C_CTRL, weight=BOLD).next_to([blot.mem.get_left()[0], blot.y_ctrl, 0], LEFT, buff=0.28)
    v_at = M("1×", 30, TEXT).next_to(blot.b_a.core, RIGHT, buff=0.16)
    v_bt = M("4×", 30, TEXT).next_to(blot.b_b.core, RIGHT, buff=0.18)
    v_ac = M("1×", 30, TEXT).next_to(blot.c_a.core, RIGHT, buff=0.16)
    v_bc = M("2×", 30, TEXT).next_to(blot.c_b.core, RIGHT, buff=0.18)
    return VGroup(blot, row_t, row_c, v_at, v_bt, v_ac, v_bc)


QUESTION_TEXT = "For equal amounts of sample, how does B's target compare?"


# =================================================================== s07_col_predict
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        world = build_predict_world()
        blot, row_t, row_c, v_at, v_bt, v_ac, v_bc = world
        self.add(badge, tag, blot, row_t, row_c)

        self.at("four times brighter")
        self.play(FadeIn(v_at, scale=0.85), FadeIn(v_bt, scale=0.85), run_time=0.5)

        self.at("twice as bright")
        self.play(FadeIn(v_ac, scale=0.85), FadeIn(v_bc, scale=0.85), run_time=0.5)

        self.at("For equal amounts")
        q = question_card(QUESTION_TEXT, y=-2.85, size=28, max_w=10.4)
        self.play(FadeIn(q.question, shift=UP * 0.12), run_time=0.6)
        self.finish()


# =================================================================== s08_pause
class S08Pause(PredictPause):
    QUESTION = QUESTION_TEXT
    SECONDS = 4.5
    CARD = {"y": -2.85, "size": 28, "max_w": 10.4}
    RING_AT = (5.55, -1.75, 0)

    def backdrop(self):
        return VGroup(level_badge(2), scope_tag("schematic"), build_predict_world())


# =================================================================== s09_col_answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        world = build_predict_world()
        blot, row_t, row_c, v_at, v_bt, v_ac, v_bc = world
        self.add(badge, tag, world)

        self.at("Twice as much")
        ans_chip = boxed_label("2×", C_TARGET, size=34, fill_opacity=0.22)
        ans_chip.next_to(blot.mem, RIGHT, buff=0.38).set_y(blot.y_targ)
        self.play(FadeIn(ans_chip, scale=0.85), run_time=0.5)

        self.at("Divide each target")
        formula = T("target ÷ loading control", 30, TEXT, weight=BOLD).move_to([blot.mem.get_center()[0], -1.95, 0])
        self.play(FadeIn(formula, shift=UP * 0.1), run_time=0.5)

        self.at("For A")
        eq_a = M("1 ÷ 1 = 1", 28, C_TARGET).move_to([blot.x_a - 0.18, -2.52, 0])
        self.play(Write(eq_a), run_time=0.6)

        self.at("For B")
        eq_b = M("4 ÷ 2 = 2", 28, C_TARGET).move_to([blot.x_b + 0.18, -2.52, 0])
        self.play(Write(eq_b), run_time=0.6)

        # Wait until "is two" so '4 ÷ 2 = 2' holds clearly readable before morphing into bars
        self.at("is two")
        base_y = -2.98
        axis_ln = Line([blot.x_a - 0.85, base_y, 0], [blot.x_b + 0.85, base_y, 0],
                       color=TEXT, stroke_width=2.5)
        bar_a = Rectangle(width=1.05, height=0.58, stroke_color=C_TARGET, stroke_width=2.5,
                          fill_color=C_TARGET, fill_opacity=0.88)
        bar_a.move_to([blot.x_a, base_y + 0.29, 0])
        bar_b = Rectangle(width=1.05, height=1.16, stroke_color=C_TARGET, stroke_width=2.5,
                          fill_color=C_TARGET, fill_opacity=0.88)
        bar_b.move_to([blot.x_b, base_y + 0.58, 0])
        lbl_ba = T("A", 24, TEXT, weight=BOLD).next_to(axis_ln, DOWN, buff=0.10).set_x(blot.x_a)
        lbl_bb = T("B", 24, TEXT, weight=BOLD).next_to(axis_ln, DOWN, buff=0.10).set_x(blot.x_b)
        val_ba = T("1", 24, C_TARGET, weight=BOLD).next_to(bar_a, UP, buff=0.08)
        val_bb = T("2", 24, C_TARGET, weight=BOLD).next_to(bar_b, UP, buff=0.08)
        bar_lbl = T("corrected target amount", 26, C_TARGET, weight=BOLD).move_to([4.10, -2.35, 0])
        # Clear formula and equations cleanly first so bars grow without torn morph slices or overlaps
        self.play(FadeOut(formula), FadeOut(eq_a), FadeOut(eq_b), run_time=0.28)
        self.play(
            Create(axis_ln),
            GrowFromEdge(bar_a, DOWN),
            GrowFromEdge(bar_b, DOWN),
            run_time=0.52,
            rate_func=smooth,
        )
        self.play(
            FadeIn(lbl_ba), FadeIn(lbl_bb),
            FadeIn(val_ba), FadeIn(val_bb),
            FadeIn(bar_lbl),
            run_time=0.32,
        )
        self.finish()


# =================================================================== s10_grad_controls
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # starts on College, hops to Graduate on first words
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Realistic 5-lane charcoal grainy target blot (no loading-control row below)
        # Starts showing lanes 1-3 (Ladder, Sample A, Sample B), then extends to lanes 4-5
        blot_h = 3.55
        blot_cy = -0.60
        top_y = blot_cy + blot_h / 2   # 1.175
        bot_y = blot_cy - blot_h / 2   # -2.375
        left_edge = -4.25
        lane_w = 1.88
        total_3_w = 3 * lane_w         # 5.64
        total_5_w = 5 * lane_w         # 9.40

        lanes_3 = [
            {"x0": 0.03, "x1": 0.31, "smear": 0.04, "bands": _ladder_bands()},
            _sample_lane(0.35, 0.65, target_y=0.49, target_glow=0.14, target_int=0.80, smear=0.12),
            _sample_lane(0.69, 0.97, target_y=0.49, target_glow=0.52, target_int=0.98, smear=0.14),
        ]
        img_3 = _blot_panel_image(total_3_w, blot_h, lanes_3, px_per_u=115, seed=31)
        img_3.move_to([left_edge + total_3_w / 2, blot_cy, 0])
        brd_3 = Rectangle(width=total_3_w, height=blot_h, stroke_color="#6E7C88", stroke_width=2.0, fill_opacity=0).move_to(img_3)

        def lane_cx(i):
            return left_edge + (i + 0.5) * lane_w

        y_targ = top_y - 0.49 * blot_h
        lbl_lad = T("Ladder", 24, C_LADDER, weight=BOLD).next_to([lane_cx(0), top_y, 0], UP, buff=0.16)
        lbl_a = T("Sample A", 24, TEXT, weight=BOLD).next_to([lane_cx(1), top_y, 0], UP, buff=0.16)
        lbl_b = T("Sample B", 24, TEXT, weight=BOLD).next_to([lane_cx(2), top_y, 0], UP, buff=0.16)
        scale_ticks = _size_scale_ticks(left_edge - 0.14, top_y - 0.30, bot_y + 0.30, count=7)
        # Keep dashed ladder guide strictly between Ladder and Sample A edge (never slicing through band cores)
        lad_guide = DashedLine([lane_cx(0) + 0.58, y_targ, 0], [left_edge + lane_w + 0.16, y_targ, 0],
                               color=C_LADDER, stroke_width=2.4, dash_length=0.11).set_opacity(0.75)

        self.add(img_3, brd_3, lbl_lad, lbl_a, lbl_b, scale_ticks, lad_guide)

        # Hop to Graduate on first words
        self.at("Right size alone")
        badge.hop_to(self, 3, run_time=0.6)

        # Briefly overlay a small GRAY ghost band cleanly inside Sample A at target height with '?' above
        # (never straddling the divider between Ladder and Sample A)
        ghost = band_rect(1.30, 0.24, C_OTHER, glow=0.0, stroke=1.8).set_opacity(0.86).move_to([lane_cx(1), y_targ, 0])
        q_m = T("?", 34, GOLD, weight=BOLD).next_to(ghost, UP, buff=0.14)
        self.play(FadeIn(ghost), FadeIn(q_m, scale=0.8), run_time=0.5)
        self.wait(1.0)
        self.play(FadeOut(ghost), FadeOut(q_m), run_time=0.45)

        # Smoothly extend grainy membrane rightward to show Positive and Negative lanes
        self.at("On that same blot")
        ext_w = 2 * lane_w  # 3.76
        ext_cx = left_edge + total_3_w + ext_w / 2

        pos_good_lane = {
            "x0": 0.04, "x1": 0.47, "smear": 0.14,
            "bands": [
                {"y": 0.49, "h": 0.026, "w_frac": 0.72, "color": C_TARGET, "intensity": 0.98, "glow": 0.56, "fuzzy": 0.18},
            ],
        }
        neg_clean_lane = {
            "x0": 0.53, "x1": 0.96, "smear": 0.06,
            "bands": [],
        }
        img_ext_ok = _blot_panel_image(ext_w, blot_h, [pos_good_lane, neg_clean_lane], px_per_u=115, seed=37, speck_count=16)
        img_ext_ok.move_to([ext_cx, blot_cy, 0])
        brd_ext = Rectangle(width=total_5_w, height=blot_h, stroke_color="#6E7C88", stroke_width=2.0, fill_opacity=0).move_to(
            [left_edge + total_5_w / 2, blot_cy, 0]
        )
        lbl_pos = T("Positive", 24, TEXT, weight=BOLD).next_to([lane_cx(3), top_y, 0], UP, buff=0.16)
        lbl_neg = T("Negative", 24, TEXT, weight=BOLD).next_to([lane_cx(4), top_y, 0], UP, buff=0.16)

        self.play(
            FadeIn(img_ext_ok, shift=RIGHT * 0.25),
            ReplacementTransform(brd_3, brd_ext),
            FadeIn(lbl_pos), FadeIn(lbl_neg),
            run_time=0.7,
        )

        # Single-lane realistic overlays for failed Positive & stray Negative (NO dashed boxes!)
        pos_fail_img = _blot_panel_image(
            lane_w - 0.08, blot_h - 0.08,
            [{"x0": 0.08, "x1": 0.92, "smear": 0.11, "bands": []}],
            px_per_u=115, seed=41, dividers=False, speck_count=10,
        ).move_to([lane_cx(3), blot_cy, 0])

        neg_stray_img = _blot_panel_image(
            lane_w - 0.08, blot_h - 0.08,
            [{"x0": 0.08, "x1": 0.92, "smear": 0.13, "bands": [
                {"y": 0.49, "h": 0.032, "w_frac": 0.72, "color": C_FAIL, "intensity": 0.95, "glow": 0.22, "fuzzy": 0.58},
                {"y": 0.45, "h": 0.048, "w_frac": 0.55, "color": C_OTHER, "intensity": 0.24, "glow": 0.18, "fuzzy": 0.75},
            ]}],
            px_per_u=115, seed=43, dividers=False, speck_count=10,
        ).move_to([lane_cx(4), blot_cy, 0])

        # Crossfade ONLY the Positive lane into a realistic blank failed blot lane
        self.at("if blank")
        fail_lbl = T("test failed", 26, C_FAIL, weight=BOLD).move_to([lane_cx(3), top_y + 1.28, 0])
        fail_sub = T("if blank", 22, C_FAIL).next_to(fail_lbl, DOWN, buff=0.08)
        self.play(
            FadeIn(pos_fail_img),
            FadeIn(fail_lbl),
            FadeIn(fail_sub),
            run_time=0.6,
        )

        # Restore glowing TEAL band in Positive; shift emphasis to clean dark Negative lane
        self.at("A negative control lacks it")
        neg_focus = Rectangle(width=lane_w - 0.04, height=blot_h + 0.04,
                              stroke_color=TEXT, stroke_width=2.8, fill_opacity=0).move_to([lane_cx(4), blot_cy, 0])
        self.play(
            FadeOut(pos_fail_img),
            FadeOut(fail_lbl),
            FadeOut(fail_sub),
            Create(neg_focus),
            run_time=0.6,
        )

        # Crossfade a realistic feathered glowing stray band into Negative lane
        self.at("a band there warns of stray signal")
        stray_lbl = T("stray signal", 26, C_FAIL, weight=BOLD).move_to([lane_cx(4), top_y + 1.28, 0])
        stray_sub = T("if a band appears", 22, C_FAIL).next_to(stray_lbl, DOWN, buff=0.08)
        self.play(
            FadeIn(neg_stray_img),
            FadeIn(stray_lbl),
            FadeIn(stray_sub),
            run_time=0.65,
        )
        self.finish()


# =================================================================== s11_grad_linear
class S11GradLinear(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Computed tight-knee saturation curve: strictly linear up to ~0.38, flattens along RED ceiling
        y_max = 1.0
        lin_end = 0.38

        def sat_fn(x):
            x = max(0.0, float(x))
            s = x / 0.52
            p = 10.0
            return y_max * s / ((1.0 + s ** p) ** (1.0 / p))

        # Spacious graph filling left and center thirds (no inset blot overlapping it)
        P = Plot(box=(-4.85, 1.85, -2.15, 1.55), xr=(0, 1.5), yr=(0, 1.24),
                 xticks=(), yticks=(), xlabel="target amount", ylabel="brightness",
                 color=TEXT, size=24, label_size=26)

        # Neutral dashed outline marking strictly the straight linear segment (never a color fill)
        p_bl = P.pt(0.0, 0.0)
        p_tr = P.pt(lin_end, sat_fn(lin_end) + 0.05)
        lin_rect = DashedVMobject(
            Rectangle(width=p_tr[0] - p_bl[0], height=p_tr[1] - p_bl[1],
                      stroke_color=GREY, stroke_width=2.5).move_to((p_bl + p_tr) / 2),
            num_dashes=24,
        )
        lin_lbl = T("linear range", 24, TEXT, weight=BOLD).next_to(lin_rect, UP, buff=0.18).align_to(lin_rect, LEFT).shift(RIGHT * 0.16)
        lin_lbl.layout_ok = True

        # Horizontal RED ceiling labeled 'maxed out'
        ceil_ln = DashedLine(P.pt(0, y_max), P.pt(1.5, y_max), color=C_FAIL, stroke_width=3, dash_length=0.14)
        ceil_lbl = T("maxed out", 26, C_FAIL, weight=BOLD).next_to(P.pt(1.5, y_max), UP, buff=0.18).align_to(P.pt(1.5, y_max), RIGHT)

        curve = P.curve(sat_fn, x0=0.0, x1=1.5, color=TEXT, width=5, n=180)
        self.add(P, lin_rect, lin_lbl, ceil_ln, ceil_lbl, curve)

        # Two TEAL dots driven by ValueTrackers — both cleanly inside the straight linear box
        x1 = ValueTracker(0.16)
        x2 = ValueTracker(0.32)  # exact 2x amount and ~2.00x height on the linear slope!

        dot1 = P.dot(lambda: x1.get_value(), lambda: sat_fn(x1.get_value()), color=C_TARGET, ring=TEXT, radius=0.12)
        dot2 = P.dot(lambda: x2.get_value(), lambda: sat_fn(x2.get_value()), color=C_TARGET, ring=TEXT, radius=0.12)

        def make_guides(xt):
            return always_redraw(lambda: VGroup(
                DashedLine(P.pt(xt.get_value(), 0), P.pt(xt.get_value(), sat_fn(xt.get_value())),
                           color=GREY, stroke_width=1.8, dash_length=0.09),
                DashedLine(P.pt(0, sat_fn(xt.get_value())), P.pt(xt.get_value(), sat_fn(xt.get_value())),
                           color=GREY, stroke_width=1.8, dash_length=0.09),
            ))

        guides = VGroup(make_guides(x1), make_guides(x2))

        self.at("where double the protein")
        self.play(FadeIn(guides), FadeIn(dot1), FadeIn(dot2), run_time=0.65)

        # Both TEAL dots slide smoothly right along the curve onto the flat RED ceiling
        self.at("Too much sample maxes out")
        self.play(
            x1.animate.set_value(0.92),
            x2.animate.set_value(1.36),
            run_time=1.8,
            rate_func=smooth,
        )

        # Two realistic feathered TEAL blot band icons appear side-by-side in right third
        self.at("making different amounts look equally bright")
        icon_w, icon_h = 1.48, 1.85
        less_img = _blot_panel_image(
            icon_w, icon_h,
            [{"x0": 0.08, "x1": 0.92, "smear": 0.12, "bands": [
                {"y": 0.50, "h": 0.068, "w_frac": 0.74, "color": C_TARGET, "intensity": 1.00, "glow": 1.05, "fuzzy": 0.18},
            ]}],
            px_per_u=115, seed=53, dividers=False, speck_count=10,
        ).move_to([3.30, -0.25, 0])
        more_img = _blot_panel_image(
            icon_w, icon_h,
            [{"x0": 0.08, "x1": 0.92, "smear": 0.12, "bands": [
                {"y": 0.50, "h": 0.068, "w_frac": 0.74, "color": C_TARGET, "intensity": 1.00, "glow": 1.05, "fuzzy": 0.18},
            ]}],
            px_per_u=115, seed=59, dividers=False, speck_count=10,
        ).move_to([5.10, -0.25, 0])
        less_brd = Rectangle(width=icon_w, height=icon_h, stroke_color="#6E7C88", stroke_width=2.0, fill_opacity=0).move_to(less_img)
        more_brd = Rectangle(width=icon_w, height=icon_h, stroke_color="#6E7C88", stroke_width=2.0, fill_opacity=0).move_to(more_img)
        lbl_less = T("less", 26, TEXT, weight=BOLD).next_to(less_img, UP, buff=0.16)
        lbl_more = T("more", 26, TEXT, weight=BOLD).next_to(more_img, UP, buff=0.16)
        eq_tag = T("looks equal", 26, C_FAIL, weight=BOLD).move_to([4.20, -1.62, 0])

        self.play(
            FadeIn(less_img), FadeIn(less_brd), FadeIn(lbl_less),
            FadeIn(more_img), FadeIn(more_brd), FadeIn(lbl_more),
            FadeIn(eq_tag),
            run_time=0.75,
        )
        self.finish()


# =================================================================== s13_close
class S13Close(SpokenScene):
    def construct(self):
        tag = scope_tag("schematic")
        self.add(tag)

        # Full HopLadder at frame left, Hex on top Graduate rung (here=3)
        lad = HopLadder(
            [dict(level="Grade 7"), dict(level="High school"),
             dict(level="College"), dict(level="Graduate")],
            here=3, x=-5.8, y_bottom=-2.45, spacing=1.35, text_w=6.8,
            hex_h=0.72, level_size=22, title_size=23,
        )
        self.add(lad)

        # Right half reprise: compact gel -> membrane -> antibody -> WHITE light
        gel_c = np.array([2.85, -0.15, 0.0])
        mem_c = np.array([5.15, -0.15, 0.0])
        r_gel = RoundedRectangle(corner_radius=0.12, width=1.6, height=3.5,
                                 stroke_color=TEXT, stroke_width=2.5,
                                 fill_color="#1A242D", fill_opacity=0.92).move_to(gel_c)
        r_mem = RoundedRectangle(corner_radius=0.12, width=1.6, height=3.5,
                                 stroke_color=TEXT, stroke_width=2.5,
                                 fill_color="#23303B", fill_opacity=0.94).move_to(mem_c)
        gl_lbl = T("gel", 24, TEXT).next_to(r_gel, UP, buff=0.14)
        mb_lbl = T("membrane", 24, TEXT).next_to(r_mem, UP, buff=0.14)
        arr = Arrow(r_gel.get_right() + RIGHT * 0.08, r_mem.get_left() + LEFT * 0.08,
                    color=TEXT, stroke_width=3.5, buff=0)
        b_top = band_rect(1.12, 0.18, C_OTHER).move_to(gel_c + UP * 0.9)
        b_mid = band_rect(1.12, 0.20, C_TARGET).move_to(gel_c)
        b_bot = band_rect(1.12, 0.18, C_OTHER).move_to(gel_c + DOWN * 0.9)
        # All three bands copied onto membrane with NO white glow yet
        m_top = band_rect(1.12, 0.18, C_OTHER).move_to(mem_c + UP * 0.9)
        m_mid = band_rect(1.12, 0.20, C_TARGET, glow=0.0).move_to(mem_c)
        m_bot = band_rect(1.12, 0.18, C_OTHER).move_to(mem_c + DOWN * 0.9)
        m_mid_lit = band_rect(1.12, 0.22, C_TARGET, glow=0.88).move_to(mem_c)
        # Inverted GOLD Y-shaped antibody: stem points up, two Fab arm tips touch the top edge of m_mid
        m_ab = y_antibody(scale=0.82, color=C_AB, stroke=3.5).rotate(PI).move_to(mem_c + UP * 0.28)
        m_ab.set_z_index(10)

        self.add(r_gel, r_mem, gl_lbl, mb_lbl, arr)

        # Single-word cues exactly as TASK.md specifies
        self.at("a")
        self.play(
            FadeIn(lad.fill(0, "Sort by size, detect target")),
            FadeIn(VGroup(b_top, b_mid, b_bot)),
            run_time=0.5,
        )

        self.at("blot")
        self.play(
            FadeIn(lad.fill(1, "Gel sorts; antibodies detect targets")),
            run_time=0.5,
        )

        self.at("proteins")
        self.play(
            FadeIn(lad.fill(2, "Estimate size; compare corrected brightness")),
            FadeIn(VGroup(m_top, m_mid, m_bot)),
            run_time=0.55,
        )

        self.at("size")
        self.play(
            FadeIn(lad.fill(3, "Controls test identity and signal limits")),
            FadeIn(m_ab, shift=DOWN * 0.35),
            run_time=0.55,
        )
        # Only after the inverted antibody binds the TEAL band does it emit WHITE glow
        self.play(
            ReplacementTransform(m_mid, m_mid_lit),
            run_time=0.55,
        )
        self.finish()


# =================================================================== s14_end
class S14End(EndCard):
    LINE = "A western blot sorts proteins by size so an antibody can spot your target."
