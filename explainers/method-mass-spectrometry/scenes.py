# ==============================================================================
# Mass Spectrometry: From Molecular Races to Protein Identity
# Ladder Film: method-mass-spectrometry-ladder
#
# COLOUR MAP (one colour per concept, kept identical across the entire film):
#   TEAL   (#3FB8C0) : followed target protein and its peptides
#   GREY   (#8B93A1) : all other sample proteins / background peptides / neutral gas & vacuum dots
#   GOLD   (#D4A843) : electric charge badges (+, +1) and HopLadder current rung / level name
#   ORANGE (#FF862F) : selected same-end fragment peaks, hollow fragment outlines, resolved alanine
#   GREEN  (#83C167) : expected blank spectrum
#   RED    (#FC6255) : contamination warning peaks and contaminant peptides
#   TEXT   (#E8EAF0) : apparatus outlines, carts, launch push arrows, MS1/MS2 peaks, reference bars
#   (Note: S02G7Race uses only TEXT outlines/arrows for the race itself; GOLD appears first at High school.)
#
# ONE WORLD, CARRIED ACROSS SCENES:
#   A transparent sample tube ("cell extract") feeds a mixture of folded ribbons (TEAL + GREY).
#   The racetrack (start -> launch zone -> finish) converts to the time-of-flight tube with
#   launch plates and detector plate. An upright liquid column feeds the charged spray tip.
#   Arrival ticks on a "flight time" timeline map via m/z proportional to t^2 onto the spectrum
#   (schematic). The spectrum leads into the three-stage tandem MS bench (first stage, collision
#   zone, second stage) and fragment spectrum, zoomed into the 204/275 gap panel, then stacked
#   common-m/z tracks for database matching, blank control, detection limit, and the full HopLadder.
#
# SCENE-BY-SCENE CHANGE PLAN (what moves, and what it is computed from):
#   s00_g7_hook     : Zooms from cell-extract tube drop into drifting ribbons (seeded trajectories),
#                     slides balance in beside window, zooms back to TEAL ribbon with "?".
#   s01_title       : Standard TitleCard (LESSON = "Methods Library", TITLE = script title).
#   s02_g7_race     : Two carts accelerate across equal launch zone under equal push arrows (v ~ 1/sqrt(m),
#                     m2 = 4*m1 -> v2 = 0.5*v1), then two neutral molecules race to a ticking stopwatch.
#   s03_hs_prep     : Hex hops Grade 7->High school; TEAL/GREY ribbons unfold into bead chains, enzyme
#                     cuts chains into shorter peptides that travel at different speeds down a liquid column.
#   s04_hs_flight   : Droplets continuously stream & shrink from spray tip releasing GOLD '+' charged peptides;
#                     Race 1 (equal q, different m -> v ~ 1/sqrt(m)) and Race 2 (equal m, q=2 vs q=1 -> v2 = sqrt(2)*v1).
#   s05_hs_spectrum : Arriving ions drop ticks on "flight time" axis; each tick maps via m/z = k*t^2 to
#                     a peak position and increments that peak height step-by-step (TEAL + GREY add together).
#   s06_hs_careers  : Spectrum parks as a compact textless schematic icon at left; three object-only cards
#                     slide in & settle on spoken clauses, then clear and full spectrum returns.
#   s07_col_tandem  : Hex hops High school->College; two same-mass rearranged peptides fall in selection
#                     bracket; bench transforms into 3 stages; moving gas dots cleave TEAL ions at different
#                     links; charged pieces hit detector and build fragment spectrum, two peaks outlined ORANGE.
#   s08_col_predict : Progressively reveals ORANGE peaks at 204 & 275, hollow bead cartoons + GOLD +1 badges,
#                     gap bracket, and proportional bars for glycine (57) and alanine (71) with predict question.
#   s09_pause       : PredictPause holds exact question state for 4.5 s with slim contracting timer bar.
#   s10_col_answer  : Alanine bar slides up to fill the 71-unit gap exactly (glycine falls short at 57);
#                     "275 − 204 = 71" builds term by term; extra bead fills ORANGE; leucine = isoleucine bars.
#   s11_grad_match  : Hex hops College->Graduate; sequence strips map to predicted tracks for Ref A & B;
#                     peptide 1 matches both, peptide 2 matches only A, peptide 1 returns -> A "stronger match".
#   s12_grad_blank  : Blank vial travels through enzyme/column/spray -> GREEN expected blank; contaminant vial
#                     sheds RED peptides -> matching RED peaks; TEAL peaks shrink below schematic detection limit.
#   s13_grad_enabled: Instrument parks left; three object-only cards animate in sequence (protein-survey
#                     spectra lighting up, blood-spot card sliding, hormone vial beside spectrum).
#   s14_close       : Corner badge expands into full HopLadder at left (4 rungs filled on cues); right side
#                     shows cell-extract tube, aligned fragment pattern, and two peptides converging on Ref A.
#   s15_end         : Standard EndCard with word-for-word take-home line (split cleanly across two lines).
# ==============================================================================

from bp_parts import *
from bp_ladder import HopLadder

ORANGE_COL = ORANGE
LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------------------
# Shared helpers
# ------------------------------------------------------------------------------
def level_badge(level_index=0, with_name=True):
    """Mini HopLadder badge fixed inside x in [-6.3, -3.6], y in [1.7, 3.5]."""
    x = -5.98
    half = 0.22
    y_bot = 1.92
    sp = 0.36
    top = y_bot + 3 * sp
    rails = VGroup(
        Line([x - half, y_bot - 0.14, 0], [x - half, top + 0.22, 0], color=TEXT, stroke_width=3.2),
        Line([x + half, y_bot - 0.14, 0], [x + half, top + 0.22, 0], color=TEXT, stroke_width=3.2),
    )
    rungs = VGroup(*[
        Line([x - half, y_bot + i * sp, 0], [x + half, y_bot + i * sp, 0], color=TEXT, stroke_width=3.6)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True
    gold = Line(
        [x - half * 0.85, y_bot + level_index * sp, 0],
        [x + half * 0.85, y_bot + level_index * sp, 0],
        color=GOLD, stroke_width=4.5,
    )
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True
    hx = hex_mascot(0.42)
    hx.move_to([x, y_bot + level_index * sp + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True
    g = VGroup(rails, rungs, gold, hx)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hx = hx
    g.x = x
    g.y_bot = y_bot
    g.sp = sp
    g.level_index = level_index
    if with_name:
        lab = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
        lab.move_to([-5.58, y_bot + 1.5 * sp, 0], aligned_edge=LEFT)
        lab.layout_ok = True
        g.name = lab
        g.add(lab)
    else:
        g.name = None
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung on the corner badge, cleanly replacing the level name."""
    y_new = badge.y_bot + new_level * badge.sp
    target_hx = np.array([badge.x, y_new + badge.hx.height / 2 + 0.03, 0])
    old_lab = badge.name
    new_lab = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_lab.move_to([-5.58, badge.y_bot + 1.5 * badge.sp, 0], aligned_edge=LEFT)
    new_lab.layout_ok = True

    # Hop arc + gold move + clean fade out of old name in first half
    scene.play(
        badge.hx.animate(path_arc=-1.0).move_to(target_hx),
        badge.gold.animate.move_to([badge.x, y_new, 0]),
        FadeOut(old_lab),
        run_time=run_time * 0.55,
        rate_func=smooth,
    )
    badge.remove(old_lab)
    scene.remove(old_lab)
    badge.name = new_lab
    badge.add(new_lab)
    badge.level_index = new_level
    scene.play(FadeIn(new_lab), run_time=run_time * 0.45)

    center_anchor = badge.get_center().copy()
    scene.play(
        badge.animate.scale(1.12, about_point=center_anchor),
        run_time=0.16,
        rate_func=there_and_back,
    )


def make_ribbon(color=TEAL, width=1.1, height=0.60, seed=1, stroke_width=5.2):
    """A folded ribbon cartoon (no molecular structures, no bonds or rings)."""
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 1, 24)
    freq = rng.uniform(1.6, 2.6)
    phase = rng.uniform(0, np.pi)
    xs = (t - 0.5) * width + 0.08 * width * np.sin(2 * np.pi * t * freq * 1.4 + phase)
    ys = 0.42 * height * np.sin(2 * np.pi * t * freq + phase)
    pts = [np.array([x, y, 0.0]) for x, y in zip(xs, ys)]
    m = VMobject(stroke_color=color, stroke_width=stroke_width, fill_opacity=0)
    m.set_points_smoothly(pts)
    m.set_cap_style(CapStyleType.ROUND)
    return m


def make_sample_tube(scale=1.0, drop_color=TEAL, fill_level=0.50):
    """Schematic transparent sample tube with a liquid drop inside."""
    w, h = 0.90 * scale, 2.25 * scale
    rim = RoundedRectangle(corner_radius=0.05 * scale, width=w * 1.16, height=0.14 * scale,
                           stroke_color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.15)
    body = RoundedRectangle(corner_radius=0.28 * scale, width=w, height=h,
                            stroke_color=TEXT, stroke_width=3.2, fill_color=TEXT, fill_opacity=0.08)
    rim.next_to(body, UP, buff=-0.04 * scale)
    liq_h = h * fill_level
    liq = RoundedRectangle(corner_radius=0.2 * scale, width=w * 0.84, height=liq_h,
                           stroke_color=drop_color, stroke_width=1.8, fill_color=drop_color, fill_opacity=0.38)
    liq.move_to([body.get_center()[0], body.get_bottom()[1] + liq_h / 2 + 0.09 * scale, 0])
    drop = VGroup(
        Polygon([0, 0.26 * scale, 0], [0.18 * scale, -0.02 * scale, 0], [0, -0.18 * scale, 0],
                [-0.18 * scale, -0.02 * scale, 0], stroke_color=drop_color, stroke_width=2,
                fill_color=drop_color, fill_opacity=0.7),
        Circle(radius=0.15 * scale, stroke_width=0, fill_color=drop_color, fill_opacity=0.7).shift(DOWN * 0.04 * scale),
    )
    drop.move_to(body.get_center() + DOWN * 0.1 * scale)
    g = VGroup(liq, body, rim, drop)
    g.body = body
    g.drop = drop
    g.liq = liq
    return g


def make_balance(scale=1.0):
    """Simple schematic two-pan balance."""
    base = Polygon([-0.75 * scale, 0, 0], [0.75 * scale, 0, 0], [0.48 * scale, 0.22 * scale, 0],
                   [-0.48 * scale, 0.22 * scale, 0], stroke_color=TEXT, stroke_width=2.8,
                   fill_color=TEXT, fill_opacity=0.18)
    pillar = Line([0, 0.22 * scale, 0], [0, 1.55 * scale, 0], color=TEXT, stroke_width=4.0)
    beam = Line([-1.1 * scale, 1.52 * scale, 0], [1.1 * scale, 1.52 * scale, 0], color=TEXT, stroke_width=4.0)
    pivot = Dot([0, 1.52 * scale, 0], radius=0.08 * scale, color=TEXT)
    pans = VGroup()
    for sx in (-1.0, 1.0):
        px = sx * 1.05 * scale
        l1 = Line([px, 1.52 * scale, 0], [px - 0.36 * scale, 0.90 * scale, 0], color=TEXT, stroke_width=2.4)
        l2 = Line([px, 1.52 * scale, 0], [px + 0.36 * scale, 0.90 * scale, 0], color=TEXT, stroke_width=2.4)
        pan = Arc(radius=0.40 * scale, start_angle=PI, angle=PI, arc_center=[px, 0.96 * scale, 0],
                  color=TEXT, stroke_width=3.2)
        pans.add(l1, l2, pan)
    return VGroup(base, pillar, beam, pans, pivot)


def make_cart(loaded=False, color=TEXT, scale=1.0):
    """Schematic shopping cart drawn purely in outline."""
    basket = Polygon(
        [-0.58 * scale, 0.44 * scale, 0],
        [0.55 * scale, 0.44 * scale, 0],
        [0.44 * scale, -0.12 * scale, 0],
        [-0.44 * scale, -0.12 * scale, 0],
        stroke_color=color, stroke_width=3.4, fill_color=color, fill_opacity=0.08,
    )
    handle = VMobject(stroke_color=color, stroke_width=3.4)
    handle.set_points_as_corners([
        np.array([-0.58 * scale, 0.44 * scale, 0]),
        np.array([-0.72 * scale, 0.58 * scale, 0]),
        np.array([-0.84 * scale, 0.58 * scale, 0]),
    ])
    chassis = Line([-0.44 * scale, -0.28 * scale, 0], [0.48 * scale, -0.28 * scale, 0], color=color, stroke_width=3.0)
    strut1 = Line([-0.38 * scale, -0.12 * scale, 0], [-0.38 * scale, -0.28 * scale, 0], color=color, stroke_width=2.6)
    strut2 = Line([0.38 * scale, -0.12 * scale, 0], [0.38 * scale, -0.28 * scale, 0], color=color, stroke_width=2.6)
    w1 = Circle(radius=0.12 * scale, stroke_color=color, stroke_width=3.0, fill_color=BG, fill_opacity=1).move_to([-0.29 * scale, -0.39 * scale, 0])
    w2 = Circle(radius=0.12 * scale, stroke_color=color, stroke_width=3.0, fill_color=BG, fill_opacity=1).move_to([0.29 * scale, -0.39 * scale, 0])
    g = VGroup(basket, handle, chassis, strut1, strut2, w1, w2)
    if loaded:
        boxes = VGroup(
            Rectangle(width=0.38 * scale, height=0.32 * scale, stroke_color=color, stroke_width=2.6, fill_color=color, fill_opacity=0.22).move_to([-0.19 * scale, 0.08 * scale, 0]),
            Rectangle(width=0.40 * scale, height=0.32 * scale, stroke_color=color, stroke_width=2.6, fill_color=color, fill_opacity=0.22).move_to([0.21 * scale, 0.08 * scale, 0]),
            Rectangle(width=0.40 * scale, height=0.30 * scale, stroke_color=color, stroke_width=2.6, fill_color=color, fill_opacity=0.22).move_to([0.00 * scale, 0.41 * scale, 0]),
        )
        g.add(boxes)
    return g


def make_neutral_molecule(heavy=False, color=TEXT, scale=1.0):
    """Simple neutral schematic blob icon (no molecular structures)."""
    if not heavy:
        blob = RoundedRectangle(corner_radius=0.18 * scale, width=0.58 * scale, height=0.38 * scale,
                                stroke_color=color, stroke_width=3.4, fill_color=color, fill_opacity=0.16)
        return blob
    blob = RoundedRectangle(corner_radius=0.24 * scale, width=1.05 * scale, height=0.62 * scale,
                            stroke_color=color, stroke_width=3.4, fill_color=color, fill_opacity=0.22)
    return blob


def make_stopwatch(radius=0.46, color=TEXT):
    """Small schematic stopwatch icon."""
    body = Circle(radius=radius, stroke_color=color, stroke_width=3.0, fill_color=color, fill_opacity=0.08)
    crown = Rectangle(width=0.16, height=0.10, stroke_color=color, stroke_width=2.4, fill_color=color, fill_opacity=0.25)
    crown.next_to(body, UP, buff=0.02)
    hand = Line(body.get_center(), body.get_center() + UP * (radius * 0.72), color=color, stroke_width=3.2)
    g = VGroup(body, crown, hand)
    g.hand = hand
    g.body = body
    return g


def make_bead_chain(colors, radius=0.14, spacing=0.31, filled=False, stroke_width=3.4, fill_opacity=0.35):
    """String of cartoon beads (no bonds or molecular structures)."""
    g = VGroup()
    for i, c in enumerate(colors):
        fo = fill_opacity if filled else 0.0
        b = Circle(radius=radius, stroke_color=c, stroke_width=stroke_width, fill_color=c, fill_opacity=fo)
        b.move_to([i * spacing, 0, 0])
        g.add(b)
    g.move_to(ORIGIN)
    return g


def make_charge_badge(text="+", color=GOLD, radius=0.16, font_size=22):
    """GOLD charge badge."""
    circ = Circle(radius=radius, stroke_color=color, stroke_width=2.2, fill_color=color, fill_opacity=0.95)
    lab = T(text, size=font_size, color=BG, weight=BOLD).move_to(circ)
    if lab.width > circ.width * 0.8:
        lab.scale(circ.width * 0.8 / lab.width)
    g = VGroup(circ, lab)
    g.layout_ok = True
    return g


def make_peptide_icon(color=TEAL, n_beads=4, charges=0, radius=0.10, spacing=0.20):
    """Short bead string optionally wearing 1 or 2 GOLD '+' badges."""
    chain = make_bead_chain([color] * n_beads, radius=radius, spacing=spacing, filled=True,
                            stroke_width=2.6, fill_opacity=0.45)
    g = VGroup(chain)
    badges = VGroup()
    if charges == 1:
        b = make_charge_badge("+", GOLD, radius=0.13, font_size=20)
        b.move_to(chain.get_top() + UP * 0.15 + RIGHT * 0.1)
        badges.add(b)
    elif charges == 2:
        b1 = make_charge_badge("+", GOLD, radius=0.13, font_size=20)
        b2 = make_charge_badge("+", GOLD, radius=0.13, font_size=20)
        b1.move_to(chain.get_top() + UP * 0.15 + LEFT * 0.16)
        b2.move_to(chain.get_top() + UP * 0.15 + RIGHT * 0.16)
        badges.add(b1, b2)
    if len(badges):
        g.add(badges)
    g.chain = chain
    g.badges = badges
    return g


def make_spectrum_sticks(plot, peaks, color=TEXT, width=5.5):
    """Return a VGroup of stick-peak Lines inside a Plot."""
    g = VGroup()
    for x, y in peaks:
        ln = Line(plot.pt(x, 0), plot.pt(x, y), color=color, stroke_width=width)
        ln.set_cap_style(CapStyleType.ROUND)
        g.add(ln)
    return g


def make_vial_icon(liquid_color=TEXT, scale=1.0, badge_color=None):
    """Clean schematic sample vial without text inside (avoids overflow & tiny font)."""
    w, h = 1.05 * scale, 1.55 * scale
    body = RoundedRectangle(corner_radius=0.14 * scale, width=w, height=h,
                            stroke_color=TEXT, stroke_width=3.0, fill_color=TEXT, fill_opacity=0.09)
    cap = RoundedRectangle(corner_radius=0.06 * scale, width=w * 0.88, height=0.30 * scale,
                           stroke_color=badge_color or TEXT, stroke_width=2.8,
                           fill_color=badge_color or TEXT, fill_opacity=0.40)
    cap.next_to(body, UP, buff=-0.02 * scale)
    liq = RoundedRectangle(corner_radius=0.08 * scale, width=w * 0.82, height=h * 0.48,
                           stroke_color=liquid_color, stroke_width=1.8,
                           fill_color=liquid_color, fill_opacity=0.48)
    liq.move_to([body.get_center()[0], body.get_bottom()[1] + h * 0.28, 0])
    return VGroup(liq, body, cap)


def make_instrument_mini(scale=1.0):
    """Compact schematic icon of column + spray + time-of-flight tube."""
    col = RoundedRectangle(corner_radius=0.08 * scale, width=0.48 * scale, height=1.35 * scale,
                           stroke_color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.12)
    noz = Polygon([0, 0.14 * scale, 0], [0.38 * scale, 0, 0], [0, -0.14 * scale, 0],
                  stroke_color=GOLD, stroke_width=2.4, fill_color=GOLD, fill_opacity=0.35)
    noz.next_to(col, RIGHT, buff=0.14 * scale).shift(DOWN * 0.22 * scale)
    tube = RoundedRectangle(corner_radius=0.12 * scale, width=1.65 * scale, height=0.78 * scale,
                            stroke_color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.08)
    tube.next_to(noz, RIGHT, buff=0.18 * scale)
    det = Line(tube.get_corner(UR) + LEFT * 0.12 * scale + DOWN * 0.1 * scale,
               tube.get_corner(DR) + LEFT * 0.12 * scale + UP * 0.1 * scale,
               color=TEAL, stroke_width=4.8)
    lbl = T("MS", size=24, color=TEXT, weight=BOLD).move_to(tube)
    return VGroup(col, noz, tube, det, lbl)


# ==============================================================================
# S00: Hook (Grade 7)
# ==============================================================================
class S00G7Hook(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(7)
        tube = make_sample_tube(scale=1.42, drop_color=TEAL, fill_level=0.52)
        tube.move_to([-4.0, -0.05, 0])
        tube_lbl = T("cell extract", size=28, color=TEXT).next_to(tube, DOWN, buff=0.26)

        win = RoundedRectangle(corner_radius=0.24, width=6.4, height=4.6,
                               stroke_color=TEXT, stroke_width=3.4, fill_color=TEXT, fill_opacity=0.05)
        win.move_to([1.3, 0.0, 0])
        zoom_lines = VGroup(
            DashedLine(tube.drop.get_top() + RIGHT * 0.1, win.get_corner(UL) + DOWN * 0.3, color=TEAL, stroke_width=2.4),
            DashedLine(tube.drop.get_bottom() + RIGHT * 0.1, win.get_corner(DL) + UP * 0.3, color=TEAL, stroke_width=2.4),
        )
        zoom_lines.layout_ok = True

        ribbons = VGroup()
        ribbon_vels = []
        for i in range(15):
            is_target = (i == 0)
            col = TEAL if is_target else GREY
            sw = 7.0 if is_target else 4.2
            r = make_ribbon(color=col, width=rng.uniform(1.05, 1.42), height=rng.uniform(0.46, 0.68),
                            seed=100 + i, stroke_width=sw)
            if is_target:
                r.move_to(win.get_center())
                vx, vy = 0.22, 0.14
            else:
                r.move_to(win.get_center() + np.array([rng.uniform(-2.2, 2.2), rng.uniform(-1.6, 1.6), 0.0]))
                vx, vy = rng.uniform(-0.42, 0.42), rng.uniform(-0.32, 0.32)
            r.layout_ok = True
            ribbons.add(r)
            ribbon_vels.append([vx, vy])
        target_rib = ribbons[0]

        cx, cy = win.get_center()[0], win.get_center()[1]
        hx_lim, hy_lim = 2.4, 1.65

        def drift_ribbons(mob, dt):
            for idx, r in enumerate(mob):
                vx, vy = ribbon_vels[idx]
                r.shift([vx * dt, vy * dt, 0])
                p = r.get_center()
                if p[0] > cx + hx_lim or p[0] < cx - hx_lim:
                    ribbon_vels[idx][0] = -vx
                if p[1] > cy + hy_lim or p[1] < cy - hy_lim:
                    ribbon_vels[idx][1] = -vy

        ribbons.add_updater(drift_ribbons)

        self.play(FadeIn(tube), FadeIn(tube_lbl), run_time=0.6)
        self.play(Create(zoom_lines), FadeIn(win), FadeIn(ribbons), run_time=0.8)

        self.at("thousands")
        count_lbl = T("thousands of proteins", size=28, color=TEXT, weight=BOLD).next_to(win, UP, buff=0.22)
        self.play(FadeIn(count_lbl, shift=DOWN * 0.1), run_time=0.5)

        self.at("too small")
        ribbons.remove_updater(drift_ribbons)
        self.play(
            VGroup(win, ribbons, count_lbl).animate.shift(LEFT * 1.45).scale(0.80),
            FadeOut(zoom_lines),
            VGroup(tube, tube_lbl).animate.shift(LEFT * 1.35).scale(0.78),
            run_time=0.7,
        )
        cx, cy = win.get_center()[0], win.get_center()[1]
        hx_lim, hy_lim = 1.8, 1.2
        ribbons.add_updater(drift_ribbons)

        bal = make_balance(scale=1.10).move_to([4.60, -0.15, 0])
        too_small = T("too small to weigh", size=26, color=TEXT, weight=BOLD).next_to(bal, DOWN, buff=0.32)
        self.play(FadeIn(bal, shift=LEFT * 0.3), FadeIn(too_small), run_time=0.7)

        self.at("which proteins")
        ribbons.remove_updater(drift_ribbons)
        badge = level_badge(0)
        self.play(
            FadeOut(bal),
            FadeOut(too_small),
            FadeOut(count_lbl),
            *[r.animate.set_stroke(opacity=0.25) for r in ribbons[1:]],
            target_rib.animate.scale(1.65).move_to(win.get_center() + LEFT * 0.45),
            run_time=0.65,
        )
        q_mark = T("?", size=58, color=TEAL, weight=BOLD).next_to(target_rib, RIGHT, buff=0.22)
        q_lbl = T("Which proteins?", size=30, color=TEAL, weight=BOLD).next_to(win, UP, buff=0.22)
        self.play(FadeIn(q_mark, scale=1.2), FadeIn(q_lbl), FadeIn(badge), run_time=0.6)

        self.finish()


# ==============================================================================
# S01: Title Card (silent 2 s)
# ==============================================================================
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Mass Spectrometry: From Molecular Races to Protein Identity"

    def construct(self):
        brand = T(SITE_NAME, size=22, color=TEAL, weight=BOLD).set_opacity(0.9)
        brand.layout_ok = True
        lesson = T(self.LESSON.upper(), size=22, color=GREY)
        title = T(self.TITLE, size=54, font=TITLE_FONT)
        fit(title, max_w=11.5)
        rule = Line(LEFT * 1.2, RIGHT * 1.2, color=GOLD, stroke_width=4)
        g = VGroup(brand, lesson, title, rule).arrange(DOWN, buff=0.32)
        self.add(g)
        self.finish()


# ==============================================================================
# S02: Grade 7 — Shopping-cart race (GOLD only for the two identical '+' badges)
# ==============================================================================
class S02G7Race(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tube = make_sample_tube(scale=0.66, drop_color=TEXT, fill_level=0.48).move_to([-5.95, 0.25, 0])
        title_lbl = T("MS = mass spectrometry", size=30, color=TEXT, weight=BOLD).move_to([0.4, 2.95, 0])

        x_start = -4.1
        x_launch_end = -2.5
        x_finish = 3.9
        y_top = 0.60
        y_bot = -1.60

        lane_top = Line([x_start - 0.85, y_top - 0.52, 0], [x_finish + 0.65, y_top - 0.52, 0], color=TEXT, stroke_width=3.0)
        lane_bot = Line([x_start - 0.85, y_bot - 0.52, 0], [x_finish + 0.65, y_bot - 0.52, 0], color=TEXT, stroke_width=3.0)
        start_line = DashedLine([x_start, y_bot - 0.72, 0], [x_start, y_top + 0.85, 0], color=TEXT, stroke_width=2.6)
        finish_line = Line([x_finish, y_bot - 0.72, 0], [x_finish, y_top + 0.85, 0], color=TEXT, stroke_width=4.0)

        lz_top = Rectangle(width=x_launch_end - x_start, height=1.18, stroke_color=TEXT, stroke_width=2.0,
                           fill_color=TEXT, fill_opacity=0.12).move_to([(x_start + x_launch_end) / 2, y_top + 0.08, 0])
        lz_bot = Rectangle(width=x_launch_end - x_start, height=1.18, stroke_color=TEXT, stroke_width=2.0,
                           fill_color=TEXT, fill_opacity=0.12).move_to([(x_start + x_launch_end) / 2, y_bot + 0.08, 0])
        lz_top.layout_ok = True
        lz_bot.layout_ok = True
        start_line.layout_ok = True
        finish_line.layout_ok = True

        lz_lbl = T("launch zone", size=24, color=TEXT).move_to([(x_start + x_launch_end) / 2, y_top + 1.32, 0])
        st_lbl = T("start", size=24, color=TEXT).move_to([x_start, y_bot - 1.02, 0])
        fn_lbl = T("finish", size=24, color=TEXT).move_to([x_finish, y_bot - 1.02, 0])
        schem = scope_tag("schematic", color=TEXT)

        track = VGroup(lz_top, lz_bot, lane_top, lane_bot, start_line, finish_line, lz_lbl, st_lbl, fn_lbl)

        # Build carts with visible wheel spokes so turning is unmistakable
        def make_spinning_cart(loaded=False):
            c = make_cart(loaded=loaded, color=TEXT, scale=0.95)
            # w1 is c[5], w2 is c[6]
            s1 = Line(c[5].get_center() + LEFT * 0.10, c[5].get_center() + RIGHT * 0.10, color=TEXT, stroke_width=2.4)
            s2 = Line(c[6].get_center() + LEFT * 0.10, c[6].get_center() + RIGHT * 0.10, color=TEXT, stroke_width=2.4)
            c.add(s1, s2)
            c.spokes = (s1, s2)
            return c

        cart_empty = make_spinning_cart(loaded=False).move_to([x_start - 0.85, y_top, 0])
        cart_heavy = make_spinning_cart(loaded=True).move_to([x_start - 0.85, y_bot, 0])
        heavy_tag = T("4× mass", size=24, color=TEXT, weight=BOLD).move_to([x_start - 0.85, y_bot + 0.96, 0])

        self.add(badge, tube, track, schem)
        self.play(FadeIn(title_lbl), run_time=0.6)

        self.at("can work")
        t_in = ValueTracker(0.0)
        last_in1 = [x_start - 0.85]
        last_in2 = [x_start - 0.85]

        def roll_in(y, last_ref):
            def upd(m):
                nx = (x_start - 0.85) + 0.85 * t_in.get_value()
                dx = nx - last_ref[0]
                last_ref[0] = nx
                m.move_to([nx, y, 0])
                if abs(dx) > 1e-4:
                    ang = -dx / 0.12
                    for sp in m.spokes:
                        sp.rotate(ang, about_point=sp.get_center())
            return upd

        cart_empty.add_updater(roll_in(y_top, last_in1))
        cart_heavy.add_updater(roll_in(y_bot, last_in2))
        heavy_tag.add_updater(lambda m: m.move_to([cart_heavy.get_center()[0], y_bot + 0.96, 0]))
        self.play(FadeIn(cart_empty), FadeIn(cart_heavy), FadeIn(heavy_tag), run_time=0.45)
        self.play(t_in.animate.set_value(1.0), run_time=1.35, rate_func=smooth)
        cart_empty.clear_updaters()
        cart_heavy.clear_updaters()
        heavy_tag.clear_updaters()
        cart_empty.move_to([x_start, y_top, 0])
        cart_heavy.move_to([x_start, y_bot, 0])
        heavy_tag.move_to([x_start, y_bot + 0.96, 0])

        self.at("push two carts")
        # Exact frictionless equal-force equal-distance launch:
        # L_launch = 1.6, L_coast = 6.4 -> total path = 8.0, 2*L_launch + L_coast = 9.6
        # With v1 = 2.25: T1 = 9.6 / 2.25 = 4.27s (empty crosses ~9.9s)
        #                 T2 = 2 * T1 = 8.53s (loaded crosses ~14.2s, before "molecules" at 15.16s!)
        t_race = ValueTracker(0.0)
        L_launch = x_launch_end - x_start
        v1 = 2.25
        v2 = 1.125
        t1_lz = 2.0 * L_launch / v1
        a1 = v1 / t1_lz
        a2 = a1 / 4.0
        t2_lz = np.sqrt(2.0 * L_launch / a2)

        def pos_x(t, a, v, t_lz):
            if t <= t_lz:
                return x_start + 0.5 * a * t * t
            return x_launch_end + v * (t - t_lz)

        # Build clean, non-artifacting push arrows clipped strictly to launch zone
        arr1 = Arrow([x_start - 0.1, y_top + 0.05, 0], [x_start + 0.65, y_top + 0.05, 0],
                     buff=0, color=TEXT, stroke_width=6, max_tip_length_to_length_ratio=0.35)
        arr2 = Arrow([x_start - 0.1, y_bot + 0.05, 0], [x_start + 0.65, y_bot + 0.05, 0],
                     buff=0, color=TEXT, stroke_width=6, max_tip_length_to_length_ratio=0.35)

        def upd_arrow(arr, y, a, v, t_lz):
            def upd(m):
                t = t_race.get_value()
                if t <= 0.02 or t >= t_lz - 0.05:
                    m.set_opacity(0.0)
                    return
                x = pos_x(t, a, v, t_lz)
                end_x = min(x + 0.72, x_launch_end)
                if end_x - x < 0.22:
                    m.set_opacity(0.0)
                    return
                m.set_opacity(1.0)
                m.put_start_and_end_on([x - 0.08, y, 0], [end_x, y, 0])
            return upd

        arr1.add_updater(upd_arrow(arr1, y_top + 0.05, a1, v1, t1_lz))
        arr2.add_updater(upd_arrow(arr2, y_bot + 0.05, a2, v2, t2_lz))

        last_x1 = [x_start]
        last_x2 = [x_start]

        def upd_cart(y, a, v, t_lz, last_ref):
            def upd(m):
                nx = min(pos_x(t_race.get_value(), a, v, t_lz), x_finish + 0.45)
                dx = nx - last_ref[0]
                last_ref[0] = nx
                m.move_to([nx, y, 0])
                if abs(dx) > 1e-4:
                    ang = -dx / 0.12
                    for sp in m.spokes:
                        sp.rotate(ang, about_point=sp.get_center())
            return upd

        cart_empty.add_updater(upd_cart(y_top, a1, v1, t1_lz, last_x1))
        cart_heavy.add_updater(upd_cart(y_bot, a2, v2, t2_lz, last_x2))
        heavy_tag.add_updater(lambda m: m.move_to([cart_heavy.get_center()[0], y_bot + 0.96, 0]))

        half_lbl = T("half as fast", size=26, color=TEXT, weight=BOLD).move_to([0.2, y_bot - 1.02, 0]).set_opacity(0.0)
        half_lbl.add_updater(lambda m: m.set_opacity(1.0 if t_race.get_value() >= 5.2 else 0.0))

        self.add(arr1, arr2, half_lbl)
        # Single continuous linear run — zero pause, zero stall!
        T_total = 9.0
        self.play(t_race.animate.set_value(T_total), run_time=T_total, rate_func=linear)

        cart_empty.clear_updaters()
        cart_heavy.clear_updaters()
        heavy_tag.clear_updaters()
        arr1.clear_updaters()
        arr2.clear_updaters()
        half_lbl.clear_updaters()
        self.remove(arr1, arr2)

        # Molecules race
        self.at("molecules")
        mol_light = make_neutral_molecule(heavy=False, color=TEXT, scale=1.02).move_to([x_start, y_top, 0])
        mol_heavy = make_neutral_molecule(heavy=True, color=TEXT, scale=1.02).move_to([x_start, y_bot, 0])
        lbl_light = T("lighter", size=24, color=TEXT).move_to([x_start + 0.72, y_top + 0.80, 0])
        lbl_heavy = T("heavier", size=24, color=TEXT).move_to([x_start + 0.72, y_bot + 0.90, 0])

        # Equal GOLD '+' charge badge on both molecules
        b_light = make_charge_badge("+", GOLD, radius=0.14, font_size=20).move_to(mol_light.get_top() + UP * 0.14)
        b_heavy = make_charge_badge("+", GOLD, radius=0.14, font_size=20).move_to(mol_heavy.get_top() + UP * 0.14)
        g_light = VGroup(mol_light, b_light)
        g_heavy = VGroup(mol_heavy, b_heavy)

        sw = make_stopwatch(radius=0.45, color=TEXT).move_to([x_finish + 1.25, (y_top + y_bot) / 2, 0])
        sw.layout_ok = True

        self.play(
            FadeOut(cart_empty), FadeOut(cart_heavy), FadeOut(heavy_tag), FadeOut(half_lbl),
            FadeIn(g_light), FadeIn(g_heavy), FadeIn(lbl_light), FadeIn(lbl_heavy), FadeIn(sw),
            run_time=0.55,
        )

        tm = ValueTracker(0.0)
        vm1, vm2 = 3.2, 1.85
        tm1_lz = 2.0 * L_launch / vm1
        am1 = vm1 / tm1_lz
        am2 = am1 / (vm1 / vm2) ** 2
        tm2_lz = np.sqrt(2.0 * L_launch / am2)

        g_light.add_updater(lambda m: m.move_to([min(pos_x(tm.get_value(), am1, vm1, tm1_lz), x_finish + 0.35), y_top + 0.08, 0]))
        g_heavy.add_updater(lambda m: m.move_to([min(pos_x(tm.get_value(), am2, vm2, tm2_lz), x_finish + 0.35), y_bot + 0.08, 0]))
        lbl_light.add_updater(lambda m: m.move_to([max(x_start + 0.72, g_light.get_center()[0]), y_top + 0.80, 0]))
        lbl_heavy.add_updater(lambda m: m.move_to([max(x_start + 0.72, g_heavy.get_center()[0]), y_bot + 0.90, 0]))

        ma1 = Arrow([x_start - 0.1, y_top, 0], [x_start + 0.65, y_top, 0],
                    buff=0, color=TEXT, stroke_width=6, max_tip_length_to_length_ratio=0.35)
        ma2 = Arrow([x_start - 0.1, y_bot, 0], [x_start + 0.65, y_bot, 0],
                    buff=0, color=TEXT, stroke_width=6, max_tip_length_to_length_ratio=0.35)
        ma1.add_updater(upd_arrow(ma1, y_top, am1, vm1, tm1_lz))
        ma2.add_updater(upd_arrow(ma2, y_bot, am2, vm2, tm2_lz))

        self.add(ma1, ma2)
        T_m1 = (2 * L_launch + (x_finish - x_launch_end)) / vm1
        T_m2 = (2 * L_launch + (x_finish - x_launch_end)) / vm2

        self.play(tm.animate.set_value(T_m1), run_time=2.0, rate_func=linear)
        tick1 = Line([x_finish - 0.12, y_top - 0.52, 0], [x_finish + 0.12, y_top - 0.52, 0], color=GOLD, stroke_width=5)
        t_stamp1 = T("1st", size=24, color=TEXT, weight=BOLD).move_to([x_finish + 1.25, y_top + 0.35, 0])
        self.play(
            FadeIn(tick1), FadeIn(t_stamp1),
            Rotate(sw.hand, -1.2, about_point=sw.body.get_center()),
            tm.animate.set_value(T_m1 + 0.35),
            run_time=0.35, rate_func=linear,
        )
        self.play(tm.animate.set_value(T_m2), run_time=1.35, rate_func=linear)
        tick2 = Line([x_finish - 0.12, y_bot - 0.52, 0], [x_finish + 0.12, y_bot - 0.52, 0], color=GOLD, stroke_width=5)
        t_stamp2 = T("2nd", size=24, color=TEXT, weight=BOLD).move_to([x_finish + 1.25, y_bot - 0.45, 0])
        self.play(
            FadeIn(tick2), FadeIn(t_stamp2),
            Rotate(sw.hand, -1.1, about_point=sw.body.get_center()),
            run_time=0.35,
        )

        g_light.clear_updaters()
        g_heavy.clear_updaters()
        lbl_light.clear_updaters()
        lbl_heavy.clear_updaters()
        ma1.clear_updaters()
        ma2.clear_updaters()
        self.remove(ma1, ma2)

        self.finish()


# ==============================================================================
# S03: High school — Enzyme digestion & liquid column
# ==============================================================================
class S03HsPrep(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tube = make_sample_tube(scale=0.92, drop_color=TEAL, fill_level=0.5).move_to([-5.3, -1.05, 0])
        tube_lbl = T("cell extract", size=24, color=TEXT).next_to(tube, DOWN, buff=0.18)

        mini_track = RoundedRectangle(corner_radius=0.12, width=2.3, height=0.95, stroke_color=TEXT, stroke_width=2.6,
                                      fill_color=TEXT, fill_opacity=0.09).move_to([4.75, -0.35, 0])
        mini_lbl = T("instrument", size=24, color=TEXT).next_to(mini_track, UP, buff=0.14)

        rib_teal = make_ribbon(TEAL, width=2.4, height=0.72, seed=21, stroke_width=6.5).move_to([-1.8, 0.45, 0])
        rib_grey = make_ribbon(GREY, width=2.1, height=0.60, seed=42, stroke_width=4.8).move_to([-1.8, -1.15, 0])

        self.add(badge, tube, tube_lbl, rib_teal, rib_grey, mini_track, mini_lbl)

        self.at("an enzyme cuts")
        hop_badge(self, badge, 1, run_time=0.6)

        beads_teal = make_bead_chain([TEAL] * 8, radius=0.16, spacing=0.38, filled=False, stroke_width=3.6).move_to([-1.8, 0.45, 0])
        beads_grey = make_bead_chain([GREY] * 7, radius=0.15, spacing=0.36, filled=False, stroke_width=3.2).move_to([-1.8, -1.15, 0])
        aa_lbl = T("amino acids", size=26, color=TEAL, weight=BOLD).move_to([-1.8, 1.55, 0])
        self.play(
            ReplacementTransform(rib_teal, beads_teal),
            ReplacementTransform(rib_grey, beads_grey),
            FadeIn(aa_lbl),
            run_time=0.9,
        )

        self.at("shorter peptides")
        enz = VGroup(
            Arc(radius=0.34, start_angle=0.55, angle=TAU - 1.1, stroke_color=TEXT, stroke_width=3.4, fill_color=TEXT, fill_opacity=0.16),
            Line(ORIGIN, [0.30 * np.cos(0.55), 0.30 * np.sin(0.55), 0], color=TEXT, stroke_width=3.2),
            Line(ORIGIN, [0.30 * np.cos(-0.55), 0.30 * np.sin(-0.55), 0], color=TEXT, stroke_width=3.2),
        ).move_to([-2.4, 0.92, 0])
        enz_lbl = T("enzyme", size=24, color=TEXT).move_to([-3.62, 0.92, 0])

        self.play(FadeIn(enz), FadeIn(enz_lbl), run_time=0.4)
        self.play(enz.animate.move_to([-2.15, 0.45, 0]), run_time=0.35)
        self.play(enz.animate.move_to([-1.05, 0.45, 0]), run_time=0.35)
        self.play(enz.animate.move_to([-1.65, -1.15, 0]), run_time=0.35)

        p_t1 = beads_teal[:3].copy()
        p_t2 = beads_teal[3:6].copy()
        p_t3 = beads_teal[6:].copy()
        p_g1 = beads_grey[:4].copy()
        p_g2 = beads_grey[4:].copy()
        pep_lbl = T("peptides", size=26, color=TEAL, weight=BOLD).move_to([-1.8, 1.55, 0])
        self.play(
            FadeOut(beads_teal), FadeOut(beads_grey), FadeOut(enz), FadeOut(enz_lbl),
            FadeOut(aa_lbl), FadeIn(pep_lbl),
            p_t1.animate.shift(LEFT * 0.45 + UP * 0.12),
            p_t2.animate.shift(DOWN * 0.15),
            p_t3.animate.shift(RIGHT * 0.45 + UP * 0.10),
            p_g1.animate.shift(LEFT * 0.35 + DOWN * 0.12),
            p_g2.animate.shift(RIGHT * 0.4 + UP * 0.08),
            run_time=0.7,
        )

        self.at("liquid column")
        col = RoundedRectangle(corner_radius=0.20, width=1.35, height=3.85, stroke_color=TEXT, stroke_width=3.2,
                               fill_color=BLUE, fill_opacity=0.14).move_to([1.65, 0.15, 0])
        col_lbl = T("liquid column", size=26, color=TEXT, weight=BOLD).next_to(col, UP, buff=0.20)
        outlet_y = col.get_bottom()[1] + 0.15
        # Align instrument box straight across from the column outlet
        self.play(
            mini_track.animate.move_to([4.75, outlet_y, 0]),
            mini_lbl.animate.move_to([4.75, outlet_y + 0.72, 0]),
            Create(col), FadeIn(col_lbl),
            run_time=0.5,
        )
        outlet = Line([1.65, outlet_y, 0], [mini_track.get_left()[0], outlet_y, 0], color=TEXT, stroke_width=3.4)
        outlet.layout_ok = True
        self.play(Create(outlet), run_time=0.35)

        peps = [p_t1, p_g1, p_t2, p_g2, p_t3]
        start_xs = [1.32, 1.92, 1.58, 1.38, 1.88]
        self.play(
            *[p.animate.scale(0.60).move_to([sx, col.get_top()[1] - 0.22, 0]) for p, sx in zip(peps, start_xs)],
            FadeOut(pep_lbl),
            run_time=0.55,
        )

        # Group 1: p_t1 (fastest), Group 2: p_t2 + p_g1 (partial separation: 2 leave together), Group 3: p_g2, p_t3
        y_top_c = col.get_top()[1] - 0.22
        y_bot_c = outlet_y
        sep_lbl = T("partial separation", size=24, color=TEXT, weight=BOLD).move_to([3.1, -2.55, 0])
        self.play(
            p_t1.animate.move_to([1.65, y_bot_c, 0]),
            p_t2.animate.move_to([1.50, y_bot_c + 1.05, 0]),
            p_g1.animate.move_to([1.82, y_bot_c + 1.15, 0]),
            p_g2.animate.move_to([1.45, y_bot_c + 2.25, 0]),
            p_t3.animate.move_to([1.85, y_bot_c + 2.75, 0]),
            FadeIn(sep_lbl),
            run_time=1.35, rate_func=linear,
        )

        # Staggered groups visibly leave the outlet and enter the instrument box
        self.at("so fewer")
        self.play(
            p_t1.animate.move_to([4.55, outlet_y, 0]),
            p_t2.animate.move_to([1.65, outlet_y, 0]),
            p_g1.animate.move_to([1.95, outlet_y + 0.16, 0]),
            p_g2.animate.move_to([1.55, y_bot_c + 1.25, 0]),
            p_t3.animate.move_to([1.80, y_bot_c + 1.85, 0]),
            run_time=0.55, rate_func=linear,
        )
        self.play(
            FadeOut(p_t1),
            p_t2.animate.move_to([4.55, outlet_y - 0.08, 0]),
            p_g1.animate.move_to([4.75, outlet_y + 0.12, 0]),
            p_g2.animate.move_to([1.65, outlet_y, 0]),
            p_t3.animate.move_to([1.65, y_bot_c + 0.90, 0]),
            run_time=0.55, rate_func=linear,
        )
        self.play(
            FadeOut(p_t2), FadeOut(p_g1),
            p_g2.animate.move_to([4.50, outlet_y, 0]),
            p_t3.animate.move_to([2.90, outlet_y, 0]),
            run_time=0.45, rate_func=linear,
        )
        self.play(
            FadeOut(p_g2),
            p_t3.animate.move_to([4.60, outlet_y, 0]),
            run_time=0.35, rate_func=linear,
        )
        self.play(FadeOut(p_t3), run_time=0.15)

        self.finish()


# ==============================================================================
# S04: High school — Charged spray & time-of-flight tube
# ==============================================================================
class S04HsFlight(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tip = Polygon([-5.8, 0.28, 0], [-4.65, 0.0, 0], [-5.8, -0.28, 0],
                      stroke_color=TEXT, stroke_width=3.2, fill_color=TEXT, fill_opacity=0.22)
        spray_lbl = T("charged spray", size=26, color=TEXT, weight=BOLD).move_to([-4.95, 1.05, 0])

        x_plate1 = -2.35
        x_plate2 = -1.25
        x_det = 5.45
        y_top = 0.72
        y_bot = -0.82

        tube = RoundedRectangle(corner_radius=0.14, width=x_det - x_plate1 + 0.35, height=3.35,
                                stroke_color=TEXT, stroke_width=3.2, fill_color=TEXT, fill_opacity=0.07)
        tube.move_to([(x_plate1 + x_det) / 2, -0.05, 0])
        tube_lbl = T("time-of-flight tube", size=26, color=TEXT, weight=BOLD).next_to(tube, UP, buff=0.20).shift(RIGHT * 0.4)

        p1 = DashedLine([x_plate1, tube.get_bottom()[1] + 0.15, 0], [x_plate1, tube.get_top()[1] - 0.15, 0], color=TEXT, stroke_width=3.4)
        p2 = DashedLine([x_plate2, tube.get_bottom()[1] + 0.15, 0], [x_plate2, tube.get_top()[1] - 0.15, 0], color=TEXT, stroke_width=3.4)
        det = Line([x_det, tube.get_bottom()[1] + 0.18, 0], [x_det, tube.get_top()[1] - 0.18, 0], color=TEAL, stroke_width=6.0)
        det_lbl = T("detector", size=24, color=TEAL, weight=BOLD).next_to(tube, DOWN, buff=0.20).align_to(det, RIGHT)

        # Vacuum dots placed ONLY in empty space (clear of ion paths y=0.72/-0.82 AND clear of labels!)
        vac_coords = [
            (-0.6, 1.38), (0.8, 1.42), (2.7, 1.36), (4.3, 1.40),
            (0.4, -0.05), (2.2, -0.02), (3.8, -0.06),
            (3.1, -1.42), (4.6, -1.38),
        ]
        vac_dots = VGroup(*[
            Dot([vx, vy, 0], radius=0.05, color=GREY).set_opacity(0.65)
            for vx, vy in vac_coords
        ])
        vac_lbl = T("near vacuum", size=24, color=TEXT).move_to([1.6, -2.02, 0])
        schem = scope_tag("schematic", color=TEXT)

        # Short 'flight time' line under tube to stamp arrival order
        ft_x0, ft_x1, ft_y = -0.8, 3.6, -2.18
        ft_line = Line([ft_x0, ft_y, 0], [ft_x1, ft_y, 0], color=TEXT, stroke_width=2.8)
        ft_lbl = T("flight time", size=22, color=TEXT).next_to(ft_line, LEFT, buff=0.18)

        self.add(badge, tip, spray_lbl, tube, tube_lbl, p1, p2, det, det_lbl, vac_dots, schem)

        charged_lbl = T("charged peptides", size=26, color=GOLD, weight=BOLD).move_to([-4.6, -1.95, 0])
        ion_a = make_peptide_icon(TEAL, n_beads=3, charges=1).move_to([-2.95, y_top, 0])
        ion_b = make_peptide_icon(GREY, n_beads=5, charges=1).move_to([-2.95, y_bot, 0])

        for wave in range(3):
            drops = VGroup(*[
                Circle(radius=0.28, stroke_color=BLUE, stroke_width=2.4, fill_color=BLUE, fill_opacity=0.35).move_to([-4.45, dy, 0])
                for dy in (0.42, -0.05, -0.52)
            ])
            self.play(FadeIn(drops), run_time=0.30)
            self.play(
                drops[0].animate.move_to([-3.2, y_top, 0]).scale(0.18).set_opacity(0),
                drops[1].animate.move_to([-3.1, -0.05, 0]).scale(0.18).set_opacity(0),
                drops[2].animate.move_to([-3.2, y_bot, 0]).scale(0.18).set_opacity(0),
                run_time=0.95,
            )
            self.remove(drops)
            if wave == 0:
                self.play(FadeIn(ion_a), FadeIn(ion_b), FadeIn(charged_lbl), run_time=0.55)

        def px(t, a, v, t_lz):
            if t <= t_lz:
                return x_plate1 + 0.5 * a * t * t
            return x_plate2 + v * (t - t_lz)

        def make_push_arr(y, max_len, a, v, t_lz, tr):
            arr = Arrow([x_plate1 - 0.06, y, 0], [x_plate1 + max_len, y, 0],
                        buff=0, color=TEXT, stroke_width=5.5, max_tip_length_to_length_ratio=0.32)
            def upd(m):
                t = tr.get_value()
                if t <= 0.02 or t >= t_lz - 0.04:
                    m.set_opacity(0.0)
                    return
                x = px(t, a, v, t_lz)
                ex = min(x + max_len, x_plate2)
                if ex - x < 0.20:
                    m.set_opacity(0.0)
                    return
                m.set_opacity(1.0)
                m.put_start_and_end_on([x - 0.06, y, 0], [ex, y, 0])
            arr.add_updater(upd)
            return arr

        # Comparison 1: coast through near vacuum avoiding collisions
        self.at("they coast")
        self.play(
            ion_a.animate.move_to([x_plate1, y_top, 0]),
            ion_b.animate.move_to([x_plate1, y_bot, 0]),
            FadeIn(vac_lbl),
            run_time=0.55,
        )

        L_lz = x_plate2 - x_plate1
        tr1 = ValueTracker(0.0)
        va, vb = 2.9, 1.75
        ta_lz = 2.0 * L_lz / va
        aa = va / ta_lz
        ab = aa / (va / vb) ** 2
        tb_lz = np.sqrt(2.0 * L_lz / ab)

        half_a = ion_a.width / 2
        half_b = ion_b.width / 2
        ion_a.add_updater(lambda m: m.move_to([min(px(tr1.get_value(), aa, va, ta_lz), x_det - half_a - 0.03), y_top, 0]))
        ion_b.add_updater(lambda m: m.move_to([min(px(tr1.get_value(), ab, vb, tb_lz), x_det - half_b - 0.03), y_bot, 0]))
        pa = make_push_arr(y_top, 0.70, aa, va, ta_lz, tr1)
        pb = make_push_arr(y_bot, 0.70, ab, vb, tb_lz, tr1)
        self.add(pa, pb)
        self.play(tr1.animate.set_value(4.7), run_time=4.2, rate_func=linear)
        ion_a.clear_updaters()
        ion_b.clear_updaters()
        pa.clear_updaters()
        pb.clear_updaters()
        self.remove(pa, pb)

        # Comparison 2: More charge means a bigger push (equal mass, q=2 vs q=1)
        self.at("more charge")
        ion_q2 = make_peptide_icon(TEAL, n_beads=4, charges=2).move_to([x_plate1, y_top, 0])
        ion_q1 = make_peptide_icon(TEAL, n_beads=4, charges=1).move_to([x_plate1, y_bot, 0])
        lq2 = T("+2 charge", size=24, color=GOLD, weight=BOLD).move_to([0.9, y_top + 0.56, 0])
        lq1 = T("+1 charge", size=24, color=GOLD, weight=BOLD).move_to([0.9, y_bot - 0.58, 0])
        self.play(FadeOut(ion_a), FadeOut(ion_b), FadeIn(ion_q2), FadeIn(ion_q1), FadeIn(lq2), FadeIn(lq1), run_time=0.45)

        tr2 = ValueTracker(0.0)
        vq1 = 2.6
        vq2 = vq1 * np.sqrt(2.0)
        tq1_lz = 2.0 * L_lz / vq1
        aq1 = vq1 / tq1_lz
        aq2 = aq1 * 2.0
        tq2_lz = np.sqrt(2.0 * L_lz / aq2)
        hq2 = ion_q2.width / 2
        hq1 = ion_q1.width / 2

        ion_q2.add_updater(lambda m: m.move_to([min(px(tr2.get_value(), aq2, vq2, tq2_lz), x_det - hq2 - 0.03), y_top, 0]))
        ion_q1.add_updater(lambda m: m.move_to([min(px(tr2.get_value(), aq1, vq1, tq1_lz), x_det - hq1 - 0.03), y_bot, 0]))
        # Visibly longer push arrow for +2 charge!
        pq2 = make_push_arr(y_top, 1.08, aq2, vq2, tq2_lz, tr2)
        pq1 = make_push_arr(y_bot, 0.52, aq1, vq1, tq1_lz, tr2)
        self.add(pq2, pq1)
        self.play(tr2.animate.set_value(2.4), run_time=1.8, rate_func=linear)
        ion_q2.clear_updaters()
        ion_q1.clear_updaters()
        pq2.clear_updaters()
        pq1.clear_updaters()
        self.remove(pq2, pq1)

        # Comparison 3: less mass means faster flight (equal charge, lighter vs heavier)
        self.at("less mass")
        ion_m1 = make_peptide_icon(TEAL, n_beads=2, charges=1).move_to([x_plate1, y_top, 0])
        ion_m2 = make_peptide_icon(GREY, n_beads=5, charges=1).move_to([x_plate1, y_bot, 0])
        self.play(
            FadeOut(ion_q2), FadeOut(ion_q1), FadeOut(lq2), FadeOut(lq1),
            FadeIn(ion_m1), FadeIn(ion_m2),
            run_time=0.35,
        )
        tr3 = ValueTracker(0.0)
        vm1, vm2 = 4.2, 2.3
        tm1_lz = 2.0 * L_lz / vm1
        am1 = vm1 / tm1_lz
        am2 = am1 / (vm1 / vm2) ** 2
        tm2_lz = np.sqrt(2.0 * L_lz / am2)
        hm1 = ion_m1.width / 2
        hm2 = ion_m2.width / 2

        ion_m1.add_updater(lambda m: m.move_to([min(px(tr3.get_value(), am1, vm1, tm1_lz), x_det - hm1 - 0.03), y_top, 0]))
        ion_m2.add_updater(lambda m: m.move_to([min(px(tr3.get_value(), am2, vm2, tm2_lz), x_det - hm2 - 0.03), y_bot, 0]))
        pm1 = make_push_arr(y_top, 0.70, am1, vm1, tm1_lz, tr3)
        pm2 = make_push_arr(y_bot, 0.70, am2, vm2, tm2_lz, tr3)
        self.add(pm1, pm2)
        self.play(tr3.animate.set_value(2.6), run_time=2.0, rate_func=linear)
        ion_m1.clear_updaters()
        ion_m2.clear_updaters()
        pm1.clear_updaters()
        pm2.clear_updaters()
        self.remove(pm1, pm2)

        # Flight time ticks stamped in arrival order
        self.at("flight time")
        tk1 = Line([ft_x0 + 0.85, ft_y - 0.16, 0], [ft_x0 + 0.85, ft_y + 0.16, 0], color=TEAL, stroke_width=4.0)
        tk2 = Line([ft_x0 + 2.65, ft_y - 0.16, 0], [ft_x0 + 2.65, ft_y + 0.16, 0], color=GREY, stroke_width=4.0)
        self.play(FadeOut(vac_lbl), FadeIn(ft_line), FadeIn(ft_lbl), FadeIn(tk1), FadeIn(tk2), run_time=0.55)

        # Build equation term by term on "mass divided by charge" -> "mass to charge"
        self.at("mass divided")
        eq_m = T("mass", size=28, color=GOLD, weight=BOLD).move_to([-2.9, -2.95, 0])
        self.play(FadeIn(eq_m), run_time=0.35)
        self.at("divided by")
        eq_div = T(" ÷ charge", size=28, color=GOLD, weight=BOLD).next_to(eq_m, RIGHT, buff=0.12)
        self.play(FadeIn(eq_div), run_time=0.4)
        self.at("mass to charge")
        eq_res = T(" = mass-to-charge (m/z)", size=28, color=GOLD, weight=BOLD).next_to(eq_div, RIGHT, buff=0.12)
        self.play(FadeIn(eq_res), run_time=0.5)

        self.finish()


# ==============================================================================
# S05: High school — Detector ticks & spectrum (m/z proportional to t^2)
# ==============================================================================
class S05HsSpectrum(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        det = Line([5.35, 0.95, 0], [5.35, 2.15, 0], color=TEAL, stroke_width=6.0)
        det_lbl = T("detector", size=24, color=TEAL, weight=BOLD).next_to(det, DOWN, buff=0.14)

        tl_x0, tl_x1, tl_y = -2.6, 4.3, 1.95
        tl_line = Line([tl_x0, tl_y, 0], [tl_x1, tl_y, 0], color=TEXT, stroke_width=3.2)
        tl_lbl = T("flight time", size=26, color=TEXT, weight=BOLD).next_to(tl_line, UP, buff=0.24)
        tl_ticks = VGroup()

        P = Plot(
            box=(-4.8, 4.5, -2.35, 0.70),
            xr=(0, 100), yr=(0, 6),
            xticks=[],
            yticks=[(0, "0"), (3, "3"), (6, "6")],
            xlabel="mass-to-charge (m/z)",
            ylabel="detected signal",
            color=TEXT, size=22, label_size=24,
        )
        # Placed below the plot so tick-to-peak cue lines never cross text
        title_spec = T("spectrum (schematic)", size=26, color=TEXT, weight=BOLD).move_to([0.0, -3.18, 0])
        schem = scope_tag("schematic", color=TEXT)

        self.add(badge, det, det_lbl, tl_line, tl_lbl, P, title_spec, schem)

        events = [
            (0.45, False), (0.62, True), (0.82, False), (0.62, False),
            (0.45, False), (0.62, True), (0.91, False), (0.62, True),
            (0.82, False), (0.62, False), (0.91, False), (0.45, False),
        ]
        peak_heights = {}
        peak_lines = {}
        teal_mz = None
        teal_outline = None

        for tn, is_teal in events:
            mz = 100.0 * tn * tn
            key = round(mz, 1)
            tx = tl_x0 + tn * (tl_x1 - tl_x0)
            tick = Line([tx, tl_y - 0.16, 0], [tx, tl_y + 0.16, 0], color=TEXT, stroke_width=3.2)
            ion = make_peptide_icon(TEAL if is_teal else GREY, n_beads=3, charges=1).scale(0.8).move_to([4.5, 1.55, 0])
            tl_ticks.add(tick)
            cue = DashedLine([tx, tl_y - 0.18, 0], P.pt(mz, 0), color=TEAL if is_teal else TEXT, stroke_width=2.2)
            cue.layout_ok = True

            h_old = peak_heights.get(key, 0)
            h_new = min(5.5, h_old + 1.0)
            peak_heights[key] = h_new
            new_ln = Line(P.pt(mz, 0), P.pt(mz, h_new), color=TEXT, stroke_width=8.0)
            new_ln.set_cap_style(CapStyleType.ROUND)

            anims = [
                ion.animate.move_to([5.22, 1.55, 0]),
                FadeIn(tick),
                Create(cue),
            ]
            if key in peak_lines:
                anims.append(ReplacementTransform(peak_lines[key], new_ln))
            else:
                anims.append(Create(new_ln))
            peak_lines[key] = new_ln

            if is_teal and teal_mz is None:
                teal_mz = key
            # Update TEAL outline whenever the TEAL-tracked peak grows (including GREY hits!)
            if key == teal_mz:
                target_out = SurroundingRectangle(new_ln, color=TEAL, stroke_width=3.2, buff=0.1)
                target_out.layout_ok = True
                if teal_outline is None:
                    anims.append(FadeIn(target_out))
                else:
                    anims.append(ReplacementTransform(teal_outline, target_out))
                teal_outline = target_out

            self.play(*anims, run_time=0.45)
            # Clear cue promptly (~0.5 s total lifetime) before the next ion arrives
            self.play(FadeOut(cue), FadeOut(ion), run_time=0.15)

        self.finish()


# ==============================================================================
# S06: High school — Careers (small labeled object icons, no big cards)
# ==============================================================================
class S06HsCareers(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        P = Plot(
            box=(-4.8, 4.5, -2.35, 0.70),
            xr=(0, 100), yr=(0, 6),
            xticks=[],
            yticks=[(0, "0"), (3, "3"), (6, "6")],
            xlabel="mass-to-charge (m/z)",
            ylabel="detected signal",
            color=TEXT, size=22, label_size=24,
        )
        sticks = make_spectrum_sticks(P, [(20.25, 3.0), (38.44, 5.0), (67.24, 2.0), (82.81, 2.0)], color=TEXT, width=7.5)
        spec_full = VGroup(P, sticks)

        mini_spec = VGroup(
            Line([0, 0, 0], [1.9, 0, 0], color=TEXT, stroke_width=2.8),
            Line([0, 0, 0], [0, 1.25, 0], color=TEXT, stroke_width=2.8),
            Line([0.38, 0, 0], [0.38, 0.65, 0], color=TEXT, stroke_width=4.5),
            Line([0.74, 0, 0], [0.74, 1.12, 0], color=TEAL, stroke_width=4.5),
            Line([1.28, 0, 0], [1.28, 0.45, 0], color=TEXT, stroke_width=4.5),
            Line([1.58, 0, 0], [1.58, 0.48, 0], color=TEXT, stroke_width=4.5),
        ).move_to([-4.65, -0.55, 0])

        self.add(badge, spec_full)
        self.play(FadeOut(spec_full), FadeIn(mini_spec), run_time=0.4)

        def job_icon(label, icon, x_pos, y_pos=-0.35):
            icon.move_to([x_pos, y_pos + 0.35, 0])
            lbl = T(label, size=24, color=TEXT, weight=BOLD).next_to(icon, DOWN, buff=0.22)
            return VGroup(icon, lbl)

        # Evidence vial, food jar (wider cap/body), water bottle (taller narrow neck)
        v_for = make_vial_icon(liquid_color=BLUE, scale=0.68, badge_color=TEXT)

        food_body = RoundedRectangle(corner_radius=0.14, width=0.92, height=0.88,
                                     stroke_color=TEXT, stroke_width=2.8, fill_color=GOLD, fill_opacity=0.28)
        food_lid = RoundedRectangle(corner_radius=0.05, width=0.98, height=0.20,
                                    stroke_color=TEXT, stroke_width=2.6, fill_color=TEXT, fill_opacity=0.35)
        food_lid.next_to(food_body, UP, buff=-0.02)
        v_food = VGroup(food_body, food_lid)

        wb_body = RoundedRectangle(corner_radius=0.12, width=0.66, height=1.08,
                                   stroke_color=TEXT, stroke_width=2.8, fill_color=TEAL, fill_opacity=0.30)
        wb_neck = Rectangle(width=0.26, height=0.22, stroke_color=TEXT, stroke_width=2.6, fill_color=TEXT, fill_opacity=0.20)
        wb_neck.next_to(wb_body, UP, buff=-0.02)
        wb_cap = Rectangle(width=0.32, height=0.12, stroke_color=TEXT, stroke_width=2.4, fill_color=TEXT, fill_opacity=0.45)
        wb_cap.next_to(wb_neck, UP, buff=-0.01)
        v_env = VGroup(wb_body, wb_neck, wb_cap)

        j1 = job_icon("forensic:\ndrugs", v_for, -1.60)
        j2 = job_icon("food:\ncontaminants", v_food, 1.55)
        j3 = job_icon("environment:\npollutants", v_env, 4.70)

        self.at("forensic")
        self.play(FadeIn(j1, scale=0.85), run_time=0.32)
        self.play(j1.animate.scale(1.06), rate_func=there_and_back, run_time=0.20)

        self.at("food")
        self.play(FadeIn(j2, scale=0.85), run_time=0.32)
        self.play(j2.animate.scale(1.06), rate_func=there_and_back, run_time=0.20)

        self.at("environmental")
        self.play(FadeIn(j3, scale=0.85), run_time=0.32)
        self.play(j3.animate.scale(1.06), rate_func=there_and_back, run_time=0.20)

        # Hold all three at least 1 s past the last word, then leave together and enlarge spectrum
        self.wait(1.0)
        P2 = Plot(
            box=(-4.8, 4.5, -2.35, 0.70),
            xr=(0, 100), yr=(0, 6),
            xticks=[],
            yticks=[(0, "0"), (3, "3"), (6, "6")],
            xlabel="mass-to-charge (m/z)",
            ylabel="detected signal",
            color=TEXT, size=22, label_size=24,
        )
        sticks2 = make_spectrum_sticks(P2, [(20.25, 3.0), (38.44, 5.0), (67.24, 2.0), (82.81, 2.0)], color=TEXT, width=7.5)
        self.play(FadeOut(j1), FadeOut(j2), FadeOut(j3), FadeOut(mini_spec), FadeIn(VGroup(P2, sticks2)), run_time=0.55)
        self.finish()


# ==============================================================================
# S07: College — Tandem MS (2 stages + collision zone + fragment spectrum)
# ==============================================================================
class S07ColTandem(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        P = Plot(
            box=(-4.8, 4.5, -2.35, 0.70),
            xr=(0, 100), yr=(0, 6),
            xticks=[],
            yticks=[(0, "0"), (3, "3"), (6, "6")],
            xlabel="mass-to-charge (m/z)",
            ylabel="detected signal",
            color=TEXT, size=22, label_size=24,
        )
        sticks = make_spectrum_sticks(P, [(20.25, 3.0), (38.44, 5.0), (67.24, 2.0), (82.81, 2.0)], color=TEXT, width=7.5)
        spec_g = VGroup(P, sticks)
        self.add(badge, spec_g)

        self.at("one peak can")
        hop_badge(self, badge, 2, run_time=0.6)

        # Two same-mass peptides (one TEAL, one GREY — same bead set rearranged)
        inset_box = RoundedRectangle(corner_radius=0.16, width=4.8, height=1.85, stroke_color=TEXT, stroke_width=2.8,
                                     fill_color=TEXT, fill_opacity=0.07).move_to([1.2, 2.15, 0])
        seq1 = make_bead_chain([TEAL, GOLD, BLUE, GREY], radius=0.13, spacing=0.29, filled=True)
        seq2 = make_bead_chain([GREY, BLUE, TEAL, GOLD], radius=0.13, spacing=0.29, filled=True)
        b1 = make_charge_badge("+", GOLD, radius=0.11, font_size=18).next_to(seq1, RIGHT, buff=0.1)
        b2 = make_charge_badge("+", GOLD, radius=0.11, font_size=18).next_to(seq2, RIGHT, buff=0.1)
        r1 = VGroup(seq1, b1).move_to([0.55, 2.48, 0])
        r2 = VGroup(seq2, b2).move_to([0.55, 1.84, 0])
        same_lbl = T("same mass", size=24, color=TEXT, weight=BOLD).move_to([2.55, 2.16, 0])
        inset = VGroup(inset_box, r1, r2, same_lbl)
        self.play(FadeIn(inset), run_time=0.55)

        # Slide both peptides down into the same peak!
        peak_pt = P.pt(38.44, 2.6)
        r1_c = r1.copy()
        r2_c = r2.copy()
        self.play(
            r1_c.animate.scale(0.82).move_to(peak_pt + UP * 0.28),
            r2_c.animate.scale(0.82).move_to(peak_pt + DOWN * 0.28),
            run_time=1.3,
        )

        self.at("selects")
        sel_bracket = Rectangle(width=0.72, height=3.05, stroke_color=GOLD, stroke_width=3.6,
                                fill_color=GOLD, fill_opacity=0.14).move_to(P.pt(38.44, 2.9))
        self.play(Create(sel_bracket), run_time=0.55)

        # Bench positioned lower so 'first stage' is completely clear of the College badge!
        box_y = 0.56
        s1_box = RoundedRectangle(corner_radius=0.16, width=2.55, height=1.64, stroke_color=TEXT, stroke_width=3.0,
                                  fill_color=TEXT, fill_opacity=0.08).move_to([-4.2, box_y, 0])
        cz_box = RoundedRectangle(corner_radius=0.16, width=3.15, height=1.64, stroke_color=TEXT, stroke_width=3.0,
                                  fill_color=TEXT, fill_opacity=0.08).move_to([-0.95, box_y, 0])
        s2_box = RoundedRectangle(corner_radius=0.16, width=2.85, height=1.64, stroke_color=TEXT, stroke_width=3.0,
                                  fill_color=TEXT, fill_opacity=0.08).move_to([2.45, box_y, 0])

        l1 = T("first stage", size=24, color=TEXT, weight=BOLD).next_to(s1_box, UP, buff=0.14)
        lc = T("collision zone", size=24, color=TEXT, weight=BOLD).next_to(cz_box, UP, buff=0.14)
        l2 = T("second stage", size=24, color=TEXT, weight=BOLD).next_to(s2_box, UP, buff=0.14)

        # 4 distinct 4-bead parent ions (2 GREY, 2 TEAL) — one for each fragment peak!
        # Arranged in a tidy 2×2 grid inside collision zone so every break is unmistakable.
        frag_specs = [
            (120, 1.0, GREY, 1),
            (204, 1.0, TEAL, 2),
            (275, 1.0, TEAL, 3),
            (340, 1.0, GREY, 3),
        ]

        # Rebuild Pf with unit-step scale (0..1.5, tick at 1) so 1 arriving ion = 1 peak of height 1
        Pf = Plot(
            box=(-1.2, 5.55, -2.80, -0.96),
            xr=(0, 400), yr=(0, 1.45),
            xticks=[100, 200, 300],
            yticks=[(0, "0"), (1, "1")],
            xlabel="m/z",
            ylabel="signal",
            color=TEXT, size=22, label_size=22,
        )
        f_title = T("fragment spectrum (schematic)", size=24, color=TEXT, weight=BOLD).move_to([2.2, -0.60, 0])
        bench = VGroup(s1_box, cz_box, s2_box, l1, lc, l2, Pf, f_title)
        self.play(FadeOut(spec_g), FadeOut(inset), FadeOut(sel_bracket), FadeOut(r1_c), FadeOut(r2_c), FadeIn(bench), run_time=0.6)

        # Enter first stage with 4 separate 4-bead parent ions (each carrying one GOLD '+')
        parent_slots = [
            [-1.72, box_y + 0.36, 0],  # 0: GREY -> 1-bead GREY+ & 3-bead neutral
            [-0.28, box_y + 0.36, 0],  # 1: TEAL -> 2-bead TEAL+ & 2-bead neutral
            [-1.72, box_y - 0.32, 0],  # 2: TEAL -> 3-bead TEAL+ & 1-bead neutral
            [-0.28, box_y - 0.32, 0],  # 3: GREY -> 3-bead GREY+ & 1-bead neutral
        ]
        stage1_slots = [
            [-4.68, box_y + 0.36, 0],
            [-3.68, box_y + 0.36, 0],
            [-4.68, box_y - 0.32, 0],
            [-3.68, box_y - 0.32, 0],
        ]
        parents = []
        for i, (xmz, ht, col, nb) in enumerate(frag_specs):
            p = make_peptide_icon(col, n_beads=4, charges=1, radius=0.075, spacing=0.16).move_to(stage1_slots[i])
            parents.append(p)
        self.play(*[FadeIn(p) for p in parents], run_time=0.35)
        self.play(*[p.animate.move_to(parent_slots[i]) for i, p in enumerate(parents)], run_time=1.05)

        # Gas collisions break each parent individually: parent vanishes and becomes
        # (a) its charged fragment (keeps GOLD '+') + (b) its uncharged hollow outline piece
        # which drifts DOWN out of the beam path toward the uncharged drop zone.
        self.at("gas collisions")
        gas_dots = VGroup(*[
            Dot([gx, gy, 0], radius=0.055, color=GREY)
            for gx, gy in [(-2.15, box_y + 0.62), (-0.75, box_y + 0.62), (-2.15, box_y - 0.62), (-0.75, box_y - 0.62)]
        ])
        self.play(FadeIn(gas_dots), run_time=0.20)

        def make_neutral_outline(n_beads):
            return make_bead_chain([TEXT] * n_beads, radius=0.075, spacing=0.16, filled=False, stroke_width=2.4)

        uncharged_lbl = T("uncharged (no signal)", size=22, color=TEXT).move_to([-4.05, -2.05, 0])
        neutral_targets = [
            [-4.75, -1.05, 0],
            [-3.70, -1.05, 0],
            [-4.75, -1.52, 0],
            [-3.70, -1.52, 0],
        ]
        # Park all 4 charged fragments in a tidy 2×2 grid inside the right side of collision zone
        # so every fragment and its '+' badge are completely clear of each other.
        exit_slots = [
            [-0.45, box_y + 0.36, 0],
            [0.20, box_y + 0.36, 0],
            [-0.45, box_y - 0.32, 0],
            [0.20, box_y - 0.32, 0],
        ]
        charged_frags = []
        neutral_frags = []

        for i, (xmz, ht, col, nb) in enumerate(frag_specs):
            parent = parents[i]
            pos = parent.get_center()
            gd = gas_dots[i]
            self.play(gd.animate.move_to(pos), run_time=0.18)

            # Parent is replaced AT the collision point by its charged piece + neutral outline piece
            ch_piece = make_peptide_icon(col, n_beads=nb, charges=1, radius=0.075, spacing=0.16).move_to(pos + RIGHT * 0.08)
            un_piece = make_neutral_outline(max(1, 4 - nb)).move_to(pos + DOWN * 0.18 + LEFT * 0.08)
            self.remove(parent)
            self.add(ch_piece, un_piece)
            anims = [
                ch_piece.animate.move_to(exit_slots[i]),
                un_piece.animate.move_to(neutral_targets[i]),
            ]
            if i == 0:
                anims.append(FadeIn(uncharged_lbl))
            self.play(*anims, run_time=0.42)
            charged_frags.append(ch_piece)
            neutral_frags.append(un_piece)

        self.remove(gas_dots)

        # On "the second", ALL 4 charged fragments pass through second stage ONE AT A TIME,
        # each raising its own single-hit peak (height 1) strictly as it moves across s2_box.
        frag_lines = {}
        self.at("the second")
        for i, (xmz, ht, col, nb) in enumerate(frag_specs):
            ch_piece = charged_frags[i]
            ln = Line(Pf.pt(xmz, 0), Pf.pt(xmz, ht), color=TEXT, stroke_width=7.5)
            ln.set_cap_style(CapStyleType.ROUND)
            frag_lines[xmz] = ln
            # Move this fragment across second stage (right edge 2.45 + 1.425 = 3.875)
            self.play(
                ch_piece.animate.move_to([3.20, box_y, 0]),
                Create(ln),
                run_time=0.65,
            )
            self.remove(ch_piece)

        self.at("clue")
        o1 = SurroundingRectangle(frag_lines[204], color=ORANGE_COL, stroke_width=3.8, buff=0.09)
        o2 = SurroundingRectangle(frag_lines[275], color=ORANGE_COL, stroke_width=3.8, buff=0.09)
        o1.layout_ok = True
        o2.layout_ok = True
        self.play(
            frag_lines[204].animate.set_color(ORANGE_COL),
            frag_lines[275].animate.set_color(ORANGE_COL),
            Create(o1), Create(o2),
            run_time=0.65,
        )
        self.finish()


# ==============================================================================
# Helper for S08 / S09 / S10 shared fragment gap panel
# (Plot shifted right & down enough that y-axis label stays clear of College badge!)
# ==============================================================================
def build_predict_panel(include_question=False, resolved=False):
    P = Plot(
        box=(-3.55, 5.25, -0.75, 1.55),
        xr=(160, 320), yr=(0, 4.0),
        xticks=[204, 275],
        yticks=[(0, "0"), (2, "2"), (4, "4")],
        xlabel="m/z",
        ylabel="detected signal",
        color=TEXT, size=24, label_size=24,
    )
    panel_title = T("Selected fragment peaks (schematic)", size=28, color=TEXT, weight=BOLD).move_to([1.0, 2.45, 0])

    pk204 = Line(P.pt(204, 0), P.pt(204, 2.85), color=ORANGE_COL, stroke_width=8.5)
    pk275 = Line(P.pt(275, 0), P.pt(275, 2.65), color=ORANGE_COL, stroke_width=8.5)
    pk204.set_cap_style(CapStyleType.ROUND)
    pk275.set_cap_style(CapStyleType.ROUND)

    frag_low_beads = make_bead_chain([ORANGE_COL, ORANGE_COL], radius=0.14, spacing=0.32, filled=False, stroke_width=3.2)
    frag_low_badge = make_charge_badge("+1", GOLD, radius=0.16, font_size=20)
    frag_low = VGroup(frag_low_beads, frag_low_badge.next_to(frag_low_beads, RIGHT, buff=0.08))
    frag_low.move_to([P.pt(204, 0)[0], P.pt(204, 3.25)[1] + 0.14, 0])

    frag_hi_beads = VGroup(
        Circle(radius=0.14, stroke_color=ORANGE_COL, stroke_width=3.2, fill_opacity=0.0),
        Circle(radius=0.14, stroke_color=ORANGE_COL, stroke_width=3.2, fill_opacity=0.0).shift(RIGHT * 0.32),
        Circle(radius=0.14, stroke_color=ORANGE_COL, stroke_width=3.6, fill_color=ORANGE_COL,
               fill_opacity=(0.88 if resolved else 0.0)).shift(RIGHT * 0.64),
    ).move_to(ORIGIN)
    frag_hi_badge = make_charge_badge("+1", GOLD, radius=0.16, font_size=20)
    frag_hi = VGroup(frag_hi_beads, frag_hi_badge.next_to(frag_hi_beads, RIGHT, buff=0.08))
    frag_hi.move_to([P.pt(275, 0)[0], P.pt(275, 3.25)[1] + 0.14, 0])

    x204 = P.pt(204, 0)[0]
    x275 = P.pt(275, 0)[0]
    y_br = P.pt(204, 1.55)[1]
    br = VGroup(
        Line([x204, y_br - 0.12, 0], [x204, y_br, 0], color=TEXT, stroke_width=3.0),
        Line([x204, y_br, 0], [x275, y_br, 0], color=TEXT, stroke_width=3.0),
        Line([x275, y_br, 0], [x275, y_br - 0.12, 0], color=TEXT, stroke_width=3.0),
    )

    unit_px = (P.x1 - P.x0) / (P.xr[1] - P.xr[0])
    w_gly = 57.0 * unit_px
    w_ala = 71.0 * unit_px

    bar_gly = Rectangle(width=w_gly, height=0.38, stroke_color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.0)
    bar_gly.move_to([x204 + w_gly / 2, -2.05, 0])
    lbl_gly = T("glycine: 57", size=24, color=TEXT).next_to(bar_gly, LEFT, buff=0.24)

    bar_ala = Rectangle(width=w_ala, height=0.38, stroke_color=ORANGE_COL if resolved else TEXT, stroke_width=2.8,
                        fill_color=ORANGE_COL if resolved else TEXT, fill_opacity=0.45 if resolved else 0.0)
    if resolved:
        bar_ala.move_to([(x204 + x275) / 2, y_br + 0.28, 0])
    else:
        bar_ala.move_to([x204 + w_ala / 2, -2.65, 0])
    lbl_ala = T("alanine: 71", size=24, color=ORANGE_COL if resolved else TEXT).next_to(bar_ala, LEFT, buff=0.24)

    g = VGroup(P, panel_title, pk204, pk275, frag_low, frag_hi, br, bar_gly, lbl_gly, bar_ala, lbl_ala)
    g.P = P
    g.pk204 = pk204
    g.pk275 = pk275
    g.frag_low = frag_low
    g.frag_hi = frag_hi
    g.frag_low_badge = frag_low_badge
    g.frag_hi_badge = frag_hi_badge
    g.frag_hi_beads = frag_hi_beads
    g.br = br
    g.bar_gly = bar_gly
    g.lbl_gly = lbl_gly
    g.bar_ala = bar_ala
    g.lbl_ala = lbl_ala
    g.unit_px = unit_px
    g.x204 = x204
    g.x275 = x275
    g.y_br = y_br
    if include_question:
        q = T("Which amino acid fits?", size=30, color=GOLD, weight=BOLD).move_to([1.0, 3.05, 0])
        g.q = q
        g.add(q)
    return g


# ==============================================================================
# S08: College — Predict gap (hollow ORANGE beads & outlined bars matching S09)
# ==============================================================================
class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        panel = build_predict_panel(include_question=False, resolved=False)
        self.add(badge, panel.P, panel[1])  # plot + title

        self.at("fragments")
        self.play(
            Create(panel.pk204), Create(panel.pk275),
            FadeIn(panel.frag_low[0]), FadeIn(panel.frag_hi[0]),
            run_time=1.0,
        )

        self.at("one amino acid")
        self.play(panel.frag_hi_beads[2].animate.scale(1.38), rate_func=there_and_back, run_time=0.8)

        self.at("plus one")
        self.play(FadeIn(panel.frag_low_badge), FadeIn(panel.frag_hi_badge), run_time=0.75)

        self.at("gap")
        self.play(Create(panel.br), run_time=0.85)

        self.at("204")
        self.play(panel.pk204.animate.set_stroke(width=14), rate_func=there_and_back, run_time=0.7)
        self.at("275")
        self.play(panel.pk275.animate.set_stroke(width=14), rate_func=there_and_back, run_time=0.7)

        self.at("glycine")
        self.play(GrowFromEdge(panel.bar_gly, LEFT), FadeIn(panel.lbl_gly), run_time=0.8)
        self.at("alanine")
        self.play(GrowFromEdge(panel.bar_ala, LEFT), FadeIn(panel.lbl_ala), run_time=0.8)

        self.at("which fits")
        q = T("Which amino acid fits?", size=30, color=GOLD, weight=BOLD).move_to([1.0, 3.05, 0])
        self.play(FadeIn(q), run_time=0.55)
        self.finish()


# ==============================================================================
# S09: Predict Pause (silent 4.5 s)
# ==============================================================================
class S09Pause(NarratedScene):
    def construct(self):
        badge = level_badge(2)
        panel = build_predict_panel(include_question=True, resolved=False)
        self.add(badge, panel)

        bar_bg = Line([-5.2, -3.28, 0], [5.2, -3.28, 0], color=GREY, stroke_width=7).set_opacity(0.35)
        bar_fg = Line([-5.2, -3.28, 0], [5.2, -3.28, 0], color=GOLD, stroke_width=7)
        pr = ValueTracker(1.0)
        bar_fg.add_updater(lambda m: m.put_start_and_end_on([-5.2, -3.28, 0], [-5.2 + 10.4 * max(0.001, pr.get_value()), -3.28, 0]))
        self.add(bar_bg, bar_fg)
        self.play(pr.animate.set_value(0.0), run_time=4.5, rate_func=linear)
        self.finish()


# ==============================================================================
# S10: College — Answer (alanine 71; leucine = isoleucine)
# ==============================================================================
class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        panel = build_predict_panel(include_question=False, resolved=False)
        self.add(badge, panel)

        self.at("alanine")
        # Route bars cleanly inside the plot area (never crossing 'm/z' x-axis label)
        # Keep 'alanine: 71' riding with the ORANGE bar!
        ala_target_pos = np.array([(panel.x204 + panel.x275) / 2, panel.y_br + 0.25, 0])
        gly_target_pos = np.array([panel.x204 + 57.0 * panel.unit_px / 2, panel.y_br - 0.36, 0])
        ala_extra_lbl = T("alanine", size=24, color=ORANGE_COL, weight=BOLD).move_to([panel.P.pt(275, 3.2)[0] + 0.45, 1.88, 0])
        self.play(
            panel.bar_ala.animate.move_to(ala_target_pos).set_stroke(ORANGE_COL).set_fill(ORANGE_COL, opacity=0.52),
            panel.lbl_ala.animate.next_to(ala_target_pos + LEFT * (panel.bar_ala.width / 2), LEFT, buff=0.22).set_color(ORANGE_COL),
            panel.bar_gly.animate.move_to(gly_target_pos),
            panel.lbl_gly.animate.next_to(gly_target_pos + LEFT * (panel.bar_gly.width / 2), LEFT, buff=0.22),
            panel.frag_hi_beads[2].animate.set_fill(ORANGE_COL, opacity=0.88),
            FadeIn(ala_extra_lbl),
            run_time=0.95,
        )

        # Build '275 − 204 = 71' with even spacing, one term per spoken number
        t275 = M("275", size=34, color=TEXT)
        t_minus = M("−", size=34, color=TEXT)
        t204 = M("204", size=34, color=TEXT)
        t_eq = M("=", size=34, color=TEXT)
        t71 = M("71", size=34, color=ORANGE_COL)
        eq_grp = VGroup(t275, t_minus, t204, t_eq, t71).arrange(RIGHT, buff=0.22).move_to([0.9, -2.05, 0])

        self.at("275")
        self.play(FadeIn(t275), run_time=0.35)
        self.at("minus")
        self.play(FadeIn(t_minus), run_time=0.25)
        self.at("204")
        self.play(FadeIn(t204), run_time=0.35)
        self.at("equals")
        self.play(FadeIn(t_eq), run_time=0.25)
        self.at("71")
        self.play(FadeIn(t71), run_time=0.35)

        self.at("leucine")
        w_leu = 4.65
        b_leu = Rectangle(width=w_leu, height=0.34, stroke_color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.28).move_to([-2.95, -3.10, 0])
        b_ile = Rectangle(width=w_leu, height=0.34, stroke_color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.28).move_to([2.95, -3.10, 0])
        l_leu = T("leucine", size=24, color=TEXT).next_to(b_leu, UP, buff=0.06)
        l_ile = T("isoleucine", size=24, color=TEXT).next_to(b_ile, UP, buff=0.06)
        eq_s = M("=", size=34, color=TEXT).move_to([0.0, -3.10, 0])
        self.play(FadeOut(panel.bar_gly), FadeOut(panel.lbl_gly), FadeIn(l_leu), FadeIn(l_ile), run_time=0.35)
        self.at("add equal")
        self.play(GrowFromEdge(b_leu, LEFT), GrowFromEdge(b_ile, LEFT), run_time=0.95)
        self.play(FadeIn(eq_s), run_time=0.35)
        self.finish()


# ==============================================================================
# S11: Graduate — Database matching (at most 3 spectrum tracks)
# ==============================================================================
class S11GradMatch(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        schem = scope_tag("schematic", color=TEXT)
        self.add(badge, schem)

        def make_track(y, label, color, peaks, x0=-1.9, x1=4.8):
            P = Plot(box=(x0, x1, y - 0.52, y + 0.52), xr=(0, 400), yr=(0, 1.2),
                     xticks=[], yticks=[], color=TEXT, stroke=2.8)
            st = make_spectrum_sticks(P, peaks, color=color, width=7.5)
            lbl = T(label, size=24, color=color, weight=BOLD).move_to([x0 - 1.15, y, 0])
            return VGroup(P, st, lbl), P, st

        p1_peaks = [(85, 0.85), (145, 1.05), (204, 0.95), (275, 0.9)]
        p2_peaks = [(110, 0.9), (175, 1.1), (255, 0.75), (330, 0.95)]
        p2_nomatch = [(65, 0.7), (220, 0.85), (365, 0.8)]

        self.at("computers predict fragment")
        hop_badge(self, badge, 3, run_time=0.6)

        t_meas1, Pm1, st_m1 = make_track(1.35, "measured", ORANGE_COL, p1_peaks)
        t_refA1, PA1, st_A1 = make_track(-0.20, "reference A", TEXT, p1_peaks)
        t_refB1, PB1, st_B1 = make_track(-1.75, "reference B", TEXT, p1_peaks)

        # Known sequence bead strips beside reference A and B + arrows to each track
        strip_A = make_bead_chain([TEAL, GOLD, BLUE, GREY], radius=0.09, spacing=0.21, filled=False, stroke_width=2.6).move_to([-5.35, -0.20, 0])
        strip_B = make_bead_chain([BLUE, TEAL, GREY, GOLD], radius=0.09, spacing=0.21, filled=False, stroke_width=2.6).move_to([-5.35, -1.75, 0])
        arr_A = Arrow(strip_A.get_right() + RIGHT * 0.06, [t_refA1[2].get_left()[0] - 0.12, -0.20, 0], buff=0, color=TEXT, stroke_width=2.6, max_tip_length_to_length_ratio=0.35)
        arr_B = Arrow(strip_B.get_right() + RIGHT * 0.06, [t_refB1[2].get_left()[0] - 0.12, -1.75, 0], buff=0, color=TEXT, stroke_width=2.6, max_tip_length_to_length_ratio=0.35)
        known_lbl = T("known sequence", size=22, color=TEXT).move_to([-5.25, 0.55, 0])

        self.play(
            FadeIn(t_meas1), FadeIn(PA1), FadeIn(t_refA1[2]), FadeIn(PB1), FadeIn(t_refB1[2]),
            FadeIn(known_lbl), FadeIn(strip_A), FadeIn(strip_B), Create(arr_A), Create(arr_B),
            run_time=0.55,
        )
        # Predicted peaks draw in one by one
        self.play(
            LaggedStart(*[Create(s) for s in st_A1], lag_ratio=0.20),
            LaggedStart(*[Create(s) for s in st_B1], lag_ratio=0.20),
            run_time=1.8,
        )

        # Dashed vertical guides drop from each measured peak through A and B, lighting matches
        self.at("compare")
        guides = VGroup()
        for idx, (mz, _) in enumerate(p1_peaks):
            gx = Pm1.pt(mz, 0)[0]
            gline = DashedLine([gx, Pm1.y0, 0], [gx, PB1.y0, 0], color=GOLD, stroke_width=2.4)
            gline.layout_ok = True
            guides.add(gline)
            self.play(
                Create(gline),
                st_A1[idx].animate.set_color(TEAL),
                st_B1[idx].animate.set_color(TEAL),
                run_time=0.45,
            )

        # Compact two-row comparison: peptide 1 (matches A and B) & peptide 2 (matches A only)
        self.at("several peptides")
        self.play(
            FadeOut(t_meas1), FadeOut(t_refA1), FadeOut(t_refB1), FadeOut(guides),
            FadeOut(strip_A), FadeOut(strip_B), FadeOut(arr_A), FadeOut(arr_B), FadeOut(known_lbl),
            run_time=0.35,
        )

        # Column headers
        hdr_A = T("ref A", size=24, color=TEXT, weight=BOLD).move_to([-0.2, 1.85, 0])
        hdr_B = T("ref B", size=24, color=TEXT, weight=BOLD).move_to([3.3, 1.85, 0])

        # Row 1: peptide 1 matches A and B
        row1_lbl = T("peptide 1", size=24, color=ORANGE_COL, weight=BOLD).move_to([-3.6, 0.72, 0])
        box_1A = RoundedRectangle(corner_radius=0.12, width=2.8, height=0.88, stroke_color=TEAL, stroke_width=3.0,
                                  fill_color=TEAL, fill_opacity=0.14).move_to([-0.2, 0.72, 0])
        t_1A = T("match", size=24, color=TEAL, weight=BOLD).move_to(box_1A)
        box_1B = RoundedRectangle(corner_radius=0.12, width=2.8, height=0.88, stroke_color=TEAL, stroke_width=3.0,
                                  fill_color=TEAL, fill_opacity=0.14).move_to([3.3, 0.72, 0])
        t_1B = T("match", size=24, color=TEAL, weight=BOLD).move_to(box_1B)
        row1_g = VGroup(row1_lbl, box_1A, t_1A, box_1B, t_1B)

        # Row 2: peptide 2 matches A only; 'no match' sits ON B's own row
        row2_lbl = T("peptide 2", size=24, color=ORANGE_COL, weight=BOLD).move_to([-3.6, -0.58, 0])
        box_2A = RoundedRectangle(corner_radius=0.12, width=2.8, height=0.88, stroke_color=TEAL, stroke_width=3.0,
                                  fill_color=TEAL, fill_opacity=0.14).move_to([-0.2, -0.58, 0])
        t_2A = T("match", size=24, color=TEAL, weight=BOLD).move_to(box_2A)
        box_2B = RoundedRectangle(corner_radius=0.12, width=2.8, height=0.88, stroke_color=GREY, stroke_width=2.6,
                                  fill_color=GREY, fill_opacity=0.08).move_to([3.3, -0.58, 0])
        t_2B = T("no match", size=24, color=GREY).move_to(box_2B)
        row2_g = VGroup(row2_lbl, box_2A, t_2A, box_2B, t_2B)

        cnt_A = T("count: 2", size=26, color=TEAL, weight=BOLD).move_to([-0.2, -1.62, 0])
        cnt_B = T("count: 1", size=26, color=GREY, weight=BOLD).move_to([3.3, -1.62, 0])

        self.play(FadeIn(hdr_A), FadeIn(hdr_B), FadeIn(row1_g), FadeIn(row2_g), FadeIn(cnt_A), FadeIn(cnt_B), run_time=0.65)

        self.at("strengthen")
        stronger = T("stronger match", size=26, color=TEAL, weight=BOLD).next_to(cnt_A, DOWN, buff=0.22)
        self.play(FadeIn(stronger), box_1A.animate.set_stroke(width=5.0), box_2A.animate.set_stroke(width=5.0), run_time=0.55)

        self.at("shared peptides")
        both_lbl = T("shared peptide: both candidates", size=26, color=GOLD, weight=BOLD).move_to([1.55, -0.35, 0])
        self.play(
            FadeOut(stronger),
            FadeOut(row2_g),
            FadeOut(cnt_A),
            FadeOut(cnt_B),
            run_time=0.30,
        )
        self.play(
            box_1A.animate.set_stroke(GOLD, width=5.0),
            box_1B.animate.set_stroke(GOLD, width=5.0),
            row1_lbl.animate.scale(1.12),
            FadeIn(both_lbl),
            run_time=0.55,
        )
        self.play(row1_lbl.animate.scale(1 / 1.12), run_time=0.35)
        self.finish()


# ==============================================================================
# S12: Graduate — Blank control, contamination, detection limit
# ==============================================================================
class S12GradBlank(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        schem = scope_tag("schematic", color=TEXT)
        self.add(badge, schem)

        def make_track(y, label, color, peaks):
            P = Plot(box=(-2.1, 5.4, y - 0.62, y + 0.62), xr=(0, 400), yr=(0, 1.2),
                     xticks=[], yticks=[], color=TEXT, stroke=2.8)
            st = make_spectrum_sticks(P, peaks, color=color, width=7.5)
            lbl = T(label, size=24, color=color, weight=BOLD).move_to([-3.95, y, 0])
            return VGroup(P, st, lbl), P

        sample_peaks = [(85, 0.85), (145, 1.05), (204, 0.95), (275, 0.9)]
        t_samp, Ps = make_track(1.45, "sample", ORANGE_COL, sample_peaks)
        blank_vial = make_vial_icon(liquid_color=GREEN, scale=0.62, badge_color=GREEN).move_to([-5.75, -1.05, 0])
        blank_lbl = T("blank", size=24, color=GREEN, weight=BOLD).next_to(blank_vial, DOWN, buff=0.14)
        t_blank, Pb = make_track(-1.05, "expected blank", GREEN, [(42, 0.25), (242, 0.20), (362, 0.22)])

        self.play(FadeIn(t_samp), FadeIn(blank_vial), FadeIn(blank_lbl), run_time=0.55)

        # Small icons of the same steps seen earlier (enzyme, column, spray, instrument)
        def make_step_icons():
            y_ic = -2.28
            enz_ic = VGroup(
                Arc(radius=0.22, start_angle=0.55, angle=TAU - 1.1, stroke_color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.14),
                Line(ORIGIN, [0.20 * np.cos(0.55), 0.20 * np.sin(0.55), 0], color=TEXT, stroke_width=2.4),
                Line(ORIGIN, [0.20 * np.cos(-0.55), 0.20 * np.sin(-0.55), 0], color=TEXT, stroke_width=2.4),
            ).move_to([-3.3, y_ic, 0])
            col_ic = RoundedRectangle(corner_radius=0.06, width=0.30, height=0.58, stroke_color=TEXT, stroke_width=2.8, fill_color=BLUE, fill_opacity=0.18).move_to([-1.1, y_ic, 0])
            spr_ic = Polygon([-0.26, 0.16, 0], [0.26, 0, 0], [-0.26, -0.16, 0], stroke_color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.18).move_to([1.1, y_ic, 0])
            ins_ic = RoundedRectangle(corner_radius=0.08, width=0.72, height=0.48, stroke_color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.14).move_to([3.3, y_ic, 0])
            icons = [enz_ic, col_ic, spr_ic, ins_ic]
            labels = VGroup(
                T("enzyme", size=22, color=TEXT).next_to(enz_ic, DOWN, buff=0.14),
                T("column", size=22, color=TEXT).next_to(col_ic, DOWN, buff=0.14),
                T("spray", size=22, color=TEXT).next_to(spr_ic, DOWN, buff=0.14),
                T("instrument", size=22, color=TEXT).next_to(ins_ic, DOWN, buff=0.14),
            )
            return VGroup(*icons), icons, labels

        ic_grp, ic_list, ic_lbls = make_step_icons()
        travel_vial = make_vial_icon(liquid_color=GREEN, scale=0.38, badge_color=GREEN).move_to([-4.35, -2.28, 0])
        self.play(FadeIn(ic_grp), FadeIn(ic_lbls), FadeIn(travel_vial), run_time=0.4)
        for ic in ic_list:
            self.play(
                travel_vial.animate.move_to(ic.get_center() + UP * 0.48),
                ic.animate.set_stroke(GREEN, width=4.0),
                run_time=0.58,
            )
        self.play(FadeOut(ic_grp), FadeOut(ic_lbls), FadeOut(travel_vial), run_time=0.3)

        self.at("should lack")
        self.play(FadeIn(t_blank), run_time=0.6)

        self.at("matching peaks")
        cont_vial = make_vial_icon(liquid_color=RED, scale=0.62, badge_color=RED).move_to([-5.75, -1.05, 0])
        cont_v_lbl = T("reagent", size=24, color=RED, weight=BOLD).next_to(cont_vial, DOWN, buff=0.14)
        cont_track_lbl = T("blank\n(contaminated)", size=22, color=RED, weight=BOLD, line_spacing=0.85).move_to([-3.95, -1.05, 0])
        cont_peaks = make_spectrum_sticks(Pb, sample_peaks, color=RED, width=7.5)
        self.play(
            FadeOut(blank_vial), FadeOut(blank_lbl), FadeOut(t_blank[2]),
            run_time=0.22,
        )
        self.play(
            FadeIn(cont_vial), FadeIn(cont_v_lbl), FadeIn(cont_track_lbl),
            Create(cont_peaks),
            run_time=0.55,
        )

        # Clear the blank comparison COMPLETELY before drawing the detection-limit plot!
        self.at("clean run")
        self.play(
            FadeOut(t_blank[0]), FadeOut(t_blank[1]), FadeOut(cont_track_lbl),
            FadeOut(cont_peaks), FadeOut(cont_vial), FadeOut(cont_v_lbl), FadeOut(t_samp),
            run_time=0.35,
        )

        Pd = Plot(box=(-3.6, 5.1, -1.75, 1.35), xr=(0, 400), yr=(0, 1.2),
                  xticks=[100, 200, 300], yticks=[(0, "0"), (1, "1")],
                  xlabel="m/z", ylabel="signal", color=TEXT, size=22, label_size=24)
        det_line = DashedLine(Pd.pt(0, 0.35), Pd.pt(400, 0.35), color=GOLD, stroke_width=3.6)
        # Put 'detection limit (schematic)' at the LEFT end of the dashed line, above it, clear of peaks!
        det_lbl = T("detection limit\n(schematic)", size=22, color=GOLD, weight=BOLD, line_spacing=0.85).next_to(Pd.pt(8, 0.35), UP, buff=0.14).align_to(Pd.pt(8, 0.35), LEFT)
        det_peaks_x = [(185, 0.85), (240, 1.05), (295, 0.95), (350, 0.9)]
        amp = ValueTracker(1.0)
        live_sticks = always_redraw(lambda: make_spectrum_sticks(
            Pd, [(x, y * amp.get_value()) for x, y in det_peaks_x], color=TEAL, width=8.5
        ))
        self.play(FadeIn(Pd), Create(det_line), FadeIn(det_lbl), run_time=0.55)
        self.add(live_sticks)
        self.play(amp.animate.set_value(0.18), run_time=2.6, rate_func=smooth)

        self.at("not detected")
        msg = T("not detected ≠ absent", size=30, color=GOLD, weight=BOLD).move_to([0.7, -3.02, 0])
        self.play(FadeIn(msg), run_time=0.55)
        self.finish()


# ==============================================================================
# S13: Graduate — What MS has enabled (small labeled object icons, no big cards)
# ==============================================================================
class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        inst = make_instrument_mini(scale=0.88).move_to([-4.65, -0.55, 0])
        self.add(badge, inst)

        def en_icon(title, x_pos, visual, y_pos=-0.35):
            visual.move_to([x_pos, y_pos + 0.35, 0])
            lbl = T(title, size=24, color=TEXT, weight=BOLD).next_to(visual, DOWN, buff=0.22)
            return VGroup(visual, lbl)

        grid = VGroup()
        for r in range(3):
            for c in range(3):
                base = Line([0, 0, 0], [0.46, 0, 0], color=GREY, stroke_width=2.2)
                s1 = Line([0.11, 0, 0], [0.11, 0.24, 0], color=TEXT, stroke_width=3.2)
                s2 = Line([0.30, 0, 0], [0.30, 0.18, 0], color=TEXT, stroke_width=3.2)
                cell = VGroup(base, s1, s2).move_to([c * 0.58, -r * 0.40, 0])
                grid.add(cell)
        grid.move_to(ORIGIN)
        i1 = en_icon("protein surveys", -1.45, grid)

        spot_card = RoundedRectangle(corner_radius=0.08, width=1.15, height=0.82, stroke_color=TEXT, stroke_width=2.6,
                                     fill_color=TEXT, fill_opacity=0.12)
        spot = Circle(radius=0.19, stroke_width=0, fill_color=RED, fill_opacity=0.82).move_to(spot_card)
        v2 = VGroup(spot_card, spot)
        i2 = en_icon("newborn screening", 1.85, v2)

        h_vial = make_vial_icon(liquid_color=GOLD, scale=0.64, badge_color=GOLD)
        i3 = en_icon("hormone tests", 5.05, h_vial)

        self.at("surveys")
        self.play(FadeIn(i1, scale=0.85), run_time=0.40)
        self.play(LaggedStart(*[cell.animate.set_color(TEAL) for cell in grid], lag_ratio=0.10, run_time=0.85))

        self.at("newborn")
        self.play(FadeIn(i2, scale=0.85), run_time=0.40)
        self.play(v2.animate.shift(RIGHT * 0.08), rate_func=there_and_back, run_time=0.30)

        self.at("hormone")
        self.play(FadeIn(i3, scale=0.85), run_time=0.40)

        # Keep all three visible at least 1 s past the last word
        self.wait(1.0)
        self.play(FadeOut(i1), FadeOut(i2), FadeOut(i3), run_time=0.4)
        self.finish()


# ==============================================================================
# S14: Close — Expand corner badge into full HopLadder at left
# ==============================================================================
class S14Close(SpokenScene):
    def construct(self):
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.85, y_bottom=-2.45, spacing=1.35, text_w=5.85, hex_h=0.72,
                        level_size=22, title_size=22, note_size=22)
        self.add(lad)

        tube = make_sample_tube(scale=0.82, drop_color=TEAL, fill_level=0.50).move_to([1.75, 1.35, 0])
        Pm = Plot(box=(2.85, 6.15, 0.70, 2.05), xr=(0, 400), yr=(0, 1.2), xticks=[], yticks=[], color=TEXT, stroke=2.8)
        st_m = make_spectrum_sticks(Pm, [(85, 0.75), (145, 0.95), (204, 0.9), (275, 0.85)], color=ORANGE_COL, width=6.5)
        st_r = make_spectrum_sticks(Pm, [(85, 0.45), (145, 0.55), (204, 0.55), (275, 0.5)], color=TEAL, width=3.0)
        lbl_pat = T("aligned pattern", size=24, color=TEXT).next_to(Pm, DOWN, buff=0.14)

        p1 = chip("peptide 1", TEAL, size=24).move_to([1.95, -0.85, 0])
        p2 = chip("peptide 2", TEAL, size=24).move_to([1.95, -1.75, 0])
        refA = chip("reference A", GOLD, size=24).move_to([4.95, -1.3, 0])
        a1 = Arrow(p1.get_right() + RIGHT * 0.08, refA.get_left() + LEFT * 0.08 + UP * 0.12, buff=0, color=TEXT, stroke_width=3.0)
        a2 = Arrow(p2.get_right() + RIGHT * 0.08, refA.get_left() + LEFT * 0.08 + DOWN * 0.12, buff=0, color=TEXT, stroke_width=3.0)
        sm = T("stronger match", size=24, color=TEAL, weight=BOLD).next_to(refA, DOWN, buff=0.22)

        right_g = VGroup(tube, Pm, st_m, st_r, lbl_pat, p1, p2, refA, a1, a2, sm)
        self.add(right_g)

        self.at("mass")
        self.play(FadeIn(lad.fill(0, "Race molecules to weigh them")), run_time=0.45)
        self.at("identifies")
        self.play(FadeIn(lad.fill(1, "Measure mass divided by charge")), run_time=0.45)
        self.at("proteins")
        self.play(FadeIn(lad.fill(2, "Read gaps between fragment masses")), run_time=0.45)
        self.at("weighing")
        self.play(FadeIn(lad.fill(3, "Match patterns and check blanks")), run_time=0.45)

        self.finish()


# ==============================================================================
# S15: Standard End Card
# ==============================================================================
class S15End(EndCard):
    LINE = "Mass spectrometry identifies proteins\nby weighing their pieces and matching the patterns."
