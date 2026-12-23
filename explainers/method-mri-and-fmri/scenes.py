"""
MRI and Functional MRI: Seeing Structure, Reading Blood (method-mri-and-fmri-ladder)

COLOUR MAP (one colour per concept for the whole film):
  ICE    = #7EC8E3   structural MRI contours and shading ONLY
  RED_B  = #E05252   oxygen-rich blood (and oxygen-delivery trucks)
  PURPLE = #9B6FD6   oxygen-poor blood
  GOLD   = #D4A843   BOLD signal (traces and map patches) ONLY; also level badge rung/name
  TEAL   = #3FB8C0   input currents at cell connections
  GRAY_S = #9AA4B2   output spikes
  GREEN_K= #5BC27A   test outcome that came out as expected
  CRIMSON= #D93848   warnings and failures
  TEXT   = #E8EAF0   scanner hardware, field lines, hydrogen arrows, task bars, rest lines, routes, borders

CARRIED WORLD:
  A clean schematic axial brain cross-section inside a thin WHITE skull-ring outline inside a circular
  WHITE scanner bore ring with faint, fixed WHITE magnetic field lines (no head, no face, no person,
  no animal). Built by `brain_in_scanner(...)` so it carries cleanly from scene to scene.

PER-SCENE MOTION PLAN (what changes on screen and what it is computed from):
  s00_g7_hook       - ICE contours trace around the brain slice; '?' chip pops over one cortical patch.
  s01_title         - Standard TitleCard.
  s02_g7_analogy    - Street grid inks ICE; RED trucks drive computed paths into 'busy' block, lighting
                      GOLD only after arrival; streets morph to brain contours, trucks to RED stream.
  s03_hs_structure  - Hex hops to High school; 28 seeded hydrogen arrows shift to slight majority along
                      field (vector sum = net arrow); RF pulse tips net arrow; exponential recovery emits
                      signal wave; gray vs white matter recover at distinct T1 rates and shade slice.
  s04_hs_bold       - RBC discs flow continuously through capillary; PURPLE deoxyhemoglobin discs bend
                      fixed field lines via local dipole perturbation and dip tissue signal meter; RED
                      oxyhemoglobin discs pass with straight lines and recovered signal.
  s04b_hs_bold_sig  - Activity pulse widens capillary, speeds RED flow (with some still turning PURPLE);
                      'flow' and 'oxygen use' bars climb unequally; delayed HRF GOLD BOLD trace rises,
                      then matching cortical patch brightens GOLD.
  s05_hs_uses       - Brain shrinks left; three small labeled icons replace each other per clause
                      (radiologist, neurosurgeon, neuroscientist).
  s06_col_readout   - Hex hops to College; live Plot runs computed HRF BOLD curve against dashed rest line
                      and top task bar; shaded 'task minus rest' gap drives brain patch GOLD brightness.
  s07_col_predict   - Scanner zooms to electrode patch tagged 'monkey visual cortex (schematic)', then
                      transforms into 3 aligned rows (TEAL input, GRAY spikes, GOLD BOLD stopping at '?').
  s08_pause         - PredictPause holds badge, 3 rows, question card, pulsing dotted continuations.
  s09_col_answer    - Dotted 'output' fades; GOLD BOLD resolves onto delayed sustained plateau; returns
                      to brain patch tagged 'blood signal' with 'spike count' struck through.
  s10_grad_limits   - Hex hops to Graduate; 'silence' marker drops 'task performance' bar; two individual
                      slices slide into blurred CRIMSON 'false overlap', then pull apart 'blur reduced'.
  s11_grad_samples  - Two computed n=25 scatter draws (fixed seeds, tiny true slope) get opposite OLS
                      CRIMSON lines, then two large clouds converge; pre-chosen pin + prediction flow.
  s12_grad_enabled  - Brain stays left; three small icons replace each other per clause (brain atlas,
                      resting-state connectivity with live coupled traces, language networks).
  s13_close         - Corner badge grows into full HopLadder at left; right brain plays contours ->
                      capillary flow -> delayed GOLD BOLD patch; rungs fill on spoken cues.
  s14_end           - Standard EndCard with exact endLine.
"""
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Palette
ICE = "#7EC8E3"       # structural MRI contours and shading ONLY
ICE_DARK = "#2B5B73"  # secondary ICE BLUE tone (gray vs white matter)
RED_B = "#E05252"     # oxygen-rich blood
PURPLE = "#9B6FD6"    # oxygen-poor blood
GRAY_S = "#9AA4B2"    # output spikes
GREEN_K = "#5BC27A"   # expected test outcome
CRIMSON = "#D93848"   # warnings and failures
WHITE_W = TEXT        # neutral hardware / lines / borders

LEVELS = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Level badge
def level_badge(idx):
    """Mini hop ladder inside top-left safe zone: x in [-6.3, -3.6], y in [1.7, 3.5]."""
    x = -6.0
    half = 0.20
    y0 = 1.96
    sp = 0.34
    ys = [y0 + i * sp for i in range(4)]
    rails = VGroup(*[
        Line([x + s * half, y0 - 0.14, 0], [x + s * half, ys[3] + 0.18, 0],
             color=TEXT, stroke_width=2.8)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, ys[i], 0], [x + half, ys[i], 0], color=TEXT, stroke_width=3.6)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([x - half * 0.85, ys[idx], 0], [x + half * 0.85, ys[idx], 0],
                color=GOLD, stroke_width=4.2)
    gold.layout_ok = True
    hx = hex_mascot(0.38)
    hx.move_to([x, ys[idx] + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True
    label = T(LEVELS[idx], size=28, color=GOLD, weight=BOLD)
    label.move_to([-5.58, (y0 + ys[3]) / 2, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold, hx, label)
    g.rails, g.rungs, g.gold, g.hx, g.label = rails, rungs, gold, hx, label
    g.ys, g.x = ys, x
    return g


def hop_badge(scene, badge, from_idx, to_idx, run_time=0.6):
    """Hex hops up one rung in a short arc; gold rung slides; label swaps cleanly with zero overlap."""
    old_lab = badge.label
    new_lab = T(LEVELS[to_idx], size=28, color=GOLD, weight=BOLD)
    new_lab.move_to([-5.58, (badge.ys[0] + badge.ys[3]) / 2, 0], aligned_edge=LEFT)
    target_pos = np.array([badge.x, badge.ys[to_idx] + badge.hx.height / 2 + 0.03, 0])
    gold_pos = np.array([badge.x, badge.ys[to_idx], 0])
    scene.play(
        badge.hx.animate(path_arc=-0.9).move_to(target_pos),
        badge.gold.animate.move_to(gold_pos),
        FadeOut(old_lab, run_time=run_time * 0.4),
        run_time=run_time * 0.6,
        rate_func=smooth,
    )
    scene.remove(old_lab)
    badge.remove(old_lab)
    scene.play(FadeIn(new_lab, run_time=run_time * 0.4))
    badge.add(new_lab)
    badge.label = new_lab
    scene.play(
        badge.animate.scale(1.12, about_point=badge.get_corner(UL)),
        rate_func=there_and_back,
        run_time=0.22,
    )


# ------------------------------------------------------------------ Carried world
def _brain_outline_pts(rx=1.42, ry=1.72, n=96, amp=0.055):
    """Parametric axial brain outline with mild gyral undulations and midline notches."""
    ts = np.linspace(0, TAU, n, endpoint=False)
    pts = []
    for t in ts:
        # slight front/back midline indentation at pi/2 and 3*pi/2
        notch = 0.14 * np.exp(-((np.sin(t - PI / 2) - 1.0) / 0.18) ** 2)
        notch += 0.10 * np.exp(-((np.sin(t + PI / 2) - 1.0) / 0.22) ** 2)
        # gentle cortical fold bumps
        bump = amp * (0.6 * np.sin(8 * t) + 0.4 * np.cos(13 * t + 0.5))
        r_scale = 1.0 - notch + bump
        pts.append([rx * r_scale * np.cos(t), ry * r_scale * np.sin(t), 0.0])
    return pts


def _make_ventricles(scale=1.0):
    """Two schematic lateral ventricles flanking the midline."""
    vl = Polygon(
        *[[s * scale for s in p] for p in [
            (-0.10, 0.56, 0), (-0.30, 0.34, 0), (-0.22, 0.04, 0),
            (-0.34, -0.32, 0), (-0.12, -0.50, 0), (-0.08, -0.10, 0),
        ]],
        stroke_color=ICE, stroke_width=2.0, fill_color=BG, fill_opacity=0.95,
    )
    vr = vl.copy().flip(RIGHT, about_point=ORIGIN)
    vl.round_corners(0.06)
    vr.round_corners(0.06)
    return VGroup(vl, vr)


def brain_in_scanner(center=ORIGIN, radius=2.35, show_contours=False,
                     cortex_opacity=0.0, wm_opacity=0.0, field_opacity=0.22,
                     patch_opacity=0.0, patch_angle=0.82, patch_color=GOLD):
    """
    Build the carried brain-in-scanner world centered at `center`.
    Components exposed as attributes:
      .ring, .field_lines, .skull, .cortex, .wm, .midline, .ventricles,
      .contours, .patch, .patch_center, .scale_f
    """
    s = radius / 2.35
    c = np.array(center, dtype=float)

    ring = Circle(radius=radius, stroke_color=TEXT, stroke_width=6.0, fill_opacity=0.0)
    ring_inner = Circle(radius=radius * 0.91, stroke_color=TEXT, stroke_width=1.8,
                        stroke_opacity=0.45, fill_opacity=0.0)

    # Fixed horizontal WHITE magnetic field lines through the bore
    field_lines = VGroup()
    for fy in np.linspace(-0.78, 0.78, 7):
        y = fy * radius
        half_w = np.sqrt(max(0.0, (radius * 0.90) ** 2 - y ** 2))
        if half_w > 0.25:
            field_lines.add(Line([-half_w, y, 0], [half_w, y, 0],
                                 color=TEXT, stroke_width=1.5, stroke_opacity=field_opacity))

    # Thin outer skull-ring outline
    skull = Ellipse(width=3.22 * s, height=3.80 * s, stroke_color=TEXT,
                    stroke_width=2.6, stroke_opacity=0.72, fill_opacity=0.0)

    # Outer cortical slice (gray matter)
    outer_pts = [[p[0] * s, p[1] * s, 0] for p in _brain_outline_pts(1.38, 1.66, n=110, amp=0.05)]
    cortex = Polygon(*outer_pts, stroke_color=ICE if show_contours else TEXT,
                     stroke_width=3.2 if show_contours else 2.2,
                     stroke_opacity=1.0 if show_contours else 0.55,
                     fill_color=ICE_DARK, fill_opacity=cortex_opacity)

    # Inner white matter boundary
    inner_pts = [[p[0] * s, p[1] * s, 0] for p in _brain_outline_pts(1.06, 1.28, n=90, amp=0.06)]
    wm = Polygon(*inner_pts, stroke_color=ICE, stroke_width=2.2,
                 stroke_opacity=1.0 if show_contours else 0.0,
                 fill_color=ICE, fill_opacity=wm_opacity)

    # Midline fissure & ventricles
    midline = Line([0, -1.52 * s, 0], [0, 1.52 * s, 0],
                   color=ICE if show_contours else TEXT,
                   stroke_width=2.0, stroke_opacity=0.85 if show_contours else 0.22)
    ventricles = _make_ventricles(s)
    if not show_contours:
        for v in ventricles:
            v.set_stroke(opacity=0.0).set_fill(opacity=0.0)

    # Cortical BOLD patch on upper-right edge
    px = 1.06 * s * np.cos(patch_angle)
    py = 1.28 * s * np.sin(patch_angle)
    patch = Ellipse(width=0.68 * s, height=0.52 * s,
                    stroke_color=patch_color, stroke_width=2.2,
                    stroke_opacity=min(1.0, patch_opacity * 1.4),
                    fill_color=patch_color, fill_opacity=patch_opacity * 0.72)
    patch.rotate(patch_angle - PI / 2).move_to([px, py, 0])

    contours = VGroup(cortex.copy().set_fill(opacity=0).set_stroke(ICE, 3.2, 1.0),
                      wm.copy().set_fill(opacity=0).set_stroke(ICE, 2.2, 1.0),
                      midline.copy().set_stroke(ICE, 2.0, 0.85),
                      _make_ventricles(s).set_stroke(ICE, 2.0, 1.0).set_fill(BG, 0.95))

    g = VGroup(field_lines, ring, ring_inner, skull, cortex, wm, midline, ventricles, patch)
    g.move_to(c)
    contours.move_to(g.get_center() + (contours.get_center() - ORIGIN))
    # Align contours properly with the brain center
    brain_center = cortex.get_center()
    contours.move_to(brain_center)

    g.ring = ring
    g.ring_inner = ring_inner
    g.field_lines = field_lines
    g.skull = skull
    g.cortex = cortex
    g.wm = wm
    g.midline = midline
    g.ventricles = ventricles
    g.contours = contours
    g.patch = patch
    g.scale_f = s
    return g


def hrf_curve(t, onset=0.0):
    """Canonical-like schematic hemodynamic response (single delayed gamma hump)."""
    dt = max(0.0, t - onset)
    if dt <= 0.0:
        return 0.0
    # Smooth rise peaking around 5 s after onset, slight decay to plateau for sustained stimulus
    return float(1.0 - np.exp(-((dt / 2.2) ** 2.2)))


# ================================================================== S00 HOOK
class S00G7Hook(SpokenScene):
    def construct(self):
        brain = brain_in_scanner(center=[0.4, -0.15, 0], radius=2.65,
                                 show_contours=False, cortex_opacity=0.06,
                                 wm_opacity=0.0, field_opacity=0.22)
        badge = level_badge(0)
        tag = scope_tag("schematic")
        self.add(brain, tag)

        # Fade in badge on Grade 7 as narration begins
        self.play(FadeIn(badge), run_time=0.6)

        # Subtle slow reveal of skull & field lines emphasis on "living brain sits sealed"
        self.at("sealed inside")
        self.play(
            brain.skull.animate.set_stroke(opacity=0.95, width=3.4),
            brain.field_lines.animate.set_stroke(opacity=0.36),
            run_time=1.0,
        )

        # On "map its structure", trace ICE BLUE anatomical contours across the slice
        self.at("map its structure")
        self.play(
            Create(brain.contours[0], run_time=1.3),
            Create(brain.contours[1], run_time=1.3),
            Create(brain.contours[2], run_time=0.9),
            Create(brain.contours[3], run_time=1.0),
            brain.cortex.animate.set_fill(ICE_DARK, opacity=0.58),
            brain.wm.animate.set_fill(ICE, opacity=0.45),
            run_time=1.45,
        )

        # On "which parts are active", pop a '?' chip cleanly outside the scanner ring (no GOLD yet)
        self.at("which parts are active")
        q_chip = chip("?", color=TEXT, size=34, pad=0.16, fill_opacity=0.92)
        q_chip[0].set_fill(BG, opacity=0.94)
        q_chip.move_to(brain.patch.get_center() + UR * 1.45)
        q_tick = Line(brain.patch.get_center() + UR * 0.22, q_chip.get_corner(DL) + UR * 0.04,
                      color=TEXT, stroke_width=2.4)
        self.play(Create(q_tick), FadeIn(q_chip, scale=0.8), run_time=0.65)
        self.finish()


# ================================================================== S01 TITLE
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "MRI and Functional MRI: Seeing Structure, Reading Blood"


# ================================================================== S02 ANALOGY
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        brain = brain_in_scanner(center=[0.4, -0.15, 0], radius=2.70,
                                 show_contours=True, cortex_opacity=0.55,
                                 wm_opacity=0.45, field_opacity=0.28)
        tag = scope_tag("schematic")
        self.add(badge, brain, tag)

        # Slide brain slightly left as MRI / fMRI labels appear
        self.at("magnetic resonance")
        mri_lab = T("MRI = magnetic resonance imaging", size=26, color=ICE)
        mri_lab.move_to([2.6, 2.2, 0])
        self.play(
            brain.animate.scale(0.84).move_to([-3.3, -0.3, 0]),
            FadeIn(mri_lab, shift=LEFT * 0.15),
            run_time=1.0,
        )

        self.at("functional")
        fmri_lab = T("fMRI = functional MRI", size=26, color=GOLD)
        fmri_lab.next_to(mri_lab, DOWN, buff=0.28).align_to(mri_lab, LEFT)
        self.play(FadeIn(fmri_lab, shift=LEFT * 0.15), run_time=0.7)

        # City map street grid at right
        self.at("city map")
        gx0, gx1, gy0, gy1 = 0.6, 5.4, -2.0, 1.3
        xs = np.linspace(gx0, gx1, 5)
        ys = np.linspace(gy0, gy1, 4)
        streets = VGroup()
        for x in xs:
            streets.add(Line([x, gy0, 0], [x, gy1, 0], color=TEXT, stroke_width=3.0, stroke_opacity=0.5))
        for y in ys:
            streets.add(Line([gx0, y, 0], [gx1, y, 0], color=TEXT, stroke_width=3.0, stroke_opacity=0.5))
        self.play(Create(streets), run_time=0.9)

        # On "draws the streets", streets ink in ICE BLUE
        self.at("draws the streets")
        self.play(streets.animate.set_stroke(ICE, width=4.2, opacity=1.0), run_time=0.8)

        # Busy block highlighted neutrally first
        self.at("busy blocks")
        bx = (xs[2] + xs[3]) / 2
        by = (ys[1] + ys[2]) / 2
        bw = (xs[3] - xs[2]) - 0.12
        bh = (ys[2] - ys[1]) - 0.12
        busy_block = Rectangle(width=bw, height=bh, stroke_color=TEXT, stroke_width=2.8,
                               fill_color=TEXT, fill_opacity=0.14).move_to([bx, by, 0])
        busy_tag = T("busy", size=24, color=TEXT, weight=BOLD).move_to([bx, by, 0])
        self.play(FadeIn(busy_block), FadeIn(busy_tag), run_time=0.55)

        # Extra RED trucks (real truck silhouettes: cargo box + cab + wheels) rush along streets
        # stopping cleanly along the perimeter roads clear of the 'busy' label
        def make_truck(direction=RIGHT):
            cargo = RoundedRectangle(corner_radius=0.03, width=0.28, height=0.18,
                                     fill_color=RED_B, fill_opacity=1.0,
                                     stroke_color=BG, stroke_width=1.0).move_to([-0.06, 0.02, 0])
            cab = Polygon([0.08, -0.07, 0], [0.22, -0.07, 0], [0.22, 0.03, 0],
                          [0.16, 0.09, 0], [0.08, 0.09, 0],
                          fill_color=RED_B, fill_opacity=1.0, stroke_color=BG, stroke_width=1.0)
            w1 = Circle(radius=0.042, fill_color=TEXT, fill_opacity=1.0, stroke_color=BG, stroke_width=0.8).move_to([-0.10, -0.085, 0])
            w2 = Circle(radius=0.042, fill_color=TEXT, fill_opacity=1.0, stroke_color=BG, stroke_width=0.8).move_to([0.14, -0.085, 0])
            tr = VGroup(cargo, cab, w1, w2)
            if np.allclose(direction, LEFT):
                tr.flip(UP)
            elif np.allclose(direction, UP):
                tr.rotate(PI / 2)
            elif np.allclose(direction, DOWN):
                tr.rotate(-PI / 2)
            return tr

        self.at("extra trucks")
        truck_specs = [
            ([xs[0], ys[1], 0], [xs[2], ys[1], 0], [bx - 0.18, ys[1], 0], RIGHT),
            ([xs[4], ys[2], 0], [xs[3], ys[2], 0], [bx + 0.18, ys[2], 0], LEFT),
            ([xs[2], gy0, 0], [xs[2], ys[0] + 0.55, 0], [xs[2], ys[1] - 0.24, 0], UP),
            ([xs[3], gy1, 0], [xs[3], ys[3] - 0.55, 0], [xs[3], ys[2] + 0.24, 0], DOWN),
            ([xs[0], ys[2], 0], [xs[1] + 0.6, ys[2], 0], [xs[2] - 0.26, ys[2], 0], RIGHT),
        ]
        trucks = VGroup()
        anims = []
        for i, (p0, p1, p2, heading) in enumerate(truck_specs):
            tr = make_truck(heading).move_to(p0)
            path = VMobject().set_points_as_corners([p0, p1, p2])
            trucks.add(tr)
            anims.append(MoveAlongPath(tr, path, run_time=1.25 + 0.08 * i, rate_func=smooth))
        self.add(trucks)
        self.play(*anims)

        # Only after arrival does the block light GOLD
        self.play(
            busy_block.animate.set_fill(GOLD, opacity=0.68).set_stroke(GOLD, width=3.5),
            busy_tag.animate.set_color(BG),
            run_time=0.55,
        )

        # Clear 'busy' label cleanly first so it never hangs stranded during the transition
        bc = brain.cortex.get_center()
        sf = brain.scale_f * 0.84
        # Curved cortical vessel running along the outer right cortical rim (never crossing midline/ventricle)
        stream = VMobject(stroke_color=RED_B, stroke_width=5.5).set_points_smoothly([
            bc + np.array([1.22 * sf, -0.78 * sf, 0]),
            bc + np.array([1.34 * sf, -0.18 * sf, 0]),
            bc + np.array([1.24 * sf, 0.42 * sf, 0]),
            brain.patch.get_center(),
        ])
        stream_target = bc + np.array([1.24 * sf, 0.42 * sf, 0])
        contours_hl = brain.contours.copy().scale(0.84).move_to(bc)
        self.play(FadeOut(busy_tag), FadeOut(busy_block), run_time=0.3)

        # Clean transition: streets fade while ICE contours trace cleanly; trucks converge into outer cortical vessel
        self.play(
            FadeOut(streets, shift=LEFT * 0.35),
            Create(contours_hl),
            trucks.animate.scale(0.4).move_to(stream_target).set_opacity(0.0),
            run_time=0.85,
            rate_func=smooth,
        )
        self.remove(trucks)
        self.play(
            Create(stream),
            run_time=0.55,
            rate_func=smooth,
        )
        self.play(
            brain.patch.animate.set_fill(GOLD, opacity=0.72).set_stroke(GOLD, opacity=1.0),
            run_time=0.5,
        )
        self.finish()


# ================================================================== S03 HS STRUCTURE
class S03HsStructure(SpokenScene):
    def construct(self):
        # Start on Grade 7 so the hop to High school is seen
        badge = level_badge(0)
        brain = brain_in_scanner(center=[-2.4, -0.15, 0], radius=2.30,
                                 show_contours=True, cortex_opacity=0.22,
                                 wm_opacity=0.14, field_opacity=0.22)
        tag = scope_tag("schematic")
        self.add(badge, brain, tag)

        # Cue: Hex hops from Grade 7 to High school on "waters hydrogen nuclei"
        self.at("waters hydrogen nuclei")
        hop_badge(self, badge, 0, 1, run_time=0.6)

        # Circular zoom inset opens at right showing 28 random WHITE arrow needles
        ic = np.array([3.3, 0.1, 0])
        ir = 2.05
        inset_ring = Circle(radius=ir, stroke_color=TEXT, stroke_width=3.2,
                            fill_color=BG, fill_opacity=0.94).move_to(ic)
        conn_line = DashedLine(brain.patch.get_center(), ic + LEFT * ir,
                               color=TEXT, stroke_width=2.0, dash_length=0.12)
        rng = np.random.default_rng(7)
        n_arrows = 28
        init_angles = rng.uniform(0, TAU, n_arrows)
        # Grid inside circle (jittered slightly)
        offsets = []
        for row in range(-2, 3):
            for col in range(-2, 3):
                ox, oy = col * 0.62, row * 0.62
                if ox ** 2 + oy ** 2 < (ir - 0.35) ** 2:
                    offsets.append([ox + rng.uniform(-0.08, 0.08), oy + rng.uniform(-0.08, 0.08), 0])
        while len(offsets) < n_arrows:
            ang = rng.uniform(0, TAU)
            rr = rng.uniform(0.3, ir - 0.45)
            offsets.append([rr * np.cos(ang), rr * np.sin(ang), 0])
        offsets = offsets[:n_arrows]

        arrows = VGroup()
        for off, a in zip(offsets, init_angles):
            v = np.array([np.cos(a), np.sin(a), 0]) * 0.22
            arr = Arrow(ic + off - v, ic + off + v, buff=0, color=TEXT,
                        stroke_width=2.8, max_tip_length_to_length_ratio=0.38)
            arrows.add(arr)

        inset_lab = T("hydrogen nuclei", size=26, color=TEXT).next_to(inset_ring, UP, buff=0.18)
        self.play(FadeIn(conn_line), FadeIn(inset_ring), FadeIn(arrows), FadeIn(inset_lab), run_time=0.8)

        # On "lines up a slight majority", field lines brighten & ~18 point roughly along +RIGHT, ~10 against
        self.at("lines up a slight majority")
        biased_angles = []
        for i in range(n_arrows):
            if i < 18:
                biased_angles.append(rng.uniform(-0.35, 0.35))  # along field (+RIGHT)
            else:
                biased_angles.append(PI + rng.uniform(-0.35, 0.35))  # against field (-RIGHT)
        rot_anims = [
            Rotate(arr, angle=(ba - ia), about_point=arr.get_center())
            for arr, ia, ba in zip(arrows, init_angles, biased_angles)
        ]
        net_arrow = Arrow(ic + LEFT * 0.55, ic + RIGHT * 0.75, buff=0, color=TEXT,
                          stroke_width=7.5, max_tip_length_to_length_ratio=0.3)
        net_lab = T("net alignment", size=24, color=TEXT).move_to(ic + DOWN * (ir + 0.35))
        self.play(
            brain.field_lines.animate.set_stroke(opacity=0.65, width=2.2),
            *rot_anims,
            GrowArrow(net_arrow),
            FadeIn(net_lab),
            run_time=1.3,
        )

        # On "radio pulse tips them", brief pulse wave crosses inset & tips net arrow sideways
        self.at("radio pulse tips them")
        rf_wave = Circle(radius=0.3, stroke_color=TEXT, stroke_width=4.0, fill_opacity=0).move_to(ic)
        self.play(
            rf_wave.animate.scale(7.2).set_stroke(opacity=0.0),
            Rotate(net_arrow, angle=PI / 2, about_point=ic),
            FadeOut(net_lab),
            run_time=0.85,
        )
        self.remove(rf_wave)

        # On "recovering they send back a signal", net arrow swings back & wave travels to scanner ring
        self.at("recovering")
        sig_wave = Circle(radius=0.25, stroke_color=TEXT, stroke_width=3.5, fill_opacity=0).move_to(ic)
        sig_lab = T("signal", size=26, color=TEXT).move_to([0.35, 1.35, 0])
        self.play(
            Rotate(net_arrow, angle=-PI / 2, about_point=ic),
            sig_wave.animate.move_to(brain.ring.get_center()).scale(9.0).set_stroke(opacity=0.0),
            FadeIn(sig_lab),
            run_time=1.35,
        )
        self.remove(sig_wave)

        # Split inset into gray matter & white matter recovering at different computed T1 speeds
        self.at("gray and white matter")
        divider = Line(ic + LEFT * (ir - 0.08), ic + RIGHT * (ir - 0.08), color=TEXT, stroke_width=2.6)
        gm_lab = T("gray matter", size=24, color=ICE).move_to(ic + UP * 1.15)
        wm_lab = T("white matter", size=24, color=ICE_DARK).move_to(ic + DOWN * 1.25)

        t_rec = ValueTracker(0.0)
        # White matter recovers faster (T1_w = 0.7s) than gray matter (T1_g = 2.0s)
        gm_arrow = always_redraw(lambda: Arrow(
            ic + UP * 0.45,
            ic + UP * 0.45 + 0.95 * np.array([
                1.0 - np.exp(-t_rec.get_value() / 1.8),
                np.exp(-t_rec.get_value() / 1.8),
                0
            ]),
            buff=0, color=ICE, stroke_width=6.0, max_tip_length_to_length_ratio=0.35,
        ))
        wm_arrow = always_redraw(lambda: Arrow(
            ic + DOWN * 0.55,
            ic + DOWN * 0.55 + 0.95 * np.array([
                1.0 - np.exp(-t_rec.get_value() / 0.55),
                np.exp(-t_rec.get_value() / 0.55),
                0
            ]),
            buff=0, color=ICE_DARK, stroke_width=6.0, max_tip_length_to_length_ratio=0.35,
        ))

        self.play(
            FadeOut(arrows), FadeOut(net_arrow), FadeOut(sig_lab), FadeOut(inset_lab),
            Create(divider), FadeIn(gm_lab), FadeIn(wm_lab),
            run_time=0.55,
        )
        self.add(gm_arrow, wm_arrow)
        self.play(t_rec.animate.set_value(2.6), run_time=2.0, rate_func=linear)

        # On "gray and white matter", shade main slice into two distinct ICE BLUE tones
        self.at("different shades")
        self.play(
            brain.cortex.animate.set_fill(ICE_DARK, opacity=0.72),
            brain.wm.animate.set_fill(ICE, opacity=0.68),
            run_time=0.95,
        )
        self.finish()


# ================================================================== S04 HS BOLD
class S04HsBold(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        brain = brain_in_scanner(center=[-3.6, -0.25, 0], radius=2.15,
                                 show_contours=True, cortex_opacity=0.50,
                                 wm_opacity=0.42, field_opacity=0.25)
        tag = scope_tag("schematic")
        self.add(badge, brain, tag)

        # Docked zoom window on right: capillary running through surrounding tissue
        win = RoundedRectangle(corner_radius=0.18, width=6.6, height=4.4,
                               stroke_color=TEXT, stroke_width=2.6,
                               fill_color=BG, fill_opacity=0.96).move_to([2.4, -0.1, 0])
        conn = DashedLine(brain.patch.get_center(), win.get_left(),
                          color=TEXT, stroke_width=2.0, dash_length=0.12)
        cap_y = -0.1
        cap_h = 1.05
        cap_top = Line([win.get_left()[0] + 0.15, cap_y + cap_h / 2, 0],
                       [win.get_right()[0] - 0.15, cap_y + cap_h / 2, 0],
                       color=TEXT, stroke_width=3.0)
        cap_bot = Line([win.get_left()[0] + 0.15, cap_y - cap_h / 2, 0],
                       [win.get_right()[0] - 0.15, cap_y - cap_h / 2, 0],
                       color=TEXT, stroke_width=3.0)
        tissue_lab = T("tissue", size=24, color=ICE).move_to([win.get_left()[0] + 1.05, win.get_top()[1] - 0.42, 0])

        self.play(FadeIn(conn), FadeIn(win), Create(cap_top), Create(cap_bot), FadeIn(tissue_lab), run_time=0.8)

        # Field lines deform based on live deoxyhemoglobin disturbance tracker
        disturb = ValueTracker(0.0)
        phase = ValueTracker(0.0)

        def make_field_lines():
            lines = VGroup()
            d = disturb.get_value()
            ph = phase.get_value()
            xs = np.linspace(win.get_left()[0] + 0.2, win.get_right()[0] - 1.55, 36)
            for fy in (-1.45, -1.0, 0.85, 1.3):
                pts = []
                for x in xs:
                    # Local dipole-like bending when oxygen-poor hemoglobin is present
                    bend = 0.22 * d * np.sin(2.4 * (x - ph * 1.4)) * np.exp(-abs(fy) * 0.45)
                    pts.append([x, cap_y + fy + bend, 0])
                m = VMobject(stroke_color=TEXT, stroke_width=2.0, stroke_opacity=0.45 + 0.35 * d)
                m.set_points_as_corners(pts)
                lines.add(m)
            return lines

        field_m = always_redraw(make_field_lines)
        self.add(field_m)

        # Tissue ICE BLUE signal meter strictly inside upper tissue band (clear of top capillary wall and RBC discs)
        # cap_top is at cap_y + cap_h / 2 = -0.1 + 0.525 = 0.425; win top is at 2.10
        sig_level = ValueTracker(0.88)
        m_bg = Rectangle(width=0.44, height=0.92, stroke_color=TEXT, stroke_width=2.2,
                         fill_color=BG, fill_opacity=0.9).move_to([5.12, 1.00, 0])
        m_fill = always_redraw(lambda: Rectangle(
            width=0.36, height=max(0.05, 0.84 * sig_level.get_value()),
            stroke_width=0, fill_color=ICE, fill_opacity=0.92,
        ).move_to(m_bg.get_bottom() + UP * (0.04 + 0.42 * sig_level.get_value())))
        m_lab = T("signal", size=24, color=ICE).next_to(m_bg, UP, buff=0.10)
        self.add(m_bg, m_fill, m_lab)

        # Continuous flowing RBC discs (endpoint=False so wrap never stacks disc 0 on disc 6)
        mode = ValueTracker(0.0)  # 0=red, 1=purple-rich, 2=red-rich
        rng = np.random.default_rng(14)
        base_x = np.linspace(win.get_left()[0] + 0.4, win.get_right()[0] - 0.4, 7, endpoint=False)
        base_y = rng.uniform(-0.28, 0.28, 7)

        def make_discs():
            grp = VGroup()
            x0, x1 = win.get_left()[0] + 0.35, win.get_right()[0] - 0.35
            span = x1 - x0
            ph = phase.get_value()
            md = mode.get_value()
            for i, (bx, by) in enumerate(zip(base_x, base_y)):
                x = x0 + ((bx - x0 + ph * 1.4) % span)
                if md < 0.5:
                    col = RED_B
                elif md < 1.5:
                    col = PURPLE if i % 4 != 0 else RED_B
                else:
                    col = RED_B if i % 5 != 0 else PURPLE
                grp.add(Ellipse(width=0.46, height=0.22, fill_color=col,
                                fill_opacity=0.95, stroke_color=TEXT, stroke_width=0.8)
                        .move_to([x, cap_y + by, 0]))
            return grp

        discs = always_redraw(make_discs)
        self.add(discs)

        # Advance flow on "hemoglobin"
        self.at("hemoglobin")
        hemo_lab = T("hemoglobin", size=26, color=TEXT).move_to([2.4, -2.62, 0])
        self.play(FadeIn(hemo_lab), phase.animate.set_value(1.8), run_time=2.5, rate_func=linear)

        # On "oxygen poor hemoglobin", switch to PURPLE discs, bend field lines, dim signal
        self.at("oxygen")
        poor_lab = T("oxygen-poor", size=26, color=PURPLE).move_to([2.4, -2.62, 0])
        self.play(
            swap(hemo_lab, poor_lab, run_time=0.5),
            mode.animate.set_value(1.0),
            disturb.animate.set_value(1.0),
            phase.animate.set_value(4.5),
            run_time=3.2,
            rate_func=linear,
        )

        # On "dims the signal", dip ICE BLUE tissue meter
        self.at("dims the signal")
        self.play(
            sig_level.animate.set_value(0.28),
            phase.animate.set_value(6.0),
            run_time=1.8,
            rate_func=linear,
        )

        # On "oxygen rich hemoglobin", RED discs return, field lines straighten completely, signal recovers
        self.at("barely does")
        rich_lab = T("oxygen-rich", size=26, color=RED_B).move_to([2.4, -2.62, 0])
        self.play(
            swap(poor_lab, rich_lab, run_time=0.35),
            mode.animate(run_time=0.45).set_value(2.0),
            disturb.animate(run_time=0.55).set_value(0.0),
            sig_level.animate(run_time=0.75).set_value(0.92),
            phase.animate.set_value(8.5),
            run_time=1.8,
            rate_func=linear,
        )
        self.finish()


# ================================================================== S04b HS BOLD SIGNAL
class S04bHsBoldSignal(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        brain = brain_in_scanner(center=[-4.05, 0.25, 0], radius=1.85,
                                 show_contours=True, cortex_opacity=0.56,
                                 wm_opacity=0.46, field_opacity=0.25)
        tag = scope_tag("schematic")
        self.add(badge, brain, tag)

        # Capillary window (upper right) enlarged slightly to carry field lines & tissue signal meter
        win = RoundedRectangle(corner_radius=0.18, width=6.6, height=3.15,
                               stroke_color=TEXT, stroke_width=2.4,
                               fill_color=BG, fill_opacity=0.96).move_to([2.4, 1.32, 0])
        conn = DashedLine(brain.patch.get_center(), win.get_left(),
                          color=TEXT, stroke_width=2.0, dash_length=0.12)
        cap_y = 1.12
        spread = ValueTracker(0.30)  # capillary widens noticeably (0.30 -> 0.54)
        cap_top = always_redraw(lambda: Line([win.get_left()[0] + 0.15, cap_y + spread.get_value(), 0],
                                             [win.get_right()[0] - 0.15, cap_y + spread.get_value(), 0],
                                             color=TEXT, stroke_width=2.8))
        cap_bot = always_redraw(lambda: Line([win.get_left()[0] + 0.15, cap_y - spread.get_value(), 0],
                                             [win.get_right()[0] - 0.15, cap_y - spread.get_value(), 0],
                                             color=TEXT, stroke_width=2.8))

        # Tissue magnetic field lines carried over from s04 (rippled from oxygen-poor Hb, easing later)
        disturb = ValueTracker(0.75)
        phase = ValueTracker(0.0)

        def make_field_lines():
            lines = VGroup()
            d = disturb.get_value()
            ph = phase.get_value()
            xs = np.linspace(win.get_left()[0] + 0.2, win.get_right()[0] - 1.55, 36)
            for fy in (-1.00, -0.74, 0.76, 1.00):
                pts = []
                for x in xs:
                    bend = 0.14 * d * np.sin(2.4 * (x - ph * 1.4)) * np.exp(-abs(fy) * 0.45)
                    pts.append([x, cap_y + fy + bend, 0])
                m = VMobject(stroke_color=TEXT, stroke_width=1.8, stroke_opacity=0.45 + 0.35 * d)
                m.set_points_as_corners(pts)
                lines.add(m)
            return lines

        field_m = always_redraw(make_field_lines)

        # Tissue ICE BLUE signal meter carried over from s04, strictly above widened capillary wall
        # max cap_top = 1.12 + 0.54 = 1.66; win top = 1.32 + 1.575 = 2.895
        sig_level = ValueTracker(0.32)
        m_bg = Rectangle(width=0.40, height=0.64, stroke_color=TEXT, stroke_width=2.0,
                         fill_color=BG, fill_opacity=0.92).move_to([5.15, 2.08, 0])
        m_fill = always_redraw(lambda: Rectangle(
            width=0.32, height=max(0.05, 0.56 * sig_level.get_value()),
            stroke_width=0, fill_color=ICE, fill_opacity=0.92,
        ).move_to(m_bg.get_bottom() + UP * (0.04 + 0.28 * sig_level.get_value())))
        m_lab = T("signal", size=22, color=ICE).next_to(m_bg, UP, buff=0.08)

        self.add(conn, win, field_m, cap_top, cap_bot, m_bg, m_fill, m_lab)

        # Flowing discs: some hand off oxygen and turn PURPLE (oversupply, never zero oxygen use)
        oversupply = ValueTracker(0.0)
        rng = np.random.default_rng(21)
        bx_list = np.linspace(0, 1, 9, endpoint=False)
        by_list = rng.uniform(-0.20, 0.20, 9)

        def make_discs():
            g = VGroup()
            x0, x1 = win.get_left()[0] + 0.35, win.get_right()[0] - 0.35
            span = x1 - x0
            ph = phase.get_value()
            ov = oversupply.get_value()
            n_show = 6 if ov < 0.3 else 9
            for i in range(n_show):
                x = x0 + ((bx_list[i] * span + ph * (1.2 + 1.3 * ov)) % span)
                frac = (x - x0) / span
                # RED discs hand off oxygen and turn PURPLE past midpoint; fewer turn PURPLE at high flow
                cutoff = 0.45 + 0.30 * ov
                is_purple = (frac > cutoff) and (i % (2 if ov < 0.4 else 3) == 0)
                col = PURPLE if is_purple else RED_B
                g.add(Ellipse(width=0.38, height=0.19, fill_color=col,
                              fill_opacity=0.95, stroke_color=TEXT, stroke_width=0.8)
                      .move_to([x, cap_y + by_list[i], 0]))
            return g

        discs = always_redraw(make_discs)
        self.add(discs)

        # Flow vs Oxygen use bars (clearly below the brain ring)
        bar_base_y = -2.85
        flow_h = ValueTracker(0.32)
        o2_h = ValueTracker(0.32)
        flow_bar = always_redraw(lambda: Rectangle(
            width=0.48, height=flow_h.get_value(), fill_color=RED_B, fill_opacity=0.92, stroke_width=0
        ).move_to([-4.8, bar_base_y + flow_h.get_value() / 2, 0]))
        o2_bar = always_redraw(lambda: Rectangle(
            width=0.48, height=o2_h.get_value(), fill_color=PURPLE, fill_opacity=0.92, stroke_width=0
        ).move_to([-3.2, bar_base_y + o2_h.get_value() / 2, 0]))
        flow_lab = T("flow", size=22, color=RED_B).move_to([-4.8, bar_base_y - 0.28, 0])
        o2_lab = T("oxygen use", size=22, color=PURPLE).move_to([-3.2, bar_base_y - 0.28, 0])

        # Docked schematic GOLD BOLD trace (already running flat from t=0), clear below win
        plot = Plot(box=(-0.4, 5.5, -2.75, -1.25), xr=(0, 12), yr=(0, 1.3),
                    xticks=[], yticks=[], xlabel="time", ylabel="BOLD signal",
                    color=GREY, size=22, label_size=24)
        t_tr = ValueTracker(0.5)
        bold_fn = lambda t: 0.22 if t < 6.0 else 0.22 + 0.85 * hrf_curve(t, onset=6.0)
        live_bold = plot.live_curve(bold_fn, t_tr, color=GOLD, width=5.5)
        self.add(plot, live_bold, flow_bar, o2_bar, flow_lab, o2_lab)

        # On "gets busier", plain WHITE 'activity' pulse flashes in tissue (clear of signal meter & cap_top)
        self.at("gets busier")
        act_lab = T("activity", size=24, color=TEXT, weight=BOLD).move_to([2.1, 2.55, 0])
        self.play(
            FadeIn(act_lab),
            phase.animate.set_value(1.2),
            t_tr.animate.set_value(2.0),
            run_time=1.35,
            rate_func=linear,
        )

        # On "blood flow rises more than its oxygen use" — continuous motion bridging right up to "seconds later"
        self.at("blood flow rises")
        self.play(
            spread.animate(run_time=1.8).set_value(0.54),
            oversupply.animate(run_time=2.2).set_value(1.0),
            flow_h.animate(run_time=2.0).set_value(1.25),
            o2_h.animate(run_time=2.0).set_value(0.62),
            phase.animate.set_value(4.5),
            t_tr.animate.set_value(5.6),
            run_time=4.1,
            rate_func=linear,
        )

        # On "seconds later, oxygen-poor hemoglobin thins" — continuous motion bridging ALL THE WAY to "bold" (zero freeze!)
        self.at("seconds later")
        self.play(
            FadeOut(act_lab, run_time=0.6),
            disturb.animate(run_time=3.5).set_value(0.05),
            sig_level.animate(run_time=3.8).set_value(0.90),
            phase.animate.set_value(8.8),
            t_tr.animate.set_value(9.4),
            run_time=5.3,
            rate_func=linear,
        )

        # On "bold, signal rises" -> trace finishes climbing & matching brain patch brightens GOLD
        self.at("bold")
        self.play(
            phase.animate.set_value(11.0),
            t_tr.animate.set_value(11.8),
            brain.patch.animate.set_fill(GOLD, opacity=0.78).set_stroke(GOLD, opacity=1.0),
            run_time=2.0,
            rate_func=linear,
        )
        self.finish()


# ================================================================== S05 HS USES
def _mini_brain(center=ORIGIN, radius=1.15):
    pts = [[p[0] * radius * 0.72, p[1] * radius * 0.72, 0] for p in _brain_outline_pts(1.0, 1.2, 64, 0.04)]
    outer = Polygon(*pts, stroke_color=ICE, stroke_width=2.8, fill_color=ICE_DARK, fill_opacity=0.45).move_to(center)
    return outer


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        brain = brain_in_scanner(center=[-3.0, -0.25, 0], radius=2.15,
                                 show_contours=True, cortex_opacity=0.48,
                                 wm_opacity=0.40, patch_opacity=0.65)
        tag = scope_tag("schematic")
        self.add(badge, brain, tag)

        # 1. Radiologist: ICE BLUE slice with CRIMSON-outlined mass
        self.at("radiologists")
        mb1 = _mini_brain([2.8, 0.2, 0], radius=1.55)
        tumor = Circle(radius=0.34, stroke_color=CRIMSON, stroke_width=4.0,
                       fill_color=CRIMSON, fill_opacity=0.22).move_to([3.15, 0.45, 0])
        lbl1 = T("radiologist", size=30, color=TEXT, weight=BOLD).move_to([2.8, -1.75, 0])
        grp1 = VGroup(mb1, tumor, lbl1)
        self.play(FadeIn(grp1, shift=UP * 0.15), run_time=0.65)

        # 2. Neurosurgeon: slice with dashed WHITE route skirting a GOLD patch
        self.at("neurosurgeons")
        mb2 = _mini_brain([2.8, 0.2, 0], radius=1.55)
        gpatch = Ellipse(width=0.65, height=0.45, fill_color=GOLD, fill_opacity=0.72,
                         stroke_color=GOLD, stroke_width=2.0).move_to([3.15, 0.45, 0])
        route = DashedVMobject(
            VMobject().set_points_smoothly([
                [1.8, -0.5, 0], [2.4, -0.1, 0], [2.7, 0.9, 0], [3.5, 1.0, 0]
            ]),
            num_dashes=14, color=TEXT, stroke_width=3.6,
        )
        lbl2 = T("neurosurgeon", size=30, color=TEXT, weight=BOLD).move_to([2.8, -1.75, 0])
        grp2 = VGroup(mb2, gpatch, route, lbl2)
        self.play(swap(grp1, grp2, run_time=0.65))

        # 3. Neuroscientist: slice with linked GOLD patches beside stimulus screen icon
        self.at("neuroscientists")
        mb3 = _mini_brain([2.35, 0.2, 0], radius=1.45)
        p1 = Dot([2.0, 0.65, 0], radius=0.20, color=GOLD)
        p2 = Dot([2.75, 0.15, 0], radius=0.20, color=GOLD)
        link = DashedLine(p1.get_center(), p2.get_center(), color=TEXT, stroke_width=2.6, dash_length=0.1)
        screen = RoundedRectangle(corner_radius=0.08, width=1.15, height=0.78,
                                  stroke_color=TEXT, stroke_width=2.6, fill_color=BG, fill_opacity=0.9)
        screen.move_to([4.55, 0.25, 0])
        screen_bar = Line([4.25, 0.25, 0], [4.85, 0.25, 0], color=GOLD, stroke_width=3.5)
        lbl3 = T("neuroscientist", size=30, color=TEXT, weight=BOLD).move_to([3.1, -1.75, 0])
        grp3 = VGroup(mb3, link, p1, p2, screen, screen_bar, lbl3)
        self.play(swap(grp2, grp3, run_time=0.65))
        self.finish()


# ================================================================== S06 COL READOUT
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        brain = brain_in_scanner(center=[-3.6, -0.25, 0], radius=2.15,
                                 show_contours=True, cortex_opacity=0.45,
                                 wm_opacity=0.36, field_opacity=0.22)
        tag = scope_tag("schematic")
        self.add(badge, brain, tag)

        # Hop from High school to College on "to read fmri"
        self.at("to read fmri")
        hop_badge(self, badge, 1, 2, run_time=0.6)

        # Plot at right with GOLD live trace ALREADY moving (never an empty axes frame)
        P = Plot(box=(-0.4, 5.9, -1.85, 1.9), xr=(0, 14), yr=(0, 1.35),
                 xticks=[(0, "0"), (7, "7"), (14, "14")], yticks=[],
                 xlabel="time (schematic)", ylabel="BOLD signal",
                 color=GREY, size=22, label_size=24)
        rest_line = P.hline(0.30, label="rest level", color=TEXT, size=22, dashed=True)

        t_tr = ValueTracker(1.2)
        bold_fn = lambda t: 0.30 if t < 5.2 else 0.30 + 0.78 * hrf_curve(t, onset=5.2)
        live = P.live_curve(bold_fn, t_tr, color=GOLD, width=6.0)
        dot = P.dot(lambda: t_tr.get_value(), lambda: bold_fn(t_tr.get_value()),
                    color=GOLD, ring=TEXT, radius=0.10)

        # Patch brightness driven strictly by (BOLD - rest)
        patch_dyn = always_redraw(lambda: Ellipse(
            width=0.68 * brain.scale_f, height=0.52 * brain.scale_f,
            stroke_color=GOLD, stroke_width=2.4,
            stroke_opacity=float(np.clip((bold_fn(t_tr.get_value()) - 0.30) / 0.78, 0.15, 1.0)),
            fill_color=GOLD,
            fill_opacity=float(np.clip((bold_fn(t_tr.get_value()) - 0.30) / 0.78 * 0.85, 0.0, 0.85)),
        ).rotate(0.82 - PI / 2).move_to(brain.patch.get_center()))

        # Shaded gap between curve and rest line
        def make_gap():
            t1 = t_tr.get_value()
            if t1 <= 5.3:
                return VGroup()
            xs = np.linspace(5.2, t1, 30)
            upper = [P.pt(x, bold_fn(x)) for x in xs]
            lower = [P.pt(x, 0.30) for x in xs[::-1]]
            return Polygon(*upper, *lower, stroke_width=0, fill_color=GOLD, fill_opacity=0.22)

        gap_fill = always_redraw(make_gap)
        self.add(P, rest_line, gap_fill, live, dot, patch_dyn)

        self.at("during a task")
        task_bar = Line(P.pt(3.0, 1.24), P.pt(12.5, 1.24), color=TEXT, stroke_width=8.0)
        task_lab = T("task", size=22, color=TEXT, weight=BOLD).next_to(task_bar, UP, buff=0.08)
        self.play(FadeIn(task_bar), FadeIn(task_lab), t_tr.animate.set_value(5.0),
                  run_time=2.5, rate_func=linear)

        self.at("where it rises")
        gap_lab = T("task minus rest", size=22, color=GOLD).move_to(P.pt(9.6, 0.62))
        self.play(t_tr.animate.set_value(13.2), FadeIn(gap_lab), run_time=5.2, rate_func=linear)

        self.at("which nerve cell activity")
        q_chip = chip("?", color=TEXT, size=32, pad=0.14, fill_opacity=0.94)
        q_chip[0].set_fill(BG, opacity=0.95)
        q_chip.move_to(brain.patch.get_center() + UR * 1.45)
        q_tick = Line(brain.patch.get_center() + UR * 0.22, q_chip.get_corner(DL) + UR * 0.04,
                      color=TEXT, stroke_width=2.4)
        self.play(Create(q_tick), FadeIn(q_chip, scale=0.8), run_time=0.55)
        self.finish()


# ================================================================== S07 / S08 / S09 LOGOTHETIS
def _three_row_plot(show_bold_end="question"):
    """Shared builder for s07_col_predict, s08_pause, and s09_col_answer."""
    x0, x1 = -4.2, 5.6
    # Three aligned rows: input currents (top), output spikes (middle), BOLD (bottom)
    stim_box = Rectangle(width=(x1 - x0) * 0.62, height=4.75,
                         stroke_width=0, fill_color=TEXT, fill_opacity=0.08)
    stim_box.move_to([x0 + (x1 - x0) * 0.45, -0.05, 0])
    stim_lab = T("long stimulus", size=22, color=TEXT).next_to(stim_box, UP, buff=0.08)

    rows = VGroup()
    ys = [1.55, -0.05, -1.65]
    row_h = 0.95
    labels = [("input currents", TEAL), ("output spikes", GRAY_S), ("BOLD", GOLD)]
    for y, (txt, col) in zip(ys, labels):
        base = DashedLine([x0, y - 0.32, 0], [x1, y - 0.32, 0], color=TEXT, stroke_width=1.8, dash_length=0.12)
        lab = T(txt, size=24, color=col, weight=BOLD).move_to([x0 - 0.2, y, 0], aligned_edge=RIGHT)
        rows.add(VGroup(base, lab))

    # Time axis at bottom
    t_axis = Line([x0, -2.35, 0], [x1, -2.35, 0], color=GREY, stroke_width=2.5)
    t_lab = T("time", size=22, color=GREY).next_to(t_axis, RIGHT, buff=0.15)

    # Computed curves
    xs = np.linspace(x0, x1, 140)
    frac = (xs - x0) / (x1 - x0)

    # Input currents (TEAL): rises at 0.14, holds sustained plateau until 0.76
    in_y = np.array([
        ys[0] - 0.32 + (0.0 if f < 0.14 else 0.76 * (1 - np.exp(-(f - 0.14) / 0.03)) if f < 0.76 else 0.76 * np.exp(-(f - 0.76) / 0.05))
        for f in frac
    ])
    in_curve = VMobject(stroke_color=TEAL, stroke_width=5.0).set_points_as_corners(
        [[x, y, 0] for x, y in zip(xs, in_y)]
    )

    # Output spikes (GRAY_S): jumps at onset 0.14 then adapts back near rest
    sp_y = np.array([
        ys[1] - 0.32 + (0.0 if f < 0.14 else (0.78 * np.exp(-(f - 0.14) / 0.09) + 0.06) if f < 0.76 else 0.06 * np.exp(-(f - 0.76) / 0.04))
        for f in frac
    ])
    sp_curve = VMobject(stroke_color=GRAY_S, stroke_width=5.0).set_points_as_corners(
        [[x, y, 0] for x, y in zip(xs, sp_y)]
    )

    # BOLD (GOLD): delayed rise starting at 0.24, stops at '?' (f=0.44) in s07/s08
    cut = 0.44 if show_bold_end == "question" else 1.0
    xs_b = xs[frac <= cut]
    fb = frac[frac <= cut]
    b_y = np.array([
        ys[2] - 0.32 + (0.0 if f < 0.24 else 0.68 * (1 - np.exp(-((f - 0.24) / 0.11) ** 1.6)) if f < 0.84 else 0.68 * np.exp(-(f - 0.84) / 0.08))
        for f in fb
    ])
    b_curve = VMobject(stroke_color=GOLD, stroke_width=5.5).set_points_as_corners(
        [[x, y, 0] for x, y in zip(xs_b, b_y)]
    )

    g = VGroup(stim_box, stim_lab, rows, t_axis, t_lab)
    g.in_curve = in_curve
    g.sp_curve = sp_curve
    g.b_curve = b_curve
    g.q_pos = np.array([xs_b[-1], b_y[-1], 0]) if len(xs_b) else np.array([x0, ys[2], 0])
    g.ys = ys
    g.x0, g.x1 = x0, x1
    return g


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        brain = brain_in_scanner(center=[-2.6, -0.15, 0], radius=2.30,
                                 show_contours=True, cortex_opacity=0.48,
                                 wm_opacity=0.38, patch_opacity=0.68)
        tag = scope_tag("schematic")
        self.add(badge, brain, tag)

        # Begin lowering microelectrode early while Logothetis 2001 is introduced
        self.at("recorded")
        elec = Line(brain.patch.get_center() + UP * 1.65 + RIGHT * 0.55,
                    brain.patch.get_center(), color=TEXT, stroke_width=3.6)
        ctx_lab = T("monkey visual cortex\n(schematic)", size=26, color=TEXT).move_to([2.8, 0.35, 0])
        self.play(Create(elec), run_time=1.8)
        self.at("monkey visual cortex")
        self.play(FadeIn(ctx_lab), run_time=0.8)

        # Transform into full-size three-row schematic plot on "under a long stimulus"
        self.at("under a long stimulus")
        plot_g = _three_row_plot("question")
        self.play(
            FadeOut(brain), FadeOut(elec), FadeOut(ctx_lab),
            FadeIn(plot_g),
            run_time=1.0,
        )

        # Reveal input currents plateau
        self.at("input currents")
        self.play(Create(plot_g.in_curve), run_time=1.4)

        # Reveal output spikes rising then falling back
        self.at("output spikes")
        self.play(Create(plot_g.sp_curve), run_time=1.3)

        # BOLD rises after delay and stops at '?'
        q_mark = T("?", size=38, color=GOLD, weight=BOLD).next_to(plot_g.q_pos, RIGHT, buff=0.14)
        self.play(Create(plot_g.b_curve), FadeIn(q_mark), run_time=1.0)

        # Question card
        self.at("did bold follow")
        qc = question_card("Did BOLD follow input or output?", y=-3.12, color=GOLD, size=30)
        self.play(FadeIn(qc), run_time=0.55)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Did BOLD follow input or output?"
    CARD = {"y": -3.12, "color": GOLD, "size": 30}
    RING_AT = (6.0, -3.05, 0)
    SECONDS = 4.5

    def backdrop(self):
        badge = level_badge(2)
        p = _three_row_plot("question")
        q_mark = T("?", size=38, color=GOLD, weight=BOLD).next_to(p.q_pos, UP, buff=0.16)
        # Two faint dotted GOLD continuations from end of curve (clear of '?')
        p_hi = DashedVMobject(
            VMobject().set_points_smoothly([
                p.q_pos + RIGHT * 0.08,
                p.q_pos + RIGHT * 1.7 + UP * 0.18,
                p.q_pos + RIGHT * 3.8 + UP * 0.18,
            ]),
            num_dashes=16, color=GOLD, stroke_width=3.6,
        ).set_stroke(opacity=0.65)
        p_lo = DashedVMobject(
            VMobject().set_points_smoothly([
                p.q_pos + RIGHT * 0.08,
                p.q_pos + RIGHT * 1.7 + DOWN * 0.45,
                p.q_pos + RIGHT * 3.8 + DOWN * 0.55,
            ]),
            num_dashes=16, color=GOLD, stroke_width=3.6,
        ).set_stroke(opacity=0.65)
        l_hi = T("input", size=22, color=GOLD).next_to(p_hi, RIGHT, buff=0.12)
        l_lo = T("output", size=22, color=GOLD).next_to(p_lo, RIGHT, buff=0.12)
        return VGroup(badge, p, p.in_curve, p.sp_curve, p.b_curve, q_mark, p_hi, p_lo, l_hi, l_lo)


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        p = _three_row_plot("question")
        q_mark = T("?", size=38, color=GOLD, weight=BOLD).next_to(p.q_pos, RIGHT, buff=0.14)
        p_hi = DashedVMobject(
            VMobject().set_points_smoothly([
                p.q_pos,
                p.q_pos + RIGHT * 1.6 + UP * 0.16,
                p.q_pos + RIGHT * 3.8 + UP * 0.16,
            ]),
            num_dashes=16, color=GOLD, stroke_width=3.6,
        ).set_stroke(opacity=0.65)
        p_lo = DashedVMobject(
            VMobject().set_points_smoothly([
                p.q_pos,
                p.q_pos + RIGHT * 1.6 + DOWN * 0.45,
                p.q_pos + RIGHT * 3.8 + DOWN * 0.55,
            ]),
            num_dashes=16, color=GOLD, stroke_width=3.6,
        ).set_stroke(opacity=0.65)
        l_hi = T("input", size=22, color=GOLD).next_to(p_hi, RIGHT, buff=0.12)
        l_lo = T("output", size=22, color=GOLD).next_to(p_lo, RIGHT, buff=0.12)
        tag = scope_tag("schematic")
        self.add(badge, p, p.in_curve, p.sp_curve, p.b_curve, q_mark, p_hi, p_lo, l_hi, l_lo, tag)

        # Resolve GOLD BOLD curve onto sustained plateau
        p_full = _three_row_plot("full")
        sim_tag = T("similar sustained response", size=22, color=TEXT).move_to([2.8, 0.78, 0])
        self.play(
            FadeOut(q_mark), FadeOut(p_lo), FadeOut(l_lo), FadeOut(p_hi), FadeOut(l_hi),
            ReplacementTransform(p.b_curve, p_full.b_curve),
            p.sp_curve.animate.set_stroke(opacity=0.45),
            run_time=1.3,
        )
        self.play(FadeIn(sim_tag), run_time=0.5)

        self.at("so here")
        caveat = T("these sites, this experiment", size=24, color=TEXT).move_to([0.6, -3.05, 0])
        self.play(FadeIn(caveat), run_time=0.55)

        # Return to scanner with 'blood signal' and struck-through 'spike count'
        self.at("a bright patch is a blood signal")
        brain = brain_in_scanner(center=[-1.5, -0.15, 0], radius=2.35,
                                 show_contours=True, cortex_opacity=0.48,
                                 wm_opacity=0.38, patch_opacity=0.78)
        bs_lab = T("blood signal", size=30, color=GOLD, weight=BOLD).move_to([3.0, 0.5, 0])
        self.play(
            FadeOut(p), FadeOut(p.in_curve), FadeOut(p.sp_curve), FadeOut(p_full.b_curve),
            FadeOut(sim_tag), FadeOut(caveat),
            FadeIn(brain), FadeIn(bs_lab),
            run_time=0.9,
        )

        self.at("not a spike count")
        sc_lab = T("spike count", size=30, color=GRAY_S).move_to([3.0, -0.35, 0])
        strike = Line(sc_lab.get_left() + LEFT * 0.1, sc_lab.get_right() + RIGHT * 0.1,
                      color=CRIMSON, stroke_width=4.0)
        strike.layout_ok = True  # deliberate strikethrough asked for by script.json
        self.play(FadeIn(sc_lab), Create(strike), run_time=0.6)
        self.finish()


# ================================================================== S10 GRAD LIMITS
class S10GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        brain = brain_in_scanner(center=[-2.4, -0.15, 0], radius=2.25,
                                 show_contours=True, cortex_opacity=0.45,
                                 wm_opacity=0.35, patch_opacity=0.76)
        tag = scope_tag("schematic")
        self.add(badge, brain, tag)

        # Hop from College to Graduate on "what could fool"
        self.at("what could fool")
        hop_badge(self, badge, 2, 3, run_time=0.6)

        self.at("shows involvement")
        need_q = T("Is it needed?", size=30, color=TEXT, weight=BOLD).move_to([3.1, 1.3, 0])
        self.play(FadeIn(need_q), run_time=0.55)

        # Silence marker cleanly outside the white scanner ring with leader line to patch
        self.at("silence the region")
        sil_m = boxed_label("silence", color=TEXT, size=24, pad=0.14, fill_opacity=0.92)
        sil_m.box.set_fill(BG, opacity=0.95)
        sil_m.move_to(brain.patch.get_center() + RIGHT * 2.15 + UP * 0.55)
        sil_tick = Line(brain.patch.get_right() + RIGHT * 0.04, sil_m.get_left() + LEFT * 0.04,
                        color=TEXT, stroke_width=2.4)

        perf = ValueTracker(0.92)
        p_bg = Rectangle(width=0.55, height=2.2, stroke_color=TEXT, stroke_width=2.2, fill_opacity=0).move_to([2.6, -0.5, 0])
        p_fill = always_redraw(lambda: Rectangle(
            width=0.45, height=max(0.08, 2.1 * perf.get_value()),
            stroke_width=0, fill_color=GREEN_K if perf.get_value() > 0.6 else CRIMSON, fill_opacity=0.9
        ).move_to(p_bg.get_bottom() + UP * (0.05 + 1.05 * perf.get_value())))
        p_lab = T("task performance", size=24, color=TEXT).next_to(p_bg, DOWN, buff=0.16)
        self.play(Create(sil_tick), FadeIn(sil_m), FadeIn(p_bg), FadeIn(p_fill), FadeIn(p_lab), run_time=0.65)

        self.at("if the task suffers")
        may_lab = T("may be needed\n(this task)", size=26, color=GREEN_K, weight=BOLD).move_to([4.6, -0.5, 0])
        self.play(perf.animate.set_value(0.28), FadeIn(may_lab), run_time=1.0)

        # Dissolve -> two individual schematic slices sliding together into blurred average
        self.at("averaging brains")
        self.play(
            FadeOut(brain), FadeOut(need_q), FadeOut(sil_tick), FadeOut(sil_m),
            FadeOut(p_bg), FadeOut(p_fill), FadeOut(p_lab), FadeOut(may_lab),
            run_time=0.55,
        )

        # Person A & Person B
        sa = _mini_brain([-2.9, -0.1, 0], radius=1.95)
        pa = Ellipse(width=0.65, height=0.48, fill_color=GOLD, fill_opacity=0.72,
                     stroke_color=TEXT, stroke_width=2.4).move_to([-2.4, 0.55, 0])
        la = T("person A", size=26, color=TEXT).next_to(sa, DOWN, buff=0.22)
        ga = VGroup(sa, pa)

        sb = _mini_brain([2.9, -0.1, 0], radius=1.95)
        pb_solid = Ellipse(width=0.65, height=0.48, fill_color=GOLD, fill_opacity=0.72,
                           stroke_width=0).move_to([3.0, 0.05, 0])
        pb_dash = DashedVMobject(Ellipse(width=0.65, height=0.48).move_to([3.0, 0.05, 0]),
                                 num_dashes=16, color=TEXT, stroke_width=2.4)
        lb = T("person B", size=26, color=TEXT).next_to(sb, DOWN, buff=0.22)
        gb = VGroup(sb, pb_solid, pb_dash)

        self.play(FadeIn(ga), FadeIn(la), FadeIn(gb), FadeIn(lb), run_time=0.6)

        # Slide together into blurred average where patches genuinely smear into one overlapping blob
        avg_lab = T("average", size=26, color=TEXT).move_to([0.0, -2.2, 0])
        self.play(
            FadeOut(la), FadeOut(lb),
            ga.animate.shift(RIGHT * 2.9),
            gb.animate.shift(LEFT * 2.9),
            FadeIn(avg_lab),
            run_time=1.3,
            rate_func=smooth,
        )
        # Soft multi-layered blurred GOLD smear uniting both patch positions inside the dashed CRIMSON ring
        avg_blob = VGroup(
            Ellipse(width=1.42, height=1.22, fill_color=GOLD, fill_opacity=0.26, stroke_width=0).move_to([0.3, 0.30, 0]),
            Ellipse(width=1.18, height=1.00, fill_color=GOLD, fill_opacity=0.38, stroke_width=0).move_to([0.3, 0.30, 0]),
            Ellipse(width=0.92, height=0.76, fill_color=GOLD, fill_opacity=0.52, stroke_width=0).move_to([0.3, 0.30, 0]),
        )
        overlap_ring = DashedVMobject(
            Ellipse(width=1.50, height=1.30).move_to([0.3, 0.30, 0]),
            num_dashes=20, color=CRIMSON, stroke_width=4.0,
        )
        ov_lab = T("false overlap", size=26, color=CRIMSON, weight=BOLD).move_to([2.45, 1.05, 0])
        self.play(
            FadeIn(avg_blob),
            pa.animate.set_fill(opacity=0.28).set_stroke(opacity=0.35),
            pb_solid.animate.set_fill(opacity=0.28),
            pb_dash.animate.set_stroke(opacity=0.35),
            FadeIn(overlap_ring), FadeIn(ov_lab),
            run_time=0.55,
        )

        # Clear average labels & blur FIRST so nothing collides or lingers while pulling apart
        # Restore full patch opacity BEFORE shifting ga/gb so Manim never splits child transforms from parent shift
        self.at("mapping each person")
        self.play(
            FadeOut(overlap_ring), FadeOut(ov_lab), FadeOut(avg_blob), FadeOut(avg_lab),
            pa.animate.set_fill(opacity=0.78).set_stroke(opacity=1.0),
            pb_solid.animate.set_fill(opacity=0.78),
            pb_dash.animate.set_stroke(opacity=1.0),
            run_time=0.32,
        )

        # Pull back apart into sharp individual maps with WHITE internal region borders
        def make_white_borders(cx, cy):
            return VGroup(
                Line([cx, cy - 1.15, 0], [cx, cy + 1.15, 0], color=TEXT, stroke_width=2.0, stroke_opacity=0.88),
                Line([cx - 0.92, cy + 0.18, 0], [cx + 0.92, cy + 0.18, 0], color=TEXT, stroke_width=2.0, stroke_opacity=0.88),
                Line([cx - 0.65, cy - 0.52, 0], [cx + 0.72, cy - 0.32, 0], color=TEXT, stroke_width=1.8, stroke_opacity=0.78),
            )

        borders_a = make_white_borders(-2.9, -0.1)
        borders_b = make_white_borders(2.9, -0.1)
        red_lab = T("blur reduced", size=28, color=GREEN_K, weight=BOLD).move_to([0.0, -2.55, 0])
        self.play(
            ga.animate.shift(LEFT * 2.9),
            gb.animate.shift(RIGHT * 2.9),
            run_time=0.9,
            rate_func=smooth,
        )
        self.play(
            Create(borders_a), Create(borders_b),
            FadeIn(la), FadeIn(lb), FadeIn(red_lab),
            run_time=0.55,
        )
        self.finish()


# ================================================================== S11 GRAD SAMPLES
def _fit_ols(x, y):
    m, b = np.polyfit(x, y, 1)
    return float(m), float(b)


class S11GradSamples(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        corner_chip = chip("brain measure", color=GOLD, size=22, pad=0.14).move_to([4.6, 2.85, 0])
        tag = scope_tag("schematic")
        self.add(badge, corner_chip, tag)

        # Compute two genuine n=25 samples (same tiny true slope 0.08) that genuinely point opposite ways
        rng1 = np.random.default_rng(24)
        x1 = rng1.normal(0.0, 1.0, 25)
        y1 = 0.08 * x1 + rng1.normal(0.0, 1.0, 25)

        rng2 = np.random.default_rng(91)
        x2 = rng2.normal(0.0, 1.0, 25)
        y2 = 0.08 * x2 + rng2.normal(0.0, 1.0, 25)

        P1 = Plot(box=(-5.6, -0.7, -1.75, 1.25), xr=(-2.6, 2.6), yr=(-2.6, 2.6),
                  xticks=[], yticks=[], xlabel="brain measure", ylabel="behavior",
                  color=GREY, size=22, label_size=22)
        P2 = Plot(box=(0.7, 5.6, -1.75, 1.25), xr=(-2.6, 2.6), yr=(-2.6, 2.6),
                  xticks=[], yticks=[], xlabel="brain measure", ylabel="behavior",
                  color=GREY, size=22, label_size=22)

        t1 = T("25 people", size=24, color=TEXT, weight=BOLD).next_to(P1, UP, buff=0.15)
        t2 = T("25 people", size=24, color=TEXT, weight=BOLD).next_to(P2, UP, buff=0.15)
        d1 = VGroup(*[Dot(P1.pt(np.clip(a, -2.5, 2.5), np.clip(b, -2.5, 2.5)), radius=0.065, color=GOLD) for a, b in zip(x1, y1)])
        d2 = VGroup(*[Dot(P2.pt(np.clip(a, -2.5, 2.5), np.clip(b, -2.5, 2.5)), radius=0.065, color=GOLD) for a, b in zip(x2, y2)])

        self.play(Create(P1), Create(P2), FadeIn(t1), FadeIn(t2), run_time=1.0)
        self.play(FadeIn(d1, lag_ratio=0.10), FadeIn(d2, lag_ratio=0.10), run_time=3.2)

        # Opposite dashed CRIMSON OLS lines
        self.at("point opposite ways")
        m1, b1 = _fit_ols(x1, y1)
        m2, b2 = _fit_ols(x2, y2)
        ln1 = DashedLine(P1.pt(-2.2, m1 * -2.2 + b1), P1.pt(2.2, m1 * 2.2 + b1), color=CRIMSON, stroke_width=4.0)
        ln2 = DashedLine(P2.pt(-2.2, m2 * -2.2 + b2), P2.pt(2.2, m2 * 2.2 + b2), color=CRIMSON, stroke_width=4.0)
        self.play(Create(ln1), Create(ln2), run_time=0.85)

        # Replace with two large computed samples ("thousands") whose shallow lines match
        self.at("samples reach thousands")
        rng3, rng4 = np.random.default_rng(31), np.random.default_rng(41)
        xb1 = rng3.normal(0.0, 1.0, 220)
        yb1 = 0.14 * xb1 + rng3.normal(0.0, 0.9, 220)
        xb2 = rng4.normal(0.0, 1.0, 220)
        yb2 = 0.14 * xb2 + rng4.normal(0.0, 0.9, 220)
        mb1, bb1 = _fit_ols(xb1, yb1)
        mb2, bb2 = _fit_ols(xb2, yb2)
        bd1 = VGroup(*[Dot(P1.pt(np.clip(a, -2.5, 2.5), np.clip(b, -2.5, 2.5)), radius=0.032, color=GOLD, fill_opacity=0.6) for a, b in zip(xb1, yb1)])
        bd2 = VGroup(*[Dot(P2.pt(np.clip(a, -2.5, 2.5), np.clip(b, -2.5, 2.5)), radius=0.032, color=GOLD, fill_opacity=0.6) for a, b in zip(xb2, yb2)])
        bl1 = Line(P1.pt(-2.2, mb1 * -2.2 + bb1), P1.pt(2.2, mb1 * 2.2 + bb1), color=GREEN_K, stroke_width=4.5)
        bl2 = Line(P2.pt(-2.2, mb2 * -2.2 + bb2), P2.pt(2.2, mb2 * 2.2 + bb2), color=GREEN_K, stroke_width=4.5)
        nt1 = T("thousands", size=24, color=TEXT, weight=BOLD).next_to(P1, UP, buff=0.15)
        nt2 = T("thousands", size=24, color=TEXT, weight=BOLD).next_to(P2, UP, buff=0.15)

        self.play(
            FadeOut(d1), FadeOut(d2), FadeOut(ln1), FadeOut(ln2),
            swap(t1, nt1, run_time=0.5), swap(t2, nt2, run_time=0.5),
            FadeIn(bd1, lag_ratio=0.012), FadeIn(bd2, lag_ratio=0.012),
            run_time=2.2,
        )
        self.play(Create(bl1), Create(bl2), run_time=0.9)

        # Clear plots -> pin "chosen in advance" + "first result" -> "new people"
        self.at("decide what to test")
        self.play(
            FadeOut(P1), FadeOut(P2), FadeOut(nt1), FadeOut(nt2),
            FadeOut(bd1), FadeOut(bd2), FadeOut(bl1), FadeOut(bl2),
            FadeOut(corner_chip),
            run_time=0.5,
        )
        pin_dot = Dot([-3.6, 0.3, 0], radius=0.16, color=TEXT)
        pin_ring = Circle(radius=0.34, stroke_color=TEXT, stroke_width=2.8).move_to(pin_dot)
        pin_lab = T("chosen in advance", size=26, color=TEXT, weight=BOLD).next_to(pin_ring, DOWN, buff=0.22)
        self.play(FadeIn(pin_dot), Create(pin_ring), FadeIn(pin_lab), run_time=0.65)

        self.at("check predictions")
        b1_box = boxed_label("first result", color=GOLD, size=26, box=(2.5, 1.0)).move_to([-0.25, 0.3, 0])
        b2_box = boxed_label("new people", color=TEXT, size=26, box=(2.5, 1.0)).move_to([4.15, 0.3, 0])
        arr = Arrow(b1_box.get_right() + RIGHT * 0.1, b2_box.get_left() + LEFT * 0.1,
                    buff=0.05, color=TEXT, stroke_width=3.2)
        hold_lab = T("Does it hold?", size=24, color=TEXT).next_to(arr, UP, buff=0.62)
        new_bar = Rectangle(width=1.4, height=0.14, fill_color=GOLD, fill_opacity=0.8, stroke_width=0).next_to(b2_box, DOWN, buff=0.18)
        self.play(FadeIn(b1_box), FadeIn(b2_box), GrowArrow(arr), FadeIn(hold_lab), run_time=0.95)
        self.play(GrowFromEdge(new_bar, LEFT), run_time=0.8)
        self.finish()


# ================================================================== S12 GRAD ENABLED
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        brain = brain_in_scanner(center=[-2.9, -0.2, 0], radius=2.25,
                                 show_contours=True, cortex_opacity=0.45,
                                 wm_opacity=0.36, patch_opacity=0.55)
        tag = scope_tag("schematic")
        self.add(badge, brain, tag)

        # 1. Brain atlas
        self.at("brain atlases")
        atlas = VGroup()
        base = _mini_brain([2.8, 0.25, 0], radius=1.6)
        div1 = Line([2.8, -1.0, 0], [2.8, 1.5, 0], color=TEXT, stroke_width=2.2)
        div2 = Line([1.75, 0.25, 0], [3.85, 0.25, 0], color=TEXT, stroke_width=2.2)
        div3 = Line([2.0, 0.9, 0], [3.6, -0.4, 0], color=TEXT, stroke_width=2.2)
        lbl1 = T("brain atlas", size=28, color=ICE, weight=BOLD).move_to([2.8, -1.75, 0])
        atlas.add(base, div1, div2, div3, lbl1)
        self.play(FadeIn(atlas, shift=UP * 0.12), run_time=0.6)

        # 2. Resting-state connectivity (two GOLD patches with coupled live traces)
        self.at("resting state")
        p1 = Dot([1.85, 0.9, 0], radius=0.22, color=GOLD)
        p2 = Dot([3.75, 0.9, 0], radius=0.22, color=GOLD)
        conn = DashedLine(p1.get_right(), p2.get_left(), color=TEXT, stroke_width=2.8, dash_length=0.12)
        ph = ValueTracker(0.0)
        xs = np.linspace(1.75, 3.85, 45)
        tr1 = always_redraw(lambda: VMobject(stroke_color=GOLD, stroke_width=3.5).set_points_as_corners([
            [x, -0.25 + 0.24 * np.sin(2.5 * x - ph.get_value()), 0] for x in xs
        ]))
        tr2 = always_redraw(lambda: VMobject(stroke_color=GOLD, stroke_width=3.5).set_points_as_corners([
            [x, -0.85 + 0.24 * np.sin(2.5 * x - ph.get_value() + 0.2), 0] for x in xs
        ]))
        lbl2 = T("resting-state connectivity", size=26, color=GOLD, weight=BOLD).move_to([2.8, -1.75, 0])
        grp2 = VGroup(p1, p2, conn, tr1, tr2, lbl2)
        self.play(FadeOut(atlas), FadeIn(p1), FadeIn(p2), FadeIn(conn), FadeIn(lbl2), run_time=0.5)
        self.add(tr1, tr2)
        self.play(ph.animate.set_value(3.6), run_time=1.8, rate_func=linear)

        # 3. Language networks
        self.at("language networks")
        self.remove(tr1, tr2)
        mb3 = _mini_brain([2.8, 0.25, 0], radius=1.6)
        lp1 = Ellipse(width=0.62, height=0.45, fill_color=GOLD, fill_opacity=0.8,
                      stroke_color=TEXT, stroke_width=2.6).move_to([2.25, 0.72, 0])
        lp2 = Ellipse(width=0.62, height=0.45, fill_color=GOLD, fill_opacity=0.8,
                      stroke_color=TEXT, stroke_width=2.6).move_to([3.35, -0.22, 0])
        lbl3 = T("language networks", size=28, color=GOLD, weight=BOLD).move_to([2.8, -1.75, 0])
        grp3 = VGroup(mb3, lp1, lp2, lbl3)
        self.play(FadeOut(p1), FadeOut(p2), FadeOut(conn), FadeOut(lbl2), FadeIn(grp3), run_time=0.6)
        self.finish()


# ================================================================== S13 CLOSE
class S13Close(SpokenScene):
    def construct(self):
        # Full HopLadder at frame left (here = Graduate = 3)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-6.05,
            y_bottom=-2.45,
            spacing=1.24,
            text_w=6.35,
            hex_h=0.62,
            level_size=22,
            title_size=22,
            note_size=22,
        )
        brain = brain_in_scanner(center=[3.4, -0.1, 0], radius=2.10,
                                 show_contours=False, cortex_opacity=0.14,
                                 wm_opacity=0.0, field_opacity=0.22)
        tag = scope_tag("schematic")
        self.add(lad, brain, tag)

        # Rung 0 on "mri" (scene start)
        self.at("mri")
        self.play(FadeIn(lad.fill(0, "Streets for structure, trucks for activity")), run_time=0.55)

        # Rung 1 + ICE BLUE contours on "maps"
        self.at("maps")
        self.play(
            FadeIn(lad.fill(1, "Tissue by hydrogen, activity by oxygen")),
            Create(brain.contours[0]), Create(brain.contours[1]),
            brain.cortex.animate.set_fill(ICE_DARK, opacity=0.45),
            brain.wm.animate.set_fill(ICE, opacity=0.38),
            run_time=1.0,
        )

        # Rung 2 + small capillary inset with live flowing RED/PURPLE discs on "tracks"
        self.at("tracks")
        cap_cx, cap_cy = 3.4, -2.65
        cap_w, cap_h = 2.2, 0.72
        cap_bg = RoundedRectangle(corner_radius=0.1, width=cap_w, height=cap_h,
                                  stroke_color=TEXT, stroke_width=2.2,
                                  fill_color=BG, fill_opacity=0.95).move_to([cap_cx, cap_cy, 0])
        cap_bg.set_z_index(1)
        cap_phase = ValueTracker(0.0)
        cap_purple_op = ValueTracker(0.95)

        def make_cap_dots():
            x0, x1 = cap_cx - cap_w / 2 + 0.28, cap_cx + cap_w / 2 - 0.28
            span = x1 - x0
            ph = cap_phase.get_value()
            p_op = cap_purple_op.get_value()
            grp = VGroup()
            for i in range(5):
                x = x0 + ((i * (span / 5.0) + ph) % span)
                y = cap_cy + (0.09 if i % 2 == 0 else -0.09)
                is_p = (i == 4)
                dot = Ellipse(
                    width=0.28, height=0.15,
                    fill_color=(PURPLE if is_p else RED_B),
                    fill_opacity=(p_op if is_p else 0.95),
                    stroke_color=TEXT, stroke_width=0.6,
                ).move_to([x, y, 0])
                dot.set_z_index(2)
                grp.add(dot)
            grp.set_z_index(2)
            return grp

        cap_dots = always_redraw(make_cap_dots)
        self.add(cap_bg, cap_dots)
        self.play(
            FadeIn(lad.fill(2, "BOLD followed input more than spikes")),
            cap_phase.animate.set_value(0.55),
            run_time=0.85,
            rate_func=linear,
        )

        # Rung 3 + delayed GOLD BOLD patch holds on "indirectly" as PURPLE thins
        self.at("indirectly")
        self.play(
            FadeIn(lad.fill(3, "Test need, map individuals, replicate")),
            cap_phase.animate.set_value(1.35),
            cap_purple_op.animate.set_value(0.28),
            brain.patch.animate.set_fill(GOLD, opacity=0.82).set_stroke(GOLD, opacity=1.0),
            run_time=0.85,
            rate_func=linear,
        )
        self.finish()


# ================================================================== S14 END
class S14End(EndCard):
    LINE = "MRI maps the brain's structure, and fMRI\ntracks its activity indirectly, through blood oxygen."
