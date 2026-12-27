# ==============================================================================
# FILM: Ecosystem Mass and Energy Budgets (method-ecosystem-budgets-ladder)
#
# COLOUR MAP (one colour per concept, kept identical across every scene):
#   AMBER  = "#F5A623"  -> Energy (sunlight, plant energy, heat)
#   TEAL   = "#3FB8C0"  -> Nitrogen (matter / nutrient)
#   VIOLET = "#9B6CE0"  -> Study boundary (ecosystem outline)
#   BLUE   = "#4DA6FF"  -> Incoming transfers (inputs crossing boundary)
#   RED    = "#E05252"  -> Outgoing transfers (outputs crossing boundary)
#   GRAY   = "#8A94A6"  -> Internal transfers (flows inside the boundary)
#   GOLD   = "#D4A843"  -> Level ladder highlight (current rung & Hex feet)
#   TEXT   = house pale -> Labels, titles, rails/rungs
#
# ONE WORLD CARRIED THROUGH THE FILM:
#   A schematic valley cross-section: gently sloping forested hillside with
#   trees rooted in soil over bedrock, a stream running out on the right,
#   sunlight entering from upper left, and rain clouds/drops above.
#
# PER-SCENE MOTION PLAN (what changes on screen and what it is computed from):
#   s00_g7_hook      : AMBER sunlight pulses descend to canopy, TEAL rain drops
#                      fall into soil and flow downslope to stream; valley pulses
#                      once on "gains or loses".
#   s01_title        : Standard TitleCard ("Methods Library").
#   s02_g7_accounts  : Bank-account ledger marks enter In/Out/Stored; Mass account
#                      moves TEAL nitrogen dots in rain/stream/soil-wood; Energy
#                      account (separate) moves AMBER sunlight marks into plants.
#   s03_hs_scope     : Hex hops to High school; closed dashed VIOLET boundary
#                      traces around valley; BLUE input and RED output arrows
#                      cross and pulse; calendar icon slides in for same year.
#   s04_hs_measure   : TEAL dots sit in wood/soil pools, then flow out stream as
#                      flux; rain and stream sampling insets vary across 4
#                      seeded periods (dots/L * volume) and stack into a year bar.
#   s05_hs_energy    : AMBER energy flows along GRAY arrows from Plants to Other
#                      organisms and Dead material to Decomposers; wavy AMBER
#                      heat exits living boxes on RED arrows; TEAL N cycles inside.
#   s06_hs_uses      : Valley shrinks slightly; 3 schematic job icons (wood/C,
#                      food-web boxes, water vial) pop in on cue, then clear.
#   s07_col_balance  : Hex hops to College; general equation appears under Mass
#                      and Energy; switches to TEAL invented budget with combined
#                      BLUE input arrow (14 kg N) and 1 hectare square.
#   s08_col_predict  : TEAL dots ride RED arrows out via stream (3 kg) and gas
#                      (2 kg); combined question card asks how much is gained.
#   s09_pause        : Silent 4.5 s hold of exact 6 visual groups with subtle
#                      stream-water drift only (no timer, no badge).
#   s10_col_answer   : Red arrow labels slide together (3 + 2 = 5); formula
#                      updates to 14 - 5 = +9; tree-and-soil store highlights.
#   s11_col_cycle    : TEAL dot rides GRAY internal loop soil->root->wood->litter
#                      ->soil; loop thickens far wider than BLUE input; (-)/(+)
#                      pool outlines merge so net gain stays +9 kg N.
#   s12_grad_check   : Hex hops to Graduate; stores highlight for Start and End
#                      readings as year advances; two tall nearly-equal bars show
#                      tiny sliver of difference, then turn into +9 error-band plot.
#   s13_grad_limits  : Measured point drops below band ("Check measurements");
#                      missed RED dashed output and faulty gauge flash; separate
#                      canceling-error arrows keep result inside band.
#   s14_grad_enabled : 3 compact schematic objects pop in (paired violet plots,
#                      food-web network, globe with land-air arrows), then clear.
#   s15_close        : Corner badge expands to full HopLadder on left (here=3);
#                      4 rung titles fill in on exact word cues while TEAL N and
#                      AMBER energy alternate across right-hand valley boundary.
#   s16_end          : Standard EndCard with script endLine.
# ==============================================================================

from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Colour map
AMBER = "#F5A623"   # energy
VIOLET = "#9B6CE0"  # study boundary
BLUE_IN = "#4DA6FF" # incoming transfers (brighter than house BLUE for clarity)
RED_OUT = "#E05252" # outgoing transfers
GRAY = "#8A94A6"    # internal transfers

# Earth/foliage tints for valley backdrop (muted so concept colours lead)
CANOPY_FILL = "#2E5A3E"
CANOPY_STROKE = "#4C8A61"
TRUNK_COLOR = "#6D513C"
SOIL_FILL = "#433124"
SOIL_STROKE = "#6B503B"
BEDROCK_FILL = "#252930"
BEDROCK_STROKE = "#464D59"
STREAM_FILL = "#245773"
STREAM_HIGHLIGHT = "#5399BD"
LITTER_FILL = "#5B432E"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
HEADER_INV = "Schematic • per hectare, this year"
END_LINE = "Track what crosses an ecosystem's boundary, and you learn what it gains or loses."


# ------------------------------------------------------------------ Level badge
def level_badge(level_index=0):
    """Corner mini HopLadder inside x -6.3..-3.6, y 1.7..3.5 with level name in GOLD bold 32."""
    x = -6.08
    half = 0.16
    y_bot = 1.94
    sp = 0.40
    top = y_bot + 3 * sp
    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, top + 0.30, 0],
             color=TEXT, stroke_width=2.8)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * sp, 0], [x + half, y_bot + i * sp, 0],
             color=TEXT, stroke_width=3.6)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True

    gold_rung = Line([x - half * 0.85, y_bot + level_index * sp, 0],
                     [x + half * 0.85, y_bot + level_index * sp, 0],
                     color=GOLD, stroke_width=4.2)
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.32)
    hx.move_to([x, y_bot + level_index * sp + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x + half + 0.18, y_bot + 1.5 * sp, 0], aligned_edge=LEFT)
    label.layout_ok = True

    g = VGroup(rails, rungs, gold_rung, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold_rung
    g.hex = hx
    g.label = label
    g.level = level_index
    g.x = x
    g.y_bot = y_bot
    g.sp = sp
    g.half = half
    return g


def badge_hop(scene, badge, new_level, run_time=0.6):
    """Hop Hex up one rung, move gold rung, cleanly swap level name (zero overlap), pulse once."""
    new_y = badge.y_bot + new_level * badge.sp
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to(badge.label.get_left(), aligned_edge=LEFT)
    new_label.layout_ok = True
    target_hex = np.array([badge.x, new_y + badge.hex.height / 2 + 0.03, 0])
    target_gold = np.array([badge.x, new_y, 0])
    old_label = badge.label
    badge.level = new_level

    scene.play(FadeOut(old_label), run_time=0.22)
    scene.remove(old_label)
    if old_label in badge.submobjects:
        badge.remove(old_label)
    badge.label = new_label
    badge.add(new_label)

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(target_hex),
        badge.gold.animate.move_to(target_gold),
        FadeIn(new_label),
        run_time=max(0.35, run_time - 0.22),
        rate_func=smooth,
    )
    scene.play(
        badge.animate.scale(1.12),
        rate_func=there_and_back,
        run_time=0.20,
    )


# ------------------------------------------------------------------ Shared valley world
def make_tree(x, ground_y, scale=1.0):
    """Simple schematic conifer/broadleaf tree rooted at (x, ground_y)."""
    trunk = Rectangle(
        width=0.14 * scale, height=0.62 * scale,
        fill_color=TRUNK_COLOR, fill_opacity=1.0,
        stroke_color=SOIL_STROKE, stroke_width=1.5,
    ).move_to([x, ground_y + 0.28 * scale, 0])
    c1 = Circle(radius=0.38 * scale, fill_color=CANOPY_FILL, fill_opacity=0.95,
                stroke_color=CANOPY_STROKE, stroke_width=2.0).move_to([x, ground_y + 0.78 * scale, 0])
    c2 = Circle(radius=0.28 * scale, fill_color=CANOPY_FILL, fill_opacity=0.95,
                stroke_color=CANOPY_STROKE, stroke_width=1.8).move_to([x - 0.22 * scale, ground_y + 0.62 * scale, 0])
    c3 = Circle(radius=0.28 * scale, fill_color=CANOPY_FILL, fill_opacity=0.95,
                stroke_color=CANOPY_STROKE, stroke_width=1.8).move_to([x + 0.22 * scale, ground_y + 0.64 * scale, 0])
    for m in (trunk, c1, c2, c3):
        m.layout_ok = True
    return VGroup(trunk, c2, c3, c1)


def make_valley(center=(0.0, -0.35), scale=1.0, with_boundary=False, with_sun=False, with_cloud=False):
    """Build the schematic valley cross-section.

    Coordinates are built in local space (width ~9.2, height ~4.8) and then scaled/shifted.
    Returns a VGroup with named attributes: bedrock, soil, stream, trees, boundary, sun, cloud,
    rain_pt, stream_out_pt, canopy_pt, soil_pt, gas_pt.
    """
    # Bedrock polygon (bottom slice)
    bedrock_pts = [
        [-4.5, -2.1, 0], [4.5, -2.1, 0], [4.5, -1.25, 0],
        [2.6, -1.18, 0], [0.5, -1.05, 0], [-2.0, -0.78, 0], [-4.5, -0.35, 0],
    ]
    bedrock = Polygon(*bedrock_pts, fill_color=BEDROCK_FILL, fill_opacity=0.95,
                      stroke_color=BEDROCK_STROKE, stroke_width=2.2)

    # Soil polygon (slopes down from left hill to right stream valley)
    soil_pts = [
        [-4.5, -0.35, 0], [-2.0, -0.78, 0], [0.5, -1.05, 0],
        [2.6, -1.18, 0], [4.5, -1.25, 0],
        [4.5, -0.45, 0], [3.5, -0.42, 0], [2.4, -0.48, 0],
        [1.1, -0.25, 0], [-0.5, 0.08, 0], [-2.2, 0.42, 0], [-4.5, 0.85, 0],
    ]
    soil = Polygon(*soil_pts, fill_color=SOIL_FILL, fill_opacity=0.95,
                   stroke_color=SOIL_STROKE, stroke_width=2.2)

    # Stream channel exiting right
    stream_pts = [
        [1.4, -0.30, 0], [2.4, -0.48, 0], [3.5, -0.42, 0], [4.5, -0.45, 0],
        [4.5, -0.82, 0], [3.4, -0.80, 0], [2.3, -0.76, 0], [1.4, -0.52, 0],
    ]
    stream = Polygon(*stream_pts, fill_color=STREAM_FILL, fill_opacity=0.95,
                     stroke_color=STREAM_HIGHLIGHT, stroke_width=2.0)

    # Stream ripple dashes for subtle flowing motion
    ripples = VGroup()
    for i, rx in enumerate([1.85, 2.55, 3.25, 3.95]):
        ry = -0.47 - 0.04 * i
        rip = Line([rx - 0.16, ry, 0], [rx + 0.16, ry, 0],
                   color=STREAM_HIGHLIGHT, stroke_width=2.2, stroke_opacity=0.8)
        rip.layout_ok = True
        ripples.add(rip)

    # Trees rooted along the hillside
    trees = VGroup(
        make_tree(-3.65, 0.68, scale=0.95),
        make_tree(-2.65, 0.48, scale=1.08),
        make_tree(-1.55, 0.28, scale=1.00),
        make_tree(-0.45, 0.06, scale=0.96),
        make_tree(0.60, -0.15, scale=0.84),
    )

    # Dashed VIOLET study boundary around canopy, down bedrock, across stream outlet
    b_pts = [
        [-4.55, 1.98, 0], [1.55, 1.98, 0], [1.85, 1.00, 0],
        [4.22, -0.15, 0], [4.22, -1.98, 0], [-4.55, -1.98, 0],
    ]
    boundary = DashedVMobject(
        Polygon(*b_pts, stroke_color=VIOLET, stroke_width=4.0, fill_opacity=0),
        num_dashes=46, dashed_ratio=0.62,
    )
    boundary.set_color(VIOLET)
    boundary.layout_ok = True

    # Optional sun (upper-left sky inside valley coordinate frame)
    sun_c = np.array([-3.3, 2.55, 0])
    sun = VGroup(
        Circle(radius=0.34, fill_color=AMBER, fill_opacity=0.92, stroke_color=AMBER, stroke_width=2.0).move_to(sun_c),
        *[Line(sun_c + 0.42 * np.array([np.cos(a), np.sin(a), 0]),
               sun_c + 0.58 * np.array([np.cos(a), np.sin(a), 0]),
               color=AMBER, stroke_width=3.0) for a in np.linspace(0, TAU, 8, endpoint=False)]
    )

    # Optional rain cloud (upper center)
    cloud_c = np.array([-0.3, 2.52, 0])
    cloud = VGroup(
        Circle(radius=0.32, fill_color=TEXT, fill_opacity=0.22, stroke_color=GRAY, stroke_width=2.0).move_to(cloud_c + LEFT * 0.36),
        Circle(radius=0.40, fill_color=TEXT, fill_opacity=0.22, stroke_color=GRAY, stroke_width=2.0).move_to(cloud_c + UP * 0.08),
        Circle(radius=0.30, fill_color=TEXT, fill_opacity=0.22, stroke_color=GRAY, stroke_width=2.0).move_to(cloud_c + RIGHT * 0.38),
        RoundedRectangle(width=1.05, height=0.36, corner_radius=0.14, fill_color=TEXT, fill_opacity=0.22,
                         stroke_width=0).move_to(cloud_c + DOWN * 0.14),
    )

    for m in (bedrock, soil, stream, sun, cloud):
        m.layout_ok = True

    g = VGroup(bedrock, soil, stream, ripples, trees)
    if with_boundary:
        g.add(boundary)
    if with_sun:
        g.add(sun)
    if with_cloud:
        g.add(cloud)

    # Anchor helpers stored before scaling/shifting using invisible dots
    anchors = VGroup(
        Dot([-0.3, 2.20, 0], radius=0.001, fill_opacity=0, stroke_opacity=0),   # 0 rain_top
        Dot([-0.3, 0.25, 0], radius=0.001, fill_opacity=0, stroke_opacity=0),   # 1 soil_mid
        Dot([4.22, -0.60, 0], radius=0.001, fill_opacity=0, stroke_opacity=0),  # 2 stream_out
        Dot([4.95, -0.60, 0], radius=0.001, fill_opacity=0, stroke_opacity=0),  # 3 stream_far
        Dot([-2.65, 1.35, 0], radius=0.001, fill_opacity=0, stroke_opacity=0),  # 4 canopy_mid
        Dot([-3.3, 2.25, 0], radius=0.001, fill_opacity=0, stroke_opacity=0),   # 5 sun_pt
        Dot([1.60, -0.35, 0], radius=0.001, fill_opacity=0, stroke_opacity=0),  # 6 gas_soil
        Dot([1.60, 2.40, 0], radius=0.001, fill_opacity=0, stroke_opacity=0),   # 7 gas_top
        Dot([-1.55, -0.35, 0], radius=0.001, fill_opacity=0, stroke_opacity=0), # 8 soil_left
        Dot([-0.45, -0.45, 0], radius=0.001, fill_opacity=0, stroke_opacity=0), # 9 root_zone
        Dot([0.95, -0.18, 0], radius=0.001, fill_opacity=0, stroke_opacity=0),  # 10 litter_pt
        Dot([4.22, 1.98, 0], radius=0.001, fill_opacity=0, stroke_opacity=0),   # 11 boundary_ur
        Dot([0.0, 1.98, 0], radius=0.001, fill_opacity=0, stroke_opacity=0),    # 12 boundary_top
    )
    g.add(anchors)
    g.scale(scale).shift([center[0], center[1], 0])
    if not with_boundary:
        boundary.scale(scale).shift([center[0], center[1], 0])
    if not with_sun:
        sun.scale(scale).shift([center[0], center[1], 0])
    if not with_cloud:
        cloud.scale(scale).shift([center[0], center[1], 0])

    g.bedrock = bedrock
    g.soil = soil
    g.stream = stream
    g.ripples = ripples
    g.trees = trees
    g.boundary = boundary
    g.sun = sun
    g.cloud = cloud
    g.anchors = anchors
    return g


def add_stream_drift(valley, speed=0.45):
    """Subtle continuous drift of stream ripples inside the channel (shows real water flow)."""
    base_xs = [r.get_center()[0] for r in valley.ripples]
    x_min = valley.stream.get_left()[0] + 0.18
    x_max = valley.stream.get_right()[0] - 0.18
    span = max(x_max - x_min, 0.5)
    t_box = [0.0]

    def update_ripples(mob, dt):
        t_box[0] += dt
        for i, r in enumerate(mob):
            off = (base_xs[i] - x_min + t_box[0] * speed) % span
            r.move_to([x_min + off, r.get_center()[1], 0])

    valley.ripples.add_updater(update_ripples)
    return valley.ripples


def make_loop_dot(path_mob, color=TEAL, radius=0.105, period=2.6, phase=0.0):
    """A dot that genuinely travels continuously along a closed/open path while the process is discussed."""
    t_box = [phase * period]
    d = Dot(path_mob.point_from_proportion(phase % 1.0), radius=radius, color=color)
    d.layout_ok = True

    def upd(mob, dt):
        t_box[0] += dt
        p = (t_box[0] / period) % 1.0
        mob.move_to(path_mob.point_from_proportion(p))

    d.add_updater(upd)
    return d


def make_wavy_heat(start, end, color=AMBER, amp=0.09, waves=3, width=3.2):
    """Short wavy heat line from start to end."""
    s, e = np.array(start, dtype=float), np.array(end, dtype=float)
    d = e - s
    length = np.linalg.norm(d)
    u = d / max(length, 1e-6)
    n = np.array([-u[1], u[0], 0.0])
    ts = np.linspace(0, 1, 40)
    pts = [s + t * d + amp * np.sin(t * waves * TAU) * n for t in ts]
    m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
    m.set_points_as_corners(pts)
    m.layout_ok = True
    return m


# ------------------------------------------------------------------ S00 Hook
class S00G7Hook(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        valley = make_valley(center=(0.0, -0.68), scale=1.12, with_boundary=False, with_sun=False, with_cloud=True)
        add_stream_drift(valley, speed=0.55)

        # Method name visible from the very first frame (0:00)
        title_top = T("Ecosystem budgets", size=44, color=TEXT, weight=BOLD).move_to([0.35, 2.95, 0])
        self.add(badge, valley, title_top, scope_tag("schematic"))

        # Small steady rain dots under cloud right away
        rng = np.random.default_rng(7)
        cloud_b = valley.cloud.get_bottom()
        rain_arrow = Arrow(
            cloud_b + DOWN * 0.06,
            valley.anchors[1].get_center() + UP * 0.25,
            color=BLUE_IN, stroke_width=6.0, buff=0.04,
        )
        rain_arrow.layout_ok = True

        stream_arrow = Arrow(
            valley.anchors[2].get_center() + LEFT * 0.65,
            valley.anchors[3].get_center() + RIGHT * 0.25,
            color=RED_OUT, stroke_width=6.0, buff=0.04,
        )
        stream_arrow.layout_ok = True

        rain_dots = VGroup(*[
            Dot(cloud_b + np.array([rng.uniform(-0.55, 0.55), rng.uniform(-0.18, 0.0), 0]),
                radius=0.085, color=TEAL)
            for _ in range(6)
        ])
        for d in rain_dots:
            d.layout_ok = True
        self.add(rain_dots)

        # Soft entrance drift before the question cue
        self.play(
            LaggedStart(*[d.animate.shift(DOWN * 0.95) for d in rain_dots], lag_ratio=0.12),
            run_time=1.8,
        )

        # On 'gaining or losing nitrogen', animate TEAL dots in rain (BLUE) and out stream (RED)
        self.at("gaining or losing")
        n_in_dots = VGroup(*[Dot(rain_arrow.get_start(), radius=0.095, color=TEAL) for _ in range(3)])
        n_out_dots = VGroup(*[Dot(stream_arrow.get_start(), radius=0.095, color=TEAL) for _ in range(3)])
        for d in (*n_in_dots, *n_out_dots):
            d.layout_ok = True
        self.play(
            FadeOut(rain_dots),
            Create(rain_arrow),
            Create(stream_arrow),
            run_time=0.5,
        )
        self.play(
            LaggedStart(*[MoveAlongPath(d, rain_arrow) for d in n_in_dots], lag_ratio=0.22),
            LaggedStart(*[MoveAlongPath(d, stream_arrow) for d in n_out_dots], lag_ratio=0.22),
            run_time=1.35,
        )
        self.remove(*n_in_dots, *n_out_dots)

        # Keep continuous dot motion along both arrows while the question lands
        in_runner = make_loop_dot(rain_arrow, color=TEAL, radius=0.09, period=1.5, phase=0.0)
        out_runner = make_loop_dot(stream_arrow, color=TEAL, radius=0.09, period=1.5, phase=0.5)
        self.add(in_runner, out_runner)

        # On 'and how much?', pulse valley outline softly (no dashed violet border) and hold '+ / - ?' tag
        self.at("and how much")
        q_pill = RoundedRectangle(width=2.75, height=0.95, corner_radius=0.22,
                                  fill_color=BG, fill_opacity=0.92,
                                  stroke_color=GOLD, stroke_width=3.5).move_to([0.0, 0.35, 0])
        q_txt = T("+ / − ?", size=42, color=GOLD, weight=BOLD).move_to(q_pill.get_center())
        q_grp = VGroup(q_pill, q_txt)
        self.play(
            FadeIn(q_grp, scale=0.85),
            valley.soil.animate.set_stroke(color=GOLD, width=4.2),
            valley.bedrock.animate.set_stroke(color=GOLD, width=3.2),
            run_time=0.45,
        )
        self.play(
            valley.soil.animate.set_stroke(color=SOIL_STROKE, width=2.2),
            valley.bedrock.animate.set_stroke(color=BEDROCK_STROKE, width=2.2),
            run_time=0.5,
        )
        self.finish()


# ------------------------------------------------------------------ S01 Title
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Ecosystem Mass and Energy Budgets"


# ------------------------------------------------------------------ S02 Grade 7 Accounts
# ------------------------------------------------------------------ S02 Grade 7 Accounts
class S02G7Accounts(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        valley = make_valley(center=(-2.15, -0.50), scale=0.80, with_boundary=False, with_sun=False, with_cloud=True)
        add_stream_drift(valley, speed=0.4)
        self.add(badge, valley, scope_tag("schematic"))

        # Large phone-readable bank-account ledger over right third
        def make_ledger_box(title_text, title_color):
            frame = RoundedRectangle(width=4.75, height=4.05, corner_radius=0.16,
                                     stroke_color=title_color, stroke_width=3.0,
                                     fill_color=BG, fill_opacity=0.94).move_to([4.05, -0.15, 0])
            head = T(title_text, size=32, color=title_color, weight=BOLD).move_to([4.05, 1.42, 0])
            rule = Line([1.88, 1.05, 0], [6.22, 1.05, 0], color=GRAY, stroke_width=2.0)
            c_in = T("In", size=28, color=BLUE_IN, weight=BOLD).move_to([2.48, 0.62, 0])
            c_out = T("Out", size=28, color=RED_OUT, weight=BOLD).move_to([3.78, 0.62, 0])
            c_st = T("Stored", size=28, color=TEXT, weight=BOLD).move_to([5.36, 0.62, 0])
            div1 = Line([3.10, 0.92, 0], [3.10, -1.95, 0], color=GRAY, stroke_width=1.6)
            div2 = Line([4.46, 0.92, 0], [4.46, -1.95, 0], color=GRAY, stroke_width=1.6)
            g = VGroup(frame, head, rule, c_in, c_out, c_st, div1, div2)
            g.head = head
            g.frame = frame
            return g

        ledger = make_ledger_box("Bank account", GOLD)
        self.play(FadeIn(ledger, shift=LEFT * 0.2), run_time=0.75)

        # Generic credit / debit / stored marks (drop from just under header line inside columns)
        self.at("comes in")
        credit = M("+", size=48, color=BLUE_IN).move_to([2.48, 0.22, 0])
        self.play(credit.animate.move_to([2.48, -0.45, 0]), run_time=0.65)

        self.at("goes out")
        debit = M("−", size=48, color=RED_OUT).move_to([3.78, 0.22, 0])
        self.play(debit.animate.move_to([3.78, -0.45, 0]), run_time=0.65)

        self.at("stays")
        bal_box = RoundedRectangle(width=0.84, height=0.92, corner_radius=0.10,
                                   fill_color=TEXT, fill_opacity=0.22,
                                   stroke_color=TEXT, stroke_width=2.6).move_to([5.36, -0.45, 0])
        self.play(FadeIn(bal_box, scale=0.85), run_time=0.45)
        self.play(bal_box.animate.scale(1.16), rate_func=there_and_back, run_time=0.4)

        # On 'follow nitrogen', relabel ledger 'Nitrogen (mass)' & keep TEAL dots entering/leaving/stored
        self.at("follow nitrogen")
        old_head = ledger.head
        ledger.remove(old_head)
        n_head = T("Nitrogen (mass)", size=32, color=TEAL, weight=BOLD).move_to(old_head.get_center())
        rain_arrow = Arrow(
            valley.cloud.get_bottom() + DOWN * 0.04,
            valley.anchors[1].get_center() + UP * 0.25,
            color=BLUE_IN, stroke_width=5.0, buff=0.04,
        )
        stream_arrow = Arrow(
            valley.anchors[2].get_center() + LEFT * 0.55,
            valley.anchors[3].get_center() + RIGHT * 0.15,
            color=RED_OUT, stroke_width=5.0, buff=0.04,
        )
        rain_arrow.layout_ok = stream_arrow.layout_ok = True
        stored_dots = VGroup(
            Dot(valley.trees[1].get_center() + UP * 0.08, radius=0.085, color=TEAL),
            Dot(valley.trees[2].get_center() + UP * 0.06, radius=0.085, color=TEAL),
            Dot(valley.anchors[1].get_center() + LEFT * 0.25, radius=0.085, color=TEAL),
            Dot(valley.anchors[8].get_center() + RIGHT * 0.12, radius=0.085, color=TEAL),
        )
        for m in stored_dots:
            m.layout_ok = True
        rain_runner = make_loop_dot(rain_arrow, color=TEAL, radius=0.085, period=1.6, phase=0.0)
        stream_runner = make_loop_dot(stream_arrow, color=TEAL, radius=0.085, period=1.6, phase=0.4)

        self.play(FadeOut(old_head), run_time=0.22)
        self.remove(old_head)
        ledger.add(n_head)
        ledger.head = n_head
        self.play(
            ledger.frame.animate.set_stroke(color=TEAL),
            FadeIn(n_head),
            Create(rain_arrow),
            Create(stream_arrow),
            FadeIn(stored_dots),
            run_time=0.80,
        )
        self.add(rain_runner, stream_runner)

        # On 'energy budget', gently dim ledger & show brief AMBER sunlight -> single wavy AMBER heat exiting upward
        self.at("energy budget")
        ledger_all = VGroup(ledger, credit, debit, bal_box)
        self.play(ledger_all.animate.set_opacity(0.32), run_time=0.45)

        sun_in = Arrow(
            valley.trees[1].get_top() + np.array([-0.85, 0.72, 0]),
            valley.trees[1].get_top() + DOWN * 0.04,
            color=AMBER, stroke_width=5.0, buff=0.06,
        )
        sun_in.layout_ok = True
        self.play(Create(sun_in), run_time=0.8)

        self.at("leaves as heat")
        h_start = valley.trees[1].get_top() + UP * 0.10
        h_mid = h_start + UP * 0.82 + RIGHT * 0.15
        heat_wave = make_wavy_heat(h_start, h_mid, color=AMBER, amp=0.09, waves=3, width=3.8)
        heat_out = Arrow(h_mid, h_mid + UP * 0.72, color=RED_OUT, stroke_width=5.0, buff=0.02)
        heat_wave.layout_ok = heat_out.layout_ok = True
        heat_lab = T("Heat (leaves)", size=24, color=AMBER, weight=BOLD).next_to(heat_out, RIGHT, buff=0.14)
        self.play(Create(heat_wave), Create(heat_out), FadeIn(heat_lab), run_time=0.85)

        # Fade AMBER energy marks cleanly out at the end so only nitrogen stays active
        self.play(
            FadeOut(VGroup(sun_in, heat_wave, heat_out, heat_lab)),
            ledger_all.animate.set_opacity(1.0),
            run_time=0.75,
        )
        self.finish()


# ------------------------------------------------------------------ S03 High school Scope
class S03HsScope(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # starts at Grade 7 so hop to High school is visible
        valley = make_valley(center=(0.45, -0.92), scale=0.96, with_boundary=False, with_sun=False, with_cloud=True)
        add_stream_drift(valley, speed=0.45)
        self.add(badge, valley, scope_tag("schematic"))

        # Hex hops to High school on "first outline the" + trace VIOLET boundary
        self.at("first outline the")
        badge_hop(self, badge, 1, run_time=0.6)
        self.play(Create(valley.boundary), run_time=1.15)

        self.at("boundary")
        b_label = T("boundary", size=28, color=VIOLET, weight=BOLD).move_to([3.05, 1.38, 0])
        self.play(FadeIn(b_label), run_time=0.45)

        self.at("entering")
        in_arrow = Arrow(
            valley.anchors[0].get_center() + UP * 0.1,
            valley.anchors[12].get_center() + DOWN * 0.45,
            color=BLUE_IN, stroke_width=6, buff=0.05,
        )
        in_dot = Circle(radius=0.18, stroke_color=BLUE_IN, stroke_width=4, fill_opacity=0).move_to(valley.anchors[12].get_center())
        in_arrow.layout_ok = in_dot.layout_ok = True
        in_lab = T("entering", size=26, color=BLUE_IN, weight=BOLD).next_to(in_arrow, LEFT, buff=0.18)
        self.play(Create(in_arrow), FadeIn(in_lab), run_time=0.55)
        self.play(in_dot.animate.scale(1.6).set_opacity(0), run_time=0.5)

        self.at("leaving")
        out_arrow = Arrow(
            valley.anchors[2].get_center() + LEFT * 0.55,
            valley.anchors[3].get_center() + RIGHT * 0.2,
            color=RED_OUT, stroke_width=6, buff=0.05,
        )
        out_dot = Circle(radius=0.18, stroke_color=RED_OUT, stroke_width=4, fill_opacity=0).move_to(valley.anchors[2].get_center())
        out_arrow.layout_ok = out_dot.layout_ok = True
        out_lab = T("leaving", size=26, color=RED_OUT, weight=BOLD).next_to(out_arrow, UP, buff=0.18)
        self.play(Create(out_arrow), FadeIn(out_lab), run_time=0.55)
        self.play(out_dot.animate.scale(1.6).set_opacity(0), run_time=0.5)

        # Fade crossing highlights & boundary label before last sentence
        self.at("same area")
        self.play(FadeOut(VGroup(in_arrow, in_lab, out_arrow, out_lab, b_label)), run_time=0.45)

        # Small calendar icon + single header "Same area, year, units"
        cal_box = RoundedRectangle(width=0.92, height=0.78, corner_radius=0.08,
                                   stroke_color=TEXT, stroke_width=2.5, fill_color=BG, fill_opacity=0.9)
        cal_bar = Rectangle(width=0.92, height=0.18, fill_color=GOLD, fill_opacity=0.9, stroke_width=0).move_to(cal_box.get_top() + DOWN * 0.09)
        cal_txt = M("1 yr", size=22, color=TEXT).move_to(cal_box.get_center() + DOWN * 0.10)
        cal_icon = VGroup(cal_box, cal_bar, cal_txt)
        hdr_txt = T("Same area, year, units", size=32, color=TEXT, weight=BOLD)
        hdr = VGroup(cal_icon, hdr_txt).arrange(RIGHT, buff=0.25).move_to([0.9, 2.86, 0])
        self.play(FadeIn(hdr, shift=DOWN * 0.15), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S04 High school Measure
class S04HsMeasure(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        valley = make_valley(center=(-4.15, -0.65), scale=0.46, with_boundary=True, with_sun=False, with_cloud=False)
        add_stream_drift(valley, speed=0.35)
        self.add(badge, valley, scope_tag("schematic"))

        # Stationary TEAL dots in tree wood and soil
        pool_dots = VGroup(
            Dot(valley.trees[1].get_center() + UP * 0.08, radius=0.08, color=TEAL),
            Dot(valley.trees[2].get_center() + UP * 0.05, radius=0.08, color=TEAL),
            Dot(valley.anchors[8].get_center() + RIGHT * 0.08, radius=0.08, color=TEAL),
            Dot(valley.anchors[1].get_center() + LEFT * 0.10, radius=0.08, color=TEAL),
        )
        for d in pool_dots:
            d.layout_ok = True
        self.play(FadeIn(pool_dots), run_time=0.55)

        # On 'pool', bracket them boldly as 'Pool (stored)'
        self.at("pool")
        pool_brace = Brace(pool_dots, DOWN, color=TEAL, buff=0.42)
        pool_lab = T("Pool (stored)", size=26, color=TEAL, weight=BOLD).next_to(pool_brace, DOWN, buff=0.14)
        self.play(GrowFromCenter(pool_brace), FadeIn(pool_lab), run_time=0.6)

        # On 'flux', move TEAL dots along GRAY internal arrow (soil->tree) and RED stream-outlet arrow
        self.at("flux")
        int_arrow = Arrow(
            valley.anchors[8].get_center(),
            valley.trees[2].get_center() + UP * 0.06,
            color=GRAY, stroke_width=4.5, buff=0.04,
        )
        st_arrow = Arrow(
            valley.anchors[2].get_center() + LEFT * 0.42,
            valley.anchors[3].get_center() + RIGHT * 0.18,
            color=RED_OUT, stroke_width=5.5, buff=0.04,
        )
        int_arrow.layout_ok = st_arrow.layout_ok = True
        flux_lab = T("Flux (rate)", size=26, color=RED_OUT, weight=BOLD).move_to([-4.10, 0.95, 0])
        int_dot = make_loop_dot(int_arrow, color=TEAL, radius=0.075, period=1.5, phase=0.0)
        st_dot = make_loop_dot(st_arrow, color=TEAL, radius=0.075, period=1.4, phase=0.35)
        self.play(
            FadeOut(VGroup(pool_brace, pool_lab)),
            Create(int_arrow),
            Create(st_arrow),
            FadeIn(flux_lab),
            run_time=0.65,
        )
        self.add(int_dot, st_dot)

        # Calculation card in the right two thirds
        card_cx = 2.48
        card_frame = RoundedRectangle(width=8.00, height=4.95, corner_radius=0.18,
                                      stroke_color=TEAL, stroke_width=3.0,
                                      fill_color=BG, fill_opacity=0.95).move_to([card_cx, 0.0, 0])
        card_ttl = T("Stream output", size=32, color=TEXT, weight=BOLD).move_to([0.22, 1.98, 0])
        quiet_line = T("Same method for rain; gas uses other tools.", size=22, color=GREY).move_to([card_cx, -2.92, 0])

        # On 'For the stream', pulse RED arrow & reveal card
        self.at("for the stream")
        self.play(
            Indicate(st_arrow, color=RED_OUT, scale_factor=1.22),
            FadeIn(VGroup(card_frame, card_ttl, quiet_line), shift=LEFT * 0.15),
            run_time=0.75,
        )

        # Top row: Vial ('Nitrogen / L') x Gauge ('Water flowing out')
        self.at("multiply nitrogen")
        vial_x, top_y = -0.30, 0.72
        vial = RoundedRectangle(width=0.90, height=1.18, corner_radius=0.12,
                                stroke_color=TEXT, stroke_width=2.5,
                                fill_color=STREAM_FILL, fill_opacity=0.40).move_to([vial_x, top_y, 0])
        rng_v = np.random.default_rng(19)
        v_dots = VGroup(*[
            Dot([vial_x + rng_v.uniform(-0.26, 0.26), top_y + rng_v.uniform(-0.38, 0.34), 0],
                radius=0.062, color=TEAL)
            for _ in range(7)
        ])
        v_lab = T("Nitrogen / L", size=22, color=TEAL, weight=BOLD).next_to(vial, DOWN, buff=0.12)
        times_sym = M("×", size=38, color=TEXT).move_to([0.74, top_y, 0])

        gx = 1.92
        g_outline = Polygon(
            [gx - 0.62, top_y + 0.52, 0], [gx - 0.44, top_y - 0.58, 0],
            [gx + 0.44, top_y - 0.58, 0], [gx + 0.62, top_y + 0.52, 0],
            stroke_color=TEXT, stroke_width=2.4, fill_opacity=0,
        )
        g_fill = Polygon(
            [gx - 0.42, top_y - 0.56, 0], [gx + 0.42, top_y - 0.56, 0],
            [gx + 0.54, top_y + 0.20, 0], [gx - 0.54, top_y + 0.20, 0],
            fill_color=STREAM_HIGHLIGHT, fill_opacity=0.82, stroke_width=0,
        )
        g_ticks = VGroup(*[
            Line([gx - 0.08, top_y - 0.36 + k * 0.20, 0], [gx + 0.08, top_y - 0.36 + k * 0.20, 0],
                 color=TEXT, stroke_width=1.8)
            for k in range(4)
        ])
        g_outline.layout_ok = g_fill.layout_ok = g_ticks.layout_ok = True
        g_lab = T("Water\nflowing out", size=22, color=STREAM_HIGHLIGHT, weight=BOLD, line_spacing=0.85).next_to(g_outline, DOWN, buff=0.10)

        self.play(
            FadeIn(VGroup(vial, v_dots, v_lab)),
            FadeIn(times_sym),
            FadeIn(VGroup(g_fill, g_outline, g_ticks, g_lab)),
            run_time=0.8,
        )

        # On 'period by period', show '= Period amount' pulsing bar
        self.at("period by period")
        eq_sym = M("=", size=38, color=TEXT).move_to([3.08, top_y, 0])
        per_bar = RoundedRectangle(width=0.76, height=0.76, corner_radius=0.08,
                                   fill_color=TEAL, fill_opacity=0.72,
                                   stroke_color=TEAL, stroke_width=2.4).move_to([4.12, top_y - 0.12, 0])
        per_lab = T("Period amount", size=22, color=TEAL, weight=BOLD).next_to(per_bar, DOWN, buff=0.12)
        self.play(FadeIn(eq_sym), FadeIn(VGroup(per_bar, per_lab), scale=0.85), run_time=0.45)
        self.play(per_bar.animate.scale(1.14), rate_func=there_and_back, run_time=0.45)

        # Bottom row: 4 unnumbered schematic period bars sliding into 'Yearly total' container
        self.at("add up the year")
        cont_x, cont_bot = 5.45, -1.96
        bar_hs = [0.30, 0.50, 0.40, 0.46]  # sum = 1.66 (stays well below 'Period amount'!)
        cont_h = sum(bar_hs) + 0.08
        cont_w = 1.12
        container = Rectangle(width=cont_w, height=cont_h,
                              stroke_color=TEXT, stroke_width=2.6,
                              fill_color=BG, fill_opacity=0.5).move_to([cont_x, cont_bot + cont_h / 2, 0])
        cont_lab = T("Yearly total", size=22, color=TEAL, weight=BOLD).move_to([cont_x, cont_bot - 0.24, 0])
        src_xs = [-0.20, 0.90, 2.00, 3.10]
        src_bars = VGroup()
        for i, (sx, bh) in enumerate(zip(src_xs, bar_hs)):
            bb = Rectangle(width=0.72, height=bh,
                           fill_color=TEAL, fill_opacity=0.52 + 0.12 * i,
                           stroke_color=TEAL, stroke_width=2.0)
            bb.move_to([sx, cont_bot + 0.04 + bh / 2, 0])
            src_bars.add(bb)
        self.play(FadeIn(VGroup(container, cont_lab, src_bars)), run_time=0.25)

        cur_y = cont_bot + 0.04
        inner_w = cont_w - 0.18
        slides = []
        for i, (bb, bh) in enumerate(zip(src_bars, bar_hs)):
            target_y = cur_y + bh / 2
            cur_y += bh
            slides.append(bb.animate.stretch_to_fit_width(inner_w).move_to([cont_x, target_y, 0]))
        self.play(LaggedStart(*slides, lag_ratio=0.3), run_time=0.9)

        # On 'divide by', show 'divide by area (ha)' beside the Yearly total container
        self.at("divide by")
        div_lab = T("divide by\narea (ha)", size=26, color=TEAL, weight=BOLD, line_spacing=0.85).move_to([3.95, -0.95, 0])
        div_arr = Arrow([4.40, -1.38, 0], [4.85, -1.62, 0], color=TEAL, stroke_width=4.0, buff=0.02)
        div_arr.layout_ok = True
        self.play(FadeIn(div_lab, shift=RIGHT * 0.15), Create(div_arr), run_time=0.5)

        # On 'three kilograms', lock top label to '3 kg N/ha/yr' with muted subtitle
        self.at("three kilograms")
        val_lbl = T("3 kg N/ha/yr", size=32, color=TEAL, weight=BOLD).move_to([4.55, 2.02, 0])
        sub_lbl = T("invented valley - stream output - schematic", size=22, color=GREY).move_to([3.05, 1.54, 0])
        self.play(FadeIn(val_lbl, scale=0.9), FadeIn(sub_lbl), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ Shared rebuilt budget builder (S07-S10)
HEADER_REBUILT = "Invented budget - kg N per hectare, this year"


def build_rebuilt_budget_valley():
    """Shared valley & arrow anchors for S07-S10 so S08 -> S09 -> S10 match pixel-for-pixel."""
    valley = make_valley(center=(0.0, -0.78), scale=0.94, with_boundary=True, with_sun=False, with_cloud=True)
    header = T(HEADER_REBUILT, size=24, color=TEXT, weight=BOLD).move_to([1.35, 3.22, 0])

    # Arrow 1: Rain (BLUE arrow crossing top VIOLET boundary on left-centre)
    rain_top = np.array([-0.85, 1.58, 0])
    rain_bot = np.array([-0.85, 0.35, 0])
    rain_arrow = Arrow(rain_top, rain_bot, color=BLUE_IN, stroke_width=6.0, buff=0.02)
    rain_arrow.layout_ok = True
    rain_lab = T("Rain", size=24, color=BLUE_IN, weight=BOLD).next_to(rain_arrow, LEFT, buff=0.14).shift(UP * 0.15)

    # Arrow 2: N2 gas pulled in by soil microbes (BLUE arrow crossing top VIOLET boundary right of rain)
    fix_top = np.array([0.85, 1.58, 0])
    pocket_pos = np.array([0.85, -0.72, 0])
    fix_arrow = Arrow(fix_top, pocket_pos + UP * 0.24, color=BLUE_IN, stroke_width=6.0, buff=0.02)
    fix_arrow.layout_ok = True
    n2_lab = T("N₂ gas", size=22, color=TEXT).move_to([0.85, 1.82, 0])
    pocket = RoundedRectangle(width=0.95, height=0.42, corner_radius=0.18,
                              fill_color="#1E4B4F", fill_opacity=0.92,
                              stroke_color=TEAL, stroke_width=2.8).move_to(pocket_pos)
    pocket.layout_ok = True

    # Combined top bracket over both BLUE arrows (clear gap under header at y=3.22)
    in_brace = BraceBetweenPoints([-1.02, 2.02, 0], [1.02, 2.02, 0], direction=UP, color=BLUE_IN)
    in_brace.layout_ok = True
    in_total = T("Total input: 14 kg N", size=24, color=BLUE_IN, weight=BOLD).next_to(in_brace, UP, buff=0.06)

    # Output 1: Stream RED arrow
    st_arrow = Arrow(
        valley.anchors[2].get_center() + LEFT * 0.55,
        valley.anchors[3].get_center() + RIGHT * 0.35,
        color=RED_OUT, stroke_width=6.0, buff=0.04,
    )
    st_arrow.layout_ok = True
    st_lab = T("Stream: 3 kg", size=24, color=RED_OUT, weight=BOLD).next_to(st_arrow, UP, buff=0.14)

    # Output 2: Low-oxygen soil microbe pocket + rising gas loss RED arrow (shifted right clear of N2 gas)
    lowo2_pos = np.array([2.15, -1.62, 0])
    lowo2 = RoundedRectangle(width=1.42, height=0.48, corner_radius=0.18,
                             fill_color="#1D2A38", fill_opacity=0.95,
                             stroke_color=RED_OUT, stroke_width=2.4).move_to(lowo2_pos)
    lowo2.layout_ok = True
    gas_arrow = Arrow(
        lowo2_pos + UP * 0.25,
        np.array([2.15, 1.56, 0]),
        color=RED_OUT, stroke_width=6.0, buff=0.02,
    )
    gas_arrow.layout_ok = True
    gas_lab = T("Gas loss: 2 kg", size=24, color=RED_OUT, weight=BOLD).next_to(gas_arrow, UP, buff=0.10).shift(RIGHT * 0.72)

    # Bottom-right high-contrast question card
    card_box = RoundedRectangle(width=6.45, height=1.22, corner_radius=0.16,
                                stroke_color=GOLD, stroke_width=3.0,
                                fill_color=BG, fill_opacity=0.95).move_to([2.95, -3.02, 0])
    card_txt = VGroup(
        T("Storage change = Inputs − Outputs", size=24, color=TEXT),
        T("How much does the valley gain?", size=26, color=GOLD, weight=BOLD),
    ).arrange(DOWN, buff=0.08).move_to(card_box.get_center())

    return {
        "valley": valley,
        "header": header,
        "rain_arrow": rain_arrow,
        "rain_lab": rain_lab,
        "fix_arrow": fix_arrow,
        "n2_lab": n2_lab,
        "pocket": pocket,
        "in_brace": in_brace,
        "in_total": in_total,
        "st_arrow": st_arrow,
        "st_lab": st_lab,
        "lowo2": lowo2,
        "gas_arrow": gas_arrow,
        "gas_lab": gas_lab,
        "card_box": card_box,
        "card_txt": card_txt,
    }


# ------------------------------------------------------------------ S07 College Balance
class S07ColBalance(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # starts High school -> hops to College
        bv = build_rebuilt_budget_valley()
        valley = bv["valley"]
        add_stream_drift(valley, speed=0.4)
        self.add(badge, valley, bv["header"])

        # Hex hops to College on first words
        self.at("matter is not")
        badge_hop(self, badge, 2, run_time=0.6)

        # Rule across top band above valley
        self.at("inputs minus outputs")
        eq_card = boxed_label("Storage change = Inputs − Outputs", TEXT, size=26, pad=0.18, fill_opacity=0.0).move_to([1.35, 2.38, 0])
        eq_bg = BackgroundRectangle(eq_card, fill_color=BG, fill_opacity=0.94, buff=0.04)
        eq_grp = VGroup(eq_bg, eq_card)
        self.play(FadeIn(eq_grp, shift=DOWN * 0.10), run_time=0.6)

        # Arrow 1: Rain + TEAL dots
        self.at("rain")
        self.play(FadeOut(eq_grp), run_time=0.3)
        rain_dots = VGroup(*[Dot(bv["rain_arrow"].get_start() + LEFT * 0.08 + UP * (0.12 * i), radius=0.075, color=TEAL) for i in range(3)])
        for d in rain_dots:
            d.layout_ok = True
        self.play(
            Create(bv["rain_arrow"]),
            FadeIn(bv["rain_lab"]),
            LaggedStart(*[MoveAlongPath(d, bv["rain_arrow"]) for d in rain_dots], lag_ratio=0.18),
            run_time=0.75,
        )
        self.remove(*rain_dots)

        # Arrow 2: pale swirling N2 gas dots -> BLUE arrow across VIOLET boundary -> glowing soil-microbe pocket
        self.at("microbes that pull")
        gas_dots = VGroup(*[
            Dot(bv["fix_arrow"].get_start() + np.array([dx, dy, 0]), radius=0.07, color="#D8E6F2")
            for dx, dy in [(-0.18, 0.16), (0.04, 0.24), (0.20, 0.12)]
        ])
        for d in gas_dots:
            d.layout_ok = True
        mic_lab = T("Air gas pulled in by soil microbes", size=22, color=TEAL, weight=BOLD).move_to([3.55, -0.78, 0])
        mic_bg = BackgroundRectangle(mic_lab, fill_color=BG, fill_opacity=1.0, buff=0.10)
        self.play(
            FadeIn(bv["n2_lab"]),
            FadeIn(gas_dots),
            Create(bv["fix_arrow"]),
            FadeIn(bv["pocket"], scale=0.8),
            run_time=0.8,
        )
        self.play(
            LaggedStart(*[d.animate.move_to(bv["pocket"].get_center()).set_color(TEAL) for d in gas_dots], lag_ratio=0.18),
            FadeIn(VGroup(mic_bg, mic_lab)),
            run_time=1.0,
        )
        self.remove(*gas_dots)

        # Bracket both BLUE arrows as 'Total input: 14 kg N'
        self.at("14 kilograms")
        self.play(
            GrowFromCenter(bv["in_brace"]),
            FadeIn(bv["in_total"], shift=DOWN * 0.08),
            run_time=0.55,
        )

        # On 'hectare', briefly outline a small square patch on the valley floor labeled '1 hectare'
        self.at("hectare")
        ha_sq = Square(side_length=0.55, stroke_color=GOLD, stroke_width=3.2,
                       fill_color=GOLD, fill_opacity=0.18).move_to([-2.45, -1.65, 0])
        ha_lab = T("1 hectare", size=24, color=GOLD, weight=BOLD).next_to(ha_sq, RIGHT, buff=0.14)
        ha_bg = BackgroundRectangle(ha_lab, fill_color=BG, fill_opacity=0.88, buff=0.04)
        self.play(Create(ha_sq), FadeIn(VGroup(ha_bg, ha_lab)), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S08 College Predict
class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        bv = build_rebuilt_budget_valley()
        valley = bv["valley"]
        add_stream_drift(valley, speed=0.4)
        self.add(
            badge, valley, bv["header"],
            bv["rain_arrow"], bv["rain_lab"],
            bv["fix_arrow"], bv["n2_lab"], bv["pocket"],
            bv["in_brace"], bv["in_total"],
        )

        # On 'stream', TEAL dots ride RED arrow at stream outlet
        self.at("stream")
        st_dot = Dot(bv["st_arrow"].get_start(), radius=0.09, color=TEAL)
        st_dot.layout_ok = True
        self.play(
            Create(bv["st_arrow"]),
            FadeIn(bv["st_lab"]),
            MoveAlongPath(st_dot, bv["st_arrow"]),
            run_time=0.9,
        )
        self.remove(st_dot)

        # On 'microbes in low', highlight low-oxygen deep soil pocket + rising pale ringed bubbles -> RED arrow
        self.at("microbes in low")
        lowo2_lab = T("Low-oxygen soil", size=22, color=TEXT, weight=BOLD).next_to(bv["lowo2"], LEFT, buff=0.14)
        lowo2_bg = BackgroundRectangle(lowo2_lab, fill_color=BG, fill_opacity=0.90, buff=0.05)
        conv_lab = T("soil N → gas", size=22, color=RED_OUT).move_to([3.12, -0.15, 0])
        conv_bg = BackgroundRectangle(conv_lab, fill_color=BG, fill_opacity=0.88, buff=0.05)
        mic_icon = VGroup(
            Circle(radius=0.10, fill_color=TEAL, fill_opacity=0.9, stroke_width=0),
            Circle(radius=0.07, fill_color=TEAL, fill_opacity=0.75, stroke_width=0).shift(RIGHT * 0.14 + UP * 0.04),
        ).move_to(bv["lowo2"].get_center())
        bubbles = VGroup(*[
            Circle(radius=0.08, stroke_color="#E8F1FA", stroke_width=2.2, fill_opacity=0.15).move_to(bv["lowo2"].get_top() + UP * (0.08 * i))
            for i in range(3)
        ])
        for m in (mic_icon, *bubbles):
            m.layout_ok = True
        self.play(
            FadeIn(bv["lowo2"]),
            FadeIn(mic_icon),
            FadeIn(VGroup(lowo2_bg, lowo2_lab)),
            Create(bv["gas_arrow"]),
            FadeIn(bv["gas_lab"]),
            run_time=0.95,
        )
        self.play(
            LaggedStart(*[MoveAlongPath(b, bv["gas_arrow"]) for b in bubbles], lag_ratio=0.22),
            FadeIn(VGroup(conv_bg, conv_lab)),
            run_time=1.05,
        )
        self.remove(*bubbles)

        # Briefly bracket both RED arrows together as 'Only outputs'
        self.at("into gas")
        out_br = Brace(VGroup(bv["st_lab"], bv["gas_lab"]), RIGHT, color=RED_OUT)
        out_br_lab = T("Only outputs", size=22, color=RED_OUT, weight=BOLD).move_to([4.85, 0.95, 0])
        out_br_bg = BackgroundRectangle(out_br_lab, fill_color=BG, fill_opacity=0.95, buff=0.06)
        self.play(FadeIn(out_br), FadeIn(VGroup(out_br_bg, out_br_lab)), run_time=0.45)

        # On 'how much does', clear brief bracket/pocket callouts and reveal bottom-right question card
        self.at("how much does")
        self.play(
            FadeOut(VGroup(out_br, out_br_bg, out_br_lab, lowo2_bg, lowo2_lab, conv_bg, conv_lab, mic_icon)),
            FadeIn(VGroup(bv["card_box"], bv["card_txt"]), shift=UP * 0.12),
            run_time=0.65,
        )
        self.finish()


# ------------------------------------------------------------------ S09 Silent Predict Pause
class S09Pause(NarratedScene):
    """Hold exact final frame of rebuilt s08_col_predict for 4.5 s (slow stream drift only)."""
    def construct(self):
        bv = build_rebuilt_budget_valley()
        add_stream_drift(bv["valley"], speed=0.35)
        self.add(
            bv["valley"],
            bv["header"],
            bv["rain_arrow"], bv["rain_lab"],
            bv["fix_arrow"], bv["n2_lab"], bv["pocket"],
            bv["in_brace"], bv["in_total"],
            bv["st_arrow"], bv["st_lab"],
            bv["lowo2"], bv["gas_arrow"], bv["gas_lab"],
            bv["card_box"], bv["card_txt"],
        )
        self.wait(4.5)
        self.finish()


# ------------------------------------------------------------------ S10 College Answer
class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        bv = build_rebuilt_budget_valley()
        valley = bv["valley"]
        add_stream_drift(valley, speed=0.4)
        self.add(
            badge,
            valley,
            bv["header"],
            bv["rain_arrow"], bv["rain_lab"],
            bv["fix_arrow"], bv["n2_lab"], bv["pocket"],
            bv["in_brace"], bv["in_total"],
            bv["st_arrow"], bv["st_lab"],
            bv["lowo2"], bv["gas_arrow"], bv["gas_lab"],
            bv["card_box"], bv["card_txt"],
        )

        # On '3 plus 2 is 5', slide clean '3' and '2' tokens onto bottom-right card as '3 + 2 = 5'
        self.at("3 plus 2")
        out_eq = M("3 + 2 = 5", size=34, color=RED_OUT).move_to(bv["card_box"].get_center())
        num_3 = M("3", size=34, color=RED_OUT).move_to(bv["card_box"].get_center() + LEFT * 1.15)
        num_2 = M("2", size=34, color=RED_OUT).move_to(bv["card_box"].get_center() + RIGHT * 1.15)
        self.play(FadeOut(bv["card_txt"]), run_time=0.22)
        self.play(
            Indicate(bv["st_lab"], color=RED_OUT, scale_factor=1.10),
            Indicate(bv["gas_lab"], color=RED_OUT, scale_factor=1.10),
            FadeIn(num_3, shift=DOWN * 0.18),
            FadeIn(num_2, shift=DOWN * 0.18),
            run_time=0.50,
        )
        self.play(FadeOut(VGroup(num_3, num_2)), run_time=0.15)
        self.play(FadeIn(out_eq, scale=0.92), run_time=0.28)

        # On '14 minus 5', pulse bracketed BLUE input label & transition cleanly to '14 − 5 = +9'
        self.at("14 minus 5")
        in_num = M("14", size=34, color=BLUE_IN).move_to(bv["card_box"].get_center() + LEFT * 1.15)
        ans_eq = M("14 − 5 = +9", size=36, color=TEAL).move_to(bv["card_box"].get_center())
        self.play(FadeOut(out_eq), run_time=0.18)
        self.play(
            Indicate(bv["in_total"], color=BLUE_IN, scale_factor=1.08),
            FadeIn(in_num, shift=DOWN * 0.18),
            run_time=0.38,
        )
        self.play(FadeOut(in_num), run_time=0.15)
        tree_halo = valley.trees.copy()
        for m in tree_halo.family_members_with_points():
            m.set_fill(opacity=0).set_stroke(color=TEAL, width=5.0, opacity=1.0)
            m.layout_ok = True
        tree_halo.layout_ok = True
        self.play(
            FadeIn(ans_eq, scale=0.92),
            FadeIn(tree_halo),
            valley.soil.animate.set_stroke(color=TEAL, width=5.0),
            run_time=0.45,
        )

        # On 'gain of 9', highlight existing combined tree-and-soil store + attach 'Net gain: +9 kg N'
        self.at("gain of 9")
        net_tag = T("Net gain: +9 kg N", size=26, color=TEAL, weight=BOLD).move_to([4.35, 2.55, 0])
        self.play(
            FadeIn(net_tag),
            run_time=0.75,
        )
        self.finish()


# ------------------------------------------------------------------ S11 College Cycle
class S11ColCycle(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        valley = make_valley(center=(0.0, -0.70), scale=0.96, with_boundary=True, with_sun=False, with_cloud=True)
        add_stream_drift(valley, speed=0.4)
        net_tag = T("Net gain: +9 kg N per hectare this year", size=26, color=TEAL, weight=BOLD).move_to([1.5, 2.95, 0])
        in_arrow = Arrow(valley.anchors[0].get_center() + UP * 0.2, valley.anchors[12].get_center() + DOWN * 0.55,
                         color=BLUE_IN, stroke_width=4.0, buff=0.04)
        in_arrow.layout_ok = True
        self.add(badge, valley, net_tag, in_arrow, scope_tag("schematic"))

        # Clean, non-self-intersecting internal GRAY oval inside the boundary
        # Runs clockwise: soil (bottom-left) -> roots/trees (top) -> decomposers litter (right) -> soil
        loop_line = Ellipse(width=2.85, height=1.28, stroke_color=GRAY, stroke_width=4.5, fill_opacity=0)
        loop_line.rotate(-0.18).move_to([-0.42, -0.52, 0]).reverse_points()
        loop_line.layout_ok = True
        # Two crisp GRAY arrowheads showing loop direction
        tip_top = Triangle(fill_color=GRAY, fill_opacity=1.0, stroke_width=0).scale(0.14).rotate(-PI / 2 - 0.18).move_to(loop_line.point_from_proportion(0.75))
        tip_bot = Triangle(fill_color=GRAY, fill_opacity=1.0, stroke_width=0).scale(0.14).rotate(PI / 2 - 0.18).move_to(loop_line.point_from_proportion(0.25))
        tip_top.layout_ok = True
        tip_bot.layout_ok = True
        loop_tips = VGroup(tip_top, tip_bot)

        p_soil = loop_line.point_from_proportion(0.42)
        p_tree = loop_line.point_from_proportion(0.87)
        p_lit = loop_line.point_from_proportion(0.02)

        lit_patch = RoundedRectangle(width=1.18, height=0.36, corner_radius=0.1, fill_color=LITTER_FILL,
                                     fill_opacity=0.95, stroke_color=GRAY, stroke_width=2.0).move_to(p_lit + RIGHT * 0.25)
        lit_lab = T("Decomposers", size=22, color=TEXT).next_to(lit_patch, DOWN, buff=0.14)
        lit_patch.layout_ok = True

        dot = make_loop_dot(loop_line, color=TEAL, radius=0.115, period=2.4)

        self.at("from soil")
        self.play(Create(loop_line), FadeIn(loop_tips), run_time=0.55)
        self.add(dot)
        self.wait(1.0)

        self.at("fallen leaves")
        leaf = Dot(p_tree, radius=0.09, color=LITTER_FILL)
        self.play(FadeIn(lit_patch), FadeIn(lit_lab), leaf.animate.move_to(lit_patch.get_center()), run_time=0.8)
        self.remove(leaf)

        self.at("far larger")
        self.play(
            loop_line.animate.set_stroke(width=10.0),
            loop_tips.animate.scale(1.25),
            run_time=0.9,
        )

        self.at("leaves one pool")
        soil_pool = Circle(radius=0.38, stroke_color=TEAL, stroke_width=3.0, fill_opacity=0.16).move_to(p_soil)
        tree_pool = Circle(radius=0.38, stroke_color=TEAL, stroke_width=3.0, fill_opacity=0.16).move_to(p_tree)
        minus_t = M("−", size=34, color=RED_OUT).next_to(soil_pool, LEFT, buff=0.20)
        plus_t = M("+", size=34, color=BLUE_IN).next_to(tree_pool, RIGHT, buff=0.20)
        self.play(FadeIn(VGroup(soil_pool, tree_pool, minus_t, plus_t)), run_time=0.65)

        self.at("cancels")
        # Merge the two pool outlines into one whole-valley account matching the outer VIOLET boundary
        mid_pt = (p_soil + p_tree) / 2
        merged_pool = valley.boundary.copy().set_stroke(color=TEAL, width=4.0, opacity=0.9)
        merged_pool.layout_ok = True
        cancel_lab = T("cancels inside boundary", size=26, color=TEXT, weight=BOLD).move_to([2.45, 2.25, 0])
        self.play(
            minus_t.animate.move_to(mid_pt).set_opacity(0),
            plus_t.animate.move_to(mid_pt).set_opacity(0),
            ReplacementTransform(VGroup(soil_pool, tree_pool), merged_pool),
            FadeIn(cancel_lab),
            run_time=0.75,
        )
        self.play(
            FadeOut(merged_pool),
            Indicate(valley.boundary, color=VIOLET, scale_factor=1.02),
            run_time=0.55,
        )
        self.remove(minus_t, plus_t)
        self.finish()


# ------------------------------------------------------------------ S12 Graduate Check (merged)
class S12GradCheck(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # starts College -> hops to Graduate
        self.add(badge)

        # Plot geometry in left two thirds: x in [-3.85, 1.45], y in [-2.25, 1.35]
        x0, x1 = -3.85, 1.45
        y0, y1 = -2.25, 1.35
        start_x, end_x = -3.05, 0.85
        soil_y = -1.30
        start_mean_y = -0.65
        calc_end_y = 0.68
        band_half = 0.42
        err_half = 0.44

        # Axes + faint horizontal gridlines
        y_axis = Line([x0, y0, 0], [x0, y1, 0], color=TEXT, stroke_width=2.6)
        x_axis = Line([x0, y0, 0], [x1, y0, 0], color=TEXT, stroke_width=2.6)
        # Zigzag axis break near bottom of y-axis
        brk_y = y0 + 0.48
        zigzag = VMobject(stroke_color=TEXT, stroke_width=2.4, fill_opacity=0)
        zigzag.set_points_as_corners([
            [x0 - 0.14, brk_y - 0.08, 0],
            [x0 + 0.14, brk_y - 0.02, 0],
            [x0 - 0.14, brk_y + 0.04, 0],
            [x0 + 0.14, brk_y + 0.10, 0],
        ])
        brk_mask = Line([x0, brk_y - 0.06, 0], [x0, brk_y + 0.08, 0], color=BG, stroke_width=6.0)
        grid_ys = [soil_y, -0.65, 0.0, 0.65, 1.25]
        grids = VGroup(*[
            Line([x0, gy, 0], [x1, gy, 0], color=GRAY, stroke_width=1.0, stroke_opacity=0.28)
            for gy in grid_ys
        ])
        y_ticks = VGroup(*[
            Line([x0 - 0.09, gy, 0], [x0 + 0.09, gy, 0], color=TEXT, stroke_width=2.2)
            for gy in grid_ys
        ])
        soil_tick_lab = T("4,500\n(soil pool)", size=22, color=TEXT, line_spacing=0.88).next_to([x0 - 0.12, soil_y, 0], LEFT, buff=0.08)
        y_lab = T("Stored nitrogen (kg N/ha)", size=22, color=TEXT).rotate(PI / 2).move_to([-6.18, -0.35, 0])

        # Evenly spaced unnumbered x-ticks from Start to End
        x_tick_xs = np.linspace(start_x, end_x, 5)
        x_ticks = VGroup(*[
            Line([tx, y0 - 0.09, 0], [tx, y0 + 0.09, 0], color=TEXT, stroke_width=2.2)
            for tx in x_tick_xs
        ])
        t_start_lab = T("Start", size=22, color=TEXT).next_to([start_x, y0 - 0.09, 0], DOWN, buff=0.08)
        t_end_lab = T("End", size=22, color=TEXT).next_to([end_x, y0 - 0.09, 0], DOWN, buff=0.08)
        x_lab = T("Years", size=24, color=TEXT, weight=BOLD).move_to([(x0 + x1) / 2, y0 - 0.56, 0])

        plot_base = VGroup(grids, y_axis, x_axis, brk_mask, zigzag, y_ticks, soil_tick_lab, y_lab, x_ticks, t_start_lab, t_end_lab, x_lab)
        for m in plot_base:
            m.layout_ok = True

        self.add(plot_base)

        def make_errorbar(cx, cy, half_h, color=TEXT, seed=11):
            stem = Line([cx, cy - half_h, 0], [cx, cy + half_h, 0], color=color, stroke_width=3.2)
            cap_t = Line([cx - 0.18, cy + half_h, 0], [cx + 0.18, cy + half_h, 0], color=color, stroke_width=3.2)
            cap_b = Line([cx - 0.18, cy - half_h, 0], [cx + 0.18, cy - half_h, 0], color=color, stroke_width=3.2)
            mean_dot = Dot([cx, cy, 0], radius=0.11, color=color, stroke_color=BG, stroke_width=1.6)
            rng_r = np.random.default_rng(seed)
            reps = VGroup(*[
                Circle(radius=0.06, stroke_color=color, stroke_width=1.6, stroke_opacity=0.55, fill_opacity=0).move_to([
                    cx + rng_r.uniform(-0.18, 0.18),
                    cy + rng_r.uniform(-half_h * 0.72, half_h * 0.72),
                    0,
                ])
                for _ in range(5)
            ])
            for m in (stem, cap_t, cap_b, mean_dot, reps):
                m.layout_ok = True
            return VGroup(reps, stem, cap_t, cap_b, mean_dot)

        # Hop to Graduate on first spoken words
        self.at("check the budget")
        badge_hop(self, badge, 3, run_time=0.6)

        # On 'start and end', plot Start data point + error bars + replicate circles
        self.at("start and end")
        start_eb = make_errorbar(start_x, start_mean_y, err_half, color=TEXT, seed=13)
        self.play(FadeIn(start_eb, scale=0.85), run_time=0.75)

        self.at("error bars")
        self.play(start_eb.animate.scale(1.08), rate_func=there_and_back, run_time=0.5)

        # On 'takes years to detect', plot End data point slightly higher
        self.at("takes years to detect")
        end_close_y = calc_end_y - 0.24  # slightly offset, error bar overlaps TEAL band
        end_eb = make_errorbar(end_x, end_close_y, err_half, color=TEXT, seed=29)
        self.play(FadeIn(end_eb, shift=RIGHT * 0.18), run_time=0.85)

        # On 'calculated one', draw dashed TEAL line + shaded TEAL error band
        self.at("calculated one")
        calc_line = DashedLine([start_x, start_mean_y, 0], [end_x, calc_end_y, 0],
                               color=TEAL, stroke_width=3.8, dash_length=0.16)
        calc_band = Polygon(
            [start_x, start_mean_y - band_half, 0],
            [end_x, calc_end_y - band_half, 0],
            [end_x, calc_end_y + band_half, 0],
            [start_x, start_mean_y + band_half, 0],
            fill_color=TEAL, fill_opacity=0.22, stroke_width=0,
        )
        calc_line.layout_ok = calc_band.layout_ok = True
        calc_lab = T("Calculated: +9 kg N/ha/yr", size=22, color=TEAL, weight=BOLD).move_to([-1.10, 1.05, 0])
        band_lab = T("Calculated error", size=22, color=TEAL).move_to([-1.10, -0.78, 0])
        self.play(FadeIn(calc_band), Create(calc_line), FadeIn(calc_lab), FadeIn(band_lab), run_time=0.85)

        # STATE 1 (CLOSES) on 'budget closes'
        self.at("budget closes")
        ov_bot = max(end_close_y - err_half, calc_end_y - band_half)
        ov_top = min(end_close_y + err_half, calc_end_y + band_half)
        ov_glow = Rectangle(width=0.46, height=max(0.18, ov_top - ov_bot),
                            fill_color=TEAL, fill_opacity=0.38,
                            stroke_color=TEAL, stroke_width=2.0).move_to([end_x, (ov_bot + ov_top) / 2, 0])
        ov_glow.layout_ok = True
        stamp_pos = np.array([-0.35, 2.38, 0])
        stamp_close = boxed_label("Within error: closes", TEAL, size=26, pad=0.16).move_to(stamp_pos)
        self.play(FadeIn(ov_glow), FadeIn(stamp_close, scale=0.9), run_time=0.65)

        # STATE 2 (FAILS TO CLOSE) on 'a mismatch'
        self.at("a mismatch")
        end_fail_y = -0.78  # top cap = -0.34, band bottom at end_x = 0.26 -> clear gap!
        gap_top = calc_end_y - band_half
        gap_bot = end_fail_y + err_half
        gap_line = Line([end_x + 0.30, gap_bot, 0], [end_x + 0.30, gap_top, 0], color=RED_OUT, stroke_width=3.8)
        gap_t = Line([end_x + 0.20, gap_top, 0], [end_x + 0.40, gap_top, 0], color=RED_OUT, stroke_width=3.2)
        gap_b = Line([end_x + 0.20, gap_bot, 0], [end_x + 0.40, gap_bot, 0], color=RED_OUT, stroke_width=3.2)
        gap_lab = T("Gap", size=24, color=RED_OUT, weight=BOLD).next_to(gap_line, RIGHT, buff=0.10)
        gap_grp = VGroup(gap_line, gap_t, gap_b, gap_lab)
        stamp_fail = boxed_label("Outside error: fails to close", RED_OUT, size=26, pad=0.16).move_to(stamp_pos)

        # Right-third compact valley inset with 'Missed flux?' & 'Bad measurement?'
        inset_valley = make_valley(center=(4.25, -0.55), scale=0.38, with_boundary=True, with_sun=False, with_cloud=False)
        add_stream_drift(inset_valley, speed=0.3)
        miss_arr = DashedLine(
            inset_valley.anchors[2].get_center() + LEFT * 0.22,
            inset_valley.anchors[3].get_center() + RIGHT * 0.16,
            color=RED_OUT, stroke_width=5.0,
        )
        miss_tip = Triangle(fill_color=RED_OUT, fill_opacity=1, stroke_width=0).scale(0.12).rotate(-PI / 2).move_to(miss_arr.get_end())
        miss_arr.layout_ok = miss_tip.layout_ok = True
        miss_lab = T("Missed flux?", size=24, color=RED_OUT, weight=BOLD).move_to([4.25, -1.65, 0])

        g_c = np.array([4.25, 0.92, 0])
        g_arc = Arc(radius=0.40, start_angle=PI, angle=-PI, arc_center=g_c, color=AMBER, stroke_width=4.5)
        g_q = T("?", size=34, color=AMBER, weight=BOLD).move_to(g_c + DOWN * 0.10)
        g_lab = T("Bad measurement?", size=24, color=AMBER, weight=BOLD).next_to(g_arc, UP, buff=0.14)
        bad_grp = VGroup(g_arc, g_q, g_lab)
        inset_grp = VGroup(inset_valley, miss_arr, miss_tip, miss_lab, bad_grp)

        self.play(
            FadeOut(ov_glow),
            end_eb.animate.shift(DOWN * (end_close_y - end_fail_y)),
            swap(stamp_close, stamp_fail, run_time=0.4),
            Create(gap_grp),
            FadeIn(inset_grp, shift=LEFT * 0.15),
            run_time=0.9,
        )

        # STATE 3 (CANCELING ERRORS) on 'even a match'
        self.at("even a match")
        stamp_agree = boxed_label("Within error: agrees", TEAL, size=26, pad=0.16).move_to(stamp_pos)
        canc_frame = RoundedRectangle(width=3.85, height=3.15, corner_radius=0.16,
                                      stroke_color=GOLD, stroke_width=2.8,
                                      fill_color=BG, fill_opacity=0.94).move_to([4.25, -0.35, 0])
        canc_ttl = T("Canceling errors", size=26, color=GOLD, weight=BOLD).move_to([4.25, 0.85, 0])
        a_up = Arrow([3.65, -0.75, 0], [3.65, 0.25, 0], color=BLUE_IN, stroke_width=6.0, buff=0.02)
        a_dn = Arrow([4.85, 0.25, 0], [4.85, -0.75, 0], color=RED_OUT, stroke_width=6.0, buff=0.02)
        p_sym = M("+", size=32, color=BLUE_IN).next_to(a_up, DOWN, buff=0.12)
        m_sym = M("−", size=32, color=RED_OUT).next_to(a_dn, DOWN, buff=0.12)
        zero_sym = M("= 0", size=36, color=TEXT).move_to([4.25, -1.45, 0])
        canc_card = VGroup(canc_frame, canc_ttl, a_up, a_dn, p_sym, m_sym, zero_sym)

        self.play(
            FadeOut(gap_grp),
            FadeOut(inset_grp),
            end_eb.animate.shift(UP * (end_close_y - end_fail_y)),
            swap(stamp_fail, stamp_agree, run_time=0.4),
            FadeIn(canc_card, shift=LEFT * 0.15),
            run_time=0.9,
        )
        self.finish()


# ------------------------------------------------------------------ S15 Close
class S15Close(SpokenScene):
    def construct(self):
        rungs = [
            dict(level="Grade 7"),
            dict(level="High school"),
            dict(level="College"),
            dict(level="Graduate"),
        ]
        lad = HopLadder(rungs, here=3, x=-5.95, y_bottom=-2.45, spacing=1.48, text_w=5.15,
                        hex_h=0.68, level_size=22, title_size=22)

        # Right two thirds: opening schematic valley with dashed VIOLET boundary, BLUE inputs (14 kg), RED outputs (3 kg, 2 kg)
        valley = make_valley(center=(3.45, -0.45), scale=0.62, with_boundary=True, with_sun=False, with_cloud=True)
        add_stream_drift(valley, speed=0.45)

        rain_arrow = Arrow(np.array([2.95, 1.05, 0]), np.array([2.95, 0.25, 0]),
                           color=BLUE_IN, stroke_width=5.0, buff=0.02)
        fix_arrow = Arrow(np.array([3.95, 1.05, 0]), np.array([3.95, -0.35, 0]),
                          color=BLUE_IN, stroke_width=5.0, buff=0.02)
        pocket = RoundedRectangle(width=0.58, height=0.26, corner_radius=0.12,
                                  fill_color="#1E4B4F", fill_opacity=0.92,
                                  stroke_color=TEAL, stroke_width=2.2).move_to([3.95, -0.45, 0])
        pocket.layout_ok = True
        in_lab = T("14 kg", size=24, color=BLUE_IN, weight=BOLD).move_to([3.45, 1.78, 0])

        st_arrow = Arrow(
            valley.anchors[2].get_center() + LEFT * 0.35,
            valley.anchors[3].get_center() + RIGHT * 0.22,
            color=RED_OUT, stroke_width=5.0, buff=0.02,
        )
        st_lab = T("3 kg", size=22, color=RED_OUT, weight=BOLD).next_to(st_arrow, UP, buff=0.14).shift(RIGHT * 0.02)
        gas_arrow = Arrow(np.array([4.65, -0.92, 0]), np.array([4.65, 1.05, 0]),
                          color=RED_OUT, stroke_width=5.0, buff=0.02)
        gas_lab = T("2 kg", size=22, color=RED_OUT, weight=BOLD).next_to(gas_arrow, UP, buff=0.12)

        for m in (rain_arrow, fix_arrow, st_arrow, gas_arrow):
            m.layout_ok = True

        self.add(lad, valley, pocket, rain_arrow, fix_arrow, in_lab, st_arrow, st_lab, gas_arrow, gas_lab, scope_tag("schematic"))

        # Glowing TEAL summary pill reading '+9 kg N/ha/yr' cleanly below the valley (leaving trees & arrows clear)
        self.at("gained 9")
        pill = RoundedRectangle(width=3.15, height=0.74, corner_radius=0.20,
                                fill_color=BG, fill_opacity=1.0,
                                stroke_color=TEAL, stroke_width=3.5).move_to([3.45, -2.35, 0])
        pill.set_z_index(5)
        pill_txt = T("+9 kg N/ha/yr", size=30, color=TEAL, weight=BOLD).move_to(pill.get_center())
        pill_txt.set_z_index(6)
        pill_txt.layout_ok = True
        pill_grp = VGroup(pill, pill_txt)
        self.play(FadeIn(pill_grp, scale=0.85), run_time=0.6)

        self.at("track")
        self.play(
            FadeIn(lad.fill(0, "Keep accounts for nature")),
            Indicate(valley.boundary, color=VIOLET, scale_factor=1.03),
            run_time=0.55,
        )

        self.at("crosses")
        self.play(FadeIn(lad.fill(1, "Measure stores and transfers")), run_time=0.45)

        self.at("ecosystem's")
        self.play(FadeIn(lad.fill(2, "Inputs minus outputs gives change")), run_time=0.45)

        self.at("and")
        self.play(FadeIn(lad.fill(3, "Check the calculated change")), run_time=0.45)

        self.at("gains or loses")
        self.play(pill_grp.animate.scale(1.12), rate_func=there_and_back, run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S16 End
class S16End(EndCard):
    LINE = "Track what crosses an ecosystem's boundary,\nand you learn what it gains or loses."
