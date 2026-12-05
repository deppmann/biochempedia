"""One Patch, Two Relationships.

Colour map: fungus BLUE, alga or cyanobacterium GREEN, plants GOLD, sugar
YELLOW, minerals TEAL, harm RED, unaffected GREY, water pale BLUE. Help is a
white plus. The opening bark is grey and the tick is brown.
"""
from bp_parts import *  # noqa: F401,F403


LICHEN = "#A8B8A0"
WATER = "#9ADCF2"
BODY_FILL = "#234252"
SHARED_BODY_FILL = "#365A6A"
ROW_FILL = "#354356"
HARM_FILL = "#804A50"
BARK = "#525B65"
BARK_SHADE = "#353D48"
BROWN = "#76513B"
SKIN = "#C89569"
QUESTION = "What does the tree gain or lose?"
QUESTION_CARD = {"y": -3.15, "size": 34, "left": 0.39, "max_w": 5.3}
CUT_AT = (-1.58, 0.30, 0)
HOOK_AT = (-1.12, 0.25, 0)
TREE_AT = (-3.50, 0.10, 0)
SMALL_TREE_AT = (-4.13, 0.10, 0)
CELL_SITES = [(-2.74, .58), (-1.76, -.39), (-.89, .89), (.26, -.56), (1.38, .67), (2.5, -.33)]
OUTCOMES = [("Both helped", "mutualism", "help"),
            ("Helped / unaffected", "commensalism", "neutral"),
            ("Helped / harmed", "parasitism", "harm")]


def label(words, x, y, color=TEXT, size=32):
    return T(words, size, color, weight=BOLD).move_to([x, y, 0])


def organic(points, fill, edge, width=3, opacity=1):
    outline = VMobject()
    outline.set_points_smoothly([np.array([x, y, 0.0]) for x, y in [*points, points[0]]])
    return outline.set_fill(fill, opacity).set_stroke(edge, width)


def patch_outline(fill, edge, width=4):
    return organic(
        [(3.85, .12), (3.62, .95), (2.95, 1.04), (2.37, 1.72),
         (1.67, 1.63), (.96, 2.07), (.30, 1.84), (-.55, 2.08),
         (-1.28, 1.78), (-2.04, 1.93), (-2.54, 1.49), (-3.31, 1.36),
         (-3.75, .75), (-3.59, .11), (-3.89, -.43), (-3.40, -1.02),
         (-2.76, -1.13), (-2.17, -1.75), (-1.44, -1.68), (-.65, -2.04),
         (.08, -1.72), (.90, -1.99), (1.45, -1.55), (2.16, -1.65),
         (2.68, -1.14), (3.34, -1.10), (3.63, -.52)], fill, edge, width)


def patch(at=CUT_AT, scale=1):
    surface = patch_outline("#829481", LICHEN)
    patches = VGroup()
    for x, y, w, h, angle in [
        (-2.55, .42, 1.65, .88, -.31), (-1.52, -.82, 1.44, .96, .22),
        (-.86, .94, 1.78, .99, .17), (.31, -.35, 2.33, 1.17, -.15),
        (1.45, .72, 1.74, .84, .23), (2.52, -.41, 1.39, .77, .22),
    ]:
        patches.add(Ellipse(width=w, height=h, color="#ACBCA1", stroke_width=0,
                            fill_opacity=.58).rotate(angle).move_to([x, y, 0]))
    return VGroup(surface, patches).scale(scale, about_point=ORIGIN).shift(at)


def bark(at, width, height, gold=False):
    """One bark texture, with the same ridges at every viewing distance."""
    profile = organic(
        [(-.44, -.50), (.37, -.50), (.46, -.39), (.43, -.13), (.47, .1),
         (.41, .28), (.45, .47), (.34, .50), (-.38, .50), (-.47, .39),
         (-.43, .15), (-.48, -.08), (-.43, -.29)], BARK, GOLD if gold else GREY)
    grain = VGroup()
    for i, x in enumerate((-.36, -.25, -.09, .09, .23, .34)):
        k = (-1) ** i
        ridge = VMobject(color=BARK_SHADE if i % 2 else "#68737E",
                         stroke_width=5 if i % 2 else 3)
        ridge.set_points_smoothly([np.array([x + k * dx, y, 0])
                                   for dx, y in [(0, -.43), (.09, -.25), (-.08, -.07),
                                                 (.016, .03), (.05, .17), (-.035, .29), (.028, .43)]])
        grain.add(ridge)
    world = VGroup(profile, grain)
    world.stretch(width, 0, about_point=ORIGIN).stretch(height, 1, about_point=ORIGIN)
    return world.shift(at)


def hook_world(scale):
    return VGroup(bark((-1.02, .05, 0), 11.28, 6.8), patch(HOOK_AT, scale))


def tree_world(compact=False, opened=False):
    at, width, scale = (SMALL_TREE_AT, 4.65, .46) if compact else (TREE_AT, 5.9, .62)
    cover = cutaway(at, scale) if opened else patch(at, scale)
    return VGroup(bark((at[0], .61, 0), width, 5.72, gold=True), cover)


def cutaway(at=CUT_AT, scale=1):
    """Section through the same patch. Keep the cell sites fixed for every exchange."""
    shell = patch_outline(BODY_FILL, BLUE)
    threads = VGroup()
    for i, y in enumerate((-1.16, -.70, -.25, .17, .63, 1.15)):
        left = 3.12 if i in (1, 2, 3, 4) else 2.58
        k = (-1) ** i
        threads.add(VMobject(color=BLUE, stroke_width=4, stroke_opacity=.82)
                    .set_points_smoothly([np.array([x, y + delta, 0])
                                          for x, delta in [(-left, 0), (-1.9, .14 * k),
                                                           (-.8, -.23 * k), (.34, .14 * k),
                                                           (1.60, -.16 * k), (left, .09 * k)]]))
    for i, x in enumerate((-2.18, -1.31, -.3, .84, 1.94, 2.78)):
        h = 1.24 if i < 5 else .79
        threads.add(CubicBezier([x - .31, -h, 0], [x + .55, -.52, 0],
                                [x - .47, .48, 0], [x + .14, h, 0],
                                color=BLUE, stroke_width=4.5, stroke_opacity=.72))
    cells = VGroup(*[
        VGroup(Circle(radius=.32 + .035 * (i % 2), color=GREEN, stroke_width=4,
                      fill_color="#376143", fill_opacity=1),
               Ellipse(width=.29, height=.12, color=GREEN, stroke_width=0,
                       fill_opacity=.75).rotate(.4).shift(UP * .06 + LEFT * .045))
        .move_to([x, y, 0]) for i, (x, y) in enumerate(CELL_SITES)
    ])
    body = VGroup(shell, threads, cells)
    body.scale(scale, about_point=ORIGIN).shift(at)
    body.shell, body.threads, body.cells = shell, threads, cells
    return body


def partner_labels():
    fungus = boxed_label("fungus", BLUE, 32, min_size=28).move_to([4.16, 1.39, 0])
    alga = boxed_label("alga or\ncyanobacterium", GREEN, 32, min_size=28).move_to([4.16, -.48, 0])
    return VGroup(fungus, alga)


def body_bracket():
    brace = BraceBetweenPoints([-5.1, -2.19, 0], [2.10, -2.19, 0], DOWN,
                               color=LICHEN, buff=0)
    return VGroup(brace, place_label(T("one lichen body", 32, LICHEN), brace,
                                    dirs=(DOWN,), buff=.20))


def badge(kind, at=ORIGIN, radius=.32):
    colors = {"help": TEXT, "neutral": GREY, "harm": RED}
    color = colors[kind]
    ring = Circle(radius=radius, color=color, stroke_width=3, fill_opacity=.16).move_to(at)
    bar = Line(ring.get_center() + LEFT * radius * .49, ring.get_center() + RIGHT * radius * .49,
               color=color, stroke_width=4.5)
    mark = VGroup(bar)
    if kind == "help":
        mark.add(bar.copy().rotate(PI / 2))
    return VGroup(ring, mark)


def moist_cells(body):
    return VGroup(*[Circle(radius=.64, color=WATER, stroke_width=3, stroke_opacity=.84,
                           fill_color=WATER, fill_opacity=.39).move_to(cell) for cell in body.cells]
                  ).set_z_index(1)


def both_helped():
    return VGroup(badge("help", [4.16, 2.21, 0]),
                  badge("help", [4.16, -1.50, 0]),
                  caption("both helped", 36))


def loop_arrow(at, radius, color, horizontal_scale=1):
    arc = Arc(radius=radius, start_angle=.36, angle=TAU - .64, arc_center=at,
              color=color, stroke_width=5)
    tip = Arrow(arc.point_from_proportion(.94), arc.get_end(), buff=0,
                color=color, stroke_width=5, tip_length=.20, max_tip_length_to_length_ratio=.65)
    return VGroup(arc, tip).stretch(horizontal_scale, 0, about_point=at)


def bird_shape(color, scale=1):
    body = Ellipse(width=1.32, height=.82, color=color, stroke_width=3, fill_opacity=.85)
    wing = organic([(-.51, -.04), (-.28, .19), (.28, .27), (.13, -.19),
                    (-.10, -.35)], BARK_SHADE, color, 2)
    head = Circle(.29, color=color, stroke_width=2, fill_opacity=1).move_to([.53, .31, 0])
    eye = Dot([.61, .41, 0], .052, color=BG)
    bill = Polygon([.75, .33, 0], [1.03, .26, 0], [.75, .20, 0],
                   color=GOLD, stroke_width=1, fill_opacity=1)
    tail = Polygon([-.41, -.13, 0], [-1.03, -.02, 0], [-.85, .24, 0], [-.40, .20, 0],
                   color=color, fill_opacity=1)
    return VGroup(tail, body, wing, head, bill, eye).scale(scale)


def tick_picture(at=(-.7, -.20, 0), scale=1, attached=True):
    skin = organic([(-4.4, .20), (-3.89, .55), (-2.51, .57), (-.15, .40),
                    (2.14, .54), (3.93, .64), (4.4, .07), (4.32, -1.96),
                    (3.76, -2.18), (-3.86, -2.18), (-4.39, -1.91)],
                   "#845E4C", SKIN)
    strata = VGroup(*[
        VMobject(color=color, stroke_width=4).set_points_smoothly([
            np.array([x, y + d, 0]) for x, d in
            [(-4.18, -.02), (-2.63, .13), (-.8, -.13), (.67, -.10), (2.6, .10), (4.17, .04)]])
        for y, color in ((-.15, "#AB7F62"), (-1.52, "#9D7058"), (-1.78, "#6E483D"))
    ])
    body = Ellipse(width=1.53, height=1.25, color="#CE956B", stroke_width=3,
                   fill_color=BROWN, fill_opacity=1).move_to([0, 1.24, 0])
    head = Ellipse(width=.55, height=.58, color="#CE956B", stroke_width=2,
                   fill_color="#432E29", fill_opacity=1).move_to([0, .65, 0])
    scutum = Arc(radius=.44, start_angle=PI + .29, angle=PI - .58, color="#D49E72",
                 stroke_width=3, arc_center=[0, 1.10, 0])
    legs = VGroup()
    for side in (-1, 1):
        for i in range(4):
            legs.add(VMobject(color="#A87655", stroke_width=5).set_points_as_corners([
                np.array([side * x, y, 0]) for x, y in
                [(.54, .77 + i * .20), (.96 + i * .10, .84 + i * .22),
                 (1.24 + i * .21, .49 + i * .07)]]))
    tick = VGroup(legs, body, head, scutum)
    if not attached:
        tick.shift(UP * .42)
    diagram = VGroup(skin, strata, tick)
    diagram.scale(scale, about_point=ORIGIN).shift(at)
    diagram.skin, diagram.tick, diagram.abdomen = skin, tick, body
    return diagram


def mouse_shape():
    color = "#A9A4AD"
    body = Ellipse(width=1.02, height=.55, color=color, fill_opacity=.9, stroke_width=2)
    head = Circle(.22, color=color, fill_opacity=1).move_to([.47, .03, 0])
    ear = Circle(.12, color="#C4A1AA", fill_opacity=1).move_to([.36, .23, 0])
    tail = CubicBezier([-.42, -.10, 0], [-1, -.29, 0], [-.84, .36, 0],
                       [-1.11, .23, 0], color=color, stroke_width=3)
    return VGroup(tail, body, head, ear, Dot([.54, .08, 0], .032, color=BG))


def lichen_help():
    mark = badge("help", [-5.28, -2.89, 0])
    return VGroup(mark, place_label(T("lichen helped", 32, TEXT, weight=BOLD),
                                    mark, dirs=(RIGHT,), buff=.22))


def tree_meter():
    levels = (1.24, .14, -.96)
    bar = Line([2.23, -.96, 0], [2.23, 1.24, 0], color=GREY, stroke_width=5)
    sites = VGroup(*[Dot([2.23, y, 0], .095, color=c) for y, c in zip(levels, (TEXT, GREY, RED))])
    captions = VGroup()
    for words, y, color in zip(("helped", "unaffected", "harmed"), levels, (TEXT, GREY, RED)):
        captions.add(T(words, 33, color).move_to([2.83, y, 0], aligned_edge=LEFT))
    meter = VGroup(label("tree outcome", 3.63, 2.27, GOLD, 38), bar, sites, captions,
                   scope_tag("schematic", size=28).move_to([3.49, -1.83, 0]))
    meter.captions = captions
    return meter


def predict_world():
    return VGroup(tree_world(), lichen_help(), tree_meter())


def prediction_question():
    return question_card(QUESTION, **QUESTION_CARD)


def inside_tag():
    tag = boxed_label("mutualism inside", LICHEN, 30, min_size=28, box=(3.58, .72),
                      stroke=0).move_to(TREE_AT)
    tag[0].set_fill(BG, .96)
    return tag


def tree_outcome():
    mark = badge("neutral", [1.23, -2.89, 0])
    return VGroup(mark, place_label(T("tree seems unaffected", 30, GREY, weight=BOLD),
                                    mark, dirs=(RIGHT,), buff=.21))


def sorting_rule():
    return T("Sort by what each partner\ngains or loses", 37, TEXT, weight=BOLD,
             line_spacing=.8).move_to([2.39, 2.83, 0])


def outcome_board():
    """Return the fixed outcome rows, with symbols separated from the Ledger text."""
    ledger = Ledger([(key, name, TEXT) for key, name, _ in OUTCOMES],
                    top_left=(.48, 1.47), row_h=1.18, key_w=3.04, width=5.62, size=31)
    rows = []
    for i, (_, _, kind) in enumerate(OUTCOMES):
        y = 1.47 - 1.18 * i
        frame = RoundedRectangle(width=7.86, height=.96, corner_radius=.13, stroke_color="#6C798A",
                                 stroke_width=2, fill_color=ROW_FILL, fill_opacity=.93).move_to([2.36, y, 0])
        symbols = VGroup(badge("help", [-.99, y, 0], .26), badge(kind, [-.25, y, 0], .26))
        key, name = ledger.rows[i]
        rows.append(VGroup(frame, symbols, key, name))
    return rows


class S01Hook(SpokenScene):
    def construct(self):
        trunk, lichen = hook_world(.39)
        self.add(trunk, lichen)
        self.at("How can a single")
        self.play(lichen.animate.scale(.87 / .39, about_point=HOOK_AT),
                  run_time=3.15, rate_func=linear)
        question = label("?", 4.88, .31, LICHEN, 86)
        self.at("kinds of symbiosis")
        self.play(GrowFromCenter(question), run_time=.9)
        self.at("Start with the patch")
        self.play(lichen.animate.scale(1.14 / .87, about_point=HOOK_AT),
                  FadeOut(question, scale=.85), run_time=2.5, rate_func=smooth)
        self.finish()


class S02Title(TitleCard):
    TITLE = "One Patch, Two Relationships"
    LESSON = "Living Together: Symbiosis"

    def construct(self):
        trunk, lichen = hook_world(1.14)
        title = fit_text(self.TITLE, max_w=11.1, size=56, min_size=40,
                         font=TITLE_FONT).move_to([0, -2.94, 0])
        band = RoundedRectangle(width=13.07, height=1.11, corner_radius=.16,
                                stroke_width=0, fill_color=BG, fill_opacity=1).move_to(title)
        self.add(trunk, lichen)
        self.play(lichen.animate.scale(1.18 / 1.14, about_point=HOOK_AT),
                  FadeIn(band), run_time=.40)
        self.play(FadeIn(title), run_time=.41)
        self.wait(self.narration_s - self.elapsed())


class S03Inside(SpokenScene):
    def construct(self):
        trunk, cover = hook_world(1.18)
        body = cutaway()
        fungus, alga = partner_labels()
        self.add(trunk, cover)
        self.at("This patch is a lichen")
        self.play(FadeOut(trunk), cover.animate.move_to(body.shell), run_time=.85)
        lid = cover.copy().stretch(.13, 1, about_point=cover.get_top()).shift(UP * .16)
        self.add(body)
        self.bring_to_front(cover)
        self.play(Transform(cover, lid), run_time=1.78)
        self.at("main partners are")
        self.play(FadeOut(cover), body.threads.animate.set_stroke(opacity=1), run_time=.47)
        self.at("a fungus and")
        self.play(FadeIn(fungus), run_time=.54)
        self.at("an alga")
        self.play(AnimationGroup(*[cell[0].animate.set_fill(GREEN, opacity=.72)
                                   for cell in body.cells], lag_ratio=.24), run_time=.99)
        self.at("or sometimes a cyanobacterium")
        self.play(FadeIn(alga), run_time=.73)
        self.at("different species")
        self.play(*[cell[0].animate.set_fill("#376143", opacity=1) for cell in body.cells],
                  run_time=1.16)
        self.at("sharing a common body")
        bracket = body_bracket()
        self.play(GrowFromCenter(bracket[0]),
                  body.shell.animate.set_fill(SHARED_BODY_FILL), run_time=1.18, rate_func=linear)
        self.play(FadeIn(bracket[1]), run_time=.5)
        self.at("close relationship is symbiosis")
        name = caption("symbiosis", 38, y=-3.14).set_x(bracket[1].get_x())
        self.play(swap(bracket[1], name, run_time=.8),
                  body.shell.animate.set_fill(BODY_FILL), run_time=.8)
        self.finish()


class S04Exchange(SpokenScene):
    def construct(self):
        body, tags = cutaway(), partner_labels()
        body.threads.set_stroke(opacity=1)
        brace = body_bracket()[0]
        name = caption("symbiosis", 38, y=-3.14).set_x(brace.get_x())
        sun = VGroup(Circle(.29, color=YELLOW, stroke_width=3, fill_opacity=.8), *[
            Line(.41 * np.array([np.cos(a), np.sin(a), 0]), .58 * np.array([np.cos(a), np.sin(a), 0]),
                 color=YELLOW, stroke_width=3) for a in np.linspace(0, TAU, 8, endpoint=False)
        ]).move_to([-4.07, 3.02, 0])
        self.add(body, tags, brace, name)
        self.at("Watch what moves")
        self.play(FadeOut(brace), FadeOut(name), FadeIn(sun), run_time=.8)
        self.at("photosynthetic partner")
        self.play(AnimationGroup(*[cell[0].animate.set_fill(GREEN, opacity=1)
                                   for cell in body.cells], lag_ratio=.16), run_time=1.4)
        self.at("makes sugar")
        sources = [body.cells[i].get_center() for i in (0, 2, 3, 4)]
        sugar = VGroup(*[Dot(p + RIGHT * .12, .17, color=YELLOW) for p in sources])
        self.play(LaggedStart(*[GrowFromCenter(dot) for dot in sugar], lag_ratio=.24), run_time=.79)
        self.at("feeds both partners")
        flow = VGroup(*[CubicBezier(dot.get_center(), p + RIGHT * .38 + UP * .24,
                                    p + RIGHT * .66 + DOWN * .22, p + RIGHT * 1.17 + DOWN * .37,
                                    color=YELLOW, stroke_width=6, stroke_opacity=.73)
                        for dot, p in zip(sugar, sources)])
        self.play(LaggedStart(*[AnimationGroup(MoveAlongPath(dot, path, rate_func=linear),
                                               Create(path, rate_func=linear))
                                for dot, path in zip(sugar, flow)], lag_ratio=.21),
                  run_time=1.86)
        self.at("Fungus threads shelter")
        self.play(FadeOut(sun), FadeOut(sugar), FadeOut(flow), body.threads.animate.set_stroke(width=6),
                  *[cell[0].animate.set_fill("#376143") for cell in body.cells], run_time=1.33)
        self.at("keep them moist")
        body.cells.set_z_index(2)
        wet = moist_cells(body)
        self.play(LaggedStart(*[FadeIn(wet[i], scale=.40) for i in (0, 2, 4)], lag_ratio=.27),
                  run_time=1.30)
        upper_drops = VGroup(*[teardrop(.27, WATER).move_to([x, 2.95, 0]) for x in (-3.7, -1.3, 1.14)]
                            ).set_z_index(3)
        self.at("Rainwater spreads")
        self.play(FadeIn(upper_drops, shift=DOWN * .15), run_time=.35)
        self.play(LaggedStart(*[drop.animate.move_to(body.cells[i]) for i, drop in
                                zip((1, 3, 5), upper_drops)], lag_ratio=.22), run_time=.93)
        self.play(FadeOut(upper_drops),
                  LaggedStart(*[FadeIn(wet[i], scale=.40) for i in (1, 3, 5)], lag_ratio=.16),
                  run_time=1.11)
        self.at("Each partner gains")
        plus_a, plus_b, status = both_helped()
        self.play(FadeIn(plus_a, shift=UP * .20), FadeIn(plus_b, shift=UP * .20), run_time=.62)
        self.play(FadeIn(status), run_time=.49)
        self.finish()


def teardrop(radius, color):
    return organic([(0, 1.43), (-.64, .39), (-.70, -.29), (0, -.68), (.70, -.29), (.64, .39)],
                   color, color, 1.5).scale(radius, about_point=ORIGIN)


class S04Boundary(SpokenScene):
    def construct(self):
        body = cutaway()
        body.threads.set_stroke(width=6, opacity=1)
        tags, benefits = partner_labels(), both_helped()
        body.cells.set_z_index(2)
        wet = moist_cells(body)
        self.add(body, tags, benefits, wet)
        self.at("Close contact matters")
        self.play(FadeOut(tags), FadeOut(benefits), FadeOut(wet),
                  body.animate.scale(.83, about_point=CUT_AT).shift(LEFT * 1.42), run_time=1.24)
        seed = Ellipse(width=.35, height=.49, color=YELLOW, fill_opacity=.92,
                       stroke_width=2).rotate(-.48).move_to([3.73, -.65, 0])
        bird = bird_shape(GOLD, 1.06).move_to([4.60, .74, 0]).flip(UP)
        bird_name = label("bird", 4.6, 1.91, GOLD)
        self.play(FadeIn(seed), FadeIn(bird), run_time=.84)
        self.at("A bird may eat")
        self.play(FadeIn(bird_name), bird.animate.shift(DOWN * 1.16 + LEFT * .10), run_time=.65)
        route = CubicBezier(bird.get_center(), [4.94, .50, 0], [5.25, .91, 0],
                            [5.49, 1.73, 0], color=GOLD, stroke_width=3)
        dash = DashedVMobject(route, num_dashes=8)
        self.at("and fly away")
        self.play(FadeOut(seed, scale=.3), FadeOut(bird_name), Create(dash),
                  MoveAlongPath(bird, route), run_time=1.15)
        self.play(FadeOut(bird, shift=RIGHT * .2), run_time=.30)
        note = chip("brief meeting", TEXT, 32).move_to([4.27, -1.11, 0])
        self.at("brief meeting")
        self.play(FadeIn(note), run_time=.63)
        self.at("not symbiosis with")
        cross = Cross(stroke_color=RED, stroke_width=5).scale(.21).move_to([4.27, -2.07, 0])
        self.play(Create(cross), run_time=.76)
        self.at("Lichen partners remain together")
        loop = loop_arrow([-3.0, .3, 0], 2.73, LICHEN, horizontal_scale=1.27)
        self.play(FadeOut(note), FadeOut(dash), FadeOut(cross),
                  Create(loop[0]), run_time=1.58)
        self.play(GrowArrow(loop[1]), run_time=.3)
        self.at("for a long time")
        self.play(FadeIn(caption("close contact", 36, color=LICHEN, y=-3.12).set_x(-3)),
                  run_time=.74)
        self.finish()


class S05Mutualism(SpokenScene):
    def construct(self):
        body = cutaway((-3.0, .30, 0), .83)
        body.threads.set_stroke(width=6, opacity=1)
        loop = loop_arrow([-3.0, .3, 0], 2.73, LICHEN, horizontal_scale=1.27)
        contact = caption("close contact", 36, color=LICHEN, y=-3.12).set_x(-3)
        pluses = VGroup(badge("help", [2.27, 1.25, 0]), badge("help", [2.27, .12, 0]))
        tags = VGroup(label("fungus", 3.68, 1.25, BLUE),
                      T("alga or\ncyanobacterium", 31, GREEN, weight=BOLD, line_spacing=.8)
                      .move_to([4.45, .12, 0]))
        self.add(body, loop, contact)
        self.at("all partners benefit")
        self.play(FadeOut(loop), FadeOut(contact), FadeIn(pluses[0], shift=UP * .25),
                  FadeIn(tags[0]), run_time=.76)
        self.play(FadeIn(pluses[1], shift=UP * .25), FadeIn(tags[1]), run_time=.68)
        self.at("relationship is mutualism")
        inside = label("mutualism inside the lichen", -2.98, -2.75, LICHEN, 32)
        self.play(FadeIn(inside), run_time=.63)
        trunk, surface = tree_world()
        trunk.set_z_index(-1)
        self.at("Now zoom back out")
        self.play(FadeOut(tags), FadeOut(pluses), FadeIn(trunk),
                  ReplacementTransform(body, surface),
                  inside.animate.move_to([-3.45, -2.77, 0]), run_time=1.57)
        self.at("sits on tree bark")
        self.play(trunk[0].animate.set_stroke(GOLD, width=5), run_time=.98)
        self.at("lichen gains a place")
        helped = lichen_help()
        self.play(FadeOut(inside), run_time=.26)
        self.play(FadeIn(helped, shift=UP * .22), run_time=.62)
        self.at("What does the tree")
        meter = tree_meter()
        self.play(FadeIn(meter), run_time=.60)
        self.play(FadeIn(prediction_question()), run_time=.48)
        self.finish()


class S06Pause(PredictPause):
    QUESTION = QUESTION
    CARD = QUESTION_CARD
    SECONDS = 4.5
    RING_AT = (6.19, -3.15, 0)

    def construct(self):
        world = predict_world()
        world[0][0][0].set_stroke(GOLD, width=5)
        self.add(world, prediction_question())
        ring, run = countdown(self.SECONDS, center=self.RING_AT)
        self.add(ring)
        self.play(run)


class S07Commensalism(SpokenScene):
    def construct(self):
        trunk, helped, meter = predict_world()
        trunk[0][0].set_stroke(GOLD, width=5)
        question = prediction_question()
        self.add(trunk, helped, meter, question)
        self.at("For ordinary lichens")
        self.play(FadeOut(question), FadeIn(inside_tag()), run_time=.67)
        self.at("tree seems unaffected")
        cursor = Arrow([1.48, .90, 0], [2.02, .90, 0], buff=0, color=GREY,
                       stroke_width=5, tip_length=.16, max_tip_length_to_length_ratio=.4)
        self.play(FadeIn(cursor), run_time=.25)
        selected = T("seems unaffected", 31, TEXT, weight=BOLD).move_to(
            meter.captions[1], aligned_edge=LEFT).set_z_index(2)
        unaffected = meter.captions[1]
        self.play(cursor.animate.shift(DOWN * .76), swap(unaffected, selected, .75), run_time=.77)
        meter.captions.remove(unaffected)
        focus = RoundedRectangle(width=selected.width + .45, height=.91, corner_radius=.16,
                                 fill_color="#4B5A6F", fill_opacity=1, stroke_width=0).move_to(selected)
        qualifier = Line(selected.get_left() + DOWN * .30,
                         selected.get_left() + RIGHT * 1.07 + DOWN * .30, color=TEXT,
                         stroke_width=3).set_z_index(3)
        self.at("almost never harm")
        self.play(FadeIn(focus), Create(qualifier), meter.captions[-1].animate.set_opacity(.52),
                  run_time=1.08)
        self.at("a partner benefits")
        tree = tree_outcome()
        self.play(FadeOut(meter), FadeOut(selected), FadeOut(cursor), FadeOut(qualifier), FadeOut(focus), run_time=.48)
        self.play(FadeIn(tree[0], shift=DOWN * .21), FadeIn(tree[1]), run_time=.65)
        self.at("the other is unaffected")
        bridge = Line([-1.56, -2.89, 0], [.72, -2.89, 0], color=GREY, stroke_width=3)
        self.play(GrowFromCenter(bridge), helped.animate.shift(UP * .13), tree.animate.shift(UP * .13),
                  run_time=.94)
        self.at("relationship is commensalism")
        result = caption("commensalism: lichen and tree", 36, y=-3.43).set_x(-.13)
        self.play(FadeOut(bridge), FadeIn(result), run_time=.84)
        self.finish()


class S08Rule(SpokenScene):
    def construct(self):
        trunk, lichen = tree_world()
        trunk[0].set_stroke(GOLD, width=5)
        helped, tree = lichen_help().shift(UP * .13), tree_outcome().shift(UP * .13)
        result = caption("commensalism: lichen and tree", 36, y=-3.43).set_x(-.13)
        world = VGroup(trunk, lichen)
        inside = inside_tag()
        self.add(world, helped, tree, result, inside)
        self.at("Sort symbiosis by")
        self.play(FadeOut(helped), FadeOut(tree), FadeOut(result), FadeOut(inside), run_time=.34)
        self.play(Transform(world, tree_world(compact=True)), run_time=1.01)
        rule = sorting_rule()
        self.play(Write(rule), run_time=1.49)
        first, second, third = outcome_board()
        self.at("rule separates the relationships")
        self.play(FadeIn(first[:3], shift=UP * .13), run_time=.72)
        self.play(FadeIn(first[3]), run_time=.53)
        self.at("hiding in the same patch")
        self.play(FadeIn(second[:3], shift=UP * .13), run_time=.72)
        self.play(FadeIn(second[3]), run_time=.57)
        self.at("handles harmful partnerships")
        self.play(FadeIn(third[:3], shift=UP * .13), run_time=.8)
        self.play(third[0].animate.set_stroke(RED, width=3).set_fill(HARM_FILL, opacity=1),
                  run_time=.70)
        self.at("live together closely")
        section = tree_world(compact=True, opened=True)[1]
        self.play(ReplacementTransform(world[1], section), run_time=1.12)
        self.finish()


class S09Parasitism(SpokenScene):
    def construct(self):
        world = tree_world(compact=True, opened=True)
        rows = outcome_board()
        rows[2][0].set_stroke(RED, width=3).set_fill(HARM_FILL, opacity=1)
        rule = sorting_rule()
        board = VGroup(rows[0], rows[1], rows[2][:3])
        diagram = tick_picture(attached=False)
        self.add(world, rule, board)
        self.at("A black legged tick")
        self.play(FadeOut(world), FadeOut(rule), FadeOut(board), run_time=.41)
        self.play(FadeIn(diagram), run_time=.41)
        tick_name = place_label(T("blacklegged tick", 35, "#E2B28B", weight=BOLD), diagram.tick,
                                dirs=(UP,), buff=.24)
        self.play(FadeIn(tick_name), diagram.tick.animate.shift(DOWN * .42), run_time=.55)
        self.at("stay on a deer")
        deer_name = label("deer skin", 5.00, .08, SKIN, 34)
        self.play(FadeIn(deer_name), run_time=.57)
        self.at("drink blood for days")
        blood = Ellipse(width=5.74, height=1.03, fill_color=RED, fill_opacity=.82,
                        stroke_color=RED, stroke_width=3).move_to([-.70, -1.18, 0])
        self.play(GrowFromCenter(blood), run_time=.57)
        self.play(blood_flow(), blood.animate.stretch(.85, 0), run_time=1.64)
        self.at("The tick gains food")
        plus = badge("help", [-3.04, 1.74, 0])
        self.play(FadeIn(plus, shift=UP * .25),
                  diagram.abdomen.animate.set_fill("#A55C47").scale(1.28), run_time=1.23)
        self.at("The deer loses blood")
        self.play(blood_flow(), blood.animate.scale(.40).set_fill("#923538"),
                  run_time=1.72)
        self.at("irritated skin")
        irritation = Ellipse(width=2.89, height=.66, color=RED, fill_opacity=.73,
                             stroke_width=2).move_to([-.7, .12, 0])
        self.play(GrowFromCenter(irritation), run_time=1.12)
        self.at("helped harmed pattern")
        loss = badge("harm", [5.00, -.79, 0])
        self.play(FadeIn(loss, shift=DOWN * .20), run_time=.62)
        self.at("pattern is parasitism")
        _, _, parasitism = outcome_board()
        parasitism.shift(LEFT * 2.36 + DOWN * 2.22)
        parasitism[0].set_stroke(RED, width=3).set_fill(HARM_FILL, opacity=1)
        self.play(FadeIn(parasitism, shift=UP * .10), run_time=.81)
        self.finish()


def blood_flow():
    """Red drops rise from the deer skin to the attached tick's mouth."""
    streams = []
    for x, y in [(-1.25, -1.16), (-.64, -1.17), (-.15, -1.08)]:
        dot = Dot([x, y, 0], .17, color=RED)
        route = CubicBezier(dot.get_center(), [x, y + .48, 0],
                            [-.70, -.46, 0], [-.70, .14, 0])
        streams.append(Succession(FadeIn(dot, run_time=.17), MoveAlongPath(dot, route, run_time=.80),
                                  FadeOut(dot, scale=.40, run_time=.15)))
    return LaggedStart(*streams, lag_ratio=.36)


PARASITE_AT = (-3.30, -.09, 0)
PARASITE_SCALE = .57
PARASITE_LOOP_SCALE = .44


class S09Compare(SpokenScene):
    def construct(self):
        panels = TwoPanel("long close feeding", "brief attack", colors=(SKIN, GOLD),
                          top=2.72, bottom=-2.62, size=34)
        tick = tick_picture(PARASITE_AT, PARASITE_SCALE)
        hawk = bird_shape(GOLD, 1.03).rotate(-.30).move_to([2.08, .84, 0])
        mouse = mouse_shape().move_to([4.82, -.66, 0])
        hawk_name = label("hawk", 2.12, 1.61, GOLD, 28)
        mouse_name = label("mouse", 4.78, -1.24, TEXT, 28)
        self.add(panels.left_frame, panels.left_head, tick)
        self.at("the same as a predator")
        self.play(FadeIn(panels.right_frame), FadeIn(hawk), FadeIn(mouse), run_time=.78)
        self.play(FadeIn(hawk_name), FadeIn(mouse_name), run_time=.52)
        self.at("usually kills prey")
        attack = CubicBezier(hawk.get_center(), [3.03, .67, 0], [3.92, .22, 0], [4.34, -.27, 0])
        self.play(FadeOut(hawk_name), MoveAlongPath(hawk, attack), run_time=.94)
        self.play(FadeOut(mouse), FadeOut(mouse_name), run_time=.32)
        self.at("during a brief attack")
        short = Line([.83, -2.05, 0], [2.19, -2.05, 0], color=GOLD, stroke_width=9)
        self.play(GrowFromEdge(short, LEFT), FadeIn(panels.right_head), run_time=.62)
        self.at("usually feeds for days")
        long = Line([-5.82, -2.05, 0], [-.77, -2.05, 0], color=SKIN, stroke_width=9)
        self.play(GrowFromEdge(long, LEFT), run_time=1.72, rate_func=linear)
        self.at("without killing its host")
        parasite = label("parasite", -3.30, 2.27, SKIN, 36)
        predator = label("predator", 3.30, 2.27, GOLD, 36)
        self.play(swap(panels.left_head, parasite, .83), swap(panels.right_head, predator, .83),
                  run_time=.83)
        self.finish()


class S10Purpose(SpokenScene):
    def construct(self):
        tick = tick_picture(PARASITE_AT, PARASITE_SCALE)
        lichen = cutaway((3.30, -.09, 0), .55)
        self.add(tick, lichen)
        self.at("None of these partners")
        thought = boxed_label("kind?", LICHEN, 40, box=(3.70, 1.06),
                              fill_opacity=.28).move_to([3.30, 1.96, 0])
        bubble = VGroup(Dot([3.3, 1.39, 0], .061, color=LICHEN), Dot([3.2, 1.22, 0], .039, color=LICHEN))
        self.play(FadeIn(thought, shift=UP * .10), FadeIn(bubble), run_time=.78)
        self.at("chooses kindness or harm")
        self.play(FadeOut(thought[1]), run_time=.30)
        self.play(FadeOut(thought[0], scale=.24), FadeOut(bubble, scale=.35), run_time=.63)
        self.at("Ways of living can continue")
        left = loop_arrow([-3.30, -.10, 0], 2.48, SKIN, horizontal_scale=1.21)
        right = loop_arrow([3.30, -.10, 0], 2.46, LICHEN)
        self.play(tick.animate.scale(PARASITE_LOOP_SCALE / PARASITE_SCALE, about_point=PARASITE_AT),
                  lichen.animate.shift(DOWN * .32), run_time=.71)
        self.play(Create(left[0]), Create(right[0]), run_time=1.20)
        self.play(GrowArrow(left[1]), GrowArrow(right[1]), run_time=.30)
        self.at("support survival")
        survive = label("survive", -1.22, -3.16, TEXT, 32)
        self.play(FadeIn(survive), run_time=.57)
        self.at("and reproduction")
        reproduce = label("reproduce", 1.04, -3.16, TEXT, 32)
        self.play(FadeIn(reproduce), run_time=.69)
        self.at("Mutualism can support both")
        mutual = VGroup(badge("help", [2.80, 1.35, 0]), badge("help", [3.80, 1.35, 0]))
        self.play(LaggedStart(*[FadeIn(mark, shift=UP * .28) for mark in mutual], lag_ratio=.36),
                  run_time=.88)
        self.play(mutual.animate.shift(UP * .44 + RIGHT * .20),
                  lichen.shell.animate.set_fill(SHARED_BODY_FILL),
                  AnimationGroup(*[cell[0].animate.set_fill(GREEN, .78)
                                   for cell in lichen.cells], lag_ratio=.18), run_time=1.16)
        self.at("Parasitism can support")
        parasite = badge("help", [-3.30, 1.34, 0])
        self.play(FadeIn(parasite, shift=UP * .25), run_time=.61)
        self.play(parasite.animate.shift(UP * .45),
                  tick.abdomen.animate.set_fill("#A55C47").scale(1.18), run_time=.93)
        self.at("harming its host")
        self.play(FadeIn(badge("harm", [-3.30, -1.89, 0]), shift=DOWN * .17),
                  tick.skin.animate.set_fill("#633F39").set_stroke(RED), run_time=1.03)
        self.finish()


class S10Patterns(SpokenScene):
    def construct(self):
        tick = tick_picture(PARASITE_AT, PARASITE_LOOP_SCALE)
        tick.abdomen.set_fill("#A55C47").scale(1.18)
        tick.skin.set_fill("#633F39").set_stroke(RED)
        lichen = cutaway((3.30, -.09, 0), .55).shift(DOWN * .32)
        lichen.shell.set_fill(SHARED_BODY_FILL)
        for cell in lichen.cells:
            cell[0].set_fill(GREEN, .78)
        left = loop_arrow([-3.30, -.10, 0], 2.48, SKIN, horizontal_scale=1.21)
        right = loop_arrow([3.30, -.10, 0], 2.46, LICHEN)
        marks = VGroup(badge("help", [3.00, 1.79, 0]), badge("help", [4.00, 1.79, 0]),
                       badge("help", [-3.30, 1.79, 0]), badge("harm", [-3.30, -1.89, 0])).set_z_index(2)
        words = VGroup(label("survive", -1.22, -3.16, TEXT, 32),
                       label("reproduce", 1.04, -3.16, TEXT, 32))
        self.add(tick, lichen, left, right, marks, words)
        self.at("names describe outcomes")
        title = label("Partner outcomes", 2.70, 2.74, TEXT, 39)
        rows = outcome_board()
        for row in rows:
            row[0].set_fill(ROW_FILL, .16)
            row[1].set_z_index(2)
        mini_tree = tree_world(compact=True, opened=True)
        self.play(FadeOut(words), FadeOut(left), FadeOut(right), FadeOut(tick), FadeOut(lichen),
                  FadeIn(mini_tree), run_time=.90)
        staging = [(-1.08, 2.43, 0), (-.39, 2.43, 0), (-.99, -2.02, 0), (-.25, -2.02, 0)]
        self.play(*[mark.animate.move_to(at) for mark, at in zip(marks, staging)], run_time=.80)
        self.play(FadeIn(title),
                  LaggedStart(*[FadeIn(row[0], shift=UP * .1) for row in rows], lag_ratio=.28),
                  run_time=1.20)
        self.at("Mutualism is")
        self.play(FadeIn(rows[0][3]), rows[0][0].animate.set_fill(ROW_FILL, .93), run_time=.70)
        self.at("helped helped pattern")
        self.play(ReplacementTransform(marks[0], rows[0][1][0]),
                  ReplacementTransform(marks[1], rows[0][1][1]), run_time=.65)
        self.play(FadeIn(rows[0][2]), run_time=.51)
        self.at("Commensalism is")
        self.play(FadeIn(rows[1][3]), rows[1][0].animate.set_fill(ROW_FILL, .93), run_time=.76)
        self.play(FadeIn(rows[1][1], shift=RIGHT * .24), FadeIn(rows[1][2]), run_time=.83)
        self.at("Parasitism is")
        self.play(FadeIn(rows[2][3]), rows[2][0].animate.set_fill(ROW_FILL, .93), run_time=.70)
        self.play(ReplacementTransform(marks[2], rows[2][1][0]),
                  ReplacementTransform(marks[3], rows[2][1][1]), run_time=.68)
        self.play(FadeIn(rows[2][2]), run_time=.47)
        self.at("Other outcome pairs")
        more = VGroup(*[VGroup(badge(a, radius=.18), badge(b, radius=.18))
                        .arrange(RIGHT, buff=.12) for a, b in
                        (("neutral", "neutral"), ("neutral", "harm"), ("harm", "harm"))]
                      ).arrange(RIGHT, buff=.37).move_to([2.44, -2.28, 0])
        for pair in more:
            for ring, mark in pair:
                ring.set_fill(opacity=.12).set_stroke(opacity=.70)
                mark.set_stroke(opacity=.80)
        divider = Line([-1.57, -1.75, 0], [6.29, -1.75, 0], color=GREY, stroke_width=2)
        other = label("not these taught kinds", 2.44, -3.00, GREY, 30)
        self.play(Create(divider), run_time=.46)
        self.play(LaggedStart(*[FadeIn(pair, shift=DOWN * .28) for pair in more], lag_ratio=.24),
                  run_time=.79)
        self.play(FadeIn(other), run_time=.51)
        self.finish()


class S11Close(SpokenScene):
    def construct(self):
        lichen = tree_world(compact=True, opened=True)
        tick = tick_picture((-.03, -.30, 0), .38)
        labels = VGroup(boxed_label("name partners", TEXT, 32, box=(3.58, .77)),
                        boxed_label("trace outcomes", TEXT, 32, box=(3.58, .77)),
                        boxed_label("choose kind", TEXT, 32, box=(3.58, .77)))
        labels.arrange(DOWN, buff=.85).move_to([4.42, .10, 0])
        self.add(lichen, tick)
        self.at("begin with partners")
        self.play(FadeIn(labels[0], shift=RIGHT * .19), run_time=.68)
        self.play(lichen[1].shell.animate.set_stroke(LICHEN, width=5), run_time=.88)
        self.at("Follow what each receives")
        path_a = Arrow(labels[0].get_bottom() + DOWN * .13, labels[1].get_top() + UP * .13,
                       buff=0, color=TEXT, stroke_width=4, tip_length=.16)
        self.play(GrowArrow(path_a), run_time=.53)
        self.play(FadeIn(labels[1]), run_time=.56)
        self.at("what each gives")
        mark = Dot(lichen[1].cells[2].get_center(), radius=.085, color=YELLOW)
        self.play(Succession(FadeIn(mark, run_time=.16), mark.animate(run_time=.49).shift(RIGHT * .57),
                             FadeOut(mark, run_time=.14)), run_time=.79)
        self.at("whether either is harmed")
        loss = badge("harm", [-.03, -1.79, 0], .26)
        self.play(FadeIn(loss, shift=DOWN * .14),
                  tick.skin.animate.set_fill("#633F39").set_stroke(RED), run_time=.86)
        self.at("Then")
        path_b = Arrow(labels[1].get_bottom() + DOWN * .13, labels[2].get_top() + UP * .13,
                       buff=0, color=TEXT, stroke_width=4, tip_length=.16)
        self.play(GrowArrow(path_b), FadeIn(labels[2]), run_time=.45)
        self.at("support", lead=-.26)
        question = label("?", 4.42, labels[2].get_y(), GOLD, 64)
        self.play(swap(labels[2], question, run_time=.83), run_time=.83)
        self.finish()


class S12End(EndCard):
    LINE = "Sort symbiosis by what each partner gains or loses."
