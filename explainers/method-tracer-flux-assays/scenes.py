# ==============================================================================
# FILM PLAN: "Membrane Transport Assays: Tracer Flux and Reconstitution"
# Lesson: method-tracer-flux-assays-ladder
#
# COLOUR MAP (one colour per concept for the whole film):
#   Membrane / sacs / liposomes (bilayer, rings):  GOLD      (#D4A843)
#   Unlabeled substance (uncharged pale dots):     SUBSTANCE (#ECEFF4)
#   Tracer / detectable label (outline, bars):     MAGENTA   (#FF4DA6)
#   Transport protein / pump / carrier / channel:  TEAL      (#3FB8C0)
#   Contaminant protein (only in s12 purity fail): CONTAM    (#5ED87A)
#   ATP fuel token:                                ORANGE    (#FF8C2A)
#   Trapped marker (leak/damage test in s12):      MARKER    (#4AA8FF)
#   Cold / chilled tint (only in s05):             ICE       (#8AD4FF)
#   Filter mesh (only in s05):                     FILTER_C  (#9AA4B2)
#   Level badge / Hex / rung label:                TEXT + GOLD
#
# ONE WORLD CARRIED:
#   A dark-ground cross-section of a golden lipid bilayer membrane (two solid
#   bands with a dark core) separating pale fluid pools, with teal protein
#   blocks spanning the wall and pale white substance dots (a fixed share with
#   a magenta outline as tracer). The flat strip curves into sealed golden sacs
#   for uptake assays, then matching purified-protein liposomes paired with
#   computed first-order uptake plots y(t) = 1 - exp(-k*t).
#
# WHAT CHANGES IN EVERY SPOKEN SCENE (and what it is computed from):
#   s00_hook:           Cell cross-section zooms to membrane; pale dots drift and
#                       a few cross through a teal protein (fixed-seed drift sim).
#   s02_g7_tracer:      Tracer share marked magenta; crossfade to room with doorway;
#                       packages drift in/out driving a live tally bar (no numbers);
#                       each labeled package highlights companions; crossfade back to
#                       membrane with matching doorway/protein and live tally.
#   s03_hs_sacs:        Hex hops G7->HS. Membrane dissolves into large sealed golden
#                       ring with teal proteins; bath pulls back to show matching sacs;
#                       magenta-outlined tracer mixes into outer fluid only.
#   s04_hs_drive:       Higher outside dot density drives net inward crossing (more
#                       inward arrows than outward); inset pump ring spends orange ATP
#                       to move a dot inward; clears back to rising inside tracer.
#   s05_hs_measure:     Early & late portions drawn off an unnumbered timeline, chilled
#                       (ice blue, motion slows), caught on gray filter, washed clear
#                       of loose tracer; detector raises magenta amount bar to match.
#   s06_hs_uses:        Sac & meter hold left; three labeled sample objects (drug vial,
#                       sugar tube, neurotransmitter tube) pop in and clear in sequence.
#   s07_col_rebuild:    Hex hops HS->College. Distinct teal protein shapes appear on
#                       cell sac; one candidate isolates & inserts into empty golden
#                       liposome assembled beside it -> reconstitution.
#   s08_col_readout:    Matched protein vs protein-free liposomes (equal area, no fuel)
#                       shrink above a computed plot (k_prot=0.45 vs k_free=0.085);
#                       internal magenta dot counts follow their own live curves.
#   s09_col_predict:    Shared plateau dotted guide appears; equal box frames initial
#                       region of both curves; question card holds into s10_pause.
#   s11_col_answer:     Initial interval highlighted with vertical magenta brackets
#                       computed from f(t1)-f(0); "tracer gained / time / area = inward
#                       flux" built from brackets; teal protein highlighted.
#   s12_grad_controls:  Hex hops College->Graduate. Initial plot magnified + failure-case
#                       inset (k_leak_bad=0.36); intact blue trapped marker in both sets
#                       vs damaged escaping sac; purity gel single band vs contaminant.
#   s13_grad_negative:  Coincident curves (both k_free=0.085); wrong-way pump inset
#                       (no outward tracer moved); missing partner vs rescue docking.
#   s14_grad_enabled:   Liposome holds left; three quick labeled schematic icons pop in
#                       and clear: ATP pump sac, Na+/sugar carrier strip, heat channel.
#   s15_close:          Original membrane + tally crossfades to single reconstituted
#                       liposome; corner badge unfolds into full HopLadder on left,
#                       filling four rung titles on exact single-word cues.
# ==============================================================================

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------------------
# CONCEPT COLOURS
# ------------------------------------------------------------------------------
SUBSTANCE = "#ECEFF4"   # pale white uncharged dots
MAGENTA = "#FF4DA6"     # tracer outline, tally, brackets, amount bar
CONTAM = "#5ED87A"      # distinct contaminant protein (only s12)
ORANGE = "#FF8C2A"      # ATP fuel token
MARKER = "#4AA8FF"      # trapped integrity marker (only s12)
ICE = "#8AD4FF"         # chilled sample tint (only s05)
FILTER_C = "#9AA4B2"    # porous filter bar (only s05)
SUBTLE = "#C6CDD6"      # high-legibility secondary label/axis colour (never dim grey)

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]

# Kinetic model constants (first-order equilibration to plateau 1.0)
K_PROT = 0.45           # facilitated transport through candidate protein
K_FREE = 0.085          # slow background bare-membrane passage
K_LEAK_BAD = 0.36       # leaky failure-case bare membrane (s12)
T_MAX = 26.0            # schematic time span where both curves approach plateau
T_INIT = 2.0            # initial interval for flux comparison (little backflow)

F_PROT = lambda t: 1.0 - np.exp(-K_PROT * t)
F_FREE = lambda t: 1.0 - np.exp(-K_FREE * t)
F_LEAK = lambda t: 1.0 - np.exp(-K_LEAK_BAD * t)


# ------------------------------------------------------------------------------
# SHARED LEVEL BADGE (identical size & placement in every level-badged scene)
# Lives strictly inside x: -6.3 .. -3.6, y: 1.7 .. 3.5
# ------------------------------------------------------------------------------
BADGE_X = -6.02
BADGE_Y0 = 1.98
BADGE_STEP = 0.36
BADGE_HALF = 0.21
BADGE_HEX_H = 0.42


def level_badge(level_idx):
    """Build the corner mini HopLadder badge inside x [-6.3,-3.6], y [1.7,3.5]."""
    top_y = BADGE_Y0 + 3 * BADGE_STEP + 0.28
    rails = VGroup(*[
        Line([BADGE_X + s * BADGE_HALF, BADGE_Y0 - 0.14, 0],
             [BADGE_X + s * BADGE_HALF, top_y, 0],
             color=TEXT, stroke_width=2.6)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([BADGE_X - BADGE_HALF, BADGE_Y0 + i * BADGE_STEP, 0],
             [BADGE_X + BADGE_HALF, BADGE_Y0 + i * BADGE_STEP, 0],
             color=TEXT, stroke_width=3.6)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold_rung = Line(
        [BADGE_X - BADGE_HALF * 0.85, BADGE_Y0 + level_idx * BADGE_STEP, 0],
        [BADGE_X + BADGE_HALF * 0.85, BADGE_Y0 + level_idx * BADGE_STEP, 0],
        color=GOLD, stroke_width=4.6
    )
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(BADGE_HEX_H)
    hx.move_to([BADGE_X, BADGE_Y0 + level_idx * BADGE_STEP + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    # Level name right next to the mini ladder, GOLD, bold, size 32
    label = T(LEVEL_NAMES[level_idx], size=32, color=GOLD, weight=BOLD)
    label.move_to([BADGE_X + BADGE_HALF + 0.20, BADGE_Y0 + 1.5 * BADGE_STEP + 0.05, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.6:
        label.scale_to_fit_width(-3.6 - (BADGE_X + BADGE_HALF + 0.20))

    g = VGroup(rails, rungs, gold_rung, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_rung
    g.hex = hx
    g.label = label
    g.level_idx = level_idx
    return g


def hop_badge(scene, badge, to_idx, run_time=0.6):
    """Animate Hex hopping up to `to_idx`, gold moving up, label swapping, subtle pop."""
    target_y = BADGE_Y0 + to_idx * BADGE_STEP
    target_hex = np.array([BADGE_X, target_y + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[to_idx], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([BADGE_X + BADGE_HALF + 0.20, BADGE_Y0 + 1.5 * BADGE_STEP + 0.05, 0], aligned_edge=LEFT)
    if new_label.get_right()[0] > -3.6:
        new_label.scale_to_fit_width(-3.6 - (BADGE_X + BADGE_HALF + 0.20))

    scene.play(
        badge.hex.animate(path_arc=-0.85).move_to(target_hex),
        badge.gold.animate.move_to([BADGE_X, target_y, 0]),
        swap(badge.label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(badge.label)
    badge.add(new_label)
    badge.label = new_label
    badge.level_idx = to_idx
    # One quick 1.18x pulse on arrival (stays safely inside corner box)
    scene.play(
        badge.animate.scale(1.16),
        rate_func=there_and_back,
        run_time=0.22,
    )


def tag_schematic(text="schematic"):
    """High-contrast schematic scope tag at bottom-right safe corner."""
    return scope_tag(text, size=24, color=SUBTLE)


# ------------------------------------------------------------------------------
# SHARED DRAWING HELPERS (no molecular structures, no people)
# ------------------------------------------------------------------------------
def substance_dot(pos=ORIGIN, tracer=False, radius=0.095):
    """Pale white uncharged dot; thick magenta ring if tracer=True."""
    if tracer:
        d = Dot(pos, radius=radius, color=SUBSTANCE, fill_opacity=1.0,
                stroke_color=MAGENTA, stroke_width=4.0)
    else:
        d = Dot(pos, radius=radius, color=SUBSTANCE, fill_opacity=0.95,
                stroke_width=0)
    d.is_tracer = tracer
    d.layout_ok = True
    return d


def marker_dot(pos=ORIGIN, radius=0.095):
    """Blue trapped-marker dot (used only for integrity test in s12)."""
    d = Dot(pos, radius=radius, color=MARKER, fill_opacity=1.0, stroke_width=0)
    d.layout_ok = True
    return d


def atp_token(pos=ORIGIN, label=True):
    """Orange ATP fuel token (diamond/pill, never a molecular structure)."""
    pill = RoundedRectangle(corner_radius=0.14, width=0.92, height=0.44,
                            color=ORANGE, stroke_width=2.8, fill_color=ORANGE, fill_opacity=0.24)
    g = VGroup(pill)
    if label:
        t = T("ATP", size=22, color=ORANGE, weight=BOLD).move_to(pill)
        g.add(t)
    g.move_to(pos)
    return g


def protein_block(center=ORIGIN, angle=0.0, length=0.66, width=0.52, color=TEAL, kind="channel"):
    """Simple schematic transmembrane protein block spanning a bilayer wall."""
    if kind == "channel":
        left_half = RoundedRectangle(corner_radius=0.08, width=width * 0.36, height=length,
                                     color=color, stroke_width=2.8, fill_color=color, fill_opacity=0.42)
        right_half = left_half.copy()
        left_half.shift(LEFT * width * 0.28)
        right_half.shift(RIGHT * width * 0.28)
        pore = Rectangle(width=width * 0.22, height=length * 0.96,
                         stroke_width=0, fill_color=BG, fill_opacity=1.0)
        g = VGroup(pore, left_half, right_half)
    elif kind == "pump":
        body = RoundedRectangle(corner_radius=0.12, width=width, height=length,
                                color=color, stroke_width=3.2, fill_color=color, fill_opacity=0.50)
        notch = Triangle(color=BG, fill_color=BG, fill_opacity=1.0, stroke_width=0).scale(0.11).rotate(PI / 2)
        notch.move_to(body.get_bottom() + UP * 0.08)
        g = VGroup(body, notch)
    elif kind == "carrier":
        body = RoundedRectangle(corner_radius=0.16, width=width * 1.1, height=length,
                                color=color, stroke_width=3.0, fill_color=color, fill_opacity=0.45)
        slot = Line(body.get_top() + DOWN * 0.08, body.get_bottom() + UP * 0.08,
                    color=BG, stroke_width=4.5)
        g = VGroup(body, slot)
    elif kind == "contam":
        body = RegularPolygon(n=5, color=color, stroke_width=3.0,
                              fill_color=color, fill_opacity=0.45).scale_to_fit_height(length)
        g = VGroup(body)
    else:
        body = RoundedRectangle(corner_radius=0.14, width=width * 0.95, height=length,
                                color=color, stroke_width=3.0, fill_color=color, fill_opacity=0.45)
        g = VGroup(body)
    g.rotate(angle)
    g.move_to(center)
    g.layout_ok = True
    return g


def membrane_strip(y=0.0, x0=-6.2, x1=6.2, thick=0.56, gap_x=None, gap_w=0.95, color=GOLD):
    """Golden lipid bilayer strip: two solid bands with a dark core, optional gap for protein."""
    h = thick / 2.0
    band_h = thick * 0.24
    segs = []
    if gap_x is None:
        segs.append((x0, x1))
    else:
        if gap_x - gap_w / 2 > x0:
            segs.append((x0, gap_x - gap_w / 2))
        if gap_x + gap_w / 2 < x1:
            segs.append((gap_x + gap_w / 2, x1))

    g = VGroup()
    for a, b in segs:
        w = b - a
        cx = (a + b) / 2.0
        core = Rectangle(width=w, height=thick, stroke_width=0, fill_color="#1B1914", fill_opacity=1.0).move_to([cx, y, 0])
        top = Rectangle(width=w, height=band_h, stroke_width=0, fill_color=color, fill_opacity=0.95).move_to([cx, y + h - band_h / 2, 0])
        bot = Rectangle(width=w, height=band_h, stroke_width=0, fill_color=color, fill_opacity=0.95).move_to([cx, y - h + band_h / 2, 0])
        core.layout_ok = top.layout_ok = bot.layout_ok = True
        g.add(core, top, bot)
    return g


def membrane_ring(center=ORIGIN, radius=1.9, thick=0.22, color=GOLD, core_color="#1B1914", fluid_fill="#121C26"):
    """Sealed golden membrane sac/liposome: double golden band with dark core and subtle interior fluid."""
    fluid = Circle(radius=radius - thick / 2, stroke_width=0, fill_color=fluid_fill, fill_opacity=0.85).move_to(center)
    ring = Annulus(inner_radius=radius - thick / 2, outer_radius=radius + thick / 2,
                   color=core_color, fill_opacity=1.0, stroke_width=0).move_to(center)
    outer = Circle(radius=radius + thick / 2, color=color, stroke_width=5.0).move_to(center)
    inner = Circle(radius=radius - thick / 2, color=color, stroke_width=5.0).move_to(center)
    fluid.layout_ok = ring.layout_ok = outer.layout_ok = inner.layout_ok = True
    g = VGroup(fluid, ring, outer, inner)
    g.center_pt = np.array(center, dtype=float)
    g.radius = radius
    return g


def make_box_drifters(n, bounds, tracer_idxs=(), seed=7, radius=0.09, speed=0.45):
    """Deterministic pale/magenta dots drifting smoothly inside (x0, x1, y0, y1)."""
    rng = np.random.default_rng(seed)
    x0, x1, y0, y1 = bounds
    grp = VGroup()
    tset = set(tracer_idxs)
    for i in range(n):
        p = np.array([rng.uniform(x0 + 0.18, x1 - 0.18), rng.uniform(y0 + 0.18, y1 - 0.18), 0.0])
        d = substance_dot(p, tracer=(i in tset), radius=radius)
        ang = rng.uniform(0, TAU)
        spd = rng.uniform(0.65 * speed, 1.35 * speed)
        d._vel = np.array([np.cos(ang) * spd, np.sin(ang) * spd, 0.0])
        d._bounds = bounds

        def upd(m, dt):
            pos = m.get_center() + m._vel * dt
            bx0, bx1, by0, by1 = m._bounds
            if pos[0] < bx0 + 0.14:
                pos[0] = bx0 + 0.14
                m._vel[0] = abs(m._vel[0])
            elif pos[0] > bx1 - 0.14:
                pos[0] = bx1 - 0.14
                m._vel[0] = -abs(m._vel[0])
            if pos[1] < by0 + 0.14:
                pos[1] = by0 + 0.14
                m._vel[1] = abs(m._vel[1])
            elif pos[1] > by1 - 0.14:
                pos[1] = by1 - 0.14
                m._vel[1] = -abs(m._vel[1])
            m.move_to(pos)

        d.add_updater(upd)
        grp.add(d)
    return grp


def make_ring_drifters(n, center, r_min, r_max, tracer_idxs=(), seed=11, radius=0.085,
                       speed_tracker=None, base_speed=0.45, color_fn=None, avoid_badge=False,
                       y_min=None, y_max=None):
    """Deterministic dots drifting inside an annulus or disk [r_min, r_max] around center."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    grp = VGroup()
    tset = set(tracer_idxs)
    for i in range(n):
        for _ in range(40):
            ang0 = rng.uniform(0, TAU)
            rad0 = np.sqrt(rng.uniform(r_min ** 2, r_max ** 2))
            p = c + np.array([np.cos(ang0) * rad0, np.sin(ang0) * rad0, 0.0])
            if avoid_badge and p[0] < -3.35 and p[1] > 1.55:
                continue
            if y_min is not None and p[1] < y_min:
                continue
            if y_max is not None and p[1] > y_max:
                continue
            break
        if color_fn is not None:
            d = color_fn(p)
        else:
            d = substance_dot(p, tracer=(i in tset), radius=radius)
        vang = rng.uniform(0, TAU)
        spd = rng.uniform(0.65 * base_speed, 1.35 * base_speed)
        d._vel = np.array([np.cos(vang) * spd, np.sin(vang) * spd, 0.0])
        d._rc = c
        d._rmin = r_min
        d._rmax = r_max
        d._st = speed_tracker
        d._avoid_badge = avoid_badge
        d._ymin = y_min
        d._ymax = y_max

        def upd(m, dt):
            mult = m._st.get_value() if m._st is not None else 1.0
            rel = m.get_center() - m._rc + m._vel * (dt * mult)
            dist = np.linalg.norm(rel)
            if dist > m._rmax and dist > 1e-6:
                nrm = rel / dist
                rel = nrm * m._rmax
                m._vel = m._vel - 2 * np.dot(m._vel, nrm) * nrm
            elif dist < m._rmin and dist > 1e-6:
                nrm = rel / dist
                rel = nrm * m._rmin
                m._vel = m._vel - 2 * np.dot(m._vel, nrm) * nrm
            pos = m._rc + rel
            if m._ymin is not None and pos[1] < m._ymin:
                pos[1] = m._ymin
                m._vel[1] = abs(m._vel[1])
            if m._ymax is not None and pos[1] > m._ymax:
                pos[1] = m._ymax
                m._vel[1] = -abs(m._vel[1])
            if m._avoid_badge and pos[0] < -3.35 and pos[1] > 1.55:
                m._vel[0] = abs(m._vel[0])
                m._vel[1] = -abs(m._vel[1])
                pos[0] = max(pos[0], -3.30)
            m.move_to(pos)

        d.add_updater(upd)
        grp.add(d)
    return grp


def make_curve_driven_ring_dots(n_max, center, r_max, tracker, seed=42, radius=0.075, speed=0.22):
    """Magenta-outlined tracer dots inside a liposome whose visible count follows tracker (0..1)."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    grp = VGroup()
    for i in range(n_max):
        ang0 = rng.uniform(0, TAU)
        rad0 = np.sqrt(rng.uniform(0.0, r_max ** 2))
        p = c + np.array([np.cos(ang0) * rad0, np.sin(ang0) * rad0, 0.0])
        d = substance_dot(p, tracer=True, radius=radius)
        vang = rng.uniform(0, TAU)
        spd = rng.uniform(0.7 * speed, 1.3 * speed)
        d._vel = np.array([np.cos(vang) * spd, np.sin(vang) * spd, 0.0])
        d._rc = c
        d._rmax = r_max
        d._thresh = (i + 0.5) / n_max
        d.set_opacity(1.0 if tracker.get_value() >= d._thresh else 0.0)
        d.set_stroke(opacity=1.0 if tracker.get_value() >= d._thresh else 0.0)

        def upd(m, dt, tr=tracker):
            rel = m.get_center() - m._rc + m._vel * dt
            dist = np.linalg.norm(rel)
            if dist > m._rmax and dist > 1e-6:
                nrm = rel / dist
                rel = nrm * m._rmax
                m._vel = m._vel - 2 * np.dot(m._vel, nrm) * nrm
            m.move_to(m._rc + rel)
            vis = 1.0 if tr.get_value() >= m._thresh else 0.0
            m.set_fill(opacity=vis)
            m.set_stroke(opacity=vis)

        d.add_updater(upd)
        grp.add(d)
    return grp


def tally_bar(count_tracker, max_count, pos, height=2.2, width=0.40, label="inside"):
    """Live magenta tally bar with no numbers (driven directly by count_tracker)."""
    frame = RoundedRectangle(corner_radius=0.06, width=width, height=height,
                             color=TEXT, stroke_width=2.5, fill_color="#14181F", fill_opacity=0.9)
    frame.move_to(pos)

    def make_fill():
        frac = float(np.clip(count_tracker.get_value() / max(max_count, 1e-6), 0.0, 1.0))
        h = max(0.01, frac * (height - 0.10))
        r = Rectangle(width=width - 0.12, height=h, stroke_width=0,
                      fill_color=MAGENTA, fill_opacity=0.95)
        r.move_to([frame.get_center()[0], frame.get_bottom()[1] + 0.05 + h / 2, 0])
        r.layout_ok = True
        return r

    fill = always_redraw(make_fill)
    lbl = T(label, size=24, color=MAGENTA, weight=BOLD).next_to(frame, DOWN, buff=0.16)
    g = VGroup(frame, fill, lbl)
    g.frame = frame
    g.lbl = lbl
    return g


# ------------------------------------------------------------------------------
# SCENE 0: HOOK (no level badge)
# ------------------------------------------------------------------------------
class S00Hook(SpokenScene):
    def construct(self):
        # Schematic cell cross-section zooming toward a stretch of membrane
        cell = membrane_ring(ORIGIN, radius=2.55, thick=0.28, color=GOLD)
        cell_prot = protein_block([0, 2.55, 0], angle=0.0, length=0.52, width=0.42, color=TEAL)
        cell_in = make_ring_drifters(12, ORIGIN, 0.2, 2.15, seed=3, radius=0.09, base_speed=0.35)
        cell_out = make_ring_drifters(16, ORIGIN, 3.05, 4.1, seed=4, radius=0.09, base_speed=0.35)
        cell_world = VGroup(cell, cell_prot)

        self.add(cell_world, cell_in, cell_out)
        stag = tag_schematic("schematic")
        self.add(stag)

        # Flat membrane view we transition into
        mem = membrane_strip(y=0.0, x0=-6.1, x1=6.1, thick=0.62, gap_x=0.0, gap_w=0.92, color=GOLD)
        prot = protein_block([0.0, 0.0, 0.0], length=0.86, width=0.72, color=TEAL, kind="channel")
        lbl_mem = T("membrane", size=28, color=GOLD, weight=BOLD).move_to([-4.3, 0.65, 0])
        lbl_out = T("outside liquid", size=28, color=TEXT).move_to([3.6, 2.75, 0])
        lbl_in = T("inside liquid", size=28, color=TEXT).move_to([3.6, -2.75, 0])

        out_dots = make_box_drifters(16, (-5.8, 5.8, 0.65, 2.15), seed=5, radius=0.095, speed=0.45)
        in_dots = make_box_drifters(10, (-5.8, 5.8, -2.15, -0.65), seed=6, radius=0.095, speed=0.45)

        # Two crossing pale dots through the teal protein
        cross_a = substance_dot([0.0, 1.55, 0.0], tracer=False, radius=0.105)
        cross_b = substance_dot([0.0, 2.15, 0.0], tracer=False, radius=0.105)

        self.at("cell membrane")
        self.play(
            FadeOut(cell_in, run_time=0.7),
            FadeOut(cell_out, run_time=0.7),
            ReplacementTransform(cell, mem, run_time=1.0),
            ReplacementTransform(cell_prot, prot, run_time=1.0),
            FadeIn(lbl_mem, run_time=0.7),
        )
        self.add(out_dots, in_dots)

        self.at("liquid inside")
        self.play(FadeIn(lbl_in, run_time=0.5))

        self.at("liquid outside")
        self.play(FadeIn(lbl_out, run_time=0.5))

        self.at("measure what crosses")
        self.add(cross_a, cross_b)
        qmark = T("?", size=64, color=GOLD, weight=BOLD).move_to([1.15, 1.15, 0.0])
        path_arr = Arrow([0.0, 1.45, 0], [0.0, -1.45, 0], buff=0.05, color=TEAL, stroke_width=4.5, max_tip_length_to_length_ratio=0.16)
        path_arr.layout_ok = True
        self.play(
            FadeIn(path_arr, run_time=0.5),
            FadeIn(qmark, scale=1.2, run_time=0.5),
            cross_a.animate.move_to([0.0, -1.55, 0.0]),
            cross_b.animate.move_to([0.0, -0.95, 0.0]),
            run_time=1.2,
            rate_func=linear,
        )
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 1: TITLE CARD (standard, no level badge)
# ------------------------------------------------------------------------------
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Membrane Transport Assays: Tracer Flux and Reconstitution"


# ------------------------------------------------------------------------------
# SCENE 2: GRADE 7 — TRACER ANALOGY (room + doorway -> membrane)
# ------------------------------------------------------------------------------
class S02G7Tracer(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge, tag_schematic("schematic"))

        # Start back at the membrane cross-section
        mem = membrane_strip(y=0.0, x0=-5.8, x1=3.2, thick=0.62, gap_x=-1.3, gap_w=0.92, color=GOLD)
        prot = protein_block([-1.3, 0.0, 0.0], length=0.86, width=0.72, color=TEAL, kind="channel")
        lbl_out = T("outside", size=26, color=TEXT).move_to([1.9, 2.75, 0])
        lbl_in = T("inside", size=26, color=TEXT).move_to([1.9, -2.75, 0])

        # Pale dots outside & inside drifting live; a fixed share (4 of 12) will gain magenta outline
        rng = np.random.default_rng(12)
        mem_dots = VGroup()
        tracer_idxs = {1, 4, 7, 10}
        for i in range(12):
            x = rng.uniform(-5.2, 2.6)
            y = rng.uniform(0.75, 1.95) if i < 9 else rng.uniform(-2.05, -0.85)
            d = substance_dot([x, y, 0], tracer=False, radius=0.105)
            ang = rng.uniform(0, TAU)
            spd = rng.uniform(0.22, 0.38)
            d._vel = np.array([np.cos(ang) * spd, np.sin(ang) * spd, 0.0])
            d._bounds = (-5.3, 2.7, 0.72, 2.02) if i < 9 else (-5.3, 2.7, -2.15, -0.78)
            def _dupd(m, dt):
                pos = m.get_center() + m._vel * dt
                bx0, bx1, by0, by1 = m._bounds
                if pos[0] < bx0: pos[0] = bx0; m._vel[0] = abs(m._vel[0])
                elif pos[0] > bx1: pos[0] = bx1; m._vel[0] = -abs(m._vel[0])
                if pos[1] < by0: pos[1] = by0; m._vel[1] = abs(m._vel[1])
                elif pos[1] > by1: pos[1] = by1; m._vel[1] = -abs(m._vel[1])
                m.move_to(pos)
            d.add_updater(_dupd)
            mem_dots.add(d)
        mem_tracers = VGroup()
        for idx in sorted(tracer_idxs):
            c = Circle(radius=0.145, color=MAGENTA, stroke_width=4.2)
            c.layout_ok = True
            c.add_updater(lambda m, target=mem_dots[idx]: m.move_to(target.get_center()))
            mem_tracers.add(c)

        self.add(mem, prot, mem_dots, lbl_out, lbl_in)

        self.at("use tracers")
        tracer_tag = T("tracer", size=28, color=MAGENTA, weight=BOLD).move_to([2.35, 0.75, 0])
        self.play(*[FadeIn(c) for c in mem_tracers], FadeIn(tracer_tag, run_time=0.5), run_time=0.7)

        # Build the room + doorway analogy in the SAME place (doorway aligns with protein x=-1.3)
        door_top_l = Line([-5.6, -0.08, 0], [-1.85, -0.08, 0], color=GOLD, stroke_width=4.5)
        door_top_r = Line([-0.75, -0.08, 0], [3.0, -0.08, 0], color=GOLD, stroke_width=4.5)
        room_sides = VGroup(
            Line([-5.6, -0.08, 0], [-5.6, -2.62, 0], color=GOLD, stroke_width=4.5),
            Line([3.0, -0.08, 0], [3.0, -2.62, 0], color=GOLD, stroke_width=4.5),
            Line([-5.6, -2.62, 0], [3.0, -2.62, 0], color=GOLD, stroke_width=4.5),
        )
        door_lbl = T("doorway", size=24, color=TEAL, weight=BOLD).move_to([-2.95, 0.28, 0])
        room_lbl = T("room", size=24, color=GOLD, weight=BOLD).move_to([2.1, -2.25, 0])
        room_grp = VGroup(door_top_l, door_top_r, room_sides, door_lbl, room_lbl)

        tally_n = ValueTracker(0.0)
        tally = tally_bar(tally_n, max_count=4.0, pos=[4.7, -0.5, 0], height=2.7, width=0.46, label="labels inside")

        def make_pkg(pos, labeled=False):
            sq = Square(side_length=0.32, color=SUBSTANCE, fill_color=SUBSTANCE, fill_opacity=0.22, stroke_width=2.6)
            if labeled:
                sq.set_stroke(MAGENTA, 4.2)
            sq.move_to(pos)
            sq.layout_ok = True
            return sq

        # 3 batches of 3 packages (1 labeled, 2 plain) entering through doorway
        # Plus 1 labeled package drifts back out and drops tally by 1!
        p_lbl1 = make_pkg([-1.3, 1.35, 0], True)
        p_u1a = make_pkg([-2.3, 1.65, 0], False)
        p_u1b = make_pkg([-0.3, 1.55, 0], False)

        p_lbl2 = make_pkg([-1.3, 2.05, 0], True)
        p_u2a = make_pkg([-2.6, 2.15, 0], False)
        p_u2b = make_pkg([-0.1, 2.10, 0], False)

        p_lbl3 = make_pkg([-1.3, 1.15, 0], True)
        p_u3a = make_pkg([-2.1, 1.35, 0], False)
        p_u3b = make_pkg([-0.4, 1.25, 0], False)

        all_pkgs = VGroup(p_lbl1, p_u1a, p_u1b, p_lbl2, p_u2a, p_u2b, p_lbl3, p_u3a, p_u3b)

        self.at("known share")
        self.play(
            FadeOut(mem, run_time=0.5),
            FadeOut(prot, run_time=0.5),
            FadeOut(mem_dots, run_time=0.5),
            FadeOut(mem_tracers, run_time=0.5),
            FadeOut(lbl_out, run_time=0.5),
            FadeOut(lbl_in, run_time=0.5),
            FadeOut(tracer_tag, run_time=0.5),
            FadeIn(room_grp, run_time=0.6),
            FadeIn(all_pkgs, run_time=0.6),
            FadeIn(tally, run_time=0.6),
        )

        # Packages move into room through doorway; tally rises to 2, drops to 1 when 1 exits, rises to 3
        self.at("packages carries")
        self.play(
            p_lbl1.animate.move_to([-2.7, -1.25, 0]),
            p_u1a.animate.move_to([-3.6, -1.55, 0]),
            p_u1b.animate.move_to([-1.8, -1.75, 0]),
            tally_n.animate.set_value(1.0),
            run_time=1.2,
        )

        self.at("count labels")
        self.play(
            p_lbl2.animate.move_to([-0.2, -1.25, 0]),
            p_u2a.animate.move_to([-0.9, -1.85, 0]),
            p_u2b.animate.move_to([0.7, -1.65, 0]),
            tally_n.animate.set_value(2.0),
            run_time=1.1,
        )
        # Brief drift back out drops tally by 1
        self.play(
            p_lbl2.animate.move_to([-1.3, 0.85, 0]),
            tally_n.animate.set_value(1.0),
            run_time=0.8,
        )

        self.at("estimate")
        # Both labeled packages enter, and highlight their unlabeled companions to show scaling
        self.play(
            p_lbl2.animate.move_to([-0.2, -1.25, 0]),
            p_lbl3.animate.move_to([1.6, -1.25, 0]),
            p_u3a.animate.move_to([1.0, -1.85, 0]),
            p_u3b.animate.move_to([2.2, -1.80, 0]),
            tally_n.animate.set_value(3.0),
            run_time=1.0,
        )
        rings = VGroup(*[
            SurroundingRectangle(VGroup(a, b, c), color=MAGENTA, stroke_width=2.8, buff=0.10, corner_radius=0.10)
            for a, b, c in [(p_lbl1, p_u1a, p_u1b), (p_lbl2, p_u2a, p_u2b), (p_lbl3, p_u3a, p_u3b)]
        ])
        for r in rings:
            r.layout_ok = True
        self.play(FadeIn(rings, run_time=0.35))

        # Crossfade back to membrane with doorway matching protein
        mem2 = membrane_strip(y=-0.08, x0=-5.8, x1=3.2, thick=0.62, gap_x=-1.3, gap_w=0.92, color=GOLD)
        prot2 = protein_block([-1.3, -0.08, 0.0], length=0.86, width=0.72, color=TEAL, kind="channel")
        dots_back_out = make_box_drifters(10, (-5.5, 2.8, 0.55, 2.1), tracer_idxs=(1, 4, 7), seed=21, radius=0.095, speed=0.38)
        dots_back_in = make_box_drifters(9, (-5.5, 2.8, -2.55, -0.7), tracer_idxs=(0, 3, 6), seed=22, radius=0.095, speed=0.38)

        self.at("packages entered")
        self.play(
            FadeOut(rings, run_time=0.3),
            FadeOut(room_grp, run_time=0.4),
            FadeOut(all_pkgs, run_time=0.4),
            FadeIn(mem2, run_time=0.45),
            FadeIn(prot2, run_time=0.45),
            FadeIn(dots_back_out, run_time=0.45),
            FadeIn(dots_back_in, run_time=0.45),
        )
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 3: HIGH SCHOOL — SEALED MEMBRANE SACS (Hex hops G7 -> HS)
# ------------------------------------------------------------------------------
class S03HsSacs(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge, tag_schematic("schematic"))

        # Carry membrane briefly before dissolving into sealed golden ring
        mem = membrane_strip(y=0.0, x0=-5.8, x1=5.8, thick=0.58, gap_x=0.0, gap_w=0.92, color=GOLD)
        prot = protein_block([0.0, 0.0, 0.0], length=0.82, width=0.68, color=TEAL, kind="channel")
        self.add(mem, prot)

        self.at("researchers isolate small")
        hop_badge(self, badge, 1, run_time=0.6)

        # Featured large sealed membrane sac (>= 60% frame height: diameter ~ 4.9 units)
        sac = membrane_ring(ORIGIN, radius=2.35, thick=0.28, color=GOLD)
        p_angles = [0.0, PI / 2, PI, -PI / 2, 0.72]
        sac_prots = VGroup(*[
            protein_block(
                np.array([np.cos(a) * 2.35, np.sin(a) * 2.35, 0.0]),
                angle=a - PI / 2, length=0.50, width=0.40, color=TEAL, kind="channel"
            )
            for a in p_angles
        ])
        in_dots = make_ring_drifters(10, ORIGIN, 0.25, 1.9, seed=31, radius=0.095, base_speed=0.38)
        out_plain = make_ring_drifters(16, ORIGIN, 2.85, 4.3, seed=32, radius=0.095, base_speed=0.38,
                                       avoid_badge=True, y_min=-2.55, y_max=2.9)
        sac_label = T("sealed membrane sac", size=28, color=GOLD, weight=BOLD).move_to([0.0, -3.15, 0])

        self.at("sealed sacs")
        self.play(
            ReplacementTransform(mem, sac, run_time=0.9),
            ReplacementTransform(prot, sac_prots, run_time=0.9),
            FadeIn(sac_label, run_time=0.6),
        )
        self.add(in_dots, out_plain)

        # Pull back just enough to show matching smaller background sacs in surrounding bath
        bg_sac1 = membrane_ring([4.85, 1.35, 0], radius=0.68, thick=0.14, color=GOLD)
        bg_sac2 = membrane_ring([4.95, -1.65, 0], radius=0.60, thick=0.14, color=GOLD)
        bg_sac3 = membrane_ring([-4.95, -1.35, 0], radius=0.65, thick=0.14, color=GOLD)
        bg_sacs = VGroup(bg_sac1, bg_sac2, bg_sac3)

        self.at("holds fluid")
        in_lbl = T("fluid", size=26, color=TEXT).move_to([0.0, 0.0, 0])
        self.play(FadeIn(bg_sacs, run_time=0.6), FadeIn(in_lbl, run_time=0.5))

        self.at("measure uptake")
        uptake_lbl = T("uptake", size=28, color=TEAL, weight=BOLD).move_to([0.0, 1.15, 0])
        in_arrow = Arrow([0.0, 2.85, 0], [0.0, 1.65, 0], color=TEAL, stroke_width=4.5, max_tip_length_to_length_ratio=0.22)
        in_arrow.layout_ok = True
        self.play(FadeIn(in_arrow, run_time=0.45), FadeIn(uptake_lbl, run_time=0.45))

        # Add magenta-outlined tracer dots ONLY in outer fluid
        out_tracers = make_ring_drifters(12, ORIGIN, 2.85, 4.45, tracer_idxs=range(12), seed=35, radius=0.105,
                                         base_speed=0.44, avoid_badge=True, y_min=-2.55, y_max=2.9)
        tracer_lbl = T("tracer added outside", size=26, color=MAGENTA, weight=BOLD).move_to([4.25, 2.85, 0])

        self.at("add tracer outside")
        self.play(
            FadeOut(in_lbl, run_time=0.3),
            FadeOut(uptake_lbl, run_time=0.3),
            FadeOut(in_arrow, run_time=0.3),
            FadeIn(out_tracers, run_time=0.7),
            FadeIn(tracer_lbl, run_time=0.5),
        )
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 4: HIGH SCHOOL — WHAT DRIVES INWARD MOVEMENT (gradient + ATP pump)
# ------------------------------------------------------------------------------
class S04HsDrive(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge, tag_schematic("schematic"))

        # Main sealed golden sac carried at left-center
        sac_c = np.array([-1.2, -0.15, 0.0])
        sac = membrane_ring(sac_c, radius=2.25, thick=0.26, color=GOLD)
        p_main = protein_block(sac_c + np.array([2.25, 0.0, 0.0]), angle=-PI / 2, length=0.56, width=0.46, color=TEAL, kind="channel")
        p_other1 = protein_block(sac_c + np.array([-2.25, 0.0, 0.0]), angle=PI / 2, length=0.50, width=0.40, color=TEAL, kind="channel")
        p_other2 = protein_block(sac_c + np.array([0.0, 2.25, 0.0]), angle=0.0, length=0.50, width=0.40, color=TEAL, kind="channel")

        # High outside density, low inside density (uncharged, no +/- signs)
        out_dots = make_ring_drifters(28, sac_c, 2.72, 3.82, tracer_idxs=(0, 3, 6, 9, 12, 15, 18, 21, 24),
                                      seed=41, radius=0.088, base_speed=0.42, avoid_badge=True, y_min=-2.9, y_max=2.45)
        in_dots = make_ring_drifters(6, sac_c, 0.2, 1.85, tracer_idxs=(1, 4), seed=42, radius=0.088, base_speed=0.38)

        self.add(sac, p_main, p_other1, p_other2, out_dots, in_dots)

        self.at("favor inward")
        tag_unch = T("uncharged substance", size=26, color=TEXT).move_to([3.8, 2.78, 0])
        self.play(FadeIn(tag_unch, run_time=0.5))

        self.at("more outside")
        more_lbl = T("more outside", size=26, color=MAGENTA, weight=BOLD).move_to([3.8, 1.85, 0])
        self.play(FadeIn(more_lbl, run_time=0.5))

        # Two thick inward arrows vs one thin outward arrow through the teal protein
        arr_in1 = Arrow(sac_c + [2.68, 0.28, 0], sac_c + [1.58, 0.28, 0], color=MAGENTA, stroke_width=5.0, buff=0.02, max_tip_length_to_length_ratio=0.22)
        arr_in2 = Arrow(sac_c + [2.68, -0.02, 0], sac_c + [1.58, -0.02, 0], color=SUBSTANCE, stroke_width=4.5, buff=0.02, max_tip_length_to_length_ratio=0.22)
        arr_out1 = Arrow(sac_c + [1.58, -0.34, 0], sac_c + [2.68, -0.34, 0], color=SUBSTANCE, stroke_width=2.6, buff=0.02, max_tip_length_to_length_ratio=0.18)
        for a in (arr_in1, arr_in2, arr_out1):
            a.layout_ok = True

        self.at("more crosses in")
        self.play(FadeIn(arr_in1), FadeIn(arr_in2), FadeIn(arr_out1), run_time=0.55)

        # Inset pump ring on the right using ATP fuel (ATP stays on fuel side!)
        inset_c = np.array([4.35, -0.55, 0.0])
        inset_box = RoundedRectangle(corner_radius=0.18, width=3.7, height=3.8,
                                     color=SUBTLE, stroke_width=2.4, fill_color=BG, fill_opacity=0.95).move_to(inset_c)
        inset_sac = membrane_ring(inset_c, radius=1.15, thick=0.18, color=GOLD)
        inset_pump = protein_block(inset_c + [0.0, 1.15, 0.0], angle=0.0, length=0.48, width=0.42, color=TEAL, kind="pump")
        pump_lbl = T("pump", size=24, color=TEAL, weight=BOLD).move_to(inset_c + [0.0, -1.55, 0])
        atp = atp_token(inset_c + [1.18, 1.25, 0.0])
        atp[0].set_fill(ORANGE, opacity=0.42)
        pdot = substance_dot(inset_c + [0.0, 1.66, 0.0], tracer=True, radius=0.095)
        inset_grp = VGroup(inset_box, inset_sac, inset_pump, pump_lbl, atp, pdot)

        self.at("pumps")
        self.play(
            FadeOut(more_lbl, run_time=0.3),
            FadeOut(arr_in1, run_time=0.25),
            FadeOut(arr_in2, run_time=0.25),
            FadeOut(arr_out1, run_time=0.25),
            FadeIn(inset_grp, run_time=0.55),
        )

        self.at("spend")
        # ATP docks on fuel side of pump (stays outside!)
        self.play(
            atp.animate.move_to(inset_c + [0.88, 1.28, 0.0]),
            run_time=0.55,
        )

        self.at("atp")
        # ATP is spent (dims & pill shrinks slightly; keep label >= 22 pt) as dot crosses through the pump
        self.play(
            pdot.animate.move_to(inset_c + [0.0, 0.28, 0.0]),
            atp[0].animate.scale(0.88).set_fill(ORANGE, opacity=0.04).set_stroke(opacity=0.35),
            atp[1].animate.set_opacity(0.4),
            run_time=0.85,
            rate_func=smooth,
        )

        self.at("move substances in")
        # Clear inset and return to passive arrows + increasing magenta tracer inside main sac
        new_in_tracers = make_ring_drifters(6, sac_c, 0.25, 1.75, tracer_idxs=range(6), seed=49, radius=0.09, base_speed=0.38)
        self.play(
            FadeOut(inset_grp, run_time=0.45),
            FadeIn(arr_in1, run_time=0.4),
            FadeIn(arr_in2, run_time=0.4),
            FadeIn(arr_out1, run_time=0.4),
            FadeIn(new_in_tracers, run_time=0.55),
        )
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 5: HIGH SCHOOL — CHILL, FILTER, WASH, MEASURE (early & late portions)
# ------------------------------------------------------------------------------
class S05HsMeasure(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge, tag_schematic("schematic"))

        # Unnumbered timeline along bottom
        tline = Arrow([-5.4, -2.55, 0], [3.9, -2.55, 0], color=TEXT, stroke_width=3.5, max_tip_length_to_length_ratio=0.08)
        tl_lbl = T("time (schematic)", size=24, color=SUBTLE).next_to(tline, DOWN, buff=0.14)
        tick1 = Line([-3.4, -2.72, 0], [-3.4, -2.38, 0], color=GOLD, stroke_width=4.0)
        tick2 = Line([1.4, -2.72, 0], [1.4, -2.38, 0], color=GOLD, stroke_width=4.0)
        tick1_lbl = T("early", size=24, color=GOLD).next_to(tick1, UP, buff=0.12)
        tick2_lbl = T("later", size=24, color=GOLD).next_to(tick2, UP, buff=0.12)
        self.add(tline, tl_lbl, tick1, tick2, tick1_lbl, tick2_lbl)

        # Portion chamber + filter mesh + detector amount bar on right
        filter_line = DashedLine([-3.8, -0.35, 0], [1.6, -0.35, 0], color=FILTER_C, stroke_width=5.5, dash_length=0.22)
        filter_lbl = T("filter", size=24, color=FILTER_C, weight=BOLD).next_to(filter_line, LEFT, buff=0.2)

        cold_halo = RoundedRectangle(corner_radius=0.25, width=4.8, height=2.2,
                                     color=ICE, stroke_width=3.0, fill_color=ICE, fill_opacity=0.0).move_to([-1.1, 0.85, 0])
        cold_lbl = T("cold", size=26, color=ICE, weight=BOLD).move_to([2.1, 1.55, 0])

        # Early portion: 2 small sealed sacs WITH teal proteins in their walls
        def make_assay_sac(center, r=0.68):
            ring = membrane_ring(center, radius=r, thick=0.14, color=GOLD)
            p_l = protein_block(center + [-r, 0.0, 0.0], angle=PI / 2, length=0.34, width=0.26, color=TEAL, kind="channel")
            p_r = protein_block(center + [r, 0.0, 0.0], angle=-PI / 2, length=0.34, width=0.26, color=TEAL, kind="channel")
            return VGroup(ring, p_l, p_r)

        def make_outside_loose(n, bounds, centers, r_excl, speed_tracker, seed=53, radius=0.078, base_speed=0.36):
            """Loose magenta dots strictly OUTSIDE both sacs (never crossing the walls)."""
            rng = np.random.default_rng(seed)
            x0, x1, y0, y1 = bounds
            grp = VGroup()
            for _ in range(n):
                for _try in range(80):
                    p = np.array([rng.uniform(x0 + 0.12, x1 - 0.12), rng.uniform(y0 + 0.12, y1 - 0.12), 0.0])
                    if all(np.linalg.norm(p - c) > r_excl for c in centers):
                        break
                d = substance_dot(p, tracer=True, radius=radius)
                ang = rng.uniform(0, TAU)
                spd = rng.uniform(0.65 * base_speed, 1.35 * base_speed)
                d._vel = np.array([np.cos(ang) * spd, np.sin(ang) * spd, 0.0])
                d._bounds = bounds
                d._centers = [np.array(c, dtype=float) for c in centers]
                d._rexcl = r_excl
                d._st = speed_tracker

                def _lupd(m, dt):
                    mult = m._st.get_value() if m._st is not None else 1.0
                    pos = m.get_center() + m._vel * (dt * mult)
                    bx0, bx1, by0, by1 = m._bounds
                    if pos[0] < bx0 + 0.10:
                        pos[0] = bx0 + 0.10
                        m._vel[0] = abs(m._vel[0])
                    elif pos[0] > bx1 - 0.10:
                        pos[0] = bx1 - 0.10
                        m._vel[0] = -abs(m._vel[0])
                    if pos[1] < by0 + 0.10:
                        pos[1] = by0 + 0.10
                        m._vel[1] = abs(m._vel[1])
                    elif pos[1] > by1 - 0.10:
                        pos[1] = by1 - 0.10
                        m._vel[1] = -abs(m._vel[1])
                    for c in m._centers:
                        rel = pos - c
                        dist = np.linalg.norm(rel)
                        if dist < m._rexcl and dist > 1e-6:
                            nrm = rel / dist
                            pos = c + nrm * m._rexcl
                            m._vel = m._vel - 2 * np.dot(m._vel, nrm) * nrm
                    m.move_to(pos)

                d.add_updater(_lupd)
                grp.add(d)
            return grp

        spd1 = ValueTracker(1.0)
        s1a_c, s1b_c = np.array([-2.1, 0.85, 0]), np.array([0.0, 0.85, 0])
        s1a = make_assay_sac(s1a_c, r=0.68)
        s1b = make_assay_sac(s1b_c, r=0.68)
        in1a = make_ring_drifters(2, s1a_c, 0.1, 0.44, tracer_idxs=range(2), seed=51, radius=0.08, speed_tracker=spd1, base_speed=0.32)
        in1b = make_ring_drifters(1, s1b_c, 0.1, 0.44, tracer_idxs=range(1), seed=52, radius=0.08, speed_tracker=spd1, base_speed=0.32)
        loose1 = make_outside_loose(10, (-3.35, 1.15, 0.05, 1.80), [s1a_c, s1b_c], r_excl=0.92, speed_tracker=spd1, seed=53)

        # Amount bar at right (no scale, labeled schematic)
        bar_val = ValueTracker(0.0)
        bar = tally_bar(bar_val, max_count=1.0, pos=[4.85, 0.05, 0], height=2.8, width=0.58, label="uptake")

        self.add(filter_line, filter_lbl, cold_halo, s1a, s1b, in1a, in1b, loose1, bar)

        # Highlight 'early' tick on the timeline as the early portion is processed
        early_hl = tick1_lbl.copy().set_color(MAGENTA).scale(1.12)
        self.at("chill a sample")
        self.play(
            cold_halo.animate.set_fill(ICE, opacity=0.16),
            FadeIn(cold_lbl, run_time=0.4),
            spd1.animate.set_value(0.10),
            tick1.animate.set_color(MAGENTA).scale(1.25),
            Transform(tick1_lbl, early_hl),
            run_time=0.6,
        )

        self.at("catch its sacs")
        # Drop sacs gently onto the TOP of the filter line (update loose centers too!)
        shift_d = DOWN * 0.28
        for d in loose1:
            d._centers = [c + shift_d for c in d._centers]
            d._bounds = (-3.35, 1.15, -0.23, 1.52)
        self.play(
            s1a.animate.shift(shift_d),
            s1b.animate.shift(shift_d),
            in1a.animate.shift(shift_d),
            in1b.animate.shift(shift_d),
            cold_halo.animate.shift(shift_d),
            run_time=0.75,
        )

        self.at("tracer free wash")
        wash_lbl = T("wash", size=26, color=ICE, weight=BOLD).move_to([2.1, 0.55, 0])
        wash_arr = Arrow([-3.1, -0.70, 0], [1.4, -1.35, 0], color=ICE, stroke_width=4.0, max_tip_length_to_length_ratio=0.15)
        wash_arr.layout_ok = True
        loose1.clear_updaters()
        for d in loose1:
            d.clear_updaters()
        self.play(
            FadeIn(wash_lbl, run_time=0.3),
            FadeIn(wash_arr, run_time=0.3),
            loose1.animate.shift(DOWN * 1.9 + RIGHT * 1.2).set_opacity(0.0),
            run_time=0.95,
        )
        self.remove(loose1)

        self.at("label left")
        self.play(
            FadeOut(wash_arr, run_time=0.25),
            FadeOut(wash_lbl, run_time=0.25),
            bar_val.animate.set_value(0.32),
            run_time=0.75,
        )

        # Quick repeat for a SEPARATE LATER portion: swap sacs out, highlight 'later' tick!
        self.at("estimates uptake")
        spd2 = ValueTracker(0.10)
        s2a_c, s2b_c = s1a_c + shift_d, s1b_c + shift_d
        s2a = make_assay_sac(s2a_c, r=0.68)
        s2b = make_assay_sac(s2b_c, r=0.68)
        in2a = make_ring_drifters(5, s2a_c, 0.1, 0.44, tracer_idxs=range(5), seed=55, radius=0.075, speed_tracker=spd2, base_speed=0.28)
        in2b = make_ring_drifters(3, s2b_c, 0.1, 0.44, tracer_idxs=range(3), seed=56, radius=0.075, speed_tracker=spd2, base_speed=0.28)
        portion2 = VGroup(s2a, s2b, in2a, in2b)
        later_hl = tick2_lbl.copy().set_color(MAGENTA).scale(1.12)
        early_back = T("early", size=24, color=GOLD).move_to(tick1_lbl.get_center())

        self.play(
            VGroup(s1a, s1b, in1a, in1b).animate.shift(LEFT * 1.15).set_opacity(0.0),
            tick1.animate.set_color(GOLD).scale(0.8),
            Transform(tick1_lbl, early_back),
            tick2.animate.set_color(MAGENTA).scale(1.25),
            Transform(tick2_lbl, later_hl),
            FadeIn(portion2, shift=LEFT * 1.15),
            bar_val.animate.set_value(0.85),
            run_time=0.85,
        )
        self.remove(s1a, s1b, in1a, in1b)
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 6: HIGH SCHOOL — QUICK USES (no people, no big cards)
# ------------------------------------------------------------------------------
class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge, tag_schematic("schematic"))

        # Keep sac + label meter at left
        sac_c = np.array([-3.0, -0.35, 0.0])
        sac = membrane_ring(sac_c, radius=1.55, thick=0.22, color=GOLD)
        p1 = protein_block(sac_c + [1.55, 0, 0], angle=-PI / 2, length=0.44, width=0.36, color=TEAL)
        p2 = protein_block(sac_c + [-1.55, 0, 0], angle=PI / 2, length=0.44, width=0.36, color=TEAL)
        dots = make_ring_drifters(8, sac_c, 0.15, 1.25, tracer_idxs=(0, 2, 4, 6), seed=61, radius=0.08, base_speed=0.32)
        bar_val = ValueTracker(0.68)
        bar = tally_bar(bar_val, max_count=1.0, pos=[-0.4, -0.35, 0], height=2.2, width=0.42, label="uptake")
        self.add(sac, p1, p2, dots, bar)

        # Helper to build small sample vials / test tubes (pure objects, no people)
        def drug_vial(pos):
            body = RoundedRectangle(corner_radius=0.14, width=1.15, height=1.65, color=TEXT, stroke_width=3.2, fill_color="#1A2029", fill_opacity=0.9)
            cap = RoundedRectangle(corner_radius=0.06, width=0.95, height=0.32, color=GOLD, stroke_width=2.8, fill_color=GOLD, fill_opacity=0.5).next_to(body, UP, buff=0.0)
            dot = substance_dot(body.get_center() + DOWN * 0.2, tracer=True, radius=0.14)
            tag = T("drug", size=24, color=TEXT).next_to(body, RIGHT, buff=0.28)
            job = T("pharmacologist", size=28, color=TEAL, weight=BOLD).next_to(body, DOWN, buff=0.32)
            return VGroup(body, cap, dot, tag, job).move_to(pos)

        def test_tube(pos, substance_name, job_title):
            body = RoundedRectangle(corner_radius=0.38, width=0.82, height=1.95, color=TEXT, stroke_width=3.2, fill_color="#1A2029", fill_opacity=0.9)
            rim = Line(body.get_corner(UL) + LEFT * 0.1, body.get_corner(UR) + RIGHT * 0.1, color=TEXT, stroke_width=4.0)
            dot = substance_dot(body.get_center() + DOWN * 0.35, tracer=True, radius=0.13)
            tag = T(substance_name, size=24, color=TEXT).next_to(body, RIGHT, buff=0.28)
            job = T(job_title, size=28, color=TEAL, weight=BOLD).next_to(body, DOWN, buff=0.32)
            return VGroup(body, rim, dot, tag, job).move_to(pos)

        obj_pos = np.array([3.2, -0.15, 0.0])
        v1 = drug_vial(obj_pos)
        v2 = test_tube(obj_pos, "sugar", "nutrition scientist")
        v3 = test_tube(obj_pos, "neurotransmitter", "neuroscientist")

        self.at("pharmacologists")
        self.play(FadeIn(v1, shift=UP * 0.18, run_time=0.45))

        self.at("nutrition scientists")
        self.play(FadeOut(v1, run_time=0.25), FadeIn(v2, shift=UP * 0.18, run_time=0.45))

        self.at("neuroscientists")
        self.play(FadeOut(v2, run_time=0.25), FadeIn(v3, shift=UP * 0.18, run_time=0.45))

        self.finish()


# ------------------------------------------------------------------------------
# SCENE 7: COLLEGE — PURIFY & RECONSTITUTE (Hex hops HS -> College)
# ------------------------------------------------------------------------------
class S07ColRebuild(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge, tag_schematic("schematic"))

        # Cell sac on left with several distinct teal protein shapes
        cell_c = np.array([-3.0, -0.45, 0.0])
        cell_sac = membrane_ring(cell_c, radius=1.95, thick=0.24, color=GOLD)
        cell_lbl = T("cell membrane sac", size=24, color=GOLD, weight=BOLD).next_to(cell_sac, DOWN, buff=0.22)

        kinds = [("channel", 0.35), ("pump", 1.55), ("carrier", 2.75), ("solid", 4.15), ("channel", 5.25)]
        prots = VGroup()
        for k, ang in kinds:
            p = protein_block(cell_c + [np.cos(ang) * 1.95, np.sin(ang) * 1.95, 0],
                              angle=ang - PI / 2, length=0.52, width=0.42, color=TEAL, kind=k)
            prots.add(p)
        in_dots = make_ring_drifters(6, cell_c, 0.2, 1.5, seed=71, radius=0.08, base_speed=0.30)

        self.add(cell_sac, prots, in_dots, cell_lbl)

        self.at("cells contain many")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("uptake alone")
        q_lbl = T("which protein?", size=28, color=GOLD, weight=BOLD).move_to([2.9, 1.85, 0])
        self.play(FadeIn(q_lbl, run_time=0.5))

        # Copy one purified candidate protein (do NOT strip the cell sac!)
        candidate = protein_block(cell_c + [np.cos(0.35) * 1.95, np.sin(0.35) * 1.95, 0],
                                  angle=0.0, length=0.62, width=0.50, color=TEAL, kind="channel")
        cand_lbl = T("purified candidate", size=26, color=TEAL, weight=BOLD).move_to([0.2, 1.35, 0])

        self.at("purify a candidate")
        self.play(
            FadeOut(q_lbl, run_time=0.3),
            candidate.animate.move_to([0.2, 0.4, 0]),
            FadeIn(cand_lbl, run_time=0.45),
            run_time=0.9,
        )

        # Assemble clean empty golden artificial liposome at right
        lipo_c = np.array([3.35, -0.45, 0.0])
        lipo = membrane_ring(lipo_c, radius=1.65, thick=0.22, color=GOLD)
        lipo_lbl = T("liposome", size=28, color=GOLD, weight=BOLD).next_to(lipo, DOWN, buff=0.22)

        self.at("liposomes")
        self.play(
            Create(lipo, run_time=0.7),
            FadeIn(lipo_lbl, run_time=0.5),
        )

        # Insert candidate protein into liposome wall
        self.at("insert it")
        target_pos = lipo_c + np.array([0.0, 1.65, 0.0])
        self.play(
            candidate.animate.move_to(target_pos),
            FadeOut(cand_lbl, run_time=0.3),
            run_time=0.85,
        )

        self.at("reconstitution")
        recon_lbl = T("reconstitution", size=30, color=TEAL, weight=BOLD).move_to([3.35, 2.05, 0])
        self.play(FadeIn(recon_lbl, run_time=0.5))
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 8: COLLEGE — MATCHED COMPARISON & COMPUTED UPTAKE PLOT
# ------------------------------------------------------------------------------
def build_readout_plot(box=(-5.4, 5.2, -2.55, 0.55)):
    """Shared computed plot for s08, s09, s10_pause, s11."""
    P = Plot(
        box=box,
        xr=(0, T_MAX),
        yr=(0, 1.15),
        xticks=(),
        yticks=(),
        xlabel="time",
        ylabel="tracer inside",
        color=SUBTLE,
        size=22,
        label_size=26,
        stroke=3.2,
    )
    return P


class S08ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge, tag_schematic("schematic"))

        # Top row: two matching liposomes (same size, same area, no ATP)
        lp_c = np.array([-1.7, 0.15, 0.0])
        lf_c = np.array([2.6, 0.15, 0.0])

        lp = membrane_ring(lp_c, radius=1.25, thick=0.18, color=GOLD)
        lp_prot = protein_block(lp_c + [0.0, 1.25, 0.0], length=0.46, width=0.38, color=TEAL, kind="channel")
        lp_lbl = T("with protein", size=24, color=TEAL, weight=BOLD).next_to(lp, DOWN, buff=0.98)

        lf = membrane_ring(lf_c, radius=1.25, thick=0.18, color=GOLD)
        lf_lbl = T("protein-free", size=24, color=GOLD, weight=BOLD).next_to(lf, DOWN, buff=0.98)

        out_p = make_ring_drifters(10, lp_c, 1.50, 1.92, tracer_idxs=(0, 2, 4, 6, 8), seed=81, radius=0.075, base_speed=0.28)
        out_f = make_ring_drifters(10, lf_c, 1.50, 1.92, tracer_idxs=(0, 2, 4, 6, 8), seed=82, radius=0.075, base_speed=0.28)

        self.add(lp, lp_prot, lp_lbl, lf, lf_lbl, out_p, out_f)

        self.at("equal membrane area")
        eq_lbl = T("equal area", size=24, color=TEXT).move_to([0.45, -1.65, 0])
        self.play(FadeIn(eq_lbl, run_time=0.45))

        self.at("needs no energy")
        no_fuel = T("no fuel", size=26, color=GOLD, weight=BOLD).move_to([0.45, 1.85, 0])
        self.play(FadeOut(eq_lbl, run_time=0.25), FadeIn(no_fuel, run_time=0.45))

        # Plot underneath; shrink liposomes up above it
        P = build_readout_plot(box=(-5.2, 4.9, -2.55, 0.45))
        t_tr = ValueTracker(0.0)
        p_val = ValueTracker(0.0)
        f_val = ValueTracker(0.0)

        in_p_dots = make_curve_driven_ring_dots(12, [-0.65, 2.05, 0], 0.56, p_val, seed=85, radius=0.065, speed=0.18)
        in_f_dots = make_curve_driven_ring_dots(12, [2.65, 2.05, 0], 0.56, f_val, seed=86, radius=0.065, speed=0.18)

        self.at("inside matches outside")
        self.play(FadeOut(no_fuel, run_time=0.25), run_time=0.25)

        self.at("plot tracer")
        # Shrink both sets cleanly to top band above the plot
        small_lp = VGroup(lp, lp_prot)
        small_lf = VGroup(lf)
        self.play(
            FadeOut(out_p, run_time=0.3),
            FadeOut(out_f, run_time=0.3),
            FadeOut(lp_lbl, run_time=0.3),
            FadeOut(lf_lbl, run_time=0.3),
            small_lp.animate.scale(0.62).move_to([-0.65, 2.05, 0]),
            small_lf.animate.scale(0.62).move_to([2.65, 2.05, 0]),
            Create(P, run_time=0.7),
        )
        slp_lbl = T("with protein", size=24, color=TEAL, weight=BOLD).next_to(small_lp, LEFT, buff=0.25)
        slf_lbl = T("protein-free", size=24, color=GOLD, weight=BOLD).next_to(small_lf, RIGHT, buff=0.25)
        self.add(in_p_dots, in_f_dots, slp_lbl, slf_lbl)

        # Live solid teal curve & dashed golden curve
        def dashed_free():
            t1 = t_tr.get_value()
            if t1 < 0.25:
                return VGroup()
            return DashedVMobject(P.curve(F_FREE, 0, t1, color=GOLD, width=5.5), num_dashes=max(2, int(t1 * 1.4)), dashed_ratio=0.55)

        live_prot = P.live_curve(F_PROT, t_tr, color=TEAL, width=6.0)
        live_free = always_redraw(dashed_free)
        dot_prot = P.dot(lambda: t_tr.get_value(), lambda: F_PROT(t_tr.get_value()), color=TEAL, ring=TEXT, radius=0.10)
        dot_free = P.dot(lambda: t_tr.get_value(), lambda: F_FREE(t_tr.get_value()), color=GOLD, ring=TEXT, radius=0.10)
        self.add(live_prot, live_free, dot_prot, dot_free)

        def sync_vals(m, dt):
            tv = t_tr.get_value()
            p_val.set_value(F_PROT(tv))
            f_val.set_value(F_FREE(tv))

        driver = Mobject()
        driver.add_updater(sync_vals)
        self.add(driver)

        self.play(t_tr.animate.set_value(T_MAX), run_time=2.4, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 9: COLLEGE — PREDICT (same plot, highlight start, ask question)
# ------------------------------------------------------------------------------
def build_predict_backdrop(show_guide=True, show_box=True):
    """Shared backdrop for s09_col_predict and s10_pause."""
    P = build_readout_plot(box=(-5.2, 4.9, -2.15, 0.75))
    c_prot = P.curve(F_PROT, 0, T_MAX, color=TEAL, width=6.0)
    c_free = DashedVMobject(P.curve(F_FREE, 0, T_MAX, color=GOLD, width=5.5), num_dashes=32, dashed_ratio=0.55)

    # Top matching mini-liposomes with gentle drifting magenta dots (shifted right clear of College badge)
    lp_c = np.array([-0.65, 2.25, 0.0])
    lf_c = np.array([2.65, 2.25, 0.0])
    lp = membrane_ring(lp_c, radius=0.76, thick=0.13, color=GOLD)
    lp_prot = protein_block(lp_c + [0.0, 0.76, 0.0], length=0.32, width=0.26, color=TEAL, kind="channel")
    lf = membrane_ring(lf_c, radius=0.76, thick=0.13, color=GOLD)
    slp_lbl = T("with protein", size=24, color=TEAL, weight=BOLD).next_to(lp, LEFT, buff=0.24)
    slf_lbl = T("protein-free", size=24, color=GOLD, weight=BOLD).next_to(lf, RIGHT, buff=0.24)

    # Top matching mini-liposomes with gentle drifting magenta dots matching curves at T_MAX
    # (10 well-spaced dots for with-protein, 9 for protein-free — matching F_PROT=1.0 vs F_FREE=0.89)
    d_p = make_ring_drifters(10, lp_c, 0.08, 0.54, tracer_idxs=range(10), seed=94, radius=0.062, base_speed=0.14)
    d_f = make_ring_drifters(9, lf_c, 0.08, 0.54, tracer_idxs=range(9), seed=97, radius=0.062, base_speed=0.14)

    grp = VGroup(P, c_prot, c_free, lp, lp_prot, lf, slp_lbl, slf_lbl, d_p, d_f, tag_schematic("schematic"))
    if show_guide:
        guide = P.hline(1.0, label="same plateau", color=SUBTLE, size=22, dashed=True)
        grp.add(guide)
    if show_box:
        p0 = P.pt(0, 0)
        p1 = P.pt(3.5, 0.92)
        box_m = Rectangle(width=p1[0] - p0[0], height=p1[1] - p0[1], color=TEXT, stroke_width=3.2).move_to((p0 + p1) / 2)
        box_m.layout_ok = True
        grp.add(box_m)
    return grp


class S09ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        bg = build_predict_backdrop(show_guide=False, show_box=False)
        self.add(bg)
        P = bg[0]

        self.at("same amount inside")
        guide = P.hline(1.0, label="same plateau", color=SUBTLE, size=22, dashed=True)
        self.play(Create(guide, run_time=0.6))

        self.at("near the start")
        p0 = P.pt(0, 0)
        p1 = P.pt(3.5, 0.92)
        box_m = Rectangle(width=p1[0] - p0[0], height=p1[1] - p0[1], color=TEXT, stroke_width=3.2).move_to((p0 + p1) / 2)
        box_m.layout_ok = True
        self.play(Create(box_m, run_time=0.55))

        self.at("which set")
        q = question_card("Which had faster uptake?", color=GOLD, size=32, y=-3.15)
        self.play(FadeIn(q, run_time=0.5))
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 10: PREDICT PAUSE (silent 4.5 s, no level badge)
# ------------------------------------------------------------------------------
class S10Pause(PredictPause):
    QUESTION = "Which had faster uptake?"
    OPTIONS = ()
    CARD = {"y": -3.15, "size": 32}
    RING_AT = (6.05, -2.25, 0)
    SECONDS = 4.5

    def backdrop(self):
        return build_predict_backdrop(show_guide=True, show_box=True)


# ------------------------------------------------------------------------------
# SCENE 11: COLLEGE — ANSWER & INITIAL FLUX FORMULA
# ------------------------------------------------------------------------------
class S11ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge, tag_schematic("schematic"))

        P = build_readout_plot(box=(-5.2, 4.9, -2.05, 0.75))
        c_prot = P.curve(F_PROT, 0, T_MAX, color=TEAL, width=6.0)
        c_free = DashedVMobject(P.curve(F_FREE, 0, T_MAX, color=GOLD, width=5.5), num_dashes=32, dashed_ratio=0.55)

        lp_c = np.array([-0.65, 2.25, 0.0])
        lf_c = np.array([2.65, 2.25, 0.0])
        lp = membrane_ring(lp_c, radius=0.76, thick=0.13, color=GOLD)
        lp_prot = protein_block(lp_c + [0.0, 0.76, 0.0], length=0.32, width=0.26, color=TEAL, kind="channel")
        lf = membrane_ring(lf_c, radius=0.76, thick=0.13, color=GOLD)
        slp_lbl = T("with protein", size=24, color=TEAL, weight=BOLD).next_to(lp, LEFT, buff=0.24)
        slf_lbl = T("protein-free", size=24, color=GOLD, weight=BOLD).next_to(lf, RIGHT, buff=0.24)

        # Both liposomes reset cleanly to the early interval T_INIT:
        # F_PROT(2.0) ≈ 0.59 -> 6 dots, F_FREE(2.0) ≈ 0.16 -> 2 dots
        d_p = make_ring_drifters(6, lp_c, 0.08, 0.54, tracer_idxs=range(6), seed=111, radius=0.065, base_speed=0.18)
        d_f = make_ring_drifters(2, lf_c, 0.08, 0.54, tracer_idxs=range(2), seed=112, radius=0.065, base_speed=0.14)

        self.add(P, c_prot, c_free, lp, lp_prot, lf, slp_lbl, slf_lbl, d_p, d_f)

        # Highlight identical short initial interval [0, T_INIT]
        x_t = P.pt(T_INIT, 0)[0]
        v_end = DashedLine([x_t, P.y0, 0], [x_t, P.y1, 0], color=SUBTLE, stroke_width=2.6)
        v_end.layout_ok = True

        y_p = P.pt(T_INIT, F_PROT(T_INIT))[1]
        y_f = P.pt(T_INIT, F_FREE(T_INIT))[1]

        # Both vertical gain bars sit directly at the SAME time coordinate x_t
        br_prot = Line([x_t - 0.035, P.y0, 0], [x_t - 0.035, y_p, 0], color=MAGENTA, stroke_width=6.0)
        br_free = Line([x_t + 0.035, P.y0, 0], [x_t + 0.035, y_f, 0], color=GOLD, stroke_width=5.5)
        dot_p = Dot(P.pt(T_INIT, F_PROT(T_INIT)), radius=0.085, color=MAGENTA, stroke_color=TEXT, stroke_width=1.8)
        dot_f = Dot(P.pt(T_INIT, F_FREE(T_INIT)), radius=0.085, color=GOLD, stroke_color=TEXT, stroke_width=1.8)
        br_prot.layout_ok = br_free.layout_ok = dot_p.layout_ok = dot_f.layout_ok = True

        self.at("gained more tracer")
        self.play(Create(v_end), Create(br_prot), Create(br_free), FadeIn(dot_p), FadeIn(dot_f), run_time=0.7)

        self.at("flows back out")
        back_tag = T("little backflow yet", size=24, color=MAGENTA, weight=BOLD).move_to([0.25, P.y1 + 0.14, 0])
        self.play(FadeIn(back_tag, run_time=0.45))

        # Formula built cleanly below plot in bottom band
        f_gain = T("tracer gained", size=28, color=MAGENTA, weight=BOLD)
        f_div1 = T("÷", size=28, color=TEXT)
        f_time = T("time", size=28, color=TEXT)
        f_div2 = T("÷", size=28, color=TEXT)
        f_area = T("area", size=28, color=TEXT)
        formula = VGroup(f_gain, f_div1, f_time, f_div2, f_area).arrange(RIGHT, buff=0.18).move_to([0.0, -2.95, 0])
        flux_lbl = T("inward flux", size=26, color=TEAL, weight=BOLD).next_to(formula, DOWN, buff=0.12)

        self.at("tracer gained")
        self.play(FadeIn(f_gain, run_time=0.4))

        self.at("divided by time")
        self.play(FadeIn(f_div1, run_time=0.25), FadeIn(f_time, run_time=0.35))

        self.at("membrane area")
        self.play(FadeIn(f_div2, run_time=0.25), FadeIn(f_area, run_time=0.35))

        self.at("inward flux")
        self.play(FadeIn(flux_lbl, run_time=0.45))

        self.at("protein alone")
        halo = Circle(radius=0.36, color=TEAL, stroke_width=4.5).move_to(lp_prot.get_center())
        halo.layout_ok = True
        self.play(Create(halo, run_time=0.5), lp_prot.animate.scale(1.2), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 12: GRADUATE — THREE CONTROLS (Hex hops College -> Graduate)
# ------------------------------------------------------------------------------
class S12GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge, tag_schematic("schematic"))

        # Panel 1: Magnified initial region + failure case inset (leaky bare membrane)
        P_ok = Plot(box=(-5.4, -0.55, -2.15, 0.95), xr=(0, 6.0), yr=(0, 1.05),
                    xlabel="time", ylabel="tracer inside", color=SUBTLE, label_size=24, stroke=3.0)
        c_ok_p = P_ok.curve(F_PROT, 0, 6.0, color=TEAL, width=5.5)
        c_ok_f = DashedVMobject(P_ok.curve(F_FREE, 0, 6.0, color=GOLD, width=5.0), num_dashes=16, dashed_ratio=0.55)
        ok_lbl = T("low leak (good)", size=24, color=TEAL, weight=BOLD).move_to([-1.75, 1.35, 0])

        P_bad = Plot(box=(0.8, 5.4, -2.15, 0.95), xr=(0, 6.0), yr=(0, 1.05),
                     xlabel="time", ylabel="tracer inside", color=SUBTLE, label_size=24, stroke=3.0)
        c_bad_p = P_bad.curve(F_PROT, 0, 6.0, color=TEAL, width=5.5)
        t_leak = ValueTracker(0.0)
        def leak_live():
            t1 = max(0.25, t_leak.get_value())
            return DashedVMobject(P_bad.curve(F_LEAK, 0, t1, color=GOLD, width=5.0), num_dashes=max(2, int(t1 * 2.5)), dashed_ratio=0.55)
        c_bad_f = always_redraw(leak_live)
        bad_lbl = T("failure case: leaky", size=24, color=GOLD, weight=BOLD).move_to([4.15, 1.35, 0])

        self.add(P_ok, c_ok_p, c_ok_f, ok_lbl)

        self.at("protein free sacs")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("effect gets lost")
        self.play(Create(P_bad, run_time=0.45), Create(c_bad_p, run_time=0.45), FadeIn(bad_lbl, run_time=0.4))
        self.add(c_bad_f)
        self.play(t_leak.animate.set_value(6.0), run_time=1.3, rate_func=linear)

        # Panel 2: Trapped blue marker stays inside both sets vs escapes damaged sac
        c_p2 = np.array([-3.7, -0.35, 0])
        c_f2 = np.array([-0.2, -0.35, 0])
        c_d2 = np.array([3.6, -0.35, 0])
        s_p2 = membrane_ring(c_p2, radius=1.08, thick=0.16, color=GOLD)
        s_p2_pr = protein_block(c_p2 + [0, 1.08, 0], length=0.38, width=0.32, color=TEAL)
        s_f2 = membrane_ring(c_f2, radius=1.08, thick=0.16, color=GOLD)
        # Damaged sac with visible gap on right
        s_d2 = Arc(radius=1.08, start_angle=0.35, angle=TAU - 0.70, arc_center=c_d2, color=GOLD, stroke_width=8.5)
        s_d2.layout_ok = True

        mk_p = make_ring_drifters(6, c_p2, 0.1, 0.72, seed=121, color_fn=lambda p: marker_dot(p, 0.085), base_speed=0.25)
        mk_f = make_ring_drifters(6, c_f2, 0.1, 0.72, seed=122, color_fn=lambda p: marker_dot(p, 0.085), base_speed=0.25)
        mk_d_stay = make_ring_drifters(3, c_d2, 0.1, 0.65, seed=123, color_fn=lambda p: marker_dot(p, 0.085), base_speed=0.22)
        mk_d_esc = VGroup(*[marker_dot(c_d2 + [0.45, (i - 1) * 0.25, 0], 0.085) for i in range(3)])

        l_p2 = T("with protein", size=24, color=TEAL, weight=BOLD).next_to(s_p2, DOWN, buff=0.2)
        l_f2 = T("protein-free", size=24, color=GOLD, weight=BOLD).next_to(s_f2, DOWN, buff=0.2)
        l_d2 = T("damaged", size=24, color=MAGENTA, weight=BOLD).next_to(s_d2, DOWN, buff=0.2)
        mk_tag = T("trapped marker", size=26, color=MARKER, weight=BOLD).move_to([0.0, 1.35, 0])

        self.at("trapped marker")
        self.play(
            FadeOut(VGroup(P_ok, c_ok_p, c_ok_f, ok_lbl, P_bad, c_bad_p, c_bad_f, bad_lbl), run_time=0.4),
            FadeIn(VGroup(s_p2, s_p2_pr, s_f2, s_d2, l_p2, l_f2, l_d2, mk_tag), run_time=0.5),
            FadeIn(VGroup(mk_p, mk_f, mk_d_stay, mk_d_esc), run_time=0.5),
        )

        self.at("escape reveals")
        self.play(
            mk_d_esc[0].animate.move_to(c_d2 + [1.85, 0.45, 0]),
            mk_d_esc[1].animate.move_to(c_d2 + [2.05, 0.0, 0]),
            mk_d_esc[2].animate.move_to(c_d2 + [1.80, -0.45, 0]),
            run_time=1.0,
        )

        # Panel 3: Purity check (gel lanes: single candidate band vs failed sample + contaminant)
        lane_good = RoundedRectangle(corner_radius=0.1, width=1.6, height=2.9, color=TEXT, stroke_width=2.6).move_to([-2.4, -0.35, 0])
        band_c1 = Rectangle(width=1.2, height=0.24, color=TEAL, fill_color=TEAL, fill_opacity=0.95, stroke_width=0).move_to([-2.4, 0.15, 0])
        good_lbl = T("candidate only", size=24, color=TEAL, weight=BOLD).next_to(lane_good, DOWN, buff=0.2)

        lane_bad = RoundedRectangle(corner_radius=0.1, width=1.6, height=2.9, color=TEXT, stroke_width=2.6).move_to([1.2, -0.35, 0])
        band_c2 = Rectangle(width=1.2, height=0.24, color=TEAL, fill_color=TEAL, fill_opacity=0.95, stroke_width=0).move_to([1.2, 0.15, 0])
        band_cont = Rectangle(width=1.2, height=0.22, color=CONTAM, fill_color=CONTAM, fill_opacity=0.95, stroke_width=0).move_to([1.2, -0.85, 0])
        bad_lane_lbl = T("failed sample", size=24, color=CONTAM, weight=BOLD).next_to(lane_bad, DOWN, buff=0.2)

        contam_shape = protein_block([3.7, -0.35, 0], length=0.68, width=0.58, color=CONTAM, kind="contam")
        contam_lbl = T("contaminant", size=24, color=CONTAM, weight=BOLD).next_to(contam_shape, DOWN, buff=0.26)
        c_arrow = DashedLine([3.7, 0.78, 0], [3.7, 0.08, 0], color=MAGENTA, stroke_width=4.5, dash_length=0.13)
        c_arrow.add_tip(tip_length=0.22, tip_width=0.20)
        c_arrow.layout_ok = True
        pc_lbl = T("possible cause", size=24, color=MAGENTA, weight=BOLD).next_to(c_arrow, UP, buff=0.16)

        self.at("purity check")
        self.play(
            FadeOut(VGroup(s_p2, s_p2_pr, s_f2, s_d2, l_p2, l_f2, l_d2, mk_tag, mk_p, mk_f, mk_d_stay, mk_d_esc), run_time=0.4),
            FadeIn(VGroup(lane_good, band_c1, good_lbl, lane_bad, band_c2, bad_lane_lbl), run_time=0.5),
        )

        self.at("contaminant")
        self.play(
            FadeIn(band_cont, run_time=0.35),
            FadeIn(contam_shape, run_time=0.35),
            FadeIn(contam_lbl, run_time=0.35),
            Create(c_arrow, run_time=0.45),
            FadeIn(pc_lbl, run_time=0.4),
        )
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 13: GRADUATE — NEGATIVE RESULTS (wrong way pump, missing partner)
# ------------------------------------------------------------------------------
class S13GradNegative(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge, tag_schematic("schematic"))

        # Coincident traces: no extra uptake
        P = Plot(box=(-4.8, 1.4, -1.95, 0.95), xr=(0, T_MAX), yr=(0, 1.15),
                 xlabel="time", ylabel="tracer inside", color=SUBTLE, label_size=26, stroke=3.2)
        c1 = P.curve(F_FREE, 0, T_MAX, color=TEAL, width=6.0)
        c2 = DashedVMobject(P.curve(F_FREE, 0, T_MAX, color=GOLD, width=5.5), num_dashes=26, dashed_ratio=0.55)
        no_ex = T("no extra uptake", size=28, color=GOLD, weight=BOLD).move_to([0.05, 1.35, 0])
        self.add(P, c1, c2, no_ex)

        # Case 1: Wrong orientation pump (no tracer moving OUT of empty sac!)
        p_c = np.array([4.1, -0.35, 0])
        p_sac = membrane_ring(p_c, radius=1.22, thick=0.18, color=GOLD)
        p_pump = protein_block(p_c + [0, 1.22, 0], angle=PI, length=0.46, width=0.38, color=TEAL, kind="pump")
        p_pump_lbl = T("pump", size=22, color=TEAL, weight=BOLD).next_to(p_pump, RIGHT, buff=0.22).shift(UP * 0.22)
        p_out_dots = make_ring_drifters(6, p_c, 1.55, 1.95, tracer_idxs=range(6), seed=131, radius=0.075, base_speed=0.22)
        wrong_arr = DashedLine(p_c + [0, 0.45, 0], p_c + [0, 1.95, 0], color=MAGENTA, stroke_width=4.0, dash_length=0.12)
        wrong_arr.add_tip(tip_length=0.2, tip_width=0.18)
        wrong_arr.layout_ok = True
        wrong_lbl = T("wrong orientation\n(possible)", size=24, color=MAGENTA, weight=BOLD).next_to(p_sac, DOWN, buff=0.25)
        wrong_grp = VGroup(p_sac, p_pump, p_pump_lbl, p_out_dots, wrong_arr, wrong_lbl)

        self.at("pump may face")
        self.play(FadeIn(wrong_grp, run_time=0.55))

        # Case 2: Missing partner vs possible rescue docking
        gap_c = np.array([3.6, -0.25, 0])
        part_sac = membrane_ring(gap_c, radius=1.22, thick=0.18, color=GOLD)
        cand = protein_block(gap_c + [-0.26, 1.22, 0], length=0.46, width=0.36, color=TEAL, kind="channel")
        partner = protein_block(gap_c + [1.25, 1.85, 0], length=0.46, width=0.34, color=TEAL, kind="solid")
        part_lbl = T("needs partner\n(possible)", size=24, color=TEAL, weight=BOLD).next_to(part_sac, DOWN, buff=0.25)
        rescue_dot = substance_dot(gap_c + [0.0, 1.85, 0], tracer=True, radius=0.095)
        part_grp = VGroup(part_sac, cand, partner, part_lbl, rescue_dot)

        self.at("need a partner")
        # Clear Case 1 completely BEFORE showing Case 2 (no stacked labels!)
        self.play(FadeOut(wrong_grp, run_time=0.25))
        self.play(FadeIn(part_grp, run_time=0.35))
        # Partner docks FIRST, then tracer enters (possible rescue)
        self.play(
            partner.animate.move_to(gap_c + [0.22, 1.22, 0]),
            run_time=0.55,
            rate_func=smooth,
        )
        self.play(
            rescue_dot.animate.move_to(gap_c + [0.0, 0.25, 0]),
            run_time=0.55,
            rate_func=smooth,
        )

        self.at("failure alone")
        keep_lbl = T("cannot rule out protein", size=26, color=TEXT, weight=BOLD).move_to([3.6, -2.55, 0])
        self.play(FadeOut(part_lbl, run_time=0.25), FadeIn(keep_lbl, run_time=0.45))
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 14: GRADUATE — WHAT THE METHOD ENABLED (3 quick schematic icons)
# ------------------------------------------------------------------------------
class S14GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge, tag_schematic("schematic"))

        # Liposome held on left
        lc = np.array([-3.0, -0.35, 0.0])
        lipo = membrane_ring(lc, radius=1.55, thick=0.22, color=GOLD)
        lprot = protein_block(lc + [0, 1.55, 0], length=0.46, width=0.38, color=TEAL, kind="channel")
        ldots = make_ring_drifters(6, lc, 0.15, 1.22, tracer_idxs=(0, 2, 4), seed=141, radius=0.08, base_speed=0.30)
        self.add(lipo, lprot, ldots)

        # Icon 1: ATP pump sac
        ic1_c = np.array([2.5, -0.15, 0.0])
        ic1_sac = membrane_ring(ic1_c, radius=1.15, thick=0.18, color=GOLD)
        ic1_p = protein_block(ic1_c + [0, 1.15, 0], length=0.44, width=0.38, color=TEAL, kind="pump")
        ic1_atp = atp_token(ic1_c + [1.25, 0.95, 0.0])
        ic1_lbl = T("energy-driven pumps", size=28, color=GOLD, weight=BOLD).next_to(ic1_sac, DOWN, buff=0.32)
        ic1 = VGroup(ic1_sac, ic1_p, ic1_atp, ic1_lbl)

        # Icon 2: Sodium-coupled sugar carrier patch
        ic2_strip = membrane_strip(y=0.0, x0=0.4, x1=4.8, thick=0.48, gap_x=2.6, gap_w=0.80, color=GOLD)
        ic2_car = protein_block([2.6, 0.0, 0], length=0.72, width=0.58, color=TEAL, kind="carrier")
        # Visually distinct shapes for sodium (small diamond) vs sugar (larger circle)
        na_dot = Square(side_length=0.17, color=TEXT, fill_color=TEXT, fill_opacity=0.95, stroke_width=0).rotate(PI / 4).move_to([2.38, 0.95, 0])
        na_dot.layout_ok = True
        sug_dot = Circle(radius=0.135, color=SUBSTANCE, fill_color=SUBSTANCE, fill_opacity=0.95, stroke_color=TEXT, stroke_width=2.0).move_to([2.84, 0.95, 0])
        sug_dot.layout_ok = True
        na_lbl = T("sodium", size=24, color=TEXT).move_to([1.45, 0.95, 0])
        sug_lbl = T("sugar", size=24, color=TEXT).move_to([3.78, 0.95, 0])
        na_grp = VGroup(na_dot, na_lbl)
        sug_grp = VGroup(sug_dot, sug_lbl)
        ic2_lbl = T("sodium-coupled sugar carriers", size=26, color=GOLD, weight=BOLD).move_to([2.6, -1.55, 0])
        ic2 = VGroup(ic2_strip, ic2_car, na_grp, sug_grp, ic2_lbl)

        # Icon 3: Heat-sensing channel beside a thermometer (no tracer)
        ic3_sac = membrane_ring([2.1, -0.15, 0], radius=1.12, thick=0.18, color=GOLD)
        ic3_ch = protein_block([2.1, 0.97, 0], length=0.44, width=0.38, color=TEAL, kind="channel")
        therm_tube = RoundedRectangle(corner_radius=0.12, width=0.28, height=1.55, color=TEXT, stroke_width=2.8).move_to([4.15, 0.05, 0])
        therm_bulb = Circle(radius=0.26, color=ORANGE, fill_color=ORANGE, fill_opacity=0.95, stroke_width=0).move_to([4.15, -0.78, 0])
        therm_fill = Rectangle(width=0.14, height=0.85, color=ORANGE, fill_color=ORANGE, fill_opacity=0.95, stroke_width=0).move_to([4.15, -0.25, 0])
        ic3_lbl = T("channel senses heat", size=28, color=GOLD, weight=BOLD).move_to([2.8, -1.75, 0])
        ic3 = VGroup(ic3_sac, ic3_ch, therm_tube, therm_bulb, therm_fill, ic3_lbl)

        self.at("energy driven pumps")
        self.play(FadeIn(ic1, shift=UP * 0.16, run_time=0.45))

        self.at("sodium coupled sugar")
        self.play(FadeOut(ic1, run_time=0.25), FadeIn(ic2, shift=UP * 0.16, run_time=0.45))
        self.play(na_grp.animate.shift(DOWN * 1.85), sug_grp.animate.shift(DOWN * 1.85), run_time=0.75, rate_func=smooth)

        self.at("reconstitution showed")
        self.play(FadeOut(ic2, run_time=0.25), FadeIn(ic3, shift=UP * 0.16, run_time=0.45))

        self.at("sense heat")
        self.play(therm_fill.animate.stretch_to_fit_height(1.22, about_edge=DOWN), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------------------
# SCENE 15: CLOSE (badge unfolds to full HopLadder, single reconstituted liposome)
# ------------------------------------------------------------------------------
class S15Close(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge, tag_schematic("schematic"))

        # Single reconstituted liposome on right
        lc = np.array([3.65, -0.15, 0.0])
        lipo = membrane_ring(lc, radius=1.85, thick=0.26, color=GOLD)
        lprot = protein_block(lc + [0, 1.85, 0], length=0.52, width=0.42, color=TEAL, kind="channel")
        ldots = make_ring_drifters(10, lc, 0.2, 1.4, tracer_idxs=range(10), seed=151, radius=0.09, base_speed=0.32)

        # Full HopLadder on left (compact vertical spacing so all 4 rungs fit cleanly)
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.65, y_bottom=-2.45, spacing=1.35,
                        text_w=5.2, hex_h=0.62, level_size=22, title_size=24, note_size=22)

        f0 = lad.fill(0, "Follow a detectable label")
        f1 = lad.fill(1, "Measure uptake into sealed sacs")
        f2 = lad.fill(2, "Test a purified protein")
        f3 = lad.fill(3, "Check leaks, purity, and failures")

        # Single-word cues exactly per TASK.md:
        # rung 0 on "a", rung 1 on "shows", rung 2 on "crosses", rung 3 on "membrane"
        self.at("a")
        self.play(
            ReplacementTransform(badge, lad, run_time=0.6),
            FadeIn(lipo, run_time=0.5),
            FadeIn(lprot, run_time=0.5),
            FadeIn(ldots, run_time=0.5),
            FadeIn(f0, run_time=0.4),
        )

        self.at("shows")
        self.play(FadeIn(f1, run_time=0.35))

        self.at("crosses")
        self.play(FadeIn(f2, run_time=0.35))

        self.at("membrane")
        self.play(FadeIn(f3, run_time=0.4))

        self.finish()


# ------------------------------------------------------------------------------
# SCENE 16: END CARD (exact script endLine, no construct override)
# ------------------------------------------------------------------------------
class S16End(EndCard):
    LINE = "A tracer shows what crosses a membrane; rebuilding one protein tests what carries it."
