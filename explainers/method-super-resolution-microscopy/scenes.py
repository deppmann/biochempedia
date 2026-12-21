"""Super-Resolution Microscopy, Seeing Past Light's Blur — STEMhop Ladder Film.

COLOUR MAP (one colour per concept for the entire film):
- TEAL (#3FB8C0)         = real proteins
- GREEN (#83C167)        = emitted light, blurs, photons (and pass checkmarks)
- WHITE (#FFFFFF)        = estimated centers, crosshairs, uncertainty rings, resolved dots
- VIOLET (#B070FF)       = switch-on activation flash
- ORANGE (#FF8C32)       = STED donut ring beam
- RED (#FC6255)          = errors, warnings, background haze, fake clusters (and fail X)
- GOLD (#D4A843)         = current ladder rung & ordered-membrane lipid probe
- DARK_TAG (#586070)     = dark fluorescent tag ready to switch on
- BLEACHED (#7A8290)     = hollow dim dashed outline for bleached / switched-off tag
- MEMB_FILL (#1C2B3A)    = schematic cell membrane band (edge #52708C)

WORLD CARRIED ACROSS THE FILM:
A dark horizontal schematic cell membrane band carrying tiny TEAL proteins with switchable tags.
Two proteins spaced 50 nm apart open the film as one merged GREEN smudge, return in the zoomed
College calculation (drawn to scale: 50 nm gap, 100 nm sigma, 10 nm uncertainty radius), and
return resolved at frame right in the closing ladder recap.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
- s00_g7_hook       : Lens outline drops in; two 2D Gaussian GREEN blurs expand from the two 50 nm
                      TEAL proteins and merge into one smudge; '?' chip pops beside the smudge.
- s02_g7_analogy    : Dark bulb sign (20 bulbs in a ring) lights all together into one blurred ring,
                      zoom box magnifies the blur without splitting it, then sparse triplets flash
                      (seeded RNG) while crosshairs record WHITE dots and a round counter ticks to 2,400.
- s03_hs_switch     : Hex hops Grade 7 -> High school; neighboring tags turn on with expanding GREEN
                      wave ripples and overlapping blurs (diffraction limit brace), go dark GRAY,
                      then a VIOLET sweep turns on 3 isolated non-overlapping blurs.
- s04_hs_routes     : Crosshairs mark the 3 blur centers; those tags bleach to hollow dashed outlines;
                      rapid seeded VIOLET rounds build a WHITE-dot PALM/STORM map; then an ORANGE
                      STED donut beam trims a wide GREEN spot to a tiny center and scans across two
                      neighboring TEAL proteins one at a time.
- s05_hs_uses       : Resolved WHITE-dot map slides up; three schematic examples animate in per clause
                      (protein clusters, synapse cleft dots, hexagonal viral shell assembling).
- s06_col_readout   : Hex hops High school -> College; photons drawn from a 2D Gaussian land across
                      one lone blur (with 1-sigma intensity profile and brace) while a live counter
                      climbs 1 -> 100 and a dashed WHITE circle shrinks as r_sigma / sqrt(photons).
- s07_col_predict   : To-scale 50 nm protein pair; lone 100 nm sigma GREEN blur washes over the dark
                      second tag; photon counter settles at 100; formula and predict question appear.
- s09_col_answer    : Computed steps sqrt(100)=10 and 100/10=10 nm animate the WHITE ring down to
                      10 nm (1/5 of the 50 nm bar); first tag bleaches, VIOLET flash lights second
                      tag, its ring shrinks to 10 nm, leaving both proteins separated.
- s10_grad_limits   : Hex hops College -> Graduate; four failure modes transform the lone blur in
                      sequence: RED background haze widens ring, coarse pixel grid bins the blur and
                      widens ring, dense overlapping blurs misplace a RED crosshair, and one tag blinks
                      3 times to drop a RED-ringed fake cluster.
- s11_grad_controls : Three controls build large at center then shrink to left status tiles: untagged
                      patch (clean checkmark -> RED haze X), live vs fixed (matching -> fixed clumps),
                      and lone tags on glass (1 dot each checkmark vs repeat-blink X).
- s12_grad_enabled  : Three nanoscale biology examples animate in per clause: GOLD lipid dots gather
                      around a TEAL receptor cluster, a TEAL dot tracks along a dotted path, and a
                      protein complex ring assembles.
- s13_close         : Corner badge expands into full HopLadder filling rungs on each cue; at right,
                      the hook's merged GREEN smudge splits cleanly into two resolved TEAL proteins.
"""

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Film palette
VIOLET = "#B070FF"
ORANGE = "#FF8C32"
DARK_TAG = "#586070"
BLEACHED = "#8892A2"
MEMB_FILL = "#1C2B3A"
MEMB_EDGE = "#52708C"
GLASS_FILL = "#2B3342"
GLASS_EDGE = "#7D889D"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Shared builders
def level_badge(level_idx):
    """Mini hop ladder inside x -6.3..-3.6, y 1.7..3.5. Same size and place in every spoken scene
    after the title card and predict pause."""
    x_lad = -6.0
    half = 0.17
    y_bot = 1.98
    sp = 0.34
    top_y = y_bot + 3 * sp
    rails = VGroup(
        Line([x_lad - half, y_bot - 0.12, 0], [x_lad - half, top_y + 0.24, 0], color=TEXT, stroke_width=2.6),
        Line([x_lad + half, y_bot - 0.12, 0], [x_lad + half, top_y + 0.24, 0], color=TEXT, stroke_width=2.6),
    )
    rungs = VGroup(*[
        Line([x_lad - half, y_bot + i * sp, 0], [x_lad + half, y_bot + i * sp, 0], color=TEXT, stroke_width=3.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line([x_lad - half * 0.85, y_bot + level_idx * sp, 0],
                [x_lad + half * 0.85, y_bot + level_idx * sp, 0],
                color=GOLD, stroke_width=3.8)
    gold.layout_ok = True

    hx = hex_mascot(0.32)
    hx.move_to([x_lad, y_bot + level_idx * sp + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_idx], size=30, color=GOLD, weight=BOLD)
    fit(label, max_w=2.05)
    label.move_to([x_lad + half + 0.22, (y_bot + top_y) / 2, 0], aligned_edge=LEFT)
    label.layout_ok = True

    g = VGroup(rails, rungs, gold, hx, label)
    g.gold = gold
    g.hex = hx
    g.label = label
    g.x_lad = x_lad
    g.y_bot = y_bot
    g.sp = sp
    g.level_idx = level_idx
    g.rung_y = lambda i: y_bot + i * sp
    g.stand = lambda i: np.array([x_lad, y_bot + i * sp + hx.height / 2 + 0.03, 0])
    return g


def hop_badge(scene, badge, new_idx, run_time=0.6):
    """Hop Hex up one rung on the badge, move gold, and swap the level name cleanly."""
    up = new_idx > badge.level_idx
    new_label = T(LEVEL_NAMES[new_idx], size=30, color=GOLD, weight=BOLD)
    fit(new_label, max_w=2.05)
    new_label.move_to(badge.label.get_left(), aligned_edge=LEFT)
    new_label.layout_ok = True
    badge.level_idx = new_idx
    scene.play(
        badge.hex.animate(path_arc=(-1.0 if up else 1.0)).move_to(badge.stand(new_idx)),
        badge.gold.animate.move_to([badge.x_lad, badge.rung_y(new_idx), 0]),
        swap(badge.label, new_label, run_time=run_time),
        run_time=run_time,
    )
    badge.label = new_label
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)


def membrane_band(y_center=-0.65, height=1.85, width=12.4, x_center=0.0):
    """Schematic dark cell membrane bilayer band with clear edge contrast."""
    rect = RoundedRectangle(
        corner_radius=0.14, width=width, height=height,
        fill_color=MEMB_FILL, fill_opacity=0.98,
        stroke_color=MEMB_EDGE, stroke_width=3.2,
    ).move_to([x_center, y_center, 0])
    top_line = Line(
        [x_center - width / 2 + 0.12, y_center + height / 2 - 0.18, 0],
        [x_center + width / 2 - 0.12, y_center + height / 2 - 0.18, 0],
        color=MEMB_EDGE, stroke_width=2.0, stroke_opacity=0.75,
    )
    bot_line = Line(
        [x_center - width / 2 + 0.12, y_center - height / 2 + 0.18, 0],
        [x_center + width / 2 - 0.12, y_center - height / 2 + 0.18, 0],
        color=MEMB_EDGE, stroke_width=2.0, stroke_opacity=0.75,
    )
    for m in (rect, top_line, bot_line):
        m.layout_ok = True
    return VGroup(rect, top_line, bot_line)


def protein_dot(pos, r=0.12, color=TEAL):
    d = Dot(pos, radius=r, color=color, stroke_color=TEXT, stroke_width=1.4)
    d.layout_ok = True
    return d


def tag_dark(pos, r=0.17):
    """Solid dark GRAY fluorescent tag ready to switch on."""
    c = Circle(radius=r, color=BLEACHED, stroke_width=2.6, fill_color=DARK_TAG, fill_opacity=0.98).move_to(pos)
    c.layout_ok = True
    return c


def tag_bleached(pos, r=0.17):
    """Hollow dim dashed outline: bleached or switched-off tag."""
    c = DashedVMobject(Circle(radius=r, color=BLEACHED, stroke_width=2.4).move_to(pos), num_dashes=8, dashed_ratio=0.55)
    c.layout_ok = True
    return c


def blur_disc(pos, sigma=0.7, max_opacity=0.92, color=GREEN, n_layers=8):
    """Gaussian-profile layered soft blur disc (computed from exp(-r^2 / (2 sigma^2)))."""
    g = VGroup()
    r_max = 2.15 * sigma
    for k in range(n_layers, 0, -1):
        frac = k / n_layers
        r = r_max * frac
        op = max_opacity * float(np.exp(-0.5 * (frac * 1.85) ** 2)) * 0.48
        c = Circle(radius=r, fill_color=color, fill_opacity=min(0.95, op), stroke_width=0).move_to(pos)
        c.layout_ok = True
        g.add(c)
    core = Dot(pos, radius=max(0.055, 0.15 * sigma), color=color).set_opacity(min(1.0, max_opacity))
    core.layout_ok = True
    g.add(core)
    return g


def donut_beam(pos, r_inner=0.26, r_outer=1.18, color=ORANGE, n_layers=8):
    """STED donut-shaped ring beam with a true dark zero-intensity center."""
    g = VGroup()
    for k in range(n_layers):
        t = k / max(1, n_layers - 1)
        r0 = r_inner + (r_outer - r_inner) * (t * 0.62)
        r1 = r_outer - (r_outer - r_inner) * (t * 0.35)
        if r1 <= r0 + 0.02:
            continue
        op = 0.28 * float(np.sin(np.pi * (0.15 + 0.7 * t)))
        ring = Annulus(inner_radius=r0, outer_radius=r1, fill_color=color, fill_opacity=op, stroke_width=0).move_to(pos)
        ring.layout_ok = True
        g.add(ring)
    rim = Annulus(inner_radius=r_inner, outer_radius=r_inner + 0.07, fill_color=color, fill_opacity=0.92, stroke_width=0).move_to(pos)
    rim.layout_ok = True
    g.add(rim)
    return g


def crosshair(pos, size=0.25, color=WHITE, stroke_width=3.0):
    p = np.array(pos, dtype=float)
    h = Line(p + LEFT * size, p + RIGHT * size, color=color, stroke_width=stroke_width)
    v = Line(p + DOWN * size, p + UP * size, color=color, stroke_width=stroke_width)
    g = VGroup(h, v)
    g.layout_ok = True
    return g


def uncertainty_ring(pos, radius, color=WHITE, stroke_width=3.4):
    r = max(0.05, float(radius))
    n_dash = max(10, int(24 * r))
    c = DashedVMobject(Circle(radius=r, color=color, stroke_width=stroke_width).move_to(pos),
                       num_dashes=n_dash, dashed_ratio=0.58)
    c.layout_ok = True
    return c


def brace_h(x0, x1, y, label_text, color=TEXT, size=26, above=False, tick=0.14):
    ln = Line([x0, y, 0], [x1, y, 0], color=color, stroke_width=3.0)
    t0 = Line([x0, y - tick, 0], [x0, y + tick, 0], color=color, stroke_width=3.0)
    t1 = Line([x1, y - tick, 0], [x1, y + tick, 0], color=color, stroke_width=3.0)
    lab = T(label_text, size=size, color=color)
    direction = UP if above else DOWN
    lab.next_to(ln, direction, buff=0.18)
    for m in (ln, t0, t1):
        m.layout_ok = True
    return VGroup(ln, t0, t1, lab)


def check_mark(pos, size=0.5, color=GREEN):
    p = np.array(pos, dtype=float)
    pts = [p + LEFT * size * 0.55 + UP * size * 0.02,
           p + LEFT * size * 0.12 + DOWN * size * 0.42,
           p + RIGHT * size * 0.6 + UP * size * 0.44]
    m = VMobject(stroke_color=color, stroke_width=6.5).set_points_as_corners(pts)
    m.set_cap_style(CapStyleType.ROUND)
    m.layout_ok = True
    return m


def x_mark(pos, size=0.46, color=RED):
    p = np.array(pos, dtype=float)
    d = size * 0.48
    l1 = Line(p + UL * d, p + DR * d, color=color, stroke_width=6.5)
    l2 = Line(p + DL * d, p + UR * d, color=color, stroke_width=6.5)
    for l in (l1, l2):
        l.set_cap_style(CapStyleType.ROUND)
        l.layout_ok = True
    return VGroup(l1, l2)


def lens_outline(center=(0, 1.85, 0), width=5.2):
    c = np.array(center, dtype=float)
    lens = ArcBetweenPoints(c + LEFT * width / 2, c + RIGHT * width / 2, angle=0.40, color=TEXT, stroke_width=3.5)
    lens_b = ArcBetweenPoints(c + RIGHT * width / 2, c + LEFT * width / 2, angle=0.40, color=TEXT, stroke_width=3.5)
    barrel = VGroup(
        Line(c + LEFT * (width / 2 - 0.4) + UP * 0.36, c + LEFT * (width / 2 - 0.4) + UP * 1.15, color=TEXT, stroke_width=2.8),
        Line(c + RIGHT * (width / 2 - 0.4) + UP * 0.36, c + RIGHT * (width / 2 - 0.4) + UP * 1.15, color=TEXT, stroke_width=2.8),
    )
    g = VGroup(lens, lens_b, barrel)
    g.layout_ok = True
    return g


# ------------------------------------------------------------------ Shared geometry for s07/s08/s09
# Membrane sits cleanly in the LEFT half (x -6.1..+0.4), leaving x +0.9..+6.2 clear for formula & steps!
SCALE_NM = 0.017          # 50 nm = 0.85 scene units; 100 nm = 1.70 units; 10 nm = 0.17 units
PRED_Y = -0.55
PRED_X1 = -3.15
PRED_X2 = PRED_X1 + 50.0 * SCALE_NM   # -2.30
PRED_SIGMA_UNITS = 100.0 * SCALE_NM   # 1.70


def predict_backdrop():
    """Rebuilt identically in S07ColPredict, S08Pause, and S09ColAnswer."""
    memb = membrane_band(y_center=PRED_Y, height=1.85, width=6.4, x_center=-2.85)
    p1 = protein_dot([PRED_X1, PRED_Y, 0], r=0.12, color=TEAL)
    p2 = protein_dot([PRED_X2, PRED_Y, 0], r=0.12, color=TEAL)
    dark2 = tag_dark([PRED_X2, PRED_Y, 0], r=0.18)
    blur1 = blur_disc([PRED_X1, PRED_Y, 0], sigma=PRED_SIGMA_UNITS * 0.56, max_opacity=0.88, color=GREEN, n_layers=8)
    sigma_brace = brace_h(PRED_X1, PRED_X1 + PRED_SIGMA_UNITS, PRED_Y + 1.25, "100 nm", color=GREEN, size=26, above=True)
    gap_brace = brace_h(PRED_X1, PRED_X2, PRED_Y - 1.25, "50 nm", color=TEAL, size=26, above=False)
    formula = VGroup(
        T("center uncertainty ≈", size=28, color=WHITE),
        T("standard deviation ÷ √photons", size=26, color=GREEN),
    ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([3.55, 2.25, 0])
    photons_lbl = M("100 photons", size=32, color=GREEN).move_to([3.55, 1.05, 0])
    rng = np.random.default_rng(100)
    dots = VGroup()
    pts = rng.normal(loc=0.0, scale=PRED_SIGMA_UNITS * 0.34, size=(52, 2))
    for dx, dy in pts:
        d = Dot([PRED_X1 + dx, PRED_Y + dy, 0], radius=0.036, color=GREEN).set_opacity(0.95)
        d.layout_ok = True
        dots.add(d)
    return VGroup(memb, blur1, dots, p1, p2, dark2, sigma_brace, gap_brace, formula, photons_lbl)


# ------------------------------------------------------------------ Scenes
class S00G7Hook(NarratedScene):
    """Hook: two TEAL proteins 50 nm apart merge into one GREEN smudge through a lens. No badge."""
    def construct(self):
        self.add(scope_tag("schematic"))
        memb = membrane_band(y_center=-0.7, height=1.95, width=12.4)
        p1 = protein_dot([-0.42, -0.7, 0], r=0.14, color=TEAL)
        p2 = protein_dot([0.42, -0.7, 0], r=0.14, color=TEAL)
        gap = brace_h(-0.42, 0.42, -2.02, "50 nm", color=TEAL, size=28, above=False)

        self.play(FadeIn(memb), run_time=0.6)
        self.play(FadeIn(p1, scale=1.5), FadeIn(p2, scale=1.5), run_time=0.8)
        self.play(FadeIn(gap), run_time=0.7)

        # Lens drops in above while blurs expand smoothly across the sentence
        lens = lens_outline(center=(0, 1.85, 0), width=5.4)
        self.wait(max(0.1, 3.6 - self.elapsed()))
        self.play(FadeIn(lens, shift=DOWN * 0.4), run_time=0.65)

        spread = ValueTracker(0.18)
        def make_blurs():
            s = spread.get_value()
            b1 = blur_disc([-0.42, -0.7, 0], sigma=s, max_opacity=0.88, color=GREEN, n_layers=7)
            b2 = blur_disc([0.42, -0.7, 0], sigma=s, max_opacity=0.88, color=GREEN, n_layers=7)
            return VGroup(b1, b2, p1.copy().set_opacity(0.98), p2.copy().set_opacity(0.98))

        blurs = always_redraw(make_blurs)
        self.add(blurs)
        self.play(spread.animate.set_value(1.08), run_time=2.5, rate_func=smooth)

        self.wait(max(0.05, 7.3 - self.elapsed()))
        q_chip = chip("?", color=GOLD, size=50, pad=0.3).move_to([3.1, 0.95, 0])
        self.play(FadeIn(q_chip, scale=1.25), run_time=0.55)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Super-Resolution Microscopy, Seeing Past Light's Blur"


class S02G7Analogy(SpokenScene):
    """Dark bulb sign analogy: all on -> zoomed blur -> sparse flashes + counter -> crisp ring."""
    def construct(self):
        badge = level_badge(0)
        self.add(badge, scope_tag("schematic"))

        old_smudge = VGroup(
            blur_disc([-0.25, -0.65, 0], sigma=0.82, max_opacity=0.84, color=GREEN, n_layers=6),
            protein_dot([-0.42, -0.65, 0], r=0.1, color=TEAL),
            protein_dot([0.42, -0.65, 0], r=0.1, color=TEAL),
        )
        self.add(old_smudge)

        # Larger dark bulb sign (20 bulbs in a crisp geometric ring)
        sign_c = np.array([-0.15, -0.45, 0.0])
        sign_bg = RoundedRectangle(
            corner_radius=0.22, width=6.4, height=4.9,
            fill_color="#141A24", fill_opacity=0.98, stroke_color=MEMB_EDGE, stroke_width=3.6
        ).move_to(sign_c)
        sign_bg.layout_ok = True

        n_bulbs = 20
        ring_r = 1.72
        bulb_pts = [sign_c + ring_r * np.array([np.cos(2 * np.pi * i / n_bulbs), np.sin(2 * np.pi * i / n_bulbs), 0])
                    for i in range(n_bulbs)]
        dark_bulbs = VGroup(*[tag_dark(p, r=0.16) for p in bulb_pts])
        sign_group = VGroup(sign_bg, dark_bulbs)

        self.at("super")
        title_lbl = T("Super-Resolution Microscopy", size=34, color=TEXT, weight=BOLD).move_to([0.9, 2.75, 0])
        self.play(
            old_smudge.animate.scale(0.35).move_to([-4.6, -1.6, 0]).set_opacity(0.0),
            FadeIn(sign_group, shift=LEFT * 0.45),
            FadeIn(title_lbl, shift=DOWN * 0.12),
            run_time=1.1,
        )
        self.remove(old_smudge)

        self.at("picture a dark")
        self.play(dark_bulbs.animate.set_stroke(TEXT, width=2.4), run_time=0.8)

        self.at("lit together")
        all_halos = VGroup(*[blur_disc(p, sigma=0.56, max_opacity=0.78, color=GREEN, n_layers=5) for p in bulb_pts])
        self.play(FadeIn(all_halos), run_time=0.95)

        self.at("zooming just enlarges")
        zoom_src = Square(side_length=1.45, color=GOLD, stroke_width=3.2).move_to(sign_c + RIGHT * ring_r)
        zoom_src.layout_ok = True
        box_c = np.array([4.65, -0.45, 0.0])
        box_w, box_h = 2.7, 2.7
        zoom_box = RoundedRectangle(
            corner_radius=0.16, width=box_w, height=box_h,
            fill_color="#141A24", fill_opacity=0.98, stroke_color=GOLD, stroke_width=3.2
        ).move_to(box_c)
        zoom_box.layout_ok = True
        # Magnify the actual merged blurred arc inside zoom_src (no single centered bullseye)
        z_scale = box_w / 1.45
        src_c = sign_c + RIGHT * ring_r
        z_clip = RoundedRectangle(corner_radius=0.13, width=box_w - 0.12, height=box_h - 0.12).move_to(box_c)
        arc_c = box_c + (sign_c - src_c) * z_scale
        arc_r = ring_r * z_scale
        # Exact angle half-span where the magnified ring enters/exits zoom_box
        half_ang = float(np.arcsin(min(0.99, (box_h * 0.56) / arc_r)))
        zoom_blur = VGroup()
        for half_w, op in [(0.62, 0.14), (0.48, 0.20), (0.36, 0.28), (0.25, 0.36), (0.14, 0.44)]:
            band = AnnularSector(
                inner_radius=arc_r - half_w, outer_radius=arc_r + half_w,
                angle=2 * half_ang, start_angle=-half_ang,
                arc_center=arc_c, fill_color=GREEN, fill_opacity=op, stroke_width=0,
            )
            clipped_band = Intersection(band, z_clip, fill_color=GREEN, fill_opacity=op, stroke_width=0)
            if len(clipped_band.points) > 0:
                clipped_band.layout_ok = True
                zoom_blur.add(clipped_band)
        # Subtle enlarged merged halo lobes at the 3 zoomed bulbs (indices 19, 0, 1)
        for bi in (19, 0, 1):
            bp = box_c + (bulb_pts[bi] - src_c) * z_scale
            lobe = blur_disc(bp, sigma=0.40, max_opacity=0.38, color=GREEN, n_layers=4)
            for sub in lobe:
                clipped = Intersection(sub, z_clip, fill_color=GREEN, fill_opacity=sub.get_fill_opacity(), stroke_width=0)
                if len(clipped.points) > 0:
                    clipped.layout_ok = True
                    zoom_blur.add(clipped)
        zoom_lbl = T("zoomed", size=28, color=GOLD, weight=BOLD).next_to(zoom_box, UP, buff=0.18)
        zoom_line = Line(zoom_src.get_right(), zoom_box.get_left(), color=GOLD, stroke_width=2.5)
        zoom_line.layout_ok = True
        self.play(Create(zoom_src), Create(zoom_line), FadeIn(zoom_box), FadeIn(zoom_blur), FadeIn(zoom_lbl), run_time=0.8)

        self.at("light a few spaced")
        self.play(
            FadeOut(all_halos), FadeOut(zoom_src), FadeOut(zoom_line),
            FadeOut(zoom_box), FadeOut(zoom_blur), FadeOut(zoom_lbl),
            run_time=0.45,
        )
        sparse_idx = [1, 8, 14]
        sparse_halos = VGroup(*[blur_disc(bulb_pts[i], sigma=0.42, max_opacity=0.92, color=GREEN, n_layers=5) for i in sparse_idx])
        self.play(FadeIn(sparse_halos), run_time=0.5)

        self.at("mark each center")
        ch_group = VGroup(*[crosshair(bulb_pts[i], size=0.25, color=WHITE) for i in sparse_idx])
        white_dots = VGroup(*[Dot(bulb_pts[i], radius=0.085, color=WHITE) for i in sparse_idx])
        for d in white_dots:
            d.layout_ok = True
        self.play(FadeIn(ch_group), FadeIn(white_dots), run_time=0.5)

        self.at("repeat thousands")
        rnd_tracker = ValueTracker(1)
        rnd_ctr = counter("round {:,.0f}", rnd_tracker, at=[4.65, 0.75, 0], size=32, color=WHITE)
        self.play(FadeOut(sparse_halos), FadeOut(ch_group), FadeIn(rnd_ctr), run_time=0.22)

        rng = np.random.default_rng(7)
        remaining = [i for i in range(n_bulbs) if i not in sparse_idx]
        rng.shuffle(remaining)
        batches = [remaining[k:k + 3] for k in range(0, len(remaining), 3)]
        n_batches = len(batches)
        step_t = max(0.18, 1.65 / n_batches)

        for b_idx, batch in enumerate(batches):
            halos = VGroup(*[blur_disc(bulb_pts[i], sigma=0.36, max_opacity=0.88, color=GREEN, n_layers=4) for i in batch])
            dots = VGroup(*[Dot(bulb_pts[i], radius=0.085, color=WHITE) for i in batch])
            for d in dots:
                d.layout_ok = True
            target_r = int(round((b_idx + 1) / n_batches * 2400))
            self.play(FadeIn(halos, run_time=step_t * 0.4), FadeIn(dots, run_time=step_t * 0.4),
                      rnd_tracker.animate.set_value(target_r), run_time=step_t * 0.7)
            self.remove(halos)
        self.finish()


class S03HsSwitch(SpokenScene):
    """Hex hops Grade 7 -> High school. Neighboring blurs overlap (diffraction limit) -> dark -> VIOLET sweep -> 3 isolated blurs."""
    def construct(self):
        badge = level_badge(0)
        self.add(badge, scope_tag("schematic"))

        memb = membrane_band(y_center=-0.65, height=1.95, width=12.4)
        xs = np.linspace(-5.0, 5.0, 10)
        proteins = VGroup(*[protein_dot([x, -0.65, 0], r=0.13, color=TEAL) for x in xs])
        tags = VGroup(*[tag_dark([x, -0.65, 0], r=0.20) for x in xs])
        self.add(memb, tags, proteins)

        # Hop on first spoken words
        self.at("light waves spread")
        hop_badge(self, badge, 1, run_time=0.6)

        lit_idx = [3, 4, 5, 6]
        ripples = VGroup(*[Circle(radius=0.24, color=GREEN, stroke_width=3.0).move_to([xs[i], -0.65, 0]) for i in lit_idx])
        for r in ripples:
            r.layout_ok = True
        blurs = VGroup(*[blur_disc([xs[i], -0.65, 0], sigma=0.75, max_opacity=0.86, color=GREEN, n_layers=6) for i in lit_idx])
        self.play(
            AnimationGroup(*[r.animate.scale(4.8).set_stroke(opacity=0) for r in ripples]),
            FadeIn(blurs),
            run_time=1.8,
        )
        self.remove(ripples)

        # Diffraction limit brace clearly ABOVE the blurs
        self.at("minimum gap")
        diff_brace = brace_h(xs[4], xs[5], 1.35, "diffraction limit", color=GOLD, size=30, above=True)
        self.play(FadeIn(diff_brace), run_time=0.75)

        self.at("start dark")
        self.play(FadeOut(blurs), FadeOut(diff_brace), run_time=1.1)

        self.at("a faint flash")
        wash = Rectangle(width=1.6, height=3.2, fill_color=VIOLET, fill_opacity=0.40, stroke_width=0).move_to([-6.2, -0.65, 0])
        wash.layout_ok = True
        self.add(wash)
        self.play(wash.animate.move_to([6.2, -0.65, 0]), run_time=1.1, rate_func=linear)
        self.remove(wash)

        iso_idx = [1, 5, 8]
        iso_blurs = VGroup(*[blur_disc([xs[i], -0.65, 0], sigma=0.58, max_opacity=0.90, color=GREEN, n_layers=6) for i in iso_idx])
        self.play(FadeIn(iso_blurs), run_time=0.75)
        self.finish()


class S04HsRoutes(SpokenScene):
    """Crosshairs -> bleach -> PALM/STORM rounds -> STED orange donut scanning two neighboring proteins."""
    def construct(self):
        badge = level_badge(1)
        self.add(badge, scope_tag("schematic"))

        memb = membrane_band(y_center=-0.65, height=1.95, width=12.4)
        xs = np.linspace(-5.0, 5.0, 10)
        proteins = VGroup(*[protein_dot([x, -0.65, 0], r=0.13, color=TEAL) for x in xs])
        tags = VGroup(*[tag_dark([x, -0.65, 0], r=0.20) for x in xs])
        iso_idx = [1, 5, 8]
        iso_blurs = VGroup(*[blur_disc([xs[i], -0.65, 0], sigma=0.58, max_opacity=0.90, color=GREEN, n_layers=6) for i in iso_idx])
        self.add(memb, iso_blurs, tags, proteins)

        self.at("the camera marks")
        chs = VGroup(*[crosshair([xs[i], -0.65, 0], size=0.28, color=WHITE) for i in iso_idx])
        dots_map = VGroup(*[Dot([xs[i], -0.65, 0], radius=0.08, color=WHITE) for i in iso_idx])
        for d in dots_map:
            d.layout_ok = True
        self.play(FadeIn(chs), FadeIn(dots_map), run_time=0.8)

        self.at("bleach or switch off")
        bleached_grp = VGroup()
        anims = [FadeOut(iso_blurs), FadeOut(chs)]
        for i in iso_idx:
            b = tag_bleached([xs[i], -0.65, 0], r=0.20)
            bleached_grp.add(b)
            anims.append(FadeOut(tags[i]))
            anims.append(FadeIn(b))
        bleached_lbl = T("bleached", size=28, color=BLEACHED).next_to(tags[5], DOWN, buff=0.9)
        self.play(*anims, FadeIn(bleached_lbl), run_time=0.9)

        self.at("thousands of rounds")
        ps_lbl = T("PALM / STORM", size=34, color=WHITE, weight=BOLD).move_to([1.2, 2.35, 0])
        self.play(FadeIn(ps_lbl), FadeOut(bleached_lbl), run_time=0.4)

        fresh = [i for i in range(10) if i not in iso_idx]
        rng = np.random.default_rng(19)
        rng.shuffle(fresh)
        batches = [fresh[0:2], fresh[2:4], fresh[4:7]]
        extra_dots_groups = []
        extra_bl_groups = []
        for batch in batches:
            flash_b = VGroup(*[blur_disc([xs[i], -0.65, 0], sigma=0.42, max_opacity=0.88, color=GREEN, n_layers=5) for i in batch])
            new_dots = VGroup(*[Dot([xs[i], -0.65, 0], radius=0.08, color=WHITE) for i in batch])
            for d in new_dots:
                d.layout_ok = True
            new_bl = VGroup(*[tag_bleached([xs[i], -0.65, 0], r=0.20) for i in batch])
            self.play(FadeIn(flash_b), FadeIn(new_dots), run_time=0.55)
            self.play(FadeOut(flash_b), *[FadeOut(tags[i]) for i in batch], FadeIn(new_bl), run_time=0.45)
            extra_bl_groups.append(new_bl)
            extra_dots_groups.append(new_dots)

        # STED zoomed pair
        self.at("instead switches off")
        sted_lbl = T("STED", size=36, color=ORANGE, weight=BOLD).move_to([1.2, 2.35, 0])
        self.play(
            FadeOut(bleached_grp), FadeOut(dots_map), FadeOut(proteins),
            *[FadeOut(g) for g in extra_dots_groups],
            *[FadeOut(g) for g in extra_bl_groups],
            swap(ps_lbl, sted_lbl, run_time=0.5),
            run_time=0.55,
        )
        self.remove(bleached_grp, dots_map, proteins, *extra_dots_groups, *extra_bl_groups)

        px1, px2 = -0.78, 0.78
        sp1 = protein_dot([px1, -0.65, 0], r=0.17, color=TEAL)
        sp2 = protein_dot([px2, -0.65, 0], r=0.17, color=TEAL)
        wide_spot = blur_disc([0.0, -0.65, 0], sigma=1.12, max_opacity=0.86, color=GREEN, n_layers=7)
        self.play(FadeIn(wide_spot), FadeIn(sp1), FadeIn(sp2), run_time=0.55)

        donut = donut_beam([px1, 1.55, 0], r_inner=0.28, r_outer=1.25, color=ORANGE)
        tiny_center = blur_disc([px1, -0.65, 0], sigma=0.22, max_opacity=0.98, color=GREEN, n_layers=4)
        self.play(donut.animate.move_to([px1, -0.65, 0]), run_time=0.9)
        self.play(Transform(wide_spot, tiny_center), run_time=0.7)

        self.at("scanning spot")
        scan_x = ValueTracker(px1)
        w_eff = 0.24
        def sted_emission():
            sx = scan_x.get_value()
            g = VGroup()
            for px in (px1, px2):
                em = float(np.exp(-0.5 * ((sx - px) / w_eff) ** 2))
                if em > 0.04:
                    g.add(blur_disc([px, -0.65, 0], sigma=0.22, max_opacity=0.98 * em, color=GREEN, n_layers=4))
            return g
        live_em = always_redraw(sted_emission)
        self.remove(wide_spot)
        self.add(live_em, sp1, sp2, donut)
        self.play(
            scan_x.animate.set_value(px2),
            donut.animate.move_to([px2, -0.65, 0]),
            run_time=1.8,
            rate_func=smooth,
        )
        self.finish()


class S05HsUses(SpokenScene):
    """Map slides to top center; three large labeled schematic objects pop in one per clause."""
    def construct(self):
        badge = level_badge(1)
        self.add(badge, scope_tag("schematic"))

        # Top resolved WHITE-dot map
        xs = np.linspace(-2.6, 2.6, 10)
        map_band = membrane_band(y_center=2.0, height=0.85, width=6.2, x_center=0.65)
        map_dots = VGroup(*[Dot([x + 0.65, 2.0, 0], radius=0.075, color=WHITE) for x in xs])
        for d in map_dots:
            d.layout_ok = True
        top_map = VGroup(map_band, map_dots)
        self.add(top_map)

        # 1. cell biologist (x = -4.2)
        self.at("cell biologists")
        c1_bg = RoundedRectangle(corner_radius=0.16, width=3.55, height=2.45, fill_color=MEMB_FILL,
                                 fill_opacity=0.98, stroke_color=MEMB_EDGE, stroke_width=2.8).move_to([-4.2, -0.65, 0])
        c1_bg.layout_ok = True
        rng = np.random.default_rng(11)
        c1_dots = VGroup()
        for cx, cy in [(-4.95, -0.35), (-3.45, -0.85)]:
            for _ in range(7):
                dx, dy = rng.normal(0, 0.24, size=2)
                c1_dots.add(protein_dot([cx + dx, cy + dy, 0], r=0.095, color=TEAL))
        c1_lbl = T("cell biologist", size=28, color=TEXT, weight=BOLD).next_to(c1_bg, DOWN, buff=0.28)
        self.play(FadeIn(c1_bg), FadeIn(c1_dots, lag_ratio=0.06), FadeIn(c1_lbl), run_time=1.2)

        # 2. neuroscientist (x = 0.0)
        self.at("neuroscientists")
        arc_l = Arc(radius=1.18, start_angle=-0.92, angle=1.84, color=MEMB_EDGE, stroke_width=6).move_to([-0.68, -0.65, 0])
        arc_r = Arc(radius=1.18, start_angle=PI - 0.92, angle=1.84, color=MEMB_EDGE, stroke_width=6).move_to([0.68, -0.65, 0])
        arc_l.layout_ok = True
        arc_r.layout_ok = True
        syn_dots = VGroup()
        for a in np.linspace(-0.68, 0.68, 5):
            syn_dots.add(protein_dot([arc_l.get_center()[0] + 0.44 * np.cos(a), -0.65 + 1.0 * np.sin(a), 0], r=0.095, color=TEAL))
            syn_dots.add(protein_dot([arc_r.get_center()[0] - 0.44 * np.cos(a), -0.65 + 1.0 * np.sin(a), 0], r=0.095, color=TEAL))
        syn_frame = RoundedRectangle(corner_radius=0.16, width=3.55, height=2.45, fill_color=MEMB_FILL,
                                     fill_opacity=0.6, stroke_color=MEMB_EDGE, stroke_width=2.8).move_to([0.0, -0.65, 0])
        syn_frame.layout_ok = True
        c2_lbl = T("neuroscientist", size=28, color=TEXT, weight=BOLD).next_to(syn_frame, DOWN, buff=0.28)
        self.play(FadeIn(syn_frame), Create(arc_l), Create(arc_r), FadeIn(syn_dots, lag_ratio=0.06), FadeIn(c2_lbl), run_time=1.2)

        # 3. virologist (x = +4.2)
        self.at("virologists")
        v_frame = RoundedRectangle(corner_radius=0.16, width=3.55, height=2.45, fill_color=MEMB_FILL,
                                   fill_opacity=0.6, stroke_color=MEMB_EDGE, stroke_width=2.8).move_to([4.2, -0.65, 0])
        v_frame.layout_ok = True
        vc = np.array([4.2, -0.65, 0.0])
        hex_pts = [vc + 0.72 * np.array([np.cos(np.pi / 3 * k), np.sin(np.pi / 3 * k), 0]) for k in range(6)]
        shell = Polygon(*hex_pts, color=MEMB_EDGE, stroke_width=3.5)
        shell.layout_ok = True
        v_dots_start = VGroup(*[protein_dot(vc + (p - vc) * 1.4, r=0.105, color=TEAL) for p in hex_pts])
        v_lbl = T("virologist", size=28, color=TEXT, weight=BOLD).next_to(v_frame, DOWN, buff=0.28)
        self.play(FadeIn(v_frame), FadeIn(v_dots_start), FadeIn(v_lbl), run_time=0.4)
        self.play(
            *[v_dots_start[k].animate.move_to(hex_pts[k]) for k in range(6)],
            Create(shell),
            run_time=1.15,
        )
        self.finish()


class S06ColReadout(SpokenScene):
    """Hex hops High school -> College. Live photons land continuously across one blur; ring shrinks as 1/sqrt(photons)."""
    def construct(self):
        badge = level_badge(1)
        self.add(badge, scope_tag("schematic"))

        # Keep membrane strictly on LEFT half (x -5.8..-0.2) so RIGHT half is totally clear for formula!
        cx, cy = -2.85, -0.75
        sigma_s = 1.05
        memb = membrane_band(y_center=cy, height=1.85, width=5.6, x_center=cx)
        blur = blur_disc([cx, cy, 0], sigma=sigma_s * 0.65, max_opacity=0.82, color=GREEN, n_layers=8)
        p1 = protein_dot([cx, cy, 0], r=0.10, color=TEAL)

        # Gaussian cross-section intensity curve ABOVE the blur
        def gauss(dx):
            return 2.05 * np.exp(-0.5 * (dx / sigma_s) ** 2)
        curve_pts = [[cx + dx, cy + gauss(dx), 0] for dx in np.linspace(-2.3, 2.3, 80)]
        curve = VMobject(stroke_color=GREEN, stroke_width=3.6).set_points_as_corners(curve_pts)
        curve.layout_ok = True

        # Place brace cleanly ABOVE the Gaussian peak (clear of the curve itself!)
        shoulder_y = cy + gauss(sigma_s)
        shoulder_drop = DashedLine([cx + sigma_s, shoulder_y, 0], [cx + sigma_s, cy + 2.32, 0],
                                   color=GREEN, stroke_width=2.0, dash_length=0.1)
        center_drop = DashedLine([cx, cy + gauss(0), 0], [cx, cy + 2.32, 0],
                                 color=GREEN, stroke_width=2.0, dash_length=0.1)
        shoulder_drop.layout_ok = True
        center_drop.layout_ok = True
        s_brace = brace_h(cx, cx + sigma_s, cy + 2.32, "standard deviation", color=GREEN, size=24, above=True)

        self.add(memb, blur, p1)

        # Hop on first spoken words
        self.at("how sharp is")
        hop_badge(self, badge, 2, run_time=0.6)
        self.play(Create(curve), Create(center_drop), Create(shoulder_drop), FadeIn(s_brace), run_time=1.4)

        self.at("counts light particles")
        n_photons = ValueTracker(4)
        phot_ctr = counter("photons: {:.0f}", n_photons, at=[3.55, 2.15, 0], size=34, color=GREEN)
        ring = always_redraw(lambda: uncertainty_ring(
            [cx, cy, 0],
            radius=sigma_s / np.sqrt(max(1.0, n_photons.get_value())) * 1.45,
            color=WHITE,
            stroke_width=3.4,
        ))
        self.play(FadeIn(phot_ctr), run_time=0.35)
        self.add(ring)

        rng = np.random.default_rng(42)
        ph_pts = rng.normal(loc=0.0, scale=sigma_s * 0.48, size=(84, 2))
        ph_dots = VGroup(*[Dot([cx + dx, cy + dy, 0], radius=0.04, color=GREEN) for dx, dy in ph_pts])
        for d in ph_dots:
            d.layout_ok = True

        # Keep photons arriving smoothly across BOTH spoken sentences to avoid any static hold
        self.play(
            n_photons.animate.set_value(28),
            FadeIn(ph_dots[:28], lag_ratio=0.06),
            run_time=4.8,
            rate_func=linear,
        )

        self.at("more photons average")
        self.play(
            n_photons.animate.set_value(100),
            FadeIn(ph_dots[28:], lag_ratio=0.05),
            run_time=4.2,
            rate_func=linear,
        )

        # Clean formula in the wide open right column (no overlap with membrane!)
        self.at("roughly center uncertainty")
        f_top = T("center uncertainty ≈", size=30, color=WHITE).move_to([3.55, 0.35, 0])
        f_sd = T("standard deviation", size=28, color=GREEN)
        f_div = T("÷", size=30, color=TEXT)
        f_rt = T("√photons", size=28, color=GREEN)
        f_bot = VGroup(f_sd, f_div, f_rt).arrange(RIGHT, buff=0.14).move_to([3.55, -0.35, 0])
        self.play(FadeIn(f_top), run_time=0.7)

        self.at("blur standard deviation")
        self.play(FadeIn(f_sd), run_time=0.8)

        self.at("divided by")
        self.play(FadeIn(f_div), FadeIn(f_rt), run_time=0.9)
        self.finish()


class S07ColPredict(SpokenScene):
    """To-scale 50 nm protein pair, 100 nm blur sigma, 100 photons, formula + question card."""
    def construct(self):
        badge = level_badge(2)
        self.add(badge, scope_tag("schematic"))

        memb = membrane_band(y_center=PRED_Y, height=1.85, width=6.4, x_center=-2.85)
        p1 = protein_dot([PRED_X1, PRED_Y, 0], r=0.12, color=TEAL)
        p2 = protein_dot([PRED_X2, PRED_Y, 0], r=0.12, color=TEAL)
        dark2 = tag_dark([PRED_X2, PRED_Y, 0], r=0.18)
        gap_brace = brace_h(PRED_X1, PRED_X2, PRED_Y - 1.25, "50 nm", color=TEAL, size=26, above=False)
        formula = VGroup(
            T("center uncertainty ≈", size=28, color=WHITE),
            T("standard deviation ÷ √photons", size=26, color=GREEN),
        ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([3.55, 2.25, 0])

        self.add(memb, p1, p2, dark2, formula)
        self.at("two proteins sit")
        self.play(FadeIn(gap_brace), run_time=1.1)

        self.at("one lone blur")
        blur1 = blur_disc([PRED_X1, PRED_Y, 0], sigma=PRED_SIGMA_UNITS * 0.56, max_opacity=0.88, color=GREEN, n_layers=8)
        sigma_brace = brace_h(PRED_X1, PRED_X1 + PRED_SIGMA_UNITS, PRED_Y + 1.25, "100 nm", color=GREEN, size=26, above=True)
        self.play(FadeIn(blur1), FadeIn(sigma_brace), run_time=1.6)
        self.add(p1, p2, dark2)

        self.at("and gives")
        ph_val = ValueTracker(10)
        ph_ctr = counter("{:.0f} photons", ph_val, at=[3.55, 1.05, 0], size=32, color=GREEN)
        rng = np.random.default_rng(100)
        pts = rng.normal(loc=0.0, scale=PRED_SIGMA_UNITS * 0.34, size=(52, 2))
        dots = VGroup(*[Dot([PRED_X1 + dx, PRED_Y + dy, 0], radius=0.036, color=GREEN).set_opacity(0.95) for dx, dy in pts])
        for d in dots:
            d.layout_ok = True
        self.add(ph_ctr)
        self.play(ph_val.animate.set_value(100), FadeIn(dots, lag_ratio=0.04), run_time=2.4, rate_func=linear)

        self.at("how tightly can you")
        q = question_card("How tightly can you pinpoint its center?", y=BOTTOM_Y + 0.15)
        self.play(FadeIn(q), run_time=0.8)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "How tightly can you pinpoint its center?"
    SECONDS = 4.5
    # Raise countdown ring slightly so scope_tag("schematic") sits cleanly below with zero overlap
    RING_AT = (6.0, -2.25, 0)

    def backdrop(self):
        return VGroup(predict_backdrop(), scope_tag("schematic"))


class S09ColAnswer(SpokenScene):
    """Step-by-step calculation shrinks ring to 10 nm (1/5 of 50 nm bar); second tag blinks and separates."""
    def construct(self):
        badge = level_badge(2)
        bg = predict_backdrop()
        self.add(badge, bg, scope_tag("schematic"))

        memb, blur1, dots, p1, p2, dark2, sigma_brace, gap_brace, formula, photons_lbl = bg

        r_tracker = ValueTracker(0.95)
        ring1 = always_redraw(lambda: uncertainty_ring([PRED_X1, PRED_Y, 0], radius=r_tracker.get_value(), color=WHITE, stroke_width=3.4))
        self.add(ring1)

        target_r = 10.0 * SCALE_NM   # 0.17 units = 1/5 of the 50 nm spacing bar
        self.at("about 10")
        ans = VGroup(
            T("uncertainty", size=26, color=GOLD),
            M("≈ 10 nm", size=38, color=GOLD),
        ).arrange(RIGHT, buff=0.18).move_to([3.55, 0.15, 0])
        self.play(
            FadeIn(ans, scale=1.15),
            r_tracker.animate.set_value(target_r),
            run_time=1.35,
            rate_func=smooth,
        )

        self.at("the square root of 100")
        step1 = M("√100 = 10", size=32, color=TEXT).move_to([3.55, -0.75, 0])
        self.play(FadeIn(step1), run_time=0.75)

        self.at("100 nanometers divided")
        step2 = M("100 nm ÷ 10 = 10 nm", size=32, color=WHITE).move_to([3.55, -1.55, 0])
        wd1 = Dot([PRED_X1, PRED_Y, 0], radius=0.065, color=WHITE)
        wd1.layout_ok = True
        self.play(FadeIn(step2), FadeIn(wd1), run_time=0.8)

        self.at("once the second tag")
        bl1 = tag_bleached([PRED_X1, PRED_Y, 0], r=0.18)
        flash = Rectangle(width=1.2, height=2.6, fill_color=VIOLET, fill_opacity=0.40, stroke_width=0).move_to([PRED_X2, PRED_Y, 0])
        flash.layout_ok = True
        self.play(FadeOut(blur1), FadeOut(dots), FadeOut(sigma_brace), FadeIn(bl1), FadeIn(flash), run_time=0.55)
        blur2 = blur_disc([PRED_X2, PRED_Y, 0], sigma=PRED_SIGMA_UNITS * 0.56, max_opacity=0.88, color=GREEN, n_layers=8)
        r2_tracker = ValueTracker(0.95)
        ring2 = always_redraw(lambda: uncertainty_ring([PRED_X2, PRED_Y, 0], radius=r2_tracker.get_value(), color=WHITE, stroke_width=3.4))
        self.play(FadeOut(flash), FadeOut(dark2), FadeIn(blur2), run_time=0.4)
        self.add(p1, p2, wd1, ring2)
        self.play(r2_tracker.animate.set_value(target_r), run_time=1.35, rate_func=smooth)
        wd2 = Dot([PRED_X2, PRED_Y, 0], radius=0.065, color=WHITE)
        wd2.layout_ok = True
        self.play(FadeIn(wd2), FadeOut(blur2), run_time=0.55)
        self.finish()


class S10GradLimits(SpokenScene):
    """Hex hops College -> Graduate. Four failure modes transform the same lone blur in sequence."""
    def construct(self):
        badge = level_badge(2)
        self.add(badge, scope_tag("schematic"))

        cx, cy = 0.0, -0.55
        memb = membrane_band(y_center=cy, height=1.95, width=11.4, x_center=cx)
        p0 = protein_dot([cx, cy, 0], r=0.13, color=TEAL)
        blur = blur_disc([cx, cy, 0], sigma=0.95, max_opacity=0.86, color=GREEN, n_layers=7)
        r_trk = ValueTracker(0.26)
        ring = always_redraw(lambda: uncertainty_ring([cx, cy, 0], radius=r_trk.get_value(), color=WHITE, stroke_width=3.4))
        self.add(memb, blur, p0, ring)

        # Hop on first spoken words
        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # 1. background glow
        self.at("background glow")
        rng = np.random.default_rng(77)
        haze = VGroup(*[
            Dot([rng.uniform(-4.9, 4.9), rng.uniform(-2.1, 1.4), 0], radius=rng.uniform(0.06, 0.16),
                color=RED).set_opacity(rng.uniform(0.28, 0.58))
            for _ in range(48)
        ])
        for h in haze:
            h.layout_ok = True
        lbl1 = T("background glow", size=32, color=RED, weight=BOLD).move_to([1.2, 2.5, 0])
        self.play(FadeIn(haze), FadeIn(lbl1), r_trk.animate.set_value(0.58), run_time=1.15)

        # 2. pixel size
        self.at("pixel size")
        grid = VGroup()
        cell = 0.68
        base_dark = ManimColor("#101D26")
        peak_green = ManimColor(GREEN)
        for ix in range(-2, 3):
            for iy in range(-2, 3):
                dist = np.hypot(ix * cell, iy * cell)
                level = float(np.exp(-0.5 * (dist / 0.78) ** 2))
                sq_color = interpolate_color(base_dark, peak_green, level)
                sq = Square(side_length=cell, fill_color=sq_color, fill_opacity=0.96,
                            stroke_color=TEXT, stroke_width=2.0, stroke_opacity=0.82).move_to([cx + ix * cell, cy + iy * cell, 0])
                sq.layout_ok = True
                grid.add(sq)
        lbl2 = T("camera pixels", size=32, color=RED, weight=BOLD).move_to([1.2, 2.5, 0])
        self.play(
            haze.animate.set_opacity(0.10),
            FadeOut(blur),
            FadeIn(grid),
            swap(lbl1, lbl2, run_time=0.55),
            r_trk.animate.set_value(0.95),
            run_time=1.4,
        )
        self.bring_to_front(p0, ring)

        # 3. too many tags glow together
        self.at("too many tags")
        self.remove(haze)
        pxs = [-1.15, -0.38, 0.38, 1.15]
        many_p = VGroup(*[protein_dot([x, cy, 0], r=0.13, color=TEAL) for x in pxs])
        many_b = VGroup(*[blur_disc([x, cy, 0], sigma=0.78, max_opacity=0.84, color=GREEN, n_layers=6) for x in pxs])
        bad_ch = crosshair([0.14, cy + 0.16, 0], size=0.36, color=RED, stroke_width=4.4)
        lbl3 = T("overlapping blurs", size=32, color=RED, weight=BOLD).move_to([1.2, 2.5, 0])
        self.play(
            FadeOut(grid), FadeOut(p0), FadeOut(ring),
            FadeIn(many_b), FadeIn(many_p), swap(lbl2, lbl3, run_time=0.5),
            run_time=0.85,
        )
        self.play(FadeIn(bad_ch, scale=1.3), run_time=0.7)

        # 4. blink several times -> fake cluster
        self.at("blink several times")
        self.play(FadeOut(many_b), FadeOut(many_p), FadeOut(bad_ch), FadeOut(lbl3), run_time=0.45)
        lone_p = protein_dot([cx, cy, 0], r=0.15, color=TEAL)
        self.add(lone_p)

        offsets = [(-0.24, 0.18), (0.26, 0.08), (-0.04, -0.24)]
        rep_dots = VGroup()
        for dx, dy in offsets:
            fl = blur_disc([cx, cy, 0], sigma=0.66, max_opacity=0.88, color=GREEN, n_layers=5)
            wd = Dot([cx + dx, cy + dy, 0], radius=0.08, color=WHITE)
            wd.layout_ok = True
            self.play(FadeIn(fl), FadeIn(wd), run_time=0.45)
            self.play(FadeOut(fl), run_time=0.35)
            rep_dots.add(wd)

        fake_ring = Circle(radius=0.50, color=RED, stroke_width=3.8).move_to([cx, cy, 0])
        fake_ring.layout_ok = True
        fake_lbl = T("fake cluster", size=32, color=RED, weight=BOLD).next_to(fake_ring, RIGHT, buff=0.4)
        self.play(Create(fake_ring), FadeIn(fake_lbl), run_time=0.75)
        self.finish()


class S11GradControls(SpokenScene):
    """Three controls build large at center, then shrink cleanly to left status tiles (no text morphing)."""
    def construct(self):
        badge = level_badge(3)
        self.add(badge, scope_tag("schematic"))

        def status_tile(y, title, passed=False):
            box = RoundedRectangle(corner_radius=0.1, width=2.55, height=0.85,
                                   fill_color=MEMB_FILL, fill_opacity=0.98,
                                   stroke_color=(GREEN if passed else RED), stroke_width=2.5).move_to([-4.95, y, 0])
            box.layout_ok = True
            icon = check_mark([-5.88, y, 0], size=0.28, color=GREEN) if passed else x_mark([-5.88, y, 0], size=0.26, color=RED)
            txt = T(title, size=24, color=TEXT).move_to([-5.54, y, 0], aligned_edge=LEFT)
            fit(txt, max_w=1.78)
            return VGroup(box, icon, txt)

        # Open directly with the untagged patch so the frame is never empty during "Controls test what is real"
        u_box = RoundedRectangle(corner_radius=0.16, width=6.0, height=3.4, fill_color=MEMB_FILL,
                                 fill_opacity=0.98, stroke_color=MEMB_EDGE, stroke_width=3.2).move_to([0.9, -0.35, 0])
        u_box.layout_ok = True
        u_lbl = T("untagged", size=34, color=TEXT, weight=BOLD).next_to(u_box, UP, buff=0.24)
        self.play(FadeIn(u_box), FadeIn(u_lbl), run_time=0.7)

        self.at("untagged")
        u_chk = check_mark([0.9, -0.35, 0], size=1.05, color=GREEN)
        self.play(FadeIn(u_chk), run_time=0.6)

        self.at("glow warns")
        rng = np.random.default_rng(31)
        u_haze = VGroup(*[
            Dot([0.9 + rng.uniform(-2.6, 2.6), -0.35 + rng.uniform(-1.35, 1.35), 0],
                radius=rng.uniform(0.07, 0.18), color=RED).set_opacity(rng.uniform(0.35, 0.65))
            for _ in range(42)
        ])
        for h in u_haze:
            h.layout_ok = True
        u_x = x_mark([0.9, -0.35, 0], size=1.05, color=RED)
        self.play(FadeIn(u_haze), swap(u_chk, u_x, run_time=0.5), run_time=0.85)

        # Clean fade out + tile fade in (never ReplacementTransform text!)
        self.at("live and chemically")
        tile1 = status_tile(0.45, "untagged", passed=False)
        self.play(
            FadeOut(VGroup(u_box, u_lbl, u_haze, u_x)),
            FadeIn(tile1, shift=LEFT * 0.2),
            run_time=0.55,
        )

        live_box = RoundedRectangle(corner_radius=0.14, width=3.55, height=3.35, fill_color=MEMB_FILL,
                                    fill_opacity=0.98, stroke_color=TEAL, stroke_width=2.8).move_to([-0.55, -0.35, 0])
        fix_box = RoundedRectangle(corner_radius=0.14, width=3.55, height=3.35, fill_color=MEMB_FILL,
                                   fill_opacity=0.98, stroke_color=TEAL, stroke_width=2.8).move_to([3.45, -0.35, 0])
        live_box.layout_ok = True
        fix_box.layout_ok = True
        live_lbl = T("live", size=32, color=TEAL, weight=BOLD).next_to(live_box, UP, buff=0.22)
        fix_lbl = T("fixed", size=32, color=TEAL, weight=BOLD).next_to(fix_box, UP, buff=0.22)

        rel_pts = [(-1.0, 0.85), (-0.15, 0.62), (0.9, 0.88), (-0.9, -0.35), (0.05, -0.12), (1.0, -0.45), (-0.32, -1.1), (0.7, -1.05)]
        live_dots = VGroup(*[protein_dot([-0.55 + dx, -0.35 + dy, 0], r=0.11, color=TEAL) for dx, dy in rel_pts])
        fix_dots = VGroup(*[protein_dot([3.45 + dx, -0.35 + dy, 0], r=0.11, color=TEAL) for dx, dy in rel_pts])
        self.play(FadeIn(live_box), FadeIn(fix_box), FadeIn(live_lbl), FadeIn(fix_lbl),
                  FadeIn(live_dots), FadeIn(fix_dots), run_time=0.8)

        self.at("clumps only after")
        clump_centers = [(2.7, 0.05), (4.15, -0.65)]
        clump_targets = []
        for k in range(len(rel_pts)):
            cc = clump_centers[0] if k < 4 else clump_centers[1]
            ang = (k % 4) * (np.pi / 2)
            clump_targets.append([cc[0] + 0.19 * np.cos(ang), cc[1] + 0.19 * np.sin(ang), 0])
        c_rings = VGroup(*[Circle(radius=0.42, color=RED, stroke_width=3.6).move_to([cc[0], cc[1], 0]) for cc in clump_centers])
        for cr in c_rings:
            cr.layout_ok = True
        self.play(
            *[fix_dots[k].animate.move_to(clump_targets[k]) for k in range(len(rel_pts))],
            Create(c_rings),
            run_time=1.1,
        )

        # (3) lone tags on glass (transcript: "Loan tags on glass")
        self.at("tags on glass")
        tile2 = status_tile(-0.65, "live vs fixed", passed=False)
        self.play(
            FadeOut(VGroup(live_box, fix_box, live_lbl, fix_lbl, live_dots, fix_dots, c_rings)),
            FadeIn(tile2, shift=LEFT * 0.2),
            run_time=0.55,
        )

        g_box = RoundedRectangle(corner_radius=0.14, width=4.0, height=3.3, fill_color=GLASS_FILL,
                                 fill_opacity=0.98, stroke_color=GLASS_EDGE, stroke_width=2.8).move_to([-0.2, -0.35, 0])
        g_box.layout_ok = True
        g_lbl = T("glass", size=32, color=TEXT, weight=BOLD).next_to(g_box, UP, buff=0.22)
        g_pts = [(-1.35, 0.45), (-0.2, -0.7), (0.95, 0.35)]
        g_dots = VGroup(*[Dot([x, y, 0], radius=0.09, color=WHITE) for x, y in g_pts])
        for d in g_dots:
            d.layout_ok = True
        g_chk = check_mark([1.22, -1.35, 0], size=0.6, color=GREEN)
        self.play(FadeIn(g_box), FadeIn(g_lbl), run_time=0.35)
        g_flashes = VGroup(*[blur_disc([x, y, 0], sigma=0.36, max_opacity=0.86, color=GREEN, n_layers=4) for x, y in g_pts])
        self.play(FadeIn(g_flashes), FadeIn(g_dots), run_time=0.55)
        self.play(FadeOut(g_flashes), FadeIn(g_chk), run_time=0.45)

        b_box = RoundedRectangle(corner_radius=0.14, width=2.95, height=3.3, fill_color=GLASS_FILL,
                                 fill_opacity=0.65, stroke_color=RED, stroke_width=2.5).move_to([3.85, -0.35, 0])
        b_box.layout_ok = True
        b_lbl = T("repeat blinks", size=28, color=RED, weight=BOLD).next_to(b_box, UP, buff=0.22)
        rep_d = VGroup(*[Dot([3.85 + dx, -0.35 + dy, 0], radius=0.085, color=WHITE)
                         for dx, dy in [(-0.22, 0.16), (0.22, 0.08), (-0.02, -0.22)]])
        for d in rep_d:
            d.layout_ok = True
        b_x = x_mark([3.85, -1.3, 0], size=0.55, color=RED)
        self.play(FadeIn(b_box), FadeIn(b_lbl), FadeIn(rep_d), FadeIn(b_x), run_time=0.65)
        self.finish()


class S12GradEnabled(SpokenScene):
    """Three nanoscale cell biology examples animate in across the frame, one per spoken clause."""
    def construct(self):
        badge = level_badge(3)
        self.add(badge, scope_tag("schematic"))

        # Show heading immediately so the opening 4 seconds aren't empty
        head = T("Nanoscale Cell Biology", size=36, color=TEXT, weight=BOLD).move_to([0.9, 2.55, 0])
        f1 = RoundedRectangle(corner_radius=0.16, width=3.65, height=2.65, fill_color=MEMB_FILL,
                              fill_opacity=0.98, stroke_color=MEMB_EDGE, stroke_width=2.8).move_to([-4.15, -0.35, 0])
        f1.layout_ok = True
        self.play(FadeIn(head), FadeIn(f1), run_time=0.75)

        # 1. membrane lipid sorting (x = -4.15)
        self.at("membrane")
        rec_pts = [(-4.15 + dx, -0.35 + dy, 0) for dx, dy in [(-0.28, 0.18), (0.24, 0.14), (0.0, -0.24)]]
        receptors = VGroup(*[protein_dot(p, r=0.12, color=TEAL) for p in rec_pts])
        gold_start = [(-5.45, 0.55, 0), (-2.9, 0.6, 0), (-5.4, -1.2, 0), (-2.85, -1.15, 0), (-4.15, 0.72, 0), (-4.15, -1.35, 0)]
        gold_end = [(-4.15 + 0.68 * np.cos(k * np.pi / 3), -0.35 + 0.68 * np.sin(k * np.pi / 3), 0) for k in range(6)]
        lipids = VGroup(*[Dot(p, radius=0.09, color=GOLD) for p in gold_start])
        for l in lipids:
            l.layout_ok = True
        l1 = fit_text("membrane lipid sorting", max_w=3.5, size=28, color=TEXT, weight=BOLD).next_to(f1, DOWN, buff=0.28)
        self.play(FadeIn(receptors), FadeIn(lipids), FadeIn(l1), run_time=0.45)
        self.play(*[lipids[k].animate.move_to(gold_end[k]) for k in range(6)], run_time=1.1)

        # 2. single-protein tracking (x = 0.0)
        self.at("tracking single")
        f2 = RoundedRectangle(corner_radius=0.16, width=3.65, height=2.65, fill_color=MEMB_FILL,
                              fill_opacity=0.98, stroke_color=MEMB_EDGE, stroke_width=2.8).move_to([0.0, -0.35, 0])
        f2.layout_ok = True
        path_pts = [np.array([x, -0.35 + y, 0]) for x, y in
                    [(-1.25, -0.6), (-0.8, 0.25), (-0.2, 0.55), (0.38, -0.15), (0.88, 0.42), (1.25, -0.3)]]
        track_line = DashedVMobject(VMobject(stroke_color=TEAL, stroke_width=3.0).set_points_as_corners(path_pts), num_dashes=16)
        track_line.layout_ok = True
        mover = protein_dot(path_pts[0], r=0.14, color=TEAL)
        l2 = fit_text("single-protein tracking", max_w=3.5, size=28, color=TEXT, weight=BOLD).next_to(f2, DOWN, buff=0.28)
        self.play(FadeIn(f2), FadeIn(mover), FadeIn(l2), run_time=0.35)
        self.play(
            Create(track_line),
            MoveAlongPath(mover, VMobject().set_points_as_corners(path_pts)),
            run_time=1.4,
            rate_func=linear,
        )

        # 3. protein complexes (x = +4.15)
        self.at("mapping protein")
        f3 = RoundedRectangle(corner_radius=0.16, width=3.65, height=2.65, fill_color=MEMB_FILL,
                              fill_opacity=0.98, stroke_color=MEMB_EDGE, stroke_width=2.8).move_to([4.15, -0.35, 0])
        f3.layout_ok = True
        ring_pts = [np.array([4.15 + 0.72 * np.cos(k * 2 * np.pi / 8), -0.35 + 0.72 * np.sin(k * 2 * np.pi / 8), 0]) for k in range(8)]
        start_pts = [np.array([4.15 + 1.18 * np.cos(k * 2 * np.pi / 8), -0.35 + 0.96 * np.sin(k * 2 * np.pi / 8), 0]) for k in range(8)]
        cx_dots = VGroup(*[protein_dot(p, r=0.11, color=TEAL) for p in start_pts])
        l3 = fit_text("protein complexes", max_w=3.5, size=28, color=TEXT, weight=BOLD).next_to(f3, DOWN, buff=0.28)
        self.play(FadeIn(f3), FadeIn(cx_dots), FadeIn(l3), run_time=0.35)
        self.play(*[cx_dots[k].animate.move_to(ring_pts[k]) for k in range(8)], run_time=1.05)
        self.finish()


class S13Close(SpokenScene):
    """Corner badge expands into full HopLadder; right side splits hook smudge into resolved TEAL pair."""
    def construct(self):
        self.add(scope_tag("schematic"))
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.8,
            y_bottom=-2.45,
            spacing=1.42,
            text_w=5.9,
            hex_h=0.68,
            level_size=24,
            title_size=28,
        )
        self.play(FadeIn(lad), run_time=0.45)

        rcx, rcy = 4.45, -0.15
        memb = membrane_band(y_center=rcy, height=1.75, width=3.9, x_center=rcx)
        p1 = protein_dot([rcx - 0.58, rcy, 0], r=0.15, color=TEAL)
        p2 = protein_dot([rcx + 0.58, rcy, 0], r=0.15, color=TEAL)
        smudge = blur_disc([rcx, rcy, 0], sigma=0.98, max_opacity=0.84, color=GREEN, n_layers=6)
        wd1 = Dot([rcx - 0.58, rcy, 0], radius=0.065, color=WHITE)
        wd2 = Dot([rcx + 0.58, rcy, 0], radius=0.065, color=WHITE)
        wd1.layout_ok = True
        wd2.layout_ok = True
        gap = brace_h(rcx - 0.58, rcx + 0.58, rcy - 1.2, "50 nm", color=TEAL, size=26, above=False)
        self.add(memb, smudge, p1, p2, gap)

        self.at("super")
        f0 = lad.fill(0, "Light a few bulbs at once")
        self.play(FadeIn(f0), run_time=0.45)

        self.at("microscopy")
        f1 = lad.fill(1, "Switch tags sparsely or trim rims")
        self.play(FadeIn(f1), run_time=0.45)

        self.at("nearby")
        f2 = lad.fill(2, "More photons tighten each blur's center")
        self.play(
            FadeIn(f2),
            FadeOut(smudge),
            FadeIn(wd1), FadeIn(wd2),
            run_time=0.65,
        )

        self.at("by")
        f3 = lad.fill(3, "Controls test whether patterns are real")
        self.play(FadeIn(f3), run_time=0.55)
        self.finish()


class S14End(EndCard):
    LINE = "Super-resolution microscopy separates nearby\nmolecules by controlling when and where they glow."
