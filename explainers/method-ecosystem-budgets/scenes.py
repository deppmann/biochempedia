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
        valley = make_valley(center=(0.0, -0.55), scale=1.18, with_boundary=False, with_sun=True, with_cloud=True)
        add_stream_drift(valley, speed=0.55)
        self.add(valley)
        self.add(scope_tag("schematic"))

        # AMBER sunlight pulses descending to canopy
        sun_p = valley.anchors[5].get_center()
        can_pts = [t.get_top() + DOWN * 0.12 for t in valley.trees[:4]]
        sun_pulses = VGroup()
        for cp in can_pts:
            ln = Arrow(sun_p, cp, color=AMBER, buff=0.12, stroke_width=4, max_tip_length_to_length_ratio=0.12)
            ln.layout_ok = True
            sun_pulses.add(ln)

        # TEAL nitrogen rain dots falling into soil
        rng = np.random.default_rng(7)
        rain_dots = VGroup()
        cloud_c = valley.cloud.get_bottom()
        for _ in range(10):
            dx = rng.uniform(-0.75, 0.75)
            d = Dot(cloud_c + np.array([dx, rng.uniform(-0.05, 0.1), 0]), radius=0.075, color=TEAL)
            d.layout_ok = True
            rain_dots.add(d)

        # Short legend tags (distinct concept colours)
        sun_tag = T("energy", size=28, color=AMBER, weight=BOLD).next_to(valley.sun, RIGHT, buff=0.22)
        n_tag = T("nitrogen", size=28, color=TEAL, weight=BOLD).next_to(valley.cloud, RIGHT, buff=0.25)

        self.play(
            LaggedStart(*[Create(a) for a in sun_pulses], lag_ratio=0.15),
            FadeIn(sun_tag),
            run_time=1.3,
        )
        self.play(
            FadeIn(n_tag),
            LaggedStart(*[
                d.animate.shift(DOWN * 1.9 + LEFT * 0.1) for d in rain_dots
            ], lag_ratio=0.10),
            run_time=1.6,
        )

        # On 'where they go', follow moving rainwater downslope toward stream and hold '?'
        self.at("where they go")
        soil_start = valley.anchors[8].get_center()
        stream_end = valley.anchors[3].get_center()
        path_pts = [soil_start, valley.anchors[1].get_center(), valley.anchors[2].get_center(), stream_end]
        flow_path = VMobject().set_points_smoothly(path_pts)
        flow_dots = VGroup(*[Dot(soil_start, radius=0.09, color=TEAL) for _ in range(4)])
        q_mark = T("?", size=72, color=GOLD, weight=BOLD).move_to([0.2, 0.75, 0])
        q_bg = Circle(radius=0.55, fill_color=BG, fill_opacity=0.82, stroke_color=GOLD, stroke_width=3.5).move_to(q_mark)
        q_grp = VGroup(q_bg, q_mark)

        self.play(
            FadeOut(sun_pulses),
            LaggedStart(*[MoveAlongPath(d, flow_path) for d in flow_dots], lag_ratio=0.22),
            FadeIn(q_grp, scale=0.8),
            run_time=1.5,
        )

        # On 'gains or loses', pulse the whole valley once
        self.at("gains or loses")
        self.play(
            valley.trees.animate.scale(1.04),
            valley.soil.animate.set_stroke(color=GOLD, width=4.0),
            q_grp.animate.scale(1.12),
            rate_func=there_and_back,
            run_time=0.9,
        )
        self.finish()


# ------------------------------------------------------------------ S01 Title
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Ecosystem Mass and Energy Budgets"


# ------------------------------------------------------------------ S02 Grade 7 Accounts
class S02G7Accounts(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        valley = make_valley(center=(-2.15, -0.45), scale=0.82, with_boundary=False, with_sun=True, with_cloud=True)
        add_stream_drift(valley, speed=0.4)
        self.add(badge, valley, scope_tag("schematic"))

        # Bank-account ledger on the right third (widened Stored column so labels never touch dividers)
        def make_ledger_box(title_text, title_color):
            frame = RoundedRectangle(width=4.75, height=3.85, corner_radius=0.16,
                                     stroke_color=title_color, stroke_width=3.0,
                                     fill_color=BG, fill_opacity=0.92).move_to([4.15, -0.25, 0])
            head = T(title_text, size=30, color=title_color, weight=BOLD).move_to([4.15, 1.28, 0])
            rule = Line([1.98, 0.96, 0], [6.32, 0.96, 0], color=GRAY, stroke_width=2.0)
            c_in = T("In", size=28, color=BLUE_IN, weight=BOLD).move_to([2.58, 0.55, 0])
            c_out = T("Out", size=28, color=RED_OUT, weight=BOLD).move_to([3.88, 0.55, 0])
            c_st = T("Stored", size=28, color=TEXT, weight=BOLD).move_to([5.46, 0.55, 0])
            div1 = Line([3.20, 0.85, 0], [3.20, -1.90, 0], color=GRAY, stroke_width=1.5)
            div2 = Line([4.56, 0.85, 0], [4.56, -1.90, 0], color=GRAY, stroke_width=1.5)
            g = VGroup(frame, head, rule, c_in, c_out, c_st, div1, div2)
            g.head = head
            g.frame = frame
            return g

        bank = make_ledger_box("Bank account", GOLD)
        self.play(FadeIn(bank, shift=LEFT * 0.2), run_time=0.8)

        # Generic credit / debit / stored marks
        self.at("what comes in")
        credit = M("+", size=44, color=BLUE_IN).move_to([2.58, 1.85, 0])
        self.play(credit.animate.move_to([2.58, -0.35, 0]), run_time=0.7)

        self.at("what goes out")
        debit = M("−", size=44, color=RED_OUT).move_to([3.88, 1.85, 0])
        self.play(debit.animate.move_to([3.88, -0.35, 0]), run_time=0.7)

        self.at("what stays")
        bal_box = RoundedRectangle(width=0.78, height=0.85, corner_radius=0.08,
                                   fill_color=TEXT, fill_opacity=0.22, stroke_color=TEXT, stroke_width=2.5).move_to([5.46, -0.45, 0])
        self.play(FadeIn(bal_box, shift=UP * 0.15), run_time=0.6)

        # On 'mass budget', switch ledger to Mass + TEAL nitrogen dots
        self.at("mass budget")
        mass_box = make_ledger_box("Mass (nitrogen)", TEAL)
        n_in = Dot([2.58, -0.35, 0], radius=0.14, color=TEAL)
        n_out = Dot([3.88, -0.35, 0], radius=0.14, color=TEAL)
        n_st = VGroup(
            Dot([5.26, -0.25, 0], radius=0.12, color=TEAL),
            Dot([5.66, -0.25, 0], radius=0.12, color=TEAL),
            Dot([5.46, -0.68, 0], radius=0.12, color=TEAL),
        )
        self.play(
            FadeOut(VGroup(bank, credit, debit, bal_box)),
            FadeIn(mass_box),
            run_time=0.65,
        )
        # TEAL nitrogen entering in rain, leaving in stream, staying in soil & wood
        rain_d = Dot(valley.cloud.get_bottom() + DOWN * 0.05, radius=0.10, color=TEAL)
        stream_d = Dot(valley.anchors[2].get_center() + LEFT * 0.5, radius=0.10, color=TEAL)
        wood_d = VGroup(
            Dot(valley.trees[1].get_center() + UP * 0.08, radius=0.09, color=TEAL),
            Dot(valley.anchors[1].get_center() + LEFT * 0.2, radius=0.09, color=TEAL),
        )
        rain_d.layout_ok = stream_d.layout_ok = True
        for m in wood_d:
            m.layout_ok = True
        mass_overlay = VGroup(rain_d, stream_d, wood_d, n_in, n_out, n_st)

        self.play(
            rain_d.animate.move_to(valley.anchors[1].get_center()),
            stream_d.animate.move_to(valley.anchors[3].get_center()),
            FadeIn(wood_d),
            FadeIn(n_in), FadeIn(n_out), FadeIn(n_st),
            run_time=1.35,
        )
        rain_path = Line(valley.cloud.get_bottom() + DOWN * 0.05, valley.anchors[1].get_center())
        rain_runner = make_loop_dot(rain_path, color=TEAL, radius=0.085, period=1.8)
        self.add(rain_runner)

        # On 'energy budget', completely fade Mass ledger & TEAL overlay, then reveal separate Energy ledger
        self.at("energy budget")
        self.remove(rain_runner)
        self.play(FadeOut(VGroup(mass_box, mass_overlay)), run_time=0.55)

        en_box = make_ledger_box("Energy (sunlight)", AMBER)
        sun_mark = Circle(radius=0.16, fill_color=AMBER, fill_opacity=0.95, stroke_color=AMBER).move_to([2.58, -0.35, 0])
        st_en = VGroup(
            Square(side_length=0.28, fill_color=AMBER, fill_opacity=0.88, stroke_color=AMBER).move_to([5.46, -0.25, 0]),
            T("Stored\nenergy", size=22, color=AMBER, line_spacing=0.85).move_to([5.46, -1.05, 0]),
        )
        sun_ray = Arrow(valley.anchors[5].get_center(), valley.trees[1].get_top() + DOWN * 0.08,
                        color=AMBER, stroke_width=4.5, buff=0.1, max_tip_length_to_length_ratio=0.14)
        plant_glow = Dot(valley.trees[1].get_center() + UP * 0.1, radius=0.14, color=AMBER)
        sun_ray.layout_ok = plant_glow.layout_ok = True

        self.play(FadeIn(en_box), run_time=0.45)
        self.play(
            Create(sun_ray),
            FadeIn(plant_glow, scale=0.6),
            FadeIn(sun_mark),
            FadeIn(st_en),
            run_time=1.4,
        )
        sun_runner = make_loop_dot(sun_ray, color=AMBER, radius=0.09, period=1.5)
        self.add(sun_runner)
        self.finish()


# ------------------------------------------------------------------ S03 High school Scope
class S03HsScope(SpokenScene):
    def construct(self):
        badge = level_badge(0)  # starts at Grade 7 so hop to High school is visible
        valley = make_valley(center=(0.45, -0.55), scale=1.08, with_boundary=False, with_sun=False, with_cloud=True)
        add_stream_drift(valley, speed=0.45)
        self.add(badge, valley, scope_tag("schematic"))

        # Hex hops to High school on "first outline the" + trace VIOLET boundary
        self.at("first outline the")
        badge_hop(self, badge, 1, run_time=0.6)
        self.play(Create(valley.boundary), run_time=1.15)

        self.at("boundary")
        b_label = T("boundary", size=28, color=VIOLET, weight=BOLD).move_to([3.05, 1.82, 0])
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
        hdr = VGroup(cal_icon, hdr_txt).arrange(RIGHT, buff=0.25).move_to([0.9, 2.75, 0])
        self.play(FadeIn(hdr, shift=DOWN * 0.15), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S04 High school Measure
class S04HsMeasure(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        valley = make_valley(center=(-1.35, -0.55), scale=0.88, with_boundary=True, with_sun=False, with_cloud=True)
        add_stream_drift(valley, speed=0.4)
        self.add(badge, valley, scope_tag("schematic"))

        # Stationary TEAL dots in tree wood and soil
        pool_dots = VGroup(
            Dot(valley.trees[1].get_center() + UP * 0.12, radius=0.085, color=TEAL),
            Dot(valley.trees[2].get_center() + UP * 0.05, radius=0.085, color=TEAL),
            Dot(valley.anchors[8].get_center() + RIGHT * 0.15, radius=0.085, color=TEAL),
            Dot(valley.anchors[1].get_center() + LEFT * 0.25, radius=0.085, color=TEAL),
        )
        for d in pool_dots:
            d.layout_ok = True
        self.play(FadeIn(pool_dots), run_time=0.5)

        self.at("are pools")
        pool_brace = Brace(pool_dots, LEFT, color=TEAL)
        pool_lab = T("pools", size=28, color=TEAL, weight=BOLD).next_to(pool_brace, LEFT, buff=0.14)
        self.play(GrowFromCenter(pool_brace), FadeIn(pool_lab), run_time=0.6)

        self.at("flux")
        self.play(FadeOut(VGroup(pool_brace, pool_lab)), run_time=0.3)
        flux_dots = VGroup(*[Dot(valley.anchors[2].get_center() + LEFT * 1.2, radius=0.085, color=TEAL) for _ in range(4)])
        for d in flux_dots:
            d.layout_ok = True
        flux_lab = T("Transfer rate", size=26, color=RED_OUT, weight=BOLD).next_to(valley.anchors[2].get_center(), UP, buff=0.38)
        self.play(
            FadeIn(flux_lab),
            LaggedStart(*[d.animate.move_to(valley.anchors[3].get_center()) for d in flux_dots], lag_ratio=0.25),
            run_time=1.3,
        )
        self.play(FadeOut(VGroup(flux_dots, flux_lab)), run_time=0.3)

        # Sampling inset helper (vial + distinct rain/stream-flow gauge)
        def make_inset(title_str, n_dots, vol_frac, gauge_color, kind="rain", y_center=0.45):
            panel = RoundedRectangle(width=3.85, height=3.05, corner_radius=0.16,
                                     stroke_color=TEAL, stroke_width=2.5, fill_color=BG, fill_opacity=0.92).move_to([4.55, y_center, 0])
            ttl = T(title_str, size=26, color=TEXT, weight=BOLD).move_to([4.55, y_center + 1.15, 0])
            # Sample vial
            vial = RoundedRectangle(width=0.92, height=1.35, corner_radius=0.12,
                                    stroke_color=TEXT, stroke_width=2.4, fill_color=STREAM_FILL, fill_opacity=0.35).move_to([3.65, y_center - 0.14, 0])
            v_lab = T("N / L", size=22, color=TEAL).next_to(vial, DOWN, buff=0.14)
            rng_local = np.random.default_rng(17 + n_dots)
            vdots = VGroup(*[
                Dot([3.65 + rng_local.uniform(-0.28, 0.28), y_center - 0.14 + rng_local.uniform(-0.48, 0.42), 0],
                    radius=0.065, color=TEAL)
                for _ in range(n_dots)
            ])
            # Distinct gauge: funnel-top rain gauge vs. stream-flow weir/channel gauge
            gx, gy = 5.38, y_center - 0.14
            if kind == "rain":
                # Graduated cylinder with funnel top and tick marks
                g_outline = Rectangle(width=0.56, height=1.18, stroke_color=TEXT, stroke_width=2.3, fill_opacity=0).move_to([gx, gy - 0.08, 0])
                funnel = Polygon(
                    [gx - 0.48, gy + 0.72, 0], [gx + 0.48, gy + 0.72, 0],
                    [gx + 0.28, gy + 0.51, 0], [gx - 0.28, gy + 0.51, 0],
                    stroke_color=TEXT, stroke_width=2.2, fill_color=BLUE_IN, fill_opacity=0.15,
                )
                ticks = VGroup(*[
                    Line([gx - 0.28, gy - 0.67 + 0.24 * k, 0], [gx - 0.14, gy - 0.67 + 0.24 * k, 0],
                         color=TEXT, stroke_width=1.6)
                    for k in range(1, 5)
                ])
                fh = 1.14 * vol_frac
                g_fill = Rectangle(width=0.52, height=fh, fill_color=gauge_color, fill_opacity=0.85, stroke_width=0)
                g_fill.move_to([gx, gy - 0.67 + fh / 2 + 0.02, 0])
                g_deco = VGroup(funnel, ticks)
                g_lab = T("rain gauge", size=22, color=gauge_color).next_to(g_outline, DOWN, buff=0.14)
            else:
                # Stream-flow channel/weir cross-section with flow dashes and staff ticks
                g_outline = Polygon(
                    [gx - 0.68, gy + 0.54, 0], [gx - 0.50, gy - 0.66, 0],
                    [gx + 0.50, gy - 0.66, 0], [gx + 0.68, gy + 0.54, 0],
                    stroke_color=TEXT, stroke_width=2.3, fill_opacity=0,
                )
                fh = 1.12 * vol_frac
                bot_w = 0.96
                top_w = bot_w + 0.32 * vol_frac
                y_bot = gy - 0.64
                y_top = y_bot + fh
                g_fill = Polygon(
                    [gx - bot_w / 2, y_bot, 0], [gx + bot_w / 2, y_bot, 0],
                    [gx + top_w / 2, y_top, 0], [gx - top_w / 2, y_top, 0],
                    fill_color=gauge_color, fill_opacity=0.82, stroke_width=0,
                )
                ticks = VGroup(*[
                    Line([gx - 0.06, y_bot + 0.24 * k, 0], [gx + 0.06, y_bot + 0.24 * k, 0],
                         color=TEXT, stroke_width=1.8)
                    for k in range(1, 5)
                ])
                flow_arrows = VGroup(*[
                    Line([gx - 0.28, y_bot + fh * f, 0], [gx + 0.28, y_bot + fh * f, 0],
                         color=TEXT, stroke_width=1.6, stroke_opacity=0.55)
                    for f in (0.35, 0.7)
                ])
                g_deco = VGroup(ticks, flow_arrows)
                g_lab = T("stream flow", size=22, color=gauge_color).next_to(g_outline, DOWN, buff=0.14)
            g_outline.layout_ok = True
            g_fill.layout_ok = True
            g_deco.layout_ok = True
            g = VGroup(panel, ttl, vial, vdots, v_lab, g_fill, g_outline, g_deco, g_lab)
            g.vfill = g_fill
            g.vdots = vdots
            g.vial = vial
            g.g_deco = g_deco
            g.gx = gx
            g.gy = gy
            return g

        def make_dots_in_vial(n_dots, seed_val, y_center=0.45):
            rng_local = np.random.default_rng(seed_val)
            return VGroup(*[
                Dot([3.65 + rng_local.uniform(-0.28, 0.28), y_center - 0.14 + rng_local.uniform(-0.48, 0.42), 0],
                    radius=0.065, color=TEAL)
                for _ in range(n_dots)
            ])

        def make_stream_fill(vol_frac, gauge_color, gx=5.38, gy=0.31):
            fh = 1.12 * vol_frac
            bot_w = 0.96
            top_w = bot_w + 0.32 * vol_frac
            y_bot = gy - 0.64
            y_top = y_bot + fh
            f = Polygon(
                [gx - bot_w / 2, y_bot, 0], [gx + bot_w / 2, y_bot, 0],
                [gx + top_w / 2, y_top, 0], [gx - top_w / 2, y_top, 0],
                fill_color=gauge_color, fill_opacity=0.82, stroke_width=0,
            )
            f.layout_ok = True
            return f

        self.at("for rain")
        rain_inset = make_inset("Rain sample", 5, 0.55, BLUE_IN, kind="rain", y_center=0.45)
        self.play(FadeIn(rain_inset, shift=LEFT * 0.15), run_time=0.55)

        # Keep Rain sample visible through "nitrogen per liter" (~3 s total) before switching to Stream
        self.at("measure")
        self.play(rain_inset.vdots.animate.scale(1.18), rate_func=there_and_back, run_time=0.5)

        self.at("and water")
        stream_inset = make_inset("Stream sample", 8, 0.72, STREAM_HIGHLIGHT, kind="stream", y_center=0.45)
        self.play(FadeOut(rain_inset), run_time=0.24)
        self.play(FadeIn(stream_inset), run_time=0.32)

        # Actively vary BOTH dot count (N/L) and stream-flow water volume on "Both vary"
        self.at("both vary")
        cur_dots = stream_inset.vdots
        cur_fill = stream_inset.vfill
        mult_txt = T("Nitrogen per liter × Water volume", size=26, color=TEAL, weight=BOLD).move_to([0.2, 2.75, 0])
        dots_b = make_dots_in_vial(3, 101, y_center=0.45)
        fill_b = make_stream_fill(0.32, STREAM_HIGHLIGHT, gx=stream_inset.gx, gy=stream_inset.gy)
        self.play(Transform(cur_dots, dots_b), Transform(cur_fill, fill_b), run_time=0.55)

        dots_c = make_dots_in_vial(11, 202, y_center=0.45)
        fill_c = make_stream_fill(0.90, STREAM_HIGHLIGHT, gx=stream_inset.gx, gy=stream_inset.gy)
        self.play(Transform(cur_dots, dots_c), Transform(cur_fill, fill_c), FadeIn(mult_txt, shift=DOWN * 0.1), run_time=0.65)

        dots_d = make_dots_in_vial(6, 303, y_center=0.45)
        fill_d = make_stream_fill(0.54, STREAM_HIGHLIGHT, gx=stream_inset.gx, gy=stream_inset.gy)
        self.play(Transform(cur_dots, dots_d), Transform(cur_fill, fill_d), run_time=0.55)

        # On 'add up the year', 4 sampling periods with fixed seeded variation stacked into one bar
        self.at("add up the year")
        self.play(FadeOut(stream_inset), run_time=0.28)
        rng_p = np.random.default_rng(42)
        conc = rng_p.uniform(0.45, 1.0, 4)
        vol = rng_p.uniform(0.45, 1.0, 4)
        prods = conc * vol
        prods = prods / prods.sum() * 2.55

        stack_frame = RoundedRectangle(width=3.85, height=3.65, corner_radius=0.16,
                                       stroke_color=TEAL, stroke_width=2.5, fill_color=BG, fill_opacity=0.92).move_to([4.55, 0.05, 0])
        stack_ttl = T("Yearly total", size=26, color=TEAL, weight=BOLD).move_to([4.55, 1.52, 0])
        self.play(FadeIn(VGroup(stack_frame, stack_ttl)), run_time=0.28)

        bar_y = -1.52
        segs = VGroup()
        for i, h in enumerate(prods):
            seg = Rectangle(width=1.45, height=h - 0.04, fill_color=TEAL, fill_opacity=0.45 + 0.13 * i,
                            stroke_color=TEAL, stroke_width=2.0)
            seg.move_to([4.55, bar_y + (h - 0.04) / 2, 0])
            bar_y += h
            p_lbl = M(f"P{i+1}", size=22, color=TEXT).next_to(seg, RIGHT, buff=0.16)
            segs.add(VGroup(seg, p_lbl))
            self.play(FadeIn(VGroup(seg, p_lbl), shift=DOWN * 0.15), run_time=0.22)
        self.finish()


# ------------------------------------------------------------------ S05 High school Energy
class S05HsEnergy(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        valley = make_valley(center=(0.0, -0.55), scale=1.02, with_boundary=True, with_sun=False, with_cloud=False)
        valley.set_opacity(0.45)
        self.add(badge, valley, scope_tag("schematic"))

        # Stage 1: Plants -> Other organisms (feeding) and Dead material (falling leaves, death)
        b_plants = boxed_label("Plants", AMBER, size=26, box=(2.0, 0.72)).move_to([-2.4, 0.55, 0])
        b_other = boxed_label("Other organisms", AMBER, size=25, box=(2.75, 0.72)).move_to([1.6, 1.05, 0])
        b_dead = boxed_label("Dead material", "#B5BDCC", size=25, box=(2.5, 0.72)).move_to([1.55, -0.75, 0])
        b_dec = boxed_label("Decomposers", AMBER, size=24, box=(2.45, 0.72)).move_to([4.45, -1.75, 0])

        self.play(FadeIn(b_plants), run_time=0.45)

        self.at("other organisms")
        a_feed = Arrow(b_plants.get_right(), b_other.get_left(), color=GRAY, stroke_width=4.5, buff=0.1)
        l_feed = T("feeding", size=24, color=TEXT).next_to(a_feed, UP, buff=0.12)
        e_dot1 = Dot(b_plants.get_right(), radius=0.10, color=AMBER)
        self.play(Create(a_feed), FadeIn(l_feed), FadeIn(b_other), run_time=0.55)
        self.play(MoveAlongPath(e_dot1, a_feed), run_time=0.65)
        self.remove(e_dot1)

        self.at("dead material")
        a_death = Arrow(b_plants.get_right() + DOWN * 0.15, b_dead.get_left(), color=GRAY, stroke_width=4.5, buff=0.1)
        l_death = T("falling leaves, death", size=22, color=TEXT).move_to([-1.65, -1.15, 0])
        e_dot2 = Dot(b_plants.get_right(), radius=0.10, color=AMBER)
        self.play(Create(a_death), FadeIn(l_death), FadeIn(b_dead), run_time=0.55)
        self.play(MoveAlongPath(e_dot2, a_death), run_time=0.65)
        self.remove(e_dot2)

        # Stage 2: Decomposers + heat leaving every living box (NOT dead material)
        self.at("decomposers")
        a_dec = Arrow(b_dead.get_right(), b_dec.get_left() + UP * 0.15, color=GRAY, stroke_width=4.5, buff=0.1)
        e_dot3 = Dot(b_dead.get_right(), radius=0.10, color=AMBER)
        self.play(Create(a_dec), FadeIn(b_dec), run_time=0.55)
        self.play(MoveAlongPath(e_dot3, a_dec), run_time=0.6)
        self.remove(e_dot3)

        self.at("releases heat")
        h1 = make_wavy_heat(b_plants.get_top() + UP * 0.08, b_plants.get_top() + UP * 1.15, color=AMBER)
        h2 = make_wavy_heat(b_other.get_top() + UP * 0.08, b_other.get_top() + UP * 1.05, color=AMBER)
        h3 = make_wavy_heat(b_dec.get_top() + UP * 0.08, b_dec.get_top() + UP * 1.15 + RIGHT * 0.5, color=AMBER)
        r1 = Arrow(b_plants.get_top() + UP * 1.15, b_plants.get_top() + UP * 1.75, color=RED_OUT, stroke_width=4, buff=0.04)
        r2 = Arrow(b_other.get_top() + UP * 1.05, b_other.get_top() + UP * 1.65, color=RED_OUT, stroke_width=4, buff=0.04)
        r3 = Arrow(b_dec.get_top() + UP * 1.15 + RIGHT * 0.5, b_dec.get_top() + UP * 1.75 + RIGHT * 0.8, color=RED_OUT, stroke_width=4, buff=0.04)
        heat_lbl = T("heat", size=26, color=AMBER, weight=BOLD).move_to([3.05, 2.75, 0])
        heat_grp = VGroup(h1, h2, h3, r1, r2, r3, heat_lbl)
        self.play(Create(h1), Create(h2), Create(h3), FadeIn(heat_lbl), run_time=0.75)
        self.play(Create(r1), Create(r2), Create(r3), run_time=0.55)

        # Stage 3: fade energy overlay, reveal TEAL nitrogen cycle inside boundary + one last heat pulse
        self.at("matter can cycle")
        en_overlay = VGroup(b_plants, b_other, b_dead, b_dec, a_feed, l_feed, a_death, l_death, a_dec, heat_grp)
        self.play(FadeOut(en_overlay), valley.animate.set_opacity(1.0), run_time=0.55)

        # Clean convex oval loop inside the boundary (soil -> roots/trees -> ground/litter -> soil)
        n_loop = Ellipse(width=3.05, height=1.32, stroke_color=GRAY, stroke_width=4.5, fill_opacity=0)
        n_loop.rotate(-0.18).move_to([-0.55, -0.32, 0])
        n_loop.layout_ok = True
        # Two directional GRAY arrowheads along the clockwise loop
        top_pt = n_loop.point_from_proportion(0.25)
        bot_pt = n_loop.point_from_proportion(0.75)
        tip_top = Triangle(fill_color=GRAY, fill_opacity=1.0, stroke_width=0).scale(0.14).rotate(-PI / 2 - 0.18).move_to(top_pt)
        tip_bot = Triangle(fill_color=GRAY, fill_opacity=1.0, stroke_width=0).scale(0.14).rotate(PI / 2 - 0.18).move_to(bot_pt)
        tip_top.layout_ok = True
        tip_bot.layout_ok = True
        # Reverse loop parameterization for clockwise dot motion (soil left -> up into trees -> right -> soil)
        n_loop_cw = n_loop.copy().reverse_points()
        n_loop_cw.layout_ok = True
        n_dot = make_loop_dot(n_loop_cw, color=TEAL, radius=0.115, period=2.2)
        cyc_lab = T("matter cycles", size=28, color=TEAL, weight=BOLD).move_to([-0.55, 2.55, 0])

        # Heat wave starts INSIDE the violet boundary (top flat edge is y ~ 1.47, x from -4.64 to 1.58)
        # and exits across the boundary on a RED outgoing arrow
        last_heat = make_wavy_heat([0.65, 0.52, 0], [0.95, 1.47, 0], color=AMBER)
        last_heat.layout_ok = True
        last_out = Arrow([0.95, 1.47, 0], [1.30, 2.28, 0], color=RED_OUT, stroke_width=5.0, buff=0.02)
        last_out.layout_ok = True
        last_lab = T("energy leaves", size=26, color=AMBER, weight=BOLD).next_to(last_out, RIGHT, buff=0.18)

        self.play(Create(n_loop_cw), FadeIn(VGroup(tip_top, tip_bot)), FadeIn(cyc_lab), run_time=0.5)
        self.add(n_dot)
        self.play(Create(last_heat), run_time=0.65)
        self.play(Create(last_out), FadeIn(last_lab), run_time=0.75)
        self.finish()


# ------------------------------------------------------------------ S06 High school Uses
class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        valley = make_valley(center=(0.0, -0.55), scale=0.82, with_boundary=True, with_sun=False, with_cloud=False)
        valley.set_opacity(0.35)
        self.add(badge, valley, scope_tag("schematic"))

        def use_card(icon, title, x):
            frame = RoundedRectangle(width=3.5, height=2.55, corner_radius=0.16,
                                     stroke_color=TEAL, stroke_width=2.5, fill_color=BG, fill_opacity=0.92).move_to([x, -0.15, 0])
            icon.move_to([x, 0.25, 0])
            lab = T(title, size=26, color=TEXT, weight=BOLD).move_to([x, -0.95, 0])
            return VGroup(frame, icon, lab)

        # 1. Forester: wood sample + carbon tally
        wood = RoundedRectangle(width=0.95, height=0.65, corner_radius=0.06, fill_color=TRUNK_COLOR,
                                fill_opacity=1.0, stroke_color=TEXT, stroke_width=2.0)
        tally = VGroup(*[Line([0, 0, 0], [0, 0.42, 0], color=TEAL, stroke_width=3.0) for _ in range(3)]).arrange(RIGHT, buff=0.12)
        forester_icon = VGroup(wood, tally).arrange(RIGHT, buff=0.25)
        c1 = use_card(forester_icon, "Forester", -4.05)

        # 2. Fisheries scientist: feeding-group boxes + production arrows
        b1 = RoundedRectangle(width=0.72, height=0.42, corner_radius=0.06, stroke_color=AMBER, stroke_width=2.2, fill_color=AMBER, fill_opacity=0.2)
        b2 = RoundedRectangle(width=0.72, height=0.42, corner_radius=0.06, stroke_color=AMBER, stroke_width=2.2, fill_color=AMBER, fill_opacity=0.2)
        b3 = RoundedRectangle(width=0.72, height=0.42, corner_radius=0.06, stroke_color=AMBER, stroke_width=2.2, fill_color=AMBER, fill_opacity=0.2)
        b1.move_to([-0.8, 0, 0])
        b2.move_to([0.2, 0.35, 0])
        b3.move_to([0.2, -0.35, 0])
        fish_icon = VGroup(
            b1, b2, b3,
            Arrow(b1.get_right(), b2.get_left(), color=GRAY, stroke_width=3, buff=0.05),
            Arrow(b1.get_right(), b3.get_left(), color=GRAY, stroke_width=3, buff=0.05),
        )
        c2 = use_card(fish_icon, "Fisheries scientist", 0.0)

        # 3. Water manager: stream-water sample vial + nutrient tally
        vial = RoundedRectangle(width=0.68, height=0.95, corner_radius=0.10, fill_color=STREAM_FILL,
                                fill_opacity=0.55, stroke_color=TEXT, stroke_width=2.2)
        nt = VGroup(
            Dot(color=TEAL, radius=0.07),
            Dot(color=TEAL, radius=0.07),
            Dot(color=TEAL, radius=0.07),
        ).arrange(DOWN, buff=0.12)
        water_icon = VGroup(vial, nt).arrange(RIGHT, buff=0.28)
        c3 = use_card(water_icon, "Water manager", 4.05)

        self.at("foresters")
        self.play(FadeIn(c1, scale=0.85), run_time=0.5)

        self.at("fisheries scientists")
        self.play(FadeIn(c2, scale=0.85), run_time=0.5)

        self.at("water managers")
        self.play(FadeIn(c3, scale=0.85), run_time=0.5)

        self.wait(0.8)
        self.play(
            FadeOut(VGroup(c1, c2, c3)),
            valley.animate.set_opacity(1.0).scale(1.18),
            run_time=0.85,
        )
        self.finish()


# ------------------------------------------------------------------ Shared invented budget builder (S07-S11)
def build_budget_valley():
    valley = make_valley(center=(0.0, -0.78), scale=0.96, with_boundary=True, with_sun=False, with_cloud=True)
    header = T(HEADER_INV, size=24, color=GREY).move_to([1.5, 3.05, 0])
    # Combined BLUE input arrow crossing boundary from above
    in_top = valley.anchors[0].get_center() + UP * 0.25
    in_bot = valley.anchors[12].get_center() + DOWN * 0.62
    in_arrow = Arrow(in_top, in_bot, color=BLUE_IN, stroke_width=6.5, buff=0.04)
    in_arrow.layout_ok = True
    in_lab = T("Total input: 14 kg nitrogen", size=24, color=BLUE_IN, weight=BOLD).next_to(in_arrow, LEFT, buff=0.18)
    return valley, header, in_arrow, in_lab


# ------------------------------------------------------------------ S07 College Balance
class S07ColBalance(SpokenScene):
    def construct(self):
        badge = level_badge(1)  # starts High school -> hops to College
        valley = make_valley(center=(0.0, -0.78), scale=0.96, with_boundary=True, with_sun=False, with_cloud=True)
        add_stream_drift(valley, speed=0.4)
        self.add(badge, valley)

        # Hop to College + both account headings side by side
        self.at("matter and energy")
        badge_hop(self, badge, 2, run_time=0.6)
        h_mass = T("Mass", size=34, color=TEAL, weight=BOLD).move_to([-1.2, 2.98, 0])
        h_en = T("Energy", size=34, color=AMBER, weight=BOLD).move_to([2.4, 2.98, 0])
        self.play(FadeIn(h_mass), FadeIn(h_en), run_time=0.55)

        self.at("inputs minus outputs")
        eq_card = boxed_label("Storage change = Inputs − Outputs", TEXT, size=28, pad=0.22, fill_opacity=0.0).move_to([0.6, 2.15, 0])
        eq_bg = BackgroundRectangle(eq_card, fill_color=BG, fill_opacity=0.95, buff=0.04)
        eq_grp = VGroup(eq_bg, eq_card)
        self.play(FadeIn(eq_grp, shift=UP * 0.12), run_time=0.65)

        self.at("suppose")
        header = T(HEADER_INV, size=24, color=GREY).move_to([1.5, 3.05, 0])
        inv_tag = T("Invented budget", size=24, color=GOLD, weight=BOLD).next_to(header, DOWN, buff=0.10)
        self.play(
            FadeOut(VGroup(h_en, h_mass, eq_grp)),
            FadeIn(header),
            FadeIn(inv_tag),
            run_time=0.6,
        )

        self.at("rain and microbes")
        # Combined BLUE arrow fed by TWO converging sources: rain drops (from cloud) + soil microbes tag
        merge_pt = np.array([0.45, 1.56, 0])
        in_bot = np.array([0.45, 0.56, 0])
        in_arrow = Arrow(merge_pt, in_bot, color=BLUE_IN, stroke_width=6.5, buff=0.02)
        in_arrow.layout_ok = True
        rain_branch = Line(valley.cloud.get_bottom() + RIGHT * 0.15, merge_pt, color=BLUE_IN, stroke_width=3.6)
        rain_branch.layout_ok = True
        rain_drops = VGroup(*[
            Dot(valley.cloud.get_bottom() + np.array([dx, dy, 0]), radius=0.055, color=BLUE_IN)
            for dx, dy in [(-0.18, -0.14), (0.04, -0.22), (0.28, -0.16)]
        ])
        for d in rain_drops:
            d.layout_ok = True
        mic_tag = boxed_label("soil microbes", TEAL, size=22, pad=0.12).move_to([2.45, 2.02, 0])
        mic_branch = Line(mic_tag.get_left() + LEFT * 0.02, merge_pt, color=BLUE_IN, stroke_width=3.6)
        mic_branch.layout_ok = True
        merge_dot = Dot(merge_pt, radius=0.075, color=BLUE_IN)
        merge_dot.layout_ok = True
        self.play(
            FadeIn(rain_drops),
            Create(rain_branch),
            FadeIn(mic_tag),
            Create(mic_branch),
            FadeIn(merge_dot),
            Create(in_arrow),
            run_time=0.85,
        )

        self.at("14 kilograms")
        in_lab = T("Total input: 14 kg nitrogen", size=24, color=BLUE_IN, weight=BOLD).next_to(valley.anchors[12].get_center(), UL, buff=0.22).shift(LEFT * 0.72)
        in_lab_bg = BackgroundRectangle(in_lab, fill_color=BG, fill_opacity=0.9, buff=0.05)
        self.play(FadeIn(VGroup(in_lab_bg, in_lab)), run_time=0.55)

        self.at("hectare")
        ha_sq = Square(side_length=0.52, stroke_color=TEAL, stroke_width=3.0, fill_color=TEAL, fill_opacity=0.15).move_to([-4.2, -2.55, 0])
        ha_lab = T("1 hectare", size=24, color=TEAL).next_to(ha_sq, RIGHT, buff=0.14)
        self.play(Create(ha_sq), FadeIn(ha_lab), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S08 College Predict
class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        valley, header, in_arrow, in_lab = build_budget_valley()
        add_stream_drift(valley, speed=0.4)
        # Compact label matching pause frame
        in_lab_short = T("14 kg nitrogen", size=24, color=BLUE_IN, weight=BOLD).next_to(in_arrow, LEFT, buff=0.18)
        self.add(badge, valley, header, in_arrow, in_lab_short)

        self.at("stream")
        st_arrow = Arrow(
            valley.anchors[2].get_center() + LEFT * 0.55,
            valley.anchors[3].get_center() + RIGHT * 0.35,
            color=RED_OUT, stroke_width=6.0, buff=0.04,
        )
        st_arrow.layout_ok = True
        st_lab = T("3 kg", size=26, color=RED_OUT, weight=BOLD).next_to(st_arrow, UP, buff=0.14)
        st_dot = Dot(valley.anchors[2].get_center() + LEFT * 0.5, radius=0.09, color=TEAL)
        self.play(Create(st_arrow), FadeIn(st_lab), st_dot.animate.move_to(valley.anchors[3].get_center()), run_time=0.8)
        self.remove(st_dot)

        self.at("gas")
        g_arrow = Arrow(
            valley.anchors[6].get_center() + UP * 0.05,
            valley.anchors[7].get_center() + UP * 0.10,
            color=RED_OUT, stroke_width=6.0, buff=0.04,
        )
        g_arrow.layout_ok = True
        g_lab = T("2 kg", size=26, color=RED_OUT, weight=BOLD).next_to(g_arrow, RIGHT, buff=0.14)
        g_dot = Dot(valley.anchors[6].get_center(), radius=0.09, color=TEAL)
        self.play(Create(g_arrow), FadeIn(g_lab), g_dot.animate.move_to(valley.anchors[7].get_center()), run_time=0.8)
        self.remove(g_dot)

        out_br = Brace(VGroup(st_lab, g_lab), RIGHT, color=RED_OUT)
        out_br_lab = T("only outputs", size=22, color=RED_OUT).next_to(out_br, UP, buff=0.12).shift(LEFT * 0.25)
        self.play(FadeIn(out_br), FadeIn(out_br_lab), run_time=0.45)

        self.at("how much does")
        self.play(FadeOut(VGroup(out_br, out_br_lab)), run_time=0.3)
        card = VGroup(
            RoundedRectangle(width=7.8, height=1.18, corner_radius=0.14, stroke_color=GOLD,
                             stroke_width=3.0, fill_color=BG, fill_opacity=0.94),
        ).move_to([0.0, -3.15, 0])
        card_txt = VGroup(
            T("Storage change = Inputs − Outputs", size=26, color=TEXT),
            T("How much is gained?", size=28, color=GOLD, weight=BOLD),
        ).arrange(DOWN, buff=0.08).move_to(card.get_center())
        self.play(FadeIn(VGroup(card, card_txt), shift=UP * 0.12), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ S09 Silent Predict Pause
class S09Pause(NarratedScene):
    """Hold exact 6 visual groups (no timer number, no badge, no duplicate values)."""
    def construct(self):
        valley, header, in_arrow, _ = build_budget_valley()
        in_lab_short = T("14 kg nitrogen", size=24, color=BLUE_IN, weight=BOLD).next_to(in_arrow, LEFT, buff=0.18)

        st_arrow = Arrow(
            valley.anchors[2].get_center() + LEFT * 0.55,
            valley.anchors[3].get_center() + RIGHT * 0.35,
            color=RED_OUT, stroke_width=6.0, buff=0.04,
        )
        st_arrow.layout_ok = True
        st_lab = T("3 kg", size=26, color=RED_OUT, weight=BOLD).next_to(st_arrow, UP, buff=0.14)

        g_arrow = Arrow(
            valley.anchors[6].get_center() + UP * 0.05,
            valley.anchors[7].get_center() + UP * 0.10,
            color=RED_OUT, stroke_width=6.0, buff=0.04,
        )
        g_arrow.layout_ok = True
        g_lab = T("2 kg", size=26, color=RED_OUT, weight=BOLD).next_to(g_arrow, RIGHT, buff=0.14)

        card_box = RoundedRectangle(width=7.8, height=1.18, corner_radius=0.14, stroke_color=GOLD,
                                    stroke_width=3.0, fill_color=BG, fill_opacity=0.94).move_to([0.0, -3.15, 0])
        card_txt = VGroup(
            T("Storage change = Inputs − Outputs", size=26, color=TEXT),
            T("How much is gained?", size=28, color=GOLD, weight=BOLD),
        ).arrange(DOWN, buff=0.08).move_to(card_box.get_center())

        add_stream_drift(valley, speed=0.35)
        self.add(
            valley,
            header,
            VGroup(in_arrow, in_lab_short),
            VGroup(st_arrow, st_lab),
            VGroup(g_arrow, g_lab),
            VGroup(card_box, card_txt),
        )
        self.wait(4.5)
        self.finish()


# ------------------------------------------------------------------ S10 College Answer
class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        valley, header, in_arrow, _ = build_budget_valley()
        add_stream_drift(valley, speed=0.4)
        in_lab_short = T("14 kg nitrogen", size=24, color=BLUE_IN, weight=BOLD).next_to(in_arrow, LEFT, buff=0.18)

        st_arrow = Arrow(
            valley.anchors[2].get_center() + LEFT * 0.55,
            valley.anchors[3].get_center() + RIGHT * 0.35,
            color=RED_OUT, stroke_width=6.0, buff=0.04,
        )
        st_arrow.layout_ok = True
        st_lab = T("3 kg", size=26, color=RED_OUT, weight=BOLD).next_to(st_arrow, UP, buff=0.14)

        g_arrow = Arrow(
            valley.anchors[6].get_center() + UP * 0.05,
            valley.anchors[7].get_center() + UP * 0.10,
            color=RED_OUT, stroke_width=6.0, buff=0.04,
        )
        g_arrow.layout_ok = True
        g_lab = T("2 kg", size=26, color=RED_OUT, weight=BOLD).next_to(g_arrow, RIGHT, buff=0.14)

        card_box = RoundedRectangle(width=7.8, height=1.18, corner_radius=0.14, stroke_color=GOLD,
                                    stroke_width=3.0, fill_color=BG, fill_opacity=0.94).move_to([0.0, -3.15, 0])
        card_txt = VGroup(
            T("Storage change = Inputs − Outputs", size=26, color=TEXT),
            T("How much is gained?", size=28, color=GOLD, weight=BOLD),
        ).arrange(DOWN, buff=0.08).move_to(card_box.get_center())

        self.add(badge, valley, header, in_arrow, in_lab_short, st_arrow, st_lab, g_arrow, g_lab, card_box, card_txt)

        self.at("5 kilograms")
        sum_out = M("3 + 2 = 5", size=30, color=RED_OUT).move_to([4.5, 0.25, 0])
        self.play(FadeOut(st_lab), FadeOut(g_lab), run_time=0.35)
        self.play(FadeIn(sum_out, scale=0.85), run_time=0.45)

        self.at("14 minus 5")
        ans_formula = M("14 − 5 = +9", size=34, color=TEAL).move_to(card_box.get_center())
        self.play(swap(card_txt, ans_formula, run_time=0.65))

        self.at("gain of 9")
        net_tag = T("Net gain: +9 kg nitrogen", size=26, color=TEAL, weight=BOLD).next_to(header, DOWN, buff=0.12)
        self.play(
            valley.trees.animate.scale(1.04),
            valley.soil.animate.set_stroke(color=TEAL, width=4.5),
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
        net_tag = T("Net gain: +9 kg nitrogen", size=26, color=TEAL, weight=BOLD).move_to([1.5, 2.95, 0])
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
        p_tree = loop_line.point_from_proportion(0.80)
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
        soil_pool = Circle(radius=0.46, stroke_color=TEAL, stroke_width=3.0, fill_opacity=0.12).move_to(p_soil)
        tree_pool = Circle(radius=0.46, stroke_color=TEAL, stroke_width=3.0, fill_opacity=0.12).move_to(p_tree)
        minus_t = M("−", size=34, color=RED_OUT).next_to(soil_pool, LEFT, buff=0.22)
        plus_t = M("+", size=34, color=BLUE_IN).next_to(tree_pool, UP, buff=0.14)
        self.play(FadeIn(VGroup(soil_pool, tree_pool, minus_t, plus_t)), run_time=0.65)

        self.at("cancels")
        # Clear pool circles into the EXISTING outer violet boundary (no nested inner dashed box!)
        cancel_lab = T("cancels inside boundary", size=26, color=TEXT, weight=BOLD).move_to([2.45, 2.25, 0])
        self.play(
            FadeOut(VGroup(soil_pool, tree_pool, minus_t, plus_t)),
            FadeIn(cancel_lab),
            run_time=0.7,
        )
        self.play(
            Indicate(valley.boundary, color=VIOLET, scale_factor=1.02),
            run_time=0.6,
        )
        self.finish()


# ------------------------------------------------------------------ S12 Graduate Check
class S12GradCheck(SpokenScene):
    def construct(self):
        badge = level_badge(2)  # starts College -> hops to Graduate
        valley = make_valley(center=(-1.65, -0.65), scale=0.80, with_boundary=True, with_sun=False, with_cloud=False)
        add_stream_drift(valley, speed=0.35)
        header = T(HEADER_INV, size=24, color=GREY).move_to([1.5, 3.05, 0])
        net_tag = T("Net gain: +9 kg nitrogen", size=26, color=TEAL, weight=BOLD).next_to(header, DOWN, buff=0.10)
        self.add(badge, valley, header, net_tag)

        self.at("check the budget")
        badge_hop(self, badge, 3, run_time=0.6)

        self.at("start")
        s_tag = boxed_label("Start: kg N / ha", TEAL, size=24, pad=0.16).move_to([-1.65, 1.38, 0])
        self.play(
            valley.trees.animate.set_stroke(color=TEAL, width=3.0),
            valley.soil.animate.set_stroke(color=TEAL, width=4.0),
            FadeIn(s_tag, shift=DOWN * 0.15),
            run_time=0.7,
        )

        self.at("takes years")
        yr = ValueTracker(1)
        yr_counter = counter("Year {:.0f}", yr, at=[4.2, 1.65, 0], size=28, color=GOLD)
        self.add(yr_counter)
        self.play(yr.animate.set_value(5), run_time=1.3, rate_func=linear)
        e_tag = boxed_label("End: kg N / ha", TEAL, size=24, pad=0.16).move_to([-1.65, 1.38, 0])
        self.play(swap(s_tag, e_tag, run_time=0.55))

        self.at("huge next to")
        b_start = Rectangle(width=1.05, height=3.15, fill_color=TEAL, fill_opacity=0.62,
                            stroke_color=TEAL, stroke_width=2.5).move_to([3.35, -0.45, 0])
        b_end = Rectangle(width=1.05, height=3.26, fill_color=TEAL, fill_opacity=0.80,
                          stroke_color=TEAL, stroke_width=2.5).move_to([4.95, -0.395, 0])
        l_s = T("Start", size=24, color=TEXT).next_to(b_start, DOWN, buff=0.12)
        l_e = T("End", size=24, color=TEXT).next_to(b_end, DOWN, buff=0.12)
        diff_lab = T("End − Start, per year", size=24, color=GOLD, weight=BOLD).move_to([4.15, -2.65, 0])
        self.play(FadeIn(VGroup(b_start, b_end, l_s, l_e)), run_time=0.7)
        self.play(FadeIn(diff_lab), run_time=0.5)

        self.at("measured change")
        self.play(FadeOut(VGroup(b_start, b_end, l_s, l_e, diff_lab, yr_counter, e_tag)), run_time=0.45)

        # Small plot: calculated +9 line, unnumbered error band, point inside
        P = Plot(box=(2.25, 6.25, -2.05, 1.35), xr=(0, 2), yr=(0, 18), xticks=[], yticks=[], ylabel="kg N/ha/yr")
        band = Rectangle(width=4.0, height=1.25, fill_color=TEAL, fill_opacity=0.22, stroke_width=0).move_to(P.pt(1.0, 9.0))
        calc_line = P.hline(9.0, "calculated +9", color=TEAL, size=22, dashed=True)
        calc_line[1].shift(UP * 0.16)
        band_lab = T("likely error of both", size=22, color=TEXT).move_to([4.25, -1.05, 0])
        meas_dot = Dot(P.pt(0.65, 9.4), radius=0.13, color=GOLD, stroke_color=TEXT, stroke_width=2.0)
        meas_lab = T("Possible measured change", size=22, color=GOLD).next_to(P.pt(1.0, 9.0), DOWN, buff=0.85)
        self.play(Create(P), FadeIn(band), FadeIn(calc_line), FadeIn(band_lab), run_time=0.75)
        self.play(FadeIn(meas_dot, scale=0.7), FadeIn(meas_lab), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S13 Graduate Limits
class S13GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        valley = make_valley(center=(-2.15, -0.55), scale=0.78, with_boundary=True, with_sun=False, with_cloud=False)
        add_stream_drift(valley, speed=0.35)
        self.add(badge, valley, scope_tag("schematic"))

        P = Plot(box=(2.15, 6.15, -1.95, 1.55), xr=(0, 2), yr=(0, 18), xticks=[], yticks=[], ylabel="kg N/ha/yr")
        band = Rectangle(width=4.0, height=1.25, fill_color=TEAL, fill_opacity=0.22, stroke_width=0).move_to(P.pt(1.0, 9.0))
        calc_line = P.hline(9.0, "calculated +9", color=TEAL, size=22, dashed=True)
        calc_line[1].shift(UP * 0.18)
        meas_dot = Dot(P.pt(0.7, 9.3), radius=0.13, color=GOLD, stroke_color=TEXT, stroke_width=2.0)
        meas_lab = T("Possible measured change", size=22, color=GOLD).move_to([4.15, 0.85, 0])
        self.add(P, band, calc_line, meas_dot, meas_lab)

        self.at("disagree")
        gap_line = Line(P.pt(0.7, 5.7), P.pt(0.7, 2.8), color=RED_OUT, stroke_width=4.0)
        gap_lab = T("Check measurements", size=24, color=RED_OUT, weight=BOLD).move_to([4.15, -2.55, 0])
        meas_lab_low = VGroup(
            T("Possible measured", size=22, color=GOLD),
            T("change", size=22, color=GOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.04).next_to(P.pt(0.7, 2.6), RIGHT, buff=0.22)
        self.play(
            meas_dot.animate.move_to(P.pt(0.7, 2.6)),
            Transform(meas_lab, meas_lab_low),
            Create(gap_line),
            FadeIn(gap_lab),
            run_time=0.85,
        )

        self.at("missed flux")
        miss_arr = DashedLine(
            valley.anchors[2].get_center() + LEFT * 0.3,
            valley.anchors[3].get_center() + RIGHT * 0.15,
            color=RED_OUT, stroke_width=5.5,
        )
        miss_tip = Triangle(fill_color=RED_OUT, fill_opacity=1, stroke_width=0).scale(0.14).rotate(-PI / 2).move_to(miss_arr.get_end())
        miss_lab = T("missed output?", size=24, color=RED_OUT, weight=BOLD).move_to([0.35, -0.05, 0])
        self.play(Create(miss_arr), FadeIn(miss_tip), FadeIn(miss_lab), run_time=0.65)

        self.at("faulty measurement")
        g_c = np.array([-1.45, 1.45, 0])
        gauge = Arc(radius=0.45, start_angle=PI, angle=-PI, arc_center=g_c, color=GOLD, stroke_width=5)
        g_q = T("?", size=38, color=RED_OUT, weight=BOLD).move_to(g_c + DOWN * 0.12)
        g_lab = T("faulty measurement?", size=24, color=RED_OUT, weight=BOLD).next_to(gauge, UP, buff=0.14)
        self.play(FadeOut(VGroup(miss_arr, miss_tip, miss_lab)), Create(gauge), FadeIn(g_q), FadeIn(g_lab), run_time=0.65)

        self.at("even agreement")
        # Clear disagreement example completely (including meas_dot) before separate canceling-errors example
        self.play(FadeOut(VGroup(gauge, g_q, g_lab, gap_line, gap_lab, meas_lab, meas_dot)), run_time=0.4)
        # Separate small agreement example: canceling errors leave result unchanged inside band
        up_err = Arrow(P.pt(0.6, 9.0), P.pt(0.6, 13.5), color=BLUE_IN, stroke_width=5.5, buff=0.04)
        dn_err = Arrow(P.pt(1.4, 9.0), P.pt(1.4, 4.5), color=RED_OUT, stroke_width=5.5, buff=0.04)
        canc_lab = T("Possible canceling errors", size=24, color=GOLD, weight=BOLD).move_to([4.15, -2.55, 0])
        self.play(Create(up_err), Create(dn_err), FadeIn(canc_lab), run_time=0.85)
        self.finish()


# ------------------------------------------------------------------ S14 Graduate Enabled
class S14GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        valley = make_valley(center=(0.0, -0.55), scale=0.82, with_boundary=True, with_sun=False, with_cloud=False)
        valley.set_opacity(0.32)
        self.add(badge, valley, scope_tag("schematic"))

        def en_card(icon, title, x):
            frame = RoundedRectangle(width=3.65, height=2.65, corner_radius=0.16,
                                     stroke_color=VIOLET, stroke_width=2.5, fill_color=BG, fill_opacity=0.92).move_to([x, -0.15, 0])
            icon.move_to([x, 0.28, 0])
            lab = fit_text(title, max_w=3.25, size=24, color=TEXT, max_lines=2).move_to([x, -0.92, 0])
            return VGroup(frame, icon, lab)

        # 1. Pair of VIOLET-outlined valley plots
        p1 = DashedVMobject(RoundedRectangle(width=0.9, height=0.65, corner_radius=0.08, stroke_color=VIOLET, stroke_width=2.8), num_dashes=16)
        p2 = DashedVMobject(RoundedRectangle(width=0.9, height=0.65, corner_radius=0.08, stroke_color=VIOLET, stroke_width=2.8), num_dashes=16)
        pair_icon = VGroup(p1, p2).arrange(RIGHT, buff=0.22)
        c1 = en_card(pair_icon, "Whole-ecosystem experiments", -4.1)

        # 2. Food-web network of boxes + GRAY arrows
        n1 = Rectangle(width=0.55, height=0.35, stroke_color=AMBER, stroke_width=2.2, fill_color=AMBER, fill_opacity=0.2).move_to([-0.6, 0.3, 0])
        n2 = Rectangle(width=0.55, height=0.35, stroke_color=AMBER, stroke_width=2.2, fill_color=AMBER, fill_opacity=0.2).move_to([0.6, 0.3, 0])
        n3 = Rectangle(width=0.55, height=0.35, stroke_color=TEAL, stroke_width=2.2, fill_color=TEAL, fill_opacity=0.2).move_to([0.0, -0.35, 0])
        net_icon = VGroup(
            n1, n2, n3,
            Line(n1.get_right(), n2.get_left(), color=GRAY, stroke_width=2.5),
            Line(n1.get_bottom(), n3.get_top(), color=GRAY, stroke_width=2.5),
            Line(n2.get_bottom(), n3.get_top(), color=GRAY, stroke_width=2.5),
        )
        c2 = en_card(net_icon, "Food-web models", 0.0)

        # 3. Globe with GRAY bidirectional arrows
        globe = Circle(radius=0.48, stroke_color=TEXT, stroke_width=2.5, fill_color=STREAM_FILL, fill_opacity=0.45)
        eq_l = Line(globe.get_left(), globe.get_right(), color=TEXT, stroke_width=1.4)
        mer = Ellipse(width=0.42, height=0.96, stroke_color=TEXT, stroke_width=1.4)
        a_up = Arrow([0.68, -0.18, 0], [0.68, 0.38, 0], color=GRAY, stroke_width=3.5, buff=0.02)
        a_dn = Arrow([-0.68, 0.38, 0], [-0.68, -0.18, 0], color=GRAY, stroke_width=3.5, buff=0.02)
        globe_icon = VGroup(globe, eq_l, mer, a_up, a_dn)
        c3 = en_card(globe_icon, "Global carbon accounting", 4.1)

        self.at("whole ecosystem")
        self.play(FadeIn(c1, scale=0.85), run_time=0.5)

        self.at("food web")
        self.play(FadeIn(c2, scale=0.85), run_time=0.5)

        self.at("global carbon")
        self.play(FadeIn(c3, scale=0.85), run_time=0.5)

        self.wait(0.6)
        self.play(FadeOut(VGroup(c1, c2, c3)), valley.animate.set_opacity(1.0), run_time=0.7)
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
        valley = make_valley(center=(3.55, -0.35), scale=0.64, with_boundary=True, with_sun=True, with_cloud=True)
        add_stream_drift(valley, speed=0.45)

        self.add(lad, valley, scope_tag("schematic"))

        self.at("track")
        self.play(FadeIn(lad.fill(0, "Keep accounts for nature")), run_time=0.5)

        self.at("crosses")
        n_in = Arrow(valley.anchors[0].get_center() + UP * 0.25, valley.anchors[12].get_center() + DOWN * 0.45,
                     color=BLUE_IN, stroke_width=5, buff=0.04)
        n_out = Arrow(valley.anchors[2].get_center() + LEFT * 0.3, valley.anchors[3].get_center() + RIGHT * 0.2,
                      color=RED_OUT, stroke_width=5, buff=0.04)
        e_in = Arrow(valley.anchors[5].get_center(), valley.trees[1].get_top(), color=AMBER, stroke_width=4, buff=0.06)
        n_in.layout_ok = n_out.layout_ok = e_in.layout_ok = True
        self.play(FadeIn(lad.fill(1, "Measure stores and transfers")), Create(n_in), Create(n_out), run_time=0.55)

        self.at("ecosystem's")
        self.play(FadeIn(lad.fill(2, "Inputs minus outputs gives change")), Create(e_in), run_time=0.55)

        self.at("and")
        self.play(FadeIn(lad.fill(3, "Check the calculated change")), run_time=0.5)

        self.at("gains or loses")
        pm_n = M("N: +/−", size=28, color=TEAL).move_to([2.45, -2.55, 0])
        pm_e = M("E: +/−", size=28, color=AMBER).move_to([4.25, -2.55, 0])
        self.play(FadeIn(pm_n), FadeIn(pm_e), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S16 End
class S16End(EndCard):
    LINE = "Track what crosses an ecosystem's boundary,\nand you learn what it gains or loses."
