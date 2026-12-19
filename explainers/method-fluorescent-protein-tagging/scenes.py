"""Fluorescent Protein Tagging, From Reflector to Controls (STEMhop ladder film).

COLOUR MAP (one colour per concept across the whole film):
    TARGET_TEAL     = "#3FB8C0"   chosen kind of protein (capsule / protein gene / TEAL bags)
    OTHER_GREY      = "#8B93A1"   other proteins / DNA backbone / unselected bags / unlit core
    GFP_GREEN       = "#83C167"   GFP tag itself (barrel outline, GFP gene segment, loose strand)
    HALO_GREEN      = "#5CE67A"   green fluorescence light being given off (soft halo & emitted arrow)
    LAMP_BLUE       = "#58C4DD"   stationary blue excitation lamp & absorbed blue wave arrow
    LEVEL_GOLD      = "#D4A843"   ladder current rung, level badge name, address signal segment
    MARKER_MAGENTA  = "#E066FF"   separate edge marker outline (s10)
    MISMATCH_RED    = "#FC6255"   mismatch dashed warning ring (s10)
    OXYGEN_WHITE    = "#E8EAF0"   oxygen dots entering the GFP barrel (s04)
    FRET_CYAN       = "#4CE0F5"   FRET donor icon (s12 only)
    FRET_YELLOW     = "#F5D547"   FRET acceptor icon (s12 only)

ONE WORLD CARRIED:
    A dark-background schematic living cell (large rounded outline with drifting protein capsules)
    and the same stationary BLUE lamp icon at its corner. The mini hop-ladder level badge sits at
    top left (x -6.3..-3.6, y 1.7..3.5) on every spoken scene after the title and pause; top right
    stays empty for the encode-time Hex mark.

WHAT CHANGES IN EACH SPOKEN SCENE (and what computes it):
    s00_g7_hook       Seeded proteins drift inside the schematic cell; 6 matching-shape capsules pulse TEAL.
    s02_g7_lantern    GREEN barrels clip onto TEAL capsules; dark conveyor belt rolls mixed bags; lamp turns halos on; cell returns lit.
    s03_hs_fusion     Hex hops to High school; GFP gene joins DNA flush; mRNA copy peels off; ribosome pulls out linked TEAL+GREEN chain.
    s04_hs_glow       Loose GREEN strand folds to barrel; 2 oxygen dots mature the core; cells drift; blue wave enters, green wave & halos leave, then lamp turns off.
    s05_hs_uses       Tagged protein at top feeds 3 animated schematic icons: organelle transport, dividing cells, nerve fiber trace.
    s06_col_readout   Hex hops to College; crowded rim vs sparse inside sampled in two square windows; counts double 20->40, 10->20 while ratio stays 2.
    s07_col_predict   Side-by-side Cell A (60/60) and Cell B (40/10) with drifting proteins matched to local brightness; question card enters.
    s09_col_answer    Cell B rim pulses, Cell A edge reading pulses; calculations 60/60=1 and 40/10=4 replace readings below each cell.
    s10_grad_controls Hex hops to Graduate; two separate gene strips build hidden-end vs exposed-end proteins; two cells compare with MAGENTA edge marker.
    s11_grad_limits   Untagged control shows constant faint haze ('background'); '- background' chip slides across; 6 rim tags photobleach one by one while staying in place.
    s12_grad_enabled  Lit tag feeds 3 schematic icons: FRET energy transfer, resolved points microscope, lineage branching tree.
    s13_close         Corner badge expands to full HopLadder (here=Graduate); 4 rung titles fill in sequence beside the rim-tagged schematic cell.
"""
from bp_parts import *  # noqa: F401,F403
from bp_ladder import HopLadder

# ------------------------------------------------------------------ Palette
TARGET_TEAL = "#3FB8C0"
OTHER_GREY = "#8B93A1"
GFP_GREEN = "#83C167"
HALO_GREEN = "#5CE67A"
LAMP_BLUE = "#58C4DD"
LEVEL_GOLD = "#D4A843"
MARKER_MAGENTA = "#E066FF"
MISMATCH_RED = "#FC6255"
OXYGEN_WHITE = "#E8EAF0"
FRET_CYAN = "#4CE0F5"
FRET_YELLOW = "#F5D547"

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]
RUNG_TITLES = [
    "Light up one kind of protein",
    "Fuse genes so cells build GFP",
    "Ratios compare edge and inside",
    "Controls check what glow means",
]
TITLE_TEXT = "Fluorescent Protein Tagging, From Reflector to Controls"
END_LINE = "Fluorescent protein tagging lets scientists watch one kind of protein inside living cells."


# ------------------------------------------------------------------ Level badge (top-left)
def level_badge(level_index):
    """Mini hop ladder inside x -6.3..-3.6, y 1.7..3.5 with level name in GOLD, bold, size 32."""
    x_lad = -6.02
    half = 0.16
    y_bot = 1.98
    spacing = 0.36
    top = y_bot + 3 * spacing
    rails = VGroup(*[
        Line([x_lad + s * half, y_bot - 0.12, 0], [x_lad + s * half, top + 0.30, 0],
             color=TEXT, stroke_width=3.0)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x_lad - half, y_bot + i * spacing, 0], [x_lad + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=3.8)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)
        m.layout_ok = True
    gold = Line([x_lad - half * 0.85, y_bot + level_index * spacing, 0],
                [x_lad + half * 0.85, y_bot + level_index * spacing, 0],
                color=LEVEL_GOLD, stroke_width=4.2)
    gold.set_cap_style(CapStyleType.ROUND)
    gold.layout_ok = True

    hx = hex_mascot(0.32)
    hx.move_to([x_lad, y_bot + level_index * spacing + hx.height / 2 + 0.03, 0])
    hx.layout_ok = True

    name = T(LEVEL_NAMES[level_index], size=32, color=LEVEL_GOLD, weight=BOLD)
    name.move_to([x_lad + half + 0.22, y_bot + 1.5 * spacing, 0], aligned_edge=LEFT)
    name.layout_ok = True

    g = VGroup(rails, rungs, gold, hx, name)
    g.x_lad = x_lad
    g.half = half
    g.y_bot = y_bot
    g.spacing = spacing
    g.gold = gold
    g.hex = hx
    g.label = name
    g.level_index = level_index
    return g


def badge_hop(scene, badge, new_level, run_time=0.6):
    """Animate Hex hopping up one rung, gold moving up, label swapping, and one gentle pop."""
    target_y = badge.y_bot + new_level * badge.spacing
    old_label = badge.label
    new_label = T(LEVEL_NAMES[new_level], size=32, color=LEVEL_GOLD, weight=BOLD)
    new_label.move_to([badge.x_lad + badge.half + 0.22, badge.y_bot + 1.5 * badge.spacing, 0], aligned_edge=LEFT)
    new_label.layout_ok = True
    stand_pos = np.array([badge.x_lad, target_y + badge.hex.height / 2 + 0.03, 0])
    # Detach old label before swapping so later badge.scale() never brings it back.
    badge.remove(old_label)
    scene.add(old_label)
    scene.play(
        badge.hex.animate(path_arc=-0.9).move_to(stand_pos),
        badge.gold.animate.move_to([badge.x_lad, target_y, 0]),
        swap(old_label, new_label, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    scene.remove(old_label)
    badge.add(new_label)
    badge.label = new_label
    badge.level_index = new_level
    scene.play(
        badge.animate.scale(1.16),
        rate_func=there_and_back,
        run_time=0.22,
    )


# ------------------------------------------------------------------ Shared shapes
def cell_outline(center=ORIGIN, width=8.6, height=5.3, stroke_color=OTHER_GREY, stroke_width=4.6,
                 fill_color="#182230", fill_opacity=0.88, corner_radius=2.2):
    c = RoundedRectangle(
        corner_radius=corner_radius, width=width, height=height,
        stroke_color=stroke_color, stroke_width=stroke_width,
        fill_color=fill_color, fill_opacity=fill_opacity,
    ).move_to(center)
    return c


def capsule(color=OTHER_GREY, length=0.46, thickness=0.22, kind=0, opacity=0.65, stroke_width=2.0):
    """Several distinct simple protein shapes (no molecular structures)."""
    if kind == 0:
        m = RoundedRectangle(corner_radius=thickness / 2, width=length, height=thickness,
                             stroke_color=color, stroke_width=stroke_width,
                             fill_color=color, fill_opacity=opacity)
    elif kind == 1:
        m = Ellipse(width=length * 0.92, height=thickness * 1.15,
                    stroke_color=color, stroke_width=stroke_width,
                    fill_color=color, fill_opacity=opacity)
    elif kind == 2:
        pts = [LEFT * length * 0.52, UP * thickness * 0.65, RIGHT * length * 0.52, DOWN * thickness * 0.65]
        m = Polygon(*pts, stroke_color=color, stroke_width=stroke_width,
                    fill_color=color, fill_opacity=opacity)
    else:
        m = RoundedRectangle(corner_radius=thickness * 0.28, width=length * 1.1, height=thickness * 0.85,
                             stroke_color=color, stroke_width=stroke_width,
                             fill_color=color, fill_opacity=opacity)
    return m


def gfp_barrel(height=0.24, width=0.18, core_color=OTHER_GREY, core_opacity=0.55):
    """Simple GREEN-outlined barrel icon with an inner core dot."""
    body = RoundedRectangle(corner_radius=0.05, width=width, height=height,
                            stroke_color=GFP_GREEN, stroke_width=2.8,
                            fill_color=BG, fill_opacity=0.95)
    core = Dot(radius=min(width, height) * 0.24, color=core_color).set_opacity(core_opacity).move_to(body)
    g = VGroup(body, core)
    g.body = body
    g.core = core
    return g


def green_halo(radius=0.34, opacity=0.55):
    """Soft layered green fluorescence glow."""
    outer = Circle(radius=radius, stroke_width=0, fill_color=HALO_GREEN, fill_opacity=opacity * 0.35)
    mid = Circle(radius=radius * 0.66, stroke_width=0, fill_color=HALO_GREEN, fill_opacity=opacity * 0.60)
    inner = Circle(radius=radius * 0.38, stroke_width=0, fill_color="#C9FFD5", fill_opacity=opacity * 0.72)
    g = VGroup(outer, mid, inner)
    g.layout_ok = True
    return g


def tagged_protein(scale=1.0, lit=False, halo_opacity=0.6, core_mature=True):
    """TEAL capsule + attached GREEN-outlined GFP barrel + optional soft GREEN halo."""
    cap = capsule(TARGET_TEAL, length=0.48 * scale, thickness=0.22 * scale, kind=0, opacity=0.92, stroke_width=2.2)
    bar = gfp_barrel(height=0.24 * scale, width=0.19 * scale,
                     core_color=HALO_GREEN if core_mature else OTHER_GREY,
                     core_opacity=0.95 if core_mature else 0.45)
    bar.next_to(cap, RIGHT, buff=0.02 * scale)
    halo = green_halo(radius=0.36 * scale, opacity=halo_opacity if lit else 0.0).move_to(bar)
    g = VGroup(halo, cap, bar)
    g.halo = halo
    g.cap = cap
    g.bar = bar
    return g


def blue_lamp(on=True, scale=1.0):
    """Small stationary BLUE lamp icon (no sweep)."""
    base = RoundedRectangle(corner_radius=0.06, width=0.36 * scale, height=0.18 * scale,
                            stroke_color=TEXT, stroke_width=2.0, fill_color="#222a38", fill_opacity=1.0)
    bulb = Arc(radius=0.14 * scale, start_angle=PI, angle=PI,
               stroke_color=LAMP_BLUE, stroke_width=2.5,
               fill_color=LAMP_BLUE if on else "#1a2230", fill_opacity=0.95 if on else 0.4)
    bulb.next_to(base, DOWN, buff=-0.02 * scale)
    rays = VGroup()
    if on:
        for ang in (-0.45, 0.0, 0.45):
            start = bulb.get_bottom() + RIGHT * (0.14 * scale * np.sin(ang))
            end = start + np.array([0.28 * scale * np.sin(ang), -0.34 * scale * np.cos(ang), 0])
            rays.add(Line(start, end, color=LAMP_BLUE, stroke_width=2.6))
    glow = Circle(radius=0.26 * scale, stroke_width=0, fill_color=LAMP_BLUE, fill_opacity=0.26 if on else 0.0).move_to(bulb)
    g = VGroup(glow, rays, bulb, base)
    g.bulb = bulb
    g.rays = rays
    g.glow = glow
    g.layout_ok = True
    return g


def attach_drift(mob, vel, bounds, phase=0.0):
    """Bounded continuous drift updater inside an elliptical cell region (bounds = (cx, cy, rx, ry))."""
    cx, cy, rx, ry = bounds
    vx, vy = vel

    def upd(m, dt):
        nonlocal vx, vy
        p = m.get_center()
        nx = p[0] + vx * dt
        ny = p[1] + vy * dt
        # Soft bounce inside ellipse
        ex = (nx - cx) / max(rx, 0.1)
        ey = (ny - cy) / max(ry, 0.1)
        r2 = ex * ex + ey * ey
        if r2 > 0.92:
            scale = 0.92 / max(r2, 1e-6)
            nx = cx + (nx - cx) * np.sqrt(scale)
            ny = cy + (ny - cy) * np.sqrt(scale)
            dot = vx * ex + vy * ey
            if dot > 0:
                vx -= 2 * dot * ex / max(r2, 1e-6)
                vy -= 2 * dot * ey / max(r2, 1e-6)
        m.move_to([nx, ny, 0])

    mob.add_updater(upd)
    return mob


def wave_arrow(start, end, color=LAMP_BLUE, amp=0.08, cycles=2.5, stroke_width=3.5):
    """Simple sinusoidal wave line with an arrowhead."""
    s = np.array(start, dtype=float)
    e = np.array(end, dtype=float)
    d = e - s
    length = np.linalg.norm(d)
    u = d / max(length, 1e-6)
    n = np.array([-u[1], u[0], 0.0])
    ts = np.linspace(0, 0.86, 48)
    pts = [s + u * (t * length) + n * (amp * np.sin(t * cycles * TAU)) for t in ts]
    wave = VMobject(stroke_color=color, stroke_width=stroke_width)
    wave.set_points_as_corners(pts)
    tip = Arrow(s + u * (0.80 * length), e, buff=0, color=color, stroke_width=stroke_width,
                max_tip_length_to_length_ratio=0.75)
    g = VGroup(wave, tip)
    g.layout_ok = True
    return g


def make_sampling_window(center, size_w=1.05, label_text="edge", label_dir=UP):
    box = Square(side_length=size_w, stroke_color=TEXT, stroke_width=2.6, fill_opacity=0.06, fill_color=TEXT).move_to(center)
    box.layout_ok = True
    lab = T(label_text, size=24, color=TEXT, weight=BOLD).next_to(box, label_dir, buff=0.10)
    g = VGroup(box, lab)
    g.box = box
    g.lab = lab
    return g


def seeded_cell_proteins(rng, center, rx, ry, n_grey=22, n_teal=6, speed=0.42, teal_kind=0,
                         teal_lit=False, teal_tagged=False):
    cx, cy = center[0], center[1]
    greys = VGroup()
    teals = VGroup()
    for i in range(n_grey):
        ang = rng.uniform(0, TAU)
        rad = np.sqrt(rng.uniform(0.05, 0.82))
        px = cx + rx * rad * np.cos(ang)
        py = cy + ry * rad * np.sin(ang)
        kind = int(rng.integers(1, 4))
        c = capsule(OTHER_GREY, length=0.44, thickness=0.20, kind=kind, opacity=0.42, stroke_width=1.8)
        c.rotate(rng.uniform(0, PI))
        c.move_to([px, py, 0])
        fang = rng.uniform(0, TAU)
        attach_drift(c, (speed * np.cos(fang), speed * np.sin(fang)), (cx, cy, rx * 0.90, ry * 0.88))
        greys.add(c)
    for i in range(n_teal):
        ang = rng.uniform(0, TAU)
        rad = np.sqrt(rng.uniform(0.08, 0.72))
        px = cx + rx * rad * np.cos(ang)
        py = cy + ry * rad * np.sin(ang)
        if teal_tagged:
            tp = tagged_protein(scale=1.0, lit=teal_lit)
            tp.move_to([px, py, 0])
            fang = rng.uniform(0, TAU)
            attach_drift(tp, (speed * 0.9 * np.cos(fang), speed * 0.9 * np.sin(fang)), (cx, cy, rx * 0.84, ry * 0.82))
            teals.add(tp)
        else:
            c = capsule(OTHER_GREY, length=0.48, thickness=0.22, kind=teal_kind, opacity=0.52, stroke_width=2.0)
            c.move_to([px, py, 0])
            fang = rng.uniform(0, TAU)
            attach_drift(c, (speed * 0.9 * np.cos(fang), speed * 0.9 * np.sin(fang)), (cx, cy, rx * 0.86, ry * 0.84))
            teals.add(c)
    return greys, teals


# ================================================================== S00 HOOK
class S00G7Hook(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(7)
        badge = level_badge(0)
        prompt = T("Watch one kind?", size=34, color=LEVEL_GOLD, weight=BOLD).move_to([0.4, 3.25, 0])
        stag = scope_tag("schematic")

        cell = cell_outline(center=[0.35, -0.35, 0], width=9.4, height=5.5, corner_radius=2.35)
        greys, teals = seeded_cell_proteins(rng, center=[0.35, -0.35, 0], rx=4.0, ry=2.2,
                                            n_grey=28, n_teal=6, speed=0.48, teal_kind=0)
        self.add(prompt, stag, cell, greys, teals)
        self.play(FadeIn(badge, run_time=0.5))

        self.at("just one kind")
        # Highlight the 6 same-shape capsules in TEAL together while all keep drifting
        anims = []
        for c in teals:
            anims.append(c.animate.set_color(TARGET_TEAL).set_fill(TARGET_TEAL, opacity=0.95).set_stroke(TARGET_TEAL, width=2.8))
        self.play(*anims, run_time=0.45)
        self.play(*[c.animate.scale(1.18) for c in teals], rate_func=there_and_back, run_time=0.42)
        self.finish()


# ================================================================== S01 TITLE
class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = TITLE_TEXT


# ================================================================== S02 G7 LANTERN
class S02G7Lantern(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(11)
        badge = level_badge(0)
        stag = scope_tag("schematic")
        cell_c = np.array([0.35, -0.35, 0.0])
        cell = cell_outline(center=cell_c, width=9.0, height=5.2, corner_radius=2.2)
        greys, teals = seeded_cell_proteins(rng, center=cell_c, rx=3.8, ry=2.05,
                                            n_grey=22, n_teal=6, speed=0.42, teal_kind=0)
        for c in teals:
            c.set_fill(TARGET_TEAL, opacity=0.92).set_stroke(TARGET_TEAL, width=2.5)
        self.add(badge, stag, cell, greys, teals)

        # Attach GFP barrels onto TEAL capsules (unlit)
        self.at("green fluorescent protein")
        gfp_note = T("GFP = green fluorescent protein", size=28, color=GFP_GREEN, weight=BOLD).move_to([0.4, 3.15, 0])
        barrels = VGroup()
        tagged_list = []
        for c in teals:
            c.clear_updaters()
            bar = gfp_barrel(height=0.23, width=0.18, core_color=OTHER_GREY, core_opacity=0.6)
            bar.next_to(c, RIGHT, buff=0.02)
            barrels.add(bar)
            halo = green_halo(radius=0.35, opacity=0.0).move_to(bar)
            tagged_list.append((c, bar, halo))

        self.play(FadeIn(barrels, scale=0.6), FadeIn(gfp_note), run_time=0.7)
        # Re-attach drift keeping capsule + barrel + halo together
        pairs = VGroup()
        for c, bar, halo in tagged_list:
            g = VGroup(halo, c, bar)
            fang = rng.uniform(0, TAU)
            attach_drift(g, (0.38 * np.cos(fang), 0.38 * np.sin(fang)), (cell_c[0], cell_c[1], 3.4, 1.85))
            pairs.add(g)
        self.add(pairs)

        # Conveyor belt analogy
        self.at("reflectors clipped")
        belt_y = -0.35
        belt_left, belt_right = -2.2, 6.2
        belt_body = RoundedRectangle(corner_radius=0.32, width=belt_right - belt_left, height=0.64,
                                     stroke_color=OTHER_GREY, stroke_width=3.0,
                                     fill_color="#1d2430", fill_opacity=1.0).move_to([(belt_left + belt_right) / 2, belt_y - 0.55, 0])
        roller_l = Circle(radius=0.22, color=OTHER_GREY, stroke_width=2.5).move_to([belt_left + 0.32, belt_y - 0.55, 0])
        roller_r = Circle(radius=0.22, color=OTHER_GREY, stroke_width=2.5).move_to([belt_right - 0.32, belt_y - 0.55, 0])
        belt_label = T("conveyor belt (schematic)", size=24, color=GREY).move_to([(belt_left + belt_right) / 2, belt_y - 1.25, 0])

        # Bags rolling along the belt
        bag_specs = [
            (0.0, False, 1), (0.85, True, 0), (1.7, False, 2), (2.55, False, 3),
            (3.4, True, 0), (4.25, False, 1), (5.1, True, 0), (5.95, False, 2), (6.8, False, 3),
        ]
        bags = VGroup()
        refl_halos = VGroup()
        belt_glow = ValueTracker(0.0)
        for offset, is_teal, kind in bag_specs:
            bx = belt_left + 0.4 + (offset % (belt_right - belt_left - 0.8))
            if is_teal:
                bag = RoundedRectangle(corner_radius=0.08, width=0.52, height=0.58,
                                       stroke_color=TARGET_TEAL, stroke_width=2.5,
                                       fill_color=TARGET_TEAL, fill_opacity=0.88).move_to([bx, belt_y + 0.05, 0])
                refl = gfp_barrel(height=0.24, width=0.18, core_color=OTHER_GREY, core_opacity=0.55)
                refl.move_to(bag.get_top() + DOWN * 0.14)
                hl = green_halo(radius=0.38, opacity=0.0).move_to(refl.get_center())
                item = VGroup(hl, bag, refl)
                item.hl = hl
                item.refl = refl
                refl_halos.add(hl)
            else:
                bag = capsule(OTHER_GREY, length=0.52, thickness=0.44, kind=kind, opacity=0.5, stroke_width=2.0)
                bag.move_to([bx, belt_y + 0.05, 0])
                item = VGroup(bag)
            bags.add(item)

        def roll_bags(mob, dt):
            g = belt_glow.get_value()
            for item in mob:
                item.shift(RIGHT * 0.85 * dt)
                if item.get_center()[0] > belt_right - 0.35:
                    item.set_x(belt_left + 0.35)
                if hasattr(item, "hl"):
                    item.hl.move_to(item.refl.get_center())
                    item.hl[0].set_fill(opacity=g * 0.35)
                    item.hl[1].set_fill(opacity=g * 0.60)
                    item.hl[2].set_fill(opacity=g * 0.72)
                    if g > 0.05:
                        item.refl.core.set_color(HALO_GREEN).set_opacity(0.95)
                    else:
                        item.refl.core.set_color(OTHER_GREY).set_opacity(0.55)

        belt_lamp = blue_lamp(on=False, scale=1.05).move_to([2.0, 1.35, 0])
        cell_group = VGroup(cell, greys, pairs)
        for m in list(greys) + list(pairs):
            m.clear_updaters()

        self.play(
            FadeOut(gfp_note),
            cell_group.animate.scale(0.38).move_to([-4.55, -0.35, 0]),
            FadeIn(belt_body), FadeIn(roller_l), FadeIn(roller_r),
            FadeIn(belt_label), FadeIn(bags), FadeIn(belt_lamp),
            run_time=1.0,
        )
        bags.add_updater(roll_bags)

        self.at("dark conveyor belt")
        # Lamp switches on once above the belt: only TEAL bag reflectors light up!
        lit_lamp = blue_lamp(on=True, scale=1.05).move_to([2.0, 1.35, 0])
        self.play(
            FadeOut(belt_lamp, run_time=0.15),
            FadeIn(lit_lamp, run_time=0.25),
            belt_glow.animate.set_value(0.68),
            run_time=0.5,
        )
        belt_lamp = lit_lamp
        self.wait(0.8)

        # Back to the living cell with the blue lamp ON at its corner
        self.at("shine blue light")
        bags.clear_updaters()
        cell_lamp = blue_lamp(on=True, scale=1.05).move_to([3.75, 2.05, 0])
        self.play(
            FadeOut(belt_body), FadeOut(roller_l), FadeOut(roller_r),
            FadeOut(belt_label), FadeOut(bags), FadeOut(belt_lamp),
            cell_group.animate.scale(1 / 0.38).move_to(cell_c),
            FadeIn(cell_lamp),
            run_time=0.95,
        )
        # Turn on halos on all tagged TEAL proteins
        halo_anims = []
        for g in pairs:
            halo_anims.append(g[0][0].animate.set_opacity(0.24))
            halo_anims.append(g[0][1].animate.set_opacity(0.45))
            halo_anims.append(g[0][2].animate.set_opacity(0.60))
            halo_anims.append(g[2].core.animate.set_color(HALO_GREEN).set_opacity(0.95))
        self.play(*halo_anims, run_time=0.45)

        self.at("wherever the protein goes")
        for m in greys:
            ang = rng.uniform(0, TAU)
            attach_drift(m, (0.45 * np.cos(ang), 0.45 * np.sin(ang)), (cell_c[0], cell_c[1], 3.7, 2.0))
        for g in pairs:
            ang = rng.uniform(0, TAU)
            attach_drift(g, (0.58 * np.cos(ang), 0.58 * np.sin(ang)), (cell_c[0], cell_c[1], 3.5, 1.85))
        self.finish()


# ================================================================== S03 HS FUSION
class S03HsFusion(SpokenScene):
    def construct(self):
        badge = level_badge(0)
        stag = scope_tag("schematic")
        cell_bg = cell_outline(center=[0.35, -0.72, 0], width=11.0, height=4.9,
                               stroke_color=OTHER_GREY, stroke_width=3.6, fill_opacity=0.55, corner_radius=1.85)
        lamp_off = blue_lamp(on=False, scale=0.9).move_to([4.85, 2.05, 0])
        self.add(badge, stag, cell_bg, lamp_off)

        # DNA strip split around gene segments so no line ever crosses text
        dna_y = 0.35
        p_gene = RoundedRectangle(corner_radius=0.08, width=2.8, height=0.62,
                                  stroke_color=TARGET_TEAL, stroke_width=3.0,
                                  fill_color=TARGET_TEAL, fill_opacity=0.35).move_to([-0.8, dna_y, 0])
        p_gene_lab = T("protein gene", size=26, color=TARGET_TEAL, weight=BOLD).move_to(p_gene)
        dna_left = Line([-3.8, dna_y, 0], [p_gene.get_left()[0], dna_y, 0], color=OTHER_GREY, stroke_width=9.0)
        dna_right = Line([p_gene.get_right()[0], dna_y, 0], [4.4, dna_y, 0], color=OTHER_GREY, stroke_width=9.0)
        dna_tag = T("DNA", size=24, color=GREY).next_to(dna_left, LEFT, buff=0.22)
        self.add(dna_left, dna_right, dna_tag, p_gene, p_gene_lab)

        # Hop Grade 7 -> High school on first words
        self.at("how do you")
        badge_hop(self, badge, 1, run_time=0.6)

        # Join GFP gene flush to right end of protein gene
        self.at("join the gfp gene")
        g_gene = RoundedRectangle(corner_radius=0.08, width=1.9, height=0.62,
                                  stroke_color=GFP_GREEN, stroke_width=3.2,
                                  fill_color=GFP_GREEN, fill_opacity=0.22)
        g_gene_lab = T("GFP gene", size=26, color=GFP_GREEN, weight=BOLD)
        g_grp = VGroup(g_gene, g_gene_lab.move_to(g_gene))
        g_grp.move_to([3.3, dna_y + 0.72, 0])
        target_gx = p_gene.get_right()[0] + g_gene.width / 2
        dna_right_joined = Line([p_gene.get_right()[0] + g_gene.width, dna_y, 0], [4.4, dna_y, 0],
                                color=OTHER_GREY, stroke_width=9.0)
        self.play(FadeIn(g_grp, shift=DOWN * 0.2), run_time=0.35)
        self.play(
            g_grp.animate.move_to([target_gx, dna_y, 0]),
            Transform(dna_right, dna_right_joined),
            run_time=0.85,
            rate_func=smooth,
        )

        # Single continuous instruction arrow + single end mark after GREEN segment
        inst_arrow = Arrow(
            [p_gene.get_left()[0], dna_y + 0.58, 0],
            [g_gene.get_right()[0], dna_y + 0.58, 0],
            buff=0, color=TEXT, stroke_width=3.5, max_tip_length_to_length_ratio=0.06,
        )
        inst_lab = T("one continuous instruction", size=24, color=TEXT).next_to(inst_arrow, UP, buff=0.10)
        end_mark = VGroup(
            Line([g_gene.get_right()[0] + 0.10, dna_y - 0.38, 0],
                 [g_gene.get_right()[0] + 0.10, dna_y + 0.38, 0],
                 color=TEXT, stroke_width=4.0),
            T("end", size=22, color=GREY).move_to([g_gene.get_right()[0] + 0.45, dna_y + 0.46, 0]),
        )
        self.play(Create(inst_arrow), FadeIn(inst_lab), FadeIn(end_mark), run_time=0.65)

        # Copy strip peels off DNA; two-lobed ribosome moves along it pulling out TEAL + loose GREEN strand
        self.at("reads both as one")
        copy_y = -0.95
        copy_teal = Line([-2.2, copy_y, 0], [0.6, copy_y, 0], color=TARGET_TEAL, stroke_width=8.0)
        copy_green = Line([0.6, copy_y, 0], [2.5, copy_y, 0], color=GFP_GREEN, stroke_width=8.0)
        copy_strip = VGroup(copy_teal, copy_green)
        copy_strip.move_to([p_gene.get_left()[0] + 2.35, dna_y, 0])
        self.play(copy_strip.animate.move_to([0.15, copy_y, 0]), run_time=0.75)

        copy_lab = T("copy", size=22, color=GREY).next_to(copy_strip, LEFT, buff=0.38)
        ribo_top = Ellipse(width=0.72, height=0.38, stroke_color=TEXT, stroke_width=2.5, fill_color="#2a3242", fill_opacity=0.95)
        ribo_bot = Ellipse(width=0.58, height=0.30, stroke_color=TEXT, stroke_width=2.5, fill_color="#2a3242", fill_opacity=0.95)
        ribo = VGroup(ribo_top, ribo_bot)
        ribo_top.move_to([-2.1, copy_y + 0.24, 0])
        ribo_bot.move_to([-2.1, copy_y - 0.20, 0])
        self.play(FadeIn(copy_lab), FadeIn(ribo), run_time=0.35)

        # Linked chain pulled out: TEAL capsule followed by loose unfolded GREEN strand
        self.at("builds the protein")
        chain_y = -2.02
        chain_teal = capsule(TARGET_TEAL, length=1.25, thickness=0.40, kind=0, opacity=0.95, stroke_width=2.5)
        chain_teal.move_to([-0.55, chain_y, 0])
        strand_pts = [
            np.array([0.08, chain_y, 0]),
            np.array([0.38, chain_y + 0.22, 0]),
            np.array([0.66, chain_y - 0.18, 0]),
            np.array([0.96, chain_y + 0.20, 0]),
            np.array([1.28, chain_y - 0.15, 0]),
            np.array([1.58, chain_y + 0.11, 0]),
        ]
        loose_strand = VMobject(stroke_color=GFP_GREEN, stroke_width=5.5)
        loose_strand.set_points_smoothly(strand_pts)
        chain = VGroup(chain_teal, loose_strand)
        chain_lab = T("protein + unfolded GFP", size=24, color=TEXT).move_to([0.5, chain_y - 0.56, 0])

        self.play(
            ribo.animate.shift(RIGHT * 4.5),
            FadeIn(chain_teal, shift=RIGHT * 0.15),
            Create(loose_strand),
            run_time=1.35,
            rate_func=linear,
        )
        self.play(
            FadeIn(chain_lab),
            chain.animate.shift(DOWN * 0.14 + RIGHT * 0.55),
            run_time=0.85,
        )
        self.finish()


# ================================================================== S04 HS GLOW
class S04HsGlow(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(19)
        badge = level_badge(1)
        stag = scope_tag("schematic")
        lamp = blue_lamp(on=False, scale=1.15).move_to([4.1, 2.0, 0])
        self.add(badge, stag, lamp)

        # Carry forward centered & enlarged linked chain from s03
        teal_part = capsule(TARGET_TEAL, length=2.4, thickness=0.86, kind=0, opacity=0.95, stroke_width=3.5).move_to([-1.2, -0.1, 0])
        strand_pts = [
            np.array([0.02, -0.1, 0]),
            np.array([0.52, 0.50, 0]),
            np.array([1.02, -0.58, 0]),
            np.array([1.55, 0.45, 0]),
            np.array([2.05, -0.45, 0]),
            np.array([2.48, 0.25, 0]),
        ]
        loose_strand = VMobject(stroke_color=GFP_GREEN, stroke_width=9.0).set_points_smoothly(strand_pts)
        hero = VGroup(teal_part, loose_strand)
        self.add(hero)

        # Folds into simple barrel outline with dim GRAY core
        self.at("folds")
        barrel_body = RoundedRectangle(corner_radius=0.22, width=1.15, height=1.55,
                                       stroke_color=GFP_GREEN, stroke_width=6.0,
                                       fill_color=BG, fill_opacity=0.95).move_to([0.95, -0.1, 0])
        dim_core = Dot(radius=0.24, color=OTHER_GREY).set_opacity(0.55).move_to(barrel_body)
        linker = Line(teal_part.get_right(), barrel_body.get_left(), color=GFP_GREEN, stroke_width=5.0)
        self.play(
            ReplacementTransform(loose_strand, barrel_body),
            Create(linker),
            FadeIn(dim_core),
            run_time=0.85,
        )

        # Two white oxygen dots enter barrel; core matures (complete, unlit, no halo)
        self.at("uses oxygen")
        o1 = Dot(radius=0.14, color=OXYGEN_WHITE).move_to([2.8, 0.85, 0])
        o2 = Dot(radius=0.14, color=OXYGEN_WHITE).move_to([2.95, -0.95, 0])
        o_lab = T("oxygen", size=26, color=OXYGEN_WHITE).move_to([3.35, 0.0, 0])
        self.play(FadeIn(o1), FadeIn(o2), FadeIn(o_lab), run_time=0.35)
        self.play(
            o1.animate.move_to(barrel_body.get_center()),
            o2.animate.move_to(barrel_body.get_center()),
            run_time=0.75,
        )
        mature_core = Dot(radius=0.26, color=GFP_GREEN).set_opacity(0.95).move_to(barrel_body)
        self.play(
            FadeOut(o1), FadeOut(o2), FadeOut(o_lab),
            ReplacementTransform(dim_core, mature_core),
            run_time=0.5,
        )

        # Pull back slightly to show several tagged TEAL proteins drifting in cell (all unlit)
        self.at("make the working tag")
        cell = cell_outline(center=[0.35, -0.35, 0], width=9.0, height=5.2, corner_radius=2.2)
        cell.set_z_index(-2)
        others = VGroup()
        glow_t = ValueTracker(0.0)
        for i in range(4):
            tp = tagged_protein(scale=1.05, lit=False, core_mature=True)
            pos = [[-2.6, 0.95, 0], [2.5, -1.15, 0], [-1.95, -1.45, 0], [2.15, 0.85, 0]][i]
            tp.move_to(pos)
            others.add(tp)
        hero_all = VGroup(teal_part, linker, barrel_body, mature_core)
        hero_all.set_z_index(2)
        others.set_z_index(2)
        self.play(
            FadeIn(cell),
            hero_all.animate.scale(0.45).move_to([0.2, -0.25, 0]),
            FadeIn(others),
            run_time=0.9,
        )
        for idx, tp in enumerate(others):
            ang = rng.uniform(0, TAU)
            attach_drift(tp, (0.30 * np.cos(ang), 0.30 * np.sin(ang)), (0.35, -0.35, 3.5, 1.9))

            def make_halo_sync(prot):
                def sync(m, dt):
                    g = glow_t.get_value()
                    m.halo.move_to(m.bar.get_center())
                    m.halo[0].set_fill(opacity=g * 0.35)
                    m.halo[1].set_fill(opacity=g * 0.60)
                    m.halo[2].set_fill(opacity=g * 0.72)
                return sync

            tp.add_updater(make_halo_sync(tp))

        # Lamp switches ON, BLUE wave arrow enters one barrel
        self.at("absorbs blue light")
        lamp_on = blue_lamp(on=True, scale=1.15).move_to([4.1, 2.0, 0])
        b_center = barrel_body.get_center()
        blue_wave = wave_arrow([2.85, 1.55, 0], b_center + np.array([0.24, 0.38, 0]),
                               color=LAMP_BLUE, amp=0.10, cycles=2.5, stroke_width=4.0)
        self.play(FadeOut(lamp, run_time=0.15), FadeIn(lamp_on, run_time=0.25), Create(blue_wave), run_time=0.65)
        lamp = lamp_on

        # GREEN wave arrow leaves from the barrel's lower-right side (clear of the teal capsule),
        # halos appear on the central barrel and all drifting tagged proteins, label 'fluorescence'
        self.at("gives off green light")
        gw_start = barrel_body.get_bottom() + np.array([0.08, -0.06, 0])
        gw_end = np.array([b_center[0] + 0.55, -2.12, 0])
        green_wave = wave_arrow(gw_start, gw_end, color=HALO_GREEN, amp=0.10, cycles=2.5, stroke_width=4.0)
        hero_halo = green_halo(radius=0.82, opacity=0.85).move_to(b_center).set_z_index(1)
        self.play(
            Create(green_wave),
            FadeIn(hero_halo),
            glow_t.animate.set_value(0.82),
            run_time=0.65,
        )

        self.at("fluorescence")
        fl_lab = T("fluorescence", size=34, color=HALO_GREEN, weight=BOLD).move_to([0.35, 2.95, 0])
        self.play(FadeIn(fl_lab), run_time=0.35)
        self.wait(0.35)

        # Final word: lamp switches off, halos go out while cores stay intact
        lamp_end = blue_lamp(on=False, scale=1.15).move_to([4.1, 2.0, 0])
        self.play(
            FadeOut(lamp), FadeIn(lamp_end),
            FadeOut(blue_wave), FadeOut(green_wave),
            FadeOut(hero_halo),
            glow_t.animate.set_value(0.0),
            run_time=0.45,
        )
        self.finish()


# ================================================================== S05 HS USES
class S05HsUses(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        # Top center: tagged protein + tiny blue lamp glyph
        top_tp = tagged_protein(scale=1.25, lit=True, halo_opacity=0.65).move_to([0.4, 2.35, 0])
        top_lamp = blue_lamp(on=True, scale=0.72).next_to(top_tp, RIGHT, buff=0.45)
        self.add(badge, stag, top_tp, top_lamp)

        # Icon 1: cell biologist (organelles with moving green-haloed dots)
        self.at("cell biologists")
        c1_center = np.array([-3.9, -0.55, 0.0])
        c1_cell = RoundedRectangle(corner_radius=0.85, width=2.8, height=2.2, stroke_color=OTHER_GREY, stroke_width=3.0,
                                   fill_color="#141a24", fill_opacity=0.9).move_to(c1_center)
        org_a = Ellipse(width=0.78, height=0.52, stroke_color=TARGET_TEAL, stroke_width=2.5, fill_color=TARGET_TEAL, fill_opacity=0.18).move_to(c1_center + LEFT * 0.65)
        org_b = Ellipse(width=0.78, height=0.52, stroke_color=OTHER_GREY, stroke_width=2.5, fill_color=OTHER_GREY, fill_opacity=0.18).move_to(c1_center + RIGHT * 0.65)
        d1 = VGroup(green_halo(0.24, 0.65), Dot(radius=0.08, color=GFP_GREEN)).move_to(org_a)
        d2 = VGroup(green_halo(0.24, 0.65), Dot(radius=0.08, color=GFP_GREEN)).move_to(org_a.get_center() + UP * 0.12)
        l1 = T("cell biologist", size=26, color=TEXT, weight=BOLD).next_to(c1_cell, DOWN, buff=0.25)
        g1 = VGroup(c1_cell, org_a, org_b, d1, d2, l1)
        self.play(FadeIn(g1, shift=UP * 0.2), run_time=0.45)
        # Move dots between organelles
        d1_t = ValueTracker(0.0)
        d1.add_updater(lambda m: m.move_to(interpolate(org_a.get_center(), org_b.get_center(), 0.5 - 0.5 * np.cos(d1_t.get_value() * PI))))
        d2.add_updater(lambda m: m.move_to(interpolate(org_a.get_center() + UP * 0.12, org_b.get_center() + DOWN * 0.12, 0.5 - 0.5 * np.cos((d1_t.get_value() + 0.5) * PI))))
        self.play(d1_t.animate.set_value(2.2), run_time=2.6, rate_func=linear)

        # Icon 2: cancer researcher (dividing pair of schematic cells)
        self.at("cancer researchers")
        c2_center = np.array([0.0, -0.55, 0.0])
        ca = Circle(radius=0.82, stroke_color=OTHER_GREY, stroke_width=3.0, fill_color="#141a24", fill_opacity=0.9).move_to(c2_center + LEFT * 0.42)
        cb = Circle(radius=0.82, stroke_color=OTHER_GREY, stroke_width=3.0, fill_color="#141a24", fill_opacity=0.9).move_to(c2_center + RIGHT * 0.42)
        na = VGroup(green_halo(0.32, 0.65), Dot(radius=0.14, color=GFP_GREEN)).move_to(ca)
        nb = VGroup(green_halo(0.32, 0.65), Dot(radius=0.14, color=GFP_GREEN)).move_to(cb)
        l2 = T("cancer researcher", size=26, color=TEXT, weight=BOLD).move_to([c2_center[0], l1.get_center()[1], 0])
        g2 = VGroup(ca, cb, na, nb, l2)
        self.play(FadeIn(g2, shift=UP * 0.2), run_time=0.45)
        self.play(
            VGroup(ca, na).animate.shift(LEFT * 0.36),
            VGroup(cb, nb).animate.shift(RIGHT * 0.36),
            run_time=2.2,
            rate_func=smooth,
        )

        # Icon 3: neuroscientist (branching nerve fiber traced with green-haloed dots)
        self.at("neuroscientists")
        c3_center = np.array([3.95, -0.55, 0.0])
        soma = Circle(radius=0.34, stroke_color=OTHER_GREY, stroke_width=3.0, fill_color="#141a24", fill_opacity=0.9).move_to(c3_center + LEFT * 0.95)
        b_main = Line(soma.get_right(), c3_center + RIGHT * 0.25, color=OTHER_GREY, stroke_width=4.0)
        b_up = Line(c3_center + RIGHT * 0.25, c3_center + RIGHT * 1.15 + UP * 0.72, color=OTHER_GREY, stroke_width=3.2)
        b_dn = Line(c3_center + RIGHT * 0.25, c3_center + RIGHT * 1.15 + DOWN * 0.68, color=OTHER_GREY, stroke_width=3.2)
        b_mid = Line(c3_center + RIGHT * 0.25, c3_center + RIGHT * 1.25 + UP * 0.08, color=OTHER_GREY, stroke_width=3.2)
        l3 = T("neuroscientist", size=26, color=TEXT, weight=BOLD).move_to([c3_center[0], l1.get_center()[1], 0])
        n_dots = VGroup()
        for pt in [soma.get_center(), c3_center + LEFT * 0.2, c3_center + RIGHT * 0.25,
                   c3_center + RIGHT * 0.78 + UP * 0.42, c3_center + RIGHT * 1.15 + UP * 0.72,
                   c3_center + RIGHT * 0.78 + DOWN * 0.40, c3_center + RIGHT * 1.15 + DOWN * 0.68,
                   c3_center + RIGHT * 0.85 + UP * 0.05]:
            n_dots.add(VGroup(green_halo(0.20, 0.65), Dot(radius=0.07, color=GFP_GREEN)).move_to(pt))
        g3 = VGroup(soma, b_main, b_up, b_dn, b_mid, l3)
        self.play(FadeIn(g3, shift=UP * 0.2), LaggedStart(*[FadeIn(d, scale=0.6) for d in n_dots], lag_ratio=0.14), run_time=1.45)

        self.wait(0.45)
        d1.clear_updaters()
        d2.clear_updaters()
        self.play(FadeOut(g1), FadeOut(g2), FadeOut(g3), FadeOut(n_dots), run_time=0.4)
        self.finish()


# ================================================================== S06 COL READOUT
def build_readout_cell(center=np.array([-0.5, -0.45, 0.0]), width=7.2, height=4.6, doubled=False):
    rng = np.random.default_rng(23)
    cell = cell_outline(center=center, width=width, height=height, corner_radius=1.95)
    rim = VGroup()
    inside = VGroup()
    halo_op = 0.72 if doubled else 0.48
    # Keep proteins strictly paired so even indices = initial (edge: 20, inside: 10),
    # odd indices = added on doubling (edge: 40, inside: 20).
    # Window centers: win_edge at cell_c + RIGHT * 2.95, win_in at cell_c + LEFT * 0.25 (size 1.06).
    win_edge_spots = [
        (2.92, 0.28), (2.92, -0.02),
        (2.92, -0.32), (2.68, 0.14),
    ]
    rim_spots = []
    # 4 spots inside win_edge (indices 0,1,2,3 -> 2 initial, 2 added)
    rim_spots.extend(win_edge_spots)
    # 20 more rim spots around the rest of the perimeter (avoiding win_edge)
    n_other = 20
    for i in range(n_other):
        ang = 0.36 + i * (TAU - 0.72) / max(n_other - 1, 1)
        px = (width * 0.43) * np.cos(ang)
        py = (height * 0.41) * np.sin(ang)
        rim_spots.append((px, py))

    n_rim_use = len(rim_spots) if doubled else len(rim_spots) // 2
    for i in range(n_rim_use):
        idx = i if doubled else i * 2
        ox, oy = rim_spots[idx]
        tp = tagged_protein(scale=0.58, lit=True, halo_opacity=halo_op)
        tp.move_to([center[0] + ox, center[1] + oy, 0])
        rim.add(tp)

    # Inside window holds 1 protein initially (index 0) and 2 after doubling (indices 0 and 1).
    in_offsets = [
        (-0.25, 0.20), (-0.25, -0.20),
        (-1.45, 0.65), (-1.55, -0.45),
        (0.95, -0.45), (0.90, 0.72),
        (-0.45, -1.08), (0.25, -0.92),
        (-1.75, 0.10), (-1.20, -0.95),
        (1.30, 0.15), (0.55, 1.05),
    ]
    n_in_use = len(in_offsets) if doubled else len(in_offsets) // 2
    for i in range(n_in_use):
        idx = i if doubled else i * 2
        ox, oy = in_offsets[idx]
        tp = tagged_protein(scale=0.58, lit=True, halo_opacity=halo_op * 0.85)
        tp.move_to([center[0] + ox, center[1] + oy, 0])
        inside.add(tp)
    return cell, rim, inside


class S06ColReadout(SpokenScene):
    def construct(self):
        badge = level_badge(1)
        stag = scope_tag("schematic")
        cell_c = np.array([-0.9, -0.35, 0.0])
        cell, rim, inside = build_readout_cell(center=cell_c, width=7.0, height=4.5, doubled=False)
        lamp = blue_lamp(on=True, scale=1.0).move_to([2.25, 2.05, 0])
        win_edge = make_sampling_window(cell_c + RIGHT * 2.95, size_w=1.06, label_text="edge", label_dir=RIGHT)
        win_edge.lab.shift(UP * 0.55 + RIGHT * 0.16)
        win_in = make_sampling_window(cell_c + LEFT * 0.25, size_w=1.06, label_text="inside", label_dir=UP)
        self.add(badge, stag, cell, rim, inside, lamp, win_edge, win_in)

        self.at("how do you")
        badge_hop(self, badge, 2, run_time=0.6)

        # Readings tied to ValueTrackers, clearly outside the cell proteins
        edge_v = ValueTracker(20.0)
        in_v = ValueTracker(10.0)
        self.at("more tags")
        edge_read = always_redraw(lambda: M(f"edge: {edge_v.get_value():.0f}", size=26, color=HALO_GREEN)
                                  .next_to(win_edge.box, RIGHT, buff=0.22).shift(DOWN * 0.12))
        in_read = always_redraw(lambda: M(f"inside: {in_v.get_value():.0f}", size=26, color=TARGET_TEAL)
                                .move_to([cell_c[0], -3.05, 0]))
        self.play(FadeIn(edge_read), FadeIn(in_read), run_time=0.45)

        self.at("some cells make more")
        x2_chip = boxed_label("×2?", LEVEL_GOLD, size=28, pad=0.18).move_to([cell_c[0] - 4.05, cell_c[1] + 0.85, 0])
        self.play(FadeIn(x2_chip, scale=0.85), run_time=0.35)

        self.at("divide average edge")
        formula_1 = M("edge ÷ inside = ratio", size=28, color=TEXT).move_to([1.3, 3.05, 0])
        self.play(FadeIn(formula_1), run_time=0.45)
        formula_2 = M("20 ÷ 10 = 2", size=34, color=LEVEL_GOLD).move_to([4.5, -1.95, 0])
        self.play(FadeIn(formula_2), run_time=0.45)

        self.at("doubling both")
        _, rim2, inside2 = build_readout_cell(center=cell_c, width=7.0, height=4.5, doubled=True)
        extra = VGroup(*[rim2[i] for i in range(1, len(rim2), 2)], *[inside2[i] for i in range(1, len(inside2), 2)])
        self.play(
            FadeIn(extra),
            edge_v.animate.set_value(40.0),
            in_v.animate.set_value(20.0),
            FadeOut(x2_chip),
            run_time=1.0,
        )
        formula_3 = M("40 ÷ 20 = 2", size=34, color=LEVEL_GOLD).move_to([4.5, -1.95, 0])
        self.play(swap(formula_2, formula_3, run_time=0.45))
        self.play(formula_3[-1].animate.scale(1.45), rate_func=there_and_back, run_time=0.45)
        self.finish()


# ================================================================== S07/S08/S09 SHARED TWO-CELL BUILDER
def build_ab_cells(with_drift=True):
    rng = np.random.default_rng(31)
    cA = np.array([-3.15, 0.15, 0.0])
    cB = np.array([3.15, 0.15, 0.0])
    w, h = 4.65, 3.55

    # Cell A: uniformly bright GREEN across both rim and interior (no bright rim border!).
    cellA = cell_outline(center=cA, width=w, height=h, corner_radius=1.50,
                         stroke_color=HALO_GREEN, stroke_width=3.6,
                         fill_color="#2a6e3b", fill_opacity=0.88)
    # Invisible ringA placeholder kept for API compatibility (no rim emphasis on uniform Cell A).
    ringA = cell_outline(center=cA, width=w - 0.14, height=h - 0.14, corner_radius=1.43,
                         stroke_color=HALO_GREEN, stroke_width=0.0, fill_opacity=0.0)
    ringA.layout_ok = True

    # Cell B: dark interior with a medium-bright GREEN halo ring at its rim (40 vs 10).
    cellB = cell_outline(center=cB, width=w, height=h, corner_radius=1.50,
                         stroke_color=OTHER_GREY, stroke_width=3.6,
                         fill_color="#141e22", fill_opacity=0.92)
    ringB = cell_outline(center=cB, width=w - 0.14, height=h - 0.14, corner_radius=1.43,
                         stroke_color=HALO_GREEN, stroke_width=11.0, fill_opacity=0.0).set_stroke(opacity=0.45)
    ringB.layout_ok = True

    # Window centers: edge at +1.85, inside at -0.35, size_w=0.86
    # Cell A: 6 bright proteins inside wAi ('inside: 60'), 6 bright proteins inside wAe ('edge: 60'),
    # plus uniform scatter across the rest of Cell A.
    ptsA = VGroup()
    a_win_i = [
        (-0.35 - 0.19, 0.24), (-0.35 + 0.19, 0.24),
        (-0.35 - 0.19, 0.00), (-0.35 + 0.19, 0.00),
        (-0.35 - 0.19, -0.24), (-0.35 + 0.19, -0.24),
    ]
    a_win_e = [
        (1.85 - 0.19, 0.24), (1.85 + 0.19, 0.24),
        (1.85 - 0.19, 0.00), (1.85 + 0.19, 0.00),
        (1.85 - 0.19, -0.24), (1.85 + 0.19, -0.24),
    ]
    a_rest = [
        (-1.55, 0.55), (-1.20, 1.05), (-0.35, 1.15), (0.65, 1.12),
        (-1.62, -0.22), (-1.35, -0.88), (-0.55, -1.12), (0.38, -1.12),
        (1.22, -0.92), (0.72, -0.22),
    ]
    for ox, oy in a_win_i + a_win_e:
        p = tagged_protein(scale=0.35, lit=True, halo_opacity=0.80)
        p.move_to([cA[0] + ox, cA[1] + oy, 0])
        if with_drift:
            base = p.get_center().copy()
            ph = rng.uniform(0, TAU)
            p._t0 = 0.0
            def make_bob_win(b, phase):
                def u(m, dt):
                    m._t0 += dt
                    m.move_to(b + np.array([0.025 * np.cos(1.1 * m._t0 + phase), 0.02 * np.sin(1.4 * m._t0 + phase), 0.0]))
                return u
            p.add_updater(make_bob_win(base, ph))
        ptsA.add(p)
    for ox, oy in a_rest:
        p = tagged_protein(scale=0.40, lit=True, halo_opacity=0.78)
        p.move_to([cA[0] + ox, cA[1] + oy, 0])
        if with_drift:
            base = p.get_center().copy()
            ph = rng.uniform(0, TAU)
            p._t0 = 0.0
            def make_bob(b, phase):
                def u(m, dt):
                    m._t0 += dt
                    m.move_to(b + np.array([0.06 * np.cos(1.1 * m._t0 + phase), 0.05 * np.sin(1.4 * m._t0 + phase), 0.0]))
                return u
            p.add_updater(make_bob(base, ph))
        ptsA.add(p)

    # Cell B: 4 medium proteins inside wBe ('edge: 40'), 1 dim protein inside wBi ('inside: 10'),
    # clear rim ring of proteins, and very sparse/dim interior!
    ptsB = VGroup()
    b_win_e = [
        (1.85 - 0.19, 0.18), (1.85 + 0.19, 0.18),
        (1.85 - 0.19, -0.18), (1.85 + 0.19, -0.18),
    ]
    b_win_i = [(-0.35, 0.0)]
    for ox, oy in b_win_e:
        p = tagged_protein(scale=0.35, lit=True, halo_opacity=0.50)
        p.move_to([cB[0] + ox, cB[1] + oy, 0])
        if with_drift:
            base = p.get_center().copy()
            ph = rng.uniform(0, TAU)
            p._t0 = 0.0
            def make_bob_be(b, phase):
                def u(m, dt):
                    m._t0 += dt
                    m.move_to(b + np.array([0.025 * np.cos(1.0 * m._t0 + phase), 0.02 * np.sin(1.3 * m._t0 + phase), 0.0]))
                return u
            p.add_updater(make_bob_be(base, ph))
        ptsB.add(p)
    for ox, oy in b_win_i:
        p = tagged_protein(scale=0.35, lit=True, halo_opacity=0.18)
        p.move_to([cB[0] + ox, cB[1] + oy, 0])
        if with_drift:
            base = p.get_center().copy()
            ph = rng.uniform(0, TAU)
            p._t0 = 0.0
            def make_bob_bi(b, phase):
                def u(m, dt):
                    m._t0 += dt
                    m.move_to(b + np.array([0.03 * np.cos(1.0 * m._t0 + phase), 0.025 * np.sin(1.3 * m._t0 + phase), 0.0]))
                return u
            p.add_updater(make_bob_bi(base, ph))
        ptsB.add(p)
    # Clear rim ring around the rest of Cell B (skipping right edge where wBe and its label sit)
    for i in range(10):
        ang = 0.72 + i * (TAU - 1.27) / 9
        p = tagged_protein(scale=0.40, lit=True, halo_opacity=0.48)
        px = cB[0] + 1.85 * np.cos(ang)
        py = cB[1] + 1.32 * np.sin(ang)
        p.move_to([px, py, 0])
        ptsB.add(p)

    lamp = blue_lamp(on=True, scale=0.95).move_to([0.0, 2.35, 0])
    headA = T("Cell A", size=30, color=TEXT, weight=BOLD).move_to([cA[0], 2.28, 0])
    headB = T("Cell B", size=30, color=TEXT, weight=BOLD).move_to([cB[0], 2.28, 0])

    # Place 'edge' labels cleanly inside the flat upper-right cell space clear of the rim curve
    wAe = make_sampling_window(cA + RIGHT * 1.85, size_w=0.86, label_text="edge", label_dir=UP)
    wAe.lab.move_to([cA[0] + 1.05, cA[1] + 0.66, 0])
    wAi = make_sampling_window(cA + LEFT * 0.35, size_w=0.86, label_text="inside", label_dir=UP)
    wBe = make_sampling_window(cB + RIGHT * 1.85, size_w=0.86, label_text="edge", label_dir=UP)
    wBe.lab.move_to([cB[0] + 1.05, cB[1] + 0.66, 0])
    wBi = make_sampling_window(cB + LEFT * 0.35, size_w=0.86, label_text="inside", label_dir=UP)

    return dict(
        cA=cA, cB=cB, cellA=cellA, cellB=cellB, ringA=ringA, ringB=ringB,
        ptsA=ptsA, ptsB=ptsB, lamp=lamp, headA=headA, headB=headB,
        wAe=wAe, wAi=wAi, wBe=wBe, wBi=wBi,
    )


def ab_readings(ab):
    # Cleanly below each cell outline so no protein or rim ever touches the numbers
    rAi = M("inside: 60", size=24, color=HALO_GREEN).move_to([ab["cA"][0] - 1.05, -2.02, 0])
    rAe = M("edge: 60", size=24, color=HALO_GREEN).move_to([ab["cA"][0] + 1.05, -2.02, 0])
    rBi = M("inside: 10", size=24, color=TARGET_TEAL).move_to([ab["cB"][0] - 1.05, -2.02, 0])
    rBe = M("edge: 40", size=24, color=HALO_GREEN).move_to([ab["cB"][0] + 1.05, -2.02, 0])
    return rAe, rAi, rBe, rBi


# ================================================================== S07 COL PREDICT
class S07ColPredict(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        ab = build_ab_cells(with_drift=True)
        rAe, rAi, rBe, rBi = ab_readings(ab)
        self.add(badge, stag, ab["cellA"], ab["ringA"], ab["cellB"], ab["ringB"],
                 ab["ptsA"], ab["ptsB"], ab["lamp"], ab["headA"], ab["headB"],
                 ab["wAe"], ab["wAi"], ab["wBe"], ab["wBi"])

        self.at("60 at its edge")
        self.play(FadeIn(rAe), run_time=0.3)
        self.at("60 inside")
        self.play(FadeIn(rAi), run_time=0.3)
        self.at("40 at its edge")
        self.play(FadeIn(rBe), run_time=0.3)
        self.at("10 inside")
        self.play(FadeIn(rBi), run_time=0.3)

        self.at("which cell's protein")
        q = question_card("Which cell favors its edge?", y=-2.95, size=32)
        self.play(FadeIn(q), run_time=0.4)
        self.finish()


# ================================================================== S08 PAUSE
class S08Pause(PredictPause):
    QUESTION = "Which cell favors its edge?"
    CARD = {"y": -2.95, "size": 32}
    RING_AT = (5.95, -2.95, 0)
    SECONDS = 4.5

    def backdrop(self):
        ab = build_ab_cells(with_drift=False)
        rAe, rAi, rBe, rBi = ab_readings(ab)
        stag_left = T("schematic", 24, GREY).move_to([-5.65, -3.28, 0])
        return VGroup(
            stag_left,
            ab["cellA"], ab["ringA"], ab["cellB"], ab["ringB"],
            ab["ptsA"], ab["ptsB"], ab["lamp"], ab["headA"], ab["headB"],
            ab["wAe"], ab["wAi"], ab["wBe"], ab["wBi"],
            rAe, rAi, rBe, rBi,
        )


# ================================================================== S09 COL ANSWER
class S09ColAnswer(SpokenScene):
    def construct(self):
        badge = level_badge(2)
        stag = scope_tag("schematic")
        ab = build_ab_cells(with_drift=True)
        rAe, rAi, rBe, rBi = ab_readings(ab)
        self.add(badge, stag, ab["cellA"], ab["ringA"], ab["cellB"], ab["ringB"],
                 ab["ptsA"], ab["ptsB"], ab["lamp"], ab["headA"], ab["headB"],
                 ab["wAe"], ab["wAi"], ab["wBe"], ab["wBi"],
                 rAe, rAi, rBe, rBi)

        self.at("cell b")
        self.play(ab["ringB"].animate.set_stroke(width=26, opacity=0.82), rate_func=there_and_back, run_time=0.65)

        self.at("edge glows brighter")
        self.play(rAe.animate.scale(1.28), rate_func=there_and_back, run_time=0.55)

        self.at("cell a's ratio")
        calcA = M("60 ÷ 60 = 1", size=32, color=TEXT).move_to([ab["cA"][0], -2.45, 0])
        self.play(FadeOut(rAe), FadeOut(rAi), FadeIn(calcA), run_time=0.45)

        self.at("edge matches inside")
        tagA = T("edge = inside", size=28, color=GREY, weight=BOLD).next_to(calcA, DOWN, buff=0.14)
        self.play(FadeIn(tagA), run_time=0.4)

        self.at("cell b's")
        calcB = M("40 ÷ 10 = 4", size=32, color=HALO_GREEN).move_to([ab["cB"][0], -2.45, 0])
        self.play(FadeOut(rBe), FadeOut(rBi), FadeIn(calcB), run_time=0.45)

        self.at("4 times as bright")
        tagB = T("edge 4× inside", size=28, color=HALO_GREEN, weight=BOLD).next_to(calcB, DOWN, buff=0.14)
        self.play(FadeIn(tagB), run_time=0.4)
        self.finish()


# ================================================================== S10 GRAD CONTROLS
class S10GradControls(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(43)
        badge = level_badge(2)
        stag = scope_tag("schematic")
        self.add(badge, stag)

        # Brief inset: protein with GOLD address signal end
        prot = capsule(TARGET_TEAL, length=2.4, thickness=0.72, kind=0, opacity=0.95, stroke_width=3.0).move_to([-0.2, 0.3, 0])
        addr = RoundedRectangle(corner_radius=0.16, width=0.55, height=0.72,
                                stroke_color=LEVEL_GOLD, stroke_width=3.0,
                                fill_color=LEVEL_GOLD, fill_opacity=0.92).move_to(prot.get_right() + LEFT * 0.22)
        addr_lab = T("address signal", size=26, color=LEVEL_GOLD, weight=BOLD).next_to(addr, UP, buff=0.18)
        inset = VGroup(prot, addr, addr_lab)
        self.add(inset)

        self.at("what could fool")
        badge_hop(self, badge, 3, run_time=0.6)

        # Version 1: separate gene strip [TEAL | GREEN] builds protein with GFP covering GOLD end
        self.at("hide a protein's")
        v1_gene = VGroup(
            RoundedRectangle(corner_radius=0.06, width=1.1, height=0.34, stroke_color=TARGET_TEAL, fill_color=TARGET_TEAL, fill_opacity=0.45),
            RoundedRectangle(corner_radius=0.06, width=0.75, height=0.34, stroke_color=GFP_GREEN, fill_color=GFP_GREEN, fill_opacity=0.25),
        ).arrange(RIGHT, buff=0.04).move_to([-3.1, 0.95, 0])
        v1_p = capsule(TARGET_TEAL, length=1.6, thickness=0.48, kind=0, opacity=0.95, stroke_width=2.5).move_to([-3.1, -0.2, 0])
        v1_addr = RoundedRectangle(corner_radius=0.1, width=0.38, height=0.48, stroke_color=LEVEL_GOLD, fill_color=LEVEL_GOLD, fill_opacity=0.85).move_to(v1_p.get_right() + LEFT * 0.14)
        v1_gfp = gfp_barrel(height=0.58, width=0.50, core_color=GFP_GREEN, core_opacity=0.85).move_to(v1_addr.get_center() + RIGHT * 0.08)
        v1_lab = T("v1: signal hidden", size=26, color=MISMATCH_RED, weight=BOLD).next_to(v1_p, DOWN, buff=0.28)
        v1_grp = VGroup(v1_gene, v1_p, v1_addr, v1_gfp, v1_lab)
        self.play(FadeOut(inset), FadeIn(v1_grp), run_time=0.65)

        # Version 2: DIFFERENT gene strip [GREEN | TEAL] builds protein with exposed GOLD end
        self.at("tag the other end")
        v2_gene = VGroup(
            RoundedRectangle(corner_radius=0.06, width=0.75, height=0.34, stroke_color=GFP_GREEN, fill_color=GFP_GREEN, fill_opacity=0.25),
            RoundedRectangle(corner_radius=0.06, width=1.1, height=0.34, stroke_color=TARGET_TEAL, fill_color=TARGET_TEAL, fill_opacity=0.45),
        ).arrange(RIGHT, buff=0.04).move_to([3.1, 0.95, 0])
        v2_p = capsule(TARGET_TEAL, length=1.6, thickness=0.48, kind=0, opacity=0.95, stroke_width=2.5).move_to([3.1, -0.2, 0])
        v2_addr = RoundedRectangle(corner_radius=0.1, width=0.38, height=0.48, stroke_color=LEVEL_GOLD, fill_color=LEVEL_GOLD, fill_opacity=0.95).move_to(v2_p.get_right() + LEFT * 0.14)
        v2_gfp = gfp_barrel(height=0.58, width=0.50, core_color=GFP_GREEN, core_opacity=0.85).next_to(v2_p, LEFT, buff=0.04)
        v2_lab = T("v2: signal exposed", size=26, color=HALO_GREEN, weight=BOLD).next_to(v2_p, DOWN, buff=0.28)
        v2_grp = VGroup(v2_gene, v2_p, v2_addr, v2_gfp, v2_lab)
        self.play(FadeIn(v2_grp, shift=LEFT * 0.2), run_time=0.65)

        # Compare both cells with separate MAGENTA edge marker
        self.at("separate edge marker")
        c1, c2 = np.array([-3.1, -0.15, 0.0]), np.array([3.1, -0.15, 0.0])
        cell1 = cell_outline(center=c1, width=4.35, height=3.35, corner_radius=1.42, stroke_color=MARKER_MAGENTA, stroke_width=6.0)
        cell2 = cell_outline(center=c2, width=4.35, height=3.35, corner_radius=1.42, stroke_color=MARKER_MAGENTA, stroke_width=6.0)
        lamp = blue_lamp(on=True, scale=0.95).move_to([0.0, 2.15, 0])
        marker_lab = T("edge marker", size=26, color=MARKER_MAGENTA, weight=BOLD).move_to([0.0, -2.75, 0])
        t1 = T("version 1", size=26, color=TEXT, weight=BOLD).move_to([c1[0], 2.02, 0])
        t2 = T("version 2", size=26, color=TEXT, weight=BOLD).move_to([c2[0], 2.02, 0])

        p1 = VGroup()
        for i in range(6):
            ang = rng.uniform(0, TAU)
            rad = np.sqrt(rng.uniform(0.05, 0.48))
            tp = tagged_protein(scale=0.55, lit=True, halo_opacity=0.62)
            tp.move_to([c1[0] + 1.45 * rad * np.cos(ang), c1[1] + 1.05 * rad * np.sin(ang), 0])
            fang = rng.uniform(0, TAU)
            attach_drift(tp, (0.28 * np.cos(fang), 0.28 * np.sin(fang)), (c1[0], c1[1], 1.25, 0.9))
            p1.add(tp)
        p2 = VGroup()
        for i in range(6):
            ang = i * TAU / 6 + 0.25
            tp = tagged_protein(scale=0.55, lit=True, halo_opacity=0.65)
            tp.move_to([c2[0] + 1.90 * np.cos(ang), c2[1] + 1.40 * np.sin(ang), 0])
            p2.add(tp)

        self.play(
            FadeOut(v1_grp), FadeOut(v2_grp),
            FadeIn(cell1), FadeIn(cell2), FadeIn(lamp),
            FadeIn(marker_lab), FadeIn(t1), FadeIn(t2),
            FadeIn(p1), FadeIn(p2),
            run_time=0.8,
        )

        self.at("matching patterns")
        ok_lab = T("possible match", size=28, color=HALO_GREEN, weight=BOLD).move_to([c2[0], -2.62, 0])
        self.play(FadeIn(ok_lab), run_time=0.4)

        self.at("mismatch")
        warn_ring = DashedVMobject(
            RoundedRectangle(corner_radius=1.52, width=4.72, height=3.70, stroke_color=MISMATCH_RED, stroke_width=4.5).move_to(c1),
            num_dashes=28,
        )
        warn_ring.layout_ok = True
        bad_lab = T("possible mismatch", size=28, color=MISMATCH_RED, weight=BOLD).move_to([c1[0], -2.62, 0])
        self.play(Create(warn_ring), FadeIn(bad_lab), run_time=0.55)
        self.finish()


# ================================================================== S11 GRAD LIMITS
class S11GradLimits(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(53)
        badge = level_badge(3)
        stag = scope_tag("schematic")
        cL, cR = np.array([-3.15, -0.15, 0.0]), np.array([3.15, -0.15, 0.0])

        # Left panel: untagged control with constant very faint diffuse GREEN haze from start
        cellL = cell_outline(center=cL, width=4.4, height=3.35, corner_radius=1.42,
                             fill_color=HALO_GREEN, fill_opacity=0.10)
        headL = T("untagged control", size=28, color=TEXT, weight=BOLD).move_to([cL[0] - 0.18, 1.92, 0])
        lampL = blue_lamp(on=True, scale=0.80).move_to([cL[0] + 1.85, 1.72, 0])
        greysL = VGroup()
        # Keep drifting grey proteins strictly in the lower half of cellL clear of window labels
        grey_spots = [
            (-1.25, -0.65), (-0.55, -0.95), (0.25, -0.82), (0.85, -0.58),
            (-1.35, -0.10), (-0.95, 1.05), (0.15, 1.05), (0.78, 0.92),
        ]
        for ox, oy in grey_spots:
            c = capsule(OTHER_GREY, length=0.38, thickness=0.17, kind=int(rng.integers(1, 4)), opacity=0.55)
            c.rotate(rng.uniform(0, PI)).move_to([cL[0] + ox, cL[1] + oy, 0])
            base = c.get_center().copy()
            ph = rng.uniform(0, TAU)
            c._t0 = 0.0
            def mk_drift(b, phase):
                def u(m, dt):
                    m._t0 += dt
                    m.move_to(b + np.array([0.09 * np.cos(1.0 * m._t0 + phase), 0.07 * np.sin(1.25 * m._t0 + phase), 0.0]))
                return u
            c.add_updater(mk_drift(base, ph))
            greysL.add(c)
        wLe = make_sampling_window(cL + RIGHT * 1.75, size_w=0.66, label_text="edge", label_dir=UP)
        wLe.lab.move_to([cL[0] + 1.05, cL[1] + 0.50, 0])
        wLi = make_sampling_window(cL + LEFT * 0.25, size_w=0.66, label_text="inside", label_dir=UP)

        # Right panel: edge-tagged cell from s10 with 6 TEAL proteins at rim
        cellR = cell_outline(center=cR, width=4.4, height=3.35, corner_radius=1.42)
        headR = T("tagged cell", size=28, color=TARGET_TEAL, weight=BOLD).move_to([cR[0] - 0.12, 1.92, 0])
        lampR = blue_lamp(on=True, scale=0.80).move_to([cR[0] + 1.85, 1.72, 0])
        wRe = make_sampling_window(cR + RIGHT * 1.75, size_w=0.66, label_text="edge", label_dir=UP)
        wRe.lab.move_to([cR[0] + 1.05, cR[1] + 0.50, 0])
        wRi = make_sampling_window(cR + LEFT * 0.25, size_w=0.66, label_text="inside", label_dir=UP)
        rim_tags = VGroup()
        tag_angles = [0.98, 1.72, 2.65, 3.65, 4.71, 5.58]
        for ang in tag_angles:
            tp = tagged_protein(scale=0.52, lit=True, halo_opacity=0.68)
            tp.move_to([cR[0] + 1.88 * np.cos(ang), cR[1] + 1.38 * np.sin(ang), 0])
            rim_tags.add(tp)

        self.add(badge, stag, cellL, headL, lampL, greysL, wLe, wLi,
                 cellR, headR, lampR, wRe, wRi, rim_tags)

        self.at("background")
        bg_lab = T("background", size=26, color=HALO_GREEN).move_to([cL[0], -2.28, 0])
        self.play(FadeIn(bg_lab), run_time=0.4)

        self.at("subtract it")
        sub_chip = boxed_label("− background", HALO_GREEN, size=24, pad=0.14).move_to([cL[0], -2.92, 0])
        self.play(FadeIn(sub_chip), run_time=0.25)
        self.play(sub_chip.animate.move_to([cR[0], -2.28, 0]), run_time=0.85, rate_func=smooth)

        self.at("slowly breaks")
        pb_lab = T("photobleaching", size=30, color=MISMATCH_RED, weight=BOLD).move_to([0.0, 2.92, 0])
        self.play(FadeIn(pb_lab), run_time=0.35)
        # Halos fade ONE BY ONE as each core dims to GRAY; all 6 capsules & GREEN outlines stay at rim!
        for tp in rim_tags:
            self.play(
                tp.halo.animate.set_opacity(0.0),
                tp.bar.core.animate.set_color(OTHER_GREY).set_opacity(0.45),
                run_time=0.45,
            )

        self.at("does not always mean")
        note = T("one possible cause of fading", size=26, color=TEXT).move_to([cR[0], -2.82, 0])
        self.play(FadeIn(note), run_time=0.4)
        self.finish()


# ================================================================== S12 GRAD ENABLED
class S12GradEnabled(SpokenScene):
    def construct(self):
        badge = level_badge(3)
        stag = scope_tag("schematic")
        src_tp = tagged_protein(scale=0.95, lit=True, halo_opacity=0.65).move_to([-5.25, -0.35, 0])
        src_lamp = blue_lamp(on=True, scale=0.72).move_to([-5.25, 0.72, 0])
        self.add(badge, stag, src_tp, src_lamp)

        # 1. FRET biosensors (CYAN donor -> YELLOW acceptor)
        self.at("fret biosensors")
        c1 = np.array([-2.3, -0.35, 0.0])
        donor = Circle(radius=0.42, stroke_color=FRET_CYAN, stroke_width=3.5, fill_color=FRET_CYAN, fill_opacity=0.35).move_to(c1 + LEFT * 0.62)
        d_lab = T("D", size=24, color=FRET_CYAN, weight=BOLD).move_to(donor)
        acc = Circle(radius=0.42, stroke_color=FRET_YELLOW, stroke_width=3.5, fill_color=FRET_YELLOW, fill_opacity=0.35).move_to(c1 + RIGHT * 0.62)
        a_lab = T("A", size=24, color=FRET_YELLOW, weight=BOLD).move_to(acc)
        in_arrow = Arrow(c1 + LEFT * 0.62 + UP * 1.15, donor.get_top() + UP * 0.06, buff=0, color=LAMP_BLUE, stroke_width=3.2)
        et_arrow = Arrow(donor.get_right() + RIGHT * 0.06, acc.get_left() + LEFT * 0.06, buff=0, color=FRET_YELLOW, stroke_width=3.5)
        l1 = T("FRET biosensors", size=26, color=TEXT, weight=BOLD).move_to([c1[0], -1.65, 0])
        g1 = VGroup(donor, d_lab, acc, a_lab, in_arrow, et_arrow, l1)
        self.play(FadeIn(g1, shift=UP * 0.2), run_time=0.55)
        self.play(acc.animate.set_fill(opacity=0.72), rate_func=there_and_back, run_time=0.8)

        # 2. Super-resolution microscopy (microscope icon + 2 resolved green points)
        self.at("super")
        c2 = np.array([1.2, -0.35, 0.0])
        scope_body = RoundedRectangle(corner_radius=0.06, width=0.32, height=0.88, stroke_color=TEXT, stroke_width=2.5, fill_color="#2a3242", fill_opacity=1.0).move_to(c2 + LEFT * 0.55 + UP * 0.25)
        scope_base = RoundedRectangle(corner_radius=0.05, width=0.85, height=0.18, stroke_color=TEXT, stroke_width=2.5, fill_color="#2a3242", fill_opacity=1.0).move_to(c2 + LEFT * 0.55 + DOWN * 0.45)
        scope_arm = Line(c2 + LEFT * 0.55 + UP * 0.25, c2 + LEFT * 0.55 + DOWN * 0.36, color=TEXT, stroke_width=3.5)
        pt1 = VGroup(green_halo(0.28, 0.72), Dot(radius=0.08, color=HALO_GREEN)).move_to(c2 + RIGHT * 0.32 + UP * 0.15)
        pt2 = VGroup(green_halo(0.28, 0.72), Dot(radius=0.08, color=HALO_GREEN)).move_to(c2 + RIGHT * 0.92 + UP * 0.15)
        l2 = T("super-resolution\nmicroscopy", size=24, color=TEXT, weight=BOLD).move_to([c2[0], -1.80, 0])
        g2 = VGroup(scope_arm, scope_body, scope_base, pt1, pt2, l2)
        self.play(FadeIn(g2, shift=UP * 0.2), run_time=0.55)

        # 3. Lineage tracing (branching tree: GREEN founder & branch vs GRAY branches)
        self.at("lineage tracing")
        c3 = np.array([4.65, -0.35, 0.0])
        root = VGroup(green_halo(0.22, 0.65), Circle(radius=0.18, stroke_color=GFP_GREEN, stroke_width=2.5, fill_color=BG, fill_opacity=0.95)).move_to(c3 + UP * 0.85)
        left1 = VGroup(green_halo(0.22, 0.65), Circle(radius=0.16, stroke_color=GFP_GREEN, stroke_width=2.5, fill_color=BG, fill_opacity=0.95)).move_to(c3 + LEFT * 0.55 + UP * 0.05)
        right1 = Circle(radius=0.16, stroke_color=OTHER_GREY, stroke_width=2.5, fill_color=OTHER_GREY, fill_opacity=0.35).move_to(c3 + RIGHT * 0.55 + UP * 0.05)
        ll2 = VGroup(green_halo(0.20, 0.65), Circle(radius=0.14, stroke_color=GFP_GREEN, stroke_width=2.5, fill_color=BG, fill_opacity=0.95)).move_to(c3 + LEFT * 0.95 + DOWN * 0.72)
        lr2 = VGroup(green_halo(0.20, 0.65), Circle(radius=0.14, stroke_color=GFP_GREEN, stroke_width=2.5, fill_color=BG, fill_opacity=0.95)).move_to(c3 + LEFT * 0.18 + DOWN * 0.72)
        rl2 = Circle(radius=0.14, stroke_color=OTHER_GREY, stroke_width=2.5, fill_color=OTHER_GREY, fill_opacity=0.35).move_to(c3 + RIGHT * 0.25 + DOWN * 0.72)
        rr2 = Circle(radius=0.14, stroke_color=OTHER_GREY, stroke_width=2.5, fill_color=OTHER_GREY, fill_opacity=0.35).move_to(c3 + RIGHT * 0.95 + DOWN * 0.72)
        edges = VGroup(
            Line(root.get_bottom(), left1.get_top(), color=GFP_GREEN, stroke_width=2.8),
            Line(root.get_bottom(), right1.get_top(), color=OTHER_GREY, stroke_width=2.5),
            Line(left1.get_bottom(), ll2.get_top(), color=GFP_GREEN, stroke_width=2.8),
            Line(left1.get_bottom(), lr2.get_top(), color=GFP_GREEN, stroke_width=2.8),
            Line(right1.get_bottom(), rl2.get_top(), color=OTHER_GREY, stroke_width=2.5),
            Line(right1.get_bottom(), rr2.get_top(), color=OTHER_GREY, stroke_width=2.5),
        )
        l3 = T("lineage tracing", size=26, color=TEXT, weight=BOLD).move_to([c3[0], -1.65, 0])
        g3 = VGroup(edges, root, left1, right1, ll2, lr2, rl2, rr2, l3)
        self.play(FadeIn(g3, shift=UP * 0.2), run_time=0.55)

        self.wait(0.45)
        self.play(FadeOut(g1), FadeOut(g2), FadeOut(g3), run_time=0.4)
        self.finish()


# ================================================================== S13 CLOSE
class S13Close(SpokenScene):
    def construct(self):
        rng = np.random.default_rng(61)
        badge = level_badge(3)
        stag = scope_tag("schematic")

        # Schematic edge-and-inside cell on the right
        cell_c = np.array([3.35, -0.35, 0.0])
        cell = cell_outline(center=cell_c, width=5.1, height=4.1, corner_radius=1.7)
        lamp = blue_lamp(on=True, scale=0.95).move_to([5.25, 1.95, 0])
        greys = VGroup()
        for i in range(12):
            ang = rng.uniform(0, TAU)
            rad = np.sqrt(rng.uniform(0.08, 0.65))
            c = capsule(OTHER_GREY, length=0.38, thickness=0.17, kind=int(rng.integers(1, 4)), opacity=0.42)
            c.rotate(rng.uniform(0, PI)).move_to([cell_c[0] + 1.85 * rad * np.cos(ang), cell_c[1] + 1.45 * rad * np.sin(ang), 0])
            fang = rng.uniform(0, TAU)
            attach_drift(c, (0.30 * np.cos(fang), 0.30 * np.sin(fang)), (cell_c[0], cell_c[1], 1.95, 1.5))
            greys.add(c)
        rim = VGroup()
        for i in range(10):
            ang = i * TAU / 10
            tp = tagged_protein(scale=0.58, lit=True, halo_opacity=0.68)
            tp.move_to([cell_c[0] + 2.15 * np.cos(ang), cell_c[1] + 1.68 * np.sin(ang), 0])
            rim.add(tp)

        # Corner badge grows into full HopLadder at frame left
        lad = HopLadder(
            [dict(level=lv) for lv in LEVEL_NAMES],
            here=3,
            x=-5.65,
            y_bottom=-2.45,
            spacing=1.32,
            text_w=5.0,
            hex_h=0.62,
            level_size=22,
            title_size=24,
        )
        self.add(stag, cell, greys, rim, lamp, badge)
        self.play(ReplacementTransform(badge, lad), run_time=0.45)

        cues = ["fluorescent", "tagging", "scientists", "one"]
        for i, cue in enumerate(cues):
            self.at(cue)
            row = lad.fill(i, RUNG_TITLES[i])
            self.play(FadeIn(row, shift=RIGHT * 0.15), run_time=0.35)
        self.finish()


# ================================================================== S14 END
class S14End(EndCard):
    LINE = "Fluorescent protein tagging lets scientists watch one kind of protein inside living cells."
