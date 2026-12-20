"""
Cochlear Function Tests: From Vibration to Nerve Signals
Ladder film (Grade 7 -> High school -> College -> Graduate)

COLOUR MAP (fixed across every scene; one colour per concept):
  BLUE   (#58C4DD) = sound in air (incoming test sound and returning emission; direction arrows tell them apart)
  TEAL   (#3FB8C0) = cochlear membrane motion
  GOLD   (#D4A843) = electrical activity (hair-cell voltage meter, traveling nerve dots, stationary averaged ABR trace)
  WHITE  (#FFFFFF) = laser beam only
  GRAY   (#8A94A0) = neutral anatomy and equipment (canal, eardrum, linkage, cochlea, nerve, brainstem, probe, scalp)
  CORAL  (#E86F5C) = recording errors, electrical interference, canal obstruction, and middle-ear fluid only
  TEXT   (#ECEFF4) = neutral labels and question marks about uncertain biological sites

WORLD PICTURE (carried from scene to scene):
  One left-to-right schematic hearing route: GRAY ear canal -> eardrum and 3-bone middle-ear linkage ->
  coiled GRAY cochlea with TEAL moving membrane -> GRAY nerve trunk with discrete GOLD traveling dots ->
  GRAY 'brainstem' station.

SCENE MOTION SUMMARY (what changes on screen and what computes it):
  s00_hook           : BLUE sound wave propagates down canal, drives eardrum/linkage angle, excites TEAL spiral wave, triggers GOLD nerve dots, and a TEXT '?' walks the same route.
  s01_title          : Standard TitleCard ('Methods Library').
  s02_g7_steps       : Doorbell circuit closes and GOLD current dots circulate while button/wire/chime check in order; cochlea unrolls into a traveling-wave membrane; sensing hair-cell bundle bends with the wave, swings its GOLD meter, and launches GOLD nerve dots past the contact.
  s03_hs_motion      : Hex hops to High school; WHITE laser reflects off vibrating membrane point with wave spacing shifting proportionally to displacement, driving a live TEAL motion trace.
  s04_hs_emission    : Amplifying hair cells change length with their GOLD voltage meters and boost TEAL wave amplitude; probe emits BLUE click and records smaller returning BLUE emission with leftward arrow.
  s05_hs_electrical  : Nerve/brainstem firing raises diffuse GOLD field toward scalp sensor pads; 4 seeded noisy single traces average progressively into one stationary GOLD ABR trace while CORAL noise shrinks.
  s06_hs_uses        : Three small GRAY schematic icons (probe, hearing-test chart, vial + trace) appear on their spoken clauses over the active route.
  s07_col_threshold  : Hex hops to College; BLUE click level steps from loud to soft to below threshold, shrinking computed GOLD ABR peaks into CORAL noise, then returns to threshold and lights route stages in order.
  s08_col_predict    : Emission trace sits inside 'normal range' band while ABR shows no peak at 'usual threshold' and a clear peak louder; route stays gently active; question 'Where might the problem be?' stays across top.
  s09_pause          : PredictPause holds the exact s08 world and question for 4.5 s with countdown ring.
  s10_col_answer     : Emission replays and amplifying cells pulse; three neutral TEXT '?' marks appear on sensing cells, contacts, and nerve; fewer GOLD dots travel to brainstem while live motion continues to end.
  s11_grad_recording : Hex hops to Graduate; probe measured-level bar hits intended mark then drops in CORAL; CORAL canal plug and middle-ear fluid each weaken incoming/returning BLUE waves; two ABR traces align then disagree with CORAL interference.
  s12_grad_limits    : Fan of 7 nerve fibers responds to quiet vs loud sound; 4 scattered contacts fade out; quiet sound still reaches brainstem (threshold stays normal) while loud-sound early ABR peak shrinks below dashed reference.
  s13_grad_enabled   : Two small schematic icons ('cochlear amplification' and 'hidden hearing loss') pop in over the active route.
  s14_close          : Corner badge expands into full HopLadder filling all four rungs on their cues while three measuring points light on the simplified active route.
  s15_end            : Standard EndCard with exact script endLine (two natural lines at full size).
"""
from bp_parts import *
from bp_ladder import HopLadder

# Fixed film palette (distinct concepts, high contrast on dark slate)
GRAY = "#8A94A0"
CORAL = "#E86F5C"
SOUND_BLUE = BLUE
LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ level badge (shared)
def level_badge(level_index=0, x=-5.88, y_bottom=1.95, rung_h=0.40, hex_h=0.46):
    """Mini corner hop ladder inside x [-6.3, -3.6], y [1.7, 3.5]."""
    half = 0.20
    n = 4
    ys = [y_bottom + i * rung_h for i in range(n)]
    top = ys[-1] + 0.22
    bot = ys[0] - 0.14
    rails = VGroup(*[
        Line([x + s * half, bot, 0], [x + s * half, top, 0], color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, ys[i], 0], [x + half, ys[i], 0], color=TEXT, stroke_width=4.0)
        for i in range(n)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
    gold = Line([x - half * 0.85, ys[level_index], 0], [x + half * 0.85, ys[level_index], 0],
                color=GOLD, stroke_width=5.2)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True
    hm = hex_mascot(hex_h)
    hm.move_to([x, ys[level_index] + hm.height / 2 + 0.03, 0])
    hm.layout_ok = True
    label = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.24, ys[level_index] + 0.02, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold, hm, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hm
    g.label = label
    g.rungs_y = ys
    g.bx = x
    g.half = half
    return g


def hop_badge(scene, badge, to_level, run_time=0.6):
    """Animate Hex hopping up one rung on the corner badge, cleanly removing the old label."""
    y_to = badge.rungs_y[to_level]
    old_label = badge.label
    new_label = T(LEVEL_NAMES[to_level], size=30, color=GOLD, weight=BOLD)
    new_label.move_to([badge.bx + badge.half + 0.24, y_to + 0.02, 0], aligned_edge=LEFT)
    target_hex = np.array([badge.bx, y_to + badge.hex.height / 2 + 0.03, 0])

    # Phase 1: Hex arcs up, gold slides up, old label fades out completely
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to([badge.bx, y_to, 0]),
        FadeOut(old_label),
        run_time=run_time * 0.60,
        rate_func=smooth,
    )
    badge.remove(old_label)
    scene.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    # Phase 2: new label fades in + gentle land pulse
    scene.play(
        FadeIn(new_label),
        badge.animate.scale(1.08),
        run_time=run_time * 0.40,
        rate_func=there_and_back_with_pause,
    )
    # Restore exact scale/opacity cleanly (there_and_back_with_pause returns badge scale to 1, ensure label opacity = 1)
    new_label.set_opacity(1.0)


def make_clock(rate=1.0):
    """Continuous scene clock ValueTracker driven by genuine subject motion."""
    clk = ValueTracker(0.0)
    clk.add_updater(lambda m, dt: m.increment_value(dt * rate))
    return clk


# ------------------------------------------------------------------ computed wave / ABR helpers
def abr_waveform(xs, level=1.0, latency_shift=0.0):
    """Schematic ABR wave (I, III, V-like peaks) scaled by stimulus level in [0, 1]."""
    amp = max(0.0, float(level))
    w1 = 0.55 * np.exp(-((xs - (0.20 + latency_shift)) / 0.045) ** 2)
    w2 = -0.22 * np.exp(-((xs - (0.26 + latency_shift)) / 0.040) ** 2)
    w3 = 0.72 * np.exp(-((xs - (0.39 + latency_shift)) / 0.052) ** 2)
    w4 = -0.28 * np.exp(-((xs - (0.46 + latency_shift)) / 0.045) ** 2)
    w5 = 1.00 * np.exp(-((xs - (0.60 + latency_shift)) / 0.062) ** 2)
    w6 = -0.35 * np.exp(-((xs - (0.69 + latency_shift)) / 0.055) ** 2)
    return amp * (w1 + w2 + w3 + w4 + w5 + w6)


def make_noise(n, seed=7, amp=0.22):
    rng = np.random.default_rng(seed)
    raw = rng.normal(0.0, 1.0, n)
    k = np.array([0.2, 0.6, 0.2])
    smooth_raw = np.convolve(raw, k, mode="same")
    return smooth_raw / max(np.std(smooth_raw), 1e-6) * amp


def polyline_from(x0, x1, y_mid, y_scale, ys, color=GOLD, width=3.8, opacity=1.0):
    xs = np.linspace(x0, x1, len(ys))
    pts = [np.array([x, y_mid + y * y_scale, 0.0]) for x, y in zip(xs, ys)]
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
    m.set_points_as_corners(pts)
    return m


def spiral_points(center, r_inner=0.26, r_outer=1.22, turns=2.25, n=120):
    thetas = np.linspace(0.0, turns * TAU, n)
    rs = np.linspace(r_outer, r_inner, n)
    cx, cy = center[0], center[1]
    return [np.array([cx + r * np.cos(t - 0.15), cy + r * np.sin(t - 0.15), 0.0]) for r, t in zip(rs, thetas)]


# ------------------------------------------------------------------ carried hearing route
class HearingRoute(VGroup):
    """Exact carried left-to-right schematic hearing route used across the film."""

    def __init__(self, center=(0.0, -0.25, 0.0), scale=1.0, stroke_color=GRAY, label_color=TEXT,
                 dim=False, show_brainstem_label=True):
        super().__init__()
        op = 0.44 if dim else 1.0
        col = stroke_color

        canal_top = Line([-5.6, 0.62, 0], [-3.45, 0.52, 0], color=col, stroke_width=5.5, stroke_opacity=op)
        canal_bot = Line([-5.6, -0.62, 0], [-3.45, -0.52, 0], color=col, stroke_width=5.5, stroke_opacity=op)
        canal_fill = Polygon(
            [-5.6, 0.62, 0], [-3.45, 0.52, 0], [-3.45, -0.52, 0], [-5.6, -0.62, 0],
            stroke_width=0, fill_color=col, fill_opacity=0.16 * op
        )

        mid_cavity = RoundedRectangle(
            corner_radius=0.22, width=1.45, height=1.28,
            stroke_color=col, stroke_width=3.0, stroke_opacity=0.65 * op,
            fill_color=col, fill_opacity=0.11 * op
        ).move_to([-2.72, 0.0, 0])

        eardrum = ArcBetweenPoints([-3.45, 0.52, 0], [-3.45, -0.52, 0], angle=-0.38,
                                   color=col, stroke_width=6.0, stroke_opacity=op)

        b1 = Line([-3.42, 0.02, 0], [-2.95, 0.30, 0], color=col, stroke_width=6.0, stroke_opacity=op)
        b2 = Line([-2.95, 0.30, 0], [-2.45, 0.08, 0], color=col, stroke_width=6.0, stroke_opacity=op)
        b3 = Line([-2.45, 0.08, 0], [-2.02, 0.02, 0], color=col, stroke_width=6.0, stroke_opacity=op)
        j1 = Dot([-2.95, 0.30, 0], radius=0.06, color=col, fill_opacity=op)
        j2 = Dot([-2.45, 0.08, 0], radius=0.06, color=col, fill_opacity=op)
        linkage = VGroup(b1, b2, b3, j1, j2)

        c_center = np.array([-0.85, 0.0, 0.0])
        pts_outer = spiral_points(c_center, r_inner=0.24, r_outer=1.22, turns=2.25, n=130)
        pts_mem = spiral_points(c_center, r_inner=0.20, r_outer=1.00, turns=2.2, n=130)
        cochlea_bg = Circle(radius=1.22, stroke_width=0, fill_color=col, fill_opacity=0.10 * op).move_to(c_center)
        cochlea_shell = VMobject(stroke_color=col, stroke_width=8.0, stroke_opacity=op, fill_opacity=0)
        cochlea_shell.set_points_smoothly(pts_outer)
        cochlea_inner = VMobject(stroke_color=TEAL, stroke_width=4.2, stroke_opacity=0.88 * op, fill_opacity=0)
        cochlea_inner.set_points_smoothly(pts_mem)

        neck = Line([-2.02, 0.02, 0], pts_outer[0], color=col, stroke_width=4.5, stroke_opacity=0.78 * op)

        nerve_top = Line([0.32, 0.26, 0], [3.55, 0.26, 0], color=col, stroke_width=4.5, stroke_opacity=op)
        nerve_bot = Line([0.32, -0.26, 0], [3.55, -0.26, 0], color=col, stroke_width=4.5, stroke_opacity=op)
        nerve_fill = Rectangle(width=3.23, height=0.52, stroke_width=0,
                               fill_color=col, fill_opacity=0.16 * op).move_to([1.935, 0.0, 0])

        brainstem = RoundedRectangle(
            corner_radius=0.28, width=2.08, height=1.48,
            stroke_color=col, stroke_width=5.5, stroke_opacity=op,
            fill_color=col, fill_opacity=0.18 * op
        ).move_to([4.58, 0.0, 0])

        self.add(cochlea_bg, canal_fill, mid_cavity, canal_top, canal_bot, eardrum, linkage,
                 neck, cochlea_shell, cochlea_inner, nerve_fill, nerve_top, nerve_bot, brainstem)
        self.canal_top = canal_top
        self.canal_bot = canal_bot
        self.mid_cavity = mid_cavity
        self.eardrum = eardrum
        self.linkage = linkage
        self.cochlea_shell = cochlea_shell
        self.cochlea_inner = cochlea_inner
        self.nerve_top = nerve_top
        self.nerve_bot = nerve_bot
        self.brainstem = brainstem

        if show_brainstem_label:
            bs_lab = T("brainstem", size=28, color=label_color).move_to(brainstem.get_center())
            bs_lab.set_opacity(0.65 if dim else 1.0)
            bs_lab.layout_ok = True
            self.add(bs_lab)
            self.bs_label = bs_lab

        self.scale(scale).move_to(center)
        self.canal_left = (canal_top.get_start() + canal_bot.get_start()) / 2
        self.canal_right = (canal_top.get_end() + canal_bot.get_end()) / 2
        self.eardrum_mid = eardrum.get_center()
        self.cochlea_mid = cochlea_shell.get_center()
        self.nerve_start = (nerve_top.get_start() + nerve_bot.get_start()) / 2
        self.nerve_end = (nerve_top.get_end() + nerve_bot.get_end()) / 2
        self.bs_mid = brainstem.get_center()
        self.route_scale = scale

    def wave_in_canal(self, phase, amp=0.30, freq=2.6, color=SOUND_BLUE, width=4.5, opacity=1.0, x_end=None):
        x0 = self.canal_left[0] + 0.12
        x1 = (self.canal_right[0] - 0.18) if x_end is None else x_end
        y0 = self.canal_left[1]
        if x1 <= x0 + 0.05:
            return VMobject()
        xs = np.linspace(x0, x1, 56)
        pts = [np.array([x, y0 + amp * self.route_scale * np.sin(freq * (x - x0) / self.route_scale - phase), 0.0]) for x in xs]
        m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity, fill_opacity=0)
        m.set_points_as_corners(pts)
        return m

    def vibrating_cochlea(self, phase, amp=0.072, color=TEAL, width=4.8):
        pts0 = self.cochlea_inner.get_points()
        c = self.cochlea_shell.get_center()
        n = 96
        out = []
        for i in range(n):
            u = i / (n - 1)
            idx = min(len(pts0) - 1, int(u * (len(pts0) - 1)))
            p = pts0[idx]
            d = p - c
            dist = np.linalg.norm(d[:2])
            if dist > 1e-5:
                unit = d / dist
                env = np.sin(np.pi * np.clip(u, 0.0, 1.0))
                disp = amp * self.route_scale * env * np.sin(18.0 * u - phase)
                out.append(p + unit * disp)
            else:
                out.append(p)
        m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
        m.set_points_as_corners(out)
        return m

    def nerve_dots(self, progress, count=4, active=True, color=GOLD, radius=0.09):
        g = VGroup()
        if not active or count <= 0:
            return g
        s = self.nerve_start
        e = self.nerve_end
        for k in range(count):
            u = (progress - k * (1.0 / max(count, 1))) % 1.0
            p = s + u * (e - s)
            g.add(Dot(p, radius=radius * self.route_scale, color=color, fill_opacity=1.0))
        return g


def make_direction_arrow(start, end, color=SOUND_BLUE, stroke=4.2, tip_len=0.22):
    return Arrow(start, end, buff=0, color=color, stroke_width=stroke,
                 max_tip_length_to_length_ratio=0.35, tip_length=tip_len)


def make_probe_icon(center, height=0.88, color=GRAY):
    body = RoundedRectangle(corner_radius=0.14, width=height * 0.92, height=height,
                            stroke_color=TEXT, stroke_width=3.2,
                            fill_color=color, fill_opacity=0.52).move_to(center)
    spk = Polygon(
        center + np.array([-0.14, 0.16, 0]) * (height / 0.88),
        center + np.array([0.08, 0.25, 0]) * (height / 0.88),
        center + np.array([0.08, 0.05, 0]) * (height / 0.88),
        center + np.array([-0.14, 0.14, 0]) * (height / 0.88),
        stroke_color=SOUND_BLUE, stroke_width=2.8, fill_color=SOUND_BLUE, fill_opacity=0.42
    )
    mic = Circle(radius=0.11 * (height / 0.88), stroke_color=SOUND_BLUE, stroke_width=2.8,
                 fill_color=BG, fill_opacity=1.0).move_to(center + np.array([0.0, -0.18, 0]) * (height / 0.88))
    return VGroup(body, spk, mic)


def make_voltage_meter(center, needle_val_fn, radius=0.30, color=GOLD):
    c = np.array(center, dtype=float)
    arc = Arc(radius=radius, start_angle=PI, angle=-PI, arc_center=c,
              stroke_color=color, stroke_width=3.8)
    base = Line(c + LEFT * radius, c + RIGHT * radius, stroke_color=color, stroke_width=2.8)

    def _needle():
        v = float(np.clip(needle_val_fn(), 0.05, 0.95))
        ang = PI - v * PI
        tip = c + 0.82 * radius * np.array([np.cos(ang), np.sin(ang), 0.0])
        return Line(c, tip, stroke_color=color, stroke_width=3.8)

    return VGroup(arc, base, always_redraw(_needle))


def make_trace_panel(box, title=None, title_color=TEXT, border_color=GRAY):
    """Clean framed waveform panel (no numerical axes; single corner scope_tag handles 'schematic')."""
    x0, x1, y0, y1 = box
    frame = RoundedRectangle(corner_radius=0.12, width=x1 - x0, height=y1 - y0,
                             stroke_color=border_color, stroke_width=2.8,
                             fill_color=BG, fill_opacity=0.94).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    g = VGroup(frame)
    if title:
        t = T(title, size=26, color=title_color).next_to(frame.get_top(), UP, buff=0.12)
        g.add(t)
        g.title = t
    g.frame = frame
    g.box = box
    return g


# ================================================================== SCENES
class S00Hook(SpokenScene):
    def construct(self):
        route = HearingRoute(center=(0.0, 0.05, 0.0), scale=1.08)
        sc = scope_tag("schematic")
        clk = make_clock(1.0)

        q_prog = ValueTracker(0.0)
        q_vis = ValueTracker(0.0)

        l_canal = T("ear canal", size=28, color=TEXT).next_to(route.canal_bot, DOWN, buff=0.28)
        l_coch = T("cochlea", size=28, color=TEXT).next_to(route.cochlea_shell, DOWN, buff=0.26)
        l_nerve = T("nerve", size=28, color=TEXT).next_to(route.nerve_bot, DOWN, buff=0.28)

        in_arrow = make_direction_arrow(
            route.canal_left + UP * 0.92, route.canal_left + RIGHT * 1.55 + UP * 0.92, color=SOUND_BLUE
        )
        l_sound = T("sound", size=28, color=SOUND_BLUE).next_to(in_arrow, UP, buff=0.12)

        def _wave():
            return route.wave_in_canal(clk.get_value() * 5.2, amp=0.28, color=SOUND_BLUE, width=4.8)

        def _spiral():
            active = np.clip((clk.get_value() - 1.1) / 0.8, 0.18, 1.0)
            return route.vibrating_cochlea(clk.get_value() * 6.0, amp=0.078 * active, color=TEAL, width=5.0)

        def _dots():
            if clk.get_value() < 1.9:
                return VGroup()
            return route.nerve_dots((clk.get_value() - 1.9) * 0.42, count=4, color=GOLD, radius=0.095)

        def _qmark():
            if q_vis.get_value() < 0.05:
                return VGroup()
            u = np.clip(q_prog.get_value(), 0.0, 1.0)
            waypoints = [
                route.canal_left + RIGHT * 0.5 + UP * 1.25,
                route.eardrum_mid + UP * 1.25,
                route.cochlea_mid + UP * 1.25,
                (route.nerve_start + route.nerve_end) / 2 + UP * 1.25,
                route.bs_mid + UP * 1.25,
            ]
            seg = u * (len(waypoints) - 1)
            i = min(int(seg), len(waypoints) - 2)
            f = seg - i
            pos = waypoints[i] + f * (waypoints[i + 1] - waypoints[i])
            q = T("?", size=50, color=TEXT, weight=BOLD).move_to(pos)
            q.set_opacity(q_vis.get_value())
            return q

        self.add(clk, route, sc, l_canal, l_coch, l_nerve)
        self.add(always_redraw(_wave), always_redraw(_spiral), always_redraw(_dots), always_redraw(_qmark))
        self.play(FadeIn(in_arrow), FadeIn(l_sound), run_time=0.8)

        self.at("How can scientists")
        q_title = T("How can we check each step without asking?", size=34, color=GOLD, weight=BOLD).move_to([0.0, 2.75, 0])
        self.play(FadeIn(q_title, shift=UP * 0.1), q_vis.animate.set_value(1.0), run_time=0.6)
        self.play(q_prog.animate.set_value(1.0), run_time=3.4, rate_func=linear)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Cochlear Function Tests: From Vibration to Nerve Signals"


class S02G7Steps(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        sc = scope_tag("schematic")
        route = HearingRoute(center=(0.0, -1.65, 0.0), scale=0.82, dim=True)
        self.add(badge, sc, route)

        # ---- Beat 1: Doorbell circuit above dimmed route
        batt = VGroup(
            Rectangle(width=0.58, height=0.88, stroke_color=GRAY, stroke_width=3.8, fill_color=GRAY, fill_opacity=0.28),
            Line([-0.16, 0.18, 0], [0.16, 0.18, 0], stroke_color=GOLD, stroke_width=4.2),
            Line([-0.10, -0.02, 0], [0.10, -0.02, 0], stroke_color=TEXT, stroke_width=3.8),
        ).move_to([-2.4, 0.95, 0])
        btn_box = RoundedRectangle(corner_radius=0.08, width=0.88, height=0.52,
                                   stroke_color=GRAY, stroke_width=3.8, fill_color=GRAY, fill_opacity=0.28).move_to([0.0, 1.55, 0])
        btn_lab = T("button", size=28, color=TEXT).next_to(btn_box, UP, buff=0.16)
        chime = VGroup(
            Circle(radius=0.40, stroke_color=GRAY, stroke_width=4.2, fill_color=GRAY, fill_opacity=0.28),
            Dot(ORIGIN, radius=0.075, color=GRAY),
        ).move_to([2.55, 0.95, 0])
        chime_lab = T("chime", size=28, color=TEXT).next_to(chime, RIGHT, buff=0.44)
        wire_pts = [
            np.array([-2.4, 1.39, 0]), np.array([-2.4, 1.55, 0]), np.array([2.55, 1.55, 0]),
            np.array([2.55, 0.35, 0]), np.array([-2.4, 0.35, 0]), np.array([-2.4, 0.51, 0]),
        ]
        wire_loop = VMobject(stroke_color=GRAY, stroke_width=4.2, fill_opacity=0)
        wire_loop.set_points_as_corners(wire_pts + [wire_pts[0]])
        wire_lab = T("wire", size=28, color=TEXT).next_to([0.0, 0.35, 0], DOWN, buff=0.20)

        circuit = VGroup(wire_loop, batt, btn_box, chime, btn_lab, chime_lab, wire_lab)
        flow_t = make_clock(1.0)
        flowing = ValueTracker(0.0)
        loop_path = Polygon(
            [-2.4, 1.55, 0], [2.55, 1.55, 0], [2.55, 0.35, 0], [-2.4, 0.35, 0],
            stroke_opacity=0
        )

        def _current_dots():
            if flowing.get_value() < 0.5:
                return VGroup()
            g = VGroup()
            for k in range(6):
                u = (flow_t.get_value() * 0.42 + k / 6.0) % 1.0
                g.add(Dot(loop_path.point_from_proportion(u), radius=0.08, color=GOLD))
            return g

        ring_arcs = VGroup(*[
            Arc(radius=0.52 + i * 0.14, start_angle=-0.42, angle=0.84, arc_center=chime.get_center(),
                stroke_color=GRAY, stroke_width=3.2)
            for i in range(2)
        ])

        cur_dots_mob = always_redraw(_current_dots)
        self.add(flow_t, cur_dots_mob)
        self.play(FadeIn(circuit), run_time=0.6)

        self.at("button")
        c_btn = SurroundingRectangle(btn_box, color=GOLD, stroke_width=4, buff=0.08, corner_radius=0.10)
        c_btn.layout_ok = True
        self.play(Create(c_btn), flowing.animate.set_value(1.0), run_time=0.5)

        self.at("wire")
        c_wire = SurroundingRectangle(wire_lab, color=GOLD, stroke_width=4, buff=0.10, corner_radius=0.10)
        c_wire.layout_ok = True
        self.play(FadeOut(c_btn), Create(c_wire), run_time=0.5)

        self.at("chime")
        c_chime = SurroundingRectangle(chime, color=GOLD, stroke_width=4, buff=0.10, corner_radius=0.10)
        c_chime.layout_ok = True
        self.play(FadeOut(c_wire), Create(c_chime), FadeIn(ring_arcs), run_time=0.6)

        # ---- Beat 2: Fade doorbell, bring cochlea forward and unroll into tube with traveling wave
        self.at("cochlea")
        self.remove(cur_dots_mob)
        self.play(FadeOut(VGroup(circuit, c_chime, ring_arcs, route)), run_time=0.45)

        coch_pts = spiral_points(ORIGIN, r_inner=0.26, r_outer=1.28, turns=2.2, n=120)
        coch_coil = VMobject(stroke_color=TEAL, stroke_width=6.0, fill_opacity=0)
        coch_coil.set_points_smoothly(coch_pts).move_to([0.0, -0.35, 0])
        coch_lab = T("cochlea", size=32, color=TEXT, weight=BOLD).move_to([0.0, 1.55, 0])
        self.play(FadeIn(coch_coil), FadeIn(coch_lab), run_time=0.55)

        flat_pts = [np.array([x, -0.35, 0.0]) for x in np.linspace(-5.4, 5.4, 120)]
        flat_mem = VMobject(stroke_color=TEAL, stroke_width=6.0, fill_opacity=0)
        flat_mem.set_points_as_corners(flat_pts)
        tube_top = Line([-5.5, 0.45, 0], [5.5, 0.45, 0], stroke_color=GRAY, stroke_width=4.0)
        tube_bot = Line([-5.5, -1.15, 0], [5.5, -1.15, 0], stroke_color=GRAY, stroke_width=4.0)
        self.play(Transform(coch_coil, flat_mem), FadeIn(tube_top), FadeIn(tube_bot), run_time=0.8)

        def _unrolled_wave():
            xs = np.linspace(-5.4, 5.4, 100)
            ph = flow_t.get_value() * 5.2
            ys = [
                -0.35 + 0.36 * np.exp(-((x - 0.0) / 3.6) ** 2) * np.sin(1.45 * x - ph)
                for x in xs
            ]
            m = VMobject(stroke_color=TEAL, stroke_width=6.0, fill_opacity=0)
            m.set_points_as_corners([np.array([x, y, 0.0]) for x, y in zip(xs, ys)])
            return m

        self.remove(coch_coil)
        mem_live = always_redraw(_unrolled_wave)
        self.add(mem_live)

        # ---- Beat 3: Zoom into hair-cell cross-section
        self.at("Some sensing")
        self.remove(mem_live)
        self.play(FadeOut(VGroup(coch_lab, tube_top, tube_bot)), run_time=0.25)

        mem_base_y = -0.75
        xs_c = np.linspace(-5.6, 5.6, 90)
        sens_x = -2.2
        amp_xs = [0.85, 1.85, 2.85]

        def _local_y(x):
            return mem_base_y + 0.16 * np.sin(0.85 * x - flow_t.get_value() * 5.2)

        def _mem_cs():
            m = VMobject(stroke_color=TEAL, stroke_width=6.5, fill_opacity=0)
            m.set_points_as_corners([np.array([x, _local_y(x), 0.0]) for x in xs_c])
            return m

        def _sensing_cell():
            by = _local_y(sens_x)
            bend = 0.20 * np.cos(0.85 * sens_x - flow_t.get_value() * 5.2)
            body = RoundedRectangle(corner_radius=0.38, width=1.02, height=1.42,
                                    stroke_color=GRAY, stroke_width=4.2,
                                    fill_color=GRAY, fill_opacity=0.34).move_to([sens_x, by + 0.71, 0])
            hairs = VGroup(*[
                Line([sens_x - 0.18 + i * 0.18, by + 1.40, 0],
                     [sens_x - 0.18 + i * 0.18 + bend, by + 1.90, 0],
                     stroke_color=TEAL, stroke_width=4.2)
                for i in range(3)
            ])
            return VGroup(body, hairs)

        def _amp_cells():
            g = VGroup()
            for ax in amp_xs:
                by = _local_y(ax)
                body = RoundedRectangle(corner_radius=0.14, width=0.62, height=1.86,
                                        stroke_color=GRAY, stroke_width=3.8,
                                        fill_color=GRAY, fill_opacity=0.22).move_to([ax, by + 0.93, 0])
                hairs = VGroup(*[
                    Line([ax - 0.11 + i * 0.11, by + 1.84, 0],
                         [ax - 0.11 + i * 0.11, by + 2.22, 0],
                         stroke_color=GRAY, stroke_width=3.4)
                    for i in range(3)
                ])
                g.add(body, hairs)
            return g

        contact_pt = np.array([sens_x, -1.08, 0.0])
        nerve_line = VMobject(stroke_color=GRAY, stroke_width=5.2, fill_opacity=0)
        nerve_line.set_points_as_corners([
            np.array([sens_x, -1.16, 0.0]),
            np.array([sens_x, -1.95, 0.0]),
            np.array([5.4, -1.95, 0.0]),
        ])
        contact_dot = Dot(contact_pt, radius=0.08, color=GOLD, fill_opacity=0.95)
        meter_on = ValueTracker(0.0)
        meter = make_voltage_meter(
            [-3.55, 0.45, 0],
            lambda: 0.18 + meter_on.get_value() * (0.45 + 0.35 * np.cos(0.85 * sens_x - flow_t.get_value() * 5.2)),
            radius=0.38, color=GOLD
        )
        pulse_on = ValueTracker(0.0)

        def _cs_nerve_dots():
            if pulse_on.get_value() < 0.5:
                return VGroup()
            g = VGroup()
            for k in range(3):
                u = (flow_t.get_value() * 0.38 + k / 3.0) % 1.0
                g.add(Dot(nerve_line.point_from_proportion(u), radius=0.095, color=GOLD))
            return g

        self.add(
            always_redraw(_mem_cs),
            always_redraw(_sensing_cell),
            always_redraw(_amp_cells),
            nerve_line, contact_dot, meter,
            always_redraw(_cs_nerve_dots),
        )
        hc_lab = T("hair cells", size=28, color=TEXT, weight=BOLD).move_to([sens_x, 2.02, 0])
        nf_lab = T("nerve fiber", size=28, color=TEXT).move_to([2.4, -2.38, 0])

        self.at("hair cells")
        self.play(FadeIn(hc_lab), FadeIn(nf_lab), run_time=0.6)

        self.at("electrical change")
        self.play(meter_on.animate.set_value(1.0), run_time=0.8)

        self.at("nerve signals")
        self.play(pulse_on.animate.set_value(1.0), run_time=0.6)
        self.finish()


class S03HsMotion(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        sc = scope_tag("schematic")
        clk = make_clock(1.0)
        mem_y0 = -1.65

        wall_left = Line([-5.8, 0.25, 0], [-1.75, 0.25, 0], stroke_color=GRAY, stroke_width=6.5)
        wall_right = Line([-0.55, 0.25, 0], [0.85, 0.25, 0], stroke_color=GRAY, stroke_width=6.5)
        # Place 'opening' clear of the white laser beams
        opening_lab = T("opening", size=26, color=TEXT).move_to([-2.75, 0.62, 0])

        def _mem_y(x):
            return mem_y0 + 0.36 * np.exp(-((x + 1.15) / 2.2) ** 2) * np.sin(1.4 * x - clk.get_value() * 4.5)

        def _membrane():
            xs = np.linspace(-5.8, 0.85, 80)
            m = VMobject(stroke_color=TEAL, stroke_width=6.5, fill_opacity=0)
            m.set_points_as_corners([np.array([x, _mem_y(x), 0.0]) for x in xs])
            return m

        def _pt_marker():
            return Dot([-1.15, _mem_y(-1.15), 0.0], radius=0.12, color=TEAL, stroke_color=TEXT, stroke_width=2.5)

        self.add(clk, badge, sc, always_redraw(_membrane), always_redraw(_pt_marker))

        self.at("in the lab")
        hop_badge(self, badge, 1, run_time=0.6)

        inst = RoundedRectangle(corner_radius=0.14, width=1.95, height=0.88,
                                stroke_color=TEXT, stroke_width=3.2,
                                fill_color=GRAY, fill_opacity=0.45).move_to([-1.15, 2.05, 0])
        lens = Line([-1.55, 1.61, 0], [-0.75, 1.61, 0], stroke_color=WHITE, stroke_width=5.2)

        self.at("vibration directly")
        self.play(FadeIn(wall_left), FadeIn(wall_right), FadeIn(inst), FadeIn(lens), run_time=0.8)

        beam_on = ValueTracker(0.0)
        refl_on = ValueTracker(0.0)

        def _beams():
            g = VGroup()
            if beam_on.get_value() < 0.05:
                return g
            my = _mem_y(-1.15)
            top_in = np.array([-1.32, 1.61, 0.0])
            hit = np.array([-1.15, my, 0.0])
            top_out = np.array([-0.98, 1.61, 0.0])
            cur_hit = top_in + beam_on.get_value() * (hit - top_in)
            g.add(Line(top_in, cur_hit, stroke_color=WHITE, stroke_width=3.6))
            if refl_on.get_value() > 0.05:
                disp = my - mem_y0
                freq = 10.5 - 3.6 * (disp / 0.36)
                us = np.linspace(0.0, refl_on.get_value(), 60)
                base_dir = top_out - hit
                perp = np.array([base_dir[1], -base_dir[0], 0.0])
                perp = perp / np.linalg.norm(perp)
                pts = [hit + u * base_dir + perp * (0.068 * np.sin(freq * u * np.pi)) for u in us]
                rw = VMobject(stroke_color=WHITE, stroke_width=3.4, fill_opacity=0)
                rw.set_points_as_corners(pts)
                g.add(rw)
            return g

        self.add(always_redraw(_beams))

        self.at("laser beam")
        self.play(FadeIn(opening_lab), beam_on.animate.set_value(1.0), run_time=0.9)

        self.at("reflects")
        self.play(refl_on.animate.set_value(1.0), run_time=0.9)

        panel = make_trace_panel((1.35, 6.05, -1.65, 1.15), title="motion", title_color=TEAL, border_color=TEAL)
        trace_p = ValueTracker(0.0)
        t_start = ValueTracker(0.0)

        def _live_trace():
            p = trace_p.get_value()
            if p < 0.02:
                return VGroup()
            x0, x1, y0, y1 = panel.box
            yc = (y0 + y1) / 2
            n = max(4, int(90 * p))
            us = np.linspace(0.0, p, n)
            ts = t_start.get_value() + us * 3.2
            pts = [
                np.array([
                    x0 + 0.2 + u * (x1 - x0 - 0.4),
                    yc + 0.88 * np.sin(1.4 * -1.15 - tv * 4.5),
                    0.0
                ])
                for u, tv in zip(us, ts)
            ]
            m = VMobject(stroke_color=TEAL, stroke_width=4.4, fill_opacity=0)
            m.set_points_as_corners(pts)
            dot = Dot(pts[-1], radius=0.09, color=TEAL, stroke_color=TEXT, stroke_width=2.0)
            return VGroup(m, dot)

        self.at("Laser vibrometry")
        lv_lab = T("laser vibrometry", size=28, color=TEXT, weight=BOLD).next_to(inst, UP, buff=0.14)
        t_start.set_value(clk.get_value())
        self.play(FadeIn(lv_lab), FadeIn(panel), run_time=0.6)
        self.add(always_redraw(_live_trace))

        self.at("reads the membrane")
        self.play(trace_p.animate.set_value(1.0), run_time=3.2, rate_func=linear)
        self.finish()


class S04HsEmission(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc = scope_tag("schematic")
        clk = make_clock(1.0)
        self.add(clk, badge, sc)

        # ---- Beat 1: Cross-section focusing on amplifying hair cells
        boost = ValueTracker(0.0)
        mem_y0 = -1.25
        amp_xs = [-1.2, 0.0, 1.2]

        def _ly(x):
            a = 0.16 + 0.26 * boost.get_value() * np.exp(-((x - 0.0) / 2.2) ** 2)
            return mem_y0 + a * np.sin(1.1 * x - clk.get_value() * 4.8)

        def _mem():
            xs = np.linspace(-5.4, 5.4, 90)
            m = VMobject(stroke_color=TEAL, stroke_width=6.5, fill_opacity=0)
            m.set_points_as_corners([np.array([x, _ly(x), 0.0]) for x in xs])
            return m

        def _amp_group():
            g = VGroup()
            for ax in amp_xs:
                by = _ly(ax)
                v = 0.5 + 0.42 * np.sin(1.1 * ax - clk.get_value() * 4.8)
                h = 1.72 - 0.40 * boost.get_value() * (v - 0.5)
                body = RoundedRectangle(corner_radius=0.14, width=0.68, height=h,
                                        stroke_color=GOLD if boost.get_value() > 0.2 else GRAY,
                                        stroke_width=4.2,
                                        fill_color=GRAY, fill_opacity=0.34).move_to([ax, by + h / 2, 0])
                hairs = VGroup(*[
                    Line([ax - 0.14 + i * 0.14, by + h - 0.02, 0],
                         [ax - 0.14 + i * 0.14 + 0.12 * (v - 0.5), by + h + 0.40, 0],
                         stroke_color=TEAL, stroke_width=3.8)
                    for i in range(3)
                ])
                g.add(body, hairs)
            return g

        meter_a = make_voltage_meter([2.85, 0.25, 0], lambda: 0.5 + 0.40 * np.sin(-clk.get_value() * 4.8), radius=0.38, color=GOLD)
        cs_lab = T("amplifying hair cells", size=28, color=TEXT, weight=BOLD).move_to([0.0, 2.05, 0])
        cs_group = VGroup(always_redraw(_mem), always_redraw(_amp_group), meter_a, cs_lab)
        self.add(cs_group)

        self.at("change length")
        self.play(boost.animate.set_value(0.55), run_time=1.0)

        self.at("boosting the vibrations")
        self.play(boost.animate.set_value(1.0), run_time=1.0)

        # ---- Beat 2: Pull back to carried route with probe in ear canal
        self.at("faint sound back out")
        self.play(FadeOut(cs_group), run_time=0.4)

        route = HearingRoute(center=(0.45, 0.25, 0.0), scale=0.90)
        probe = make_probe_icon(route.canal_left + RIGHT * 0.22, height=0.96, color=GRAY)
        probe_lab = T("probe", size=28, color=TEXT).next_to(probe, UP, buff=0.22)
        ro_panel = make_trace_panel((-5.75, -1.15, -2.95, -1.35), title="microphone readout",
                                    title_color=SOUND_BLUE, border_color=SOUND_BLUE)
        oae_lab = T("otoacoustic emissions (OAEs)", size=28, color=SOUND_BLUE, weight=BOLD).move_to([2.45, -2.15, 0])

        click_p = ValueTracker(-0.2)
        emit_p = ValueTracker(-0.2)
        trace_p = ValueTracker(0.0)

        def _click_wave():
            u = click_p.get_value()
            if u < 0.0 or u > 0.99:
                return VGroup()
            x0 = route.canal_left[0] + 0.65
            x1 = route.cochlea_mid[0] - 0.1
            cx = x0 + u * (x1 - x0)
            y0 = route.canal_left[1]
            xs = np.linspace(max(x0, cx - 0.58), min(x1, cx + 0.58), 36)
            if len(xs) < 2:
                return VGroup()
            ys = [y0 + 0.30 * np.exp(-((x - cx) / 0.23) ** 2) * np.sin(10.0 * (x - cx)) for x in xs]
            m = VMobject(stroke_color=SOUND_BLUE, stroke_width=5.2, fill_opacity=0)
            m.set_points_as_corners([np.array([x, y, 0.0]) for x, y in zip(xs, ys)])
            arr = make_direction_arrow([cx - 0.38, y0 + 0.62, 0], [cx + 0.48, y0 + 0.62, 0], color=SOUND_BLUE, stroke=3.8, tip_len=0.20)
            return VGroup(m, arr)

        def _emit_wave():
            u = emit_p.get_value()
            if u < 0.0 or u > 0.99:
                return VGroup()
            x0 = route.cochlea_mid[0] - 0.1
            x1 = route.canal_left[0] + 0.65
            cx = x0 + u * (x1 - x0)
            y0 = route.canal_left[1]
            xs = np.linspace(max(x1, cx - 0.48), min(x0, cx + 0.48), 32)
            if len(xs) < 2:
                return VGroup()
            ys = [y0 + 0.16 * np.exp(-((x - cx) / 0.22) ** 2) * np.sin(11.0 * (x - cx)) for x in xs]
            m = VMobject(stroke_color=SOUND_BLUE, stroke_width=3.8, fill_opacity=0)
            m.set_points_as_corners([np.array([x, y, 0.0]) for x, y in zip(xs, ys)])
            arr = make_direction_arrow([cx + 0.38, y0 - 0.58, 0], [cx - 0.38, y0 - 0.58, 0], color=SOUND_BLUE, stroke=3.4, tip_len=0.16)
            return VGroup(m, arr)

        def _oae_trace():
            p = trace_p.get_value()
            if p < 0.02:
                return VGroup()
            x0, x1, y0, y1 = ro_panel.box
            yc = (y0 + y1) / 2
            xs = np.linspace(x0 + 0.25, x0 + 0.25 + p * (x1 - x0 - 0.5), 70)
            us = (xs - (x0 + 0.25)) / (x1 - x0 - 0.5)
            ys = [
                yc + 0.42 * np.exp(-((u - 0.18) / 0.06) ** 2) * np.sin(42 * u)
                + 0.22 * np.exp(-((u - 0.62) / 0.14) ** 2) * np.sin(36 * u)
                for u in us
            ]
            m = VMobject(stroke_color=SOUND_BLUE, stroke_width=4.0, fill_opacity=0)
            m.set_points_as_corners([np.array([x, y, 0.0]) for x, y in zip(xs, ys)])
            return m

        def _coch_vib():
            return route.vibrating_cochlea(clk.get_value() * 5.2, amp=0.055, color=TEAL, width=4.6)

        self.play(FadeIn(route), FadeIn(probe), FadeIn(probe_lab), FadeIn(ro_panel), run_time=0.65)
        self.add(always_redraw(_coch_vib), always_redraw(_click_wave), always_redraw(_emit_wave), always_redraw(_oae_trace))

        self.at("probe plays")
        click_p.set_value(0.0)
        self.play(click_p.animate.set_value(1.0), run_time=1.15, rate_func=linear)
        click_p.set_value(-0.2)

        self.at("microphone records")
        emit_p.set_value(0.0)
        self.play(emit_p.animate.set_value(1.0), run_time=1.15, rate_func=linear)
        emit_p.set_value(-0.2)

        self.at("otoacoustic emissions")
        self.play(trace_p.animate.set_value(1.0), FadeIn(oae_lab), run_time=1.5, rate_func=linear)
        self.finish()


class S05HsElectrical(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc = scope_tag("schematic")
        clk = make_clock(1.0)
        route = HearingRoute(center=(-0.45, 0.58, 0.0), scale=0.80)
        self.add(clk, badge, sc, route)

        scalp = ArcBetweenPoints([0.1, 1.58, 0], [3.9, 1.58, 0], angle=-0.38,
                                 stroke_color=GRAY, stroke_width=5.2)
        pad1 = Rectangle(width=0.40, height=0.15, stroke_color=TEXT, stroke_width=2.6,
                         fill_color=GRAY, fill_opacity=0.85).move_to([1.35, 1.93, 0])
        pad2 = Rectangle(width=0.40, height=0.15, stroke_color=TEXT, stroke_width=2.6,
                         fill_color=GRAY, fill_opacity=0.85).move_to([2.85, 1.91, 0])
        rec = RoundedRectangle(corner_radius=0.10, width=1.18, height=0.70,
                               stroke_color=TEXT, stroke_width=3.0,
                               fill_color=GRAY, fill_opacity=0.42).move_to([5.25, 1.58, 0])
        rec_lab = T("ABR", size=24, color=GOLD, weight=BOLD).move_to(rec.get_center())
        wire1 = VMobject(stroke_color=GRAY, stroke_width=3.2, fill_opacity=0).set_points_as_corners([
            pad1.get_top(), [1.35, 2.25, 0], [5.25, 2.25, 0], rec.get_top()
        ])
        wire2 = VMobject(stroke_color=GRAY, stroke_width=3.2, fill_opacity=0).set_points_as_corners([
            pad2.get_top(), [2.85, 2.10, 0], [4.95, 2.10, 0], [4.95, 1.93, 0]
        ])
        scalp_lab = T("scalp", size=28, color=TEXT).next_to(scalp.get_left(), LEFT, buff=0.18)

        def _field_and_dots():
            g = VGroup()
            g.add(route.nerve_dots(clk.get_value() * 0.45, count=4, color=GOLD, radius=0.085))
            pulse = 0.5 + 0.5 * np.sin(clk.get_value() * 4.5)
            origin = (route.nerve_end + route.bs_mid) / 2
            for k in range(3):
                r = 0.35 + k * 0.38 + 0.14 * pulse
                ring = Arc(radius=r, start_angle=0.25, angle=PI - 0.5, arc_center=origin,
                           stroke_color=GOLD, stroke_width=3.8, stroke_opacity=0.48 - k * 0.12)
                g.add(ring)
            return g

        self.add(always_redraw(_field_and_dots))
        self.play(FadeIn(VGroup(scalp, pad1, pad2, wire1, wire2, rec, rec_lab, scalp_lab)), run_time=0.8)

        panel = make_trace_panel((-5.6, 5.6, -2.95, -0.75),
                                 title="auditory brainstem response (ABR)",
                                 title_color=GOLD, border_color=GOLD)
        n_pts = 96
        xs = np.linspace(0.0, 1.0, n_pts)
        clean = abr_waveform(xs, level=0.88)
        noises = [make_noise(n_pts, seed=10 + i, amp=0.34) for i in range(4)]

        merge_p = ValueTracker(0.0)
        x0, x1, y0, y1 = panel.box
        # Shift blue click mark rightward so 'click' label sits comfortably inside panel
        tx0, tx1 = x0 + 1.15, x1 - 0.45
        yc = (y0 + y1) / 2
        click_mark = Line([tx0, y0 + 0.18, 0], [tx0, y1 - 0.18, 0], stroke_color=SOUND_BLUE, stroke_width=4.0)
        click_lab = T("click", size=24, color=SOUND_BLUE).move_to([(x0 + tx0) / 2, yc, 0])

        def _traces():
            m = merge_p.get_value()
            g = VGroup()
            if m < 0.99:
                for i in range(4):
                    offset = (1.5 - i) * 0.32 * (1.0 - m)
                    noise_scale = 1.0 - m * 0.92
                    ys = clean * 0.48 + noises[i] * noise_scale
                    col = interpolate_color(ManimColor(CORAL), ManimColor(GOLD), m)
                    g.add(polyline_from(tx0, tx1, yc + offset, 0.34, ys,
                                        color=col, width=2.8 if m < 0.8 else 4.4,
                                        opacity=0.88 * (1.0 - 0.55 * m if i > 0 else 1.0)))
            else:
                ys = clean * 0.58 + noises[0] * 0.05
                g.add(polyline_from(tx0, tx1, yc, 0.68, ys, color=GOLD, width=4.8, opacity=1.0))
            return g

        self.at("auditory brainstem response")
        self.play(FadeIn(panel), FadeIn(click_mark), FadeIn(click_lab), run_time=0.7)
        self.add(always_redraw(_traces))

        self.at("Averaging")
        self.play(merge_p.animate.set_value(1.0), run_time=3.2, rate_func=smooth)
        self.finish()


class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc = scope_tag("schematic")
        clk = make_clock(1.0)
        route = HearingRoute(center=(0.0, 0.45, 0.0), scale=0.88)
        self.add(clk, badge, sc, route)
        self.add(always_redraw(lambda: route.wave_in_canal(clk.get_value() * 4.8, amp=0.24)))
        self.add(always_redraw(lambda: route.vibrating_cochlea(clk.get_value() * 5.2, amp=0.06)))
        self.add(always_redraw(lambda: route.nerve_dots(clk.get_value() * 0.42, count=4)))

        ic1 = VGroup(
            make_probe_icon([-3.9, -1.75, 0], height=0.88, color=GRAY),
            T("newborn screener", size=26, color=TEXT).move_to([-3.9, -2.58, 0]),
        )
        chart_frame = RoundedRectangle(corner_radius=0.08, width=1.18, height=0.88,
                                       stroke_color=TEXT, stroke_width=3.0, fill_color=GRAY, fill_opacity=0.32).move_to([0.0, -1.75, 0])
        chart_line = VMobject(stroke_color=SOUND_BLUE, stroke_width=3.8, fill_opacity=0).set_points_as_corners([
            [-0.45, -1.55, 0], [-0.15, -1.62, 0], [0.12, -1.85, 0], [0.42, -1.78, 0]
        ])
        ic2 = VGroup(chart_frame, chart_line, T("audiologist", size=26, color=TEXT).move_to([0.0, -2.58, 0]))
        vial = VGroup(
            RoundedRectangle(corner_radius=0.08, width=0.44, height=0.80, stroke_color=TEXT, stroke_width=3.0, fill_color=GRAY, fill_opacity=0.42),
            Rectangle(width=0.32, height=0.14, stroke_color=TEXT, stroke_width=2.4, fill_color=GRAY, fill_opacity=0.68).shift(UP * 0.47),
        ).move_to([3.45, -1.78, 0])
        mini_trace = polyline_from(3.85, 4.75, -1.78, 0.34, abr_waveform(np.linspace(0, 1, 45), 0.9), color=GOLD, width=3.4)
        ic3 = VGroup(vial, mini_trace, T("biomedical researcher", size=26, color=TEXT).move_to([4.0, -2.58, 0]))

        self.at("Newborn")
        self.play(FadeIn(ic1, shift=UP * 0.12), run_time=0.55)
        self.at("audiologists")
        self.play(FadeIn(ic2, shift=UP * 0.12), run_time=0.55)
        self.at("biomedical")
        self.play(FadeIn(ic3, shift=UP * 0.12), run_time=0.55)
        self.finish()


class S07ColThreshold(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        sc = scope_tag("schematic")
        clk = make_clock(1.0)
        route = HearingRoute(center=(-0.2, 0.55, 0.0), scale=0.82)
        self.add(clk, badge, sc, route)
        self.add(always_redraw(lambda: route.vibrating_cochlea(clk.get_value() * 4.8, amp=0.048)))

        self.at("for the brainstem")
        hop_badge(self, badge, 2, run_time=0.6)

        oae_p = make_trace_panel((-5.8, -2.4, -2.85, -1.25), title="emission (fixed level)",
                                 title_color=SOUND_BLUE, border_color=SOUND_BLUE)
        oae_xs = np.linspace(0, 1, 60)
        oae_ys = 0.35 * np.exp(-((oae_xs - 0.55) / 0.14) ** 2) * np.sin(34 * oae_xs)
        oae_line = polyline_from(-5.55, -2.65, -2.05, 0.9, oae_ys, color=SOUND_BLUE, width=4.0)

        abr_p = make_trace_panel((-1.75, 4.15, -2.85, -1.25), title="averaged ABR",
                                 title_color=GOLD, border_color=GOLD)
        trk_x = 4.95
        trk_line = Line([trk_x, -2.75, 0], [trk_x, -1.35, 0], stroke_color=GRAY, stroke_width=6.0)
        l_loud = T("loud", size=24, color=TEXT).next_to([trk_x, -1.35, 0], RIGHT, buff=0.18)
        l_soft = T("soft", size=24, color=TEXT).next_to([trk_x, -2.75, 0], RIGHT, buff=0.18)

        lvl = ValueTracker(1.0)
        n_pts = 80
        xs = np.linspace(0, 1, n_pts)
        bg_noise = make_noise(n_pts, seed=42, amp=0.13)

        def _abr_live():
            lv = lvl.get_value()
            sig = abr_waveform(xs, level=0.0 if lv < 0.20 else lv)
            g = VGroup()
            g.add(polyline_from(-1.45, 3.85, -2.05, 0.62, bg_noise, color=CORAL, width=2.4, opacity=0.78))
            if lv >= 0.20:
                g.add(polyline_from(-1.45, 3.85, -2.05, 0.62, sig + bg_noise * 0.4, color=GOLD, width=4.4))
            return g

        def _marker():
            lv = np.clip(lvl.get_value(), 0.05, 1.0)
            y = -2.75 + lv * 1.40
            return Dot([trk_x, y, 0], radius=0.12, color=SOUND_BLUE, stroke_color=TEXT, stroke_width=2.5)

        self.play(FadeIn(oae_p), FadeIn(oae_line), FadeIn(abr_p), FadeIn(trk_line), FadeIn(l_loud), FadeIn(l_soft), run_time=0.6)
        self.add(always_redraw(_abr_live), always_redraw(_marker))

        self.at("lower the sound")
        self.play(lvl.animate.set_value(0.65), run_time=0.9)
        self.play(lvl.animate.set_value(0.32), run_time=0.9)

        self.at("threshold")
        self.play(lvl.animate.set_value(0.10), run_time=0.8)
        self.play(lvl.animate.set_value(0.30), run_time=0.7)
        th_lab = T("threshold", size=26, color=GOLD, weight=BOLD).move_to([trk_x - 0.1, -0.92, 0])
        self.play(FadeIn(th_lab), run_time=0.4)

        self.at("Later responses")
        hl1 = route.wave_in_canal(2.0, amp=0.25, color=SOUND_BLUE, width=5.0)
        hl3 = Dot(route.nerve_start, radius=0.15, color=GOLD)
        hl4 = route.nerve_dots(0.55, count=4, color=GOLD, radius=0.10)
        for m in (hl1, hl3, hl4):
            self.play(FadeIn(m), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ shared predict world
def build_predict_world():
    """Shared exact frame for S08ColPredict, S09Pause, and S10ColAnswer."""
    badge = level_badge(2)
    sc = scope_tag("schematic")
    route = HearingRoute(center=(-0.1, 0.45, 0.0), scale=0.82)

    oae_p = make_trace_panel((-5.85, -2.05, -2.85, -1.15), title="normal emission",
                             title_color=SOUND_BLUE, border_color=SOUND_BLUE)
    band = Rectangle(width=3.4, height=0.68, stroke_width=0, fill_color=SOUND_BLUE, fill_opacity=0.20).move_to([-3.95, -2.0, 0])
    band_lab = T("normal range", size=22, color=TEXT).move_to([-3.95, -2.56, 0])
    oxs = np.linspace(0, 1, 65)
    oys = 0.28 * np.exp(-((oxs - 0.55) / 0.14) ** 2) * np.sin(32 * oxs)
    oae_trace = polyline_from(-5.6, -2.3, -2.0, 0.85, oys, color=SOUND_BLUE, width=4.2)

    # Widen ABR panel slightly left and start traces after left label column (zero overlap!)
    abr_p = make_trace_panel((-1.55, 4.15, -2.85, -1.15), title="ABR",
                             title_color=GOLD, border_color=GOLD)
    axs = np.linspace(0, 1, 75)
    loud_t = polyline_from(0.25, 3.85, -1.62, 0.44, abr_waveform(axs, 0.92), color=GOLD, width=4.2)
    usual_t = polyline_from(0.25, 3.85, -2.42, 0.26, make_noise(75, seed=9, amp=0.16), color=CORAL, width=3.2)
    l_loud_t = T("loud", size=22, color=GOLD).move_to([-0.68, -1.60, 0])
    l_usual_t = T("usual\nthreshold", size=22, color=TEXT, line_spacing=0.85).move_to([-0.68, -2.38, 0])

    # Sound-level track raised cleanly above bottom-right safe zone
    tx = 4.95
    trk = Line([tx, -2.45, 0], [tx, -1.15, 0], stroke_color=GRAY, stroke_width=6.0)
    dash = DashedLine([tx - 0.28, -2.02, 0], [tx + 0.28, -2.02, 0], stroke_color=TEXT, stroke_width=3.0)
    obs = Dot([tx, -1.42, 0], radius=0.13, color=GOLD, stroke_color=TEXT, stroke_width=2.5)
    trk_loud = T("loud", size=22, color=TEXT).next_to([tx, -1.15, 0], RIGHT, buff=0.14)
    trk_soft = T("soft", size=22, color=TEXT).next_to([tx, -2.45, 0], RIGHT, buff=0.14)

    q_top = fit_text("Where might the problem be?", max_w=7.4, size=34, color=GOLD, weight=BOLD).move_to([0.45, 2.55, 0])

    world = VGroup(badge, sc, route, oae_p, band, band_lab, oae_trace,
                   abr_p, loud_t, usual_t, l_loud_t, l_usual_t, trk, dash, obs, trk_loud, trk_soft)
    world.route = route
    world.q_top = q_top
    world.obs = obs
    return world


class S08ColPredict(SpokenScene):
    def construct(self):
        world = build_predict_world()
        clk = make_clock(1.0)
        self.add(clk, world)
        # Keep the route gently active so no freeze while setting up the puzzle
        self.add(always_redraw(lambda: world.route.vibrating_cochlea(clk.get_value() * 4.2, amp=0.045, color=TEAL, width=4.6)))
        self.at("normal for its test sound")
        self.play(Indicate(world.route.cochlea_inner, color=TEAL, scale_factor=1.05), run_time=0.7)
        self.at("unusually loud")
        self.play(Indicate(world.obs, color=GOLD, scale_factor=1.25), run_time=0.7)
        self.at("Where might")
        self.play(FadeIn(world.q_top, shift=UP * 0.1), run_time=0.55)
        self.finish()


class S09Pause(PredictPause):
    SECONDS = 4.5
    QUESTION = "Where might the problem be?"
    RING_AT = (-6.12, -3.28, 0)

    def backdrop(self):
        return build_predict_world()

    def construct(self):
        world = self.backdrop()
        self.add(world, world.q_top)
        ring, run = countdown(self.SECONDS, center=self.RING_AT, radius=0.26)
        self.add(ring)
        self.play(run)
        self.finish()


class S10ColAnswer(SpokenScene):
    def construct(self):
        world = build_predict_world()
        clk = make_clock(1.0)
        self.add(clk, world, world.q_top)

        route = world.route
        dot_count = ValueTracker(4.0)

        self.play(FadeOut(world.q_top), run_time=0.4)

        def _ret_wave():
            return route.wave_in_canal(clk.get_value() * 4.5, amp=0.16, color=SOUND_BLUE, width=3.6)

        def _vib():
            return route.vibrating_cochlea(clk.get_value() * 4.6, amp=0.052, color=TEAL, width=4.6)

        def _dots():
            return route.nerve_dots(clk.get_value() * 0.42, count=int(round(dot_count.get_value())), color=GOLD, radius=0.088)

        self.add(always_redraw(_ret_wave), always_redraw(_vib), always_redraw(_dots))

        q1 = T("?", size=44, color=TEXT, weight=BOLD).move_to(route.cochlea_mid + UP * 1.38)
        q2 = T("?", size=44, color=TEXT, weight=BOLD).move_to(route.nerve_start + UP * 0.90)
        q3 = T("?", size=44, color=TEXT, weight=BOLD).move_to((route.nerve_start + route.nerve_end) / 2 + UP * 0.90)

        self.at("sensing hair cells")
        self.play(FadeIn(q1, shift=UP * 0.12), run_time=0.55)

        self.at("nerve contacts")
        self.play(FadeIn(q2, shift=UP * 0.12), run_time=0.55)

        self.at("nerve pathway")
        self.play(FadeIn(q3, shift=UP * 0.12), run_time=0.55)

        self.at("raise the brainstem threshold")
        self.play(dot_count.animate.set_value(1.0), run_time=1.4)
        self.finish()


class S11GradRecording(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        sc = scope_tag("schematic")
        clk = make_clock(1.0)
        self.add(clk, badge, sc)

        self.at("check the probe")
        hop_badge(self, badge, 3, run_time=0.6)

        y_mid = 0.25
        canal_top = Line([-5.4, y_mid + 0.66, 0], [-0.8, y_mid + 0.56, 0], stroke_color=GRAY, stroke_width=5.6)
        canal_bot = Line([-5.4, y_mid - 0.66, 0], [-0.8, y_mid - 0.56, 0], stroke_color=GRAY, stroke_width=5.6)
        eardrum = ArcBetweenPoints([-0.8, y_mid + 0.56, 0], [-0.8, y_mid - 0.56, 0], angle=-0.35, stroke_color=GRAY, stroke_width=5.6)
        probe = make_probe_icon([-4.85, y_mid, 0], height=1.18, color=GRAY)
        mid_cavity = RoundedRectangle(corner_radius=0.16, width=1.24, height=1.24,
                                      stroke_color=GRAY, stroke_width=3.6, fill_color=GRAY, fill_opacity=0.10).move_to([-0.18, y_mid, 0])

        c_center = np.array([1.60, y_mid, 0.0])
        pts_outer = spiral_points(c_center, r_inner=0.20, r_outer=0.92, turns=2.25, n=120)
        pts_mem = spiral_points(c_center, r_inner=0.16, r_outer=0.74, turns=2.2, n=120)
        cochlea_bg = Circle(radius=0.92, stroke_width=0, fill_color=GRAY, fill_opacity=0.10).move_to(c_center)
        cochlea_shell = VMobject(stroke_color=GRAY, stroke_width=6.4, fill_opacity=0)
        cochlea_shell.set_points_smoothly(pts_outer)
        cochlea_mem_base = VMobject(stroke_color=TEAL, stroke_width=3.6, stroke_opacity=0.85, fill_opacity=0)
        cochlea_mem_base.set_points_smoothly(pts_mem)
        neck = Line([0.44, y_mid, 0], pts_outer[0], stroke_color=GRAY, stroke_width=4.0, stroke_opacity=0.80)

        in_arr = make_direction_arrow([-4.05, y_mid + 0.88, 0], [-3.05, y_mid + 0.88, 0], color=SOUND_BLUE, stroke=3.4, tip_len=0.16)
        out_arr = make_direction_arrow([-3.05, y_mid - 0.88, 0], [-4.05, y_mid - 0.88, 0], color=SOUND_BLUE, stroke=3.0, tip_len=0.15)

        ro_panel = make_trace_panel((-5.4, 0.8, -2.92, -1.60), title="microphone readout",
                                    title_color=SOUND_BLUE, border_color=SOUND_BLUE)

        bar_x = 3.55
        bar_bot = -0.95
        bar_max_h = 2.25
        intended_y = bar_bot + 0.78 * bar_max_h
        bar_bg = Rectangle(width=0.62, height=bar_max_h, stroke_color=GRAY, stroke_width=3.0,
                           fill_color=BG, fill_opacity=0.85).move_to([bar_x, bar_bot + bar_max_h / 2, 0])
        intended_line = DashedLine([bar_x - 0.58, intended_y, 0], [bar_x + 0.58, intended_y, 0],
                                   stroke_color=TEXT, stroke_width=3.2)
        intended_lab = T("intended level", size=24, color=TEXT).next_to(intended_line, RIGHT, buff=0.14)

        lvl = ValueTracker(0.15)
        lvl_bad = ValueTracker(0.0)
        plug_in = ValueTracker(0.0)
        fluid_in = ValueTracker(0.0)
        plug_x = -2.65
        plug_half_w = 0.42

        def _atten():
            return 1.0 - 0.72 * max(plug_in.get_value(), fluid_in.get_value())

        def _bar_fill():
            h = max(0.08, lvl.get_value() * bar_max_h)
            col = CORAL if lvl_bad.get_value() > 0.5 else SOUND_BLUE
            r = Rectangle(width=0.54, height=h, stroke_width=0, fill_color=col, fill_opacity=0.88)
            r.move_to([bar_x, bar_bot + h / 2, 0])
            return r

        def _in_wave():
            atten = _atten()
            plug_v = plug_in.get_value()
            xs = np.linspace(-4.25, -0.92, 68)
            pts = []
            for x in xs:
                # Full amplitude before the obstruction; visibly weakened past it
                if x > plug_x:
                    local_a = 1.0 - 0.74 * plug_v
                else:
                    local_a = 1.0
                y = y_mid + 0.17 + 0.24 * local_a * np.sin(2.9 * (x + 4.25) - clk.get_value() * 5.0)
                pts.append(np.array([x, y, 0.0]))
            m_before = VMobject(stroke_color=SOUND_BLUE, stroke_width=4.4, stroke_opacity=0.95, fill_opacity=0)
            m_after = VMobject(stroke_color=SOUND_BLUE, stroke_width=4.4 - 1.2 * plug_v,
                               stroke_opacity=0.45 + 0.50 * (1.0 - plug_v), fill_opacity=0)
            pts_b = [p for p in pts if p[0] <= plug_x]
            pts_a = [p for p in pts if p[0] >= plug_x]
            if plug_v > 0.05 and len(pts_b) >= 2 and len(pts_a) >= 2:
                m_before.set_points_as_corners(pts_b)
                m_after.set_points_as_corners(pts_a)
                return VGroup(m_before, m_after)
            # No plug: fluid weakens the wave inside the middle ear, returning wave & readout
            m_all = VMobject(stroke_color=SOUND_BLUE, stroke_width=4.4, stroke_opacity=0.48 + 0.48 * atten, fill_opacity=0)
            m_all.set_points_as_corners(pts)
            return m_all

        def _emit_wave():
            atten = _atten()
            xs = np.linspace(-4.25, -0.92, 64)
            pts = [
                np.array([x, y_mid - 0.20 + 0.15 * atten * np.sin(3.4 * (x + 4.25) + clk.get_value() * 5.0), 0.0])
                for x in xs
            ]
            m = VMobject(stroke_color=SOUND_BLUE, stroke_width=3.2 * (0.6 + 0.4 * atten),
                         stroke_opacity=0.38 + 0.52 * atten, fill_opacity=0)
            m.set_points_as_corners(pts)
            return m

        def _coch_vib():
            atten = _atten()
            pts0 = cochlea_mem_base.get_points()
            n = 80
            out = []
            for i in range(n):
                u = i / (n - 1)
                idx = min(len(pts0) - 1, int(u * (len(pts0) - 1)))
                p = pts0[idx]
                d = p - c_center
                dist = np.linalg.norm(d[:2])
                if dist > 1e-5:
                    unit = d / dist
                    env = np.sin(np.pi * np.clip(u, 0.0, 1.0))
                    disp = (0.018 + 0.036 * atten) * env * np.sin(18.0 * u - clk.get_value() * 5.2)
                    out.append(p + unit * disp)
                else:
                    out.append(p)
            m = VMobject(stroke_color=TEAL, stroke_width=4.0, fill_opacity=0)
            m.set_points_as_corners(out)
            return m

        def _oae_trace():
            atten = _atten()
            x0, x1, y0, y1 = ro_panel.box
            yc = (y0 + y1) / 2
            xs = np.linspace(x0 + 0.25, x1 - 0.25, 80)
            us = (xs - (x0 + 0.25)) / (x1 - x0 - 0.5)
            ys = [
                yc + atten * (
                    0.42 * np.exp(-((u - 0.20) / 0.06) ** 2) * np.sin(42 * u)
                    + 0.25 * np.exp(-((u - 0.62) / 0.14) ** 2) * np.sin(36 * u)
                )
                for u in us
            ]
            m = VMobject(stroke_color=SOUND_BLUE, stroke_width=3.8, stroke_opacity=0.45 + 0.55 * atten, fill_opacity=0)
            m.set_points_as_corners([np.array([x, y, 0.0]) for x, y in zip(xs, ys)])
            return m

        def _obstruction():
            g = VGroup()
            pv = plug_in.get_value()
            if pv > 0.03:
                plug = RoundedRectangle(corner_radius=0.18, width=plug_half_w * 2, height=1.08,
                                        stroke_color=CORAL, stroke_width=3.2,
                                        stroke_opacity=pv, fill_color=CORAL, fill_opacity=0.72 * pv)
                plug.move_to([plug_x, y_mid, 0])
                g.add(plug)
            fv = fluid_in.get_value()
            if fv > 0.03:
                fh = 1.14 * fv
                fl = Rectangle(width=1.12, height=fh, stroke_color=CORAL, stroke_width=2.5,
                               fill_color=CORAL, fill_opacity=0.60)
                fl.move_to([-0.18, y_mid - 0.58 + fh / 2, 0])
                g.add(fl)
            return g

        probe_group = VGroup(
            cochlea_bg, canal_top, canal_bot, eardrum, mid_cavity, neck, cochlea_shell,
            probe, in_arr, out_arr, ro_panel, bar_bg, intended_line, intended_lab
        )
        self.play(FadeIn(probe_group), run_time=0.45)
        w_in_mob = always_redraw(_in_wave)
        w_em_mob = always_redraw(_emit_wave)
        c_mob = always_redraw(_coch_vib)
        ro_mob = always_redraw(_oae_trace)
        b_mob = always_redraw(_bar_fill)
        o_mob = always_redraw(_obstruction)
        self.add(c_mob, w_in_mob, w_em_mob, ro_mob, b_mob, o_mob)

        self.play(lvl.animate.set_value(0.78), run_time=1.0, rate_func=linear)
        chk_lab = T("check sound level", size=24, color=CORAL, weight=BOLD).move_to([bar_x + 0.15, -1.55, 0])

        self.at("weak sound")
        self.play(lvl.animate.set_value(0.42), lvl_bad.animate.set_value(1.0), FadeIn(chk_lab), run_time=0.9)
        self.play(lvl.animate.set_value(0.78), lvl_bad.animate.set_value(0.0), FadeOut(chk_lab), run_time=0.7)

        self.at("blocked canal")
        self.play(plug_in.animate.set_value(1.0), run_time=0.35)

        self.at("middle ear fluid")
        self.play(plug_in.animate.set_value(0.0), fluid_in.animate.set_value(1.0), run_time=0.65)

        # ---- Beat 2: Two stacked stationary GOLD ABR traces aligning, then disagreeing
        self.at("Repeated brainstem")
        self.remove(c_mob, w_in_mob, w_em_mob, ro_mob, b_mob, o_mob)
        self.play(FadeOut(probe_group), run_time=0.35)

        p1 = make_trace_panel((-5.6, 5.6, -2.25, 1.35), title="repeat ABR recordings",
                              title_color=GOLD, border_color=GOLD)
        axs = np.linspace(0, 1, 90)
        t_good1 = polyline_from(-5.1, 5.1, 0.38, 0.62, abr_waveform(axs, 0.90), color=GOLD, width=4.6)
        t_good2 = polyline_from(-5.1, 5.1, -1.05, 0.62, abr_waveform(axs, 0.88), color=GOLD, width=4.6)
        cm = Line([-5.1, -1.95, 0], [-5.1, 1.05, 0], stroke_color=SOUND_BLUE, stroke_width=4.0)
        align_lines = VGroup(*[
            DashedLine([-5.1 + p * 10.2, -1.6, 0], [-5.1 + p * 10.2, 0.95, 0], stroke_color=TEXT, stroke_width=2.2, stroke_opacity=0.6)
            for p in (0.20, 0.39, 0.60)
        ])
        self.play(FadeIn(p1), FadeIn(cm), FadeIn(t_good1), FadeIn(t_good2), FadeIn(align_lines), run_time=0.75)

        self.at("If they disagree")
        t_bad2 = polyline_from(-5.1, 5.1, -1.05, 0.62, abr_waveform(axs, 0.82, latency_shift=0.14), color=GOLD, width=4.2)
        t_corr = polyline_from(-5.1, 5.1, -1.05, 0.62, make_noise(90, seed=19, amp=0.32), color=CORAL, width=3.4)
        noise_lab = T("check for electrical noise", size=28, color=CORAL, weight=BOLD).move_to([0.0, -2.75, 0])
        self.play(FadeOut(align_lines), Transform(t_good2, t_bad2), FadeIn(t_corr), FadeIn(noise_lab), run_time=0.8)
        self.finish()


class S12GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        sc = scope_tag("schematic")
        clk = make_clock(1.0)
        self.add(clk, badge, sc)

        n_fib = 7
        ys_top = np.linspace(-1.75, 1.35, n_fib)
        lost_idx = {1, 3, 4, 6}
        fibers = VGroup()
        contacts = VGroup()
        for yt in ys_top:
            fibers.add(Line([-4.45, yt, 0], [-1.05, -0.20, 0], stroke_color=GRAY, stroke_width=4.4))
            contacts.add(Dot([-4.45, yt, 0], radius=0.13, color=GOLD, stroke_color=TEXT, stroke_width=2.0))
        fan_lab = T("nerve fibers", size=28, color=TEXT).move_to([-2.75, -2.35, 0])

        abr_p = make_trace_panel((0.35, 5.85, -2.05, 1.45), title="nerve response",
                                 title_color=GOLD, border_color=GOLD)
        axs = np.linspace(0, 1, 80)
        ref_curve = polyline_from(0.75, 5.45, -0.35, 1.0, abr_waveform(axs, 0.92), color=GOLD, width=2.8, opacity=0.45)
        ref_dash = DashedVMobject(ref_curve, num_dashes=26, color=GOLD)
        peak_scale = ValueTracker(1.0)

        def _live_abr():
            ys = abr_waveform(axs, 0.92)
            early_env = np.exp(-((axs - 0.20) / 0.08) ** 2)
            ys_mod = ys * (1.0 - (1.0 - peak_scale.get_value()) * early_env)
            return polyline_from(0.75, 5.45, -0.35, 1.0, ys_mod, color=GOLD, width=4.8)

        th_note = T("threshold: normal range", size=24, color=TEXT).move_to([3.1, -2.52, 0])
        active_set = [True] * n_fib
        loud_mode = ValueTracker(0.0)

        def _dots():
            g = VGroup()
            for i in range(n_fib):
                if not active_set[i]:
                    continue
                if loud_mode.get_value() < 0.5 and i not in (0, 2, 5):
                    continue
                u = (clk.get_value() * 0.62 + i * 0.11) % 1.0
                g.add(Dot(fibers[i].point_from_proportion(u), radius=0.095, color=GOLD))
            return g

        self.add(fibers, contacts, fan_lab, abr_p, ref_dash, th_note)
        self.add(always_redraw(_live_abr), always_redraw(_dots))

        self.at("lost")
        anims = []
        for i in lost_idx:
            active_set[i] = False
            anims.extend([fibers[i].animate.set_opacity(0.16), contacts[i].animate.set_opacity(0.16)])
        self.play(*anims, run_time=1.0)

        self.at("louder sounds")
        self.play(loud_mode.animate.set_value(1.0), peak_scale.animate.set_value(0.42), run_time=1.6, rate_func=smooth)
        self.finish()


class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        sc = scope_tag("schematic")
        clk = make_clock(1.0)
        route = HearingRoute(center=(0.0, 0.45, 0.0), scale=0.88)
        self.add(clk, badge, sc, route)
        self.add(always_redraw(lambda: route.wave_in_canal(clk.get_value() * 4.8, amp=0.24)))
        self.add(always_redraw(lambda: route.vibrating_cochlea(clk.get_value() * 5.2, amp=0.062)))
        self.add(always_redraw(lambda: route.nerve_dots(clk.get_value() * 0.42, count=4)))

        xs = np.linspace(-3.8, -1.8, 40)
        amp_wave = VMobject(stroke_color=TEAL, stroke_width=4.8, fill_opacity=0).set_points_as_corners(
            [np.array([x, -1.75 + 0.32 * np.sin(5.0 * x), 0.0]) for x in xs]
        )
        ic1 = VGroup(amp_wave, T("cochlear amplification", size=28, color=TEAL, weight=BOLD).move_to([-2.8, -2.52, 0]))

        axs = np.linspace(0, 1, 50)
        ref = DashedVMobject(polyline_from(1.8, 3.8, -1.75, 0.58, abr_waveform(axs, 0.92), color=GOLD, width=2.8), num_dashes=18, color=GOLD)
        shrunk = polyline_from(1.8, 3.8, -1.75, 0.58, abr_waveform(axs, 0.48), color=GOLD, width=4.2)
        ic2 = VGroup(ref, shrunk, T("hidden hearing loss", size=28, color=GOLD, weight=BOLD).move_to([2.8, -2.52, 0]))

        self.at("cochlear amplification")
        self.play(FadeIn(ic1, shift=UP * 0.12), run_time=0.55)

        self.at("hidden hearing loss")
        self.play(FadeIn(ic2, shift=UP * 0.12), run_time=0.55)
        self.finish()


class S14Close(SpokenScene):
    def construct(self):
        sc = scope_tag("schematic")
        badge = level_badge(3)
        clk = make_clock(1.0)
        route = HearingRoute(center=(3.95, -0.30, 0.0), scale=0.44, show_brainstem_label=False)
        self.add(clk, sc, badge, route)
        self.add(always_redraw(lambda: route.wave_in_canal(clk.get_value() * 4.5, amp=0.22)))
        self.add(always_redraw(lambda: route.vibrating_cochlea(clk.get_value() * 5.0, amp=0.06)))
        self.add(always_redraw(lambda: route.nerve_dots(clk.get_value() * 0.42, count=4)))

        # Wider text_w=5.65 so every rung title fits natively at >= 22 pt without shrinking!
        lad = HopLadder([
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ], here=3, x=-5.92, y_bottom=-2.45, spacing=1.35, text_w=5.65, hex_h=0.60,
           level_size=22, title_size=22, note_size=22)

        self.at("cochlear")
        self.play(ReplacementTransform(badge, lad), run_time=0.55)
        self.play(FadeIn(lad.fill(0, "Check the steps of hearing")), run_time=0.4)

        self.at("tests")
        self.play(FadeIn(lad.fill(1, "Measure motion, sound, and electricity")), run_time=0.4)

        self.at("at")
        self.play(FadeIn(lad.fill(2, "Compare tests to locate a problem")), run_time=0.4)

        self.at("stages")
        self.play(FadeIn(lad.fill(3, "Check recordings and their limits")), run_time=0.4)

        p_probe = Dot(route.canal_left + RIGHT * 0.16, radius=0.13, color=SOUND_BLUE)
        l_probe = T("emission", size=24, color=SOUND_BLUE).next_to(p_probe, UP, buff=0.38)
        p_laser = Dot(route.cochlea_mid + UP * 0.78, radius=0.13, color=WHITE)
        l_laser = T("motion", size=24, color=TEAL).next_to(p_laser, UP, buff=0.12)
        p_abr = Dot(route.bs_mid + UP * 0.58, radius=0.13, color=GOLD)
        l_abr = T("ABR", size=24, color=GOLD).next_to(p_abr, UP, buff=0.12)

        self.play(FadeIn(p_laser), FadeIn(l_laser), FadeIn(p_probe), FadeIn(l_probe), FadeIn(p_abr), FadeIn(l_abr),
                  run_time=0.6)
        self.finish()


class S15End(EndCard):
    LINE = "Cochlear function tests check hearing at several stages,\nbecause no single response shows every step."
