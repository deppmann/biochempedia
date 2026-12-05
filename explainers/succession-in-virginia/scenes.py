"""How a Field Changes Its Future, a schematic Piedmont field.

Color map from the earlier film: gold light, brown soil, green early plants,
teal pines, orange hardwoods, red disturbance, blue explanatory links.
"""
from bp_parts import *  # noqa: F403
from bp_style import EndCard

SOIL = "#9A6B45"
SOIL_LABEL = "#DEAA7E"
EARLY = "#78C66B"
HARDWOOD = "#F29E4C"
PINE = TEAL
LIGHT = GOLD
ROCK = "#737C91"
GROUND = -1.23
EDGE = 6.35
PINE_X = (-5.05, -3.15, -1.25, 0.70, 2.65, 4.60)
SEED_X = (-5.15, -4.40, -3.15, -1.77, -0.40, 1.05, 3.04)
LANDMARKS = (-5.15, -3.5, -1.82, -0.05, 1.74, 3.63, 5.20)
QUESTION = "Which is more likely to persist in shade?"
PAIR_LIGHT = 0.19


def point(x, y):
    return np.array([x, y, 0.0])


def filled(points, color, opacity=1, stroke=0, edge=None):
    return Polygon(*(point(*p) for p in points), color=edge or color,
                   stroke_width=stroke, fill_color=color, fill_opacity=opacity)


def label(text, x, y, color=TEXT, size=32):
    return T(text, size, color).move_to(point(x, y))


def schematic():
    return scope_tag(size=28, color=TEXT)


def terrain(left=-EDGE, right=EDGE, top=GROUND, bottom=-2.68, rock=False):
    """The same cutaway in the field and in each starting-surface panel."""
    width = right - left
    color = ROCK if rock else SOIL
    profile = [(left, top), (left + width * .21, top + .08),
               (left + width * .47, top - .035), (left + width * .72, top + .035),
               (right, top)]
    body = filled([*profile, (right, bottom + .07), (left + width * .24, bottom),
                   (left, bottom + .10)], color, .66)
    lower = filled([(left, top - .43), (left + width * .28, top - .54),
                    (left + width * .62, top - .40), (right, top - .57),
                    (right, bottom + .07), (left + width * .24, bottom),
                    (left, bottom + .10)], color, .29)
    rim = VMobject(color=color, stroke_width=3.5).set_points_as_corners(
        [point(x, y) for x, y in profile]
    )
    return VGroup(body, lower, rim)


def sunlight(opening=1.0, gap=False, phase=0.0):
    """Open sunlight narrows to gaps as the pine crowns close."""
    rays = VGroup()
    for i, x in enumerate((-5.05, -2.92, -.75, 1.43, 3.52, 5.18)):
        direct = gap and i == 3
        amt = 1.16 if direct else opening
        half = .08 + .91 * amt
        offset = .38 * phase
        rays.add(filled([(x - half + offset, 2.94), (x + half + offset, 3.25),
                         (x + half * .61 - .28, GROUND + .04),
                         (x - half * .65 - .32, GROUND + .04)],
                        LIGHT, .055 + .19 * amt))
    return rays


def field(opening=1.0, gap=False, phase=0.0):
    hills = VGroup(
        filled([(-EDGE, -.53), (-4.8, .05), (-3.3, .24), (-1.8, -.03),
                (-.25, -.51), (1.3, -.73), (3.1, -.48), (5.0, -.13),
                (EDGE, -.33), (EDGE, GROUND), (-EDGE, GROUND)], "#253D43"),
        filled([(-EDGE, -.76), (-4.2, -.97), (-2.6, -.81), (-.8, -.53),
                (.8, -.49), (2.0, -.67), (3.7, -.94), (EDGE, -.61),
                (EDGE, GROUND), (-EDGE, GROUND)], "#31494A"),
    )
    return VGroup(hills, sunlight(opening, gap, phase), terrain())


def blade_patch(x, height, width=1.3, kind="grass", y=GROUND):
    stems = VGroup()
    for i, lean in enumerate((-.42, -.31, -.13, .07, .23, .43)):
        base = x + width * (-.33 + i * .13)
        h = height * (.68 + .31 * ((i * 5) % 7) / 6)
        top = point(base + width * lean * .47, y + h)
        stem = CubicBezier(point(base, y), point(base, y + h * .37),
                           point(base + width * lean * .19, y + h * .73), top,
                           stroke_color=EARLY, stroke_width=3.8)
        stems.add(stem)
        if kind == "weed" and i % 2 == 0:
            stems.add(Ellipse(width=.23, height=.105, color=EARLY, stroke_width=0,
                              fill_opacity=.85).rotate(lean).move_to(top))
        if kind == "broomsedge" and i % 2 == 1:
            stems.add(Ellipse(width=.102, height=h * .24, color=EARLY, stroke_width=0,
                              fill_opacity=.92).rotate(-lean / 3).move_to(top))
    return stems


def blackberry(x, height, y=GROUND):
    stems = VGroup()
    for dx, fraction in ((-.58, .74), (-.24, .90), (.19, 1), (.55, .75)):
        end = point(x + dx, y + height * fraction)
        stems.add(CubicBezier(point(x, y), point(x + dx * .15, y + height * .7),
                              point(x + dx * .65, end[1]), end,
                              stroke_color=EARLY, stroke_width=3.5))
        for angle in (-.5, .5):
            stems.add(Ellipse(width=.35, height=.19, color=EARLY,
                              fill_opacity=.87, stroke_width=0).rotate(angle)
                      .move_to(end + RIGHT * (angle * .19)))
    return stems


def field_plants(stage):
    plants = VGroup()
    heights = {
        "mown": (.23, .31, .25, .29, .20, .22, .27),
        "mixed": (.46, .55, .41, .67, .43, .51, .39),
        "open": (.66, .83, .59, .80, .53, .66, .56),
        "tall": (.74, 1.29, .68, 1.38, .62, .55, .47),
        "young": (.69, 1.20, .67, 1.26, .51, .41, .40),
        "shade": (.25, .51, .28, .56, .19, .18, .20),
    }[stage]
    for i, (x, h) in enumerate(zip(LANDMARKS, heights)):
        if i == 3 and stage in ("tall", "young", "shade"):
            plants.add(blackberry(x, h))
        else:
            kind = "broomsedge" if i == 1 and stage in ("tall", "young", "shade") else (
                "weed" if i % 2 and stage != "mown" else "grass"
            )
            plants.add(blade_patch(x, h, kind=kind))
    return plants


def pine_tree(x, h, w, y=GROUND):
    """Pines retain their ground anchors while their distinct crowns grow."""
    trunk = filled([(x - w * .065, y), (x + w * .065, y),
                    (x + w * .026, y + h * .78), (x - w * .026, y + h * .78)],
                   SOIL)
    crown = VGroup()
    tones = (interpolate_color(ManimColor(PINE), ManimColor(BG), .28),
             interpolate_color(ManimColor(PINE), ManimColor(BG), .14), ManimColor(PINE))
    for (base, apex, spread), color in zip(((.30, .78, 1), (.50, .91, .76),
                                          (.68, 1, .49)), tones):
        half = w * spread / 2
        crown.add(filled([(x - half, y + base * h), (x - half * .58, y + (base + .14) * h),
                          (x, y + apex * h), (x + half * .58, y + (base + .14) * h),
                          (x + half, y + base * h), (x, y + (base - .025) * h)],
                         color, .95, 1.25, PINE))
    return VGroup(trunk, crown)


def pine_stand(stage):
    params = {
        "arriving": ((.50, .26), (.66, .33), (.76, .39), (.89, .49), (2.52, 1.38), (2.83, 1.60)),
        "young": ((1.15, .62), (1.42, .75), (1.60, .89), (1.93, 1.08), (3.10, 1.80), (3.28, 1.98)),
        "closing": ((2.45, 1.75), (2.72, 1.88), (2.90, 1.94), (3.15, 2.02), (3.45, 2.10), (3.55, 2.16)),
        "closed": ((3.53, 2.34), (3.75, 2.42), (3.62, 2.36), (3.88, 2.46), (3.73, 2.48), (3.86, 2.47)),
    }[stage]
    return VGroup(*(pine_tree(x, h, w) for x, (h, w) in zip(PINE_X, params)))


def hardwood_tree(x, h, w, y=GROUND, variant=0):
    trunk = filled([(x - w * .057, y), (x + w * .066, y),
                    (x + w * .024, y + h * .81), (x - w * .02, y + h * .81)], SOIL)
    branches = VGroup(*(Line(point(x, y + .39 * h), point(x + w * dx, y + h * dy),
                             color=SOIL, stroke_width=3)
                        for dx, dy in ((-.31, .68), (.30, .73))))
    leaves = VGroup()
    tips = ((-.28, .70, .30, .31), (.25, .72, .34, .34), (-.12, .84, .33, .32),
            (.16, .87, .28, .26))
    for i, (dx, dy, radius_x, radius_y) in enumerate(tips):
        color = interpolate_color(ManimColor(HARDWOOD), ManimColor(SOIL), .13 * (3 - i))
        ellipse = Ellipse(width=w * radius_x * 2, height=h * radius_y, stroke_color=HARDWOOD,
                          stroke_width=1.4, fill_color=color, fill_opacity=.93)
        leaves.add(ellipse.rotate((-.16 if i % 2 == 0 else .16) + variant * .08)
                   .move_to(point(x + w * dx, y + h * dy)))
    return VGroup(trunk, branches, leaves)


def snag():
    x = PINE_X[3]
    h = 2.55
    trunk = filled([(x - .095, GROUND), (x + .12, GROUND), (x + .035, GROUND + h),
                    (x - .08, GROUND + h - .10)], SOIL)
    return VGroup(trunk, *[Line(point(x, GROUND + sy), point(x + dx, GROUND + ey),
                                color=SOIL, stroke_width=4)
                           for sy, dx, ey in ((1.52, -.41, 1.97), (1.84, .34, 2.17),
                                              (2.22, -.21, 2.51))])


def buried_seeds():
    return VGroup(*(Dot(point(x, GROUND - .32 - .19 * (i % 3)), radius=.092, color=EARLY)
                    for i, x in enumerate(SEED_X)))


def mower():
    shell = filled([(-.81, .16), (.52, .16), (.69, .34), (.42, .47),
                    (-.63, .47), (-.83, .33)], RED)
    engine = RoundedRectangle(width=.56, height=.24, corner_radius=.06,
                              fill_color=RED, fill_opacity=.85, stroke_width=0).move_to(point(-.26, .53))
    wheels = VGroup(*(VGroup(Circle(.165, color=TEXT, stroke_width=3,
                                   fill_color=BG, fill_opacity=1),
                             Dot(radius=.042, color=GREY)).move_to(point(x, .16))
                      for x in (-.58, .43)))
    handle = VGroup(Line(point(.38, .43), point(1.10, 1.13), color=RED, stroke_width=5),
                    Line(point(.91, 1.13), point(1.26, 1.13), color=RED, stroke_width=5))
    return VGroup(shell, engine, wheels, handle).shift(point(-3.62, GROUND))


def bird():
    outline = filled([(-.5, .08), (-.15, .17), (.08, .32), (.02, .06),
                      (.36, .04), (.48, -.06), (.24, -.07), (.01, -.18),
                      (-.21, -.15), (-.43, -.27), (-.30, -.05)], TEXT, .92)
    return outline.move_to(point(5.68, 1.85))


def gauge(tracker, title, color, x, y, width=2.90):
    """Qualitative fill inside its track, driven by the same state as the picture."""
    box = RoundedRectangle(width=width, height=.91, corner_radius=.12, stroke_color=color,
                           stroke_width=1.4, fill_color=BG, fill_opacity=1).move_to(point(x, y))
    text = label(title, x, y + .19, TEXT, 28)
    rail = RoundedRectangle(width=width - .35, height=.14, corner_radius=.06,
                            stroke_width=0, fill_color=color, fill_opacity=.24).move_to(point(x, y - .22))
    def filled_track():
        w = rail.width * max(.003, tracker.get_value())
        return Rectangle(width=w, height=rail.height, stroke_width=0,
                         fill_color=color, fill_opacity=1).align_to(rail, LEFT).set_y(rail.get_y())
    return VGroup(box, text, rail, always_redraw(filled_track))


def field_label(text, x, y, color, size=32):
    item = boxed_label(text, color, size=size, pad=.15)
    item.box.set_fill(BG, opacity=.93)
    return item.move_to(point(x, y))


def pair_labels():
    return VGroup(field_label("Pine", -2.16, -2.10, PINE, 34),
                  field_label("Hardwood", 1.02, -2.10, HARDWOOD, 34))


def shade_world():
    """One continuous understory, including the exact prediction and reveal landmarks."""
    understory = field_plants("shade")
    trees = pine_stand("closed")
    pine = pine_tree(-2.16, 1.78, 1.24)
    hardwood = hardwood_tree(1.02, 1.73, 1.51)
    second = hardwood_tree(-4.16, .80, .58)
    return field(PAIR_LIGHT), understory, trees, pine, hardwood, second


def pair_focus(trees):
    return VGroup(*[trees[i] for i in (0, 1, 4, 5)])


def prediction():
    mark = label("?", -.83, -.58, LIGHT, 55)
    card = question_card(QUESTION, size=38, y=-3.19, max_w=8.9).set_z_index(2)
    frame = SurroundingRectangle(card, corner_radius=.14, buff=.20, color=LIGHT,
                                 stroke_width=2.4, fill_color=LIGHT, fill_opacity=.33)
    return mark, card, frame


def causal_ribbon(short=False):
    words = ("Growth", "Light changes", "Different survival") if short else (
        "Organisms grow", "Conditions change", "Suited species\ncan increase"
    )
    blocks = VGroup(*(field_label(word, 0, 0, color, 29)
                      for word, color in zip(words, (EARLY, LIGHT, HARDWOOD))))
    blocks.arrange(RIGHT, buff=.88).move_to(point(0, 3.24))
    arrows = VGroup(*(Arrow(a.get_right(), b.get_left(), buff=.20, color=BLUE, stroke_width=3.6,
                            max_tip_length_to_length_ratio=.20)
                      for a, b in zip(blocks, blocks[1:])))
    return blocks, arrows


def changed_world(mixed=False):
    land, plants, trees, pine, hardwood, second = shade_world()
    land[1].become(sunlight(PAIR_LIGHT, gap=True))
    trees[3].become(snag())
    pine.become(pine_tree(-2.16, 1.30, .91))
    hardwood.become(hardwood_tree(1.02, 3.50 if mixed else 3.04, 2.25 if mixed else 1.95))
    second.become(hardwood_tree(-4.16, 2.64 if mixed else .80, 1.44 if mixed else .58))
    extra = hardwood_tree(3.64, 2.30, 1.16) if mixed else VGroup()
    return VGroup(land, plants, trees, pine, hardwood, second, extra)


class S00Hook(SpokenScene):
    def construct(self):
        land = field(.72, phase=-1)
        grass = field_plants("mown")
        mow = mower()
        self.add(land, grass, mow, schematic())
        self.at("If mowing stops")
        self.play(Transform(land[1], sunlight(.87, phase=-.25)), run_time=2.25)
        self.at("sunny field")
        self.play(Transform(land[1], sunlight(1)), run_time=2.1)
        self.at("Watch one Virginia")
        place = label("Virginia Piedmont", 0, 2.50, TEXT, 38)
        self.play(FadeIn(place), run_time=.60)
        self.at("The mower leaves", lead=.38)
        self.play(mow.animate.shift(LEFT * 2.05), FadeOut(place), run_time=1.48)
        self.play(FadeOut(mow, shift=LEFT * .17), run_time=.54)

        self.at("Seeds already in soil", lead=.3)
        seeds = buried_seeds()
        self.play(LaggedStart(*(GrowFromCenter(seed) for seed in seeds), lag_ratio=.12),
                  run_time=.63)
        rising = VGroup(seeds[1], seeds[3], seeds[5])
        self.play(*(seed.animate.scale(1.45).shift(UP * .82) for seed in rising), run_time=1.05)
        self.at("others arrive by wind")
        incoming = VGroup(*(Dot(point(6.15 - .20 * i, .88 + .21 * (i % 2)),
                                radius=.10, color=EARLY) for i in range(5)))
        self.play(FadeIn(incoming), run_time=.24)
        self.play(incoming.animate.shift(LEFT * 1.72 + DOWN * .76), run_time=.70)
        self.at("or birds")
        carrier = bird().scale(1.34)
        carried = Dot(point(5.82, 1.73), radius=.069, color=EARLY)
        flight = VGroup(carrier, carried)
        self.play(FadeIn(flight, shift=LEFT * .21), run_time=.25)
        self.play(flight.animate.shift(LEFT * 2.18),
                  incoming.animate.shift(LEFT * .9 + DOWN * .94), run_time=.63)
        self.play(FadeOut(carrier, shift=LEFT * .3),
                  carried.animate.shift(LEFT * .21 + DOWN * 2.05), run_time=.52)
        self.finish()


class S01Title(TitleCard):
    TITLE = "How a Field Changes Its Future"
    LESSON = "Succession in Virginia"

    def construct(self):
        land = field()
        grass = field_plants("mown")
        stayed = VGroup(*(seed for i, seed in enumerate(buried_seeds()) if i not in (1, 3, 5)))
        rising = VGroup(*(Dot(point(x, GROUND + .09), color=EARLY, radius=.064)
                          for x in (SEED_X[1], SEED_X[3], SEED_X[5], 3.43, 3.35, 3.62)))
        self.add(land, grass, stayed, rising, schematic())
        title = fit_text(self.TITLE, max_w=11.7, size=50, min_size=36, font=TITLE_FONT)
        lesson = T(self.LESSON, size=31, color=LIGHT)
        card = VGroup(lesson, title).arrange(DOWN, buff=.25).move_to(point(0, 1.53))
        self.play(FadeIn(card), rising.animate.shift(DOWN * .19), run_time=.40)
        self.play(Transform(grass, field_plants("mixed")), FadeOut(rising, shift=DOWN * .12),
                  run_time=1.20)
        self.play(FadeOut(card), FadeOut(stayed), run_time=.40)


class S02Name(SpokenScene):
    def construct(self):
        land = field()
        plants = field_plants("mixed")
        self.add(land, plants, schematic())
        self.at("Many populations")
        highlights = VGroup(*(Ellipse(width=1.55, height=.47, color=BLUE, stroke_width=2.6)
                              .move_to(point(LANDMARKS[i], GROUND - .08)) for i in (0, 3, 5)))
        self.play(LaggedStart(*(Create(spot) for spot in highlights), lag_ratio=.54),
                  run_time=2.03)
        self.at("forming a community")
        brace = Brace(plants, UP, buff=.16, color=BLUE)
        name = place_label(T("Community", 34, BLUE), brace, dirs=(UP,), buff=.21)
        self.play(FadeOut(highlights), GrowFromCenter(brace), run_time=.62)
        self.play(FadeIn(name), run_time=.40)

        self.at("Ecological succession")
        topic = label("Ecological succession", 0, 2.64, TEXT, 39)
        self.play(FadeOut(brace), FadeOut(name), run_time=.45)
        self.play(FadeIn(topic), run_time=.47)
        self.at("over years to centuries", lead=.52)
        arrow = Arrow(point(-5.6, 1.0), point(5.6, 1.0), buff=0, color=BLUE, stroke_width=4,
                      max_tip_length_to_length_ratio=.03)
        self.play(GrowArrow(arrow), run_time=2.05)
        self.at("which species live")
        open_plants = field_plants("open")
        broomsedge = blade_patch(LANDMARKS[5], 1.78, kind="broomsedge")
        bramble = blackberry(LANDMARKS[6], 1.72)
        self.play(*(Transform(old, new, run_time=2.7)
                    for old, new in zip(plants[:-2], open_plants[:-2])),
                  FadeOut(plants[5], run_time=.72), FadeOut(plants[6], run_time=.72),
                  LaggedStart(GrowFromPoint(broomsedge, point(LANDMARKS[5], GROUND)),
                              GrowFromPoint(bramble, point(LANDMARKS[6], GROUND)),
                              lag_ratio=.34, run_time=2.08))
        self.at("general pattern")
        general = label("General pattern", 0, 1.60, BLUE, 32)
        self.play(FadeIn(general), run_time=.53)
        self.at("fixed schedule", lead=.45)
        varies = label("Timing varies", 0, .32, TEXT, 30)
        self.play(FadeIn(varies), run_time=.55)
        self.finish()


class S03Open(SpokenScene):
    def construct(self):
        land = field()
        plants = field_plants("open")
        self.add(land, plants, schematic())
        self.at("Weeds and grasses")
        self.play(Transform(plants, field_plants("tall")), run_time=2.62)
        weeds = field_label("Weeds and grasses", -3.45, -2.04, EARLY)
        self.play(FadeIn(weeds), run_time=.48)

        self.at("Broomsedge and blackberry", lead=.5)
        tall = field_plants("tall")
        taller = VGroup(blade_patch(LANDMARKS[1], 1.65, kind="broomsedge"),
                        blackberry(LANDMARKS[3], 1.69))
        broomsedge = label("Broomsedge", -3.5, 1.03, EARLY)
        bramble = label("Blackberry", -.05, 1.03, EARLY)
        self.play(FadeOut(weeds), Transform(plants[1], taller[0]), run_time=.96)
        self.play(FadeIn(broomsedge), Transform(plants[3], taller[1]), run_time=1.03)
        self.play(FadeIn(bramble), run_time=.54)

        self.at("Pine seedlings", lead=.40)
        pines = pine_stand("arriving")
        self.play(FadeOut(broomsedge), FadeOut(bramble), FadeIn(pines[4:]), run_time=.49)
        self.play(LaggedStart(*(GrowFromPoint(tree, point(x, GROUND))
                                for x, tree in reversed(list(zip(PINE_X[:4], pines[:4])))),
                              lag_ratio=.24), run_time=2.52)
        young = field_label("Pine seedlings", -1.98, -2.06, PINE)
        seed_trees = field_label("Seed trees", 4.13, -2.06, PINE)
        self.play(FadeIn(young), FadeIn(seed_trees), run_time=.48)

        self.at("Their crowns", lead=.36)
        self.play(Transform(pines, pine_stand("young")), Transform(plants, tall),
                  run_time=2.36)
        self.at("sunny field begins", lead=.30)
        self.play(Transform(pines, pine_stand("closing")),
                  Transform(plants, field_plants("young")), FadeOut(young), FadeOut(seed_trees),
                  run_time=2.48)
        self.finish()


class S04Canopy(SpokenScene):
    def construct(self):
        land = field()
        plants = field_plants("young")
        pines = pine_stand("closing")
        self.add(land, plants, pines, schematic())
        self.at("The pines grow")
        self.play(Transform(pines, pine_stand("closed")), run_time=2.24)
        self.play(FadeIn(canopy := label("Pine canopy", 0, 3.15, PINE, 34)), run_time=.52)
        self.at("blocks much", lead=.56)
        light = ValueTracker(1)
        meter = gauge(light, "Ground light", LIGHT, 4.58, -2.06)
        rays = land[1]
        rays.add_updater(lambda mob: mob.become(sunlight(light.get_value())))
        self.play(light.animate.set_value(.43), run_time=2.29)
        self.at("Near the ground", lead=.3)
        self.play(FadeIn(meter), run_time=.48)
        self.play(light.animate.set_value(PAIR_LIGHT),
                  Transform(plants, field_plants("shade")), run_time=2.10)
        rays.clear_updaters()

        self.at("New pine seedlings", lead=.42)
        _, _, _, pine, hardwood, second = shade_world()
        self.play(GrowFromPoint(pine, point(-2.16, GROUND)), run_time=1.25, rate_func=rush_from)
        self.at("grow poorly")
        pine_name = field_label("Slow pine growth", -2.86, -2.09, PINE, 29)
        self.play(FadeIn(pine_name), run_time=.43)
        self.at("young hardwoods", lead=.69)
        self.play(FadeOut(pine_name), FadeOut(canopy), run_time=.47)
        self.play(LaggedStart(GrowFromPoint(hardwood, point(1.02, GROUND)),
                              GrowFromPoint(second, point(-4.16, GROUND)), lag_ratio=.30),
                  run_time=1.66)
        self.at("survive below", lead=.50)
        shade = field_label("Can survive shade", .70, -2.10, HARDWOOD, 30)
        self.play(FadeIn(shade), run_time=.54)
        self.finish()


class S05Predict(SpokenScene):
    def construct(self):
        land, plants, trees, pine, hardwood, second = shade_world()
        meter = gauge(ValueTracker(PAIR_LIGHT), "Ground light", LIGHT, 4.58, -2.06)
        old = field_label("Can survive shade", .70, -2.10, HARDWOOD, 30)
        names = pair_labels()
        self.add(land, plants, trees, pine, hardwood, second, meter, old, schematic())
        self.at("Two seedlings")
        self.play(FadeOut(old), FadeOut(second),
                  plants.animate.fade(.62), pair_focus(trees).animate.fade(.69),
                  run_time=1.30)
        # Trace the two rooted silhouettes in place, preserving the canopy and soil landmarks.
        self.play(LaggedStart(
            ShowPassingFlash(pine[1][0].copy().set_stroke(PINE, 6), time_width=.6),
            ShowPassingFlash(hardwood[2][-1].copy().set_stroke(HARDWOOD, 6), time_width=.6),
            lag_ratio=.33), run_time=2.23)
        self.at("One is pine")
        self.play(FadeIn(names[0]), run_time=.59)
        self.at("one is hardwood")
        self.play(FadeIn(names[1]), run_time=.61)
        self.at("which is more likely")
        mark, q, prompt = prediction()
        self.play(GrowFromCenter(mark), run_time=.78)
        self.play(FadeIn(q), run_time=.75)
        self.at("Make your prediction", lead=.13)
        # A shared question highlights both options equally.
        self.play(DrawBorderThenFill(prompt), run_time=2.14, rate_func=linear)
        self.finish()


class S06Pause(NarratedScene):
    def construct(self):
        land, plants, trees, pine, hardwood, _ = shade_world()
        meter = gauge(ValueTracker(PAIR_LIGHT), "Ground light", LIGHT, 4.58, -2.06)
        pair_focus(trees).fade(.69)
        self.add(land, plants.fade(.62), trees, pine, hardwood, meter,
                 *pair_labels(), *prediction(), schematic())
        self.wait(self.narration_s)


class S07Reveal(SpokenScene):
    def construct(self):
        land, plants, pines, pine, hardwood, second = shade_world()
        light = ValueTracker(PAIR_LIGHT)
        meter = gauge(light, "Ground light", LIGHT, 4.58, -2.06)
        names = pair_labels()
        focus = pair_focus(pines).fade(.69)
        prompt = VGroup(*prediction())
        self.add(land, plants.fade(.62), pines, pine, hardwood, meter, *names, prompt, schematic())
        self.at("The pine seedling")
        self.play(Transform(pine, pine_tree(-2.16, 1.30, .91), run_time=1.55),
                  FadeOut(prompt, run_time=.40))
        self.at("the hardwood survives", lead=.36)
        self.play(ShowPassingFlash(hardwood[2][-1].copy().set_stroke(HARDWOOD, 6), time_width=.60),
                  run_time=1.15)
        self.at("Later an old pine", lead=.75)
        self.play(Transform(focus, pair_focus(pine_stand("closed"))), run_time=.64)
        self.at("pine dies", lead=.48)
        old = pines[3]
        self.play(FadeOut(old[1]), Transform(old[0], snag()[0]),
                  FadeOut(names[0]), FadeOut(names[1]), run_time=1.14)
        hardwood.set_z_index(1)
        self.play(FadeIn(VGroup(*snag()[1:])), run_time=.47)
        self.at("opens a bright gap", lead=.27)
        self.play(Transform(land[1], sunlight(PAIR_LIGHT, gap=True)),
                  light.animate.set_value(.69), run_time=1.77)
        self.at("hardwood grows faster", lead=.42)
        self.play(Transform(hardwood, hardwood_tree(1.02, 3.04, 1.95)), run_time=2.86)
        self.at("No plant planned")
        self.play(FadeIn(second), Transform(plants, field_plants("shade")), run_time=.73)

        blocks, arrows = causal_ribbon(short=True)
        self.at("Growth altered conditions", lead=.60)
        self.play(FadeIn(blocks[0]), run_time=.55)
        self.play(GrowArrow(arrows[0]), run_time=.42)
        self.play(FadeIn(blocks[1]), run_time=.51)
        self.at("changing which plants")
        self.play(GrowArrow(arrows[1]), run_time=.56)
        self.play(FadeIn(blocks[2]), run_time=.62)
        self.finish()


def root_system(x, y, size=1):
    paths = VGroup()
    for points in (((0, 0), (.03, -.25), (-.13, -.55), (-.06, -.89)),
                   ((.03, -.25), (.25, -.35), (.38, -.62)),
                   ((-.13, -.55), (-.32, -.68), (-.48, -.91)),
                   ((-.06, -.71), (.13, -.83), (.21, -1.05))):
        paths.add(VMobject(stroke_color="#DAB48B", stroke_width=2.7).set_points_as_corners(
            [point(x + dx * size, y + dy * size) for dx, dy in points]
        ))
    return paths


class S08Rule(SpokenScene):
    def construct(self):
        land, plants, pines, pine, hardwood, second, _ = changed_world()
        light = ValueTracker(.69)
        meter = gauge(light, "Ground light", LIGHT, 4.58, -2.06)
        old_blocks, old_arrows = causal_ribbon(short=True)
        blocks, arrows = causal_ribbon()
        self.add(land, plants, pines, pine, hardwood, second, meter,
                 *old_blocks, *old_arrows, schematic())
        self.at("Organisms change conditions")
        self.play(FadeOut(VGroup(*old_blocks, *old_arrows)), run_time=.36)
        self.play(FadeIn(blocks[0]), run_time=.50)
        self.play(GrowArrow(arrows[0]), FadeIn(blocks[1]), run_time=.60)
        self.at("so suited species", lead=.40)
        self.play(GrowArrow(arrows[1]), run_time=.64)
        self.play(FadeIn(blocks[2]), run_time=.57)
        self.play(Transform(second, hardwood_tree(-4.16, 1.63, .96)), run_time=1.69)

        self.at("pine growth changed light", lead=.40)
        self.play(Indicate(pines[2][1], color=PINE, scale_factor=1.035),
                  Transform(land[1], sunlight(.12, gap=True)),
                  light.animate.set_value(.60), run_time=1.96)
        self.at("In other places")
        roots = VGroup(root_system(-4.16, GROUND, .96), root_system(1.02, GROUND, 1.11))
        soil = caption("Plants can change soil", size=31, y=-3.17)
        enriched = land[2][1].copy().set_fill(SOIL, opacity=.73)
        self.play(FadeOut(meter), run_time=.40)
        self.play(LaggedStart(*(Create(path) for path in roots), lag_ratio=.31), run_time=1.25)
        self.at("also change soil")
        self.play(FadeIn(enriched), FadeIn(soil), run_time=1.50)
        self.at("from survival and growth", lead=.46)
        self.play(FadeOut(soil), FadeOut(roots), FadeOut(enriched), run_time=.61)
        extra = hardwood_tree(3.64, 2.30, 1.16)
        self.play(Transform(second, hardwood_tree(-4.16, 2.64, 1.44)),
                  Transform(hardwood, hardwood_tree(1.02, 3.50, 2.25)), run_time=2.13)
        self.play(GrowFromPoint(extra, point(3.64, GROUND)),
                  Transform(land[1], sunlight(PAIR_LIGHT, gap=True)), run_time=2.08)
        self.finish()


PANEL_Y = -.43
PANEL_BOTTOM = -2.57
SOIL_PANEL = "#30261F"
ROCK_PANEL = "#264152"


def starting_surfaces():
    panels = TwoPanel("Secondary succession", "Primary succession", colors=(LIGHT, BLUE),
                      top=3.28, bottom=-2.85, gap=.50, width=12.8, size=34)
    left = terrain(-6.04, -.55, PANEL_Y, PANEL_BOTTOM)
    right = terrain(.55, 6.04, PANEL_Y, PANEL_BOTTOM, rock=True)
    panels.left_frame.set_z_index(-2)
    panels.right_frame.set_z_index(-2)
    return panels, left, right


def show_surfaces(panels):
    panels.left_frame.set_fill(SOIL_PANEL, opacity=.92)
    panels.right_frame.set_fill(ROCK_PANEL, opacity=.92)
    return panels


def field_surface_details():
    plants = VGroup(blade_patch(-5.10, .90, y=PANEL_Y, kind="weed"),
                    blade_patch(-3.42, 1.08, y=PANEL_Y, kind="broomsedge"),
                    blackberry(-1.62, .80, y=PANEL_Y))
    roots = VGroup(*(root_system(x, PANEL_Y, s)
                     for x, s in ((-5.10, 1.70), (-3.42, 1.80), (-1.62, 1.55))))
    seeds = VGroup(*(Dot(point(x, y), radius=.071, color=EARLY)
                     for x, y in ((-5.68, -.92), (-4.53, -1.11), (-3.96, -.89),
                                  (-2.58, -1.44), (-2.18, -.79), (-1.02, -1.15))))
    nutrients = VGroup(*(Dot(point(x, y), radius=.045, color=LIGHT)
                         for x, y in ((-5.50, -1.72), (-4.65, -1.48), (-3.96, -2.02),
                                      (-3.05, -1.20), (-2.46, -1.87), (-1.08, -1.62))))
    return plants, roots, seeds, nutrients


def pioneer_label():
    return field_label("Pioneers", 2.65, .72, EARLY, 33)


def rock_pioneers(grown=False):
    x = (.97, 1.31, 1.63, 1.85, 2.14, 2.45, 2.90, 3.27, 3.49)
    lichen = VGroup(*(Ellipse(width=(.80 if grown else .24) * (1 + i * .03),
                              height=.27 if grown else .085, stroke_width=0, color=EARLY,
                              fill_opacity=.88).rotate((-1) ** i * .17)
                      .move_to(point(cx, PANEL_Y + .026 + .055 * (i % 2)))
                      for i, cx in enumerate(x)))
    moss = VGroup()
    for cx, h in ((1.44, .57), (2.22, .50), (3.20, .61)):
        width = .90 if grown else .33
        cushion = Ellipse(width=width, height=.34 if grown else .10, color=EARLY,
                          stroke_width=0, fill_opacity=.81).move_to(point(cx, PANEL_Y + .14))
        moss.add(VGroup(cushion, blade_patch(cx, h if grown else h * .40, width=width, y=PANEL_Y)))
    return VGroup(lichen, moss).set_z_index(1)


def new_soil(initial=False):
    """A first deposit beneath the pioneers, then a thicker layer at the same site."""
    profile = [(.67, -.02), (1.22, .12), (2.51, .22), (3.71, .24),
               (4.02, .03), (3.49, -.29), (1.50, -.24), (.70, -.12)]
    if initial:
        profile = [(.95, -.05), (1.39, .015), (2.51, .085), (3.22, .045),
                   (3.61, -.06), (3.15, -.17), (1.55, -.15), (1.02, -.10)]
    return filled([(x, PANEL_Y + dy) for x, dy in profile], SOIL, 1, 2, "#C7976C")


def gravel_patch():
    bed = filled([(3.83, PANEL_Y - .18), (4.07, PANEL_Y + .10), (4.70, PANEL_Y + .13),
                  (5.52, PANEL_Y + .18), (6.02, PANEL_Y + .04), (5.98, PANEL_Y - .47),
                  (4.45, PANEL_Y - .54)], ROCK, .97, 1.3, GREY)
    gravel = VGroup(bed)
    for i in range(9):
        x = 4.06 + .211 * i
        y = PANEL_Y + .054 + .07 * (i % 3)
        gravel.add(filled([(x - .16, y - .10), (x - .10, y + .05), (x + .07, y + .08),
                           (x + .18, y - .08)], ROCK, .91, 1.15, GREY))
    return gravel


class S09Soil(SpokenScene):
    def construct(self):
        land, plants, trees, pine, hardwood, second, extra = changed_world(mixed=True)
        blocks, arrows = causal_ribbon()
        self.add(land, plants, trees, pine, hardwood, second, extra, *blocks, *arrows, schematic())
        self.at("compare two starting", lead=.42)
        panels, left, right = starting_surfaces()
        # The one cross-section divides into the two different starting surfaces.
        carried = land[2]
        right_surface = carried.copy()
        self.add(right_surface)
        self.play(FadeOut(VGroup(*blocks, *arrows)), run_time=.38)
        self.play(FadeOut(VGroup(*land[:2], plants, trees, pine, hardwood, second, extra)),
                  Transform(carried, left), Transform(right_surface, right),
                  Create(panels.left_frame), Create(panels.right_frame), run_time=1.79)
        self.at("An abandoned field", lead=.36)
        field_growth, roots, seeds, nutrients = field_surface_details()
        self.play(LaggedStart(*(GrowFromPoint(patch, point(x, PANEL_Y))
                                for patch, x in zip(field_growth, (-5.10, -3.42, -1.62))),
                              lag_ratio=.22), run_time=1.62)
        self.at("nutrients seeds", lead=.45)
        self.play(FadeIn(nutrients), run_time=.64)
        self.play(LaggedStart(*(GrowFromCenter(seed) for seed in seeds), lag_ratio=.15), run_time=.68)
        self.play(LaggedStart(*(Create(root) for root in roots), lag_ratio=.26), run_time=1.18)
        self.at("begins secondary succession", lead=.32)
        self.play(FadeIn(panels.left_head),
                  panels.left_frame.animate.set_fill(SOIL_PANEL, opacity=.92), run_time=.93)
        left_name = label("Soil remains", -3.19, 1.32, TEXT, 32)
        self.play(FadeIn(left_name), run_time=.60)

        self.at("Bear rock has", lead=.55)
        right_name = label("Bare rock", 3.30, 1.55, TEXT, 32)
        self.play(panels.right_frame.animate.set_fill("#202A36", opacity=.92),
                  FadeIn(right_name, run_time=.58), run_time=1.64)
        self.at("Primary succession", lead=.30)
        self.play(FadeIn(panels.right_head), run_time=.61)
        self.at("pioneer species", lead=.44)
        pioneers = rock_pioneers()
        self.play(panels.right_frame.animate.set_fill(ROCK_PANEL, opacity=.92),
                  LaggedStart(*(GrowFromCenter(patch) for patch in pioneers[0]), lag_ratio=.24),
                  run_time=1.02)
        self.play(GrowFromEdge(pioneers[1], DOWN), run_time=.68)
        self.at("start building soil", lead=.43)
        self.play(GrowFromEdge(new_soil(initial=True), UP, run_time=1.25),
                  FadeOut(right_name, run_time=.40), FadeIn(pioneer_label(), run_time=.58))
        self.finish()


def hardy_patch(x, height, width):
    leaves = VGroup()
    for i, angle in enumerate((-.87, -.43, -.17, .28, .65)):
        y = PANEL_Y + height * (.38 + .11 * (i % 3))
        leaf = Ellipse(width=width * .32, height=height * (.63 + .12 * (i % 2)),
                       color=EARLY, stroke_color="#A0DB91", stroke_width=1.1,
                       fill_opacity=.93).rotate(-angle)
        leaves.add(leaf.move_to(point(x + angle * width * .51, y)))
    return leaves


def rock_progress():
    right_ground = VGroup(terrain(.55, 6.04, PANEL_Y, PANEL_BOTTOM, rock=True),
                          rock_pioneers(grown=True), gravel_patch())
    rocky_plants = VGroup(hardy_patch(4.48, 1.11, .73), hardy_patch(5.36, .88, .68))
    return right_ground, rocky_plants, new_soil()


def comparison_end():
    panels, left, _ = starting_surfaces()
    _, _, seeds, nutrients = field_surface_details()
    right, hardy, band = rock_progress()
    forest = VGroup(pine_tree(-5.02, 2.32, 1.48, y=PANEL_Y),
                    pine_tree(-3.39, 2.47, 1.52, y=PANEL_Y),
                    hardwood_tree(-1.71, 1.80, 1.29, y=PANEL_Y))
    left_meter = gauge(ValueTracker(.91), "Usually faster", LIGHT, -3.32, -1.89, 3.05)
    right_meter = gauge(ValueTracker(.37), "Usually slower", BLUE, 3.28, -1.89, 3.05)
    return show_surfaces(panels), VGroup(left, seeds, nutrients), VGroup(right, hardy, band), forest, left_meter, right_meter


class S10Rock(SpokenScene):
    def construct(self):
        panels, left, right = starting_surfaces()
        plants, roots, seeds, nutrients = field_surface_details()
        left_name = label("Soil remains", -3.19, 1.32, TEXT, 32)
        pioneers = rock_pioneers()
        target, hardy, band = rock_progress()
        pioneers_name = pioneer_label()
        soil_layer = new_soil(initial=True)
        self.add(show_surfaces(panels), left, right, plants, roots, seeds, nutrients, left_name,
                 soil_layer, pioneers, pioneers_name, schematic())
        self.at("On bare rock")
        self.play(Transform(pioneers[0], target[1][0]), run_time=1.55)
        lichen = boxed_label("Lichens and mosses", EARLY, size=30, fill_opacity=.26).move_to(point(2.94, .76))
        self.play(Transform(pioneers[1], target[1][1]), run_time=.88)
        self.at("lichens and mosses", lead=.12)
        self.play(swap(pioneers_name, lichen, run_time=.61))

        self.at("Glacial gravel", lead=.40)
        self.play(FadeIn(target[2]), FadeOut(lichen), run_time=.68)
        self.play(LaggedStart(GrowFromPoint(hardy[0], point(4.49, PANEL_Y)),
                              GrowFromPoint(hardy[1], point(5.31, PANEL_Y)),
                              lag_ratio=.40), run_time=1.78)
        gravel_name = label("Glacial gravel", 3.47, 1.38, TEXT, 30)
        self.play(FadeIn(gravel_name), run_time=.44)

        self.at("Soil develops slowly", lead=.39)
        self.play(FadeOut(gravel_name), run_time=.30)
        self.play(Transform(soil_layer, band), run_time=1.54)
        thin_soil = field_label("Thin soil forms", 2.64, 1.12, SOIL_LABEL, 30)
        self.play(FadeIn(thin_soil), run_time=.50)
        forest = comparison_end()[3]
        self.at("rooted plants can")
        self.play(Transform(plants, VGroup(blade_patch(-5.10, 1.24, y=PANEL_Y, kind="weed"),
                                          blade_patch(-3.42, 1.41, y=PANEL_Y, kind="broomsedge"),
                                          blackberry(-1.62, 1.10, y=PANEL_Y))), run_time=1.72)

        self.at("Starting with soil", lead=.26)
        left_value, right_value = ValueTracker(.15), ValueTracker(.15)
        left_meter = gauge(left_value, "Usually faster", LIGHT, -3.32, -1.89, 3.05)
        right_meter = gauge(right_value, "Usually slower", BLUE, 3.28, -1.89, 3.05)
        self.play(FadeOut(left_name), FadeOut(roots), FadeOut(thin_soil), run_time=.35)
        self.play(FadeIn(left_meter), FadeIn(right_meter), run_time=.43)
        self.play(Transform(plants, forest), left_value.animate.set_value(.91),
                  right_value.animate.set_value(.37), run_time=4.13)
        self.finish()


def route_landscape(late=False):
    land = field(.62 if late else .76, gap=True)
    grass = VGroup(blade_patch(-5.47, .78, kind="weed"), blade_patch(-4.48, .95, kind="broomsedge"))
    pines = VGroup(pine_tree(-2.83, 2.85, 1.64), pine_tree(-1.44, 3.19, 1.86),
                   pine_tree(.12, 3.55, 1.93))
    woods = VGroup(hardwood_tree(1.42, 2.48 if late else 1.53, 1.64 if late else .95),
                   hardwood_tree(3.05, 3.42 if late else 1.91, 2.33 if late else 1.17, variant=2),
                   hardwood_tree(4.94, 3.57 if late else 2.02, 2.17 if late else 1.24, variant=-2))
    return land, grass, pines, woods


def route_arrows():
    line = Arrow(point(-5.57, 2.89), point(5.77, 2.89), buff=0, color=BLUE,
                 stroke_width=4, max_tip_length_to_length_ratio=.036)
    branches = VGroup(*(
        Arrow(point(x, 2.89), point(end, y), buff=0, color=BLUE, stroke_width=2.7,
              max_tip_length_to_length_ratio=.16).set_opacity(.58)
        for x, end, y in ((-3.19, -.63, 3.53), (-1.58, .98, 2.42),
                          (.62, 3.25, 3.48), (2.92, 5.69, 2.52))
    ))
    return line, branches


def route_factors():
    return VGroup(*(boxed_label(word, color, size=29, pad=.14, fill_opacity=.20).move_to(point(x, -3.19))
                    for word, color, x in (("Seeds", EARLY, -5.32), ("Soil", SOIL_LABEL, -3.05),
                                           ("Climate", BLUE, -.66), ("Disturbance", RED, 2.22))))


class S11Tendency(SpokenScene):
    def construct(self):
        panels, left, right, forest, left_meter, right_meter = comparison_end()
        land, grass, pines, hardwoods = route_landscape()
        late = route_landscape(late=True)
        line, branches = route_arrows()
        self.add(panels, left, right, forest, left_meter, right_meter, schematic())
        self.at("Back in the old field")
        self.play(FadeOut(VGroup(panels.left_head, panels.right_head, left_meter, right_meter)),
                  run_time=.27)
        self.play(FadeOut(VGroup(panels.left_frame, panels.right_frame, left[1:], right, forest)),
                  Transform(left[0], land[2]),
                  FadeIn(VGroup(*land[:2], grass, pines, hardwoods)), run_time=.53)
        self.remove(left[0])
        self.add(land[2])
        self.bring_to_back(land[2], *land[:2])
        self.at("pines may give way", lead=.32)
        self.play(GrowArrow(line), run_time=.93)
        self.play(Transform(hardwoods, late[3]), Transform(land[1], late[0][1]), run_time=2.19)

        self.at("In most of Virginia")
        model = label("Oak-hickory forest", .0, -1.79, HARDWOOD, 35)
        scope = label("Model late stage in most of Virginia", .0, -2.34, TEXT, 29)
        self.play(FadeIn(scope), run_time=.61)
        self.at("ochickery forest", lead=.32)
        self.play(FadeIn(model), run_time=.62)
        self.play(Indicate(hardwoods[1][2], color=HARDWOOD, scale_factor=1.035), run_time=1.49)

        self.at("Yet nearby seeds", lead=.47)
        factors = route_factors()
        self.play(FadeOut(model), FadeOut(scope), run_time=.50)
        self.play(GrowArrow(branches[0]), FadeIn(factors[0]), run_time=.64)
        self.at("soil climate", lead=.43)
        self.play(GrowArrow(branches[1]), FadeIn(factors[1]), run_time=.57)
        self.at("climate and disturbance", lead=.23)
        self.play(GrowArrow(branches[2]), FadeIn(factors[2]), run_time=.53)
        self.play(GrowArrow(branches[3]), FadeIn(factors[3]), run_time=.69)
        self.at("change the route", lead=.33)
        self.play(line.animate.set_opacity(.62), branches.animate.set_opacity(.76),
                  run_time=1.37)
        self.finish()


class S12Close(SpokenScene):
    def construct(self):
        land, grass, pines, hardwoods = route_landscape(late=True)
        land.set_z_index(-2)
        line, branches = route_arrows()
        factors = route_factors()
        self.add(land, grass, pines, hardwoods, line.set_opacity(.62),
                 branches.set_opacity(.76), *factors, schematic())
        self.at("Follow the changing")
        gl, soil = ValueTracker(.38), ValueTracker(.30)
        light_meter = gauge(gl, "Ground light", LIGHT, 3.72, -2.03)
        soil_meter = gauge(soil, "Soil", SOIL, -3.72, -2.03)
        roots = VGroup(root_system(-1.44, GROUND, 1.02), root_system(1.42, GROUND, 1.01))
        self.play(FadeIn(light_meter), FadeIn(soil_meter), run_time=.50)
        self.play(Transform(land[1], sunlight(.71, gap=True)), gl.animate.set_value(.72),
                  run_time=1.38)
        self.at("only the plant names", lead=.28)
        self.play(*(FadeOut(item, scale=.9) for item in factors),
                  LaggedStart(*(Create(root) for root in roots), lag_ratio=.22),
                  soil.animate.set_value(.69), run_time=1.93)

        self.at("That move explains", lead=.25)
        blocks, arrows = causal_ribbon()
        self.play(FadeOut(line), FadeOut(branches), run_time=.32)
        self.play(FadeIn(blocks[0]), run_time=.32)
        self.play(GrowArrow(arrows[0]), FadeIn(blocks[1]), run_time=.44)
        self.play(GrowArrow(arrows[1]), FadeIn(blocks[2]), run_time=.44)

        self.at("one stage can favor", lead=.04)
        self.play(Transform(hardwoods[0], hardwood_tree(1.42, 2.72, 1.81)),
                  run_time=1.25)
        self.at("It also keeps", lead=.33)
        # Alternative paths share a field, then diverge. Their endpoints carry no dates.
        start = point(-5.55, 1.20)
        options = VGroup(*(
            Arrow(start, point(x, y), buff=0, color=BLUE, stroke_width=3.5,
                  max_tip_length_to_length_ratio=.035).set_opacity(.78)
            for x, y in ((4.68, 2.43), (6.62, 1.19), (3.43, -.36))
        )).set_z_index(-1)
        self.play(LaggedStart(*(GrowArrow(arrow) for arrow in options), lag_ratio=.48),
                  run_time=4.57)
        self.finish()


class S13End(EndCard):
    LINE = "Organisms change conditions, so suited species can become more common."
