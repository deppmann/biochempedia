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
        # GOLD tags drift in: 3 stick to TEAL beads and emit WHITE light; 2 hit GRAY and slide off
        tags = VGroup()
        stick_anims = []
        glow_halos = VGroup()
        for tb in teal_on_sheet:
            tg = y_antibody(scale=0.85, color=C_AB, stroke=3.5)
            tg.move_to(tb.get_center() + LEFT * 2.4 + UP * 0.3)
            tags.add(tg)
            dest = tb.get_center() + UP * 0.30
            halo = Circle(radius=0.38, stroke_width=0, fill_color=C_LIGHT, fill_opacity=0.68).move_to(tb.get_center())
            glow_halos.add(halo)
            stick_anims.append(tg.animate.move_to(dest))

        bounce_tags = VGroup()
        for gb in gray_on_sheet[:2]:
            tg = y_antibody(scale=0.85, color=C_AB, stroke=3.5)
            tg.move_to(gb.get_center() + LEFT * 2.4)
            bounce_tags.add(tg)

        self.play(FadeIn(tags), FadeIn(bounce_tags), run_time=0.3)
        self.play(
            *stick_anims,
            *[bt.animate.move_to(gb.get_center() + RIGHT * 0.15) for bt, gb in zip(bounce_tags, gray_on_sheet[:2])],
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

        # Gel slab fills center
        gel_w, gel_h = 4.6, 5.1
        gel_c = np.array([0.4, -0.15, 0.0])
        gel = RoundedRectangle(corner_radius=0.14, width=gel_w, height=gel_h,
                               stroke_color=TEXT, stroke_width=3,
                               fill_color="#1A242D", fill_opacity=0.90).move_to(gel_c)
        well = Rectangle(width=2.9, height=0.66, stroke_color=TEXT, stroke_width=2,
                         fill_color="#0E151B", fill_opacity=0.95)
        well.move_to([gel_c[0], gel_c[1] + gel_h / 2 - 0.45, 0])
        gel_lbl = T("gel", 28, TEXT).next_to(gel, RIGHT, buff=0.25).align_to(gel, UP).shift(DOWN * 0.3)

        elec_top = Line([gel_c[0] - 2.6, gel_c[1] + gel_h / 2 + 0.22, 0],
                        [gel_c[0] + 2.6, gel_c[1] + gel_h / 2 + 0.22, 0],
                        color=GREY, stroke_width=6)
        elec_bot = Line([gel_c[0] - 2.6, gel_c[1] - gel_h / 2 - 0.22, 0],
                        [gel_c[0] + 2.6, gel_c[1] - gel_h / 2 - 0.22, 0],
                        color=GREY, stroke_width=6)
        minus_lbl = M("−", 36, TEXT).next_to(elec_top, LEFT, buff=0.22)
        plus_lbl = M("+", 36, TEXT).next_to(elec_bot, LEFT, buff=0.22)
        self.add(gel, well, gel_lbl, elec_top, elec_bot, minus_lbl, plus_lbl)

        # Three folded ribbons inside the well (short GRAY, medium TEAL, long GRAY)
        def folded_chain(col, size_factor, center):
            pts = [
                center + np.array([-0.26, 0.03, 0]) * size_factor,
                center + np.array([-0.12, 0.10, 0]) * size_factor,
                center + np.array([0.0, -0.06, 0]) * size_factor,
                center + np.array([0.14, 0.09, 0]) * size_factor,
                center + np.array([0.26, -0.02, 0]) * size_factor,
            ]
            line = VMobject(stroke_color=col, stroke_width=5).set_points_smoothly(pts)
            return line

        def sds_chain(col, length, n_minus, center):
            line = Line(center + LEFT * (length / 2), center + RIGHT * (length / 2),
                        color=col, stroke_width=6)
            line.set_cap_style(CapStyleType.ROUND)
            coats = VGroup()
            xs = np.linspace(-length / 2 + 0.12, length / 2 - 0.12, n_minus)
            for xx in xs:
                dot = Dot(center + np.array([xx, 0.17, 0]), radius=0.075, color=C_SDS)
                sgn = M("−", 22, C_SDS).move_to(center + np.array([xx, -0.19, 0]))
                coats.add(dot, sgn)
            return VGroup(line, coats)

        y_w = well.get_center()[1]
        folded = VGroup(
            folded_chain(C_OTHER, 0.72, np.array([gel_c[0] - 0.95, y_w, 0])),
            folded_chain(C_TARGET, 0.90, np.array([gel_c[0], y_w, 0])),
            folded_chain(C_OTHER, 1.08, np.array([gel_c[0] + 0.98, y_w, 0])),
        )
        self.add(folded)

        self.at("heat and the")
        badge.hop_to(self, 1, run_time=0.6)

        # Warm heat glow fits cleanly inside gel + SDS unfolds chains proportional to length
        heat_glow = RoundedRectangle(corner_radius=0.14, width=gel_w - 0.25, height=0.92,
                                     stroke_width=0, fill_color=C_SDS, fill_opacity=0.22).move_to(well)
        sds_lbl = T("SDS", 30, C_SDS, weight=BOLD).next_to(gel, LEFT, buff=0.35).align_to(well, UP).shift(DOWN * 0.1)
        # Unfolded lengths: short=0.80 (3 signs), medium TEAL=1.35 (5 signs), long=2.15 (8 signs)
        # Keep vertical order long (top), med (mid), short (bottom) from the start so they NEVER swap!
        unfolded_long = sds_chain(C_OTHER, 2.15, 8, np.array([gel_c[0], y_w - 0.85, 0]))
        unfolded_med = sds_chain(C_TARGET, 1.35, 5, np.array([gel_c[0], y_w - 1.50, 0]))
        unfolded_short = sds_chain(C_OTHER, 0.80, 3, np.array([gel_c[0], y_w - 2.15, 0]))

        self.play(FadeIn(heat_glow), FadeIn(sds_lbl), run_time=0.5)
        self.play(
            ReplacementTransform(folded[0], unfolded_short),
            ReplacementTransform(folded[1], unfolded_med),
            ReplacementTransform(folded[2], unfolded_long),
            run_time=1.8,
        )
        self.play(FadeOut(heat_glow), run_time=0.4)

        self.at("size the main difference")
        # Align all three cleanly at their left edges to clearly show equal spacing of ORANGE '-' signs
        align_x = gel_c[0] - 1.05
        self.play(
            unfolded_long.animate.move_to([align_x + 2.15 / 2, y_w - 0.75, 0]),
            unfolded_med.animate.move_to([align_x + 1.35 / 2, y_w - 1.40, 0]),
            unfolded_short.animate.move_to([align_x + 0.80 / 2, y_w - 2.05, 0]),
            run_time=0.9,
        )

        self.at("in an electric field")
        # Electrodes light up; all three chains smoothly migrate downward through the FULL gel height
        # at distinct steady speeds (short fastest, medium TEAL middle, long slowest), NO swapping or jumping!
        self.play(
            elec_top.animate.set_color(C_SDS).set_stroke(width=8),
            elec_bot.animate.set_color(C_TARGET).set_stroke(width=8),
            minus_lbl.animate.set_color(C_SDS),
            plus_lbl.animate.set_color(C_TARGET),
            run_time=0.35,
        )
        # Target final y positions spread cleanly across the gel (well bottom is 1.62, gel bottom is -2.70)
        migrate_dur = max(2.2, self.duration - self.elapsed() - 0.65)
        self.play(
            unfolded_long.animate.move_to([gel_c[0], 0.55, 0]),
            unfolded_med.animate.move_to([gel_c[0], -0.78, 0]),
            unfolded_short.animate.move_to([gel_c[0], -2.12, 0]),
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


# =================================================================== s04_hs_transfer
class S04HsTransfer(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Face-on gel with the three sorted bands from s03
        gel_w, gel_h = 3.8, 4.7
        gel_c = np.array([0.0, -0.2, 0.0])
        gel = RoundedRectangle(corner_radius=0.14, width=gel_w, height=gel_h,
                               stroke_color=TEXT, stroke_width=3,
                               fill_color="#1A242D", fill_opacity=0.90).move_to(gel_c)
        gel_lbl = T("gel", 28, TEXT).next_to(gel, UP, buff=0.18)
        b_long = band_rect(2.4, 0.24, C_OTHER).move_to([0.0, 0.95, 0])
        b_med = band_rect(2.4, 0.24, C_TARGET).move_to([0.0, -0.20, 0])
        b_short = band_rect(2.4, 0.24, C_OTHER).move_to([0.0, -1.35, 0])
        bands = VGroup(b_long, b_med, b_short)
        self.add(gel, gel_lbl, bands)

        # GOLD antibody bumps into gel face and bounces away
        self.at("The tags are antibodies")
        ab = y_antibody(scale=1.25, color=C_AB, stroke=4.5).move_to([3.5, -0.2, 0])
        ab_lbl = T("antibody", 28, C_AB, weight=BOLD).next_to(ab, RIGHT, buff=0.22)
        self.play(FadeIn(ab), FadeIn(ab_lbl), run_time=0.35)
        self.play(
            ab.animate.move_to([2.35, -0.2, 0]),
            ab_lbl.animate.move_to([3.45, -0.2, 0]),
            run_time=0.85,
        )
        # Bump & bounce back
        self.play(
            ab.animate.move_to([3.25, 0.35, 0]),
            ab_lbl.animate.move_to([4.35, 0.35, 0]),
            run_time=0.65,
        )
        self.play(FadeOut(ab), FadeOut(ab_lbl), run_time=0.35)

        # Exploded side view: '-' electrode | gel | membrane | '+' electrode
        self.at("electricity moves")
        side_gel = Rectangle(width=0.62, height=4.4, stroke_color=TEXT, stroke_width=2.5,
                             fill_color="#1A242D", fill_opacity=0.92).move_to([-1.25, -0.2, 0])
        side_mem = Rectangle(width=0.22, height=4.4, stroke_color=TEXT, stroke_width=2.5,
                             fill_color="#2A3945", fill_opacity=0.95).move_to([1.35, -0.2, 0])
        s_gel_lbl = T("gel", 28, TEXT).next_to(side_gel, UP, buff=0.2)
        s_mem_lbl = T("membrane", 28, TEXT).next_to(side_mem, UP, buff=0.2)
        e_left = Line([-2.8, -2.2, 0], [-2.8, 1.8, 0], color=C_SDS, stroke_width=7)
        e_right = Line([2.9, -2.2, 0], [2.9, 1.8, 0], color=C_TARGET, stroke_width=7)
        m_sign = M("−", 38, C_SDS).next_to(e_left, LEFT, buff=0.22)
        p_sign = M("+", 38, C_TARGET).next_to(e_right, RIGHT, buff=0.22)

        # Side-view protein bars in gel
        s_bars_move = VGroup(
            Rectangle(width=0.40, height=0.22, stroke_width=0, fill_color=C_OTHER, fill_opacity=0.92).move_to([-1.25, 0.95, 0]),
            Rectangle(width=0.40, height=0.22, stroke_width=0, fill_color=C_TARGET, fill_opacity=0.92).move_to([-1.25, -0.20, 0]),
            Rectangle(width=0.40, height=0.22, stroke_width=0, fill_color=C_OTHER, fill_opacity=0.92).move_to([-1.25, -1.35, 0]),
        )
        # Faint traces left behind in gel (transfer is not complete)
        s_traces = s_bars_move.copy().set_opacity(0.24)

        self.play(
            FadeOut(gel), FadeOut(gel_lbl), FadeOut(bands),
            FadeIn(side_gel), FadeIn(side_mem), FadeIn(s_gel_lbl), FadeIn(s_mem_lbl),
            FadeIn(e_left), FadeIn(e_right), FadeIn(m_sign), FadeIn(p_sign),
            FadeIn(s_traces), FadeIn(s_bars_move),
            run_time=0.7,
        )
        # Transfer strictly horizontally (perpendicular to gel face)
        self.play(
            s_bars_move.animate.shift(RIGHT * 2.6),
            run_time=1.8,
            rate_func=smooth,
        )

        # Rotate back to face-on membrane view
        self.at("spare protein coats")
        mem_face = RoundedRectangle(corner_radius=0.14, width=gel_w, height=gel_h,
                                    stroke_color=TEXT, stroke_width=3,
                                    fill_color="#23303B", fill_opacity=0.94).move_to(gel_c)
        mem_lbl = T("membrane", 28, TEXT).next_to(mem_face, UP, buff=0.18)
        m_long = band_rect(2.4, 0.24, C_OTHER).move_to([0.0, 0.95, 0])
        m_med = band_rect(2.4, 0.24, C_TARGET).move_to([0.0, -0.20, 0])
        m_short = band_rect(2.4, 0.24, C_OTHER).move_to([0.0, -1.35, 0])
        m_bands = VGroup(m_long, m_med, m_short)

        self.play(
            FadeOut(side_gel), FadeOut(side_mem), FadeOut(s_gel_lbl), FadeOut(s_mem_lbl),
            FadeOut(e_left), FadeOut(e_right), FadeOut(m_sign), FadeOut(p_sign),
            FadeOut(s_traces), FadeOut(s_bars_move),
            FadeIn(mem_face), FadeIn(mem_lbl), FadeIn(m_bands),
            run_time=0.6,
        )
        # Pale GRAY blocking dots fill empty spots between bands
        rng = np.random.default_rng(44)
        dots = VGroup()
        for _ in range(52):
            xx = rng.uniform(-1.6, 1.6)
            yy = rng.uniform(-2.25, 1.85)
            # Keep clear of the 3 bands
            if any(abs(yy - by) < 0.30 for by in (0.95, -0.20, -1.35)):
                continue
            dots.add(Dot([xx, yy, 0], radius=0.055, color="#B2BCC6").set_opacity(0.65))
        self.play(LaggedStart(*[FadeIn(d, scale=0.6) for d in dots], lag_ratio=0.03), run_time=1.0)

        # GOLD antibody drifts toward a bare spot and bounces off
        ab2 = y_antibody(scale=1.1, color=C_AB, stroke=4.0).move_to([3.3, 0.38, 0])
        self.play(FadeIn(ab2), run_time=0.25)
        self.play(ab2.animate.move_to([1.2, 0.38, 0]), run_time=0.7)
        self.play(ab2.animate.move_to([3.0, 0.85, 0]), run_time=0.65)
        self.finish()


# =================================================================== s04b_hs_detect
class S04bHsDetect(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Zoomed view of the TEAL band on the membrane
        mem_bg = RoundedRectangle(corner_radius=0.18, width=8.6, height=4.4,
                                  stroke_color=TEXT, stroke_width=2.5,
                                  fill_color="#1D2832", fill_opacity=0.92).move_to([0.4, -0.35, 0])
        teal_band = RoundedRectangle(corner_radius=0.12, width=7.2, height=0.62,
                                     stroke_color=C_TARGET, stroke_width=2.5,
                                     fill_color=C_TARGET, fill_opacity=0.35).move_to([0.4, -1.55, 0])
        band_lbl = T("target band", 26, C_TARGET, weight=BOLD).next_to(mem_bg, UP, buff=0.16).shift(RIGHT * 0.2)
        self.add(mem_bg, teal_band, band_lbl)

        # Three TEAL target protein sites along the band
        xs_t = [-1.6, 0.4, 2.4]
        targets = VGroup(*[
            protein_blob(radius=0.22, color=C_TARGET, aspect=1.2).move_to([xx, -1.55, 0])
            for xx in xs_t
        ])
        self.add(targets)

        # Primary GOLD antibodies dock onto TEAL targets (arms down, Fc stem pointing UP)
        self.at("An antibody binds")
        prim_bound = VGroup()
        for xx in xs_t:
            ab = y_antibody(scale=1.55, color=C_AB, stroke=4.5).rotate(PI).move_to([xx, -0.84, 0])
            prim_bound.add(ab)
        prim_start = [ab.get_center() + UP * 1.9 + RIGHT * (0.4 if i % 2 == 0 else -0.4) for i, ab in enumerate(prim_bound)]
        prim_loose = VGroup(
            y_antibody(scale=1.25, color=C_AB, stroke=4.0).move_to([-0.6, 0.8, 0]).rotate(0.4),
            y_antibody(scale=1.25, color=C_AB, stroke=4.0).move_to([1.5, 0.9, 0]).rotate(-0.5),
            y_antibody(scale=1.25, color=C_AB, stroke=4.0).move_to([3.3, 0.2, 0]).rotate(0.8),
        )
        for ab, p0 in zip(prim_bound, prim_start):
            ab.move_to(p0)
        self.play(FadeIn(prim_bound), FadeIn(prim_loose), run_time=0.45)
        self.play(*[ab.animate.move_to([xx, -0.84, 0]) for ab, xx in zip(prim_bound, xs_t)], run_time=1.2)

        # First wash wave sweeps unbound primary antibodies away
        self.at("washing clears the rest")
        wave1 = Rectangle(width=1.4, height=4.4, stroke_width=0, fill_color=C_WASH, fill_opacity=0.28).move_to([-4.6, -0.35, 0])
        self.play(FadeIn(wave1), run_time=0.15)
        self.play(
            wave1.animate.move_to([5.4, -0.35, 0]),
            prim_loose.animate.shift(RIGHT * 4.5).set_opacity(0.0),
            run_time=1.35,
            rate_func=linear,
        )
        self.remove(wave1, prim_loose)

        # Enzyme-carrying secondary antibodies: 3 per bound primary, gripping the Fc stem!
        # With primary scaled 1.55 rotated PI at y=-0.84, its Fc stem runs vertically from ~-0.88 to -0.50.
        self.at("Enzyme-carrying antibodies")
        sec_bound = VGroup()
        sec_dests = []
        # (dx, dy, rotation_angle, start_offset)
        # rot=PI/2 points Fab arms RIGHT (left side of stem); rot=PI points DOWN (top of stem);
        # rot=-PI/2 points Fab arms LEFT (right side of stem).
        stem_docks = [
            (-0.20, 0.16, PI / 2, np.array([-0.9, 1.15, 0])),
            (0.0, 0.56, PI, np.array([0.0, 1.45, 0])),
            (0.20, 0.16, -PI / 2, np.array([0.9, 1.15, 0])),
        ]
        for xx in xs_t:
            stem_base = np.array([xx, -0.84, 0.0])
            for dx, dy, rot, s_off in stem_docks:
                s_ab = y_antibody(scale=0.80, color=C_AB, stroke=3.2, enzyme=True)
                s_ab.rotate(rot)
                dest = stem_base + np.array([dx, dy, 0.0])
                s_ab.move_to(dest + s_off)
                sec_bound.add(s_ab)
                sec_dests.append(dest)
        sec_loose = VGroup(
            y_antibody(scale=0.80, color=C_AB, stroke=3.2, enzyme=True).move_to([-2.8, 0.9, 0]).rotate(0.6),
            y_antibody(scale=0.80, color=C_AB, stroke=3.2, enzyme=True).move_to([3.3, 1.0, 0]).rotate(-0.4),
        )
        self.play(FadeIn(sec_bound), FadeIn(sec_loose), run_time=0.4)
        self.play(
            *[s.animate.move_to(d) for s, d in zip(sec_bound, sec_dests)],
            run_time=2.6,
            rate_func=smooth,
        )

        # Second wash wave clears loose secondary antibodies
        self.at("After another wash")
        wave2 = Rectangle(width=1.4, height=4.4, stroke_width=0, fill_color=C_WASH, fill_opacity=0.28).move_to([-4.6, -0.35, 0])
        self.play(FadeIn(wave2), run_time=0.15)
        self.play(
            wave2.animate.move_to([5.4, -0.35, 0]),
            sec_loose.animate.shift(RIGHT * 4.5).set_opacity(0.0),
            run_time=1.3,
            rate_func=linear,
        )
        self.remove(wave2, sec_loose)

        # Chemical tint flows across; soft feathered WHITE glow radiates from the TEAL band
        # plus crisp pinpoint glow cores on each enzyme dot (no hard overlapping circles!)
        self.at("added chemical into light")
        chem = RoundedRectangle(corner_radius=0.18, width=8.6, height=4.4,
                                stroke_width=0, fill_color="#DCEBF5", fill_opacity=0.09).move_to([0.4, -0.35, 0])
        soft_glow = VGroup(*[
            RoundedRectangle(
                corner_radius=0.22 + 0.08 * i,
                width=7.2 + 0.28 * i,
                height=0.62 + 0.28 * i,
                stroke_width=0, fill_color=C_LIGHT, fill_opacity=op,
            ).move_to(teal_band)
            for i, op in enumerate([0.34, 0.20, 0.12, 0.07, 0.04])
        ])
        pinpoints = VGroup()
        for s_ab in sec_bound:
            pos = s_ab.enzyme.get_center()
            pinpoints.add(
                Circle(radius=0.13, stroke_width=0, fill_color=C_LIGHT, fill_opacity=0.28).move_to(pos),
                Circle(radius=0.075, stroke_width=0, fill_color=C_LIGHT, fill_opacity=0.88).move_to(pos),
            )
        self.play(FadeIn(chem), run_time=0.45)
        self.play(
            *[s_ab.enzyme.animate.set_fill(C_LIGHT).set_stroke(C_LIGHT) for s_ab in sec_bound],
            teal_band.animate.set_fill(interpolate_color(ManimColor(C_TARGET), ManimColor(C_LIGHT), 0.58), opacity=0.88),
            FadeIn(soft_glow),
            FadeIn(pinpoints),
            run_time=1.1,
        )
        self.finish()


# =================================================================== s05_hs_uses
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Glowing blot starts centered-ish and shrinks to left center
        mini_mem = RoundedRectangle(corner_radius=0.12, width=2.4, height=3.1,
                                    stroke_color=TEXT, stroke_width=2.5,
                                    fill_color="#1D2832", fill_opacity=0.92).move_to([-2.9, -0.25, 0])
        mb1 = band_rect(1.5, 0.16, C_OTHER).move_to([-2.9, 0.55, 0])
        mb2 = band_rect(1.5, 0.18, C_TARGET, glow=0.85).move_to([-2.9, -0.25, 0])
        mb3 = band_rect(1.5, 0.16, C_OTHER).move_to([-2.9, -1.05, 0])
        blot_icon = VGroup(mini_mem, mb1, mb2, mb3)
        self.play(FadeIn(blot_icon, scale=1.25), run_time=0.6)

        icon_c = np.array([2.2, -0.15, 0.0])

        # 1) Lab technician: diagnostic blot strip with WHITE-lit bands
        self.at("lab technicians")
        strip = RoundedRectangle(corner_radius=0.1, width=1.15, height=3.4,
                                 stroke_color=TEXT, stroke_width=2.5,
                                 fill_color="#1A242D", fill_opacity=0.95).move_to(icon_c)
        s_bands = VGroup(
            band_rect(0.76, 0.16, C_LIGHT, glow=0.65).move_to(icon_c + UP * 1.0),
            band_rect(0.76, 0.16, C_LIGHT, glow=0.55).move_to(icon_c + UP * 0.25),
            band_rect(0.76, 0.16, C_LIGHT, glow=0.65).move_to(icon_c + DOWN * 0.7),
        )
        lbl1 = T("lab technician", 30, TEXT, weight=BOLD).next_to(strip, DOWN, buff=0.30)
        g1 = VGroup(strip, s_bands, lbl1)
        self.play(FadeIn(g1, shift=UP * 0.2), run_time=0.5)

        # 2) Cell biologist: pair of lanes with strong vs weaker TEAL band
        self.at("cell biologists")
        self.play(FadeOut(g1), run_time=0.35)
        frame2 = RoundedRectangle(corner_radius=0.12, width=3.2, height=3.1,
                                  stroke_color=TEXT, stroke_width=2.5,
                                  fill_color="#1A242D", fill_opacity=0.95).move_to(icon_c)
        b_strong = band_rect(1.0, 0.24, C_TARGET, glow=0.82).move_to(icon_c + LEFT * 0.72)
        b_weak = band_rect(1.0, 0.24, C_TARGET, glow=0.12).move_to(icon_c + RIGHT * 0.72)
        b_weak.core.set_opacity(0.45)
        lbl2 = T("cell biologist", 30, TEXT, weight=BOLD).next_to(frame2, DOWN, buff=0.30)
        g2 = VGroup(frame2, b_strong, b_weak, lbl2)
        self.play(FadeIn(g2, shift=UP * 0.2), run_time=0.5)

        # 3) Biochemists: purification column beside purified blot lane
        self.at("biochemists")
        self.play(FadeOut(g2), run_time=0.35)
        col_rect = RoundedRectangle(corner_radius=0.12, width=1.1, height=2.5,
                                    stroke_color=TEXT, stroke_width=2.5,
                                    fill_color="#253442", fill_opacity=0.92).move_to(icon_c + LEFT * 1.15 + UP * 0.25)
        nozzle = Polygon(col_rect.get_bottom() + LEFT * 0.3, col_rect.get_bottom() + RIGHT * 0.3,
                         col_rect.get_bottom() + DOWN * 0.45,
                         stroke_color=TEXT, stroke_width=2, fill_color="#253442", fill_opacity=0.92)
        lane3 = RoundedRectangle(corner_radius=0.1, width=1.35, height=3.0,
                                 stroke_color=TEXT, stroke_width=2.5,
                                 fill_color="#1A242D", fill_opacity=0.95).move_to(icon_c + RIGHT * 1.05)
        b_pure = band_rect(0.95, 0.24, C_TARGET, glow=0.88).move_to(lane3.get_center())
        arr = Arrow(col_rect.get_right() + RIGHT * 0.08, lane3.get_left() + LEFT * 0.08,
                    color=C_TARGET, stroke_width=3.5, buff=0)
        lbl3 = T("biochemist", 30, TEXT, weight=BOLD).next_to(VGroup(col_rect, lane3), DOWN, buff=0.52)
        g3 = VGroup(col_rect, nozzle, lane3, b_pure, arr, lbl3)
        self.play(FadeIn(g3, shift=UP * 0.2), run_time=0.5)
        self.finish()


# =================================================================== s06_col_readout
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # starts on High school, hops on "back to our"
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Two dishes at left feeding Sample A and Sample B
        # Shift blot right so purple 'size ladder' stays cleanly clear of the 'High school' badge label
        blot = build_ab_blot(show_ladder=True, x_center=0.75, y_top=2.05, y_bot=-1.55,
                             a_target_glow=0.0, b_target_glow=0.0,
                             a_ctrl_glow=0.25, b_ctrl_glow=0.68, show_ctrl=False)
        dish_a = build_cell_dish(center=[-4.65, 0.20, 0], radius=0.68, seed=1)
        dish_b = build_cell_dish(center=[-4.65, -1.55, 0], radius=0.68, seed=2)
        da_lbl = T("A", 26, TEXT, weight=BOLD).next_to(dish_a.rim, LEFT, buff=0.14)
        db_lbl = T("B", 26, TEXT, weight=BOLD).next_to(dish_b.rim, LEFT, buff=0.14)

        self.add(blot, dish_a, dish_b, da_lbl, db_lbl)

        self.at("back to our")
        badge.hop_to(self, 2, run_time=0.6)

        self.at("lets band height")
        # Dashed horizontal guide slides from TEAL target band across to PURPLE ladder
        guide = DashedLine([blot.x_b + 0.55, blot.y_targ, 0],
                           [blot.x_lad - 0.65, blot.y_targ, 0],
                           color=C_LADDER, stroke_width=3.5, dash_length=0.14)
        est_lbl = T("estimated size", 26, C_LADDER, weight=BOLD).next_to(blot.mem, RIGHT, buff=0.22).shift(UP * 0.4)
        self.play(Create(guide), FadeIn(est_lbl), run_time=2.2)

        self.at("brightness tracks amount")
        # Show fixed WHITE-lit bands (B brighter than A) + 'within limits' tag
        lit_a = band_rect(1.18, 0.22, C_TARGET, glow=0.25, stroke=2.0).move_to([blot.x_a, blot.y_targ, 0])
        lit_b = band_rect(1.18, 0.22, C_TARGET, glow=0.92, stroke=2.0).move_to([blot.x_b, blot.y_targ, 0])
        lim_lbl = T("within limits", 24, TEXT).next_to(est_lbl, DOWN, buff=0.25).align_to(est_lbl, LEFT)
        self.play(
            ReplacementTransform(blot.b_a, lit_a),
            ReplacementTransform(blot.b_b, lit_b),
            FadeIn(lim_lbl),
            run_time=1.0,
        )

        self.at("loading control")
        # Second strip slides in below with GREEN bands (B brighter than A)
        sep = DashedLine([blot.mem.get_left()[0] + 0.15, blot.y_ctrl + 0.48, 0],
                         [blot.mem.get_right()[0] - 0.15, blot.y_ctrl + 0.48, 0],
                         color=GREY, stroke_width=2, dash_length=0.12)
        c_a = band_rect(1.18, 0.20, C_CTRL, glow=0.22, stroke=2.0).move_to([blot.x_a, blot.y_ctrl, 0])
        c_b = band_rect(1.18, 0.20, C_CTRL, glow=0.68, stroke=2.0).move_to([blot.x_b, blot.y_ctrl, 0])
        lc_lbl = T("loading control", 25, C_CTRL, weight=BOLD).next_to(blot.mem, RIGHT, buff=0.22).shift(DOWN * 1.05)
        ctrl_all = VGroup(sep, c_a, c_b, lc_lbl)
        self.play(FadeIn(ctrl_all, shift=UP * 0.45), run_time=1.5)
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
        self.play(
            FadeOut(formula),
            Create(axis_ln),
            ReplacementTransform(eq_a, bar_a),
            ReplacementTransform(eq_b, bar_b),
            FadeIn(lbl_ba), FadeIn(lbl_bb),
            FadeIn(val_ba), FadeIn(val_bb),
            FadeIn(bar_lbl),
            run_time=0.75,
        )
        self.finish()


# =================================================================== s10_grad_controls
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # starts on College, hops on "what could still"
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Compact A/B blot on the left
        mem_l = RoundedRectangle(corner_radius=0.12, width=4.6, height=3.8,
                                 stroke_color=TEXT, stroke_width=2.5,
                                 fill_color="#182028", fill_opacity=0.92).move_to([-3.65, -0.45, 0])
        xa, xb, xm = -4.95, -3.65, -2.35
        y_t = -0.35
        lbl_a = T("A", 26, TEXT, weight=BOLD).next_to([xa, mem_l.get_top()[1], 0], UP, buff=0.14)
        lbl_b = T("B", 26, TEXT, weight=BOLD).next_to([xb, mem_l.get_top()[1], 0], UP, buff=0.14)
        b_a = band_rect(0.95, 0.20, C_TARGET, glow=0.22).move_to([xa, y_t, 0])
        b_b = band_rect(0.95, 0.20, C_TARGET, glow=0.86).move_to([xb, y_t, 0])
        self.add(mem_l, lbl_a, lbl_b, b_a, b_b)

        self.at("what could still")
        badge.hop_to(self, 3, run_time=0.6)

        self.at("Right size alone")
        # Neighboring GRAY band at exact same height with '?'
        mystery = band_rect(0.95, 0.20, C_OTHER, glow=0.0).move_to([xm, y_t, 0])
        q_m = T("?", 34, GOLD, weight=BOLD).next_to(mystery, UP, buff=0.16)
        self.play(FadeIn(mystery), FadeIn(q_m, scale=0.8), run_time=0.55)

        # Control lanes beside the blot
        self.at("A sample with the target")
        lane_kt = RoundedRectangle(corner_radius=0.12, width=2.2, height=3.8,
                                   stroke_color=TEXT, stroke_width=2.5,
                                   fill_color="#182028", fill_opacity=0.92).move_to([0.95, -0.45, 0])
        lbl_kt = T("Known target", 26, TEXT, weight=BOLD).next_to(lane_kt, UP, buff=0.14)
        kt_band = band_rect(1.35, 0.22, C_TARGET, glow=0.85).move_to([0.95, y_t, 0])
        self.play(FadeIn(lane_kt), FadeIn(lbl_kt), FadeIn(kt_band), run_time=0.6)

        self.at("if not, the test failed")
        fail_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.08, width=1.45, height=0.38,
                             stroke_color=C_FAIL, stroke_width=3.5), num_dashes=14
        ).move_to([0.95, y_t, 0])
        fail_lbl = T("test failed", 24, C_FAIL, weight=BOLD).next_to(fail_box, DOWN, buff=0.22)
        self.play(FadeOut(kt_band), Create(fail_box), FadeIn(fail_lbl), run_time=0.55)

        self.at("One lacking it")
        lane_nt = RoundedRectangle(corner_radius=0.12, width=2.2, height=3.8,
                                   stroke_color=TEXT, stroke_width=2.5,
                                   fill_color="#182028", fill_opacity=0.92).move_to([3.95, -0.45, 0])
        lbl_nt = T("No target", 26, TEXT, weight=BOLD).next_to(lane_nt, UP, buff=0.14)
        self.play(FadeIn(lane_nt), FadeIn(lbl_nt), run_time=0.5)

        self.at("a band warns of stray signal")
        stray = DashedVMobject(
            RoundedRectangle(corner_radius=0.08, width=1.45, height=0.26,
                             stroke_color=C_FAIL, stroke_width=3.5), num_dashes=14
        ).move_to([3.95, y_t, 0])
        stray_lbl = T("stray signal", 24, C_FAIL, weight=BOLD).next_to(stray, DOWN, buff=0.22)
        self.play(Create(stray), FadeIn(stray_lbl), run_time=0.55)

        self.at("no band may mean")
        # Return to Sample A: faint TEAL proteins inside, too dim to see
        faint_dots = VGroup(*[
            Dot([xa + dx, y_t + dy, 0], radius=0.06, color=C_TARGET).set_opacity(0.45)
            for dx, dy in [(-0.22, 0.03), (0.0, -0.02), (0.20, 0.02)]
        ])
        hi_a = SurroundingRectangle(faint_dots, color=C_TARGET, stroke_width=2.5, buff=0.18)
        hi_a.layout_ok = True
        too_faint = T("too faint to see", 24, C_TARGET, weight=BOLD).move_to([-3.65, -2.75, 0])
        ptr = Arrow(too_faint.get_top() + LEFT * 0.45 + UP * 0.06, hi_a.get_bottom() + DOWN * 0.06,
                    color=C_TARGET, stroke_width=2.5, buff=0, max_tip_length_to_length_ratio=0.18)
        self.play(
            FadeOut(b_a), FadeIn(faint_dots), Create(hi_a), Create(ptr), FadeIn(too_faint),
            run_time=0.7,
        )
        self.finish()


# =================================================================== s11_grad_linear
class S11GradLinear(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Computed soft-knee saturation curve: nearly exact linear up to ~0.48, flattens to 1.0
        y_max = 1.0
        lin_end = 0.50
        def sat_fn(x):
            x = max(0.0, float(x))
            s = x / 0.52  # linear slope through 0..0.5
            p = 5.5
            return y_max * s / ((1.0 + s ** p) ** (1.0 / p))

        P = Plot(box=(-4.6, 1.5, -2.15, 1.75), xr=(0, 1.5), yr=(0, 1.22),
                 xticks=(), yticks=(), xlabel="target amount", ylabel="brightness",
                 color=TEXT, size=24, label_size=26)
        # Neutral dashed outline marking the linear range
        p_bl = P.pt(0.0, 0.0)
        p_tr = P.pt(lin_end, sat_fn(lin_end) + 0.04)
        lin_rect = DashedVMobject(
            Rectangle(width=p_tr[0] - p_bl[0], height=p_tr[1] - p_bl[1],
                      stroke_color=GREY, stroke_width=2.5).move_to((p_bl + p_tr) / 2),
            num_dashes=26,
        )
        lin_lbl = T("linear range", 24, TEXT).move_to([lin_rect.get_center()[0], P.pt(0, 1.08)[1], 0])
        lin_lbl.layout_ok = True

        # RED ceiling labeled 'maxed out'
        ceil_ln = DashedLine(P.pt(0, y_max), P.pt(1.5, y_max), color=C_FAIL, stroke_width=3, dash_length=0.14)
        ceil_lbl = T("maxed out", 26, C_FAIL, weight=BOLD).next_to(P.pt(1.5, y_max), UP, buff=0.24).align_to(P.pt(1.5, y_max), RIGHT)

        curve = P.curve(sat_fn, x0=0.0, x1=1.5, color=TEXT, width=5, n=180)
        self.add(P, lin_rect, lin_lbl, ceil_ln, ceil_lbl, curve)

        # Two ValueTrackers for Sample A and Sample B amounts (always B = 2 * A)
        # Both dots use C_TARGET (teal = target protein) to obey the color key; labeled 'A' and 'B'
        x_a = ValueTracker(0.18)
        dot_a = P.dot(lambda: x_a.get_value(), lambda: sat_fn(x_a.get_value()), color=C_TARGET, ring=TEXT, radius=0.12)
        dot_b = P.dot(lambda: 2.0 * x_a.get_value(), lambda: sat_fn(2.0 * x_a.get_value()), color=C_TARGET, ring=TEXT, radius=0.12)
        dot_lbl_a = T("A", 22, TEXT, weight=BOLD)
        dot_lbl_b = T("B", 22, TEXT, weight=BOLD)
        dot_lbl_a.layout_ok = True
        dot_lbl_b.layout_ok = True
        dot_lbl_a.add_updater(lambda m: m.next_to(dot_a, DR, buff=0.06))
        dot_lbl_b.add_updater(lambda m: m.next_to(dot_b, DR, buff=0.06))

        # Live band icons beside plot driven directly from sat_fn()
        bx_a, bx_b = 3.4, 5.2
        lbl_ba = T("A", 28, TEXT, weight=BOLD).move_to([bx_a, 0.85, 0])
        lbl_bb = T("B", 28, TEXT, weight=BOLD).move_to([bx_b, 0.85, 0])
        band_frame_a = RoundedRectangle(corner_radius=0.12, width=1.45, height=1.8,
                                        stroke_color=TEXT, stroke_width=2.5,
                                        fill_color="#182028", fill_opacity=0.92).move_to([bx_a, -0.3, 0])
        band_frame_b = RoundedRectangle(corner_radius=0.12, width=1.45, height=1.8,
                                        stroke_color=TEXT, stroke_width=2.5,
                                        fill_color="#182028", fill_opacity=0.92).move_to([bx_b, -0.3, 0])

        def live_band(cx, xf):
            def mk():
                g_val = float(np.clip(sat_fn(xf()), 0.05, 1.0))
                return band_rect(1.0, 0.24, C_TARGET, glow=g_val, stroke=2.0).move_to([cx, -0.3, 0])
            return always_redraw(mk)

        lb_a = live_band(bx_a, lambda: x_a.get_value())
        lb_b = live_band(bx_b, lambda: 2.0 * x_a.get_value())

        self.at("double the protein")
        self.play(
            FadeIn(dot_a), FadeIn(dot_b),
            FadeIn(dot_lbl_a), FadeIn(dot_lbl_b),
            FadeIn(band_frame_a), FadeIn(band_frame_b),
            FadeIn(lbl_ba), FadeIn(lbl_bb),
            FadeIn(lb_a), FadeIn(lb_b),
            run_time=0.5,
        )

        self.at("Overloaded bands")
        # Both overloaded on the RED ceiling: A = 0.72, B = 1.44 -> both ~1.0 (equal bright bands)
        self.play(x_a.animate.set_value(0.72), run_time=3.0, rate_func=smooth)

        self.at("dilute samples")
        # Dilute by factor 3 -> A = 0.24, B = 0.48 (inside linear range, B ≈ 2× A)
        self.play(x_a.animate.set_value(0.24), run_time=2.2, rate_func=smooth)

        self.at("having the protein")
        # Halve once more -> A = 0.12, B = 0.24 (both halve brightness!)
        self.play(x_a.animate.set_value(0.12), run_time=1.8, rate_func=smooth)
        self.finish()


# =================================================================== s12_grad_enabled
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        ic = np.array([0.8, -0.2, 0.0])

        # 1) Duchenne muscular dystrophy: frame shown immediately so scene never starts blank
        f1 = RoundedRectangle(corner_radius=0.14, width=5.6, height=3.8,
                              stroke_color=TEXT, stroke_width=2.5,
                              fill_color="#182028", fill_opacity=0.92).move_to(ic)
        l_ctrl = T("Control", 26, TEXT, weight=BOLD).move_to(ic + np.array([-1.4, 2.25, 0]))
        l_dmd = T("Duchenne", 26, TEXT, weight=BOLD).move_to(ic + np.array([1.4, 2.25, 0]))
        b_ctrl = band_rect(1.4, 0.24, C_TARGET, glow=0.85).move_to(ic + LEFT * 1.4)
        missing_box = DashedVMobject(
            RoundedRectangle(corner_radius=0.08, width=1.4, height=0.28,
                             stroke_color=C_FAIL, stroke_width=3.0), num_dashes=14
        ).move_to(ic + RIGHT * 1.4)
        miss_lbl = T("undetectable", 22, C_FAIL, weight=BOLD).next_to(missing_box, DOWN, buff=0.20)
        sub1 = T("muscular dystrophy", 30, TEXT, weight=BOLD).next_to(f1, DOWN, buff=0.30)
        g1 = VGroup(f1, l_ctrl, l_dmd, b_ctrl, missing_box, miss_lbl, sub1)
        self.add(f1, l_ctrl, l_dmd)
        self.at("muscle protein")
        self.play(FadeIn(b_ctrl, scale=0.9), FadeIn(sub1, shift=UP * 0.15), run_time=0.6)
        self.at("undetectable")
        self.play(Create(missing_box), FadeIn(miss_lbl), run_time=0.85)

        # 2) All-or-none cell switches (MAP kinase lower inactive vs higher active — SAME brightness!)
        self.at("all or none")
        f2 = RoundedRectangle(corner_radius=0.14, width=5.6, height=3.8,
                              stroke_color=TEXT, stroke_width=2.5,
                              fill_color="#182028", fill_opacity=0.92).move_to(ic)
        xs = np.linspace(-2.0, 2.0, 5)
        states = [0, 0, 1, 0, 1]  # pure height/position shift, equal TEAL brightness
        g_hi = DashedLine([ic[0] - 2.55, ic[1] + 0.55, 0], [ic[0] + 2.55, ic[1] + 0.55, 0],
                          color=GREY, stroke_width=1.8, dash_length=0.12)
        g_lo = DashedLine([ic[0] - 2.55, ic[1] - 0.55, 0], [ic[0] + 2.55, ic[1] - 0.55, 0],
                          color=GREY, stroke_width=1.8, dash_length=0.12)
        lbl_hi = T("active", 22, TEXT, weight=BOLD).next_to(f2.get_right(), RIGHT, buff=0.22).set_y(ic[1] + 0.55)
        lbl_lo = T("inactive", 22, TEXT, weight=BOLD).next_to(f2.get_right(), RIGHT, buff=0.22).set_y(ic[1] - 0.55)
        lane_nums = VGroup(*[
            T(str(i + 1), 22, TEXT, weight=BOLD).move_to(ic + np.array([xx, 2.18, 0]))
            for i, xx in enumerate(xs)
        ])
        sw_bands = VGroup(*[
            band_rect(0.68, 0.22, C_TARGET, glow=0.0, stroke=2.0).move_to(
                ic + np.array([xx, 0.55 if st else -0.55, 0])
            )
            for xx, st in zip(xs, states)
        ])
        sub2 = T("cell switches", 30, TEXT, weight=BOLD).next_to(f2, DOWN, buff=0.30)
        g2 = VGroup(f2, g_hi, g_lo, lbl_hi, lbl_lo, lane_nums, sw_bands, sub2)
        self.play(FadeOut(g1), run_time=0.15)
        self.play(FadeIn(g2), run_time=0.35)

        # 3) Protein partners: bead carrying TEAL+GRAY pair -> blot detecting GRAY partner
        self.at("protein partners")
        bead = Circle(radius=0.95, stroke_color=TEXT, stroke_width=3,
                      fill_color="#253442", fill_opacity=0.92).move_to(ic + LEFT * 1.9)
        p_t = protein_blob(0.28, C_TARGET, aspect=1.15).move_to(bead.get_right() + LEFT * 0.05)
        p_g = protein_blob(0.28, C_OTHER, aspect=1.15).next_to(p_t, RIGHT, buff=0.04)
        arr = Arrow(p_g.get_right() + RIGHT * 0.16, ic + RIGHT * 1.15, color=TEXT, stroke_width=3.5, buff=0)
        lane_p = RoundedRectangle(corner_radius=0.12, width=1.65, height=3.2,
                                  stroke_color=TEXT, stroke_width=2.5,
                                  fill_color="#182028", fill_opacity=0.92).move_to(ic + RIGHT * 2.15)
        b_part = band_rect(1.1, 0.22, C_OTHER, glow=0.65).move_to(lane_p.get_center())
        sub3 = T("protein partners", 30, TEXT, weight=BOLD).next_to(VGroup(bead, lane_p), DOWN, buff=0.36)
        g3 = VGroup(bead, p_t, p_g, arr, lane_p, b_part, sub3)
        self.play(FadeOut(g2), run_time=0.15)
        self.play(FadeIn(g3), run_time=0.35)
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
        m_mid = band_rect(1.12, 0.22, C_TARGET, glow=0.88).move_to(mem_c)
        m_ab = y_antibody(scale=0.82, color=C_AB, stroke=3.5).move_to(mem_c + UP * 0.45)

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
            FadeIn(m_mid),
            run_time=0.55,
        )

        self.at("size")
        self.play(
            FadeIn(lad.fill(3, "Controls test identity and signal limits")),
            FadeIn(m_ab),
            run_time=0.6,
        )
        self.finish()


# =================================================================== s14_end
class S14End(EndCard):
    LINE = "A western blot sorts proteins by size so an antibody can spot your target."
