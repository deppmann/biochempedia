# ==============================================================================
# COLOUR MAP (one colour per concept, kept across the whole film)
#   GRAY   = GREY       : ordinary unlabeled atoms / molecules (carbon-12, sugar)
#   TAG    = GOLD       : isotope tag / labeled atoms and molecules (C-14, C-13)
#   COMP_A = BLUE       : compound A outline
#   COMP_B = "#9B72CF"  : compound B outline (purple, distinct from blue/gold/teal)
#   PASS   = GREEN      : passing control or confirmed identity
#   WARN   = RED        : failure or warning ("check background")
#   INK    = TEXT       : main labels, structural outlines, radiation tick
#
# CARRIED WORLD
#   A schematic petri dish of four rounded cells with a sugar-carbon feed path
#   entering from the left and a schematic detector arch above when detecting.
#   Rebuilt cleanly in each scene that returns to the cells so the world carries.
#
# WHAT CHANGES IN EACH SPOKEN SCENE (computed / animated from the script)
#   s00_g7_hook       : GRAY sugar-carbon dots stream into the dish and mix with
#                       identical moving GRAY dots inside cells (fixed RNG seed);
#                       GOLD '?' chip pops in on the question.
#   s02_g7_analogy    : Dish shrinks left while identical GRAY boxes roll on a
#                       conveyor belt; one batch gets GOLD marks. Belt fades,
#                       dish returns large with equal-size GRAY and GOLD dots
#                       entering cells; detector arch flashes GOLD over GOLD dots.
#   s03_hs_kinds      : Hex hops 0->1. C-14 GOLD dot emits a WHITE radiation tick
#                       that increments a live counter 0->1 as dot becomes neutral
#                       outline; equal-size C-13 GOLD & C-12 GRAY dots enter mass
#                       spec and separate into two computed Gaussian peaks; C-13
#                       moves into a sugar chip heading toward the dish.
#   s04_hs_pulse      : Dish receives GOLD sugar pulse then switches to GRAY;
#                       moving GOLD dots inside persist. Samples t1, t2 drop into
#                       "stop reactions" vials and freeze while dish keeps moving.
#                       A (BLUE) and B (PURPLE) separate into the mass spec and
#                       report GOLD dots (t1: A high, B low; t2: both hold GOLD).
#   s05_hs_uses       : Three small schematic objects appear per clause: monitor
#                       with pulsing GOLD uptake, potted plant with rising GOLD
#                       dots, filter vial with GOLD drug dot docking in pocket.
#   s06_col_fraction  : Hex hops 1->2. Pools A (BLUE) and B (PURPLE) pass through
#                       mass spec readouts (tagged/total carbon); B swells to a
#                       large mostly-GRAY pool (16 GOLD, 64 GRAY); formula builds.
#   s07_col_predict   : Two equal-sized count cards count up to 40/100 (A, BLUE)
#                       and 100/1,000 (B, PURPLE); shared unit + question held.
#   s09_col_answer    : Cards become equal-length bars filled by ValueTrackers to
#                       40% (A) and 10% (B) with live equations; B's raw 100
#                       flashes; bracket marks 40% ÷ 10% = 4×.
#   s10_grad_controls : Hex hops 2->3. Ordinary-sugar control dish->mass spec
#                       grows a low bar to natural background (GREEN check), then
#                       a taller RED-outlined "check background" bar. Known-
#                       fraction vial yields matching expected/measured bars.
#   s11_grad_limits   : Sugar breaks into a gray blur cloud; GOLD appears in A
#                       and B; "known compound" checks match (GREEN). Enzyme
#                       comparison shows GOLD sugar moving slower than GRAY.
#                       Radioactive dot bar shrinks by exponential decay.
#   s12_grad_enabled  : Three small schematic objects appear per clause: algae
#                       flask with product spots, paired phage panels (DNA inside
#                       vs coat outside), cell replacing GRAY blocks with mix.
#   s13_close         : Mini badge expands to full HopLadder (here=3); four rungs
#                       fill on cue. Dish returns calm at right with one GOLD dot
#                       moving into a cell compound under a flashing detector arch.
# ==============================================================================
from bp_parts import *
from bp_ladder import HopLadder

# Concept palette
GRAY = GREY
TAG = GOLD
COMP_A = BLUE
COMP_B = "#9B72CF"
PASS = GREEN
WARN = RED
INK = TEXT

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ shared helpers
def _rng(seed):
    return np.random.default_rng(seed)


def make_dish(center=(0.0, -0.2, 0.0), radius=2.3, cell_color=TEXT, fill_opacity=0.10):
    """Schematic petri dish with four rounded cells inside."""
    c = np.array(center, dtype=float)
    rim = Circle(radius=radius, stroke_color=cell_color, stroke_width=4.2,
                 fill_color=cell_color, fill_opacity=fill_opacity).move_to(c)
    inner = Circle(radius=radius * 0.92, stroke_color=GRAY, stroke_width=2.0,
                   stroke_opacity=0.65, fill_opacity=0).move_to(c)
    # 4 rounded cell blobs arranged comfortably inside the dish
    cell_offsets = [(-0.42, 0.38), (0.42, 0.34), (-0.38, -0.40), (0.40, -0.36)]
    cells = VGroup()
    for ox, oy in cell_offsets:
        cell = RoundedRectangle(
            corner_radius=radius * 0.24,
            width=radius * 0.68,
            height=radius * 0.56,
            stroke_color=cell_color,
            stroke_width=2.8,
            stroke_opacity=0.92,
            fill_color=cell_color,
            fill_opacity=0.12,
        ).move_to(c + np.array([ox * radius, oy * radius, 0.0]))
        cells.add(cell)
    g = VGroup(rim, inner, cells)
    g.rim = rim
    g.cells = cells
    g.center_pt = c
    g.radius = radius
    return g


def make_detector_arch(dish, color=TAG):
    """Schematic arch hovering over the dish that can flash GOLD."""
    r = dish.radius
    c = dish.rim.get_center()
    arch_r = r * 0.78
    arch = Arc(radius=arch_r, start_angle=0.18 * PI, angle=0.64 * PI,
               arc_center=c + UP * (r * 0.48), stroke_color=GRAY, stroke_width=5.5)
    left_post = Line(arch.get_start(), arch.get_start() + DOWN * (r * 0.22),
                     stroke_color=GRAY, stroke_width=4.0)
    right_post = Line(arch.get_end(), arch.get_end() + DOWN * (r * 0.22),
                      stroke_color=GRAY, stroke_width=4.0)
    lbl = T("detector", 24, GRAY).next_to(arch, UP, buff=0.12)
    g = VGroup(arch, left_post, right_post, lbl)
    g.arch = arch
    g.lbl = lbl
    g.tag_color = color
    return g


def make_mass_spec(center=(0.0, 0.0, 0.0), width=2.5, height=1.2, label_size=24):
    """Reusable schematic mass spectrometer box."""
    box = RoundedRectangle(corner_radius=0.14, width=width, height=height,
                           stroke_color=TEXT, stroke_width=2.8,
                           fill_color=BG, fill_opacity=0.95).move_to(center)
    lbl = T("mass\nspectrometer", label_size, TEXT, line_spacing=0.85).move_to(box)
    g = VGroup(box, lbl)
    g.box = box
    g.lbl = lbl
    return g


def make_check(center=(0, 0, 0), size=0.35, color=PASS):
    """Crisp vector checkmark (no font glyph issues)."""
    c = np.array(center, dtype=float)
    pts = [c + np.array([-size * 0.6, 0.0, 0]),
           c + np.array([-size * 0.15, -size * 0.45, 0]),
           c + np.array([size * 0.65, size * 0.5, 0])]
    m = VMobject(stroke_color=color, stroke_width=5.5)
    m.set_points_as_corners(pts)
    m.set_cap_style(CapStyleType.ROUND)
    m.joint_type = LineJointType.ROUND
    return m


def make_bounded_dots(n, dish, color=GRAY, radius=0.075, seed=7, speed=0.65):
    """Dots inside the dish that move smoothly with bounded velocity (computed walk)."""
    rng = _rng(seed)
    c = dish.rim.get_center()
    max_r = dish.radius * 0.78
    dots = VGroup()
    state = []
    for _ in range(n):
        ang = rng.uniform(0, TAU)
        dist = rng.uniform(0.15, 0.92) * max_r
        pos = c + np.array([np.cos(ang) * dist, np.sin(ang) * dist, 0.0])
        vang = rng.uniform(0, TAU)
        vel = np.array([np.cos(vang) * speed, np.sin(vang) * speed, 0.0])
        d = Dot(pos, radius=radius, color=color, fill_opacity=1.0)
        dots.add(d)
        state.append([vel, rng.uniform(0, TAU)])
    dots._motion_state = state
    dots._active = True

    def updater(grp, dt):
        if not grp._active:
            return
        center_now = dish.rim.get_center()
        r_lim = (dish.rim.width / 2.0) * 0.78
        for d, st in zip(grp, grp._motion_state):
            vel, phase = st
            phase += dt * 1.4
            # Smooth turning so dots wander inside cells
            turn = np.array([-np.sin(phase) * 0.12, np.cos(phase) * 0.12, 0.0]) * dt
            vel = vel + turn
            sp = np.linalg.norm(vel)
            if sp > 1e-6:
                vel = vel / sp * speed
            p = d.get_center() + vel * dt
            rel = p - center_now
            dist = np.linalg.norm(rel)
            if dist > r_lim:
                normal = rel / dist
                p = center_now + normal * (r_lim - 0.02)
                vel = vel - 2 * np.dot(vel, normal) * normal
            st[0] = vel
            st[1] = phase
            d.move_to(p)

    dots.add_updater(updater)
    return dots


def make_stream_dots(n, start_pt, end_pt, color=GRAY, radius=0.075, speed=1.4, spread=0.12, seed=11):
    """Dots flowing repeatedly along a segment from start_pt to end_pt."""
    rng = _rng(seed)
    s = np.array(start_pt, dtype=float)
    e = np.array(end_pt, dtype=float)
    vec = e - s
    length = np.linalg.norm(vec)
    perp = np.array([-vec[1], vec[0], 0.0]) / max(length, 1e-6)
    dots = VGroup()
    meta = []
    for i in range(n):
        t0 = i / max(n, 1)
        off = rng.uniform(-spread, spread)
        p = s + vec * t0 + perp * off
        d = Dot(p, radius=radius, color=color, fill_opacity=1.0)
        dots.add(d)
        meta.append([t0, off])
    dots._color_fn = None

    def updater(grp, dt):
        step = (speed * dt) / max(length, 1e-6)
        for d, m in zip(grp, meta):
            m[0] = (m[0] + step) % 1.0
            d.move_to(s + vec * m[0] + perp * m[1])
            if grp._color_fn is not None:
                d.set_color(grp._color_fn(m[0]))

    dots.add_updater(updater)
    return dots


def level_badge(level_index):
    """Mini hop ladder in top-left safe box: x -6.3..-3.6, y 1.7..3.5.
    Four rungs, simplest at bottom; Hex stands on level_index; name in GOLD bold 32."""
    x_ladder = -5.75
    half = 0.24
    y_bot = 1.98
    spacing = 0.42
    top = y_bot + 3 * spacing
    rails = VGroup(*[
        Line([x_ladder + s * half, y_bot - 0.14, 0], [x_ladder + s * half, top + 0.24, 0],
             color=TEXT, stroke_width=2.8)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x_ladder - half, y_bot + i * spacing, 0],
             [x_ladder + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=3.6)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True
    gold_rung = Line([x_ladder - half * 0.85, y_bot + level_index * spacing, 0],
                     [x_ladder + half * 0.85, y_bot + level_index * spacing, 0],
                     color=GOLD, stroke_width=4.2)
    gold_rung.layout_ok = True
    hexm = hex_mascot(0.36)
    hexm.move_to([x_ladder, y_bot + level_index * spacing + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True
    name = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    name.move_to([x_ladder + half + 0.22, (y_bot + top) / 2, 0], aligned_edge=LEFT)
    g = VGroup(rails, rungs, gold_rung, hexm, name)
    g.rails = rails
    g.rungs = rungs
    g.gold_rung = gold_rung
    g.hex = hexm
    g.level_name = name
    g.x_ladder = x_ladder
    g.y_bot = y_bot
    g.spacing = spacing
    g.half = half
    return g


def badge_hop(scene, badge, new_level_index, run_time=0.6):
    """Hex arcs up one rung, gold bar slides up, level name swaps cleanly, brief pulse."""
    target_y = badge.y_bot + new_level_index * badge.spacing
    new_stand = np.array([badge.x_ladder, target_y + badge.hex.height / 2 + 0.03, 0])
    old_name = badge.level_name
    new_name = T(LEVEL_NAMES[new_level_index], size=32, color=GOLD, weight=BOLD)
    new_name.move_to(old_name.get_left(), aligned_edge=LEFT)
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(new_stand),
        badge.gold_rung.animate.move_to([badge.x_ladder, target_y, 0]),
        FadeOut(old_name, run_time=run_time * 0.45),
        run_time=run_time * 0.55,
    )
    badge.remove(old_name)
    scene.remove(old_name)
    scene.play(FadeIn(new_name, run_time=run_time * 0.45))
    badge.add(new_name)
    badge.level_name = new_name
    scene.play(badge.animate.scale(1.16), rate_func=there_and_back, run_time=0.2)


def make_dot_pool(center, radius_w, radius_h, n_gold, n_gray, color, label_text, seed=21, dot_r=0.072):
    """A compound pool outline containing moving GOLD and GRAY dots."""
    rng = _rng(seed)
    c = np.array(center, dtype=float)
    frame = RoundedRectangle(corner_radius=0.22, width=radius_w * 2, height=radius_h * 2,
                             stroke_color=color, stroke_width=3.6,
                             fill_color=color, fill_opacity=0.14).move_to(c)
    lbl = T(label_text, 28, color, weight=BOLD).next_to(frame, UP, buff=0.14)
    dots = VGroup()
    state = []
    colors = [TAG] * n_gold + [GRAY] * n_gray
    rng.shuffle(colors)
    for col in colors:
        px = rng.uniform(-radius_w * 0.80, radius_w * 0.80)
        py = rng.uniform(-radius_h * 0.80, radius_h * 0.80)
        d = Dot(c + np.array([px, py, 0]), radius=dot_r, color=col)
        dots.add(d)
        ang = rng.uniform(0, TAU)
        state.append([np.array([np.cos(ang), np.sin(ang), 0.0]) * 0.28, rng.uniform(0, TAU)])
    dots._active = True

    def updater(grp, dt):
        if not grp._active:
            return
        cc = frame.get_center()
        hw = frame.width / 2 - dot_r - 0.10
        hh = frame.height / 2 - dot_r - 0.10
        for d, st in zip(grp, state):
            vel, ph = st
            ph += dt * 1.2
            p = d.get_center() + vel * dt
            rel = p - cc
            if abs(rel[0]) > hw:
                vel[0] *= -1
                rel[0] = np.clip(rel[0], -hw, hw)
            if abs(rel[1]) > hh:
                vel[1] *= -1
                rel[1] = np.clip(rel[1], -hh, hh)
            st[0] = vel
            st[1] = ph
            d.move_to(cc + rel)

    dots.add_updater(updater)
    g = VGroup(frame, lbl, dots)
    g.frame = frame
    g.lbl = lbl
    g.dots = dots
    return g


# ------------------------------------------------------------------ S00: Hook
class S00G7Hook(SpokenScene):
    def construct(self):
        dish = make_dish(center=(-0.4, -0.05, 0.0), radius=2.55)
        dish_dots = make_bounded_dots(26, dish, color=GRAY, radius=0.082, seed=7, speed=0.58)
        stream_line = Line([-5.8, 0.05, 0], dish.rim.get_left() + RIGHT * 0.2,
                           stroke_color=GRAY, stroke_width=2.5, stroke_opacity=0.45)
        sugar_lbl = T("sugar", 28, GRAY).move_to([-4.6, 0.55, 0])
        stream_dots = make_stream_dots(7, [-5.8, 0.05, 0], dish.rim.get_left() + RIGHT * 0.25,
                                       color=GRAY, radius=0.082, speed=1.35, spread=0.14, seed=11)
        cells_lbl = T("cells", 28, TEXT).next_to(dish.rim, DOWN, buff=0.18)
        tag = scope_tag("schematic")

        self.add(tag, stream_line, dish, dish_dots, stream_dots, sugar_lbl, cells_lbl)
        self.at("how can scientists follow")
        q_chip = RoundedRectangle(corner_radius=0.18, width=1.15, height=1.15,
                                  stroke_color=TAG, stroke_width=3.8,
                                  fill_color=TAG, fill_opacity=0.16).move_to([3.65, 0.25, 0])
        q_txt = T("?", 64, TAG, weight=BOLD).move_to(q_chip)
        q_grp = VGroup(q_chip, q_txt)
        self.play(FadeIn(q_grp, scale=0.75), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S01: Title Card
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Isotope Tracers, From Tagged Atoms to Controls"


# ------------------------------------------------------------------ S02: Grade 7 Analogy
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")

        # Start with the opening dish large
        dish = make_dish(center=(-0.2, -0.15, 0.0), radius=2.25)
        dish_dots = make_bounded_dots(18, dish, color=GRAY, radius=0.075, seed=13, speed=0.52)
        self.add(badge, tag, dish, dish_dots)

        # Slide dish left and build schematic conveyor belt at right
        belt_y = -0.35
        belt_left, belt_right = -1.6, 5.6
        belt_track = RoundedRectangle(
            corner_radius=0.22, width=belt_right - belt_left, height=0.44,
            stroke_color=TEXT, stroke_width=2.8, fill_color=GRAY, fill_opacity=0.18
        ).move_to([(belt_left + belt_right) / 2, belt_y, 0])
        rollers = VGroup(*[
            Circle(radius=0.14, stroke_color=TEXT, stroke_width=2.2, fill_color=BG, fill_opacity=1)
            .move_to([x, belt_y, 0])
            for x in np.linspace(belt_left + 0.35, belt_right - 0.35, 6)
        ])
        belt_lbl = T("one batch tagged", 26, TAG).move_to([(belt_left + belt_right) / 2, belt_y - 0.72, 0])

        # Identical GRAY boxes moving along the belt
        n_boxes = 8
        boxes = VGroup()
        box_marks = []
        box_span = belt_right - belt_left + 1.2
        tagged_indices = {2, 3, 4}
        for i in range(n_boxes):
            b = RoundedRectangle(corner_radius=0.07, width=0.68, height=0.62,
                                 stroke_color=GRAY, stroke_width=2.6,
                                 fill_color=GRAY, fill_opacity=0.22)
            mark = Dot(radius=0.11, color=TAG).move_to(b.get_center()).set_opacity(0)
            grp = VGroup(b, mark)
            grp._phase = i / n_boxes
            grp.move_to([belt_left - 0.4 + grp._phase * box_span, belt_y + 0.56, 0])
            boxes.add(grp)
            box_marks.append(mark)

        def move_boxes(grp, dt):
            for bx in grp:
                bx._phase = (bx._phase + dt * 0.14) % 1.0
                x = belt_left - 0.4 + bx._phase * box_span
                bx.move_to([x, belt_y + 0.56, 0])

        boxes.add_updater(move_boxes)

        self.play(
            dish.animate.scale(0.55).move_to([-4.35, -0.45, 0]),
            FadeIn(belt_track), FadeIn(rollers), FadeIn(boxes),
            run_time=1.0,
        )

        # Tag one batch with GOLD tracking marks
        self.at("tracking tags on one batch")
        self.play(
            *[box_marks[i].animate.set_opacity(1.0) for i in tagged_indices],
            *[boxes[i][0].animate.set_stroke(TAG, 3.0) for i in tagged_indices],
            FadeIn(belt_lbl),
            run_time=0.6,
        )

        # Belt fades, dish returns large with GRAY + GOLD equal-size dots
        self.at("slightly different form")
        boxes.clear_updaters()
        self.play(
            FadeOut(belt_track), FadeOut(rollers), FadeOut(boxes), FadeOut(belt_lbl),
            dish.animate.scale(1.0 / 0.55).move_to([0.35, -0.35, 0]),
            run_time=0.9,
        )

        # Make some dots inside dish GOLD (equal size!)
        gold_indices = [0, 3, 6, 9, 12, 15]
        stream_s = np.array([-5.2, -0.35, 0])
        stream_e = dish.rim.get_left() + RIGHT * 0.22
        stream_path = Line(stream_s, stream_e, stroke_color=GRAY, stroke_width=2.5, stroke_opacity=0.45)
        stream_mix = make_stream_dots(8, stream_s, stream_e, color=GRAY, radius=0.075,
                                      speed=1.35, spread=0.14, seed=19)
        for idx, sd in enumerate(stream_mix):
            if idx % 3 == 0:
                sd.set_color(TAG)
        sugar_lbl = T("sugar", 26, TEXT).move_to([-3.75, 0.18, 0])
        key_gray = VGroup(Dot(radius=0.085, color=GRAY), T("ordinary carbon", 24, GRAY)).arrange(RIGHT, buff=0.14)
        key_gold = VGroup(Dot(radius=0.085, color=TAG), T("isotope carbon", 24, TAG)).arrange(RIGHT, buff=0.14)
        key_grp = VGroup(key_gray, key_gold).arrange(DOWN, buff=0.16, aligned_edge=LEFT).move_to([4.6, -0.4, 0])

        self.play(
            FadeIn(stream_path), FadeIn(stream_mix), FadeIn(sugar_lbl), FadeIn(key_grp),
            *[dish_dots[i].animate.set_color(TAG) for i in gold_indices],
            run_time=0.7,
        )

        # Cells handle it almost like ordinary atom (same path)
        self.at("cells handle it")
        same_lbl = T("same path into cells", 26, TEXT).move_to([-3.6, -1.0, 0])
        self.play(FadeIn(same_lbl), run_time=0.45)

        # Detector arch flashes GOLD over GOLD dots only
        self.at("a detector can tell")
        arch = make_detector_arch(dish, color=TAG)
        self.play(FadeIn(arch), FadeOut(same_lbl), run_time=0.45)
        flash_rings = VGroup(*[
            Circle(radius=0.17, stroke_color=TAG, stroke_width=3.0, fill_opacity=0)
            .move_to(dish_dots[i].get_center())
            for i in gold_indices
        ])
        self.play(
            arch.arch.animate.set_stroke(TAG, 8.0),
            arch.lbl.animate.set_color(TAG),
            *[FadeIn(r, scale=0.6) for r in flash_rings],
            run_time=0.45,
        )
        self.play(
            arch.arch.animate.set_stroke(GRAY, 5.5),
            *[FadeOut(r, scale=1.5) for r in flash_rings],
            run_time=0.55,
        )
        # Flash a second time softly on the gold dots
        self.play(
            arch.arch.animate.set_stroke(TAG, 7.5),
            run_time=0.35,
        )
        self.finish()


# ------------------------------------------------------------------ S03: High school kinds
class S03HsKinds(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        intro_lbl = T("two kinds of tracer", 32, TEXT).move_to([0.4, 0.2, 0])
        self.add(badge, tag, intro_lbl)

        self.at("high school level")
        badge_hop(self, badge, 1, run_time=0.6)

        self.at("tracers come in two kinds")
        left_tag = chip("radioactive", TAG, size=26).move_to([-2.0, -0.8, 0])
        right_tag = chip("stable", TEXT, size=26).move_to([2.4, -0.8, 0])
        self.play(FadeIn(left_tag), FadeIn(right_tag), run_time=0.5)

        # ---- Example 1: radioactive carbon-14 ----
        self.at("radioactive")
        self.play(FadeOut(intro_lbl), FadeOut(left_tag), FadeOut(right_tag), run_time=0.35)

        c14 = Dot([-3.0, -0.2, 0], radius=0.38, color=TAG)
        c14_lbl = T("carbon-14", 28, TAG, weight=BOLD).next_to(c14, DOWN, buff=0.22)
        cnt_val = ValueTracker(0)
        cnt_box = RoundedRectangle(corner_radius=0.14, width=2.4, height=1.35,
                                   stroke_color=TEXT, stroke_width=3.0,
                                   fill_color=BG, fill_opacity=0.95).move_to([3.0, -0.2, 0])
        cnt_title = T("counter", 26, TEXT).next_to(cnt_box, UP, buff=0.16)
        cnt_num = always_redraw(lambda: M(f"{int(round(cnt_val.get_value()))}", 44, TAG).move_to(cnt_box))
        self.play(FadeIn(c14), FadeIn(c14_lbl), FadeIn(cnt_box), FadeIn(cnt_title), FadeIn(cnt_num), run_time=0.55)

        self.at("radiation")
        ray = Line(c14.get_right() + RIGHT * 0.12, c14.get_right() + RIGHT * 0.62,
                   stroke_color=TEXT, stroke_width=5.0)
        ray.set_cap_style(CapStyleType.ROUND)
        self.play(FadeIn(ray), run_time=0.2)
        self.play(ray.animate.move_to(cnt_box.get_left() + LEFT * 0.12), run_time=0.85, rate_func=linear)

        self.at("counter detects it")
        decay_lbl = T("decay product", 26, GRAY).next_to(c14, DOWN, buff=0.22)
        self.play(
            FadeOut(ray),
            cnt_val.animate.set_value(1),
            c14.animate.set_fill(opacity=0.08).set_stroke(GRAY, 3.2),
            swap(c14_lbl, decay_lbl, run_time=0.5),
            run_time=0.55,
        )

        # ---- Example 2: stable carbon-13 vs carbon-12 ----
        self.at("stable")
        self.play(FadeOut(c14), FadeOut(decay_lbl), FadeOut(cnt_box), FadeOut(cnt_title), FadeOut(cnt_num), run_time=0.35)

        c13 = Dot([-4.4, 0.22, 0], radius=0.24, color=TAG)
        c13_lbl = T("carbon-13", 26, TAG).next_to(c13, UP, buff=0.18)
        c12 = Dot([-4.4, -0.72, 0], radius=0.24, color=GRAY)
        c12_lbl = T("carbon-12", 26, GRAY).next_to(c12, DOWN, buff=0.18)
        ms = make_mass_spec(center=(-0.2, -0.25, 0), width=2.55, height=1.35, label_size=24)
        self.play(FadeIn(c13), FadeIn(c13_lbl), FadeIn(c12), FadeIn(c12_lbl), FadeIn(ms), run_time=0.55)
        # Glide steadily across without stopping against the left border
        self.play(
            c13.animate.move_to([-2.45, 0.22, 0]),
            c13_lbl.animate.move_to([-2.45, 0.68, 0]),
            c12.animate.move_to([-2.45, -0.72, 0]),
            c12_lbl.animate.move_to([-2.45, -1.18, 0]),
            run_time=2.6,
            rate_func=linear,
        )

        # Smoothly enter the mass spectrometer box (well separated vertically)
        self.at("mass spectrometer")
        self.play(
            c13.animate.move_to(ms.box.get_center() + UP * 0.28).set_opacity(0.0),
            c12.animate.move_to(ms.box.get_center() + DOWN * 0.28).set_opacity(0.0),
            FadeOut(c13_lbl, run_time=0.35),
            FadeOut(c12_lbl, run_time=0.35),
            run_time=0.85,
            rate_func=smooth,
        )

        # Two schematic Gaussian peaks: lighter GRAY left, heavier GOLD right
        self.at("sorts it by mass")
        pk_plot = Plot(box=(2.0, 5.8, -1.35, 1.05), xr=(11.0, 14.0), yr=(0.0, 1.1),
                       xticks=[(12, "12"), (13, "13")], xlabel="mass", color=GRAY, size=24, label_size=24)
        t_pk = ValueTracker(0.0)
        g12 = lambda x: t_pk.get_value() * 0.92 * np.exp(-((x - 12.0) / 0.18) ** 2)
        g13 = lambda x: t_pk.get_value() * 0.62 * np.exp(-((x - 13.0) / 0.18) ** 2)
        c_g12 = always_redraw(lambda: pk_plot.curve(g12, color=GRAY, width=5.5))
        c_g13 = always_redraw(lambda: pk_plot.curve(g13, color=TAG, width=5.5))
        self.remove(c13, c12, c13_lbl, c12_lbl)
        self.play(FadeIn(pk_plot), run_time=0.35)
        self.add(c_g12, c_g13)
        self.play(t_pk.animate.set_value(1.0), run_time=1.0, rate_func=smooth)

        # Our sugar carries carbon-13
        self.at("our sugar carries")
        c_g12.clear_updaters()
        c_g13.clear_updaters()
        self.play(FadeOut(pk_plot), FadeOut(c_g12), FadeOut(c_g13), FadeOut(ms), run_time=0.35)
        self.remove(pk_plot, c_g12, c_g13, ms)

        sugar = chip("sugar", TEXT, size=30).move_to([-2.6, -0.35, 0])
        c13_dot = Dot(sugar.get_right() + RIGHT * 0.42, radius=0.22, color=TAG)
        dish_mini = make_dish(center=(3.6, -0.35, 0), radius=1.55)
        self.play(FadeIn(sugar), FadeIn(c13_dot), FadeIn(dish_mini), run_time=0.4)
        self.play(VGroup(sugar, c13_dot).animate.move_to([0.65, -0.35, 0]), run_time=0.85, rate_func=smooth)
        self.finish()


# ------------------------------------------------------------------ S04: Pulse-chase
class S04HsPulse(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        dish = make_dish(center=(-3.55, -0.15, 0.0), radius=1.55)
        dish_dots = make_bounded_dots(16, dish, color=GRAY, radius=0.092, seed=23, speed=0.82)
        feed_s = np.array([-6.3, -0.15, 0])
        feed_e = dish.rim.get_left() + RIGHT * 0.16
        feed_line = Line(feed_s, feed_e, stroke_color=GRAY, stroke_width=2.8, stroke_opacity=0.6)
        feed_dots = make_stream_dots(5, feed_s, feed_e, color=TAG, radius=0.092, speed=1.55, spread=0.08, seed=29)
        feed_lbl = T("tagged\nsugar", 24, TAG, line_spacing=0.85).move_to([-5.95, 0.62, 0])
        self.add(badge, tag, feed_line, dish, dish_dots, feed_dots, feed_lbl)

        # Feed tagged sugar briefly: some dish dots become GOLD
        self.play(*[dish_dots[i].animate.set_color(TAG) for i in (0, 2, 5, 8, 11)], run_time=1.0)

        # Switch to ordinary sugar
        self.at("switch to ordinary sugar")
        ord_lbl = T("ordinary\nsugar", 24, GRAY, line_spacing=0.85).move_to([-5.95, 0.62, 0])
        self.play(
            *[d.animate.set_color(GRAY) for d in feed_dots],
            FadeOut(feed_lbl, run_time=0.25),
            run_time=0.3,
        )
        self.remove(feed_lbl)
        self.play(FadeIn(ord_lbl, run_time=0.25))

        # Bottom time track (t1, t2)
        self.at("take samples")
        track = Line([-5.8, -2.55, 0], [-0.4, -2.55, 0], stroke_color=TEXT, stroke_width=3.0)
        t1_tick = Line([-4.4, -2.7, 0], [-4.4, -2.4, 0], stroke_color=TEXT, stroke_width=3.0)
        t2_tick = Line([-2.0, -2.7, 0], [-2.0, -2.4, 0], stroke_color=TEXT, stroke_width=3.0)
        t1_lbl = T("t1", 24, TEXT).next_to(t1_tick, DOWN, buff=0.08)
        t2_lbl = T("t2", 24, TEXT).next_to(t2_tick, DOWN, buff=0.08)
        self.play(Create(track), FadeIn(t1_tick), FadeIn(t2_tick), FadeIn(t1_lbl), FadeIn(t2_lbl), run_time=0.5)

        # Two "stop reactions" vials
        def make_vial(pos, name):
            v = RoundedRectangle(corner_radius=0.12, width=1.1, height=1.35,
                                 stroke_color=TEXT, stroke_width=2.6, fill_color=BG, fill_opacity=0.88).move_to(pos)
            lbl = T(name, 22, TEXT).next_to(v, DOWN, buff=0.10)
            dots = VGroup(*[
                Dot(v.get_center() + np.array([ox, oy, 0]), radius=0.058,
                    color=TAG if idx < 3 else GRAY)
                for idx, (ox, oy) in enumerate([(-0.24, 0.25), (0.2, 0.2), (-0.18, -0.18), (0.22, -0.22), (0.0, 0.02)])
            ])
            return VGroup(v, lbl, dots), dots

        v1, v1_dots = make_vial([-1.05, 0.55, 0], "t1")
        v2, v2_dots = make_vial([-1.05, -1.25, 0], "t2")
        stop_lbl = T("stop reactions", 24, TEXT).move_to([-1.05, 1.6, 0])

        self.at("stop their reactions")
        drop1 = Dot(dish.rim.get_right(), radius=0.11, color=TAG)
        self.play(FadeIn(stop_lbl), FadeIn(drop1), run_time=0.25)
        self.play(drop1.animate.move_to(v1[0].get_center()), run_time=0.5)
        self.play(FadeOut(drop1), FadeIn(v1), run_time=0.35)

        drop2 = Dot(dish.rim.get_right(), radius=0.11, color=TAG)
        self.play(FadeIn(drop2), run_time=0.2)
        self.play(drop2.animate.move_to(v2[0].get_center()), run_time=0.5)
        self.play(FadeOut(drop2), FadeIn(v2), run_time=0.35)

        # Separate into A (BLUE) and B (PURPLE) and measure with mass spec
        self.at("separate the compounds")
        ms = make_mass_spec(center=(1.85, -0.25, 0), width=2.25, height=1.15, label_size=22)

        def frac_box(pos, color, title, n_gold, n_gray):
            box = RoundedRectangle(corner_radius=0.14, width=1.65, height=1.15,
                                   stroke_color=color, stroke_width=3.2, fill_color=color, fill_opacity=0.14).move_to(pos)
            lbl = T(title, 22, color, weight=BOLD).next_to(box, UP, buff=0.14)
            dots = VGroup(*[
                Dot(radius=0.062, color=TAG if i < n_gold else GRAY)
                for i in range(n_gold + n_gray)
            ]).arrange_in_grid(2, 4, buff=0.13).move_to(box)
            return VGroup(box, lbl, dots), dots

        t1_a, t1_a_d = frac_box([4.25, 1.55, 0], COMP_A, "A (t1)", 5, 3)
        t1_b, t1_b_d = frac_box([4.25, -0.05, 0], COMP_B, "B (t1)", 1, 7)
        t2_a, t2_a_d = frac_box([4.25, -1.65, 0], COMP_A, "A (t2)", 3, 5)
        t2_b, t2_b_d = frac_box([5.95 - 0.15, -0.05, 0], COMP_B, "B (t2)", 5, 3)
        # Arrange nicely in a 2x2 grid on the right
        t1_a.move_to([4.15, 1.05, 0])
        t1_b.move_to([5.85, 1.05, 0])
        t2_a.move_to([4.15, -1.05, 0])
        t2_b.move_to([5.85, -1.05, 0])
        # Hide dots until instrument reports them
        for dgrp in (t1_a_d, t1_b_d, t2_a_d, t2_b_d):
            dgrp.set_opacity(0.0)

        self.play(FadeIn(ms), FadeIn(t1_a), FadeIn(t1_b), FadeIn(t2_a), FadeIn(t2_b), run_time=0.55)

        self.at("measure the tag in each")
        probe = Dot(ms.box.get_right(), radius=0.09, color=TAG)
        self.play(FadeIn(probe), probe.animate.move_to(t1_a[0].get_left()), run_time=0.35)
        self.play(t1_a_d.animate.set_opacity(1.0), t1_b_d.animate.set_opacity(1.0), run_time=0.45)
        self.play(probe.animate.move_to(t2_a[0].get_left()), run_time=0.3)
        self.play(t2_a_d.animate.set_opacity(1.0), t2_b_d.animate.set_opacity(1.0), FadeOut(probe), run_time=0.45)

        self.at("which gets it first")
        hi = SurroundingRectangle(t1_a[0], color=TAG, stroke_width=4.0, buff=0.05, corner_radius=0.16)
        self.play(Create(hi), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S05: High school uses
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # 1. Doctor: neutral monitor with soft GOLD uptake area
        mon_frame = RoundedRectangle(corner_radius=0.18, width=2.8, height=2.2,
                                     stroke_color=TEXT, stroke_width=3.0, fill_color=BG, fill_opacity=0.95)
        mon_screen = RoundedRectangle(corner_radius=0.1, width=2.3, height=1.6,
                                      stroke_color=GRAY, stroke_width=1.8, fill_color=GRAY, fill_opacity=0.08).move_to(mon_frame)
        uptake_glow = Circle(radius=0.42, stroke_width=0, fill_color=TAG, fill_opacity=0.55).move_to(mon_screen.get_center() + LEFT * 0.25 + UP * 0.1)
        uptake_core = Circle(radius=0.2, stroke_width=0, fill_color=TAG, fill_opacity=0.95).move_to(uptake_glow)
        mon_lbl = T("doctor", 28, TEXT, weight=BOLD).next_to(mon_frame, DOWN, buff=0.22)
        mon_sub = T("sugar uptake", 24, GRAY).next_to(mon_lbl, DOWN, buff=0.08)
        doc_grp = VGroup(mon_frame, mon_screen, uptake_glow, uptake_core, mon_lbl, mon_sub).move_to([-4.2, -0.35, 0])

        # 2. Ecologist: neutral potted plant with GOLD dots moving up
        pot = Polygon([-0.55, -0.6, 0], [0.55, -0.6, 0], [0.42, -1.25, 0], [-0.42, -1.25, 0],
                      stroke_color=TEXT, stroke_width=2.8, fill_color=GRAY, fill_opacity=0.22)
        stem = Line([0, -0.6, 0], [0, 0.65, 0], stroke_color=TEXT, stroke_width=3.5)
        leaf_l = Ellipse(width=0.95, height=0.42, stroke_color=TEXT, stroke_width=2.5,
                         fill_color=GRAY, fill_opacity=0.16).rotate(0.45).move_to([-0.48, 0.35, 0])
        leaf_r = Ellipse(width=0.95, height=0.42, stroke_color=TEXT, stroke_width=2.5,
                         fill_color=GRAY, fill_opacity=0.16).rotate(-0.45).move_to([0.48, 0.65, 0])
        plant_dots = make_stream_dots(4, [0, -0.75, 0], [0, 0.55, 0], color=TAG, radius=0.072, speed=0.85, spread=0.04, seed=31)
        eco_lbl = T("ecologist", 28, TEXT, weight=BOLD).next_to(pot, DOWN, buff=0.22)
        eco_sub = T("plant nutrients", 24, GRAY).next_to(eco_lbl, DOWN, buff=0.08)
        eco_grp = VGroup(pot, stem, leaf_l, leaf_r, eco_lbl, eco_sub).move_to([0.0, -0.35, 0])
        plant_dots_origin = eco_grp[1].get_start() + DOWN * 0.1
        plant_dots_end = eco_grp[1].get_end() + UP * 0.05
        plant_dots.clear_updaters()
        plant_dots = make_stream_dots(4, plant_dots_origin, plant_dots_end, color=TAG, radius=0.072, speed=0.85, spread=0.04, seed=31)

        # 3. Pharmacologist: filter vial with curved receptor pocket + docking GOLD drug dot
        vial = RoundedRectangle(corner_radius=0.16, width=2.2, height=2.2,
                                stroke_color=TEXT, stroke_width=3.0, fill_color=BG, fill_opacity=0.95)
        pocket = Arc(radius=0.42, start_angle=-0.2 * PI, angle=1.4 * PI,
                     arc_center=vial.get_center() + DOWN * 0.25, stroke_color=TEXT, stroke_width=4.5)
        drug = Dot(vial.get_center() + UP * 0.72, radius=0.16, color=TAG)
        pharm_lbl = T("pharmacologist", 28, TEXT, weight=BOLD).next_to(vial, DOWN, buff=0.22)
        pharm_sub = T("drug binding", 24, GRAY).next_to(pharm_lbl, DOWN, buff=0.08)
        pharm_grp = VGroup(vial, pocket, drug, pharm_lbl, pharm_sub).move_to([4.2, -0.35, 0])

        # Gentle fade-in of doctor first so scene starts active
        self.at("doctors")
        self.play(FadeIn(doc_grp, shift=UP * 0.15), run_time=0.55)
        self.play(uptake_glow.animate.scale(1.18), rate_func=there_and_back, run_time=0.9)

        self.at("ecologists")
        self.play(FadeIn(eco_grp, shift=UP * 0.15), FadeIn(plant_dots), run_time=0.55)

        self.at("pharmacologists")
        self.play(FadeIn(pharm_grp, shift=UP * 0.15), run_time=0.5)
        self.play(drug.animate.move_to(pocket.get_arc_center()), run_time=1.0, rate_func=smooth)
        self.finish()


# ------------------------------------------------------------------ S06: College labeled fraction
class S06ColFraction(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        pool_a = make_dot_pool([-4.85, 0.3, 0], 1.0, 0.95, 8, 12, COMP_A, "A", seed=41, dot_r=0.07)
        pool_b = make_dot_pool([-2.0, 0.3, 0], 1.0, 0.95, 8, 12, COMP_B, "B", seed=43, dot_r=0.07)
        ms = make_mass_spec(center=(-3.4, -2.15, 0), width=2.7, height=1.1, label_size=22)
        self.add(badge, tag, pool_a, pool_b, ms)

        self.at("college level which")
        badge_hop(self, badge, 2, run_time=0.6)

        self.at("measures tagged carbon and total carbon")
        pa = Dot(pool_a.frame.get_bottom(), radius=0.095, color=TAG)
        pb = Dot(pool_b.frame.get_bottom(), radius=0.095, color=TAG)
        ro_lbl = VGroup(
            T("tagged carbon", 26, TAG),
            T("total carbon", 26, GRAY),
        ).arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to([3.35, 2.0, 0])
        self.play(pa.animate.move_to(ms.box.get_top()), run_time=0.5)
        self.play(FadeOut(pa), FadeIn(ro_lbl[0]), run_time=0.35)
        self.play(pb.animate.move_to(ms.box.get_top()), run_time=0.5)
        self.play(FadeOut(pb), FadeIn(ro_lbl[1]), run_time=0.35)

        self.at("a big pool can hold many tags")
        pool_b.dots.clear_updaters()
        big_b = make_dot_pool([-1.65, 0.3, 0], 1.45, 1.42, 16, 64, COMP_B, "B", seed=47, dot_r=0.056)
        self.play(
            Transform(pool_b.frame, big_b.frame),
            pool_b.lbl.animate.next_to(big_b.frame, UP, buff=0.14),
            FadeOut(pool_b.dots, run_time=0.25),
            run_time=0.75,
            rate_func=smooth,
        )
        pool_b.remove(pool_b.dots)
        self.remove(pool_b.dots)
        self.play(FadeIn(big_b.dots), run_time=0.35)

        self.at("divide tagged carbon by total carbon")
        lhs = T("labeled fraction =", 30, TEXT, weight=BOLD)
        num = T("tagged carbon", 28, TAG)
        bar = Line(LEFT * 1.5, RIGHT * 1.5, stroke_color=TEXT, stroke_width=3.5)
        den = T("total carbon", 28, TEXT)
        frac = VGroup(num, bar, den).arrange(DOWN, buff=0.12)
        eq = VGroup(lhs, frac).arrange(DOWN, buff=0.22).move_to([3.35, -0.35, 0])
        self.play(FadeOut(ro_lbl), FadeIn(num), FadeIn(bar), FadeIn(den), run_time=0.65)

        self.at("the labeled fraction")
        ul = Line(lhs.get_corner(DL) + DOWN * 0.08, lhs.get_corner(DR) + DOWN * 0.08,
                  stroke_color=TAG, stroke_width=4.0)
        self.play(FadeIn(lhs), Create(ul), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S07 & S08: Predict & Pause
def build_predict_cards():
    """Shared builder for s07_col_predict and s08_pause so they match frame-for-frame."""
    badge = level_badge(2)
    tag = T("schematic", 24, GRAY).move_to([-5.55, -3.35, 0])
    card_a = RoundedRectangle(corner_radius=0.18, width=4.6, height=2.55,
                              stroke_color=COMP_A, stroke_width=3.8,
                              fill_color=COMP_A, fill_opacity=0.14).move_to([-3.0, 0.25, 0])
    card_b = RoundedRectangle(corner_radius=0.18, width=4.6, height=2.55,
                              stroke_color=COMP_B, stroke_width=3.8,
                              fill_color=COMP_B, fill_opacity=0.14).move_to([3.0, 0.25, 0])
    ta = T("Compound A", 32, COMP_A, weight=BOLD).move_to([-3.0, 0.98, 0])
    tb = T("Compound B", 32, COMP_B, weight=BOLD).move_to([3.0, 0.98, 0])
    na = VGroup(M("40 tagged", 34, TAG), M("/ 100 total", 30, TEXT)).arrange(DOWN, buff=0.16).move_to([-3.0, -0.15, 0])
    nb = VGroup(M("100 tagged", 34, TAG), M("/ 1,000 total", 30, TEXT)).arrange(DOWN, buff=0.16).move_to([3.0, -0.15, 0])
    unit = T("carbon atoms", 28, TEXT).move_to([0.0, -1.55, 0])
    return VGroup(badge, tag, card_a, card_b, ta, tb, na, nb, unit)


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = T("schematic", 24, GRAY).move_to([-5.55, -3.35, 0])
        card_a = RoundedRectangle(corner_radius=0.18, width=4.6, height=2.55,
                                  stroke_color=COMP_A, stroke_width=3.8,
                                  fill_color=COMP_A, fill_opacity=0.14).move_to([-3.0, 0.25, 0])
        card_b = RoundedRectangle(corner_radius=0.18, width=4.6, height=2.55,
                                  stroke_color=COMP_B, stroke_width=3.8,
                                  fill_color=COMP_B, fill_opacity=0.14).move_to([3.0, 0.25, 0])
        ta = T("Compound A", 32, COMP_A, weight=BOLD).move_to([-3.0, 0.98, 0])
        tb = T("Compound B", 32, COMP_B, weight=BOLD).move_to([3.0, 0.98, 0])
        unit = T("carbon atoms", 28, TEXT).move_to([0.0, -1.55, 0])

        va = ValueTracker(0)
        vb = ValueTracker(0)
        na = always_redraw(lambda: M(f"{int(round(va.get_value()))} tagged", 34, TAG).move_to([-3.0, 0.14, 0]))
        da = M("/ 100 total", 30, TEXT).move_to([-3.0, -0.45, 0])
        nb = always_redraw(lambda: M(f"{int(round(vb.get_value()))} tagged", 34, TAG).move_to([3.0, 0.14, 0]))
        db = M("/ 1,000 total", 30, TEXT).move_to([3.0, -0.45, 0])

        self.add(badge, tag)
        self.at("compound a")
        self.play(FadeIn(card_a), FadeIn(ta), FadeIn(da), run_time=0.4)
        self.add(na)
        self.play(va.animate.set_value(40), run_time=1.4, rate_func=smooth)

        self.at("compound b")
        self.play(FadeIn(card_b), FadeIn(tb), FadeIn(db), FadeIn(unit), run_time=0.4)
        self.add(nb)
        self.play(vb.animate.set_value(100), run_time=1.4, rate_func=smooth)

        self.at("which is more heavily labeled")
        q = question_card("Which is more heavily labeled?", y=-2.95, color=TAG, size=32)
        self.play(FadeIn(q.question), run_time=0.45)
        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Which is more heavily labeled?"
    CARD = {"y": -2.95, "size": 32}
    SECONDS = 4.5

    def backdrop(self):
        return build_predict_cards()


# ------------------------------------------------------------------ S09: Answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic carbon fractions")
        card_a = RoundedRectangle(corner_radius=0.18, width=4.6, height=2.55,
                                  stroke_color=COMP_A, stroke_width=3.6,
                                  fill_color=COMP_A, fill_opacity=0.08).move_to([-3.0, 0.25, 0])
        card_b = RoundedRectangle(corner_radius=0.18, width=4.6, height=2.55,
                                  stroke_color=COMP_B, stroke_width=3.6,
                                  fill_color=COMP_B, fill_opacity=0.08).move_to([3.0, 0.25, 0])
        ta = T("Compound A", 32, COMP_A, weight=BOLD).move_to([-3.0, 0.98, 0])
        tb = T("Compound B", 32, COMP_B, weight=BOLD).move_to([3.0, 0.98, 0])
        na = VGroup(M("40 tagged", 34, TAG), M("/ 100 total", 30, TEXT)).arrange(DOWN, buff=0.16).move_to([-3.0, -0.15, 0])
        nb = VGroup(M("100 tagged", 34, TAG), M("/ 1,000 total", 30, TEXT)).arrange(DOWN, buff=0.16).move_to([3.0, -0.15, 0])
        unit = T("carbon atoms", 28, TEXT).move_to([0.0, -1.55, 0])
        grp_a = VGroup(card_a, ta, na)
        grp_b = VGroup(card_b, tb, nb)
        self.add(badge, tag, grp_a, grp_b, unit)

        self.at("compound a")
        self.play(card_a.animate.set_stroke(TAG, 6.5), rate_func=there_and_back, run_time=0.75)

        # Equal-length fraction bars
        bar_w = 7.4
        bar_h = 0.78
        bar_left = -3.1
        ya, yb = 1.05, -1.25

        bar_a_bg = Rectangle(width=bar_w, height=bar_h, stroke_color=COMP_A, stroke_width=3.6,
                             fill_color=COMP_A, fill_opacity=0.14).move_to([bar_left + bar_w / 2, ya, 0])
        lbl_a = T("Compound A", 28, COMP_A, weight=BOLD).next_to(bar_a_bg, LEFT, buff=0.28)
        bar_b_bg = Rectangle(width=bar_w, height=bar_h, stroke_color=COMP_B, stroke_width=3.6,
                             fill_color=COMP_B, fill_opacity=0.14).move_to([bar_left + bar_w / 2, yb, 0])
        lbl_b = T("Compound B", 28, COMP_B, weight=BOLD).next_to(bar_b_bg, LEFT, buff=0.28)

        fa = ValueTracker(0.0)
        fill_a = always_redraw(lambda: Rectangle(
            width=max(0.01, bar_w * fa.get_value()), height=bar_h - 0.1,
            stroke_width=0, fill_color=TAG, fill_opacity=0.92
        ).move_to([bar_left + max(0.01, bar_w * fa.get_value()) / 2, ya, 0]))
        eq_a = always_redraw(lambda: M(f"40 ÷ 100 = {int(round(fa.get_value() * 100))}%", 30, TEXT)
                             .next_to(bar_a_bg, UP, buff=0.14).align_to(bar_a_bg, LEFT))

        self.at("40 out of 100")
        self.play(FadeOut(grp_a), FadeOut(grp_b), FadeOut(unit),
                  FadeIn(bar_a_bg), FadeIn(lbl_a), FadeIn(bar_b_bg), FadeIn(lbl_b), run_time=0.5)
        self.add(fill_a, eq_a)
        self.play(fa.animate.set_value(0.40), run_time=1.8, rate_func=smooth)

        fb = ValueTracker(0.0)
        fill_b = always_redraw(lambda: Rectangle(
            width=max(0.01, bar_w * fb.get_value()), height=bar_h - 0.1,
            stroke_width=0, fill_color=TAG, fill_opacity=0.92
        ).move_to([bar_left + max(0.01, bar_w * fb.get_value()) / 2, yb, 0]))
        eq_b = always_redraw(lambda: M(f"100 ÷ 1,000 = {int(round(fb.get_value() * 100))}%", 30, TEXT)
                             .next_to(bar_b_bg, UP, buff=0.14).align_to(bar_b_bg, LEFT))

        self.at("100 out of")
        self.add(fill_b, eq_b)
        self.play(fb.animate.set_value(0.10), run_time=1.8, rate_func=smooth)

        # Brief flash of B's raw 100 tags
        self.at("b holds more tags")
        raw_100 = chip("100 tags", TAG, size=26).move_to([5.55, yb, 0])
        self.play(FadeIn(raw_100, scale=1.08), run_time=0.35)
        self.play(FadeOut(raw_100), run_time=0.55)

        # Bracket between GOLD segments: 40% ÷ 10% = 4× (placed cleanly above eq_b)
        self.at("four times larger")
        x_end_a = bar_left + bar_w * 0.40
        x_end_b = bar_left + bar_w * 0.10
        brk_y = 0.22
        brk = Line([x_end_b, brk_y, 0], [x_end_a, brk_y, 0], stroke_color=TAG, stroke_width=4.5)
        tl = Line([x_end_b, brk_y - 0.14, 0], [x_end_b, brk_y + 0.14, 0], stroke_color=TAG, stroke_width=4.5)
        tr = Line([x_end_a, brk_y - 0.14, 0], [x_end_a, brk_y + 0.14, 0], stroke_color=TAG, stroke_width=4.5)
        ratio_lbl = M("40% ÷ 10% = 4×", 30, TAG).next_to(brk, RIGHT, buff=0.3)
        self.play(Create(brk), Create(tl), Create(tr), FadeIn(ratio_lbl), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ S10: Graduate controls
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        dish = make_dish(center=(-4.45, -0.35, 0), radius=1.35)
        dish_dots = make_bounded_dots(12, dish, color=GRAY, radius=0.062, seed=53, speed=0.5)
        ms = make_mass_spec(center=(-0.85, -0.35, 0), width=2.3, height=1.15, label_size=22)
        arr1 = Arrow(dish.rim.get_right() + RIGHT * 0.08, ms.box.get_left() + LEFT * 0.08,
                     color=GRAY, stroke_width=3.0, buff=0)
        self.add(badge, tag, dish, dish_dots, arr1, ms)

        self.at("graduate level what")
        badge_hop(self, badge, 3, run_time=0.6)

        # Signal chart on the right
        base_y = -1.55
        axis_x = Line([1.15, base_y, 0], [6.0, base_y, 0], stroke_color=TEXT, stroke_width=2.8)
        bg_y = -0.75
        bg_line = DashedLine([1.15, bg_y, 0], [6.0, bg_y, 0], stroke_color=GRAY, stroke_width=2.5, dash_length=0.14)
        bg_lbl = T("natural background", 24, GRAY).move_to([3.0, bg_y - 0.36, 0], aligned_edge=LEFT)
        h_bar = ValueTracker(0.05)
        is_warn = ValueTracker(0.0)
        sig_bar = always_redraw(lambda: Rectangle(
            width=1.05, height=max(0.02, h_bar.get_value()),
            stroke_color=(WARN if is_warn.get_value() > 0.5 else TAG),
            stroke_width=(4.2 if is_warn.get_value() > 0.5 else 3.2),
            fill_color=TAG, fill_opacity=0.78,
        ).move_to([2.0, base_y + max(0.02, h_bar.get_value()) / 2, 0]))
        ord_lbl = T("ordinary sugar", 26, GRAY).next_to(dish.rim, DOWN, buff=0.18)

        self.play(FadeIn(axis_x), FadeIn(bg_line), FadeIn(bg_lbl), FadeIn(ord_lbl), run_time=0.5)
        self.add(sig_bar)

        self.at("only that background")
        chk1 = make_check([3.15, bg_y + 0.35, 0], size=0.32, color=PASS)
        self.play(h_bar.animate.set_value(bg_y - base_y), run_time=0.75)
        self.play(Create(chk1), run_time=0.35)

        self.at("more signal warns")
        warn_lbl = T("check background", 26, WARN, weight=BOLD).move_to([2.85, 0.85, 0], aligned_edge=LEFT)
        self.play(
            FadeOut(chk1),
            is_warn.animate.set_value(1.0),
            h_bar.animate.set_value(2.45),
            FadeIn(warn_lbl),
            run_time=0.65,
        )

        # Known-fraction control
        self.at("a sample with a known")
        self.play(FadeOut(sig_bar), FadeOut(warn_lbl), FadeOut(bg_line), FadeOut(bg_lbl),
                  FadeOut(dish), FadeOut(dish_dots), FadeOut(ord_lbl), FadeOut(arr1), run_time=0.45)

        vial = RoundedRectangle(corner_radius=0.14, width=1.65, height=1.55,
                                stroke_color=TAG, stroke_width=3.2, fill_color=TAG, fill_opacity=0.12).move_to([-4.45, -0.35, 0])
        vial_lbl = T("known\nfraction", 24, TAG, line_spacing=0.88).move_to(vial)
        arr2 = Arrow(vial.get_right() + RIGHT * 0.08, ms.box.get_left() + LEFT * 0.08,
                     color=TAG, stroke_width=3.0, buff=0)
        self.play(FadeIn(vial), FadeIn(vial_lbl), Create(arr2), run_time=0.45)

        exp_h = ValueTracker(0.05)
        meas_h = ValueTracker(0.05)
        exp_bar = always_redraw(lambda: Rectangle(
            width=1.05, height=max(0.02, exp_h.get_value()),
            stroke_color=TEXT, stroke_width=2.8, fill_color=GRAY, fill_opacity=0.45
        ).move_to([2.4, base_y + max(0.02, exp_h.get_value()) / 2, 0]))
        meas_bar = always_redraw(lambda: Rectangle(
            width=1.05, height=max(0.02, meas_h.get_value()),
            stroke_color=TAG, stroke_width=2.8, fill_color=TAG, fill_opacity=0.82
        ).move_to([4.1, base_y + max(0.02, meas_h.get_value()) / 2, 0]))
        exp_lbl = T("expected", 24, TEXT).move_to([2.4, base_y - 0.35, 0])
        meas_lbl = T("measured", 24, TAG).move_to([4.1, base_y - 0.35, 0])
        self.add(exp_bar, meas_bar)
        self.play(FadeIn(exp_lbl), FadeIn(meas_lbl), exp_h.animate.set_value(1.85), run_time=0.6)

        self.at("should read back that fraction")
        chk2 = make_check([3.25, base_y + 2.25, 0], size=0.38, color=PASS)
        self.play(meas_h.animate.set_value(1.85), run_time=0.7)
        self.play(Create(chk2), run_time=0.35)
        self.finish()


# ------------------------------------------------------------------ S11: Graduate limits
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        cell = RoundedRectangle(corner_radius=0.35, width=3.6, height=2.55,
                                stroke_color=TEXT, stroke_width=3.4, fill_color=TEXT, fill_opacity=0.10).move_to([-3.15, -0.35, 0])
        sugar = chip("sugar", TAG, size=26).move_to([-3.95, -0.35, 0])
        # Soft layered gray blur cloud positioned in the gap between cell and A/B
        blur = VGroup()
        for cx, cy, r_max in [(-1.05, -0.35, 0.62), (-0.55, -0.05, 0.56), (-0.55, -0.62, 0.54), (-0.15, -0.35, 0.50)]:
            for k in range(5):
                frac = 1.0 - k * 0.16
                c_puff = Circle(radius=r_max * frac, stroke_width=0,
                                fill_color=GRAY, fill_opacity=0.042 + k * 0.012).move_to([cx, cy, 0])
                c_puff.layout_ok = True
                blur.add(c_puff)
        box_a = RoundedRectangle(corner_radius=0.14, width=1.9, height=1.05,
                                 stroke_color=COMP_A, stroke_width=3.2, fill_color=COMP_A, fill_opacity=0.14).move_to([1.25, 0.55, 0])
        lbl_a = T("A", 28, COMP_A, weight=BOLD).move_to(box_a)
        box_b = RoundedRectangle(corner_radius=0.14, width=1.9, height=1.05,
                                 stroke_color=COMP_B, stroke_width=3.2, fill_color=COMP_B, fill_opacity=0.14).move_to([1.25, -1.25, 0])
        lbl_b = T("B", 28, COMP_B, weight=BOLD).move_to(box_b)
        self.add(badge, tag, cell, sugar, box_a, lbl_a, box_b, lbl_b)
        # Slide sugar smoothly inside cell without straddling the left border
        self.play(sugar.animate.move_to([-2.75, -0.35, 0]), run_time=4.2, rate_func=smooth)

        # Sugar breaks into soft gray blur cloud between cell and A/B
        self.at("cells break sugar apart")
        frags = VGroup(*[Dot(sugar.get_center() + np.array([ox, oy, 0]), radius=0.085, color=TAG)
                         for ox, oy in [(-0.2, 0.12), (0.18, 0.16), (0.05, -0.18), (0.28, -0.05)]])
        self.play(FadeOut(sugar), FadeIn(blur), FadeIn(frags), run_time=0.55)

        self.at("reuse its carbon")
        self.play(
            frags[0].animate.move_to(box_a.get_left() + RIGHT * 0.35 + UP * 0.18),
            frags[1].animate.move_to(box_a.get_right() + LEFT * 0.35 - UP * 0.15),
            frags[2].animate.move_to(box_b.get_left() + RIGHT * 0.35 + UP * 0.15),
            frags[3].animate.move_to(box_b.get_right() + LEFT * 0.35 - UP * 0.15),
            run_time=0.85,
        )

        self.at("identify each tagged compound")
        ref_a = chip("known compound", TEXT, size=22).move_to([4.25, 0.55, 0])
        ref_b = chip("known compound", TEXT, size=22).move_to([4.25, -1.25, 0])
        chk_a = make_check([6.0, 0.55, 0], size=0.28, color=PASS)
        chk_b = make_check([6.0, -1.25, 0], size=0.28, color=PASS)
        self.play(FadeIn(ref_a), FadeIn(ref_b), run_time=0.45)
        self.play(Create(chk_a), Create(chk_b), run_time=0.45)

        # Enzyme slowing slightly (C-arcs open to the LEFT so dots enter the open mouth)
        self.at("heavier atoms")
        self.play(
            FadeOut(cell), FadeOut(blur), FadeOut(frags), FadeOut(box_a), FadeOut(lbl_a),
            FadeOut(box_b), FadeOut(lbl_b), FadeOut(ref_a), FadeOut(ref_b),
            FadeOut(chk_a), FadeOut(chk_b),
            run_time=0.35,
        )
        enz_g = Arc(radius=0.52, start_angle=-0.7 * PI, angle=1.4 * PI, arc_center=[0.35, 0.65, 0],
                    stroke_color=TEXT, stroke_width=4.0)
        enz_t = Arc(radius=0.52, start_angle=-0.7 * PI, angle=1.4 * PI, arc_center=[0.35, -0.75, 0],
                    stroke_color=TEXT, stroke_width=4.0)
        enz_lbl = T("enzyme", 26, TEXT).move_to([0.35, 1.55, 0])
        d_ord = Dot([-3.8, 0.65, 0], radius=0.18, color=GRAY)
        d_hvy = Dot([-3.8, -0.75, 0], radius=0.18, color=TAG)
        l_ord = T("ordinary", 24, GRAY).move_to([-4.95, 0.65, 0])
        l_hvy = T("heavier", 24, TAG).move_to([-4.95, -0.75, 0])
        slow_lbl = T("slightly slower", 24, TAG).move_to([2.95, -0.75, 0])
        self.play(FadeIn(enz_g), FadeIn(enz_t), FadeIn(enz_lbl),
                  FadeIn(d_ord), FadeIn(d_hvy), FadeIn(l_ord), FadeIn(l_hvy), run_time=0.45)

        t_enz = ValueTracker(0.0)
        d_ord.add_updater(lambda m: m.move_to([-3.8 + min(t_enz.get_value() / 0.68, 1.0) * 4.0, 0.65, 0]))
        d_hvy.add_updater(lambda m: m.move_to([-3.8 + t_enz.get_value() * 4.0, -0.75, 0]))
        self.play(t_enz.animate.set_value(1.0), FadeIn(slow_lbl, run_time=1.0), run_time=3.1, rate_func=linear)
        d_ord.clear_updaters()
        d_hvy.clear_updaters()

        # Radioactive decay dot bar (clears enzyme graphic so nothing sits frozen)
        self.at("radioactive tags decay")
        self.play(
            FadeOut(enz_g), FadeOut(enz_t), FadeOut(enz_lbl),
            FadeOut(d_ord), FadeOut(d_hvy), FadeOut(l_ord), FadeOut(l_hvy), FadeOut(slow_lbl),
            run_time=0.35,
        )
        decay_lbl = T("correct for decay", 30, TAG, weight=BOLD).move_to([0.0, 0.55, 0])
        dec_dots = VGroup(*[Dot(radius=0.18, color=TAG) for _ in range(10)]).arrange(RIGHT, buff=0.28).move_to([0.0, -0.35, 0])
        self.play(FadeIn(decay_lbl), FadeIn(dec_dots), run_time=0.35)
        rng = _rng(61)
        order = rng.permutation(10)
        for idx in order[:6]:
            self.play(dec_dots[int(idx)].animate.set_opacity(0.12), run_time=0.28)
        self.finish()


# ------------------------------------------------------------------ S12: Graduate enabled
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # 1. Photosynthesis: neutral algae flask + GOLD product spots (flask visible from t=0)
        flask = VGroup(
            RoundedRectangle(corner_radius=0.35, width=1.9, height=1.7,
                             stroke_color=TEXT, stroke_width=2.8, fill_color=GRAY, fill_opacity=0.14),
            Rectangle(width=0.65, height=0.65, stroke_color=TEXT, stroke_width=2.8,
                      fill_color=GRAY, fill_opacity=0.10).shift(UP * 1.15),
        )
        p_spots = VGroup(*[Dot(radius=0.095, color=TAG).move_to(flask[0].get_center() + np.array([ox, oy, 0]))
                           for ox, oy in [(-0.42, 0.25), (0.35, 0.15), (-0.15, -0.35), (0.4, -0.3)]])
        p_lbl = T("photosynthesis", 26, TEXT, weight=BOLD).next_to(flask[0], DOWN, buff=0.32)
        g_photo = VGroup(flask, p_spots, p_lbl).move_to([-4.25, -0.45, 0])
        p_spots.set_opacity(0.0)
        self.add(badge, tag, flask, p_lbl, p_spots)

        # Helper for a tiny bacteriophage silhouette perched on top of a bacterial cell oval
        def make_phage(top_pt, color):
            head = RegularPolygon(n=6, radius=0.19, stroke_color=color, stroke_width=2.4,
                                  fill_color=color, fill_opacity=0.22).move_to(top_pt + UP * 0.34)
            stem = Line(head.get_bottom(), top_pt + UP * 0.01, stroke_color=color, stroke_width=2.6)
            leg_l = Line(top_pt + UP * 0.10, top_pt + LEFT * 0.16, stroke_color=color, stroke_width=2.0)
            leg_r = Line(top_pt + UP * 0.10, top_pt + RIGHT * 0.16, stroke_color=color, stroke_width=2.0)
            for m in (head, stem, leg_l, leg_r):
                m.layout_ok = True
            return VGroup(head, stem, leg_l, leg_r)

        # 2. DNA evidence: two paired bacterium + phage panels (DNA inside vs coat outside)
        cell_in = Ellipse(width=2.0, height=0.92, stroke_color=TEXT, stroke_width=2.5, fill_color=GRAY, fill_opacity=0.10)
        phage_in = make_phage(cell_in.get_top(), GRAY)
        in_dots = VGroup(*[Dot(radius=0.07, color=TAG).move_to(cell_in.get_center() + np.array([ox, oy, 0]))
                           for ox, oy in [(-0.35, 0.08), (0.05, -0.14), (0.38, 0.06)]])
        in_lbl = T("DNA inside", 22, TAG).next_to(cell_in, RIGHT, buff=0.18)
        panel_in = VGroup(cell_in, phage_in, in_dots, in_lbl)

        cell_out = Ellipse(width=2.0, height=0.92, stroke_color=TEXT, stroke_width=2.5, fill_color=GRAY, fill_opacity=0.10)
        phage_out = make_phage(cell_out.get_top(), TAG)
        out_dots = VGroup(*[Dot(radius=0.062, color=TAG).move_to(phage_out[0].get_center() + np.array([ox, oy, 0]))
                            for ox, oy in [(-0.07, 0.05), (0.07, 0.05), (0.0, -0.06)]])
        out_lbl = T("coat outside", 22, GRAY).next_to(cell_out, RIGHT, buff=0.18)
        panel_out = VGroup(cell_out, phage_out, out_dots, out_lbl)

        dna_panels = VGroup(panel_in, panel_out).arrange(DOWN, buff=0.45)
        dna_lbl = T("DNA evidence", 26, TEXT, weight=BOLD).next_to(dna_panels, DOWN, buff=0.28)
        g_dna = VGroup(dna_panels, dna_lbl).move_to([0.25, -0.25, 0])

        # 3. Protein renewal: cell with GRAY blocks gradually replaced by mix
        rcell = RoundedRectangle(corner_radius=0.25, width=2.45, height=2.15,
                                 stroke_color=TEXT, stroke_width=2.8, fill_color=TEXT, fill_opacity=0.04)
        blocks = VGroup(*[
            Square(side_length=0.36, stroke_color=GRAY, stroke_width=2.0,
                   fill_color=GRAY, fill_opacity=0.55)
            for _ in range(9)
        ]).arrange_in_grid(3, 3, buff=0.14).move_to(rcell)
        ren_lbl = T("protein renewal", 26, TEXT, weight=BOLD).next_to(rcell, DOWN, buff=0.32)
        g_ren = VGroup(rcell, blocks, ren_lbl).move_to([4.5, -0.45, 0])

        self.at("photosynthesis")
        self.play(p_spots.animate.set_opacity(1.0), run_time=0.7)

        self.at("dna")
        self.play(FadeIn(g_dna, shift=UP * 0.15), run_time=0.55)

        self.at("protein renewal")
        self.play(FadeIn(g_ren, shift=UP * 0.15), run_time=0.4)
        self.play(
            *[blocks[i].animate.set_fill(TAG, 0.85).set_stroke(TAG, 2.2) for i in (1, 3, 5, 6, 8)],
            run_time=0.95,
        )
        self.finish()


# ------------------------------------------------------------------ S13: Close
class S13Close(SpokenScene):
    def construct(self):
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.8, y_bottom=-2.65, spacing=1.42,
                        text_w=6.8, hex_h=0.62, level_size=22, title_size=22)
        dish = make_dish(center=(4.35, -0.25, 0), radius=1.7)
        arch = make_detector_arch(dish, color=TAG)
        dot = Dot([2.05, -0.25, 0], radius=0.14, color=TAG)
        self.add(lad, dish, arch, dot)

        # Fill the 4 rungs on the exact single-word cues from TASK.md
        self.at("a")
        self.play(FadeIn(lad.fill(0, "Tag atoms with detectable isotopes")), run_time=0.35)

        self.at("different")
        self.play(FadeIn(lad.fill(1, "Pulse, chase, stop, separate, measure")), run_time=0.35)

        self.at("of")
        self.play(FadeIn(lad.fill(2, "Compare labeled fractions, not counts")), run_time=0.35)

        self.at("atom")
        self.play(FadeIn(lad.fill(3, "Check background, identity, and assumptions")), run_time=0.35)

        # Calm motion: GOLD atom enters the dish compound and detector flashes GOLD
        self.play(
            dot.animate.move_to(dish.rim.get_center() + np.array([0.45, 0.25, 0])),
            arch.arch.animate.set_stroke(TAG, 8.0),
            arch.lbl.animate.set_color(TAG),
            run_time=1.8, rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------ S14: End Card
class S14End(EndCard):
    LINE = "A slightly different form of an atom lets scientists follow it through living cells."
