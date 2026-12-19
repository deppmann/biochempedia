"""
Microinjection, Nuclear Transfer, and Cell Fusion — STEMhop ladder film.

COLOUR MAP (one colour per concept for the entire film):
- CYAN      (#67E8F9)  : cell outer boundary / membrane (and fixed "before" outline in top-down area views)
- CYTO      (#1E6F78)  : pale teal cytoplasm interior fill
- NUC       (#A78BFA)  : purple nucleus (identity distinguished by simple stripe pattern, never state)
- MOL       (#F59E0B)  : orange added test molecule (dots / spice)
- DYE       (#FACC15)  : yellow injection dye (co-injected marker)
- FAIL      (#EF4444)  : red ONLY for failures / leak / "injection effect?" / "copying stopped" / egg marker "?"
- COPY_GLOW (#FFFFFF)  : white soft glow inside a nucleus meaning active DNA copying (s15, s16)
- GOLD      (#D4A843)  : hop ladder active rung, Hex feet/bonds, level name, question card
- TEXT      (#F0F2F5)  : primary labels and ladder rails/rungs
- GREY                 : scope tags ("schematic"), muted/dimmed states, untouched outline references

ONE WORLD CARRIED THROUGH THE FILM:
A schematic microscope view of living cells in a dish (light CYAN outer membrane, pale TEAL
cytoplasm, PURPLE nucleus). We zoom into a single cell for mechanisms (microinjection, nuclear
transfer, cell fusion), then view two adjacent equal-sized fields from directly above for the
controlled comparison (molecule + liquid vs liquid alone control, before/after area), add the
graduate controls (dye, liquid-alone vs untouched, transfer marker, fusion copying control),
and return to the same top-down College pair beside the completed HopLadder.

PER-SCENE CHANGES (what actually moves and what it is computed from):
- s00_hook: Living dish cells drift and breathe; camera pushes into center cell whose outline
  subtly changes shape (harmonic radius function) while internal contents drift inside it.
- s01_title: Standard TitleCard.
- s02_g7_ingredient: Dish cells drift; schematic inset becomes two soup bowls; computed orange
  spice particles drop and disperse in one bowl, shifting liquid tint; bowls align side by side,
  then zoom back into the cell with orange molecules outside.
- s03_hs_needle: Hex hops G7 -> HS. Orange molecules bounce off the outer CYAN boundary via
  radial clamping; hollow glass needle translates into the cell stopping short of nucleus,
  releases a computed bolus of dots that disperse by bounded random walk; needle withdraws.
- s04_hs_inside: Carried cell with dispersing orange dots; nucleus outline highlights and DNA
  lines pulse; cytoplasm ring highlights around nucleus; orange dots continue bounded random
  walk staying strictly outside nucleus and inside membrane.
- s05_hs_transfer: Donor cell and larger egg cell; hollow pipette extracts egg's own nucleus
  and carries it away (never two nuclei in egg); transfer pipette inserts donor nucleus; egg
  divides 1 -> 2 -> 4 -> 8-cell ball carrying donor-patterned nuclei while second egg dims.
- s06_hs_fusion: Two cells translate into contact, pause until "fusion treatment", then merge
  smoothly into one shared outer boundary and cytoplasm; both nuclei remain separate; orange
  dots from one cell diffuse across the joined interior via bounded random walk.
- s07_hs_uses: Over the drifting microscope dish, three small labeled schematic icons pop in
  on each clause (nerve cell + needle, egg + donor nucleus, fused cell with 2 nuclei) and clear.
- s08_col_compare: Hex hops HS -> College. Dish expands into two equal top-down fields; two
  identical hollow needles enter simultaneously, deliver liquid+orange vs liquid alone, withdraw.
- s09_col_predict: Zoom to one representative cell per group with fixed CYAN before outlines;
  numberless clock hand sweeps; treated cell expands radially (computed smooth scale) beyond
  its before outline while control stays inside; question_card appears with clock removed.
- s10_pause: PredictPause holding the exact s09 two cells, outlines, schematic tag, and question.
- s11_col_answer: Same top-down pair; treated extra-area ring highlights; needle icons appear
  equally beside both group labels; orange dots pulse once then settle while drifting subtly.
- s12_grad_delivery: Hex hops College -> Graduate. Repeated injections with YELLOW dye in both
  groups; dye spreads inside marked cells while neighbor stays clear; failure cell beside it
  shows YELLOW dye and ORANGE dots leaking out through puncture into medium with RED "leak".
- s13_grad_liquid: Liquid-alone cell paired with untouched cell over same clock sweep; expected
  case shows similar area change; then hypothetical failure expands liquid-alone cell with
  RED bracket "injection effect?".
- s14_grad_transfer: Row of 5 transferred eggs; 4 dim undivided with grey "?", 1 divides to ball
  of cells with pulsing donor-patterned nuclei; marker test panel shows check for donor / none
  for egg, then failure panel shows egg marker detected with RED "?".
- s15_grad_fusion: Two DNA-copying cells (white nuclear glow) merge while unfused neighbor keeps
  glowing; first both fused nuclei keep glowing, then failure fades fused glow to red "copying
  stopped" while neighbor continues glowing.
- s16_grad_enabled: Over drifting dish, three small schematic vignettes pop in per clause:
  ruffling cell edge with orange dots, fused cell where glow spreads to second nucleus, donor
  nucleus in egg forming a ball of cells.
- s17_close: Return to College pair (treated with orange+yellow expanded, control with yellow
  inside before outline); corner badge expands to full HopLadder at left and fills all 4 rungs
  on exact word cues while control label and treated extra area pulse.
- s18_end: Standard EndCard with exact endLine from script.json.
"""

from bp_parts import *
from bp_ladder import HopLadder
import numpy as np

# ------------------------------------------------------------------ Film colour map
CYAN = "#67E8F9"      # cell outer boundary / membrane
CYTO = "#1E6F78"      # pale teal cytoplasm interior fill
NUC = "#A78BFA"       # purple nucleus
MOL = "#F59E0B"       # orange added test molecule
DYE = "#FACC15"       # yellow injection dye
FAIL = "#EF4444"      # red ONLY for failure / leak / effect? / stopped / egg marker
COPY_GLOW = "#FFFFFF" # white soft glow inside nucleus = copying DNA

LEVEL_NAMES = ["Grade 7", "High school", "College", "Graduate"]


# ------------------------------------------------------------------ Level badge (shared across scenes)
def level_badge(level_index, show_name=True):
    """Mini HopLadder inside top-left safe box (x -6.3..-3.6, y 1.7..3.5).
    Four rungs, simplest at bottom (0=Grade 7, 1=High school, 2=College, 3=Graduate).
    """
    x = -5.98
    y_bot = 1.98
    spacing = 0.40
    half = 0.22
    top = y_bot + 3 * spacing

    rails = VGroup(*[
        Line([x + s * half, y_bot - 0.14, 0], [x + s * half, top + 0.28, 0],
             color=TEXT, stroke_width=2.6)
        for s in (-1, 1)
    ])
    rungs = VGroup(*[
        Line([x - half, y_bot + i * spacing, 0], [x + half, y_bot + i * spacing, 0],
             color=TEXT, stroke_width=3.2)
        for i in range(4)
    ])
    for m in (*rails, *rungs):
        m.set_cap_style(CapStyleType.ROUND)

    gold = Line([x - half * 0.85, y_bot + level_index * spacing, 0],
                [x + half * 0.85, y_bot + level_index * spacing, 0],
                color=GOLD, stroke_width=4.0)
    gold.layout_ok = True

    hx = hex_mascot(0.42)
    hx.move_to([x, y_bot + level_index * spacing + hx.height / 2 + 0.02, 0])
    hx.layout_ok = True

    name_y = y_bot + 1.5 * spacing + 0.05
    name = T(LEVEL_NAMES[level_index], size=32, color=GOLD, weight=BOLD)
    name.move_to([x + half + 0.22, name_y, 0], aligned_edge=LEFT)
    if not show_name:
        name.set_opacity(0)

    g = VGroup(rails, rungs, gold, hx, name)
    g.rails = rails
    g.rungs = rungs
    g.gold = gold
    g.hex = hx
    g.level_name = name
    g.x_c = x
    g.y_bot = y_bot
    g.spacing = spacing
    g.half = half
    g.level_index = level_index
    g.set_z_index(20)
    return g


def hop_badge(scene, badge, new_index, run_time=0.6):
    """Animate Hex hopping from badge.level_index to new_index, gold moving up, label swapping."""
    old_idx = badge.level_index
    badge.level_index = new_index
    y_new = badge.y_bot + new_index * badge.spacing
    hex_target = np.array([badge.x_c, y_new + badge.hex.height / 2 + 0.02, 0])
    gold_target = np.array([badge.x_c, y_new, 0])
    new_name = T(LEVEL_NAMES[new_index], size=32, color=GOLD, weight=BOLD)
    new_name.move_to(badge.level_name.get_left(), aligned_edge=LEFT)
    new_name.set_z_index(20)

    scene.play(
        badge.hex.animate(path_arc=-1.0).move_to(hex_target),
        badge.gold.animate.move_to(gold_target),
        swap(badge.level_name, new_name, run_time=run_time),
        run_time=run_time,
        rate_func=smooth,
    )
    badge.level_name = new_name
    badge.add(new_name)
    # Single subtle scale bump to emphasize arrival
    scene.play(
        badge.hex.animate.scale(1.25),
        rate_func=there_and_back,
        run_time=0.22,
    )


# ------------------------------------------------------------------ Shared geometric builders
def organic_points(center, rx=1.4, ry=1.1, n=48, seed=0, phase=0.0, amp=0.055):
    rng = np.random.default_rng(seed)
    p1 = rng.uniform(0, TAU)
    p2 = rng.uniform(0, TAU)
    c = np.array([center[0], center[1], 0.0])
    pts = []
    for i in range(n):
        th = TAU * i / n
        w = 1.0 + amp * np.sin(2 * th + p1 + phase) + (amp * 0.6) * np.cos(3 * th + p2 - 0.8 * phase)
        pts.append(c + np.array([rx * w * np.cos(th), ry * w * np.sin(th), 0.0]))
    return pts


def make_nucleus(center, radius=0.40, stripes=None, stripe_color=TEXT, glow=False, fill_opacity=0.82):
    """PURPLE nucleus with optional simple stripe pattern (identity, never state) and optional white glow."""
    c = np.array([center[0], center[1], 0.0])
    g = VGroup()
    if glow:
        glow_ring = Circle(radius=radius * 0.78, stroke_width=0, fill_color=COPY_GLOW, fill_opacity=0.45).move_to(c)
        g.glow_ring = glow_ring
    body = Circle(radius=radius, stroke_color=NUC, stroke_width=2.8,
                  fill_color=NUC, fill_opacity=fill_opacity).move_to(c)
    g.add(body)
    g.body = body
    if glow:
        g.add(g.glow_ring)
    if stripes:
        st = VGroup()
        r = radius * 0.72
        if stripes == "diag":
            for off in (-0.34, 0.0, 0.34):
                dx = off * radius
                dy = np.sqrt(max(0.01, r * r - dx * dx))
                p1 = c + np.array([dx - dy * 0.6, -dy * 0.75, 0])
                p2 = c + np.array([dx + dy * 0.6, dy * 0.75, 0])
                # Clip inside circle
                for q in (p1, p2):
                    pass
                st.add(Line(c + np.array([-0.42 * radius, off * radius - 0.25 * radius, 0]),
                            c + np.array([0.42 * radius, off * radius + 0.25 * radius, 0]),
                            stroke_color=stripe_color, stroke_width=2.2).set_opacity(0.65))
        elif stripes == "horiz":
            for off in (-0.32, 0.0, 0.32):
                half = np.sqrt(max(0.01, (radius * 0.80) ** 2 - (off * radius) ** 2))
                st.add(Line(c + np.array([-half * 0.85, off * radius, 0]),
                            c + np.array([half * 0.85, off * radius, 0]),
                            stroke_color=stripe_color, stroke_width=2.2).set_opacity(0.65))
        elif stripes == "vert":
            for off in (-0.32, 0.0, 0.32):
                half = np.sqrt(max(0.01, (radius * 0.80) ** 2 - (off * radius) ** 2))
                st.add(Line(c + np.array([off * radius, -half * 0.85, 0]),
                            c + np.array([off * radius, half * 0.85, 0]),
                            stroke_color=stripe_color, stroke_width=2.2).set_opacity(0.65))
        elif stripes == "cross":
            for d in (0, 1):
                for off in (-0.22, 0.22):
                    half = radius * 0.56
                    if d == 0:
                        st.add(Line(c + [-half, off * radius, 0], c + [half, off * radius, 0],
                                    stroke_color=stripe_color, stroke_width=2.0).set_opacity(0.6))
                    else:
                        st.add(Line(c + [off * radius, -half, 0], c + [off * radius, half, 0],
                                    stroke_color=stripe_color, stroke_width=2.0).set_opacity(0.6))
        g.add(st)
        g.stripes = st
    else:
        g.stripes = VGroup()
    g.radius = radius
    return g


def make_cell(center=(0, 0), rx=1.45, ry=1.18, nuc_r=0.40, nuc_offset=(0, 0),
              stripes=None, seed=1, n_contents=12, wobble=0.055, glow=False,
              cyto_opacity=0.38, stroke_width=3.2):
    """Schematic living cell: CYAN organic membrane, pale TEAL cytoplasm, PURPLE nucleus, subtle contents."""
    c = np.array([center[0], center[1], 0.0])
    pts = organic_points(c, rx, ry, seed=seed, amp=wobble)
    membrane = Polygon(*pts, color=CYAN, stroke_width=stroke_width,
                       fill_color=CYTO, fill_opacity=cyto_opacity).round_corners(0.08)
    membrane.make_smooth()

    rng = np.random.default_rng(seed + 100)
    nc = c + np.array([nuc_offset[0], nuc_offset[1], 0.0])
    contents = VGroup()
    for _ in range(n_contents):
        ang = rng.uniform(0, TAU)
        dist = rng.uniform(0.45, 0.82)
        px = c[0] + rx * dist * np.cos(ang)
        py = c[1] + ry * dist * np.sin(ang)
        if np.hypot(px - nc[0], py - nc[1]) < nuc_r + 0.16:
            px = nc[0] + (px - nc[0]) * 1.65
            py = nc[1] + (py - nc[1]) * 1.65
            if ((px - c[0]) / (rx * 0.86)) ** 2 + ((py - c[1]) / (ry * 0.86)) ** 2 > 1.0:
                continue
        dot = Dot([px, py, 0], radius=rng.uniform(0.032, 0.055),
                  color=TEAL, fill_opacity=rng.uniform(0.45, 0.72))
        dot._vel = rng.uniform(-0.18, 0.18, size=2)
        contents.add(dot)

    nuc = make_nucleus(nc, radius=nuc_r, stripes=stripes, glow=glow)
    g = VGroup(membrane, contents, nuc)
    g.membrane = membrane
    g.contents = contents
    g.nucleus = nuc
    g.center_pt = c
    g.rx = rx
    g.ry = ry
    g.nuc_r = nuc_r
    g.seed = seed
    return g


def attach_content_drift(cell, speed=1.0):
    """Attach gentle bounded drift to a cell's internal contents (strictly inside membrane, outside nucleus)."""
    c = cell.center_pt
    rx, ry = cell.rx * 0.82, cell.ry * 0.82
    nuc_r = cell.nuc_r + 0.12

    def update_contents(mob, dt):
        nc = cell.nucleus.get_center()
        cc = cell.membrane.get_center()
        for d in mob:
            p = d.get_center()[:2] + d._vel * dt * speed
            # Keep inside ellipse
            ex = (p[0] - cc[0]) / rx
            ey = (p[1] - cc[1]) / ry
            r2 = ex * ex + ey * ey
            if r2 > 1.0:
                n = np.array([ex / rx, ey / ry])
                n = n / (np.linalg.norm(n) + 1e-8)
                d._vel = d._vel - 2 * np.dot(d._vel, n) * n
                p = cc[:2] + np.array([ex * rx, ey * ry]) / (np.sqrt(r2) + 0.02)
            # Keep outside nucleus
            dv = p - nc[:2]
            dist = np.linalg.norm(dv)
            if dist < nuc_r:
                u = dv / (dist + 1e-6)
                p = nc[:2] + u * (nuc_r + 0.02)
                d._vel = d._vel - 2 * np.dot(d._vel, u) * u
            d.move_to([p[0], p[1], 0])

    cell.contents.add_updater(update_contents)


def attach_membrane_breath(cell, amp=0.035, speed=1.1):
    """Subtle living shape change computed from harmonic boundary function, anchored at fixed center."""
    phase = ValueTracker(0.0)
    cell._breath_phase = phase
    base_center = cell.membrane.get_center().copy()

    def update_mem(mob, dt):
        phase.increment_value(dt * speed)
        pts = organic_points(base_center, cell.rx, cell.ry, seed=cell.seed,
                             phase=phase.get_value(), amp=0.05 + amp * np.sin(phase.get_value()))
        mob.become(
            Polygon(*pts, color=mob.get_stroke_color(), stroke_width=mob.get_stroke_width(),
                    fill_color=mob.get_fill_color(), fill_opacity=mob.get_fill_opacity())
            .round_corners(0.08).make_smooth()
        )
        mob.set_z_index(0)

    cell.membrane.add_updater(update_mem)


def make_hollow_needle(tip=(0, 0), angle=0.18, length=4.2, tip_h=0.11, back_h=0.58,
                       n_dots=0, dot_color=MOL, dye=False, seed=7):
    """Hollow glass taper needle (two distinct walls, open tip, translucent lumen).
    Tip is at `tip`; barrel extends in direction `angle` (0 = pointing left, extending right).
    """
    t = np.array([tip[0], tip[1], 0.0])
    d = np.array([np.cos(angle), np.sin(angle), 0.0])
    n = np.array([-np.sin(angle), np.cos(angle), 0.0])

    t_top = t + n * (tip_h / 2)
    t_bot = t - n * (tip_h / 2)
    b_top = t + d * length + n * (back_h / 2)
    b_bot = t + d * length - n * (back_h / 2)

    lumen_col = DYE if dye else "#9CC7D4"
    lumen_op = 0.30 if dye else 0.14
    lumen = Polygon(t_top, b_top, b_bot, t_bot, stroke_width=0,
                    fill_color=lumen_col, fill_opacity=lumen_op)
    top_wall = Line(t_top, b_top, color=TEXT, stroke_width=2.8)
    bot_wall = Line(t_bot, b_bot, color=TEXT, stroke_width=2.8)
    for w in (top_wall, bot_wall):
        w.set_cap_style(CapStyleType.ROUND)

    dots = VGroup()
    if n_dots > 0:
        rng = np.random.default_rng(seed)
        for _ in range(n_dots):
            frac = rng.uniform(0.06, 0.72)
            local_h = tip_h + frac * (back_h - tip_h)
            off = rng.uniform(-0.34, 0.34) * local_h
            pos = t + d * (frac * length) + n * off
            dots.add(Dot(pos, radius=0.052, color=dot_color))

    g = VGroup(lumen, dots, top_wall, bot_wall)
    g.lumen = lumen
    g.dots = dots
    g.tip_pt = t
    g.dir_vec = d
    return g


def make_soup_bowl(center, radius=1.05, soup_color="#3E6E74"):
    """Overhead schematic soup bowl (no hands or utensils)."""
    c = np.array([center[0], center[1], 0.0])
    rim = Circle(radius=radius, color=TEXT, stroke_width=5.0,
                 fill_color="#2A333D", fill_opacity=0.85).move_to(c)
    inner_rim = Circle(radius=radius * 0.90, color=GREY, stroke_width=1.8).move_to(c)
    liquid = Circle(radius=radius * 0.86, stroke_width=0,
                    fill_color=soup_color, fill_opacity=0.72).move_to(c)
    g = VGroup(rim, liquid, inner_rim)
    g.liquid = liquid
    g.radius = radius
    return g


def make_clock(center, radius=0.46):
    """Simple clock without numbers."""
    c = np.array([center[0], center[1], 0.0])
    face = Circle(radius=radius, color=TEXT, stroke_width=3.0,
                  fill_color=BG, fill_opacity=0.9).move_to(c)
    ticks = VGroup(*[
        Line(c + (radius * 0.76) * np.array([np.cos(a), np.sin(a), 0]),
             c + (radius * 0.92) * np.array([np.cos(a), np.sin(a), 0]),
             color=GREY, stroke_width=2.4)
        for a in (0, PI / 2, PI, 3 * PI / 2)
    ])
    hand_angle = ValueTracker(PI / 2)
    hand = always_redraw(lambda: Line(
        c,
        c + (radius * 0.65) * np.array([np.cos(hand_angle.get_value()), np.sin(hand_angle.get_value()), 0]),
        color=GOLD, stroke_width=3.8,
    ).set_cap_style(CapStyleType.ROUND))
    pivot = Dot(c, radius=0.045, color=TEXT)
    g = VGroup(face, ticks, hand, pivot)
    g.hand_angle = hand_angle
    return g


def make_dish_neighbors(center=(0, 0), exclude_r=1.85, seed=42, avoid_bottom_right=True):
    """Surrounding living cells in the microscope dish (schematic)."""
    offsets = [
        (-4.8, -1.6, 1.02, 0.82, 11),
        (-3.6, 0.55, 0.95, 0.78, 12),
        (3.8, 1.15, 1.02, 0.82, 13),
        (-1.4, -2.55, 0.96, 0.72, 15),
        (1.8, -2.65, 0.90, 0.70, 16),
        (0.5, 2.65, 0.92, 0.70, 17),
    ]
    if not avoid_bottom_right:
        offsets.append((4.5, -1.45, 1.08, 0.84, 14))
    cells = VGroup()
    for ox, oy, rx, ry, sd in offsets:
        pos = (center[0] + ox, center[1] + oy)
        c = make_cell(pos, rx=rx, ry=ry, nuc_r=0.28, seed=sd, n_contents=5,
                      cyto_opacity=0.22, stroke_width=2.2)
        c.set_opacity(0.62)
        cells.add(c)
    return cells


def make_random_mol_dots(center, n, r_inner=0.52, r_outer=1.05, color=MOL, dot_r=0.055, seed=10):
    rng = np.random.default_rng(seed)
    c = np.array([center[0], center[1], 0.0])
    dots = VGroup()
    for _ in range(n):
        th = rng.uniform(0, TAU)
        rr = rng.uniform(r_inner, r_outer)
        d = Dot(c + np.array([rr * np.cos(th), rr * np.sin(th), 0]), radius=dot_r, color=color)
        d._vel = rng.uniform(-0.22, 0.22, size=2)
        dots.add(d)
    return dots


def attach_mol_drift(dots, center_fn, rx_fn, ry_fn, nuc_r_fn=None, nuc_center_fn=None, speed=1.0):
    """Bounded random-walk drift for molecule dots inside an ellipse (and outside nucleus if given)."""
    rng = np.random.default_rng(99)

    def upd(mob, dt):
        cc = np.array(center_fn()[:2], dtype=float)
        rx, ry = rx_fn(), ry_fn()
        nc = np.array(nuc_center_fn()[:2], dtype=float) if nuc_center_fn else None
        nr = nuc_r_fn() if nuc_r_fn else 0.0
        for d in mob:
            jitter = rng.normal(0, 0.12, size=2) * dt
            d._vel = 0.96 * d._vel + jitter
            p = d.get_center()[:2] + d._vel * dt * speed
            ex = (p[0] - cc[0]) / max(rx, 0.05)
            ey = (p[1] - cc[1]) / max(ry, 0.05)
            r2 = ex * ex + ey * ey
            if r2 > 1.0:
                p = cc + np.array([ex * rx, ey * ry]) / (np.sqrt(r2) + 0.03)
                d._vel = -d._vel * 0.7
            if nc is not None and nr > 0:
                dv = p - nc
                dist = np.linalg.norm(dv)
                if dist < nr:
                    u = dv / (dist + 1e-6)
                    p = nc + u * (nr + 0.03)
                    d._vel = d._vel - 2 * np.dot(d._vel, u) * u
            d.move_to([p[0], p[1], 0])

    dots.add_updater(upd)


def make_topdown_cell(center, base_r=1.18, scale_val=1.0, has_mol=False, has_dye=False,
                      nuc_r=0.33, seed=21, show_before=True, label_before=False):
    """Top-down schematic cell for College/Graduate comparison scenes."""
    c = np.array([center[0], center[1], 0.0])
    scale_tr = ValueTracker(scale_val)

    before_outline = Circle(radius=base_r, color=CYAN, stroke_width=2.2).move_to(c)
    before_outline.set_stroke(opacity=0.65 if show_before else 0.0)

    def build_live():
        r = base_r * scale_tr.get_value()
        fill_col = DYE if has_dye else CYTO
        fill_op = 0.28 if has_dye else 0.34
        return Circle(radius=r, color=CYAN, stroke_width=3.2,
                      fill_color=fill_col, fill_opacity=fill_op).move_to(c)

    live_cell = always_redraw(build_live)
    nuc = make_nucleus(c, radius=nuc_r)
    dots = make_random_mol_dots(c, 12 if has_mol else 0, r_inner=nuc_r + 0.14,
                                r_outer=base_r * 0.76, color=MOL, dot_r=0.052, seed=seed)
    g = VGroup(before_outline, live_cell, nuc, dots)
    g.before_outline = before_outline
    g.live_cell = live_cell
    g.nucleus = nuc
    g.mol_dots = dots
    g.scale_tr = scale_tr
    g.base_r = base_r
    g.center_pt = c
    if has_mol:
        attach_mol_drift(
            dots,
            center_fn=lambda: c,
            rx_fn=lambda: base_r * scale_tr.get_value() * 0.84,
            ry_fn=lambda: base_r * scale_tr.get_value() * 0.84,
            nuc_r_fn=lambda: nuc_r + 0.10,
            nuc_center_fn=lambda: c,
        )
    return g


def make_small_needle_icon(pos, angle=0.35, color=TEXT):
    """Tiny hollow needle glyph to sit beside a group label."""
    p = np.array([pos[0], pos[1], 0.0])
    d = np.array([np.cos(angle), np.sin(angle), 0.0])
    n = np.array([-np.sin(angle), np.cos(angle), 0.0])
    l1 = Line(p + n * 0.025, p + d * 0.42 + n * 0.09, color=color, stroke_width=2.2)
    l2 = Line(p - n * 0.025, p + d * 0.42 - n * 0.09, color=color, stroke_width=2.2)
    return VGroup(l1, l2)


# ================================================================== SCENES

class S00Hook(SpokenScene):
    """Hook: microscope dish of living cells, push into center cell, '?' on the question. No level badge."""

    def construct(self):
        tag = scope_tag("schematic")
        neighbors = make_dish_neighbors((0, 0), seed=3, avoid_bottom_right=True)
        center_cell = make_cell((0, -0.1), rx=1.60, ry=1.28, nuc_r=0.44, nuc_offset=(-0.38, -0.05), seed=1, n_contents=16)
        attach_content_drift(center_cell, speed=1.4)
        for nc in neighbors:
            attach_content_drift(nc, speed=0.9)

        self.add(neighbors, center_cell, tag)

        # Gentle push-in as narrator begins "Cells in a dish change as we watch."
        self.at("cells in a dish", lead=0.1)
        self.play(
            neighbors.animate.scale(1.18).set_opacity(0.32),
            center_cell.animate.scale(1.32),
            run_time=2.2,
            rate_func=smooth,
        )
        # Update center cell's stored radii after scale
        center_cell.rx *= 1.32
        center_cell.ry *= 1.32
        center_cell.nuc_r *= 1.32
        attach_membrane_breath(center_cell, amp=0.055, speed=1.7)

        # On "how can scientists", show a pulsing '?' cleanly inside right side of cell cytoplasm
        self.at("how can scientists", lead=0.15)
        qmark = T("?", size=72, color=GOLD, weight=BOLD).move_to([0.78, 0.05, 0])
        self.play(FadeIn(qmark, scale=0.7), run_time=0.55)
        self.play(qmark.animate.scale(1.14), rate_func=there_and_back, run_time=0.9)

        self.at("make those changes", lead=0.15)
        self.play(qmark.animate.set_color(GOLD).scale(1.06), rate_func=there_and_back, run_time=0.8)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Methods Library"
    TITLE = "Microinjection, Nuclear Transfer, and Cell Fusion"


class S02G7Ingredient(SpokenScene):
    """Grade 7: dish + soup bowl analogy showing ORANGE spice added to one bowl only, then compare."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        # Keep subtle background cells strictly on far edges clear of labels
        bg_cells = VGroup(
            make_cell((-5.1, -2.1), rx=0.88, ry=0.70, nuc_r=0.22, seed=15, n_contents=3, cyto_opacity=0.18, stroke_width=2.0),
            make_cell((-0.2, 2.75), rx=0.84, ry=0.62, nuc_r=0.20, seed=17, n_contents=3, cyto_opacity=0.18, stroke_width=2.0),
        ).set_opacity(0.35)
        for nc in bg_cells:
            attach_content_drift(nc, speed=0.8)
        cell = make_cell((-2.15, -0.25), rx=1.95, ry=1.55, nuc_r=0.52, seed=1, n_contents=16)
        attach_content_drift(cell, speed=1.3)
        attach_membrane_breath(cell, amp=0.035, speed=1.2)
        self.add(bg_cells, cell, badge, tag)

        # Brief pulse on method names
        self.at("micro", lead=0.1)
        self.play(cell.membrane.animate.set_stroke(width=4.8), rate_func=there_and_back, run_time=0.6)
        self.at("nuclear transfer", lead=0.1)
        self.play(cell.nucleus.body.animate.set_stroke(width=4.6), rate_func=there_and_back, run_time=0.55)
        self.at("cell fusion", lead=0.1)
        self.play(cell.animate.shift(RIGHT * 0.14), rate_func=there_and_back, run_time=0.5)

        # "Think of two bowls of soup"
        self.at("two bowls of soup", lead=0.2)
        bowl_a = make_soup_bowl((1.95, 1.05), radius=1.06)
        bowl_b = make_soup_bowl((1.95, -1.55), radius=1.06)
        la = T("bowl A", size=28, color=TEXT).next_to(bowl_a, RIGHT, buff=0.30)
        lb = T("bowl B", size=28, color=TEXT).next_to(bowl_b, RIGHT, buff=0.30)
        bowls_grp = VGroup(bowl_a, bowl_b, la, lb)
        self.play(FadeIn(bowls_grp, shift=LEFT * 0.3), run_time=0.7)

        # "Change one bowl's ingredients" — orange spice drops in bowl A and disperses
        self.at("change one bowl's", lead=0.15)
        rng = np.random.default_rng(12)
        spice = VGroup(*[
            Dot([1.95 + rng.uniform(-0.22, 0.22), 2.10 + rng.uniform(0.05, 0.25), 0],
                radius=0.056, color=MOL)
            for _ in range(18)
        ])
        targets = [
            np.array([1.95 + rng.uniform(-0.68, 0.68), 1.05 + rng.uniform(-0.68, 0.68), 0])
            for _ in range(18)
        ]
        self.add(spice)
        self.play(
            *[d.animate.move_to(t) for d, t in zip(spice, targets)],
            bowl_a.liquid.animate.set_fill("#7A6842", opacity=0.80),
            run_time=1.45,
            rate_func=smooth,
        )

        # "compare the bowls" — align side by side clearly
        self.at("compare the bowls", lead=0.15)
        bowl_a_and_spice = VGroup(bowl_a, spice)
        self.play(
            FadeOut(cell), FadeOut(la), FadeOut(lb),
            bowl_a_and_spice.animate.move_to((-1.85, -0.1, 0)),
            bowl_b.animate.move_to((1.85, -0.1, 0)),
            run_time=0.85,
        )
        lab_chg = T("ingredient added", size=28, color=MOL).next_to(bowl_a, DOWN, buff=0.32)
        lab_unc = T("unchanged", size=28, color=TEXT).next_to(bowl_b, DOWN, buff=0.32)
        self.play(FadeIn(lab_chg), FadeIn(lab_unc), run_time=0.4)

        # Return to the cell with orange test material just outside it
        self.at("effect", lead=0.05)
        new_cell = make_cell((-0.25, -0.15), rx=2.05, ry=1.62, nuc_r=0.54, seed=1, n_contents=16)
        attach_content_drift(new_cell, speed=1.3)
        outside_mol = make_random_mol_dots((2.85, 0.1), 11, r_inner=0.12, r_outer=0.72, color=MOL, seed=22)
        self.play(
            FadeOut(bowl_a_and_spice), FadeOut(bowl_b), FadeOut(lab_chg), FadeOut(lab_unc),
            FadeIn(new_cell, scale=0.90),
            FadeIn(outside_mol),
            run_time=0.95,
        )
        self.finish()


class S03HsNeedle(SpokenScene):
    """High school: Hex hops G7 -> HS. Hollow glass needle penetrates membrane and injects ORANGE bolus."""

    def construct(self):
        badge = level_badge(0)
        tag = scope_tag("schematic")
        cell = make_cell((-0.65, -0.20), rx=2.05, ry=1.62, nuc_r=0.54, nuc_offset=(-0.45, 0.0), seed=1, n_contents=14)
        attach_content_drift(cell, speed=1.0)

        # Orange dots drifting just outside the right boundary
        rng = np.random.default_rng(31)
        out_dots = VGroup()
        for _ in range(11):
            ang = rng.uniform(-0.75, 0.75)
            r = rng.uniform(1.18, 1.42)
            px = cell.center_pt[0] + cell.rx * r * np.cos(ang)
            py = cell.center_pt[1] + cell.ry * r * np.sin(ang)
            d = Dot([px, py, 0], radius=0.06, color=MOL)
            d._vx = rng.uniform(-0.45, -0.15)
            d._vy = rng.uniform(-0.22, 0.22)
            out_dots.add(d)

        def bounce_outside(mob, dt):
            cc = cell.center_pt
            for d in mob:
                p = d.get_center()[:2] + np.array([d._vx, d._vy]) * dt
                ex = (p[0] - cc[0]) / (cell.rx * 1.07)
                ey = (p[1] - cc[1]) / (cell.ry * 1.07)
                if ex * ex + ey * ey < 1.0:
                    # Bounce off outer boundary
                    d._vx = abs(d._vx)
                    p = cc[:2] + np.array([ex * cell.rx * 1.12, ey * cell.ry * 1.12])
                if p[0] > 3.6:
                    d._vx = -abs(d._vx)
                if abs(p[1] + 0.2) > 1.7:
                    d._vy = -d._vy
                d.move_to([p[0], p[1], 0])

        out_dots.add_updater(bounce_outside)
        self.add(cell, out_dots, badge, tag)

        # Hop cue from TASK.md: on "cells have an"
        self.at("cells have an", lead=0.1)
        hop_badge(self, badge, 1, run_time=0.6)

        self.at("outer boundary", lead=0.15)
        b_lab = T("outer boundary", size=28, color=CYAN).move_to([-0.65, 1.92, 0])
        self.play(
            cell.membrane.animate.set_stroke(width=5.2),
            FadeIn(b_lab),
            run_time=0.6,
        )
        self.play(cell.membrane.animate.set_stroke(width=3.2), run_time=0.45)

        # Hollow glass needle approaches from right
        self.at("fine glass needle", lead=0.2)
        needle = make_hollow_needle(tip=(3.15, 0.22), angle=0.18, length=3.8, n_dots=12, dot_color=MOL, seed=33)
        n_lab = T("hollow glass needle", size=28, color=TEXT).move_to([3.55, 1.45, 0])
        self.play(FadeOut(b_lab), FadeIn(needle, shift=LEFT * 0.5), FadeIn(n_lab), run_time=0.8)

        # Advance tip cleanly through CYAN boundary, stopping short of PURPLE nucleus
        self.at("deliver", lead=0.15)
        entry_shift = LEFT * 2.38 + DOWN * 0.43
        self.play(needle.animate.shift(entry_shift), run_time=1.3, rate_func=smooth)

        # "directly inside" — bolus exits open tip into TEAL cytoplasm
        self.at("directly inside", lead=0.1)
        tip_now = needle.tip_pt + entry_shift
        bolus = make_random_mol_dots(tip_now + LEFT * 0.15, 12, r_inner=0.05, r_outer=0.28, color=MOL, dot_r=0.058, seed=34)
        self.play(FadeOut(needle.dots), FadeIn(bolus, scale=0.4), run_time=0.55)
        attach_mol_drift(
            bolus,
            center_fn=lambda: cell.center_pt,
            rx_fn=lambda: cell.rx * 0.84,
            ry_fn=lambda: cell.ry * 0.84,
            nuc_r_fn=lambda: cell.nuc_r + 0.14,
            nuc_center_fn=lambda: cell.nucleus.get_center(),
            speed=1.6,
        )
        # Withdraw needle cleanly inside frame; boundary remains intact
        self.play(
            needle.animate.shift(RIGHT * 1.95 + UP * 0.35),
            FadeOut(n_lab),
            run_time=1.0,
            rate_func=smooth,
        )
        self.finish()


class S04HsInside(SpokenScene):
    """High school: carried cell; highlight nucleus & DNA lines, then cytoplasm; '?' beside dispersing dots."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        cell = make_cell((0.05, -0.20), rx=2.18, ry=1.72, nuc_r=0.60, nuc_offset=(-0.50, 0.0), seed=1, n_contents=14)
        attach_content_drift(cell, speed=1.2)
        attach_membrane_breath(cell, amp=0.03, speed=1.1)
        mol_dots = make_random_mol_dots((1.15, -0.15), 14, r_inner=0.08, r_outer=0.62, color=MOL, dot_r=0.06, seed=34)
        attach_mol_drift(
            mol_dots,
            center_fn=lambda: cell.center_pt,
            rx_fn=lambda: cell.rx * 0.84,
            ry_fn=lambda: cell.ry * 0.84,
            nuc_r_fn=lambda: cell.nuc_r + 0.16,
            nuc_center_fn=lambda: cell.nucleus.get_center(),
            speed=1.6,
        )
        self.add(cell, mol_dots, badge, tag)

        # Highlight PURPLE nucleus just before "the nucleus"
        self.at("the nucleus", lead=0.25)
        nuc_ring = Circle(radius=0.68, color=NUC, stroke_width=4.5).move_to(cell.nucleus.get_center())
        nuc_lab = T("nucleus", size=30, color=NUC, weight=BOLD).move_to([-3.65, 1.05, 0])
        nuc_arr = Arrow(nuc_lab.get_right() + RIGHT * 0.08, nuc_ring.get_left() + LEFT * 0.08 + UP * 0.25,
                        color=NUC, stroke_width=3.0, buff=0.05, max_tip_length_to_length_ratio=0.16)
        self.play(Create(nuc_ring), FadeIn(nuc_lab), GrowArrow(nuc_arr), run_time=0.7)

        # Simple purple lines inside nucleus for DNA (no helix, no molecular structure)
        self.at("dna", lead=0.15)
        nc = cell.nucleus.get_center()
        dna_lines = VGroup(*[
            Line(nc + np.array([-0.28, dy, 0]), nc + np.array([0.28, dy, 0]),
                 color=TEXT, stroke_width=3.0)
            for dy in (-0.18, 0.0, 0.18)
        ])
        dna_lab = T("DNA", size=30, color=TEXT, weight=BOLD).move_to([-3.65, -0.55, 0])
        dna_arr = Arrow(dna_lab.get_right() + RIGHT * 0.08, nc + LEFT * 0.36,
                        color=TEXT, stroke_width=2.8, buff=0.05, max_tip_length_to_length_ratio=0.16)
        self.play(Create(dna_lines), FadeIn(dna_lab), GrowArrow(dna_arr), run_time=0.65)

        # Highlight cytoplasm region (outside nucleus, inside cell boundary)
        self.at("cytoplasm", lead=0.2)
        cyto_lab = T("cytoplasm", size=30, color=CYAN, weight=BOLD).move_to([3.75, 1.15, 0])
        cyto_arr = Arrow(cyto_lab.get_left() + LEFT * 0.08, np.array([1.55, 0.55, 0]),
                         color=CYAN, stroke_width=3.0, buff=0.05, max_tip_length_to_length_ratio=0.16)
        self.play(
            FadeOut(nuc_ring), FadeOut(nuc_lab), FadeOut(nuc_arr),
            FadeOut(dna_lab), FadeOut(dna_arr),
            cell.membrane.animate.set_fill(CYTO, opacity=0.58),
            FadeIn(cyto_lab), GrowArrow(cyto_arr),
            run_time=0.8,
        )

        self.at("around the nucleus", lead=0.1)
        self.play(cell.membrane.animate.set_fill(CYTO, opacity=0.40), run_time=0.7)

        # Small '?' beside dispersing orange molecules on "to test what"
        self.at("to test what", lead=0.15)
        q = T("?", size=60, color=GOLD, weight=BOLD).move_to([3.15, -0.35, 0])
        self.play(FadeIn(q, scale=0.75), run_time=0.55)
        self.finish()


class S05HsTransfer(SpokenScene):
    """High school: nuclear transfer (egg nucleus removed first, THEN donor nucleus transferred; never 2 in egg)."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        # Donor cell (left, horizontal stripes) and larger egg cell (center, vertical stripes)
        donor = make_cell((-3.85, -0.35), rx=0.85, ry=0.72, nuc_r=0.33, stripes="horiz", seed=41, n_contents=4)
        egg = make_cell((-0.65, -0.35), rx=1.42, ry=1.22, nuc_r=0.36, stripes="vert", seed=42, n_contents=10)
        # Explicit layer order so nuclei always sit brightly ABOVE translucent cytoplasm fills
        for cell in (donor, egg):
            cell.membrane.set_z_index(0)
            cell.contents.set_z_index(1)
            cell.nucleus.set_z_index(5)
        attach_content_drift(donor, speed=0.8)
        attach_content_drift(egg, speed=0.9)

        d_lab = T("donor cell", size=28, color=TEXT).next_to(donor, DOWN, buff=0.28)
        e_lab = T("egg cell", size=28, color=TEXT).next_to(egg, DOWN, buff=0.28)
        self.add(donor, egg, d_lab, e_lab, badge, tag)

        # Remove egg's own nucleus first (pipette wide enough to enclose nucleus diameter 0.72)
        self.at("replaces", lead=0.1)
        pip_rm = make_hollow_needle(tip=(-0.65, 1.15), angle=PI / 2, length=1.9, tip_h=0.84, back_h=1.02)
        pip_rm.lumen.set_z_index(3)
        pip_rm[2].set_z_index(7)
        pip_rm[3].set_z_index(7)
        self.play(FadeIn(pip_rm, shift=DOWN * 0.35), run_time=0.45)
        self.play(pip_rm.animate.shift(DOWN * 1.88), run_time=0.65)
        egg_nuc = egg.nucleus
        egg_nuc.set_z_index(5)
        egg.contents.clear_updaters()
        egg.remove(egg_nuc)
        self.add(egg_nuc)
        rm_lab = T("removed or destroyed", size=24, color=GREY).move_to([1.65, 2.05, 0])
        self.play(
            pip_rm.animate.shift(UP * 1.95),
            egg_nuc.animate.shift(UP * 1.95),
            FadeIn(rm_lab),
            run_time=0.95,
        )
        self.play(FadeOut(pip_rm), FadeOut(egg_nuc), FadeOut(rm_lab), run_time=0.45)
        self.remove(egg_nuc)

        # Transfer donor nucleus into empty egg (pipette wide enough to enclose nucleus diameter 0.66)
        self.at("donor cell", lead=0.2)
        self.play(d_lab.animate.set_color(GOLD), rate_func=there_and_back, run_time=0.55)
        pip_tr = make_hollow_needle(tip=(-3.42, -0.35), angle=PI, length=1.85, tip_h=0.80, back_h=0.96)
        pip_tr.lumen.set_z_index(3)
        pip_tr[2].set_z_index(7)
        pip_tr[3].set_z_index(7)
        donor_nuc = donor.nucleus
        donor_nuc.set_z_index(5)
        donor.contents.clear_updaters()
        donor.remove(donor_nuc)
        self.add(donor_nuc)
        self.play(FadeIn(pip_tr, shift=RIGHT * 0.3), run_time=0.4)
        self.play(
            pip_tr.animate.shift(RIGHT * 3.20),
            donor_nuc.animate.move_to(np.array([-0.65, -0.35, 0])),
            run_time=1.25,
            rate_func=smooth,
        )
        self.play(FadeOut(pip_tr, shift=LEFT * 0.4), run_time=0.35)

        # Progression: 1 -> 2 -> 4 -> ball of cells (donor-patterned nuclei) + failed dimmed egg beside it
        self.at("watch how far", lead=0.2)
        egg_and_nuc = VGroup(egg, donor_nuc)
        self.play(
            FadeOut(donor), FadeOut(d_lab), FadeOut(e_lab),
            egg_and_nuc.animate.move_to([-2.4, -0.1, 0]).scale(0.75),
            run_time=0.65,
        )
        dev_lab = T("early development (schematic)", size=26, color=CYAN).move_to([-1.2, 1.85, 0])
        # Second egg stays undivided and dims
        fail_egg = make_cell((2.95, -0.1), rx=1.05, ry=0.90, nuc_r=0.26, stripes="horiz", seed=43, n_contents=4)
        fail_egg.membrane.set_z_index(0)
        fail_egg.contents.set_z_index(1)
        fail_egg.nucleus.set_z_index(5)
        fail_egg.set_opacity(0.45)
        fail_lab = T("undivided", size=26, color=GREY).next_to(fail_egg, DOWN, buff=0.28)
        self.play(FadeIn(dev_lab), FadeIn(fail_egg), FadeIn(fail_lab), run_time=0.55)

        def layer_cells(group):
            for c in group:
                c.membrane.set_z_index(0)
                c.contents.set_z_index(1)
                c.nucleus.set_z_index(5)
            return group

        # Stage 2: two cells (clean fade swap avoids overlapping morph tangles)
        c2_a = make_cell((-3.08, -0.1), rx=0.62, ry=0.66, nuc_r=0.22, stripes="horiz", seed=44, n_contents=3)
        c2_b = make_cell((-1.72, -0.1), rx=0.62, ry=0.66, nuc_r=0.22, stripes="horiz", seed=45, n_contents=3)
        stage2 = layer_cells(VGroup(c2_a, c2_b))
        self.play(FadeOut(egg_and_nuc, run_time=0.25), FadeIn(stage2, scale=0.88, run_time=0.4))

        # Stage 4: four cells
        c4 = layer_cells(VGroup(*[
            make_cell((-2.4 + dx, -0.1 + dy), rx=0.44, ry=0.44, nuc_r=0.16, stripes="horiz", seed=50 + i, n_contents=0)
            for i, (dx, dy) in enumerate([(-0.48, 0.46), (0.48, 0.46), (-0.48, -0.46), (0.48, -0.46)])
        ]))
        self.play(FadeOut(stage2, run_time=0.25), FadeIn(c4, scale=0.88, run_time=0.4))

        # Stage 8: small ball of cells
        ball_pts = [
            (0.0, 0.0), (-0.54, 0.32), (0.54, 0.32), (-0.54, -0.32),
            (0.54, -0.32), (0.0, 0.64), (0.0, -0.64),
        ]
        ball = layer_cells(VGroup(*[
            make_cell((-2.4 + dx, -0.1 + dy), rx=0.33, ry=0.31, nuc_r=0.12, stripes="horiz", seed=60 + i, n_contents=0)
            for i, (dx, dy) in enumerate(ball_pts)
        ]))
        self.play(FadeOut(c4, run_time=0.25), FadeIn(ball, scale=0.88, run_time=0.45))
        self.finish()


class S06HsFusion(SpokenScene):
    """High school: two cells touch, 'fusion treatment', membranes join into one continuous boundary; 2 nuclei separate."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")

        cell_l = make_cell((-1.95, -0.20), rx=1.22, ry=1.08, nuc_r=0.36, stripes="diag", seed=61, n_contents=6)
        cell_r = make_cell((1.95, -0.20), rx=1.22, ry=1.08, nuc_r=0.36, stripes="horiz", seed=62, n_contents=6)
        for c in (cell_l, cell_r):
            c.membrane.set_z_index(0)
            c.contents.set_z_index(1)
            c.nucleus.set_z_index(5)

        # Spread orange dots cleanly inside left cell cytoplasm, strictly outside nucleus
        rng_init = np.random.default_rng(63)
        mol_pts = []
        while len(mol_pts) < 10:
            ang = rng_init.uniform(0, TAU)
            rr = rng_init.uniform(0.54, 0.88)
            pt = np.array([-1.95 + rr * np.cos(ang), -0.20 + rr * 0.88 * np.sin(ang), 0.0])
            if all(np.linalg.norm(pt - q) >= 0.22 for q in mol_pts):
                mol_pts.append(pt)
        mol_l = VGroup()
        for pt in mol_pts:
            d = Dot(pt, radius=0.055, color=MOL)
            d._vel = rng_init.uniform(-0.18, 0.18, size=2)
            mol_l.add(d)
        mol_l.set_z_index(4)
        self.add(cell_l, cell_r, mol_l, badge, tag)

        # Bring cells into clean contact (touching without overlapping like a Venn diagram)
        self.play(
            cell_l.animate.shift(RIGHT * 0.68),
            mol_l.animate.shift(RIGHT * 0.68),
            cell_r.animate.shift(LEFT * 0.68),
            run_time=1.2,
            rate_func=smooth,
        )

        # "make two cells merge" — brief generic label 'fusion treatment'
        self.at("make two cells merge", lead=0.15)
        ft_lab = T("fusion treatment", size=28, color=GOLD, weight=BOLD).move_to([0, 1.55, 0])
        self.play(FadeIn(ft_lab), run_time=0.45)

        # Continuous fused outer boundary replacing the two touching membranes
        fused_pts = organic_points((0, -0.20), rx=2.25, ry=1.20, n=56, seed=64, amp=0.04)
        fused_mem = Polygon(*fused_pts, color=CYAN, stroke_width=3.6,
                            fill_color=CYTO, fill_opacity=0.40).round_corners(0.08).make_smooth()
        fused_mem.set_z_index(0)
        nl = make_nucleus((-1.10, -0.20), radius=0.36, stripes="diag")
        nr = make_nucleus((1.10, -0.20), radius=0.36, stripes="horiz")
        nl.set_z_index(5)
        nr.set_z_index(5)
        cf_lab = T("cell fusion", size=30, color=CYAN, weight=BOLD).move_to([0, -1.88, 0])

        self.play(
            FadeOut(cell_l.membrane, run_time=0.45),
            FadeOut(cell_r.membrane, run_time=0.45),
            FadeIn(fused_mem, run_time=0.65),
            ReplacementTransform(cell_l.nucleus, nl),
            ReplacementTransform(cell_r.nucleus, nr),
            FadeOut(cell_l.contents),
            FadeOut(cell_r.contents),
            FadeOut(ft_lab, run_time=0.35),
            run_time=1.05,
            rate_func=smooth,
        )
        self.play(FadeIn(cf_lab), run_time=0.35)

        # Orange dots spread throughout the shared cytoplasm around both separate nuclei
        self.at("share one cytoplasm", lead=0.15)
        rng = np.random.default_rng(65)
        targets = []
        for _ in range(len(mol_l)):
            while True:
                px = rng.uniform(-1.85, 1.85)
                py = rng.uniform(-0.98, 0.58)
                if (px / 1.98) ** 2 + ((py + 0.2) / 0.96) ** 2 < 0.85:
                    if np.hypot(px + 1.10, py + 0.20) > 0.54 and np.hypot(px - 1.10, py + 0.20) > 0.54:
                        targets.append(np.array([px, py, 0]))
                        break
        self.play(*[d.animate.move_to(t) for d, t in zip(mol_l, targets)], run_time=1.3, rate_func=smooth)

        def fused_drift(mob, dt):
            n_centers = (np.array([-1.10, -0.20]), np.array([1.10, -0.20]))
            for d in mob:
                p = d.get_center()[:2] + d._vel * dt * 1.1
                ex = p[0] / 1.92
                ey = (p[1] + 0.20) / 0.92
                r2 = ex * ex + ey * ey
                if r2 > 1.0:
                    p = np.array([ex * 1.92, ey * 0.92 - 0.20]) / (np.sqrt(r2) + 0.03)
                    d._vel = -d._vel * 0.85
                for nc in n_centers:
                    dv = p - nc
                    dist = np.linalg.norm(dv)
                    if dist < 0.50:
                        u = dv / (dist + 1e-6)
                        p = nc + u * 0.52
                        d._vel = d._vel - 2 * np.dot(d._vel, u) * u
                d.move_to([p[0], p[1], 0])

        mol_l.add_updater(fused_drift)
        self.finish()


class S07HsUses(SpokenScene):
    """High school: three quick small labeled icons pop in on each clause over the dish, no people."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        dish = VGroup(
            make_cell((-2.0, 2.25), rx=0.90, ry=0.70, nuc_r=0.24, seed=11, n_contents=4, cyto_opacity=0.20, stroke_width=2.0),
            make_cell((2.1, 2.15), rx=0.95, ry=0.72, nuc_r=0.25, seed=12, n_contents=4, cyto_opacity=0.20, stroke_width=2.0),
            make_cell((0.0, -2.75), rx=0.92, ry=0.65, nuc_r=0.22, seed=13, n_contents=4, cyto_opacity=0.20, stroke_width=2.0),
        ).set_opacity(0.32)
        for nc in dish:
            attach_content_drift(nc, speed=0.9)
        self.add(dish, badge, tag)

        # 1. Neuroscientist: cultured nerve cell + needle tip
        self.at("neuroscientists", lead=0.15)
        soma = Circle(radius=0.52, color=CYAN, stroke_width=3.0, fill_color=CYTO, fill_opacity=0.45).move_to([-4.05, -0.2, 0])
        soma_nuc = make_nucleus((-4.05, -0.2), radius=0.18)
        branches = VGroup(*[
            Line(soma.get_center() + 0.50 * np.array([np.cos(a), np.sin(a), 0]),
                 soma.get_center() + 1.05 * np.array([np.cos(a), np.sin(a), 0]),
                 color=CYAN, stroke_width=2.6)
            for a in (0.6, 1.8, 2.7, 3.6, 4.9)
        ])
        n_tip = make_hollow_needle(tip=(-3.65, 0.12), angle=0.55, length=0.95, tip_h=0.06, back_h=0.18)
        lab1 = T("neuroscientist", size=28, color=TEXT, weight=BOLD).move_to([-4.05, -1.65, 0])
        g1 = VGroup(branches, soma, soma_nuc, n_tip, lab1)
        self.play(FadeIn(g1, scale=0.85), run_time=0.55)

        # 2. Developmental biologist: egg cell with donor nucleus
        self.at("developmental biologists", lead=0.15)
        egg_i = make_cell((0.0, -0.2), rx=0.92, ry=0.78, nuc_r=0.25, stripes="horiz", seed=71, n_contents=4)
        lab2 = T("developmental biologist", size=26, color=TEXT, weight=BOLD).move_to([0.0, -1.65, 0])
        g2 = VGroup(egg_i, lab2)
        self.play(FadeIn(g2, scale=0.85), run_time=0.55)

        # 3. Cell biologist: fused cell with two separate purple nuclei
        self.at("cell biologists", lead=0.15)
        fus_pts = organic_points((4.05, -0.2), rx=1.12, ry=0.65, n=40, seed=72, amp=0.04)
        fus_m = Polygon(*fus_pts, color=CYAN, stroke_width=3.0, fill_color=CYTO, fill_opacity=0.45).round_corners(0.06).make_smooth()
        fn1 = make_nucleus((3.52, -0.2), radius=0.22, stripes="diag")
        fn2 = make_nucleus((4.58, -0.2), radius=0.22, stripes="horiz")
        lab3 = T("cell biologist", size=28, color=TEXT, weight=BOLD).move_to([4.05, -1.65, 0])
        g3 = VGroup(fus_m, fn1, fn2, lab3)
        self.play(FadeIn(g3, scale=0.85), run_time=0.55)

        # Disappear together at the end
        self.at("divide", lead=0.05)
        self.wait(0.35)
        self.play(FadeOut(g1), FadeOut(g2), FadeOut(g3), run_time=0.6)
        self.finish()


class S08ColCompare(SpokenScene):
    """College: Hex hops HS -> College. Two equal top-down fields, identical needles inject in parallel."""

    def construct(self):
        badge = level_badge(1)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Start with two equal-sized top-down fields (3 cells each)
        l_box = RoundedRectangle(corner_radius=0.2, width=4.8, height=3.8,
                                 stroke_color=MOL, stroke_width=2.5, fill_color=BG, fill_opacity=0.35).move_to([-2.95, -0.55, 0])
        r_box = RoundedRectangle(corner_radius=0.2, width=4.8, height=3.8,
                                 stroke_color=CYAN, stroke_width=2.5, fill_color=BG, fill_opacity=0.35).move_to([2.95, -0.55, 0])
        l_cells = VGroup(*[
            make_topdown_cell(pos, base_r=0.72, nuc_r=0.22, seed=80 + i, show_before=False)
            for i, pos in enumerate([(-2.95, -0.05), (-4.05, -1.35), (-1.85, -1.35)])
        ])
        r_cells = VGroup(*[
            make_topdown_cell(pos, base_r=0.72, nuc_r=0.22, seed=84 + i, show_before=False)
            for i, pos in enumerate([(2.95, -0.05), (1.85, -1.35), (4.05, -1.35)])
        ])
        for grp in (l_cells, r_cells):
            for c in grp:
                c.nucleus.set_z_index(5)
        self.add(l_box, r_box, l_cells, r_cells)

        # Hop cue from TASK.md: on "back to our"
        self.at("back to our", lead=0.1)
        hop_badge(self, badge, 2, run_time=0.6)

        # Labels for the two groups
        self.at("does a molecule", lead=0.15)
        l_lab = T("molecule + liquid", size=28, color=MOL, weight=BOLD).move_to([-2.95, 1.65, 0])
        r_lab = T("liquid alone", size=28, color=CYAN, weight=BOLD).move_to([2.95, 1.65, 0])
        self.play(FadeIn(l_lab), FadeIn(r_lab), run_time=0.6)

        # Two identical hollow needles stay strictly inside their own box and enter the cytoplasm
        # (never crossing into the other box and never stabbing the nucleus)
        self.at("inject one group", lead=0.15)
        needle_l = make_hollow_needle(tip=(-2.00, 0.52), angle=0.52, length=1.35, tip_h=0.09, back_h=0.32,
                                      n_dots=7, dot_color=MOL, seed=88)
        needle_r = make_hollow_needle(tip=(3.90, 0.52), angle=0.52, length=1.35, tip_h=0.09, back_h=0.32,
                                      n_dots=0)
        needle_l.set_z_index(6)
        needle_r.set_z_index(6)
        self.play(FadeIn(needle_l, shift=LEFT * 0.2), run_time=0.55)
        self.play(needle_l.animate.shift(LEFT * 0.48 + DOWN * 0.36), run_time=0.95)
        bolus_l = make_random_mol_dots((-2.95, -0.05), 8, r_inner=0.34, r_outer=0.58, color=MOL, dot_r=0.048, seed=89)
        bolus_l.set_z_index(4)
        self.play(FadeOut(needle_l.dots), FadeIn(bolus_l, scale=0.4), run_time=0.45)
        needle_l.remove(needle_l.dots)
        self.remove(needle_l.dots)

        # "control group" — tag right group 'control' and run identical needle motion into control cell cytoplasm
        self.at("control group", lead=0.15)
        ctrl_tag = chip("control", color=CYAN, size=24, pad=0.14).move_to([2.95, -2.82, 0])
        self.play(FadeIn(ctrl_tag), FadeIn(needle_r, shift=LEFT * 0.2), run_time=0.55)
        self.play(needle_r.animate.shift(LEFT * 0.48 + DOWN * 0.36), run_time=0.95)

        # Withdraw both needles cleanly inside their own boxes
        self.at("identical needle", lead=0.1)
        self.play(
            needle_l.animate.shift(RIGHT * 0.48 + UP * 0.36),
            needle_r.animate.shift(RIGHT * 0.48 + UP * 0.36),
            run_time=0.75,
        )
        self.play(FadeOut(needle_l), FadeOut(needle_r), run_time=0.35)
        self.finish()


def build_college_pair(left_scale=1.0, right_scale=1.0, has_dye=False, show_before_after=False):
    """Shared top-down representative pair used by S09, S10, S11, and S17."""
    lc = make_topdown_cell((-2.85, 0.12), base_r=1.32, scale_val=left_scale,
                           has_mol=True, has_dye=has_dye, nuc_r=0.36, seed=91, show_before=True)
    rc = make_topdown_cell((2.85, 0.12), base_r=1.32, scale_val=right_scale,
                           has_mol=False, has_dye=has_dye, nuc_r=0.36, seed=92, show_before=True)
    l_lab = T("molecule + liquid", size=28, color=MOL, weight=BOLD).move_to([-2.85, 2.18, 0])
    r_lab = T("liquid alone (control)", size=28, color=CYAN, weight=BOLD).move_to([2.85, 2.18, 0])
    return lc, rc, l_lab, r_lab


class S09ColPredict(SpokenScene):
    """College: zoom to one cell per group, fixed CYAN before outlines, numberless clock, suppose only treated spreads."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        lc, rc, l_lab, r_lab = build_college_pair(left_scale=1.0, right_scale=1.0)
        area_lab = T("area (top view)", size=24, color=TEXT).move_to([0.0, -2.02, 0])
        suppose_tag = chip("suppose", color=GOLD, size=24, pad=0.14).move_to([0.0, 2.65, 0])
        self.add(lc, rc, l_lab, r_lab, area_lab, badge, tag)

        # Clock advances briefly on "measure the area ... before and after"
        self.at("before and after", lead=0.2)
        clock = make_clock((0.0, 0.35), radius=0.46)
        before_tag = T("before", size=26, color=CYAN).move_to([0.0, -0.45, 0])
        self.play(FadeIn(clock), FadeIn(before_tag), run_time=0.45)
        self.play(clock.hand_angle.animate.set_value(PI / 2 - TAU * 0.75), run_time=1.4, rate_func=linear)

        # "suppose only" -> treated cell expands beyond before outline; control stays inside
        self.at("suppose only", lead=0.15)
        after_tag = T("after", size=26, color=GOLD).move_to([0.0, -0.45, 0])
        self.play(FadeIn(suppose_tag), swap(before_tag, after_tag, run_time=0.5), run_time=0.55)

        self.at("cover more area", lead=0.2)
        self.play(
            lc.scale_tr.animate.set_value(1.30),
            rc.scale_tr.animate.set_value(0.98),
            run_time=1.5,
            rate_func=smooth,
        )

        # Remove clock and highlights, show question_card (matches S10Pause exactly)
        self.at("what does this", lead=0.2)
        qc = question_card("What does this difference suggest?", y=-2.85, color=GOLD, size=30, max_w=10.0)
        self.play(
            FadeOut(clock), FadeOut(after_tag), FadeOut(area_lab),
            FadeIn(qc),
            run_time=0.6,
        )
        self.finish()


class S10Pause(PredictPause):
    QUESTION = "What does this difference suggest?"
    OPTIONS = ()
    CARD = {"y": -2.85, "size": 30, "max_w": 10.0}
    RING_AT = (5.95, -2.18, 0)
    SECONDS = 4.5

    def backdrop(self):
        tag = scope_tag("schematic")
        lc, rc, l_lab, r_lab = build_college_pair(left_scale=1.30, right_scale=0.98)
        suppose_tag = chip("suppose", color=GOLD, size=24, pad=0.14).move_to([0.0, 2.65, 0])
        return VGroup(lc, rc, l_lab, r_lab, suppose_tag, tag)


class S11ColAnswer(SpokenScene):
    """College: answer — highlight extra area, needle icons equally beside both labels, pulse orange dots."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")
        lc, rc, l_lab, r_lab = build_college_pair(left_scale=1.30, right_scale=0.98)
        suppose_tag = chip("suppose", color=GOLD, size=24, pad=0.14).move_to([0.0, 2.65, 0])
        self.add(lc, rc, l_lab, r_lab, suppose_tag, badge, tag)

        # Highlight extra area ring between before outline and after outline
        self.at("cover more area", lead=0.2)
        extra_ring = Annulus(inner_radius=1.32, outer_radius=1.32 * 1.30,
                             fill_color=MOL, fill_opacity=0.28, stroke_width=0).move_to(lc.center_pt)
        self.play(FadeIn(extra_ring), run_time=0.6)
        self.play(extra_ring.animate.set_fill(opacity=0.45), rate_func=there_and_back, run_time=0.8)

        # Equal needle icons beside both group labels
        self.at("both groups received", lead=0.15)
        ni_l = make_small_needle_icon(l_lab.get_right() + RIGHT * 0.16 + DOWN * 0.08, angle=0.32, color=TEXT)
        ni_r = make_small_needle_icon(r_lab.get_right() + RIGHT * 0.16 + DOWN * 0.08, angle=0.32, color=TEXT)
        both_lab = T("both injected equally", size=28, color=TEXT).move_to([0.0, -2.35, 0])
        self.play(FadeIn(ni_l), FadeIn(ni_r), FadeIn(both_lab), run_time=0.6)

        # Pulse ORANGE dots once in treated cell, then settle
        self.at("extra molecule", lead=0.15)
        self.play(lc.mol_dots.animate.scale(1.25), rate_func=there_and_back, run_time=0.75)
        self.finish()


class S12GradDelivery(SpokenScene):
    """Graduate: Hex hops College -> Graduate. Yellow dye in both groups (mol+liquid and liquid alone); leak failure with RED 'leak'."""

    def construct(self):
        badge = level_badge(2)
        tag = scope_tag("schematic")

        # Brighter yellow dye color so it never reads as muddy olive-brown over the dark background
        dye_bright = "#FDE047"
        dye_lumen = "#FEF08A"

        # Four cells: mol+liquid (dye+mol), liquid alone control (dye only), untouched (no dye), failed seal (leaking)
        c_mol = make_cell((-4.35, -0.35), rx=0.92, ry=0.78, nuc_r=0.26, seed=101, n_contents=3)
        c_ctrl = make_cell((-1.45, -0.35), rx=0.92, ry=0.78, nuc_r=0.26, seed=102, n_contents=3)
        c_nei = make_cell((1.45, -0.35), rx=0.88, ry=0.74, nuc_r=0.25, seed=103, n_contents=3)
        c_leak = make_cell((4.35, -0.35), rx=0.92, ry=0.78, nuc_r=0.26, seed=104, n_contents=3)
        for c in (c_mol, c_ctrl, c_nei, c_leak):
            c.membrane.set_z_index(0)
            c.contents.set_z_index(1)
            c.nucleus.set_z_index(5)
            c.nucleus.body.set_fill(NUC, opacity=0.95)
            attach_content_drift(c, speed=0.8)

        l_mol = T("mol + liquid", size=24, color=MOL).next_to(c_mol, DOWN, buff=0.30)
        l_ctrl = T("liquid alone", size=24, color=CYAN).next_to(c_ctrl, DOWN, buff=0.30)
        l_nei = T("untouched", size=24, color=GREY).next_to(c_nei, DOWN, buff=0.30)
        l_leak = T("failed seal", size=24, color=FAIL).next_to(c_leak, DOWN, buff=0.30)

        self.add(c_mol, c_ctrl, c_nei, c_leak, l_mol, l_ctrl, l_nei, l_leak, badge, tag)

        # Hop cue from TASK.md: on "how can you"
        self.at("how can you", lead=0.1)
        hop_badge(self, badge, 3, run_time=0.6)

        # Mix YELLOW dye into BOTH injections (mol+liquid AND liquid alone control), plus failed seal
        self.at("mix dye", lead=0.15)
        n_mol = make_hollow_needle(tip=(-3.80, 0.05), angle=0.52, length=1.35, tip_h=0.08, back_h=0.28,
                                   n_dots=6, dot_color=MOL, dye=True, seed=105)
        n_ctrl = make_hollow_needle(tip=(-0.90, 0.05), angle=0.52, length=1.35, tip_h=0.08, back_h=0.28,
                                    n_dots=0, dye=True, seed=106)
        n_leak = make_hollow_needle(tip=(4.90, 0.05), angle=0.52, length=1.35, tip_h=0.08, back_h=0.28,
                                    n_dots=6, dot_color=MOL, dye=True, seed=107)
        for nd in (n_mol, n_ctrl, n_leak):
            nd.lumen.set_fill(dye_lumen, opacity=0.58)
            nd.set_z_index(6)
        self.play(FadeIn(n_mol), FadeIn(n_ctrl), FadeIn(n_leak), run_time=0.55)

        # Mark injected cells with bright YELLOW dye; liquid alone has NO orange dots; neighbor stays clear
        self.at("mark injected cells", lead=0.15)
        mol_in = make_random_mol_dots((-4.35, -0.35), 7, r_inner=0.35, r_outer=0.62, color=MOL, dot_r=0.055, seed=108)
        leak_mol_in = make_random_mol_dots((4.35, -0.35), 4, r_inner=0.35, r_outer=0.58, color=MOL, dot_r=0.055, seed=109)
        for grp in (mol_in, leak_mol_in):
            for d in grp:
                d.set_stroke(color="#111111", width=1.1)
            grp.set_z_index(6)
        self.play(
            c_mol.membrane.animate.set_fill(dye_bright, opacity=0.84),
            c_ctrl.membrane.animate.set_fill(dye_bright, opacity=0.84),
            c_leak.membrane.animate.set_fill(dye_bright, opacity=0.70),
            FadeOut(n_mol.dots), FadeOut(n_leak.dots),
            FadeIn(mol_in), FadeIn(leak_mol_in),
            run_time=0.95,
        )
        n_mol.remove(n_mol.dots)
        n_leak.remove(n_leak.dots)
        self.remove(n_mol.dots, n_leak.dots)
        self.play(FadeOut(n_mol), FadeOut(n_ctrl), FadeOut(n_leak), run_time=0.4)

        # Leaking dye and orange dots escape out of the right cell into surrounding liquid
        self.at("leaking dye", lead=0.15)
        leak_dye_cloud = VGroup(*[
            Dot([5.15 + 0.16 * i, -0.05 + 0.16 * np.sin(i * 1.4), 0], radius=0.11 - 0.01 * i,
                color=dye_bright, fill_opacity=0.82 - 0.07 * i)
            for i in range(6)
        ]).set_z_index(4)
        leak_mol_out = VGroup(*[
            Dot([5.20 + 0.18 * i, -0.22 + 0.15 * np.cos(i * 1.8), 0], radius=0.055, color=MOL,
                stroke_color="#111111", stroke_width=1.0)
            for i in range(5)
        ]).set_z_index(6)
        leak_tag = T("leak", size=30, color=FAIL, weight=BOLD).move_to([4.55, 1.15, 0])
        self.play(
            FadeIn(leak_dye_cloud, shift=RIGHT * 0.25),
            FadeIn(leak_mol_out, shift=RIGHT * 0.30),
            FadeIn(leak_tag),
            c_leak.membrane.animate.set_stroke(color=FAIL, width=3.8),
            run_time=1.0,
        )
        self.finish()


class S13GradLiquid(SpokenScene):
    """Graduate: liquid alone vs untouched over same clock; similar area change, then hypothetical 'injection effect?'."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        c_liq = make_topdown_cell((-2.85, 0.05), base_r=1.12, scale_val=1.0, has_dye=True, seed=111)
        c_unt = make_topdown_cell((2.85, 0.05), base_r=1.12, scale_val=1.0, has_dye=False, seed=112)
        l_liq = T("liquid alone", size=28, color=DYE, weight=BOLD).move_to([-2.85, 1.98, 0])
        l_unt = T("untouched", size=28, color=TEXT, weight=BOLD).move_to([2.85, 1.98, 0])
        clock = make_clock((0.0, 0.35), radius=0.45)

        self.add(c_liq, c_unt, l_liq, l_unt, clock, badge, tag)

        # Clock sweeps; expected case = similar area change
        self.at("should change", lead=0.15)
        self.play(clock.hand_angle.animate.set_value(PI / 2 - TAU * 0.75), run_time=1.4, rate_func=linear)
        sim_lab = T("similar area change", size=28, color=CYAN, weight=BOLD).move_to([0.0, -2.05, 0])
        self.play(FadeIn(sim_lab), run_time=0.55)

        # Hypothetical failure: liquid-alone cell changes area while untouched stays fixed
        self.at("a difference", lead=0.15)
        eff_lab = T("injection effect?", size=30, color=FAIL, weight=BOLD).move_to([0.0, -2.05, 0])
        bracket = Line([-2.85, -1.62, 0], [2.85, -1.62, 0], color=FAIL, stroke_width=3.2)
        b_l = Line([-2.85, -1.62, 0], [-2.85, -1.42, 0], color=FAIL, stroke_width=3.2)
        b_r = Line([2.85, -1.62, 0], [2.85, -1.42, 0], color=FAIL, stroke_width=3.2)
        brk = VGroup(bracket, b_l, b_r)

        self.play(
            c_liq.scale_tr.animate.set_value(1.26),
            swap(sim_lab, eff_lab, run_time=0.6),
            FadeIn(brk),
            run_time=1.2,
            rate_func=smooth,
        )
        self.finish()


class S14GradTransfer(SpokenScene):
    """Graduate: row of transferred eggs (4 dim with grey '?', 1 developing ball) + genetic marker test panel."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        self.add(badge, tag)

        # Row of 5 transferred eggs: 4 fail (undivided, dim, grey '?' clearly below), 1 succeeds (small ball of cells)
        xs = [-4.6, -2.7, -0.8, 1.1, 3.3]
        eggs = VGroup()
        qmarks = VGroup()
        for i, x in enumerate(xs[:4]):
            e = make_cell((x, 1.05), rx=0.72, ry=0.60, nuc_r=0.19, stripes="horiz", seed=120 + i, n_contents=2)
            e.set_opacity(0.45)
            q = T("?", size=38, color=GREY, weight=BOLD).move_to([x, 0.05, 0])
            eggs.add(e)
            qmarks.add(q)

        # Developing ball of cells (success)
        ball_pts = [(0, 0), (-0.36, 0.24), (0.36, 0.24), (-0.36, -0.24), (0.36, -0.24), (0, 0.44), (0, -0.44)]
        ball = VGroup(*[
            make_cell((xs[4] + dx, 1.05 + dy), rx=0.28, ry=0.25, nuc_r=0.10, stripes="horiz", seed=130 + i, n_contents=0)
            for i, (dx, dy) in enumerate(ball_pts)
        ])
        succ_lab = T("success", size=26, color=CYAN, weight=BOLD).move_to([xs[4], 0.05, 0])

        self.at("many transferred eggs fail", lead=0.1)
        self.play(FadeIn(eggs), FadeIn(qmarks), FadeIn(ball), run_time=0.8)

        # One normal success brightens and nuclei pulse
        self.at("one normal success", lead=0.15)
        self.play(
            ball.animate.scale(1.18),
            FadeIn(succ_lab),
            rate_func=there_and_back,
            run_time=0.85,
        )

        # Schematic genetic marker test panel
        self.at("genetic marker", lead=0.2)
        panel_ok = RoundedRectangle(corner_radius=0.14, width=4.9, height=1.80,
                                    stroke_color=CYAN, stroke_width=2.6, fill_color=BG, fill_opacity=0.88).move_to([-2.55, -1.65, 0])
        div_ok = Line([-2.55, -2.42, 0], [-2.55, -0.88, 0], color=GREY, stroke_width=1.8)
        h1 = T("donor marker", size=24, color=GOLD, weight=BOLD).move_to([-3.72, -1.16, 0])
        h2 = T("egg marker", size=24, color=TEXT, weight=BOLD).move_to([-1.38, -1.16, 0])
        chk = T("✓", size=40, color=CYAN, weight=BOLD).move_to([-3.72, -1.88, 0])
        none_m = T("—", size=38, color=GREY).move_to([-1.38, -1.88, 0])
        ok_grp = VGroup(panel_ok, div_ok, h1, h2, chk, none_m)
        self.play(FadeIn(ok_grp, shift=UP * 0.2), run_time=0.7)

        # Separate failure panel: egg marker detected with RED '?'
        self.at("surviving egg nucleus", lead=0.2)
        panel_bad = RoundedRectangle(corner_radius=0.14, width=4.9, height=1.80,
                                     stroke_color=FAIL, stroke_width=2.6, fill_color=BG, fill_opacity=0.88).move_to([2.95, -1.65, 0])
        div_bad = Line([2.95, -2.42, 0], [2.95, -0.88, 0], color=GREY, stroke_width=1.8)
        bh1 = T("donor marker", size=24, color=GOLD, weight=BOLD).move_to([1.78, -1.16, 0])
        bh2 = T("egg marker", size=24, color=FAIL, weight=BOLD).move_to([4.12, -1.16, 0])
        bdash = T("—", size=38, color=GREY).move_to([1.78, -1.88, 0])
        bq = T("?", size=42, color=FAIL, weight=BOLD).move_to([4.12, -1.88, 0])
        bad_grp = VGroup(panel_bad, div_bad, bh1, bh2, bdash, bq)
        self.play(FadeIn(bad_grp, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S15GradFusion(SpokenScene):
    """Graduate: fuse two DNA-copying cells (white glow = copying); keep glowing vs red 'copying stopped'."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        c1 = make_cell((-3.2, -0.25), rx=1.10, ry=0.95, nuc_r=0.33, stripes="diag", glow=True, seed=141, n_contents=4)
        c2 = make_cell((-0.65, -0.25), rx=1.10, ry=0.95, nuc_r=0.33, stripes="horiz", glow=True, seed=142, n_contents=4)
        c_nei = make_cell((3.65, -0.25), rx=1.10, ry=0.95, nuc_r=0.33, stripes="vert", glow=True, seed=143, n_contents=4)
        attach_content_drift(c1, speed=0.8)
        attach_content_drift(c2, speed=0.8)
        attach_content_drift(c_nei, speed=0.8)

        l_fused = T("copying DNA", size=26, color=COPY_GLOW, weight=BOLD).move_to([-1.92, 1.35, 0])
        l_nei = T("copying DNA", size=26, color=COPY_GLOW, weight=BOLD).move_to([3.65, 1.35, 0])
        l_nei_sub = T("unfused neighbor", size=24, color=GREY).move_to([3.65, -1.68, 0])
        self.add(c1, c2, c_nei, l_fused, l_nei, l_nei_sub, badge, tag)

        # Fuse the pair
        self.at("fuse two cells", lead=0.1)
        ft = T("fusion treatment", size=26, color=GOLD, weight=BOLD).move_to([-1.92, -1.68, 0])
        self.play(FadeIn(ft), run_time=0.45)

        fus_pts = organic_points((-1.92, -0.25), rx=2.05, ry=1.08, n=52, seed=144, amp=0.04)
        fus_mem = Polygon(*fus_pts, color=CYAN, stroke_width=3.5,
                            fill_color=CYTO, fill_opacity=0.40).round_corners(0.08).make_smooth()
        nl = make_nucleus((-2.78, -0.25), radius=0.33, stripes="diag", glow=True)
        nr = make_nucleus((-1.06, -0.25), radius=0.33, stripes="horiz", glow=True)
        self.play(
            ReplacementTransform(VGroup(c1.membrane, c2.membrane), fus_mem),
            ReplacementTransform(c1.nucleus, nl),
            ReplacementTransform(c2.nucleus, nr),
            FadeOut(c1.contents), FadeOut(c2.contents),
            run_time=1.0,
        )
        self.play(FadeOut(ft), run_time=0.3)

        # Both fused nuclei keep copying glow like neighbor
        self.at("keep copying", lead=0.15)
        self.play(
            nl.glow_ring.animate.set_opacity(0.65),
            nr.glow_ring.animate.set_opacity(0.65),
            c_nei.nucleus.glow_ring.animate.set_opacity(0.65),
            rate_func=there_and_back,
            run_time=0.8,
        )

        # Schematic failure: fused glow fades, RED outline & 'copying stopped'; neighbor keeps glowing
        self.at("if they stop", lead=0.15)
        stopped_lab = T("copying stopped", size=26, color=FAIL, weight=BOLD).move_to([-1.92, 1.35, 0])
        self.play(
            nl.glow_ring.animate.set_opacity(0.0),
            nr.glow_ring.animate.set_opacity(0.0),
            fus_mem.animate.set_stroke(color=FAIL, width=4.0),
            swap(l_fused, stopped_lab, run_time=0.65),
            run_time=1.0,
        )
        self.finish()


class S16GradEnabled(SpokenScene):
    """Graduate: three quick schematic vignettes over the dish (cell shape, DNA copying, full instructions)."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")
        dish = VGroup(
            make_cell((-2.1, 2.25), rx=0.90, ry=0.70, nuc_r=0.24, seed=21, n_contents=4, cyto_opacity=0.20, stroke_width=2.0),
            make_cell((2.1, 2.15), rx=0.95, ry=0.72, nuc_r=0.25, seed=22, n_contents=4, cyto_opacity=0.20, stroke_width=2.0),
            make_cell((0.0, -2.75), rx=0.92, ry=0.65, nuc_r=0.22, seed=23, n_contents=4, cyto_opacity=0.20, stroke_width=2.0),
        ).set_opacity(0.28)
        for nc in dish:
            attach_content_drift(nc, speed=0.9)
        self.add(dish, badge, tag)

        # 1. Cell shape: cell with orange dots whose CYAN edge ruffles
        self.at("proteins that shape cells", lead=0.2)
        v1_pts = organic_points((-4.1, -0.15), rx=1.02, ry=0.86, n=48, seed=161, amp=0.11)
        v1_cell = Polygon(*v1_pts, color=CYAN, stroke_width=3.2, fill_color=CYTO, fill_opacity=0.40).make_smooth()
        v1_dots = make_random_mol_dots((-4.1, -0.15), 8, r_inner=0.12, r_outer=0.58, color=MOL, dot_r=0.052, seed=162)
        l1 = T("cell shape", size=28, color=MOL, weight=BOLD).move_to([-4.1, -1.65, 0])
        g1 = VGroup(v1_cell, v1_dots, l1)
        self.play(FadeIn(g1, scale=0.85), run_time=0.55)

        # 2. DNA copying: fused cell where first nucleus glows white and second starts glowing
        self.at("cytoplasmic signal", lead=0.2)
        v2_pts = organic_points((0.0, -0.15), rx=1.22, ry=0.72, n=44, seed=163, amp=0.04)
        v2_mem = Polygon(*v2_pts, color=CYAN, stroke_width=3.2, fill_color=CYTO, fill_opacity=0.40).make_smooth()
        v2_n1 = make_nucleus((-0.58, -0.15), radius=0.26, stripes="diag", glow=True)
        v2_n2 = make_nucleus((0.58, -0.15), radius=0.26, stripes="horiz", glow=True)
        v2_n2.glow_ring.set_opacity(0.0)
        l2 = T("DNA copying", size=28, color=COPY_GLOW, weight=BOLD).move_to([0.0, -1.65, 0])
        g2 = VGroup(v2_mem, v2_n1, v2_n2, l2)
        self.play(FadeIn(g2, scale=0.85), run_time=0.55)
        self.play(v2_n2.glow_ring.animate.set_opacity(0.55), run_time=0.75)

        # 3. Full instructions: donor-patterned nucleus in egg -> small ball of cells
        self.at("whole animal instructions", lead=0.2)
        v3_ball = VGroup(*[
            make_cell((4.1 + dx, -0.15 + dy), rx=0.28, ry=0.26, nuc_r=0.09, stripes="horiz", seed=164 + i, n_contents=0)
            for i, (dx, dy) in enumerate([(0, 0), (-0.36, 0.22), (0.36, 0.22), (-0.36, -0.22), (0.36, -0.22)])
        ])
        l3 = T("full instructions", size=28, color=NUC, weight=BOLD).move_to([4.1, -1.65, 0])
        g3 = VGroup(v3_ball, l3)
        self.play(FadeIn(g3, scale=0.85), run_time=0.55)

        self.at("specialized nuclei", lead=0.05)
        self.wait(0.4)
        self.play(FadeOut(g1), FadeOut(g2), FadeOut(g3), run_time=0.6)
        self.finish()


class S17Close(SpokenScene):
    """Close: corner badge expands to full HopLadder at left; fills all 4 rungs on exact word cues beside College pair."""

    def construct(self):
        badge = level_badge(3)
        tag = scope_tag("schematic")

        # Return to top-down College pair on the right half
        lc = make_topdown_cell((2.15, 0.35), base_r=0.98, scale_val=1.26,
                               has_mol=True, has_dye=True, nuc_r=0.28, seed=171, show_before=True)
        rc = make_topdown_cell((5.05, 0.35), base_r=0.98, scale_val=0.96,
                               has_mol=False, has_dye=True, nuc_r=0.28, seed=172, show_before=True)
        l_lab = T("molecule + liquid", size=24, color=MOL, weight=BOLD).move_to([2.15, 1.98, 0])
        r_lab = T("control", size=24, color=CYAN, weight=BOLD).move_to([5.05, 1.98, 0])
        pair = VGroup(lc, rc, l_lab, r_lab)

        lad = HopLadder(
            [dict(level="Grade 7"), dict(level="High school"), dict(level="College"), dict(level="Graduate")],
            here=3,
            x=-5.85,
            y_bottom=-2.45,
            spacing=1.35,
            text_w=5.0,
            hex_h=0.72,
            level_size=22,
            title_size=26,
            note_size=22,
        )
        self.add(pair, badge, tag)

        # Rung 0: "Change what is inside" on "change"
        self.at("change", lead=0.0)
        self.play(FadeOut(badge, run_time=0.2), FadeIn(lad, run_time=0.35))
        self.play(FadeIn(lad.fill(0, "Change what is inside")), run_time=0.35)

        # Rung 1: "Inject, transfer, or fuse" on "inside"
        self.at("inside", lead=0.05)
        self.play(FadeIn(lad.fill(1, "Inject, transfer, or fuse")), run_time=0.35)

        # Rung 2: "Compare what cells do" on "cell"
        self.at("cell", lead=0.05)
        self.play(FadeIn(lad.fill(2, "Compare what cells do")), run_time=0.35)

        # Rung 3: "Check delivery and controls" on "it"
        self.at("it", lead=0.05)
        self.play(FadeIn(lad.fill(3, "Check delivery and controls")), run_time=0.35)

        # Control label pulses on "control"
        self.at("control", lead=0.05)
        self.play(r_lab.animate.scale(1.22), rate_func=there_and_back, run_time=0.45)

        # Treated extra area pulses once on "see what changes"
        self.at("see what changes", lead=0.05)
        extra_ring = Annulus(inner_radius=0.98, outer_radius=0.98 * 1.26,
                             fill_color=MOL, fill_opacity=0.38, stroke_width=0).move_to(lc.center_pt)
        self.play(FadeIn(extra_ring), rate_func=there_and_back, run_time=0.65)
        self.finish()


class S18End(EndCard):
    LINE = "Change what's inside a cell, compare it with a control, and see what changes."
