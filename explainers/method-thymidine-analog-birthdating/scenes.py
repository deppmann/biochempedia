"""Thymidine Analog Birthdating — ladder film (14 scenes, ~150 s).

COLOUR MAP (one colour per concept, kept across every scene):
- SLATE  (#8294A8): tissue, untagged nuclei, old DNA strands, thymidine, Chase bar
- AMBER  (#F59E0B): thymidine analog (BrdU / EdU), matte unlit tag, realistic fluorescent tag glow
- TEAL   (#3FB8C0): S phase (active DNA copying ONLY)
- CORAL  (#E85D4A): warnings / false signals / failed controls (background, stain failed, repair, dying cell)
- GOLD   (#D4A843): ladder badge highlight & current level name (UI accent only)
- TEXT   (#F2F4F8): primary crisp white labels, neutral outlines ("Real birth"), question banner

WORLD CARRIED FROM SCENE TO SCENE:
One painted dark-field fluorescence microscopy cross-section (plate_tissue_section.png) spanning
at least 60% of frame height (basement membrane near y = -2.55, basal layer near y = -2.28,
middle layer near y = -1.0, upper layer near y = -0.1, dark sky above y = +0.8). Background
counterstained nuclei come directly from the painted plate; code never draws background
counterstained nuclei. Only active spotlighted/tagged nuclei receive code-drawn matte AMBER
fills or realistic Gaussian-halo mottled fluorescence sprites.

SCENE-BY-SCENE CHANGE LOG (what moves and what it is computed from):
- s00_g7_hook: Over plate_tissue_section.png; level badge fades in at Grade 7; dotted white
  tag outline sweeps across two basal nuclei and vanishes empty; '?' chip pulses beside upper nuclei.
- s01_title: Standard TitleCard ('Thymidine Analog Birthdating', 'Methods Library').
- s02_g7_analogy: Over plate_tissue_section.png ('living tissue (schematic)'); two basal nuclei
  highlight and one circular magnified callout pops out showing doubling SLATE DNA bars; unlit
  AMBER building blocks sweep across; newly copied bars and both basal nuclei tint matte AMBER.
- s03_hs_analog: Hex hops Grade 7 -> High school. Dimmed plate_tissue_section.png behind two
  large side-by-side cell panels (left copying basal cell, right quiet upper cell). DNA unzips
  with TEAL 'S phase' ring; SLATE thymidine tiles slot in; AMBER analog tile appears and snaps
  into the new strands paired with old SLATE strands.
- s04_hs_pulse_chase: Full-width plate_tissue_section.png + Pulse/Chase/Sample timeline. Free
  unlit AMBER dots wash across during Pulse while 3 basal nuclei (TEAL S-phase ring) take matte
  AMBER. Dots clear during Chase; one code-drawn basal cell divides and one daughter moves up.
  At Sample, top-left tag switches to 'stained section (stylized)' and stain sweep turns the 4
  tagged nuclei into realistic fluorescent AMBER glow sprites.
- s06_col_readout: Hex hops High school -> College. Over plate_tissue_section.png ('same
  staining'), right-edge brightness meter slides in. Two code-drawn basal daughters glow full
  (1.0) with matched meters. Left daughter moves up keeping 1.0. Right daughter opens circular
  inset showing 4 half-AMBER DNA molecules copying without analog and splitting into 2 half-AMBER
  + 2 all-SLATE each, then divides into two code-drawn nuclei dimmed to 0.5 matching meters.
- s07_col_predict: Over plate_tissue_section.png ('same staining', 'equal starting tags'),
  Cell A (left-center, 1.0 glow & meter) and Cell B (right-center, 0.25 glow & meter) sit in the
  same horizontal middle layer. White question banner appears across top third.
- s08_pause: PredictPause holding the exact s07_col_predict frame still for 4.5 s (no motion).
- s09_col_answer: Continues s07 frame. Banner clears; Cell A pulses with white outline and chip
  'last S phase near pulse'. Focus shifts to Cell B; one computed meter (height = 1/2^n) drops
  1 -> 1/2 -> 1/4 synced with Cell B's glow, while equation '1/2 x 1/2 = 1/4' builds step by step.
- s10_grad_controls: Hex hops College -> Graduate. Two side-by-side painted plate panels:
  left 'No analog' cross-fades plate_tissue_section.png -> plate_control_background.png (CORAL,
  'Background'); right 'Growing tissue' cross-fades plate_control_positive.png ->
  plate_tissue_section.png (CORAL, 'Control failed').
- s11_grad_limits: Over plate_tissue_section.png, two wide panels. Left CORAL panel ('Glow
  without division') stacks patched DNA ('DNA repair') and shrinking irregular AMBER nucleus
  ('Dying cell'), both kept visible. Right panel illuminates white ('Real birth') showing one
  AMBER basal cell splitting into two AMBER daughters ('Divided').
- s11b_hold: Holds the exact final frame of s11_grad_limits steady for 1.5 s.
- s13_close: Badge expands to full HopLadder at left (here=3) while plate_tissue_section.png
  with 4 realistic fluorescent AMBER nuclei drifts gently at right; all 4 rung titles illuminate.
- s14_end: Standard EndCard with exact endLine.
"""
from pathlib import Path
from PIL import Image
import numpy as np
from bp_parts import *
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Colour map
SLATE = "#8294A8"
AMBER = "#F59E0B"
TEAL = "#3FB8C0"
CORAL = "#E85D4A"
GOLD = "#D4A843"
DARK_CELL_FILL = "#121922"
CELL_STROKE = "#6E8195"
NUC_SLATE_FILL = "#3E4C5C"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Timed tags mark copied DNA",
    "Analogs enter DNA during copying",
    "Extra divisions roughly halve label",
    "Run controls and check division",
]

MEDIA_DIR = Path(__file__).resolve().parent / "media"

# Full-frame tissue plate anatomy (measured from plate_tissue_section.png / positive control)
BASAL_Y = -2.12
MID_Y = -1.02
UPPER_Y = -0.15


# ------------------------------------------------------------------ Painted plates & sprites
def plate_bg(filename="plate_tissue_section.png", opacity=1.0, z=-20):
    """Load a full-frame painted plate at normal scale (zero zoom distortion)."""
    img = ImageMobject(str(MEDIA_DIR / filename))
    img.set_width(config.frame_width)
    if img.height < config.frame_height:
        img.set_height(config.frame_height)
    img.move_to(ORIGIN)
    img.set_opacity(opacity)
    img.set_z_index(z)
    img.layout_ok = True
    return img


def cropped_plate_panel(filename, width, height, y_top_frac=0.18, y_bot_frac=1.0):
    """Load a painted plate cropped vertically to remove empty sky while keeping all 5 basal
    nuclei aligned 1:1 across matched plates."""
    pil_im = Image.open(MEDIA_DIR / filename).convert("RGB")
    W, H = pil_im.size
    y0 = int(y_top_frac * H)
    y1 = int(y_bot_frac * H)
    crop = pil_im.crop((0, y0, W, y1))
    arr = np.array(crop)
    mob = ImageMobject(arr)
    mob.scale_to_fit_width(width)
    if mob.height > height:
        mob.scale_to_fit_height(height)
    mob.layout_ok = True
    return mob


def make_glow_sprite(radius=0.32, intensity=1.0, seed=7, size_px=192):
    """Realistic fluorescent AMBER nucleus sprite:
    - Soft outer Gaussian halo
    - Oval chromatin body matching epithelial basal/middle nuclei
    - Deterministic mottled sub-nuclear chromatin foci
    - Subtle optical shot noise
    Intensity scales alpha/brightness linearly (1.0 = full, 0.5 = half, 0.25 = quarter).
    """
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[-1:1:size_px * 1j, -1:1:size_px * 1j]
    # Slight vertical oval matching the plate nuclei
    r2 = (xx / 0.44) ** 2 + (yy / 0.52) ** 2

    # Soft Gaussian halo extending smoothly to zero before sprite edge
    halo = np.exp(-0.5 * (r2 / 0.95)) * 0.52
    core_halo = np.exp(-0.5 * (r2 / 0.28)) * 0.40

    # Chromatin oval mask with soft optical PSF blur edge
    nuc_mask = np.clip((1.15 - np.sqrt(r2)) / 0.35, 0.0, 1.0)
    nuc_mask = nuc_mask * nuc_mask * (3 - 2 * nuc_mask)

    # Mottled sub-nuclear chromatin foci
    foci = np.zeros_like(xx)
    n_foci = 10
    for _ in range(n_foci):
        ang = rng.uniform(0, TAU)
        dist = rng.uniform(0.0, 0.36)
        fx = dist * np.cos(ang) * 0.9
        fy = dist * np.sin(ang) * 1.1
        sig = rng.uniform(0.045, 0.11)
        amp = rng.uniform(0.35, 0.95)
        foci += amp * np.exp(-(((xx - fx) ** 2 + (yy - fy) ** 2) / (2 * sig ** 2)))
    foci = np.clip(foci / 1.35, 0.0, 1.0)

    # Subtle optical shot noise inside tissue
    noise = rng.normal(0.0, 0.035, size=xx.shape)

    # Combine intensity field
    field = halo + nuc_mask * (0.34 + 0.78 * foci) + core_halo * 0.25 + noise * (halo + nuc_mask * 0.5)
    # Taper to zero near edges so no square boundary ever shows
    edge_fade = np.clip((0.96 - np.maximum(np.abs(xx), np.abs(yy))) / 0.20, 0.0, 1.0)
    field = np.clip(field * edge_fade, 0.0, 1.0)

    # Amber fluorescence color ramp: warm amber body -> golden-bright chromatin hotspots
    r_ch = np.clip(245 * (0.85 + 0.15 * foci) + 10 * field, 0, 255)
    g_ch = np.clip(145 + 75 * (foci ** 1.3) * nuc_mask, 0, 255)
    b_ch = np.clip(10 + 55 * (foci ** 2.2) * nuc_mask, 0, 255)
    a_ch = np.clip(field * 255.0 * float(np.clip(intensity, 0.0, 1.0)), 0, 255)

    rgba = np.stack([r_ch, g_ch, b_ch, a_ch], axis=-1).astype(np.uint8)
    mob = ImageMobject(rgba)
    mob.set_width(radius * 4.2)
    mob.layout_ok = True
    return mob


def make_code_cell(center, intensity=1.0, seed=7, mode="glow",
                   body_w=0.80, body_h=0.92, nuc_rx=0.22, nuc_ry=0.27,
                   s_phase=False, outline_color=None):
    """Code-drawn cell (outline + nucleus + optional glow sprite) laid over the plate.
    Every cell that divides or moves uses this so its glow always stays inside its cell.
    mode: "glow" (realistic fluorescent AMBER sprite), "matte" (solid unlit AMBER),
          "slate" (dim unlit slate nucleus).
    """
    c = np.array(center, dtype=float)
    stroke_c = outline_color if outline_color is not None else CELL_STROKE
    body = RoundedRectangle(
        corner_radius=0.26, width=body_w, height=body_h,
        stroke_color=stroke_c, stroke_width=2.6 if outline_color else 2.2,
        fill_color=DARK_CELL_FILL, fill_opacity=0.88,
    ).move_to(c)
    body.layout_ok = True

    if mode == "matte":
        nuc = Ellipse(
            width=nuc_rx * 2, height=nuc_ry * 2,
            stroke_color=AMBER, stroke_width=1.8,
            fill_color=AMBER, fill_opacity=0.78,
        ).move_to(c)
    elif mode == "slate":
        nuc = Ellipse(
            width=nuc_rx * 2, height=nuc_ry * 2,
            stroke_color=SLATE, stroke_width=1.4,
            fill_color=NUC_SLATE_FILL, fill_opacity=0.92,
        ).move_to(c)
    else:
        nuc = Ellipse(
            width=nuc_rx * 2, height=nuc_ry * 2,
            stroke_color=SLATE, stroke_width=1.2,
            fill_color=NUC_SLATE_FILL, fill_opacity=0.90,
        ).move_to(c)
    nuc.layout_ok = True

    g = Group(body, nuc)
    g.body = body
    g.nuc = nuc
    g.glow = None
    g.ring = None

    if mode == "glow":
        glow = make_glow_sprite(radius=max(nuc_rx, nuc_ry) * 1.15, intensity=intensity, seed=seed)
        glow.move_to(c)
        g.add(glow)
        g.glow = glow

    if s_phase:
        ring = Ellipse(
            width=nuc_rx * 2 + 0.24, height=nuc_ry * 2 + 0.24,
            stroke_color=TEAL, stroke_width=3.6, fill_opacity=0.0,
        ).move_to(c)
        ring.layout_ok = True
        g.add(ring)
        g.ring = ring

    return g


# ------------------------------------------------------------------ Shared UI helpers
def level_badge(level_index=0):
    """Mini HopLadder in the top-left corner (inside x -6.3..-3.6, y 1.7..3.5).
    Four rungs, simplest at bottom; current rung in GOLD; Hex standing on it.
    Level name sits to the right in GOLD, bold, size 32.
    """
    x = -5.95
    y_bot = 1.95
    spacing = 0.42
    half = 0.22
    top = y_bot + 3 * spacing

    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, top + 0.22, 0],
             color=TEXT, stroke_width=3.2)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=3.8)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold_rung = Line(
        [x - half * 0.85, y_bot + level_index * spacing, 0],
        [x + half * 0.85, y_bot + level_index * spacing, 0],
        color=GOLD, stroke_width=5.0,
    )
    gold_rung.set_cap_style(CapStyleType.ROUND)
    gold_rung.layout_ok = True

    hx = hex_mascot(0.36)
    hx.layout_ok = True
    stand_pos = lambda idx: np.array([x, y_bot + idx * spacing + hx.height / 2 + 0.03, 0.0])
    hx.move_to(stand_pos(level_index))

    lab_x = x + half + 0.18
    lab_y = (y_bot + top) / 2
    label = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    label.move_to([lab_x, lab_y, 0], aligned_edge=LEFT)
    if label.get_right()[0] > -3.55:
        label.scale_to_fit_width(-3.55 - lab_x)
        label.move_to([lab_x, lab_y, 0], aligned_edge=LEFT)

    g = VGroup(rails, rungs, gold_rung, hx, label)
    g.rails = rails
    g.rungs = rungs
    g.gold_rung = gold_rung
    g.hex = hx
    g.label = label
    g.level_index = level_index
    g.x_center = x
    g.y_bot = y_bot
    g.spacing = spacing
    g.half = half
    g.lab_x = lab_x
    g.lab_y = lab_y
    g.stand_pos = stand_pos
    g.set_z_index(10)
    return g


def hop_badge(scene, badge, new_level):
    """Hop Hex up one rung, move gold highlight, swap level name, single 1.18x pulse."""
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_level], size=32, color=GOLD, weight=BOLD)
    new_label.move_to([badge.lab_x, badge.lab_y, 0], aligned_edge=LEFT)
    if new_label.get_right()[0] > -3.55:
        new_label.scale_to_fit_width(-3.55 - badge.lab_x)
        new_label.move_to([badge.lab_x, badge.lab_y, 0], aligned_edge=LEFT)
    new_label.set_z_index(10)

    y_new = badge.y_bot + new_level * badge.spacing
    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(badge.stand_pos(new_level)),
        badge.gold_rung.animate.move_to([badge.x_center, y_new, 0]),
        swap(old_label, new_label, run_time=0.6),
        run_time=0.6,
        rate_func=smooth,
    )
    badge.label = new_label
    badge.level_index = new_level
    badge.remove(old_label)
    badge.add(new_label)
    scene.play(
        badge.animate.scale(1.18),
        rate_func=there_and_back,
        run_time=0.22,
    )


def top_left_tag(text, y=1.36, color=TEXT, size=24):
    """Phone-readable subtle tag placed neatly below the corner level badge in the dark sky."""
    t = T(text, size=size, color=color, weight=BOLD)
    pad_x, pad_y = 0.16, 0.08
    box = RoundedRectangle(
        corner_radius=0.10, width=t.width + 2 * pad_x, height=t.height + 2 * pad_y,
        stroke_color=SLATE, stroke_width=1.6, fill_color="#0D131A", fill_opacity=0.80,
    )
    box.layout_ok = True
    g = VGroup(box, t.move_to(box))
    g.move_to([-6.32, y, 0], aligned_edge=LEFT)
    g.set_z_index(10)
    return g


def vertical_meter(tracker, bottom_center, height=1.65, width=0.42, label="", top_label=None):
    """Compact vertical brightness meter linked directly to a ValueTracker (0..1)."""
    bc = np.array(bottom_center, dtype=float)
    frame = Rectangle(width=width, height=height, stroke_color=TEXT, stroke_width=2.6,
                      fill_color="#0E141C", fill_opacity=0.85)
    frame.move_to(bc + UP * height / 2)
    frame.layout_ok = True

    def make_fill():
        v = float(np.clip(tracker.get_value(), 0.015, 1.0))
        h = height * v
        bot = frame.get_bottom()
        r = Rectangle(width=width - 0.06, height=h, stroke_width=0,
                      fill_color=AMBER, fill_opacity=0.95)
        r.move_to(bot + UP * (h / 2 + 0.01))
        r.layout_ok = True
        return r

    fill = always_redraw(make_fill)
    g = VGroup(frame, fill)
    g.frame = frame
    g.fill = fill
    if label:
        lb = T(label, size=24, color=TEXT, weight=BOLD).next_to(frame, DOWN, buff=0.12)
        g.add(lb)
        g.label = lb
    if top_label:
        tl = T(top_label, size=24, color=TEXT, weight=BOLD).next_to(frame, UP, buff=0.12)
        g.add(tl)
        g.top_label = tl
    g.set_z_index(8)
    return g


def make_dna_pair(center, width=1.85, sep=0.22, top_color=SLATE, bot_color=SLATE,
                  tiles_top=False, tiles_bot=False, tile_color=AMBER):
    """Clean schematic double-bar DNA strand with optional building-block tiles."""
    c = np.array(center, dtype=float)
    top_bar = Line(c + LEFT * width / 2 + UP * sep / 2, c + RIGHT * width / 2 + UP * sep / 2,
                   color=top_color, stroke_width=6.0)
    bot_bar = Line(c + LEFT * width / 2 + DOWN * sep / 2, c + RIGHT * width / 2 + DOWN * sep / 2,
                   color=bot_color, stroke_width=6.0)
    for b in (top_bar, bot_bar):
        b.set_cap_style(CapStyleType.ROUND)
    g = VGroup(top_bar, bot_bar)
    if tiles_top:
        for i in range(6):
            tx = c[0] - width * 0.40 + i * (width * 0.80 / 5)
            tile = Rectangle(width=0.20, height=0.13, stroke_color=BG, stroke_width=1.0,
                             fill_color=tile_color, fill_opacity=1.0).move_to([tx, c[1] + sep / 2, 0])
            g.add(tile)
    if tiles_bot:
        for i in range(6):
            tx = c[0] - width * 0.40 + i * (width * 0.80 / 5)
            tile = Rectangle(width=0.20, height=0.13, stroke_color=BG, stroke_width=1.0,
                             fill_color=tile_color, fill_opacity=1.0).move_to([tx, c[1] - sep / 2, 0])
            g.add(tile)
    return g


# ------------------------------------------------------------------ S00 Hook
class S00G7Hook(SpokenScene):
    def construct(self):
        bg = plate_bg("plate_tissue_section.png")
        badge = level_badge(0)
        tag = top_left_tag("stained tissue section (stylized)")

        self.add(bg)
        self.play(FadeIn(badge), FadeIn(tag), run_time=0.7)

        # On 'no date stamps': faint dotted WHITE tag outline sweeps across two basal nuclei and vanishes empty
        self.at("no date stamps")
        sweep_rect = DashedVMobject(
            RoundedRectangle(corner_radius=0.14, width=1.15, height=0.80,
                             stroke_color=TEXT, stroke_width=3.2, fill_opacity=0.0),
            num_dashes=20,
        )
        sweep_rect.move_to([-2.3, BASAL_Y, 0])
        self.play(FadeIn(sweep_rect), run_time=0.25)
        self.play(sweep_rect.animate.move_to([0.9, BASAL_Y, 0]), run_time=1.05, rate_func=smooth)
        self.play(FadeOut(sweep_rect), run_time=0.35)

        # On 'when each cell was born': crisp WHITE '?' chip appears and pulses gently beside upper-layer nuclei
        self.at("when each cell was born")
        q_chip = boxed_label("?", color=TEXT, size=46, box=(0.88, 0.88), stroke=3.2, fill_opacity=0.22)
        q_chip.move_to([2.45, UPPER_Y + 0.35, 0])
        q_chip.set_z_index(8)
        self.play(FadeIn(q_chip, scale=0.85), run_time=0.45)
        self.play(q_chip.animate.scale(1.12), rate_func=there_and_back, run_time=0.55)
        self.play(q_chip.animate.scale(1.10), rate_func=there_and_back, run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S01 Title
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Thymidine Analog Birthdating"


# ------------------------------------------------------------------ S02 Grade 7 mechanism
class S02G7Analogy(SpokenScene):
    def construct(self):
        bg = plate_bg("plate_tissue_section.png")
        badge = level_badge(0)
        tag = top_left_tag("living tissue (schematic)")
        self.add(bg, badge, tag)

        # Two basal-layer cell positions along the basement membrane
        c1_pos = np.array([-1.65, BASAL_Y, 0.0])
        c2_pos = np.array([1.55, BASAL_Y, 0.0])

        # Highlight rings for the two copying basal nuclei
        hl1 = Ellipse(width=0.68, height=0.76, stroke_color=TEXT, stroke_width=2.8, fill_opacity=0.0).move_to(c1_pos)
        hl2 = Ellipse(width=0.68, height=0.76, stroke_color=TEXT, stroke_width=2.8, fill_opacity=0.0).move_to(c2_pos)
        hl1.layout_ok = True
        hl2.layout_ok = True

        # Large circular magnified callout positioned in empty dark sky above tissue
        call_center = np.array([0.0, 1.85, 0.0])
        call_r = 1.52
        callout = Circle(radius=call_r, stroke_color=TEXT, stroke_width=3.2,
                         fill_color="#0F1620", fill_opacity=0.96).move_to(call_center)
        callout.layout_ok = True
        lead_l = Line(c1_pos + UP * 0.34, call_center + LEFT * call_r * 0.68 + DOWN * call_r * 0.72,
                      color=TEXT, stroke_width=2.2)
        lead_r = Line(c1_pos + RIGHT * 0.25 + UP * 0.25, call_center + RIGHT * call_r * 0.36 + DOWN * call_r * 0.92,
                      color=TEXT, stroke_width=2.2)
        lead_l.layout_ok = True
        lead_r.layout_ok = True
        copy_tag = T("copying DNA", size=28, color=TEXT, weight=BOLD).next_to(callout, RIGHT, buff=0.35)

        # ONE gray double strand inside the callout, just starting to open at its right end
        def open_strand(sep=0.26, half_w=1.07, spread=0.0):
            cy = call_center
            top = VMobject(color=SLATE, stroke_width=6.0)
            bot = VMobject(color=SLATE, stroke_width=6.0)
            top.set_points_as_corners([cy + [-half_w, sep / 2, 0], cy + [0.15, sep / 2, 0],
                                       cy + [0.6, sep / 2 + 0.10 + spread * 0.4, 0],
                                       cy + [half_w, sep / 2 + 0.22 + spread, 0]])
            bot.set_points_as_corners([cy + [-half_w, -sep / 2, 0], cy + [0.15, -sep / 2, 0],
                                       cy + [0.6, -sep / 2 - 0.10 - spread * 0.4, 0],
                                       cy + [half_w, -sep / 2 - 0.22 - spread, 0]])
            for q in (top, bot):
                q.set_cap_style(CapStyleType.ROUND)
            return VGroup(top, bot)
        strand = open_strand()
        # final two double strands (each = one old gray strand + one new amber strand)
        fin_top = make_dna_pair(call_center + UP * 0.44, width=2.15, sep=0.26,
                                top_color=SLATE, bot_color=AMBER, tiles_bot=True, tile_color=AMBER)
        fin_bot = make_dna_pair(call_center + DOWN * 0.44, width=2.15, sep=0.26,
                                top_color=AMBER, bot_color=SLATE, tiles_top=True, tile_color=AMBER)

        self.at("cells copy their dna before dividing")
        self.play(Create(hl1), Create(hl2), run_time=0.5)
        self.play(
            FadeIn(lead_l), FadeIn(lead_r),
            FadeIn(callout, scale=0.88),
            FadeIn(strand),
            FadeIn(copy_tag),
            run_time=0.75,
        )

        # On 'Supply tagged DNA building blocks briefly': translucent horizontal sweep of solid unlit AMBER particles
        self.at("supply tagged dna building blocks briefly")
        rng = np.random.default_rng(11)
        particles = VGroup()
        for _ in range(34):
            px = rng.uniform(-9.2, -5.8)
            py = rng.uniform(-2.65, 0.35)
            sq = Square(side_length=rng.uniform(0.14, 0.20), stroke_width=0,
                        fill_color=AMBER, fill_opacity=rng.uniform(0.60, 0.88)).move_to([px, py, 0])
            sq.layout_ok = True
            particles.add(sq)
        band = Rectangle(width=4.6, height=3.15, stroke_width=0,
                         fill_color=AMBER, fill_opacity=0.10).move_to([-7.5, -1.15, 0])
        band.layout_ok = True
        sweep = VGroup(band, particles)
        sweep.set_z_index(4)
        self.add(sweep)
        blocks = VGroup(*[
            Rectangle(width=0.20, height=0.13, stroke_color=BG, stroke_width=1.0,
                      fill_color=AMBER, fill_opacity=1.0).move_to(call_center + [-0.9 + 0.36 * k, 1.28 if k % 2 else -1.28, 0])
            for k in range(6)])
        blocks.set_z_index(6)
        for q in blocks:
            q.layout_ok = True
        self.play(sweep.animate.shift(RIGHT * 14.8), run_time=2.3, rate_func=linear)
        self.play(FadeOut(sweep), FadeIn(blocks), run_time=0.35)
        self.play(blocks.animate.arrange(RIGHT, buff=0.12).move_to(call_center + DOWN * 1.0 + RIGHT * 0.3),
                  run_time=0.5)

        # On 'DNA copied then carries the tag': lock large matte AMBER blocks on newly doubled strands
        # and gently tint the two active basal nuclei matte AMBER (unlit, not glowing yet!)
        self.at("dna copied then carries the tag")
        matte1 = Ellipse(width=0.46, height=0.56, stroke_color=AMBER, stroke_width=1.6,
                         fill_color=AMBER, fill_opacity=0.78).move_to(c1_pos)
        matte2 = Ellipse(width=0.46, height=0.56, stroke_color=AMBER, stroke_width=1.6,
                         fill_color=AMBER, fill_opacity=0.78).move_to(c2_pos)
        matte1.layout_ok = True
        matte2.layout_ok = True
        self.play(
            Transform(strand[0], fin_top[0]),
            Transform(strand[1], fin_bot[1]),
            ReplacementTransform(blocks, VGroup(fin_top[1], *fin_top[2:], fin_bot[0], *fin_bot[2:])),
            FadeIn(matte1), FadeIn(matte2),
            FadeOut(hl1), FadeOut(hl2),
            run_time=1.0,
        )
        self.finish()


# ------------------------------------------------------------------ S03 High school: analog
class S03HsAnalog(SpokenScene):
    def construct(self):
        bg = plate_bg("plate_tissue_section.png", opacity=0.35)
        badge = level_badge(0)
        self.add(bg, badge)

        # Two large side-by-side rounded-box magnified cell panels
        l_box = RoundedRectangle(corner_radius=0.35, width=6.05, height=4.45,
                                 stroke_color=SLATE, stroke_width=3.0,
                                 fill_color="#0F1620", fill_opacity=0.92).move_to([-2.95, -0.65, 0])
        r_box = RoundedRectangle(corner_radius=0.35, width=4.35, height=4.45,
                                 stroke_color=SLATE, stroke_width=2.6,
                                 fill_color="#0F1620", fill_opacity=0.88).move_to([3.45, -0.65, 0])
        l_title = T("Copying basal cell", size=28, color=TEXT, weight=BOLD).next_to(l_box, UP, buff=0.18)
        r_title = T("Quiet upper cell", size=28, color=SLATE, weight=BOLD).next_to(r_box, UP, buff=0.18)

        # Left cell: double strand starting closed
        lc = l_box.get_center()
        top_s = Line(lc + LEFT * 2.15 + UP * 0.20, lc + RIGHT * 2.15 + UP * 0.20, color=SLATE, stroke_width=7)
        bot_s = Line(lc + LEFT * 2.15 + DOWN * 0.20, lc + RIGHT * 2.15 + DOWN * 0.20, color=SLATE, stroke_width=7)
        for s in (top_s, bot_s):
            s.set_cap_style(CapStyleType.ROUND)

        # Right cell: quiet dim slate nucleus & DNA
        rc = r_box.get_center()
        quiet_nuc = Ellipse(width=2.1, height=2.45, stroke_color=SLATE, stroke_width=2.2,
                            fill_color=NUC_SLATE_FILL, fill_opacity=0.45).move_to(rc)
        q_dna = make_dna_pair(rc, width=1.45, sep=0.20, top_color=SLATE, bot_color=SLATE)
        quiet_label = T("no copying", size=26, color=SLATE, weight=BOLD).next_to(quiet_nuc, DOWN, buff=0.22)

        self.add(l_box, r_box, l_title, r_title, top_s, bot_s, quiet_nuc, q_dna, quiet_label)

        # Hex hops Grade 7 -> High school on 'cells copy all'
        self.at("cells copy all")
        hop_badge(self, badge, 1)

        # On 'S phase': unzip horizontally + TEAL 'S phase' ring and label
        self.at("s phase")
        s_ring = RoundedRectangle(corner_radius=0.38, width=5.65, height=3.85,
                                  stroke_color=TEAL, stroke_width=4.2, fill_opacity=0.0).move_to(lc)
        s_ring.layout_ok = True
        s_lab = T("S phase", size=28, color=TEAL, weight=BOLD).move_to([lc[0], lc[1] + 1.48, 0])
        self.play(
            Create(s_ring), FadeIn(s_lab),
            top_s.animate.shift(UP * 0.72),
            bot_s.animate.shift(DOWN * 0.72),
            run_time=0.9,
        )

        # On 'thymidine': small SLATE rectangular tiles slot along the new strands
        self.at("thymidine")
        n_tiles = 6
        xs = np.linspace(lc[0] - 1.65, lc[0] + 1.65, n_tiles)
        new_top_y = lc[1] + 0.56
        new_bot_y = lc[1] - 0.56
        thym_tiles = VGroup()
        for x in xs:
            thym_tiles.add(
                Rectangle(width=0.38, height=0.20, stroke_color=BG, stroke_width=1.4,
                          fill_color=SLATE, fill_opacity=1.0).move_to([x, new_top_y, 0]),
                Rectangle(width=0.38, height=0.20, stroke_color=BG, stroke_width=1.4,
                          fill_color=SLATE, fill_opacity=1.0).move_to([x, new_bot_y, 0]),
            )
        thym_sample = Rectangle(width=0.42, height=0.24, stroke_color=TEXT, stroke_width=1.6,
                                fill_color=SLATE, fill_opacity=1.0).move_to([-4.65, -3.28, 0])
        thym_lab = T("thymidine", size=28, color=TEXT, weight=BOLD).next_to(thym_sample, RIGHT, buff=0.18)
        self.play(FadeIn(thym_tiles, lag_ratio=0.06), FadeIn(thym_sample), FadeIn(thym_lab), run_time=0.95)

        # On 'Lookalikes called analogs': AMBER lookalike tile appears beside thymidine, then snaps in
        self.at("lookalikes called analogs")
        analog_sample = Rectangle(width=0.42, height=0.24, stroke_color=TEXT, stroke_width=1.6,
                                  fill_color=AMBER, fill_opacity=1.0).move_to([-0.55, -3.28, 0])
        analog_lab = T("analog (BrdU / EdU)", size=28, color=TEXT, weight=BOLD).next_to(analog_sample, RIGHT, buff=0.18)
        self.play(FadeIn(analog_sample), FadeIn(analog_lab), run_time=0.55)

        # Replace thymidine tiles with AMBER tiles along the new strands (old SLATE paired with new AMBER)
        amber_tiles = VGroup()
        for x in xs:
            amber_tiles.add(
                Rectangle(width=0.38, height=0.20, stroke_color=BG, stroke_width=1.4,
                          fill_color=AMBER, fill_opacity=1.0).move_to([x, new_top_y, 0]),
                Rectangle(width=0.38, height=0.20, stroke_color=BG, stroke_width=1.4,
                          fill_color=AMBER, fill_opacity=1.0).move_to([x, new_bot_y, 0]),
            )
        new_top_bar = Line(lc + LEFT * 2.15 + UP * new_top_y - UP * lc[1],
                           lc + RIGHT * 2.15 + UP * new_top_y - UP * lc[1], color=AMBER, stroke_width=3.5)
        new_bot_bar = Line(lc + LEFT * 2.15 + UP * new_bot_y - UP * lc[1],
                           lc + RIGHT * 2.15 + UP * new_bot_y - UP * lc[1], color=AMBER, stroke_width=3.5)
        self.play(
            ReplacementTransform(thym_tiles, amber_tiles),
            Create(new_top_bar), Create(new_bot_bar),
            run_time=1.0,
        )

        # On 'records DNA copying': highlight quiet upper cell stays dim SLATE with no AMBER tiles
        self.at("records dna copying")
        quiet_note = T("no AMBER tag", size=26, color=SLATE, weight=BOLD).move_to(quiet_label.get_center())
        self.play(
            FadeOut(quiet_label),
            r_box.animate.set_stroke(color=TEXT, width=3.0),
            run_time=0.30,
        )
        self.play(
            FadeIn(quiet_note),
            run_time=0.35,
        )
        self.finish()


# ------------------------------------------------------------------ S04 High school: pulse & chase
class S04HsPulseChase(SpokenScene):
    def construct(self):
        bg = plate_bg("plate_tissue_section.png")
        badge = level_badge(1)
        tag_live = top_left_tag("living tissue (schematic)")
        tag_stained = top_left_tag("stained section (stylized)")

        # Bottom horizontal timeline bar: Pulse (short AMBER), Chase (long SLATE), Sample tick
        tl_y = -3.32
        x0, x_pulse, x_chase = -5.6, -3.2, 5.2
        bar_pulse = Rectangle(width=x_pulse - x0, height=0.22, stroke_width=0,
                              fill_color=AMBER, fill_opacity=0.95).move_to([(x0 + x_pulse) / 2, tl_y, 0])
        bar_chase = Rectangle(width=x_chase - x_pulse, height=0.22, stroke_width=0,
                              fill_color=SLATE, fill_opacity=0.80).move_to([(x_pulse + x_chase) / 2, tl_y, 0])
        sample_tick = Line([x_chase, tl_y - 0.22, 0], [x_chase, tl_y + 0.22, 0], color=TEXT, stroke_width=4.0)
        lab_pulse = T("Pulse", size=26, color=AMBER, weight=BOLD).next_to(bar_pulse, UP, buff=0.10)
        lab_chase = T("Chase", size=26, color=TEXT, weight=BOLD).next_to(bar_chase, UP, buff=0.10)
        lab_sample = T("Sample", size=26, color=TEXT, weight=BOLD).next_to(sample_tick, RIGHT, buff=0.16)
        marker = Dot([x0, tl_y, 0], radius=0.15, color=TEXT)
        timeline = VGroup(bar_pulse, bar_chase, sample_tick, lab_pulse, lab_chase, lab_sample, marker)
        timeline.set_z_index(12)

        self.add(bg, badge, tag_live, timeline)

        # Three dividing basal-layer cells along the basement membrane (code-drawn so they can move/divide cleanly)
        p1 = np.array([-3.48, BASAL_Y, 0.0])
        p2 = np.array([0.77, BASAL_Y, 0.0])   # this one will divide once and one daughter will drift up
        p3 = np.array([3.29, BASAL_Y, 0.0])

        c1_matte = make_code_cell(p1, mode="matte", s_phase=False)
        c2_matte = make_code_cell(p2, mode="matte", s_phase=False)
        c3_matte = make_code_cell(p3, mode="matte", s_phase=False)

        def make_s_ring(center):
            ring = Ellipse(
                width=0.22 * 2 + 0.24, height=0.27 * 2 + 0.24,
                stroke_color=TEAL, stroke_width=3.6, fill_opacity=0.0,
            ).move_to(center)
            ring.layout_ok = True
            return ring

        r1, r2, r3 = make_s_ring(p1), make_s_ring(p2), make_s_ring(p3)

        # Sparse free unlit AMBER dots during Pulse
        rng = np.random.default_rng(23)
        free_dots = VGroup(*[
            Dot([rng.uniform(-5.9, 5.9), rng.uniform(-2.6, 0.4), 0],
                radius=rng.uniform(0.055, 0.085), color=AMBER).set_opacity(0.75)
            for _ in range(38)
        ])
        for d in free_dots:
            d.layout_ok = True
        free_dots.set_z_index(3)

        self.at("short pulse supplies analog")
        self.play(
            marker.animate.move_to([x_pulse, tl_y, 0]),
            FadeIn(free_dots, lag_ratio=0.02),
            FadeIn(c1_matte), FadeIn(c2_matte), FadeIn(c3_matte),
            FadeIn(r1), FadeIn(r2), FadeIn(r3),
            run_time=1.8, rate_func=smooth,
        )

        # Chase begins
        self.at("the chase is the wait after")
        self.play(marker.animate.move_to([(x_pulse + x_chase) * 0.45, tl_y, 0]), run_time=1.2, rate_func=linear)

        # Leftover analog clears completely
        self.at("leftover analog clears")
        self.play(
            FadeOut(free_dots),
            marker.animate.move_to([(x_pulse + x_chase) * 0.68, tl_y, 0]),
            run_time=1.1, rate_func=smooth,
        )

        # Tagged cells divide or move (TEAL S-phase rings clear; code-drawn cell divides into two; one daughter drifts up)
        self.at("tagged cells divide or move")
        c1_clean = make_code_cell(p1, mode="matte", s_phase=False)
        c2_d1_pos = np.array([0.42, BASAL_Y, 0.0])
        c2_d2_pos = np.array([1.15, MID_Y, 0.0])
        c3_clean = make_code_cell(p3, mode="matte", s_phase=False)

        c2_split_start = make_code_cell(p2 + LEFT * 0.30, mode="matte", s_phase=False)
        c2_split_right = make_code_cell(p2 + RIGHT * 0.30, mode="matte", s_phase=False)

        self.play(
            FadeOut(r1), FadeOut(r2), FadeOut(r3),
            marker.animate.move_to([(x_pulse + x_chase) * 0.88, tl_y, 0]),
            run_time=0.45,
        )
        self.remove(c1_matte, c2_matte, c3_matte)
        self.add(c1_clean, c2_split_start, c2_split_right, c3_clean)
        self.play(
            c2_split_start.animate.move_to(c2_d1_pos),
            c2_split_right.animate.move_to(c2_d2_pos),
            marker.animate.move_to([x_chase - 0.12, tl_y, 0]),
            run_time=1.3, rate_func=smooth,
        )

        # Sample: swap top-left tag to 'stained section (stylized)', soft stain-wash sweep,
        # and transform the 4 tagged nuclei into realistic fluorescent AMBER glow sprites!
        self.at("a fluorescent stain reveals the hidden tag")
        stain_bar = Rectangle(width=1.8, height=5.0, stroke_width=0,
                              fill_color=AMBER, fill_opacity=0.14).move_to([-8.0, -1.0, 0])
        stain_bar.layout_ok = True
        stain_bar.set_z_index(7)

        c1_glow = make_code_cell(p1, mode="glow", intensity=1.0, seed=101)
        c2_d1_glow = make_code_cell(c2_d1_pos, mode="glow", intensity=0.55, seed=102)
        c2_d2_glow = make_code_cell(c2_d2_pos, mode="glow", intensity=0.55, seed=103)
        c3_glow = make_code_cell(p3, mode="glow", intensity=1.0, seed=104)

        self.add(stain_bar)
        self.play(
            marker.animate.move_to([x_chase, tl_y, 0]),
            swap(tag_live, tag_stained, run_time=0.5),
            stain_bar.animate.move_to([8.0, -1.0, 0]),
            FadeOut(c1_clean), FadeIn(c1_glow),
            FadeOut(c2_split_start), FadeIn(c2_d1_glow),
            FadeOut(c2_split_right), FadeIn(c2_d2_glow),
            FadeOut(c3_clean), FadeIn(c3_glow),
            run_time=1.4, rate_func=smooth,
        )
        self.remove(stain_bar)
        self.finish()


# ------------------------------------------------------------------ S06 College: readout & halving
class S06ColReadout(SpokenScene):
    def construct(self):
        bg = plate_bg("plate_tissue_section.png")
        badge = level_badge(1)
        tag = top_left_tag("living tissue (schematic)")
        tag_same = top_left_tag("same staining")
        self.add(bg, badge, tag)

        # Hop High school -> College on 'how does glow'
        self.at("how does glow")
        hop_badge(self, badge, 2)

        # Right-edge vertical brightness meter on 'brightness tracks how much tag remains'
        self.at("brightness tracks how much tag remains")
        t_ref = ValueTracker(1.0)
        ref_meter = vertical_meter(t_ref, [5.65, -2.1, 0], height=2.3, width=0.44, label="tag")
        ref_lab = T("brightness =\nremaining tag", size=24, color=TEXT, weight=BOLD).next_to(ref_meter.frame, UP, buff=0.16)
        if ref_lab.get_right()[0] > 6.6:
            ref_lab.shift(LEFT * (ref_lab.get_right()[0] - 6.6))
        self.play(FadeIn(ref_meter), FadeIn(ref_lab), run_time=0.65)

        # Two freshly divided basal-layer daughters with matched bright AMBER glow + meters at 1.0
        self.at("two daughters start with equal tags")
        d1_pos = np.array([-2.25, BASAL_Y, 0.0])
        d2_pos = np.array([1.75, BASAL_Y, 0.0])
        d1_cell = make_code_cell(d1_pos, mode="matte")
        d2_cell = make_code_cell(d2_pos, mode="matte")
        t1 = ValueTracker(1.0)
        t2 = ValueTracker(1.0)
        m1 = vertical_meter(t1, d1_pos + LEFT * 0.85 + DOWN * 0.65, height=1.35, width=0.34, top_label="full")
        m2 = vertical_meter(t2, d2_pos + RIGHT * 0.85 + DOWN * 0.65, height=1.35, width=0.34, top_label="full")
        eq_chip = boxed_label("equal starting tags", color=TEXT, size=24, stroke=2.0, fill_opacity=0.20)
        eq_chip.move_to([-0.25, 1.36, 0])
        eq_chip.set_z_index(10)
        self.play(
            FadeIn(d1_cell), FadeIn(d2_cell),
            FadeIn(m1), FadeIn(m2),
            FadeIn(eq_chip),
            run_time=0.75,
        )

        # Left daughter drifts upward into middle layer and keeps full intensity (1.0)
        self.at("one stops dividing and keeps its tag")
        d1_up = np.array([-2.25, MID_Y, 0.0])
        self.play(
            d1_cell.animate.move_to(d1_up),
            m1.animate.shift(UP * (MID_Y - BASAL_Y)),
            run_time=1.0, rate_func=smooth,
        )

        # Circular DNA halving inset over right daughter: 4 half-AMBER molecules copy -> split into 2 half-AMBER + 2 all-SLATE each
        self.at("copies dna again without analog")
        ic = np.array([1.75, 1.52, 0.0])
        inset_bg = Circle(radius=1.96, stroke_color=TEXT, stroke_width=3.2,
                          fill_color="#0F1620", fill_opacity=0.96).move_to(ic)
        inset_bg.layout_ok = True
        inset_lead = Line(d2_pos + UP * 0.45, ic + DOWN * 1.90, color=TEXT, stroke_width=2.0)
        inset_lead.layout_ok = True
        inset_tag = T("4 DNA molecules", size=24, color=TEXT, weight=BOLD).move_to(ic + UP * 1.30)

        # 4 half-AMBER DNA molecules (one SLATE strand + one AMBER strand)
        mols_4 = VGroup(*[
            make_dna_pair(ic + UP * (0.62 - i * 0.42), width=1.15, sep=0.14,
                          top_color=SLATE, bot_color=AMBER)
            for i in range(4)
        ])
        self.play(
            FadeOut(eq_chip),
            FadeIn(inset_lead), FadeIn(inset_bg, scale=0.88),
            FadeIn(inset_tag), FadeIn(mols_4),
            run_time=0.65,
        )

        # Copy without analog -> split into left daughter (2 half-AMBER + 2 all-SLATE) and right daughter (same)
        left_4 = VGroup(
            make_dna_pair(ic + LEFT * 0.72 + UP * 0.56, width=0.92, sep=0.12, top_color=SLATE, bot_color=AMBER),
            make_dna_pair(ic + LEFT * 0.72 + UP * 0.18, width=0.92, sep=0.12, top_color=SLATE, bot_color=AMBER),
            make_dna_pair(ic + LEFT * 0.72 + DOWN * 0.22, width=0.92, sep=0.12, top_color=SLATE, bot_color=SLATE),
            make_dna_pair(ic + LEFT * 0.72 + DOWN * 0.60, width=0.92, sep=0.12, top_color=SLATE, bot_color=SLATE),
        )
        right_4 = VGroup(
            make_dna_pair(ic + RIGHT * 0.72 + UP * 0.56, width=0.92, sep=0.12, top_color=SLATE, bot_color=AMBER),
            make_dna_pair(ic + RIGHT * 0.72 + UP * 0.18, width=0.92, sep=0.12, top_color=SLATE, bot_color=AMBER),
            make_dna_pair(ic + RIGHT * 0.72 + DOWN * 0.22, width=0.92, sep=0.12, top_color=SLATE, bot_color=SLATE),
            make_dna_pair(ic + RIGHT * 0.72 + DOWN * 0.60, width=0.92, sep=0.12, top_color=SLATE, bot_color=SLATE),
        )
        div_line = Line(ic + UP * 0.85, ic + DOWN * 0.85, color=SLATE, stroke_width=2.0)
        div_line.layout_ok = True
        split_lab = T("2 half-amber\n+ 2 slate each", size=22, color=TEXT, weight=BOLD).move_to(ic + DOWN * 1.24)
        self.play(
            ReplacementTransform(mols_4, VGroup(left_4, right_4)),
            FadeIn(div_line), FadeIn(split_lab),
            run_time=1.0,
        )

        # On 'each new cell gets roughly half': close inset, right daughter divides into two 0.5-glow nuclei + meters drop halfway
        self.at("each new cell gets roughly half")
        d2a_pos = np.array([1.22, BASAL_Y, 0.0])
        d2b_pos = np.array([2.28, BASAL_Y, 0.0])
        d2a = make_code_cell(d2a_pos, mode="matte")
        d2b = make_code_cell(d2b_pos, mode="matte")
        for _d in (d2a, d2b):
            _d.nuc.set_fill(AMBER, opacity=0.39)
            _d.nuc.set_stroke(AMBER, opacity=0.5)
        half_lab = T("approx 1/2", size=24, color=AMBER, weight=BOLD).next_to(m2.frame, UP, buff=0.12)
        self.play(
            FadeOut(VGroup(inset_bg, inset_lead, inset_tag, left_4, right_4, div_line, split_lab)),
            FadeOut(d2_cell),
            FadeIn(d2a), FadeIn(d2b),
            t2.animate.set_value(0.5),
            swap(m2.top_label, half_lab, run_time=0.5),
            run_time=1.0, rate_func=smooth,
        )
        m2.top_label = half_lab

        # After the division: stain sweeps across, tag changes, nuclei light to match the meters
        d1_now = np.array([-2.25, MID_Y, 0.0])
        d1_lit = make_code_cell(d1_now, mode="glow", intensity=1.0, seed=201)
        d2a_lit = make_code_cell(d2a_pos, mode="glow", intensity=0.5, seed=203)
        d2b_lit = make_code_cell(d2b_pos, mode="glow", intensity=0.5, seed=204)
        stain_bar = Rectangle(width=1.8, height=5.0, stroke_width=0,
                              fill_color=AMBER, fill_opacity=0.14).move_to([-8.0, -1.0, 0])
        stain_bar.layout_ok = True
        stain_bar.set_z_index(7)
        self.add(stain_bar)
        self.play(
            swap(tag, tag_same, run_time=0.5),
            stain_bar.animate.move_to([8.0, -1.0, 0]),
            FadeOut(d1_cell), FadeIn(d1_lit),
            FadeOut(d2a), FadeIn(d2a_lit),
            FadeOut(d2b), FadeIn(d2b_lit),
            run_time=1.3, rate_func=smooth,
        )
        self.remove(stain_bar)
        self.finish()


# ------------------------------------------------------------------ S07 & S08 Predict + Pause
def build_s07_world():
    bg = plate_bg("plate_tissue_section.png")
    badge = level_badge(2)
    tag1 = top_left_tag("same staining", y=1.36)
    tag2 = top_left_tag("equal starting tags", y=0.80)

    # BOTH Cell A and Cell B in the exact SAME horizontal middle layer so brightness is the sole cue!
    pos_a = np.array([-2.35, MID_Y, 0.0])
    pos_b = np.array([2.35, MID_Y, 0.0])
    cell_a = make_code_cell(pos_a, mode="glow", intensity=1.0, seed=301, outline_color=TEXT)
    cell_b = make_code_cell(pos_b, mode="glow", intensity=0.25, seed=302, outline_color=TEXT)

    lab_a = T("Cell A", size=28, color=TEXT, weight=BOLD).next_to(cell_a.body, UP, buff=0.16)
    lab_b = T("Cell B", size=28, color=TEXT, weight=BOLD).next_to(cell_b.body, UP, buff=0.16)

    ta = ValueTracker(1.0)
    tb = ValueTracker(0.25)
    ma = vertical_meter(ta, pos_a + LEFT * 0.95 + DOWN * 0.65, height=1.55, width=0.40, label="full (1)")
    mb = vertical_meter(tb, pos_b + RIGHT * 0.95 + DOWN * 0.65, height=1.55, width=0.40, label="1/4")

    # High-contrast WHITE question banner across top third (clear of level badge box x < -3.55, y > 1.7)
    q_text = T("Which likely stopped dividing first?", size=30, color="#0D131A", weight=BOLD)
    q_box = RoundedRectangle(corner_radius=0.18, width=q_text.width + 0.65, height=q_text.height + 0.36,
                             stroke_color=TEXT, stroke_width=2.0, fill_color=TEXT, fill_opacity=0.96)
    q_box.layout_ok = True
    q_banner = VGroup(q_box, q_text.move_to(q_box)).move_to([1.25, 2.55, 0])
    q_banner.set_z_index(12)

    return {
        "bg": bg, "badge": badge, "tag1": tag1, "tag2": tag2,
        "pos_a": pos_a, "pos_b": pos_b,
        "cell_a": cell_a, "cell_b": cell_b,
        "lab_a": lab_a, "lab_b": lab_b,
        "ta": ta, "tb": tb, "ma": ma, "mb": mb,
        "q_banner": q_banner,
    }


class S07ColPredict(SpokenScene):
    def construct(self):
        w = build_s07_world()
        self.add(w["bg"], w["badge"], w["tag1"], w["tag2"])

        self.at("cell a shows")
        self.play(FadeIn(w["cell_a"]), FadeIn(w["lab_a"]), FadeIn(w["ma"]), run_time=0.65)

        self.at("cell b a quarter")
        self.play(FadeIn(w["cell_b"]), FadeIn(w["lab_b"]), FadeIn(w["mb"]), run_time=0.65)

        self.at("which likely stopped")
        self.play(FadeIn(w["q_banner"], shift=DOWN * 0.14), run_time=0.6)
        self.finish()


class S08Pause(PredictPause):
    SECONDS = 4.5

    def construct(self):
        w = build_s07_world()
        self.add(
            w["bg"], w["badge"], w["tag1"], w["tag2"],
            w["cell_a"], w["cell_b"], w["lab_a"], w["lab_b"],
            w["ma"], w["mb"], w["q_banner"],
        )
        self.wait(self.SECONDS)


# ------------------------------------------------------------------ S09 College: answer
class S09ColAnswer(SpokenScene):
    def construct(self):
        w = build_s07_world()
        self.add(
            w["bg"], w["badge"], w["tag1"], w["tag2"],
            w["cell_a"], w["cell_b"], w["lab_a"], w["lab_b"],
            w["ma"], w["mb"], w["q_banner"],
        )

        # Banner clears immediately; Cell A pulses subtly with crisp WHITE outline and chip
        self.at("cell a")
        a_ring = RoundedRectangle(corner_radius=0.30, width=1.02, height=1.14,
                                  stroke_color=TEXT, stroke_width=4.5, fill_opacity=0.0).move_to(w["pos_a"])
        a_ring.layout_ok = True
        a_chip = boxed_label("last S phase near pulse", color=TEXT, size=24, stroke=2.4, fill_opacity=0.26)
        a_chip.move_to([w["pos_a"][0], w["pos_a"][1] - 1.66, 0])
        a_chip.set_z_index(10)
        self.play(FadeOut(w["q_banner"]), Create(a_ring), FadeIn(a_chip), run_time=0.55)
        self.play(a_ring.animate.scale(1.10), rate_func=there_and_back, run_time=0.55)

        # Shift focus to Cell B: clear Cell A meter; show one large computed meter (height = 1/2^n)
        self.at("roughly halves the tag")
        n_track = ValueTracker(0.0)
        b_val = ValueTracker(1.0)
        big_meter_bc = np.array([3.65, -2.05, 0.0])
        big_meter = vertical_meter(b_val, big_meter_bc, height=2.55, width=0.56)
        lbl_1 = M("1", size=30, color=TEXT).next_to(big_meter.frame, UP, buff=0.14)
        lbl_half = M("1/2", size=30, color=AMBER).next_to(big_meter.frame, UP, buff=0.14)
        lbl_q = M("1/4", size=30, color=AMBER).next_to(big_meter.frame, UP, buff=0.14)

        cell_b_half = make_code_cell(w["pos_b"], mode="glow", intensity=0.58, seed=301, outline_color=TEXT)
        cell_b_q = make_code_cell(w["pos_b"], mode="glow", intensity=0.25, seed=302, outline_color=TEXT)

        self.play(
            FadeOut(w["ma"]), FadeOut(w["mb"]),
            FadeIn(big_meter), FadeIn(lbl_1),
            run_time=0.40,
        )
        # Drop 1 -> 1/2 synced with Cell B glow clearly matching 1/2 intensity
        self.play(
            b_val.animate.set_value(0.5),
            swap(lbl_1, lbl_half, run_time=0.35),
            FadeOut(w["cell_b"], run_time=0.25),
            FadeIn(cell_b_half, run_time=0.35),
            run_time=0.65, rate_func=smooth,
        )

        # Build equation step by step in large crisp WHITE text
        eq_y = 2.38
        eq_1 = T("1/2", size=36, color=TEXT, weight=BOLD).move_to([1.65, eq_y, 0])
        eq_2 = T("× 1/2", size=36, color=TEXT, weight=BOLD).next_to(eq_1, RIGHT, buff=0.22)
        eq_3 = T("= 1/4", size=36, color=AMBER, weight=BOLD).next_to(eq_2, RIGHT, buff=0.22)

        self.at("one half")
        self.play(FadeIn(eq_1), run_time=0.35)

        self.at("times one half")
        self.play(FadeIn(eq_2), run_time=0.40)

        self.at("equals a quarter")
        self.play(
            FadeIn(eq_3),
            b_val.animate.set_value(0.25),
            swap(lbl_half, lbl_q, run_time=0.4),
            FadeOut(cell_b_half), FadeIn(cell_b_q),
            run_time=0.85, rate_func=smooth,
        )

        self.at("about twice more")
        done_chip = boxed_label("approx 2 more divisions", color=AMBER, size=26, stroke=2.6, fill_opacity=0.22)
        done_chip.move_to([2.95, 1.56, 0])
        done_chip.set_z_index(10)
        self.play(FadeIn(done_chip, shift=UP * 0.12), run_time=0.55)
        self.finish()


# ------------------------------------------------------------------ S10 Graduate: controls
class S10GradControls(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        self.add(badge)

        pw, ph = 5.95, 2.85
        lc = np.array([-3.18, -0.78, 0.0])
        rc = np.array([3.18, -0.78, 0.0])

        # Clean WHITE borders (no extra header above, no dashed brackets, no check marks)
        l_border = Rectangle(width=pw, height=ph, stroke_color=TEXT, stroke_width=3.2, fill_opacity=0.0).move_to(lc)
        r_border = Rectangle(width=pw, height=ph, stroke_color=TEXT, stroke_width=3.2, fill_opacity=0.0).move_to(rc)
        l_border.layout_ok = True
        r_border.layout_ok = True

        # Painted microscopy plates (matched 1:1, code draws zero fake haze/speckles/nuclei)
        l_dark = cropped_plate_panel("plate_tissue_section.png", pw, ph).move_to(lc)
        l_bg = cropped_plate_panel("plate_control_background.png", pw, ph).move_to(lc)
        r_pos = cropped_plate_panel("plate_control_positive.png", pw, ph).move_to(rc)
        r_dark = cropped_plate_panel("plate_tissue_section.png", pw, ph).move_to(rc)

        # Strictly two bold sans-serif lines per panel (>= 32 px at 1080p)
        l_line1 = T("No analog", size=34, color=TEXT, weight=BOLD).move_to([lc[0], lc[1] + ph / 2 + 0.48, 0])
        l_ok = T("OK: dark", size=32, color=TEXT, weight=BOLD).move_to([lc[0], lc[1] - ph / 2 - 0.48, 0])
        l_bad = T("Background", size=32, color=CORAL, weight=BOLD).move_to([lc[0], lc[1] - ph / 2 - 0.48, 0])

        r_line1 = T("Growing tissue", size=34, color=TEXT, weight=BOLD).move_to([rc[0], rc[1] + ph / 2 + 0.48, 0])
        r_ok = T("OK: basal glow", size=32, color=TEXT, weight=BOLD).move_to([rc[0], rc[1] - ph / 2 - 0.48, 0])
        r_bad = T("Control failed", size=32, color=CORAL, weight=BOLD).move_to([rc[0], rc[1] - ph / 2 - 0.48, 0])

        # Hex hops College -> Graduate on 'what could fool'
        self.at("what could fool")
        hop_badge(self, badge, 3)

        # Left panel: No analog -> OK: dark
        self.at("process tissue given no analog")
        self.play(FadeIn(l_dark), FadeIn(l_border), FadeIn(l_line1), FadeIn(l_ok), run_time=0.7)

        # Cross-fade to plate_control_background.png, CORAL border, 'Background'
        self.at("any glow is background not tag")
        self.play(
            FadeOut(l_dark), FadeIn(l_bg),
            l_border.animate.set_stroke(color=CORAL, width=4.8),
            swap(l_ok, l_bad, run_time=0.5),
            run_time=0.9,
        )

        # Right panel: Growing tissue -> OK: basal glow
        self.at("give analog to tissue known to be growing")
        self.play(FadeIn(r_pos), FadeIn(r_border), FadeIn(r_line1), FadeIn(r_ok), run_time=0.7)

        # Cross-fade to plate_tissue_section.png, CORAL border, 'Stain failed'
        self.at("no glow points to failed labeling")
        self.play(
            FadeOut(r_pos), FadeIn(r_dark),
            r_border.animate.set_stroke(color=CORAL, width=4.8),
            swap(r_ok, r_bad, run_time=0.5),
            run_time=0.9,
        )
        self.finish()


# ------------------------------------------------------------------ S11 & S11b Graduate: limits + hold
def build_s11_panels():
    bg = plate_bg("plate_tissue_section.png", opacity=0.45)
    badge = level_badge(3)

    pw, ph = 5.95, 4.45
    lc = np.array([-3.18, -0.78, 0.0])
    rc = np.array([3.18, -0.78, 0.0])

    # LEFT PANEL: bold CORAL RED border, 'Glow without division'
    l_panel = RoundedRectangle(corner_radius=0.24, width=pw, height=ph,
                               stroke_color=CORAL, stroke_width=4.4,
                               fill_color="#0F151D", fill_opacity=0.92).move_to(lc)
    l_panel.layout_ok = True
    l_title = T("Glow without division", size=30, color=CORAL, weight=BOLD).move_to(
        [lc[0], lc[1] + ph / 2 - 0.44, 0]
    )

    # Top slot: broken SLATE DNA strand patched with a short AMBER strip ('DNA repair')
    rep_y = lc[1] + 0.62
    rep_l = Line([lc[0] - 2.05, rep_y, 0], [lc[0] - 0.55, rep_y, 0], color=SLATE, stroke_width=9.0)
    rep_mid = Line([lc[0] - 0.55, rep_y, 0], [lc[0] + 0.55, rep_y, 0], color=AMBER, stroke_width=10.5)
    rep_r = Line([lc[0] + 0.55, rep_y, 0], [lc[0] + 2.05, rep_y, 0], color=SLATE, stroke_width=9.0)
    rep_bot = Line([lc[0] - 2.05, rep_y - 0.28, 0], [lc[0] + 2.05, rep_y - 0.28, 0], color=SLATE, stroke_width=9.0)
    for ln in (rep_l, rep_mid, rep_r, rep_bot):
        ln.set_cap_style(CapStyleType.ROUND)
    rep_lab = T("DNA repair", size=26, color=TEXT, weight=BOLD).move_to([lc[0], rep_y - 0.72, 0])
    rep_group = VGroup(rep_l, rep_mid, rep_r, rep_bot, rep_lab)

    # Bottom slot: irregular shrinking AMBER nucleus without dividing ('Dying cell')
    die_y = lc[1] - 1.05
    die_pts = [
        [lc[0] - 0.34, die_y + 0.14, 0], [lc[0] - 0.08, die_y + 0.34, 0],
        [lc[0] + 0.28, die_y + 0.22, 0], [lc[0] + 0.38, die_y - 0.06, 0],
        [lc[0] + 0.12, die_y - 0.32, 0], [lc[0] - 0.24, die_y - 0.26, 0],
    ]
    die_shape = Polygon(*die_pts, stroke_color=CORAL, stroke_width=2.8,
                        fill_color=AMBER, fill_opacity=0.88)
    die_shape.layout_ok = True
    die_lab = T("Dying cell", size=26, color=TEXT, weight=BOLD).move_to([lc[0], die_y - 0.74, 0])
    die_group = VGroup(die_shape, die_lab)

    # RIGHT PANEL: neutral WHITE border (never TEAL), 'Real birth'
    r_panel = RoundedRectangle(corner_radius=0.24, width=pw, height=ph,
                               stroke_color=TEXT, stroke_width=4.2,
                               fill_color="#0F151D", fill_opacity=0.92).move_to(rc)
    r_panel.layout_ok = True
    r_title = T("Real birth", size=30, color=TEXT, weight=BOLD).move_to(
        [rc[0], rc[1] + ph / 2 - 0.44, 0]
    )

    # One AMBER basal cell splitting cleanly into two AMBER daughter nuclei side by side
    d_l = make_code_cell([rc[0] - 0.92, rc[1] - 0.12, 0], mode="glow", intensity=0.85, seed=401,
                         body_w=1.25, body_h=1.45, nuc_rx=0.34, nuc_ry=0.40, outline_color=TEXT)
    d_r = make_code_cell([rc[0] + 0.92, rc[1] - 0.12, 0], mode="glow", intensity=0.85, seed=402,
                         body_w=1.25, body_h=1.45, nuc_rx=0.34, nuc_ry=0.40, outline_color=TEXT)
    div_lab = T("Divided", size=26, color=TEXT, weight=BOLD).move_to([rc[0], rc[1] - 1.38, 0])

    return {
        "bg": bg, "badge": badge,
        "l_panel": l_panel, "l_title": l_title,
        "rep_group": rep_group, "die_group": die_group,
        "r_panel": r_panel, "r_title": r_title,
        "d_l": d_l, "d_r": d_r, "div_lab": div_lab,
        "rc": rc, "die_shape": die_shape, "die_y": die_y, "lc": lc,
    }


class S11GradLimits(SpokenScene):
    def construct(self):
        p = build_s11_panels()
        r_dim = RoundedRectangle(corner_radius=0.24, width=5.95, height=4.45,
                                 stroke_color=SLATE, stroke_width=2.0,
                                 fill_color="#0D131A", fill_opacity=0.60).move_to(p["rc"])
        r_dim.layout_ok = True

        # Left CORAL panel + top 'DNA repair' slot appear as scene opens
        self.add(p["bg"], p["badge"], p["l_panel"], p["l_title"], p["rep_group"], r_dim)

        # Bottom slot: 'Dying cell' shrinks into small irregular AMBER spot (keeps DNA repair visible!)
        self.at("or a dying cell that starts copying dna and fails")
        big_die = Circle(radius=0.52, stroke_color=AMBER, stroke_width=2.4,
                         fill_color=AMBER, fill_opacity=0.85).move_to([p["lc"][0], p["die_y"], 0])
        big_die.layout_ok = True
        self.play(FadeIn(big_die), FadeIn(p["die_group"][1]), run_time=0.45)
        self.play(big_die.animate.scale(0.66), run_time=0.45, rate_func=smooth)
        self.play(FadeOut(big_die), FadeIn(p["die_shape"]), run_time=0.45, rate_func=smooth)

        # Right panel illuminates with neutral WHITE border ('Real birth') and one AMBER cell splits into two
        self.at("so check for completed")
        parent = make_code_cell([p["rc"][0], p["rc"][1] - 0.12, 0], mode="glow", intensity=1.0, seed=400,
                                body_w=1.45, body_h=1.60, nuc_rx=0.40, nuc_ry=0.46, outline_color=TEXT)
        self.play(
            FadeOut(r_dim),
            FadeIn(p["r_panel"]), FadeIn(p["r_title"]),
            FadeIn(parent),
            run_time=0.55,
        )
        self.play(
            FadeOut(parent),
            FadeIn(p["d_l"]), FadeIn(p["d_r"]),
            FadeIn(p["div_lab"]),
            run_time=0.85, rate_func=smooth,
        )
        self.finish()


class S11bHold(SpokenScene):
    def construct(self):
        p = build_s11_panels()
        self.add(
            p["bg"], p["badge"],
            p["l_panel"], p["l_title"], p["rep_group"], p["die_group"],
            p["r_panel"], p["r_title"], p["d_l"], p["d_r"], p["div_lab"],
        )
        self.wait(1.5)


# ------------------------------------------------------------------ S13 Close
class S13Close(SpokenScene):
    def construct(self):
        # Full-frame plate shifted subtly right so left third stays clean for HopLadder
        bg = plate_bg("plate_tissue_section.png", opacity=0.90)
        badge = level_badge(3)

        # Dark soft backdrop behind HopLadder at left third for crisp phone readability
        lad_bg = Rectangle(width=6.9, height=8.0, stroke_width=0,
                           fill_color="#0D131A", fill_opacity=0.82).move_to([-3.68, 0.0, 0])
        lad_bg.layout_ok = True
        lad_bg.set_z_index(1)

        # 4 active realistic fluorescent AMBER glow sprites over right half of tissue
        g1 = make_glow_sprite(radius=0.30, intensity=1.0, seed=501).move_to([1.55, BASAL_Y, 0])
        g2 = make_glow_sprite(radius=0.30, intensity=0.55, seed=502).move_to([3.55, BASAL_Y, 0])
        g3 = make_glow_sprite(radius=0.30, intensity=1.0, seed=503).move_to([2.35, MID_Y, 0])
        g4 = make_glow_sprite(radius=0.30, intensity=0.30, seed=504).move_to([4.85, MID_Y, 0])
        glows = Group(g1, g2, g3, g4)
        glows.set_z_index(2)

        lad = HopLadder(
            [{"level": lv} for lv in LEVEL_NAMES],
            here=3, x=-5.65, y_bottom=-2.45, spacing=1.32, text_w=5.55, hex_h=0.68,
            level_size=24, title_size=28, note_size=22,
        )
        lad.set_z_index(5)

        self.add(bg, lad_bg, glows, badge)
        self.play(ReplacementTransform(badge, lad), run_time=0.4)

        # Single-word cues from TASK.md; all four rung lines illuminate bottom to top
        cues = ["a", "tag", "newly", "dna"]
        for i, cue in enumerate(cues):
            self.at(cue)
            row_mob = lad.fill(i, RUNG_TITLES[i])
            row_mob.set_z_index(6)
            self.play(FadeIn(row_mob, shift=RIGHT * 0.14), run_time=0.35)

        self.finish()


# ------------------------------------------------------------------ S14 End
class S14End(EndCard):
    LINE = "A brief tag in newly copied DNA estimates when a cell was born."
