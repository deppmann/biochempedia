"""Species Distribution and Climate Modeling — Ladder Film

COLOUR MAP (fixed for the whole film, one colour per concept):
  TEAL   (#3FB8C0) = focal species (plant sightings, matching/suitable/projected band, occupied envelope, seeds)
  CORAL  (#EC6B56) = temperature (warmth ticks/band, heat rise, isotherm, thermometer, warming scenario arrow)
  BLUE   (#4E81F0) = rainfall (rain ticks/band, rainfall axis)
  GOLD   (#D4A843) = lag, error, missed/unreached patch, sink, inconclusive control, current ladder rung
  PURPLE (#A078D6) = forest shade canopy
  GRAY   (#838D9B) = neutral terrain, inactive grid squares, failed pins, neutral dividers
  TEXT             = primary labels, formula text, ticks (full opacity)

ONE WORLD CARRIED:
  A schematic mountain slope cross-section (rolling foothills rising to a peak), computed from one
  elevation function slope_y(x) so pins, grid squares, elevation bands, isotherms, meter scales,
  and seed trajectories lock directly to the slope geometry.

PER-SCENE CHANGES (what moves and what it is computed from):
  s00_g7_hook      : 5 species pins drop onto cool mid-slope; CORAL warming lines sweep upslope; '?' appears.
  s01_title        : Standard TitleCard.
  s02_g7_recipe    : 30 seeded yearly warmth/rain ticks draw (with 1 extreme spike), compress to 30-yr range
                     bands; scan sweep across the slope lights matching cool-slope zones in TEAL.
  s03_hs_envelope  : Badge hops to High school; 5 sighting dots fly from map pins to computed (T, R) plot
                     coords; smooth TEAL envelope traces around the cluster; 'estimated niche' settles.
  s04_hs_project   : Scan sweep lights grid squares whose (T, R) falls inside the envelope; ValueTracker dT
                     pushes every dot warmer, shifting the live TEAL band uphill along the slope.
  s05_hs_uses      : 3 small object icons animate sequentially (refuge shield, field thermometer, disease zone).
  s06_col_velocity : Badge hops to College; CORAL isotherm glides uphill on slope while stacked fraction builds;
                     two elevation bars show computed tick spacing (steeper vs slower cooling) & climb arrows.
  s07_col_predict  : Meter scale 0..+60 m aligns with isotherm; inputs 0.3 C/dec & 0.6 C/100m slide into fraction.
  s08_pause        : PredictPause holds slope, scale, fraction, and question while 4.5 s ring empties.
  s09_col_reveal   : Arithmetic steps compute 50 m; isotherm climbs via tracker to exact +50 m; species band
                     climbs via tracker to exact +11 m opening GOLD lag bracket; 11/50 = 22% matched appears.
  s10_grad_limits  : Badge hops to Graduate; dashed 'full niche' appears; unreached patch shades GOLD ('missed');
                     TEAL seed arcs stream downhill to a GOLD 'sink' patch while fitted envelope bulges warmer.
  s11_grad_controls: Inside & beyond transplant pin pairs step through 3 mutually exclusive states (each cleared
                     before next): conditions set edge, unreached site, inconclusive under storm cloud.
  s11b_grad_shade  : Two CORAL thermometers rise (open station vs under PURPLE forest shade); bracket marks gap.
  s12_grad_enabled : 3 sequential icons (neutral-hue 1 km Koppen-Geiger grid, range-shift arrows, coastline pin).
  s13_close        : Corner badge expands into full HopLadder at left; 4 rung titles fill in sync with narration.
  s14_end          : Standard EndCard (verbatim take-home line).
"""
from bp_parts import *
from bp_ladder import HopLadder

# Override palette to guarantee crisp distinction on dark background
TEAL = "#3FB8C0"
CORAL = "#EC6B56"
BLUE = "#4E81F0"
GOLD = "#D4A843"
PURPLE = "#A078D6"
GRAY = "#838D9B"

# Neutral map hues for Koppen-Geiger grid (explicitly none of TEAL/CORAL/BLUE/GOLD/PURPLE)
MAP_NEUTRALS = ["#6D7568", "#8B8472", "#5D656D", "#7A776A", "#9B9688", "#4E555A"]

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ shared helpers
def _badge_geometry(level_index):
    """Mini hop ladder inside x: -6.3..-3.6, y: 1.7..3.5, about 1.6 units tall."""
    x = -5.98
    y_bot = 1.92
    sp = 0.42
    half = 0.16
    top = y_bot + 3 * sp
    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.10, 0], [x + s * half, top + 0.16, 0],
             color=TEXT, stroke_width=2.8)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * sp, 0], [x + half, y_bot + i * sp, 0],
             color=TEXT, stroke_width=4.0)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([x - half * 0.85, y_bot + level_index * sp, 0],
                [x + half * 0.85, y_bot + level_index * sp, 0],
                color=GOLD, stroke_width=4.5)
    hexm = hex_mascot(0.38)
    hexm.move_to([x, y_bot + level_index * sp + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True
    gold.layout_ok = True
    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.16, 2.55, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold, hexm, label)
    g.x_lad = x
    g.y_bot = y_bot
    g.sp = sp
    g.half = half
    g.gold = gold
    g.hex = hexm
    g.label = label
    g.level_index = level_index
    return g


def level_badge(level_index):
    """Consistent corner level badge used by every spoken scene after title/pause."""
    return _badge_geometry(level_index)


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Hex hops up one rung in a short arc, gold moves up, level name swaps, subtle pop once."""
    old_idx = badge.level_index
    target_y = badge.y_bot + new_level * badge.sp
    new_stand = np.array([badge.x_lad, target_y + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to(badge.label.get_left(), aligned_edge=LEFT)
    badge.level_index = new_level
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(new_stand),
        badge.gold.animate.move_to([badge.x_lad, target_y, 0]),
        swap(badge.label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_label
    badge.submobjects[4] = new_label
    scene.play(badge.hex.animate.scale(1.25), rate_func=there_and_back, run_time=0.22)


def slope_profile(u):
    """Normalized mountain cross-section height h in [0, 1] for u in [0, 1].
    Rolling foothills on the left rising smoothly into a clear rounded mountain peak.
    """
    hill1 = 0.20 * np.exp(-((u - 0.16) / 0.14) ** 2)
    hill2 = 0.13 * np.exp(-((u - 0.36) / 0.11) ** 2)
    peak = 0.88 * np.exp(-((u - 0.72) / 0.25) ** 2)
    shoulder = 0.26 * np.exp(-((u - 0.96) / 0.16) ** 2)
    return float(np.clip(0.06 + hill1 + hill2 + peak + shoulder, 0.0, 0.96))


def build_mountain(x0=-5.9, x1=5.9, y0=-2.65, height=4.4, n_pts=90, fill_opacity=0.22,
                   stroke_color=GRAY, stroke_width=3.5):
    """Build the schematic mountain cross-section polygon and helper mapping."""
    us = np.linspace(0.0, 1.0, n_pts)
    top_pts = [[x0 + u * (x1 - x0), y0 + slope_profile(u) * height, 0] for u in us]
    poly_pts = [[x0, y0, 0]] + top_pts + [[x1, y0, 0]]
    poly = Polygon(*poly_pts, stroke_color=stroke_color, stroke_width=stroke_width,
                   fill_color=GRAY, fill_opacity=fill_opacity)
    base = Line([x0, y0, 0], [x1, y0, 0], color=stroke_color, stroke_width=2.5)
    g = VGroup(poly, base)
    g.x0, g.x1, g.y0, g.height = x0, x1, y0, height
    g.poly = poly

    def surf_y(x):
        u = np.clip((x - x0) / (x1 - x0), 0.0, 1.0)
        return y0 + slope_profile(u) * height

    def band_poly(f_lo, f_hi, color=TEAL, opacity=0.42, stroke=TEAL, sw=2.0):
        """Return a polygon hugging the mountain surface between relative heights f_lo and f_hi."""
        y_lo = y0 + f_lo * height
        y_hi = y0 + f_hi * height
        xs = np.linspace(x0, x1, 140)
        # Keep segment on the main mountain slope (u >= 0.35) where the elevation band crosses
        upper, lower = [], []
        for x in xs:
            sy = surf_y(x)
            if y_lo <= sy <= y_hi:
                upper.append([x, sy, 0])
                lower.append([x, max(y0, sy - 0.30 * (height / 4.0)), 0])
        if len(upper) < 2:
            # fallback horizontal strip inside mountain
            return VGroup()
        pts = upper + list(reversed(lower))
        p = Polygon(*pts, fill_color=color, fill_opacity=opacity, stroke_color=stroke, stroke_width=sw)
        return p

    def iso_segment(f_h):
        """Horizontal endpoints across the mountain interior at relative height f_h."""
        yt = y0 + f_h * height
        xs = np.linspace(x0, x1, 300)
        inside = [x for x in xs if surf_y(x) >= yt]
        if len(inside) < 2:
            return np.array([x0, yt, 0]), np.array([x1, yt, 0])
        return np.array([inside[0], yt, 0]), np.array([inside[-1], yt, 0])

    g.surf_y = surf_y
    g.band_poly = band_poly
    g.iso_segment = iso_segment
    return g


def make_pin(pos, color=TEAL, scale=1.0):
    """Crisp map pin: circle head + tapered tip pointing to `pos`."""
    tip = np.array(pos, dtype=float)
    r = 0.13 * scale
    stem = Polygon(
        tip,
        tip + np.array([-r * 0.72, r * 1.45, 0]),
        tip + np.array([r * 0.72, r * 1.45, 0]),
        fill_color=color, fill_opacity=0.95, stroke_color=TEXT, stroke_width=1.4,
    )
    head = Circle(radius=r, fill_color=color, fill_opacity=1.0,
                  stroke_color=TEXT, stroke_width=1.6).move_to(tip + UP * (r * 1.85))
    inner = Dot(head.get_center(), radius=r * 0.36, color=BG)
    g = VGroup(stem, head, inner)
    g.tip = tip
    g.head = head
    return g


def smooth_envelope(points, pad=0.22, color=TEAL, fill_opacity=0.18, stroke_width=3.2, dashed=False):
    """Smooth closed curve around a list of 2D/3D points."""
    pts = np.array([p[:2] for p in points], dtype=float)
    c = pts.mean(axis=0)
    angles = np.linspace(0, TAU, 48, endpoint=False)
    # Directional max projection + smooth pad
    radii = []
    for a in angles:
        d = np.array([np.cos(a), np.sin(a)])
        proj = np.max((pts - c) @ d)
        radii.append(max(proj + pad, pad))
    # Smooth radii with small circular kernel
    r_arr = np.array(radii)
    k = np.array([0.15, 0.2, 0.3, 0.2, 0.15])
    r_sm = np.convolve(np.concatenate([r_arr[-2:], r_arr, r_arr[:2]]), k, mode="valid")
    curve_pts = [np.array([c[0] + r * np.cos(a), c[1] + r * np.sin(a), 0]) for r, a in zip(r_sm, angles)]
    if dashed:
        poly = Polygon(*curve_pts, stroke_color=color, stroke_width=stroke_width, fill_color=color,
                       fill_opacity=fill_opacity)
        return DashedVMobject(poly, num_dashes=28, dashed_ratio=0.55)
    poly = Polygon(*curve_pts, stroke_color=color, stroke_width=stroke_width, fill_color=color,
                   fill_opacity=fill_opacity)
    poly.make_smooth()
    return poly


def make_grid_cells(mtn, nx=10, ny=7):
    """Build grid cells clipped inside the mountain silhouette, with computed (T, R) coords."""
    rng = np.random.default_rng(19)
    cw = (mtn.x1 - mtn.x0) / nx
    ch = mtn.height / ny
    cells = []
    for ix in range(nx):
        for iy in range(ny):
            cx = mtn.x0 + (ix + 0.5) * cw
            cy = mtn.y0 + (iy + 0.5) * ch
            if cy <= mtn.surf_y(cx) - 0.05:
                elev = (cy - mtn.y0) / mtn.height  # 0..1
                # Temperature falls linearly with elevation (lapse rate); rainfall varies modestly
                temp = 0.88 - 0.72 * elev + float(rng.uniform(-0.04, 0.04))
                rain = 0.50 + 0.16 * (elev - 0.45) + float(rng.uniform(-0.11, 0.11))
                sq = Rectangle(width=cw - 0.03, height=ch - 0.03,
                               stroke_color=GRAY, stroke_width=1.2,
                               fill_color=GRAY, fill_opacity=0.14).move_to([cx, cy, 0])
                cells.append((sq, elev, temp, rain))
    return cells


def in_envelope_fn(t, r):
    """Analytic schematic envelope matching the mid-slope sighting cluster."""
    # Center near (T=0.50, R=0.52) corresponding to mid-slope elev ~0.50
    return ((t - 0.50) / 0.145) ** 2 + ((r - 0.52) / 0.22) ** 2 <= 1.0


def build_zoomed_slope(x0=-5.9, x1=-0.25, y0=-2.6, height=4.4, with_scale=True):
    """Zoomed-in right-facing mountain slope for velocity / predict / reveal / controls scenes."""
    us = np.linspace(0.0, 1.0, 60)
    # Smooth rising slope from left-bottom to right-top (clear vertical room for meter scale)
    ys = y0 + (0.06 + 0.88 * (us ** 0.92)) * height
    pts = [[x0, y0, 0]] + [[x0 + u * (x1 - x0), y, 0] for u, y in zip(us, ys)] + [[x1, y0, 0]]
    poly = Polygon(*pts, fill_color=GRAY, fill_opacity=0.20, stroke_color=GRAY, stroke_width=3.5)
    base = Line([x0, y0, 0], [x1, y0, 0], color=GRAY, stroke_width=2.5)
    g = VGroup(poly, base)
    g.x0, g.x1, g.y0, g.height = x0, x1, y0, height

    def surf_y(x):
        u = float(np.clip((x - x0) / (x1 - x0), 0.0, 1.0))
        return y0 + (0.06 + 0.88 * (u ** 0.92)) * height

    def x_at_y(y):
        fy = (y - y0) / height
        u = float(np.clip((max(fy - 0.06, 0.0) / 0.88) ** (1.0 / 0.92), 0.0, 1.0))
        return x0 + u * (x1 - x0)

    g.surf_y = surf_y
    g.x_at_y = x_at_y

    # Meter scale coordinates: 0 m -> y_zero, +60 m -> y_top60
    g.y_zero = y0 + 0.34 * height
    g.y_top60 = y0 + 0.88 * height

    def m_to_y(m):
        return g.y_zero + (m / 60.0) * (g.y_top60 - g.y_zero)

    g.m_to_y = m_to_y

    if with_scale:
        sx = x1 + 0.16
        axis = Line([sx, g.y_zero, 0], [sx, g.y_top60, 0], color=TEXT, stroke_width=2.8)
        ticks = VGroup()
        labels = VGroup()
        for m in (0, 10, 20, 30, 40, 50, 60):
            yy = m_to_y(m)
            ln = 0.14 if m % 20 == 0 else 0.09
            ticks.add(Line([sx - ln * 0.4, yy, 0], [sx + ln, yy, 0], color=TEXT, stroke_width=2.2))
            if m in (0, 20, 40, 60):
                txt = "0 m" if m == 0 else f"+{m} m"
                labels.add(M(txt, size=22, color=TEXT).next_to([sx + ln, yy, 0], RIGHT, buff=0.10))
        scale_grp = VGroup(axis, ticks, labels)
        g.scale_grp = scale_grp
        g.scale_x = sx
        g.add(scale_grp)
    return g


def make_species_band(slope, m_lo, m_hi, color=TEAL, opacity=0.45):
    """Band lying cleanly on the zoomed slope surface from meter height m_lo to m_hi."""
    y_lo = slope.m_to_y(m_lo)
    y_hi = slope.m_to_y(m_hi)
    xs = np.linspace(slope.x_at_y(y_lo), slope.x_at_y(y_hi), 28)
    upper = [[x, slope.surf_y(x), 0] for x in xs]
    lower = [[x, max(slope.y0, slope.surf_y(x) - 0.34), 0] for x in reversed(xs)]
    return Polygon(*(upper + lower), fill_color=color, fill_opacity=opacity,
                   stroke_color=color, stroke_width=2.2)


# ------------------------------------------------------------------ S00 HOOK
class S00G7Hook(SpokenScene):
    def construct(self):
        mtn = build_mountain(x0=-6.1, x1=6.1, y0=-2.65, height=4.55)
        self.play(FadeIn(mtn), run_time=0.7)

        # Five TEAL map pins on cool mid-slope (consistent positions used later in S02, S03)
        pin_us = [0.47, 0.52, 0.57, 0.62, 0.67]
        pins = VGroup()
        for u in pin_us:
            px = mtn.x0 + u * (mtn.x1 - mtn.x0)
            py = mtn.surf_y(px)
            pins.add(make_pin([px, py, 0], color=TEAL, scale=1.05))

        plant_lbl = T("wild plant", size=30, color=TEAL, weight=BOLD).move_to([-1.2, 2.55, 0])
        cool_lbl = T("cool slopes", size=28, color=TEXT).next_to(plant_lbl, DOWN, buff=0.16)
        cool_line = Line(
            [mtn.x0 + 0.45 * (mtn.x1 - mtn.x0), mtn.y0 + 0.42 * mtn.height, 0],
            [mtn.x0 + 0.90 * (mtn.x1 - mtn.x0), mtn.y0 + 0.42 * mtn.height, 0],
            color=TEAL, stroke_width=2.5,
        )
        cool_line.set_opacity(0.6)

        self.play(
            LaggedStart(*[FadeIn(p, shift=DOWN * 0.25) for p in pins], lag_ratio=0.16),
            FadeIn(plant_lbl),
            run_time=1.3,
        )
        self.at("cool slopes")
        self.play(FadeIn(cool_lbl), Create(cool_line), run_time=0.8)

        # Wait until "how" -> prepare warming question visual
        self.at("as climate warms")
        # Subtle CORAL heat-shimmer lines rising strictly above the lowland valley terrain
        warm_t = ValueTracker(0.0)
        shimmer_us = [0.06, 0.13, 0.20, 0.27, 0.34]

        def make_shimmer():
            t = warm_t.get_value()
            grp = VGroup()
            for i, u in enumerate(shimmer_us):
                base_x = mtn.x0 + u * (mtn.x1 - mtn.x0)
                base_y = mtn.surf_y(base_x) + 0.10 + 0.28 * t
                h = 1.05 + 0.18 * (i % 2)
                ys = np.linspace(base_y, base_y + h, 18)
                pts = [
                    [base_x + 0.085 * np.sin((y - base_y) * 6.5 - t * 8.0 + i * 1.1), y, 0]
                    for y in ys
                ]
                ln = VMobject(stroke_color=CORAL, stroke_width=3.2, stroke_opacity=0.65 - 0.06 * i)
                ln.set_points_smoothly(pts)
                ln.set_cap_style(CapStyleType.ROUND)
                ln.set_z_index(-1)
                grp.add(ln)
            return grp

        shimmer = always_redraw(make_shimmer)
        self.add(shimmer)

        # '?' chip positioned in open air above middle of slope (valley to peak), clear of outlines
        q_chip = boxed_label("?", color=GOLD, size=46, box=(0.90, 0.90), corner_radius=0.2)
        q_chip.move_to([-0.55, 0.65, 0])
        self.play(
            warm_t.animate.set_value(1.0),
            FadeIn(q_chip, scale=0.8),
            run_time=1.4,
            rate_func=smooth,
        )
        self.add(scope_tag("schematic", size=22, color=TEXT))
        self.finish()


# ------------------------------------------------------------------ S01 TITLE
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Species Distribution and Climate Modeling"


# ------------------------------------------------------------------ S02 RECIPE
class S02G7Recipe(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge)

        # Split layout: mountain map on left, climate recipe card on right
        mtn = build_mountain(x0=-6.15, x1=-0.55, y0=-2.55, height=3.6)
        pin_us = [0.47, 0.52, 0.57, 0.62, 0.67]
        pins = VGroup(*[
            make_pin([mtn.x0 + u * (mtn.x1 - mtn.x0), mtn.surf_y(mtn.x0 + u * (mtn.x1 - mtn.x0)), 0],
                     color=TEAL, scale=0.8)
            for u in pin_us
        ])
        self.add(mtn, pins)

        # Climate recipe card on the right
        card_box = RoundedRectangle(corner_radius=0.2, width=5.65, height=4.85,
                                    stroke_color=TEXT, stroke_width=2.5,
                                    fill_color=BG, fill_opacity=0.92).move_to([3.25, -0.15, 0])
        card_title = T("climate recipe", size=32, color=TEXT, weight=BOLD).move_to([3.25, 1.85, 0])
        card_sub = T("30-year average", size=24, color=TEAL).move_to([3.25, 1.32, 0])
        sdm_lbl = T("SDM = species distribution modeling", size=24, color=TEXT).move_to([2.45, 2.85, 0])

        self.play(FadeIn(card_box), FadeIn(card_title), run_time=0.7)
        self.at("sdm")
        self.play(FadeIn(sdm_lbl), run_time=0.6)

        # 30 seeded yearly ticks for warmth (CORAL) and rain (BLUE)
        self.at("uses")
        rng = np.random.default_rng(7)
        warmth_vals = rng.normal(0.50, 0.08, 30)
        rain_vals = rng.normal(0.52, 0.09, 30)
        # Inject one extreme spike on year index 21
        warmth_vals[21] = 0.94
        rain_vals[21] = 0.10

        x_left, x_right = 1.65, 5.65
        w_y, r_y = 0.25, -1.15
        w_lbl = T("warmth", size=26, color=CORAL, weight=BOLD).move_to([1.05, w_y, 0], aligned_edge=LEFT)
        w_lbl.shift(LEFT * 0.25)
        r_lbl = T("rain", size=26, color=BLUE, weight=BOLD).move_to([1.05, r_y, 0], aligned_edge=LEFT)
        r_lbl.shift(LEFT * 0.25)
        self.play(FadeIn(w_lbl), FadeIn(r_lbl), FadeIn(card_sub), run_time=0.6)

        w_ticks = VGroup()
        r_ticks = VGroup()
        for i in range(30):
            wx = x_left + 0.45 + warmth_vals[i] * (x_right - x_left - 0.55)
            rx = x_left + 0.45 + rain_vals[i] * (x_right - x_left - 0.55)
            w_ticks.add(Line([wx, w_y - 0.30, 0], [wx, w_y + 0.30, 0], color=CORAL, stroke_width=2.6))
            r_ticks.add(Line([rx, r_y - 0.30, 0], [rx, r_y + 0.30, 0], color=BLUE, stroke_width=2.6))

        self.play(
            LaggedStart(*[FadeIn(t) for t in w_ticks], lag_ratio=0.04),
            LaggedStart(*[FadeIn(t) for t in r_ticks], lag_ratio=0.04),
            run_time=1.8,
        )

        # Highlight one strange year spike
        self.at("one strange year")
        spike_lbl = T("one strange year", size=24, color=GOLD).move_to([3.55, -2.02, 0])
        self.play(
            w_ticks[21].animate.set_color(GOLD).scale(1.6),
            r_ticks[21].animate.set_color(GOLD).scale(1.6),
            FadeIn(spike_lbl),
            run_time=0.7,
        )
        self.wait(0.6)

        # Compress ticks into two clean 30-year range bands
        w_band = RoundedRectangle(corner_radius=0.10, width=1.15, height=0.52,
                                  fill_color=CORAL, fill_opacity=0.45,
                                  stroke_color=CORAL, stroke_width=3).move_to([3.95, w_y, 0])
        r_band = RoundedRectangle(corner_radius=0.10, width=1.25, height=0.52,
                                  fill_color=BLUE, fill_opacity=0.45,
                                  stroke_color=BLUE, stroke_width=3).move_to([4.05, r_y, 0])
        self.play(
            FadeOut(spike_lbl),
            ReplacementTransform(w_ticks, w_band),
            ReplacementTransform(r_ticks, r_band),
            run_time=1.1,
        )

        # Scan sweep across mountain map illuminating matching cool slopes in TEAL
        self.at("highlights")
        scan_x = ValueTracker(mtn.x0)
        scanner = always_redraw(lambda: Line(
            [scan_x.get_value(), mtn.y0, 0],
            [scan_x.get_value(), mtn.y0 + mtn.height + 0.15, 0],
            color=TEAL, stroke_width=4,
        ))
        match_band = mtn.band_poly(0.42, 0.72, color=TEAL, opacity=0.45, stroke=TEAL, sw=2.2)
        self.add(scanner)
        self.play(
            scan_x.animate.set_value(mtn.x1),
            FadeIn(match_band),
            run_time=1.6,
            rate_func=linear,
        )
        self.remove(scanner)
        self.add(scope_tag("schematic", size=22, color=TEXT))
        self.finish()


# ------------------------------------------------------------------ S03 ENVELOPE
class S03HsEnvelope(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        self.add(badge)

        mtn = build_mountain(x0=-6.15, x1=-0.55, y0=-2.55, height=3.6)
        pin_us = [0.47, 0.52, 0.57, 0.62, 0.67]
        pins = VGroup(*[
            make_pin([mtn.x0 + u * (mtn.x1 - mtn.x0), mtn.surf_y(mtn.x0 + u * (mtn.x1 - mtn.x0)), 0],
                     color=TEAL, scale=0.8)
            for u in pin_us
        ])
        self.add(mtn, pins)

        # Right plot (no diagonal dryness line)
        P = Plot(box=(0.95, 5.95, -2.15, 2.25), xr=(0, 1), yr=(0, 1),
                 xticks=(), yticks=(), xlabel="", ylabel="", color=TEXT, stroke=3)
        xl = T("temperature", size=26, color=CORAL, weight=BOLD).next_to(P.axes[0], DOWN, buff=0.22)
        yl = T("rainfall", size=26, color=BLUE, weight=BOLD).next_to(P.axes[1], UP, buff=0.16).align_to(P.axes[1], LEFT)
        stag = scope_tag("schematic", size=22, color=TEXT)

        # Hop badge on first spoken words
        self.at("to build it")
        hop_badge(self, badge, 1, run_time=0.6)

        self.play(Create(P.axes), FadeIn(xl), FadeIn(yl), FadeIn(stag), run_time=0.9)

        # 5 computed (temp, rain) pairs from the 5 pins
        coords = [(0.56, 0.43), (0.50, 0.58), (0.46, 0.49), (0.54, 0.62), (0.42, 0.54)]
        plot_dots = VGroup()
        for t_v, r_v in coords:
            plot_dots.add(Dot(P.pt(t_v, r_v), radius=0.11, color=TEAL, stroke_color=TEXT, stroke_width=1.8))

        self.at("match")
        # Each pin sends a dot flying to its (temperature, rainfall) coordinate on the plot
        for p, pd in zip(pins, plot_dots):
            fly = Dot(p.head.get_center(), radius=0.10, color=TEAL, stroke_color=TEXT, stroke_width=1.5)
            self.play(fly.animate(path_arc=-0.35).move_to(pd.get_center()), run_time=0.45)
            self.remove(fly)
            self.add(pd)

        self.at("climate envelope")
        env = smooth_envelope([d.get_center() for d in plot_dots], pad=0.38, color=TEAL, fill_opacity=0.20)
        env_lbl = T("climate envelope", size=26, color=TEAL, weight=BOLD).move_to([3.45, 1.85, 0])
        self.play(Create(env), FadeIn(env_lbl), run_time=2.0)

        self.at("first guess")
        sub_lbl = T("estimated niche", size=24, color=TEXT).next_to(env_lbl, DOWN, buff=0.14)
        self.play(FadeIn(sub_lbl), run_time=1.2)

        # Highlight dots in sequence while narrator explains replacement without newcomers
        self.at("replaces")
        self.play(
            LaggedStart(*[Indicate(d, color=TEAL, scale_factor=1.35) for d in plot_dots], lag_ratio=0.25),
            run_time=2.2,
        )
        self.finish()


# ------------------------------------------------------------------ S04 PROJECT
class S04HsProject(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        mtn = build_mountain(x0=-6.15, x1=-0.55, y0=-2.55, height=3.6)
        raw_cells = make_grid_cells(mtn, nx=10, ny=7)
        cw = (mtn.x1 - mtn.x0) / 10
        ch = mtn.height / 7

        def clip_cell_to_mtn(rect):
            """Clip a grid cell rectangle strictly below the mountain surface silhouette."""
            cx, cy = rect.get_center()[:2]
            x_l = cx - rect.width / 2
            x_r = cx + rect.width / 2
            y_b = cy - rect.height / 2
            y_t = cy + rect.height / 2
            xs = np.linspace(x_l, x_r, 9)
            top_pts = [[x, min(y_t, mtn.surf_y(x) - 0.015), 0] for x in xs]
            if max(p[1] for p in top_pts) <= y_b + 0.02:
                return rect
            pts = [[x_l, y_b, 0], [x_r, y_b, 0]] + list(reversed(top_pts))
            return Polygon(
                *pts,
                stroke_color=GRAY,
                stroke_width=1.2,
                fill_color=GRAY,
                fill_opacity=0.14,
            )

        cells = []
        for sq, elev, t0, r0 in raw_cells:
            clipped = clip_cell_to_mtn(sq)
            ix = int(round((sq.get_center()[0] - mtn.x0) / cw - 0.5))
            iy = int(round((sq.get_center()[1] - mtn.y0) / ch - 0.5))
            cells.append((clipped, elev, t0, r0, ix, iy))
        cell_group = VGroup(*[c[0] for c in cells])

        P = Plot(box=(0.95, 5.95, -2.15, 2.25), xr=(0, 1), yr=(0, 1),
                 xticks=(), yticks=(), xlabel="", ylabel="", color=TEXT, stroke=3)
        xl = T("temperature", size=26, color=CORAL, weight=BOLD).next_to(P.axes[0], DOWN, buff=0.22)
        yl = T("rainfall", size=26, color=BLUE, weight=BOLD).next_to(P.axes[1], UP, buff=0.16).align_to(P.axes[1], LEFT)

        # Schematic envelope on plot (analytic ellipse matching in_envelope_fn)
        env = Ellipse(width=0.29 * 5.0, height=0.44 * 4.4,
                      stroke_color=TEAL, stroke_width=3.2,
                      fill_color=TEAL, fill_opacity=0.16).move_to(P.pt(0.50, 0.52))
        env_lbl = T("climate envelope", size=24, color=TEAL, weight=BOLD).next_to(env, UP, buff=0.14)

        self.add(mtn, cell_group, P.axes, xl, yl, env, env_lbl)

        # ValueTracker for warming shift dT (0 = present climate, 0.18 = warming scenario)
        dT = ValueTracker(0.0)

        # Live dots inside plot driven by dT
        live_dots = VGroup()
        for sq, elev, t0, r0, ix, iy in cells:
            def _mk_dot(t0=t0, r0=r0):
                tt = np.clip(t0 + dT.get_value(), 0.03, 0.97)
                inside = in_envelope_fn(tt, r0)
                return Dot(P.pt(tt, r0), radius=0.075,
                           color=TEAL if inside else GRAY,
                           fill_opacity=0.95 if inside else 0.55)
            live_dots.add(always_redraw(_mk_dot))

        self.add(live_dots)

        # Scan sweep lights up grid squares whose climate falls inside envelope
        self.at("highlights")
        scan_x = ValueTracker(mtn.x0)
        scanner = always_redraw(lambda: Line(
            [scan_x.get_value(), mtn.y0, 0],
            [scan_x.get_value(), mtn.y0 + mtn.height + 0.15, 0],
            color=TEAL, stroke_width=3.5,
        ))
        self.add(scanner)

        suit_anims = []
        for sq, elev, t0, r0, ix, iy in cells:
            if in_envelope_fn(t0, r0):
                suit_anims.append(sq.animate.set_fill(TEAL, opacity=0.68).set_stroke(TEAL, width=1.6))
        self.play(
            scan_x.animate.set_value(mtn.x1),
            *suit_anims,
            run_time=1.8,
            rate_func=linear,
        )
        self.remove(scanner)

        suit_lbl = T("suitable climate", size=24, color=TEAL, weight=BOLD).move_to([-3.35, -3.05, 0])
        self.play(FadeIn(suit_lbl), run_time=0.5)

        # Warming scenario: push every dot rightward, update map squares live!
        self.at("warming scenario")
        fixed_tag = T("rainfall held fixed (schematic)", size=22, color=TEXT).move_to([4.45, 2.55, 0])
        w_arrow = Arrow([1.65, -1.15, 0], [3.65, -1.15, 0], color=CORAL, stroke_width=5, buff=0)
        w_lbl = T("warming scenario", size=22, color=CORAL, weight=BOLD).next_to(w_arrow, DOWN, buff=0.10)
        self.play(FadeIn(fixed_tag), GrowArrow(w_arrow), FadeIn(w_lbl), run_time=0.8)

        # Switch cell coloring to live updater driven by dT
        for sq, elev, t0, r0, ix, iy in cells:
            def _upd_sq(m, t0=t0, r0=r0):
                inside = in_envelope_fn(t0 + dT.get_value(), r0)
                if inside:
                    m.set_fill(TEAL, opacity=0.72)
                    m.set_stroke(TEAL, width=1.8)
                else:
                    m.set_fill(GRAY, opacity=0.14)
                    m.set_stroke(GRAY, width=1.2)
            sq.add_updater(_upd_sq)

        proj_lbl = T("projected, if this scenario", size=22, color=TEAL, weight=BOLD).move_to([-3.35, -3.05, 0])
        dT_target = 0.18
        self.play(
            dT.animate.set_value(dT_target),
            FadeOut(suit_lbl, run_time=0.45),
            run_time=2.6,
            rate_func=smooth,
        )
        self.play(FadeIn(proj_lbl), run_time=0.45)
        # Clear updaters and add dashed outline hugging the exact outer edges of active projected cells
        for sq, *_ in cells:
            sq.clear_updaters()

        active_set = {
            (ix, iy)
            for sq, elev, t0, r0, ix, iy in cells
            if in_envelope_fn(t0 + dT_target, r0)
        }
        pad_x, pad_y = 0.015, 0.015
        edge_segs = VGroup()
        for ix, iy in active_set:
            x_l = mtn.x0 + ix * cw
            x_r = mtn.x0 + (ix + 1) * cw
            y_b = mtn.y0 + iy * ch
            y_t = mtn.y0 + (iy + 1) * ch
            # Bottom edge
            if (ix, iy - 1) not in active_set:
                edge_segs.add(DashedLine([x_l - pad_x, y_b - pad_y, 0], [x_r + pad_x, y_b - pad_y, 0],
                                         color=TEAL, stroke_width=3.6, dash_length=0.12))
            # Top edge (clamped smoothly to mountain surface silhouette)
            if (ix, iy + 1) not in active_set:
                xs = np.linspace(x_l, x_r, 9)
                top_pts = [[x, min(y_t + pad_y, mtn.surf_y(x) + 0.015), 0] for x in xs]
                top_poly = VMobject(stroke_color=TEAL, stroke_width=3.6)
                top_poly.set_points_as_corners(top_pts)
                edge_segs.add(DashedVMobject(top_poly, num_dashes=4, dashed_ratio=0.58))
            # Left edge
            if (ix - 1, iy) not in active_set:
                yt_l = min(y_t + pad_y, mtn.surf_y(x_l) + 0.015)
                edge_segs.add(DashedLine([x_l - pad_x, y_b - pad_y, 0], [x_l - pad_x, yt_l, 0],
                                         color=TEAL, stroke_width=3.6, dash_length=0.12))
            # Right edge
            if (ix + 1, iy) not in active_set:
                yt_r = min(y_t + pad_y, mtn.surf_y(x_r) + 0.015)
                edge_segs.add(DashedLine([x_r + pad_x, y_b - pad_y, 0], [x_r + pad_x, yt_r, 0],
                                         color=TEAL, stroke_width=3.6, dash_length=0.12))
        self.play(Create(edge_segs), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S05 USES
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        # 1. Conservation planner: shaded refuge outline + shield icon
        refuge = RoundedRectangle(corner_radius=0.35, width=2.2, height=1.85,
                                  fill_color=TEAL, fill_opacity=0.22,
                                  stroke_color=TEAL, stroke_width=3.2)
        shield = Polygon(
            [0, 0.58, 0], [0.46, 0.36, 0], [0.38, -0.22, 0],
            [0, -0.58, 0], [-0.38, -0.22, 0], [-0.46, 0.36, 0],
            fill_color=TEAL, fill_opacity=0.55, stroke_color=TEXT, stroke_width=2.5,
        ).move_to(refuge)
        lbl1 = T("conservation planner", size=26, color=TEXT, weight=BOLD).next_to(refuge, DOWN, buff=0.32)
        g1 = VGroup(refuge, shield, lbl1).move_to([-4.15, -0.35, 0])

        # 2. Crop scientist: gridded field icon + CORAL thermometer
        field = Rectangle(width=1.85, height=1.55, fill_color=GRAY, fill_opacity=0.18,
                          stroke_color=TEXT, stroke_width=2.5)
        grid_lines = VGroup(
            *[Line(field.get_left() + UP * y, field.get_right() + UP * y, color=GRAY, stroke_width=1.8)
              for y in (-0.38, 0.0, 0.38)],
            *[Line(field.get_bottom() + RIGHT * x, field.get_top() + RIGHT * x, color=GRAY, stroke_width=1.8)
              for x in (-0.46, 0.0, 0.46)],
        )
        t_stem = RoundedRectangle(corner_radius=0.11, width=0.22, height=1.25,
                                  stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.9)
        t_bulb = Circle(radius=0.22, stroke_color=TEXT, stroke_width=2.5,
                        fill_color=CORAL, fill_opacity=1.0).move_to(t_stem.get_bottom() + UP * 0.04)
        t_col = Rectangle(width=0.10, height=0.25, fill_color=CORAL, fill_opacity=1.0, stroke_width=0)
        t_col.move_to(t_bulb.get_center() + UP * 0.25)
        thermo = VGroup(t_stem, t_col, t_bulb).move_to(field.get_right() + RIGHT * 0.35)
        icon2 = VGroup(field, grid_lines, thermo)
        lbl2 = T("crop scientist", size=26, color=TEXT, weight=BOLD).next_to(icon2, DOWN, buff=0.32)
        g2 = VGroup(icon2, lbl2).move_to([0.05, -0.35, 0])

        # 3. Epidemiologist: clean shaded circular zone + medical cross badge
        zone = Circle(radius=0.95, fill_color=CORAL, fill_opacity=0.20, stroke_color=CORAL, stroke_width=3.2)
        cross_v = Rectangle(width=0.24, height=0.72, fill_color=TEXT, fill_opacity=1.0, stroke_width=0)
        cross_h = Rectangle(width=0.72, height=0.24, fill_color=TEXT, fill_opacity=1.0, stroke_width=0)
        cross = VGroup(cross_v, cross_h).move_to(zone)
        lbl3 = T("epidemiologist", size=26, color=TEXT, weight=BOLD).next_to(zone, DOWN, buff=0.32)
        g3 = VGroup(zone, cross, lbl3).move_to([4.15, -0.35, 0])

        self.at("conservation")
        self.play(FadeIn(g1, scale=0.88), run_time=0.8)
        self.play(shield.animate.scale(1.16), rate_func=there_and_back, run_time=0.6)

        self.at("crop")
        self.play(FadeIn(g2, scale=0.88), run_time=0.8)
        # Thermometer column rises as narrator describes warming regions
        self.play(
            t_col.animate.stretch_to_fit_height(0.85, about_edge=DOWN),
            run_time=1.0,
        )

        self.at("epidemiologists")
        self.play(FadeIn(g3, scale=0.88), run_time=0.8)
        # Zone expands cleanly as narrator says disease zones could spread
        self.play(zone.animate.scale(1.18), run_time=1.0)
        self.finish()


# ------------------------------------------------------------------ S06 VELOCITY
class S06ColVelocity(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        self.add(badge)

        slope = build_zoomed_slope(x0=-5.9, x1=-0.45, y0=-2.55, height=4.15, with_scale=False)
        plant_band = make_species_band(slope, 0, 12, color=TEAL, opacity=0.48)
        self.add(slope, plant_band)

        # Hop badge to College on first spoken words
        self.at("if temperature sets")
        hop_badge(self, badge, 2, run_time=0.6)

        # Track an isotherm gliding slowly upward
        iso_h = ValueTracker(0.0)
        self.at("track")
        iso_line = always_redraw(lambda: Line(
            [slope.x0, slope.m_to_y(iso_h.get_value()), 0],
            [slope.x1, slope.m_to_y(iso_h.get_value()), 0],
            color=CORAL, stroke_width=4.5,
        ))
        iso_lbl = T("isotherm", size=26, color=CORAL, weight=BOLD)
        iso_lbl.next_to([slope.x0 + 0.15, slope.m_to_y(0.0), 0], UP, buff=0.22).align_to([slope.x0 + 0.15, 0, 0], LEFT)
        self.play(Create(iso_line), FadeIn(iso_lbl), run_time=0.8)

        # Stacked fraction formula on right while isotherm glides smoothly uphill
        eq_l = T("climate velocity  =", size=28, color=TEXT, weight=BOLD).move_to([2.8, 1.45, 0])
        num_t = T("warming", size=28, color=CORAL, weight=BOLD).move_to([3.35, 0.55, 0])
        bar = Line([1.35, 0.12, 0], [5.35, 0.12, 0], color=TEXT, stroke_width=3.5)
        den_t = T("cooling per 100 m", size=28, color=TEXT, weight=BOLD).move_to([3.35, -0.35, 0])

        self.play(
            iso_h.animate.set_value(14.0),
            iso_lbl.animate.shift(UP * (slope.m_to_y(14.0) - slope.m_to_y(0.0))),
            run_time=3.0,
            rate_func=linear,
        )
        self.at("climate velocity")
        self.play(
            FadeIn(eq_l),
            iso_h.animate.set_value(20.0),
            iso_lbl.animate.shift(UP * (slope.m_to_y(20.0) - slope.m_to_y(14.0))),
            run_time=1.4,
            rate_func=linear,
        )
        self.at("warming")
        self.play(
            FadeIn(num_t), Create(bar),
            iso_h.animate.set_value(24.0),
            iso_lbl.animate.shift(UP * (slope.m_to_y(24.0) - slope.m_to_y(20.0))),
            run_time=0.9,
            rate_func=linear,
        )
        self.at("cooling")
        self.play(
            FadeIn(den_t),
            iso_h.animate.set_value(28.0),
            iso_lbl.animate.shift(UP * (slope.m_to_y(28.0) - slope.m_to_y(24.0))),
            run_time=1.5,
            rate_func=linear,
        )

        # Steeper cooling vs slower cooling bars
        self.at("steeper")
        formula = VGroup(eq_l, num_t, bar, den_t)
        self.play(FadeOut(formula), run_time=0.45)

        step_tag = T("1 °C steps", size=24, color=CORAL, weight=BOLD).move_to([3.25, 2.35, 0])
        bar1 = Line([1.65, -1.9, 0], [1.65, 1.5, 0], color=TEXT, stroke_width=3.5)
        bar2 = Line([4.35, -1.9, 0], [4.35, 1.5, 0], color=TEXT, stroke_width=3.5)
        t1 = VGroup(*[
            Line([1.45, -1.8 + i * 0.38, 0], [1.85, -1.8 + i * 0.38, 0], color=CORAL, stroke_width=2.8)
            for i in range(9)
        ])
        t2 = VGroup(*[
            Line([4.15, -1.8 + i * 0.80, 0], [4.55, -1.8 + i * 0.80, 0], color=CORAL, stroke_width=2.8)
            for i in range(5)
        ])
        l1 = T("steeper cooling", size=24, color=TEXT).move_to([1.65, -2.35, 0])
        l2 = T("slower cooling", size=24, color=TEXT).move_to([4.35, -2.35, 0])

        self.play(FadeIn(step_tag), Create(bar1), Create(bar2), FadeIn(t1), FadeIn(t2),
                  FadeIn(l1), FadeIn(l2), run_time=0.8)

        # Climb arrows: steeper bar gets shorter climb arrow than slower bar
        arr1 = Arrow([2.15, -1.8, 0], [2.15, -1.8 + 0.76, 0], color=CORAL, stroke_width=6, buff=0)
        arr2 = Arrow([4.85, -1.8, 0], [4.85, -1.8 + 1.60, 0], color=CORAL, stroke_width=6, buff=0)
        self.play(GrowArrow(arr1), GrowArrow(arr2), run_time=1.0)
        self.finish()


# ------------------------------------------------------------------ S07 PREDICT
def _build_predict_world():
    slope = build_zoomed_slope(x0=-6.15, x1=-1.20, y0=-2.05, height=3.85, with_scale=True)
    # Species band upper edge starts at 0 m, aligned with isotherm
    plant_band = make_species_band(slope, -18, 0, color=TEAL, opacity=0.48)
    iso = Line([slope.x0, slope.m_to_y(0), 0], [slope.x1, slope.m_to_y(0), 0],
               color=CORAL, stroke_width=4.5)
    iso_lbl = T("isotherm", size=24, color=CORAL, weight=BOLD).next_to(
        [slope.x0 + 0.06, slope.m_to_y(0), 0], UP, buff=0.22
    ).align_to([slope.x0 + 0.06, 0, 0], LEFT)
    bar = Line([1.15, 0.25, 0], [5.75, 0.25, 0], color=TEXT, stroke_width=3.5)
    eq_title = T("climate velocity =", size=28, color=TEXT, weight=BOLD).move_to([3.45, 1.85, 0])
    num = M("0.3 °C / decade", size=30, color=CORAL).move_to([3.45, 0.72, 0])
    den = M("0.6 °C / 100 m", size=30, color=TEXT).move_to([3.45, -0.22, 0])
    return VGroup(slope, plant_band, iso, iso_lbl), VGroup(eq_title, bar, num, den)


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        left_w, right_w = _build_predict_world()
        eq_title, bar, num, den = right_w
        self.add(left_w, eq_title, bar)
        self.add(scope_tag("schematic", size=22, color=TEXT))

        self.at("warms")
        self.play(FadeIn(num, shift=DOWN * 0.25), run_time=1.4)

        self.at("cools")
        self.play(FadeIn(den, shift=UP * 0.25), run_time=1.4)

        self.at("how far")
        q = question_card("How far uphill each decade?", y=-3.05, color=GOLD, size=30, max_w=9.5)
        self.play(FadeIn(q.question), run_time=1.2)
        self.finish()


# ------------------------------------------------------------------ S08 PAUSE
class S08Pause(PredictPause):
    QUESTION = "How far uphill each decade?"
    SECONDS = 4.5
    RING_AT = (5.85, -2.05, 0)
    CARD = {"y": -3.05, "size": 30, "max_w": 9.5}

    def backdrop(self):
        left_w, right_w = _build_predict_world()
        return VGroup(left_w, right_w, scope_tag("schematic", size=22, color=TEXT))


# ------------------------------------------------------------------ S09 REVEAL
class S09ColReveal(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        slope = build_zoomed_slope(x0=-6.15, x1=-1.20, y0=-2.05, height=3.85, with_scale=True)
        self.add(slope)
        self.add(scope_tag("schematic", size=22, color=TEXT))

        iso_m = ValueTracker(0.0)

        iso_line = always_redraw(lambda: Line(
            [slope.x0, slope.m_to_y(iso_m.get_value()), 0],
            [slope.x1, slope.m_to_y(iso_m.get_value()), 0],
            color=CORAL, stroke_width=4.5,
        ))
        iso_num = always_redraw(lambda: M(
            f"+{iso_m.get_value():.0f} m", size=24, color=CORAL
        ).move_to([slope.x0 + 0.65, slope.m_to_y(iso_m.get_value()) + 0.24, 0]))

        # Direct polygon transform ensures species band top edge rises smoothly from 0 m to +11 m
        sp_band = make_species_band(slope, -18, 0.0, color=TEAL, opacity=0.48)
        sp_band_11 = make_species_band(slope, -18, 11.0, color=TEAL, opacity=0.48)

        self.add(sp_band, iso_line, iso_num)

        # Arithmetic steps on right (well clear of meter scale labels at x ~ -0.35)
        step1 = M("0.3 ÷ 0.6 = 0.5", size=28, color=TEXT).move_to([3.45, 1.55, 0])
        step2 = M("0.5 × 100 m = 50 m / dec", size=26, color=CORAL).move_to([3.45, 0.72, 0])
        self.at("0")
        self.play(FadeIn(step1), iso_m.animate.set_value(20.0), run_time=1.8, rate_func=linear)
        self.at("times")
        self.play(FadeIn(step2), iso_m.animate.set_value(50.0), run_time=2.2, rate_func=smooth)

        # Observed median land species shift: +11 m
        self.at("yet")
        med_lbl = T("observed median, land species", size=23, color=TEAL, weight=BOLD).move_to([3.45, -0.25, 0])
        self.play(FadeIn(med_lbl), Transform(sp_band, sp_band_11), run_time=2.4, rate_func=smooth)

        # GOLD vertical bracket aligned directly to the top edge of the +11 m species band and +50 m isotherm
        bx = slope.x_at_y(slope.m_to_y(11.0))
        br_v = Line([bx, slope.m_to_y(11.0), 0], [bx, slope.m_to_y(50.0), 0], color=GOLD, stroke_width=4.5)
        br_t = Line([bx - 0.14, slope.m_to_y(50.0), 0], [bx + 0.14, slope.m_to_y(50.0), 0], color=GOLD, stroke_width=4.0)
        br_b = Line([bx - 0.14, slope.m_to_y(11.0), 0], [bx + 0.14, slope.m_to_y(11.0), 0], color=GOLD, stroke_width=4.0)
        lag_lbl = T("lag", size=28, color=GOLD, weight=BOLD).next_to(br_v, LEFT, buff=0.14)
        self.play(Create(br_v), Create(br_t), Create(br_b), FadeIn(lag_lbl), run_time=1.2)

        # Share kept up with: 11 / 50 = 22% matched
        self.at("percent")
        pct_lbl = M("11 ÷ 50 = 22% matched", size=28, color=TEAL).move_to([3.45, -1.25, 0])
        self.play(FadeIn(pct_lbl), run_time=1.2)
        self.finish()


# ------------------------------------------------------------------ S10 LIMITS
class S10GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        mtn = build_mountain(x0=-6.15, x1=-0.55, y0=-2.55, height=3.6)
        occ_band = mtn.band_poly(0.45, 0.72, color=TEAL, opacity=0.48, stroke=TEAL, sw=2.2)

        P = Plot(box=(0.95, 5.95, -2.15, 2.25), xr=(0, 1), yr=(0, 1),
                 xticks=(), yticks=(), xlabel="", ylabel="", color=TEXT, stroke=3)
        xl = T("temperature", size=24, color=CORAL, weight=BOLD).next_to(P.axes[0], DOWN, buff=0.18)
        yl = T("rainfall", size=24, color=BLUE, weight=BOLD).next_to(P.axes[1], UP, buff=0.14).align_to(P.axes[1], LEFT)
        self.add(mtn, occ_band, P.axes, xl, yl, scope_tag("schematic", size=22, color=TEXT))

        # Hop badge to Graduate on first spoken words
        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # Occupied solid TEAL envelope vs dashed full niche
        occ_env = Ellipse(width=1.88, height=1.62, stroke_color=TEAL, stroke_width=3.5,
                          fill_color=TEAL, fill_opacity=0.22).move_to(P.pt(0.50, 0.52))
        occ_lbl = T("occupied", size=22, color=TEAL, weight=BOLD).move_to(occ_env.get_center())
        self.at("sightings")
        self.play(Create(occ_env), FadeIn(occ_lbl), run_time=0.8)

        full_env = DashedVMobject(
            Ellipse(width=2.95, height=2.65, stroke_color=TEXT, stroke_width=3.0).move_to(P.pt(0.50, 0.52)),
            num_dashes=32, dashed_ratio=0.55,
        )
        full_lbl = T("full niche", size=24, color=TEXT, weight=BOLD).next_to(full_env, UP, buff=0.12)
        self.at("not the full")
        self.play(Create(full_env), FadeIn(full_lbl), run_time=0.9)

        # Unreached suitable site -> GOLD missed region
        self.at("unreached")
        unr_patch = mtn.band_poly(0.73, 0.88, color=GOLD, opacity=0.65, stroke=GOLD, sw=2.5)
        missed_arc = Arc(radius=1.18, start_angle=PI * 0.68, angle=PI * 0.64,
                         arc_center=P.pt(0.50, 0.52), stroke_color=GOLD, stroke_width=14,
                         stroke_opacity=0.55)
        missed_lbl = T("missed", size=22, color=GOLD, weight=BOLD).move_to([1.68, 1.38, 0])
        self.play(FadeIn(unr_patch), Create(missed_arc), FadeIn(missed_lbl), run_time=1.0)

        # Sink lower (warmer) on slope + streaming TEAL seed arrows + bulging envelope
        self.at("a sink")
        sink_patch = mtn.band_poly(0.24, 0.38, color=GOLD, opacity=0.65, stroke=GOLD, sw=2.5)
        sink_lbl = T("sink", size=24, color=GOLD, weight=BOLD).move_to([-4.05, -2.02, 0])
        self.play(FadeIn(sink_patch), FadeIn(sink_lbl), run_time=0.8)

        # Seed arrows streaming downhill from main TEAL band to sink patch
        self.at("arriving seeds")
        seeds_lbl = T("seeds", size=22, color=TEAL, weight=BOLD).move_to([-4.65, -0.35, 0])
        arr_a = CurvedArrow([-3.1, -0.65, 0], [-3.85, -1.42, 0], angle=0.35, color=TEAL, stroke_width=3.2)
        arr_b = CurvedArrow([-2.7, -0.52, 0], [-3.35, -1.42, 0], angle=0.35, color=TEAL, stroke_width=3.2)
        self.play(Create(arr_a), Create(arr_b), FadeIn(seeds_lbl), run_time=1.0)

        self.at("stretches")
        bulged = Ellipse(width=3.05, height=1.62, stroke_color=TEAL, stroke_width=3.5,
                         fill_color=TEAL, fill_opacity=0.18).move_to(P.pt(0.62, 0.52))
        self.play(Transform(occ_env, bulged), run_time=1.2)
        self.finish()


# ------------------------------------------------------------------ S11 CONTROLS
class S11GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        slope = build_zoomed_slope(x0=-5.9, x1=0.65, y0=-2.55, height=4.4, with_scale=False)
        band = make_species_band(slope, -18, 8, color=TEAL, opacity=0.45)
        self.add(slope, band, scope_tag("schematic", size=22, color=TEXT))

        # Two transplant pin pairs: inside control (strictly inside TEAL band -5.16..-3.48) vs beyond edge
        px_in1, px_in2 = -4.70, -3.95
        px_out1, px_out2 = -1.95, -1.25
        in_pins = VGroup(
            make_pin([px_in1, slope.surf_y(px_in1), 0], color=TEAL, scale=0.95),
            make_pin([px_in2, slope.surf_y(px_in2), 0], color=TEAL, scale=0.95),
        )
        out_pins = VGroup(
            make_pin([px_out1, slope.surf_y(px_out1), 0], color=TEAL, scale=0.95),
            make_pin([px_out2, slope.surf_y(px_out2), 0], color=TEAL, scale=0.95),
        )
        in_lbl = T("inside control", size=24, color=TEXT).move_to([-4.32, -2.95, 0])
        out_lbl = T("beyond edge", size=24, color=TEXT).move_to([-1.60, -2.95, 0])

        self.at("inside")
        self.play(FadeIn(in_pins), FadeIn(in_lbl), run_time=0.7)
        self.at("beyond")
        self.play(FadeIn(out_pins), FadeIn(out_lbl), run_time=0.7)

        # State box at right for the single active conclusion tag
        tag_pos = [3.65, 0.25, 0]

        # State 1: only outside plants fail
        self.at("if only")
        t1 = boxed_label("conditions set the edge", color=TEAL, size=26, pad=0.28).move_to(tag_pos)
        self.play(
            *[p.head.animate.set_fill(TEAL, opacity=1.0) for p in in_pins],
            *[p.animate.set_color(GRAY).set_opacity(0.45) for p in out_pins],
            FadeIn(t1),
            run_time=1.0,
        )

        # State 2: clear state 1 first, then beyond-edge thrive
        self.at("if they thrive")
        t2 = boxed_label("unreached site", color=TEAL, size=26, pad=0.28).move_to(tag_pos)
        self.play(
            FadeOut(t1),
            *[p.animate.set_color(TEAL).set_opacity(1.0) for p in out_pins],
            run_time=0.5,
        )
        self.play(
            *[p.animate.scale(1.18) for p in out_pins],
            FadeIn(t2),
            rate_func=smooth,
            run_time=0.8,
        )

        # State 3: clear state 2 first, storm cloud slides in, BOTH dim GOLD
        self.at("if inside")
        t3 = boxed_label("inconclusive", color=GOLD, size=26, pad=0.28).move_to(tag_pos)
        cloud = VGroup(
            Circle(radius=0.38, fill_color=GRAY, fill_opacity=0.85, stroke_width=0).shift(LEFT * 0.35),
            Circle(radius=0.46, fill_color=GRAY, fill_opacity=0.85, stroke_width=0).shift(UP * 0.14),
            Circle(radius=0.36, fill_color=GRAY, fill_opacity=0.85, stroke_width=0).shift(RIGHT * 0.38),
        ).move_to([-2.2, 2.35, 0])
        self.play(FadeOut(t2), FadeIn(cloud, shift=DOWN * 0.25), run_time=0.6)
        self.play(
            *[p.animate.set_color(GOLD).set_opacity(0.85) for p in (*in_pins, *out_pins)],
            FadeIn(t3),
            run_time=0.9,
        )
        self.finish()


# ------------------------------------------------------------------ S11B SHADE
class S11bGradShade(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        # Two CORAL thermometers side by side (spaced wider so 'peak heat' sits cleanly between)
        def make_thermo(cx, col_h, label_text):
            stem = RoundedRectangle(corner_radius=0.22, width=0.52, height=3.45,
                                    stroke_color=TEXT, stroke_width=3.2,
                                    fill_color=BG, fill_opacity=0.9).move_to([cx, 0.05, 0])
            bulb = Circle(radius=0.46, stroke_color=TEXT, stroke_width=3.2,
                          fill_color=CORAL, fill_opacity=1.0).move_to([cx, -1.72, 0])
            col = Rectangle(width=0.26, height=0.25, fill_color=CORAL, fill_opacity=1.0, stroke_width=0)
            col.move_to([cx, -1.52 + 0.125, 0])
            lbl = T(label_text, size=26, color=TEXT, weight=BOLD).move_to([cx, -2.65, 0])
            return VGroup(stem, col, bulb, lbl), col, col_h

        g_open, col_open, h_open = make_thermo(-2.35, 2.85, "open station")
        g_shade, col_shade, h_shade = make_thermo(2.35, 1.75, "forest shade")

        # PURPLE forest shade canopy bar above right thermometer
        canopy = RoundedRectangle(corner_radius=0.25, width=2.85, height=0.58,
                                  fill_color=PURPLE, fill_opacity=0.55,
                                  stroke_color=PURPLE, stroke_width=3.2).move_to([2.35, 2.25, 0])
        can_lbl = T("forest shade", size=24, color=TEXT, weight=BOLD).move_to(canopy)

        # Show both thermometer frames immediately (no empty opening frame!)
        self.add(g_open, g_shade, scope_tag("schematic", size=22, color=TEXT))
        self.play(col_open.animate.stretch_to_fit_height(h_open, about_edge=DOWN), run_time=1.8)
        self.at("forest shade")
        self.play(
            FadeIn(canopy), FadeIn(can_lbl),
            col_shade.animate.stretch_to_fit_height(h_shade, about_edge=DOWN),
            run_time=1.2,
        )

        # Bracket between the two column tops labeled 'peak heat'
        self.at("overstating")
        top_o = -1.52 + h_open
        top_s = -1.52 + h_shade
        bx = -0.35
        b_v = Line([bx, top_s, 0], [bx, top_o, 0], color=CORAL, stroke_width=4.5)
        b_t = Line([bx - 0.16, top_o, 0], [bx + 0.16, top_o, 0], color=CORAL, stroke_width=3.8)
        b_b = Line([bx - 0.16, top_s, 0], [bx + 0.16, top_s, 0], color=CORAL, stroke_width=3.8)
        pk_lbl = T("peak heat", size=26, color=CORAL, weight=BOLD).next_to(b_v, RIGHT, buff=0.14)
        self.play(Create(b_v), Create(b_t), Create(b_b), FadeIn(pk_lbl), run_time=0.9)
        self.finish()


# ------------------------------------------------------------------ S12 ENABLED
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        self.add(badge)

        # 1. Koppen-Geiger maps: fine grid in neutral map hues (no film concept colors!)
        rng = np.random.default_rng(42)
        grid = VGroup()
        for r in range(5):
            for c in range(5):
                hue = MAP_NEUTRALS[int(rng.integers(0, len(MAP_NEUTRALS)))]
                grid.add(Square(side_length=0.34, fill_color=hue, fill_opacity=0.92,
                                stroke_color=BG, stroke_width=1.4).move_to([c * 0.36, -r * 0.36, 0]))
        grid.move_to([-4.25, 0.05, 0])
        km_bar = Line(grid.get_corner(DL) + DOWN * 0.18,
                      grid.get_corner(DL) + DOWN * 0.18 + RIGHT * 0.72,
                      color=TEXT, stroke_width=3.5)
        km_txt = T("1 km", size=22, color=TEXT).next_to(km_bar, RIGHT, buff=0.12)
        lbl1 = T("Köppen-Geiger maps", size=24, color=TEXT, weight=BOLD).next_to(grid, DOWN, buff=0.62)
        g1 = VGroup(grid, km_bar, km_txt, lbl1)

        # 2. Range-shift tests: miniature mountain & latitude grid + upward/poleward arrows
        box2 = Rectangle(width=1.95, height=1.75, stroke_color=TEXT, stroke_width=2.5,
                         fill_color=GRAY, fill_opacity=0.14).move_to([0.0, 0.05, 0])
        lat_lines = VGroup(*[
            Line(box2.get_left() + UP * y, box2.get_right() + UP * y, color=GRAY, stroke_width=1.4)
            for y in (-0.42, 0.0, 0.42)
        ])
        arr_up = Arrow([box2.get_center()[0] - 0.35, -0.55, 0],
                       [box2.get_center()[0] - 0.35, 0.65, 0], color=TEXT, stroke_width=4.0, buff=0)
        arr_pol = Arrow([box2.get_center()[0] + 0.25, -0.45, 0],
                        [box2.get_center()[0] + 0.65, 0.55, 0], color=TEXT, stroke_width=4.0, buff=0)
        lbl2 = T("range-shift tests", size=24, color=TEXT, weight=BOLD).next_to(box2, DOWN, buff=0.62)
        g2 = VGroup(box2, lat_lines, arr_up, arr_pol, lbl2)

        # 3. Invasive-species forecasts: schematic coastline outline + warning pin
        coast_pts = [
            [-0.95, -0.75, 0], [-0.55, -0.15, 0], [-0.72, 0.45, 0],
            [-0.15, 0.85, 0], [0.65, 0.65, 0], [0.85, -0.15, 0],
            [0.35, -0.75, 0],
        ]
        coast = Polygon(*coast_pts, stroke_color=TEXT, stroke_width=3.0,
                        fill_color=GRAY, fill_opacity=0.16).move_to([4.15, 0.05, 0])
        tri = Triangle(color=TEXT, fill_color=BG, fill_opacity=0.9, stroke_width=2.8).scale(0.56)
        bang = T("!", size=24, color=TEXT, weight=BOLD).move_to(tri.get_bottom() + UP * 0.30)
        warn_pin = VGroup(tri, bang).move_to(coast.get_center() + RIGHT * 0.12 + UP * 0.04)
        lbl3 = T("invasive-species forecasts", size=24, color=TEXT, weight=BOLD).next_to(coast, DOWN, buff=0.62)
        g3 = VGroup(coast, warn_pin, lbl3)

        # Show muted grid outline immediately so the opening 3s are never empty
        self.play(LaggedStart(*[FadeIn(sq) for sq in grid], lag_ratio=0.05), run_time=2.0)
        self.at("kilometer")
        self.play(Create(km_bar), FadeIn(km_txt), FadeIn(lbl1), run_time=0.8)
        self.at("global")
        self.play(FadeIn(g2, scale=0.88), run_time=0.6)
        self.play(GrowArrow(arr_up), GrowArrow(arr_pol), run_time=0.7)
        self.at("invasive")
        self.play(FadeIn(g3, scale=0.88), run_time=0.8)
        self.play(warn_pin.animate.scale(1.18), rate_func=there_and_back, run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S13 CLOSE
class S13Close(SpokenScene):
    def construct(self):
        # Start from the corner badge, grow into full HopLadder at frame left
        badge = level_badge(3)
        self.add(badge)

        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3,
            x=-5.65,
            y_bottom=-2.45,
            spacing=1.35,
            text_w=6.7,
            hex_h=0.82,
            level_size=22,
            title_size=24,
        )

        # Mountain slope held softly on right with dashed projected TEAL band
        mtn = build_mountain(x0=2.05, x1=6.25, y0=-2.35, height=3.85)
        proj = DashedVMobject(
            mtn.band_poly(0.58, 0.90, color=TEAL, opacity=0.0, stroke=TEAL, sw=3.0),
            num_dashes=26, dashed_ratio=0.55,
        )
        mtn_grp = VGroup(mtn, proj)
        self.add(mtn_grp)

        # Expand badge into full ladder on "distribution"
        self.at("distribution")
        r0 = lad.fill(0, "Match a 30-year climate recipe")
        self.play(
            ReplacementTransform(badge, lad),
            FadeIn(r0),
            run_time=0.9,
        )

        self.at("map")
        r1 = lad.fill(1, "Project a climate envelope onto maps")
        self.play(FadeIn(r1, shift=RIGHT * 0.15), run_time=0.65)

        self.at("a")
        r2 = lad.fill(2, "Compare species shifts to isotherm speed")
        self.play(FadeIn(r2, shift=RIGHT * 0.15), run_time=0.65)

        self.at("climate")
        r3 = lad.fill(3, "Test map limits with field controls")
        self.play(FadeIn(r3, shift=RIGHT * 0.15), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ S14 END
class S14End(EndCard):
    LINE = "Distribution models map where a species' climate goes,\nnot whether the species can follow."
