"""How a Population Changes Colour, a schematic woodland model."""
from bp_parts import *  # noqa: F401,F403
from bp_style import EndCard

# CREAM: pale moths. BLUE_BLACK: dark moths. GREEN: survival and reproduction.
# RED: predation and removal. TEAL: deliberate human choice (reserved).
CREAM = "#E8DDB5"
BLUE_BLACK = "#23364D"
DARK_EDGE = "#78A6D0"
BARK_PALE = "#8A775F"
BARK_DARK = "#332D2A"
LEAF = "#687A58"
MIX = ("pale", "dark", "pale", "dark", "pale", "dark")
PERCHES = ((-4.85, .28), (-2.92, -.29), (-.97, .32),
           (.97, -.26), (2.92, .35), (4.85, .02))
PARENT_Y = 1.53
CHILD_Y = -1.39
SURVIVORS = (1, 3, 4, 5)
DESCENT = (0, 0, 1, 1, 2, 3)
CHILDREN = tuple(MIX[SURVIVORS[i]] for i in DESCENT)
SOOTY_SHARES = (CHILDREN.count("dark") / len(CHILDREN), .89, .94)
QUESTION = "Which colour leaves more young?"
QUESTION_CARD = {"size": 40, "y": -2.95}
BIRD_AT = (4.55, 2.14, 0)


def point(x, y):
    return np.array([x, y, 0.0])


def shape(outline, color, opacity=1):
    return Polygon(*(point(x, y) for x, y in outline),
                   stroke_width=0, fill_color=color, fill_opacity=opacity)


def moth(kind, scale=1.0):
    """The same immutable wing colour and pattern, at every life stage."""
    pale = kind == "pale"
    fill = CREAM if pale else BLUE_BLACK
    rim = "#A18A5E" if pale else "#52657A"
    wing = shape([(.04, .16), (.38, .37), (.68, .34), (.74, .12), (.61, -.14),
                  (.44, -.16), (.46, -.29), (.27, -.36), (.08, -.23)], fill)
    wing.set_stroke(rim, width=1.9)
    if pale:
        wing.add(*(Dot(point(x, y), radius=r, color="#5C5348")
                   for x, y, r in [(.46, .21, .035), (.61, .15, .041), (.34, .06, .042),
                                   (.56, -.04, .028), (.3, -.2, .035), (.18, .13, .025)]))
    other = wing.copy().flip(axis=UP, about_point=ORIGIN)
    body = Ellipse(width=.17, height=.63, color=rim, stroke_width=2,
                   fill_color=fill, fill_opacity=1).shift(DOWN * .02)
    feelers = VGroup(*(Line(point(.035 * s, .25), point(.18 * s, .46),
                            color=rim, stroke_width=2.4) for s in (-1, 1)))
    return VGroup(wing, other, body, feelers).scale(scale).set_z_index(2)


def woodland(sooty=False, dim=False):
    """Fixed trunk, branch and lichen landmarks shared by the entire film."""
    backdrop = RoundedRectangle(.3, width=12.95, height=5.28, stroke_width=0,
                                fill_color="#29382F", fill_opacity=1).shift(UP * .08)
    distant = VGroup(*(shape([(x, -2.55), (x + .46, -2.55), (x + .65, 2.72),
                              (x + .16, 2.72)], LEAF, .34)
                       for x in (-5.7, -3.9, -.95, 2.5, 5.25)))
    canopy = VGroup(*(Ellipse(width=w, height=h, fill_color=LEAF, fill_opacity=.25,
                              stroke_width=0).rotate(a).move_to(point(x, y))
                      for x, y, w, h, a in [(-5, 1.85, 2.5, .9, .25), (-4.15, 2.35, 2.05, .6, -.11),
                                             (-.65, 2.31, 2.28, .64, .13), (1, 1.89, 2.3, .78, -.15),
                                             (5, -1.85, 2.32, .71, .22), (4.42, -2.22, 2.42, .55, -.11)]))
    fill = BARK_DARK if sooty else BARK_PALE
    grain = "#4B423B" if sooty else "#665643"
    trunk = shape([(-4.48, -2.56), (-3.98, -1.78), (-3.76, -.75), (-3.9, .43),
                   (-4.12, 1.64), (-4.02, 2.72), (-2.54, 2.72), (-2.66, 1.54),
                   (-2.4, .05), (-2.51, -1.6), (-1.89, -2.56)], fill)
    branch = shape([(-6.36, -.83), (-5.31, -.55), (-4.42, -.69), (-3.12, -.95),
                    (-1.47, -1.02), (.62, -.97), (2.62, -.8), (4.46, -.73),
                    (6.2, -.51), (6.37, .28), (4.91, .67), (3.39, .86),
                    (1.59, .98), (-.42, 1), (-2.11, .91), (-3.55, 1.04),
                    (-4.54, .96), (-5.47, .81), (-6.36, .96)], fill)
    grain_marks = VGroup(*(shape([(x - w/2, y), (x + .14, y + .055),
                                  (x + w/2, y + .018), (x + .1, y - .045)], grain, .64)
                           for x, y, w in [(-5.25, -.34, 1.4), (-4.83, .66, .96),
                                           (-3.43, .42, .87), (-2, -.67, 1.65),
                                           (-1.78, .68, 1), (.28, .64, 1.1),
                                           (1.16, -.64, 1.41), (3.46, -.38, 1.51),
                                           (4.46, .5, 1.2), (5.56, -.3, .92)]))
    grain_marks.add(*(shape([(x, y + .4), (x + .04, y), (x + .14, y - .4),
                              (x + .14, y + .03)], grain, .55)
                       for x, y in [(-3.7, 2.1), (-3.01, 1.98), (-3.28, -1.78), (-3.7, -2.09)]))
    bark = VGroup(trunk, branch, grain_marks)
    lichen = VGroup()
    for x, y, w in [(-5.86, .29, .63), (-5.22, -.39, .84), (-3.24, .61, 1.23),
                    (-2.5, -.67, .66), (-1.55, -.46, .91), (-.06, .64, .64),
                    (1.61, .63, .83), (2.36, -.5, .62), (4.35, -.44, 1.26),
                    (5.57, .23, .63), (-3.23, 1.79, .76), (-3.3, -1.81, .98)]:
        patch = VGroup(*(Ellipse(width=w * f, height=w * h, stroke_width=0,
                                 fill_color=c, fill_opacity=.8).move_to(point(x + w * dx, y + w * dy))
                         for f, h, c, dx, dy in [(.88, .48, "#B2AB84", 0, 0),
                                                 (.49, .34, CREAM, -.16, .065),
                                                 (.33, .26, "#D2C9A0", .27, -.072)]))
        lichen.add(patch)
    if sooty:
        lichen.set_opacity(0)
    world = VGroup(backdrop, distant, canopy, bark, lichen)
    if dim:
        world.add(RoundedRectangle(.3, width=12.95, height=5.28, stroke_width=0,
                                   fill_color=BG, fill_opacity=.65).move_to(backdrop))
    world.bark = bark
    world.lichen = lichen
    return world


def perched(scale=1.05, kinds=MIX):
    return VGroup(*(moth(kind, scale).move_to(point(x, y)) for kind, (x, y) in zip(kinds, PERCHES)))


def bird():
    body = Ellipse(width=1.38, height=.76, stroke_width=2, stroke_color="#9EAFB0",
                   fill_color="#516A74", fill_opacity=1).rotate(-.2)
    wing = Ellipse(width=.78, height=.39, stroke_width=0, fill_color="#344856",
                   fill_opacity=1).rotate(-.19).shift(RIGHT * .12)
    head = Circle(radius=.29, stroke_width=0, fill_color="#6F868B",
                  fill_opacity=1).move_to(point(-.61, .23))
    tail = shape([(.48, .05), (1.09, .23), (1.01, -.12), (.57, -.22)], "#516A74")
    beak = shape([(-1.05, .15), (-.81, .22), (-.81, .07)], GOLD)
    eye = Dot(point(-.71, .29), radius=.041, color=BG)
    return VGroup(tail, body, wing, head, beak, eye).move_to(BIRD_AT).set_z_index(3)


def tag():
    return scope_tag(size=28, color=TEXT).move_to(point(-5.55, 3.25))


def heading(text, color=TEXT):
    return T(text, 38, color, weight=BOLD).move_to(point(0, 3.23))


def outline(m, color):
    return Ellipse(width=m.width + .23, height=m.height + .2, color=color,
                   stroke_width=3.6).move_to(m)


def emphasis(m, color):
    return Ellipse(width=m.width + .55, height=m.height + .52, stroke_color=color,
                   stroke_width=2.6, fill_color=color, fill_opacity=.47).move_to(m).set_z_index(1)


def lock_icon(at):
    shackle = Arc(radius=.15, start_angle=0, angle=PI, color=GOLD, stroke_width=3)
    case = RoundedRectangle(.06, width=.46, height=.29, stroke_color=GOLD, stroke_width=2,
                            fill_color=GOLD, fill_opacity=1).shift(DOWN * .12)
    case.add(Dot(case.get_center(), radius=.035, color=BG))
    return VGroup(shackle, case).move_to(at)


def locks_under(moths):
    return VGroup(*(lock_icon(m.get_bottom() + DOWN * .27) for m in moths))


def population_boundary():
    return RoundedRectangle(.35, width=12.64, height=5.08, stroke_color="#A3B7A1",
                            stroke_width=2.5).shift(UP * .08)


def wing_display(m, color):
    """Light the area behind a moth without shifting or recolouring it."""
    glow = emphasis(m, color)
    return Succession(FadeIn(glow, scale=.8, run_time=.4), Wait(.25), FadeOut(glow, run_time=.35))


def settle(m, start):
    m.shift(start)
    return m.animate.shift(-start)


def change_bark(scene, world, sooty, duration):
    target = woodland(sooty)
    if sooty:
        scene.play(Transform(world.bark, target.bark), FadeOut(world.lichen), run_time=duration)
    else:
        scene.play(Transform(world.bark, target.bark), Transform(world.lichen, target.lichen),
                   run_time=duration)


def prediction_world():
    return VGroup(woodland(True), perched(1.16), bird(), tag())


def prediction_plate():
    return RoundedRectangle(.15, width=10.18, height=.87, stroke_width=0,
                            fill_color="#37453C", fill_opacity=1).move_to(point(-.5, -2.95))


def hunt(scene, hunter, target, duration, bend=.25):
    start = hunter.get_center()
    landing = target.get_center() + RIGHT * min(1.12, 5.4 - target.get_x()) + UP * .08
    flight = ArcBetweenPoints(start, landing, angle=bend)
    trace = ArcBetweenPoints(start + LEFT * .83, target.get_center(), angle=bend,
                             color=RED, stroke_width=5)
    scene.play(MoveAlongPath(hunter, flight), Create(trace), run_time=duration * .76)
    scene.play(FadeOut(trace), FadeOut(target, shift=UP * .23),
               hunter.animate.shift(UP * .32), run_time=duration * .24)


def row(kinds, y, xs=None, scale=1.0):
    if xs is None:
        xs = [x for x, _ in PERCHES]
    return VGroup(*(moth(kind, scale).move_to(point(x, y)) for kind, x in zip(kinds, xs)))


def row_paths(parents, offspring, kinds, descent):
    return VGroup(*(Arrow(parents[i].get_bottom(), child.get_top(), buff=.13,
                          color=CREAM if kind == "pale" else DARK_EDGE,
                          stroke_width=2.5, max_tip_length_to_length_ratio=.08)
                    for i, child, kind in zip(descent, offspring, kinds)))


def parent_row():
    kinds = [MIX[i] for i in SURVIVORS]
    return row(kinds, PARENT_Y, xs=[-4.08, -1.75, .86, 4.2], scale=1.16)


def offspring_row():
    return row(CHILDREN, CHILD_Y, scale=1.05)


def steps(moths, paths, lag=.23):
    return LaggedStart(*(Succession(GrowArrow(path), FadeIn(m, scale=.79))
                         for m, path in zip(moths, paths)), lag_ratio=lag)


def strip(dark_share, y, height=.94):
    """An illustrative share. The outer dimensions and the seam share one width."""
    width = 10.35
    left = -width / 2
    seam = left + width * (1 - dark_share)
    pale = Rectangle(width=seam - left, height=height, stroke_width=0,
                     fill_color=CREAM, fill_opacity=1).move_to(point((left + seam) / 2, y))
    dark = Rectangle(width=width / 2 - seam, height=height, stroke_width=0,
                     fill_color=BLUE_BLACK, fill_opacity=1).move_to(point((seam + width / 2) / 2, y))
    rim = Rectangle(width=width, height=height, color="#A8ABAE", stroke_width=2).move_to(point(0, y))
    return VGroup(pale, dark, rim)


def map_pair():
    """Small silhouettes locating the two places named in the narration."""
    usa = shape([(-2.38, .73), (-2.1, .79), (-1.47, .78), (-.99, .69),
                 (-.59, .83), (-.41, .69), (-.22, .75), (-.13, .55),
                 (.13, .6), (.33, .78), (.39, .98), (.54, 1), (.65, .84),
                 (.53, .66), (.37, .6), (.34, .41), (.22, .25), (.08, .12),
                 (-.08, .03), (-.13, -.2), (-.01, -.46), (-.16, -.46),
                 (-.36, -.18), (-.61, -.21), (-.84, -.17), (-1.05, -.3),
                 (-1.2, -.52), (-1.34, -.24), (-1.56, -.17), (-1.75, -.05),
                 (-1.92, -.02), (-2.17, .23)], DARK_EDGE)
    britain = shape([(-.72, .86), (-.55, 1.17), (-.18, 1.2), (-.32, .91),
                     (-.15, .87), (-.28, .64), (-.38, .58), (-.19, .45),
                     (-.14, .18), (.07, -.09), (.31, -.33), (.27, -.58),
                     (.44, -.68), (.38, -.83), (.04, -.86), (-.27, -.94),
                     (-.53, -1.01), (-.43, -.85), (-.13, -.62), (-.31, -.6),
                     (-.28, -.45), (-.13, -.35), (-.18, -.14), (-.41, .09),
                     (-.54, .22), (-.56, .48), (-.7, .56)], DARK_EDGE)
    usa.scale(1.38).move_to(point(-3.05, .55))
    britain.scale(1.25).move_to(point(3, .55))
    for land in (usa, britain):
        land.set_stroke(TEXT, width=2)
    britain_name = place_label(T("Britain", 34), britain, dirs=(DOWN,), buff=.32)
    usa_name = place_label(T("Parts of the United States", 34), usa, dirs=(DOWN,), buff=.32)
    return usa, britain, usa_name, britain_name


class S00Hook(SpokenScene):
    def construct(self):
        wood = woodland()
        moths = perched()
        self.add(wood, tag())
        self.at("Why can a")
        self.play(LaggedStart(*(settle(m, UP * (.46 + .06 * i)) for i, m in enumerate(moths)),
                              lag_ratio=.12), run_time=2.25)
        self.add(moths)
        question_disc = Circle(.74, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to(point(0, 2))
        question = VGroup(question_disc, T("?", 86, BG, weight=BOLD).move_to(question_disc))
        self.at("even though no moth")
        self.play(GrowFromCenter(question), run_time=1.48)
        self.at("Peppered moths rest")
        self.play(FadeOut(question), run_time=.75)
        self.play(LaggedStart(*(wing_display(m, CREAM if k == "pale" else DARK_EDGE)
                                for m, k in zip(moths, MIX)), lag_ratio=.14), run_time=2.16)
        self.at("Some are pale")
        self.play(LaggedStart(*(wing_display(moths[i], CREAM) for i in (0, 2, 4)),
                              lag_ratio=.36), run_time=1.7)
        self.at("Others are nearly black")
        dark_group = VGroup(*(emphasis(moths[i], DARK_EDGE) for i in (1, 3, 5)))
        self.play(LaggedStart(*(FadeIn(glow, scale=.82) for glow in dark_group),
                              lag_ratio=.2), run_time=1.68)
        self.at("follow them through")
        self.play(FadeOut(dark_group), Create(population_boundary()), run_time=1.38)
        self.finish()


class S01Title(TitleCard):
    LESSON = "Natural Selection in Action"
    TITLE = "How a Population Changes Colour"

    def construct(self):
        wood = woodland()
        moths = perched()
        self.add(wood, moths, population_boundary(), tag())
        shade = RoundedRectangle(.3, width=12.95, height=5.28, stroke_width=0,
                                 fill_color=BG, fill_opacity=.84).move_to(wood[0]).set_z_index(3)
        title = fit_text(self.TITLE, size=51, min_size=42, max_w=11.7,
                         font=TITLE_FONT).move_to(point(0, -1.67))
        lesson = T(self.LESSON, 30, CREAM).move_to(point(0, 1.75))
        rule = Line(point(-1, -2.37), point(1, -2.37), color=GOLD, stroke_width=3)
        card = VGroup(title, lesson, rule).set_z_index(4)
        self.play(FadeIn(shade), FadeIn(card, shift=UP * .08), run_time=self.beat(.3))
        self.wait(self.beat(.4))
        self.play(FadeOut(card), FadeOut(shade), run_time=self.beat(.3))
        self.finish()


class S02Population(SpokenScene):
    def construct(self):
        wood, moths, boundary = woodland(), perched(), population_boundary()
        self.add(wood, moths, boundary, tag())
        pop = heading("population")
        self.at("form a population")
        self.play(FadeIn(pop), LaggedStart(*(m.animate.scale(1.16 / 1.05) for m in moths),
                                            lag_ratio=.16), run_time=1.6)
        self.at("in one area")
        area = boundary.copy().set_fill(color=CREAM, opacity=.16).set_z_index(1)
        self.play(FadeIn(area), run_time=1.3)
        self.at("Each moth keeps")
        locks = locks_under(moths)
        self.play(LaggedStart(*(GrowFromCenter(lock) for lock in locks), lag_ratio=.28), run_time=2.45)
        self.at("New variation first appears")
        self.play(FadeOut(locks), FadeOut(area), run_time=.45)
        chance = caption("Variation appears by chance", 32, GOLD).shift(LEFT * .34)
        spark = Star(n=4, outer_radius=.19, inner_radius=.058, color=GOLD,
                     fill_opacity=1, stroke_width=0).next_to(chance, LEFT, buff=.18)
        self.play(GrowFromCenter(spark), FadeIn(chance), run_time=1.43)
        self.at("variation already present")
        self.play(FadeOut(VGroup(chance, spark)), FadeOut(pop), FadeOut(boundary), run_time=.45)
        self.play(LaggedStart(*(wing_display(m, CREAM if k == "pale" else DARK_EDGE)
                                for m, k in zip(moths, MIX)), lag_ratio=.21), run_time=1.82)
        self.finish()


class S03Inheritance(SpokenScene):
    def construct(self):
        wood, moths = woodland(), perched(1.16)
        dim = RoundedRectangle(.3, width=12.95, height=5.28, stroke_width=0,
                               fill_color=BG, fill_opacity=.65).move_to(wood[0])
        self.add(wood, moths, tag())
        self.at("Watch the")
        parents = row(MIX, PARENT_Y, scale=1.16)
        self.play(FadeIn(dim), *(Transform(m, p) for m, p in zip(moths, parents)), run_time=1.86)
        self.bring_to_front(moths)
        parent_label = heading("parents")
        self.at("become parents")
        self.play(FadeIn(parent_label), run_time=.55)
        children = row(MIX, CHILD_Y, scale=.97)
        paths = row_paths(moths, children, MIX, range(len(MIX)))
        self.at("Their offspring")
        self.play(LaggedStart(*(GrowArrow(p) for p in paths), lag_ratio=.17), run_time=1.37)
        child_label = caption("offspring", 34)
        self.at("because genes pass")
        self.play(LaggedStart(*(FadeIn(c, scale=.78) for c in children), lag_ratio=.26), run_time=1.78)
        self.play(FadeIn(child_label), run_time=.42)
        self.at("Real moths receive")
        pair = row(("pale", "dark"), PARENT_Y, [-1.65, 1.65], scale=1.35)
        absent = VGroup(*(moths[i] for i in (0, 1, 4, 5)))
        self.play(FadeOut(VGroup(absent, paths, children, child_label, parent_label)),
                  Transform(moths[2], pair[0]), Transform(moths[3], pair[1]), run_time=.66)
        young = moth("pale", 1.35).move_to(point(0, CHILD_Y))
        join = VGroup(*(Line(m.get_bottom() + DOWN * .14, point(0, -.23),
                             color=GREY, stroke_width=3.3) for m in pair))
        to_young = Arrow(point(0, -.23), young.get_top(), buff=.12, color=TEXT, stroke_width=3.6)
        genes = heading("Genes from both parents")
        self.play(Create(join), run_time=.8)
        self.play(GrowArrow(to_young), FadeIn(young), FadeIn(genes), run_time=1.85)
        self.at("This picture uses")
        self.play(FadeOut(VGroup(join, to_young, young, genes)),
                  Transform(moths[2], parents[2]), Transform(moths[3], parents[3]), run_time=.44)
        model = heading("Model simplification")
        self.play(FadeIn(absent), FadeIn(children), FadeIn(paths), FadeIn(model), run_time=.45)
        self.at("offspring match", lead=-.68)
        self.play(FadeOut(VGroup(paths, children, model)), FadeOut(dim),
                  *(Transform(m, p) for m, p in zip(moths, perched(1.16))), run_time=.96)
        self.finish()


class S04Environment(SpokenScene):
    def construct(self):
        wood, moths = woodland(), perched(1.16)
        self.add(wood, moths, tag())
        self.at("bark darkens with soot")
        change_bark(self, wood, True, 3.02)
        self.at("environment includes")
        env = heading("environment")
        boundary = population_boundary()
        self.play(FadeIn(env), Create(boundary), run_time=.9)
        labels = VGroup(*(boxed_label(label, color=TEXT, size=30, fill_opacity=.22).move_to(point(x, -3.06))
                          for label, x in zip(("bark", "air", "food", "predators"),
                                              (-4.5, -2.06, .41, 3.31))))
        for cue, label in zip(("including bark", "air", "food and", "predators"), labels):
            self.at(cue, lead=.1)
            self.play(FadeIn(label), run_time=.28)
        self.at("A bird enters")
        hunter = bird()
        self.play(settle(hunter, RIGHT * 1.03 + UP * .22), FadeOut(labels), FadeOut(env),
                  FadeOut(boundary), run_time=1.29)
        self.at("stand out from")
        self.play(LaggedStart(*(wing_display(moths[i], CREAM) for i in (0, 2, 4)),
                              lag_ratio=.31), run_time=1.99)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        world = prediction_world()
        self.add(world)
        self.at("which color will birds")
        self.play(LaggedStart(*(wing_display(world[1][i], CREAM) for i in (0, 2, 4)),
                              lag_ratio=.23), run_time=1.32)
        self.play(LaggedStart(*(wing_display(world[1][i], DARK_EDGE) for i in (1, 3, 5)),
                              lag_ratio=.23), run_time=1.42)
        self.at("Which color will leave")
        self.play(FadeIn(prediction_plate()), FadeIn(question_card(QUESTION, **QUESTION_CARD)), run_time=.84)
        self.finish()


class S06Pause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_CARD
    RING_AT = (5.93, -2.96, 0)
    SECONDS = 4.5

    def backdrop(self):
        return VGroup(prediction_world(), prediction_plate())


class S07Reveal(SpokenScene):
    def construct(self):
        wood, moths, hunter, scope = prediction_world()
        question = question_card(QUESTION, **QUESTION_CARD)
        plate = prediction_plate()
        self.add(wood, moths, hunter, scope, plate, question)
        self.at("The pale moths")
        self.play(FadeOut(VGroup(plate, question)), run_time=.36)
        self.play(LaggedStart(*(wing_display(moths[i], CREAM) for i in (0, 2, 4)),
                              lag_ratio=.21), run_time=1.18)
        self.at("bird finds more")
        hunt(self, hunter, moths[2], 1.08)
        hunt(self, hunter, moths[0], 1.12, bend=-.3)
        self.at("Dark moths are missed")
        self.play(hunter.animate.move_to(point(-2.16, 2.12)), run_time=1.05)
        self.play(FadeOut(hunter, shift=LEFT * 1.7 + UP * .35), run_time=1.09)
        survivors = [moths[i] for i in SURVIVORS]
        halos = VGroup(*(outline(m, GREEN) for m in survivors))
        self.at("More dark moths survive")
        self.play(LaggedStart(*(FadeIn(halo, scale=.8) for halo in halos), lag_ratio=.38), run_time=2.1)
        self.at("To reproduce means")
        definition = caption("Reproduce = have young", 34, GREEN)
        self.play(FadeIn(definition), run_time=.48)
        # A survivor's small matching offspring demonstrates what reproduction means.
        child = moth("dark", 1.02).move_to(point(.97, -1.95))
        path = Arrow(survivors[1].get_bottom(), child.get_top(),
                     buff=.12, color=GREEN, stroke_width=3).set_z_index(3)
        child_halo = outline(child, GREEN)
        self.play(GrowArrow(path), FadeIn(child, scale=.68), FadeIn(child_halo), run_time=1.15)
        self.at("survivors do not become")
        self.play(FadeOut(VGroup(child, child_halo, path, definition)), run_time=.42)
        from_color = moth("pale", .85).move_to(point(-.95, 2.02))
        to_color = moth("dark", .85).move_to(point(2.43, 2.02))
        arrow = Arrow(from_color.get_right(), to_color.get_left(), color=GREY, stroke_width=4)
        cross = Cross(Square(.55), stroke_color=RED, stroke_width=5).move_to(arrow)
        rejected = VGroup(emphasis(from_color, CREAM), emphasis(to_color, DARK_EDGE))
        self.play(FadeIn(from_color), FadeIn(to_color), FadeIn(rejected), GrowArrow(arrow), run_time=.82)
        self.play(Create(cross), run_time=.76)
        self.at("already had their color")
        self.play(FadeOut(VGroup(from_color, to_color, rejected, arrow, cross)),
                  LaggedStart(*(wing_display(m, GREEN) for m in survivors), lag_ratio=.22),
                  run_time=1.72)
        self.finish()


class S08Generation(SpokenScene):
    def construct(self):
        wood = woodland(True)
        all_moths = perched(1.16)
        survivors = VGroup(*(all_moths[i] for i in SURVIVORS))
        halos = VGroup(*(outline(m, GREEN) for m in survivors))
        self.add(wood, survivors, halos, tag())
        self.at("Move the survivors")
        parents = parent_row()
        self.play(*(Transform(m, p) for m, p in zip(survivors, parents)),
                  *(Transform(halo, emphasis(p, GREEN)) for halo, p in zip(halos, parents)),
                  run_time=2.0)
        self.play(FadeIn(heading("parents")), run_time=.48)
        children = offspring_row()
        paths = row_paths(survivors, children, CHILDREN, DESCENT)
        self.at("Their offspring fill")
        self.play(steps(children, paths), run_time=2.36)
        self.play(FadeIn(caption("offspring", 34)), run_time=.4)
        self.at("A generation is")
        brace = BraceBetweenPoints(point(-5.82, PARENT_Y), point(-5.82, CHILD_Y),
                                   direction=LEFT, color=TEXT)
        gen = T("generation", 30).rotate(PI / 2).move_to(point(-6.78, .07))
        generation_band = RoundedRectangle(.17, width=10.63, height=1.37, stroke_width=0,
                                           fill_color=GREY, fill_opacity=.34).move_to(point(0, .07))
        self.add_foreground_mobjects(paths)
        self.play(GrowFromCenter(brace), FadeIn(generation_band), run_time=1.02)
        self.at("from parents to offspring")
        self.play(FadeIn(gen), run_time=.51)
        self.at("larger share of dark")
        self.remove_foreground_mobjects(paths)
        self.play(FadeOut(VGroup(brace, gen, paths, generation_band)),
                  LaggedStart(*(wing_display(m, DARK_EDGE) for m, k in zip(children, CHILDREN)
                                if k == "dark"), lag_ratio=.21), run_time=1.72)
        self.at("every individual kept")
        locks = locks_under(children)
        self.play(LaggedStart(*(GrowFromCenter(lock) for lock in locks), lag_ratio=.19), run_time=1.6)
        self.finish()


class S09Frequency(SpokenScene):
    def construct(self):
        wood, parents, children = woodland(True), parent_row(), offspring_row()
        upper = heading("parents")
        lower = caption("offspring", 34)
        halos = VGroup(*(emphasis(m, GREEN) for m in parents))
        locks = locks_under(children)
        self.add(wood, parents, halos, children, upper, lower, locks, tag())
        self.at("How common a trait")
        base_share, next_share, last_share = SOOTY_SHARES
        self.play(FadeOut(VGroup(upper, lower, parents, halos, locks)),
                  children.animate.shift(UP * 1.5), run_time=1.0)
        band = strip(base_share, .11, height=1.24)
        self.play(FadeOut(children), FadeIn(band), run_time=1.01)
        brace = Brace(band[1], UP, color=DARK_EDGE)
        frequency = place_label(T("trait frequency", 36), brace, dirs=(UP,), buff=.18)
        self.at("called trait frequency")
        self.play(GrowFromCenter(brace), FadeIn(frequency), run_time=1.05)
        self.at("often written as")
        self.play(ShowPassingFlash(band[1].copy().set_fill(opacity=0)
                                   .set_stroke(DARK_EDGE, width=5), time_width=.38), run_time=1.78)
        self.at("Advance the woodland")
        self.play(FadeOut(VGroup(brace, frequency)), run_time=.31)
        self.play(Transform(band, strip(base_share, 1.46)), run_time=.91)
        second = strip(next_share, -.02)
        third = strip(last_share, -1.5)
        self.play(FadeIn(second, shift=UP * .32), run_time=1.0)
        self.at("On this city bark")
        self.play(FadeIn(third, shift=UP * .32), run_time=1.18)
        self.at("dark share usually grows")
        self.play(LaggedStart(*(ShowPassingFlash(b[1].copy().set_fill(opacity=0)
                                                 .set_stroke(DARK_EDGE, width=5), time_width=.54)
                                for b in (band, second, third)), lag_ratio=.38), run_time=2.34)
        self.play(FadeOut(VGroup(band, second)), third.animate.move_to(point(0, -1.91)), run_time=.72)
        self.finish()


class S10Reverse(SpokenScene):
    def construct(self):
        wood = woodland(True)
        kinds = ("dark", "dark", "pale", "dark", "dark", "dark")
        moths = perched(1.16, kinds)
        band = strip(SOOTY_SHARES[-1], -1.91)
        self.add(wood, band, tag())
        self.at("clean the air")
        self.play(LaggedStart(*(FadeIn(m) for m in moths), lag_ratio=.13), run_time=.82)
        change_bark(self, wood, False, 2.83)
        self.at("bark becomes lighter")
        self.play(ShowPassingFlash(wood.bark[1].copy().set_fill(opacity=0)
                                   .set_stroke(CREAM, width=4), time_width=.22), run_time=1.52)
        self.at("Dark moths now stand out")
        self.play(LaggedStart(*(wing_display(m, DARK_EDGE) for m, kind in zip(moths, kinds) if kind == "dark"),
                              lag_ratio=.19), run_time=1.18)
        self.at("birds remove a larger")
        hunter = bird()
        self.play(settle(hunter, RIGHT * 1.05 + UP * .25), run_time=.48)
        for i in (5, 3, 1, 0):
            hunt(self, hunter, moths[i], .68, bend=-.28 if i == 5 else .19)
        self.at("direction can reverse")
        self.play(FadeOut(hunter, shift=UP * .4), Transform(band, strip(.44, -1.91)), run_time=1.85)
        self.at("became rarer again")
        remaining = VGroup(moths[2], moths[4])
        self.play(FadeOut(remaining), FadeOut(band),
                  FadeIn(woodland(False, dim=True)[-1]), run_time=.55)
        usa, britain, usa_name, britain_name = map_pair()
        self.at("Britain", lead=.55)
        self.play(DrawBorderThenFill(britain), run_time=.55)
        self.play(FadeIn(britain_name), run_time=.35)
        self.at("parts of the United States", lead=.45)
        self.play(DrawBorderThenFill(usa), run_time=.64)
        self.play(FadeIn(usa_name), run_time=.47)
        self.finish()


class S11Adaptation(SpokenScene):
    def construct(self):
        wood = woodland(False, dim=True)
        self.add(wood, tag())
        panels = TwoPanel("sooty bark", "pale bark", colors=(TEXT, CREAM), top=2.67,
                          bottom=-2.42, gap=.5, width=12.35, size=32)
        patches = VGroup()
        comparisons = VGroup()
        for side, sooty in (("left", True), ("right", False)):
            center, width, height = panels.area(side)
            patch = RoundedRectangle(.22, width=width - .28, height=height - .23, stroke_width=0,
                                     fill_color=BARK_DARK if sooty else BARK_PALE,
                                     fill_opacity=1).move_to(center)
            if not sooty:
                patch.add(*(Ellipse(width=w, height=h, fill_color=CREAM, fill_opacity=.68,
                                     stroke_width=0).rotate(a).move_to(center + point(x, y))
                            for x, y, w, h, a in [(-1.43, .73, 1.76, .66, .25),
                                                   (.79, .27, 1.68, .96, -.23),
                                                   (1.54, -.72, 1.49, .72, .19),
                                                   (-.93, -.49, 1.87, .84, -.15)]))
            patches.add(patch)
            comparisons.add(moth("dark", 2.03).move_to(center))
        self.at("A trait shaped")
        self.play(FadeIn(panels), FadeIn(patches), run_time=1.15)
        self.play(FadeIn(comparisons), run_time=1.06)
        halo = emphasis(comparisons[0], GREEN)
        self.at("helps survival and reproduction")
        self.play(FadeIn(halo, scale=.78), run_time=1.36)
        adaptation = heading("adaptation", GREEN)
        self.at("is an adaptation")
        habitat = patches[0].copy().set_fill(GREEN, opacity=.23).set_z_index(.5)
        self.play(FadeIn(adaptation), FadeIn(habitat), run_time=.78)
        self.at("Dark color helped")
        self.play(ShowPassingFlash(outline(comparisons[0], GREEN).set_stroke(width=8),
                                   time_width=.6), run_time=1.45)
        self.at("pale bark")
        self.play(wing_display(comparisons[1], CREAM), run_time=1.58)
        depends = caption("Adaptation depends on environment", 33)
        self.at("depends on the environment")
        self.play(FadeIn(depends), run_time=.79)
        self.at("Moving individuals can pass")
        self.play(FadeOut(VGroup(panels, patches, habitat, comparisons, halo, adaptation, depends)), run_time=.38)
        boundary_l = RoundedRectangle(.26, width=4.72, height=3.8, color=GREY,
                                      stroke_width=3).move_to(point(-3.7, .34))
        boundary_r = boundary_l.copy().move_to(point(3.7, .34))
        locals_ = row(("pale", "dark", "pale", "dark"), .74, [-5.12, -3.77, 3.70, 5.05], scale=.85)
        traveller = moth("dark", .85).move_to(point(-2.19, .74))
        self.play(Create(boundary_l), Create(boundary_r), FadeIn(locals_), FadeIn(traveller), run_time=.81)
        arrival = point(2.30, .74)
        transfer = Arrow(traveller.get_center() + DOWN * .82, arrival + DOWN * .82,
                         buff=0, color=TEXT, stroke_width=4, tip_length=.2)
        self.play(GrowArrow(transfer), traveller.animate.move_to(arrival), run_time=1.81)
        self.at("is gene flow")
        self.play(FadeIn(caption("Gene flow", 39, TEXT, y=-2.27)), run_time=.6)
        self.play(FadeIn(caption("Genes move between populations", 32)), run_time=.94)
        self.finish()


class S12Rule(SpokenScene):
    def construct(self):
        wood, adults, hunter = woodland(True), perched(1.16), bird()
        self.add(wood, adults, tag())
        rule = heading("Natural selection")
        self.at("This is natural selection")
        self.play(FadeIn(rule), run_time=1.0)
        variation = caption("Inherited variation", 34)
        marker = BraceBetweenPoints(point(-5.92, .99), point(-5.92, -.94),
                                    direction=LEFT, color=GOLD)
        self.play(FadeIn(variation), GrowFromCenter(marker), run_time=.64)
        self.at("whose inherited traits")
        locks = locks_under(adults)
        self.play(LaggedStart(*(GrowFromCenter(lock) for lock in locks), lag_ratio=.14), run_time=1.18)
        self.at("suit their environment")
        self.play(FadeOut(locks), settle(hunter, RIGHT * 1.12 + UP * .16), run_time=.69)
        hunt(self, hunter, adults[2], .92)
        hunt(self, hunter, adults[0], .96, bend=-.28)
        survivors = [adults[i] for i in SURVIVORS]
        halos = VGroup(*(outline(m, GREEN) for m in survivors))
        reproduction = caption("Different reproduction", 34, GREEN)
        self.at("survive and reproduce")
        self.play(FadeOut(hunter, shift=UP * .31), swap(variation, reproduction),
                  LaggedStart(*(Create(o) for o in halos), lag_ratio=.25), run_time=1.45)
        self.at("Inherited traits that help")
        parents = parent_row()
        self.play(marker.animate.shift(UP * 1.48),
                  *(Transform(m, p) for m, p in zip(survivors, parents)),
                  *(Transform(halo, outline(p, GREEN)) for halo, p in zip(halos, parents)), run_time=1.86)
        children = offspring_row()
        paths = row_paths(survivors, children, CHILDREN, DESCENT)
        self.at("become more common")
        self.play(steps(children, paths), run_time=2.3)
        frequency = caption("Trait frequency changes", 34)
        self.play(swap(reproduction, frequency), marker.animate.shift(DOWN * 2.9), run_time=.74)
        self.at("describes a population")
        locks = locks_under(children)
        frame = SurroundingRectangle(VGroup(children, locks), buff=.14, corner_radius=.13,
                                     color=TEXT, stroke_width=2.4)
        self.play(FadeOut(paths), FadeOut(marker), Create(frame), run_time=.81)
        self.at("a moth changing", lead=.28)
        self.play(LaggedStart(*(GrowFromCenter(lock) for lock in locks), lag_ratio=.19), run_time=1.12)
        self.finish()


class S13End(EndCard):
    LINE = "Inherited traits that help survival and reproduction\nbecome more common over generations."
