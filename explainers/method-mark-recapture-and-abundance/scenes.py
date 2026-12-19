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
                      dots drift past net equally; observed vs estimated share bars build (computed 20/90 = 22.2%).
  s05_hs_uses       : Pond shifts left; three unnumbered job icons pop in one per clause (fin tag, leg band, trail camera).
  s06_col_formula   : Hex hops to College; share equality rearranges into Lincoln-Petersen formula; 50, 90, 20 drop into
                      slots and compute 50x90=4,500 then 4,500÷20=225.
  s07_col_predict   : BLUE net lowers; GOLD dots veer around net along ORANGE avoidance arcs while TEAL enter freely;
                      holding ring '90 total' and question card appear.
  s09_col_answer    : ValueTracker drops recaptures 20->10 (computed 4500/r bar doubles 225->450), then raises recaptures
                      schematically so GOLD dots increase in ring and estimate bar drops below 225.
  s10_grad_controls : Hex hops to Graduate; double-marked dot drops bar tag (detected), then both tags (counted unmarked);
                      BLUE search ring sweeps two adjacent ponds (one GOLD found via dashed ORANGE arrow, one none found).
  s11_grad_missing  : Border turns dashed; 3-visit sighting row reveals 'alive but missed' only after visit 3; compact
                      stack yields detection estimate; 'last seen' branches into missed / died / left for good.
  s12_grad_enabled  : Pond shifts left; three schematic icons pop in one per clause (caliper+band, blank table, site grid).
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
        mr_lab = T("mark-recapture", size=34, color=TEXT, weight=BOLD).move_to([0.15, 3.05, 0])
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

        # Cue 'return them' — arc UP over the top lid (clear of '20 marked' and jar side wall)
        # while fading gold beads into the window immediately so there is no gap.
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

        lid_top = jar.lid.get_top() + UP * 0.14
        self.play(FadeOut(marked_cnt), run_time=0.2)
        self.play(
            batch.animate(path_arc=0.22).scale(0.32).move_to(lid_top),
            scoop.animate(path_arc=0.22).scale(0.75).move_to(lid_top + RIGHT * 0.55 + UP * 0.08),
            *[gb.animate.set_opacity(1.0) for gb in gold_in_win],
            run_time=0.75,
        )
        self.play(FadeOut(batch), FadeOut(scoop), run_time=0.18)
        jar.swirl = 1.6
        self.wait(0.35)
        jar.swirl = 1.0

        # Cue 'scoop 5'
        self.at("scoop 5")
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

        # Gather 8 dots into net ring
        first_dots = list(pond.dots[:8])
        pond.swim_on = False
        ring_c = net.ring.get_center()
        offsets_8 = [
            np.array([0.42 * np.cos(a), 0.42 * np.sin(a), 0])
            for a in np.linspace(0, TAU, 8, endpoint=False)
        ]
        self.play(*[d.animate.move_to(ring_c + off) for d, off in zip(first_dots, offsets_8)], run_time=0.55)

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
        pond = make_pond(center=(-1.35, -0.30, 0), w=7.2, h=4.3, n_unmarked=22, n_marked=8, seed=13, n_reeds=4)
        self.add(badge, pond)

        # Cue 'marks must stay readable'
        self.at("marks must stay readable")
        pond.swim_on = False
        hero = pond.dots[-1]
        hero.move_to([-1.2, 0.25, 0])
        mark_lab = T("readable mark", size=28, color=GOLD, weight=BOLD).move_to([-1.35, 2.25, 0])
        mark_lab.set_z_index(8)
        self.play(hero.animate.scale(2.4), FadeIn(mark_lab), run_time=0.55)
        self.play(hero.animate.scale(1 / 2.4), run_time=0.35)
        pond.swim_on = True

        # Cue 'stay closed'
        self.at("stay closed")
        closed_lab = T("assumed closed", size=28, color=TEXT, weight=BOLD).next_to(pond.water, UP, buff=0.18)
        closed_lab.set_z_index(8)
        self.play(swap(mark_lab, closed_lab, run_time=0.45), pond.border.animate.set_stroke(width=6.0, color=GREY), run_time=0.45)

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
        a_sym = Arrow(LEFT * 0.45, RIGHT * 0.15, color=ORANGE, stroke_width=4.5, buff=0)
        a_grp, a_s = error_icon(a_sym, "arrivals", [-5.80, 0.22, 0], UP, lab_buff=0.34)
        a_x = cross_out(a_s)
        self.play(FadeIn(a_grp), Create(a_x), run_time=0.38)

        # departures (right border, outward arrow)
        self.at("departures")
        d_sym = Arrow(LEFT * 0.15, RIGHT * 0.45, color=ORANGE, stroke_width=4.5, buff=0)
        d_grp, d_s = error_icon(d_sym, "departures", [3.32, 0.22, 0], UP, lab_buff=0.34)
        d_x = cross_out(d_s)
        self.play(FadeIn(d_grp), Create(d_x), run_time=0.38)

        # births (bottom left, plus)
        self.at("births")
        b_sym = T("+", size=38, color=ORANGE, weight=BOLD)
        b_grp, b_s = error_icon(b_sym, "births", [-3.2, -2.95, 0], LEFT)
        b_x = cross_out(b_s)
        self.play(FadeIn(b_grp), Create(b_x), run_time=0.38)

        # deaths (bottom right, X)
        self.at("deaths")
        t_sym = T("×", size=38, color=ORANGE, weight=BOLD)
        t_grp, t_s = error_icon(t_sym, "deaths", [0.45, -2.95, 0], RIGHT)
        t_x = cross_out(t_s)
        self.play(FadeIn(t_grp), Create(t_x), run_time=0.38)

        # Cue 'equal chances of capture'
        self.at("equal chances of capture")
        net = make_net(radius=0.68, handle_len=1.0).move_to([-1.35, -0.30, 0])
        eq_lab = T("equal capture chance", size=24, color=BLUE, weight=BOLD).next_to(pond.water, DOWN, buff=0.18)
        eq_lab.set_z_index(8)

        # Guide 4 GOLD and 4 TEAL dots straight through the center of the blue net ring
        # at equal rates so the picture matches "equal chances of capture".
        rc = net.ring.get_center().copy()
        gold_pass = [d for d in pond.dots if d.is_marked][:4]
        teal_pass = [d for d in pond.dots if not d.is_marked][:4]
        pass_dots = []
        for g_d, t_d in zip(gold_pass, teal_pass):
            pass_dots.append(g_d)
            pass_dots.append(t_d)

        lane_span = 2.6
        lane_specs = []
        for idx, d in enumerate(pass_dots):
            d.vel = np.array([0.0, 0.0, 0.0])
            dir_x = 1.0 if idx % 2 == 0 else -1.0
            y_off = -0.30 + (idx % 4) * 0.20
            x_rel = -lane_span + (idx / len(pass_dots)) * (2.0 * lane_span)
            d.move_to([rc[0] + x_rel, rc[1] + y_off, 0.0])
            lane_specs.append([d, dir_x, 1.05, y_off])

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
        self.play(
            FadeOut(a_grp), FadeOut(a_x), FadeOut(d_grp), FadeOut(d_x),
            FadeOut(b_grp), FadeOut(b_x), FadeOut(t_grp), FadeOut(t_x),
            FadeIn(net), FadeIn(eq_lab),
            run_time=0.45,
        )

        # Cue 'the second' — build observed vs estimated share bars beside the pond
        self.at("the second")
        bar_w = 3.2
        bar_h = 0.56
        frac = 20 / 90.0  # matches the College example 20 of 90 = 22.2%
        bx = 4.45

        obs_t = Rectangle(width=bar_w * (1 - frac), height=bar_h, fill_color=TEAL, fill_opacity=0.88,
                          stroke_color=TEXT, stroke_width=2.0)
        obs_g = Rectangle(width=bar_w * frac, height=bar_h, fill_color=GOLD, fill_opacity=0.95,
                          stroke_color=TEXT, stroke_width=2.0)
        obs_bar = VGroup(obs_g, obs_t).arrange(RIGHT, buff=0).move_to([bx, 0.35, 0])
        obs_lab = T("second catch (observed)", size=24, color=TEXT).next_to(obs_bar, UP, buff=0.14)

        est_t = Rectangle(width=bar_w * (1 - frac), height=bar_h, fill_opacity=0.0,
                          stroke_color=TEAL, stroke_width=2.8)
        est_g = Rectangle(width=bar_w * frac, height=bar_h, fill_opacity=0.0,
                          stroke_color=GOLD, stroke_width=3.2)
        est_bar = VGroup(est_g, est_t).arrange(RIGHT, buff=0).move_to([bx, -1.05, 0])
        est_lab = T("estimated pond share", size=24, color=TEXT).next_to(est_bar, UP, buff=0.14)
        est_tag = scope_tag("schematic")

        self.play(
            FadeIn(obs_lab), FadeIn(obs_bar, shift=RIGHT * 0.2),
            FadeIn(est_lab), Create(est_bar), FadeIn(est_tag),
            run_time=0.75,
        )

        self.finish()


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        pond = make_pond(center=(-3.25, -0.60, 0), w=5.6, h=4.0, n_unmarked=20, n_marked=6, seed=13, n_reeds=3)
        self.add(badge, pond)

        # Pop in three unnumbered objects one per clause (no people, no animals, no big cards)
        self.at("fisheries managers")
        tag_icon = icon_fin_tag().move_to([1.35, 1.05, 0])
        tag_lab = T("fisheries manager", size=28, color=TEXT).next_to(tag_icon, RIGHT, buff=0.32)
        g1 = VGroup(tag_icon, tag_lab)
        self.play(FadeIn(g1, shift=UP * 0.15), run_time=0.45)

        self.at("wildlife biologists")
        band_icon = icon_leg_band().move_to([1.35, -0.35, 0])
        band_lab = T("wildlife biologist", size=28, color=TEXT).next_to(band_icon, RIGHT, buff=0.32)
        g2 = VGroup(band_icon, band_lab)
        self.play(FadeIn(g2, shift=UP * 0.15), run_time=0.45)

        self.at("conservation ecologists")
        cam_icon = icon_trail_camera().move_to([1.35, -1.75, 0])
        cam_lab = T("conservation ecologist", size=28, color=TEXT).next_to(cam_icon, RIGHT, buff=0.32)
        g3 = VGroup(cam_icon, cam_lab)
        self.play(FadeIn(g3, shift=UP * 0.15), run_time=0.45)

        # Clear cleanly at end of sentence (last word ends ~10.28s)
        self.wait(max(0.1, 10.15 - self.elapsed()))
        self.play(FadeOut(g1), FadeOut(g2), FadeOut(g3), run_time=0.38)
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
    pond.avoid_net = net.ring

    # Thin ORANGE avoidance arcs curving around the net
    arc1 = Arc(radius=1.08, start_angle=PI * 0.68, angle=PI * 0.72, arc_center=net.ring.get_center(),
               stroke_color=ORANGE, stroke_width=2.8)
    arc2 = Arc(radius=1.08, start_angle=-PI * 0.35, angle=PI * 0.70, arc_center=net.ring.get_center(),
               stroke_color=ORANGE, stroke_width=2.8)
    arc1.layout_ok = True
    arc2.layout_ok = True
    avoid_lab = T("avoid net", size=24, color=ORANGE, weight=BOLD).next_to(pond.water, UP, buff=0.16)
    avoid_lab.set_z_index(8)

    # Holding ring at right-middle
    holding = Circle(radius=0.68, stroke_color=BLUE, stroke_width=4.0, fill_color=BLUE, fill_opacity=0.14)
    holding.move_to([1.35, -0.55, 0])
    holding.layout_ok = True
    ring_lab = T("90 total", size=26, color=BLUE, weight=BOLD).next_to(holding, DOWN, buff=0.14)

    # Formula at right
    f_head = T("Estimated total =", size=28, color=TEXT).move_to([3.4, 1.35, 0])
    f_num = M("(50 × 90)", size=30, color=TEXT).move_to([3.4, 0.78, 0])
    f_div = Line([2.0, 0.42, 0], [4.8, 0.42, 0], color=TEXT, stroke_width=2.6)
    f_den = T("recaptures", size=30, color=GOLD, weight=BOLD).move_to([3.4, 0.0, 0])
    formula = VGroup(f_head, f_num, f_div, f_den)
    formula.den = f_den

    return pond, net, VGroup(arc1, arc2, avoid_lab), VGroup(holding, ring_lab), formula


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
        pond = make_pond(center=(-3.85, -0.45, 0), w=4.6, h=4.1, n_unmarked=18, n_marked=6, seed=13, n_reeds=3)
        self.add(badge, pond)

        # ValueTracker for recaptures drives denominator, estimate bar height, and readout label
        recap_vt = ValueTracker(20.0)
        bar_base_y = -2.25
        bar_x = 4.35
        scale_h = 3.0 / 450.0  # 450 -> 3.0 scene units tall, 225 -> 1.5

        # Fixed catch totals + holding ring ('90 total') with 18 dots (5 individuals per dot)
        ring_c = np.array([0.45, -0.55, 0.0])
        holding = Circle(radius=1.08, stroke_color=BLUE, stroke_width=4.0, fill_color=BLUE, fill_opacity=0.12).move_to(ring_c)
        holding.layout_ok = True
        ring_lab = T("90 total", size=26, color=BLUE, weight=BOLD).next_to(holding, DOWN, buff=0.16)
        ring_dots = VGroup()
        for i in range(18):
            ang = i * TAU / 18.0
            rad = 0.72 if i % 2 == 0 else 0.40
            d = Dot(radius=0.09, color=GOLD if i < 4 else TEAL).move_to(ring_c + np.array([np.cos(ang) * rad, np.sin(ang) * rad, 0]))
            d.layout_ok = True
            ring_dots.add(d)

        # Formula with live denominator: compute integer divisor FIRST so every frame is true arithmetic
        f_head = M("4,500 ÷", size=30, color=TEXT).move_to([-0.15, 1.35, 0])

        def _exact_terms():
            r_int = max(1, int(round(recap_vt.get_value())))
            q_val = 4500.0 / r_int
            q_int = int(round(q_val))
            op = "=" if 4500 % r_int == 0 else "≈"
            return r_int, op, q_int

        den_num = always_redraw(lambda: M(
            f"{_exact_terms()[0]}", size=32,
            color=ORANGE if _exact_terms()[0] < 20 else GOLD,
        ).next_to(f_head, RIGHT, buff=0.18))
        eq_sign = always_redraw(lambda: M(
            _exact_terms()[1], size=30, color=TEXT,
        ).move_to([1.95, 1.35, 0]))
        est_num = always_redraw(lambda: M(
            f"{_exact_terms()[2]}", size=34, color=TEXT,
        ).next_to(eq_sign, RIGHT, buff=0.18))

        # Live estimate bar (always agrees with displayed integer divisor/quotient)
        est_bar = always_redraw(lambda: Rectangle(
            width=1.35,
            height=max(0.2, (4500.0 / _exact_terms()[0]) * scale_h),
            fill_color=TEXT, fill_opacity=0.22,
            stroke_color=TEXT, stroke_width=3.2,
        ).move_to([bar_x, bar_base_y + max(0.2, (4500.0 / _exact_terms()[0]) * scale_h) / 2, 0]))
        ref_line = DashedLine([bar_x - 1.0, bar_base_y + 225 * scale_h, 0],
                              [bar_x + 1.0, bar_base_y + 225 * scale_h, 0],
                              color=GREY, stroke_width=2.2)
        ref_lab = M("225", size=22, color=GREY).next_to(ref_line, LEFT, buff=0.10)
        bar_val = always_redraw(lambda: M(
            f"{_exact_terms()[2]}", size=30, color=TEXT,
        ).move_to([bar_x, bar_base_y + max(0.2, (4500.0 / _exact_terms()[0]) * scale_h) + 0.30, 0]))
        bar_cap = T("estimate", size=26, color=TEXT).move_to([bar_x, bar_base_y - 0.34, 0])

        self.add(holding, ring_lab, ring_dots, f_head, den_num, eq_sign, est_num,
                 ref_line, ref_lab, est_bar, bar_val, bar_cap)

        # Cue 'too high'
        self.at("too high")
        ans_lab = T("Too high", size=34, color=ORANGE, weight=BOLD).move_to([0.55, 2.25, 0])
        self.play(FadeIn(ans_lab, shift=DOWN * 0.1), run_time=0.4)

        # Cue 'with 10 recaptures' — drop 20 -> 10 (bar doubles 225 -> 450)
        self.at("with 10 recaptures")
        self.play(
            recap_vt.animate.set_value(10.0),
            ring_dots[2].animate.set_color(TEAL),
            ring_dots[3].animate.set_color(TEAL),
            run_time=1.35,
        )

        # Cue 'if marked animals are easier' — symbolic schematic comparison (no unmentioned 35/129)
        self.at("if marked animals are easier")
        sch_tag = scope_tag("schematic")
        low_lab = T("Runs low", size=34, color=ORANGE, weight=BOLD).move_to([0.55, 2.25, 0])

        # Freeze numeric formula/bar into static copies so we can swap cleanly to schematic labels
        f_more = M("more", size=32, color=GOLD).next_to(f_head, RIGHT, buff=0.18)
        f_arrow = M("→", size=30, color=TEXT).next_to(f_more, RIGHT, buff=0.18)
        f_lower = T("lower", size=32, color=TEXT, weight=BOLD).next_to(f_arrow, RIGHT, buff=0.18)
        sch_formula = VGroup(f_more, f_arrow, f_lower)

        # Replace always_redraw numeric objects before swapping
        old_den = M("10", size=32, color=ORANGE).move_to(den_num.get_center())
        old_eq = M("=", size=30, color=TEXT).move_to(eq_sign.get_center())
        old_est = M("450", size=34, color=TEXT).move_to(est_num.get_center())
        old_formula = VGroup(old_den, old_eq, old_est)
        self.remove(den_num, eq_sign, est_num)
        self.add(old_formula)

        bar_h_vt = ValueTracker(450.0 * scale_h)
        sch_bar = always_redraw(lambda: Rectangle(
            width=1.35,
            height=max(0.2, bar_h_vt.get_value()),
            fill_color=TEXT, fill_opacity=0.22,
            stroke_color=TEXT, stroke_width=3.2,
        ).move_to([bar_x, bar_base_y + max(0.2, bar_h_vt.get_value()) / 2, 0]))
        old_bar_val = M("450", size=30, color=TEXT).move_to(bar_val.get_center())
        sch_bar_val = T("lower", size=28, color=TEXT, weight=BOLD)
        sch_bar_val.set_opacity(0.0)
        sch_bar_val.add_updater(lambda m: m.move_to([bar_x, bar_base_y + max(0.2, bar_h_vt.get_value()) + 0.30, 0]))
        self.remove(est_bar, bar_val)
        self.add(sch_bar, old_bar_val, sch_bar_val)

        # Swap header out and 'Runs low' + 'schematic' in together so 'schematic' never shows under 'Too high'
        self.play(
            FadeOut(ans_lab),
            FadeOut(old_formula),
            FadeOut(old_bar_val),
            run_time=0.28,
        )
        self.play(
            FadeIn(low_lab, shift=DOWN * 0.1),
            FadeIn(sch_tag),
            FadeIn(sch_formula),
            sch_bar_val.animate.set_opacity(1.0),
            bar_h_vt.animate.set_value(135.0 * scale_h),
            *[ring_dots[i].animate.set_color(GOLD) for i in range(2, 8)],
            run_time=1.05,
        )

        self.finish()


class S10GradControls(SpokenScene):
    def construct(self):
        # Start on College (2), hop to Graduate (3) on "what could fool"
        badge = level_badge(2)
        pond = make_pond(center=(-3.35, -0.62, 0), w=5.6, h=4.0, n_unmarked=20, n_marked=6, seed=17, n_reeds=3)
        self.add(badge, pond)

        self.at("what could fool")
        hop_badge(self, badge, 3, run_time=0.6)

        # Cue 'double marking' — inset at right: one dot with two different GOLD tag shapes
        self.at("double marking")
        inset_box = RoundedRectangle(corner_radius=0.2, width=4.6, height=3.8,
                                     stroke_color=GREY, stroke_width=2.5, fill_color="#12181E", fill_opacity=0.88)
        inset_box.move_to([2.95, -0.15, 0])
        inset_box.layout_ok = True

        dm_dot = Dot(radius=0.38, color=TEAL).move_to([2.95, 0.35, 0])
        round_tag = Circle(radius=0.14, fill_color=GOLD, fill_opacity=1.0, stroke_color=TEXT, stroke_width=1.8).next_to(dm_dot, UL, buff=-0.06)
        bar_tag = Rectangle(width=0.36, height=0.14, fill_color=GOLD, fill_opacity=1.0, stroke_color=TEXT, stroke_width=1.8).next_to(dm_dot, UR, buff=-0.06)
        dm_lab = T("double-marked", size=28, color=GOLD, weight=BOLD).next_to(dm_dot, DOWN, buff=0.45)
        self.play(FadeIn(inset_box), FadeIn(dm_dot), FadeIn(round_tag), FadeIn(bar_tag), FadeIn(dm_lab), run_time=0.55)

        # Cue 'missing one' — bar tag drops away, GREEN label 'tag loss detected'
        self.at("missing one")
        det_lab = T("tag loss detected", size=28, color=GREEN, weight=BOLD).move_to([2.95, -1.25, 0])
        self.play(bar_tag.animate.shift(DOWN * 0.95 + RIGHT * 0.35).set_opacity(0.25), FadeIn(det_lab), run_time=0.65)

        # Cue 'losing both tags' — separate ORANGE case: dot becomes plain TEAL 'counted as unmarked'
        self.at("losing both tags")
        both_hdr = T("if both lost", size=28, color=ORANGE, weight=BOLD).move_to([2.95, 1.25, 0])
        unm_lab = T("counted as unmarked", size=26, color=ORANGE).move_to([2.95, -1.25, 0])
        self.play(
            FadeOut(dm_lab), FadeOut(bar_tag),
            FadeIn(both_hdr),
            round_tag.animate.shift(DOWN * 0.95 + LEFT * 0.35).set_opacity(0.0),
            swap(det_lab, unm_lab, run_time=0.5),
            run_time=0.65,
        )

        # Cue 'searching nearby ponds' — clear inset, show adjacent pond with dashed ORANGE arrow & BLUE search ring
        self.at("searching nearby ponds")
        self.play(FadeOut(inset_box), FadeOut(dm_dot), FadeOut(round_tag), FadeOut(both_hdr), FadeOut(unm_lab), run_time=0.4)

        closed_lab = T("assumed closed", size=26, color=TEXT, weight=BOLD).next_to(pond.water, UP, buff=0.14)
        p1 = RoundedRectangle(corner_radius=0.35, width=2.9, height=1.55,
                              fill_color=POND_WATER, fill_opacity=0.82, stroke_color=GREY, stroke_width=3.2).move_to([3.0, 0.85, 0])
        p1.layout_ok = True
        esc_dot = Dot(radius=0.13, color=GOLD).move_to([3.0, 0.85, 0])
        esc_arrow = DashedLine(pond.water.get_right() + UP * 0.45, esc_dot.get_left() + LEFT * 0.14,
                               color=ORANGE, stroke_width=3.5, dash_length=0.14)
        search_ring = Circle(radius=0.62, stroke_color=BLUE, stroke_width=4.0, fill_color=BLUE, fill_opacity=0.12).move_to([2.15, 0.85, 0])
        search_ring.layout_ok = True

        self.play(FadeIn(closed_lab), FadeIn(p1), FadeIn(search_ring), run_time=0.45)
        self.play(search_ring.animate.move_to(esc_dot.get_center()), Create(esc_arrow), FadeIn(esc_dot), run_time=0.75)
        found_lab = T("marked animal found: it left", size=24, color=GREEN, weight=BOLD).next_to(p1, DOWN, buff=0.12)
        self.play(FadeIn(found_lab), run_time=0.35)

        # Cue 'finding none' — sweep second pond, no GOLD dots found, keep 'assumed closed' on main pond
        self.at("finding none")
        p2 = RoundedRectangle(corner_radius=0.35, width=2.9, height=1.55,
                              fill_color=POND_WATER, fill_opacity=0.82, stroke_color=GREY, stroke_width=3.2).move_to([3.0, -1.65, 0])
        p2.layout_ok = True
        none_lab = T("none found", size=26, color=TEXT, weight=BOLD).next_to(p2, DOWN, buff=0.12)
        self.play(FadeIn(p2), search_ring.animate.move_to(p2.get_center() + LEFT * 0.65), run_time=0.5)
        self.play(search_ring.animate.move_to(p2.get_center() + RIGHT * 0.65), FadeIn(none_lab), run_time=0.75)

        self.finish()


class S11GradMissing(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        pond = make_pond(center=(-3.5, 0.05, 0), w=4.8, h=3.2, n_unmarked=16, n_marked=6, seed=17, n_reeds=3)
        closed_lab = T("assumed closed", size=24, color=TEXT, weight=BOLD).next_to(pond.water, UP, buff=0.12)
        self.add(badge, pond, closed_lab)

        # Cue 'die or move' — border turns dashed and loses 'assumed closed'
        self.at("die or move")
        dashed_b = DashedVMobject(
            RoundedRectangle(corner_radius=0.55, width=4.8, height=3.2, stroke_color=GREY, stroke_width=3.5).move_to(pond.water.get_center()),
            num_dashes=34, dashed_ratio=0.55,
        )
        dashed_b.set_z_index(3)
        dashed_b.layout_ok = True
        self.play(FadeOut(closed_lab), Transform(pond.border, dashed_b), run_time=0.65)

        # Cue 'an animal seen after a gap' — build 3-visit row along bottom
        self.at("an animal seen after a gap")
        v1 = T("visit 1: seen", size=26, color=GOLD, weight=BOLD).move_to([-3.5, -2.55, 0])
        v2 = T("visit 2: not seen", size=26, color=GREY).move_to([0.3, -2.55, 0])
        v3 = T("visit 3: seen", size=26, color=GOLD, weight=BOLD).move_to([4.1, -2.55, 0])
        self.play(FadeIn(v1), run_time=0.35)
        self.play(FadeIn(v2), run_time=0.35)
        self.play(FadeIn(v3), run_time=0.35)

        # Cue 'alive but missed' — only AFTER visit 3 appears, change 'not seen' to GREEN 'alive but missed'
        self.at("alive but missed")
        v2_green = T("alive but missed", size=26, color=GREEN, weight=BOLD).move_to([0.3, -2.55, 0])
        self.play(swap(v2, v2_green, run_time=0.5), run_time=0.5)

        # Cue 'across many animals' — compact stack of schematic sighting rows (words only, no digit codes)
        self.at("across many animals")
        rows_txt = [
            "seen   —   seen   —   seen",
            "seen   —   not seen   —   seen",
            "seen   —   seen   —   not seen",
            "not seen   —   seen   —   seen",
        ]
        stack = VGroup(*[T(r, size=24, color=TEXT) for r in rows_txt]).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        stack.move_to([2.6, 0.75, 0])
        det_ro = boxed_label("detection estimate", color=BLUE, size=26, stroke=2.8, fill_opacity=0.14)
        det_ro.next_to(stack, UP, buff=0.25)
        self.play(FadeIn(det_ro), FadeIn(stack, shift=UP * 0.15), run_time=0.65)

        # Cue 'apparent survival' — final row 'last seen' branches into 3 equal outcomes
        self.at("apparent survival")
        last_s = T("last seen", size=26, color=GOLD, weight=BOLD).move_to([0.75, -1.05, 0])
        out_m = T("missed", size=24, color=TEXT).move_to([4.15, -0.45, 0])
        out_d = T("died", size=24, color=TEXT).move_to([4.15, -1.05, 0])
        out_l = T("left for good", size=24, color=ORANGE, weight=BOLD).move_to([4.15, -1.65, 0])
        arr_m = Line(last_s.get_right() + RIGHT * 0.12, out_m.get_left() + LEFT * 0.12, color=GREY, stroke_width=2.5)
        arr_d = Line(last_s.get_right() + RIGHT * 0.12, out_d.get_left() + LEFT * 0.12, color=GREY, stroke_width=2.5)
        arr_l = DashedLine(last_s.get_right() + RIGHT * 0.12, out_l.get_left() + LEFT * 0.12, color=ORANGE, stroke_width=2.8, dash_length=0.12)
        surv_tag = T("apparent survival estimate (schematic)", size=24, color=TEXT, weight=BOLD).move_to([2.85, -2.55, 0])
        self.play(
            FadeOut(stack), FadeOut(det_ro),
            FadeOut(v1), FadeOut(v2_green), FadeOut(v3),
            run_time=0.32,
        )
        self.play(
            FadeIn(last_s), Create(arr_m), Create(arr_d), Create(arr_l),
            FadeIn(out_m), FadeIn(out_d), FadeIn(out_l),
            FadeIn(surv_tag),
            run_time=0.55,
        )

        self.finish()


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        pond = make_pond(center=(-3.35, -0.62, 0), w=5.4, h=3.9, n_unmarked=18, n_marked=6, seed=17, n_reeds=3)
        self.add(badge, pond)

        self.at("natural selection")
        c_icon = icon_caliper_and_band().move_to([1.55, 1.05, 0])
        c_lab = T("natural selection", size=28, color=TEXT).next_to(c_icon, RIGHT, buff=0.30)
        g1 = VGroup(c_icon, c_lab)
        self.play(FadeIn(g1, shift=UP * 0.15), run_time=0.45)

        self.at("survival by age")
        t_icon = icon_blank_table().move_to([1.55, -0.35, 0])
        t_lab = T("survival by age", size=28, color=TEXT).next_to(t_icon, RIGHT, buff=0.30)
        g2 = VGroup(t_icon, t_lab)
        self.play(FadeIn(g2, shift=UP * 0.15), run_time=0.45)

        self.at("site occupancy")
        s_icon = icon_site_grid().move_to([1.55, -1.75, 0])
        s_lab = T("site occupancy", size=28, color=TEXT).next_to(s_icon, RIGHT, buff=0.30)
        g3 = VGroup(s_icon, s_lab)
        self.play(FadeIn(g3, shift=UP * 0.15), run_time=0.45)

        # Clear cleanly at end of sentence (~9.0s)
        self.wait(max(0.1, 9.15 - self.elapsed()))
        self.play(FadeOut(g1), FadeOut(g2), FadeOut(g3), run_time=0.38)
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
        self.play(FadeIn(lad.fill(3, "Test marks, movement, and missed sightings")), run_time=0.4)

        self.finish()


class S14End(EndCard):
    LINE = "Mark-recapture estimates population size\nfrom how many you marked\nand their share of later catches."
