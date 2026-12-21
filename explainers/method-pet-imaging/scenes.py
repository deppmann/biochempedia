"""PET Imaging, From Beacons to Controls — animation scenes.

COLOUR MAP (one colour per concept, kept across every scene):
  STEEL_GRAY  #7D8B99   living tissue outlines, cell membrane, gate, detector ring/blocks, CT grid, parcel
  TEAL        #3FB8C0   busy/active cell cluster ("spot" region)
  PURPLE      #A07CE0   nearby quiet cells ("background" region)
  AMBER       #E8B931   radioactive tag, FDG tracer tag dots, estimated tracer map signal (flat, never glowing)
  ORANGE      #F26419   negative phosphate badge ("-") clipped onto FDG
  CYAN        #38D9F5   gamma ray arrows and dashed paired-hit (coincidence) lines
  MAGENTA     #F056A8   positron ("+") dot
  WHITE/TEXT  #FFFFFF   electron ("-") dot, detector arrival flash, primary high-contrast labels
  GOLD        #D4A843   level badge current rung, level name, question card, HopLadder UI accent only
  RED         #E04F4F   warning label in s10_grad_controls ONLY ("Check blocking and binding")

ONE PICTURE OF THE WORLD (carried across scenes):
  A schematic rounded patch of living tissue containing a TEAL cluster of busy cells surrounded by
  PURPLE quiet cells inside a STEEL_GRAY outline, viewed from outside — later enclosed in a
  segmented STEEL_GRAY detector ring and paired with a separate schematic AMBER tracer map.

WHAT CHANGES IN EACH SPOKEN SCENE (and what it is computed from):
  s00_g7_hook       Gray chemistry particles drift continuously along fixed-seed paths inside the busy
                    cluster beneath a dark veil; "?" chip pops on the question.
  s02_g7_analogy    Parcel gets blinking beacon, morphs to AMBER-tagged tracer; computed tracer paths
                    enter tissue (more in TEAL cluster than PURPLE); CYAN arrows hit detector bar
                    (flashing WHITE); separate AMBER map builds up from collected tag positions.
  s03_hs_tracer     Badge hops Grade 7->High school. Linked zoom opens on one TEAL cell; FDG and glucose
                    enter gate; clamshell enzyme clips ORANGE "-" phosphate on FDG; badged FDG bounces
                    back from leaky membrane; glucose splits into drifting fragments while FDG stays whole
                    and accumulates in both zoom cell and linked tissue cluster.
  s04_hs_ring       Zoom closes; detector ring draws around tissue. Computed positron-electron meeting
                    produces two nearly opposite CYAN gamma arrows hitting ring blocks (flashing WHITE),
                    replaced by dashed paired-hit lines; 3 more events fire from different TEAL spots.
  s05_hs_uses       Ring+tissue shift left; three schematic scan tiles pop in and pulse once per spoken
                    clause (oncologist, neurologist, pharmacologist), then clear together.
  s06_col_readout   Badge hops High school->College. Dashed CYAN lines feed into a reconstructed AMBER
                    map with TEAL spot & PURPLE background; dim-to-bright color bar grows; dose arrow
                    rises scaling both regions equally (cleared before formula); ratio formula appears.
  s07_col_predict   Four bars rise linearly from one shared axis as each number is spoken (Scan 1: 60, 20;
                    Scan 2: 120, 40), followed by the predict question card.
  s09_col_answer    Card flips to "No"; bars transform into computed ratios (60/20 = 3, 120/40 = 3);
                    "x2?" bracket links matching bars; "Same relative signal" & uncertainty note appear.
  s10_grad_controls Badge hops College->Graduate. Inflamed tissue gets a matching AMBER spot then clears;
                    split receptor zoom compares unblocked vs blocked cup filling (computed arrivals &
                    bounces) driving matching map spots; incomplete blocking & other binding appear.
  s11_grad_limits   Tissue outline stays beside AMBER map; one region brightens from "at rest" to
                    "active" then clears; remaining "chemical signal" tile pairs with "Health benefit?".
  s12_grad_enabled  Ring+tissue shift left; three schematic tiles pop in one per spoken clause
                    (PET-CT scans, active brown fat, amyloid plaques), then clear together.
  s13_close         Corner badge morphs into full HopLadder at left beside carried tissue+ring+map
                    with drifting chemistry dots; four rung titles fill bottom to top on spoken cues.
"""
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ concept palette
STEEL_GRAY = "#7D8B99"
PURPLE = "#A07CE0"
AMBER = "#E8B931"
ORANGE = "#F26419"
CYAN = "#38D9F5"
MAGENTA = "#F056A8"
WARN_RED = "#E04F4F"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Follow a radioactive tag",
    "Paired rays build a map",
    "Compare hotspots to nearby background",
    "Controls test what signals mean",
]


# ------------------------------------------------------------------ level badge
def level_badge(level_index):
    """Consistent top-left mini HopLadder badge: x in [-6.3, -3.6] (label extends gently if needed),
    y in [1.85, 3.45]. Height ~1.55 scene units, 4 rungs, simplest at bottom, level name in GOLD 32 pt.
    """
    x_mid = -5.85
    half = 0.24
    y_bot = 2.02
    spacing = 0.36
    y_top = y_bot + 3 * spacing

    rails = VGroup(
        Line([x_mid - half, y_bot - 0.14, 0], [x_mid - half, y_top + 0.28, 0], color=TEXT, stroke_width=3.5),
        Line([x_mid + half, y_bot - 0.14, 0], [x_mid + half, y_top + 0.28, 0], color=TEXT, stroke_width=3.5),
    )
    rungs = VGroup(*[
        Line([x_mid - half, y_bot + i * spacing, 0], [x_mid + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=4.5)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line(
        [x_mid - half * 0.85, y_bot + level_index * spacing, 0],
        [x_mid + half * 0.85, y_bot + level_index * spacing, 0],
        color=GOLD, stroke_width=5.5,
    )
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hexm = hex_mascot(0.42)
    hexm.move_to([x_mid, y_bot + level_index * spacing + hexm.height / 2 + 0.03, 0])
    hexm.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=30, color=GOLD, weight=BOLD)
    label.move_to([x_mid + half + 0.2, y_bot + 1.5 * spacing, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_rung, hexm, label)
    g.rails, g.rungs, g.gold_rung, g.hex, g.label = rails, rungs, gold_rung, hexm, label
    g.y_bot, g.spacing, g.x_mid, g.half = y_bot, spacing, x_mid, half
    g.level_index = level_index
    return g


def hop_badge(scene, badge, to_level, run_time=0.6):
    """Hop Hex up one rung with a short arc, slide gold rung up, cleanly replace level name, pulse scale once."""
    x_mid = badge.x_mid
    target_y = badge.y_bot + to_level * badge.spacing
    old_label = badge.label
    new_label = T(LEVEL_NAMES[to_level], size=30, color=GOLD, weight=BOLD)
    new_label.move_to([x_mid + badge.half + 0.2, badge.y_bot + 1.5 * badge.spacing, 0], aligned_edge=LEFT)

    center = badge.get_center().copy()
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to([x_mid, target_y + badge.hex.height / 2 + 0.03, 0]),
        badge.gold_rung.animate.move_to([x_mid, target_y, 0]),
        FadeOut(old_label, run_time=run_time * 0.45),
        run_time=run_time * 0.55,
        rate_func=smooth,
    )
    badge.remove(old_label)
    scene.remove(old_label)
    scene.play(FadeIn(new_label, run_time=run_time * 0.45))
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = to_level
    scene.play(
        badge.animate.scale(1.14, about_point=center),
        rate_func=there_and_back,
        run_time=0.25,
    )


# ------------------------------------------------------------------ shared tissue world
def _cell_blob(cx, cy, rx, ry, angle, color, stroke_w=2.4, fill_op=0.10):
    c = Ellipse(width=2 * rx, height=2 * ry, color=color, stroke_width=stroke_w,
                fill_color=color, fill_opacity=fill_op)
    c.rotate(angle)
    c.move_to([cx, cy, 0])
    return c


def build_tissue(center=(0.0, -0.25, 0.0), scale=1.0, show_purple=True, show_label=False, seed=7):
    """Carried schematic cross-section of living tissue.
    Returns VGroup with attributes:
      .shell, .busy_cells, .quiet_cells, .outer_cells, .busy_center, .quiet_center, .label (if any)
    No molecular rings: all cells are irregular ellipses inside a rounded outer tissue patch.
    """
    rng = np.random.default_rng(seed)
    c0 = np.array(center, dtype=float)
    shell = RoundedRectangle(
        corner_radius=1.25 * scale, width=4.8 * scale, height=4.1 * scale,
        stroke_color=STEEL_GRAY, stroke_width=4.2, fill_color="#1A2431", fill_opacity=0.95,
    ).move_to(c0)

    # Busy TEAL cluster (upper-right interior of tissue)
    busy_offsets = [
        (0.55, 0.55, 0.42, 0.34),
        (1.18, 0.32, 0.38, 0.30),
        (0.32, -0.02, 0.38, 0.31),
        (0.95, -0.18, 0.40, 0.33),
        (0.75, 0.25, 0.36, 0.28),
        (1.38, -0.12, 0.33, 0.27),
        (0.45, 0.92, 0.35, 0.26),
        (1.05, 0.78, 0.32, 0.27),
    ]
    busy_cells = VGroup()
    for dx, dy, rx, ry in busy_offsets:
        ang = float(rng.uniform(-0.5, 0.5))
        busy_cells.add(_cell_blob(c0[0] + dx * scale, c0[1] + dy * scale,
                                  rx * scale, ry * scale, ang, TEAL, stroke_w=3.2, fill_op=0.28))

    # Quiet PURPLE cluster (lower-left interior of tissue, background region)
    qcol = PURPLE if show_purple else STEEL_GRAY
    quiet_offsets = [
        (-1.05, -0.65, 0.44, 0.34),
        (-0.38, -0.82, 0.42, 0.33),
        (-1.32, -0.02, 0.40, 0.33),
        (-0.62, -0.22, 0.38, 0.30),
        (-0.95, 0.52, 0.42, 0.32),
        (-0.28, 0.46, 0.38, 0.30),
        (0.28, -0.92, 0.40, 0.30),
        (1.05, -0.95, 0.38, 0.29),
        (-1.55, 0.52, 0.34, 0.29),
        (-0.28, 1.15, 0.38, 0.28),
        (-1.02, 1.18, 0.36, 0.26),
        (-1.52, -0.78, 0.34, 0.28),
    ]
    quiet_cells = VGroup()
    for dx, dy, rx, ry in quiet_offsets:
        ang = float(rng.uniform(-0.5, 0.5))
        quiet_cells.add(_cell_blob(c0[0] + dx * scale, c0[1] + dy * scale,
                                   rx * scale, ry * scale, ang, qcol, stroke_w=2.6, fill_op=0.18))

    g = VGroup(shell, quiet_cells, busy_cells)
    g.shell = shell
    g.busy_cells = busy_cells
    g.quiet_cells = quiet_cells
    g.busy_center = c0 + np.array([0.82 * scale, 0.28 * scale, 0.0])
    g.quiet_center = c0 + np.array([-0.82 * scale, -0.45 * scale, 0.0])
    g.c0 = c0
    g.s = scale

    if show_label:
        lbl = T("living tissue (schematic)", size=26, color=TEXT)
        lbl.next_to(shell, DOWN, buff=0.22)
        g.add(lbl)
        g.label = lbl
    else:
        g.label = None
    return g


def build_detector_ring(center, radius=2.65, n_segs=24):
    """Segmented STEEL_GRAY detector ring around the tissue."""
    c0 = np.array(center, dtype=float)
    segs = VGroup()
    gap = 0.06
    d_ang = TAU / n_segs
    for i in range(n_segs):
        a0 = i * d_ang + gap / 2
        arc = AnnularSector(
            inner_radius=radius - 0.16, outer_radius=radius + 0.12,
            start_angle=a0, angle=d_ang - gap,
            arc_center=c0, color=STEEL_GRAY, fill_opacity=0.82, stroke_color="#2A3440", stroke_width=1.2,
        )
        segs.add(arc)
    segs.center = c0
    segs.radius = radius
    return segs


def make_drifting_particles(center, n, spread_x, spread_y, color=GREY, radius=0.048, seed=11, speed=0.45):
    """Deterministic particles drifting inside an elliptical region (used for cellular chemistry)."""
    rng = np.random.default_rng(seed)
    c0 = np.array(center, dtype=float)
    grp = VGroup()
    for _ in range(n):
        ang = rng.uniform(0, TAU)
        r = np.sqrt(rng.uniform(0.05, 0.85))
        p0 = c0 + np.array([r * spread_x * np.cos(ang), r * spread_y * np.sin(ang), 0.0])
        vx = rng.uniform(-speed, speed)
        vy = rng.uniform(-speed, speed)
        d = Dot(p0, radius=radius, color=color).set_opacity(0.92)
        d._c0 = c0
        d._sx = spread_x
        d._sy = spread_y
        d._v = np.array([vx, vy, 0.0])

        def step(m, dt):
            pos = m.get_center() + m._v * dt
            rel = pos - m._c0
            if (rel[0] / m._sx) ** 2 + (rel[1] / m._sy) ** 2 > 0.92:
                m._v = -m._v * 0.96
                pos = m.get_center() + m._v * dt
            m.move_to(pos)

        d.add_updater(step)
        grp.add(d)
    return grp


def tracer_token(radius=0.14, show_f18=False, with_phosphate=False):
    """Smooth round molecule token carrying a flat AMBER tag dot (no glow, no molecular structure)."""
    mol = Circle(radius=radius, stroke_color=TEXT, stroke_width=2.2, fill_color="#2B3645", fill_opacity=0.95)
    tag = Dot(radius=radius * 0.48, color=AMBER).move_to(mol.get_center() + np.array([radius * 0.58, radius * 0.48, 0]))
    g = VGroup(mol, tag)
    g.mol, g.tag = mol, tag
    if show_f18:
        lbl = T("¹⁸F", size=22, color=BG, weight=BOLD).scale(0.65).move_to(tag)
        # Keep label separate / larger when used in labels; tiny tag mark uses layout_ok
        lbl.layout_ok = True
        g.add(lbl)
        g.f18 = lbl
    if with_phosphate:
        p = phosphate_badge(radius=radius * 0.52)
        p.move_to(mol.get_center() + np.array([-radius * 0.72, -radius * 0.48, 0]))
        g.add(p)
        g.phosphate = p
    return g


def phosphate_badge(radius=0.12):
    c = Circle(radius=radius, stroke_color=ORANGE, stroke_width=2.0, fill_color=ORANGE, fill_opacity=0.95)
    minus = Line(LEFT * radius * 0.5, RIGHT * radius * 0.5, color=BG, stroke_width=3.2).move_to(c)
    g = VGroup(c, minus)
    return g


def glucose_token(radius=0.14):
    return Circle(radius=radius, stroke_color=STEEL_GRAY, stroke_width=2.2, fill_color=STEEL_GRAY, fill_opacity=0.85)


def build_map_panel(center, width=2.8, height=2.45, title="map (schematic)", spot_opacity=0.0, bg_opacity=0.0):
    """Separate schematic AMBER tracer map panel (never placed on top of the tissue)."""
    c0 = np.array(center, dtype=float)
    frame = RoundedRectangle(
        corner_radius=0.18, width=width, height=height,
        stroke_color=STEEL_GRAY, stroke_width=2.6, fill_color="#0D1218", fill_opacity=0.96,
    ).move_to(c0)
    # Soft layered flat AMBER circles representing reconstructed intensity (no neon glow)
    spot_outer = Circle(radius=width * 0.27, color=AMBER, stroke_width=0, fill_opacity=spot_opacity * 0.35).move_to(
        c0 + np.array([width * 0.18, height * 0.11, 0])
    )
    spot_inner = Circle(radius=width * 0.16, color=AMBER, stroke_width=0, fill_opacity=spot_opacity * 0.85).move_to(
        c0 + np.array([width * 0.18, height * 0.11, 0])
    )
    bg_patch = Circle(
        radius=width * 0.13, color=AMBER, stroke_width=0, fill_opacity=bg_opacity * 0.72,
    ).move_to(c0 + np.array([-width * 0.20, -height * 0.16, 0]))
    lbl = T(title, size=24, color=TEXT).next_to(frame, DOWN, buff=0.18)
    g = VGroup(frame, bg_patch, spot_outer, spot_inner, lbl)
    g.frame = frame
    g.spot_outer = spot_outer
    g.spot_inner = spot_inner
    g.bg_patch = bg_patch
    g.label = lbl
    g.spot_center = spot_inner.get_center().copy()
    g.bg_center = bg_patch.get_center().copy()
    return g


def build_clamshell(center, color=STEEL_GRAY, scale=1.0):
    """Schematic clamshell enzyme (two hinged arcs that close around an FDG token)."""
    c0 = np.array(center, dtype=float)
    top = Arc(radius=0.46 * scale, start_angle=0.25, angle=PI - 0.5, arc_center=c0 + UP * 0.08 * scale,
              color=color, stroke_width=9 * scale)
    bot = Arc(radius=0.46 * scale, start_angle=-PI + 0.25, angle=PI - 0.5, arc_center=c0 + DOWN * 0.08 * scale,
              color=color, stroke_width=9 * scale)
    g = VGroup(top, bot)
    g.top, g.bot = top, bot
    return g


def build_cup(center, width=0.52, height=0.42, color=STEEL_GRAY):
    """Cup-shaped receptor site sitting on a horizontal cell membrane."""
    c0 = np.array(center, dtype=float)
    pts = [
        c0 + np.array([-width / 2, height, 0]),
        c0 + np.array([-width * 0.42, 0.0, 0]),
        c0 + np.array([width * 0.42, 0.0, 0]),
        c0 + np.array([width / 2, height, 0]),
    ]
    m = VMobject(stroke_color=color, stroke_width=4.5, fill_color="#121A24", fill_opacity=0.8)
    m.set_points_as_corners(pts)
    return m


# ------------------------------------------------------------------ S00: Hook
class S00G7Hook(SpokenScene):
    def construct(self):
        tissue = build_tissue(center=(0.0, 0.15, 0.0), scale=1.12, show_purple=False, show_label=True, seed=7)
        veil = RoundedRectangle(
            corner_radius=1.25 * 1.12, width=4.8 * 1.12, height=4.1 * 1.12,
            stroke_width=0, fill_color="#070A0F", fill_opacity=0.52,
        ).move_to(tissue.c0)
        veil.layout_ok = True

        parts = make_drifting_particles(
            tissue.busy_center, n=18, spread_x=0.85, spread_y=0.72, color=GREY, radius=0.055, seed=13, speed=0.65
        )
        # Keep particles subtle inside the tissue, no glow
        q_chip = chip("?", color=GOLD, size=48, pad=0.28, fill_opacity=0.22)
        q_chip.next_to(tissue.shell, RIGHT, buff=0.45).shift(UP * 0.35)

        self.add(tissue.shell, tissue.quiet_cells, tissue.busy_cells, tissue.label)
        self.add(parts, veil)

        self.at("hidden from sight")
        self.play(veil.animate.set_fill(opacity=0.68), run_time=0.8)

        self.at("without opening the tissue")
        self.play(FadeIn(q_chip, scale=0.7), run_time=0.45)

        self.finish()


# ------------------------------------------------------------------ S01: Title card
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "PET Imaging, From Beacons to Controls"


# ------------------------------------------------------------------ S02: Grade 7 analogy
class S02G7Analogy(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tissue = build_tissue(center=(2.15, -0.05, 0.0), scale=0.92, show_purple=True, show_label=True, seed=7)
        det_bar = RoundedRectangle(
            corner_radius=0.1, width=0.28, height=3.1,
            stroke_color=STEEL_GRAY, stroke_width=2.5, fill_color=STEEL_GRAY, fill_opacity=0.78,
        ).move_to([4.78, -0.05, 0.0])
        det_lbl = T("detector", size=24, color=TEXT).next_to(det_bar, UP, buff=0.16)

        pet_title = T("PET = positron emission tomography", size=30, color=TEXT, weight=BOLD)
        pet_title.move_to([0.9, 3.05, 0])

        # Parcel + beacon on left (analogy only)
        parcel = RoundedRectangle(
            corner_radius=0.14, width=1.15, height=0.88,
            stroke_color=STEEL_GRAY, stroke_width=3.2, fill_color="#232D3B", fill_opacity=0.95,
        ).move_to([-3.6, 0.2, 0])
        tape = Line(parcel.get_top() + DOWN * 0.02, parcel.get_bottom() + UP * 0.02,
                    color=STEEL_GRAY, stroke_width=2.2)
        parcel_grp = VGroup(parcel, tape)
        beacon_dot = Dot(radius=0.14, color=AMBER).next_to(parcel, UR, buff=-0.06)
        beacon_lbl = T("beacon", size=26, color=AMBER).next_to(parcel, DOWN, buff=0.24)

        self.add(badge, tissue)

        self.at("positron emission tomography")
        self.play(FadeIn(pet_title, shift=DOWN * 0.1), run_time=0.5)

        self.at("tagging packages")
        self.play(FadeIn(parcel_grp, scale=0.85), run_time=0.45)

        self.at("beacons")
        self.play(FadeIn(beacon_dot), FadeIn(beacon_lbl), run_time=0.35)
        # Analogy-only blink on beacon
        for _ in range(3):
            self.play(beacon_dot.animate.set_opacity(0.2), run_time=0.18)
            self.play(beacon_dot.animate.set_opacity(1.0), run_time=0.18)

        self.at("radioactive tag to a molecule")
        mol_tok = tracer_token(radius=0.32).move_to(parcel_grp.get_center())
        tracer_lbl = T("tracer", size=28, color=AMBER, weight=BOLD).next_to(mol_tok, DOWN, buff=0.26)
        self.play(
            ReplacementTransform(VGroup(parcel_grp, beacon_dot), mol_tok),
            FadeOut(beacon_lbl),
            run_time=0.75,
        )

        self.at("making a tracer")
        self.play(FadeIn(tracer_lbl), run_time=0.35)

        # Spawn tracers drifting into tissue: more in TEAL cluster than PURPLE quiet cells.
        # Fade out the large demo token and its label as the stream launches so dots do not clump on top of it
        # and nothing sits parked statically on the left during the radiation arrows.
        rng = np.random.default_rng(21)
        busy_targets = [tissue.busy_center + np.array([rng.uniform(-0.62, 0.55), rng.uniform(-0.48, 0.50), 0]) for _ in range(6)]
        quiet_targets = [tissue.quiet_center + np.array([rng.uniform(-0.48, 0.45), rng.uniform(-0.35, 0.42), 0]) for _ in range(2)]
        all_targets = busy_targets + quiet_targets
        collected = VGroup()
        anims = []
        launch_base = mol_tok.get_right() + np.array([0.28, 0.0, 0.0])
        for idx, tgt in enumerate(all_targets):
            start_y = rng.uniform(-0.75, 0.75)
            tok = Dot(radius=0.095, color=AMBER).move_to(launch_base + np.array([0.0, start_y, 0.0]))
            collected.add(tok)
            anims.append(
                Succession(
                    FadeIn(tok, run_time=0.14),
                    tok.animate(run_time=1.25 + 0.06 * idx, rate_func=smooth).move_to(tgt),
                )
            )
        self.play(
            FadeOut(mol_tok, run_time=0.45),
            FadeOut(tracer_lbl, run_time=0.45),
            AnimationGroup(*anims, lag_ratio=0.18),
        )

        self.at("passes through tissue")
        self.play(FadeIn(det_bar), FadeIn(det_lbl), run_time=0.35)
        ray_sources = [busy_targets[0], busy_targets[2], busy_targets[4], quiet_targets[0]]
        arrows = VGroup()
        for src in ray_sources:
            hit_pt = np.array([det_bar.get_left()[0], np.clip(src[1] + rng.uniform(-0.22, 0.22), -1.45, 1.35), 0])
            arr = Arrow(src, hit_pt, buff=0.06, color=CYAN, stroke_width=3.2, max_tip_length_to_length_ratio=0.14)
            arrows.add(arr)
            self.play(Create(arr), run_time=0.28)
            self.play(det_bar.animate.set_fill(WHITE, opacity=0.95), run_time=0.08)
            self.play(det_bar.animate.set_fill(STEEL_GRAY, opacity=0.78), run_time=0.12)

        self.at("map where tracers collect")
        self.play(FadeOut(arrows), run_time=0.35)
        map_p = build_map_panel(center=(-3.35, -0.55, 0), width=2.8, height=2.45,
                                title="map (schematic)", spot_opacity=0.0, bg_opacity=0.0)
        self.play(FadeIn(map_p.frame), FadeIn(map_p.label), run_time=0.35)
        self.add(map_p.bg_patch, map_p.spot_outer, map_p.spot_inner)
        self.play(
            map_p.spot_outer.animate.set_fill(opacity=0.32),
            map_p.spot_inner.animate.set_fill(opacity=0.82),
            map_p.bg_patch.animate.set_fill(opacity=0.22),
            run_time=1.0,
        )
        self.finish()


# ------------------------------------------------------------------ S03: High school tracer
class S03HsTracer(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tissue = build_tissue(center=(-3.6, -0.7, 0.0), scale=0.72, show_purple=True, show_label=True, seed=7)

        # Linked circular zoom window on one TEAL cell
        zoom_center = np.array([2.55, -0.35, 0.0])
        zoom_r = 2.48
        zoom_bg = Circle(radius=zoom_r, color=TEAL, stroke_width=4.2, fill_color="#121C27", fill_opacity=0.96).move_to(zoom_center)
        zoom_lbl = T("schematic", size=24, color=GREY).next_to(zoom_bg, DOWN, buff=0.14)

        # Connecting dashed lines from TEAL cluster to zoom circle
        c_link = tissue.busy_center
        conn1 = DashedLine(c_link + UP * 0.25, zoom_center + np.array([-zoom_r * 0.85, zoom_r * 0.52, 0]),
                           color=TEAL, stroke_width=2.4, dash_length=0.12)
        conn2 = DashedLine(c_link + DOWN * 0.25, zoom_center + np.array([-zoom_r * 0.85, -zoom_r * 0.52, 0]),
                           color=TEAL, stroke_width=2.4, dash_length=0.12)
        conn1.layout_ok = True
        conn2.layout_ok = True

        # Membrane gate across upper side of zoom cell
        mem_y = zoom_center[1] + 0.52
        mem_left = Line([zoom_center[0] - 2.38, mem_y, 0], [zoom_center[0] - 0.52, mem_y, 0],
                        color=STEEL_GRAY, stroke_width=7)
        mem_right = Line([zoom_center[0] + 0.52, mem_y, 0], [zoom_center[0] + 2.38, mem_y, 0],
                         color=STEEL_GRAY, stroke_width=7)
        gate_l = RoundedRectangle(corner_radius=0.06, width=0.2, height=0.52, color=STEEL_GRAY,
                                  fill_color=STEEL_GRAY, fill_opacity=0.75).move_to([zoom_center[0] - 0.45, mem_y, 0])
        gate_r = RoundedRectangle(corner_radius=0.06, width=0.2, height=0.52, color=STEEL_GRAY,
                                  fill_color=STEEL_GRAY, fill_opacity=0.75).move_to([zoom_center[0] + 0.45, mem_y, 0])
        mem_grp = VGroup(mem_left, mem_right, gate_l, gate_r)
        mem_lbl = T("cell membrane", size=22, color=TEXT).move_to([zoom_center[0] + 1.38, mem_y - 0.38, 0])

        self.add(badge, tissue)

        self.at("one tracer fdg")
        hop_badge(self, badge, 1, run_time=0.6)

        self.play(Create(conn1), Create(conn2), FadeIn(zoom_bg), FadeIn(mem_grp), FadeIn(mem_lbl), FadeIn(zoom_lbl), run_time=0.65)

        fdg = tracer_token(radius=0.22, show_f18=False).move_to([zoom_center[0] - 0.22, mem_y + 0.72, 0])
        fdg_lbl = T("FDG tracer", size=24, color=AMBER, weight=BOLD).move_to([zoom_center[0] - 1.25, mem_y + 2.28, 0])
        f18_lbl = T("¹⁸F", size=24, color=AMBER, weight=BOLD).next_to(fdg, UP, buff=0.14)

        self.play(FadeIn(fdg), FadeIn(fdg_lbl), run_time=0.45)

        self.at("fluorine 18")
        self.play(FadeIn(f18_lbl), run_time=0.35)

        gluc = glucose_token(radius=0.18).move_to([zoom_center[0] + 0.28, mem_y + 0.72, 0])
        gluc_lbl = T("glucose", size=24, color=TEXT).move_to([zoom_center[0] + 1.35, mem_y + 2.28, 0])

        self.at("like glucose")
        self.play(FadeIn(gluc), FadeIn(gluc_lbl), run_time=0.3)
        self.play(
            fdg.animate.move_to([zoom_center[0] - 0.52, zoom_center[1] - 0.32, 0]),
            gluc.animate.move_to([zoom_center[0] + 0.85, zoom_center[1] - 0.45, 0]),
            FadeOut(fdg_lbl), FadeOut(f18_lbl), FadeOut(gluc_lbl),
            run_time=1.35,
        )

        self.at("add a phosphate")
        clam = build_clamshell(center=[zoom_center[0] - 0.52, zoom_center[1] - 0.32, 0], color=STEEL_GRAY, scale=0.88)
        p_badge = phosphate_badge(radius=0.15).move_to([zoom_center[0] - 0.82, zoom_center[1] - 0.56, 0])
        p_lbl = T("phosphate (−)", size=24, color=ORANGE).move_to([zoom_center[0] - 0.35, zoom_center[1] - 1.18, 0])
        self.play(FadeIn(clam), run_time=0.35)
        self.play(
            clam.top.animate.shift(DOWN * 0.11),
            clam.bot.animate.shift(UP * 0.11),
            FadeIn(p_badge, scale=0.6),
            FadeIn(p_lbl),
            run_time=0.65,
        )
        fdg_badged = VGroup(fdg, p_badge)
        self.play(FadeOut(clam), FadeOut(p_lbl), run_time=0.35)

        self.at("helps keep it inside")
        # Badged FDG approaches gate and turns back (leaky barrier)
        self.play(fdg_badged.animate.move_to([zoom_center[0] - 0.05, mem_y - 0.32, 0]), run_time=0.65)
        self.play(fdg_badged.animate.move_to([zoom_center[0] - 0.72, zoom_center[1] - 0.65, 0]), run_time=0.65)

        self.at("unlike glucose")
        # Glucose splits into 3 smaller gray pieces that move off
        pieces = VGroup(*[
            Dot(radius=0.08, color=STEEL_GRAY).move_to(gluc.get_center())
            for _ in range(3)
        ])
        self.play(ReplacementTransform(gluc, pieces), run_time=0.3)
        self.play(
            pieces[0].animate.shift(RIGHT * 0.75 + DOWN * 0.55),
            pieces[1].animate.shift(RIGHT * 0.95 + UP * 0.15),
            pieces[2].animate.shift(RIGHT * 0.25 + DOWN * 0.85),
            run_time=1.0,
        )

        self.at("collects most in cells")
        # More unbadged FDG tokens enter straight through the gate center, settle into well-spaced slots,
        # and only gain their orange '−' phosphate badge once inside the cell.
        extra_zoom = VGroup()
        extra_badges = VGroup()
        z_anims = []
        p_anims = []
        rng = np.random.default_rng(33)
        slot_offsets = [
            np.array([-1.45, -0.55, 0.0]),
            np.array([-0.08, -1.12, 0.0]),
            np.array([-1.12, -1.38, 0.0]),
            np.array([0.42, -0.35, 0.0]),
        ]
        for off in slot_offsets:
            gate_top = np.array([zoom_center[0], mem_y + 0.72, 0.0])
            gate_mid = np.array([zoom_center[0], mem_y - 0.34, 0.0])
            tgt = zoom_center + off
            tok = tracer_token(radius=0.15, with_phosphate=False).move_to(gate_top)
            extra_zoom.add(tok)
            p_b = phosphate_badge(radius=0.085).move_to(tgt + np.array([-0.15 * 0.72, -0.15 * 0.48, 0.0]))
            extra_badges.add(p_b)
            z_anims.append(
                Succession(
                    tok.animate(run_time=0.38, rate_func=linear).move_to(gate_mid),
                    tok.animate(run_time=0.62, rate_func=smooth).move_to(tgt),
                )
            )
            p_anims.append(FadeIn(p_b, scale=0.6, run_time=0.25))

        busy_dots = VGroup(*[
            Dot(radius=0.08, color=AMBER).move_to(tissue.busy_center + np.array([rng.uniform(-0.48, 0.45), rng.uniform(-0.38, 0.42), 0]))
            for _ in range(7)
        ])
        quiet_dots = VGroup(*[
            Dot(radius=0.08, color=AMBER).move_to(tissue.quiet_center + np.array([rng.uniform(-0.38, 0.35), rng.uniform(-0.30, 0.32), 0]))
            for _ in range(2)
        ])
        self.add(extra_zoom)
        self.play(
            AnimationGroup(*z_anims, lag_ratio=0.22),
            LaggedStartMap(FadeIn, busy_dots, lag_ratio=0.12),
            LaggedStartMap(FadeIn, quiet_dots, lag_ratio=0.35),
        )
        self.play(AnimationGroup(*p_anims, lag_ratio=0.12))
        self.finish()


# ------------------------------------------------------------------ S04: High school detector ring
class S04HsRing(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        center = np.array([0.45, -0.15, 0.0])
        tissue = build_tissue(center=center, scale=0.88, show_purple=True, show_label=False, seed=7)
        ring = build_detector_ring(center=center, radius=2.78, n_segs=24)
        ring_lbl = T("detector ring (schematic)", size=24, color=TEXT).next_to(ring, DOWN, buff=0.18)

        # Pre-collected AMBER tag dots inside busy cluster
        tag_pts = [
            tissue.busy_center + np.array([-0.22, 0.18, 0.0]),
            tissue.busy_center + np.array([0.28, -0.20, 0.0]),
            tissue.busy_center + np.array([0.06, 0.36, 0.0]),
            tissue.busy_center + np.array([-0.30, -0.24, 0.0]),
        ]
        tag_dots = VGroup(*[Dot(p, radius=0.095, color=AMBER) for p in tag_pts])
        quiet_tag = Dot(tissue.quiet_center + np.array([0.1, 0.08, 0.0]), radius=0.085, color=AMBER)

        self.add(badge, tissue, tag_dots, quiet_tag)
        self.play(Create(ring), FadeIn(ring_lbl), run_time=0.85)

        def seg_index_for(angle):
            a = angle % TAU
            return int(np.floor(a / (TAU / 24))) % 24

        def ring_hit(origin, angle):
            # Ray-circle intersection from origin inside ring to radius
            d = np.array([np.cos(angle), np.sin(angle), 0.0])
            o = origin - center
            b = float(np.dot(o, d))
            c = float(np.dot(o, o) - (ring.radius - 0.16) ** 2)
            t = -b + np.sqrt(max(b * b - c, 0.0))
            return origin + t * d

        # Event 1: detailed slow explanation
        p0 = tag_pts[0]
        ann_pt = p0 + np.array([0.68, -0.26, 0.0])

        self.at("emits a positron")
        pos = VGroup(
            Dot(p0, radius=0.13, color=MAGENTA),
            T("+", size=22, color=BG, weight=BOLD).scale(0.65).move_to(p0),
        )
        pos[1].layout_ok = True
        pos_lbl = T("positron (+)", size=24, color=MAGENTA, weight=BOLD).move_to([center[0] + 4.10, center[1] + 1.48, 0])
        pos_line = DashedLine(p0, ann_pt, color=MAGENTA, stroke_width=2.6, dash_length=0.08)
        pos_line.layout_ok = True
        pos_leader = always_redraw(
            lambda: Line(
                pos_lbl.get_left() + LEFT * 0.12,
                pos.get_center() + np.array([0.16, 0.06, 0.0]),
                color=MAGENTA, stroke_width=2.2,
            )
        )
        pos_leader.layout_ok = True
        self.play(FadeIn(pos), FadeIn(pos_lbl), FadeIn(pos_leader), run_time=0.35)
        self.play(pos.animate.move_to(ann_pt), Create(pos_line), rate_func=linear, run_time=3.5)

        self.at("meets an electron")
        elec_start = ann_pt + np.array([0.62, -0.42, 0.0])
        elec = VGroup(
            Dot(elec_start, radius=0.13, color=WHITE),
            T("−", size=22, color=BG, weight=BOLD).scale(0.65).move_to(elec_start),
        )
        elec[1].layout_ok = True
        pos_leader.clear_updaters()
        self.play(FadeOut(pos_lbl), FadeOut(pos_leader), FadeIn(elec), run_time=0.3)
        self.play(elec.animate.move_to(ann_pt), run_time=0.95)
        flash = Circle(radius=0.28, color=WHITE, stroke_width=0, fill_opacity=0.95).move_to(ann_pt)
        self.play(FadeOut(pos), FadeOut(elec), FadeOut(pos_line), FadeIn(flash), run_time=0.2)
        self.play(flash.animate.scale(2.0).set_fill(opacity=0.0), run_time=0.35)
        self.remove(flash)

        # Two nearly opposite gamma rays (e.g. 28 deg and 206 deg)
        ang1, ang2 = 0.48, 0.48 + PI - 0.06
        h1, h2 = ring_hit(ann_pt, ang1), ring_hit(ann_pt, ang2)
        s1, s2 = seg_index_for(np.arctan2(h1[1] - center[1], h1[0] - center[0])), seg_index_for(np.arctan2(h2[1] - center[1], h2[0] - center[0]))

        self.at("two nearly opposite")
        arr1 = Arrow(ann_pt, h1, buff=0.02, color=CYAN, stroke_width=4.8, max_tip_length_to_length_ratio=0.08)
        arr2 = Arrow(ann_pt, h2, buff=0.02, color=CYAN, stroke_width=4.8, max_tip_length_to_length_ratio=0.08)
        gamma_lbl = T("gamma rays", size=24, color=CYAN, weight=BOLD).move_to([center[0] + 4.05, center[1] + 0.95, 0])
        self.play(Create(arr1), Create(arr2), FadeIn(gamma_lbl), run_time=0.85)

        self.at("catches both at once")
        self.play(
            ring[s1].animate.set_fill(WHITE, opacity=1.0),
            ring[s2].animate.set_fill(WHITE, opacity=1.0),
            run_time=0.25,
        )
        line1 = DashedLine(h1, h2, color=CYAN, stroke_width=3.2, dash_length=0.14)
        line1.layout_ok = True
        pair_lbl = T("paired hits", size=24, color=CYAN).move_to([center[0] - 3.98, center[1] - 0.52, 0])
        self.play(
            FadeOut(arr1), FadeOut(arr2), FadeOut(gamma_lbl),
            Create(line1), FadeIn(pair_lbl),
            ring[s1].animate.set_fill(STEEL_GRAY, opacity=0.82),
            ring[s2].animate.set_fill(STEEL_GRAY, opacity=0.82),
            run_time=0.55,
        )

        # Three more decay events firing sequentially from different spots inside TEAL cluster
        self.at("lies near the line")
        more_events = [
            (tag_pts[1] + np.array([-0.15, 0.22, 0]), 1.65, 1.65 + PI + 0.05),
            (tag_pts[2] + np.array([0.18, -0.14, 0]), 2.38, 2.38 + PI - 0.05),
            (tag_pts[3] + np.array([0.12, 0.16, 0]), 0.98, 0.98 + PI + 0.04),
        ]
        for pt, a1, a2 in more_events:
            p1, p2 = ring_hit(pt, a1), ring_hit(pt, a2)
            i1 = seg_index_for(np.arctan2(p1[1] - center[1], p1[0] - center[0]))
            i2 = seg_index_for(np.arctan2(p2[1] - center[1], p2[0] - center[0]))
            ln = DashedLine(p1, p2, color=CYAN, stroke_width=2.5, dash_length=0.14).set_opacity(0.85)
            ln.layout_ok = True
            self.play(
                ring[i1].animate.set_fill(WHITE, opacity=1.0),
                ring[i2].animate.set_fill(WHITE, opacity=1.0),
                Create(ln),
                run_time=0.35,
            )
            self.play(
                ring[i1].animate.set_fill(STEEL_GRAY, opacity=0.82),
                ring[i2].animate.set_fill(STEEL_GRAY, opacity=0.82),
                run_time=0.22,
            )
        self.finish()


# ------------------------------------------------------------------ S05: High school uses
def _scan_tile(center, label_text, kind):
    c0 = np.array(center, dtype=float)
    box = RoundedRectangle(corner_radius=0.16, width=1.95, height=1.75,
                           stroke_color=STEEL_GRAY, stroke_width=2.8, fill_color="#0F151D", fill_opacity=0.96).move_to(c0)
    if kind == "oncologist":
        art = VGroup(
            Circle(radius=0.42, color=AMBER, stroke_width=0, fill_opacity=0.28).move_to(c0 + np.array([0.2, 0.14, 0])),
            Circle(radius=0.24, color=AMBER, stroke_width=0, fill_opacity=0.88).move_to(c0 + np.array([0.2, 0.14, 0])),
        )
    elif kind == "neurologist":
        art = VGroup(
            Ellipse(width=1.25, height=0.92, color=STEEL_GRAY, stroke_width=2.2).move_to(c0),
            Ellipse(width=0.92, height=0.64, color=AMBER, stroke_width=2.4, fill_opacity=0.20).move_to(c0),
            Ellipse(width=0.52, height=0.36, color=AMBER, stroke_width=2.6, fill_opacity=0.55).move_to(c0 + RIGHT * 0.1),
        )
    else:
        pill = RoundedRectangle(corner_radius=0.16, width=0.62, height=0.30,
                                stroke_color=TEXT, stroke_width=2.0, fill_color=STEEL_GRAY, fill_opacity=0.8).move_to(c0 + DOWN * 0.42)
        target = Circle(radius=0.28, color=AMBER, stroke_width=0, fill_opacity=0.42).move_to(c0 + UP * 0.22)
        art = VGroup(target, pill)
    lbl = T(label_text, size=24, color=TEXT, weight=BOLD).next_to(box, DOWN, buff=0.16)
    g = VGroup(box, art, lbl)
    g.box = box
    return g


class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        center = np.array([-3.35, -0.35, 0.0])
        tissue = build_tissue(center=center, scale=0.64, show_purple=True, show_label=False, seed=7)
        ring = build_detector_ring(center=center, radius=2.05, n_segs=20)
        scope = T("schematic", size=24, color=GREY).move_to([2.4, -2.15, 0])

        t1 = _scan_tile([0.4, 0.05, 0], "oncologist", "oncologist")
        t2 = _scan_tile([2.75, 0.05, 0], "neurologist", "neurologist")
        t3 = _scan_tile([5.1, 0.05, 0], "pharmacologist", "pharmacologist")

        self.add(badge, tissue, ring, scope)

        self.at("oncologists")
        self.play(FadeIn(t1, scale=0.85), run_time=0.4)
        self.play(t1.animate.scale(1.06), rate_func=there_and_back, run_time=0.35)

        self.at("neurologists")
        self.play(FadeIn(t2, scale=0.85), run_time=0.4)
        self.play(t2.animate.scale(1.06), rate_func=there_and_back, run_time=0.35)

        self.at("pharmacologists")
        self.play(FadeIn(t3, scale=0.85), run_time=0.4)
        self.play(t3.animate.scale(1.06), rate_func=there_and_back, run_time=0.35)

        self.wait(0.8)
        self.play(FadeOut(t1), FadeOut(t2), FadeOut(t3), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S06: College readout
class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        t_center = np.array([-3.35, -0.35, 0.0])
        tissue = build_tissue(center=t_center, scale=0.68, show_purple=True, show_label=False, seed=7)
        ring = build_detector_ring(center=t_center, radius=2.12, n_segs=20)

        # Quick dashed CYAN lines across tissue inside ring
        lines = VGroup(
            DashedLine(t_center + np.array([-1.8, -0.8, 0]), t_center + np.array([1.85, 0.72, 0]), color=CYAN, stroke_width=2.3),
            DashedLine(t_center + np.array([-0.5, 1.9, 0]), t_center + np.array([1.2, -1.6, 0]), color=CYAN, stroke_width=2.3),
            DashedLine(t_center + np.array([1.5, 1.35, 0]), t_center + np.array([-1.2, -1.5, 0]), color=CYAN, stroke_width=2.3),
        )
        for ln in lines:
            ln.layout_ok = True

        map_p = build_map_panel(center=(1.15, 0.0, 0), width=2.95, height=2.65,
                                title="estimated tracer map (schematic)", spot_opacity=0.0, bg_opacity=0.0)
        spot_ring = Circle(radius=0.54, color=TEAL, stroke_width=3.2).move_to(map_p.spot_center)
        spot_lbl = T("spot", size=24, color=TEAL, weight=BOLD).move_to([map_p.spot_center[0], map_p.frame.get_top()[1] + 0.24, 0])
        bg_ring = RoundedRectangle(corner_radius=0.14, width=0.88, height=0.76, color=PURPLE, stroke_width=3.2).move_to(map_p.bg_center)
        bg_lbl = T("background", size=22, color=PURPLE, weight=BOLD).move_to([map_p.bg_center[0] + 0.14, map_p.bg_ring_y if hasattr(map_p, "bg_ring_y") else map_p.bg_center[1] - 0.56, 0])

        # Plain dim-to-bright AMBER color bar (no numbers)
        bar_h = 2.35
        bar_slices = VGroup()
        n_sl = 16
        for i in range(n_sl):
            frac = (i + 1) / n_sl
            r = Rectangle(width=0.34, height=bar_h / n_sl, stroke_width=0, fill_color=AMBER, fill_opacity=0.08 + 0.90 * frac)
            bar_slices.add(r)
        bar_slices.arrange(UP, buff=0).move_to([3.55, 0.0, 0])
        bar_border = SurroundingRectangle(bar_slices, color=STEEL_GRAY, stroke_width=2.0, buff=0.0)
        hi_lbl = T("more", size=22, color=TEXT).next_to(bar_border, UP, buff=0.1)
        lo_lbl = T("less", size=22, color=TEXT).next_to(bar_border, DOWN, buff=0.1)
        cbar = VGroup(bar_slices, bar_border, hi_lbl, lo_lbl)

        self.add(badge, tissue, ring)

        self.at("a computer combines")
        hop_badge(self, badge, 2, run_time=0.6)
        self.play(Create(lines), run_time=0.6)

        self.at("estimate where tracer")
        self.play(
            FadeOut(lines),
            FadeIn(map_p.frame), FadeIn(map_p.label),
            run_time=0.45,
        )
        self.add(map_p.bg_patch, map_p.spot_outer, map_p.spot_inner)
        self.play(
            map_p.spot_outer.animate.set_fill(opacity=0.30),
            map_p.spot_inner.animate.set_fill(opacity=0.72),
            map_p.bg_patch.animate.set_fill(opacity=0.22),
            Create(spot_ring), FadeIn(spot_lbl),
            Create(bg_ring), FadeIn(bg_lbl),
            run_time=0.9,
        )

        self.at("brighter color")
        self.play(FadeIn(cbar), run_time=0.55)

        self.at("a larger dose")
        dose_arr = Arrow([4.55, -0.75, 0], [4.55, 0.85, 0], color=AMBER, stroke_width=5.5, buff=0)
        dose_lbl = T("dose", size=24, color=AMBER, weight=BOLD).next_to(dose_arr, RIGHT, buff=0.14)
        eq_note = T("schematic: equal scaling", size=24, color=TEXT).move_to([1.15, 2.28, 0])
        self.play(GrowArrow(dose_arr), FadeIn(dose_lbl), FadeIn(eq_note), run_time=0.55)
        self.play(
            map_p.spot_inner.animate.set_fill(opacity=0.98),
            map_p.spot_outer.animate.set_fill(opacity=0.52),
            map_p.bg_patch.animate.set_fill(opacity=0.46),
            run_time=1.0,
        )

        self.at("divide spot signal")
        # Clear dose illustration before showing the formula
        self.play(FadeOut(dose_arr), FadeOut(dose_lbl), FadeOut(eq_note), FadeOut(cbar), run_time=0.4)
        num_t = T("spot signal", size=26, color=TEAL, weight=BOLD)
        den_t = T("background signal", size=26, color=PURPLE, weight=BOLD)
        frac_line = Line(LEFT * 1.48, RIGHT * 1.48, color=TEXT, stroke_width=3.5)
        formula = VGroup(num_t, frac_line, den_t).arrange(DOWN, buff=0.16).move_to([4.72, 0.05, 0])
        self.play(FadeIn(num_t), Create(frac_line), FadeIn(den_t), run_time=0.75)

        self.at("scales both equally")
        self.play(formula.animate.scale(1.06), rate_func=there_and_back, run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S07–S09: shared bars helper
def build_predict_bars(values=(60, 20, 120, 40), visible=True):
    """Four computed bars on one shared linear axis (0..135 -> height 0..3.6).
    Returns dict-like VGroup with .axis, .bars, .vals, .names, .h1, .h2, .scope.
    """
    y0 = -1.65
    max_val = 135.0
    max_h = 3.55
    scale_y = max_h / max_val
    axis = Line([-5.15, y0, 0], [5.15, y0, 0], color=STEEL_GRAY, stroke_width=3.2)

    xs = [-3.35, -1.65, 1.65, 3.35]
    colors = [TEAL, PURPLE, TEAL, PURPLE]
    names = ["spot", "background", "spot", "background"]

    bars = VGroup()
    vals = VGroup()
    n_labels = VGroup()
    for x, v, col, nm in zip(xs, values, colors, names):
        h = max(v * scale_y, 0.02) if visible else 0.02
        b = Rectangle(width=1.15, height=h, stroke_color=col, stroke_width=2.5,
                      fill_color=col, fill_opacity=0.85)
        b.move_to([x, y0 + h / 2, 0])
        vt = M(f"{v}", size=30, color=TEXT).move_to([x, y0 + h + 0.30, 0])
        nt = T(nm, size=24, color=col, weight=BOLD).move_to([x, y0 - 0.36, 0])
        bars.add(b)
        vals.add(vt)
        n_labels.add(nt)

    h1 = T("Scan 1", size=34, color=TEXT, weight=BOLD).move_to([-2.5, 2.38, 0])
    h2 = T("Scan 2", size=34, color=TEXT, weight=BOLD).move_to([2.5, 2.38, 0])
    scope = scope_tag("schematic")

    g = VGroup(axis, h1, h2, n_labels, scope)
    if visible:
        g.add(bars, vals)
    g.axis = axis
    g.bars = bars
    g.vals = vals
    g.n_labels = n_labels
    g.h1, g.h2 = h1, h2
    g.scope = scope
    g.xs = xs
    g.y0 = y0
    g.scale_y = scale_y
    return g


# ------------------------------------------------------------------ S07: College predict
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        B = build_predict_bars(values=(60, 20, 120, 40), visible=False)

        self.add(badge, B.axis, B.scope)

        def grow_bar(idx, target_v, run_time=0.8):
            tr = ValueTracker(0.0)
            x = B.xs[idx]
            col = TEAL if idx in (0, 2) else PURPLE
            bar = always_redraw(lambda: Rectangle(
                width=1.15, height=max(tr.get_value() * B.scale_y, 0.02),
                stroke_color=col, stroke_width=2.5, fill_color=col, fill_opacity=0.85,
            ).move_to([x, B.y0 + max(tr.get_value() * B.scale_y, 0.02) / 2, 0]))
            num = always_redraw(lambda: M(f"{tr.get_value():.0f}", size=30, color=TEXT).move_to(
                [x, B.y0 + max(tr.get_value() * B.scale_y, 0.02) + 0.30, 0]
            ))
            self.add(bar, num, B.n_labels[idx])
            self.play(tr.animate.set_value(target_v), run_time=run_time, rate_func=smooth)
            return bar, num

        self.at("scan 1")
        self.play(FadeIn(B.h1), run_time=0.3)

        self.at("60 signal")
        grow_bar(0, 60, run_time=0.75)

        self.at("20 in background")
        grow_bar(1, 20, run_time=0.6)

        self.at("scan 2")
        self.play(FadeIn(B.h2), run_time=0.3)

        self.at("120")
        grow_bar(2, 120, run_time=0.8)

        self.at("40")
        grow_bar(3, 40, run_time=0.6)

        self.at("did the spot")
        q = question_card("More signal relative to background?", y=-2.95, color=GOLD, size=30)
        self.play(FadeIn(q, shift=UP * 0.12), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ S08: PredictPause
class S08Pause(PredictPause):
    QUESTION = "More signal relative to background?"
    CARD = {"y": -2.95, "size": 30}
    RING_AT = (5.85, -2.05, 0)
    SECONDS = 4.5

    def backdrop(self):
        return VGroup(level_badge(2), build_predict_bars(values=(60, 20, 120, 40), visible=True))


# ------------------------------------------------------------------ S09: College answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        B = build_predict_bars(values=(60, 20, 120, 40), visible=True)
        q_old = question_card("More signal relative to background?", y=-2.95, color=GOLD, size=30)
        q_new = T("No", size=44, color=GOLD, weight=BOLD).move_to([-0.5, -2.95, 0])

        self.add(badge, B, q_old)
        # audio/words.json transcribed "No." as "Now," at 0.0 s — flip immediately on scene start
        self.play(swap(q_old, q_new, run_time=0.55))

        e1_60 = M("60", size=34, color=TEAL, weight=BOLD)
        e1_sl = M("/", size=34, color=TEXT)
        e1_20 = M("20", size=34, color=PURPLE, weight=BOLD)
        e1_eq = M("= 3", size=34, color=TEXT)
        eq1 = VGroup(e1_60, e1_sl, e1_20, e1_eq).arrange(RIGHT, buff=0.18).move_to([-2.5, 0.15, 0])

        e2_120 = M("120", size=34, color=TEAL, weight=BOLD)
        e2_sl = M("/", size=34, color=TEXT)
        e2_40 = M("40", size=34, color=PURPLE, weight=BOLD)
        e2_eq = M("= 3", size=34, color=TEXT)
        eq2 = VGroup(e2_120, e2_sl, e2_40, e2_eq).arrange(RIGHT, buff=0.18).move_to([2.5, 0.15, 0])

        self.at("60 divided by 20")
        self.play(
            FadeOut(B.axis), FadeOut(B.n_labels),
            ReplacementTransform(VGroup(B.bars[0], B.bars[1], B.vals[0], B.vals[1]), eq1),
            run_time=0.75,
        )

        self.at("120 divided by 40")
        self.play(
            ReplacementTransform(VGroup(B.bars[2], B.bars[3], B.vals[2], B.vals[3]), eq2),
            run_time=0.75,
        )

        self.at("a larger dose")
        # Two separate "×2?" curved arrows linking 60 -> 120 (above) and 20 -> 40 (below)
        arc_top = CurvedArrow(
            e1_60.get_top() + UP * 0.12,
            e2_120.get_top() + UP * 0.12,
            angle=-0.42, color=AMBER, stroke_width=3.2,
        )
        x2_top = M("×2?", size=28, color=AMBER).next_to(arc_top, UP, buff=0.10)
        arc_bot = CurvedArrow(
            e1_20.get_bottom() + DOWN * 0.12,
            e2_40.get_bottom() + DOWN * 0.12,
            angle=0.42, color=AMBER, stroke_width=3.2,
        )
        x2_bot = M("×2?", size=28, color=AMBER).next_to(arc_bot, DOWN, buff=0.10)
        self.play(Create(arc_top), FadeIn(x2_top), Create(arc_bot), FadeIn(x2_bot), run_time=0.75)

        self.at("three times its background")
        same_lbl = T("Same relative signal", size=32, color=TEAL, weight=BOLD).move_to([0.0, -1.72, 0])
        self.play(FadeIn(same_lbl, shift=UP * 0.1), run_time=0.5)

        self.at("absolute activity remains")
        unc_lbl = T("Absolute activity uncertain", size=30, color=TEXT).move_to([0.0, -2.28, 0])
        self.play(FadeIn(unc_lbl, shift=UP * 0.1), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S10: Graduate controls
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        map_main = build_map_panel(center=(-2.3, -0.25, 0), width=3.1, height=2.65,
                                   title="FDG map (schematic)", spot_opacity=0.92, bg_opacity=0.18)
        self.add(badge, map_main)

        self.at("bright fdg spots")
        hop_badge(self, badge, 3, run_time=0.6)

        self.at("inflamed tissue")
        map_inf = build_map_panel(center=(2.45, -0.25, 0), width=3.1, height=2.65,
                                  title="inflamed tissue (schematic)", spot_opacity=0.0, bg_opacity=0.18)
        self.play(FadeIn(map_inf.frame), FadeIn(map_inf.label), run_time=0.35)
        self.add(map_inf.bg_patch, map_inf.spot_outer, map_inf.spot_inner)
        self.play(
            map_inf.spot_outer.animate.set_fill(opacity=0.32),
            map_inf.spot_inner.animate.set_fill(opacity=0.88),
            run_time=0.75,
        )

        self.at("other tracers bind")
        self.play(FadeOut(map_main), FadeOut(map_inf), run_time=0.4)

        # Split receptor view: left unblocked, right blocked
        div = DashedLine([0.0, 2.05, 0], [0.0, -3.2, 0], color=STEEL_GRAY, stroke_width=2.0)
        head_u = T("unblocked", size=30, color=TEXT, weight=BOLD).move_to([-3.25, 1.54, 0])
        head_b = T("blocked", size=30, color=TEXT, weight=BOLD).move_to([3.25, 1.54, 0])

        # Membranes with 2 cup-shaped receptor sites each
        mem_u = Line([-5.55, 0.05, 0], [-0.95, 0.05, 0], color=STEEL_GRAY, stroke_width=6)
        cups_u = VGroup(build_cup([-4.05, 0.05, 0]), build_cup([-2.45, 0.05, 0]))
        mem_b = Line([0.95, 0.05, 0], [5.55, 0.05, 0], color=STEEL_GRAY, stroke_width=6)
        cups_b = VGroup(build_cup([2.45, 0.05, 0]), build_cup([4.05, 0.05, 0]))

        # Matching small signal indicators below each side
        tile_u = RoundedRectangle(corner_radius=0.14, width=1.45, height=0.82,
                                  stroke_color=STEEL_GRAY, stroke_width=2.2, fill_color="#0D1218", fill_opacity=0.95).move_to([-3.25, -1.05, 0])
        sig_u = Circle(radius=0.28, color=AMBER, stroke_width=0, fill_opacity=0.9).move_to(tile_u)
        tile_b = RoundedRectangle(corner_radius=0.14, width=1.45, height=0.82,
                                  stroke_color=STEEL_GRAY, stroke_width=2.2, fill_color="#0D1218", fill_opacity=0.95).move_to([3.25, -1.05, 0])
        sig_b = Circle(radius=0.28, color=AMBER, stroke_width=0, fill_opacity=0.9).move_to(tile_b)

        self.play(
            Create(div), FadeIn(head_u), FadeIn(mem_u), FadeIn(cups_u), FadeIn(tile_u),
            run_time=0.55,
        )
        # Unblocked tracers settle into cups
        t_u1 = tracer_token(radius=0.16).move_to([-4.05, 0.98, 0])
        t_u2 = tracer_token(radius=0.16).move_to([-2.45, 0.98, 0])
        self.play(FadeIn(t_u1), FadeIn(t_u2), run_time=0.25)
        self.play(
            t_u1.animate.move_to([-4.05, 0.25, 0]),
            t_u2.animate.move_to([-2.45, 0.25, 0]),
            FadeIn(sig_u),
            run_time=0.8,
        )

        self.at("a blocking control")
        self.play(FadeIn(head_b), FadeIn(mem_b), FadeIn(cups_b), FadeIn(tile_b), run_time=0.45)
        untag1 = glucose_token(radius=0.16).move_to([2.45, 0.98, 0])
        untag2 = glucose_token(radius=0.16).move_to([4.05, 0.98, 0])
        self.play(FadeIn(untag1), FadeIn(untag2), run_time=0.25)
        self.play(
            untag1.animate.move_to([2.45, 0.25, 0]),
            untag2.animate.move_to([4.05, 0.25, 0]),
            run_time=0.75,
        )

        self.at("specific signal should drop")
        t_b1 = tracer_token(radius=0.16).move_to([2.45, 1.02, 0])
        t_b2 = tracer_token(radius=0.16).move_to([4.05, 1.02, 0])
        drop_lbl = T("expected: signal drops", size=24, color=TEXT).next_to(tile_b, DOWN, buff=0.16)
        self.add(sig_b)
        sig_b.set_fill(opacity=0.22)
        self.play(FadeIn(t_b1), FadeIn(t_b2), run_time=0.2)
        self.play(
            t_b1.animate.move_to([1.75, 0.92, 0]),
            t_b2.animate.move_to([4.75, 0.92, 0]),
            FadeIn(drop_lbl),
            run_time=0.75,
        )

        self.at("incomplete blocking")
        # Align directly under the right cup (t_b2 at x = 4.05) with generous gap from left label
        inc_lbl = T("incomplete\nblocking", size=24, color=AMBER).move_to([4.45, -2.18, 0])
        self.play(
            FadeOut(drop_lbl),
            untag2.animate.shift(UP * 0.85 + RIGHT * 0.55).set_opacity(0.35),
            t_b2.animate.move_to([4.05, 0.25, 0]),
            sig_b.animate.set_fill(opacity=0.55),
            FadeIn(inc_lbl),
            run_time=0.65,
        )

        self.at("other binding")
        # Align directly under the membrane-stuck tracer (t_b1 at x = 1.35)
        oth_lbl = T("other\nbinding", size=24, color=AMBER).move_to([1.65, -2.18, 0])
        warn_lbl = T("Check blocking and binding", size=28, color=WARN_RED, weight=BOLD).move_to([0.0, -3.05, 0])
        self.play(
            t_b1.animate.move_to([1.35, 0.24, 0]),
            FadeIn(oth_lbl),
            FadeIn(warn_lbl),
            run_time=0.65,
        )
        self.finish()


# ------------------------------------------------------------------ S11: Graduate limits
class S11GradLimits(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tissue = build_tissue(center=(-2.65, -0.25, 0.0), scale=0.84, show_purple=True, show_label=False, seed=7)
        map_p = build_map_panel(center=(2.65, -0.25, 0), width=3.1, height=2.65,
                                title="signal map (schematic)", spot_opacity=0.0, bg_opacity=0.14)
        self.add(badge, tissue, map_p.frame, map_p.label, map_p.bg_patch, map_p.spot_outer, map_p.spot_inner)

        self.at("may miss tissue")
        rest_lbl = T("at rest", size=26, color=TEXT).move_to([2.65, 1.48, 0])
        self.play(
            map_p.spot_inner.animate.set_fill(opacity=0.14),
            map_p.spot_outer.animate.set_fill(opacity=0.08),
            FadeIn(rest_lbl),
            run_time=0.65,
        )

        self.at("become detectable")
        act_lbl = T("active", size=26, color=AMBER, weight=BOLD).move_to([2.65, 1.48, 0])
        neq_lbl = T("Dim signal ≠ absent tissue", size=30, color=TEXT, weight=BOLD).move_to([0.0, -2.55, 0])
        self.play(
            swap(rest_lbl, act_lbl, run_time=0.45),
            map_p.spot_inner.animate.set_fill(opacity=0.92),
            map_p.spot_outer.animate.set_fill(opacity=0.35),
            FadeIn(neq_lbl),
            run_time=0.95,
        )

        self.at("pet measures a chemical")
        # Clear activation illustration, leave single chemical signal tile
        chem_tile = build_map_panel(center=(-2.25, -0.15, 0), width=2.8, height=2.45,
                                    title="chemical signal", spot_opacity=0.88, bg_opacity=0.16)
        self.play(
            FadeOut(tissue), FadeOut(map_p), FadeOut(act_lbl), FadeOut(neq_lbl),
            FadeIn(chem_tile),
            run_time=0.75,
        )

        self.at("cannot establish")
        hb_lbl = T("Health benefit?", size=34, color=TEXT, weight=BOLD).move_to([2.55, 0.25, 0])
        q_chip = chip("?", color=GOLD, size=42, pad=0.22, fill_opacity=0.20).next_to(hb_lbl, LEFT, buff=0.32)
        sub_lbl = T("Needs other evidence", size=28, color=GOLD).next_to(hb_lbl, DOWN, buff=0.35)
        self.play(FadeIn(q_chip, scale=0.75), FadeIn(hb_lbl), FadeIn(sub_lbl), run_time=0.65)
        self.finish()


# ------------------------------------------------------------------ S12: Graduate enabled
def _enabled_tile(center, label_text, kind):
    c0 = np.array(center, dtype=float)
    box = RoundedRectangle(corner_radius=0.16, width=2.05, height=1.82,
                           stroke_color=STEEL_GRAY, stroke_width=2.8, fill_color="#0F151D", fill_opacity=0.96).move_to(c0)
    if kind == "petct":
        grid = VGroup(*[
            Line(c0 + np.array([x, -0.58, 0]), c0 + np.array([x, 0.58, 0]), color=STEEL_GRAY, stroke_width=1.4).set_opacity(0.55)
            for x in (-0.42, 0.0, 0.42)
        ] + [
            Line(c0 + np.array([-0.62, y, 0]), c0 + np.array([0.62, y, 0]), color=STEEL_GRAY, stroke_width=1.4).set_opacity(0.55)
            for y in (-0.36, 0.0, 0.36)
        ])
        ring = Circle(radius=0.62, color=STEEL_GRAY, stroke_width=5.0).move_to(c0)
        spot = Circle(radius=0.24, color=AMBER, stroke_width=0, fill_opacity=0.82).move_to(c0 + np.array([0.16, 0.14, 0]))
        art = VGroup(grid, spot, ring)
    elif kind == "brownfat":
        tile = RoundedRectangle(corner_radius=0.10, width=0.72, height=0.85,
                                stroke_color=STEEL_GRAY, stroke_width=2.0, fill_color="#0A0E14", fill_opacity=1.0).move_to(c0 + LEFT * 0.42)
        spot = Circle(radius=0.20, color=AMBER, stroke_width=0, fill_opacity=0.86).move_to(tile)
        cells = VGroup(
            Circle(radius=0.18, color=STEEL_GRAY, stroke_width=2.2).move_to(c0 + np.array([0.38, 0.22, 0])),
            Circle(radius=0.17, color=STEEL_GRAY, stroke_width=2.2).move_to(c0 + np.array([0.52, -0.18, 0])),
            Circle(radius=0.16, color=STEEL_GRAY, stroke_width=2.2).move_to(c0 + np.array([0.18, -0.22, 0])),
        )
        art = VGroup(tile, spot, cells)
    else:
        tile = RoundedRectangle(corner_radius=0.10, width=0.72, height=0.85,
                                stroke_color=STEEL_GRAY, stroke_width=2.0, fill_color="#0A0E14", fill_opacity=1.0).move_to(c0 + LEFT * 0.42)
        spot = Circle(radius=0.20, color=AMBER, stroke_width=0, fill_opacity=0.82).move_to(tile)
        plaques = VGroup(
            Dot(c0 + np.array([0.28, 0.24, 0]), radius=0.12, color=STEEL_GRAY),
            Dot(c0 + np.array([0.55, 0.02, 0]), radius=0.14, color=STEEL_GRAY),
            Dot(c0 + np.array([0.28, -0.28, 0]), radius=0.11, color=STEEL_GRAY),
        )
        art = VGroup(tile, spot, plaques)
    lbl = T(label_text, size=22, color=TEXT, weight=BOLD).next_to(box, DOWN, buff=0.16)
    return VGroup(box, art, lbl)


class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        center = np.array([-3.55, -0.35, 0.0])
        tissue = build_tissue(center=center, scale=0.60, show_purple=True, show_label=False, seed=7)
        ring = build_detector_ring(center=center, radius=1.95, n_segs=20)
        scope = T("schematic", size=24, color=GREY).move_to([2.6, -2.15, 0])

        t1 = _enabled_tile([0.22, 0.05, 0], "PET-CT scans", "petct")
        t2 = _enabled_tile([2.72, 0.05, 0], "active brown fat", "brownfat")
        t3 = _enabled_tile([5.22, 0.05, 0], "amyloid plaques", "plaques")

        self.add(badge, tissue, ring, scope)

        self.at("hybrid")
        self.play(FadeIn(t1, scale=0.85), run_time=0.45)

        self.at("active brown fat")
        self.play(FadeIn(t2, scale=0.85), run_time=0.45)

        self.at("amyloid plaques")
        self.play(FadeIn(t3, scale=0.85), run_time=0.45)

        self.wait(0.6)
        self.play(FadeOut(t1), FadeOut(t2), FadeOut(t3), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S13: Close
class S13Close(SpokenScene):
    def construct(self):
        lad = HopLadder(
            [dict(level=lv) for lv in LEVEL_NAMES],
            here=3,
            x=-5.75,
            y_bottom=-2.45,
            spacing=1.32,
            text_w=5.0,
            hex_h=0.68,
            level_size=22,
            title_size=24,
            note_size=22,
        )
        t_center = np.array([1.75, 0.25, 0.0])
        tissue = build_tissue(center=t_center, scale=0.48, show_purple=True, show_label=False, seed=7)
        ring = build_detector_ring(center=t_center, radius=1.52, n_segs=20)
        parts = make_drifting_particles(
            tissue.busy_center, n=10, spread_x=0.38, spread_y=0.30, color=AMBER, radius=0.05, seed=41, speed=0.20
        )
        map_p = build_map_panel(center=(4.95, 0.25, 0), width=2.15, height=1.88,
                                title="map (schematic)", spot_opacity=0.85, bg_opacity=0.18)

        # Start with mini badge visually expanding into full HopLadder
        mini = level_badge(3)
        self.add(mini, tissue, ring, parts, map_p)
        self.play(ReplacementTransform(mini, lad), run_time=0.55)

        self.at("pet")
        self.play(FadeIn(lad.fill(0, "Follow a radioactive tag")), run_time=0.4)

        self.at("radioactive")
        self.play(FadeIn(lad.fill(1, "Paired rays build a map")), run_time=0.4)

        self.at("from")
        self.play(FadeIn(lad.fill(2, "Compare hotspots to\nnearby background")), run_time=0.4)

        self.at("the")
        self.play(FadeIn(lad.fill(3, "Controls test what\nsignals mean")), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S14: End card
class S14End(EndCard):
    LINE = "PET maps radioactive tracers from outside the tissue to infer the chemistry inside."
