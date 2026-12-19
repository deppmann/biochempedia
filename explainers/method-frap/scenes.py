# =============================================================================
# FRAP, From Dark Spot to Exchange  (method-frap-ladder)
#
# COLOUR MAP (one colour per concept for the entire film):
#   BG / SLATE    #0F1117  dark microscope / pond background (from bp_style)
#   FLUOR_GREEN   #4ADE80  glowing fluorescent tags, unbleached pool, recovery curve
#   CHARCOAL      #343946  photobleached / dark damaged tags (outlined in #788296)
#   TARGET_GRAY   #A3AAB8  untagged target molecules (before fluorescent tag attaches)
#   LASER_CYAN    #38BDF8  blue excitation light, gentle imaging wash, bleach laser beam
#   ANCHOR_AMBER  #F59E0B  fixed anchor points and binding sites
#   FAIL_CORAL    #FB7185  failed control traces, wrong-guess strikethrough ("60%?")
#   TEXT / WHITE  #E8EAF0  spot outline ring, brackets, guides, axes/labels, ladder rails
#   GOLD          #D4A843  active ladder rung, level name, Hex's inner bonds & feet
#   TEAL          #3FB8C0  HopLadder "Deeper" / "Simpler" markers (from bp_ladder)
#
# ONE WORLD CARRIED ACROSS SCENES:
#   A top-down schematic microscope view of a living cell (with a circular
#   bleached observation spot inside a larger unbleached field), paired from
#   College onward with a live computed FRAP brightness-vs-time plot at right.
#
# WHAT CHANGES IN EVERY SPOKEN SCENE (and what it is computed from):
#   s00_g7_hook       Smooth green glowing cell settles in focus; '?' badge and
#                     central spot outline preview appear.
#   s02_g7_analogy    Cell morphs into a pond of 96 Brownian-drifting green lanterns
#                     (seed 2); outlines reveal drift; central circle switches to
#                     charcoal and freely exchanging lanterns relight the spot.
#   s03_hs_bleach     72 drifting gray targets (seed 3) get green fluorescent tags,
#                     cyan excitation wash brightens them, laser beam bleaches the
#                     central circle to charcoal while dark dots keep drifting.
#   s04_hs_recover    Live spot brightness gauge rises from actual drifting dot
#                     fraction (seed 4); then two equal circles run slower vs 3.2x
#                     faster diffusion side by side (seed 41/42), right refills first.
#   s05_hs_uses       Left cell keeps exchanging; three schematic objects animate in
#                     sequence: bilayer proteins, synapse receptors, plant channels.
#   s06_col_curve     Left cell bleaches and refills while right Plot traces the
#                     computed curve F(t) = 20 + 55*(1 - exp(-(t-2)/1.8)); tangent
#                     arrow marks recovery speed on the climb.
#   s06b_col_fraction Left cell spot shrinks inside a wide green pool; right Plot
#                     adds gained-back (green) and lost (white) brackets + formula.
#   s07_col_predict   Exactly 20 dots inside spot (10 still, 10 mobile, unmarked,
#                     seed 7): 100% -> 20% bleach (16 dark, 4 lit) -> 60% recovery
#                     driven by F(t) = 20 + 40*(1 - exp(-(t-2)/1.8)); question card.
#   s09_col_answer    60%? coral strikethrough flashes and clears; brackets and one
#                     arithmetic line step through 80, 40, 50%; amber anchors appear
#                     under the exact 10 still dots.
#   s10_grad_controls Two sequential controls on same 0-100% scale: unbleached
#                     neighbor fading under imaging light + correction lift; fixed
#                     cell staying flat dark vs charcoal dots relighting in place.
#   s11_grad_turnover Two round bodies bleach and recover identically: free diffusion
#                     vs amber binding-site exchange; both feed one recovery curve.
#   s12_grad_enabled  Left recovering spot feeds animated nuclear-pore passage and
#                     cytoskeletal filament subunit-swapping schematics.
#   s13_close         Corner badge becomes full HopLadder (here=Graduate); rungs
#                     fill on spoken cues while cell at right partially recovers
#                     with amber-anchored dark dots.
# =============================================================================

import os
import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# Concept colour palette
FLUOR_GREEN = "#4ADE80"
CHARCOAL = "#343946"
CHARCOAL_EDGE = "#788296"
TARGET_GRAY = "#A3AAB8"
LASER_CYAN = "#38BDF8"
ANCHOR_AMBER = "#F59E0B"
FAIL_CORAL = "#FB7185"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
BADGE_X = -6.02
BADGE_Y0 = 1.92
BADGE_SPACING = 0.41
BADGE_HALF = 0.19
BADGE_HEX_H = 0.38
BADGE_LABEL_X = -5.60
BADGE_LABEL_Y = 2.53


# =============================================================================
# Level Badge (same size & place in every spoken scene after title & pause)
# =============================================================================
def _badge_rung_y(i):
    return BADGE_Y0 + i * BADGE_SPACING


def _badge_hex_center(i, hex_h=BADGE_HEX_H):
    return np.array([BADGE_X, _badge_rung_y(i) + hex_h / 2 + 0.03, 0.0])


def level_badge(level_index):
    """Mini hop ladder inside x [-6.3, -3.6], y [1.7, 3.5]."""
    top_y = _badge_rung_y(3)
    rails = VGroup(*[
        Line([BADGE_X + s * BADGE_HALF, BADGE_Y0 - 0.10, 0],
             [BADGE_X + s * BADGE_HALF, top_y + 0.22, 0],
             color=TEXT, stroke_width=2.8)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([BADGE_X - BADGE_HALF, _badge_rung_y(i), 0],
             [BADGE_X + BADGE_HALF, _badge_rung_y(i), 0],
             color=TEXT, stroke_width=3.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold_bar = Line(
        [BADGE_X - BADGE_HALF * 0.85, _badge_rung_y(level_index), 0],
        [BADGE_X + BADGE_HALF * 0.85, _badge_rung_y(level_index), 0],
        color=GOLD, stroke_width=4.5,
    )
    gold_bar.layout_ok = True
    hx = hex_mascot(BADGE_HEX_H).move_to(_badge_hex_center(level_index))
    hx.layout_ok = True
    name = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    # Clamp width slightly only if needed to stay strictly inside x <= -3.6
    max_w = -3.64 - BADGE_LABEL_X
    if name.width > max_w:
        name.scale(max_w / name.width)
    name.move_to([BADGE_LABEL_X, BADGE_LABEL_Y, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold_bar, hx, name)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_bar
    g.hex = hx
    g.label = name
    g.level_index = level_index
    return g


def hop_badge(scene, badge, new_level, run_time=0.62):
    """Animate Hex hopping up one rung, gold sliding, and level name swapping."""
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    max_w = -3.64 - BADGE_LABEL_X
    if new_label.width > max_w:
        new_label.scale(max_w / new_label.width)
    new_label.move_to([BADGE_LABEL_X, BADGE_LABEL_Y, 0], aligned_edge=LEFT)
    badge.label = new_label
    badge.level_index = new_level
    badge.remove(old_label)
    scene.play(
        badge.hex.animate(path_arc=-0.95).move_to(_badge_hex_center(new_level)),
        badge.gold.animate.move_to([BADGE_X, _badge_rung_y(new_level), 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)
    badge.add(new_label)


# =============================================================================
# Shared schematic builders & Brownian particle system
# =============================================================================
def schematic_cell(center, radius, glow_opacity=0.22, stroke_color=TEXT, stroke_width=2.5, fill_color=FLUOR_GREEN):
    """Smooth layered schematic cell backdrop (no molecular structures)."""
    c = np.array([center[0], center[1], 0.0], dtype=float)
    outer = Circle(radius=radius, stroke_color=stroke_color, stroke_width=stroke_width,
                   fill_color=fill_color, fill_opacity=glow_opacity).move_to(c)
    inner = Circle(radius=radius * 0.88, stroke_width=0,
                   fill_color=fill_color, fill_opacity=glow_opacity * 0.45).move_to(c)
    return VGroup(outer, inner)


def spot_ring(center, radius, stroke_width=2.8, color=TEXT):
    """Thin white circular observation marker (never a barrier)."""
    c = np.array([center[0], center[1], 0.0], dtype=float)
    r = Circle(radius=radius, stroke_color=color, stroke_width=stroke_width, fill_opacity=0).move_to(c)
    r.layout_ok = True
    return r


def _set_dot_style(dot, state, tagged=False, glow=1.0):
    """Apply consistent colour style for a molecule/lantern dot."""
    if state == "gray":
        dot.set_fill(TARGET_GRAY, opacity=0.92).set_stroke(width=0)
    elif state == "green":
        if tagged:
            dot.set_fill(FLUOR_GREEN, opacity=min(1.0, 0.85 + 0.15 * glow)).set_stroke(
                FLUOR_GREEN, width=1.6 * glow, opacity=0.65 * glow
            )
        else:
            dot.set_fill(FLUOR_GREEN, opacity=0.95).set_stroke(width=0)
    elif state == "charcoal":
        dot.set_fill(CHARCOAL, opacity=0.95).set_stroke(CHARCOAL_EDGE, width=1.8, opacity=0.85)


class BrownianField:
    """Deterministic 2D Brownian particle ensemble inside a circle or rounded rect."""

    def __init__(self, center, n, seed=7, shape="circle", radius=2.3, half_w=3.5, half_h=2.0,
                 dot_r=0.105, speed=0.55, state="green", tagged=False, margin=0.16):
        self.center = np.array([center[0], center[1], 0.0], dtype=float)
        self.shape = shape
        self.radius = radius
        self.half_w = half_w
        self.half_h = half_h
        self.dot_r = dot_r
        self.speed = speed
        self.margin = margin
        self.tagged = tagged
        self.glow = 1.0
        self.rng = np.random.default_rng(seed)

        self.pos = np.zeros((n, 2), dtype=float)
        self.mobile = np.ones(n, dtype=bool)
        self.states = [state] * n
        self.dots = VGroup()

        for i in range(n):
            p = self._sample_pos()
            self.pos[i] = p
            d = Dot(point=[self.center[0] + p[0], self.center[1] + p[1], 0.0], radius=dot_r)
            _set_dot_style(d, state, tagged=tagged, glow=self.glow)
            self.dots.add(d)

    def _sample_pos(self):
        if self.shape == "circle":
            rm = self.radius - self.margin
            r = rm * np.sqrt(self.rng.random())
            a = self.rng.random() * TAU
            return np.array([r * np.cos(a), r * np.sin(a)])
        else:
            x = self.rng.uniform(-(self.half_w - self.margin), self.half_w - self.margin)
            y = self.rng.uniform(-(self.half_h - self.margin), self.half_h - self.margin)
            return np.array([x, y])

    def step(self, dt):
        if dt <= 0:
            return
        dt_c = min(dt, 0.08)
        sigma = self.speed * np.sqrt(dt_c)
        deltas = self.rng.normal(0.0, sigma, size=self.pos.shape)
        deltas[~self.mobile] = 0.0
        self.pos += deltas

        if self.shape == "circle":
            rm = self.radius - self.margin
            d = np.linalg.norm(self.pos, axis=1)
            out = d > rm
            if np.any(out):
                # Reflect radially inside the circular cell
                scale = (2 * rm - d[out]) / np.maximum(d[out], 1e-6)
                scale = np.clip(scale, -1.0, 1.0)
                self.pos[out] *= scale[:, None]
        else:
            xm = self.half_w - self.margin
            ym = self.half_h - self.margin
            over_x = self.pos[:, 0] > xm
            self.pos[over_x, 0] = 2 * xm - self.pos[over_x, 0]
            under_x = self.pos[:, 0] < -xm
            self.pos[under_x, 0] = -2 * xm - self.pos[under_x, 0]
            over_y = self.pos[:, 1] > ym
            self.pos[over_y, 1] = 2 * ym - self.pos[over_y, 1]
            under_y = self.pos[:, 1] < -ym
            self.pos[under_y, 1] = -2 * ym - self.pos[under_y, 1]

        for i, mob in enumerate(self.dots):
            mob.move_to([self.center[0] + self.pos[i, 0], self.center[1] + self.pos[i, 1], 0.0])

    def attach_updater(self):
        def _upd(mob, dt):
            self.step(dt)
        self.dots.add_updater(_upd)
        return self.dots

    def set_all_state(self, state, tagged=None, glow=None):
        if tagged is not None:
            self.tagged = tagged
        if glow is not None:
            self.glow = glow
        for i, d in enumerate(self.dots):
            self.states[i] = state
            _set_dot_style(d, state, tagged=self.tagged, glow=self.glow)

    def bleach_circle(self, spot_center, spot_r):
        sc = np.array([spot_center[0] - self.center[0], spot_center[1] - self.center[1]])
        dists = np.linalg.norm(self.pos - sc, axis=1)
        count = 0
        for i, inside in enumerate(dists <= spot_r):
            if inside:
                self.states[i] = "charcoal"
                _set_dot_style(self.dots[i], "charcoal", tagged=self.tagged, glow=self.glow)
                count += 1
        return count

    def green_fraction_in_circle(self, spot_center, spot_r):
        sc = np.array([spot_center[0] - self.center[0], spot_center[1] - self.center[1]])
        dists = np.linalg.norm(self.pos - sc, axis=1)
        inside = np.where(dists <= spot_r)[0]
        if len(inside) == 0:
            return 0.0
        lit = sum(1 for i in inside if self.states[i] == "green")
        return lit / len(inside)


def laser_beam(target_center, spot_r, start_offset=(2.1, 3.6)):
    """Bright cyan photobleaching laser beam hitting the spot."""
    tc = np.array([target_center[0], target_center[1], 0.0])
    sc = tc + np.array([start_offset[0], start_offset[1], 0.0])
    direction = tc - sc
    direction = direction / np.linalg.norm(direction)
    perp = np.array([-direction[1], direction[0], 0.0])
    poly = Polygon(
        sc - perp * (spot_r * 0.22),
        sc + perp * (spot_r * 0.22),
        tc + perp * (spot_r * 0.92),
        tc - perp * (spot_r * 0.92),
        stroke_width=0, fill_color=LASER_CYAN, fill_opacity=0.45,
    )
    core = Line(sc, tc, color=WHITE, stroke_width=6, stroke_opacity=0.65)
    disc = Circle(radius=spot_r, stroke_color=LASER_CYAN, stroke_width=4,
                  fill_color=LASER_CYAN, fill_opacity=0.35).move_to(tc)
    g = VGroup(poly, core, disc)
    g.layout_ok = True
    return g


def brightness_bar(tracker, bottom_center, height=3.0, width=0.42, color=FLUOR_GREEN, label="brightness"):
    """Vertical live brightness gauge tied directly to a 0..1 ValueTracker."""
    bc = np.array([bottom_center[0], bottom_center[1], 0.0])
    frame = RoundedRectangle(corner_radius=0.08, width=width, height=height,
                             stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.85)
    frame.move_to(bc + UP * (height / 2))

    def _fill():
        v = float(np.clip(tracker.get_value(), 0.02, 1.0))
        h = max(0.06, (height - 0.08) * v)
        r = RoundedRectangle(corner_radius=0.05, width=width - 0.10, height=h,
                             stroke_width=0, fill_color=color, fill_opacity=0.92)
        r.move_to(bc + UP * (0.04 + h / 2))
        return r

    bar = always_redraw(_fill)
    g = VGroup(frame, bar)
    if label:
        lbl = T(label, size=24, color=TEXT).next_to(frame, UP, buff=0.16)
        g.add(lbl)
        g.label = lbl
    g.frame = frame
    return g


def frap_curve_fn(t, t_bleach=2.0, f_min=20.0, f_max=60.0, tau=1.8):
    """Exact single-exponential FRAP recovery model used in the lesson."""
    if t < t_bleach:
        return 100.0
    return f_min + (f_max - f_min) * (1.0 - np.exp(-(t - t_bleach) / tau))


def build_predict_cell(center=(-3.55, -0.45), cell_r=2.15, spot_r=1.12, seed=7, bleached=False,
                       recovered_steps=0, show_anchors=False):
    """Deterministic illustrative cell for s07 / s08 / s09:
    EXACTLY 20 dots inside the circle: 10 stationary (never move) + 10 mobile.
    When bleached: 16 charcoal (8 still, 8 mobile) + 4 green (2 still, 2 mobile).
    """
    c = np.array([center[0], center[1], 0.0], dtype=float)
    rng = np.random.default_rng(seed)

    outer_pool = schematic_cell(c, cell_r, glow_opacity=0.18, fill_color=FLUOR_GREEN)
    ring = spot_ring(c, spot_r, stroke_width=3.0)

    # Outer pool green dots (strictly outside the central spot)
    n_outer = 42
    outer_pos = []
    while len(outer_pos) < n_outer:
        r = rng.uniform(spot_r + 0.18, cell_r - 0.16)
        a = rng.random() * TAU
        p = np.array([r * np.cos(a), r * np.sin(a)])
        if all(np.linalg.norm(p - q) > 0.24 for q in outer_pos):
            outer_pos.append(p)
    outer_dots = VGroup(*[
        Dot(c + np.array([p[0], p[1], 0.0]), radius=0.085, color=FLUOR_GREEN).set_opacity(0.88)
        for p in outer_pos
    ])

    # Place 20 well-separated points inside the spot: indices 0..9 still, 10..19 mobile
    inner_pos = []
    while len(inner_pos) < 20:
        r = (spot_r - 0.16) * np.sqrt(rng.random())
        a = rng.random() * TAU
        p = np.array([r * np.cos(a), r * np.sin(a)])
        if all(np.linalg.norm(p - q) > 0.28 for q in inner_pos):
            inner_pos.append(p)

    # Build mobile ensemble: 10 still + 10 mobile inside + 10 mobile outside for clean exchange
    inner_dots = VGroup()
    states = ["green"] * 20
    if bleached:
        # 8 of 10 still (indices 0..7) dark, 2 (8..9) green
        for i in range(8):
            states[i] = "charcoal"
        # 8 of 10 mobile (indices 10..17) dark, 2 (18..19) green
        for i in range(10, 18):
            states[i] = "charcoal"

    for i in range(20):
        d = Dot(c + np.array([inner_pos[i][0], inner_pos[i][1], 0.0]), radius=0.10)
        _set_dot_style(d, states[i], tagged=True, glow=0.8)
        inner_dots.add(d)

    # Extra mobile green dots starting just outside ring that swap with mobile dark dots
    mobile_ext_pos = []
    for k in range(10):
        a = (k / 10.0) * TAU + 0.15
        r = spot_r + 0.35 + 0.25 * (k % 2)
        mobile_ext_pos.append(np.array([r * np.cos(a), r * np.sin(a)]))
    mobile_ext_dots = VGroup(*[
        Dot(c + np.array([p[0], p[1], 0.0]), radius=0.10)
        for p in mobile_ext_pos
    ])
    for d in mobile_ext_dots:
        _set_dot_style(d, "green", tagged=True, glow=0.8)

    # Build anchor markers under the 10 still dots (indices 0..9)
    anchors = VGroup()
    for i in range(10):
        pos = c + np.array([inner_pos[i][0], inner_pos[i][1], 0.0]) + DOWN * 0.12
        sq = Square(side_length=0.12, stroke_width=0, fill_color=ANCHOR_AMBER, fill_opacity=0.95).rotate(PI / 4)
        sq.move_to(pos)
        anchors.add(sq)

    group = VGroup(outer_pool, outer_dots, mobile_ext_dots, inner_dots, ring)
    if show_anchors:
        group.add(anchors)

    state_dict = {
        "center": c,
        "cell_r": cell_r,
        "spot_r": spot_r,
        "inner_pos": np.array(inner_pos),
        "inner_states": states,
        "inner_dots": inner_dots,
        "outer_pos": np.array(outer_pos),
        "outer_dots": outer_dots,
        "ext_pos": np.array(mobile_ext_pos),
        "ext_dots": mobile_ext_dots,
        "anchors": anchors,
        "rng": np.random.default_rng(seed + 100),
    }

    # Pre-advance gentle wandering for pause/answer continuity
    for _ in range(recovered_steps):
        _step_predict_mobile(state_dict, 0.06, allow_exchange=True)

    return group, state_dict


def _step_predict_mobile(st, dt, allow_exchange=True):
    """Move only the 10 mobile inner dots and 10 mobile external dots; still dots never move."""
    rng = st["rng"]
    c = st["center"]
    spot_r = st["spot_r"]
    cell_r = st["cell_r"]
    dt_c = min(dt, 0.08)
    sigma = 0.42 * np.sqrt(dt_c)

    # Mobile inner dots (indices 10..19)
    if allow_exchange:
        d_in = rng.normal(0.0, sigma, size=(10, 2))
        st["inner_pos"][10:20] += d_in
        # Keep inside outer cell
        norms = np.linalg.norm(st["inner_pos"][10:20], axis=1)
        lim = cell_r - 0.18
        bad = norms > lim
        if np.any(bad):
            st["inner_pos"][10:20][bad] *= (lim / norms[bad])[:, None]
        for i in range(10, 20):
            p = st["inner_pos"][i]
            st["inner_dots"][i].move_to(c + np.array([p[0], p[1], 0.0]))

        # Mobile external green dots drift in and out of the spot gently
        d_ex = rng.normal(0.0, sigma, size=(10, 2))
        st["ext_pos"] += d_ex
        en = np.linalg.norm(st["ext_pos"], axis=1)
        ebad = en > lim
        if np.any(ebad):
            st["ext_pos"][ebad] *= (lim / en[ebad])[:, None]
        for i in range(10):
            p = st["ext_pos"][i]
            st["ext_dots"][i].move_to(c + np.array([p[0], p[1], 0.0]))

    # Gentle drift on background outer pool dots (purely outside the spot)
    d_bg = rng.normal(0.0, 0.18 * np.sqrt(dt_c), size=st["outer_pos"].shape)
    st["outer_pos"] += d_bg
    bn = np.linalg.norm(st["outer_pos"], axis=1)
    too_in = bn < spot_r + 0.18
    too_out = bn > cell_r - 0.16
    if np.any(too_in):
        st["outer_pos"][too_in] *= ((spot_r + 0.18) / np.maximum(bn[too_in], 1e-6))[:, None]
    if np.any(too_out):
        st["outer_pos"][too_out] *= ((cell_r - 0.16) / bn[too_out])[:, None]
    for i, p in enumerate(st["outer_pos"]):
        st["outer_dots"][i].move_to(c + np.array([p[0], p[1], 0.0]))


def attach_predict_updater(group, st, allow_exchange_ref=None):
    def _upd(mob, dt):
        allow = True if allow_exchange_ref is None else allow_exchange_ref[0]
        _step_predict_mobile(st, dt, allow_exchange=allow)
    group.add_updater(_upd)
    return group


# =============================================================================
# Scene 00: Hook (no level badge, per TASK.md ladder rules)
# =============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        cell_center = np.array([-0.55, 0.0, 0.0])
        cell_r = 2.65
        # Layered smooth green glow — no individual dots, no shimmer filler
        cell = VGroup(
            Circle(radius=cell_r * 1.07, stroke_width=0, fill_color=FLUOR_GREEN, fill_opacity=0.07).move_to(cell_center),
            Circle(radius=cell_r, stroke_color=TEXT, stroke_width=3.2, fill_color=FLUOR_GREEN, fill_opacity=0.32).move_to(cell_center),
            Circle(radius=cell_r * 0.78, stroke_width=0, fill_color=FLUOR_GREEN, fill_opacity=0.20).move_to(cell_center),
            Circle(radius=cell_r * 0.48, stroke_width=0, fill_color=FLUOR_GREEN, fill_opacity=0.14).move_to(cell_center),
        )
        cell.scale(0.88)
        tag = scope_tag("schematic")
        self.add(tag)

        # Microscope focus-in settles as the narrator opens
        self.play(FadeIn(cell, scale=0.92), run_time=1.0)
        self.play(cell.animate.scale(1.0 / 0.88), run_time=1.7, rate_func=smooth)

        self.at("how can scientists tell")
        q_circle = Circle(radius=0.68, stroke_color=TEXT, stroke_width=3.5, fill_color=BG, fill_opacity=0.85)
        q_text = T("?", size=54, color=TEXT, weight=BOLD).move_to(q_circle)
        q_badge = VGroup(q_circle, q_text).move_to([3.35, 0.35, 0])
        self.play(FadeIn(q_badge, scale=0.8), run_time=0.55)

        self.at("moving or stuck")
        ring = spot_ring(cell_center, 0.92, stroke_width=3.4)
        self.play(Create(ring), run_time=0.75)

        self.finish()


# =============================================================================
# Scene 01: Title Card
# =============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "FRAP, From Dark Spot to Exchange"


# =============================================================================
# Scene 02: Grade 7 Analogy (lantern pond)
# =============================================================================
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        pond_c = np.array([0.45, -0.42, 0.0])
        pw, ph = 8.4, 4.7
        spot_r = 1.15

        # Start with the hook's smooth green cell glow
        cell_start = schematic_cell(pond_c, 2.35, glow_opacity=0.38, stroke_width=3.0)
        self.add(badge, tag, cell_start)

        self.at("fluorescence recovery")
        header = T("FRAP = fluorescence recovery after photobleaching", size=28, color=TEXT, weight=BOLD)
        fit(header, max_w=8.6)
        header.move_to([1.05, 2.95, 0])
        self.play(FadeIn(header, shift=DOWN * 0.12), run_time=0.65)

        self.at("picture drifting green")
        pond = RoundedRectangle(corner_radius=0.38, width=pw, height=ph,
                                stroke_color=CHARCOAL_EDGE, stroke_width=2.8,
                                fill_color=BG, fill_opacity=0.92).move_to(pond_c)
        lanterns = BrownianField(
            pond_c, n=96, seed=2, shape="rect", half_w=pw / 2, half_h=ph / 2,
            dot_r=0.14, speed=0.62, state="green", tagged=False, margin=0.22,
        )
        lanterns.attach_updater()
        self.play(ReplacementTransform(cell_start, pond), FadeIn(lanterns.dots), run_time=0.9)

        self.at("hiding their motion")
        # Thin white outlines flicker on around lanterns to reveal random drift, then fade off
        outlines = VGroup(*[
            Circle(radius=0.19, stroke_color=TEXT, stroke_width=1.6, fill_opacity=0).move_to(d.get_center())
            for d in lanterns.dots
        ])
        outlines.layout_ok = True

        def _follow(mob):
            for c_mob, d_mob in zip(mob, lanterns.dots):
                c_mob.move_to(d_mob.get_center())

        outlines.add_updater(_follow)
        self.play(FadeIn(outlines), run_time=0.35)
        self.wait(0.75)
        self.play(FadeOut(outlines), run_time=0.45)
        outlines.clear_updaters()

        self.at("switch off the ones")
        ring = spot_ring(pond_c, spot_r, stroke_width=3.2)
        self.play(Create(ring), run_time=0.45)
        lanterns.bleach_circle(pond_c, spot_r)
        lbl_spot = T("dark spot", size=28, color=TEXT).next_to(pond, DOWN, buff=0.18)
        self.play(FadeIn(lbl_spot), run_time=0.35)

        self.at("relighting the circle")
        lbl_relight = T("relighting", size=28, color=FLUOR_GREEN).move_to(lbl_spot)
        self.play(swap(lbl_spot, lbl_relight, run_time=0.55))

        self.finish()


# =============================================================================
# Scene 03: High school — Bleach
# =============================================================================
class S03HsBleach(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # Starts on Grade 7 so hop to High school is visible
        tag = scope_tag("schematic")
        cell_c = np.array([-0.55, -0.25, 0.0])
        cell_r = 2.55
        spot_r = 1.05

        cell = schematic_cell(cell_c, cell_r, glow_opacity=0.05, stroke_color=TEXT, stroke_width=3.0)
        dots = BrownianField(
            cell_c, n=72, seed=3, shape="circle", radius=cell_r,
            dot_r=0.115, speed=0.52, state="gray", tagged=False, margin=0.19,
        )
        dots.attach_updater()
        self.add(badge, tag, cell, dots.dots)

        self.at("first attach a")
        hop_badge(self, badge, 1, run_time=0.62)
        dots.set_all_state("green", tagged=True, glow=0.35)
        lbl_tag = T("fluorescent tag", size=28, color=FLUOR_GREEN).move_to([4.05, 1.35, 0])
        self.play(FadeIn(lbl_tag, shift=LEFT * 0.12), run_time=0.55)

        self.at("absorbs blue light")
        wash = Circle(radius=cell_r, stroke_width=0, fill_color=LASER_CYAN, fill_opacity=0.18).move_to(cell_c)
        wash.layout_ok = True
        dots.set_all_state("green", tagged=True, glow=1.0)
        arr_in = Arrow([3.2, 0.55, 0], [3.95, -0.05, 0], color=LASER_CYAN, stroke_width=5, buff=0.05)
        arr_out = Arrow([4.05, -0.05, 0], [4.85, 0.55, 0], color=FLUOR_GREEN, stroke_width=5, buff=0.05)
        lbl_io = T("blue in, green out", size=28, color=TEXT).move_to([4.05, -0.65, 0])
        io_group = VGroup(arr_in, arr_out, lbl_io)
        self.play(FadeIn(wash), FadeIn(io_group), run_time=0.55)
        self.play(cell[0].animate.set_fill(FLUOR_GREEN, opacity=0.22), run_time=0.6)

        self.at("a strong laser")
        ring = spot_ring(cell_c, spot_r, stroke_width=3.2)
        beam = laser_beam(cell_c, spot_r, start_offset=(2.3, 3.6))
        self.play(FadeOut(lbl_tag), FadeOut(io_group), Create(ring), run_time=0.45)
        self.play(FadeIn(beam), run_time=0.25)

        self.at("photobleaches one spot")
        dots.bleach_circle(cell_c, spot_r)
        lbl_bleach = T("photobleached", size=28, color=TEXT).move_to([4.05, 0.25, 0])
        self.play(FadeOut(beam), FadeOut(wash), FadeIn(lbl_bleach), run_time=0.45)

        self.at("the molecules stay")
        # Emphasize that dark-tagged molecules remain present and keep drifting
        lbl_stay = T("molecules stay dark", size=28, color=CHARCOAL_EDGE).move_to([4.05, 0.25, 0])
        self.play(swap(lbl_bleach, lbl_stay, run_time=0.55))

        self.finish()


# =============================================================================
# Scene 04: High school — Recover & Speed Comparison
# =============================================================================
class S04HsRecover(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        cell_c = np.array([-0.85, -0.25, 0.0])
        cell_r = 2.55
        spot_r = 0.98

        cell = schematic_cell(cell_c, cell_r, glow_opacity=0.14, stroke_color=TEXT, stroke_width=3.0)
        dots = BrownianField(
            cell_c, n=120, seed=14, shape="circle", radius=cell_r,
            dot_r=0.095, speed=0.26, state="green", tagged=True, margin=0.18,
        )
        dots.bleach_circle(cell_c, spot_r)
        ring = spot_ring(cell_c, spot_r, stroke_width=3.2)

        level_t = ValueTracker(dots.green_fraction_in_circle(cell_c, spot_r))
        gauge = brightness_bar(level_t, bottom_center=[3.25, -1.75], height=3.1, width=0.48, label="brightness")
        g_100 = M("100%", size=22, color=TEXT).next_to(gauge.frame.get_corner(UR), RIGHT, buff=0.14).align_to(gauge.frame, UP)
        g_0 = M("0%", size=22, color=TEXT).next_to(gauge.frame.get_corner(DR), RIGHT, buff=0.14).align_to(gauge.frame, DOWN)
        gauge_ticks = VGroup(g_100, g_0)

        def _sync_gauge(mob, dt):
            dots.step(dt)
            frac = dots.green_fraction_in_circle(cell_c, spot_r)
            cur = level_t.get_value()
            # Tightly follow the exact live green fraction inside the spot
            level_t.set_value(cur + (frac - cur) * min(1.0, dt * 8.0))

        dots.dots.add_updater(_sync_gauge)
        self.add(badge, tag, cell, dots.dots, ring, gauge, gauge_ticks)

        self.at("gentle light")
        wash = Circle(radius=cell_r, stroke_width=0, fill_color=LASER_CYAN, fill_opacity=0.14).move_to(cell_c)
        wash.layout_ok = True
        self.play(FadeIn(wash), run_time=0.45)
        self.play(FadeOut(wash), run_time=0.65)

        self.at("diffusion")
        lbl_diff = T("diffusion", size=30, color=FLUOR_GREEN, weight=BOLD).move_to([3.25, -2.35, 0])
        self.play(FadeIn(lbl_diff, shift=UP * 0.1), run_time=0.55)

        self.at("faster diffusion refills")
        dots.dots.clear_updaters()
        self.play(FadeOut(VGroup(cell, dots.dots, ring, gauge, gauge_ticks, lbl_diff)), run_time=0.4)

        # Two equal-sized circles: slower (left) vs faster (right) from start of bleach
        lc = np.array([-2.95, -0.20, 0.0])
        rc = np.array([2.95, -0.20, 0.0])
        small_r = 1.78
        small_spot = 0.78

        l_cell = schematic_cell(lc, small_r, glow_opacity=0.14)
        r_cell = schematic_cell(rc, small_r, glow_opacity=0.14)
        l_dots = BrownianField(lc, n=52, seed=41, shape="circle", radius=small_r,
                               dot_r=0.095, speed=0.30, state="green", tagged=True, margin=0.16)
        r_dots = BrownianField(rc, n=52, seed=42, shape="circle", radius=small_r,
                               dot_r=0.095, speed=1.15, state="green", tagged=True, margin=0.16)
        l_dots.bleach_circle(lc, small_spot)
        r_dots.bleach_circle(rc, small_spot)
        l_ring = spot_ring(lc, small_spot, stroke_width=2.8)
        r_ring = spot_ring(rc, small_spot, stroke_width=2.8)
        l_lbl = T("slower diffusion", size=28, color=TEXT).next_to(l_cell, DOWN, buff=0.22)
        r_lbl = T("faster diffusion", size=28, color=FLUOR_GREEN).next_to(r_cell, DOWN, buff=0.22)

        l_dots.attach_updater()
        r_dots.attach_updater()
        self.play(
            FadeIn(VGroup(l_cell, l_dots.dots, l_ring, l_lbl)),
            FadeIn(VGroup(r_cell, r_dots.dots, r_ring, r_lbl)),
            run_time=0.55,
        )

        self.finish()


# =============================================================================
# Scene 05: High school — Uses (three quick labeled schematic objects)
# =============================================================================
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        cell_c = np.array([-4.55, -0.45, 0.0])
        cell_r = 1.45
        spot_r = 0.60
        cell = schematic_cell(cell_c, cell_r, glow_opacity=0.14)
        dots = BrownianField(cell_c, n=32, seed=5, shape="circle", radius=cell_r,
                             dot_r=0.085, speed=0.55, state="green", tagged=True, margin=0.14)
        dots.bleach_circle(cell_c, spot_r)
        dots.attach_updater()
        ring = spot_ring(cell_c, spot_r, stroke_width=2.6)
        self.add(badge, tag, cell, dots.dots, ring)

        # 1. Cell biologist: glowing lipid bilayer ribbon with drifting GREEN dots
        self.at("cell biologists")
        cx1 = -1.25
        top_mem = Line([cx1 - 1.15, 0.15, 0], [cx1 + 1.15, 0.15, 0], color=TEXT, stroke_width=4)
        bot_mem = Line([cx1 - 1.15, -0.35, 0], [cx1 + 1.15, -0.35, 0], color=TEXT, stroke_width=4)
        mem_dots = VGroup(*[
            Dot([cx1 + dx, -0.10, 0], radius=0.10, color=FLUOR_GREEN)
            for dx in (-0.82, -0.32, 0.25, 0.78)
        ])
        mem_t = ValueTracker(0.0)
        base_dxs = [-0.82, -0.32, 0.25, 0.78]

        def _upd_mem(mob, dt):
            mem_t.increment_value(dt)
            tv = mem_t.get_value()
            for i, d in enumerate(mob):
                d.move_to([cx1 + base_dxs[i] + 0.18 * np.sin(tv * 1.4 + i * 1.3), -0.10, 0])

        mem_dots.add_updater(_upd_mem)
        lbl1 = T("cell biologist", size=26, color=TEXT).move_to([cx1, -1.10, 0])
        g1 = VGroup(top_mem, bot_mem, mem_dots, lbl1)
        self.play(FadeIn(g1, shift=UP * 0.12), run_time=0.45)

        # 2. Neuroscientist: schematic synapse cleft with moving GREEN receptor dots
        self.at("neuroscientists")
        cx2 = 1.65
        pre = Arc(radius=0.85, start_angle=-PI * 0.42, angle=PI * 0.84, stroke_color=TEXT, stroke_width=4).move_to([cx2 - 0.65, -0.10, 0])
        post = Arc(radius=0.85, start_angle=PI * 0.58, angle=PI * 0.84, stroke_color=TEXT, stroke_width=4).move_to([cx2 + 0.65, -0.10, 0])
        rec_dots = VGroup(*[Dot([cx2 + 0.22, y, 0], radius=0.095, color=FLUOR_GREEN) for y in (-0.52, -0.10, 0.34)])
        rec_t = ValueTracker(0.0)
        base_ys = [-0.52, -0.10, 0.34]

        def _upd_rec(mob, dt):
            rec_t.increment_value(dt)
            tv = rec_t.get_value()
            for i, d in enumerate(mob):
                d.move_to([cx2 + 0.22, base_ys[i] + 0.14 * np.sin(tv * 1.7 + i * 1.8), 0])

        rec_dots.add_updater(_upd_rec)
        lbl2 = T("neuroscientist", size=26, color=TEXT).move_to([cx2, -1.10, 0])
        g2 = VGroup(pre, post, rec_dots, lbl2)
        self.play(FadeIn(g2, shift=UP * 0.12), run_time=0.45)

        # 3. Plant biologist: two plant cell walls linked by narrow channels with GREEN glow crossing
        self.at("plant biologists")
        cx3 = 4.55
        w_left = RoundedRectangle(corner_radius=0.10, width=0.92, height=1.25, stroke_color=TEXT, stroke_width=4,
                                  fill_color=FLUOR_GREEN, fill_opacity=0.22).move_to([cx3 - 0.62, -0.10, 0])
        w_right = RoundedRectangle(corner_radius=0.10, width=0.92, height=1.25, stroke_color=TEXT, stroke_width=4,
                                   fill_color=FLUOR_GREEN, fill_opacity=0.06).move_to([cx3 + 0.62, -0.10, 0])
        ch1 = Line([cx3 - 0.18, 0.12, 0], [cx3 + 0.18, 0.12, 0], color=FLUOR_GREEN, stroke_width=6)
        ch2 = Line([cx3 - 0.18, -0.32, 0], [cx3 + 0.18, -0.32, 0], color=FLUOR_GREEN, stroke_width=6)
        mover1 = Dot([cx3 - 0.4, 0.12, 0], radius=0.085, color=FLUOR_GREEN)
        mover2 = Dot([cx3 - 0.4, -0.32, 0], radius=0.085, color=FLUOR_GREEN)
        movers = VGroup(mover1, mover2)
        pl_t = ValueTracker(0.0)

        def _upd_pl(mob, dt):
            pl_t.increment_value(dt)
            frac = (pl_t.get_value() * 0.65) % 1.0
            mob[0].move_to([cx3 - 0.55 + 1.10 * frac, 0.12, 0])
            mob[1].move_to([cx3 - 0.55 + 1.10 * ((frac + 0.5) % 1.0), -0.32, 0])

        movers.add_updater(_upd_pl)
        lbl3 = T("plant biologist", size=26, color=TEXT).move_to([cx3, -1.10, 0])
        g3 = VGroup(w_left, w_right, ch1, ch2, movers, lbl3)
        self.play(FadeIn(g3, shift=UP * 0.12), run_time=0.45)

        self.finish()


# =============================================================================
# Scene 06: College — FRAP Curve
# =============================================================================
class S06ColCurve(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # Starts on High school, hops to College on "how do you"
        tag = scope_tag("schematic")

        cell_c = np.array([-4.25, -0.45, 0.0])
        cell_r = 1.65
        spot_r = 0.66
        cell = schematic_cell(cell_c, cell_r, glow_opacity=0.14)
        dots = BrownianField(cell_c, n=44, seed=6, shape="circle", radius=cell_r,
                             dot_r=0.09, speed=0.60, state="green", tagged=True, margin=0.15)
        dots.attach_updater()
        ring = spot_ring(cell_c, spot_r, stroke_width=2.8)

        P = Plot(
            box=(-1.15, 5.95, -1.55, 2.25),
            xr=(0, 10), yr=(0, 108),
            xticks=(),
            yticks=[(0, "0%"), (50, "50%"), (100, "100%")],
            xlabel="time", ylabel="spot brightness",
            color=TEXT, size=24, label_size=28, stroke=3,
        )
        t_tr = ValueTracker(1.2)
        fn = lambda t: frap_curve_fn(t, t_bleach=2.0, f_min=20.0, f_max=76.0, tau=1.8)
        live = P.live_curve(fn, t_tr, color=FLUOR_GREEN, width=6)
        dot = P.dot(lambda: t_tr.get_value(), lambda: fn(t_tr.get_value()), color=FLUOR_GREEN, ring=TEXT, radius=0.10)

        self.add(badge, tag, cell, dots.dots, ring, P, live, dot)

        self.at("how do you")
        hop_badge(self, badge, 2, run_time=0.62)

        self.at("plot spot brightness")
        self.play(t_tr.animate.set_value(1.98), run_time=1.3, rate_func=linear)

        self.at("drops at the bleach")
        flash = Circle(radius=spot_r, stroke_width=0, fill_color=LASER_CYAN, fill_opacity=0.65).move_to(cell_c)
        flash.layout_ok = True
        self.play(FadeIn(flash), run_time=0.12)
        dots.bleach_circle(cell_c, spot_r)
        self.play(FadeOut(flash), t_tr.animate.set_value(2.05), run_time=0.28, rate_func=linear)

        self.at("climbs then levels off")
        self.play(t_tr.animate.set_value(9.6), run_time=3.1, rate_func=linear)

        self.at("climb speed")
        # Short white arrow running along the rising part of the curve
        p0 = P.pt(2.35, fn(2.35))
        p1 = P.pt(4.15, fn(4.15))
        arr = Arrow(p0 + LEFT * 0.12 + UP * 0.18, p1 + LEFT * 0.12 + UP * 0.18,
                    color=TEXT, stroke_width=4.5, buff=0.04)
        lbl_speed = T("recovery speed", size=28, color=TEXT).move_to(P.pt(6.2, 99))
        lbl_model = T("model → diffusion rate", size=26, color=TEXT).next_to(lbl_speed, DOWN, buff=0.14)
        self.play(GrowArrow(arr), FadeIn(lbl_speed), run_time=0.55)
        self.play(FadeIn(lbl_model), run_time=0.45)

        self.finish()


# =============================================================================
# Scene 06b: College — Mobile Fraction Formula
# =============================================================================
class S06bColFraction(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        cell_c = np.array([-4.25, -0.45, 0.0])
        cell_r = 1.65
        spot_r = 0.62
        cell = schematic_cell(cell_c, cell_r, glow_opacity=0.16)
        dots = BrownianField(cell_c, n=48, seed=62, shape="circle", radius=cell_r,
                             dot_r=0.085, speed=0.52, state="green", tagged=True, margin=0.14)
        dots.bleach_circle(cell_c, spot_r)
        dots.attach_updater()
        ring = spot_ring(cell_c, spot_r, stroke_width=2.8)

        P = Plot(
            box=(-1.15, 5.95, -1.25, 2.35),
            xr=(0, 10), yr=(0, 108),
            xticks=(),
            yticks=[(0, "0%"), (100, "100%")],
            xlabel="time", ylabel="spot brightness",
            color=TEXT, size=24, label_size=28, stroke=3,
        )
        fn = lambda t: frap_curve_fn(t, t_bleach=2.0, f_min=20.0, f_max=76.0, tau=1.8)
        curve = P.curve(fn, color=FLUOR_GREEN, width=6, n=220)
        self.add(badge, tag, cell, dots.dots, ring, P, curve)

        self.at("spot is tiny")
        tiny_r = 0.28
        tiny_ring = spot_ring(cell_c, tiny_r, stroke_width=2.6)
        big_cell = schematic_cell(cell_c, 1.92, glow_opacity=0.22)
        self.play(
            ReplacementTransform(ring, tiny_ring),
            ReplacementTransform(cell, big_cell),
            run_time=0.8,
        )

        self.at("unbleached pool")
        lbl_pool = T("unbleached pool", size=26, color=FLUOR_GREEN).next_to(big_cell, DOWN, buff=0.20)
        self.play(FadeIn(lbl_pool), run_time=0.45)

        self.at("gained back")
        # Green bracket from lowest point (20) up to plateau (76)
        x_gain = P.pt(9.2, 0)[0]
        p_g0 = np.array([x_gain, P.pt(0, 20)[1], 0])
        p_g1 = np.array([x_gain, P.pt(0, 76)[1], 0])
        br_gain = BraceBetweenPoints(p_g0, p_g1, direction=RIGHT, color=FLUOR_GREEN)
        lbl_gain = T("gained\nback", size=26, color=FLUOR_GREEN, line_spacing=0.85).next_to(br_gain, RIGHT, buff=0.14)
        # Ensure label stays inside frame
        if lbl_gain.get_right()[0] > 6.45:
            br_gain = BraceBetweenPoints(P.pt(7.2, 20), P.pt(7.2, 76), direction=RIGHT, color=FLUOR_GREEN)
            lbl_gain.next_to(br_gain, RIGHT, buff=0.14)
        self.play(Create(br_gain), FadeIn(lbl_gain), run_time=0.55)

        self.at("brightness lost")
        # White bracket from pre-bleach (100) down to lowest point (20)
        x_lost = P.pt(2.0, 0)[0]
        br_lost = BraceBetweenPoints(np.array([x_lost, P.pt(0, 20)[1], 0]),
                                     np.array([x_lost, P.pt(0, 100)[1], 0]),
                                     direction=LEFT, color=TEXT)
        lbl_lost = T("lost", size=28, color=TEXT).next_to(br_lost, LEFT, buff=0.14)
        self.play(Create(br_lost), FadeIn(lbl_lost), run_time=0.55)

        self.at("mobile fraction")
        formula = T("mobile fraction = gained back ÷ lost", size=30, color=TEXT, weight=BOLD)
        formula.move_to([2.2, -2.55, 0])
        self.play(FadeIn(formula, shift=UP * 0.12), run_time=0.6)

        self.finish()


# =============================================================================
# Scene 07: College — Predict (100% -> 20% -> 60%)
# =============================================================================
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        cell_group, st = build_predict_cell(center=(-3.55, -0.50), cell_r=2.05, spot_r=1.08, seed=7, bleached=False)
        allow_ex = [False]
        attach_predict_updater(cell_group, st, allow_ex)

        P = Plot(
            box=(-0.45, 5.95, -1.15, 2.35),
            xr=(0, 10), yr=(0, 108),
            xticks=(), yticks=(),
            xlabel="time", ylabel="spot brightness",
            color=TEXT, size=24, label_size=26, stroke=3,
        )
        t_tr = ValueTracker(1.2)
        fn = lambda t: frap_curve_fn(t, t_bleach=2.0, f_min=20.0, f_max=60.0, tau=1.8)
        live = P.live_curve(fn, t_tr, color=FLUOR_GREEN, width=6)
        dot = P.dot(lambda: t_tr.get_value(), lambda: fn(t_tr.get_value()), color=FLUOR_GREEN, ring=TEXT, radius=0.10)

        formula = T("mobile fraction = gained back ÷ lost", size=28, color=TEXT).move_to([2.0, -2.15, 0])
        self.add(badge, tag, cell_group, P, live, dot, formula)

        self.at("starts at 100")
        tk_100 = Line(P.pt(0, 100), P.pt(0, 100) + LEFT * 0.12, color=TEXT, stroke_width=3)
        lbl_100 = M("100%", size=26, color=TEXT).next_to(tk_100, LEFT, buff=0.10)
        self.play(Create(tk_100), FadeIn(lbl_100), t_tr.animate.set_value(1.98), run_time=1.0, rate_func=linear)

        self.at("bleaches to 20")
        flash = Circle(radius=1.08, stroke_width=0, fill_color=LASER_CYAN, fill_opacity=0.65).move_to([-3.55, -0.50, 0])
        flash.layout_ok = True
        self.play(FadeIn(flash), run_time=0.12)
        # Exactly 16 of 20 turn charcoal: 8 still (0..7), 8 mobile (10..17)
        for i in list(range(8)) + list(range(10, 18)):
            st["inner_states"][i] = "charcoal"
            _set_dot_style(st["inner_dots"][i], "charcoal", tagged=True, glow=0.8)
        allow_ex[0] = True
        tk_20 = Line(P.pt(0, 20), P.pt(0, 20) + LEFT * 0.12, color=TEXT, stroke_width=3)
        lbl_20 = M("20%", size=26, color=TEXT).next_to(tk_20, LEFT, buff=0.10)
        self.play(FadeOut(flash), t_tr.animate.set_value(2.05), Create(tk_20), FadeIn(lbl_20), run_time=0.45)

        self.at("levels off at 60")
        guide_60 = DashedLine(P.pt(0, 60), P.pt(10, 60), color=TEXT, stroke_width=2.5, dash_length=0.15)
        tk_60 = Line(P.pt(0, 60), P.pt(0, 60) + LEFT * 0.12, color=TEXT, stroke_width=3)
        lbl_60 = M("60%", size=26, color=TEXT).next_to(tk_60, LEFT, buff=0.10)
        self.play(Create(guide_60), Create(tk_60), FadeIn(lbl_60), t_tr.animate.set_value(9.6), run_time=2.4, rate_func=linear)

        self.at("what is the mobile")
        q = question_card("What is the mobile fraction?", y=-3.05, color=GOLD, size=30, max_w=9.8)
        self.play(FadeIn(q.question, shift=UP * 0.1), run_time=0.45)

        self.finish()


# =============================================================================
# Scene 08: Silent Predict Pause (4.5 s)
# =============================================================================
class S08Pause(PredictPause):
    QUESTION = "What is the mobile fraction?"
    SECONDS = 4.5
    CARD = {"y": -3.05, "size": 30, "max_w": 9.8}
    RING_AT = (5.95, -2.30, 0)

    def backdrop(self):
        tag = scope_tag("schematic")
        cell_group, st = build_predict_cell(center=(-3.55, -0.50), cell_r=2.05, spot_r=1.08,
                                            seed=7, bleached=True, recovered_steps=40)
        attach_predict_updater(cell_group, st, [True])

        P = Plot(
            box=(-0.45, 5.95, -1.15, 2.35),
            xr=(0, 10), yr=(0, 108),
            xticks=(),
            yticks=[(20, "20%"), (60, "60%"), (100, "100%")],
            xlabel="time", ylabel="spot brightness",
            color=TEXT, size=26, label_size=26, stroke=3,
        )
        fn = lambda t: frap_curve_fn(t, t_bleach=2.0, f_min=20.0, f_max=60.0, tau=1.8)
        curve = P.curve(fn, x0=0, x1=9.6, color=FLUOR_GREEN, width=6, n=220)
        guide_60 = DashedLine(P.pt(0, 60), P.pt(10, 60), color=TEXT, stroke_width=2.5, dash_length=0.15)
        dot = Dot(P.pt(9.6, fn(9.6)), radius=0.10, color=FLUOR_GREEN, stroke_color=TEXT, stroke_width=3)
        formula = T("mobile fraction = gained back ÷ lost", size=28, color=TEXT).move_to([2.0, -2.15, 0])
        return VGroup(tag, cell_group, P, guide_60, curve, dot, formula)


# =============================================================================
# Scene 09: College — Answer (50%, not 60%, and amber anchors)
# =============================================================================
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        cell_group, st = build_predict_cell(center=(-3.55, -0.50), cell_r=2.05, spot_r=1.08,
                                            seed=7, bleached=True, recovered_steps=90, show_anchors=False)
        attach_predict_updater(cell_group, st, [True])

        P = Plot(
            box=(-0.45, 5.95, -1.15, 2.35),
            xr=(0, 10), yr=(0, 108),
            xticks=(),
            yticks=[(20, "20%"), (60, "60%"), (100, "100%")],
            xlabel="time", ylabel="spot brightness",
            color=TEXT, size=26, label_size=26, stroke=3,
        )
        fn = lambda t: frap_curve_fn(t, t_bleach=2.0, f_min=20.0, f_max=60.0, tau=1.8)
        curve = P.curve(fn, x0=0, x1=9.6, color=FLUOR_GREEN, width=6, n=220)
        guide_60 = DashedLine(P.pt(0, 60), P.pt(10, 60), color=TEXT, stroke_width=2.5, dash_length=0.15)
        dot = Dot(P.pt(9.6, fn(9.6)), radius=0.10, color=FLUOR_GREEN, stroke_color=TEXT, stroke_width=3)
        self.add(badge, tag, cell_group, P, guide_60, curve, dot)

        self.at("50 not 60")
        wrong_tag = M("60%?", size=30, color=FAIL_CORAL).next_to(P.pt(8.6, 60), UP, buff=0.20)
        strike = Line(wrong_tag.get_corner(DL) + LEFT * 0.08, wrong_tag.get_corner(UR) + RIGHT * 0.08,
                      color=FAIL_CORAL, stroke_width=4.5)
        strike.layout_ok = True  # intentional strikethrough over wrong guess "60%?"
        self.play(FadeIn(wrong_tag), run_time=0.25)
        self.play(Create(strike), run_time=0.35)
        self.wait(0.6)
        self.play(FadeOut(VGroup(wrong_tag, strike)), run_time=0.35)

        self.at("100 minus 20")
        br_lost = BraceBetweenPoints(P.pt(2.0, 20), P.pt(2.0, 100), direction=LEFT, color=TEXT)
        eq1 = M("lost = 100 − 20 = 80", size=30, color=TEXT).move_to([2.65, -2.45, 0])
        self.play(Create(br_lost), FadeIn(eq1), run_time=0.55)

        self.at("60 minus 20")
        br_gain = BraceBetweenPoints(P.pt(7.8, 20), P.pt(7.8, 60), direction=RIGHT, color=FLUOR_GREEN)
        eq2 = M("gained back = 60 − 20 = 40", size=30, color=FLUOR_GREEN).move_to([2.65, -2.45, 0])
        self.play(Create(br_gain), swap(eq1, eq2, run_time=0.55))

        self.at("40 divided by 80")
        eq3 = M("40 ÷ 80 = 50% mobile", size=32, color=GOLD).move_to([2.65, -2.45, 0])
        self.play(swap(eq2, eq3, run_time=0.55))

        self.at("often they are anchored")
        lbl_anc = T("anchored", size=28, color=ANCHOR_AMBER, weight=BOLD).next_to(cell_group, DOWN, buff=0.18)
        self.play(FadeIn(st["anchors"]), FadeIn(lbl_anc), run_time=0.65)

        self.finish()


# =============================================================================
# Scene 10: Graduate — Controls (unbleached neighbor, then fixed cell)
# =============================================================================
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # Starts on College, hops to Graduate on "what could fool"
        tag = scope_tag("schematic")

        # Panel 1: test cell (bleached spot) beside unbleached neighboring cell
        p1_title = T("unbleached neighbor", size=30, color=TEXT, weight=BOLD).move_to([2.35, 3.05, 0])
        tc_c = np.array([-4.95, -0.45, 0.0])
        nb_c = np.array([-2.35, -0.45, 0.0])
        cell_r1 = 1.05
        tc_spot = 0.44

        tc_cell = schematic_cell(tc_c, cell_r1, glow_opacity=0.20)
        tc_dots = BrownianField(tc_c, n=26, seed=101, shape="circle", radius=cell_r1,
                                dot_r=0.075, speed=0.40, state="green", tagged=True, margin=0.13)
        tc_dots.bleach_circle(tc_c, tc_spot)
        tc_ring = spot_ring(tc_c, tc_spot, stroke_width=2.4)
        tc_lbl = T("test cell", size=24, color=TEXT).move_to([tc_c[0], -1.82, 0])
        tc_dots.attach_updater()

        nb_cell = schematic_cell(nb_c, cell_r1, glow_opacity=0.22)
        nb_dots = BrownianField(nb_c, n=26, seed=10, shape="circle", radius=cell_r1,
                                dot_r=0.075, speed=0.40, state="green", tagged=True, margin=0.13)
        nb_lbl = T("neighbor", size=24, color=TEXT).move_to([nb_c[0], -1.82, 0])
        nb_dots.attach_updater()

        P1 = Plot(
            box=(-0.55, 5.95, -1.35, 2.15),
            xr=(0, 10), yr=(0, 108),
            xticks=(), yticks=[(0, "0%"), (50, "50%"), (100, "100%")],
            xlabel="time", ylabel="brightness",
            color=TEXT, size=24, label_size=26, stroke=3,
        )
        p1_group = VGroup(p1_title, tc_cell, tc_dots.dots, tc_ring, tc_lbl,
                          nb_cell, nb_dots.dots, nb_lbl, P1)
        self.add(badge, tag, p1_group)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.62)

        def _imaging_pulse(rt=0.45):
            w_tc = Circle(radius=cell_r1, stroke_width=0, fill_color=LASER_CYAN, fill_opacity=0.22).move_to(tc_c)
            w_nb = Circle(radius=cell_r1, stroke_width=0, fill_color=LASER_CYAN, fill_opacity=0.22).move_to(nb_c)
            w_tc.layout_ok = True
            w_nb.layout_ok = True
            self.play(FadeIn(w_tc), FadeIn(w_nb), run_time=rt * 0.45)
            self.play(FadeOut(w_tc), FadeOut(w_nb), run_time=rt * 0.55)

        self.at("imaging light")
        _imaging_pulse(0.65)

        self.at("unbleached neighboring cell")
        t_nb = ValueTracker(0.5)
        steady_fn = lambda t: 100.0
        fade_frac = lambda t: np.exp(-0.08 * t)
        fade_fn = lambda t: 100.0 * fade_frac(t)
        true_test_fn = lambda t: 100.0 if t < 2.0 else 20.0 + 48.0 * (1.0 - np.exp(-(t - 2.0) / 1.8))
        raw_test_fn = lambda t: true_test_fn(t) * fade_frac(t)

        steady_curve = P1.live_curve(steady_fn, t_nb, color=FLUOR_GREEN, width=5)
        lbl_steady = T("expected: steady", size=24, color=FLUOR_GREEN).next_to(P1.pt(6.8, 100), UP, buff=0.18)
        self.play(FadeIn(steady_curve), FadeIn(lbl_steady), t_nb.animate.set_value(9.6), run_time=1.35, rate_func=linear)
        _imaging_pulse(0.50)

        self.at("if it fades")
        fade_t = ValueTracker(0.0)

        def _sync_fade_curve():
            x1 = max(0.15, fade_t.get_value())
            return DashedVMobject(P1.curve(fade_fn, x0=0, x1=x1, color=FAIL_CORAL, width=5), num_dashes=max(2, int(x1 * 3)))

        fade_curve = always_redraw(_sync_fade_curve)
        raw_test_curve = P1.curve(raw_test_fn, x0=0, x1=9.6, color=FLUOR_GREEN, width=3.5)
        raw_test_curve.set_stroke(opacity=0.65)
        lbl_fade = T("fades", size=24, color=FAIL_CORAL).next_to(P1.pt(9.0, fade_fn(9.0)), UP, buff=0.18)
        lbl_raw = T("test cell", size=22, color=FLUOR_GREEN).move_to(P1.pt(8.8, raw_test_fn(8.8) - 10))

        def _dim_neighbor(mob):
            f = float(np.clip(fade_frac(fade_t.get_value()), 0.35, 1.0))
            dim = f ** 1.35
            nb_cell[0].set_fill(FLUOR_GREEN, opacity=0.22 * dim)
            nb_cell[1].set_fill(FLUOR_GREEN, opacity=0.10 * dim)
            for d in nb_dots.dots:
                d.set_fill(FLUOR_GREEN, opacity=max(0.18, dim))
                d.set_stroke(FLUOR_GREEN, opacity=max(0.08, 0.65 * dim))
            # Test cell also suffers the same gentle imaging fade
            tc_cell[0].set_fill(FLUOR_GREEN, opacity=0.20 * (0.55 + 0.45 * dim))
            for i, d in enumerate(tc_dots.dots):
                if tc_dots.states[i] == "green":
                    d.set_fill(FLUOR_GREEN, opacity=max(0.32, dim))
                    d.set_stroke(FLUOR_GREEN, opacity=max(0.15, 0.65 * dim))

        nb_cell.add_updater(_dim_neighbor)
        self.add(fade_curve)
        self.play(
            fade_t.animate.set_value(9.6),
            FadeIn(raw_test_curve),
            FadeIn(lbl_raw),
            FadeIn(lbl_fade),
            run_time=0.80,
            rate_func=linear,
        )
        nb_cell.clear_updaters()

        self.at("correct for that")
        corr_curve = P1.curve(true_test_fn, x0=0, x1=9.6, color=TEXT, width=4.5)
        corr_arrow = Arrow(
            P1.pt(5.0, raw_test_fn(5.0)) + UP * 0.08,
            P1.pt(5.0, true_test_fn(5.0)) + DOWN * 0.08,
            color=TEXT, stroke_width=4.0, buff=0.04,
        )
        lbl_corr = T("divide by neighbor's fraction left", size=26, color=TEXT).move_to([2.65, -2.55, 0])
        self.play(
            Create(corr_curve),
            GrowArrow(corr_arrow),
            FadeIn(lbl_corr),
            FadeOut(lbl_raw),
            run_time=0.35,
        )

        # Panel 2: fixed cell control
        self.at("fixed cell's")
        tc_dots.dots.clear_updaters()
        nb_dots.dots.clear_updaters()
        self.play(
            FadeOut(VGroup(p1_group, steady_curve, lbl_steady, fade_curve,
                           raw_test_curve, corr_curve, lbl_fade, corr_arrow, lbl_corr)),
            run_time=0.35,
        )

        p2_title = T("fixed cell", size=30, color=TEXT, weight=BOLD).move_to([2.35, 3.05, 0])
        fx_c = np.array([-3.75, -0.45, 0.0])
        fx_r = 1.65
        fx_spot = 0.72
        fx_cell = schematic_cell(fx_c, fx_r, glow_opacity=0.10, stroke_color=ANCHOR_AMBER)
        fx_dots = BrownianField(fx_c, n=42, seed=11, shape="circle", radius=fx_r,
                                dot_r=0.09, speed=0.0, state="green", tagged=True, margin=0.15)
        fx_dots.mobile[:] = False  # chemically fixed: nothing moves
        fx_dots.bleach_circle(fx_c, fx_spot)
        fx_ring = spot_ring(fx_c, fx_spot, stroke_width=2.8)

        P2 = Plot(
            box=(-0.65, 5.95, -1.35, 2.15),
            xr=(0, 10), yr=(0, 108),
            xticks=(), yticks=[(0, "0%"), (50, "50%"), (100, "100%")],
            xlabel="time", ylabel="brightness",
            color=TEXT, size=24, label_size=26, stroke=3,
        )
        t_fx = ValueTracker(2.0)
        dark_fn = lambda t: 100.0 if t < 2.0 else 20.0
        dark_curve = P2.live_curve(dark_fn, t_fx, color=FLUOR_GREEN, width=5)
        lbl_dark = T("expected: stays dark", size=26, color=FLUOR_GREEN).move_to(P2.pt(6.2, 31))
        self.play(FadeIn(VGroup(p2_title, fx_cell, fx_dots.dots, fx_ring, P2, dark_curve)), run_time=0.45)
        self.play(t_fx.animate.set_value(9.6), FadeIn(lbl_dark), run_time=1.35, rate_func=linear)

        self.at("if it brightens")
        relit_fn = lambda t: 20.0 + 48.0 * (1.0 - np.exp(-(t - 2.0) / 2.2))
        relit_curve = DashedVMobject(P2.curve(relit_fn, x0=2.0, x1=9.6, color=FAIL_CORAL, width=5), num_dashes=26)
        lbl_relit = T("relit, no movement", size=26, color=FAIL_CORAL).move_to(P2.pt(6.2, 78))
        # Turn the bleached charcoal dots back to green WITHOUT moving them
        fx_dots.set_all_state("green", tagged=True, glow=0.95)
        self.play(Create(relit_curve), FadeIn(lbl_relit), run_time=0.95)

        self.finish()


# =============================================================================
# Scene 11: Graduate — Exchange / Turnover vs Free Diffusion
# =============================================================================
class S11GradTurnover(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Two equally round bodies positioned clear of the level badge (x <= -3.6, y >= 1.7)
        top_c = np.array([-2.25, 0.92, 0.0])
        bot_c = np.array([-2.25, -1.62, 0.0])
        br = 1.05
        sr = 0.50

        # Top body: free diffusion
        top_body = schematic_cell(top_c, br, glow_opacity=0.14)
        top_dots = BrownianField(top_c, n=26, seed=111, shape="circle", radius=br,
                                 dot_r=0.085, speed=0.58, state="green", tagged=True, margin=0.14)
        top_dots.bleach_circle(top_c, sr)
        top_dots.attach_updater()
        top_ring = spot_ring(top_c, sr, stroke_width=2.4)
        lbl_top = T("free movement", size=26, color=TEXT).next_to(top_body, UP, buff=0.12)

        # Bottom body: fixed amber binding sites where dark dots unbind & green bind
        bot_body = schematic_cell(bot_c, br, glow_opacity=0.10, stroke_color=ANCHOR_AMBER)
        rng = np.random.default_rng(112)
        site_pos = []
        while len(site_pos) < 10:
            r = 0.72 * np.sqrt(rng.random())
            a = rng.random() * TAU
            p = np.array([r * np.cos(a), r * np.sin(a)])
            if all(np.linalg.norm(p - q) > 0.30 for q in site_pos):
                site_pos.append(p)
        sites = VGroup(*[
            Circle(radius=0.13, stroke_color=ANCHOR_AMBER, stroke_width=2.5, fill_opacity=0).move_to(bot_c + [p[0], p[1], 0])
            for p in site_pos
        ])
        bound_dots = VGroup(*[
            Dot(bot_c + [p[0], p[1], 0], radius=0.085) for p in site_pos
        ])
        for i, d in enumerate(bound_dots):
            st = "charcoal" if np.linalg.norm(site_pos[i]) <= sr + 0.05 else "green"
            _set_dot_style(d, st, tagged=True, glow=0.85)
        bot_ring = spot_ring(bot_c, sr, stroke_width=2.4)
        lbl_bot = T("binding sites", size=26, color=ANCHOR_AMBER).next_to(bot_body, DOWN, buff=0.12)

        # Shared recovery curve on the right
        P = Plot(
            box=(0.85, 5.95, -1.35, 1.55),
            xr=(0, 10), yr=(0, 108),
            xticks=(), yticks=[(0, "0%"), (100, "100%")],
            xlabel="time", ylabel="brightness",
            color=TEXT, size=24, label_size=26, stroke=3,
        )
        fn = lambda t: frap_curve_fn(t, t_bleach=2.0, f_min=20.0, f_max=78.0, tau=1.8)
        t_tr = ValueTracker(2.0)
        live = P.live_curve(fn, t_tr, color=FLUOR_GREEN, width=5.5)
        lbl_same = T("same possible recovery", size=26, color=FLUOR_GREEN).move_to([3.55, 2.38, 0])

        arr_top = Arrow(top_body.get_right() + RIGHT * 0.08, P.pt(0, 68) + LEFT * 0.65, color=TEXT, stroke_width=3, buff=0.05)
        arr_bot = Arrow(bot_body.get_right() + RIGHT * 0.08, P.pt(0, 32) + LEFT * 0.65, color=TEXT, stroke_width=3, buff=0.05)

        self.add(badge, tag, top_body, top_dots.dots, top_ring, lbl_top,
                 bot_body, sites, bound_dots, bot_ring, lbl_bot,
                 P, live, lbl_same, arr_top, arr_bot)

        self.at("even clean recovery")
        self.play(t_tr.animate.set_value(9.6), run_time=3.0, rate_func=linear)

        self.at("at fixed sites")
        lbl_ex = T("exchange", size=26, color=FLUOR_GREEN).move_to([3.4, -2.30, 0])
        self.play(FadeIn(lbl_ex), run_time=0.45)

        self.at("unbind and glowing")
        # Show charcoal dots unbinding and green dots taking their amber sites
        dark_idxs = [i for i, p in enumerate(site_pos) if np.linalg.norm(p) <= sr + 0.05]
        anims_out = []
        anims_in = []
        for idx in dark_idxs:
            p = bot_c + np.array([site_pos[idx][0], site_pos[idx][1], 0.0])
            anims_out.append(bound_dots[idx].animate.shift(LEFT * 1.15 + DOWN * 0.35).set_opacity(0.0))
            new_d = Dot(p + RIGHT * 1.05 + UP * 0.35, radius=0.085)
            _set_dot_style(new_d, "green", tagged=True, glow=0.95)
            self.add(new_d)
            anims_in.append(new_d.animate.move_to(p))
        if anims_out:
            self.play(*anims_out, run_time=0.75)
            self.play(*anims_in, run_time=0.75)

        self.at("might be a liquid droplet")
        q_tag = T("liquid droplet?", size=28, color=TEXT, weight=BOLD).move_to([-4.75, -0.35, 0])
        q_top = Arrow(q_tag.get_top() + UP * 0.06, top_body.get_left() + LEFT * 0.08, color=TEXT, stroke_width=2.8, buff=0.04)
        q_bot = Arrow(q_tag.get_bottom() + DOWN * 0.06, bot_body.get_left() + LEFT * 0.08, color=TEXT, stroke_width=2.8, buff=0.04)
        self.play(FadeIn(q_tag), GrowArrow(q_top), GrowArrow(q_bot), run_time=0.55)

        self.finish()


# =============================================================================
# Scene 12: Graduate — Enabled Discoveries
# =============================================================================
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        cell_c = np.array([-4.15, -0.45, 0.0])
        cell_r = 1.45
        spot_r = 0.58
        cell = schematic_cell(cell_c, cell_r, glow_opacity=0.14)
        dots = BrownianField(cell_c, n=32, seed=12, shape="circle", radius=cell_r,
                             dot_r=0.085, speed=0.55, state="green", tagged=True, margin=0.14)
        dots.bleach_circle(cell_c, spot_r)
        dots.attach_updater()
        ring = spot_ring(cell_c, spot_r, stroke_width=2.6)
        self.add(badge, tag, cell, dots.dots, ring)

        # 1. Nuclear pores
        self.at("nuclear pores")
        nx = 0.15
        pore_l = RoundedRectangle(corner_radius=0.14, width=0.45, height=1.35, stroke_color=TEXT, stroke_width=3.5,
                                  fill_color=CHARCOAL, fill_opacity=0.8).move_to([nx - 0.55, -0.25, 0])
        pore_r = RoundedRectangle(corner_radius=0.14, width=0.45, height=1.35, stroke_color=TEXT, stroke_width=3.5,
                                  fill_color=CHARCOAL, fill_opacity=0.8).move_to([nx + 0.55, -0.25, 0])
        p_dots = VGroup(*[Dot([nx, -0.25 + d, 0], radius=0.095, color=FLUOR_GREEN) for d in (-0.75, -0.25, 0.25)])
        pt = ValueTracker(0.0)

        def _upd_pore(mob, dt):
            pt.increment_value(dt)
            tv = pt.get_value()
            for i, d in enumerate(mob):
                frac = (tv * 0.55 + i / 3.0) % 1.0
                d.move_to([nx + 0.10 * np.sin(i * 2.0 + tv * 2.0), -1.05 + 1.65 * frac, 0])

        p_dots.add_updater(_upd_pore)
        lbl_pore = T("nuclear pores", size=28, color=TEXT).move_to([nx, -1.55, 0])
        self.play(FadeIn(VGroup(pore_l, pore_r, p_dots, lbl_pore), shift=UP * 0.12), run_time=0.5)

        # 2. Cytoskeletal filament turnover
        self.at("subunit swapping")
        fx = 3.95
        beads = VGroup(*[
            RoundedRectangle(corner_radius=0.08, width=0.34, height=0.38,
                             stroke_color=TEXT, stroke_width=2.0,
                             fill_color=(CHARCOAL if 3 <= i <= 5 else FLUOR_GREEN),
                             fill_opacity=0.92)
            for i in range(9)
        ]).arrange(RIGHT, buff=0.06).move_to([fx, -0.25, 0])
        lbl_fil = T("filament turnover", size=28, color=TEXT).move_to([fx, -1.55, 0])
        self.play(FadeIn(VGroup(beads, lbl_fil), shift=UP * 0.12), run_time=0.5)
        # Swap the bleached charcoal subunits out for glowing green ones
        self.play(
            beads[3].animate.set_fill(FLUOR_GREEN, opacity=0.92),
            beads[4].animate.set_fill(FLUOR_GREEN, opacity=0.92),
            beads[5].animate.set_fill(FLUOR_GREEN, opacity=0.92),
            run_time=1.35,
        )

        self.finish()


# =============================================================================
# Scene 13: Close — full HopLadder + partially recovering cell
# =============================================================================
class S13Close(SpokenScene):
    def construct(self):
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(
            rungs, here=3, x=-5.88, y_bottom=-2.45, spacing=1.35,
            text_w=6.7, hex_h=0.66, level_size=22, title_size=22, note_size=22,
        )
        # Return of the hook's cell at right with partial recovery & amber anchors
        cell_group, st = build_predict_cell(
            center=(4.22, -0.15), cell_r=1.88, spot_r=0.98,
            seed=7, bleached=True, recovered_steps=50, show_anchors=True,
        )
        attach_predict_updater(cell_group, st, [True])
        tag = scope_tag("schematic")
        self.add(lad, cell_group, tag)

        # Single-word cues exactly as specified in TASK.md
        self.at("frap")
        r0 = lad.fill(0, "Darken one spot to reveal motion")
        self.play(FadeIn(r0, shift=RIGHT * 0.12), run_time=0.35)

        self.at("one")
        r1 = lad.fill(1, "Watch glowing molecules replace dark ones")
        self.play(FadeIn(r1, shift=RIGHT * 0.12), run_time=0.35)

        self.at("and")
        r2 = lad.fill(2, "Gain over loss gives mobile fraction")
        self.play(FadeIn(r2, shift=RIGHT * 0.12), run_time=0.35)

        self.at("fast")
        r3 = lad.fill(3, "Binding can mimic free movement")
        self.play(FadeIn(r3, shift=RIGHT * 0.12), run_time=0.35)

        self.finish()


# =============================================================================
# Scene 14: Standard End Card
# =============================================================================
class S14End(EndCard):
    LINE = "FRAP darkens one spot, and how fast and fully it relights shows what moves."
