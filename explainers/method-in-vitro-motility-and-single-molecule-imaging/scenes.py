# ==============================================================================
# COLOUR MAP (consistent across the whole film — one colour per concept)
#   TEAL   (#3FB8C0) : track / microtubule / filament
#   ORANGE (#F27438) : motor protein (and toy train analogy)
#   GOLD   (#D4A843) : ATP / energy fuel, and current HopLadder rung highlight
#   VIOLET (#A86EFF) : illuminating light / laser / evanescent TIRF wave
#   CYAN   (#5CF2FF) : emitted glow of a fluorescent dye label & marked '−' end
#   GRAY   (#7A8290) : cell outline, glass surface, rail yard tangle, unlit dye
#   RED    (#E05252) : control warning / possible drift / stalled setup '?'
#   TEXT   (#ECEFF4) : primary labels & ladder rails/rungs
#
# ONE WORLD CARRIED ACROSS SCENES:
#   A crowded cell cross-section (hook) from which one motor + track are
#   isolated into a clean glass microscope chamber; that same glass chamber
#   persists (top view, side view, closer angled view) through setup, TIRF,
#   uses, readout, predict, pause, answer, controls, limits, enabled, close.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (and what drives it):
#   s00_g7_hook       : 14 ORANGE motors step along 12 crisscrossing TEAL tracks
#                       inside a GRAY cell (parametric updater); ring isolates 1.
#   s02_g7_analogy    : Ringed motor+track slide from cell into glass chamber;
#                       toy train moves onto clear track, GOLD spark powers it,
#                       VIOLET beam lights its CYAN marker as it advances.
#   s03_hs_setup      : Hex hops to High school; motor steps along pinned track
#                       toward '+' with ATP; switches to pinned motors gliding
#                       a loose middle-section track (no end labels).
#   s04_hs_tirf       : Dye glows CYAN on motor; wide VIOLET flood lights free
#                       dye haze; TIRF laser reflects at glass boundary leaving
#                       an exponential exp(-y/d) evanescent layer & dim far dye.
#   s05_hs_uses       : Chamber shifts left; 3 mini objects animate one by one:
#                       gliding filament, stepping axon motor, enzyme on DNA.
#   s06_col_readout   : Hex hops to College; motor dot leaves frame trail, then
#                       gliding track ghosts earlier/later positions + speed
#                       bracket; stops on uniform track, then marked '−' track.
#   s07_col_predict   : Pinned ORANGE motor grips loose track (CYAN '−' left,
#                       plain '+' right), ATP badge, 'walk toward +', question.
#   s08_pause         : Silent 4.5 s PredictPause holding exact s07 frame.
#   s09_col_answer    : Left arrow on '−' tip; pinned motor foot literally steps
#                       right & pulls gripped track left; repeats with 3 motors;
#                       then track pins down and CYAN motor walks toward '+'.
#   s10_grad_controls : Hex hops to Graduate; 'no ATP' stops track then RED
#                       drift arrow sweeps; 'known working motor' glides then
#                       freezes with RED '?' over chamber.
#   s11_grad_limits   : CYAN spot moves & fades; cutaway shows 'dye faded' vs
#                       'let go'; cell outline shows 'crowds', 'load', 'capped end'.
#   s12_grad_enabled  : 3 mini animations one by one: microtubule growth+shrink,
#                       dark-field doublet sliding, stepped ATP synthase spin.
#   s13_close         : Corner badge expands into full HopLadder (here=3); 4 rung
#                       titles fill on cue while CYAN motor steps on TEAL track.
# ==============================================================================
from bp_parts import *
from bp_ladder import HopLadder

# Concept palette
ORANGE = "#F27438"
VIOLET = "#A86EFF"
CYAN = "#5CF2FF"
GRAY = "#7A8290"
RED_WARN = "#E05252"

# Level names (exact words required by TASK.md)
LEVELS = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Separate parts to see motion",
    "Light labels near the surface",
    "Infer direction from track motion",
    "Test motion and its limits",
]


# ------------------------------------------------------------------ shared helpers
def level_badge(level_index=0):
    """Consistent corner hop-ladder badge inside x -6.3..-3.6, y 1.7..3.5.
    Four rungs (simplest at bottom). Current rung in GOLD, Hex standing on it,
    level name to its right in GOLD, bold, size 28-32.
    """
    x = -5.85
    half = 0.22
    y_bot = 1.98
    spacing = 0.39
    rung_ys = [y_bot + i * spacing for i in range(4)]

    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, rung_ys[3] + 0.22, 0],
             color=TEXT, stroke_width=3)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, ry, 0], [x + half, ry, 0], color=TEXT, stroke_width=4.5)
        for ry in rung_ys
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line([x - half * 0.85, rung_ys[level_index], 0],
                [x + half * 0.85, rung_ys[level_index], 0],
                color=GOLD, stroke_width=5)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hx = hex_mascot(0.32)
    hx.move_to([x, rung_ys[level_index] + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVELS[level_index], size=30, color=GOLD, weight=BOLD)
    label.next_to([x + half, 2.58, 0], RIGHT, buff=0.22)
    label.layout_ok = True

    g = VGroup(rails, rungs, gold, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.label = label
    g.rung_ys = rung_ys
    g.ladder_x = x
    g.half = half
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung, gold moving up, label swapping."""
    old_lab = badge.label
    new_lab = T(LEVELS[new_level], size=30, color=GOLD, weight=BOLD)
    new_lab.next_to([badge.ladder_x + badge.half, 2.58, 0], RIGHT, buff=0.22)
    new_lab.layout_ok = True
    target_hex = np.array([badge.ladder_x, badge.rung_ys[new_level] + badge.hex.height / 2 + 0.03, 0])
    target_gold = np.array([badge.ladder_x, badge.rung_ys[new_level], 0])

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to(target_gold),
        swap(old_lab, new_lab, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_lab
    badge.add(new_lab)
    if old_lab in badge:
        badge.remove(old_lab)
    scene.play(badge.hex.animate.shift(DOWN * 0.04), rate_func=there_and_back, run_time=0.14)


def make_motor(scale=1.0, dyed=False, dye_lit=True, tail_down=True):
    """Two-footed schematic motor protein (ORANGE). No molecular structure."""
    body = RoundedRectangle(corner_radius=0.09 * scale, width=0.46 * scale, height=0.24 * scale,
                            fill_color=ORANGE, fill_opacity=0.95, stroke_color=ORANGE, stroke_width=2)
    stalk_dir = DOWN if tail_down else UP
    stalk = Line(ORIGIN, stalk_dir * 0.28 * scale, color=ORANGE, stroke_width=4.5 * scale)
    stalk.move_to(body.get_center() + stalk_dir * 0.24 * scale)
    foot_l = Line(body.get_center() + LEFT * 0.14 * scale + (UP if tail_down else DOWN) * 0.08 * scale,
                  body.get_center() + LEFT * 0.20 * scale + (UP if tail_down else DOWN) * 0.30 * scale,
                  color=ORANGE, stroke_width=4.0 * scale)
    foot_r = Line(body.get_center() + RIGHT * 0.14 * scale + (UP if tail_down else DOWN) * 0.08 * scale,
                  body.get_center() + RIGHT * 0.20 * scale + (UP if tail_down else DOWN) * 0.30 * scale,
                  color=ORANGE, stroke_width=4.0 * scale)
    for m in (stalk, foot_l, foot_r):
        m.set_cap_style(CapStyleType.ROUND)
    g = VGroup(stalk, foot_l, foot_r, body)
    g.body, g.stalk, g.foot_l, g.foot_r = body, stalk, foot_l, foot_r
    if dyed:
        dye_col = CYAN if dye_lit else GRAY
        halo = Dot(radius=0.15 * scale, color=dye_col).set_opacity(0.32 if dye_lit else 0.0)
        core = Dot(radius=0.08 * scale, color=dye_col)
        dye = VGroup(halo, core).move_to(body.get_center() + stalk_dir * 0.36 * scale)
        g.add(dye)
        g.dye = dye
        g.halo = halo
        g.core = core
    return g


def make_glass_chamber(width=9.2, height=3.6, center=(0.0, -0.3, 0), glass_h=0.38):
    """Schematic glass microscope chamber cross-section."""
    cx, cy, _ = center
    chamber = RoundedRectangle(corner_radius=0.18, width=width, height=height,
                               stroke_color=GRAY, stroke_width=2.5,
                               fill_color="#121822", fill_opacity=0.65).move_to(center)
    glass = Rectangle(width=width, height=glass_h, stroke_color=GRAY, stroke_width=2,
                      fill_color="#2A3548", fill_opacity=0.75)
    glass.move_to([cx, cy - height / 2 + glass_h / 2, 0])
    surface_y = glass.get_top()[1]
    surface = Line([cx - width / 2 + 0.08, surface_y, 0],
                   [cx + width / 2 - 0.08, surface_y, 0],
                   color=TEXT, stroke_width=2.5).set_opacity(0.55)
    g = VGroup(chamber, glass, surface)
    g.chamber, g.glass, g.surface = chamber, glass, surface
    g.surface_y = surface_y
    return g


def make_track(x0, x1, y, stroke_width=9, marked_minus=False, minus_frac=0.18):
    """Horizontal TEAL track with optional bright CYAN pre-marked minus segment at left."""
    main = Line([x0, y, 0], [x1, y, 0], color=TEAL, stroke_width=stroke_width)
    main.set_cap_style(CapStyleType.ROUND)
    g = VGroup(main)
    g.main = main
    if marked_minus:
        xm = x0 + (x1 - x0) * minus_frac
        seg = Line([x0, y, 0], [xm, y, 0], color=CYAN, stroke_width=stroke_width + 2)
        seg.set_cap_style(CapStyleType.ROUND)
        halo = Line([x0, y, 0], [xm, y, 0], color=CYAN, stroke_width=stroke_width + 10).set_opacity(0.28)
        halo.set_cap_style(CapStyleType.ROUND)
        g.add(halo, seg)
        g.minus_seg = seg
    return g


def make_pin(x, y, height=0.22):
    """Small plain anchor pin attaching a track or motor tail to glass."""
    stem = Line([x, y, 0], [x, y + height, 0], color=GRAY, stroke_width=3.5)
    cap = Line([x - 0.09, y, 0], [x + 0.09, y, 0], color=TEXT, stroke_width=3.5)
    return VGroup(stem, cap)


def make_atp_badge(size=24):
    """GOLD ATP fuel badge."""
    return boxed_label("ATP", color=GOLD, size=size, pad=0.11, stroke=2.5, fill_opacity=0.22)


def make_toy_train(scale=1.0):
    """Geometric ORANGE toy train (schematic, no people or animals)."""
    body = RoundedRectangle(corner_radius=0.06 * scale, width=0.9 * scale, height=0.38 * scale,
                            fill_color=ORANGE, fill_opacity=0.95, stroke_color=ORANGE, stroke_width=2)
    cab = Rectangle(width=0.36 * scale, height=0.24 * scale,
                    fill_color=ORANGE, fill_opacity=0.95, stroke_color=ORANGE, stroke_width=2)
    cab.move_to(body.get_top() + LEFT * 0.22 * scale + UP * 0.12 * scale)
    stack = Rectangle(width=0.14 * scale, height=0.20 * scale,
                      fill_color=ORANGE, fill_opacity=0.95, stroke_color=ORANGE, stroke_width=2)
    stack.move_to(body.get_top() + RIGHT * 0.24 * scale + UP * 0.10 * scale)
    w1 = Dot(body.get_bottom() + LEFT * 0.26 * scale + DOWN * 0.04 * scale, radius=0.09 * scale, color=TEXT)
    w2 = Dot(body.get_bottom() + RIGHT * 0.26 * scale + DOWN * 0.04 * scale, radius=0.09 * scale, color=TEXT)
    g = VGroup(w1, w2, body, cab, stack)
    g.body, g.cab, g.stack = body, cab, stack
    return g


def make_evanescent_layer(x0, x1, y_surf, height=1.55, strips=24, max_opacity=0.52):
    """Smooth continuous VIOLET evanescent glow fading exponentially upward from y_surf."""
    g = VGroup()
    dy = height / strips
    for i in range(strips):
        frac = (i + 0.5) / strips
        op = max_opacity * np.exp(-3.4 * frac)
        r = Rectangle(width=x1 - x0, height=dy + 0.015,
                      fill_color=VIOLET, fill_opacity=op, stroke_width=0)
        r.move_to([(x0 + x1) / 2, y_surf + (i + 0.5) * dy, 0])
        r.layout_ok = True
        g.add(r)
    return g


def make_cell_outline(width=10.6, height=5.8, center=(0.0, -0.1, 0)):
    """Simple schematic cross-section outline of a generic cell (GRAY)."""
    outer = RoundedRectangle(corner_radius=1.6, width=width, height=height,
                             stroke_color=GRAY, stroke_width=4,
                             fill_color="#10151E", fill_opacity=0.75).move_to(center)
    inner = RoundedRectangle(corner_radius=1.45, width=width - 0.35, height=height - 0.35,
                             stroke_color=GRAY, stroke_width=1.5, stroke_opacity=0.45,
                             fill_opacity=0).move_to(center)
    return VGroup(outer, inner)


def build_crowded_cell(seed=7, center=(0.0, -0.1, 0), width=10.6, height=5.8):
    """Build the crowded cell with crisscrossing TEAL tracks and stepping ORANGE motors."""
    rng = np.random.default_rng(seed)
    cell = make_cell_outline(width=width, height=height, center=center)
    cx, cy, _ = center

    # 12 crisscrossing tracks inside the cell
    track_defs = [
        (-4.2, -1.8, 3.8, 1.5),
        (-3.6, 1.8, 4.1, -1.3),
        (-4.5, 0.2, 4.4, 0.4),
        (-1.2, -2.3, 1.8, 2.2),
        (-3.8, -0.8, 2.5, 2.0),
        (-2.2, 2.2, 3.9, -0.4),
        (-4.0, 1.1, 1.4, -2.1),
        (0.2, -2.2, 3.6, 1.8),
        (-1.8, -2.0, 4.2, -0.9),
        (-3.2, -1.9, 0.4, 2.1),
        (1.6, -2.1, 2.8, 2.0),
        (-4.1, -0.2, 1.9, -1.9),
    ]
    tracks = VGroup()
    endpoints = []
    for x0, y0, x1, y1 in track_defs:
        p0 = np.array([cx + x0, cy + y0, 0.0])
        p1 = np.array([cx + x1, cy + y1, 0.0])
        ln = Line(p0, p1, color=TEAL, stroke_width=4.5).set_opacity(0.72)
        ln.set_cap_style(CapStyleType.ROUND)
        tracks.add(ln)
        endpoints.append((p0, p1))

    # Hero track (index 2 — fairly horizontal near center)
    hero_p0, hero_p1 = endpoints[2]
    motors = VGroup()
    motor_data = []
    for i in range(14):
        ti = i % len(endpoints)
        if i == 0:
            ti = 2
            s0 = 0.22
            spd = 0.08
        else:
            s0 = float(rng.uniform(0.08, 0.85))
            spd = float(rng.uniform(0.07, 0.14)) * (1 if rng.random() > 0.35 else -1)
        p0, p1 = endpoints[ti]
        d = p1 - p0
        ang = np.arctan2(d[1], d[0])
        m = make_motor(scale=0.52, dyed=False, tail_down=True)
        m.rotate(ang)
        m.move_to(p0 + s0 * d)
        m.layout_ok = True
        motors.add(m)
        motor_data.append([m, p0, p1, s0, spd])

    def step_motors(mob, dt):
        for rec in motor_data:
            m, p0, p1, s, spd = rec
            s += spd * dt
            if s > 0.92:
                s = 0.08
            elif s < 0.08:
                s = 0.92
            rec[3] = s
            m.move_to(p0 + s * (p1 - p0))

    motors.add_updater(step_motors)
    g = VGroup(cell, tracks, motors)
    g.cell = cell
    g.tracks = tracks
    g.motors = motors
    g.hero_motor = motor_data[0][0]
    g.hero_track = tracks[2]
    g.motor_data = motor_data
    return g


def build_predict_scene():
    """Shared builder for s07_col_predict (end state) and s08_pause (exact frozen hold)."""
    badge = level_badge(2)
    chamber = make_glass_chamber(width=10.0, height=3.8, center=(0.0, -0.35, 0), glass_h=0.45)
    sy = chamber.surface_y

    # Pinned motor tail on glass surface
    mx = 0.0
    pin = make_pin(mx, sy, height=0.28)
    motor = make_motor(scale=1.55, dyed=False, tail_down=True)
    # Place tail right on top of the pin, feet reaching up to the loose track
    motor.move_to([mx, sy + 0.92, 0])

    # Loose track resting on motor's feet (marked CYAN minus end at LEFT, plain '+' at RIGHT)
    ty = motor.foot_l.get_end()[1] + 0.06
    track = make_track(-3.8, 3.8, ty, stroke_width=11, marked_minus=True, minus_frac=0.20)
    lab_minus = T("−", size=34, color=CYAN, weight=BOLD).next_to([-3.8, ty, 0], LEFT, buff=0.2)
    lab_plus = T("+", size=34, color=TEAL, weight=BOLD).next_to([3.8, ty, 0], RIGHT, buff=0.2)

    # GOLD ATP badge beside motor
    atp = make_atp_badge(size=26).move_to([mx + 1.15, sy + 0.72, 0])

    # Reference arrow above: 'walk toward +'
    ref_arrow = Arrow([-1.5, ty + 0.65, 0], [1.5, ty + 0.65, 0], color=ORANGE, stroke_width=5, buff=0)
    ref_lab = T("walk toward +", size=28, color=ORANGE, weight=BOLD).next_to(ref_arrow, UP, buff=0.14)

    # Pinned glass label
    glass_lab = T("glass", size=24, color=TEXT).move_to([3.6, sy - 0.22, 0])

    g = VGroup(badge, chamber, pin, motor, track, lab_minus, lab_plus, atp, ref_arrow, ref_lab, glass_lab)
    g.badge = badge
    g.chamber = chamber
    g.pin = pin
    g.motor = motor
    g.track = track
    g.lab_minus = lab_minus
    g.lab_plus = lab_plus
    g.atp = atp
    g.ref_arrow = ref_arrow
    g.ref_lab = ref_lab
    g.glass_lab = glass_lab
    g.ty = ty
    g.sy = sy
    return g


# ------------------------------------------------------------------ s00_g7_hook
class S00G7Hook(SpokenScene):
    def construct(self):
        crowded = build_crowded_cell(seed=7, center=(0.0, -0.05, 0), width=11.0, height=6.0)
        tag = scope_tag("schematic")
        self.add(crowded, tag)

        self.at("tiny moving")
        # Emphasize the crowded motion briefly (motors are already stepping continuously)
        self.wait(0.2)

        self.at("watch just one")
        hero = crowded.hero_motor
        # Freeze hero's own position by reading it into a ring updater so the ring tracks the moving motor
        ring = always_redraw(lambda: Circle(radius=0.52, color=GOLD, stroke_width=5).move_to(hero.get_center()))
        qmark_bg = always_redraw(lambda: Circle(radius=0.38, fill_color=BG, fill_opacity=1.0,
                                                stroke_color=GOLD, stroke_width=2.5).move_to(
            hero.get_center() + np.array([-0.55, 0.72, 0])))
        qmark = always_redraw(lambda: T("?", size=34, color=GOLD, weight=BOLD).move_to(
            hero.get_center() + np.array([-0.55, 0.72, 0])))
        self.play(Create(ring), FadeIn(qmark_bg), FadeIn(qmark), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ s01_title
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "In Vitro Motility and Single-Molecule Fluorescence"


# ------------------------------------------------------------------ s02_g7_analogy
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        crowded = build_crowded_cell(seed=7, center=(0.0, -0.05, 0), width=11.0, height=6.0)
        hero = crowded.hero_motor
        ring = Circle(radius=0.52, color=GOLD, stroke_width=5).move_to(hero.get_center())
        tag = scope_tag("schematic")
        self.add(crowded, ring, badge, tag)

        # Slide cell left and shrink, isolating one chamber at center-right
        chamber = make_glass_chamber(width=7.6, height=3.4, center=(1.35, -0.45, 0), glass_h=0.38)
        sy = chamber.surface_y
        test_track = make_track(-1.8, 4.5, sy + 0.72, stroke_width=9)
        train_x = ValueTracker(-0.8)
        train = make_toy_train(scale=0.95)
        train.add_updater(lambda m: m.move_to([train_x.get_value(), sy + 0.72 + 0.30, 0]))

        self.at("in vitro motility")
        crowded.motors.clear_updaters()
        heading = T("in vitro motility & single-molecule fluorescence", size=28, color=TEXT, weight=BOLD).move_to([1.35, 2.35, 0])
        subtag = boxed_label("in vitro: outside living cells", color=TEAL, size=24, pad=0.12).next_to(heading, DOWN, buff=0.16)
        self.play(
            crowded.animate.scale(0.24).move_to([-4.95, -0.45, 0]).set_opacity(0.55),
            FadeOut(ring),
            FadeIn(chamber),
            Create(test_track),
            FadeIn(heading),
            run_time=1.0,
        )

        self.at("outside living")
        self.play(FadeIn(subtag), run_time=0.5)

        self.at("toy train")
        self.play(FadeIn(train), run_time=0.6)

        self.at("crowded rail yard")
        # Schematic GRAY tangle of rail yard cars on the left, well clear of the glass chamber
        yard_group = VGroup()
        yard_box = RoundedRectangle(corner_radius=0.16, width=2.2, height=1.7,
                                    stroke_color=GRAY, stroke_width=2.5,
                                    fill_color="#121822", fill_opacity=0.85).move_to([-4.95, -0.45, 0])
        yard_lines = VGroup(
            Line([-5.8, -0.85, 0], [-4.1, -0.05, 0], color=GRAY, stroke_width=4),
            Line([-5.7, -0.05, 0], [-4.2, -0.95, 0], color=GRAY, stroke_width=4),
            Line([-5.8, -0.45, 0], [-4.1, -0.45, 0], color=GRAY, stroke_width=4),
        )
        yard_cars = VGroup(*[
            RoundedRectangle(corner_radius=0.04, width=0.42, height=0.22,
                             fill_color=GRAY, fill_opacity=0.85, stroke_color=GRAY, stroke_width=1.5)
            .move_to(p) for p in [(-5.3, -0.67, 0), (-4.75, -0.23, 0), (-4.55, -0.71, 0), (-5.15, -0.20, 0)]
        ])
        yard_lab = T("crowded yard", size=24, color=TEXT).next_to(yard_box, DOWN, buff=0.22)
        yard_group.add(yard_box, yard_lines, yard_cars, yard_lab)
        self.play(FadeOut(crowded), FadeIn(yard_group), train_x.animate.set_value(0.2), run_time=0.9, rate_func=linear)

        self.at("clear test track")
        self.play(test_track.animate.set_stroke(width=11), train_x.animate.set_value(0.9), run_time=0.8, rate_func=linear)

        self.at("power the train")
        spark = Star(n=6, outer_radius=0.28, inner_radius=0.12,
                     fill_color=GOLD, fill_opacity=1.0, stroke_color=GOLD, stroke_width=2)
        spark.move_to([train_x.get_value() - 0.5, sy + 1.85, 0])
        self.play(FadeIn(spark), run_time=0.2)
        self.play(spark.animate.move_to(train.body.get_center()), run_time=0.4)
        self.play(FadeOut(spark), train_x.animate.set_value(1.9), run_time=0.9, rate_func=linear)

        self.at("light up its marker")
        marker_halo = always_redraw(lambda: Dot(radius=0.20, color=CYAN).set_opacity(0.35).move_to(train.cab.get_top() + UP * 0.08))
        marker_dot = always_redraw(lambda: Dot(radius=0.09, color=CYAN).move_to(train.cab.get_top() + UP * 0.08))
        beam = always_redraw(lambda: Polygon(
            [train.cab.get_top()[0] - 0.48, sy + 2.8, 0],
            [train.cab.get_top()[0] + 0.48, sy + 2.8, 0],
            train.cab.get_top() + np.array([0.12, 0.05, 0]),
            train.cab.get_top() + np.array([-0.12, 0.05, 0]),
            fill_color=VIOLET, fill_opacity=0.24, stroke_color=VIOLET, stroke_width=1.5,
        ))
        self.play(FadeIn(beam), FadeIn(marker_halo), FadeIn(marker_dot), run_time=0.45)
        self.play(train_x.animate.set_value(3.5), run_time=1.3, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ s03_hs_setup
class S03HsSetup(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        chamber = make_glass_chamber(width=9.6, height=3.6, center=(0.0, -0.45, 0), glass_h=0.42)
        sy = chamber.surface_y
        tag = scope_tag("schematic")

        # Carry clear track into the glass chamber
        ty = sy + 0.55
        track = make_track(-3.6, 3.6, ty, stroke_width=10)
        self.add(badge, chamber, track, tag)

        # Hop immediately on "on glass scientists"
        self.at("on glass scientists")
        hop_badge(self, badge, 1, run_time=0.6)

        self.at("tracks motors")
        mx = ValueTracker(-2.1)
        step_phase = ValueTracker(0.0)
        motor = make_motor(scale=1.15, dyed=False, tail_down=False)
        motor.add_updater(lambda m: m.move_to([mx.get_value(), ty + 0.44 + 0.04 * abs(np.sin(step_phase.get_value())), 0]))
        self.play(FadeIn(motor), run_time=0.5)

        self.at("atp fuel")
        atp = make_atp_badge(size=26).move_to([-2.1, ty + 2.0, 0])
        self.play(FadeIn(atp), run_time=0.35)
        self.play(atp.animate.move_to([mx.get_value(), ty + 1.25, 0]), run_time=0.65)
        self.play(FadeOut(atp), run_time=0.25)

        self.at("plus and minus")
        lab_minus = T("−", size=34, color=TEAL, weight=BOLD).next_to([-3.6, ty, 0], LEFT, buff=0.2)
        lab_plus = T("+", size=34, color=TEAL, weight=BOLD).next_to([3.6, ty, 0], RIGHT, buff=0.2)
        self.play(FadeIn(lab_minus), FadeIn(lab_plus), mx.animate.set_value(-1.2), run_time=0.8, rate_func=linear)

        self.at("each kind of motor")
        self.play(
            mx.animate.set_value(0.5),
            step_phase.animate.set_value(4 * PI),
            run_time=2.5,
            rate_func=linear,
        )

        self.at("fix tracks to glass")
        pins = VGroup(*[make_pin(x, sy, height=ty - sy - 0.06) for x in (-2.6, 0.0, 2.6)])
        fix_lab = T("fixed track", size=28, color=TEAL, weight=BOLD).move_to([0.0, 2.15, 0])
        self.play(Create(pins), FadeIn(fix_lab), run_time=0.55)
        self.play(
            mx.animate.set_value(2.4),
            step_phase.animate.set_value(8 * PI),
            run_time=2.2,
            rate_func=linear,
        )

        self.at("or fix motors")
        motor.clear_updaters()
        self.play(FadeOut(motor), FadeOut(pins), FadeOut(lab_minus), FadeOut(lab_plus), FadeOut(track),
                  FadeOut(fix_lab), run_time=0.4)

        # Gliding assay: 3 ORANGE motors pinned to glass by their tails, gripping a loose TEAL track
        # Show only the middle section of the track inside the chamber width (both ends clipped by chamber edge)
        m_pins = VGroup(*[make_pin(x, sy, height=0.26) for x in (-2.4, 0.0, 2.4)])
        m_group = VGroup()
        for x in (-2.4, 0.0, 2.4):
            mm = make_motor(scale=1.1, dyed=False, tail_down=True)
            mm.move_to([x, sy + 0.68, 0])
            m_group.add(mm)
        loose_y = sy + 1.04
        # Draw a track segment spanning edge-to-edge of chamber interior (no end caps/labels)
        gx = ValueTracker(0.0)
        stripes = VGroup()
        for k in range(-6, 7):
            stripes.add(Line([0, loose_y - 0.05, 0], [0, loose_y + 0.05, 0], color=TEXT, stroke_width=2.5).set_opacity(0.55))

        def build_gliding():
            shift = gx.get_value()
            x_left = chamber.chamber.get_left()[0] + 0.06
            x_right = chamber.chamber.get_right()[0] - 0.06
            ln = Line([x_left, loose_y, 0], [x_right, loose_y, 0], color=TEAL, stroke_width=10)
            ticks = VGroup()
            spacing = 0.75
            start = x_left + ((shift % spacing) - spacing)
            x = start
            while x <= x_right:
                if x >= x_left + 0.05:
                    ticks.add(Line([x, loose_y - 0.06, 0], [x, loose_y + 0.06, 0], color=TEXT, stroke_width=2.5).set_opacity(0.6))
                x += spacing
            return VGroup(ln, ticks)

        gliding_track = always_redraw(build_gliding)
        self.play(Create(m_pins), FadeIn(m_group), FadeIn(gliding_track), run_time=0.55)

        self.at("gliding assay")
        glide_lab = T("gliding assay", size=28, color=TEAL, weight=BOLD).move_to([0.0, 2.15, 0])
        self.play(FadeIn(glide_lab), gx.animate.set_value(-2.8), run_time=1.4, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ s04_hs_tirf
class S04HsTirf(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        chamber = make_glass_chamber(width=9.6, height=4.0, center=(0.0, -0.55, 0), glass_h=0.95)
        sy = chamber.surface_y
        tag = scope_tag("schematic")
        glass_lab = T("glass", size=24, color=TEXT).move_to([3.9, sy - 0.25, 0])

        ty = sy + 0.34
        track = make_track(-3.6, 3.6, ty, stroke_width=9)
        pins = VGroup(*[make_pin(x, sy, height=ty - sy - 0.05) for x in (-2.6, 2.6)])
        mx = ValueTracker(-1.4)
        motor = make_motor(scale=1.1, dyed=False, tail_down=False)
        motor.move_to([mx.get_value(), ty + 0.42, 0])
        motor.add_updater(lambda m: m.move_to([mx.get_value(), ty + 0.42, 0]))
        self.add(badge, chamber, glass_lab, track, pins, motor, tag)

        # Free floating dye dots in liquid above surface (fixed seed)
        rng = np.random.default_rng(14)
        dye_coords = []
        for _ in range(18):
            dx = float(rng.uniform(-4.0, 4.0))
            dy = float(rng.uniform(sy + 0.55, sy + 2.75))
            dye_coords.append(np.array([dx, dy, 0.0]))
        # Guarantee one nearby free dot close to the surface
        dye_coords[0] = np.array([2.2, sy + 0.48, 0.0])

        dye_dots = VGroup(*[Dot(p, radius=0.08, color=GRAY).set_opacity(0.6) for p in dye_coords])
        self.add(dye_dots)

        self.at("attach a dye")
        # Motor gets its CYAN dye tag and a VIOLET beam illuminates it
        dye_tag = always_redraw(lambda: VGroup(
            Dot(radius=0.18, color=CYAN).set_opacity(0.35).move_to(motor.body.get_center() + UP * 0.34),
            Dot(radius=0.09, color=CYAN).move_to(motor.body.get_center() + UP * 0.34),
        ))
        dye_lab = T("fluorescent dye", size=28, color=CYAN, weight=BOLD).move_to([0.9, 2.15, 0])
        self.play(FadeIn(dye_tag), FadeIn(dye_lab), mx.animate.set_value(-0.6), run_time=1.0, rate_func=linear)

        self.at("floating dye glow")
        # Ordinary wide-field VIOLET flood lights up ALL free dye dots -> bright CYAN haze
        flood = Rectangle(width=9.5, height=2.98,
                          fill_color=VIOLET, fill_opacity=0.22, stroke_width=0)
        flood.move_to([0.0, sy + 1.49, 0])
        flood.layout_ok = True
        bright_dyes = VGroup(*[
            VGroup(Dot(p, radius=0.22, color=CYAN).set_opacity(0.38),
                   Dot(p, radius=0.09, color=CYAN))
            for p in dye_coords
        ])
        haze_lab = T("wide-field haze", size=28, color=VIOLET, weight=BOLD).move_to([0.9, 2.15, 0])
        self.play(
            FadeIn(flood),
            ReplacementTransform(dye_dots, bright_dyes),
            swap(dye_lab, haze_lab, run_time=0.5),
            mx.animate.set_value(0.4),
            run_time=1.4,
            rate_func=linear,
        )

        self.at("turf")
        # Switch off wide-field haze
        tirf_lab = T("TIRF", size=34, color=VIOLET, weight=BOLD).move_to([0.9, 2.15, 0])
        # Unlit free dye dots (still present, dim GRAY; nearby one glows faintly)
        tirf_dyes = VGroup()
        for i, p in enumerate(dye_coords):
            dist = p[1] - sy
            if dist < 0.65:
                # nearby free dot glows faintly
                tirf_dyes.add(VGroup(Dot(p, radius=0.14, color=CYAN).set_opacity(0.22),
                                     Dot(p, radius=0.08, color=CYAN).set_opacity(0.55)))
            else:
                tirf_dyes.add(Dot(p, radius=0.08, color=GRAY).set_opacity(0.45))

        self.play(
            FadeOut(flood),
            ReplacementTransform(bright_dyes, tirf_dyes),
            swap(haze_lab, tirf_lab, run_time=0.5),
            run_time=0.8,
        )

        self.at("reflects a laser")
        # VIOLET laser entering glass at a glancing angle from bottom-left, reflecting at (0, sy) back down-right
        p_in = np.array([-4.4, sy - 0.90, 0.0])
        p_hit = np.array([0.0, sy, 0.0])
        p_out = np.array([4.4, sy - 0.90, 0.0])
        beam_in = Line(p_in, p_hit, color=VIOLET, stroke_width=6)
        beam_out = Line(p_hit, p_out, color=VIOLET, stroke_width=6)
        self.play(Create(beam_in), run_time=0.55)
        self.play(Create(beam_out), run_time=0.55)

        self.at("lighting dyes")
        evanescent = make_evanescent_layer(-4.72, 4.72, sy, height=1.35, strips=24, max_opacity=0.50)
        self.play(FadeIn(evanescent), mx.animate.set_value(1.5), run_time=1.8, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ s05_hs_uses
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Chamber shifts left with stepping motor
        chamber = make_glass_chamber(width=5.6, height=3.4, center=(-2.9, -0.5, 0), glass_h=0.38)
        sy = chamber.surface_y
        ty = sy + 0.45
        track = make_track(-5.2, -0.6, ty, stroke_width=9)
        mx = ValueTracker(-4.2)
        motor = make_motor(scale=0.95, dyed=True, dye_lit=True, tail_down=False)
        motor.add_updater(lambda m: m.move_to([mx.get_value(), ty + 0.36, 0]))
        self.add(badge, chamber, track, motor, tag)

        # Clause 1: muscle researcher
        self.at("muscle researchers")
        vial_body = RoundedRectangle(corner_radius=0.08, width=0.55, height=0.85,
                                     stroke_color=TEXT, stroke_width=2.5, fill_color=GOLD, fill_opacity=0.22)
        vial_cap = Rectangle(width=0.45, height=0.20, fill_color=GRAY, fill_opacity=0.9, stroke_width=0)
        vial_cap.next_to(vial_body, UP, buff=0)
        vial = VGroup(vial_body, vial_cap).move_to([1.5, -0.35, 0])
        mini1 = make_glass_chamber(width=2.8, height=1.4, center=(3.5, -0.35, 0), glass_h=0.22)
        fx = ValueTracker(2.7)
        fil = always_redraw(lambda: Line([fx.get_value(), mini1.surface_y + 0.42, 0],
                                         [fx.get_value() + 1.4, mini1.surface_y + 0.42, 0],
                                         color=TEAL, stroke_width=7).set_cap_style(CapStyleType.ROUND))
        lab1 = T("muscle researcher", size=28, color=TEXT, weight=BOLD).move_to([2.9, -1.55, 0])
        g1 = VGroup(vial, mini1, lab1)
        self.play(FadeIn(g1), FadeIn(fil), fx.animate.set_value(3.3), mx.animate.set_value(-2.8), run_time=2.6, rate_func=linear)

        # Clause 2: neurobiologist
        self.at("neurobiologists")
        self.play(FadeOut(g1), FadeOut(fil), run_time=0.25)
        mini2 = make_glass_chamber(width=3.8, height=1.8, center=(3.0, -0.3, 0), glass_h=0.25)
        t2 = make_track(1.4, 4.6, mini2.surface_y + 0.35, stroke_width=7)
        nx = ValueTracker(1.9)
        nm = make_motor(scale=0.82, dyed=True, dye_lit=True, tail_down=False)
        nm.add_updater(lambda m: m.move_to([nx.get_value(), mini2.surface_y + 0.66, 0]))
        lab2 = T("neurobiologist", size=28, color=TEXT, weight=BOLD).move_to([3.0, -1.65, 0])
        g2 = VGroup(mini2, t2, lab2)
        self.play(FadeIn(g2), FadeIn(nm), nx.animate.set_value(3.9), mx.animate.set_value(-1.6), run_time=2.4, rate_func=linear)

        # Clause 3: biochemist
        self.at("biochemists")
        nm.clear_updaters()
        self.play(FadeOut(g2), FadeOut(nm), run_time=0.25)
        mini3 = make_glass_chamber(width=3.8, height=1.8, center=(3.0, -0.3, 0), glass_h=0.25)
        xs = np.linspace(1.5, 4.5, 40)
        dy_c = mini3.surface_y + 0.72
        s1 = VMobject(stroke_color=TEAL, stroke_width=4).set_points_as_corners(
            [[x, dy_c + 0.14 * np.sin(3.8 * x), 0] for x in xs])
        s2 = VMobject(stroke_color=TEAL, stroke_width=4).set_points_as_corners(
            [[x, dy_c - 0.14 * np.sin(3.8 * x), 0] for x in xs])
        ex = ValueTracker(1.9)
        enz = always_redraw(lambda: VGroup(
            Dot([ex.get_value(), dy_c, 0], radius=0.24, color=ORANGE).set_opacity(0.32),
            Dot([ex.get_value(), dy_c, 0], radius=0.13, color=ORANGE),
        ))
        lab3 = T("biochemist", size=28, color=TEXT, weight=BOLD).move_to([3.0, -1.65, 0])
        g3 = VGroup(mini3, s1, s2, lab3)
        self.play(FadeIn(g3), FadeIn(enz), ex.animate.set_value(4.0), mx.animate.set_value(-1.0), run_time=2.4, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ s06_col_readout
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        # Top-down dark microscope view of the glass chamber
        view = RoundedRectangle(corner_radius=0.18, width=10.2, height=4.4,
                                stroke_color=GRAY, stroke_width=2.5,
                                fill_color="#0D1118", fill_opacity=0.92).move_to([0.0, -0.45, 0])
        self.add(badge, view, tag)

        # Hop to College on "film ourselves motors" while track & motor spot are ALREADY visible
        ty = -0.45
        track = make_track(-3.8, 3.8, ty, stroke_width=9)
        mx = ValueTracker(-2.8)
        spot = always_redraw(lambda: VGroup(
            Dot([mx.get_value(), ty, 0], radius=0.24, color=CYAN).set_opacity(0.32),
            Dot([mx.get_value(), ty, 0], radius=0.11, color=CYAN),
        ))
        self.add(track, spot)
        self.at("film ourselves motors")
        hop_badge(self, badge, 2, run_time=0.6)

        self.at("follow one")
        trail = VGroup()
        for px in (-2.6, -1.7, -0.8, 0.1, 1.0):
            trail.add(Dot([px, ty, 0], radius=0.07, color=CYAN).set_opacity(0.35))
        self.play(mx.animate.set_value(1.8), FadeIn(trail, lag_ratio=0.35), run_time=1.8, rate_func=linear)

        self.at("or a gliding")
        self.play(FadeOut(track), FadeOut(spot), FadeOut(trail), run_time=0.3)
        ghost_early = Line([-3.4, ty, 0], [-0.4, ty, 0], color=TEAL, stroke_width=10).set_opacity(0.28)
        ghost_early.set_cap_style(CapStyleType.ROUND)
        gx = ValueTracker(-3.4)
        glide_now = always_redraw(lambda: Line([gx.get_value(), ty, 0], [gx.get_value() + 3.0, ty, 0],
                                               color=TEAL, stroke_width=10).set_cap_style(CapStyleType.ROUND))
        self.play(FadeIn(ghost_early), FadeIn(glide_now), run_time=0.35)
        self.play(gx.animate.set_value(0.2), run_time=2.2, rate_func=linear)

        self.at("distance divided")
        # Bracket spanning distance between earlier right end (-0.4) and later right end (3.2)
        p_e = np.array([-0.4, ty + 0.42, 0])
        p_l = np.array([3.2, ty + 0.42, 0])
        bracket = VGroup(
            Line(p_e, p_l, color=GOLD, stroke_width=3.5),
            Line(p_e + DOWN * 0.14, p_e + UP * 0.14, color=GOLD, stroke_width=3.5),
            Line(p_l + DOWN * 0.14, p_l + UP * 0.14, color=GOLD, stroke_width=3.5),
        )
        dist_lab = T("distance", size=24, color=GOLD).next_to(bracket, UP, buff=0.1)
        eq = T("speed = distance ÷ time", size=30, color=TEXT, weight=BOLD).move_to([0.0, -1.85, 0])
        self.play(Create(bracket), FadeIn(dist_lab), FadeIn(eq), run_time=0.7)

        self.at("track ends look alike")
        self.play(FadeOut(ghost_early), FadeOut(glide_now), FadeOut(bracket), FadeOut(dist_lab), FadeOut(eq), run_time=0.4)
        uni_track = make_track(-3.6, 3.6, ty, stroke_width=11, marked_minus=False)
        uni_lab = T("ends look alike", size=28, color=TEXT).move_to([0.0, -1.65, 0])
        self.play(FadeIn(uni_track), FadeIn(uni_lab), run_time=0.5)

        self.at("brightly marked minus end")
        marked_track = make_track(-3.6, 3.6, ty, stroke_width=11, marked_minus=True, minus_frac=0.20)
        lab_minus = T("−", size=34, color=CYAN, weight=BOLD).next_to([-3.6, ty, 0], LEFT, buff=0.2)
        lab_plus = T("+", size=34, color=TEAL, weight=BOLD).next_to([3.6, ty, 0], RIGHT, buff=0.2)
        mark_lab = T("marked minus end", size=28, color=CYAN, weight=BOLD).move_to([0.0, -1.65, 0])
        self.play(ReplacementTransform(uni_track, marked_track), FadeIn(lab_minus), FadeIn(lab_plus),
                  swap(uni_lab, mark_lab, run_time=0.5), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ s07_col_predict
class S07ColPredict(SpokenScene):
    def construct(self):
        p = build_predict_scene()
        # Keep cue objects out until their spoken words (avoids set_opacity turning ATP pill solid)
        p.remove(p.ref_arrow, p.ref_lab, p.pin, p.atp)
        q = question_card("Which end leads?", y=-3.0, color=GOLD, size=32)
        self.add(p)

        self.at("walk toward the plus end")
        self.play(FadeIn(p.ref_arrow), FadeIn(p.ref_lab), run_time=0.55)

        self.at("tails fixed to glass")
        self.play(FadeIn(p.pin), run_time=0.45)

        self.at("atp fueling")
        self.play(FadeIn(p.atp), run_time=0.45)

        self.at("which end")
        self.play(FadeIn(q), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ s08_pause
class S08Pause(PredictPause):
    QUESTION = "Which end leads?"
    CARD = {"y": -3.0, "color": GOLD, "size": 32}
    SECONDS = 4.5

    def backdrop(self):
        return build_predict_scene()


# ------------------------------------------------------------------ s09_col_answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        p = build_predict_scene()
        q = question_card("Which end leads?", y=-3.0, color=GOLD, size=32)
        self.add(p, q)

        self.at("minus end leads")
        lead_arrow = Arrow([-3.88, p.ty, 0], [-4.32, p.ty, 0], color=CYAN, stroke_width=7, buff=0)
        ans_lab = T("− end leads", size=30, color=CYAN, weight=BOLD).move_to([0.0, -2.95, 0])
        self.play(FadeOut(q), Create(lead_arrow), FadeIn(ans_lab),
                  p.lab_minus.animate.move_to([-3.50, p.ty + 0.36, 0]), run_time=0.55)

        # Literal mechanism: tail pinned at (0, sy); track shifts left as feet reach right & swing back
        self.at("each motor steps")
        tx = ValueTracker(0.0)

        def mk_moving_track():
            s = tx.get_value()
            x0, x1 = -3.8 + s, 3.8 + s
            tr = make_track(x0, x1, p.ty, stroke_width=11, marked_minus=True, minus_frac=0.20)
            lm = T("−", size=32, color=CYAN, weight=BOLD).move_to([x0 + 0.30, p.ty + 0.36, 0])
            lp = T("+", size=32, color=TEAL, weight=BOLD).next_to([x1, p.ty, 0], RIGHT, buff=0.16)
            return VGroup(tr, lm, lp)

        # Rebuild moving track & keep lead arrow inside chamber wall (x >= -5.0)
        self.remove(p.track, p.lab_minus, p.lab_plus, lead_arrow)
        mov_track = always_redraw(mk_moving_track)
        lead_arrow = always_redraw(lambda: Arrow(
            [-3.88 + tx.get_value(), p.ty, 0],
            [-4.32 + tx.get_value(), p.ty, 0],
            color=CYAN, stroke_width=7, buff=0,
        ))
        self.add(mov_track, lead_arrow)

        # Animate feet stepping: right foot reaches toward '+' and left foot lifts back
        base_fr = p.motor.foot_r.get_start()
        base_fl = p.motor.foot_l.get_start()
        self.play(
            Rotate(p.motor.foot_r, angle=-0.38, about_point=base_fr),
            Rotate(p.motor.foot_l, angle=0.22, about_point=base_fl),
            run_time=0.5,
        )

        self.at("tail is fixed")
        self.play(
            p.pin.animate.set_color(GOLD),
            run_time=0.4,
        )

        self.at("pushes the loose track")
        self.play(
            Rotate(p.motor.foot_r, angle=0.54, about_point=base_fr),
            Rotate(p.motor.foot_l, angle=-0.46, about_point=base_fl),
            tx.animate.set_value(-0.28),
            run_time=0.85,
            rate_func=smooth,
        )
        # Repeat with 2 matching-scale pinned motors; all 3 step together while track slides left
        m_left = make_motor(scale=1.55, dyed=False, tail_down=True).move_to([-2.0, p.sy + 0.92, 0])
        m_right = make_motor(scale=1.55, dyed=False, tail_down=True).move_to([2.0, p.sy + 0.92, 0])
        pin_l = make_pin(-2.0, p.sy, height=0.28)
        pin_r = make_pin(2.0, p.sy, height=0.28)
        self.play(FadeIn(m_left), FadeIn(m_right), FadeIn(pin_l), FadeIn(pin_r), run_time=0.35)
        self.play(
            Rotate(p.motor.foot_r, angle=-0.42, about_point=base_fr),
            Rotate(p.motor.foot_l, angle=0.38, about_point=base_fl),
            Rotate(m_left.foot_r, angle=-0.36, about_point=m_left.foot_r.get_start()),
            Rotate(m_left.foot_l, angle=0.28, about_point=m_left.foot_l.get_start()),
            Rotate(m_right.foot_r, angle=-0.36, about_point=m_right.foot_r.get_start()),
            Rotate(m_right.foot_l, angle=0.28, about_point=m_right.foot_l.get_start()),
            run_time=0.45,
            rate_func=smooth,
        )
        self.play(
            Rotate(p.motor.foot_r, angle=0.46, about_point=base_fr),
            Rotate(p.motor.foot_l, angle=-0.40, about_point=base_fl),
            Rotate(m_left.foot_r, angle=0.44, about_point=m_left.foot_r.get_start()),
            Rotate(m_left.foot_l, angle=-0.36, about_point=m_left.foot_l.get_start()),
            Rotate(m_right.foot_r, angle=0.44, about_point=m_right.foot_r.get_start()),
            Rotate(m_right.foot_l, angle=-0.36, about_point=m_right.foot_l.get_start()),
            tx.animate.set_value(-0.52),
            run_time=0.85,
            rate_func=smooth,
        )

        self.at("leading end reveals")
        # Transform: pin the track down and let ONE CYAN-labeled motor walk toward '+'
        self.play(
            FadeOut(m_left), FadeOut(m_right), FadeOut(pin_l), FadeOut(pin_r),
            FadeOut(p.motor), FadeOut(p.pin), FadeOut(lead_arrow), FadeOut(ans_lab), FadeOut(p.atp),
            run_time=0.45,
        )
        self.remove(mov_track)
        fixed_track = make_track(-3.6, 3.6, p.sy + 0.52, stroke_width=10, marked_minus=True, minus_frac=0.18)
        t_pins = VGroup(*[make_pin(x, p.sy, height=0.46) for x in (-2.5, 0.0, 2.5)])
        lm_f = T("−", size=32, color=CYAN, weight=BOLD).next_to([-3.6, p.sy + 0.52, 0], LEFT, buff=0.18)
        lp_f = T("+", size=32, color=TEAL, weight=BOLD).next_to([3.6, p.sy + 0.52, 0], RIGHT, buff=0.18)
        wx = ValueTracker(-1.4)
        walker = make_motor(scale=1.15, dyed=True, dye_lit=True, tail_down=False)
        walker.add_updater(lambda m: m.move_to([wx.get_value(), p.sy + 0.94, 0]))
        walk_lab = T("walks toward +", size=30, color=ORANGE, weight=BOLD).move_to([0.0, -2.95, 0])
        self.play(Create(t_pins), FadeIn(fixed_track), FadeIn(lm_f), FadeIn(lp_f), FadeIn(walker), FadeIn(walk_lab), run_time=0.5)
        self.play(wx.animate.set_value(2.1), run_time=1.8, rate_func=linear)
        self.finish()


# ------------------------------------------------------------------ s10_grad_controls
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        chamber = make_glass_chamber(width=9.6, height=3.8, center=(0.0, -0.45, 0), glass_h=0.44)
        sy = chamber.surface_y
        tag = scope_tag("schematic")

        m_pins = VGroup(*[make_pin(x, sy, height=0.26) for x in (-2.4, 0.0, 2.4)])
        motors = VGroup(*[make_motor(scale=1.05, dyed=False, tail_down=True).move_to([x, sy + 0.66, 0]) for x in (-2.4, 0.0, 2.4)])
        ty = sy + 1.00
        tx = ValueTracker(0.0)
        track = always_redraw(lambda: make_track(-3.2 + tx.get_value(), 3.2 + tx.get_value(), ty, stroke_width=10))
        self.add(badge, chamber, m_pins, motors, track, tag)

        # Hop to Graduate on "what could fool"
        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("without atp")
        case1 = boxed_label("no ATP", color=GOLD, size=28, pad=0.14).move_to([0.0, 2.15, 0])
        self.play(FadeIn(case1), run_time=0.45)
        # Track holds completely still (expected when ATP is absent)
        self.wait(0.8)

        self.at("if tracks still move")
        drift_shaft = DashedLine([-3.2, ty + 0.65, 0], [2.95, ty + 0.65, 0],
                                 color=RED_WARN, stroke_width=5, dash_length=0.22)
        drift_tip = Triangle(fill_color=RED_WARN, fill_opacity=1.0, stroke_width=0).scale(0.18).rotate(-PI / 2).move_to([3.08, ty + 0.65, 0])
        drift_arrow = VGroup(drift_shaft, drift_tip)
        drift_lab = T("possible drift", size=28, color=RED_WARN, weight=BOLD).next_to(drift_arrow, UP, buff=0.14)
        self.play(Create(drift_arrow), FadeIn(drift_lab), tx.animate.set_value(0.75), run_time=1.8, rate_func=linear)

        self.at("known working motor")
        # Clear previous case completely and center track on all 3 motors before gliding LEFT
        self.play(FadeOut(drift_arrow), FadeOut(drift_lab), run_time=0.3)
        tx.set_value(0.55)
        case2 = boxed_label("known working motor", color=TEAL, size=28, pad=0.14).move_to([0.0, 2.15, 0])
        atp = make_atp_badge(size=26).move_to([2.8, sy + 2.05, 0])
        self.play(swap(case1, case2, run_time=0.5), FadeIn(atp), run_time=0.5)
        # Glide steadily LEFT (consistent with s09_col_answer), staying supported on all 3 motors
        self.play(tx.animate.set_value(-0.65), run_time=2.3, rate_func=linear)

        self.at("if it stalls")
        # Track freezes and a RED '?' appears over the whole chamber
        q_mark = T("?", size=96, color=RED_WARN, weight=BOLD).move_to(chamber.chamber.get_center() + UP * 0.45)
        self.play(FadeIn(q_mark), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ s11_grad_limits
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Left side: microscope view at top
        mview = RoundedRectangle(corner_radius=0.16, width=5.8, height=2.2,
                                 stroke_color=GRAY, stroke_width=2.5,
                                 fill_color="#0D1118", fill_opacity=0.92).move_to([-2.9, 0.35, 0])
        tr = make_track(-5.2, -0.6, 0.35, stroke_width=8)
        sx = ValueTracker(-4.8)
        spot_op = ValueTracker(1.0)
        spot = always_redraw(lambda: VGroup(
            Dot([sx.get_value(), 0.35, 0], radius=0.22, color=CYAN).set_opacity(0.32 * spot_op.get_value()),
            Dot([sx.get_value(), 0.35, 0], radius=0.11, color=CYAN).set_opacity(spot_op.get_value()),
        ))
        self.add(badge, mview, tr, spot, tag)
        self.play(sx.animate.set_value(-2.8), run_time=1.0, rate_func=linear)

        self.at("fade a die")
        self.play(sx.animate.set_value(-1.6), spot_op.animate.set_value(0.0), run_time=1.0, rate_func=linear)

        self.at("vanishing spot")
        # Cutaway below labeled 'possible causes' with two side-by-side panels
        causes_lab = T("possible causes", size=24, color=TEXT, weight=BOLD).move_to([-2.9, -1.02, 0])
        box_a = RoundedRectangle(corner_radius=0.12, width=2.7, height=1.7,
                                 stroke_color=GRAY, stroke_width=2, fill_color="#121822", fill_opacity=0.85).move_to([-4.35, -2.18, 0])
        tr_a = make_track(-5.45, -3.25, -2.52, stroke_width=6)
        m_a = make_motor(scale=0.75, dyed=True, dye_lit=False, tail_down=False).move_to([-4.35, -2.22, 0])
        la = T("dye faded", size=24, color=TEXT).move_to([-4.35, -3.26, 0])

        box_b = RoundedRectangle(corner_radius=0.12, width=2.7, height=1.7,
                                 stroke_color=GRAY, stroke_width=2, fill_color="#121822", fill_opacity=0.85).move_to([-1.45, -2.18, 0])
        ev_b = make_evanescent_layer(-2.75, -0.15, -2.72, height=0.55, strips=10, max_opacity=0.40)
        tr_b = make_track(-2.55, -0.35, -2.52, stroke_width=6)
        m_b = make_motor(scale=0.68, dyed=True, dye_lit=False, tail_down=False).move_to([-1.45, -1.96, 0])
        lb = T("let go", size=24, color=TEXT).move_to([-1.45, -3.26, 0])

        self.play(FadeIn(causes_lab), FadeIn(box_a), FadeIn(tr_a), FadeIn(m_a), FadeIn(la),
                  FadeIn(box_b), FadeIn(ev_b), FadeIn(tr_b), FadeIn(m_b), FadeIn(lb), run_time=0.6)

        self.at("cannot show")
        self.play(m_b.animate.shift(UP * 0.14), run_time=0.8, rate_func=smooth)

        # Right side: compact GRAY cell outline popping three tags one at a time
        cell = make_cell_outline(width=4.6, height=4.0, center=(3.55, -0.45, 0))
        self.at("cellular crowds")
        self.play(FadeIn(cell), run_time=0.45)
        crowds = VGroup(*[
            make_motor(scale=0.65, dyed=False, tail_down=True).move_to(p)
            for p in [(2.9, -0.1, 0), (3.6, 0.25, 0), (4.2, -0.25, 0), (3.3, -0.8, 0), (4.0, -0.9, 0)]
        ])
        crowds_lab = T("crowds", size=28, color=ORANGE, weight=BOLD).move_to([3.55, -2.95, 0])
        self.play(FadeIn(crowds), FadeIn(crowds_lab), run_time=0.45)

        self.at("heavy loads")
        self.play(FadeOut(crowds), FadeOut(crowds_lab), run_time=0.25)
        lt = make_track(2.0, 5.1, -0.95, stroke_width=7)
        lm = make_motor(scale=0.85, dyed=False, tail_down=False).move_to([3.55, -0.6, 0])
        block = RoundedRectangle(corner_radius=0.08, width=1.2, height=0.8,
                                 fill_color=GRAY, fill_opacity=0.85, stroke_color=TEXT, stroke_width=2.5).move_to([3.55, 0.15, 0])
        load_lab = T("load", size=28, color=TEXT, weight=BOLD).move_to([3.55, -2.95, 0])
        self.play(FadeIn(lt), FadeIn(lm), FadeIn(block), FadeIn(load_lab), run_time=0.45)

        self.at("capped ends")
        self.play(FadeOut(lt), FadeOut(lm), FadeOut(block), FadeOut(load_lab), run_time=0.25)
        ct = make_track(2.0, 4.9, -0.45, stroke_width=10)
        cap = RoundedRectangle(corner_radius=0.08, width=0.38, height=0.68,
                               fill_color=RED_WARN, fill_opacity=0.85, stroke_color=RED_WARN, stroke_width=2).move_to([4.95, -0.45, 0])
        cap_lab = T("capped end", size=28, color=RED_WARN, weight=BOLD).move_to([3.55, -2.95, 0])
        self.play(FadeIn(ct), FadeIn(cap), FadeIn(cap_lab), run_time=0.45)

        self.at("checked in cells")
        self.play(cell.animate.set_stroke(color=TEAL, width=4.5), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ s12_grad_enabled
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Chamber shifts left
        chamber = make_glass_chamber(width=5.0, height=3.4, center=(-3.2, -0.5, 0), glass_h=0.36)
        sy = chamber.surface_y
        tr = make_track(-5.2, -1.2, sy + 0.48, stroke_width=9)
        mx = ValueTracker(-4.2)
        motor = make_motor(scale=0.92, dyed=True, dye_lit=True, tail_down=False)
        motor.move_to([mx.get_value(), sy + 0.84, 0])
        motor.add_updater(lambda m: m.move_to([mx.get_value(), sy + 0.84, 0]))
        self.add(badge, chamber, tr, motor, tag)

        # Clause 1: dynamic instability (microtubule grows & shrinks from same right end)
        self.at("microtubules switching")
        mt_len = ValueTracker(1.2)
        anchor = Line([0.8, -0.65, 0], [0.8, -0.05, 0], color=GRAY, stroke_width=6).set_cap_style(CapStyleType.ROUND)
        mt = always_redraw(lambda: Line([0.8, -0.35, 0], [0.8 + mt_len.get_value(), -0.35, 0],
                                        color=TEAL, stroke_width=14).set_cap_style(CapStyleType.ROUND))
        lab1 = T("dynamic instability", size=28, color=TEAL, weight=BOLD).move_to([3.1, -1.75, 0])
        self.play(FadeIn(anchor), FadeIn(mt), FadeIn(lab1), run_time=0.4)

        self.at("growing and shrinking")
        self.play(mt_len.animate.set_value(4.4), mx.animate.set_value(-2.8), run_time=1.0, rate_func=linear)
        self.play(mt_len.animate.set_value(1.5), mx.animate.set_value(-2.2), run_time=0.65, rate_func=linear)

        # Clause 2: dynein sliding microtubules (dark-field: bright white on dark, no CYAN tag)
        self.at("dynein")
        self.play(FadeOut(anchor), FadeOut(mt), FadeOut(lab1), run_time=0.25)
        df_box = RoundedRectangle(corner_radius=0.14, width=5.2, height=2.2,
                                  stroke_color=GRAY, stroke_width=2, fill_color="#07090D", fill_opacity=0.98).move_to([3.1, -0.35, 0])
        slide = ValueTracker(0.0)
        dbl1 = always_redraw(lambda: Line([1.1 + slide.get_value(), 0.0, 0], [3.6 + slide.get_value(), 0.0, 0],
                                          color=TEXT, stroke_width=11).set_cap_style(CapStyleType.ROUND))
        dbl2 = always_redraw(lambda: Line([2.3 - slide.get_value(), -0.7, 0], [4.8 - slide.get_value(), -0.7, 0],
                                          color=TEXT, stroke_width=11).set_cap_style(CapStyleType.ROUND))
        atp = make_atp_badge(size=24).move_to([3.1, 0.95, 0])
        lab2 = T("dark-field", size=28, color=TEXT, weight=BOLD).move_to([3.1, -1.85, 0])
        self.play(FadeIn(df_box), FadeIn(dbl1), FadeIn(dbl2), FadeIn(atp), FadeIn(lab2), run_time=0.35)
        self.play(slide.animate.set_value(0.9), mx.animate.set_value(-1.6), run_time=1.4, rate_func=linear)

        # Clause 3: ATP synthase spinning (fixed ORANGE head, shaft + CYAN filament turning in steps)
        self.at("atp synthase")
        self.play(FadeOut(df_box), FadeOut(dbl1), FadeOut(dbl2), FadeOut(atp), FadeOut(lab2), run_time=0.25)
        center_s = np.array([3.1, -0.35, 0.0])
        base_head = Circle(radius=0.52, fill_color=ORANGE, fill_opacity=0.92, stroke_color=ORANGE, stroke_width=3).move_to(center_s)
        ang = ValueTracker(0.0)
        rotor = always_redraw(lambda: VGroup(
            Line(center_s, center_s + 1.15 * np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0]),
                 color=CYAN, stroke_width=8).set_cap_style(CapStyleType.ROUND),
            Dot(center_s, radius=0.14, color=TEXT),
        ))
        atp2 = make_atp_badge(size=24).move_to([1.5, 0.75, 0])
        lab3 = T("ATP synthase rotation", size=28, color=CYAN, weight=BOLD).move_to([3.1, -1.85, 0])
        self.play(FadeIn(base_head), FadeIn(rotor), FadeIn(atp2), FadeIn(lab3), run_time=0.3)
        for step in (TAU / 3, 2 * TAU / 3, TAU):
            self.play(ang.animate.set_value(step), run_time=0.45, rate_func=smooth)
        self.finish()


# ------------------------------------------------------------------ s13_close
class S13Close(SpokenScene):
    def construct(self):
        # Start with the full HopLadder at left (Graduate highlighted)
        lad = HopLadder(
            [{"level": l} for l in LEVELS],
            here=3,
            x=-5.65,
            y_bottom=-2.45,
            spacing=1.32,
            text_w=5.1,
            hex_h=0.68,
            level_size=24,
            title_size=24,
            note_size=22,
        )
        # Right: clean glass chamber payoff with CYAN-labeled ORANGE motor stepping on TEAL track
        chamber = make_glass_chamber(width=5.4, height=3.4, center=(3.3, -0.35, 0), glass_h=0.38)
        sy = chamber.surface_y
        ty = sy + 0.55
        track = make_track(1.1, 5.5, ty, stroke_width=10)
        pins = VGroup(*[make_pin(x, sy, height=ty - sy - 0.05) for x in (1.7, 4.9)])
        mx = ValueTracker(1.8)
        motor = make_motor(scale=1.1, dyed=True, dye_lit=True, tail_down=False)
        motor.add_updater(lambda m: m.move_to([mx.get_value(), ty + 0.42, 0]))
        tag = scope_tag("schematic")

        # Subtle continuous stepping throughout the close scene
        def walk(mob, dt):
            mx.set_value(mx.get_value() + 0.65 * dt)
            if mx.get_value() > 4.7:
                mx.set_value(1.8)

        self.add(lad, chamber, track, pins, motor, tag)
        motor.add_updater(walk)

        # Single-word cues specified by TASK.md (first occurrence in s13_close)
        self.at("out")
        self.play(FadeIn(lad.fill(0, RUNG_TITLES[0])), run_time=0.4)

        self.at("the")
        self.play(FadeIn(lad.fill(1, RUNG_TITLES[1])), run_time=0.4)

        self.at("and")
        self.play(FadeIn(lad.fill(2, RUNG_TITLES[2])), run_time=0.4)

        self.at("up")
        self.play(FadeIn(lad.fill(3, RUNG_TITLES[3])), run_time=0.4)

        self.finish()


# ------------------------------------------------------------------ s14_end
class S14End(EndCard):
    LINE = "Out of the crowded cell and lit up, molecular machines can be watched at work."
