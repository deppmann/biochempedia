"""Why Growth Bends — a Chesapeake creek and its population model.

COLOR MAP
  TEAL  population (crabs, count, computed curves)
  GOLD  food and carrying capacity
  GREEN shelter
  RED   predators and disease
  COLD  cold water
  GREY  graph axes and supporting structure
"""
from bp_parts import *
from bp_style import EndCard

CRAB = TEAL
COLD = "#86CFE8"
WATER = "#143C50"
SURFACE = "#23566B"
SAND = "#9B7550"
SILT = "#765440"
GRAPH = "#27374B"
AREA = "#247382"

LEFT_BANK, SPLIT_BANK, RIGHT_BANK = -6.55, -1.04, 6.55
BED, SURFACE_Y = -2.12, 2.76
N0, K, R = 1, 6, np.log(2)
J_END, T_END = 3, 8

MODEL_SITES = [
    (-3.54, -0.25), (-4.66, 0.18), (-2.11, -0.68), (-5.80, -0.72),
    (-4.90, -0.85), (-2.35, 0.40), (-3.68, 0.50), (-3.20, -1.05),
]
OPEN_SITES = [(-4.96, 0.2), (-2.44, -0.72), (0.86, -0.18), (3.93, -0.98)]
HOOK_SITES = [*OPEN_SITES[:2], (.51, -.18), OPEN_SITES[3]] + [(3.28, 0.45), (1.98, -1.04)]
GATHERED_SITES = [(-3.59, 0.18), (-1.99, -0.75), (-0.35, 0.55), (1.03, -0.85),
                  (2.81, 0.31), (3.12, -0.88)]
PREDICT_SITES = [(-3.77, -.49), (-4.72, .13), (-2.67, -.61), (-5.92, -.79),
                 (-4.56, -.92), (-2.62, .31), (-3.44, .56), (-3.33, -1.15)]
WALKED_SITES = [(-4.52, -.34), (-5.13, .45), (-1.75, -.57), (-5.59, -1.05),
                (-3.94, -.99), (-2.42, .37), (-3.14, .49), (-2.46, -1.28)]
CROWDED_SITES = [(-3.70, -0.50), (-4.66, 0.16), (-1.67, -0.65), (-5.78, -0.82),
                 (-4.82, -0.92), (-2.10, 0.59), (-3.02, 0.72), (-3.24, -1.01)]
TIGHT_SITES = [(-3.10, -.39), (-4.11, .20), (-2.20, -.78), (-5.09, -.79), (-5.17, -.18),
               (-2.05, .45), (-3.18, .80), (-2.54, -1.48)]
SURVIVOR_SITE = (-1.57, -.11)
AFTER_CROWDING = [(-3.20, -.87), *TIGHT_SITES[1:4], (-4.30, -.85), *TIGHT_SITES[5:], SURVIVOR_SITE]
AFTER_BALANCE = [(-4.24, -.51), *MODEL_SITES[1:5], (-1.92, .47)]
FOOD_SITES = [(-4.18, -1.52), (-3.68, -1.66), (-3.25, -1.48), (-2.82, -1.72),
              (-2.25, -1.43), (-1.73, -1.70), (-3.75, -1.24), (-4.49, -1.70)]


def p(x, y):
    return np.array([x, y, 0.0])


def exponential(t):
    """Each one-step interval doubles the model's population."""
    return N0 * np.exp(R * t)


def logistic(t):
    """Closed-form solution of the lesson's dN/dt = rN(1 − N/K)."""
    return K / (1 + (K / N0 - 1) * np.exp(-R * t))


def plate(left, right, bottom, top, color, opacity=1):
    return Rectangle(width=right-left, height=top-bottom, stroke_width=0,
                     fill_color=color, fill_opacity=opacity).move_to(p((left+right)/2, (bottom+top)/2))


def crab(size=1):
    shell = Ellipse(width=.61, height=.34, stroke_color="#81DADE", stroke_width=2,
                    fill_color=CRAB, fill_opacity=1)
    legs = VGroup()
    claws = VGroup()
    for side in (-1, 1):
        for i in range(3):
            x, y = side * (.14 + .075*i), -.09 + .032*i
            legs.add(VMobject(color=CRAB, stroke_width=2.6).set_points_as_corners([
                p(x, y), p(x + side*.10, y-.07), p(x + side*.17, y-.14)]))
        claws.add(Line(p(side*.23, .04), p(side*.39, .15), color=CRAB, stroke_width=3))
        claws.add(Arc(radius=.116, start_angle=-.35 if side == 1 else 1.30, angle=4.54,
                      stroke_width=5.2, color=CRAB).move_arc_center_to(p(side*.42, .21)))
    eyes = VGroup(*[Dot(p(x, .105), radius=.034, color=WATER) for x in (-.115, .115)])
    return VGroup(legs, claws, shell, eyes).scale(size)


def set_crab_opacity(animal, opacity):
    legs, claws, shell, eyes = animal
    for outline in (legs, claws):
        outline.set_stroke(opacity=opacity).set_fill(opacity=0)
    for solid in (shell, eyes):
        solid.set_stroke(opacity=opacity).set_fill(opacity=opacity)
    return animal


def blade(x, height, lean, color):
    root = p(x, BED-.06)
    tip = root + p(lean, height)
    a = CubicBezier(root + LEFT*.04, root + p(-.09, height*.36),
                    tip + p(-lean*.65, -height*.22), tip)
    b = CubicBezier(tip, tip + p(-lean*.30, -height*.36),
                    root + p(.12, height*.29), root + RIGHT*.04)
    return VMobject(stroke_width=0, fill_color=color, fill_opacity=1).set_points(
        np.vstack((a.points, b.points))
    ).close_path()


def grass_at(x, scale=1):
    blades = [(-.38, 1.44, -.62), (-.28, 1.17, -.28), (-.21, 1.98, -.34),
              (-.10, 1.53, -.11), (0, 2.34, .16), (.12, 1.68, .38),
              (.22, 2.02, .55), (.27, 1.24, .58), (.33, .84, .65)]
    return VGroup(*[blade(x+dx, scale*h, scale*lean, GREEN if i % 3 else "#4C8D60")
                    for i, (dx, h, lean) in enumerate(blades)])


def flow(right, phase=0, behind_choices=False):
    """Short current streaks. A phase change shows water passing through the section."""
    starts = [(-6.02, 1.72, .69), (-4.77, 2.53, 1.15), (-3.24, 2.55, 1.14),
              (-5.74, .42, .61), (-3.19, .12, .62),
              (-.51, 1.82, 1.11), (1.23, 1.25, .88), (2.89, 1.24, 1.34),
              (4.77, 1.54, .84), (0.13, .30, 1.02), (2.41, -.32, .75), (4.86, .58, .84)]
    return VGroup(*[
        CubicBezier(p(x+phase, y), p(x+length*.32+phase, y+.09),
                    p(x+length*.67+phase, y-.085), p(x+length+phase, y+.009))
        .set_stroke(COLD, 2.5, opacity=.43 if y > 1 else .28)
        for x, y, length in starts
        if x+length+.48 < right
        and (right != SPLIT_BANK or y != 1.72)
        and (not behind_choices or y < 1)
    ])


def creek(sites=(), split=False, phase=0, plentiful=False, behind_choices=False):
    """Rebuild the same creek. The graph covers its eastern reach in split views."""
    right = SPLIT_BANK if split else RIGHT_BANK
    water = plate(LEFT_BANK, right, -3.10, SURFACE_Y, WATER)
    surface = plate(LEFT_BANK, right, 2.52, SURFACE_Y, SURFACE)
    shore = Line(p(LEFT_BANK, 2.71), p(right, 2.71), color=COLD,
                 stroke_width=2.6, stroke_opacity=.65)
    silt = plate(LEFT_BANK, right, -3.10, BED+.02, SILT)
    sand = Polygon(p(LEFT_BANK, BED), p(right, BED), p(right, -2.64),
                   p(LEFT_BANK+(right-LEFT_BANK)*.63, -2.69), p(LEFT_BANK, -2.53),
                   stroke_width=0, fill_color=SAND, fill_opacity=1)
    strata = VGroup(*[
        Line(p(x, y), p(x+w, y+.018), color="#CE9F68", stroke_width=2.2, stroke_opacity=.62)
        for x, y, w in [(-6.12, -2.35, .73), (-4.65, -2.49, .53), (-3.39, -2.36, .96),
                        (-2.01, -2.43, .56), (-.17, -2.45, 1.30), (1.46, -2.33, 1.13),
                        (3.11, -2.54, .8), (4.66, -2.36, 1.18)] if x+w+.04 < right
    ])
    current = flow(right, phase, behind_choices)
    shelter = grass_at(-5.48)
    food_positions = list(FOOD_SITES)
    if plentiful:
        food_positions += [(-4.76, -1.42), (-2.63, -1.25), (-2.03, -1.98)]
    if not split:
        shelter.add(grass_at(4.99, 1.07))
        food_positions += [(2.46, -1.72), (2.97, -1.55), (3.51, -1.77), (4.03, -1.58), (4.51, -1.91)]
    food = VGroup(*[Dot(p(x, y), radius=.087 if i % 3 else .108, color=GOLD,
                       stroke_color="#F2CF73", stroke_width=1.2)
                    for i, (x, y) in enumerate(food_positions)])
    crabs = VGroup(*[crab().move_to(p(*site)) for site in sites])
    world = VGroup(water, surface, shore, current, silt, sand, strata, shelter, food, crabs)
    world.current, world.shelter, world.food, world.crabs = current, shelter, food, crabs
    return world


def population_readout(n, split=False):
    return Readout([("population", n.get_value, "{:2.0f}", CRAB)],
                   at=p(-3.79 if split else 4.24, 2.10), widest=[10], size=29,
                   color=CRAB, pad=.29)


def population_sites(crabs, sites):
    return [animal.animate.move_to(p(*site)) for animal, site in zip(crabs, sites)]


def creek_name():
    return T("Chesapeake creek", 29)


def creek_scope():
    return scope_tag("schematic", size=28, color=TEXT)


def cold_water():
    return VGroup(
        plate(5.91, 6.55, BED+.04, 2.52, COLD, .43),
        plate(6.23, 6.55, BED+.04, 2.52, COLD, .29),
    )


def challenge(kind, start, end):
    line = Arrow(p(*start), p(*end), color=RED, stroke_width=10, buff=0,
                 tip_length=.36, max_tip_length_to_length_ratio=.22)
    tag = T(kind, 28, RED)
    tag.next_to(line.get_start(), UP, buff=.16)
    return VGroup(line, tag)


def split_scope():
    return creek_scope().move_to(p(-3.82, -3.45))


def model_plot():
    """Axes and all landmarks stay fixed as successive scenes change the same graph."""
    return Plot(box=(.14, 6.35, -2.06, 2.06), xr=(0, T_END), yr=(0, 9),
                yticks=[3, 6], xlabel="time", ylabel="population size",
                color=TEXT, size=28, label_size=28, stroke=2.6)


def chart_plate():
    return plate(-.94, RIGHT_BANK, -3.10, SURFACE_Y, GRAPH)


def model_scope():
    return scope_tag("computed model", size=28, color=TEXT)


def chart_fill(plot, fn, end, opacity=.74):
    if end < .001:
        return VMobject()
    pts = [plot.pt(t, fn(t)) for t in np.linspace(0, end, 100)]
    return Polygon(plot.pt(0, 0), *pts, plot.pt(end, 0), stroke_width=0,
                   fill_color=AREA, fill_opacity=opacity)


def capacity(plot):
    guide = plot.hline(K, color=GOLD)
    label = T("carrying capacity", 29, GOLD).move_to(p(4.72, 2.43))
    return guide, label


def chart_state(fn, end):
    plot = model_plot()
    return plot, chart_fill(plot, fn, end), plot.curve(fn, x1=end, color=CRAB, width=7)


def prediction_card():
    card = question_card("What makes the curve bend?", ["resources gone", "limits strengthen sooner"],
                         y=3.30, size=34, chip_size=28, chips_at=p(-3.81, 1.77))
    plate_mob = plate(-5.20, 4.19, 2.86, 3.72, GRAPH)
    card.header = VGroup(plate_mob, card.question)
    card.remove(card.question)
    card.add(card.header)
    return card


def prediction_backdrop(sites, phase):
    plot, area, curve = chart_state(exponential, J_END)
    dot = plot.dot(lambda: J_END, lambda: exponential(J_END))
    world = creek(sites, split=True, plentiful=True, phase=phase, behind_choices=True)
    objects = VGroup(world, chart_plate(), area, plot, curve, dot, split_scope(), model_scope())
    return objects, world, plot, curve


def balance_icons(center):
    birth = VGroup(crab(1.10), T("+", 38, CRAB)).arrange(RIGHT, buff=.12)
    death = VGroup(set_crab_opacity(crab(1.10), .67), T("−", 38, RED)).arrange(RIGHT, buff=.12)
    birth.move_to(center+LEFT*1.04)
    death.move_to(center+RIGHT*1.04)
    return birth, death


def animate_balance_opacity(icon, opacity):
    target = icon.copy()
    animal, sign = target
    set_crab_opacity(animal, opacity)
    sign.set_fill(opacity=opacity)
    return Transform(icon, target)


def chart_cursor(plot, t):
    """A time band ties the dot to its current horizontal position."""
    def band():
        x = plot.pt(t.get_value(), 0)[0]
        left, right = max(plot.x0, x-.23), min(plot.x1, x+.23)
        return plate(left, right, plot.y0, plot.pt(0, 7.7)[1], TEXT, .25)
    return always_redraw(band)


def crowd_sharing(world):
    food = world.food[6].get_center()
    shelter_arrow = "#C6EEA6"
    return VGroup(
        Arrow(p(-3.43, -.80), food+UP*.11, buff=.06, color=GOLD, stroke_width=4),
        Arrow(p(-4.30, -.66), food+UP*.11, buff=.06, color=GOLD, stroke_width=4),
        Arrow(p(-4.08, -.18), p(-4.91, -.43), buff=.04, color=shelter_arrow, stroke_width=5),
        Arrow(p(-3.98, -1.03), p(-4.48, -1.40), buff=.04, color=shelter_arrow, stroke_width=5),
    )


class S01Hook(SpokenScene):
    def construct(self):
        world = creek(OPEN_SITES)
        question = T("Why does growth bend?", 39, TEXT, weight=BOLD).move_to(p(-.4, 3.30))
        name = creek_name().move_to(p(-4.94, 3.29))
        n = ValueTracker(len(OPEN_SITES))
        count = population_readout(n)
        self.add(world, creek_scope())
        self.at("Why does fast")
        self.play(FadeIn(question, shift=UP*.12), run_time=.78)
        self.at("growth bend")
        self.play(world.crabs[1].animate.shift(RIGHT*.42+UP*.12),
                  world.crabs[2].animate.shift(LEFT*.45), run_time=2.35)

        self.at("Watch a Chesapeake")
        self.play(question.animate.scale(.76).move_to(p(3.34, 3.29)), run_time=.85)
        self.play(FadeIn(name), FadeIn(count), run_time=.65)

        self.at("blue crab population")
        newcomer = crab().move_to(p(*HOOK_SITES[4]))
        self.play(FadeIn(newcomer, shift=LEFT*.62), n.animate.set_value(5),
                  world.crabs[1].animate.move_to(p(*HOOK_SITES[1])),
                  world.crabs[2].animate.move_to(p(*HOOK_SITES[2])), run_time=2.55)

        self.at("The water keeps")
        self.play(Transform(world.current, flow(RIGHT_BANK, .41)), run_time=1.75, rate_func=linear)

        self.at("food and hiding")
        self.play(world.food.animate.shift(p(.06, .05)), rate_func=there_and_back, run_time=.57)
        self.play(world.shelter.animate.shift(RIGHT*.06),
                  rate_func=there_and_back, run_time=1.54)

        pred = challenge("predators", (5.61, .43), (3.67, -.28))
        disease = challenge("disease", (-5.54, 1.03), (-3.47, .20))
        self.at("Predators and disease")
        self.play(GrowArrow(pred[0]), FadeIn(pred[1]), run_time=.87)
        self.play(GrowArrow(disease[0]), FadeIn(disease[1]), run_time=1.06)
        self.play(pred[0].animate.shift(LEFT*.54+DOWN*.22),
                  disease[0].animate.shift(RIGHT*.47+DOWN*.23), run_time=.88)

        self.at("Something in this")
        last = crab().move_to(p(*HOOK_SITES[5]))
        self.play(FadeIn(last, shift=LEFT*.56), n.animate.set_value(6), run_time=2.24)
        self.play(FadeOut(VGroup(question, name, count, pred, disease)), run_time=.60)
        self.finish()


class S02Title(TitleCard):
    LESSON = "Populations and Carrying Capacity"
    TITLE = "Why Growth Bends"

    def construct(self):
        world = creek(HOOK_SITES, phase=.41)
        dim = plate(LEFT_BANK, RIGHT_BANK, -3.10, SURFACE_Y, BG, .85)
        lesson = T(self.LESSON, 29, TEXT)
        title = T(self.TITLE, 56, TEXT, font=TITLE_FONT)
        rule = Line(LEFT*1.05, RIGHT*1.05, color=GOLD, stroke_width=3)
        card = VGroup(lesson, title, rule).arrange(DOWN, buff=.31)
        self.add(world, dim)
        self.play(FadeIn(card), run_time=.48)
        self.play(Transform(world.current, flow(RIGHT_BANK, 0)), run_time=.96)
        self.play(FadeOut(card), run_time=.56)


class S03Population(SpokenScene):
    def construct(self):
        world = creek(HOOK_SITES)
        self.add(world, creek_scope())
        boundary = RoundedRectangle(width=9.13, height=2.06, corner_radius=.32,
                                    color=CRAB, stroke_width=3.5).move_to(p(-.83, -.17))
        label = T("population", 32, CRAB).move_to(p(-.83, 1.26))
        start = [(-4.63, .18), (-2.19, -.72), (.58, -.18), (3.79, -1.0), (3.18, .45), (1.60, -1.04)]
        self.at("A population is")
        self.play(*population_sites(world.crabs, start), run_time=2.95)
        self.at("living in the same")
        self.play(Create(boundary), *population_sites(world.crabs, GATHERED_SITES), run_time=2.62)

        self.at("Teal crab symbols")
        self.play(FadeIn(label), boundary.animate.set_stroke(width=5), run_time=1.05)
        self.play(boundary.animate.set_stroke(width=3.5), run_time=.69)

        legend = VGroup(*[T(s, 28, color) for s, color in [
            ("population", CRAB), ("food", GOLD), ("shelter", GREEN),
            ("living challenges", RED), ("cold water", COLD),
        ]]).arrange(RIGHT, buff=.59).move_to(p(-.30, 3.24))
        self.at("Gold food and")
        self.play(world.food.animate.shift(UP*.21), FadeIn(legend[0]), run_time=.70)
        self.play(FadeIn(legend[1]), run_time=.55)
        self.play(world.shelter.animate.shift(UP*.08), FadeIn(legend[2]), run_time=1.22)

        self.at("Red arrows show")
        pred = challenge("predators", (5.88, .46), (3.84, .24))
        disease = challenge("disease", (-5.68, .38), (-4.35, .12))
        disease[1].move_to(p(-5.54, 1.18))
        pred[1].move_to(p(5.65, 1.14))
        self.play(GrowArrow(pred[0]), FadeIn(legend[3]), run_time=1.18)
        self.play(GrowArrow(disease[0]), run_time=1.06)
        self.at("such as predators")
        self.play(FadeIn(pred[1]), run_time=.56)
        self.play(FadeIn(disease[1]), run_time=.61)

        self.at("A pale blue")
        cold = cold_water()
        self.play(FadeOut(pred[1]), FadeOut(disease[1]), run_time=.34)
        self.play(FadeIn(cold, shift=LEFT*.39), run_time=1.05)
        self.play(FadeIn(legend[4]), run_time=.62)
        self.play(cold.animate.shift(LEFT*.45), run_time=1.35)

        self.at("Together these living")
        self.play(FadeOut(label), run_time=.46)
        self.play(pred[0].animate.shift(LEFT*.21), disease[0].animate.shift(RIGHT*.22),
                  cold.animate.shift(LEFT*.16), world.food.animate.shift(UP*.15),
                  boundary.animate.set_stroke(width=5), run_time=2.24)
        self.finish()


class S04Exponential(SpokenScene):
    def construct(self):
        world = creek(MODEL_SITES[:1], plentiful=True, split=True)
        plot = model_plot()
        plate_mob = chart_plate()
        t = ValueTracker(0)
        n = ValueTracker(N0)
        ro = population_readout(n, split=True)
        live = plot.live_curve(exponential, t, color=CRAB, width=7)
        area = always_redraw(lambda: chart_fill(plot, exponential, t.get_value()))
        dot = plot.dot(t.get_value, lambda: exponential(t.get_value()))
        rule = T("×2 each step", 34, CRAB, weight=BOLD).move_to(p(3.53, 3.27))

        self.add(world, split_scope())
        self.at("Start with a small")
        self.play(FadeIn(ro), run_time=.63)
        self.play(FadeIn(plate_mob), Create(plot.axes), run_time=1.20)
        self.play(FadeIn(VGroup(plot.ticks, plot.tick_labels, plot.xlabel, plot.ylabel)), run_time=.72)
        self.add(area)
        area.set_z_index(.1)
        plot.set_z_index(.2)
        live.set_z_index(.3)
        dot.set_z_index(.4)
        self.add(live, dot)

        self.at("The population increases")
        self.play(FadeIn(rule), run_time=.58)
        for step, stopping_time in [(1, 1.50), (2, 2.04), (3, 2.22)]:
            if step == 2:
                self.at("so the number added")
            elif step == 3:
                self.at("That pattern is")
            prev, new = 2 ** (step-1), 2**step
            arrivals = [crab().move_to(p(*site)) for site in MODEL_SITES[prev:new]]
            ghosts = [FadeIn(animal, shift=UP*.28) for animal in arrivals]
            self.play(t.animate.set_value(step), n.animate.set_value(new),
                      LaggedStart(*ghosts, lag_ratio=.28), run_time=stopping_time, rate_func=linear)

        self.at("Its computed curve")
        growth = T("exponential growth", 34, CRAB, weight=BOLD).move_to(p(3.53, 3.27))
        self.play(swap(rule, growth), run_time=1.0)
        trace = plot.curve(exponential, x1=J_END, color=TEXT, width=5, opacity=.67).set_z_index(.35)
        self.play(ShowPassingFlash(trace, time_width=.40), run_time=1.92)
        self.at("This model is")
        self.play(FadeIn(model_scope()), run_time=.58)
        # Align the progressively higher computed points with their times.
        guides = VGroup(*[Line(plot.pt(i, 0), plot.pt(i, exponential(i)), color=TEXT,
                               stroke_width=6, stroke_opacity=.25).set_z_index(.18) for i in (1, 2, 3)])
        self.play(LaggedStart(*[Create(g) for g in guides], lag_ratio=.42), run_time=2.03)
        self.play(FadeOut(guides), FadeOut(growth), FadeOut(ro), run_time=.72)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        objects, world, _, _ = prediction_backdrop(MODEL_SITES, 0)
        card = prediction_card()
        self.add(objects)

        self.at("Now predict what")
        self.play(FadeIn(card.header), run_time=.74)
        self.play(Transform(world.current, flow(SPLIT_BANK, .30, behind_choices=True)), run_time=1.80)
        self.at("Must the food")
        self.play(FadeIn(card.chips[0]), run_time=.82)
        self.play(world.shelter.animate.shift(RIGHT*.07), rate_func=there_and_back, run_time=1.50)
        self.at("Or can crowding")
        self.play(FadeIn(card.chips[1]), run_time=.78)
        self.play(*population_sites(world.crabs, PREDICT_SITES), run_time=2.53)
        self.at("Keep your answer")
        self.at("the creek continues")
        self.play(Transform(world.current, flow(SPLIT_BANK, .43, behind_choices=True)),
                  *population_sites(world.crabs, WALKED_SITES), run_time=2.38, rate_func=linear)
        self.finish()


class S06Pause(PredictPause):
    def construct(self):
        objects, _, _, _ = prediction_backdrop(WALKED_SITES, .43)
        self.add(objects, prediction_card())
        self.wait(self.narration_s)


class S07Crowding(SpokenScene):
    def construct(self):
        world = creek(WALKED_SITES, plentiful=True, phase=.43)
        n = ValueTracker(8)
        count = population_readout(n)
        self.add(world, creek_scope())

        self.at("Crowding means more")
        self.play(*population_sites(world.crabs, TIGHT_SITES), run_time=3.46)

        target = world.food[6].get_center()
        share_left, share_right = world.crabs[4], world.crabs[0]
        self.at("Competition grows")
        self.play(share_left.animate.move_to(target+p(-.55, .39)),
                  share_right.animate.move_to(target+p(.55, .37)), run_time=1.43)

        self.at("Disease may spread")
        ring = Circle(radius=.62, color=RED, stroke_width=9).move_to(share_left)
        self.play(Create(ring), run_time=.42)
        self.play(ring.animate.move_to(share_right), run_time=1.18)
        self.play(FadeOut(ring), run_time=.40)

        self.at("predators may find")
        pred = challenge("predators", (2.57, 1.59), (-1.47, .55))
        search = Polygon(p(2.57, 1.59), p(-.30, 1.18), p(-3.08, -.45), p(-1.29, -1.32),
                         stroke_width=0, fill_color=RED, fill_opacity=.33)
        self.play(GrowArrow(pred[0]), FadeIn(search), run_time=.66)
        self.play(FadeIn(pred[1]), VGroup(search, pred[0]).animate.shift(LEFT*1.14+DOWN*.37),
                  run_time=1.68)

        self.at("Fewer young survive")
        young = VGroup(crab(.90).move_to(p(3.10, -.67)),
                       crab(.90).move_to(p(1.74, .16)))
        self.play(FadeOut(VGroup(pred, search)), FadeIn(young, shift=UP*.32), run_time=.83)
        self.play(FadeOut(young[1], shift=DOWN*.52), run_time=1.26)

        self.at("The population can still")
        self.play(FadeIn(count), run_time=.53)
        self.play(young[0].animate.move_to(p(1.05, -.59)), run_time=1.59, rate_func=linear)
        slows = VGroup(plate(2.17, 6.31, 2.85, 3.70, GRAPH),
                       T("growth slows", 35, CRAB, weight=BOLD).move_to(p(4.24, 3.28)))
        self.at("growth slows")
        self.play(FadeIn(slows), run_time=.47)
        self.play(young[0].animate.move_to(p(*SURVIVOR_SITE)), n.animate.set_value(9),
                  run_time=1.55, rate_func=linear)
        self.finish()


class S08Capacity(SpokenScene):
    def construct(self):
        plot, area, curve = chart_state(exponential, J_END)
        world = creek(AFTER_CROWDING, plentiful=True, split=True, phase=.43)
        guide, label = capacity(plot)
        back = creek(AFTER_CROWDING, plentiful=True, phase=.43).set_z_index(-2)
        board = chart_plate().set_z_index(-.5)
        self.add(back)

        self.at("In the simplest")
        self.play(FadeIn(board), run_time=.61)
        self.remove(back)
        self.add(world.set_z_index(-1), split_scope(), model_scope())
        self.play(FadeIn(VGroup(area, plot, curve)), run_time=1.53)
        self.at("that slowing turns")
        # Blend two exact solutions at the same times. Extend the domain during the morph.
        morph = ValueTracker(0)
        def blended(t):
            a = morph.get_value()
            return (1-a) * exponential(t) + a * logistic(t)
        # The extended portion uses the limited-growth equation, once the visible J has bent.
        self.remove(area, curve)
        changing_fill = always_redraw(lambda: chart_fill(plot, blended, J_END))
        changing_line = always_redraw(lambda: plot.curve(blended, x1=J_END, color=CRAB, width=7))
        self.add(changing_fill.set_z_index(-.1), changing_line)
        self.play(morph.animate.set_value(1), run_time=2.52)
        self.remove(changing_fill, changing_line)
        t = ValueTracker(J_END)
        live_area = always_redraw(lambda: chart_fill(plot, logistic, t.get_value())).set_z_index(-.1)
        live_curve = plot.live_curve(logistic, t, color=CRAB, width=7)
        dot = plot.dot(t.get_value, lambda: logistic(t.get_value()))
        self.add(live_area, live_curve)

        self.at("The computed line")
        self.play(Create(guide), run_time=.70)
        self.add(dot)
        self.play(t.animate.set_value(4.34), FadeIn(label), run_time=2.85, rate_func=linear)

        definition = T("Largest population\nsupported over time", 30, GOLD, line_spacing=.88).move_to(p(-3.84, 1.75))
        self.at("Carrying capacity is")
        self.play(FadeIn(definition), t.animate.set_value(5.54), run_time=4.15, rate_func=linear)

        self.at("with its resources")
        self.play(t.animate.set_value(6.40), world.food.animate.shift(UP*.17),
                  run_time=2.72, rate_func=linear)
        self.at("It is a level")
        self.play(FadeOut(definition), t.animate.set_value(T_END), run_time=3.36, rate_func=linear)
        self.play(FadeOut(dot), run_time=.38)
        self.finish()


class S09ReadCurve(SpokenScene):
    def construct(self):
        plot, area, curve = chart_state(logistic, T_END)
        guide, label = capacity(plot)
        world = creek([], split=True, plentiful=True)
        t = ValueTracker(0)
        trace = plot.live_curve(logistic, t, color=CRAB, width=8)
        dot = plot.dot(t.get_value, lambda: logistic(t.get_value()), radius=.134)
        self.add(world, chart_plate(), area.copy().set_fill(opacity=.37), plot, guide, label,
                 curve.copy().set_stroke(opacity=.51), split_scope(), model_scope())
        live_fill = always_redraw(lambda: chart_fill(plot, logistic, t.get_value(), opacity=.42))
        # Axes and reference guide remain on top of the progress fill.
        live_fill.set_z_index(.1)
        for item in (plot, guide, label, trace, dot):
            item.set_z_index(.2)
        cursor = chart_cursor(plot, t).set_z_index(.16)
        self.add(live_fill, cursor, trace, dot)
        initial = T("initial", 35, CRAB, weight=BOLD).move_to(p(-3.80, 2.07))
        faster = T("faster", 35, CRAB, weight=BOLD).move_to(initial)
        slowing = T("slowing", 35, CRAB, weight=BOLD).move_to(initial)
        animals = VGroup(*[crab().move_to(p(*site)) for site in MODEL_SITES[:6]])

        self.at("Read the S")
        self.play(FadeIn(animals[0]), t.animate.set_value(.52), run_time=2.52, rate_func=linear)
        self.at("Growth starts slowly")
        self.play(FadeIn(initial), t.animate.set_value(1.62),
                  FadeIn(animals[1], shift=UP*.23), run_time=3.68, rate_func=linear)
        self.at("Then numbers rise")
        self.play(swap(initial, faster, run_time=.85), t.animate.set_value(4.50),
                  LaggedStart(*[FadeIn(a, shift=UP*.26) for a in animals[2:5]], lag_ratio=.65),
                  run_time=4.37, rate_func=linear)
        self.at("Finally growth slows")
        self.play(swap(faster, slowing, run_time=.8), t.animate.set_value(7.10),
                  FadeIn(animals[5], shift=UP*.24), run_time=3.63, rate_func=linear)

        equal = T("births ≈ deaths", 30, TEXT).move_to(p(-3.81, 2.10))
        birth, death = balance_icons(p(-3.80, 1.23))
        self.at("With little movement")
        self.play(t.animate.set_value(T_END), FadeOut(slowing), run_time=1.68, rate_func=linear)
        self.at("births and deaths")
        self.play(FadeIn(equal), FadeIn(birth), run_time=.50)
        self.play(FadeIn(death), run_time=.50)
        self.play(animate_balance_opacity(birth, .74), animate_balance_opacity(death, 1), run_time=.56)
        self.play(animate_balance_opacity(birth, 1), animate_balance_opacity(death, .74), run_time=.56)
        self.finish()


class S10Scope(SpokenScene):
    def construct(self):
        plot, area, model = chart_state(logistic, T_END)
        guide, label = capacity(plot)
        world = creek(MODEL_SITES[:6], split=True, plentiful=True)
        self.add(world, chart_plate(), area, plot, guide, label, model, split_scope(), model_scope())

        self.at("The computed line")
        follower = ValueTracker(4.75)
        dot = plot.dot(follower.get_value, lambda: logistic(follower.get_value()), radius=.16)
        cursor = chart_cursor(plot, follower)
        stroke = plot.live_curve(logistic, follower, x0=4.74, color=TEXT, width=11)
        for item in (plot, guide, label, model):
            item.set_z_index(.2)
        self.add(cursor.set_z_index(.12), stroke.set_z_index(.22), dot.set_z_index(.23))
        self.play(follower.animate.set_value(T_END), run_time=3.61, rate_func=linear)

        self.at("In real populations")
        birth, death = balance_icons(p(-3.80, 1.33))
        self.play(FadeOut(VGroup(cursor, stroke, dot)), FadeIn(birth, shift=UP*.20), run_time=.74)
        self.play(FadeIn(death, shift=DOWN*.20), run_time=.79)
        self.play(world.crabs[-1].animate.move_to(p(*AFTER_BALANCE[-1])),
                  world.crabs[0].animate.move_to(p(*AFTER_BALANCE[0])), run_time=1.62)

        def fluctuation(t):
            return K + .67*np.sin(2.7*(t-4.45)) - .31*np.exp(-(t-4.45))
        real = plot.curve(fluctuation, x0=4.45, color=TEXT, opacity=.76, width=5.7)
        real_label = T("real population · schematic", 29).move_to(p(-3.79, 2.19))
        self.at("When that balance")
        self.play(Create(real), run_time=1.79)
        self.play(FadeIn(real_label), animate_balance_opacity(birth, .50), run_time=.72)
        self.play(animate_balance_opacity(birth, 1), animate_balance_opacity(death, .78), run_time=1.67)

        equilibrium = T("dynamic equilibrium", 34, TEXT, weight=BOLD).move_to(p(3.22, 3.26))
        ball = ValueTracker(5)
        real_dot = plot.dot(ball.get_value, lambda: fluctuation(ball.get_value()), ring=TEXT, radius=.098)
        self.at("That balance kept")
        real_cursor = chart_cursor(plot, ball).set_z_index(.12)
        self.add(real_cursor, real_dot)
        self.play(ball.animate.set_value(6.85), animate_balance_opacity(death, 1), run_time=2.77, rate_func=linear)
        self.at("dynamic equilibrium")
        self.play(ball.animate(run_time=2.2, rate_func=linear).set_value(7.8),
                  FadeIn(equilibrium, run_time=.4))
        self.play(FadeOut(VGroup(real_cursor, real_dot, equilibrium, real_label, birth, death)), run_time=.4)

        def overshoot(t):
            d = t - 4.63
            return logistic(t) + 4.3*d*np.exp(-1.27*d)

        def decline(t):
            return logistic(t) - .87 * (t-4.55)**1.20

        starts = (4.63, 4.55, 4.45)
        labels = VGroup(*[T(s, 28) for s in (
            "overshoot · schematic", "decline · schematic", "wobble · schematic"
        )]).arrange(DOWN, buff=.21, aligned_edge=LEFT).move_to(p(-3.79, 1.69))
        alternatives = VGroup(*[plot.curve(fn, x0=x, color=TEXT, width=6.25, opacity=.72)
                                for fn, x in zip((overshoot, decline, fluctuation), starts)])
        self.at("Real populations may")
        self.play(Create(alternatives[0]), FadeIn(labels[0]), run_time=1.18)
        self.play(Create(alternatives[1]), FadeIn(labels[1]), run_time=1.14)
        self.play(Transform(real, alternatives[2]), FadeIn(labels[2]), run_time=1.23)

        self.at("The S shape")
        self.play(FadeOut(VGroup(real, *alternatives[:2], labels)), run_time=.66)
        t = ValueTracker(0)
        progress = chart_cursor(plot, t).set_z_index(.12)
        self.add(progress)
        self.play(t.animate.set_value(T_END), run_time=2.62, rate_func=linear)
        self.play(FadeOut(progress), run_time=.25)
        self.finish()


class S11Return(SpokenScene):
    def construct(self):
        plot, area, model = chart_state(logistic, T_END)
        guide, label = capacity(plot)
        world = creek(AFTER_BALANCE, plentiful=True)
        additions = VGroup(*[crab().move_to(p(*site)) for site in CROWDED_SITES[6:]])
        chart = VGroup(chart_plate(), area, plot, guide, label, model, model_scope())
        self.add(world, chart)
        n = ValueTracker(6)
        count = population_readout(n)
        self.at("Return to the creek")
        self.play(FadeOut(VGroup(plot.tick_labels, plot.xlabel, plot.ylabel, label, chart[-1])), run_time=.38)
        self.play(FadeOut(VGroup(chart[0], area, plot.axes, plot.ticks, guide, model), scale=.87, shift=LEFT*.38), run_time=1.26)
        self.play(FadeIn(count), run_time=.65)

        self.at("More crabs made")
        sharing = crowd_sharing(world)
        self.play(*population_sites(world.crabs, CROWDED_SITES), FadeIn(additions, shift=RIGHT*.37),
                  n.animate.set_value(8), run_time=1.45)
        world.crabs.add(*additions)
        self.play(LaggedStart(*[GrowArrow(a) for a in sharing], lag_ratio=.28), run_time=1.67)

        self.at("several challenges grew")
        search = Polygon(p(3.66, 1.09), p(-1.40, .72), p(-1.72, -1.11),
                         stroke_width=0, fill_color=RED, fill_opacity=.40)
        predator = Arrow(p(3.66, 1.09), p(-1.47, -.17), color=RED, buff=0, stroke_width=13, tip_length=.41)
        ring = Circle(radius=.60, color=RED, stroke_width=8).move_to(world.crabs[1])
        self.play(FadeIn(search), GrowArrow(predator), FadeOut(sharing), run_time=1.0)
        self.play(Create(ring), run_time=.52)
        self.play(ring.animate.move_to(world.crabs[6]), run_time=1.24)

        self.at("Those limits reduced")
        young = crab(.88).move_to(p(-.90, -.93))
        self.play(FadeOut(VGroup(search, predator, ring), run_time=.72),
                  FadeIn(young, shift=UP*.21, run_time=2.91, rate_func=rush_into),
                  n.animate(run_time=2.91, rate_func=rush_into).set_value(9))

        self.at("That is why the")
        # The same computed logistic model is retained as a small inset over the open eastern reach.
        inset = Plot(box=(.29, 6.30, -.86, 1.22), xr=plot.xr, yr=plot.yr)
        inset_guide = inset.hline(K, color=GOLD)
        inset_curve = inset.curve(logistic, color=CRAB, width=8)
        inset_area = chart_fill(inset, logistic, T_END)
        inset_plate = plate(.10, 6.47, -1.01, 1.35, GRAPH)
        self.play(FadeIn(inset_plate), Create(inset_guide), run_time=.56)
        self.play(FadeIn(inset_area), Create(inset_curve), run_time=1.67)
        self.at("The next question")
        self.play(FadeOut(VGroup(inset_area, inset_curve)), inset_guide.animate.set_stroke(width=4.6), run_time=1.10)
        self.play(Indicate(inset_guide, color=GOLD, scale_factor=1), run_time=1.36)
        self.finish()


class S12End(EndCard):
    LINE = "Limits slow population growth near carrying capacity."
