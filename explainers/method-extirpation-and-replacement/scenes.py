# COLOUR MAP (one colour per concept, kept across the whole film):
#   AMBER   (#FF9F1C)  Gland (hormone source); flashlight battery (analogy); fat cells (appetite icon)
#   CRIMSON (#D9455F)  Blood vessels and circulation loop (pale crimson #FF7B8E = neutral blood flow markers)
#   PURPLE  (#B066FF)  Hormone / chemical message droplets and hormone level trace
#   TEAL    (#3FB8C0)  Distant target tissue, growing cells, mass-gained bars, cell response trace
#   BLUE    (#4D9DE0)  Nerve paths and cut nerve stub (separate from circulation)
#   NEUTRAL (#9AA4B2)  Delivery reservoir, unnumbered clock face, flashlight casing, vehicle/solute/unknown dots
#   LIGHT   (#FFF5D6)  Warm white flashlight beam (used only in s02_g7_analogy)
#   GOLD    (#D4A843)  Level badge current rung and level name; question card highlight (shared house colour)
#
# ONE PICTURE OF THE WORLD:
#   A large horizontal schematic circulation loop (stadium-shaped CRIMSON hollow vessel) with an
#   AMBER gland on the left feeding PURPLE hormone droplets into circulating pale-crimson blood
#   markers, and a TEAL patch of distant tissue on the right that adds discrete rounded cells over
#   time as a function of hormone concentration reaching it.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
#   s00_g7_hook:            Blood markers and PURPLE droplets flow along the loop path; TEAL tissue adds cells cumulatively as droplets arrive.
#   s02_g7_analogy:         Flashlight battery slides out/in on the cues and drives beam opacity and bulb glow; circulation loop resumes cell addition at the end.
#   s03_hs_removal:         Hex hops to High school; gland detaches and slides out; hormone concentration decays exponentially (c(t)=exp(-t/tau)), thinning droplets and slowing cell-addition rate.
#   s04_hs_replacement:     Reservoir infuses PURPLE droplets into the loop (increasing concentration & cell rate); resets to alternate transplant site with cut BLUE nerve stub and new supply/drain vessels.
#   s05_hs_parabiosis:      Left loop (no gland) joins right loop (with gland) via bidirectional CRIMSON bridges; blood markers cross both ways and PURPLE droplets transfer into left loop while BLUE nerve paths stay separate.
#   s06_hs_uses:            Three quick dynamic icons pop in per clause: secreting AMBER gland, TEAL shoot tip with drifting PURPLE dots, reservoir with drawing PURPLE pulse trace.
#   s07_col_readout:        Hex hops to College; unnumbered clock hand sweeps 0->1 over a fixed interval while TEAL tissue adds cells and the mass-gained bar grows from the same tracker.
#   s08_col_predict:        Three matched conditions each reset tissue & clock and sweep the same interval: gland present (full bar), gland removed (decaying droplets, short bar), shared blood (neutral blood crossing, recovered bar); settles into PredictPause layout.
#   s10_col_answer:         Neutral-gray "?" substance crosses exchange bridge; BLUE nerve paths pulse briefly; switches to reservoir releasing PURPLE suspected hormone with empty outlined "?" bar.
#   s11_grad_surgery:       Hex hops to Graduate; surgery control loop with intact gland sweeps clock to normal height (plus dashed possible-failure short bar); swaps to hormone-free injection releasing clear neutral-gray droplets with short bar.
#   s12_grad_shared_control:Two gland-free loops clear existing droplets exponentially before bridging; clock sweeps same interval showing slow tissue growth and short bar (plus dashed possible-failure tall bar).
#   s13_grad_limits:        Mixed PURPLE + neutral-gray solutes cross bridges; clears to two aligned time traces driven by one tracker: steady hormone -> rise-and-wane desensitizing response, then spaced pulses -> recurring response.
#   s14_grad_enabled:       Three quick dynamic icons pop in per clause: vessel with flowing PURPLE droplets, AMBER fat cells releasing droplets, drawing PURPLE pulse trace.
#   s15_close:              Corner badge expands into full HopLadder filling rungs on single-word cues; compact loop slides gland out, swaps to reservoir with "?" bar, then joins partner loop with recovered bar.

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ colour map
AMBER = "#FF9F1C"
CRIMSON = "#D9455F"
BLOOD_COL = "#FF7B8E"
PURPLE = "#B066FF"
TISSUE_COL = TEAL
NERVE_COL = "#4D9DE0"
NEUTRAL = "#9AA4B2"
LIGHT_COL = "#FFF5D6"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ level badge
class LevelBadge(VGroup):
    """Corner mini HopLadder strictly inside x in [-6.3, -3.6], y in [1.7, 3.5]."""

    def __init__(self, level_index=0):
        super().__init__()
        self.level_index = level_index
        self.lx = -5.88
        self.half = 0.19
        self.y0 = 1.94
        self.spacing = 0.36

        top_y = self.rung_y(3)
        rails = VGroup(
            Line([self.lx - self.half, self.y0 - 0.14, 0], [self.lx - self.half, top_y + 0.30, 0],
                 color=TEXT, stroke_width=2.8),
            Line([self.lx + self.half, self.y0 - 0.14, 0], [self.lx + self.half, top_y + 0.30, 0],
                 color=TEXT, stroke_width=2.8),
        )
        rungs = VGroup(*[
            Line([self.lx - self.half, self.rung_y(i), 0], [self.lx + self.half, self.rung_y(i), 0],
                 color=TEXT, stroke_width=3.6)
            for i in range(4)
        ])
        for m in (*rails, *rungs):
            m.set_cap_style(CapStyleType.ROUND)
            m.layout_ok = True

        self.gold = Line(
            [self.lx - self.half * 0.85, self.rung_y(level_index), 0],
            [self.lx + self.half * 0.85, self.rung_y(level_index), 0],
            color=GOLD, stroke_width=4.0,
        ).set_cap_style(CapStyleType.ROUND)
        self.gold.layout_ok = True

        self.hex = hex_mascot(0.32)
        self.hex.move_to(self.stand(level_index))
        self.hex.layout_ok = True

        self.ladder = VGroup(rails, rungs, self.gold, self.hex)
        self.label = self._make_label(level_index)
        self.add(self.ladder, self.label)

    def rung_y(self, i):
        return self.y0 + i * self.spacing

    def stand(self, i):
        return np.array([self.lx, self.rung_y(i) + self.hex.height / 2 + 0.03, 0])

    def _make_label(self, idx):
        t = T(LEVEL_NAMES[idx], size=32, color=GOLD, weight=BOLD)
        if t.width > 1.88:
            t.scale(1.88 / t.width)
        t.move_to([-5.48, 2.52, 0], aligned_edge=LEFT)
        t.layout_ok = True
        return t

    def hop_to(self, scene, new_idx, run_time=0.6):
        up = new_idx > self.level_index
        self.level_index = new_idx
        new_lab = self._make_label(new_idx)
        old_lab = self.label
        self.label = new_lab
        scene.play(
            self.hex.animate(path_arc=(-0.9 if up else 0.9)).move_to(self.stand(new_idx)),
            self.gold.animate.move_to([self.lx, self.rung_y(new_idx), 0]),
            swap(old_lab, new_lab, run_time=run_time),
            run_time=run_time,
            rate_func=smooth,
        )
        scene.play(
            self.hex.animate.shift(DOWN * 0.04),
            rate_func=there_and_back,
            run_time=0.14,
        )


def level_badge(level_index):
    return LevelBadge(level_index)


# ------------------------------------------------------------------ reusable drawing helpers
def stadium_points(cx, cy, w, h, n=120):
    """Clockwise points along a horizontal stadium (rounded-rectangle) loop."""
    r = h / 2.0
    straight = max(w - h, 0.01)
    arc_len = PI * r
    total = 2 * straight + 2 * arc_len
    pts = []
    for k in range(n):
        s = (k / n) * total
        if s < straight:
            # Top edge: left -> right
            u = s / straight
            x = cx - straight / 2 + u * straight
            y = cy + r
        elif s < straight + arc_len:
            # Right semicircle: top -> bottom
            u = (s - straight) / arc_len
            ang = PI / 2 - u * PI
            x = cx + straight / 2 + r * np.cos(ang)
            y = cy + r * np.sin(ang)
        elif s < 2 * straight + arc_len:
            # Bottom edge: right -> left
            u = (s - straight - arc_len) / straight
            x = cx + straight / 2 - u * straight
            y = cy - r
        else:
            # Left semicircle: bottom -> top
            u = (s - 2 * straight - arc_len) / arc_len
            ang = -PI / 2 - u * PI
            x = cx - straight / 2 + r * np.cos(ang)
            y = cy + r * np.sin(ang)
        pts.append(np.array([x, y, 0.0]))
    return np.array(pts)


def sample_loop(pts, u):
    """Linearly interpolate a closed polyline at fractional position u in [0, 1)."""
    n = len(pts)
    f = (u % 1.0) * n
    i = int(f) % n
    j = (i + 1) % n
    a = f - int(f)
    return (1 - a) * pts[i] + a * pts[j]


def build_vessel_loop(cx, cy, w, h, stroke_outer=42, stroke_inner=28):
    """Hollow CRIMSON stadium loop with a dark interior channel for flowing blood."""
    pts = stadium_points(cx, cy, w, h, n=120)
    outer = Polygon(*pts, stroke_color=CRIMSON, stroke_width=stroke_outer, fill_color="#1A1118", fill_opacity=0.65)
    inner = Polygon(*pts, stroke_color="#2A121C", stroke_width=stroke_inner, fill_opacity=0.0)
    for m in (outer, inner):
        m.joint_type = LineJointType.ROUND
        m.layout_ok = True
    grp = VGroup(outer, inner)
    grp.pts = pts
    grp.cx, grp.cy, grp.w, grp.h = cx, cy, w, h
    return grp


def build_gland(scale=1.0, seed=1):
    """Organic multi-lobed AMBER gland."""
    rng = np.random.default_rng(seed)
    offsets = [
        (0.0, 0.0, 0.42),
        (-0.28, 0.24, 0.28),
        (-0.30, -0.22, 0.26),
        (0.26, 0.22, 0.24),
        (0.26, -0.22, 0.24),
    ]
    lobes = VGroup()
    for ox, oy, rad in offsets:
        c = Circle(radius=rad * scale, stroke_color="#FFD28A", stroke_width=2.2,
                   fill_color=AMBER, fill_opacity=0.92)
        c.move_to([(ox + rng.uniform(-0.02, 0.02)) * scale,
                   (oy + rng.uniform(-0.02, 0.02)) * scale, 0])
        c.layout_ok = True
        lobes.add(c)
    return lobes


def build_tissue_patch(center, max_cells=18, base_cells=6, cell_r=0.21, seed=7, mirror_x=False):
    """TEAL patch of discrete rounded cell shapes laid out deterministically around center."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    sgn = -1.0 if mirror_x else 1.0
    # Deterministic spiral-like positions so adding cells grows the patch organically
    offsets = []
    # Inner ring / base cells
    base_pos = [
        (0.0, 0.0), (0.0, 0.42), (0.0, -0.42),
        (0.36, 0.21), (0.36, -0.21), (0.38, 0.60),
    ]
    extra_pos = [
        (0.38, -0.60), (0.72, 0.0), (0.72, 0.42), (0.72, -0.42),
        (0.02, 0.82), (0.02, -0.82), (0.74, 0.82), (0.74, -0.82),
        (1.06, 0.22), (1.06, -0.22), (1.06, 0.64), (1.06, -0.64),
        (1.38, 0.0), (1.38, 0.42), (1.38, -0.42),
    ]
    for p in (base_pos + extra_pos)[:max_cells]:
        offsets.append((sgn * (p[0] + rng.uniform(-0.03, 0.03)), p[1] + rng.uniform(-0.03, 0.03)))

    cells = VGroup()
    for i, (ox, oy) in enumerate(offsets):
        r = cell_r * (cell_r / 0.21) ** 0.0 * rng.uniform(0.92, 1.08)
        cell = Circle(radius=r, stroke_color="#89E3E8", stroke_width=2.0,
                      fill_color=TISSUE_COL, fill_opacity=0.88)
        cell.move_to(c + np.array([ox * (cell_r / 0.21), oy * (cell_r / 0.21), 0]))
        cell.set_opacity(1.0 if i < base_cells else 0.0)
        cell.layout_ok = True
        cells.add(cell)

    cells.base_cells = base_cells
    cells.max_cells = max_cells

    def set_count(val):
        """Show base_cells..max_cells smoothly from a float count."""
        for i, cell in enumerate(cells):
            if i < base_cells:
                cell.set_fill(opacity=0.88)
                cell.set_stroke(opacity=1.0)
            else:
                frac = float(np.clip(val - i, 0.0, 1.0))
                if frac <= 0.01:
                    cell.set_fill(opacity=0.0)
                    cell.set_stroke(opacity=0.0)
                else:
                    cell.set_fill(opacity=0.88 * frac)
                    cell.set_stroke(opacity=1.0 * frac)
    cells.set_count = set_count
    cells.set_count(base_cells)
    return cells


def attach_cell_growth(cells, tracker):
    """Tie a tissue patch's visible cells directly to a ValueTracker."""
    def _upd(mob):
        mob.set_count(tracker.get_value())
    cells.add_updater(_upd)
    return cells


def build_blood_markers(loop, count=14, speed=0.14, seed=3, color=BLOOD_COL):
    """Flowing pale-crimson blood dashes inside a vessel loop."""
    markers = VGroup()
    pts = loop.pts
    for i in range(count):
        u0 = i / count
        d = Dot(radius=0.065, color=color, fill_opacity=0.82)
        d.u = u0
        d.move_to(sample_loop(pts, u0))
        d.layout_ok = True

        def _flow(mob, dt, pts=pts, sp=speed):
            mob.u = (mob.u + sp * dt) % 1.0
            mob.move_to(sample_loop(pts, mob.u))
        d.add_updater(_flow)
        markers.add(d)
    return markers


def build_hormone_droplets(loop, count=10, speed=0.14, conc_tracker=None, color=PURPLE, radius=0.095,
                           phase_offset=0.035, seed=11):
    """Hormone droplets moving clockwise inside the loop. When conc_tracker is given (0..1),
    droplets progressively disappear at staggered points outside the gland as conc drops."""
    rng = np.random.default_rng(seed)
    thresholds = rng.uniform(0.06, 0.94, size=count)
    # Sort so clearance is visually smooth across the vessel
    droplets = VGroup()
    pts = loop.pts
    for i in range(count):
        u0 = (i / count + phase_offset) % 1.0
        d = Dot(radius=radius, color=color, fill_opacity=0.95)
        d.u = u0
        d.thresh = thresholds[i]
        d.move_to(sample_loop(pts, u0))
        d.layout_ok = True

        def _flow(mob, dt, pts=pts, sp=speed, tr=conc_tracker):
            mob.u = (mob.u + sp * dt) % 1.0
            mob.move_to(sample_loop(pts, mob.u))
            if tr is not None:
                c = tr.get_value()
                vis = float(np.clip((c - mob.thresh * 0.85) / 0.18, 0.0, 1.0))
                mob.set_fill(opacity=0.95 * vis)
                mob.set_stroke(opacity=0.95 * vis)
        d.add_updater(_flow)
        droplets.add(d)
    return droplets


def build_reservoir(scale=1.0):
    """Simple neutral-gray delivery reservoir (syringe/pump cylinder with tip)."""
    body = RoundedRectangle(corner_radius=0.12 * scale, width=0.68 * scale, height=1.18 * scale,
                            stroke_color=TEXT, stroke_width=2.5, fill_color=NEUTRAL, fill_opacity=0.35)
    plunger = Rectangle(width=0.52 * scale, height=0.18 * scale, stroke_color=TEXT, stroke_width=2.0,
                        fill_color=NEUTRAL, fill_opacity=0.75).move_to(body.get_top() + DOWN * 0.25 * scale)
    rod = Line(plunger.get_top(), plunger.get_top() + UP * 0.35 * scale, color=TEXT, stroke_width=3.5)
    handle = Line(rod.get_end() + LEFT * 0.22 * scale, rod.get_end() + RIGHT * 0.22 * scale,
                  color=TEXT, stroke_width=4.0)
    tip = Line(body.get_bottom(), body.get_bottom() + DOWN * 0.42 * scale, color=NEUTRAL, stroke_width=5.0)
    g = VGroup(body, plunger, rod, handle, tip)
    for m in g:
        m.layout_ok = True
    return g


def build_clock(progress_tracker, center=(0, 0, 0), radius=0.46):
    """Unnumbered neutral-gray clock face with a sweeping hand tied to progress_tracker (0..1)."""
    c = np.array(center, dtype=float)
    face = Circle(radius=radius, stroke_color=NEUTRAL, stroke_width=3.5, fill_color="#1D222B", fill_opacity=0.95).move_to(c)
    ticks = VGroup(*[
        Line(c + (radius - 0.11) * np.array([np.cos(a), np.sin(a), 0]),
             c + (radius - 0.03) * np.array([np.cos(a), np.sin(a), 0]),
             color=NEUTRAL, stroke_width=2.5)
        for a in np.linspace(0, TAU, 12, endpoint=False)
    ])
    hand = always_redraw(lambda: Line(
        c,
        c + (radius - 0.14) * np.array([
            np.cos(PI / 2 - TAU * float(np.clip(progress_tracker.get_value(), 0.0, 1.0))),
            np.sin(PI / 2 - TAU * float(np.clip(progress_tracker.get_value(), 0.0, 1.0))),
            0,
        ]),
        color=TEXT, stroke_width=4.0,
    ).set_cap_style(CapStyleType.ROUND))
    pivot = Dot(c, radius=0.045, color=GOLD)
    for m in (face, ticks, pivot):
        m.layout_ok = True
    return VGroup(face, ticks, hand, pivot)


def build_exchange_bridges(left_x, right_x, cy, y_offsets=(0.45, -0.45)):
    """Two CRIMSON connecting vessels joining a pair of circulation loops."""
    bridges = VGroup()
    for dy in y_offsets:
        outer = Line([left_x, cy + dy, 0], [right_x, cy + dy, 0], stroke_color=CRIMSON, stroke_width=24)
        inner = Line([left_x, cy + dy, 0], [right_x, cy + dy, 0], stroke_color="#1D1218", stroke_width=14)
        outer.layout_ok = True
        inner.layout_ok = True
        bridges.add(outer, inner)
    return bridges


def build_bridge_flow(left_x, right_x, cy, y_offsets=(0.45, -0.45), color=BLOOD_COL, radius=0.06,
                      count=4, speed=0.65, bidirectional=True, show_q=False):
    """Dots traveling between loops along the exchange bridges."""
    grp = VGroup()
    for row_idx, dy in enumerate(y_offsets):
        direction = 1 if (not bidirectional or row_idx == 0) else -1
        for k in range(count):
            u0 = k / count
            if show_q:
                dot = Circle(radius=0.14, stroke_color=TEXT, stroke_width=2.0, fill_color=NEUTRAL, fill_opacity=0.92)
                qm = T("?", size=22, color=TEXT, weight=BOLD).move_to(dot)
                m = VGroup(dot, qm)
            else:
                m = Dot(radius=radius, color=color, fill_opacity=0.95)
            m.u = u0
            m.layout_ok = True
            span = right_x - left_x

            def _move(mob, dt, lx=left_x, sp=span, d=direction, y=cy + dy, v=speed):
                mob.u = (mob.u + v * dt) % 1.0
                x = lx + (mob.u if d > 0 else 1.0 - mob.u) * sp
                mob.move_to([x, y, 0])
            m.move_to([left_x + (u0 if direction > 0 else 1.0 - u0) * span, cy + dy, 0])
            m.add_updater(_move)
            grp.add(m)
    return grp


def build_nerve_path(center, w, h, color=NERVE_COL, cut=False):
    """Thin BLUE schematic nerve path contained inside a loop diagram, separate from the vessel."""
    cx, cy = center
    pts = [
        [cx - w * 0.30, cy + h * 0.25, 0],
        [cx - w * 0.12, cy + h * 0.10, 0],
        [cx + w * 0.08, cy + h * 0.16, 0],
        [cx + w * 0.28, cy - h * 0.04, 0],
        [cx + w * 0.14, cy - h * 0.24, 0],
    ]
    path = VMobject(stroke_color=color, stroke_width=4.0)
    path.set_points_smoothly(pts)
    node = Dot(pts[0], radius=0.075, color=color)
    branch = Line(pts[1], [cx - w * 0.18, cy - h * 0.22, 0], stroke_color=color, stroke_width=3.2)
    g = VGroup(path, branch, node)
    for m in g:
        m.layout_ok = True
    return g


def build_bar(x_left, y_center, max_w, height, val_tracker, color=TISSUE_COL, dashed=False):
    """Horizontal TEAL bar driven directly by val_tracker (0..1 of max_w)."""
    def _mk():
        frac = float(np.clip(val_tracker.get_value(), 0.015, 1.0))
        w = max_w * frac
        r = Rectangle(
            width=w, height=height,
            stroke_color=color,
            stroke_width=3.0 if dashed else 2.2,
            fill_color=color,
            fill_opacity=0.0 if dashed else 0.85,
        )
        r.move_to([x_left + w / 2, y_center, 0])
        if dashed:
            r = DashedVMobject(r, num_dashes=max(10, int(w * 9)))
        r.layout_ok = True
        return r
    return always_redraw(_mk)


def build_flashlight(center=(3.2, -0.1, 0), scale=1.0):
    """Schematic flashlight cutaway: gray casing, AMBER battery slot, warm WHITE beam."""
    cx, cy = center[0], center[1]
    casing = RoundedRectangle(corner_radius=0.14 * scale, width=2.9 * scale, height=1.18 * scale,
                              stroke_color=TEXT, stroke_width=3.0, fill_color=NEUTRAL, fill_opacity=0.22)
    casing.move_to([cx, cy, 0])
    head = Polygon(
        [cx + 1.42 * scale, cy + 0.58 * scale, 0],
        [cx + 2.02 * scale, cy + 0.90 * scale, 0],
        [cx + 2.02 * scale, cy - 0.90 * scale, 0],
        [cx + 1.42 * scale, cy - 0.58 * scale, 0],
        stroke_color=TEXT, stroke_width=3.0, fill_color=NEUTRAL, fill_opacity=0.30,
    )
    bulb = Circle(radius=0.24 * scale, stroke_color=TEXT, stroke_width=2.0,
                  fill_color=LIGHT_COL, fill_opacity=0.95).move_to([cx + 1.88 * scale, cy, 0])
    beam = Polygon(
        [cx + 2.05 * scale, cy + 0.82 * scale, 0],
        [cx + 3.15 * scale, cy + 1.38 * scale, 0],
        [cx + 3.15 * scale, cy - 1.38 * scale, 0],
        [cx + 2.05 * scale, cy - 0.82 * scale, 0],
        stroke_width=0, fill_color=LIGHT_COL, fill_opacity=0.36,
    )
    # Compartment dashed outline
    slot = DashedVMobject(
        RoundedRectangle(corner_radius=0.08 * scale, width=1.65 * scale, height=0.72 * scale,
                         stroke_color=NEUTRAL, stroke_width=2.2).move_to([cx - 0.15 * scale, cy, 0]),
        num_dashes=20,
    )
    # Wire lines connecting compartment to bulb
    wire_top = Line([cx + 0.68 * scale, cy + 0.22 * scale, 0], [cx + 1.66 * scale, cy + 0.14 * scale, 0],
                    stroke_color=GOLD, stroke_width=3.0)
    wire_bot = Line([cx + 0.68 * scale, cy - 0.22 * scale, 0], [cx + 1.66 * scale, cy - 0.14 * scale, 0],
                    stroke_color=GOLD, stroke_width=3.0)

    def make_battery():
        body = RoundedRectangle(corner_radius=0.08 * scale, width=1.45 * scale, height=0.60 * scale,
                                stroke_color="#FFD28A", stroke_width=2.5, fill_color=AMBER, fill_opacity=0.94)
        cap = Rectangle(width=0.14 * scale, height=0.28 * scale, stroke_color="#FFD28A", stroke_width=2.0,
                        fill_color="#FFD28A", fill_opacity=0.95).next_to(body, RIGHT, buff=0.0)
        b = VGroup(body, cap).move_to([cx - 0.15 * scale, cy, 0])
        b.layout_ok = True
        return b

    battery = make_battery()
    for m in (casing, head, bulb, beam, slot, wire_top, wire_bot):
        m.layout_ok = True
    grp = VGroup(beam, casing, head, slot, wire_top, wire_bot, bulb, battery)
    grp.beam, grp.bulb, grp.battery = beam, bulb, battery
    grp.slot_center = np.array([cx - 0.15 * scale, cy, 0])
    grp.make_battery = make_battery
    return grp


# ------------------------------------------------------------------ world builder (reused across scenes)
def build_single_world(cx=0.1, cy=-0.35, w=5.6, h=2.55, conc_tracker=None, cell_tracker=None,
                       with_gland=True, gland_scale=0.95, cell_r=0.21, tissue_gap=0.65, seed=1):
    """Standard single circulation loop with optional AMBER gland, blood flow, PURPLE droplets, TEAL tissue."""
    loop = build_vessel_loop(cx, cy, w, h)
    stub_x_l = cx - w / 2 - 0.55
    stub_x_r = cx - w / 2
    stub = Line([stub_x_l, cy, 0], [stub_x_r, cy, 0], stroke_color=CRIMSON, stroke_width=16)
    stub_in = Line([stub_x_l, cy, 0], [stub_x_r, cy, 0], stroke_color="#2A121C", stroke_width=8)
    stub.layout_ok = True
    stub_in.layout_ok = True

    gland = build_gland(scale=gland_scale, seed=seed).move_to([stub_x_l - 0.35 * gland_scale, cy, 0])
    blood = build_blood_markers(loop, count=14, speed=0.13, seed=seed)
    droplets = build_hormone_droplets(loop, count=10, speed=0.13, conc_tracker=conc_tracker, seed=seed + 10)
    tissue = build_tissue_patch([cx + w / 2 + tissue_gap, cy, 0], max_cells=18, base_cells=6, cell_r=cell_r, seed=seed + 5)
    if cell_tracker is not None:
        attach_cell_growth(tissue, cell_tracker)

    world = VGroup(stub, stub_in, loop, blood, droplets, tissue)
    if with_gland:
        world.add(gland)
    world.loop = loop
    world.stub = VGroup(stub, stub_in)
    world.gland = gland
    world.blood = blood
    world.droplets = droplets
    world.tissue = tissue
    return world


# ------------------------------------------------------------------ shared predict layout builder (s08 & s09)
def build_predict_summary(include_tag=True):
    """Compact shared-blood diagram on the left beside a large three-bar common-scale Mass gained chart."""
    # Compact shared-blood diagram (left, well clear of bar labels, with TEAL target tissue on left loop)
    l_loop = build_vessel_loop(-4.35, -0.35, 1.82, 1.28, stroke_outer=22, stroke_inner=13)
    r_loop = build_vessel_loop(-2.05, -0.35, 1.82, 1.28, stroke_outer=22, stroke_inner=13)
    bridges = build_exchange_bridges(-3.44, -2.96, -0.35, y_offsets=(0.24, -0.24))
    b_l = build_blood_markers(l_loop, count=7, speed=0.15, color=BLOOD_COL)
    b_r = build_blood_markers(r_loop, count=7, speed=0.15, color=BLOOD_COL)
    bf = build_bridge_flow(-3.44, -2.96, -0.35, y_offsets=(0.24, -0.24), color=BLOOD_COL, radius=0.044, count=2, speed=0.8)
    tissue = build_tissue_patch([-5.52, -0.35, 0], max_cells=12, base_cells=5, cell_r=0.13, seed=22, mirror_x=True)
    tissue.set_count(11.0)
    gland = build_gland(scale=0.45, seed=21).move_to([-0.74, -0.35, 0])
    stub = Line([-1.14, -0.35, 0], [-0.88, -0.35, 0], stroke_color=CRIMSON, stroke_width=10)
    stub.layout_ok = True
    diag_lbl = T("shared blood", size=24, color=TEXT).move_to([-3.20, 0.72, 0])
    diag_sub = T("no nerve bridge", size=22, color=NERVE_COL).move_to([-3.20, -1.42, 0])
    n_l = build_nerve_path((-4.35, -0.35), 1.18, 0.78)
    n_r = build_nerve_path((-2.05, -0.35), 1.18, 0.78)
    diag = VGroup(bridges, l_loop, r_loop, tissue, stub, gland, n_l, n_r, b_l, b_r, bf, diag_lbl, diag_sub)

    # Three-bar common-scale chart (right, axis clear of gland at -0.74)
    axis_x = 3.05
    chart_title = T("Mass gained", size=30, color=TEXT, weight=BOLD).move_to([4.50, 1.42, 0])
    chart_sub = T("Same start and time", size=22, color=TEXT).move_to([4.50, 0.98, 0])
    y_rows = [0.22, -0.58, -1.38]
    labels = ["gland present", "gland removed", "shared blood"]
    widths = [2.95, 0.88, 2.66]

    axis = Line([axis_x, 0.65, 0], [axis_x, -1.80, 0], color=TEXT, stroke_width=3.0)
    axis.layout_ok = True
    bars = VGroup()
    bar_labels = VGroup()
    for y, txt, w in zip(y_rows, labels, widths):
        r = Rectangle(width=w, height=0.46, stroke_color=TISSUE_COL, stroke_width=2.2,
                      fill_color=TISSUE_COL, fill_opacity=0.88)
        r.move_to([axis_x + w / 2, y, 0])
        r.layout_ok = True
        lbl = T(txt, size=24, color=TEXT).move_to([axis_x - 0.16, y, 0], aligned_edge=RIGHT)
        bars.add(r)
        bar_labels.add(lbl)
    chart_grp = VGroup(chart_title, chart_sub, axis, bars, bar_labels)

    if include_tag:
        return VGroup(diag, chart_grp, scope_tag("schematic"))
    return VGroup(diag, chart_grp)


# ================================================================== SCENES

class S00G7Hook(SpokenScene):
    def construct(self):
        conc = ValueTracker(0.95)
        cells = ValueTracker(6.0)
        world = build_single_world(cx=0.0, cy=-0.10, w=5.8, h=2.75, conc_tracker=conc, cell_tracker=cells,
                                   with_gland=True, gland_scale=1.05, seed=1)
        tag = scope_tag("schematic")
        qmark = T("?", size=64, color=GOLD, weight=BOLD).move_to([0.0, 1.85, 0])

        self.add(tag)
        self.play(Create(world.loop), FadeIn(world.stub), FadeIn(world.gland), run_time=0.8)
        self.add(world.blood, world.droplets, world.tissue)
        self.play(FadeIn(world.tissue), run_time=0.4)

        self.at("distant cells grow")
        self.play(cells.animate.set_value(13.0), run_time=2.4, rate_func=linear)

        self.at("which chemical message")
        self.play(FadeIn(qmark, scale=1.25), run_time=0.5)
        self.play(cells.animate.set_value(16.0), run_time=2.0, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Extirpation, Replacement and Parabiosis"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        conc = ValueTracker(0.95)
        cells = ValueTracker(7.0)
        world = build_single_world(cx=-2.55, cy=-0.35, w=3.5, h=1.95, conc_tracker=conc, cell_tracker=cells,
                                   with_gland=True, gland_scale=0.72, cell_r=0.17, tissue_gap=0.48, seed=2)
        fl = build_flashlight(center=(3.15, -0.35, 0), scale=0.78)
        fl_label = T("flashlight", size=28, color=TEXT).move_to([3.15, 1.05, 0])
        bat_lbl = T("battery", size=24, color=AMBER).next_to(fl.battery, DOWN, buff=0.55)

        self.add(badge, tag, world)
        self.play(cells.animate.set_value(9.0), run_time=1.8, rate_func=linear)

        self.at("think of removing")
        self.play(FadeIn(fl), FadeIn(fl_label), run_time=0.7)
        self.play(FadeIn(bat_lbl), run_time=0.3)

        self.at("flashlight's battery")
        self.play(
            fl.battery.animate.shift(DOWN * 1.40),
            fl.beam.animate.set_fill(opacity=0.0),
            fl.bulb.animate.set_fill(color=NEUTRAL, opacity=0.35),
            FadeOut(bat_lbl),
            run_time=0.9,
        )

        self.at("fresh one in")
        old_bat = fl.battery
        fresh = fl.make_battery().shift(DOWN * 1.40)
        fresh_lbl = T("fresh battery", size=24, color=AMBER).next_to(fresh, DOWN, buff=0.22)
        self.play(FadeOut(old_bat), FadeIn(fresh), FadeIn(fresh_lbl), run_time=0.55)
        fl.remove(old_bat)
        fl.add(fresh)
        fl.battery = fresh
        self.play(fl.battery.animate.move_to(fl.slot_center), FadeOut(fresh_lbl), run_time=0.75)

        self.at("light returns")
        self.play(
            fl.beam.animate.set_fill(opacity=0.40),
            fl.bulb.animate.set_fill(color=LIGHT_COL, opacity=0.95),
            run_time=0.55,
        )
        self.play(cells.animate.set_value(11.5), run_time=1.5, rate_func=linear)

        self.at("scientists can test")
        self.play(FadeOut(fl), FadeOut(fl_label), run_time=0.6)
        self.play(cells.animate.set_value(15.5), run_time=2.2, rate_func=linear)
        self.finish()


class S03HsRemoval(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        conc = ValueTracker(0.98)
        cells = ValueTracker(6.5)
        world = build_single_world(cx=0.1, cy=-0.35, w=5.6, h=2.55, conc_tracker=conc, cell_tracker=cells,
                                   with_gland=True, gland_scale=0.95, seed=3)

        gland_lbl = T("gland", size=28, color=AMBER).next_to(world.gland, UP, buff=0.28)
        horm_lbl = T("hormones", size=28, color=PURPLE).move_to([0.1, 1.35, 0])
        tissue_lbl = T("distant cells", size=28, color=TISSUE_COL).next_to(world.tissue, UP, buff=0.30)
        ext_lbl = T("extirpation", size=34, color=AMBER, weight=BOLD).move_to([0.1, 2.25, 0])
        slow_lbl = T("growth may slow", size=28, color=TISSUE_COL).move_to([0.1, -2.55, 0])

        self.add(badge, tag, world)
        self.at("a gland is")
        badge.hop_to(self, 1, run_time=0.6)
        self.play(FadeIn(gland_lbl), run_time=0.45)

        self.at("hormones are")
        self.play(FadeIn(horm_lbl), cells.animate.set_value(9.5), run_time=1.4, rate_func=linear)

        self.at("distant cells")
        self.play(FadeIn(tissue_lbl), cells.animate.set_value(12.0), run_time=1.2, rate_func=linear)

        self.at("removing the gland")
        self.play(
            world.gland.animate.shift(LEFT * 3.8),
            FadeOut(gland_lbl),
            run_time=1.1,
            rate_func=smooth,
        )
        self.remove(world.gland)

        self.at("this is extirpation")
        self.play(FadeIn(ext_lbl, scale=1.1), run_time=0.45)

        self.at("clears those hormones")
        # Exponential decay of hormone concentration: c(t) = exp(-t / tau)
        self.play(
            conc.animate.set_value(0.14),
            cells.animate.set_value(13.6),
            run_time=2.4,
            rate_func=lambda t: 1.0 - np.exp(-3.2 * t),
        )

        self.at("growth may slow")
        self.play(
            FadeIn(slow_lbl),
            conc.animate.set_value(0.06),
            cells.animate.set_value(14.1),
            run_time=1.4,
            rate_func=linear,
        )
        self.finish()


class S04HsReplacement(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        conc = ValueTracker(0.05)
        cells = ValueTracker(7.0)
        world = build_single_world(cx=0.1, cy=-0.40, w=5.6, h=2.50, conc_tracker=conc, cell_tracker=cells,
                                   with_gland=False, gland_scale=0.90, seed=4)
        res = build_reservoir(scale=0.85).move_to([0.1, 1.85, 0])
        res_lbl = T("replacement", size=32, color=PURPLE, weight=BOLD).move_to([2.45, 2.15, 0])
        res_pipe = Line([0.1, 1.05, 0], [0.1, 0.85, 0], stroke_color=NEUTRAL, stroke_width=6.0)
        res_pipe.layout_ok = True

        self.add(badge, tag, world)
        self.at("giving back")
        self.play(FadeIn(res), FadeIn(res_pipe), run_time=0.6)
        self.play(conc.animate.set_value(0.95), cells.animate.set_value(10.0), run_time=2.0, rate_func=linear)

        self.at("this is replacement")
        self.play(FadeIn(res_lbl), cells.animate.set_value(11.5), run_time=1.0, rate_func=linear)

        # Reset for second, alternative experiment: transplanted gland elsewhere
        self.at("a gland transplanted")
        self.play(FadeOut(res), FadeOut(res_pipe), FadeOut(res_lbl), run_time=0.45)
        conc.set_value(0.05)
        cells.set_value(7.0)

        # Old site cut blue nerve stub on the left
        nerve_stub = VMobject(stroke_color=NERVE_COL, stroke_width=4.5)
        nerve_stub.set_points_smoothly([[-3.75, -0.40, 0], [-3.40, -0.25, 0], [-3.12, -0.42, 0]])
        nerve_stub.layout_ok = True
        cut_mark = Line([-3.16, -0.26, 0], [-3.08, -0.58, 0], stroke_color=RED, stroke_width=4.0)
        cut_mark.layout_ok = True
        nerve_lbl = T("cut nerve stub", size=24, color=NERVE_COL).move_to([-4.35, 0.35, 0])

        # Transplanted gland at top-left/bottom-center of loop with supply and drain vessels
        tx_gland = build_gland(scale=0.82, seed=40).move_to([-0.2, -2.55, 0])
        supply = Line([-0.55, -1.65, 0], [-0.55, -2.25, 0], stroke_color=CRIMSON, stroke_width=10)
        drain = Line([0.15, -2.25, 0], [0.15, -1.65, 0], stroke_color=CRIMSON, stroke_width=10)
        supply.layout_ok = True
        drain.layout_ok = True
        tx_lbl = T("transplanted gland", size=24, color=AMBER).next_to(tx_gland, RIGHT, buff=0.25)

        self.play(
            FadeIn(tx_gland), Create(supply), Create(drain), FadeIn(tx_lbl),
            run_time=0.9,
        )
        self.play(conc.animate.set_value(0.95), run_time=1.4, rate_func=linear)

        self.at("without its original nerves")
        self.play(Create(nerve_stub), Create(cut_mark), FadeIn(nerve_lbl), run_time=0.8)

        self.at("if growth returns")
        ret_lbl = T("growth returns without old nerves", size=26, color=TISSUE_COL).move_to([0.4, 2.25, 0])
        self.play(FadeIn(ret_lbl), cells.animate.set_value(13.5), run_time=1.8, rate_func=linear)
        self.finish()


class S05HsParabiosis(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        c_l = ValueTracker(0.05)
        c_r = ValueTracker(0.96)
        cells_l = ValueTracker(6.5)

        l_loop = build_vessel_loop(-2.95, -0.45, 3.25, 2.15, stroke_outer=26, stroke_inner=16)
        r_loop = build_vessel_loop(2.75, -0.45, 3.25, 2.15, stroke_outer=26, stroke_inner=16)
        l_blood = build_blood_markers(l_loop, count=10, speed=0.14)
        r_blood = build_blood_markers(r_loop, count=10, speed=0.14)
        l_drop = build_hormone_droplets(l_loop, count=8, speed=0.14, conc_tracker=c_l, seed=51)
        r_drop = build_hormone_droplets(r_loop, count=8, speed=0.14, conc_tracker=c_r, seed=52)

        l_tissue = build_tissue_patch([-5.15, -0.45, 0], max_cells=12, base_cells=5, cell_r=0.17, seed=53, mirror_x=True)
        attach_cell_growth(l_tissue, cells_l)
        r_gland = build_gland(scale=0.78, seed=54).move_to([5.05, -0.45, 0])
        r_stub = Line([4.35, -0.45, 0], [4.75, -0.45, 0], stroke_color=CRIMSON, stroke_width=14)
        r_stub.layout_ok = True

        n_l = build_nerve_path((-2.95, -0.45), 2.1, 1.35)
        n_r = build_nerve_path((2.75, -0.45), 2.1, 1.35)

        bridges = build_exchange_bridges(-1.32, 1.12, -0.45, y_offsets=(0.45, -0.45))
        b_flow = build_bridge_flow(-1.32, 1.12, -0.45, y_offsets=(0.45, -0.45), color=BLOOD_COL, count=3, speed=0.75)
        h_flow = build_bridge_flow(-1.32, 1.12, -0.45, y_offsets=(-0.45,), color=PURPLE, radius=0.085,
                                   count=2, speed=0.62, bidirectional=False)

        self.add(badge, tag, l_loop, l_blood, l_drop, l_tissue, n_l)
        self.at("join the circulations")
        self.play(
            FadeIn(r_loop), FadeIn(r_stub), FadeIn(r_gland), FadeIn(n_r),
            run_time=0.8,
        )
        self.add(r_blood, r_drop)
        self.play(Create(bridges), run_time=0.7)
        self.add(b_flow)

        self.at("parabiosis")
        p_lbl = T("parabiosis", size=34, color=CRIMSON, weight=BOLD).move_to([-0.1, 1.65, 0])
        self.play(FadeIn(p_lbl), run_time=0.45)

        self.at("blood passes between")
        self.add(h_flow)
        self.play(c_l.animate.set_value(0.75), cells_l.animate.set_value(10.5), run_time=1.8, rate_func=linear)

        self.at("nervous systems stay separate")
        sep_lbl = T("separate nervous systems", size=26, color=NERVE_COL).move_to([-0.1, -2.55, 0])
        self.play(
            n_l.animate.set_stroke(width=6.5),
            n_r.animate.set_stroke(width=6.5),
            FadeIn(sep_lbl),
            run_time=0.75,
        )
        self.play(cells_l.animate.set_value(11.5), run_time=0.8, rate_func=linear)
        self.finish()


class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Icon 1: Physiologist (AMBER gland with short CRIMSON vessel)
        g1_gland = build_gland(scale=0.68, seed=61).move_to([-4.2, 0.0, 0])
        g1_v = Line([-3.65, 0.0, 0], [-2.55, 0.0, 0], stroke_color=CRIMSON, stroke_width=14)
        g1_v.layout_ok = True
        g1_dots = VGroup(*[Dot(radius=0.08, color=PURPLE).move_to([-3.55 + i * 0.35, 0.0, 0]) for i in range(3)])
        for i, d in enumerate(g1_dots):
            d.u = i / 3.0
            d.layout_ok = True
            d.add_updater(lambda m, dt: (setattr(m, "u", (m.u + 0.6 * dt) % 1.0), m.move_to([-3.55 + m.u * 0.95, 0.0, 0])))
        l1 = T("physiologist", size=28, color=AMBER, weight=BOLD).move_to([-3.6, -1.35, 0])
        ic1 = VGroup(g1_v, g1_gland, g1_dots, l1)

        # Icon 2: Plant biologist (TEAL shoot tip with PURPLE signal dots)
        stem = Line([0.0, -0.75, 0], [0.0, 0.65, 0], stroke_color=TISSUE_COL, stroke_width=10)
        tip = Polygon([-0.32, 0.45, 0], [0.0, 1.02, 0], [0.32, 0.45, 0],
                      stroke_color="#89E3E8", stroke_width=2.5, fill_color=TISSUE_COL, fill_opacity=0.9)
        leaf_l = Ellipse(width=0.65, height=0.28, stroke_color="#89E3E8", stroke_width=2.0,
                         fill_color=TISSUE_COL, fill_opacity=0.8).rotate(0.55).move_to([-0.38, -0.05, 0])
        leaf_r = Ellipse(width=0.65, height=0.28, stroke_color="#89E3E8", stroke_width=2.0,
                         fill_color=TISSUE_COL, fill_opacity=0.8).rotate(-0.55).move_to([0.38, -0.22, 0])
        for m in (stem, tip, leaf_l, leaf_r):
            m.layout_ok = True
        p_dots = VGroup(*[Dot(radius=0.075, color=PURPLE).move_to([0.0, 0.55 - i * 0.4, 0]) for i in range(3)])
        for i, d in enumerate(p_dots):
            d.u = i / 3.0
            d.layout_ok = True
            d.add_updater(lambda m, dt: (setattr(m, "u", (m.u + 0.55 * dt) % 1.0), m.move_to([0.0, 0.65 - m.u * 1.25, 0])))
        l2 = T("plant biologist", size=28, color=TISSUE_COL, weight=BOLD).move_to([0.0, -1.35, 0])
        ic2 = VGroup(stem, tip, leaf_l, leaf_r, p_dots, l2)

        # Icon 3: Drug researcher (neutral-gray delivery reservoir with PURPLE pulse trace)
        r3 = build_reservoir(scale=0.62).move_to([3.0, 0.12, 0])
        trace_t = ValueTracker(0.0)
        trace_pts = lambda u: np.array([
            3.55 + u * 1.85,
            -0.25 + 0.72 * (1.0 if 0.18 < ((u * 3.0) % 1.0) < 0.44 else 0.0),
            0.0,
        ])
        trace = always_redraw(lambda: VMobject(stroke_color=PURPLE, stroke_width=4.0).set_points_as_corners(
            [trace_pts(s) for s in np.linspace(0.0, max(0.02, trace_t.get_value()), 60)]
        ))
        l3 = T("drug researcher", size=28, color=PURPLE, weight=BOLD).move_to([4.0, -1.35, 0])
        ic3 = VGroup(r3, trace, l3)

        self.at("physiologists")
        self.play(FadeIn(ic1, shift=UP * 0.2), run_time=0.45)

        self.at("plant biologists")
        self.play(FadeIn(ic2, shift=UP * 0.2), run_time=0.45)

        self.at("drug researchers")
        self.play(FadeIn(ic3, shift=UP * 0.2), run_time=0.40)
        self.play(trace_t.animate.set_value(1.0), run_time=1.3, rate_func=linear)
        self.finish()


class S07ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        conc = ValueTracker(0.96)
        cells = ValueTracker(6.0)
        prog = ValueTracker(0.0)

        world = build_single_world(cx=-2.35, cy=-0.45, w=3.6, h=1.90, conc_tracker=conc, cell_tracker=cells,
                                   with_gland=True, gland_scale=0.74, cell_r=0.18, seed=7)
        clock = build_clock(prog, center=(0.85, 1.95, 0), radius=0.46)
        clock_lbl = T("set period", size=22, color=NEUTRAL).next_to(clock, RIGHT, buff=0.22)

        chart_title = T("Mass gained", size=30, color=TEXT, weight=BOLD).move_to([3.55, 1.35, 0])
        axis_x = 1.95
        axis = Line([axis_x, 0.25, 0], [axis_x, -1.15, 0], color=TEXT, stroke_width=3.0)
        axis.layout_ok = True
        bar = build_bar(axis_x, -0.45, 3.65, 0.56, prog, color=TISSUE_COL)
        bar_lbl = T("gland present", size=26, color=TISSUE_COL).move_to([axis_x + 1.82, -1.10, 0])

        self.add(badge, tag, world)
        self.at("suppose a distant")
        badge.hop_to(self, 2, run_time=0.6)

        self.at("measure how much")
        self.play(FadeIn(clock), FadeIn(clock_lbl), FadeIn(chart_title), Create(axis), FadeIn(bar), FadeIn(bar_lbl),
                  run_time=0.7)
        self.play(
            prog.animate.set_value(1.0),
            cells.animate.set_value(16.0),
            run_time=3.2,
            rate_func=linear,
        )

        self.at("longer bar")
        self.play(Indicate(bar, color=GOLD, scale_factor=1.05), run_time=0.6)
        self.finish()


class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        # Keep gland-present bar at top-right throughout the three conditions (axis clear of left diagrams)
        axis_x = 3.05
        chart_title = T("Mass gained", size=30, color=TEXT, weight=BOLD).move_to([4.50, 1.45, 0])
        chart_sub = T("Same start and time", size=22, color=TEXT).move_to([4.50, 1.02, 0])
        axis = Line([axis_x, 0.65, 0], [axis_x, -1.65, 0], color=TEXT, stroke_width=3.0)
        axis.layout_ok = True

        bar1 = Rectangle(width=2.95, height=0.44, stroke_color=TISSUE_COL, stroke_width=2.2,
                         fill_color=TISSUE_COL, fill_opacity=0.88).move_to([axis_x + 1.475, 0.25, 0])
        bar1.layout_ok = True
        lbl1 = T("gland present", size=22, color=TEXT).move_to([axis_x - 0.14, 0.25, 0], aligned_edge=RIGHT)

        p2 = ValueTracker(0.0)
        p3 = ValueTracker(0.0)
        bar2 = build_bar(axis_x, -0.50, 0.88, 0.44, p2, color=TISSUE_COL)
        lbl2 = T("gland removed", size=22, color=TEXT).move_to([axis_x - 0.14, -0.50, 0], aligned_edge=RIGHT)
        bar3 = build_bar(axis_x, -1.25, 2.66, 0.44, p3, color=TISSUE_COL)
        lbl3 = T("shared blood", size=22, color=TEXT).move_to([axis_x - 0.14, -1.25, 0], aligned_edge=RIGHT)

        clk_p = ValueTracker(0.0)
        clock = build_clock(clk_p, center=(-3.55, 1.38, 0), radius=0.40)

        conc = ValueTracker(0.85)
        cells = ValueTracker(6.0)
        w2 = build_single_world(cx=-3.55, cy=-0.45, w=2.9, h=1.60, conc_tracker=conc, cell_tracker=cells,
                                with_gland=True, gland_scale=0.62, cell_r=0.16, tissue_gap=0.42, seed=8)

        self.add(badge, tag, chart_title, chart_sub, axis, bar1, lbl1, clock, w2)

        self.at("without its gland")
        self.play(w2.gland.animate.shift(LEFT * 2.3), run_time=0.55)
        self.remove(w2.gland)
        self.add(bar2, lbl2)
        self.play(
            conc.animate.set_value(0.10),
            cells.animate.set_value(8.5),
            p2.animate.set_value(1.0),
            clk_p.animate.set_value(1.0),
            run_time=1.8,
            rate_func=linear,
        )

        self.at("after joining")
        self.play(FadeOut(w2), run_time=0.35)
        clk_p.set_value(0.0)
        cells_l = ValueTracker(5.5)
        l_loop = build_vessel_loop(-4.35, -0.45, 1.82, 1.28, stroke_outer=22, stroke_inner=13)
        r_loop = build_vessel_loop(-2.05, -0.45, 1.82, 1.28, stroke_outer=22, stroke_inner=13)
        br = build_exchange_bridges(-3.44, -2.96, -0.45, y_offsets=(0.24, -0.24))
        bl = build_blood_markers(l_loop, count=7, speed=0.15)
        br_m = build_blood_markers(r_loop, count=7, speed=0.15)
        bf = build_bridge_flow(-3.44, -2.96, -0.45, y_offsets=(0.24, -0.24), color=BLOOD_COL, radius=0.044, count=2, speed=0.8)
        tissue_l = build_tissue_patch([-5.52, -0.45, 0], max_cells=12, base_cells=5, cell_r=0.13, seed=83, mirror_x=True)
        attach_cell_growth(tissue_l, cells_l)
        g_r = build_gland(scale=0.45, seed=82).move_to([-0.74, -0.45, 0])
        stub_r = Line([-1.14, -0.45, 0], [-0.88, -0.45, 0], stroke_color=CRIMSON, stroke_width=10)
        stub_r.layout_ok = True
        pair = VGroup(br, l_loop, r_loop, tissue_l, stub_r, g_r, bl, br_m, bf)
        self.play(FadeIn(pair), run_time=0.5)
        self.add(bar3, lbl3)
        self.play(
            cells_l.animate.set_value(11.0),
            p3.animate.set_value(1.0),
            clk_p.animate.set_value(1.0),
            run_time=2.6,
            rate_func=linear,
        )

        self.at("how might the missing")
        summary = build_predict_summary(include_tag=False)
        q = question_card("How might the missing message have reached the tissue?", max_w=10.0, size=30, y=-2.85)
        self.play(
            FadeOut(VGroup(pair, clock, chart_title, chart_sub, axis, bar1, lbl1, bar2, lbl2, bar3, lbl3)),
            FadeIn(summary),
            FadeIn(q.question),
            run_time=0.6,
        )
        self.finish()


class S09ColPause(PredictPause):
    QUESTION = "How might the missing message have reached the tissue?"
    CARD = {"max_w": 10.0, "size": 30, "y": -2.85}
    RING_AT = (5.85, -2.35, 0)
    SECONDS = 4.5

    def backdrop(self):
        return build_predict_summary(include_tag=True)


class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        # Carry left shared-blood diagram (with TEAL target tissue) and right summary bars
        l_loop = build_vessel_loop(-4.15, -0.35, 2.20, 1.50, stroke_outer=22, stroke_inner=13)
        r_loop = build_vessel_loop(-1.35, -0.35, 2.20, 1.50, stroke_outer=22, stroke_inner=13)
        bridges = build_exchange_bridges(-3.05, -2.45, -0.35, y_offsets=(0.28, -0.28))
        b_l = build_blood_markers(l_loop, count=7, speed=0.15)
        b_r = build_blood_markers(r_loop, count=7, speed=0.15)
        cells_l = ValueTracker(11.0)
        tissue_l = build_tissue_patch([-5.52, -0.35, 0], max_cells=12, base_cells=5, cell_r=0.13, seed=103, mirror_x=True)
        attach_cell_growth(tissue_l, cells_l)
        g_stub = Line([-0.25, -0.35, 0], [0.02, -0.35, 0], stroke_color=CRIMSON, stroke_width=10)
        g_stub.layout_ok = True
        g_r = build_gland(scale=0.50, seed=101).move_to([0.28, -0.35, 0])
        n_l = build_nerve_path((-4.15, -0.35), 1.42, 0.92)
        n_r = build_nerve_path((-1.35, -0.35), 1.42, 0.92)
        q_flow = build_bridge_flow(-3.05, -2.45, -0.35, y_offsets=(-0.28,), show_q=True, count=1, speed=0.55, bidirectional=False)

        chart_title = T("Mass gained", size=30, color=TEXT, weight=BOLD).move_to([3.85, 1.38, 0])
        axis_x = 2.45
        axis = Line([axis_x, 0.72, 0], [axis_x, -1.78, 0], color=TEXT, stroke_width=3.0)
        axis.layout_ok = True
        b_shared = Rectangle(width=3.05, height=0.44, stroke_color=TISSUE_COL, stroke_width=2.2,
                             fill_color=TISSUE_COL, fill_opacity=0.86).move_to([axis_x + 1.525, 0.25, 0])
        b_shared.layout_ok = True
        l_shared = T("shared blood", size=22, color=TEXT).move_to([axis_x - 0.12, 0.25, 0], aligned_edge=RIGHT)

        self.add(badge, tag, bridges, l_loop, r_loop, tissue_l, g_stub, g_r, n_l, n_r, b_l, b_r, chart_title, axis, b_shared, l_shared)
        self.at("something carried in blood")
        self.add(q_flow)
        lbl_q = T("unidentified in blood", size=24, color=NEUTRAL).move_to([-2.75, 0.95, 0])
        self.play(FadeIn(lbl_q), run_time=0.5)

        self.at("no nerve connection")
        lbl_n = T("no nerve connection", size=24, color=NERVE_COL).move_to([-2.75, -1.55, 0])
        self.play(
            n_l.animate.set_stroke(width=6.5),
            n_r.animate.set_stroke(width=6.5),
            FadeIn(lbl_n),
            run_time=0.7,
        )

        self.at("if replacing")
        self.play(
            FadeOut(VGroup(bridges, r_loop, g_stub, g_r, n_r, b_r, q_flow, lbl_q, lbl_n)),
            cells_l.animate.set_value(5.5),
            run_time=0.55,
        )
        conc = ValueTracker(0.05)
        h_drop = build_hormone_droplets(l_loop, count=7, speed=0.14, conc_tracker=conc, seed=105)
        res = build_reservoir(scale=0.68).move_to([-4.15, 1.05, 0])
        pipe = Line([-4.15, 0.45, 0], [-4.15, 0.35, 0], stroke_color=NEUTRAL, stroke_width=5.0)
        pipe.layout_ok = True
        lbl_h = T("suspected hormone", size=24, color=PURPLE).move_to([-2.35, 1.05, 0])
        self.add(h_drop)
        self.play(FadeIn(res), FadeIn(pipe), FadeIn(lbl_h), conc.animate.set_value(0.95), run_time=1.4)

        # Outlined empty bar with question mark for direct replacement test
        b_out = DashedVMobject(
            Rectangle(width=3.05, height=0.44, stroke_color=TISSUE_COL, stroke_width=2.8).move_to([axis_x + 1.525, -0.60, 0]),
            num_dashes=26,
        )
        b_qm = T("?", size=28, color=GOLD, weight=BOLD).move_to([axis_x + 1.525, -0.60, 0])
        l_out = T("replacement", size=22, color=TEXT).move_to([axis_x - 0.12, -0.60, 0], aligned_edge=RIGHT)
        self.play(Create(b_out), FadeIn(b_qm), FadeIn(l_out), run_time=0.65)
        self.finish()


class S11GradSurgery(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        conc = ValueTracker(0.95)
        cells = ValueTracker(6.5)
        p_ctrl = ValueTracker(0.0)
        world = build_single_world(cx=-3.25, cy=-0.45, w=2.75, h=1.60, conc_tracker=conc, cell_tracker=cells,
                                   with_gland=True, gland_scale=0.60, cell_r=0.15, tissue_gap=0.42, seed=11)
        # Neutral-gray surgical handling marker near vessel
        surg_mark = RoundedRectangle(corner_radius=0.06, width=0.32, height=0.14, stroke_color=TEXT,
                                     stroke_width=2.0, fill_color=NEUTRAL, fill_opacity=0.85).move_to([-3.25, 0.45, 0])
        surg_mark.layout_ok = True
        ctrl_lbl = T("surgery control", size=26, color=TEXT, weight=BOLD).move_to([-3.25, 1.05, 0])

        axis_x = 3.05
        chart_title = T("Mass gained", size=30, color=TEXT, weight=BOLD).move_to([4.50, 1.38, 0])
        axis = Line([axis_x, 0.72, 0], [axis_x, -1.78, 0], color=TEXT, stroke_width=3.0)
        axis.layout_ok = True
        b_rem = Rectangle(width=0.92, height=0.42, stroke_color=TISSUE_COL, stroke_width=2.2,
                          fill_color=TISSUE_COL, fill_opacity=0.88).move_to([axis_x + 0.46, 0.25, 0])
        b_rem.layout_ok = True
        l_rem = T("gland removed", size=22, color=TEXT).move_to([axis_x - 0.14, 0.25, 0], aligned_edge=RIGHT)
        b_ctrl = build_bar(axis_x, -0.55, 2.90, 0.42, p_ctrl, color=TISSUE_COL)
        l_ctrl = T("surgery control", size=22, color=TEXT).move_to([axis_x - 0.14, -0.55, 0], aligned_edge=RIGHT)

        self.add(badge, tag, world, chart_title, axis, b_rem, l_rem)
        self.at("could surgery itself")
        badge.hop_to(self, 3, run_time=0.6)

        self.at("a control group")
        self.play(FadeIn(surg_mark), FadeIn(ctrl_lbl), run_time=0.55)

        self.at("stay normal")
        self.add(b_ctrl, l_ctrl)
        self.play(p_ctrl.animate.set_value(1.0), cells.animate.set_value(14.0), run_time=1.8, rate_func=linear)

        self.at("if growth slows")
        fail_bar = DashedVMobject(
            Rectangle(width=1.05, height=0.42, stroke_color=RED, stroke_width=2.8).move_to([axis_x + 0.525, -1.30, 0]),
            num_dashes=16,
        )
        fail_lbl = T("possible failure", size=22, color=RED).move_to([axis_x + 1.25, -1.30, 0], aligned_edge=LEFT)
        self.play(Create(fail_bar), FadeIn(fail_lbl), run_time=0.65)

        self.at("likewise an injection")
        self.play(FadeOut(VGroup(surg_mark, ctrl_lbl, fail_bar, fail_lbl, world.gland)), run_time=0.45)
        conc.set_value(0.0)
        res = build_reservoir(scale=0.62).move_to([-3.25, 1.00, 0])
        inj_lbl = T("injection without hormone", size=24, color=NEUTRAL).move_to([-2.85, 1.98, 0])
        clear_dots = build_hormone_droplets(world.loop, count=8, speed=0.14, color=NEUTRAL, radius=0.08, seed=119)
        p_inj = ValueTracker(0.0)
        b_inj = build_bar(axis_x, -1.30, 0.92, 0.42, p_inj, color=NEUTRAL)
        l_inj = T("no hormone", size=22, color=TEXT).move_to([axis_x - 0.14, -1.30, 0], aligned_edge=RIGHT)
        self.add(clear_dots, b_inj, l_inj)
        self.play(FadeIn(res), FadeIn(inj_lbl), p_inj.animate.set_value(1.0), run_time=1.8, rate_func=linear)
        self.finish()


class S12GradSharedControl(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        c_l = ValueTracker(0.65)
        c_r = ValueTracker(0.65)
        cells_l = ValueTracker(6.0)
        clk_p = ValueTracker(0.0)
        p_bar = ValueTracker(0.0)

        l_loop = build_vessel_loop(-4.15, -0.45, 2.25, 1.50, stroke_outer=22, stroke_inner=13)
        r_loop = build_vessel_loop(-1.35, -0.45, 2.25, 1.50, stroke_outer=22, stroke_inner=13)
        bl = build_blood_markers(l_loop, count=7, speed=0.15)
        br_m = build_blood_markers(r_loop, count=7, speed=0.15)
        dl = build_hormone_droplets(l_loop, count=7, speed=0.15, conc_tracker=c_l, seed=121)
        dr = build_hormone_droplets(r_loop, count=7, speed=0.15, conc_tracker=c_r, seed=122)
        tissue = build_tissue_patch([-5.58, -0.45, 0], max_cells=12, base_cells=5, cell_r=0.15, seed=123, mirror_x=True)
        attach_cell_growth(tissue, cells_l)

        lbl_ctrl = T("shared blood control", size=26, color=TEXT, weight=BOLD).move_to([-2.75, 0.92, 0])
        clock = build_clock(clk_p, center=(-2.75, 1.65, 0), radius=0.38)

        chart_title = T("Mass gained", size=30, color=TEXT, weight=BOLD).move_to([3.85, 1.38, 0])
        axis_x = 2.45
        axis = Line([axis_x, 0.72, 0], [axis_x, -1.60, 0], color=TEXT, stroke_width=3.0)
        axis.layout_ok = True
        bar_short = build_bar(axis_x, 0.10, 1.05, 0.44, p_bar, color=TISSUE_COL)
        l_short = T("expected", size=22, color=TEXT).move_to([axis_x - 0.12, 0.10, 0], aligned_edge=RIGHT)

        self.add(badge, tag, l_loop, r_loop, bl, br_m, dl, dr, tissue, chart_title, axis)
        self.at("without the gland")
        # Clear existing droplets first before joining
        self.play(c_l.animate.set_value(0.04), c_r.animate.set_value(0.04), run_time=1.3, rate_func=linear)
        bridges = build_exchange_bridges(-3.02, -2.48, -0.45, y_offsets=(0.28, -0.28))
        bf = build_bridge_flow(-3.02, -2.48, -0.45, y_offsets=(0.28, -0.28), color=BLOOD_COL, radius=0.048, count=2, speed=0.8)
        self.play(Create(bridges), FadeIn(lbl_ctrl), FadeIn(clock), run_time=0.6)
        self.add(bf, bar_short, l_short)

        self.at("stay slow")
        self.play(p_bar.animate.set_value(1.0), clk_p.animate.set_value(1.0), cells_l.animate.set_value(7.5),
                  run_time=1.6, rate_func=linear)

        self.at("if it recovers")
        fail_bar = DashedVMobject(
            Rectangle(width=3.05, height=0.44, stroke_color=RED, stroke_width=2.8).move_to([axis_x + 1.525, -0.80, 0]),
            num_dashes=26,
        )
        fail_lbl = T("possible failure", size=22, color=RED).move_to([axis_x + 1.525, -1.30, 0])
        self.play(Create(fail_bar), FadeIn(fail_lbl), run_time=0.7)
        self.finish()


class S13GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Part 1: mixed substances circulating in BOTH loops and crossing bridges, with TEAL tissue & recovery bar
        c_l = ValueTracker(0.30)
        cells_l = ValueTracker(7.5)
        p_rec = ValueTracker(0.35)

        l_loop = build_vessel_loop(-3.90, -0.35, 2.10, 1.44, stroke_outer=22, stroke_inner=13)
        r_loop = build_vessel_loop(-1.20, -0.35, 2.10, 1.44, stroke_outer=22, stroke_inner=13)
        bridges = build_exchange_bridges(-2.85, -2.25, -0.35, y_offsets=(0.28, -0.28))
        bl_l = build_blood_markers(l_loop, count=7, speed=0.15)
        bl_r = build_blood_markers(r_loop, count=7, speed=0.15)
        h_r = build_hormone_droplets(r_loop, count=7, speed=0.15, color=PURPLE, radius=0.072, seed=134)
        s_r = build_hormone_droplets(r_loop, count=6, speed=0.15, color=NEUTRAL, radius=0.062, phase_offset=0.07, seed=135)
        h_l = build_hormone_droplets(l_loop, count=6, speed=0.15, color=PURPLE, radius=0.072, conc_tracker=c_l, seed=136)
        s_l = build_hormone_droplets(l_loop, count=5, speed=0.15, color=NEUTRAL, radius=0.062, conc_tracker=c_l, phase_offset=0.07, seed=137)
        tissue_l = build_tissue_patch([-5.25, -0.35, 0], max_cells=12, base_cells=5, cell_r=0.13, seed=133, mirror_x=True)
        attach_cell_growth(tissue_l, cells_l)

        g_stub = Line([-0.15, -0.35, 0], [0.16, -0.35, 0], stroke_color=CRIMSON, stroke_width=10)
        g_stub.layout_ok = True
        g_r = build_gland(scale=0.50, seed=131).move_to([0.42, -0.35, 0])
        # Candidate PURPLE droplet marked directly with a GOLD ring and '?' crossing the lower bridge
        b_h_other = build_bridge_flow(-2.85, -2.25, -0.35, y_offsets=(-0.28,), color=PURPLE, radius=0.078, count=1, speed=0.60, bidirectional=False)
        b_s = build_bridge_flow(-2.85, -2.25, -0.35, y_offsets=(0.28,), color=NEUTRAL, radius=0.065, count=3, speed=0.70, bidirectional=False)
        cand_dot = Circle(radius=0.145, stroke_color=GOLD, stroke_width=2.8, fill_color=PURPLE, fill_opacity=0.95)
        cand_q = T("?", size=22, color=TEXT, weight=BOLD).move_to(cand_dot)
        cand = VGroup(cand_dot, cand_q)
        cand.u = 0.45
        for m in cand:
            m.layout_ok = True
        def _move_cand(mob, dt, lx=-2.85, sp=0.60, y=-0.63, v=0.55):
            mob.u = (mob.u + v * dt) % 1.0
            pos = [lx + (1.0 - mob.u) * sp, y, 0]
            mob[0].move_to(pos)
            mob[1].move_to(pos)
        cand.move_to([-2.85 + 0.55 * 0.60, -0.63, 0])
        cand.add_updater(_move_cand)

        mix_lbl = T("many substances in blood", size=24, color=TEXT).move_to([-2.55, -1.78, 0])

        # Recovery bar chart retained on the right
        axis_x = 3.05
        chart_title = T("Mass gained", size=28, color=TEXT, weight=BOLD).move_to([4.42, 1.32, 0])
        chart_axis = Line([axis_x, 0.72, 0], [axis_x, -1.05, 0], color=TEXT, stroke_width=3.0)
        chart_axis.layout_ok = True
        bar_rec = build_bar(axis_x, -0.15, 2.55, 0.46, p_rec, color=TISSUE_COL)
        l_rec = T("shared blood", size=22, color=TEXT).move_to([axis_x - 0.14, -0.15, 0], aligned_edge=RIGHT)

        part1 = VGroup(bridges, l_loop, r_loop, tissue_l, g_stub, g_r, bl_l, bl_r, h_r, s_r, h_l, s_l, b_h_other, b_s,
                       chart_title, chart_axis, bar_rec, l_rec)
        self.add(badge, tag, part1)
        self.play(
            c_l.animate.set_value(0.75),
            cells_l.animate.set_value(10.0),
            p_rec.animate.set_value(0.85),
            run_time=1.3,
            rate_func=linear,
        )
        self.at("many substances")
        self.add(cand)
        self.play(
            FadeIn(cand, scale=1.2), FadeIn(mix_lbl),
            c_l.animate.set_value(0.92),
            cells_l.animate.set_value(11.5),
            p_rec.animate.set_value(1.0),
            run_time=2.4,
            rate_func=linear,
        )
        self.at("cannot identify")
        self.play(Indicate(cand, color=GOLD, scale_factor=1.22), run_time=0.7)

        # Part 2: aligned schematic time traces
        self.at("wrong dose or timing")
        cand.clear_updaters()
        self.play(FadeOut(VGroup(part1, cand, mix_lbl)), run_time=0.55)

        x0, x1 = -2.8, 5.4
        top_y0, top_h = 0.65, 1.15
        bot_y0, bot_h = -1.75, 1.15

        ax_top = VGroup(
            Line([x0, top_y0, 0], [x1, top_y0, 0], color=TEXT, stroke_width=2.5),
            Line([x0, top_y0, 0], [x0, top_y0 + top_h, 0], color=TEXT, stroke_width=2.5),
        )
        ax_bot = VGroup(
            Line([x0, bot_y0, 0], [x1, bot_y0, 0], color=TEXT, stroke_width=2.5),
            Line([x0, bot_y0, 0], [x0, bot_y0 + bot_h, 0], color=TEXT, stroke_width=2.5),
        )
        for m in (*ax_top, *ax_bot):
            m.layout_ok = True

        l_top = T("Hormone level", size=24, color=PURPLE).move_to([x0 - 0.18, top_y0 + 0.58, 0], aligned_edge=RIGHT)
        l_bot = T("Cell response", size=24, color=TISSUE_COL).move_to([x0 - 0.18, bot_y0 + 0.58, 0], aligned_edge=RIGHT)
        t_lbl = T("time", size=22, color=TEXT).move_to([x1 - 0.35, bot_y0 - 0.32, 0])
        mode_lbl = T("steady", size=28, color=GOLD, weight=BOLD).move_to([1.3, 2.25, 0])

        res = build_reservoir(scale=0.48).move_to([x0 + 0.18, top_y0 + 1.48, 0])

        u = ValueTracker(0.0)
        steady_h = lambda s: 0.78 if s > 0.06 else 0.0
        # Computed first-order rise * adaptation decay
        steady_r = lambda s: 0.0 if s <= 0.06 else 1.25 * (1.0 - np.exp(-14.0 * (s - 0.06))) * np.exp(-2.8 * (s - 0.06))

        top_curve_s = always_redraw(lambda: VMobject(stroke_color=PURPLE, stroke_width=4.0).set_points_as_corners(
            [[x0 + s * (x1 - x0), top_y0 + steady_h(s) * top_h, 0]
             for s in np.linspace(0.0, max(0.02, u.get_value()), 80)]
        ))
        bot_curve_s = always_redraw(lambda: VMobject(stroke_color=TISSUE_COL, stroke_width=4.0).set_points_as_corners(
            [[x0 + s * (x1 - x0), bot_y0 + steady_r(s) * bot_h, 0]
             for s in np.linspace(0.0, max(0.02, u.get_value()), 80)]
        ))

        self.play(FadeIn(ax_top), FadeIn(ax_bot), FadeIn(l_top), FadeIn(l_bot), FadeIn(t_lbl),
                  FadeIn(mode_lbl), FadeIn(res), run_time=0.5)
        self.add(top_curve_s, bot_curve_s)
        self.play(u.animate.set_value(1.0), run_time=2.5, rate_func=linear)

        self.at("need gaps between")
        mode_lbl2 = T("spaced", size=28, color=GOLD, weight=BOLD).move_to([1.3, 2.25, 0])
        self.play(swap(mode_lbl, mode_lbl2, run_time=0.4), FadeOut(top_curve_s), FadeOut(bot_curve_s), run_time=0.45)

        u2 = ValueTracker(0.0)
        centers = [0.14, 0.46, 0.78]
        def spaced_h(s):
            return max([0.85 * np.exp(-((s - c) / 0.032) ** 2) for c in centers])
        def spaced_r(s):
            val = 0.0
            for c in centers:
                if s > c - 0.01:
                    d = s - (c - 0.01)
                    val += 0.88 * (1.0 - np.exp(-26.0 * d)) * np.exp(-8.5 * d)
            return min(val, 0.96)

        top_curve_p = always_redraw(lambda: VMobject(stroke_color=PURPLE, stroke_width=4.0).set_points_as_corners(
            [[x0 + s * (x1 - x0), top_y0 + spaced_h(s) * top_h, 0]
             for s in np.linspace(0.0, max(0.02, u2.get_value()), 110)]
        ))
        bot_curve_p = always_redraw(lambda: VMobject(stroke_color=TISSUE_COL, stroke_width=4.0).set_points_as_corners(
            [[x0 + s * (x1 - x0), bot_y0 + spaced_r(s) * bot_h, 0]
             for s in np.linspace(0.0, max(0.02, u2.get_value()), 110)]
        ))
        self.add(top_curve_p, bot_curve_p)
        self.play(u2.animate.set_value(1.0), run_time=2.6, rate_func=linear)
        self.finish()


class S14GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Icon 1: Blood-borne hormones (CRIMSON vessel carrying PURPLE droplets)
        v1 = Line([-4.95, 0.0, 0], [-2.75, 0.0, 0], stroke_color=CRIMSON, stroke_width=18)
        v1_in = Line([-4.95, 0.0, 0], [-2.75, 0.0, 0], stroke_color="#1D1218", stroke_width=10)
        v1.layout_ok = True
        v1_in.layout_ok = True
        d1 = VGroup(*[Dot(radius=0.085, color=PURPLE).move_to([-4.8 + i * 0.65, 0.0, 0]) for i in range(3)])
        for i, d in enumerate(d1):
            d.u = i / 3.0
            d.layout_ok = True
            d.add_updater(lambda m, dt: (setattr(m, "u", (m.u + 0.55 * dt) % 1.0), m.move_to([-4.8 + m.u * 1.9, 0.0, 0])))
        l1 = T("Blood-borne hormones", size=24, color=CRIMSON, weight=BOLD).move_to([-3.85, -1.25, 0])
        ic1 = VGroup(v1, v1_in, d1, l1)

        # Icon 2: Appetite signals (AMBER fat cells releasing PURPLE droplets)
        fat = VGroup(*[
            Circle(radius=r, stroke_color="#FFD28A", stroke_width=2.2, fill_color=AMBER, fill_opacity=0.88).move_to(p)
            for p, r in [((-0.25, 0.15, 0), 0.30), ((0.22, 0.20, 0), 0.26), ((0.0, -0.22, 0), 0.28)]
        ])
        for m in fat:
            m.layout_ok = True
        f_dots = VGroup(*[Dot(radius=0.08, color=PURPLE).move_to([0.45 + i * 0.28, 0.0, 0]) for i in range(2)])
        for i, d in enumerate(f_dots):
            d.u = i / 2.0
            d.layout_ok = True
            d.add_updater(lambda m, dt: (setattr(m, "u", (m.u + 0.55 * dt) % 1.0), m.move_to([0.38 + m.u * 0.72, 0.05 + 0.12 * np.sin(m.u * TAU), 0])))
        l2 = T("Appetite signals", size=24, color=AMBER, weight=BOLD).move_to([0.1, -1.25, 0])
        ic2 = VGroup(fat, f_dots, l2)

        # Icon 3: Hormone timing (PURPLE pulse trace)
        u3 = ValueTracker(0.0)
        tp = lambda s: np.array([2.65 + s * 2.35, -0.35 + 0.80 * (1.0 if 0.18 < ((s * 3.0) % 1.0) < 0.44 else 0.0), 0.0])
        pulse3 = always_redraw(lambda: VMobject(stroke_color=PURPLE, stroke_width=4.0).set_points_as_corners(
            [tp(s) for s in np.linspace(0.0, max(0.02, u3.get_value()), 60)]
        ))
        l3 = T("Hormone timing", size=24, color=PURPLE, weight=BOLD).move_to([3.85, -1.25, 0])
        ic3 = VGroup(pulse3, l3)

        self.at("blood")
        self.play(FadeIn(ic1, shift=UP * 0.18), run_time=0.45)

        self.at("appetite")
        self.play(FadeIn(ic2, shift=UP * 0.18), run_time=0.45)

        self.at("hormone timing")
        self.play(FadeIn(ic3, shift=UP * 0.18), run_time=0.35)
        self.play(u3.animate.set_value(1.0), run_time=1.35, rate_func=linear)
        self.finish()


class S15Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Full HopLadder at frame left (wide enough for all 4 titles at >= 22pt)
        rungs_data = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs_data, here=3, x=-5.75, y_bottom=-2.45, spacing=1.38,
                        text_w=5.2, hex_h=0.52, level_size=22, title_size=22, note_size=22)

        # Compact diagram on right side (tissue on left or cleanly separated so partner loop never overlaps it)
        conc = ValueTracker(0.95)
        cells = ValueTracker(6.5)
        world = build_single_world(cx=2.45, cy=-0.25, w=2.30, h=1.40, conc_tracker=conc, cell_tracker=cells,
                                   with_gland=True, gland_scale=0.52, cell_r=0.14, tissue_gap=0.38, seed=15)

        self.add(badge, tag, world)
        # Transform corner badge into full HopLadder
        self.at("to")
        f0 = lad.fill(0, "Remove it, then restore it")
        self.play(ReplacementTransform(badge, lad), FadeIn(f0), run_time=0.45)

        self.at("a")
        f1 = lad.fill(1, "Test how signals reach cells")
        self.play(FadeIn(f1), cells.animate.set_value(10.0), run_time=0.55)

        self.at("remove")
        f2 = lad.fill(2, "Read growth after shared blood")
        self.play(
            FadeIn(f2),
            world.gland.animate.shift(LEFT * 1.2),
            conc.animate.set_value(0.12),
            run_time=0.45,
        )
        self.remove(world.gland)

        self.at("source")
        f3 = lad.fill(3, "Check surgery and signal timing")
        res = build_reservoir(scale=0.46).move_to([2.45, 1.02, 0])
        b_out = DashedVMobject(
            Rectangle(width=1.45, height=0.34, stroke_color=TISSUE_COL, stroke_width=2.4).move_to([3.35, -1.75, 0]),
            num_dashes=16,
        )
        b_qm = T("?", size=22, color=GOLD, weight=BOLD).move_to([3.35, -1.75, 0])
        b_out_lbl = T("replacement", size=22, color=TEXT).next_to(b_out, LEFT, buff=0.18)
        self.play(FadeIn(f3), FadeIn(res), Create(b_out), FadeIn(b_qm), FadeIn(b_out_lbl),
                  conc.animate.set_value(0.92), run_time=0.45)

        self.at("brings")
        # Quick swap to complete closing shared-blood diagram (left tissue + left loop + bridges + right loop + amber gland + purple droplets in both)
        for m in world.droplets:
            m.clear_updaters()
        for m in world.blood:
            m.clear_updaters()
        world.tissue.clear_updaters()
        self.play(FadeOut(VGroup(world, res, b_out, b_qm, b_out_lbl)), run_time=0.20)
        p_conc = ValueTracker(0.92)
        p_cells = ValueTracker(10.5)
        l_pair = build_vessel_loop(1.78, -0.15, 1.70, 1.18, stroke_outer=20, stroke_inner=12)
        r_pair = build_vessel_loop(3.88, -0.15, 1.70, 1.18, stroke_outer=20, stroke_inner=12)
        br = build_exchange_bridges(2.63, 3.03, -0.15, y_offsets=(0.22, -0.22))
        l_blood_p = build_blood_markers(l_pair, count=6, speed=0.16)
        r_blood_p = build_blood_markers(r_pair, count=6, speed=0.16)
        l_drop_p = build_hormone_droplets(l_pair, count=6, speed=0.16, conc_tracker=p_conc, color=PURPLE, radius=0.068, seed=152)
        r_drop_p = build_hormone_droplets(r_pair, count=6, speed=0.16, conc_tracker=None, color=PURPLE, radius=0.068, seed=153)
        b_blood_p = build_bridge_flow(2.63, 3.03, -0.15, y_offsets=(0.22,), color=BLOOD_COL, radius=0.044, count=2, speed=0.80, bidirectional=True)
        b_horm_p = build_bridge_flow(2.63, 3.03, -0.15, y_offsets=(-0.22,), color=PURPLE, radius=0.062, count=2, speed=0.68, bidirectional=False)
        tissue_p = build_tissue_patch([0.62, -0.15, 0], max_cells=12, base_cells=5, cell_r=0.11, seed=154, mirror_x=True)
        attach_cell_growth(tissue_p, p_cells)
        r_stub_p = Line([4.73, -0.15, 0], [5.00, -0.15, 0], stroke_color=CRIMSON, stroke_width=10)
        r_stub_p.layout_ok = True
        r_gland_p = build_gland(scale=0.44, seed=155).move_to([5.25, -0.15, 0])
        b_rec = Rectangle(width=1.45, height=0.34, stroke_color=TISSUE_COL, stroke_width=2.0,
                          fill_color=TISSUE_COL, fill_opacity=0.88).move_to([3.35, -1.75, 0])
        b_rec.layout_ok = True
        b_rec_lbl = T("shared blood", size=22, color=TISSUE_COL).next_to(b_rec, LEFT, buff=0.18)
        self.play(
            FadeIn(VGroup(br, l_pair, r_pair, tissue_p, r_stub_p, r_gland_p,
                          l_blood_p, r_blood_p, b_blood_p, b_horm_p,
                          b_rec, b_rec_lbl)),
            run_time=0.45,
        )
        self.add(l_drop_p, r_drop_p)
        self.finish()


class S16End(EndCard):
    LINE = "To find a chemical message, remove its source and see what brings the effect back."
