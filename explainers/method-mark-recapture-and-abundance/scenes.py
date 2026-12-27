"""
Mark-Recapture, From Bead Jar to Field Checks
============================================

COLOUR MAP (one colour per concept, kept identical in every scene):
  TEAL   (#3FB8C0) = unmarked individuals or beads
  GOLD   (#D4A843) = marks and marked individuals or beads
  BLUE             = sampling tools and sample containers (net, scoop, holding ring, search ring)
  GREY             = scenery and boundaries (pond border, reeds, jar, adjacent ponds, site squares)
  ORANGE           = sources of error, including movement out of the study area (always labelled)
  GREEN            = a confirmed check result (tag loss detected, marked animal found, alive but missed)
  TEXT   (white)   = arithmetic, estimated totals, timelines and neutral labels

ONE WORLD CARRIED ACROSS SCENES:
  A schematic pond cross-section (soft TEAL water tint, GREY border, GREY reed strokes) holding
  TEAL unmarked dots and GOLD marked dots that drift smoothly with fixed-seed motion behind the
  reeds. Beside the pond, one explanatory inset, readout or tool appears at a time.

WHAT CHANGES IN EACH SPOKEN SCENE (computed / driven from real state):
  s00_g7_hook       : Fixed-seed TEAL dots swim behind reeds; BLUE scan ring highlights only exposed dots; '?' appears.
  s02_g7_analogy    : Pond shrinks left; covered jar shows swirling beads; BLUE scoop lifts 20 marked (counter 0->20),
                      pours back to mix, then scoops exactly 5 (1 GOLD, 4 TEAL); arithmetic builds from 1/5 to 5x20≈100.
  s03_hs_steps      : Hex hops to High school; BLUE net gathers a first sample, marks turn GOLD, releases them to mix,
                      then gathers a second sample into a holding ring and highlights recaptures.
  s04_hs_assumptions: Mark enlarges for readability; border closes; 4 ORANGE boundary error icons appear & cross out;
                      dots drift past net equally; stacked observed vs estimated share bar outlines appear before fill.
  s06_col_formula   : Hex hops to College; share equality rearranges into Lincoln-Petersen formula; 50, 90, 20 drop into
                      slots and compute 50x90=4,500 then 4,500÷20=225.
  s07_col_predict   : BLUE net lowers; GOLD dots veer around net along ORANGE avoidance arcs while TEAL enter freely;
                      holding ring '90 total' and question card appear.
  s09_col_answer    : Holding ring snaps cleanly between 20, 10, 0, and >20 GOLD dots (no intermediate counts) beside
                      a 3-column ruled Field Tally Table with inline horizontal bars.
  s10_grad_controls : Hex hops to Graduate; magnified double-marked dot drops bar tag then both tags beside a ruled
                      Double-Tag Field Tally table (10 both, 10 round-only, ? no tags) and comparison strips.
  s11_grad_missing  : Border turns dashed ('open pond'); ruled 3-visit Field Sighting Log fills A, B (reed hide,
                      green 'gap = alive'), and C ('vanished' branching into died?, left?, missed?).
  s12_grad_enabled  : Schematic pond with one large GOLD fin tag labeled 'fisheries: estimate fish stocks'.
  s13_close         : Corner badge grows into full HopLadder(here=3); each rung's title fills on its spoken cue beside pond.
"""

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ shared config
LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
POND_WATER = "#18464B"


# ------------------------------------------------------------------ level badge
def level_badge(level_index):
    """Mini hop ladder inside x -6.3..-3.6, y 1.7..3.5 with level name to its right in GOLD bold 32."""
    x = -5.85
    half = 0.20
    y_bot = 1.98
    spacing = 0.42
    n = 4
    rung_y = lambda i: y_bot + i * spacing
    top = rung_y(n - 1)

    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, top + 0.22, 0], color=TEXT, stroke_width=2.8)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, rung_y(i), 0], [x + half, rung_y(i), 0], color=TEXT, stroke_width=3.5)
        for i in range(n)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold = Line([x - half * 0.85, rung_y(level_index), 0], [x + half * 0.85, rung_y(level_index), 0],
                color=GOLD, stroke_width=4.5)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hx = hex_mascot(0.32)
    hx.move_to([x, rung_y(level_index) + hx.height / 2 + 0.02, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    if label.width > 1.95:
        label = T(LEVEL_NAMES[level_index], size=int(32 * 1.95 / label.width), color=GOLD, weight=BOLD)
    label.move_to([-5.42, 2.62, 0], aligned_edge=LEFT)
    label.layout_ok = True

    badge = VGroup(rails, rungs, gold, hx, label)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold = gold
    badge.hx = hx
    badge.label = label
    badge.x_lad = x
    badge.rung_y = rung_y
    badge.level_index = level_index
    badge.set_z_index(10)
    return badge


def hop_badge(scene, badge, to_index, run_time=0.6):
    """Hop Hex up one rung on the mini badge, move gold, swap level name, single subtle scale pulse."""
    new_y = badge.rung_y(to_index)
    new_label = T(LEVEL_NAMES[to_index], size=32, color=GOLD, weight=BOLD)
    if new_label.width > 1.95:
        new_label = T(LEVEL_NAMES[to_index], size=int(32 * 1.95 / new_label.width), color=GOLD, weight=BOLD)
    new_label.move_to([-5.42, 2.62, 0], aligned_edge=LEFT)
    new_label.layout_ok = True

    target_hx = np.array([badge.x_lad, new_y + badge.hx.height / 2 + 0.02, 0])
    scene.play(
        badge.hx.animate(path_arc=-1.0).move_to(target_hx),
        badge.gold.animate.move_to([badge.x_lad, new_y, 0]),
        swap(badge.label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.remove(badge.label)
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = to_index
    scene.play(badge.animate.scale(1.18), rate_func=there_and_back, run_time=0.22)


# ------------------------------------------------------------------ schematic pond
def make_reeds(center, w, h, seed=11, n_clusters=4):
    """A few simple GREY reed strokes along the bottom and lower sides of the pond."""
    rng = np.random.default_rng(seed)
    cx, cy = center[0], center[1]
    reeds = VGroup()
    xs = np.linspace(cx - w * 0.36, cx + w * 0.36, n_clusters)
    for x0 in xs:
        n_blades = int(rng.integers(3, 5))
        for _ in range(n_blades):
            bx = x0 + rng.uniform(-0.18, 0.18)
            by = cy - h * 0.48
            height = h * rng.uniform(0.32, 0.62)
            lean = rng.uniform(-0.22, 0.22)
            blade = CubicBezier(
                [bx, by, 0],
                [bx + lean * 0.4, by + height * 0.35, 0],
                [bx + lean * 0.9, by + height * 0.72, 0],
                [bx + lean, by + height, 0],
                color=GREY, stroke_width=4.0,
            )
            blade.set_opacity(0.95)
            blade.layout_ok = True
            reeds.add(blade)
    reeds.set_z_index(2)
    return reeds


def make_pond(center=(0, -0.25, 0), w=10.2, h=4.8, n_unmarked=32, n_marked=0,
              seed=7, dot_r=0.10, dashed=False, n_reeds=4):
    """Reusable schematic pond cross-section with smoothly drifting individuals."""
    rng = np.random.default_rng(seed)
    c = np.array([center[0], center[1], 0.0], dtype=float)
    water = RoundedRectangle(
        corner_radius=0.55, width=w, height=h,
        fill_color=POND_WATER, fill_opacity=0.88,
        stroke_width=0,
    ).move_to(c)
    water.set_z_index(-2)
    water.layout_ok = True

    if dashed:
        raw = RoundedRectangle(corner_radius=0.55, width=w, height=h, stroke_color=GREY, stroke_width=3.5).move_to(c)
        border = DashedVMobject(raw, num_dashes=42, dashed_ratio=0.55)
    else:
        border = RoundedRectangle(
            corner_radius=0.55, width=w, height=h,
            fill_opacity=0, stroke_color=GREY, stroke_width=3.5,
        ).move_to(c)
    border.set_z_index(3)
    border.layout_ok = True

    reeds = make_reeds(c, w, h, seed=seed + 3, n_clusters=n_reeds)

    # Create dots with initial velocities
    dots = VGroup()
    pad_x, pad_y = w * 0.43, h * 0.40
    total = n_unmarked + n_marked
    for i in range(total):
        is_marked = i >= n_unmarked
        col = GOLD if is_marked else TEAL
        d = Dot(radius=dot_r, color=col)
        d.move_to([c[0] + rng.uniform(-pad_x, pad_x), c[1] + rng.uniform(-pad_y, pad_y), 0])
        ang = rng.uniform(0, TAU)
        spd = rng.uniform(0.48, 0.88)
        d.vel = np.array([np.cos(ang) * spd, np.sin(ang) * spd, 0.0])
        d.is_marked = is_marked
        d.layout_ok = True
        dots.add(d)
    dots.set_z_index(1)

    pond = VGroup(water, dots, reeds, border)
    pond.water = water
    pond.dots = dots
    pond.reeds = reeds
    pond.border = border
    pond.p_center = c
    pond.p_w = w
    pond.p_h = h
    pond.avoid_net = None
    pond.swim_on = True

    def swim(mob, dt):
        if not mob.swim_on or dt <= 0:
            return
        ct = mob.water.get_center()
        rx = mob.water.width * 0.44
        ry = mob.water.height * 0.41
        for d in mob.dots:
            p = d.get_center() + d.vel * dt
            # Gentle bounce off pond interior walls
            dx, dy = p[0] - ct[0], p[1] - ct[1]
            if dx > rx:
                p[0] = ct[0] + rx
                d.vel[0] = -abs(d.vel[0])
            elif dx < -rx:
                p[0] = ct[0] - rx
                d.vel[0] = abs(d.vel[0])
            if dy > ry:
                p[1] = ct[1] + ry
                d.vel[1] = -abs(d.vel[1])
            elif dy < -ry:
                p[1] = ct[1] - ry
                d.vel[1] = abs(d.vel[1])
            # Optional net-avoidance repulsion for marked dots
            if mob.avoid_net is not None and d.is_marked:
                nc = mob.avoid_net.get_center()
                diff = p - nc
                dist = float(np.linalg.norm(diff[:2]))
                rad = 1.45
                if 1e-4 < dist < rad:
                    push = diff / dist
                    p += push * (rad - dist) * 2.5 * dt
                    d.vel = d.vel + push * 1.4 * dt
                    spd = float(np.linalg.norm(d.vel[:2]))
                    if spd > 0.9:
                        d.vel *= 0.9 / spd
            d.move_to(p)

    pond.add_updater(swim)
    return pond


def make_net(radius=0.82, handle_len=1.55, color=BLUE):
    """Simple schematic sampling net (ring + handle, no people/hands)."""
    ring = Circle(radius=radius, stroke_color=color, stroke_width=4.0, fill_color=color, fill_opacity=0.14)
    handle = Line(ring.get_top() + LEFT * 0.05, ring.get_top() + UP * handle_len + RIGHT * 0.35,
                  stroke_color=color, stroke_width=5.0)
    handle.set_cap_style(CapStyleType.ROUND)
    g = VGroup(handle, ring)
    g.ring = ring
    g.handle = handle
    g.set_z_index(4)
    return g


def make_scoop(radius=0.58, handle_len=1.05, color=BLUE):
    """Simple schematic scoop (arc cup + straight handle)."""
    cup = Arc(radius=radius, start_angle=PI, angle=PI, stroke_color=color, stroke_width=4.5,
              fill_color=color, fill_opacity=0.16)
    handle = Line(cup.get_right(), cup.get_right() + UR * handle_len * 0.72,
                  stroke_color=color, stroke_width=5.0)
    handle.set_cap_style(CapStyleType.ROUND)
    g = VGroup(cup, handle)
    g.cup = cup
    g.handle = handle
    g.set_z_index(5)
    return g


def make_jar(center=(0.1, -0.35, 0), w=3.2, h=4.2, n_teal=14, n_gold=0, seed=21):
    """Opaque covered GREY jar with a small round window showing a few beads shifting past."""
    rng = np.random.default_rng(seed)
    c = np.array(center, dtype=float)
    body = RoundedRectangle(
        corner_radius=0.35, width=w, height=h,
        fill_color="#2A2F36", fill_opacity=1.0,
        stroke_color=GREY, stroke_width=4.0,
    ).move_to(c)
    neck = RoundedRectangle(
        corner_radius=0.12, width=w * 0.62, height=0.45,
        fill_color="#2A2F36", fill_opacity=1.0,
        stroke_color=GREY, stroke_width=3.5,
    ).next_to(body, UP, buff=-0.06)
    lid = RoundedRectangle(
        corner_radius=0.10, width=w * 0.72, height=0.34,
        fill_color=GREY, fill_opacity=0.92,
        stroke_color=TEXT, stroke_width=2.0,
    ).next_to(neck, UP, buff=-0.05)

    win_r = min(w, h) * 0.29
    win_c = c + DOWN * 0.15
    win_bg = Circle(radius=win_r, fill_color="#12181E", fill_opacity=1.0,
                    stroke_color=GREY, stroke_width=3.0).move_to(win_c)
    win_ring = Circle(radius=win_r, fill_opacity=0, stroke_color=GREY, stroke_width=3.2).move_to(win_c)

    beads = VGroup()
    for i in range(n_teal + n_gold):
        col = GOLD if i >= n_teal else TEAL
        b = Dot(radius=0.11, color=col)
        rad = rng.uniform(0.05, win_r - 0.18)
        ang = rng.uniform(0, TAU)
        b.move_to(win_c + np.array([np.cos(ang) * rad, np.sin(ang) * rad, 0]))
        vang = rng.uniform(0, TAU)
        spd = rng.uniform(0.35, 0.75)
        b.vel = np.array([np.cos(vang) * spd, np.sin(vang) * spd, 0.0])
        b.layout_ok = True
        beads.add(b)

    jar = VGroup(body, neck, lid, win_bg, beads, win_ring)
    jar.body = body
    jar.lid = lid
    jar.win_bg = win_bg
    jar.win_ring = win_ring
    jar.beads = beads
    jar.swirl = 1.0

    def swirl_beads(mob, dt):
        wc = mob.win_bg.get_center()
        max_r = win_r - 0.16
        for b in mob.beads:
            p = b.get_center() + b.vel * dt * mob.swirl
            rel = p - wc
            r = float(np.linalg.norm(rel[:2]))
            if r > max_r:
                nrm = rel / r
                p = wc + nrm * max_r
                # Reflect velocity
                b.vel = b.vel - 2.0 * np.dot(b.vel, nrm) * nrm
            b.move_to(p)

    jar.add_updater(swirl_beads)
    for m in (body, neck, lid, win_bg, win_ring):
        m.layout_ok = True
    return jar


def cross_out(mob, color=ORANGE, stroke=4.2):
    """Return a crisp diagonal cross centred on an icon, with a clear minimum height."""
    c = mob.get_center()
    hw = max(mob.width / 2 + 0.05, 0.26)
    hh = max(mob.height / 2 + 0.05, 0.26)
    x1 = Line(c + np.array([-hw, hh, 0]), c + np.array([hw, -hh, 0]), color=color, stroke_width=stroke)
    x2 = Line(c + np.array([hw, hh, 0]), c + np.array([-hw, -hh, 0]), color=color, stroke_width=stroke)
    g = VGroup(x1, x2)
    g.layout_ok = True
    return g


# ------------------------------------------------------------------ icon builders (no people/animals)
def icon_fin_tag():
    """Unnumbered GOLD fin tag."""
    body = RoundedRectangle(corner_radius=0.14, width=1.15, height=0.52,
                            fill_color=GOLD, fill_opacity=0.22, stroke_color=GOLD, stroke_width=3.5)
    hole = Circle(radius=0.07, stroke_color=GOLD, stroke_width=2.5, fill_opacity=0).move_to(body.get_left() + RIGHT * 0.22)
    pin = Line(hole.get_center() + LEFT * 0.05, hole.get_center() + LEFT * 0.42, stroke_color=GOLD, stroke_width=3.5)
    g = VGroup(pin, body, hole)
    g.layout_ok = True
    return g


def icon_leg_band():
    """Unnumbered GOLD leg band (open cylindrical ring)."""
    ring = Ellipse(width=0.72, height=0.38, stroke_color=GOLD, stroke_width=4.0, fill_color=GOLD, fill_opacity=0.22)
    back = ArcBetweenPoints(ring.get_left(), ring.get_right(), angle=-0.8, stroke_color=GOLD, stroke_width=3.5)
    band = VGroup(ring, back)
    band.layout_ok = True
    return band


def icon_trail_camera():
    """Simple trail camera icon (no animals, no people)."""
    cam = RoundedRectangle(corner_radius=0.12, width=0.95, height=0.72,
                           fill_color="#2A2F36", fill_opacity=1.0, stroke_color=GREY, stroke_width=3.2)
    lens = Circle(radius=0.18, stroke_color=BLUE, stroke_width=3.2, fill_color="#12181E", fill_opacity=1.0).move_to(cam.get_center() + DOWN * 0.05)
    sensor = Circle(radius=0.06, fill_color=GREY, fill_opacity=0.9, stroke_width=0).move_to(cam.get_center() + UP * 0.22)
    strap = Line(cam.get_left() + LEFT * 0.28, cam.get_left(), stroke_color=GREY, stroke_width=5.0)
    strap2 = Line(cam.get_right(), cam.get_right() + RIGHT * 0.28, stroke_color=GREY, stroke_width=5.0)
    g = VGroup(strap, strap2, cam, lens, sensor)
    g.layout_ok = True
    return g


def icon_caliper_and_band():
    """Small caliper beside an unnumbered GOLD leg band."""
    beam = Line(LEFT * 0.55, RIGHT * 0.55, stroke_color=TEXT, stroke_width=4.0)
    jaw1 = Line(LEFT * 0.45, LEFT * 0.45 + DOWN * 0.48, stroke_color=TEXT, stroke_width=4.0)
    jaw2 = Line(RIGHT * 0.08, RIGHT * 0.08 + DOWN * 0.48, stroke_color=TEXT, stroke_width=4.0)
    cal = VGroup(beam, jaw1, jaw2)
    band = icon_leg_band().scale(0.65).next_to(cal, RIGHT, buff=0.22).shift(DOWN * 0.08)
    g = VGroup(cal, band)
    g.layout_ok = True
    return g


def icon_blank_table():
    """Schematic table icon with blank cells."""
    w, h = 1.28, 0.84
    outer = Rectangle(width=w, height=h, stroke_color=GREY, stroke_width=3.0, fill_color="#1C2229", fill_opacity=1.0)
    lines = VGroup(
        Line(outer.get_left() + UP * h / 6, outer.get_right() + UP * h / 6, stroke_color=GREY, stroke_width=2.2),
        Line(outer.get_left() + DOWN * h / 6, outer.get_right() + DOWN * h / 6, stroke_color=GREY, stroke_width=2.2),
        Line(outer.get_top() + LEFT * w / 6, outer.get_bottom() + LEFT * w / 6, stroke_color=GREY, stroke_width=2.2),
        Line(outer.get_top() + RIGHT * w / 6, outer.get_bottom() + RIGHT * w / 6, stroke_color=GREY, stroke_width=2.2),
    )
    g = VGroup(outer, lines)
    g.layout_ok = True
    return g


def icon_site_grid():
    """Schematic grid of GRAY site squares (no marks, digits, or sighting codes)."""
    squares = VGroup(*[
        Square(side_length=0.28, stroke_color=GREY, stroke_width=2.5, fill_color=GREY, fill_opacity=0.22)
        for _ in range(9)
    ]).arrange_in_grid(3, 3, buff=0.08)
    squares.layout_ok = True
    return squares


# ================================================================== SCENES
class S00G7Hook(SpokenScene):
    def construct(self):
        pond = make_pond(center=(-0.35, -0.35, 0), w=9.8, h=5.0, n_unmarked=38, n_marked=0, seed=7, n_reeds=5)
        lab = T("pond individuals", size=28, color=TEAL).next_to(pond.water, UP, buff=0.18).shift(LEFT * 1.2)
        tag = scope_tag("schematic")

        self.play(FadeIn(pond), FadeIn(lab), FadeIn(tag), run_time=0.8)

        # On 'one visit misses many', a brief BLUE scan ring highlights only exposed dots
        self.at("one visit misses many")
        scan_c = pond.water.get_center() + LEFT * 0.9 + UP * 0.55
        scan_ring = Circle(radius=1.35, stroke_color=BLUE, stroke_width=4.5, fill_color=BLUE, fill_opacity=0.12).move_to(scan_c)
        scan_ring.set_z_index(5)
        scan_ring.layout_ok = True
        scan_lab = T("one visit", size=28, color=BLUE).next_to(scan_ring, UP, buff=0.14)
        scan_lab.set_z_index(8)
        self.play(Create(scan_ring), FadeIn(scan_lab), run_time=0.55)
        self.play(scan_ring.animate.scale(1.08), rate_func=there_and_back, run_time=0.55)

        # On 'How can scientists estimate', a TEXT '?' chip appears beside the pond
        self.at("how can scientists estimate")
        q_chip = boxed_label("?", color=TEXT, size=48, box=(1.1, 1.1), stroke=3.5, fill_opacity=0.18)
        q_chip.move_to([5.55, 1.25, 0])
        q_chip.set_z_index(6)
        self.play(FadeOut(scan_ring), FadeOut(scan_lab), FadeIn(q_chip, scale=0.85), run_time=0.5)

        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Mark-Recapture, From Bead Jar to Field Checks"


class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        pond = make_pond(center=(0, -0.35, 0), w=10.2, h=4.8, n_unmarked=30, n_marked=0, seed=7, n_reeds=4)
        self.add(badge, pond)

        # Slide pond left and bring in opaque covered jar
        jar = make_jar(center=(0.15, -0.55, 0), w=3.2, h=4.0, n_teal=12, n_gold=0, seed=21)
        tag = scope_tag("schematic")
        self.play(
            pond.animate.scale(0.42).move_to([-4.2, -0.75, 0]),
            FadeIn(jar, shift=UP * 0.2),
            FadeIn(tag),
            run_time=0.9,
        )

        # Cue 'capture' (transcript: "marker capture")
        self.at("capture")
        mr_lab = T("mark-recapture", size=34, color=TEXT, weight=BOLD).move_to([0.15, 3.22, 0])
        self.play(FadeIn(mr_lab, shift=DOWN * 0.1), run_time=0.45)

        # Cue 'paint 20 beads gold'
        self.at("paint 20 beads gold")
        scoop = make_scoop(radius=0.92, handle_len=0.72).move_to([3.85, 1.15, 0])
        batch = VGroup(*[Dot(radius=0.068, color=TEAL) for _ in range(20)]).arrange_in_grid(4, 5, buff=0.06)
        batch.move_to([scoop.cup.get_center()[0], scoop.cup.get_top()[1] - 0.34, 0])
        batch.set_z_index(6)
        for b in batch:
            b.layout_ok = True

        marked_vt = ValueTracker(0)
        marked_cnt = counter("{:.0f} marked", marked_vt, at=[3.85, -0.35, 0], size=30, color=TEXT)

        def sync_batch_color(mob):
            k = int(round(marked_vt.get_value()))
            for idx, b in enumerate(mob):
                b.set_color(GOLD if idx < k else TEAL)

        batch.add_updater(sync_batch_color)
        self.play(FadeIn(scoop), FadeIn(batch), FadeIn(marked_cnt), run_time=0.45)
        self.play(
            marked_vt.animate.set_value(20),
            run_time=0.95,
            rate_func=linear,
        )
        batch.remove_updater(sync_batch_color)
        for b in batch:
            b.set_color(GOLD)

        # Cue 'return them' — lift lid slightly, arc scoop up beside mouth (full size),
        # tilt scoop to pour 20 beads in a staggered stream into the jar, THEN show gold
        # beads inside the window and close the lid back down.
        self.at("return them")
        rng = np.random.default_rng(42)
        wc = jar.win_bg.get_center()
        gold_in_win = VGroup()
        for _ in range(5):
            gb = Dot(radius=0.11, color=GOLD)
            rad = rng.uniform(0.05, 0.65)
            ang = rng.uniform(0, TAU)
            gb.move_to(wc + np.array([np.cos(ang) * rad, np.sin(ang) * rad, 0]))
            vang = rng.uniform(0, TAU)
            spd = rng.uniform(0.55, 0.95)
            gb.vel = np.array([np.cos(vang) * spd, np.sin(vang) * spd, 0.0])
            gb.set_opacity(0.0)
            gb.layout_ok = True
            gold_in_win.add(gb)
            jar.beads.add(gb)

        lid_rest = jar.lid.get_center().copy()
        pour_pos = np.array([2.05, 1.90, 0.0])
        mouth_pos = np.array([jar.body.get_center()[0], jar.lid.get_bottom()[1] - 0.05, 0.0])
        batch_delta = batch.get_center() - scoop.get_center()

        self.play(FadeOut(marked_cnt), run_time=0.18)
        self.play(
            jar.lid.animate.move_to(lid_rest + LEFT * 1.18 + UP * 0.24).rotate(0.14),
            scoop.animate(path_arc=0.25).move_to(pour_pos),
            batch.animate(path_arc=0.25).move_to(pour_pos + batch_delta),
            run_time=0.52,
        )
        # Tilt the scoop toward the jar mouth while pouring the 20 beads in a staggered stream
        pour_anims = []
        for idx, b in enumerate(batch):
            jx = rng.uniform(-0.22, 0.22)
            target = mouth_pos + np.array([jx, -0.10, 0.0])
            pour_anims.append(
                b.animate(path_arc=0.45).move_to(target).set_opacity(0.0)
            )
        self.play(
            scoop.animate.rotate(0.72, about_point=scoop.cup.get_center()),
            LaggedStart(*pour_anims, lag_ratio=0.04, run_time=0.72),
            run_time=0.75,
        )
        # Only after the beads drop into the open jar neck do gold beads appear in the window
        self.play(
            *[gb.animate.set_opacity(1.0) for gb in gold_in_win],
            jar.lid.animate.rotate(-0.14).move_to(lid_rest),
            FadeOut(scoop),
            FadeOut(batch),
            run_time=0.42,
        )
        jar.swirl = 1.6
        self.wait(0.35)
        jar.swirl = 1.0

        # Cue 'scoop 5'
        self.at("scoop five")
        scoop2 = make_scoop(radius=0.80, handle_len=0.95).move_to([3.85, 1.18, 0])
        five = VGroup(
            Dot(radius=0.105, color=GOLD),
            Dot(radius=0.105, color=TEAL),
            Dot(radius=0.105, color=TEAL),
            Dot(radius=0.105, color=TEAL),
            Dot(radius=0.105, color=TEAL),
        ).arrange(RIGHT, buff=0.075).move_to(scoop2.cup.get_center() + UP * 0.08)
        five.set_z_index(6)
        for b in five:
            b.layout_ok = True
        self.play(FadeIn(scoop2), FadeIn(five, shift=UP * 0.2), run_time=0.55)

        # Cue 'if one is gold'
        self.at("if one is gold")
        ratio_txt = T("1 in 5 gold", size=32, color=TEXT, weight=BOLD).move_to([3.95, 0.15, 0])
        self.play(FadeIn(ratio_txt, shift=UP * 0.1), run_time=0.4)

        # Cue 'five times'
        self.at("five times")
        est_txt = M("5 × 20 ≈ 100", size=34, color=TEXT).move_to([3.95, -0.80, 0])
        est_sub = T("beads (estimate)", size=28, color=TEXT).move_to([3.95, -1.35, 0])
        self.play(FadeIn(est_txt, shift=UP * 0.1), FadeIn(est_sub, shift=UP * 0.1), run_time=0.55)

        self.finish()


class S03HsSteps(SpokenScene):
    def construct(self):
        # Start on Grade 7 so the hop to High school is visible on "in our pond"
        badge = level_badge(0)
        pond = make_pond(center=(0, -0.35, 0), w=9.8, h=4.6, n_unmarked=32, n_marked=0, seed=7, n_reeds=4)
        self.add(badge, pond)

        # Hop immediately on "in our pond"
        self.at("in our pond")
        hop_badge(self, badge, 1, run_time=0.6)

        # Cue 'catch a first sample'
        self.at("catch a first sample")
        net = make_net(radius=0.88, handle_len=1.3).move_to([3.6, 0.65, 0])
        catch_c = np.array([-1.6, -0.15, 0.0])
        self.play(net.animate.move_to(catch_c + UP * 0.55), run_time=0.65)

        # Gather 8 dots into net ring and keep all other unmarked TEAL dots outside with clear margin
        first_dots = list(pond.dots[:8])
        other_dots = list(pond.dots[8:])
        pond.swim_on = False
        ring_c = net.ring.get_center()
        ring_keepout = net.ring.radius + 0.30
        ct = pond.water.get_center()
        rx = pond.water.width * 0.44
        ry = pond.water.height * 0.41
        offsets_8 = [
            np.array([0.42 * np.cos(a), 0.42 * np.sin(a), 0])
            for a in np.linspace(0, TAU, 8, endpoint=False)
        ]
        gather_anims = [d.animate.move_to(ring_c + off) for d, off in zip(first_dots, offsets_8)]
        for d in other_dots:
            p = d.get_center().copy()
            diff = p[:2] - ring_c[:2]
            dist = float(np.linalg.norm(diff))
            if dist < ring_keepout:
                nrm = diff / dist if dist > 1e-4 else np.array([1.0, 0.0])
                p[:2] = ring_c[:2] + nrm * ring_keepout
                p[0] = float(np.clip(p[0], ct[0] - rx, ct[0] + rx))
                p[1] = float(np.clip(p[1], ct[1] - ry, ct[1] + ry))
                gather_anims.append(d.animate.move_to(p))
        self.play(*gather_anims, run_time=0.55)

        # Cue 'mark each individual'
        self.at("mark each individual")
        lab1 = T("first catch, marked", size=28, color=GOLD, weight=BOLD).move_to([0.2, 2.38, 0])
        lab1.set_z_index(8)
        for d in first_dots:
            d.is_marked = True
        self.play(*[d.animate.set_color(GOLD) for d in first_dots], FadeIn(lab1), run_time=0.6)

        # Cue 'release them to mix'
        self.at("release them to mix")
        self.play(FadeOut(lab1), FadeOut(net), run_time=0.4)
        rng = np.random.default_rng(19)
        mix_targets = [
            np.array([rng.uniform(-4.1, 4.1), rng.uniform(-2.0, 1.3), 0.0])
            for _ in first_dots
        ]
        self.play(*[d.animate.move_to(tgt) for d, tgt in zip(first_dots, mix_targets)], run_time=0.85)
        pond.swim_on = True

        # Cue 'catch a second sample'
        self.at("catch a second sample")
        net2 = make_net(radius=0.88, handle_len=1.3).move_to([1.6, 0.35, 0])
        self.play(FadeIn(net2, shift=RIGHT * 0.6), run_time=0.55)

        pond.swim_on = False
        holding = Circle(radius=0.95, stroke_color=BLUE, stroke_width=4.0, fill_color=BLUE, fill_opacity=0.14)
        holding.move_to([2.1, -0.25, 0])
        holding.set_z_index(4)
        holding.layout_ok = True
        lab2 = T("second catch", size=28, color=BLUE, weight=BOLD).move_to([2.1, 2.38, 0])
        lab2.set_z_index(8)

        # Select 3 marked (recaptures) + 5 unmarked into holding ring
        second_gold = list(first_dots[:3])
        second_teal = list(pond.dots[8:13])
        hc = holding.get_center()
        pos_g = [hc + np.array([0.36 * np.cos(a), 0.36 * np.sin(a), 0]) for a in [0.4, 2.5, 4.5]]
        pos_t = [hc + np.array([0.62 * np.cos(a), 0.62 * np.sin(a), 0]) for a in np.linspace(0, TAU, 5, endpoint=False)]
        self.play(
            FadeOut(net2),
            FadeIn(holding),
            FadeIn(lab2),
            *[d.animate.move_to(p) for d, p in zip(second_gold, pos_g)],
            *[d.animate.move_to(p) for d, p in zip(second_teal, pos_t)],
            run_time=0.75,
        )

        # Cue 'called recaptures'
        self.at("called recaptures")
        recap_lab = T("recaptures", size=28, color=GOLD, weight=BOLD).move_to([2.1, -3.02, 0])
        recap_lab.set_z_index(8)
        recap_ptr = Arrow(recap_lab.get_top() + UP * 0.06, holding.get_bottom() + DOWN * 0.06,
                          color=GOLD, stroke_width=3.2, buff=0, max_tip_length_to_length_ratio=0.14)
        recap_ptr.set_z_index(7)
        recap_ptr.layout_ok = True
        self.play(FadeIn(recap_lab), Create(recap_ptr), *[d.animate.scale(1.35) for d in second_gold], run_time=0.5)
        self.play(*[d.animate.scale(1 / 1.35) for d in second_gold], run_time=0.35)

        self.finish()


class S04HsAssumptions(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        pond = make_pond(center=(-1.65, -0.35, 0), w=6.1, h=4.2, n_unmarked=22, n_marked=8, seed=13, n_reeds=4)
        self.add(badge, pond)

        # Cue 'marks must stay readable'
        self.at("marks must stay readable")
        pond.swim_on = False
        hero = pond.dots[-1]
        hero.move_to([-1.55, 0.25, 0])
        mark_lab = T("readable mark", size=28, color=TEXT, weight=BOLD).move_to([-1.65, 2.22, 0])
        mark_lab.set_z_index(8)
        self.play(hero.animate.scale(2.4), FadeIn(mark_lab), run_time=0.55)
        self.play(hero.animate.scale(1 / 2.4), run_time=0.35)
        pond.swim_on = True

        # Cue 'stay closed'
        self.at("stay closed")
        closed_lab = T("assumed closed", size=28, color=TEXT, weight=BOLD).next_to(pond.water, UP, buff=0.18)
        closed_lab.set_z_index(8)
        self.play(
            swap(mark_lab, closed_lab, run_time=0.45),
            pond.border.animate.set_stroke(width=6.0, color=GREY),
            run_time=0.45,
        )

        # Four ORANGE error icons clearly outside border, crossed out one per word
        def error_icon(symbol_mob, text_str, pos, lab_dir, lab_buff=0.16):
            g = VGroup(symbol_mob)
            lb = T(text_str, size=24, color=ORANGE, weight=BOLD).next_to(symbol_mob, lab_dir, buff=lab_buff)
            g.add(lb)
            g.move_to(pos)
            g.set_z_index(7)
            return g, symbol_mob

        # arrivals (left border, inward arrow)
        self.at("arrivals")
        a_sym = Arrow(LEFT * 0.42, RIGHT * 0.14, color=ORANGE, stroke_width=4.5, buff=0)
        a_grp, a_s = error_icon(a_sym, "arrivals", [-5.48, 0.22, 0], UP, lab_buff=0.34)
        a_x = cross_out(a_s)
        self.play(FadeIn(a_grp), Create(a_x), run_time=0.32)
        self.play(a_s.animate.scale(1.18), rate_func=there_and_back, run_time=0.18)

        # departures (right border, outward arrow)
        self.at("departures")
        d_sym = Arrow(LEFT * 0.14, RIGHT * 0.42, color=ORANGE, stroke_width=4.5, buff=0)
        d_grp, d_s = error_icon(d_sym, "departures", [2.42, 0.22, 0], UP, lab_buff=0.34)
        d_x = cross_out(d_s)
        self.play(FadeIn(d_grp), Create(d_x), run_time=0.32)
        self.play(d_s.animate.scale(1.18), rate_func=there_and_back, run_time=0.18)

        # births (bottom left, plus)
        self.at("births")
        b_sym = T("+", size=38, color=ORANGE, weight=BOLD)
        b_grp, b_s = error_icon(b_sym, "births", [-3.25, -2.95, 0], LEFT)
        b_x = cross_out(b_s)
        self.play(FadeIn(b_grp), Create(b_x), run_time=0.32)
        self.play(b_s.animate.scale(1.18), rate_func=there_and_back, run_time=0.18)

        # deaths (bottom right, X)
        self.at("deaths")
        t_sym = T("×", size=38, color=ORANGE, weight=BOLD)
        t_grp, t_s = error_icon(t_sym, "deaths", [-0.15, -2.95, 0], RIGHT)
        t_x = cross_out(t_s)
        self.play(FadeIn(t_grp), Create(t_x), run_time=0.32)
        self.play(t_s.animate.scale(1.18), rate_func=there_and_back, run_time=0.18)

        # Cue 'with equal capture chance'
        # GOLD and TEAL dots drift past BLUE net at equal rates AND both bar outlines appear
        # BEFORE 'marked share' is spoken.
        self.at("with equal capture chance")
        net = make_net(radius=0.66, handle_len=0.95).move_to([-1.65, -0.35, 0])
        eq_lab = T("equal capture chance", size=24, color=BLUE, weight=BOLD).next_to(pond.water, DOWN, buff=0.18)
        eq_lab.set_z_index(8)

        rc = net.ring.get_center().copy()
        gold_pass = [d for d in pond.dots if d.is_marked][:4]
        teal_pass = [d for d in pond.dots if not d.is_marked][:4]
        pass_dots = []
        for g_d, t_d in zip(gold_pass, teal_pass):
            pass_dots.append(g_d)
            pass_dots.append(t_d)

        lane_span = 2.25
        lane_specs = []
        for idx, d in enumerate(pass_dots):
            d.vel = np.array([0.0, 0.0, 0.0])
            dir_x = 1.0 if idx % 2 == 0 else -1.0
            y_off = -0.30 + (idx % 4) * 0.20
            x_rel = -lane_span + (idx / len(pass_dots)) * (2.0 * lane_span)
            d.move_to([rc[0] + x_rel, rc[1] + y_off, 0.0])
            lane_specs.append([d, dir_x, 1.0, y_off])

        def stream_through_net(mob, dt):
            if dt <= 0:
                return
            nrc = mob.ring.get_center()
            for spec in lane_specs:
                d, dir_x, spd, y_off = spec
                p = d.get_center()
                nx = p[0] + dir_x * spd * dt
                if nx > nrc[0] + lane_span:
                    nx = nrc[0] - lane_span
                elif nx < nrc[0] - lane_span:
                    nx = nrc[0] + lane_span
                d.move_to([nx, nrc[1] + y_off, 0.0])

        net.add_updater(stream_through_net)

        # Stacked share bar outlines in the right third (no numbers on either bar)
        bar_w = 3.75
        bar_h = 0.62
        frac = 20.0 / 90.0  # schematic visual alignment matching worked example ratio
        bx = 4.02
        top_y = 0.45
        bot_y = -1.25

        top_outline = Rectangle(
            width=bar_w, height=bar_h,
            fill_opacity=0.0,
            stroke_color=TEXT, stroke_width=2.8,
        ).move_to([bx, top_y, 0])
        top_outline.set_z_index(5)
        top_outline.layout_ok = True
        top_lab = T("second catch (observed)", size=24, color=TEXT, weight=BOLD).next_to(top_outline, UP, buff=0.16)
        top_lab.set_z_index(6)

        bot_raw = Rectangle(width=bar_w, height=bar_h, stroke_color=TEXT, stroke_width=2.6).move_to([bx, bot_y, 0])
        bot_outline = DashedVMobject(bot_raw, num_dashes=34, dashed_ratio=0.58)
        bot_outline.set_z_index(4)
        bot_outline.layout_ok = True
        bot_lab = T("whole pond (estimated)", size=24, color=TEXT, weight=BOLD).next_to(bot_raw, UP, buff=0.16)
        bot_lab.set_z_index(6)

        self.play(
            FadeOut(a_grp), FadeOut(a_x), FadeOut(d_grp), FadeOut(d_x),
            FadeOut(b_grp), FadeOut(b_x), FadeOut(t_grp), FadeOut(t_x),
            FadeIn(net), FadeIn(eq_lab),
            Create(top_outline), FadeIn(top_lab),
            Create(bot_outline), FadeIn(bot_lab),
            run_time=0.65,
        )

        # Cue 'marked share' — stop streaming, enclose a discrete sample of 2 GOLD + 7 TEAL dots
        # (2/9 ≈ 22% gold) inside the BLUE net while keeping all other pond dots outside the net ring,
        # and fill top bar GOLD left + TEAL right with crisp vertical white tick.
        self.at("marked share")
        net.remove_updater(stream_through_net)
        sample_gold = [d for d in pond.dots if d.is_marked][:2]
        sample_teal = [d for d in pond.dots if not d.is_marked][:7]
        sample_all = sample_gold + sample_teal
        sample_set = set(sample_all)

        # Restore drifting velocities for any former lane dots that are NOT in the net sample
        rng_out = np.random.default_rng(53)
        for d in pond.dots:
            if d in sample_set:
                d.vel = np.array([0.0, 0.0, 0.0])
            elif float(np.linalg.norm(d.vel[:2])) < 0.05:
                ang = rng_out.uniform(0, TAU)
                spd = rng_out.uniform(0.45, 0.80)
                d.vel = np.array([np.cos(ang) * spd, np.sin(ang) * spd, 0.0])

        nrc = net.ring.get_center().copy()
        ring_keepout = net.ring.radius + 0.26
        sample_targets = [
            nrc + np.array([-0.16, 0.0, 0.0]),
            nrc + np.array([0.16, 0.0, 0.0]),
        ]
        for ang in np.linspace(PI / 2.0, PI / 2.0 + TAU, 7, endpoint=False):
            sample_targets.append(nrc + np.array([0.45 * np.cos(ang), 0.45 * np.sin(ang), 0.0]))

        def push_outside_net(pos, vel):
            p = pos.copy()
            v = vel.copy()
            diff = p[:2] - nrc[:2]
            dist = float(np.linalg.norm(diff))
            if dist < ring_keepout:
                nrm = diff / dist if dist > 1e-4 else np.array([-1.0, 0.0])
                p[:2] = nrc[:2] + nrm * ring_keepout
                vn = float(np.dot(v[:2], nrm))
                if vn < 0:
                    v[:2] = v[:2] - 2.0 * vn * nrm
            return p, v

        dot_move_anims = [
            d.animate.move_to(tgt) for d, tgt in zip(sample_all, sample_targets)
        ]
        for d in pond.dots:
            if d not in sample_set:
                safe_p, safe_v = push_outside_net(d.get_center(), d.vel)
                if float(np.linalg.norm(safe_p - d.get_center())) > 1e-3:
                    d.vel = safe_v
                    dot_move_anims.append(d.animate.move_to(safe_p))

        split_x = bx - bar_w / 2.0 + bar_w * frac
        top_g = Rectangle(
            width=bar_w * frac, height=bar_h - 0.05,
            fill_color=GOLD, fill_opacity=0.95, stroke_width=0,
        ).move_to([bx - bar_w / 2.0 + (bar_w * frac) / 2.0, top_y, 0])
        top_t = Rectangle(
            width=bar_w * (1.0 - frac), height=bar_h - 0.05,
            fill_color=TEAL, fill_opacity=0.88, stroke_width=0,
        ).move_to([split_x + (bar_w * (1.0 - frac)) / 2.0, top_y, 0])
        top_tick = Line([split_x, top_y - bar_h / 2.0 - 0.10, 0], [split_x, top_y + bar_h / 2.0 + 0.10, 0],
                        color=TEXT, stroke_width=3.6)
        for m in (top_g, top_t, top_tick):
            m.layout_ok = True
        top_g.set_z_index(3)
        top_t.set_z_index(3)
        top_tick.set_z_index(6)

        self.play(FadeIn(top_g), FadeIn(top_t), Create(top_tick), *dot_move_anims, run_time=0.55)

        def keep_outside_net(mob, dt):
            for d in mob.dots:
                if d in sample_set:
                    continue
                p, v = push_outside_net(d.get_center(), d.vel)
                d.move_to(p)
                d.vel = v

        pond.add_updater(keep_outside_net)

        # Cue 'estimates marked share' — guide line down + fill bottom bar aligned beneath top tick
        self.at("estimates marked share")
        guide = DashedLine(
            [split_x, top_y - bar_h / 2.0 - 0.10, 0],
            [split_x, bot_y + bar_h / 2.0 + 0.05, 0],
            color=TEXT, stroke_width=2.0, dash_length=0.10,
        ).set_opacity(0.55)
        guide.set_z_index(2)
        guide.layout_ok = True

        bot_g = Rectangle(
            width=bar_w * frac, height=bar_h - 0.05,
            fill_color=GOLD, fill_opacity=0.78, stroke_width=0,
        ).move_to([bx - bar_w / 2.0 + (bar_w * frac) / 2.0, bot_y, 0])
        bot_t = Rectangle(
            width=bar_w * (1.0 - frac), height=bar_h - 0.05,
            fill_color=TEAL, fill_opacity=0.68, stroke_width=0,
        ).move_to([split_x + (bar_w * (1.0 - frac)) / 2.0, bot_y, 0])
        bot_tick = Line([split_x, bot_y - bar_h / 2.0 - 0.08, 0], [split_x, bot_y + bar_h / 2.0 + 0.08, 0],
                        color=TEXT, stroke_width=3.2)
        for m in (bot_g, bot_t, bot_tick):
            m.layout_ok = True
        bot_g.set_z_index(3)
        bot_t.set_z_index(3)
        bot_tick.set_z_index(6)

        self.play(Create(guide), FadeIn(bot_g), FadeIn(bot_t), Create(bot_tick), run_time=0.60)

        self.finish()


class S06ColFormula(SpokenScene):
    def construct(self):
        # Start on High school (1) so Hex hops to College (2) on "setting those shares"
        badge = level_badge(1)
        pond = make_pond(center=(-3.35, -0.62, 0), w=5.6, h=4.1, n_unmarked=20, n_marked=7, seed=13, n_reeds=3)
        self.add(badge, pond)

        self.at("setting those shares")
        hop_badge(self, badge, 2, run_time=0.6)

        eq_shares = T("recaptures ÷ second catch\n= first catch ÷ total", size=28, color=TEXT, line_spacing=1.15)
        eq_shares.move_to([3.0, 0.55, 0])
        self.play(FadeIn(eq_shares, shift=UP * 0.12), run_time=0.55)

        # Rearrange into Lincoln-Petersen formula
        self.at("formula")
        lp_title = T("Lincoln-Petersen", size=30, color=GOLD, weight=BOLD).move_to([3.0, 1.55, 0])
        lp_head = T("Estimated total =", size=28, color=TEXT).move_to([3.0, 0.65, 0])
        lp_num = T("(first catch × second catch)", size=28, color=TEXT).move_to([3.0, 0.05, 0])
        lp_div = Line([1.0, -0.35, 0], [5.0, -0.35, 0], color=TEXT, stroke_width=2.8)
        lp_den = T("recaptures", size=28, color=GOLD).move_to([3.0, -0.78, 0])
        lp_group = VGroup(lp_head, lp_num, lp_div, lp_den)
        self.play(
            swap(eq_shares, lp_group, run_time=0.65),
            FadeIn(lp_title),
            run_time=0.65,
        )

        # Drop 50, 90, 20 into slots as spoken
        self.at("mark 50")
        n50 = M("50", size=34, color=GOLD).move_to([1.95, 0.05, 0])
        times_s = M("×", size=32, color=TEXT).move_to([3.0, 0.05, 0])
        q90 = M("?", size=34, color=TEXT).move_to([4.05, 0.05, 0])
        num_slots = VGroup(n50, times_s, q90)
        self.play(swap(lp_num, num_slots, run_time=0.4), run_time=0.4)

        self.at("later catch 90")
        n90 = M("90", size=34, color=BLUE).move_to([4.05, 0.05, 0])
        self.play(swap(q90, n90, run_time=0.35), run_time=0.35)

        self.at("20 are marked")
        n20 = M("20", size=34, color=GOLD).move_to([3.0, -0.78, 0])
        self.play(swap(lp_den, n20, run_time=0.35), run_time=0.35)

        # Replace with 50 × 90 = 4,500
        self.at("50 times 90")
        step1 = M("50 × 90 = 4,500", size=32, color=TEXT).move_to([3.0, -1.65, 0])
        self.play(FadeIn(step1, shift=UP * 0.1), run_time=0.45)

        # Replace with 4,500 ÷ 20 = 225 and end with label
        self.at("divide by 20")
        step2 = M("4,500 ÷ 20 = 225", size=32, color=TEXT).move_to([3.0, -1.65, 0])
        final_lab = T("Estimated total: 225", size=32, color=TEXT, weight=BOLD).move_to([3.0, -2.42, 0])
        self.play(swap(step1, step2, run_time=0.45), run_time=0.45)
        self.play(FadeIn(final_lab, shift=UP * 0.1), run_time=0.45)

        self.finish()


def _predict_world():
    """Shared picture for s07_col_predict and s08_pause."""
    pond = make_pond(center=(-3.35, -0.62, 0), w=5.6, h=4.0, n_unmarked=20, n_marked=8, seed=13, n_reeds=3)
    net = make_net(radius=0.72, handle_len=1.05).move_to([-2.4, -0.62, 0])
    # Use a strict exclusion updater covering BOTH the net rim and handle
    pond.avoid_net = None
    ring_c = net.ring.get_center().copy()
    ring_keepout = net.ring.radius + 0.56
    h_start = net.handle.get_start()[:2].copy()
    h_end = net.handle.get_end()[:2].copy()
    h_vec = h_end - h_start
    h_len2 = float(np.dot(h_vec, h_vec))
    handle_keepout = 0.42

    def _push_outside(p, vel):
        # 1) Keep clear of net ring
        diff = p[:2] - ring_c[:2]
        dist = float(np.linalg.norm(diff))
        if dist < ring_keepout:
            nrm = diff / dist if dist > 1e-4 else np.array([-1.0, 0.0])
            p[:2] = ring_c[:2] + nrm * ring_keepout
            vn = float(np.dot(vel[:2], nrm))
            if vn < 0:
                vel[:2] = vel[:2] - 2.0 * vn * nrm
        # 2) Keep clear of net handle segment
        if h_len2 > 1e-6:
            t = float(np.clip(np.dot(p[:2] - h_start, h_vec) / h_len2, 0.0, 1.0))
            closest = h_start + t * h_vec
            hdiff = p[:2] - closest
            hdist = float(np.linalg.norm(hdiff))
            if hdist < handle_keepout:
                hnrm = hdiff / hdist if hdist > 1e-4 else np.array([-1.0, 0.0])
                p[:2] = closest + hnrm * handle_keepout
                vn = float(np.dot(vel[:2], hnrm))
                if vn < 0:
                    vel[:2] = vel[:2] - 2.0 * vn * hnrm
        return p, vel

    # Push any marked dots starting inside the keepout zone cleanly outside
    for d in pond.dots:
        if d.is_marked:
            p, v = _push_outside(d.get_center().copy(), d.vel.copy())
            d.move_to(p)
            d.vel = v

    def enforce_avoid(mob, dt):
        if not mob.swim_on:
            return
        for d in mob.dots:
            if d.is_marked:
                p, v = _push_outside(d.get_center().copy(), d.vel.copy())
                d.move_to(p)
                d.vel = v

    pond.add_updater(enforce_avoid)

    # ORANGE avoidance curved arrows curving around the net rim (with clear arrowheads)
    arc1 = Arc(radius=1.08, start_angle=PI * 1.38, angle=-PI * 0.72, arc_center=ring_c,
               stroke_color=ORANGE, stroke_width=3.2)
    arc1.add_tip(tip_length=0.18, tip_width=0.15)
    arc2 = Arc(radius=1.08, start_angle=-PI * 0.35, angle=PI * 0.70, arc_center=ring_c,
               stroke_color=ORANGE, stroke_width=3.2)
    arc2.add_tip(tip_length=0.18, tip_width=0.15)
    arc1.layout_ok = True
    arc2.layout_ok = True
    arc1.set_z_index(5)
    arc2.set_z_index(5)

    # Attach 'avoid net' label right on/beside the left avoidance arc (with subtle dark pill)
    avoid_txt = T("avoid net", size=22, color=ORANGE, weight=BOLD)
    avoid_pill = RoundedRectangle(
        corner_radius=0.08, width=avoid_txt.width + 0.18, height=avoid_txt.height + 0.12,
        fill_color="#12181E", fill_opacity=0.88, stroke_color=ORANGE, stroke_width=1.6,
    )
    avoid_lab = VGroup(avoid_pill, avoid_txt.move_to(avoid_pill.get_center()))
    avoid_lab.move_to([ring_c[0] - 1.72, ring_c[1] + 0.76, 0])
    avoid_lab.set_z_index(8)
    avoid_pill.layout_ok = True

    # Holding ring at right-middle with neutral placeholder dots + '?' (no recapture answer revealed)
    holding_ring = Circle(radius=0.68, stroke_color=BLUE, stroke_width=4.0, fill_color=BLUE, fill_opacity=0.14)
    holding_ring.move_to([1.35, -0.55, 0])
    holding_ring.layout_ok = True
    hc = holding_ring.get_center()
    placeholder_dots = VGroup()
    for n_r, rad in ((8, 0.28), (14, 0.50)):
        for k in range(n_r):
            ang = k * TAU / n_r + 0.2
            pd = Dot(radius=0.048, color="#6B7E91").move_to(hc + np.array([np.cos(ang) * rad, np.sin(ang) * rad, 0]))
            pd.set_opacity(0.62)
            pd.layout_ok = True
            placeholder_dots.add(pd)
    q_mark = T("?", size=38, color=TEXT, weight=BOLD).move_to(hc)
    q_mark.set_z_index(6)
    q_mark.layout_ok = True
    ring_lab = T("90 total", size=26, color=BLUE, weight=BOLD).next_to(holding_ring, DOWN, buff=0.14)

    # Formula at right
    f_head = T("Estimated total =", size=28, color=TEXT).move_to([3.4, 1.35, 0])
    f_num = M("(50 × 90)", size=30, color=TEXT).move_to([3.4, 0.78, 0])
    f_div = Line([2.0, 0.42, 0], [4.8, 0.42, 0], color=TEXT, stroke_width=2.6)
    f_den = T("recaptures", size=30, color=GOLD, weight=BOLD).move_to([3.4, 0.0, 0])
    formula = VGroup(f_head, f_num, f_div, f_den)
    formula.den = f_den

    return pond, net, VGroup(arc1, arc2, avoid_lab), VGroup(holding_ring, placeholder_dots, q_mark, ring_lab), formula


class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        pond, net, arcs, holding, formula = _predict_world()
        self.add(badge, pond, net, arcs, holding, formula)

        self.at("will the population estimate")
        q = question_card("Estimate too high or low?", y=-2.85, size=32)
        q.question.move_to([2.95, -2.28, 0])
        self.play(FadeIn(q.question, shift=UP * 0.12), run_time=0.45)

        self.finish()


class S08Pause(PredictPause):
    QUESTION = "Estimate too high or low?"
    SECONDS = 4.5
    CARD = {"y": -2.85, "size": 32}

    def construct(self):
        pond, net, arcs, holding, formula = _predict_world()
        pulse(formula.den, base=1.0, amp=0.15, speed=3.5)
        self.add(pond, net, arcs, holding, formula)
        q_lab = T(self.QUESTION, size=32, color=TEXT, weight=BOLD).move_to([2.95, -2.28, 0])
        self.add(q_lab)
        ring, run = countdown(self.SECONDS, center=(5.95, -2.95, 0), radius=0.42, color=GOLD)
        self.add(ring)
        self.play(run)
        self.finish()


class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        # Left third: schematic pond with BLUE '90 total' holding ring holding exactly 90 dots;
        # keep '90 total' strictly ABOVE the pond and '<k> marked' strictly BELOW the pond
        # so no reeds or moving dots ever cross either label.
        pond = make_pond(center=(-3.95, -0.42, 0), w=4.2, h=3.08, n_unmarked=14, n_marked=4, seed=13, n_reeds=3)
        self.add(badge, pond)

        ring_c = np.array([-3.95, -0.42, 0.0])
        ring_r = 1.22
        holding = Circle(
            radius=ring_r, stroke_color=BLUE, stroke_width=4.0,
            fill_color="#12181E", fill_opacity=0.84,
        ).move_to(ring_c)
        holding.set_z_index(4)
        holding.layout_ok = True
        ring_lab = T("90 total", size=26, color=BLUE, weight=BOLD).next_to(pond.water, UP, buff=0.16)
        ring_lab.set_z_index(8)

        # Pack exactly 90 dots in 5 concentric rings (6 + 12 + 18 + 24 + 30 = 90)
        ring_dots = VGroup()
        counts = [(6, 0.24), (12, 0.46), (18, 0.68), (24, 0.90), (30, 1.09)]
        rng = np.random.default_rng(31)
        dot_positions = []
        for n_ring, rad in counts:
            for k in range(n_ring):
                ang = k * TAU / n_ring + 0.15
                dot_positions.append(ring_c + np.array([np.cos(ang) * rad, np.sin(ang) * rad, 0.0]))
        perm = rng.permutation(len(dot_positions))
        for idx in range(90):
            d = Dot(radius=0.062, color=TEAL).move_to(dot_positions[perm[idx]])
            d.layout_ok = True
            ring_dots.add(d)
        ring_dots.set_z_index(5)

        def set_marked_count(k):
            for i, d in enumerate(ring_dots):
                d.set_color(GOLD if i < k else TEAL)

        # Baseline starts at 20 GOLD dots
        set_marked_count(20)
        count_lab = T("20 marked", size=26, color=GOLD, weight=BOLD).next_to(pond.water, DOWN, buff=0.18)
        count_lab.set_z_index(8)
        self.add(holding, ring_dots, ring_lab, count_lab)

        # Right two-thirds: ruled 3-column Field Tally Table
        x0, x1 = -1.38, 6.18
        xc1, xc2 = 0.52, 2.55  # column dividers (wide enough for 'Recaptures' header)
        bar_x0 = xc2 + 2.16    # shared left edge for all inline horizontal bars
        tbl_top, tbl_bot = 1.62, -1.98
        hdr_bot = 0.92
        row_h = (hdr_bot - tbl_bot) / 4.0  # 0.725 each

        title = T("Field tally (50 × 90 = 4,500)", size=28, color=TEXT, weight=BOLD).move_to([(x0 + x1) / 2, 2.08, 0])
        panel = Rectangle(
            width=x1 - x0, height=tbl_top - tbl_bot,
            fill_color="#141B22", fill_opacity=0.95,
            stroke_color=GREY, stroke_width=2.4,
        ).move_to([(x0 + x1) / 2, (tbl_top + tbl_bot) / 2, 0])
        hdr_bg = Rectangle(
            width=x1 - x0, height=tbl_top - hdr_bot,
            fill_color="#25303C", fill_opacity=1.0,
            stroke_color=GREY, stroke_width=1.8,
        ).move_to([(x0 + x1) / 2, (tbl_top + hdr_bot) / 2, 0])

        grid = VGroup()
        for xv in (xc1, xc2):
            grid.add(Line([xv, tbl_top, 0], [xv, tbl_bot, 0], color=GREY, stroke_width=1.8))
        for r in range(1, 4):
            yv = hdr_bot - r * row_h
            grid.add(Line([x0, yv, 0], [x1, yv, 0], color=GREY, stroke_width=1.6))
        for m in (panel, hdr_bg, *grid):
            m.layout_ok = True

        hy = (tbl_top + hdr_bot) / 2
        h_run = T("Run", size=24, color=TEXT, weight=BOLD).move_to([x0 + 0.18, hy, 0], aligned_edge=LEFT)
        h_rec = T("Recaptures", size=24, color=TEXT, weight=BOLD).move_to([(xc1 + xc2) / 2, hy, 0])
        h_est = T("Estimate", size=24, color=TEXT, weight=BOLD).move_to([xc2 + 0.18, hy, 0], aligned_edge=LEFT)

        def row_y(idx):
            return hdr_bot - (idx + 0.5) * row_h

        # Row 1 (baseline already present on scene start)
        r0y = row_y(0)
        r1_run = T("Baseline", size=24, color=TEXT).move_to([x0 + 0.18, r0y, 0], aligned_edge=LEFT)
        r1_rec = Text("20", font="Menlo", font_size=24, color=GOLD, weight=BOLD).move_to([(xc1 + xc2) / 2, r0y, 0])
        r1_est = Text("225", font="Menlo", font_size=24, color=TEXT).move_to([xc2 + 0.16, r0y, 0], aligned_edge=LEFT)
        r1_bar = Rectangle(width=0.68, height=0.26, fill_color=TEXT, fill_opacity=0.88, stroke_width=0)
        r1_bar.move_to([bar_x0, r0y, 0], aligned_edge=LEFT)
        r1_bar.layout_ok = True
        row1 = VGroup(r1_run, r1_rec, r1_est, r1_bar)

        self.add(title, panel, hdr_bg, grid, h_run, h_rec, h_est, row1)

        # Cue 'with 10 recaptures' — snap straight 20 -> 10 (no intermediate integers!)
        self.at("with 10 recaptures")
        set_marked_count(10)
        new_lab10 = T("10 marked", size=26, color=ORANGE, weight=BOLD).move_to(count_lab.get_center())
        new_lab10.set_z_index(8)

        r1y = row_y(1)
        r2_run = T("Avoids net", size=24, color=TEXT).move_to([x0 + 0.18, r1y, 0], aligned_edge=LEFT)
        r2_rec = Text("10", font="Menlo", font_size=24, color=ORANGE, weight=BOLD).move_to([(xc1 + xc2) / 2, r1y, 0])
        r2_est_num = Text("450", font="Menlo", font_size=24, color=TEXT).move_to([xc2 + 0.16, r1y, 0], aligned_edge=LEFT)
        r2_est_hi = T("(high)", size=23, color=ORANGE, weight=BOLD).next_to(r2_est_num, RIGHT, buff=0.10)
        r2_bar = Rectangle(width=1.36, height=0.26, fill_color=ORANGE, fill_opacity=0.92, stroke_width=0)
        r2_bar.move_to([bar_x0, r1y, 0], aligned_edge=LEFT)
        r2_bar.layout_ok = True
        row2 = VGroup(r2_run, r2_rec, r2_est_num, r2_est_hi, r2_bar)

        self.remove(count_lab)
        count_lab = new_lab10
        self.add(count_lab)
        self.play(FadeIn(row2, shift=UP * 0.08), run_time=0.45)

        # Cue 'with zero' — snap straight to 0 GOLD dots (all 90 TEAL)
        self.at("with zero")
        set_marked_count(0)
        new_lab0 = T("0 marked", size=26, color=ORANGE, weight=BOLD).move_to(count_lab.get_center())
        new_lab0.set_z_index(8)

        r2y = row_y(2)
        r3_run = T("Zero run", size=24, color=ORANGE).move_to([x0 + 0.18, r2y, 0], aligned_edge=LEFT)
        r3_rec = Text("0", font="Menlo", font_size=24, color=ORANGE, weight=BOLD).move_to([(xc1 + xc2) / 2, r2y, 0])
        r3_est = T("no estimate", size=24, color=ORANGE, weight=BOLD).move_to([xc2 + 0.16, r2y, 0], aligned_edge=LEFT)
        row3 = VGroup(r3_run, r3_rec, r3_est)

        self.remove(count_lab)
        count_lab = new_lab0
        self.add(count_lab)
        self.play(FadeIn(row3, shift=UP * 0.08), run_time=0.45)

        # Cue 'easier to catch' — snap straight to >20 GOLD dots (28 marked) as an example
        self.at("easier to catch")
        set_marked_count(28)
        new_lab_gt = T("e.g. > 20 marked", size=26, color=GOLD, weight=BOLD).move_to(count_lab.get_center())
        new_lab_gt.set_z_index(8)

        r3y = row_y(3)
        r4_run = T("Easier", size=24, color=TEXT).move_to([x0 + 0.18, r3y, 0], aligned_edge=LEFT)
        r4_rec = Text("e.g. > 20", font="Menlo", font_size=22, color=GOLD, weight=BOLD).move_to([(xc1 + xc2) / 2, r3y, 0])
        r4_est_num = Text("< 225", font="Menlo", font_size=23, color=TEXT).move_to([xc2 + 0.16, r3y, 0], aligned_edge=LEFT)
        r4_est_lo = T("(low)", size=22, color=ORANGE, weight=BOLD).next_to(r4_est_num, RIGHT, buff=0.08)
        r4_bar_raw = Rectangle(width=0.46, height=0.26, stroke_color=ORANGE, stroke_width=2.6)
        r4_bar_raw.move_to([bar_x0, r3y, 0], aligned_edge=LEFT)
        r4_bar = DashedVMobject(r4_bar_raw, num_dashes=12, dashed_ratio=0.6)
        r4_bar.layout_ok = True
        row4 = VGroup(r4_run, r4_rec, r4_est_num, r4_est_lo, r4_bar)

        self.remove(count_lab)
        count_lab = new_lab_gt
        self.add(count_lab)
        self.play(FadeIn(row4, shift=UP * 0.08), run_time=0.45)

        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        # Start on College (2), hop to Graduate (3) on first spoken words
        badge = level_badge(2)
        pond = make_pond(center=(-3.95, 0.72, 0), w=4.2, h=1.72, n_unmarked=12, n_marked=4, seed=17, n_reeds=2)
        self.add(badge, pond)

        # Magnified double-tag diagram card beneath pond on left third
        card_c = np.array([-3.95, -1.58, 0.0])
        diag_card = RoundedRectangle(
            corner_radius=0.18, width=4.2, height=2.35,
            fill_color="#141B22", fill_opacity=0.95,
            stroke_color=GREY, stroke_width=2.2,
        ).move_to(card_c)
        diag_card.layout_ok = True

        dm_dot = Dot(radius=0.38, color=GOLD).move_to(card_c + UP * 0.12)
        dm_dot.set_z_index(4)
        round_tag = Circle(
            radius=0.14, fill_color=GOLD, fill_opacity=1.0,
            stroke_color=TEXT, stroke_width=2.0,
        ).move_to(dm_dot.get_center() + LEFT * 0.44 + UP * 0.24)
        bar_tag = Rectangle(
            width=0.38, height=0.15, fill_color=GOLD, fill_opacity=1.0,
            stroke_color=TEXT, stroke_width=2.0,
        ).move_to(dm_dot.get_center() + RIGHT * 0.48 + UP * 0.24)
        round_lab = T("round", size=22, color=TEXT).next_to(round_tag, UP, buff=0.08)
        bar_lab = T("bar", size=22, color=TEXT).next_to(bar_tag, UP, buff=0.08)
        dm_lab = T("double-marked", size=24, color=GOLD, weight=BOLD).move_to(card_c + DOWN * 0.72)

        # Right two-thirds: Double-Tag Field Tally (same dark matte ruled style as s09)
        x0, x1 = -1.45, 6.05
        xc1, xc2 = 1.45, 3.05
        tbl_top, tbl_bot = 1.72, -1.18
        hdr_bot = 1.08
        row_h = (hdr_bot - tbl_bot) / 3.0  # 0.753 each

        title = T("Double-tag tally (50 marked, 90 caught)", size=26, color=TEXT, weight=BOLD).move_to([(x0 + x1) / 2, 2.16, 0])
        panel = Rectangle(
            width=x1 - x0, height=tbl_top - tbl_bot,
            fill_color="#141B22", fill_opacity=0.95,
            stroke_color=GREY, stroke_width=2.4,
        ).move_to([(x0 + x1) / 2, (tbl_top + tbl_bot) / 2, 0])
        hdr_bg = Rectangle(
            width=x1 - x0, height=tbl_top - hdr_bot,
            fill_color="#25303C", fill_opacity=1.0,
            stroke_color=GREY, stroke_width=1.8,
        ).move_to([(x0 + x1) / 2, (tbl_top + hdr_bot) / 2, 0])

        grid = VGroup()
        for xv in (xc1, xc2):
            grid.add(Line([xv, tbl_top, 0], [xv, tbl_bot, 0], color=GREY, stroke_width=1.8))
        for r in range(1, 3):
            yv = hdr_bot - r * row_h
            grid.add(Line([x0, yv, 0], [x1, yv, 0], color=GREY, stroke_width=1.6))
        for m in (panel, hdr_bg, *grid):
            m.layout_ok = True

        hy = (tbl_top + hdr_bot) / 2
        h_tags = T("Tags seen", size=24, color=TEXT, weight=BOLD).move_to([x0 + 0.22, hy, 0], aligned_edge=LEFT)
        h_cnt = T("Count", size=24, color=TEXT, weight=BOLD).move_to([(xc1 + xc2) / 2, hy, 0])
        h_stat = T("Status", size=24, color=TEXT, weight=BOLD).move_to([xc2 + 0.20, hy, 0], aligned_edge=LEFT)

        def row_y(idx):
            return hdr_bot - (idx + 0.5) * row_h

        def mini_round(pos, col=GOLD):
            c = Circle(radius=0.11, fill_color=col, fill_opacity=1.0, stroke_color=TEXT, stroke_width=1.5).move_to(pos)
            c.layout_ok = True
            return c

        def mini_bar(pos, col=GOLD):
            b = Rectangle(width=0.30, height=0.12, fill_color=col, fill_opacity=1.0, stroke_color=TEXT, stroke_width=1.5).move_to(pos)
            b.layout_ok = True
            return b

        self.add(diag_card, dm_dot, round_tag, bar_tag, round_lab, bar_lab, dm_lab,
                 title, panel, hdr_bg, grid, h_tags, h_cnt, h_stat)

        # Hop to Graduate on first spoken words
        self.at("lost marks")
        hop_badge(self, badge, 3, run_time=0.6)

        # Cue 'both' — Row 1: [round + bar icons] | 10 | recaptured
        self.at("both")
        r0y = row_y(0)
        r1_icons = VGroup(mini_round([x0 + 0.55, r0y, 0]), mini_bar([x0 + 1.05, r0y, 0]))
        r1_cnt = Text("10", font="Menlo", font_size=24, color=TEXT).move_to([(xc1 + xc2) / 2, r0y, 0])
        r1_stat = T("recaptured", size=24, color=TEXT).move_to([xc2 + 0.20, r0y, 0], aligned_edge=LEFT)
        self.play(FadeIn(r1_icons), FadeIn(r1_cnt), FadeIn(r1_stat), run_time=0.45)

        # Cue 'only the round one' — drop bar tag on magnified dot; Row 2 with blank Status
        self.at("only the round one")
        r1y = row_y(1)
        r2_icons = VGroup(mini_round([x0 + 0.55, r1y, 0]))
        r2_cnt = Text("10", font="Menlo", font_size=24, color=TEXT).move_to([(xc1 + xc2) / 2, r1y, 0])
        self.play(
            bar_tag.animate.shift(DOWN * 0.72 + RIGHT * 0.20).set_opacity(0.22),
            FadeOut(bar_lab),
            FadeIn(r2_icons), FadeIn(r2_cnt),
            run_time=0.55,
        )

        # Cue 'falling off' — Row 2 Status fills with 'loss caught' in GREEN
        self.at("falling off")
        r2_stat = T("loss caught", size=24, color=GREEN, weight=BOLD).move_to([xc2 + 0.20, r1y, 0], aligned_edge=LEFT)
        self.play(FadeIn(r2_stat), run_time=0.4)

        # Cue '450' — highlight Row 2 ORANGE with 'missed if bar-only' + ORANGE strip below table
        self.at("450")
        r2_hl = Rectangle(
            width=x1 - x0 - 0.06, height=row_h - 0.04,
            fill_color=ORANGE, fill_opacity=0.16,
            stroke_color=ORANGE, stroke_width=2.2,
        ).move_to([(x0 + x1) / 2, r1y, 0])
        r2_hl.set_z_index(1)
        r2_hl.layout_ok = True
        r2_note = T("missed if bar-only", size=22, color=ORANGE, weight=BOLD).move_to([xc2 + 0.20, r1y, 0], aligned_edge=LEFT)

        orange_strip = RoundedRectangle(
            corner_radius=0.10, width=x1 - x0, height=0.56,
            fill_color=ORANGE, fill_opacity=0.16,
            stroke_color=ORANGE, stroke_width=2.6,
        ).move_to([(x0 + x1) / 2, -2.44, 0])
        orange_strip.layout_ok = True
        orange_txt = T("Bar only: 10 → 450", size=26, color=ORANGE, weight=BOLD).move_to(orange_strip.get_center())

        self.play(
            FadeIn(r2_hl),
            swap(r2_stat, r2_note, run_time=0.4),
            FadeIn(orange_strip), FadeIn(orange_txt),
            run_time=0.5,
        )

        # Cue '225' — GREEN-bordered summary strip above ORANGE strip
        self.at("225")
        green_strip = RoundedRectangle(
            corner_radius=0.10, width=x1 - x0, height=0.56,
            fill_color=GREEN, fill_opacity=0.14,
            stroke_color=GREEN, stroke_width=2.6,
        ).move_to([(x0 + x1) / 2, -1.72, 0])
        green_strip.layout_ok = True
        green_txt = T("Either tag (10 + 10): 20 → 225", size=25, color=GREEN, weight=BOLD).move_to(green_strip.get_center())
        self.play(FadeIn(green_strip), FadeIn(green_txt), run_time=0.45)

        # Cue 'lose both' — drop both tags, dot turns plain TEAL; Row 3 in ORANGE inside table
        self.at("lose both")
        unm_lab = T("counted as unmarked", size=22, color=ORANGE, weight=BOLD).move_to(dm_lab.get_center())
        r2y = row_y(2)
        r3_icons = T("no tags", size=23, color=ORANGE).move_to([x0 + 0.22, r2y, 0], aligned_edge=LEFT)
        r3_cnt = Text("70", font="Menlo", font_size=24, color=ORANGE, weight=BOLD).move_to([(xc1 + xc2) / 2, r2y, 0])
        r3_stat = T("looks unmarked\n(? lost both)", size=22, color=ORANGE, weight=BOLD, line_spacing=0.98).move_to([xc2 + 0.20, r2y, 0], aligned_edge=LEFT)

        self.play(
            round_tag.animate.shift(DOWN * 0.72 + LEFT * 0.20).set_opacity(0.0),
            bar_tag.animate.set_opacity(0.0),
            FadeOut(round_lab),
            dm_dot.animate.set_color(TEAL),
            swap(dm_lab, unm_lab, run_time=0.4),
            FadeIn(r3_icons), FadeIn(r3_cnt), FadeIn(r3_stat),
            run_time=0.6,
        )

        self.finish()


class S11GradMissing(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        # Left third: schematic pond
        pond = make_pond(center=(-4.0, -0.45, 0), w=4.1, h=3.6, n_unmarked=12, n_marked=5, seed=17, n_reeds=3)
        closed_lab = T("assumed closed", size=24, color=TEXT, weight=BOLD).next_to(pond.water, UP, buff=0.14)
        self.add(badge, pond, closed_lab)

        # Right two-thirds: 3-visit Sighting Log (dark matte ruled style matching s09/s10)
        x0, x1 = -1.45, 6.05
        # Columns: Tag | V1 | V2 | V3 | Read
        xc_tag, xc_v1, xc_v2, xc_v3 = -0.35, 0.85, 2.05, 3.25
        tbl_top, tbl_bot = 1.68, -1.08
        hdr_bot = 1.12
        leg_bot = 0.72
        row_h = (leg_bot - tbl_bot) / 3.0  # 0.60 each

        title = T("Field sighting log", size=28, color=TEXT, weight=BOLD).move_to([(x0 + x1) / 2, 2.12, 0])
        panel = Rectangle(
            width=x1 - x0, height=tbl_top - tbl_bot,
            fill_color="#141B22", fill_opacity=0.95,
            stroke_color=GREY, stroke_width=2.4,
        ).move_to([(x0 + x1) / 2, (tbl_top + tbl_bot) / 2, 0])
        hdr_bg = Rectangle(
            width=x1 - x0, height=tbl_top - hdr_bot,
            fill_color="#25303C", fill_opacity=1.0,
            stroke_color=GREY, stroke_width=1.8,
        ).move_to([(x0 + x1) / 2, (tbl_top + hdr_bot) / 2, 0])
        leg_bg = Rectangle(
            width=x1 - x0, height=hdr_bot - leg_bot,
            fill_color="#1B232C", fill_opacity=1.0,
            stroke_color=GREY, stroke_width=1.2,
        ).move_to([(x0 + x1) / 2, (hdr_bot + leg_bot) / 2, 0])

        grid = VGroup()
        for xv in (xc_tag, xc_v1, xc_v2, xc_v3):
            grid.add(Line([xv, tbl_top, 0], [xv, hdr_bot, 0], color=GREY, stroke_width=1.6))
            grid.add(Line([xv, leg_bot, 0], [xv, tbl_bot, 0], color=GREY, stroke_width=1.6))
        for r in range(1, 3):
            yv = leg_bot - r * row_h
            grid.add(Line([x0, yv, 0], [x1, yv, 0], color=GREY, stroke_width=1.5))
        for m in (panel, hdr_bg, leg_bg, *grid):
            m.layout_ok = True

        hy = (tbl_top + hdr_bot) / 2
        h_tag = T("Tag", size=24, color=TEXT, weight=BOLD).move_to([(x0 + xc_tag) / 2, hy, 0])
        h_v1 = T("V1", size=24, color=TEXT, weight=BOLD).move_to([(xc_tag + xc_v1) / 2, hy, 0])
        h_v2 = T("V2", size=24, color=TEXT, weight=BOLD).move_to([(xc_v1 + xc_v2) / 2, hy, 0])
        h_v3 = T("V3", size=24, color=TEXT, weight=BOLD).move_to([(xc_v2 + xc_v3) / 2, hy, 0])
        h_rd = T("Read", size=24, color=TEXT, weight=BOLD).move_to([xc_v3 + 0.18, hy, 0], aligned_edge=LEFT)

        ly = (hdr_bot + leg_bot) / 2
        leg_dot = Dot(radius=0.09, color=GOLD).move_to([x0 + 0.45, ly, 0])
        leg_dot.layout_ok = True
        leg_seen = T("= seen", size=22, color=TEXT).next_to(leg_dot, RIGHT, buff=0.12)
        leg_dash = Line([0, 0, 0], [0.28, 0, 0], color=GREY, stroke_width=4.0).move_to([x0 + 2.0, ly, 0])
        leg_dash.layout_ok = True
        leg_miss = T("= not seen", size=22, color=TEXT).next_to(leg_dash, RIGHT, buff=0.12)
        leg_ring = Circle(radius=0.12, stroke_color=GREEN, stroke_width=3.5, fill_opacity=0).move_to([x0 + 4.0, ly, 0])
        leg_ring.layout_ok = True
        leg_alive = T("= alive, not seen", size=22, color=TEXT).next_to(leg_ring, RIGHT, buff=0.12)

        def row_y(idx):
            return leg_bot - (idx + 0.5) * row_h

        def v_cx(col_idx):
            bounds = [(xc_tag, xc_v1), (xc_v1, xc_v2), (xc_v2, xc_v3)]
            return (bounds[col_idx][0] + bounds[col_idx][1]) / 2

        def seen_dot(col_idx, r_idx):
            d = Dot(radius=0.13, color=GOLD).move_to([v_cx(col_idx), row_y(r_idx), 0])
            d.layout_ok = True
            return d

        def miss_dash(col_idx, r_idx):
            l = Line([0, 0, 0], [0.34, 0, 0], color=GREY, stroke_width=4.5).move_to([v_cx(col_idx), row_y(r_idx), 0])
            l.layout_ok = True
            return l

        self.add(title, panel, hdr_bg, leg_bg, grid, h_tag, h_v1, h_v2, h_v3, h_rd,
                 leg_dot, leg_seen, leg_dash, leg_miss, leg_ring, leg_alive)

        # Cue 'not closed' — border turns dashed labeled 'open pond'
        self.at("not closed")
        dashed_b = DashedVMobject(
            RoundedRectangle(corner_radius=0.55, width=4.1, height=3.6, stroke_color=GREY, stroke_width=3.5).move_to(pond.water.get_center()),
            num_dashes=32, dashed_ratio=0.55,
        )
        dashed_b.set_z_index(3)
        dashed_b.layout_ok = True
        open_lab = T("open pond", size=24, color=TEXT, weight=BOLD).next_to(pond.water, UP, buff=0.14)
        self.play(swap(closed_lab, open_lab, run_time=0.45), Transform(pond.border, dashed_b), run_time=0.55)

        # Cue 'tag a is seen every visit' — Row 1 fills left to right
        self.at("tag a is seen every visit")
        a_lab = T("A", size=24, color=TEXT, weight=BOLD).move_to([(x0 + xc_tag) / 2, row_y(0), 0])
        a_v1, a_v2, a_v3 = seen_dot(0, 0), seen_dot(1, 0), seen_dot(2, 0)
        a_rd = T("all 3", size=24, color=TEXT).move_to([xc_v3 + 0.18, row_y(0), 0], aligned_edge=LEFT)
        self.play(FadeIn(a_lab), FadeIn(a_v1), run_time=0.25)
        self.play(FadeIn(a_v2), run_time=0.25)
        self.play(FadeIn(a_v3), FadeIn(a_rd), run_time=0.30)

        # Cue 'tag b is seen' — Row 2 starts with V1 GOLD dot
        self.at("tag b is seen")
        b_lab = T("B", size=24, color=TEXT, weight=BOLD).move_to([(x0 + xc_tag) / 2, row_y(1), 0])
        b_v1 = seen_dot(0, 1)
        self.play(FadeIn(b_lab), FadeIn(b_v1), run_time=0.32)

        # Cue 'missed on visit' — V2 fills GRAY dash while a GOLD dot tucks behind a GRAY reed stroke
        self.at("missed on visit")
        b_v2 = miss_dash(1, 1)
        reed_target = pond.reeds[0].get_center() + DOWN * 0.15
        hidden_dot = [d for d in pond.dots if d.is_marked][0]
        self.play(FadeIn(b_v2), hidden_dot.animate.move_to(reed_target), run_time=0.45)

        # Cue 'then seen again' — ONLY now does V3 fill with a GOLD dot
        self.at("then seen again")
        b_v3 = seen_dot(2, 1)
        self.play(FadeIn(b_v3), run_time=0.35)

        # Cue 'alive' — V2 flips from GRAY dash to GREEN ring; Read shows 'gap = alive' in GREEN
        self.at("alive")
        green_ring = Circle(radius=0.17, stroke_color=GREEN, stroke_width=4.0, fill_opacity=0).move_to(b_v2.get_center())
        green_ring.layout_ok = True
        b_rd = T("gap = alive", size=24, color=GREEN, weight=BOLD).move_to([xc_v3 + 0.18, row_y(1), 0], aligned_edge=LEFT)
        self.play(swap(b_v2, green_ring, run_time=0.42), FadeIn(b_rd), run_time=0.42)

        # Cue 'tag c vanishes' — Row 3: C | GOLD | dash | dash | vanished (ORANGE)
        self.at("tag c vanishes")
        c_lab = T("C", size=24, color=TEXT, weight=BOLD).move_to([(x0 + xc_tag) / 2, row_y(2), 0])
        c_v1 = seen_dot(0, 2)
        c_v2 = miss_dash(1, 2)
        c_v3 = miss_dash(2, 2)
        c_rd = T("vanished", size=24, color=ORANGE, weight=BOLD).move_to([xc_v3 + 0.18, row_y(2), 0], aligned_edge=LEFT)
        self.play(FadeIn(c_lab), FadeIn(c_v1), FadeIn(c_v2), FadeIn(c_v3), FadeIn(c_rd), run_time=0.48)

        # Cue 'died' — dashed ORANGE exit arrow from pond + 3 equal branches beneath Row 3 + note
        self.at("died")
        exit_arr = DashedLine(
            pond.water.get_right() + DOWN * 0.33 + LEFT * 0.15,
            pond.water.get_right() + DOWN * 0.33 + RIGHT * 0.40,
            color=ORANGE, stroke_width=3.8, dash_length=0.12,
        )
        exit_tip = Arrow(
            pond.water.get_right() + DOWN * 0.33 + RIGHT * 0.15,
            pond.water.get_right() + DOWN * 0.33 + RIGHT * 0.47,
            color=ORANGE, stroke_width=3.8, buff=0, max_tip_length_to_length_ratio=0.45,
        )
        exit_arr.layout_ok = True
        exit_tip.layout_ok = True

        # Three equal-weight branches fanning beneath Row 3
        root = np.array([(x0 + x1) / 2, tbl_bot - 0.04, 0.0])
        branch_xs = [0.25, 2.30, 4.35]
        branch_y = -1.92
        branch_labels = ["died?", "left?", "missed?"]
        branches = VGroup()
        b_lines = VGroup()
        for bx, txt in zip(branch_xs, branch_labels):
            ln = Line(root, [bx, branch_y + 0.24, 0], color=ORANGE, stroke_width=2.8)
            ln.layout_ok = True
            chip = RoundedRectangle(
                corner_radius=0.10, width=1.65, height=0.48,
                fill_color=ORANGE, fill_opacity=0.14,
                stroke_color=ORANGE, stroke_width=2.4,
            ).move_to([bx, branch_y, 0])
            chip.layout_ok = True
            lb = T(txt, size=24, color=TEXT, weight=BOLD).move_to(chip.get_center())
            b_lines.add(ln)
            branches.add(VGroup(chip, lb))

        note = T("Log alone cannot tell them apart", size=24, color=TEXT, weight=BOLD).move_to([(x0 + x1) / 2, -2.72, 0])
        self.play(
            Create(exit_arr), FadeIn(exit_tip),
            Create(b_lines), FadeIn(branches), FadeIn(note),
            run_time=0.55,
        )

        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        pond = make_pond(center=(-1.85, -0.45, 0), w=7.2, h=4.3, n_unmarked=22, n_marked=7, seed=17, n_reeds=4)
        self.add(badge, pond)

        # One large GOLD fin tag labeled 'fisheries: estimate fish stocks'; nothing else.
        tag_icon = icon_fin_tag().scale(1.65).move_to([3.85, 0.25, 0])
        tag_lab = T("fisheries: estimate\nfish stocks", size=30, color=TEXT, weight=BOLD, line_spacing=1.2)
        tag_lab.move_to([3.85, -1.05, 0])

        self.at("fisheries managers")
        self.play(FadeIn(tag_icon, scale=0.88), FadeIn(tag_lab, shift=UP * 0.12), run_time=0.6)

        self.finish()


class S13Close(SpokenScene):
    def construct(self):
        # Corner badge grows into the full HopLadder at frame left (here=3)
        badge = level_badge(3)
        pond = make_pond(center=(4.35, -0.35, 0), w=3.8, h=4.2, n_unmarked=16, n_marked=6, seed=19, n_reeds=3)
        self.add(badge, pond)

        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3, x=-5.75, y_bottom=-2.45, spacing=1.35, text_w=6.8, hex_h=0.68,
            level_size=22, title_size=22, note_size=22,
        )
        self.play(ReplacementTransform(badge, lad), run_time=0.55)

        # Exact single-word cues from TASK.md:
        self.at("mark")
        self.play(FadeIn(lad.fill(0, "Marked share estimates a hidden total")), run_time=0.4)

        self.at("estimates")
        self.play(FadeIn(lad.fill(1, "Mark, mix, and count recaptures")), run_time=0.4)

        self.at("from")
        self.play(FadeIn(lad.fill(2, "Lincoln-Petersen scales catches by recaptures")), run_time=0.4)

        self.at("you")
        self.play(FadeIn(lad.fill(3, "Check lost marks and missing sightings")), run_time=0.4)

        self.finish()


class S14End(EndCard):
    LINE = "Mark-recapture estimates population size\nfrom how many you marked\nand their share of later catches."
