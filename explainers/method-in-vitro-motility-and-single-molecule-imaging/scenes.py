"""
In Vitro Motility: The Gliding Assay  —  Ladder teaching film (19 scenes)

COLOUR MAP (one colour per concept, kept across the whole film):
    TEAL   (#3FB8C0)  microtubule tracks, ruler analogy, kymograph band, gliding arrows
    ORANGE (#E87A3E)  motor proteins, flipped toy car analogy, ATP synthase head
    WHITE  (#FFFFFF)  pre-made bright minus end of a microtubule (marked end)
    GOLD   (#D4A843)  ATP fuel dots/badge, active ladder rung, level badge name
    TEXT   (#F2F2F0)  CREAM labels, axes, brackets, pin marks, question/answer chips
    GREEN  (#6BCB77)  expected control check ("expected: still")
    RED    (#E55353)  failed control, drift arrows/border, untrusted speed cross
    GREY   (#8A95A5)  reference "still" band in speed scene, scope tag

ONE WORLD:
    A fluorescence microscope flow cell seen in two views:
    (1) side view on a smooth glass slab (plate_glass) where tails pin motors to push tracks,
    (2) top-down camera movie on a lab monitor (plate_monitor) sliced into a kymograph.
    Analogy: flipped orange toy car (plate_toycar) whose spinning wheels push a teal ruler left.

WHAT CHANGES ON SCREEN (every spoken scene):
    s00_hook         6 orange motors step along 6 code-drawn teal segments on plate_cell; ring closes on one motor; 2 question chips pop in.
    s02_g7_name      Motor+track lifts from cell thumbnail in arc onto microscope slide; slide briefly highlights.
    s03_g7_car       Wheels spin CCW (computed rotation); teal ruler lowers and slides LEFT across wheel tops opposite dashed orange arrow.
    s04_hs_parts     Hex hops to High school; 2 identical motors land on 1 microtubule, walk 3 steps toward '+' and '-' with ATP dots arriving/fading.
    s05_hs_glide     5 pinned motors cycle staggered reach-right/grip/swing-left strokes, gliding endless microtubule LEFT (no ends in frame).
    s06_hs_mark      Microtubule glows teal, camera shutter blinks, '?' tags appear, then swaps to pre-made bright-WHITE-minus-end tube.
    s07_hs_uses      3 compact labeled objects pop in sequentially (vial+slide, nerve fiber+track+motor, +/- sorting tray+motor dropping in).
    s08_col_kymo     Hex hops to College; monitor track glides LEFT while 2 dim tracks glide outside strip; 6 rows stack downward then close into computed kymograph band x(t) = x0 - 0.5*t.
    s09_col_speed    Reference 'still' band draws and fades; 10 um / 20 s right-triangle brackets mark WHITE edge; arithmetic builds 'speed = 10 um / 20 s = 0.5 um/s'; monitor track keeps gliding.
    s10_col_predict  Monitor freezes with '-' leading and '<-' arrow; kymograph shifts down for flipped-car clue inset; question chip appears.
    s12_col_answer   4 pinned motors reach RIGHT toward '+' then swing LEFT, gliding both-ends-visible tube LEFT with WHITE '-' leading; car inset wheels spin & ruler slides in step.
    s13_grad_control Hex hops to Graduate; faint flow lines sweep LEFT nudging tracks; no-ATP badge struck through; 3 still tracks (WHITE L,R,R) build 3 vertical kymographs row by row.
    s14_grad_fail    Upper 3 expected-still kymographs hold; monitor gets dashed RED border as 3 tracks drift LEFT with parallel RED arrows; 3 lower kymographs slant LEFT identically; WHITE edges pulse; 'speed' crossed out.
    s15_grad_enabled Left: pinned motors glide track RIGHT ('+' leading, fruit-fly motor). Right: fixed orange ATP synthase head rotates teal filament in three 120-deg steps with ATP dots.
    s16_grad_limit   plate_cell returns with 2 crossing segments; ringed motor gets jostled by 2 neighbors and pauses once; glass != cell and arrow back to cell.
    s17_close        Corner badge grows into full HopLadder (here=3); 4 rung titles fill in order beside slanted College kymograph annotated with slope=speed and lead=direction.
"""
from bp_parts import *
from bp_ladder import HopLadder

# Concept colour aliases (keep distinct across the whole film)
MOTOR = "#E87A3E"       # distinct warm orange for motors & toy car
CREAM = TEXT            # warm off-white for labels, pins, brackets
TRACK = TEAL            # microtubules & ruler
MARK_END = WHITE        # bright marked minus end
FUEL = GOLD             # ATP fuel & active rung

# Plate landmarks (measured from 1672x941 PNGs mapped to 14.222 x 8.0 Manim frame)
GLASS_TOP_Y = -2.44     # plate_glass.png crisp horizontal top edge of glass slab
CAR_WHEEL_Y = 1.44      # plate_toycar.png tops of the rubber tires
CAR_LEFT_WHEEL_X = -4.60
CAR_RIGHT_WHEEL_X = -0.62
MON_X0, MON_X1 = -6.58, 0.32   # plate_monitor.png inner black screen horizontal bounds
MON_Y0, MON_Y1 = -1.52, 2.58   # plate_monitor.png inner black screen vertical bounds
SCOPE_SLIDE_CENTER = np.array([-1.65, -0.62, 0.0])

LEVELS = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ shared helpers
def _plate(filename):
    img = ImageMobject(f"media/{filename}")
    img.set_width(config.frame_width)
    img.move_to(ORIGIN)
    img.set_z_index(-20)
    return img


def level_badge(level_index):
    """Mini hop ladder inside x in [-6.3, -3.6], y in [1.7, 3.5].
    Four rungs, simplest at bottom; current rung GOLD with Hex standing on it.
    """
    x = -5.88
    half = 0.21
    y_bot = 2.02
    spacing = 0.36
    top = y_bot + 3 * spacing

    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, top + 0.22, 0],
             color=CREAM, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0],
             color=CREAM, stroke_width=4.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_bar = Line([x - half * 0.85, y_bot + level_index * spacing, 0],
                    [x + half * 0.85, y_bot + level_index * spacing, 0],
                    color=GOLD, stroke_width=5.0)
    gold_bar.layout_ok = True

    hx = hex_mascot(0.34)
    hx.move_to([x, y_bot + level_index * spacing + hx.height / 2 + 0.02, 0])
    hx.layout_ok = True

    label = T(LEVELS[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([-5.42, y_bot + 1.5 * spacing, 0], aligned_edge=LEFT)

    # Subtle dark pill behind badge so text is crisp over bright plates
    left_edge = x - half - 0.14
    w = max(2.45, (label.get_right()[0] - left_edge) + 0.18)
    bg = RoundedRectangle(
        corner_radius=0.14,
        width=w,
        height=1.56,
        stroke_width=0,
        fill_color=BG,
        fill_opacity=0.66,
    )
    bg.move_to([left_edge + w / 2, y_bot + 1.5 * spacing + 0.04, 0])
    bg.set_z_index(18)

    g = VGroup(bg, rails, rungs, gold_bar, hx, label)
    g.set_z_index(20)
    g.rails, g.rungs, g.gold_bar, g.hex, g.label, g.bg = rails, rungs, gold_bar, hx, label, bg
    g.x, g.y_bot, g.spacing, g.level = x, y_bot, spacing, level_index
    return g


def hop_badge(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung on the corner badge with a clean label swap and brief scale pulse."""
    old_label = badge.label
    target_y = badge.y_bot + new_level * badge.spacing
    new_label = T(LEVELS[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to(old_label.get_left(), aligned_edge=LEFT)
    new_label.set_z_index(21)

    # Resize dark pill to match the wider of the two labels cleanly
    left_edge = badge.x - 0.21 - 0.14
    new_w = max(2.45, (new_label.get_right()[0] - left_edge) + 0.18)
    new_bg = RoundedRectangle(
        corner_radius=0.14,
        width=new_w,
        height=1.56,
        stroke_width=0,
        fill_color=BG,
        fill_opacity=0.66,
    )
    new_bg.move_to([left_edge + new_w / 2, badge.y_bot + 1.5 * badge.spacing + 0.04, 0])
    new_bg.set_z_index(18)

    target_hex_pos = np.array([badge.x, target_y + badge.hex.height / 2 + 0.02, 0])
    scene.play(
        badge.hex.animate(path_arc=-0.95).move_to(target_hex_pos),
        badge.gold_bar.animate.move_to([badge.x, target_y, 0]),
        Transform(badge.bg, new_bg),
        FadeOut(old_label, run_time=run_time * 0.4),
        run_time=run_time * 0.6,
        rate_func=smooth,
    )
    badge.remove(old_label)
    scene.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    badge.level = new_level
    scene.play(FadeIn(new_label, run_time=run_time * 0.4))
    scene.play(
        badge.animate.scale(1.16, about_point=badge.get_corner(UL)),
        run_time=0.14,
        rate_func=there_and_back,
    )


def make_motor(scale=1.0, pinned=False, head_phase=0.0):
    """Two-footed schematic motor protein (no molecular structure).
    Tail at bottom (origin when pinned), two small rounded feet at top.
    """
    s = scale
    tail = Line([0, 0, 0], [0, 0.56 * s, 0], color=MOTOR, stroke_width=5.5 * s)
    stalk = Line([0, 0.35 * s, 0], [0, 0.62 * s, 0], color=MOTOR, stroke_width=5.0 * s)
    dx_l = -0.18 * s + 0.09 * s * np.sin(head_phase)
    dx_r = 0.18 * s - 0.09 * s * np.sin(head_phase)
    leg_l = Line([0, 0.54 * s, 0], [dx_l, 0.80 * s, 0], color=MOTOR, stroke_width=4.6 * s)
    leg_r = Line([0, 0.54 * s, 0], [dx_r, 0.80 * s, 0], color=MOTOR, stroke_width=4.6 * s)
    foot_l = Dot([dx_l, 0.84 * s, 0], radius=0.095 * s, color=MOTOR)
    foot_r = Dot([dx_r, 0.84 * s, 0], radius=0.095 * s, color=MOTOR)
    g = VGroup(tail, stalk, leg_l, leg_r, foot_l, foot_r)
    if pinned:
        pin = VGroup(
            Dot([0, 0, 0], radius=0.065 * s, color=CREAM),
            Circle(radius=0.115 * s, color=CREAM, stroke_width=2.0 * s),
        )
        pin.layout_ok = True
        g.add(pin)
        g.pin = pin
    g.foot_l, g.foot_r, g.leg_l, g.leg_r, g.tail = foot_l, foot_r, leg_l, leg_r, tail
    return g


def make_tube(length=5.2, height=0.34, bright_left=False, bright_right=False, glow=False, color=TRACK):
    """Schematic microtubule: hollow cylinder (two parallel lines + faint diagonal stripes).
    Optionally marks the left or right fifth in bright WHITE (pre-made bright minus end).
    """
    g = VGroup()
    if glow:
        halo = RoundedRectangle(
            corner_radius=height * 0.55,
            width=length + 0.16,
            height=height + 0.24,
            fill_color=color,
            fill_opacity=0.22,
            stroke_width=0,
        )
        g.add(halo)

    body = Rectangle(width=length, height=height, fill_color=color, fill_opacity=0.25,
                     stroke_color=color, stroke_width=3.2)
    g.add(body)

    # Faint schematic stripes along the tube
    n_stripes = max(4, int(length / 0.42))
    stripes = VGroup()
    for i in range(1, n_stripes):
        sx = -length / 2 + i * (length / n_stripes)
        stripes.add(Line([sx - 0.06, -height / 2 + 0.03, 0],
                         [sx + 0.06, height / 2 - 0.03, 0],
                         color=color, stroke_width=1.5, stroke_opacity=0.45))
    g.add(stripes)

    seg_w = length * 0.20
    if bright_left:
        b = Rectangle(width=seg_w, height=height, fill_color=MARK_END, fill_opacity=0.95,
                      stroke_color=MARK_END, stroke_width=2.5)
        b.move_to([-length / 2 + seg_w / 2, 0, 0])
        if glow:
            bh = RoundedRectangle(corner_radius=height * 0.5, width=seg_w + 0.12, height=height + 0.2,
                                  fill_color=MARK_END, fill_opacity=0.28, stroke_width=0).move_to(b)
            g.add(bh)
        g.add(b)
    if bright_right:
        b = Rectangle(width=seg_w, height=height, fill_color=MARK_END, fill_opacity=0.95,
                      stroke_color=MARK_END, stroke_width=2.5)
        b.move_to([length / 2 - seg_w / 2, 0, 0])
        if glow:
            bh = RoundedRectangle(corner_radius=height * 0.5, width=seg_w + 0.12, height=height + 0.2,
                                  fill_color=MARK_END, fill_opacity=0.28, stroke_width=0).move_to(b)
            g.add(bh)
        g.add(b)
    return g


def make_atp_dot(scale=1.0):
    d = Dot(radius=0.14 * scale, color=FUEL)
    lbl = T("ATP", size=max(22, int(22 * scale)), color=BG, weight=BOLD)
    if scale < 0.85:
        return d
    r = RoundedRectangle(corner_radius=0.14, width=lbl.width + 0.22, height=lbl.height + 0.14,
                         fill_color=FUEL, fill_opacity=0.95, stroke_color=FUEL, stroke_width=1.5)
    g = VGroup(r, lbl.move_to(r))
    return g


def mini_flipped_car(scale=0.68, spin_phase=None, ruler_shift=None):
    """Compact code-drawn flipped orange toy car analogy with opposing arrows."""
    s = scale
    # Car body upside down, nose pointing right
    body = RoundedRectangle(corner_radius=0.18 * s, width=2.2 * s, height=0.58 * s,
                            fill_color=MOTOR, fill_opacity=0.92, stroke_color=MOTOR, stroke_width=2.0)
    roof = RoundedRectangle(corner_radius=0.12 * s, width=1.15 * s, height=0.30 * s,
                            fill_color=MOTOR, fill_opacity=0.72, stroke_color=MOTOR, stroke_width=1.5)
    roof.next_to(body, DOWN, buff=-0.06 * s).shift(LEFT * 0.12 * s)
    nose = Dot(body.get_right() + LEFT * 0.10 * s + DOWN * 0.06 * s, radius=0.06 * s, color=CREAM)
    w_l = VGroup(
        Circle(radius=0.26 * s, fill_color="#181C22", fill_opacity=1.0, stroke_color=CREAM, stroke_width=2.2 * s),
        Line(LEFT * 0.18 * s, RIGHT * 0.18 * s, color=CREAM, stroke_width=1.6 * s),
        Line(DOWN * 0.18 * s, UP * 0.18 * s, color=CREAM, stroke_width=1.6 * s),
    ).move_to(body.get_top() + LEFT * 0.62 * s + UP * 0.10 * s)
    w_r = w_l.copy().move_to(body.get_top() + RIGHT * 0.62 * s + UP * 0.10 * s)

    ruler_y = w_l.get_top()[1] + 0.07 * s
    ruler_bar = Rectangle(width=2.45 * s, height=0.16 * s, fill_color=TRACK, fill_opacity=0.88,
                          stroke_color=TRACK, stroke_width=1.8 * s)
    ticks = VGroup(*[
        Line([x * s, 0.0, 0], [x * s, 0.08 * s, 0], color=BG, stroke_width=1.6 * s)
        for x in np.linspace(-1.05, 1.05, 9)
    ])
    ruler = VGroup(ruler_bar, ticks.move_to(ruler_bar.get_top() + DOWN * 0.04 * s))
    ruler.move_to([0, ruler_y, 0])

    # Opposing arrows: dashed ORANGE -> above nose/right, solid TEAL <- above ruler
    drive_arrow = DashedLine(
        body.get_right() + RIGHT * 0.05 * s + UP * 0.08 * s,
        body.get_right() + RIGHT * 0.72 * s + UP * 0.08 * s,
        color=MOTOR, stroke_width=3.2 * s, dash_length=0.09 * s,
    )
    drive_tip = Triangle(fill_color=MOTOR, fill_opacity=1.0, stroke_width=0).scale(0.09 * s).rotate(-PI / 2)
    drive_tip.move_to(drive_arrow.get_end())
    orange_arr = VGroup(drive_arrow, drive_tip)

    push_arr = Arrow(
        ruler.get_top() + RIGHT * 0.65 * s + UP * 0.22 * s,
        ruler.get_top() + LEFT * 0.65 * s + UP * 0.22 * s,
        color=TRACK, stroke_width=3.6 * s, buff=0, max_tip_length_to_length_ratio=0.25,
    )

    car_grp = VGroup(roof, body, nose, w_l, w_r, ruler, orange_arr, push_arr)
    car_grp.w_l, car_grp.w_r, car_grp.ruler = w_l, w_r, ruler
    car_grp.drive_arr, car_grp.push_arr = orange_arr, push_arr
    car_grp.ruler_home = ruler.get_center().copy()

    if spin_phase is not None:
        w_l._prev = spin_phase.get_value()
        w_r._prev = spin_phase.get_value()
        def _spin(mob, _dt=None):
            val = spin_phase.get_value()
            dtheta = val - mob._prev
            mob._prev = val
            mob.rotate(dtheta, about_point=mob.get_center())
        w_l.add_updater(_spin)
        w_r.add_updater(lambda m, dt=None: (
            m.rotate(spin_phase.get_value() - m._prev, about_point=m.get_center()),
            setattr(m, "_prev", spin_phase.get_value()),
        ))
    if ruler_shift is not None:
        base_x = car_grp.ruler_home[0]
        base_y = car_grp.ruler_home[1]
        ruler.add_updater(lambda m: m.move_to([base_x + ruler_shift.get_value(), base_y, 0]))
    return car_grp


def make_kymograph_panel(x0=1.25, x1=5.95, y_top=1.75, y_bot=-1.45,
                         speed=0.5, duration=20.0, start_um=14.0, track_len_um=4.0,
                         show_axes=True, show_title=True, show_schematic=True):
    """Build a computed kymograph panel in the right half of plate_monitor.
    Band equation: x_minus(t) = start_um - speed * t  over t in [0, duration] seconds,
    displayed across position [0, 20] um (left to right) and time [0, 20] s (top to bottom).
    Returns a dict of parts so scenes can reveal rows, then the continuous band, then brackets.
    """
    w = x1 - x0
    h = y_top - y_bot
    pos_max = 20.0

    def to_xy(pos_um, t_s):
        px = x0 + (pos_um / pos_max) * w
        py = y_top - (t_s / duration) * h
        return np.array([px, py, 0.0])

    frame = Rectangle(width=w, height=h, fill_color="#0D1117", fill_opacity=0.92,
                      stroke_color=CREAM, stroke_width=2.0)
    frame.move_to([(x0 + x1) / 2, (y_top + y_bot) / 2, 0])

    # Continuous slanted band polygon (computed from x(t) = start_um - speed * t)
    p0l = to_xy(start_um, 0.0)
    p0r = to_xy(start_um + track_len_um, 0.0)
    p1l = to_xy(start_um - speed * duration, duration)
    p1r = to_xy(start_um - speed * duration + track_len_um, duration)
    band = Polygon(p0l, p0r, p1r, p1l, fill_color=TRACK, fill_opacity=0.80,
                   stroke_color=TRACK, stroke_width=1.5)
    # Bright WHITE leading minus edge (left edge of the band)
    w_um = 0.20 * track_len_um
    e0l = to_xy(start_um, 0.0)
    e0r = to_xy(start_um + w_um, 0.0)
    e1l = to_xy(start_um - speed * duration, duration)
    e1r = to_xy(start_um - speed * duration + w_um, duration)
    white_edge = Polygon(e0l, e0r, e1r, e1l, fill_color=MARK_END, fill_opacity=0.98,
                         stroke_color=MARK_END, stroke_width=1.2)

    # 6 discrete strip rows for the "stack the strips downward" beat
    n_rows = 6
    row_h = (h / n_rows) * 0.72
    row_times = [(i / (n_rows - 1)) * duration for i in range(n_rows)]
    rows = VGroup()
    for i, t_i in enumerate(row_times):
        yc = y_top - (i + 0.5) * (h / n_rows)
        bg_row = Rectangle(width=w, height=row_h, fill_color="#161D26", fill_opacity=0.9,
                           stroke_color=GREY, stroke_width=0.9)
        bg_row.move_to([(x0 + x1) / 2, yc, 0])
        xl = x0 + ((start_um - speed * t_i) / pos_max) * w
        xr = x0 + ((start_um - speed * t_i + track_len_um) / pos_max) * w
        seg = Rectangle(width=xr - xl, height=row_h * 0.65, fill_color=TRACK, fill_opacity=0.9, stroke_width=0)
        seg.move_to([(xl + xr) / 2, yc, 0])
        wseg = Rectangle(width=(xr - xl) * 0.20, height=row_h * 0.65, fill_color=MARK_END, fill_opacity=1.0, stroke_width=0)
        wseg.move_to([xl + (xr - xl) * 0.10, yc, 0])
        rows.add(VGroup(bg_row, seg, wseg))

    # Axes
    pos_arrow = Arrow([x0, y_top + 0.20, 0], [x1, y_top + 0.20, 0],
                      color=CREAM, stroke_width=3.0, buff=0, max_tip_length_to_length_ratio=0.06)
    pos_lbl = T("position →", size=24, color=CREAM).next_to(pos_arrow, UP, buff=0.08)

    time_arrow = Arrow([x0 - 0.20, y_top, 0], [x0 - 0.20, y_bot, 0],
                       color=CREAM, stroke_width=3.0, buff=0, max_tip_length_to_length_ratio=0.08)
    time_lbl = VGroup(
        T("time", size=24, color=CREAM),
        T("↓", size=24, color=CREAM),
    ).arrange(DOWN, buff=0.06).next_to(time_arrow, LEFT, buff=0.08)

    title = T("kymograph", size=28, color=CREAM, weight=BOLD).next_to(pos_lbl, UP, buff=0.14)
    schematic = T("schematic", size=22, color=GREY).move_to([x1 - 0.65, y_bot - 0.26, 0])

    return dict(
        frame=frame, band=band, white_edge=white_edge, rows=rows, row_times=row_times,
        pos_arrow=pos_arrow, pos_lbl=pos_lbl, time_arrow=time_arrow, time_lbl=time_lbl,
        title=title, schematic=schematic, to_xy=to_xy,
        x0=x0, x1=x1, y_top=y_top, y_bot=y_bot,
        start_um=start_um, speed=speed, duration=duration, track_len_um=track_len_um,
        pos_max=pos_max,
    )


def make_narrow_kymo(center_x, y_top, y_bot, width=1.18, slant_left=0.0, white_side="left", outline_color=None):
    """Narrow kymograph for the 3-track no-ATP controls (s13, s14)."""
    h = y_top - y_bot
    frame = Rectangle(width=width, height=h, fill_color="#0D1117", fill_opacity=0.92,
                      stroke_color=CREAM if outline_color is None else outline_color, stroke_width=1.8)
    frame.move_to([center_x, (y_top + y_bot) / 2, 0])

    bw = 0.28
    top_cx = center_x + slant_left * 0.50
    bot_cx = center_x - slant_left * 0.50
    p0l = [top_cx - bw / 2, y_top - 0.04, 0]
    p0r = [top_cx + bw / 2, y_top - 0.04, 0]
    p1l = [bot_cx - bw / 2, y_bot + 0.04, 0]
    p1r = [bot_cx + bw / 2, y_bot + 0.04, 0]
    band = Polygon(p0l, p0r, p1r, p1l, fill_color=TRACK, fill_opacity=0.85,
                   stroke_color=RED if outline_color == RED else TRACK, stroke_width=1.6)

    ew = bw * 0.28
    if white_side == "left":
        edge = Polygon(p0l, [top_cx - bw / 2 + ew, y_top - 0.04, 0],
                       [bot_cx - bw / 2 + ew, y_bot + 0.04, 0], p1l,
                       fill_color=MARK_END, fill_opacity=1.0, stroke_width=0)
    else:
        edge = Polygon([top_cx + bw / 2 - ew, y_top - 0.04, 0], p0r,
                       p1r, [bot_cx + bw / 2 - ew, y_bot + 0.04, 0],
                       fill_color=MARK_END, fill_opacity=1.0, stroke_width=0)

    border = None
    if outline_color == RED:
        border = DashedVMobject(frame.copy().set_fill(opacity=0).set_stroke(RED, 2.5), num_dashes=22)

    return VGroup(frame, band, edge, *( [border] if border else [] )), band, edge


# ================================================================== SCENES
class S00Hook(SpokenScene):
    def construct(self):
        plate = _plate("plate_cell.png")
        self.add(plate)
        badge = level_badge(0)
        self.play(FadeIn(badge, run_time=0.45))

        # 6 code-drawn teal filament segments over the left two-thirds (clear of badge & right third)
        rng = np.random.default_rng(11)
        seg_defs = [
            (np.array([-5.8, -0.6, 0]), np.array([-3.2, 0.5, 0]), 1.0),
            (np.array([-4.9, -2.5, 0]), np.array([-2.0, -1.7, 0]), -1.0),
            (np.array([-2.8, 1.3, 0]), np.array([-0.2, 2.3, 0]), 1.0),
            (np.array([-3.4, -0.2, 0]), np.array([-0.8, -0.9, 0]), -1.0),
            (np.array([-2.1, -2.8, 0]), np.array([0.4, -1.6, 0]), 1.0),
            (np.array([-1.6, 0.6, 0]), np.array([0.5, 1.2, 0]), 1.0),  # ringed motor segment (nearest right)
        ]
        segs = VGroup()
        motors = VGroup()
        prog = [ValueTracker(float(rng.uniform(0.20, 0.40))) for _ in seg_defs]
        for idx, (a, b, d) in enumerate(seg_defs):
            line = Line(a, b, color=TRACK, stroke_width=4.6, stroke_opacity=0.92)
            segs.add(line)
            s = 0.55
            v = b - a
            t_vec = v / np.linalg.norm(v)
            ang = float(np.arctan2(t_vec[1], t_vec[0]))
            n_vec = np.array([-t_vec[1], t_vec[0], 0.0])
            if n_vec[1] < 0:
                n_vec = -n_vec
                rot_angle = ang
            else:
                rot_angle = ang + PI
            m = make_motor(scale=s)
            m.rotate(rot_angle)
            def _update_m(mob, a=a, v=v, n_vec=n_vec, tr=prog[idx], s=s):
                u = tr.get_value() % 1.0
                contact = a + u * v + n_vec * (0.095 * s * 0.72 + 0.025)
                head_mid = 0.5 * (mob.foot_l.get_center() + mob.foot_r.get_center())
                mob.shift(contact - head_mid)
            m.add_updater(_update_m)
            _update_m(m)
            motors.add(m)

        self.play(Create(segs, run_time=0.7), FadeIn(motors, run_time=0.5))

        # Walking motion driven continuously by ValueTrackers
        self.at("motor proteins walking")
        walk_t = ValueTracker(0.0)
        for idx, (_, _, d) in enumerate(seg_defs):
            base = prog[idx].get_value()
            speed_i = 0.09 + 0.02 * (idx % 3)
            def _bind(tr, base=base, d=d, sp=speed_i):
                tr.add_updater(lambda m: m.set_value((base + d * sp * walk_t.get_value()) % 1.0))
            _bind(prog[idx])

        self.play(walk_t.animate.set_value(2.6), run_time=3.6, rate_func=linear)

        # Ring one motor on the rightmost segment and dim the plate to 50%
        target_motor = motors[-1]
        ring = Circle(radius=0.52, color=CREAM, stroke_width=3.6)
        ring.add_updater(lambda r: r.move_to(target_motor.get_center()))
        self.play(
            Create(ring, run_time=0.45),
            plate.animate.set_opacity(0.50),
            walk_t.animate.set_value(3.4),
            run_time=0.9,
            rate_func=linear,
        )

        # Question chips in the empty right third
        self.at("which way")
        q1 = boxed_label("which way?", color=CREAM, size=30, pad=0.22, fill_opacity=0.14)
        q1.move_to([4.15, 0.72, 0])
        self.play(FadeIn(q1, shift=LEFT * 0.2), walk_t.animate.set_value(4.5), run_time=1.0, rate_func=linear)

        self.at("how fast")
        q2 = boxed_label("how fast?", color=CREAM, size=30, pad=0.22, fill_opacity=0.14)
        q2.move_to([4.15, -0.58, 0])
        self.play(FadeIn(q2, shift=LEFT * 0.2), walk_t.animate.set_value(5.6), run_time=1.0, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "In Vitro Motility: The Gliding Assay"


class S02G7Name(SpokenScene):
    def construct(self):
        plate = _plate("plate_scope.png")
        self.add(plate, level_badge(0))

        self.at("in vitro motility assay")
        name_lbl = fit_text("in vitro motility assay", max_w=4.8, size=34, color=CREAM, weight=BOLD)
        name_lbl.move_to([4.20, 0.95, 0])
        self.play(Write(name_lbl), run_time=0.9)

        self.at("gliding assay")
        alt_lbl = T("gliding assay", size=30, color=TRACK, weight=BOLD).next_to(name_lbl, DOWN, buff=0.30)
        self.play(FadeIn(alt_lbl, shift=UP * 0.12), run_time=0.55)

        self.at("outside the cell")
        # Shrunken cell thumbnail at top of right third (below top-right Hex mark zone)
        cell_thumb = VGroup(
            RoundedRectangle(corner_radius=0.16, width=2.0, height=1.15, stroke_color=TRACK, stroke_width=2.0,
                             fill_color="#0D1921", fill_opacity=0.92),
            Line([-0.7, -0.25, 0], [0.7, 0.2, 0], color=TRACK, stroke_width=2.5),
            Line([-0.6, 0.3, 0], [0.6, -0.25, 0], color=TRACK, stroke_width=2.0, stroke_opacity=0.5),
        ).move_to([4.15, 2.15, 0])
        # Copy of ringed motor + track lifts from thumbnail and arcs onto the glowing microscope slide
        tiny_track = Line(LEFT * 0.42, RIGHT * 0.42, color=TRACK, stroke_width=4.0)
        tiny_motor = make_motor(scale=0.36).move_to(ORIGIN + DOWN * 0.12)
        tiny_ring = Circle(radius=0.44, color=CREAM, stroke_width=2.4)
        carry = VGroup(tiny_track, tiny_motor, tiny_ring).move_to(cell_thumb.get_center())

        def_tag = T("in vitro = outside the cell", size=26, color=CREAM).next_to(alt_lbl, DOWN, buff=0.48)
        self.play(FadeIn(cell_thumb), FadeIn(carry), run_time=0.45)
        self.play(
            carry.animate(path_arc=-0.7).move_to(SCOPE_SLIDE_CENTER).scale(0.85),
            FadeIn(def_tag, shift=UP * 0.1),
            run_time=1.1,
            rate_func=smooth,
        )

        self.at("here on glass")
        slide_glow = RoundedRectangle(corner_radius=0.08, width=2.35, height=0.42,
                                      stroke_color=CREAM, stroke_width=3.0,
                                      fill_color=TRACK, fill_opacity=0.28).move_to(SCOPE_SLIDE_CENTER)
        self.play(FadeIn(slide_glow, run_time=0.3))
        self.play(FadeOut(slide_glow, run_time=0.6))
        self.finish()


class S03G7Car(SpokenScene):
    def construct(self):
        plate = _plate("plate_toycar.png")
        self.add(plate, level_badge(0))

        self.at("flipped over")
        # Dashed ORANGE arrow pointing RIGHT above car's nose toward the empty right third
        drive_arr = DashedLine([1.05, 0.25, 0], [2.65, 0.25, 0], color=MOTOR, stroke_width=5.0, dash_length=0.18)
        drive_tip = Triangle(fill_color=MOTOR, fill_opacity=1.0, stroke_width=0).scale(0.18).rotate(-PI / 2)
        drive_tip.move_to(drive_arr.get_end())
        drive_lbl = T("would drive this way", size=26, color=CREAM).next_to(drive_arr, RIGHT, buff=0.20)
        self.play(Create(drive_arr), FadeIn(drive_tip), FadeIn(drive_lbl, shift=RIGHT * 0.1), run_time=0.8)

        self.at("lay a ruler")
        # Plain flat TEAL ruler bar with evenly spaced tick marks (no numbers)
        ruler_bar = Rectangle(width=5.6, height=0.34, fill_color=TRACK, fill_opacity=0.90,
                              stroke_color=TRACK, stroke_width=2.5)
        ticks = VGroup(*[
            Line([x, 0.0, 0], [x, 0.16, 0], color=BG, stroke_width=2.6)
            for x in np.linspace(-2.55, 2.55, 15)
        ])
        ruler = VGroup(ruler_bar, ticks.move_to(ruler_bar.get_top() + DOWN * 0.08))
        ruler.move_to([-2.1, 2.85, 0])
        self.play(ruler.animate.move_to([-2.1, CAR_WHEEL_Y + 0.18, 0]), run_time=0.75, rate_func=smooth)

        self.at("spinning wheels")
        # Curved ORANGE spin arrows pushing wheel TOPS LEFT (CCW rotation)
        spin_l = CurvedArrow(
            [CAR_LEFT_WHEEL_X + 0.58, CAR_WHEEL_Y - 0.55, 0],
            [CAR_LEFT_WHEEL_X - 0.52, CAR_WHEEL_Y - 0.30, 0],
            angle=1.35, color=MOTOR, stroke_width=4.8,
        )
        spin_r = CurvedArrow(
            [CAR_RIGHT_WHEEL_X + 0.58, CAR_WHEEL_Y - 0.55, 0],
            [CAR_RIGHT_WHEEL_X - 0.52, CAR_WHEEL_Y - 0.30, 0],
            angle=1.35, color=MOTOR, stroke_width=4.8,
        )
        self.play(Create(spin_l), Create(spin_r), run_time=0.6)

        self.at("car stays put")
        pin = VGroup(
            Circle(radius=0.22, fill_color=BG, fill_opacity=0.85, stroke_color=CREAM, stroke_width=3.2),
            Dot(radius=0.09, color=CREAM),
        ).move_to([-2.6, -0.55, 0])
        pin.layout_ok = True
        self.play(FadeIn(pin, scale=0.6), run_time=0.4)

        self.at("slides backward")
        # Solid TEAL arrow pointing LEFT above ruler, opposite orange dashed arrow
        push_arr = Arrow([-0.6, CAR_WHEEL_Y + 0.85, 0], [-4.2, CAR_WHEEL_Y + 0.85, 0],
                         color=TRACK, stroke_width=6.0, buff=0, max_tip_length_to_length_ratio=0.14)
        self.play(
            ruler.animate.shift(LEFT * 1.95),
            GrowArrow(push_arr),
            run_time=1.3,
            rate_func=linear,
        )
        self.finish()


class S04HsParts(SpokenScene):
    def construct(self):
        plate = _plate("plate_glass.png")
        badge = level_badge(0)
        self.add(plate, badge)

        # Hop Grade 7 -> High school on first spoken words
        self.at("scientists purify two")
        hop_badge(self, badge, 1, run_time=0.6)

        # Two parts floating in upper water: one teal microtubule, two identical orange motors
        # Flip both motors so their round heads face downward toward the microtubule top surface
        tube = make_tube(length=7.8, height=0.44, glow=False).move_to([0.4, -0.15, 0])
        m_plus = make_motor(scale=0.85).flip(RIGHT).move_to([-0.1, 1.15, 0])
        m_minus = make_motor(scale=0.85).flip(RIGHT).move_to([0.9, 1.15, 0])
        self.play(FadeIn(tube, shift=UP * 0.2), FadeIn(m_plus), FadeIn(m_minus), run_time=0.85)
        # Gently separate purified parts into place so the purification beat reads continuously
        self.play(
            tube.animate.move_to([0.4, 0.05, 0]),
            m_plus.animate.move_to([-0.8, 1.35, 0]),
            m_minus.animate.move_to([1.6, 1.35, 0]),
            run_time=2.6,
            rate_func=smooth,
        )

        self.at("microtubules")
        mt_lbl = T("microtubule", size=30, color=CREAM, weight=BOLD).next_to(tube, DOWN, buff=0.35)
        self.play(Write(mt_lbl), run_time=0.55)

        self.at("plus and a minus end")
        minus_lbl = T("−", size=38, color=CREAM, weight=BOLD).next_to(tube, LEFT, buff=0.25)
        plus_lbl = T("+", size=38, color=CREAM, weight=BOLD).next_to(tube, RIGHT, buff=0.25)
        self.play(FadeIn(minus_lbl), FadeIn(plus_lbl), run_time=0.45)

        self.at("each kind of motor")
        # Both identical motors land heads-down on top of the tube, well separated so they never collide
        two_lbl = T("two kinds of motor", size=28, color=CREAM).move_to([0.4, 2.25, 0])
        head_bot_y = min(m_plus.foot_l.get_bottom()[1], m_plus.foot_r.get_bottom()[1])
        land_dy = (tube.get_top()[1] - 0.01) - head_bot_y
        self.play(
            m_plus.animate.shift(np.array([-2.2 - m_plus.get_center()[0], land_dy, 0])),
            m_minus.animate.shift(np.array([3.0 - m_minus.get_center()[0], land_dy, 0])),
            FadeIn(two_lbl),
            run_time=0.65,
        )

        # Arrows showing their opposite directions (aligned over each motor's separate path)
        arr_plus = Arrow([-2.4, 1.38, 0], [-0.65, 1.38, 0], color=MOTOR, stroke_width=4.5, buff=0)
        lbl_plus = T("→ +", size=28, color=MOTOR, weight=BOLD).next_to(arr_plus, UP, buff=0.1)
        arr_minus = Arrow([3.2, 1.38, 0], [1.45, 1.38, 0], color=MOTOR, stroke_width=4.5, buff=0)
        lbl_minus = T("← −", size=28, color=MOTOR, weight=BOLD).next_to(arr_minus, UP, buff=0.1)
        self.play(GrowArrow(arr_plus), FadeIn(lbl_plus), GrowArrow(arr_minus), FadeIn(lbl_minus), run_time=0.5)

        # 3 schematic steps each, burning a GOLD ATP dot per step (ending ~2.5 units apart)
        self.at("burning")
        for step in range(3):
            atp_l = make_atp_dot(scale=0.65).move_to(m_plus.foot_r.get_center() + np.array([0.34, 0.24, 0]))
            atp_r = make_atp_dot(scale=0.65).move_to(m_minus.foot_l.get_center() + np.array([-0.34, 0.24, 0]))
            self.play(FadeIn(atp_l, scale=0.7), FadeIn(atp_r, scale=0.7), run_time=0.16)
            self.play(
                m_plus.animate.shift(RIGHT * 0.45),
                m_minus.animate.shift(LEFT * 0.45),
                FadeOut(atp_l, shift=DOWN * 0.20 + LEFT * 0.15),
                FadeOut(atp_r, shift=DOWN * 0.20 + RIGHT * 0.15),
                run_time=0.32,
            )
        self.finish()


class S05HsGlide(SpokenScene):
    def construct(self):
        plate = _plate("plate_glass.png")
        badge = level_badge(1)
        self.add(plate, badge)

        self.at("stick the motor's tails")
        xs = np.linspace(-4.2, 4.2, 5)
        motors = VGroup()
        for x in xs:
            m = make_motor(scale=1.15, pinned=True)
            m.move_to([x, GLASS_TOP_Y + m.height / 2 - 0.08, 0])
            # Re-align pin right onto GLASS_TOP_Y
            m.shift(UP * (GLASS_TOP_Y - m.pin.get_center()[1]))
            motors.add(m)
        self.play(
            LaggedStart(*[FadeIn(m, shift=DOWN * 0.8) for m in motors], lag_ratio=0.12),
            run_time=1.0,
        )

        self.at("like the flipped car")
        inset = mini_flipped_car(scale=0.62)
        inset.move_to([3.35, 1.95, 0])
        self.play(FadeIn(inset, scale=0.85), run_time=0.55)

        self.at("add tracks and")
        # SPOILER GUARD: long endless tube extending well beyond both frame edges; NO +/- labels, NO end markings
        tube_y = motors[0].foot_l.get_center()[1] + 0.22
        tube = make_tube(length=28.0, height=0.46, glow=False).move_to([2.0, tube_y, 0])
        atp_dots = VGroup(*[
            make_atp_dot(scale=0.55).move_to([x, tube_y + 0.65 + 0.28 * (i % 2), 0])
            for i, x in enumerate(np.linspace(-3.5, 3.8, 7))
        ])
        self.play(
            tube.animate.move_to([0.0, tube_y, 0]),
            FadeIn(atp_dots, shift=DOWN * 0.25),
            run_time=0.85,
        )

        self.at("grabs a track and steps")
        # Continuous staggered stepping cycles:
        # Free foot lifts downward away from the tube on its rightward recovery stroke,
        # binds (zero lift), and carries its binding site left at the tube's exact leftward speed.
        phase = ValueTracker(0.0)
        v_tube = 0.55
        cycle_len = 1.15   # phase units per full step cycle
        duty = 0.60        # bound fraction of cycle (> 0.5 so heads always hold the tube)
        stroke = v_tube * duty * cycle_len  # exact leftward travel during bound phase
        max_lift = 0.16

        def _grip_offset(u):
            u = u % 1.0
            if u < duty:
                # Bound power stroke: zero lift, moves left at exact v_tube
                frac = u / duty
                return stroke * (0.5 - frac), 0.0
            # Recovery stroke: lifts downward away from tube and sweeps right
            r = (u - duty) / (1.0 - duty)
            return stroke * (-0.5 + 0.5 * (1.0 - np.cos(PI * r))), max_lift * np.sin(PI * r)

        for i, m in enumerate(motors):
            off = i * (cycle_len / len(motors))
            base_fl = m.foot_l.get_center().copy()
            base_fr = m.foot_r.get_center().copy()
            top_stalk = m.leg_l.get_start().copy()

            def _make_step_updater(mob, off, bfl, bfr, ts):
                def _upd(_m, _dt=None):
                    p = phase.get_value() + off
                    u_l = (p / cycle_len) % 1.0
                    u_r = u_l + 0.5
                    sl, lift_l = _grip_offset(u_l)
                    sr, lift_r = _grip_offset(u_r)
                    pl = bfl + np.array([sl, -lift_l, 0])
                    pr = bfr + np.array([sr, -lift_r, 0])
                    mob.foot_l.move_to(pl)
                    mob.foot_r.move_to(pr)
                    mob.leg_l.put_start_and_end_on(ts, pl)
                    mob.leg_r.put_start_and_end_on(ts, pr)
                return _upd

            upd = _make_step_updater(m, off, base_fl, base_fr, top_stalk)
            upd(m)
            m.add_updater(upd)

        # ATP dots gently settle/fade and track glides steadily LEFT
        tube_x0 = tube.get_center()[0]
        tube.add_updater(lambda t: t.move_to([tube_x0 - v_tube * phase.get_value(), tube_y, 0]))
        self.play(
            phase.animate.set_value(2.0),
            FadeOut(atp_dots, run_time=1.0),
            run_time=1.8,
            rate_func=linear,
        )

        self.at("pushes the track along")
        self.play(phase.animate.set_value(6.2), run_time=3.2, rate_func=linear)
        self.finish()


class S06HsMark(SpokenScene):
    def construct(self):
        plate = _plate("plate_scope.png")
        badge = level_badge(1)
        self.add(plate, badge)

        self.at("a glowing dye")
        plain_tube = make_tube(length=4.1, height=0.46, glow=True).move_to([3.70, 0.35, 0])
        self.play(FadeIn(plain_tube, scale=0.92), run_time=0.75)

        self.at("film the tracks")
        # Camera shutter icon blinks once near the microscope slide
        shutter = VGroup(
            Circle(radius=0.38, stroke_color=CREAM, stroke_width=3.2, fill_color=BG, fill_opacity=0.6),
            Circle(radius=0.16, stroke_color=CREAM, stroke_width=2.6, fill_color=CREAM, fill_opacity=0.25),
        ).move_to(SCOPE_SLIDE_CENTER + UP * 1.15)
        self.play(FadeIn(shutter, run_time=0.18))
        self.play(FadeOut(shutter, run_time=0.35))

        self.at("both ends look alike")
        q_left = T("?", size=38, color=CREAM, weight=BOLD).next_to(plain_tube, LEFT, buff=0.22)
        q_right = T("?", size=38, color=CREAM, weight=BOLD).next_to(plain_tube, RIGHT, buff=0.22)
        self.play(FadeIn(q_left), FadeIn(q_right), run_time=0.45)

        self.at("minus end is made extra bright")
        # Swap (crossfade) to a pre-made glowing microtubule whose left fifth is bright WHITE
        marked_tube = make_tube(length=4.1, height=0.46, bright_left=True, glow=True).move_to([3.70, 0.35, 0])
        minus_lbl = T("−", size=40, color=CREAM, weight=BOLD).next_to(marked_tube, LEFT, buff=0.22)
        plus_lbl = T("+", size=40, color=CREAM, weight=BOLD).next_to(marked_tube, RIGHT, buff=0.22)
        bright_tag = T("bright minus end", size=28, color=MARK_END, weight=BOLD).next_to(marked_tube, DOWN, buff=0.38)
        self.play(
            FadeOut(plain_tube, run_time=0.45),
            FadeIn(marked_tube, run_time=0.55),
            swap(q_left, minus_lbl, run_time=0.55),
            swap(q_right, plus_lbl, run_time=0.55),
            FadeIn(bright_tag, shift=UP * 0.12),
        )
        self.finish()


class S07HsUses(SpokenScene):
    def construct(self):
        plate = _plate("plate_scope.png").set_opacity(0.60)
        badge = level_badge(1)
        self.add(plate, badge)

        # 3 compact code-drawn objects stacked top-to-bottom in empty right third
        self.at("pharmacologists")
        vial = VGroup(
            RoundedRectangle(corner_radius=0.06, width=0.36, height=0.64, stroke_color=CREAM, stroke_width=2.5,
                             fill_color=MOTOR, fill_opacity=0.35),
            Rectangle(width=0.28, height=0.14, fill_color=CREAM, fill_opacity=0.9, stroke_width=0).shift(UP * 0.38),
        )
        mini_slide = Rectangle(width=0.85, height=0.20, stroke_color=TRACK, stroke_width=2.2,
                               fill_color=TRACK, fill_opacity=0.30).next_to(vial, RIGHT, buff=0.16)
        icon1 = VGroup(vial, mini_slide).move_to([2.45, 1.50, 0])
        lbl1 = T("pharmacologist", size=30, color=CREAM, weight=BOLD).move_to([3.35, 1.50, 0], aligned_edge=LEFT)
        self.play(FadeIn(icon1, shift=LEFT * 0.18), FadeIn(lbl1, shift=LEFT * 0.12), run_time=0.55)

        self.at("neurobiologists")
        axon_top = Line([-0.68, 0.26, 0], [0.68, 0.26, 0], color=CREAM, stroke_width=2.8)
        axon_bot = Line([-0.68, -0.22, 0], [0.68, -0.22, 0], color=CREAM, stroke_width=2.8)
        axon_mt = Line([-0.58, -0.08, 0], [0.58, -0.08, 0], color=TRACK, stroke_width=4.0)
        axon_m = make_motor(scale=0.28).flip(RIGHT)
        axon_m.shift(UP * ((axon_mt.get_center()[1] + 0.015) - axon_m.foot_l.get_bottom()[1]))
        icon2 = VGroup(axon_top, axon_bot, axon_mt, axon_m).move_to([2.45, -0.05, 0])
        lbl2 = T("neurobiologist", size=30, color=CREAM, weight=BOLD).move_to([3.35, -0.05, 0], aligned_edge=LEFT)
        self.play(FadeIn(icon2, shift=LEFT * 0.18), FadeIn(lbl2, shift=LEFT * 0.12), run_time=0.55)
        self.play(axon_m.animate.shift(RIGHT * 0.28), run_time=0.65, rate_func=linear)

        self.at("cell biologists")
        bin_p = VGroup(
            Rectangle(width=0.56, height=0.46, stroke_color=CREAM, stroke_width=2.4, fill_color="#0F1720", fill_opacity=0.8),
            T("+", size=26, color=CREAM, weight=BOLD),
        )
        bin_m = VGroup(
            Rectangle(width=0.56, height=0.46, stroke_color=CREAM, stroke_width=2.4, fill_color="#0F1720", fill_opacity=0.8),
            T("−", size=26, color=CREAM, weight=BOLD),
        ).next_to(bin_p, RIGHT, buff=0.14)
        drop_m = make_motor(scale=0.28).move_to(bin_p.get_top() + UP * 0.34)
        icon3 = VGroup(bin_p, bin_m, drop_m).move_to([2.45, -1.65, 0])
        lbl3 = T("cell biologist", size=30, color=CREAM, weight=BOLD).move_to([3.35, -1.65, 0], aligned_edge=LEFT)
        self.play(FadeIn(icon3, shift=LEFT * 0.18), FadeIn(lbl3, shift=LEFT * 0.12), run_time=0.55)
        self.play(drop_m.animate.shift(DOWN * 0.24), run_time=0.45)
        self.finish()


class S08ColKymo(SpokenScene):
    def construct(self):
        plate = _plate("plate_monitor.png")
        badge = level_badge(1)
        self.add(plate, badge)

        self.at("record one gliding")
        hop_badge(self, badge, 2, run_time=0.6)

        # Monitor movie: main track gliding LEFT (bright WHITE minus end first),
        # driven from the exact same normalized coordinates as the kymograph panel
        # plus 2 dim tracks outside the dashed strip box
        strip_w = 6.35
        strip_cx = -3.12
        strip_x0 = strip_cx - strip_w / 2
        pos_max = 20.0
        start_um = 14.0
        speed_um = 0.5
        track_len_um = 4.0
        main_len = (track_len_um / pos_max) * strip_w

        t_val = ValueTracker(-2.0)
        main_y = 0.55
        main_t = make_tube(length=main_len, height=0.24, bright_left=True, glow=True)

        def _place_main(m):
            x_left_um = start_um - speed_um * t_val.get_value()
            mon_cx = strip_x0 + ((x_left_um + track_len_um / 2) / pos_max) * strip_w
            m.move_to([mon_cx, main_y, 0])

        main_t.add_updater(_place_main)
        _place_main(main_t)

        dim1 = make_tube(length=1.35, height=0.18, bright_right=True).set_opacity(0.32)
        dim1.rotate(0.28)
        dim1.add_updater(lambda m: m.move_to([-4.6 + 0.08 * (t_val.get_value() + 2.0), 1.65 + 0.02 * (t_val.get_value() + 2.0), 0]))

        dim2 = make_tube(length=1.35, height=0.18, bright_left=True).set_opacity(0.32)
        dim2.rotate(-0.22)
        dim2.add_updater(lambda m: m.move_to([-2.4 - 0.07 * (t_val.get_value() + 2.0), -0.78 - 0.02 * (t_val.get_value() + 2.0), 0]))

        self.play(FadeIn(main_t), FadeIn(dim1), FadeIn(dim2), run_time=0.55)
        self.play(t_val.animate.set_value(-1.0), run_time=1.8, rate_func=linear)

        self.at("cut the same thin strip")
        strip_rect = Rectangle(width=strip_w, height=0.52, stroke_width=2.6, stroke_color=CREAM, fill_opacity=0.0)
        strip_rect.move_to([strip_cx, main_y, 0])
        strip = DashedVMobject(strip_rect, num_dashes=36)
        self.play(Create(strip), t_val.animate.set_value(0.0), run_time=2.2, rate_func=linear)

        self.at("stack the strips downward")
        kymo = make_kymograph_panel(x0=1.45, x1=6.15, y_top=1.70, y_bot=-1.50,
                                    speed=speed_um, duration=20.0, start_um=start_um, track_len_um=track_len_um)
        self.play(FadeIn(kymo["frame"]), run_time=0.3)
        for i, t_i in enumerate(kymo["row_times"]):
            if i == 0:
                self.play(FadeIn(kymo["rows"][i], shift=DOWN * 0.08), run_time=0.32, rate_func=linear)
            else:
                self.play(
                    t_val.animate.set_value(t_i),
                    FadeIn(kymo["rows"][i], shift=DOWN * 0.08),
                    run_time=0.32,
                    rate_func=linear,
                )

        self.at("kymograph")
        self.play(
            FadeOut(kymo["rows"], run_time=0.35),
            FadeIn(kymo["band"], run_time=0.45),
            FadeIn(kymo["white_edge"], run_time=0.45),
            FadeIn(kymo["title"], shift=DOWN * 0.1),
            FadeIn(kymo["schematic"]),
            run_time=0.65,
        )

        self.at("position across")
        self.play(GrowArrow(kymo["pos_arrow"]), FadeIn(kymo["pos_lbl"]), run_time=0.45)

        self.at("time going down")
        self.play(
            GrowArrow(kymo["time_arrow"]),
            FadeIn(kymo["time_lbl"]),
            run_time=0.75,
        )
        self.finish()


class S09ColSpeed(SpokenScene):
    def construct(self):
        plate = _plate("plate_monitor.png")
        badge = level_badge(2)
        self.add(plate, badge)

        # Carry monitor track & strip box in the exact same normalized coordinates as s08_col_kymo
        strip_w = 6.35
        strip_cx = -3.12
        strip_x0 = strip_cx - strip_w / 2
        pos_max = 20.0
        start_um = 14.0
        speed_um = 0.5
        track_len_um = 4.0
        main_len = (track_len_um / pos_max) * strip_w

        t_val = ValueTracker(0.0)
        main_y = 0.55
        main_t = make_tube(length=main_len, height=0.24, bright_left=True, glow=True)

        def _place_main(m):
            x_left_um = start_um - speed_um * (t_val.get_value() % 20.0)
            mon_cx = strip_x0 + ((x_left_um + track_len_um / 2) / pos_max) * strip_w
            m.move_to([mon_cx, main_y, 0])

        main_t.add_updater(_place_main)
        _place_main(main_t)
        strip = DashedVMobject(
            Rectangle(width=strip_w, height=0.52, stroke_width=2.4, stroke_color=CREAM, fill_opacity=0.0).move_to([strip_cx, main_y, 0]),
            num_dashes=36,
        )
        kymo = make_kymograph_panel(x0=1.45, x1=6.15, y_top=1.75, y_bot=-1.25,
                                    speed=speed_um, duration=20.0, start_um=start_um, track_len_um=track_len_um)
        self.add(main_t, strip, kymo["frame"], kymo["band"], kymo["white_edge"],
                 kymo["pos_arrow"], kymo["pos_lbl"], kymo["time_arrow"], kymo["time_lbl"],
                 kymo["title"], kymo["schematic"])

        self.at("standing still")
        # Thin GREY vertical reference band beside the slanted band
        still_x = kymo["to_xy"](17.5, 0)[0]
        still_band = Rectangle(width=0.32, height=kymo["y_top"] - kymo["y_bot"] - 0.10,
                               fill_color=GREY, fill_opacity=0.55, stroke_color=GREY, stroke_width=1.4)
        still_band.move_to([still_x, (kymo["y_top"] + kymo["y_bot"]) / 2, 0])
        still_lbl = T("still", size=24, color=GREY, weight=BOLD).move_to([still_x - 0.72, -0.58, 0])
        self.play(FadeIn(still_band), FadeIn(still_lbl), t_val.animate.set_value(2.5), run_time=1.0, rate_func=linear)

        self.at("a gliding one slants")
        gliding_lbl = T("gliding", size=24, color=TRACK, weight=BOLD).move_to([2.35, 0.85, 0])
        self.play(
            kymo["band"].animate.set_fill(opacity=1.0),
            FadeIn(gliding_lbl),
            t_val.animate.set_value(5.0),
            run_time=1.1,
            rate_func=linear,
        )
        self.play(FadeOut(still_band), FadeOut(still_lbl), FadeOut(gliding_lbl),
                  t_val.animate.set_value(7.2), run_time=0.8, rate_func=linear)

        # Right triangle brackets above-left of the WHITE edge (clean dark area, high contrast)
        p_top = kymo["to_xy"](14.0, 0.0)
        p_bot = kymo["to_xy"](4.0, 20.0)
        p_corner = np.array([p_bot[0], p_top[1], 0.0])

        self.at("10 micrometers")
        h_line = Line(p_top + DOWN * 0.10, p_corner + DOWN * 0.10, color=CREAM, stroke_width=3.6)
        h_lbl = T("10 µm", size=26, color=CREAM, weight=BOLD).next_to(h_line, DOWN, buff=0.14)
        self.play(Create(h_line), FadeIn(h_lbl), t_val.animate.set_value(10.0), run_time=0.9, rate_func=linear)

        self.at("20 seconds")
        v_line = Line(p_bot + LEFT * 0.08, p_corner + LEFT * 0.08, color=CREAM, stroke_width=3.6)
        v_lbl = T("20 s", size=26, color=CREAM, weight=BOLD).next_to(v_line, RIGHT, buff=0.14).shift(UP * 0.35)
        self.play(Create(v_line), FadeIn(v_lbl), t_val.animate.set_value(12.2), run_time=0.9, rate_func=linear)

        self.at("its speed")
        eq1 = M("speed =", size=28, color=CREAM).move_to([2.05, -2.08, 0], aligned_edge=LEFT)
        self.play(FadeIn(eq1), t_val.animate.set_value(14.0), run_time=0.5, rate_func=linear)

        self.at("10 divided by 20")
        eq2 = M("10 µm ÷ 20 s", size=28, color=CREAM).next_to(eq1, RIGHT, buff=0.16)
        self.play(FadeIn(eq2), t_val.animate.set_value(16.8), run_time=0.8, rate_func=linear)

        self.at("half a micrometer")
        eq3 = M("= 0.5 µm/s", size=30, color=GOLD, weight=BOLD).move_to([2.05, -2.62, 0], aligned_edge=LEFT)
        self.play(FadeIn(eq3, shift=UP * 0.08), t_val.animate.set_value(19.8), run_time=0.9, rate_func=linear)
        self.finish()


def _predict_scene_content():
    """Shared frozen state for s10_col_predict and s11_pause."""
    plate = _plate("plate_monitor.png")
    badge = level_badge(2)
    main_y = 0.55
    main_t = make_tube(length=2.15, height=0.28, bright_left=True, glow=True).move_to([-2.95, main_y, 0])
    m_lbl = T("−", size=34, color=CREAM, weight=BOLD).next_to(main_t, LEFT, buff=0.18)
    p_lbl = T("+", size=34, color=CREAM, weight=BOLD).next_to(main_t, RIGHT, buff=0.18)
    move_arr = Arrow(main_t.get_left() + LEFT * 0.58, main_t.get_left() + LEFT * 1.65,
                     color=TRACK, stroke_width=5.0, buff=0, max_tip_length_to_length_ratio=0.28)
    move_arr.shift(UP * 0.0)
    # Put arrow cleanly ahead of '-' label
    move_arr.move_to([m_lbl.get_left()[0] - 0.68, main_y, 0])

    kymo = make_kymograph_panel(x0=1.55, x1=6.10, y_top=0.62, y_bot=-2.02)
    lead_lbl = T("− leads", size=24, color=CREAM, weight=BOLD).move_to(kymo["to_xy"](7.2, 10.5) + LEFT * 0.72)

    car_clue = mini_flipped_car(scale=0.56)
    car_clue.move_to([3.55, 2.86, 0])

    q_chip = fit_text("Which end do the motors walk toward?", max_w=7.8, size=30, color=GOLD, weight=BOLD)
    q_chip.move_to([0.0, -3.05, 0])
    return plate, badge, main_t, m_lbl, p_lbl, move_arr, kymo, lead_lbl, car_clue, q_chip


class S10ColPredict(SpokenScene):
    def construct(self):
        plate, badge, main_t, m_lbl, p_lbl, move_arr, kymo, lead_lbl, car_clue, q_chip = _predict_scene_content()
        self.add(plate, badge, main_t, m_lbl, p_lbl, kymo["frame"], kymo["band"], kymo["white_edge"],
                 kymo["pos_arrow"], kymo["pos_lbl"], kymo["time_arrow"], kymo["time_lbl"],
                 kymo["title"], kymo["schematic"], lead_lbl, car_clue)

        self.at("moving left")
        self.play(GrowArrow(move_arr), run_time=0.55)

        self.at("which end")
        self.play(FadeIn(q_chip, shift=UP * 0.12), run_time=0.55)
        self.finish()


class S11Pause(PredictPause):
    QUESTION = ""
    OPTIONS = ()
    RING_AT = (5.8, -3.05, 0)
    SECONDS = 4.5

    def backdrop(self):
        return VGroup(*[
            m if isinstance(m, Mobject) else VGroup(*[v for v in m.values() if isinstance(v, Mobject)])
            for m in _predict_scene_content()
        ])

    def construct(self):
        plate, badge, main_t, m_lbl, p_lbl, move_arr, kymo, lead_lbl, car_clue, q_chip = _predict_scene_content()
        self.add(plate, badge, main_t, m_lbl, p_lbl, move_arr, kymo["frame"], kymo["band"], kymo["white_edge"],
                 kymo["pos_arrow"], kymo["pos_lbl"], kymo["time_arrow"], kymo["time_lbl"],
                 kymo["title"], kymo["schematic"], lead_lbl, car_clue, q_chip)
        ring, run = countdown(self.SECONDS, center=self.RING_AT)
        self.add(ring)
        self.play(run)
        self.finish()


class S12ColAnswer(SpokenScene):
    def construct(self):
        plate = _plate("plate_glass.png")
        badge = level_badge(2)
        self.add(plate, badge)

        xs = np.linspace(-3.4, 3.4, 4)
        motors = VGroup()
        for x in xs:
            m = make_motor(scale=1.18, pinned=True)
            m.move_to([x, GLASS_TOP_Y + m.height / 2 - 0.08, 0])
            m.shift(UP * (GLASS_TOP_Y - m.pin.get_center()[1]))
            motors.add(m)

        tube_y = motors[0].foot_l.get_center()[1] + 0.24
        tube = make_tube(length=7.8, height=0.46, bright_left=True, glow=False).move_to([0.6, tube_y, 0])
        minus_lbl = T("−", size=38, color=CREAM, weight=BOLD)
        minus_lbl.add_updater(lambda t: t.next_to(tube, LEFT, buff=0.18))
        plus_lbl = T("+", size=38, color=CREAM, weight=BOLD)
        plus_lbl.add_updater(lambda t: t.next_to(tube, RIGHT, buff=0.18))

        spin_p = ValueTracker(0.0)
        ruler_s = ValueTracker(0.0)
        car_inset = mini_flipped_car(scale=0.62, spin_phase=spin_p, ruler_shift=None)
        car_inset.move_to([3.35, 1.95, 0])
        ruler_base = car_inset.ruler.get_center().copy()
        car_inset.ruler.add_updater(lambda m: m.move_to([ruler_base[0] + ruler_s.get_value(), ruler_base[1], 0]))

        self.add(motors, tube, minus_lbl, plus_lbl, car_inset)

        self.at("the plus end")
        ans = boxed_label("+ end", color=CREAM, size=34, pad=0.26, fill_opacity=0.18)
        ans.move_to([0.0, 2.35, 0])
        self.play(FadeIn(ans, scale=0.85), plus_lbl.animate.set_color(GOLD), run_time=0.55)
        # Brief lift-and-reach right preview for each motor's free right foot
        reach_r = ValueTracker(0.0)
        r_homes = [m.foot_r.get_center().copy() for m in motors]
        r_tops = [m.leg_r.get_start().copy() for m in motors]
        reach_upds = []
        for m, br, ts in zip(motors, r_homes, r_tops):
            def _ru(_mob, br=br, ts=ts, mob=m):
                a = reach_r.get_value()
                pos = br + np.array([0.16 * a, -0.14 * np.sin(PI * a), 0.0])
                mob.foot_r.move_to(pos)
                mob.leg_r.put_start_and_end_on(ts, pos)
            m.add_updater(_ru)
            reach_upds.append((m, _ru))
        self.play(reach_r.animate.set_value(1.0), run_time=1.8, rate_func=smooth)
        for m, _ru in reach_upds:
            m.remove_updater(_ru)

        self.at("steps toward plus")
        step_arr = Arrow([-1.3, tube.get_bottom()[1] - 0.26, 0], [0.5, tube.get_bottom()[1] - 0.26, 0],
                         color=MOTOR, stroke_width=4.8, buff=0)
        step_lbl = T("→ +", size=28, color=MOTOR, weight=BOLD).next_to(step_arr, DOWN, buff=0.06)
        self.play(GrowArrow(step_arr), FadeIn(step_lbl), run_time=0.55)

        self.at("tail is stuck")
        self.play(
            *[m.pin.animate.scale(1.35) for m in motors],
            run_time=0.28,
            rate_func=there_and_back,
        )

        self.at("pushes the track backward")
        # Staggered release-and-rebind cycles: each free foot lifts downward to reach right,
        # binds (zero lift), and carries its binding site left at the tube's exact leftward speed.
        glide_arr = Arrow([1.4, tube_y + 0.55, 0], [-1.2, tube_y + 0.55, 0],
                          color=TRACK, stroke_width=5.5, buff=0)
        phase = ValueTracker(0.0)
        v_tube = 0.42
        cycle_len = 1.40
        duty = 0.60
        stroke = v_tube * duty * cycle_len
        max_lift = 0.16

        def _grip_offset(u):
            u = u % 1.0
            if u < duty:
                frac = u / duty
                return stroke * (0.5 - frac), 0.0
            r = (u - duty) / (1.0 - duty)
            return stroke * (-0.5 + 0.5 * (1.0 - np.cos(PI * r))), max_lift * np.sin(PI * r)

        tube_x0 = tube.get_center()[0]
        tube.add_updater(lambda t: t.move_to([tube_x0 - v_tube * phase.get_value(), tube_y, 0]))
        for i, m in enumerate(motors):
            off = i * (cycle_len / len(motors))
            bfl = m.foot_l.get_center().copy()
            bfr = np.array([m.leg_r.get_start()[0] + 0.18 * 1.18, bfl[1], 0.0])
            ts = m.leg_l.get_start().copy()
            def _make_upd(mob, off, bfl, bfr, ts):
                def _u(_m, _dt=None):
                    p = phase.get_value() + off
                    u_l = (p / cycle_len) % 1.0
                    u_r = u_l + 0.5
                    sl, lift_l = _grip_offset(u_l)
                    sr, lift_r = _grip_offset(u_r)
                    pl = bfl + np.array([sl, -lift_l, 0])
                    pr = bfr + np.array([sr, -lift_r, 0])
                    mob.foot_l.move_to(pl)
                    mob.foot_r.move_to(pr)
                    mob.leg_l.put_start_and_end_on(ts, pl)
                    mob.leg_r.put_start_and_end_on(ts, pr)
                return _u
            upd = _make_upd(m, off, bfl, bfr, ts)
            upd(m)
            m.add_updater(upd)

        self.play(
            GrowArrow(glide_arr),
            phase.animate.set_value(4.5),
            spin_p.animate.set_value(6.5),
            ruler_s.animate.set_value(-0.55),
            run_time=2.6,
            rate_func=linear,
        )
        self.finish()


class S13GradControl(SpokenScene):
    def construct(self):
        plate = _plate("plate_monitor.png")
        badge = level_badge(2)
        self.add(plate, badge)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # 3 horizontal tracks on the monitor screen: WHITE ends at LEFT, RIGHT, RIGHT
        ys = [1.45, 0.52, -0.42]
        t_left = make_tube(length=1.8, height=0.24, bright_left=True, glow=True).move_to([-2.4, ys[0], 0])
        t_r1 = make_tube(length=1.8, height=0.24, bright_right=True, glow=True).move_to([-3.2, ys[1], 0])
        t_r2 = make_tube(length=1.8, height=0.24, bright_right=True, glow=True).move_to([-2.8, ys[2], 0])
        tracks = VGroup(t_left, t_r1, t_r2)
        self.play(FadeIn(tracks), run_time=0.5)

        self.at("drifting liquid")
        # Faint CREAM flow lines sweep LEFT once nudging the tracks left
        flow = VGroup(*[
            Arrow([-0.6, y + 0.16, 0], [-5.2, y + 0.16, 0], color=CREAM, stroke_width=2.0, stroke_opacity=0.45, buff=0)
            for y in ys
        ])
        self.play(FadeIn(flow, run_time=0.25), tracks.animate.shift(LEFT * 0.65), run_time=1.0)
        self.play(FadeOut(flow, run_time=0.4), tracks.animate.shift(RIGHT * 0.65), run_time=0.45)

        self.at("no atp")
        # Struck-through GOLD ATP badge + 'no-ATP control' header
        atp_chip = make_atp_dot(scale=1.0).move_to([2.20, 2.55, 0])
        strike = Line(atp_chip.get_corner(DL) + LEFT * 0.05, atp_chip.get_corner(UR) + RIGHT * 0.05,
                      color=RED, stroke_width=4.5)
        strike.layout_ok = True
        ctrl_lbl = T("no-ATP control", size=28, color=CREAM, weight=BOLD).next_to(atp_chip, RIGHT, buff=0.25)
        self.play(FadeIn(atp_chip), Create(strike), FadeIn(ctrl_lbl), run_time=0.55)

        # Thin dashed strip box around each still track
        strips = VGroup(*[
            DashedVMobject(
                Rectangle(width=5.8, height=0.44, stroke_color=CREAM, stroke_width=1.8, fill_opacity=0).move_to([-3.12, y, 0]),
                num_dashes=32,
            )
            for y in ys
        ])
        self.play(Create(strips), run_time=0.45)

        self.at("straight down")
        # Three narrow vertical kymographs side by side in upper half of right panel
        kxs = [2.05, 3.45, 4.85]
        sides = ["left", "right", "right"]
        k_groups = VGroup()
        for cx, sd in zip(kxs, sides):
            kg, _, _ = make_narrow_kymo(cx, y_top=1.95, y_bot=0.35, width=1.12, slant_left=0.0, white_side=sd)
            k_groups.add(kg)
        self.play(LaggedStart(*[FadeIn(kg, shift=DOWN * 0.15) for kg in k_groups], lag_ratio=0.18), run_time=1.0)

        self.at("no fuel")
        check = VGroup(
            Line([-0.14, 0.0, 0], [-0.02, -0.14, 0], color=GREEN, stroke_width=4.5),
            Line([-0.02, -0.14, 0], [0.22, 0.16, 0], color=GREEN, stroke_width=4.5),
        )
        exp_lbl = T("expected: still", size=28, color=GREEN, weight=BOLD)
        exp_row = VGroup(check, exp_lbl).arrange(RIGHT, buff=0.16).move_to([3.45, -0.05, 0])
        schem = T("schematic", size=22, color=GREY).move_to([5.65, -2.85, 0])
        self.play(FadeIn(exp_row), FadeIn(schem), run_time=0.55)
        self.finish()


class S14GradFail(SpokenScene):
    def construct(self):
        plate = _plate("plate_monitor.png")
        badge = level_badge(3)
        self.add(plate, badge)

        # Keep upper header + 3 expected-still kymographs
        atp_chip = make_atp_dot(scale=1.0).move_to([2.20, 2.55, 0])
        strike = Line(atp_chip.get_corner(DL) + LEFT * 0.05, atp_chip.get_corner(UR) + RIGHT * 0.05,
                      color=RED, stroke_width=4.5)
        strike.layout_ok = True
        ctrl_lbl = T("no-ATP control", size=28, color=CREAM, weight=BOLD).next_to(atp_chip, RIGHT, buff=0.25)
        kxs = [2.05, 3.45, 4.85]
        sides = ["left", "right", "right"]
        upper_k = VGroup(*[
            make_narrow_kymo(cx, y_top=1.95, y_bot=0.45, width=1.12, slant_left=0.0, white_side=sd)[0]
            for cx, sd in zip(kxs, sides)
        ])
        exp_lbl = T("expected: still", size=26, color=GREEN, weight=BOLD).move_to([3.45, 0.12, 0])
        schem = T("schematic", size=22, color=GREY).move_to([5.65, -3.15, 0])
        self.add(atp_chip, strike, ctrl_lbl, upper_k, exp_lbl, schem)

        # Monitor tracks sliding LEFT together (failure case) with dashed RED border
        ys = [1.45, 0.52, -0.42]
        t_left = make_tube(length=1.8, height=0.24, bright_left=True, glow=True).move_to([-2.0, ys[0], 0])
        t_r1 = make_tube(length=1.8, height=0.24, bright_right=True, glow=True).move_to([-2.6, ys[1], 0])
        t_r2 = make_tube(length=1.8, height=0.24, bright_right=True, glow=True).move_to([-2.3, ys[2], 0])
        tracks = VGroup(t_left, t_r1, t_r2)

        mon_border = DashedVMobject(
            Rectangle(width=MON_X1 - MON_X0 - 0.16, height=3.02,
                      stroke_color=RED, stroke_width=3.2, fill_opacity=0).move_to([(MON_X0 + MON_X1) / 2, 0.22, 0]),
            num_dashes=44,
        )
        drift_hdr = T("if drifting", size=24, color=RED, weight=BOLD).move_to([-1.15, -1.02, 0])
        self.add(tracks, mon_border, drift_hdr)

        self.at("if bands still slant")
        # Lower half: 3 narrow kymographs ALL slanting LEFT at the exact same angle
        lower_k = VGroup()
        white_edges = []
        for cx, sd in zip(kxs, sides):
            kg, _, we = make_narrow_kymo(cx, y_top=-0.45, y_bot=-1.95, width=1.12,
                                         slant_left=0.46, white_side=sd, outline_color=RED)
            lower_k.add(kg)
            white_edges.append(we)
        fail_lbl = T("failed control: flow or stage drift", size=24, color=RED, weight=BOLD).move_to([3.45, -2.28, 0])
        drift_val = ValueTracker(0.0)
        x0s = [m.get_center()[0] for m in tracks]
        for m, x0 in zip(tracks, x0s):
            m.add_updater(lambda mob, x0=x0, y=m.get_center()[1]: mob.move_to([x0 - 0.24 * drift_val.get_value(), y, 0]))

        self.play(
            LaggedStart(*[FadeIn(kg, shift=DOWN * 0.12) for kg in lower_k], lag_ratio=0.15),
            drift_val.animate.set_value(2.0),
            run_time=1.3,
            rate_func=linear,
        )

        self.at("whichever end leads")
        red_arrs = VGroup(*[
            DashedLine([-0.7, y + 0.20, 0], [-2.1, y + 0.20, 0], color=RED, stroke_width=3.6, dash_length=0.10)
            for y in ys
        ])
        red_tips = VGroup(*[
            Triangle(fill_color=RED, fill_opacity=1.0, stroke_width=0).scale(0.11).rotate(PI / 2).move_to(a.get_end())
            for a in red_arrs
        ])
        self.play(
            FadeIn(red_arrs),
            FadeIn(red_tips),
            drift_val.animate.set_value(3.2),
            run_time=0.55,
            rate_func=linear,
        )
        # Pulse the white edges in place without scaling outside the kymograph boxes
        self.play(
            *[we.animate.set_fill(GOLD).set_stroke(GOLD, width=2.8) for we in white_edges],
            run_time=0.32,
            rate_func=there_and_back,
        )

        self.at("flow or stage drift")
        self.play(FadeIn(fail_lbl), drift_val.animate.set_value(5.6), run_time=0.9, rate_func=linear)

        self.at("fixed coverslip marker")
        # Fixed marker on the coverslip inside the monitor screen (does NOT move with flow)
        marker_pt = np.array([-5.75, -0.96, 0])
        marker_icon = VGroup(
            Circle(radius=0.15, stroke_color=CREAM, stroke_width=2.2, fill_color=BG, fill_opacity=0.85),
            Dot(radius=0.075, color=GOLD),
            Line([-0.22, 0, 0], [-0.11, 0, 0], color=CREAM, stroke_width=1.8),
            Line([0.11, 0, 0], [0.22, 0, 0], color=CREAM, stroke_width=1.8),
            Line([0, -0.22, 0], [0, -0.11, 0], color=CREAM, stroke_width=1.8),
            Line([0, 0.11, 0], [0, 0.22, 0], color=CREAM, stroke_width=1.8),
        ).move_to(marker_pt)
        marker_lbl = T("coverslip marker", size=22, color=CREAM, weight=BOLD).next_to(marker_icon, RIGHT, buff=0.14)
        self.play(FadeIn(marker_icon, scale=0.7), FadeIn(marker_lbl), drift_val.animate.set_value(7.2), run_time=0.9, rate_func=linear)

        self.at("chamber moves")
        marker_ring = Circle(radius=0.28, stroke_color=GOLD, stroke_width=3.0).move_to(marker_pt)
        self.play(Create(marker_ring), drift_val.animate.set_value(8.4), run_time=0.6, rate_func=linear)
        self.play(FadeOut(marker_ring), drift_val.animate.set_value(9.2), run_time=0.5, rate_func=linear)

        self.at("speeds")
        sp_tag = T("speed", size=30, color=CREAM, weight=BOLD).move_to([3.45, -2.92, 0])
        self.play(FadeIn(sp_tag), drift_val.animate.set_value(9.8), run_time=0.5, rate_func=linear)

        self.at("can't be trusted")
        x1 = Line(sp_tag.get_corner(DL) + LEFT * 0.08, sp_tag.get_corner(UR) + RIGHT * 0.08, color=RED, stroke_width=5.0)
        x2 = Line(sp_tag.get_corner(UL) + LEFT * 0.08, sp_tag.get_corner(DR) + RIGHT * 0.08, color=RED, stroke_width=5.0)
        x1.layout_ok = True
        x2.layout_ok = True
        self.play(Create(x1), Create(x2), drift_val.animate.set_value(10.4), run_time=0.5, rate_func=linear)
        self.finish()


class S15GradEnabled(SpokenScene):
    def construct(self):
        plate = _plate("plate_glass.png")
        badge = level_badge(3)
        self.add(plate, badge)

        # Left: fruit-fly motor glides short teal track RIGHT (plain '+' leading, WHITE '-' trailing)
        self.at("fruit fly motor")
        f_xs = [-4.2, -3.0, -1.8]
        f_motors = VGroup()
        for x in f_xs:
            m = make_motor(scale=0.95, pinned=True)
            m.move_to([x, GLASS_TOP_Y + m.height / 2 - 0.06, 0])
            m.shift(UP * (GLASS_TOP_Y - m.pin.get_center()[1]))
            f_motors.add(m)
        ft_y = f_motors[0].foot_l.get_center()[1] + 0.18
        f_tube = make_tube(length=3.1, height=0.34, bright_left=True, glow=False).move_to([-3.2, ft_y, 0])
        f_plus = T("+", size=30, color=CREAM, weight=BOLD)
        f_plus.add_updater(lambda t: t.next_to(f_tube, RIGHT, buff=0.14))
        f_minus = T("−", size=30, color=CREAM, weight=BOLD)
        f_minus.add_updater(lambda t: t.next_to(f_tube, LEFT, buff=0.14))
        f_arr = Arrow([-4.0, ft_y + 0.56, 0], [-2.1, ft_y + 0.56, 0], color=TRACK, stroke_width=4.8, buff=0)
        f_lbl = T("fruit-fly motor: walks to −", size=28, color=CREAM, weight=BOLD).move_to([-3.0, 0.35, 0])
        self.play(FadeIn(f_motors), FadeIn(f_tube), FadeIn(f_plus), FadeIn(f_minus), FadeIn(f_lbl), run_time=0.55)

        self.at("walks toward minus")
        self.play(f_tube.animate.shift(RIGHT * 1.15), GrowArrow(f_arr), run_time=1.35, rate_func=linear)

        # Right: isolated F1 domain of ATP synthase with outer alpha3beta3 assembly fixed to glass
        # and glowing teal actin reporter turning around the central gamma shaft in a plane parallel to the coverslip
        self.at("atp synthase")
        cx = 3.35
        base_y = GLASS_TOP_Y
        head_y = base_y + 0.36
        shaft_top = np.array([cx, head_y + 0.92, 0.0])

        # Fixed outer alpha3beta3 assembly (3 squat orange lobes anchored directly to glass)
        lobe_l = Ellipse(width=0.58, height=0.66, fill_color=MOTOR, fill_opacity=0.92,
                         stroke_color=CREAM, stroke_width=2.0).move_to([cx - 0.36, head_y, 0])
        lobe_r = Ellipse(width=0.58, height=0.66, fill_color=MOTOR, fill_opacity=0.92,
                         stroke_color=CREAM, stroke_width=2.0).move_to([cx + 0.36, head_y, 0])
        lobe_c = Ellipse(width=0.66, height=0.72, fill_color=MOTOR, fill_opacity=1.0,
                         stroke_color=CREAM, stroke_width=2.2).move_to([cx, head_y + 0.02, 0])
        head = VGroup(lobe_l, lobe_r, lobe_c).set_z_index(1)

        pins = VGroup(
            Dot([cx - 0.42, base_y, 0], radius=0.065, color=CREAM),
            Dot([cx + 0.42, base_y, 0], radius=0.065, color=CREAM),
        ).set_z_index(2)

        # Central vertical gamma shaft rising from fixed head
        shaft = Line([cx, head_y + 0.32, 0], shaft_top, color=CREAM, stroke_width=7.0).set_z_index(2)
        cap = Dot(shaft_top, radius=0.10, color=CREAM).set_z_index(5)

        # Foreshortened horizontal rotation plane parallel to the coverslip
        rx, ry = 1.40, 0.44
        orbit = DashedVMobject(
            Ellipse(width=2 * rx, height=2 * ry, stroke_color=CREAM, stroke_width=1.8, stroke_opacity=0.45)
            .move_to(shaft_top),
            num_dashes=32,
        ).set_z_index(0)

        theta = ValueTracker(0.0)
        filament = Line(shaft_top, shaft_top + RIGHT * rx, color=TRACK, stroke_width=11.0).set_z_index(4)
        filament_glow = Line(shaft_top, shaft_top + RIGHT * rx, color=TRACK, stroke_width=20.0, stroke_opacity=0.28).set_z_index(3)

        def _update_reporter(mob):
            th = theta.get_value()
            tip = shaft_top + np.array([rx * np.cos(th), ry * np.sin(th), 0.0])
            mob.put_start_and_end_on(shaft_top, tip)

        filament.add_updater(_update_reporter)
        filament_glow.add_updater(_update_reporter)
        _update_reporter(filament)
        _update_reporter(filament_glow)

        s_lbl = T("ATP synthase", size=28, color=CREAM, weight=BOLD).move_to([cx, 0.90, 0])
        self.play(
            FadeIn(head), FadeIn(pins), FadeIn(shaft),
            FadeIn(orbit), FadeIn(filament_glow), FadeIn(filament), FadeIn(cap),
            FadeIn(s_lbl),
            run_time=0.55,
        )

        # Three equal 120° jumps around the vertical gamma shaft (NO degree label on screen),
        # each with a GOLD ATP dot arriving at the fixed head and fading
        for _ in range(3):
            atp = make_atp_dot(scale=0.62).move_to([cx + 1.05, head_y + 1.15, 0])
            self.play(FadeIn(atp, run_time=0.15))
            self.play(
                theta.animate.increment_value(2 * PI / 3),
                FadeOut(atp, shift=DOWN * 0.65 + LEFT * 0.55),
                run_time=0.55,
                rate_func=smooth,
            )
        self.finish()


class S16GradLimit(SpokenScene):
    def construct(self):
        plate = _plate("plate_cell.png")
        badge = level_badge(3)
        self.add(plate, badge)

        # 6 code-drawn teal segments; 2 cross near the ringed motor's segment
        seg_defs = [
            (np.array([-5.8, -0.8, 0]), np.array([-3.3, 0.3, 0]), 1.0),
            (np.array([-4.9, -2.6, 0]), np.array([-2.1, -1.9, 0]), -1.0),
            (np.array([-2.9, 1.4, 0]), np.array([-0.2, 2.2, 0]), 1.0),
            # Ringed motor segment + 2 crossing neighbor segments
            (np.array([-2.4, -0.2, 0]), np.array([0.4, 0.5, 0]), 1.0),
            (np.array([-1.5, -1.3, 0]), np.array([-0.6, 1.5, 0]), 1.0),
            (np.array([-0.6, -1.2, 0]), np.array([-1.4, 1.4, 0]), -1.0),
        ]
        segs = VGroup(*[Line(a, b, color=TRACK, stroke_width=4.4) for a, b, _ in seg_defs])

        def _make_seg_motor(a, b, u, scale, side=1.0):
            v = b - a
            t_vec = v / np.linalg.norm(v)
            ang = float(np.arctan2(t_vec[1], t_vec[0]))
            n_vec = np.array([-t_vec[1], t_vec[0], 0.0]) * side
            rot_angle = ang + PI if side > 0 else ang
            m = make_motor(scale=scale)
            m.rotate(rot_angle)
            contact = a + u * v + n_vec * (0.095 * scale * 0.72 + 0.025)
            head_mid = 0.5 * (m.foot_l.get_center() + m.foot_r.get_center())
            m.shift(contact - head_mid)
            return m

        def _seg_contact_shift(mob, a, b, u, scale, side=1.0):
            v = b - a
            t_vec = v / np.linalg.norm(v)
            n_vec = np.array([-t_vec[1], t_vec[0], 0.0]) * side
            contact = a + u * v + n_vec * (0.095 * scale * 0.72 + 0.025)
            head_mid = 0.5 * (mob.foot_l.get_center() + mob.foot_r.get_center())
            return contact - head_mid

        m_main = _make_seg_motor(seg_defs[3][0], seg_defs[3][1], 0.15, 0.58, side=1.0)
        ring = Circle(radius=0.50, color=CREAM, stroke_width=3.2).move_to(m_main.get_center())
        ring.add_updater(lambda r: r.move_to(m_main.get_center()))
        nb1 = _make_seg_motor(seg_defs[4][0], seg_defs[4][1], 0.15, 0.50, side=1.0)
        nb2 = _make_seg_motor(seg_defs[5][0], seg_defs[5][1], 0.15, 0.50, side=-1.0)
        self.add(segs, m_main, ring, nb1, nb2)

        self.at("glass")
        chamber = VGroup(
            Rectangle(width=3.0, height=1.25, stroke_color=CREAM, stroke_width=2.6,
                      fill_color="#0D1921", fill_opacity=0.92),
            Rectangle(width=3.0, height=0.22, fill_color=TRACK, fill_opacity=0.40, stroke_width=0).shift(DOWN * 0.51),
        ).move_to([4.35, 0.35, 0])
        c_tube = make_tube(length=2.1, height=0.24, bright_left=True).move_to(chamber.get_center() + UP * 0.12)
        glass_lbl = T("glass", size=30, color=CREAM, weight=BOLD).next_to(chamber, UP, buff=0.20)
        self.play(FadeIn(chamber), FadeIn(c_tube), FadeIn(glass_lbl), run_time=0.5)

        self.at("is not a cell")
        neq = T("≠", size=54, color=CREAM, weight=BOLD).move_to([1.65, 0.35, 0])
        self.play(FadeIn(neq, scale=0.7), c_tube.animate.shift(LEFT * 0.35), run_time=0.6)

        self.at("crowding can change")
        # Ringed motor steps toward crossing keeping heads on track; neighbors jostle past it, causing a brief pause
        self.play(
            m_main.animate.shift(_seg_contact_shift(m_main, seg_defs[3][0], seg_defs[3][1], 0.42, 0.58, side=1.0)),
            nb1.animate.shift(_seg_contact_shift(nb1, seg_defs[4][0], seg_defs[4][1], 0.55, 0.50, side=1.0)),
            nb2.animate.shift(_seg_contact_shift(nb2, seg_defs[5][0], seg_defs[5][1], 0.55, 0.50, side=-1.0)),
            run_time=0.95,
        )
        # Brief jostle pause (rock around head contact so head stays on track)
        hm_main = 0.5 * (m_main.foot_l.get_center() + m_main.foot_r.get_center())
        self.play(m_main.animate.rotate(0.16, about_point=hm_main), run_time=0.14, rate_func=there_and_back)
        self.play(
            m_main.animate.shift(_seg_contact_shift(m_main, seg_defs[3][0], seg_defs[3][1], 0.78, 0.58, side=1.0)),
            nb1.animate.shift(_seg_contact_shift(nb1, seg_defs[4][0], seg_defs[4][1], 0.88, 0.50, side=1.0)),
            nb2.animate.shift(_seg_contact_shift(nb2, seg_defs[5][0], seg_defs[5][1], 0.88, 0.50, side=-1.0)),
            run_time=0.95,
        )

        self.at("checked in cells")
        check_lbl = T("check in cells", size=30, color=CREAM, weight=BOLD).move_to([4.15, -1.35, 0])
        back_arr = Arrow([3.15, -0.55, 0], [0.55, -0.55, 0], color=CREAM, stroke_width=4.2, buff=0)
        self.play(FadeIn(check_lbl), GrowArrow(back_arr), run_time=0.65)
        self.finish()


class S17Close(SpokenScene):
    def construct(self):
        # Plain dark slate ground: HopLadder at left (here=3), College kymograph at right
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.8, y_bottom=-2.45, spacing=1.42, text_w=5.7,
                        hex_h=0.72, level_size=22, title_size=24)
        self.add(lad)

        kymo = make_kymograph_panel(x0=1.65, x1=5.65, y_top=1.55, y_bot=-1.35)
        self.add(kymo["frame"], kymo["band"], kymo["white_edge"],
                 kymo["pos_arrow"], kymo["pos_lbl"], kymo["time_arrow"], kymo["time_lbl"],
                 kymo["title"], kymo["schematic"])

        # Rung 0 on first 'a'
        self.at("a")
        r0 = lad.fill(0, "Stuck motors push the track")
        self.play(FadeIn(r0, shift=RIGHT * 0.12), run_time=0.4)

        # Rung 1 on 'assay'
        self.at("assay")
        r1 = lad.fill(1, "Tracks, fuel, a bright end")
        self.play(FadeIn(r1, shift=RIGHT * 0.12), run_time=0.4)

        # Rung 2 on second 'a' ("a motor's")
        self.at("a", nth=1)
        r2 = lad.fill(2, "Slant gives speed, lead gives direction")
        self.play(FadeIn(r2, shift=RIGHT * 0.12), run_time=0.4)

        # Rung 3 + 'speed = |Δx|/Δt' on 'speed'
        self.at("speed")
        r3 = lad.fill(3, "No fuel should mean no gliding")
        sp_tag = T("speed = |Δx|/Δt", size=24, color=CREAM, weight=BOLD).move_to([3.45, -2.02, 0])
        self.play(FadeIn(r3, shift=RIGHT * 0.12), FadeIn(sp_tag), run_time=0.45)

        # 'minus leads → walks to +' on 'direction'
        self.at("direction")
        dir_tag = T("minus leads → walks to +", size=24, color=CREAM, weight=BOLD).move_to([3.45, -2.56, 0])
        self.play(FadeIn(dir_tag), run_time=0.45)
        self.finish()


class S18End(EndCard):
    LINE = "A gliding assay reads a motor's speed and direction from the track it pushes."
