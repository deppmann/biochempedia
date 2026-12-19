"""
In Situ Hybridization — STEMhop Ladder Film (method-in-situ-hybridization-ladder)

COLOUR MAP (fixed across all scenes; one color per concept):
  TISSUE_GRAY  = "#B8BDC7"   tissue section & cell outlines, puzzle board
  CHOSEN_RNA   = "#4EA8DE"   BLUE  — the chosen gene's message (messenger RNA)
  OTHER_RNA    = "#A66CFF"   PURPLE — other RNA messages
  PROBE_YELLOW = "#FFE45E"   YELLOW — probe + small OUTLINED circular tag (glows only from s07 onward)
  STAIN_BROWN  = "#8B5A2B"   dark brown stain dots (brief colored-stain panel in s07 only)
  FLUID_TEAL   = "#3FB8C0"   translucent preservation / wash solution flow
  GOLD         = "#D4A843"   level ladder current rung, Hex, question card (from bp_style)
  TEXT         = "#E8ECF1"   primary labels (from bp_style)

ONE CARRIED WORLD:
  A deterministic 19-cell honeycomb tissue section on a glass slide (seed=7).
  Ring 2 (12 edge cells) holds CHOSEN_RNA (BLUE) and OTHER_RNA (PURPLE);
  Rings 0–1 (7 center cells) hold OTHER_RNA (PURPLE) only.
  Every cell keeps its exact position and ID throughout the entire film.

SCENE-BY-SCENE MOTION PLAN (what changes and what computes it):
  s00_hook          Zoom into cells revealing BLUE & PURPLE strips, pull back, sweep '?' across tissue.
  s01_title         Standard TitleCard (Methods Library / In Situ Hybridization).
  s02_g7_match      GRAY puzzle expands from slide; YELLOW piece fits BLUE notch, rejects PURPLE notch;
                    multiple copies drift in and settle only into BLUE notches, revealing spatial pattern.
  s03_g7_message    Puzzle shrinks back to slide; zoom into edge cell; YELLOW piece morphs into probe+tag
                    attaching to BLUE strip; pull back to show 'expected map' of anchored tags.
  s04_hs_probe      Hex hops to High school; teal preservation fluid flows over fixed tissue; outlines open
                    (dashed); tagged YELLOW probes enter; zoom to computed base tiles (A-U-G-C vs T-A-C-G).
  s05_hs_label      Letter tiles snap together (hybridization); outlined tag enlarges; loose & poorly matched
                    probes appear; wash flow sweeps them offscreen while matched probes stay anchored.
  s06_hs_uses       Three small labeled schematic objects pop in one per clause beside slide, then clear.
  s07_col_read      Hex hops to College; microscope light beam sweeps down to tags which THEN emit bright
                    YELLOW glow; brief colored-stain brown panel; pull back + side-by-side edge/center cells.
  s08_col_predict   Unstained slice + anchored edge & center cell insets; probes sweep across then clear;
                    question 'Where will marks remain?' appears with no answer cue.
  s09_pause         PredictPause holds exact unstained slice, both insets, question, and 4.5s countdown ring.
  s10_col_answer    Edge YELLOW marks appear; insets replay pairing+stay (edge) vs pass+wash (center);
                    return to clean post-wash whole slice.
  s11_grad_controls Hex hops to Graduate; test slice fixed at left while right shows positive control
                    (marks, brief dark 'unexpected result', restored) then negative control (mismatch slides
                    past, brief spots 'unexpected result', restored); end with test + 2 thumbnails.
  s12_grad_limit    Zoom into dark center cell showing 2 sparse BLUE strips ('below detection'); close inset;
                    slide beside empty 'protein' & 'cell function' panels with '?' moving into each.
  s13_grad_enabled  Right side shows 'developmental RNA maps' (3 sections) then 'cell-type checks'
                    (computed seeded cluster scatter + marked slice); slide away at end.
  s14_close         Full opening slide (edge marked) at right; corner badge grows into full HopLadder at left;
                    4 rungs fill on cues; brief zoom into marked edge cell and pull back.
  s15_end           Standard EndCard with exact endLine.
"""
import numpy as np
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ concept colours
TISSUE_GRAY = "#B8BDC7"
SLIDE_EDGE = "#6E7A8A"
SLIDE_FILL = "#1E2633"
CHOSEN_RNA = "#4EA8DE"     # BLUE
OTHER_RNA = "#A66CFF"      # PURPLE
PROBE_YELLOW = "#FFE45E"   # YELLOW
STAIN_BROWN = "#8B5A2B"    # dark brown stain (s07 only)
FLUID_TEAL = "#3FB8C0"     # translucent preservation / wash flow

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ level badge (shared helper)
def level_badge(level_index):
    """Mini hop ladder inside x -6.3..-3.6, y 1.7..3.5, with level name in GOLD bold size 32."""
    x_c = -6.08
    half = 0.20
    y_bot = 1.98
    dy = 0.40
    top = y_bot + 3 * dy

    rails = VGroup(*[
        Line([x_c + s * half, y_bot - 0.14, 0], [x_c + s * half, top + 0.18, 0],
             color=TEXT, stroke_width=3)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x_c - half, y_bot + i * dy, 0], [x_c + half, y_bot + i * dy, 0],
             color=TEXT, stroke_width=3.5)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold = Line([x_c - half * 0.85, y_bot + level_index * dy, 0],
                [x_c + half * 0.85, y_bot + level_index * dy, 0],
                color=GOLD, stroke_width=5)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hx = hex_mascot(0.36)
    hx.move_to([x_c, y_bot + level_index * dy + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([x_c + half + 0.18, (y_bot + top) / 2, 0], aligned_edge=LEFT)

    badge = VGroup(rails, rungs, gold, hx, label)
    badge.rails = rails
    badge.rungs = rungs
    badge.gold = gold
    badge.hex = hx
    badge.label = label
    badge.level_index = level_index
    badge.x_c = x_c
    badge.y_bot = y_bot
    badge.dy = dy
    badge.half = half
    return badge


def hop_badge(scene, badge, to_idx, run_time=0.6):
    """Animate Hex hopping up one rung, gold sliding up, and level name swapping."""
    up = to_idx > badge.level_index
    target_y = badge.y_bot + to_idx * badge.dy
    target_hex = np.array([badge.x_c, target_y + badge.hex.height / 2 + 0.03, 0])
    new_label = T(LEVEL_NAMES[to_idx], size=32, color=GOLD, weight=BOLD)
    new_label.move_to(badge.label.get_left(), aligned_edge=LEFT)

    badge.level_index = to_idx
    scene.play(
        badge.hex.animate(path_arc=(-1.0 if up else 1.0)).move_to(target_hex),
        badge.gold.animate.move_to([badge.x_c, target_y, 0]),
        swap(badge.label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.label = new_label
    badge.submobjects[4] = new_label
    # Small landing settle (1.15x pulse kept inside safe corner)
    anchor = badge.get_corner(UL)
    scene.play(
        badge.hex.animate.shift(DOWN * 0.04),
        badge.gold.animate.scale(1.15, about_point=badge.gold.get_center()),
        rate_func=there_and_back,
        run_time=0.18,
    )


# ------------------------------------------------------------------ deterministic tissue geometry
def _build_tissue_data():
    """19-cell honeycomb tissue slice on a flat-top hex lattice (seed=7)."""
    rng = np.random.default_rng(7)
    r = 0.56
    y_squash = 0.90
    # Axial coords (q, s) with |q|<=2, |s|<=2, |q+s|<=2
    coords = []
    for q in range(-2, 3):
        for s in range(-2, 3):
            t = -q - s
            if abs(t) <= 2:
                dist = max(abs(q), abs(s), abs(t))
                coords.append((dist, q, s))
    # Sort so center is index 0, inner ring 1..6, outer ring 7..18
    coords.sort(key=lambda c: (c[0], np.arctan2(np.sqrt(3) * (c[2] + c[1] / 2), 1.5 * c[1])))

    # Shared vertex jitter so adjacent cells stay watertight
    v_jitter = {}

    def get_v(x, y):
        key = (round(x, 3), round(y, 3))
        if key not in v_jitter:
            jx = float(rng.uniform(-0.035, 0.035))
            jy = float(rng.uniform(-0.035, 0.035))
            v_jitter[key] = np.array([x + jx, (y + jy) * y_squash, 0.0])
        return v_jitter[key].copy()

    cells = []
    for idx, (dist, q, s) in enumerate(coords):
        cx = r * 1.5 * q
        cy = r * np.sqrt(3) * (s + q / 2.0)
        verts = []
        for k in range(6):
            ang = k * np.pi / 3.0
            vx = cx + r * np.cos(ang)
            vy = cy + r * np.sin(ang)
            verts.append(get_v(vx, vy))
        center = np.mean(verts, axis=0)
        is_edge = (dist == 2)

        # Deterministic RNA strip offsets (local to cell center)
        blue_strips = []
        purple_strips = []
        if is_edge:
            # 3 chosen BLUE strips per edge cell
            for b_i in range(3):
                ang = float(rng.uniform(0, 2 * np.pi))
                rad = float(rng.uniform(0.08, 0.25))
                rot = float(rng.uniform(-0.7, 0.7))
                blue_strips.append((np.array([rad * np.cos(ang), rad * np.sin(ang) * 0.85, 0.0]), rot))
            # 2 other PURPLE strips per edge cell
            for p_i in range(2):
                ang = float(rng.uniform(0, 2 * np.pi))
                rad = float(rng.uniform(0.10, 0.27))
                rot = float(rng.uniform(-0.8, 0.8))
                purple_strips.append((np.array([rad * np.cos(ang), rad * np.sin(ang) * 0.85, 0.0]), rot))
        else:
            # Center cells hold only PURPLE strips (3-4)
            for p_i in range(3 + (idx % 2)):
                ang = float(rng.uniform(0, 2 * np.pi))
                rad = float(rng.uniform(0.05, 0.26))
                rot = float(rng.uniform(-0.9, 0.9))
                purple_strips.append((np.array([rad * np.cos(ang), rad * np.sin(ang) * 0.85, 0.0]), rot))

        cells.append({
            "id": idx,
            "ring": dist,
            "is_edge": is_edge,
            "verts": verts,
            "center": center,
            "blue_strips": blue_strips,
            "purple_strips": purple_strips,
        })
    return cells


TISSUE_CELLS = _build_tissue_data()
EDGE_CELL_IDS = [c["id"] for c in TISSUE_CELLS if c["is_edge"]]
CENTER_CELL_IDS = [c["id"] for c in TISSUE_CELLS if not c["is_edge"]]
# Pick representative edge cell (right-ish for clean zooming/insets) and center cell (index 0 or 1)
REP_EDGE_ID = max(EDGE_CELL_IDS, key=lambda i: TISSUE_CELLS[i]["center"][0] - 0.3 * abs(TISSUE_CELLS[i]["center"][1]))
REP_CENTER_ID = 0


def make_rna_strip(length=0.22, color=CHOSEN_RNA, stroke_width=5, angle=0.0):
    """Flat abstract RNA strip (no molecular structure)."""
    s = Line(LEFT * length / 2, RIGHT * length / 2, color=color, stroke_width=stroke_width)
    s.set_cap_style(CapStyleType.ROUND)
    if angle:
        s.rotate(angle)
    return s


def make_outlined_tag(radius=0.075, stroke_color=PROBE_YELLOW, stroke_width=2.6):
    """Small OUTLINED circular tag carried by every probe (does NOT glow)."""
    c = Circle(radius=radius, stroke_color=stroke_color, stroke_width=stroke_width,
               fill_color=BG, fill_opacity=1.0)
    return c


def make_glow_spot(pos=ORIGIN, radius=0.09, color=PROBE_YELLOW):
    """Emitted bright YELLOW glowing spot (microscope readout from s07 onward)."""
    halo = Circle(radius=radius * 1.9, stroke_width=0, fill_color=color, fill_opacity=0.26)
    mid = Circle(radius=radius * 1.3, stroke_width=0, fill_color=color, fill_opacity=0.48)
    core = Dot(radius=radius * 0.72, color=color)
    g = VGroup(halo, mid, core).move_to(pos)
    return g


def make_probe_with_tag(length=0.28, angle=0.0, tag_radius=0.075, glowing=False, stroke_width=5):
    """YELLOW probe strip with its small OUTLINED circular tag attached at one end."""
    strip = make_rna_strip(length=length, color=PROBE_YELLOW, stroke_width=stroke_width)
    tag_pos = RIGHT * (length / 2 + tag_radius + 0.02)
    tag = make_glow_spot(tag_pos, radius=tag_radius) if glowing else make_outlined_tag(radius=tag_radius).move_to(tag_pos)
    g = VGroup(strip, tag)
    if angle:
        g.rotate(angle)
    g.strip = strip
    g.tag = tag
    return g


def make_base_strip(letters, color, text_color=BG, tile_w=0.56, tile_h=0.54, buff=0.08, font_size=28):
    """Flat letter tiles representing RNA/DNA bases (schematic sequence matching)."""
    tiles = VGroup()
    for ch in letters:
        box = RoundedRectangle(corner_radius=0.08, width=tile_w, height=tile_h,
                               fill_color=color, fill_opacity=0.95,
                               stroke_color=TEXT, stroke_width=1.6)
        lab = T(ch, size=font_size, color=text_color, weight=BOLD).move_to(box)
        tiles.add(VGroup(box, lab))
    tiles.arrange(RIGHT, buff=buff)
    return tiles


def make_tissue_slice(scale=1.0, center=ORIGIN, show_slide=True, show_blue=True, show_purple=True,
                      show_tags=False, show_glow=False, show_stain=False, dashed=False,
                      stroke_width=2.8, cell_fill_opacity=0.10, strip_len=0.20):
    """Build the carried 19-cell schematic tissue section on a glass slide."""
    root = VGroup()

    if show_slide:
        slide = RoundedRectangle(corner_radius=0.14, width=6.0, height=4.65,
                                 stroke_color=SLIDE_EDGE, stroke_width=2.8,
                                 fill_color=SLIDE_FILL, fill_opacity=0.58)
        frost = RoundedRectangle(corner_radius=0.08, width=0.50, height=4.35,
                                 stroke_color=SLIDE_EDGE, stroke_width=1.6,
                                 fill_color=TISSUE_GRAY, fill_opacity=0.14)
        frost.move_to(slide.get_left() + RIGHT * 0.38)
        root.add(slide, frost)
        slice_offset = RIGHT * 0.24
    else:
        slide = None
        slice_offset = ORIGIN

    cells_g = VGroup()
    blue_g = VGroup()
    purple_g = VGroup()
    tags_g = VGroup()
    glows_g = VGroup()
    stains_g = VGroup()
    cell_mobs = {}
    cell_centers = {}

    for c in TISSUE_CELLS:
        verts = [v + slice_offset for v in c["verts"]]
        if dashed:
            poly = Polygon(*verts, stroke_color=TISSUE_GRAY, stroke_width=stroke_width,
                           fill_color=TISSUE_GRAY, fill_opacity=cell_fill_opacity)
            dpoly = DashedVMobject(poly, num_dashes=16, dashed_ratio=0.55)
            dpoly.set_stroke(TISSUE_GRAY, stroke_width)
            cells_g.add(dpoly)
            cell_mobs[c["id"]] = dpoly
        else:
            poly = Polygon(*verts, stroke_color=TISSUE_GRAY, stroke_width=stroke_width,
                           fill_color=TISSUE_GRAY, fill_opacity=cell_fill_opacity)
            cells_g.add(poly)
            cell_mobs[c["id"]] = poly

        cc = c["center"] + slice_offset
        cell_centers[c["id"]] = cc

        if show_purple:
            for off, rot in c["purple_strips"]:
                st = make_rna_strip(strip_len, OTHER_RNA, stroke_width=4.2, angle=rot).move_to(cc + off)
                purple_g.add(st)
        if show_blue and c["is_edge"]:
            for off, rot in c["blue_strips"]:
                st = make_rna_strip(strip_len, CHOSEN_RNA, stroke_width=4.5, angle=rot).move_to(cc + off)
                blue_g.add(st)
        if (show_tags or show_glow or show_stain) and c["is_edge"]:
            # Anchor marks directly to the cell's chosen RNA positions (first 2 per edge cell for crispness)
            for off, rot in c["blue_strips"][:2]:
                p = cc + off
                if show_tags:
                    tags_g.add(make_outlined_tag(radius=0.068, stroke_width=2.5).move_to(p))
                if show_glow:
                    glows_g.add(make_glow_spot(p, radius=0.088))
                if show_stain:
                    stains_g.add(Dot(p, radius=0.082, color=STAIN_BROWN))

    root.add(cells_g)
    if show_purple:
        root.add(purple_g)
    if show_blue:
        root.add(blue_g)
    if show_tags:
        root.add(tags_g)
    if show_glow:
        root.add(glows_g)
    if show_stain:
        root.add(stains_g)

    root.scale(scale).move_to(center)
    # Recompute cell centers after scaling/moving
    root.cells_g = cells_g
    root.blue_g = blue_g
    root.purple_g = purple_g
    root.tags_g = tags_g
    root.glows_g = glows_g
    root.stains_g = stains_g
    root.cell_mobs = cell_mobs
    root.slide = slide
    root.cell_center = lambda cid: cell_mobs[cid].get_center()
    return root


def _puzzle_notch_shape(kind="blue"):
    """Flat puzzle notch polygon: 'blue' = trapezoidal tab (matches YELLOW piece); 'purple' = pointed."""
    if kind == "blue":
        return Polygon(
            [-0.45, 0.28, 0], [-0.25, 0.28, 0], [-0.15, -0.18, 0],
            [0.15, -0.18, 0], [0.25, 0.28, 0], [0.45, 0.28, 0],
            [0.45, -0.34, 0], [-0.45, -0.34, 0],
        )
    else:
        return Polygon(
            [-0.45, 0.28, 0], [0.0, -0.26, 0], [0.45, 0.28, 0],
            [0.45, -0.34, 0], [-0.45, -0.34, 0],
        )


def _yellow_puzzle_piece(scale=1.0):
    """YELLOW puzzle piece shaped identically to the BLUE trapezoidal gap."""
    p = Polygon(
        [-0.24, 0.27, 0], [0.24, 0.27, 0], [0.14, -0.17, 0], [-0.14, -0.17, 0],
        fill_color=PROBE_YELLOW, fill_opacity=0.95,
        stroke_color=TEXT, stroke_width=2.0,
    )
    # Small outlined circular tag on top of piece
    tag = make_outlined_tag(radius=0.085, stroke_color=PROBE_YELLOW, stroke_width=2.6).move_to([0, 0.42, 0])
    g = VGroup(p, tag).scale(scale)
    g.body = p
    g.tag = tag
    return g


def _build_cell_inset(title, color_border, include_blue=True, include_purple=True,
                      blue_count=3, width=2.95, height=2.25):
    """Reusable schematic enlarged cell inset box."""
    box = RoundedRectangle(corner_radius=0.18, width=width, height=height,
                           stroke_color=color_border, stroke_width=3.0,
                           fill_color=BG, fill_opacity=0.94)
    cell_poly = RegularPolygon(n=6, radius=min(width, height) * 0.34,
                               stroke_color=TISSUE_GRAY, stroke_width=2.6,
                               fill_color=TISSUE_GRAY, fill_opacity=0.07).move_to(box.get_center() + DOWN * 0.14)
    head = T(title, size=26, color=color_border, weight=BOLD).move_to(
        box.get_top() + DOWN * 0.30
    )
    strips_blue = VGroup()
    strips_purple = VGroup()
    if include_blue:
        b_offsets = [(-0.28, 0.18, 0.25), (0.24, 0.02, -0.30), (-0.08, -0.26, 0.12)][:blue_count]
        for dx, dy, rot in b_offsets:
            strips_blue.add(make_rna_strip(0.46, CHOSEN_RNA, stroke_width=6, angle=rot).move_to(
                cell_poly.get_center() + np.array([dx, dy, 0])
            ))
    if include_purple:
        p_offsets = [(-0.25, 0.14, -0.35), (0.25, 0.10, 0.28), (0.02, -0.22, -0.15)]
        if include_blue:
            p_offsets = [(0.26, 0.24, 0.45), (-0.28, -0.12, -0.45)]
        for dx, dy, rot in p_offsets:
            strips_purple.add(make_rna_strip(0.42, OTHER_RNA, stroke_width=5.5, angle=rot).move_to(
                cell_poly.get_center() + np.array([dx, dy, 0])
            ))
    g = VGroup(box, cell_poly, strips_purple, strips_blue, head)
    g.box = box
    g.cell = cell_poly
    g.head = head
    g.blue = strips_blue
    g.purple = strips_purple
    return g


# ------------------------------------------------------------------ SCENE 00: HOOK
class S00Hook(SpokenScene):
    def construct(self):
        # Open immediately on the tissue section filling most of the frame (no level badge on hook)
        slice_mob = make_tissue_slice(scale=1.22, center=ORIGIN + DOWN * 0.05,
                                      show_blue=True, show_purple=True, strip_len=0.22)
        tag = scope_tag("schematic")
        self.add(slice_mob, tag)

        # Zoom smoothly into a cluster of edge + inner cells shifted slightly left so legend fits cleanly on right
        self.at("slice of tissue")
        focus_pt = slice_mob.cell_center(REP_EDGE_ID) * 0.65 + slice_mob.cell_center(REP_CENTER_ID) * 0.35
        self.play(
            slice_mob.animate.scale(1.32, about_point=focus_pt).move_to([-1.65, -0.05, 0]),
            run_time=1.8,
            rate_func=smooth,
        )

        # Crisp legend card in clear space on right as "different messages" is spoken
        self.at("different messages")
        msg_txt = T("different messages", size=30, color=TEXT, weight=BOLD)
        b_key = VGroup(make_rna_strip(0.45, CHOSEN_RNA, 6), T("chosen", size=28, color=CHOSEN_RNA, weight=BOLD)).arrange(RIGHT, buff=0.14)
        p_key = VGroup(make_rna_strip(0.45, OTHER_RNA, 6), T("other", size=28, color=OTHER_RNA, weight=BOLD)).arrange(RIGHT, buff=0.14)
        leg_inner = VGroup(msg_txt, b_key, p_key).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        leg_bg = RoundedRectangle(corner_radius=0.18, width=leg_inner.width + 0.52, height=leg_inner.height + 0.44,
                                  fill_color=BG, fill_opacity=0.96, stroke_color=TISSUE_GRAY, stroke_width=2.2)
        legend = VGroup(leg_bg, leg_inner.move_to(leg_bg)).move_to([4.15, 0.10, 0])
        self.play(FadeIn(legend, shift=LEFT * 0.15), run_time=0.65)

        # Pull back smoothly until the messages are small again, then sweep '?' across the section
        self.at("How can scientists")
        scale_back = 1.20 / (1.22 * 1.32)
        target_pos = ORIGIN + DOWN * 0.05
        # Detach RNA strips so they shrink inside their own cells and fade out cleanly without morph glitches
        rna_grp = VGroup(slice_mob.purple_g, slice_mob.blue_g)
        slice_mob.remove(slice_mob.purple_g, slice_mob.blue_g)
        ref_center = slice_mob.get_center()
        shift_vec = target_pos - ref_center
        self.add(rna_grp)
        q_mark = T("?", size=84, color=GOLD, weight=BOLD).move_to(LEFT * 1.9 + DOWN * 0.1)
        q_mark.layout_ok = True
        self.play(
            FadeOut(legend),
            slice_mob.animate.scale(scale_back).move_to(target_pos),
            rna_grp.animate.scale(scale_back, about_point=ref_center).shift(shift_vec).set_opacity(0),
            run_time=1.0,
            rate_func=smooth,
        )
        self.remove(rna_grp)
        self.play(FadeIn(q_mark, scale=0.7), run_time=0.35)
        self.play(
            q_mark.animate.move_to(RIGHT * 1.7 + UP * 0.45),
            run_time=1.1,
            rate_func=smooth,
        )
        self.play(
            q_mark.animate.move_to(RIGHT * 0.2 + DOWN * 0.25),
            run_time=0.7,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------ SCENE 01: TITLE
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "In Situ Hybridization"


# ------------------------------------------------------------------ SCENE 02: G7 MATCH
class S02G7Match(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        slide_full = make_tissue_slice(scale=1.10, center=ORIGIN, show_blue=False, show_purple=False)
        self.add(badge, tag, slide_full)

        # Label name briefly on "in situ hybridization"
        self.at("in situ hybridization")
        ish_title = T("in situ hybridization (ISH)", size=32, color=TEXT, weight=BOLD).move_to([1.0, 2.85, 0])
        # Shrink slide into small inset on lower left while schematic GRAY puzzle expands
        slide_inset = make_tissue_slice(scale=0.38, center=[-4.75, -1.55, 0],
                                        show_blue=False, show_purple=False, stroke_width=1.8)
        board = RoundedRectangle(corner_radius=0.22, width=7.6, height=4.4,
                                 fill_color=TISSUE_GRAY, fill_opacity=0.14,
                                 stroke_color=TISSUE_GRAY, stroke_width=3.2).move_to([1.2, -0.15, 0])
        # 5 gaps across the board: 3 BLUE-edged matching gaps, 2 PURPLE-edged nonmatching gaps
        gap_specs = [
            ("blue",   np.array([-1.35,  0.85, 0])),
            ("purple", np.array([ 1.25,  0.90, 0])),
            ("blue",   np.array([ 3.45,  0.35, 0])),
            ("purple", np.array([ 0.25, -1.05, 0])),
            ("blue",   np.array([ 2.65, -1.25, 0])),
        ]
        gaps = VGroup()
        blue_targets = []
        purple_targets = []
        for kind, pos in gap_specs:
            col = CHOSEN_RNA if kind == "blue" else OTHER_RNA
            g_shape = _puzzle_notch_shape(kind).scale(0.95).move_to(pos)
            g_shape.set_fill(BG, opacity=0.95).set_stroke(col, width=4.0)
            gaps.add(g_shape)
            if kind == "blue":
                blue_targets.append(pos)
            else:
                purple_targets.append(pos)

        self.play(
            FadeIn(ish_title, shift=DOWN * 0.1),
            Transform(slide_full, slide_inset),
            run_time=0.9,
        )
        self.play(FadeIn(board), FadeIn(gaps), run_time=0.75)

        # On "bright puzzle piece": one YELLOW piece moves into first BLUE-edged gap and settles
        self.at("bright puzzle piece")
        piece1 = _yellow_puzzle_piece(scale=0.92).move_to([-2.4, 2.05, 0])
        self.play(FadeIn(piece1, shift=DOWN * 0.1), run_time=0.35)
        self.play(piece1.animate.move_to(blue_targets[0] + UP * 0.10), run_time=1.0, rate_func=smooth)

        # Another copy tries a PURPLE-edged gap, does not fit, slides away
        self.at("fits only one")
        piece_rej = _yellow_puzzle_piece(scale=0.92).move_to([1.25, 2.15, 0])
        self.play(FadeIn(piece_rej), run_time=0.3)
        self.play(piece_rej.animate.move_to(purple_targets[0] + UP * 0.32), run_time=0.65)
        self.play(piece_rej.animate.shift(UP * 0.12 + LEFT * 0.25), rate_func=there_and_back, run_time=0.35)
        self.play(piece_rej.animate.move_to([5.4, 2.15, 0]), FadeOut(piece_rej), run_time=0.65)

        # On "Place copies": copies settle into the remaining BLUE-edged gaps to reveal the spatial pattern
        self.at("Place copies")
        p2 = _yellow_puzzle_piece(scale=0.92).move_to([5.1, 1.55, 0])
        p3 = _yellow_puzzle_piece(scale=0.92).move_to([4.9, -2.55, 0])
        p_miss = _yellow_puzzle_piece(scale=0.92).move_to([-0.9, -2.45, 0])
        self.play(FadeIn(p2), FadeIn(p3), FadeIn(p_miss), run_time=0.35)
        self.play(
            p2.animate.move_to(blue_targets[1] + UP * 0.10),
            p3.animate.move_to(blue_targets[2] + UP * 0.10),
            p_miss.animate.move_to(purple_targets[1] + UP * 0.32),
            run_time=1.25,
            rate_func=smooth,
        )
        self.play(p_miss.animate.shift(DOWN * 1.1 + LEFT * 0.5), FadeOut(p_miss), run_time=0.65)

        # Slight pullback to emphasize spatial pattern of settled yellow pieces
        self.at("reveal where")
        pattern_ring = VGroup(board, gaps, piece1, p2, p3)
        self.play(pattern_ring.animate.scale(0.90).shift(LEFT * 0.1), run_time=0.85, rate_func=smooth)
        self.finish()


# ------------------------------------------------------------------ SCENE 03: G7 MESSAGE
class S03G7Message(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        # Start with small puzzle overlay fading out into the full original slide
        slide_inset = make_tissue_slice(scale=0.38, center=[-4.75, -1.55, 0],
                                        show_blue=False, show_purple=False, stroke_width=1.8)
        board = RoundedRectangle(corner_radius=0.22, width=6.8, height=3.9,
                                 fill_color=TISSUE_GRAY, fill_opacity=0.14,
                                 stroke_color=TISSUE_GRAY, stroke_width=3.0).move_to([1.1, -0.15, 0])
        self.add(badge, tag, slide_inset, board)

        full_slide = make_tissue_slice(scale=1.18, center=ORIGIN + DOWN * 0.10,
                                       show_blue=True, show_purple=True, strip_len=0.22)
        self.play(
            FadeOut(board, scale=0.3),
            Transform(slide_inset, full_slide),
            run_time=0.85,
            rate_func=smooth,
        )
        self.remove(slide_inset)
        self.add(full_slide)

        # Zoom into one edge cell holding BLUE and PURPLE strips
        self.at("messenger RNA")
        cell_box = _build_cell_inset("edge cell", TISSUE_GRAY, include_blue=True, include_purple=True,
                                     blue_count=2, width=5.6, height=3.75).move_to([0.3, -0.15, 0])
        cell_box.blue.scale(1.35)
        cell_box.purple.scale(1.35)
        cell_box.blue[0].move_to(cell_box.cell.get_center() + LEFT * 0.5 + UP * 0.35)
        cell_box.blue[1].move_to(cell_box.cell.get_center() + RIGHT * 0.35 + DOWN * 0.12)
        cell_box.purple[0].move_to(cell_box.cell.get_center() + LEFT * 0.45 + DOWN * 0.55)
        cell_box.purple[1].move_to(cell_box.cell.get_center() + RIGHT * 0.55 + UP * 0.50)

        mrna_lab = T("messenger RNA", size=30, color=CHOSEN_RNA, weight=BOLD).move_to([0.3, 2.30, 0])
        self.play(FadeOut(full_slide), FadeIn(cell_box, scale=0.7), FadeIn(mrna_lab), run_time=0.85)

        # On "in situ means in place"
        self.at("in situ")
        insitu_lab = T("in situ = in place", size=30, color=GOLD, weight=BOLD).move_to([0.3, 2.30, 0])
        self.play(
            swap(mrna_lab, insitu_lab, run_time=0.7),
            cell_box.blue.animate.scale(1.12),
            rate_func=there_and_back,
            run_time=0.9,
        )

        # On "Scientists mark the chosen message": YELLOW puzzle piece shrinks into simple YELLOW probe + outlined tag
        self.at("Scientists mark")
        piece = _yellow_puzzle_piece(scale=0.85).move_to([4.5, 0.4, 0])
        probe_target = cell_box.blue[0].get_center() + UP * 0.16
        probe = make_probe_with_tag(length=0.58, tag_radius=0.11, glowing=False, stroke_width=6.5)
        probe.rotate(0.25).move_to(probe_target)
        self.play(FadeOut(insitu_lab), FadeIn(piece), run_time=0.45)
        self.play(Transform(piece, probe), run_time=1.05, rate_func=smooth)

        # Second probe attaches to second BLUE strip (nothing attaches to PURPLE)
        probe2 = make_probe_with_tag(length=0.58, tag_radius=0.11, glowing=False, stroke_width=6.5)
        probe2.rotate(-0.30).move_to([4.6, -0.5, 0])
        self.play(probe2.animate.move_to(cell_box.blue[1].get_center() + UP * 0.16), run_time=0.8, rate_func=smooth)

        # On "which cells carry it": pull back to full slice showing outlined tags inside edge cells
        self.at("which cells carry it")
        expected_slice = make_tissue_slice(scale=1.12, center=ORIGIN + DOWN * 0.25,
                                           show_blue=True, show_purple=False, show_tags=True,
                                           show_glow=False, strip_len=0.20)
        exp_lab = T("expected map", size=30, color=TEXT, weight=BOLD).move_to([0.0, 2.80, 0])
        self.play(
            FadeOut(cell_box),
            FadeOut(piece),
            FadeOut(probe2),
            FadeIn(expected_slice.slide),
            FadeIn(expected_slice.cells_g),
            FadeIn(expected_slice.blue_g),
            FadeIn(exp_lab),
            run_time=0.65,
            rate_func=smooth,
        )
        self.play(LaggedStartMap(FadeIn, expected_slice.tags_g, lag_ratio=0.06, scale=1.5), run_time=0.85)
        self.finish()


# ------------------------------------------------------------------ SCENE 04: HS PROBE
class S04HsProbe(SpokenScene):
    def construct(self):
        # Start on Grade 7 so Hex hop to High school is visible
        badge = level_badge(0)
        tag = scope_tag("schematic")
        slice_mob = make_tissue_slice(scale=1.06, center=ORIGIN + DOWN * 0.45,
                                      show_blue=True, show_purple=True, show_tags=False, strip_len=0.20)
        self.add(badge, tag, slice_mob)

        # Required cue: hop to High school on "first scientists preserve"
        self.at("first scientists preserve")
        hop_badge(self, badge, 1, run_time=0.6)

        # Preservation solution flows across the section while GRAY outlines & RNA positions stay fixed
        pres_lab = T("preserve tissue", size=28, color=FLUID_TEAL, weight=BOLD).move_to([0.6, 2.65, 0])
        wave = Rectangle(width=1.8, height=4.4, fill_color=FLUID_TEAL, fill_opacity=0.22,
                         stroke_color=FLUID_TEAL, stroke_width=2.0).move_to([-4.2, -0.45, 0])
        wave.layout_ok = True
        self.play(FadeIn(pres_lab), FadeIn(wave), run_time=0.35)
        self.play(wave.animate.move_to([4.2, -0.45, 0]), run_time=1.3, rate_func=linear)
        self.play(FadeOut(wave), run_time=0.25)

        # On "let probes in": outlines become dashed (opened) and YELLOW probes with outlined tags drift in
        self.at("let probes in")
        open_slice = make_tissue_slice(scale=1.06, center=ORIGIN + DOWN * 0.45,
                                       show_blue=True, show_purple=True, dashed=True, strip_len=0.20)
        in_lab = T("probes enter", size=28, color=PROBE_YELLOW, weight=BOLD).move_to([0.6, 2.65, 0])
        self.play(swap(pres_lab, in_lab, run_time=0.45), Transform(slice_mob.cells_g, open_slice.cells_g), run_time=0.65)
        entering = VGroup(*[
            make_probe_with_tag(length=0.28, angle=a, tag_radius=0.072, glowing=False).move_to(p0)
            for p0, a in [([-3.7, 0.9, 0], 0.2), ([-3.8, -0.9, 0], -0.2), ([3.7, 0.7, 0], 2.9), ([3.6, -1.0, 0], -2.8)]
        ])
        targets = [[-1.6, 0.55, 0], [-1.3, -0.65, 0], [1.6, 0.5, 0], [1.3, -0.8, 0]]
        self.play(FadeIn(entering), run_time=0.25)
        self.play(*[p.animate.move_to(t) for p, t in zip(entering, targets)], run_time=0.95, rate_func=smooth)

        # On "a probe is a strand": zoom in to flat letter tiles
        self.at("a probe")
        self.play(FadeOut(slice_mob), FadeOut(entering), FadeOut(in_lab), run_time=0.5)

        # Blue RNA target strip (A, U, G, C) — shifted down well clear of the top-left High school badge
        rna_tiles = make_base_strip(["A", "U", "G", "C"], CHOSEN_RNA).move_to([0.55, 0.05, 0])
        rna_lab = T("chosen RNA", size=28, color=CHOSEN_RNA, weight=BOLD).next_to(rna_tiles, LEFT, buff=0.35)

        # Yellow DNA probe strip (T, A, C, G) with outlined circular tag on its right end
        probe_tiles = make_base_strip(["T", "A", "C", "G"], PROBE_YELLOW).move_to([0.55, 1.32, 0])
        probe_tag = make_outlined_tag(radius=0.16, stroke_color=PROBE_YELLOW, stroke_width=3.5).next_to(probe_tiles, RIGHT, buff=0.18)
        probe_line = Line(probe_tiles.get_right(), probe_tag.get_left(), color=PROBE_YELLOW, stroke_width=3.5)
        probe_grp = VGroup(probe_tiles, probe_line, probe_tag)
        probe_lab = T("DNA probe (one kind)", size=28, color=PROBE_YELLOW, weight=BOLD).next_to(probe_tiles, LEFT, buff=0.35)

        # Nearby PURPLE RNA with mismatched letters (C, C, A, U)
        other_tiles = make_base_strip(["C", "C", "A", "U"], OTHER_RNA).move_to([0.55, -1.45, 0])
        other_lab = T("other RNA", size=28, color=OTHER_RNA, weight=BOLD).next_to(other_tiles, LEFT, buff=0.35)

        self.play(FadeIn(rna_tiles), FadeIn(rna_lab), FadeIn(other_tiles), FadeIn(other_lab), run_time=0.65)

        self.at("strand of DNA")
        self.play(FadeIn(probe_grp, shift=DOWN * 0.2), FadeIn(probe_lab), run_time=0.75)

        # On "building blocks": highlight the base tiles sequentially as the narrator explains bases
        self.at("building blocks")
        bases_lab = T("bases pair up", size=30, color=TEXT, weight=BOLD).move_to([0.55, -2.55, 0])
        self.play(
            FadeIn(bases_lab, shift=UP * 0.1),
            LaggedStart(*[
                Indicate(probe_tiles[i], color=PROBE_YELLOW, scale_factor=1.14, run_time=0.45)
                for i in range(4)
            ], lag_ratio=0.18),
            LaggedStart(*[
                Indicate(rna_tiles[i], color=CHOSEN_RNA, scale_factor=1.14, run_time=0.45)
                for i in range(4)
            ], lag_ratio=0.18),
        )

        # On "pair with": slide yellow probe down next to BLUE RNA (not purple)
        self.at("to pair")
        self.play(
            probe_grp.animate.move_to([probe_grp.get_center()[0], 0.80, 0]),
            probe_lab.animate.move_to([probe_lab.get_center()[0], 0.80, 0]),
            run_time=1.05,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------ SCENE 05: HS LABEL
class S05HsLabel(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Carry the paired strips from s04
        rna_tiles = make_base_strip(["A", "U", "G", "C"], CHOSEN_RNA).move_to([0.0, 0.55, 0])
        rna_lab = T("chosen RNA", size=26, color=CHOSEN_RNA, weight=BOLD).next_to(rna_tiles, LEFT, buff=0.32)

        probe_tiles = make_base_strip(["T", "A", "C", "G"], PROBE_YELLOW).move_to([0.0, 1.38, 0])
        probe_tag = make_outlined_tag(radius=0.16, stroke_color=PROBE_YELLOW, stroke_width=3.5).next_to(probe_tiles, RIGHT, buff=0.18)
        probe_line = Line(probe_tiles.get_right(), probe_tag.get_left(), color=PROBE_YELLOW, stroke_width=3.5)
        probe_grp = VGroup(probe_tiles, probe_line, probe_tag)
        probe_lab = T("probe", size=26, color=PROBE_YELLOW, weight=BOLD).next_to(probe_tiles, LEFT, buff=0.32)

        other_tiles = make_base_strip(["C", "C", "A", "U"], OTHER_RNA).move_to([0.0, -1.65, 0])
        other_lab = T("other RNA", size=26, color=OTHER_RNA, weight=BOLD).next_to(other_tiles, LEFT, buff=0.32)

        self.add(badge, tag, rna_tiles, rna_lab, probe_grp, probe_lab, other_tiles, other_lab)

        # On "hybridization": snugly align probe & RNA tiles + pairing ticks
        self.at("hybridization")
        hyb_lab = T("hybridization", size=32, color=GOLD, weight=BOLD).move_to([0.4, 2.55, 0])
        ticks = VGroup(*[
            Line(rna_tiles[i].get_top() + UP * 0.02, rna_tiles[i].get_top() + UP * 0.16,
                 color=TEXT, stroke_width=3.2)
            for i in range(4)
        ])
        self.play(
            probe_grp.animate.shift(DOWN * 0.13),
            probe_lab.animate.shift(DOWN * 0.13),
            Create(ticks),
            FadeIn(hyb_lab, shift=DOWN * 0.1),
            run_time=0.85,
            rate_func=smooth,
        )

        # On "Each probe carries a label": enlarge outlined circular tag (no glow!)
        self.at("carries a label")
        tag_lab = T("label", size=28, color=PROBE_YELLOW, weight=BOLD).next_to(probe_tag, RIGHT, buff=0.28)
        self.play(
            probe_tag.animate.scale(1.55),
            FadeIn(tag_lab, shift=LEFT * 0.1),
            run_time=0.65,
        )

        # Show loose drifting probes and one poorly matched probe sitting loosely on PURPLE strip
        loose_p1 = make_probe_with_tag(length=0.52, angle=0.35, tag_radius=0.10).move_to([4.0, 2.0, 0])
        loose_p2 = make_probe_with_tag(length=0.52, angle=-0.25, tag_radius=0.10).move_to([4.3, -0.35, 0])
        poor_probe = make_base_strip(["T", "A", "C", "G"], PROBE_YELLOW, tile_w=0.46, tile_h=0.42, buff=0.06, font_size=24)
        poor_tag = make_outlined_tag(radius=0.11, stroke_width=2.8).next_to(poor_probe, RIGHT, buff=0.12)
        poor_line = Line(poor_probe.get_right(), poor_tag.get_left(), color=PROBE_YELLOW, stroke_width=2.5)
        poor_grp = VGroup(poor_probe, poor_line, poor_tag).move_to([0.35, -0.82, 0]).rotate(0.10)
        poor_lab = T("poorly matched", size=24, color=TEXT).move_to([0.35, -2.42, 0])
        self.play(
            FadeIn(loose_p1), FadeIn(loose_p2), FadeIn(poor_grp), FadeIn(poor_lab),
            run_time=0.75,
        )

        # On "wash away": flow sweeps free & poorly matched probes offscreen; matched stays!
        self.at("wash away")
        wash = Rectangle(width=2.1, height=6.2, fill_color=FLUID_TEAL, fill_opacity=0.20,
                         stroke_color=FLUID_TEAL, stroke_width=2.0).move_to([-5.6, -0.1, 0])
        wash.layout_ok = True
        self.play(FadeOut(hyb_lab), FadeOut(poor_lab), FadeIn(wash), run_time=0.3)
        self.play(
            wash.animate.move_to([5.6, -0.1, 0]),
            loose_p1.animate.shift(RIGHT * 1.4).set_opacity(0.0),
            loose_p2.animate.shift(RIGHT * 1.4).set_opacity(0.0),
            poor_grp.animate.shift(RIGHT * 3.8).set_opacity(0.0),
            run_time=1.6,
            rate_func=linear,
        )
        self.remove(wash, loose_p1, loose_p2, poor_grp)
        self.play(probe_tag.animate.scale(1.12), rate_func=there_and_back, run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ SCENE 06: HS USES
class S06HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        slice_mob = make_tissue_slice(scale=0.92, center=[-2.75, -0.45, 0],
                                      show_blue=True, show_purple=False, show_tags=True, strip_len=0.18)
        self.add(badge, tag, slice_mob)

        # 1. Pathologists detect viral RNA
        self.at("Pathologists")
        card1 = RoundedRectangle(corner_radius=0.18, width=4.4, height=3.1,
                                 stroke_color=TISSUE_GRAY, stroke_width=2.6, fill_color=SLIDE_FILL, fill_opacity=0.6).move_to([2.95, 0.05, 0])
        v_strip = make_rna_strip(1.3, CHOSEN_RNA, 7, angle=0.15).move_to(card1.get_center() + DOWN * 0.15)
        v_probe = make_probe_with_tag(length=0.85, angle=0.15, tag_radius=0.14, glowing=False, stroke_width=7).move_to(v_strip.get_center() + UP * 0.24)
        c1_lab = T("pathologist", size=30, color=GOLD, weight=BOLD).next_to(card1, DOWN, buff=0.25)
        c1_sub = T("viral RNA", size=26, color=CHOSEN_RNA, weight=BOLD).move_to(card1.get_top() + DOWN * 0.42)
        g1 = VGroup(card1, v_strip, v_probe, c1_sub, c1_lab)
        self.play(FadeIn(g1, scale=0.85), run_time=0.55)

        # 2. Developmental biologists map RNA in developing tissues
        self.at("developmental biologists")
        self.play(FadeOut(g1, shift=UP * 0.15), run_time=0.35)
        sections = VGroup()
        for i, sc in enumerate([0.72, 0.88, 1.04]):
            poly = RegularPolygon(n=6, radius=0.55 * sc, stroke_color=TISSUE_GRAY, stroke_width=2.6,
                                  fill_color=TISSUE_GRAY, fill_opacity=0.08)
            for ang in [0.4, 2.2, 4.1]:
                p = poly.get_center() + np.array([0.28 * sc * np.cos(ang), 0.28 * sc * np.sin(ang), 0])
                poly_grp = VGroup(poly)
            dots = VGroup(*[
                VGroup(
                    make_rna_strip(0.18, CHOSEN_RNA, 4.5, angle=a * 0.4).move_to(poly.get_center() + np.array([0.27 * sc * np.cos(a), 0.27 * sc * np.sin(a), 0])),
                    make_outlined_tag(radius=0.06, stroke_width=2.4).move_to(poly.get_center() + np.array([0.27 * sc * np.cos(a), 0.27 * sc * np.sin(a), 0])),
                )
                for a in [0.3, 1.9, 3.6][:i + 1]
            ])
            sections.add(VGroup(poly, dots))
        sections.arrange(RIGHT, buff=0.32).move_to([3.0, 0.15, 0])
        c2_lab = T("developmental biologist", size=28, color=GOLD, weight=BOLD).next_to(sections, DOWN, buff=0.42)
        g2 = VGroup(sections, c2_lab)
        self.play(FadeIn(g2, scale=0.85), run_time=0.55)

        # 3. Neuroscientists distinguish cell types
        self.at("neuroscientists")
        self.play(FadeOut(g2, shift=UP * 0.15), run_time=0.35)
        cluster = VGroup()
        offsets = [(-0.75, 0.45), (0.0, 0.65), (0.8, 0.35), (-0.55, -0.45), (0.3, -0.45), (0.95, -0.45)]
        marked_idx = {0, 2, 4}
        for i, (dx, dy) in enumerate(offsets):
            c = Circle(radius=0.34, stroke_color=TISSUE_GRAY, stroke_width=2.6,
                       fill_color=TISSUE_GRAY, fill_opacity=0.08).move_to([2.95 + dx, 0.15 + dy, 0])
            cluster.add(c)
            if i in marked_idx:
                cluster.add(make_rna_strip(0.22, CHOSEN_RNA, 5).move_to(c.get_center()))
                cluster.add(make_outlined_tag(radius=0.075, stroke_width=2.6).move_to(c.get_center() + UP * 0.08))
        c3_lab = T("neuroscientist", size=30, color=GOLD, weight=BOLD).next_to(cluster, DOWN, buff=0.42)
        g3 = VGroup(cluster, c3_lab)
        self.play(FadeIn(g3, scale=0.85), run_time=0.55)

        # Return to enlarged original section after clearing neuroscientist cluster
        self.at("cell types")
        self.play(FadeOut(g3, shift=UP * 0.12), run_time=0.32)
        self.play(
            slice_mob.animate.scale(1.12).move_to(ORIGIN + DOWN * 0.55),
            run_time=0.68,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------ SCENE 07: COL READ
class S07ColRead(SpokenScene):
    def construct(self):
        # Start at High school so hop to College is visible
        badge = level_badge(1)
        tag = scope_tag("schematic")
        cell_box = _build_cell_inset("washed cell", TISSUE_GRAY, include_blue=True, include_purple=True,
                                     blue_count=2, width=5.0, height=3.8).move_to([-0.65, -0.35, 0])
        cell_box.blue.scale(1.3)
        cell_box.purple.scale(1.3)
        p1 = make_probe_with_tag(length=0.56, tag_radius=0.11, glowing=False, stroke_width=6.5).move_to(cell_box.blue[0].get_center() + UP * 0.16)
        p2 = make_probe_with_tag(length=0.56, tag_radius=0.11, glowing=False, stroke_width=6.5).move_to(cell_box.blue[1].get_center() + UP * 0.16)
        self.add(badge, tag, cell_box, p1, p2)

        # Required cue: hop to College on "some labels glow"
        self.at("some labels glow")
        hop_badge(self, badge, 2, run_time=0.6)

        # On "shines light": schematic microscope beam originates INSIDE the box below 'washed cell'
        self.at("shines light")
        beam_y_top = cell_box.head.get_bottom()[1] - 0.10
        beam_x = cell_box.get_center()[0]
        aperture = Line([beam_x - 0.52, beam_y_top, 0], [beam_x + 0.52, beam_y_top, 0],
                        color=PROBE_YELLOW, stroke_width=4.0)
        aperture.layout_ok = True
        beam = Polygon(
            [beam_x - 0.48, beam_y_top, 0],
            [beam_x + 0.48, beam_y_top, 0],
            cell_box.cell.get_bottom() + RIGHT * 1.40,
            cell_box.cell.get_bottom() + LEFT * 1.40,
            fill_color=PROBE_YELLOW, fill_opacity=0.13,
            stroke_color=PROBE_YELLOW, stroke_width=1.4,
        )
        beam.layout_ok = True
        self.play(FadeIn(aperture), GrowFromEdge(beam, UP), run_time=0.65)

        # THEN only tags emit bright YELLOW glowing spots; RNA strips stay invisible under fluorescence
        g1 = make_glow_spot(p1.tag.get_center(), radius=0.17)
        g2 = make_glow_spot(p2.tag.get_center(), radius=0.17)
        self.play(
            FadeOut(cell_box.blue),
            FadeOut(cell_box.purple),
            FadeOut(p1.strip),
            FadeOut(p2.strip),
            FadeIn(g1),
            FadeIn(g2),
            run_time=0.65,
        )

        # On "colored stain": brief second panel on right under plain light with dark brown stain dots
        self.at("colored stain")
        stain_box = RoundedRectangle(corner_radius=0.18, width=3.3, height=3.2,
                                     stroke_color=TISSUE_GRAY, stroke_width=2.6,
                                     fill_color="#D9DDE3", fill_opacity=0.92).move_to([4.05, -0.35, 0])
        stain_cell = RegularPolygon(n=6, radius=1.0, stroke_color="#555E6B", stroke_width=2.8,
                                    fill_color="#E9ECEF", fill_opacity=0.9).move_to(stain_box.get_center() + DOWN * 0.1)
        st1 = Dot(stain_cell.get_center() + (p1.tag.get_center() - cell_box.cell.get_center()) * 0.85,
                  radius=0.15, color=STAIN_BROWN)
        st2 = Dot(stain_cell.get_center() + (p2.tag.get_center() - cell_box.cell.get_center()) * 0.85,
                  radius=0.15, color=STAIN_BROWN)
        st_lab = T("colored stain", size=26, color="#2C323B", weight=BOLD).move_to(stain_box.get_top() + DOWN * 0.34)
        stain_grp = VGroup(stain_box, stain_cell, st1, st2, st_lab)
        self.play(FadeIn(stain_grp, shift=LEFT * 0.2), run_time=0.55)

        # On "Either way": remove colored stain panel; keep microscope beam ON through the fluorescent view
        self.at("Either way")
        self.play(FadeOut(stain_grp), run_time=0.45)

        # On "cell by cell": pull back to full section with YELLOW glowing spots registered to edge cells
        self.at("cell by cell")
        glow_slice = make_tissue_slice(scale=1.02, center=[-1.15, -0.45, 0],
                                       show_blue=False, show_purple=False, show_glow=True)
        # Side-by-side marked vs unmarked neighbor inset on right
        marked_mini = _build_cell_inset("marked cell", PROBE_YELLOW, include_blue=False, include_purple=False,
                                        width=2.55, height=1.75).move_to([4.25, 0.90, 0])
        marked_mini.add(make_glow_spot(marked_mini.cell.get_center() + LEFT * 0.16, 0.11),
                        make_glow_spot(marked_mini.cell.get_center() + RIGHT * 0.20 + DOWN * 0.12, 0.11))
        unmarked_mini = _build_cell_inset("unmarked", TISSUE_GRAY, include_blue=False, include_purple=False,
                                          width=2.55, height=1.75).move_to([4.25, -1.25, 0])
        self.play(
            FadeOut(cell_box), FadeOut(aperture), FadeOut(beam),
            FadeOut(p1.tag), FadeOut(p2.tag), FadeOut(g1), FadeOut(g2),
            run_time=0.35,
        )
        self.play(
            FadeIn(glow_slice, scale=1.08),
            FadeIn(marked_mini, shift=LEFT * 0.15),
            FadeIn(unmarked_mini, shift=LEFT * 0.15),
            run_time=0.65,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------ SCENE 08: COL PREDICT
def _predict_world():
    """Shared builder for s08_col_predict and s09_pause so the pause starts on the exact same frame."""
    slice_mob = make_tissue_slice(scale=0.92, center=[-1.55, -0.08, 0],
                                  show_blue=False, show_purple=False, show_glow=False)
    edge_in = _build_cell_inset("edge", CHOSEN_RNA, include_blue=True, include_purple=False,
                                blue_count=3, width=2.85, height=2.05).move_to([4.10, 1.25, 0])
    center_in = _build_cell_inset("center", OTHER_RNA, include_blue=False, include_purple=True,
                                  width=2.85, height=2.05).move_to([4.10, -1.15, 0])
    # Connector lines anchored directly to exact cell positions
    l_edge = Line(slice_mob.cell_center(REP_EDGE_ID), edge_in.box.get_left(),
                  color=CHOSEN_RNA, stroke_width=2.5)
    l_center = Line(slice_mob.cell_center(REP_CENTER_ID), center_in.box.get_left(),
                    color=OTHER_RNA, stroke_width=2.5)
    l_edge.layout_ok = True
    l_center.layout_ok = True
    return slice_mob, edge_in, center_in, l_edge, l_center


class S08ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        slice_mob, edge_in, center_in, l_edge, l_center = _predict_world()
        self.add(badge, tag, slice_mob)

        # On "near the edge": anchor edge inset with BLUE RNA
        self.at("near the edge")
        self.play(Create(l_edge), FadeIn(edge_in, shift=LEFT * 0.15), run_time=0.75)

        # On "in the center": anchor center inset with only PURPLE RNA
        self.at("in the center")
        self.play(Create(l_center), FadeIn(center_in, shift=LEFT * 0.15), run_time=0.75)

        # Briefly sweep tagged YELLOW probes across the slice, then remove all probes before pause
        self.at("Where should")
        probes = VGroup(*[
            make_probe_with_tag(length=0.28, tag_radius=0.072, glowing=False).move_to([-4.6, y, 0])
            for y in [1.1, 0.4, -0.3, -1.0]
        ])
        self.play(FadeIn(probes), run_time=0.25)
        self.play(probes.animate.shift(RIGHT * 6.0), run_time=1.05, rate_func=linear)
        self.play(FadeOut(probes), run_time=0.25)

        # Question card in bottom band (NO answer cues!)
        q = question_card("Where will marks remain?", y=BOTTOM_Y + 0.15, color=GOLD, size=32)
        self.play(FadeIn(q), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ SCENE 09: PAUSE
class S09Pause(PredictPause):
    QUESTION = "Where will marks remain?"
    SECONDS = 4.5
    RING_AT = (-5.75, -3.05, 0)
    CARD = {"y": BOTTOM_Y + 0.15, "color": GOLD, "size": 32}

    def backdrop(self):
        slice_mob, edge_in, center_in, l_edge, l_center = _predict_world()
        return VGroup(scope_tag("schematic"), slice_mob, edge_in, center_in, l_edge, l_center)


# ------------------------------------------------------------------ SCENE 10: COL ANSWER
class S10ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        slice_mob, edge_in, center_in, l_edge, l_center = _predict_world()
        self.add(badge, tag, slice_mob, edge_in, center_in, l_edge, l_center)

        # On "along the edge": reveal bright YELLOW spots in edge cells, center stays dark
        self.at("along the edge")
        glow_slice = make_tissue_slice(scale=0.92, center=[-1.55, -0.08, 0],
                                       show_blue=False, show_purple=False, show_glow=True)
        self.play(LaggedStartMap(FadeIn, glow_slice.glows_g, lag_ratio=0.05, scale=1.3), run_time=1.15)

        # On "Probes stay attached": replay in edge inset (probe pairs with BLUE RNA & stays)
        self.at("Probes stay attached")
        e_probe = make_probe_with_tag(length=0.44, angle=0.25, tag_radius=0.09).move_to(
            edge_in.cell.get_center() + LEFT * 0.9 + UP * 0.45
        )
        e_target = edge_in.blue[0].get_center() + UP * 0.13
        self.play(FadeIn(e_probe), run_time=0.25)
        self.play(e_probe.animate.move_to(e_target), run_time=1.15, rate_func=smooth)
        wash_e = Line(edge_in.box.get_left() + RIGHT * 0.15 + UP * 0.35,
                      edge_in.box.get_left() + RIGHT * 0.15 + DOWN * 0.75,
                      color=FLUID_TEAL, stroke_width=4)
        wash_e.layout_ok = True
        self.play(wash_e.animate.shift(RIGHT * 2.5), run_time=1.05, rate_func=linear)
        self.play(FadeOut(wash_e), run_time=0.25)

        # On "In the center": replay in center inset (probe passes PURPLE RNA and washes away)
        self.at("In the center")
        c_probe = make_probe_with_tag(length=0.44, angle=-0.15, tag_radius=0.09).move_to(
            center_in.box.get_left() + RIGHT * 0.45 + DOWN * 0.1
        )
        self.play(FadeIn(c_probe), run_time=0.25)
        self.play(c_probe.animate.move_to(center_in.box.get_right() + LEFT * 0.58 + DOWN * 0.1),
                  run_time=1.35, rate_func=linear)
        self.play(FadeOut(c_probe), run_time=0.25)

        # On "no marks": clean summary state of whole slice (edge marked, center dark)
        self.at("no marks")
        no_lab = T("no marks", size=26, color=TEXT, weight=BOLD).next_to(center_in.box, DOWN, buff=0.18)
        self.play(FadeIn(no_lab), run_time=0.45)
        self.finish()


# ------------------------------------------------------------------ SCENE 11: GRAD CONTROLS
class S11GradControls(SpokenScene):
    def _make_pos_control_slice(self, scale=0.46, center=ORIGIN):
        """Distinct positive-control tissue pattern (inner patch glowing, not the test slice's 12-edge ring)."""
        sl = make_tissue_slice(scale=scale, center=center,
                               show_blue=False, show_purple=False, show_glow=False, show_slide=False)
        glows = VGroup()
        # Glow in the center + inner ring (rings 0 and 1, 7 cells) — clearly distinct from the edge ring
        for c in TISSUE_CELLS:
            if c["ring"] <= 1:
                cc = sl.cell_center(c["id"])
                for dx, dy in [(-0.08 * scale * 2.0, 0.05 * scale * 2.0), (0.09 * scale * 2.0, -0.06 * scale * 2.0)]:
                    glows.add(make_glow_spot(cc + np.array([dx, dy, 0]), radius=0.082 * (scale / 0.46)))
        sl.add(glows)
        sl.glows_g = glows
        return sl

    def construct(self):
        # Start on College so hop to Graduate is visible
        badge = level_badge(2)
        tag = scope_tag("schematic")
        test_slice = make_tissue_slice(scale=0.88, center=[-2.75, -0.35, 0],
                                       show_blue=False, show_purple=False, show_glow=True)
        test_lab = T("test section", size=28, color=TEXT, weight=BOLD).next_to(test_slice, DOWN, buff=0.20)
        self.add(badge, tag, test_slice, test_lab)

        # Required cue: hop to Graduate on "a positive control"
        self.at("a positive control")
        hop_badge(self, badge, 3, run_time=0.6)

        # Show ONLY positive control on the right first (distinct inner-patch pattern + blue RNA inset)
        pos_panel = RoundedRectangle(corner_radius=0.20, width=4.8, height=4.45,
                                     stroke_color=CHOSEN_RNA, stroke_width=2.8, fill_color=BG, fill_opacity=0.88).move_to([3.15, -0.15, 0])
        pos_head = T("positive control", size=28, color=CHOSEN_RNA, weight=BOLD).move_to(pos_panel.get_top() + DOWN * 0.36)
        pos_slice = self._make_pos_control_slice(scale=0.46, center=[2.35, 0.35, 0])
        pos_note = T("known chosen RNA", size=24, color=CHOSEN_RNA).move_to([3.15, -1.35, 0])
        # Blue-RNA inset showing chosen RNA known to be present
        pos_inset_box = RoundedRectangle(corner_radius=0.12, width=1.45, height=1.35,
                                         stroke_color=CHOSEN_RNA, stroke_width=2.2,
                                         fill_color=BG, fill_opacity=0.95).move_to([4.50, 0.35, 0])
        pos_inset_cell = RegularPolygon(n=6, radius=0.48, stroke_color=TISSUE_GRAY, stroke_width=2.2,
                                        fill_color=TISSUE_GRAY, fill_opacity=0.07).move_to(pos_inset_box.get_center())
        pos_inset_rna = VGroup(
            make_rna_strip(0.30, CHOSEN_RNA, 5, angle=0.25).move_to(pos_inset_cell.get_center() + np.array([-0.10, 0.14, 0])),
            make_rna_strip(0.30, CHOSEN_RNA, 5, angle=-0.3).move_to(pos_inset_cell.get_center() + np.array([0.08, -0.14, 0])),
        )
        pos_inset_conn = Line(pos_slice.cell_center(0), pos_inset_box.get_left(),
                              color=CHOSEN_RNA, stroke_width=2.0)
        pos_inset_conn.layout_ok = True
        pos_inset = VGroup(pos_inset_box, pos_inset_cell, pos_inset_rna)
        self.play(FadeIn(pos_panel), FadeIn(pos_head), FadeIn(pos_slice.cells_g), FadeIn(pos_note), run_time=0.6)

        # On "known to contain": show the blue-RNA inset and reveal its strips
        self.at("known to contain")
        self.play(Create(pos_inset_conn), FadeIn(pos_inset, scale=0.88), run_time=0.75)

        # On "should show marks": reveal matching glowing yellow spots across the distinct patch
        self.at("should show marks")
        self.play(LaggedStartMap(FadeIn, pos_slice.glows_g, lag_ratio=0.06, scale=1.25), run_time=0.9)

        # On "may have failed": briefly switch positive control dark, tag 'unexpected result', then restore
        self.at("may have failed")
        unexp1 = T("unexpected result", size=26, color=RED, weight=BOLD).move_to([3.15, -1.85, 0])
        self.play(pos_slice.glows_g.animate.set_opacity(0.05), FadeIn(unexp1), run_time=0.4)
        self.wait(0.7)
        self.play(pos_slice.glows_g.animate.set_opacity(1.0), FadeOut(unexp1), run_time=0.45)

        # On "negative control": swap right panel to negative control
        self.at("negative control")
        neg_panel = RoundedRectangle(corner_radius=0.20, width=4.8, height=4.45,
                                     stroke_color=OTHER_RNA, stroke_width=2.8, fill_color=BG, fill_opacity=0.88).move_to([3.15, -0.15, 0])
        neg_head = T("negative control", size=28, color=OTHER_RNA, weight=BOLD).move_to(neg_panel.get_top() + DOWN * 0.36)
        neg_slice = make_tissue_slice(scale=0.44, center=[3.15, 0.55, 0],
                                      show_blue=False, show_purple=False, show_glow=False, show_slide=False)
        # Truly non-complementary DNA probe (C-T-A-C vs A-U-G-C: zero Watson-Crick or G-U pairs) + outlined tag
        rna_t = make_base_strip(["A", "U", "G", "C"], CHOSEN_RNA, tile_w=0.44, tile_h=0.40, buff=0.06, font_size=22).move_to([3.15, -1.35, 0])
        mis_tiles = make_base_strip(["C", "T", "A", "C"], PROBE_YELLOW, tile_w=0.44, tile_h=0.40, buff=0.06, font_size=22)
        mis_tag = make_outlined_tag(radius=0.11, stroke_color=PROBE_YELLOW, stroke_width=2.8).next_to(mis_tiles, RIGHT, buff=0.10)
        mis_line = Line(mis_tiles.get_right(), mis_tag.get_left(), color=PROBE_YELLOW, stroke_width=2.6)
        mis_t = VGroup(mis_tiles, mis_line, mis_tag).move_to([2.15, -0.82, 0])
        self.play(
            FadeOut(pos_panel), FadeOut(pos_head), FadeOut(pos_slice), FadeOut(pos_note),
            FadeOut(pos_inset_conn), FadeOut(pos_inset),
            FadeIn(neg_panel), FadeIn(neg_head), FadeIn(neg_slice), FadeIn(rna_t), FadeIn(mis_t),
            run_time=0.65,
        )
        # Slide mismatched tagged probe past without pairing (staying inside the panel)
        self.play(mis_t.animate.move_to([4.15, -0.82, 0]), run_time=1.45, rate_func=linear)
        self.play(FadeOut(mis_t), run_time=0.25)

        # On "unwanted labeling": briefly show a few YELLOW spots tagged 'unexpected result', then restore dark
        self.at("unwanted labeling")
        fake_spots = VGroup(*[
            make_glow_spot([3.15 + dx, 0.55 + dy, 0], radius=0.08)
            for dx, dy in [(-0.35, 0.25), (0.28, -0.15), (0.05, 0.38)]
        ])
        unexp2 = T("unexpected result", size=26, color=RED, weight=BOLD).move_to([3.15, -1.95, 0])
        self.play(FadeIn(fake_spots), FadeIn(unexp2), run_time=0.35)
        self.wait(0.65)
        self.play(FadeOut(fake_spots), FadeOut(unexp2), run_time=0.35)

        # End with test section + two small thumbnails (positive marked with distinct pattern, negative dark)
        pos_thumb = self._make_pos_control_slice(scale=0.38, center=[3.25, 1.05, 0])
        pos_tlab = T("positive control", size=24, color=CHOSEN_RNA, weight=BOLD).next_to(pos_thumb, DOWN, buff=0.14)
        neg_thumb = make_tissue_slice(scale=0.38, center=[3.25, -1.35, 0],
                                      show_blue=False, show_purple=False, show_glow=False, show_slide=False)
        neg_tlab = T("negative control", size=24, color=OTHER_RNA, weight=BOLD).next_to(neg_thumb, DOWN, buff=0.14)
        self.play(
            FadeOut(neg_panel), FadeOut(neg_head), FadeOut(neg_slice), FadeOut(rna_t),
            FadeIn(pos_thumb), FadeIn(pos_tlab), FadeIn(neg_thumb), FadeIn(neg_tlab),
            run_time=0.6,
        )
        self.finish()


# ------------------------------------------------------------------ SCENE 12: GRAD LIMIT
class S12GradLimit(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        test_slice = make_tissue_slice(scale=0.88, center=[-2.75, -0.35, 0],
                                       show_blue=False, show_purple=False, show_glow=True)
        test_lab = T("test section", size=28, color=TEXT, weight=BOLD).next_to(test_slice, DOWN, buff=0.20)
        pos_thumb = make_tissue_slice(scale=0.38, center=[3.25, 1.05, 0],
                                      show_blue=False, show_purple=False, show_glow=True, show_slide=False)
        pos_tlab = T("positive control", size=24, color=CHOSEN_RNA, weight=BOLD).next_to(pos_thumb, DOWN, buff=0.14)
        neg_thumb = make_tissue_slice(scale=0.38, center=[3.25, -1.35, 0],
                                      show_blue=False, show_purple=False, show_glow=False, show_slide=False)
        neg_tlab = T("negative control", size=24, color=OTHER_RNA, weight=BOLD).next_to(neg_thumb, DOWN, buff=0.14)
        self.add(badge, tag, test_slice, test_lab, pos_thumb, pos_tlab, neg_thumb, neg_tlab)

        # On "a dark cell": zoom inset into dark center cell first (empty outline)
        self.at("a dark cell")
        inset = _build_cell_inset("possible explanation", CHOSEN_RNA, include_blue=True, include_purple=False,
                                  blue_count=2, width=4.20, height=2.65).move_to([3.05, 0.15, 0])
        conn = Line(test_slice.cell_center(REP_CENTER_ID), inset.box.get_left(),
                    color=CHOSEN_RNA, stroke_width=2.6)
        conn.layout_ok = True
        below_lab = T("below detection", size=26, color=GOLD, weight=BOLD).next_to(inset.box, DOWN, buff=0.22)
        inset_shell = VGroup(inset.box, inset.cell, inset.head)
        self.play(
            FadeOut(pos_thumb), FadeOut(pos_tlab), FadeOut(neg_thumb), FadeOut(neg_tlab),
            Create(conn),
            FadeIn(inset_shell, scale=0.88),
            run_time=0.65,
        )

        # On "too little RNA": reveal the 2 sparse BLUE target RNA strips inside the dark cell inset
        self.at("too little RNA")
        self.play(LaggedStartMap(FadeIn, inset.blue, lag_ratio=0.35, scale=0.85), run_time=0.85)

        # On "to detect": label 'below detection'
        self.at("to detect")
        self.play(FadeIn(below_lab, shift=UP * 0.1), run_time=0.45)

        # On "And the marks": close inset while keeping the marked RNA section clear
        self.at("And the marks")
        p_panel = RoundedRectangle(corner_radius=0.18, width=3.1, height=2.0,
                                   stroke_color=TISSUE_GRAY, stroke_width=2.8, fill_color=SLIDE_FILL, fill_opacity=0.45).move_to([3.4, 1.05, 0])
        p_head = T("protein", size=28, color=TEXT, weight=BOLD).move_to(p_panel.get_top() + DOWN * 0.38)
        f_panel = RoundedRectangle(corner_radius=0.18, width=3.1, height=2.0,
                                   stroke_color=TISSUE_GRAY, stroke_width=2.8, fill_color=SLIDE_FILL, fill_opacity=0.45).move_to([3.4, -1.35, 0])
        f_head = T("cell function", size=28, color=TEXT, weight=BOLD).move_to(f_panel.get_top() + DOWN * 0.38)
        self.play(
            FadeOut(inset_shell), FadeOut(inset.blue), FadeOut(conn), FadeOut(below_lab),
            run_time=0.55,
        )

        # Bring in each panel as named so neither sits empty waiting for its label
        self.at("protein")
        self.play(FadeIn(p_panel, shift=LEFT * 0.15), FadeIn(p_head), run_time=0.55)

        self.at("what the cells do")
        self.play(FadeIn(f_panel, shift=LEFT * 0.15), FadeIn(f_head), run_time=0.55)

        # On "other tests": move a '?' into each empty panel; leave both unknown
        self.at("other tests")
        q1 = T("?", size=58, color=GOLD, weight=BOLD).move_to(p_panel.get_center() + DOWN * 0.18 + UP * 0.45)
        q2 = T("?", size=58, color=GOLD, weight=BOLD).move_to(f_panel.get_center() + DOWN * 0.18 + UP * 0.45)
        self.play(
            q1.animate.move_to(p_panel.get_center() + DOWN * 0.22),
            q2.animate.move_to(f_panel.get_center() + DOWN * 0.22),
            run_time=0.65,
            rate_func=smooth,
        )
        self.finish()


# ------------------------------------------------------------------ SCENE 13: GRAD ENABLED
class S13GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        test_slice = make_tissue_slice(scale=0.90, center=[-2.75, -0.30, 0],
                                       show_blue=False, show_purple=False, show_glow=True)
        self.add(badge, tag, test_slice)

        # 1. Developmental RNA maps (series of 3 abstract sections with changing YELLOW marks)
        self.at("map RNA patterns")
        secs = VGroup()
        for i in range(3):
            hex_s = RegularPolygon(n=6, radius=0.68, stroke_color=TISSUE_GRAY, stroke_width=2.6,
                                   fill_color=TISSUE_GRAY, fill_opacity=0.07)
            ang_sets = [[0.2, 1.3], [0.2, 1.4, 2.7, 3.8], [1.9, 3.2, 4.4, 5.5, 0.4]]
            spots = VGroup(*[
                make_glow_spot(hex_s.get_center() + np.array([0.36 * np.cos(a), 0.36 * np.sin(a), 0]), 0.08)
                for a in ang_sets[i]
            ])
            secs.add(VGroup(hex_s, spots))
        secs.arrange(RIGHT, buff=0.35).move_to([3.05, 0.15, 0])
        lab1 = T("developmental RNA maps", size=28, color=GOLD, weight=BOLD).next_to(secs, DOWN, buff=0.38)
        g1 = VGroup(secs, lab1)
        self.play(FadeIn(g1, shift=LEFT * 0.2), run_time=0.65)

        # 2. Cell-type checks (computed seeded cluster scatter + mini marked slice)
        self.at("check cell types")
        self.play(FadeOut(g1, shift=RIGHT * 0.15), run_time=0.35)
        rng = np.random.default_rng(19)
        ax_box = RoundedRectangle(corner_radius=0.14, width=2.4, height=2.2,
                                  stroke_color=TISSUE_GRAY, stroke_width=2.2, fill_color=SLIDE_FILL, fill_opacity=0.4).move_to([1.95, 0.20, 0])
        dots = VGroup()
        for cx, cy, col in [(-0.55, 0.45, CHOSEN_RNA), (0.55, 0.35, OTHER_RNA), (0.0, -0.55, PROBE_YELLOW)]:
            for _ in range(9):
                dx, dy = rng.normal(cx, 0.18), rng.normal(cy, 0.18)
                dots.add(Dot(ax_box.get_center() + np.array([dx, dy, 0]), radius=0.065, color=col))
        mini = make_tissue_slice(scale=0.36, center=[4.65, 0.20, 0],
                                 show_blue=False, show_purple=False, show_glow=True, show_slide=False)
        arrow = Arrow(ax_box.get_right() + RIGHT * 0.08, mini.get_left() + LEFT * 0.08,
                      color=TEXT, stroke_width=3.0, buff=0)
        lab2 = T("cell-type checks", size=28, color=GOLD, weight=BOLD).move_to([3.20, -1.35, 0])
        g2 = VGroup(ax_box, dots, arrow, mini, lab2)
        self.play(FadeIn(g2, shift=LEFT * 0.2), run_time=0.65)

        # Slide objects away cleanly at end of sentence
        self.at("profiling")
        self.play(g2.animate.shift(RIGHT * 2.2), FadeOut(g2), run_time=0.7, rate_func=smooth)
        self.finish()


# ------------------------------------------------------------------ SCENE 14: CLOSE
class S14Close(SpokenScene):
    def construct(self):
        tag = scope_tag("schematic")
        # Full opening slide at right, now visibly marked at the edge
        slice_mob = make_tissue_slice(scale=0.88, center=[3.65, -0.05, 0],
                                      show_blue=False, show_purple=False, show_glow=True)
        # Grow corner badge into full HopLadder at frame left (here=3)
        lad = HopLadder(
            [
                dict(level="Grade 7"),
                dict(level="High school"),
                dict(level="College"),
                dict(level="Graduate"),
            ],
            here=3, x=-6.05, y_bottom=-2.45, spacing=1.35, text_w=5.8, hex_h=0.72,
            level_size=22, title_size=22, note_size=22,
        )
        self.add(tag, slice_mob, lad)

        # Exact cues from TASK.md:
        self.at("in")
        self.play(FadeIn(lad.fill(0, "Mark a gene's message in place"), shift=RIGHT * 0.15), run_time=0.45)

        self.at("hybridization")
        self.play(FadeIn(lad.fill(1, "Matching probes stay attached"), shift=RIGHT * 0.15), run_time=0.45)

        self.at("where")
        self.play(FadeIn(lad.fill(2, "Read the pattern of marks"), shift=RIGHT * 0.15), run_time=0.40)

        self.at("gene's")
        self.play(FadeIn(lad.fill(3, "Check whether the marks are reliable"), shift=RIGHT * 0.15), run_time=0.40)

        # Briefly highlight the marked edge cell inside the tissue on "gene's RNA", then pull back on "detected"
        edge_cell = slice_mob.cell_mobs[REP_EDGE_ID]
        ring = Polygon(*edge_cell.get_vertices(), stroke_color=GOLD, stroke_width=5.0, fill_opacity=0)
        ring.layout_ok = True
        self.play(Create(ring), edge_cell.animate.set_fill(PROBE_YELLOW, opacity=0.22), run_time=0.60)

        self.at("detected")
        self.play(FadeOut(ring), edge_cell.animate.set_fill(TISSUE_GRAY, opacity=0.10), run_time=0.60)
        self.finish()


# ------------------------------------------------------------------ SCENE 15: END
class S15End(EndCard):
    LINE = "In situ hybridization maps where a gene's RNA is detected in tissue."
