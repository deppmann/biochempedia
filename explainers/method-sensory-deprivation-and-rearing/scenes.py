"""Sensory Deprivation and Controlled Rearing — Methods Library ladder film.

COLOUR MAP (one colour per concept for the entire film; NO GREEN anywhere):
    SIGHT_BLUE     = "#8AB8FF"   # pale blue: sight before it splits into eyes
    EYE_A_TEAL     = "#2EC4B6"   # teal: eye A, later the opposite eye
    EYE_B_AMBER    = "#F2A93B"   # amber: eye B, later the same-side eye
    SOUND_PURPLE   = "#B58CE0"   # purple: sound only
    NEURON_WHITE   = "#E8EAF0"   # white: neuron outlines, text, neutral outlines
    SHUTTER_CORAL  = "#E86452"   # coral red: physical shutters only
    BADGE_GOLD     = "#D4A843"   # gold: hop ladder badge & PredictPause only

WORLD PICTURE CARRIED ACROSS SCENES:
    Left-to-right schematic sensory pathway on dark slate: input tracks (pale blue sight,
    purple sound) or two optical apertures (teal eye A / opposite eye, amber eye B / same-side
    eye) sending traveling pulses through relay nodes to shared white cortical neurons at right.

WHAT CHANGES IN EACH SPOKEN SCENE (and what computes it):
    s00_g7_hook       - Pale blue sight and purple sound pulses stream right; neuron dendrites grow
                        continuously with a growth tracker; '?' chip appears on the question.
    s02_g7_analogy    - Circuit shifts right; two-slider dimmer board controls pulse density (sight
                        tracker) and timed burst gating (sound phase); response meter ticks from
                        slider values; circuit splits into youth & adult meters responding
                        differently to the same sight dip (youth gain 1.0, adult gain 0.15).
    s03_hs_setup      - Hex hops Grade 7 -> High school. Sight splits into teal eye A & amber eye B
                        apertures with crisp gratings; coral shutter closes over eye A, blurring
                        its grating to diffuse glow while its nerve pulses KEEP traveling unchanged;
                        days clock rotates.
    s04_hs_window     - Shutter lifts; alternating test flashes drive live spike counter and
                        computed trial bars (amber full, teal lower vs dashed 'before closure');
                        smooth critical-period hump curve (gamma-like function) grows with age-group
                        dots and white outline marking the peak window.
    s05_hs_uses       - Circuit compresses left; three clause-timed icons appear one at a time
                        (each cleared before next): shuttered teal lens, purple waveform booth,
                        eye chart with lens patch.
    s06_col_readout   - Hex hops High school -> College. Diagram relabels opposite/same-side eye
                        with electrode on one cortical side; alternating flashes tally spikes;
                        ODI formula builds piece by piece; -1 to +1 scale marks appear on cue.
    s07_col_predict   - Bars grow to exact heights (30/s teal, 10/s amber) and slot into formula;
                        brief ghost shutter & clock animate on opposite eye, then reopen; aperture
                        inset fades leaving the PredictPause frame and question card.
    s09_col_answer    - Pointer snaps to computed (30-10)/(30+10) = +0.5; arithmetic steps resolve
                        in place; teal bar shrinks smoothly (schematic) while white leftward arrow
                        grows from +0.5 with dashed extension past 0 labeled 'possible'.
    s10_grad_controls - Hex hops College -> Graduate. Disuse & competition tags appear; second
                        coral shutter closes amber eye (both diffuse), then both lift; side-by-side
                        prediction bar panels show disuse (both low = dashed ref) vs competition
                        (both clearly higher than ref).
    s11_grad_limits   - Pathway labeled retina -> relay -> cortex; steady teal spikes travel across,
                        then brief thinned dashed trace marks 'upstream change?' at relay and clears;
                        youth vs adult shift arrows compare magnitudes; metadata tags appear.
    s12_grad_enabled  - Circuit at left feeds three clause-timed icons (each cleared before next):
                        alternating teal/amber cortical stripes, animated white timing gate,
                        purple sound spectrogram beside dashed stored-song outline.
    s13_close         - Corner badge expands into full HopLadder at left (here=3); dimmer-to-circuit
                        world pulses gently at right with faint critical-period hump behind; four
                        rungs fill from bottom to top on the closing sentence cues.
"""

import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder, fit_width

# ------------------------------------------------------------------ COLOUR MAP
SIGHT_BLUE = "#8AB8FF"
EYE_A_TEAL = "#2EC4B6"
EYE_B_AMBER = "#F2A93B"
SOUND_PURPLE = "#B58CE0"
NEURON_WHITE = TEXT      # "#E8EAF0"
SHUTTER_CORAL = "#E86452"
BADGE_GOLD = GOLD        # "#D4A843"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


def stag(text="schematic", size=22):
    """High-contrast corner scope tag (uses NEURON_WHITE, never grey)."""
    return scope_tag(text, size=size, color=NEURON_WHITE)


# ------------------------------------------------------------------ LEVEL BADGE
def level_badge(level_index):
    """Corner mini hop ladder strictly inside x -6.3..-3.6, y 1.7..3.5.
    Four rungs (simplest at bottom), current rung in GOLD, Hex standing on it,
    level name to its right in GOLD bold.
    """
    lx = -6.00
    half = 0.22
    y_bot = 1.98
    spacing = 0.36
    rung_ys = [y_bot + i * spacing for i in range(4)]

    rails = VGroup(
        Line([lx - half, y_bot - 0.14, 0], [lx - half, rung_ys[3] + 0.36, 0],
             color=NEURON_WHITE, stroke_width=3.2),
        Line([lx + half, y_bot - 0.14, 0], [lx + half, rung_ys[3] + 0.36, 0],
             color=NEURON_WHITE, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([lx - half, ry, 0], [lx + half, ry, 0],
             color=NEURON_WHITE, stroke_width=4.2)
        for ry in rung_ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line([lx - half * 0.85, rung_ys[level_index], 0],
                     [lx + half * 0.85, rung_ys[level_index], 0],
                     color=BADGE_GOLD, stroke_width=4.8)
    gold_rung.layout_ok = True

    hx = hex_mascot(height=0.34)
    hx.move_to([lx, rung_ys[level_index] + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    lbl_text = LEVEL_NAMES[level_index]
    lbl = T(lbl_text, size=32, color=BADGE_GOLD, weight=BOLD)
    if lbl.width > 1.95:
        lbl = T(lbl_text, size=29, color=BADGE_GOLD, weight=BOLD)
    lbl.move_to([lx + half + 0.18, np.mean([rung_ys[1], rung_ys[2]]), 0], aligned_edge=LEFT)

    badge = VGroup(rails, rungs, gold_rung, hx, lbl)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold = gold_rung
    badge.hex = hx
    badge.label = lbl
    badge.rung_ys = rung_ys
    badge.lx = lx
    badge.level_index = level_index
    return badge


def hop_badge(scene, badge, new_idx, run_time=0.6):
    """Animate Hex hopping up one rung, gold rung sliding up, name swapping,
    and one subtle scale bounce of the badge.
    """
    target_y = badge.rung_ys[new_idx]
    target_hex = np.array([badge.lx, target_y + badge.hex.height / 2 + 0.03, 0])
    lbl_pos = badge.label.get_left().copy()
    new_text = LEVEL_NAMES[new_idx]
    new_lbl = T(new_text, size=32, color=BADGE_GOLD, weight=BOLD)
    if new_lbl.width > 1.95:
        new_lbl = T(new_text, size=29, color=BADGE_GOLD, weight=BOLD)
    new_lbl.move_to(lbl_pos, aligned_edge=LEFT)

    anchor = badge.get_corner(UL).copy()
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to([badge.lx, target_y, 0]),
        FadeOut(badge.label, run_time=run_time * 0.4),
        run_time=run_time * 0.65,
        rate_func=smooth,
    )
    badge.remove(badge.label)
    badge.label = new_lbl
    badge.add(new_lbl)
    badge.level_index = new_idx
    scene.play(
        FadeIn(new_lbl, run_time=run_time * 0.35),
        badge.animate.scale(1.18, about_point=anchor),
        run_time=run_time * 0.35,
        rate_func=smooth,
    )
    scene.play(
        badge.animate.scale(1.0 / 1.18, about_point=anchor),
        run_time=0.22,
        rate_func=smooth,
    )


# ------------------------------------------------------------------ SHARED DRAWING HELPERS
def make_pulse_dots(start_pt, end_pt, color, n=5, radius=0.09, speed=0.45,
                    density_tracker=None, gate_fn=None, seed=0):
    """Dots streaming steadily along a line from start_pt to end_pt.
    density_tracker (0..1): hides dots beyond threshold so dimming thins the stream.
    gate_fn(t): optional boolean-like opacity multiplier for timed bursts.
    """
    s = np.array(start_pt, dtype=float)
    e = np.array(end_pt, dtype=float)
    grp = VGroup()
    state = {"t": 0.0}
    for i in range(n):
        phase = (i / n + seed * 0.13) % 1.0
        d = Dot(s + (e - s) * phase, radius=radius, color=color, fill_opacity=1.0)
        d.layout_ok = True
        d._phase = phase
        grp.add(d)

    def upd(mob, dt):
        state["t"] += dt
        dens = density_tracker.get_value() if density_tracker is not None else 1.0
        gate = gate_fn(state["t"]) if gate_fn is not None else 1.0
        for idx, dot in enumerate(mob):
            dot._phase = (dot._phase + speed * dt) % 1.0
            dot.move_to(s + (e - s) * dot._phase)
            visible = (idx / len(mob)) < dens - 0.01
            op = (1.0 if visible else 0.0) * gate
            dot.set_fill(opacity=op)
            dot.set_stroke(opacity=op)

    grp.add_updater(upd)
    return grp


def make_neuron_cluster(center, scale=1.0, branch_tracker=None):
    """Schematic cluster of 3 WHITE cortical neuron outlines with branching dendrites."""
    c = np.array(center, dtype=float)
    offsets = [
        np.array([-0.55, 0.78, 0.0]) * scale,
        np.array([0.45, 0.05, 0.0]) * scale,
        np.array([-0.35, -0.78, 0.0]) * scale,
    ]
    r = 0.28 * scale
    somas = VGroup(*[
        Circle(radius=r, stroke_color=NEURON_WHITE, stroke_width=3.2,
               fill_color=BG, fill_opacity=0.85).move_to(c + off)
        for off in offsets
    ])
    axons = VGroup(
        Line(somas[0].get_bottom(), somas[1].get_top(), color=NEURON_WHITE, stroke_width=2.6),
        Line(somas[2].get_top(), somas[1].get_bottom(), color=NEURON_WHITE, stroke_width=2.6),
        Line(somas[0].get_right(), somas[1].get_left() + UP * 0.1 * scale,
             color=NEURON_WHITE, stroke_width=2.2),
    )

    branch_specs = [
        (0, 150, 0.62), (0, 110, 0.54), (0, 45, 0.58),
        (1, 25, 0.65), (1, -20, 0.60), (1, -145, 0.50),
        (2, -135, 0.58), (2, -55, 0.56), (2, 18, 0.50),
    ]

    if branch_tracker is None:
        branches = VGroup()
        for idx, ang_deg, length in branch_specs:
            ang = np.deg2rad(ang_deg)
            p0 = somas[idx].get_center() + r * np.array([np.cos(ang), np.sin(ang), 0.0])
            p1 = p0 + length * scale * np.array([np.cos(ang), np.sin(ang), 0.0])
            ang2 = ang + np.deg2rad(28)
            p2 = p1 + 0.28 * scale * np.array([np.cos(ang2), np.sin(ang2), 0.0])
            ang3 = ang - np.deg2rad(26)
            p3 = p1 + 0.25 * scale * np.array([np.cos(ang3), np.sin(ang3), 0.0])
            branches.add(
                Line(p0, p1, color=NEURON_WHITE, stroke_width=2.6),
                Line(p1, p2, color=NEURON_WHITE, stroke_width=2.0),
                Line(p1, p3, color=NEURON_WHITE, stroke_width=2.0),
            )
    else:
        branches = always_redraw(lambda: _build_branches(somas, r, scale, branch_specs, branch_tracker.get_value()))

    grp = VGroup(axons, branches, somas)
    grp.somas = somas
    grp.axons = axons
    grp.branches = branches
    return grp


def _build_branches(somas, r, scale, specs, f):
    g = VGroup()
    f = float(np.clip(f, 0.05, 1.0))
    f1 = min(1.0, f / 0.6)
    f2 = max(0.0, (f - 0.5) / 0.5)
    for idx, ang_deg, length in specs:
        ang = np.deg2rad(ang_deg)
        p0 = somas[idx].get_center() + r * np.array([np.cos(ang), np.sin(ang), 0.0])
        p1 = p0 + (length * scale * f1) * np.array([np.cos(ang), np.sin(ang), 0.0])
        g.add(Line(p0, p1, color=NEURON_WHITE, stroke_width=2.6))
        if f2 > 0.02:
            for d_ang, blen in ((28, 0.28), (-26, 0.25)):
                a2 = ang + np.deg2rad(d_ang)
                p2 = p1 + (blen * scale * f2) * np.array([np.cos(a2), np.sin(a2), 0.0])
                g.add(Line(p1, p2, color=NEURON_WHITE, stroke_width=2.0))
    return g


def make_grating_box(center, width=0.9, height=0.72, color=NEURON_WHITE):
    """Crisp high-contrast striped optical pattern box."""
    frame = RoundedRectangle(corner_radius=0.06, width=width, height=height,
                             stroke_color=color, stroke_width=2.4,
                             fill_color=BG, fill_opacity=0.95).move_to(center)
    stripes = VGroup()
    n_stripes = 4
    sw = width / (2 * n_stripes)
    for i in range(n_stripes):
        sx = frame.get_left()[0] + (2 * i + 0.5) * sw
        bar = Rectangle(width=sw * 0.92, height=height - 0.08,
                        fill_color=NEURON_WHITE, fill_opacity=0.92, stroke_width=0)
        bar.move_to([sx, frame.get_center()[1], 0])
        stripes.add(bar)
    g = VGroup(frame, stripes)
    g.frame = frame
    g.stripes = stripes
    return g


def make_diffuse_glow(center, width=0.9, height=0.72, color=NEURON_WHITE):
    """Soft featureless diffuse glow replacing crisp stripes when shutter closes."""
    outer = RoundedRectangle(corner_radius=0.06, width=width, height=height,
                             stroke_color=color, stroke_width=2.0,
                             fill_color=color, fill_opacity=0.22).move_to(center)
    mid = RoundedRectangle(corner_radius=0.14, width=width * 0.72, height=height * 0.72,
                           stroke_width=0, fill_color=color, fill_opacity=0.28).move_to(center)
    inner = Circle(radius=min(width, height) * 0.24,
                   stroke_width=0, fill_color=color, fill_opacity=0.35).move_to(center)
    return VGroup(outer, mid, inner)


def make_aperture(center, color, label=None, label_pos=DOWN, scale=1.0):
    """Schematic optical aperture (abstract lens + grating in front)."""
    c = np.array(center, dtype=float)
    lens = Ellipse(width=0.38 * scale, height=0.95 * scale,
                   stroke_color=color, stroke_width=3.6,
                   fill_color=color, fill_opacity=0.18).move_to(c)
    grating = make_grating_box(c + LEFT * (0.82 * scale),
                               width=0.84 * scale, height=0.68 * scale, color=color)
    glow = make_diffuse_glow(c + LEFT * (0.82 * scale),
                             width=0.84 * scale, height=0.68 * scale, color=color).set_opacity(0)
    shutter = RoundedRectangle(corner_radius=0.06, width=0.26 * scale, height=1.06 * scale,
                               stroke_color=SHUTTER_CORAL, stroke_width=2.5,
                               fill_color=SHUTTER_CORAL, fill_opacity=0.88)
    shutter.move_to(c + LEFT * (0.28 * scale) + UP * (1.25 * scale)).set_opacity(0)
    shutter.layout_ok = True

    g = VGroup(grating, glow, lens, shutter)
    if label:
        lbl = T(label, size=28, color=color)
        lbl.next_to(VGroup(grating, lens), label_pos, buff=0.16)
        g.add(lbl)
        g.label = lbl
    else:
        g.label = None
    g.lens = lens
    g.grating = grating
    g.glow = glow
    g.shutter = shutter
    g.closed_pos = c + LEFT * (0.28 * scale)
    g.open_pos = c + LEFT * (0.28 * scale) + UP * (1.25 * scale)
    return g


def make_response_meter(center, tracker, label="", color=NEURON_WHITE, height=1.9, width=0.46):
    """Vertical response meter bar directly driven by tracker (0..1)."""
    c = np.array(center, dtype=float)
    frame = RoundedRectangle(corner_radius=0.08, width=width, height=height,
                             stroke_color=color, stroke_width=2.8,
                             fill_color=BG, fill_opacity=0.9).move_to(c)
    bot_y = frame.get_bottom()[1] + 0.06
    max_h = height - 0.12

    def build_bar():
        v = float(np.clip(tracker.get_value(), 0.03, 1.0))
        bh = v * max_h
        b = Rectangle(width=width - 0.12, height=bh,
                      fill_color=color, fill_opacity=0.85, stroke_width=0)
        b.move_to([c[0], bot_y + bh / 2, 0])
        return b

    bar = always_redraw(build_bar)
    g = VGroup(frame, bar)
    if label:
        lbl = T(label, size=24, color=NEURON_WHITE).next_to(frame, DOWN, buff=0.14)
        g.add(lbl)
        g.label = lbl
    g.frame = frame
    g.bar = bar
    return g


def make_days_clock(center, tracker, radius=0.36, color=NEURON_WHITE):
    """Small clock icon with a hand driven by tracker (rotations = days)."""
    c = np.array(center, dtype=float)
    face = Circle(radius=radius, stroke_color=color, stroke_width=2.6,
                  fill_color=BG, fill_opacity=0.92).move_to(c)
    ticks = VGroup(*[
        Line(c + (radius * 0.78) * np.array([np.cos(a), np.sin(a), 0]),
             c + (radius * 0.94) * np.array([np.cos(a), np.sin(a), 0]),
             color=color, stroke_width=2.0)
        for a in np.linspace(0, TAU, 4, endpoint=False)
    ])
    hand = always_redraw(lambda: Line(
        c, c + (radius * 0.68) * np.array([
            np.cos(PI / 2 - tracker.get_value() * TAU),
            np.sin(PI / 2 - tracker.get_value() * TAU), 0]),
        color=SHUTTER_CORAL, stroke_width=3.2
    ))
    hub = Dot(c, radius=0.045, color=color)
    lbl = T("days", size=24, color=color).next_to(face, DOWN, buff=0.10)
    return VGroup(face, ticks, hand, hub, lbl)


def make_electrode(tip_pt, angle_deg=35, length=1.35):
    """Schematic recording electrode pointing at tip_pt."""
    ang = np.deg2rad(angle_deg)
    tip = np.array(tip_pt, dtype=float)
    tail = tip + length * np.array([np.cos(ang), np.sin(ang), 0.0])
    shaft = Line(tail, tip, color=NEURON_WHITE, stroke_width=3.6)
    ring = Circle(radius=0.08, color=NEURON_WHITE, stroke_width=2.4,
                  fill_color=NEURON_WHITE, fill_opacity=0.9).move_to(tail)
    return VGroup(shaft, ring)


def make_odi_scale(center, width=6.2):
    """Horizontal ocular dominance index scale from -1 to +1."""
    c = np.array(center, dtype=float)
    x0, x1 = c[0] - width / 2, c[0] + width / 2
    axis = Line([x0, c[1], 0], [x1, c[1], 0], color=NEURON_WHITE, stroke_width=3.6)
    tick_m1 = Line([x0, c[1] - 0.14, 0], [x0, c[1] + 0.14, 0], color=EYE_B_AMBER, stroke_width=3.6)
    tick_0 = Line([c[0], c[1] - 0.14, 0], [c[0], c[1] + 0.14, 0], color=NEURON_WHITE, stroke_width=3.6)
    tick_p1 = Line([x1, c[1] - 0.14, 0], [x1, c[1] + 0.14, 0], color=EYE_A_TEAL, stroke_width=3.6)

    lbl_m1 = VGroup(
        M("−1", size=28, color=EYE_B_AMBER),
        T("same-side only", size=22, color=EYE_B_AMBER),
    ).arrange(DOWN, buff=0.06).next_to(tick_m1, DOWN, buff=0.14)
    lbl_0 = VGroup(
        M("0", size=28, color=NEURON_WHITE),
        T("equal", size=22, color=NEURON_WHITE),
    ).arrange(DOWN, buff=0.06).next_to(tick_0, DOWN, buff=0.14)
    lbl_p1 = VGroup(
        M("+1", size=28, color=EYE_A_TEAL),
        T("opposite only", size=22, color=EYE_A_TEAL),
    ).arrange(DOWN, buff=0.06).next_to(tick_p1, DOWN, buff=0.14)

    g = VGroup(axis, tick_m1, tick_0, tick_p1, lbl_m1, lbl_0, lbl_p1)
    g.axis = axis
    g.tick_m1, g.tick_0, g.tick_p1 = tick_m1, tick_0, tick_p1
    g.lbl_m1, g.lbl_0, g.lbl_p1 = lbl_m1, lbl_0, lbl_p1
    g.x_for = lambda v: c[0] + (v * width / 2)
    g.y = c[1]
    return g


def make_pointer(x, y, color=BADGE_GOLD):
    """Downward triangle pointer hovering above scale line."""
    p = Triangle(color=color, fill_color=color, fill_opacity=1.0, stroke_width=1.5)
    p.rotate(PI).scale(0.18).move_to([x, y + 0.28, 0])
    return p


def build_predict_stage():
    """Exact shared picture for s07 (end), s08 (PredictPause), and s09 (start)."""
    title = T("illustrative example", size=24, color=NEURON_WHITE).move_to([4.6, 3.05, 0])

    # Left: computed vertical spike bars (30/s and 10/s)
    base_y = -0.35
    max_h = 2.1
    h_opp = (30.0 / 30.0) * max_h
    h_same = (10.0 / 30.0) * max_h
    bar_w = 0.95
    x_opp, x_same = -4.2, -2.55

    baseline = Line([x_opp - 0.85, base_y, 0], [x_same + 0.85, base_y, 0],
                    color=NEURON_WHITE, stroke_width=2.8)
    bar_opp = Rectangle(width=bar_w, height=h_opp, fill_color=EYE_A_TEAL,
                        fill_opacity=0.88, stroke_color=EYE_A_TEAL, stroke_width=2.0)
    bar_opp.move_to([x_opp, base_y + h_opp / 2, 0])
    bar_same = Rectangle(width=bar_w, height=h_same, fill_color=EYE_B_AMBER,
                         fill_opacity=0.88, stroke_color=EYE_B_AMBER, stroke_width=2.0)
    bar_same.move_to([x_same, base_y + h_same / 2, 0])

    lbl_opp = T("Opposite", size=24, color=EYE_A_TEAL).next_to([x_opp, base_y, 0], DOWN, buff=0.14)
    lbl_same = T("Same", size=24, color=EYE_B_AMBER).next_to([x_same, base_y, 0], DOWN, buff=0.14)
    val_opp = M("30/s", size=26, color=EYE_A_TEAL).next_to(bar_opp, UP, buff=0.12)
    val_same = M("10/s", size=26, color=EYE_B_AMBER).next_to(bar_same, UP, buff=0.12)

    # Right: formula (shifted up so s09 arithmetic steps never crowd the ODI scale)
    formula_head = T("ocular dominance index", size=28, color=NEURON_WHITE).move_to([2.35, 2.55, 0])
    formula_line = M("(30 − 10) ÷ (30 + 10) = ?", size=32, color=NEURON_WHITE).move_to([2.35, 1.90, 0])

    # Horizontal scale
    scale = make_odi_scale([0.2, -1.75, 0], width=6.6)
    q_mark = T("?", size=30, color=NEURON_WHITE, weight=BOLD).move_to([scale.x_for(0.0), scale.y + 0.72, 0])
    q_ptr = make_pointer(scale.x_for(0.0), scale.y, color=NEURON_WHITE)

    stage = VGroup(
        title, baseline, bar_opp, bar_same, lbl_opp, lbl_same, val_opp, val_same,
        formula_head, formula_line, scale, q_ptr, q_mark
    )
    stage.title = title
    stage.baseline = baseline
    stage.base_y = base_y
    stage.max_h = max_h
    stage.bar_w = bar_w
    stage.x_opp = x_opp
    stage.x_same = x_same
    stage.bar_opp = bar_opp
    stage.bar_same = bar_same
    stage.val_opp = val_opp
    stage.val_same = val_same
    stage.formula_head = formula_head
    stage.formula_line = formula_line
    stage.scale_mob = scale
    stage.q_ptr = q_ptr
    stage.q_mark = q_mark
    return stage


def critical_period_fn(x):
    """Smooth skewed hump curve representing critical period plasticity (x in [0, 10])."""
    return 0.08 + 0.84 * (x / 2.6) ** 2.2 * np.exp(2.2 * (1.0 - x / 2.6))


# ================================================================== SCENES
class S00G7Hook(SpokenScene):
    """Hook: young developing circuit receives pale blue sight and purple sound pulses."""
    def construct(self):
        branch_t = ValueTracker(0.28)
        neurons = make_neuron_cluster([2.7, 0.25, 0], scale=1.55, branch_tracker=branch_t)

        sight_start = np.array([-5.8, 1.35, 0])
        sight_end = np.array([1.25, 1.10, 0])
        sound_start = np.array([-5.8, -1.05, 0])
        sound_end = np.array([1.25, -0.70, 0])

        sight_track = Line(sight_start, sight_end, color=SIGHT_BLUE, stroke_width=3.6)
        sound_track = Line(sound_start, sound_end, color=SOUND_PURPLE, stroke_width=3.6)
        sight_lbl = T("sight", size=32, color=SIGHT_BLUE, weight=BOLD).next_to(sight_start, UP, buff=0.22).shift(RIGHT * 0.9)
        sound_lbl = T("sound", size=32, color=SOUND_PURPLE, weight=BOLD).next_to(sound_start, DOWN, buff=0.22).shift(RIGHT * 0.9)

        sight_pulses = make_pulse_dots(sight_start, sight_end, SIGHT_BLUE, n=6, radius=0.10, speed=0.52, seed=1)
        sound_pulses = make_pulse_dots(sound_start, sound_end, SOUND_PURPLE, n=6, radius=0.10, speed=0.44, seed=3)

        tag = stag("schematic")
        self.add(sight_track, sound_track, sight_lbl, sound_lbl, neurons, tag)
        self.add(sight_pulses, sound_pulses)

        # Dendritic connections grow as the narrator speaks
        self.play(branch_t.animate.set_value(0.85), run_time=3.2, rate_func=smooth)

        self.at("how can scientists tell")
        q_chip = chip("?", color=NEURON_WHITE, size=48, pad=0.28, fill_opacity=0.18)
        q_chip.move_to([-1.25, 2.45, 0])
        self.play(
            FadeIn(q_chip, scale=0.85),
            branch_t.animate.set_value(1.0),
            run_time=1.0,
        )
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Sensory Deprivation and Controlled Rearing"


class S02G7Analogy(SpokenScene):
    """Dimmer board analogy: sliders control sight density & timed sound, then youth vs adult."""
    def construct(self):
        badge = level_badge(0)
        tag = stag("schematic")
        self.add(badge, tag)

        # Right side circuit (carried from hook)
        sight_dens = ValueTracker(1.0)
        sound_gate = ValueTracker(1.0)
        resp_val = ValueTracker(0.82)

        def s_gate(t):
            if sound_gate.get_value() < 0.5:
                return 1.0
            return 1.0 if (np.sin(t * 5.2) > 0.0) else 0.12

        board = RoundedRectangle(corner_radius=0.16, width=3.5, height=3.8,
                                 stroke_color=NEURON_WHITE, stroke_width=2.8,
                                 fill_color=BG, fill_opacity=0.9).move_to([-3.6, -0.35, 0])
        s_x, p_x = -4.35, -2.85
        sl_top, sl_bot = 0.95, -1.65

        sight_rail = Line([s_x, sl_bot, 0], [s_x, sl_top, 0], color=SIGHT_BLUE, stroke_width=4.0)
        sound_rail = Line([p_x, sl_bot, 0], [p_x, sl_top, 0], color=SOUND_PURPLE, stroke_width=4.0)

        sight_val = ValueTracker(0.88)
        sound_val = ValueTracker(0.80)

        sight_knob = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.06, width=0.58, height=0.26,
            fill_color=SIGHT_BLUE, fill_opacity=0.95, stroke_color=NEURON_WHITE, stroke_width=2.0
        ).move_to([s_x, sl_bot + sight_val.get_value() * (sl_top - sl_bot), 0]))

        sound_knob = always_redraw(lambda: RoundedRectangle(
            corner_radius=0.06, width=0.58, height=0.26,
            fill_color=SOUND_PURPLE, fill_opacity=0.95, stroke_color=NEURON_WHITE, stroke_width=2.0
        ).move_to([p_x, sl_bot + sound_val.get_value() * (sl_top - sl_bot), 0]))

        sl_lbl_s = T("sight", size=24, color=SIGHT_BLUE, weight=BOLD).move_to([s_x, sl_top + 0.32, 0])
        sl_lbl_p = T("sound", size=24, color=SOUND_PURPLE, weight=BOLD).move_to([p_x, sl_top + 0.32, 0])

        sight_start = np.array([board.get_right()[0], 0.55, 0])
        sight_end = np.array([1.75, 0.55, 0])
        sound_start = np.array([board.get_right()[0], -0.95, 0])
        sound_end = np.array([1.75, -0.95, 0])

        sight_wire = Line(sight_start, sight_end, color=SIGHT_BLUE, stroke_width=3.2)
        sound_wire = Line(sound_start, sound_end, color=SOUND_PURPLE, stroke_width=3.2)

        sight_pulses = make_pulse_dots(sight_start, sight_end, SIGHT_BLUE, n=6, radius=0.085,
                                       speed=0.55, density_tracker=sight_dens, seed=2)
        sound_pulses = make_pulse_dots(sound_start, sound_end, SOUND_PURPLE, n=6, radius=0.085,
                                       speed=0.50, gate_fn=s_gate, seed=5)
        sound_gate.set_value(0.0)

        neurons = make_neuron_cluster([2.95, -0.2, 0], scale=1.18)
        meter = make_response_meter([5.1, -0.2, 0], resp_val, label="response", color=NEURON_WHITE, height=2.2)

        # Slide circuit into place while dimmer board appears
        circuit_start = VGroup(sight_wire, sound_wire, neurons)
        self.add(circuit_start, sight_pulses, sound_pulses)
        self.play(
            FadeIn(board), FadeIn(sight_rail), FadeIn(sound_rail),
            FadeIn(sight_knob), FadeIn(sound_knob),
            FadeIn(sl_lbl_s), FadeIn(sl_lbl_p),
            run_time=0.9,
        )

        self.at("sensory deprivation")
        board_lbl = T("dimmer board (analogy)", size=26, color=NEURON_WHITE).next_to(board, DOWN, buff=0.18)
        self.play(FadeIn(board_lbl), run_time=0.6)

        self.at("block dim or time")
        self.play(
            sight_val.animate.set_value(0.22),
            sight_dens.animate.set_value(0.32),
            run_time=1.3,
        )
        sound_gate.set_value(1.0)
        self.play(sound_val.animate.set_value(0.45), run_time=0.45)
        self.play(sound_val.animate.set_value(0.85), run_time=0.45)
        self.play(sound_val.animate.set_value(0.45), run_time=0.45)
        self.play(sound_val.animate.set_value(0.85), run_time=0.45)

        self.at("check how cells respond")
        self.play(FadeIn(meter), run_time=0.45)
        self.play(resp_val.animate.set_value(0.36), run_time=0.7)
        self.play(resp_val.animate.set_value(0.54), run_time=0.6)

        self.at("the same change")
        # Split into youth and adult copies; same BLUE sight dip drops youth clearly, adult barely moves
        youth_t = ValueTracker(0.88)
        adult_t = ValueTracker(0.88)
        youth_box = RoundedRectangle(corner_radius=0.14, width=4.8, height=1.85,
                                     stroke_color=NEURON_WHITE, stroke_width=2.4,
                                     fill_color=BG, fill_opacity=0.88).move_to([2.95, 1.05, 0])
        adult_box = RoundedRectangle(corner_radius=0.14, width=4.8, height=1.85,
                                     stroke_color=NEURON_WHITE, stroke_width=2.4,
                                     fill_color=BG, fill_opacity=0.88).move_to([2.95, -1.35, 0])
        y_n = make_neuron_cluster([2.75, 1.05, 0], scale=0.52)
        a_n = make_neuron_cluster([2.75, -1.35, 0], scale=0.52)
        y_lbl = T("youth", size=28, color=NEURON_WHITE, weight=BOLD).move_to([1.15, 1.05, 0])
        a_lbl = T("adult", size=28, color=NEURON_WHITE, weight=BOLD).move_to([1.15, -1.35, 0])
        y_m = make_response_meter([4.55, 1.05, 0], youth_t, color=SIGHT_BLUE, height=1.35, width=0.42)
        a_m = make_response_meter([4.55, -1.35, 0], adult_t, color=SIGHT_BLUE, height=1.35, width=0.42)

        self.play(
            FadeOut(neurons), FadeOut(meter), FadeOut(sight_wire), FadeOut(sound_wire),
            FadeOut(sight_pulses), FadeOut(sound_pulses),
            FadeIn(youth_box), FadeIn(adult_box),
            FadeIn(y_n), FadeIn(a_n), FadeIn(y_lbl), FadeIn(a_lbl),
            FadeIn(y_m), FadeIn(a_m),
            run_time=0.75,
        )
        # Apply same sight dip to both
        self.play(
            youth_t.animate.set_value(0.24),
            adult_t.animate.set_value(0.76),
            run_time=1.4,
            rate_func=smooth,
        )
        self.finish()


class S03HsSetup(SpokenScene):
    """Hex hops to High school. Eye A (TEAL) and Eye B (AMBER) apertures; shutter blurs image, keeps spikes."""
    def construct(self):
        badge = level_badge(0)
        tag = stag("schematic")
        self.add(badge, tag)

        # Build two-aperture pathway
        eye_a = make_aperture([-3.3, 0.95, 0], EYE_A_TEAL, label="eye A", label_pos=LEFT, scale=1.05)
        eye_b = make_aperture([-3.3, -1.35, 0], EYE_B_AMBER, label="eye B", label_pos=LEFT, scale=1.05)

        relay_a = Circle(radius=0.22, stroke_color=NEURON_WHITE, stroke_width=2.8,
                         fill_color=BG, fill_opacity=0.9).move_to([0.2, 0.95, 0])
        relay_b = Circle(radius=0.22, stroke_color=NEURON_WHITE, stroke_width=2.8,
                         fill_color=BG, fill_opacity=0.9).move_to([0.2, -1.35, 0])

        neurons = make_neuron_cluster([3.35, -0.2, 0], scale=1.22)
        shared_pt = neurons.somas[0].get_left() if False else neurons.get_left() + RIGHT * 0.35

        path_a1 = Line(eye_a.lens.get_right(), relay_a.get_left(), color=EYE_A_TEAL, stroke_width=3.2)
        path_a2 = Line(relay_a.get_right(), neurons.somas[1].get_left() + UP * 0.08, color=EYE_A_TEAL, stroke_width=3.2)
        path_b1 = Line(eye_b.lens.get_right(), relay_b.get_left(), color=EYE_B_AMBER, stroke_width=3.2)
        path_b2 = Line(relay_b.get_right(), neurons.somas[1].get_left() + DOWN * 0.08, color=EYE_B_AMBER, stroke_width=3.2)

        # Continuous spikes — MUST stay identical before and after shutter closes
        spikes_a1 = make_pulse_dots(path_a1.get_start(), path_a1.get_end(), EYE_A_TEAL, n=4, radius=0.085, speed=0.58, seed=1)
        spikes_a2 = make_pulse_dots(path_a2.get_start(), path_a2.get_end(), EYE_A_TEAL, n=4, radius=0.085, speed=0.58, seed=4)
        spikes_b1 = make_pulse_dots(path_b1.get_start(), path_b1.get_end(), EYE_B_AMBER, n=4, radius=0.085, speed=0.55, seed=2)
        spikes_b2 = make_pulse_dots(path_b2.get_start(), path_b2.get_end(), EYE_B_AMBER, n=4, radius=0.085, speed=0.55, seed=6)

        self.add(path_a1, path_a2, path_b1, path_b2, eye_a, eye_b, relay_a, relay_b, neurons)
        self.add(spikes_a1, spikes_a2, spikes_b1, spikes_b2)

        self.at("sight is the")
        hop_badge(self, badge, 1, run_time=0.6)

        self.at("record cortical neurons")
        elec = make_electrode(neurons.somas[1].get_top(), angle_deg=50, length=1.25)
        self.play(Create(elec), run_time=0.65)

        self.at("answer both eyes")
        ans_lbl = T("answers both eyes", size=28, color=NEURON_WHITE).next_to(neurons, DOWN, buff=0.22)
        self.play(FadeIn(ans_lbl), run_time=0.5)

        self.at("monocular deprivation")
        md_lbl = T("monocular deprivation", size=30, color=SHUTTER_CORAL, weight=BOLD).move_to([0.9, 2.85, 0])
        day_t = ValueTracker(0.0)
        clock = make_days_clock([-1.95, 2.15, 0], day_t, radius=0.34, color=NEURON_WHITE)
        self.play(
            FadeIn(md_lbl),
            eye_a.shutter.animate.move_to(eye_a.closed_pos).set_opacity(1.0),
            eye_a.grating.animate.set_opacity(0.0),
            eye_a.glow.animate.set_opacity(1.0),
            FadeIn(clock),
            run_time=0.75,
        )
        self.play(day_t.animate.set_value(2.0), run_time=2.2, rate_func=linear)

        self.at("diffuse light")
        diff_lbl = T("diffuse light", size=26, color=EYE_A_TEAL).next_to(eye_a.glow, UP, buff=0.28).shift(LEFT * 0.15)
        self.play(
            FadeIn(diff_lbl),
            day_t.animate.set_value(3.0),
            run_time=0.9,
        )
        # Spikes in eye A keep traveling unchanged!
        self.finish()


class S04HsWindow(SpokenScene):
    """Reopen eye A, count spikes to each eye (bars), then plot critical period hump."""
    def construct(self):
        badge = level_badge(1)
        tag = stag("schematic")
        self.add(badge, tag)

        # Carry same two-aperture setup
        eye_a = make_aperture([-3.3, 0.95, 0], EYE_A_TEAL, label="eye A", label_pos=LEFT, scale=1.05)
        eye_b = make_aperture([-3.3, -1.35, 0], EYE_B_AMBER, label="eye B", label_pos=LEFT, scale=1.05)
        eye_a.shutter.move_to(eye_a.closed_pos).set_opacity(1.0)
        eye_a.grating.set_opacity(0.0)
        eye_a.glow.set_opacity(1.0)

        relay_a = Circle(radius=0.22, stroke_color=NEURON_WHITE, stroke_width=2.8,
                         fill_color=BG, fill_opacity=0.9).move_to([0.2, 0.95, 0])
        relay_b = Circle(radius=0.22, stroke_color=NEURON_WHITE, stroke_width=2.8,
                         fill_color=BG, fill_opacity=0.9).move_to([0.2, -1.35, 0])
        neurons = make_neuron_cluster([3.35, -0.2, 0], scale=1.22)
        elec = make_electrode(neurons.somas[1].get_top(), angle_deg=50, length=1.25)

        path_a1 = Line(eye_a.lens.get_right(), relay_a.get_left(), color=EYE_A_TEAL, stroke_width=3.2)
        path_a2 = Line(relay_a.get_right(), neurons.somas[1].get_left() + UP * 0.08, color=EYE_A_TEAL, stroke_width=3.2)
        path_b1 = Line(eye_b.lens.get_right(), relay_b.get_left(), color=EYE_B_AMBER, stroke_width=3.2)
        path_b2 = Line(relay_b.get_right(), neurons.somas[1].get_left() + DOWN * 0.08, color=EYE_B_AMBER, stroke_width=3.2)

        spikes_a1 = make_pulse_dots(path_a1.get_start(), path_a1.get_end(), EYE_A_TEAL, n=4, radius=0.085, speed=0.55, seed=1)
        spikes_a2 = make_pulse_dots(path_a2.get_start(), path_a2.get_end(), EYE_A_TEAL, n=4, radius=0.085, speed=0.55, seed=3)
        spikes_b1 = make_pulse_dots(path_b1.get_start(), path_b1.get_end(), EYE_B_AMBER, n=4, radius=0.085, speed=0.55, seed=2)
        spikes_b2 = make_pulse_dots(path_b2.get_start(), path_b2.get_end(), EYE_B_AMBER, n=4, radius=0.085, speed=0.55, seed=5)

        diagram = VGroup(path_a1, path_a2, path_b1, path_b2, eye_a, eye_b, relay_a, relay_b, neurons, elec)
        self.add(diagram, spikes_a1, spikes_a2, spikes_b1, spikes_b2)

        self.at("reopen it")
        self.play(
            eye_a.shutter.animate.move_to(eye_a.open_pos).set_opacity(0.0),
            eye_a.glow.animate.set_opacity(0.0),
            eye_a.grating.animate.set_opacity(1.0),
            run_time=0.85,
        )

        self.at("count the cell's spikes")
        # Live spike counter & schematic trial bars at lower-right
        base_y = -2.45
        b_h_before = 1.44
        count_a = 5
        count_b = 12
        h_per_spike = b_h_before / count_b
        b_h_a = count_a * h_per_spike
        b_h_b = count_b * h_per_spike
        t_a = ValueTracker(0.02)
        t_b = ValueTracker(0.02)

        bar_x_a, bar_x_b = 4.65, 5.55
        before_outline = DashedVMobject(
            Rectangle(width=0.62, height=b_h_before, stroke_color=EYE_A_TEAL, stroke_width=2.4)
            .move_to([bar_x_a, base_y + b_h_before / 2, 0]),
            num_dashes=16,
        )
        before_lbl = T("before closure", size=22, color=EYE_A_TEAL).next_to(before_outline, UP, buff=0.10)
        bar_a = always_redraw(lambda: Rectangle(
            width=0.60, height=max(0.03, t_a.get_value()),
            fill_color=EYE_A_TEAL, fill_opacity=0.88, stroke_width=0
        ).move_to([bar_x_a, base_y + max(0.03, t_a.get_value()) / 2, 0]))
        bar_b = always_redraw(lambda: Rectangle(
            width=0.60, height=max(0.03, t_b.get_value()),
            fill_color=EYE_B_AMBER, fill_opacity=0.88, stroke_width=0
        ).move_to([bar_x_b, base_y + max(0.03, t_b.get_value()) / 2, 0]))
        bline = Line([4.2, base_y, 0], [6.0, base_y, 0], color=NEURON_WHITE, stroke_width=2.5)
        la = T("A", size=24, color=EYE_A_TEAL, weight=BOLD).next_to([bar_x_a, base_y, 0], DOWN, buff=0.10)
        lb = T("B", size=24, color=EYE_B_AMBER, weight=BOLD).next_to([bar_x_b, base_y, 0], DOWN, buff=0.10)

        # Keep a recorded soma outline underneath so the Y-junction is never bare
        rec_soma = Circle(radius=0.28, stroke_color=NEURON_WHITE, stroke_width=3.0,
                          fill_color=BG, fill_opacity=0.92).move_to(neurons.somas[1].get_center())
        self.add(rec_soma)
        self.bring_to_front(neurons, elec)

        spike_val = ValueTracker(0)
        ctr_pos = [4.95, 1.72, 0]
        spike_ctr = counter("eye A: {:.0f}", spike_val, at=ctr_pos, size=28, color=EYE_A_TEAL)

        self.play(
            FadeOut(neurons),
            FadeIn(bline), FadeIn(before_outline), FadeIn(before_lbl),
            FadeIn(bar_a), FadeIn(bar_b), FadeIn(la), FadeIn(lb),
            FadeIn(spike_ctr),
            run_time=0.5,
        )
        # Flash eye A alone (bar height and counter driven by exact same count ratio)
        flash_a = SurroundingRectangle(eye_a.grating, color=NEURON_WHITE, stroke_width=4.0, buff=0.06)
        self.play(FadeIn(flash_a), run_time=0.3)
        self.play(
            t_a.animate.set_value(b_h_a),
            spike_val.animate.set_value(count_a),
            run_time=2.4,
            rate_func=linear,
        )
        self.play(FadeOut(flash_a), run_time=0.35)

        # Reset counter for eye B trial
        spike_val_b = ValueTracker(0)
        spike_ctr_b = counter("eye B: {:.0f}", spike_val_b, at=ctr_pos, size=28, color=EYE_B_AMBER)
        self.play(FadeOut(spike_ctr), FadeIn(spike_ctr_b), run_time=0.35)

        # Flash eye B alone (bar height and counter driven by exact same count ratio)
        flash_b = SurroundingRectangle(eye_b.grating, color=NEURON_WHITE, stroke_width=4.0, buff=0.06)
        self.play(FadeIn(flash_b), run_time=0.3)
        self.play(
            t_b.animate.set_value(b_h_b),
            spike_val_b.animate.set_value(count_b),
            run_time=2.4,
            rate_func=linear,
        )
        self.play(FadeOut(flash_b), run_time=0.35)

        self.at("repeat equal closures")
        # Clear apertures & bars, grow schematic critical-period hump plot
        self.play(
            FadeOut(VGroup(path_a1, path_a2, path_b1, path_b2, eye_a, eye_b, relay_a, relay_b,
                           spikes_a1, spikes_a2, spikes_b1, spikes_b2, rec_soma, elec,
                           bline, before_outline, before_lbl, bar_a, bar_b, la, lb, spike_ctr_b)),
            run_time=0.45,
        )
        P = Plot(
            box=(-2.65, 5.45, -2.15, 2.05),
            xr=(0, 10), yr=(0, 1.08),
            xticks=(), yticks=(),
            xlabel="age at closure", ylabel="response shift",
            color=NEURON_WHITE, size=24, label_size=28, stroke=3.2,
        )
        ctrl_tag = T("vs same-age controls", size=24, color=NEURON_WHITE).move_to([3.85, 2.35, 0])
        curve_t = ValueTracker(0.05)
        live_c = P.live_curve(critical_period_fn, curve_t, color=NEURON_WHITE, width=5.5, x0=0.05)
        dot_xs = [0.7, 1.4, 2.1, 2.9, 3.8, 4.9, 6.2, 7.6, 9.0]
        dots = VGroup(*[
            Dot(P.pt(dx, critical_period_fn(dx)), radius=0.11, color=EYE_A_TEAL,
                stroke_color=NEURON_WHITE, stroke_width=2.0)
            for dx in dot_xs
        ])
        self.add(P, ctrl_tag, live_c)
        self.play(
            curve_t.animate.set_value(9.6),
            LaggedStart(*[FadeIn(d, scale=0.7) for d in dots], lag_ratio=0.12),
            run_time=2.6,
            rate_func=smooth,
        )

        self.at("critical period")
        # Neutral WHITE outline marking peak region
        cp_box = RoundedRectangle(corner_radius=0.14, width=3.3, height=3.8,
                                  stroke_color=NEURON_WHITE, stroke_width=3.0,
                                  fill_color=NEURON_WHITE, fill_opacity=0.06)
        cp_box.move_to(P.pt(2.6, 0.56))
        cp_lbl = T("critical period", size=28, color=NEURON_WHITE, weight=BOLD).next_to(cp_box, RIGHT, buff=0.22).shift(UP * 1.1)
        self.play(Create(cp_box), FadeIn(cp_lbl), run_time=0.75)
        self.finish()


class S05HsUses(SpokenScene):
    """Three quick clause-timed icons (each cleared before the next), objects only."""
    def construct(self):
        badge = level_badge(1)
        tag = stag("schematic")
        self.add(badge, tag)

        # Compact schematic circuit anchored at left
        c_in1 = np.array([-5.2, 0.15, 0])
        c_in2 = np.array([-5.2, -1.35, 0])
        c_node = np.array([-2.3, -0.60, 0])
        l1 = Line(c_in1, c_node + UP * 0.1, color=EYE_A_TEAL, stroke_width=3.2)
        l2 = Line(c_in2, c_node + DOWN * 0.1, color=EYE_B_AMBER, stroke_width=3.2)
        n_cl = make_neuron_cluster([-1.65, -0.60, 0], scale=0.78)
        p1 = make_pulse_dots(c_in1, c_node + UP * 0.1, EYE_A_TEAL, n=4, radius=0.08, speed=0.52, seed=1)
        p2 = make_pulse_dots(c_in2, c_node + DOWN * 0.1, EYE_B_AMBER, n=4, radius=0.08, speed=0.52, seed=3)
        self.add(l1, l2, n_cl, p1, p2)

        # Icon 1: neuroscientist (TEAL lens + CORAL RED shutter)
        self.at("neuroscientists")
        lens1 = Ellipse(width=0.72, height=1.8, stroke_color=EYE_A_TEAL, stroke_width=4.5,
                        fill_color=EYE_A_TEAL, fill_opacity=0.22).move_to([2.6, 0.1, 0])
        sh1 = RoundedRectangle(corner_radius=0.08, width=0.42, height=1.95,
                               stroke_color=SHUTTER_CORAL, stroke_width=3.0,
                               fill_color=SHUTTER_CORAL, fill_opacity=0.88).move_to([2.1, 1.3, 0])
        sh1.layout_ok = True
        lbl1 = T("neuroscientist", size=34, color=NEURON_WHITE, weight=BOLD).move_to([2.6, -1.6, 0])
        ic1 = VGroup(lens1, sh1, lbl1)
        self.play(FadeIn(lens1), FadeIn(lbl1), FadeIn(sh1), run_time=0.45)
        self.play(sh1.animate.move_to([2.1, 0.1, 0]), run_time=0.8)

        # Icon 2: behaviorist (PURPLE sound-booth waveform)
        self.at("behaviorists")
        self.play(FadeOut(ic1), run_time=0.25)
        booth = RoundedRectangle(corner_radius=0.14, width=3.1, height=2.1,
                                 stroke_color=SOUND_PURPLE, stroke_width=3.6,
                                 fill_color=SOUND_PURPLE, fill_opacity=0.12).move_to([2.6, 0.1, 0])
        wave_t = ValueTracker(0.0)
        wave = always_redraw(lambda: FunctionGraph(
            lambda x: 0.55 * np.sin(5.0 * x + wave_t.get_value()) * np.exp(-0.4 * x ** 2),
            x_range=[-1.25, 1.25],
            color=SOUND_PURPLE, stroke_width=4.0
        ).move_to([2.6, 0.1, 0]))
        lbl2 = T("behaviorist", size=34, color=NEURON_WHITE, weight=BOLD).move_to([2.6, -1.6, 0])
        ic2 = VGroup(booth, wave, lbl2)
        self.play(FadeIn(booth), FadeIn(lbl2), FadeIn(wave), run_time=0.35)
        self.play(wave_t.animate.set_value(5.0), run_time=1.8, rate_func=linear)

        # Icon 3: eye doctor (schematic eye chart + patched lens)
        self.at("eye doctors")
        self.play(FadeOut(ic2), run_time=0.25)
        chart = RoundedRectangle(corner_radius=0.1, width=2.2, height=2.45,
                                 stroke_color=NEURON_WHITE, stroke_width=3.0,
                                 fill_color=BG, fill_opacity=0.95).move_to([1.75, 0.15, 0])
        rows = VGroup(
            T("E", size=44, color=NEURON_WHITE, weight=BOLD),
            T("F P", size=32, color=NEURON_WHITE, weight=BOLD),
            T("T O Z", size=24, color=NEURON_WHITE, weight=BOLD),
            T("L P E D", size=22, color=NEURON_WHITE),
        ).arrange(DOWN, buff=0.16).move_to(chart)
        patch_lens = Ellipse(width=0.75, height=1.35, stroke_color=EYE_B_AMBER, stroke_width=3.5,
                             fill_color=SHUTTER_CORAL, fill_opacity=0.85).move_to([3.85, 0.15, 0])
        patch_txt = T("patch", size=22, color=NEURON_WHITE).next_to(patch_lens, DOWN, buff=0.14)
        lbl3 = T("eye doctor", size=34, color=NEURON_WHITE, weight=BOLD).move_to([2.6, -1.65, 0])
        self.play(FadeIn(chart), FadeIn(rows), FadeIn(patch_lens), FadeIn(patch_txt), FadeIn(lbl3), run_time=0.5)
        self.finish()


class S06ColReadout(SpokenScene):
    """Hex hops to College. Relabel opposite/same-side eye, build ODI formula, draw -1..+1 scale."""
    def construct(self):
        badge = level_badge(1)
        tag = stag("schematic")
        self.add(badge, tag)

        # Left: compact two-aperture-to-cortex diagram with crossing opposite path
        opp_ap = make_aperture([-4.55, 0.35, 0], EYE_A_TEAL, label="opposite", label_pos=DOWN, scale=0.82)
        same_ap = make_aperture([-4.55, -1.75, 0], EYE_B_AMBER, label="same-side", label_pos=DOWN, scale=0.82)
        neuron = Circle(radius=0.38, stroke_color=NEURON_WHITE, stroke_width=3.4,
                        fill_color=BG, fill_opacity=0.92).move_to([-1.25, -0.75, 0])
        elec = make_electrode(neuron.get_top(), angle_deg=65, length=1.1)

        path_opp = Line(opp_ap.lens.get_right(), neuron.get_left() + UP * 0.12, color=EYE_A_TEAL, stroke_width=3.4)
        path_same = Line(same_ap.lens.get_right(), neuron.get_left() + DOWN * 0.12, color=EYE_B_AMBER, stroke_width=3.4)

        sp_opp = make_pulse_dots(path_opp.get_start(), path_opp.get_end(), EYE_A_TEAL, n=4, radius=0.075, speed=0.55, seed=1)
        sp_same = make_pulse_dots(path_same.get_start(), path_same.get_end(), EYE_B_AMBER, n=4, radius=0.075, speed=0.55, seed=4)

        self.add(path_opp, path_same, opp_ap, same_ap, neuron, elec, sp_opp, sp_same)

        self.at("how do you")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("ocular dominance index")
        odi_title = T("ocular dominance index", size=32, color=NEURON_WHITE, weight=BOLD).move_to([3.1, 2.55, 0])
        self.play(FadeIn(odi_title), run_time=0.6)

        self.at("opposite the recorded side")
        # WHITE bracket highlighting the electrode's side
        side_box = RoundedRectangle(corner_radius=0.14, width=1.45, height=2.25,
                                    stroke_color=NEURON_WHITE, stroke_width=2.6,
                                    fill_color=NEURON_WHITE, fill_opacity=0.06).move_to([-1.15, -0.15, 0])
        side_lbl = T("recorded\nside", size=22, color=NEURON_WHITE).next_to(side_box, UP, buff=0.12)
        f_opp = M("Opposite", size=30, color=EYE_A_TEAL).move_to([1.75, 1.45, 0])
        self.play(Create(side_box), FadeIn(side_lbl), FadeIn(f_opp), run_time=0.65)

        self.at("minus same")
        f_minus = M("− Same", size=30, color=EYE_B_AMBER).next_to(f_opp, RIGHT, buff=0.16)
        self.play(FadeIn(f_minus), run_time=0.5)

        self.at("over their sum")
        div_line = Line([0.85, 1.05, 0], [4.95, 1.05, 0], color=NEURON_WHITE, stroke_width=3.2)
        f_den = M("Opposite + Same", size=30, color=NEURON_WHITE).move_to([2.90, 0.58, 0])
        self.play(Create(div_line), FadeIn(f_den), run_time=0.7)

        # Horizontal -1..+1 scale
        scale = make_odi_scale([2.9, -1.6, 0], width=5.8)
        self.at("plus 1")
        self.play(Create(scale.axis), Create(scale.tick_p1), FadeIn(scale.lbl_p1), run_time=0.65)

        self.at("0 equal")
        self.play(Create(scale.tick_0), FadeIn(scale.lbl_0), run_time=0.6)

        self.at("minus 1")
        self.play(Create(scale.tick_m1), FadeIn(scale.lbl_m1), run_time=0.6)
        self.finish()


class S07ColPredict(SpokenScene):
    """Illustrative example: 30/s opposite, 10/s same-side, ghost closure, then PredictPause frame."""
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        stage = build_predict_stage()
        # Start with scale & formula heading visible
        self.add(stage.title, stage.formula_head, stage.scale_mob, stage.q_ptr, stage.q_mark)

        # Aperture inset (placed cleanly in open lower-middle above the scale, clear of bars & formula)
        ap_inset = make_aperture([1.05, 0.35, 0], EYE_A_TEAL, label="opposite", label_pos=LEFT, scale=0.68)
        day_t = ValueTracker(0.0)
        clock = make_days_clock([2.45, 0.35, 0], day_t, radius=0.30, color=NEURON_WHITE)

        # Bars grow on cue
        t_opp = ValueTracker(0.02)
        t_same = ValueTracker(0.02)
        live_opp = always_redraw(lambda: Rectangle(
            width=stage.bar_w, height=max(0.03, t_opp.get_value()),
            fill_color=EYE_A_TEAL, fill_opacity=0.88, stroke_color=EYE_A_TEAL, stroke_width=2.0
        ).move_to([stage.x_opp, stage.base_y + max(0.03, t_opp.get_value()) / 2, 0]))
        live_same = always_redraw(lambda: Rectangle(
            width=stage.bar_w, height=max(0.03, t_same.get_value()),
            fill_color=EYE_B_AMBER, fill_opacity=0.88, stroke_color=EYE_B_AMBER, stroke_width=2.0
        ).move_to([stage.x_same, stage.base_y + max(0.03, t_same.get_value()) / 2, 0]))
        lbl_opp = T("Opposite", size=24, color=EYE_A_TEAL).next_to([stage.x_opp, stage.base_y, 0], DOWN, buff=0.14)
        lbl_same = T("Same", size=24, color=EYE_B_AMBER).next_to([stage.x_same, stage.base_y, 0], DOWN, buff=0.14)

        self.add(stage.baseline, lbl_opp, lbl_same, live_opp, live_same)

        self.at("30 spikes")
        self.play(t_opp.animate.set_value((30.0 / 30.0) * stage.max_h), run_time=0.85)
        self.play(FadeIn(stage.val_opp), run_time=0.3)

        self.at("10 to the same")
        self.play(t_same.animate.set_value((10.0 / 30.0) * stage.max_h), run_time=0.75)
        self.play(FadeIn(stage.val_same), run_time=0.3)

        self.at("what is its index")
        self.play(FadeIn(stage.formula_line), run_time=0.65)

        self.at("closed for days")
        self.play(
            FadeIn(ap_inset),
            ap_inset.shutter.animate.move_to(ap_inset.closed_pos).set_opacity(0.95),
            ap_inset.grating.animate.set_opacity(0.0),
            ap_inset.glow.animate.set_opacity(1.0),
            FadeIn(clock),
            run_time=0.6,
        )
        self.play(day_t.animate.set_value(2.0), run_time=1.3, rate_func=linear)

        self.at("then reopened")
        self.play(
            ap_inset.shutter.animate.move_to(ap_inset.open_pos).set_opacity(0.0),
            ap_inset.glow.animate.set_opacity(0.0),
            ap_inset.grating.animate.set_opacity(1.0),
            run_time=0.6,
        )
        # Fade inset, show exact PredictPause question_card
        qcard = question_card("Index? Shift after closing and reopening?", size=30, color=BADGE_GOLD)
        self.play(FadeOut(ap_inset), FadeOut(clock), FadeIn(qcard), run_time=0.55)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Index? Shift after closing and reopening?"
    SECONDS = 4.5

    def backdrop(self):
        return build_predict_stage()


class S09ColAnswer(SpokenScene):
    """Answer: pointer snaps to +0.5, arithmetic resolves, teal bar weakens, shift arrow grows."""
    def construct(self):
        badge = level_badge(2)
        stage = build_predict_stage()
        self.add(badge, stage)

        ptr_val = ValueTracker(0.0)
        ptr = always_redraw(lambda: make_pointer(
            stage.scale_mob.x_for(ptr_val.get_value()), stage.scale_mob.y, color=EYE_A_TEAL
        ))
        self.remove(stage.q_ptr, stage.q_mark)
        self.add(ptr)

        self.at("plus 0")
        computed_odi = (30.0 - 10.0) / (30.0 + 10.0)  # 0.5
        val_lbl = M("+0.5", size=30, color=EYE_A_TEAL).move_to([stage.scale_mob.x_for(computed_odi), stage.scale_mob.y + 0.72, 0])
        self.play(ptr_val.animate.set_value(computed_odi), FadeIn(val_lbl), run_time=0.75)

        self.at("30 minus 10")
        step1 = M("30 − 10 = 20", size=30, color=EYE_A_TEAL).move_to([2.35, 1.22, 0])
        self.play(FadeIn(step1), run_time=0.55)

        self.at("30 plus 10")
        step2 = M("30 + 10 = 40", size=30, color=NEURON_WHITE).move_to([2.35, 0.70, 0])
        self.play(FadeIn(step2), run_time=0.55)

        self.at("20 over 40")
        step3 = M("20 ÷ 40 = 0.5", size=32, color=EYE_A_TEAL).move_to([2.35, 0.16, 0])
        self.play(FadeIn(step3), run_time=0.6)

        self.at("the closed eye weakens")
        # Shrink TEAL bar smoothly (schematic, no new number!)
        teal_h = ValueTracker((30.0 / 30.0) * stage.max_h)
        new_opp = always_redraw(lambda: Rectangle(
            width=stage.bar_w, height=max(0.05, teal_h.get_value()),
            fill_color=EYE_A_TEAL, fill_opacity=0.88, stroke_color=EYE_A_TEAL, stroke_width=2.0
        ).move_to([stage.x_opp, stage.base_y + max(0.05, teal_h.get_value()) / 2, 0]))
        self.remove(stage.bar_opp, stage.val_opp)
        self.add(new_opp)
        sch_tag = stag("schematic")
        self.play(teal_h.animate.set_value(0.55), FadeIn(sch_tag), run_time=1.2)

        # Leftward arrow from +0.5 (pointer stays at +0.5)
        arr_start = [stage.scale_mob.x_for(0.5) - 0.14, stage.scale_mob.y + 0.30, 0]
        arr_end = [stage.scale_mob.x_for(0.06), stage.scale_mob.y + 0.30, 0]
        shift_arr = Arrow(arr_start, arr_end, color=NEURON_WHITE, stroke_width=4.0, buff=0, max_tip_length_to_length_ratio=0.22)
        shift_lbl = T("expected shift", size=24, color=NEURON_WHITE).move_to([stage.scale_mob.x_for(0.16), stage.scale_mob.y + 1.18, 0])
        self.play(Create(shift_arr), FadeIn(shift_lbl), run_time=0.8)

        self.at("sometimes below zero")
        ext_dash = DashedLine([stage.scale_mob.x_for(0.04), stage.scale_mob.y + 0.30, 0],
                              [stage.scale_mob.x_for(-0.42), stage.scale_mob.y + 0.30, 0],
                              color=EYE_B_AMBER, stroke_width=3.6, dash_length=0.12)
        poss_lbl = T("possible", size=22, color=EYE_B_AMBER).next_to(ext_dash, UP, buff=0.14)
        self.play(Create(ext_dash), FadeIn(poss_lbl), run_time=0.7)
        self.finish()


class S10GradControls(SpokenScene):
    """Hex hops to Graduate. Close both eyes to test disuse vs competition predictions."""
    def construct(self):
        badge = level_badge(2)
        tag = stag("schematic")
        self.add(badge, tag)

        # Left: two-aperture diagram
        ap_a = make_aperture([-4.35, 0.45, 0], EYE_A_TEAL, label="eye A", label_pos=DOWN, scale=0.82)
        ap_b = make_aperture([-4.35, -1.75, 0], EYE_B_AMBER, label="eye B", label_pos=DOWN, scale=0.82)
        ap_a.shutter.move_to(ap_a.closed_pos).set_opacity(1.0)
        ap_a.grating.set_opacity(0.0)
        ap_a.glow.set_opacity(1.0)

        cortex = Circle(radius=0.38, stroke_color=NEURON_WHITE, stroke_width=3.2,
                        fill_color=BG, fill_opacity=0.92).move_to([-1.65, -0.65, 0])
        pa = Line(ap_a.lens.get_right(), cortex.get_left() + UP * 0.12, color=EYE_A_TEAL, stroke_width=3.2)
        pb = Line(ap_b.lens.get_right(), cortex.get_left() + DOWN * 0.12, color=EYE_B_AMBER, stroke_width=3.2)
        spa = make_pulse_dots(pa.get_start(), pa.get_end(), EYE_A_TEAL, n=4, radius=0.075, speed=0.55, seed=1)
        spb = make_pulse_dots(pb.get_start(), pb.get_end(), EYE_B_AMBER, n=4, radius=0.075, speed=0.55, seed=4)
        self.add(pa, pb, ap_a, ap_b, cortex, spa, spb)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # Hypothesis tags appear at right
        self.at("disuse")
        h_dis = VGroup(
            T("disuse", size=30, color=NEURON_WHITE, weight=BOLD),
            T("unused eye weakens", size=22, color=NEURON_WHITE),
        ).arrange(DOWN, buff=0.08).move_to([1.35, 2.55, 0])
        self.play(FadeIn(h_dis), run_time=0.55)

        self.at("competition")
        h_comp = VGroup(
            T("competition", size=30, color=NEURON_WHITE, weight=BOLD),
            T("open eye wins", size=22, color=NEURON_WHITE),
        ).arrange(DOWN, buff=0.08).move_to([4.55, 2.55, 0])
        self.play(FadeIn(h_comp), run_time=0.55)

        self.at("close both eyes")
        self.play(
            ap_b.shutter.animate.move_to(ap_b.closed_pos).set_opacity(1.0),
            ap_b.grating.animate.set_opacity(0.0),
            ap_b.glow.animate.set_opacity(1.0),
            run_time=0.8,
        )
        self.wait(0.8)
        # Reopen both for testing
        self.play(
            ap_a.shutter.animate.move_to(ap_a.open_pos).set_opacity(0.0),
            ap_b.shutter.animate.move_to(ap_b.open_pos).set_opacity(0.0),
            ap_a.glow.animate.set_opacity(0.0),
            ap_b.glow.animate.set_opacity(0.0),
            ap_a.grating.animate.set_opacity(1.0),
            ap_b.grating.animate.set_opacity(1.0),
            run_time=0.7,
        )

        # Side-by-side prediction panels
        pred_head = T("Schematic models: predictions", size=24, color=NEURON_WHITE).move_to([2.95, 1.55, 0])
        p_dis = RoundedRectangle(corner_radius=0.14, width=2.75, height=2.95,
                                 stroke_color=NEURON_WHITE, stroke_width=2.4,
                                 fill_color=BG, fill_opacity=0.88).move_to([1.35, -0.35, 0])
        p_comp = RoundedRectangle(corner_radius=0.14, width=2.75, height=2.95,
                                  stroke_color=NEURON_WHITE, stroke_width=2.4,
                                  fill_color=BG, fill_opacity=0.88).move_to([4.55, -0.35, 0])

        base_y = -1.32
        ref_h = 0.74
        high_h = 1.62

        axis_dis = Line([p_dis.get_left()[0] + 0.22, base_y, 0],
                        [p_dis.get_right()[0] - 0.22, base_y, 0],
                        color=NEURON_WHITE, stroke_width=3.2)
        axis_comp = Line([p_comp.get_left()[0] + 0.22, base_y, 0],
                         [p_comp.get_right()[0] - 0.22, base_y, 0],
                         color=NEURON_WHITE, stroke_width=3.2)
        dis_a_lbl = T("A", size=22, color=EYE_A_TEAL, weight=BOLD).next_to([0.92, base_y, 0], DOWN, buff=0.10)
        dis_b_lbl = T("B", size=22, color=EYE_B_AMBER, weight=BOLD).next_to([1.78, base_y, 0], DOWN, buff=0.10)
        comp_a_lbl = T("A", size=22, color=EYE_A_TEAL, weight=BOLD).next_to([4.12, base_y, 0], DOWN, buff=0.10)
        comp_b_lbl = T("B", size=22, color=EYE_B_AMBER, weight=BOLD).next_to([4.98, base_y, 0], DOWN, buff=0.10)

        ref_dis = DashedLine([p_dis.get_left()[0] + 0.22, base_y + ref_h, 0],
                             [p_dis.get_right()[0] - 0.22, base_y + ref_h, 0],
                             color=NEURON_WHITE, stroke_width=2.6, dash_length=0.10)
        ref_comp = DashedLine([p_comp.get_left()[0] + 0.22, base_y + ref_h, 0],
                              [p_comp.get_right()[0] - 0.22, base_y + ref_h, 0],
                              color=NEURON_WHITE, stroke_width=2.6, dash_length=0.10)
        ref_lbl = T("one-eye-closed result", size=22, color=NEURON_WHITE).move_to([2.95, -2.25, 0])

        self.play(FadeIn(pred_head), FadeIn(p_dis), FadeIn(p_comp),
                  Create(axis_dis), Create(axis_comp),
                  FadeIn(dis_a_lbl), FadeIn(dis_b_lbl), FadeIn(comp_a_lbl), FadeIn(comp_b_lbl),
                  Create(ref_dis), Create(ref_comp), FadeIn(ref_lbl), run_time=0.6)

        self.at("disuse predicts")
        da = Rectangle(width=0.62, height=ref_h, fill_color=EYE_A_TEAL, fill_opacity=0.88,
                       stroke_color=EYE_A_TEAL, stroke_width=1.5)
        db = Rectangle(width=0.62, height=ref_h, fill_color=EYE_B_AMBER, fill_opacity=0.88,
                       stroke_color=EYE_B_AMBER, stroke_width=1.5)
        da.move_to([0.92, base_y + ref_h / 2, 0])
        db.move_to([1.78, base_y + ref_h / 2, 0])
        dl_title = T("Disuse", size=26, color=NEURON_WHITE, weight=BOLD).move_to([1.35, 0.82, 0])
        self.play(FadeIn(dl_title), GrowFromEdge(da, DOWN), GrowFromEdge(db, DOWN), run_time=0.85)
        self.bring_to_front(ref_dis, axis_dis)

        self.at("competition predicts")
        ca = Rectangle(width=0.62, height=high_h, fill_color=EYE_A_TEAL, fill_opacity=0.88,
                       stroke_color=EYE_A_TEAL, stroke_width=1.5)
        cb = Rectangle(width=0.62, height=high_h, fill_color=EYE_B_AMBER, fill_opacity=0.88,
                       stroke_color=EYE_B_AMBER, stroke_width=1.5)
        ca.move_to([4.12, base_y + high_h / 2, 0])
        cb.move_to([4.98, base_y + high_h / 2, 0])
        cl_title = T("Competition", size=26, color=NEURON_WHITE, weight=BOLD).move_to([4.55, 0.82, 0])
        self.play(FadeIn(cl_title), GrowFromEdge(ca, DOWN), GrowFromEdge(cb, DOWN), run_time=0.85)
        self.bring_to_front(ref_comp, axis_comp)
        self.finish()


class S11GradLimits(SpokenScene):
    """Pathway checks (retina, relay, cortex), youth vs adult shift arrows, metadata tags."""
    def construct(self):
        badge = level_badge(3)
        tag = stag("schematic")
        self.add(badge, tag)

        # Top pathway: retina -> relay -> cortex
        y_top = 1.35
        ap = make_aperture([-3.55, y_top, 0], EYE_A_TEAL, scale=0.84)
        relay = Circle(radius=0.34, stroke_color=NEURON_WHITE, stroke_width=3.2,
                       fill_color=BG, fill_opacity=0.92).move_to([0.35, y_top, 0])
        cortex = make_neuron_cluster([3.95, y_top, 0], scale=0.72)

        l1 = Line(ap.lens.get_right(), relay.get_left(), color=EYE_A_TEAL, stroke_width=3.6)
        l2 = Line(relay.get_right(), cortex.get_left() + RIGHT * 0.2, color=EYE_A_TEAL, stroke_width=3.6)
        sp1 = make_pulse_dots(l1.get_start(), l1.get_end(), EYE_A_TEAL, n=5, radius=0.095, speed=0.58, seed=1)
        sp2 = make_pulse_dots(l2.get_start(), l2.get_end(), EYE_A_TEAL, n=5, radius=0.095, speed=0.58, seed=3)

        self.add(l1, l2, ap, relay, cortex, sp1, sp2)

        self.at("retina")
        lbl_ret = T("retina", size=28, color=EYE_A_TEAL, weight=BOLD).next_to(ap.lens, DOWN, buff=0.20)
        self.play(FadeIn(lbl_ret), run_time=0.45)

        self.at("relay")
        lbl_rel = T("relay", size=28, color=NEURON_WHITE, weight=BOLD).next_to(relay, DOWN, buff=0.20)
        lbl_ctx = T("cortex", size=28, color=NEURON_WHITE, weight=BOLD).next_to(cortex, DOWN, buff=0.14)
        self.play(FadeIn(lbl_rel), FadeIn(lbl_ctx), run_time=0.55)

        self.at("both should still respond")
        self.play(Indicate(ap.lens, color=EYE_A_TEAL, scale_factor=1.12),
                  Indicate(relay, color=NEURON_WHITE, scale_factor=1.15), run_time=0.8)

        self.at("weak responses there")
        weak_trace = DashedLine([relay.get_left()[0] - 0.1, y_top + 0.65, 0],
                                [cortex.get_left()[0] - 0.25, y_top + 0.65, 0],
                                color=EYE_A_TEAL, stroke_width=2.6, dash_length=0.14)
        up_lbl = T("upstream change?", size=26, color=NEURON_WHITE, weight=BOLD).move_to([0.95, y_top + 1.08, 0])
        self.play(Create(weak_trace), FadeIn(up_lbl), run_time=0.7)
        self.wait(1.1)
        self.play(FadeOut(weak_trace), FadeOut(up_lbl), run_time=0.45)

        self.at("test adults too")
        y_arr_lbl = T("youth shift", size=26, color=NEURON_WHITE).move_to([-2.4, -1.15, 0])
        y_arr = Arrow([-1.1, -1.15, 0], [4.1, -1.15, 0], color=NEURON_WHITE, stroke_width=4.5, buff=0)
        a_arr_lbl = T("adult shift", size=26, color=NEURON_WHITE).move_to([-2.4, -1.85, 0])
        a_arr = Arrow([-1.1, -1.85, 0], [0.25, -1.85, 0], color=NEURON_WHITE, stroke_width=4.5, buff=0,
                      max_tip_length_to_length_ratio=0.35)
        self.play(FadeIn(y_arr_lbl), Create(y_arr), run_time=0.7)
        self.at("far smaller")
        self.play(FadeIn(a_arr_lbl), Create(a_arr), run_time=0.65)

        self.at("species")
        c_sp = boxed_label("species", color=NEURON_WHITE, size=26).move_to([-2.4, -2.75, 0])
        self.play(FadeIn(c_sp), run_time=0.4)

        self.at("age")
        c_ag = boxed_label("age", color=NEURON_WHITE, size=26).move_to([-0.2, -2.75, 0])
        self.play(FadeIn(c_ag), run_time=0.4)

        self.at("closure length")
        c_cl = boxed_label("closure length", color=NEURON_WHITE, size=26).move_to([2.65, -2.75, 0])
        self.play(FadeIn(c_cl), run_time=0.45)
        self.finish()


class S12GradEnabled(SpokenScene):
    """Three quick clause-timed icons (each cleared before the next), objects only."""
    def construct(self):
        badge = level_badge(3)
        tag = stag("schematic")
        self.add(badge, tag)

        # Compact schematic circuit at left
        c_in1 = np.array([-5.2, 0.15, 0])
        c_in2 = np.array([-5.2, -1.35, 0])
        c_node = np.array([-2.3, -0.60, 0])
        l1 = Line(c_in1, c_node + UP * 0.1, color=EYE_A_TEAL, stroke_width=3.2)
        l2 = Line(c_in2, c_node + DOWN * 0.1, color=EYE_B_AMBER, stroke_width=3.2)
        n_cl = make_neuron_cluster([-1.65, -0.60, 0], scale=0.78)
        p1 = make_pulse_dots(c_in1, c_node + UP * 0.1, EYE_A_TEAL, n=4, radius=0.08, speed=0.52, seed=1)
        p2 = make_pulse_dots(c_in2, c_node + DOWN * 0.1, EYE_B_AMBER, n=4, radius=0.08, speed=0.52, seed=3)
        self.add(l1, l2, n_cl, p1, p2)

        # Icon 1: alternating TEAL/AMBER eye stripes
        self.at("eye stripes")
        patch_frame = RoundedRectangle(corner_radius=0.14, width=3.1, height=2.1,
                                       stroke_color=NEURON_WHITE, stroke_width=3.0).move_to([2.7, 0.1, 0])
        stripes = VGroup()
        for i in range(6):
            col = EYE_A_TEAL if i % 2 == 0 else EYE_B_AMBER
            bar = Rectangle(width=0.45, height=1.88, fill_color=col, fill_opacity=0.88, stroke_width=0)
            bar.move_to([patch_frame.get_left()[0] + 0.42 + i * 0.45, 0.1, 0])
            stripes.add(bar)
        lbl1 = T("eye stripes", size=34, color=NEURON_WHITE, weight=BOLD).move_to([2.7, -1.6, 0])
        ic1 = VGroup(patch_frame, stripes, lbl1)
        self.play(FadeIn(patch_frame), LaggedStart(*[FadeIn(s) for s in stripes], lag_ratio=0.08),
                  FadeIn(lbl1), run_time=0.8)

        # Icon 2: inhibitory timing gate
        self.at("inhibition's")
        self.play(FadeOut(ic1), run_time=0.25)
        gate_frame = RoundedRectangle(corner_radius=0.14, width=2.8, height=2.0,
                                      stroke_color=NEURON_WHITE, stroke_width=3.2,
                                      fill_color=BG, fill_opacity=0.9).move_to([2.7, 0.1, 0])
        gate_bar = Line([2.7, 0.75, 0], [2.7, -0.55, 0], color=NEURON_WHITE, stroke_width=5.0)
        gate_in = Arrow([1.45, 0.1, 0], [2.55, 0.1, 0], color=NEURON_WHITE, stroke_width=3.6, buff=0)
        gate_out = Arrow([2.85, 0.1, 0], [3.95, 0.1, 0], color=NEURON_WHITE, stroke_width=3.6, buff=0)
        lbl2 = T("inhibitory timing", size=34, color=NEURON_WHITE, weight=BOLD).move_to([2.7, -1.6, 0])
        ic2 = VGroup(gate_frame, gate_bar, gate_in, gate_out, lbl2)
        self.play(FadeIn(gate_frame), FadeIn(gate_bar), Create(gate_in), Create(gate_out), FadeIn(lbl2), run_time=0.5)
        self.play(gate_bar.animate.shift(UP * 0.55), run_time=0.55)
        self.play(gate_bar.animate.shift(DOWN * 0.55), run_time=0.55)

        # Icon 3: PURPLE sound spectrogram beside dashed stored-song outline
        self.at("songbirds'")
        self.play(FadeOut(ic2), run_time=0.25)
        spec_curve = FunctionGraph(
            lambda x: 0.45 * np.sin(3.6 * x) + 0.25 * np.cos(7.2 * x),
            x_range=[-1.4, 1.4], color=SOUND_PURPLE, stroke_width=4.5
        ).move_to([2.7, 0.2, 0])
        stored_curve = DashedVMobject(
            FunctionGraph(
                lambda x: 0.45 * np.sin(3.6 * x - 0.35) + 0.22 * np.cos(6.8 * x),
                x_range=[-1.4, 1.4], color=NEURON_WHITE, stroke_width=3.0
            ).move_to([2.7, 0.38, 0]),
            num_dashes=26,
        )
        lbl3 = T("song memory", size=34, color=NEURON_WHITE, weight=BOLD).move_to([2.7, -1.6, 0])
        self.play(Create(stored_curve), Create(spec_curve), FadeIn(lbl3), run_time=0.9)
        self.finish()


class S13Close(SpokenScene):
    """Expand corner badge into full HopLadder at left (here=3); fill 4 rungs on cues."""
    def construct(self):
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.65,
            y_bottom=-2.65,
            spacing=1.42,
            text_w=6.8,
            hex_h=0.68,
            level_size=22,
            title_size=23,
            note_size=22,
        )
        self.add(lad)

        # Right side: calm dimmer-to-circuit world with faint critical-period hump behind
        P_bg = Plot(
            box=(2.15, 6.25, -2.05, 1.85),
            xr=(0, 10), yr=(0, 1.08),
            xticks=(), yticks=(),
            color=NEURON_WHITE, stroke=2.0,
        ).set_opacity(0.35)
        hump_bg = P_bg.curve(critical_period_fn, x0=0.05, x1=9.6, color=NEURON_WHITE, width=3.5, opacity=0.35)
        s_in = np.array([1.7, 0.7, 0])
        p_in = np.array([1.7, -0.9, 0])
        c_end = np.array([4.3, -0.1, 0])
        tr1 = Line(s_in, c_end + UP * 0.15, color=SIGHT_BLUE, stroke_width=3.0)
        tr2 = Line(p_in, c_end + DOWN * 0.15, color=SOUND_PURPLE, stroke_width=3.0)
        n_cl = make_neuron_cluster([5.15, -0.1, 0], scale=0.82)
        dp1 = make_pulse_dots(s_in, c_end + UP * 0.15, SIGHT_BLUE, n=5, radius=0.08, speed=0.45, seed=1)
        dp2 = make_pulse_dots(p_in, c_end + DOWN * 0.15, SOUND_PURPLE, n=5, radius=0.08, speed=0.40, seed=4)
        self.add(P_bg, hump_bg, tr1, tr2, n_cl, dp1, dp2)

        self.at("changing")
        self.play(FadeIn(lad.fill(0, "Dim or time one input")), run_time=0.55)

        self.at("input")
        self.play(FadeIn(lad.fill(1, "Map critical periods across ages")), run_time=0.55)

        self.at("different")
        self.play(FadeIn(lad.fill(2, "Score shifts with an index")), run_time=0.55)

        self.at("reveals")
        self.play(FadeIn(lad.fill(3, "Test competing explanations with controls")), run_time=0.65)
        self.finish()


class S14End(EndCard):
    LINE = "Changing sensory input at different ages reveals when experience shapes brain circuits."
