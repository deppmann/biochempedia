"""Extra Nutrients, Less Deep Oxygen.

COLOR MAP (carried over from the earlier film):
nutrients GOLD, algae and grasses GREEN, dissolved oxygen BLUE,
dead matter and decomposers GREY, animals TEXT.
"""
from types import SimpleNamespace

from bp_parts import *
from bp_style import EndCard


SKY = "#17293A"
WATER = "#235671"
DEEP = "#163951"
LOW_OXYGEN_WATER = "#0C2338"
BED = "#715A43"
FIELD = "#846844"
BANK = "#564333"
LIGHT = "#EAC97E"
MIX_LINE = "#79A6BD"

SHORE = (-2.72, 1.18)
BOTTOM = [
    SHORE, (-2.27, 0.14), (-1.45, -1.08), (-0.45, -1.76),
    (0.85, -2.39), (2.28, -2.70), (3.88, -2.72), (5.22, -2.48), (6.57, -1.91),
]
OUTLET = [(-6.57, 1.34), (-5.76, 1.28), (-5.03, 1.32), (-4.19, 1.19), (-3.42, 1.13), SHORE]
RUNOFF = [(-5.77, 1.71), (-5.42, 1.55), (-5.03, 1.32)]
FIELD_GRAINS = [(-6.19, 1.69), (-5.87, 1.77), (-5.54, 1.68), (-5.18, 1.58), (-4.88, 1.57)]
RIVER_MOUTH = [SHORE, (-1.50, 0.91), (-0.24, 0.77), (1.57, 0.82), (3.14, 0.93)]
UPPER_OXYGEN = [
    (-2.14, 0.57), (-1.14, 0.62), (-0.60, 0.60), (0.01, 0.39),
    (0.79, 0.51), (1.55, 0.38), (2.18, 0.58), (2.92, 0.33),
    (3.63, 0.52), (4.42, 0.27), (5.07, 0.54), (5.77, 0.36), (6.20, 0.62),
]
DEEP_OXYGEN = [
    (-0.55, -0.81), (0.14, -1.32), (0.81, -0.71), (1.27, -1.73),
    (1.83, -1.13), (2.27, -2.00), (2.63, -0.65), (3.13, -1.35),
    (3.58, -2.17), (4.08, -1.75), (4.56, -0.77), (4.89, -1.27),
    (5.52, -1.58), (5.88, -0.88), (6.14, -1.39),
]
SETTLED = [(0.65, -2.09), (1.12, -2.22), (1.58, -2.34), (2.04, -2.45), (2.50, -2.50), (2.95, -2.52)]
FALL_START = [(-0.20, 0.94), (0.49, 1.00), (1.25, 0.94), (2.01, 1.02), (2.82, 0.90), (3.69, 0.97)]
FISH_HOME = (5.20, -1.55)
CRAB_HOME = (3.94, -2.46)
FISH_REFUGE = (-0.34, 0.13)
CRAB_REFUGE = (-1.53, 0.18)
OYSTER_AT = (5.20, -2.49)
ALGAE_COLORS = ("#416E50", "#568B57", GREEN, "#A3D17D")
OXYGEN_LOSS = (3, 5, 7, 8, 9, 11, 4, 6, 12, 14, 1, 10)
MIXED_UPPER = "#285873"
SUMMER_UPPER = "#477D95"
SUMMER_DEEP = "#0D253A"


def xyz(p):
    return np.array([p[0], p[1], 0.0])


def ribbon(points, color, width=5, opacity=1):
    return VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity).set_points_smoothly(
        [xyz(p) for p in points]
    )


def region(points, color, opacity=1):
    return Polygon(*[xyz(p) for p in points], stroke_width=0, fill_color=color, fill_opacity=opacity)


def nutrient(p, radius=0.08):
    return Dot(xyz(p), radius=radius, color=GOLD)


def oxygen(p, radius=0.096):
    return VGroup(Dot(xyz(p), radius=radius, color=BLUE),
                  Dot(xyz(p) + 0.025 * UL, radius=0.023, color=TEXT))


def alga(p, color=GREEN, scale=1):
    cell = Ellipse(width=0.30 * scale, height=0.15 * scale,
                   stroke_width=0, fill_color=color, fill_opacity=1)
    return cell.rotate(0.26).move_to(xyz(p))


def fish(p):
    body = Ellipse(width=0.84, height=0.34, color=TEXT, stroke_width=2.8,
                   fill_color=TEXT, fill_opacity=0.31)
    tail = region([(0.31, 0), (0.61, 0.21), (0.59, -0.20)], TEXT, 0.83)
    fin = region([(0.01, 0.11), (0.18, 0.26), (0.26, 0.08)], TEXT, 0.55)
    gill = Arc(radius=0.11, start_angle=-1.05, angle=2.1, color=TEXT, stroke_width=1.8).move_to([-0.12, 0, 0])
    eye = Dot([-0.26, 0.05, 0], radius=0.039, color=TEXT)
    return VGroup(tail, fin, body, gill, eye).move_to(xyz(p))


def crab(p):
    legs = VGroup(*[
        ribbon([(x, -0.02), (x + d * 0.15, -0.08), (x + d * 0.24, -0.18)], TEXT, 2.6)
        for d in (-1, 1) for x in (d * 0.13, d * 0.25, d * 0.35)
    ])
    shell = Ellipse(width=0.63, height=0.28, stroke_color=TEXT, stroke_width=2.6,
                    fill_color=TEXT, fill_opacity=0.38)
    claws = VGroup(*[
        Arc(radius=0.13, start_angle=0.5 + (0.9 if d < 0 else 0),
            angle=4.25, color=TEXT, stroke_width=3.8).move_to([d * 0.46, 0.16, 0])
        for d in (-1, 1)
    ])
    arms = VGroup(*[Line([d * 0.26, 0.03, 0], [d * 0.41, 0.10, 0], color=TEXT, stroke_width=3)
                    for d in (-1, 1)])
    eyes = VGroup(*[Dot([x, 0.10, 0], radius=0.031, color=TEXT) for x in (-0.12, 0.12)])
    return VGroup(legs, arms, claws, shell, eyes).move_to(xyz(p))


def oyster_hinge():
    return xyz(OYSTER_AT) + 0.32 * LEFT


def oyster(closed=False, dim=False):
    hinge = oyster_hinge()
    lower = ArcBetweenPoints(hinge, hinge + 0.62 * RIGHT, angle=0.62,
                             color=TEXT, stroke_width=4)
    upper = ArcBetweenPoints(hinge, hinge + [0.60, 0.04 if closed else 0.17, 0],
                             angle=-0.42, color=TEXT, stroke_width=4)
    shell = VGroup(lower, upper).rotate(0.36, about_point=hinge)
    shell.lid = upper
    if dim:
        shell.set_stroke(opacity=0.63)
    return shell


def sunlight(blocked=False):
    if blocked:
        return VGroup(
            region([(-2.08, 1.14), (0.03, 1.14), (-1.30, -1.22), (-1.76, -0.76)], DEEP, 0.59),
            region([(-1.92, 1.17), (-0.45, 1.17), (-0.67, 0.90), (-2.01, 0.90)], LIGHT, 0.13),
        )
    return VGroup(
        region([(-1.92, 1.17), (-0.45, 1.17), (-1.19, -1.26), (-1.81, -0.55)], LIGHT, 0.27),
        region([(-1.28, 1.17), (-0.75, 1.17), (-1.43, -1.10), (-1.57, -0.88)], LIGHT, 0.18),
    )


def algae_patch(dense=False):
    counts = 48 if dense else 27
    left, right = (-2.57, 4.72) if dense else (-2.28, 4.30)
    low = 0.76 if dense else 0.93
    xs = np.linspace(left, right, 25)
    edge = [(x, low + 0.053 * np.sin(2.25 * x) + 0.032 * np.cos(5 * x)) for x in xs]
    mat = region([(left, 1.13), (right, 1.13), *reversed(edge)], ALGAE_COLORS[0], 0.95 if dense else 0.58)
    cells = VGroup(*[
        alga((left + 0.15 + (right - left - 0.30) * i / (counts - 1),
              (0.95 if dense else 1.03) + (0.16 if dense else 0.079) * np.sin(i * 2.39)),
             ALGAE_COLORS[1 + i % 3], 0.58 + 0.23 * (i % 5))
        for i in range(counts)
    ])
    return VGroup(mat, cells)


def detritus(progress, consumed=0):
    groups = VGroup()
    for i, (start, end) in enumerate(zip(FALL_START, SETTLED)):
        if i < consumed:
            continue
        x, y, _ = interpolate(xyz(start), xyz(end), progress)
        flake = VGroup(alga((x, y), GREY, 1.76 - 0.19 * (i % 3)),
                       alga((x + 0.17, y + 0.12), "#B0B7C3", 0.91),
                       alga((x - 0.18, y + 0.16), GREY, 0.80))
        groups.add(flake)
    return groups


def colonies():
    return VGroup(*[
        VGroup(*[
            RoundedRectangle(width=0.22 + 0.035 * (j % 2), height=0.105, corner_radius=0.052,
                             stroke_width=0, fill_color=GREY if j % 2 else "#A9B0BC", fill_opacity=0.98)
            .rotate(a).move_to([x + dx, y + dy, 0])
            for j, (dx, dy, a) in enumerate([(-0.15, 0.10, -0.5), (0.08, 0.17, 0.4), (-0.06, 0.29, 0.9)])
        ]) for x, y in SETTLED
    ])


def thermocline(bend=0):
    return [(x, -0.29 + bend * np.sin((x + 2.0) * 1.30)) for x in np.linspace(-1.97, 6.57, 25)]


def layer_shapes(bend=0):
    edge = thermocline(bend)
    upper = region([SHORE, (6.57, 1.18), *reversed(edge), BOTTOM[1]], SUMMER_UPPER)
    lower = region([*edge, *reversed(BOTTOM[2:])], SUMMER_DEEP)
    boundary = ribbon(edge, MIX_LINE, 2.6, 0.80)
    return VGroup(upper, lower, boundary)


def bay_world(*, algae=None, shadow=False, sunk=None, loss=0, bacteria=False,
              layers=False, evacuated=False, spent=False, shed=False):
    """Build the cross-section. All geography and carried subjects share the same coordinates."""
    sky = region([(-6.57, 3.04), (6.57, 3.04), (6.57, 0.82), (-6.57, 0.82)], SKY)
    distant = region([(-2.95, 1.17), (-2.32, 1.56), (-1.73, 1.43), (-1.11, 1.57), (-0.24, 1.42),
                      (1.22, 1.20), (3.65, 1.24), (4.95, 1.60), (5.80, 1.53), (6.57, 1.69), (6.57, 1.13)],
                     "#295064")
    bed = region([(-6.57, 1.82), *BOTTOM, (6.57, -2.99), (-6.57, -2.99)], BED)
    bank = region([(-6.57, 1.82), (-5.60, 1.88), (-4.61, 1.73), (-3.92, 1.59), SHORE, *BOTTOM[1:4],
                   (-1.67, -2.35), (-3.89, -2.49), (-6.57, -2.34)], BANK)
    field = region([(-6.57, 1.82), (-5.60, 1.88), (-4.61, 1.73), (-3.92, 1.59), SHORE,
                    (-3.75, 0.88), (-5.07, 0.85), (-6.57, 0.74)], FIELD)
    strata = VGroup(*[
        ribbon([(-6.50, y), (-5.46, y + 0.03), (-4.48, y - 0.13), (-3.70, y - 0.10)], "#A58255", 1.6, 0.42)
        for y in (0.62, -0.95, -1.35, -1.80, -2.66)
    ])
    basin = region([SHORE, (6.57, 1.18), *reversed(BOTTOM[1:])],
                   LOW_OXYGEN_WATER if loss >= 8 else DEEP)
    upper = region([SHORE, (6.57, 1.18), (6.57, -0.29), (-1.97, -0.29), BOTTOM[1]], WATER)
    river = VGroup(ribbon(OUTLET, "#143549", 29), ribbon(OUTLET, "#417B99", 20),
                   ribbon(OUTLET, "#66A0B7", 3.2))
    surface = Line(xyz(SHORE), xyz((6.57, 1.18)), stroke_color="#72A9BC", stroke_width=2.7)
    bed_rim = ribbon(BOTTOM, "#A07C52", 2.8)
    sun = VGroup(Dot(xyz((5.47, 2.26)), radius=0.52, color=LIGHT, fill_opacity=0.09),
                 Dot(xyz((5.47, 2.26)), radius=0.38, color=LIGHT, fill_opacity=0.24),
                 Dot(xyz((5.47, 2.26)), radius=0.28, color=LIGHT))
    light = sunlight(shadow)
    grass = VGroup(*[
        ribbon([(x, y), (x + dx * 0.44, y + 0.53 * h), (x + dx, y + h)],
               ALGAE_COLORS[1 + i % 2], 3.6)
        for i, (x, y, dx, h) in enumerate([(-1.62, -0.83, -0.24, 0.48), (-1.54, -0.95, -0.12, 0.65),
                                           (-1.43, -1.00, 0.12, 0.74), (-1.36, -1.06, 0.24, 0.62),
                                           (-1.24, -1.15, -0.03, 0.53), (-1.16, -1.22, 0.26, 0.58),
                                           (-1.04, -1.30, 0.45, 0.47)])
    ])
    if shadow:
        grass.set_opacity(0.57)
    grains = VGroup(*[nutrient(p, 0.075 + 0.015 * (i % 3)) for i, p in enumerate(FIELD_GRAINS)])
    rain = VGroup(*[
        Line([x, y, 0], [x - 0.19, y - 0.41, 0], color="#78A7C1", stroke_width=2.5, stroke_opacity=0.83)
        for x, y in [(-6.02, 2.78), (-5.47, 2.76), (-4.92, 2.78), (-4.36, 2.70), (-3.82, 2.65),
                     (-5.82, 2.21), (-5.21, 2.17), (-4.68, 2.20), (-4.10, 2.14)]
    ])
    bank_furrows = VGroup(*[
        ribbon([(-6.52 + d, 1.63), (-6.34 + d, 1.53), (-6.17 + d, 1.48)], "#B19061", 2.1)
        for d in (0, 0.47, 0.94, 1.41)
    ])
    upper_o2 = VGroup(*[oxygen(p, 0.095 if i % 3 else 0.112) for i, p in enumerate(UPPER_OXYGEN)])
    oxygen_dots = {i: oxygen(p, 0.095 if i % 3 else 0.114) for i, p in enumerate(DEEP_OXYGEN)}
    deep_o2 = VGroup(*[dot for i, dot in oxygen_dots.items() if i not in OXYGEN_LOSS[:loss]])
    green = algae_patch(algae == "bloom") if algae else VGroup()
    if shed:
        shed_bloom(green)
    dead = detritus(sunk, consumed=(4 if evacuated else 3) if spent else 0) if sunk is not None else VGroup()
    bugs = colonies() if bacteria else VGroup()
    swimmer = fish(FISH_REFUGE if evacuated else FISH_HOME)
    crawler = crab(CRAB_REFUGE if evacuated else CRAB_HOME)
    shell = oyster(closed=evacuated, dim=evacuated)
    water_layers = layer_shapes()
    root = VGroup(sky, distant, bed, bank, field, strata, bank_furrows, basin, upper)
    if layers:
        root.add(water_layers)
    root.add(river, light, surface, bed_rim, sun, grass, grains, rain,
             upper_o2, deep_o2, green, dead, bugs, swimmer, crawler, shell)
    root.add(scope_tag("schematic", size=28, color=TEXT))
    return SimpleNamespace(root=root, river=river, rain=rain, grains=grains, sun=sun, field=field,
                           light=light, grass=grass, upper=upper, basin=basin, layers=water_layers,
                           upper_o2=upper_o2, deep_o2=deep_o2, oxygen=oxygen_dots, algae=green,
                           dead=dead, bugs=bugs, fish=swimmer, crab=crawler, oyster=shell)


def flow(points, color=GOLD, width=12, length=0.48):
    """A finite signal or material front following a named route."""
    strokes = [ribbon(points, color, width * scale, opacity).set_cap_style(CapStyleType.ROUND)
               for scale, opacity in [(5.2, 0.24), (3.3, 0.40), (1.55, 0.97)]]
    return AnimationGroup(*[ShowPassingFlash(stroke, time_width=length, rate_func=linear) for stroke in strokes])


def grain_stream(points, count=7):
    """Gold grains reveal the transport of nutrients along the water course."""
    track = ribbon(points, GOLD)
    particles = [nutrient(points[0], 0.107 - 0.006 * (i % 4)) for i in range(count)]
    trips = [
        Succession(FadeIn(grain, run_time=0.10),
                   MoveAlongPath(grain, track, rate_func=linear, run_time=1.0),
                   FadeOut(grain, run_time=0.14))
        for grain in particles
    ]
    return AnimationGroup(flow(points, GOLD, width=18, length=0.68),
                          LaggedStart(*trips, lag_ratio=0.19))


def skill_question():
    card = question_card("Where will oxygen run low?", ["Near the surface", "In deep water"],
                         y=2.68, color=TEXT, size=34, chip_size=28)
    card.question.set_x(0.65)
    card.chips.move_to([0.65, 1.98, 0])
    return card


def heading(text, color=TEXT, x=0.6, y=2.68, size=34):
    return T(text, size, color).move_to([x, y, 0])


def jar():
    """A pond-water sample on a windowsill, drawn in the same flat cross-section style."""
    frame = RoundedRectangle(width=3.46, height=2.81, corner_radius=0.20,
                             stroke_color="#7095A6", stroke_width=2.7,
                             fill_color="#153143", fill_opacity=1).move_to([-4.70, 0.16, 0])
    window = VGroup(Line([-6.20, -0.69, 0], [-3.20, -0.69, 0], color="#A0B8BB", stroke_width=5),
                    Line([-4.24, -0.66, 0], [-4.24, 1.53, 0], color="#426778", stroke_width=3),
                    Line([-6.41, 0.64, 0], [-3.01, 0.64, 0], color="#426778", stroke_width=3))
    light = region([(-5.66, 1.50), (-5.09, 1.50), (-3.74, -0.66), (-5.54, -0.66)], LIGHT, 0.22)
    glass = RoundedRectangle(width=1.04, height=1.30, corner_radius=0.15,
                             stroke_color=TEXT, stroke_width=3, fill_opacity=0).move_to([-4.95, -0.00, 0])
    lip = Line([-5.54, 0.65, 0], [-4.36, 0.65, 0], stroke_color=TEXT, stroke_width=3.4)
    water = RoundedRectangle(width=0.95, height=0.71, corner_radius=0.10,
                             stroke_width=0, fill_color="#498091", fill_opacity=1).move_to([-4.95, -0.25, 0])
    green = VGroup(*[alga((x, y), ALGAE_COLORS[1 + (i % 3)], 0.50 + 0.15 * (i % 3))
                     for i, (x, y) in enumerate([(-5.22, -0.09), (-5.00, -0.23), (-4.69, -0.11),
                                                 (-5.26, -0.39), (-4.97, -0.45), (-4.64, -0.39)])])
    return VGroup(frame, window, light, water, glass, lip), water, green


# The mapped chain stays attached to the same physical landmarks in the review scenes.
DEPTH_LINK = (SETTLED[3][0], SETTLED[3][1] + 0.16)
LINKS = [
    (GOLD, [(-5.69, 1.70), (-5.10, 1.39), (-4.10, 1.19), (-2.72, 1.18), (-1.22, 0.98), (0.37, 1.04)]),
    (GREEN, [(0.37, 1.04), (1.02, 1.02), (1.68, 0.89), (1.98, 0.48)]),
    (GREY, [(1.98, 0.48), (2.12, -0.42), (2.08, -1.39), DEPTH_LINK]),
    (GREY, [DEPTH_LINK, (2.96, -2.03), (3.43, -1.60), (4.15, -1.18)]),
    (BLUE, [(4.15, -1.18), (4.50, -1.43), (4.79, -1.88), (OYSTER_AT[0], OYSTER_AT[1] + 0.22)]),
]


def trace_segments(first=0, last=5, reverse=False, hold=0.20):
    segments = LINKS[first:last]
    if reverse:
        segments = [(color, list(reversed(points))) for color, points in reversed(segments)]
    return LaggedStart(*[flow(points, color, width=15, length=0.77) for color, points in segments],
                       lag_ratio=1 - hold)


def map_lines(last=5):
    return VGroup(*[ribbon(points, color, 3.8, 0.68) for color, points in LINKS[:last]])


def process_bracket():
    bracket = VMobject(stroke_color=GOLD, stroke_width=2.7, stroke_opacity=0.86)
    bracket.set_points_as_corners([xyz(p) for p in [(-5.95, 1.96), (-5.95, 2.13), (4.44, 2.13), (4.44, 1.96)]])
    name = heading("Eutrophication", GOLD, x=-0.52, y=2.52, size=37)
    effect = caption("Can lead to low oxygen", size=31, color=BLUE, y=-3.32)
    return VGroup(bracket, name, effect)


def summer_bay(*, evacuated=False, spent=True):
    return bay_world(algae="bloom", shadow=True, sunk=1, loss=12, bacteria=True,
                     layers=True, evacuated=evacuated, spent=spent, shed=True)


def shed_bloom(bloom):
    """A thinner surface patch remains after part of the bloom sinks."""
    bloom[0].set_fill("#344D43", 0.55)
    for i in range(3, len(bloom[1]), 4):
        bloom[1][i].set_opacity(0)
    return bloom


def bottom_focus():
    return region([(-0.12, -1.62), (1.18, -1.73), (2.56, -1.92), (3.19, -2.02),
                   (3.26, -2.66), (2.28, -2.70), (0.85, -2.39), (-0.45, -1.76)],
                  "#7795A8", 0.68)


def link_marks():
    return VGroup(*[T("?", 35, GOLD, weight=BOLD).move_to(xyz(p))
                    for p in [(-3.15, 0.54), (2.72, -0.68), (5.66, -1.86)]])


class S00Hook(SpokenScene):
    def construct(self):
        w = bay_world()
        question = heading("Why does deep water lose oxygen?", x=0.52, y=2.69, size=36)
        self.add(w.root)
        self.at("How can fertilizer")
        self.play(FadeIn(question, shift=0.12 * DOWN),
                  LaggedStart(*[Indicate(g, color=GOLD, scale_factor=1.22) for g in w.grains], lag_ratio=0.27),
                  run_time=1.72)
        self.at("deep bay animals")
        self.play(w.fish.animate.shift(0.32 * LEFT + 0.11 * UP),
                  w.crab.animate.shift(0.17 * LEFT + 0.03 * UP),
                  w.basin.animate.set_fill("#102B40"), run_time=2.64)
        self.at("Watch one Chesapeake")
        name = heading("Chesapeake Bay", x=0.52, y=2.69, size=42)
        self.play(swap(question, name), flow(OUTLET + RIVER_MOUTH[1:], "#8DCCDD", width=13),
                  run_time=2.50)
        self.at("answer begins far")
        self.play(Indicate(w.grains, color=GOLD, scale_factor=1.10),
                  w.rain.animate.shift(0.30 * DOWN + 0.08 * LEFT),
                  w.field.animate.set_fill("#A17D4C"), run_time=1.76)
        self.play(w.rain.animate.shift(0.30 * UP + 0.08 * RIGHT), run_time=0.54)
        self.at("surface may look")
        self.play(w.upper.animate.set_fill("#32637A"), run_time=1.54)
        self.at("animals below face")
        self.play(w.upper.animate.set_fill(WATER), w.fish.animate.move_to(xyz(FISH_HOME)),
                  w.crab.animate.move_to(xyz(CRAB_HOME)),
                  w.deep_o2.animate.set_opacity(0.51), w.basin.animate.set_fill(DEEP),
                  w.field.animate.set_fill(FIELD), FadeOut(name), run_time=1.52)
        self.play(w.deep_o2.animate.set_opacity(1), run_time=0.86)
        self.finish()


class S01Title(TitleCard):
    TITLE = "Extra Nutrients, Less Deep Oxygen"
    LESSON = "Big Changes: Dead Zones, Storms and Climate"

    def construct(self):
        w = bay_world()
        self.add(w.root)
        title = fit_text(self.TITLE, max_w=8.40, size=48, min_size=34,
                         font=TITLE_FONT).move_to([0.55, 2.66, 0])
        self.play(FadeIn(title, shift=DOWN * 0.11), run_time=0.47)
        self.wait(0.90)
        self.play(FadeOut(title, shift=0.45 * RIGHT), run_time=0.63)


class S02Nutrients(SpokenScene):
    def construct(self):
        w = bay_world()
        self.add(w.root)
        drift = w.rain.copy().shift(0.29 * UP + 0.09 * RIGHT).set_opacity(0)
        self.add(drift)
        self.at("Rain carries some")
        self.play(drift.animate.shift(0.59 * DOWN + 0.17 * LEFT).set_opacity(0.88),
                  w.field.animate.set_fill("#A17D4C"), grain_stream(RUNOFF), run_time=1.51)
        self.at("into a creek")
        self.play(grain_stream(OUTLET[2:] + RIVER_MOUTH[1:3]), FadeOut(drift),
                  w.field.animate.set_fill(FIELD), run_time=2.16)
        self.at("Fertilizer and manure")
        sources = heading("Fertilizer and manure", GOLD, x=-4.46, y=-0.27, size=28)
        self.play(FadeIn(sources), w.field.animate.set_fill("#AE8954"),
                  Indicate(w.grains, color=GOLD, scale_factor=1.12), run_time=1.06)
        self.at("contain nutrients")
        self.play(grain_stream(RUNOFF + OUTLET[3:] + RIVER_MOUTH[1:], count=10),
                  w.field.animate.set_fill(FIELD), run_time=2.81)
        self.play(FadeOut(sources), run_time=0.35)
        self.finish()


class S03Sources(SpokenScene):
    def construct(self):
        w = bay_world()
        self.add(w.root)
        pipe = [(-4.31, 0.37), (-3.90, 0.47), (-3.68, 0.78), (-3.42, 1.13)]
        air = [(-3.04, 2.65), (-3.15, 2.13), (-3.05, 1.66), SHORE]
        wastewater = heading("Wastewater", GOLD, x=-4.25, y=-0.25, size=29)
        deposition = heading("Air pollution", GOLD, x=-1.19, y=2.52, size=29)
        channel = ribbon(pipe, "#B69D73", 15, 0.81)
        self.at("Wastewater and some")
        self.play(Create(channel), flow(pipe, width=16), run_time=0.66)
        self.play(FadeIn(wastewater), run_time=0.32)
        self.at("some air pollution")
        self.play(flow(air, width=13), run_time=0.68)
        self.play(FadeIn(deposition), run_time=0.30)
        self.at("add nutrients too")
        self.play(grain_stream(pipe + [SHORE, (-1.50, 0.91), (-0.24, 0.77)]),
                  grain_stream(air + RIVER_MOUTH[1:3], count=5), run_time=2.46)
        self.at("Nutrients help growth")
        self.play(FadeOut(wastewater), FadeOut(deposition), FadeOut(channel),
                  grain_stream(RIVER_MOUTH), run_time=1.62)
        self.at("depends on where")
        self.play(grain_stream(OUTLET[3:] + RIVER_MOUTH[1:], count=12), run_time=2.52)
        self.finish()


class S04Green(SpokenScene):
    def construct(self):
        w = bay_world()
        self.add(w.root)
        sample, water, cells = jar()
        self.at("Pond water on")
        self.play(FadeIn(sample, shift=0.19 * UP), run_time=1.10)
        self.at("can turn green")
        self.play(water.animate.set_fill(ALGAE_COLORS[1]),
                  LaggedStart(*[GrowFromCenter(a) for a in cells], lag_ratio=0.28), run_time=2.33)
        self.at("In the bay")
        green = algae_patch()
        first = green.copy().stretch(0.52, 0, about_point=xyz(SHORE))
        self.play(FadeOut(sample), ReplacementTransform(cells, first), run_time=1.02)
        self.at("extra nitrogen and phosphorus")
        title = heading("Nitrogen + phosphorus", GOLD, y=2.47, size=31)
        self.play(grain_stream(OUTLET[3:] + RIVER_MOUTH[1:]), FadeIn(title), run_time=1.48)
        self.at("feed fast growth")
        self.play(Transform(first, green), run_time=1.25)
        self.play(FadeOut(title), run_time=0.28)
        self.finish()


class S05Bloom(SpokenScene):
    def construct(self):
        w = bay_world(algae="sparse")
        self.add(w.root)
        full = algae_patch(dense=True)
        first = full.copy().stretch(0.96, 0, about_point=xyz(SHORE))
        title = heading("Algae bloom", GREEN, x=0.58, y=2.54, size=41)
        self.at("A thick growth")
        self.play(Transform(w.algae, first), run_time=1.13)
        self.at("an algae bloom")
        self.play(FadeIn(title, shift=0.12 * UP), run_time=0.56)
        self.at("More nutrients can support")
        self.play(grain_stream(RIVER_MOUTH), run_time=1.44)
        self.play(Transform(w.algae, full), run_time=2.37)
        self.at("green water can block")
        self.play(Transform(w.light, sunlight(True)),
                  w.grass.animate.set_opacity(0.57), run_time=2.51)
        self.play(FadeOut(title), run_time=0.50)
        self.finish()


class S06Sinking(SpokenScene):
    def construct(self):
        w = bay_world(algae="bloom", shadow=True)
        self.add(w.root)
        cells = VGroup(*[alga(p, GREEN) for p in FALL_START])
        self.add(cells)
        self.at("algae die and sink")
        self.play(Transform(cells, detritus(0.26)),
                  Transform(w.algae, shed_bloom(w.algae.copy())), run_time=2.08)
        self.at("The sinking material")
        self.play(Transform(cells, detritus(0.50)), run_time=2.11, rate_func=linear)
        self.play(Transform(cells, detritus(0.70)),
                  flow([(0.70, 0.30), (1.10, -0.47), (1.44, -1.12), (1.87, -1.73)],
                       GREY, width=18, length=0.89), run_time=2.16, rate_func=linear)
        self.at("Now predict where")
        card = skill_question()
        self.play(FadeIn(card.question), Transform(cells, detritus(0.74)), run_time=0.65)
        self.at("near the surface")
        descent = Transform(cells, detritus(0.92))
        self.play(descent, LaggedStart(*[FadeIn(o) for o in card.chips], lag_ratio=0.62, run_time=1.65),
                  run_time=3.00, rate_func=linear)
        self.finish()


class S07PredictPause(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.add(bay_world(algae="bloom", shadow=True, sunk=0.92, shed=True).root, skill_question())
        self.wait(4.5)


class S08Decomposers(SpokenScene):
    def construct(self):
        w = bay_world(algae="bloom", shadow=True, sunk=0.92, shed=True)
        self.add(w.root)
        card = skill_question()
        self.add(card)
        answer = heading("Deep water runs low", BLUE, y=2.65, size=36)
        self.at("Deep water runs low")
        self.play(w.basin.animate.set_fill("#10273B"), FadeOut(card),
                  run_time=0.40, rate_func=linear)
        self.play(FadeIn(answer), Transform(w.dead, detritus(1)),
                  *[FadeOut(w.oxygen[i]) for i in OXYGEN_LOSS[:2]], run_time=2.49)
        self.at("Bacteria gather on")
        bacteria = colonies()
        colony_path = [(x, y + 0.17) for x, y in SETTLED]
        self.play(LaggedStart(*[FadeIn(c, shift=0.15 * UP) for c in bacteria], lag_ratio=0.33),
                  flow(colony_path, GREY, width=10), FadeOut(answer), run_time=2.50)
        self.at("These decomposers break down")
        title = heading("Decomposers", "#C1C7D1", x=0.74, y=-3.33, size=34)
        focus = bottom_focus().set_z_index(1)
        w.dead.set_z_index(2)
        bacteria.set_z_index(2)
        self.play(FadeIn(title), FadeIn(focus), w.dead[0].animate.scale(0.46), w.dead[1].animate.scale(0.57),
                  run_time=1.72)
        self.at("use dissolved oxygen")
        oxygen_used = OXYGEN_LOSS[2:6]
        halos = VGroup(*[
            Circle(radius=0.31, stroke_color=BLUE, stroke_width=4,
                   fill_color=BLUE, fill_opacity=0.30).move_to(w.oxygen[k])
            for k in oxygen_used
        ])
        self.play(FadeOut(focus), FadeIn(halos), w.basin.animate.set_fill("#19445D"),
                  run_time=0.72)
        self.play(w.basin.animate.set_fill(LOW_OXYGEN_WATER), LaggedStart(*[
            AnimationGroup(Indicate(bacteria[i % len(bacteria)], color="#C9D0DB", scale_factor=1.11),
                           FadeOut(halos[i]),
                           w.oxygen[k].animate.move_to(bacteria[i % len(bacteria)].get_center()).set_opacity(0))
            for i, k in enumerate(oxygen_used)
        ], lag_ratio=0.54), run_time=2.42)
        self.at("algae are food")
        self.play(FadeIn(focus), LaggedStart(*[
            AnimationGroup(FadeOut(w.dead[i]), Indicate(bacteria[i], color="#C9D0DB", scale_factor=1.10))
            for i in range(3)
        ], lag_ratio=0.70), run_time=2.18)
        self.at("not direct oxygen thieves")
        self.play(LaggedStart(*[FadeOut(w.oxygen[k]) for k in OXYGEN_LOSS[6:8]], lag_ratio=0.65),
                  Indicate(bacteria, color="#C9D0DB", scale_factor=1), FadeOut(title),
                  FadeOut(focus), run_time=1.74)
        self.finish()


class S09Rule(SpokenScene):
    def construct(self):
        w = bay_world(algae="bloom", shadow=True, sunk=1, loss=8, bacteria=True, spent=True, shed=True)
        self.add(w.root)
        self.at("Change one ecosystem part")
        self.play(trace_segments(), run_time=4.87)
        self.at("Here nutrients change")
        self.play(trace_segments(0, 1), run_time=0.77)
        self.at("algae decomposition")
        self.play(trace_segments(1, 3),
                  w.upper.animate(rate_func=there_and_back).set_fill("#3E745B"), run_time=1.96)
        self.at("oxygen and animal")
        self.play(trace_segments(3, 4),
                  w.basin.animate(rate_func=there_and_back).set_fill("#225778"), run_time=0.85)
        self.at("and animal habitat")
        self.play(trace_segments(4), Indicate(w.oyster, color=TEXT, scale_factor=1.16), run_time=1.98)
        self.at("Each step changes")
        self.play(trace_segments(), run_time=4.14)
        self.finish()


class S10Layers(SpokenScene):
    def construct(self):
        w = bay_world(algae="bloom", shadow=True, sunk=1, loss=8, bacteria=True, spent=True, shed=True)
        self.add(w.root)
        early_deep = "#17384E"
        w.layers[1].set_fill(early_deep)
        w.layers.set_z_index(1)
        w.light.set_z_index(2)
        w.river.set_z_index(2)
        for obj in (w.deep_o2, w.upper_o2, w.grass, w.algae, w.dead, w.bugs, w.fish, w.crab, w.oyster):
            obj.set_z_index(3)
        self.at("Summer makes the deep")
        halo = Circle(radius=0.74, stroke_width=5, stroke_color=LIGHT, stroke_opacity=0.72).move_to(w.sun)
        self.play(Create(halo), w.upper.animate.set_fill("#397591"), run_time=1.52)
        self.play(FadeOut(halo, scale=1.32), w.upper.animate.set_fill(MIXED_UPPER), run_time=1.76)
        self.at("Fresher river water")
        fresh = heading("Fresher river water", BLUE, y=2.52, size=31)
        salt = heading("Saltier Bay water", TEXT, x=4.07, y=-1.12, size=31).set_z_index(4)
        self.play(GrowFromPoint(w.layers[0], xyz(SHORE)),
                  flow([SHORE, (-1.41, 0.66), (0.95, 0.28), (3.22, 0.16), (6.35, 0.10)], BLUE, 14),
                  FadeIn(fresh, rate_func=squish_rate_func(smooth, 0, 0.30)), run_time=1.40)
        self.at("above saltier bay water")
        self.play(FadeIn(salt), FadeIn(w.layers[1]), Create(w.layers[2]), run_time=1.90)
        self.remove(*w.layers)
        self.add(w.layers)
        self.at("layers mix poorly")
        bent = layer_shapes(0.078).set_z_index(1)
        bent[1].set_fill(early_deep)
        bent[2].set_stroke(MIX_LINE, 7, 1)
        self.play(FadeOut(fresh), FadeOut(salt), Transform(w.layers, bent),
                  flow(thermocline(0.078), BLUE, 15, 0.77),
                  *[w.upper_o2[i].animate.shift(DOWN * (0.42 + 0.03 * (i % 3))) for i in (3, 5, 7, 9, 11)],
                  run_time=1.20)
        flat = layer_shapes().set_z_index(1)
        flat[1].set_fill(early_deep)
        self.play(Transform(w.layers, flat),
                  *[w.upper_o2[i].animate.shift(UP * (0.42 + 0.03 * (i % 3))) for i in (3, 5, 7, 9, 11)],
                  run_time=1.10)
        self.at("Warm water also holds")
        warmth = region([(-1.77, 1.17), (6.57, 1.17), (6.57, -0.10), (-1.86, 0.04)], LIGHT, 0.18)
        warmth.set_z_index(2)
        self.play(FadeIn(warmth), FadeOut(w.oxygen[OXYGEN_LOSS[8]]), run_time=1.48)
        self.play(FadeOut(warmth), w.layers[1].animate.set_fill("#132F43"),
                  FadeOut(w.oxygen[OXYGEN_LOSS[9]]), run_time=1.57)
        self.at("Algae fed by spring")
        new_fall = detritus(0)[2:5].set_z_index(3)
        self.play(FadeIn(new_fall), grain_stream(OUTLET[3:] + RIVER_MOUTH[1:3]), run_time=0.81)
        self.play(Transform(new_fall, detritus(1)[2:5].set_z_index(3)),
                  w.layers[1].animate.set_fill(SUMMER_DEEP),
                  FadeOut(w.oxygen[OXYGEN_LOSS[10]]), run_time=2.79, rate_func=linear)
        self.play(FadeOut(new_fall), Indicate(w.bugs, color="#C9D0DB", scale_factor=1),
                  FadeOut(w.oxygen[OXYGEN_LOSS[11]]), run_time=1.18)
        self.finish()


class S11Animals(SpokenScene):
    def construct(self):
        w = summer_bay()
        self.add(w.root)
        self.at("Fish and crabs often")
        swim = ribbon([FISH_HOME, (3.79, -1.37), (1.98, -0.85), (0.21, -0.16), FISH_REFUGE], TEXT)
        walk = ribbon([CRAB_HOME, (3.36, -2.01), (2.29, -1.97), (0.82, -1.80),
                       (-0.37, -1.10), (-1.10, -0.38), CRAB_REFUGE], TEXT)
        self.play(MoveAlongPath(w.fish, swim, rate_func=smooth),
                  MoveAlongPath(w.crab, walk, rate_func=linear), run_time=3.68)
        self.at("Adult oysters are fixed")
        label = heading("Adult oyster", TEXT, x=OYSTER_AT[0], y=OYSTER_AT[1] + 1.09, size=30)
        oyster_focus = Ellipse(width=2.05, height=0.62, stroke_width=0, fill_color="#7192AB",
                               fill_opacity=0.68).rotate(0.36).move_to(xyz(OYSTER_AT) + 0.38 * UP).set_z_index(2)
        w.oyster.set_z_index(3)
        hinge = oyster_hinge()
        self.play(FadeIn(oyster_focus), w.oyster.animate.scale(1.95, about_point=hinge), run_time=1.00)
        self.play(FadeIn(label), run_time=0.48)
        self.at("Animals that cannot leave")
        closed = oyster(closed=True, dim=True).set_z_index(3)
        closed_large = closed.copy().scale(1.95, about_point=hinge)
        self.play(Transform(w.oyster, closed_large),
                  oyster_focus.animate.set_fill("#3B5065", 0.62), run_time=1.51)
        self.play(Transform(w.oyster, closed), FadeOut(oyster_focus), FadeOut(label), run_time=1.32)
        self.at("Bacteria still live there")
        focus = bottom_focus().set_z_index(1)
        w.bugs.set_z_index(2)
        w.dead.set_z_index(2)
        self.play(FadeIn(focus), FadeOut(w.dead[0]),
                  LaggedStart(*[Indicate(b, color="#D5DAE2", scale_factor=1.10) for b in w.bugs], lag_ratio=0.34),
                  run_time=1.43)
        self.play(FadeOut(focus), run_time=0.87)
        self.at("Low oxygen shrinks")
        refuge = region([SHORE, (6.57, 1.18), (6.57, -0.29), (-1.97, -0.29), BOTTOM[1]], "#72ACC7", 0.42)
        refuge.set_z_index(1)
        for obj in (w.algae, w.upper_o2, w.fish, w.crab, w.bugs):
            obj.set_z_index(2)
        self.play(FadeIn(refuge), run_time=1.50)
        self.play(FadeOut(refuge), run_time=1.71)
        self.finish()


class S12Eutrophication(SpokenScene):
    def construct(self):
        w = summer_bay(evacuated=True)
        self.add(w.root)
        bracket = process_bracket()
        self.at("This process is")
        self.play(trace_segments(2, 4, reverse=True), run_time=0.82)
        self.at("is eutrophication")
        self.play(Create(bracket[0]), FadeIn(bracket[1]), trace_segments(0, 2, reverse=True),
                  run_time=2.06)
        self.at("Extra nutrients feed")
        self.play(trace_segments(0, 2), run_time=2.40)
        self.at("which can lead")
        self.play(trace_segments(2, 4), FadeIn(bracket[2]), run_time=2.26)
        self.at("Fertilizer does not take")
        self.play(trace_segments(0, 4), run_time=2.47)
        self.finish()


class S13Connections(SpokenScene):
    def construct(self):
        w = summer_bay(evacuated=True)
        bracket = process_bracket()
        self.add(w.root, bracket)
        self.at("The effects travel")
        self.play(trace_segments(0, 4), run_time=3.16)
        self.at("word names the nutrient")
        self.play(trace_segments(0, 4), run_time=2.50)
        self.at("not every patch")
        patch = VGroup(*[alga(p, GREEN, 0.91) for p in [(5.20, 0.98), (5.48, 1.02), (5.76, 0.97)]])
        self.play(FadeIn(patch), run_time=0.39)
        self.play(patch.animate.set_opacity(0.16), run_time=0.87)
        self.play(FadeOut(patch), FadeOut(bracket), run_time=0.70)
        self.finish()


class S14Model(SpokenScene):
    def construct(self):
        w = summer_bay(evacuated=True)
        self.add(w.root)
        lines = map_lines()
        self.at("A useful model")
        self.play(Create(lines[0]), trace_segments(0, 1), run_time=2.45)
        self.at("each connected part")
        self.play(LaggedStart(*[Create(line) for line in lines[1:]], lag_ratio=0.55),
                  trace_segments(1), w.layers[1].animate(rate_func=there_and_back).set_fill("#244861"),
                  run_time=2.92)
        self.at("what could weaken")
        marks = link_marks()
        self.play(GrowFromCenter(marks[0]), flow(LINKS[0][1], GOLD, width=11), run_time=0.86)
        self.at("strengthen or interrupt")
        self.play(GrowFromCenter(marks[1]), flow(LINKS[2][1], GREY, width=11), run_time=0.80)
        self.at("interrupt the path")
        self.play(GrowFromCenter(marks[2]), flow(LINKS[4][1], BLUE, width=11), run_time=0.95)
        self.finish()


class S15Evidence(SpokenScene):
    def construct(self):
        w = summer_bay(evacuated=True)
        lines, marks = map_lines(), link_marks()
        self.add(w.root, lines, marks)
        self.at("That makes the model")
        self.play(trace_segments(), run_time=4.76)
        self.at("Evidence can test")
        checks = VGroup(*[T("✓", 35, GOLD).move_to(m) for m in marks[:2]])
        self.play(trace_segments(0, 2), swap(marks[0], checks[0]), run_time=1.03)
        self.at("each link instead")
        self.play(trace_segments(2, 4), swap(marks[1], checks[1]), run_time=1.34)
        self.at("only the first and last")
        self.play(trace_segments(4), Indicate(marks[2], color=GOLD, scale_factor=1.13), run_time=0.98)
        self.at("and last", lead=-0.32)
        self.play(FadeOut(VGroup(w.root, lines, checks, marks[2])), run_time=0.74)
        self.finish()


class S16End(EndCard):
    LINE = "Change one ecosystem part, and effects can spread through the system."
